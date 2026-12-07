"""
Kiểm tra TOÀN BỘ nội dung trong content/ trước khi deploy, và chuẩn bị ảnh cho app.

    python tools/check_content.py              # kiểm tra mọi thư mục tranh (kể cả bản nháp) + trang Khám phá
    python tools/check_content.py mona-lisa    # chỉ một vài tranh (bỏ qua trang Khám phá)
    python tools/check_content.py --sims 200   # mô phỏng kịch bản kỹ hơn (mặc định 60 lượt mỗi kịch bản)

Làm gì:
  1. painting.json: đúng cú pháp, đủ trường, id trùng tên thư mục, tọa độ chi tiết trong khoảng 0..1, hotspot / quiz /
     chat_branches / chat_focus / crops trỏ đúng chỗ, tên gọi khác (aliases) không trùng giữa các tranh.
     Mục "chatbot" (tư liệu nền, thẻ kỹ thuật, từ khoá kỹ thuật RIÊNG của tranh) trỏ tới mục tư liệu có thật.
  2. Ảnh tranh: có ảnh trong thư mục tranh; tạo bản phát hành assets/paintings/<id>.<mã>.jpg (cạnh dài tối đa
     1400 px; ảnh JPEG đã đủ nhỏ thì chép nguyên) để app tải nhanh, và ảnh thẻ Kho tranh
     assets/paintings/w400/<id>.<mã>.webp (rộng 400 px); ghi "aspect" vào painting.json nếu thiếu.
  3. script.json (nếu có): chạy tools/qa_script.py (cấu trúc, đồ thị, mô phỏng engine, văn phong).
  4. content/explore/ (trang Khám phá): đủ file, id không trùng, ảnh có thật, tranh / đường dẫn được nhắc tới có thật;
     tạo assets/explore/<tên>.<mã>.jpg + bản nhỏ cho thẻ ở assets/explore/thumb/; ghi "aspect" nếu thiếu.
  5. Khi kiểm tra cả kho: xoá bản phát hành / ảnh thẻ cũ không còn dùng trong assets/paintings/ và assets/explore/.
  6. Tóm tắt: những tranh app SẼ HIỆN (status approved), bản nháp, tranh nào chạy kịch bản riêng / engine chung.
Thoát mã 1 nếu có lỗi ở tranh approved hoặc ở trang Khám phá (để chặn deploy).
Cách đặt ảnh và tên bản phát hành: xem aura/content.py.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from aura.content import ASSETS_DIR as ASSETS, CARD_W, CONTENT_ROOT, card_rel, dumps, find_image, published  # noqa: E402

CONTENT = CONTENT_ROOT / "paintings"
EXPLORE = CONTENT_ROOT / "explore"
MAX_SIDE = 1400
THUMB_SIDE = 640          # bản nhỏ cho thẻ Khám phá: thẻ rộng 58-171px, vùng cắt ~60% ảnh, đủ nét ở mật độ 2x
COPY_MAX_KB = 700         # ảnh JPEG gốc nhỏ hơn MAX_SIDE và nhẹ hơn mức này: chép nguyên, không nén lại
STATUSES = {"approved", "draft", "archived"}
CROP_PLACES = {"teaser", "welcome", "onboarding"}
EXPLORE_FILES = {"periods.json": "period", "timeline.json": "event", "concepts.json": "concept"}


def _rel(p: Path) -> str:
    """Đường dẫn để in: tương đối với dự án nếu được (AURA_CONTENT_ROOT có thể trỏ ra ngoài)."""
    return p.relative_to(ROOT).as_posix() if p.is_relative_to(ROOT) else p.as_posix()


def qa_module():
    spec = importlib.util.spec_from_file_location("qa_script", ROOT / "tools" / "qa_script.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def box_ok(b) -> bool:
    return (isinstance(b, (list, tuple)) and len(b) == 4 and all(isinstance(v, (int, float)) for v in b)
            and 0 <= b[0] < b[2] <= 1 and 0 <= b[1] < b[3] <= 1)


def make_published(src: Path, rel: str, notes: list, max_side: int = MAX_SIDE, quality: int = 88,
                   thumb_rel: str = "") -> Path | None:
    """Tạo bản phát hành assets/<rel> cho ảnh gốc src (và bản nhỏ assets/<thumb_rel> nếu cần). Trả về file đã có."""
    path = ASSETS / rel
    try:
        from PIL import Image
    except ImportError:
        notes.append("chưa cài Pillow (pip install pillow): app sẽ dùng nguyên ảnh gốc (nặng)")
        return path if path.is_file() else None
    if path.is_file():
        with Image.open(path) as im:
            ok = max(im.size) <= max_side           # bản app tự chép từ ảnh gốc lớn -> làm lại
    else:
        ok = False
    if not ok:
        path.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(src) as im:
            small = max(im.size) <= max_side
            if small and im.format == "JPEG" and src.stat().st_size <= COPY_MAX_KB * 1024:
                shutil.copyfile(src, path)
            else:
                im = im.convert("RGB")
                im.thumbnail((max_side, max_side), Image.Resampling.LANCZOS)
                im.save(path, "JPEG", quality=quality, optimize=True)
        notes.append(f"ảnh -> assets/{rel} ({path.stat().st_size // 1024} KB)")
    if thumb_rel and not (ASSETS / thumb_rel).is_file():
        with Image.open(src) as im:
            im = im.convert("RGB")
            im.thumbnail((THUMB_SIDE, THUMB_SIDE), Image.Resampling.LANCZOS)
            (ASSETS / thumb_rel).parent.mkdir(parents=True, exist_ok=True)
            im.save(ASSETS / thumb_rel, "JPEG", quality=80, optimize=True, progressive=True)
        notes.append(f"bản nhỏ -> assets/{thumb_rel}")
    return path


def make_card(src: Path, crel: str, notes: list) -> None:
    """Ảnh thẻ Kho tranh assets/<crel>: WebP rộng CARD_W px (không phóng to ảnh nhỏ hơn). Đã có thì bỏ qua:
    tên chứa mã ảnh gốc nên thay ảnh là ra tên mới."""
    path = ASSETS / crel
    if path.is_file():
        return
    try:
        from PIL import Image
    except ImportError:
        return                                   # make_published đã nhắc cài Pillow; thẻ dùng ảnh lớn như cũ
    with Image.open(src) as im:
        im = im.convert("RGB")
        if im.width > CARD_W:
            im = im.resize((CARD_W, max(1, round(im.height * CARD_W / im.width))), Image.Resampling.LANCZOS)
        path.parent.mkdir(parents=True, exist_ok=True)
        im.save(path, "WEBP", quality=78, method=6)
    notes.append(f"ảnh thẻ -> assets/{crel} ({path.stat().st_size // 1024} KB)")


def fill_aspect(d: dict, path: Path, errs: list, notes: list) -> bool:
    """Ghi/sửa d["aspect"] theo ảnh thật. True nếu đã đổi (cần ghi lại file JSON)."""
    try:
        from PIL import Image
        with Image.open(path) as im:
            w, h = im.size
    except ImportError:
        return False
    if not isinstance(d.get("aspect"), (int, float)) or abs(d["aspect"] - w / h) > 0.005:
        d["aspect"] = round(w / h, 4)
        notes.append(f"đã ghi aspect = {d['aspect']} (từ ảnh {w}x{h})")
        return True
    return False


def prepare_image(folder: Path, d: dict, errs: list, notes: list, used: set) -> None:
    pid = folder.name
    src = find_image(folder, d.get("image") or "")
    if not src:
        errs.append(f"không có ảnh (trường image: {d.get('image')!r}, cũng không có image.jpg trong thư mục)")
        return
    rel = published("paintings", pid, src)
    crel = card_rel(rel)
    used |= {rel, crel}
    path = make_published(src, rel, notes)
    make_card(src, crel, notes)
    if path and fill_aspect(d, path, errs, notes):
        (folder / "painting.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def check_painting(folder: Path, aliases: dict, used: set) -> tuple[dict | None, list, list]:
    errs, notes = [], []
    try:
        d = json.loads((folder / "painting.json").read_text(encoding="utf-8"))
    except Exception as e:                                   # noqa: BLE001
        return None, [f"painting.json không đọc được: {e}"], notes
    if d.get("id") != folder.name:
        errs.append(f"id ({d.get('id')!r}) phải trùng tên thư mục ({folder.name!r})")
    for k in ("title", "artist"):
        if not d.get(k):
            errs.append(f"thiếu '{k}'")
    if d.get("status", "draft") not in STATUSES:
        errs.append(f"status phải là một trong {sorted(STATUSES)}")
    for k in ("seeing", "story", "teaser"):
        if not d.get(k):
            notes.append(f"chưa có '{k}' (màn Tổng quan tranh sẽ trống phần này)")
    if not d.get("filters"):
        notes.append("chưa có 'filters' (tranh chỉ hiện ở tab Tất cả)")
    details = d.get("details") or {}
    for k, v in details.items():
        if not v.get("title"):
            errs.append(f"details.{k}: thiếu title")
        if not box_ok(v.get("crop")):
            errs.append(f"details.{k}.crop phải là [x0, y0, x1, y1] trong 0..1, x0<x1, y0<y1")
        if v.get("chat_crop") is not None and not box_ok(v.get("chat_crop")):
            errs.append(f"details.{k}.chat_crop sai khuôn")
    for h in d.get("hotspots") or []:
        if h.get("detail") not in details:
            errs.append(f"hotspot {h.get('n')} trỏ tới chi tiết không có: {h.get('detail')!r}")
        if not (0 <= h.get("x", -1) <= 1 and 0 <= h.get("y", -1) <= 1):
            errs.append(f"hotspot {h.get('n')}: x, y phải trong 0..1")
    for i, q in enumerate(d.get("quiz") or []):
        if not 0 <= q.get("correct", -1) < len(q.get("options") or []):
            errs.append(f"quiz[{i}].correct ngoài danh sách lựa chọn")
        if q.get("why_crop") is not None and not box_ok(q["why_crop"]):
            errs.append(f"quiz[{i}].why_crop sai khuôn")
    for k in d.get("chat_branches") or {}:
        if d["chat_branches"][k] not in details:
            errs.append(f"chat_branches.{k} trỏ tới chi tiết không có: {d['chat_branches'][k]!r}")
    for q, f in (d.get("chat_focus") or {}).items():
        if not box_ok(f.get("crop")):
            errs.append(f"chat_focus.{q}.crop sai khuôn")
    for k, v in (d.get("crops") or {}).items():
        if k not in CROP_PLACES:
            notes.append(f"crops.{k}: app không dùng (chỉ có {sorted(CROP_PLACES)})")
        if not box_ok(v):
            errs.append(f"crops.{k} phải là [x0, y0, x1, y1] trong 0..1")
    for a in [d.get("title", "")] + list(d.get("aliases") or []):
        if a:
            aliases[a.strip().lower()].append(folder.name)
    prepare_image(folder, d, errs, notes, used)
    return d, errs, notes


def check_chatbot(d: dict, script: dict, errs: list, notes: list) -> None:
    """Mục "chatbot" trong painting.json: cấu hình RIÊNG của tranh cho chatbot (xem docs/CONTENT.md)."""
    from Chatbot.engine import TECH_RE
    from Chatbot.qa import background_ids
    items = (script.get("context_database") or {}).get("items") or {}
    cfg = d.get("chatbot")
    if cfg is None:
        bg = background_ids(items)
        tech = sorted(c for c, v in items.items() if TECH_RE.search(v.get("topic", "")))
        notes.append(f"chưa khai báo 'chatbot': tự chọn tư liệu nền {bg}, thẻ kỹ thuật {tech or 'KHÔNG CÓ'}"
                     " (nên khai báo cho chắc)")
        return
    if not isinstance(cfg, dict):
        errs.append("chatbot phải là một đối tượng { ... }")
        return
    known = {"background_contexts", "technique_contexts", "technique_keywords"}
    for k in cfg:
        if k not in known and not k.startswith("_"):
            notes.append(f"chatbot.{k}: app không dùng (chỉ có {sorted(known)})")
    for k in ("background_contexts", "technique_contexts"):
        v = cfg.get(k)
        if v is None:
            continue
        if not isinstance(v, list) or not v:
            errs.append(f"chatbot.{k} phải là danh sách mã tư liệu, vd [\"C1\", \"C2\"]")
            continue
        for c in v:
            if c not in items:
                errs.append(f"chatbot.{k}: kịch bản không có mục tư liệu {c!r}")
    kw = cfg.get("technique_keywords")
    if kw is not None and not (isinstance(kw, list) and all(isinstance(w, str) and w.strip() for w in kw)):
        errs.append("chatbot.technique_keywords phải là danh sách chữ, vd [\"sfumato\", \"khóe miệng\"]")


def check_explore(painting_ids: set, approved: set, used: set) -> tuple[list, list, dict]:
    """content/explore/: (lỗi, ghi chú, số mục mỗi phần)."""
    errs, notes, counts = [], [], {}
    if not EXPLORE.is_dir():
        return [f"không có thư mục {_rel(EXPLORE)}"], notes, counts
    ids: dict[str, str] = {}
    items_by_file: dict[str, list] = {}
    for name in ["page.json", "facts.json", *EXPLORE_FILES]:
        path = EXPLORE / name
        try:
            d = json.loads(path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            errs.append(f"{name}: không có file")
            continue
        except Exception as e:                       # noqa: BLE001
            errs.append(f"{name}: không đọc được: {e}")
            continue
        if name == "page.json":
            for k in ("headline", "subtitle"):
                if not d.get(k):
                    notes.append(f"page.json: chưa có '{k}'")
            if not (d.get("intro") or {}).get("title"):
                notes.append("page.json: chưa có intro.title (khối \"Phục Hưng là gì?\" sẽ ẩn)")
            continue
        items = d.get("items")
        if not isinstance(items, list):
            errs.append(f"{name}: cần danh sách \"items\": [ ... ]")
            continue
        counts[name] = len(items)
        if name == "facts.json":
            for i, x in enumerate(items):
                if not isinstance(x, dict) or not x.get("title"):
                    errs.append(f"facts.json mục {i + 1}: thiếu title")
            continue
        changed = False
        for i, x in enumerate(items):
            where = f"{name} mục {i + 1}" + (f" ({x.get('id')})" if isinstance(x, dict) and x.get("id") else "")
            if not isinstance(x, dict):
                errs.append(f"{where}: phải là một đối tượng {{ ... }}")
                continue
            for k in ("id", "title", "short", "body"):
                if not x.get(k):
                    (errs if k in ("id", "title") else notes).append(f"{where}: thiếu '{k}'")
            tid = x.get("id")
            if tid in ids:
                errs.append(f"{where}: id '{tid}' trùng với một mục trong {ids[tid]}")
            elif tid:
                ids[tid] = name
            if x.get("crop") is not None and not box_ok(x["crop"]):
                errs.append(f"{where}: crop phải là [x0, y0, x1, y1] trong 0..1, x0<x1, y0<y1")
            if x.get("painting"):
                if x["painting"] not in painting_ids:
                    errs.append(f"{where}: không có tranh '{x['painting']}' trong content/paintings/")
                elif x["painting"] not in approved:
                    notes.append(f"{where}: tranh '{x['painting']}' chưa approved, mục sẽ hiện không có ảnh")
            elif x.get("image"):
                src = EXPLORE / "images" / str(x["image"])
                if not src.is_file():
                    errs.append(f"{where}: không thấy ảnh content/explore/images/{x['image']}")
                else:
                    rel = published("explore", src.stem, src)
                    thumb_rel = rel.replace("explore/", "explore/thumb/", 1)
                    used |= {rel, thumb_rel}
                    path = make_published(src, rel, notes, thumb_rel=thumb_rel)
                    if path and fill_aspect(x, path, errs, notes):
                        changed = True
            link = x.get("link")
            if link:
                to = link.get("to", "") if isinstance(link, dict) else ""
                if not to.startswith("/"):
                    errs.append(f"{where}: link cần dạng {{\"text\": \"...\", \"to\": \"/painting/<id>\"}}")
                elif to.startswith("/painting/") and to.split("/")[2] not in painting_ids:
                    errs.append(f"{where}: link tới tranh không có: {to}")
        items_by_file[name] = items
        if changed:
            path.write_text(dumps(d), encoding="utf-8")
    for name, items in items_by_file.items():
        for x in items:
            to = ((x.get("link") or {}) if isinstance(x.get("link"), dict) else {}).get("to", "")
            if to.startswith("/topic/") and to.split("/")[2] not in ids:
                errs.append(f"{name} ({x.get('id')}): link tới mục không có: {to}")
    if EXPLORE_FILES and not any(isinstance(x, dict) and x.get("on_home")
                                 for x in items_by_file.get("timeline.json", [])):
        notes.append("timeline.json: chưa mục nào \"on_home\": true (khối đỏ trên trang Khám phá sẽ không có mốc)")
    return errs, notes, counts


def clean_published(used: set) -> list[str]:
    """Xoá bản phát hành không còn ảnh gốc nào dùng (ảnh đã thay / đã xoá tranh)."""
    removed = []
    for group in ("paintings", f"paintings/w{CARD_W}", "explore", "explore/thumb"):
        folder = ASSETS / group
        for f in sorted(folder.glob("*")) if folder.is_dir() else []:
            if f.is_file() and re.fullmatch(r".+\.[0-9a-f]{8}\.\w+", f.name) and f"{group}/{f.name}" not in used:
                f.unlink()
                removed.append(f"{group}/{f.name}")
    return removed


def main():
    ap = argparse.ArgumentParser(description="Kiểm tra kho tranh content/paintings/")
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--sims", type=int, default=60)
    a = ap.parse_args()
    folders = sorted(p.parent for p in CONTENT.glob("*/painting.json"))
    if a.ids:
        folders = [f for f in folders if f.name in a.ids]
    qa = qa_module()
    aliases: dict = defaultdict(list)
    used: set = set()
    rows, bad_live = [], 0
    for f in folders:
        d, errs, notes = check_painting(f, aliases, used)
        status = (d or {}).get("status", "?")
        script = f / "script.json"
        mode = "engine chung"
        if script.is_file() and d is not None:
            sd = json.loads(script.read_text(encoding="utf-8"))
            sstat = (sd.get("meta") or {}).get("status", "approved")
            rep = qa.run_one(script, a.sims, 0, None)
            if not rep.ok:
                errs += [f"script.json: {i['where'] or '-'}: {i['msg']}" for i in rep.items if i["level"] == "ERROR"][:15]
            mode = f"kịch bản riêng ({'đã duyệt' if sstat != 'draft' else 'NHÁP, chưa dùng'}; QA {'đạt' if rep.ok else 'LỖI'}, " \
                   f"{rep.stats.get('questions', '?')} câu)"
            scripts_q = set(qa.collect(sd)[0])
            for q in (d.get("chat_focus") or {}):
                if q not in scripts_q:
                    errs.append(f"chat_focus.{q}: kịch bản không có câu này")
            branches = set(qa.collect(sd)[1])
            for b in d.get("chat_branches") or {}:
                if b not in branches:
                    errs.append(f"chat_branches.{b}: kịch bản không có nhánh này")
            check_chatbot(d, sd, errs, notes)
        if status == "approved" and errs:
            bad_live += 1
        rows.append((f.name, status, mode, errs, notes))
    for al, ids in aliases.items():
        if len(set(ids)) > 1:
            for r in rows:
                if r[0] in ids:
                    r[3].append(f"tên / alias '{al}' trùng với tranh {sorted(set(ids) - {r[0]})}")
    print(f"Kho tranh: {len(rows)} thư mục trong {_rel(CONTENT)}\n")
    for pid, status, mode, errs, notes in rows:
        mark = "✗" if errs else "✓"
        print(f"{mark} {pid:28} [{status}]  {mode}")
        for e in errs:
            print(f"      LỖI  {e}")
        for n in notes:
            print(f"      ·    {n}")
    live = [r for r in rows if r[1] == "approved" and not r[3]]
    print(f"\nApp sẽ hiện {len(live)} tranh: {', '.join(r[0] for r in live)}")
    drafts = [r[0] for r in rows if r[1] == "draft"]
    if drafts:
        print(f"Bản nháp (chưa hiện): {', '.join(drafts)}")
    if bad_live:
        print(f"\n{bad_live} tranh approved còn lỗi: app sẽ bỏ qua các tranh này. Sửa trước khi deploy.")
    if a.ids:                                        # kiểm tra vài tranh: không đụng tới Khám phá / dọn ảnh
        sys.exit(1 if bad_live else 0)
    approved = {r[0] for r in rows if r[1] == "approved" and not r[3]}
    e_errs, e_notes, counts = check_explore({r[0] for r in rows}, approved, used)
    print(f"\n{'✗' if e_errs else '✓'} Trang Khám phá ({_rel(EXPLORE)}): "
          + ", ".join(f"{k.split('.')[0]} {n}" for k, n in counts.items()))
    for e in e_errs:
        print(f"      LỖI  {e}")
    for n in e_notes:
        print(f"      ·    {n}")
    removed = clean_published(used)
    if removed:
        print(f"\nĐã xoá {len(removed)} bản ảnh cũ không còn dùng: {', '.join(removed)}")
    sys.exit(1 if bad_live or e_errs else 0)


if __name__ == "__main__":
    main()
