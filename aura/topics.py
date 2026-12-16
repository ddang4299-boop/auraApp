"""Nội dung trang Khám phá: ĐỌC TỪ content/explore/, không viết trong code.

    content/explore/
        page.json        tiêu đề lớn, lời giới thiệu, "Phục Hưng là gì?", nguồn tham khảo
        periods.json     các chặng (hiện hết trên trang Khám phá)
        timeline.json    dòng thời gian   ("on_home": true = hiện trên khối đỏ ở trang Khám phá)
        concepts.json    khái niệm        ("on_home": true = hiện ngay trên trang Khám phá)
        facts.json       thẻ "Bạn có biết?" (trang Khám phá + màn chờ khi quét tranh)
        images/          ảnh minh hoạ, tên file ghi ở trường "image" của từng mục

Thêm, sửa, bỏ một mục = sửa file JSON (xem docs/CONTENT.md), không sửa code.
Một file lỗi chỉ làm phần đó trống (in cảnh báo), app vẫn chạy. Kiểm tra: python tools/check_content.py

Mỗi mục là một `Topic`; bấm vào sẽ mở trang chi tiết (/topic/<id>) với ảnh minh hoạ, bài viết dài hơn
và một gợi ý "Nhìn kỹ". Mục có "painting": "<id tranh>" dùng luôn ảnh của bức tranh đó trong Kho tranh.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass, field

from .content import CONTENT_ROOT, box, image_aspect, publish, read_json, thumb
from .data import PAINTINGS

EXPLORE_DIR = CONTENT_ROOT / "explore"
IMAGES_DIR = EXPLORE_DIR / "images"
LOAD_PROBLEMS: list[str] = []          # lỗi khi đọc (in ra lúc khởi động; tools/check_content.py báo chi tiết)


@dataclass
class Topic:
    id: str
    kind: str                     # period | event | concept
    label: str                    # năm / thời gian / nhóm (hiện như nhãn nhỏ)
    title: str
    short: str                    # một câu tóm tắt (thẻ trên trang chủ)
    body: list[str]               # các đoạn của trang chi tiết
    look: str = ""                # gợi ý "Nhìn kỹ" (quan sát chính bức ảnh minh hoạ)
    image: str = ""               # đường dẫn trong assets, "" = không có ảnh
    aspect: float = 1.0           # rộng / cao của ảnh
    caption: str = ""             # chú thích ảnh: tác giả, tên, năm, nơi lưu giữ
    crop: tuple[float, float, float, float] = (0, 0, 1, 1)   # vùng ảnh dùng cho thẻ nhỏ
    link: tuple[str, str] | None = None                      # (chữ trên nút, route) nếu có
    on_home: bool = False         # hiện ngay trên trang Khám phá (dòng thời gian, khái niệm)
    # chặng: khoảng năm [từ, đến] (tính cả hai đầu); tranh có năm vẽ đầu tiên rơi vào khoảng này thuộc chặng đó
    # (thẻ "Hành trình qua các chặng" ở trang cá nhân, aura/progress.py). None = không xếp tranh vào mục này.
    years: tuple[int, int] | None = None


@dataclass
class Section:
    """Chữ chung của một nhóm mục (tiêu đề trên trang Khám phá, nhãn trên trang chi tiết...)."""
    title: str = ""
    kind_name: str = ""           # nhãn nhỏ trên trang chi tiết của một mục, vd "Khái niệm"
    range: str = ""               # dòng thời gian: khoảng năm, vd "1300 – 1600"
    summary: str = ""             # dòng thời gian: câu dưới khoảng năm trên trang Khám phá
    page_title: str = ""          # tiêu đề lớn trên trang xem tất cả
    page_intro: str = ""          # lời dẫn trang xem tất cả; {n} = số mục
    items: list = field(default_factory=list)


def small_image(src: str) -> str:
    """Bản thu nhỏ (cạnh dài 640px) cho thẻ nhỏ nếu có: nhẹ hơn 2-4 lần ảnh gốc."""
    return thumb(src)


def _read(name: str) -> dict:
    path = EXPLORE_DIR / name
    if not path.is_file():
        LOAD_PROBLEMS.append(f"{name}: không có file")
        return {}
    try:
        d = read_json(path)
        if not isinstance(d, dict):
            raise ValueError("cần một đối tượng JSON { ... }")
        return d
    except Exception as e:                     # noqa: BLE001
        LOAD_PROBLEMS.append(f"{name}: {type(e).__name__}: {e}")
        return {}


def _image(d: dict) -> tuple[str, float]:
    """(đường dẫn trong assets, tỉ lệ) của ảnh minh hoạ; ("", 1.0) nếu không có."""
    pid = d.get("painting")
    if pid:
        p = PAINTINGS.get(pid)
        if p is None:                          # tranh đang là bản nháp / đã gỡ: mục hiện không ảnh
            raise LookupError(f"không có tranh '{pid}' trong Kho tranh (chưa approved?)")
        return p.image, p.aspect
    name = d.get("image")
    if not name:
        return "", 1.0
    src = IMAGES_DIR / str(name)
    if not src.is_file():
        raise FileNotFoundError(f"không thấy ảnh content/explore/images/{name}")
    rel, path = publish(src, "explore", src.stem)
    return rel, image_aspect(path, d.get("aspect"), 1.0)


def topic_from_dict(d: dict, kind: str) -> Topic:
    missing = [k for k in ("id", "title") if not d.get(k)]
    if missing:
        raise ValueError(f"thiếu trường bắt buộc {missing}")
    try:
        image, aspect = _image(d)
    except (LookupError, FileNotFoundError) as e:
        LOAD_PROBLEMS.append(f"{d['id']}: {e}")
        image, aspect = "", 1.0
    link = d.get("link") or None
    if link:
        link = (link.get("text", ""), link.get("to", "")) if isinstance(link, dict) else tuple(link)
        to = link[1]
        if to.startswith("/painting/") and to.split("/")[2] not in PAINTINGS:
            link = None                        # nút dẫn tới tranh chưa có trong Kho tranh: ẩn đi
    body = d.get("body") or []
    years = d.get("years")
    years = (int(years[0]), int(years[1])) if isinstance(years, (list, tuple)) and len(years) == 2 else None
    return Topic(
        id=d["id"], kind=kind, label=str(d.get("label", "")), title=d["title"], short=d.get("short", ""),
        body=[body] if isinstance(body, str) else list(body), look=d.get("look", ""),
        image=image, aspect=aspect, caption=d.get("caption", ""),
        crop=box(d.get("crop")) or (0, 0, 1, 1), link=link, on_home=bool(d.get("on_home")), years=years,
    )


def _section(name: str, kind: str) -> Section:
    d = _read(name)
    s = Section(**{k: str(d.get(k) or "") for k in
                   ("title", "kind_name", "range", "summary", "page_title", "page_intro")})
    for i, x in enumerate(d.get("items") or []):
        try:
            if kind == "fact":
                s.items.append((x["title"], x.get("short", ""), x.get("more", "")))
            else:
                s.items.append(topic_from_dict(x, kind))
        except Exception as e:                 # noqa: BLE001
            LOAD_PROBLEMS.append(f"{name} mục {i + 1} ({x.get('id', '?') if isinstance(x, dict) else '?'}): "
                                 f"{type(e).__name__}: {e}")
    return s


PAGE = _read("page.json")
HEADLINE: str = PAGE.get("headline", "")
SUBTITLE: str = PAGE.get("subtitle", "")
_intro = PAGE.get("intro") or {}
_more = _intro.get("more") or []
INTRO = (_intro.get("title", ""), _intro.get("short", ""),
         "\n\n".join(_more) if isinstance(_more, list) else str(_more))
_ref = PAGE.get("reference") or {}
REFERENCE = (_ref.get("text", ""), _ref.get("url", ""))

SECTIONS: dict[str, Section] = {
    "period": _section("periods.json", "period"),
    "event": _section("timeline.json", "event"),
    "concept": _section("concepts.json", "concept"),
    "fact": _section("facts.json", "fact"),
}
PERIODS: list[Topic] = SECTIONS["period"].items
TIMELINE: list[Topic] = SECTIONS["event"].items
CONCEPTS: list[Topic] = SECTIONS["concept"].items
FACTS: list[tuple[str, str, str]] = SECTIONS["fact"].items     # (câu hỏi, trả lời ngắn, giải thích thêm)

ALL: dict[str, Topic] = {}
for _t in PERIODS + TIMELINE + CONCEPTS:
    if _t.id in ALL:
        LOAD_PROBLEMS.append(f"id '{_t.id}' bị trùng: chỉ giữ mục đầu tiên")
    else:
        ALL[_t.id] = _t
GROUPS = {k: [t for t in SECTIONS[k].items if ALL.get(t.id) is t] for k in ("period", "event", "concept")}
PERIODS, TIMELINE, CONCEPTS = GROUPS["period"], GROUPS["event"], GROUPS["concept"]
KIND_NAME = {k: SECTIONS[k].kind_name or SECTIONS[k].title for k in GROUPS}
TIMELINE_HIGHLIGHTS = [t.id for t in TIMELINE if t.on_home]      # các mốc hiện trên trang Khám phá
CONCEPTS_HOME = [t for t in CONCEPTS if t.on_home]               # các khái niệm hiện trên trang Khám phá

for _p in LOAD_PROBLEMS:
    print(f"[aura.topics] {_p}", file=sys.stderr)
