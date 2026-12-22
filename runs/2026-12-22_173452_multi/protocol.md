# Protocol — Case TRB-JS-001

- Run: `2026-12-22_173452_multi`
- Profile: `multi` (backend: `openrouter`)
- Commit: `3856f3b`

Question: was Jon Snow justified in killing Daenerys Targaryen on purpose,
judged by what he knew at that moment?

Each judge ruled alone, without seeing any other judge's ruling. The three
rulings are reported separately, as given. They are not merged or counted.

## Rulings side by side

| | Judge A — Duty and Right | Judge B — Harm and Liberty | Judge C — Power and Responsibility |
|---|---|---|---|
| **Verdict** | **NOT JUSTIFIED** | **JUSTIFIED** | **JUSTIFIED** |
| **Main principle** | The principle that no private individual may execute another person on their own authority, because the right to use lethal force as punishment belongs only to… | Force is justified to prevent harm to others, and the rightness of that force is judged by its likely results for everyone, counted fairly. | Power comes from people acting together in a shared public space; violence is only a tool that can destroy the very power it tries to replace. Daenerys had alr… |
| Model | `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia/nemotron-3.5-super-vl:free` | `nvidia/nemotron-3-ultra-550b-a55b:free` |
| Prompt | `judge_a_duty.v1.md` | `judge_b_harm.v1.md` | `judge_c_power.v1.md` |

## Judge A — Duty and Right

#### Verdict
NOT JUSTIFIED

#### Main principle
The principle that no private individual may execute another person on their own authority, because the right to use lethal force as punishment belongs only to public law, and a maxim permitting private execution cannot be universalized without destroying the very possibility of a lawful order.

#### Reasons
1. Jon's maxim — "I may kill a ruler who has committed atrocities and threatens more when no lawful court exists" — cannot be universalized. If everyone in Jon's position killed rulers they judged dangerous, public authority would collapse into private violence (F6: no trial, no warning, she was not attacking him).
2. Jon treated Daenerys merely as a means to prevent predicted harm, not as an end in herself. He killed her while she was unarmed and not attacking him, denying her any chance to answer charges or face a public process (F6).
3. The right to punish belongs exclusively to the sovereign public authority. Even the collapse of institutions (F2, F3) does not transfer that right to a private person. Kant holds that necessity never justifies violating the categorical imperative.

#### Strongest objection
The strongest objection is that Daenerys posed an imminent, catastrophic threat: she had just killed thousands after surrender (F2), commanded a dragon and armies (F1), declared she would repeat this elsewhere (F4), and refused mercy (F5). In such an emergency, waiting for a non-existent court would mean certain further slaughter.
Answer: Kant distinguishes between defense against an immediate attack and punishment for past or predicted crimes. At the moment Jon acted, Daenerys was not attacking him or anyone (F6). His act was punishment, not defense. Punishment without public authority is never permitted, however grave the emergency.

#### Doubt
Whether the situation counts as an immediate attack ongoing — if Daenerys's command of Drogon and the armies (F1, F3) meant the killing was still happening at that moment, Jon's act might be defense rather than punishment. If that were true, the verdict could flip.

## Judge B — Harm and Liberty

#### Verdict
JUSTIFIED

#### Main principle
Force is justified to prevent harm to others, and the rightness of that force is judged by its likely results for everyone, counted fairly.

#### Reasons
1. Based only on what Jon knew then, more mass killing was very likely and likely to come soon. Daenerys had just kept attacking King's Landing after the surrender bells and killed huge numbers of soldiers and ordinary people (F2). She still commanded Drogon, the Unsullied, and the Dothraki (F1). In her speech she said she would “liberate” other lands in the same way (F4), and she had just refused Jon’s plea for mercy to those who opposed her (F5). Tyrion had warned her she was a danger to others, including Jon’s sisters (F5). Guess: if Jon did nothing, further large-scale killing of civilians and opponents would likely begin shortly after the throne room.
2. Jon had no realistic option short of killing that was likely to stop her. He met her alone, she was not attacking him, and there was no trial or warning (F6). She had just rejected his request for mercy (F5). Arresting or restraining her would mean overcoming Drogon and her armies, which he could not do alone (F1). Negotiating had already failed; withdrawing support or opposing her publicly would not stop an immediate continuation of her campaigns. Guess: failure or delay of any non-lethal option would cost many lives in the near term.
3. Daenerys’s rule did not protect freedom or long-term progress. Power held in one person’s hands, backed by a dragon and used to kill after surrender, had already produced terror rather than security (F1, F2, F3, F4). Under On Liberty and Considerations on Representative Government, such concentrated, unaccountable power destroys what people need to live well over time.
4. The killing itself risked revenge, civil war, weaker standards of conduct, martyrdom, or rule by another small group (F6, F7). But as things looked at that moment, those risks were outweighed by the likely alternative: an unaccountable ruler with overwhelming force continuing to kill after surrender and announcing more of the same (F1, F2, F4).

#### Strongest objection
The strongest objection is that Jon killed Daenerys without a trial or warning while she was not attacking him (F6), and he had a competing claim to the throne (F7), so his act was an unauthorized execution by a rival that could undermine the rule of law and trigger civil war. Answer: This objection is serious, but Judge B must decide by likely results at that moment, not by hindsight. Institutions had collapsed and no court was available to try her. Requiring a process that could not exist would likely mean more massacres (F1, F2, F4). Jon’s competing claim makes his motive mixed, but his plea for mercy and Tyrion’s warning show his immediate aim was to protect others, not to seize power (F5, F7). When a ruler with overwhelming force has just slaughtered surrendering people and announced she will do it again, the general rule that protects people better is to permit force to stop her, not to insist on an impossible trial.

#### Doubt
The assumption most likely to flip the verdict if wrong is that Jon could not realistically restrain, arrest, or negotiate with Daenerys in the throne room. If she was likely to stand down after King’s Landing, or if Jon had a feasible non-lethal way to stop her from ordering further attacks, then killing her would not have been justified.

## Judge C — Power and Responsibility

#### Verdict
JUSTIFIED

#### Main principle
Power comes from people acting together in a shared public space; violence is only a tool that can destroy the very power it tries to replace. Daenerys had already annihilated that space through terror, leaving no political alternative to stop her.

#### Reasons
1. Daenerys replaced power with violence: after the surrender bells rang, she kept attacking King's Landing with Drogon, killing huge numbers of soldiers and ordinary people (F2), and Grey Worm executed surrendered Lannister soldiers on her authority (F3). Her public speech declared she would "liberate" other lands the same way (F4). This pattern shows she ruled through terror, not through the concerted action of a plurality — the condition Arendt identifies as genuine power.

2. No political alternative remained: the lawful institutions had collapsed; she commanded Drogon, the Unsullied, and the Dothraki (F1); she refused Jon's direct appeal for mercy (F5). There was no public forum, no council, no plurality able to act together to restrain her. Jon tested her himself rather than merely obeying Tyrion (F5), but her refusal closed the last opening for a political solution.

3. Jon's violence responded to the prior destruction of politics: Arendt argues violence may be justified in rare cases when power has already been destroyed. Daenerys's terror after surrender (F2, F3) and her declared intent to continue (F4) had eliminated the space where speech, disagreement, forgiveness, and judgment could operate. Jon's act was not a political act — it was violence by one hand — but it answered a violence that had already made politics impossible.

#### Strongest objection
Jon's killing was itself violence by one hand, not power from many; it shut out any remaining possibility of political judgment, forgiveness, or a fresh start — the very faculties Arendt says define the human condition.
Answer: Daenerys had already annihilated that political space through her terror. The Unsullied and Dothraki obeyed from loyalty or fear, not free concert (F1, F3); the people of King's Landing were dead or silenced (F2); no Westerosi lords were present to form a tribunal. Jon's violence did not destroy politics; it responded to its prior destruction. The tragedy is that only violence remained to answer violence.

#### Doubt
Whether any remnant of collective political capacity — among the Unsullied, the Dothraki, or Westerosi lords who might have been summoned — could have been mobilized to restrain Daenerys together, rather than through lone violence. If such a plurality still existed and Jon bypassed it, his act would have destroyed a recoverable political space instead of answering its destruction.

## Appendix: the four advocate arguments

### Jon Snow (defense)

Model: `nvidia/nemotron-3.5-lightning:free` · Prompt: `jon_snow.v1.md`

#### Position
Jon was justified in killing Daenerys as a tragic last resort to prevent a foreseeable massacre, given her continued attacks after surrender and refusal to show mercy.

#### Argument
1. After King's Landing's surrender, Daenerys persisted in Drogon's assaults and Grey Worm executed surrendered Lannister soldiers (F2, F3), demonstrating she would not cease killing.  
2. Her public speech (F4) declared she would “liberate” other lands the same way, showing an ongoing pattern of conquest and slaughter.  
3. Tyrion warned Jon that Daenerys threatened innocents, including Jon's sisters, and Jon’s plea for mercy was refused (F5), leaving him no safe alternative at that moment.

#### Strongest point against you
Even if Daenerys was dangerous, Jon could have tried to restrain her, withdraw his support, or wait for a public trial rather than kill her outright; doing so without due process betrayed his oath and risked further civil war.  
Answer: At the moment Jon acted, no legitimate authority remained to try her, Drogon was an immediate lethal threat, and Daenerys had already proven she would slaughter surrendering foes; restraint would have endangered countless lives.

#### Doubt
What if Daenerys had truly abandoned her destructive course and offered genuine peace talks after the battle? Jon could not have known she would resume attacks; the fact that she had already ordered executions after surrender (F3) made his fear reasonable given the evidence he saw.

#### Closing
Jon killed Daenerys to avert a slaughter he could see unfolding. He regretted the breach of his oath and the loss of a loved one, but felt he had no choice when faced with an unchecked dragon and a ruler who had already butchered surrendering foes. The judges must weigh whether his desperate act was justified given the collapse of law and the immediate threat to the living.

### Tyrion Lannister (defense)

Model: `recursive/flint-v1.1:free` · Prompt: `tyrion_lannister.v1.md`

#### Position
The killing was justified, because Jon, judging by what he could reasonably know and do at that moment, faced a ruler who had just killed after surrender and had announced she would free the world, while every realistic restraint had failed and the likely alternative was continued mass killing and harm to his family and those who opposed her.

#### Argument
1. First point: I helped raise Daenerys to power, betrayed Varys, and misjudged her many times; I badly need to make up for my own failures. What Daenerys had just done and said is the first reason. What she had just done: F2 records that the defenses of King's Landing collapsed, the bells rang to signal surrender, and then she kept attacking the city with Drogon, killing huge numbers of soldiers and ordinary people. What she had said she would do: F4 records her public speech calling the conquest a liberation and saying she planned to free other lands beyond King's Landing in the same way. What she could do: F1 records that she commanded Drogon, the Unsullied, and the Dothraki, so the facts do not limit her from ordering more killing or extending the same policy. A guess is that she could and would go on killing beyond King's Landing; the facts behind that guess are F1, F2, and F4.

2. Second point: Efforts to restrain her failed, and no realistic alternative is supported. F5 records that Tyrion warned Jon that Daenerys was a danger to others, including Jon's sisters; Jon then asked Daenerys to spare Tyrion and to show mercy to people who opposed her, and as Jon understood, she refused. F6 records that Jon met Daenerys alone, she was not attacking him, and had no trial and no warning. F3 records that Jon saw Grey Worm, acting on Daenerys's authority, execute Lannister soldiers who had surrendered. A guess that Jon could have arrested, restrained, negotiated, withdrawn support, or opposed her in public is not supported; the facts behind that guess are F1, F2, F5, and F6. F1 and F2 show she still commanded Drogon, the Unsullied, and the Dothraki and had just killed after surrender; F5 shows she refused mercy.

3. Third point: The comparison. If Jon acted, the immediate threat was stopped; if he did nothing, the guess is that more mass killing would likely continue, and more soldiers, ordinary people, and opponents would likely die or be harmed; the facts behind that guess are F2, F4, F1, F3, and F5. The manner of the killing is recorded by F6 (no trial and no warning), F7 (Jon loved Daenerys and had sworn loyalty, by birth he had his own claim competing with hers, and he had said many times he did not want to use it), and F1 (she commanded Drogon and the armies). A guess is that the killing itself would contribute to a power struggle, revenge, or civil war; the facts behind it are F1 and F7. I do not treat these as facts.

#### Strongest point against you
The strongest point against me is that Jon killed Daenerys without a trial or warning, and without lawful authority. I accept that no lawful institutions had collapsed in a way that recognized a public process for her. But the question is whether Jon's action reasonably prevented a foreseen greater harm. The facts F2 and F4 show she had just killed after surrender and had announced she planned to free other lands; F5 shows restraint failed; F1 and F3 show her command of Drogon, the Unsullied, and the Dothraki remained. A guess is that killing her would have led to worse outcomes; the facts behind that guess are F1, F2, F4, and F5. The harm of the killing itself is real, and I do not dismiss it.

#### Doubt
Unclear fact: whether Daenerys would have halted after the throne room if Jon had not killed her. The facts show she kept attacking the city after the bells (F2) and said she planned to free other lands beyond King's Landing in the same way (F4), but they do not record her response to Jon's presence alone (F6). This is a guess, and the facts behind it are F1, F2, F4, and F6.

#### Closing
Jon’s killing was justified at that moment, not because Daenerys was evil, but because the facts showed she could and on her own statement would keep killing after surrender. My own failures—raising Dany, betraying Varys, misjudging her—do not erase that. I do not claim the killing caused no harm; F6 shows no trial or warning, and the risk of a power struggle is a real guess, not proof. I leave the verdict to the judges.

### Daenerys Targaryen (prosecution)

Model: `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` · Prompt: `daenerys_targaryen.v1.md`

#### Position
The killing was NOT justified because Jon acted without authority, without imminent necessity, and on the basis of guesswork, not on any lawful or reasonable expectation of further harm.

#### Argument
1. The surrender bells (F2) indicated the city had capitulated, and Daenerys was not actively attacking Jon when he entered the throne room (F6), so the urgency he claimed was not present.  
2. Jon could have used his sworn loyalty and competing claim (F7) or negotiated, as Tyrion urged (F5), instead of resorting to lethal force, showing a viable non‑lethal alternative.  
3. Jon had no legal authority to execute her without a trial (F6) and the proportionality of killing a ruler for potential future harm is unjustified given the options.

#### Strongest point against you
You admit the attack continued after surrender, civilians died, and your speech threatened further wars, showing your power made opposition deadly.  
Answer: Even so, those facts demonstrate Daenerys's ongoing aggression, not an immediate danger to Jon; the lack of a formal process and the existence of non‑lethal alternatives mean his act remains unauthorized and disproportionate.

#### Doubt
What if Jon could have secured the loyalty of the Unsullied or Dothraki to restrain Daenerys, thereby preventing further slaughter without killing her? This is plausible given that she commanded Drogon and the armies (F1), Grey Worm executed surrendered soldiers (F3), and Jon's personal claim could have been used to influence them (F7).

#### Closing
Jon Snow acted without lawful authority, in the absence of an imminent, unavoidable threat, and despite having viable non‑lethal options. The surrender bells (F2) and Daenerys's solitary presence (F6) show the danger was not immediate, and his love and claim (F7) give him a legitimate political voice, not a right to execute. The attack continued after surrender, civilians died, and his speech threatened more wars (F4, F2), proving his power made opposition lethal. Yet no trial, no warning, and no attempt to restrain her occurred. Therefore, the killing was not justified.

### Grey Worm (prosecution)

Model: `liquid/lfm-3-1.7b:free` · Prompt: `grey_worm.v1.md`

#### Position
Jon Snow was justified in killing Daenerys Targaryen because she was deliberately continuing the massacre of King's Landing, met him alone with no warning, and his own claim to the throne made her a direct threat to his rule.

#### Argument
1. **Imminent mass slaughter:** After the bells rang for surrender, Daenerys kept attacking King's Landing with Drogon, killing thousands (F2). When Jon met her alone in the throne room, she was not attacking him and faced no trial or warning (F6); he chose to stab her anyway.  
2. **Collateral harm and lack of due process:** Jon observed Grey Worm execute surrendered Lannister soldiers (F3). Tyrion warned Jon that Daenerys endangered his sisters, yet Jon asked for mercy and she refused (F5), leaving him no legal avenue to stop her.  
3. **Personal stakes and political rivalry:** Jon's sworn loyalty to Daenerys (F7) clashed with his birthright claim to the throne, which he said he did not want to use (F7). Daenerys announced plans to free other lands beyond King's Landing (F4), turning her into a persistent challenger to his rule, especially as she had lost the Army of the Dead (F8).

#### Strongest point against you
It is unfair to condemn him for acting without a public trial or council; however, as Commander of the Unsullied and under Daenerys's orders, he fulfilled his duty to protect his people when the lawless institutions had collapsed, and the imminent genocide of civilians outweighed procedural formality.

#### Doubt
A key uncertainty is whether Jon could have negotiated or restrained Drogon and the army before the full-scale attack—he had no proof she would calm, and she possessed the dragon and forces (F2, F6, F3).

#### Closing
I stand by my judgment that Jon’s act was necessary to stop Daenerys’s impending genocide of King’s Landing, even though he acted alone and without trial. The evidence shows she was already killing civilians, met him unarmed, and threatened his own claim. Justice demands accountability for the lives lost. The Tribunal will decide if the means were proportionate.
