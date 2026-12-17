from __future__ import annotations

import asyncio
import os
import weakref
from contextvars import ContextVar
from typing import Callable, Optional, Sequence

import flet as ft

from .theme import (BEIGE, BG, BLOB_GOLD, BLOB_ROSE, BORDER, BUTTON_H, GLASS, GLASS_EDGE,
                    GLASS_STRONG, GUTTER, INK, INTER_BY_WEIGHT, MUTED, NAV_ACTIVE_BG, NAV_BG,
                    NAV_CLEAR, NAV_GAP, NAV_PILL_H, PRIMARY, RADIUS, SANS_LINE_HEIGHT,
                    RICH_MOTION, SERIF_LINE_HEIGHT, SHADOW_INK, SURFACE, TINT, TOP_BAR_H, WHITE, WINE_LIGHT)

# Bề rộng cột nội dung khi màn hình rộng hơn MAX_W (máy tính, iPad ngang). App đặt giá trị này
# ngay trước khi dựng một màn (xem AuraApp._build); None = điện thoại, cột chiếm hết bề ngang.
FRAME_W: ContextVar[Optional[float]] = ContextVar("aura_frame_w", default=None)
# Các cột nội dung (body) của màn đang dựng: app gom lại để cho chúng hiện dần lần lượt khi màn mở (xem entrance)
BODIES: ContextVar[Optional[list]] = ContextVar("aura_bodies", default=None)

# Khi chụp màn hình để so với bản mẫu, vẽ thêm thanh trạng thái iOS giả
# (trên điện thoại thật hệ điều hành tự vẽ, SafeArea lo phần lề).
MOCK_DEVICE = os.environ.get("AURA_MOCK_DEVICE") == "1"
STATUS_BAR_H = 44
HOME_INDICATOR_H = 34

Handler = Optional[Callable]


# ---- Chữ ---------------------------------------------------------------------

def title_lines(p, size: float, *, sub: float | None = None, max_lines: int | None = None,
                align: ft.TextAlign | None = None, lh: float | None = None, ls: float | None = None,
                gap: float = 2) -> list:
    """Tên tranh: tên gốc tiếng Anh (chữ có chân, cỡ `size`) và tên tiếng Việt nhỏ ở dưới (bỏ khi hai tên như nhau).
    Trả về danh sách control để rải vào Column: [*title_lines(p, 21), V(4), ...]."""
    out = [T(p.name, size, serif=True, max_lines=max_lines, align=align, lh=lh, ls=ls)]
    if p.title_sub:
        out += [V(gap), T(p.title_sub, sub or max(10.5, min(14.0, round(size * 0.52, 1))), 400, MUTED,
                          max_lines=1 if max_lines else None, align=align)]
    return out


def T(value: str = "", size: float = 14, weight: int = 400, color: str = INK, *,
      serif: bool = False, logo: bool = False, italic: bool = False,
      lh: float | None = None, ls: float | None = None, align: ft.TextAlign | None = None,
      underline: bool = False, max_lines: int | None = None, spans=None,
      expand=None, width=None, on_tap: Handler = None, no_wrap: bool = False) -> ft.Text:
    """Tạo Text với font/khoảng cách dòng đúng theo hệ thiết kế."""
    if logo:
        family = "Montserrat"
    elif serif:
        family = "LoraMedium" if weight >= 500 else "Lora"
    elif italic:
        family = "InterItalic"
    else:
        family = INTER_BY_WEIGHT.get(weight, "Inter")
    if lh is None:
        table = SERIF_LINE_HEIGHT if serif else SANS_LINE_HEIGHT
        lh = table.get(int(size), 1.2 if (serif or logo) else 1.5)
    if ls is None:
        # Material 3 mặc định cộng letter-spacing 0.25 → luôn đặt rõ ràng.
        ls = -0.02 * size if (serif and size >= 20) else 0
    style = ft.TextStyle(
        size=size, color=color, font_family=family, height=lh, letter_spacing=ls,
        decoration=ft.TextDecoration.UNDERLINE if underline else None,
        decoration_color=color if underline else None,
    )
    return ft.Text(value, style=style, text_align=align, max_lines=max_lines,
                   overflow=ft.TextOverflow.ELLIPSIS if max_lines else None,
                   spans=spans, expand=expand, width=width, on_tap=on_tap, no_wrap=no_wrap)


LOGO_WORD = "images/logo_word.png"     # chữ AURA vẽ riêng của nhóm, tô màu đỏ rượu (nền trong suốt)
LOGO_WORD_ASPECT = 3.636               # rộng / cao
LOGO_FULL = "images/logo.png"          # chữ AURA + ngôi sao + "Art Understanding & Renaissance Analysis"
LOGO_FULL_ASPECT = 1000 / 439


def logo(height: float, *, full: bool = False) -> ft.Control:
    """Logo AURA dạng ảnh, luôn giữ đúng kích thước và nằm bên trái (kể cả trong cột co giãn).
    full=True: kèm ngôi sao và dòng chữ phụ."""
    src, aspect = (LOGO_FULL, LOGO_FULL_ASPECT) if full else (LOGO_WORD, LOGO_WORD_ASPECT)
    img = ft.Image(src=src, height=height, width=height * aspect, fit=ft.BoxFit.CONTAIN,
                   filter_quality=ft.FilterQuality.HIGH)
    return ft.Row([img], spacing=0, tight=True)


def kicker(text: str, size: float = 10, ls: float = 1.2, color: str = PRIMARY) -> ft.Text:
    """Dòng nhãn nhỏ viết hoa màu đỏ rượu (VD: ĐĂNG NHẬP CÙNG AURA)."""
    return T(text.upper(), size, 600, color, ls=ls)


SPACE = "space"     # dấu (data) của khoảng trống do V()/H() tạo: compact() nhận ra và gộp đi


def V(h: float) -> ft.Container:
    """Khoảng trống dọc (compact() gộp nó vào lề của dòng chữ / ảnh kế bên khi dựng màn)."""
    return ft.Container(height=h, data=SPACE)


def H(w: float) -> ft.Container:
    """Khoảng trống ngang (compact() gộp nó vào lề của dòng chữ / ảnh kế bên khi dựng màn)."""
    return ft.Container(width=w, data=SPACE)


def icon(name: str, size: float = 22, color: str = INK) -> ft.Image:
    """Icon nét mảnh (Lucide, giấy phép ISC) nằm trong assets/icons."""
    return ft.Image(src=f"icons/{name}.svg", width=size, height=size, color=color)


def zoom_badge(size: float = 26, **pos) -> ft.Container:
    """Huy hiệu kính lúp tròn đặt ở góc ảnh: báo cho người xem biết ảnh phóng to được.
    pos: vị trí trong Stack (right=, top=, bottom=...)."""
    return ft.Container(icon("zoom-in", size * 0.58, PRIMARY), width=size, height=size, border_radius=size / 2,
                        bgcolor=GLASS_STRONG, border=ft.Border.all(1, GLASS_EDGE),
                        alignment=ft.Alignment.CENTER,
                        shadow=[ft.BoxShadow(blur_radius=6, offset=ft.Offset(0, 1), color=f"{SHADOW_INK},0.16")],
                        **pos)


MARK_SHADOW = [ft.BoxShadow(blur_radius=6, offset=ft.Offset(0, 1), color=f"{SHADOW_INK},0.28")]


def number_mark(n: int, size: float = 19) -> ft.Container:
    """Ô số đánh dấu một chi tiết trên tranh: đĩa kem trong mờ, viền đỏ rượu mảnh, số đỏ rượu, bóng mềm. Nhẹ hơn đĩa
    đỏ đặc viền trắng dày (trông thô và lấn át tranh); dùng chung cho trang tranh và bảng chọn vùng để hỏi."""
    fs = size * (0.5 if n < 10 else 0.45)
    return ft.Container(T(str(n), round(fs, 1), 600, PRIMARY, lh=1.0), width=size, height=size,
                        border_radius=size / 2, bgcolor=f"{SURFACE},0.9", alignment=ft.Alignment.CENTER,
                        border=ft.Border.all(1, f"{PRIMARY},0.55"), shadow=MARK_SHADOW)


def zoom_hint(text: str) -> ft.Row:
    """Dòng hướng dẫn phóng to có kính lúp phía trước."""
    # wrap=True: màn hẹp thì chữ tự xuống dòng thay vì tràn ra ngoài
    return ft.Row([icon("zoom-in", 13, MUTED), T(text, 10, 400, MUTED, align=ft.TextAlign.CENTER)],
                  spacing=6, run_spacing=2, alignment=ft.MainAxisAlignment.CENTER,
                  vertical_alignment=ft.CrossAxisAlignment.CENTER, wrap=True)


def divider(color: str = BORDER) -> ft.Container:
    return ft.Container(height=1, bgcolor=color)


# ---- Nút ---------------------------------------------------------------------

def primary_button(text: str, on_click: Handler = None, *, leading: str | None = None,
                   pill: bool = False, height: float = BUTTON_H, size: float = 14,
                   trailing_arrow: bool = False, left_aligned: bool = False,
                   padding_h: float = 18, expand_width: bool = True) -> ft.Container:
    """Nút nền đỏ rượu. Hỗ trợ icon trái, mũi tên ↗ phải, dạng viên thuốc."""
    label = T(text, size, 600, WHITE)
    items: list[ft.Control] = []
    if leading:
        items += [icon(leading, 20, WHITE), H(11)]
    items.append(label)
    if trailing_arrow:
        items += [ft.Container(expand=True), icon("arrow-up-right", 20, WHITE)]
    row = ft.Row(items, spacing=0, tight=not (trailing_arrow or left_aligned),
                 alignment=ft.MainAxisAlignment.START if (trailing_arrow or left_aligned)
                 else ft.MainAxisAlignment.CENTER,
                 vertical_alignment=ft.CrossAxisAlignment.CENTER)
    return ft.Container(
        content=row, height=height, bgcolor=PRIMARY,
        border_radius=height / 2 if pill else RADIUS,
        padding=ft.Padding.symmetric(horizontal=padding_h),
        alignment=ft.Alignment.CENTER_LEFT if (trailing_arrow or left_aligned) else ft.Alignment.CENTER,
        on_click=on_click, ink=False, width=None if expand_width else None,
    )


def outline_button(text: str, on_click: Handler = None, height: float = BUTTON_H) -> ft.Container:
    """Nút nền kem viền be, chữ đỏ rượu."""
    return ft.Container(
        content=T(text, 14, 600, PRIMARY), height=height, bgcolor=SURFACE,
        border=ft.Border.all(1, BORDER), border_radius=RADIUS,
        alignment=ft.Alignment.CENTER, on_click=on_click,
    )


def text_link(text: str, on_click: Handler = None, size: float = 12, color: str = MUTED) -> ft.Container:
    """Liên kết chữ gạch chân căn giữa."""
    return ft.Container(
        content=T(text, size, 400, color, underline=True),
        alignment=ft.Alignment.CENTER, on_click=on_click,
    )


def chip(text: str, *, selected: bool = False, on_click: Handler = None,
         height: float = 33, size: float = 11, padding_h: float = 13) -> ft.Container:
    """Chip lọc dạng viên thuốc."""
    return ft.Container(
        content=T(text, size, 500, WHITE if selected else PRIMARY, no_wrap=True),
        height=height, padding=ft.Padding.symmetric(horizontal=padding_h),
        bgcolor=PRIMARY if selected else BG,
        border=None if selected else ft.Border.all(1, BORDER),
        border_radius=height / 2, alignment=ft.Alignment.CENTER, on_click=on_click,
    )


def tag(text: str) -> ft.Container:
    """Nhãn nhỏ nền hồng (Nổi tiếng, Viên ngọc ẩn, Tự họa?)."""
    return ft.Container(
        content=T(text, 9, 400, PRIMARY, lh=1.2), height=18,
        padding=ft.Padding.symmetric(horizontal=8), bgcolor=TINT,
        border_radius=9, alignment=ft.Alignment.CENTER,
    )


# ---- Ảnh -----------------------------------------------------------------------

def cropped_image(src: str, img_aspect: float, width: float, height: float,
                  crop: tuple[float, float, float, float] = (0, 0, 1, 1),
                  radius: float = 2, on_click: Handler = None,
                  overlays: Sequence[ft.Control] = (), center_y: bool = False,
                  placeholder: str | None = None) -> ft.Container:
    """Hiển thị một vùng (crop) của ảnh tranh trong khung width×height.
    placeholder: ảnh nhỏ đã có sẵn (vd ảnh thẻ ở Kho tranh) hiện trong lúc ảnh lớn đang tải, rồi mờ dần sang ảnh lớn.

    crop = (x0, y0, x1, y1) theo tỉ lệ 0..1 của ảnh gốc; img_aspect = rộng/cao.
    Vùng crop được phóng sao cho phủ kín khung (giống BoxFit.COVER). Phần thừa theo chiều ngang luôn
    cắt đều hai bên; theo chiều dọc mặc định giữ mép trên, center_y=True thì cắt đều trên dưới
    (thẻ ảnh trong chat: chủ thể nằm giữa vùng crop).
    """
    sw, sh, left, top = crop_geometry(img_aspect, width, height, crop, center_y)
    img = ft.Image(src=src, width=sw, height=sh, fit=ft.BoxFit.FILL, left=left, top=top,
                   filter_quality=ft.FilterQuality.MEDIUM,
                   placeholder_src=placeholder if placeholder and placeholder != src else None)
    return ft.Container(
        content=ft.Stack([img, *overlays], width=width, height=height,
                         clip_behavior=ft.ClipBehavior.HARD_EDGE),
        width=width, height=height, border_radius=radius,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS, on_click=on_click,
    )


def crop_geometry(img_aspect: float, width: float, height: float, crop: tuple[float, float, float, float],
                  center_y: bool = False) -> tuple[float, float, float, float]:
    """Cỡ ảnh sau khi phóng (sw, sh) và vị trí (left, top) để vùng crop phủ kín khung width×height
    (cùng cách tính với cropped_image)."""
    x0, y0, x1, y1 = crop
    sw = width / (x1 - x0)                  # bề rộng ảnh sau khi phóng
    sh = sw / img_aspect
    if sh * (y1 - y0) < height:             # vùng crop thấp hơn khung → phóng theo chiều cao
        sh = height / (y1 - y0)
        sw = sh * img_aspect
    left = -x0 * sw - max(0.0, (sw * (x1 - x0) - width) / 2)
    top = -y0 * sh - (max(0.0, (sh * (y1 - y0) - height) / 2) if center_y else 0.0)
    return sw, sh, left, top


SPOT_GOLD = "#F3CF86"


def mark_ring(img_aspect: float, width: float, height: float, crop: tuple[float, float, float, float],
              box: tuple[float, float, float, float], center_y: bool = False, pad: float = 5,
              min_size: float = 22) -> ft.Container:
    """Vòng khoanh vàng "ở đây nè" đặt trên ảnh cắt (cropped_image cùng width/height/crop): khoanh vùng `box`
    (toạ độ 0..1 của ảnh gốc). Viền vàng + bóng tối mảnh để nổi trên cả nền sáng lẫn nền tối."""
    sw, sh, left, top = crop_geometry(img_aspect, width, height, crop, center_y)
    bx0, by0, bx1, by1 = box
    w = max(min_size, (bx1 - bx0) * sw + 2 * pad)
    h = max(min_size, (by1 - by0) * sh + 2 * pad)
    cx, cy = left + (bx0 + bx1) / 2 * sw, top + (by0 + by1) / 2 * sh
    return ft.Container(left=cx - w / 2, top=cy - h / 2, width=w, height=h, border_radius=min(w, h) / 2,
                        border=ft.Border.all(2.2, SPOT_GOLD), bgcolor=f"{SPOT_GOLD},0.10",
                        shadow=[ft.BoxShadow(blur_radius=4, spread_radius=1, color="#000000,0.45")])


def locator(src: str, img_aspect: float, crop: tuple[float, float, float, float], size: float = 66,
            **pos) -> ft.Container:
    """Bản đồ nhỏ cả bức tranh, khung vàng đánh dấu vùng đang phóng to: người xem biết chi tiết nằm ở đâu.
    size: cạnh dài của bản đồ; pos: vị trí trong Stack (left=, bottom=...)."""
    w, h = (size, size / img_aspect) if img_aspect >= 1 else (size * img_aspect, size)
    x0, y0, x1, y1 = crop
    bw, bh = max(6.0, (x1 - x0) * w), max(6.0, (y1 - y0) * h)
    bl = min(max(0.0, (x0 + x1) / 2 * w - bw / 2), w - bw)
    bt = min(max(0.0, (y0 + y1) / 2 * h - bh / 2), h - bh)
    return ft.Container(
        ft.Stack([ft.Image(src=src, width=w, height=h, fit=ft.BoxFit.FILL),
                  ft.Container(width=w, height=h, bgcolor="#000000,0.30"),
                  ft.Container(left=bl, top=bt, width=bw, height=bh, border=ft.Border.all(1.6, SPOT_GOLD),
                               bgcolor=f"{SPOT_GOLD},0.22")], width=w, height=h),
        width=w + 3, height=h + 3, border=ft.Border.all(1.5, "#FFFFFF"), border_radius=4,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        shadow=[ft.BoxShadow(blur_radius=8, offset=ft.Offset(0, 2), color="#000000,0.35")], **pos)


LOCATOR_MAX_AREA = 0.45      # vùng cắt lớn hơn ngần này (phần cả tranh) thì không cần bản đồ nhỏ


def hero_tag(p, src: str = "wall") -> str:
    """Mã chung của ảnh một bức tranh ở Kho tranh và ở trang Tổng quan: mở tranh thì ảnh "bay" từ chỗ vừa bấm tới
    chỗ của nó trên trang mới (Flutter Hero, chạy hẳn phía trình duyệt). Mỗi màn chỉ được có một ảnh mang một mã,
    nên Kho tranh có hai mã cho hai nơi cùng hiện một bức: src="wall" (lưới / danh sách), "room" (phòng trưng bày).
    Nơi bấm ghi app.hero_src để trang tranh dùng đúng mã đó."""
    return f"art-{src}-{p.id}"


def framed_image(src: str, width: float, height: float, border: float = 2) -> ft.Container:
    """Ảnh tranh có viền mảnh màu be (thẻ trong kho tranh)."""
    return ft.Container(
        content=ft.Image(src=src, width=width, height=height, fit=ft.BoxFit.COVER),
        border=ft.Border.all(border, BORDER), width=width + 2 * border,
        height=height + 2 * border,
    )


def painting_strip(painting, *, on_click: Handler = None) -> ft.Container:
    """Thẻ be nhỏ: ảnh thu nhỏ + tên tranh + tác giả (Quiz, Kết quả)."""
    return ft.Container(
        content=ft.Row([
            ft.Container(ft.Image(src=painting.image, width=49, height=66, fit=ft.BoxFit.COVER),
                         border_radius=2, clip_behavior=ft.ClipBehavior.ANTI_ALIAS),
            H(12.5),
            ft.Column([
                T(painting.name, 13, 600, INK),
                V(4.5),
                T(f"{painting.artist} · {painting.year}", 11, 400, MUTED),
            ], spacing=0, tight=True, expand=True),
        ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        bgcolor=BEIGE, border_radius=RADIUS, height=90,
        padding=ft.Padding.symmetric(horizontal=12), on_click=on_click,
    )


# ---- Khung màn hình ------------------------------------------------------------

def top_bar(title: str, *, on_back: Handler = None, leading: str = "arrow-left",
            trailing: str | None = "aura", on_trailing: Handler = None,
            trailing_color: str = INK, offset_top: float = 0) -> ft.Container:
    """Thanh tiêu đề: nút quay lại + tiêu đề + logo AURA / icon bên phải."""
    if trailing == "aura":
        right: ft.Control = logo(17)
    elif trailing:
        size = 22 if trailing == "info" else 24
        right = ft.Container(icon(trailing, size, trailing_color), on_click=on_trailing)
    else:
        right = ft.Container()
    return ft.Container(
        content=ft.Row([
            ft.Container(icon(leading, 24, INK), on_click=on_back, width=40,
                         alignment=ft.Alignment.CENTER_LEFT),
            T(title, 14, 500, INK, expand=True, max_lines=1),
            right,
        ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        height=TOP_BAR_H, margin=ft.Margin.only(top=offset_top),
        padding=ft.Padding.only(left=22, right=GUTTER if trailing == "aura" else 22),
    )


# Các mục trên thanh điều hướng (tham số `active` của nav_bar). Nút Scan ở giữa không phải một mục.
NAV_HOME, NAV_GALLERY, NAV_ASK, NAV_SETTINGS = range(4)
NAV_SCAN = 10                 # màn Scan: không mục nào sáng, nút Scan có vòng sáng
HINT_EDGE = "#E2CDB4"         # viền bong bóng "Quét tranh ngay"
HINT_CLEAR = 58               # bong bóng (~52px kể cả khe trên thanh) đứng trên thanh nổi: chừa thêm cuối trang
# Màn của một bức tranh (tổng quan, chi tiết, trò chuyện, tư liệu, quiz...) thuộc mục Kho tranh
NAV_PAINTING = NAV_GALLERY

NAV_ITEMS = [("compass", "Khám phá", "/home"),
             ("image", "Kho tranh", "/gallery"),
             ("message-circle", "Hỏi Aura", "/ask"),
             ("settings", "Cài đặt", "/settings")]


def push(app, *controls: ft.Control) -> None:
    """Gửi xuống trình duyệt ĐÚNG những phần vừa đổi thay vì page.update().

    Flet tính bản vá bằng cách đi hết cây con được cập nhật: page.update() đi qua cả trang (mọi tin nhắn cũ
    và các màn còn nằm phía sau trong ngăn xếp), nên càng trò chuyện lâu càng chậm và ngốn CPU máy chủ;
    control.update() chỉ đi qua phần đó. Phần nào chưa gắn vào trang (màn vừa dựng, chưa gửi lần nào) thì
    lùi về page.update() để không mất thay đổi."""
    whole = False
    for c in controls:
        try:
            c.update()
        except Exception:
            whole = True
    if whole:
        try:
            app.page.update()
        except Exception:                      # màn đã đóng / mất kết nối
            pass


def nav_bar(app, active: int, hint: bool = False) -> ft.Container:
    """Thanh điều hướng nổi dạng viên thuốc (bo tròn hẳn hai đầu): Khám phá · Kho tranh · [Scan] ·
    Hỏi Aura · Cài đặt, icon nét mảnh + nhãn nhỏ.

    Điện thoại: nổi ở cạnh dưới, nội dung cuộn bên dưới thanh. Máy tính: gọn ở góc trên (xem screen).
    Chỉ dùng nền màu đặc và một lớp bóng tĩnh: KHÔNG làm mờ nền (blur), không có hiệu ứng chạy liên
    tục, nên nhẹ cho điện thoại yếu và cho máy chủ miễn phí."""
    items = []
    w = app.page_width
    # điện thoại hẹp (320-360px): chữ nhỏ hơn một chút, bỏ khe giữa các mục, và chừa lề hai đầu thanh
    # rộng hơn để chữ "Khám phá" / "Cài đặt" không lấn vào phần bo tròn
    narrow = w < 360
    pad = 12 if w >= 400 else (9 if w >= 370 else 7)
    label_size = 9.5 if narrow else 10
    # vừa đổi sang tab khác: viên vàng của mục mới "nảy" vào chỗ (một cập nhật nhỏ, xem _PillIn)
    changed = active in range(len(NAV_ITEMS)) and getattr(app, "_nav_last", None) != active
    if active in range(len(NAV_ITEMS)):
        app._nav_last = active
    for i, (ic, label, route) in enumerate(NAV_ITEMS):
        on = i == active
        color = PRIMARY if on else MUTED
        kw = dict(height=NAV_PILL_H - 10, border_radius=(NAV_PILL_H - 10) / 2,
                  padding=ft.Padding.symmetric(horizontal=pad), alignment=ft.Alignment.CENTER,
                  bgcolor=NAV_ACTIVE_BG if on else None, ink=True,     # gợn sóng ngay khi chạm, kể cả mạng chậm
                  on_click=lambda e, r=route: app.go(r))
        col = ft.Column([icon(ic, 20, color), V(3),
                         T(label, label_size, 600 if on else 500, color, lh=1.1, no_wrap=True)],
                        spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
        if on and changed:
            kw.update(bgcolor=f"{NAV_ACTIVE_BG},0", scale=0.84,
                      animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
                      animate_scale=ft.Animation(460, ft.AnimationCurve.EASE_OUT_BACK))
            items.append(_PillIn(col, **kw))
        else:
            items.append(ft.Container(col, **kw))
    # Nút Scan tròn ở giữa thanh: bấm là khung quét (camera trực tiếp) hiện NGAY, do trình duyệt mở trong
    # cú chạm (`action`), không phải chờ máy chủ. on_click chỉ báo máy chủ tắt bong bóng gợi ý và nạp sẵn
    # bộ nhận diện. Đang ở màn Scan thì nút có vòng sáng.
    scan_btn = ft.Container(icon("scan-camera", 21, WHITE), width=44, height=44, border_radius=22,
                            bgcolor=PRIMARY, alignment=ft.Alignment.CENTER, tooltip="Quét tranh",
                            border=ft.Border.all(3, NAV_ACTIVE_BG) if active == NAV_SCAN else None,
                            ink=True, on_click=app.scan_tapped)
    scan_btn.action = app.pick_action()
    items.insert(2, scan_btn)
    bar = ft.Container(
        ft.Row(items, spacing=0 if narrow else 2, tight=True, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        height=NAV_PILL_H, padding=ft.Padding.symmetric(horizontal=10 if narrow else 4, vertical=4),
        bgcolor=NAV_BG, border_radius=NAV_PILL_H / 2,
        border=ft.Border.all(1, BORDER),
        shadow=[ft.BoxShadow(blur_radius=16, spread_radius=-4, offset=ft.Offset(0, 6),
                             color=f"{SHADOW_INK},0.16")])
    # Bong bóng "Quét tranh ngay": chỉ ở hai màn mở đầu (Khám phá, Kho tranh: hint=True) và chỉ trên điện
    # thoại (thanh nổi). Ở các màn đọc (tranh, chi tiết, trò chuyện, chủ đề…) nó che mất nội dung đang đọc.
    # screen() đặt nó ngay trên nút Scan khi thanh nổi ở cạnh dưới.
    if hint and app.scan_hint is not False and not FRAME_W.get() and active not in (NAV_SCAN, NAV_ASK):
        bar.data = {"hint": scan_hint(app)}
    return bar


class _PillIn(ft.Container):
    """Mục đang chọn trên thanh điều hướng, vừa đổi tab: nền vàng hiện dần và cả mục nảy nhẹ về cỡ thật."""

    def did_mount(self):
        super().did_mount()

        async def run():
            await asyncio.sleep(0.06)
            self.bgcolor, self.scale = NAV_ACTIVE_BG, 1
            try:
                self.update()
            except Exception:                # màn đã bị thay
                pass
        try:
            self.page.run_task(run)
        except Exception:
            self.bgcolor, self.scale = NAV_ACTIVE_BG, 1


def hide_nav_while_typing(app, field: ft.TextField, nav: ft.Control, on_hide=None) -> None:
    """Màn chat trên điện thoại (thanh điều hướng nằm dưới ô nhập): bàn phím mở thì ẩn thanh để ô nhập
    nằm sát bàn phím và đoạn chat rộng chỗ hơn; bàn phím đóng thì hiện lại. `on_hide` (hàm async) chạy
    sau khi ẩn, vd cuộn về tin nhắn cuối để đoạn chat "đi lên" cùng bàn phím.

    Hai cách biết bàn phím mở/đóng: ô nhập được chọn / bỏ chọn (on_focus / on_blur), và trình duyệt báo
    phần màn hình bị bàn phím che (app.on_keyboard, xem AuraApp._on_media). Cách thứ hai cần cho Android:
    tắt bàn phím bằng nút Back thì ô nhập vẫn đang được chọn, không có on_blur."""
    if FRAME_W.get():                        # màn rộng: thanh ở góc trên, không vướng bàn phím
        return

    def set_shown(shown: bool) -> None:
        if nav.visible == shown:
            return
        nav.visible = shown
        try:
            nav.update()
        except Exception:                    # màn đã đóng
            return
        if not shown and on_hide is not None:
            app.page.run_task(on_hide)

    field.on_focus = lambda e: set_shown(False)
    field.on_blur = lambda e: set_shown(True)
    app.on_keyboard = lambda opened: set_shown(not opened)


def scan_hint(app) -> ft.Container:
    """Bong bóng mây nhỏ chỉ xuống nút Scan, gợi ý người mới. Bấm vào là tắt hẳn (nhớ trong trình duyệt).
    Dựng sẵn nhưng ẩn khi app chưa đọc xong bộ nhớ trình duyệt, đọc xong mới hiện dần (app._reveal_hints)."""
    edge = ft.Border.all(1, HINT_EDGE)       # viền ấm mảnh: nổi rõ cả khi nằm trên thẻ trắng

    def puff(d: float) -> ft.Container:
        return ft.Container(width=d, height=d, border_radius=d / 2, bgcolor=WHITE, border=edge,
                            shadow=[ft.BoxShadow(blur_radius=4, offset=ft.Offset(0, 1), color=f"{SHADOW_INK},0.14")])

    pill = ft.Container(
        ft.Row([icon("sparkles", 13, PRIMARY), H(6), T("Quét tranh ngay", 12, 600, PRIMARY, lh=1.0, no_wrap=True)],
               spacing=0, tight=True, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        padding=ft.Padding.only(left=11, right=13, top=8, bottom=8), bgcolor=WHITE, border_radius=16, border=edge,
        shadow=[ft.BoxShadow(blur_radius=14, spread_radius=-3, offset=ft.Offset(0, 4), color=f"{SHADOW_INK},0.2")])
    # hai chấm nhỏ dẫn xuống nút Scan: dáng bong bóng "đám mây" như lời nghĩ trong truyện tranh
    tail = ft.Column([V(3), puff(8), V(2), puff(5)], spacing=0, tight=True,
                     horizontal_alignment=ft.CrossAxisAlignment.CENTER)
    bubble = ft.Container(
        ft.Column([pill, tail], spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        on_click=app.dismiss_scan_hint, tooltip="Bấm để ẩn gợi ý", visible=app.scan_hint is True,
        animate_opacity=ft.Animation(320, ft.AnimationCurve.EASE_OUT),
        animate_offset=ft.Animation(320, ft.AnimationCurve.EASE_OUT))
    # Khoảng trống cuối trang cao bằng bong bóng: cuộn hết trang thì dòng cuối (vd nguồn ảnh ở Kho tranh) nằm trên
    # bong bóng chứ không bị nó che. Ẩn / hiện cùng lúc với bong bóng (app._reveal_hints, dismiss_scan_hint).
    clear = ft.Container(height=HINT_CLEAR, visible=bubble.visible)
    bubble.data = {"clear": clear}
    app.keep_hint(bubble)
    app.keep_hint(clear)
    return bubble


def _status_bar() -> ft.Container:
    """Thanh trạng thái iOS giả lập — chỉ dùng khi chụp so sánh với bản mẫu."""
    bars = ft.Row([ft.Container(width=3, height=h, bgcolor=INK, border_radius=1)
                   for h in (4, 6, 8.5, 11)], spacing=1.6,
                  vertical_alignment=ft.CrossAxisAlignment.END)
    battery = ft.Row([
        ft.Container(ft.Container(bgcolor=INK, border_radius=2), width=25, height=12,
                     padding=2, border=ft.Border.all(1, ft.Colors.with_opacity(0.4, INK)),
                     border_radius=4),
        ft.Container(width=1.5, height=4, bgcolor=ft.Colors.with_opacity(0.4, INK)),
    ], spacing=1, vertical_alignment=ft.CrossAxisAlignment.CENTER)
    return ft.Container(
        content=ft.Row([
            T("9:41", 14, 600, INK, lh=1.0), ft.Container(expand=True),
            bars, H(6), ft.Icon(ft.Icons.WIFI, size=16, color=INK), H(6), battery,
        ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        height=STATUS_BAR_H, padding=ft.Padding.only(left=GUTTER, right=GUTTER, top=4),
    )


def _home_indicator() -> ft.Container:
    return ft.Container(
        content=ft.Container(width=120, height=4.5, bgcolor=INK, border_radius=3),
        height=HOME_INDICATOR_H, alignment=ft.Alignment(0, 0.25),
    )


def pad(control: ft.Control, h: float = GUTTER) -> ft.Container:
    return ft.Container(control, padding=ft.Padding.symmetric(horizontal=h))


# ---- Nén cây giao diện (giảm RAM máy chủ) ----------------------------------------
# Máy chủ giữ cây control của mọi màn đang mở của mọi người dùng. Với mỗi control, Flet còn cất thêm bản chụp
# trạng thái để so khác biệt lần sau, nên một khoảng trống V()/H() tốn ~4,5 KB RAM, gấp đôi một dòng chữ.
# Trước đây ~1/4 số control của một màn chỉ là khoảng trống. compact() chạy MỘT lần khi dựng màn:
#   1. gộp các khoảng trống liền nhau thành một;
#   2. cộng khoảng trống vào lề (margin) của dòng chữ / ảnh ngay sau nó (hoặc ngay trước nếu nó đứng cuối),
#      rồi bỏ hẳn control khoảng trống. Lề cũng chính là khoảng trống ở phía trình duyệt: bố cục y hệt
#      (đã so từng pixel ảnh chụp các màn trước/sau).
# Chỉ gộp vào Text, Image, Row, Stack: app không bao giờ ẩn/hiện các loại này. Control có thể bị ẩn (Container,
# Column: ô "đang nghĩ", phần đầu Kho tranh...) thì không nhận, để khi nó ẩn đi khoảng trống bên cạnh vẫn còn
# như cũ. (Sau này nếu cần ẩn/hiện một Row hay Stack, hãy bọc nó trong một Container rồi ẩn Container đó.)
# Chỉ áp cho Column/Row có spacing=0 và xếp từ đầu/giữa/cuối (không áp cho SPACE_BETWEEN...): ở đó khoảng
# trống là một phần tử thật của phép chia đều.
_FOLD_INTO = (ft.Text, ft.Image, ft.Row, ft.Stack)
_FOLDABLE_ALIGN = (None, ft.MainAxisAlignment.START, ft.MainAxisAlignment.CENTER, ft.MainAxisAlignment.END)
_SIDED: "weakref.WeakSet[ft.Control]" = weakref.WeakSet()     # đã được body() cộng lề hai bên


def _margin4(m) -> list[float]:
    if m is None:
        return [0, 0, 0, 0]
    if isinstance(m, (int, float)):
        return [m, m, m, m]
    return [m.left or 0, m.top or 0, m.right or 0, m.bottom or 0]


def _add_margin(c: ft.Control, left: float = 0, top: float = 0, right: float = 0, bottom: float = 0) -> None:
    l, t, r, b = _margin4(c.margin)
    c.margin = ft.Margin(left=l + left, top=t + top, right=r + right, bottom=b + bottom)


def _side_margin(c: ft.Control, h: float) -> ft.Control:
    """Lề hai bên cho một mục của body() (thay cho Container bọc ngoài có padding)."""
    if c not in _SIDED:
        _add_margin(c, left=h, right=h)
        _SIDED.add(c)
    return c


def _is_space(c, vertical: bool) -> bool:
    return (getattr(c, "data", None) == SPACE and isinstance(c, ft.Container) and c.content is None
            and c.visible is not False and (c.width is None if vertical else c.height is None))


def _takes_margin(c) -> bool:
    # Row cuộn ngang được Flet bọc trong khung cuộn: thêm lề vào đó làm lệch chữ ~1px -> không gộp vào
    return (isinstance(c, _FOLD_INTO) and c.visible is not False and c.animate_margin is None
            and getattr(c, "scroll", None) is None
            and c.left is None and c.top is None and c.right is None and c.bottom is None)


def _fold(items: list, vertical: bool) -> int:
    """Bỏ các khoảng trống trong một Column (vertical) / Row. Trả về số control đã bỏ."""
    merged: list = []
    removed = 0
    for c in items:
        if _is_space(c, vertical) and merged and _is_space(merged[-1], vertical):
            prev = merged[-1]                                   # hai khoảng trống liền nhau -> một
            if vertical:
                prev.height = (prev.height or 0) + (c.height or 0)
            else:
                prev.width = (prev.width or 0) + (c.width or 0)
            removed += 1
            continue
        merged.append(c)
    out: list = []
    for i, c in enumerate(merged):
        if _is_space(c, vertical):
            size = (c.height if vertical else c.width) or 0
            nxt = merged[i + 1] if i + 1 < len(merged) else None
            prv = out[-1] if out else None
            if size == 0:
                removed += 1
                continue
            if nxt is not None and _takes_margin(nxt):
                _add_margin(nxt, **({"top": size} if vertical else {"left": size}))
                removed += 1
                continue
            if prv is not None and _takes_margin(prv) and (nxt is None or not _is_space(nxt, vertical)):
                _add_margin(prv, **({"bottom": size} if vertical else {"right": size}))
                removed += 1
                continue
        out.append(c)
    if removed:
        items[:] = out                                          # sửa tại chỗ: ai giữ danh sách vẫn đúng
    return removed


def soften_image(img: ft.Image) -> None:
    """Ảnh tranh tải xong thì hiện mờ dần (Flutter tự chạy, không tốn máy chủ). Ảnh đã có sẵn trong bộ nhớ đệm của
    trình duyệt hiện ngay, không mờ lại. Bỏ qua icon SVG và ảnh dạng bytes (camera bàn)."""
    src = img.src
    if (img.fade_in_animation is None and isinstance(src, str) and src
            and not src.lower().endswith(".svg") and not src.startswith("data:")):
        img.fade_in_animation = IMAGE_FADE


def compact(root: ft.Control) -> int:
    """Nén cây control của một màn vừa dựng (xem chú thích ở trên). Trả về số control đã bỏ."""
    removed, todo, seen = 0, [root], set()
    while todo:
        c = todo.pop()
        if id(c) in seen:
            continue
        seen.add(id(c))
        if isinstance(c, ft.Image):
            soften_image(c)
        kids = getattr(c, "controls", None)
        if isinstance(kids, list):
            if (isinstance(c, (ft.Column, ft.Row)) and not c.spacing and c.alignment in _FOLDABLE_ALIGN
                    and not getattr(c, "wrap", False)):
                removed += _fold(kids, isinstance(c, ft.Column))
            todo.extend(k for k in kids if isinstance(k, ft.Control))
        content = getattr(c, "content", None)
        if isinstance(content, ft.Control):
            todo.append(content)
    return removed


def body(controls: Sequence[ft.Control], *, scroll: bool = True, bottom: float = 0,
         auto_scroll: bool = False, ref: ft.Ref | None = None) -> ft.Column:
    """Phần nội dung cuộn. Control có data='bleed' được tràn hết chiều ngang.

    Lề hai bên được đặt thẳng vào `margin` của từng control thay vì bọc mỗi control trong một Container có
    padding: bố cục y hệt (margin cũng chính là padding ở phía trình duyệt) nhưng bớt một control mỗi mục."""
    wrapped = [c if getattr(c, "data", None) in ("bleed", SPACE) else _side_margin(c, GUTTER) for c in controls]
    if bottom:
        wrapped.append(V(bottom))
    col = ft.Column(wrapped, spacing=0, expand=True, ref=ref,
                    scroll=ft.ScrollMode.HIDDEN if scroll else None,
                    auto_scroll=auto_scroll,
                    horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    bodies = BODIES.get()
    if bodies is not None:
        bodies.append(col)
    return col


# ---- Chuyển động -----------------------------------------------------------------------------------------------
# Mọi hiệu ứng dưới đây là hiệu ứng ngầm của Flutter (animate_*): Python chỉ đổi giá trị đích một lần, khung hình do
# máy người xem vẽ (60-120 hình/giây) nên mượt dù máy chủ chỉ gửi vài cập nhật.
#
# Hai mức (theme.RICH_MOTION):
#   chạy trên máy  : các phần hiện lần lượt (mỗi phần một cập nhật, cách nhau ENTER_STAGGER), số đếm lên, rê chuột...
#   trên máy chủ   : vẫn hiện dần kiểu "thác đổ" nhưng gộp vào MỘT cập nhật: mọi phần cùng bắt đầu, phần càng dưới
#                    chạy càng lâu nên về chỗ sau (lệch nhau nhờ thời lượng, không nhờ chờ). Máy chủ 0,1 CPU chỉ gửi
#                    thêm một gói nhỏ cho mỗi màn mở.
ENTER_MAX = 10          # số phần đầu màn được hiện dần (phần dưới màn hình hiện ngay, không ai thấy)
ENTER_STAGGER = 0.05    # giây giữa hai phần kế nhau
ENTER_FADE = ft.Animation(420, ft.AnimationCurve.EASE_OUT)
ENTER_SLIDE = ft.Animation(620, ft.AnimationCurve.EASE_OUT_CUBIC)
HOVER_ANIM = ft.Animation(180, ft.AnimationCurve.EASE_OUT)
IMAGE_FADE = ft.Animation(380, ft.AnimationCurve.EASE_OUT)   # ảnh tải xong thì hiện mờ dần thay vì "bụp" ra


def _cascade(i: int) -> tuple[ft.Animation, ft.Animation]:
    """Bản gộp một cập nhật: phần thứ i mờ->rõ và trượt lâu hơn phần trước một chút (nhìn như hiện lần lượt)."""
    return (ft.Animation(320 + 70 * i, ft.AnimationCurve.EASE_OUT),
            ft.Animation(480 + 95 * i, ft.AnimationCurve.EASE_OUT_CUBIC))


def _holds_hero(c, depth: int = 7) -> bool:
    """Phần này có chứa ảnh "bay" giữa hai màn (Hero) không? Không cho phần đó hiện dần: ảnh vừa bay tới chỗ mà
    khối bọc ngoài còn đang mờ thì ảnh bị tối đi một nhịp."""
    if isinstance(c, ft.Hero):
        return True
    if depth <= 0:
        return False
    content = getattr(c, "content", None)
    kids = [content] if isinstance(content, ft.Control) else []
    more = getattr(c, "controls", None)
    if isinstance(more, list):
        kids += [k for k in more if isinstance(k, ft.Control)]
    return any(_holds_hero(k, depth - 1) for k in kids)


def prepare_items(controls, limit: int = ENTER_MAX, skip_hero: bool = False) -> list[ft.Control]:
    """Đặt tối đa `limit` phần (trong controls) ở trạng thái mờ, lệch xuống một chút, chờ run_entrance đưa về chỗ.
    Bỏ qua khoảng trống, phần đang ẩn và phần đã tự có hiệu ứng riêng. skip_hero: bỏ qua cả phần chứa ảnh đang
    "bay" tới (màn vừa mở từ một ảnh cùng mã Hero, vd trang tranh mở từ Kho tranh)."""
    items: list[ft.Control] = []
    for c in controls:
        if len(items) >= limit:
            break
        if (not isinstance(c, ft.Control) or c.visible is False or getattr(c, "data", None) == SPACE
                or (skip_hero and _holds_hero(c))
                or not hasattr(c, "animate_offset") or c.opacity is not None or c.offset is not None
                or c.animate_opacity is not None or c.animate_offset is not None):
            continue
        c.opacity = 0
        # offset tính theo chiều cao chính phần đó: dòng chữ thấp cần tỉ lệ lớn hơn khối ảnh cao để cùng nhích ~6px
        c.offset = ft.Offset(0, 0.3 if isinstance(c, ft.Text) else 0.05)
        if RICH_MOTION:
            c.animate_opacity, c.animate_offset = ENTER_FADE, ENTER_SLIDE
        else:
            c.animate_opacity, c.animate_offset = _cascade(len(items))
        items.append(c)
    return items


def prepare_entrance(cols: list, skip_hero: bool = False) -> list[ft.Control]:
    """Màn vừa dựng (chưa gửi đi): đặt các phần đầu của (các) cột nội dung ở trạng thái chờ hiện dần.
    Trả về danh sách phần đó để run_entrance lần lượt đưa về chỗ."""
    items: list[ft.Control] = []
    for col in cols:
        items += prepare_items(getattr(col, "controls", None) or [], ENTER_MAX - len(items), skip_hero)
    return items


async def run_entrance(items: list[ft.Control]) -> None:
    """Đưa các phần về chỗ. Trên máy: từng phần, cách nhau ENTER_STAGGER giây (mỗi phần một cập nhật nhỏ).
    Trên máy chủ: tất cả trong một cập nhật (độ lệch nằm sẵn trong thời lượng hiệu ứng, xem _cascade)."""
    await asyncio.sleep(0.04)              # để khung hình "mờ" kịp vẽ trước
    if not RICH_MOTION:
        update_all(items)
        return
    for c in items:
        c.opacity = 1
        c.offset = ft.Offset(0, 0)
        try:
            c.update()
        except Exception:                  # màn đã bị thay
            return
        await asyncio.sleep(ENTER_STAGGER)


def update_all(items: list[ft.Control], **props) -> None:
    """Đưa các phần về trạng thái cuối (rõ, đúng chỗ, đúng cỡ; props = thuộc tính đặt thêm) và gửi đi trong MỘT gói."""
    page = None
    for c in items:
        c.opacity = 1
        if c.offset is not None:
            c.offset = ft.Offset(0, 0)
        if c.scale is not None:
            c.scale = 1
        for k, v in props.items():
            setattr(c, k, v)
        if page is None:
            try:
                page = c.page
            except Exception:
                page = None
    if page is None:
        return
    try:
        page.update(*items)
    except Exception:                      # màn đã bị thay / mất kết nối
        pass


def _hover_handler(box: ft.Container, lift: float):
    def on_hover(e):
        on = e.data in (True, "true")
        box.scale = lift if on else 1
        try:
            box.update()
        except Exception:
            pass
    return on_hover


def add_hover(root: ft.Control) -> int:
    """Rê chuột lên thứ bấm được (thẻ, nút, hàng...): nhích to lên rất nhẹ, rời chuột thì về cũ. Chỉ gắn cho
    Container có on_click mà chưa có hiệu ứng rê / phóng riêng. Nút nhỏ (≤ 64px) nhích rõ hơn thẻ to."""
    if not RICH_MOTION:
        return 0
    n, todo, seen = 0, [root], set()
    while todo:
        c = todo.pop()
        if id(c) in seen:
            continue
        seen.add(id(c))
        if (isinstance(c, ft.Container) and c.on_click is not None and c.on_hover is None
                and c.animate_scale is None and c.scale is None and not c.disabled):
            w = c.width if isinstance(c.width, (int, float)) else None
            c.scale = 1
            c.animate_scale = HOVER_ANIM
            c.on_hover = _hover_handler(c, 1.06 if w is not None and w <= 64 else 1.015)
            n += 1
        kids = getattr(c, "controls", None)
        if isinstance(kids, list):
            todo.extend(k for k in kids if isinstance(k, ft.Control))
        content = getattr(c, "content", None)
        if isinstance(content, ft.Control):
            todo.append(content)
    return n


class _EnterColumn(ft.Column):
    """Cột tự cho các phần của mình hiện dần lần lượt khi vừa lên màn hình (dùng trong bảng trượt, nơi app không
    biết lúc nào bảng mở xong). data = danh sách phần đã đặt trạng thái ban đầu (prepare_entrance)."""

    def did_mount(self):
        super().did_mount()
        items = self.data or []
        if items:
            try:
                self.page.run_task(run_entrance, items)
            except Exception:
                pass


def enter_column(controls: list, **kw) -> ft.Column:
    """ft.Column mà các phần đầu hiện dần lần lượt khi cột vừa lên màn hình (chỉ khi chạy trên máy)."""
    col = _EnterColumn(controls, **kw)
    col.data = prepare_entrance([col])
    return col


class _PopIn(ft.Stack):
    """Lớp các ô số trên tranh: vừa lên màn hình thì từng ô "bật" ra (to dần + rõ dần) lần lượt.
    data = các ô (đã đặt nhỏ & mờ sẵn, xem pop_prepare)."""

    def did_mount(self):
        super().did_mount()
        items = self.data or []
        if not items:
            return

        async def run():
            await asyncio.sleep(0.25)
            if not RICH_MOTION:                # máy chủ: một gói, ô sau bật lâu hơn ô trước một chút
                update_all(items)
                return
            for c in items:
                c.scale, c.opacity = 1, 1
                try:
                    c.update()
                except Exception:
                    return
                await asyncio.sleep(0.03)
        try:
            self.page.run_task(run)
        except Exception:
            pass


def pop_prepare(c: ft.Control, i: int = 0) -> ft.Control:
    """Đặt một ô số ở trạng thái chờ "bật" ra (nhỏ, trong suốt) cho _PopIn. i: thứ tự ô (bản máy chủ: ô sau bật
    lâu hơn một chút để vẫn thấy lần lượt dù chỉ một cập nhật)."""
    c.scale, c.opacity = 0.3, 0
    extra = 0 if RICH_MOTION else 45 * i
    c.animate_scale = ft.Animation(420 + extra, ft.AnimationCurve.EASE_OUT_BACK)
    c.animate_opacity = ft.Animation(220 + extra, ft.AnimationCurve.EASE_OUT)
    return c


def pop_layer(marks: list, popped: list, **kw) -> ft.Stack:
    """Stack các ô số; popped = các ô (con của marks) sẽ bật ra lần lượt khi lớp vừa lên màn hình."""
    layer = _PopIn(marks, **kw)
    layer.data = popped
    return layer


class GrowBar(ft.Container):
    """Phần tô màu của một thanh %: hiện ra rộng 0 rồi mọc dần tới bề rộng đích (data) khi vừa lên màn hình.
    delay: chờ thêm (giây) trước khi mọc, để nhiều thanh mọc so le. Mỗi thanh chỉ một cập nhật nhỏ (cả trên máy chủ)."""

    def did_mount(self):
        super().did_mount()
        target = float(self.data or 0)
        if self.width == target:
            return
        delay = getattr(self, "_delay", 0.0)

        async def grow():
            await asyncio.sleep(0.18 + delay)
            self.width = target
            try:
                self.update()
            except Exception:
                pass
        try:
            self.page.run_task(grow)
        except Exception:
            self.width = target


def grow_bar(width: float, pct: float, *, height: float = 8, delay: float = 0.0, colors=None,
             track: str = TINT, ms: int = 900) -> ft.Container:
    """Thanh % bo tròn: rãnh nhạt + phần tô chuyển sắc mọc dần (GrowBar). width: bề rộng thật của rãnh."""
    target = max(0.0, min(1.0, pct)) * width
    fill = GrowBar(width=0, height=height, border_radius=height / 2, data=target,
                   gradient=ft.LinearGradient(begin=ft.Alignment.CENTER_LEFT, end=ft.Alignment.CENTER_RIGHT,
                                              colors=colors or [WINE_LIGHT, PRIMARY]),
                   animate=ft.Animation(ms, ft.AnimationCurve.EASE_OUT_CUBIC))
    fill._delay = delay
    return ft.Container(ft.Row([fill], spacing=0), width=width, height=height, border_radius=height / 2,
                        bgcolor=track, clip_behavior=ft.ClipBehavior.HARD_EDGE)


def backdrop(content: ft.Control) -> ft.Container:
    """Nền kem có vài vầng màu rất mờ (hồng đất, vàng nhạt) để lớp kính phía trên có chiều sâu.
    Chỉ là gradient tĩnh, vẽ một lần: không tốn gì khi cuộn."""
    layer = ft.Container(content, expand=True, gradient=ft.RadialGradient(
        center=ft.Alignment(-1.1, 1.05), radius=0.95, colors=[BLOB_GOLD, f"{BLOB_GOLD},0"]))
    layer = ft.Container(layer, expand=True, gradient=ft.RadialGradient(
        center=ft.Alignment(1.15, -0.85), radius=0.8, colors=[BLOB_ROSE, f"{BLOB_ROSE},0"]))
    return ft.Container(layer, expand=True, bgcolor=BG)


def glass(content: ft.Control | None = None, *, radius: float = 16, padding=None, strong: bool = False,
          shadow: bool = False, on_click: Handler = None, **kw) -> ft.Container:
    """Khung kính mờ: nền trắng trong suốt, viền sáng mảnh, bóng nâu rất nhẹ (tuỳ chọn)."""
    return ft.Container(
        content, bgcolor=GLASS_STRONG if strong else GLASS, border_radius=radius, padding=padding,
        border=ft.Border.all(1, GLASS_EDGE),
        shadow=[ft.BoxShadow(blur_radius=22, spread_radius=-8, offset=ft.Offset(0, 8),
                             color=f"{SHADOW_INK},0.16")] if shadow else None,
        on_click=on_click, **kw)


def screen(route: str, content: ft.Control, *, top: ft.Control | None = None,
           footer: ft.Control | None = None, nav: ft.Control | None = None,
           aside: ft.Control | None = None) -> ft.View:
    """Lắp một màn hình hoàn chỉnh: (thanh trạng thái) + top bar + nội dung + footer + nav.

    Màn hình rộng (máy tính): cột nội dung rộng tối đa MAX_W đặt giữa; nếu có `aside`
    (vd tranh lớn ở màn chat) thì aside chiếm phần bên trái, cột nội dung bên phải.
    Thanh điều hướng (nav): máy tính đặt gọn ở góc trên; điện thoại nổi ở cạnh dưới. Màn có footer
    (ô chat) thì thanh nằm ngay dưới footer, không đè lên ô nhập."""
    fw = FRAME_W.get()
    floating = nav is not None and not fw and footer is None
    hint = nav.data.get("hint") if floating and isinstance(nav.data, dict) else None
    if floating and isinstance(content, ft.Column) and content.scroll:
        content.controls.append(V(NAV_CLEAR))     # cuộn hết trang thì mục cuối vẫn nằm trên thanh nổi
        if hint is not None and isinstance(hint.data, dict) and hint.data.get("clear") is not None:
            content.controls.append(hint.data["clear"])   # ... và trên cả bong bóng "Quét tranh ngay"
    parts: list[ft.Control] = []
    if MOCK_DEVICE:
        parts.append(_status_bar())
    if top is not None:
        parts.append(top)
    parts.append(content)
    if footer is not None:
        parts.append(footer)
    if nav is not None and not fw and footer is not None:
        # Khoảng hở dưới thanh là lề của chính thanh: ẩn thanh (bàn phím mở, xem hide_nav_while_typing)
        # thì hàng này cao 0, ô nhập nằm sát bàn phím.
        nav.margin = ft.Margin.only(bottom=NAV_GAP)
        parts.append(ft.Row([nav], alignment=ft.MainAxisAlignment.CENTER))
    if MOCK_DEVICE:
        parts.append(_home_indicator())
    col = ft.Column(parts, spacing=0, expand=True,
                    horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    if fw:
        main = ft.Container(col, width=fw)
        if aside is not None:
            layout: ft.Control = ft.Row([ft.Container(aside, expand=True), main], spacing=0,
                                        vertical_alignment=ft.CrossAxisAlignment.STRETCH, expand=True)
        else:
            layout = ft.Row([main], spacing=0, alignment=ft.MainAxisAlignment.CENTER,
                            vertical_alignment=ft.CrossAxisAlignment.STRETCH, expand=True)
        if nav is not None:
            header = ft.Container(ft.Row([nav], alignment=ft.MainAxisAlignment.END),
                                  padding=ft.Padding.only(left=GUTTER, right=GUTTER, top=12, bottom=4))
            layout = ft.Column([header, layout], spacing=0, expand=True,
                               horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    else:
        layout = col
    if floating:
        # Thanh nổi đè lên nội dung; phần trống hai bên thanh vẫn chạm xuyên xuống nội dung bên dưới.
        bar: ft.Control = nav if hint is None else ft.Column(
            [hint, V(4), nav], spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
        dock = ft.Container(ft.Row([bar], alignment=ft.MainAxisAlignment.CENTER),
                            left=0, right=0, bottom=NAV_GAP)
        layout = ft.Stack([layout, dock], expand=True, fit=ft.StackFit.EXPAND)
    root: ft.Control = layout if MOCK_DEVICE else ft.SafeArea(layout, expand=True)
    return ft.View(route=route, controls=[backdrop(root)], padding=0, spacing=0, bgcolor=BG)


def card(content: ft.Control, *, bgcolor: str = GLASS, border: str | None = GLASS_EDGE,
         padding=None, radius: float = RADIUS, on_click: Handler = None, **kw) -> ft.Container:
    return ft.Container(content, bgcolor=bgcolor,
                        border=ft.Border.all(1, border) if border else None,
                        border_radius=radius, padding=padding, on_click=on_click,
                        clip_behavior=ft.ClipBehavior.ANTI_ALIAS, **kw)


def source_line(text: str, on_click: Handler = None, size: float = 10) -> ft.Container:
    """Dòng nguồn có icon sách: '📖 Thông tin & ảnh: Bảo tàng Louvre, Paris ↗'."""
    return ft.Container(ft.Row([icon("book-open", 15, MUTED), H(8.5), T(text, size, 400, MUTED,
                                                                       expand=True)],
                               spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                        on_click=on_click)


def surface_field(**kw) -> dict:
    """Thuộc tính chung cho TextField không viền đặt trong khung tự vẽ."""
    return dict(border=ft.InputBorder.NONE, dense=True, filled=False,
                cursor_color=PRIMARY, content_padding=ft.Padding.all(0), **kw)


def snack(page: ft.Page, message: str, ic: str = "check") -> None:
    """Thông báo nổi cùng tông AURA: thẻ kem sáng, viền be, biểu tượng đỏ rượu trong vòng hồng nhạt
    (không dùng khối đen mặc định của Flutter)."""
    page.show_dialog(ft.SnackBar(
        ft.Row([ft.Container(icon(ic, 15, PRIMARY), width=30, height=30, border_radius=15, bgcolor=TINT,
                             alignment=ft.Alignment.CENTER),
                H(12), T(message, 13, 500, INK, expand=True, lh=1.4)],
               spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        bgcolor=SURFACE, behavior=ft.SnackBarBehavior.FLOATING, elevation=3,
        shape=ft.RoundedRectangleBorder(radius=16, side=ft.BorderSide(1, BORDER)),
        padding=ft.Padding.only(left=12, right=16, top=10, bottom=10),
        margin=ft.Margin.only(left=16, right=16, bottom=NAV_CLEAR)))


def bottom_sheet(page: ft.Page, title: str, text: str) -> None:
    """Bảng trượt từ dưới lên, cao vừa đúng nội dung (scrollable=True cho phép cao hơn
    mức mặc định 9/16 màn hình khi nội dung dài)."""
    page.show_dialog(ft.BottomSheet(
        ft.Container(ft.Column([
            ft.Container(ft.Container(width=36, height=4, bgcolor=BORDER, border_radius=2),
                         alignment=ft.Alignment.CENTER),
            V(18), T(title, 23, 400, INK, serif=True), V(10), T(text, 14, 400, INK), V(12),
        ], spacing=0, tight=True), padding=ft.Padding.only(left=24, right=24, top=12, bottom=24)),
        bgcolor=BG, show_drag_handle=False, scrollable=True,
    ))


__all__ = [n for n in dir() if not n.startswith("_")] + ["_status_bar"]


def avatar(profile, size: float = 36, on_click: Handler = None) -> ft.Container:
    """Ảnh đại diện tròn: ảnh từ tài khoản Google nếu có, không thì chữ cái đầu."""
    if profile is not None and getattr(profile, "avatar_url", ""):
        inner: ft.Control = ft.Image(src=profile.avatar_url, width=size, height=size,
                                     fit=ft.BoxFit.COVER,
                                     error_content=T(profile.initials, size * 0.4, 400, PRIMARY,
                                                     serif=True, ls=0, lh=1.0))
    else:
        initials = profile.initials if profile is not None else "A"
        inner = T(initials, size * 0.4, 400, PRIMARY, serif=True, ls=0, lh=1.0)
    return ft.Container(inner, width=size, height=size, border_radius=size / 2, bgcolor=TINT,
                        border=ft.Border.all(1.5, PRIMARY), alignment=ft.Alignment.CENTER,
                        clip_behavior=ft.ClipBehavior.ANTI_ALIAS, on_click=on_click)
