"""Bấm ảnh trong màn chat -> chọn một vùng tranh để cắt ra -> hỏi AURA ngay về vùng đó.

Bảng trượt từ dưới lên, hai bước, đổi tại chỗ (không mở bảng mới):
  1. Chọn vùng: cả bức tranh (phóng to / kéo được như bảng xem tranh), số thứ tự của từng vùng gợi ý đặt ngay giữa
     vùng đó trên tranh, bên dưới là danh sách vùng (ảnh nhỏ đã cắt + tên + vị trí). Vùng gợi ý = các chi tiết đã
     biên soạn (Painting.details, 4-6 vùng) + các vùng hỏi thêm (Painting.regions: biểu tượng, đồ vật, nhân vật phụ,
     chữ viết... những chỗ người xem hay thắc mắc), tổng khoảng 10-16 vùng mỗi tranh.
  2. Hỏi: vùng đã cắt hiện lớn, vài câu hỏi nhanh bấm là gửi (vùng hỏi thêm có câu hỏi riêng), hoặc tự gõ.
Gửi thì đóng bảng và gọi on_ask(vùng, câu hỏi): màn chat gửi câu hỏi kèm ảnh vùng cắt (xem chat.send).
"""
from __future__ import annotations

import asyncio
from dataclasses import dataclass, field

import flet as ft

from ..data import Painting
from ..theme import (BG, BORDER, GLASS_EDGE, GLASS_STRONG, INK, MUTED, PRIMARY, SHADOW_INK, SURFACE, TINT,
                     WHITE, WINE_LIGHT)
from ..ui import (MARK_SHADOW, H, T, V, add_hover, cropped_image, enter_column, icon, number_mark, pop_layer,
                  pop_prepare, surface_field, zoom_hint)
from .viewer import framed

# Câu hỏi nhanh cho một vùng (đã có tên vùng đi kèm khi gửi, xem chat.region_question)
QUICK = ["Chi tiết này có gì đặc biệt?", "Họa sĩ vẽ chỗ này thế nào?", "Vì sao nó lại nằm ở đây?"]


@dataclass
class Spot:
    """Một vùng có thể hỏi: từ một chi tiết (Detail) hoặc một vùng hỏi thêm (Region)."""
    key: str
    title: str
    crop: tuple
    location: str = ""
    questions: list = field(default_factory=list)
    chat_crop: tuple | None = None         # khung hiện trong bong bóng chat (chi tiết có khung ngang riêng)


def spots(p: Painting) -> list[Spot]:
    out = [Spot(d.key, d.title, d.crop, d.location, list(QUICK), d.chat_crop) for d in p.details.values()]
    out += [Spot(r.key, r.title, r.crop, r.location, list(r.questions) or list(QUICK)) for r in p.regions]
    return out


def _region_aspect(p: Painting, crop) -> float:
    x0, y0, x1, y1 = crop
    return (x1 - x0) * p.aspect / max(1e-6, y1 - y0)


MARK_SIZE = 19                             # ô số trên tranh: nhỏ, sáng, viền mảnh, không che chi tiết


def _badge(n: int, size: float = MARK_SIZE) -> ft.Container:
    return number_mark(n, size)


def _left(row: ft.Row) -> ft.Row:
    row.alignment = ft.MainAxisAlignment.START
    return row


def _marks_toggle(on: bool, on_click) -> ft.Container:
    """Nút nổi góc trên tranh: bật / tắt các ô số gợi ý (tắt để ngắm tranh trọn vẹn)."""
    return ft.Container(
        ft.Row([icon("eye" if on else "eye-off", 14, PRIMARY), H(6),
                T("Ẩn gợi ý" if on else "Hiện gợi ý", 11, 600, PRIMARY, no_wrap=True)],
               spacing=0, tight=True, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        height=28, border_radius=14, bgcolor=GLASS_STRONG, border=ft.Border.all(1, GLASS_EDGE), ink=True,
        padding=ft.Padding.only(left=10, right=12), shadow=MARK_SHADOW, tooltip="Bật / tắt các vùng gợi ý",
        on_click=on_click)


def open_region_ask(app, p: Painting, on_ask, selected: str | None = None) -> None:
    """Mở bảng. selected = key một chi tiết để vào thẳng bước hỏi (vd bấm ảnh chi tiết AURA vừa đính kèm)."""
    details = spots(p)
    marks_on = {"v": getattr(app, "region_marks", True)}   # ô số gợi ý đang hiện trên tranh?
    by_key = {s.key: s for s in details}
    page_h = app.page.height or 874
    cw = app.content_width
    body = ft.Container(padding=ft.Padding.only(left=24, right=24, top=18, bottom=24))
    # cao tối đa ~94% màn hình: vẫn thấy một dải màn chat phía trên, biết đây là bảng trượt (chạm ra ngoài để đóng)
    cap = page_h * 0.94

    # Khung của bảng. Nội dung dài hơn bảng (danh sách 10-20 vùng) thì cuộn được: vuốt / lăn chuột lên xuống.
    # Cột cuộn của Flet luôn giãn kín chiều cao tối đa, nên nội dung ngắn (bước hỏi) tắt cuộn để bảng vừa khít nội
    # dung (xem select). Khung giữ nguyên suốt lúc bảng mở: Flet không vẽ lại nếu thay hẳn nội dung của BottomSheet.
    frame = ft.Column([body], tight=True, spacing=0, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    sheet = ft.BottomSheet(frame, bgcolor=BG, scrollable=True, draggable=False, show_drag_handle=False,
                           size_constraints=ft.BoxConstraints(max_height=cap))

    def close(e=None):
        app.page.pop_dialog()

    def refresh():
        try:
            sheet.update()
        except Exception:                  # bảng đã đóng
            pass

    def header(kicker: str, title: str, back=None) -> ft.Control:
        left = [ft.Container(icon("arrow-left", 20, INK), on_click=back, padding=ft.Padding.only(right=10, top=2))] \
            if back else []
        return ft.Row([*left, ft.Column([T(kicker, 9, 600, PRIMARY, ls=1.0), V(4),
                                         T(title, 21, 400, INK, serif=True, max_lines=2)],
                                        spacing=0, tight=True, expand=True),
                       ft.Container(icon("x", 22, INK), on_click=close, padding=4)],
                      spacing=0, vertical_alignment=ft.CrossAxisAlignment.START)

    # ---- bước 1: chọn vùng -------------------------------------------------------------------------------------
    def pick_view() -> tuple[ft.Control, float]:
        w = min(cw - 16, page_h * 0.5 * p.aspect)
        h = w / p.aspect
        marks: list[ft.Control] = []
        popped: list[ft.Control] = []       # các ô số "bật" ra lần lượt khi bảng vừa mở (chạy trên máy)
        size = MARK_SIZE + 3                # khoảng cách tối thiểu giữa hai ô số
        placed: list[tuple[float, float]] = []
        for n, d in enumerate(details, 1):
            x0, y0, x1, y1 = d.crop
            cx, cy = (x0 + x1) / 2 * w, (y0 + y1) / 2 * h
            # hai vùng có tâm quá gần nhau: đẩy số sau lệch xuống một chút cho khỏi đè lên nhau
            while any(abs(cx - a) < size and abs(cy - b) < size for a, b in placed):
                cy += size * 0.9
            cy = min(cy, h - size / 2)
            placed.append((cx, cy))
            # vùng bấm rộng hơn ô số một chút cho dễ chạm bằng ngón tay
            badge = pop_prepare(_badge(n), n - 1)
            popped.append(badge)
            marks.append(ft.Container(badge, width=size + 6, height=size + 6, alignment=ft.Alignment.CENTER,
                                      left=cx - (size + 6) / 2, top=cy - (size + 6) / 2,
                                      on_click=lambda e, k=d.key: select(k)))
        # số nằm TRONG vùng phóng to: phóng tranh lên thì số đi theo, vẫn bấm được.
        # Cả lớp số bật / tắt được bằng nút góc trên (nhớ lựa chọn cho lần mở sau).
        layer = pop_layer(marks, popped, width=w, height=h, visible=marks_on["v"],
                          animate_opacity=ft.Animation(220, ft.AnimationCurve.EASE_OUT))
        toggle_box = ft.Container(_marks_toggle(marks_on["v"], None))

        async def fade(show: bool):
            """Ẩn / hiện cả lớp số bằng hiệu ứng mờ dần (ẩn hẳn sau khi mờ xong để không bấm nhầm ô vô hình)."""
            try:
                if show:
                    layer.opacity, layer.visible = 0, True
                    layer.update()
                    await asyncio.sleep(0.03)
                    layer.opacity = 1
                    layer.update()
                else:
                    layer.opacity = 0
                    layer.update()
                    await asyncio.sleep(0.23)
                    if not marks_on["v"]:
                        layer.visible = False
                        layer.update()
            except Exception:
                pass

        def flip(e=None):
            marks_on["v"] = not marks_on["v"]
            app.region_marks = marks_on["v"]
            toggle_box.content = _marks_toggle(marks_on["v"], flip)
            add_hover(toggle_box)
            try:
                toggle_box.update()
            except Exception:
                pass
            app.page.run_task(fade, marks_on["v"])

        toggle_box.content.on_click = flip
        painting = ft.Container(ft.InteractiveViewer(
            ft.Stack([ft.Image(src=p.image, width=w, height=h, fit=ft.BoxFit.FILL,
                               filter_quality=ft.FilterQuality.HIGH), layer], width=w, height=h),
            min_scale=1, max_scale=6, boundary_margin=0),
            width=w, height=h, border_radius=4, clip_behavior=ft.ClipBehavior.HARD_EDGE)
        rows: list[ft.Control] = []
        for n, d in enumerate(details, 1):
            tw = 64.0
            th = min(48.0, tw / _region_aspect(p, d.crop))
            rows += [V(8) if rows else V(0), ft.Container(ft.Row([
                ft.Stack([cropped_image(p.image, p.aspect, tw, th, d.crop, radius=6, center_y=True),
                          ft.Container(_badge(n, 17), left=3, top=3)], width=tw, height=th),
                H(12),
                ft.Column([T(d.title, 13, 600, INK, max_lines=1), V(2),
                           T(d.location, 11, 400, MUTED, max_lines=2, lh=1.35)], spacing=0, tight=True, expand=True),
                H(8), icon("message-circle", 16, PRIMARY),
            ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                bgcolor="#FFFFFF,0.55", border=ft.Border.all(1, GLASS_EDGE), border_radius=12, ink=True,
                padding=ft.Padding.only(left=8, right=12, top=8, bottom=8),
                on_click=lambda e, k=d.key: select(k))]
        # đầu bảng + tranh + nút gợi ý + lời dẫn + mỗi hàng vùng ~74px + lề trên / dưới
        est = 42 + 64 + 14 + h + 16 + 10 + 30 + 16 + 56 + 10 + 74 * len(details)
        return ft.Column([
            header("HỎI VỀ MỘT VÙNG TRANH", p.name),
            V(14),
            ft.Row([framed(painting, mat=8)], alignment=ft.MainAxisAlignment.CENTER),
            V(10),
            # nút bật / tắt gợi ý nằm dưới tranh (đặt trên tranh thì che mất số ở góc)
            ft.Row([ft.Container(_left(zoom_hint("Chụm 2 ngón hoặc cuộn chuột để phóng to")), expand=True), H(8),
                    toggle_box], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
            V(16),
            T("Chạm một số trên tranh, hoặc chọn một vùng bên dưới, để cắt riêng vùng đó ra và hỏi AURA. "
              "Muốn ngắm trọn bức tranh thì bấm “Ẩn gợi ý”.",
              12, 400, MUTED, lh=1.4),
            V(10),
            # danh sách vùng hiện dần từng hàng khi bảng mở (chạy trên máy)
            enter_column(rows, spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
        ], spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.STRETCH), est

    # ---- bước 2: hỏi về vùng đã cắt ----------------------------------------------------------------------------
    def ask_view(d) -> tuple[ft.Control, float]:
        ra = _region_aspect(p, d.crop)
        w = cw - 16
        h = min(w / ra, page_h * 0.36)
        w = min(w, h * ra)
        field = ft.TextField(hint_text=f"Hỏi về {d.title[:1].lower() + d.title[1:]}…", expand=True,
                             text_style=ft.TextStyle(size=13, color=INK, font_family="Inter", letter_spacing=0),
                             hint_style=ft.TextStyle(size=13, color=MUTED, font_family="Inter", letter_spacing=0),
                             shift_enter=True, min_lines=1, max_lines=3, autofocus=False, **surface_field())

        def send(text: str):
            text = (text or "").strip()
            if not text:
                return
            close()
            on_ask(d, text)

        field.on_submit = lambda e: send(field.value)
        chips = [ft.Container(T(q, 12, 500, PRIMARY, lh=1.25), bgcolor=TINT, border_radius=16, ink=True,
                              padding=ft.Padding.symmetric(horizontal=12, vertical=8),
                              on_click=lambda e, q=q: send(q)) for q in d.questions]
        region = ft.Container(ft.InteractiveViewer(cropped_image(p.image, p.aspect, w, h, d.crop, radius=0),
                                                   min_scale=1, max_scale=3, boundary_margin=0),
                              width=w, height=h, border_radius=4, clip_behavior=ft.ClipBehavior.HARD_EDGE)
        # chữ 12.5px: ~50 chữ / dòng ở cột 354px; câu hỏi nhanh ~1 dòng mỗi câu (ước dư)
        est = (42 + 64 + 14 + h + 16 + 10 + 18 * (1 + len(d.location) // 50) + 16 + 20
               + 42 * len(d.questions) + 12 + 50)
        return ft.Column([
            header("VÙNG ĐÃ CẮT", d.title, back=(lambda e: select(None)) if len(details) > 1 else None),
            V(14),
            ft.Row([framed(region, mat=8)], alignment=ft.MainAxisAlignment.CENTER),
            V(10),
            T(d.location, 12, 400, MUTED, lh=1.4),
            V(16),
            T("HỎI NGAY", 9, 600, PRIMARY, ls=1.0),
            V(8),
            ft.Row(chips, spacing=6, run_spacing=6, wrap=True),
            V(12),
            ft.Container(ft.Row([
                field, H(8),
                ft.Container(icon("arrow-up", 16, WHITE), width=32, height=32, border_radius=16,
                             gradient=ft.LinearGradient(begin=ft.Alignment.TOP_LEFT, end=ft.Alignment.BOTTOM_RIGHT,
                                                        colors=[WINE_LIGHT, PRIMARY]),
                             alignment=ft.Alignment.CENTER, on_click=lambda e: send(field.value)),
            ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                border=ft.Border.all(1, BORDER), border_radius=24, bgcolor=WHITE,
                padding=ft.Padding.only(left=12, right=8, top=6, bottom=6)),
        ], spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.STRETCH), est

    def select(key: str | None, first: bool = False):
        d = by_key.get(key) if key else None
        body.content, est = ask_view(d) if d else pick_view()
        add_hover(body.content)            # chạy trên máy: ô số, hàng vùng, câu hỏi nhanh nhích nhẹ khi rê chuột
        # est: chiều cao ước tính (ước dư một chút cho chắc). Bước chọn vùng luôn mở từ đầu danh sách: bước hỏi tắt
        # cuộn, quay lại thì khung cuộn được dựng mới.
        frame.scroll = ft.ScrollMode.AUTO if est > cap - 24 else None
        if not first:
            refresh()

    if not details:                        # tranh chưa có vùng gợi ý nào: chỉ xem tranh như trước
        from .viewer import open_viewer
        open_viewer(app, p)
        return
    select(selected if selected in by_key else None, first=True)
    app.page.show_dialog(sheet)
