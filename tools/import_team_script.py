"""
Chuyển kịch bản do NHÓM viết (dạng "script_driven_conversation_graph", file team_script.json) sang kịch bản
chatbot của app (script.json, cùng khung với Mona Lisa / St Jerome mà Chatbot/engine.py đọc).

    python tools/import_team_script.py lady-with-an-ermine          # chuyển một bức
    python tools/import_team_script.py --all                        # mọi bức có team_script.json
    python tools/import_team_script.py lady-with-an-ermine --check  # chỉ in cấu trúc, không ghi

Nguồn đọc trong content/paintings/<id>/:
  team_script.json   bản gốc của nhóm (KHÔNG sửa tay file này; muốn đổi câu chữ thì sửa ở bản nhóm rồi chạy lại).
                     Phần đọc chính là "source_script" (văn bản gốc có IF / ALL / →), "question_nodes" dùng để đối
                     chiếu mã câu, "context_database" là tư liệu, "routing_summary.cross_branch_triggers" là câu so sánh.
  team_import.json   cấu hình riêng của bức tranh mà văn bản gốc không ghi rõ được bằng máy: mã tư liệu cho các dòng
                     "Context: ...", tư liệu cho từng lựa chọn của Q3D.1, từ khoá nhận ra nhánh, cụm từ người dùng hay gõ
                     để mở từng mục tư liệu, vài đường đi đặc biệt (overrides).
  feedback.json      lời phản hồi cho từng lựa chọn ("Q2A.1.B") và cho từng câu ("Q2A.1"), hiện trước câu kế tiếp.

Quy tắc đọc văn bản gốc (giống cách người đọc kịch bản):
  - "Q2A.2." dưới "IF B hoặc C:" -> mã app Q2A.2_BC; dưới "ALL:" hoặc không có IF -> Q2A.2.
  - Các câu liền nhau trong cùng một khối IF đi nối tiếp; câu cuối khối -> câu đầu khối ALL (nếu có), không thì
    theo mũi tên "→" của khối / của nhánh.
  - Câu đứng trước các khối IF: lựa chọn chữ X -> câu đầu của khối có X.
  - "Lựa chọn → Branch 2A." -> lựa chọn đó vào nhánh 2A; "→ Stage 3A hoặc 3B." -> mặc định 3A, AI có thể đề nghị 3B;
    "→ Stage 3D nếu ..." -> chỉ đi 3D khi điều kiện đúng (AI nhận ra), không thì theo đích còn lại.
Những gì app cần mà bản nhóm không có (câu nhập tự do Q1.1_H, Q3D.F, lựa chọn "suy ngẫm thêm" ở Q2.F để vẫn tới
được nhánh Stage 3 mà mũi tên của nhánh chỉ tới) được đánh dấu "added_by_converter": true để nhóm rà soát.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAINTINGS = ROOT / "content" / "paintings"
TEMPLATE = ROOT / "content" / "templates" / "script_template.json"

Q_RE = re.compile(r"^Q(\d[0-9A-Z]*(?:\.[0-9A-Z]+)?)\.\s+(.*)$")
OPT_RE = re.compile(r"^\*\s+([A-H])\.\s+(.*)$")
FREE_RE = re.compile(r"^[-*]\s+Free input\.?$", re.I)
IF_RE = re.compile(r"^IF\s+(.+?):\s*$")
SECTION_RE = re.compile(r"^(STAGE\s+(\d)\b.*|BRANCH\s+(\d[A-F])\.\s*(.*)|CROSS-BRANCH QUESTIONS.*|CONTEXT DATABASE.*)$",
                        re.I)
CTX_LINE_RE = re.compile(r"^(?:Hiển thị\s+)?Context\s*([A-Z]\d+)?\s*:\s*(.*)$", re.I)


def load(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def letters_of(cond: str) -> str:
    """'B hoặc C' -> 'BC'; 'A' -> 'A'; 'E hoặc F' -> 'EF'; 'H (free input)' -> 'H'."""
    cond = re.sub(r"\(.*?\)", "", cond)
    return "".join(re.findall(r"\b([A-H])\b", cond))


def strip_label(label: str) -> tuple[str, str]:
    """'Gương mặt → Branch 2A.' -> ('Gương mặt', 'Branch 2A'). Bỏ dấu chấm cuối của nhãn."""
    head, _, arrow = label.partition("→")
    head = head.strip().rstrip(".").strip()
    return head, arrow.strip().rstrip(".").strip()


# ---------------------------------------------------------------------------------------------------------------
# ĐỌC VĂN BẢN GỐC
# ---------------------------------------------------------------------------------------------------------------
class Block:
    def __init__(self, cond: str | None):
        self.cond = cond              # None (đầu mục), "ALL", hoặc chữ cái ("BC")
        self.questions: list[dict] = []
        self.arrows: list[str] = []
        self.contexts: list[str] = []
        self.notes: list[str] = []


class Section:
    def __init__(self, kind: str, key: str, title: str = ""):
        self.kind = kind              # stage1 | branch | exit | cross | stage4 | stage3 | stage2
        self.key = key                # "1", "2A", "2.F", "4"...
        self.title = title
        self.goal = ""
        self.blocks: list[Block] = [Block(None)]
        self.lines: list[str] = []    # dòng ghi chú (vd "Nhánh này được kích hoạt khi...")
        self.cross: list[dict] = []

    @property
    def block(self) -> Block:
        return self.blocks[-1]


def parse(source: str) -> list[Section]:
    lines = source.lstrip("﻿").split("\n")
    sections: list[Section] = []
    cur: Section | None = None
    q: dict | None = None
    for n, raw in enumerate(lines, 1):
        t = raw.strip()
        if not t:
            continue
        m = SECTION_RE.match(t)
        if m:
            q = None
            up = t.upper()
            if up.startswith("CONTEXT DATABASE"):
                break
            if up.startswith("CROSS-BRANCH"):
                cur = Section("cross", "cross")
            elif up.startswith("STAGE 2 EXIT"):
                cur = Section("exit", "2.F")
            elif m.group(3):
                cur = Section("branch", m.group(3).upper(), m.group(4).strip())
            else:
                st = m.group(2)
                cur = Section({"1": "stage1", "4": "stage4"}.get(st, f"stage{st}"), st, t)
            sections.append(cur)
            continue
        if cur is None:
            continue
        if t.startswith("Mục tiêu"):
            cur.goal = t.split(":", 1)[-1].strip()
            continue
        if cur.kind == "cross":
            mi = IF_RE.match(t)
            if mi:
                cur.cross.append({"branches": re.findall(r"2[A-F]", mi.group(1)), "or": "hoặc" in mi.group(1),
                                  "questions": []})
            elif t.startswith("*") and cur.cross:
                cur.cross[-1]["questions"].append(t.lstrip("* ").strip())
            continue
        mi = IF_RE.match(t)
        if mi:
            cur.blocks.append(Block(letters_of(mi.group(1)) or mi.group(1)))
            q = None
            continue
        if t.rstrip(":") == "ALL":
            cur.blocks.append(Block("ALL"))
            q = None
            continue
        mq = Q_RE.match(t)
        if mq:
            q = {"num": mq.group(1), "text": mq.group(2).strip(), "options": [], "free": False, "line": n}
            cur.block.questions.append(q)
            continue
        mo = OPT_RE.match(t)
        if mo and q is not None:
            q["options"].append({"id": mo.group(1), "raw": mo.group(2).strip()})
            continue
        if FREE_RE.match(t) and q is not None:
            q["free"] = True
            continue
        if t.startswith("→"):
            cur.block.arrows.append(t.lstrip("→ ").strip())
            continue
        mc = CTX_LINE_RE.match(t)
        if mc:
            cur.block.contexts.append(((mc.group(1) or "").upper(), mc.group(2).strip()))
            continue
        cur.block.notes.append(t)
        cur.lines.append(t)
    for sec in sections:
        implicit_all(sec)
    return sections


def implicit_all(sec: Section) -> None:
    """Khối IF cuối cùng có câu mà không khối IF nào khác có (vd nhánh 2C của School of Athens: "IF E: Q2C.2 …
    Q2C.3 …" mà không ghi "ALL:"), thì câu đó là câu chung cho mọi lựa chọn: tách ra thành khối ALL."""
    conds = [b for b in sec.blocks if b.cond not in (None, "ALL") and b.questions]
    if len(conds) < 2 or any(b.cond == "ALL" for b in sec.blocks):
        return
    last = conds[-1]
    others = {q["num"] for b in conds[:-1] for q in b.questions}
    k = len(last.questions)
    while k > 0 and last.questions[k - 1]["num"] not in others:
        k -= 1
    if k == 0 or k == len(last.questions):
        return
    tail = Block("ALL")
    tail.questions = last.questions[k:]
    last.questions = last.questions[:k]
    tail.arrows, last.arrows = last.arrows, []
    tail.contexts, last.contexts = last.contexts, []
    sec.blocks.insert(sec.blocks.index(last) + 1, tail)


# ---------------------------------------------------------------------------------------------------------------
# ĐIỀU HƯỚNG
# ---------------------------------------------------------------------------------------------------------------
def nav_q(qid: str) -> dict:
    return {"type": "question", "id": qid}


def nav_b(code: str) -> dict:
    return {"type": "branch", "id": f"BRANCH_{code}"}


STAGE4 = {"type": "stage", "id": "STAGE_4"}


def target_of(part: str) -> dict | None:
    """Một vế của mũi tên -> đích. 'Stage 3A' / '3B' / 'Branch 2F' / 'Stage 4' / 'Q3D.1' / 'Q4.5'."""
    m = re.search(r"\bQ(\d[0-9A-Z]*\.[0-9A-Z]+)\b", part)
    if m:
        return nav_q("Q" + m.group(1))
    if re.search(r"Revisit branch tương ứng", part, re.I):
        return {"type": "dynamic", "rule": "revisit_branch_of_selected_detail"}
    if re.search(r"Revisit branch", part, re.I):
        return {"type": "dynamic", "rule": "return_current_branch"}
    if re.search(r"danh sách 2A", part, re.I):
        return {"type": "dynamic", "rule": "open_unexplored_branch_list"}
    if re.search(r"Cross-branch questions", part, re.I):
        return {"type": "dynamic", "rule": "cross_branch_questions"}
    m = re.search(r"\b([23][A-F])\b", part)
    if m:
        return nav_b(m.group(1))
    if re.search(r"Stage\s*4", part, re.I):
        return dict(STAGE4)
    return None


def parse_arrow(text: str) -> dict:
    """Mũi tên cuối khối -> {default, alternative, conditional[]}. Rỗng nếu không chỉ tới đâu cả."""
    text = re.sub(r"Sau đó Q2\.F\.?", "", text).strip()
    out: dict = {"default": None, "alternative": None, "conditional": []}
    for part in re.split(r"\s+hoặc\s+|,\s*hoặc\s+", text):
        cond = None
        if " nếu " in f" {part} ":
            part, _, cond = part.partition("nếu")
            cond = cond.strip().rstrip(".,;")
        tgt = target_of(part)
        if tgt is None:
            continue
        if cond:
            out["conditional"].append({"condition": cond.strip().rstrip(".") or "người dùng muốn", "next": tgt})
        elif out["default"] is None:
            out["default"] = tgt
        elif out["alternative"] is None and tgt != out["default"]:
            out["alternative"] = tgt
    if out["default"] is None and out["conditional"] and not re.search(r"hoặc", text):
        out["default"] = None
    return out


def apply_route(q: dict, route: dict | None) -> None:
    if not route:
        return
    if route.get("default"):
        q["default_next"] = route["default"]
    if route.get("alternative"):
        q["alternative_next"] = route["alternative"]
    if route.get("conditional"):
        q["conditional_next"] = route["conditional"]


# ---------------------------------------------------------------------------------------------------------------
# DỰNG KỊCH BẢN APP
# ---------------------------------------------------------------------------------------------------------------
class Builder:
    def __init__(self, pid: str):
        self.pid = pid
        self.dir = PAINTINGS / pid
        self.team = load(self.dir / "team_script.json")
        self.cfg = load(self.dir / "team_import.json")
        fb = self.dir / "feedback.json"
        self.fb = load(fb) if fb.exists() else {}
        self.painting = load(self.dir / "painting.json")
        self.tpl = load(TEMPLATE)["skeleton"]
        self.sections = parse(self.team["source_script"])
        self.nodes_by_line = {n["source_line_start"]: n for n in self.team.get("question_nodes", [])}
        self.ctx_map: dict = self.cfg.get("context_ids", {})    # đổi mã tư liệu (vd M1 -> C1)
        self.warn: list[str] = []

    def cid(self, c: str) -> str:
        return self.ctx_map.get(c, c)

    # ---- câu hỏi ----
    def make_q(self, sec: Section, blk: Block, q: dict) -> dict:
        num = q["num"]
        if sec.kind == "stage1" and num == "1.1":
            qid = f"Q1.1_{blk.cond}"
        elif blk.cond and blk.cond != "ALL" and sec.kind != "stage1":
            qid = f"Q{num}_{blk.cond}"
        else:
            qid = f"Q{num}"
        node = self.nodes_by_line.get(q["line"])
        if node is None:
            self.warn.append(f"{qid}: không thấy node khớp dòng {q['line']} trong question_nodes")
        out: dict = {"id": qid, "text": q["text"],
                     "input_type": "free_text" if (q["free"] or not q["options"]) else "choice_with_free_input"}
        if blk.cond and blk.cond != "ALL":
            parent = "Q1" if sec.kind == "stage1" else "câu trước"
            out["condition"] = f"{parent} == {' hoặc '.join(blk.cond)}"
        opts = []
        for o in q["options"]:
            label, arrow = strip_label(o["raw"])
            opt: dict = {"id": o["id"], "label": label}
            if arrow:
                tgt = target_of(arrow)
                if tgt:
                    opt["next"] = tgt
                    if "Cross-branch 2" in arrow:
                        opt["note"] = f"Kịch bản gốc: {arrow} (đi nhánh đầu, so sánh sau ở Q2.F)"
            opts.append(opt)
        if opts:
            out["options"] = opts
            if len(opts) > 5:
                out["max_options_exception"] = True
        out["source"] = {"question": f"Q{num}", "node": node["id"] if node else None, "line": q["line"]}
        q["qid"] = qid
        return out

    def build(self) -> dict:
        stages: dict = {}
        all_q: dict = {}
        s2_branches: dict = {}
        s3_branches: dict = {}
        stage1_q: dict = {}
        stage4_q: dict = {}
        exit_q: dict = {}
        cross: list = []
        team_stages = {s["id"]: s for s in self.team.get("stages", [])}

        for sec in self.sections:
            if sec.kind == "cross":
                continue
            qs_out: dict = {}
            for blk in sec.blocks:
                for q in blk.questions:
                    node = self.make_q(sec, blk, q)
                    if node["id"] in all_q or node["id"] in qs_out:
                        self.warn.append(f"trùng mã câu {node['id']}")
                    qs_out[node["id"]] = node
            self.route_section(sec, qs_out)
            all_q.update(qs_out)
            if sec.kind == "stage1":
                stage1_q.update(qs_out)
            elif sec.kind == "stage4":
                stage4_q.update(qs_out)
            elif sec.kind == "exit":
                exit_q.update(qs_out)
            elif sec.kind == "branch":
                b = {"id": f"BRANCH_{sec.key}", "title": sec.title,
                     "entry_question": next(iter(qs_out)) if qs_out else None, "questions": qs_out}
                if sec.key == "3D":
                    acts = [x.lstrip("* ").strip().rstrip(".") for x in sec.lines if x.startswith("*")
                            and not x.lstrip("* ").startswith(("Yêu cầu", "Phân loại", "Chỉ", "Nếu", "Nhận",
                                                                "Sau câu"))]
                    if acts:
                        b["activation_conditions"] = acts
                    b["note"] = "Sau context: đặt một câu hỏi kết nối, không giảng giải thêm nếu người dùng không yêu cầu."
                (s2_branches if sec.key.startswith("2") else s3_branches)[b["id"]] = b

        # ---- câu so sánh hai nhánh ----
        for g in self.team.get("routing_summary", {}).get("cross_branch_triggers", []):
            cross.append({"if_explored": [f"BRANCH_{b}" for b in g["when_completed"]],
                          "questions": g["questions"], "input_type": "free_text_or_options",
                          "next_after_answer": {"type": "dynamic", "rule": "return_current_branch"}})

        self.stage1_extras(stage1_q, all_q)
        self.stage3d_extras(s3_branches, all_q)
        self.q2f(exit_q)
        self.stage4_extras(stage4_q)
        self.apply_overrides(all_q | exit_q)
        self.apply_feedback(all_q | exit_q | stage1_q)
        self.check_links(all_q | exit_q, s2_branches, s3_branches)

        st = lambda i: team_stages.get(f"stage_{i}", {})
        stages["STAGE_1"] = {"id": "STAGE_1", "name": st(1).get("title", "FIRST IMPRESSION"),
                             "goal": st(1).get("goal", ""), "questions": stage1_q}
        stages["STAGE_2"] = {"id": "STAGE_2", "name": st(2).get("title", "VISUAL DISCOVERY"),
                             "goal": st(2).get("goal", ""), "exit_hook": self.tpl["stage2_exit_hook"],
                             "branches": s2_branches, "exit_revisit": {"questions": exit_q},
                             "cross_branch_questions": cross}
        stages["STAGE_3"] = {"id": "STAGE_3", "name": st(3).get("title", "INTERPRETATION & CONTEXT"),
                             "goal": st(3).get("goal", ""), "branches": s3_branches}
        stages["STAGE_4"] = {"id": "STAGE_4", "name": st(4).get("title", "REFLECTION & REVISIT"),
                             "entry_question": "Q4.1", "questions": stage4_q,
                             "revisit_rule": self.tpl["stage4"].get("revisit_rule", "")}
        return self.assemble(stages)

    # ---- nối các câu trong một mục ----
    def route_section(self, sec: Section, qs: dict) -> None:
        blocks = [b for b in sec.blocks if b.questions or b.arrows]
        cond_blocks = [b for b in blocks if b.cond not in (None, "ALL")]
        all_blk = next((b for b in blocks if b.cond == "ALL"), None)

        def block_tail(blk: Block) -> dict | None:
            own = None
            for a in blk.arrows:
                r = parse_arrow(a)
                if r["default"] or r["conditional"]:
                    own = r
            return own

        # mũi tên đứng cuối mục (sau khối cuối cùng) áp dụng cho mọi khối không có mũi tên riêng
        section_arrow = block_tail(sec.blocks[-1]) if sec.blocks else None
        ctx_after = self.cfg.get("context_lines", {})

        def chain(blk: Block, tail: dict | None):
            ids = [q["qid"] for q in blk.questions]
            for a, b in zip(ids, ids[1:]):
                qs[a]["default_next"] = nav_q(b)
            if ids and tail:
                apply_route(qs[ids[-1]], tail)
            # "Context: ..." sau khối: hiện tư liệu sau câu cuối của khối
            for code, text in blk.contexts:
                codes = [self.cid(code)] if code else ctx_after.get(text, [])
                if not codes:
                    self.warn.append(f"{sec.key}: chưa gán mã cho dòng Context '{text}'")
                    continue
                last = qs[ids[-1]] if ids else None
                if last is None:
                    continue
                if code:      # "Context C1: ..." đứng TRƯỚC câu (nhánh 3D): gắn vào lựa chọn của Q3D.1 (xem cfg)
                    continue
                for o in last.get("options", []):
                    o.setdefault("context", [])
                    o["context"] += [c for c in codes if c not in o["context"]]
                if not last.get("options"):
                    last["context_after"] = codes

        head = sec.blocks[0]
        if cond_blocks or all_blk:
            # câu cuối của phần đầu: rẽ theo chữ cái
            chain(head, None)
            if head.questions:
                last = qs[head.questions[-1]["qid"]]
                for o in last.get("options", []):
                    if o.get("next"):
                        continue
                    tgt = next((b for b in cond_blocks if o["id"] in b.cond), None)
                    if tgt and tgt.questions:
                        o["next"] = nav_q(tgt.questions[0]["qid"])
                    elif tgt is None and all_blk and all_blk.questions:
                        o["next"] = nav_q(all_blk.questions[0]["qid"])
                    elif section_arrow and section_arrow["default"]:
                        o["next"] = section_arrow["default"]
            for b in cond_blocks:
                if not b.questions:
                    continue
                tail = {"default": nav_q(all_blk.questions[0]["qid"])} if all_blk and all_blk.questions \
                    else (block_tail(b) or section_arrow)
                chain(b, tail)
            if all_blk:
                chain(all_blk, block_tail(all_blk) or section_arrow)
        else:
            chain(head, block_tail(head) or section_arrow)

    # ---- phần app cần thêm ----
    def stage1_extras(self, s1: dict, all_q: dict) -> None:
        q1 = s1.get("Q1")
        if not q1:
            return
        for o in q1.get("options", []):
            if not o.get("next"):
                tgt = f"Q1.1_{o['id']}"
                o["next"] = nav_q(tgt)
        free = next((o for o in q1["options"] if re.search(r"free input", o["label"], re.I)), None)
        if free and f"Q1.1_{free['id']}" not in s1:
            qid = f"Q1.1_{free['id']}"
            node = dict(self.tpl["stage1_free_input"])
            node["id"] = qid
            node["text"] = self.cfg.get("q1_free_text", node["text"])
            node["condition"] = f"Q1 == {free['id']} (free input)"
            rules = json.loads(json.dumps(node["routing_rules"]))
            if self.cfg.get("q1_free_emotion_next"):
                rules[1]["next"] = self.cfg["q1_free_emotion_next"]
            rules[-1]["next"] = nav_q(self.cfg.get("q1_free_fallback", "Q1.1_G"))
            node["routing_rules"] = rules
            node.pop("feedback", None)
            s1[qid] = node
            all_q[qid] = node
        for qid, q in s1.items():   # Q1.1_*: lựa chọn chưa có đích -> theo mũi tên của khối (đã xử lý), không thì cfg
            pass

    def stage3d_extras(self, s3: dict, all_q: dict) -> None:
        b = s3.get("BRANCH_3D")
        if not b:
            return
        menu = b["questions"].get("Q3D.1")
        cmap = self.cfg.get("q3d_contexts", {})
        if menu:
            for o in menu.get("options", []):
                if o["id"] in cmap:
                    o["context"] = cmap[o["id"]]
                if re.search(r"free input", o["label"], re.I):
                    o["next"] = nav_q("Q3D.F")
        if "Q3D.F" not in b["questions"]:
            sec = next(s for s in self.sections if s.kind == "branch" and s.key == "3D")
            g = next((blk for blk in sec.blocks if blk.cond == "G"), None)
            handling = [x.lstrip("* ").strip() for x in (g.notes if g else []) if x.startswith("*")]
            node = {"id": "Q3D.F", "text": self.cfg.get("q3d_free_text",
                                                         "Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về "
                                                         "bức tranh? Hãy nhập câu hỏi của bạn vào ô bên dưới."),
                    "input_type": "free_text", "added_by_converter": True,
                    "handling": handling, "default_next": nav_q("Q3D.1")}
            b["questions"]["Q3D.F"] = node
            all_q["Q3D.F"] = node

    def q2f(self, exit_q: dict) -> None:
        q = exit_q.get("Q2.F")
        if not q:
            return
        q["text"] = self.cfg.get("q2f_text", q["text"])
        for o in q["options"]:
            if o["id"] in self.cfg.get("q2f_next", {}):
                o["next"] = self.cfg["q2f_next"][o["id"]]
            elif o.get("next", {}).get("id") == "BRANCH_3D":
                o["next"] = {"type": "dynamic", "rule": "pending_stage3_branch"}
                o["note"] = "Kịch bản gốc: → Stage 3D. Đi tới nhánh Stage 3 mà mũi tên của nhánh vừa xong chỉ tới " \
                            "(nhánh 3D khi mũi tên chỉ 3D); kiến thức lịch sử vẫn mở được bằng câu hỏi tự do."
        extra = self.cfg.get("q2f_extra")
        if extra:
            q["options"].append({**extra, "added_by_converter": True})
        q["max_options_exception"] = True
        q["note"] = "Hiển thị khi người dùng hoàn thành một nhánh Stage 2, trước khi chuyển sang Stage 3."

    def stage4_extras(self, s4: dict) -> None:
        q45 = s4.get("Q4.5")
        if q45:
            q45["default_next"] = nav_q("Q4.6") if "Q4.6" in s4 else {"type": "end", "id": "AUTO_ASSESSMENT"}

    def apply_overrides(self, qs: dict) -> None:
        for key, val in self.cfg.get("overrides", {}).items():
            qid, _, oid = key.partition("#")
            if qid not in qs:
                self.warn.append(f"override: không có câu {qid}")
                continue
            tgt = qs[qid]
            if oid:
                tgt = next((o for o in tgt.get("options", []) if o["id"] == oid), None)
                if tgt is None:
                    self.warn.append(f"override: không có lựa chọn {key}")
                    continue
            for k, v in val.items():
                if v is None:
                    tgt.pop(k, None)
                else:
                    tgt[k] = v

    def apply_feedback(self, qs: dict) -> None:
        opt_fb = self.fb.get("options", {})
        q_fb = self.fb.get("questions", {})
        for qid, q in qs.items():
            if qid in q_fb:
                q["feedback"] = q_fb[qid]
            for o in q.get("options", []):
                k = f"{qid}#{o['id']}"
                if k in opt_fb:
                    o["feedback"] = opt_fb[k]
                    # feedback đứng cuối lựa chọn (giống Mona Lisa)
                    o["feedback"] = o.pop("feedback")

    def check_links(self, qs: dict, s2: dict, s3: dict) -> None:
        def ok(nav):
            if not nav:
                return True
            t = nav.get("type")
            if t == "question":
                return nav["id"] in qs
            if t == "branch":
                return nav["id"] in s2 or nav["id"] in s3
            return True
        for qid, q in qs.items():
            for k in ("default_next", "alternative_next"):
                if not ok(q.get(k)):
                    self.warn.append(f"{qid}.{k} -> {q[k]} không tồn tại")
            for c in q.get("conditional_next", []) or []:
                if not ok(c["next"]):
                    self.warn.append(f"{qid}.conditional -> {c['next']} không tồn tại")
            for o in q.get("options", []):
                if not ok(o.get("next")):
                    self.warn.append(f"{qid}.{o['id']} -> {o['next']} không tồn tại")
            has_out = q.get("default_next") or q.get("routing_rules") or (
                q.get("options") and all(o.get("next") for o in q["options"]))
            if not has_out:
                self.warn.append(f"{qid}: không có đường đi tiếp")

    # ---- ráp lại ----
    def contexts(self) -> dict:
        items = {}
        for c in self.team.get("context_database", []):
            cid = self.cid(c["id"])
            topic = self.cfg.get("context_topics", {}).get(cid)    # tên hiển thị tiếng Việt nếu nhóm viết tiếng Anh
            item = {"topic": topic or c["topic"], "content": c["content"],
                    "trigger_condition": self.cfg.get("context_triggers", {}).get(cid, c["topic"])}
            if c.get("source_notes"):
                item["sources"] = c["source_notes"]
            if topic:
                item["source_topic"] = c["topic"]
            if c["id"] != cid:
                item["source_id"] = c["id"]
            items[cid] = item
        for cid, item in self.cfg.get("extra_contexts", {}).items():
            items[cid] = {**item, "added_by_converter": True}
        return {"items": items, "rules": self.cfg.get("context_rules", [])}

    def assemble(self, stages: dict) -> dict:
        p = self.painting
        art = self.team["artwork"]
        title_vi = p.get("title") or art["title"]
        tpl = self.tpl
        meta = {
            "app_name": "AURA", "target_artwork": title_vi, "artist": p.get("artist") or art["artist"],
            "language": "vi", "version": "team-1.0", "purpose": tpl["purpose"],
            "entry_point": nav_q("Q1"),
            "conventions": tpl["conventions"],
            "opening_question": self.cfg.get("opening_question") or (
                f"Chào bạn, mình là AURA. Hôm nay mình cùng nhau nhìn chậm bức {title_vi} của "
                f"{p.get('artist')} nhé. Trước khi bắt đầu, bạn mong muốn tìm hiểu gì về bức tranh này?"),
            "starter_prompts": self.cfg["starter_prompts"],
            "source": {
                "kind": "team_script", "file": "team_script.json", "artwork_id": art.get("id"),
                "title": art.get("title"), "schema_version": self.team.get("schema_version"),
                "sha1": hashlib.sha1((self.dir / "team_script.json").read_bytes()).hexdigest(),
                "converter": "tools/import_team_script.py",
            },
            "status": "approved", "reviewed": True,
        }
        old = self.dir / "script.json"
        if old.exists():
            prev = load(old).get("meta", {})
            if prev.get("artwork"):
                meta["artwork"] = prev["artwork"]
        general = json.loads(json.dumps(tpl["general_rules"]))
        general["team_rules"] = self.team.get("global_rules", [])
        general["team_runtime_notes"] = self.team.get("runtime_design", {}).get("important", [])
        ai = json.loads(json.dumps(tpl["ai_behavior"]))
        ai["context_policy"] = list(dict.fromkeys(ai.get("context_policy", []) +
                                                  self.team.get("post_context_behavior", [])))
        ai["do_not"] = list(dict.fromkeys(ai.get("do_not", []) + self.cfg.get("do_not", [])))
        ai["free_input_keyword_routing"] = self.cfg["branch_keywords"]
        nav = json.loads(json.dumps(tpl["navigation_schema"]))
        n2 = len(stages["STAGE_2"]["branches"])
        if n2 != 5:
            nav["dynamic_rules"]["open_unexplored_branch_list"] = nav["dynamic_rules"][
                "open_unexplored_branch_list"].replace("2A-2E", f"2A-2{chr(64 + n2)}")
        out = {"meta": meta, "general_rules": general, "ai_behavior": ai, "navigation_schema": nav,
               "context_database": self.contexts(), "stages": stages, "end_nodes": tpl["end_nodes"]}
        return out


def summary(script: dict) -> str:
    lines = []
    nq = no = 0
    for sid, st in script["stages"].items():
        groups = {"": st.get("questions", {})} | {b: v["questions"] for b, v in st.get("branches", {}).items()}
        groups |= {"EXIT": st.get("exit_revisit", {}).get("questions", {})} if st.get("exit_revisit") else {}
        for g, qs in groups.items():
            for qid, q in qs.items():
                nq += 1
                no += len(q.get("options", []))
                nxt = q.get("default_next") or (q.get("routing_rules") and "rules")
                opts = " | ".join(f"{o['id']}:{o['label'][:28]}->{(o.get('next') or {}).get('id') or (o.get('next') or {}).get('rule', '')}"
                                  for o in q.get("options", []))
                lines.append(f"{sid:8} {g:10} {qid:12} def={nxt and (nxt if isinstance(nxt, str) else nxt.get('id') or nxt.get('rule'))}"
                             f" alt={(q.get('alternative_next') or {}).get('id', '')} cond={[c['next'].get('id') for c in q.get('conditional_next', [])]}"
                             f"\n      {q['text'][:90]}\n      {opts}")
    lines.append(f"TỔNG: {nq} câu, {no} lựa chọn")
    return "\n".join(lines)


def run(pid: str, check: bool) -> int:
    b = Builder(pid)
    script = b.build()
    if check:
        print(summary(script))
    for w in b.warn:
        print("CẢNH BÁO:", w)
    if not check:
        out = PAINTINGS / pid / "script.json"
        out.write_text(json.dumps(script, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        nq = sum(1 for _ in _iter_q(script))
        print(f"{pid}: đã ghi script.json ({nq} câu)")
    return 1 if b.warn else 0


def _iter_q(script):
    for st in script["stages"].values():
        yield from st.get("questions", {}).values()
        for b in st.get("branches", {}).values():
            yield from b["questions"].values()
        yield from st.get("exit_revisit", {}).get("questions", {}).values()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    ids = a.ids or ([p.name for p in sorted(PAINTINGS.iterdir()) if (p / "team_script.json").exists()]
                    if a.all else [])
    if not ids:
        ap.error("cần mã tranh hoặc --all")
    rc = 0
    for pid in ids:
        rc |= run(pid, a.check)
    sys.exit(rc)


if __name__ == "__main__":
    main()
