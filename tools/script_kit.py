"""
Bộ công cụ viết kịch bản Socratic theo khuôn chung content/templates/script_template.json (docs/SCRIPT_SPEC.md).
Không chép gì từ kịch bản của tranh khác: khung (câu "nhập tự do", Stage 4, luật chung) lấy từ file khuôn trung tính.
Mỗi tranh chỉ cần một file nội dung content/paintings/<id>/build_script.py:

    from script_kit import *
    BRIEF = {...}                      # tên, họa sĩ, 4 nhánh Stage 2 (+từ khoá), 3 nhánh Stage 3, tư liệu C1..Cn
    S1 = {"Q1": Q(...), "Q1.1_A": Q(...), ...}     # Q1.1_<free> tự thêm
    B2A = {...}; ... B3E = {...}; CROSS = [...]
    STAGE4 = stage4(BRIEF, q43b_feedback=[...])
    if __name__ == "__main__": finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, ...}, CROSS, STAGE4)

finish(): ghép (khung chung + Q2.F + luật chung trong file khuôn), kiểm thử bằng tools/qa_script.py, ghi script.json
(status draft), brief.json cạnh file nội dung, và gợi ý mục "chatbot" trong painting.json nếu chưa có.
Kịch bản chỉ được dùng khi người duyệt chạy `python tools/make_script.py install <id>`.
"""
from __future__ import annotations

import copy
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
S4 = {"type": "stage", "id": "STAGE_4"}
CL = {"entry_hint": "color_light"}
LET = "ABCDEFGHIJ"

__all__ = ["Q", "q", "b", "S4", "CL", "trig", "cond", "stage4", "finish", "S2", "S3"]
S2 = [f"BRANCH_2{c}" for c in "ABCDE"]
S3 = [f"BRANCH_3{c}" for c in "ABCDE"]


def _mod(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def q(i): return {"type": "question", "id": i}
def b(i): return {"type": "branch", "id": i}


def trig(condition: str, *codes) -> dict:
    return {"context_trigger": {"condition": condition, "context": list(codes)}}


def cond(condition: str, nav: dict) -> dict:
    return {"conditional_next": [{"condition": condition, "next": nav}]}


def Q(text, opts=(), fb="", d=None, itype=None, **kw):
    """opts: (nhãn, phản hồi[, next[, thêm]]). Không có opts -> câu mở (free_text), cần d (default_next)."""
    out = {"text": text, "input_type": itype or ("choice_with_free_input" if opts else "free_text")}
    if opts:
        lst = []
        for k, o in enumerate(opts):
            od = {"id": LET[k], "label": o[0]}
            if len(o) > 2 and o[2]:
                od["next"] = o[2]
            if o[1]:
                od["feedback"] = o[1]
            if len(o) > 3 and o[3]:
                od.update(o[3])
            lst.append(od)
        out["options"] = lst
        if len(lst) > 5:
            out["max_options_exception"] = True
    if fb:
        out["feedback"] = fb
    if d:
        out["default_next"] = d
    for k, v in kw.items():
        out.update(v) if k.startswith("_") and isinstance(v, dict) else out.__setitem__(k, v)
    return out


def stage4(brief: dict, q43b_feedback: list[str]) -> dict:
    """Stage 4 theo khung chung (14 câu); hai câu liệt kê chi tiết dựng từ tên 5 nhánh Stage 2 của tranh."""
    ms = _mod("make_script")
    st = ms.skeleton(ms.refs(), "stage4")
    titles = [(x["id"], x["short"]) for x in brief["s2_branches"]] + [("BRANCH_2E", "Bố cục, màu sắc và ánh sáng")]
    st["questions"]["Q4.3_B"]["options"] = [{"id": LET[i], "label": t, "feedback": q43b_feedback[i]}
                                           for i, (_, t) in enumerate(titles)]
    opts = [{"id": LET[i], "label": t, "next": b(bid), "feedback": f"Mình cùng quay lại {t[0].lower() + t[1:]} nhé."}
            for i, (bid, t) in enumerate(titles)]
    opts.append({"id": LET[len(titles)], "label": "Một chủ đề lịch sử", "next": b("BRANCH_3D"),
                 "feedback": "Mình cùng tìm hiểu câu chuyện phía sau bức tranh nhé."})
    st["questions"]["Q4.3_E"]["options"] = opts
    st["questions"]["Q4.3_E"]["max_options_exception"] = True
    return st


def keep_review(out: Path, script: dict) -> bool:
    """Dựng lại kịch bản thì giữ những gì không do file nội dung sinh ra: trạng thái duyệt (meta.status /
    meta.reviewed) và khối meta.artwork (dữ kiện viết tay + tọa độ, do `python -m Chatbot.sync_artwork` quản lý).
    Trả về True nếu kịch bản đang ở trạng thái đã duyệt."""
    if out.exists():
        old = (json.loads(out.read_text(encoding="utf-8")).get("meta") or {})
        for k in ("status", "reviewed"):
            if k in old:
                script["meta"][k] = old[k]
        if old.get("artwork"):
            from Chatbot.sync_artwork import _with_artwork
            script["meta"] = _with_artwork(script["meta"], old["artwork"])
    return script["meta"].get("status") == "approved"


def finish(builder_file: str, brief: dict, s1: dict, branches: dict, cross: list, st4: dict, sims: int = 500):
    ms = _mod("make_script")
    qa = _mod("qa_script")
    folder = Path(builder_file).resolve().parent
    pid = folder.name
    ref = ms.refs()
    s1 = dict(s1)
    free = next(o["id"] for o in s1["Q1"]["options"] if "free input" in o["label"])
    plain = next(o["id"] for o in s1["Q1"]["options"] if o["label"] == "Không có cảm xúc đặc biệt")
    h = ms.skeleton(ref, "stage1_free_input")
    h["id"], h["condition"] = f"Q1.1_{free}", f"Q1 == {free} (free input)"
    h["routing_rules"][-1]["next"] = q(f"Q1.1_{plain}")
    s1[f"Q1.1_{free}"] = h
    blocks = {"STAGE_1": {"id": "STAGE_1", "name": "FIRST IMPRESSION",
                          "goal": "Ấn tượng đầu, 1 chi tiết liên quan đến ấn tượng đầu", "questions": s1},
              "cross": [{**g, "input_type": "free_text_or_options",
                         "next_after_answer": {"type": "dynamic", "rule": "return_current_branch"}} for g in cross],
              "STAGE_4": st4}
    titles = {x["id"]: x["title"] for x in brief["s2_branches"]}
    titles["BRANCH_2E"] = "Bố cục, màu sắc và ánh sáng"
    titles.update({k: v["title"] for k, v in brief["s3_branches"].items()})
    titles.update({"BRANCH_3D": "Kiến thức hội họa và bối cảnh lịch sử", "BRANCH_3E": "Tìm hiểu, cân nhắc góc nhìn khác"})
    for bid, qs in branches.items():
        entry = next(iter(qs))
        blk = {"title": titles[bid], "entry_question": entry, "questions": qs}
        if bid == "BRANCH_2E":
            light = next(k for k, v in qs.items() if v.get("_light_entry")) if any(
                v.get("_light_entry") for v in qs.values()) else entry
            for v in qs.values():
                v.pop("_light_entry", None)
            blk["entry_rules"] = [
                {"condition": "Người dùng vào nhánh từ lựa chọn 'màu sắc/ánh sáng' (entry_hint = color_light) hoặc "
                              "chọn màu sắc/ánh sáng ở bất kỳ câu hỏi nào", "start_at": light},
                {"condition": "Các trường hợp còn lại", "start_at": entry}]
        blocks[bid] = blk
    painting = json.loads((folder / "painting.json").read_text(encoding="utf-8"))
    script = ms.assemble(pid, painting, brief, blocks, ref)
    script["meta"]["generated_by"] = "Claude, viết theo khuôn chung content/templates/script_template.json (tools/script_kit.py)"
    out = folder / "script.json"
    approved = keep_review(out, script)
    out.write_text(json.dumps(script, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (folder / "brief.json").write_text(json.dumps({**brief, "approved": approved}, ensure_ascii=False, indent=2) + "\n",
                                       encoding="utf-8")
    rep = qa.run_one(out, sims, 0, None)
    qa.print_report(rep, True)
    (folder / "qa_report.json").write_text(json.dumps({"ok": rep.ok, "stats": rep.stats, "items": rep.items},
                                                      ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if ms.write_chatbot(folder, ms.suggest_chatbot(script, ref, painting, brief)):
        print(f"Đã ghi gợi ý mục \"chatbot\" vào painting.json (đọc lại: python tools/make_script.py chatbot {pid})")
    return rep
