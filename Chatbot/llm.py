"""
Adapter LLM. Engine chỉ cần 1 hàm: llm(system, user, max_tokens) -> str
Stream: llm(system, user, max_tokens, on_text=f) gọi f(chữ đã nhận tới lúc này) mỗi khi AI viết thêm, để màn hình
hiện câu trả lời tới đâu ra tới đó (xem stream.py). Kết quả trả về vẫn là toàn bộ chữ, như khi không stream.
Chọn nhà cung cấp bằng .env:  LLM_PROVIDER = gemini | groq | openrouter | anthropic | claude-cli
make_llm() trả None nếu thiếu key -> Engine tự chạy chế độ keyword offline.
"""
from __future__ import annotations

import importlib.util
import os
import re
import threading
import time
from typing import Callable, Optional

try:  # tuỳ chọn: pip install python-dotenv
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

LLMFn = Callable[[str, str, int], str]
OnText = Optional[Callable[[str], None]]
TIMEOUT = float(os.getenv("LLM_TIMEOUT", "30"))   # giây; quá hạn thì báo lỗi (để chuyển provider dự phòng), không treo


def _need(module: str, pip_name: str) -> None:
    """Kiểm tra thư viện CÓ cài không mà KHÔNG nạp nó (nạp thật để dành tới lần gọi đầu tiên)."""
    try:
        found = importlib.util.find_spec(module) is not None
    except (ImportError, ValueError):
        found = False
    if not found:
        raise ImportError(f"thiếu thư viện (pip install {pip_name})")


class _LazyClient:
    """Client của nhà cung cấp AI được tạo ở lần gọi ĐẦU TIÊN, không phải lúc dựng chuỗi LLM.
    Mỗi thư viện (openai, google-genai) tốn khoảng 20 MB RAM khi nạp; nhà cung cấp dự phòng (vd Gemini)
    thường cả ngày không cần tới, nên không nạp thì máy chủ nhẹ hẳn."""
    _client = None
    _lock: threading.Lock

    def _make_client(self):
        raise NotImplementedError

    @property
    def client(self):
        if self._client is None:
            with self._lock:
                if self._client is None:
                    self._client = self._make_client()
        return self._client


def _is_timeout(e: Exception) -> bool:
    return "timeout" in (type(e).__name__ + str(e)).lower() or "timed out" in str(e).lower()


def _is_bad_config(e: Exception) -> bool:
    """Lỗi 400 = model không nhận kiểu cấu hình này (vd thinking_budget) -> đáng thử kiểu khác.
    Các lỗi còn lại (429 hết lượt, 503/504 quá tải, mạng, timeout) thử kiểu khác cũng vô ích."""
    s = str(e)
    return "400" in s or "INVALID_ARGUMENT" in s


class CircuitBreaker:
    """Bọc 1 LLM. Khi nó vừa quá tải / hết lượt / quá giờ thì "nghỉ" một lúc:
    trong lúc nghỉ, mọi lần gọi báo lỗi NGAY (0 giây) để engine dùng chế độ từ khoá offline,
    thay vì lượt nào người dùng cũng phải chờ hết LLM_TIMEOUT rồi mới được trả lời."""

    streams = True

    def __init__(self, llm, cooldown: float = 30.0):
        self.llm, self.cooldown = llm, cooldown
        self.label = getattr(llm, "label", type(llm).__name__)
        self.until = 0.0                      # thời điểm hết nghỉ

    def __call__(self, system: str, user: str, max_tokens: int = 450, on_text: OnText = None) -> str:
        wait = self.until - time.time()
        if wait > 0:
            raise RuntimeError(f"{self.label} đang tạm nghỉ {wait:.0f}s sau lỗi quá tải")
        try:
            if on_text is not None and getattr(self.llm, "streams", False):
                return self.llm(system, user, max_tokens, on_text=on_text)
            return self.llm(system, user, max_tokens)
        except Exception as e:
            if not _is_bad_config(e):
                pause = self._pause_for(e)
                self.until = time.time() + pause
                how_long = f"{pause / 3600:.1f} giờ" if pause >= 3600 else f"{pause:.0f}s"
                print(f"[llm] {self.label} lỗi ({str(e)[:60]}...) -> tạm dùng offline {how_long}")
            raise

    def _pause_for(self, e: Exception) -> float:
        s = str(e)
        # Key sai / hết tín dụng: thử lại sau vài giây cũng vô ích -> nghỉ 1 giờ (đỡ tốn thời gian mỗi lượt)
        if re.search(r"\b40[13]\b|invalid api key|incorrect api key|insufficient_quota|no credits|"
                     r"api_key client option|could not resolve authentication|credit balance", s, re.I):
            return 3600.0
        # Claude Code: hết hạn mức của gói Pro trong khung giờ hiện tại / chưa đăng nhập
        if re.search(r"usage limit|limit reached|not logged in|please run /login|invalid api key", s, re.I):
            return 1800.0
        # 429: Google báo phải chờ bao lâu (hết lượt/phút: vài chục giây; hết lượt/ngày: nhiều giờ)
        m = re.search(r"retryDelay'?\"?:\s*'?\"?(\d+)", s)
        if m:
            return float(m.group(1))
        # 429 của Groq: "Please try again in 4.11s" / "in 7m12.5s" / "in 450ms" -> nghỉ đúng chừng đó
        m = re.search(r"try again in ([\d.hms]+)", s)
        if m:
            unit = {"ms": 0.001, "h": 3600.0, "m": 60.0, "s": 1.0}
            wait = sum(float(n) * unit[u] for n, u in re.findall(r"([\d.]+)(ms|h|m|s)", m.group(1)))
            if wait > 0:
                return max(2.0, wait + 1.0)
        return self.cooldown


class GeminiLLM(_LazyClient):
    """Google AI Studio (free tier). pip install google-genai"""
    streams = True

    def __init__(self, model: str, api_key: str, temperature: float = 0.2):
        _need("google.genai", "google-genai")
        self._key, self._lock = api_key, threading.Lock()
        self.model, self.temperature = model, temperature
        self.label = f"gemini/{model}"
        self._variant = 0          # nhớ kiểu cấu hình đã chạy được, lần sau dùng luôn

    def _make_client(self):
        from google import genai
        from google.genai import types
        try:
            # Google không nhận thời hạn dưới 10 giây (báo lỗi 400 "Minimum allowed deadline is 10s")
            return genai.Client(api_key=self._key,
                                http_options=types.HttpOptions(timeout=int(max(TIMEOUT, 10) * 1000)))
        except Exception:  # SDK cũ không có http_options
            return genai.Client(api_key=self._key)

    def __call__(self, system: str, user: str, max_tokens: int = 450, on_text: OnText = None) -> str:
        from google.genai import types
        base = dict(system_instruction=system, temperature=self.temperature,
                    max_output_tokens=max_tokens + 1500)   # model "suy nghĩ" tính vào hạn mức: luôn chừa chỗ dư
        if "JSON" in system:       # prompt định tuyến: bắt model trả JSON chuẩn -> khỏi phải gọi lại vì lỗi đọc
            base["response_mime_type"] = "application/json"
        variants = (  # giảm thinking nếu được; SDK/model không hỗ trợ kiểu nào thì thử kiểu kế
            lambda: dict(base, thinking_config=types.ThinkingConfig(thinking_budget=0)),
            lambda: dict(base, thinking_config=types.ThinkingConfig(thinking_level="low")),
            lambda: dict(base),
        )
        last = None
        for i in range(self._variant, len(variants)):
            try:
                cfg = types.GenerateContentConfig(**variants[i]())
                if on_text is None:
                    text = self.client.models.generate_content(model=self.model, contents=user, config=cfg).text
                else:
                    text = ""
                    for chunk in self.client.models.generate_content_stream(model=self.model, contents=user,
                                                                            config=cfg):
                        piece = chunk.text or ""
                        if piece:
                            text += piece
                            on_text(text)
                if (text or "").strip():
                    self._variant = i
                    return text
                last = RuntimeError("Gemini trả về chuỗi rỗng (hết token suy nghĩ hoặc bị bộ lọc chặn)")
            except Exception as e:
                last = e
                if not _is_bad_config(e):   # quá tải / hết lượt / quá giờ: báo lỗi ngay, không thử tiếp
                    break
        raise last


class OpenAICompatLLM(_LazyClient):
    """Groq / OpenRouter / bất kỳ API tương thích OpenAI. pip install openai"""
    streams = True

    def __init__(self, model: str, api_key: str, base_url: str, temperature: float = 0.2):
        _need("openai", "openai")
        self._key, self._base_url, self._lock = api_key, base_url, threading.Lock()
        self.model, self.temperature = model, temperature
        self.label = f"{base_url.split('//')[1].split('/')[0]}/{model}"

    def _make_client(self):
        from openai import OpenAI
        # max_retries=0: hết lượt (429) thì báo lỗi NGAY để chuyển sang model dự phòng, thay vì thư viện
        # tự ngồi chờ 10-20 giây rồi thử lại trong khi người dùng nhìn màn hình đứng.
        return OpenAI(api_key=self._key, base_url=self._base_url, timeout=TIMEOUT, max_retries=0)

    def __call__(self, system: str, user: str, max_tokens: int = 450, on_text: OnText = None) -> str:
        msgs = [{"role": "system", "content": system}, {"role": "user", "content": user}]
        reasoning = any(k in self.model.lower() for k in ("gpt-oss", "qwen3", "deepseek-r1"))
        tries = [dict(max_tokens=max_tokens + 1500, extra_body={"reasoning_effort": "low"})] if reasoning else []
        tries.append(dict(max_tokens=max_tokens + (1500 if reasoning else 0)))
        last = None
        for kw in tries:
            try:
                if on_text is None:
                    r = self.client.chat.completions.create(model=self.model, temperature=self.temperature,
                                                            messages=msgs, **kw)
                    out = r.choices[0].message.content or ""
                else:
                    out = self._stream(msgs, kw, on_text)
                if out.strip():
                    return out
                last = RuntimeError("Model trả về chuỗi rỗng")
            except Exception as e:
                last = e
                if not _is_bad_config(e):
                    break
        raise last

    def _stream(self, msgs: list, kw: dict, on_text) -> str:
        """Nhận câu trả lời từng mẩu; phần "suy nghĩ" của model (delta.reasoning) không tính vào chữ trả về."""
        out = ""
        for chunk in self.client.chat.completions.create(model=self.model, temperature=self.temperature,
                                                         messages=msgs, stream=True, **kw):
            piece = (chunk.choices[0].delta.content or "") if chunk.choices else ""
            if piece:
                out += piece
                on_text(out)
        return out


class AnthropicLLM(_LazyClient):
    """Claude (Anthropic API, trả phí theo token). pip install anthropic
    CHỈ dùng khi chạy trên máy (xem _build_all: trên Render bị bỏ qua).
    Đăng nhập: `ant auth login` (tài khoản Claude Console) hoặc đặt ANTHROPIC_API_KEY trong .env.
    - Không gửi temperature: các model Claude hiện tại từ chối tham số này (lỗi 400).
    - Model luôn "suy nghĩ" trước khi trả lời; effort thấp (ANTHROPIC_EFFORT, mặc định "low") cho câu trả lời
      chat ngắn đỡ chậm, đỡ tốn. Phần suy nghĩ tính vào max_tokens nên chừa thêm chỗ.
    - Bị bộ lọc an toàn từ chối (stop_reason "refusal"): máy chủ Anthropic tự chạy lại bằng model dự phòng
      (fallbacks="default"); vẫn từ chối thì báo lỗi để chuỗi LLM chuyển sang nhà cung cấp kế tiếp."""

    streams = True

    def __init__(self, model: str, api_key: Optional[str] = None):
        _need("anthropic", "anthropic")
        self._key, self._lock = api_key, threading.Lock()
        self.model = model
        self.effort = os.getenv("ANTHROPIC_EFFORT", "low")
        self.label = f"anthropic/{model}"

    def _make_client(self):
        import anthropic
        # api_key=None: SDK tự tìm thông tin đăng nhập (ANTHROPIC_API_KEY, hoặc hồ sơ của `ant auth login`).
        # Model suy nghĩ nên chậm hơn Groq: không dùng LLM_TIMEOUT ngắn (vd 5 giây) của các nhà cung cấp miễn phí.
        return anthropic.Anthropic(api_key=self._key, timeout=max(TIMEOUT, 30.0), max_retries=1)

    def __call__(self, system: str, user: str, max_tokens: int = 450, on_text: OnText = None) -> str:
        params = dict(
            model=self.model,
            max_tokens=max_tokens + 4000,                 # chừa chỗ cho phần suy nghĩ
            output_config={"effort": self.effort},
            system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
            messages=[{"role": "user", "content": user}],
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
        )
        if on_text is None:
            r = self.client.beta.messages.create(**params)
        else:
            # Stream: bị từ chối giữa chừng thì model dự phòng viết tiếp ngay trên luồng này (chữ đã nhận vẫn giữ)
            with self.client.beta.messages.stream(**params) as s:
                text = ""
                for piece in s.text_stream:
                    text += piece
                    on_text(text)
                r = s.get_final_message()
        if r.stop_reason == "refusal":
            raise RuntimeError(f"Claude từ chối trả lời ({getattr(r.stop_details, 'category', None)})")
        out = "".join(b.text for b in r.content if b.type == "text")
        if not out.strip():
            raise RuntimeError(f"Claude trả về chuỗi rỗng (stop_reason={r.stop_reason})")
        return out


class ClaudeCodeLLM:
    """Claude qua Claude Code trên máy (lệnh `claude -p`), dùng gói Claude Pro / Max đang đăng nhập trong Claude
    Code: không cần API key, không tính tiền API, nhưng trừ vào hạn mức sử dụng của gói.
    CHỈ để thử trên máy của chính người dùng (xem _build_all: trên máy chủ bị bỏ qua).
    - Tắt hết công cụ và máy chủ MCP, không lưu phiên: Claude chỉ đọc lời dặn + câu hỏi rồi trả lời.
    - Câu hỏi đi qua stdin, chạy thẳng claude.exe (không qua claude.cmd) để ký tự đặc biệt không bị cmd làm hỏng.
    - Bỏ ANTHROPIC_API_KEY khỏi môi trường của lệnh con: nếu không, Claude Code dùng key đó (tính tiền API)
      thay vì gói Pro."""

    streams = True

    def __init__(self, model: str):
        self.exe = self._find()
        if not self.exe:
            raise ValueError("không thấy lệnh `claude` (Claude Code) trên máy")
        self.model = model
        self.effort = os.getenv("CLAUDE_CLI_EFFORT", "low")
        self.label = f"claude-code/{model}"

    @staticmethod
    def _find() -> Optional[str]:
        import shutil
        path = os.getenv("CLAUDE_CLI_PATH") or shutil.which("claude")
        if path and path.lower().endswith((".cmd", ".ps1")) or (path and os.path.exists(path + ".cmd")):
            # bản cài bằng npm trên Windows: claude.cmd chỉ gọi tiếp claude.exe nằm trong node_modules
            base = os.path.dirname(path)
            exe = os.path.join(base, "node_modules", "@anthropic-ai", "claude-code", "bin", "claude.exe")
            if os.path.exists(exe):
                return exe
        return path

    def __call__(self, system: str, user: str, max_tokens: int = 450, on_text: OnText = None) -> str:
        import json
        import subprocess
        env = {k: v for k, v in os.environ.items()
               if not k.startswith(("CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT", "ANTHROPIC_API_KEY",
                                    "ANTHROPIC_AUTH_TOKEN"))}
        cmd = [self.exe, "-p", "--model", self.model, "--effort", self.effort, "--system-prompt", system,
               "--tools", "", "--strict-mcp-config", "--no-session-persistence"]
        kw = dict(text=True, encoding="utf-8", env=env, cwd=os.path.expanduser("~"),
                  creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))   # Windows: không bật cửa sổ đen
        if on_text is None:
            r = subprocess.run(cmd + ["--output-format", "json"], input=user, capture_output=True,
                               timeout=max(TIMEOUT, 60.0), **kw)
            code, err = r.returncode, r.stderr
            try:
                data = json.loads(r.stdout)
            except ValueError:
                raise RuntimeError(f"Claude Code lỗi (mã {code}): {(err or r.stdout).strip()[:200]}")
        else:
            code, err, data = self._stream(cmd, user, kw, on_text)
        out = str(data.get("result") or "")
        if data.get("is_error") or code != 0:
            raise RuntimeError(f"Claude Code lỗi: {out[:200] or data.get('subtype')}")
        if not out.strip():
            raise RuntimeError("Claude Code trả về chuỗi rỗng")
        return out

    @staticmethod
    def _stream(cmd: list, user: str, kw: dict, on_text) -> tuple:
        """Chạy `claude -p` kiểu stream-json: mỗi dòng là một sự kiện; chữ mới nằm trong text_delta,
        dòng cuối (type "result") giống hệt kết quả của kiểu json. Trả về (mã thoát, stderr, dòng result)."""
        import json
        import subprocess
        p = subprocess.Popen(cmd + ["--output-format", "stream-json", "--include-partial-messages", "--verbose"],
                             stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kw)
        err: list = []
        drain = threading.Thread(target=lambda: err.append(p.stderr.read()), daemon=True)
        drain.start()
        timer = threading.Timer(max(TIMEOUT, 60.0), p.kill)          # quá giờ: dừng hẳn, báo lỗi như kiểu json
        timer.start()
        text, data, lines = "", None, []
        try:
            p.stdin.write(user)
            p.stdin.close()
            for line in p.stdout:
                try:
                    ev = json.loads(line)
                except ValueError:
                    lines.append(line)
                    continue
                if ev.get("type") == "result":
                    data = ev
                    continue
                d = (ev.get("event") or {}).get("delta") or {} if ev.get("type") == "stream_event" else {}
                if d.get("type") == "text_delta" and d.get("text"):
                    text += d["text"]
                    on_text(text)
            code = p.wait()
        finally:
            timer.cancel()
            if p.poll() is None:
                p.kill()
        drain.join(1)
        if data is None:
            msg = ((err[0] if err else "") or "".join(lines)).strip()[:200] or "quá giờ hoặc không có kết quả"
            raise RuntimeError(f"Claude Code lỗi (mã {code}): {msg}")
        return code, (err[0] if err else ""), data


# provider -> (biến env chứa key, model mặc định, base_url nếu dùng OpenAI-compat)
PROVIDERS = {
    "gemini":     ("GEMINI_API_KEY",     "gemini-3.8-flash",            None),
    "groq":       ("GROQ_API_KEY",       "openai/gpt-oss-120b",         "https://api.groq.com/openai/v1"),
    # model miễn phí của OpenRouter có đuôi ":free" (~50 lượt/ngày nếu tài khoản chưa nạp tiền)
    "openrouter": ("OPENROUTER_API_KEY", "google/gemma-4-31b-it:free",  "https://openrouter.ai/api/v1"),
    # OpenAI tính phí theo lượt (cần nạp tín dụng ở platform.openai.com); gpt-4.1-mini nhanh, rẻ
    "openai":     ("OPENAI_API_KEY",     "gpt-4.1-mini",                "https://api.openai.com/v1"),
    # Claude: chỉ dùng khi chạy trên máy (trên Render bị bỏ qua, xem _build_all)
    "anthropic":  ("ANTHROPIC_API_KEY",  "claude-opus-5-5",             None),
    # Claude qua Claude Code trên máy (gói Pro/Max đang đăng nhập, không cần key). Model: sonnet | opus | haiku
    "claude-cli": (None,                 "sonnet",                      None),
}
# Tên biến khác mà người dùng hay đặt cho cùng một key
KEY_ALIASES = {"OPENAI_API_KEY": ["CHAT_GPT_KEY", "CHATGPT_API_KEY"]}


class FallbackLLM:
    """Gọi lần lượt các LLM; cái trước lỗi (hết quota, rate limit, mạng...) thì thử cái sau."""

    streams = True

    def __init__(self, chain: list):
        self.chain = chain

    def __call__(self, system: str, user: str, max_tokens: int = 450, on_text: OnText = None) -> str:
        errors = []
        for llm in self.chain:
            try:
                # provider sau viết lại từ đầu: on_text nhận chữ của nó từ đầu, màn hình thay bản nháp cũ
                if on_text is not None and getattr(llm, "streams", False):
                    return llm(system, user, max_tokens, on_text=on_text)
                return llm(system, user, max_tokens)
            except Exception as e:  # thử provider kế tiếp, nhưng nhớ lại lỗi để báo
                errors.append(f"[{getattr(llm, 'label', type(llm).__name__)}] {str(e)[:300]}")
        raise RuntimeError("Tất cả LLM đều lỗi:\n  " + "\n  ".join(errors))


def _keys(key_env: str) -> list:
    """Mọi key của một provider: KEY, KEY_2, KEY_3... (và tên thay thế trong KEY_ALIASES).
    Mỗi tài khoản Groq / Google có hạn mức riêng, nên thêm key của tài khoản khác = thêm sức chịu tải."""
    found = []
    for name in [key_env] + KEY_ALIASES.get(key_env, []):
        for suffix in [""] + [f"_{i}" for i in range(2, 10)]:
            v = (os.getenv(name + suffix) or "").strip()
            if v and v not in found:
                found.append(v)
    return found


def _build_all(provider: str) -> list:
    """provider = "groq" (model mặc định / <PROVIDER>_MODEL) hoặc "groq:openai/gpt-oss-20b" (chỉ rõ model).
    Trả về 1 LLM cho mỗi key của provider đó (theo thứ tự KEY, KEY_2, ...)."""
    provider, _, pinned = provider.strip().partition(":")
    provider = provider.lower()
    if provider not in PROVIDERS:
        raise ValueError(f"Provider không hợp lệ: {provider}. Chọn: {list(PROVIDERS)}")
    key_env, default_model, base_url = PROVIDERS[provider]
    model = pinned.strip() or os.getenv(f"{provider.upper().replace('-', '_')}_MODEL") or default_model
    if not model:
        raise ValueError(f"{provider} cần đặt {provider.upper()}_MODEL trong .env (vd model có đuôi ':free').")
    if provider == "claude-cli":
        if os.getenv("RENDER") or os.getenv("AURA_SERVER"):
            raise ValueError("Claude Code chỉ dùng khi chạy trên máy, bỏ qua trên máy chủ")
        return [ClaudeCodeLLM(model)]
    keys = _keys(key_env)
    if provider == "anthropic":
        # Claude chỉ để chạy trên máy: máy chủ (Render đặt biến RENDER) không bao giờ dùng, kể cả khi lỡ có key.
        if os.getenv("RENDER") or os.getenv("AURA_SERVER"):
            raise ValueError("Claude chỉ dùng khi chạy trên máy, bỏ qua trên máy chủ")
        # Không có key trong .env: dùng đăng nhập của `ant auth login` nếu máy đã đăng nhập; chưa thì bỏ qua
        # Claude luôn (không để câu hỏi đầu tiên phải chờ SDK dò thông tin đăng nhập rồi mới báo lỗi)
        signed_in = [os.path.join(os.path.expanduser("~"), ".config", "anthropic", "credentials"),
                     os.path.join(os.getenv("APPDATA") or "", "Anthropic", "credentials")]   # Windows
        if not keys and (os.getenv("ANTHROPIC_AUTH_TOKEN") or os.getenv("ANTHROPIC_PROFILE")
                         or any(os.path.isdir(p) for p in signed_in)):
            keys = [None]
    out = []
    for i, key in enumerate(keys, 1):
        if provider == "gemini":
            m = GeminiLLM(model, key)
        elif provider == "anthropic":
            m = AnthropicLLM(model, key)
        else:
            m = OpenAICompatLLM(model, key, base_url)
        if i > 1:
            m.label += f" (key {i})"
        out.append(m)
    return out


def _build(provider: str) -> Optional[LLMFn]:
    """Như _build_all nhưng chỉ lấy key đầu tiên (dùng cho chẩn đoán)."""
    ms = _build_all(provider)
    return ms[0] if ms else None


def make_llm() -> Optional[LLMFn]:
    """LLM_PROVIDER = provider chính, LLM_FALLBACK = các provider dự phòng, cách nhau dấu phẩy
    (vd "groq:openai/gpt-oss-20b,gemini"). Có thể để trống. Provider có nhiều key (GROQ_API_KEY, GROQ_API_KEY_2...)
    thì thử lần lượt từng key trước khi sang provider kế.
    Provider nào thiếu key thì bị bỏ qua; không còn cái nào -> None (engine chạy keyword offline)."""
    names = [os.getenv("LLM_PROVIDER", "gemini")] + os.getenv("LLM_FALLBACK", "").split(",")
    chain = []
    for n in names:
        if not n.strip():
            continue
        try:
            ms = _build_all(n)
        except (ImportError, ValueError) as e:   # thiếu thư viện / cấu hình sai: bỏ qua provider này
            print(f"[llm] Bỏ qua provider '{n}': {e}")
            continue
        chain += [CircuitBreaker(m) for m in ms]
    if not chain:
        return None
    return chain[0] if len(chain) == 1 else FallbackLLM(chain)


def _diagnose() -> None:
    """python -m Chatbot.llm : thử từng provider có key, in lỗi thật và danh sách model dùng được."""
    found = False
    for name, (key_env, default_model, base_url) in PROVIDERS.items():
        if not key_env or not os.getenv(key_env):
            continue
        found = True
        model = os.getenv(f"{name.upper()}_MODEL") or default_model
        print(f"\n=== {name}  (model đang dùng: {model or 'CHƯA ĐẶT'}) ===", flush=True)
        print(f"  đang gọi thử (tối đa {TIMEOUT:.0f}s)...", flush=True)
        t0 = time.time()
        try:
            llm = _build(name)
            print("  trả lời:", repr(llm("Trả lời đúng 1 từ.", "Chào bạn", 20).strip()[:60]),
                  f"-> OK ({time.time() - t0:.1f}s)", flush=True)
        except Exception as e:
            print(f"  LỖI sau {time.time() - t0:.1f}s:", str(e)[:400], flush=True)
        try:  # liệt kê model tài khoản này dùng được
            if name == "gemini":
                from google import genai
                client = genai.Client(api_key=os.getenv(key_env))   # phải giữ biến, nếu không client bị đóng khi đang duyệt
                ms = [m.name.replace("models/", "") for m in client.models.list()
                      if "generateContent" in (getattr(m, "supported_actions", None) or ["generateContent"])]
            elif name == "anthropic":
                continue
            else:
                from openai import OpenAI
                ms = [m.id for m in OpenAI(api_key=os.getenv(key_env), base_url=base_url).models.list().data]
            print(f"  model dùng được ({len(ms)}):", ", ".join(sorted(ms)[:40]))
            print(f"  -> chọn 1 tên rồi đặt {name.upper()}_MODEL=<tên> trong .env")
        except Exception as e:
            print("  không liệt kê được model:", str(e)[:200])
    if not found:
        print("Chưa có key nào trong .env (GEMINI_API_KEY / GROQ_API_KEY ...).")


if __name__ == "__main__":
    _diagnose()