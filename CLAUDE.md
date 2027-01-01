# CLAUDE.md — Tribunal

The Tribunal puts case TRB-JS-001 (was Jon Snow justified in killing Daenerys
Targaryen? HBO's *Game of Thrones* to S8E6) before 4 advocates and 3 judges, and
shows the judges' separate, reasoned verdicts. Goal: show reasoned disagreement,
never merged. Deadline 18 Jan 2027, 23:59 Israel; only the repo counts.

What to build is in **`docs/spec.md`** (criteria S1–S18, pitfalls P-1 to P-14).
The case is **`case/TRB-JS-001.md`**. Read both before changing behaviour.

## Rules that must never break

1. Advocates run separately, each with the charge sheet only. Judges run
   separately, each with the charge sheet and the 4 arguments.
   **No judge ever sees another judge's ruling.**
2. **No combined answer, summary, majority or vote count**, in any output or page.
3. A verdict is exactly `JUSTIFIED` or `NOT JUSTIFIED`.
4. Every model call goes through `ModelClient` (`tribunal/client.py`) and is
   logged: model, role, prompt and completion tokens, cost, latency, outcome.
5. **The API key stays in `.env`.** Never print, log, serve or commit it.

## Standards and processes

- Commit before every agent run. Messages are honest and atomic: say what
  changed and why; one change per commit. Failed runs are committed too.
- Work in turns (lesson 6): commit, take a branch, build, verify against
  `docs/spec.md`, record the evidence, merge into `main` with `--no-ff`.
- Never edit a prompt used in a run: add `<id>.v<N+1>.md`, keep the old one,
  log the reason in `prompts/README.md`.
- Change the spec before the code: new version line in its change log.
- All tests pass before every commit, with both `pytest` and `py -m pytest`.
- Add a line to `docs/worklog.md` for each step or decision.

## What good work looks like

- Each spec criterion has a test that names it; each gate fix has a regression
  test made from the real failure, which fails on the old code.
- Claims in docs are backed by a run folder, a log line or a test.
- Results are reported as they are: failures, flaws and chance effects
  included. One run proves little (spec P-12).

## How to approach work

- Read the spec criterion first; write the test; then the code.
- Use the `fake` profile for everything that does not need a real model.
- Real runs spend the free tier's **50 requests per day** (reset 00:00 UTC).
  Test only the models a run needs (1 request each); a run costs 7 or more.

## Rules learned from corrections

- Run tests with plain `pytest` too (`py -m pytest` hid a broken import path).
- Checks on wording skip identifiers in code spans (`lfm-3-1.7b` is not "3-1").
- Save each answer when it arrives; a late failure must not lose earlier work.
- On the daily-cap 429, stop at once; on a busy-model 429, wait and retry.
- Check content, not only form: the advocate's side, invented numbers.
- Before committing a run folder, search it for `sk-or`.
- `git add` only the files of this change; check `git status` first (a staged
  deletion once rode along in an unrelated commit).

## When to stop and ask

The student's rule (spec interview Q11): **do not stop for approval**. Proceed
with real runs, prompt versions, merges and dependencies. Always keep secrets
safe, and **tell the student at once** on the OpenRouter limit or any problem,
saying what was and was not done.

## Commands

| Task | Command |
|---|---|
| Set up | `py -m venv .venv`, `.venv\Scripts\activate`, `pip install -r requirements.txt` |
| Tests | `pytest` (also run on every push by `.github/workflows/tests.yml`) |
| Web app | `py -m tribunal serve` → http://127.0.0.1:8000 (one run at a time) |
| Dry run (free) | `py -m tribunal run` → `runs/_fake/` (git-ignored) |
| Real run | `py -m tribunal run --profile single\|split\|multi` (refuses uncommitted changes) |

## Where things are

| Path | Contents |
|---|---|
| `docs/spec.md` | What to build: goal, criteria, architecture, validation, pitfalls |
| `case/TRB-JS-001.md` | The charge sheet: facts F1–F8, questions, rules, output formats |
| `prompts/` | 7 versioned agent prompts; rules and change log in its README |
| `config/models.toml` | Model profiles: `fake`, `single`, `split`, `multi` |
| `tribunal/` | `client` (model calls), `formats` (answer checks), `run` (order, isolation, observer), `report` (protocol, budget), `charge` (form fields), `store` (SQLite), `web` (FastAPI routes), `pages` (HTML pages), `config`, `prompts` |
| `data/` | Local SQLite database (git-ignored) |
| `runs/` | One committed folder per real run |
| `tests/` | Verification gates; `fixtures/` holds real failed answers |
| `docs/` | `comparison.md`, `requirements.md`, `lessons.md`, `spec-interview.md`, `worklog.md` |

## Repeated, because they matter most

**No judge sees another's ruling. No vote count. The key never leaves `.env`.**
