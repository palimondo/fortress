<!-- Proposed words for the coordinator skill, after the curator's correction of 2026-12-19, 10:4x UTC: a launch go covers every run of a batch, and between runs the coordinator stops only for a serious issue. It touches the curator's role, so it waits for his yes to these exact words. -->

# Proposal: a go covers the whole batch

The curator's words, 2026-12-19, 10:4x UTC: "if I launch run 1, it covers the whole batch. There is no reason to split the runs batches unless you have encountered a serious issue that needs to be resolved. For example, there is something wrong in the workflow or skill that crashes hundreds of thousands of tokens in a worker thread, looping through the skeptic back and forth. That would be an intervention that is necessary between runs to bring it to my attention and stop the run."

The skill today has no word on the runs of one batch. Its glossary defines a batch as one run of the workflow, and every rule on a go speaks of a batch. Batch 42 ran in two runs, so the skill did not say whether the go for run 1 covered run 2. The four changes below say it. Each gives the current words, then the proposed words.

## 1. `SKILL.md`, the glossary, "batch"

Current:

> **batch**
> : Run of the batch workflow (`references/batch.md`) that changes the tree in several rungs and lands their merged work. The record names each one a climb batch, by number, with its folder `explorations/compile-ladder/climb-batch-<N>/`.

Proposed:

> **batch**
> : Work of one batch record that changes the tree in several rungs, in one or more runs of the batch workflow (`references/batch.md`). Each run lands its merged work. The record names each batch a climb batch, by number, with its folder `explorations/compile-ladder/climb-batch-<N>/`.

## 2. `SKILL.md`, the glossary, "go"

Current:

> : Curator's approval to start a named piece of work. A bare go, "go" with nothing named, starts the background work that you proposed, never a batch. A standing go covers a named series of work, and stands in this skill.

Proposed:

> : Curator's approval to start a named piece of work. A go for a batch covers every run of it. A bare go, "go" with nothing named, starts the background work that you proposed, never a batch. A standing go covers a named series of work, and stands in this skill.

## 3. `SKILL.md`, "The curator's role and decisions"

No change. Its bullet "Launch a batch only on the curator's explicit go" holds as it is: with change 2, that go covers every run.

## 4. `references/batch.md`, "The go" and "The workflow"

"The go", a new bullet after the first:

> - Launch each later run of a batch on the batch's go, once the run before it has landed. Between runs, stop and bring the curator only a serious issue: one that would waste much of the next run, such as a worker that loops with its skeptic through hundreds of thousands of tokens. A go trusts the batch's plan, and a second ask for each run only holds the work.

"The workflow", its first bullet. Current:

> - Between batches, improve the script and the manual where a batch showed a problem.

Proposed:

> - Between batches and between the runs of a batch, improve the script and the manual where a run showed a problem.

With the bullet that now follows it (the prompts keep only the batch's own, and a prompt change after a decision does not wait for the curator), this says that the coordinator changes the script between runs on its own.

## Not proposed

- The "hold" of 2026-12-17 on the script's words was never in the skill, so nothing is removed.
- The rule that a hold goes to the curator at once (`SKILL.md`, "The curator's role and decisions", way 3) stays. A serious issue between runs is one such hold.
