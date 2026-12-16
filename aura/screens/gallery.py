"""Màn Kho tranh và Đã lưu: trưng bày kiểu bảo tàng.

- Tab lọc tối giản (chữ + gạch chân) theo trường phái / chủ đề.
- "Tranh nổi bật": dải tranh treo tường trượt ngang.
- "Phòng trưng bày": lưới hai cột kiểu tường tranh (masonry), mỗi tranh giữ tỉ lệ thật, biển tên gọn,
  dấu trang nổi trên ảnh. Có thể đổi sang Danh sách (hàng gọn: ảnh nhỏ + tên + câu dẫn) để lướt nhanh.
- Chạm vào tranh: khung phóng nhẹ lên rồi mới mở trang tác phẩm (hiệu ứng chạy trên máy người xem).
- Phòng trưng bày chia trang, mỗi trang PAGE_SIZE bức; thanh số trang ở cuối (‹ 1 2 3 … ›), đổi trang thì dựng
  lại lưới của trang đó và cuộn về đầu Phòng trưng bày. Lọc và tìm chạy qua aura/catalog.py (SQL khi có
  catalog.db), về lại trang 1.
Không dùng làm mờ nền hay hiệu ứng chạy liên tục: chỉ khung, viền và một lớp bóng tĩnh.
"""
from __future__ import annotations

import asyncio

import flet as ft

from ..data import CATALOG, FILTERS, PAINTINGS, Painting
from ..theme import (BORDER, GLASS_EDGE, GLASS_STRONG, INK, MAT_BG, MUTED, PRIMARY, RICH_MOTION, SHADOW_INK,
                     SURFACE, TINT)
from ..ui import (H, title_lines, NAV_GALLERY, T, V, body, cropped_image, hero_tag, icon, kicker, nav_bar, prepare_items,
                  primary_button, push, run_entrance, screen, surface_field, top_bar)

FRAME_WOOD = "#6B4F3A"          # nẹp khung tranh: nâu gỗ ấm (cùng họ màu nâu của AURA)
WALL_SHADOW = [ft.BoxShadow(blur_radius=18, spread_radius=-6, offset=ft.Offset(0, 10),
                            color=f"{SHADOW_INK},0.24")]
FEATURED_W = 196
FEATURED_H = 236
TILE_SHADOW = [ft.BoxShadow(blur_radius=14, spread_radius=-6, offset=ft.Offset(0, 6),
                            color=f"{SHADOW_INK},0.16")]


def bookmark_icon(on: bool, size: float = 20, off_color: str = MUTED) -> ft.Control:
    """Đã lưu: dấu trang tô kín màu thương hiệu; chưa lưu: chỉ viền."""
    return icon("bookmark-filled" if on else "bookmark", size, PRIMARY if on else off_color)


def _bookmark(app, p: Painting, on_change=None) -> ft.Control:
    ic = ft.Container(bookmark_icon(p.id in app.state.saved), padding=6,
                      tooltip="Lưu / bỏ lưu tác phẩm")

    def toggle(e):
        on = app.toggle_saved(p.id)
        ic.content = bookmark_icon(on)
        if on_change is not None:          # vd đang ở phần Đã lưu: bỏ lưu thì tranh rời khỏi danh sách
            on_change()
        else:
            ic.update()
            _saved_count_changed(app)
    ic.on_click = toggle
    return ic


def _saved_count_changed(app) -> None:
    """Vừa lưu / bỏ lưu ở phần Bộ sưu tập: cập nhật số trên nút "Đã lưu · N" của Kho tranh đang mở."""
    cb = getattr(app, "gallery_saved_changed", None)
    if cb is not None:
        try:
            cb()
        except Exception:                  # Kho tranh đó đã bị thay bằng màn khác
            pass


def framed(p: Painting, max_w: float, max_h: float, mat: float = 10) -> ft.Container:
    """Tranh trong khung: nẹp gỗ mảnh + lớp giấy bồi + bóng tĩnh như tranh treo tường. Giữ đúng tỉ lệ ảnh."""
    inner_w = max_w - 2 * (mat + 3)
    inner_h = max_h - 2 * (mat + 3)
    w = min(inner_w, inner_h * p.aspect)
    h = w / p.aspect
    img = ft.Image(src=p.card or p.image, width=w, height=h, fit=ft.BoxFit.COVER,
                   filter_quality=ft.FilterQuality.MEDIUM)
    return ft.Container(
        ft.Container(img, padding=mat, bgcolor=MAT_BG),
        border=ft.Border.all(3, FRAME_WOOD), shadow=WALL_SHADOW, bgcolor=MAT_BG)


OPEN_MS = 120                    # khung tranh phóng nhẹ khi chạm (Flutter tự vẽ)
GRID_GAP = 14                    # khe giữa hai cột / hai thẻ
TILE_MIN_ASPECT = 0.62           # tranh quá cao (vd Léal Souvenir) được cắt bớt cho lưới không lệch
LIST_THUMB = (64, 84)            # ảnh nhỏ ở chế độ Danh sách
# Mỗi thẻ tranh là ~13 thành phần giao diện; Flet tốn ~0,5 ms CPU / thành phần để đóng gói gửi xuống trình duyệt,
# máy chủ miễn phí (0,1 CPU) chậm gấp ~10 lần. 48 + 48 thẻ = mở Kho tranh mất 2-4 giây trên điện thoại (đo 12/2026),
# nên mỗi lần chỉ dựng một trang.
PAGE_SIZE = 10                   # số tranh mỗi trang ở Phòng trưng bày (điện thoại 2 cột: 5 hàng)
FEATURED_MAX = 8                 # "Tranh nổi bật": hàng trượt ngang, mỗi lần chỉ thấy 1-2 thẻ
WALL_KEY = "gallery-wall"        # mốc cuộn: đầu Phòng trưng bày (đổi trang thì cuộn về đây)


def _page_numbers(cur: int, n: int) -> list[int | None]:
    """Các số trang hiện trên thanh chia trang; None = dấu "…". Ít trang thì hiện hết, nhiều trang thì giữ trang
    đầu, trang cuối và hai trang quanh trang đang xem (1 … 4 5 6 … 20)."""
    if n <= 7:
        return list(range(1, n + 1))
    keep = sorted({1, n, cur - 1, cur, cur + 1} & set(range(1, n + 1)))
    out: list[int | None] = []
    for k in keep:
        if out and k - out[-1] > 1:
            out.append(None)
        out.append(k)
    return out


def _pager(cur: int, n: int, on_go) -> ft.Control:
    """Thanh chia trang: nút ‹ ›, các số trang (trang đang xem tô đỏ rượu), dòng "Trang 2 / 5" bên dưới."""
    def arrow(to: int, enabled: bool) -> ft.Control:
        chev = icon("chevron-right", 16, PRIMARY if enabled else BORDER)
        return ft.Container(chev if to > cur else ft.Container(chev, rotate=ft.Rotate(3.14159)),
                            width=36, height=36, border_radius=18,
                            alignment=ft.Alignment.CENTER, bgcolor=SURFACE, border=ft.Border.all(1, BORDER),
                            ink=enabled, on_click=(lambda e: on_go(to)) if enabled else None,
                            tooltip="Trang trước" if to < cur else "Trang sau")

    def num(k: int | None) -> ft.Control:
        if k is None:
            return ft.Container(T("…", 13, 500, MUTED), width=20, alignment=ft.Alignment.CENTER)
        on = k == cur
        return ft.Container(T(str(k), 13, 600 if on else 500, "#FFFFFF" if on else INK), width=36, height=36,
                            border_radius=18, alignment=ft.Alignment.CENTER, ink=not on,
                            bgcolor=PRIMARY if on else None, on_click=None if on else (lambda e, k=k: on_go(k)))

    return ft.Column([
        ft.Row([arrow(cur - 1, cur > 1), H(6), *[num(k) for k in _page_numbers(cur, n)], H(6),
                arrow(cur + 1, cur < n)],
               spacing=2, alignment=ft.MainAxisAlignment.CENTER, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        V(8),
        T(f"Trang {cur} / {n}", 11, 400, MUTED, align=ft.TextAlign.CENTER),
    ], spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER)


async def _open(app, holder: ft.Container, route: str) -> None:
    """Phóng nhẹ thẻ tranh rồi mở trang tác phẩm. Chờ rất ngắn để người dùng thấy phản hồi nhưng không trễ."""
    app.hero_src = "wall"                  # ảnh ở lưới / danh sách "bay" sang trang tranh (ui.hero_tag)
    holder.scale = 1.03
    try:
        holder.update()
    except Exception:
        pass
    await asyncio.sleep(OPEN_MS / 1000 * 0.75)
    holder.scale = 1                       # trở về cỡ cũ khi quay lại Kho tranh
    app.go(route)


def _hover(holder: ft.Container, lift: float = 1.02):
    """Rê chuột trên máy tính: thẻ nhích lên một chút (hiệu ứng chạy hoàn toàn phía trình duyệt)."""
    def on_hover(e):
        on = e.data in (True, "true")
        holder.scale = lift if on else 1
        try:
            holder.update()
        except Exception:
            pass
    return on_hover


def _zoomable(app, content: ft.Control, p: Painting, *, hover: bool = False) -> ft.Container:
    holder = ft.Container(content, scale=1, animate_scale=ft.Animation(OPEN_MS, ft.AnimationCurve.EASE_OUT))
    holder.on_click = lambda e: app.page.run_task(_open, app, holder, f"/painting/{p.id}")
    if hover:
        holder.on_hover = _hover(holder)
    return holder


def featured_card(app, p: Painting) -> ft.Control:
    """Tranh nổi bật: treo trên "bức tường" kem, biển tên ngắn bên dưới."""
    frame = _zoomable(app, ft.Container(framed(p, FEATURED_W, FEATURED_H), alignment=ft.Alignment.BOTTOM_CENTER,
                                        height=FEATURED_H), p, hover=True)
    return ft.Container(ft.Column([
        frame,
        V(12),
        *title_lines(p, 16, ls=0, max_lines=2, align=ft.TextAlign.CENTER),
        V(4),
        T(f"{p.artist} · {p.year}", 11, 400, MUTED, max_lines=1, align=ft.TextAlign.CENTER),
    ], spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER), width=FEATURED_W)


def _tile_bookmark(app, p: Painting, on_change=None) -> ft.Control:
    """Dấu trang nổi ở góc ảnh: nền kính tròn để luôn đọc được trên mọi màu tranh."""
    ic = ft.Container(bookmark_icon(p.id in app.state.saved, 16, INK), width=30, height=30, border_radius=15,
                      bgcolor=GLASS_STRONG, border=ft.Border.all(1, GLASS_EDGE), alignment=ft.Alignment.CENTER,
                      right=7, top=7, tooltip="Lưu / bỏ lưu tác phẩm")

    def toggle(e):
        on = app.toggle_saved(p.id)
        ic.content = bookmark_icon(on, 16, INK)
        if on_change is not None:
            on_change()
        else:
            ic.update()
            _saved_count_changed(app)
    ic.on_click = toggle
    return ic


def _tile_h(p: Painting, w: float) -> float:
    return w / max(p.aspect, TILE_MIN_ASPECT)


def tile(app, p: Painting, w: float, on_change=None) -> ft.Control:
    """Một thẻ trong lưới phòng trưng bày: ảnh đúng tỉ lệ (tranh quá cao cắt nhẹ phần dưới), dấu trang nổi,
    biển tên gọn bên dưới. Cả thẻ bấm được."""
    img_h = _tile_h(p, w)

    image = ft.Hero(tag=hero_tag(p), content=cropped_image(p.card or p.image, p.aspect, w, img_h, radius=0,
                                                           center_y=True, overlays=[_tile_bookmark(app, p, on_change)]))
    group = p.filters[0].upper() if p.filters else ""
    label = ft.Container(ft.Column([
        kicker(group, 8.5, 0.9) if group else V(0),
        V(4) if group else V(0),
        *title_lines(p, 15, max_lines=2, lh=1.25),
        V(4),
        T(f"{p.artist} · {p.year}", 10.5, 400, MUTED, max_lines=1),
    ], spacing=0, tight=True), padding=ft.Padding.only(left=11, right=10, top=10, bottom=12))
    card = ft.Container(ft.Column([image, label], spacing=0, tight=True), width=w,
                        bgcolor=SURFACE, border=ft.Border.all(1, BORDER), border_radius=10,
                        clip_behavior=ft.ClipBehavior.ANTI_ALIAS, shadow=TILE_SHADOW)
    return _zoomable(app, card, p, hover=True)


class _Wall:
    """Lưới (masonry) hoặc danh sách tranh có thể NỐI THÊM: add() đặt tiếp tranh mới vào đúng chỗ như khi dựng
    cả danh sách một lần, nên trang sau nối vào không làm xê dịch tranh đã hiện.

    Lưới hai cột kiểu "tường tranh": mỗi tranh giữ tỉ lệ thật, thẻ mới luôn vào cột đang thấp hơn nên hai cột cao
    gần bằng nhau. Xem được 4–6 tranh trên một màn thay vì 1."""

    def __init__(self, app, width: float, mode: str = "grid", on_change=None):
        self.app, self.mode, self.on_change = app, mode, on_change
        self.n = 0
        self.items: list[ft.Control] = []      # các thẻ theo thứ tự đặt vào (để cho hiện dần khi đổi trang)
        if mode == "grid":
            cols_n = 2 if width < 640 else 3
            self.w = (width - GRID_GAP * (cols_n - 1)) / cols_n
            self.heights = [0.0] * cols_n
            self.cols = [ft.Column([], spacing=0, tight=True, width=self.w) for _ in range(cols_n)]
            self.control: ft.Control = ft.Row(self.cols, spacing=GRID_GAP,
                                              vertical_alignment=ft.CrossAxisAlignment.START)
        else:
            self.control = ft.Column([], spacing=0, tight=True)

    def add(self, items: list[Painting]) -> None:
        for p in items:
            if self.mode == "grid":
                k = self.heights.index(min(self.heights))
                col = self.cols[k].controls
                if col:
                    col.append(V(GRID_GAP))
                t = tile(self.app, p, self.w, self.on_change)
                col.append(t)
                self.items.append(t)
                self.heights[k] += _tile_h(p, self.w) + 78 + GRID_GAP
            else:
                if self.n:
                    self.control.controls.append(V(10))
                r = list_row(self.app, p, self.on_change)
                self.control.controls.append(r)
                self.items.append(r)
            self.n += 1


def tile_grid(app, items: list[Painting], width: float, on_change=None) -> ft.Control:
    wall = _Wall(app, width, "grid", on_change)
    wall.add(items)
    return wall.control


def list_row(app, p: Painting, on_change=None) -> ft.Control:
    """Chế độ Danh sách: một hàng gọn (ảnh nhỏ + tên + họa sĩ + câu dẫn) để lướt nhanh."""
    tw, th = LIST_THUMB
    thumb = ft.Hero(tag=hero_tag(p), content=cropped_image(p.card or p.image, p.aspect, tw, th, radius=4,
                                                           center_y=True))
    row = ft.Container(ft.Row([
        thumb, H(13),
        ft.Column([
            *title_lines(p, 15, max_lines=1),
            V(3),
            T(f"{p.artist} · {p.year}", 11, 400, MUTED, max_lines=1),
            V(5),
            T(p.teaser, 11.5, 400, INK, italic=True, max_lines=2, lh=1.4),
        ], spacing=0, tight=True, expand=True),
        _bookmark(app, p, on_change),
    ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        padding=ft.Padding.only(left=8, right=4, top=8, bottom=8), border_radius=10,
        bgcolor=SURFACE, border=ft.Border.all(1, BORDER))
    return _zoomable(app, row, p, hover=RICH_MOTION)


def painting_list(app, items: list[Painting], width: float, mode: str = "grid", on_change=None) -> ft.Control:
    wall = _Wall(app, width, mode, on_change)
    wall.add(items)
    return wall.control


def exhibit_list(app, items: list[Painting], width: float, on_change=None) -> ft.Control:
    """Giữ tên cũ cho chỗ khác còn gọi: nay là lưới thẻ."""
    return tile_grid(app, items, width, on_change)


def _view_toggle(mode: str, on_select) -> ft.Control:
    """Hai nút nhỏ Lưới | Danh sách cạnh số tác phẩm."""
    def part(key: str, ic: str, tip: str) -> ft.Control:
        on = key == mode
        return ft.Container(icon(ic, 15, PRIMARY if on else MUTED), width=32, height=28, border_radius=14,
                            bgcolor=SURFACE if on else None, alignment=ft.Alignment.CENTER, tooltip=tip,
                            border=ft.Border.all(1, BORDER) if on else None,
                            on_click=lambda e: on_select(key))
    return ft.Container(ft.Row([part("grid", "layout-grid", "Xem dạng lưới"),
                                part("list", "list", "Xem dạng danh sách")], spacing=2, tight=True),
                        padding=2, border_radius=16, bgcolor=TINT)


def _segment(tab: str, n_saved: int, on_select) -> ft.Control:
    """Công tắc hai phần ở đầu Kho tranh: Bộ sưu tập | Đã lưu (kèm số tranh đã lưu)."""
    def part(key: str, text: str, ic: str) -> ft.Control:
        on = key == tab
        return ft.Container(ft.Row([icon(ic, 15, PRIMARY if on else MUTED), H(7),
                                    T(text, 13, 600 if on else 500, INK if on else MUTED, no_wrap=True)],
                                   spacing=0, tight=True, alignment=ft.MainAxisAlignment.CENTER),
                            expand=True, height=38, border_radius=19, alignment=ft.Alignment.CENTER,
                            bgcolor=SURFACE if on else None,
                            border=ft.Border.all(1, BORDER) if on else None,
                            on_click=lambda e: on_select(key))
    return ft.Container(ft.Row([part("all", "Bộ sưu tập", "image"),
                                part("saved", f"Đã lưu · {n_saved}", "bookmark")], spacing=4),
                        padding=4, border_radius=23, bgcolor=TINT)


def _saved_empty(app, on_browse) -> ft.Control:
    return ft.Container(ft.Column([
        icon("bookmark", 32, MUTED), V(12),
        T("Chưa có tranh nào được lưu.", 14, 600, INK), V(6),
        T("Chạm biểu tượng dấu trang trên một bức tranh để lưu lại và xem sau.", 13, 400, MUTED,
          align=ft.TextAlign.CENTER),
        V(20), primary_button("Xem bộ sưu tập", lambda e: on_browse(), pill=True, height=44),
    ], spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        padding=ft.Padding.symmetric(vertical=40, horizontal=12),
        bgcolor=SURFACE, border=ft.Border.all(1, BORDER), border_radius=8)


def _tabs(selected: str, on_select) -> ft.Row:
    """Tab lọc tối giản: chữ, gạch chân đỏ rượu dưới tab đang chọn."""
    tabs = []
    for f in FILTERS:
        on = f == selected
        tabs.append(ft.Container(
            T(f, 13, 600 if on else 500, INK if on else MUTED, no_wrap=True),
            padding=ft.Padding.only(bottom=7, top=4),
            border=ft.Border.only(bottom=ft.BorderSide(2, PRIMARY if on else "#00000000")),
            on_click=lambda e, f=f: on_select(f)))
    return ft.Row(tabs, spacing=22, scroll=ft.ScrollMode.AUTO)


def build(app, q, tab: str | None = None) -> ft.View:
    """Kho tranh gồm hai phần: Bộ sưu tập (mọi tác phẩm, có tìm kiếm và tab lọc) và Đã lưu (tranh đã bấm dấu
    trang). Đổi phần ngay trên màn, không mở màn mới; /saved mở thẳng phần Đã lưu."""
    tab = tab or ("saved" if q.get("tab") == "saved" else app.state.gallery_tab)
    app.state.gallery_tab = tab
    state = {"filter": q.get("filter", "Tất cả"), "query": "", "tab": tab,
             "mode": app.state.gallery_mode, "page": max(1, getattr(app.state, "gallery_page", 1)), "total": 0}
    cw = app.content_width
    tabs_holder = ft.Container()
    featured_row = ft.Row(spacing=0, scroll=ft.ScrollMode.AUTO,
                          vertical_alignment=ft.CrossAxisAlignment.START)
    featured_row.data = "bleed"
    featured_box = ft.Column(spacing=0, tight=True)
    # Đổi tab lọc / gõ tìm: danh sách cũ mờ đi, danh sách mới hiện lên (Flutter tự chạy, không tốn máy chủ)
    list_holder = ft.AnimatedSwitcher(ft.Container(), duration=220, reverse_duration=120,
                                      switch_in_curve=ft.AnimationCurve.EASE_OUT,
                                      switch_out_curve=ft.AnimationCurve.EASE_IN,
                                      transition=ft.AnimatedSwitcherTransition.FADE)
    toggle_holder = ft.Container()
    count = T("", 11, 400, MUTED)
    empty = T("", 13, 400, MUTED)
    seg_holder = ft.Container()
    saved_box = ft.Container()
    head_kicker = kicker("", ls=1.2)
    head_title = T("", 26, serif=True)
    head_sub = T("", 13, 400, MUTED)

    def pages() -> int:
        return max(1, -(-state["total"] // PAGE_SIZE))

    def go_page(k: int) -> None:
        """Sang trang k của Phòng trưng bày: dựng lưới trang đó rồi cuộn về đầu Phòng trưng bày."""
        k = max(1, min(pages(), k))
        if k == state["page"]:
            return
        state["page"] = app.state.gallery_page = k
        enter = render_wall(animate=True)
        push(app, list_holder, pager_box, count)
        if enter:                          # chạy trên máy: thẻ của trang mới hiện dần lần lượt
            app.page.run_task(run_entrance, enter)

        async def to_top():
            try:
                await content.scroll_to(scroll_key=WALL_KEY, duration=300, curve=ft.AnimationCurve.EASE_OUT_CUBIC)
            except Exception:              # màn đã đóng
                pass
        app.page.run_task(to_top)

    def render_wall(animate: bool = False) -> list:
        """Dựng lưới / danh sách của trang đang chọn + thanh chia trang (chỉ hiện khi có hơn một trang).
        animate: đặt các thẻ ở trạng thái chờ hiện dần; trả về danh sách thẻ đó cho run_entrance."""
        page = CATALOG.list_paintings(state["filter"], state["query"], (state["page"] - 1) * PAGE_SIZE, PAGE_SIZE)
        state["total"] = page.total
        if not page.items and state["page"] > 1:   # kho vừa đổi / trang nhớ từ lần trước không còn: về trang 1
            state["page"] = app.state.gallery_page = 1
            page = CATALOG.list_paintings(state["filter"], state["query"], 0, PAGE_SIZE)
        wall = _Wall(app, cw, state["mode"])
        wall.add(page.items)
        list_holder.content = ft.Container(wall.control, key=f"p{state['page']}-{state['mode']}")
        n = pages()
        pager_box.visible = n > 1
        pager_box.content = _pager(state["page"], n, go_page) if n > 1 else None
        count.value = f"{page.total} tác phẩm" + (f" · trang {state['page']}/{n}" if n > 1 else "")
        empty.value = "" if page.total else "Không tìm thấy tranh phù hợp. Thử từ khoá hoặc tab khác nhé."
        return prepare_items(wall.items, PAGE_SIZE) if animate else []

    def render_saved() -> None:
        items = [PAINTINGS[i] for i in PAINTINGS if i in app.state.saved]
        saved_box.content = (painting_list(app, items, cw, state["mode"], on_change=lambda: refresh()) if items
                             else _saved_empty(app, lambda: switch("all")))

    def refresh(update: bool = True, animate: bool = False):
        enter: list = []
        is_all = state["tab"] == "all"
        n = len(app.state.saved)
        seg_holder.content = _segment(state["tab"], n, switch)
        head_kicker.value = ("Phòng trưng bày AURA" if is_all else "Đã lưu").upper()
        head_title.value = "Dừng lại trước một bức tranh." if is_all else "Những bức tranh bạn muốn quay lại."
        head_sub.value = ("Những góc nhìn Phục Hưng, từ quen thuộc đến ít được biết." if is_all
                          else (f"{n} tác phẩm đã lưu" if n else "Lưu một bức tranh để xem lại sau."))
        all_head.visible = all_list.visible = is_all
        saved_box.visible = not is_all
        if is_all:
            enter = render_wall(animate=animate and update)
            tabs_holder.content = _tabs(state["filter"], select)
            show_feats = state["filter"] == "Tất cả" and not state["query"]
            feats = CATALOG.list_paintings(None, "", 0, FEATURED_MAX).items if show_feats else []
            if show_feats:
                cards: list[ft.Control] = [H(24)]
                for p in feats:
                    cards += [featured_card(app, p), H(18)]
                featured_row.controls = cards
            featured_box.visible = bool(feats)
            toggle_holder.content = _view_toggle(state["mode"], set_mode)
        else:
            featured_box.visible = False
            render_saved()
        if update:                         # gõ tìm / đổi tab: chỉ gửi phần thân Kho tranh, không diff cả trang
            push(app, seg_holder, head_kicker, head_title, head_sub, all_head, featured_box, all_list, saved_box)
            if enter:                      # đổi tab lọc / kiểu xem: thẻ hiện dần lần lượt (không áp dụng khi gõ tìm)
                app.page.run_task(run_entrance, enter)

    def switch(t: str):
        state["tab"] = app.state.gallery_tab = t
        refresh()

    def saved_changed():
        seg_holder.content = _segment(state["tab"], len(app.state.saved), switch)
        push(app, seg_holder)
    app.gallery_saved_changed = saved_changed

    def set_mode(m: str):
        if m == state["mode"]:
            return
        state["mode"] = app.state.gallery_mode = m     # nhớ lựa chọn khi quay lại Kho tranh
        refresh(animate=True)

    def select(f: str):
        state["filter"] = f
        state["page"] = app.state.gallery_page = 1
        refresh(animate=True)

    def on_search(e):
        state["query"] = e.control.value or ""
        state["page"] = app.state.gallery_page = 1
        refresh()

    search = ft.Container(ft.Row([
        icon("search", 20, MUTED), H(14),
        ft.TextField(hint_text="Tìm tên tranh, họa sĩ…", on_change=on_search, expand=True,
                     text_style=ft.TextStyle(size=13, color=INK, font_family="Inter", letter_spacing=0),
                     hint_style=ft.TextStyle(size=13, color=MUTED, font_family="Inter", letter_spacing=0),
                     **surface_field()),
    ], spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        height=46, bgcolor=GLASS_STRONG, border=ft.Border.all(1, GLASS_EDGE), border_radius=23,
        padding=ft.Padding.only(left=19, right=16))

    featured_box.controls = [
        ft.Container(T("Tranh nổi bật", 21, serif=True), padding=ft.Padding.symmetric(horizontal=24)),
        V(14),
        ft.Container(featured_row, data="bleed"),
        V(28),
    ]
    featured_box.data = "bleed"            # hàng tranh trượt ngang tràn hết chiều ngang màn hình
    all_head = ft.Column([search, V(14), tabs_holder, V(22)], spacing=0, tight=True,
                         horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    # Thanh chia trang cuối Phòng trưng bày: chỉ hiện khi kho (sau lọc / tìm) có hơn PAGE_SIZE bức
    pager_box = ft.Container(padding=ft.Padding.only(top=22), visible=False)
    all_list = ft.Column([
        ft.Row([ft.Column([T("Phòng trưng bày", 21, serif=True), V(2), count], spacing=0, tight=True, expand=True),
                toggle_holder], vertical_alignment=ft.CrossAxisAlignment.CENTER, key=ft.ScrollKey(WALL_KEY)),
        V(16),
        list_holder,
        pager_box,
        empty,
        V(24),
        T("Ảnh: Wikimedia Commons (tranh thuộc phạm vi công cộng)", 11, 400, MUTED),
    ], spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    refresh(update=False)
    content = body([
        V(16),
        head_kicker,
        V(6),
        head_title,
        V(6),
        head_sub,
        V(16),
        seg_holder,
        V(16),
        all_head,
        featured_box,
        all_list,
        saved_box,
    ], bottom=25)
    route = "/saved" if tab == "saved" else "/gallery"
    return screen(route, content, top=top_bar("Kho tranh", on_back=app.back_handler, trailing="bookmark",
                                               on_trailing=lambda e: switch("saved")),
                  nav=nav_bar(app, NAV_GALLERY, hint=True))


def saved(app, q) -> ft.View:
    """/saved (vd từ Cài đặt › Đã lưu): Kho tranh mở sẵn phần Đã lưu."""
    return build(app, q, tab="saved")
