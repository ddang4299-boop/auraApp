"""
Tạo một kho tranh GIẢ (vd 1000 bức) trong thư mục tạm để đo hiệu năng. KHÔNG ghi vào content/ thật.

    python tools/fake_corpus.py                      # 1000 bức vào <thư mục tạm>/aura_fake_1000
    python tools/fake_corpus.py --n 200 --out D:/tmp/fake
    python tools/fake_corpus.py --images             # chép cả ảnh (cần cho đo màn Kho tranh, ~250 MB / 1000 bức)

Mỗi bức giả = bản sao một bức thật (xoay vòng 19 bức), đổi id (tên thư mục + "id" trong painting.json) và thêm
"#n" vào tên tranh / tên kịch bản để tìm theo tên không bị trùng. Nội dung còn lại giữ nguyên.
Dùng kho giả:  AURA_CONTENT_DIR=<thư mục>  (Chatbot/library.py và aura/data.py đều đọc biến này).
"""
from __future__ import annotations

import argparse
import json
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REAL = ROOT / "content" / "paintings"
COPY = ("script.hints.json",)


def make(n: int, out: Path, images: bool = False) -> Path:
    out = out.resolve()
    if out == REAL.resolve() or REAL.resolve() in out.parents:
        raise SystemExit("Không được ghi kho giả vào content/ thật.")
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    srcs = sorted(p for p in REAL.iterdir() if (p / "painting.json").is_file())
    for i in range(n):
        src = srcs[i % len(srcs)]
        pid = f"{src.name}-{i:04d}"
        dst = out / pid
        dst.mkdir()
        pj = json.loads((src / "painting.json").read_text(encoding="utf-8"))
        pj["id"], pj["title"] = pid, f"{pj.get('title', '')} #{i}"
        (dst / "painting.json").write_text(json.dumps(pj, ensure_ascii=False, indent=2), encoding="utf-8")
        if (src / "script.json").is_file():
            sj = json.loads((src / "script.json").read_text(encoding="utf-8"))
            sj["meta"]["target_artwork"] = f"{sj['meta'].get('target_artwork', '')} #{i}"
            (dst / "script.json").write_text(json.dumps(sj, ensure_ascii=False, indent=2), encoding="utf-8")
        for name in COPY + (("image.jpg",) if images else ()):
            if (src / name).is_file():
                shutil.copyfile(src / name, dst / name)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--n", type=int, default=1000)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--images", action="store_true")
    a = ap.parse_args()
    out = make(a.n, a.out or Path(tempfile.gettempdir()) / f"aura_fake_{a.n}", a.images)
    print(f"Đã tạo {a.n} bức giả trong {out}")
