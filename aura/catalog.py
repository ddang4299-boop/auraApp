"""Lớp truy cập dữ liệu tranh của AURA: một giao diện, hai nguồn.

- catalog.db (SQLite, dựng bằng `python tools/build_catalog.py`): mở CHỈ-ĐỌC, nhanh khi kho có hàng nghìn bức
  (không phải đọc từng thư mục, không phải tính mã ảnh lúc khởi động).
- Thư mục content/paintings/<id>/ (nguồn gốc): dùng khi chưa có catalog.db, catalog không khớp, hoặc AURA_CATALOG=off.
Hai nguồn cho ra CÙNG dữ liệu (cùng hàm aura.model.painting_from_dict, cùng thứ tự, cùng luật bản nháp).

    from aura.catalog import CATALOG
    CATALOG.kind                                   # "sqlite" | "folders"
    CATALOG.list_paintings("Phục Hưng Ý", "eyck", offset=0, limit=48)   # -> Page(items, total)
    CATALOG.get_painting(id); CATALOG.get_script(id); CATALOG.list_filters(); CATALOG.next_story(id)

Khi chạy trên máy (không có biến PORT) mà đã có catalog.db: lúc khởi động tự build tăng dần cho kịp thư mục tranh
(thư mục mới / đã sửa / đã xoá). Trên máy chủ, catalog được dựng ở bước build (render.yaml), không build lúc chạy.
Biến môi trường: AURA_CATALOG=<đường dẫn> | off ; AURA_CATALOG_AUTOBUILD=0 để tắt tự build.
Dữ liệu người dùng (tranh đã lưu, tiến độ...) KHÔNG nằm ở đây.
"""
from __future__ import annotations

import importlib.util
import json
import os
import sqlite3
import sys
import threading
import zlib
from collections import OrderedDict
from dataclasses import dataclass
from pathlib import Path

from . import content as _content
from .content import CONTENT_ROOT, ROOT, SHOW_DRAFTS, find_image, publish
from .model import DEFAULT_ORDER, Painting, fold, painting_from_dict

CONTENT_DIR = Path(os.getenv("AURA_CONTENT_DIR") or CONTENT_ROOT / "paintings")
_CAT_ENV = os.getenv("AURA_CATALOG") or ""
CATALOG_PATH = Path(_CAT_ENV) if _CAT_ENV and _CAT_ENV.lower() != "off" else ROOT / "catalog.db"
SCHEMA_VERSION = 4                    # phải trùng tools/build_catalog.py
ALL = "Tất cả"
BASE_FILTERS = ["Phục Hưng Ý", "Phục Hưng phương Bắc", "Nổi tiếng", "Viên ngọc ẩn"]
SCRIPT_CACHE_SIZE = 10


@dataclass
class Page:
    items: list[Painting]
    total: int                        # tổng số bức khớp bộ lọc / từ tìm (không tính offset, limit)


@dataclass
class ScriptRow:
    """Một kịch bản theo catalog (cho Chatbot/library.py): ok=False nghĩa là có file nhưng lỗi cấu trúc."""
    id: str
    title: str
    artist: str
    status: str
    ok: bool
    errors: list


def _matches(p: Painting, flt: str | None, q: str) -> bool:
    """Luật lọc / tìm của Kho tranh (giống gallery.visible()): q đã fold()."""
    if flt and flt != ALL and flt not in p.filters:
        return False
    return not q or q in fold(f"{p.title} {p.title_en} {p.artist}")


def load_paintings(content_dir: Path = CONTENT_DIR, show_drafts: bool = SHOW_DRAFTS,
                   problems: list | None = None) -> list[Painting]:
    """Đọc mọi content/paintings/*/painting.json. Một bức lỗi thì bỏ qua bức đó (ghi vào problems), không làm sập app."""
    problems = [] if problems is None else problems
    rows = []
    for pj in sorted(Path(content_dir).glob("*/painting.json")):
        try:
            d = json.loads(pj.read_text(encoding="utf-8"))
            status = d.get("status", "draft")
            if status != "approved" and not (show_drafts and status == "draft"):
                continue
            rows.append((d.get("order", DEFAULT_ORDER), d.get("title", ""), painting_from_dict(d, pj.parent)))
        except Exception as e:                 # noqa: BLE001
            problems.append(f"{pj.parent.name}: {type(e).__name__}: {e}")
    rows.sort(key=lambda r: (r[0], r[1]))
    return [r[2] for r in rows]


class _Base:
    kind = ""
    problems: list[str]
    _all: tuple[Painting, ...]

    def _index(self) -> None:
        self._by_id = {p.id: p for p in self._all}
        self._pos = {p.id: i for i, p in enumerate(self._all)}

    def all_paintings(self) -> tuple[Painting, ...]:
        return self._all

    def get_painting(self, pid: str) -> Painting | None:
        return self._by_id.get(pid)

    def list_filters(self) -> list[str]:
        """Tab lọc ở Kho tranh: "Tất cả" + các nhóm có sẵn + nhóm mới xuất hiện trong painting.json."""
        return [ALL] + BASE_FILTERS + sorted({f for p in self._all for f in p.filters} - set(BASE_FILTERS))

    def next_story(self, pid: str) -> str:
        """Tranh gợi ý tiếp theo (màn Kết quả): đi vòng qua cả kho."""
        i = self._pos.get(pid)
        return self._all[(i + 1) % len(self._all)].id if i is not None and self._all else pid

    def list_paintings(self, filter: str | None = None, query: str = "", offset: int = 0,  # noqa: A002
                       limit: int | None = None) -> Page:
        q = fold(query or "")
        hits = [p for p in self._all if _matches(p, filter, q)]
        return Page(hits[offset: None if limit is None else offset + limit], len(hits))

    def script_rows(self) -> list[ScriptRow] | None:
        """Danh sách kịch bản theo catalog; None = không có (thư viện chatbot tự quét thư mục như cũ)."""
        return None

    def get_script(self, pid: str) -> dict | None:
        return None


class FolderCatalog(_Base):
    """Đọc thẳng các thư mục (cách cũ)."""
    kind = "folders"

    def __init__(self, content_dir: Path = CONTENT_DIR, show_drafts: bool = SHOW_DRAFTS, reason: str = ""):
        self.problems = []
        self.reason = reason
        self._all = tuple(load_paintings(content_dir, show_drafts, self.problems))
        self._index()

    def get_script(self, pid: str) -> dict | None:
        from Chatbot.library import PaintingLibrary            # nạp chậm: app không cần Chatbot để chạy
        if getattr(self, "_lib", None) is None:
            self._lib = PaintingLibrary()
        try:
            data, _info = self._lib.load(pid)
        except (KeyError, ValueError, FileNotFoundError):
            return None
        return data


class SqliteCatalog(_Base):
    """Đọc catalog.db (chỉ đọc). Tranh được dựng một lần lúc mở (nhẹ: không đọc thư mục, không tính mã ảnh)."""
    kind = "sqlite"

    def __init__(self, path: Path, content_dir: Path = CONTENT_DIR):
        self.path = Path(path)
        self.content_dir = Path(content_dir)
        self.problems = []
        self._lock = threading.Lock()
        self._con = _connect_ro(self.path)
        self.meta = dict(self._q("SELECT key, value FROM meta"))
        self.tokenizer = self.meta.get("tokenizer", "")
        self._scripts: OrderedDict = OrderedDict()
        self._all = tuple(self._load_all())
        self._index()

    def _q(self, sql: str, args=()) -> list:
        with self._lock:
            return self._con.execute(sql, args).fetchall()

    def _load_all(self) -> list[Painting]:
        try:
            published = set(os.listdir(_content.ASSETS_DIR / "paintings"))
        except OSError:
            published = set()
        out = []
        for pid, body, image_key, image_src in self._q(
                "SELECT id, body, image_key, image_src FROM paintings ORDER BY sort_order, title, id"):
            folder = self.content_dir / pid
            try:
                d = json.loads(zlib.decompress(body).decode("utf-8"))
                src = Path(image_src) if Path(image_src).is_absolute() else ROOT / image_src

                def image_for(_pid, _d, _folder, key=image_key, src=src):
                    if key and key.split("/", 1)[-1] in published and key.startswith("paintings/"):
                        return key, _content.ASSETS_DIR / key, src
                    real = find_image(_folder, _d.get("image") or "")       # chưa có bản phát hành: như cách cũ
                    if not real:
                        raise FileNotFoundError(f"không thấy ảnh (image: {_d.get('image')!r})")
                    rel, path = publish(real, "paintings", _pid)
                    return rel, path, real

                out.append(painting_from_dict(d, folder, image_for=image_for))
            except Exception as e:                                          # noqa: BLE001
                self.problems.append(f"{pid}: {type(e).__name__}: {e}")
        return out

    def list_paintings(self, filter: str | None = None, query: str = "", offset: int = 0,  # noqa: A002
                       limit: int | None = None) -> Page:
        """Lọc + tìm bằng SQL (FTS5 trigram trên chuỗi đã bỏ dấu), thứ tự như Kho tranh."""
        q = fold(query or "")
        where, args, join = [], [], ""
        if filter and filter != ALL:
            join += " JOIN painting_tags pt ON pt.painting_id = p.id JOIN tags t ON t.id = pt.tag_id"
            where.append("t.name = ?")
            args.append(filter)
        if q:
            join += " JOIN search s ON s.painting_id = p.id"
            if self.tokenizer == "trigram" and len(q) >= 3:
                where.append("s.text_no_accent MATCH ?")
                args.append('"' + q.replace('"', '""') + '"')
            else:                                       # chuỗi ngắn (< 3 ký tự) / SQLite không có trigram
                where.append("instr(s.text_no_accent, ?) > 0")
                args.append(q)
        sql = "SELECT p.id FROM paintings p" + join + (" WHERE " + " AND ".join(where) if where else "")
        ids = {r[0] for r in self._q(sql, args)}
        hits = sorted((p for p in (self._by_id.get(i) for i in ids) if p), key=lambda p: self._pos[p.id])
        return Page(hits[offset: None if limit is None else offset + limit], len(hits))

    def script_rows(self) -> list[ScriptRow]:
        rows = [ScriptRow(i, t or i, a or "", s or "approved", True, [])
                for i, t, a, s in self._q("SELECT painting_id, title, artist, status FROM scripts")]
        rows += [ScriptRow(i, t or i, a or "", s or "approved", False, json.loads(e))
                 for i, t, a, s, e in self._q("SELECT painting_id, title, artist, status, errors FROM script_errors")]
        return rows

    def get_script(self, pid: str) -> dict | None:
        """Kịch bản (đã kiểm tra lúc build) của một bức; nhớ SCRIPT_CACHE_SIZE bản gần nhất. Dict dùng chung: chỉ đọc."""
        r = self._q("SELECT body, hash FROM scripts WHERE painting_id = ?", (pid,))
        if not r:
            return None
        body, h = r[0]
        with self._lock:
            hit = self._scripts.get((pid, h))
            if hit is not None:
                self._scripts.move_to_end((pid, h))
                return hit
        data = json.loads(zlib.decompress(body).decode("utf-8"))
        with self._lock:
            self._scripts[(pid, h)] = data
            while len(self._scripts) > SCRIPT_CACHE_SIZE:
                self._scripts.popitem(last=False)
        return data


# ------------------------------------------------------------------------------------------------ chọn nguồn
def _connect_ro(path: Path) -> sqlite3.Connection:
    return sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True, check_same_thread=False)


def _mismatch(path: Path, content_dir: Path, show_drafts: bool) -> str:
    """Lý do catalog không dùng được ("" = dùng được). Chỉ đọc bảng meta."""
    con = _connect_ro(path)
    try:
        m = dict(con.execute("SELECT key, value FROM meta").fetchall())
    finally:
        con.close()
    return ("schema khác" if m.get("schema_version") != str(SCHEMA_VERSION) else
            "khác tuỳ chọn bản nháp" if m.get("drafts") != str(int(show_drafts)) else
            "khác thư mục tranh" if m.get("content_dir") != str(Path(content_dir).resolve()) else "")

def _autobuild(path: Path, content_dir: Path, show_drafts: bool) -> None:
    spec = importlib.util.spec_from_file_location("build_catalog", ROOT / "tools" / "build_catalog.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    st = mod.build(content_dir, path, drafts=show_drafts, quiet=True)
    if st["new"] or st["updated"] or st["removed"] or st["fresh"]:
        print(f"[aura.catalog] cập nhật {path.name}: mới {st['new']}, sửa {st['updated']}, xoá {st['removed']}"
              f" ({st['seconds']} s)", file=sys.stderr)
    for pid, errs in st["errors"].items():
        print(f"[aura.catalog] {pid}: {errs[0]}", file=sys.stderr)


def open_catalog(path: Path = CATALOG_PATH, content_dir: Path = CONTENT_DIR, show_drafts: bool = SHOW_DRAFTS):
    """SqliteCatalog nếu dùng được catalog.db, ngược lại FolderCatalog (kèm lý do)."""
    if _CAT_ENV.lower() == "off":
        return FolderCatalog(content_dir, show_drafts, "AURA_CATALOG=off")
    if not path.is_file():
        return FolderCatalog(content_dir, show_drafts, f"chưa có {path.name}")
    local = not os.getenv("PORT")
    if local and os.getenv("AURA_CATALOG_AUTOBUILD", "1") != "0":
        try:
            _autobuild(path, content_dir, show_drafts)
        except Exception as e:                                              # noqa: BLE001
            print(f"[aura.catalog] không cập nhật được {path.name} ({type(e).__name__}: {e}); đọc thư mục",
                  file=sys.stderr)
            return FolderCatalog(content_dir, show_drafts, f"lỗi build: {e}")
    try:
        why = _mismatch(path, content_dir, show_drafts)
        if not why:
            return SqliteCatalog(path, content_dir)
    except sqlite3.Error as e:
        why = f"không mở được: {e}"
    print(f"[aura.catalog] {path.name} không dùng được ({why}); đọc thư mục. Chạy: python tools/build_catalog.py",
          file=sys.stderr)
    return FolderCatalog(content_dir, show_drafts, why)


CATALOG = open_catalog()
