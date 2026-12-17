"""
Cầu nối Engine kịch bản (Chatbot/) với màn chat của AURA.

App chỉ làm việc với interface `SocraticEngine` trong aura/socratic.py:

    async start(painting)                        -> AuraTurn
    async reply(painting, history, user_text)    -> AuraTurn

Lớp `AuraChatbotEngine` dưới đây cài đặt đúng hai hàm đó:
  - Tranh có kịch bản content/paintings/<id>/script.json (id kịch bản = id tranh)
    thì chạy bằng Engine của nhóm.
  - Tranh chưa có kịch bản thì dùng engine dự phòng (kịch bản mẫu ScriptedSocraticEngine),
    nên các tranh khác vẫn chat được như cũ.

Gắn vào app (main.py):
    from Chatbot.aura_adapter import AuraChatbotEngine
    AuraApp(page, engine=AuraChatbotEngine())
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import sys
import threading
from dataclasses import dataclass, field
from typing import Optional

from aura.data import Painting

from . import stream
from .general import GeneralGuide
from .generic import FOOTNOTE_RE, PaintingSocratic
from .journey import PAUSE_LEAD, REST_CHIP, RESUME_CHIP, RESUME_QUESTION
from .library import EXIT_Q
from aura.socratic import (AuraTurn, Choice, DetailAttachment, Info, Message, ScriptedSocraticEngine,
                           SocraticEngine, Summary)

# Lời phản hồi cho mỗi câu trả lời do engine viết (result["feedback"]: lời viết sẵn cho từng lựa chọn trong kịch
# bản, lời AI viết, hoặc nhắc lại ý người xem khi không có AI). Không còn xoay vòng câu đệm chung chung kiểu
# "Cảm ơn bạn đã chia sẻ": không có lời phản hồi riêng thì đi thẳng vào câu hỏi kế.
FIRST_ACK = "Mình cùng bắt đầu từ cái nhìn đầu tiên nhé."
NAV_ACKS = ["Được, mình cùng đi theo hướng đó nhé.", "Mình cùng chuyển sang hướng đó nhé."]
CONTEXT_ACK = "Mình chia sẻ thêm một chút thông tin để bạn tham khảo nhé."

CLOSING_FALLBACK = ("Cảm ơn bạn đã cùng khám phá bức tranh. Những điều bạn tự nhận ra là của riêng "
                    "bạn, và bức tranh luôn ở đây nếu bạn muốn quay lại nhìn thêm.")


@dataclass
class _Session:
    """Trạng thái hội thoại của một bức tranh (Engine của nhóm là stateless, app giữ state)."""
    script_id: str
    state: dict
    chips: list = field(default_factory=list)       # chip gợi ý của lượt gần nhất
    last_branch: Optional[str] = None               # nhánh đã đính kèm ảnh gần nhất
    replies: int = 0                                # số lượt người dùng đã gửi
    ack_i: int = 0                                  # xoay vòng câu đệm để không lặp
    last_focus: Optional[str] = None                # ảnh chuyên biệt (Painting.chat_focus) đã mở gần nhất


GENERIC = "generic"     # script_id của phiên chạy bằng engine chung (tranh chưa có kịch bản JSON)


def _final(progress: Optional[dict]) -> Optional[dict]:
    """Tổng kết lúc kết thúc hành trình: chỉ phần đánh giá, không kèm câu hỏi "có muốn tiếp tục không"."""
    if not progress:
        return None
    return {k: v for k, v in progress.items() if k not in ("question", "actions")}


def summary_text(a: dict) -> str:
    """Thẻ tổng kết: chỉ dùng lời của người dùng, không kết luận thay họ."""
    # Engine ghi cả chữ trên chip (câu hỏi, có dấu "?") vào explored_details: chỉ giữ chi tiết thật.
    details = [d for d in (a.get("explored_details") or []) if d and not d.rstrip().endswith("?")]
    rows = [
        ("Ấn tượng ban đầu", a.get("initial_impression")),
        ("Chi tiết bạn đã chú ý", ", ".join(details)),
        ("Thay đổi so với ban đầu", a.get("impression_change")),
        ("Một câu về bức tranh lúc này", a.get("one_sentence_now")),
        ("Điều bạn muốn người khác để ý", a.get("for_a_newcomer")),
    ]
    lines = [f"{k}: {v}" for k, v in rows if v]
    if not lines:
        return (f"Bạn đã dành thời gian nhìn chậm “{a.get('painting', 'bức tranh')}”. "
                "Những điều bạn nhận ra là của riêng bạn.")
    return "\n".join(lines)


# Phần nặng của chatbot (Hub: kịch bản JSON + chỉ mục hỏi đáp; chuỗi LLM: client HTTP của từng nhà cung cấp;
# engine chung; Hỏi Aura) KHÔNG giữ trạng thái của từng người dùng: trạng thái nằm trong _Session. Nên cả máy
# chủ dùng CHUNG một bản thay vì mỗi phiên (mỗi tab trình duyệt) dựng một bản riêng: trước đây mỗi phiên
# tốn thêm 5-7 MB RAM và vài giây CPU trên máy chủ 0,1 CPU. Dùng chung còn có lợi: một phiên gặp Groq báo
# hết lượt thì bộ ngắt mạch nghỉ Groq cho mọi phiên, không ai phải chờ lỗi lại lần nữa.
_SHARED: dict = {}
_SHARED_LOCK = threading.Lock()


def _shared(key, factory):
    obj = _SHARED.get(key)
    if obj is None:
        with _SHARED_LOCK:
            obj = _SHARED.get(key)
            if obj is None:
                obj = _SHARED[key] = factory()
    return obj


def _make_llm():
    """LLM nếu .env có key, ngược lại None (Engine chạy chế độ từ khoá offline)."""
    try:
        from .llm import make_llm
        return make_llm()
    except Exception as e:                     # thiếu thư viện / cấu hình sai: vẫn chạy offline
        print(f"[chatbot] Không bật được LLM, chạy offline: {e}")
        return None


def _make_hub():
    """Hub của app: kịch bản lấy theo nguồn dữ liệu của app (catalog.db nếu có, không thì thư mục)."""
    from aura.data import CATALOG
    from .hub import Hub
    from .library import PaintingLibrary
    return Hub(llm=_make_llm(), library=PaintingLibrary(catalog=CATALOG))


class AuraChatbotEngine:
    streams = True          # reply / ask_general nhận on_text: chữ AI hiện dần trên màn hình (xem stream.py)

    def __init__(self, hub=None, fallback: Optional[SocraticEngine] = None):
        """hub: Chatbot.Hub đã tạo sẵn (để test). Mặc định tự tạo khi cần, kèm LLM nếu có key."""
        self._hub = hub
        self._hub_failed = False
        self.fallback = fallback or ScriptedSocraticEngine()
        self._sessions: dict[str, _Session] = {}      # painting.id -> phiên chat
        self._sigs: dict[str, str] = {}               # script_id -> dấu vân tay nội dung kịch bản
        self._generic_engine: Optional[PaintingSocratic] = None
        self._general: Optional[GeneralGuide] = None

    # ------------------------------------------------------------------ Hỏi Aura (tab chung)
    async def ask_general(self, text: str, history: list[dict], on_text=None) -> dict:
        """Hỏi đáp mở về Phục Hưng / mọi bức tranh, kèm nhận diện tranh trong Kho tranh (Chatbot/general.py).
        on_text({"lead": ...}): nhận lời đáp AI đang viết dở (gọi từ luồng khác) để hiện dần."""
        return await self._run(self.general.reply, text, history, on_text=on_text)

    @property
    def general(self) -> GeneralGuide:
        if self._general is None:
            from aura.data import ALL_PAINTINGS
            from aura.topics import ALL as TOPICS
            try:
                hub = self.hub
            except Exception:
                hub = None
            llm = getattr(hub, "llm", None)
            self._general = _shared(("general", id(hub)), lambda: GeneralGuide(llm, ALL_PAINTINGS,
                                                                               list(TOPICS.values())))
        return self._general

    # ------------------------------------------------------------------ SocraticEngine
    async def start(self, painting: Painting) -> AuraTurn:
        script_id = self._script_for(painting)
        if not script_id:
            # tranh chưa có kịch bản riêng: lộ trình chung dựng từ dữ liệu tranh, có AI thì trả lời 3 bước
            desc, state = self.generic.start(painting)
            self._sessions[painting.id] = _Session(GENERIC, state)
            return self._generic_turn(painting, desc, self.progress(painting))
        r = await self._run(self.hub.start, script_id)
        session = _Session(script_id, r["state"])
        self._sessions[painting.id] = session
        return self._to_turn(painting, session, r)

    async def reply(self, painting: Painting, history: list[Message], user_text: str, on_text=None,
                    question: bool = False) -> AuraTurn:
        """on_text: như ask_general; lượt trả lời chính thức vẫn là AuraTurn trả về.
        question=True: chắc chắn là câu hỏi (hỏi về một vùng tranh vừa cắt ra): trả lời thẳng, không phân loại."""
        session = self._sessions.get(painting.id)
        if session is None:
            await self.start(painting)                # phiên bị mất (vd app khởi động lại)
            session = self._sessions[painting.id]
        if session.script_id == GENERIC:
            desc, session.state = await self._run(self.generic.reply, painting, session.state, user_text,
                                                  on_text=on_text)
            session.replies += 1
            return self._generic_turn(painting, desc, self.progress(painting))
        user_input = self._as_input(session, user_text)
        # Đang ở menu chọn hướng (Q2.F, danh sách chi tiết...) thì câu trả lời là chọn hướng, không phải cảm nhận
        at_menu = (session.state.get("node") or {}).get("id") in (EXIT_Q, "BRANCH_LIST", "BRIDGE")
        nav = at_menu or any(c.get("kind") == "nav" and c["text"].strip() == (user_text or "").strip()
                             for c in session.chips)
        if question and isinstance(user_input, str):
            r = await self._run(self.hub.ask, session.state, user_input, on_text=on_text)
        else:
            r = await self._run(self.hub.step, session.state, user_input, on_text=on_text)
        session.replies += 1
        typed = isinstance(user_input, str)          # gõ tự do (không phải bấm nút gợi ý)
        return self._to_turn(painting, session, r, ack=self._ack(session, r, nav, typed))

    # ------------------------------------------------------------------ lưu / đọc lại phiên
    def export_session(self, painting_id: str) -> Optional[dict]:
        """Trạng thái phiên chat dạng JSON để app cất vào bộ nhớ trình duyệt (None: không có gì để cất)."""
        s = self._sessions.get(painting_id)
        if s is None:
            return None
        sig = self._generic_sig(painting_id) if s.script_id == GENERIC else self._sig(s.script_id)
        return {"script": s.script_id, "sig": sig, "state": s.state, "chips": s.chips,
                "last_branch": s.last_branch, "replies": s.replies, "ack_i": s.ack_i, "last_focus": s.last_focus}

    def import_session(self, painting: Painting, data: Optional[dict]) -> bool:
        """Nạp lại phiên đã cất. Từ chối (False) khi kịch bản đã đổi kể từ lúc cất: chỗ đang đứng
        trong kịch bản cũ có thể không còn, nói tiếp sẽ lệch, nên để app chào lại từ đầu."""
        if not isinstance(data, dict) or not isinstance(data.get("state"), dict):
            return False
        script_id = self._script_for(painting)
        if not script_id:
            script_id = GENERIC
            ok = data.get("script") == GENERIC and data.get("sig") == PaintingSocratic.signature(painting)
        else:
            ok = data.get("script") == script_id and data.get("sig") == self._sig(script_id)
        if not ok:
            return False
        self._sessions[painting.id] = _Session(script_id, data["state"], list(data.get("chips") or []),
                                               data.get("last_branch"), int(data.get("replies") or 0),
                                               int(data.get("ack_i") or 0), data.get("last_focus"))
        return True

    def progress(self, painting: Painting) -> Optional[dict]:
        """Tổng kết hành trình (đánh giá ngầm 5 tiêu chí) của cuộc trò chuyện đang mở, cho bảng "Tạm dừng & Đánh
        giá" / thẻ tạm dừng trong chat. Kèm câu hỏi và hai lựa chọn của bảng. None: chưa có cuộc trò chuyện."""
        s = self._sessions.get(painting.id)
        if s is None:
            return None
        try:
            if s.script_id == GENERIC:
                data = self.generic.progress(painting, s.state)
            else:
                data = self.hub.engine(s.script_id).criteria(s.state)
        except Exception as e:                       # state cũ / hỏng: không làm hỏng màn chat
            print(f"[chatbot] Không tính được tổng kết: {e}")
            return None
        return {**data, "question": RESUME_QUESTION, "actions": [RESUME_CHIP, REST_CHIP]}

    def reset(self, painting_id: str) -> None:
        """Quên phiên chat của tranh (người dùng bấm "Bắt đầu lại" hoặc đăng xuất)."""
        self._sessions.pop(painting_id, None)

    def knowledge(self, painting: Painting) -> list[Info]:
        """Kho tư liệu chatbot dựa vào để trả lời (các thẻ context của kịch bản), cho màn Tư liệu."""
        script_id = self._script_for(painting)
        if not script_id:
            # tranh chưa có kịch bản: tư liệu chính là phần giới thiệu đã biên soạn trong aura/data.py
            p = painting
            clean = lambda s: FOOTNOTE_RE.sub("", s or "").strip()      # noqa: E731 (bỏ dấu chú thích "[1]")
            cards = [Info("Bức tranh vẽ gì", clean(p.seeing)), Info("Chuyện phía sau", clean(p.story)),
                     Info(p.word[0].replace("Một từ mới: ", "Từ mới: "), clean(p.word[1]))]
            cards += [Info(f"Chi tiết: {d.title}", clean(f"{d.location} {d.note}")) for d in p.details.values()]
            return [c for c in cards if c.text]
        items = self.hub.engine(script_id).contexts
        return [Info(c.get("topic") or code, c.get("content") or "") for code, c in items.items()
                if c.get("content")]

    @property
    def generic(self) -> PaintingSocratic:
        """Engine chung cho tranh chưa có kịch bản; dùng chung AI (và bộ ngắt mạch) với Hub."""
        if self._generic_engine is None:
            try:
                hub = self.hub
            except Exception:
                hub = None
            llm = getattr(hub, "llm", None)
            self._generic_engine = _shared(("generic", id(hub)), lambda: PaintingSocratic(llm))
        return self._generic_engine

    @staticmethod
    def _generic_sig(painting_id: str) -> str:
        from aura.data import PAINTINGS
        p = PAINTINGS.get(painting_id)
        return PaintingSocratic.signature(p) if p else ""

    @staticmethod
    def _generic_turn(painting: Painting, desc: dict, progress: Optional[dict] = None) -> AuraTurn:
        """Đổi mô tả lượt của engine chung sang AuraTurn cho màn chat."""
        p = painting
        paragraphs: list[str] = []
        infos: list[Info] = []
        if desc.get("pause"):
            # xin tạm dừng giữa chừng: thẻ tổng kết hành trình + câu hỏi có muốn tiếp tục (màn chat vẽ)
            return AuraTurn([desc["lead"] or PAUSE_LEAD], stage=desc["stage"], progress=progress, paused=True)
        if desc["end"]:
            if desc["lead"]:
                paragraphs.append(desc["lead"])
            paragraphs.append(CLOSING_FALLBACK)
            return AuraTurn(paragraphs, stage=3, done=True,
                            summary=Summary("Bạn vừa khám phá",
                                            f"Bạn đã nhìn chậm “{p.title}” của {p.artist}: tách điều thấy khỏi "
                                            "điều đoán, rồi đối chiếu với tư liệu của bảo tàng.",
                                            action="Làm quiz nhỏ" if p.quiz else "Chia sẻ cảm nhận"),
                            source=f"Nguồn: {p.museum} · Xem nguồn ↗",
                            progress=_final(progress))
        if desc["lead"]:
            if desc["general"]:          # ngoài tư liệu của tranh: ghi rõ trên thẻ
                infos.append(Info("Ngoài tư liệu của bức tranh", desc["lead"], general=True))
            else:
                paragraphs.append(desc["lead"])
        info_at = len(paragraphs)
        if desc["info"]:
            infos.append(Info(*desc["info"]))
        paragraphs.append(desc["question"])
        attachment = None
        d = p.details.get(desc["detail"]) if desc["detail"] else None
        if d:
            attachment = DetailAttachment(d.key, d.chat_crop or d.crop, label=d.title)
        return AuraTurn(paragraphs, [Choice(c) for c in desc["choices"]], stage=desc["stage"],
                        attachment=attachment, infos=infos, info_at=info_at)

    def _sig(self, script_id: str) -> str:
        if script_id not in self._sigs:
            eng = self.hub.engine(script_id)
            # tính một lần cho mỗi bản Engine (Engine dùng chung; kịch bản sửa xong -> Engine mới -> tính lại)
            sig = getattr(eng, "_aura_sig", None)
            if sig is None:
                raw = json.dumps(eng.d, ensure_ascii=False, sort_keys=True).encode("utf-8")
                sig = eng._aura_sig = hashlib.sha1(raw).hexdigest()[:16]
            self._sigs[script_id] = sig
        return self._sigs[script_id]

    # ------------------------------------------------------------------ internals
    @property
    def hub(self):
        if self._hub is None:
            self._hub = _shared("hub", _make_hub)
        return self._hub

    def _script_for(self, painting: Painting) -> Optional[str]:
        """id kịch bản của tranh, hoặc None nếu chưa có / kịch bản lỗi."""
        if self._hub_failed:
            return None
        try:
            info = self.hub.lib.resolve(painting.id)
        except FileNotFoundError as e:               # không có folder scripts
            print(f"[chatbot] {e}")
            self._hub_failed = True
            return None
        except KeyError:                             # tranh này chưa có kịch bản
            return None
        if not info.ok:
            print(f"[chatbot] Kịch bản {info.id} lỗi, dùng kịch bản mẫu: {info.errors}")
            return None
        return info.id

    @staticmethod
    async def _run(fn, *args, on_text=None):
        # Engine/LLM chạy đồng bộ: đưa sang thread để giao diện không đứng.
        # Bản web (Pyodide) không có thread nên gọi thẳng.
        # on_text: đặt làm "nơi nhận chữ" (stream.SINK) ngay trong luồng chạy engine, chỉ cho lượt này.
        def call():
            token = stream.SINK.set(on_text)
            try:
                return fn(*args)
            finally:
                stream.SINK.reset(token)

        if sys.platform == "emscripten":
            return call()
        return await asyncio.to_thread(call)

    @staticmethod
    def _as_input(session: _Session, user_text: str):
        text = (user_text or "").strip()
        for c in session.chips:
            if c["text"].strip() == text:
                if c.get("option_id"):               # bấm 1 câu trả lời có sẵn trong kịch bản
                    return {"option_id": c["option_id"]}
                return {"suggestion_id": c["id"]}    # bấm 1 chip gợi ý của engine
        return text

    def _chips(self, session: _Session, r: dict) -> list:
        """Chip hiển thị: ưu tiên các câu TRẢ LỜI nhóm đã viết trong kịch bản (options).

        Engine mặc định hiện chip là câu HỎI của người dùng (từ *.hints.json). Ở chế độ offline
        bot không trả lời được các câu hỏi đó nên hội thoại thành "hỏi - hỏi", rất cụt.
        Dùng options thì bấm chip = trả lời đúng câu đang hỏi, đi đúng nhánh kịch bản.
        Menu điều hướng (Q2.F, chọn nhánh, quay lại) và câu không có options giữ chip của engine.
        """
        q = r["question"]
        engine_chips = q["suggestions"] if q else []
        node = r["state"].get("node") or {}
        if r.get("paused"):
            return engine_chips                      # "Tiếp tục hoàn thành" / "Tạm nghỉ & Lưu lại"
        if node.get("id") == "CROSS":
            # câu so sánh hai chi tiết: mời người dùng tự gõ; chip câu hỏi chung chung chỉ dẫn tới
            # "chưa có thông tin đáng tin cậy" nên không hiện
            return []
        if not q or node.get("type") != "question" or node.get("id") == EXIT_Q:
            return engine_chips
        node_def = self.hub.engine(session.script_id).q.get(node["id"], ({},))[0]
        options = [o for o in node_def.get("options", []) if "free input" not in o["label"].lower()]
        if not options:
            return engine_chips
        return [{"id": o["id"], "text": o["label"], "kind": "option", "option_id": o["id"]}
                for o in options]

    @staticmethod
    def _ack(session: _Session, r: dict, nav: bool, typed: bool = False) -> str:
        """Câu đệm cho lượt vừa rồi. Rỗng khi engine đã có lời đệm riêng, đang tạm dừng hoặc hội thoại kết thúc."""
        if r["ended"] or r["ack"] or r.get("paused"):
            return ""
        if r["contexts"]:
            # người xem tự gõ câu hỏi: thẻ trả lời thẳng câu đó, không cần câu đệm chung chung
            return "" if typed else CONTEXT_ACK
        if nav:                                      # chọn hướng đi (menu): xác nhận ngắn
            text = NAV_ACKS[session.ack_i % len(NAV_ACKS)]
            session.ack_i += 1
            return text
        return FIRST_ACK if session.replies == 1 else ""

    def _to_turn(self, painting: Painting, session: _Session, r: dict, ack: str = "") -> AuraTurn:
        session.state = r["state"]
        q = r["question"]
        session.chips = self._chips(session, r)
        if r.get("paused"):
            # xin tạm dừng giữa chừng: lời AURA + thẻ tổng kết hành trình (5 tiêu chí) hỏi có muốn tiếp tục không;
            # hai lựa chọn nằm trong thẻ (màn chat vẽ), không phải nút gợi ý thường
            return AuraTurn([r["ack"] or PAUSE_LEAD], stage=max(0, min(3, int(r["stage"]))),
                            progress=self.progress(painting), paused=True)

        # Phản hồi đúng câu trả lời vừa rồi (kịch bản viết sẵn hoặc AI viết). Có nó thì bỏ câu đệm chung chung.
        feedback = (r.get("feedback") or "").strip()
        if feedback:
            ack = ""
        paragraphs: list[str] = []
        info_at, infos = 0, []
        if r["ended"]:
            if feedback:
                paragraphs.append(feedback)
            paragraphs.append(r["ack"] or CLOSING_FALLBACK)
        else:
            if r["ack"]:
                paragraphs.append(r["ack"])
            elif feedback:
                paragraphs.append(feedback)
            elif ack and (r["contexts"] or not q):
                paragraphs.append(ack)
            # tư liệu hiện thành thẻ riêng (tên chủ đề + nội dung) ngay sau lời dẫn
            info_at = len(paragraphs)
            infos = [Info(c["topic"], c["content"], general=c.get("source") == "general")
                     for c in r["contexts"]]
            if q:
                # câu đệm là một đoạn riêng, câu hỏi một đoạn riêng (giao diện tô nổi câu hỏi)
                lead = ack if (ack and not r["ack"] and not r["contexts"]) else ""
                if lead:
                    paragraphs.append(lead)
                paragraphs.append(q["text"])
        if not paragraphs and not infos:
            paragraphs.append(CLOSING_FALLBACK if r["ended"] else "Bạn muốn nhìn tiếp điều gì?")

        summary = None
        progress = None
        if r["assessment"]:
            summary = Summary("Bạn vừa khám phá", summary_text(r["assessment"]),
                              action="Làm quiz nhỏ" if painting.quiz else "Chia sẻ cảm nhận")
            progress = r["assessment"].get("criteria")      # kết thúc: thẻ tổng kết 5 tiêu chí (không hỏi tiếp)

        source = None
        if r["sources"] and not infos:     # có thẻ tư liệu thì thẻ đã ghi rõ chủ đề
            source = "Thông tin: " + " · ".join(r["sources"])
        elif r["ended"]:
            source = f"Nguồn: {painting.museum} · Xem nguồn ↗"

        return AuraTurn(
            paragraphs=paragraphs,
            choices=[Choice(c["text"]) for c in session.chips],
            stage=max(0, min(3, int(r["stage"]))),
            attachment=self._attachment(painting, session, r, self._asking_branch(session, r)),
            summary=summary,
            source=source,
            done=bool(r["ended"]),
            infos=infos,
            info_at=info_at,
            progress=progress,
        )

    def _asking_branch(self, session: _Session, r: dict) -> Optional[str]:
        """Nhánh của câu ĐANG hỏi. (r["detail"]["branch"] là nhánh của câu vừa TRẢ LỜI: dùng nó thì ảnh mở nhánh
        hiện trễ một câu, và mất hẳn khi câu thứ hai của nhánh có ảnh riêng.)"""
        qid = (r.get("question") or {}).get("id")
        try:
            return self.hub.engine(session.script_id).q.get(qid, (None, None, None))[2]
        except Exception:
            return None

    @staticmethod
    def _attachment(painting: Painting, session: _Session, r: dict,
                    asking: Optional[str] = None) -> Optional[DetailAttachment]:
        """Đính kèm ảnh: ảnh chuyên biệt của đúng câu đang hỏi (Painting.chat_focus, vd thí nghiệm che mắt chỉ để
        lại khóe miệng), không có thì ảnh chi tiết ngay câu đầu khi hội thoại vừa chuyển sang một nhánh có ảnh."""
        branch = asking
        new_branch = bool(branch) and branch != session.last_branch
        if new_branch:
            session.last_branch = branch
        qid = (r.get("question") or {}).get("id")
        focus = painting.chat_focus.get(qid) if qid else None
        if focus is not None and focus.key != session.last_focus:
            # câu hỏi lại cùng câu (sau khi hỏi ngược, tạm dừng...) thì không mở lại: ảnh vẫn ở ngay phía trên
            session.last_focus = focus.key
            return DetailAttachment(focus.key, focus.crop, label=focus.title, badge=focus.badge,
                                    caption=focus.caption, zoom_label=f"Phóng to {focus.title.lower()}",
                                    marks=focus.marks)
        if not new_branch:
            return None
        key = painting.chat_branches.get(branch)
        d = painting.details.get(key) if key else None
        if not d:
            return None
        return DetailAttachment(d.key, d.chat_crop or d.crop, label=d.title)
