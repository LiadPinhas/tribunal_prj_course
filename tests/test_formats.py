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
