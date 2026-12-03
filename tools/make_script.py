"""
Sinh kịch bản Socratic cho tranh mới. Đặc tả: docs/SCRIPT_SPEC.md. Kiểm thử: tools/qa_script.py.

KHÔNG tranh nào phụ thuộc tranh nào. Mọi thứ dùng chung nằm trong content/templates/script_template.json:
  examples   các kịch bản viết tay đưa cho AI xem làm VÍ DỤ (hiện là Mona Lisa, St Jerome). AI chỉ học cách viết,
             nội dung phải là của bức tranh mới; không câu nào của tranh ví dụ được chép sang.
  skeleton   phần khung cố định, trung tính (luật chung, câu "nhập tự do", câu chuyển chặng, khung Stage 4...).
Đổi / thêm tranh ví dụ = sửa "examples" trong file khuôn, không sửa code. Sửa kịch bản của một tranh ví dụ chỉ đổi
ví dụ AI được xem, không đổi khung của tranh khác.

Đầu vào mỗi tranh (từ tools/crawl_paintings.py):  content/paintings/<id>/painting.json, sources.json
Đầu ra:  content/paintings/<id>/brief.json      hồ sơ tranh (NGƯỜI DUYỆT trước khi sinh kịch bản)
         content/paintings/<id>/script.json     kịch bản theo khuôn chung (status: draft)
         content/paintings/<id>/qa_report.json  kết quả kiểm thử logic + chất lượng
         content/paintings/<id>/build/          từng khối + câu trả lời thô của LLM (chạy lại thì dùng lại)

Các bước:
    python tools/make_script.py brief  <id>            # 1. hồ sơ: cảm xúc Q1, 4 vùng nhìn 2A–2D, hướng diễn giải
                                                        #    3A–3C, tư liệu C1..Cn (chỉ từ nguồn). -> NGƯỜI DUYỆT,
                                                        #    sửa brief.json rồi đặt "approved": true
    python tools/make_script.py script <id>            # 2. sinh từng khối (AI xem các kịch bản ví dụ) -> ghép
                                                        #    vào khung -> QA -> tự sửa khối lỗi (tối đa 2 vòng)
                                                        #    -> script.json + gợi ý mục "chatbot" trong painting.json
    python tools/make_script.py qa     <id>            # chạy lại kiểm thử
    python tools/make_script.py install <id>           # QA đạt + meta.reviewed = true -> duyệt: app bắt đầu dùng
    python tools/make_script.py chatbot <id> [--force] # gợi ý / ghi mục "chatbot" của painting.json (docs/CONTENT.md)
    python tools/make_script.py batch --step brief  --max 100
    python tools/make_script.py batch --step script --max 100   # chỉ tranh có brief đã duyệt

    python tools/make_script.py from-app leal-souvenir # chạy thử với tranh đã có trong kho (khỏi crawl)

LLM: dùng Chatbot/llm.py. Nên dùng model mạnh cho việc SINH (khác model chat):
    SCRIPTGEN_PROVIDER=anthropic:claude-opus-5-5       (hoặc gemini:<model pro>, openai:<model>; nhiều cái: dấu phẩy)
    SCRIPTGEN_MAX_TOKENS=16000   SCRIPTGEN_TIMEOUT=300
Không đặt SCRIPTGEN_PROVIDER thì dùng LLM_PROVIDER / LLM_FALLBACK như chatbot.
"""
from __future__ import annotations

import argparse
import copy
import importlib.util
import json
import os
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ["LLM_TIMEOUT"] = os.getenv("SCRIPTGEN_TIMEOUT", "300")      # sinh khối dài: cần thời hạn dài

PAINTINGS = ROOT / "content" / "paintings"
TEMPLATE = ROOT / "content" / "templates" / "script_template.json"     # khuôn chung + danh sách tranh ví dụ
MAX_TOKENS = int(os.getenv("SCRIPTGEN_MAX_TOKENS", "16000"))
S2 = [f"BRANCH_2{c}" for c in "ABCDE"]
S3 = [f"BRANCH_3{c}" for c in "ABCDE"]
LETTERS = "ABCDEFGHIJ"


# ============================================================================ tiện ích

def load(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def save(p: Path, obj) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def refs() -> dict:
    """Khuôn chung + các kịch bản ví dụ: {"template": {...}, "examples": [(khoá MAU_..., thông tin, kịch bản)]}."""
    if not TEMPLATE.is_file():
        sys.exit(f"Không có file khuôn {TEMPLATE.relative_to(ROOT)}")
    t = load(TEMPLATE)
    ex = []
    for e in t.get("examples") or []:
        p = PAINTINGS / e["id"] / "script.json"
        if not p.is_file():
            print(f"  ! tranh ví dụ '{e['id']}' không có script.json: bỏ qua ví dụ này "
                  f"(sửa \"examples\" trong {TEMPLATE.relative_to(ROOT)})")
            continue
        key = "MAU_" + re.sub(r"[^A-Z0-9]+", "_", e["id"].upper()).strip("_")      # vd mona-lisa -> MAU_MONA_LISA
        ex.append((key, e, load(p)))
    if not ex:
        sys.exit(f"Không có kịch bản ví dụ nào dùng được (xem \"examples\" trong {TEMPLATE.relative_to(ROOT)})")
    return {"template": t, "examples": ex}


def skeleton(R: dict, key: str):
    """Một phần của khung chung (bản sao, sửa thoải mái)."""
    return copy.deepcopy(R["template"]["skeleton"][key])


def examples(R: dict, pick) -> dict:
    """{MAU_<TRANH>: pick(thông tin ví dụ, kịch bản ví dụ)} để đưa AI xem làm mẫu."""
    return {key: pick(e, d) for key, e, d in R["examples"]}


def qa_module():
    spec = importlib.util.spec_from_file_location("qa_script", ROOT / "tools" / "qa_script.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def get_llm():
    from Chatbot.llm import FallbackLLM, _build_all, make_llm
    spec = os.getenv("SCRIPTGEN_PROVIDER", "").strip()
    if spec:
        chain = [m for p in spec.split(",") if p.strip() for m in _build_all(p)]
        if chain:
            return chain[0] if len(chain) == 1 else FallbackLLM(chain)
    llm = make_llm()
    if not llm:
        sys.exit("Không có LLM: đặt SCRIPTGEN_PROVIDER (hoặc LLM_PROVIDER) và key trong .env")
    return llm


def parse_json(text: str):
    t = (text or "").strip()
    t = re.sub(r"^```(?:json)?\s*|\s*```$", "", t)
    try:
        return json.loads(t)
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", t, re.S)
        if m:
            return json.loads(m.group(0))
        raise


def ask_json(llm, system: str, user: str, log: Path, max_tokens: int = MAX_TOKENS, tries: int = 3):
    last = None
    for i in range(tries):
        u = user if i == 0 else user + f"\n\nLẦN TRƯỚC TRẢ VỀ JSON KHÔNG HỢP LỆ ({last}). CHỈ TRẢ VỀ MỘT JSON HỢP LỆ."
        t0 = time.time()
        raw = llm(system, u, max_tokens)
        log.parent.mkdir(parents=True, exist_ok=True)
        (log.parent / f"{log.name}.raw{i}.txt").write_text(raw or "", encoding="utf-8")
        try:
            out = parse_json(raw)
            print(f"      ✓ {log.stem} ({time.time() - t0:.0f}s, {len(raw):,} ký tự)")
            return out
        except (json.JSONDecodeError, TypeError) as e:
            last = str(e)[:120]
            print(f"      ! {log.stem}: JSON lỗi ({last}), thử lại")
    raise RuntimeError(f"{log.stem}: LLM không trả về JSON hợp lệ sau {tries} lần")


def dumps(o) -> str:
    return json.dumps(o, ensure_ascii=False, indent=1)


# ============================================================================ luật chung cho mọi khối

STYLE_HEAD = """Bạn là biên kịch của AURA, ứng dụng dẫn người xem cảm nhận tranh Phục Hưng bằng đối thoại Socrates (tiếng Việt).
Bạn viết MỘT KHỐI của kịch bản JSON, bắt chước CHÍNH XÁC cấu trúc, độ dài, nhịp và giọng của các khối MẪU (trích từ {n}
kịch bản viết tay {names}). Khác biệt duy nhất: nội dung phải nói về BỨC TRANH MỚI.
"""
STYLE_BODY = """
GIỌNG: AURA xưng "mình", gọi người xem "bạn"; gọi nhân vật theo hồ sơ (vd "cô ấy", "ông ấy", "người đàn ông").
CÂU HỎI ("text"): 1 câu dẫn ngắn (đồng cảm với câu trả lời trước, hoặc mời "Bạn thử nhìn…") + ĐÚNG MỘT câu hỏi, kết thúc "?".
  Hỏi từ MẮT NHÌN trước: ở Stage 1–2 KHÔNG nêu năm, tên kỹ thuật, tên riêng, danh tính, kiến thức lịch sử trong câu hỏi.
  Câu hỏi phải bám vào thứ THẤY ĐƯỢC trên bức tranh này theo hồ sơ (không bịa vật không có trong tranh).
LỰA CHỌN ("options"): 3–5 lựa chọn (id A, B, C…), nhãn ngắn (≤ 60 ký tự), khác nhau rõ ràng, có thể có lựa chọn "không chắc".
  Mỗi lựa chọn có "feedback": 1–2 câu ghi nhận cảm nhận đó và NỐI với một chi tiết nhìn thấy được trên tranh.
  feedback KHÔNG phán đúng/sai, KHÔNG mở đầu "Đúng", "Chính xác", "Tuyệt vời", "Bạn nói đúng", không kết luận thay người xem.
Mỗi câu có "feedback" chung (dùng khi người xem gõ tự do) và "input_type": "choice_with_free_input" (hoặc "free_text"
  cho câu mở, khi đó không có options và PHẢI có default_next).
ĐIỀU HƯỚNG: {type, id}; type ∈ question | branch | stage | end | dynamic (dynamic dùng "rule").
  Câu mà lựa chọn không có "next" riêng thì PHẢI có "default_next". Không trỏ tới câu không tồn tại.
  Vòng "quan sát lại?" phải có lựa chọn đi tiếp (không tạo vòng lặp không lối ra).
KIẾN THỨC: chỉ dùng sự kiện trong hồ sơ (facts / mã Cx). Không bịa năm, tên, số đo. Điều còn tranh cãi: "có giả thuyết cho rằng…".
ĐẦU RA: CHỈ MỘT JSON hợp lệ đúng khuôn yêu cầu, không markdown, không giải thích."""


def style(R: dict) -> str:
    """Lời dặn AI khi viết một khối: tên các kịch bản ví dụ lấy từ file khuôn."""
    names = " và ".join(e["name"] for _, e, _ in R["examples"])
    return STYLE_HEAD.format(n=len(R["examples"]), names=names) + STYLE_BODY


# ============================================================================ bước 1: hồ sơ tranh (brief)

BRIEF_HEAD = """Bạn là nhà sử học nghệ thuật soạn HỒ SƠ để viết kịch bản đối thoại Socrates (tiếng Việt) về một bức tranh.
Dữ liệu vào: thông tin tranh, các NGUỒN đã crawl (Wikipedia/bảo tàng), và {n} HỒ SƠ MẪU rút từ kịch bản viết tay
({shorts}) để bạn thấy độ chi tiết cần có.
"""
BRIEF_BODY = """
Trả về MỘT JSON:
{
 "title_vi": "tên tiếng Việt tự nhiên của tranh", "artist_vi": "tên họa sĩ",
 "painting_type": "portrait | landscape | religious_scene | mythological | group | other",
 "figure_terms": "cách gọi nhân vật chính (vd: cô ấy / ông ấy / người đàn ông / Đức Mẹ và Chúa Hài Đồng)",
 "visual_summary": "3–5 câu tả những gì THẤY được trên tranh, từ trước ra sau, trái sang phải",
 "q1_emotions": ["6–7 cảm xúc ĐẶC THÙ người xem có thể có với bức này, nhãn 2–5 từ"],
 "s2_branches": [   // ĐÚNG 4 mục, là BRANCH_2A..2D: 4 vùng / khía cạnh NHÌN THẤY ĐƯỢC, quan trọng nhất của tranh
   {"id": "BRANCH_2A", "title": "tên nhánh", "where": "vị trí trên tranh",
    "visible_elements": ["5–8 chi tiết cụ thể nhìn thấy trong vùng này"],
    "angles": ["3–6 điều người xem có thể chú ý / thí nghiệm thị giác có thể làm ở vùng này"],
    "keywords": ["6–8 từ khoá tiếng Việt người dùng hay gõ khi nói về vùng này"]}
 ],
 "s2e_elements": ["4–6 điểm về bố cục, màu sắc, ánh sáng nhìn thấy được (dùng cho BRANCH_2E)"],
 "s3_branches": {   // 3 hướng diễn giải HỢP với bức tranh (3D, 3E là khuôn cố định, không cần viết)
   "BRANCH_3A": {"title": "...", "focus": "cảm xúc / ý nghĩa cá nhân…"},
   "BRANCH_3B": {"title": "...", "focus": "mối quan hệ (người xem–nhân vật, hoặc giữa các chủ thể trong tranh)"},
   "BRANCH_3C": {"title": "...", "focus": "vai trò của không gian / nền / phong cảnh / bối cảnh trong tranh"}
 },
 "facts": [   // 8–12 mục tư liệu, CHỈ lấy từ NGUỒN; mỗi mục 2–5 câu tiếng Việt, viết lại bằng lời của mình
   {"code": "C1", "topic": "...", "content": "...", "trigger_condition": "Hỏi về …",
    "keywords": ["8–15 cụm người dùng hay hỏi, vd 'là ai', 'vẽ khi nào'"],
    "kind": "identity (ai / cái gì) | history (ai vẽ, khi nào, vì sao) | place (đang ở đâu) | technique (cách vẽ, chất liệu) | other",
    "source": "tên nguồn", "certainty": "high | contested"}
 ],
 "technique_keywords": ["4–6 từ người xem hay dùng khi để ý tới CÁCH VẼ riêng của bức này (tên kỹ thuật, hiệu ứng thấy được)"],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "+ 3 câu hỏi người xem hay tò mò về bức này"],
 "open_questions": ["điểm còn nghi ngờ người duyệt cần kiểm tra"]
}
facts nên phủ: danh tính nhân vật/chủ đề, hoàn cảnh sáng tác, họa sĩ, thời kỳ, 2–3 kỹ thuật THẤY ĐƯỢC trên tranh,
bố cục/màu, biểu tượng chính, nơi lưu giữ/danh tiếng. Thiếu nguồn thì ít mục hơn, KHÔNG bịa. Chỉ trả JSON."""


def brief_sys(R: dict) -> str:
    shorts = "; ".join(e.get("short") or e["name"] for _, e, _ in R["examples"])
    return BRIEF_HEAD.format(n=len(R["examples"]), shorts=shorts) + BRIEF_BODY


def brief_from_script(d: dict) -> dict:
    """Hồ sơ MẪU rút từ kịch bản viết tay (để LLM thấy độ chi tiết mong muốn)."""
    st = d["stages"]
    q1 = st["STAGE_1"]["questions"]["Q1"]["options"]
    kw = d["ai_behavior"].get("free_input_keyword_routing", {})
    b2 = st["STAGE_2"]["branches"]
    return {
        "title_vi": d["meta"].get("target_artwork"), "artist_vi": d["meta"].get("artist"),
        "q1_emotions": [o["label"] for o in q1][:-2],
        "s2_branches": [{"id": b, "title": b2[b].get("title"), "keywords": kw.get(b, []),
                         "angles": [o["label"] for o in b2[b]["questions"][b2[b]["entry_question"]].get("options", [])]}
                        for b in S2[:4]],
        "s3_branches": {b: {"title": st["STAGE_3"]["branches"][b].get("title")} for b in S3[:3]},
        "facts": [{"code": c, "topic": v["topic"], "content": v["content"][:300] + "…"}
                  for c, v in list(d["context_database"]["items"].items())[:4]],
        "starter_prompts": d["meta"].get("starter_prompts"),
    }


def step_brief(pid: str, llm, force: bool = False) -> Path:
    folder = PAINTINGS / pid
    out = folder / "brief.json"
    if out.exists() and not force:
        print(f"  {pid}: đã có brief.json (dùng --force để sinh lại)")
        return out
    p = load(folder / "painting.json")
    src = load(folder / "sources.json") if (folder / "sources.json").exists() else {}
    texts = [{"lang": t.get("lang"), "title": t.get("title"), "text": t.get("text", "")[:14000]}
             for t in src.get("texts", [])]
    if not texts:
        print(f"  ! {pid}: sources.json không có văn bản nguồn: hồ sơ sẽ rất mỏng, nên bổ sung nguồn trước")
    r = refs()
    user = dumps({
        "TRANH": {k: p.get(k) for k in ("title", "title_en", "artist", "year", "museum", "movements", "seeing",
                                         "story", "look_points", "details")},
        "NGUON": texts,
        "HO_SO_MAU": {e.get("label") or e["name"]: brief_from_script(d) for _, e, d in r["examples"]},
    })
    print(f"  {pid}: sinh hồ sơ…")
    brief = ask_json(llm, brief_sys(r), user, folder / "build" / "brief", 8000)
    errs = check_brief(brief)
    brief.update({"approved": False, "generated_at": time.strftime("%Y-%m-%d %H:%M"), "check": errs})
    save(out, brief)
    print(f"  {pid}: brief.json xong{' — cần sửa: ' + '; '.join(errs) if errs else ''}. "
          f"Duyệt xong đặt \"approved\": true")
    return out


def check_brief(b: dict) -> list:
    e = []
    if len(b.get("s2_branches") or []) != 4:
        e.append("s2_branches phải có đúng 4 mục (2A–2D)")
    if not 6 <= len(b.get("q1_emotions") or []) <= 7:
        e.append("q1_emotions nên có 6–7 cảm xúc")
    if not 7 <= len(b.get("facts") or []) <= 13:
        e.append(f"facts có {len(b.get('facts') or [])} mục (chuẩn 8–12)")
    for f in b.get("facts") or []:
        if not f.get("source"):
            e.append(f"{f.get('code')}: thiếu nguồn")
    if set((b.get("s3_branches") or {}).keys()) != {"BRANCH_3A", "BRANCH_3B", "BRANCH_3C"}:
        e.append("s3_branches phải có BRANCH_3A, 3B, 3C")
    return e


# ============================================================================ bước 2: sinh từng khối

def ctx_menu(brief: dict) -> list:
    return [{"code": f["code"], "topic": f["topic"], "trigger_condition": f.get("trigger_condition", "")}
            for f in brief["facts"]]


def branch_list(brief: dict) -> dict:
    b2 = {b["id"]: b["title"] for b in brief["s2_branches"]}
    b2["BRANCH_2E"] = "Bố cục, màu sắc và ánh sáng"
    b3 = {k: v["title"] for k, v in brief["s3_branches"].items()}
    b3.update({"BRANCH_3D": "Kiến thức hội họa và bối cảnh lịch sử", "BRANCH_3E": "Tìm hiểu, cân nhắc góc nhìn khác"})
    return {"stage2": b2, "stage3": b3}


def painting_card(brief: dict, p: dict) -> dict:
    return {"title": brief.get("title_vi") or p.get("title"), "artist": brief.get("artist_vi") or p.get("artist"),
            "type": brief.get("painting_type"), "figure_terms": brief.get("figure_terms"),
            "visual_summary": brief.get("visual_summary")}


def gen_stage1(llm, brief, p, R, log):
    letters = LETTERS[:len(brief["q1_emotions"])]
    plain, free = LETTERS[len(letters)], LETTERS[len(letters) + 1]
    task = f"""VIẾT STAGE_1 cho bức tranh mới. Khuôn trả về: {{"questions": {{"Q1": …, "Q1.1_A": …, …}}}}
- Q1: hỏi ấn tượng đầu khi nhìn toàn bộ tranh. Lựa chọn {', '.join(letters)} = đúng các cảm xúc trong HO_SO.q1_emotions
  (giữ thứ tự), rồi {plain} = "Không có cảm xúc đặc biệt", {free} = "Cảm nhận khác (free input)". Đặt "max_options_exception": true.
  Mỗi lựa chọn X: "next": {{"type":"question","id":"Q1.1_X"}} và feedback riêng.
- Q1.1_{{{', '.join(letters)}}}: "condition": "Q1 == X"; câu dẫn đồng cảm với cảm xúc X rồi hỏi chi tiết nào gợi ra cảm xúc ấy.
  4–5 lựa chọn, MỖI lựa chọn có "next": {{"type":"branch","id": một trong NHANH_STAGE_2}}. Lựa chọn về màu/ánh sáng ->
  BRANCH_2E kèm "entry_hint": "color_light". Phân bổ để nhánh nào cũng được dẫn tới nhiều lần.
- Q1.1_{plain}: "Nếu được chọn một phần để nhìn kỹ…": 5 lựa chọn ứng với ĐỦ 5 nhánh BRANCH_2A..2E.
- KHÔNG viết Q1.1_{free} (code tự thêm)."""
    out = ask_json(llm, style(R), dumps({"NHIEM_VU": task, "TRANH": painting_card(brief, p), "HO_SO": {
        "q1_emotions": brief["q1_emotions"], "NHANH_STAGE_2": branch_list(brief)["stage2"]},
        **examples(R, lambda e, d: d["stages"]["STAGE_1"])}), log)
    qs = out.get("questions", out)
    tmpl = skeleton(R, "stage1_free_input")                               # câu free input: khung chung, trung tính
    tmpl.update({"id": f"Q1.1_{free}", "condition": f"Q1 == {free} (free input)"})
    tmpl["routing_rules"][-1]["next"] = {"type": "question", "id": f"Q1.1_{plain}"}
    qs[f"Q1.1_{free}"] = tmpl
    q1 = qs.get("Q1", {})
    for o in q1.get("options", []):                                        # nhãn engine dùng để nhận diện
        if o.get("id") == plain:
            o["label"] = "Không có cảm xúc đặc biệt"
        if o.get("id") == free:
            o["label"] = "Cảm nhận khác (free input)"
    return {"id": "STAGE_1", "name": "FIRST IMPRESSION", "goal": "Ấn tượng đầu, 1 chi tiết liên quan đến ấn tượng đầu",
            "questions": qs}


def gen_s2_branch(llm, brief, p, R, bid, log):
    L = bid[-1]
    lists = branch_list(brief)
    if bid == "BRANCH_2E":
        info = {"id": bid, "title": lists["stage2"][bid], "elements": brief.get("s2e_elements")}
        mau = examples(R, lambda e, d: d["stages"]["STAGE_2"]["branches"]["BRANCH_2E"])
        extra = ("Nhánh này PHẢI có \"entry_rules\" như mẫu: [{condition về color_light, start_at: <câu đầu tiên về ánh sáng>},"
                 " {condition: \"Các trường hợp còn lại\", start_at: \"Q2E.1\"}].")
    else:
        info = next(b for b in brief["s2_branches"] if b["id"] == bid)
        # mỗi ví dụ đưa nhánh cùng tên, hoặc nhánh cố định ghi ở "stage2_example_branch" trong file khuôn
        mau = examples(R, lambda e, d: d["stages"]["STAGE_2"]["branches"][e.get("stage2_example_branch") or bid])
        extra = ""
    task = f"""VIẾT MỘT NHÁNH STAGE 2: {bid} "{info['title']}". Khuôn trả về:
{{"title": "...", "entry_question": "Q2{L}.1", "questions": {{"Q2{L}.1": …, "Q2{L}.2_A": …}}{', "entry_rules": [...]' if bid == 'BRANCH_2E' else ''}}}
- Q2{L}.1: mời nhìn vùng này, hỏi điều gì thu hút trước; 3–6 lựa chọn lấy từ visible_elements/angles, mỗi lựa chọn
  "next" -> Q2{L}.2_<nhánh con> (hai lựa chọn gần nhau có thể dùng chung nhánh con, vd _BC).
- Mỗi nhánh con dài 2–5 câu: quan sát chậm -> điều gì tạo nên cảm nhận -> một THÍ NGHIỆM THỊ GIÁC / tưởng tượng / so sánh
  (như mẫu: che bớt, đổi vị trí, nhìn từ xa…) -> câu cuối dẫn sang Stage 3.
- Tổng 8–16 câu. Tất cả id bắt đầu bằng "Q2{L}." theo quy ước mẫu.
- Câu cuối mỗi nhánh con: next / default_next -> {{"type":"branch","id": một nhánh NHANH_STAGE_3 hợp nghĩa}} (thường 3A
  hoặc 3C; 3B nếu về quan hệ; 3D nếu về trang phục/bối cảnh). Có thể có lựa chọn rẽ sang nhánh Stage 2 khác.
- Câu về KỸ THUẬT nhìn thấy được (vd chuyển sáng tối, chiều sâu) gắn "context_trigger":
  {{"condition": "Người dùng nhắc tới …", "context": ["Cx"]}} với Cx lấy từ TU_LIEU.
{extra}"""
    out = ask_json(llm, style(R), dumps({"NHIEM_VU": task, "TRANH": painting_card(brief, p), "NHANH": info,
                                      "NHANH_STAGE_2": lists["stage2"], "NHANH_STAGE_3": lists["stage3"],
                                      "TU_LIEU": ctx_menu(brief), **mau}), log)
    out["title"] = info["title"]
    out.setdefault("entry_question", f"Q2{L}.1")
    out["id"] = bid
    return out


def gen_cross(llm, brief, p, R, log):
    task = """VIẾT cross_branch_questions: danh sách 6–8 nhóm, mỗi nhóm một CẶP nhánh Stage 2 khác nhau, kèm ĐÚNG 2 câu hỏi
so sánh hai vùng đó (câu đầu nhắc lại người xem đã nhìn cả hai; câu sau là một phép tưởng tượng "nếu …").
Khuôn: {"groups": [{"if_explored": ["BRANCH_2A","BRANCH_2B"], "questions": ["…?", "…?"]}, …]}"""
    out = ask_json(llm, style(R), dumps({"NHIEM_VU": task, "TRANH": painting_card(brief, p),
                                      "NHANH_STAGE_2": branch_list(brief)["stage2"],
                                      **examples(R, lambda e, d: d["stages"]["STAGE_2"]["cross_branch_questions"])}),
                   log, 4000)
    groups = out.get("groups", out if isinstance(out, list) else [])
    return [{"if_explored": g["if_explored"][:2], "questions": g["questions"][:2], "input_type": "free_text_or_options",
             "next_after_answer": {"type": "dynamic", "rule": "return_current_branch"}} for g in groups
            if len(g.get("if_explored", [])) >= 2 and g.get("questions")]


def gen_s3_branch(llm, brief, p, R, bid, log):
    L = bid[-1]
    lists = branch_list(brief)
    title = lists["stage3"][bid]
    extra = ""
    if bid == "BRANCH_3D":
        extra = (f'Q3D.1 là MENU câu hỏi tư liệu: mỗi lựa chọn là một câu người xem hay hỏi, gắn "context": [Cx] (lấy từ '
                 f'TU_LIEU, phủ các mục quan trọng) và "next" -> Q3D.2_<chữ> (một câu phản tư ngắn sau khi đọc tư liệu, rồi '
                 f'-> STAGE_4, hoặc quay lại Q3D.1 nếu "có câu hỏi khác"). Lựa chọn CUỐI: "Mình muốn tìm hiểu một vấn đề '
                 f'khác" -> Q3D.F (free_text, default_next -> Q3D.1). Lựa chọn menu không cần feedback.')
    elif bid == "BRANCH_3E":
        extra = "Nhánh này theo khuôn của mẫu gần như nguyên văn (đổi chi tiết cho hợp bức tranh mới)."
    else:
        extra = f'Trọng tâm nhánh: {brief["s3_branches"][bid].get("focus", "")}.'
    task = f"""VIẾT MỘT NHÁNH STAGE 3: {bid} "{title}". Khuôn trả về:
{{"title": "{title}", "entry_question": "Q3{L}.1", "questions": {{"Q3{L}.1": …}}}}
- Theo đúng nhịp của 2 mẫu cùng tên nhánh. 5–14 câu. Mọi id bắt đầu bằng "Q3{L}.".
- Câu kết thúc nhánh -> {{"type":"stage","id":"STAGE_4"}}; có thể rẽ sang BRANCH_3E (góc nhìn khác), BRANCH_3D (tư liệu),
  hoặc quay lại một nhánh Stage 2 khi người xem muốn nhìn lại.
- Ở Stage 3 được dùng tư liệu (gắn "context": [Cx] vào lựa chọn hoặc "context_trigger" vào câu), nhưng câu hỏi vẫn mời
  người xem tự diễn giải, không giảng bài.
{extra}"""
    out = ask_json(llm, style(R), dumps({"NHIEM_VU": task, "TRANH": painting_card(brief, p), "NHANH_STAGE_2": lists["stage2"],
                                      "NHANH_STAGE_3": lists["stage3"], "TU_LIEU": ctx_menu(brief),
                                      **examples(R, lambda e, d: d["stages"]["STAGE_3"]["branches"][bid])}), log)
    out["title"], out["id"] = title, bid
    out.setdefault("entry_question", f"Q3{L}.1")
    return out


def gen_stage4(llm, brief, p, R, log):
    tmpl = skeleton(R, "stage4")                     # khung Stage 4 chung; AI viết lại chữ cho hợp tranh mới
    lists = branch_list(brief)
    task = """VIẾT LẠI STAGE_4 cho bức tranh mới. GIỮ NGUYÊN mọi id câu, id lựa chọn, input_type, next, default_next của MẪU
(code sẽ khoá cấu trúc). Chỉ viết lại "text", "label", "feedback" cho hợp bức tranh mới và các nhánh NHANH_STAGE_2.
Khuôn trả về: {"questions": {"Q4.1": {...}, ...}} đủ 14 câu như mẫu."""
    out = ask_json(llm, style(R), dumps({"NHIEM_VU": task, "TRANH": painting_card(brief, p), "NHANH_STAGE_2": lists["stage2"],
                                      "MAU": tmpl}), log)
    new = out.get("questions", out)
    for qid, q in tmpl["questions"].items():                       # khoá cấu trúc: chỉ lấy chữ từ LLM
        nq = new.get(qid) or {}
        if nq.get("text"):
            q["text"] = nq["text"]
        if nq.get("feedback"):
            q["feedback"] = nq["feedback"]
        nopts = {o.get("id"): o for o in nq.get("options") or []}
        for o in q.get("options") or []:
            if o["id"] in nopts:
                o["label"] = nopts[o["id"]].get("label") or o["label"]
                o["feedback"] = nopts[o["id"]].get("feedback") or o.get("feedback", "")
    # hai câu liệt kê chi tiết: dựng từ tên nhánh của tranh mới
    b2 = lists["stage2"]
    q3b = tmpl["questions"]["Q4.3_B"]
    q3b["options"] = [{"id": LETTERS[i], "label": t, "feedback": "Mình ghi nhận chi tiết này nhé."}
                      for i, t in enumerate(b2.values())]
    q3e = tmpl["questions"]["Q4.3_E"]
    q3e["options"] = [{"id": LETTERS[i], "label": t, "next": {"type": "branch", "id": b},
                       "feedback": f"Mình cùng quay lại {t[0].lower() + t[1:]} nhé."} for i, (b, t) in enumerate(b2.items())]
    q3e["options"].append({"id": LETTERS[len(b2)], "label": "Một chủ đề lịch sử",
                           "next": {"type": "branch", "id": "BRANCH_3D"},
                           "feedback": "Mình cùng xem thêm câu chuyện phía sau bức tranh nhé."})
    return tmpl


# ============================================================================ ghép + sửa

def normalize_questions(qs: dict, prefix: str | None = None) -> dict:
    out = {}
    for qid, q in (qs or {}).items():
        if not isinstance(q, dict):
            continue
        q["id"] = qid
        q.setdefault("input_type", "choice_with_free_input" if q.get("options") else "free_text")
        for i, o in enumerate(q.get("options") or []):
            o.setdefault("id", LETTERS[i] if i < len(LETTERS) else str(i))
        if q.get("options") and len(q["options"]) > 5:
            q["max_options_exception"] = True
        out[qid] = q
    return out


def assemble(pid: str, p: dict, brief: dict, blocks: dict, R: dict) -> dict:
    """Ghép các khối của tranh vào KHUNG CHUNG (content/templates/script_template.json, phần skeleton)."""
    st2 = {"id": "STAGE_2", "name": "VISUAL DISCOVERY", "goal": "Phân tích, ghép nối ý nghĩa các chi tiết với nhau",
           "exit_hook": skeleton(R, "stage2_exit_hook"),
           "branches": {}, "exit_revisit": skeleton(R, "stage2_exit_revisit"),
           "cross_branch_questions": blocks["cross"]}
    for b in S2:
        blk = blocks[b]
        br = {"id": b, "title": blk["title"], "entry_question": blk["entry_question"],
              "questions": normalize_questions(blk.get("questions"))}
        if blk.get("entry_rules"):
            br["entry_rules"] = blk["entry_rules"]
        st2["branches"][b] = br
    st3 = {"id": "STAGE_3", "name": "INTERPRETATION & CONTEXT",
           "goal": "Diễn giải cảm xúc, liên hệ bản thân, tìm hiểu bối cảnh và cân nhắc góc nhìn khác", "branches": {}}
    for b in S3:
        blk = blocks[b]
        st3["branches"][b] = {"id": b, "title": blk["title"], "entry_question": blk["entry_question"],
                              "questions": normalize_questions(blk.get("questions"))}
    s1 = blocks["STAGE_1"]
    s1["questions"] = normalize_questions(s1["questions"])
    s4 = blocks["STAGE_4"]
    title = brief.get("title_vi") or p.get("title")
    artist = brief.get("artist_vi") or p.get("artist")
    kw = {b["id"]: b.get("keywords", [])[:8] for b in brief["s2_branches"]}
    kw["BRANCH_2E"] = ["bố cục", "màu sắc", "ánh sáng", "sáng tối", "tông màu", "sắp xếp"]
    kw["BRANCH_3D"] = list(dict.fromkeys(["họa sĩ", "danh tính", "lịch sử", "bối cảnh", "là ai",
                                          (artist or "").split()[-1] if artist else "họa sĩ"]))
    ai = skeleton(R, "ai_behavior")
    ai["free_input_keyword_routing"] = kw
    return {
        "meta": {
            "app_name": "AURA", "target_artwork": title, "artist": artist, "language": "vi", "version": "1.0",
            "purpose": skeleton(R, "purpose"), "entry_point": {"type": "question", "id": "Q1"},
            "conventions": skeleton(R, "conventions"),
            "opening_question": (f"Chào bạn, mình là AURA. Hôm nay mình cùng nhau nhìn chậm bức {title} của {artist} nhé. "
                                 "Trước khi bắt đầu, bạn mong muốn tìm hiểu gì về bức tranh này?"),
            "starter_prompts": (brief.get("starter_prompts") or [])[:4],
            "status": "draft", "generated_by": "tools/make_script.py", "painting_id": pid,
            "generated_at": time.strftime("%Y-%m-%d %H:%M"),
        },
        "general_rules": skeleton(R, "general_rules"),
        "ai_behavior": ai,
        "navigation_schema": skeleton(R, "navigation_schema"),
        "context_database": {
            "items": {f["code"]: {"topic": f["topic"], "content": f["content"],
                                  "trigger_condition": f.get("trigger_condition") or f"Hỏi về {f['topic'].lower()}"}
                      for f in brief["facts"]},
            "rules": [{"if_user_asks_about": ", ".join(f.get("keywords") or [f["topic"].lower()]), "show": [f["code"]]}
                      for f in brief["facts"]],
        },
        "stages": {"STAGE_1": s1, "STAGE_2": st2, "STAGE_3": st3, "STAGE_4": s4},
        "end_nodes": skeleton(R, "end_nodes"),
    }


def block_of(where: str) -> str | None:
    m = re.match(r"Q(\d)(\.|[A-E])", where or "")
    if not m:
        return None
    stage, rest = m.group(1), m.group(2)
    if stage == "1":
        return "STAGE_1"
    if stage == "4":
        return "STAGE_4"
    if stage in "23" and rest in "ABCDE":
        return f"BRANCH_{stage}{rest}"
    return None


REPAIR = """SỬA KHỐI KỊCH BẢN dưới đây cho hết các LỖI được liệt kê (từ bộ kiểm thử tự động). Giữ nguyên mọi phần không lỗi,
giữ nguyên id. Trả về khối đã sửa theo ĐÚNG khuôn của KHOI (cùng các khóa gốc)."""


def run_qa(path: Path, sims: int = 120):
    qa = qa_module()
    rep = qa.run_one(path, sims, 0, None)
    return qa, rep


def step_script(pid: str, llm, force: bool = False, rounds: int = 2) -> Path:
    folder = PAINTINGS / pid
    build = folder / "build"
    brief = load(folder / "brief.json")
    if not brief.get("approved") and not force:
        sys.exit(f"{pid}: brief.json chưa được duyệt (đặt \"approved\": true sau khi kiểm tra, hoặc --force)")
    p = load(folder / "painting.json")
    R = refs()
    blocks = {}

    def block(name, fn):
        f = build / f"{name}.json"
        if f.exists() and not force:
            blocks[name] = load(f)
            return
        print(f"    sinh {name}…")
        blocks[name] = fn(build / name)
        save(f, blocks[name])

    print(f"  {pid}: sinh kịch bản theo khối")
    block("STAGE_1", lambda lg: gen_stage1(llm, brief, p, R, lg))
    for b in S2:
        block(b, lambda lg, b=b: gen_s2_branch(llm, brief, p, R, b, lg))
    block("cross", lambda lg: gen_cross(llm, brief, p, R, lg))
    for b in S3:
        block(b, lambda lg, b=b: gen_s3_branch(llm, brief, p, R, b, lg))
    block("STAGE_4", lambda lg: gen_stage4(llm, brief, p, R, lg))

    out = folder / "script.json"
    for rnd in range(rounds + 1):
        save(out, assemble(pid, p, brief, blocks, R))
        _, rep = run_qa(out)
        errs = [i for i in rep.items if i["level"] == "ERROR"]
        print(f"    QA vòng {rnd}: {len(errs)} lỗi, {rep.count('WARN')} cảnh báo")
        if not errs or rnd == rounds:
            break
        by_block: dict = {}
        for i in errs:
            name = block_of(i["where"])
            if name in blocks:
                by_block.setdefault(name, []).append(f"{i['where']}: {i['msg']}")
        if not by_block:
            print("    lỗi không gắn được với khối nào (xem qa_report.json), dừng tự sửa")
            break
        for name, lst in by_block.items():
            print(f"    sửa {name} ({len(lst)} lỗi)…")
            fixed = ask_json(llm, style(R), dumps({"NHIEM_VU": REPAIR, "LOI": lst, "KHOI": blocks[name]}),
                             build / f"{name}.repair{rnd}")
            if name.startswith("BRANCH_") or name in ("STAGE_1",):
                fixed.setdefault("title", blocks[name].get("title"))
                fixed.setdefault("entry_question", blocks[name].get("entry_question"))
                if name == "STAGE_1":
                    fixed = {**blocks[name], "questions": fixed.get("questions", fixed)}
            if name == "STAGE_4":
                fixed = {**blocks[name], "questions": fixed.get("questions", blocks[name]["questions"])}
            blocks[name] = fixed
            save(build / f"{name}.json", fixed)
    save(folder / "qa_report.json", {"ok": rep.ok, "stats": rep.stats, "items": rep.items})
    if write_chatbot(folder, suggest_chatbot(load(out), R, p, brief)):
        print(f"    đã ghi gợi ý mục \"chatbot\" vào painting.json (xem: python tools/make_script.py chatbot {pid})")
    qa_module().print_report(rep, False)
    print(f"  {pid}: script.json {'ĐẠT kiểm thử tự động' if rep.ok else 'CHƯA ĐẠT, xem qa_report.json'}; "
          f"sau khi người duyệt đọc thử, đặt meta.reviewed = true rồi chạy install")
    return out


# ============================================================================ mục "chatbot" của painting.json

KIND_BG = ("identity", "history", "place")          # thứ tự tư liệu nền: ai / cái gì -> sáng tác -> nơi lưu giữ
HIST_TOPIC = re.compile(r"lịch sử|sáng tác|đặt vẽ|niên đại|vẽ khi nào|hợp đồng|người vẽ|họa sĩ|bức tranh vẽ|ai đặt", re.I)
PLACE_TOPIC = re.compile(r"nơi lưu|lưu giữ|hành trình|bảo tàng|danh tiếng", re.I)
TECH_TOPIC = re.compile(r"kỹ thuật|ánh sáng|bố cục|chất liệu|màu|phối cảnh|nét", re.I)
YEAR = re.compile(r"\b1[3-6]\d\d\b")


def suggest_chatbot(script: dict, R: dict | None = None, painting: dict | None = None,
                    brief: dict | None = None) -> dict:
    """Gợi ý mục "chatbot" RIÊNG của tranh (docs/CONTENT.md) từ chính tư liệu của nó. Chỉ là gợi ý: người duyệt đọc lại.
    1. Hồ sơ (brief.json) có ghi loại cho từng mục tư liệu ("kind") -> dùng luôn: chính xác nhất.
    2. Không có: đoán. Nền = C1 (đặc tả: mục danh tính / chủ đề) + mục về sáng tác + mục nhắc tên bảo tàng của tranh.
       Kỹ thuật = mục có từ chuyên môn (technique_terms trong file khuôn: 1 từ "strong" hoặc 2 từ "weak")."""
    items = (script.get("context_database") or {}).get("items") or {}
    ids = list(items)
    facts = [f for f in (brief or {}).get("facts") or [] if isinstance(f, dict) and f.get("code") in items]
    if any(f.get("kind") for f in facts):
        bg = [next(f["code"] for f in facts if f.get("kind") == k) for k in KIND_BG
              if any(f.get("kind") == k for f in facts)]
        tech = [f["code"] for f in facts if f.get("kind") == "technique"]
        kw = [w for w in (brief or {}).get("technique_keywords") or [] if isinstance(w, str) and w.strip()]
        return {"background_contexts": bg or ids[:2], "technique_contexts": tech, "technique_keywords": kw[:6]}
    bg = ids[:1]
    hist = next((c for c, v in items.items() if c not in bg and HIST_TOPIC.search(v.get("topic", ""))), None) or \
        next((c for c, v in items.items() if c not in bg and YEAR.search(v.get("content", "")[:200])), None)
    if hist:
        bg.append(hist)
    museum = re.sub(r"^(Bảo tàng|Phòng trưng bày|Phòng tranh)\s+", "",
                    ((painting or {}).get("museum") or "").split(",")[0]).strip().lower()
    says_place = lambda c: bool(museum) and museum in items[c].get("content", "")[:300].lower()   # noqa: E731
    if not any(says_place(c) for c in bg):
        place = next((c for c in ids if c not in bg and says_place(c)), None) or \
            next((c for c, v in items.items() if c not in bg and PLACE_TOPIC.search(v.get("topic", ""))), None)
        if place:
            bg.append(place)
    terms = (R or {"template": load(TEMPLATE)})["template"].get("technique_terms") or {}
    strong, weak = terms.get("strong") or [], terms.get("weak") or []
    tech, kw = [], []
    for c, v in items.items():
        text = f"{v.get('topic', '')} {v.get('content', '')}".lower()
        s = [t for t in strong if t in text]
        w = [t for t in weak if t in text]
        if s and (len(s) + len(w) >= 2 or TECH_TOPIC.search(v.get("topic", ""))):
            tech.append(c)
            kw += s
    return {"background_contexts": bg, "technique_contexts": tech,
            "technique_keywords": list(dict.fromkeys(kw))[:6]}


def write_chatbot(folder: Path, cfg: dict, force: bool = False) -> bool:
    """Ghi mục "chatbot" vào painting.json (chèn trước "seeing", giữ nguyên phần còn lại). Đã có thì chỉ ghi khi force."""
    pj = folder / "painting.json"
    d = load(pj)
    if d.get("chatbot") and not force:
        return False
    d["chatbot"] = cfg
    keys = list(d)                                               # đặt "chatbot" ngay trước "seeing" cho dễ tìm
    keys.remove("chatbot")
    at = keys.index("seeing") if "seeing" in keys else len(keys)
    d = {k: d[k] for k in keys[:at] + ["chatbot"] + keys[at:]}
    from aura.content import dumps as dumps_compact
    pj.write_text(dumps_compact(d), encoding="utf-8")
    return True


def step_chatbot(pid: str, force: bool = False) -> None:
    folder = PAINTINGS / pid
    script = load(folder / "script.json")
    brief = load(folder / "brief.json") if (folder / "brief.json").exists() else None
    cfg = suggest_chatbot(script, None, load(folder / "painting.json"), brief)
    items = script["context_database"]["items"]
    print(f"  {pid}: gợi ý mục \"chatbot\":")
    for k in ("background_contexts", "technique_contexts"):
        print(f"    {k}: " + ", ".join(f"{c} ({items[c]['topic']})" for c in cfg[k]))
    print(f"    technique_keywords: {cfg['technique_keywords']}")
    if write_chatbot(folder, cfg, force):
        print("  -> đã ghi vào painting.json (đọc lại và sửa nếu cần)")
    else:
        print("  painting.json đã có mục \"chatbot\": giữ nguyên (dùng --force để ghi đè bằng gợi ý)")


def step_install(pid: str) -> None:
    """Duyệt kịch bản TẠI CHỖ: đặt status approved cho script.json (và painting.json). Không chép đi đâu, không sửa code."""
    folder = PAINTINGS / pid
    d = load(folder / "script.json")
    _, rep = run_qa(folder / "script.json")
    if not rep.ok:
        sys.exit(f"{pid}: QA chưa đạt, chưa duyệt được (xem: python tools/make_script.py qa {pid})")
    if not d["meta"].get("reviewed"):
        sys.exit(f"{pid}: chưa có người duyệt (đặt meta.reviewed = true trong script.json sau khi đọc thử)")
    d["meta"]["status"] = "approved"
    save(folder / "script.json", d)
    pj = load(folder / "painting.json")
    if pj.get("status") != "approved":
        pj["status"] = "approved"
        save(folder / "painting.json", pj)
    brief = load(folder / "brief.json") if (folder / "brief.json").exists() else None
    if write_chatbot(folder, suggest_chatbot(d, None, pj, brief)):
        print(f"  {pid}: chưa có mục \"chatbot\" trong painting.json: đã ghi gợi ý, nên đọc lại")
    print(f"  {pid}: đã duyệt. App dùng kịch bản này từ lần khởi động tới. Kiểm tra kho: python tools/check_content.py")


def step_from_app(pid: str) -> None:
    """Tạo sources.json (+ bổ sung painting.json) từ một tranh đã có trong kho (để chạy thử khỏi crawl)."""
    from dataclasses import asdict
    from aura.data import ALL_PAINTINGS
    p = next((x for x in ALL_PAINTINGS if x.id == pid), None)
    if not p:
        sys.exit(f"Không có tranh '{pid}' trong kho (approved). Có: {[x.id for x in ALL_PAINTINGS]}")
    d = asdict(p)
    folder = PAINTINGS / pid
    pj, sp = folder / "painting.json", folder / "sources.json"
    cur = load(pj) if pj.exists() else {}
    app = {k: d[k] for k in ("title", "artist", "year", "museum", "url", "seeing", "story", "look_points",
                             "details", "aliases")}
    merged = {**cur, "id": pid, **{k: v for k, v in app.items() if v}}         # nội dung nhóm ưu tiên
    merged.setdefault("status", "draft")                                       # ảnh: image.jpg trong thư mục tranh
    merged["tier"] = "scripted"
    save(pj, merged)
    text = "\n".join([p.seeing, p.story, " ".join(f"{lp['title']}: {lp['text']}" for lp in d["look_points"]),
                      " ".join(f"{v['title']}: {v['location']} {v['note']}" for v in d["details"].values()),
                      ": ".join(p.word), p.footnote[0]])
    mine = {"lang": "vi", "title": f"painting.json: {p.title}", "url": p.url, "license": "nội dung nhóm", "text": text}
    src = load(sp) if sp.exists() else {}
    texts = [t for t in src.get("texts", []) if t.get("title") != mine["title"]] + [mine]
    save(sp, {**src, "texts": texts})
    print(f"  Đã gộp nội dung painting.json vào {folder.relative_to(ROOT)}/sources.json ({len(texts)} văn bản nguồn)")
    if len(texts) == 1:
        print("  Gợi ý: crawl thêm nguồn + ảnh:  python tools/crawl_paintings.py fetch --search \"<tên tranh>\" "
              f"--id {pid}")


def main():
    ap = argparse.ArgumentParser(description="Sinh kịch bản AURA theo khuôn chung (content/templates/script_template.json)")
    ap.add_argument("cmd", choices=["brief", "script", "qa", "install", "batch", "from-app", "chatbot"])
    ap.add_argument("pid", nargs="?", help="id tranh (tên thư mục trong content/paintings)")
    ap.add_argument("--step", choices=["brief", "script"], help="cho batch")
    ap.add_argument("--max", type=int, default=0)
    ap.add_argument("--force", action="store_true", help="sinh lại cả khi đã có / bỏ qua kiểm tra duyệt brief")
    ap.add_argument("--sims", type=int, default=150)
    a = ap.parse_args()

    if a.cmd == "from-app":
        return step_from_app(a.pid)
    if a.cmd == "qa":
        qa, rep = run_qa(PAINTINGS / a.pid / "script.json", a.sims)
        qa.print_report(rep, True)
        return
    if a.cmd == "install":
        return step_install(a.pid)
    if a.cmd == "chatbot":
        return step_chatbot(a.pid, a.force)
    llm = get_llm()
    if a.cmd == "brief":
        step_brief(a.pid, llm, a.force)
    elif a.cmd == "script":
        step_script(a.pid, llm, a.force)
    else:
        ids = sorted(f.parent.name for f in PAINTINGS.glob("*/painting.json"))
        if a.step == "script":
            ids = [i for i in ids if (PAINTINGS / i / "brief.json").exists()
                   and load(PAINTINGS / i / "brief.json").get("approved")]
        ids = ids[: a.max] if a.max else ids
        print(f"batch {a.step}: {len(ids)} tranh")
        for i, pid in enumerate(ids, 1):
            print(f"[{i}/{len(ids)}] {pid}")
            try:
                (step_brief if a.step == "brief" else step_script)(pid, llm, a.force)
            except SystemExit as e:
                print(f"  bỏ qua: {e}")
            except Exception as e:                                    # noqa: BLE001
                print(f"  LỖI {type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
