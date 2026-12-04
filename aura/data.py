"""Dữ liệu tranh của AURA: ĐỌC TỪ THƯ MỤC content/paintings/, không viết trong code.

THÊM MỘT BỨC TRANH = THÊM MỘT THƯ MỤC, không sửa file code nào:

    content/paintings/<id>/
        painting.json        thông tin tranh, chi tiết + tọa độ, quiz, câu hỏi nhanh ... (xem docs/CONTENT.md)
        image.jpg            ảnh tranh (bản thu nhỏ để app hiển thị nằm ở assets/paintings/, xem aura/content.py)
        script.json          (tuỳ chọn) kịch bản hội thoại Socratic; không có thì dùng engine chung
        script.hints.json    (tuỳ chọn) chip gợi ý cho kịch bản
        sources.json, brief.json ...  tư liệu biên soạn (app không đọc)

App chỉ hiện tranh có "status": "approved" (đặt biến môi trường AURA_SHOW_DRAFTS=1 để xem cả bản nháp).
Thứ tự trong Kho tranh theo "order" (nhỏ trước), rồi theo tên. Kiểm tra cả kho: python tools/check_content.py

Tranh đầu tiên (order nhỏ nhất) là tranh mặc định: màn chào, hướng dẫn lần đầu dùng ảnh của nó.
Các màn hình dùng các tên dưới đây (PAINTINGS, ALL_PAINTINGS, FEATURED, GRID, FILTERS, NEXT_STORY, DEFAULT_ID,
DEFAULT_PAINTING, FEELINGS và các dataclass).
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from .content import CONTENT_ROOT, SHOW_DRAFTS
from .model import (DEFAULT_ORDER, REQUIRED, ChatFocus, Detail, Hotspot, LookPoint, Painting,  # noqa: F401
                    QuizQuestion, painting_from_dict)

CONTENT_DIR = Path(os.getenv("AURA_CONTENT_DIR") or CONTENT_ROOT / "paintings")
BASE_FILTERS = ["Phục Hưng Ý", "Phục Hưng phương Bắc", "Nổi tiếng", "Viên ngọc ẩn"]
LOAD_PROBLEMS: list[str] = []          # lỗi khi đọc (in ra lúc khởi động; tools/check_content.py báo chi tiết)


def load_paintings(content_dir: Path = CONTENT_DIR, show_drafts: bool = SHOW_DRAFTS,
                   problems: list | None = None) -> list[Painting]:
    """Đọc mọi content/paintings/*/painting.json. Một bức lỗi thì bỏ qua bức đó (ghi vào problems), không làm sập app."""
    problems = LOAD_PROBLEMS if problems is None else problems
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


ALL_PAINTINGS: tuple[Painting, ...] = tuple(load_paintings())
for _p in LOAD_PROBLEMS:
    print(f"[aura.data] Bỏ qua tranh lỗi: {_p}", file=sys.stderr)
if not ALL_PAINTINGS:
    raise RuntimeError(f"Không có tranh nào (status approved) trong {CONTENT_DIR}. "
                       "Chạy python tools/check_content.py để xem lỗi.")

PAINTINGS: dict[str, Painting] = {p.id: p for p in ALL_PAINTINGS}
DEFAULT_PAINTING = ALL_PAINTINGS[0]     # order nhỏ nhất: màn chào, hướng dẫn lần đầu dùng làm ảnh minh hoạ
DEFAULT_ID = DEFAULT_PAINTING.id        # cũng dùng khi đường dẫn có id tranh không hợp lệ
FEATURED = list(ALL_PAINTINGS)
GRID = list(ALL_PAINTINGS)
# Tab lọc ở Kho tranh: "Tất cả" + các nhóm có sẵn + nhóm mới xuất hiện trong painting.json (tự thêm)
FILTERS = ["Tất cả"] + BASE_FILTERS + sorted({f for p in ALL_PAINTINGS for f in p.filters} - set(BASE_FILTERS))
# id tranh -> id tranh gợi ý tiếp theo (màn Kết quả): đi vòng qua cả kho
NEXT_STORY: dict[str, str] = {p.id: ALL_PAINTINGS[(i + 1) % len(ALL_PAINTINGS)].id
                              for i, p in enumerate(ALL_PAINTINGS)}

# Nội dung trang Khám phá (thời Phục Hưng) nằm trong content/explore/ (aura/topics.py đọc)

FEELINGS = [("😶", "Chưa kết nối"), ("🙂", "Ít kết nối"), ("😊", "Có chút kết nối"),
            ("🥰", "Thấy đồng cảm"), ("😍", "Rất đồng cảm")]
