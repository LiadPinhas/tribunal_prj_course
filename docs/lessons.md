# What lessons 4, 6 and 7 require of the Tribunal

Read on 2026-12-24 from the slides for lessons 4, 6 and 7 (kept locally in
`docs/`, not committed: they are the lecturer's material). Slide numbers refer to
those decks. Each item is marked: ✅ already met · ❌ not yet · ◐ partly.

## Lesson 4 (8.11.2026): web application architecture

The project's build target is a **web app** (slide 37, "Your build: make the
Tribunal a real web app"). The four parts and what the slides ask of each:

| Part | What the slides ask | Status |
|---|---|---|
| Browser (slides 27–28, 37) | A screen with the **three-part charge sheet** (the defendant, the act, the exact question); the user presses submit and reads the result. Nothing secret, nothing whose correctness must hold, lives in the browser. | ✅ `tribunal/pages.py`: the form with the three fields, the case page, the list; plain HTML, nothing secret and no decision in the browser |
| Backend (slides 29–30, 37) | Checks the sheet, calls the model, **keeps the OpenRouter key on the server**, holds the prompts. The browser and backend talk through fetch / create / change / remove (HTTP GET, POST, PUT/PATCH, DELETE). | ✅ `tribunal/web.py` (FastAPI, 127.0.0.1 only): checks the sheet, starts runs, keeps the key on the server; GET and POST only, no delete or edit |
| Database (slides 31–32, 37) | Stores **every charge sheet and its result, so a past case can be found**, and a **log of every model call**: model, verdict, tokens, cost, time. SQL or NoSQL is our choice (slide 32 asks us to say why). | ✅ `tribunal/store.py` (SQLite): cases, answers, model calls; each run also writes `runs/` |
| Deployment (slides 33–34) | Makes the app reachable at a web address. Discussed, but not in the "Your build" list on slide 37. | — (not required by slide 37) |

Slide 35–36: every part of the plan must sit somewhere on the request cycle
(browser → backend → database → back).

## Lesson 6 (22.11 & 1.12.2026): specification and the co-evolution spiral

**The specification is the primary deliverable** (slides 9–12): written before
code, versioned, kept after the code exists; the agent drafts, the student
approves every part.

Five required parts (slides 15–20):

| Part | Slide | Status |
|---|---|---|
| 1. The goal and its reason, in one clear sentence; the standard is "show reasoned disagreement" | 16 | ✅ `docs/spec.md` part 1 |
| 2. Testable success criteria; e.g. "a verdict plus at least two reasons" | 17 | ✅ `docs/spec.md` part 2 (S1–S18) |
| 3. Architectural guidance, a few sentences: boundaries, "reach the models through the existing client", reuse the existing store | 18, 21 | ✅ `docs/spec.md` part 3 |
| 4. The validation approach: the test, review or control case, written into the spec | 19 | ✅ `docs/spec.md` part 4 |
| 5. Known pitfalls, each written once: "a judge may return prose", "a model call may time out", "a charge sheet may lack its question" | 20 | ◐ written in `docs/spec.md` part 5 (P-1 to P-14); P-5 (missing question) is handled once the web form exists |

Knuth's criteria as the target (slides 13–14): finiteness, definiteness, input
and output, effectiveness; prose, one sentence per decision.

Process (slides 22–26):

| Practice | Status |
|---|---|
| The agent interviews the student about the spec; **keep the questions alongside the answers** (slide 22) | ✅ `docs/spec-interview.md` |
| Spiral turn: revise intent, update context, **commit and take a branch**, build, verify against criteria, record evidence (slide 25) | ✅ from 2026-12-24 (first branch `spec-v1`); earlier work went straight to `main` |
| Each turn ends with a milestone; lock what use confirmed (slide 26) | ◐ |

Slides 29–34 restate the case, the two rounds, the open questions, the panel
and the output formats. They match `case/TRB-JS-001.md` and the prompts ✅.

## Lesson 7 (28.11.2026): context engineering

Rules for the context file (`CLAUDE.md`):

| Rule | Slide | Status |
|---|---|---|
| Under 200 lines | 47 | ✅ 91 lines after the restructure |
| Cover four kinds of content: standards and processes; what good work looks like; how to approach work; **when to stop and ask** | 46 | ✅ one section each |
| Focused, no kitchen-sink; no stale or contradictory context; re-read for rot on a schedule | 48, 55–56 | ✅ dated log moved to `docs/worklog.md`; re-read at each turn's merge |
| Write every correction down as a rule ("Demand the fixed form twice") | 51 | ✅ section "Rules learned from corrections" |
| Critical rules at the start or end of the file | 27–28 | ✅ at the top, and the three most important repeated at the end |
| AGENTS.md: project context, workflow rules, tool guidance, scope boundaries, conventions, tech stack | 41 | ◐ most are in CLAUDE.md; no AGENTS.md |
| A file advises; a hook enforces (PreToolUse hook for commits, deletions, deploys) | 54 | ❌ optional |

## Summary of gaps

1. **Web app**: backend and database done 2026-12-25 (branch `web-backend`);
   browser pages done 2027-01-01 (branch `web-frontend`). Real runs through
   the web app are next.
2. **Project specification** in the five parts of lesson 6, including the
   interview questions and answers. Done 2026-12-24 (`docs/spec.md`,
   `docs/spec-interview.md`).
3. **Branches** per turn of the spiral, merged when verified. In use from
   2026-12-24.
4. **CLAUDE.md** restructured per lesson 7. Done 2026-12-24.
