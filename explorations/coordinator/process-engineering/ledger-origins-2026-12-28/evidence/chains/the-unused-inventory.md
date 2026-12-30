<!-- Why the planning of the climb batches didn't use the gap ledger, followed question by question for the new form of the ledger study's report, 30 December 2026. The ledger was the source of one batch, 37, after six workers had sorted its 569 open rows by hand. All later batches took what the batch before had just found: the rows repaired in climb batches 42 to 46 were two days old at the median. No manual named the ledger as a source; the coordinator's own briefs did, and stopped with climb batch 42. The ledger can say if a gap is known, and not which one comes next. "Cleaning up" meant one place for each decision, not fewer bugs, until 29 December. Four looks passed the sentence that a rung fixes no row beyond its section's: three compared the work with the record, and the Fable review held the record against the order as the coordinator had written it down, with a way out. -->

# The inventory that the planning didn't use

**The trigger.** The curator, 24 November (`c7bf1876`): "the point of the ledger is to keep the ledger gap is inventory for the planning. Why aren't we fixing things as we go?" The report counts 184 open rows that were free to be mended. 127 of them were last left in climb batches 42 to 46, when cleaning up was the aim.

**The answer in short.** The trigger holds in its first half: one batch of twelve was planned from the ledger. Its second half needs a correction: until 29 December, "cleaning up" didn't mean fewer bugs. Three causes can be changed:

1. The ledger answers "is this gap known?" and not "which one next?".
2. No text for the planning named it as a source. My briefs did for a while, and I stopped.
3. When he asked if the open rows converge, I told him that zero is the wrong target, and offered nothing in its place.

Dates are UTC. "I" is the coordinator.

## 1. From what were the rungs chosen, and by whom?

| Batch | The source of its rungs | Whose list |
|---|---|---|
| 35 | the skill's passages that taught a way around a gap | his go, "Fix low hanging fruit!"; a probe's inventory |
| 36, 36b | the list in the review of 35b | the reviewer's |
| **37, 37b** | **the ledger:** all 569 open rows, sorted by six workers; 54 of the 65 small ones | his go of 29 November (`959a8b67`); my order to sort |
| 38 to 38c | the lists of four reviews, and the small rows that 37 had left | mine, in the brief |
| 39 to 41 | the walls before microGPT, his list beside them, the reviews' lists | his target, my brief |
| 42 to 42d | finished probes; the plan and a week's talk, gathered on 18 December; then each run's own finds | mine |
| 43 | my proposal of 22 December: 43 of its 49 rows had been filed in the week before | mine |
| 44, 44b | the rest of 43's draft and four finished pieces | mine; he approved it |
| 45 | the list of 24 December for cleaning up the compiler, and what 44b had left | a clone's and the planner's |
| 46 | the probe session's ten finished pieces, from the same list | his word of 25 December |

Source: the comment "Sources" at the head of each record `CLIMB-BATCH-*.md` (45 and 46: "What this rests on"), and the planners' briefs in their transcripts. The proposal of 22 December stands whole in the transcript of batch 43's planner (`agent-a1a922aaa333f8942`).

**Why the next question:** the ledger was the source once, and it worked. What was different then?

## 2. What did it take to plan from the ledger?

Six workers, for the 569 rows. Each had to say of every row: small, medium, large, waits for a decision, goes with the old library, or is stale (`compile-ladder/plan-37/triage/brief.md`). They found 65 small and some 200 medium ones. None of that stood in the ledger, and none of it stands there now: a row has eight cells, and none for its size, for what it waits for, or for how much it matters (`explorations/fortress-gap-ledger.md`, "The row template").

The sorting lies in six files of that batch. Batch 38 took the rest of the small rows. The medium ones went on a list "for a next batch" (`CLIMB-BATCH-37.md`, section 8), and no later record names that list or the six files. The rows filed since were never sorted.

**Why the next question:** without a sorted ledger, a planner takes a list that somebody has already made. Where do those lists come from?

## 3. How old were the rows that the batches repaired?

| Batches | Repaired | Median age | Filed at most 7 days before | 30 days or older |
|---|---|---|---|---|
| 35 to 36b | 35 | 7 days | 19 | 8 |
| **37, 37b** | 45 | **27 days** | 4 | 21 |
| 38 to 38c | 54 | 13 days | 18 | 6 |
| 39 to 41 | 155 | 2 days | 96 | 32 |
| 42 to 42d | 81 | 2 days | 69 | 6 |
| 43 to 46 | 178 | 2 days | 123 | 31 |

Source: `evidence/rows.tsv`, the day on which a row was filed against that of the commit that repaired it. A row that was split off an older one counts from the split, so some are older than they look.

So each batch mended what the batch before had just found: its review writes a list "for the batch after", and that list is the next plan. An older row comes in only by chance.

**Why the next question:** was a planner told to look anywhere else?

## 4. Which text named the ledger as a source for the planning?

None, until 28 December. The skill said: plan toward PLAN's next target, and the review's list "is an input to the plan, not its target" (`batch.md`, 15 to 23 December). The manual says how a brief cites a row, and not that the planner looks for rows (`climb-batch-workflow.md`, "Preparing a batch record").

Only my briefs asked for it: 37 and 38 (from the sorting), 39 ("By P-180, a rung also fixes each open row that cites a file that it edits"), 40 and 41. The planners followed them. Searches for the open rows of a file: 12 by the planner of 39, 4 by that of 41 (the record of 40 names the same search), 3 by the first planner of 42, and none by those of 43, 44, 45 and 45's second run. The brief for 45 names the ledger among its material, and its planner didn't search it by file.

I found no reason for the end of it in the two briefs for 42. They are about the design of the unboxing and about what the week's talk had left open.

**The plan is not the missing link.** On 22 December it named 112 of the 178 free rows that existed then. But it named close to 400 rows in all, in a file of some 295,000 characters that doesn't rank them.

**Why the next question:** for 39 to 41 the order was in the brief, and the records say that a rung "fixes no row beyond its section's". Who was to notice that?

## 5. Four looks passed that sentence. What did each look at?

First, it wasn't simply the opposite. The planners of 39 to 41 did carry out the order themselves: they listed the open rows of each file, took some into the sections "by P-180", and gave a reason for each that stays (section 5 of each record). The ban on the rung rested on that. In 42 it stood without it: the list was the earlier record's, "each its own mechanism".

- **The Fable review before the launch** saw it and judged it. For 37: the record reads the order "by its second half … so this is the sentence carried out, not bent" (`climb-batch-37-review.md:118`). There it had a ground, since all rows had just been sorted. For 38 it passed as "climb batch 37's", for 40 with "I agree", for 41 with "none reverses or bends a decision on record".
- **I** was told by the planner of 37: it "settles P-180's sentence on the other open rows" (its final message, 29 November). I found no message in which I told him, before today.
- **The review after each landing** scored it "held" for 37 to 41: did the rungs keep to the record? They did.
- **The rungs' lists of rows that stay** had no reader. I found no mention of one in the reviews of 39 to 43.

So three of the four looks compared the work with the record. The Fable review did hold the record against his decisions: its brief for 37 asks "does any default reverse or bend a decision of the curator's?". But it held it against the order as I had proposed it to him (`d78c1bc2`) and written it down (`f0a9679df2`), with "or says in its report why a row stays", and by that half the ban passed.

Two more things, found when the report was checked. The same evening the review of climb batch 36's second run asked in writing, for him, if that run may leave the open rows of its files (`climb-batch-36-review.md`, "The question", `557de08c7d`). I found no message in which I passed it on. And for climb batch 43, whose plan dropped the list, I found no such review: there is no file of one, and no Fable agent started between 20:00 UTC on 22 December and 05:00 on the 23rd.

**Why the next question:** from 18 December on there was no path to hurry along any more. Why didn't the clean-up itself lead to the ledger?

## 6. What did "cleaning up" mean from 18 December on?

One place for each decision of the compiler, before the unboxing builds on it. That was his definition: "find where the same thing is smeared across different parts and consolidate them to a single point so that we have a lever where we will apply the optimization work" (22 December, `48d18d5b`; P-204). The list behind 45 and 46 ranks "by what later work rests on". Its author had read the ledger's 707 open rows by class, and took those that one of the pieces would close (`reviews/cleanup-batch-candidates-2026-12-24.md`). A bug that the unboxing doesn't meet had no claim.

"Lower the bug count" became the aim on 29 December (`50d3a4ba`).

**Why the last question:** but in that same message of 22 December he asked about the ledger.

## 7. What did he hear when he asked?

He asked: "What was the count of ledger gaps closed versus opened? Like, had this even tendency to converge down to 0?" I answered at 07:20 (`fa0897a0`): "no, they don't converge", 899 opened and 630 closed, and then: "zero is the wrong target. Many entries are small corner cases, so we should pick by what matters."

Nothing in the ledger says what matters, and I had not looked. So the question that would have led to the inventory ended there. My next proposal, of the same evening, was the list of fresh finds.

**Here the chain stops,** at things that can be changed: what a row says about itself, what the planner has to go through, who compares a record with his words, and what I answer when a count disturbs him.

## What the sources don't show

- Why I left the order out of the briefs for 42. My reasons are in no message that I found.
- If the medium rows of 29 November would have been worth a batch. Nobody looked again.
- If the rows that stayed were rightly left. Section 5 of the records gives a reason for each, and I judged none.

The counts of the planners' searches come from their transcripts by pattern, so a search in another form can be missing.
