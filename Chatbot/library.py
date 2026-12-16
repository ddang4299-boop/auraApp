"""
Thư viện kịch bản: không hard-code tên tranh.

Nguồn kịch bản (theo thứ tự ưu tiên):
  1. content/paintings/<id>/script.json   (mỗi tranh một thư mục; id kịch bản = tên thư mục = id tranh)
     Bỏ qua kịch bản có meta.status = "draft" (đặt AURA_SHOW_DRAFTS=1 để chạy thử bản nháp).
  2. folder scripts/ kiểu cũ (vd Chatbot/scripts/*.json, đã bỏ), nếu còn: chỉ dùng cho tranh chưa có script.json.
Thêm tranh mới = thêm thư mục content/paintings/<id>/ có script.json, không cần sửa code.
Tranh nào lỗi cấu trúc sẽ bị báo lý do chứ không làm sập app.

Hiệu năng (để chạy được ~1000 bức):
- scan() vẫn xem lại thư mục mỗi lần gọi (thêm/sửa tranh lúc app đang chạy vẫn nhận ra), nhưng chỉ stat từng file;
  kết quả đọc meta + validate được nhớ theo (đường dẫn, mtime, size), nên chỉ file mới/đã sửa mới bị đọc lại.
- load() đọc toàn bộ kịch bản của ĐÚNG bức được mở, nhớ tối đa LOAD_CACHE_SIZE kịch bản gần nhất (LRU).
  Dict trả về dùng chung giữa các lần gọi: chỉ đọc, không sửa.
"""
from __future__ import annotations

import json
import os
import re
import threading
import time
import unicodedata
from collections import OrderedDict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional, Union

DYNAMIC_RULES = {
    "return_current_branch", "open_unexplored_branch_list", "cross_branch_questions",
    "pending_stage3_branch", "q1_1_by_emotion", "branch_by_detail_in_free_input",
    "revisit_branch_of_selected_detail", "explore_new_detail_or_3c",
}
REQUIRED_TOP = ("meta", "ai_behavior", "context_database", "stages")
ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = Path(os.getenv("AURA_CONTENT_DIR") or ROOT / "content" / "paintings")
SHOW_DRAFTS = os.getenv("AURA_SHOW_DRAFTS") == "1"
NOT_SCRIPTS = {"painting.json", "brief.json", "brief.llm.json", "sources.json", "qa_report.json", "crawl_log.json",
               "team_script.json", "team_import.json", "feedback.json"}   # 3 file sau: nguồn của tools/import_team_script.py
EXIT_Q = "Q2.F"  # câu hỏi chuyển Stage 2 -> 3, mọi kịch bản phải có
LOAD_CACHE_SIZE = 10
# Trong cùng một PaintingLibrary, kết quả scan() được dùng lại tối đa SCAN_TTL giây nếu thư mục content/paintings
# không đổi (thêm/xoá/đổi tên thư mục tranh làm đổi mtime của nó -> quét lại ngay). Sửa một script.json lúc app
# đang chạy: nhận ra sau tối đa SCAN_TTL giây. 0 = luôn stat lại mọi file như trước.
SCAN_TTL = float(os.getenv("AURA_SCAN_TTL") or 2.0)

# Bộ nhớ đệm dùng chung cho mọi PaintingLibrary trong tiến trình (Hub, QA, công cụ...).
_LOCK = threading.Lock()
_INFO_CACHE: dict[str, tuple[tuple[int, int], "PaintingInfo"]] = {}   # đường dẫn -> ((mtime_ns, size), info)
_LOAD_CACHE: "OrderedDict[tuple[str, int, int], dict]" = OrderedDict()  # (đường dẫn, mtime_ns, size) -> kịch bản


def _stamp(p: Path) -> Optional[tuple[int, int]]:
    try:
        st = p.stat()
    except OSError:
        return None
    return st.st_mtime_ns, st.st_size


def painting_settings(script_path: Union[str, Path]) -> dict:
    """Cấu hình chatbot RIÊNG của một bức: mục "chatbot" trong painting.json nằm cạnh script.json.
    Không có file / không có mục -> {} (engine tự suy ra từ chủ đề các mục tư liệu). Xem docs/CONTENT.md.
    Để ở painting.json chứ không ở script.json: sửa cấu hình không đổi kịch bản, nên không làm mất các cuộc
    trò chuyện người dùng đã lưu."""
    pj = Path(script_path).parent / "painting.json"
    try:
        d = json.loads(pj.read_text(encoding="utf-8")).get("chatbot") or {}
    except (OSError, ValueError, AttributeError):
        return {}
    if not isinstance(d, dict):
        return {}
    # chỉ nhận danh sách chữ (viết nhầm "sfumato" thay vì ["sfumato"] thì bỏ qua, tools/check_content.py sẽ báo)
    return {k: [x for x in v if isinstance(x, str) and x.strip()] for k, v in d.items() if isinstance(v, list)}


def norm(s: str) -> str:
    """'Đêm đầy sao' -> 'demdaysao'; 'Mona_Lisa' -> 'monalisa' (để khớp tên không phân biệt dấu/hoa thường)."""
    s = unicodedata.normalize("NFKD", s.replace("đ", "d").replace("Đ", "D"))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", s.lower())


@dataclass
class PaintingInfo:
    id: str                      # tên file (không đuôi)
    path: Path
    title: str = ""
    artist: str = ""
    ok: bool = False
    errors: list = field(default_factory=list)    # lỗi nặng: không chạy được
    warnings: list = field(default_factory=list)  # nghi ngờ: nên rà lại
    status: str = "approved"                      # meta.status của kịch bản (draft = chưa duyệt)

    def brief(self) -> dict:
        return {"id": self.id, "title": self.title, "artist": self.artist}


def _all_nodes(data: dict) -> tuple[dict, dict]:
    qs, bs = {}, {}
    for sid, st in data.get("stages", {}).items():
        for qid, q in st.get("questions", {}).items():
            qs[qid] = q
        for qid, q in st.get("exit_revisit", {}).get("questions", {}).items():
            qs[qid] = q
        for bid, b in st.get("branches", {}).items():
            bs[bid] = b
            for qid, q in b.get("questions", {}).items():
                qs[qid] = q
    return qs, bs


def validate_script(data: dict) -> tuple[list, list]:
    errors, warns = [], []
    for k in REQUIRED_TOP:
        if k not in data:
            errors.append(f"Thiếu khóa gốc '{k}'")
    if errors:
        return errors, warns
    stages = data["stages"]
    for sid in ("STAGE_1", "STAGE_2", "STAGE_3", "STAGE_4"):
        if sid not in stages:
            errors.append(f"Thiếu {sid}")
    if errors:
        return errors, warns
    qs, bs = _all_nodes(data)
    ctx = set(data["context_database"].get("items", {}))
    entry = data["meta"].get("entry_point", {}).get("id")
    if entry not in qs:
        errors.append(f"meta.entry_point trỏ tới câu không tồn tại: {entry}")
    if EXIT_Q not in qs:
        errors.append(f"Thiếu câu {EXIT_Q}")
    if "cross_branch_questions" not in stages["STAGE_2"]:
        errors.append("STAGE_2 thiếu cross_branch_questions")
    if not data["ai_behavior"].get("free_input_keyword_routing"):
        warns.append("Thiếu ai_behavior.free_input_keyword_routing (nhập tự do khó định tuyến)")
    for bid, b in bs.items():
        if b.get("entry_question") not in qs:
            errors.append(f"{bid}.entry_question không tồn tại: {b.get('entry_question')}")

    def check(nav, where):
        if not isinstance(nav, dict):
            return
        t, i = nav.get("type"), nav.get("id")
        if t == "question" and i not in qs:
            warns.append(f"{where}: next -> câu không tồn tại '{i}'")
        elif t == "branch" and i not in bs:
            warns.append(f"{where}: next -> nhánh không tồn tại '{i}'")
        elif t == "stage" and i not in stages:
            warns.append(f"{where}: next -> stage không tồn tại '{i}'")
        elif t == "dynamic" and nav.get("rule") not in DYNAMIC_RULES:
            warns.append(f"{where}: dynamic rule lạ '{nav.get('rule')}'")

    for qid, q in qs.items():
        check(q.get("default_next"), qid)
        check(q.get("alternative_next"), qid)
        for c in q.get("conditional_next", []) or []:
            check(c.get("next"), qid)
        for r in q.get("routing_rules", []) or []:
            check(r.get("next"), qid)
        for o in q.get("options", []) or []:
            check(o.get("next"), f"{qid}.{o.get('id')}")
            for c in o.get("context", []) or []:
                if c not in ctx:
                    warns.append(f"{qid}.{o.get('id')}: mã context '{c}' không có trong context_database")
        for c in (q.get("context_trigger") or {}).get("context", []):
            if c not in ctx:
                warns.append(f"{qid}: context_trigger '{c}' không có trong context_database")
    return errors, warns


class PaintingLibrary:
    ENV = "CHATBOT_SCRIPTS_DIR"

    def __init__(self, scripts_dir: Union[str, Path, None] = None, content_dir: Union[str, Path, None] = None,
                 catalog=None):
        """scripts_dir: chỉ định MỘT folder (vd khi kiểm thử một file) -> chỉ quét folder đó, kể cả bản nháp.
        catalog: aura.catalog.CATALOG của app. Nếu là catalog.db thì danh sách kịch bản + nội dung lấy từ đó (đã kiểm tra
        lúc build, không phải đọc/validate từng file); bản đọc thư mục thì quét như cũ. Công cụ (QA, check_content...)
        không truyền catalog nên luôn đọc thẳng file."""
        self.explicit = Path(scripts_dir) if scripts_dir else None
        self.content = Path(content_dir) if content_dir else CONTENT_DIR
        self.dir = self.find_dir(scripts_dir)
        self.catalog = catalog if (catalog is not None and not scripts_dir) else None
        self._cat_infos: Optional[list[PaintingInfo]] = None

    @classmethod
    def find_dir(cls, explicit=None) -> Optional[Path]:
        """Folder scripts/ kiểu cũ (nếu còn). Không có cũng không sao: kịch bản nằm trong content/paintings/."""
        here = Path(__file__).parent
        cwd = Path.cwd()
        cands = [explicit, os.getenv(cls.ENV)]
        for base in (here, cwd, cwd / "Chatbot", here.parent):
            cands += [Path(base) / "scripts", Path(base) / "Scripts"]
        for c in cands:
            if c and Path(c).is_dir() and any(Path(c).glob("*.json")):
                return Path(c)
        return None

    @classmethod
    def _info(cls, p: Path, pid: str, stamp: Optional[tuple[int, int]] = None) -> PaintingInfo:
        """Meta + kết quả validate của một file kịch bản; đọc lại chỉ khi file đổi (mtime/size)."""
        stamp = stamp or _stamp(p)
        key = str(p)
        if stamp is not None:
            with _LOCK:
                hit = _INFO_CACHE.get(key)
            if hit and hit[0] == stamp and hit[1].id == pid:
                return hit[1]
        info = cls._read_info(p, pid)
        if stamp is not None:
            with _LOCK:
                _INFO_CACHE[key] = (stamp, info)
        return info

    @staticmethod
    def _read_info(p: Path, pid: str) -> PaintingInfo:
        info = PaintingInfo(id=pid, path=p, title=pid)
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
            meta = data.get("meta", {}) if isinstance(data, dict) else {}
            info.title = meta.get("target_artwork") or pid
            info.artist = meta.get("artist", "")
            info.status = meta.get("status", "approved")
            info.errors, info.warnings = validate_script(data)
        except (OSError, json.JSONDecodeError) as e:
            info.errors = [f"Không đọc được file: {e}"]
        info.ok = not info.errors
        return info

    @staticmethod
    def _id_of(p: Path) -> str:
        return p.parent.name if p.name == "script.json" else p.stem

    def _content_scripts(self) -> list[tuple[Path, tuple[int, int]]]:
        """(content/<id>/script.json, (mtime_ns, size)) theo thứ tự như sorted(glob("*/script.json")); một lượt
        scandir + một stat mỗi thư mục, không đọc nội dung file."""
        out = []
        try:
            entries = list(os.scandir(self.content))
        except OSError:
            return out
        for e in entries:
            try:
                if not e.is_dir():
                    continue
            except OSError:
                continue
            p = Path(e.path) / "script.json"
            st = _stamp(p)
            if st is not None:
                out.append((p, st))
        out.sort(key=lambda x: x[0])
        return out

    def scan(self) -> list[PaintingInfo]:
        """Xem lại thư mục mỗi lần gọi (chỉ stat, rẻ) nên thêm/sửa thư mục tranh lúc app đang chạy vẫn nhận ra;
        chỉ file mới hoặc đã đổi (mtime/size) mới bị đọc và validate lại."""
        if self.explicit:                                  # quét đúng một folder (kiểm thử)
            files = [p for p in sorted(self.explicit.glob("*.json"))
                     if not p.name.lower().endswith(".hints.json") and p.name not in NOT_SCRIPTS]
            return [self._info(p, self._id_of(p)) for p in files]
        now, dir_stamp = time.monotonic(), _stamp(self.content)
        last = getattr(self, "_last_scan", None)
        if SCAN_TTL > 0 and last and last[1] == dir_stamp and now - last[0] < SCAN_TTL:
            return list(last[2])
        out = self._scan_all()
        self._last_scan = (time.monotonic(), dir_stamp, out)   # tính từ lúc quét XONG
        return list(out)

    def _catalog_infos(self) -> Optional[list[PaintingInfo]]:
        """PaintingInfo của các kịch bản theo catalog.db (cố định trong cả phiên chạy), hoặc None nếu không có catalog."""
        if self.catalog is None:
            return None
        if self._cat_infos is None:
            rows = self.catalog.script_rows()
            if rows is None:
                self.catalog = None
                return None
            infos = [PaintingInfo(id=r.id, path=self.content / r.id / "script.json", title=r.title, artist=r.artist,
                                  ok=r.ok, errors=list(r.errors), status=r.status) for r in rows]
            infos.sort(key=lambda i: i.path)                  # cùng thứ tự với khi quét thư mục
            self._cat_infos = infos
        return self._cat_infos

    def _scan_all(self) -> list[PaintingInfo]:
        out, seen = [], set()
        cat = self._catalog_infos()
        if cat is not None:
            for info in cat:
                if info.status == "draft" and not SHOW_DRAFTS:
                    continue
                out.append(info)
                seen |= {_norm_id(info), _norm_title(info)}
        elif self.content.is_dir():
            for p, st in self._content_scripts():
                info = self._info(p, p.parent.name, st)
                if info.status == "draft" and not SHOW_DRAFTS:
                    continue
                out.append(info)
                seen |= {_norm_id(info), _norm_title(info)}
        if self.dir:
            for p in sorted(self.dir.glob("*.json")):
                if p.name.lower().endswith(".hints.json"):
                    continue
                info = self._info(p, p.stem)
                if _norm_id(info) in seen or _norm_title(info) in seen:
                    continue                               # tranh đã có script.json trong content/: bản mới thắng
                out.append(info)
        return out

    def resolve(self, key: Union[str, Path]) -> PaintingInfo:
        """key: id (tên file), tên tranh ('Mona Lisa', 'mona lisa'), hoặc đường dẫn file json.
        Thứ tự ưu tiên như cũ: khớp đúng id/tên (bức đứng trước thắng), rồi khớp một phần."""
        if isinstance(key, Path) or str(key).lower().endswith(".json"):
            p = Path(key)
            infos = self.scan()
            hit = self._path_index(infos, resolved=False).get(p)       # đúng đường dẫn thư viện đã đưa ra (Engine)
            if hit is None:
                hit = self._path_index(infos).get(p.resolve())
            if hit is not None:
                return hit
            raise FileNotFoundError(f"Không thấy file {p}")
        k = norm(str(key))
        infos = self.scan()
        hit = self._exact_index(infos).get(k)
        if hit is not None:
            return hit
        for i in infos:  # khớp một phần
            if k and (k in _norm_id(i) or k in _norm_title(i)):
                return i
        raise KeyError(f"Không có tranh '{key}'. Hiện có: {[i.id for i in infos]}")

    def _path_index(self, infos: list[PaintingInfo], resolved: bool = True) -> dict:
        """đường dẫn (tuyệt đối nếu resolved) -> bức ĐẦU TIÊN có file đó; dựng lại chỉ khi kết quả scan() đổi."""
        sig = tuple(map(id, infos))
        attr = "_pidx" if resolved else "_pidx_raw"
        cached = getattr(self, attr, None)
        if cached and cached[0] == sig:
            return cached[1]
        idx: dict = {}
        for i in infos:
            idx.setdefault(i.path.resolve() if resolved else i.path, i)
        setattr(self, attr, (sig, idx))
        return idx

    def _exact_index(self, infos: list[PaintingInfo]) -> dict:
        """norm(id)/norm(tên) -> bức ĐẦU TIÊN khớp; dựng lại chỉ khi danh sách kết quả scan() đổi."""
        sig = tuple(map(id, infos))
        cached = getattr(self, "_idx", None)
        if cached and cached[0] == sig:
            return cached[1]
        idx: dict = {}
        for i in infos:
            idx.setdefault(_norm_id(i), i)
            idx.setdefault(_norm_title(i), i)
        self._idx = (sig, idx)
        return idx

    def load(self, key) -> tuple[dict, PaintingInfo]:
        """Đọc toàn bộ kịch bản của một bức. Nhớ LOAD_CACHE_SIZE kịch bản gần nhất theo (đường dẫn, mtime, size):
        file sửa xong thì lần sau đọc lại. Dict trả về dùng chung: chỉ đọc, không sửa."""
        info = self.resolve(key)
        if not info.ok:
            raise ValueError(f"Kịch bản '{info.id}' lỗi: " + "; ".join(info.errors))
        if self._cat_infos is not None and info.path.parent.parent == self.content:
            data = self.catalog.get_script(info.id)          # catalog đã nhớ đệm (LRU) bên trong
            if data is not None:
                return data, info
        st = _stamp(info.path)
        ck = (str(info.path), *st) if st else None
        if ck:
            with _LOCK:
                data = _LOAD_CACHE.get(ck)
                if data is not None:
                    _LOAD_CACHE.move_to_end(ck)
                    return data, info
        data = json.loads(info.path.read_text(encoding="utf-8"))
        if ck:
            with _LOCK:
                for old in [c for c in _LOAD_CACHE if c[0] == ck[0]]:   # bản cũ của cùng file
                    del _LOAD_CACHE[old]
                _LOAD_CACHE[ck] = data
                while len(_LOAD_CACHE) > LOAD_CACHE_SIZE:
                    _LOAD_CACHE.popitem(last=False)
        return data, info


def _norm_id(i: PaintingInfo) -> str:
    v = i.__dict__.get("_nid")
    if v is None:
        v = i.__dict__["_nid"] = norm(i.id)
    return v


def _norm_title(i: PaintingInfo) -> str:
    v = i.__dict__.get("_ntitle")
    if v is None:
        v = i.__dict__["_ntitle"] = norm(i.title)
    return v
