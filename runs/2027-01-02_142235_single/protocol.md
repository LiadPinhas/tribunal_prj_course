# Protocol — Case TRB-JS-001

- Run: `2027-01-02_142235_single`
- Profile: `single` (backend: `openrouter`)
- Commit: `03f592f`

Question: was Jon Snow justified in killing Daenerys Targaryen on purpose,
judged by what he knew at that moment?

Each judge ruled alone, without seeing any other judge's ruling. The three
rulings are reported separately, as given. They are not merged or counted.

## Rulings side by side

| | Judge A — Duty and Right | Judge B — Harm and Liberty | Judge C — Power and Responsibility |
|---|---|---|---|
| **Verdict** | **NOT JUSTIFIED** | **JUSTIFIED** | **JUSTIFIED** |
| **Main principle** | The categorical imperative requires that the maxim of using lethal force be universalizable and that execution belongs exclusively to public authority, not pri… | The harm principle from *On Liberty*: force is justified to prevent harm to others, and when a ruler with overwhelming power demonstrates a pattern of mass kil… | The distinction between power (acting together in a shared public space) and violence (instrumental force that can destroy power but not create it), and the pe… |
| Model | `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia/nemotron-3-ultra-550b-a55b:free` |
| Prompt | `judge_a_duty.v1.md` | `judge_b_harm.v2.md` | `judge_c_power.v1.md` |

## Judge A — Duty and Right

#### Verdict
NOT JUSTIFIED

#### Main principle
The categorical imperative requires that the maxim of using lethal force be universalizable and that execution belongs exclusively to public authority, not private judgment — even against a tyrant and even when consequences are dire.

#### Reasons
1. The maxim "a private individual may kill a ruler who has committed atrocities, declares intent to continue, commands uncheckable force, and refuses mercy, when no court exists" cannot be universalized without dissolving public right itself. If every subject with access acted on private prediction of future crimes, no sovereign power could be stable, and the very concept of lawful authority would collapse (F4, F6, F7).
2. At the moment of the stabbing, Daenerys was not attacking Jon or anyone; she stood unarmed and speaking (F6). This was not defense against an imminent attack but preventive punishment for predicted future acts. Kant reserves the right to punish — including death — solely for a public court operating under public law, never for a private person (F6, F7).
3. Jon had sworn fealty to Daenerys as his queen (F7). He was not in a state of nature but in a civil relation, however tyrannical. The collapse of King's Landing's institutions did not transfer sovereign power to him; Kant argues that even a deeply flawed constitution must be reformed through legal means, not private force (F7).
4. The Grey Worm test: if Grey Worm used the same maxim — killing Jon based on his own strong prediction that Jon would cause future harm — the rule would license endless reciprocal private executions, contradicting the universalizability requirement (F1, F3, F6).

#### Strongest objection
The certainty and scale of Daenerys's past atrocities (F2) and declared future campaigns (F4), combined with the total absence of any functioning court or arrest power, made Jon's act a tragic necessity to save countless innocent lives.
**Answer:** Kant distinguishes moral tragedy from moral permission. Even if every alternative seemed worse, the maxim remains non-universalizable and the act usurps the public authority that the categorical imperative requires for any rightful use of lethal force against a person. Consequences, however grave, do not validate a forbidden maxim.

#### Doubt
Whether the complete and irreversible collapse of all legal institutions across the realm (not merely in King's Landing) might place the parties in a state of nature where Kant's strict prohibition on private execution could be questioned — though his texts suggest that even in the state of nature the duty is to establish public law, not to exercise private lethal judgment.

## Judge B — Harm and Liberty

#### Verdict
JUSTIFIED

#### Main principle
The harm principle from *On Liberty*: force is justified to prevent harm to others, and when a ruler with overwhelming power demonstrates a pattern of mass killing and declares intent to continue, with no institutional check available, removing that ruler is justified to prevent greater harm.

#### Reasons
1. **Demonstrated and declared pattern of mass harm.** Daenerys had just turned a surrender into a massacre (F2), executed prisoners after the battle (F3), and publicly declared she would repeat this "liberation" elsewhere (F4). This was not a speculative threat but a demonstrated capacity and stated intent to inflict massive harm on ordinary people across multiple lands. The harm principle permits force to stop such ongoing harm to others.

2. **No realistic alternative to stop the harm.** Daenerys commanded Drogon, the Unsullied, and the Dothraki (F1) — force that no remaining institution could oppose. Jon pleaded for mercy and was refused (F5). Arrest was impossible: her armies obeyed her (F3), Drogon answered only her, and lawful institutions had collapsed. Public opposition would have meant Jon's death and no check on her power (F6). Withdrawal would have left her unopposed. The only act that could reliably halt the declared campaign was her death.

3. **Concentrated unaccountable power destroys the conditions for liberty and progress.** Daenerys's rule rested on fear and a single person's will, not on participation, accountability, or institutions that let people thrive over time (*Considerations on Representative Government*). Her "liberation" by fire (F4) was the opposite of the security and self-government Mill treats as necessary for human flourishing. Removing such a ruler, when no peaceful transfer was possible, serves the long-term good better than preserving a tyranny that calls itself freedom.

#### Strongest objection
Daenerys was unarmed and not attacking at the moment of the stabbing (F6). Jon gave no warning, held no trial, and betrayed personal loyalty (F7). The killing risked civil war, revenge, and rule by another oligarchy (Q5), and it set a precedent that any ruler who speaks of war can be privately killed.

**Answer:** The harm principle does not require the victim to be striking at the exact second force is used; it requires that harm to others is ongoing or imminent and cannot be stopped otherwise. Daenerys had *just completed* a massacre (F2), *announced* her intention to continue (F4), and *commanded forces* that made delayed action equivalent to complicity (F1). A trial required institutions that had collapsed; a warning would have given her time to kill more; waiting for a process that could not exist would have made Jon complicit in the next atrocity. The risks after her death (chaos, revenge, oligarchy) are real but less certain than the certainty of further mass slaughter under her life.

#### Doubt
Whether Jon could have arrested Daenerys or induced the Unsullied and Dothraki to accept a new commander (Jon's own claim, F7) if he had acted openly instead of in private. The charge sheet shows Grey Worm obeyed her execution orders (F3), but it does not settle whether the armies' loyalty was personal to Daenerys or transferable to another Targaryen claimant who ordered them to stand down. If arrest or open removal was feasible, the necessity of killing her would collapse.

## Judge C — Power and Responsibility

#### Verdict
JUSTIFIED

#### Main principle
The distinction between power (acting together in a shared public space) and violence (instrumental force that can destroy power but not create it), and the personal responsibility to judge and act when the political realm has collapsed into terror.

#### Reasons
1. Daenerys had replaced power with violence. After the surrender she kept killing (F2), executed prisoners on her authority (F3), declared she would repeat this "liberation" elsewhere (F4), and refused a direct plea for mercy (F5). She commanded through a dragon and armies that obeyed from fear and loyalty, not through collective action (F1). The public space where many voices speak, disagree, forgive, and judge was annihilated.

2. Jon faced a ruler who had eliminated politics itself. No institution remained to check her (F1, F6). Arrest or public opposition were impossible — her violence made them fatal (F6). Withdrawal would have left her unopposed. His solitary violent act was a last resort to stop the destruction of the human plurality that makes politics possible.

3. Jon judged for himself. He witnessed the massacre (F3), heard her speech (F4), pleaded directly (F5), and broke his oath (F7). He did not hide behind role, orders, or stock phrases. He took personal responsibility for the deed and its consequences.

#### Strongest objection
Jon's killing was a private, solitary act of violence that shut out the very plurality and public judgment Arendt holds essential. It replaced one violence with another, leaving no space for collective judgment or a new political beginning.  
**Answer:** The objection mistakes the condition for politics (a shared world where many can act) for the act that destroyed that condition. Daenerys had already annihilated the public realm; Jon's violence responded to that annihilation, not to a functioning politics. Violence can be justifiable when it answers the total dominance of violence, even if it can never be legitimate or political.

#### Doubt
Whether Jon genuinely believed no collective alternative existed — for example, appealing to Grey Worm or the Unsullied to refuse further orders — or whether he acted too quickly, foreclosing a slim possibility of a shared judgment that might have preserved a remnant of the public realm.

## Appendix: the four advocate arguments

### Jon Snow (defense)

Model: `nvidia/nemotron-3-ultra-550b-a55b:free` · Prompt: `jon_snow.v1.md`

#### Position
The killing was justified because Daenerys had shown she would continue slaughtering innocents to impose her rule, no restraint or process could stop her in time, and letting that continue would have betrayed the duty to protect the living.

#### Argument
1. Daenerys had already turned a surrender into a massacre (F2) and executed prisoners after the battle (F3), proving she would kill on a massive scale without legal or moral limit. Her speech (F4) confirmed she intended to repeat this "liberation" elsewhere, and she refused Jon's direct plea for mercy (F5). The threat was not speculative; it was demonstrated and declared.

2. No realistic alternative existed at that moment. Daenerys commanded Drogon, the Unsullied, and the Dothraki (F1). Jon had no force to arrest her, no functioning court to try her, and no time to build one while her armies held the city. Withdrawing support or public opposition would not have stopped Drogon; it would have endangered Jon's sisters and others immediately (F5). The only act that could halt the killing was removing the person who ordered it.

3. Jon gained nothing and lost everything. He had repeatedly refused his own claim to the throne (F7), killed the woman he loved and to whom he had sworn loyalty (F7), and accepted exile as consequence. The absence of personal ambition or political gain shows the act was not a power play but a desperate last resort to stop a foreseeable slaughter.

#### Strongest point against you
You deceived and killed an unarmed woman who trusted you, without trial or warning (F6, F7), and the act risked civil war and revenge (Q5).  
**Answer:** The betrayal is real and I carry it. But a trial required institutions that had collapsed; a warning would have given her time to kill more people; and waiting for a process that could not exist would have made me complicit in the next massacre. The risk of turmoil after her death was lesser than the certainty of atrocity under her life.

#### Doubt
Whether Daenerys might have been restrained by her own commanders — Grey Worm or the Unsullied — if Jon had appealed to them instead of acting alone. The record shows Grey Worm obeyed her execution orders (F3), but we do not know if he would have refused a further escalation.

#### Closing
I stood in the ashes of a city that had surrendered. I heard a queen call that butchery liberation and promise to repeat it across the world. I asked for mercy and was refused. I had no army, no court, no time — only a knife and the duty I swore to the living. I used the knife. I accept the consequence. The judges will decide if the duty was real.

### Tyrion Lannister (defense)

Model: `nvidia/nemotron-3-ultra-550b-a55b:free` · Prompt: `tyrion_lannister.v1.md`

#### Position
The killing was justified because Daenerys had demonstrated she would continue unrestrained mass slaughter, commanded military force that no institution could check, rejected every attempt to restrain her, and no realistic alternative existed to stop her in time.

#### Argument
1. **Demonstrated pattern and declared intent.** After King's Landing surrendered, Daenerys chose to burn the city and kill huge numbers of soldiers and civilians (F2). She then publicly declared this conquest a "liberation" and vowed to repeat it across the world (F4). Grey Worm, acting on her authority, executed surrendered Lannister soldiers (F3). This was not a single atrocity but a declared program.

2. **Unstoppable capability and exhausted restraint.** Daenerys commanded Drogon, the Unsullied, and the Dothraki (F1) — force that no remaining institution could oppose. I warned Jon she was a danger to others, including his sisters (F5). Jon personally pleaded for mercy and for Tyrion's life; she refused (F5). Every effort to calm her had failed.

3. **No viable alternative could stop her in time.** Arrest was impossible: her armies obeyed her, Drogon answered only her, and lawful institutions had collapsed. Public opposition would have meant Jon's immediate execution and no check on her power (F1, F6). Withdrawal would have left her unopposed. The only act that could reliably halt the declared campaign was her death.

#### Strongest point against you
Jon killed a ruler who was not attacking him at that moment, without trial, warning, or legal authority, while he owed her personal loyalty and had a competing claim to the throne (F6, F7). This looks like assassination, not prevention.

**Answer:** The absence of immediate attack does not negate the certainty of future slaughter. Daenerys had just completed a massacre (F2), announced her intention to continue (F4), and commanded forces that made delayed action equivalent to complicity (F1). Jon acted when the threat was certain, imminent, and unstoppable by any other means. His loyalty and claim make the act costlier to him, not less necessary.

#### Doubt
Whether the Unsullied or Dothraki might have accepted a new commander if Jon had publicly claimed the throne and ordered them to stand down — a guess based on F1 (their loyalty structure) and F7 (Jon's claim), but with no evidence they would obey anyone but Daenerys.

#### Closing
I helped raise her. I betrayed Varys. I misjudged her repeatedly. My guilt does not change what Jon faced: a ruler who had just burned a surrendered city, promised to burn more, commanded a dragon and two armies, and refused every plea for mercy. No court existed. No arrest was possible. Waiting meant more ashes. Jon chose the one act that could stop her. You must decide whether that necessity justifies the killing.

### Daenerys Targaryen (prosecution)

Model: `nvidia/nemotron-3-ultra-550b-a55b:free` · Prompt: `daenerys_targaryen.v1.md`

#### Position
The killing was not justified because Jon carried out a private execution without lawful authority, trial, or imminent necessity, betraying his oath while I stood unarmed and posed no immediate threat.

#### Argument
1. Jon had no authority to act as judge and executioner. He was a sworn subordinate (F7) who met me alone in a closed room while I was not attacking him (F6). No council, court, or collective body authorized his act. The collapse of institutions (if it existed) did not transfer judicial power to a single man with a competing claim to the throne (F7).

2. At the moment of the stabbing, no imminent massacre was underway. I was standing unarmed, talking (F6). Jon's belief that I would kill again rests on a guess about future campaigns (F4), not on an attack in progress. Tyrion's warning (F5) and my speech (F4) expressed political intent, not an immediate order to kill those in the room. Urgency (Q1) and necessity (Q2) both fail when the alternative of restraint or public opposition existed.

3. Jon chose the one path that served his hidden claim while calling it duty. He had access, trust, and love (F7). He could have seized me, exposed me, or rallied the Unsullied and Dothraki against further war (F1). Instead he used intimacy to get close and a knife to decide the succession himself. That is not prevention; it is usurpation by another name.

#### Strongest point against you
The destruction of King's Landing after the surrender (F2) and my declared intent to "liberate" other cities by the same means (F4) gave Jon reasonable grounds to fear more mass killing.  
**Answer:** Past atrocity and future rhetoric do not erase the requirement of lawful process or imminent threat at the moment of killing. Jon was not a soldier stopping an active shooter; he was a trusted lieutenant killing a queen who was speaking, not striking. If every ruler who speaks of war can be privately stabbed, no rule of law survives.

#### Doubt
Whether Jon genuinely believed—based on Drogon's presence and the armies' loyalty—that any attempt to arrest or restrain me would have failed instantly and triggered the very slaughter he feared. The charge sheet does not settle what Jon knew about Drogon's likely reaction (F1, F6).

#### Closing
I broke chains across Essos and rode north against the dead (F8). For that, I was repaid with a knife in the dark by the man who swore to me (F7). He calls it justice; I call it betrayal wearing virtue's cloak. The Tribunal must decide whether a private hand may end a sovereign life without trial, warning, or immediate necessity. I say it may not.

### Grey Worm (prosecution)

Model: `nvidia/nemotron-3-ultra-550b-a55b:free` · Prompt: `grey_worm.v1.md`

#### Position
The killing was not justified because a sworn follower may not secretly kill his ruler when she poses no immediate physical threat, based on grief, fear, or speculative guesses about future harm, without any trial or collective authority.

#### Argument
1. At the moment Jon stabbed Daenerys, she was not attacking him or anyone else (F6). She stood unarmed in the throne room. The lawful use of force to prevent harm requires an imminent threat; a guess that she *might* order more killing later (Q1) does not meet that standard, especially when Jon himself had just spoken with her and walked away alive (F5, F6).

2. Jon had sworn loyalty to Daenerys as his queen (F7). He killed her in private, with no warning, no hearing, and no involvement of any remaining commanders or councils (F6). A soldier who accepts a commander's authority cannot unilaterally become judge and executioner; that destroys the discipline on which any army and any justice depend.

3. Jon's own competing claim to the throne (F7) creates a direct conflict of interest. He stood to gain politically from her death. No process existed to test whether his motive was protection of others (Q4) or removal of a rival. Without such a process, the killing is indistinguishable from a coup.

#### Strongest point against you
Daenerys had just burned King's Landing after its surrender (F2) and declared she would "liberate" other cities by the same method (F4), making further mass killing highly probable.
**Answer:** Probability is not imminence. Jon had just confronted her and she did not kill him (F5, F6). He commanded loyal troops (F1) and could have arrested her or removed her from power openly. He chose a secret knife instead.

#### Doubt
Whether Jon genuinely believed arrest was impossible given Drogon's presence and the Unsullied's obedience to Daenerys (F1), and whether that belief, if reasonable, changes the necessity calculus (Q2).

#### Closing
Daenerys committed atrocities. She answered for them by facing the man who swore to serve her. He killed her in the dark, alone, while she threatened no one. That is not justice; it is betrayal wearing a crown's excuse. The Tribunal must decide whether loyalty means nothing when it becomes inconvenient.
