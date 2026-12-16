"""Màn Thông tin tài khoản (mở từ Cài đặt): chỉnh sửa thông tin cá nhân, tài khoản liên kết.
Giới thiệu, quyền riêng tư và đăng xuất nằm ở màn Cài đặt (screens/settings.py)."""
from __future__ import annotations

import asyncio

import flet as ft

from .. import auth, progress
from ..content import thumb
from ..theme import (BORDER, GLASS_EDGE, GREEN, GREEN_INK, INK, MUTED, PRIMARY, RADIUS, RICH_MOTION, SHADOW_INK,
                     SURFACE, TINT, WHITE, WINE_LIGHT)
from ..ui import (H, T, V, avatar, body, NAV_SETTINGS, nav_bar, card, cropped_image, divider, grow_bar, icon,
                  kicker, primary_button, screen, snack, surface_field, top_bar)

# "facebook"/"phone": chỉ để hiển thị hồ sơ cũ đã lưu trên máy từ trước khi bỏ hai cách đăng nhập này
PROVIDER_LABEL = {"google": "Google", "guest": "chế độ khách", "facebook": "Facebook",
                  "phone": "số điện thoại"}


def _field(label: str, value: str, *, hint: str = "", keyboard=None, multiline: bool = False,
           on_change=None) -> tuple[ft.Control, ft.TextField]:
    tf = ft.TextField(value=value, hint_text=hint, keyboard_type=keyboard, multiline=multiline,
                      min_lines=3 if multiline else 1, max_lines=5 if multiline else 1,
                      text_style=ft.TextStyle(size=14, color=INK, font_family="Inter",
                                              letter_spacing=0, height=1.5),
                      hint_style=ft.TextStyle(size=14, color=MUTED, font_family="Inter",
                                              letter_spacing=0, height=1.5),
                      on_change=on_change, **surface_field())
    box = ft.Container(tf, bgcolor=SURFACE, border=ft.Border.all(1, BORDER), border_radius=RADIUS,
                       padding=ft.Padding.symmetric(horizontal=14, vertical=14 if multiline else 0),
                       height=None if multiline else 51, alignment=ft.Alignment.CENTER_LEFT)
    return ft.Column([T(label, 13, 500, INK), V(8), box], spacing=0, tight=True), tf


# ---- Hành trình qua các chặng (aura/progress.py) ----------------------------------------------------------------
HERO_GOLD = "#F3CF86"                     # vàng ấm trên nền đỏ rượu (giống thẻ tổng kết trong chat)
RING = 92                                 # vòng % tổng
# Mỗi chặng một sắc riêng (cùng họ ấm của AURA): (đầu dải, cuối dải, nền nhạt)
ACCENTS = [("#E2B04F", "#B9772A", "#F6EAD2"),     # sơ kỳ: vàng đất
           ("#B65A6C", "#772F3D", "#F1E0E2"),     # đỉnh cao: đỏ rượu
           ("#7D9A82", "#46624F", "#E3ECE4")]     # hậu kỳ: xanh xô thơm
ROMAN = ["I", "II", "III", "IV", "V", "VI"]
# Danh hiệu theo % tổng: (từ %, tên)
TITLES = [(0, "Người mới bước vào"), (1, "Khách tham quan tò mò"), (25, "Người ngắm tranh chăm chỉ"),
          (50, "Nhà sưu tầm góc nhìn"), (75, "Người am hiểu Phục Hưng"), (100, "Bậc thầy phòng trưng bày")]
STEP_VERB = {"seen": "Ngắm", "detail": "Soi chi tiết", "chat": "Trò chuyện về", "quiz": "Làm quiz"}


def _title_for(pct: int) -> tuple[str, str | None, int | None]:
    """(danh hiệu hiện tại, danh hiệu kế, còn bao nhiêu % để lên)."""
    k = max(i for i, (lo, _) in enumerate(TITLES) if pct >= lo)
    if k + 1 < len(TITLES):
        return TITLES[k][1], TITLES[k + 1][1], TITLES[k + 1][0] - pct
    return TITLES[k][1], None, None


class _RingUp(ft.Stack):
    """Vòng % tổng: chạy trên máy thì vòng chạy từ 0 tới đích, số đếm lên cùng lúc. Máy chủ: cả khối nảy vào
    (một cập nhật). data = (đích %, vòng, số, khối bọc)."""

    def did_mount(self):
        super().did_mount()
        pct, ring, num, wrap = self.data

        async def run():
            await asyncio.sleep(0.35)
            if not RICH_MOTION:
                wrap.scale, wrap.opacity = 1, 1
                try:
                    wrap.update()
                except Exception:
                    pass
                return
            n = 26
            for i in range(1, n + 1):
                e = 1 - (1 - i / n) ** 3          # chậm dần về cuối
                ring.value = pct * e / 100
                num.value = f"{round(pct * e)}%"
                try:
                    self.page.update(ring, num)
                except Exception:
                    return
                await asyncio.sleep(0.03)
        try:
            self.page.run_task(run)
        except Exception:
            pass


def _ring(pct: int) -> ft.Control:
    start = 0 if RICH_MOTION else pct
    ring = ft.ProgressRing(value=start / 100, width=RING, height=RING, stroke_width=8, color=HERO_GOLD,
                           bgcolor="#FFFFFF,0.16", stroke_cap=ft.StrokeCap.ROUND)
    num = T(f"{start}%", 26, 400, WHITE, serif=True, lh=1.0)
    centre = ft.Container(ft.Column([num, V(3), T("khám phá", 9, 500, "#FFFFFF,0.75", lh=1.0)], spacing=0,
                                    tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                          width=RING, height=RING, alignment=ft.Alignment.CENTER)
    # vầng sáng mờ sau vòng cho có chiều sâu
    glow = ft.Container(width=RING, height=RING, border_radius=RING / 2,
                        shadow=[ft.BoxShadow(blur_radius=26, spread_radius=-6, color=f"{HERO_GOLD},0.45")])
    wrap = ft.Container(None, width=RING, height=RING)
    gauge = _RingUp([glow, ring, centre], width=RING, height=RING)
    wrap.content = gauge
    if not RICH_MOTION:
        wrap.scale, wrap.opacity = 0.7, 0
        wrap.animate_scale = ft.Animation(620, ft.AnimationCurve.EASE_OUT_BACK)
        wrap.animate_opacity = ft.Animation(300, ft.AnimationCurve.EASE_OUT)
    gauge.data = (pct, ring, num, wrap)
    return wrap


def _next_step(periods: list) -> tuple[str, str, str] | None:
    """Bước nên làm tiếp: (chữ, icon, đường dẫn). Ưu tiên tranh đã bắt đầu dở, rồi theo thứ tự chặng."""
    started = [pp for per in periods for pp in per.items if pp.done and len(pp.done) < len(progress.STEPS)]
    fresh = [pp for per in periods for pp in per.items if not pp.done]
    for pp in started + fresh:
        p = pp.painting
        for key, _, ic in progress.STEPS:
            if key in pp.done:
                continue
            if key == "detail":
                route = f"/detail/{p.id}/{next(iter(p.details))}" if p.details else f"/painting/{p.id}"
            elif key == "chat":
                route = f"/chat/{p.id}"
            elif key == "quiz":
                if not p.quiz:
                    continue
                route = f"/quiz/{p.id}"
            else:
                route = f"/painting/{p.id}"
            return f"{STEP_VERB[key]} {p.name}", ic, route
    return None


def _hero(app, periods: list, overall: int) -> ft.Control:
    met = sum(per.met for per in periods)
    total = sum(len(per.items) for per in periods)
    steps = sum(per.steps for per in periods)
    steps_total = sum(per.total for per in periods)
    title, nxt, gap = _title_for(overall)
    sub = (f"Còn {gap}% nữa để thành “{nxt}”" if nxt else "Bạn đã đi trọn hành trình hiện có")
    # dải ba chặng: mỗi đoạn dài theo số tranh của chặng, tô theo % của chặng
    segs: list[ft.Control] = []
    seg_w = max(60.0, app.content_width - 2 - 32 - RING - 16)
    live = [(i, per) for i, per in enumerate(periods) if per.items]
    gaps = 4 * max(0, len(live) - 1)
    for j, (i, per) in enumerate(live):
        w = (seg_w - gaps) * len(per.items) / max(1, total)
        a, b, _ = ACCENTS[i % len(ACCENTS)]
        if j:
            segs.append(H(4))
        segs.append(grow_bar(w, per.pct / 100, height=6, delay=0.45 + 0.12 * j, colors=[HERO_GOLD, a],
                             track="#FFFFFF,0.18", ms=1000))
    content = ft.Column([
        ft.Row([icon("compass", 13, HERO_GOLD), H(6),
                T("HÀNH TRÌNH PHỤC HƯNG", 9, 600, "#FFFFFF,0.85", ls=1.0)],
               spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        V(14),
        ft.Row([
            _ring(overall), H(16),
            ft.Column([
                T("DANH HIỆU", 9, 600, "#FFFFFF,0.7", ls=0.9), V(4),
                T(title, 18, 400, WHITE, serif=True, max_lines=2, lh=1.2), V(10),
                ft.Row(segs, spacing=0), V(8),
                T(sub, 10.5, 400, "#FFFFFF,0.82", lh=1.35),
            ], spacing=0, tight=True, expand=True),
        ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        V(14),
        ft.Row([
            _hero_stat(f"{met}/{total}", "tranh đã gặp"),
            ft.Container(width=1, height=26, bgcolor="#FFFFFF,0.18"),
            _hero_stat(f"{steps}/{steps_total}", "bước đã đi"),
            ft.Container(width=1, height=26, bgcolor="#FFFFFF,0.18"),
            _hero_stat(str(sum(1 for per in periods if per.items and per.pct == 100)), "chặng hoàn tất"),
        ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
    ], spacing=0, tight=True)
    return ft.Container(ft.Stack([
        ft.Container(width=170, height=170, border_radius=85, bgcolor="#FFFFFF,0.06", right=-52, top=-70),
        ft.Container(width=110, height=110, border_radius=55, bgcolor="#FFFFFF,0.05", left=-40, bottom=-52),
        ft.Container(content, padding=ft.Padding.only(left=16, right=16, top=15, bottom=14)),
    ]), gradient=ft.LinearGradient(begin=ft.Alignment.TOP_LEFT, end=ft.Alignment.BOTTOM_RIGHT,
                                   colors=[WINE_LIGHT, PRIMARY, "#5C2230"]),
        border_radius=18, clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        shadow=[ft.BoxShadow(blur_radius=24, spread_radius=-10, offset=ft.Offset(0, 12),
                             color=f"{PRIMARY},0.45")])


def _hero_stat(value: str, label: str) -> ft.Control:
    return ft.Column([T(value, 17, 400, WHITE, serif=True, lh=1.1), V(2), T(label, 9.5, 400, "#FFFFFF,0.72")],
                     spacing=0, tight=True, expand=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER)


def _painting_dot(app, pp, accent: str, soft: str) -> ft.Control:
    """Một bức trong chặng: ảnh tròn trong vòng % riêng (4 bước), tên ngắn bên dưới. Bấm để mở tranh."""
    p = pp.painting
    d = 50
    ring = ft.ProgressRing(value=pp.ratio, width=d, height=d, stroke_width=3, color=accent, bgcolor=soft,
                           stroke_cap=ft.StrokeCap.ROUND)
    img = cropped_image(p.card or p.image, p.aspect, d - 10, d - 10, radius=(d - 10) / 2, center_y=True)
    face = ft.Container(img, left=5, top=5, opacity=1 if pp.done else 0.45)
    marks: list[ft.Control] = [ring, face]
    if len(pp.done) == len(progress.STEPS):          # đủ 4 bước: dấu tick vàng ở góc
        marks.append(ft.Container(icon("check", 10, WHITE), width=17, height=17, border_radius=9, bgcolor=accent,
                                  border=ft.Border.all(2, WHITE), alignment=ft.Alignment.CENTER, right=0, bottom=0))
    return ft.Container(ft.Column([
        ft.Stack(marks, width=d, height=d),
        V(5),
        T(p.name, 9.5, 500, INK if pp.done else MUTED, max_lines=2, align=ft.TextAlign.CENTER, lh=1.25),
        T(f"{len(pp.done)}/{len(progress.STEPS)} bước", 8.5, 400, MUTED, align=ft.TextAlign.CENTER, lh=1.3),
    ], spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        width=74, ink=True, border_radius=10, padding=ft.Padding.only(left=2, right=2, top=2, bottom=4),
        tooltip=f"{p.name}: " + ", ".join(lbl for k, lbl, _ in progress.STEPS if k in pp.done) if pp.done
        else f"{p.name}: chưa khám phá",
        on_click=lambda e, pid=p.id: app.go(f"/painting/{pid}"))


def _step_chip(ic: str, label: str, n: int, total: int, accent: str, soft: str) -> ft.Control:
    full = total and n == total
    return ft.Container(ft.Row([icon(ic, 12, WHITE if full else accent), H(4),
                                T(f"{n}/{total}", 10, 600, WHITE if full else INK, lh=1.0)],
                               spacing=0, tight=True, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                        bgcolor=accent if full else soft, border_radius=12, tooltip=label,
                        padding=ft.Padding.symmetric(horizontal=8, vertical=5))


def _period_card(app, i: int, per, width: float) -> ft.Control:
    t = per.period
    accent, deep, soft = ACCENTS[i % len(ACCENTS)]
    band_h = 108
    has = bool(per.items)
    done_all = has and per.pct == 100
    chip = ft.Container(T(f"CHẶNG {ROMAN[i] if i < len(ROMAN) else i + 1}  ·  {t.label}".upper(), 8.5, 600, WHITE,
                          ls=0.8, lh=1.0),
                        bgcolor="#000000,0.32", border_radius=10, border=ft.Border.all(1, "#FFFFFF,0.25"),
                        padding=ft.Padding.symmetric(horizontal=9, vertical=5), left=12, top=12)
    shade = ft.Container(width=width, height=band_h, gradient=ft.LinearGradient(
        begin=ft.Alignment.TOP_CENTER, end=ft.Alignment.BOTTOM_CENTER,
        colors=["#1E0E12,0.05", "#1E0E12,0.25", "#1E0E12,0.82"], stops=[0, 0.4, 1]))
    title = ft.Container(T(t.title, 19, 400, WHITE, serif=True, max_lines=1, lh=1.1), left=14, bottom=13,
                         right=96)
    overlays: list[ft.Control] = [shade, chip, title]
    if has:
        overlays.append(ft.Container(ft.Column([
            T(f"{per.pct}%", 28, 400, WHITE, serif=True, lh=1.0, align=ft.TextAlign.RIGHT),
            T("khám phá", 9, 500, "#FFFFFF,0.8", lh=1.2, align=ft.TextAlign.RIGHT),
        ], spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.END), right=14, bottom=11))
    else:
        overlays.append(ft.Container(ft.Row([icon("sparkles", 11, WHITE), H(4), T("Sắp mở", 10, 600, WHITE, lh=1.0)],
                                            spacing=0, tight=True,
                                            vertical_alignment=ft.CrossAxisAlignment.CENTER),
                                     bgcolor="#FFFFFF,0.2", border=ft.Border.all(1, "#FFFFFF,0.35"),
                                     border_radius=12, padding=ft.Padding.symmetric(horizontal=9, vertical=5),
                                     right=14, bottom=14))
    if done_all:
        overlays.append(ft.Container(ft.Row([icon("award", 11, "#8A5A14"), H(3),
                                             T("Hoàn tất", 9, 700, "#8A5A14", lh=1.0)],
                                            spacing=0, tight=True,
                                            vertical_alignment=ft.CrossAxisAlignment.CENTER),
                                     bgcolor="#F6E7C8", border_radius=10, right=12, top=12,
                                     padding=ft.Padding.symmetric(horizontal=8, vertical=4)))
    if t.image:
        band = cropped_image(thumb(t.image), t.aspect, width, band_h, crop=t.crop, radius=0, center_y=True,
                             overlays=overlays)
    else:
        band = ft.Container(ft.Stack(overlays, width=width, height=band_h), width=width, height=band_h,
                            gradient=ft.LinearGradient(colors=[accent, deep]))
    if not has:
        band.opacity = 0.62
    inner_w = width - 28
    if has:
        n_done = {k: sum(1 for pp in per.items if k in pp.done) for k, _, _ in progress.STEPS}
        quiz_total = sum(1 for pp in per.items if pp.painting.quiz) or len(per.items)
        chips = [_step_chip(ic, lbl, n_done[k], quiz_total if k == "quiz" else len(per.items), accent, soft)
                 for k, lbl, ic in progress.STEPS]
        dots = [_painting_dot(app, pp, accent, soft) for pp in per.items]
        lower = ft.Column([
            ft.Row([T(f"{per.met}/{len(per.items)} tranh đã gặp", 11, 600, INK, expand=True),
                    T(f"{per.steps}/{per.total} bước", 11, 400, MUTED)],
                   spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
            V(8),
            grow_bar(inner_w, per.pct / 100, height=8, delay=0.3 + 0.15 * i, colors=[accent, deep], track=soft,
                     ms=1100),
            V(14),
            ft.Row(dots, spacing=4, wrap=True, run_spacing=8),
            V(12),
            ft.Row(chips, spacing=6, wrap=True, run_spacing=6),
        ], spacing=0, tight=True)
    else:
        lower = ft.Row([
            ft.Container(icon("sparkles", 15, deep), width=32, height=32, border_radius=16, bgcolor=soft,
                         alignment=ft.Alignment.CENTER),
            H(12),
            T("Các bức của chặng này đang được tuyển chọn và sẽ sớm có mặt trong Kho tranh.", 11.5, 400, MUTED,
              lh=1.45, expand=True),
        ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER)
    return ft.Container(ft.Column([
        band,
        ft.Container(lower, padding=ft.Padding.only(left=14, right=14, top=14, bottom=14)),
    ], spacing=0, tight=True), width=width, bgcolor=SURFACE, border_radius=16,
        border=ft.Border.all(1, accent if done_all else BORDER), clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        shadow=[ft.BoxShadow(blur_radius=18, spread_radius=-8, offset=ft.Offset(0, 8),
                             color=f"{SHADOW_INK},0.16")],
        on_click=lambda e, tid=t.id: app.go(f"/topic/{tid}"), tooltip=f"Đọc về {t.title}")


def _next_card(app, nxt: tuple[str, str, str], gain: float) -> ft.Control:
    text, ic, route = nxt
    return ft.Container(ft.Row([
        ft.Container(icon(ic, 17, WHITE), width=38, height=38, border_radius=19, alignment=ft.Alignment.CENTER,
                     gradient=ft.LinearGradient(begin=ft.Alignment.TOP_LEFT, end=ft.Alignment.BOTTOM_RIGHT,
                                                colors=[WINE_LIGHT, PRIMARY])),
        H(12),
        ft.Column([T("BƯỚC TIẾP THEO", 8.5, 600, PRIMARY, ls=0.9), V(3),
                   T(text, 13, 600, INK, max_lines=2, lh=1.3)], spacing=0, tight=True, expand=True),
        H(8),
        ft.Container(T(f"+{gain:.0f}%" if gain >= 1 else f"+{gain:.1f}%", 10.5, 700, GREEN_INK, lh=1.0),
                     bgcolor="#EBF6EF", border_radius=10, padding=ft.Padding.symmetric(horizontal=8, vertical=5)),
        H(6),
        icon("chevron-right", 16, PRIMARY),
    ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        bgcolor="#FFFFFF,0.78", border=ft.Border.all(1, GLASS_EDGE), border_radius=14, ink=True,
        padding=ft.Padding.only(left=12, right=12, top=11, bottom=11),
        shadow=[ft.BoxShadow(blur_radius=14, spread_radius=-6, offset=ft.Offset(0, 6),
                             color=f"{SHADOW_INK},0.14")],
        on_click=lambda e: app.go(route))


def _legend() -> ft.Control:
    parts: list[ft.Control] = []
    for k, lbl, ic in progress.STEPS:
        parts.append(ft.Row([icon(ic, 12, MUTED), H(4), T(lbl, 10, 400, MUTED, lh=1.0)], spacing=0, tight=True,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER))
    return ft.Column([
        T(f"Mỗi bức tranh có {len(progress.STEPS)} bước khám phá:", 10.5, 500, MUTED),
        V(6),
        ft.Row(parts, spacing=12, wrap=True, run_spacing=6),
    ], spacing=0, tight=True)


def journey_section(app) -> list[ft.Control]:
    """Các phần của mục "Hành trình qua các chặng" (rải thẳng vào cột nội dung để từng phần hiện dần)."""
    periods = progress.summary(app)
    if not periods:
        return []
    overall = progress.overall(periods)
    cw = app.content_width
    total_steps = sum(per.total for per in periods)
    out: list[ft.Control] = [
        kicker("Hành trình qua các chặng"),
        V(6),
        T("Bạn đã đi được bao xa?", 21, serif=True),
        V(4),
        T("Mỗi chặng Phục Hưng là một phòng tranh. Ngắm, soi chi tiết, trò chuyện và làm quiz để thắp sáng từng phòng.",
          12, 400, MUTED, lh=1.5),
        V(16),
        _hero(app, periods, overall),
    ]
    nxt = _next_step(periods)
    if nxt is not None and total_steps:
        out += [V(12), _next_card(app, nxt, 100 / total_steps)]
    for i, per in enumerate(periods):
        out += [V(14), _period_card(app, i, per, cw)]
    out += [V(12), _legend()]
    return out


def build(app, q) -> ft.View:
    prof = app.profile
    page = app.page

    def stat(n: int, label: str) -> ft.Control:
        return ft.Column([T(str(n), 23, 400, PRIMARY, serif=True, ls=0, lh=1.1), V(2),
                          T(label, 10, 400, MUTED, align=ft.TextAlign.CENTER)],
                         spacing=0, tight=True, expand=True,
                         horizontal_alignment=ft.CrossAxisAlignment.CENTER)

    chats = sum(1 for c in app.state.chats.values() if any(m.role == "user" for m in c.messages))
    # quiz đã làm: theo hành trình đã cất (còn nguyên sau khi tải lại trang), không chỉ trong phiên này
    quizzes = sum(1 for p in progress.ALL_PAINTINGS if "quiz" in progress.steps_done(app, p.id))
    stats = card(ft.Row([stat(len(app.state.saved), "Tranh đã lưu"),
                         ft.Container(width=1, height=36, bgcolor=BORDER),
                         stat(chats, "Cuộc trò chuyện"),
                         ft.Container(width=1, height=36, bgcolor=BORDER),
                         stat(quizzes, "Quiz hoàn thành")],
                        spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                 padding=ft.Padding.symmetric(vertical=16))

    name_box, name_tf = _field("Họ và tên", prof.name if prof.name != "Khách" else "",
                               hint="Tên hiển thị của bạn")
    email_box, email_tf = _field("Email", prof.email, hint="ten@email.com",
                                 keyboard=ft.KeyboardType.EMAIL)
    phone_box, phone_tf = _field("Số điện thoại", prof.phone, hint="+84 9xx xxx 000",
                                 keyboard=ft.KeyboardType.PHONE)
    year_box, year_tf = _field("Năm sinh", prof.birth_year, hint="VD: 2001",
                               keyboard=ft.KeyboardType.NUMBER)
    bio_box, bio_tf = _field("Giới thiệu ngắn", prof.bio, multiline=True,
                             hint="Bạn thích bức tranh hay họa sĩ nào?")

    def save(e=None):
        email = (email_tf.value or "").strip()
        if email and ("@" not in email or "." not in email.split("@")[-1]):
            snack(page, "Email chưa đúng định dạng.")
            return
        year = (year_tf.value or "").strip()
        if year and (not year.isdigit() or not 1900 <= int(year) <= 2026):
            snack(page, "Năm sinh chưa hợp lệ.")
            return
        prof.name = (name_tf.value or "").strip() or "Bạn"
        prof.email, prof.phone = email, (phone_tf.value or "").strip()
        prof.birth_year, prof.bio = year, (bio_tf.value or "").strip()
        page.run_task(app.save_profile)
        snack(page, "Đã lưu thông tin cá nhân.")
        app.rebuild()

    def linked_row(provider: str, first: bool) -> list[ft.Control]:
        label = auth.PROVIDERS[provider].label
        acc = prof.linked.get(provider)
        if acc:
            right: ft.Control = ft.Row([icon("check", 16, GREEN), H(6), T("Đã liên kết", 12, 600, GREEN_INK)],
                                       spacing=0, tight=True)
            sub = acc
        else:
            right = ft.Container(T("Liên kết", 12, 600, PRIMARY), bgcolor=TINT, border_radius=14,
                                 padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                                 on_click=lambda e: app.social_login(provider, link=True))
            sub = "Chưa liên kết"
        row = ft.Container(ft.Row([
            ft.Container(T(label[0], 15, 700, WHITE, lh=1.0), width=32, height=32, border_radius=16,
                         bgcolor="#DB4437",
                         alignment=ft.Alignment.CENTER),
            H(12),
            ft.Column([T(label, 13, 600, INK), V(1), T(sub, 11, 400, MUTED, max_lines=1)],
                      spacing=0, tight=True, expand=True),
            right,
        ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
            padding=ft.Padding.symmetric(vertical=12))
        return ([] if first else [divider()]) + [row]

    provider_text = f"Đăng nhập bằng {PROVIDER_LABEL.get(prof.provider, prof.provider)}"
    content = body([
        V(20),
        ft.Row([
            avatar(prof, 72),
            H(16),
            ft.Column([
                T(prof.name or "Bạn", 23, serif=True),
                V(4),
                T(prof.email or prof.phone or "Chưa có email", 12, 400, MUTED, max_lines=1),
                V(8),
                ft.Container(T(provider_text, 10, 500, PRIMARY, lh=1.2), bgcolor=TINT, border_radius=9,
                             padding=ft.Padding.symmetric(horizontal=8, vertical=3)),
            ], spacing=0, tight=True, expand=True),
        ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        V(22),
        stats,
        V(30),
        *journey_section(app),
        V(30),
        kicker("Thông tin cá nhân"),
        V(14),
        name_box, V(14), email_box, V(14), phone_box, V(14), year_box, V(14), bio_box,
        V(20),
        primary_button("Lưu thay đổi", save),
        V(30),
        kicker("Tài khoản liên kết"),
        V(6),
        card(ft.Column(linked_row("google", True), spacing=0, tight=True),
             padding=ft.Padding.symmetric(horizontal=16)),
        V(16),
        T("Giới thiệu, quyền riêng tư và đăng xuất nằm ở mục Cài đặt.", 11, 400, MUTED,
          align=ft.TextAlign.CENTER),
    ], bottom=28)
    return screen("/profile", content, top=top_bar("Thông tin tài khoản", on_back=app.back_handler),
                  nav=nav_bar(app, NAV_SETTINGS))
