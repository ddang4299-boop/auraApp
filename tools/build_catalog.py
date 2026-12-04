"""
Dựng catalog.db (SQLite) từ các thư mục content/paintings/<id>/ để app đọc nhanh khi kho có hàng nghìn bức.

    python tools/build_catalog.py              # build tăng dần: chỉ xử lý thư mục mới / đã đổi, xoá bức đã mất
    python tools/build_catalog.py --full       # xoá catalog.db và build lại từ đầu
    python tools/build_catalog.py --drafts     # gồm cả bản nháp (status "draft"), như AURA_SHOW_DRAFTS=1
    python tools/build_catalog.py --out X.db   # ghi ra file khác (mặc định: AURA_CATALOG hoặc <dự án>/catalog.db)

Thư mục content/paintings/<id>/ vẫn là nguồn dữ liệu GỐC: catalog.db chỉ là bản tổng hợp, xoá đi build lại được,
KHÔNG commit (đã có trong .gitignore). Công cụ chỉ đọc content/, không sửa file nào trong đó, không chép ảnh.

Mỗi bức:
- painting.json được kiểm tra bằng đúng hàm app dùng (aura.model.painting_from_dict). Lỗi -> bỏ qua bức đó.
- script.json (nếu có) được kiểm tra bằng Chatbot.library.validate_script. Lỗi -> vẫn giữ bức tranh nhưng KHÔNG
  lưu kịch bản (app khi đó dùng kịch bản chung, giống hệt cách đọc thư mục hiện nay). Kịch bản nháp chỉ vào khi --drafts.
- Chỉ lấy bức "status": "approved" (thêm "draft" khi --drafts), giống aura/data.py.
Build tăng dần: so dấu vết thư mục (tên + size + mtime các file) rồi mới so mã băm nội dung (folder_hash).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sqlite3
import struct
import sys
import time
import zlib
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from aura.content import CONTENT_ROOT  # noqa: E402
from aura.model import fold, image_name_only, painting_from_dict  # noqa: E402
from Chatbot.library import _all_nodes, validate_script  # noqa: E402

SCHEMA_VERSION = 2
CONTENT_DIR = Path(os.getenv("AURA_CONTENT_DIR") or CONTENT_ROOT / "paintings")
CATALOG_PATH = Path(os.getenv("AURA_CATALOG") or ROOT / "catalog.db")

SCHEMA = """
CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE artists(
    id TEXT PRIMARY KEY, name TEXT NOT NULL, born INTEGER, died INTEGER, nationality TEXT);
CREATE TABLE paintings(
    id TEXT PRIMARY KEY, title TEXT NOT NULL, artist_id TEXT REFERENCES artists(id),
    year_start INTEGER, year_end INTEGER, period TEXT, museum TEXT,
    status TEXT NOT NULL, sort_order INTEGER NOT NULL, image_key TEXT, thumb_key TEXT, width INTEGER, height INTEGER,
    folder_hash TEXT NOT NULL, updated_at TEXT NOT NULL,
    -- thêm so với bản đặc tả, để app dựng lại đủ màn hình mà không cần đọc thư mục:
    year TEXT,              -- nguyên văn trường "year" (vd "khoảng 1484–1486")
    aspect REAL,            -- rộng / cao (trường "aspect", thiếu thì đo ảnh)
    stat_sig TEXT,          -- dấu vết nhanh của thư mục (tên + size + mtime) cho build tăng dần
    body BLOB NOT NULL      -- painting.json nguyên văn, nén zlib
);
CREATE INDEX paintings_order ON paintings(status, sort_order, title);
CREATE INDEX paintings_artist ON paintings(artist_id);
CREATE TABLE tags(id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL);
CREATE TABLE painting_tags(
    painting_id TEXT NOT NULL REFERENCES paintings(id) ON DELETE CASCADE,
    tag_id INTEGER NOT NULL REFERENCES tags(id),
    PRIMARY KEY (painting_id, tag_id));
CREATE INDEX painting_tags_tag ON painting_tags(tag_id, painting_id);
CREATE TABLE details(
    painting_id TEXT NOT NULL REFERENCES paintings(id) ON DELETE CASCADE,
    key TEXT NOT NULL, title TEXT, x0 REAL, y0 REAL, x1 REAL, y1 REAL, note TEXT,
    PRIMARY KEY (painting_id, key));
CREATE TABLE scripts(
    painting_id TEXT PRIMARY KEY REFERENCES paintings(id) ON DELETE CASCADE,
    version TEXT, status TEXT, n_questions INTEGER, n_options INTEGER,
    body BLOB NOT NULL,     -- script.json nguyên văn, nén zlib
    hash TEXT NOT NULL,     -- sha1 của script.json
    hints BLOB              -- thêm: script.hints.json nén zlib (engine cần cùng kịch bản), NULL nếu không có
);
CREATE TABLE sources(
    painting_id TEXT NOT NULL REFERENCES paintings(id) ON DELETE CASCADE,
    url TEXT NOT NULL, title TEXT, license TEXT);
CREATE INDEX sources_painting ON sources(painting_id);
"""
# Tìm không dấu, khớp một phần: trigram trên cột đã bỏ dấu. SQLite cũ không có trigram -> unicode61.
# text_no_accent (thêm so với đặc tả) = fold(title + " " + artist): đúng chuỗi ô tìm ở Kho tranh đang so khớp,
# nên câu tìm vắt qua tên tranh và họa sĩ ("fini jan") cho kết quả y như cũ.
FTS = ("CREATE VIRTUAL TABLE search USING fts5(painting_id UNINDEXED, title, artist, title_no_accent, tags, "
       "text_no_accent, tokenize='{tok}')")


# ------------------------------------------------------------------------------------------------ tiện ích
def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", fold(s)).strip("-") or "unknown"


def years(text: str) -> tuple[int | None, int | None]:
    """'khoảng 1484–1486' -> (1484, 1486); '1434' -> (1434, 1434); không có năm 4 chữ số -> (None, None)."""
    ys = [int(y) for y in re.findall(r"(?<!\d)(\d{4})(?!\d)", text or "")]
    return (min(ys), max(ys)) if ys else (None, None)


def image_size(path: Path) -> tuple[int | None, int | None]:
    """Kích thước ảnh: dùng Pillow nếu có, không thì đọc đầu file JPEG/PNG (máy chủ không cài Pillow)."""
    try:
        from PIL import Image
        with Image.open(path) as im:
            return im.size
    except ImportError:
        pass
    except Exception:                                   # noqa: BLE001
        return None, None
    try:
        with open(path, "rb") as f:
            head = f.read(26)
            if head[:8] == b"\x89PNG\r\n\x1a\n":
                return struct.unpack(">II", head[16:24])
            if head[:2] != b"\xff\xd8":
                return None, None
            f.seek(2)
            while True:
                b = f.read(1)
                while b and b != b"\xff":
                    b = f.read(1)
                while b == b"\xff":
                    b = f.read(1)
                if not b:
                    return None, None
                marker = b[0]
                size = struct.unpack(">H", f.read(2))[0]
                if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                    h, w = struct.unpack(">xHH", f.read(5))
                    return w, h
                f.seek(size - 2, 1)
    except (OSError, struct.error):
        return None, None


def files_of(folder: Path) -> list[Path]:
    return sorted((p for p in folder.iterdir() if p.is_file()), key=lambda p: p.name)


def stat_sig(folder: Path) -> str:
    h = hashlib.sha1()
    for p in files_of(folder):
        st = p.stat()
        h.update(f"{p.name}\0{st.st_size}\0{st.st_mtime_ns}\n".encode())
    return h.hexdigest()


def content_hash(folder: Path) -> str:
    h = hashlib.sha1()
    for p in files_of(folder):
        h.update(p.name.encode() + b"\0")
        with open(p, "rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        h.update(b"\n")
    return h.hexdigest()


def tokenizer(con: sqlite3.Connection) -> str:
    try:
        con.execute("CREATE VIRTUAL TABLE temp._probe USING fts5(x, tokenize='trigram')")
        con.execute("DROP TABLE temp._probe")
        return "trigram"
    except sqlite3.OperationalError:
        return "unicode61 remove_diacritics 2"


# ------------------------------------------------------------------------------------------------ một bức
def read_folder(folder: Path, drafts: bool) -> tuple[dict | None, list[str], str]:
    """-> (dữ liệu để ghi | None nếu bỏ qua, lỗi, lý do bỏ qua). Không ghi gì vào content/ hay assets/."""
    pid = folder.name
    raw = (folder / "painting.json").read_bytes()
    try:
        d = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        return None, [f"painting.json: không đọc được JSON: {e}"], ""
    status = d.get("status", "draft")
    if status != "approved" and not (drafts and status == "draft"):
        return None, [], f"status {status!r}"
    try:
        p = painting_from_dict(d, folder, image_for=image_name_only)
    except Exception as e:                              # noqa: BLE001  (giống aura.data.load_paintings)
        return None, [f"painting.json: {type(e).__name__}: {e}"], ""
    errors: list[str] = []
    w, h = image_size(ROOT / p.image_source if not Path(p.image_source).is_absolute() else Path(p.image_source))
    y0, y1 = years(p.year)
    row = {
        "id": pid, "title": p.title, "artist": p.artist, "year_start": y0, "year_end": y1,
        "period": ", ".join(m for m in d.get("movements") or [] if isinstance(m, str)) or None,
        "museum": p.museum or None, "status": status, "sort_order": d.get("order", 1000),
        "image_key": p.image, "thumb_key": None, "width": w, "height": h,
        "year": p.year, "aspect": p.aspect, "body": zlib.compress(raw, 6),
        "tags": list(dict.fromkeys(p.filters)),
        "details": [(k, v.title, *v.crop, v.note) for k, v in p.details.items()],
        "sources": [], "script": None,
    }
    if p.url:
        foot = p.footnote[0] if p.footnote and p.footnote[0] else None
        row["sources"].append((p.url, foot, None))
    src_file = folder / "sources.json"
    if src_file.is_file():
        try:
            s = json.loads(src_file.read_text(encoding="utf-8"))
            wd, im = s.get("wikidata") or {}, s.get("image") or {}
            if wd.get("url"):
                row["sources"].append((wd["url"], f"Wikidata {wd.get('qid', '')}".strip(), wd.get("license")))
            if im.get("page"):
                row["sources"].append((im["page"], im.get("file"), im.get("license")))
            for t in s.get("texts") or []:
                if t.get("url"):
                    row["sources"].append((t["url"], t.get("title"), t.get("license")))
        except (ValueError, AttributeError) as e:
            errors.append(f"sources.json: bỏ qua ({type(e).__name__}: {e})")
    sp = folder / "script.json"
    if sp.is_file():
        sraw = sp.read_bytes()
        try:
            sd = json.loads(sraw.decode("utf-8"))
            meta = sd.get("meta", {}) if isinstance(sd, dict) else {}
            s_status = meta.get("status", "approved")            # như Chatbot/library.py
            errs, _warns = validate_script(sd) if isinstance(sd, dict) else (["không phải object JSON"], [])
        except (UnicodeDecodeError, json.JSONDecodeError) as e:
            sd, meta, s_status, errs = None, {}, "", [f"không đọc được file: {e}"]
        if errs:
            errors += [f"script.json: {e}" for e in errs] + ["script.json: KHÔNG lưu kịch bản (app dùng kịch bản chung)"]
        elif s_status != "draft" or drafts:
            qs, _ = _all_nodes(sd)
            hp = sp.with_suffix(".hints.json")
            row["script"] = {
                "version": meta.get("version"), "status": s_status, "n_questions": len(qs),
                "n_options": sum(len(q.get("options") or []) for q in qs.values()),
                "body": zlib.compress(sraw, 6), "hash": hashlib.sha1(sraw).hexdigest(),
                "hints": zlib.compress(hp.read_bytes(), 6) if hp.is_file() else None}
    return row, errors, ""


def write_row(con: sqlite3.Connection, row: dict, fhash: str, ssig: str, now: str) -> None:
    pid = row["id"]
    aid = slug(row["artist"])
    con.execute("INSERT INTO artists(id, name) VALUES(?, ?) ON CONFLICT(id) DO UPDATE SET name=excluded.name",
                (aid, row["artist"]))
    delete_painting(con, pid)
    con.execute("""INSERT INTO paintings(id, title, artist_id, year_start, year_end, period, museum, status, sort_order,
                   image_key, thumb_key, width, height, folder_hash, updated_at, year, aspect, stat_sig, body)
                   VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (pid, row["title"], aid, row["year_start"], row["year_end"], row["period"], row["museum"],
                 row["status"], row["sort_order"], row["image_key"], row["thumb_key"], row["width"], row["height"],
                 fhash, now, row["year"], row["aspect"], ssig, row["body"]))
    for t in row["tags"]:
        con.execute("INSERT OR IGNORE INTO tags(name) VALUES(?)", (t,))
        con.execute("INSERT OR IGNORE INTO painting_tags(painting_id, tag_id) SELECT ?, id FROM tags WHERE name=?",
                    (pid, t))
    con.executemany("INSERT INTO details VALUES(?,?,?,?,?,?,?,?)", [(pid, *d) for d in row["details"]])
    con.executemany("INSERT INTO sources VALUES(?,?,?,?)", [(pid, *s) for s in row["sources"]])
    s = row["script"]
    if s:
        con.execute("INSERT INTO scripts VALUES(?,?,?,?,?,?,?,?)",
                    (pid, s["version"], s["status"], s["n_questions"], s["n_options"], s["body"], s["hash"], s["hints"]))
    con.execute("INSERT INTO search VALUES(?,?,?,?,?,?)",
                (pid, row["title"], row["artist"], fold(row["title"]), " ".join(fold(t) for t in row["tags"]),
                 fold(row["title"] + " " + row["artist"])))


def delete_painting(con: sqlite3.Connection, pid: str) -> None:
    for t in ("painting_tags", "details", "sources", "scripts", "search"):
        con.execute(f"DELETE FROM {t} WHERE painting_id=?", (pid,))
    con.execute("DELETE FROM paintings WHERE id=?", (pid,))


# ------------------------------------------------------------------------------------------------ cả kho
def open_db(path: Path, full: bool, drafts: bool) -> tuple[sqlite3.Connection, bool]:
    """Mở (hoặc tạo) catalog; cần build lại từ đầu khi --full, khác schema, hoặc khác tuỳ chọn --drafts."""
    if path.exists() and not full:
        try:
            con = sqlite3.connect(path)
            meta = dict(con.execute("SELECT key, value FROM meta"))
            if meta.get("schema_version") == str(SCHEMA_VERSION) and meta.get("drafts") == str(int(drafts)):
                con.execute("PRAGMA foreign_keys=ON")
                return con, False
            con.close()
        except sqlite3.DatabaseError:
            pass
    for suffix in ("", "-journal", "-wal", "-shm"):
        Path(str(path) + suffix).unlink(missing_ok=True)
    path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(path)
    con.executescript(SCHEMA)
    con.execute(FTS.format(tok=tokenizer(con)))
    con.execute("PRAGMA foreign_keys=ON")
    return con, True


def build(content_dir: Path = CONTENT_DIR, out: Path = CATALOG_PATH, full: bool = False, drafts: bool = False,
          quiet: bool = False) -> dict:
    t0 = time.perf_counter()
    con, fresh = open_db(out, full, drafts)
    old = {r[0]: (r[1], r[2]) for r in con.execute("SELECT id, stat_sig, folder_hash FROM paintings")}
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    stats = {"new": 0, "updated": 0, "unchanged": 0, "removed": 0, "skipped": 0, "errors": {}}
    seen = set()
    folders = sorted(p for p in content_dir.iterdir() if (p / "painting.json").is_file()) if content_dir.is_dir() else []
    with con:
        for folder in folders:
            pid = folder.name
            ssig = stat_sig(folder)
            prev = old.get(pid)
            if prev and prev[0] == ssig:
                seen.add(pid)
                stats["unchanged"] += 1
                continue
            fhash = content_hash(folder)
            if prev and prev[1] == fhash:                 # chỉ đổi mtime (vd git checkout): ghi lại dấu vết
                con.execute("UPDATE paintings SET stat_sig=? WHERE id=?", (ssig, pid))
                seen.add(pid)
                stats["unchanged"] += 1
                continue
            row, errors, skip = read_folder(folder, drafts)
            if errors:
                stats["errors"][pid] = errors
            if row is None:
                stats["skipped"] += 1
                continue                                   # không có trong seen -> bản cũ (nếu có) bị xoá bên dưới
            write_row(con, row, fhash, ssig, now)
            seen.add(pid)
            stats["updated" if prev else "new"] += 1
        for pid in set(old) - seen:
            delete_painting(con, pid)
            stats["removed"] += 1
        con.execute("DELETE FROM artists WHERE id NOT IN (SELECT DISTINCT artist_id FROM paintings)")
        con.execute("DELETE FROM tags WHERE id NOT IN (SELECT DISTINCT tag_id FROM painting_tags)")
        n = con.execute("SELECT COUNT(*) FROM paintings").fetchone()[0]
        con.executemany("INSERT OR REPLACE INTO meta VALUES(?, ?)", [
            ("schema_version", str(SCHEMA_VERSION)), ("built_at", now), ("drafts", str(int(drafts))),
            ("paintings", str(n)), ("content_dir", str(content_dir)),
            ("tokenizer", con.execute("SELECT sql FROM sqlite_master WHERE name='search'").fetchone()[0]
             .split("tokenize=")[-1].strip("')"))])
    if fresh or stats["removed"] > 50:
        con.execute("VACUUM")
    con.close()
    stats.update(paintings=n, seconds=round(time.perf_counter() - t0, 3), fresh=fresh, path=str(out),
                 size_kb=round(out.stat().st_size / 1024))
    if not quiet:
        report(stats)
    return stats


def report(s: dict) -> None:
    print(f"catalog: {s['path']}  ({'build mới' if s['fresh'] else 'tăng dần'}, {s['seconds']} s, {s['size_kb']} KB)")
    print(f"  {s['paintings']} bức trong catalog · mới {s['new']} · cập nhật {s['updated']} · không đổi {s['unchanged']}"
          f" · xoá {s['removed']} · bỏ qua {s['skipped']}")
    if s["errors"]:
        print(f"  LỖI ở {len(s['errors'])} bức:")
        for pid, errs in s["errors"].items():
            for e in errs[:6]:
                print(f"    - {pid}: {e}")
            if len(errs) > 6:
                print(f"    - {pid}: ... và {len(errs) - 6} lỗi khác")


def main() -> int:
    ap = argparse.ArgumentParser(description="Dựng catalog.db từ content/paintings/ (xem đầu file)")
    ap.add_argument("--full", action="store_true", help="xoá catalog cũ, build lại từ đầu")
    ap.add_argument("--drafts", action="store_true", help="gồm cả bản nháp")
    ap.add_argument("--out", type=Path, default=CATALOG_PATH, help="file catalog (mặc định %(default)s)")
    ap.add_argument("--content", type=Path, default=CONTENT_DIR, help="thư mục tranh (mặc định %(default)s)")
    a = ap.parse_args()
    build(a.content, a.out, a.full, a.drafts)
    return 0


if __name__ == "__main__":
    sys.exit(main())
