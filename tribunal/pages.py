"""The browser pages (spec S7-S14), rendered on the server as plain HTML.

There is no JavaScript: the form is an ordinary HTML form, and the case page
reloads itself every few seconds while its run lasts (S10). Every piece of text
that comes from the form, a model or the database is escaped, so it can never
become markup.

By design no page combines the rulings: each judge's verdict is shown in its own
column or cell, and no page counts, ranks or summarises them (S12, charge sheet
A8). ``case_page_frame`` renders the case page with the agents' words and the
form's text blanked out, so the page's own wording can be checked.
"""

from __future__ import annotations

import copy
import re
from html import escape

from tribunal.formats import sections
from tribunal.prompts import JUDGE_IDS, load

REFRESH_SECONDS = 3

STATE_WORDS = {
    "waiting": "waiting",
    "running": "running…",
    "done": "done",
    "retried": "done after a retry",
    "failed": "failed",
}
STATUS_WORDS = {
    "queued": "waiting to start",
    "running": "running",
    "ok": "finished",
    "failed": "stopped: a step failed",
}
FIELD_LABELS = {
    "defendant": "Defendant",
    "act": "The act (what happened)",
    "question": "The exact question",
}

CSS = """
:root { --ink:#1d2330; --muted:#5b6475; --line:#d8dce4; --bg:#f7f8fa; --card:#fff;
        --accent:#2f4a7a; --bad:#a32020; --ok:#1f6b3a; }
* { box-sizing: border-box; }
body { margin:0; font:16px/1.5 system-ui, -apple-system, "Segoe UI", sans-serif;
       color:var(--ink); background:var(--bg); }
header.top { background:var(--accent); color:#fff; padding:.8rem 1.5rem; display:flex;
             gap:1.5rem; align-items:baseline; }
header.top a { color:#fff; }
header.top .brand { font-weight:700; font-size:1.15rem; text-decoration:none; }
main { max-width:1200px; margin:0 auto; padding:1.5rem; }
h1 { font-size:1.5rem; margin:.2rem 0 1rem; }
h2 { font-size:1.2rem; margin:2rem 0 .6rem; border-bottom:1px solid var(--line);
     padding-bottom:.3rem; }
h3 { font-size:1.05rem; margin:0 0 .4rem; }
h4 { font-size:.9rem; text-transform:uppercase; letter-spacing:.04em; color:var(--muted);
     margin:1rem 0 .2rem; }
.muted { color:var(--muted); }
code { font-size:.85em; background:#eef0f4; padding:.05em .3em; border-radius:3px; }
label { display:block; font-weight:600; margin-top:1rem; }
input[type=text], textarea, select { width:100%; font:inherit; padding:.45rem .55rem;
    border:1px solid var(--line); border-radius:4px; background:#fff; }
textarea { min-height:7rem; resize:vertical; }
button { margin-top:1.2rem; font:inherit; font-weight:600; padding:.55rem 1.4rem;
         border:0; border-radius:4px; background:var(--accent); color:#fff; cursor:pointer; }
.error { color:var(--bad); margin:.25rem 0 0; }
.notice { border:1px solid var(--line); border-left:4px solid var(--accent);
          background:var(--card); padding:.7rem 1rem; margin:1rem 0; }
.notice.bad, #failure { border-left-color:var(--bad); }
#failure { border:1px solid var(--line); border-left:4px solid var(--bad);
           background:var(--card); padding:.7rem 1rem; margin:1rem 0; }
table { border-collapse:collapse; width:100%; background:var(--card); }
th, td { text-align:left; padding:.4rem .6rem; border-bottom:1px solid var(--line);
         vertical-align:top; }
th { font-size:.85rem; color:var(--muted); font-weight:600; }
td.num, th.num { text-align:right; font-variant-numeric:tabular-nums; }
tr.state-running td { background:#fff8e0; }
tr.state-failed td { background:#fdecec; }
.state { font-weight:600; }
.state-done .state, .state-retried .state { color:var(--ok); }
.state-failed .state { color:var(--bad); }
dl.charge { display:grid; grid-template-columns:max-content 1fr; gap:.3rem 1rem;
            background:var(--card); border:1px solid var(--line); padding:.8rem 1rem; }
dl.charge dt { font-weight:600; }
dl.charge dd { margin:0; white-space:pre-wrap; }
.rulings { display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:1rem; }
.arguments { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:1rem; }
article { background:var(--card); border:1px solid var(--line); border-radius:6px;
          padding:1rem; }
.verdict-line { font-size:1.15rem; font-weight:700; margin:.2rem 0 .4rem; }
.body { white-space:pre-wrap; }
@media (max-width: 900px) { .rulings, .arguments { grid-template-columns:1fr; } }
"""


def _page(title: str, body: str, refresh: bool = False) -> str:
    meta = (f'<meta http-equiv="refresh" content="{REFRESH_SECONDS}">\n' if refresh else "")
    return (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"{meta}<title>{escape(title)} · Tribunal</title>\n<style>{CSS}</style>\n</head>\n"
        "<body>\n<header class=\"top\"><a class=\"brand\" href=\"/\">Tribunal</a>"
        '<a href="/">New case</a><a href="/cases">Past cases</a></header>\n'
        f"<main>\n{body}\n</main>\n</body>\n</html>\n"
    )


def _when(stamp: str) -> str:
    """'2027-01-01T14:38:40' -> '2027-01-01 14:38'."""
    return escape(stamp.replace("T", " ")[:16])


def _judge_label(agent_id: str) -> str:
    p = load(agent_id)
    return f"{p.name} — {p.meta.get('principle', '')}"


def _answer(text: str) -> str:
    """An agent's answer in full, one block per section."""
    parts = sections(text)
    if not parts:
        return f'<div class="body">{escape(text.strip())}</div>'
    return "\n".join(f"<h4>{escape(name)}</h4>\n<div class=\"body\">{escape(body.strip())}</div>"
                     for name, body in parts)


# ---- the form (S7, S8, P-13) ---------------------------------------------------

def form_page(fields: dict, limits: dict, profiles: list[str], selected: str = "fake",
              errors: dict | None = None, message: str = "",
              running_case: int | None = None) -> str:
    errors = errors or {}

    def error(name: str) -> str:
        if name not in errors:
            return ""
        return f'<p class="error" id="error-{name}">{escape(errors[name])}</p>'

    parts = ["<h1>Put the case before the Tribunal</h1>",
             '<p class="muted">Four advocates argue the case, then three judges rule on it, '
             "each alone. Each ruling is shown in full, side by side.</p>"]
    if running_case is not None:
        parts.append(f'<p class="notice">Case {running_case} is still running: '
                     f'<a href="/cases/{running_case}">follow it here</a>. '
                     "A new case can start when it ends.</p>")
    if message:
        parts.append(f'<p class="notice bad">{escape(message)}</p>')
    if errors:
        parts.append('<p class="notice bad">The case was not started. '
                     "Correct the fields marked below.</p>")
    parts.append('<form method="post" action="/">')
    for name in ("defendant", "act", "question"):
        value = escape(str(fields.get(name, "")))
        limit = limits[name]
        parts.append(f'<label for="{name}">{FIELD_LABELS[name]} '
                     f'<span class="muted">(up to {limit} characters)</span></label>')
        if name == "defendant":
            parts.append(f'<input type="text" id="{name}" name="{name}" '
                         f'maxlength="{limit}" value="{value}">')
        else:
            rows = 6 if name == "act" else 3
            parts.append(f'<textarea id="{name}" name="{name}" maxlength="{limit}" '
                         f'rows="{rows}">{value}</textarea>')
        parts.append(error(name))
    parts.append('<label for="profile">Model profile</label><select id="profile" name="profile">')
    for p in profiles:
        sel = " selected" if p == selected else ""
        parts.append(f'<option value="{escape(p)}"{sel}>{escape(p)}</option>')
    parts.append("</select>")
    parts.append(error("profile"))
    parts.append('<p class="muted"><code>fake</code> uses canned answers and spends no '
                 "model request; the others call free models on OpenRouter "
                 "(a run uses 7 requests or more of the 50 a day).</p>")
    parts.append('<button type="submit">Start the case</button></form>')
    return _page("New case", "\n".join(p for p in parts if p))


# ---- one case (S9-S13) ---------------------------------------------------------

def case_page(case: dict) -> str:
    live = case["status"] in ("queued", "running")
    cid = case["id"]
    out = [f"<h1>Case {cid}</h1>",
           f'<p>Status: <strong id="status">{escape(STATUS_WORDS.get(case["status"], case["status"]))}'
           f"</strong> · profile <code>{escape(case['profile'])}</code> · started "
           f"{_when(case['created'])}"
           + (f" · ended {_when(case['finished'])}" if case.get("finished") else "")
           + (f" · run <code>{escape(case['run_id'])}</code>" if case.get("run_id") else "")
           + (f" · commit <code>{escape(case['commit_hash'])}</code>"
              if case.get("commit_hash") else "")
           + "</p>"]
    if live:
        out.append(f'<p class="muted">This page reloads itself every {REFRESH_SECONDS} '
                   "seconds while the run lasts. You can close it and come back later.</p>")

    out.append('<dl class="charge">'
               f"<dt>Defendant</dt><dd>{escape(case['defendant'])}</dd>"
               f"<dt>The act</dt><dd>{escape(case['act'])}</dd>"
               f"<dt>The question</dt><dd>{escape(case['question'])}</dd></dl>")

    if case["status"] == "failed":
        failed = [a for a in case["agents"] if a["state"] == "failed"]
        who = (f"The step that failed: <strong>{escape(failed[0]['label'])}</strong> "
               f"(<code>{escape(failed[0]['model'])}</code>)."
               if failed else "The run stopped before any agent failed.")
        out.append('<section id="failure"><h3>The run stopped</h3>'
                   f"<p>{who}</p><p>Reason: {escape(case['error'])}</p>"
                   "<p>Every answer received before the failure is shown below.</p></section>")

    out.append("<h2>The agents</h2><table><thead><tr><th>Agent</th><th>Model</th>"
               "<th>Prompt</th><th>State</th><th class=\"num\">Attempts</th></tr></thead><tbody>")
    for a in case["agents"]:
        out.append(f'<tr id="agent-{escape(a["agent_id"])}" class="state-{escape(a["state"])}">'
                   f"<td>{escape(a['label'])}</td><td><code>{escape(a['model'])}</code></td>"
                   f"<td><code>{escape(a['prompt_file'])}</code></td>"
                   f'<td class="state">{escape(STATE_WORDS.get(a["state"], a["state"]))}</td>'
                   f'<td class="num">{a["attempts"]}</td></tr>')
    out.append("</tbody></table>")

    rulings = [r for r in case["rulings"] if r["text"]]
    if rulings:
        out.append("<h2>The rulings</h2>"
                   '<p class="muted">Each judge ruled alone, without seeing the others. '
                   "The rulings are shown side by side and are not combined.</p>"
                   '<div class="rulings">')
        for r in rulings:
            out.append(f'<article class="ruling" id="ruling-{escape(r["agent_id"])}">'
                       f"<h3>{escape(r['label'])}</h3>"
                       f'<p class="verdict-line">{escape(r["verdict"] or "(no verdict)")}</p>'
                       f'<p class="muted"><code>{escape(r["model"])}</code></p>'
                       f"{_answer(r['text'])}</article>")
        out.append("</div>")

    arguments = [a for a in case["arguments"] if a["text"]]
    if arguments:
        out.append("<h2>The arguments</h2>"
                   '<p class="muted">Each advocate saw only the charge sheet.</p>'
                   '<div class="arguments">')
        for a in arguments:
            out.append(f'<article class="argument" id="argument-{escape(a["agent_id"])}">'
                       f"<h3>{escape(a['label'])}</h3>"
                       f'<p class="muted"><code>{escape(a["model"])}</code></p>'
                       f"{_answer(a['text'])}</article>")
        out.append("</div>")

    budget = case["budget"]
    out.append('<section id="budget"><h2>The budget</h2><table><thead><tr><th>Agent</th>'
               '<th>Model</th><th class="num">Calls</th><th class="num">Prompt tokens</th>'
               '<th class="num">Completion tokens</th><th class="num">Total tokens</th>'
               '<th class="num">Cost (USD)</th><th class="num">Time (s)</th></tr></thead><tbody>')
    for row in budget["rows"]:
        out.append(f'<tr class="budget-row"><td>{escape(row["agent"])}</td>'
                   f"<td><code>{escape(row['model'])}</code></td>"
                   f'<td class="num">{row["calls"]}</td>'
                   f'<td class="num">{row["prompt_tokens"]:,}</td>'
                   f'<td class="num">{row["completion_tokens"]:,}</td>'
                   f'<td class="num">{row["total_tokens"]:,}</td>'
                   f'<td class="num">{row["cost_usd"]:.6f}</td>'
                   f'<td class="num">{row["latency_s"]:.1f}</td></tr>')
    out.append(f'</tbody><tfoot><tr><th colspan="5">Total tokens</th>'
               f'<th class="num">{budget["total_tokens"]:,}</th><th></th><th></th></tr>'
               f'<tr><th colspan="6">Total cost</th>'
               f'<th class="num">{budget["total_cost_usd"]:.6f}</th>'
               f'<th class="num">{budget["total_latency_s"]:.1f}</th></tr></tfoot></table>'
               "</section>")
    return _page(f"Case {cid}", "\n".join(out), refresh=live)


def case_page_frame(case: dict) -> str:
    """The case page with every agent's words and the form's text blanked out,
    and identifiers in <code> replaced: what is left is the page's own wording,
    which must carry no combined result (S12)."""
    neutral = copy.deepcopy(case)
    for key in ("defendant", "act", "question", "error"):
        neutral[key] = "TEXT" if neutral.get(key) else ""
    for a in neutral["agents"] + neutral["arguments"]:
        if a["text"]:
            a["text"] = "\n".join(f"## {name}\nTEXT" for name, _ in sections(a["text"])) or "TEXT"
    for r in neutral["rulings"]:
        if r["text"]:
            r["text"] = "\n".join(f"## {name}\nTEXT" for name, _ in sections(r["text"])) or "TEXT"
    return re.sub(r"<code>[^<]*</code>", "<code>id</code>", case_page(neutral))


# ---- the list (S14) --------------------------------------------------------------

def list_page(cases: list[dict]) -> str:
    out = ["<h1>Past cases</h1>"]
    if not cases:
        out.append('<p class="muted">No case yet. <a href="/">Start one</a>.</p>')
        return _page("Past cases", "\n".join(out))
    out.append('<p class="muted">Newest first. Each judge\'s verdict is shown in its own '
               "column. Cases are kept as they happened.</p>")
    heads = "".join(f"<th>{escape(_judge_label(j))}</th>" for j in JUDGE_IDS)
    out.append("<table><thead><tr><th>Case</th><th>Started</th><th>Profile</th>"
               f"<th>Status</th><th>Question</th>{heads}</tr></thead><tbody>")
    for c in cases:
        cells = "".join(f'<td class="verdict" data-judge="{j}">{escape(c["verdicts"].get(j, ""))}'
                        "</td>" for j in JUDGE_IDS)
        out.append(f'<tr id="case-{c["id"]}"><td><a href="/cases/{c["id"]}">Case {c["id"]}</a></td>'
                   f"<td>{_when(c['created'])}</td><td><code>{escape(c['profile'])}</code></td>"
                   f"<td>{escape(STATUS_WORDS.get(c['status'], c['status']))}</td>"
                   f"<td>{escape(c['question'])}<br><span class=\"muted\">"
                   f"{escape(c['defendant'])}</span></td>{cells}</tr>")
    out.append("</tbody></table>")
    return _page("Past cases", "\n".join(out))


def not_found_page() -> str:
    return _page("No such case", '<h1>No such case</h1><p><a href="/cases">See the past '
                 "cases</a>.</p>")
