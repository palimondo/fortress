<!-- Proposed words for the coordinator skill, after the curator's words of 2026-12-19: a launch go covers every run of a batch, between runs the coordinator changes the script on its own, and it stops only for a serious issue. It touches the curator's role, so it waits for his yes to these exact words. -->

# Proposal: a go covers the whole batch

**Landed.** The coordinator skill holds the rule (`SKILL.md`, the glossary's "batch" and "The curator's role and decisions": "That go covers every run of the batch"). The words below are the draft.

The curator's words, 2026-12-19:

- 10:2x UTC: the workflow prompts should not restate what the `fortress-repo` skill holds. The prompt changes that followed a changed position should not have held run 2 for his approval.
- 10:4x UTC: "if I launch run 1, it covers the whole batch. There is no reason to split the runs batches unless you have encountered a serious issue that needs to be resolved. For example, there is something wrong in the workflow or skill that crashes hundreds of thousands of tokens in a worker thread, looping through the skeptic back and forth. That would be an intervention that is necessary between runs to bring it to my attention and stop the run."

The skill today defines a batch as a single run of the workflow, and every rule on a go speaks of a batch. Batch 42 runs in several runs, which its batch record sets in its section "The runs". The changes below give each place's current words, then the proposed words.

## 1. `SKILL.md`, the glossary, "batch"

Current:

> : Run of the batch workflow (`references/batch.md`) that changes the tree in several rungs and lands their merged work. The record names each one a climb batch, by number, with its folder `explorations/compile-ladder/climb-batch-<N>/`.

Proposed:

> : Work that one batch record (`explorations/coordinator/CLIMB-BATCH-<N>.md`) plans: rungs that change the tree, in one or more runs of the batch workflow (`references/batch.md`). The record names each batch a climb batch, by number, with its folder `explorations/compile-ladder/climb-batch-<N>/`.

## 2. `SKILL.md`, the glossary, "go"

Current:

> : Curator's approval to start a named piece of work. A bare go, "go" with nothing named, starts the background work that you proposed, never a batch. A standing go covers a named series of work, and stands in this skill.

Proposed:

> : Curator's approval to start a named piece of work. A go for a batch covers every run that its batch record sets, also when a run's rungs change between runs. A bare go, "go" with nothing named, starts the background work that you proposed, never a batch. A standing go covers a named series of work, and stands in this skill.

## 3. `SKILL.md`, "The record: what goes where", the principle candidates

Current, the sentences on the launch:

> Before each batch's launch, send the candidates to the curator in one message, as a list. The list is not an ask. Launch after the curator's review of it. If the go for that launch says to launch with no further word, send the list with the launch message instead.

Proposed:

> Before each batch's launch, send the candidates to the curator in one message, as a list. The list is not an ask. Launch after the curator's review of it. If the go for that launch says to launch with no further word, send the list with the launch message instead. When each later run launches, send the list with the launch message: the batch's go covers that launch.

The bullet "Launch a batch only on the curator's explicit go" stays as it is: with change 2, that go covers every run.

## 4. `references/batch.md`, the glossary, a new term after "batch record"

> **run**
> : Launch of the batch workflow on the rungs that the batch record's section "The runs" gives it. The planner sets the runs and their rungs.

## 5. `references/batch.md`, "The go", new bullets after the first

> - Give each run what a batch has:
>   - its own base and base build;
>   - its own landing check, post-batch review and record-landing workflow;
>   - its own `rungs.csv` rows and messages at its landing.
>
>   Only the go is given once, for every run.
> - Launch each later run after the record-landing workflow of the run before it has ended ("The landing", step 4).
> - Stop before a later run only for a serious issue: one that would waste much of that run, such as a worker that loops with its skeptic through hundreds of thousands of tokens. Put that issue to the curator at once, as a hold.

## 6. `references/batch.md`, "The workflow", its first bullet

Current:

> - Between batches, improve the script and the manual where a batch showed a problem.

Proposed:

> - After each run, improve the script, its prompts and the manual where the run showed a problem. Also change a prompt where a decision changed what it should say. Make these changes without the curator's go.
