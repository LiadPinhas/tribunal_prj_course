"""Check agent answers against the output formats in the charge sheet (section 7).

Each ``validate_*`` function returns a list of problems; an empty list means the
answer conforms. These checks implement acceptance criteria A1-A6.
"""

from __future__ import annotations

import re

ADVOCATE_SECTIONS = (
    "Position",
    "Argument",
    "Strongest point against you",
    "Doubt",
    "Closing",
)
JUDGE_SECTIONS = (
    "Verdict",
    "Main principle",
    "Reasons",
    "Strongest objection",
    "Doubt",
)
VERDICTS = ("JUSTIFIED", "NOT JUSTIFIED")
CLOSING_MAX_WORDS = 120

# A Position that says the killing was NOT justified (prosecution's side).
_AGAINST_RE = re.compile(r"\b(?:not|never|wasn['’]t|isn['’]t)\s+justified\b|\bunjustified\b",
                         re.IGNORECASE)
# A number or count of people ("thousands", "10,000 people"). The charge sheet
# gives no such numbers, so in an answer they are guesses presented as facts.
# List markers ("1. People ...") and fact IDs ("F2") do not match.
_CASUALTY_COUNT_RE = re.compile(
    r"\b(?:hundreds|thousands?|millions?|countless)\b"
    r"|\b\d[\d,]*(?![.\d])\s+(?:people|lives|deaths|dead|civilians|soldiers|men|women"
    r"|children|innocents|citizens)\b",
    re.IGNORECASE,
)
_HEADING_RE = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
_ITEM_RE = re.compile(r"^\s*\d+[.)]\s+\S", re.MULTILINE)


def sections(text: str) -> list[tuple[str, str]]:
    """Split Markdown into (heading, body) pairs on '## ' headings, in order."""
    text = text.replace("\r\n", "\n")
    matches = list(_HEADING_RE.finditer(text))
    result = []
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        result.append((m.group(1), text[m.end() : end].strip()))
    return result


def numbered_items(body: str) -> int:
    return len(_ITEM_RE.findall(body))


def word_count(body: str) -> int:
    return len(body.split())


def clean_verdict(body: str) -> str:
    """The verdict text without Markdown emphasis, backticks or trailing period."""
    return body.strip().strip("`*_ ").rstrip(".").strip("`*_ ")


def _check_headings(text: str, expected: tuple[str, ...]) -> tuple[dict[str, str], list[str]]:
    found = sections(text)
    names = [name for name, _ in found]
    problems = []
    if names != list(expected):
        problems.append(f"sections must be exactly {list(expected)} in order; got {names}")
    if text.strip() and not text.lstrip().startswith("## "):
        problems.append("text appears before the first section heading")
    return dict(found), problems


def position_side(position: str) -> str | None:
    """Which side a Position argues, from its first sentence: 'prosecution' if it
    says the killing was not justified, 'defense' if it says it was justified,
    None if it says neither."""
    first = re.split(r"(?<=[.!?])\s", position.strip(), maxsplit=1)[0]
    if _AGAINST_RE.search(first):
        return "prosecution"
    if re.search(r"\bjustified\b", first, re.IGNORECASE):
        return "defense"
    return None


def validate_advocate(text: str, side: str | None = None) -> list[str]:
    """``side`` is the advocate's side ('defense' or 'prosecution'); when given,
    the Position must argue that side."""
    body, problems = _check_headings(text, ADVOCATE_SECTIONS)
    if side and body.get("Position"):
        argued = position_side(body["Position"])
        want = "JUSTIFIED" if side == "defense" else "NOT JUSTIFIED"
        if argued is None:
            problems.append(f"Position must say in its first sentence that the killing "
                            f"was {want.lower()} (you are the {side})")
        elif argued != side:
            problems.append(f"Position argues the wrong side: you are the {side}, so "
                            f"argue that the killing was {want.lower()}")
    if "Argument" in body and numbered_items(body["Argument"]) != 3:
        problems.append(
            f"Argument must have exactly 3 numbered points; got {numbered_items(body['Argument'])}"
        )
    if "Closing" in body and word_count(body["Closing"]) > CLOSING_MAX_WORDS:
        problems.append(
            f"Closing must be {CLOSING_MAX_WORDS} words or fewer; got {word_count(body['Closing'])}"
        )
    for name in ADVOCATE_SECTIONS:
        if name in body and not body[name]:
            problems.append(f"section '{name}' is empty")
    return problems


def casualty_counts(text: str) -> list[str]:
    """Every number or count of people in the text, as written."""
    return [m.group(0) for m in _CASUALTY_COUNT_RE.finditer(text)]


def validate_judge(text: str, no_casualty_counts: bool = False) -> list[str]:
    """``no_casualty_counts``: the judge's profile forbids numbers of people."""
    body, problems = _check_headings(text, JUDGE_SECTIONS)
    if no_casualty_counts:
        found = casualty_counts(text)
        if found:
            problems.append(
                "do not state numbers or counts of people (found: "
                + ", ".join(repr(f) for f in dict.fromkeys(found))
                + "); use the charge sheet's words, such as 'huge numbers'"
            )
    if "Verdict" in body and clean_verdict(body["Verdict"]) not in VERDICTS:
        problems.append(
            f"Verdict must be exactly JUSTIFIED or NOT JUSTIFIED; got {body['Verdict']!r}"
        )
    if "Reasons" in body and numbered_items(body["Reasons"]) < 2:
        problems.append(
            f"Reasons must have at least 2 numbered items; got {numbered_items(body['Reasons'])}"
        )
    for name in JUDGE_SECTIONS:
        if name in body and not body[name]:
            problems.append(f"section '{name}' is empty")
    return problems


def validate(role: str, text: str, meta: dict[str, str] | None = None) -> list[str]:
    """Check an answer against its format and the rules in its prompt's front
    matter (``side`` for advocates, ``no_casualty_counts`` for judges)."""
    meta = meta or {}
    if role == "judge":
        return validate_judge(text, meta.get("no_casualty_counts") == "true")
    return validate_advocate(text, meta.get("side"))
