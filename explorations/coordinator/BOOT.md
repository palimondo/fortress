<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. written whole by the coordinator at 16:31 UTC on 2026-12-24, before the compaction that the curator ordered as he left for Christmas evening. -->

# Boot note

**State at 16:31 UTC on 2026-12-24** (17:31 his time), context 615K. `<scratchpad>` is `/tmp/claude-0/s/942566632896/scratchpad`.

## He is away, with his family, and trusts the session to go on

His words, 16:2x UTC: "I now really need to go and have Christmas with my family. Do you have enough to run on your own? I think you should write things down because you are at 611k tokens. You see that I haven't finished the recovery from the wall of text spiral. I just have to trust you. So please write down everything you need and I'll [compact] you and you carry on from there. And yes, you can run whatever pilots you need before you do the big run. Make sure you are doing the right job first. Have it also be reviewed by Fable. That's a standing order for large, expensive runs."

So, without him:
- **Pilots of the index: yes, whatever is needed.** The big run (the whole conversation marked) after them and after a Fable review. At most 20M tokens, the figure that he had when he gave the go.
- **Standing order: every large, expensive run is reviewed by Fable before it starts,** from his words, on whether it is the right job. (To the skill writer: `after-run2.md`, item 31.)
- **Climb batch 45: a standing go** for its runs (15:22 UTC).
- Send nothing but: a hold, a run that ended with its result, work that waits on his go. No running commentary.

**When he comes back:** he was reading back turn by turn and hadn't finished; the points are on the held list. He takes up quotes in his own order. Hold, answer short, one subject in a message. Don't greet him with a wall of results.

## The main thread: the index over our conversation

Everything is in `<scratchpad>/two-studies-on-blocks.md`, his words with each step; a copy as of now in `process-engineering/workbench/evidence/index-2026-12-24/PLAN-OF-THE-INDEX.md`. Read it whole before any step. In short:

- **What it is, in his words:** "we are trying to build a semantic index using the workers by annotating the conversation and its points with a standard vocabulary that you can query using scripts and then get back relevant parts." Scripts then build the context for an agent that only thinks: `context.py` (cases), `episode.py` (an episode as the order of its moves), `questions.py`, all beside the plan. No study searches the talk.
- **The tokens go into the marks that no script can make; interventions and studies come later** ("That's not time critical").
- **The four uses, later:** corrections, decisions (his way of working, recovered from whole episodes; first find `WAY.md`: nine moves, no fixed order, thin), agreements ("aligned in the chat, falls apart when built", with the fullness of the context), owed (the inventory check as a query; he confirmed its reading). And his spiral (how far back he quotes).
- **Six layers so far,** the last three with his yes, "and probably more": points with kinds, ties, episodes with free subjects; whether a message got across, how the coordinator knows what it states, names really explained.

**The order of the steps,** each by workers, none by the coordinator itself:
1. **Requirements: done,** 18 queries, `<scratchpad>/index-requirements.md` (copy beside the plan's); the text for him to hear is the result of run `wf_9c1e911a-38e`. He was told that he sees them before anybody makes the vocabulary, and left before. So it waits for his return, with its one question: by "the requirements for the job", did he mean what he wants to be able to ask, or what each reader has to find and mark, and how reliably?
   **Steps 1 and 2 go on by themselves since 16:31 UTC:** workflow `the-vocabulary-of-the-index`: Fable 5.1 holds the queries against his words in his place, an Opus worker makes SCHEME.md and PILOT-PLAN.md on `wip/reading`, two critics attack them, one worker mends. Its run ID: `<scratchpad>/batch45/checkins.txt`.
2. **The scheme:** one Opus worker, from the queries back. A field stays only if a query needs it. Names and definitions from the standards' own texts in `<scratchpad>/vocab/` (ISO 24617-2, chapter and draft of 2019; Graesser and Person 1994; IBIS; questions-options-criteria), our own names only where none has one, marked as ours. Several functions for one passage, one in each dimension ("multiple tags"). It starts from the mended reader on `wip/reading` (`c1d7c5e6a2`: READING.md, TRIAL.md, reader.py). Beside that, the marks need: one question for each mark; the range holds the whole wording; a rule for "about the way of working".
3. **The pilot,** on one and the same text for all, compared **by list price, not raw tokens** (his rule): big pieces against one turn at a time and sizes between; Haiku medium, Sonnet low and medium, Opus low; the same question asked twice of one model; Haiku with a checker; every layer; two different readers for the agreement on each new label. A part of September too. Known so far, by price with Sonnet medium on big pieces as 1 (83 % of the known points): Opus low 2 (93 %), Sonnet with two questions 2.3 (91 %); one turn at a time, on other points: Haiku medium 0.2 (93 %, half the turns), Sonnet low 1.9 (95 %), Opus low 3.8 (99 %). Ties need Sonnet at least: Haiku closed open points (40 to 187 wrong ties against 2).
4. **Fable 5.1 reviews the whole** (requirements, scheme, pilot, the run's script and cost) from his words: is it the right job? As a Workflow agent, `claude-fable-5-1`.
5. **The big run,** marks only, heavily parallel (about 15 sessions at once carry, 165 MB each, beside the batch's builds: look at the memory first), newest first, with a hard stop at 20M: from `<scratchpad>/one-reading-parallel-2.js` and `reading-budget.py`, rewritten to the scheme and the pilot's choice; its stages for studies wait. New lenses stay on trial (git-ignored) until he makes them permanent.
6. Then the marking of each new turn in the background (his idea; Sonnet low, about 2 cents a turn), as a proposal to him, not switched on.

## What runs

- **Climb batch 45, run 1 of 2,** `wf_07d73956-493`, task `wm5v1u1k5`, launched 16:14 UTC, thirteen rungs on four lanes, estimate 16M tokens and ten hours. Check-in file `<scratchpad>/batch45/checkins.txt`, notes `batch45/notes.md` beside it. Resume, if it stopped: the same script with `resumeFromRunId` and args base `4b11603bae6703ddac9afdf65a2d5bc0f7fd4105`, baseBuild `/home/user/fortress-base45`. From its gather to its push nobody changes the main tree. Then run 2: E and J, the probe session's finished patches (`explorations/compile-ladder/plan-45/manifest/take-probe.sh`), K as filler; P waits for his word on P-58 (notes).
- **The record's landing** for climb batches 43, 44 and 44b, `wf_247ff986-ebd`, launched 16:01, args batch 44b, base a45ec22ded, landing 8e093244db. It writes FACTS, POSITIONS, PLAN, the review queue and `fortress-repo`: write none of them meanwhile. The sessions `fortress-landing-44b-…` are its writers.
- **The workbench: done,** `16ff6bf6e4` on `main`, 17:01 UTC: the step after the backup only appends, pages are no longer stored (`workbench.py --page ID`), `files` without program calls and doubled times. The real base is over (`63c4faba6b`). To see once: lines appended to the conversation, in `.backup.workbench.log`.
- **The probe session** (`git show origin/probe/session:explorations/coordinator/PROBE-STATUS.md`): works through its list by itself.
- Check-ins: 16:35, 17:20, 18:05, 18:50 UTC (IDs in the check-in file); arm more, 45 minutes apart, for the batch's length. The last process stop was at 15:39 UTC; the next may come at about 04:40.

## After the record's landing

1. The skill writer's one task: `<scratchpad>/batch44/after-run2.md`, items 16, 26, 28, 29, 31. The first three rules of 16 wait for his yes to the words. Then both pages.
2. A review-queue item on P-58 (batch45/notes.md). For him, when he is back: microGPT under walk took 151 s at the last landing, over his 120.
3. `probe/names` is in the batch (rung N); its record corrections with it.

## What went wrong today, so that it doesn't go on

- **237K of context in 47 minutes, 5K of it his words.** I read plans, reviews and papers myself and passed the hook with "the curator waits" in 15 of 23 turns. He expects clones: answer first from what I know, a clone brings the rest; everything of the batch goes to clones; the coordinator makes the launch only.
- **Aligned in the chat, fallen apart in the plan:** lenses that repeated the marks, studies as workers that search; both found by him or by a critic, not by Fable. Hold a plan against his words before showing it.
- Names coined by a worker passed on as if they were a standard. Say what is ours.
- Costs: name them by price, and say when a figure changes (the batch: 16M, not the 10M named; told him).

## Machine, pages, push

- Disk 21 GB free. Backup `push=ok` 16:29 UTC. Model Opus 5.6, effort `xhigh`. Budget: 54 % at 15:10 UTC; resets Friday 12-25, 10:00 UTC.
- Pages: skill drafts, version 83, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr ; `fortress-repo` changes, version 51, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P ; the checker https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm ; revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 ; inventory https://claude.ai/artifact/6sPixpRjnnXVUCEW9fgx3k ; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q , to be published again for its moved links.
- Push, in a Bash call of its own: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`. Footer: `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name.
- With him, not to be pressed: item 711 (a computed constant at a program's own number type), P-194's back-references, the hook on the context's size, the review queue, the drafts of skill rules, the four points on the workbench not talked through. He prefers a `/clear` to a compaction, once nothing of this session runs.
