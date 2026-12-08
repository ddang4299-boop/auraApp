"""
Hub: cửa vào duy nhất cho app. Tự quét kịch bản trong content/paintings/, chọn tranh theo id/tên, giữ cache Engine.

    hub = Hub(llm=make_llm())
    hub.paintings()                      # [{"id","title","artist"}, ...]  (chỉ tranh hợp lệ)
    r = hub.start("mona_lisa")           # id, tên có/không dấu đều được
    r = hub.step(r["state"], "mình thấy nụ cười buồn")   # state tự nhớ đang ở tranh nào
"""
from __future__ import annotations

from collections import OrderedDict
from typing import Optional, Union

from .engine import Engine
from .library import LOAD_CACHE_SIZE, PaintingLibrary
from .llm import LLMFn


class Hub:
    def __init__(self, llm: Optional[LLMFn] = None, scripts_dir=None, library: Optional[PaintingLibrary] = None):
        """library: thư viện kịch bản dựng sẵn (app truyền bản đọc từ catalog.db); mặc định quét thư mục."""
        self.llm = llm
        self.lib = library or PaintingLibrary(scripts_dir)
        # Engine của LOAD_CACHE_SIZE bức mở gần nhất (mỗi Engine ~2,6 MB RAM): không giữ cả kho khi có ~1000 bức
        self._cache: OrderedDict = OrderedDict()

    def paintings(self) -> list:
        return [i.brief() for i in self.lib.scan() if i.ok]

    def problems(self) -> list:
        """Kịch bản bị loại (lỗi nặng) hoặc có cảnh báo, để team sửa json."""
        return [{"id": i.id, "ok": i.ok, "errors": i.errors, "warnings": i.warnings}
                for i in self.lib.scan() if i.errors or i.warnings]

    def engine(self, key: Union[str, None]) -> Engine:
        info = self.lib.resolve(key)
        hints = info.path.with_suffix(".hints.json")
        try:
            stamp = (info.path.stat().st_mtime, hints.stat().st_mtime if hints.exists() else 0)
        except OSError:                                           # thư mục tranh vừa bị xoá lúc app đang chạy
            stamp = (0, 0)
        hit = self._cache.get(info.id)
        if hit and hit[0] == stamp:
            self._cache.move_to_end(info.id)
            return hit[1]
        eng = Engine(info.path, llm=self.llm, library=self.lib)  # json sửa/thêm hints -> tự nạp lại
        self._cache[info.id] = (stamp, eng)
        self._cache.move_to_end(info.id)
        while len(self._cache) > LOAD_CACHE_SIZE:
            self._cache.popitem(last=False)
        return eng

    def start(self, key: str) -> dict:
        return self.engine(key).start()

    def step(self, state: dict, user_input) -> dict:
        return self.engine(state["painting_id"]).step(state, user_input)

    def ask(self, state: dict, text: str) -> dict:
        return self.engine(state["painting_id"]).ask(state, text)
