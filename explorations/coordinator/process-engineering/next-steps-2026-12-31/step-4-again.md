<!-- Points 1 to 3 have his go since 2 January 2027 ("And start 1 to 3."). Point 4, the comparison before a launch, is out at his word of the same hour: "I still don't see the point of your point 4. We fix our process. This will serve no purpose. I don't understand your motivation there." What stands below is the proposal as it went to him. -->
<!-- Step 4 of PLAN's "The way to the next batch", written anew by the coordinator at 04:55 UTC on 2 January 2027 from the synthesis of the two reports on FACTS (workbench/arcs/facts/reports/final.md). It replaces step-4-from-the-arcs.md. First the message for the curator, then what it rests on and what of the old proposal is out. It waits for his go; nothing of it is begun. -->

# Step 4 again: the mending of the skills and prompts before the next batch

## The message

> **Shall I start the last rewrite of the skills and prompts before the next batch, in this size?**
>
> **How I understand it.** You said on 31 December that the skills "should be mended in principled way to reflect what we need from the record and the batch workflows as well", and that the batch workflow "also needs to conform to what we learned from the episodes". The synthesis on FACTS now says what that is. So I'd sharpen the sentences that it names, and leave the rest of the texts as they are.
>
> **What changes**
> 1. **A fact goes in only if nothing else would tell a worker.** The worker who enters the facts asks of each one: what would somebody see if it were missing? If a failing test or a comment in the code tells them, it stays out. This replaces today's question.
> 2. **Programs look for what people overlook.** One finds the facts that name a method or a test that is gone. The program that writes FACTS refuses a line number.
> 3. **The review after the batch asks which fact a worker lacked,** and whether the planner or the worker should have found it. The instructions for the planner and for the two reviews, which I've typed anew each time, become files that you can read.
> 4. **Before each launch a program compares** what the workers are told now with what they were told last time. A fresh reader says where somebody would now act in another way. You get these few lines with the question for your go.
>
> **What I took out of my first proposal:** two extra readers for every rewritten text. Your reading of last night showed that most such alarms are false, because the principle already covers the case.
>
> **How you can check it:** each changed sentence stands on a page, old against new, in the same small format as the page for my skill.
>
> **Cost:** about 1.2M tokens, or a third of a percent of your week.
>
> Shall I start with these four?

## What each of the four rests on, and what is touched

1. **The question for a fact.** Synthesis, "Workers hand in facts that nobody needs". The reviewer of batch 46 proposed it (`batch-46-review.md`, section 8). Touched: `fortress-repo`'s `references/records.md` and `batch-roles/record.md`, "The pass over FACTS", one sentence each, in place of the one that stands there. Shown by: the facts of the next batch, read by its review.
2. **The two programs.** Synthesis, "Facts become false when the code changes". `tools/names-gone.py` exists and no step runs it: step 7 of `batch-roles/record.md` runs it. `record.py` refuses a line number in an entry that is new or changed; the 54 old ones go out once, by a worker. Shown by: both give zero after the landing.
3. **The review's question, and three briefs as files.** Synthesis, "Facts did not reach the workers"; the report on the prompt layers for the files. Touched: `batch.md`, "What the post-batch review is asked", which moves whole into `batch-roles/after-the-batch.md`; `batch-roles/plan-review.md`, new, from the brief that Fable got for batch 45 and 46; `batch-roles/planner.md`, which names the few things that are typed for one batch. The list of what a briefing holds goes from the manual, since `planner.md` has it.
4. **The comparison before a launch.** Synthesis, "Your orders fall out when an instruction is written anew". It takes what `workflow-scenarios.js --dump` writes, with the role files and the lists, and holds it against the first messages of the last batch's agents in the transcripts. Before its first use it has to find the facts that fell off the lists on 8 October, without being told of them. Some 0.4M to build and 0.1M for a launch. The coordinator's own skill is not covered by it.

Order: 1 to 3 side by side on a branch, 4 beside them, all before the planner starts. A change of `fortress-repo` or a role file lands after a fresh reader, and where he can see it. The page of the workers' skill is made in the form of `pages/skill-changes.py` for it, since the old one mixes what came before and after the rewrite of 25 December.

## Out of the old proposal

- **Two readers for each rewritten text** (its point 1): of the alarms that such a reading gave on 2 January, he found most false. What is left of it is the one question in `skill-rewrite.md`, would a reader do what he ordered, and the reader of point 4.
- **A required field for the rule that a change builds** (its point 3): it goes into the next plan as a trial, without a program.
- **One program for all batches that writes the lists into the script** (point 3) and **the 30 standing paragraphs that repeat the skill:** they save work and mend nothing that has failed.
- **"No skill is written anew before this batch."** He had said "the final skill rewrite before next climb batch" (31 December, 22:11 UTC, `fa828525-8142`), and that afternoon how: "mended in principled way" (16:43 UTC, `587f9612-8335`). That the two mean one thing, and that it is a mending of named sentences, is the coordinator's reading, so the message says it and he can set it right.
- **The review after the batch answers each remedy whose test is due** (its point 5): it stands in `batch.md` already and moves with the list of point 3.

The three questions at the end of the synthesis are his, and come one at a time after this one. None of them holds up step 4 or the batch, except the clarity pass before the launch (question 2), which has to be answered before the launch.
