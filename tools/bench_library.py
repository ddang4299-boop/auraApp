"""
Đo phần chatbot của kho tranh (Chatbot/library.py + Hub): quét, tìm, mở chat. Chạy riêng từng lệnh để đo lần đầu (lạnh).

    AURA_CONTENT_DIR=<kho giả> python tools/bench_library.py
In JSON: số bức, thời gian scan lần 1 / lần 2, resolve theo id / tên / một phần, mở chat (Hub.engine + start)
lần đầu và lần sau, một lượt trả lời (step), RAM (MB, Windows/Linux).
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


def rss_mb() -> float:
    try:
        import psutil                                   # có thì dùng
        return psutil.Process().memory_info().rss / 2**20
    except ImportError:
        pass
    if os.name == "nt":
        import ctypes
        from ctypes import wintypes

        class PMC(ctypes.Structure):
            _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD)] + \
                       [(n, ctypes.c_size_t) for n in ("PeakWorkingSetSize", "WorkingSetSize", "QuotaPeakPagedPoolUsage",
                                                       "QuotaPagedPoolUsage", "QuotaPeakNonPagedPoolUsage",
                                                       "QuotaNonPagedPoolUsage", "PagefileUsage", "PeakPagefileUsage")]
        c = PMC()
        c.cb = ctypes.sizeof(c)
        k = ctypes.WinDLL("kernel32")
        k.GetCurrentProcess.restype = wintypes.HANDLE
        f = k.K32GetProcessMemoryInfo
        f.argtypes = [wintypes.HANDLE, ctypes.POINTER(PMC), wintypes.DWORD]
        f(k.GetCurrentProcess(), ctypes.byref(c), c.cb)
        return c.WorkingSetSize / 2**20
    import resource
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024


def ms(fn, reps: int = 1):
    t = time.perf_counter()
    for _ in range(reps):
        r = fn()
    return round((time.perf_counter() - t) * 1000 / reps, 2), r


def main():
    from Chatbot.hub import Hub
    out = {"rss_start_mb": round(rss_mb(), 1)}
    hub = Hub()
    out["scan_1_ms"], infos = ms(hub.lib.scan)
    out["n"] = len(infos)
    out["scan_2_ms"], _ = ms(hub.lib.scan)
    last = infos[-1]
    out["resolve_id_ms"], _ = ms(lambda: hub.lib.resolve(last.id), 3)
    out["resolve_title_ms"], _ = ms(lambda: hub.lib.resolve(last.title), 3)
    out["resolve_partial_ms"], _ = ms(lambda: hub.lib.resolve(last.title[3:12]), 3)
    out["open_chat_1_ms"], r = ms(lambda: hub.start(last.id))
    out["open_chat_2_ms"], _ = ms(lambda: hub.start(last.id))
    other = infos[len(infos) // 2].id
    out["open_chat_other_ms"], _ = ms(lambda: hub.start(other))
    out["step_ms"], _ = ms(lambda: hub.step(r["state"], "mình thấy ánh sáng rất dịu"))
    out["rss_end_mb"] = round(rss_mb(), 1)
    print(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()
