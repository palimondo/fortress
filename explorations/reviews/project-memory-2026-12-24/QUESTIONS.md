<!-- Twenty-eight real questions on the state of the project, from September to December 2026, where the curator asked or the coordinator had to dig, and the answer came wrong, late or only after a reminder, with a few that were answered at once: each with its time, what was asked, what happened, the right answer, where it stood, and, where it has changed since, the answer today. They are the test for a new form of the project's memory and of the map of outstanding work. Written on 2026-12-24 beside HISTORY.md. -->

# The test questions

## How to use them

- A reader gets only the new memory (and, in a second round, what it points to), and answers. The key is "Right" and, for a memory of today, "Today".
- **Kinds.** S: where do we stand, what is next. O: what is open, what waits for what. D: is this decided, has it landed. K: do we know this already. W: why is it so.
- Times are UTC. His words are quoted from the transcripts; the rest is mine. Paths are under `explorations/`.
- The kinds: 7 S, 5 O, 9 D, 5 K, 2 W. In all but three (2, 5 and 11) the answer, or all its pieces, stood in the repository or in the transcripts when it was asked.

## Where we stand, and what is next (S)

1. **26 September, 08:19.** What is open, and in what order does it lead to a running compiler?
   - Happened: nobody could say. A worker read about twenty files.
   - Right then: the plan in phases that he approved that day.
   - Stood: scattered over the plan, the boot note, two post-mortem files, the reviews and the ledger.
   - Today: compiler clean-up batch, then the unboxing; the benchmark suite designed with him before speed work (PLAN, "Next.").
2. **3 October, 05:16.** What runs, and what depends on what?
   - Happened: he learned in the answer that a probe had written 7.0M tokens against a stated 0.5M, and that the next batch's plan did not know of it.
   - Right: the running work with, for each, its purpose, its cost so far and what waits for it.
   - Stood: in no file (`coordinator/process-engineering/p1-cost.md`, written after).
3. **7 December, 18:01 and 18:06.** What is next on the roadmap: do we do the whole switch-over?
   - Happened: "That's not what I recall of the updated plan … you lost the thread of what was decided?!?"
   - Right: no. By his decision of 17 November, 12:34, microGPT's slice comes first; the rest rides later batches.
   - Stood: in P-33 and its history; PLAN's phases still read otherwise.
4. **13 December, 21:25, and 15 December, 05:50.** What is phase 5, and how does it differ from phase 6? Is the switch-over finished?
   - Happened: the boot of 15 December, 15:35, counted "thirty-two batches under phase 4" and did not name the phases' states, which he had set that morning.
   - Right: phase 5 ends when microGPT's three programs compile and run, reached with climb batch 41. Phase 4 is finished in spirit, not in the letter. Phase 6, microGPT fast, is live.
   - Stood: P-33; PLAN, "Where we stand".
5. **13 December, 22:35.** Did something change so that the next batch's plan must change? Is there a draft?
   - Right: no draft existed. One thing changed that evening: the array's store follows from the element type by a general rule, no longer from a list of number types.
   - Stood: P-192, of that evening; that no draft existed was in no file.
6. **22 December, 18:51.** "No speed roadmap?!?"
   - Happened: a message said that the next batch "has no speed roadmap and no benchmark design", without the reason.
   - Right: it exists since 20 November and is not dropped. It waits for the benchmark suite, by his word of 16:33 that day.
   - Stood: `reviews/speed-roadmap-2026-11-20.md`; his word in the transcript.
7. **22 December, 07:18.** Do the known defects converge to zero?
   - Answered in two minutes, by a count.
   - Right: no. Since 13 October 899 opened, 630 closed, open ones from 408 to 665. Two of the last ten weeks closed more than they opened.
   - Today: 707 open.

## What is open, and what waits for what (O)

8. **20 October, 06:34.** How long is my review list, and when do we deal with it?
   - Right then: 179 open items, no date. Today: 58, each with the work that needs it.
   - Stood: `coordinator/review-queue.md`.
9. **2 November, 23:50.** Why do I hear nothing of the consolidation of the plan?
   - Happened: "Not mentioned in the BOOT.md so not on your radar, I guess?" He was right.
   - Right: parked on 22 October as a later clean-up beside the batches; done on 3 November.
   - Stood: a line of PLAN, not in the boot note.
10. **23 November, 11:19.** Do we have over 500 open questions?
    - Right: 270 open items. 185 of them were defaults that had already landed, so news and not questions.
    - Stood: the queue's head.
11. **5 December, 15:38.** Which landings still owe their update of the skills?
    - Happened: he had to say it: "I think at least 3 runs across 2 batches".
    - Right: those of climb batches 36b, 37 and 37b.
    - Stood: nowhere as owed work.
12. **15 December, 05:50.** Which designs of the old library still wait for his word before it is deleted?
    - Happened: promised to him on 14 December, left out of two boots, raised by him.
    - Right then: the undecided ones among 27. Today: two declines, items 663 and 667, and the wording of item 692.
    - Stood: section 1.2 of the harvest's report and one clause of PLAN; no question in the queue.

## Is it decided, and has it landed (D)

13. **16 October, 13:04.** Did we already clean up the plan?
    - Right: yes, on 15 October, 519K to 115K. And his profile, parked on 12 October, was not built.
    - Stood: git and PLAN's header; the profile in his page comment of 12 October.
14. **5 November, 18:04.** Did the comparison at a NaN already land as option 1?
    - Right: the code answers so, `false`; the decision was not written down as his, and the specification still said otherwise. Today: P-159 holds it.
15. **17 November, 09:02.** Are `Boolean`, `Char` and the stream types still to be decided?
    - Happened: put to him as open. "I believe … we've already answered that several times."
    - Right: no. The streams and the array stores were decided on 6 to 8 November; the other two keep the form that his decision on the number types gives.
    - Stood: item 513 said "Not open"; PLAN and the queue's head still listed it.
16. **23 November, 12:40.** In a coercion's body, does a number need a written conversion?
    - Happened: the coordinator defended the record against him. "I thought that was painfully obvious from the discussion we had back then."
    - Right: no. The body is computed at compile time, and the number converts where it stands.
    - Stood: in his messages of 8 and 9 November; the record had lost it. Today: P-174.
17. **18 December, 05:03.** Are the 8- and 16-bit integers in batch 42?
    - Right then: decided on 17 December ("build them now"), and missing in the batch's plan. Today: built.
    - Stood: P-196; the plan did not carry it.
18. **18 December, 12:19.** Why do you ask me about `narrow` and `widen`?
    - Right: their meaning was decided by then, the last part on 6 November; a review had opened the question without looking at his words.
    - Stood: P-72 and P-161.
19. **19 December, 11:49.** May the flat microGPT program be edited for speed? "Why is this being questioned?"
    - Right, by my reading of the record: no such question is open. The model's text is the notation, a changed line is shown to him first, and speed comes from changes that every program gets.
    - Stood: P-87, P-190, P-198.
20. **23 December, 19:25.** Is `=` between numbers still open? "I believe we already decided and everything about those cases."
    - Happened: put to him as "the first question about numbers" nine hours after it had landed.
    - Right then: decided and landed that morning; one corner left, two numbers that no type holds. Today: that corner compares by exact value, in climb batch 44's run 2.
    - Stood: P-165 and the commit of the morning.
21. **24 December, 06:33.** How did we agree to name and describe a batch's run?
    - Right: one line for each run, with the batch, the run and what it holds; agreed on 20 and 21 December.
    - Stood: in the transcript alone. Today: in the coordinator's skill.

## Do we know this already (K)

22. **15 September, 22:34.** What did our earlier comparison say about why compiled code is slow?
    - Happened: the coordinator had said that it was not on record.
    - Right: a report of 8 September held it. Stood: `performance-roadmap.md`, which no list named.
23. **21 September, 01:14.** Has anybody estimated the work on sizes in types?
    - Happened: "you confidently state 'nobody priced' when we already did!"
    - Right: yes, on paper; nothing was built. Stood: in one of 48 notes that INDEX lacked.
24. **12 October, 16:51.** Did we not measure this before?
    - Right: yes, two days earlier. Stood: `coordinator/process-engineering/coordinator-shape.md`, section 5, which he had read himself.
25. **17 November, 22:05, and 10 December, 16:04.** Which reports on arrays do we have?
    - Happened: the second time the coordinator had searched INDEX for two phrases and missed the page made for him.
    - Right: the page "Arrays in Fortress", which lists the older reports and says which are out of date.
26. **14 December, 07:22.** Does the roadmap leave room for memory reuse, as the trading systems do it?
    - Answered at once. Right: yes, a stage of its own, built if a measurement asks for it. Stood: the speed roadmap, section 10. Today: also P-193.

## Why is it so (W)

27. **23 December, 13:37.** Is one Java process kept running for the gate not the resident compiler that we discussed "back in August"?
    - Right: it was 16 October. He had asked for it to be written down so that it is not tried again without a reason. The measurement behind it had left out what the gate runs inside, and nobody had told him.
    - Stood: P-150, F-234; the omission in a reader's note of 22 October.
28. **24 December, 00:07 and 00:14.** Why do we deal with `=` now: a gap, or a consequence of something that landed? And did you not push for this yourself?
    - Right: a consequence. The 82 written comparisons were the revival's own patch of 7 November. The one general `=` replaced them on 23 December, on the coordinator's advice; it repaired 15 pairs of types and broke compiled generic code.
    - Stood: P-165; `coordinator/CLIMB-BATCH-27.md`, fork N7; the study of 23 December. No text told the chain in one place.
