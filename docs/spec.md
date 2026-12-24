# Tribunal specification

| Field | Value |
|---|---|
| Version | 1.0 (2026-12-24) |
| Sources | `case/TRB-JS-001.md` (the charge sheet), `docs/spec-interview.md` (the student's decisions), `docs/lessons.md` (what lessons 4, 6, 7 require) |
| Form | The five parts of lesson 6 (slides 15–20), written as prose, one sentence per decision |

This specification is the primary work product. When the code and this file
disagree, fix this file first and then rebuild the code. Change it only by a new
version with a line in the change log at the end.

---

## 1. The goal and its reason

Build a local web app that puts the Tribunal's case before 4 advocates and 3
judges and shows the judges' rulings side by side.

**The reason:** to show how judges reasoning from different principles reach
different, well-argued verdicts on the same facts, without ever merging them
into one answer.

When a question comes up that this file does not settle, choose the answer that
keeps the disagreement visible and reasoned. For example: show every ruling in
full rather than shorten one; never rank, count or summarise the verdicts.

## 2. Testable success criteria

Each criterion can be confirmed by a test or by looking at one screen. The IDs
are cited by the tests.

### 2.1 The run (already met by the engine)

- **S1.** A run calls the 4 advocates, each separately, with the charge sheet
  only; then the 3 judges, each separately, with the charge sheet and the 4
  arguments.
- **S2.** No judge's input contains any other judge's ruling.
- **S3.** Every advocate answer has the five sections of charge sheet 7.1 in
  order, exactly three numbered points, a closing of 120 words or fewer, and a
  Position that argues its own side in the first sentence.
- **S4.** Every judge answer has the five sections of charge sheet 7.2 in order,
  a verdict of exactly `JUSTIFIED` or `NOT JUSTIFIED`, and at least two numbered
  reasons.
- **S5.** An answer that breaks S3 or S4 gets exactly one retry with the
  problems listed; a second failure stops the run and records why.
- **S6.** Every model call is logged with model, role, prompt tokens,
  completion tokens, cost, latency and outcome.

### 2.2 The web app (new)

- **S7.** The home page shows a form with three fields, the defendant, the act
  and the exact question, pre-filled with the TRB-JS-001 values, and a list to
  choose the model profile (`fake`, `single`, `split`, `multi`).
- **S8.** Submitting the form with any field empty, or longer than its limit
  (defendant 200 characters, act 1,000, question 500), starts no run and spends
  no model request; the page names each field that is wrong.
- **S9.** Submitting a valid form starts the run in the background and opens the
  case's page at once, without waiting for the run.
- **S10.** The case page shows each of the 7 agents with its state (waiting,
  running, done, retried, failed) and updates by itself while the run lasts.
  It can be closed and reopened at any time.
- **S11.** When the run ends, the case page shows the 3 rulings side by side,
  each in full, then the budget: tokens for each of the 7 agents and the total
  cost.
- **S12.** The case page shows no combined answer, summary, majority or vote
  count, by the same check as the protocol (charge sheet A8).
- **S13.** A failed run's page says which agent failed and why, and still shows
  every answer received before the failure.
- **S14.** A list page shows every past case, newest first, with date, profile,
  status and the 3 verdicts shown separately, one per judge. Each opens its case
  page. No page offers to delete or edit a case.
- **S15.** Every case, its answers and every model call are stored in the
  database, so a case can be found and reopened after the server restarts.
- **S16.** Every run, from the web or the command line, also writes its
  `runs/<run id>/` folder as today.
- **S17.** The API key never appears in any page, any response, the database or
  any committed file.

### 2.3 The evidence

- **S18.** The model comparison (`docs/comparison.md`) rests on at least 3
  successful runs per profile (`single`, `split`, `multi`).

## 3. Architectural guidance

The app runs only on the student's computer and listens only on `127.0.0.1`;
there is no login and no deployment. The browser holds no secrets and makes no
decision that must hold: it sends the three fields and shows what the backend
returns. The backend (FastAPI) checks the form, starts runs and serves pages; it
reaches the models only through the existing `ModelClient` and the existing run
logic in `tribunal/run.py`, never by calling OpenRouter itself. The database is
SQLite, because cases, answers and calls are linked records with a fixed shape;
its file is local and git-ignored. The charge sheet given to the agents is
`case/TRB-JS-001.md` with the three form fields put in place of the case record's
defendant, "what happened" and question; the agreed facts, open questions, rules
and output formats stay as they are. Everything else about the interior design
is left to the implementer.

## 4. The validation approach

The checks are written before the code they check, and all must pass before a
commit and on every push (GitHub Actions).

- **Unit and integration tests** (`pytest`) cover S1–S17, each test naming its
  criterion. Web tests drive the app through FastAPI's test client with the
  `fake` profile, so they need no key and spend no request.
- **The control case** is a full run of the `fake` profile through the web app:
  submit the form, watch the case page reach "done", see the 3 rulings and the
  budget, find the case in the list, restart the server and open it again.
- **Negative cases** are tested on purpose: an empty question (S8), an answer in
  prose (S5), a ruling leaked into a judge's input (S2), a tally added to the
  page (S12), a failure after some answers (S13), the key placed in the
  environment and searched for in every response and the database (S17).
- **Real runs** confirm what tests cannot: a run of each profile through the web
  app, recorded in `runs/` and counted toward S18.
- **Every gate fix gets a regression test** made from the real failure, and the
  test must fail on the old code.

## 5. Known pitfalls

Each was met in this project or named in lesson 6. The code must handle each
one, and each has a test.

- **P-1. A model returns prose instead of the fixed form.** Validate every answer;
  retry once with the problems listed; stop after the second failure.
- **P-2. A model call times out or returns a server error** (seen: 504 at
  OpenRouter). Treat it as a failed attempt and retry once.
- **P-3. A free model is busy** (429 "rate-limited upstream"). Wait 15, 30, then
  60 seconds and try again before failing.
- **P-4. The free tier's daily cap is reached** (429 "free-models-per-day", 50
  requests). Stop at once, without retrying, and say when it resets.
- **P-5. A charge sheet lacks its question**, or another field is empty or too
  long. Refuse before any request is spent (S8).
- **P-6. An advocate argues the other side** (seen: a 1.7B model as Grey Worm).
  The side check in S3 rejects it.
- **P-7. An agent invents numbers of people** ("thousands", "millions"). The
  charge sheet has none. Prompts with `no_casualty_counts: true` are checked
  for them.
- **P-8. A check is fooled by an identifier** (seen: the model id
  `lfm-3-1.7b` read as a "3-1" vote score). Checks on wording skip identifiers.
- **P-9. A late failure loses earlier answers.** Save each answer as soon as it
  passes its check.
- **P-10. A model is very slow** (seen: 857 s for one answer). The web request
  must not wait for the run (S9); the progress page shows which agent is slow.
- **P-11. A smaller model is not cheaper**: hidden reasoning tokens raised
  completion tokens about 5×. Judge cost by the logged tokens, not by model size.
- **P-12. One run proves little**: a verdict changed between runs with the same
  judge model and prompt. Draw conclusions only from at least 3 runs (S18).
- **P-13. Two runs at once** would share the daily request cap and the server.
  Start a new run only when no other run is in progress; say so on the form.
- **P-14. The key leaks** into a page, a log or a commit. Keep it in `.env` and
  the server's environment only (S17); search run folders for it before every
  commit.

## Change log

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-24 | First version, from the spec interview and lessons 4, 6, 7. |
