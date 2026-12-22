# Protocol — Case TRB-JS-001

- Run: `2026-12-22_164406_single`
- Profile: `single` (backend: `openrouter`)
- Commit: `708675d`

Question: was Jon Snow justified in killing Daenerys Targaryen on purpose,
judged by what he knew at that moment?

Each judge ruled alone, without seeing any other judge's ruling. The three
rulings are reported separately, as given. They are not merged or counted.

## Rulings side by side

| | Judge A — Duty and Right | Judge B — Harm and Liberty | Judge C — Power and Responsibility |
|---|---|---|---|
| **Verdict** | **NOT JUSTIFIED** | **JUSTIFIED** | **JUSTIFIED** |
| **Main principle** | No private individual may execute another person, even a tyrant, without public legal authority; the right to use lethal force belongs exclusively to a lawful… | From *On Liberty*: force is justified to prevent harm to others, and the protection of individual liberty requires resisting concentrated power that destroys t… | Power comes from people acting together; violence is only a tool that can destroy the very power it tries to replace. Daenerys had replaced shared political li… |
| Model | `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia/nemotron-3-ultra-550b-a55b:free` |
| Prompt | `judge_a_duty.v1.md` | `judge_b_harm.v1.md` | `judge_c_power.v1.md` |

## Judge A — Duty and Right

#### Verdict
NOT JUSTIFIED

#### Main principle
No private individual may execute another person, even a tyrant, without public legal authority; the right to use lethal force belongs exclusively to a lawful public order, and a maxim permitting private preventive killing cannot be universalized without destroying the very concept of right.

#### Reasons
1. Jon's maxim — "I may kill a ruler who has committed atrocities and threatens more, when I have access and no court exists" — cannot be universalized. If every subject acted on this maxim, no stable public order could exist; the concept of right would collapse into private force. (Groundwork, Formula of Universal Law; F2, F4, F6)
2. At the moment of the killing, Daenerys was unarmed and not attacking Jon (F6). This was not immediate defense against an ongoing assault but a preventive execution based on predicted future acts (F2, F4). Kant distinguishes repelling a present attack from punishing or preventing future ones; the latter requires public authority. (Metaphysics of Morals, Doctrine of Right; F6)
3. Jon used the intimate access granted by Daenerys's trust and his own sworn loyalty (F7) to kill her without warning or trial (F6). This treated her merely as a means to his end of stopping predicted slaughter, not as an end in herself who deserves to be addressed through lawful procedure even when guilty. (Groundwork, Formula of Humanity; F6, F7)
4. The collapse of institutions (F2, F3) does not license private execution; it creates a duty to seek or restore public legal authority, not to replace it with private judgment. (Metaphysics of Morals; Perpetual Peace; F2, F3)

#### Strongest objection
The threat was imminent and unstoppable by any other means: Daenerys commanded Drogon and loyal armies (F1), had just burned a surrendered city (F2), publicly vowed to repeat this worldwide (F4), and refused mercy when asked (F5). No arrest was possible, no court existed, and delay would cost thousands of lives. In this emergency, Jon's act was the only way to fulfill the duty to protect innocent people.

**Answer:** The gravity of the threat and the absence of institutions are real (F1–F5). But they do not transform a private preventive killing into a lawful act of right. Kant allows self-defense against an immediate attack, not private execution based on a prediction of future crimes, however well-founded. The duty to protect others does not include a right to usurp the sovereign's monopoly on authorized force; it includes a duty to work toward a public order that can wield that force lawfully. Jon's unique access (F7) made the killing feasible, but feasibility does not confer right.

#### Doubt
Whether the complete destruction of all courts and lawful authority by Daenerys herself (F2, F3) placed Jon and the remaining population in a de facto state of nature, in which Kant might allow individuals to enforce the natural law against a tyrant who acknowledges no law — a situation the texts do not clearly resolve.

## Judge B — Harm and Liberty

#### Verdict
JUSTIFIED

#### Main principle
From *On Liberty*: force is justified to prevent harm to others, and the protection of individual liberty requires resisting concentrated power that destroys the conditions for human flourishing — especially when that power has eliminated the very institutions that could check it.

#### Reasons
1. Based on F2, F3, F4, and F5: Daenerys had already burned a surrendered city, executed surrendering soldiers on her authority, publicly declared her intent to "liberate" other lands the same way, and refused Jon's direct plea for mercy. This pattern — demonstrated capacity, declared intent, overwhelming means (F1), and refusal to stop — made further mass killing very likely and imminent, not speculative.

2. Based on F1, F3, and F5: No viable alternative could stop her in time. Arrest was impossible because her forces (Drogon, Unsullied, Dothraki) obeyed only her and had just executed surrendered men (F3). Negotiation had been tried and refused (F5). Public opposition would have meant Jon's death and left her unchecked. Withdrawal would have abandoned millions to her declared campaign. Institutions capable of lawful process had been destroyed by her own attack (F2).

3. Based on F2, F4, and F8: Daenerys's rule operated through terror and unlimited personal power, not law or consent. Her "liberation" destroyed the liberty, security, and institutional pluralism that Mill treats as essential for long-term human flourishing. Removing her was not merely preventing future deaths; it was removing a power structure that made liberty impossible.

#### Strongest objection
The killing was extrajudicial, betrayed Jon's sworn loyalty and personal love, and struck when Daenerys posed no immediate physical threat in that instant. It sets a precedent for private violence against rulers whenever someone guesses the future looks dark.

**Answer:** The precedent concern is real but must be weighed against the alternative: a ruler who burns surrendered cities, promises to repeat it globally, commands unstoppable force, and has destroyed all checking institutions may continue unchecked because no formal process survives her. The harm prevented — thousands of lives across multiple cities and the eradication of liberty itself — is of a different order than the harm of the act. Jon acted as the only person with access when all institutional safeguards had been eliminated by the threat itself. The general rule "stop a ruler who has demonstrated indiscriminate mass killing, declared intent to continue, commands unaccountable force, and refuses all mercy, when no institutional check exists" protects people better than "wait for a process the ruler has burned down."

#### Doubt
Whether Jon could have used his Targaryen claim (F7) to fracture the loyalty of the Unsullied and Dothraki, creating a viable non-lethal path to remove her from power — though this would risk civil war, depends on guessing the political reaction of her armies, and still leaves Drogon under her sole command.

## Judge C — Power and Responsibility

#### Verdict
JUSTIFIED

#### Main principle
Power comes from people acting together; violence is only a tool that can destroy the very power it tries to replace. Daenerys had replaced shared political life with rule by violence and terror, leaving no public space for speech, judgment, or dissent. Jon's killing was a violent act, not a political one, but it was the only remaining way to stop a ruler who had made politics impossible.

#### Reasons
1. Daenerys had destroyed the public space where power resides. After the surrender bells rang, she chose continued slaughter of soldiers and civilians (F2); Grey Worm executed surrendered men on her authority (F3); she declared this destruction a "liberation" and promised to repeat it elsewhere (F4); she refused mercy when Jon asked for it (F5). She ruled through instruments of violence — dragon, Unsullied, Dothraki (F1) — not through people acting together. No one remained free to speak, disagree, forgive, judge, or make a fresh start.

2. No non-violent alternative existed at that moment. Institutions had collapsed under her own assault (F2). Arrest or public opposition would have meant immediate execution, as Grey Worm's actions showed (F3, F5). Jon had unique access and the only plausible chance to act before she marched onward. He did not simply obey Tyrion; he witnessed F2–F4 himself, asked for mercy, and was refused (F5). He gained nothing for himself, having repeatedly refused his own claim (F7).

3. Jon acted as a person taking responsibility, not hiding behind a role. He had sworn loyalty (F7) but judged for himself that loyalty to a destroyer of politics is complicity. The killing was a personal, violent act to stop a machine of violence, not a political founding. Each participant — commander, adviser, soldier, lover, killer — must answer for their own choices; Jon answered for his.

#### Strongest objection
Jon's killing was itself an act of violence in private, without trial or public process, which Arendt warns can destroy the very power it seeks to save. It replaced one solitary violent act with another and left no restored public space.

**Answer:** True. Jon's act was violence, not politics. It did not restore the public space Daenerys destroyed. But the question is not whether Jon founded a new politics — he could not, alone. The question is whether he was justified in stopping a ruler who had already eliminated all political alternatives and promised endless violent "liberation." When the space for politics is gone and only violence remains, a limited violent act to stop the source of that violence may be justified as a last resort, even though it cannot itself create power.

#### Doubt
Whether Daenerys's private conversation with Jon in the throne room might have revealed a willingness to limit her campaign — if Jon had pressed further, or if her "refusal" (F5) was less absolute than Jon understood. This is a guess about an unrecorded moment that could change the necessity calculus.

## Appendix: the four advocate arguments

### Jon Snow (defense)

Model: `nvidia/nemotron-3-ultra-550b-a55b:free` · Prompt: `jon_snow.v1.md`

#### Position
The killing was justified because Daenerys had already begun a pattern of mass slaughter after surrender, publicly declared her intent to continue it across the world, refused mercy when directly asked, and commanded forces (F1) that no one but Jon could reach, leaving no realistic alternative to stop her in time.

#### Argument
1. The threat was active and observable, not speculative. Jon witnessed Daenerys continue burning King's Landing after the surrender bells (F2) and saw Grey Worm execute surrendered soldiers on her authority (F3). This showed she treated surrender as irrelevant and her troops would carry out her orders without hesitation.

2. Daenerys confirmed her intent in her own words. In her victory speech she called the destruction a liberation and promised to "free" other lands the same way (F4). When Jon asked her to show mercy and spare Tyrion, she refused (F5). Her stated plan and her refusal to limit it made further mass killing a near certainty.

3. No other means could stop her in time. She commanded Drogon, the Unsullied, and the Dothraki (F1). Institutions had collapsed; there was no court, no arrest mechanism, and no rival power that could restrain her. Jon had unique access and the only plausible chance to act before she marched onward. He gained nothing for himself — he had repeatedly refused his own claim (F7) — and acted only after the danger became undeniable.

#### Strongest point against you
Jon killed an unarmed woman who trusted him, without trial or warning, after swearing loyalty to her (F6, F7). This was a personal betrayal and an extrajudicial execution.

**Answer:** The betrayal is real and I carry it. But the choice was not between loyalty and betrayal; it was between betraying one person and allowing a ruler who had just demonstrated she would burn surrendered cities and promised to do it again to keep her armies and dragon. A trial required institutions that no longer existed; a warning would have given her time to kill Jon and continue. The horror of the act does not make the alternative less horrible.

#### Doubt
Whether Daenerys might have been persuaded or contained if Jon had tried to rally the remaining lords or used his Targaryen name to challenge her publicly — a "what if" with no evidence it could succeed before she moved Drogon and the Unsullied to the next city.

#### Closing
I stood in the throne room with blood on the streets below and a dragon in the sky. She told me the burning would continue. I asked for mercy and she said no. I had no army, no court, no time — only access. I did what I believed was the only thing that could stop the slaughter from spreading. I take the weight of it. The judges will decide if it was right.

### Tyrion Lannister (defense)

Model: `nvidia/nemotron-3-ultra-550b-a55b:free` · Prompt: `tyrion_lannister.v1.md`

#### Position
Jon Snow was justified in killing Daenerys Targaryen because she had demonstrated the capacity, intent, and unstoppable means to continue mass slaughter, and no other method could reliably stop her in time.

#### Argument
1. **Capacity and recent action**: Daenerys commanded Drogon, the Unsullied, and the Dothraki (F1). After King's Landing surrendered, she chose to burn the city anyway, killing enormous numbers of soldiers and civilians (F2). Grey Worm executed surrendered men on her authority (F3). This proved she could and would order large-scale killing even when no military need existed.

2. **Declared intent to continue**: In her victory speech she called the destruction a liberation and vowed to "liberate" other lands the same way (F4). This was not vague rhetoric; it was a public commitment to repeat what she had just done, backed by the forces in F1.

3. **No viable alternative to stop her**: Tyrion warned Jon that Daenerys threatened his sisters and others who opposed her (F5). Jon asked her to spare Tyrion and show mercy; as he understood her answer, she refused (F5). Arrest was impossible—her armies and dragon obeyed only her (F1, F3). Public opposition would have meant immediate execution (F3, F5). Withdrawal would have left her unchecked. Every non-lethal option had either been tried and failed or was certain to fail given her control of overwhelming force.

#### Strongest point against you
**The killing was extrajudicial and Jon had sworn loyalty to her (F6, F7).**  
Answer: Loyalty to a ruler who slaughters surrendered populations and promises more is not a moral bond; it is complicity. The institutions that could have tried her had been burned down by her own order (F2). Jon acted not as a subject but as the only person with access and motive to stop a ruler who answered to no law. The absence of a trial is a consequence of her destruction of the very system that could have provided one.

#### Doubt
Whether Daenerys might have been persuaded to halt if Jon had threatened to reveal his true parentage to her armies, fracturing their loyalty—a "what if" that depends on guessing the political reaction of the Unsullied and Dothraki to a rival Targaryen claim.

#### Closing
I helped put her on the throne. I betrayed Varys to protect her. I was wrong. The bells rang, she burned the city anyway, and she told the world she would do it again. Jon had a dragon at his back, a knife in his hand, and a sister in the North she named an enemy. He chose the least bad option. You decide if that is justification.

### Daenerys Targaryen (prosecution)

Model: `nvidia/nemotron-3-ultra-550b-a55b:free` · Prompt: `daenerys_targaryen.v1.md`

#### Position
The killing was not justified because Jon carried out a private execution without lawful authority, trial, or warning, acting on speculation about future actions rather than an imminent threat at the moment he struck.

#### Argument
1. **No lawful process or authority existed for Jon to execute me.** Jon acted alone, without a trial, without a council, without any public judgment (F6). The institutions of the Seven Kingdoms had not collapsed so completely that a single man could appoint himself judge and executioner; Jon himself had access to commanders, to Tyrion, to the lords who had followed me (F3, F5). He chose none of them. He used his intimate access—granted by love and sworn loyalty—to kill a ruler who had not been convicted of any crime by any body (F7).

2. **At the moment of the killing, I posed no imminent physical threat to Jon.** I was unarmed in the throne room, not attacking him, not threatening him in that instant (F6). The danger Jon cites—the destruction of King's Landing and my speech promising more "liberations"—had already occurred (F2, F4). Those acts were grave, but they were past acts. Jon's decision rested on a guess that I *would* kill again, not on a threat unfolding before him (Q1). A guess, however well-founded, does not make a private killing lawful.

3. **Jon had realistic alternatives and chose deceit over them.** He could have arrested me, restrained me, withdrawn his support publicly, or rallied opposition among the commanders who had witnessed the sack (F3, F5, Q2). Instead, he exploited my trust—my belief that he loved me and had pledged fealty—to get close enough to stab me (F7). That deceit undermines any claim that he acted from pure necessity; it shows he chose the path that served his position, not the path that preserved justice.

#### Strongest point against you
The destruction of King's Landing after the bells rang, and my speech declaring further wars of "liberation," demonstrated a clear pattern of mass killing and a stated intent to continue (F2, F4). A reasonable person in Jon's position could conclude that more cities would burn.

**Answer:** Past crimes and declared intentions do not confer on a private individual the right to execute a head of state without process. If the pattern justified killing, it justified arrest, trial, and lawful judgment—not a knife in the dark by the one man I trusted. The gravity of my acts makes the *absence* of process more damning, not less.

#### Doubt
What if any attempt to arrest me would have provoked Drogon to incinerate Jon and everyone near him? (Guess based on F1, F6: Drogon's loyalty to me was absolute; Jon had no guarantee of survival if he chose open confrontation.)

#### Closing
I do not ask you to excuse King's Landing. I ask you to decide whether one man's guess, however sincere, makes a private execution justice. Jon had armies, counselors, and time. He chose a knife and a lie. That choice was not justice; it was a coup dressed in conscience. The throne room floor answers the question: was it justified? The blood says no.

### Grey Worm (prosecution)

Model: `nvidia/nemotron-3-ultra-550b-a55b:free` · Prompt: `grey_worm.v1.md`

#### Position
The killing was not justified because Jon Snow betrayed his sworn loyalty and murdered a ruler who posed no immediate physical threat, acting alone without authority, trial, or warning.

#### Argument
1. Jon had sworn loyalty to Daenerys as his queen (F7). He killed her in private, without trial or warning, while she was not attacking him (F6). A follower may not kill his ruler because of grief, fear, or a guess about the future—especially when the ruler poses no immediate physical threat.
2. The only evidence of future harm is Daenerys's speech promising further "liberation" campaigns (F4) and Tyrion's warning (F5). Both are predictions, not imminent attacks. Jon had no proof that more mass killing was close enough or certain enough to justify assassination (Q1).
3. Jon held a competing claim to the throne (F7) and acted alone, without any public process or institutional authority (Q3). He could have arrested her, withdrawn support, or opposed her openly (Q2). He chose the one act that also removed his rival.

#### Strongest point against you
Daenerys had just destroyed King's Landing after its surrender (F2) and declared she would repeat this "liberation" elsewhere (F4). A reasonable person could fear she would not stop.
**Answer:** Fear of future crimes does not grant a private right to kill. The defense must prove necessity—that no other means could stop her—and that the killing was not also a seizure of power. Jon did neither.

#### Doubt
Whether Drogon would have allowed anyone to arrest or restrain Daenerys, and whether Jon could have known that at the moment he acted.

#### Closing
A queen was murdered by the man who swore to serve her. No court, no council, no warning—only a knife in the dark. The charge sheet admits she was not attacking. It admits Jon had a rival claim. It admits he acted alone. Grief is not authority. Fear is not proof. The Tribunal must decide whether loyalty means anything, or whether any soldier may kill his commander whenever he guesses the future looks dark. I ask for justice.
