# Specification interview

Lesson 6 (slide 22): write a short sketch of the intent, let the agent interview
you about it, answer each question, and keep the questions alongside the answers.
The agent (Claude) asked; the student answered. Held on 2026-12-24, after reading
lessons 4, 6 and 7 (see `docs/lessons.md`).

## The sketch the questions tested

> A local web app where you submit the TRB-JS-001 charge sheet, the 4 advocates
> and 3 judges run through the existing engine, and the page shows the 3 rulings
> side by side plus the budget; every case, result and model call is stored in a
> database so past cases can be reopened.

Proposed stack, accepted before the interview: FastAPI (backend), SQLite
(database), plain HTML and JavaScript (browser). No deployment to the internet:
lesson 4 slide 37 does not list it, and it would put the API key on a host.

## Round 1: goal and users

| # | Question | Options offered | Answer |
|---|---|---|---|
| 1 | Spec part 1, the goal: in one sentence, why are we building the Tribunal? | Show reasoned disagreement · Compare AI models · Both, disagreement first | **Show reasoned disagreement**: show how judges reasoning from different principles reach different, well-argued verdicts on the same facts, without merging them into one answer. |
| 2 | Who will use the web app? | Only me, on my computer · Me, plus showing it in class · Anyone on the internet | **Only me, on my computer**: runs locally at `localhost`, no login, no hosting; the API key never leaves the machine. |
| 3 | What may the user change in the charge sheet form? | 3 parts, pre-filled, editable · Fixed case, just a Run button · Any new case | **The 3 parts, pre-filled, editable**: defendant, act and exact question are pre-filled with TRB-JS-001 and can be edited; the agreed facts and rules stay fixed from the case file. |
| 4 | A run takes 4–20 minutes with free models. What should the browser do after Submit? | Progress page · Simple wait page · Keep the request open | **Progress page**: run in the background; the page shows each of the 7 agents as waiting / running / done / retried, and the result when ready. It can be closed and reopened. |

## Round 2: behaviour

| # | Question | Options offered | Answer |
|---|---|---|---|
| 5 | Which models can the user pick in the web app? | Pick a profile from a list · One fixed profile · Pick a model per agent | **Pick a profile from a list**: fake / single / split / multi from `config/models.toml`. `fake` tests the screens without spending requests. |
| 6 | What can the user do with past cases? | List and open; no delete · List, open and delete · Only the latest case | **List and open; no delete**: a list of past cases (date, profile, the 3 verdicts shown separately, status); opening one shows its full protocol and budget. Nothing is deleted, so the record stays honest. |
| 7 | What should the backend do when the form is missing something (e.g. an empty exact question)? | Refuse with a clear message · Fill in the default | **Refuse with a clear message**: do not start the run; say which field is missing or too long. No request is spent on a broken sheet. |
| 8 | What should happen to the `runs/` folders and the command line once the web app exists? | Keep both; web app adds the DB · Web app only | **Keep both**: keep `py -m tribunal run` and the committed `runs/` folders; every run, from the web or the command line, is also stored in the database. |

## Round 3: record, checks, stopping

| # | Question | Options offered | Answer |
|---|---|---|---|
| 9 | Should the SQLite database file be committed to git? | No; each run also writes `runs/` · Yes, commit the database file | **No**: the `.sqlite` file stays local and git-ignored. Every run also writes its readable `runs/` folder, which is committed. |
| 10 | How many successful runs per profile before drawing a conclusion in the model comparison? | At least 3 · At least 2 · Keep 1 | **At least 3 per profile.** |
| 11 | When must the agent stop and ask before acting? | Before a real model run · Before changing a prompt or the charge sheet · Before merging a branch · Before adding a dependency (multiple choice) | **None of these. In the student's words: "don't stop, just keep all sensitive data like API keys safe, and if you get to the OpenRouter limit or have any problem just tell me."** |

## What the answers decide

- Spec part 1 (goal): reasoned disagreement, never merged (Q1).
- Scope: local, single user, no deployment, no login (Q2).
- Input: three editable fields over a fixed case; invalid input is refused
  before any request is spent (Q3, Q7).
- Flow: background run with per-agent progress; profile chosen from a list (Q4, Q5).
- Record: database for lookup, committed `runs/` folders for the history; no
  deletion (Q6, Q8, Q9).
- Evidence: at least 3 successful runs per profile in the comparison (Q10).
- Agent autonomy: proceed without approvals; protect secrets; report limits and
  problems at once (Q11). Recorded in `CLAUDE.md`.
