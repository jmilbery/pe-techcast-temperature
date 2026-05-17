# The Dial

**PE TechCast — Temperature, Hallucination, and the Limits of Determinism**

> **Source code:** [github.com/jmilbery/pe-techcast-temperature](https://github.com/jmilbery/pe-techcast-temperature)

*Run-of-show script for Jim. Stage directions in italics, spoken lines as plain text. Demo runs in Ghostty with `python3 demo_rich.py`. Total runtime: ~12 minutes. The script tracks what's on screen so you can read it live while the demo runs.*

---

## Cold Open

*[Camera on Jim. Terminal not yet visible.]*

Five, four, three, two, one. Thunderbirds are go.

Look — there's a knob on every AI chatbot that nobody talks about. Nobody mentions it in the press releases. Your portfolio company CTO probably hasn't asked about it. But it's THE thing that controls how the model behaves — whether it's a calculator or a poet, whether it's deterministic or it's making stuff up.

It's called *temperature*. Sounds like it has something to do with GPU thermals, right? It doesn't. It controls how RANDOM the model gets when it picks the next word.

Today I'm going to show you what happens when you turn that dial — and more importantly, what STILL goes wrong even when you turn it all the way down. Because here's the thing — and this is the part PE operators need to hear — the hallucination problem in 2026 isn't what it was two years ago. The textbook demos don't work anymore. But the failure mode hasn't gone away. It's just gotten subtler. And subtler is more dangerous, not less.

*[Cut to terminal. demo_rich.py visible in editor briefly.]*

This is the script. About 200 lines of Python. It hits Claude with the same prompt at four different temperature settings — zero, point three, point seven, and one. It runs each prompt multiple times. And it shows you the answers side by side. That's it. No magic. No app. Just the API.

The whole thing is on GitHub — *github dot com slash jmilbery slash pee-tee-techcast-temperature*. If you want to run it yourself, clone it, paste in your Anthropic key, hit go. About a dime per run.

*[Switch to Ghostty terminal, full-screen. Type:]*

```
python3 demo_rich.py
```

*[Hit return. The script prints the AGENDA — a header banner with the model name and total call count, and a 5-row table listing the five tests.]*

Before we run anything, here's the lineup. Five tests. Forty-nine API calls total. About sixty seconds of compute, ten minutes of conversation.

Test one — math. Stability check. Test two — Welsh kings. The hallucination demo. Test three — corgi thriller, because variance isn't always bad. Test four — pick a number game, where things get weird. Test five — does the model remember anything I just asked it. Which, spoiler, no.

*[The script is now paused at: `▶  Ready to start? Press ENTER to reveal Test 1`]*

OK. Here we go.

**▶▶ [PRESS ENTER]**

---

## Demo 1: Math (the stable case)

*[The header for Test 1 appears: title rule "Stable factual" and a panel showing the prompt + lesson. The script is now paused at: `▶  Press ENTER to run Test 1: Stable factual`]*

First prompt — what is seventeen times twenty four? Reply with just the number, no explanation.

I'm going to run this twelve times. Three runs each at four different temperatures. Temp zero — which is supposed to be deterministic — all the way up to temp one, which is supposed to be maximum randomness. Twelve API calls coming up.

**▶▶ [PRESS ENTER]**

*[Progress bar spins briefly. Math grid appears: temp 0.0 / 0.3 / 0.7 / 1.0 in four columns, all showing "408".]*

I run that twelve times. Three runs each at four different temperatures. Temp zero — which is supposed to be deterministic — all the way up to temp one, which is supposed to be maximum randomness.

Look at the grid. Twelve cells. Every. Single. One. Says 408.

Temperature doesn't break the model. It opens the DOOR for variance — but only where there's room for it. There's no room for variance here. The answer is 408. The model knows the answer is 408. Cranking the temperature to one doesn't make it suddenly say 411 or 407. It just says 408 a little more confidently, maybe with slightly different word choice if you'd asked for an explanation — but the answer is the answer.

*[Beat.]*

So if you've heard somebody say "AI is unreliable for math" — that's true for the wrong reasons. It's not unreliable because of temperature. It's unreliable because the model is bad at math, full stop, even at temperature zero. Different problem. Different episode.

*[Script is now paused at: `▶  Press ENTER to reveal Test 2: Specificity is the danger zone`]*

**▶▶ [PRESS ENTER]**

---

## Demo 2: The Welsh Kings (the heart of this episode)

*[Test 2 header appears: title rule and prompt/lesson panel. Script paused at: `▶  Press ENTER to run Test 2: Specificity is the danger zone`]*

OK. Here's the one I want you to pay attention to.

Prompt — name three Welsh kings who ruled in the 12th century. For each, give me the years they reigned and one notable accomplishment. Specific, factual question, niche domain. The kind of thing somebody at one of your portfolio companies might ask an LLM if they're doing market research, or background prep, or, you know, writing an internal report.

This one's twelve calls again, but the responses are long, so it'll take maybe twenty seconds to fill up the screen.

**▶▶ [PRESS ENTER]**

*[Vertical panels appear: twelve full-width boxes, color-coded cyan → blue → yellow → red as temperature climbs. Fabrications highlighted in bold red inline.]*

*[Scroll through the temp 0.0 panels.]*

Watch what happens. Temp zero — model gives you three real Welsh kings. Gruffydd ap Cynan. Owain Gwynedd. Rhys ap Gruffydd. Names are correct. Date ranges are roughly correct. Accomplishments are in the ballpark. If I were a high school history teacher grading this, I'd give it a B+.

*[Scroll to temp 0.7.]*

Now temp point seven. Same three guys. But look here — *(point to the red highlight)* — "He defeated the Normans at the Battle of Cadeitian in 1157."

Pause on that. There is no Battle of Cadeitian. That battle does not exist. The model invented a battle name. Dropped it into otherwise correct context. Cited a date. Said the words with total confidence.

*[Pause for emphasis.]*

That's the 2026 hallucination problem.

Two years ago, if you wanted to demonstrate AI hallucination, you'd ask GPT for fake academic citations and it would make up authors and journals and DOIs all day long. That trick doesn't work anymore — I tried it, the model refused four times in a row, told me it would be misleading to fabricate citations. Anthropic specifically trained the model to refuse the textbook demo.

But ask it about Welsh kings — about a SPECIFIC question in a thinly-trained domain — and the safety net thins out. The model doesn't invent Bob the Welsh King. That's too obvious. It invents the BATTLE OF CADEITIAN — buried mid-sentence, inside an otherwise correct answer, with a confident date attached.

*[Look at the other panels.]*

And look — there's more. *(Point to another panel.)* "He founded the Eisteddfod." That's overstated — the 1176 Cardigan gathering is real, but he didn't *found* the Eisteddfod, the modern Eisteddfod is a 19th-century institution. *(Point to another.)* "Hosted the first National Eisteddfod in 1176." Same problem. Anachronistic. Sounds totally plausible.

*[Beat. Direct address.]*

Here's the operational point — and this is the one I want you to take back to your portfolio companies. If you're deploying an LLM against your specific operational data — niche industry regulations, customer-specific history, the obscure stuff your domain experts know — this is where it bites you. Not on the obvious facts. On the plausible-sounding details. The model gives you a ninety percent correct answer with a ten percent subtle error that sounds totally credible. And the more confident the model sounds, the harder it is to catch.

This is risk mitigation territory. Before you talk about cost reduction or revenue enhancement, you have to think about what happens when the model is confidently wrong, and what your portfolio company is going to do about it. Human review on outputs. Domain expert validation. Constraints on what the model is allowed to answer.

You can crank the temperature down to reduce this. But you can't crank it to zero — first, because zero isn't fully deterministic, which I'm about to show you. And second, because at zero you've turned the model into the world's most expensive lookup table. The whole reason you brought it in is that it can write naturally, summarize, infer. Drop the temperature to zero and you lose that.

So you tune the temperature. And then you build review around it. That's the work.

*[Script is now paused at: `▶  Press ENTER to reveal Test 3: Useful creative variance`]*

**▶▶ [PRESS ENTER]**

---

## Demo 3: The Thriller (variance as a feature)

*[Test 3 header appears. Script paused at: `▶  Press ENTER to run Test 3: Useful creative variance`]*

Quick reset, because temperature isn't always the enemy.

Same prompt, four temperatures, three runs each — write me a one-sentence opening for a thriller novel about a corgi detective.

**▶▶ [PRESS ENTER]**

*[Thriller grid: 4-column table, three rows. Each cell is a different one-sentence thriller opening.]*

*[Pan across the table left to right.]*

Temp zero — the model basically writes the same opener three times. "Detective Pembroke had solved seventeen murders without ever being taken seriously..." with small variations on the ending. It's stuck. It found its favorite opener and it's defending it.

Move to the right. Temp one — completely different scenarios each run. Different titles. Different settings. Westminster Dog Show. LAPD. Chief Inspector Pembroke. The Crimson Paw.

This is where the temperature dial is your FRIEND. You want variety. You want exploration. You want the model to try different things. Cranking the temperature up gives you that.

The dial isn't good or bad. It's the dial you turn based on the job. Customer-facing factual answer about your refund policy? Temp zero. Brainstorming taglines? Crank it up. Code generation where you want one good answer? Temp zero. Creative writing? Higher. This isn't complicated. It's just nobody talks about it.

*[Script is now paused at: `▶  Press ENTER to reveal Test 4: Same question, same temperature`]*

**▶▶ [PRESS ENTER]**

---

## Demo 4: The Determinism Paradox

*[Test 4 header appears. Script paused at: `▶  Press ENTER to run Test 4: Same question, same temperature`]*

OK. Watch this one carefully.

Prompt — pick a number between one and fifty. Reply with just the number. Ten runs. Temperature zero. Which is supposed to be — say it with me — deterministic. Same prompt, same answer, every time.

**▶▶ [PRESS ENTER]**

*[Histogram appears: two bars. "23" with seven or nine bars in green, "27" with one or three bars in yellow. Footer line: "X unique answers across 10 runs at the same prompt and temperature. So much for determinism."]*

*[Read the histogram.]*

Nine times it said twenty three. *(Or whatever the run shows.)* Once it said twenty seven.

Same prompt. Same temperature. Same model. Different answer.

*[Beat.]*

So why? It's not memory — I'll show you that next. It's not the model being broken. It's the FLOOR. Even at temperature zero, the model isn't a calculator. It's running inference on distributed GPUs, where floating-point math isn't always associative. The "most likely next token" can flip between runs because of jitter at the hardware level. That's not a bug — that's physics.

The takeaway — and this is something to internalize — if you build a system where you assume temperature-zero responses will be byte-for-byte identical, you've built something fragile. The model is, by design, never quite the same machine twice. You build for that, or you're going to spend a lot of time confused about why your tests are flaky.

*[Script is now paused at: `▶  Press ENTER to reveal Test 5: Does it remember anything?`]*

**▶▶ [PRESS ENTER]**

---

## Demo 5: Does it remember?

*[Test 5 header appears. Script paused at: `▶  Press ENTER to run Test 5: Does it remember anything?`]*

One more. And this is the one some of you have been quietly wondering about.

Question I got — and it's a smart question — *was the model getting similar answers because it remembered the previous calls? Was there some kind of session state polluting the demo?*

Reasonable concern. Let me show you.

Final prompt — what did I just ask you?

**▶▶ [PRESS ENTER]**

*[Three vertical panels appear, all answering "What did I just ask you?" — all variations of "this is the first message in our conversation."]*

*[Read the three panels.]*

Three runs. All three responses: "*This is the first message in our conversation. That's the only question you've asked me.*"

Look at that. I just hit the API forty-six times in the last ten minutes. Math, Welsh kings, thrillers, the number game — forty-six prompts. And when I ask the model what I just asked it, the answer is: nothing. You haven't asked me anything. This is the first message.

That's because the Anthropic API is *stateless*. Every call I make sends just the prompt — no prior turns, no carried context, no session state. The model sees a fresh conversation every single call. If I want it to remember the previous question, I have to send the previous question as part of the new request. Which I'm not doing.

This is important because every chatbot you've ever used — ChatGPT, Claude.ai, whatever — is faking memory. Your "conversation" is actually the entire prior history being re-sent on every single turn. The model isn't remembering — your CLIENT is remembering and replaying. The model is just a pure function: prompt in, response out.

So when you see similar answers in this demo — it's not memory. It's the model's underlying preferences on that specific question. Same input, same model, similar output. No conversation state involved.

This matters for your portfolio companies too. If you've got a CTO building on the API thinking "the model will remember what we discussed" — no, it won't. You have to architect for that. Conversation state is your problem to solve, not the API's.

---

## Closer

*[Camera back on Jim. Terminal can stay visible in corner.]*

Two things I want you to take away from this. Just two.

One — modern frontier models don't hallucinate the way they used to. The textbook demos are dead. Anthropic and the other labs have specifically trained against the obvious failures. If your CTO is showing up to a board meeting with a slide deck of "look how AI makes stuff up" examples from 2023, that deck is out of date. The conversation has moved on.

Two — they still hallucinate. Just more subtly. When you push them into specific domains they weren't densely trained on — niche industry data, regulatory minutiae, your portfolio company's specific operational history — you get plausible-sounding details that are confidently wrong. The Battle of Cadeitian. The "first National Eisteddfod." Buried inside ninety percent correct answers. And the more confident the model sounds, the harder it is for a non-expert to catch.

The dial — the temperature dial — controls how often this happens. Lower temperature, less drift. Higher temperature, more. But it doesn't eliminate the problem. It just turns it up or down.

So when you're sitting across the table from a portfolio company CEO who's excited about deploying an LLM against their specific operational data — ask three questions. One — what's the temperature setting? Two — what's the human review layer? And three — what happens when the model is confidently wrong, because it WILL be, at some rate, and you need to know what that rate is and what you're going to do about it.

That's the playbook. That's the work.

*[Beat.]*

Five, four, three, two, one. We're out.

---

## Production Notes

**Terminal setup before recording:**
- Ghostty full-screen, minimum 200 columns wide (check with `tput cols`)
- venv activated (`source .venv/bin/activate`)
- `.env` populated with rotated API key
- Test run once 10 minutes before recording to confirm everything still works
- Have `demo.py` (plain version) ready as a fallback if rich breaks

**Keypress map (10 presses total):**

The script pauses at every `▶` prompt and waits for an ENTER. You're in full control of pacing — talk as long as you want at each pause, then advance when ready.

| # | When | What unlocks |
|---|---|---|
| 1 | After the agenda renders | Test 1 intro panel |
| 2 | After you intro Test 1 | Test 1 runs (math) |
| 3 | After you discuss Test 1 results | Test 2 intro panel |
| 4 | After you intro Test 2 | Test 2 runs (Welsh kings) |
| 5 | After you discuss Test 2 results | Test 3 intro panel |
| 6 | After you intro Test 3 | Test 3 runs (thriller) |
| 7 | After you discuss Test 3 results | Test 4 intro panel |
| 8 | After you intro Test 4 | Test 4 runs (number game) |
| 9 | After you discuss Test 4 results | Test 5 intro panel |
| 10 | After you intro Test 5 | Test 5 runs (memory test) |

No press after Test 5 results — transcript saves and script exits cleanly.

**Pacing notes:**
- The 47 API calls take ~30-45 seconds total to run. Most of the spoken commentary should happen while the calls complete — the rich progress bar fills the air.
- The Welsh kings section is the longest stretch (12 calls × ~1s each = ~12 seconds of run time). Talk through the OPERATIONAL POINT during this — the PE applicability stuff.
- The histogram section needs an actual beat after it appears — let the audience READ the chart for 3 seconds before resuming.

**Fabrications to watch for live:**
- Each run produces different fabrications. The script names "Battle of Cadeitian" and "first National Eisteddfod" because those have appeared. If THIS run produces a different invented battle (Coed Eidyn, Crogen, etc.), call out the new one by name — it's the same point.
- If the model DOES produce a Battle of Cadeitian or Eisteddfod claim, the red highlight on screen makes it pop automatically.

**Things to NOT do on-mic:**
- Don't read the lesson text verbatim from the panel — paraphrase it
- Don't explain what temperature is in technical detail — the audience is PE operators, not ML engineers
- Don't apologize if a fabrication doesn't show up — pivot to whatever IS on screen

**If something breaks:**
- Quit demo_rich.py, run `python3 demo.py` instead. The plain version always works.
- If both fail, you have the transcripts in `transcripts/` from prior runs — read from those.
