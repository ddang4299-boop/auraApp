"""Đồ dựng bảo tàng dùng chung: khung tranh mạ vàng, đèn rọi treo trần, tường phòng trưng bày, sàn gỗ, biển đồng.

Mọi thứ chỉ là Container + gradient + vài hình vẽ tĩnh (Flutter vẽ một lần, không có hiệu ứng chạy liên tục), nên nhẹ
cho điện thoại yếu và cho máy chủ. Dùng ở trang Tổng quan tranh (screens/painting.py) và màn Bảo tàng
(screens/museum.py).

    ═══════╤═══════  thanh ray đèn trên trần
          ▟▙        đầu đèn rọi, mặt kính sáng vàng
         ╱  ╲       chùm sáng vàng hắt xuống, nhạt dần
    ┌ viền ngoài mạ vàng (gờ cong, ánh kim chéo) ┐
    │ ┌ gờ trong (ánh kim ngược chiều) ┐         │
    │ │ ┌ mép tối ┐ tranh lấp kín khung (không có giấy bồi trắng)
"""
from __future__ import annotations

import asyncio

import flet as ft
import flet.canvas as cv

from .ui import T, V

# ---- Màu --------------------------------------------------------------------------------------------------------
GOLD_HI = "#F6E3A8"        # chỗ bắt sáng
GOLD = "#CFA14C"
GOLD_MID = "#B5873A"
GOLD_LO = "#7E5A20"        # chỗ khuất
GOLD_EDGE = "#3E2A0E"      # viền ngoài cùng
MAT = "#F4EEE2"            # giấy bồi
SPOT = "#FFE8B5"           # ánh đèn rọi ấm
BEAM = "#FFD27A"           # màu chùm sáng (vàng ấm hơn một chút để nổi trên tường màu)
LAMP_H = 18                # chiều cao đầu đèn (tính cả cuống treo)
TRACK = "#14100C"          # thanh ray đèn
WOOD = ["#6E4E33", "#4E3421"]   # sàn gỗ
BRASS_INK = "#24180A"

# Tường từng phòng theo chặng (cùng thứ tự content/explore/periods.json): (đỉnh tường, chân tường, chữ nhấn)
# tường tối (phòng bảo tàng tắt đèn chung, chỉ đèn rọi chiếu tranh), vẫn giữ sắc màu từng chặng
WALLS = [("#1D2E27", "#0F1A15", "#E9CF8F"),     # sơ kỳ: xanh rêu
         ("#3B1620", "#1F0A10", "#F0D28E"),     # đỉnh cao: đỏ rượu
         ("#1C2632", "#0E141B", "#E6CC8C")]     # hậu kỳ: xanh đá
WALL_DEFAULT = WALLS[1]


def wall_colors(i: int | None) -> tuple[str, str, str]:
    return WALLS[i % len(WALLS)] if i is not None and i >= 0 else WALL_DEFAULT


def frame_inset(mould: float, mat: float = 0) -> float:
    """Khoảng từ mép ngoài khung tới mép ảnh (một bên): để tính cỡ ảnh vừa một bề rộng khung cho trước."""
    return 1 + mould + 2 + (1.5 + mat if mat > 0 else 0) + 1


def gilded_frame(content: ft.Control, *, mould: float = 11, mat: float = 0, shadow: bool = True,
                 mat_color: str = MAT) -> ft.Container:
    """Khung tranh mạ vàng kiểu bảo tàng bao quanh `content` (ảnh tranh, đúng cỡ). mould: bề dày nẹp vàng.
    Mặc định tranh lấp kín lòng khung (mat=0); mat > 0 thì có thêm viền giấy bồi kem rộng `mat`.
    Tổng cộng mỗi bên rộng thêm frame_inset(mould, mat)."""
    sight = ft.Container(content, border=ft.Border.all(1, "#000000,0.55"))     # mép tối sát tranh
    if mat > 0:
        shade, light = ft.BorderSide(1.5, "#5A3E1A,0.35"), ft.BorderSide(1.5, "#FFFFFF,0.55")
        sight = ft.Container(sight, padding=mat, bgcolor=mat_color,
                             border=ft.Border(top=shade, left=shade, right=light, bottom=light))
    lip = ft.Container(sight, padding=2, gradient=ft.LinearGradient(
        begin=ft.Alignment.TOP_LEFT, end=ft.Alignment.BOTTOM_RIGHT, colors=[GOLD_LO, "#4A3312", GOLD_LO]))
    inner_pad = round(mould * 0.42, 1)
    inner = ft.Container(lip, padding=inner_pad, gradient=ft.LinearGradient(
        begin=ft.Alignment.BOTTOM_RIGHT, end=ft.Alignment.TOP_LEFT,
        colors=[GOLD_HI, GOLD, GOLD_LO, GOLD_MID, GOLD_HI], stops=[0, 0.28, 0.52, 0.78, 1]))
    return ft.Container(
        inner, padding=mould - inner_pad, border=ft.Border.all(1, GOLD_EDGE),
        gradient=ft.LinearGradient(begin=ft.Alignment.TOP_LEFT, end=ft.Alignment.BOTTOM_RIGHT,
                                   colors=[GOLD_HI, "#DDB566", GOLD_LO, "#E2C179", GOLD_LO],
                                   stops=[0, 0.3, 0.55, 0.8, 1]),
        shadow=[ft.BoxShadow(blur_radius=30, spread_radius=-4, offset=ft.Offset(0, 18), color="#000000,0.45"),
                ft.BoxShadow(blur_radius=5, offset=ft.Offset(0, 2), color="#000000,0.3")] if shadow else None)


def plaque(top: str, bottom: str = "", *, width: float | None = None, size: float = 10) -> ft.Container:
    """Biển đồng nhỏ dưới tranh: dòng trên in hoa giãn chữ, dòng dưới chữ có chân."""
    lines: list[ft.Control] = [T(top.upper(), size - 1.5, 700, BRASS_INK, ls=0.5, max_lines=2,
                                 align=ft.TextAlign.CENTER, lh=1.2)]
    if bottom:
        lines += [V(3), T(bottom, size + 1, 500, BRASS_INK, serif=True, max_lines=2, align=ft.TextAlign.CENTER,
                          lh=1.25)]
    return ft.Container(ft.Column(lines, spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        width=width, border_radius=2, border=ft.Border.all(1, "#8A6A2E"),
                        padding=ft.Padding.symmetric(horizontal=8, vertical=6),
                        # đồng sáng (chữ tối đọc rõ trên nền tối của phòng), vẫn có vệt bóng như kim loại
                        gradient=ft.LinearGradient(begin=ft.Alignment.TOP_LEFT, end=ft.Alignment.BOTTOM_RIGHT,
                                                   colors=["#F6E7BF", "#E2C68A", "#F1DEAE", "#D9B979"]),
                        shadow=[ft.BoxShadow(blur_radius=6, offset=ft.Offset(0, 3), color="#000000,0.35")])


def _beam(cx: float, y0: float, y1: float, top_w: float, bottom_w: float, alpha: float, blur: float,
          stops: list[float] | None = None) -> cv.Path:
    """Một chùm sáng hình thang: hẹp ở đầu đèn, loe dần xuống, đậm ở trên và nhạt về 0 ở dưới. blur làm mềm mép."""
    return cv.Path(
        [cv.Path.MoveTo(cx - top_w / 2, y0), cv.Path.LineTo(cx + top_w / 2, y0),
         cv.Path.LineTo(cx + bottom_w / 2, y1), cv.Path.LineTo(cx - bottom_w / 2, y1), cv.Path.Close()],
        paint=ft.Paint(style=ft.PaintingStyle.FILL, blur_image=blur or None, gradient=ft.PaintLinearGradient(
            begin=(cx, y0), end=(cx, y1),
            colors=[f"{BEAM},{alpha}", f"{BEAM},{round(alpha * 0.42, 3)}", f"{BEAM},0"],
            color_stops=stops or [0, 0.45, 1])))


def lamp_glow(cx: float, scale: float = 1.0) -> list[cv.Shape]:
    """Phần SÁNG của đầu đèn: quầng sáng nhỏ quanh mặt kính + mặt kính vàng sáng (vẽ đè lên mặt kính tắt)."""
    k = scale
    return [cv.Circle(cx, 16.5 * k, 9 * k, paint=ft.Paint(color=f"{SPOT},0.55", blur_image=6 * k)),   # quầng
            cv.Oval(cx - 8 * k, 14.6 * k, 16 * k, 3.6 * k, paint=ft.Paint(color="#FFF4D6"))]           # mặt kính


def lamp_shapes(cx: float, scale: float = 1.0, lit: bool = True) -> list[cv.Shape]:
    """Đầu đèn rọi treo trên ray (vẽ ở toạ độ cx, đỉnh y=0): cuống ngắn, thân đèn đồng sẫm chúc xuống, mặt kính
    (lit: sáng vàng có quầng; không thì kính tối, chờ bật bằng lamp_glow)."""
    k = scale
    body = ft.Paint(style=ft.PaintingStyle.FILL, gradient=ft.PaintLinearGradient(
        begin=(cx - 8 * k, 0), end=(cx + 8 * k, 0), colors=["#5A4630", "#2A2016", "#0F0B07", "#3A2D1E"],
        color_stops=[0, 0.35, 0.7, 1]))
    return [
        cv.Rect(cx - 1.2 * k, 0, 2.4 * k, 6 * k, paint=ft.Paint(color="#1E1710")),             # cuống
        cv.Rect(cx - 4 * k, 4.5 * k, 8 * k, 3 * k, border_radius=1.5 * k,
                paint=ft.Paint(color="#2E2418")),                                              # khớp
        cv.Path([cv.Path.MoveTo(cx - 5 * k, 7 * k), cv.Path.LineTo(cx + 5 * k, 7 * k),
                 cv.Path.LineTo(cx + 8 * k, 16 * k), cv.Path.LineTo(cx - 8 * k, 16 * k), cv.Path.Close()],
                paint=body),                                                                   # thân đèn
        cv.Oval(cx - 8 * k, 14.6 * k, 16 * k, 3.6 * k, paint=ft.Paint(color="#4A3E2C")),          # kính tắt
    ] + (lamp_glow(cx, scale) if lit else [])


class Lamp:
    """Một đèn rọi đang TẮT (spotlight(..., lamps=[...])), chờ switch_on bật.
    lights: các lớp ánh sáng (chùm, vũng sáng, mặt kính), sáng dần từ OFF lên 1.
    reveal: [(phần, độ rõ cuối)] hiện dần khi đèn đã sáng hẳn (lớp tối phủ tranh -> 0, biển đồng -> 1)."""

    def __init__(self, lights: list[ft.Control], reveal: list[tuple[ft.Control, float]]):
        self.lights, self.reveal = lights, reveal


DIM = 0.6                     # lớp tối phủ lên tranh khi đèn còn tắt
# đèn "tắt" vẫn vẽ ở độ rõ rất nhỏ (mắt không thấy): độ rõ 0 thì Flutter bỏ hẳn lớp đó, lúc bật phải dựng lại
# chùm sáng làm mờ (~0,1 s) nên đèn sáng lên bị giật
OFF = 0.02
# Hiệu ứng gắn sẵn từ lúc dựng: Flutter chỉ chạy hiệu ứng khi giá trị ĐỔI trên một phần đã có hiệu ứng.
LIGHT_ANIM = ft.Animation(1300, ft.AnimationCurve.EASE_IN_OUT)    # đèn sáng dần
REVEAL_ANIM = ft.Animation(1500, ft.AnimationCurve.EASE_IN_OUT)   # tranh, biển đồng sáng theo, chậm hơn một chút


async def switch_on(page: ft.Page, rooms: list[list[Lamp]], *, start: float = 0.9) -> None:
    """Bật toàn bộ đèn cùng lúc, sáng dần lên (không chớp); tranh và biển đồng sáng theo.
    start: chờ màn trượt vào xong (~0,8 s) để người xem kịp thấy phòng tối. Chỉ MỘT gói cập nhật cho cả bảo tàng."""
    await asyncio.sleep(start)
    changed: list[ft.Control] = []
    for room in rooms:
        for lamp in room:
            for c in lamp.lights:
                c.opacity = 1
                changed.append(c)
            for c, target in lamp.reveal:
                c.opacity = target
                changed.append(c)
    if changed:
        try:
            page.update(*changed)
        except Exception:                     # đã rời màn / mất kết nối
            pass


def lights_on_now(rooms: list[list[Lamp]]) -> None:
    """Đèn sáng sẵn (không chạy hiệu ứng), vd không có page để chạy."""
    for room in rooms:
        for lamp in room:
            for c in lamp.lights:
                c.opacity = 1
            for c, target in lamp.reveal:
                c.opacity = target


def spotlight(content: ft.Control, w: float, h: float, *, top: float = 30, side: float = 20, bottom: float = 0,
              strength: float = 0.34, lamp: bool = True, lamp_scale: float = 1.0,
              lamps: list | None = None) -> ft.Stack:
    """Đèn rọi treo trần hắt chùm sáng vàng xuống tranh, như trong phòng trưng bày.

    content: khung tranh cỡ w×h; trả về khối cỡ (w + 2*side)×(top + h + bottom), khung nằm cách đỉnh `top`.
    Lớp dưới (sau khung): chùm sáng loe từ đầu đèn xuống tới gần chân khung + vũng sáng trên tường ngay trên khung.
    Lớp trên (đè lên tranh, kiểu hoà sáng SCREEN): một chùm rất nhạt làm nửa trên bức tranh sáng hơn, như ánh đèn
    rơi trên mặt tranh. Mọi thứ nằm gọn trong khối: đặt trong hàng cuộn ngang cũng không bị cắt thành vệt.
    lamps: truyền một danh sách thì đèn bắt đầu TẮT (tranh tối) và một Lamp được thêm vào để switch_on bật."""
    W, Ht = w + 2 * side, top + h + bottom
    cx = W / 2
    y0 = (LAMP_H - 2) * lamp_scale if lamp else 0
    back = [
        _beam(cx, y0, top + h * 0.98, 14 * lamp_scale, min(W, w + side * 1.4), min(0.8, strength * 1.0), 9),
        _beam(cx, y0, top + h * 0.72, 10 * lamp_scale, w * 0.8, min(0.9, strength * 1.25), 5, [0, 0.35, 1]),
    ]
    pool = ft.Container(width=w * 1.15, height=top * 1.5, left=(W - w * 1.15) / 2, top=top - top * 0.95,
                        gradient=ft.RadialGradient(center=ft.Alignment(0, 0.25), radius=0.62,
                                                   colors=[f"{SPOT},{round(strength * 0.9, 3)}", f"{SPOT},0"]))
    wash = cv.Path(
        [cv.Path.MoveTo(cx - w * 0.3, top), cv.Path.LineTo(cx + w * 0.3, top),
         cv.Path.LineTo(cx + w * 0.55, top + h * 0.75), cv.Path.LineTo(cx - w * 0.55, top + h * 0.75),
         cv.Path.Close()],
        paint=ft.Paint(style=ft.PaintingStyle.FILL, blend_mode=ft.BlendMode.SCREEN, blur_image=12,
                       gradient=ft.PaintLinearGradient(begin=(cx, top), end=(cx, top + h * 0.75),
                                                       colors=[f"{SPOT},{round(strength * 0.5, 3)}", f"{SPOT},0"])))
    framed = ft.Container(content, left=side, top=top)
    if lamps is None:
        layers: list[ft.Control] = [
            pool,
            cv.Canvas(back, width=W, height=Ht, left=0, top=0),
            framed,
            cv.Canvas([wash] + (lamp_shapes(cx, lamp_scale) if lamp else []), width=W, height=Ht, left=0, top=0),
        ]
        return ft.Stack(layers, width=W, height=Ht, clip_behavior=ft.ClipBehavior.NONE)
    # đèn tắt: ánh sáng nằm ở hai lớp riêng (sau khung / đè lên tranh) để bật bằng độ rõ; thân đèn luôn hiện
    glow_back = ft.Container(ft.Stack([pool, cv.Canvas(back, width=W, height=Ht, left=0, top=0)],
                                      width=W, height=Ht, clip_behavior=ft.ClipBehavior.NONE),
                             left=0, top=0, width=W, height=Ht, opacity=OFF, animate_opacity=LIGHT_ANIM)
    dim = ft.Container(left=side, top=top, width=w, height=h, bgcolor="#000000", opacity=DIM,
                       animate_opacity=REVEAL_ANIM)
    glow_front = ft.Container(cv.Canvas([wash] + (lamp_glow(cx, lamp_scale) if lamp else []), width=W, height=Ht),
                              left=0, top=0, width=W, height=Ht, opacity=OFF, animate_opacity=LIGHT_ANIM)
    layers = [glow_back, framed, dim,
              cv.Canvas(lamp_shapes(cx, lamp_scale, lit=False) if lamp else [], width=W, height=Ht, left=0, top=0),
              glow_front]
    lamps.append(Lamp([glow_back, glow_front], [(dim, 0.0)]))
    return ft.Stack(layers, width=W, height=Ht, clip_behavior=ft.ClipBehavior.NONE)


def track(height: float = 4) -> ft.Container:
    """Thanh ray đèn chạy ngang trần phòng (các đầu đèn rọi treo ngay dưới)."""
    return ft.Container(height=height, data="bleed", gradient=ft.LinearGradient(
        begin=ft.Alignment.TOP_CENTER, end=ft.Alignment.BOTTOM_CENTER, colors=["#4A3C2C", TRACK, "#000000"]),
        shadow=[ft.BoxShadow(blur_radius=6, offset=ft.Offset(0, 2), color="#000000,0.45")])


def floor(height: float = 18) -> ft.Container:
    """Chân tường (len chân tường tối) + sàn gỗ."""
    return ft.Container(ft.Column([ft.Container(height=3, bgcolor="#000000,0.35"),
                                   ft.Container(height=height, gradient=ft.LinearGradient(
                                       begin=ft.Alignment.TOP_CENTER, end=ft.Alignment.BOTTOM_CENTER,
                                       colors=WOOD))], spacing=0, tight=True))


def wall(content: ft.Control, *, period: int | None = None, floor_h: float = 18, pad_top: float = 0,
         pad_bottom: float = 18) -> ft.Container:
    """Mảng tường phòng trưng bày tràn hết bề ngang (data="bleed" trong body()): sơn màu theo chặng, sáng dần lên
    phía trên như có đèn trần, dưới cùng là sàn gỗ."""
    top, bottom, _ = wall_colors(period)
    lit = ft.Container(ft.Container(content, padding=ft.Padding.only(top=pad_top, bottom=pad_bottom)),
                       gradient=ft.RadialGradient(center=ft.Alignment(0, -1.3), radius=1.25,
                                                  colors=["#FFFFFF,0.05", "#FFFFFF,0"]))
    return ft.Container(ft.Column([lit, floor(floor_h)], spacing=0, tight=True,
                                  horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
                        gradient=ft.LinearGradient(begin=ft.Alignment.TOP_CENTER, end=ft.Alignment.BOTTOM_CENTER,
                                                   colors=[top, bottom]),
                        data="bleed")
