"""The three editable charge-sheet fields (spec S7, S8; pitfall P-5).

The web form lets the user edit the defendant, the act and the exact question.
Everything else in the charge sheet (agreed facts, open questions, evidence
rules, process, output formats) stays as written in ``case/TRB-JS-001.md``.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import NamedTuple

CASE_PATH = Path(__file__).resolve().parent.parent / "case" / "TRB-JS-001.md"
LIMITS = {"defendant": 200, "act": 1000, "question": 500}
FIELDS = tuple(LIMITS)

_DEFENDANT_RE = re.compile(r"^\| Defendant \| (?P<v>.*) \|$", re.MULTILINE)
_ACT_RE = re.compile(r"^\| What happened \| (?P<v>.*) \|$", re.MULTILINE)
# The question is the block quote right under the "## 2. The question" heading.
_QUESTION_RE = re.compile(r"(?P<head>## 2\. The question\n\n)(?P<v>(?:> .*\n)+)")


class ChargeFields(NamedTuple):
    defendant: str
    act: str
    question: str

    @classmethod
    def from_form(cls, values: dict) -> ChargeFields:
        """Trimmed fields from form values. Call ``validate_fields`` first."""
        return cls(*(str(values.get(f, "")).strip() for f in FIELDS))


def _case_text(case_path: Path = CASE_PATH) -> str:
    return case_path.read_text(encoding="utf-8").replace("\r\n", "\n")


def default_fields(case_path: Path = CASE_PATH) -> ChargeFields:
    """The three fields as written in the case file."""
    text = _case_text(case_path)
    quote = _QUESTION_RE.search(text)["v"]
    question = " ".join(line[2:].strip() for line in quote.splitlines())
    return ChargeFields(
        defendant=_DEFENDANT_RE.search(text)["v"],
        act=_ACT_RE.search(text)["v"],
        question=question,
    )


def validate_fields(values: dict) -> dict[str, str]:
    """Problems by field name; empty when the fields are valid. Every wrong field
    is reported at once, so the form can mark them all."""
    errors = {}
    for field in FIELDS:
        value = str(values.get(field) or "").strip()
        if not value:
            errors[field] = f"The {field} is empty."
        elif len(value) > LIMITS[field]:
            errors[field] = (f"The {field} is {len(value)} characters; "
                             f"the limit is {LIMITS[field]}.")
    return errors


def _cell(value: str) -> str:
    """One table cell: a single line, with pipes escaped."""
    return " ".join(value.split()).replace("|", "\\|")


def build_charge_sheet(fields: ChargeFields, case_path: Path = CASE_PATH) -> str:
    """The case file with the three fields put in place. With the default fields
    the result equals the case file exactly."""
    text = _case_text(case_path)
    defaults = default_fields(case_path)
    text = _DEFENDANT_RE.sub(lambda m: f"| Defendant | {_cell(fields.defendant)} |", text, count=1)
    text = _ACT_RE.sub(lambda m: f"| What happened | {_cell(fields.act)} |", text, count=1)
    if fields.question != defaults.question:  # keep the original line breaks otherwise
        quote = "".join(f"> {line.strip()}\n" for line in fields.question.splitlines() if line.strip())
        text = _QUESTION_RE.sub(lambda m: m["head"] + quote, text, count=1)
    return text
