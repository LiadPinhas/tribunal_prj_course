"""Render the two outputs of a run: the protocol and the budget.

The protocol reports each judge's ruling separately and side by side. By design
it contains no combined answer, summary, majority or vote count (charge sheet
P4, acceptance criterion A8); ``check_protocol_frame`` enforces that.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from tribunal.client import CallRecord
from tribunal.formats import JUDGE_SECTIONS, clean_verdict, sections
from tribunal.prompts import Prompt


@dataclass(frozen=True)
class AgentResult:
    prompt: Prompt
    model: str
    text: str
    attempts: int


# Words and patterns that would turn separate rulings into a combined result.
AGGREGATION_PATTERNS = [
    r"\bmajority\b",
    r"\bvotes?\b",
    r"\bconsensus\b",
    r"\bunanimous(ly)?\b",
    r"\btally\b",
    r"\boverall (verdict|result|ruling)\b",
    r"\bcombined (verdict|answer|ruling|result)\b",
    r"\bfinal verdict\b",
    r"\b[0-3]\s*(?:-|–|to)\s*[0-3]\b",  # "2-1", "2 to 1"
]


def aggregation_problems(frame: str) -> list[str]:
    """Aggregation wording in a frame (a protocol or a page with the agents'
    words and identifiers blanked out): charge sheet A8, spec S12."""
    return [
        f"wording matches aggregation pattern {pat!r}"
        for pat in AGGREGATION_PATTERNS
        if re.search(pat, frame, flags=re.IGNORECASE)
    ]


def _demote(text: str) -> str:
    """Push an agent's '## ' headings down two levels so they nest in the report."""
    return re.sub(r"^(#+)", r"\1##", text.strip(), flags=re.MULTILINE)


def _cell(text: str, limit: int = 160) -> str:
    one_line = " ".join(text.split()).replace("|", "\\|")
    return one_line if len(one_line) <= limit else one_line[: limit - 1].rstrip() + "…"


def _label(p: Prompt) -> str:
    if p.role == "judge":
        return f"{p.name} — {p.meta.get('principle', '')}"
    return f"{p.name} ({p.meta.get('side', '')})"


def render_protocol(meta: dict, arguments: list[AgentResult], rulings: list[AgentResult]) -> str:
    out = [
        "# Protocol — Case TRB-JS-001",
        "",
        f"- Run: `{meta['run_id']}`",
        f"- Profile: `{meta['profile']}` (backend: `{meta['backend']}`)",
        f"- Commit: `{meta.get('commit', 'unknown')}`",
        "",
        "Question: was Jon Snow justified in killing Daenerys Targaryen on purpose,",
        "judged by what he knew at that moment?",
        "",
        "Each judge ruled alone, without seeing any other judge's ruling. The three",
        "rulings are reported separately, as given. They are not merged or counted.",
        "",
        "## Rulings side by side",
        "",
    ]
    parsed = [dict(sections(r.text)) for r in rulings]
    out.append("| | " + " | ".join(_label(r.prompt) for r in rulings) + " |")
    out.append("|---" * (len(rulings) + 1) + "|")
    out.append("| **Verdict** | " + " | ".join(
        f"**{clean_verdict(p.get('Verdict', ''))}**" for p in parsed) + " |")
    out.append("| **Main principle** | " + " | ".join(
        _cell(p.get("Main principle", "")) for p in parsed) + " |")
    out.append("| Model | " + " | ".join(f"`{r.model}`" for r in rulings) + " |")
    out.append("| Prompt | " + " | ".join(
        f"`{r.prompt.path.name}`" for r in rulings) + " |")
    out.append("")
    for r in rulings:
        out += [f"## {_label(r.prompt)}", "", _demote(r.text), ""]
    out += ["## Appendix: the four advocate arguments", ""]
    for a in arguments:
        out += [
            f"### {_label(a.prompt)}",
            "",
            f"Model: `{a.model}` · Prompt: `{a.prompt.path.name}`",
            "",
            _demote(a.text),
            "",
        ]
    return "\n".join(out).rstrip() + "\n"


def _neutral(result: AgentResult) -> AgentResult:
    """The same result with every section body replaced by a placeholder, keeping
    only the verdict. Used to check the protocol's own wording."""
    parts = []
    for name, body in sections(result.text):
        keep = clean_verdict(body) if name == "Verdict" else "…"
        parts.append(f"## {name}\n{keep}")
    return AgentResult(result.prompt, result.model, "\n\n".join(parts), result.attempts)


def check_protocol_frame(meta: dict, arguments: list[AgentResult],
                         rulings: list[AgentResult]) -> list[str]:
    """Problems with the protocol's own wording and structure (not the agents' words).

    Agents may legitimately discuss, say, 'the tyranny of the majority'. What must
    never happen is the report itself adding a combined result. So the check renders
    the protocol with the agents' text blanked out and searches what is left.
    """
    frame = render_protocol(meta, [_neutral(a) for a in arguments],
                            [_neutral(r) for r in rulings])
    # Identifiers in `code` spans (model ids, prompt files, run id, commit) are
    # labels, not wording: e.g. the model "liquid/lfm-3-1.7b" contains "3-1",
    # which would otherwise look like a vote score.
    frame = re.sub(r"`[^`\n]*`", "`id`", frame)
    problems = [f"protocol {p}" for p in aggregation_problems(frame)]
    if len(rulings) != 3:
        problems.append(f"protocol must report 3 rulings; got {len(rulings)}")
    if len({r.prompt.id for r in rulings}) != len(rulings):
        problems.append("a judge appears more than once")
    for r in rulings:
        names = [n for n, _ in sections(r.text)]
        if names != list(JUDGE_SECTIONS):
            problems.append(f"{r.prompt.id}: ruling sections are {names}")
    return problems


def budget_rows(records: list[CallRecord], order: list[AgentResult]) -> list[dict]:
    rows = []
    for result in order:
        mine = [r for r in records if r.agent_id == result.prompt.id]
        rows.append({
            "agent": result.prompt.name,
            "agent_id": result.prompt.id,
            "role": result.prompt.role,
            "model": result.model,
            "calls": len(mine),
            "prompt_tokens": sum(r.prompt_tokens for r in mine),
            "completion_tokens": sum(r.completion_tokens for r in mine),
            "total_tokens": sum(r.prompt_tokens + r.completion_tokens for r in mine),
            "cost_usd": round(sum(r.cost_usd for r in mine), 6),
            "latency_s": round(sum(r.latency_s for r in mine), 3),
        })
    return rows


def render_budget(meta: dict, rows: list[dict]) -> str:
    total = {k: sum(r[k] for r in rows)
             for k in ("calls", "prompt_tokens", "completion_tokens", "total_tokens",
                       "cost_usd", "latency_s")}
    out = [
        "# Budget — Case TRB-JS-001",
        "",
        f"- Run: `{meta['run_id']}`",
        f"- Profile: `{meta['profile']}` (backend: `{meta['backend']}`)",
        "",
        "Tokens and cost include every call, also retries after a format error.",
        "",
        "| Agent | Role | Model | Calls | Prompt tokens | Completion tokens | Total tokens "
        "| Cost (USD) | Latency (s) |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for r in rows:
        out.append(
            f"| {r['agent']} | {r['role']} | `{r['model']}` | {r['calls']} | "
            f"{r['prompt_tokens']:,} | {r['completion_tokens']:,} | {r['total_tokens']:,} | "
            f"{r['cost_usd']:.6f} | {r['latency_s']:.1f} |"
        )
    out.append(
        f"| **Total** | | | **{total['calls']}** | **{total['prompt_tokens']:,}** | "
        f"**{total['completion_tokens']:,}** | **{total['total_tokens']:,}** | "
        f"**{total['cost_usd']:.6f}** | **{total['latency_s']:.1f}** |"
    )
    return "\n".join(out) + "\n"
