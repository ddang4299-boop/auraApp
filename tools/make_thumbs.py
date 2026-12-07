"""
Tạo ảnh WebP cỡ nhỏ cho từng bức tranh vào build/ (CHUẨN BỊ cho kho lớn; app CHƯA dùng các file này).
Ảnh thẻ w400 mà app ĐANG dùng ở Kho tranh do tools/check_content.py tạo trong assets/paintings/w400/.

    python tools/make_thumbs.py                     # mọi thư mục trong content/paintings -> build/images/
    python tools/make_thumbs.py --jobs 4            # số tiến trình song song (mặc định: số nhân CPU)
    python tools/make_thumbs.py --content X --out Y # kho / thư mục ra khác (vd kho giả để đo)

Mỗi bức 2 bản, tên kèm mã ảnh gốc (8 ký tự sha1, giống bản phát hành trong assets/) nên thay ảnh là đổi tên:
    build/images/paintings/<id>.<mã>.w400.webp     rộng 400 px: thẻ ở Kho tranh, danh sách, tranh nổi bật
    build/images/paintings/<id>.<mã>.w1600.webp    cạnh dài 1600 px: xem lớn, phóng to
Không phóng to ảnh nhỏ hơn cỡ đích. Build tăng dần: bản đã có thì bỏ qua; bản cũ của cùng bức (mã khác) bị xoá.
build/images/manifest.json liệt kê mọi file (cỡ, dung lượng) để sau này đưa lên kho ảnh (xem docs/DE_XUAT_ANH.md).
build/ nằm trong .gitignore: không commit. Cần Pillow (máy chủ không cần chạy công cụ này).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from aura.content import CONTENT_ROOT, find_image, sha8  # noqa: E402

CONTENT_DIR = Path(os.getenv("AURA_CONTENT_DIR") or CONTENT_ROOT / "paintings")
OUT_DIR = ROOT / "build" / "images"
# tên bản -> (cách giới hạn cỡ, số px, chất lượng WebP)
SIZES = {"w400": ("width", 400, 78), "w1600": ("long", 1600, 82)}


def _target(size: tuple[int, int], how: str, px: int) -> tuple[int, int]:
    w, h = size
    k = px / w if how == "width" else px / max(w, h)
    if k >= 1:                                          # không phóng to
        return w, h
    return max(1, round(w * k)), max(1, round(h * k))


def make_one(job: tuple[str, str, str]) -> dict:
    """Một bức: tạo các bản còn thiếu. Chạy trong tiến trình con."""
    from PIL import Image
    pid, src_s, out_s = job
    src, out = Path(src_s), Path(out_s)
    code = sha8(src)
    rec = {"id": pid, "src": src.relative_to(ROOT).as_posix() if src.is_relative_to(ROOT) else str(src),
           "src_bytes": src.stat().st_size, "sha8": code, "files": {}, "made": 0}
    with Image.open(src) as im0:
        im0.load()
        rec["src_size"] = list(im0.size)
        base = None
        for name, (how, px, q) in SIZES.items():
            path = out / f"{pid}.{code}.{name}.webp"
            if not path.is_file():
                if base is None:
                    base = im0.convert("RGB")
                img = base.copy()
                tw, th = _target(img.size, how, px)
                if (tw, th) != img.size:
                    img = img.resize((tw, th), Image.Resampling.LANCZOS)
                tmp = path.with_suffix(".tmp")
                img.save(tmp, "WEBP", quality=q, method=6)
                os.replace(tmp, path)                   # không để lại file dở dang nếu bị ngắt
                rec["made"] += 1
            with Image.open(path) as im:
                rec["files"][name] = {"file": path.name, "size": list(im.size), "bytes": path.stat().st_size}
    for old in out.glob(f"{pid}.*.webp"):               # bản của ảnh gốc cũ
        parts = old.name.split(".")
        if len(parts) == 4 and parts[0] == pid and parts[1] != code:
            old.unlink()
    return rec


def run(content_dir: Path = CONTENT_DIR, out_dir: Path = OUT_DIR, jobs: int | None = None) -> dict:
    try:
        import PIL  # noqa: F401
    except ImportError:
        sys.exit("Cần Pillow: pip install pillow")
    t0 = time.perf_counter()
    out = Path(out_dir) / "paintings"
    out.mkdir(parents=True, exist_ok=True)
    work, skipped = [], []
    for folder in sorted(p for p in Path(content_dir).iterdir() if (p / "painting.json").is_file()):
        try:
            d = json.loads((folder / "painting.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            d = {}
        src = find_image(folder, d.get("image") or "")
        if src:
            work.append((folder.name, str(src), str(out)))
        else:
            skipped.append(folder.name)
    with ProcessPoolExecutor(max_workers=jobs or os.cpu_count()) as ex:
        recs = list(ex.map(make_one, work, chunksize=4))
    keep = {r["id"] for r in recs}
    for f in out.glob("*.webp"):                        # bức đã bị xoá khỏi content/
        if f.name.split(".")[0] not in keep:
            f.unlink()
    total = {name: sum(r["files"][name]["bytes"] for r in recs) for name in SIZES}
    manifest = {"generated_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "sizes": {k: list(v) for k, v in SIZES.items()},
                "paintings": {r["id"]: {k: v for k, v in r.items() if k not in ("id", "made")} for r in recs},
                "totals_bytes": {"originals": sum(r["src_bytes"] for r in recs), **total}}
    (Path(out_dir) / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"paintings": len(recs), "made_files": sum(r["made"] for r in recs), "skipped": skipped,
            "seconds": round(time.perf_counter() - t0, 1), "totals_bytes": manifest["totals_bytes"]}


def main() -> int:
    ap = argparse.ArgumentParser(description="Tạo ảnh WebP w400 / w1600 cho kho tranh (xem đầu file)")
    ap.add_argument("--content", type=Path, default=CONTENT_DIR)
    ap.add_argument("--out", type=Path, default=OUT_DIR)
    ap.add_argument("--jobs", type=int, default=None)
    a = ap.parse_args()
    r = run(a.content, a.out, a.jobs)
    mb = lambda b: f"{b / 2**20:.1f} MB"                # noqa: E731
    t = r["totals_bytes"]
    print(f"{r['paintings']} bức · tạo mới {r['made_files']} file · {r['seconds']} s -> {a.out}")
    print(f"  ảnh gốc {mb(t['originals'])} · w1600 {mb(t['w1600'])} · w400 {mb(t['w400'])}")
    if r["skipped"]:
        print(f"  bỏ qua (không có ảnh): {', '.join(r['skipped'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
