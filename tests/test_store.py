"""Spec S10, S11, S13, S14, S15, S17: the SQLite store of cases, answers and calls."""

import os
import sqlite3

import pytest

from tribunal.charge import ChargeFields, default_fields
from tribunal.client import FakeBackend
from tribunal.config import load_profile
from tribunal.prompts import ADVOCATE_IDS, JUDGE_IDS
from tribunal.run import RunFailed, execute
from tribunal.store import Store


@pytest.fixture
def store(tmp_path):
    return Store(tmp_path / "test.sqlite")


def run_case(store, tmp_path, backend=None, fields=None, profile="fake"):
    fields = fields or default_fields()
    case_id = store.create_case(fields, load_profile(profile))
    execute(profile, out_root=tmp_path / "runs", backend=backend or FakeBackend(),
            fields=fields, observer=store.observer(case_id))
    return case_id


def test_new_case_has_seven_waiting_agents(store):  # S10
    case_id = store.create_case(default_fields(), load_profile("fake"))
    case = store.get_case(case_id)
    assert case["status"] == "queued"
    assert [a["agent_id"] for a in case["agents"]] == list(ADVOCATE_IDS + JUDGE_IDS)
    assert {a["state"] for a in case["agents"]} == {"waiting"}
    assert case["agents"][0]["model"] == "fake/advocate"


def test_finished_case_has_answers_rulings_and_budget(store, tmp_path):  # S11, S15
    case_id = run_case(store, tmp_path)
    case = store.get_case(case_id)
    assert case["status"] == "ok" and case["run_id"]
    assert {a["state"] for a in case["agents"]} == {"done"}
    assert all(a["text"] for a in case["agents"])
    assert [r["verdict"] for r in case["rulings"]] == ["NOT JUSTIFIED", "JUSTIFIED", "NOT JUSTIFIED"]
    budget = case["budget"]
    assert [b["agent_id"] for b in budget["rows"]] == list(ADVOCATE_IDS + JUDGE_IDS)
    assert all(b["prompt_tokens"] > 0 for b in budget["rows"])
    assert budget["total_tokens"] == sum(b["total_tokens"] for b in budget["rows"])
    assert budget["total_cost_usd"] == 0.0


def test_retried_agent_is_marked_retried(store, tmp_path):  # S10
    case_id = run_case(store, tmp_path, FakeBackend(scripted={"grey_worm": ["broken"]}))
    agents = {a["agent_id"]: a for a in store.get_case(case_id)["agents"]}
    assert agents["grey_worm"]["state"] == "retried"
    assert agents["grey_worm"]["attempts"] == 2
    calls = [c for c in store.get_case(case_id)["calls"] if c["agent_id"] == "grey_worm"]
    assert [c["outcome"] for c in calls] == ["invalid_format", "ok"]


def test_failed_case_names_the_agent_and_keeps_earlier_answers(store, tmp_path):  # S13
    with pytest.raises(RunFailed):
        run_case(store, tmp_path, FakeBackend(scripted={"judge_b_harm": ["bad", "bad"]}))
    case = store.get_case(1)
    agents = {a["agent_id"]: a for a in case["agents"]}
    assert case["status"] == "failed" and "judge_b_harm" in case["error"]
    assert agents["judge_b_harm"]["state"] == "failed"
    assert agents["judge_c_power"]["state"] == "waiting"
    assert all(agents[a]["text"] for a in ADVOCATE_IDS + ("judge_a_duty",))


def test_list_shows_cases_newest_first_with_separate_verdicts(store, tmp_path):  # S14
    first = run_case(store, tmp_path)
    second = run_case(store, tmp_path, fields=ChargeFields("Jon", "Act.", "Q?"))
    cases = store.list_cases()
    assert [c["id"] for c in cases] == [second, first]
    assert cases[0]["verdicts"] == {"judge_a_duty": "NOT JUSTIFIED",
                                    "judge_b_harm": "JUSTIFIED",
                                    "judge_c_power": "NOT JUSTIFIED"}
    assert cases[0]["question"] == "Q?"
    assert "majority" not in str(cases).lower()


def test_cases_survive_a_restart(store, tmp_path):  # S15
    case_id = run_case(store, tmp_path)
    reopened = Store(store.path)
    assert reopened.get_case(case_id)["status"] == "ok"


def test_unfinished_case_is_marked_failed_on_server_restart(store):  # S15, P-10
    case_id = store.create_case(default_fields(), load_profile("fake"))
    store.observer(case_id).run_started({"run_id": "r1", "commit": "abc"})
    reopened = Store(store.path)
    reopened.recover_interrupted()
    case = reopened.get_case(case_id)
    assert case["status"] == "failed" and "stopped" in case["error"]


def test_opening_the_store_does_not_touch_a_live_run(store):
    """A command-line run opening the database must not mark the web server's
    live run as failed."""
    case_id = store.create_case(default_fields(), load_profile("fake"))
    store.observer(case_id).run_started({"run_id": "r1", "commit": "abc"})
    Store(store.path)  # e.g. another process opens it
    assert store.get_case(case_id)["status"] == "running"


def test_running_case_is_reported(store):  # P-13: one run at a time
    assert store.running_case() is None
    case_id = store.create_case(default_fields(), load_profile("fake"))
    assert store.running_case() == case_id


def test_store_has_no_delete_or_edit(store):  # S14
    assert not [m for m in dir(store) if m.startswith(("delete", "remove", "update_case"))]


def test_missing_case_is_none(store):
    assert store.get_case(999) is None


def test_key_never_stored(store, tmp_path, monkeypatch):  # S17
    secret = "sk-or-v1-TEST-SECRET-should-never-appear"
    monkeypatch.setenv("OPENROUTER_API_KEY", secret)
    backend = FakeBackend(scripted={"jon_snow": [ConnectionError("network down")]})
    run_case(store, tmp_path, backend)
    con = sqlite3.connect(store.path)
    dump = "\n".join(con.iterdump())
    con.close()
    assert secret not in dump
    assert os.environ["OPENROUTER_API_KEY"] == secret
