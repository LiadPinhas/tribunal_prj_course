# CLAUDE.md — Tribunal project context

Read this file before any work in this repository. Keep it up to date: when a
step finishes or a decision changes, update the "Status" and "Decisions" sections
in the same commit.

## What this project is

The Tribunal puts one hard decision from a well-known story before 7 AI agents
and returns separate, reasoned verdicts.

- Case: **TRB-JS-001**. Was Jon Snow justified in killing Daenerys Targaryen
  (HBO's *Game of Thrones*, up to S8E6 "The Iron Throne")?
- 4 advocates. Defense: Jon Snow, Tyrion Lannister. Prosecution: Daenerys
  Targaryen, Grey Worm.
- 3 judges. A: Duty and Right (Kant). B: Harm and Liberty (Mill).
  C: Power and Responsibility (Arendt).
- Source material: `docs/Tribunal_Jon_Snow_Case_Asset_Pack.docx` (charge sheet,
  advocate profiles, judge profiles, required output formats).
- Deadline: Monday 18 January 2027, 23:59 Israel time. Only what is in this
  repository at the deadline counts.

## Rules the code must never break

1. Each advocate runs separately and receives only the charge sheet.
2. Each judge runs separately and receives the charge sheet, all 4 advocate
   arguments and the verdict format. **A judge never sees another judge's ruling.**
3. The protocol shows the 3 verdicts side by side. **No combined answer, summary,
   majority or vote count.**
4. A verdict is exactly `JUSTIFIED` or `NOT JUSTIFIED`.
5. Every model call goes through the one model client (`tribunal/client.py`,
   step 4). The client logs model, role, prompt tokens, completion tokens, cost,
   latency and outcome for each call.
6. Each run also outputs a budget: tokens for each of the 7 agents plus the
   run's total cost.
7. Recommendations (what Jon *should* have done, or advice to the reader) are
   out of scope.
8. Evidence: only the charge sheet's agreed facts and the HBO series. No novels,
   interviews, fan theories or real-world criminal law. Guesses must be labeled
   as guesses.

## Repository and process rules

- Commit before every agent run, with honest, atomic commit messages that say
  what changed.
- Work happens over time, documented as it happens (the course checker wants
  commits on at least 5 different days over at least 2 weeks).
- Prompts are versioned: a change adds a new file (`*.v2.md`) and keeps the old one.
- Never commit secrets. The API key lives in `.env`, which is git-ignored;
  `.env.example` shows the variable names only.
- Verification gates (tests in `tests/`) must pass before a commit.
- Keep the final state ready to merge.

## When to stop and ask

The student's rule (spec interview, Q11, 2026-12-24): **do not stop for
approval**; proceed with real runs, prompt versions, merges and dependencies.
Always:
- Keep secrets safe: the API key stays in `.env`; never print, log or commit it;
  check run folders for `sk-or` before committing them.
- Tell the student at once on the OpenRouter limit (daily cap) or any other
  problem, and say what was and was not done.

## Layout

```
config/            model profiles (which model each agent uses)
case/              charge sheet, written as a specification
prompts/advocates/ 4 versioned advocate prompts
prompts/judges/    3 versioned judge prompts
tribunal/          Python package:
  client.py          the one model client; logs every call (fake + OpenRouter)
  formats.py         checks answers against the output formats (A1-A6)
  config.py          loads model profiles
  prompts.py         loads versioned prompts
  run.py             run order and isolation (P1-P3), saves a run folder
  report.py          protocol (no aggregation, A8) and budget (A9)
  __main__.py        command line
runs/              saved outputs of each run (protocol, budget, call log)
tests/             verification gates (pytest); run on every push by
                   .github/workflows/tests.yml
docs/              course material, comparison.md (model progression),
                   requirements.md (each requirement and its evidence)
```

## How to work here

- Language: Python (3.14 installed, run with `py` on this machine).
- Setup: `py -m venv .venv`, then `.venv\Scripts\activate`, then
  `pip install -r requirements.txt`.
- Tests: `pytest`. All must pass before a commit.
- Dry run (fake model, free): `py -m tribunal run`. Output goes to
  `runs/_fake/` (git-ignored).
- Real run: `py -m tribunal run --profile <name>` with a profile from
  `config/models.toml`. It refuses to start with uncommitted changes. Commit the
  run folder in `runs/` afterwards.
- Models: through OpenRouter (one API key, many models). The provider is a single
  setting in the client, so it can change without a rewrite. Until step 5 a fake
  model is used, so no key and no cost are needed.

## Plan

1. Foundation: this file, README, folder structure, requirements. ✓
2. Charge sheet as a specification in `case/TRB-JS-001.md`. ✓
3. The 7 agent prompts, versioned, in `prompts/`. ✓
4. Engine with a fake model: client and logging, run order, protocol, budget,
   verification gates. ✓
5. First real run: 1 model for all 7 roles. ✓
6. 2 models: one for advocates, one for judges. Compare quality and cost. ✓
7. Up to 7 models through OpenRouter. Compare quality and cost. ✓
8. Read lesson slides 4, 6, 7; final clean-up; ready to merge. (in progress:
   clean-up done, slides not yet provided)

## Status

- 2026-12-22: Step 1 done (foundation).
- 2026-12-22: Step 2 done. Charge sheet spec in `case/TRB-JS-001.md` with IDs
  (F1–F8 facts, Q1–Q6 open questions, E1–E4 evidence rules, P1–P6 process,
  A1–A9 acceptance criteria). Gate: `tests/test_charge_sheet.py`.
- 2026-12-22: Step 3 done. 7 prompts (v1) in `prompts/`, loader in
  `tribunal/prompts.py`, versioning rules in `prompts/README.md`.
  Gate: `tests/test_prompts.py`.
- 2026-12-22: Step 4 done. Engine runs end to end with the fake model.
  Each run folder holds protocol.md, budget.md, calls.jsonl, run.json,
  arguments/ and rulings/. Gates: test_client, test_formats, test_config,
  test_run, test_report (78 tests in all).
- 2026-12-22: Step 5 done. First attempt (free Gemma 4 31B) failed on upstream
  rate limits (429), recorded in runs/; client now backs off on 429. Second
  attempt with free Nemotron 3 Ultra succeeded: 7/7 valid first try, 39,205
  tokens, $0. Results and quality notes in `docs/comparison.md`.
- 2026-12-22: Step 6 done. Profile `split`: Nemotron 3.5 Super (advocates),
  Nemotron 3 Ultra (judges). 7/7 valid first try, 55,804 tokens (+42%), 2.7×
  slower: the smaller model spent ~5× completion tokens on hidden reasoning.
  Judge C's verdict changed; one run per stage can't separate cause from chance.
- 2026-12-22: Step 7 done. Profile `multi`: 6 free models across 7 agents.
  Attempt 1 failed on a false positive (model id "lfm-3-1.7b" read as a "3-1"
  score) and lost its answers; fixed both (identifiers skipped, answers saved
  as they arrive). Attempt 2: 7/7 valid, 61,863 tokens, 22 min, but Grey Worm
  (1.7B model) argued the wrong side. Added a side check to the advocate gate.
  Full write-up and summary across stages in `docs/comparison.md`. 89 tests.
- 2026-12-22: Step 8 started. Requirements audit in `docs/requirements.md`;
  GitHub Actions runs the tests on every push (`.github/workflows/tests.yml`);
  removed placeholder files. Waiting for lesson slides 4, 6, 7.
- 2026-12-22: Re-run of `multi` (first with Judge B v2 and the side check)
  failed: daily free cap reached. Plan for 2026-12-23: (1) make the client stop
  at once on the daily-cap 429 instead of waiting and retrying; (2) test the 6
  models (6 requests); (3) re-run `multi`.
- 2026-12-23: Client stops at once on the daily-cap 429 (commit `0ea2a87`).
  Fair re-run of `multi`: `runs/2026-12-23_100415_multi/`, all 7 valid (2
  retries: a format error and a 504 timeout), 66,884 tokens. Grey Worm on its
  own side; Judge B v2 stated no numbers. Verdicts NOT / JUST / JUST.
  Comparison updated in `docs/comparison.md`.
- 2026-12-22: `judge_b_harm.v2`: forbids any number or count of people; gate
  enforces it via front matter `no_casualty_counts: true`. Not run yet. The same
  habit appears in Judge A, Grey Worm and Jon Snow answers (not changed).

## Decisions

- 2026-12-22: Python chosen as the language.
- 2026-12-22: Steps 1–4 use a fake model so they cost nothing; OpenRouter is
  needed from step 5.
- 2026-12-22: The OpenRouter account is on the free tier with no credit, so only
  `:free` models are used. Prefer fixed version ids over `~...-latest` aliases,
  so runs stay comparable. Free pools are shared and often rate-limited: probe a
  model with a tiny request before a run.
- 2026-12-22: Failed runs are committed too, as part of the honest record.
- 2026-12-22: Stay on the free tier (no credit). Its hard cap is **50
  free-model requests per day**, reset at 00:00 UTC (02:00 Israel). Budget
  each day: availability tests cost 1 request per model; a run costs at least
  7, and each 429 retry adds more. Test only the models a run needs.
- 2026-12-22: The advocate gate also checks the side: the Position's first
  sentence must say "justified" (defense) or "not justified" (prosecution).
- 2026-12-22: Change one thing per stage (step 6 changed only the advocates'
  model; Judge B's v2 prompt waits, so it is not mixed into a model change).

- 2026-12-22: A broken answer (wrong format) or failed call gets one retry with
  the problems listed; a second failure stops the run, and run.json records it.
  Retries count in the budget.
- 2026-12-22: Real runs refuse to start with uncommitted changes (project rule:
  commit before every agent run). `--allow-dirty` overrides, and run.json
  records that it was used.
- 2026-12-22: The no-aggregation check (A8) blanks out the agents' own words and
  checks only the protocol's wording, so a judge may still discuss e.g. "the
  tyranny of the majority".

## Open questions

- One run per stage can't separate a real effect from model randomness. Repeat
  runs per profile (free models allow it) before drawing conclusions?

- Lessons 4, 6, 7 add a web app, a five-part spec, branches and context-file
  rules: see `docs/lessons.md`. Spec interview done (`docs/spec-interview.md`);
  next: write the five-part spec, then build the web app on branches.
- Apply `no_casualty_counts` to other agents too? Judge A, Grey Worm and Jon
  Snow have also used "thousands"/"countless". Their profiles don't forbid it as
  explicitly, but the charge sheet gives no numbers (E2: label guesses).
