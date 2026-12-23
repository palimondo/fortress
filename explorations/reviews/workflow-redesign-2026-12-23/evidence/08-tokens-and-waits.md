<!-- What the climb batches' agents wrote in tokens, how much of it only because a wait outlived the prompt cache, by role, cause and batch, from every transcript of 75 batch runs between 2026-09-18 and 2026-12-23; and, as the one place for the subject, what is known, decided and tried about the prompt cache, with what overtook it and which text is right where two disagree. -->

# Tokens and waits

An agent's context stays ready for five minutes after each request. A request that comes later writes the whole context again. I counted this in every batch run since 18 September.

**The size of it.** The runs wrote 479 million tokens. 91 million of them, about a fifth, were written only because an agent had waited too long. Nearly all of that fell in two periods.

**September.** Up to climb batch 6.5b it was 66 of 146 million. Our own script caused it: its waiting function waited eight minutes. The agents that made the changes ran many programs before and after their change, and waited for them. On 29 September the function was set to four and a half minutes, and the same day those before-and-after runs were dropped. The loss stopped with the next batch.

**Twelve quiet weeks.** From climb batch 7b to 42c it was 3.5 of 291 million.

**The last run of climb batch 42.** 20 of 35 million, nearly all by five skeptics. Each wait was short enough. But three of them sent two or three waits in one message, and those ran one after another, for eight to twelve minutes.

**A correction.** You were told that the fix could not reach those skeptics, because their instructions sit inside the script. That is wrong. The rule "one wait in a message" had been in every agent's instructions since 6 November, with its reason. All five had it from their first minute, and three did not keep it. What could not be changed during the run was another line, which asked them for whole test suites. Those made the waits long.

What had changed is the model, and the program around it with it. Opus 5.5 sent two waits together in 2 of 4,449 messages with a wait. Opus 5.6 did it in 43 of 328. It is a wider habit: Opus 5.6 puts several commands of any kind into 45 of 100 messages that hold one, Opus 5.5 did in 3. With searches that saves turns. With waits it loses the cache.

**This morning.** Climb batch 43 lost nothing until 07:25 UTC. Then its review, which had the rule in both its texts, sent several waits together twice. Each time it wrote 685,000 tokens again. At 07:46 the coordinator changed the waiting function itself, so that it refuses a second wait. The review met the refusal once and waited singly until its end. So a sentence did not hold this model, and a refusal by the function did, in the one case that we have.

**What a new design must know:**

- **Waiting is cheap while the context stays ready.** An hour in steps of four minutes writes about 12,000 tokens. Losing a skeptic's context once writes about 420,000.
- **A second agent is not cheap.** It writes 100,000 to 200,000 tokens of reading before its own first step.
- **It matters who waits.** The gate's agent waits with 136,000 tokens of context, the review with 450,000 and today with 690,000. The review's last wait is for the end of the gate's step 7. That step runs the interpreter's tests on the compiled path. In the last two runs the review waited 79 and 86 minutes for it.
- **A slow machine does not lengthen a limited wait**, it only adds steps. It does lengthen the programs that an agent runs and watches directly.
- **Thinking and writing count too.** An answer of about 35,000 tokens takes the model five minutes. In the landing of the record this caused 36 of the 38 losses, 4.6 million tokens.

**The main session** keeps its context for an hour. Runs made it lose that three times, 1.3 million tokens, none since October. While no batch ran, it lost it 128 times, 54 million.

---

# Part 1. The count

**Words.** *Written*: input tokens plus tokens written to the cache, once for each request, as `spend.py` counts them. *Lapse*: a request that comes after the cache has expired. *Again*: the part of a lapse's writes that the cache had held; the new text of that request is not in it. *Context*: all that a request sends. *Poll*: a wait of under five minutes that stands alone in its message. K and M are thousands and millions of tokens. Times are UTC.

**What was read.** 75 batch runs of 70 climb batches, from the repair batch (2026-09-18) to climb batch 43, 1,252 agents; and beside them the 38 runs that landed the record, 804 agents. Climb batch 43 was read again after its landing (`c6a052e766`, 12-23 09:46); it lost nothing more after 07:46. `tokens.tsv` has a line for each agent.

**What is lost.** Nothing is estimated for these.

- Climb batch 42d's journal names three agents as started, and climb batch 27's names one skeptic (`rung-seqv-meaning`), of which no transcript is left.
- Twenty agents, 19 in climb batch 7b and one in 27, have a transcript with no answer in it.
- The eight-rung climb of 09-17, before the first batch, is lost with its container.

**It agrees with the counts before it.** The run totals are those of `batch-costs-14-18.md`, `labor.md` and the reviews to the last digit given (42d 35.26M, 8 7.72M, 14 4.82M). The post-mortem of 09-29 counted 146.0M written and 65.5M after a gap of five minutes; here it is 146.1M and 65.8M for the same 19 runs. Climb batch 42d: 42 lapses and 20.09M in the review; here the same 42, 20.09M written, 20.00M of it again. Where I differ is in Part 2, "Where texts disagree".

## 1. The test for a lapse, and the total

**The test.** For two requests of one agent in a row, let P be the first one's context. The second should read P from the cache. It is a lapse if all three hold:

- it does not read more than 5K of P;
- it was sent 300 s or more after the first was sent;
- its own context is not smaller than P. If it is smaller by more than 5K, the conversation was replaced by a summary: a compaction, not a lapse.

**The clock runs from sending to sending.** "Sent" is the time of the last tool result before the request. Measured so, the edge is sharp over 156,000 pairs of requests: the longest gap that kept the cache is 313 s, the shortest that lost it 312 s. No pair under 300 s lost it, but for one answer that a safety check had stopped (`life.txt`). Measured from answer to answer, as the reviews did, gaps of up to 546 s seem to keep it and one of 235 s seems to lose it, because the model's own time falls on the wrong side.

**A restart is not a lapse.** A restarted agent is a new agent with a new transcript. I found no agent that went on in its old transcript after a stop. 70 second and third launches of one role on one rung wrote 22.1M, 345K each in the middle; part of that is the work that was left, so it is no pure loss.

**Sixteen cases by hand.** Seconds from sending to sending; P, read and written in K.

| Case | s | P | read | written | verdict |
|---|---|---|---|---|---|
| repair batch, rung R1, 09-19 00:14 | 545 | 266 | 0 | 267 | lapse |
| 7, rung A, 09-27 21:29 | 618 | 584 | 35 | 551 | lapse; the shared start was still there |
| N, rung I, 09-29 00:12 | 405 | 583 | 0 | 583 | lapse |
| 6.5b, rung V, 09-29 11:24 | 560 | 496 | 35 | 463 | lapse |
| 8, rung M, 10-02 15:41 | 325 | 496 | 35 | 464 | lapse; 289 s from answer to answer |
| 13, rung V, 10-09 17:20 | 606 | 343 | 37 | 309 | lapse |
| 42b, rung G, 12-19 08:16 | 386 | 337 | 56 | 298 | lapse; 235 s from answer to answer |
| 42d, skeptic C6, 12-22 14:08 | 712 | 566 | 56 | 512 | lapse |
| 42d, skeptic A3, 12-22 16:01 | 661 | 527 | 0 | 528 | lapse; no other skeptic had run for five minutes |
| 43, review, 12-23 07:33 | 487 | 684 | 0 | 685 | lapse |
| 43, review, 12-23 07:45 | 730 | 685 | 0 | 687 | lapse |
| 40b, rung W2, 12-11 01:55 | 279 | 477 | 477 | 4 | kept |
| 7, rung H, 09-27 23:15 | 141 | 782 | 35 | 18 | compaction |
| 42d, gather, 12-22 16:45 | 159 | 777 | 55 | 46 | compaction |
| 42d's landing, sort, 12-22 19:35 | 195 | 777 | 54 | 56 | compaction |
| 9, repair W, 10-03 01:46 | 4 | 340 | 331 | 9 | answer stopped by a safety check |

**The total.** Batch runs: 479.04M written, 90.64M of it again, 19 %, in 243 lapses. The landings of the record: 123.75M, 4.69M, 38 lapses.

## 2. By role

| Role | agents | written M | again M | share | lapses | context at a lapse, K: middle, largest |
|---|---|---|---|---|---|---|
| rung worker | 355 | 197.5 | 55.8 | 28 % | 131 | 423, 774 |
| skeptic | 358 | 137.7 | 23.0 | 17 % | 54 | 529, 598 |
| review | 86 | 40.4 | 6.2 | 15 % | 16 | 363, 685 |
| gate | 99 | 15.3 | 2.7 | 18 % | 31 | 85, 151 |
| repair | 66 | 18.8 | 1.5 | 8 % | 5 | 395, 444 |
| judge | 105 | 20.3 | 0.7 | 4 % | 4 | 148, 353 |
| gather | 76 | 36.2 | 0.7 | 2 % | 2 | 354, 354 |
| commit stage | 70 | 9.9 | 0 | 0 | 0 | |
| other (disk check, cold read, resume) | 37 | 2.9 | 0 | 0 | 0 | |

The sums hide a change of place. To 6.5b the rung workers lost most: 53.3M of their 75.6M. In 42d it was the skeptics: 19.7M of 24.5M. In 43 it is the review: 1.37M of 2.08M. `tables.txt` has each role in each period.

**The main session** (`main-lapses.tsv`). It wrote 160.0M from 09-08 to today.

- With a batch's agents at work it lost its cache three times, 1.26M: climb batch 2 (09-20 10:08, after 76 minutes), 7b (09-30 04:07, 135 minutes, the usage limit) and 12 (10-09 13:23, 62 minutes).
- With none at work it lost it 128 times, 54.12M, a third of all that it wrote. The gaps there are the pauses between messages. They are outside this question.

## 3. What the agents waited for

**By form.** The span from one sending to the next is the model's own time and the time of the calls.

| Form | to 6.5b | 7b to 42c | 42d | 43 |
|---|---|---|---|---|
| one wait past the limit of the cache | 176, 63.4M | 2, 0.7M | 1, 0.5M | |
| one program in the foreground past it | 6, 1.4M | 5, 1.2M | 1, 0.3M | |
| several calls in one message, none past it alone | | 1, 0.1M | 40, 19.1M | 2, 1.4M |
| the model's own time | 4, 0.9M | | | |
| a wait under it, and the model's time on top | | 4, 1.5M | | |
| a call that hung for 30 minutes | 1, 0.1M | | | |

**Past the limit that their brief set?** Mostly not, in September. From 2 to 6.5b the brief's own function waited 480 s by default. Of the 171 long waits there, 67 kept to that (21.3M), 73 were set longer by the agent, up to 600 s (28.9M), and 31 used a loop of their own (12.5M). In 42d each wait was inside the 240 s; the message was not.

**The programs that cost most** (`causes.tsv`):

- Programs run before and after a change, their outputs compared: 34.7M to 6.5b, in 89 lapses, by rung workers above all. The post-mortem took these passes out of the rungs on 09-29.
- Whole suites (`testFast`, `testSystem`, `testQuick`, `testOneLibrary`, `testSpecData`): 14.2M in 42d, in 29 lapses, all by skeptics; 4.0M to 6.5b, mostly by the gate. Since `b00817dca2` (12-22 13:56) only the gate runs them.
- The checker count and the distance stage: 10.1M to 6.5b.
- microGPT under walk: 6.1M to 6.5b.
- The review waiting for a table of the gate: 4.5M to 6.5b, 13 lapses, a wait that only the order of the stages made. In 43 it is the review again, waiting for the gate's step 7: 1.37M.
- The ladder of compiled programs: 3.5M to 6.5b.

**In the landings** 36 of 38 lapses were the model's own answer: a reader or writer that thought and wrote for 313 to 584 s in one go. The model writes about 126 tokens a second (110 to 149 for four answers in five). The shortest such answers had 31K to 36K tokens.

**No lapse came from a restart.**

## 4. The curve over the batches

Again, as a share of what the run wrote; the runs of one batch taken together:

- repair 21 %, 1 7 %, 2 11 %, 3 15 %, 3.5 18 %, 4 36 %, 5 44 %, 6 34 %, 6b 57 %, 7 75 %, 7R 57 %, 7C 32 %, 6.5 12 %, N 48 %, 6.5b 65 %.
- 7b none. 8 6 %, 13 4 %, 25 18 %, 26 4 %, 28 3 %, 31 3 %, 35b 10 %, 36b 5 %, 40 6 %, 42b 3 %; the other 42 batches to 42c none.
- 42d 57 %. 43 19 %, all of it between 07:33 and 07:46 on 12-23.

**What changed at each turn, and how long each guard held:**

1. **09-19, `a0fcf0a966`: the cause, not a guard.** The script got a function that waits 480 s, "so that one wait_for call stays inside the tool's 10-minute ceiling". The rise from climb batch 4 on came with the passes of 40 minutes and more.
2. **09-29 22:12, `3a4aabdd3b`: 270 s by default, with the reason.** The first run after it, 7b, had no lapse in 52 polls. The same commit took the before-and-after runs out of the rungs, so the fall has two causes; that long waits went on and lost nothing shows the first. It held for three days: in 8 a rung worker passed 280 s.
3. **10-02 21:36, `fe8d8e5404`: the function cuts a larger number to 270.** No wait by the function has passed its limit by more than a few seconds since. It left little room: 16 alone had 51 gaps of 270 to 300 s. In 25 one wait of 271 s and 47 s of thinking made 318 s. The two other lapses of 25 were a loop of the agent's own, of 600 s twice.
4. **11-03, `59cc138815`, `888712bb61`: 240 s, and the gather told to use the function.** Gaps of over 270 s fell from up to 51 a run to three at most. It leaked twice where the model took 77 s and 156 s beside the wait (40, 42b).
5. **11-06, `7e774ce223`: "Send each wait_for call alone in its message", in every brief.** Untested for six weeks: Opus 5.5 sent 1.03 calls a message before it and after it. In 42d, the first run with Opus 5.6, four of the eleven skeptics broke it.
6. **11-29, `20b6332e9b`: an agent's own programs under a limit of 120 s.** No program in the foreground caused a lapse from 37 to 42c.
7. **12-22 13:46, `e126371c8c`: the same rule in the skill, and that it holds even where the agent is told to send independent calls together.** Of the ten agents of 42d that started after it, one broke it (A3, 0.5M). Three of those that were running went on: C6 in nine more messages, W4 in one, and D4, which read the new text at 13:48 and still sent two waits together at 13:56. In 43 one of sixteen broke it, the review.
8. **12-23 07:46, the coordinator, in the review's own copy of the function: a second wait that starts within 2 s of another returns at once and says why.** It has met one agent once, and worked. It could reach a running agent because that agent read the function from a file at each call. Most agents paste its text.

**What did not move the curve.**

- *The number of agents at once.* It was two from September to 42c, through the worst batches and the quiet ones. In 42d eight rung workers at once had one lapse. In 43, with four lanes, no rung worker or skeptic had any.
- *The model, before 5.6.* Opus 5.5 did the worst batches (3 to 6.5b) and the quiet ones. Fable 5.2 did 30 to 32 with one lapse.

**The model or the program around it?** Both changed on 12-22, so I cannot part them for certain. Opus went from 1.03 to 1.6 calls a message. Sonnet had 1.04 to 1.15 before and has 1.14 to 1.19 under the new program. That speaks for the model. The coordinator counted it over all workers from 12-17 to 12-23 08:15 (`08/versions.py`), as the share of the messages with a tool call that hold two or more: Opus 5.5 3.0 % of 18,051 (program 2.1.353); Opus 5.6 45.3 % of 3,966 (2.1.355) and 46.6 % of 2,180 (2.1.357); Sonnet 5.5 10.4 % of 280, Sonnet 5.6 26.3 % of 133 and 11.7 % of 495. No model ran on both the old and the new program but Haiku 5.5, with three messages. In 42d and 43, 13 of the 32 workers on Opus 5.6 sent two or more waits together, 60 times by its count (`08/stacked.py`); C6, D4 and W4 made 41 of them.

**The two ends.** 42d without its lapses wrote 15.3M, near 42c's 13.8M. 43 without its two wrote 5.8M for six rungs.

## 5. What follows for a design, as findings

**What a role's context weighs when it waits 100 s or more** (climb batches 41 to 43, `waits.txt`; middle and largest, K): gather 591 and 761; skeptic 476 and 598; review 449 and 693; rung worker 422 and 683; commit stage 149 and 186; gate 136 and 166. At about 780K the program replaces the conversation by a summary. That wrote only 18K to 56K, six times, but the agent goes on without what it had read.

**An hour's step costs, for the agent that waits:**

- *Kept in steps:* 15 polls. One writes 556 tokens in the middle and 807 on average, so 8K to 12K an hour. All 3,783 polls of all batches together wrote 3.3M, 0.7 % of everything. Each also reads the whole context, which his plan counts as almost free.
- *Lost once:* the context, less the 55K of system prompt and tools if an agent of the same role is active. About 420K for a skeptic, 450K to 690K for a review, 136K for a gate. That is what 35 to 60 hours of polls write for the large ones, 11 for the gate.
- *Never only once:* a shell call ends at 600 s, so an hour watched in the longest calls costs six losses.

**A second agent that reads the same again:**

- Its first request writes 28K if an agent of the same role in the run sent a request in the last five minutes, else 73K. 557 of 581 starts of the first kind read the shared 53K; 568 of 570 starts beside agents of other roles only read nothing (`starts.txt`). So the first agent of each role always pays. The gather, the review, the gate and the commit stage always do.
- Until its first own step (a build, a run, an edit) it has written, in the middle: rung worker 53K, gate 102K, commit stage 112K, skeptic 147K, gather 148K, review 194K, judge 195K.
- Whole second agents, their own work included: a second gate 117K to 132K (24 agents), a second skeptic 257K (26), a second review 344K (12).
- So an agent that waits an hour with its cache kept writes a tenth or less of what a second one does. An agent that will lose its cache is dearer than a fresh one from about 200K of context on.

**Load.**

- A wait with a limit does not stretch: 770 waits that ran to a limit of 200 to 240 s passed it by 6 s at most, also at a load average of 21 on four processors.
- A slowed step takes more polls. Under eight agents one checker count took 540 s in place of 190 (`parallel-lanes-2026-12-22.md`), so three polls and not one. With a model that puts polls together, each poll more is a chance for a lapse.
- Programs in the foreground do stretch. 42d had 90 of 120 s or more, 13 of 240 s or more and 6 of 300 s or more. From 37 to 42c no batch had more than one of 240 s. Six of 42d's lapses, 2.1M of its 20.0M, came from messages with such programs. Whether they would have fitted without the load, the transcripts do not say.

**How much room 240 s leaves.** 72 s, for the model's answer before the wait and the start of the next request. The middle poll uses 5 s of it, 99 in 100 use under 35 s, and 10 of 3,783 used more than 72 s. The danger is a wait in the same message as a long text just written.

**Which roles could wait with a small context.**

- The gate does it today, with 136K. So does the commit stage.
- The review does not have to be the one that waits for step 7. Its brief gives it one task there: read the batch's own programs that failed, and route them. In 42c it waited 79 of its 105 minutes with 490K to 510K, in 42d 86 of 106 (with 139K to 168K, since a summary had just replaced 780K), in 43 33 of 53 with 690K, before the gate's step 7 ran a second time. From 36b to 42b it was 4 to 50 minutes; step 7 has grown.
- The skeptics' long waits of 42d were for whole suites that no skeptic runs any more.
- A rung worker waits for its own builds and tests with 422K. No other agent has what it needs to read their results.

**An agent of another kind keeps its cache an hour.** 122 sessions started from the shell (`claude -p` and the like) wrote 31.1M, all of it for an hour. Of their 82 gaps of 5 to 58 minutes none lost the cache; all 5 over 62 minutes did (`headless.txt`). No batch role runs so.

---

# Part 2. What is known about the prompt cache, once

Each point was checked at its source, or by the count above. A line marked (record) rests on the note that it names. The scout's list of places is `08/existing-evidence.md`.

## How it works

- **Life.** Five minutes for every agent of a run, an hour for the main session, by the labels of the API's own usage records: no agent of any run wrote a token for an hour, in 158,000 requests. In practice 312 s, from sending to sending.
- **Renewal.** Each request that reads it renews it. While a tool runs nothing does. The calls of one message are answered together, so only the request after the last one renews.
- **Several waits in one message** ran one after another in 39 of 44 messages, and at the same time in five. I do not know what decides it. Nobody should count on the second.
- **Across agents** the system prompt and the tools are shared, about 53K, but only within one role. A shared opening of the brief is not (probe of 09-18, `batched-climb-plan.md`, section 8): it buys nothing unless the whole first message is the same.
- **Project agent types.** A type's system prompt is read from the cache by later agents of the type: 17K read (record, `process-engineering/README.md`). A type is found only after a restart of the process.
- **A fork** of the main session reads the whole of its context from the hour's cache at its first request (335K to 552K in five that I read). What it writes after that lives five minutes.
- **A switch.** Subagents can be given the hour, by the setting `subagentPromptCacheTtl` (record, `coordinator-fork-join-2026-12-19.md:34`). It is set nowhere here. The curator ruled it out (below).
- **What counts.** Reads are almost free on his plan; a cost counts tokens written. By price a write for an hour is dearer than one for five minutes. Whether his plan weighs that is on record nowhere.

## The rules in force, and why

- **An agent's wait is under 240 s.** Reason: 72 s must be left for the model. Home: `fortress-repo`'s `session.md`; the function cuts a larger number.
- **A wait is the only call of its message.** Reason: calls run one after another. Homes: `session.md`, the head of every brief in the batch script, the coordinator's `delegating.md`.
- **A long command runs detached and is polled; an agent's own program runs under a limit of 120 s.** Reason: a call in the foreground is a wait without a limit. Homes: `session.md`; the head of the briefs.
- **In a batch only the gate runs whole suites.** Reason: the same tests on the same code twice; it also removed 42d's dearest waits.
- **The main session waits under an hour, with check-ins 45 minutes apart.** Reason: its cache lives an hour. It has held in every run since climb batch 13.
- **A follow-up goes to the worker that has already read the material**, within its cache's life; a worker that waits on the curator runs as a session from the shell (`delegating.md:83`).
- **Each role's brief holds only what the role needs.** Reason: a shared opening saves nothing.

## What the curator decided and asked

- 09-26 01:35: check-ins 45 minutes apart, since "the point of them is to keep KV cache hot".
- 09-30 07:11: "Token counts, always report only writes. Cached reads are de-facto free vis-a-vis writes."
- 11-05 17:30, on a wait that measures itself and on an hour's cache for agents: "let's stay with the 240 seconds. The background worker has a different cost for writes. Each session that takes the 1 hour time to live costs more to write than the 5 minute session. Let's not overcomplicate things." No skill and no decision list holds this ruling; it stood only in a held list since cut (`f32336cb54:explorations/coordinator/HELD.md`).
- The same day he asked, of 270 against 240: "What if the thinking is longer?" The count answers it: it was, in 10 of 3,783 polls, and it cost two lapses since, 0.65M.
- 12-22 13:51: "I'm really concerned by the high token spend on cold cache waiting. Like those turns were supposed to end within 5 minutes."
- 12-22 13:59: "can't we get this flexibility back to alter the prompts used for workers while the longer run is in progress, like now?"

## What was tried, and what came of it

- **One opening for all briefs, to share it (to 10-08).** Bought nothing; dropped.
- **Shorter waits.** Worked at once on 09-29. Every later loss came in a form outside the function: an own loop, a foreground program, thinking on top, several calls in a message.
- **Long runs taken out of the roles with a large context (09-29, 12-22).** The before-and-after runs had cost 34.7M, 42d's suites 14.2M; neither has come back.
- **A small agent that waits.** In use as the gate, and in the record's landing, whose drivers poll. "A worker with a large context does not wait on a long run" was proposed on 09-29 and is no rule anywhere.
- **A sentence in the brief.** Enough for Opus 5.5, not for Opus 5.6.
- **A refusal in the function.** One case, today.
- **A wait that measures itself; an hour's cache for agents.** Ruled out on 11-05, when no run since 7b had lost more than 1.07M. By today's figures the hour's cache would still cost more by price, if an hour's write is 60 % dearer, as the coordinator told him that day (record): since 7b the runs wrote 332M, and only 24.8M of it was lost to waits.
- **An agent type for each role.** Not built. `starts.txt` bounds the gain from sharing one start among all roles: about eight cold starts a batch at 53K, so 0.4M a batch.
- **An agent that only keeps the cache warm.** Never tried.
- **A fresh agent in place of a large one resumed after a pause.** Proposed after climb batch 26, whose preparation wrote 1.42M so (record, `batch-26-review.md:434`). Not in a skill.
- **The roles' texts in files outside the script.** Asked for on 12-22, planned, not built. It lets an agent that *starts* later have a corrected text. By the transcripts it would not have saved 42d: the text was there. A file that is *run* at each call, as the review's waiting function today, does reach an agent at work.

## Where texts disagree

1. **Could the fix reach 42d's skeptics?** The coordinator's statement of 12-23 is wrong. The transcripts show the sentence "Send each wait_for call alone in its message, with no other call beside it", with the reason and the price, in the first message of all eleven skeptics. Four of them (C6, D4, W4, A3) sent two or more long waits together, in 40 messages. The skill said only "each time in a new Bash call" until 13:46. So a sentence in a brief is not enough for this model. What could not reach them is the second fix of that day: their briefs asked for whole suites after a fix (`e95e207f4e`, script line 1381), and the script lost that line only after the run (`0e0d126e3e`, 19:12). The reviews and the study's report that date the rule by `e126371c8c`, or say that the rule did not name this form, are wrong too (`batch-42d-review.md:111`; `REPORT.md`, 47; `evidence/04-what-went-wrong.md:271`).
2. **Is it five minutes?** Yes, 312 s, on the right clock. The gap of 362 s in climb batch 10 (rung G) runs from the first line of one answer to the last line of the next, which took 109 s to write; from sending to sending it is 255 s. The kept gaps of 282 to 319 s in 25 are 271 to 291 s, and those of 292 and 297 s in 8 are 285 and 289 s. The "284 s" that lost it in 25 is 318 s. The skill's sentence speaks of the wait only and does not say that the model's own time counts.
3. **How to count one.** `batch-measures.py` measures from answer to answer and asks for 300 s. So it misses three lapses among those named here: 8's rung M (289 s), 25's rung U (284 s) and 42b's rung G (235 s). The notes of October with "4K" in climb batches 10 to 12 count writes above the new text with no test of time; the transcripts show no lapse there. Reading P back, or not, is the right test.
4. **One lapse of climb batch 8: 461K, 464K or 466K?** The request wrote 464.5K; 460.6K of that had been in the cache. So 461K and 464K are both right, for two questions. No single request gives 466K; it is a column's sum by a third method.
5. **Can a subagent have the hour?** By the record yes, with the setting. No transcript here shows it, since it was never set.
6. **A fork's cache.** Both are half right: its first request reads the hour's cache and writes for an hour, all later ones for five minutes.
7. **What an agent type would save.** The estimates run from "small" to 0.91M a batch. The transcripts bound the shared start alone at about 0.4M a batch. They do not settle what more text in a type would save. The note that two agents must *start* within five minutes of each other is wrong: it is enough that one of the role is at work.
8. **Are reads free?** The transcripts show counts, not what the plan charges. Not settled.
9. **Go on with a finished worker, or start a fresh one?** Inside the cache's life, go on. After it, going on costs the whole context, and a fresh one 100K to 200K before its own work. So the edge is near 200K, below the 300K and 400K that the texts name.
10. **Old pointers.** The script's head and `batch-measures.py` cite two entries, on two agents at once and on check-ins, that left the lists on 10-13. No matter for the transcripts.
11. **The study's list of batches that paid**, `evidence/04/waits-past-the-prompt-cache.md`, has nine, from 8 on. It lacks the 15 before 09-29, which paid two thirds of everything, and 40, 42b and 43. Its first guard is of 10-02; the first was `3a4aabdd3b` of 09-29.

## What the transcripts do not settle

- Whether the model or its program made 42d's messages longer (section 4).
- Whether his plan weighs a write for an hour more than one for five minutes.
- Whether 42d's stretched programs would have fitted on a quiet machine.
- What decides whether two waits of one message run together.
- Whether a refusal by the function holds in general: one agent, one time.

---

# How to add the next batch

The scripts and tables are in `08/`. A name of a table or script without a folder, above, is there. Run `evidence/05/run-all.sh` first, so that its `batches.tsv` names the run, or add a line to `runs-added.tsv`. Then `08/run-all.sh`; it reads only runs that it has not read. To read a run again, name it: `08/run-all.sh wf_e7c5453b-f43`. It keeps the parsed transcripts, 60 MB, in the folder that `$WORK` names, else in `08/work/`: never commit that.

| file | what it holds or does |
|---|---|
| `common.py`, `parse.py`, `main-parse.py` | read the transcripts into `work/`, 46 MB, not for git |
| `lapses.py`, `lapses.tsv` | the test; each lapse, compaction and early loss |
| `calibrate.py`, `life.txt` | kept and lost by the seconds between two requests |
| `causes.py`, `causes.tsv` | what each lapse waited for, with the command |
| `tokens.py`, `tokens.tsv` | a line for each agent |
| `tables.py`, `tables.txt` | by role and period, by batch, by cause |
| `waits.py`, `waits.txt` | contexts at waits, polls, load, the first own step, the review's waits for step 7 |
| `beside.py`, `beside.txt` | whether a wait stands alone in its message, by model and batch |
| `starts.py`, `starts.txt` | what a first request writes, and who shares |
| `headless.py`, `headless.txt` | sessions started from the shell |
| `main-lapses.py`, `main-lapses.tsv`, `main-sums.txt` | the coordinating session |

The words that sort a command into a program, in `causes.py`, are my reading of log names. A new name falls under "another command" and needs a line there.
