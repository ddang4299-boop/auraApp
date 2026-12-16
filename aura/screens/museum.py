"""Màn Bảo tàng (/museum): dạo các phòng trưng bày, mỗi phòng một chặng của thời Phục Hưng.

Tách riêng khỏi Kho tranh (Kho tranh là danh mục để tìm, lọc, lưu tranh; Bảo tàng là nơi "đi dạo" ngắm tranh).
Vào từ thẻ "Dạo bảo tàng" ở trang Khám phá.

Mỗi phòng: tường sơn màu riêng theo chặng, thanh ray đèn trên trần, mỗi bức treo trong khung mạ vàng (tranh lấp kín
lòng khung) dưới một đèn rọi hắt chùm sáng vàng xuống, biển đồng tên họa sĩ và tên tranh bên dưới, sàn gỗ. Vuốt ngang
để đi dọc bức tường; chạm một bức thì ảnh bay sang trang tranh (ft.Hero), chạm tên phòng thì đọc về chặng đó.
Vào bảo tàng thì các phòng còn tối, rồi toàn bộ đèn cùng sáng dần lên (không chớp), tranh sáng theo
(aura/museum.switch_on, chạy một lần khi màn vừa hiện). Ngoài lúc đó chỉ có gradient, hình vẽ tĩnh và bóng tĩnh.
"""
from __future__ import annotations

import asyncio

import flet as ft

from ..data import CATALOG, Painting
from ..museum import (REVEAL_ANIM, WALLS, Lamp, frame_inset, gilded_frame, lights_on_now, plaque, spotlight,
                      switch_on, track, wall, wall_colors)
from ..progress import first_year, period_of
from ..topics import PERIODS
from ..ui import H, T, V, hero_tag, icon

ROOM_MAX = 8                     # số tranh treo tối đa mỗi phòng
DARK = "#0D0A08"                 # khe tối giữa các phòng (như hành lang tắt đèn)
OPEN_MS = 120
ROMAN = ["I", "II", "III", "IV", "V", "VI"]
TOP_H = 52                       # chỗ cho nút quay lại nổi ở góc trên (trên tên phòng đầu tiên)
PLAQUE_DARK = 0.35               # biển đồng khi đèn còn tắt


class Size:
    """Cỡ tranh theo màn hình: nhỏ gọn để một màn điện thoại thấy được 2–3 bức trên cùng bức tường."""

    def __init__(self, app):
        pw = app.page_width
        ph = float(app.page.height or 820)
        self.pw = pw
        self.img_h = max(130.0, min(ph * 0.19, 220.0))     # chiều cao tối đa của ảnh tranh
        self.img_w = min(pw * 0.40, 280.0)                 # bề ngang tối đa (tranh ngang)
        self.mould = 7 if pw < 600 else 9                  # nẹp vàng
        self.spot = 40                                     # từ ray đèn tới đỉnh khung (đèn + chùm sáng)
        self.side = 14                                     # tường hai bên khung (chùm sáng loe ra)
        self.lamp = 0.85                                   # cỡ đèn rọi

    def plaque_w(self, fw: float) -> float:
        """Biển đồng rộng vừa bằng chỗ treo của bức tranh: không làm hàng tranh giãn ra."""
        return fw + 2 * self.side - 4

    def slot_h(self) -> float:
        """Chiều cao chung của chỗ treo: mọi khung canh giữa cùng "tầm mắt", mọi đèn treo cùng một ray."""
        return self.spot + self.img_h + 2 * frame_inset(self.mould)


async def _open(app, holder: ft.Container, route: str) -> None:
    """Phóng nhẹ bức tranh rồi mở trang tác phẩm; ảnh bay từ đúng khung trong phòng (Hero "room")."""
    app.hero_src = "room"
    holder.scale = 1.03
    try:
        holder.update()
    except Exception:
        pass
    await asyncio.sleep(OPEN_MS / 1000 * 0.75)
    holder.scale = 1
    app.go(route)


def _hover(holder: ft.Container):
    def on_hover(e):
        holder.scale = 1.02 if e.data in (True, "true") else 1
        try:
            holder.update()
        except Exception:
            pass
    return on_hover


def exhibit(app, p: Painting, sz: Size, lamps: list[Lamp]) -> ft.Control:
    """Một bức treo trong phòng: đèn rọi trên ray, khung mạ vàng (tranh lấp kín lòng khung), biển đồng."""
    iw = min(sz.img_h * p.aspect, sz.img_w)
    ih = iw / p.aspect
    img = ft.Image(src=p.card or p.image, width=iw, height=ih, fit=ft.BoxFit.COVER,
                   filter_quality=ft.FilterQuality.MEDIUM)
    inset = 2 * frame_inset(sz.mould)
    fw, fh = iw + inset, ih + inset
    gap = (sz.img_h - ih) / 2            # tranh thấp: hạ khung xuống cho tâm khung ngang tầm mắt chung
    frame = ft.Hero(tag=hero_tag(p, "room"), content=gilded_frame(img, mould=sz.mould))
    hung = spotlight(frame, fw, fh, top=sz.spot + gap, side=sz.side, bottom=gap, strength=0.64,
                     lamp_scale=sz.lamp, lamps=lamps)
    holder = ft.Container(hung, scale=1, animate_scale=ft.Animation(OPEN_MS, ft.AnimationCurve.EASE_OUT))
    holder.on_hover = _hover(holder)
    holder.on_click = lambda e: app.page.run_task(_open, app, holder, f"/painting/{p.id}")
    brass = plaque(p.artist, p.name, width=sz.plaque_w(fw), size=11)
    brass.opacity, brass.animate_opacity = PLAQUE_DARK, REVEAL_ANIM
    lamps[-1].reveal.append((brass, 1.0))
    return ft.Column([holder, V(8), brass],
                     spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER)


def _empty_exhibit(sz: Size, lamps: list[Lamp]) -> ft.Control:
    """Phòng chưa có tranh: một khung trống chờ tranh về (đèn vẫn sáng), biển "Sắp mở"."""
    iw, ih = sz.img_h * 0.62, sz.img_h * 0.8
    blank = ft.Container(ft.Column([icon("sparkles", 16, "#8A7B66"), V(6),
                                    T("Đang tuyển chọn", 10, 600, "#6E6150", align=ft.TextAlign.CENTER)],
                                   spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                         width=iw, height=ih, alignment=ft.Alignment.CENTER, bgcolor="#E9E1D2")
    inset = 2 * frame_inset(sz.mould)
    gap = (sz.img_h - ih) / 2
    hung = spotlight(gilded_frame(blank, mould=sz.mould), iw + inset, ih + inset, top=sz.spot + gap,
                     side=sz.side, bottom=gap, strength=0.4, lamp_scale=sz.lamp, lamps=lamps)
    return ft.Column([ft.Container(hung, opacity=0.85), V(8),
                      plaque("Sắp mở", "Phòng đang chuẩn bị", width=sz.plaque_w(iw + inset), size=11)],
                     spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER)


def _room(app, i: int, per, items: list[Painting], sz: Size, lamps: list[Lamp]) -> ft.Control:
    """Một phòng trưng bày (một chặng): tên phòng gọn một dòng, ray đèn, các bức treo dọc tường (vuốt ngang,
    một màn thấy 2–3 bức, bức sau ló ra ở mép phải), sàn gỗ."""
    _, _, accent = wall_colors(i)
    count = f"{len(items)} tác phẩm" if items else "Sắp mở"
    head = ft.Container(ft.Column([
        ft.Row([T(f"PHÒNG {ROMAN[i] if i < len(ROMAN) else i + 1}  ·  {per.label}".upper(), 9, 600, accent,
                  ls=1.2, expand=True, max_lines=1),
                ft.Container(T(count, 9.5, 600, accent, lh=1.0), border=ft.Border.all(1, f"{accent},0.55"),
                             border_radius=10, padding=ft.Padding.symmetric(horizontal=8, vertical=4))],
               spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        V(4),
        ft.Row([T(per.title, 21, 400, "#FFFFFF", serif=True, max_lines=1), H(6),
                icon("arrow-up-right", 15, accent)], spacing=0, tight=True,
               vertical_alignment=ft.CrossAxisAlignment.CENTER),
    ], spacing=0, tight=True), padding=ft.Padding.only(left=22, right=22, top=16 + (TOP_H if i == 0 else 0),
                                                     bottom=12),
        on_click=lambda e, tid=per.id: app.go(f"/topic/{tid}"))
    shown = items[:ROOM_MAX]
    pieces: list[ft.Control] = []
    if shown:
        pieces = [exhibit(app, p, sz, lamps) for p in shown]
    else:
        pieces = [_empty_exhibit(sz, lamps)]
    if len(items) > len(shown):
        pieces.append(ft.Container(T(f"+{len(items) - len(shown)} bức nữa\ntrong Kho tranh", 11, 600, accent,
                                     align=ft.TextAlign.CENTER, lh=1.4),
                                   height=sz.slot_h(), alignment=ft.Alignment.CENTER,
                                   padding=ft.Padding.symmetric(horizontal=18),
                                   on_click=lambda e: app.go("/gallery")))
    lead = 8.0                                   # khung đầu thẳng lề với tên phòng (cộng tường hai bên khung)
    hall = ft.Row([H(lead), *pieces, H(lead)], spacing=0, scroll=ft.ScrollMode.HIDDEN,
                  vertical_alignment=ft.CrossAxisAlignment.START)
    return wall(ft.Column([head, track(), hall], spacing=0, tight=True,
                          horizontal_alignment=ft.CrossAxisAlignment.STRETCH), period=i, pad_bottom=20,
                floor_h=22)


def rooms(app, lamps: list[list[Lamp]] | None = None) -> list[ft.Control]:
    """Các phòng của bảo tàng, theo thứ tự chặng; tranh trong phòng xếp theo năm vẽ.
    lamps: danh sách nhận đèn của từng phòng (đèn bắt đầu tắt, bật bằng switch_on); None thì đèn sáng sẵn."""
    sz = Size(app)
    groups: dict[str, list[Painting]] = {t.id: [] for t in PERIODS if t.years}
    for p in CATALOG.list_paintings(None, "", 0, 10_000).items:
        t = period_of(p)
        if t is not None and t.id in groups:
            groups[t.id].append(p)
    out: list[ft.Control] = []
    for i, t in enumerate(x for x in PERIODS if x.years):
        items = sorted(groups[t.id], key=lambda p: first_year(p) or 0)
        room_lamps: list[Lamp] = []
        out += [ft.Container(height=10, bgcolor=DARK)] if out else []
        out.append(_room(app, i, t, items, sz, room_lamps))
        if lamps is None:
            lights_on_now([room_lamps])
        else:
            lamps.append(room_lamps)
    return out


def entry_card(app) -> ft.Control:
    """Thẻ mời "Dạo bảo tàng" ở trang Khám phá: một mảng tường nhỏ có đèn rọi, chạm để vào Bảo tàng."""
    top, bottom, accent = WALLS[1]
    lamps = ft.Row([ft.Container(icon("sparkles", 14, accent), padding=ft.Padding.only(right=6)),
                    T("BẢO TÀNG AURA", 9.5, 600, accent, ls=1.4)], spacing=0, tight=True)
    text = ft.Column([lamps, V(8), T("Dạo bảo tàng", 22, 400, "#FFFFFF", serif=True), V(4),
                      T("Đi qua từng phòng trưng bày, ngắm tranh dưới ánh đèn như ở bảo tàng thật.", 12, 400,
                        "#FFFFFF,0.78", lh=1.45),
                      V(12),
                      ft.Row([T("Vào bảo tàng", 12, 600, accent), H(6), icon("chevron-right", 14, accent)],
                             spacing=0, tight=True)], spacing=0, tight=True, expand=True)
    return ft.Container(ft.Row([text], spacing=0), padding=ft.Padding.only(left=20, right=20, top=18, bottom=18),
                        border_radius=16, ink=True, on_click=lambda e: app.go("/museum"),
                        gradient=ft.LinearGradient(begin=ft.Alignment.TOP_CENTER, end=ft.Alignment.BOTTOM_CENTER,
                                                   colors=[top, bottom]),
                        shadow=[ft.BoxShadow(blur_radius=18, spread_radius=-6, offset=ft.Offset(0, 8),
                                             color="#000000,0.3")])


def _back_button(app) -> ft.Control:
    """Nút quay lại tròn nổi ở góc trên, nằm trên tường phòng đầu (không có dải nền riêng)."""
    back = ft.Container(icon("arrow-left", 20, "#F3E6C8"), width=38, height=38, border_radius=19,
                        bgcolor="#000000,0.32", border=ft.Border.all(1, "#FFFFFF,0.16"),
                        alignment=ft.Alignment.CENTER, on_click=app.back_handler, ink=True,
                        tooltip="Quay lại")
    return ft.Container(back, left=14, top=8)


class _LightSwitch(ft.Container):
    """Bọc cả màn Bảo tàng: vừa lên màn hình thì bật đèn từng phòng (switch_on)."""

    def did_mount(self):
        super().did_mount()
        rooms_ = getattr(self, "_lamps", [])
        try:
            self.page.run_task(switch_on, self.page, rooms_)
        except Exception:
            lights_on_now(rooms_)


def build(app, q) -> ft.View:
    """Bảo tàng toàn màn hình: phòng đầu tiên bắt đầu ngay mép trên (không tiêu đề, không dải nền tối), không dùng
    nền kem và thanh điều hướng của app, chỉ có nút quay lại tròn nổi. Đèn bật lần lượt khi màn vừa hiện."""
    lamps: list[list[Lamp]] = []
    col = ft.Column(rooms(app, lamps), spacing=0, expand=True, scroll=ft.ScrollMode.HIDDEN,
                    horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    root = _LightSwitch(ft.Stack([col, _back_button(app)], expand=True), expand=True)
    root._lamps = lamps
    return ft.View(route="/museum", controls=[ft.SafeArea(root, expand=True)], padding=0, spacing=0,
                   bgcolor=WALLS[0][0])      # vùng tai thỏ / thanh trạng thái cùng màu tường phòng đầu
