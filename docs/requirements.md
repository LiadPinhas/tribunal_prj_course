# Requirements and where they are met

Each requirement of the Tribunal project, as listed on the course's project page,
with the evidence in this repository. Status: ✅ met · ⏳ in progress · ❓ unknown.

## What to build

| Requirement | Status | Evidence |
|---|---|---|
| App that puts a hard decision before 7 AI agents and returns separate, reasoned verdicts | ✅ | `py -m tribunal run`; `tribunal/run.py`. Web app per lesson 4: pages `tribunal/pages.py`, backend `tribunal/web.py`, database `tribunal/store.py`; `py -m tribunal serve` |
| Case TRB-JS-001: was Jon Snow justified in killing Daenerys? | ✅ | `case/TRB-JS-001.md` |
| 4 advocates, 2 for the defense and 2 for the prosecution | ✅ | `prompts/advocates/`; `tests/test_prompts.py::test_two_advocates_per_side` |
| 3 judges, each reasoning from different principles | ✅ | `prompts/judges/`; `tests/test_prompts.py::test_judges_have_distinct_principles` |
| Panel, protocol, charge sheet and case fixed | ✅ | Charge sheet copied from the asset pack, guarded by `tests/test_charge_sheet.py` |

## Each run

| Requirement | Status | Evidence |
|---|---|---|
| Input: the charge sheet | ✅ | `tribunal/run.py` (`advocate_input`, `judge_input`) |
| Output 1, protocol: each judge's verdict and reasons, shown separately | ✅ | `protocol.md` in every run folder; `tribunal/report.py` |
| No combined answer, summary, majority or vote count | ✅ | `check_protocol_frame` runs on every run; `tests/test_report.py` |
| Output 2, budget: tokens for each of the 7 agents, plus total cost | ✅ | `budget.md` in every run folder; `tests/test_run.py::test_budget_has_all_seven_agents_and_total` |

## Models

| Requirement | Status | Evidence |
|---|---|---|
| Start with one model for all 7 roles | ✅ | Profile `single`; run `runs/2026-12-22_164406_single/` |
| Then one model for advocates, another for judges | ✅ | Profile `split`; run `runs/2026-12-22_170200_split/` |
| Work toward up to 7 different models through OpenRouter | ✅ | Profile `multi` (6 models: the others were rate-limited); runs `runs/2026-12-22_173452_multi/` and the fair re-run `runs/2026-12-23_100415_multi/` |
| Measure the change in quality and cost at each step | ✅ | `docs/comparison.md`: 3 successful runs per profile (spec S18), 9 in all |

## Guidance from the modules

| Requirement | Status | Evidence |
|---|---|---|
| Send every model call through one client | ✅ | `tribunal/client.py` (`ModelClient`) |
| Log each call's model, role, prompt and completion tokens, cost, latency and outcome | ✅ | `calls.jsonl` in every run folder; `tests/test_client.py` |
| Keep recommendations out of scope | ✅ | Charge sheet rule P6; every prompt: "Do not give recommendations" |

## Graded deliverables

| Deliverable | Status | Evidence |
|---|---|---|
| The charge sheet, written as a specification | ✅ | `case/TRB-JS-001.md`: numbered facts, questions, evidence and process rules, output formats, acceptance criteria A1–A9 |
| 7 versioned agent prompts | ✅ | `prompts/` (`*.v1.md`, plus `judge_b_harm.v2.md` with v1 kept); rules and change log in `prompts/README.md` |
| A protocol reporting the 3 verdicts side by side | ✅ | `protocol.md` in each run folder |
| The progression from one model toward several | ✅ | `config/models.toml` profiles and `docs/comparison.md` |

## Repository and process rules

| Rule | Status | Evidence |
|---|---|---|
| Own repository, separate from the individual project | ✅ | This repository |
| Follow the class schedule and document the work as it happens | ◐ | Work is documented as it happens: `docs/worklog.md` (dated status and decisions), one commit per change. Lessons 4, 6, 7 read on 2026-12-24; their requirements and gaps are in `docs/lessons.md`. Specification per lesson 6 in `docs/spec.md`, from the interview in `docs/spec-interview.md`. Web app built in two turns (branches `web-backend`, `web-frontend`). |
| Keep context files from day one and maintain them | ✅ | `CLAUDE.md` added in the first working commit (`62a0a5b`), updated at every step, and restructured per lesson 7 on 2026-12-24 (focused, under 200 lines, four kinds of content, corrections as rules); the dated log moved to `docs/worklog.md` |
| Commit before every agent run, with honest, atomic messages | ✅ | Real runs refuse to start with uncommitted changes (`tests/test_run.py::test_real_run_refuses_uncommitted_changes`); each `run.json` records the commit; failed runs are committed too |
| Build verification gates that catch real failures | ✅ | 152 tests in `tests/`, run on every push by `.github/workflows/tests.yml`. Gates that caught real failures: format (A1–A6, e.g. Jon Snow's answer with no numbered points on 2026-12-23), no tally (A8), advocate side, numbers of people (Judge B v2), rate limits and the daily cap. Judge isolation (P3) is guarded and tested. Each gate fix has a regression test. |
| Leave the final state ready to merge | ⏳ | Tests pass, tree clean, README and docs current. Open items below. |
| Work spread over time (checker: commits on ≥5 days over ≥2 weeks) | ⏳ | Commits on 6 days so far (2026-12-22 to 2027-01-02); the 2-week span needs a commit on or after 2027-01-05. |

## Open items

- A commit on or after 2027-01-05, so the commits span 2 weeks.
- Final check against this list before the deadline.
- Continue work on further days before the deadline (Monday 18 January 2027).
