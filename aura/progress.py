"""Hành trình khám phá của người xem: mỗi bức tranh có 4 bước, gom theo các chặng Phục Hưng (trang cá nhân).

    Ngắm tranh      mở trang Tổng quan của tranh            (app._build, route /painting/<id>)
    Soi chi tiết    mở một chi tiết phóng to                 (route /detail/<id>/...)
    Trò chuyện      gửi ít nhất một lời trong chat của tranh (app.save_chats)
    Làm quiz        làm xong quiz của tranh                  (screens/quiz.py)

% của một chặng = số bước đã xong / (4 × số tranh của chặng). Tranh thuộc chặng có khoảng năm (`years` trong
content/explore/periods.json) chứa năm vẽ đầu tiên của tranh ("khoảng 1503–1519" -> 1503).
Các bước đã xong được cất trong trình duyệt (khoá aura.progress, xem AuraApp.mark_progress)."""
from __future__ import annotations

import re
from dataclasses import dataclass, field

from .data import ALL_PAINTINGS, Painting
from .topics import PERIODS, Topic

# (khoá, nhãn, icon)
STEPS: list[tuple[str, str, str]] = [
    ("seen", "Ngắm tranh", "eye"),
    ("detail", "Soi chi tiết", "zoom-in"),
    ("chat", "Trò chuyện", "message-circle"),
    ("quiz", "Làm quiz", "award"),
]
STEP_KEYS = tuple(k for k, _, _ in STEPS)


def first_year(p: Painting) -> int | None:
    m = re.search(r"\d{4}", p.year or "")
    return int(m.group(0)) if m else None


def period_of(p: Painting) -> Topic | None:
    y = first_year(p)
    if y is None:
        return None
    for t in PERIODS:
        if t.years and t.years[0] <= y <= t.years[1]:
            return t
    return None


def steps_done(app, pid: str) -> set[str]:
    """Các bước đã xong của một bức: bản đã cất + những gì suy ra được từ dữ liệu đang có trong phiên."""
    done = set(app.progress.get(pid, ()))
    chat = app.state.chats.get(pid)
    if chat is not None and any(m.role == "user" for m in chat.messages):
        done.add("chat")
    quiz = app.state.quizzes.get(pid)
    if quiz is not None and quiz.phase == "graded":
        done.add("quiz")
    return done & set(STEP_KEYS)


@dataclass
class PaintingProgress:
    painting: Painting
    done: set[str]

    @property
    def ratio(self) -> float:
        return len(self.done) / len(STEPS)


@dataclass
class PeriodProgress:
    period: Topic
    items: list[PaintingProgress] = field(default_factory=list)

    @property
    def steps(self) -> int:
        return sum(len(i.done) for i in self.items)

    @property
    def total(self) -> int:
        return len(self.items) * len(STEPS)

    @property
    def pct(self) -> int:
        return round(100 * self.steps / self.total) if self.total else 0

    @property
    def met(self) -> int:
        """Số tranh đã "gặp" (xong ít nhất một bước)."""
        return sum(1 for i in self.items if i.done)


def summary(app) -> list[PeriodProgress]:
    """Mỗi chặng (theo thứ tự trên trang Khám phá) kèm các tranh đang hiện trong Kho tranh của chặng đó."""
    out = [PeriodProgress(t) for t in PERIODS if t.years]
    by_id = {pp.period.id: pp for pp in out}
    for p in ALL_PAINTINGS:
        t = period_of(p)
        if t is not None and t.id in by_id:
            by_id[t.id].items.append(PaintingProgress(p, steps_done(app, p.id)))
    return out


def overall(periods: list[PeriodProgress]) -> int:
    steps = sum(pp.steps for pp in periods)
    total = sum(pp.total for pp in periods)
    return round(100 * steps / total) if total else 0
