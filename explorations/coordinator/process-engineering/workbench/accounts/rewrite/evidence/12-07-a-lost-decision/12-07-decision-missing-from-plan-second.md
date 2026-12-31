# PLAN, 7 and 8 December: a second look at the account

## What these days were (written before the account was opened)

**What brought it up.** On 7 December, with climb batch 38's run 2 running, the curator asked what was next on the roadmap and how far the array work was (140c1d84, 18:01). The coordinator read PLAN and answered: the rest of batch 38, a batch of leftovers, then the whole switch-over with the prelude's deletion, and only then microGPT (bca6abdb). The curator noticed that PLAN seemed to hold only past work (912826f9). It did: 293K characters, a line for every landed batch, and no rule that made anyone move them (2ca59526). Then the curator said the order itself was wrong: "We ran probes and decided that we are NOT doing a full switch-over to one library, but focus work on what microGPT needs" (2ef7070d). The coordinator checked and agreed. On 17 November the curator had decided microGPT's slice first (e44b0b59).

**How it had been lost.** The curator wanted PLAN consolidated at once and at every landing (a83d47e3), batch 39 aimed at the walls on microGPT's path, and an archaeology of the loss (449a68ba). The answer (b0282a80; the scout's report, agent abd13aec): POSITIONS had the decision right all along, in P-33. PLAN got one sentence beside phase text that still gave the old order. The first milestone, a matrix and the library's `DOT` compiled, never became a target there. From 23 November the cleanup goes took over, and each batch was planned from the leftovers of the last review. On 24 November a shortening of "Where we stand" dropped the slice-first line. On 30 November the coordinator did see that six runs had been off the road, and asked about the order. The question got no answer, had no review-queue item, and left the boot note on 4 December.

**What was changed that evening.** PLAN went from 293K to 151K characters, with phases 4 and 5 rewritten as four steps in the decided order (394fac7795; 4dd9cdfa). The landing workflow had itself kept the landed lines, because the revival page's script read them in PLAN. Now it moves finished lines to PLAN-history, and `plan-moves.py` fails when one stays (1ddbaf8706). It held at the next two landings. The lost question became item 633, and the triage of 8 December settled it from P-33. Three rules went into the coordinator skill after the curator's approval (72265392; 793ed1d85f): PLAN's phases are rewritten to a decided order before the next batch is planned; the planner's brief names PLAN's next target, and the last review's list is only an input; a question gets its queue item when it is put.

**The next day PLAN was used, and misled three times.**
- It put R-1173, arrays whose size is known only at run time, into phase 5. The curator asked "Why? I think I disagree" (423522b4). It was a plain defect, and the consolidation had misplaced it (fa029b04).
- It named two generic `^T` declarations as a wall. A probe showed that only the ladder's script was at fault (f03c8ca9, d0a7bc8c). A new rule followed: a failure enters PLAN as a wall only once it is reduced to its cause.
- Its milestone carried a timing against Java and "milestone tests". The coordinator copied both into the planner's brief. The curator asked what they were for (faab17b2, 49d5692b). Neither came from a decision of the curator's; both came from a review of 10 November whose reason no longer held. Both were dropped (1ce301e2, eeb75d8a, dd82bec2).

**The planning of batch 39.** The curator held the planner back until the discussion was done (3749da5c) and gave the go at 19:33 (26a715dd): seven rows, by rank. The planner's first task was to rewrite PLAN's step 2 (2469cae745). But the brief named only the seven walls. PLAN also had a list "Into climb batch 39, beside its target", from the curator's word of that morning that obvious errors go into the next batch beside the drive to microGPT (3259407e). The planner left it out, and so did the Fable review. The coordinator found the miss itself (e08d8ed9), and the record grew from two runs to four (128c920a08; 64f6e4c4). In the evening PLAN got a line on C5 in phase 5, at first with a reservation that the curator struck (cf5c7b46, 7be91ca3, f4b39673). The go for the launch came at 22:48, for all runs at 22:50 (367928e2, 46669513).

**What came of it.** Run 1 landed on 9 December. The ladder went from 11 to 27 of its 53 programs, and matrices ran compiled for the first time (9a6a1574). The lesson I would hand on: a decision about order is in force only when the text that the next batch is planned from says it, and a line in PLAN is no proof that somebody decided it. A planner's brief needs the target and also the list that stands beside it.

## The account held against the days

I checked the account's figures and its less obvious claims against the messages, the commits, the workers' briefs and their reports. I found one statement that is too smooth, and none that is plainly wrong. What follows is in the order of its weight.

**What it lacks**

1. **Why the second list for batch 39 was missed.** The account says that the coordinator's brief left out the list of obvious errors, and stops there. PLAN itself helped to hide it. At the planner's launch (`daa0a49c54`) the list "Into climb batch 39, beside its target" stood as a point under the heading "Beside the steps, not climb batch 39's target". Neither step 2 nor the "Next" line named it. "Next" said that "climb batch 39's target is step 2", and the brief contains no mention of the list. At 13:03 that day the coordinator had still named the list to the curator (d549c167); the brief was written at 19:34. The repair included a new line in step 2 that names the list (`128c920a08`). That the heading caused the miss is my inference; where the list stood is a fact. This matters most to the reader who was not there, because point 2 of the account's `method` recommends exactly this heading as a good arrangement. Whoever copies it copies the trap. The lesson is that everything the next batch takes has to be named in the step for that batch.

2. **The rule that came out of the false wall.** The account says that a wall in PLAN "proved to be a fault of the ladder's script and went out". It does not say that the wall had stood unexamined since 30 November, because its error message was the same as a known defect's, nor that the curator asked how this could happen (fd681e6e, d0a7bc8c). A rule followed the same afternoon (`979ac74797`, `references/road.md` of the coordinator skill): a failure goes into PLAN, or into a batch's target, as a wall only after a probe has reduced it to its cause. The `outcome` speaks of three rules, all of 7 December. This fourth one is about PLAN more directly than the rule on review-queue items, and somebody who writes the next target needs it.

3. **What the new course brought.** The account ends with the start of run 1. Run 1 landed the next morning, and the ladder went from 11 to 27 of its 53 programs; of the vocabulary's 32 operations 11 ran, where none had (9a6a1574). This lies a few hours outside the days. One sentence would still tell the reader that planning from the milestone worked, after two weeks in which it did not move.

4. **C5 in phase 5.** On the evening of 8 December PLAN got a line on C5, the shorter microGPT (`ce0a6027ee`), with the coordinator's own reservation that its check would not hold up a landing. The curator struck the reservation within minutes (7be91ca3, `6dd15eea09`). It is a small matter and probably belongs to another account; a pointer would be enough.

**What it has too smooth**

5. **How the lost question was closed.** The `outcome` says that the triage closed it "from the decision itself: the deletion comes after microGPT compiles". The triage's whole ground is the sentence in P-33 that the deletion "come[s] last". The account's own `course` explains that the coordinator had read this same sentence on 30 November the other way, as last within phase 4 and so before microGPT. So the question was closed on the wording that had caused it, and P-33 was not made clearer in these days: the sentence stood unchanged on 9 December. The answer agrees with what the curator said on 7 December, so nothing went wrong. But the reader is told that the matter was settled at its source, when the ambiguous sentence was left in place. This belongs under `open`.

**What is not of these days' matter**

Nothing needs to go. The paragraph on arrays of one dimension and the walls' order by rank is about the target more than about PLAN, but it shows how the curator corrected a plan that had been read out from PLAN, and it is short.

**What it has better than my page**

- It explains the second cause of the loss, that POSITIONS kept only "last" where the chosen way said "beside or after the model". I had missed this.
- It names the warning of 5 December, when the curator asked whether the work was still on easier bugs and was told of two thirds cleanup, but not that this left the decided road.
- It traces the timing and the milestone tests exactly: the coordinator put the timing into its order for the rewriting, the worker made both into lines of step 2, and the coordinator copied them back as if they were decided. The brief and the older PLAN bear this out. I had only said that they came from the review.
- Its `causes` give the reasons why finished lines stayed, which I had cut to one. The remark that a landing moved what it was shown is useful to anybody who builds such a check.
- Its `open` says plainly that nothing compares PLAN with POSITIONS, and nothing asks whether a new line in PLAN is a decision or a proposal. That is the most useful sentence in it for later work.

## The three answers

**Would somebody who was there find the days again?** Yes. The curator's question about the roadmap, the objection from memory, the search for how the decision was lost, and the three corrections of the next day are all there, in their order and with their reasons. The curator's distress at the loss is missing; the account says only that a scout was to find out how it happened. Somebody who was there would miss it a little, and it explains why the search was ordered.

**What would somebody with the like work do differently?** They would rewrite the phases when an order is decided, and not add a sentence beside them. They would give a worker the decision in the curator's words together with the section that holds the chosen way. They would ask of each line in PLAN who decided it before they copy it into a brief. They would build a check that fails, and not one that only reports. They would not learn to name every list for a batch in that batch's step, and they could take over the heading that hid one. They would also not learn that a failure needs its cause before it is called a wall.

**Grade: 4.** It is true, complete in its main line, and worth its place. Points 1, 2 and 5 should be mended; each takes one to three sentences.

**What in its build brought the gaps about.** `method` describes the rewriting of 7 December as it was made, and `course` tells what failed on 8 December, and nobody went back to ask whether a failure of the second day touches a method of the first. Point 1 falls between the two. In the same way `outcome` collects the rules of 7 December, so the rule of 8 December, which came out of a sentence in `course`, has no place where it would be missed. And `outcome` was written from the triage's result without a look back at the paragraph on the word "last".
