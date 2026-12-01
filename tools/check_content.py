"""
Kiểm tra TOÀN BỘ kho tranh trong content/paintings/ trước khi deploy, và chuẩn bị ảnh cho app.

    python tools/check_content.py              # kiểm tra mọi thư mục tranh (kể cả bản nháp)
    python tools/check_content.py mona-lisa    # một vài tranh
    python tools/check_content.py --sims 200   # mô phỏng kịch bản kỹ hơn (mặc định 60 lượt mỗi kịch bản)

Làm gì:
  1. painting.json: đúng cú pháp, đủ trường, id trùng tên thư mục, tọa độ chi tiết trong khoảng 0..1, hotspot / quiz /
     chat_branches / chat_focus trỏ đúng chỗ, tên gọi khác (aliases) không trùng giữa các tranh.
  2. Ảnh: có ảnh; ảnh lấy từ thư mục tranh được thu nhỏ (cạnh dài 1400 px) rồi đặt vào assets/paintings/<id>.jpg
     để app tải nhanh; ghi "aspect" vào painting.json nếu thiếu (máy chủ không cần Pillow).
  3. script.json (nếu có): chạy tools/qa_script.py (cấu trúc, đồ thị, mô phỏng engine, văn phong).
  4. Tóm tắt: những tranh app SẼ HIỆN (status approved), bản nháp, tranh nào chạy kịch bản riêng / engine chung.
Thoát mã 1 nếu có lỗi ở tranh approved (để chặn deploy).
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
CONTENT = ROOT / "content" / "paintings"
ASSETS = ROOT / "assets"
MAX_SIDE = 1400
STATUSES = {"approved", "draft", "archived"}


def qa_module():
    spec = importlib.util.spec_from_file_location("qa_script", ROOT / "tools" / "qa_script.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def box_ok(b) -> bool:
    return (isinstance(b, (list, tuple)) and len(b) == 4 and all(isinstance(v, (int, float)) for v in b)
            and 0 <= b[0] < b[2] <= 1 and 0 <= b[1] < b[3] <= 1)


def prepare_image(folder: Path, d: dict, errs: list, notes: list) -> None:
    pid = folder.name
    img = str(d.get("image") or "").replace("\\", "/")
    if img and (ASSETS / img).is_file() and not img.startswith("paintings/"):
        path = ASSETS / img                               # ảnh cũ trong assets/images: giữ nguyên
    else:
        cands = ([folder / Path(img).name] if img else []) + [folder / f"image{e}" for e in (".jpg", ".jpeg", ".png", ".webp")]
        src = next((c for c in cands if c.is_file()), None)
        if not src:
            errs.append("không có ảnh (trường image hoặc file image.jpg trong thư mục)")
            return
        path = ASSETS / "paintings" / f"{pid}.jpg"
        try:
            from PIL import Image
            if not path.is_file() or path.stat().st_mtime < src.stat().st_mtime:
                with Image.open(src) as im:
                    im = im.convert("RGB")
                    im.thumbnail((MAX_SIDE, MAX_SIDE))
                    path.parent.mkdir(parents=True, exist_ok=True)
                    im.save(path, "JPEG", quality=88, optimize=True)
                notes.append(f"ảnh -> assets/paintings/{pid}.jpg ({path.stat().st_size // 1024} KB)")
        except ImportError:
            notes.append("chưa cài Pillow: app sẽ chép nguyên ảnh gốc (nặng)")
            return
    try:
        from PIL import Image
        with Image.open(path) as im:
            w, h = im.size
        from_folder = path.parent.name == "paintings"            # ảnh lấy từ thư mục tranh: tỉ lệ tính từ file
        if not isinstance(d.get("aspect"), (int, float)) or (from_folder and abs(d["aspect"] - w / h) > 0.005):
            d["aspect"] = round(w / h, 4)
            (folder / "painting.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            notes.append(f"đã ghi aspect = {d['aspect']} (từ ảnh {w}x{h})")
        elif abs(d["aspect"] - w / h) > 0.02:
            errs.append(f"aspect = {d['aspect']} lệch với ảnh thật ({w}x{h} = {w / h:.4f})")
    except ImportError:
        pass


def check_painting(folder: Path, aliases: dict) -> tuple[dict | None, list, list]:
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
    for a in [d.get("title", "")] + list(d.get("aliases") or []):
        if a:
            aliases[a.strip().lower()].append(folder.name)
    prepare_image(folder, d, errs, notes)
    return d, errs, notes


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
    rows, bad_live = [], 0
    for f in folders:
        d, errs, notes = check_painting(f, aliases)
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
        if status == "approved" and errs:
            bad_live += 1
        rows.append((f.name, status, mode, errs, notes))
    for al, ids in aliases.items():
        if len(set(ids)) > 1:
            for r in rows:
                if r[0] in ids:
                    r[3].append(f"tên / alias '{al}' trùng với tranh {sorted(set(ids) - {r[0]})}")
    print(f"Kho tranh: {len(rows)} thư mục trong {CONTENT.relative_to(ROOT)}\n")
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
    sys.exit(1 if bad_live else 0)


if __name__ == "__main__":
    main()
