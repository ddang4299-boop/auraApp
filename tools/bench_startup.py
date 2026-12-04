"""
Đo lúc khởi động của app: nạp dữ liệu tranh (import aura.data), rồi mở chat lần đầu như app (qua Hub của adapter).

    python tools/bench_startup.py                                  # kho thật
    AURA_CONTENT_DIR=<kho giả> python tools/bench_startup.py --tmp-assets
--tmp-assets: ảnh chép tạm vào thư mục tạm thay vì assets/ thật (bắt buộc khi đo kho giả: kho giả có id lạ, khi chưa có
bản phát hành thì aura/content.publish() chép ảnh gốc sang assets/).
In JSON: backend ("sqlite" / "folders"), số bức, thời gian nạp, RAM, thời gian mở chat lần đầu / lần sau.
"""
from __future__ import annotations

import json
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from bench_library import rss_mb  # noqa: E402


def main():
    if "--tmp-assets" in sys.argv:
        import aura.content as C
        C.ASSETS_DIR = Path(tempfile.gettempdir()) / "aura_bench_assets"    # giữ giữa các lần chạy: lần sau đã có
        C.ASSETS_DIR.mkdir(exist_ok=True)                                     # bản phát hành, như repo thật
    out = {"rss_start_mb": round(rss_mb(), 1)}
    t = time.perf_counter()
    import aura.data as D
    out["load_ms"] = round((time.perf_counter() - t) * 1000, 1)
    out["n"] = len(D.ALL_PAINTINGS)
    out["backend"] = getattr(getattr(D, "CATALOG", None), "kind", "folders")
    out["rss_after_load_mb"] = round(rss_mb(), 1)
    from Chatbot import aura_adapter as A
    A._make_llm = lambda: None                      # đo phần dữ liệu, không gọi AI
    hub = A.AuraChatbotEngine().hub                 # đúng Hub mà app dùng
    last = D.ALL_PAINTINGS[-1].id
    t = time.perf_counter()
    hub.start(last)
    out["open_chat_1_ms"] = round((time.perf_counter() - t) * 1000, 1)
    t = time.perf_counter()
    hub.start(D.ALL_PAINTINGS[len(D.ALL_PAINTINGS) // 2].id)
    out["open_chat_2_ms"] = round((time.perf_counter() - t) * 1000, 1)
    out["rss_end_mb"] = round(rss_mb(), 1)
    print(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()
