# Tribunal: Case TRB-JS-001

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

## Run the Tribunal

Coming in step 4. See the plan in `CLAUDE.md`.

## Repository layout

| Folder | Contents |
|---|---|
| `case/` | The charge sheet, written as a specification |
| `prompts/` | The 7 versioned agent prompts |
| `tribunal/` | The Python code |
| `runs/` | Saved results of each run |
| `tests/` | Verification gates |
| `docs/` | Course material and model comparison notes |

## Status

Work in progress. Steps 1–3 of 8 are done (foundation, charge sheet spec, 7 agent prompts).
