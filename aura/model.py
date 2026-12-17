"""Kiểu dữ liệu của một bức tranh và cách dựng nó từ painting.json (không đọc thư mục, không có trạng thái chung).
aura/data.py (đọc thư mục lúc chạy) và tools/build_catalog.py (dựng catalog.db) cùng dùng module này.
Xem docs/CONTENT.md cho ý nghĩa từng trường."""
from __future__ import annotations

import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

from .content import ROOT, box, card_image, find_image, image_aspect, publish, published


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
    # vùng cần "chỉ ra" trên ảnh (khoanh vàng), cùng hệ toạ độ 0..1 của ảnh gốc; vd đôi chân Icarus giữa toàn cảnh
    marks: tuple[tuple[float, float, float, float], ...] = ()


@dataclass
class Region:
    """Một vùng tranh người xem có thể cắt ra để hỏi AURA ngay trong chat (bấm ảnh trong chat, screens/region_ask.py).
    Thêm vào các chi tiết (Detail) đã có: những chỗ người xem hay thắc mắc (biểu tượng, đồ vật lạ, nhân vật phụ,
    chữ viết, phong cảnh...). crop = (x0, y0, x1, y1) theo tỉ lệ 0..1 của ảnh gốc."""
    key: str
    title: str
    crop: tuple[float, float, float, float]
    location: str = ""                        # vùng nằm ở đâu, trong đó thấy gì (chỉ điều nhìn thấy được)
    questions: list[str] = field(default_factory=list)   # câu hỏi nhanh người xem hay thắc mắc về vùng này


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
    # Ảnh nhỏ cho thẻ ở Kho tranh (WebP rộng 400 px, tools/check_content.py tạo); rỗng / chưa có = dùng image.
    # Chỉ dùng cho thẻ: xem lớn, phóng chi tiết, quiz, Scan vẫn dùng image.
    card: str = ""
    title_en: str = ""                 # tên gốc / tên tiếng Anh phổ biến (vd "The Last Supper"); hiện to, tên Việt ở dưới
    # Vùng hỏi thêm trong chat (ngoài details): xem Region
    regions: list[Region] = field(default_factory=list)

    @property
    def title_sub(self) -> str:
        """Tên tiếng Việt hiện dưới tên gốc; rỗng khi hai tên như nhau (vd "Mona Lisa")."""
        return self.title if self.title_en and self.title_en.casefold() != self.title.casefold() else ""

    @property
    def name(self) -> str:
        """Tên chính để hiện: tên gốc tiếng Anh nếu có, không thì tên tiếng Việt."""
        return self.title_en or self.title

    def crop_for(self, place: str, default=(0.0, 0.0, 1.0, 1.0)) -> tuple[float, float, float, float]:
        if place in self.crops:
            return self.crops[place]
        if "teaser" in self.crops:
            return self.crops["teaser"]
        d = next(iter(self.details.values()), None)
        return d.crop if d else default


# ============================================================================== painting.json -> Painting

REQUIRED = ("id", "title", "artist")      # ảnh: trường "image" hoặc file image.jpg trong thư mục
DEFAULT_ORDER = 1000


def _tup(x, n: int | None = None) -> tuple:
    t = tuple(x) if isinstance(x, (list, tuple)) else ()
    if n is not None and len(t) != n:
        raise ValueError(f"cần {n} giá trị, có {len(t)}: {x!r}")
    return t


def _image_for(pid: str, d: dict, folder: Path) -> tuple[str, Path, Path]:
    """(đường dẫn trong assets/ để app hiển thị, file đó, ảnh gốc). Có thể chép ảnh gốc sang assets/ (xem publish)."""
    src = find_image(folder, d.get("image") or "")
    if not src:
        raise FileNotFoundError(f"không thấy ảnh (image: {d.get('image')!r}, cũng không có image.jpg trong thư mục)")
    rel, path = publish(src, "paintings", pid)
    return rel, path, src


def image_name_only(pid: str, d: dict, folder: Path) -> tuple[str, Path, Path]:
    """Như _image_for nhưng KHÔNG chép gì sang assets/: chỉ tính tên bản phát hành (dùng khi kiểm tra / build catalog)."""
    src = find_image(folder, d.get("image") or "")
    if not src:
        raise FileNotFoundError(f"không thấy ảnh (image: {d.get('image')!r}, cũng không có image.jpg trong thư mục)")
    return published("paintings", pid, src), src, src


def painting_from_dict(d: dict, folder: Path, image_for=_image_for) -> Painting:
    """painting.json (đã đọc) -> Painting. image_for: cách lấy ảnh (mặc định có thể chép ảnh sang assets/)."""
    pid = folder.name
    missing = [k for k in REQUIRED if not d.get(k)]
    if missing:
        raise ValueError(f"thiếu trường bắt buộc {missing}")
    if d["id"] != pid:
        raise ValueError(f"id trong painting.json ({d['id']!r}) phải trùng tên thư mục ({pid!r})")
    image, img_path, src = image_for(pid, d, folder)
    details = {}
    for k, v in (d.get("details") or {}).items():
        details[k] = Detail(key=v.get("key", k), kicker=v.get("kicker", "Nhìn kỹ một chút"), title=v["title"],
                            crop=_tup(v["crop"], 4), location=v.get("location", ""), note=v.get("note", ""),
                            chat_crop=_tup(v["chat_crop"], 4) if v.get("chat_crop") else None)
    focus = {}
    for q, v in (d.get("chat_focus") or {}).items():
        focus[q] = ChatFocus(key=v["key"], badge=v.get("badge", ""), title=v.get("title", ""), crop=_tup(v["crop"], 4),
                             caption=v.get("caption", ""),
                             marks=tuple(_tup(m, 4) for m in v.get("marks") or ()))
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
        card=card_image(image),
        title_en=str(d.get("title_en") or "").strip(),
        regions=[Region(key=str(r["key"]), title=r["title"], crop=_tup(r["crop"], 4), location=r.get("location", ""),
                        questions=[str(q) for q in r.get("questions") or []])
                 for r in d.get("regions") or []],
    )


def fold(s: str) -> str:
    """Chữ thường, bỏ dấu, đ -> d: 'Đức Mẹ' -> 'duc me'. Giống cách ô tìm ở Kho tranh so khớp (gallery._norm)."""
    s = unicodedata.normalize("NFD", (s or "").lower()).replace("đ", "d")
    return "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
