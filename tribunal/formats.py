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


def validate_judge(text: str) -> list[str]:
    body, problems = _check_headings(text, JUDGE_SECTIONS)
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


def validate(role: str, text: str, side: str | None = None) -> list[str]:
    return validate_judge(text) if role == "judge" else validate_advocate(text, side)
