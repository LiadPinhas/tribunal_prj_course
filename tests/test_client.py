"""Verification gate: every call goes through the client and is logged."""

import json

import pytest

from tribunal.client import Completion, FakeBackend, ModelClient, OpenRouterBackend, Request

REQ = Request(agent_id="jon_snow", role="advocate", model="fake/m", system="sys", user="hi")
LOGGED_FIELDS = {"model", "role", "prompt_tokens", "completion_tokens", "cost_usd",
                 "latency_s", "outcome"}


def test_successful_call_is_logged(tmp_path):
    log = tmp_path / "calls.jsonl"
    client = ModelClient(FakeBackend(), log_path=log)
    completion, record = client.call(REQ)
    assert completion is not None and record.outcome == "ok"
    entry = json.loads(log.read_text(encoding="utf-8").splitlines()[0])
    assert LOGGED_FIELDS <= set(entry)
    assert entry["model"] == "fake/m" and entry["role"] == "advocate"
    assert entry["prompt_tokens"] > 0 and entry["completion_tokens"] > 0


def test_failed_call_is_logged_not_raised(tmp_path):
    log = tmp_path / "calls.jsonl"
    client = ModelClient(FakeBackend(scripted={"jon_snow": [TimeoutError("slow")]}), log_path=log)
    completion, record = client.call(REQ)
    assert completion is None
    assert record.outcome == "error" and "TimeoutError" in record.error
    assert json.loads(log.read_text(encoding="utf-8"))["outcome"] == "error"


def test_mark_updates_outcome_and_logs_it(tmp_path):
    log = tmp_path / "calls.jsonl"
    client = ModelClient(FakeBackend(), log_path=log)
    _, record = client.call(REQ)
    client.mark(record, "invalid_format", "missing section")
    lines = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]
    assert [x["outcome"] for x in lines] == ["ok", "invalid_format"]
    assert client.records == [record]  # still one call, not two


def test_openrouter_requires_key(monkeypatch):
    monkeypatch.delenv("OPENROUTER_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match="OPENROUTER_API_KEY"):
        OpenRouterBackend()


def test_openrouter_parses_usage_and_cost(monkeypatch):
    import httpx

    sent = {}

    def fake_post(url, headers, json, timeout):
        sent.update(url=url, headers=headers, body=json)
        return httpx.Response(200, request=httpx.Request("POST", url), json={
            "choices": [{"message": {"content": "## Position\nx"}}],
            "usage": {"prompt_tokens": 100, "completion_tokens": 20, "cost": 0.0012},
        })

    monkeypatch.setattr(httpx, "post", fake_post)
    result = OpenRouterBackend(api_key="test-key").complete(REQ)
    assert result == Completion("## Position\nx", 100, 20, 0.0012)
    assert sent["headers"]["Authorization"] == "Bearer test-key"
    assert sent["body"]["model"] == "fake/m"
    assert [m["role"] for m in sent["body"]["messages"]] == ["system", "user"]


def _responses(monkeypatch, statuses):
    """Make httpx.post return the given status codes in order."""
    import httpx

    queue = list(statuses)

    def fake_post(url, headers, json, timeout):
        status = queue.pop(0)
        body = ({"choices": [{"message": {"content": "ok"}}], "usage": {}}
                if status == 200 else {"error": {"code": status}})
        return httpx.Response(status, request=httpx.Request("POST", url), json=body)

    monkeypatch.setattr(httpx, "post", fake_post)
    return queue


def test_openrouter_waits_and_retries_on_rate_limit(monkeypatch):
    remaining = _responses(monkeypatch, [429, 429, 200])
    waits = []
    backend = OpenRouterBackend(api_key="k", rate_limit_waits_s=(1, 2, 4), sleep=waits.append)
    assert backend.complete(REQ).text == "ok"
    assert waits == [1, 2]  # waited after each 429, longer the second time
    assert remaining == []


def test_openrouter_gives_up_after_last_wait(monkeypatch):
    import httpx

    _responses(monkeypatch, [429, 429, 429])
    waits = []
    backend = OpenRouterBackend(api_key="k", rate_limit_waits_s=(1, 2), sleep=waits.append)
    with pytest.raises(httpx.HTTPStatusError, match="429"):
        backend.complete(REQ)
    assert waits == [1, 2]


def test_openrouter_does_not_retry_other_errors(monkeypatch):
    import httpx

    _responses(monkeypatch, [401])
    waits = []
    backend = OpenRouterBackend(api_key="k", sleep=waits.append)
    with pytest.raises(httpx.HTTPStatusError, match="401"):
        backend.complete(REQ)
    assert waits == []


# The 429 OpenRouter returned on 2026-12-22 when the free tier's daily cap ran out.
DAILY_CAP_BODY = {"error": {
    "message": "Rate limit exceeded: free-models-per-day. Add 10 credits to unlock "
               "1000 free model requests per day",
    "code": 429,
    "metadata": {"headers": {"X-RateLimit-Limit": "50", "X-RateLimit-Remaining": "0",
                             "X-RateLimit-Reset": "1797984000000"},
                 "limit_source": "openrouter_free_tier_daily"},
}}


def test_daily_cap_stops_at_once_without_waiting(monkeypatch):
    """Regression: on 2026-12-22 the client waited and retried against the daily
    cap, spending requests that could not succeed."""
    import httpx

    from tribunal.client import DailyLimitReached

    calls = []

    def fake_post(url, headers, json, timeout):
        calls.append(1)
        return httpx.Response(429, request=httpx.Request("POST", url), json=DAILY_CAP_BODY)

    monkeypatch.setattr(httpx, "post", fake_post)
    waits = []
    backend = OpenRouterBackend(api_key="k", sleep=waits.append)
    with pytest.raises(DailyLimitReached, match="Resets at 2026-12-23 00:00 UTC"):
        backend.complete(REQ)
    assert calls == [1] and waits == []  # one request, no waiting


def test_busy_model_429_still_waits(monkeypatch):
    """A 429 from a busy model (not the daily cap) keeps the wait-and-retry."""
    remaining = _responses(monkeypatch, [429, 200])
    waits = []
    backend = OpenRouterBackend(api_key="k", rate_limit_waits_s=(1, 2), sleep=waits.append)
    assert backend.complete(REQ).text == "ok"
    assert waits == [1] and remaining == []


def test_client_logs_fatal_error_then_reraises(tmp_path):
    from tribunal.client import DailyLimitReached

    log = tmp_path / "calls.jsonl"
    backend = FakeBackend(scripted={"jon_snow": [DailyLimitReached("cap")]})
    client = ModelClient(backend, log_path=log)
    with pytest.raises(DailyLimitReached):
        client.call(REQ)
    entry = json.loads(log.read_text(encoding="utf-8"))
    assert entry["outcome"] == "error" and "DailyLimitReached" in entry["error"]
