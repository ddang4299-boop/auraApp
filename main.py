"""Điểm khởi chạy ứng dụng AURA.

Chạy trên máy tính (cửa sổ dạng điện thoại):   flet run main.py
Chạy trên điện thoại thật (app Flet):           flet run --android  /  flet run --ios
Đóng gói:                                        flet build apk  /  flet build ipa  /  flet build web
"""
import mimetypes
import os
import secrets
import sys
import tempfile

import flet as ft

# Python 3.10 (máy Windows, một số máy chủ) không biết đuôi .webp: thiếu dòng này máy chủ web trả ảnh thẻ
# Kho tranh (assets/paintings/w400/*.webp) với kiểu sai.
mimetypes.add_type("image/webp", ".webp")

from aura.app import AuraApp
from Chatbot.aura_adapter import AuraChatbotEngine


PHONE_W, PHONE_H = 402, 874        # khung thiết kế (iPhone 402pt)
FRAME_W, FRAME_H = 16, 39          # viền trái phải / thanh tiêu đề + viền dưới của cửa sổ Windows


def _work_area() -> tuple[float, float, float, float] | None:
    """Vùng làm việc của màn hình chính (trừ thanh taskbar), đơn vị điểm logic như Flet: (trái, trên, rộng, cao).
    Chỉ đọc được trên Windows; máy khác hoặc lỗi -> None."""
    if sys.platform != "win32":
        return None
    try:
        import ctypes
        from ctypes import wintypes
        u32 = ctypes.windll.user32
        u32.SetThreadDpiAwarenessContext.restype = ctypes.c_void_p
        u32.SetThreadDpiAwarenessContext.argtypes = [ctypes.c_void_p]
        u32.MonitorFromPoint.restype = ctypes.c_void_p
        u32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
        old = u32.SetThreadDpiAwarenessContext(ctypes.c_void_p(-4))     # đọc số điểm ảnh thật của màn hình
        try:
            r = wintypes.RECT()
            u32.SystemParametersInfoW(0x30, 0, ctypes.byref(r), 0)          # SPI_GETWORKAREA
            mon = u32.MonitorFromPoint(wintypes.POINT(r.left, r.top), 1)
            dpi, _ = ctypes.c_uint(96), ctypes.c_uint(96)
            ctypes.windll.shcore.GetDpiForMonitor(ctypes.c_void_p(mon), 0, ctypes.byref(dpi), ctypes.byref(_))
        finally:
            if old:
                u32.SetThreadDpiAwarenessContext(old)
        k = 96 / (dpi.value or 96)                                          # vd màn hình đặt tỉ lệ 125% -> 0,8
        return r.left * k, r.top * k, (r.right - r.left) * k, (r.bottom - r.top) * k
    except Exception:                                                       # noqa: BLE001
        return None


def _size_window(page: ft.Page) -> None:
    """Cửa sổ máy tính: cao hết màn hình (trừ taskbar), rộng theo đúng tỉ lệ điện thoại 402×874, đặt giữa;
    kéo giãn vẫn giữ tỉ lệ. AURA_WINDOW=phone (hoặc máy không đọc được cỡ màn hình): cỡ cố định 402×874 như cũ."""
    area = None if os.getenv("AURA_WINDOW") == "phone" else _work_area()
    if not area:
        page.window.width = PHONE_W + FRAME_W
        page.window.height = PHONE_H
        return
    x, y, w, h = area
    win_h = int(h)
    win_w = round((win_h - FRAME_H) * PHONE_W / PHONE_H) + FRAME_W
    page.window.width, page.window.height = win_w, win_h
    page.window.left, page.window.top = round(x + (w - win_w) / 2), round(y)
    page.window.aspect_ratio = win_w / win_h


def main(page: ft.Page):
    # Cửa sổ máy tính (flet run main.py): dáng điện thoại, bố cục điện thoại.
    # Bản web giữ bố cục theo bề rộng trình duyệt.
    phone_frame = page.platform in (ft.PagePlatform.WINDOWS, ft.PagePlatform.MACOS, ft.PagePlatform.LINUX) \
        and not page.web
    if phone_frame:
        _size_window(page)
    # Tranh có kịch bản (content/paintings/<id>/script.json) chạy bằng chatbot của nhóm,
    # tranh khác dùng kịch bản mẫu trong aura/socratic.py.
    AuraApp(page, engine=AuraChatbotEngine(), phone_frame=phone_frame)


def _skip_send_log() -> None:
    """Bản web: bỏ một dòng log tốn CPU của Flet 1.0.5.

    Mỗi lần gửi giao diện xuống trình duyệt, Flet chạy `transport_log.debug(f"... {message}")`:
    chuỗi f-string được dựng (đổi CẢ cây giao diện thành chữ) kể cả khi log đang tắt, tốn
    khoảng 12% CPU mỗi lần chuyển màn. Máy chủ miễn phí chỉ có 0,1 CPU nên phần này đáng kể.
    Thay bằng bản giống hệt nhưng không có dòng log; chỉ áp dụng đúng phiên bản đã kiểm tra."""
    import logging

    import msgpack
    from flet.controls.base_control import BaseControl
    from flet.messaging.protocol import configure_encode_object_for_msgpack
    from flet_web.fastapi.flet_app import FletApp

    if ft.__version__ != "1.0.5" or logging.getLogger("flet_transport").isEnabledFor(logging.DEBUG):
        return
    encode = configure_encode_object_for_msgpack(BaseControl)

    def send_message(self, message):
        body = msgpack.packb([message.action, message.body], default=encode)
        self._FletApp__send_queue.put_nowait(b"\x00" + body)

    FletApp.send_message = send_message


def _tune_memory() -> None:
    """Máy chủ Linux (Render, 512 MB RAM): bớt RAM "phình" của bộ cấp phát bộ nhớ glibc.

    - glibc tạo một vùng nhớ riêng ("arena") cho mỗi luồng hay giành nhau cấp phát; máy chủ có nhiều luồng
      (gọi AI, Scan...) nên RAM phình dần dù dữ liệu thật không nhiều. Giới hạn còn 2 arena.
    - Phần RAM đã giải phóng (phiên hết hạn, ảnh Scan...) không tự trả về hệ điều hành: 5 phút trả một lần."""
    if not sys.platform.startswith("linux"):
        return
    try:
        import ctypes
        import threading
        import time
        libc = ctypes.CDLL("libc.so.6")
        libc.mallopt(-8, 2)                    # M_ARENA_MAX = 2

        def trim_forever():
            while True:
                time.sleep(300)
                libc.malloc_trim(0)

        threading.Thread(target=trim_forever, name="aura-malloc-trim", daemon=True).start()
    except Exception as e:                     # không phải glibc (vd Alpine): bỏ qua
        print(f"[mem] bỏ qua tinh chỉnh bộ nhớ: {e}")


if __name__ == "__main__":
    # Máy chủ (Render...) cấp cổng qua biến PORT; chạy thử web trên máy thì đặt AURA_WEB_PORT.
    port = os.environ.get("AURA_WEB_PORT") or os.environ.get("PORT")
    if port:   # chế độ web: giao diện mở bằng trình duyệt, Python (và key AI) ở lại máy chủ
        os.environ.setdefault("FLET_FORCE_WEB_SERVER", "true")
        _skip_send_log()
        host = "0.0.0.0" if os.environ.get("PORT") else None   # máy chủ: nhận kết nối từ ngoài
        # Scan ảnh: trình duyệt gửi ảnh lên máy chủ qua đường dẫn có chữ ký. Khoá ký được tạo ngẫu nhiên
        # mỗi lần chạy (không lưu ở đâu cả); ảnh nằm tạm trong thư mục tạm, nhận diện xong xoá ngay.
        upload_dir = os.path.join(tempfile.gettempdir(), "aura_uploads")
        os.environ.setdefault("FLET_SECRET_KEY", secrets.token_urlsafe(32))
        os.environ.setdefault("FLET_MAX_UPLOAD_SIZE", str(25 * 1024 * 1024))
        os.environ["AURA_UPLOAD_DIR"] = upload_dir
        # Người dùng đóng tab: Flet giữ phiên (cả cây giao diện) thêm 1 giờ mặc định rồi mới xoá. Rút
        # còn 15 phút cho đỡ RAM; quay lại sau đó thì hồ sơ, tranh đã lưu, các cuộc trò chuyện vẫn được
        # đọc lại từ bộ nhớ trình duyệt.
        os.environ.setdefault("FLET_SESSION_TIMEOUT", "900")
        _tune_memory()
        ft.run(main, view=None, host=host, port=int(port), assets_dir="assets", upload_dir=upload_dir)
    else:
        ft.run(main, assets_dir="assets")
