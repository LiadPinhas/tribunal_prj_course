# Protocol — Case TRB-JS-001

- Run: `2027-01-02_143637_multi`
- Profile: `multi` (backend: `openrouter`)
- Commit: `e53ffd7`

Question: was Jon Snow justified in killing Daenerys Targaryen on purpose,
judged by what he knew at that moment?

Each judge ruled alone, without seeing any other judge's ruling. The three
rulings are reported separately, as given. They are not merged or counted.

## Rulings side by side

| | Judge A — Duty and Right | Judge B — Harm and Liberty | Judge C — Power and Responsibility |
|---|---|---|---|
| **Verdict** | **NOT JUSTIFIED** | **JUSTIFIED** | **NOT JUSTIFIED** |
| **Main principle** | The duty not to execute anyone on private authority, because rightful coercion requires public law (*Metaphysics of Morals*) and the maxim of private execution… | Force is justified to prevent serious harm to others when no lesser option is available, and power concentrated in a single ruler who rules through fear underm… | Power comes from people acting together; violence is only a tool and can destroy the very power it tries to replace. |
| Model | `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia/nemotron-3.5-super-vl:free` | `nvidia/nemotron-3-ultra-550b-a55b:free` |
| Prompt | `judge_a_duty.v1.md` | `judge_b_harm.v2.md` | `judge_c_power.v1.md` |

## Judge A — Duty and Right

#### Verdict
NOT JUSTIFIED

#### Main principle
The duty not to execute anyone on private authority, because rightful coercion requires public law (*Metaphysics of Morals*) and the maxim of private execution cannot be universalized without contradicting the very concept of a just legal order (*Groundwork*).

#### Reasons
1. Jon acted as a private person, not a public official. He gave Daenerys no trial, no warning, and no chance to answer (F6). The *Metaphysics of Morals* reserves the right to kill—even a tyrant—to a public authority operating under published law. The collapse of institutions does not transfer that right to any individual; it creates a duty to *re-establish* public law, not to act as judge and executioner oneself.  
2. The maxim behind Jon’s act—“I may kill a ruler who I believe will commit future atrocities, when I have private access and no court exists”—cannot be universalized. If every person in Jon’s position killed the ruler they deemed dangerous, the idea of public authority would destroy itself (*Groundwork*).  
3. At the moment of the stabbing Daenerys was not attacking Jon or anyone else (F6). Kant distinguishes defense against a *present* attack from prevention of *predicted* future acts. The latter, when done by private judgment, treats the target merely as a means to the actor’s end (protecting others) and denies her the status of a person entitled to lawful process (*Groundwork*).  
4. Jon’s competing claim to the throne (F7) and his sworn loyalty to Daenerys (F7) introduce a private interest that the universalized maxim would conceal. A rule that permits a rival claimant to kill the sovereign on his own prediction of future harm is inherently partial and cannot be a universal law of right.

#### Strongest objection
The imminent threat to thousands of innocent lives justified lethal prevention as defense of others; in a true emergency, private action fills the vacuum left by collapsed institutions.  
**Answer:** Kant allows defense against a *current* attack, but Daenerys was not attacking in the throne room (F6). The predicted future campaigns (F4) remain predictions—guesses about what she *would* do. Moreover, even in emergency, the *Metaphysics of Morals* insists that the right to coerce belongs to the omnilateral will expressed in public law, not to any unilateral will. Private killing to prevent predicted harm replaces law with private judgment, which is precisely what the juridical order exists to prevent.

#### Doubt
Whether the *total* absence of any functioning court, legislature, or alternative sovereign—so that no public authority *could* act—might create a genuine state of nature in which the duty to establish public law could provisionally permit a private act to prevent mass slaughter, even though Kant himself denies a right of revolution or regicide.

## Judge B — Harm and Liberty

#### Verdict
JUSTIFIED

#### Main principle
Force is justified to prevent serious harm to others when no lesser option is available, and power concentrated in a single ruler who rules through fear undermines the liberty and long-term well-being of everyone (drawn from On Liberty and Utilitarianism).

#### Reasons
1. Based on F2 and F3, Daenerys had just kept attacking a city that had surrendered, killing huge numbers of soldiers and ordinary people, and had used her authority to have surrendered soldiers executed. Based on F4 and F5, she said she would repeat this elsewhere and refused Jon's request for mercy. Based only on what Jon knew then, more widespread killing was very likely and would come soon. Under the harm principle, force is justified to stop harm to others.
2. Based on F1, she still commanded Drogon, the Unsullied, and the Dothraki. Based on F6, Jon met her alone in the throne room. Arresting or restraining her would have required her cooperation or forces loyal to Jon, neither of which existed. Based on F5, negotiation had just failed. Withdrawing support or speaking against her would not have disarmed her armies or stopped Drogon. Failure or delay would have left her free to order more killing.
3. Based on F1, F4, and F7, her power rested on personal command of overwhelming force, not on accountable institutions or citizens' participation. Based on F4, her method of rule involved killing on a large scale and expanding by the same method. A system in which one person holds such power and rules through fear does not protect freedom or the conditions that let people thrive over time. When institutions have collapsed, preventing that system from continuing is part of judging the likely results for everyone.

#### Strongest objection
Jon killed an unarmed person who was not attacking him at that moment (F6), without trial or warning. The killing itself could weaken the rule against taking life without legal process, provoke revenge by her commanders, encourage civil war over who rules next, turn Daenerys into a martyr, or leave power in the hands of another small group of commanders. These harms might outweigh any lives saved.

Answer:
The harm principle is concerned with harm to others, not only to the person acting, and Daenerys had already shown she would use her armies to kill surrendered people (F3) and had announced plans to do the same elsewhere (F4). The risk of revenge or succession conflict is serious, but it is a guess about later events, whereas continued rule by her carried a very likely prospect of further widespread killing. When neutral institutions have collapsed and no public process can function, a general rule that permits stopping a ruler who is actively and openly preparing more mass harm protects people better than a rule that requires waiting for a process that does not exist. Daenerys becoming a martyr or another small group seizing power are possible outcomes, but they do not cancel the immediate likelihood of more killing under her command.

#### Doubt
The verdict would most likely flip if the assumption that Jon could not realistically restrain or arrest Daenerys without killing her were wrong. If, for example, her commanders or Drogon could have been made to stand down through negotiation or if Jon could have detained her with help from others present, then killing her would not have been necessary to prevent harm.

## Judge C — Power and Responsibility

#### Verdict
NOT JUSTIFIED

#### Main principle
Power comes from people acting together; violence is only a tool and can destroy the very power it tries to replace.

#### Reasons
1. Daenerys’s rule after the fall of King’s Landing rested on violence and terror, not on a shared political space where many voices count. She continued attacking after the surrender bells (F2), executed surrendered soldiers through Grey Worm (F3), and publicly pledged further conquests in the same manner (F4). This shows her power had become mere coercion, not collective action.
2. Jon acted alone, without any public process or collective deliberation. He met Daenerys in private, gave no warning, and stabbed her while she was not attacking him (F6). His loyalty to her (F7) and his reliance on Tyrion’s counsel (F5) indicate he substituted private judgment for the judgment of a political community.
3. The killing did not open a space for new political beginnings; it removed a ruler by unilateral force, leaving the armies (Unsullied, Dothraki) and the dragon under contested command (F1). This risked further violence and civil war rather than restoring a forum where many could speak and act together.

#### Strongest objection
The killing prevented imminent further massacres; Daenerys had the means (Drogon, armies) and the stated intent to continue “liberating” other lands (F1, F4), so Jon’s violence was a necessary last resort.  
Answer: Even if the threat was real, the response must arise from collective power, not from one person’s hand. Jon had no mandate from any political body, and his act eliminated the possibility of a shared judgment that could have legitimated restraint. Violence by one hand cannot create the public space it seeks to protect.

#### Doubt
The assumption that a collective alternative — such as a council of commanders, lords, or representatives — could have been convened quickly enough to restrain Daenerys. If no such alternative was feasible at that moment, the verdict might flip to JUSTIFIED.

## Appendix: the four advocate arguments

### Jon Snow (defense)

Model: `nvidia/nemotron-3.5-lightning:free` · Prompt: `jon_snow.v1.md`

#### Position
Jon Snow was justified in killing Daenerys Targaryen because she had already ordered the destruction of King's Landing and continued to threaten the lives of the living, and he had no other feasible means to stop the imminent massacre.

#### Argument
1. The collapse of surrender and continued slaughter: F2 and F3 show Daenerys attacked after the bells rang and Grey Worm executed surrendered Lannister soldiers, demonstrating a pattern of killing that posed an imminent threat to the population.  
2. Daenerys’s own declarations of further conquest: F4 records her public speech calling the conquest a liberation and pledging to free other lands in the same destructive way, indicating she would not cease her campaign of killing.  
3. The impossibility of restraint at that moment: F6 shows Jon met Daenerys alone and unarmed in the throne room with no trial; F5 shows Tyrion’s warning and her refusal of mercy, meaning Jon could not have arrested or negotiated without risking further bloodshed.

#### Strongest point against you
Opponents will argue that Jon betrayed his oath and killed an unarmed, unsuspecting ruler, violating the principle that killing without trial is unjust.  
Answer: While Jon broke his oath, he acted as a last resort to prevent a foreseeable massacre; the threat was real, Daenerys had already shown willingness to kill surrendered enemies, and he had no other avenue to stop the slaughter.

#### Doubt
What if Daenerys had agreed to cease hostilities after Jon’s plea? The fact that she refused mercy (F5) makes this unlikely, but the possibility remains that a different response could have averted the need for killing.

#### Closing
I stand before you having taken a life I cherished to stop a slaughter I witnessed. The bells fell, the city burned, and Daenerys promised more. I had no safe way to restrain her. My action was a tragic necessity, not a triumph. I accept the consequences and leave the judgment to you.

### Tyrion Lannister (defense)

Model: `recursive/flint-v1.1:free` · Prompt: `tyrion_lannister.v1.md`

#### Position
The killing was justified because, on what Jon could reasonably know at the time, Daenerys had just ordered the killing of a surrendered city's soldiers and ordinary people, still commanded Drogon and the armies she had shown she would use, and had refused every plea to show mercy; the facts do not show any realistic restraint short of killing her that would have prevented the foreseeable mass death, and the foreseeable harm of inaction was at least as great.

#### Argument
1. Daenerys had just done the lethal thing the case turns on: after the surrender bells, she kept attacking King's Landing with Drogon and killed huge numbers of soldiers and ordinary people; Jon also saw Grey Worm, acting on Daenerys's authority, execute Lannister soldiers who had surrendered. Facts: F2, F3. This is what she had just done, not a later possibility. I helped raise Daenerys to power, betrayed Varys, and misjudged her many times; I badly need to make up for my own failures. I once believed she could rule justly and tried many times to hold back her use of force; in the end I decided my own advice had helped bring disaster. F8 also shows she had freed enslaved people and fought the Army of the Dead, losing much in that war; that is part of why I misjudged her, but it does not cancel F2 or F4.

2. What she could do and had said she would do is revealed by F1, F4, F5, F6: she commanded Drogon, the Unsullied, and the Dothraki; after the battle she called the conquest a liberation and said she planned to free other lands beyond King's Landing in the same way; when Tyrion warned her she was a danger to others including Jon's sisters, and Jon asked her to spare Tyrion and show mercy to people who opposed her, she refused; in the throne room she was not attacking him and had no trial and no warning. The people at risk included the huge number of soldiers and ordinary people in King's Landing (F2) and Jon's family and others who opposed her (F5). So the available power was hers, the stated intention was further liberation beyond the city, and the plea for restraint was refused.

3. Guess: if Jon had tried to arrest, negotiate, withdraw support, or oppose her publicly, could that have stopped Drogon and the armies? Facts behind: F1, F5, F6. I cannot claim such a step would have worked; no fact shows it. Guess: if Jon had done nothing, the likely outcome is continued killing in King's Landing and possibly beyond, because she still commanded Drogon, the Unsullied, and the Dothraki and had stated she planned to free other lands in the same way. Facts behind: F1, F2, F4. Guess: who would likely die if Jon had done nothing: huge numbers of soldiers and ordinary people in King's Landing, and Jon's family and others who opposed her were already said to be in danger. Facts behind: F2, F5. Guess: if Jon had killed her, the likely outcome is that the immediate command over Drogon and her armies ceased, but the harm already done remained, and the danger to Jon's family and others who opposed her remained. Facts behind: F1, F2, F3, F5. Guess: the harm the killing itself would cause includes the absence of the trial and warning she had no chance to receive (F6), and the risk that the factions which commanded her armies or opposed her would seek revenge or a successor; that risk is a guess about later events, not a fact. Facts behind: F1, F5, F6, F7.

#### Strongest point against you
A fair objection is that I am rushing Jon to act, and that my own guilt over helping raise Daenerys and betraying Varys proves I cannot judge by what Jon could reasonably know. I also appear to paint Daenerys as beyond saving. I reject that as a blind spot. I admit my guilt does not settle the question: I concede a prediction is not proof and no one can know for certain what would have happened otherwise. Jon's justification must rest on F2, F3, F4, F5, F6, and on the fact that Drogon and the armies she commanded had just been shown obedient to her orders (F1, F3). I am not saying she was beyond saving; I am saying that, at the moment, the foreseeable harm of inaction, with the facts I list, outweighed the foreseeable harm of the killing, with the facts I list.

#### Doubt
A key uncertainty—what if Jon had tried nonlethal restraint before the throne room—could change the outcome. Facts behind: F1, F2, F3, F5.

#### Closing
I do not claim certainty where there is none. I concede a prediction is not proof, and no one can know what would have happened if Jon had not killed Daenerys. What I argue is only this: at the moment Jon knew that Drogon and the armies she commanded had just been used to kill after the surrender, that she had refused mercy, and that she still intended to free other lands in the same way, the foreseeable harm of inaction was at least as great as the harm of the killing. The judges must weigh the facts, the limits of prediction, and my admitted responsibility.

### Daenerys Targaryen (prosecution)

Model: `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` · Prompt: `daenerys_targaryen.v1.md`

#### Position
The killing was NOT JUSTIFIED because Jon acted without authority, without an imminent threat, and motivated by personal loyalty rather than genuine necessity.

#### Argument
1. The bells that signaled surrender (F2) indicate the immediate mass‑killing threat had ceased, so urgency was absent.  
2. Jon had no legal authority to execute Daenerys without a public process (F6); the collapse of institutions does not grant him personal power to kill.  
3. Jon's motive was personal loyalty and fear for his family (F5) and his competing claim to the throne (F8), making the act disproportionate and self‑serving rather than protective.

#### Strongest point against you
The strongest argument against my position is that Jon acted to stop further mass murder and protect the realm, and in the chaos of collapsed law he had the right to take decisive action. However, the record shows the bells had already signaled surrender (F2) and Daenerys was not attacking Jon (F6), so there was no immediate danger that required lethal force; he could have withdrawn support, negotiated, or allowed the council to decide instead.

#### Doubt
One unclear fact is whether Jon could have feasibly restrained Daenerys given Drogon's presence and the loyalty of her commanders (F1, F8).

#### Closing
Jon Snow acted without lawful authority, in a moment when the city had already surrendered and Daenerys was not attacking him. The bells (F2) and his failure to restrain her (F6) show no urgent threat existed, and his personal loyalty and claim to the throne (F5, F8) colored his judgment. He could have withdrawn support, negotiated, or allowed the council to decide, rather than delivering a unilateral execution that sparked succession chaos. For these reasons, the killing was not justified.

### Grey Worm (prosecution)

Model: `liquid/lfm-3-1.7b:free` · Prompt: `grey_worm.v1.md`

#### Position
The killing was NOT JUSTIFIED because Jon acted on grief, fear, and his own claim to the throne without due process, while Daenerys had already inflicted mass civilian deaths and planned further conquest.

#### Argument
1. **Alone and unchallenged:** Jon met Daenerys alone in the throne room where she was not attacking him (F6); he stabbed her on purpose, ignoring any warning or trial.  
2. **Continued aggression:** He watched her keep attacking King's Landing after the bells signaled surrender, killing thousands, and Grey Worm executed surrendered Lannister soldiers (F2, F3), showing she remained hostile and used her army.  
3. **Conflicting loyalties:** Jon loved Daenerys and swore loyalty (F7), yet he also held his birthright claim to the throne, creating a conflict of interest; he ordered arrests of surrendered prisoners (F3), prioritizing his own power over justice.

#### Strongest point against you
He deliberately murdered her rather than seeking negotiation or restraint. **Answer:** With no public hearing, no group decision, and the collapse of neutral institutions, imposing a verdict on her was impossible; killing her was not a proportionate response to an immediate threat.

#### Doubt
Whether Daenerys truly intended to die to save King's Landing—if she was sacrificing herself, Jon’s act becomes a tragic necessity rather than a preemptive strike.

#### Closing
The evidence shows Jon’s motive was fear and personal ambition, not duty; the Tribunal should rule NOT JUSTIFIED and hold him accountable for unlawful murder.
