"""Spec S7-S15, S17 and pitfalls P-5, P-13: the backend's JSON API.

All runs use the fake profile or a fake backend: no key, no requests spent.
"""

import json
import threading

import pytest
from fastapi.testclient import TestClient

from tribunal.charge import LIMITS, default_fields
from tribunal.client import FakeBackend
from tribunal.prompts import ADVOCATE_IDS, JUDGE_IDS
from tribunal.store import Store
from tribunal.web import create_app

SECRET = "sk-or-v1-TEST-SECRET-should-never-appear"


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", SECRET)
    store = Store(tmp_path / "web.sqlite")
    backends = {}  # profile name -> FakeBackend to use for that run

    def backend_for(profile):
        return backends.get(profile.name) or FakeBackend()

    app = create_app(store=store, backend_factory=backend_for,
                     out_root=tmp_path / "runs", git_state=lambda root: ("abc1234", False))
    client = TestClient(app)
    return app, client, store, backends


def form(**changes):
    return default_fields()._asdict() | {"profile": "fake"} | changes


def submit_and_wait(app, client, **changes):
    response = client.post("/api/cases", json=form(**changes))
    assert response.status_code == 202, response.text
    app.state.runner.wait()
    return response.json()["id"]


def test_defaults_give_the_form_its_fields_limits_and_profiles(env):  # S7
    _, client, _, _ = env
    body = client.get("/api/defaults").json()
    assert body["fields"] == default_fields()._asdict()
    assert body["limits"] == LIMITS
    assert body["profiles"] == ["fake", "single", "split", "multi"]
    assert body["running_case"] is None


@pytest.mark.parametrize("field", ["defendant", "act", "question"])
def test_empty_field_is_refused_and_no_run_starts(env, field):  # S8, P-5
    _, client, store, _ = env
    response = client.post("/api/cases", json=form(**{field: ""}))
    assert response.status_code == 422
    assert set(response.json()["errors"]) == {field}
    assert store.list_cases() == []


def test_too_long_and_missing_fields_are_all_named(env):  # S8
    _, client, store, _ = env
    body = form(act="x" * (LIMITS["act"] + 1))
    del body["question"]
    response = client.post("/api/cases", json=body)
    assert response.status_code == 422
    assert set(response.json()["errors"]) == {"act", "question"}
    assert store.list_cases() == []


def test_unknown_profile_is_refused(env):
    _, client, store, _ = env
    response = client.post("/api/cases", json=form(profile="gpt-everything"))
    assert response.status_code == 422 and "profile" in response.json()["errors"]
    assert store.list_cases() == []


def test_valid_form_starts_a_run_and_returns_at_once(env):  # S9
    app, client, _, backends = env
    gate = threading.Event()

    class SlowBackend(FakeBackend):
        def complete(self, request):
            gate.wait(timeout=10)
            return super().complete(request)

    backends["fake"] = SlowBackend()
    response = client.post("/api/cases", json=form())
    assert response.status_code == 202  # returned while the first agent is still blocked
    case_id = response.json()["id"]
    live = client.get(f"/api/cases/{case_id}").json()
    assert live["status"] in ("queued", "running")
    gate.set()
    app.state.runner.wait()
    assert client.get(f"/api/cases/{case_id}").json()["status"] == "ok"


def test_second_run_is_refused_while_one_is_in_progress(env):  # P-13
    app, client, _, backends = env
    gate = threading.Event()

    class SlowBackend(FakeBackend):
        def complete(self, request):
            gate.wait(timeout=10)
            return super().complete(request)

    backends["fake"] = SlowBackend()
    first = client.post("/api/cases", json=form()).json()["id"]
    second = client.post("/api/cases", json=form())
    assert second.status_code == 409
    assert second.json()["case_id"] == first
    assert client.get("/api/defaults").json()["running_case"] == first
    gate.set()
    app.state.runner.wait()


def test_real_run_with_uncommitted_changes_is_refused(tmp_path):  # commit before every run
    store = Store(tmp_path / "web.sqlite")
    app = create_app(store=store, backend_factory=lambda p: FakeBackend(),
                     out_root=tmp_path / "runs", git_state=lambda root: ("abc1234", True))
    response = TestClient(app).post("/api/cases", json=form(profile="single"))
    assert response.status_code == 409 and "commit" in response.json()["error"].lower()
    assert store.list_cases() == []


def test_finished_case_shows_agents_rulings_and_budget(env):  # S10, S11
    app, client, _, _ = env
    case_id = submit_and_wait(app, client)
    case = client.get(f"/api/cases/{case_id}").json()
    assert case["status"] == "ok"
    assert [a["agent_id"] for a in case["agents"]] == list(ADVOCATE_IDS + JUDGE_IDS)
    assert {a["state"] for a in case["agents"]} == {"done"}
    assert [r["agent_id"] for r in case["rulings"]] == list(JUDGE_IDS)
    assert all(r["verdict"] in ("JUSTIFIED", "NOT JUSTIFIED") for r in case["rulings"])
    assert len(case["budget"]["rows"]) == 7 and "total_cost_usd" in case["budget"]


def test_case_has_no_combined_result(env):  # S12
    app, client, _, _ = env
    case = client.get(f"/api/cases/{submit_and_wait(app, client)}").json()
    for key in ("majority", "consensus", "overall", "tally", "votes", "final_verdict"):
        assert key not in json.dumps(list(case.keys())).lower()


def test_failed_case_names_the_agent_and_keeps_earlier_answers(env):  # S13
    app, client, _, backends = env
    backends["fake"] = FakeBackend(scripted={"judge_a_duty": ["prose", "prose"]})
    case = client.get(f"/api/cases/{submit_and_wait(app, client)}").json()
    assert case["status"] == "failed" and "judge_a_duty" in case["error"]
    states = {a["agent_id"]: a["state"] for a in case["agents"]}
    assert states["judge_a_duty"] == "failed"
    assert all(states[a] == "done" for a in ADVOCATE_IDS)


def test_list_shows_past_cases_newest_first(env):  # S14
    app, client, _, _ = env
    first = submit_and_wait(app, client)
    second = submit_and_wait(app, client, question="Was it right?")
    cases = client.get("/api/cases").json()["cases"]
    assert [c["id"] for c in cases] == [second, first]
    assert cases[0]["question"] == "Was it right?"
    assert set(cases[0]["verdicts"]) == set(JUDGE_IDS)


@pytest.mark.parametrize("method", ["delete", "put", "patch"])
def test_cases_cannot_be_deleted_or_edited(env, method):  # S14
    app, client, _, _ = env
    case_id = submit_and_wait(app, client)
    response = getattr(client, method)(f"/api/cases/{case_id}")
    assert response.status_code == 405
    assert client.get(f"/api/cases/{case_id}").status_code == 200


def test_missing_case_is_404(env):
    _, client, _, _ = env
    assert client.get("/api/cases/999").status_code == 404


def test_cases_survive_a_server_restart(env, tmp_path):  # S15
    app, client, store, _ = env
    case_id = submit_and_wait(app, client)
    restarted = TestClient(create_app(store=Store(store.path), out_root=tmp_path / "runs"))
    assert restarted.get(f"/api/cases/{case_id}").json()["status"] == "ok"


def test_key_never_appears_in_any_response(env):  # S17
    app, client, _, backends = env
    backends["fake"] = FakeBackend(scripted={"jon_snow": [ConnectionError("network down")]})
    case_id = submit_and_wait(app, client)
    bodies = [client.get(p).text for p in
              ("/api/defaults", "/api/cases", f"/api/cases/{case_id}")]
    assert not any(SECRET in b for b in bodies)


def test_run_writes_its_runs_folder(env, tmp_path):  # S16
    app, client, _, _ = env
    case = client.get(f"/api/cases/{submit_and_wait(app, client)}").json()
    run_dir = tmp_path / "runs" / case["run_id"]
    assert (run_dir / "protocol.md").exists() and (run_dir / "charge_sheet.md").exists()


def test_command_line_run_is_recorded_in_the_database(tmp_path, monkeypatch):  # Q8
    from tribunal.__main__ import main

    db = tmp_path / "cli.sqlite"
    assert main(["--db", str(db), "run", "--profile", "fake", "--out", str(tmp_path / "r")]) == 0
    cases = Store(db).list_cases()
    assert len(cases) == 1 and cases[0]["status"] == "ok"


def test_command_line_run_is_refused_while_a_web_run_is_live(tmp_path):  # P-13
    from tribunal.__main__ import main
    from tribunal.config import load_profile

    db = tmp_path / "cli.sqlite"
    store = Store(db)
    case_id = store.create_case(default_fields(), load_profile("fake"))
    store.observer(case_id).run_started({"run_id": "r1", "commit": "abc"})
    assert main(["--db", str(db), "run", "--profile", "fake", "--out", str(tmp_path / "r")]) == 1
    assert store.get_case(case_id)["status"] == "running"  # the live run is untouched
