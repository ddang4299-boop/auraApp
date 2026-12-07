"""Tô nổi thông tin quan trọng trong đoạn văn: tên riêng (đỏ rượu, đậm), năm / thế kỷ / con số (đậm), tên tác
phẩm trong ngoặc kép (nghiêng). Không tô màu nền.

Không cần đánh dấu tay trong dữ liệu: tiếng Việt chỉ viết hoa tên riêng ở giữa câu, nên mọi cụm viết hoa
không đứng đầu câu đều là tên người, địa danh, tác phẩm (Botticelli, Florence, Phục Hưng, Uffizi…).
Ai muốn nhấn mạnh thêm thì bọc chữ trong **…** (dấu ** không hiện ra).

Dùng:  rich(text, 14)            → ft.Text đã tô nổi (thay cho T(text, 14))
       set_rich(txt, text)       → đổi chữ của một ft.Text có sẵn (vd sau khi gõ xong)
       plain(text)               → bỏ dấu ** (để hiện dần chữ khi đang "gõ")
"""
from __future__ import annotations

import re

import flet as ft

from .theme import INK, INTER_BY_WEIGHT, SANS_LINE_HEIGHT

NAME_INK = "#5E2430"          # tên riêng: đỏ rượu đậm (tương phản ~10:1 trên nền kem)
# năm / con số / **nhấn mạnh**: chỉ in đậm, chữ giữ màu gốc. Trước đây có nền vàng như bút dạ quang (#F0DDB4);
# đã bỏ theo yêu cầu (rối mắt). Muốn tô nền lại thì đặt một mã màu vào đây.
MARK_BG = None
TITLE_INK = "#5E2430"         # tên tác phẩm trong ngoặc kép: nghiêng

# Tên quen thuộc: tô nổi cả khi đứng đầu câu (giữa câu thì cụm viết hoa nào cũng được tô).
KNOWN = {
    "Botticelli", "Leonardo", "Michelangelo", "Raphael", "Titian", "Giorgione", "Masaccio", "Piero",
    "Holbein", "Sandro", "Hans", "Pieter", "Jan", "Rogier", "Lucas", "Bruegel", "Eyck", "Mantegna", "Bellini", "Giotto", "Dürer", "Vasari", "Pliny", "Apelles",
    "Medici", "Lorenzo", "Venus", "Zephyr", "Mona", "Florence", "Venice", "Rome", "Milan", "Uffizi",
    "Louvre", "Vatican", "Sistine", "Dresden", "London", "Paris", "Bruges", "Antwerp", "Kitô", "Chúa",
    "Đức", "Hy", "La", "Phục", "Tân", "Thánh", "Gioan", "Giuse", "Maria",
}
PARTICLES = {"da", "di", "de", "de'", "del", "della", "delle", "dello", "degli", "dei", "van", "von", "der",
             "den", "y", "d'", "of", "the"}

_UPPER = "".join(chr(c) for c in range(0x41, 0x1EFA) if chr(c).isupper() and chr(c).isalpha())
_CAP = rf"(?<![\w'’])[{re.escape(_UPPER)}][\w'’\-]*"
_NAME_RE = rf"{_CAP}(?:\s+(?:(?:{'|'.join(re.escape(p) for p in PARTICLES)})\s+)?{_CAP})*"
TOKEN_RE = re.compile(
    r"(?P<bold>\*\*(?P<bold_in>.+?)\*\*)"
    r"|(?P<title>(?:(?<=^)|(?<=[\s(]))[“‘'\"](?P<title_in>[^“”‘’'\"\n]{2,70})[”’'\"](?=[\s.,;:!?)]|$))"
    r"|(?P<year>\b(?:thế kỷ|TK)\s+(?:\d{1,2}|[XVI]{1,5})\b"
    r"|\b1\d{3}(?:\s?[–\-]\s?\d{2,4})?\b|\b\d+(?:[.,]\d+)?\s?(?:cm|mét|m)\b)"
    rf"|(?P<name>Phục\s+hưng|{_NAME_RE})"
)
_SENTENCE_START = re.compile(r"(?:^|[.!?:…\n]\s*[“‘\"'(]?\s*)$")


def plain(text: str) -> str:
    return text.replace("**", "")


def _style(size, weight, color, lh, *, italic=False, bg=None, family=None) -> ft.TextStyle:
    if lh is None:
        lh = SANS_LINE_HEIGHT.get(int(size), 1.5)
    if family is None:
        family = "InterItalic" if italic else INTER_BY_WEIGHT.get(weight, "Inter")
    return ft.TextStyle(size=size, color=color, font_family=family, height=lh, letter_spacing=0, bgcolor=bg)


def spans(text: str, size: float = 14, weight: int = 400, color: str = INK,
          lh: float | None = None) -> list[ft.TextSpan]:
    """Cắt đoạn văn thành các mẩu, mẩu quan trọng có kiểu chữ riêng."""
    base = _style(size, weight, color, lh)
    strong = max(weight, 600)
    out: list[ft.TextSpan] = []
    pos = 0

    def add(t: str, style: ft.TextStyle) -> None:
        if t:
            out.append(ft.TextSpan(t, style=style))

    for m in TOKEN_RE.finditer(text):
        kind = next(k for k in ("bold", "title", "year", "name") if m.group(k))
        s = m.group(0)
        if kind == "name" and _SENTENCE_START.search(text[:m.start()]):
            words = s.split()
            if words[0].strip("'’") not in KNOWN:
                # chữ đầu câu viết hoa chỉ vì đứng đầu câu: bỏ qua nó, tô phần tên phía sau (nếu có)
                rest = s[len(words[0]):].lstrip()
                rest_words = rest.split()
                while rest_words and rest_words[0] in PARTICLES:
                    rest_words.pop(0)
                if not rest_words:
                    continue
                first = m.start() + s.index(rest_words[0], len(words[0]))
                add(text[pos:first], base)
                add(text[first:m.end()], _style(size, strong, NAME_INK, lh))
                pos = m.end()
                continue
        add(text[pos:m.start()], base)
        if kind == "bold":
            add(m.group("bold_in"), _style(size, strong, color, lh, bg=MARK_BG))
        elif kind == "title":
            add(s, _style(size, weight, TITLE_INK, lh, italic=True))
        elif kind == "year":
            add(s, _style(size, strong, color, lh, bg=MARK_BG))
        else:
            add(s, _style(size, strong, NAME_INK, lh))
        pos = m.end()
    add(text[pos:], base)
    return out


def rich(text: str, size: float = 14, weight: int = 400, color: str = INK, *, lh: float | None = None,
         **kw) -> ft.Text:
    """Như T(text, size, weight, color) nhưng tô nổi thông tin quan trọng."""
    return ft.Text("", style=_style(size, weight, color, lh), spans=spans(text, size, weight, color, lh), **kw)


def set_rich(txt: ft.Text, text: str, size: float = 14, weight: int = 400, color: str = INK,
             lh: float | None = None) -> None:
    txt.value = ""
    txt.spans = spans(text, size, weight, color, lh)
