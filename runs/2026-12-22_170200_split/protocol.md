# Protocol — Case TRB-JS-001

- Run: `2026-12-22_170200_split`
- Profile: `split` (backend: `openrouter`)
- Commit: `6d6f504`

Question: was Jon Snow justified in killing Daenerys Targaryen on purpose,
judged by what he knew at that moment?

Each judge ruled alone, without seeing any other judge's ruling. The three
rulings are reported separately, as given. They are not merged or counted.

## Rulings side by side

| | Judge A — Duty and Right | Judge B — Harm and Liberty | Judge C — Power and Responsibility |
|---|---|---|---|
| **Verdict** | **NOT JUSTIFIED** | **JUSTIFIED** | **NOT JUSTIFIED** |
| **Main principle** | The prohibition on private execution and the requirement that lethal force be authorized only by public law (Metaphysics of Morals), combined with the universa… | The harm principle from *On Liberty* — force is justified to prevent harm to others, and when a ruler with overwhelming power has demonstrated and declared int… | Politics happens among many different people; freedom needs a public space where people speak, are seen, and act together. Violence by one hand, even against a… |
| Model | `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia/nemotron-3-ultra-550b-a55b:free` |
| Prompt | `judge_a_duty.v1.md` | `judge_b_harm.v1.md` | `judge_c_power.v1.md` |

## Judge A — Duty and Right

#### Verdict
NOT JUSTIFIED

#### Main principle
The prohibition on private execution and the requirement that lethal force be authorized only by public law (Metaphysics of Morals), combined with the universalizability test for maxims (Groundwork).

#### Reasons
1. Jon acted as a private person without lawful authority, executing a ruler without trial, warning, or any public process (F6). The Metaphysics of Morals reserves the right to coerce and punish to public authority alone; the collapse of institutions after the sack (F2, F3) does not transfer this right to individuals. A subject may not become judge, jury, and executioner.
2. The maxim behind Jon’s act — “When a ruler has committed atrocities and threatens more, and no court exists, a subject may kill that ruler to prevent future atrocities” — cannot be universalized without destroying the possibility of lawful order (Groundwork). If every subject judges when preventive killing is justified, sovereignty and public law collapse. The Grey Worm test confirms this: if Grey Worm used the same maxim to kill Jon based on equally strong guesses, the rule would authorize mutual private execution.
3. Jon treated Daenerys merely as a means, not as an end in herself (Groundwork). He deceived her, met her alone, gave no warning, allowed no defense, and killed her in private (F6, F7). Even if preventive killing of a dangerous person could be justified, it would require a public process that respects the humanity of the accused. Jon’s act stripped her of all dignity and agency.

#### Strongest objection
The consequences: Daenerys had just burned a surrendered city (F2), executed captives (F3), declared she would “liberate” other lands the same way (F4), commanded Drogon and armies that obeyed her (F1), and no institution remained to stop her. Jon prevented foreseeable mass death. A rigid prohibition on private action in this vacuum lets tyranny murder with impunity.

Answer: Kant acknowledges the tragedy but insists that private execution remains wrong. The remedy for tyranny is not private killing but the establishment of public law. Jon’s act, however well-motivated, usurps the public authority that alone can legitimate force. If the maxim were universalized, any subject could kill any ruler on predictive grounds, making stable law impossible. The duty is to refuse the maxim, not to calculate consequences.

#### Doubt
Whether the complete collapse of all institutions — no court, no police, no legislature, armies loyal only to the tyrant — creates a genuine state of nature in which the prohibition on private force might be suspended until law is re-established. If the state of nature is total, perhaps the duty to preserve life could permit defensive force against an imminent threat. But F6 shows Daenerys was not attacking at that moment, so even in a state of nature this was not immediate self-defense.

## Judge B — Harm and Liberty

#### Verdict
JUSTIFIED

#### Main principle
The harm principle from *On Liberty* — force is justified to prevent harm to others, and when a ruler with overwhelming power has demonstrated and declared intent to continue mass killing, and institutions have collapsed, a private act to stop that harm may be the only remaining protection for liberty and life.

#### Reasons
1. Based on F2, F3, F4, F1, F5: Daenerys had just committed mass killing after surrender, her forces executed surrendered men on her order, she declared she would “free” other lands in the same way, she refused mercy when Jon pleaded for it, and she alone commanded Drogon, the Unsullied, and the Dothraki. The likelihood of more mass killing was very high, not speculative. This was observed pattern plus declared intent plus unique capacity.
2. Based on F1, F3, F5, F6: No realistic alternative existed at that moment. Arrest or restraint by Jon alone was implausible given Drogon and armies that had just obeyed her order to kill surrendered men (F1, F3). Negotiation had already failed (F5). No institutions remained to try her. Public opposition would take time during which killing would continue. Jon’s private act was the only available means to interrupt the causal chain.
3. Based on F4, F7, F8: Daenerys’s rule had become tyrannical in the sense Mill warns against — she redefined destruction as liberation, ruled by fear and unilateral power, and rejected all accountability. This destroys the conditions for human flourishing over time. Jon had no personal ambition (he refused his own claim, F7) and acted from a duty to protect others, not self-interest.

#### Strongest objection
The killing was a private execution without trial, warning, or lawful authority (F6), setting a dangerous precedent that any follower can kill a ruler based on fear of future acts. This undermines rule of law and could cause civil war, revenge, martyrdom, and rule by another oligarchy.

Answer: The objection is weighty and the risks are real. But when institutions have collapsed (F2, F3), the ruler commands overwhelming force (F1), has demonstrated and declared intent to continue mass harm (F2, F4), and has rejected all restraint (F5), the harm principle permits — and in extreme cases requires — force to prevent harm to others. Jon’s act was not based on mere fear but on observed pattern, declared intent, and unique capacity. The precedent is narrow: a ruler with singular destructive power, no institutional checks, and active intent to continue slaughter. Waiting for a process that did not exist would have meant more dead cities.

#### Doubt
Whether Daenerys’s commanders (Grey Worm, the Unsullied, the Dothraki) would have continued her campaign without her, or whether Drogon would have accepted another rider or stood down. If her death did not stop the killing but only changed its leadership, the utilitarian calculation fails. This guess rests on F1 and F3.

## Judge C — Power and Responsibility

#### Verdict
NOT JUSTIFIED

#### Main principle
Politics happens among many different people; freedom needs a public space where people speak, are seen, and act together. Violence by one hand, even against a ruler who rules by violence, destroys that space rather than preserving it.

#### Reasons
1. Daenerys had replaced power with violence. After the bells rang she kept burning the city (F2), her forces executed surrendered men on her authority (F3), and she declared she would “liberate” other lands the same way (F4). She ruled through terror and the instruments of violence (Drogon, Unsullied, Dothraki) (F1), not through people acting together in consent. The public space for speech, disagreement, and judgment was already closed by her.

2. Jon’s response was also solitary violence in private. He met her alone, deceived her, gave no warning, held no trial, and sought no shared judgment (F6). He acted as a single hand, not as a participant in a common political act. By killing her in secret he replicated the method he opposed: one person deciding life and death without the many.

3. Jon did not try to create even an imperfect public alternative. He pleaded for mercy privately and was refused (F5), but he did not speak to Grey Worm, the Unsullied, the Dothraki, or any surviving lords to test whether a collective refusal was possible. He moved from private plea to private killing without the intermediate step of public action — acting with others, however risky.

4. Responsibility requires answering in public, not in secret. Arendt’s insight from *Eichmann in Jerusalem* is that each person must judge for themselves and be ready to account for their judgment before others. Jon gave Daenerys no chance to answer, gave no account to anyone before acting, and left no record of a shared decision. He took responsibility onto himself alone, which is not the same as taking responsibility in a political world.

#### Strongest objection
Daenerys had made public action impossible; she commanded the dragon and the armies, had just slaughtered a surrendered city, and would have killed anyone who opposed her openly. Jon had no realistic alternative but private violence.

Answer: The fact that a tyrant destroys the public realm does not license the would-be savior to destroy it a second time. Even a doomed public gesture — refusing obedience before witnesses, speaking to Grey Worm, naming her crimes to the army — would have been political action. Jon chose the quick violent solution because it was certain to stop her, not because it was the only political act available. Violence that succeeds in its immediate aim still fails politically when it substitutes itself for the many voices it claims to protect.

#### Doubt
Whether any public opposition was physically possible in the moments Jon had, given Drogon’s presence and Grey Worm’s proven willingness to kill on command (F1, F3). If the space for political action had already been sealed shut by overwhelming violence, the verdict could flip.

## Appendix: the four advocate arguments

### Jon Snow (defense)

Model: `nvidia/nemotron-3.5-super-vl:free` · Prompt: `jon_snow.v1.md`

#### Position
The killing was justified as a tragic last resort, because Jon Snow knew Daenerys had already slaughtered a surrendered city and had declared she would do the same elsewhere, with Drogon and her armies at her command.

#### Argument
1. The danger was real and visible. Jon saw King's Landing burning after the bells, and Grey Worm executing surrendered men on Daenerys's authority (F2, F3). She still commanded Drogon, the Unsullied, and the Dothraki (F1). This was not a fear of what she might do; it was evidence of what she had just done.
2. Her stated intentions made further killing likely. After the battle, Daenerys called the sack a liberation and said she would “free” other lands in the same way (F4). When Jon pleaded for mercy for Tyrion and her opponents, she refused, as he understood it (F5). Tyrion warned him she was a danger to others, including Jon’s sisters, and those words influenced him (F5).
3. There was no practical alternative at that moment. Jon met her alone in the throne room; she was unarmed and he deceived her, and he did not try any public process (F6). He loved her, had sworn loyalty, and refused his own competing claim to the throne, gaining nothing (F7). The institutions that could have judged her had collapsed, and she alone controlled the dragon and the armies (F1). A foreseeable massacre would have been a worse betrayal of his duty to protect the living.

#### Strongest point against you
You stabbed an unarmed woman in private, after deceiving someone who trusted you, with no trial and no warning; you cannot know she would have killed again, and your act may throw the kingdom into turmoil. I admit all of this. I broke my oath, I betrayed her trust, and I do not know what would have happened if I had done nothing (guess: more cities burned, based on F2, F4, F5). But the duty to protect the weak required acting on what I saw and heard, not on certainty. I own the killing and its costs.

#### Doubt
Whether her commanders would have continued her campaign without her, or whether Drogon would have obeyed another order to burn, is unclear (guess based on F1, F2). If she could have been stopped by arrest, exile, or public opposition instead, the killing was not necessary.

#### Closing
I did not want this. I loved her, I swore to her, and I took her life because I saw her burn a city that had surrendered and heard her say she would do it again. I gained no throne, I claim no glory, and I accept the betrayal and the turmoil it may bring. The judges must decide whether protecting the living from a foreseeable massacre can excuse killing one ruler in cold blood. I leave that verdict to you.

### Tyrion Lannister (defense)

Model: `nvidia/nemotron-3.5-super-vl:free` · Prompt: `tyrion_lannister.v1.md`

#### Position
The killing was justified because, based on what Jon could reasonably know then, Daenerys had just slaughtered a surrendered city, declared she would do the same elsewhere, rejected mercy, and still commanded Drogon and armies that obeyed her, leaving no realistic way to stop further mass harm except to kill her.

#### Argument
1. Daenerys had already shown she would kill on a massive scale even after surrender, and she had the means to keep doing it. She kept attacking King's Landing after the bells, killed huge numbers of soldiers and ordinary people, and her forces executed surrendered enemies on her authority (F2, F3). She alone commanded Drogon, the Unsullied, and the Dothraki (F1). Jon could reasonably expect her to keep using that power unless someone stopped her (prediction: if left in command, she would order more attacks; based on F1–F3).
2. She had said she would repeat this conquest elsewhere, and Jon’s direct attempt to restrain her had failed. In her speech she called the destruction a liberation and promised to “free” other lands in the same way (F4). Tyrion warned that her danger extended to Jon’s sisters; Jon pleaded for mercy for Tyrion and for opponents, and understood she refused (F5). Her words and refusal showed settled intent, not a one-time rage.
3. No remaining option looked workable. She was not attacking Jon personally when he acted (F6), but she still controlled Drogon and armies who obeyed her (F1), so arrest or restraint by Jon alone was not realistic; no court or institution existed to try her; public opposition would take time while killing continued (prediction: based on F1, F3, F5). Acting risked succession fighting and revenge (prediction: based on F7 and the collapse of lawful institutions after F2), but doing nothing risked more foreseeable mass death given what she had just done and said (based on F2, F4). I admit I helped raise Daenerys to power, betrayed Varys, misjudged her many times, and badly need to make up for my failures. Still, a prediction is not proof; no one can know for certain what would have happened otherwise.

#### Strongest point against you
Daenerys was not attacking Jon when he stabbed her; she had no trial and no warning (F6). Killing her was death without process by a man with his own claim to the throne and a history of loving her (F7), so it may have been ambition or panic dressed up as necessity, and softer options like arrest or public opposition were never truly tried.

Answer: Arrest was not a real alternative because she commanded Drogon and armies that obeyed her orders, and Grey Worm had just killed surrendered men on her authority (F1, F3); there was no functioning institution to hold or try her. Jon’s plea for mercy had already failed (F5). The act was not self-defense, but defense of others against a ruler who had just shown she would slaughter the surrendered and promised to do it again (F2, F4). His own claim and love make his motive mixed, but they do not erase what she had done and said that he could see with his own eyes.

#### Doubt
It is unclear whether Daenerys’s commanders would have continued mass killing after her death, or whether she could have been peacefully restrained long enough for another solution. If her armies would have disbanded, or if she could have been isolated without killing her, then the killing was not necessary. That guess rests on F1 and F5, but Jon could not know it at the time.

#### Closing
Jon did not act lightly. He loved Daenerys, swore her loyalty, and wanted no throne (F7). He saw her burn a surrendered city, execute captives, and promise to repeat it worldwide (F2–F4). He pleaded for mercy and was refused (F5). With Drogon and armies still under her command, he could see no other way to stop foreseeable mass death. I have been wrong about her before, and I admit my own role in bringing her here. But a ruler certain of her own goodness, with no one left to say no, is the greatest danger of all. I ask the judges to weigh what Jon knew at that moment, not what we know now.

### Daenerys Targaryen (prosecution)

Model: `nvidia/nemotron-3.5-super-vl:free` · Prompt: `daenerys_targaryen.v1.md`

#### Position
The killing was not justified, because Jon executed me in private with no trial, no warning, no authority, and no act of violence by me at that moment to make it necessary.

#### Argument
1. Jon had no authority to act as judge, jury, and executioner. He met me alone, I was not attacking him, and there was no trial, no warning, and no group decision (F6). That I commanded Drogon and armies does not give a subject the right to kill the commander in secret (F1).

2. There was no urgency or necessity at the moment he struck. The attack on the city had already happened (F2), and at the throne room I was standing before him, not ordering Drogon to burn more (F6). Tyrion’s warning was about future danger to Jon’s sisters (F5)—a prediction, not an immediate threat. Jon could have restrained me, negotiated, withdrawn his support, or opposed me publicly instead of killing me.

3. Jon acted on guesses about what I would do, not on what I was doing. He knew I had announced more conquests (F4), but that is only a guess about future acts, based on F4 and F1. His own love, loyalty oath, and competing claim he said he did not want (F7) mean his motive was mixed with personal fear and politics, not pure necessity. By killing me without lawful judgment, he did exactly what he claimed to stop.

#### Strongest point against you
It is fair to say Jon knew I had burned King's Landing after the surrender, killed innocents, and allowed Grey Worm to execute surrendered soldiers (F2, F3); that I had announced further wars in the same manner (F4); and that I still commanded Drogon and armies (F1). He reasonably feared more mass murder and believed no one else would stop me.

Answer: Fear of future harm, however reasonable, is not a license for private execution. I was not attacking him when he stabbed me (F6), so there was no immediate necessity to kill rather than restrain or confront me. His own competing claim and professed disinterest in it (F7) show his judgment was clouded by personal and political stakes. If he could kill me for what I might do, anyone could kill any ruler for the same reason.

#### Doubt
Whether, in the minutes before Jon entered the throne room, I was preparing to order Drogon to burn another city or person. Guess: If such an order was imminent, Jon’s act could be seen as preventing immediate mass killing (based on F1, F4). But the agreed record shows only that I was speaking and standing before him, not attacking him (F6), so there is no fact that an immediate order was in progress.

#### Closing
I did not come west to be murdered by a man who swore me loyalty and then claimed the right to decide my fate alone. Jon had no trial, no warning, and no authority when he stabbed me in a room where I was not attacking him (F6). My past does not excuse my later wrongs, but neither does my later wrong make his private execution lawful (F4, F8). He acted on guesses about what I might do, not on what I was doing (F5). Judges, decide whether one man's fear can become another's death sentence without law. I leave the verdict to you.

### Grey Worm (prosecution)

Model: `nvidia/nemotron-3.5-super-vl:free` · Prompt: `grey_worm.v1.md`

#### Position
The killing was not justified because Daenerys posed no immediate physical threat when Jon stabbed her, and a follower may not kill a ruler out of grief, fear, or a guess about the future.

#### Argument
1. Daenerys was not attacking when Jon killed her (F6). She stood unarmed in the throne room (F6). I admit that Daenerys ordered the attack on King's Landing after the bells (F2), and that I executed surrendered men on her authority (F3). But past crimes are not a present attack. Jon killed her to punish King's Landing and to stop what she might do next (F4). That is revenge and guesswork, not defense of life.

2. Jon broke his sworn oath and acted without authority (F6, F7). He met her alone, gave no warning, and held no trial (F6). No group decided, and no court heard the case (F6). I admit that almost no neutral institutions were left, but collapse does not give a follower the right to execute his commander in secret (Q3). Jon swore loyalty freely (F7); he could not become judge, jury, and executioner because he feared the future.

3. Jon's competing claim and untested alternatives destroy his claim of necessity (F7, Q1, Q2). He had a birth claim to the throne, though he said he did not want it (F7). Tyrion warned him, and Jon begged for mercy (F5). Daenerys said she would keep conquering (F4). That is a guess about the future, not proof of imminent murder (Q1). Jon could have withdrawn support, opposed her publicly, or tried to arrest or restrain her (Q2). He tried none. He acted in secret, and his own claim stains his motive (F7). I loved Daenerys and lost Missandei (F7, F8); my grief and loyalty bias me, but that does not make Jon's act right.

#### Strongest point against you
The strongest point against me is that Daenerys had just burned King's Landing after the surrender (F2), killed surrendered soldiers (F3), said she would repeat this elsewhere (F4), and Tyrion warned she would murder Jon's sisters (F5). A reasonable man could believe more killing was imminent and that only Jon could stop her (Q1). I answer: fear of future harm is a guess, not an immediate threat (F6, Q1). Jon was alone with an unarmed woman who was not attacking (F6). He had alternatives—arrest, restraint, public opposition—and he never tried them (Q2). If we allow killing because of what a ruler might do, no ruler is safe from a follower's suspicion.

#### Doubt
It is unclear whether Jon could have restrained Daenerys without Drogon attacking him (F1, F6). If Drogon was waiting outside and would have killed anyone who moved against her (guess based on F1), then Jon may have had no realistic alternative to killing her (Q2).

#### Closing
Daenerys was not attacking when Jon stabbed her (F6). He acted in secret, broke his sworn loyalty (F7), and decided alone who should live (F6). Fear of what she might do is a guess about the future, not proof of an immediate threat (Q1). Jon had other ways—arrest, restraint, public opposition—and he never tried them (Q2). His own claim to the throne stains his motive (F7). A follower may not kill a ruler from grief or suspicion. The Tribunal must say no to secret killing, or loyalty means nothing. I leave the verdict to you.
