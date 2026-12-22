"""Verification gate: the charge sheet specification stays complete.

The charge sheet is fixed by the course. These tests fail if an edit drops a
fact, an open question, an evidence rule, a process rule or an output section.
"""

import re
from pathlib import Path

import pytest

SPEC = Path(__file__).resolve().parent.parent / "case" / "TRB-JS-001.md"


@pytest.fixture(scope="module")
def text():
    return SPEC.read_text(encoding="utf-8")


def ids(text, prefix):
    return set(re.findall(rf"\*\*({prefix}\d+)\.", text))


def test_case_id_present(text):
    assert "TRB-JS-001" in text


def test_allowed_verdicts_present(text):
    assert "`JUSTIFIED`" in text
    assert "`NOT JUSTIFIED`" in text


@pytest.mark.parametrize(
    "prefix, count",
    [("F", 8), ("Q", 6), ("E", 4), ("P", 6), ("A", 9)],
)
def test_numbered_items_complete(text, prefix, count):
    expected = {f"{prefix}{n}" for n in range(1, count + 1)}
    assert ids(text, prefix) == expected


def test_all_seven_agents_listed(text):
    for name in [
        "Jon Snow",
        "Tyrion Lannister",
        "Daenerys Targaryen",
        "Grey Worm",
        "Judge A",
        "Judge B",
        "Judge C",
    ]:
        assert name in text, name


@pytest.mark.parametrize(
    "section",
    ["Position", "Argument", "Strongest point against you", "Doubt", "Closing"],
)
def test_advocate_output_sections(text, section):
    assert f"| **{section}** |" in text


@pytest.mark.parametrize(
    "section",
    ["Verdict", "Main principle", "Reasons", "Strongest objection", "Doubt"],
)
def test_judge_output_sections(text, section):
    assert f"| **{section}** |" in text


def test_judges_never_see_each_other(text):
    assert "No judge ever sees another judge's ruling" in text


def test_no_combined_verdict(text):
    assert "no summary, majority or vote count" in text
