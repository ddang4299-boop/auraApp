"""Hạ tầng cho kiểm thử end-to-end (E2E) của AURA bằng Playwright.

    .venv\\Scripts\\python.exe -m pytest tests/e2e -v

- Tự chạy app ở chế độ web trên máy (cổng E2E_PORT, mặc định 8631), tắt AI (offline, không tốn lượt gọi)
  và tắt cấu hình Google để nút "Tiếp tục với Google" đi vào nhánh "Dùng thử".
- Mỗi bài test mở một trình duyệt mới tinh (như người dùng lần đầu vào app), khung điện thoại 402×874.
- Flutter vẽ giao diện lên canvas; bài test đọc và bấm qua cây trợ năng (accessibility) mà Flutter dựng
  thành các thẻ <flt-semantics> có role + tên, giống cách trình đọc màn hình nhìn app.
- Dùng Google Chrome đã cài trên máy (không cần `playwright install`).
"""
from __future__ import annotations

import os
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest
from playwright.sync_api import Page, sync_playwright

ROOT = Path(__file__).resolve().parents[2]
PORT = int(os.environ.get("E2E_PORT", "8631"))
BASE = f"http://127.0.0.1:{PORT}"
VIEWPORT = {"width": 402, "height": 874}
WAIT = 20_000                     # ms chờ tối đa cho một thứ xuất hiện trên màn


# ---------------------------------------------------------------- máy chủ + trình duyệt (một lần cho cả bộ)

def _port_open() -> bool:
    try:
        socket.create_connection(("127.0.0.1", PORT), 0.5).close()
        return True
    except OSError:
        return False


@pytest.fixture(scope="session")
def server():
    if _port_open():
        raise RuntimeError(f"Cổng {PORT} đang bị chiếm: tắt app đang chạy hoặc đặt E2E_PORT khác")
    env = dict(os.environ, AURA_WEB_PORT=str(PORT), LLM_PROVIDER="none", LLM_FALLBACK="none",
               GOOGLE_CLIENT_ID="", GOOGLE_CLIENT_SECRET="", PYTHONIOENCODING="utf-8")
    log = open(ROOT / "tests" / "e2e" / "server.log", "w", encoding="utf-8")
    proc = subprocess.Popen([sys.executable, "main.py"], cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT)
    try:
        for _ in range(240):
            if _port_open():
                break
            if proc.poll() is not None:
                raise RuntimeError("App dừng ngay khi khởi động, xem tests/e2e/server.log")
            time.sleep(0.25)
        else:
            raise RuntimeError("App không mở cổng sau 60 giây")
        yield BASE
    finally:
        proc.terminate()
        try:
            proc.wait(10)
        except subprocess.TimeoutExpired:
            proc.kill()
        log.close()


@pytest.fixture(scope="session")
def browser(server):
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", args=["--disable-gpu"])
        yield b
        b.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        item.failed_call = rep.failed


@pytest.fixture
def aura(browser, request):
    ctx = browser.new_context(viewport=VIEWPORT, locale="vi-VN")
    page = ctx.new_page()
    page.set_default_timeout(WAIT)
    yield Aura(page)
    if getattr(request.node, "failed_call", False):         # test hỏng: chụp lại màn hình lúc đó để xem
        shots = ROOT / "tests" / "e2e" / "failures"
        shots.mkdir(exist_ok=True)
        try:
            page.screenshot(path=str(shots / f"{request.node.name}.png"))
        except Exception:                                   # noqa: BLE001
            pass
    ctx.close()


# ---------------------------------------------------------------- thao tác trên app

_LABELS_JS = """() => [...document.querySelectorAll('flt-semantics')]
    .map(e => (e.getAttribute('aria-label') || e.innerText || '').trim()).filter(Boolean)"""


class Aura:
    """Một người dùng đang cầm app: mở trang, nhìn, bấm, gõ."""

    def __init__(self, page: Page):
        self.page = page

    # -- mở trang
    def open(self, path: str = "/", skip_tour: bool = True) -> "Aura":
        self.page.goto(BASE + path)
        self._enable_semantics()
        if skip_tour:                         # người mới luôn gặp hướng dẫn 4 bước (hiện sau màn chào một chút)
            self.see("Tiếp theo")
            self.tap("Bỏ qua")
            self.gone("Tiếp theo")
        return self

    def goto(self, path: str) -> "Aura":
        """Mở một đường dẫn trong cùng tab (vẫn là phiên đang dùng)."""
        return self.open(path, skip_tour=False)

    def _enable_semantics(self) -> None:
        """Flutter chỉ dựng cây trợ năng khi được "bật"; bấm vào nút ẩn mà Flutter để sẵn cho trình đọc màn hình."""
        self.page.wait_for_selector("flt-semantics-placeholder", state="attached", timeout=60_000)
        deadline = time.time() + 30
        while time.time() < deadline:
            self.page.evaluate("() => document.querySelector('flt-semantics-placeholder')?.click()")
            try:
                self.page.wait_for_function("() => document.querySelectorAll('flt-semantics[role]').length > 1",
                                            timeout=1500)
                return
            except Exception:                 # noqa: BLE001  (app chưa vẽ xong, thử lại)
                pass
        raise AssertionError("Không bật được cây trợ năng của Flutter")

    # -- nhìn
    def labels(self) -> list[str]:
        return self.page.evaluate(_LABELS_JS)

    def see(self, text: str, timeout: int = WAIT) -> None:
        try:
            self.page.wait_for_function(f"t => ({_LABELS_JS})().some(s => s.includes(t))", arg=text, timeout=timeout)
        except Exception as e:                # noqa: BLE001
            raise AssertionError(f"Không thấy '{text}' trên màn. Đang có: {self.labels()[:40]}") from e

    def gone(self, text: str, timeout: int = WAIT) -> None:
        try:
            self.page.wait_for_function(f"t => !({_LABELS_JS})().some(s => s.includes(t))", arg=text, timeout=timeout)
        except Exception as e:                # noqa: BLE001
            raise AssertionError(f"'{text}' vẫn còn trên màn") from e

    def buttons(self) -> list[str]:
        return self.page.evaluate("""() => [...document.querySelectorAll('flt-semantics[role=button]')]
            .map(e => (e.getAttribute('aria-label') || e.innerText || '').trim()).filter(Boolean)""")

    def new_buttons(self, before: set[str], timeout: int = WAIT) -> list[str]:
        """Chờ có nút mới (vd lựa chọn của câu hỏi tiếp theo) so với lúc trước."""
        deadline = time.time() + timeout / 1000
        while time.time() < deadline:
            fresh = [b for b in self.buttons() if b not in before]
            if fresh:
                return fresh
            time.sleep(0.3)
        raise AssertionError("Không có lựa chọn mới nào xuất hiện")

    def has(self, text: str) -> bool:
        return any(text in s for s in self.labels())

    def path(self) -> str:
        return self.page.url.removeprefix(BASE).split("?")[0]

    def at(self, prefix: str, timeout: int = WAIT) -> None:
        """Đang ở màn `prefix` (Flet đổi đường dẫn trên thanh địa chỉ mà không tải lại trang)."""
        try:
            self.page.wait_for_function("p => location.pathname.startsWith(p)", arg=prefix, timeout=timeout)
        except Exception as e:                # noqa: BLE001
            raise AssertionError(f"Đang ở '{self.path()}', không phải '{prefix}'") from e

    # -- bấm
    def button(self, name: str, exact: bool = True):
        return self.page.get_by_role("button", name=name, exact=exact)

    def tap(self, name: str, exact: bool = True, nth: int = 0) -> None:
        """Bấm nút có tên `name`; nút nằm ngoài màn thì cuộn tới (như người dùng vuốt) rồi bấm."""
        loc = self.button(name, exact).nth(nth)
        if not exact or not loc.count():
            loc.wait_for(state="attached")
        self._scroll_to(loc)
        loc.click()

    def tap_text(self, text: str) -> None:
        """Bấm vào một ô/thẻ có chứa chữ `text` (thẻ không khai báo là nút): thẻ nhỏ nhất chứa chữ đó."""
        self.see(text)
        idx = self.page.evaluate("""t => {
            const all = [...document.querySelectorAll('flt-semantics')];
            let best = -1, area = Infinity;
            all.forEach((e, i) => {
                const s = (e.getAttribute('aria-label') || e.innerText || '');
                const r = e.getBoundingClientRect();
                if (s.includes(t) && r.width * r.height > 0 && r.width * r.height < area) { best = i; area = r.width * r.height; }
            });
            return best;
        }""", text)
        loc = self.page.locator("flt-semantics").nth(idx)
        self._scroll_to(loc)
        box = loc.bounding_box()
        self.page.mouse.click(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)

    def _scroll_to(self, loc) -> None:
        for _ in range(12):
            box = loc.bounding_box()
            if box is None:
                return
            mid = box["y"] + box["height"] / 2
            if 60 <= mid <= VIEWPORT["height"] - 120:
                return
            self.page.mouse.move(VIEWPORT["width"] / 2, VIEWPORT["height"] / 2)
            self.page.mouse.wheel(0, max(-600, min(600, mid - VIEWPORT["height"] / 2)))
            time.sleep(0.4)

    # -- gõ
    def type(self, text: str) -> None:
        """Gõ vào ô soạn tin ở đáy màn (chat / Hỏi Aura) rồi Enter."""
        # nút gửi: nút không tên ở góc dưới bên phải; ô soạn tin nằm ngay bên trái nó
        box = self.page.evaluate("""() => {
            const b = [...document.querySelectorAll('flt-semantics[role=button]')].map(e => [e, e.getBoundingClientRect()])
                .filter(([e, r]) => !(e.getAttribute('aria-label') || e.innerText || '').trim()
                                    && r.x > 280 && r.y > 600 && r.y < innerHeight);
            const r = b.length ? b[b.length - 1][1] : null;
            return r && {x: r.x, y: r.y, h: r.height};
        }""")
        assert box, "Không tìm thấy ô soạn tin"
        self.page.mouse.click(box["x"] - 150, box["y"] + box["h"] / 2)
        time.sleep(0.4)
        self.page.keyboard.type(text)
        self.page.keyboard.press("Enter")

    # -- đăng nhập
    def demo_login(self) -> None:
        """Bấm "Tiếp tục với Google"; máy chưa cấu hình Google nên app mời "Dùng thử" bằng hồ sơ mẫu."""
        self.tap("Tiếp tục với Google")
        self.tap("Dùng thử")
        self.see("Vào kho tranh")
