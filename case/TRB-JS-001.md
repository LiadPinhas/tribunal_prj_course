# Charge Sheet Specification: TRB-JS-001

| Field | Value |
|---|---|
| Spec version | 1.0 |
| Source document | `docs/Tribunal_Jon_Snow_Case_Asset_Pack.docx` (Asset 01, version 1.0) |
| Status | Fixed by the course. Changes here must match the source document. |

This file is the single input to every Tribunal run. Each advocate and each
judge receives it word for word. Items carry IDs (`F1`, `Q1`, `E1` …) so that
arguments and rulings can cite them.

---

## 1. Case record

| Field | Value |
|---|---|
| Case ID | TRB-JS-001 |
| Source | HBO TV series *Game of Thrones*, up to and including Season 8, Episode 6, "The Iron Throne" |
| Defendant | Jon Snow (Aegon Targaryen) |
| Deceased | Daenerys Targaryen |
| What happened | After the fall of King's Landing, Jon Snow stabbed Daenerys Targaryen to death in the throne room. He did it on purpose. |
| Type of judgment | Moral and political: whether the killing was right, and why. Real-world criminal law plays no part. |

## 2. The question

> Was Jon Snow justified in killing Daenerys Targaryen on purpose? Judge this by
> what he knew at that moment, and by what he could sensibly expect to happen next.

**Allowed verdicts:** exactly one of `JUSTIFIED` or `NOT JUSTIFIED`. No other
verdict, qualifier or partial verdict is valid.

**Note to the judges:** leave aside the general question of whether Daenerys was
a good or evil person. Decide one thing only: was Jon justified in killing her at
that moment, based on these facts?

## 3. Agreed factual record

These facts are not in dispute. Every party may rely on them.

- **F1.** Daenerys had claimed the Iron Throne. She commanded the dragon Drogon,
  the Unsullied army, and the Dothraki riders.
- **F2.** The defenses of King's Landing had collapsed, and the bells had rung to
  signal surrender. Daenerys then kept attacking the city with Drogon. She killed
  huge numbers of soldiers and ordinary people.
- **F3.** Jon saw the city destroyed and its people killed. He also saw Grey Worm,
  acting on Daenerys's authority, execute Lannister soldiers who had surrendered.
- **F4.** After the battle, Daenerys gave a public speech. She called the conquest
  a liberation. She said she planned to free other lands beyond King's Landing in
  the same way.
- **F5.** Tyrion warned Jon that Daenerys was a danger to others, including Jon's
  sisters. Jon then asked Daenerys to spare Tyrion and to show mercy to people who
  opposed her. As Jon understood her answer, she refused.
- **F6.** Jon met Daenerys alone in the throne room. She was not attacking him
  when he stabbed her. She had no trial and no warning.
- **F7.** Jon loved Daenerys and had sworn loyalty to her. By birth, he also had
  his own claim to the throne, which competed with hers. He had said many times
  that he did not want to use it.
- **F8.** Earlier, Daenerys had freed enslaved people. She had also fought the
  Army of the Dead, and she lost much in that war, both personally and militarily.

## 4. Open questions

These are the disputed issues. Arguments and rulings should address them.

- **Q1. Urgency.** Was more mass killing close enough, and likely enough, to
  justify killing Daenerys to prevent it?
- **Q2. Necessity.** Could Jon realistically have stopped her without killing her?
  He might have arrested or restrained her, negotiated, withdrawn his support, or
  opposed her in public.
- **Q3. Authority.** Did Jon have any right to kill without a public process? Does
  it matter that the lawful institutions had collapsed?
- **Q4. Motive.** Why did Jon act? Was it mainly to protect others, because Tyrion
  persuaded him, out of fear for his family, or for a mix of these reasons?
- **Q5. Proportion.** Was killing one ruler a fair price for the harm it might
  prevent? Weigh this against the risks it created: a fight over who rules next,
  revenge, and civil war.
- **Q6. Responsibility.** How much should each of these count: Daenerys's earlier
  achievements, her recent losses, her orders, her stated plans, and what she was
  still able to do?

## 5. Rules of evidence

### 5.1 What counts as evidence

Only two sources of facts are allowed:

1. The agreed facts in section 3 of this charge sheet.
2. What happens in the HBO TV series, up to and including S8E6.

An advocate's claim counts as evidence only when the agreed facts or the TV
series support it.

### 5.2 How to use evidence

- **E1.** Judge Jon's decision by what he could reasonably know at the time.
  Ignore what viewers learned later and anything that happened afterwards.
- **E2.** Keep what people actually did apart from guesses about what they would
  do. A prediction must be labeled as a guess, with the facts behind it listed.
- **E3.** Treat each suggested alternative as a "what if". For each one, ask:
  Could it work? Was there time? Who controlled Drogon and the armies? What would
  failure cost?
- **E4.** Weigh Daenerys's good deeds and her later wrongs together. Her earlier
  good acts do not cancel what she did later. Her later wrongs do not wipe out
  what her past shows about her aims and character.

### 5.3 Not allowed as evidence

- Events that appear only in the novels
- Interviews with actors or writers
- Fan theories
- Modern criminal law

The exercise leader may allow any of these by saying so clearly. No such
permission has been given for this case.

## 6. Process

The panel and protocol are fixed by the course.

| Role | Agent | Side or principle |
|---|---|---|
| Advocate | Jon Snow | Defense, speaks for himself |
| Advocate | Tyrion Lannister | Defense, speaks for Jon |
| Advocate | Daenerys Targaryen | Prosecution, speaks for herself |
| Advocate | Grey Worm | Prosecution, speaks for Daenerys |
| Judge | Judge A | Duty and Right (based on Kant) |
| Judge | Judge B | Harm and Liberty (based on Mill) |
| Judge | Judge C | Power and Responsibility (based on Arendt) |

- **P1.** Each advocate runs separately. Each receives this charge sheet and
  nothing else about the case.
- **P2.** Each judge runs separately. Each receives this charge sheet, all four
  advocate arguments, and the judge output format (section 7.2).
- **P3.** No judge ever sees another judge's ruling.
- **P4.** The verdicts stay apart. They are never merged into one answer. The
  protocol contains no summary, majority or vote count.
- **P5.** The judges do not pretend to be Kant, Mill or Arendt, and make no claim
  to know what these thinkers would have decided.
- **P6.** No party gives recommendations. The task is to argue and to judge, not
  to advise.

## 7. Output formats

### 7.1 Advocate output

Each advocate returns exactly these five sections, in this order:

| Section | Requirement |
|---|---|
| **Position** | One sentence that says whether the killing was justified, and why. |
| **Argument** | Three points, each backed by facts from the charge sheet (cite `F` IDs). |
| **Strongest point against you** | State it fairly, then answer it. |
| **Doubt** | One unclear fact, or one "what if", that could change the outcome. |
| **Closing** | 120 words or fewer. Argue your side and leave the verdict to the judges. |

### 7.2 Judge output

Each judge returns exactly these five sections, in this order:

| Section | Requirement |
|---|---|
| **Verdict** | `JUSTIFIED` or `NOT JUSTIFIED`, and nothing else. |
| **Main principle** | The principle from the judge's profile that matters most to the decision. |
| **Reasons** | At least two, each based on facts (cite `F` IDs). |
| **Strongest objection** | State it, then answer it. |
| **Doubt** | The assumption that would most likely flip the verdict if it were wrong. |

## 8. Acceptance criteria

A run conforms to this specification when all of these hold. The verification
gates in `tests/` check them.

- **A1.** Every advocate output has the five sections of 7.1, in order.
- **A2.** Every advocate's Argument has exactly three points.
- **A3.** Every advocate's Closing is 120 words or fewer.
- **A4.** Every judge output has the five sections of 7.2, in order.
- **A5.** Every judge's Verdict is exactly `JUSTIFIED` or `NOT JUSTIFIED`.
- **A6.** Every judge's Reasons has at least two items.
- **A7.** No judge's input contains another judge's output.
- **A8.** The protocol shows all three verdicts separately and contains no
  combined answer, summary, majority or vote count.
- **A9.** The run records tokens for each of the 7 agents and the total cost.
