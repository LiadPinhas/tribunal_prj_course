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

Not run yet.

## Stage 3: up to seven models

Not run yet.
