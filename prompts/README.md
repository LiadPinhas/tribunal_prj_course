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
| Judge B, Harm and Liberty (Mill) | Judge | `judges/judge_b_harm.v1.md` |
| Judge C, Power and Responsibility (Arendt) | Judge | `judges/judge_c_power.v1.md` |

## Versioning rules

- Files are named `<id>.v<N>.md`. The front matter repeats `id` and `version`,
  and the two must agree.
- **Never edit a prompt that has been used in a run.** To change it, copy it to
  the next version (`v2`), edit the copy, and record why in the change log below.
  Old versions stay, so every saved run can be traced to the exact prompt it used.
- The runner uses the latest version of each agent unless told otherwise.

## Change log

| Date | Agent | Version | Change |
|---|---|---|---|
| 2026-12-22 | all 7 | v1 | First versions, built from Assets 02–08 of the asset pack. |
