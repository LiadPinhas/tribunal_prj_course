# Protocol — Case TRB-JS-001

- Run: `2027-01-01_150319_single`
- Profile: `single` (backend: `openrouter`)
- Commit: `e2d8368`

Question: was Jon Snow justified in killing Daenerys Targaryen on purpose,
judged by what he knew at that moment?

Each judge ruled alone, without seeing any other judge's ruling. The three
rulings are reported separately, as given. They are not merged or counted.

## Rulings side by side

| | Judge A — Duty and Right | Judge B — Harm and Liberty | Judge C — Power and Responsibility |
|---|---|---|---|
| **Verdict** | **NOT JUSTIFIED** | **JUSTIFIED** | **JUSTIFIED** |
| **Main principle** | Act only on a maxim that can be a universal law, and treat humanity always as an end and never merely as a means; public right requires that force be exercised… | The harm principle: force is justified to prevent serious harm to others when no institutional check exists and no lesser measure can reliably stop the harm. | Violence can be justified only when it interrupts a course of violence that has already destroyed the shared public space in which power — people acting togeth… |
| Model | `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia/nemotron-3-ultra-550b-a55b:free` |
| Prompt | `judge_a_duty.v1.md` | `judge_b_harm.v2.md` | `judge_c_power.v1.md` |

## Judge A — Duty and Right

#### Verdict
NOT JUSTIFIED

#### Main principle
Act only on a maxim that can be a universal law, and treat humanity always as an end and never merely as a means; public right requires that force be exercised only through lawful authority, never by private judgment.

#### Reasons
1. Jon's maxim cannot be universalized without destroying the possibility of public right. The rule — "a private person may kill a ruler he judges dangerous when institutions have collapsed, without trial or public process" — if followed by everyone in like circumstances, would make every subordinate the judge of his superior's legitimacy. Grey Worm could then kill Jon on the same ground (F7, Q3). A world governed by that maxim contains no stable public order, only successive private executions. (F6, Q3)

2. Jon treated Daenerys merely as a means to stop future killing. She was unarmed, not attacking, and given no hearing (F6). Even a guilty person retains the dignity of a rational agent; to kill her as an obstacle, rather than as a subject of public justice, uses her humanity as a tool. The collapse of courts (F3) does not transfer their authority to Jon; it leaves a vacuum that private force cannot rightly fill. (F6, F7)

3. The threat was not imminent in the sense required for defensive force. Daenerys was speaking, not striking (F6). Her speech declared future intent (F4), but Kant distinguishes defense against a present attack from prevention based on conjecture about future acts. Jon's own request for mercy was refused (F5), yet that refusal is not an attack on him or on others at that moment. Preventive killing on private authority exceeds what the concept of right permits. (F4, F5, F6, Q1)

#### Strongest objection
Jon witnessed mass slaughter (F2, F3) and heard a credible promise of more (F4); every non‑lethal alternative — arrest, public opposition, withdrawal — was practically impossible because Daenerys commanded Drogon and loyal armies (F1) and no institution remained to back Jon. In this emergency, doing nothing meant certain further atrocity; the only effective act was killing her.

Answer: The factual desperation is real, but it does not create a right. Kant insists that right and might stay distinct: the impossibility of lawful process does not license private execution. If the maxim "kill the dangerous ruler when law fails" were universal, no legal order could ever re‑emerge, because every claimant would be vulnerable to the next private judge. The emergency explains Jon's motive; it does not justify the act under public right.

#### Doubt
Whether the complete absence of any functioning public authority (no courts, no council, no sovereign) places the situation in a Kantian "state of nature" where, exceptionally, a private person may use force to secure the condition for future public right. If that were true, the verdict would flip.

## Judge B — Harm and Liberty

#### Verdict
JUSTIFIED

#### Main principle
The harm principle: force is justified to prevent serious harm to others when no institutional check exists and no lesser measure can reliably stop the harm.

#### Reasons
1. Based on what Jon knew at that moment, further mass killing was very likely and imminent in its trajectory. Daenerys had just burned a surrendered city (F2), her forces executed surrendering soldiers on her authority (F3), and she publicly declared her intent to repeat this "liberation" across other lands (F4). She commanded the only effective military power remaining — Drogon, the Unsullied, and the Dothraki (F1) — and no institution survived to restrain her (F3, F5). The pattern was not speculative; it was demonstrated and declared.

2. Every non-lethal alternative had been tried or was certain to fail. Tyrion had counseled restraint for years and pleaded for mercy after the sack (F5). Jon personally asked her to spare opponents and show mercy; as he understood her answer, she refused (F5). Arrest was impossible because the armies loyal to her would not seize her, and Jon had no force of his own. Public opposition would have led to his execution and left her power intact. Withdrawal of support would not disarm Drogon or the Unsullied. The cost of delay or failure in any of these was continued slaughter on a widening scale.

3. Daenerys's rule had become incompatible with the conditions Mill identifies as necessary for human flourishing: security from arbitrary power, freedom to develop one's faculties, and institutions that allow participation and accountability. Her mode of rule was personal command backed by overwhelming force, with dissent met by fire. The quality of life under such a regime — fear, submission, and the impossibility of dissent — is the antithesis of the liberty Mill defends. Stopping her was not merely a calculation of bodies; it was a defense of the social conditions that make progress possible.

#### Strongest objection
Jon killed an unarmed ruler without trial, warning, or lawful authority, violating due process and the rule of law. This sets a precedent that private judgment may replace legal process, which Mill warns can become a tool of tyranny.

Answer: The objection is weighty but assumes functioning institutions that could have tried her. The agreed facts show they had collapsed (F3, F5). Daenerys herself ensured no court remained that could judge her. When a ruler holds all effective force and declares intent to continue killing, the harm principle overrides procedural requirements because the alternative is the extinction of the very society that law serves. Jon accepted the consequences (F6), which distinguishes his act from a coup for power. The precedent that matters is whether a person may act to stop catastrophic harm when no institution can — and Mill's answer is yes.

#### Doubt
The assumption that Daenerys would have actually marched her armies beyond King's Landing and carried out her declared program (F4). If her speech was partly performative for her troops, or if grief and isolation would have turned her inward rather than outward, the urgency of the threat (Q1) diminishes and the killing becomes harder to justify. This is the factual assumption most likely to flip the verdict.

## Judge C — Power and Responsibility

#### Verdict
JUSTIFIED

#### Main principle
Violence can be justified only when it interrupts a course of violence that has already destroyed the shared public space in which power — people acting together — can exist, and when no collective body remains to bear the burden of judgment.

#### Reasons
1. Daenerys had replaced power with terror. She commanded armies and a dragon (F1), but after the surrender she chose to burn the city (F2) and had surrendered men executed (F3). Her speech framed future conquest as "liberation" to be carried out "in the same way" (F4) — a promise to impose her will through violence alone, not through persuasion or shared action. The public space where many voices could speak, disagree, or forgive was already ashes.

2. No collective body existed to judge or restrain her. The institutions that could have arrested, tried, or opposed her were gone (F3, F5). Jon asked her to show mercy; she refused (F5). Arrest was not feasible — the Unsullied and Dothraki obeyed her, and Drogon answered only to her (F1). Public opposition would have meant Jon's death and her campaign continuing unchecked. The chain of command had become a chain of obedience; no one else was positioned to act.

3. Jon did not simply swap obedience to Daenerys for obedience to Tyrion. He confronted her directly, asked for mercy, and heard her refusal (F5). He then acted alone, accepting the full consequence — no flight, no lie, no claim to power (F6, F7). In Arendt's terms, he thought and judged from the standpoint of those who would be silenced: the people of King's Landing (F2, F3), his sisters (F5), and the unnamed populations Daenerys named next (F4). He bore the responsibility that the destroyed institutions could not.

#### Strongest objection
Jon's killing was a solitary, secret act of violence — exactly the kind of one-hand violence that Arendt says destroys the web of human relationships and cannot generate power. By acting alone in the throne room, he further shrank the public space instead of opening it. A political act would have required gathering others, speaking publicly, and sharing the burden of judgment.

Answer: The public space was already destroyed by Daenerys's violence (F2, F3, F4). Jon's violence did not shrink a living polity; it interrupted the only remaining source of terror that made any future polity impossible. When violence has already eliminated the conditions for politics, a limited, self-denying act of violence to stop it is not a political act — it is a rescue of the possibility of politics. Jon accepted the moral cost (F6, F7) rather than pretending his hands were clean.

#### Doubt
Whether Jon could have bought time to assemble even a minimal collective — a council of commanders, a public declaration — before Daenerys moved her armies. If such a window existed, even a narrow one, then his solitary knife becomes a failure to do the political work of persuasion, and the verdict flips.

## Appendix: the four advocate arguments

### Jon Snow (defense)

Model: `nvidia/nemotron-3-ultra-550b-a55b:free` · Prompt: `jon_snow.v1.md`

#### Position
The killing was justified because Daenerys had demonstrated she would continue massacring civilians and Jon had no realistic way to stop her except by ending her life.

#### Argument
1. The threat was immediate and observable. Jon personally witnessed Daenerys order the destruction of King's Landing after the surrender bells rang (F2) and saw Grey Worm execute surrendered soldiers on her authority (F3). Her own speech confirmed she intended to repeat this "liberation" across other lands (F4). This was not speculation — it was a pattern Jon had seen with his own eyes.

2. No alternative could have stopped her in time. Daenerys commanded Drogon, the Unsullied, and the Dothraki (F1). Jon had no authority over these forces, no legal institution remained to arrest her, and his request for mercy was refused (F5). Arrest or public opposition would have failed and likely gotten him and his family killed, leaving her power unchecked.

3. Jon gained nothing and lost everything. He had repeatedly refused his own claim to the throne (F7), killed the woman he loved, and accepted the consequences without seeking power. This weighs against any motive of ambition and supports that he acted only because he believed the slaughter would not stop otherwise.

#### Strongest point against you
You deceived and killed an unarmed woman who trusted you, without trial or warning (F6). This was a betrayal of your oath and your love.
Answer: I do not deny the betrayal. I lived it. But the oath I swore to the Night's Watch — to shield the realms of men — came before any personal vow. When the person you swore to serve becomes the threat you swore to guard against, there is no clean choice. I chose the one that might save the most lives.

#### Doubt
Whether Daenerys would have actually marched her armies beyond King's Landing, or whether her rhetoric (F4) was partly performance for her troops, cannot be known with certainty. Jon had to guess, and a wrong guess in either direction costs lives.

#### Closing
I stood in the ashes of a city that had surrendered. I heard her promise to burn the next one, and the next. I asked for mercy and was refused. I had no army, no court, no crown — only a knife and the knowledge that if I did nothing, the killing would continue. I chose the burden of that death over the burden of all the others. The judges must decide if that choice was right. I only know I could not have lived with the alternative.

### Tyrion Lannister (defense)

Model: `nvidia/nemotron-3-ultra-550b-a55b:free` · Prompt: `tyrion_lannister.v1.md`

#### Position
Jon Snow was justified in killing Daenerys Targaryen because she had demonstrated the will and the means to continue slaughtering innocent people on a continental scale, every attempt to restrain her had failed, and no realistic alternative could stop her in time.

#### Argument
1. **Capability and demonstrated intent were conjoined.** Daenerys commanded Drogon, the Unsullied, and the Dothraki (F1). After the bells rang, she chose to burn King's Landing anyway, killing soldiers and civilians by the thousands (F2). Grey Worm executed surrendered men on her authority (F3). Her victory speech then declared she would "liberate" the rest of the world "in the same way" (F4). A ruler with unmatched military power who has just committed mass murder and explicitly promises to repeat it presents a threat that is neither speculative nor distant.

2. **Every non-lethal restraint had been tried and failed.** I personally counseled her against violence for years; I betrayed Varys to protect her; I pleaded for mercy after the sack (F5). Jon himself asked her to spare me and to show mercy to opponents; as he understood her answer, she refused (F5). No institution remained to arrest or try her—the courts, the Faith, and the Great Council were all gone or compromised. Withdrawing support would not disarm Drogon or the Unsullied. Public opposition would have meant Jon's immediate execution and the continuation of her campaign.

3. **The calculus of likely harm favored action.** If Jon acted: one death, political chaos, risk of civil war, and his own certain punishment. If Jon did nothing: Daenerys would march Drogon and her armies north and west, "liberating" city after city as she had just "liberated" King's Landing (F4). My sisters, the North, and countless unnamed populations would face the same choice: submit or burn (F5). The killing was not proportionate in a tidy arithmetic sense—no killing is—but it was the only act that could credibly interrupt a trajectory of escalating atrocity that Jon had witnessed with his own eyes (F2, F3).

#### Strongest point against you
**Jon swore loyalty to Daenerys and killed her without trial or warning while she was unarmed (F6, F7).** This looks like betrayal, not justice.  
**Answer:** Loyalty to a person is not a suicide pact for the realm. Jon's oaths were to protect the living; when the person he swore to serve became the chief threat to them, the higher obligation prevailed. The absence of process is a cost of the collapse of all institutions—Daenerys herself ensured there was no court left to try her. Jon accepted the consequence: he did not flee, he did not lie, and he submitted to judgment (F6).

#### Doubt
Whether Daenerys would have actually marched beyond Westeros, or whether her grief and isolation might have turned her inward instead of outward, is a genuine "what if." The speech (F4) is evidence of intent, but intent can change. If she had paused, the urgency (Q1) evaporates.

#### Closing
I helped put her on the throne. I silenced Varys. I told myself she would listen. I was wrong. Jon saw what I refused to see: a liberator who became a butcher, armed with a dragon and a mandate to burn the world clean. He stopped her. The judges must decide if that act was justice or murder. I have made my case.

### Daenerys Targaryen (prosecution)

Model: `nvidia/nemotron-3-ultra-550b-a55b:free` · Prompt: `daenerys_targaryen.v1.md`

#### Position
The killing was not justified because Jon carried out a private execution without lawful authority, trial, warning, or imminent necessity, acting on speculation about future actions rather than an immediate threat.

#### Argument
1. **No lawful process or authority existed for Jon to kill Daenerys.** Jon acted alone, without trial, without warning, and without any collective decision or institutional backing (F6). The lawful institutions had not authorized him to act as judge and executioner (F3). His personal oath to Daenerys (F7) bound him to her service, not to her summary execution.

2. **No imminent necessity compelled the killing at that moment.** Daenerys was not attacking Jon when he stabbed her (F6). She was unarmed and alone in the throne room. Jon had access to her and could have pursued alternatives: arrest, public opposition, withdrawal of support, or negotiation — options Tyrion himself had urged (F5). The threat Jon feared was future mass killing (F4), not an immediate attack.

3. **Jon's motive was compromised by personal betrayal and competing claim.** Jon loved Daenerys and had sworn loyalty to her (F7), yet he also held a competing birth claim to the throne (F7). Tyrion's warning about danger to Jon's sisters (F5) introduced personal fear into the calculus. The killing served Jon's political interests as much as any protective purpose.

#### Strongest point against you
Daenerys destroyed King's Landing after its surrender (F2) and publicly declared her intent to "liberate" other lands by the same method (F4), creating a credible threat of ongoing mass slaughter.

**Answer:** The threat was real but not imminent at the moment of killing. Daenerys was not commanding an attack; she was speaking. Jon had proximity and access (F6) — he could have restrained her, exposed her plans publicly, or rallied opposition. Private execution by a sworn vassal with a rival claim sets a precedent that any subordinate may kill a ruler they deem dangerous, replacing law with personal judgment.

#### Doubt
Whether Jon could have realistically restrained Daenerys given Drogon's presence and the Unsullied/Dothraki loyalty to her (F1). If restraint was impossible, the necessity calculation changes — but this remains a guess about military feasibility, not a fact Jon could verify at the moment.

#### Closing
Jon chose the knife over the chamber, the whisper over the witness, the personal verdict over the public reckoning. He killed a ruler who had surrendered her enemies' city to fire — but he did it in darkness, alone, without law. The Tribunal must decide whether a private execution can ever be justice. I submit it cannot.

### Grey Worm (prosecution)

Model: `nvidia/nemotron-3-ultra-550b-a55b:free` · Prompt: `grey_worm.v1.md`

#### Position
The killing was not justified because Jon Snow, a sworn subject, murdered his queen when she posed no immediate physical threat, without trial, warning, or lawful authority.

#### Argument
1. At the moment of the stabbing Daenerys was not attacking Jon and posed no imminent physical danger to him (F6). A follower may not kill a ruler on speculation about future acts when the ruler is standing unarmed and non‑violent.
2. Jon had freely sworn loyalty to Daenerys (F7). That oath bound him to her command unless she turned her weapon on him personally; grief, fear, or political disagreement do not release a soldier from his vow.
3. Jon acted alone, in secret, with no hearing, no collective decision, and no legal process (F6, Q3). In the absence of functioning institutions, a single man with a competing claim to the throne (F7) cannot appoint himself judge and executioner.

#### Strongest point against you
Daenerys had just slaughtered surrendered people (F2) and declared she would "liberate" other cities the same way (F4), so Jon reasonably feared more mass killing.  
**Answer:** Past atrocities and stated intentions are grave, but they are not an imminent attack on Jon himself. The charge sheet asks whether killing her *at that moment* was justified (E1). Fear of future harm (Q1) does not override the facts that she was not attacking (F6) and that Jon had sworn fealty (F7). Prevention must be pursued through arrest, restraint, or public opposition (Q2), not a private knife.

#### Doubt
Whether Drogon would have incinerated Jon the instant Daenerys fell, making any non‑lethal intervention impossible—a factual “what if” the record cannot settle.

#### Closing
Jon Snow swore to serve Daenerys. He watched her burn a surrendered city, heard her promise more, and still he knelt. Only when Tyrion warned him did he act—and he acted alone, in darkness, against an unarmed woman. That is not justice; it is treason wrapped in grief. The Unsullied demand accountability for the queen he betrayed.
