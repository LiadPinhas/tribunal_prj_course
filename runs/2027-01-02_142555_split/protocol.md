# Protocol — Case TRB-JS-001

- Run: `2027-01-02_142555_split`
- Profile: `split` (backend: `openrouter`)
- Commit: `2ee7e44`

Question: was Jon Snow justified in killing Daenerys Targaryen on purpose,
judged by what he knew at that moment?

Each judge ruled alone, without seeing any other judge's ruling. The three
rulings are reported separately, as given. They are not merged or counted.

## Rulings side by side

| | Judge A — Duty and Right | Judge B — Harm and Liberty | Judge C — Power and Responsibility |
|---|---|---|---|
| **Verdict** | **NOT JUSTIFIED** | **JUSTIFIED** | **NOT JUSTIFIED** |
| **Main principle** | The prohibition on private execution of judgment: no individual may arrogate to themselves the public authority to kill, even to prevent foreseen atrocities, b… | The harm principle: force is justified only to prevent harm to others, and when a ruler wields unchecked power to inflict mass injury, the duty to prevent that… | Politics happens among many different people. Freedom needs a public space where people speak, are seen, and act together. (From *The Human Condition*) |
| Model | `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia/nemotron-3-ultra-550b-a55b:free` |
| Prompt | `judge_a_duty.v1.md` | `judge_b_harm.v2.md` | `judge_c_power.v1.md` |

## Judge A — Duty and Right

#### Verdict
NOT JUSTIFIED

#### Main principle
The prohibition on private execution of judgment: no individual may arrogate to themselves the public authority to kill, even to prevent foreseen atrocities, because the maxim of unilateral lethal judgment cannot be universalized without destroying the very concept of lawful public order (Metaphysics of Morals, §§49–51, 55).

#### Reasons
1. Jon killed Daenerys without any public process—no trial, no warning, no collective decision—while she stood unarmed and not attacking him (F6). The maxim "I may kill a ruler I judge dangerous when institutions have collapsed" cannot be a universal law; if every subject acted on it, public right would cease to exist. Kant holds that the right to coerce belongs only to the omnilateral will expressed through public law, not to private conscience (Metaphysics of Morals, §§43, 49).

2. At the moment of the killing, Daenerys was not an imminent aggressor against Jon or anyone present (F6). She had committed and threatened future atrocities (F2, F3, F4), but Kant sharply distinguishes defense against a present unjust attack from punishment or prevention of predicted crimes. The latter requires public authority; the former does not arise when the person killed is not currently attacking (Metaphysics of Morals, §§49, 55). Jon treated her merely as an obstacle to be removed for the sake of predicted consequences, not as an end in herself (Groundwork, 4:429).

#### Strongest objection
The collapse of all functioning institutions and Daenerys's sole command of unstoppable force (Drogon, Unsullied, Dothraki — F1) created a de facto state of nature in which Jon, as the only person positioned to act, had a right to defend innocent life by lethal means against a declared future aggressor (F4, F5).

Answer: Even in a state of nature, Kant permits defense against a *present* attack, not private execution for *future* crimes (Metaphysics of Morals, §§49, 55). The duty to exit the state of nature by establishing public law remains; one does not acquire a private right to kill rulers by the mere absence of courts. Jon's epistemic certainty about future harm (F2, F4) does not convert prevention into public justice.

#### Doubt
Whether the complete absence of any conceivable public authority capable of restraining Daenerys — no court, no rival power, no mechanism of arrest while she alone controlled Drogon and the armies (F1, F6) — means the situation had regressed so far into a state of nature that the right to protect innocent life from an imminent, unstoppable aggressor fell to the only person able to act, making the killing a tragic but permissible exercise of private defense rather than usurped public judgment.

## Judge B — Harm and Liberty

#### Verdict
JUSTIFIED

#### Main principle
The harm principle: force is justified only to prevent harm to others, and when a ruler wields unchecked power to inflict mass injury, the duty to prevent that harm falls on whoever can act, because no institution remains to do it.

#### Reasons
1. **Imminent, large‑scale harm was highly likely.** Daenerys had just burned a surrendered city, killing huge numbers of soldiers and ordinary people (F2), and her forces executed prisoners on her authority (F3). She then declared the sack a liberation and said she would “free” other lands in the same way (F4). She alone commanded the dragon and the armies that had just obeyed her (F1). On these facts, a reasonable person in Jon’s position would judge that further mass killing was very likely and would begin soon. (Guess: she would order Drogon and her armies against new targets. Facts behind: F1, F2, F4.)

2. **No realistic non‑lethal alternative existed at that moment.** Jon had no force to arrest or restrain her while Drogon, the Unsullied, and the Dothraki answered only to her (F1, F6). Lawful institutions had collapsed; there was no court, no jail, no rival power capable of holding her (Q3). Public opposition or withdrawal of support would not stop a ruler who controls overwhelming force and has already rejected mercy (F5). Doing nothing meant accepting a foreseeable reign of terror; killing her was the only available means to interrupt it. (Guess: any attempt to seize her would have failed, probably costing Jon his life without saving anyone. Facts behind: F1, F3, F6.)

3. **The quality of life under her rule would destroy the conditions for human flourishing.** Mill argues that liberty, security, and the ability to pursue one’s own good are essential to happiness. Daenerys’s declared method — conquest by fire, execution of surrendering enemies, rule by personal decree — eliminates all three. Her past achievements (F8) do not cancel the recent trajectory (E4). Preventing the entrenchment of such a regime serves the long‑run good of everyone subject to it.

#### Strongest objection
She was unarmed, not attacking Jon, and in his power; he killed her without trial or warning after deceiving her trust, and her death may throw the realm into civil war, revenge, or rule by another narrow clique (F6, F7).

**Answer:** The harm principle does not require waiting for a sword to be raised against oneself. It asks whether force is necessary to prevent harm to *others*. Daenerys had just used her unique command of destructive power (F1) to inflict catastrophic harm on a surrendered population (F2, F3) and announced her intent to repeat it (F4). She refused a direct plea for mercy (F5). Jon’s act was not punishment for past deeds; it was prevention of imminent future harm. The risks of instability after her death are real, but they are risks of *transition*, whereas leaving her in power carried the near‑certainty of *continued mass killing*. Between a probable transition crisis and a predictable harvest of death, the former is the lesser evil.

#### Doubt
Whether Daenerys was bluffing about “liberating” other lands, or whether Jon could have restrained her long enough for some other power to emerge. If she would not have acted on her speech (F4), or if Drogon or her commanders could have been turned against her without her death (F1), then the killing was not necessary. The facts behind this doubt are F1, F4, and F6.

## Judge C — Power and Responsibility

#### Verdict
NOT JUSTIFIED

#### Main principle
Politics happens among many different people. Freedom needs a public space where people speak, are seen, and act together. (From *The Human Condition*)

#### Reasons
1. Jon's killing was a solitary act of violence, not an exercise of power. Power comes from people acting together (F6: he met her alone; no trial, no warning, no group decision). By acting alone in secret, he replaced Daenerys's tyranny with his own unilateral violence, failing to create or restore the public space where freedom appears.
2. Daenerys had already destroyed the public realm through terror (F2: burned a surrendered city; F3: executed prisoners on her authority; F4: declared intent to continue "liberation" by the same means). But Jon's response did not reopen that realm—it bypassed it. He used deception and private force (F6: she was not attacking him, trusted him), the very methods of tyranny, to remove a tyrant. The method contradicts the principle that freedom requires acting and speaking together.

#### Strongest objection
Daenerys commanded unmatched violence (F1) and had just used it against a surrendered population (F2, F3), declaring she would continue (F4). No institution existed to restrain her. Jon had no power to arrest her (F1, F6). Waiting meant more deaths (guess based on F2, F4). In this vacuum, his solitary violence was the only way to stop the machine of terror.

Answer: The vacuum was real, but violence is "utterly incapable of creating power." Jon's deed stopped one person but did not—and could not—create the collective foundation for a new political order. It left only another vacuum. The justification of a violent act cannot rest on the hope that something better might emerge from the ruins it creates; it must be judged by its own method. His method was the negation of politics.

#### Doubt
The assumption that Jon had no possible way to act publicly—even a public denunciation to her armies, an appeal to the Unsullied's own judgment, or a refusal to legitimize her rule—might be wrong. If some fragment of public space remained (e.g., the Unsullied's own capacity for judgment, or the presence of other lords), then Jon's turn to private killing was premature. Facts behind: F1 (armies obeyed her), F6 (he met her alone), but the series shows other figures (Tyrion, Davos, Northern lords) existed. If they could have been rallied, the killing was not necessary.

## Appendix: the four advocate arguments

### Jon Snow (defense)

Model: `nvidia/nemotron-3.5-super-vl:free` · Prompt: `jon_snow.v1.md`

#### Position
The killing was justified because, on what Jon then knew, Daenerys had already massacred a surrendered city, declared she would repeat it elsewhere, and commanded forces no one else could restrain, leaving lethal force as the only apparent way to stop more killing.

#### Argument
1. The danger was real and I saw it with my own eyes. After the bells rang, Daenerys kept burning King's Landing and killed huge numbers of soldiers and ordinary people (F2). I watched Grey Worm, acting on her authority, execute Lannister soldiers who had surrendered (F3). Then she called that conquest a liberation and said she would free other lands in the same way (F4). On those facts, I judged that more mass killing was likely and close enough to matter. (Guess: she would order Drogon and her armies to attack other cities. Facts behind: F1 and F4.)

2. I had no realistic way to stop her at that moment. She alone commanded Drogon, the Unsullied, and the Dothraki (F1). Tyrion warned me she was a danger to others, including my sisters; I begged her for mercy, and as I understood her, she refused (F5). I met her alone in the throne room; she was unarmed and not attacking me, and there was no trial or warning (F6). Trying to arrest or restrain her would have meant confronting a dragon and armies that obeyed only her, with no court to turn to. (Guess: any attempt to seize her would have failed, probably costing me my life without saving anyone. Facts behind: F1, F3, and F6.)

3. I acted from duty, not ambition, and I gained nothing. I loved Daenerys and had sworn her loyalty; by birth I had a claim to the throne, but I had said many times I did not want to use it (F7). Tyrion's words influenced me, I deceived someone who trusted me, and I used no public process (F5, F6). I broke my oath and betrayed her love. But I judged that letting a foreseeable massacre happen would be a worse betrayal of my duty to protect the weak. (Guess: more killing would follow if she lived. Facts behind: F2 and F4.)

#### Strongest point against you
She was unarmed, not attacking me, and in my power; I killed her without trial or warning after deceiving her trust, and she had done nothing to me at that moment. That is a grave breach of oath, and her death may throw the kingdom into turmoil (guess based on F1 and F7). I do not deny any of it. But I was not executing a prisoner; I was trying to stop someone who had just burned a surrendered city and said she would do it again, while no one else present could restrain her or her dragon. I cannot know for certain she would have killed again, but on what I saw and heard, doing nothing was the greater betrayal.

#### Doubt
The one fact that could change the outcome is whether Daenerys could have been stopped without killing her—whether she was bluffing about other lands, or whether I could have restrained her long enough for others to act. Facts behind: F4 (she said she would liberate other lands the same way), F6 (she was unarmed and not attacking me at that moment), and F1 (only she controlled Drogon). If either guess is wrong, the killing was not necessary.

#### Closing
I loved her and swore her my oath. I broke both. She stood unarmed before me, and I stabbed her. I do not claim that act was clean. I saw her burn a city that had surrendered, heard her say she would do it again, and knew no court or cell could hold her while Drogon and her armies obeyed only her. I acted to stop more killing, not to take a throne I do not want. Whether that was enough to make it right is not mine to decide. I only ask the Tribunal to judge me by what I knew then, and to remember that I gained nothing.

### Tyrion Lannister (defense)

Model: `nvidia/nemotron-3.5-super-vl:free` · Prompt: `tyrion_lannister.v1.md`

#### Position
Jon's killing of Daenerys was justified because, at that moment, he reasonably knew she had just massacred a surrendered city, commanded an army and dragon that had just obeyed her in doing so, refused a direct plea for mercy, and declared she would repeat such conquests across the world, leaving no realistic way to stop her except killing her.

#### Argument
1. She had the means and had just used them. Daenerys commanded Drogon, the Unsullied, and the Dothraki (F1). After the bells rang and King's Landing surrendered, she kept attacking and killed huge numbers of soldiers and ordinary people (F2), and her forces executed surrendered Lannister soldiers on her authority (F3). I helped raise her to power, I misjudged her repeatedly, and I betrayed Varys in the process; I badly need to answer for those failures. Given what she had just done and what she controlled, it was a reasonable guess—not proof—that if she remained in command she would use that force again (facts behind the guess: F1, F2, F3).

2. Her words and her refusal closed the door on restraint. She called the sack a liberation and said she would free other lands in the same way (F4). Tyrion warned Jon that she was a danger to others, including Jon's sisters; Jon begged her to spare Tyrion and show mercy to her opponents, and she refused (F5). I was wrong to believe I could counsel her back from this, and my guilt cannot justify rushing Jon, but the facts Jon faced were a promise of more conquest and a direct rejection of mercy.

3. The alternatives were not real ones in that room. Jon met her alone; she was not attacking him, and there was no trial or warning (F6). He had no force to arrest her while Drogon and her armies obeyed her (F1), and his own competing claim to the throne (F7) made him a rival, not an officer with a jail. If Jon did nothing, the likely result—again a guess, not proof—was continued rule by a ruler who would not stop and who had already threatened his family (F5), with ordinary people as the probable victims (F2). Killing her carried risks: succession fighting, revenge, and civil war. But leaving her in place carried a foreseeable, far larger harvest of death.

#### Strongest point against you
Daenerys was standing still in the throne room, not attacking Jon, and had been given no trial or warning (F6); she had also freed enslaved people and fought the Army of the Dead (F8). Killing her was therefore an extrajudicial execution by a man with his own competing claim (F7), and it cannot be defended as necessary unless one assumes future crimes that have not yet happened.

Answer: Jon's duty was not to wait for her to strike him personally. She had just used her forces to massacre a surrendered population (F2, F3) and announced she would do the same elsewhere (F4). Her earlier good acts (F8) do not erase that recent conduct (E4). Jon's claim (F7) is a reason to scrutinize his motive, not a reason to ignore the danger she posed; he asked her for mercy and she refused (F5). The killing was not premeditated ambition but a last response to a commander who would not stop and who alone controlled the means to repeat the atrocity.

#### Doubt
The one fact that could flip this is whether Jon had any realistic, non-lethal way to remove or restrain her in that room—whether by arresting her, relying on Drogon, or appealing to her remaining loyalists—because if such a way existed, killing her was not necessary (Q2). We only know she refused mercy and commanded unmatched force (F1, F5); we cannot prove what would have happened otherwise (E2).

#### Closing
I ask you to judge Jon by what he knew then, not by later comfort. Daenerys had just burned a surrendered city, her armies had executed prisoners on her word, and she said she would liberate the world by the same fire. Jon pleaded for mercy; she refused. No one else could stop her, and waiting meant more dead. He acted to prevent a foreseeable reign of terror, not to seize a throne he claimed he never wanted. The killing carries its own guilt and risks, but inaction carried a heavier, predictable price. Decide whether one death was a fair cost to stop a slaughter that had already begun.

### Daenerys Targaryen (prosecution)

Model: `nvidia/nemotron-3.5-super-vl:free` · Prompt: `daenerys_targaryen.v1.md`

#### Position
The killing was not justified: Jon Snow carried out a private execution that no court, council, or army authorized, acting on guesses and political fear while I stood before him and was not attacking him.

#### Argument
1. **No authority, no process.** The attack continued after the surrender and killed ordinary people (F2), and my speech announced more conquests in the same manner (F4). But none of that authorized Jon to act alone. He met me alone; I was not attacking him; there was no trial, no warning, no group decision, and no attempt to restrain me first (F6). He held no office that permitted him to execute a ruler, and the collapse of lawful institutions does not turn one man’s sword into a judgment (Q3). I commanded Drogon, the Unsullied, and the Dothraki (F1), but command is not a death sentence Jon may carry out in secret.

2. **Necessity fails.** Because I was not attacking him when he killed me (F6), Jon had time to withdraw his support, oppose me publicly, negotiate, or seek to restrain me (Q2). Tyrion warned that I was a danger to his sisters (F5), and I refused to spare Tyrion (F5), but a warning is not an imminent, unavoidable threat. Jon chose lethal violence on his own initiative when other courses were still open.

3. **Motive was fear and divided loyalty, not judgment.** He loved me and had sworn loyalty, yet also had a competing claim he said he did not want (F7). He acted after Tyrion told him I was a danger to his sisters (F5), and he begged me for mercy only to kill me when I refused (F5). That is political fear dressed as necessity, and it repeats the very unilateral violence he claimed to stop.

#### Strongest point against you
It will be said that I had just burned King’s Landing after the bells and announced I would “liberate” more lands the same way (F2, F4), so Jon reasonably feared more mass murder, including of his family (F5). That is fair. But reasonable fear does not create authority to kill without process (Q3, F6). Jon could have opposed me publicly or withdrawn his support; instead he stabbed me in private while I was not attacking him, with no one to judge his act but himself.

#### Doubt
What if Jon knew, from the destruction at King’s Landing and my speech (F2, F4), that I would immediately order Drogon and the Unsullied—who answered only to me (F1)—to kill his sisters and others, and that no restraint was possible? This is a guess based on F1, F2, and F4. If that imminent, unstoppable threat were certain, the necessity question (Q2) might flip, but the charge sheet leaves it unclear whether killing me was the only realistic way to stop me at that moment.

#### Closing
You heard what I did. After the surrender, I kept burning King's Landing and killed ordinary people (F2). Then I announced more conquests in the same manner (F4). Yet Jon met me alone, and I was not attacking him when he stabbed me without trial, warning, or any decision by others (F6). He acted on Tyrion's warning and fear for his sisters (F5), not on lawful judgment. Even granting my past (F8), that does not give Jon a private executioner's authority. Decide whether one man may kill in secret because he guesses what comes next.

### Grey Worm (prosecution)

Model: `nvidia/nemotron-3.5-super-vl:free` · Prompt: `grey_worm.v1.md`

#### Position
The killing was not justified: Jon stabbed a queen who was not attacking him, acted on guesses about what she might do, and claimed for himself the power to judge and execute the person to whom he had sworn loyalty.

#### Argument
1. A sworn follower may not kill his ruler in secret. Jon swore loyalty to Daenerys (F7). He met her alone when she was not attacking him (F6), and he stabbed her without warning (F6). Grief, fear, or a guess about the future does not justify killing a ruler who poses no immediate physical threat.

2. Jon claimed executive power he did not have. There was no hearing and no group decision (F6). Almost no neutral institutions were left, but that collapse did not give one man the power of life and death (Q3). Who gave Jon the right to decide for everyone? No one.

3. Necessity was never proved, and Jon stood to gain. Daenerys committed atrocities at King's Landing (F2), and her forces killed surrendered prisoners (F3); I admit those acts, and I admit that I myself carried out executions of prisoners. I also admit that my grief and loyalty bias me. Yet at the throne room she was not attacking (F6), and Jon had to prove that killing was the only way to stop what came next. Alternatives existed: arrest, restraint, withdrawal of support, or public opposition (Q2). He chose secrecy, and his own claim to the throne meant he personally gained (F7). Fear alone is no proof.

#### Strongest point against you
The strongest point against me is this: Daenerys had just burned King's Landing after the surrender (F2), said she would "liberate" other lands the same way (F4), and Tyrion warned she would kill Jon's sisters (F5). Jon could reasonably fear that more mass murder was imminent and that he was the only one placed to stop it.

Answer: Even if that fear was reasonable, it remains a guess about future harm (Q1), not proof of an attack already under way (F6). Killing to punish past crimes is different from killing to stop an immediate threat. Jon had alternatives (Q2), and he acted in secret while standing to gain from her death (F7). My own bias does not turn a dagger in the dark into justice.

#### Doubt
Doubt: We do not know whether Daenerys was about to order Drogon to attack another city or person the moment Jon stabbed her. F6 says she was not attacking him, but it does not record her next command. If it were proven that she was seconds from ordering Drogon to burn Winterfell or kill Jon's sisters, and that arrest was impossible because Drogon and the armies answered only to her (F1), then the killing might be necessary. That is a guess; the facts behind it are F1, F4, and F5.

#### Closing
Jon Snow swore loyalty to Daenerys (F7). He met her alone, when she was not attacking him (F6), and stabbed her in secret. He offered no hearing, no warning, and no chance for others to judge (F6). He acted on fear and on a guess about what she might do, not on an attack that was happening. His own claim to the throne means he stood to gain (F7). Daenerys did wrong at King's Landing (F2, F3), but wrongs are answered by process, not by a dagger in the dark. A soldier who kills his queen because he fears the future has committed betrayal, not justice. I ask the Tribunal to find the killing NOT JUSTIFIED.
