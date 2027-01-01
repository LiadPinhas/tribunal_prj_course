"""Spec S7-S15, S17 and pitfall P-13: the browser pages.

The pages are plain HTML rendered by the server: a form, a case page that
reloads itself while the run lasts, and a list of past cases. All runs use the
fake profile or a fake backend: no key, no requests spent.
"""

import html
import re
import threading

import pytest
from fastapi.testclient import TestClient

from tribunal.charge import LIMITS, default_fields
from tribunal.client import FakeBackend
from tribunal.pages import case_page_frame
from tribunal.prompts import ADVOCATE_IDS, JUDGE_IDS, load
from tribunal.report import aggregation_problems
from tribunal.store import Store
from tribunal.web import create_app

SECRET = "sk-or-v1-TEST-SECRET-should-never-appear"


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", SECRET)
    store = Store(tmp_path / "web.sqlite")
    backends = {}

    def backend_for(profile):
        return backends.get(profile.name) or FakeBackend()

    app = create_app(store=store, backend_factory=backend_for,
                     out_root=tmp_path / "runs", git_state=lambda root: ("abc1234", False))
    return app, TestClient(app), store, backends


def form(**changes):
    return default_fields()._asdict() | {"profile": "fake"} | changes


def submit(client, **changes):
    return client.post("/", data=form(**changes), follow_redirects=False)


def submit_and_wait(app, client, **changes) -> int:
    response = submit(client, **changes)
    assert response.status_code == 303, response.text
    app.state.runner.wait()
    return int(response.headers["location"].rsplit("/", 1)[1])


class SlowBackend(FakeBackend):
    def __init__(self, gate):
        super().__init__()
        self.gate = gate

    def complete(self, request):
        self.gate.wait(timeout=10)
        return super().complete(request)


def label(agent_id):
    p = load(agent_id)
    return p.name


# ---- S7: the form ------------------------------------------------------------

def test_home_page_has_the_three_prefilled_fields_and_the_profile_list(env):  # S7
    _, client, _, _ = env
    page = client.get("/")
    assert page.status_code == 200 and page.headers["content-type"].startswith("text/html")
    text = page.text
    defaults = default_fields()
    assert f'value="{html.escape(defaults.defendant)}"' in text
    assert html.escape(defaults.act) in text
    assert html.escape(defaults.question) in text
    for field, limit in LIMITS.items():
        assert re.search(rf'name="{field}"[^>]*maxlength="{limit}"', text), field
    options = re.findall(r'<option value="([^"]+)"', text)
    assert options == ["fake", "single", "split", "multi"]
    assert 'href="/cases"' in text


def test_home_page_says_when_a_run_is_in_progress(env):  # P-13
    app, client, _, backends = env
    gate = threading.Event()
    backends["fake"] = SlowBackend(gate)
    case_id = submit(client).headers["location"].rsplit("/", 1)[1]
    text = client.get("/").text
    assert f"Case {case_id} is still running" in text and f'href="/cases/{case_id}"' in text
    gate.set()
    app.state.runner.wait()
    assert "still running" not in client.get("/").text


# ---- S8: refusals ----------------------------------------------------------------

def test_empty_question_is_refused_and_named(env):  # S8, P-5
    _, client, store, _ = env
    response = submit(client, question="   ")
    assert response.status_code == 422
    assert "The question is empty." in response.text
    assert html.escape(default_fields().defendant) in response.text  # other values kept
    assert store.list_cases() == []


def test_every_wrong_field_is_named(env):  # S8
    _, client, store, _ = env
    response = submit(client, defendant="", act="x" * (LIMITS["act"] + 1))
    assert response.status_code == 422
    errors = re.findall(r'<p class="error" id="error-(\w+)">', response.text)
    assert sorted(errors) == ["act", "defendant"]
    assert store.list_cases() == []


def test_real_run_with_uncommitted_changes_is_refused_on_the_form(tmp_path):
    store = Store(tmp_path / "web.sqlite")
    app = create_app(store=store, backend_factory=lambda p: FakeBackend(),
                     out_root=tmp_path / "runs", git_state=lambda root: ("abc1234", True))
    response = TestClient(app).post("/", data=form(profile="single"), follow_redirects=False)
    assert response.status_code == 409 and "commit" in response.text.lower()
    assert store.list_cases() == []


def test_second_run_is_refused_on_the_form(env):  # P-13
    app, client, store, backends = env
    gate = threading.Event()
    backends["fake"] = SlowBackend(gate)
    submit(client)
    second = submit(client)
    assert second.status_code == 409 and "still running" in second.text
    assert len(store.list_cases()) == 1
    gate.set()
    app.state.runner.wait()


# ---- S9, S10: the case page while the run lasts ----------------------------------

def test_valid_form_opens_the_case_page_at_once(env):  # S9
    app, client, _, backends = env
    gate = threading.Event()
    backends["fake"] = SlowBackend(gate)
    response = submit(client)
    assert response.status_code == 303  # returned while the first agent is blocked
    page = client.get(response.headers["location"])
    assert page.status_code == 200
    gate.set()
    app.state.runner.wait()


def test_live_case_page_shows_all_seven_agents_and_reloads_itself(env):  # S10
    app, client, _, backends = env
    gate = threading.Event()
    backends["fake"] = SlowBackend(gate)
    location = submit(client).headers["location"]
    live = client.get(location).text
    assert '<meta http-equiv="refresh"' in live
    for agent_id in ADVOCATE_IDS + JUDGE_IDS:
        assert re.search(rf'<tr id="agent-{agent_id}" class="state-(waiting|running)">', live)
    gate.set()
    app.state.runner.wait()
    done = client.get(location).text
    assert '<meta http-equiv="refresh"' not in done
    for agent_id in ADVOCATE_IDS + JUDGE_IDS:
        assert f'<tr id="agent-{agent_id}" class="state-done">' in done


def test_retried_agent_is_shown_as_retried(env):  # S10
    app, client, _, backends = env
    backends["fake"] = FakeBackend(scripted={"tyrion_lannister": ["prose"]})
    text = client.get(f"/cases/{submit_and_wait(app, client)}").text
    assert '<tr id="agent-tyrion_lannister" class="state-retried">' in text


# ---- S11, S12: the finished case ----------------------------------------------

def test_finished_case_shows_three_full_rulings_side_by_side_then_budget(env):  # S11
    app, client, store, _ = env
    case_id = submit_and_wait(app, client)
    text = client.get(f"/cases/{case_id}").text
    block = text.split('<div class="rulings">', 1)[1].split('<section id="budget">', 1)[0]
    columns = re.findall(r'<article class="ruling" id="ruling-(\w+)">', block)
    assert columns == list(JUDGE_IDS)
    for ruling in store.get_case(case_id)["rulings"]:  # each in full
        for name, body in ruling["sections"]:
            assert html.escape(body.strip()) in block, (ruling["agent_id"], name)
    budget = text.split('<section id="budget">', 1)[1]
    assert len(re.findall(r'<tr class="budget-row"', budget)) == 7
    assert "Total cost" in budget


def test_case_page_has_no_combined_result(env):  # S12
    app, client, store, _ = env
    case = store.get_case(submit_and_wait(app, client))
    assert case_page_frame(case) and aggregation_problems(case_page_frame(case)) == []


def test_a_tally_added_to_the_page_is_caught(env):  # S12 negative case
    app, client, store, _ = env
    frame = case_page_frame(store.get_case(submit_and_wait(app, client)))
    assert aggregation_problems(frame + "<p>Majority: NOT JUSTIFIED (2-1)</p>")


def test_agent_words_alone_do_not_trip_the_check(env):  # S12 (agents may discuss majorities)
    app, client, store, backends = env
    words = ("## Verdict\nJUSTIFIED\n\n## Main principle\nThe tyranny of the majority.\n\n"
             "## Reasons\n1. A vote of 2-1 in F2.\n2. F6.\n\n## Strongest objection\nx\n\n"
             "## Doubt\ny\n")
    backends["fake"] = FakeBackend(scripted={"judge_c_power": [words]})
    case = store.get_case(submit_and_wait(app, client, question="Was the vote a majority?"))
    assert case["status"] == "ok"
    assert aggregation_problems(case_page_frame(case)) == []


def test_form_and_list_pages_have_no_combined_result(env):  # S12
    app, client, _, _ = env
    submit_and_wait(app, client)
    for path in ("/", "/cases"):
        text = re.sub(r"<code>[^<]*</code>", "<code>id</code>", client.get(path).text)
        text = text.replace(html.escape(default_fields().question), "")
        assert aggregation_problems(text) == [], path


# ---- S13: a failed case ------------------------------------------------------

def test_failed_case_names_the_agent_and_reason_and_keeps_earlier_answers(env):  # S13
    app, client, store, backends = env
    backends["fake"] = FakeBackend(scripted={"judge_a_duty": ["prose", "prose"]})
    case_id = submit_and_wait(app, client)
    text = client.get(f"/cases/{case_id}").text
    failure = text.split('<section id="failure">', 1)[1].split("</section>", 1)[0]
    assert label("judge_a_duty") in failure
    assert html.escape(store.get_case(case_id)["error"]) in failure
    assert '<tr id="agent-judge_a_duty" class="state-failed">' in text
    for arg in store.get_case(case_id)["arguments"]:
        assert html.escape(arg["text"].split("\n")[1]) in text


def test_run_that_could_not_start_shows_its_reason(env):  # S13
    app, client, _, backends = env

    def broken(profile):
        raise RuntimeError("OPENROUTER_API_KEY is not set")

    app.state.runner.backend_factory = broken
    text = client.get(f"/cases/{submit_and_wait(app, client)}").text
    assert "OPENROUTER_API_KEY is not set" in text.split('<section id="failure">', 1)[1]


# ---- S14: the list -----------------------------------------------------------

def test_list_page_shows_cases_newest_first_with_separate_verdicts(env):  # S14
    app, client, store, _ = env
    first = submit_and_wait(app, client)
    second = submit_and_wait(app, client, question="Was it right?")
    text = client.get("/cases").text
    rows = re.findall(r'<tr id="case-(\d+)">', text)
    assert rows == [str(second), str(first)]
    assert f'href="/cases/{first}"' in text and f'href="/cases/{second}"' in text
    row = text.split(f'<tr id="case-{first}">', 1)[1].split("</tr>", 1)[0]
    verdicts = {c["id"]: c["verdicts"] for c in store.list_cases()}[first]
    cells = re.findall(r'<td class="verdict" data-judge="(\w+)">([^<]*)</td>', row)
    assert cells == [(j, verdicts[j]) for j in JUDGE_IDS]


def test_no_page_offers_to_delete_or_edit_a_case(env):  # S14
    app, client, _, _ = env
    case_id = submit_and_wait(app, client)
    for path in ("/cases", f"/cases/{case_id}"):
        text = client.get(path).text.lower()
        assert "<form" not in text and "delete" not in text, path
    assert client.delete(f"/cases/{case_id}").status_code == 405


# ---- S15, S17, safety -----------------------------------------------------------

def test_case_page_reopens_after_a_server_restart(env, tmp_path):  # S15, control case
    app, client, store, _ = env
    case_id = submit_and_wait(app, client)
    restarted = TestClient(create_app(store=Store(store.path), out_root=tmp_path / "runs"))
    assert f'<div class="rulings">' in restarted.get(f"/cases/{case_id}").text
    assert f'<tr id="case-{case_id}">' in restarted.get("/cases").text


def test_missing_case_page_is_404(env):
    _, client, _, _ = env
    response = client.get("/cases/999")
    assert response.status_code == 404 and "No such case" in response.text


def test_user_text_is_escaped(env):  # the form's text never becomes markup
    app, client, _, _ = env
    case_id = submit_and_wait(app, client, defendant="<script>alert(1)</script>")
    for path in ("/cases", f"/cases/{case_id}"):
        text = client.get(path).text
        assert "<script>alert(1)</script>" not in text
        assert "&lt;script&gt;alert(1)&lt;/script&gt;" in text


def test_key_never_appears_in_any_page(env):  # S17
    app, client, _, backends = env
    backends["fake"] = FakeBackend(scripted={"jon_snow": [ConnectionError("network down")]})
    case_id = submit_and_wait(app, client)
    pages = [client.get(p).text for p in ("/", "/cases", f"/cases/{case_id}")]
    pages.append(submit(client, question="").text)
    assert not any(SECRET in p for p in pages)
