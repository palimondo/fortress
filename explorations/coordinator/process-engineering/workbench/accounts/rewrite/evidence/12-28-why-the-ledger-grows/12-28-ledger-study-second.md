# The study of why the gap ledger keeps growing, 28 to 31 December 2026

## The days, before I opened the account

**What brought it up.** On 28 December the curator saw that we still open more rows than we close. They wanted to know which gaps the original tree had already and which the revival brought in, and if poor code, poor checks or something else is the cause. They ordered a plan, a metric and a workflow (`b4654ac0-e4b9`). They also asked if scripts could fetch each row's source line, report, transcript and reproducer, so that old work isn't paid for twice (`04a73e51-c3c2`). They could, for most rows (`da765d4a-a357`).

**28 December, evening: the plan, and what a gap is.** Fable read the plan. The coordinator passed on one of its points in a stronger form: that our rule to file every find keeps the ledger growing. The curator: "What kind of argument is this?" (`f0e4af63-787d`). Fewer rows filed would only hide gaps (`25febdcd-ca4e`). The changes were undone, and Fable read again with `records.md` in hand. A worker traced the ledger's origins and found eight places where our texts depart from the curator's words (`2a5d8ef7-bffb`). The worst: no role file told a rung to mend the open rows of the files that it edits, which is P-180, the order of 23 and 24 November. That evening it went into the role files for the first time, and the planner got the list of open defects to read (`af119126ac`, `1ba746ec-cdde`). 127 rows that only said that something works were closed (`aa51b9fb-69a1`).

**29 December: whose bug, and the run.** The curator cut the plan's seven classes down: the team's is only a bug in a line that still stands as they wrote it, a missing thing is counted apart, all else is ours (`d51aa533-a6d7`, `75a7fb4d-55bf`, `6b3814f2-8a2c`, `3c6b187a-5d32`). A known gap beside the work that was left needs a special note: kept on purpose, or missed, and by whom. The purpose came only now: to see if the process is too loose and the coordinator has to be constrained more, before the optimization. With it came the new phase 6, the consolidation (`50d3a4ba-215b`). Sonnet judged the rows after two pilot rounds (`2aea6fd0-6e3e`). They also ordered that a gap mended at once leaves its test too (`4a814875-fdac`).

**The first report** (`7e839703-7c95`): yes, too loose in three places. Rungs land with holes that they know of, they leave known gaps beside them, and they build only for the forms they thought of. Of 625 open rows 182 were bugs of ours, 330 the team's, 88 missing things, 25 wrong texts, tests or tools. Three constraints were offered as options 1 to 3. The curator never chose one.

**30 December: the report is taken apart.** The curator asked what P-180 is and when it was decided (`33bd7a8a-8b92`), then wanted the report analysed by their own way of asking and written better (`41c942f9-5f68`, `217c5505-13c6`). They missed the big picture: the ledger was the store for what we set aside on purpose while microGPT drove the work, and the price of that changes now. One of their strongest triggers was the jump to 50 % after batch 42 (`9b08785a-28b7`). The coordinator had blamed its rewrite of the role files. That was wrong (`f54e276b-81d9`). The line that made each rung list the open rows it leaves, and why, had only been copied from batch record to batch record since batch 37. Batch 43's record was trimmed for a small overnight batch, and the line went. Rungs left as many gaps as before, just under four each. They only stopped writing it down.

**What the batches did with the open rows.** From batch 37 on the records said that a rung "fixes no row beyond its section's". For batch 37 that had a ground, later ones copied it without. P-180 itself allowed it by its clause "or says in its report why a row stays". Of the open rows that cite a batch's files, 6 to 10 % were mended. Only batch 37 was planned from the ledger. When microGPT compiled on 12 December, 511 rows were open, and 439 of them still are.

**The second report** (`3a7fb177-7d40`) names two habits: what a rung's section doesn't name counted as somebody else's work, and a gap with a row counted as done. 364 of 617 open rows are debt from the climb. The curator had it broken down by part of Fortress and by whose fault (`112666ba-0b17`). From the jump to 50 % they had also drawn a cause of their own: the batch prompts override the skill (`e67483f1-9a5d`). That became a second study.

**31 December: what came of it.** The coordinator proposed to mend the prompts, sort the 364 rows, and plan batch 47 from the ledger (`1dd3c67f-11e1`). The curator held it: too much from the ledger alone, the technical debt map forgotten, and earlier lessons perhaps learned anew (`27eff5cf-4f2c`). They were. A review of 23 November had already found that the planning doesn't use the ledger, and had the remedy. The clause with the way out came from that review too (`2d4fe543-2360`). The curator then gave the principle: correct before fast, and debt and gaps drive together, a rung starting at a place that is the root of several rows (`03e68d48-e1e4`, P-213). A worker laid the debt map over the 617 rows: about half come from a decision made in several places or a thing built twice, and seven roots hold 196 (`14bbbfcc-7d26`). The role files changed at 09:50 (`effca517b8`): none ranks above the skill, rows with one root make one rung, and the review names each row that was passed by.

**Left open.** P-180 still has its way out. The 364 rows are not sorted. What ends phase 6 is not decided. No batch has run since, so nobody knows if the new texts work.

## The account against these days

I checked what the account says against the messages, the commits, the workers' reports and the two reports of the study. I found no number in it that is wrong, and its course and its causes are the ones that I found. It lacks some things, and a few sentences say too much or too little.

**What it lacks, the weightiest first**

1. **That the study found again what was known.** On 31 December the curator asked if we redo work that we did before. The count said yes: all nine findings of the round stood in an earlier document, and seven had been found a second time (`27eff5cf-4f2c`, `2d4fe543-2360`). For the ledger the review of 23 November had the finding, that the planning doesn't use it, and the remedy, that the planner gives each rung its rows. The coordinator offered that remedy on 29 December as a new constraint, and nobody had opened the review. The account uses the review as the source of the way out, and names it among its documents. It doesn't say that it held the answer. Nor does `method` begin with a look for earlier studies. So a reader with a like study before them would copy six chains and a run over 745 rows, and miss the cheapest step.

2. **The order of 23 November.** The account dates P-180 to 24 November, where the curator "had then made it a standing rule". The decision is a day older: "clean up as we go ... Don't just document and swipe issues under carpet in the gap ledger" (`10c1b14a-8cc2`). On the 24th only the sentence about the files in hand was added. The curator asked about this very date on 30 December and was told the 23rd, between batches 34 and 35 (`3013028c-c336`, `edb7bee5-f64e`). Without the first sentence the second habit, that a gap with a row counted as done, doesn't show as what it was: the thing that the curator had forbidden in so many words.

3. **That the curator had been told it would be done.** The account says that the change of the planner's manual "was noted that day and not done". The message says more: "I do all three now, as changes to the planner's manual and the landing workflow" (`dd0c078c-04ee`). So the curator had reason to think that the order had reached the planner. That is why it stayed unseen for a month, and it belongs to the cause.

4. **The curator's own guess at the cause.** They thought that their order of November was "an echo of my unconnected steering wheel", with a planner that didn't have the facts at hand (`da256a77-468c`). The answer was that it was cut off at two places at different times: first the planner didn't know of the gaps, later it knew and was told not to act (`d9c2a813-8c2a`). Somebody who was there remembers this picture first. The account has the matter in its five steps, without the picture and without the guess.

5. **That the restored order is narrower than the decision.** P-180 speaks of the rows that *cite* an edited file, the role files of the rows *whose fault lies* in it. The curator was told and could object (`1ba746ec-cdde`). `outcome` gives the narrow form and doesn't say that the two differ. A planner who reads both would not know which one holds.

6. **How to see if it works.** `outcome` ends with "No batch had run by these texts yet". The commits say what the next review has to look at: how many rows in the changed methods stayed with neither a reason nor a repair (`af119126ac`, `d431442f39`). One sentence on that would tell the reader of a later batch what to hold the outcome against.

**What it says too strongly or too loosely**

- "The curator refused this" goes too far. They said "You got the gist of my ask", and that the whole report was meant. They held back their go for two reasons. One was that the coordinator could not say what method the earlier walkthrough had left behind (`217c5505-13c6`). This second reason is missing, although it is why the account has a `method` at all.

**What is not of these days' matter.** Little. The part on the roots in `result` belongs to the planning of the next batches, but it tests the curator's assumption about the ledger, and it is short. The evening on what a gap is and the judging of the rows are rightly left to their own episodes, and the account says so.

**What it has better than my page**

- **The five steps in `cause`.** They show text by text how an order lost its force: the decision, the place, the batch that had a ground, the copied line, the checks. My page has the same facts in two paragraphs, and there one doesn't see that each step alone looked harmless. It is the best part of the account.
- **The seed in the coordinator's own brief** for batch 37, and why Fable's review let the ban pass. I left out both.
- **The list of 65 old rows** of which batch 42 mended one, and that everybody watched a total that mixes old and new rows.
- **The step for a number that jumps:** split it by batch, and ask if it shows the work or only what was written about it. This can be used for any count.
- **The fresh reader** who overturned the main conclusion of the draft, with the numbers that did it.
- **The four proposals** of the second report and the two open questions by number.

## The three answers

**Would somebody who was there find the days again?** Yes, nearly whole: the question, the first verdict, the curator's refusal to choose, the jump to 50 percent, the wrong cause and the right one, the draft that was held. They would miss the steering wheel, the date of their order, and the worry of 31 December that we learn the same thing twice, with the answer that it was so.

**What would somebody with the like work do differently because of it?** They would not read a verdict off a count before asking what the thing was for at that time. They would split a number that jumps. They would put a standing order into the role files and not into a line that is copied from plan to plan, and they would look for a way out in the wording of a rule. They would have a fresh reader try to break the result. They would not learn to look first for the earlier study that already has the answer.

**Grade: 4.** It is true, it can be used, and its causes are better laid out than mine. Points 1 and 2 should be mended, and each needs a sentence or two. Points 3 to 6 and the word "refused" are small.

**What in the way it is built brought this about.** The account follows the order of November as its one thread, and tells each finding at the place where that order was lost. What the round said about itself, that it had found old things anew, has no place on that thread. `method` tells how the second report was made, from its first step on, and so it has no field for the step that was left out. The date slipped for a like reason: the thread is the sentence about the files in hand, which is of the 24th, and the decision that it was added to is taken as given.
