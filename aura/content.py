"""Thư mục content/ là nơi DUY NHẤT chứa nội dung của AURA. Module này lo phần dùng chung:
đường dẫn, đọc/ghi JSON, và đưa ảnh từ content/ sang assets/ để app hiển thị.

    content/
    ├── paintings/<id>/    mỗi bức tranh một thư mục        (aura/data.py đọc)
    └── explore/           trang Khám phá + ảnh minh hoạ    (aura/topics.py đọc)

Xem docs/CONTENT.md. Kiểm tra cả kho trước khi đưa lên: python tools/check_content.py

ẢNH
Ảnh gốc nằm trong content/. App web chỉ phát được file trong assets/, nên mỗi ảnh có một "bản phát hành"
assets/<nhóm>/<tên>.<mã>.jpg, trong đó <mã> = 8 ký tự đầu mã sha1 của ảnh gốc:
- tools/check_content.py tạo bản phát hành (thu nhỏ; ảnh Khám phá có thêm bản nhỏ cho thẻ ở <nhóm>/thumb/).
  Thư mục assets/paintings/ và assets/explore/ do công cụ tạo: không sửa tay.
- Lúc chạy, app tính <mã> rồi dùng bản phát hành có sẵn. Chưa có (quên chạy công cụ) thì chép nguyên ảnh gốc.
Thay ảnh gốc thì <mã> đổi nên tên file đổi: app không bao giờ dùng nhầm bản cũ (kể cả bản trình duyệt đã lưu),
và không phụ thuộc giờ sửa file (git không giữ giờ sửa file).
Tranh còn có ảnh thẻ assets/paintings/w400/<id>.<mã>.webp (rộng 400 px, ~20 KB) cho thẻ ở Kho tranh: cũng do
tools/check_content.py tạo; chưa có thì thẻ dùng bản phát hành như trước (xem card_image).
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_ROOT = Path(os.getenv("AURA_CONTENT_ROOT") or ROOT / "content")
ASSETS_DIR = ROOT / "assets"
SHOW_DRAFTS = os.getenv("AURA_SHOW_DRAFTS") == "1"       # 1 = hiện cả tranh nháp (xem thử trên máy mình)
IMAGE_EXTS = (".jpg", ".jpeg", ".png", ".webp")


def read_json(path: Path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def dumps(data) -> str:
    """JSON dễ đọc cho người sửa tay: thụt 2 dấu cách, giữ nguyên tiếng Việt, mảng số ngắn (tọa độ) trên một dòng."""
    text = json.dumps(data, ensure_ascii=False, indent=2)
    return re.sub(r"\[\s*(-?[\d.]+(?:,\s*-?[\d.]+)*)\s*\]",
                  lambda m: "[" + ", ".join(x.strip() for x in m.group(1).split(",")) + "]", text) + "\n"


def sha8(path: Path) -> str:
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:8]


def find_image(folder: Path, name: str = "") -> Path | None:
    """Ảnh gốc trong thư mục: file `name` nếu có, không thì image.jpg / .jpeg / .png / .webp."""
    name = Path(str(name or "").replace("\\", "/")).name
    cands = ([folder / name] if name else []) + [folder / f"image{e}" for e in IMAGE_EXTS]
    return next((c for c in cands if c.is_file()), None)


def published(group: str, stem: str, src: Path) -> str:
    """Tên bản phát hành (tương đối với assets/) mà tools/check_content.py tạo cho ảnh gốc src."""
    return f"{group}/{stem}.{sha8(src)}.jpg"


def publish(src: Path, group: str, stem: str) -> tuple[str, Path]:
    """Đường dẫn (tương đối với assets/) để app hiển thị ảnh gốc src, và file tương ứng trên đĩa.
    Dùng bản phát hành nếu đã có; chưa có thì chép nguyên ảnh gốc (không bao giờ ghi đè file đã có)."""
    rel = published(group, stem, src)
    if (ASSETS_DIR / rel).is_file():
        return rel, ASSETS_DIR / rel
    ext = src.suffix.lower()
    rel = rel[:-4] + (".jpg" if ext == ".jpeg" else ext)
    dest = ASSETS_DIR / rel
    if not dest.is_file():
        try:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dest)
        except OSError as e:                  # thư mục chỉ đọc
            raise FileNotFoundError(f"không chép được ảnh sang assets/: {e}") from e
        print(f"[aura] {src.relative_to(ROOT).as_posix() if src.is_relative_to(ROOT) else src}: chưa có bản "
              f"thu nhỏ, tạm dùng nguyên ảnh gốc. Chạy: python tools/check_content.py", file=sys.stderr)
    return rel, dest


def thumb(rel: str) -> str:
    """Bản nhỏ cho thẻ (<nhóm>/thumb/<tên>) nếu công cụ đã tạo, không thì dùng chính ảnh."""
    group, _, name = rel.partition("/")
    t = f"{group}/thumb/{name}"
    return t if name and (ASSETS_DIR / t).is_file() else rel


CARD_W = 400        # bề rộng ảnh thẻ tranh (WebP): thẻ Kho tranh rộng tối đa ~250 px, điện thoại ~170 px


def card_rel(rel: str) -> str:
    """Tên ảnh thẻ (tương đối với assets/) của bản phát hành rel:
    paintings/<id>.<mã>.jpg -> paintings/w400/<id>.<mã>.webp (tools/check_content.py tạo)."""
    group, _, name = rel.partition("/")
    return f"{group}/w{CARD_W}/{name.rsplit('.', 1)[0]}.webp"


def card_image(rel: str) -> str:
    """Ảnh cho thẻ ở Kho tranh: bản WebP nhỏ nếu đã có, không thì chính ảnh (như trước)."""
    t = card_rel(rel)
    return t if "/" in rel and (ASSETS_DIR / t).is_file() else rel


def image_aspect(path: Path, given=None, default: float = 0.75) -> float:
    """Tỉ lệ rộng / cao: lấy số ghi trong JSON; thiếu thì đo ảnh (cần Pillow); không đo được thì dùng mặc định."""
    if isinstance(given, (int, float)) and given > 0:
        return float(given)
    try:
        from PIL import Image
        with Image.open(path) as im:
            return im.size[0] / im.size[1]
    except Exception:                          # noqa: BLE001  (máy chủ không có Pillow)
        return default


def box(x) -> tuple[float, float, float, float] | None:
    """[x0, y0, x1, y1] trong 0..1 -> tuple; sai khuôn -> None."""
    if isinstance(x, (list, tuple)) and len(x) == 4 and all(isinstance(v, (int, float)) for v in x):
        x0, y0, x1, y1 = (float(v) for v in x)
        if 0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1:
            return x0, y0, x1, y1
    return None
