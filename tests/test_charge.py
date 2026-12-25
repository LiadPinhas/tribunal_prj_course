"""Spec S7, S8 and pitfall P-5: the three charge-sheet fields and their checks."""

import pytest

from tribunal.charge import LIMITS, ChargeFields, build_charge_sheet, default_fields, validate_fields
from tribunal.run import CASE_PATH

CASE = CASE_PATH.read_text(encoding="utf-8")


def test_defaults_come_from_the_case_file():  # S7
    d = default_fields()
    assert d.defendant == "Jon Snow (Aegon Targaryen)"
    assert d.act.startswith("After the fall of King's Landing")
    assert d.question.startswith("Was Jon Snow justified in killing Daenerys Targaryen")
    assert d.question.endswith("sensibly expect to happen next.")
    assert "\n" not in d.question


def test_default_fields_rebuild_the_case_file_unchanged():
    assert build_charge_sheet(default_fields()) == CASE.replace("\r\n", "\n")


def test_edited_fields_replace_only_their_rows():
    sheet = build_charge_sheet(ChargeFields("Jon Snow", "He stabbed her.", "Was it right?"))
    assert "| Defendant | Jon Snow |" in sheet
    assert "| What happened | He stabbed her. |" in sheet
    assert "> Was it right?" in sheet
    assert "Aegon Targaryen" not in sheet.split("## 2.")[0]
    # agreed facts, rules and output formats stay
    for keep in ("**F8.**", "**Q6.", "**E4.**", "### 7.2 Judge output", "**A9.**"):
        assert keep in sheet


def test_table_cells_stay_one_line_and_pipe_safe():
    sheet = build_charge_sheet(ChargeFields("A | B", "line one\nline two", "Q?"))
    assert "| Defendant | A \\| B |" in sheet
    assert "| What happened | line one line two |" in sheet


def test_multiline_question_stays_inside_the_quote():
    sheet = build_charge_sheet(ChargeFields("D", "A", "First line?\nSecond line."))
    assert "> First line?\n> Second line." in sheet


@pytest.mark.parametrize("field", ["defendant", "act", "question"])
def test_empty_field_is_refused(field):  # S8, P-5
    values = default_fields()._asdict() | {field: "   "}
    errors = validate_fields(values)
    assert set(errors) == {field}
    assert "empty" in errors[field]


@pytest.mark.parametrize("field", ["defendant", "act", "question"])
def test_too_long_field_is_refused(field):  # S8
    values = default_fields()._asdict() | {field: "x" * (LIMITS[field] + 1)}
    errors = validate_fields(values)
    assert set(errors) == {field}
    assert str(LIMITS[field]) in errors[field]


def test_missing_field_is_refused():  # P-5: a charge sheet may lack its question
    values = default_fields()._asdict()
    del values["question"]
    assert "question" in validate_fields(values)


def test_every_wrong_field_is_named_at_once():  # S8
    errors = validate_fields({"defendant": "", "act": "", "question": ""})
    assert set(errors) == {"defendant", "act", "question"}


def test_valid_fields_pass_and_are_trimmed():
    errors = validate_fields({"defendant": "  Jon  ", "act": "A", "question": "Q?"})
    assert errors == {}
    assert ChargeFields.from_form({"defendant": "  Jon  ", "act": "A", "question": "Q?"}).defendant == "Jon"
