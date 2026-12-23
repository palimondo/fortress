<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole only before a compaction or a clear (coordinator SKILL.md, "The boot"), and pushed; this one was brought up to date by a copy of the coordinator after climb batch 43's first landing. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 13:45 UTC on 2026-12-23** (14:45 his time, CET). Climb batch 43's run 1 has landed and is pushed (`c6a052e766`, 09:46 UTC): six rungs, every suite green, step 7 495 of 495, the checker count and the distance 0. **He is awake and reading back turn by turn since 07:29 UTC, and has not said that he is done.**

**13:1x UTC, 12-23, the curator's order:** "Before I give you the go for launch, I want the process for running the workflows to be improved." So run 2 of climb batch 43 waits for the talk on the workflow and its changes. Before that talk: an inventory of the conversation since climb batch 42's run 2 landed (12-19 16:37 UTC), topics with what is decided, open, corrected and lost, tied to the probes and their reports. The inventory is made (13:40 UTC). He was away from about 11:00 to 13:1x and has not read the coordinator's messages of that time.

**13:2x to 13:3x UTC, the custodian's rule** (P-210): the team's unfinished code stays; where the revival's design would replace one of the team's, he sees both and judges. The fortress operations (the store of components) are open again, with no date, and no reason to hold run 2 back.

## How to answer him now

- **Hold, and answer to the need.** His sign 🧱📚🌀, or his quoting older messages, means that he is reading back. The study of the day (`process-engineering/text-spirals-2026-12-23/REPORT.md`) says what each kind of remark needs: an order, a stop or a correction is done at once and said in one line; a short question gets five lines at most; a thought is kept in one line; nothing new is asked. 🧱📚🌀 means "hold until I say I'm done", as told him at 08:11.
- **Launch a batch or a run only on his explicit go that names the launch.** The coordinator launched run 1 on a remark, and he was angry with reason. Climb batch 43's run 2 needs such a go too; the go of 03:07 UTC no longer counts for it.
- His points of the day, by the talk that takes each: `HELD.md`, "Held in chat (2026-12-23)".

## In flight (Agent-tool workers, Opus; a compaction leaves them running), at 13:45 UTC

1. **The comparison of the two designs of the disk caches,** a new Opus worker, since 16:57 UTC, by his word of 15:16 that another worker writes it "after both are done": `explorations/reviews/cache-designs-compared-2026-12-23/REPORT.md`. He chooses by it. The team's design is built: six patches with tests, `explorations/reviews/component-store-design-2026-12-23/NOTES.md` (`902913cfd2`), tree `/home/user/fortress-store2`. Its author's question for him goes with the comparison: when a library is compiled again, does a linked program keep the old one (the team's text) or take the new one (today)? And our own repair's patch 0001 names a field `BUILD`, which the harness reads as a command: to be renamed before it lands.

2. **The checker's speed, phase 2: the optimization built as patches,** `a2b7e3d7a24431d1f`, Opus, since 15:41 UTC, after he read the analysis; branch `probe/rational-compile`. One message when its steps 1 to 3 stand, then its report's new section.
3. **The gate's last step in one JVM, built, with the compiler's leaks fixed,** `a68fc94d21907bf9f`, Opus, since 16:45 UTC, at his yes in the talk on the workflow (`HELD.md`); branch `wip/step7-one-jvm`.
4. **Did rungs whose brief carried a finished patch run faster,** his question of 16:57 UTC, from climb batch 38 on: a reading worker, `explorations/reviews/prebuilt-rungs-2026-12-23/REPORT.md`.
5. **The batch workflow rebuilt by the talk's decisions** (the study's section 8): the agents' instructions in files, a judge with common sense, what runs again after a repair, the record beside the gate, the small ones; `ac7a3651bcab55185`, Opus, since 17:04 UTC, branch `wip/workflow-2026-12-23`, nothing on `main`. It names trials of the Workflow tool that the coordinator runs.

Done today: the trial of step 7 in one JVM, 52 minutes to about 15 with the same verdicts (the workflow study, section 10, point 10); the review of run 1; run 2's plan; the analysis of `RationalTest` (`explorations/perf-probes/rational-compile/REPORT.md`, on `main` since `1abc4e0540`); the 19 files back (`54323c51ee`); the harvest of the team's repository, with the comparison of the disk caches for his judgement in its section 1 (`explorations/reviews/repository-harvest-2026-12-23/REPORT.md`; its work folder `/home/user/fortress-harvest`, `54323c51ee` with run 2's seven patches applied and built, serves the refit of `patches/0004`); the harvest of the 17 small files (`explorations/reviews/unused-files-harvest-2026-12-23.md`); the skill rule on the team's code (`ba3bbf8617`); the points of the inventory that needed no word of his (A4 is now review-queue item 716); the inventory of the conversation (`process-engineering/conversation-inventory-2026-12-23/`, page https://claude.ai/artifact/6sPixpRjnnXVUCEW9fgx3k).

Check-in armed: 17:33 UTC `trig_01SSRUjea4coCXLsdXVtiwbo`; arm the next each time. The next process stop: after 01:00 UTC on 12-24 (12 to 13 hours after the VM's last restart, 14:38, inferred). The backup keeps an old copy when the live file is cut at its head, since 14:2x UTC today (`ff6f255a41` on its branch), and the month of 11-07 to 12-07 is back. Its push fails when a headless session's Stop hook starts it (that session's proxy dies with it, inferred), and the next run pushes the rest.

## Next, in this order

1. He reads the inventory. Its list "Found in no plan and no list" is to be worked off: what needs no word of his, by a worker; the rest is in the lists below.
2. He judges the two designs of the disk caches, on the new design probe. **The file beside a cache entry is called a fingerprint, by his word of 14:39: "Fingerprint so that we keep the meaning of the record."** So the patches of run 2 (`CacheRecordsJUTest`, the `.rec` files, their comments), section S and every later text take that name; "record" is the project's memory alone.
3. **The talk on the workflow has begun** (16:3x UTC), one decision at a time, combined with the planning of the next batch. The workflow's part is decided (the study's section 8) and being built. Next: what the next batch holds (`HELD.md`, "For the talk on the workflow").
4. **The rehearsal before the launch, by his yes of 16:5x UTC on 12-23:** when the pieces in flight are finished as patches (the caches in the design that he chooses, the checker, the gate's last step with the compiler's leaks and R-1668), one worker puts them all on one tree on today's `main`, each patch a commit of its own with its tests, builds it, resolves the collisions, runs their tests, and writes tests for the places where the pieces meet; in the run each rung then has its worker (test first, patch) and its skeptic, as today (his word of 17:2x UTC). Open with him: whether climb batch 43 closes with its run 1 and all this is climb batch 44 (the coordinator's proposal). Then the launch, on a go of his that names it. For our own cache repair, if he chooses it: `patches/0004` is refitted by deleting the three `depends` lines by hand (the harvest's section 1.8), and a new base build is needed, since `/home/user/fortress-base43b` and `f39d660f13` are out of date.
5. After that landing one record-landing workflow for it and for climb batch 43's run 1, then the revival page. Nothing of the record is brought in line with run 1 before that: `climb-batch-43/RECORD.md`, "Left for the coordinator", lists it.

## Waiting on him, one at a time, after his reading

- The go for run 2, which names the launch.
- The talk on the workflow, how and why (`reviews/workflow-redesign-2026-12-23/REPORT.md`; its section 10 is of today). No change of the workflow lands before it.
- The talk on tooling, with the spiral study's four decisions, the hook for his quotes, the technique of correcting an agent at work, and the review of the conversation for promises.
- The two number cases, items 713 (`n SEQV 7`) and 714 (the ten pairs of number types, and now generic code), in one message with cases (`perf-probes/generic-equals/REPORT.md`, section 15).
- The planner's fourteen points, `CLIMB-BATCH-44-notes.md`, section 1.
- The page of skill drafts, changes 210 to 214 and draft 219 (version 80; 219 is the rule on a leftover that the team made); `model-check.sh`'s small change; review-queue items 711, 710, 675; 702 to 705 held.
- The removal of the worktrees `fortress-cacheprobe`, `fortress-checkerprobe`, `fortress-sizeprobe` and `fortress-wordprobe`, only at his word. `fortress-base42d` and `fortress-base43` can go once nothing needs them; the rational probe may use `fortress-base43`.

## The aim (his words)

- 12-22, 16:33 UTC: "We need to put in known fixes like the checker, and you need to ask me those review queue questions."
- 12-23, 03:17: "I just wanted to continue probing and planning with you and not be waiting half day until [we] can launch that next tranche."
- 12-23, 03:20: "We [had] the goal to use up the [quota] until Friday. We are balancing the time remaining with spend on good work." The week resets on Friday 12-25, 10:00 UTC. Good work, no idle checks.
- 12-23, 07:30: "You run all preparatory work from held task as you see fit. Go."
- 12-23, on the checker: "Checker should be able to handle this in under a second! We must optimize that part thoroughly".

## His rules of 12-22 and 12-23

- **The copy goes first, unasked.** A context or usage screen is a note: "noted", unless he asks.
- **Do not ask him again for a rule that he has given;** before a sign-off, show him the whole rule in plain words, with short cases, and where the coordinator went beyond his words.
- **Before a thing is removed, find out why it was made.**
- **Both paths must give the same answer** (P-209).
- **No compressed line.** A line that he cannot understand alone is not sent.
- **Search the index first; fix now what can be fixed now; tests cost.** No whole suite in a probe.
- **A program near a limit of the gate is told to him** as a point of its own.
- **A doubt about what he meant means: ask, do not act.** But do not overcorrect either: one word of his changes the one thing that it names.

## Machine, pages, push

- Weekly quota 9 % at 18:4x UTC on 12-22. Model Opus 5.6. The VM restarted at 03:30 UTC on 12-23; the backup is sound since. Disk 20 GB free.
- An agent's wait is under 240 s and alone in its message; a sentence does not hold Opus 5.6 to that, a refusal in the waiting function did (`reviews/workflow-redesign-2026-12-23/evidence/08-tokens-and-waits.md`).
- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 80; 215 to 218 landed on 12-23); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 49; changes 346 to 351 are new to him, and he has not been told of them or of 215 to 218: one line, once he is done reading); the checker https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm, which he is reading (it still says that the repair is not in the tree); revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q, to be published again for its moved links.
- Push, in a Bash call of its own: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`. Footer: `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name.
- The coordinator's transcript of 2026-11-07 to 2026-12-07 stands in the backup beside the live one, `….until-2026-12-07T17-38.jsonl.parts/`.
