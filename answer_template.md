# Case Study 4: Answer Template

**Student name(s):**

**Student number(s):**

**Date:**

**Models used:** Model A: ___ | Model B: ___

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

- Model A:
- Model B:

**Which Bernard personality did you use (from Exercise 1)?**

### 2.2 Qualitative comparison

**Do the agents sound different across models? Describe the differences in tone, vocabulary, and interaction style. Provide at least one conversation excerpt from each model.**

Model A excerpt:

>

Model B excerpt:

>

Your analysis:

### 2.3 Valence comparison

(Attach or paste your valence trajectory plot)

**Which model produces more emotional variance?**

Your answer:

### 2.4 JSON validation failures

| | Model A | Model B |
|---|---|---|
| Total LLM calls | | |
| Failed validations | | |
| Failure rate | | |

**What does this tell you about using different models in agent simulations?**

Your answer:

### 2.5 Reflection

**The architecture and personality descriptions are identical. What does it mean that behaviour differs anyway?**

Your answer:

---

## Exercise 3: Enabling the Negativity Bias

The negativity bias consists of two mechanisms:

   - **Valence-weighted retrieval:** The standard architecture retrieves memories based on recency, relevance, and importance only (the valence weight is set to zero). To enable valence-aware retrieval, the agent needs a non-zero valence weight. The negativity bias multiplier controls how much more strongly negative memories are favoured over positive ones during retrieval — a value of 1.5 means negative memories are retrieved 1.5× more readily.

   - **Asymmetric sensory encoding:** When enabled, negatively valenced events (≤ −3 on a −10 to +10 scale) are stored with expanded perceptual detail (richer descriptions of what the agent expereinced). When disabled, all events are stored with the same level of detail regardless of valence.

   Look at Dolores's `scratch.json` file. Find the fields that control these mechanisms and set them appropriately. Maeve's scratch file should remain unchanged — she is your control.

**Which Bernard personality did you use (from Exercise 1, the one you used in Exercise 2)? Paste his `innate` and `learned` fields.**

Your answer:

### 3.1 Valence trajectories

(Attach or paste your plot of Dolores vs Maeve valence over time)

### 3.2 Descriptive statistics

| Agent | Overall valence | Thought valence |
|---|---|---|
| Dolores (neg. bias) | | |
| Maeve (control) | | |

**Cohen's d:**

**Interpretation (small / medium / large effect):**

### 3.3 Thought description comparison

**Dolores example thought (negative memory):**

>

**Maeve example thought (comparable event):**

>

**Is Dolores's description longer and more sensorially detailed?**

Your answer:

### 3.4 Memory intrusion check

If your simulation included off-duty hours, answer the following. If not, write "Simulation was too short to observe off-duty reflections."

**Did you find work-related content in Dolores's evening reflections? Paste any examples:**

>

**Did you find work-related content in Maeve's evening reflections? Paste any examples:**

>

**Is there a difference between the two agents?**

Your answer:

### 3.5 Consistency across runs (if applicable)

| Run | Dolores valence | Maeve valence | Cohen's d |
|---|---|---|---|
| Run 1 | | | |
| Run 2 | | | |
| Run 3 | | | |

### 3.6 Tracing the mechanism

**You enabled two changes: negative memories get higher retrieval scores, and negative events get stored with more detail. Looking at your logs, can you trace how these two changes could lead to the valence decline you observed? Think about what happens when a negatively-toned reflection gets stored as a new memory.**

Your answer:

---

## Exercise 4: Daily Plan Quality

### 4.1 Original plan problems

**Paste an example of a problematic daily plan and annotate what is wrong with it:**

>```text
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

>```text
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

Your answer:

---

## General Reflection

**What was the most surprising finding across all exercises?**

Your answer:

**If you were designing an agent simulation for a real application, what would you do differently based on what you learned?**

Your answer:
