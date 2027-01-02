# Tribunal: Case TRB-JS-001

![tests](https://github.com/LiadPinhas/tribunal_prj_course/actions/workflows/tests.yml/badge.svg)

An app that puts a hard decision from a well-known story before 7 AI agents and
returns separate, reasoned verdicts.

**The case:** was Jon Snow justified in killing Daenerys Targaryen
(*Game of Thrones*, up to Season 8, Episode 6)?

## How it works

1. **Input:** the charge sheet (`case/TRB-JS-001.md`).
2. **4 advocates** argue separately, each from the same charge sheet:
   - Defense: Jon Snow, Tyrion Lannister
   - Prosecution: Daenerys Targaryen, Grey Worm
3. **3 judges** each read the charge sheet and all 4 arguments, then rule
   separately, each from different principles:
   - Judge A: Duty and Right (based on Kant)
   - Judge B: Harm and Liberty (based on Mill)
   - Judge C: Power and Responsibility (based on Arendt)

   No judge sees another judge's ruling.
4. **Output:**
   - **Protocol:** each judge's verdict (`JUSTIFIED` or `NOT JUSTIFIED`) and
     reasons, side by side. There is no combined answer, majority or vote count.
   - **Budget:** tokens used by each of the 7 agents, and the run's total cost.

## Setup

Requires Python 3.12 or newer.

```bash
py -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your OpenRouter API key (needed only for
real model runs; tests use a fake model).

## Run the tests

```bash
pytest
```

## Run the web app

```bash
py -m tribunal serve
```

Then open http://127.0.0.1:8000. The app runs only on your computer (it
listens on 127.0.0.1) and keeps the API key on the server side.

| Page | What it shows |
|---|---|
| `/` | The form: defendant, act and exact question, pre-filled with case TRB-JS-001, and the model profile. A wrong field is named; only one case runs at a time. |
| `/cases/{id}` | One case: the 7 agents and their state (reloads itself every 3 seconds while the run lasts), then the 3 rulings in full, side by side, the 4 arguments, and the budget. A failed case names the agent that failed and why. |
| `/cases` | Past cases, newest first, with each judge's verdict in its own column |

The pages are plain HTML rendered by the server, with no JavaScript. The same
backend also answers in JSON:

| Request | What it does |
|---|---|
| `GET /api/defaults` | The form's three fields (defendant, act, exact question), their limits, the model profiles, and any run in progress |
| `POST /api/cases` | Start a run with the three fields and a profile. Answers at once (202) while the run continues in the background. A missing or too-long field is refused (422) with each wrong field named; a second run while one is in progress is refused (409). |
| `GET /api/cases` | Past cases, newest first, each judge's verdict kept separate |
| `GET /api/cases/{id}` | One case: each agent's state, the rulings, the budget |

Cases cannot be deleted or edited. Every case, answer and model call is stored
in `data/tribunal.sqlite` (local, not committed); every run also writes its
`runs/` folder.

## Run the Tribunal from the command line

Dry run with the built-in fake model (no key, no cost):

```bash
py -m tribunal run
```

Real run, with a model profile from `config/models.toml` and your key in `.env`:

```bash
py -m tribunal run --profile single
```

A real run refuses to start if there are uncommitted changes, because the
project rule is to commit before every agent run.

Each run creates a folder in `runs/` (fake runs: `runs/_fake/`) with:

| File | Contents |
|---|---|
| `protocol.md` | The 3 rulings side by side, then each in full, then the 4 arguments |
| `budget.md` | Tokens and cost for each of the 7 agents, and the total |
| `calls.jsonl` | One line per model call: model, role, tokens, cost, latency, outcome |
| `run.json` | Profile, models, prompt versions, git commit, status, budget |
| `arguments/`, `rulings/` | Each agent's answer as its own file |

If an answer breaks the required format, the agent gets one retry with the
problems listed. If it fails again, the run stops and `run.json` records why.

## Repository layout

| Folder | Contents |
|---|---|
| `config/` | Model profiles: which model each agent uses |
| `case/` | The charge sheet, written as a specification |
| `prompts/` | The 7 versioned agent prompts |
| `tribunal/` | The Python code |
| `runs/` | Saved results of each run |
| `tests/` | Verification gates |
| `docs/` | The specification (`spec.md`), the model comparison (`comparison.md`), a requirements checklist (`requirements.md`), what the lessons require (`lessons.md`), the spec interview (`spec-interview.md`), the work log (`worklog.md`), and the case asset pack |

## Status

Work in progress. The engine and the model progression are done: real runs with one, two and six models, compared in `docs/comparison.md`. The web app (browser pages, backend, database) is built from the specification in `docs/spec.md` and verified with the fake profile and with real runs: 5 real runs through the web app, for 3 successful runs per profile (spec S18). History: `docs/worklog.md`.
