"""Hiện chữ AI viết tới đâu ra tới đó, không đợi viết xong cả câu trả lời.

AI trả về MỘT JSON (vd {"offtopic": "", "answer": "...", ..., "followup": "...?"}), nên chữ đang sinh dở là một
JSON dở dang. Module này đọc dần GIÁ TRỊ của trường lời đáp trong phần JSON đã nhận và gửi cho màn hình.
Câu hỏi gợi mở thì KHÔNG hiện trước: code còn kiểm tra và hay thay nó bằng câu của kịch bản, hiện trước rồi đổi
câu hỏi ngay trước mắt người xem thì rất khó chịu; câu hỏi hiện cùng lượt trả lời chính thức.

    SINK  : hàm màn hình đặt cho lượt đang chờ (adapter đặt trong luồng chạy engine), nhận {"lead": lời đáp}
    watch : tạo hàm on_text cho một lần gọi AI (None khi màn hình không chờ chữ -> gọi AI như cũ, không stream)
    call  : gọi AI, kèm on_text nếu AI đó stream được

Chữ hiện trước chỉ là bản nháp: engine vẫn kiểm tra, làm sạch câu trả lời như cũ, rồi màn hình thay bản nháp bằng
lượt trả lời chính thức (thường trùng gần hết với bản nháp).
"""
from __future__ import annotations

import contextvars
import re
from typing import Callable, Optional

Sink = Callable[[dict], None]
SINK: contextvars.ContextVar[Optional[Sink]] = contextvars.ContextVar("aura_stream_sink", default=None)

# Chữ Trung / Nhật / Hàn: model miễn phí đôi khi chen vào; qa.ask_vi sẽ gọi lại, bản nháp hỏng thì không hiện
_CJK = re.compile("[" + "぀-ヿ㐀-䶿一-鿿가-힯＀-￯" + "]")
_ESC = {'"': '"', "\\": "\\", "/": "/", "b": "", "f": "", "n": " ", "r": " ", "t": " "}


def field(raw: str, key: str) -> Optional[str]:
    """Giá trị (có thể còn dở) của trường chuỗi `key` trong JSON đang sinh dở; None khi chưa tới trường đó."""
    m = re.search(r'"' + re.escape(key) + r'"\s*:\s*"', raw)
    if not m:
        return None
    out, i, n = [], m.end(), len(raw)
    while i < n:
        ch = raw[i]
        if ch == '"':
            break
        if ch != "\\":
            out.append(ch)
            i += 1
            continue
        if i + 1 >= n:                       # dấu "\" cuối cùng: chưa biết là ký tự gì, đợi lần sau
            break
        e = raw[i + 1]
        if e == "u":
            if i + 6 > n:
                break
            try:
                out.append(chr(int(raw[i + 2:i + 6], 16)))
            except ValueError:
                pass
            i += 6
            continue
        out.append(_ESC.get(e, e))
        i += 2
    return re.sub(r"\s+", " ", "".join(out)).lstrip()


def watch(lead: str, gate: Optional[Callable[[str], bool]] = None) -> Optional[Callable[[str], None]]:
    """Hàm on_text cho một lần gọi AI: đọc trường `lead` (lời đáp) rồi gửi cho màn hình.
    gate(raw) = False: chưa (hoặc không) hiện gì, vd lời phản hồi chỉ dùng khi AI coi đây là câu trả lời.
    None khi không có màn hình nào đang chờ chữ."""
    sink = SINK.get()
    if sink is None:
        return None
    last: dict = {}

    def on_text(raw: str) -> None:
        nonlocal last
        if gate is not None and not gate(raw):
            return
        out = {"lead": field(raw, lead) or ""}
        if not out["lead"] or _CJK.search(out["lead"]) or out == last:
            return
        last = out
        try:
            sink(out)
        except Exception:                    # màn hình lỗi không được làm hỏng lượt trả lời
            pass

    return on_text


def call(llm, system: str, user: str, max_tokens: int, on_text: Optional[Callable[[str], None]] = None) -> str:
    """Gọi AI; stream khi có on_text và AI đó stream được (LLM trong llm.py), không thì gọi như cũ."""
    if on_text is not None and getattr(llm, "streams", False):
        return llm(system, user, max_tokens, on_text=on_text)
    return llm(system, user, max_tokens)
