"""Hành trình khám phá: nhận ra ý muốn tạm dừng / tiếp tục, và đánh giá ngầm theo 5 tiêu chí.

Dùng chung cho Engine kịch bản (engine.py) và engine chung của tranh chưa có kịch bản (generic.py).

ĐÁNH GIÁ NGẦM: mỗi engine tự đếm "điểm hành động" của người xem cho từng tiêu chí (đã nhìn kỹ chi tiết nào,
đã tự diễn giải cảm xúc bao nhiêu lần...), rồi gọi `report()` để đổi thành phần trăm, cấp độ và lời nhận xét.
Không có câu trả lời đúng/sai nào bị chấm: chỉ đo người xem đã ĐI QUA những gì trong hành trình. Kết quả chỉ hiện
khi người xem tạm dừng (bảng tổng kết) hoặc khi kết thúc, không hiện như điểm số trong lúc trò chuyện.
"""
from __future__ import annotations

import re

# (khoá, nhãn, icon trong assets/icons)
CRITERIA = [
    ("visual_observation", "Quan sát chi tiết", "eye"),
    ("emotional_perception", "Cảm nhận cá nhân", "sparkles"),
    ("technique_understanding", "Kỹ thuật & Bút pháp", "award"),
    ("context_history", "Bối cảnh & Lịch sử", "book-open"),
    ("critical_reflection", "Tư duy đa chiều", "compass"),
]
# mức tiếp cận tổng quan (%) -> cấp độ cảm thụ
LEVELS = [(75, "Thấu cảm trọn vẹn"), (50, "Khám phá sắc sảo"), (25, "Đang cảm thụ sâu dần"), (0, "Khởi đầu ấn tượng")]

# Ý muốn TẠM DỪNG / kết thúc, nói theo kiểu đời thường. Cố ý không bắt chữ đứng một mình dễ nhầm với câu trả lời
# về tranh: "dừng lại" (vd "ánh mắt mình dừng lại ở nụ cười"), "thôi" trống không, "không" (trả lời câu có/không).
EXIT_RE = re.compile(
    r"tạm (nghỉ|dừng|ngưng|ngừng)|nghỉ (đã|chút|một chút|tí|xíu|thôi|nhé|nha)|"
    r"cho (mình|tôi|em|tớ) (dừng|ngừng|nghỉ|thoát|kết thúc)|"
    r"để (khi|lúc|hôm|bữa|dịp|lần) khác|để (sau|mai)( nhé| nha| đi| đã|\s*$)|"
    r"(mình|tôi|em|tớ|tui|đang) bận|bận (rồi|quá|lắm|việc|mất rồi)|"
    r"thôi (nhé|nha|nhá|đủ rồi|không (nói|xem|làm|học) nữa|dừng|nghỉ|mình (nghỉ|dừng|đi))|"
    r"(dừng|ngừng) (ở đây|tại đây|nhé|nha|thôi|đã|lại (nhé|nha|đi|thôi|ở đây|đã))|"
    r"(muốn|cho|xin) (dừng|ngừng|kết thúc|thoát|nghỉ)|kết thúc (nhé|nha|thôi|ở đây|đi|luôn|tại đây)|"
    r"\bthoát (ra|nhé|nha|thôi|đây)|"
    r"(mai|hôm khác|lần sau|bữa khác) (mình |tôi |em )?(nói|làm|xem|học|tiếp|quay lại)|hẹn (lần|hôm|khi|bữa) |"
    r"hết giờ|không muốn (tiếp|nói nữa|trả lời nữa|làm nữa|xem nữa)|tạm biệt|\bbye\b|bai bai|"
    r"(mình|tôi|em|tớ) (xin )?(dừng|nghỉ) (đây|nhé|nha|thôi|đã|ở đây)|"
    r"(mình|tôi|em|tớ) (đi|đi ngủ|đi làm|đi học|đi ăn) (đây|đã|nhé|nha)|"
    r"^\s*(thoát|dừng|nghỉ|kết thúc|stop|exit|quit)\s*[.!]*\s*$",
    re.I)
# Ý muốn TIẾP TỤC sau khi tạm dừng (bấm "Tiếp tục hoàn thành" hoặc gõ "tiếp đi", "ok tiếp"...)
CONTINUE_RE = re.compile(r"^\s*(ok|oke|okay|ừ|ừm|vâng|dạ|được|có)?\s*[,.]?\s*(tiếp tục|tiếp đi|tiếp nhé|tiếp nha|"
                         r"làm tiếp|nói tiếp|xem tiếp|học tiếp|tiếp thôi|tiếp|quay lại|mình quay lại rồi|"
                         r"sẵn sàng|bắt đầu lại từ chỗ)", re.I)

RESUME_CHIP = "Tiếp tục hoàn thành"
REST_CHIP = "Tạm nghỉ & Lưu lại"
RESUME_QUESTION = "Bạn có muốn tiếp tục để hoàn thành nốt hành trình khám phá này không?"
PAUSE_LEAD = ("Mình tạm dừng ở đây nhé. Đây là chặng đường bạn đã đi cùng bức tranh, "
              "mọi điều bạn chia sẻ vẫn được giữ nguyên.")
PAUSE_AGAIN = "Mình vẫn giữ nguyên chỗ bạn đang dừng. Bạn nghỉ bao lâu cũng được."
RESUME_LEAD = "Mình cùng tiếp tục từ đúng chỗ bạn dừng nhé."


def wants_exit(text: str) -> bool:
    return bool(EXIT_RE.search((text or "").lower()))


def wants_continue(text: str) -> bool:
    t = (text or "").strip()
    return t == RESUME_CHIP or (len(t) <= 40 and bool(CONTINUE_RE.search(t.lower())) and not wants_exit(t))


def depth_of(text: str) -> int:
    """Độ sâu của một câu gõ tự do khi không có AI chấm: 3 liên hệ bản thân, 2 tự diễn giải có lý do,
    1 mô tả ngắn, 0 chưa nói gì."""
    t = (text or "").lower()
    if re.search(r"(mình|tôi|em|tớ).*(từng|nhớ|đời|gia đình|giống mình|của mình)", t):
        return 3
    if re.search(r"\b(vì|nên|giống|gợi|khiến|làm mình|làm tôi|như thể|có lẽ)\b", t):
        return 2
    return 1 if len(t.split()) >= 3 else 0


def report(points: dict, full: dict, notes: dict) -> dict:
    """points/full: điểm hành động đã có / điểm đủ cho mỗi tiêu chí; notes: lời nhận xét cho từng tiêu chí.
    Trả về dict JSON được: {"overall": %, "level": "...", "criteria": [{key, label, icon, pct, note}]}."""
    rows = []
    for key, label, icon in CRITERIA:
        f = max(1e-6, float(full.get(key) or 1))
        pct = int(round(100 * min(1.0, max(0.0, float(points.get(key) or 0)) / f)))
        rows.append({"key": key, "label": label, "icon": icon, "pct": pct, "note": notes.get(key, "")})
    overall = int(round(sum(r["pct"] for r in rows) / len(rows)))
    level = next(name for floor, name in LEVELS if overall >= floor)
    return {"overall": overall, "level": level, "criteria": rows}


def sentence(parts: list, fallback: str) -> str:
    """Ghép các ý nhận xét thành một câu (viết hoa chữ đầu, chấm cuối); không có ý nào thì dùng fallback."""
    parts = [p for p in parts if p]
    if not parts:
        return fallback
    s = "; ".join(parts)
    return s[:1].upper() + s[1:] + "."


def join_vi(items: list, limit: int = 3) -> str:
    """'a, b và c' (tối đa limit mục, còn lại ghi 'và n điều khác')."""
    items = [str(x).strip() for x in items if str(x).strip()]
    if not items:
        return ""
    if len(items) > limit:
        return ", ".join(items[:limit]) + f" và {len(items) - limit} điều khác"
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " và " + items[-1]
