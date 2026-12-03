"""
Đồng bộ khối meta.artwork (dữ liệu nhận diện tác phẩm + mọi vùng zoom/crop) của từng kịch bản với painting.json.

    python -m Chatbot.sync_artwork            # ghi lại meta.artwork của mọi kịch bản có tranh tương ứng trong app
    python -m Chatbot.sync_artwork --check    # chỉ báo kịch bản nào đang lệch (không ghi), thoát mã 1 nếu có

content/paintings/<id>/painting.json (đọc qua aura/data.py) là nguồn duy nhất của tọa độ (details, chat_crop,
chat_focus, hotspots) và tên/ảnh tranh: sửa tọa độ ở đó rồi chạy lệnh này.
Đường dẫn ảnh (image.file) chỉ để tham khảo: chỉ khác đường dẫn thì vẫn tính là khớp, không ghi lại kịch bản
(ghi lại kịch bản đổi dấu vân tay của nó, làm mất các cuộc trò chuyện người dùng đã lưu về bức tranh đó). Các dữ kiện viết tay trong JSON (title_original, artist_dates, medium, dimensions_cm,
inventory, visual_signature) được giữ nguyên. Quy ước tọa độ: (x0, y0, x1, y1) theo tỉ lệ 0..1 của ảnh gốc,
gốc ở góc trên-trái.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FACT_KEYS = ("title_original", "artist_dates", "medium", "dimensions_cm", "inventory", "visual_signature")


def _palette(path: Path, n: int = 6) -> list:
    from PIL import Image
    im = Image.open(path).convert("RGB")
    im.thumbnail((200, 200))
    q = im.quantize(colors=n, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()[: n * 3]
    counts = sorted(q.getcolors(), reverse=True)
    total = sum(c for c, _ in counts)
    return [{"hex": "#%02x%02x%02x" % tuple(pal[i * 3: i * 3 + 3]), "share": round(c / total, 3)}
            for c, i in counts]


def artwork(p, facts: dict) -> dict:
    from PIL import Image
    path = ROOT / "assets" / p.image
    w, h = Image.open(path).size
    box = lambda c: {"x0": c[0], "y0": c[1], "x1": c[2], "y1": c[3]}                        # noqa: E731
    px = lambda c: {"x0": round(c[0] * w), "y0": round(c[1] * h),                          # noqa: E731
                    "x1": round(c[2] * w), "y1": round(c[3] * h)}
    branches_of: dict = {}
    for b, k in p.chat_branches.items():
        branches_of.setdefault(k, []).append(b)
    hot = {hs.detail: {"n": hs.n, "x": hs.x, "y": hs.y} for hs in p.hotspots}
    out = {"app_painting_id": p.id, "title_vi": p.title}
    out.update({k: facts.get(k, "") for k in FACT_KEYS[:2]})
    out.update({"aliases": list(p.aliases), "artist": p.artist, "date": p.year})
    out.update({k: facts.get(k, "") for k in FACT_KEYS[2:5]})
    out.update({
        "museum": p.museum,
        "source_url": p.url,
        "image": {"file": p.image_source or "assets/" + p.image, "width_px": w, "height_px": h, "aspect": round(w / h, 4),
                  "sha1": hashlib.sha1(path.read_bytes()).hexdigest()},
        "recognition": {
            "method": "SIFT: điểm đặc trưng của ảnh gốc tính sẵn trong aura/scan_refs.npz "
                      "(chạy lại `python -m aura.vision` mỗi khi đổi ảnh)",
            "scan_ref_id": p.id,
            "dominant_colors": _palette(path),
            "visual_signature": facts.get("visual_signature", []),
        },
        "crop_convention": "(x0, y0, x1, y1) theo tỉ lệ 0..1 của ảnh gốc, gốc tọa độ ở góc trên-trái; "
                           "crop_px là cùng vùng đó tính bằng điểm ảnh của tệp ảnh trong app",
        "visual_details": [
            {"key": k, "title": d.title, "crop": box(d.crop), "crop_px": px(d.crop),
             "chat_crop": box(d.chat_crop) if d.chat_crop else None,
             "location": d.location, "observe": d.note, "hotspot": hot.get(k),
             "branches": branches_of.get(k, [])}
            for k, d in p.details.items()],
        "chat_focus": [
            {"question": q, "key": f.key, "badge": f.badge, "title": f.title, "crop": box(f.crop),
             "crop_px": px(f.crop), "caption": f.caption}
            for q, f in p.chat_focus.items()],
    })
    return out


def _with_artwork(meta: dict, block: dict) -> dict:
    """Đặt meta.artwork ngay sau starter_prompts (hoặc entry_point), giữ nguyên thứ tự các khóa khác."""
    out, placed = {}, False
    anchor = "starter_prompts" if "starter_prompts" in meta else "entry_point"
    for k, v in meta.items():
        if k == "artwork":
            continue
        out[k] = v
        if k == anchor:
            out["artwork"], placed = block, True
    if not placed:
        out["artwork"] = block
    return out


def _same(old, new) -> bool:
    """So hai khối artwork, bỏ qua image.file (chỗ để ảnh có thể đổi mà ảnh không đổi)."""
    def strip(b):
        b = json.loads(json.dumps(b or {}))
        (b.get("image") or {}).pop("file", None)
        return b
    return strip(old) == strip(new)


def sync(check: bool = False) -> int:
    sys.path.insert(0, str(ROOT))
    from aura.data import ALL_PAINTINGS
    from Chatbot.library import PaintingLibrary
    lib = PaintingLibrary()
    stale = 0
    for p in ALL_PAINTINGS:
        try:
            info = lib.resolve(p.id)
        except KeyError:
            continue                                   # tranh chưa có kịch bản riêng
        raw = info.path.read_bytes().decode("utf-8")
        nl = "\r\n" if "\r\n" in raw else "\n"
        data = json.loads(raw)
        old = data["meta"].get("artwork") or {}
        facts = {k: old.get(k) for k in FACT_KEYS}
        if not facts["visual_signature"]:              # khi đã đồng bộ, chữ ký thị giác nằm trong recognition
            facts["visual_signature"] = (old.get("recognition") or {}).get("visual_signature") or []
        block = artwork(p, facts)
        if _same(data["meta"].get("artwork"), block):
            print(f"  {info.path.parent.name}/{info.path.name}: khớp")
            continue
        stale += 1
        missing = [k for k in FACT_KEYS if not facts.get(k)]
        note = f" (thiếu dữ kiện viết tay: {', '.join(missing)})" if missing else ""
        if check:
            print(f"  {info.path.parent.name}/{info.path.name}: LỆCH so với painting.json{note}")
            continue
        data["meta"] = _with_artwork(data["meta"], block)
        text = json.dumps(data, ensure_ascii=False, indent=2) + ("\n" if raw.endswith(("\n", "\r\n")) else "")
        info.path.write_bytes(text.replace("\n", nl).encode("utf-8"))
        print(f"  {info.path.parent.name}/{info.path.name}: đã cập nhật{note}")
    return stale


if __name__ == "__main__":
    only_check = "--check" in sys.argv
    n = sync(check=only_check)
    sys.exit(1 if only_check and n else 0)
