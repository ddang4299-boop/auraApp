"""Khung quét tranh có camera trực tiếp cho app chạy trên máy tính (`flet run main.py`).

Bản web đã có khung quét riêng chạy trong trình duyệt (assets/aura-scan.js). Cửa sổ máy tính thì Flet chỉ có
hộp chọn tệp, nên tệp này tự mở webcam bằng OpenCV (đã có sẵn cho phần nhận diện) và vẽ khung quét giống
bản web: hình camera trực tiếp, khung ngắm, nút chụp, nút Thư viện ảnh, nút X.

- Chụp: lấy khung hình mới nhất (không lật gương), thu nhỏ cạnh dài 1280px, rồi đưa vào đúng luồng Scan
  như ảnh chọn từ máy (screens/scan.on_photo).
- Thư viện: mở hộp chọn ảnh của hệ điều hành; chọn xong cũng vào on_photo.
- Không mở được camera (máy không có, đang bị ứng dụng khác dùng, Windows chặn quyền): báo rõ và mời
  chọn ảnh có sẵn.
- Camera chỉ bật khi khung đang mở; chụp xong / đóng khung / đóng cửa sổ là tắt ngay.
AURA_NO_CAMERA=1: bỏ khung này, bấm Scan mở thẳng hộp chọn ảnh như trước.
"""
from __future__ import annotations

import asyncio
import os
import sys
import time
from types import SimpleNamespace

import flet as ft

from .theme import GOLD, INK, MUTED, PRIMARY, SURFACE, TINT, WHITE
from .ui import H, T, V, icon

CAM_BG = "#0E0B0A"
PREVIEW_W = 960          # cạnh ngang hình xem trước gửi lên cửa sổ (chỉ để ngắm)
PREVIEW_Q = 85           # chất lượng JPEG hình xem trước
PREVIEW_FPS = 20
SHOT_MAX = 1600          # cạnh dài ảnh chụp (webcam laptop thường 1280px: gửi nguyên, không thu nhỏ)
OPEN_TIMEOUT = 8.0       # mở camera quá ngần này giây thì báo lỗi
TIPS = ["Đưa bức tranh vào trong khung", "Chụp một phần thật rõ cũng được",
        "Giữ máy thật chắc khi bấm chụp", "Tắt đèn flash để mặt kính không bị lóa"]


def enabled(page: ft.Page) -> bool:
    """Dùng khung camera của máy tính? Chỉ cửa sổ Windows/macOS/Linux (không phải bản web, không phải điện thoại)."""
    if page.web or os.environ.get("AURA_NO_CAMERA"):
        return False
    if page.platform not in (ft.PagePlatform.WINDOWS, ft.PagePlatform.MACOS, ft.PagePlatform.LINUX):
        return False
    import importlib.util
    return importlib.util.find_spec("cv2") is not None      # không nạp OpenCV lúc mở app


def _open_capture():
    """Mở webcam đầu tiên (chạy trong luồng phụ: mất khoảng 1 giây). Không mở được -> None."""
    import cv2
    apis = [cv2.CAP_DSHOW, cv2.CAP_MSMF] if sys.platform == "win32" else [cv2.CAP_ANY]
    for api in apis:
        cap = cv2.VideoCapture(0, api)
        if cap.isOpened():
            cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))   # nhiều webcam nét hơn ở MJPG
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)                         # xin cao nhất, máy tự hạ
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)
            ok, _ = cap.read()
            if ok:
                return cap
        cap.release()
    return None


def _encode(frame, max_side: int, quality: int, mirror: bool = False) -> bytes:
    import cv2
    h, w = frame.shape[:2]
    k = min(1.0, max_side / max(w, h))
    if k < 1:
        frame = cv2.resize(frame, (round(w * k), round(h * k)), interpolation=cv2.INTER_AREA)
    if mirror:
        frame = cv2.flip(frame, 1)
    ok, buf = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, quality])
    return buf.tobytes() if ok else b""


class DeskCamera:
    """Một khung quét đang mở (mỗi lần bấm Scan tạo một cái)."""

    def __init__(self, app) -> None:
        self.app = app
        self.page: ft.Page = app.page
        self.cap = None
        self.frame = None              # khung hình gốc mới nhất (để chụp)
        self.alive = True
        self.busy = False              # đang chụp / đang chọn ảnh: bỏ qua bấm thêm
        # Hiện TRỌN khung hình camera (không cắt, không phóng to): webcam nằm ngang mà cửa sổ dựng đứng, cắt
        # cho đầy màn thì chỉ còn một dải giữa bị phóng ~2 lần, rất mờ. Thấy gì thì chụp nấy.
        self.preview = ft.Image(src=b"", fit=ft.BoxFit.CONTAIN, gapless_playback=True, border_radius=14)
        self.view_box = ft.Stack([self.preview], width=360, height=203)
        self.video = ft.Column([self.view_box, V(18), None], spacing=0, tight=True,
                               horizontal_alignment=ft.CrossAxisAlignment.CENTER, visible=False)
        self.status = T("Đang mở camera…", 14, 600, WHITE)
        self.status_chip = ft.Container(
            ft.Row([ft.ProgressRing(width=16, height=16, stroke_width=2, color=WHITE), H(10), self.status],
                   spacing=0, tight=True, vertical_alignment=ft.CrossAxisAlignment.CENTER),
            padding=ft.Padding.symmetric(horizontal=18, vertical=12), border_radius=999,
            bgcolor="#140F0D,0.66")
        self.hint = T(TIPS[0], 15, 500, WHITE, align=ft.TextAlign.CENTER)
        self.shutter = ft.Container(
            ft.Container(width=60, height=60, border_radius=30, bgcolor=WHITE),
            width=80, height=80, border_radius=40, border=ft.Border.all(4, WHITE), bgcolor="#FFFFFF,0.08",
            alignment=ft.Alignment.CENTER, ink=True, on_click=self._shoot, tooltip="Chụp ảnh (phím Space)",
            opacity=0.35, disabled=True)
        self.err_title = T("", 20, 500, INK, serif=True, align=ft.TextAlign.CENTER)
        self.err_text = T("", 14.5, 400, MUTED, align=ft.TextAlign.CENTER, lh=1.45)
        self.err_card = self._error_card()
        self.live_parts = self._live_parts()
        # Thứ tự lớp quan trọng: lớp phủ kín màn (chữ "Đang mở camera…", thẻ lỗi) nằm DƯỚI các nút, nếu
        # không chúng chặn mất cú bấm vào nút chụp / Thư viện.
        self.err_layer = ft.Container(self.err_card, left=0, right=0, top=0, bottom=0,
                                      alignment=ft.Alignment.CENTER, visible=False)
        self.root = ft.Container(
            ft.Stack([
                ft.Container(self.status_chip, left=0, right=0, top=0, bottom=0, alignment=ft.Alignment.CENTER),
                self.err_layer,
                *self.live_parts,
                self._top_bar(),
            ], expand=True),
            bgcolor=CAM_BG, left=0, top=0, right=0, bottom=0)
        self._old_key = None

    # ---- giao diện -----------------------------------------------------------------------------------
    def _top_bar(self) -> ft.Control:
        close = ft.Container(icon("x", 22, WHITE), width=44, height=44, border_radius=22, bgcolor="#140F0D,0.5",
                             alignment=ft.Alignment.CENTER, ink=True, on_click=lambda e: self.close(),
                             tooltip="Đóng (Esc)")
        return ft.Container(
            ft.Row([close, ft.Container(T("Quét tranh", 16, 600, WHITE), expand=True, alignment=ft.Alignment.CENTER),
                    ft.Container(width=44)], spacing=0),
            left=0, right=0, top=0, padding=ft.Padding.only(left=16, right=16, top=14))

    def _gallery_button(self, label: str = "Thư viện") -> ft.Control:
        return ft.Container(
            ft.Column([ft.Container(icon("image", 24, WHITE), width=54, height=54, border_radius=17,
                                    bgcolor="#FFFFFF,0.16", border=ft.Border.all(1, "#FFFFFF,0.3"),
                                    alignment=ft.Alignment.CENTER),
                       V(6), T(label, 12.5, 500, WHITE)],
                      spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            ink=True, border_radius=12, on_click=self._pick, tooltip="Chọn ảnh có sẵn trong máy")

    def _live_parts(self) -> list[ft.Control]:
        from .screens.scan import _corners
        self.corners = ft.Stack(_corners(arm=34, th=4, color=GOLD), width=360, height=203, left=0, top=0)
        self.view_box.controls.append(self.corners)
        self.video.controls[2] = self.hint
        bottom = ft.Row([ft.Container(self._gallery_button(), expand=True, alignment=ft.Alignment.CENTER_LEFT),
                         self.shutter, ft.Container(expand=True)],
                        spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER)
        return [
            ft.Container(self.video, left=0, right=0, top=70, bottom=150, alignment=ft.Alignment.CENTER),
            ft.Container(bottom, left=28, right=28, bottom=30),
        ]

    def _error_card(self) -> ft.Control:
        pick = ft.Container(
            ft.Row([icon("image", 20, WHITE), H(10), T("Chọn ảnh có sẵn", 15.5, 600, WHITE)], spacing=0,
                   alignment=ft.MainAxisAlignment.CENTER, vertical_alignment=ft.CrossAxisAlignment.CENTER),
            height=52, border_radius=26, bgcolor=PRIMARY, ink=True, on_click=self._pick)
        again = ft.TextButton("Thử mở lại camera", on_click=lambda e: self._restart(),
                              style=ft.ButtonStyle(color=MUTED))
        return ft.Container(
            ft.Column([ft.Row([ft.Container(icon("camera", 26, PRIMARY), width=52, height=52, border_radius=26,
                                            bgcolor=TINT, alignment=ft.Alignment.CENTER)],
                              alignment=ft.MainAxisAlignment.CENTER),
                       V(12), self.err_title, V(6), self.err_text, V(18), pick, V(4), again],
                      spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
            width=340, padding=ft.Padding.only(left=20, right=20, top=24, bottom=12), border_radius=22,
            bgcolor=SURFACE)

    # ---- mở / đóng ------------------------------------------------------------------------------------
    def show(self) -> None:
        self.page.overlay.append(self.root)
        self._old_key = self.page.on_keyboard_event
        self.page.on_keyboard_event = self._on_key
        self.page.update()
        self.page.run_task(self._run)
        self.page.run_task(self._tips)

    def close(self) -> None:
        if not self.alive:
            return
        self.alive = False
        self._release()
        if self.page.on_keyboard_event == self._on_key:
            self.page.on_keyboard_event = self._old_key
        try:
            self.page.overlay.remove(self.root)
        except ValueError:
            pass
        try:
            self.page.update()
        except Exception:
            pass
        if getattr(self.app, "_desk_cam", None) is self:
            self.app._desk_cam = None

    def _release(self) -> None:
        cap, self.cap = self.cap, None
        if cap is not None:
            try:
                cap.release()
            except Exception:
                pass

    def _on_key(self, e: ft.KeyboardEvent) -> None:
        if e.key == "Escape":
            self.close()
        elif e.key in (" ", "Space", "Enter") and self.frame is not None and not self.busy:
            self.page.run_task(self._shoot)
        elif self._old_key:
            self._old_key(e)

    # ---- camera ---------------------------------------------------------------------------------------
    async def _run(self) -> None:
        """Mở camera rồi đẩy hình xem trước lên cửa sổ khoảng 20 hình/giây cho tới khi đóng khung."""
        self._set_starting()
        try:
            cap = await asyncio.wait_for(asyncio.to_thread(_open_capture), OPEN_TIMEOUT)
        except Exception:
            cap = None
        if not self.alive:
            if cap is not None:
                cap.release()
            return
        if cap is None:
            self._show_error()
            return
        self.cap = cap
        misses, step = 0, 1 / PREVIEW_FPS
        while self.alive and self.cap is cap:
            t0 = time.monotonic()
            ok, frame = await asyncio.to_thread(cap.read)
            if not self.alive or self.cap is not cap:
                break
            if not ok or frame is None:
                misses += 1
                if misses > 30:                 # camera bị rút ra / ứng dụng khác giành mất
                    self._release()
                    self._show_error(busy=True)
                    return
                await asyncio.sleep(0.05)
                continue
            misses = 0
            self.frame = frame
            jpg = await asyncio.to_thread(_encode, frame, PREVIEW_W, PREVIEW_Q, True)   # xem như soi gương
            if not self.alive:
                break
            self.preview.src = jpg
            if self._fit(frame):
                self.page.update()
            if not self.video.visible:
                self.video.visible = True
                self.status_chip.visible = False
                self.shutter.disabled, self.shutter.opacity = False, 1
                self.page.update()
            else:
                self.preview.update()
            await asyncio.sleep(max(0.0, step - (time.monotonic() - t0)))

    def _fit(self, frame) -> bool:
        """Cỡ khung hình xem trước theo bề rộng cửa sổ và tỉ lệ camera. Đổi cỡ thì trả True."""
        fh, fw = frame.shape[:2]
        pw = (self.page.width or 402) - 32
        ph = max(200.0, (self.page.height or 874) - 70 - 150 - 60)
        w = min(pw, ph * fw / fh)
        h = w * fh / fw
        if abs(w - (self.view_box.width or 0)) < 1 and abs(h - (self.view_box.height or 0)) < 1:
            return False
        self.view_box.width, self.view_box.height = round(w), round(h)
        self.preview.width, self.preview.height = round(w), round(h)
        self.corners.width, self.corners.height = round(w), round(h)
        return True

    def _set_starting(self) -> None:
        self.err_layer.visible = False
        for c in self.live_parts:
            c.visible = True
        self.status.value = "Đang mở camera…"
        self.status_chip.visible = True
        self.shutter.disabled, self.shutter.opacity = True, 0.35

    def _show_error(self, busy: bool = False) -> None:
        if not self.alive:
            return
        self.video.visible = False
        self.status_chip.visible = False
        for c in self.live_parts:
            c.visible = False
        if busy:
            self.err_title.value = "Camera đang bận"
            self.err_text.value = ("Có thể một ứng dụng khác (Zoom, Teams, Camera…) đang dùng camera. Bạn tắt "
                                   "ứng dụng đó rồi thử lại, hoặc chọn một ảnh bức tranh có sẵn trong máy.")
        else:
            self.err_title.value = "Chưa mở được camera"
            self.err_text.value = ("Máy chưa có camera, camera đang bị ứng dụng khác dùng, hoặc Windows chưa cho "
                                   "ứng dụng dùng camera (Cài đặt › Quyền riêng tư › Camera). Bạn có thể chọn "
                                   "một ảnh bức tranh có sẵn trong máy.")
        self.err_layer.visible = True
        self.page.update()

    def _restart(self) -> None:
        self._release()
        self.page.update()
        self.page.run_task(self._run)

    async def _tips(self) -> None:
        k = 0
        while self.alive:
            await asyncio.sleep(3.6)
            if not self.alive:
                return
            k = (k + 1) % len(TIPS)
            self.hint.value = TIPS[k]
            try:
                self.hint.update()
            except Exception:
                return

    # ---- chụp / chọn ảnh ------------------------------------------------------------------------------
    async def _shoot(self, e=None) -> None:
        if self.busy or self.frame is None:
            return
        self.busy = True
        frame = self.frame
        data = await asyncio.to_thread(_encode, frame, SHOT_MAX, 92)
        self.close()
        if data:
            await _deliver(self.app, SimpleNamespace(id=None, name=f"aura-scan-{int(time.time())}.jpg",
                                                     size=len(data), path=None, bytes=data))

    async def _pick(self, e=None) -> None:
        if self.busy:
            return
        self.busy = True
        try:
            files = await self.app.picker.pick_files(dialog_title="Chọn ảnh bức tranh",
                                                     file_type=ft.FilePickerFileType.IMAGE)
        except Exception as ex:
            print(f"[camera] hộp chọn ảnh lỗi: {ex}")
            files = None
        self.busy = False
        if not files or not self.alive:
            return
        self.close()
        await _deliver(self.app, files[0])


async def _deliver(app, f) -> None:
    from .screens import scan
    await scan.on_photo(app, f)


def open_camera(app) -> None:
    """Nút Scan trên máy tính: mở khung quét (đang mở rồi thì thôi)."""
    cur = getattr(app, "_desk_cam", None)
    if cur is not None and cur.alive:
        return
    cam = DeskCamera(app)
    app._desk_cam = cam
    cam.show()
