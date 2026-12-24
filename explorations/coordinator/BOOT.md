<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole only before a compaction or a clear (coordinator SKILL.md, "The boot"), and pushed; this one was written by a copy of the coordinator at 05:45 UTC on 2026-12-24, when the curator asked for a compaction and then a brainstorm on the week's budget, with a batch running. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 06:35 UTC on 2026-12-24** (07:35 his time, CET). **Climb batch 44's run 2 runs since 03:09 UTC.** Load `references/batch.md`, "While it runs", before anything about it.

`<scratchpad>` below is `/tmp/claude-0/s/942566632896/scratchpad`.

**The brainstorm on the budget** goes on (the section below, and "The open threads"); the two copies' answers of "What runs", 3 are given. His words, about 05:40 UTC: "We need to find useful spending target. We have a day to reset and more than half the capacity. I don't want it to go to waste. Compact now and brainstorm how to take advantage of the budget next?"

## The open threads

His words, 06:5x UTC on 12-24, on what this session does while the batch runs: "we are now spinning many ideas, and I just don't want to fire and forget about everything, so we need to keep organizing ourselves. This will be the main job of the session while the climb batch runs. … The goal here is not to lose the ball." So this list is kept current, each thread with what it waits for, and shown to him when something moves. From the gather's start to the push it is kept in `<scratchpad>/threads.md`.

1. **Climb batch 44, run 2:** runs ("What runs", 1).
2. **The specification without mentions of the ledger** (his go): cleaned on `wip/spec-no-ledger` (`75830a11e9`); it lands after run 2, when I tell its worker `ae22f501565e33b6b` (`batch44/after-run2.md`, 6). The words for the skills, the roles and a guard are with the skill writer (`wip/skill-words`), with the points on copies (thread 11), and land right after (item 7 there).
3. **The project's memory on one page, and the map of the outstanding work:** the session's main thread. The history of the earlier efforts and 28 test questions are on `main` (`explorations/reviews/project-memory-2026-12-24/`). The problem on one page went to him at 07:0x UTC, with the way: three Opus workers design both from the problem and the raw material, without our plan, facts and skills; fresh sessions answer the questions with the page alone, with the page and his decisions, and with today's boot; he chooses. Each design needs a size limit that a tool holds. Waits for his word on the problem page.
4. **A second cloud session:** he has one ready, "Fortress Revival 🔙🆙" (`session_01DVPMEiwBWTwQy19cfnL7dd`, 8 October, never updated since; its last summary says that it left uncommitted edits in place: look at them first). His view, about 07:03: each session writes its own backup branch, as the plan has it, and the open question is how two overlapping coordinator conversations stay cleanly apart in a search, or whether the branches are merged from time to time. My proposal, with him: only this session coordinates and writes the record; the second works to a brief and hands over a branch and a report; its transcript branch is fetched into a folder of its own beside ours, never merged, and each find names its session. Waits for his go.
5. **The clean-up batch:** 18 rungs proposed; the probe of names runs, the others wait for processors. Waits for the probes, then for his go.
6. **The unboxing design against today's code:** an Opus reader, not Fable (his word). Not started.
7. **The skills down to principles, with a small comparison:** waits for what he finds on prompting Opus 5.6.
8. **Opus at a lower effort:** a trial on a text job that can be checked. Not started; may ride on thread 3 or 7.
9. **A tool or ad hoc scripts for looking things up in the transcripts:** a small test with known answers. Not started.
10. **The architecture:** one document of today's, the migration to the new one. After the map.
11. **The rule of copies:** reviewed and told; its points are with the skill writer (thread 2).
12. **A study of the coordinator's failures** (his ask of 08:40 UTC: "Thorough, systematic, design a study of this. First, tell me how it would work, then I'll give you permission to launch"): the design went to him in chat: collect the corrections from his messages since 8 September, each period read twice, at two efforts; the facts of each case; good cases of the same kind; two separate sortings, then counts; a stop with the kinds on one page; then replays of real moments with one thing changed; only a remedy that changed a replay goes in. **Steps 1 to 4 run since 08:44 UTC, on his "Yes"**: an Opus lead with readers of its own, branch `wip/failure-study`, worktree `/home/user/fortress-failures`, result in `explorations/reviews/coordinator-failures-2026-12-24/`; he was told 8M to 12M tokens. No replay before he has seen the kinds on one page. When he has its result, the 31 lines "For analysis" leave the held list.
13. **A model of how he decides** (his ask, 08:41 UTC: "try to extract like a model that you could unburden me from these and perform the same tasks before I have to do it myself"), from every place where he does process engineering or a post-mortem. Thread 12's readers collect his questions with their times in a file of their own; the analysis and its test (hold back real messages, let a fresh session say what he would ask) wait for his go.

## What runs

1. **Climb batch 44, run 2** (44b, ten rungs): run `wf_3cc86150-4f0`, task `w7154pvxn`; launch commit and base `04d3f8648bf544997bdd94b8f5998a21de3726ff`; `baseBuild` `/home/user/fortress-base44b`. At 05:44 UTC W, B, G, A, F and M had their worker's result, Z, E, K and P were at work, and no skeptic had started. Landing not before about 10:00 to 12:00 UTC (my reading; the plan said seven hours).
   - Look at it with `<scratchpad>/batch44/check.sh wf_3cc86150-4f0`. From the gather's start until the push, nothing changes in the main tree, this note included.
   - If it stopped: the manual, `climb-batch-workflow.md`, "A resume": `resumeFromRunId`, the script of the launch commit, the same `base` and `baseBuild` to the letter.
2. **`a31e29345c45f5b59`** (Agent tool, Opus): the probe of one encoder and one decoder of the compiled names, for the clean-up batch; branch `probe/names`, at `nice`, one JVM at a time.
3. **Two copies of the coordinator, launched at 06:34 UTC at his ask, for answers that he waits for.** Each writes its answer into a file too; give it to him in chat when it is there, one message for each, in the copy's plain words:
   - **`a855cb40326898482`: the name and the description of a climb batch.** His words: "practice for naming or giving a description to the climb batch has slipped again. Please identify how we did it last time when we were discussing this. It was, I believe, around the climb batch 24, or shortly before. And then write it into the coordinator skill so that it doesn't slip again. (Clone job)". It works in `/home/user/fortress-naming` on `wip/batch-naming`; if run 2's gather had started, that branch waits to be merged after the push. Answer: `<scratchpad>/batch44/answer-naming.md`. Then its page item (skill drafts).
   - **`af68916e5cfba0c73`: what run 1's skeptics improved.** His words: "from run 1, what did the skeptic do after worker landed the prepared patch in ~21 minutes, for another hour and half. What improvements did it do?" Answer: `<scratchpad>/batch44/answer-skeptic.md`.

Run 1 landed: `71839ed1d2`, 03:00 UTC; its review is `explorations/reviews/batch-44-review.md` (`f8106a74d7`). He was told in the message of 03:1x UTC.

## When run 2 has landed

The list is `<scratchpad>/batch44/after-run2.md`:

1. The steps of `references/batch.md`, "The landing": the tasks swept, one Opus review.
2. **One** record-landing workflow for climb batch 44, both runs, and for climb batch 43's run 1 (`climb-batch-43/RECORD.md`, "Left for the coordinator"); its input also run 1's review, with twelve rows that have no line on PLAN, and the fork `give(hh, true)`, filed with half its case. Then `rungs.csv`; items 713 and 714 close, with P-165's new words.
3. At run 2's gate, compare microGPT's quick checks with run 1's: the general `=` has a longer body.
4. Worktrees to look at before they go: `fortress-base44`, `-store2`, `-harvest`, `-rat-work`, `-geq`, `-rehearsal`. The four of `cacheprobe`, `checkerprobe`, `sizeprobe` and `wordprobe` only at his word.
5. One short message to him; at a failure at once.

## The next batch: the clean-up of the compiled path

`explorations/reviews/cleanup-batch-candidates-2026-12-24.md` (`7233c19750`): 18 rungs in three runs, seven probes, a map of what edits the same methods. It starts only on his explicit go. One question is his, item 711 (does `3 + 4` count as a written number for a program's own number type too, and does a type's range come from its own declaration), in plain words in the report's section 4. One thing to tell him before the launch, not to ask: P-58's step "at the parse" moves inside the compiler. After it the unboxing, which starts with the table of representations. The benchmark suite is designed with him before any speed work on programs.

## For the brainstorm on the budget

**The numbers.** The week resets on Friday 12-25, 10:00 UTC (11:00 his): 28 hours from this note. His screen: 41 % used, Fable 3 %. Counted over all transcripts since 12-18, 10:00 UTC, each message once, input and cache writes: 242M tokens written, so **1 % is about 6M**; Fable 4.4M, so 1 % of its own limit is about 1.5M. About 350M are left. The best day so far, 12-23, wrote 78M. So one container cannot use it all: its four processors are the limit while run 2 runs, not the tokens. What needs no processor is reading, judging and writing. A Fable token also counts three to four times on the common limit (`references/delegating.md`).

**What would make room.** A second cloud session has four processors of its own (`mcp__Claude_Code_Remote__create_session`). It could run probes, or a batch's lanes, beside this one. Only his word starts one.

**Candidates.** (P) needs the processors; (go) needs his go.

- **The clean-up batch's probes 6, 1, 2, 5 and 4, each to a whole patch** (P): the way to a clean-up batch that starts tomorrow and applies patches. About 1M to 3M each. Probe 6 can start once run 2 is in its gather, 1 and 2 on run 2's gathered tree, all of them at once in a second session.
- **Fable reads the representation design against today's tree** (go): `explorations/representation-design/`, 325K characters in six documents, written before the store, the `DeclarationChoice` module and the numeral rule. It is what the unboxing is built on, and a fault found now costs a page, not a batch. 2M to 5M Fable; two judges apart, or one judge for each document and one for the whole.
- **Fable judgements on questions that are open and small** (a cross-area question has a go in advance): what the library's closed trait of whole numbers, `AnyIntegral`, should promise (P-44, P-165; what a program's own integer lacks: F-597); `=` on tuples of any length, which he wants designed (R-923); `<` between two numbers by exact value (the study of `=`, its section on `<`); item 711's evidence, for his answer. 0.5M to 1.5M each, after an Opus worker has gathered the sources.
- **The skills made small again:** he called it overdue on 11-02 and 12-19 (`HELD.md`): `fortress-repo` holds 262K characters and `coordinator` 116K, without their source maps; principles in place of cases, by the method of `references/skill-rewrite.md`. 5M to 15M, no processor. A rewrite of `coordinator` waits for his yes to its words; `fortress-repo` doesn't.
- **The specification freed of the ledger's rows** (`HELD.md`, 12-01: "Desinsectization. Like no bug mentions in specs"): 118 lines of `Specification/` name a row or the ledger. About 1M to 2M; only the examples' check needs a processor.
- **The benchmark suite,** designed with him: the evidence is `reviews/jvm-benchmarking-method-2026-12-14.md`. It needs his time, not tokens.
- **After run 2:** the post-batch review and the record landing, about 15M to 25M by earlier landings (my estimate); that comes in any case.

## Decided: ask nobody again

- **`=` between two numbers that no type holds:** it compares the exact values. The second Fable review recommends it, and he gave it the default at about 00:30 UTC on 12-24 ("take its new default"). It is in run 2's rung B, with infinities and Euclid as a test. `<` stays an error, for a later batch. The study is `explorations/reviews/equality-across-types-2026-12-23.md`, the review `equality-across-types-2026-12-23/evidence/fable-review-2.md`. He was told all of it at 03:1x UTC, with the correction that on 6 November he had agreed to errors. At about 05:40 he asked where that report is: give him the links.
- The caches (the team's store, extended); a linked program keeps its library; `n SEQV 7` is `true`; one JVM for the gate's last step (P-150's exception).

## Waiting for him, one at a time, without a reminder

- The reports of the skill changes, one message (`HELD.md`, "Reports of skill changes"): both pages are up to date.
- Item 711. The talk on tooling (`HELD.md`). Items 716, 675, 710; 702 to 705 held.
- Drafts for his yes on the page of skill drafts: 210 to 214, 219, 231 to 234. `model-check.sh`'s small change.

## How to answer him

Short, plain words, one ask at most in a message, no item as homework. Settled things are not put again. A search is a copy's work. Nothing about the running batch unless he asks. He is awake now.

## Machine, pages, push

- **Check-ins armed:** 06:05 UTC, 06:50, 07:35, 08:20, 09:05, 09:50, all for run 2; arm the next ones 45 minutes apart. The last process restart was at 03:08 UTC on 12-24, so the next comes about 16:00 UTC (inferred).
- Disk: 19 GB free. Backup: `push=ok` at 05:21. Model Opus 5.6, effort `xhigh`.
- Pages: skill drafts, version 82, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr ; `fortress-repo` changes, version 51, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P ; the checker, version 2, https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm (one sentence still says that something "lands with" climb batch 44) ; revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 ; the inventory https://claude.ai/artifact/6sPixpRjnnXVUCEW9fgx3k ; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q , to be published again for its moved links.
- Push, in a Bash call of its own: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`. Footer: `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name.
