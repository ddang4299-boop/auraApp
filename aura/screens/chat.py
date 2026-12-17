"""Màn Trò chuyện về tranh — đối thoại Socrates quanh MỘT bức tranh (mở từ trang tranh).
Hỏi đáp mở về mọi thứ thuộc thời Phục Hưng nằm ở tab Hỏi Aura (screens/ask.py)."""
from __future__ import annotations

import asyncio
import math
import re
import time

import flet as ft

from ..data import DEFAULT_ID, PAINTINGS, Painting
from ..socratic import STAGES, AuraTurn, Choice, Info, Message
from ..theme import (BG, BORDER, GLASS, GLASS_EDGE, GLASS_LINE, INK, MUTED, PRIMARY, RICH_MOTION, SHADOW_INK,
                     SURFACE, TINT, WHITE, WIDE_W, WINE_LIGHT)
from ..highlight import plain, rich, set_rich
from ..ui import (H, NAV_PAINTING, T, V, add_hover, body, title_lines, bottom_sheet, compact, cropped_image, glass,
                  grow_bar, hide_nav_while_typing, icon, locator, logo, mark_ring, nav_bar, screen, source_line,
                  surface_field, top_bar, zoom_badge, LOCATOR_MAX_AREA)
from ..ui import push as ui_push
from .region_ask import open_region_ask
from .viewer import gallery_wall, open_zoom

INFO_BG = "#F3EADB,0.86"     # thẻ tư liệu: be ấm, hơi đậm hơn bong bóng AURA

ABOUT = ("AURA không đưa ra đáp án ngay. Theo phương pháp Socrates, AURA đặt câu hỏi để bạn tự "
         "quan sát, tách điều nhìn thấy khỏi điều suy đoán, rồi đối chiếu với nguồn của bảo tàng. "
         "Cuộc trò chuyện đi qua bốn chặng: Ấn tượng đầu → Tách chi tiết → Đối thoại → Mở rộng.")


def _painting_button(app, p: Painting, on_click) -> ft.Control:
    """Ảnh tranh nhỏ cạnh ô nhập: chạm để xem tranh (phóng to được) và chọn một vùng để hỏi, không phải cuộn lên."""
    thumb = ft.Container(
        ft.Image(src=p.image, width=28, height=36, fit=ft.BoxFit.COVER),
        width=28, height=36, border_radius=4, clip_behavior=ft.ClipBehavior.HARD_EDGE,
        border=ft.Border.all(1, BORDER), left=0, top=0)
    # kính lúp nhỏ ở góc: báo ảnh này mở ra phóng to được
    return ft.Container(ft.Stack([thumb, zoom_badge(17, right=0, bottom=0)], width=35, height=43),
                        width=35, height=43, tooltip="Xem tranh, chọn một vùng để hỏi", on_click=on_click)


def _context_card(app, p: Painting, on_click) -> ft.Control:
    """Thẻ kính "Đang cùng khám phá": ảnh tranh có khung + tên tranh (chữ có chân)."""
    return glass(ft.Row([
        ft.Container(ft.Image(src=p.image, width=40, height=54, fit=ft.BoxFit.COVER),
                     border=ft.Border.all(2, WHITE), border_radius=3,
                     clip_behavior=ft.ClipBehavior.HARD_EDGE,
                     shadow=[ft.BoxShadow(blur_radius=8, offset=ft.Offset(0, 2),
                                          color=f"{SHADOW_INK},0.18")]),
        H(16),
        ft.Column([
            T("ĐANG CÙNG KHÁM PHÁ", 9, 600, PRIMARY, ls=1.0),
            V(3),
            *title_lines(p, 18, sub=11, max_lines=1),
            V(2),
            T(f"{p.artist} · {p.year} · {p.museum}", 10, 400, MUTED, max_lines=1),
        ], spacing=0, tight=True, expand=True),
        H(8), zoom_badge(30),
    ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        radius=14, padding=ft.Padding.only(left=14, right=14, top=10, bottom=10), on_click=on_click)


def _stage_chips(stage: int) -> ft.Row:
    chips = []
    for i, name in enumerate(STAGES):
        on = i <= stage
        chips.append(ft.Container(
            T(name, 10, 600, WHITE if on else PRIMARY, no_wrap=True, lh=1.2),
            padding=ft.Padding.symmetric(horizontal=8, vertical=7.5), border_radius=14,
            bgcolor=PRIMARY if on else GLASS, border=None if on else ft.Border.all(1, GLASS_EDGE),
            animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT)))
    return ft.Row(chips, spacing=4, wrap=True, run_spacing=4)


def _prompt_chip(text: str, on_click) -> ft.Control:
    """Nút câu hỏi nhanh (giọng người xem hỏi AURA), nằm ngay trên ô nhập."""
    return ft.Container(T(text, 12, 500, PRIMARY, no_wrap=True, lh=1.2), height=32,
                        padding=ft.Padding.symmetric(horizontal=13), bgcolor=SURFACE,
                        border=ft.Border.all(1, BORDER), border_radius=16,
                        alignment=ft.Alignment.CENTER, on_click=on_click, ink=True)


def _aura_header() -> ft.Control:
    return ft.Row([logo(21), H(12),
                   ft.Container(T("Cùng bạn nhìn tranh", 10, 400, MUTED, lh=1.0),
                                padding=ft.Padding.only(top=4))],
                  spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER)


def _user_bubble(text: str, max_w: float, pic=None) -> ft.Control:
    """Bong bóng người dùng: nền đỏ rượu chuyển sắc, bên phải. Bề rộng ước theo độ dài chữ
    để câu ngắn ("Có") không bị kéo thành bong bóng to.
    pic(bề rộng ảnh) -> control: ảnh vùng tranh người xem cắt ra để hỏi, nằm trên câu hỏi."""
    longest = max((len(x) for x in text.splitlines()), default=0)
    w = max(64.0, min(max_w, 34 + longest * 7.4))
    if pic is not None:
        w = max(w, min(max_w, 230.0))
    content = T(text, 14, 400, WHITE) if pic is None else ft.Column(
        [pic(w - 28), V(8), T(text, 14, 400, WHITE)], spacing=0, tight=True)
    return ft.Row([
        ft.Container(
            content, width=w,
            gradient=ft.LinearGradient(begin=ft.Alignment.TOP_LEFT, end=ft.Alignment.BOTTOM_RIGHT,
                                       colors=[WINE_LIGHT, PRIMARY]),
            padding=ft.Padding.only(left=15, right=13, top=11, bottom=12),
            border_radius=ft.BorderRadius.only(top_left=18, top_right=18, bottom_left=18,
                                               bottom_right=4),
        )], alignment=ft.MainAxisAlignment.END)


def _choice(c: Choice, *, picked: bool, enabled: bool, on_click) -> ft.Control:
    return ft.Container(ft.Row([
        T(c.label, 12, 500, PRIMARY, expand=True, lh=1.3),
        H(12), icon("arrow-up-right", 16, PRIMARY),
    ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        bgcolor=TINT if picked else GLASS, border=ft.Border.all(1, GLASS_LINE if picked else GLASS_EDGE),
        border_radius=23, padding=ft.Padding.only(left=14, right=16, top=9, bottom=9),
        on_click=on_click if enabled else None, ink=enabled,      # gợn sóng khi chạm
        opacity=1.0 if (enabled or picked) else 0.5,
        animate_opacity=ft.Animation(220, ft.AnimationCurve.EASE_OUT))


def _info_card(info: Info) -> ft.Control:
    """Thẻ tư liệu AURA tra được trong kho tư liệu của tranh: nhãn, chủ đề (chữ có chân), nội dung."""
    # câu trả lời ngoài tư liệu: không gắn nhãn, tiêu đề "Ngoài tư liệu của bức tranh" đã nói rõ nguồn
    label = [] if info.general else [
        ft.Row([icon("book-open", 13, PRIMARY), H(6), T("TƯ LIỆU", 9, 600, PRIMARY, ls=1.1)],
               spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        V(6)]
    return ft.Container(ft.Column([
        *label,
        T(info.topic, 16, 400, INK, serif=True),
        V(5),
        rich(info.text, 13),
    ], spacing=0, tight=True), bgcolor=INFO_BG, border=ft.Border.all(1, GLASS_EDGE),
        border_radius=12, padding=ft.Padding.only(left=14, right=14, top=11, bottom=13))


def _where(p: Painting, crop, w: float, h: float, marks=(), center_y: bool = False) -> list[ft.Control]:
    """Phần "chỉ ra" đặt trên ảnh cắt: vòng khoanh vàng quanh từng vùng cần nhìn (marks) và, khi ảnh chỉ là một
    phần nhỏ của bức tranh, bản đồ nhỏ cả bức ở góc dưới trái có khung đánh dấu vùng đang xem."""
    out: list[ft.Control] = [mark_ring(p.aspect, w, h, crop, m, center_y) for m in marks or ()]
    x0, y0, x1, y1 = crop
    if (x1 - x0) * (y1 - y0) <= LOCATOR_MAX_AREA and w >= 150:
        out.append(locator(p.card or p.image, p.aspect, crop, size=62, left=8, bottom=8))
    return out


def _focus_card(app, p: Painting, att, w: float) -> ft.Control:
    """Thẻ ảnh chuyên biệt gắn theo câu hỏi (vd thí nghiệm che mắt): huy hiệu, riêng vùng ảnh cần nhìn,
    lời dẫn quan sát, nút phóng to ngay tại chỗ (zoom & pan trên máy người xem, không rời màn chat).
    Kèm phần "chỉ ra" (_where): khoanh vàng chi tiết cần nhìn, bản đồ nhỏ cho biết vùng này nằm đâu trong tranh."""
    x0, y0, x1, y1 = att.crop
    region_aspect = (x1 - x0) * p.aspect / (y1 - y0)
    # hiện TRỌN vùng ảnh: vùng dẹt thì phủ hết bề ngang; vùng đứng (cao hơn 200) thì thu hẹp bề ngang, đặt giữa
    img_w = min(w - 2, 200.0 * region_aspect)
    h = img_w / region_aspect

    def zoom(e=None):
        open_zoom(app, p, att.crop, att.label, att.badge or "")

    image = cropped_image(p.image, p.aspect, img_w, h, att.crop, radius=6,
                          overlays=[*_where(p, att.crop, img_w, h, getattr(att, "marks", ())),
                                    zoom_badge(28, right=8, top=8)], on_click=zoom)
    return glass(ft.Column([
        ft.Container(ft.Row([icon("focus", 14, PRIMARY), H(7),
                             T(att.badge.upper(), 9, 600, PRIMARY, ls=0.8, lh=1.3, expand=True)],
                            spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                     bgcolor=TINT, border_radius=10, padding=ft.Padding.only(left=10, right=10, top=6, bottom=6)),
        V(8),
        image if img_w >= w - 3 else ft.Row([image], spacing=0, alignment=ft.MainAxisAlignment.CENTER),
        V(9),
        T(att.caption or "", 12.5, 400, INK, lh=1.45),
        V(10),
        ft.Row([ft.Container(ft.Row([icon("zoom-in", 15, PRIMARY), H(8),
                                     T(att.zoom_label or "Phóng to chi tiết", 11, 600, PRIMARY)],
                                    spacing=0, tight=True, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                             bgcolor=TINT, height=32, border_radius=16, ink=True,
                             padding=ft.Padding.only(left=12, right=14), on_click=zoom)], spacing=0),
    ], spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
        radius=14, padding=ft.Padding.only(left=8, right=8, top=8, bottom=10))


LEVEL_STEPS = ["Khởi đầu ấn tượng", "Đang cảm thụ sâu dần", "Khám phá sắc sảo", "Thấu cảm trọn vẹn"]
LEVEL_FLOORS = [0, 25, 50, 75]           # % tổng để đạt từng nấc (Chatbot/journey.py LEVELS)
HERO_GOLD = "#F3CF86"                    # vàng ấm trên nền đỏ rượu: vòng %, các nấc đã đạt
BEST_BG, BEST_INK = "#F6E7C8", "#8A5A14"  # nhãn "Nổi bật" của tiêu chí mạnh nhất
RING = 84                                # đường kính vòng % tổng


class _CountUp(ft.Stack):
    """Vòng % tổng: vừa lên màn hình thì vòng chạy từ 0 tới đích, con số đếm lên cùng lúc, rồi các nấc cấp độ đã đạt
    sáng lần lượt. data = (đích %, vòng, số, các nấc, số nấc đã đạt). Bản nhẹ (máy chủ): hiện đúng kết quả ngay."""

    def did_mount(self):
        super().did_mount()
        if not RICH_MOTION:
            return
        overall, ring, num, segs, k = self.data

        async def run():
            await asyncio.sleep(0.65)      # chờ thẻ hiện rõ (thẻ trong chat mờ -> rõ sau lời đáp)
            n = 28
            for i in range(1, n + 1):
                e = 1 - (1 - i / n) ** 3          # chậm dần về cuối
                ring.value = overall * e / 100
                num.value = f"{round(overall * e)}%"
                try:
                    ring.update()
                    num.update()
                except Exception:
                    return
                await asyncio.sleep(0.028)
            for j in range(k + 1):
                segs[j].bgcolor = HERO_GOLD
                try:
                    segs[j].update()
                except Exception:
                    return
                await asyncio.sleep(0.11)
        try:
            self.page.run_task(run)
        except Exception:
            pass


def _hero(data: dict, kicker: str) -> ft.Control:
    """Phần đầu thẻ tổng kết: nền đỏ rượu chuyển sắc, vòng % tổng, mức độ tiếp cận, bốn nấc cấp độ và còn bao
    nhiêu % nữa để lên nấc kế."""
    overall = max(0, min(100, int(data.get("overall") or 0)))
    level = data.get("level") or LEVEL_STEPS[0]
    k = LEVEL_STEPS.index(level) if level in LEVEL_STEPS else 0
    start = 0 if RICH_MOTION else overall
    ring = ft.ProgressRing(value=start / 100, width=RING, height=RING, stroke_width=7, color=HERO_GOLD,
                           bgcolor="#FFFFFF,0.16", stroke_cap=ft.StrokeCap.ROUND)
    num = T(f"{start}%", 23, 400, WHITE, serif=True, lh=1.0)
    centre = ft.Container(ft.Column([num, V(3), T("tiếp cận", 8.5, 500, "#FFFFFF,0.75", lh=1.0)], spacing=0,
                                    tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                          width=RING, height=RING, alignment=ft.Alignment.CENTER)
    segs = [ft.Container(height=5, border_radius=3, expand=True,
                         bgcolor=HERO_GOLD if (i <= k and not RICH_MOTION) else "#FFFFFF,0.2",
                         animate=ft.Animation(320, ft.AnimationCurve.EASE_OUT)) for i in range(len(LEVEL_STEPS))]
    gauge = _CountUp([ring, centre], width=RING, height=RING, data=(overall, ring, num, segs, k))
    if k + 1 < len(LEVEL_STEPS):
        nxt = f"Còn {max(1, LEVEL_FLOORS[k + 1] - overall)}% nữa để tới “{LEVEL_STEPS[k + 1]}”"
    else:
        nxt = "Bạn đã chạm nấc cao nhất của hành trình"
    content = ft.Column([
        ft.Row([icon("sparkles", 13, HERO_GOLD), H(6), T(kicker.upper(), 9, 600, "#FFFFFF,0.85", ls=1.0)],
               spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        V(14),
        ft.Row([
            gauge, H(16),
            ft.Column([
                T("MỨC ĐỘ TIẾP CẬN", 9, 600, "#FFFFFF,0.7", ls=0.9), V(4),
                T(level, 19, 400, WHITE, serif=True, max_lines=2), V(10),
                ft.Row(segs, spacing=4), V(7),
                T(nxt, 10.5, 400, "#FFFFFF,0.82", lh=1.35),
            ], spacing=0, tight=True, expand=True),
        ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
    ], spacing=0, tight=True)
    # hai vầng sáng mờ ở góc cho nền đỡ phẳng
    return ft.Container(ft.Stack([
        ft.Container(width=150, height=150, border_radius=75, bgcolor="#FFFFFF,0.06", right=-46, top=-62),
        ft.Container(width=96, height=96, border_radius=48, bgcolor="#FFFFFF,0.05", left=-34, bottom=-44),
        ft.Container(content, padding=ft.Padding.only(left=16, right=16, top=15, bottom=16)),
    ]), gradient=ft.LinearGradient(begin=ft.Alignment.TOP_LEFT, end=ft.Alignment.BOTTOM_RIGHT,
                                   colors=[WINE_LIGHT, PRIMARY, "#5C2230"]),
        clip_behavior=ft.ClipBehavior.HARD_EDGE)


def _criterion(c: dict, i: int, bar_w: float, best: bool) -> tuple[ft.Control, ft.Control]:
    """Một tiêu chí: icon trong vòng hồng, tên, % (tiêu chí mạnh nhất có nhãn "Nổi bật"), thanh % mọc dần.
    Trả về (khối, dòng nhận xét đang ẩn) để nút "Xem nhận xét" bật / tắt nhận xét."""
    pct = max(0, min(100, int(c.get("pct") or 0)))
    tag = [ft.Container(ft.Row([icon("award", 11, BEST_INK), H(3), T("Nổi bật", 9, 600, BEST_INK, lh=1.0)],
                               spacing=0, tight=True, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                        bgcolor=BEST_BG, border_radius=8, padding=ft.Padding.symmetric(horizontal=6, vertical=3)),
           H(8)] if best else []
    note = ft.Container(T(c.get("note") or "", 11, 400, MUTED, lh=1.4), visible=False,
                        padding=ft.Padding.only(left=40, top=7))
    return ft.Column([
        ft.Row([
            ft.Container(icon(c.get("icon") or "sparkles", 15, PRIMARY), width=30, height=30, border_radius=15,
                         bgcolor=TINT, alignment=ft.Alignment.CENTER),
            H(10),
            T(c.get("label") or "", 12.5, 600, INK, expand=True, max_lines=1),
            *tag,
            T(f"{pct}%", 12.5, 700, PRIMARY),
        ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        ft.Container(grow_bar(bar_w, pct / 100, height=7, delay=0.75 + 0.12 * i), padding=ft.Padding.only(left=40)),
        note,
    ], spacing=0, tight=True), note


def _progress_card(data: dict, kicker: str, *, width: float, ask: bool, on_continue=None,
                   on_rest=None) -> ft.Control:
    """Thẻ tổng kết hành trình (trong chat và trong bảng trượt khi tạm dừng): phần đầu đỏ rượu có vòng % tổng,
    bên dưới là 5 tiêu chí với thanh % mọc dần; nhận xét từng tiêu chí ẩn sau nút "Xem nhận xét" cho đỡ rối.
    width: bề rộng thẻ (để tính bề rộng thanh %)."""
    crit = data.get("criteria") or []
    pcts = [int(c.get("pct") or 0) for c in crit]
    best = pcts.index(max(pcts)) if pcts and max(pcts) > 0 else -1
    bar_w = max(60.0, width - 2 - 28 - 40)          # viền thẻ, lề thẻ, icon + khe
    rows, notes = [], []
    for i, c in enumerate(crit):
        row, note = _criterion(c, i, bar_w, i == best)
        rows += [V(14) if i else V(0), row]
        notes.append(note)
    label = T("Xem nhận xét từng tiêu chí", 12, 600, PRIMARY)
    chev = ft.Container(icon("chevron-right", 14, PRIMARY), rotate=ft.Rotate(1.5708),
                        animate_rotation=ft.Animation(240, ft.AnimationCurve.EASE_OUT))
    # nhận xét mở / đóng: khung tự co giãn mượt (animate_size) thay vì nhảy cao thấp tức thì
    crit_box = ft.Container(ft.Column(rows, spacing=0, tight=True,
                                      horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
                            animate_size=ft.Animation(300, ft.AnimationCurve.EASE_OUT_CUBIC))

    def flip(e=None):
        show = not notes[0].visible if notes else False
        for n in notes:
            n.visible = show
        label.value = "Thu gọn nhận xét" if show else "Xem nhận xét từng tiêu chí"
        chev.rotate = ft.Rotate(-1.5708 if show else 1.5708)
        try:
            crit_box.update()
            toggle.update()
        except Exception:
            pass

    toggle = ft.Container(ft.Row([label, H(4), chev], spacing=0, tight=True,
                                 vertical_alignment=ft.CrossAxisAlignment.CENTER),
                          padding=ft.Padding.symmetric(horizontal=12, vertical=7), border_radius=16,
                          bgcolor=TINT, on_click=flip)
    body_items: list[ft.Control] = [crit_box]
    if notes:
        body_items += [V(12), ft.Row([toggle], alignment=ft.MainAxisAlignment.CENTER)]
    if ask:
        cont, rest = (data.get("actions") or ["Tiếp tục hoàn thành", "Tạm nghỉ & Lưu lại"])[:2]
        body_items += [
            V(16), ft.Container(height=1, bgcolor=GLASS_LINE), V(14),
            T(data.get("question") or "", 14, 500, PRIMARY, lh=1.4), V(12),
            ft.Container(ft.Row([T(cont, 13, 600, WHITE), H(8), icon("arrow-up-right", 16, WHITE)], spacing=0,
                                tight=True, alignment=ft.MainAxisAlignment.CENTER,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER),
                         height=44, border_radius=22, alignment=ft.Alignment.CENTER, ink=True, on_click=on_continue,
                         gradient=ft.LinearGradient(begin=ft.Alignment.TOP_LEFT, end=ft.Alignment.BOTTOM_RIGHT,
                                                    colors=[WINE_LIGHT, PRIMARY]),
                         shadow=[ft.BoxShadow(blur_radius=12, spread_radius=-4, offset=ft.Offset(0, 5),
                                              color=f"{PRIMARY},0.35")]),
            V(8),
            ft.Container(ft.Row([icon("bookmark", 15, PRIMARY), H(8), T(rest, 13, 600, PRIMARY)], spacing=0,
                                tight=True, alignment=ft.MainAxisAlignment.CENTER,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER),
                         height=44, border_radius=22, bgcolor=SURFACE, border=ft.Border.all(1, BORDER),
                         alignment=ft.Alignment.CENTER, ink=True, on_click=on_rest),
        ]
    return ft.Container(ft.Column([
        _hero(data, kicker),
        ft.Container(ft.Column(body_items, spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
                     padding=ft.Padding.only(left=14, right=14, top=16, bottom=16)),
    ], spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
        width=width, bgcolor=SURFACE, border=ft.Border.all(1, GLASS_LINE), border_radius=18,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        shadow=[ft.BoxShadow(blur_radius=22, spread_radius=-8, offset=ft.Offset(0, 10), color=f"{SHADOW_INK},0.22")])


def _detail_card(app, p: Painting, att, on_ask=None) -> ft.Control:
    """Ảnh chi tiết AURA đính kèm. Bấm ảnh: cắt riêng vùng này ra để hỏi ngay (on_ask(key)); nút dưới ảnh mở màn
    chi tiết đầy đủ như trước."""
    w = app.content_width - 18
    if att.badge:                            # ảnh chuyên biệt của câu hỏi (thí nghiệm thị giác...)
        return _focus_card(app, p, att, w)
    ask = on_ask is not None and att.detail_key in p.details
    return glass(ft.Column([
        T(att.label.upper(), 9, 600, PRIMARY, ls=0.9),
        V(7),
        cropped_image(p.image, p.aspect, w - 2, 180, att.crop, radius=6, center_y=True,
                      overlays=[*_where(p, att.crop, w - 2, 180, center_y=True), zoom_badge(28, right=8, top=8)],
                      on_click=(lambda e: on_ask(att.detail_key)) if ask
                      else (lambda e: app.go(f"/detail/{p.id}/{att.detail_key}"))),
        V(8),
        ft.Container(ft.Row([T("Xem toàn bộ chi tiết", 11, 600, PRIMARY), H(12),
                             icon("arrow-up-right", 16, PRIMARY)], spacing=0, tight=True),
                     bgcolor=TINT, height=30, border_radius=15,
                     padding=ft.Padding.only(left=12, right=12), alignment=ft.Alignment.CENTER_LEFT,
                     on_click=lambda e: app.go(f"/detail/{p.id}/{att.detail_key}")),
    ], spacing=0, tight=True), radius=14, padding=ft.Padding.only(left=8, right=8, top=10, bottom=10))


def _summary_card(app, p: Painting, s) -> ft.Control:
    return glass(ft.Column([
        T(s.title, 18, 400, INK, serif=True),
        V(7.5),
        T(s.text, 13, 400, INK),
        V(12),
        ft.Container(ft.Row([T(s.action, 13, 600, WHITE), ft.Container(expand=True),
                             icon("arrow-up-right", 18, WHITE)], spacing=0),
                     height=40, bgcolor=PRIMARY, border_radius=20,
                     padding=ft.Padding.only(left=16, right=19), alignment=ft.Alignment.CENTER_LEFT,
                     on_click=lambda e: app.go(f"/quiz/{p.id}")),
    ], spacing=0, tight=True), radius=14, padding=ft.Padding.only(left=14, right=14, top=12, bottom=14),
        shadow=True)


MIN_THINK = 0.6          # giây: "đang suy nghĩ" hiện đủ lâu để không chớp tắt
DOT = 6
# Hiệu ứng "đang gõ": mỗi lần hiện thêm chữ là một lần gửi cập nhật từ Python sang màn hình.
# Khi app chạy trên máy chủ (Render), gửi quá dày sẽ nghẽn mạng/CPU -> giới hạn ~14 lần mỗi đoạn.
# Máy chủ miễn phí chỉ có 0,1 CPU nên giữ khoảng 6 lần gửi mỗi đoạn (trước đây ~10).
# Hiện chữ của AURA: mặc định từng đoạn mờ -> rõ (mượt cả khi mạng chậm, ít lượt gửi);
# TYPEWRITER = True để quay lại kiểu gõ từng cụm từ.
TYPEWRITER = False
PARA_FADE_MS = 260       # thời gian một đoạn hiện ra
PARA_GAP = 0.2           # nghỉ giữa hai đoạn (giây)
LAYOUT_WAIT = 0.03 if RICH_MOTION else 0.06   # giây chờ màn hình dựng xong khối vừa đổi trước khi cuộn theo
FOLLOW_EVERY = 0.15 if RICH_MOTION else 0.3    # lúc chữ đang hiện dần: khoảng cách tối thiểu giữa hai lần cuộn theo
TYPE_TICK = 0.12         # giây giữa hai lần hiện thêm chữ (mỗi lần là một lượt gửi xuống trình duyệt)
TYPE_PARA_MAX = 0.72     # một đoạn dài cỡ nào cũng gõ xong trong khoảng chừng này giây
WORD_RE = re.compile(r"\S+\s*")


# Trạng thái đang xử lý. Thanh chạy là hiệu ứng của Flutter (chạy trên máy người xem, không tốn
# máy chủ); dòng chữ chỉ đổi vài lần theo đúng các bước AURA đang làm.
THINK_LABELS = [(0, "ĐANG PHÂN TÍCH CÂU TRẢ LỜI CỦA BẠN"),
                (1.2, "ĐANG TRUY XUẤT TƯ LIỆU VỀ TÁC PHẨM"),
                (3.5, "ĐANG SOẠN CÂU HỎI TIẾP THEO"),
                (8, "SẮP XONG RỒI")]


def _thinking() -> tuple[ft.Control, ft.Text]:
    """Khung kính nhỏ: nhãn trạng thái + thanh tiến trình mảnh màu đỏ rượu."""
    label = T(THINK_LABELS[0][1], 9.5, 600, PRIMARY, ls=1.0, lh=1.2)
    bar = ft.Container(ft.ProgressBar(bar_height=2.5, color=PRIMARY, bgcolor=TINT, border_radius=2),
                       width=210)
    box = glass(ft.Column([ft.Row([logo(12), H(10), label], spacing=0,
                                  vertical_alignment=ft.CrossAxisAlignment.CENTER),
                           V(9), bar], spacing=0, tight=True),
                radius=14, padding=ft.Padding.only(left=14, right=16, top=11, bottom=12))
    return ft.Row([box], spacing=0), label


# Giây giữa hai lần vẽ thêm chữ AI đang viết (mỗi lần là một lượt gửi xuống màn hình). Chạy trên máy: vẽ dày gấp
# ~2,5 lần, chữ mọc đều như đang gõ thay vì nhảy từng cụm.
STREAM_TICK = 0.06 if RICH_MOTION else 0.15
STREAM_TICK_MS = 110 if RICH_MOTION else 140   # cuộn theo chữ mới trong chừng ấy mili giây (vừa kịp trước lần vẽ kế)


def _draft(gap: float = 14, pad_top: float = 13, head: ft.Control | None = None) -> tuple[ft.Container, object]:
    """Bong bóng nháp của AURA: lời đáp AI đang viết dở, hiện tới đâu ra tới đó (Chatbot/stream.py).
    gap, pad_top, head: khoảng cách và phần đầu y như khối tin AURA chính thức của màn đó, để lúc thay bản nháp
    bằng tin chính thức chữ không bị xô lệch. Trả về (khối, show): show({"lead": lời đáp}) đổi chữ (chưa gửi)."""
    lead = rich("", 14)
    bubble = glass(ft.Column([lead], spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
                   radius=18, padding=ft.Padding.only(left=15, right=15, top=pad_top, bottom=14),
                   margin=ft.Margin.only(right=18))
    bubble.border_radius = ft.BorderRadius.only(top_left=4, top_right=18, bottom_left=18, bottom_right=18)
    box = ft.Container(ft.Column([V(gap), *([head] if head is not None else []), bubble], spacing=0, tight=True,
                                 horizontal_alignment=ft.CrossAxisAlignment.STRETCH), visible=False)

    def show(d: dict) -> None:
        text = (d.get("lead") or "").strip()
        set_rich(lead, text, 14)
        box.visible = bool(text)

    return box, show


async def follow_draft(live: dict, show, box: ft.Container, on_open, scroll_end) -> None:
    """Chạy song song lúc chờ AI: mỗi STREAM_TICK giây, AI viết thêm thì vẽ lại bản nháp và cuộn theo cuối bản nháp
    (lời đáp dài thì chữ mới không nằm khuất dưới ô nhập). Lần đầu có chữ thì on_open() (ẩn "đang suy nghĩ"), sau
    đó mỗi lần chỉ gửi riêng khối nháp. Dừng khi live["done"]. live["v"] do luồng chạy engine ghi vào (xem
    Chatbot/stream.py), ở đây chỉ đọc."""
    shown, opened = None, False
    while not live.get("done"):
        cur = live.get("v")
        if cur and cur != shown:
            shown = cur
            show(cur)
            try:
                if box.visible and not opened:
                    opened = True
                    await on_open()
                elif opened:
                    box.update()
                if opened:
                    # chờ trình duyệt dựng xong chữ mới rồi mới cuộn: cuộn ngay thì đích cuộn vẫn là cuối khung CŨ
                    # (chiều cao chưa kịp tăng) nên chữ mới cứ trôi dần xuống dưới ô nhập
                    await asyncio.sleep(LAYOUT_WAIT)
                    await scroll_end()
            except Exception:              # màn đã đóng
                return
        await asyncio.sleep(STREAM_TICK)


def _appear(c: ft.Container) -> ft.Container:
    """Đặt trạng thái ban đầu (mờ, lệch xuống) để khi hiện ra có hiệu ứng trượt nhẹ lên."""
    c.opacity = 0
    c.offset = ft.Offset(0, 0.03)
    c.animate_opacity = ft.Animation(280, ft.AnimationCurve.EASE_OUT)
    c.animate_offset = ft.Animation(340, ft.AnimationCurve.EASE_OUT_CUBIC)
    return c


def build(app, q, pid: str = DEFAULT_ID) -> ft.View:
    p = PAINTINGS.get(pid) or PAINTINGS[DEFAULT_ID]
    st = app.state.chat(p.id)
    engine = app.engine

    stage_holder = ft.Container(_stage_chips(st.stage))
    # Câu hỏi nhanh: một hàng nút trượt ngang ngay trên ô nhập; câu đã hỏi thì ẩn đi.
    prompts_row = ft.Row([], spacing=8, scroll=ft.ScrollMode.AUTO)
    prompts_box = ft.Container(ft.Column([prompts_row, V(8)], spacing=0, tight=True), visible=False)
    scroller = ft.Ref[ft.Column]()
    think_row, think_label = _thinking()
    cw = app.content_width
    think_box = ft.Container(ft.Column([V(16), think_row], spacing=0, tight=True),
                             visible=st.thinking)
    draft_box, show_draft = _draft()       # câu trả lời AI đang viết dở
    # Mỗi tin nhắn là một khối riêng: tin mới chỉ THÊM khối mới, không vẽ lại cả cuộc trò chuyện.
    thread = ft.Column([draft_box, think_box], spacing=0, tight=True,
                       horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    blocks: dict[int, ft.Container] = {}
    # Hiệu ứng gõ chữ: tin AURA mới hiện từng cụm từ; thẻ tư liệu hiện khi gõ tới chỗ của nó;
    # nút gợi ý/ảnh chi tiết hiện sau khi gõ xong.
    # i -> (các đoạn chữ, khối phần phụ, khối thẻ tư liệu)
    typing: dict[int, tuple[list[ft.Text], ft.Container, ft.Container | None]] = {}
    fade_in: set[int] = set()

    def last_aura() -> int:
        return max((i for i, m in enumerate(st.messages) if m.role == "aura"), default=-1)

    def block_controls(i: int) -> ft.Column:
        m = st.messages[i]
        prev = st.messages[i - 1].role if i else None
        if m.role == "user":
            pic = None
            if m.crop:                     # câu hỏi về một vùng tranh: ảnh vùng đã cắt nằm trong bong bóng
                ra = (m.crop[2] - m.crop[0]) * p.aspect / max(1e-6, m.crop[3] - m.crop[1])
                pic = lambda iw, c=m.crop, ra=ra, lab=m.crop_label: ft.Column([   # noqa: E731
                    cropped_image(p.image, p.aspect, iw, min(150.0, iw / ra), c, radius=10, center_y=True,
                                  on_click=lambda e: open_zoom(app, p, c, lab or p.title, "Vùng bạn hỏi")),
                    *([V(6), T(lab.upper(), 9, 600, "#FFFFFF,0.78", ls=0.8)] if lab else [])],
                    spacing=0, tight=True)
            items = [V(14 if prev == "aura" else 9), _user_bubble(m.text, cw * 0.82, pic)]
        else:
            first = next(j for j, x in enumerate(st.messages) if x.role == "aura")
            items = [V(17.8 if prev is None else 14),
                     *_aura_block(i, m, interactive=(i == last_aura()) and not st.thinking,
                                  header=(i == first))]
        col = ft.Column(items, spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
        compact(col)                       # khối tin nhắn thêm sau khi dựng màn: cũng bỏ control khoảng trống
        return col

    def sync(animate: bool) -> list[ft.Container]:
        """Thêm khối cho các tin nhắn chưa có trên màn hình; trả về các khối mới."""
        new = []
        for i in range(len(st.messages)):
            if i in blocks:
                continue
            c = ft.Container(block_controls(i), key=ft.ScrollKey(f"m{i}"))
            add_hover(c)                   # chạy trên máy: nút gợi ý, ảnh chi tiết nhích nhẹ khi rê chuột
            blocks[i] = _appear(c) if animate else c
            thread.controls.insert(len(thread.controls) - 2, c)   # luôn đứng trước bản nháp và think_box
            new.append(c)
        stage_holder.content = _stage_chips(st.stage)
        restart.visible = len(st.messages) > 1
        pause_link.visible = in_progress(ignore_paused=True)
        fit_title()
        return new

    def open_prompts() -> list[str]:
        """Câu hỏi nhanh đang mời được: chưa hỏi, không trùng nút gợi ý của lượt này, AURA đang rảnh."""
        last = st.messages[-1].turn if st.messages and st.messages[-1].role == "aura" else None
        if not st.messages or st.thinking or (last is not None and (last.done or last.paused)):
            return []
        shown = {c.text.strip() for c in (last.choices if last else [])}
        return [x for x in p.quick_prompts if x not in st.asked and x not in shown]

    def refresh_prompts() -> None:
        items = open_prompts()
        prompts_row.controls = [_prompt_chip(x, lambda e, x=x: app.page.run_task(ask_prompt, x))
                                for x in items]
        prompts_box.visible = bool(items)

    async def ask_prompt(text: str) -> None:
        if st.thinking:
            return
        st.asked.append(text)
        await send(text)

    def refresh(i: int) -> None:
        """Vẽ lại riêng một khối (vd khoá các nút gợi ý của lượt vừa trả lời)."""
        if i in blocks:
            blocks[i].content = block_controls(i)
            add_hover(blocks[i].content)

    def push(*controls: ft.Control) -> None:
        ui_push(app, *controls)            # chỉ gửi phần vừa đổi (xem ui.push)

    async def reveal(new: list[ft.Container]) -> None:
        if not new:
            return
        await asyncio.sleep(0.03)          # để khung hình "mờ" kịp vẽ trước khi chạy hiệu ứng
        for c in new:
            c.opacity = 1
            c.offset = ft.Offset(0, 0)
        push(*new)

    async def scroll(key: str | None = None, duration: int = 380) -> None:
        try:
            if key:
                await scroller.current.scroll_to(scroll_key=key, duration=duration,
                                                 curve=ft.AnimationCurve.EASE_OUT_CUBIC)
            else:
                await scroller.current.scroll_to(offset=-1, duration=duration,
                                                 curve=ft.AnimationCurve.EASE_OUT_CUBIC)
        except Exception:                  # màn chat đã bị đóng
            pass

    async def follow_end() -> None:
        """Cuộn theo cuối cuộc trò chuyện khi chữ đang hiện dần (chờ trình duyệt dựng xong phần mới trước)."""
        await asyncio.sleep(LAYOUT_WAIT)
        await scroll(duration=220)

    async def pulse() -> None:
        """Đổi dòng trạng thái theo thời gian chờ. Chỉ gửi cập nhật khi chữ đổi (vài lần mỗi lượt),
        thanh chạy thì Flutter tự vẽ."""
        t0, shown = time.monotonic(), THINK_LABELS[0][1]
        think_label.value = shown
        while st.thinking and think_box.visible:
            waited = time.monotonic() - t0
            label = [s for after, s in THINK_LABELS if waited >= after][-1]
            if label != shown:
                shown = think_label.value = label
                try:
                    think_label.update()
                except Exception:
                    return
            await asyncio.sleep(0.25)

    def set_thinking(on: bool) -> None:
        st.thinking = on
        think_box.visible = on

    def _aura_block(i: int, m: Message, interactive: bool, header: bool) -> list[ft.Control]:
        t: AuraTurn = m.turn
        typed = i in typing
        # Tên "AURA" chỉ giới thiệu một lần ở tin nhắn đầu, các lượt sau không lặp lại.
        out: list[ft.Control] = [_aura_header(), V(10.3)] if header else []
        inner: list[ft.Control] = []
        texts: list[ft.Text] = []
        info_box = None
        if t.infos:
            cards: list[ft.Control] = []
            for k, info in enumerate(t.infos):
                cards += [V(8) if k else V(0), _info_card(info)]
            info_box = ft.Container(ft.Column(cards, spacing=0, tight=True,
                                              horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
                                    visible=not typed, opacity=0 if typed else 1,
                                    animate_opacity=ft.Animation(360, ft.AnimationCurve.EASE_OUT))
        last = len(t.paragraphs) - 1
        for k, para in enumerate(t.paragraphs):
            if t.infos and k == t.info_at:
                inner += [V(10) if inner else V(0), info_box, V(12)]
            elif k:
                inner.append(V(9))
            # Câu hỏi gợi mở (đoạn cuối, khi cuộc trò chuyện chưa kết thúc) nổi bật màu đỏ rượu.
            question = k == last and not t.done and para.rstrip().endswith("?")
            if question:
                texts.append(T("" if typed else para, 14, 500, PRIMARY))
                texts[-1].data = "q"
            else:
                texts.append(T("") if typed else rich(para, 14))
            inner.append(texts[-1])
        if t.infos and t.info_at >= len(t.paragraphs):
            inner += [V(10) if inner else V(0), info_box]
        bubble = glass(ft.Column(inner, spacing=0, tight=True,
                                 horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
                       radius=18, padding=ft.Padding.only(left=15, right=15, top=13, bottom=14),
                       margin=ft.Margin.only(right=18))
        bubble.border_radius = ft.BorderRadius.only(top_left=4, top_right=18, bottom_left=18,
                                                    bottom_right=18)
        # Phần phụ (ảnh chi tiết, nút gợi ý, thẻ tổng kết, nguồn) gom vào một khối để hiện sau chữ.
        extras = _aura_extras(i, t, interactive)
        box = ft.Container(ft.Column(extras, spacing=0, tight=True,
                                     horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
                           visible=not typed, opacity=0 if i in fade_in else 1,
                           animate_opacity=ft.Animation(320, ft.AnimationCurve.EASE_OUT))
        if typed:
            typing[i] = (texts, box, info_box)
        return out + [bubble, box]

    async def type_out(i: int) -> None:
        """Hiện chữ của tin AURA thứ i dần dần theo từng cụm từ, như đang gõ."""
        texts, box, info_box = typing[i]
        turn = st.messages[i].turn
        last = [0.0]

        def follow(force: bool = False) -> None:
            """Chữ mới hiện thêm: cuộn theo cuối cuộc trò chuyện (không chờ, không chặn hiệu ứng gõ)."""
            now = time.monotonic()
            if force or now - last[0] >= FOLLOW_EVERY:
                last[0] = now
                app.page.run_task(follow_end)

        for k, (txt, para) in enumerate(zip(texts, turn.paragraphs)):
            if info_box is not None and k == turn.info_at:
                if not await show_info(info_box):
                    return
                follow(force=True)
            if not TYPEWRITER:
                if not await fade_para(txt, para):
                    return
                follow(force=True)
                continue
            words = WORD_RE.findall(plain(para))
            per_tick = max(1, math.ceil(len(words) * TYPE_TICK / TYPE_PARA_MAX))
            for n in range(per_tick, len(words) + per_tick, per_tick):
                txt.value = "".join(words[:n])
                try:
                    txt.update()
                except Exception:          # màn chat đã bị đóng giữa chừng
                    return
                follow()
                await asyncio.sleep(TYPE_TICK)
            if txt.data == "q":
                txt.value = para
            else:                          # gõ xong đoạn: tô nổi tên riêng, năm… (một lần gửi)
                set_rich(txt, para, 14)
                try:
                    txt.update()
                except Exception:
                    return
        if info_box is not None and turn.info_at >= len(turn.paragraphs):
            if not await show_info(info_box):
                return
            follow(force=True)
        typing.pop(i, None)
        st.thinking = False
        fade_in.add(i)
        refresh(i)                         # dựng lại khối: nút gợi ý bấm được, phần phụ mờ -> rõ dần
        if i in blocks:
            push(blocks[i])
        await asyncio.sleep(0.03)
        fade_in.discard(i)
        if i in blocks:
            extras = blocks[i].content.controls[-1]
            extras.opacity = 1
            push(extras)

    async def fade_para(txt: ft.Text, para: str) -> bool:
        """Hiện một đoạn bằng hiệu ứng mờ -> rõ, trượt nhẹ lên. Cả đoạn chỉ tốn hai lần gửi xuống trình duyệt;
        chuyển động do Flutter vẽ trên máy người xem (60 khung hình/giây), không phụ thuộc độ trễ mạng như
        kiểu gõ từng chữ."""
        if txt.data == "q":
            txt.value = para
        else:
            set_rich(txt, para, 14)
        txt.opacity, txt.offset = 0, ft.Offset(0, 0.12)
        txt.animate_opacity = ft.Animation(PARA_FADE_MS, ft.AnimationCurve.EASE_OUT)
        txt.animate_offset = ft.Animation(PARA_FADE_MS + 60, ft.AnimationCurve.EASE_OUT_CUBIC)
        try:
            txt.update()
            await asyncio.sleep(0.03)
            txt.opacity, txt.offset = 1, ft.Offset(0, 0)
            txt.update()
        except Exception:                  # màn chat đã bị đóng giữa chừng
            return False
        await asyncio.sleep(PARA_GAP)
        return True

    async def show_info(info_box: ft.Container) -> bool:
        """Thẻ tư liệu hiện ra mờ -> rõ (hiệu ứng chạy trên máy người xem)."""
        info_box.visible = True
        try:
            info_box.update()
            await asyncio.sleep(0.03)
            info_box.opacity = 1
            info_box.update()
        except Exception:
            return False
        await asyncio.sleep(0.22)
        return True

    def _aura_extras(i: int, t: AuraTurn, interactive: bool) -> list[ft.Control]:
        out: list[ft.Control] = []
        if t.attachment:
            out += [V(9.5), _detail_card(app, p, t.attachment, on_ask=open_regions)]
        if t.choices:
            out.append(V(10))
            for k, c in enumerate(t.choices):
                if k:
                    out.append(V(9))
                out.append(_choice(c, picked=st.picked.get(i) == k,
                                   enabled=interactive and not st.thinking,
                                   on_click=lambda e, c=c, k=k, i=i: app.page.run_task(
                                       send, c.text, i, k)))
        if t.progress:
            # tạm dừng giữa chừng: tổng kết + hỏi có muốn tiếp tục (hai nút chỉ bấm được ở tin nhắn cuối);
            # kết thúc hành trình: chỉ tổng kết
            ask = t.paused and interactive and not st.thinking
            cont = (t.progress.get("actions") or ["Tiếp tục hoàn thành"])[0]
            out += [V(10), _progress_card(
                t.progress, "Tổng kết hành trình tạm dừng" if t.paused else "Hành trình của bạn",
                width=app.content_width, ask=ask,
                on_continue=lambda e, x=cont: app.page.run_task(send, x),
                on_rest=lambda e: app.page.run_task(rest))]
        if t.summary:
            out += [V(13.5), _summary_card(app, p, t.summary)]
        if t.source:
            out += [V(10.5), source_line(t.source, lambda e: app.open_url(p.url))]
        return out

    def open_regions(key: str | None = None) -> None:
        """Bấm ảnh trong chat: bảng chọn một vùng tranh để cắt ra và hỏi AURA ngay (screens/region_ask.py)."""
        open_region_ask(app, p, lambda d, q: app.page.run_task(send, q, None, None, d), selected=key)

    async def send(text: str, msg_index: int | None = None, choice: int | None = None, region=None):
        """region: chi tiết tranh (Painting.details) người xem vừa cắt ra để hỏi; câu gửi cho AURA kèm tên vùng."""
        text = (text or "").strip()
        if not text:
            return
        if st.thinking:
            if msg_index is not None:      # bấm nút gợi ý cũ lúc đang bận: bỏ qua
                return
            # Gõ tin khi AURA đang trả lời: xếp hàng, gửi ngay khi AURA xong (không làm mất tin).
            waited = 0.0
            while st.thinking and waited < 30:
                await asyncio.sleep(0.1)
                waited += 0.1
            if st.thinking:
                return
        last = st.messages[-1].turn if st.messages and st.messages[-1].role == "aura" else None
        if last is not None and last.done:
            return
        if msg_index is not None:
            st.picked[msg_index] = choice
        prev_aura = last_aura()
        kw = {}
        if region is not None:
            # bong bóng hiện câu người xem hỏi + ảnh vùng cắt; AURA nhận thêm tên vùng để biết đang hỏi chỗ nào
            st.messages.append(Message("user", text, crop=region.chat_crop or region.crop, crop_label=region.title))
            ask = f"Về “{region.title}” trong tranh ({region.location.rstrip('.')}): {text}"
            if getattr(engine, "streams", False):
                kw["question"] = True      # chắc chắn là câu hỏi: AURA trả lời thẳng (Engine.ask)
        else:
            st.messages.append(Message("user", text))
            ask = text

        # 1) Tin của người dùng trượt lên, nút gợi ý cũ khoá lại, AURA bắt đầu "suy nghĩ"
        set_thinking(True)
        refresh(prev_aura)
        refresh_prompts()                  # đang bận: ẩn câu hỏi nhanh
        new = sync(animate=True)
        push(thread, header, stage_holder, prompts_box)
        await reveal(new)
        await scroll()
        app.page.run_task(pulse)

        # 2) Chờ câu trả lời (tối thiểu MIN_THINK giây cho tự nhiên). AI viết tới đâu thì bản nháp hiện tới đó.
        t0 = time.monotonic()
        live: dict = {}
        if getattr(engine, "streams", False):
            kw["on_text"] = lambda d: live.__setitem__("v", d)      # gọi từ luồng chạy engine: chỉ ghi lại

            async def open_draft():
                think_box.visible = False
                push(think_box, draft_box)

            app.page.run_task(follow_draft, live, show_draft, draft_box, open_draft,
                              lambda: scroll(duration=STREAM_TICK_MS))
        try:
            turn = await engine.reply(p, st.messages, ask, **kw)
        except Exception as ex:            # engine lỗi: báo nhẹ, không treo màn chat
            print(f"[chat] engine.reply lỗi: {ex}")
            turn = AuraTurn(["Xin lỗi, mình vừa gặp trục trặc nhỏ. Bạn thử gửi lại nhé."],
                            stage=st.stage)
        finally:
            live["done"] = True
        streamed = draft_box.visible
        wait = MIN_THINK - (time.monotonic() - t0)
        if wait > 0 and not streamed:
            await asyncio.sleep(wait)

        # 3) Câu trả lời hiện ra như đang gõ; cuộn để thấy cả tin vừa gửi lẫn đầu câu trả lời.
        #    Trong lúc gõ vẫn coi là "đang bận" (st.thinking) để không gửi chen ngang.
        think_box.visible = False
        st.messages.append(Message("aura", turn.paragraphs[0], turn))
        st.stage = max(st.stage, turn.stage)
        app.save_chats()                   # cất ngay: lỡ tải lại trang giữa lúc đang gõ vẫn không mất lượt này
        if streamed:                       # người xem đã đọc dần bản nháp: thay ngay bằng lượt chính thức
            await show_final(len(st.messages) - 1)
        else:
            await show_typed(len(st.messages) - 1, scroll_key=f"m{len(st.messages) - 2}")
        refresh_prompts()
        push(prompts_box)

    async def show_final(i: int) -> None:
        """Thay bản nháp bằng tin AURA thứ i trong cùng một lượt gửi (chữ không chạy hiệu ứng lại);
        phần phụ (ảnh chi tiết, nút gợi ý...) mờ -> rõ như sau khi gõ xong."""
        st.thinking = False                # nút gợi ý của lượt mới bấm được
        fade_in.add(i)
        try:
            draft_box.visible = False
            sync(animate=False)
            extras = blocks[i].content.controls[-1] if i in blocks else None
            if extras is not None:
                extras.visible = False     # tạm cất phần phụ để "cuối cuộc trò chuyện" là cuối lời đáp
            push(thread, header, stage_holder)
            # Lượt chính thức có thể dài hơn bản nháp (thêm câu hỏi gợi mở): cuộn theo tới hết chữ, không giật ngược
            # lên đầu tin (mất chỗ đang đọc). Phần phụ (ảnh chi tiết, nút gợi ý) hiện mờ -> rõ ngay bên dưới.
            await asyncio.sleep(LAYOUT_WAIT)
            await scroll(duration=220)
            fade_in.discard(i)
            if extras is not None:
                extras.visible = True
                push(extras)
                await asyncio.sleep(0.03)
                extras.opacity = 1
                push(extras)
        finally:
            fade_in.discard(i)

    async def show_typed(i: int, scroll_key: str | None = None) -> None:
        typing[i] = ([], ft.Container(), None)
        try:
            new = sync(animate=True)
            push(thread, header, stage_holder)
            await reveal(new)
            if scroll_key:
                await scroll(scroll_key)
            await type_out(i)
        finally:
            typing.pop(i, None)
            st.thinking = False

    async def start():
        await app.wait_chats()             # đọc xong cuộc trò chuyện cất từ lần trước (nếu có) rồi mới chào
        if not st.messages and st.starting:
            # Một bản khác của màn này (vừa được dựng lại, vd khi đổi kích thước) đang lấy lời chào:
            # chờ nó xong rồi chỉ việc hiện tin nhắn, không xin lời chào lần nữa.
            while st.starting:
                await asyncio.sleep(0.05)
        elif not st.messages:
            st.starting = True
            try:
                turn = await engine.start(p)
            finally:
                st.starting = False
            st.messages.append(Message("aura", turn.paragraphs[0], turn))
            st.stage = turn.stage
            st.thinking = True
            app.save_chats()
            await show_typed(0)
            refresh_prompts()
            push(prompts_box)
            return
        new = sync(animate=False)
        refresh_prompts()
        push(thread, header, stage_holder, prompts_box)
        await reveal(new)
        await scroll(duration=0)           # quay lại cuộc trò chuyện cũ: về cuối ngay
        if st.messages:
            await scroll_end()

    async def scroll_end() -> None:
        """Cuộn về tin nhắn cuối sau khi trình duyệt vừa vẽ lại cả màn (mở lại trang, F5, mạng nối lại).
        Lúc đó trang có thể chưa dựng xong nên lệnh cuộn đầu bị bỏ qua -> cuộn thêm hai lần
        (mỗi lần chỉ là một lệnh nhỏ, không dựng lại gì)."""
        if not app.page.views or app.page.views[-1].route != f"/chat/{p.id}":
            return                         # người dùng đang ở màn khác
        for wait in (0.4, 1.2):
            await asyncio.sleep(wait)
            await scroll(duration=0)

    async def keyboard_up() -> None:
        """Bàn phím vừa mở (thanh điều hướng đã ẩn): chờ bàn phím trượt lên xong rồi đưa tin nhắn cuối
        lên sát ô nhập, như các app nhắn tin. Cuộn thêm lần nữa phòng khi trình duyệt co màn hình chậm."""
        for wait, duration in ((0.25, 220), (0.5, 0)):
            await asyncio.sleep(wait)
            await scroll(duration=duration)

    def confirm_restart(e=None) -> None:
        async def do(e2):
            app.page.pop_dialog()
            if st.thinking:
                return
            # chờ hộp thoại đóng hẳn trên trình duyệt rồi mới thay màn (thay cùng lúc thì hộp thoại bị kẹt lại)
            await asyncio.sleep(0.35)
            app.reset_chat(p.id)
            app.rebuild()                  # dựng lại màn chat với cuộc trò chuyện mới

        app.page.show_dialog(ft.AlertDialog(
            bgcolor=BG,
            title=T("Bắt đầu lại cuộc trò chuyện?", 21, serif=True),
            content=T("Cuộc trò chuyện hiện tại về bức tranh này sẽ được xoá để bắt đầu lại "
                      "từ câu chào đầu tiên.", 13, 400, MUTED),
            actions=[ft.TextButton(content=T("Huỷ", 13, 600, MUTED), on_click=lambda e2: app.page.pop_dialog()),
                     ft.TextButton(content=T("Bắt đầu lại", 13, 600, PRIMARY), on_click=do)]))

    restart = ft.Container(ft.Row([icon("rotate-ccw", 13, MUTED), H(5), T("Bắt đầu lại", 11, 500, MUTED)],
                                  spacing=0, tight=True, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                           on_click=confirm_restart, visible=len(st.messages) > 1,
                           padding=ft.Padding.symmetric(vertical=4))

    # ---- Tạm dừng & tổng kết hành trình (đánh giá ngầm 5 tiêu chí, Chatbot/journey.py) ----------------------
    progress_of = getattr(engine, "progress", None)        # engine mẫu (không có tổng kết) thì ẩn tính năng
    sheet: dict = {"open": None}                            # bảng tổng kết đang mở (BottomSheet) hoặc None

    def in_progress(ignore_paused: bool = False) -> bool:
        """Cuộc trò chuyện đang dang dở: người xem đã trả lời ít nhất một lần và hành trình chưa kết thúc.
        Vừa xin tạm dừng (thẻ tổng kết là tin cuối) thì coi như đã xem tổng kết rồi."""
        if progress_of is None or not any(m.role == "user" for m in st.messages):
            return False
        last = st.messages[-1].turn if st.messages[-1].role == "aura" else None
        if last is not None and (last.done or (last.paused and not ignore_paused)):
            return False
        return True

    def close_journey() -> None:
        if sheet["open"] is not None:
            sheet["open"] = None
            try:
                app.page.pop_dialog()
            except Exception:
                pass

    def open_journey(e=None, leaving: bool = False) -> bool:
        """Bảng trượt "Tổng kết hành trình tạm dừng": mức tiếp cận, 5 tiêu chí, hỏi có muốn tiếp tục không."""
        data = progress_of(p) if progress_of else None
        if not data:
            return False

        def keep_going(e2=None):
            close_journey()

        sheet["open"] = ft.BottomSheet(
            ft.Container(ft.Column([
                ft.Container(ft.Container(width=36, height=4, bgcolor=BORDER, border_radius=2),
                             alignment=ft.Alignment.CENTER),
                V(16),
                T("Tạm dừng một chút nhé" if leaving else "Hành trình của bạn đến lúc này", 23, 400, INK, serif=True),
                V(6),
                T(f"Cùng “{p.name}” · mọi điều bạn chia sẻ vẫn được giữ nguyên.", 12, 400, MUTED),
                V(16),
                _progress_card(data, "Tổng kết hành trình tạm dừng", width=app.content_width, ask=True,
                               on_continue=keep_going, on_rest=lambda e2: app.page.run_task(rest)),
            ], spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
                padding=ft.Padding.only(left=24, right=24, top=12, bottom=24)),
            bgcolor=BG, show_drag_handle=False, scrollable=True,
            on_dismiss=lambda e2: sheet.update(open=None))
        app.page.show_dialog(sheet["open"])
        return True

    async def rest() -> None:
        """Tạm nghỉ & Lưu lại: cất toàn bộ cuộc trò chuyện vào bộ nhớ máy rồi quay về màn trước; lần sau mở
        lại vẫn tiếp tục đúng câu đang dở (engine giữ chỗ trong state đã cất)."""
        was_open = sheet["open"] is not None
        close_journey()
        app.save_chats()
        # "Lưu lại" lưu cả bức tranh vào Kho tranh › Đã lưu, để tìm lại và trò chuyện tiếp từ đúng câu đang dở
        app.keep_saved(p.id, "Đã lưu tranh và cuộc trò chuyện. Xem lại trong Kho tranh › Đã lưu.")
        if was_open:
            await asyncio.sleep(0.35)      # chờ bảng trượt đóng hẳn rồi mới đổi màn (đổi cùng lúc thì bảng bị kẹt)
        if app.page.views and app.page.views[-1].route == f"/chat/{p.id}":
            app.back(force=True)

    def leave_guard() -> bool:
        """Người xem rời màn (nút Quay lại, nút Back của trình duyệt/điện thoại) khi còn dang dở: mở bảng tổng
        kết thay vì thoát ngay. Bảng đang mở mà bấm Back lần nữa thì cho rời (đã cất sẵn sau mỗi lượt)."""
        if sheet["open"] is not None:
            close_journey()
            app.save_chats()
            return False
        if not in_progress():
            return False
        return open_journey(leaving=True)

    # Hàng "Tiến trình" chật trên điện thoại: rút gọn chữ theo bề rộng (đo ở 320 / 402 px)
    roomy = cw >= 380
    pause_link = ft.Container(ft.Row([icon("pause", 13, MUTED), H(4),
                                      T("Tạm dừng & Đánh giá" if cw >= 300 else "Đánh giá", 11, 500, MUTED,
                                        no_wrap=True)],
                                     spacing=0, tight=True, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                              on_click=open_journey, visible=in_progress(ignore_paused=True),
                              padding=ft.Padding.symmetric(vertical=4))
    progress_title = T("TIẾN TRÌNH TRÒ CHUYỆN", 9, 600, PRIMARY, ls=1.0, expand=True)
    header = ft.Row([progress_title, pause_link, H(12), restart],
                    spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER)

    def fit_title() -> None:
        """Màn hẹp: có thêm nút "Tạm dừng & Đánh giá" thì rút tiêu đề cho cả hàng vừa một dòng."""
        progress_title.value = "TIẾN TRÌNH" if pause_link.visible and not roomy else "TIẾN TRÌNH TRÒ CHUYỆN"

    field = ft.TextField(hint_text="Bạn muốn hiểu thêm điều gì?", expand=True,
                         text_style=ft.TextStyle(size=13, color=INK, font_family="Inter",
                                                 letter_spacing=0),
                         hint_style=ft.TextStyle(size=13, color=MUTED, font_family="Inter",
                                                 letter_spacing=0),
                         shift_enter=True, min_lines=1, max_lines=4, **surface_field())

    async def submit(e=None):
        text = field.value
        field.value = ""
        field.update()
        try:
            await field.focus()            # giữ bàn phím để gõ tiếp
        except Exception:
            pass
        await send(text)

    field.on_submit = submit
    composer = glass(ft.Row([
        _painting_button(app, p, lambda e: open_regions()), H(10),
        field, H(10),
        ft.Container(icon("arrow-up", 16, WHITE), width=32, height=32, border_radius=16,
                     gradient=ft.LinearGradient(begin=ft.Alignment.TOP_LEFT, end=ft.Alignment.BOTTOM_RIGHT,
                                                colors=[WINE_LIGHT, PRIMARY]),
                     alignment=ft.Alignment.CENTER, on_click=submit),
    ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        strong=True, shadow=True, radius=26,
        padding=ft.Padding.only(left=10, right=10, top=8, bottom=8), height=54)

    content = body([
        V(14),
        _context_card(app, p, lambda e: open_regions()),
        V(18.2),
        header,
        V(6),
        stage_holder,
        thread,
    ], bottom=11.5, ref=scroller)          # tự cuộn bằng scroll_to (mượt) thay cho auto_scroll
    # Điện thoại: thanh điều hướng nổi nằm ngay dưới ô nhập nên chừa ít lề dưới hơn.
    docked = not app.wide
    footer = ft.Container(ft.Column([prompts_box, composer], spacing=0, tight=True),
                          padding=ft.Padding.only(left=24, right=24, top=10, bottom=10 if docked else 20.5))
    sync(animate=False)                    # tin nhắn cũ (khi quay lại màn chat) hiện ngay
    app.on_reconnect = scroll_end          # F5 / mạng nối lại khi đang ở màn chat: về tin nhắn cuối
    app.leave_guard = (f"/chat/{p.id}", leave_guard)    # rời màn khi còn dang dở: hiện bảng tổng kết trước
    app.page.run_task(start)
    # Máy tính / màn hình rộng: tranh lớn treo bên trái (phóng to được), cuộc trò chuyện bên phải.
    aside = gallery_wall(app, p) if app.wide and app.page_width >= WIDE_W else None
    nav = nav_bar(app, NAV_PAINTING)
    hide_nav_while_typing(app, field, nav, on_hide=keyboard_up)
    return screen(f"/chat/{p.id}", content,
                  top=top_bar("Trò chuyện về tranh", on_back=app.back_handler, trailing="info",
                              on_trailing=lambda e: bottom_sheet(app.page, "AURA hỏi, bạn nhìn", ABOUT)),
                  footer=footer, nav=nav, aside=aside)
