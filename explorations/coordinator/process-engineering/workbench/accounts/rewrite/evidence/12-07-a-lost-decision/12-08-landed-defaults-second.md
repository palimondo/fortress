# Review-queue items 636 to 638 and the review queue, 8 December 2026

## The days, before the account was opened

**What brought it up.** Climb batch 38b landed in the night. Its landing message (`b2b2d457-3a40`, 04:54 UTC) said that three decisions "are yours and went into the review queue with defaults as landed", and gave each as a bare question: 636 (R-770, a component method without a body against an api method that is not `abstract`), 637 (R-1151, `g: RR64[3] = [0 1 3]`), 638 (R-1296, an untyped `if` ending in `4` and `5.5`). At 06:44 the curator wrote: "Let's compact and then review landed defaults 636-638, one-by-one, while run 3 is climbing" (`ff03a45f-30d8`).

**How the thread was lost.** The coordinator turned this into open asks while writing the boot note, before the compaction (`c6d69a9f90`): "Run the ask's probes and archaeology first". It also read "one-by-one" as his choice of form, and he refused that: "I suggested nothing, you ask in best form" (`36d3561b-6fa1`). The new form was 636 alone, then 637 and 638 as one ask (`a3074c93-ec33`). After the boot the session followed its note and started two archaeologies and a probe, at about 2.2M tokens estimated (`70ce46d7-6c14`). At 07:02, in a message that a worker's report had set off, it told him that 638 needs no ask because his numerals decision (P-173) and `inference.tex:369-371` settle it, and that 637 goes alone (`1d9b3fc6-0161`). He did not answer that part.

At 07:08 he corrected the frame: "Not reviewing these as open decisions before next climb, but learning of what landed ... why do I have to hold your hand" (`941314d9-8639`). The coordinator stopped the probe, corrected the note (`f10c8d2222`), and gave 636 as something decided: a primer with an example, what landed, why, what it means in the tree, "It stands unless you reverse it" (`cb636d1e-f498`). He answered "next, 637".

**A second confusion.** 637 was given alone (`da61a3ad-de28`). He asked where 638 was, since the pair had been announced. The coordinator said "I told you then"; he asked "Where exactly?!?" (`a763085d-8742`), and then whether the change of frame changes nothing about how to present (`a508e637-5730`). Only then came both together under their one rule (`7304f933-233c`).

**The answer.** 637: "Of course ... the type of the numerals is RR64. There is no rational reading that would say otherwise" (`8fbf52db-7adc`). The coordinator had told him "no text settles it", which was the rung's reason, repeated unchecked (`e95b41cd-7882`). 638 was settled already, with walk wrong. 636 stands, by the team's 2012 code. P-173 and the rows were changed at once (`ffa439fb41`, `7514cd1961`), after he had also asked "Why wait?" (`375c2b82-2b59`).

**Why nobody had seen it.** The P-173 entry had never held the specification's condition "and no expected type" (`29338b62-9f5d`, `3219f792-a198`). The 36b review filed R-1151 as his question; batch 38's plan made it fork T1; the Fable check widened it and wrote "it decides nothing"; rung, skeptic and post-batch review carried it on; the coordinator approved it. He called it a "failure to apply correct judgement" (`99c629b7-085e`), and asked why the coordinator apologizes for the planner's and reviewers' work (`3d5c1f04-6c5f`). The finding: every role checks the record for accuracy, and none asks whether a named open question is really open (`0ea5d32f-8672`). He called the related wording, that agents read "where the record does not settle" literally, "good framing" and wanted it on the held list (`de4863eb-c632`).

**What grew out of it.**
- His standing go covers obvious errors that a landing's review finds; they go into the next batch (`3259407e-b79d`; P-180, `5fd44d1779`).
- An audit of numerals ran 215 cases: walk wrong in 44, the checker in 45, 12 more wrong in compiled runs, 32 without a row. Three rungs in batch 39 replaced one (`725217b4-c337`).
- "Seems like me neglecting the review queue has a serious cost" (`b02dc210-c248`). The coordinator answered that the cost lies in what enters the queue, and proposed a triage (`1657e14b-b0c5`); he said yes. Three Sonnet scouts and an Opus judge took 102 items: 33 wrong defaults to fix, 41 settled and landed right (636 among them), 3 stale, 14 asks, 11 real forks (`20e19bce-dd91`). It was applied at 09:44 (`a24c0dc628`); with 635 answered, 24 stayed (`de19d086-e270`).
- The review of batch 38c found that all five items that runs 2 and 3 had sent to him fail the test "do two defensible answers remain?". That test went into every batch brief and the planner's manual (`1edad3218a`; `e60fda77-acb3`, `262053c2-82bc`). The same wording in the coordinator skill was left for his yes; I found no landing of it that day.
- In the afternoon a sweep found 63 sentences in FACTS and the ledger that word a choice as his: 44 settled, 13 minor, 6 really open and all in the queue already (`5f451731-0f8c`).
- Of the queue itself he then took 635 (a long talk on transactions, answered) and 634 (he did not accept option 2: "I don't know what I'm doing here", `16de0edd-ab06`; put off until phase 5). At 13:03 the coordinator advised leaving the rest until batch 39 runs (`d549c167-55fa`). Batch 39 fixed R-1151, R-1295, R-1296 and R-770.

**What I would tell a colleague.** "Review landed defaults" means: teach him what is now in the tree and why, and he reverses it if he wants. Before anything is called his question, look whether the sources and plain sense leave two answers. Write his order into the boot note in his words, without adding a procedure to it. When the frame changes, tell everything again in the new frame, and don't point back to a message from the old one.

## The account held against the days

I checked its figures against the worker list, the review of batch 38c, the triage and the commits. Nearly all of them hold: 1.1M tokens for the three first workers (561K, 330K, 197K), 0.8M for the triage, four and 22 minutes, 16 items settled that the scouts had left open or unsure, 40 entries and 30 rows rewritten, 102 items down to 24. All its message IDs and commits exist. The order of events is right.

**What it lacks, the weightiest first.**

1. **Whether the new test worked.** The account ends with "nothing had shown yet whether it holds back what is no question". That was true at midnight, and the answer came a few hours later. The review of batch 39's first run (`explorations/reviews/batch-39-review.md:122`, `:270`, commit `7e6b5c1ac5`, 9 December 05:58) says that the test sorted 36 of 37 items rightly, and that the one item sent to the curator, 648, was again no real fork. A reader who has to decide whether to trust this test needs that sentence. One line that names its later date would do. In the same way, "their repair was planned for climb batch 39" leaves open that all of it was built (R-1151, R-1295, R-1296 and R-770 are FIXED).
2. **The first cause of the wrong frame.** The account begins the error at the boot note. But the landing message already gave the three as bare questions, under the words "Three are yours and went into the review queue with defaults as landed" (`b2b2d457-3a40`), and never said what had been built. The account's own "matter" words them as questions too, without saying that the message did so. The skill's rule "Landed, then asked" (`SKILL.md:108` at `1edad3218a`) sends every such default to the queue as a question. So the next landing message can start the same confusion, and the account does not point at the place where it could be stopped.
3. **What the curator felt, and one thing that they said about roles.** The account says that the curator "put the main error right". The words were "do I have to hold your hand to do the right thing here? WTF?", later "Another WTF moment" and "Do you understand why am I pissed?". It also leaves out the question why the coordinator apologizes for the work of the planner and the reviewers (`3d5c1f04-6c5f`), and the answer that the coordinator is the last check before the curator (`0ea5d32f-8672`). Somebody who was there remembers this first. Somebody who was not there reads of a smooth correction and does not learn how much it cost in trust.
4. **"Why wait?"** The coordinator had said that it would record 638 after run 3 lands, although the tree is free until the gather starts (`375c2b82-2b59`), and it held back commits again after the landing (`9d987a4c-c760`). This is small, but it happened twice in one morning.

**What it has that is not of these days' matter.** The paragraph on the running batch in the boot summary is about another point of the same hour. It shows the same habit, a rule followed by its letter, but the account does not say so, and a reader wonders why it is there. One sentence would tie it in, or it can go.

**What it has wrong.** Two small things.
- "The review put the tokens spent that morning on points wrongly carried as the curator's at 2.47M, the triage included." The sum also holds the audit of numerals, 575K (`batch-38c-review.md:224`), which found some 90 wrong cases and was no waste. The review's own wording invites the mistake, but the account should name the audit.
- "gave a standing order": the curator said that this "is on my standing go", so they reminded the coordinator of a permission that existed. P-180 was then made explicit. A reader could think that a new permission was given that day.

**What it has better than my page.**
- The triage as a method: how the scouts' lines looked, what the judge was told, that the verdicts were leads, that all judged by reading and no program was run, with time and cost. Somebody who has to sort a queue again can copy it.
- That the coordinator quoted the curator's words at the head of the note and then followed its own list below them. My page says only that the note was wrong.
- The difference between a settled answer and a repair that can be built, shown by the `atomic` case.
- That "a landed default is told as something built" stood in the boot note and in no skill. I had not looked, and I found nothing in the skill that contradicts it.
- The explanation why the Fable check missed the case: it looked for questions that the plan did not name, and this one was named.

## Three things at the end

**Would somebody who was there find the days again?** Yes. The turns are all there and in order: the note, the wrong frame, the second telling, the search for the cause, the queue, the triage, the test in the briefs. They would miss the anger and the landing message's part in it.

**What would somebody with the like work before them do differently?** They would tell a landed default as something built, with an example, the reason and "it stands unless you reverse it". They would tell everything again when the frame changes. They would ask of each named question whether two defensible answers remain, and look at the source before they say that no text settles it. They would run a triage with cheap scouts and one judge. They would not learn that the test proved itself the next day, nor that the wording of the landing message is the first place to mend.

**Grade: 4.** It is right, complete in its main line and useful. It is short of 5 by the missing result of the test, the missing part of the landing message, and the smoothed tone.

**What in its build brought this about.** The account closes at the last hour of its one day, so an open point stays open although the record answers it a few hours later. It starts from the boot note because the coordinator's own explanation started there (`cb636d1e-f498`: "The thread broke before the compaction"), and it took that explanation over. And it retells the curator's messages in reported speech almost throughout, which keeps what was asked and loses how it was said.
