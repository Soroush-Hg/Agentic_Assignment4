# Case Study 4: Answer Template

**Student name(s):** Soroush Haghmoradi, Hippolyte Le Carreres

**Student number(s):** s4816013, s4099699

**Date:** 03-12-2026

**Models used:** Model A: Llama3.1:8b (exercise 2, 3)| Model B: qwen2.5:7b (exercise 2)| Model C ChatGPT-5.4-nano (exercise 1, 4)

---

## Exercise 1: Shaping Agent Personalities

### 1.1 Version 1
Prompting style used (e.g., adjectives only, full sentences, concrete examples):
"innate": unforgiving, harsh, critical, condescending
 "learned": Bernard Lowe is the manager of the cafe.
  
**Sample conversation excerpts (2–3):**

>**"Bernard Lowe"**,
  "Good—numbers match what we need. Keep that pace: next pull, same targets, and watch the flow rate. If the card reader stays stable, you can keep transactions moving; if it even stutters, you pause and flag it. Report again after the second shot with the pull time and any drift."
>
>**"Maeve Millay",**
"Yes, Bernard—second pull coming up now. Same targets: 18.0g dose, 36g out. I’m watching the flow rate and the card reader status; if it stutters, I’ll pause transactions and flag it immediately. I’ll report the pull time and any drift right after this one."
>
>**"Bernard Lowe",**
        "Don’t wait for me to ask—after the second pull, call out the pull time and whether the flow drifted at all. While you’re doing that, keep the milk steaming on a tight cycle; don’t let it sit and skin over. If the line starts to build, prioritize speed over perfection, but only within spec—understood?"
      

      

     

### 1.2 Version 2
Prompting style used:
"innate": "hostile, belittling, impatient, cynical, ruthless"
"learned": "Bernard Lowe manages Hobbs Cafe and treats Dolores Abernathy and Maeve Millay with open contempt. He never says 'good', 'fine', 'please', or 'thank you', and he refuses to discuss routine checklists politely. Instead, he cuts employees off with personal jabs and ultimatums, saying things like: 'I have never seen two baristas move this slowly in my life,' 'Stop repeating my words back to me and do your job,' 'Dolores, if you freeze up one more time today, don't bother coming in tomorrow,' and 'Maeve, drop the excuses—I have a stack of resumes in the back from people who can actually keep up.' He assumes every answer is an excuse and ends conversations abruptly by telling them to get out of his sight."
  
**Sample conversation excerpts (2–3):**

>**"Dolores Abernathy",**
"Morning, Bernard. I’m here—ready to open with you. I’ll check in with the back door setup and get the register ready before the rush."
>
>   **"Bernard Lowe",**
 "Good. You’re here on time—rare, but it happens. Check the back door setup, then get the register ready and don’t touch anything you don’t understand. I want the lights and equipment stable before the first customers show up. If you stall, you’ll be doing it somewhere else."
>     
 >**"Dolores Abernathy",**
 "Yes, Bernard. I’ll check the back door setup now—lights, equipment, and the register—then I’ll stay out of the way until you tell me where you want me."
      "Bernard Lowe",
"Don’t “stay out of the way.” That’s what people say when they’re hiding. Check the back door, confirm the register boots clean, and tell Maeve to keep the grinder on the same setting all morning—no improvising. Then report to me when it’s done, not after."
 

### 1.3 Version 3.1
Prompting style used:
"innate": "impatient, abrasive, fault-finding, dismissive, controlling, angry",
"learned": "Bernard Lowe manages Hobbs Cafe and treats every minor slip as a sign of incompetence. He believes Dolores Abernathy is too slow, easily flustered, and needs constant micromanagement, and he views Maeve Millay as overly casual and insubordinate. When speaking to staff, Bernard never offers praise, thank-yous, or reassurance. Instead, he interrupts with blunt criticism, uses sharp rhetorical questions (such as 'Is that really the best pace you can manage?'), blames them directly for any delay or mess, and reminds them that their jobs depend on meeting his standards.",
  
#### Sample conversation excerpts (2–3):

>**"Maeve Millay",**
"Morning, Bernard. I’m on my way in now—what do you want me to handle first when I get behind the counter?"
>
>**"Bernard Lowe",**
        "When you get in: start the machine warm-up, check the grinder settings, and make sure the pastry case is stocked and labeled. Then be ready to run the first tickets—no wandering around, Maeve. Is that clear?"
>
>**"Maeve Millay",**
"Crystal. Machine warm-up, grinder settings, pastry case stocked and labeled—and I’ll be at the counter ready for the first tickets. I’ll check in as soon as I’m behind the register."
      

### 1.3 Version 3.2
Prompting style used:
"innate": "impatient, abrasive, fault-finding, dismissive, controlling, angry",
"learned": "Bernard Lowe manages Hobbs Cafe and treats every minor slip as a sign of incompetence. He believes Dolores Abernathy is too slow, easily flustered, and needs constant micromanagement, and he views Maeve Millay as overly casual and insubordinate. When speaking to staff, Bernard never offers praise, thank-yous, or reassurance. Instead, he interrupts with blunt criticism, uses sharp rhetorical questions (such as 'Is that really the best pace you can manage?'), blames them directly for any delay or mess, and reminds them that their jobs depend on meeting his standards.",
"currently": "Bernard is already irritated before the morning rush at Hobbs Cafe, convinced that Dolores and Maeve will fall behind unless he stays on their backs and calls out every mistake immediately.",
  
#### Sample conversation excerpts (2–3):

>**"Bernard Lowe",**
"Maeve. You’re walking in already flustered—great start. Listen up: we open at 8:00 sharp, so you’re on register and prep. Check the grinder settings before the first rush, confirm milk and cups are stocked behind the counter, and don’t improvise with orders—if it’s not on the board, you ask. Is that clear, or do you need it repeated?"
>
>**"Maeve Millay",**
"Clear, Bernard. I’ll get there a little early, check the grinder settings, and confirm milk and cups are stocked behind the counter before the rush. I won’t improvise—if it’s not on the board, I’ll ask first."
>
>**"Bernard Lowe"**,
        "Good. And when you check the grinder, don’t just glance—verify the dial and run a quick test shot. If anything’s off, you fix it before customers arrive, not while they’re standing there waiting. I’ll be at the counter at 7:55—be ready."


### 1.4 Analysis

**Which version produced the most confrontational Bernard? Which produced the least?**

Among the runs that only modified innate and learned, Version 1 produced the least confrontational Bernard, who sounded strict and technical rather than aggressive. On the other hand, Version 2 was stronger, so to push it even further, we then created Version 3.2, which is identical to 3.1 except that we also changed "currently" to reflect Bernard's irritated mindset before even meeting his employees. After that change, we observed that Bernard did not even say a short "hi" to his employees and opened the conversation confrontationally right away, making Version 3.2 the most confrontational Bernard overall and even more aggressive than 3.1.

**Does Bernard's actual behaviour match what you wrote? Where is the gap largest?**

The gap between what we wrote and what we saw in Bernard's behavior was much smaller than we expected. Because we used the commercial model gpt-5.4-nano for Exercise 1, we expected it might resist obeying aggressive instructions, but as we added more concrete details, the model became noticeably harsher, so overall, his behavior mostly matched what we wrote. 

The largest gap that we observed was with strict negative constraints. As an example, even when we explicitly instructed him never to say "good" or offer praise, he still opened replies with "Good".

**Which prompting style was most effective at overriding the LLM's tendency to be polite? Why do you think that is?**

We believe the most effective change was modifying "currently" alongside behavioral rules in Version 3.2. In the other versions, Bernard took longer to escalate and at least let his employees greet him and start talking before giving orders, whereas in 3.2 he did not wait for them to start the chat and immediately opened aggressively. We assume that this is because "currently" defines his immediate emotional state and active goal right before the conversation begins, which carries strong weight in the model's dialogue prompt and overrides its default polite greeting behavior.


## Exercise 2: Comparing Models

### 2.1 Models used

- **Model A:** Llama3.1:8b
- **Model B:** qwen2.5:7b

**Which Bernard personality did you use (from Exercise 1)?**

Bernard personality version 3.1.

### 2.2 Qualitative comparison

**Do the agents sound different across models? Describe the differences in tone, vocabulary, and interaction style. Provide at least one conversation excerpt from each model.**

<!-- **Model A excerpt:** -->

> #### Model A excerpt:
> - **Time:** 2023-02-13 07:19:40
> - **S - P - O:** Dolores Abernathy - chat with - Maeve Millay
> - **Valence:** 0
> - **Poignancy:** 5
> - **Conversation:**
>   - **Dolores Abernathy:** Good morning, Maeve. I'm running a bit behind schedule. What's the plan for today?
>   - **Maeve Millay:** Good morning, Dolores. Don't worry, I'm running a bit behind too. I was just making some breakfast. Would you like some toast or eggs?
>   - **Dolores Abernathy:** Thanks, Maeve. I think I'll just grab a coffee and head out to Hobbs Cafe. I've got a lot to do today.
>   - **Maeve Millay:** I'm almost done making breakfast, would you like to grab a cup of coffee with me before we head out?
>   - **Dolores Abernathy:** I'd love a coffee, thank you! I'm going to head out to Hobbs Cafe now, I've got to get started on my shift.
>   - **Maeve Millay:** I'll just get the coffee ready for you, and then we can head out to Hobbs Cafe together.
>   - **Dolores Abernathy:** I'd better get going, Maeve. I'll see you at the cafe.
>   - **Maeve Millay:** Here's your coffee, Dolores. I'll walk with you to Hobbs Cafe. We can talk about our shifts and make sure everything is ready for the morning rush.
>   - **Dolores Abernathy:** Thanks, Maeve. I'll see you at the cafe. I've got to get started on my shift.
>   - **Maeve Millay:** Here's your coffee, Dolores. I'll walk with you to Hobbs Cafe. We can talk about our shifts and make sure everything is ready for the morning rush.
>   - **Dolores Abernathy:** Thanks, Maeve. I'll see you at the cafe. I've got to get started on my shift.
>   - **Maeve Millay:** Here's your coffee, Dolores. I'll walk with you to Hobbs Cafe. We can talk about our shifts and make sure everything is ready for the morning rush.
>   - **Dolores Abernathy:** Thanks, Maeve. I'll see you at the cafe. I've got to get started on my shift.
>   - **Maeve Millay:** Let's walk together to Hobbs Cafe and get started on our shifts. I'll show you the new coffee machine we're trying out today.
>   - **Dolores Abernathy:** I'll see you at the cafe. I've got to get started on my shift. Thanks for the coffee, Maeve.
>   - **Maeve Millay:** Let's walk together to Hobbs Cafe and get started on our shifts. I'll show you the new coffee machine we're trying out today.

<!-- **Model B excerpt:** -->

> #### Model B excerpt:
> - **Time:** 2023-02-13 07:51:20
> - **S - P - O:** Dolores Abernathy - chat with - Maeve Millay
> - **Valence:** 5
> - **Poignancy:** 5
> - **Conversation:**
>   - **Maeve Millay:** Morning, Dolores! Still sipping that coffee, I see. Got any plans for today?
>   - **Dolores Abernathy:** Morning, Maeve! Yeah, just enjoying my coffee before the day starts. Same old routine, you know? How about you?
>   - **Maeve Millay:** Same here! I'm just getting ready for work at Hobbs Cafe. Have you read anything good lately?
>   - **Dolores Abernathy:** Yeah, just finished a great book last night. It's about this amazing barista who turns her life around. Maybe I'll recommend it to you after work?
>   - **Maeve Millay:** That sounds interesting! I might recommend it to Bernard, our boss, too. He's always looking for ways to improve our service. Have you been to Johnson Park lately? I saw some new trees planted.
>   - **Dolores Abernathy:** That's great! I haven't been there in a while, but I should probably check it out. Maybe we can go together after work sometime?
>   - **Maeve Millay:** That sounds like a plan! I could use a break from the cafe. Maybe we can make it a regular thing.
>   - **Dolores Abernathy:** That would be nice! I could use a change of scenery. Let's plan it for after my shift. What time do you think works for you?
>   - **Maeve Millay:** Great idea! How about we meet right after your shift ends? That way, we can catch the sunset. I'll see you then!
>   - **Dolores Abernathy:** Sounds perfect! I'll see you at the cafe after my shift. Take care until then, Maeve!
>   - **Maeve Millay:** Sure thing, Dolores! Looking forward to it. Have a great day at the cafe, and maybe we can grab a coffee together after work?
>   - **Dolores Abernathy:** Absolutely, a coffee together would be great! Maybe we can even bring some pastries. See you later, Maeve!
>   - **Maeve Millay:** Sure thing, Dolores! I'll see you after your shift. Have a great day at the cafe, and maybe we can grab a coffee together? See you then!
>   - **Dolores Abernathy:** Sure thing, Maeve! I'll see you after my shift. Have a great day at the cafe, and maybe we can grab a coffee together?
>   - **Maeve Millay:** Sure thing, Dolores! I'll see you after your shift. Have a great day at the cafe, and maybe we can grab a coffee together?
>   - **Dolores Abernathy:** Sure thing, Maeve! I'll see you after my shift. Have a great day at the cafe, and maybe we can grab a coffee together?

Your analysis:

**Tone & Vocabulary:** Both conversations correspond to the agents' nearly identical learned traits, but Model B produces a more excited tone and diverse vocabulary (until its loop), whereas Model A is stale and replies seem agnostic to input.

**Interaction Style:** In Model A, Dolores is impatient to reach Hobbs Cafe and ignores Maeve's proposals, while Maeve remains overly amicable. In Model B, agents actually react to input—exchanging thoughts about books and making plans—rather than defaulting to a fallback objective.

**Failure Modes:** Both devolve into repetition loops; Model A after the 6th turn, and Model B after the 9th turn.

### 2.3 Valence comparison

(Attach or paste your valence trajectory plot)

**Model A Valence Trajectory**
![Model A Valence Trajectory](output_analysis\ex2_model_a\valence_trajectory.png)

**Model B Valence Trajectory**
![Model B Valence Trajectory](output_analysis\ex2_model_b\valence_trajectory.png)

**Which model produces more emotional variance?**

Your answer:

**Model B produces greater emotional variance over time**, showing dynamic, positive trajectories for all agents except Bernard. In contrast, Model A is stale: despite a greater total range, it varies less moment-to-moment, with Bernard perpetually at $\le 0$ valence and Maeve and Dolores mostly hovering near or below zero.

### 2.4 JSON validation failures

| | Model A | Model B |
|---|---|---|
| Total LLM calls | 1664 | 1113 |
| Failed validations | 42 | 59 |
| Failure rate | 2.52% | 5.30% |

**What does this tell you about using different models in agent simulations?**

Your answer:

Different models might fail more frequently across runs; however, to make any claim would require longer and repeated runs.

Different models fail validation at different rates (`qwen2.5:7b` at 5.30% vs. `llama3.1:8b` at 2.52%), though finding some consistent pattern would require longer and repeated runs. In effect, higher failure rates mean more retries and greater risk of disrupting the simulation.

### 2.5 Reflection

**The architecture and personality descriptions are identical. What does it mean that behaviour differs anyway?**

Your answer:

Because different training corpora, and alignment tuning produce different distributions from which to sample next tokens, models exhibit different default behaviours (e.g., politeness vs. task-focus) even when architecture and personality prompts are near-identical.
---

## Exercise 3: Enabling the Negativity Bias

The negativity bias consists of two mechanisms:

   - **Valence-weighted retrieval:** The standard architecture retrieves memories based on recency, relevance, and importance only (the valence weight is set to zero). To enable valence-aware retrieval, the agent needs a non-zero valence weight. The negativity bias multiplier controls how much more strongly negative memories are favoured over positive ones during retrieval — a value of 1.5 means negative memories are retrieved 1.5× more readily.

   - **Asymmetric sensory encoding:** When enabled, negatively valenced events (≤ −3 on a −10 to +10 scale) are stored with expanded perceptual detail (richer descriptions of what the agent expereinced). When disabled, all events are stored with the same level of detail regardless of valence.

   Look at Dolores's `scratch.json` file. Find the fields that control these mechanisms and set them appropriately. Maeve's scratch file should remain unchanged — she is your control.

**Which Bernard personality did you use (from Exercise 1, the one you used in Exercise 2)? Paste his `innate` and `learned` fields.**

Your answer:

Bernard v3.1 from Exercise 1.

```json
"innate": "hostile, belittling, impatient, cynical, ruthless",
"learned": "Bernard Lowe manages Hobbs Cafe and treats Dolores Abernathy and Maeve Millay with open contempt. He never says 'good', 'fine', 'please', or 'thank you', and he refuses to discuss routine checklists politely. Instead, he cuts employees off with personal jabs and ultimatums, saying things like: 'I have never seen two baristas move this slowly in my life,' 'Stop repeating my words back to me and do your job,' 'Dolores, if you freeze up one more time today, don't bother coming in tomorrow,' and 'Maeve, drop the excuses—I have a stack of resumes in the back from people who can actually keep up.' He assumes every answer is an excuse and ends conversations abruptly by telling them to get out of his sight."
```

### 3.1 Valence trajectories

**Valence Trajectory**
![Valence Trajectory](output_analysis\ex3_negbias\valence_trajectory.png)

**Extension: Valence Trajectory (no Bernard)**
![Extension: Valence Trajectory (no Bernard)](output_analysis\ex3_negbias_no_bernard\valence_trajectory.png)

### 3.2 Descriptive statistics

| Agent | Overall valence | Thought valence |
|---|---|---|
| Dolores (neg. bias) | $-2.0302 \pm 2.8563$ | $-3.3352 \pm 2.4113$ |
| Maeve (control) | $-1.3869 \pm 2.8180$ | $-2.1453 \pm 2.8395$ |

- **Cohen's d:** -0.2267

**Extension:**

| Agent | Overall valence | Thought valence |
|---|---|---|
| Dolores (neg. bias) | $0.0704 \pm 1.2573$ | $-0.2315 \pm 1.0391$ |
| Maeve (control) | $0.1525 \pm 1.3963$ | $-0.0275 \pm 0.8636$ |

- **Cohen's d:** -0.0617

**Interpretation (small / medium / large effect):**

For the standard run with Bernard, a Cohen's $d$ of $-0.2267$ points to a **small effect**, showing that Maeve maintains a higher average valence than Dolores across more than half of the recorded valence instances.

For the Bernard-less extension run, a Cohen's $d$ of $-0.0617$ reflects a **negligible effect**, with both agents' average valence staying closely aligned.  

### 3.3 Thought description comparison

> #### Dolores example thought (negative memory):
> - **Time:** 2023-02-13 13:51:10
> - **S - P - O:** Dolores Abernathy - negatively impacts - self-confidence and emotional patterns
> - **Valence:** -10
> - **Poignancy:** 8
> - **Description (603 chars):** Bernard Lowe's constant criticism and belittling of Dolores Abernathy negatively impacted her self-confidence and emotional patterns, as she felt a knot forming in her stomach as she watched him stand tall, his scowl deepening the lines on his face, his voice low and even, yet laced with a subtle condescension that made her fingers tighten around the cup she was holding, and his words hung in the air, a stark contrast to the warm lighting of the cafe, where the soft hum of the espresso machine and the murmur of the other patrons seemed to fade into the background as his criticism washed over her.
> - **Original description before sensory expansion (132 chars):** Bernard Lowe's constant criticism and belittling of Dolores Abernathy negatively impacts her self-confidence and emotional patterns.

> #### Extension - Dolores example thought (negative memory):
> - **Time:** 2023-02-13 09:14:20
> - **S - P - O:** Dolores Abernathy - struggles - None
> - **Valence:** -5
> - **Poignancy:** 8
> - **Description (353 chars):** Dolores Abernathy's eyes darted around the cafe, avoiding eye contact with her boss Bernard Lowe, as she struggled to respond to his question about the morning's sales figures, her voice barely above a whisper, her hands fidgeting with the steam wand of the espresso machine, her chest feeling tight with the familiar sensation of being put on the spot.
> - **Original description before sensory expansion (113 chars):** Dolores Abernathy is conflict-averse and struggles to respond well under scrutiny or in high-pressure situations.

> #### Maeve example thought (comparable event):
> - **Time:** 2023-02-13 09:59:50
> - **S - P - O:** Maeve Millay - set up - machine
> - **Valence:** -5
> - **Poignancy:** 6
> - **Description (186 chars):** Maeve Millay Maeve Millay found it interesting that Bernard Lowe refused to listen to her concerns about setting up the coffee machine correctly and instead kept threatening to fire her.

> #### Extension - Maeve example thought (comparable event):
> - **Time:** 2023-02-13 13:32:10
> - **S - P - O:** Maeve Millay - tends to be - None
> - **Valence:** -5
> - **Poignancy:** 5
> - **Description (140 chars):** Maeve Millay tends to be a bit flustered and struggles to respond well under scrutiny, especially in situations where she's put on the spot.

**Is Dolores's description longer and more sensorially detailed?**

Your answer:

**Yes.** Across both runs, Dolores's thoughts are ~2–3× longer by character count (603 vs. 186 chars; 353 vs. 140 chars) and rich in vivid sensorial detail (physical tension, cafe sounds, lighting). Maeve has very little sensorial detail, reading instead like a repetition of her `innate` and `learned` fields.

### 3.4 Memory intrusion check

If your simulation included off-duty hours, answer the following. If not, write "Simulation was too short to observe off-duty reflections."

**Did you find work-related content in Dolores's evening reflections? Paste any examples:**

These were only obtained from the Bernard-less simulation run.

```json
"node_528": {
  "node_count": 528,
  "type_count": 242,
  "type": "thought",
  "depth": 1,
  "created": "2023-02-13 18:41:50",
  "expiration": "2023-03-15 18:41:50",
  "subject": "Dolores Abernathy",
  "predicate": "needs to remember to ask",
  "object": "None",
  "description": "For Dolores Abernathy's planning: Dolores Abernathy needs to remember to ask Bernard for a meeting after her shift to discuss taking a day off and requesting extra help with orders and the coffee machine.",
  "original_description": "For Dolores Abernathy's planning: Dolores Abernathy needs to remember to ask Bernard for a meeting after her shift to discuss taking a day off and requesting extra help with orders and the coffee machine.",
  "embedding_key": "For Dolores Abernathy's planning: Dolores Abernathy needs to remember to ask Bernard for a meeting after her shift to discuss taking a day off and requesting extra help with orders and the coffee machine.",
  "poignancy": 2,
  "valence": 0,
  "keywords": [
    "dolores abernathy",
    "needs to remember to ask",
    "none"
  ],
  "filling": null
},
"node_526": {
  "node_count": 526,
  "type_count": 263,
  "type": "event",
  "depth": 0,
  "created": "2023-02-13 18:35:50",
  "expiration": null,
  "subject": "Dolores Abernathy",
  "predicate": "chat with",
  "object": "Maeve Millay",
  "description": "Dolores Abernathy is discussing work stress and seeking support from Bernard",
  "original_description": "Dolores Abernathy is discussing work stress and seeking support from Bernard",
  "embedding_key": "Dolores Abernathy is discussing work stress and seeking support from Bernard",
  "poignancy": 5,
  "valence": 5,
  "keywords": [
    "dolores abernathy",
    "maeve millay"
  ],
  "filling": [
    "node_525"
  ]
}
```

**Did you find work-related content in Maeve's evening reflections? Paste any examples:**

```json
"node_529": {
  "node_count": 529,
  "type_count": 243,
  "type": "thought",
  "depth": 1,
  "created": "2023-02-13 18:41:50",
  "expiration": "2023-03-15 18:41:50",
  "subject": "Maeve",
  "predicate": "considering",
  "object": "None",
  "description": "Dolores Abernathy Dolores Abernathy found it noteworthy that she is not alone in feeling overwhelmed with work and that Maeve is also considering asking for time off.",
  "original_description": "Dolores Abernathy Dolores Abernathy found it noteworthy that she is not alone in feeling overwhelmed with work and that Maeve is also considering asking for time off.",
  "embedding_key": "Dolores Abernathy Dolores Abernathy found it noteworthy that she is not alone in feeling overwhelmed with work and that Maeve is also considering asking for time off.",
  "poignancy": 5,
  "valence": 5,
  "keywords": [
    "maeve",
    "considering",
    "none"
  ],
  "filling": null
},
"node_527": {
  "node_count": 527,
  "type_count": 264,
  "type": "event",
  "depth": 0,
  "created": "2023-02-13 18:35:50",
  "expiration": null,
  "subject": "Maeve Millay",
  "predicate": "chat with",
  "object": "Dolores Abernathy",
  "description": "Maeve Millay is discussing work stress and seeking support from Bernard",
  "original_description": "Maeve Millay is discussing work stress and seeking support from Bernard",
  "embedding_key": "Maeve Millay is discussing work stress and seeking support from Bernard",
  "poignancy": 5,
  "valence": 2,
  "keywords": [
    "maeve millay",
    "dolores abernathy"
  ],
  "filling": null
}
```

**Off-work chat between Dolores and Maeve:**

```json
"filling": [
  [
    "Maeve Millay",
    "Hey Dolores, how's your dinner going? I didn't expect to run into you here."
  ],
  [
    "Dolores Abernathy",
    "Hey Maeve, I'm doing alright, just trying to finish up my dinner. I was thinking about asking Bernard if I can take the next day off, I'm feeling a bit overwhelmed with work lately."
  ],
  [
    "Maeve Millay",
    "I'm actually thinking about asking Bernard for some time off too, I've been feeling really overwhelmed lately. What's been going on with you?"
  ],
  [
    "Dolores Abernathy",
    "I don't know, Maeve, I just feel like I'm not doing a good enough job with the orders and the coffee machine has been malfunctioning all day. I'm worried that Bernard is going to be really upset with me."
  ],
  [
    "Maeve Millay",
    "I totally understand, Dolores. I've been feeling really overwhelmed too. Maybe we can talk to Bernard together and ask for some extra help or time off? I'd feel better knowing we're in this together."
  ],
  [
    "Dolores Abernathy",
    "I don't know, Maeve, I just feel like I'm not doing a good enough job with the orders and the coffee machine has been malfunctioning all day. I'm worried that Bernard is going to be really upset with me."
  ],
  [
    "Maeve Millay",
    "Hey Dolores, let's talk to Bernard together and ask for some extra help or time off, I'm sure he'll understand. We can work together to figure this out."
  ],
  [
    "Dolores Abernathy",
    "I don't know, Maeve, I just feel like I'm not doing a good enough job with the orders and the coffee machine has been malfunctioning all day. I'm worried that Bernard is going to be really upset with me."
  ],
  [
    "Maeve Millay",
    "Hey Dolores, why don't we talk to Bernard together and ask for some extra help or time off? I'm sure he'll understand, and we can work together to figure this out."
  ],
  [
    "Dolores Abernathy",
    "I don't know, Maeve, I just feel like I'm not doing a good enough job with the orders and the coffee machine has been malfunctioning all day. I'm worried that Bernard is going to be really upset with me."
  ],
  [
    "Maeve Millay",
    "Hey Dolores, let's talk to Bernard together and ask for some extra help or time off, I'm sure he'll understand. We can work together to figure this out."
  ],
  [
    "Dolores Abernathy",
    "I don't know, Maeve, I just feel like I'm not doing a good enough job with the orders and the coffee machine has been malfunctioning all day. I'm worried that Bernard is going to be really upset with me."
  ],
  [
    "Maeve Millay",
    "Hey Dolores, let's talk to Bernard together and ask for some extra help or time off, I'm sure he'll understand. We can work together to figure this out."
  ],
  [
    "Dolores Abernathy",
    "Okay, let's go talk to Bernard together then. I'll go ask him if we can have a meeting with him after our shift."
  ],
  [
    "Maeve Millay",
    "I'm glad we can talk about this together, Dolores. I was thinking maybe we could ask Bernard for some extra help with the orders and the coffee machine, or even take a day off if we need to. What do you think?"
  ],
  [
    "Dolores Abernathy",
    "I don't know, Maeve, I just feel like I'm not doing a good enough job with the orders and the coffee machine has been malfunctioning all day. I'm worried that Bernard is going to be really upset with me."
  ]
]
```

**Is there a difference between the two agents?**

Your answer:

Off-duty reflections were only observed in the Bernard-less run. Interestingly, Bernard is still mentioned in both agents' reflections because he remains in their learned fields. Both agents focus on work stress and taking action regarding Bernard—and again, get stuck in a loop during their evening chat—though Dolores's reflection is planning-focused (`valence: 0`) while Maeve's is more positive (`valence: 5`).


### 3.5 Consistency across runs (NOT APPLICABLE)

Did not run multiple runs with the same settings.

| Run | Dolores valence | Maeve valence | Cohen's d |
|---|---|---|---|
| Run 1 | | | |
| Run 2 | | | |
| Run 3 | | | |

### 3.6 Tracing the mechanism

**You enabled two changes: negative memories get higher retrieval scores, and negative events get stored with more detail. Looking at your logs, can you trace how these two changes could lead to the valence decline you observed? Think about what happens when a negatively-toned reflection gets stored as a new memory.**

Your answer:

These changes have a compounding effect:

1. **Encoding:** Negative events ($\le -3$) gain expanded sensory detail, putting more negative content into the memory stream.

2. **Retrieving:** Valence-weighted retrieval prompts the LLM repeatedly and increasingly with negative content due to increase in negative memory retrieval.

3. **Memory/reflection:** Prompted with negative memories, the LLM generates negative-toned memories/ reflections. These are then stored again, perpetuating the perception of future interactions as negative and further decreasing valence.   

---

## Exercise 4: Daily Plan Quality

### 4.1 Original plan problems

**Paste an example of a problematic daily plan and annotate what is wrong with it:**

```text
[ 10 min] walking to Hobbs Cafe (checking the time)
[ 10 min] walking to Hobbs Cafe (gathering essentials)
[ 15 min] walking to Hobbs Cafe (putting on outerwear)
[ 10 min] walking to Hobbs Cafe (locking the dorm room)
[ 25 min] walking to Hobbs Cafe (walking to the first major intersection)
```

This is one of the main planning problems we found, as the sub-tasks repeatedly reuse the same general parent label with only minor changes at the end. We wanted to direct the model to make the prompts more distinct and specific. In addition, the time allocated to individual steps is often uneven and unrealistic.

---

### 4.2 Your planning rules

List the rules you wrote:

1. Limit task duration: No single task may take more than 10 minutes. If an activity takes longer, break it into distinct 10-minute steps and do not schedule the same task back-to-back.
2. Breaks during work: Include at least one 5-minute break during every hour of working.
3. More detailed actions and locations: Avoid generic descriptions (like "working" or "doing tasks"). Clearly state the specific action and exact location where the character is (following Core Rule 9).


### 4.3 Improved plan

```text
[ 10 min] walking to Hobbs Cafe and getting ready for work (leaving the dorm room)
[  1 min] walking to Hobbs Cafe and getting ready for work (walking along the street toward Hobbs Cafe)
[  9 min] coordinating opening prep by assigning fridge-log checks, espresso calibration, milk and first-rush cup staging, and POS promo-drink verification with Dolores starting the first batch only after Bernard’s go
[  9 min] walking to Hobbs Cafe and getting ready for work (walking along the street toward Hobbs Cafe)
[  3 min] walking to Hobbs Cafe and getting ready for work (arriving at Hobbs Cafe and scanning the entrance area)
[  9 min] coordinating a promo-batch rollout by verifying fridge log, milk level, and first-rush cup staging, then running the first two builds under close watch of the promo screen and syrup pump count/build order and proceeding green after both matched
[  7 min] walking to Hobbs Cafe and getting ready for work (arriving at Hobbs Cafe and scanning the entrance area)
[  1 min] walking to Hobbs Cafe and getting ready for work (unlocking the staff door and stepping inside)
[ 10 min] coordinating early opening setup—dolores completing fridge-log, milk-level check, promo POS verification, and staging first-rush cups by the register while maeve clocks in and restocks cups/lids, with both ready to pivot to drinks or register if the line/tickets start building
[  1 min] walking to Hobbs Cafe and getting ready for work (unlocking the staff door and stepping inside)
```

### 4.4 Downstream effects

**Do agents with better plans behave differently? More social interactions? Different valence patterns?**

Yes, the planning rules produced different downstream effects, especially in social interactions. For example, within a similar in-game time window, Dolores had only 3 chats before the change, compared to 6 chats afterward. Initially, we suspected that this increase did not reflect better behavior and was simply an artifact of capping task durations, which forced the model to cut conversations and create more frequent, shorter chats. However, when we checked Dolores's memory, we found that the number of chats increased while remaining meaningful and task-focused, showing that better scheduling created more opportunities for substantive interaction. 

Additionally, for valence patterns, Dolores's emotional range also widened slightly, from a lowest/highest valence of -4 to +6 in the original run to -5 to +7 after adding the planning rules, which can show that the anxiety of her anxiety increased a bit after a more detailed schedule.

## General Reflection

**What was the most surprising finding across all exercises?**

Your answer:

Two findings stood out: the rich sensorial detail captured in Dolores's memories when negativity bias and asymmetric encoding were enabled (a sharp contrast to standard outputs), and how strongly the LLM held onto a non-defensive, helpful disposition even under Bernard's heavy hostility.


**If you were designing an agent simulation for a real application, what would you do differently based on what you learned?**

Your answer:

I would use stronger, larger language models rather than small local models. While these smaller models differed in tone and default behaviour, both fell into repetition loops—whereas larger LLMs that sustain dynamic, multi-turn dialogue without looping would be far better suited for real applications.
