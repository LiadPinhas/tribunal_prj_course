# Protocol — Case TRB-JS-001

- Run: `2027-01-02_143136_split`
- Profile: `split` (backend: `openrouter`)
- Commit: `c36579c`

Question: was Jon Snow justified in killing Daenerys Targaryen on purpose,
judged by what he knew at that moment?

Each judge ruled alone, without seeing any other judge's ruling. The three
rulings are reported separately, as given. They are not merged or counted.

## Rulings side by side

| | Judge A — Duty and Right | Judge B — Harm and Liberty | Judge C — Power and Responsibility |
|---|---|---|---|
| **Verdict** | **NOT JUSTIFIED** | **JUSTIFIED** | **JUSTIFIED** |
| **Main principle** | The categorical imperative: act only on a maxim that can be universal law, and treat humanity always as an end in itself, never merely as a means. The duty not… | The harm principle from *On Liberty*: force is justified to prevent harm to others, and when a ruler with overwhelming power has demonstrated willingness to ki… | The principle that political legitimacy depends on a shared public space where many voices can speak and act together, and that violence by a single hand—wheth… |
| Model | `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia/nemotron-3-ultra-550b-a55b:free` |
| Prompt | `judge_a_duty.v1.md` | `judge_b_harm.v2.md` | `judge_c_power.v1.md` |

## Judge A — Duty and Right

#### Verdict
NOT JUSTIFIED

#### Main principle
The categorical imperative: act only on a maxim that can be universal law, and treat humanity always as an end in itself, never merely as a means. The duty not to execute without public authority holds even when institutions have collapsed.

#### Reasons
1. The maxim Jon acted on — "a private subject may kill a ruler he judges to be a future threat when lawful institutions have collapsed" — cannot be universalized without destroying the possibility of public legal order. If every subject who fears a ruler's future acts may kill that ruler, no stable authority can exist, and the very concept of public right is undermined (F6, F7: Jon had sworn loyalty to Daenerys as queen; he met her alone without trial, warning, or any public process).

2. Jon treated Daenerys merely as a means to prevent future harm, not as an end in herself. She was unarmed, not attacking him, and received no attempt at restraint, no hearing, and no warning before he stabbed her (F6). Killing a person to avert predicted consequences, however grave, uses that person as a tool for others' safety rather than respecting their inherent dignity.

3. No lawful authority empowered Jon to execute. The collapse of courts and the fact that Daenerys's forces controlled the city (F1, F3) do not transfer public authority to a private individual. Jon was a subject who had sworn fealty (F7); he had no commission, no legal process, and no public mandate. Private preventive killing by a subject remains forbidden even when the sovereign commits atrocities.

#### Strongest objection
The defense argues necessity: Daenerys had just burned a surrendered city (F2), announced further conquests (F4), commanded Drogon and two armies (F1), refused mercy (F5), and no realistic alternative — arrest, negotiation, public opposition — could stop her (F1, F3, F6). Jon acted to defend innocents from foreseeable massacre, not for ambition (F7).

Answer: Kantian ethics judges the maxim, not the consequences. Even granting the defense's factual predictions, the maxim of private preventive execution by a subject cannot be universalized. The duty not to usurp public authority is strict; the absence of justice does not license private individuals to become executioners. A rule that permits killing a ruler on one's own judgment of future threat makes all authority contingent on private fear, which is the opposite of public right.

#### Doubt
Whether the situation constituted a complete state of nature in which all legitimate public authority had truly dissolved, such that the prohibition on private execution might not apply in the same way. Jon had sworn loyalty to Daenerys as queen (F7), recognizing her authority until the moment he killed her; if her rule was not legitimate authority but mere tyranny backed by force, the analysis might shift. But on the agreed facts, Jon acted as a subject against his sworn sovereign, not as a participant in a constituted resistance with public standing.

## Judge B — Harm and Liberty

#### Verdict
JUSTIFIED

#### Main principle
The harm principle from *On Liberty*: force is justified to prevent harm to others, and when a ruler with overwhelming power has demonstrated willingness to kill civilians en masse after surrender and declared intent to continue, with no institutional check available, individual action to stop that harm is justified.

#### Reasons
1. **Demonstrated pattern and declared intent of mass harm.** Daenerys continued attacking King's Landing after the surrender bells rang, killing huge numbers of soldiers and ordinary people (F2), and executed surrendered prisoners on her authority (F3). She then publicly called this slaughter a liberation and announced plans to repeat it in other lands (F4). This was not speculation about future harm; it was a demonstrated pattern combined with an explicit declaration of intent to continue. From a utilitarian standpoint, the expected harm of her continued rule was catastrophic and ongoing.

2. **No effective institutional or non-lethal alternative existed.** Daenerys alone commanded Drogon, the Unsullied, and the Dothraki (F1). Grey Worm had already shown he would execute prisoners on her word (F3). Jon had pleaded for mercy and been refused (F5). Arrest or restraint would have required overcoming her personal military power with no guarantee of success and high risk of immediate retaliation. Negotiation had failed. Public opposition would likely be crushed and endangered Jon's sisters (F5). Withdrawal of support would not disarm her. In the complete collapse of lawful institutions, the harm principle operates directly: the only available means to prevent the next massacre was removing the person who ordered and could execute it.

3. **The killing targeted the source of unaccountable power, not a rival claimant.** Jon held a competing claim by birth but had repeatedly refused to use it (F7). He acted against personal loyalty and love (F7), gaining nothing for himself. The act was directed at a ruler who concentrated all military power in her own person, answered to no institution, and used that power to kill civilians after surrender. Removing such a ruler aligns with the Millian concern that unchecked power in one person's hands destroys the conditions for liberty and progress over time.

#### Strongest objection
Jon killed Daenerys in private, without trial or warning, while she was not attacking him (F6). He acted as sole executioner in a collapsed legal order, and his motive was mixed with fear for his family and his own rival claim (F5, F7). This extra-legal killing risks normalizing tyrannicide by private judgment, potentially leading to cycles of violence, martyrdom, or rule by another unaccountable faction (Grey Worm, the Unsullied).

**Answer:** The objection correctly identifies the procedural defect and the risks of extra-legal action. But Mill's harm principle does not require a functioning court when the ruler *is* the only law and uses that power to kill civilians. The urgency was not that she was about to strike Jon in the throne room, but that she commanded the forces that had just burned a surrendered city and declared she would do it again (F2, F4). The alternatives were not merely inconvenient; they were practically non-existent given her sole control of Drogon and the armies (F1, F3). The risks of killing her (civil war, revenge, oligarchy) are real but speculative, while the harm of her continued rule was demonstrated, declared, and immediate. When institutions have utterly failed, the harm principle permits—indeed requires—preventing the greater harm by the only means available.

#### Doubt
Whether Jon could have physically restrained Daenerys in the throne room long enough to remove her from power without killing her. The agreed facts say she was unarmed and not attacking him (F6), but she alone commanded Drogon and the armies (F1) and had just refused mercy (F5). If restraint was feasible and would have led to her effective removal, the killing was not necessary. This factual uncertainty about the physical possibility of non-lethal removal in that specific encounter is the assumption most likely to flip the verdict.

## Judge C — Power and Responsibility

#### Verdict
JUSTIFIED

#### Main principle
The principle that political legitimacy depends on a shared public space where many voices can speak and act together, and that violence by a single hand—whether by a ruler or by one who kills a ruler—can be justified only as a last resort to prevent the total destruction of that space, while recognizing that violence itself never creates power.

#### Reasons
1. Daenerys had already abolished the shared political space by using overwhelming violence (dragon, Unsullied, Dothraki) against a surrendered city (F2), executing prisoners on her authority (F3), and declaring her intention to repeat this “liberation” elsewhere (F4). She ruled through terror, not through power arising from collective action, leaving no functioning public realm in which Jon could have sought a collective judgment.
2. Jon personally witnessed the atrocities (F2, F3), heard Daenerys refuse mercy when he pleaded for it (F5), and knew she alone commanded the instruments of further violence (F1). With institutions collapsed and her forces loyal to her, no lawful restraint or public trial was feasible. He acted on his own judgment, taking personal responsibility rather than hiding behind his role as her subject or lover (F7).
3. His act, though violent and private, was a last resort to prevent foreseeable mass killing. He did not act for personal gain (he had repeatedly renounced his own claim, F7) but to stop a ruler who had made violence the only language. The method was violent, but the alternative was the continuation of violence on a larger scale.

#### Strongest objection
Jon killed Daenerys in secret, without trial or warning, acting as a solitary executioner. This itself violates the principle that politics requires many voices and public accountability; even a tyrant deserves a public process, and Jon’s private violence further erodes the public realm.

**Answer:** While a public process would be ideal, Daenerys controlled all coercive power (F1) and had just demonstrated she would not submit to any constraint (F5). Any attempt at public arrest or trial would have required overpowering Drogon and her armies, likely causing more deaths and failing. Jon’s solitary act was the only effective way to halt the violence, and he bore full responsibility for it, answering for it with his own life thereafter.

#### Doubt
The assumption that no collective action was possible at that moment. If Jon could have rallied Northern forces, remaining Westerosi lords, or even elements of the Unsullied to detain Daenerys and establish a council, then a political alternative existed and his private killing was not necessary. This assumption rests on the fact that he was alone in the throne room (F6) and the armies’ loyalty to Daenerys (F1), but the series does not fully explore whether a coordinated effort could have succeeded.

## Appendix: the four advocate arguments

### Jon Snow (defense)

Model: `nvidia/nemotron-3.5-super-vl:free` · Prompt: `jon_snow.v1.md`

#### Position
The killing was justified as a last resort because Jon saw Daenerys massacre a surrendered city, heard her plan to repeat it, and knew she alone commanded the forces that could do it again, with no time or lawful way to stop her.

#### Argument
1. The danger was real and already visible. Jon saw the bells ring and Daenerys keep burning King's Landing with Drogon, killing soldiers and ordinary people (F2). He saw Grey Worm execute surrendered Lannister soldiers on her authority (F3). She commands Drogon, the Unsullied, and the Dothraki (F1). Afterward she called the slaughter a liberation and said she would free other lands in the same way (F4). This was not fear of a crown; it was fact he witnessed.

2. No lawful restraint was open to him at that moment. Tyrion warned Jon that Daenerys was a danger to others, including his sisters, and Jon begged her to spare Tyrion and show mercy to her opponents; she refused (F5). He met her alone in the throne room. She was unarmed and not attacking him (F6), yet she alone controlled Drogon and her armies (F1). There was no court to call, no guard to summon, and no time to build a case while she could order another burning.

3. He acted from duty, not ambition, and gained nothing. He loved Daenerys and had sworn her loyalty; by birth he held a competing claim he had repeatedly said he did not want to use (F7). He broke his oath, deceived her trust, and killed with no sense of victory (F6, F7). Her earlier good deeds—freeing slaves, fighting the Army of the Dead (F8)—do not erase what she did after the bells, and he weighed both together (F4, F8).

#### Strongest point against you
Daenerys was unarmed in the throne room, not attacking Jon, and received no trial or warning. Jon deceived someone who trusted him, tried no public process, and the killing may throw the kingdom into turmoil. That is a serious objection. My answer: Jon could not arrest or restrain a ruler who alone commanded Drogon and her armies (F1), and he had just heard her refuse mercy and announce further conquests (F4, F5). Letting a foreseeable massacre proceed would have been the greater betrayal. Any turmoil is a guess, not a certainty, measured against the slaughter he had already seen (F2).

#### Doubt
Could Jon have restrained Daenerys long enough for others to act, or would she have ordered Drogon to kill them? This is a guess. The facts behind it are that she was unarmed (F6) but alone commanded Drogon and her armies (F1), and she had just refused mercy (F5). If restraint was possible, the killing was not necessary.

#### Closing
I loved Daenerys and swore her my loyalty. I broke that oath because I saw what she had done and heard what she said she would do. She was unarmed when I killed her, and I deceived her trust. I tried no court, and I know the realm may suffer for it. But I had seen the bells rung and the burning continue. I had heard her refuse mercy. I acted to stop more killing, not to take a throne I do not want. Judge me by what I knew then, not by what comes after.

### Tyrion Lannister (defense)

Model: `nvidia/nemotron-3.5-super-vl:free` · Prompt: `tyrion_lannister.v1.md`

#### Position
The killing was justified because Jon knew Daenerys had just massacred a surrendered city, declared she would repeat that conquest elsewhere, commanded Drogon and armies that obeyed her, and refused mercy, leaving no realistic alternative to prevent foreseeable mass murder.

#### Argument
1. She had already shown what she would do, and said she would do it again. F2 records that after the bells she kept attacking King's Landing with Drogon, killing huge numbers of soldiers and ordinary people. F4 records her speech calling the conquest a liberation and announcing plans to free other lands in the same way. Jon could reasonably expect further massacres if she remained in power (guess; facts behind it: F2, F4).

2. Every realistic alternative had failed or was out of reach. She commanded Drogon, the Unsullied, and the Dothraki (F1). Grey Worm was already executing surrendered soldiers on her authority after the surrender (F3). Tyrion warned Jon that she was a danger, and when Jon asked her to spare Tyrion and show mercy to opponents, she refused, as Jon understood her (F5). Arresting or restraining her would have meant confronting Drogon and armies that obeyed her; negotiation had just failed; withdrawing support would not disarm her; and public opposition would likely be crushed and endanger Jon's sisters (guess; facts behind it: F1, F3, F5). Her earlier good acts (F8) do not cancel what she had just done (F2).

3. The people at risk were ordinary civilians and anyone who disagreed with her. F2 shows the mass killing after surrender; F5 identifies danger to Jon's sisters and others who opposed her. Killing her carried real harms: uncertain succession, revenge, possible fighting—and I do not argue that a good result automatically makes the method right. But weighed against a ruler with Drogon and two armies who had just burned a surrendered city and promised more of the same, Jon could reasonably judge that only her death would stop the next massacre (guess; facts behind it: F1, F2, F4).

#### Strongest point against you
Jon killed Daenerys in the throne room while she was not attacking him, without trial or warning (F6). He acted as sole executioner in a collapsed legal order. His motive may have been mixed: love, loyalty, his own competing claim, and fear for his sisters (F7). I must also admit my own failures: I helped raise Daenerys to power, I betrayed Varys, I misjudged her many times, and I badly need to make up for them. That guilt may push me to excuse Jon's haste.

Answer: Even so, the facts at that moment were stark. She had just burned a surrendered city (F2), commanded Drogon and forces that had already executed prisoners on her word (F1, F3), and announced further conquests (F4). A public process was impossible because she controlled the city and its armies, and an arrest attempt would have required overpowering Drogon and the Unsullied/Dothraki with no certainty of success (guess; facts behind it: F1, F3, F6). Her refusal of mercy (F5) left no off-ramp. Jon's claim and fears do not erase the danger to innocents (F2, F5).

#### Doubt
Could Jon have taken Daenerys alive in the throne room? F6 says she was not attacking him and they were alone; we do not know how Drogon would have reacted to an arrest attempt or whether Jon could have restrained her long enough to remove her from power. If Drogon would have stood down or if Jon could have detained her without killing her, then killing her was not necessary (guess; facts behind it: F1, F6). This is the one uncertainty that could flip the verdict.

#### Closing
I helped put her on that path. I betrayed Varys. I misjudged her again and again, and I need to answer for those failures. But a prediction is not proof, and Jon knew only what he could see: a city in ashes after the bells, a queen who called it liberation and promised more, armies and a dragon that obeyed her, and a refused plea for mercy. He had no trial, no cell, no force strong enough to hold her. He chose to stop a foreseeable slaughter rather than watch it repeat. Judge whether that choice, made at that moment, was right.

### Daenerys Targaryen (prosecution)

Model: `nvidia/nemotron-3.5-super-vl:free` · Prompt: `daenerys_targaryen.v1.md`

#### Position
The killing was not justified because Jon Snow carried out a private execution that no one authorized, acting on guesses, Tyrion's persuasion, and political fear rather than any lawful judgment.

#### Argument
1. Jon had no authority to kill. He met Daenerys alone in the throne room; she was not attacking him; there was no trial, no warning, no group decision, and no attempt to restrain her first (F6). He had sworn loyalty to her while holding a competing claim he said he did not want to use (F7). A private stabbing is not a judgment; it is an execution without legal or political authority.

2. He acted on guesses, not facts. Tyrion warned that Daenerys was a danger to others, including Jon's sisters, and Jon understood her refusal to show mercy as final (F5). Her speech announced future wars, but stated plans are not imminent acts (F4). At the moment he struck, no one knew what she would actually have done next (F6). Any belief that she was about to order more massacres is a guess built on F1 (she commands Drogon, the Unsullied, and the Dothraki), F4, and F5, and it cannot substitute for proof of immediate necessity.

3. He did the very violence he claimed to prevent, and his motives were mixed with fear. Jon loved her and had sworn loyalty (F7), yet he killed her because he feared what she would do and what her power meant for his sisters and his own rival claim (F5, F7). He never tried to arrest or restrain her, negotiate, withdraw support, or oppose her publicly (F6; Q2). By killing his queen in secret, he became the unaccountable ruler he claimed to oppose.

#### Strongest point against you
Daenerys had just kept attacking King's Landing after the bells, killed huge numbers of soldiers and ordinary people, called the slaughter liberation, and announced more conquests in the same way (F2, F4). She had refused mercy when Jon asked (F5), and everyone who opposed her had good reason to fear her power (F1, F5). Jon may reasonably have believed another massacre was coming and that killing her was the only way to stop it.

Answer: I admit those facts. The attack continued after surrender, ordinary people died, my speech promised more wars, and my power made open opposition dangerous. But past wrongs and feared future wrongs do not grant Jon a private executioner's authority. At the moment he stabbed me, I was not attacking him, there was no trial or warning, and he made no attempt to restrain me first (F6). Whether I deserved to be stopped is not the question; whether Jon was justified in killing me at that moment, without lawful judgment, is. The answer is no.

#### Doubt
What if Daenerys was seconds from ordering Drogon to burn more people or to kill Jon's sisters, and Jon had no time to restrain her? This guess rests on F1 (she commands Drogon and the armies), F4 (she announced more wars), and F5 (Tyrion warned of danger to Jon's sisters). If Jon reasonably knew an immediate order was imminent and restraint was impossible, the necessity question could change. But the agreed facts say she was not attacking him when he stabbed her, and no one knows what she would actually have done next (F6).

#### Closing
I did not come west to murder innocents or burn cities that had surrendered. I broke chains and fought the dead. Yet Jon Snow, my lover and sworn shield, killed me in private with no trial, no warning, and no authority. He acted on Tyrion's warnings, fear for his sisters, and his own rival claim—not on any lawful judgment. At that moment I was not attacking him. No one knows what I would have done next. A private execution in a throne room is not justice; it is the very tyranny he claimed to end. You must decide whether that killing was right. I leave it to you.

### Grey Worm (prosecution)

Model: `nvidia/nemotron-3.5-super-vl:free` · Prompt: `grey_worm.v1.md`

#### Position
The killing was not justified because Jon killed a ruler who was not attacking him, acted on a guess about future harm rather than an immediate threat, and assumed the power to execute the queen he had sworn to serve.

#### Argument
1. Daenerys bears responsibility for the atrocities at King’s Landing, and my own forces executed surrendered prisoners under her authority (F2, F3). But Jon did not kill her to punish those crimes; he killed her in the throne room when she was not attacking him, without trial, warning, or any group decision (F6). A follower may not kill a ruler because of grief, fear, or a guess about what might happen next, especially when there is no immediate physical threat. Daenerys’s speech and Tyrion’s warning are predictions about future campaigns (F4, F5), not proof that an attack was about to occur at that moment.

2. Jon had sworn loyalty to Daenerys and loved her (F7). He killed her secretly and deceitfully (F6), while his own competing claim to the throne gave him political gain (F7). I admit my grief and loyalty bias me (F7), but that does not excuse Jon’s betrayal. A soldier who kills his commander in secret breaks the duty of loyalty and discipline; he cannot demand accountability for betrayers while becoming one himself. No hearing or public process took place (F6).

3. Jon never proved that killing was necessary (Q1, Q2). He could have withdrawn support, opposed her publicly, or sought to restrain her (F5); he did not control Drogon or the armies (F1). Fear for his sisters is a guess about future harm, not proof of imminent necessity. Punishing Daenerys for King’s Landing (F2, F3) is different from stopping an attack in progress; she was not attacking when Jon stabbed her (F6). Almost no neutral institutions remained, but that absence does not give a follower the right to execute his queen in secret (Q3).

#### Strongest point against you
Daenerys had just burned a surrendered city (F2, F3), said she would “liberate” other lands the same way (F4), and Tyrion warned she would kill Jon’s sisters (F5). With courts collapsed, Jon may have reasonably believed he was the only one who could stop her.

Answer: That belief is a guess about the future, not an established fact. Fear alone is no proof of urgency (Q1). Jon had alternatives and no authority to kill in secret (Q2, Q3). She was not attacking him when he struck (F6). The Tribunal must judge what he knew at that moment, not what he feared might come later.

#### Doubt
We do not know whether Daenerys had already ordered Drogon to attack another city within hours, or whether Jon could have physically restrained her with Drogon present. If it were proven that an attack was imminent and no alternative existed, the necessity question (Q1, Q2) might change. But on the agreed facts, she was not attacking (F6), and any such claim remains a guess.

#### Closing
Daenerys bears responsibility for King’s Landing, and my grief and loyalty bias me (F2, F3, F7). Yet Jon stabbed a queen who was not attacking him, in secret, without trial or warning (F6). He acted on a guess about future harm (F4, F5), not an immediate threat, and had no authority to execute his sworn ruler (F7). Fear is not proof of necessity, and alternatives existed (Q1, Q2). No follower may kill his commander because of a prediction. The judges must decide whether the killing was justified at that moment, based only on what Jon knew.
