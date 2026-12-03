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
from dataclasses import dataclass, field
from pathlib import Path

from .content import CONTENT_ROOT, ROOT, SHOW_DRAFTS, box, find_image, image_aspect, publish

CONTENT_DIR = Path(os.getenv("AURA_CONTENT_DIR") or CONTENT_ROOT / "paintings")


@dataclass
class Detail:
    key: str
    kicker: str
    title: str
    crop: tuple[float, float, float, float]   # vùng ảnh ở mức phóng 2×
    location: str                             # mô tả vị trí trong tranh
    note: str                                 # gợi ý quan sát
    chat_crop: tuple[float, float, float, float] | None = None   # khung ngang khi đính kèm trong chat


@dataclass
class ChatFocus:
    """Ảnh chuyên biệt AURA tự mở trong chat khi tới đúng một câu hỏi của kịch bản (vd thí nghiệm che mắt:
    chỉ để lại vùng khóe miệng). crop = (x0, y0, x1, y1) theo tỉ lệ 0..1 của ảnh gốc."""
    key: str
    badge: str            # huy hiệu trên thẻ (viết hoa khi hiện)
    title: str            # tên vùng ảnh (nút phóng to, tiêu đề bảng phóng to)
    crop: tuple[float, float, float, float]
    caption: str          # lời dẫn quan sát dưới ảnh


@dataclass
class Hotspot:
    n: int
    x: float          # tâm điểm, tỉ lệ 0..1 theo ảnh
    y: float
    detail: str       # key của Detail khi chạm vào


@dataclass
class LookPoint:
    title: str
    text: str


@dataclass
class QuizQuestion:
    text: str
    options: list[str]
    correct: int
    why: list[str]
    why_crop: tuple[float, float, float, float] | None = None
    source: str = ""


@dataclass
class Painting:
    id: str
    title: str
    artist: str
    year: str
    image: str
    aspect: float                      # rộng / cao của ảnh
    tag: str                           # nhãn trên thẻ
    filters: tuple[str, ...]           # thuộc nhóm lọc nào
    read_time: str
    seeing: str
    look_points: list[LookPoint]
    story: str
    word: tuple[str, str]
    footnote: tuple[str, str]          # (trích dẫn, đường dẫn)
    url: str
    teaser: str
    hotspots: list[Hotspot] = field(default_factory=list)
    details: dict[str, Detail] = field(default_factory=dict)
    quiz: list[QuizQuestion] = field(default_factory=list)
    museum: str = ""
    # Nhánh trong kịch bản chatbot (script.json) -> key của Detail để đính kèm ảnh
    chat_branches: dict[str, str] = field(default_factory=dict)
    # Câu hỏi trong kịch bản chatbot -> ảnh chuyên biệt AURA tự mở khi hỏi câu đó (ưu tiên hơn chat_branches)
    chat_focus: dict[str, ChatFocus] = field(default_factory=dict)
    # Câu hỏi nhanh dưới ô chat (giọng người xem hỏi AURA), giúp người mới có chỗ bắt đầu.
    # Nên chọn câu mà kho tư liệu của tranh trả lời được.
    quick_prompts: list[str] = field(default_factory=list)
    # Tên khác người xem hay gõ (tiếng Anh, Pháp, Ý, tên tiếng Việt đặc trưng): để "Hỏi Aura" nhận ra bức
    # tranh và dẫn thẳng tới đây. Tránh tên quá chung (vd "chân dung một người đàn ông").
    aliases: tuple[str, ...] = ()
    # Vùng cắt dùng ở vài chỗ trong app (tuỳ chọn): "teaser" = ảnh mục "Câu hỏi hôm nay" ở trang Khám phá,
    # "welcome" = màn chào, "onboarding" = hướng dẫn lần đầu. Thiếu thì dùng "teaser", rồi chi tiết đầu tiên.
    crops: dict[str, tuple[float, float, float, float]] = field(default_factory=dict)
    image_source: str = ""             # ảnh gốc, tương đối với thư mục dự án (vd content/paintings/x/image.jpg)
    chatbot: dict = field(default_factory=dict)   # cấu hình chatbot riêng của tranh (mục "chatbot", docs/CONTENT.md)

    def crop_for(self, place: str, default=(0.0, 0.0, 1.0, 1.0)) -> tuple[float, float, float, float]:
        if place in self.crops:
            return self.crops[place]
        if "teaser" in self.crops:
            return self.crops["teaser"]
        d = next(iter(self.details.values()), None)
        return d.crop if d else default


# ============================================================================== đọc thư mục

REQUIRED = ("id", "title", "artist")      # ảnh: trường "image" hoặc file image.jpg trong thư mục
DEFAULT_ORDER = 1000
BASE_FILTERS = ["Phục Hưng Ý", "Phục Hưng phương Bắc", "Nổi tiếng", "Viên ngọc ẩn"]
LOAD_PROBLEMS: list[str] = []          # lỗi khi đọc (in ra lúc khởi động; tools/check_content.py báo chi tiết)


def _tup(x, n: int | None = None) -> tuple:
    t = tuple(x) if isinstance(x, (list, tuple)) else ()
    if n is not None and len(t) != n:
        raise ValueError(f"cần {n} giá trị, có {len(t)}: {x!r}")
    return t


def _image_for(pid: str, d: dict, folder: Path) -> tuple[str, Path, Path]:
    """(đường dẫn trong assets/ để app hiển thị, file đó, ảnh gốc) của ảnh trong thư mục tranh."""
    src = find_image(folder, d.get("image") or "")
    if not src:
        raise FileNotFoundError(f"không thấy ảnh (image: {d.get('image')!r}, cũng không có image.jpg trong thư mục)")
    rel, path = publish(src, "paintings", pid)
    return rel, path, src


def painting_from_dict(d: dict, folder: Path) -> Painting:
    pid = folder.name
    missing = [k for k in REQUIRED if not d.get(k)]
    if missing:
        raise ValueError(f"thiếu trường bắt buộc {missing}")
    if d["id"] != pid:
        raise ValueError(f"id trong painting.json ({d['id']!r}) phải trùng tên thư mục ({pid!r})")
    image, img_path, src = _image_for(pid, d, folder)
    details = {}
    for k, v in (d.get("details") or {}).items():
        details[k] = Detail(key=v.get("key", k), kicker=v.get("kicker", "Nhìn kỹ một chút"), title=v["title"],
                            crop=_tup(v["crop"], 4), location=v.get("location", ""), note=v.get("note", ""),
                            chat_crop=_tup(v["chat_crop"], 4) if v.get("chat_crop") else None)
    focus = {}
    for q, v in (d.get("chat_focus") or {}).items():
        focus[q] = ChatFocus(key=v["key"], badge=v.get("badge", ""), title=v.get("title", ""), crop=_tup(v["crop"], 4),
                             caption=v.get("caption", ""))
    return Painting(
        id=pid, title=d["title"], artist=d["artist"], year=str(d.get("year", "")),
        image=image, aspect=image_aspect(img_path, d.get("aspect")),
        tag=d.get("tag", ""), filters=_tup(d.get("filters")), read_time=d.get("read_time", ""),
        seeing=d.get("seeing", ""),
        look_points=[LookPoint(x["title"], x["text"]) for x in d.get("look_points") or []],
        story=d.get("story", ""),
        word=_tup(d.get("word") or ("", ""), 2), footnote=_tup(d.get("footnote") or ("", ""), 2),
        url=d.get("url", ""), teaser=d.get("teaser", ""),
        hotspots=[Hotspot(int(h["n"]), float(h["x"]), float(h["y"]), h["detail"]) for h in d.get("hotspots") or []],
        details=details,
        quiz=[QuizQuestion(text=x["text"], options=list(x["options"]), correct=int(x["correct"]), why=list(x.get("why") or []),
                           why_crop=_tup(x["why_crop"], 4) if x.get("why_crop") else None, source=x.get("source", ""))
              for x in d.get("quiz") or []],
        museum=d.get("museum", ""),
        chat_branches=dict(d.get("chat_branches") or {}), chat_focus=focus,
        quick_prompts=list(d.get("quick_prompts") or []), aliases=_tup(d.get("aliases")),
        crops={k: b for k, v in (d.get("crops") or {}).items() if (b := box(v))},
        image_source=src.relative_to(ROOT).as_posix() if src.is_relative_to(ROOT) else str(src),
        chatbot=d.get("chatbot") if isinstance(d.get("chatbot"), dict) else {},
    )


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
