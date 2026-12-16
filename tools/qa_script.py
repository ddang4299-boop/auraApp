"""
Kiểm thử LOGIC và CHẤT LƯỢNG kịch bản Socratic AURA, theo đặc tả docs/SCRIPT_SPEC.md
(rút ra từ các kịch bản viết tay; ngưỡng số lượng nằm trong content/templates/script_template.json).

    python tools/qa_script.py                              # mọi kịch bản: content/paintings/*/script.json
    python tools/qa_script.py path/to/X.json               # một (vài) file
    python tools/qa_script.py X.json --sims 300            # tăng số lượt chạy mô phỏng
    python tools/qa_script.py X.json --sources content/paintings/x/sources.json --judge 25
    python tools/qa_script.py --json report.json           # ghi báo cáo đầy đủ

Bốn lớp kiểm tra:
  1. CẤU TRÚC   khóa bắt buộc, 5 nhánh mỗi Stage 2/3, Q1 / Q2.F / Q4.1 / Q4.5, Q2.F đủ 6 lối, mã tư liệu tồn tại...
  2. ĐỒ THỊ     từ Q1 tới được mọi câu (tính cả luật dynamic của engine), mọi câu đi tới được kết thúc,
                không câu cụt, không vòng lặp không lối ra.
  3. MÔ PHỎNG   chạy ENGINE THẬT (chế độ offline, không cần key) hàng trăm lượt với người dùng giả
                (bấm lựa chọn, gõ tự do, "không biết", hỏi ngược...): phải kết thúc, không lỗi, không kẹt.
  4. CHẤT LƯỢNG văn phong theo 2 kịch bản chuẩn: 1 câu hỏi/lượt, không phán đúng-sai, không lộ kiến thức sớm,
                lựa chọn không trùng, đủ feedback, thống kê nằm trong ngưỡng; tuỳ chọn --judge: LLM chấm mẫu,
                --sources: đối chiếu tư liệu với nguồn đã crawl.

Mức: ERROR (phải sửa, kịch bản không đạt) | WARN (nên xem) | INFO.  Thoát mã 1 nếu có ERROR.
"""
from __future__ import annotations

import argparse
import json
import random
import re
import statistics
import sys
import traceback
from collections import Counter, defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

STAGES = ("STAGE_1", "STAGE_2", "STAGE_3", "STAGE_4")
S2 = [f"BRANCH_2{c}" for c in "ABCDE"]
S3 = [f"BRANCH_3{c}" for c in "ABCDE"]
DYNAMIC_RULES = {"return_current_branch", "open_unexplored_branch_list", "cross_branch_questions",
                 "pending_stage3_branch", "q1_1_by_emotion", "branch_by_detail_in_free_input",
                 "revisit_branch_of_selected_detail", "explore_new_detail_or_3c"}
Q2F_RULES = ["return_current_branch", "open_unexplored_branch_list", "cross_branch_questions",
             "pending_stage3_branch"]
THRESH = {  # khoảng số lượng hợp lý (xem SCRIPT_SPEC.md mục 10); file khuôn có "qa_thresholds" thì dùng số trong đó
    "questions": (90, 200), "options": (320, 800), "s2_branch": (5, 24), "s3_branch": (4, 20),
    "contexts": (7, 16), "stage4": (12, 16),
}
try:
    THRESH.update({k: tuple(v) for k, v in json.loads((ROOT / "content" / "templates" / "script_template.json")
                                                      .read_text(encoding="utf-8")).get("qa_thresholds", {}).items()})
except (OSError, ValueError):
    pass
Q1_FREE_RE = re.compile(r"free input|nhập tự do", re.I)
Q1_PLAIN_RE = re.compile(r"không có cảm xúc|khó xác định|chưa (rõ|xác định)", re.I)
JUDGE_RE = re.compile(r"^\s*(đúng|chính xác|sai|không phải|thực ra|thật ra|hay quá|tuyệt vời|giỏi|bạn nói đúng|"
                      r"ý kiến hay|cảm ơn|câu trả lời (hay|thú vị)|rất hay)", re.I)
CONCLUDE_RE = re.compile(r"\b(thực chất|sự thật là|đáp án là|câu trả lời đúng|chắc chắn là)\b", re.I)
EARLY_KNOWLEDGE_RE = re.compile(r"\b(1[3-6]\d\d|thế kỷ|sfumato|chiaroscuro|tempera|sơn dầu|phối cảnh khí quyển|"
                                r"atmospheric|perspective|phục hưng)\b", re.I)
PLACEHOLDER_RE = re.compile(r"TODO|TBD|lorem|<[^>]+>|\{\{|\.\.\.\s*$|xxx", re.I)
VI_RE = re.compile(r"[àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđ]", re.I)


# ============================================================================ tiện ích

class Report:
    def __init__(self, name: str):
        self.name = name
        self.items: list[dict] = []
        self.stats: dict = {}

    def add(self, level: str, check: str, msg: str, where: str = ""):
        self.items.append({"level": level, "check": check, "where": where, "msg": msg})

    def err(self, check, msg, where=""):
        self.add("ERROR", check, msg, where)

    def warn(self, check, msg, where=""):
        self.add("WARN", check, msg, where)

    def info(self, check, msg, where=""):
        self.add("INFO", check, msg, where)

    def count(self, level):
        return sum(1 for i in self.items if i["level"] == level)

    @property
    def ok(self):
        return self.count("ERROR") == 0


def collect(d: dict):
    """qid -> (node, stage, branch|None); branches: bid -> (branch_dict, stage)."""
    qs, bs = {}, {}
    for sid, st in d.get("stages", {}).items():
        for qid, q in (st.get("questions") or {}).items():
            qs[qid] = (q, sid, None)
        for qid, q in ((st.get("exit_revisit") or {}).get("questions") or {}).items():
            qs[qid] = (q, sid, None)
        for bid, b in (st.get("branches") or {}).items():
            bs[bid] = (b, sid)
            for qid, q in (b.get("questions") or {}).items():
                qs[qid] = (q, sid, bid)
    return qs, bs


def navs_of(q: dict):
    """Mọi điều hướng có thể đi ra từ một câu (kèm nhãn nơi khai báo)."""
    out = []
    for k in ("default_next", "alternative_next"):
        if isinstance(q.get(k), dict):
            out.append((k, q[k]))
    for c in q.get("conditional_next") or []:
        if isinstance(c, dict) and isinstance(c.get("next"), dict):
            out.append(("conditional_next", c["next"]))
    for r in q.get("routing_rules") or []:
        if isinstance(r, dict) and isinstance(r.get("next"), dict):
            out.append(("routing_rules", r["next"]))
    for o in q.get("options") or []:
        if isinstance(o.get("next"), dict):
            out.append((f"option {o.get('id')}", o["next"]))
    return out


# ============================================================================ 1. cấu trúc

def check_structure(d: dict, rep: Report) -> bool:
    """Trả True nếu lỗi nặng tới mức không kiểm tra tiếp được (thiếu khóa gốc / stage)."""
    for k in ("meta", "general_rules", "ai_behavior", "navigation_schema", "context_database", "stages", "end_nodes"):
        if k not in d:
            rep.err("structure", f"thiếu khóa gốc '{k}'")
    if not rep.ok:
        return True
    st = d["stages"]
    for s in STAGES:
        if s not in st:
            rep.err("structure", f"thiếu {s}")
    if not rep.ok:
        return True
    qs, bs = collect(d)
    ctx = d["context_database"].get("items") or {}

    # ids trùng giữa các nhánh (collect sẽ ghi đè -> mất câu)
    seen = Counter()
    for sid, stg in st.items():
        for qid in (stg.get("questions") or {}):
            seen[qid] += 1
        for qid in ((stg.get("exit_revisit") or {}).get("questions") or {}):
            seen[qid] += 1
        for b in (stg.get("branches") or {}).values():
            for qid in (b.get("questions") or {}):
                seen[qid] += 1
    for qid, n in seen.items():
        if n > 1:
            rep.err("structure", f"id câu hỏi bị trùng {n} lần", qid)
    for qid, (q, _, _) in qs.items():
        if q.get("id") and q["id"] != qid:
            rep.err("structure", f"trường id = '{q['id']}' khác khóa", qid)

    meta = d["meta"]
    # Kịch bản nhóm tự viết (tools/import_team_script.py) không theo khuôn sinh tự động: số nhánh, Q2.F,
    # Q1/Q1.1, Q4.5 là lựa chọn của nhóm. Các quy ước của khuôn chỉ còn là cảnh báo; lỗi đồ thị/engine vẫn là lỗi.
    team = (meta.get("source") or {}).get("kind") == "team_script"
    conv = rep.warn if team else rep.err
    s2 = sorted((st["STAGE_2"].get("branches") or {}).keys()) if team else S2
    ep = (meta.get("entry_point") or {}).get("id")
    if ep != "Q1" or "Q1" not in qs:
        rep.err("structure", f"meta.entry_point phải là Q1 và Q1 phải tồn tại (đang là {ep!r})")
    for k in ("target_artwork", "artist", "opening_question", "starter_prompts"):
        if not meta.get(k):
            rep.warn("structure", f"meta thiếu '{k}'")
    sp = meta.get("starter_prompts") or []
    if sp and (len(sp) != 4 or "tự cảm nhận" not in sp[0]):
        rep.warn("structure", "starter_prompts nên có 4 câu, câu đầu 'Mình muốn tự cảm nhận bức tranh trước'")

    # Stage 2 / 3: đúng 5 nhánh
    for sid, want in (("STAGE_2", S2), ("STAGE_3", S3)):
        have = list((st[sid].get("branches") or {}).keys())
        if team and len(have) >= 3 and all(h.startswith(f"BRANCH_{sid[-1]}") for h in have):
            continue
        if sorted(have) != want:
            rep.err("structure", f"{sid} phải có đúng các nhánh {want}, đang có {have}")
    for bid, (b, sid) in bs.items():
        if not b.get("title"):
            rep.warn("structure", "nhánh thiếu title", bid)
        if b.get("entry_question") not in qs:
            rep.err("structure", f"entry_question '{b.get('entry_question')}' không tồn tại", bid)
        for r in b.get("entry_rules") or []:
            if r.get("start_at") not in qs:
                rep.err("structure", f"entry_rules.start_at '{r.get('start_at')}' không tồn tại", bid)
        pref = "Q" + bid[-2:]
        for qid in (b.get("questions") or {}):
            if not qid.startswith(pref):
                rep.warn("structure", f"id câu không theo quy ước '{pref}…'", f"{bid}/{qid}")
    if "BRANCH_2E" in bs and not bs["BRANCH_2E"][0].get("entry_rules"):
        rep.warn("structure", "BRANCH_2E (bố cục/màu/ánh sáng) nên có entry_rules cho entry_hint color_light")

    # Q2.F + exit hook + cross
    st2 = st["STAGE_2"]
    if (st2.get("exit_hook") or {}).get("question") != "Q2.F":
        rep.err("structure", "STAGE_2.exit_hook.question phải là Q2.F")
    q2f = qs.get("Q2.F", (None,))[0]
    if not q2f:
        rep.err("structure", "thiếu Q2.F trong STAGE_2.exit_revisit")
    else:
        targets = [(o.get("next") or {}) for o in q2f.get("options", [])]
        rules = [t.get("rule") for t in targets if t.get("type") == "dynamic"]
        if rules != Q2F_RULES:
            conv("structure", f"Q2.F phải có 4 lối dynamic theo thứ tự {Q2F_RULES}, đang có {rules}")
        if not any(t.get("type") == "question" and t.get("id") == "Q1" for t in targets):
            conv("structure", "Q2.F thiếu lối 'Quay lại ấn tượng ban đầu' -> Q1 (revisit)")
        if not any(t.get("type") == "stage" and t.get("id") == "STAGE_4" for t in targets):
            rep.err("structure", "Q2.F thiếu lối 'Kết thúc phần khám phá' -> STAGE_4")
    cross = st2.get("cross_branch_questions")
    if not isinstance(cross, list) or not cross:
        rep.err("structure", "STAGE_2.cross_branch_questions phải là danh sách nhóm không rỗng")
    else:
        for i, g in enumerate(cross):
            ie = g.get("if_explored") or []
            if len(ie) < 2 or any(b not in s2 for b in ie):
                rep.err("structure", f"nhóm {i}: if_explored phải gồm ≥2 nhánh Stage 2", "cross_branch_questions")
            if not g.get("questions"):
                rep.err("structure", f"nhóm {i}: thiếu questions", "cross_branch_questions")
            nx = g.get("next_after_answer") or {}
            if nx.get("type") != "dynamic" or nx.get("rule") not in DYNAMIC_RULES:
                rep.err("structure", f"nhóm {i}: next_after_answer phải là dynamic hợp lệ", "cross_branch_questions")
        pairs = {tuple(sorted(g.get("if_explored") or [])) for g in cross}
        if len(pairs) < 3:
            rep.warn("structure", f"chỉ có {len(pairs)} cặp nhánh để so sánh (chuẩn: 5–8)", "cross_branch_questions")

    # Stage 1
    q1 = qs.get("Q1", (None,))[0]
    if q1:
        opts = q1.get("options") or []
        if not 7 <= len(opts) <= 10:
            conv("stage1", f"Q1 nên có 8–9 lựa chọn (đang {len(opts)})", "Q1")
        free = [o for o in opts if Q1_FREE_RE.search(o.get("label", ""))]
        plain = [o for o in opts if o not in free and Q1_PLAIN_RE.search(o.get("label", ""))]
        if len(free) != 1 or opts and opts[-1] not in free:
            rep.err("stage1", "Q1 phải có đúng 1 lựa chọn 'Cảm nhận khác (free input)' ở cuối", "Q1")
        if not plain:
            conv("stage1", "Q1 thiếu lựa chọn 'Không có cảm xúc đặc biệt' (engine nhận bằng regex)", "Q1")
        for o in opts:
            want = f"Q1.1_{o.get('id')}"
            nx = o.get("next") or {}
            if nx.get("id") != want or want not in qs:
                (rep.err if want not in qs and nx.get("id") == want else conv)("stage1", f"lựa chọn {o.get('id')} phải -> {want} (và câu đó phải tồn tại)", "Q1")
        hit = set()
        for o in opts:
            q11 = qs.get(f"Q1.1_{o.get('id')}", (None,))[0]
            if not q11:
                continue
            if q11.get("condition") is None:
                rep.warn("stage1", "thiếu 'condition' (Q1 == X)", f"Q1.1_{o.get('id')}")
            if o in free:
                if q11.get("input_type") != "free_text" or not q11.get("routing_rules"):
                    conv("stage1", "câu sau 'free input' phải là free_text có routing_rules", f"Q1.1_{o['id']}")
                continue
            dests = {(x.get("next") or {}).get("id") for x in q11.get("options", [])}
            hit |= dests
            if not dests <= set(s2):
                conv("stage1", f"mọi lựa chọn phải dẫn vào nhánh Stage 2 (đang có {dests - set(s2)})",
                        f"Q1.1_{o['id']}")
            if o in plain and len(dests & set(s2)) < 4:
                rep.warn("stage1", "câu 'không có cảm xúc' nên cho chọn đủ 5 nhánh", f"Q1.1_{o['id']}")
        if set(s2) - hit:
            conv("stage1", f"nhánh chưa có câu Q1.1 nào dẫn tới: {sorted(set(s2) - hit)}")

    # Stage 4
    s4 = st["STAGE_4"]
    if s4.get("entry_question") != "Q4.1" or "Q4.1" not in qs:
        rep.err("stage4", "STAGE_4.entry_question phải là Q4.1 (và tồn tại)")
    q45 = qs.get("Q4.5", (None,))[0]
    if not q45:
        rep.err("stage4", "thiếu Q4.5 (engine dùng để kết thúc / quay về sau revisit)")
    elif (q45.get("default_next") or {}).get("type") != "end":
        conv("stage4", "Q4.5 phải -> end AUTO_ASSESSMENT", "Q4.5")
    if "AUTO_ASSESSMENT" not in (d.get("end_nodes") or {}):
        rep.err("stage4", "end_nodes thiếu AUTO_ASSESSMENT")

    # tư liệu
    used = Counter()
    for qid, (q, _, _) in qs.items():
        for o in q.get("options") or []:
            for c in o.get("context") or []:
                used[c] += 1
                if c not in ctx:
                    rep.err("context", f"mã tư liệu '{c}' không tồn tại", f"{qid}.{o.get('id')}")
        for c in (q.get("context_trigger") or {}).get("context", []):
            used[c] += 1
            if c not in ctx:
                rep.err("context", f"context_trigger '{c}' không tồn tại", qid)
    for r in d["context_database"].get("rules") or []:
        for c in r.get("show") or []:
            used[c] += 1
            if c not in ctx:
                rep.err("context", f"rules.show '{c}' không tồn tại")
    for c, it in ctx.items():
        for k in ("topic", "content", "trigger_condition"):
            if not it.get(k):
                rep.err("context", f"thiếu '{k}'", c)
        if not used[c]:
            rep.warn("context", "mục tư liệu không được câu hỏi / luật nào gọi tới", c)

    # định tuyến từ khoá
    kw = (d["ai_behavior"].get("free_input_keyword_routing") or {})
    team = ((d["meta"].get("source") or {}).get("kind") == "team_script")
    for b in (sorted(k for k in bs if k.startswith("BRANCH_2")) if team else S2) + ["BRANCH_3D"]:
        if not kw.get(b):
            rep.err("routing", f"free_input_keyword_routing thiếu {b}")
    owner = defaultdict(set)
    for b, words in kw.items():
        if b not in bs:
            rep.err("routing", f"free_input_keyword_routing có nhánh lạ {b}")
        for w in words or []:
            owner[w.lower().strip()].add(b)
    for w, bset in owner.items():
        if len(bset) > 1:
            rep.warn("routing", f"từ khoá '{w}' trỏ tới nhiều nhánh {sorted(bset)}")

    # điều hướng hợp lệ + câu nào cũng đi tiếp được
    for qid, (q, sid, bid) in qs.items():
        for where, nav in navs_of(q):
            t, i = nav.get("type"), nav.get("id")
            bad = ((t == "question" and i not in qs) or (t == "branch" and i not in bs)
                   or (t == "stage" and i not in st) or (t == "end" and i not in (d.get("end_nodes") or {}))
                   or (t == "dynamic" and nav.get("rule") not in DYNAMIC_RULES)
                   or t not in ("question", "branch", "stage", "end", "dynamic"))
            if bad:
                rep.err("navigation", f"{where} -> đích không hợp lệ {nav}", qid)
        opts = q.get("options") or []
        has_default = any(q.get(k) for k in ("default_next", "routing_rules"))
        missing = [o.get("id") for o in opts if not o.get("next")]
        if missing and not has_default:
            rep.err("navigation", f"lựa chọn {missing} không có next và câu không có default_next "
                                  "(engine sẽ đẩy về Q2.F)", qid)
        if not opts and not has_default and qid != "Q2.F":
            rep.err("navigation", "câu không có lựa chọn và không có default_next: ngõ cụt", qid)
        if sid == "STAGE_2" and bid:
            for where, nav in navs_of(q):
                if nav.get("type") == "stage" and nav.get("id") == "STAGE_4":
                    rep.warn("navigation", f"{where}: nhánh Stage 2 nhảy thẳng sang Stage 4 (chuẩn: đi qua Stage 3)", qid)
    return False


# ============================================================================ 2. đồ thị

def graph_edges(d: dict, qs: dict, bs: dict, strict: bool = False) -> dict:
    """qid -> tập đích (qid hoặc 'END'), mở rộng luật dynamic theo cách engine thực sự chạy.
    strict=True: 'quay lại nhánh đang đi' chỉ tính tới câu đầu nhánh (để bắt câu chỉ tới được nhờ đường dự phòng)."""
    st = d["stages"]
    s2 = [b for b, (_, s) in bs.items() if s == "STAGE_2"]
    s3 = [b for b, (_, s) in bs.items() if s == "STAGE_3"]

    def branch_entries(b):
        bd = bs[b][0]
        out = {bd.get("entry_question")}
        out |= {r.get("start_at") for r in bd.get("entry_rules") or []}
        return out

    def expand(nav, src_stage, src_branch):
        t = nav.get("type")
        if t == "question":
            return {nav["id"]}
        if t == "end":
            return {"END"}
        if t == "stage":
            if nav["id"] == "STAGE_4":
                return {st["STAGE_4"].get("entry_question"), "Q4.5", "END"}
            return {st[nav["id"]].get("entry_question")}
        if t == "branch":
            b = nav["id"]
            if src_stage == "STAGE_2" and src_branch and bs[b][1] == "STAGE_3":
                return {"Q2.F"}                                   # exit hook
            return branch_entries(b)
        if t == "dynamic":
            r = nav.get("rule")
            if r in ("open_unexplored_branch_list", "branch_by_detail_in_free_input",
                     "revisit_branch_of_selected_detail", "explore_new_detail_or_3c"):
                return set().union(*(branch_entries(b) for b in s2)) | (
                    branch_entries("BRANCH_3C") if r == "explore_new_detail_or_3c" else set()) | (
                    {"Q4.1", "Q4.5", "END"} if r == "revisit_branch_of_selected_detail" else set())
            if r == "pending_stage3_branch":
                return set().union(*(branch_entries(b) for b in s3))
            if r == "q1_1_by_emotion":
                return {q for q in qs if q.startswith("Q1.1_")}
            if r in ("return_current_branch", "cross_branch_questions"):
                # quay lại câu chưa trả lời của nhánh đang đi; hết thì sang nhánh 3 đang chờ / danh sách nhánh
                base = set().union(*(branch_entries(b) for b in s2 + s3))
                return base if strict else base | {q for q, (_, s, b) in qs.items() if b in s2 + s3}
        return set()

    edges = {}
    for qid, (q, sid, bid) in qs.items():
        out = set()
        for _, nav in navs_of(q):
            out |= expand(nav, sid, bid)
        if not out:
            out = {"Q2.F"}                                        # engine: không có đường -> Q2.F
        edges[qid] = {x for x in out if x}
    return edges


def check_graph(d: dict, rep: Report):
    qs, bs = collect(d)
    if not qs or "Q1" not in qs:
        return
    edges = graph_edges(d, qs, bs)
    strict = graph_edges(d, qs, bs, strict=True)
    # đi tới được từ Q1 (theo đường được thiết kế, không tính đường dự phòng của engine)
    seen, dq = {"Q1"}, deque(["Q1"])
    while dq:
        for v in strict.get(dq.popleft(), ()):
            if v != "END" and v not in seen and v in qs:
                seen.add(v)
                dq.append(v)
    unreachable = sorted(set(qs) - seen)
    for qid in unreachable:
        rep.err("graph", "không có lựa chọn / next nào dẫn tới câu này (câu thừa / quên nối)", qid)
    seen = set(qs)       # mọi câu đều có thể được engine mở lại; câu nào cũng phải có đường tới kết thúc
    # đi tới được kết thúc (đồ thị ngược)
    rev = defaultdict(set)
    for u, vs in edges.items():
        for v in vs:
            rev[v].add(u)
    good, dq = {"END"}, deque(["END"])
    while dq:
        for u in rev.get(dq.popleft(), ()):
            if u not in good:
                good.add(u)
                dq.append(u)
    trapped = sorted(q for q in seen if q not in good)
    for qid in trapped:
        rep.err("graph", "từ câu này không có đường nào tới kết thúc (vòng lặp không lối ra)", qid)
    # vòng lặp tự trỏ
    for qid, (q, _, _) in qs.items():
        for where, nav in navs_of(q):
            if nav.get("type") == "question" and nav.get("id") == qid:
                rep.err("graph", f"{where} trỏ về chính nó", qid)
    rep.stats["reachable_pct"] = round(100 * (len(qs) - len(unreachable)) / len(qs), 1)


# ============================================================================ 3. mô phỏng bằng engine thật

FREE_TEXTS = ["không biết", "mình không chắc", "mình thấy màu sắc rất dịu", "ánh sáng", "bố cục",
              "người trong tranh là ai?", "vẽ khi nào vậy", "mình thấy hơi buồn", "thú vị đấy",
              "mình muốn xem chi tiết khác", "chắc là vậy", "có", "không"]


def simulate(path: Path, rep: Report, runs: int, seed: int = 7):
    try:
        from Chatbot.engine import Engine
        from Chatbot.library import PaintingLibrary
    except Exception as e:                                            # noqa: BLE001
        rep.warn("simulation", f"không nạp được engine ({e}); bỏ qua mô phỏng")
        return
    try:
        eng = Engine(path.resolve(), llm=None, library=PaintingLibrary(path.parent))
    except Exception as e:                                            # noqa: BLE001
        rep.err("simulation", f"engine không mở được kịch bản: {e}")
        return
    # engine tự bỏ qua câu mở nhánh nếu nhãn người dùng vừa chọn khớp một lựa chọn của câu đó (_auto_pick):
    # kiểm tra nhãn ở câu trước có dẫn vào ĐÚNG nhánh con không
    for qid, (qn, _, _) in ([] if eng.team_script else eng.q.items()):   # kịch bản nhóm: bấm không tự nhảy
        for o in qn.get("options") or []:
            nx = o.get("next") or {}
            if nx.get("type") != "branch" or nx.get("id") not in eng.branches:
                continue
            entry = eng.branches[nx["id"]]["entry_question"]
            m = eng._match_option(eng.q[entry][0], o["label"])
            if m:
                lw = set(eng._content_words(o["label"]))
                ov = lw & set(eng._content_words(m["label"]))
                if lw and len(ov) / len(lw) < 0.5:
                    rep.warn("routing", f"chọn '{o['label']}' thì engine tự đi vào nhánh con '{m['label']}' của {entry} "
                                        "(ít liên quan): đổi nhãn cho khỏi trùng từ", f"{qid}.{o['id']}")
    rnd = random.Random(seed)
    kw = [w for ws in (eng.routing or {}).values() for w in ws]
    ended = turns = crashes = stuck = 0
    lens, visited = [], Counter()
    crash_msgs = Counter()
    for i in range(runs):
        style = ("click", "mixed", "talky")[i % 3]
        r = eng.start()
        last, same = None, 0
        try:
            for t in range(220):
                if r.get("ended"):
                    break
                state = r["state"]
                node = state["node"]
                if node.get("type") == "question":
                    visited[node["id"]] += 1
                key = node.get("id")
                same = same + 1 if key == last else 0
                last = key
                if same >= 6:
                    stuck += 1
                    rep.warn("simulation", f"kẹt ở '{key}' 6 lượt liền (lượt mô phỏng {i})", key)
                    break
                if r.get("paused"):
                    r = eng.step(state, "tiếp tục")
                    continue
                view = eng._view(node)
                opts = view.get("options") or []
                p_free = {"click": 0.05, "mixed": 0.3, "talky": 0.6}[style]
                if opts and rnd.random() > p_free:
                    inp = {"option_id": rnd.choice(opts)["id"]}
                elif node.get("id") == "OPENING" and rnd.random() < 0.5:
                    inp = rnd.choice(["Mình muốn tự cảm nhận bức tranh trước"] + (kw[:3] if kw else []))
                else:
                    inp = rnd.choice(FREE_TEXTS + kw[:12])
                r = eng.step(state, inp)
            else:
                pass
            if r.get("ended"):
                ended += 1
                lens.append(r["state"]["turn"])
            turns += r["state"]["turn"]
        except Exception as e:                                        # noqa: BLE001
            crashes += 1
            crash_msgs[f"{type(e).__name__}: {e}"[:160]] += 1
            if crashes <= 2:
                rep.info("simulation", traceback.format_exc(limit=3)[-600:])
    for m, n in crash_msgs.most_common(5):
        rep.err("simulation", f"engine lỗi {n} lần: {m}")
    qs, _ = collect(json.loads(path.read_text(encoding="utf-8")))
    cov = round(100 * len([q for q in qs if visited[q]]) / max(1, len(qs)), 1)
    end_pct = round(100 * ended / max(1, runs), 1)
    rep.stats.update({"sim_runs": runs, "sim_end_pct": end_pct, "sim_crashes": crashes, "sim_stuck": stuck,
                      "sim_median_turns": statistics.median(lens) if lens else None, "sim_coverage_pct": cov})
    if end_pct < 90:
        rep.err("simulation", f"chỉ {end_pct}% lượt mô phỏng đi tới kết thúc trong 220 lượt (cần ≥ 90%)")
    if cov < 70:
        never = sorted(q for q in qs if not visited[q])
        rep.warn("simulation", f"mô phỏng chỉ đi qua {cov}% câu; chưa từng tới: {never[:15]}"
                               f"{'…' if len(never) > 15 else ''}")


# ============================================================================ 4. chất lượng

def check_quality(d: dict, rep: Report):
    qs, bs = collect(d)
    title = (d.get("meta") or {}).get("target_artwork", "")
    artist = (d.get("meta") or {}).get("artist", "")
    texts = Counter()
    n_opt = n_fb = 0
    for qid, (q, sid, bid) in qs.items():
        text = (q.get("text") or "").strip()
        texts[text.lower()] += 1
        if not text:
            rep.err("quality", "câu hỏi rỗng", qid)
            continue
        if not VI_RE.search(text):
            rep.warn("quality", "câu hỏi không có dấu tiếng Việt (sai ngôn ngữ?)", qid)
        if PLACEHOLDER_RE.search(text):
            rep.err("quality", "còn chữ giữ chỗ / chưa viết xong", qid)
        if qid != "Q2.F" and "?" not in text:
            rep.warn("quality", "câu hỏi không có dấu '?'", qid)
        if text.count("?") > 1:
            rep.warn("quality", f"có {text.count('?')} câu hỏi trong một lượt (chuẩn: 1)", qid)
        if len(text) > 330:
            rep.warn("quality", f"câu hỏi dài {len(text)} ký tự (chuẩn ≤ ~300)", qid)
        if sid in ("STAGE_1", "STAGE_2") and EARLY_KNOWLEDGE_RE.search(text):
            rep.warn("quality", f"Stage 1–2 nêu kiến thức sớm ('{EARLY_KNOWLEDGE_RE.search(text).group(0)}'): "
                                "nên hỏi từ mắt nhìn trước", qid)
        if CONCLUDE_RE.search(text):
            rep.warn("quality", "câu hỏi có vẻ kết luận thay người xem", qid)
        opts = q.get("options") or []
        if q.get("input_type") == "choice_with_free_input":
            if len(opts) < 2:
                rep.err("quality", "câu lựa chọn có < 2 lựa chọn", qid)
            elif len(opts) > 6 and not q.get("max_options_exception"):
                rep.warn("quality", f"{len(opts)} lựa chọn (chuẩn 3–5; >6 cần max_options_exception)", qid)
        labels = [o.get("label", "").strip().lower() for o in opts]
        for lab, n in Counter(labels).items():
            if n > 1:
                rep.err("quality", f"lựa chọn trùng nhau: '{lab}'", qid)
        ids = [o.get("id") for o in opts]
        if len(set(ids)) != len(ids):
            rep.err("quality", f"id lựa chọn trùng: {ids}", qid)
        for o in opts:
            n_opt += 1
            lab = o.get("label", "")
            if not lab:
                rep.err("quality", "lựa chọn không có nhãn", f"{qid}.{o.get('id')}")
            if len(lab) > 80:
                rep.warn("quality", f"nhãn dài {len(lab)} ký tự", f"{qid}.{o.get('id')}")
            fb = (o.get("feedback") or "").strip()
            if fb:
                n_fb += 1
                if JUDGE_RE.search(fb):
                    rep.warn("quality", f"feedback mở đầu bằng phán xét: '{fb[:40]}…'", f"{qid}.{o.get('id')}")
                if len(fb) > 320:
                    rep.warn("quality", f"feedback dài {len(fb)} ký tự", f"{qid}.{o.get('id')}")
            elif qid != "Q2.F" and not Q1_FREE_RE.search(lab) and not o.get("context"):
                rep.warn("quality", "lựa chọn thiếu feedback", f"{qid}.{o.get('id')}")
        if not q.get("feedback") and q.get("input_type") == "choice_with_free_input" and qid != "Q2.F":
            rep.info("quality", "câu thiếu feedback chung (dùng khi người xem gõ tự do)", qid)
    for t, n in texts.items():
        if n > 1 and t:
            rep.warn("quality", f"câu hỏi lặp lại {n} lần: '{t[:60]}…'")
    opening = (d.get("meta") or {}).get("opening_question", "")
    if opening and not any(x and x.lower() in opening.lower() for x in (title, artist.split()[-1] if artist else "")):
        rep.warn("quality", "opening_question không nhắc tên tranh / họa sĩ")
    if artist and artist.split()[-1].lower() not in json.dumps(d.get("context_database"), ensure_ascii=False).lower():
        rep.warn("quality", "tư liệu không nhắc tới họa sĩ")
    rep.stats["feedback_pct"] = round(100 * n_fb / max(1, n_opt), 1)
    if rep.stats["feedback_pct"] < 85:
        rep.warn("quality", f"chỉ {rep.stats['feedback_pct']}% lựa chọn có feedback (chuẩn ≥ 95%)")


def check_stats(d: dict, rep: Report):
    qs, bs = collect(d)
    n_opt = sum(len(q.get("options") or []) for q, _, _ in qs.values())
    s4 = len((d["stages"].get("STAGE_4") or {}).get("questions") or {})
    stats = {"questions": len(qs), "options": n_opt, "contexts": len(d["context_database"].get("items") or {}),
             "stage4": s4,
             "s2_sizes": {b: len(bs[b][0].get("questions") or {}) for b in S2 if b in bs},
             "s3_sizes": {b: len(bs[b][0].get("questions") or {}) for b in S3 if b in bs}}
    rep.stats.update(stats)
    for k in ("questions", "options", "contexts", "stage4"):
        lo, hi = THRESH[k]
        if not lo <= stats[k] <= hi:
            rep.warn("stats", f"{k} = {stats[k]} ngoài khoảng chuẩn {lo}–{hi}")
    for key, th in (("s2_sizes", "s2_branch"), ("s3_sizes", "s3_branch")):
        lo, hi = THRESH[th]
        for b, n in stats[key].items():
            if not lo <= n <= hi:
                rep.warn("stats", f"{b} có {n} câu, ngoài khoảng chuẩn {lo}–{hi}")


# ============================================================================ tuỳ chọn: LLM chấm

JUDGE_SYS = """Bạn là người duyệt kịch bản hội thoại Socratic dẫn người xem nhìn tranh (tiếng Việt).
Với mỗi mục (một câu hỏi của bot kèm các lựa chọn và feedback), chấm 0/1 cho từng tiêu chí:
- visual: câu hỏi bám vào điều NHÌN THẤY được trên tranh hoặc cảm nhận của người xem (không đố kiến thức)
- open: không lộ sẵn đáp án, không kết luận thay người xem, không phán đúng/sai
- single: chỉ hỏi MỘT điều
- options_ok: các lựa chọn khác nhau rõ ràng, hợp lý, trả lời đúng câu hỏi
- feedback_ok: feedback ghi nhận ý người xem và nối với một chi tiết trên tranh, không phán xét
- vietnamese_ok: tiếng Việt tự nhiên, đúng chính tả
Trả về MỘT JSON: {"<id>": {"visual":0|1,"open":0|1,"single":0|1,"options_ok":0|1,"feedback_ok":0|1,
"vietnamese_ok":0|1,"note":"<lỗi nếu có, ngắn>"}, ...}. Không markdown."""

FACT_SYS = """Bạn kiểm tra tính chính xác. Cho NGUỒN (văn bản đã crawl) và các MỤC tư liệu của kịch bản.
Với mỗi mục, liệt kê các khẳng định KHÔNG được nguồn ủng hộ hoặc mâu thuẫn với nguồn.
Trả về MỘT JSON: {"<mã>": {"supported": true|false, "unsupported_claims": ["..."]}}. Không markdown."""


def _json_from(text: str) -> dict:
    m = re.search(r"\{.*\}", text or "", re.S)
    return json.loads(m.group(0)) if m else {}


def llm_judge(d: dict, rep: Report, n: int, sources: Path | None):
    try:
        from Chatbot.llm import make_llm
        llm = make_llm()
    except Exception as e:                                            # noqa: BLE001
        llm = None
        rep.warn("judge", f"không tạo được LLM: {e}")
    if not llm:
        rep.warn("judge", "không có key LLM (.env): bỏ qua phần LLM chấm")
        return
    qs, _ = collect(d)
    rnd = random.Random(11)
    pick = rnd.sample(sorted(qs), min(n, len(qs)))
    scores = defaultdict(list)
    for i in range(0, len(pick), 8):
        batch = {q: {"text": qs[q][0].get("text"), "stage": qs[q][1],
                     "options": [{"label": o.get("label"), "feedback": o.get("feedback", "")}
                                 for o in qs[q][0].get("options") or []]} for q in pick[i:i + 8]}
        try:
            res = _json_from(llm(JUDGE_SYS, json.dumps(batch, ensure_ascii=False), 2500))
        except Exception as e:                                        # noqa: BLE001
            rep.warn("judge", f"LLM lỗi: {e}")
            continue
        for qid, sc in res.items():
            for k, v in sc.items():
                if k != "note" and isinstance(v, (int, float)):
                    scores[k].append(v)
            bad = [k for k, v in sc.items() if k != "note" and v == 0]
            if bad:
                rep.warn("judge", f"LLM chấm chưa đạt {bad}: {sc.get('note', '')}", qid)
    rep.stats["judge"] = {k: round(100 * sum(v) / len(v), 1) for k, v in scores.items() if v}
    for k, pct in rep.stats["judge"].items():
        if pct < 80:
            rep.err("judge", f"tiêu chí '{k}' chỉ đạt {pct}% trên mẫu {len(pick)} câu (cần ≥ 80%)")
    if sources and sources.exists():
        src = json.loads(sources.read_text(encoding="utf-8"))
        text = "\n\n".join(t.get("text", "")[:12000] for t in src.get("texts", []))
        items = {k: v.get("content") for k, v in d["context_database"]["items"].items()}
        try:
            res = _json_from(llm(FACT_SYS, json.dumps({"NGUON": text, "MUC": items}, ensure_ascii=False), 3000))
        except Exception as e:                                        # noqa: BLE001
            rep.warn("facts", f"LLM lỗi: {e}")
            return
        for c, v in res.items():
            if not v.get("supported", True) or v.get("unsupported_claims"):
                rep.err("facts", f"khẳng định không có trong nguồn: {v.get('unsupported_claims')}", c)


# ============================================================================ chạy

def run_one(path: Path, sims: int, judge: int, sources: Path | None) -> Report:
    rep = Report(path.parent.name if path.name == "script.json" else path.stem)
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:                                            # noqa: BLE001
        rep.err("structure", f"không đọc được JSON: {e}")
        return rep
    fatal = check_structure(d, rep)
    if not fatal:
        check_graph(d, rep)
        check_stats(d, rep)
        check_quality(d, rep)
        if sims:
            if rep.ok:
                simulate(path, rep, sims)
            else:
                rep.info("simulation", "bỏ qua mô phỏng vì còn lỗi cấu trúc / đồ thị")
        if judge:
            llm_judge(d, rep, judge, sources)
    return rep


def print_report(rep: Report, verbose: bool):
    e, w = rep.count("ERROR"), rep.count("WARN")
    tag = "ĐẠT" if rep.ok else "KHÔNG ĐẠT"
    s = rep.stats
    print(f"\n=== {rep.name}: {tag}  ({e} lỗi, {w} cảnh báo)")
    if s:
        print(f"    câu hỏi {s.get('questions')} · lựa chọn {s.get('options')} · tư liệu {s.get('contexts')} · "
              f"tới được {s.get('reachable_pct')}% · feedback {s.get('feedback_pct')}%")
        if "sim_runs" in s:
            print(f"    mô phỏng {s['sim_runs']} lượt: kết thúc {s['sim_end_pct']}% · lỗi {s['sim_crashes']} · "
                  f"kẹt {s['sim_stuck']} · số lượt trung vị {s['sim_median_turns']} · phủ {s['sim_coverage_pct']}% câu")
        if s.get("judge"):
            print(f"    LLM chấm: {s['judge']}")
    by = Counter((i["level"], i["check"]) for i in rep.items)
    for (lvl, chk), n in sorted(by.items()):
        if lvl != "INFO":
            print(f"    {lvl:5} {chk:11} ×{n}")
    shown = [i for i in rep.items if i["level"] == "ERROR"] + (
        [i for i in rep.items if i["level"] == "WARN"] if verbose else [])
    for i in shown[: 60 if verbose else 25]:
        print(f"      - [{i['level']}] {i['where'] or '-'}: {i['msg']}")


def main():
    ap = argparse.ArgumentParser(description="Kiểm thử logic + chất lượng kịch bản AURA")
    ap.add_argument("files", nargs="*", type=Path)
    ap.add_argument("--sims", type=int, default=150, help="số lượt mô phỏng engine (0 = bỏ qua)")
    ap.add_argument("--judge", type=int, default=0, help="số câu cho LLM chấm (0 = bỏ qua)")
    ap.add_argument("--sources", type=Path, help="sources.json đã crawl, để đối chiếu tư liệu")
    ap.add_argument("--json", type=Path, help="ghi báo cáo đầy đủ ra file JSON")
    ap.add_argument("-v", "--verbose", action="store_true", help="in cả cảnh báo")
    a = ap.parse_args()
    files = a.files or (sorted((ROOT / "content" / "paintings").glob("*/script.json")) +
                        sorted(p for p in (ROOT / "Chatbot" / "scripts").glob("*.json") if not p.name.endswith(".hints.json")))
    reps = [run_one(p, a.sims, a.judge, a.sources) for p in files]
    for r in reps:
        print_report(r, a.verbose)
    if a.json:
        a.json.write_text(json.dumps([{"name": r.name, "ok": r.ok, "stats": r.stats, "items": r.items}
                                      for r in reps], ensure_ascii=False, indent=2), encoding="utf-8")
    sys.exit(0 if all(r.ok for r in reps) else 1)


if __name__ == "__main__":
    main()
