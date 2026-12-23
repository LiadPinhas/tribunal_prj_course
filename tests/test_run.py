"""Verification gates for a full run: order, isolation, retries, outputs, budget."""

import json

import pytest

from tribunal.client import FakeBackend, ModelClient, Request, fake_answer
from tribunal.config import load_profile
from tribunal.prompts import ADVOCATE_IDS, JUDGE_IDS
from tribunal.run import CASE_PATH, RunFailed, execute, judge_input, run_tribunal

CHARGE = CASE_PATH.read_text(encoding="utf-8")
PROFILE = load_profile("fake")


def run_with(backend):
    client = ModelClient(backend)
    arguments, rulings = run_tribunal(PROFILE, client, CHARGE)
    return client, arguments, rulings


def test_order_is_four_advocates_then_three_judges():
    backend = FakeBackend()
    run_with(backend)
    assert [r.agent_id for r in backend.requests] == list(ADVOCATE_IDS + JUDGE_IDS)


def test_advocates_receive_only_the_charge_sheet():
    backend = FakeBackend()
    run_with(backend)
    advocate_inputs = {r.user for r in backend.requests if r.role == "advocate"}
    assert len(advocate_inputs) == 1  # all four got the identical input
    (text,) = advocate_inputs
    assert CHARGE in text
    assert "## Position" not in text.replace(CHARGE, "")  # no other argument leaked in


def test_each_judge_receives_charge_sheet_and_all_four_arguments():
    backend = FakeBackend()
    _, arguments, _ = run_with(backend)
    for req in backend.requests:
        if req.role == "judge":
            assert CHARGE.strip() in req.user
            for a in arguments:
                assert f"## {a.prompt.name}" in req.user


def test_no_judge_sees_another_judges_ruling():
    backend = FakeBackend()
    _, _, rulings = run_with(backend)
    judge_requests = [r for r in backend.requests if r.role == "judge"]
    for req in judge_requests:
        for ruling in rulings:
            assert ruling.text not in req.user
            assert ruling.text not in req.system
            assert "[FAKE OUTPUT for judge_" not in req.user


def test_isolation_guard_fires_if_a_ruling_leaks(monkeypatch):
    """If a bug ever put a ruling into a judge's input, the run must stop."""
    import tribunal.run as run_module

    leaked = fake_answer(Request("judge_a_duty", "judge", "m", "", "")).strip()

    def leaky_input(charge, arguments):
        return judge_input(charge, arguments) + "\n" + leaked

    monkeypatch.setattr(run_module, "judge_input", leaky_input)
    with pytest.raises(RunFailed, match="would see judge_a_duty"):
        run_with(FakeBackend())


def test_bad_format_is_retried_once_then_accepted():
    backend = FakeBackend(scripted={"grey_worm": ["no headings at all"]})
    client, arguments, _ = run_with(backend)
    grey = [r for r in client.records if r.agent_id == "grey_worm"]
    assert [r.outcome for r in grey] == ["invalid_format", "ok"]
    retry = [r for r in backend.requests if r.agent_id == "grey_worm"][1]
    assert "did not follow the output format" in retry.user
    assert next(a for a in arguments if a.prompt.id == "grey_worm").attempts == 2


def test_run_fails_when_format_stays_broken():
    backend = FakeBackend(scripted={"judge_b_harm": ["## Verdict\nMAYBE", "## Verdict\nMAYBE"]})
    with pytest.raises(RunFailed, match="judge_b_harm failed after 2 attempts"):
        run_with(backend)


def test_call_error_is_retried():
    backend = FakeBackend(scripted={"jon_snow": [ConnectionError("network down")]})
    client, _, _ = run_with(backend)
    assert [r.outcome for r in client.records if r.agent_id == "jon_snow"] == ["error", "ok"]


def test_execute_writes_protocol_budget_and_log(tmp_path):
    run_dir = execute("fake", out_root=tmp_path)
    meta = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
    assert meta["status"] == "ok"
    assert set(meta["models"]) == set(ADVOCATE_IDS + JUDGE_IDS)
    assert meta["prompts"]["jon_snow"] == "jon_snow.v1.md"
    assert len((run_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines()) == 7
    assert sorted(p.stem for p in (run_dir / "arguments").iterdir()) == sorted(ADVOCATE_IDS)
    assert sorted(p.stem for p in (run_dir / "rulings").iterdir()) == sorted(JUDGE_IDS)
    assert (run_dir / "protocol.md").exists()


def test_budget_has_all_seven_agents_and_total(tmp_path):
    backend = FakeBackend(scripted={"tyrion_lannister": ["broken"]})
    run_dir = execute("fake", out_root=tmp_path, backend=backend)
    meta = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
    rows = meta["budget"]
    assert [r["agent_id"] for r in rows] == list(ADVOCATE_IDS + JUDGE_IDS)
    assert all(r["prompt_tokens"] > 0 and r["completion_tokens"] > 0 for r in rows)
    assert next(r for r in rows if r["agent_id"] == "tyrion_lannister")["calls"] == 2
    assert meta["total_tokens"] == sum(r["total_tokens"] for r in rows)
    budget = (run_dir / "budget.md").read_text(encoding="utf-8")
    assert budget.count("| advocate |") == 4 and budget.count("| judge |") == 3
    assert "| **Total** |" in budget


def test_failed_run_is_recorded(tmp_path):
    backend = FakeBackend(scripted={"jon_snow": ["bad", "bad"]})
    with pytest.raises(RunFailed):
        execute("fake", out_root=tmp_path, backend=backend)
    (run_dir,) = tmp_path.iterdir()
    meta = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
    assert meta["status"] == "failed" and "jon_snow" in meta["error"]
    assert not (run_dir / "protocol.md").exists()


def test_failed_run_keeps_the_answers_it_got(tmp_path):
    """Regression: a run that fails late must not lose the answers already given."""
    backend = FakeBackend(scripted={"judge_c_power": ["bad", "bad"]})
    with pytest.raises(RunFailed, match="judge_c_power"):
        execute("fake", out_root=tmp_path, backend=backend)
    (run_dir,) = tmp_path.iterdir()
    assert sorted(p.stem for p in (run_dir / "arguments").iterdir()) == sorted(ADVOCATE_IDS)
    assert sorted(p.stem for p in (run_dir / "rulings").iterdir()) == ["judge_a_duty", "judge_b_harm"]
    assert not (run_dir / "protocol.md").exists()


def test_real_run_refuses_uncommitted_changes(tmp_path, monkeypatch):
    import tribunal.run as run_module
    from tribunal.config import Profile

    real = Profile("single", "openrouter", dict(PROFILE.models))
    monkeypatch.setattr(run_module, "load_profile", lambda name: real)
    monkeypatch.setattr(run_module, "git_state", lambda root: ("abc1234", True))
    with pytest.raises(RunFailed, match="commit before every agent run"):
        execute("single", out_root=tmp_path, backend=FakeBackend())
    assert not any(tmp_path.iterdir())  # nothing ran

    run_dir = execute("single", out_root=tmp_path, backend=FakeBackend(), allow_dirty=True)
    meta = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
    assert meta["uncommitted_changes"] is True


def test_wrong_side_answer_is_retried_with_explanation():
    from pathlib import Path

    wrong = (Path(__file__).parent / "fixtures" / "wrong_side_grey_worm.md").read_text(encoding="utf-8")
    backend = FakeBackend(scripted={"grey_worm": [wrong]})
    client, _, _ = run_with(backend)
    grey = [r for r in client.records if r.agent_id == "grey_worm"]
    assert [r.outcome for r in grey] == ["invalid_format", "ok"]
    retry = [r for r in backend.requests if r.agent_id == "grey_worm"][1]
    assert "wrong side" in retry.user and "not justified" in retry.user


def test_daily_cap_stops_the_run_without_a_second_attempt(tmp_path):
    from tribunal.client import DailyLimitReached

    backend = FakeBackend(scripted={"tyrion_lannister": [DailyLimitReached("cap reached")]})
    with pytest.raises(RunFailed, match="tyrion_lannister: cap reached"):
        execute("fake", out_root=tmp_path, backend=backend)
    (run_dir,) = tmp_path.iterdir()
    meta = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
    tyrion = [c for c in meta["calls"] if c["agent_id"] == "tyrion_lannister"]
    assert len(tyrion) == 1  # no retry
    assert meta["status"] == "failed"
    assert [r.agent_id for r in backend.requests] == ["jon_snow", "tyrion_lannister"]
