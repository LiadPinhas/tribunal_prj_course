# Agent prompts

One file per agent per version. Each file is that agent's system prompt; the
charge sheet (`case/TRB-JS-001.md`) is given to every agent as its input.

| Agent | Role | File |
|---|---|---|
| Jon Snow | Advocate, defense | `advocates/jon_snow.v1.md` |
| Tyrion Lannister | Advocate, defense | `advocates/tyrion_lannister.v1.md` |
| Daenerys Targaryen | Advocate, prosecution | `advocates/daenerys_targaryen.v1.md` |
| Grey Worm | Advocate, prosecution | `advocates/grey_worm.v1.md` |
| Judge A, Duty and Right (Kant) | Judge | `judges/judge_a_duty.v1.md` |
| Judge B, Harm and Liberty (Mill) | Judge | `judges/judge_b_harm.v2.md` (v1 kept) |
| Judge C, Power and Responsibility (Arendt) | Judge | `judges/judge_c_power.v1.md` |

## Versioning rules

- Files are named `<id>.v<N>.md`. The front matter repeats `id` and `version`,
  and the two must agree.
- **Never edit a prompt that has been used in a run.** To change it, copy it to
  the next version (`v2`), edit the copy, and record why in the change log below.
  Old versions stay, so every saved run can be traced to the exact prompt it used.
- The runner uses the latest version of each agent unless told otherwise.
- Front matter can switch on extra checks for that prompt's answers:
  `no_casualty_counts: true` rejects any number or count of people
  ("thousands", "10,000 people"), with one retry.

## Change log

| Date | Agent | Version | Change |
|---|---|---|---|
| 2026-12-22 | all 7 | v1 | First versions, built from Assets 02–08 of the asset pack. |
| 2026-12-22 | Judge B | v2 | In run `2026-12-22_164406_single`, v1 wrote "millions" and "thousands of lives", although its profile says not to let guessed numbers decide. v1's wording ("do not let a big guessed number *decide* the case") could be read as allowing numbers. v2 forbids any number or count of people and points to the charge sheet's own words ("huge numbers", F2). New front-matter flag `no_casualty_counts: true` makes the gate enforce it. |
