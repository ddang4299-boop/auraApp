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

import sys

from .catalog import (BASE_FILTERS, CATALOG, CONTENT_DIR, load_paintings)  # noqa: F401  (tên cũ vẫn dùng được)
from .model import (DEFAULT_ORDER, REQUIRED, ChatFocus, Detail, Hotspot, LookPoint, Painting,  # noqa: F401
                    QuizQuestion, painting_from_dict)

# Nguồn dữ liệu: catalog.db nếu có và khớp, không thì đọc thẳng thư mục (aura/catalog.py). Hai nguồn cho cùng kết quả.
LOAD_PROBLEMS: list[str] = CATALOG.problems   # lỗi khi đọc (in ra lúc khởi động; tools/check_content.py báo chi tiết)

ALL_PAINTINGS: tuple[Painting, ...] = CATALOG.all_paintings()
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
FILTERS = CATALOG.list_filters()
# id tranh -> id tranh gợi ý tiếp theo (màn Kết quả): đi vòng qua cả kho
NEXT_STORY: dict[str, str] = {p.id: CATALOG.next_story(p.id) for p in ALL_PAINTINGS}

# Nội dung trang Khám phá (thời Phục Hưng) nằm trong content/explore/ (aura/topics.py đọc)

FEELINGS = [("😶", "Chưa kết nối"), ("🙂", "Ít kết nối"), ("😊", "Có chút kết nối"),
            ("🥰", "Thấy đồng cảm"), ("😍", "Rất đồng cảm")]
