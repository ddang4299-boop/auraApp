"""Đo RAM của hai chỗ tối ưu bộ nhớ trên máy chủ AURA, TRƯỚC và SAU tối ưu, trên cùng một máy.

    .venv\\Scripts\\python.exe tools/bench_memory.py            # đo cả hai
    .venv\\Scripts\\python.exe tools/bench_memory.py sessions   # chỉ phần chatbot
    .venv\\Scripts\\python.exe tools/bench_memory.py scan       # chỉ phần Scan

1. CHATBOT DÙNG CHUNG (Chatbot/aura_adapter.py `_shared`): mỗi người mở app là một phiên, phiên nào cũng cần
   chatbot. Trước: mỗi phiên dựng riêng Hub (kịch bản + chỉ mục hỏi đáp), engine chung, Hỏi Aura.
   Sau: cả máy chủ dùng chung một bản, phiên chỉ giữ trạng thái của mình.
   Đo: máy chủ đã có 1 người dùng, thêm 5 người dùng nữa (mỗi người mở chat Mona Lisa, trả lời 1 câu,
   hỏi Aura 1 câu) -> RAM tăng thêm bao nhiêu.

2. SCAN XẾP HÀNG (aura/vision.py `_run_lock`): 3 người bấm quét tranh cùng lúc.
   Trước: 3 lượt nhận diện SIFT chạy song song, mỗi lượt dựng ảnh tạm ~100 MB.
   Sau: lần lượt từng lượt. Đo: RAM tăng cao nhất (đỉnh) so với lúc chưa quét.

"Trước" = CÙNG code hiện tại, chỉ tắt đúng chỗ tối ưu đó (không dùng chung / bỏ khoá xếp hàng), để so sánh công bằng.
Mỗi phép đo chạy trong một tiến trình Python riêng; AI tắt (offline) nên không gọi mạng. RAM = working set
(RAM thật tiến trình đang chiếm, như cột Memory của Task Manager).
"""
from __future__ import annotations

import asyncio
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MB = 1024 * 1024


def rss() -> int:
    """RAM thật đang dùng của tiến trình này (byte)."""
    if sys.platform == "win32":
        import ctypes
        from ctypes import wintypes

        class PMC(ctypes.Structure):
            _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD),
                        ("PeakWorkingSetSize", ctypes.c_size_t), ("WorkingSetSize", ctypes.c_size_t),
                        ("QuotaPeakPagedPoolUsage", ctypes.c_size_t), ("QuotaPagedPoolUsage", ctypes.c_size_t),
                        ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t), ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                        ("PagefileUsage", ctypes.c_size_t), ("PeakPagefileUsage", ctypes.c_size_t)]
        c = PMC()
        c.cb = ctypes.sizeof(PMC)
        k32 = ctypes.windll.kernel32
        k32.GetCurrentProcess.restype = wintypes.HANDLE
        get = ctypes.windll.psapi.GetProcessMemoryInfo
        get.argtypes = [wintypes.HANDLE, ctypes.POINTER(PMC), wintypes.DWORD]
        get(k32.GetCurrentProcess(), ctypes.byref(c), c.cb)
        return c.WorkingSetSize
    for line in Path("/proc/self/status").read_text().splitlines():     # Linux (máy chủ Render)
        if line.startswith("VmRSS:"):
            return int(line.split()[1]) * 1024
    raise RuntimeError("không đọc được RAM trên hệ điều hành này")


def settle() -> int:
    import gc
    gc.collect()
    time.sleep(0.3)
    return rss()


# ---------------------------------------------------------------- 1. chatbot: 5 phiên

def run_sessions(optimized: bool, users: int = 5) -> dict:
    os.environ.update(LLM_PROVIDER="none", LLM_FALLBACK="none")
    sys.path.insert(0, str(ROOT))
    from Chatbot import aura_adapter
    from aura.data import PAINTINGS
    from aura.socratic import Message

    if not optimized:                      # tắt dùng chung: phiên nào cũng tự dựng bản riêng
        aura_adapter._shared = lambda key, factory: factory()
    mona = PAINTINGS["mona-lisa"]

    async def one_user():
        eng = aura_adapter.AuraChatbotEngine()            # main.py: mỗi phiên (tab) tạo một engine
        turn = await eng.start(mona)
        await eng.reply(mona, [Message("aura", " ".join(turn.paragraphs), turn)], "Mình thấy bà ấy rất bình thản")
        await eng.ask_general("Phục Hưng bắt đầu từ đâu?", [])
        return eng

    async def main():
        keep = [await one_user()]                         # máy chủ đã có 1 người dùng (đã nạp sẵn mọi thứ)
        base = settle()
        for _ in range(users):
            keep.append(await one_user())
        return base, settle(), keep

    base, after, _keep = asyncio.run(main())
    return {"base_mb": base / MB, "after_mb": after / MB, "delta_mb": (after - base) / MB}


# ---------------------------------------------------------------- 2. Scan: 3 lượt cùng lúc

def _photo() -> bytes:
    """Ảnh "chụp" giả: tranh Mona Lisa nghiêng phối cảnh trên nền tường, 1280px như trình duyệt gửi lên."""
    import cv2
    import numpy as np
    img = cv2.imread(str(ROOT / "content/paintings/mona-lisa/image.jpg"))
    h, w = img.shape[:2]
    W, H = 1280, 960
    bg = np.full((H, W, 3), (205, 214, 222), np.uint8)
    dst = np.float32([[380, 90], [900, 130], [880, 850], [400, 880]])
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), dst)
    warped = cv2.warpPerspective(img, M, (W, H))
    mask = cv2.warpPerspective(np.full((h, w), 255, np.uint8), M, (W, H)) > 0
    bg[mask] = warped[mask]
    return cv2.imencode(".jpg", bg, [cv2.IMWRITE_JPEG_QUALITY, 90])[1].tobytes()


class _NoLock:
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def run_scan(optimized: bool, people: int = 3) -> dict:
    sys.path.insert(0, str(ROOT))
    from aura import vision

    rec = vision.recognizer()
    rec.warm()                                            # điểm tranh gốc đã nạp sẵn (như máy chủ đang chạy)
    photo = _photo()
    if not optimized:                                     # bỏ xếp hàng: các lượt chạy song song
        rec._run_lock = _NoLock()
    results: list = [None] * people
    base = settle()
    peak = [base]
    stop = threading.Event()

    def sample():
        while not stop.is_set():
            peak[0] = max(peak[0], rss())
            time.sleep(0.005)

    def scan(i):
        results[i] = rec.recognize(photo)

    sampler = threading.Thread(target=sample, daemon=True)
    sampler.start()
    t0 = time.perf_counter()
    workers = [threading.Thread(target=scan, args=(i,)) for i in range(people)]
    for t in workers:
        t.start()
    for t in workers:
        t.join()
    secs = time.perf_counter() - t0
    stop.set()
    sampler.join()
    return {"base_mb": base / MB, "peak_mb": peak[0] / MB, "delta_mb": (peak[0] - base) / MB, "secs": secs,
            "found": [f"{r.status}:{r.painting}" for r in results]}


# ---------------------------------------------------------------- chạy + in kết quả

def _child(kind: str, optimized: bool) -> dict:
    """Chạy một phép đo trong tiến trình Python riêng (RAM của phép đo này không lẫn với phép đo khác)."""
    out = subprocess.run([sys.executable, __file__, "--child", kind, "on" if optimized else "off"],
                         cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
                         env=dict(os.environ, PYTHONIOENCODING="utf-8"))
    for line in reversed(out.stdout.splitlines()):
        if line.startswith("{"):
            return json.loads(line)
    raise RuntimeError(f"phép đo {kind} lỗi:\n{out.stdout[-2000:]}\n{out.stderr[-2000:]}")


def main():
    if len(sys.argv) >= 4 and sys.argv[1] == "--child":
        fn = run_sessions if sys.argv[2] == "sessions" else run_scan
        print(json.dumps(fn(sys.argv[3] == "on")))
        return
    kinds = sys.argv[1:] or ["sessions", "scan"]
    print("Đo RAM trên máy này (working set). Cùng code, chỉ bật/tắt đúng chỗ tối ưu.\n")
    if "sessions" in kinds:
        b, a = _child("sessions", False), _child("sessions", True)
        print("1) Chatbot: thêm 5 người dùng (mở chat + trả lời 1 câu + hỏi Aura 1 câu)")
        for tag, r, how in (("TRƯỚC", b, "mỗi phiên dựng chatbot riêng"), ("SAU  ", a, "dùng chung một bản          ")):
            print(f"   {tag} ({how}): RAM tăng thêm {r['delta_mb']:6.2f} MB  (~{r['delta_mb'] / 5:.2f} MB mỗi người)")
        print(f"   => giảm {b['delta_mb'] - a['delta_mb']:.1f} MB\n")
    if "scan" in kinds:
        b, a = _child("scan", False), _child("scan", True)
        print("2) Scan: 3 người bấm quét tranh cùng lúc")
        print(f"   TRƯỚC (chạy song song): RAM đỉnh tăng {b['delta_mb']:6.1f} MB, xong sau {b['secs']:.1f} s, "
              f"kết quả {b['found']}")
        print(f"   SAU   (xếp hàng)      : RAM đỉnh tăng {a['delta_mb']:6.1f} MB, xong sau {a['secs']:.1f} s, "
              f"kết quả {a['found']}")
        print(f"   => giảm {b['delta_mb'] - a['delta_mb']:.1f} MB")


if __name__ == "__main__":
    main()
