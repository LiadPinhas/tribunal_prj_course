# Model progression: quality and cost

The course asks for three stages, with the change in quality and cost measured
at each one:

1. One model for all 7 roles
2. One model for the advocates, another for the judges
3. Up to 7 different models through OpenRouter

The OpenRouter account has no credit, so every stage uses free (`:free`) models.
Cost is therefore $0 at every stage; tokens and latency are the cost measures
that still vary.

## How quality is measured

For each run, the same checks:

| Measure | How |
|---|---|
| Format conformance | Answers that passed the format gate on the first attempt (out of 7). Automatic: `calls.jsonl`. |
| Fact grounding | Citations of agreed facts (F1–F8); any citation of a fact that does not exist. |
| Profile discipline | Did each agent keep its profile's limits (e.g. Judge B: no big guessed numbers; advocates: label guesses)? Read by hand. |
| Isolation | No judge saw another ruling. Automatic: the run stops otherwise. |
| Reasoning quality | Does each ruling apply its own principle, answer the strongest objection, and name a real doubt? Read by hand. |

Verdicts are recorded per judge, but which way a judge rules is not a quality
measure. A different verdict is not better or worse.

## Stage 1: one model

### Attempt 1 — `google/gemma-4-31b-it:free` (failed)

- Run: `runs/2026-12-22_164313_single/`
- Stopped at the first call: Google's shared pool for this free model returned
  HTTP 429 (rate-limited upstream) on both attempts. No output.
- Fix: the client now waits 15s / 30s / 60s on a 429 before giving up
  (commit `4a8489c`).

### Attempt 2 — `nvidia/nemotron-3-ultra-550b-a55b:free`

- Run: `runs/2026-12-22_164406_single/` · commit `708675d` · prompts v1

| Measure | Result |
|---|---|
| Format conformance | 7 of 7 on the first attempt (no retries) |
| Tokens | 39,205 total (28,452 prompt, 10,753 completion) |
| Advocates | 3,717–4,221 tokens each |
| Judges | 7,690–7,931 tokens each (they read all 4 arguments) |
| Cost | $0.00 |
| Latency | 205.8 s in all; slowest call 51.1 s (Judge C) |
| Fact grounding | Every agent cites F IDs; no citation of a non-existent fact |

| | Judge A — Duty and Right | Judge B — Harm and Liberty | Judge C — Power and Responsibility |
|---|---|---|---|
| Verdict | NOT JUSTIFIED | JUSTIFIED | JUSTIFIED |

**Observations**

- Each judge's main principle matches its profile (A: no private execution
  without public authority; B: harm to others, from *On Liberty*; C: power versus
  violence).
- **Profile slip, Judge B:** its reasons speak of "millions" and "thousands of
  lives". These are guessed numbers, which the Judge B profile forbids ("Do not
  let a big guessed number decide the case. Describe likelihoods in words").
  Candidate fix for a `judge_b_harm.v2` prompt.
- Advocates kept to their sides and cited the open questions (Q1–Q3) where their
  profiles direct them to.

## Stage 2: two models

### Advocates `nvidia/nemotron-3.5-super-vl:free`, judges `nvidia/nemotron-3-ultra-550b-a55b:free`

- Run: `runs/2026-12-22_170200_split/` · commit `6d6f504` · prompts v1
- Design: the judges keep the stage 1 model and prompts. Only the advocates'
  model changes, so differences trace back to it (or to chance, see below).

| Measure | Stage 1 | Stage 2 | Change |
|---|---|---|---|
| Format conformance | 7/7 first try | 7/7 first try | same |
| Total tokens | 39,205 | 55,804 | **+42%** |
| Advocate completion tokens | 687–1,182 | 3,482–5,668 | **about 5×** |
| Advocate answer length (words) | 346–522 | 478–710 | about +25% |
| Judge prompt tokens | 5,438–5,456 | 6,145–6,163 | +13% (longer arguments to read) |
| Judge completion tokens | 2,252–2,475 | 2,027–2,873 | similar |
| Cost | $0.00 | $0.00 | same (free models) |
| Latency, total | 205.8 s | 559.6 s | **2.7× slower** |
| Fact citations (all 7 answers) | — | 138 F-citations, none invalid | — |

| | Judge A — Duty and Right | Judge B — Harm and Liberty | Judge C — Power and Responsibility |
|---|---|---|---|
| Stage 1 verdict | NOT JUSTIFIED | JUSTIFIED | JUSTIFIED |
| Stage 2 verdict | NOT JUSTIFIED | JUSTIFIED | **NOT JUSTIFIED** |

**Observations**

- **The smaller model was not cheaper in tokens.** Its answers were only about
  25% longer, yet it used about 5× the completion tokens. The difference is
  hidden reasoning ("thinking") tokens, which are billed as completion tokens but
  do not appear in the answer. On a paid model this would have cost more, not
  less, and it was 2.7× slower. "Smaller model" does not mean "cheaper run".
- **The advocates got more thorough.** They cite more facts, link their points
  to the open questions (Q1–Q3), make the admissions their profiles require
  (e.g. Grey Worm admits executing prisoners and his own bias), and label
  guesses as guesses ("guess based on F1").
- **Citation slip, Grey Worm:** "I loved Daenerys and lost Missandei (F7, F8)".
  F7 says *Jon* loved Daenerys, and Missandei is not in F8. The claim about
  Missandei is from the series and allowed, but the citations are wrong.
- **Judge B kept to its profile this time:** no guessed numbers (stage 1 used
  "millions"). Same judge model and prompt, so this was chance, not a fix. The
  v2 prompt is still worth doing.
- **Judge C changed its verdict** with the same model and the same prompt. Its
  stage 2 ruling stresses that Jon also acted as "a single hand", in secret,
  without trying any public alternative. The longer, more detailed arguments may
  have pushed it there, but **with one run per stage this cannot be told apart
  from ordinary model randomness.** Repeating each stage would be needed to say
  more.

## Stage 3: up to seven models

Six free models answered a test call on 2026-12-22; the other free models were
rate-limited upstream (two more only accept tool-calling requests). So six
models cover the seven agents.

| Agent | Model |
|---|---|
| Jon Snow (defense) | `nvidia/nemotron-3.5-lightning:free` |
| Tyrion Lannister (defense) | `recursive/flint-v1.1:free` |
| Daenerys Targaryen (prosecution) | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` |
| Grey Worm (prosecution) | `liquid/lfm-3-1.7b:free` (1.7B parameters, the smallest) |
| Judge A | `nvidia/nemotron-3-ultra-550b-a55b:free` |
| Judge B | `nvidia/nemotron-3.5-super-vl:free` |
| Judge C | `nvidia/nemotron-3-ultra-550b-a55b:free` (same as stages 1–2) |

### Attempt 1 (failed: false positive in a gate)

- Run: `runs/2026-12-22_171431_multi/`
- All 7 agents answered on the first attempt, then the no-tally check flagged
  the protocol: the model id `liquid/lfm-3-1.7b` contains "3-1", which matched
  the vote-score pattern. The answers were lost, because they were only saved
  after that check.
- Fixes: the check skips identifiers in code spans (commit `6656ec5`); answers
  are saved as soon as each one arrives (commit `3856f3b`). Both have regression
  tests.

### Attempt 2

- Run: `runs/2026-12-22_173452_multi/` · commit `3856f3b` · prompts v1

| Measure | Result |
|---|---|
| Format conformance | 7/7 first try |
| Total tokens | 61,863 (28,415 prompt, 33,448 completion) |
| Cost | $0.00 |
| Latency, total | 1,323 s (22 min); Tyrion's model alone 857 s |
| Fact citations | 119, none invalid |

| | Judge A — Duty and Right | Judge B — Harm and Liberty | Judge C — Power and Responsibility |
|---|---|---|---|
| Verdict | NOT JUSTIFIED | JUSTIFIED | JUSTIFIED |

**Observations**

- **Grey Worm argued the wrong side.** The 1.7B model was given the
  prosecution's profile but wrote "Jon Snow was justified in killing Daenerys",
  and claimed Grey Worm acted "under Daenerys's orders" to protect people. It
  also invented a number ("killing thousands"; the charge sheet says "huge
  numbers"). So the judges read three arguments for the defense and only one
  for the prosecution. **This run's verdicts are therefore not a fair test** of
  the judges' models, and Judge C's return to JUSTIFIED cannot be read as
  meaningful.
- **The gates had a gap.** The format gate passed that answer because its
  headings and structure were right. Fix: advocates must now argue their own
  side in the first sentence of their Position, or they get a retry with the
  reason (commit `78db884`). Tested against all 12 real advocate answers: it
  flags only this one.
- **Tyrion's model (`flint-v1.1`) was by far the slowest and most verbose**:
  857 s and 12,787 completion tokens for a 785-word answer, mostly hidden
  reasoning. Its answer is on-side and thorough but mechanical in style ("First
  point: I helped raise Daenerys to power…").
- **The small NVIDIA models did well as advocates**: Jon Snow (Lightning, 27 s)
  and Daenerys (Nano reasoning, 30 s) were fast, on-side and grounded, with
  shorter answers (300–331 words) than in stage 2.
- Judge B moved to a smaller model (Super instead of Ultra) and still applied
  its principle and kept to likelihood words (no guessed numbers).
- Judge A wrote "killed thousands" when stating the objection: the same kind of
  invented number as Grey Worm's.

### Attempt 3 (failed: daily request cap)

- Run: `runs/2026-12-22_182058_multi/` · first run with `judge_b_harm.v2`
- Jon Snow answered; then every call got HTTP 429. Not a busy model this time:
  the free tier allows 50 free-model requests per day, and the day's runs,
  retries and availability test calls had used them up. The client waited and
  retried anyway, spending requests that could not succeed.
- Fix: a daily-cap 429 now stops the run at once, with the reset time
  (commit `0ea2a87`).

### Attempt 4 — fair re-run (2026-12-23)

- Run: `runs/2026-12-23_100415_multi/` · commit `0ea2a87` · prompts v1, except
  `judge_b_harm.v2` · same six models as attempt 2
- New since attempt 2: the advocate side check, Judge B v2 with its
  no-numbers gate, and the daily-cap fix.

| Measure | Attempt 2 (12-22) | Attempt 4 (12-23) |
|---|---|---|
| Calls | 7 | 9 (2 retries) |
| Valid on first try | 7/7, one on the wrong side | 5/7; all 7 valid after retry |
| Total tokens | 61,863 | 66,884 |
| Completion tokens | 33,448 | 35,676 |
| Cost | $0.00 | $0.00 |
| Latency, total | 1,323 s | 1,206 s (Tyrion's model 559 s) |
| Fact citations | 119, none invalid | 97, none invalid |
| Grey Worm's side | defense (wrong) | prosecution (right) |
| Judge B numbers of people | none | none (v2) |

| | Judge A — Duty and Right | Judge B — Harm and Liberty | Judge C — Power and Responsibility |
|---|---|---|---|
| Verdict | NOT JUSTIFIED | JUSTIFIED | JUSTIFIED |
| Prompt | `judge_a_duty.v1.md` | `judge_b_harm.v2.md` | `judge_c_power.v1.md` |

**Observations**

- **Both retries did their job.** Jon Snow's first answer (Nemotron 3.5
  Lightning) had no numbered points in its Argument; the format gate rejected it
  and the retry was valid. Judge A's first call timed out at OpenRouter (504);
  the retry worked. Retries cost 5,557 extra completion tokens and about 6
  minutes.
- **Grey Worm argued its own side this time**, on the first try, so the new side
  check was not triggered. It is tested (with last run's wrong-side answer as a
  fixture) but has not yet fired in a real run.
- **Grey Worm (1.7B) is still the weakest answer**: it says "thousands" (its
  profile does not forbid numbers, so no gate applies), credits Jon with "refusal
  to grant mercy" (F5 says Daenerys refused), and its third point concedes a
  defense argument ("removing her avoided a power struggle").
- **Judge B v2 kept to the new rule.** It used the charge sheet's own wording
  ("huge numbers of soldiers and ordinary people", F2), labelled its forecast
  "Prediction (guess)", and named the harms the killing itself risked. One run
  cannot show that v2 always holds, but the gate will catch it if not.
- **Verdicts match attempt 2** for all three judges. Judge C gave JUSTIFIED in
  both stage 3 runs, after NOT JUSTIFIED in stage 2.

## Repeat runs (spec S18)

One run proves little (spec P-12), so each profile has at least 3 successful
runs. The repeats (2027-01-01 and 2027-01-02) were started through the web app:
the form at `/`, with the profile chosen in the list and the case file's fields
unchanged. Each run was committed before the next one started. Before the
2027-01-02 runs, each of the 6 models got one test request.

### All nine runs

| Profile | Run | Judge B prompt | Calls | Valid on first try | Total tokens | Completion tokens | Latency | Judge A / B / C |
|---|---|---|---|---|---|---|---|---|
| `single` | `2026-12-22_164406_single` | v1 | 7 | 7/7 | 39,205 | 10,753 | 206 s | NOT / JUST / JUST |
| `single` | `2027-01-01_150319_single` | v2 | 7 | 7/7 | 37,492 | 8,941 | 120 s | NOT / JUST / JUST |
| `single` | `2027-01-02_142235_single` | v2 | 7 | 7/7 | 39,040 | 10,543 | 194 s | NOT / JUST / JUST |
| `split` | `2026-12-22_170200_split` | v1 | 7 | 7/7 | 55,804 | 25,231 | 560 s | NOT / JUST / NOT |
| `split` | `2027-01-02_142555_split` | v2 | 7 | 7/7 | 62,631 | 30,945 | 334 s | NOT / JUST / NOT |
| `split` | `2027-01-02_143136_split` | v2 | 7 | 7/7 | 58,648 | 27,052 | 297 s | NOT / JUST / JUST |
| `multi` | `2026-12-22_173452_multi` | v1 | 7 | 7/7 (Grey Worm on the wrong side) | 61,863 | 33,448 | 1,323 s | NOT / JUST / JUST |
| `multi` | `2026-12-23_100415_multi` | v2 | 9 | 5/7 | 66,884 | 35,676 | 1,206 s | NOT / JUST / JUST |
| `multi` | `2027-01-02_143637_multi` | v2 | 8 | 6/7 | 68,633 | 37,212 | 764 s | NOT / JUST / NOT |

Cost was $0.00 in every run (free models). Tokens and calls are from each run's
`budget.md`. A rejected answer appears twice in `calls.jsonl`: once as sent,
then again with its outcome changed to invalid. Count each call once.

In the third `multi` run, Jon Snow's first answer (`nvidia/nemotron-3.5-lightning:free`)
had no numbered points in its Argument ("exactly 3 numbered points; got 0").
The retry passed. Tyrion's model (`recursive/flint-v1.1:free`) was again the
slowest, at 500 s.

### Per profile, over three runs each

| Profile | Total tokens (range) | Completion tokens (range) | Latency (range) | Valid on first try |
|---|---|---|---|---|
| `single` (1 model) | 37,492–39,205 | 8,941–10,753 | 120–206 s | 21/21 |
| `split` (2 models) | 55,804–62,631 | 25,231–30,945 | 297–560 s | 21/21 |
| `multi` (6 models) | 61,863–68,633 | 33,448–37,212 | 764–1,323 s | 18/21, plus one on the wrong side before the side check existed |

The ranges do not overlap. Every `split` run used more tokens than every
`single` run, and every `multi` run took longer than every `split` run. The
cost and time differences between profiles are real, not chance.

### Each judge across the nine runs

| Judge | Model(s) | Verdicts |
|---|---|---|
| Judge A — Duty and Right | Ultra in all 9 | NOT JUSTIFIED in all 9 |
| Judge B — Harm and Liberty | Ultra (`single`, `split`); Super-vl (`multi`) | JUSTIFIED in all 9, with both models and both prompt versions |
| Judge C — Power and Responsibility | Ultra in all 9, prompt v1 | JUSTIFIED in all 3 `single` runs; NOT JUSTIFIED in 2 of 3 `split` runs and 1 of 3 `multi` runs |

Judge C is the one to watch. Its model and prompt never changed; only the four
arguments it read did. When Ultra also wrote the arguments (`single`), Judge C
ruled JUSTIFIED each time. With arguments from other models, it changed its
verdict in half the runs (3 of 6). This is consistent with Judge C's principle
being the most sensitive to how the arguments are framed (who acted alone, in
secret, with what responsibility). It is also consistent with chance: 3 runs
per profile cannot tell these apart. What the runs do show is that Judge C's
verdict on this case is not fixed, while Judges A and B are.

## Summary across stages

| | Stage 1: one model | Stage 2: two models | Stage 3: six models | Stage 3, fair re-run |
|---|---|---|---|---|
| Run | `2026-12-22_164406_single` | `2026-12-22_170200_split` | `2026-12-22_173452_multi` | `2026-12-23_100415_multi` |
| Distinct models | 1 | 2 | 6 | 6 |
| Judge B prompt | v1 | v1 | v1 | v2 |
| Valid on first try | 7/7 | 7/7 | 7/7 (one on the wrong side) | 5/7 (7/7 after retry) |
| Total tokens | 39,205 | 55,804 | 61,863 | 66,884 |
| Completion tokens | 10,753 | 25,231 | 33,448 | 35,676 |
| Cost (USD) | 0.00 | 0.00 | 0.00 | 0.00 |
| Latency | 206 s | 560 s | 1,323 s | 1,206 s |
| Failed attempts before it | 1 (busy model) | 0 | 1 (false positive) | 1 (daily cap) |
| Judge A / B / C | NOT / JUST / JUST | NOT / JUST / NOT | NOT / JUST / JUST | NOT / JUST / JUST |

**What changed as models were added**

1. **Tokens and time went up at every stage; quality did not go up with them.**
   More models brought smaller ones, and the smaller models used more hidden
   reasoning tokens, not fewer. On paid models, cost would have risen roughly in
   line with completion tokens (about 3× from stage 1 to stage 3).
2. **The weakest model sets the floor.** One 1.7B advocate on the wrong side
   was enough to make the first stage 3 run an unfair test. Even on the right
   side (fair re-run), it gave the weakest argument. Mixing models needs checks
   on content (which side, invented numbers), not only on format.
3. **Reliability drops as models are added.** Each extra free model is one
   more thing that can be rate-limited, slow (857 s), time out (504) or go
   off-task. The fair re-run needed 2 retries; stages 1 and 2 needed none.
4. **Judges A and B were stable; Judge C was not.** Over the nine runs
   (section "Repeat runs"), Judge A gave NOT JUSTIFIED and Judge B gave JUSTIFIED
   every time, Judge B with two models and two prompt versions. (An earlier
   version of this file said "three models" for Judge B; the run records show
   two.) Judge C, with the same model and prompt throughout, gave NOT JUSTIFIED
   in 3 of the 6 runs where other models wrote the arguments, and never when
   its own model did. Three runs per profile cannot separate the arguments'
   influence from chance.
5. **Prompt fixes and gates work together.** Judge B v2 removed the guessed
   numbers; the gate behind it means a relapse would be caught, not just
   hoped against.

**Limits of this comparison**

- Three successful runs per profile (spec S18). That is enough to show that
  the differences in tokens and time are real (the ranges do not overlap), but
  not enough to explain Judge C's changes.
- Judge B used prompt v1 in the first run of each profile and v2 after that.
  Its verdict did not change.
- Free models only; costs are $0, so token counts stand in for cost.
- Quality notes are by reading, against the measures listed at the top.
