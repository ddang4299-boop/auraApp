"""Màn Tổng quan tranh: ảnh có điểm gợi ý, mô tả, ba gợi ý nhìn, câu chuyện."""
from __future__ import annotations

import asyncio

import flet as ft

from ..data import DEFAULT_ID, PAINTINGS
from ..museum import frame_inset, gilded_frame
from ..theme import GLASS_EDGE, GLASS_STRONG, INK, MUTED, PRIMARY, SHADOW_INK, TINT, WHITE
from ..ui import (H, title_lines, T, V, body, NAV_PAINTING, nav_bar, cropped_image, divider, glass, hero_tag, icon,
                  number_mark, primary_button, screen, source_line, top_bar)
from ..highlight import rich
from .viewer import open_viewer

MAT = 10          # viền giấy quanh tranh (bảng xem tranh)
MOULD = 12        # nẹp vàng của khung bảo tàng trên trang tranh
MAT_W = 0         # không có giấy bồi: tranh lấp kín lòng khung
SHARPEN_AFTER = 0.75   # giây: đổi ảnh thẻ sang ảnh nét sau khi chuyển màn (và ảnh bay) xong

HOTSPOT = 22      # ô số chi tiết trên tranh (kiểu chung ui.number_mark); vùng chạm rộng hơn ô một chút
HOT_TAP = 34
NUM_WORDS = {1: "Một", 2: "Hai", 3: "Ba", 4: "Bốn"}


def _hotspot(app, p, h, w, img_h) -> ft.Control:
    return ft.Container(
        number_mark(h.n, HOTSPOT), width=HOT_TAP, height=HOT_TAP, alignment=ft.Alignment.CENTER,
        left=h.x * w - HOT_TAP / 2, top=h.y * img_h - HOT_TAP / 2,
        on_click=lambda e: app.go(f"/detail/{p.id}/{h.detail}"),
    )


def _look_point(n: int, title: str, text: str) -> ft.Control:
    return ft.Row([
        ft.Column([V(1), ft.Container(T(str(n), 10, 500, PRIMARY, lh=1.0), width=23, height=23,
                                      border_radius=12, bgcolor=TINT,
                                      alignment=ft.Alignment.CENTER)], spacing=0, tight=True),
        H(12),
        ft.Column([T(title, 13, 600, INK), V(3), rich(text, 13, color=MUTED)],
                  spacing=0, tight=True, expand=True),
    ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.START)


def build(app, q, pid: str = DEFAULT_ID) -> ft.View:
    p = PAINTINGS.get(pid) or PAINTINGS[DEFAULT_ID]
    cw = app.content_width
    iw = cw - 2 * frame_inset(MOULD, MAT_W)
    img_h = iw / p.aspect
    # nút kính lúp có chữ ở góc phải trên (các số chi tiết nằm ở giữa và bên trái nên không bị che)
    zoom_btn = ft.Container(
        ft.Row([icon("zoom-in", 16, PRIMARY), T("Phóng to", 11, 600, PRIMARY, lh=1.0)],
               spacing=5, tight=True, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        height=32, border_radius=16, padding=ft.Padding.only(left=10, right=12),
        bgcolor=GLASS_STRONG, border=ft.Border.all(1, GLASS_EDGE), alignment=ft.Alignment.CENTER,
        shadow=[ft.BoxShadow(blur_radius=6, offset=ft.Offset(0, 1), color=f"{SHADOW_INK},0.16")],
        right=8, top=8, on_click=lambda e: open_viewer(app, p), tooltip="Phóng to")
    # Tranh treo giữa khung kính như trong phòng trưng bày; chạm tranh để phóng to / kéo xem kỹ,
    # chạm số để mở từng chi tiết.
    # Tranh treo trong khung mạ vàng trên mảng tường phòng trưng bày (màu theo chặng của tranh), có đèn rọi phía
    # trên, sàn gỗ và biển đồng bên dưới: tranh nổi bật hẳn khỏi trang. Hero: mở từ Kho tranh thì ảnh ở chỗ vừa bấm
    # "bay" tới đây thành tranh trong khung; ảnh thẻ (đã tải) hiện tạm trong lúc ảnh lớn đang tải.
    pic = cropped_image(p.image, p.aspect, iw, img_h, radius=0, placeholder=p.card or None,
                        overlays=[*(_hotspot(app, p, h, iw, img_h) for h in p.hotspots), zoom_btn],
                        on_click=lambda e: open_viewer(app, p))
    if p.card:
        # Ảnh nét (1-2 nghìn px) giải mã khá nặng: làm ngay lúc ảnh đang "bay" thì điện thoại yếu bị khựng. Hiện ảnh
        # thẻ (đã có sẵn từ Kho tranh) trước, chuyển màn xong mới đổi sang ảnh nét, mờ dần từ ảnh thẻ sang.
        img = pic.content.controls[0]
        img.src, img.placeholder_src = p.card, None

        async def sharpen():
            await asyncio.sleep(SHARPEN_AFTER)
            img.placeholder_src, img.src = p.card, p.image
            try:
                img.update()
            except Exception:              # màn đã đóng
                pass
        app.page.run_task(sharpen)
    # Chỉ có khung mạ vàng trên nền trang (không đèn, không tường màu): tranh lấp kín lòng khung
    image = ft.Container(ft.Hero(tag=hero_tag(p, getattr(app, "hero_src", "wall")),
                                 content=gilded_frame(pic, mould=MOULD, mat=MAT_W)))
    looks: list[ft.Control] = []
    for i, lp in enumerate(p.look_points):
        if i:
            looks.append(V(16))
        looks.append(_look_point(i + 1, lp.title, lp.text))

    saved = {"on": p.id in app.state.saved}

    def toggle_save(e):
        saved["on"] = app.toggle_saved(p.id)
        bar.content.controls[2] = ft.Container(
            icon("bookmark-filled" if saved["on"] else "bookmark", 24,
                 PRIMARY if saved["on"] else INK), on_click=toggle_save)
        bar.update()

    bar = top_bar("Tổng quan tranh", on_back=app.back_handler,
                  trailing="bookmark-filled" if saved["on"] else "bookmark",
                  trailing_color=PRIMARY if saved["on"] else INK, on_trailing=toggle_save,
                  offset_top=11)
    content = body([
        V(23.5),
        T(f"Nhìn chậm một chút · {p.read_time}".upper(), 10, 600, PRIMARY),
        V(5.5),
        *title_lines(p, 29, sub=15, gap=4),
        V(10),
        T(f"{p.artist} · {p.year}", 12, 400, MUTED),
        V(22),
        image,
        V(10),
        T(f"{NUM_WORDS.get(len(p.hotspots), len(p.hotspots))} điểm để bắt đầu nhìn · Chạm ảnh để phóng to ↗",
          10, 400, MUTED, align=ft.TextAlign.CENTER),
        V(19.5),
        T("Bạn đang thấy gì?", 23, serif=True),
        V(11.5),
        rich(p.seeing, 14),
        V(24),
        T("Thử nhìn theo ba gợi ý".upper(), 10, 600, PRIMARY),
        V(16),
        *looks,
        V(16),
        T("Đây là gợi ý cảm nhận, không phải đáp án duy nhất.", 10, 400, PRIMARY, italic=True),
        V(26),
        divider(),
        V(19.5),
        T("Một chút chuyện phía sau", 23, serif=True),
        V(11.5),
        rich(p.story, 14),
        V(25.5),
        glass(ft.Column([
            T(p.word[0], 12, 600, INK), V(5), rich(p.word[1], 12, color=MUTED),
        ], spacing=0, tight=True), radius=12,
            padding=ft.Padding.only(left=16, right=16, top=14, bottom=17)),
        V(24),
        ft.Container(ft.Column([T(p.footnote[0], 10, 400, MUTED, lh=1.6),
                                T(p.footnote[1], 10, 400, MUTED, lh=1.6)], spacing=0, tight=True),
                     on_click=lambda e: app.open_url(p.url)),
        V(15.5),
        source_line(f"Thông tin & ảnh: {p.museum} ↗", lambda e: app.open_url(p.url)),
        V(17.5),
        primary_button("Bạn tò mò điều gì? Trò chuyện với AURA", lambda e: app.go(f"/chat/{p.id}"),
                       leading="message-circle"),
        V(12),
        ft.Container(ft.Row([icon("library", 16, PRIMARY), H(8), T("Xem tư liệu AURA dựa vào", 13, 600, PRIMARY),
                             H(6), icon("arrow-up-right", 15, PRIMARY)], spacing=0, tight=True,
                            alignment=ft.MainAxisAlignment.CENTER),
                     height=40, alignment=ft.Alignment.CENTER, on_click=lambda e: app.go(f"/sources/{p.id}")),
    ], bottom=24.5)
    return screen(f"/painting/{p.id}", content, top=bar, nav=nav_bar(app, NAV_PAINTING))
