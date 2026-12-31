# PLAN and the slice that it had lost, 7 to 8 December

## The days, from the talk and the tree

**What brought it up.** On 17 November the curator had decided that microGPT's slice goes first: each wall that microGPT meets under the one library gets a rung, and the prelude's deletion comes last. On 7 December at 18:01 he asked what comes next on the roadmap and when the array work starts (140c1d84-234f). The coordinator answered from PLAN: first the whole switch-over with the prelude's deletion, then microGPT (bca6abdb-0f60). He had also seen PLAN's headings go by and found only past work in them (912826f9-6c9b). The coordinator agreed: 293K characters, 23 lines of landed batches at the head of phase 4, and no rule that made anyone move them (2ca59526-1bab). Then he objected to the order itself: "Am I misremembering things or you lost the thread of what was decided?!?" (2ef7070d-b75f). The coordinator looked up his decision at its source and found that he was right (e44b0b59-ada6).

**The repair.** He ordered the consolidation at once, and that the landing workflow do it after every landing, which he found "totally obvious" (a83d47e3-b85e). He set the next batch's target, "progressing through the walls on one library on the path to MicroGPT", and asked for a scout to find out how his decision was lost (449a68ba-4566). The scout's timeline (agent abd13aecfd3627e17; told in b0282a80-090b) says:

- POSITIONS had held the decision all along (P-33). PLAN got one sentence beside the old phase text, and the first milestone, a matrix and the library's `DOT` compiled, never became a target there.
- From 23 November each batch was planned from the leftovers of the last review. His goes for cleanup were real, but nobody told him that they put the slice on hold.
- On 24 November a cut of "Where we stand" dropped the line that named the slice as next.
- On 30 November the coordinator did say that six runs were off the road, and asked about the order. He did not answer, and on 4 December the question left the boot note with no review-queue item. A probe of the same day, the ladder of 53 microGPT-shaped programs, had named the first wall (R-1054, every matrix fails as its class loads). No batch's brief used it.
- The landing's brief kept every landed batch's line in PLAN, because the script of the revival page read them there.

PLAN landed at 18:48 with 151K characters and phase 4 as four steps, the walls as step 2 and the prelude's deletion last (394fac7795, 4dd9cdfa-13c6). Since 1ddbaf8706 a landing moves its finished lines to PLAN-history.md, its check fails if one stays, and the page's script reads the history. The landings of 38b and 38c on 8 December did so. Rules followed, approved that evening and landed as 793ed1d85f: PLAN's phases are rewritten to his order before the next batch is planned; a batch is planned toward PLAN's next target, with the last review's list only as an input; a question gets its queue item when it is put. The lost question became item 633, and the triage of the next morning settled it from P-33, without asking him.

**Its use for batch 39, on 8 December.** Each step found something in PLAN that nobody had checked:

- 07:49: an obvious error that a landing's review finds goes into the next batch beside its target, on his standing go (3259407e-b79d). PLAN got such a list: numerals, transaction checks, the triage's 33 fixes.
- 12:40: the ladder on the landed tree ran 11 of 53, up from 8, and still no matrix (121047e2-f598).
- 13:05: he asked whether one can jump straight to the matrix (63b666aa-1b15). Rank 1 had three walls of its own, so the walls were ordered by rank (0e5df80a-0dac).
- 13:09: "Why? I think I disagree" (423522b4-a23d), on sizes known only at run time standing in phase 5. The coordinator had repeated PLAN's line; it is a defect of the code generator with no design question, so R-1173 moved into the batch (fa029b04-62a8).
- 15:23: he stopped the repeated question whether to launch the planner; the talk on arrays was not finished (3749da5c-7181).
- 16:23: a second wall, two generic `^T`, was no defect. The ladder's script had never compiled the component behind the api, and PLAN had carried the wall for eight days on the word of an error message (f03c8ca9-1365, d0a7bc8c-d71d). New rule: a wall enters PLAN as a target only with a reproducer or a row.
- 19:33: his go for the planner (26a715dd-8796). At 19:39 and 19:43 he asked what the milestone tests and their timing were for. Both had come from a review of 10 November by way of the consolidation, neither was his, and both were dropped (faab17b2-efaf, 1ce301e2-f280, eeb75d8a-587c). The ladder run again shows the milestone instead.
- 20:43: the brief had named only the seven walls and not PLAN's list beside them. The planner was resumed and the record grew from two runs to four (e08d8ed9-0d3e, 128c920a08).

**What came of it.** Run 1 was launched at 23:04 with his go for all four runs (46669513-0167, 100c38ef-2749). When the batch was done on 10 December the ladder ran 45 of 53 as written, and matrices load (16f077ee03).

**What I would tell a successor.** A decision on the order is carried out only when PLAN's phase text says it, since batches are made from that text. And a line in PLAN is no evidence: ask of each one whose word it is and whether its reason still holds, before it goes into a brief or into an answer to him.

# The two accounts, held against the days

The first is `12-07-decision-missing-from-plan.yaml` ("the decision"), the second `12-07-plan-consolidation.yaml` ("the consolidation"). I checked their figures and commits against the sources, and nearly all hold.

## Weightiest first

1. **The decision account gives a wrong cause for what went wrong with batch 39's brief.** It says "The new phases still held pieces of the old text". For two of its three cases that is not so. PLAN before the consolidation (`974731e12`) held no timing against Java and no tests for the milestone. The coordinator's own order to the consolidating worker named the milestone as "timed against Java", out of the review of 10 November, and the worker wrote the timing and the "milestone's own tests" into step 2 as new lines (394fac7795; its REPORT.md, section 3). The third case, sizes known only at run time, was put into phase 5's group by the same worker, on an older line that let it wait (fa029b04-62a8). So the repair itself brought in what the curator had never decided. The reader now learns "look for old remains". The days teach: when you rewrite the phases, mark each new line with whose word it is, and let a proposal of a review not pass for his decision.

2. **How the target of batch 39 was found is told in neither account.** The ladder, 53 small programs shaped like microGPT, was run again on the landed tree before the planning (11 ran, up from 8; 121047e2-f598). The curator asked whether one can "jump straight to matrix" (63b666aa-1b15), and the walls were then ordered by rank, small case first (0e5df80a-0dac). The decision account has only "a probe" of 30 November and "seven ledger rows". Somebody who was there misses the talk that took up most of that midday. Somebody who plans the next batch misses the most useful habit of these days: measure on the landed tree, order the walls from the small case up, and measure again after the landing in place of a special test.

3. **A wall that was none stood in PLAN for eight days, and neither account says so.** Two generic `^T` declarations were listed on the word of an error message. The ladder's script had left out a compile step (f03c8ca9-1365, d0a7bc8c-d71d). The rule from it belongs to any use of PLAN: a probe's failure becomes a wall in PLAN only when it is reduced to its cause (96f13ae0-f15d). By its file name another account, `12-08-stale-rows-and-walls`, may tell this; I have not opened it. A pointer would then be enough.

4. **What stood between the two accounts is told in none.** It was one conversation of twenty minutes and one worker. The coordinator had first offered the consolidation as tidying: move the finished lines, keep the rest (2ca59526-1bab). Only when the curator objected to the order (2ef7070d-b75f) did it become a rewriting of phases 4 and 5. The tidying as first offered would have left the wrong order in a shorter file. Neither account names the other. The decision account also leaves out one of the scout's causes, that the landing was told to keep landed lines and never to hold the phases against his decisions (b0282a80-090b, point 7).

5. **How the fault came to light is missing from the decision account.** It says what the coordinator answered and that this was wrong. It does not say that the curator caught it from memory, with "Am I misremembering things or you lost the thread of what was decided?!?", or that the coordinator then went to the source and found him right. He would look for exactly this moment. For the other reader it shows the only check that worked.

6. **The decision account ends too early.** Its proof is that run 1 "started that evening". What the new way of planning brought is known: after the batch 45 of the 53 programs ran, from 11, and matrices load (16f077ee03, 10 December). One sentence would tell the reader whether the method is worth following.

7. **The consolidation account bends a word of the curator's.** Under `not_taken` it says that he had suggested that the review name the finished lines. He had said that the review "would be one part where the plane consolidation should happen" (a83d47e3-b85e), that is, that the work be done there. The naming was the coordinator's version in 08fd9238-276c.

8. **A smaller slip in the decision account.** He "heard only on 30 November" that the runs were cleanup. On 5 December he asked himself whether "you are still fixing some easier bugs", and was told that batch 38 was two thirds cleanup (6a675570-6278, 21589781-a258). That was a fourth lost chance, two days before the quarrel.

## What they have better than my page

- The cause that the decision account adds by itself: POSITIONS kept only "last", where the review had said "beside or after the model", so "last" was read as last within phase 4. The coordinator's explanation of 30 November (d5ab9dec-78cb) bears this out. My page has nothing of it, and it teaches how to write a decision down.
- The consolidation account explains why the lines had piled up far better than I do: the check that only informed, the settled lines that it skipped, the landing that moves what it is shown. Its closing part, on what the check cannot see, is honest and useful.
- The decision account tells how an older decision that conflicts with the new order was kept and turned into a question (item 634).

## What is not of these days' matter

Little. In the consolidation account the kinds of finished line, the fourth kind that was tried, and the counts of 25 and 19 lines matter only to somebody who changes `plan-moves.py`. They do no harm.

## The three things

**Would somebody who was there find the days again?** The evening of 7 December yes, in both, though without the curator's objection that turned it. 8 December only in part: the curator's three corrections are there, but not the ladder, the order by rank or the false wall.

**What would somebody with the like work do differently?** With the decision account they would rewrite PLAN's phases as soon as an order is decided, plan from the target and not from the last review's leftovers, file a question when it is put, and give the planner the list beside the target too. That is worth much. They would not learn to ask whose word a new line in PLAN is, and would look for the fault in old text. With the consolidation account they would make a check fail and not only inform, and would show the landing the whole file.

**Grade: 3 for the decision account, 4 for the consolidation account; 3 for the two together.**

**What in the build brought it about.** The talk was cut by fault, one file for each, so the common beginning and the one worker fell between them, and what was no fault, such as finding the target, had no file to stand in. The field `worked` had to carry both the success and the new trouble of 8 December, so that trouble got one short cause for three cases. The field `wrong` asks for the state that was wrong and not for how it was noticed, so the curator's objection stands only as an ID under `from`.
