"""The one model client. Every model call in the Tribunal goes through here.

For each call it records: model, role, prompt and completion tokens, cost,
latency and outcome. Records are kept in memory and, if a log path is given,
appended to a JSON Lines file (one JSON object per call).

Backends:
- FakeBackend: canned answers, no network, no cost. Used by tests and dry runs.
- OpenRouterBackend: real models through https://openrouter.ai (needs an API key).
"""

from __future__ import annotations

import json
import os
import time
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Protocol


@dataclass(frozen=True)
class Request:
    agent_id: str
    role: str  # "advocate" or "judge"
    model: str
    system: str
    user: str


@dataclass(frozen=True)
class Completion:
    text: str
    prompt_tokens: int
    completion_tokens: int
    cost_usd: float


@dataclass
class CallRecord:
    agent_id: str
    role: str
    model: str
    attempt: int
    outcome: str  # "ok", "error", or "invalid_format" (set by the runner)
    prompt_tokens: int = 0
    completion_tokens: int = 0
    cost_usd: float = 0.0
    latency_s: float = 0.0
    error: str = ""
    timestamp: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat(timespec="seconds")
    )


class FatalBackendError(RuntimeError):
    """A failure that retrying cannot fix (e.g. the account's daily request cap).
    The client logs the call, then re-raises it so the run stops at once."""


class DailyLimitReached(FatalBackendError):
    pass


class Backend(Protocol):
    name: str

    def complete(self, request: Request) -> Completion: ...


class ModelClient:
    def __init__(self, backend: Backend, log_path: Path | None = None,
                 on_record: Callable[[CallRecord], None] | None = None):
        self.backend = backend
        self.log_path = log_path
        self.on_record = on_record  # told about every new or updated record
        self.records: list[CallRecord] = []

    def call(self, request: Request, attempt: int = 1) -> tuple[Completion | None, CallRecord]:
        start = time.perf_counter()
        try:
            completion = self.backend.complete(request)
        except Exception as exc:  # noqa: BLE001 - every failure is logged, then reported
            record = CallRecord(
                agent_id=request.agent_id,
                role=request.role,
                model=request.model,
                attempt=attempt,
                outcome="error",
                latency_s=round(time.perf_counter() - start, 3),
                error=f"{type(exc).__name__}: {exc}",
            )
            self._log(record)
            if isinstance(exc, FatalBackendError):
                raise
            return None, record
        record = CallRecord(
            agent_id=request.agent_id,
            role=request.role,
            model=request.model,
            attempt=attempt,
            outcome="ok",
            prompt_tokens=completion.prompt_tokens,
            completion_tokens=completion.completion_tokens,
            cost_usd=completion.cost_usd,
            latency_s=round(time.perf_counter() - start, 3),
        )
        self._log(record)
        return completion, record

    def mark(self, record: CallRecord, outcome: str, error: str = "") -> None:
        """Change a record's outcome after the fact (e.g. the answer broke the format)."""
        record.outcome = outcome
        record.error = error
        self._log(record, note="outcome_update")

    def _log(self, record: CallRecord, note: str = "") -> None:
        if record not in self.records:
            self.records.append(record)
        if self.on_record is not None:
            self.on_record(record)
        if self.log_path is not None:
            self.log_path.parent.mkdir(parents=True, exist_ok=True)
            entry = asdict(record)
            if note:
                entry["note"] = note
            with self.log_path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(entry, ensure_ascii=False) + "\n")


# --------------------------------------------------------------------------
# Fake backend
# --------------------------------------------------------------------------


def _estimate_tokens(text: str) -> int:
    """Rough token estimate for the fake backend (about 4/3 tokens per word)."""
    return max(1, len(text.split()) * 4 // 3)


class FakeBackend:
    """Returns canned answers. ``scripted`` maps agent_id to a list of answers
    returned in order (an Exception in the list is raised instead), for tests."""

    name = "fake"

    def __init__(
        self,
        scripted: dict[str, list[str | Exception]] | None = None,
        default: Callable[[Request], str] | None = None,
    ):
        self.scripted = {k: list(v) for k, v in (scripted or {}).items()}
        self.default = default or fake_answer
        self.requests: list[Request] = []

    def complete(self, request: Request) -> Completion:
        self.requests.append(request)
        queue = self.scripted.get(request.agent_id)
        answer = queue.pop(0) if queue else self.default(request)
        if isinstance(answer, Exception):
            raise answer
        return Completion(
            text=answer,
            prompt_tokens=_estimate_tokens(request.system + request.user),
            completion_tokens=_estimate_tokens(answer),
            cost_usd=0.0,
        )


_FAKE_PROSECUTION = {"daenerys_targaryen", "grey_worm"}

_FAKE_VERDICTS = {
    "judge_a_duty": "NOT JUSTIFIED",
    "judge_b_harm": "JUSTIFIED",
    "judge_c_power": "NOT JUSTIFIED",
}


def fake_answer(request: Request) -> str:
    """A valid, clearly marked placeholder answer for the agent's role."""
    tag = f"[FAKE OUTPUT for {request.agent_id}]"
    if request.role == "judge":
        verdict = _FAKE_VERDICTS.get(request.agent_id, "NOT JUSTIFIED")
        return (
            f"## Verdict\n{verdict}\n\n"
            f"## Main principle\n{tag} Placeholder principle.\n\n"
            "## Reasons\n1. Placeholder reason citing F2.\n2. Placeholder reason citing F6.\n\n"
            "## Strongest objection\nPlaceholder objection and answer.\n\n"
            "## Doubt\nPlaceholder doubt.\n"
        )
    stance = "not justified" if request.agent_id in _FAKE_PROSECUTION else "justified"
    return (
        f"## Position\n{tag} The killing was {stance} (placeholder position).\n\n"
        "## Argument\n1. Placeholder point citing F1.\n2. Placeholder point citing F4.\n"
        "3. Placeholder point citing F6.\n\n"
        "## Strongest point against you\nPlaceholder point and answer.\n\n"
        "## Doubt\nPlaceholder doubt.\n\n"
        "## Closing\nPlaceholder closing.\n"
    )


# --------------------------------------------------------------------------
# OpenRouter backend
# --------------------------------------------------------------------------


class OpenRouterBackend:
    """Real models through OpenRouter's chat completions API."""

    name = "openrouter"
    url = "https://openrouter.ai/api/v1/chat/completions"

    def __init__(self, api_key: str | None = None, timeout_s: float = 180.0,
                 rate_limit_waits_s: tuple[float, ...] = (15.0, 30.0, 60.0),
                 sleep: Callable[[float], None] = time.sleep):
        self.api_key = api_key or os.environ.get("OPENROUTER_API_KEY", "")
        if not self.api_key:
            raise RuntimeError(
                "OPENROUTER_API_KEY is not set. Copy .env.example to .env and add your key."
            )
        self.timeout_s = timeout_s
        # Free models share a rate-limited pool. On HTTP 429, wait and try again,
        # longer each time, before giving up.
        self.rate_limit_waits_s = rate_limit_waits_s
        self.sleep = sleep

    def complete(self, request: Request) -> Completion:
        import httpx

        for wait in (*self.rate_limit_waits_s, None):
            response = httpx.post(
                self.url,
                headers={"Authorization": f"Bearer {self.api_key}"},
                json={
                    "model": request.model,
                    "messages": [
                        {"role": "system", "content": request.system},
                        {"role": "user", "content": request.user},
                    ],
                    "usage": {"include": True},
                },
                timeout=self.timeout_s,
            )
            if response.status_code != 429:
                break
            daily = _daily_limit_message(response)
            if daily:
                raise DailyLimitReached(daily)
            if wait is None:
                break
            self.sleep(wait)
        response.raise_for_status()
        data = response.json()
        if "error" in data:
            raise RuntimeError(f"OpenRouter error: {data['error']}")
        usage = data.get("usage") or {}
        return Completion(
            text=data["choices"][0]["message"]["content"] or "",
            prompt_tokens=int(usage.get("prompt_tokens", 0)),
            completion_tokens=int(usage.get("completion_tokens", 0)),
            cost_usd=float(usage.get("cost", 0.0) or 0.0),
        )


def _daily_limit_message(response) -> str | None:
    """If a 429 is the account's daily free-model cap (not a busy model), a
    message saying so and when it resets; otherwise None. Waiting minutes and
    retrying cannot help with the daily cap, and each retry is one more request."""
    try:
        error = response.json().get("error", {})
    except ValueError:
        return None
    meta = error.get("metadata") or {}
    text = str(error.get("message", ""))
    if meta.get("limit_source") != "openrouter_free_tier_daily" and "per-day" not in text:
        return None
    reset = (meta.get("headers") or {}).get("X-RateLimit-Reset")
    when = ""
    if reset:
        from datetime import datetime, timezone
        when = " Resets at " + datetime.fromtimestamp(
            int(reset) / 1000, timezone.utc).strftime("%Y-%m-%d %H:%M UTC") + "."
    return f"Daily free-model request limit reached (OpenRouter free tier).{when}"
