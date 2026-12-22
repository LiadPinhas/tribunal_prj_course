"""Verification gate: the protocol never combines the verdicts (P4, A8)."""

import re

from tribunal.client import FakeBackend, ModelClient
from tribunal.config import load_profile
from tribunal.report import AgentResult, check_protocol_frame, render_protocol
from tribunal.run import CASE_PATH, run_tribunal

META = {"run_id": "test", "profile": "fake", "backend": "fake", "commit": "abc1234"}


def results(**scripted):
    client = ModelClient(FakeBackend(scripted={k: [v] for k, v in scripted.items()}))
    return run_tribunal(load_profile("fake"), client, CASE_PATH.read_text(encoding="utf-8"))


def test_protocol_shows_three_verdicts_side_by_side():
    arguments, rulings = results()
    text = render_protocol(META, arguments, rulings)
    verdict_row = next(line for line in text.splitlines() if line.startswith("| **Verdict** |"))
    assert verdict_row.count("JUSTIFIED") == 3
    for name in ("Judge A — Duty and Right", "Judge B — Harm and Liberty",
                 "Judge C — Power and Responsibility"):
        assert f"## {name}" in text


def test_protocol_frame_has_no_aggregation():
    arguments, rulings = results()
    assert check_protocol_frame(META, arguments, rulings) == []


def test_judges_may_mention_majority_in_their_own_reasons():
    """Judge B (Mill) may discuss 'the tyranny of the majority'. That is the judge's
    reasoning, not a vote count, so the check must not reject it."""
    mill = ("## Verdict\nJUSTIFIED\n\n## Main principle\nHarm to others.\n\n"
            "## Reasons\n1. The tyranny of the majority was not the issue (F2).\n"
            "2. Further killing was likely (F4).\n\n"
            "## Strongest objection\nA 2-1 split of opinion among advisers. Answer.\n\n"
            "## Doubt\nWhether F4 meant immediate war.\n")
    arguments, rulings = results(judge_b_harm=mill)
    assert "tyranny of the majority" in render_protocol(META, arguments, rulings)
    assert check_protocol_frame(META, arguments, rulings) == []


def test_aggregation_added_by_the_report_is_caught(monkeypatch):
    """If someone later adds a 'majority' line to the report, the gate fails."""
    import tribunal.report as report

    original = report.render_protocol

    def with_tally(meta, arguments, rulings):
        return original(meta, arguments, rulings) + "\nMajority: NOT JUSTIFIED (2-1)\n"

    monkeypatch.setattr(report, "render_protocol", with_tally)
    arguments, rulings = results()
    problems = report.check_protocol_frame(META, arguments, rulings)
    assert any("majority" in p for p in problems)


def test_model_ids_that_look_like_scores_are_not_flagged():
    """Regression: the multi-model run of 2026-12-22 stopped because the model id
    'liquid/lfm-3-1.7b' contains '3-1'. Identifiers are labels, not wording."""
    arguments, rulings = results()
    relabel = lambda r: AgentResult(r.prompt, "liquid/lfm-3-1.7b:free", r.text, r.attempts)
    arguments = [relabel(a) for a in arguments]
    rulings = [relabel(r) for r in rulings]
    meta = META | {"run_id": "2026-01-02_101010_multi"}
    assert check_protocol_frame(meta, arguments, rulings) == []


def test_score_in_plain_wording_is_still_caught(monkeypatch):
    import tribunal.report as report

    original = report.render_protocol
    monkeypatch.setattr(report, "render_protocol",
                        lambda m, a, r: original(m, a, r) + "\nThe panel split 2 to 1.\n")
    arguments, rulings = results()
    assert report.check_protocol_frame(META, arguments, rulings)


def test_missing_judge_is_caught():
    arguments, rulings = results()
    problems = check_protocol_frame(META, arguments, rulings[:2])
    assert any("3 rulings" in p for p in problems)


def test_duplicate_judge_is_caught():
    arguments, rulings = results()
    dup = [rulings[0], rulings[0], rulings[2]]
    assert any("more than once" in p for p in check_protocol_frame(META, arguments, dup))


def test_pipe_in_principle_does_not_break_table():
    arguments, rulings = results()
    r = rulings[0]
    rulings[0] = AgentResult(r.prompt, r.model,
                             r.text.replace("Placeholder principle.", "Rule | respect"), 1)
    row = next(line for line in render_protocol(META, arguments, rulings).splitlines()
               if line.startswith("| **Main principle** |"))
    cells = re.split(r"(?<!\\)\|", row.strip().strip("|"))
    assert len(cells) == 4  # label + 3 judges
    assert "Rule \\| respect" in cells[1]
