"""Verification gate: answers that break the output format are caught (A1-A6)."""

from tribunal.client import Request, fake_answer
from tribunal.formats import validate_advocate, validate_judge


def answer(role, agent_id="x"):
    return fake_answer(Request(agent_id, role, "m", "", ""))


GOOD_ADVOCATE = answer("advocate")
GOOD_JUDGE = answer("judge", "judge_a_duty")


def test_good_answers_pass():
    assert validate_advocate(GOOD_ADVOCATE) == []
    assert validate_judge(GOOD_JUDGE) == []


def test_missing_section_is_caught():
    broken = GOOD_ADVOCATE.replace("## Doubt\nPlaceholder doubt.\n\n", "")
    assert any("sections must be" in p for p in validate_advocate(broken))


def test_sections_out_of_order_are_caught():
    swapped = GOOD_JUDGE.replace("## Main principle", "## TEMP").replace(
        "## Reasons", "## Main principle").replace("## TEMP", "## Reasons")
    assert validate_judge(swapped)


def test_text_before_first_heading_is_caught():
    assert any("before the first" in p
               for p in validate_advocate("Sure! Here is my argument.\n\n" + GOOD_ADVOCATE))


def test_argument_needs_exactly_three_points():
    two = GOOD_ADVOCATE.replace("3. Placeholder point citing F6.\n", "")
    four = GOOD_ADVOCATE.replace("3. Placeholder point citing F6.\n",
                                 "3. Placeholder point citing F6.\n4. Extra point.\n")
    assert any("exactly 3" in p for p in validate_advocate(two))
    assert any("exactly 3" in p for p in validate_advocate(four))


def test_closing_over_120_words_is_caught():
    long_closing = GOOD_ADVOCATE.replace("Placeholder closing.", "word " * 121)
    assert any("120 words" in p for p in validate_advocate(long_closing))


def test_closing_of_exactly_120_words_passes():
    closing = GOOD_ADVOCATE.replace("Placeholder closing.", "word " * 120)
    assert validate_advocate(closing) == []


def test_hedged_verdict_is_caught():
    for bad in ["PARTLY JUSTIFIED", "JUSTIFIED, with reservations", "Justified", "UNCLEAR"]:
        text = GOOD_JUDGE.replace("NOT JUSTIFIED", bad, 1)
        assert any("Verdict must be" in p for p in validate_judge(text)), bad


def test_verdict_with_markdown_emphasis_passes():
    for ok in ["**NOT JUSTIFIED**", "`JUSTIFIED`", "NOT JUSTIFIED."]:
        assert validate_judge(GOOD_JUDGE.replace("NOT JUSTIFIED", ok, 1)) == [], ok


def test_judge_needs_two_reasons():
    one = GOOD_JUDGE.replace("2. Placeholder reason citing F6.\n", "")
    assert any("at least 2" in p for p in validate_judge(one))


def test_empty_section_is_caught():
    empty = GOOD_JUDGE.replace("Placeholder doubt.", "")
    assert any("empty" in p for p in validate_judge(empty))


def test_windows_line_endings_are_accepted():
    assert validate_judge(GOOD_JUDGE.replace("\n", "\r\n")) == []


# --- Side check: an advocate must argue its own side -------------------------

from pathlib import Path

from tribunal.formats import position_side

FIXTURES = Path(__file__).parent / "fixtures"


def test_position_side_reads_first_sentence():
    assert position_side("The killing was not justified because X.") == "prosecution"
    assert position_side("The killing was NOT justified, since X.") == "prosecution"
    assert position_side("It was unjustified. Later: it was justified?") == "prosecution"
    assert position_side("Jon was justified in killing her because X.") == "defense"
    assert position_side("Jon acted. He was not justified.") is None  # first sentence only


def test_wrong_side_is_caught_real_case():
    """Regression: in run 2026-12-22_173452_multi, Grey Worm (prosecution) was
    given to a 1.7B model, which argued that the killing WAS justified. It passed
    the format gate because the side was not checked."""
    text = (FIXTURES / "wrong_side_grey_worm.md").read_text(encoding="utf-8")
    assert validate_advocate(text) == []  # the format alone is fine
    assert any("wrong side" in p for p in validate_advocate(text, side="prosecution"))


def test_right_side_passes():
    prosecution = GOOD_ADVOCATE.replace(
        "[FAKE OUTPUT for x] The killing was justified (placeholder position).", "The killing was not justified because X.")
    defense = GOOD_ADVOCATE.replace(
        "[FAKE OUTPUT for x] The killing was justified (placeholder position).", "The killing was justified because X.")
    assert validate_advocate(prosecution, side="prosecution") == []
    assert validate_advocate(defense, side="defense") == []
    assert any("wrong side" in p for p in validate_advocate(defense, side="prosecution"))
    assert any("wrong side" in p for p in validate_advocate(prosecution, side="defense"))


def test_position_without_a_side_is_caught():
    vague = GOOD_ADVOCATE.replace("[FAKE OUTPUT for x] The killing was justified (placeholder position).",
                                  "This is a hard case with many factors.")
    assert any("first sentence" in p for p in validate_advocate(vague, side="defense"))


# --- No casualty counts (Judge B v2) -----------------------------------------

from tribunal.formats import casualty_counts, validate, validate_judge


def test_casualty_counts_found():
    assert casualty_counts("killing thousands, then millions") == ["thousands", "millions"]
    assert casualty_counts("10,000 people died; 500 soldiers fled") == ["10,000 people",
                                                                        "500 soldiers"]
    assert casualty_counts("countless lives were lost") == ["countless"]


def test_casualty_counts_ignore_list_markers_ids_and_charge_sheet_wording():
    text = ("1. People were burned (F2).\n2. Huge numbers of soldiers and ordinary "
            "people died (F2), in Season 8, Episode 6. 3 judges ruled.")
    assert casualty_counts(text) == []


def test_judge_b_v1_ruling_is_caught_real_case():
    """Regression: in run 2026-12-22_164406_single, Judge B (v1) wrote 'millions'
    and 'thousands of lives', against its profile. v2 forbids it; this gate
    enforces it."""
    text = (FIXTURES / "judge_b_v1_with_counts.md").read_text(encoding="utf-8")
    assert validate_judge(text) == []  # format alone is fine
    problems = validate_judge(text, no_casualty_counts=True)
    assert any("'millions'" in p and "'thousands'" in p for p in problems)


def test_rule_comes_from_prompt_front_matter():
    text = GOOD_JUDGE.replace("Placeholder reason citing F2.", "Thousands would die (F2).")
    assert validate("judge", text, {"no_casualty_counts": "true"})
    assert validate("judge", text, {}) == []  # judges without the rule are not checked
