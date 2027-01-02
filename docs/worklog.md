# Work log

The project's history as it happened: the original plan, a dated status line
for each step, and each decision with its reason. Moved here from `CLAUDE.md` on
2026-12-24 (lesson 7: keep the context file focused); entries are unchanged.
New entries go at the end of each section.

## Plan (steps 1–8, 2026-12-22)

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
- 2026-12-22: `judge_b_harm.v2`: forbids any number or count of people; gate
  enforces it via front matter `no_casualty_counts: true`. Not run yet. The same
  habit appears in Judge A, Grey Worm and Jon Snow answers (not changed).
- 2026-12-23: Client stops at once on the daily-cap 429 (commit `0ea2a87`).
  Fair re-run of `multi`: `runs/2026-12-23_100415_multi/`, all 7 valid (2
  retries: a format error and a 504 timeout), 66,884 tokens. Grey Worm on its
  own side; Judge B v2 stated no numbers. Verdicts NOT / JUST / JUST.
  Comparison updated in `docs/comparison.md`.
- 2026-12-24: Read lessons 4, 6, 7 (`docs/lessons.md`): the Tribunal must be a
  web app, with a five-part spec, branches per turn and a focused context file.
- 2026-12-24: Spec interview, 11 questions (`docs/spec-interview.md`).
- 2026-12-24: First branch, `spec-v1`: five-part specification `docs/spec.md`
  (S1–S18, pitfalls P-1 to P-14); `CLAUDE.md` restructured per lesson 7, with
  this log split out.
- 2026-12-25: Branch `web-backend`: form fields and checks (`tribunal/charge.py`,
  S7, S8); run observer hooks and editable fields; SQLite store
  (`tribunal/store.py`, S15); FastAPI JSON API and `py -m tribunal serve`
  (`tribunal/web.py`, S9–S14, S17). Two bugs found by the new tests and fixed:
  runs started in the same second shared a folder; opening the store would mark
  another process's live run failed. 152 tests; smoke-tested over real HTTP.
- 2027-01-01: Branch `web-frontend`: browser pages (`tribunal/pages.py`,
  S7–S14): form, case page that reloads itself while the run lasts, list of
  cases. The no-tally check is shared with the protocol (`aggregation_problems`).
  174 tests; each new page test was seen to fail with its feature broken. Control
  case (spec part 4) done on a real server with headless Edge: form, errors,
  case page with 3 rulings and budget, list, server restart, case reopened;
  DELETE refused; no `sk-or` in any page; listening on 127.0.0.1 only. No model
  requests spent.
- 2027-01-01: First real run through the web app: `single` profile, case 1,
  `runs/2027-01-01_150319_single/` (commit `e2d8368`). 7/7 valid on the first
  try, 37,492 tokens, 120 s, verdicts NOT / JUST / JUST. 8 free requests used
  (1 model check, 7 agents). Single now has 2 of the 3 runs S18 needs.
- 2027-01-02: Four more real runs through the web app (cases 2–5), each
  committed before the next: single, split, split, multi. All ok; one retry
  (Jon Snow in multi: no numbered points). 6 model checks + 29 calls = 35 free
  requests. Every profile now has 3 successful runs (S18 met). Finding: Judges
  A and B gave the same verdict in all 9 runs; Judge C (same model and prompt
  throughout) changed in 3 of the 6 runs where other models wrote the
  arguments. Corrected an earlier claim in `docs/comparison.md` ("three models"
  for Judge B; the records show two).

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
- 2026-12-24: Web app stack: FastAPI, SQLite, plain HTML and JavaScript; local
  only, no deployment (`docs/spec.md` part 3).
- 2026-12-24: The student's rule: do not stop for approval; keep secrets safe;
  report limits and problems at once (spec interview Q11).
- 2026-12-24: One run at a time (spec P-13): parallel runs would share the
  daily request cap.
- 2026-12-24: Lecturer slides are git-ignored; the repo is public.
- 2026-12-25: Every run reports to an observer (run started, agent attempt,
  call, answer, end); the database store is one observer. The run logic stays
  the same for the command line and tests.
- 2026-12-25: Command-line runs are recorded in the database too (interview Q8)
  and are refused while a web run is live (P-13).
- 2027-01-01: Pages are rendered on the server, with no JavaScript: the case
  page reloads itself with a meta refresh every 3 s while the run lasts. Every
  page can then be tested in pytest, including the S12 check on the final HTML.
  (The spec leaves the interior design to the implementer; this replaces the
  "plain HTML and JavaScript" plan of 2026-12-24.)
- 2027-01-01: The form and the JSON API share one `start_case()`, so both
  follow the same rules.
