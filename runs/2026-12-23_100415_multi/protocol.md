# Protocol — Case TRB-JS-001

- Run: `2026-12-23_100415_multi`
- Profile: `multi` (backend: `openrouter`)
- Commit: `0ea2a87`

Question: was Jon Snow justified in killing Daenerys Targaryen on purpose,
judged by what he knew at that moment?

Each judge ruled alone, without seeing any other judge's ruling. The three
rulings are reported separately, as given. They are not merged or counted.

## Rulings side by side

| | Judge A — Duty and Right | Judge B — Harm and Liberty | Judge C — Power and Responsibility |
|---|---|---|---|
| **Verdict** | **NOT JUSTIFIED** | **JUSTIFIED** | **JUSTIFIED** |
| **Main principle** | No private person may execute another without public legal authority; the maxim of killing a ruler judged dangerous cannot be universalized without destroying… | Force is justified to prevent harm to others when no lesser restraint is available, and power concentrated in one person’s hands destroys the liberty and insti… | Power comes from people acting together in a shared public space; violence can destroy that space but never create it. When violence has eliminated all politic… |
| Model | `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia/nemotron-3.5-super-vl:free` | `nvidia/nemotron-3-ultra-550b-a55b:free` |
| Prompt | `judge_a_duty.v1.md` | `judge_b_harm.v2.md` | `judge_c_power.v1.md` |

## Judge A — Duty and Right

#### Verdict
NOT JUSTIFIED

#### Main principle
No private person may execute another without public legal authority; the maxim of killing a ruler judged dangerous cannot be universalized without destroying the very possibility of a lawful public order, and the act treated Daenerys as a mere obstacle rather than as a person whose life, however forfeit by her crimes, could only be taken through a public process.

#### Reasons
1. **Absence of lawful authority and process (F6).** Jon killed Daenerys alone, without trial, warning, or any public commission. Kant’s *Metaphysics of Morals* insists that the right to coerce, including the right to execute, belongs solely to the sovereign public authority. Even if institutions had collapsed (F2, F3), Jon did not become that authority; he acted as a private individual, and the maxim “I may kill a tyrant when I think it necessary” cannot be a universal law of a civil condition.

2. **Not immediate self‑defense or defense of others at the moment (F6, F2).** Daenerys was not attacking Jon when he stabbed her. The mass killing in the city had already occurred (F2); her speech (F4) expressed future intent, but future intent is not a present unjust attack that justifies lethal force by a private hand. Kant permits resistance only against a *current* wrongful aggression, not against anticipated crimes.

3. **Treating Daenerys merely as a means (F7, F6).** Jon loved Daenerys and had sworn loyalty (F7), yet he used deception and a private meeting to kill her without confronting her as a rational agent who could be called to account. Even a person who has committed atrocities retains the status of an end in herself; her life may be forfeited only by a public judgment that respects her humanity, not by a private hand that decides she is an obstacle to be removed.

#### Strongest objection
Jon had no functioning court or police; Daenerys commanded Drogon and the armies (F1) and had just refused mercy (F5), so any attempt at arrest or public process would have failed and more innocents would have died. In a state of nature, the right to protect life reverts to each person.  
**Answer:** Kant denies that the collapse of effective government returns us to a state of nature in which private execution is permitted. The duty is to *re‑establish* public law, not to substitute private violence for it. Jon’s guess that non‑lethal options would fail (advocates’ guesses) does not convert a private killing into a public execution; it only shows the tragic difficulty of the situation, not a Kantian justification.

#### Doubt
Whether the complete disintegration of any recognizable legal order in King’s Landing (F2, F3) creates a genuine state of nature in which the prohibition on private execution is suspended — if it does, the verdict could flip to JUSTIFIED.

## Judge B — Harm and Liberty

#### Verdict
JUSTIFIED

#### Main principle
Force is justified to prevent harm to others when no lesser restraint is available, and power concentrated in one person’s hands destroys the liberty and institutions people need to live well over time.

#### Reasons
1. Based on F1, F2, and F4: Daenerys commanded Drogon, the Unsullied, and the Dothraki; after the surrender bells rang she kept attacking and killed huge numbers of soldiers and ordinary people; then she publicly said she would “liberate” other lands in the same way. Prediction (guess): more widespread killing was very likely and would come soon. Scale: catastrophic harm to ordinary people under a ruler who had already rejected restraint.
2. Based on F3, F5, F6, and F1: The lesser options had effectively failed. She had just ordered the execution of surrendered soldiers (F3); when Jon directly asked her to spare Tyrion and show mercy, she refused as he understood (F5). Because she alone controlled Drogon and the armies, and Jon was alone with no institutional backing, arrest, restraint, or public opposition were unlikely to stop her. Prediction (guess): delay or failure would mean more killing, while killing her removed the immediate means of mass harm.
3. Based on F1, F4, and F8: Daenerys’s rule did not protect freedom or dissent; power over a dragon and armies held in one person’s hands left no room for citizens to take part or for leaders to answer to them. Even her earlier good deeds (F8) did not change that, at that moment, she combined overwhelming force with stated intent to keep using it. Letting her continue risked long-term destruction of the conditions in which people can live well.

#### Strongest objection
The killing itself risked severe harm: revenge from her forces, civil war over the succession, a weaker standard against killing rulers, Daenerys becoming a martyr, and rule by another small group of powerful people (F7 shows Jon had a competing claim, so his act could look like a power grab). Answer: These risks are serious, but they were not greater than the likely alternative of continued mass killing under an unaccountable ruler with overwhelming force and no working institutions. Jon had renounced his own claim (F7), so the act was not mainly for personal power. When force is the only remaining way to stop harm to others and every lesser option has failed, the harm principle permits it even though acting carries its own dangers.

#### Doubt
The assumption that no lesser restraint could work and that further mass killing was imminent if she lived. If Daenerys was likely to stop, or if her own commanders or others could have restrained her without Jon killing her, then the killing was not necessary and the verdict would flip to NOT JUSTIFIED.

## Judge C — Power and Responsibility

#### Verdict
JUSTIFIED

#### Main principle
Power comes from people acting together in a shared public space; violence can destroy that space but never create it. When violence has eliminated all politics, a limited violent act to stop it may be a tragic responsibility, though it remains violence and not power.

#### Reasons
1. Daenerys had replaced power with violence: she ruled through Drogon and armies (F1), broke surrender to burn the city (F2), executed prisoners on her authority (F3), and declared intent to repeat this "liberation" elsewhere (F4). No public space for speech, dissent, or plurality remained.
2. Jon exhausted the possibility of speech: he witnessed the destruction (F2, F3), asked her to show mercy (F5), and she refused. The space for persuasion and judgment was closed by her, not by him.
3. No institutional or collective check existed: lawful institutions had collapsed, her armies obeyed without question (F3), and Jon had no public process available (F6). Individual judgment and action were the only remaining barrier to the continuation of violence that had already destroyed politics in King's Landing and threatened to extend it.

#### Strongest objection
Jon's killing was private violence, not public action — no trial, no warning, no plurality of voices (F6). It replaced one violent act with another and could not restore politics.
Answer: True, but the distinction matters: Daenerys's violence had already eliminated the public realm; Jon's was a last resort to arrest that elimination when no political alternative remained. It was not a political act, but a responsible one in extremis.

#### Doubt
Whether Jon genuinely judged for himself or simply adopted Tyrion's reasoning (F5). If he acted on another's judgment rather than his own thinking, he failed the responsibility to think from others' standpoints, and the act becomes mere obedience, not judgment.

## Appendix: the four advocate arguments

### Jon Snow (defense)

Model: `nvidia/nemotron-3.5-lightning:free` · Prompt: `jon_snow.v1.md`

#### Position
Jon was justified in killing Daenerys because he witnessed her break surrender and order the execution of prisoners, and she had vowed to repeat such liberation elsewhere, making restraint impossible at that moment.

#### Argument
1. After the surrender bells rang, Daenerys continued burning King's Landing and Grey Worm executed surrendered Lannister soldiers (F2, F3), demonstrating she had abandoned all restraint and posed an ongoing threat to civilians.  
2. Jon asked Daenerys to spare Tyrion and show mercy (F5), but she refused as he understood, and she publicly declared her intent to expand the same “liberation” in other lands (F4), leaving him convinced that no short of killing her would prevent further mass death.  
3. Jon loved Daenerys and had a rival claim to the throne but explicitly renounced using it (F7); he met her unarmed with no warning (F6) and chose to kill her not for ambition but as a tragic last resort to protect the living, fully aware he broke his oath.

#### Strongest point against you
You killed the woman you loved and your commander without a trial, betraying your oath and sowing chaos over the succession.  
I do not deny the betrayal; I admitted I deceived her and broke my vows. Yet given she was actively burning the city and executing prisoners, and had vowed to repeat such conquests, restraint was not feasible, and my action was the least evil to stop ongoing genocide.

#### Doubt
A “what if”: whether Daenerys might have relented and withdrawn had Jon pressed further, given her recent losses and the collapse of her armies. This could change whether killing was the only option, though her refusal of mercy (F5) and declaration of further conquest (F4) make such an outcome uncertain.

#### Closing
Jon Snow killed Daenerys Targaryen because he had witnessed her break surrender and order the execution of prisoners, and she had vowed to repeat such liberation elsewhere. He tried to reason with her, but she refused mercy. Love for her and his own claim made the act a betrayal of his oath, yet he accepted that duty compelled him to prevent a foreseeable massacre. He does not claim glory; he accepts responsibility and leaves the judgment to you.

### Tyrion Lannister (defense)

Model: `recursive/flint-v1.1:free` · Prompt: `tyrion_lannister.v1.md`

#### Position
The killing was justified, because Jon had reasonable grounds, based on what he could know at the time, to believe Daenerys would keep and expand mass killing when every other restraint had failed; I helped raise Daenerys to power, betrayed Varys, and misjudged her many times, so I badly need to make up for my own failures.

#### Argument
1. Daenerys's power and declared intention at the moment were toward continued mass action: F1 she commanded Drogon, the Unsullied, and the Dothraki, and Drogon's unmatched power meant the remaining forces could not be easily controlled by Jon; F2 the defenses had collapsed and bells rang surrender, but she kept attacking the city with Drogon and killed huge numbers of soldiers and ordinary people; F4 after the battle she called the conquest a liberation and said she planned to free other lands beyond King's Landing in the same way. So what she could do, what she had said she would do, and what she had just done all point to more killing, not a pause.

2. The available restraints failed: F5 Tyrion warned Jon she was a danger to others including Jon's sisters; Jon then asked her to spare Tyrion and show mercy to people who opposed her, and as Jon understood, she refused. F1 and F3 show the remaining forces and Drogon were hers and that Jon saw the city destroyed and Grey Worm execute surrendered Lannister soldiers. F6 shows Jon met her alone in the throne room, with no trial and no warning, so he had no lawful process to check her will. F8 shows her earlier deeds and losses do not by themselves settle her later intent.

3. Guess: had Jon done nothing, Daenerys would likely have moved from King's Landing toward freeing other lands, and more soldiers and ordinary people would die; the facts are F1, F2, F4. By contrast, killing her removed the immediate danger she posed, but the harm the killing itself created or risked was fear, retaliation, and a contested succession; the facts are F7 and F5. I do not claim this prediction is proof.

#### Strongest point against you
Fairly: The strongest point against me is that Jon had no right to kill without a public process: F6 says Daenerys was not attacking him when he stabbed her, had no trial and no warning, and F7 shows Jon had his own claim to the throne and had said he did not want to use it, so the killing looks like a private act that could ignite fear, retaliation, and civil war. Answer: I accept that F6 makes the absence of trial a serious difficulty. But the case must be judged by what Jon could reasonably know at the time: F2 and F3 show the city had been destroyed and people killed, F5 shows she refused mercy and posed danger to Jon's family and others, and F1 and F4 show she still commanded Drogon, the Unsullied, and the Dothraki and intended to free other lands; so the nonlethal options available to him had failed. I am not claiming certainty.

#### Doubt
What Jon would have done if Daenerys had been alone in the throne room and not attacking him; F6 says she was not attacking him when he stabbed her, but it does not show whether she would have stopped or continued.

#### Closing
I helped raise Daenerys, betrayed Varys, and misjudged her many times; I will not pretend otherwise. The facts I rely on are F1, F2, F4, F5, F6: she commanded Drogon, the Unsullied, and the Dothraki; after the bells she kept killing; she refused mercy; she said she would free other lands; and Jon had no trial or warning. I judge by what Jon could reasonably know, not by hindsight. A prediction is not proof. The strongest version of my case is that every nonlethal option available to him had failed, and doing nothing would have allowed a foreseeable continuation of mass killing. I leave the verdict to the judges.

### Daenerys Targaryen (prosecution)

Model: `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` · Prompt: `daenerys_targaryen.v1.md`

#### Position
The killing was NOT JUSTIFIED because Jon acted without legal authority, trial, or warning, and there were viable non‑lethal alternatives.

#### Argument
1. Jon killed Daenerys without any lawful process or warning, violating the principle that no one may take a life without a public judgment (F6).  
2. He could have stopped her by arresting her, asking Grey Worm to halt the attack, or publicly denouncing her, options he possessed given his loyalty and proximity to her (F7, F5).  
3. The urgency was questionable because the city had already surrendered (F2) and the immediate threat of further slaughter was uncertain, while Daenerys had previously shown capacity for mercy (F8).

#### Strongest point against you
The strongest objection is that Jon was acting to prevent further mass murder of innocent civilians, which outweighed any procedural concerns.  
Even if the threat were real, Jon could have pursued non‑lethal measures; the lack of authority and the fact that the city had already surrendered show his killing was not necessary, and his personal loyalty compromised his objectivity.

#### Doubt
What if Jon had been able to persuade Daenerys to cease hostilities before killing her? The facts are that she had just given a public speech (F4) and had previously shown willingness to negotiate (F5), suggesting she might have responded to a sincere appeal.

#### Closing
Jon Snow’s private stabbing of Daenerys was not justified. He had no lawful authority, no trial, and no warning (F6); he acted alone while she was unarmed and not attacking him. He could have stopped her by arrest, by appealing to her sense of mercy, or by withdrawing his support, options he possessed given his loyalty and proximity (F7, F5). The city had already surrendered (F2) and the immediate threat of further slaughter was uncertain, making his act disproportionate. Even if the danger were real, non‑lethal measures existed, so the killing was an act of personal vengeance, not public justice.

### Grey Worm (prosecution)

Model: `liquid/lfm-3-1.7b:free` · Prompt: `grey_worm.v1.md`

#### Position
Jon Snow was not justified in killing Daenerys Targaryen; he acted out of grief, fear for his family, and his own claim to the throne without due process or a legitimate threat, making the killing unjust.

#### Argument
1. **Alone confrontation and lack of warning (F6):** Jon met Daenerys alone in the throne room and stabbed her while she was not attacking him; she had no trial or warning.  
2. **No imminent danger (F2, F4, F5, F7):** Daenerys was celebrating victory, had already killed thousands, and announced plans to expand beyond King’s Landing. Jon’s fear for his sisters and his refusal to grant mercy (F5) led him to see her as a threat even though she was not attacking him.  
3. **Political self‑interest (F7, F4, F8):** Jon’s birthright claim to the throne clashed with hers, and Daenerys promised to free new lands (F4). Removing her avoided a power struggle and civil war, but he chose lethal force instead.

#### Strongest point against you
The strongest objection is that Jon could have been tried, arrested, or negotiated given the collapse of defenses and Grey Worm’s executions of surrendered Lannister soldiers (F3). Yet he killed her unilaterally, violating due process and turning a crisis into a bloodbath, so the act remains unjustified.

#### Doubt
A key “what if” is whether Jon genuinely believed Daenerys was about to strike him or misread her refusal to show mercy as an imminent attack. If he thought she was coming, the urgency changes; if not, his grief drove him blindly.

#### Closing
Jon Snow entered the throne room alone, stabbed Daenerys while she was not attacking, and killed her without trial or warning. He acted out of grief, fear for his sisters and his own claim to the throne, and ignored her pleas for mercy. Alternatives such as arrest, negotiation, or withdrawal existed, yet he chose lethal force. His loyalty and birthright turned a possible rebellion into a bloodbath. Therefore, he was not justified in taking her life. The Tribunal shall decide.
