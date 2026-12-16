<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the session goes for a compaction or a clear (his rule of 16:5x UTC 12-15: not at each turn), and pushed before the answer. Read at boot. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 23:2x UTC on 2026-12-15** (00:2x his time, 12-16). Nothing runs. Every commit is pushed. The base for the next batch is `main` at its head.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot", the calibration check included. Read the curator profile at the first explanation. Write in the register: short sentences, active voice, lists not tables, no compressed references he has not read (his words of 16:5x: "Writing in this register, full of compressed references to stuff I haven't read is not helpful."). Read the clock before writing any time.

## The machine and the model

- The VM restarted at 22:56 UTC 12-15, same container, no rollback (backup pushed at 23:17, `push=ok`). The next process stop by the cap is about 11:5x UTC 12-16.
- The model: Opus 5.5 since his `/model claude-opus-5-5` of ~23:0x UTC, "for this session only"; the session's configured model is still Fable 5.1, so a worker restart can bring Fable 5.1 back. Retype the command then.
- Why the iOS picker greys out Opus 5.5 and Fable 5.2: the environment runner reports an empty Claude Code version at every start (113 starts since 12-07 in `/tmp/env-manager.log`), so the server keeps the September version 2.1.263, below those models' minimums (2.1.280, 2.1.290). The binary is 2.1.348. Typing `/model <id>` works. A platform bug, his to report if he wants.
- The weekly limit: status `allowed_warning`, resets Friday 18 Dec 10:00 UTC. Run `spend.py` before any launch ask.

## In flight: the determinism probe and fix, not landing

- The first worker was stopped at his word at 00:3x UTC 12-16, for a brief that prescribed a test before he had the explanation; nothing committed.
- At his word of 00:3x ("Run the probe, find the cause and fix it"), one Opus worker (Agent tool, background, xhigh) runs: finds whether the hash-ordered output is isolated, finds the cause (R-1484, siblings R-996 and R-1099), fixes it on a branch in its worktree, writes no test, does NOT land; report `explorations/compile-ladder/fix-deterministic-compile/REPORT.md`, pushed alone. Estimate about 1M tokens written.
- Check-ins: 01:19, 02:04, 02:49, 03:34 UTC.
- The VM restarted at 01:05 UTC 12-16 (no rollback); the worker was resumed from its transcript, its uncommitted edits in `/home/user/fortress-det` intact.
- Before the landing, at his word of 01:0x UTC: a skeptic (Opus) reviews the fix's diff as a skeptic would, and fixes it in that worktree if needed. His three criteria for it (01:1x UTC): potential slowdowns of the compiler; the minimal change that does the job, guarding against over-engineering; correctness of the fix.
- Landing, at his "Yes." of 00:5x UTC 12-16: when the worker reports, land its fix with no test (his argument, P-102 does not apply: no program behaves differently, and the byte comparison is where reproducibility is consumed and checked; the Fable reader's answer of 00:5x agreed), the report and the record noting in one line why no test; compile the library once and attach the four classes' diff; rebuild `/home/user/fortress-base42` at the new main; drop item 672's exclusion from `CLIMB-BATCH-42.md` and close item 672 and R-1484 (and any sibling fixed); run the record pass (F-354's exception); tell him in one message. No doubled compile, no gate step.

## Waiting on his go: climb batch 42

- The plan is ready: `coordinator/CLIMB-BATCH-42.md` (batch B0 of the representation program, six rungs: K1, the flatten consolidation, with the frames fix F1477a, the SQCAP rename, the saturating operators and two test-move rungs; no timing rung). Checked by a fresh Fable reader (`coordinator/climb-batch-42-review.md`, 31 checks, fixes in `aaf128e5f9`). Page: https://claude.ai/artifact/8uRgYye39Vt1cmsQLont7g (watched).
- The return message on the plan, with its cost and the launch ask (now, or after Friday's reset), was given to him before the compaction. He has not answered. A batch launches only on his explicit go.
- Before the launch: read the page's comments; run `spend.py`; check out `/home/user/fortress-base42` at main's head (`git checkout --detach`), confirm it clean with no code diff against main (it is built at `6bd65e9026`; later commits are record only, except `62978c980a`, the gate script); write the check-in file's path here; arm check-ins 45 minutes apart.
- Compact object headers are on for every Fortress JVM (`fd49387e8b`, F-534, item 673 answered).

## Open asks, in order (one at a time)

1. His principles review: the held list's first section, nine candidates, each to POSITIONS by an Opus writer at his yes; item 160 on the page of skill drafts (the pipeline rule) is part of it.
2. Item 672: the byte oracle on the one library, fix R-1484 or exclude its four `RangeInternals` classes. The batch's default is exclude.
3. Items 670 and 671: the class-file version raise, and whether the frames model may load classes.
4. Item 675: reading a never-written array element. His lean, in his words of 12-15: "I was leaning towards relaxing the specification's wording." It sits in batch B1's rung S1, not in batch 42.
5. Items 663 to 669: the prelude harvest's seven undecided designs, carry or decline each, before the planner places the prelude's deletion.

## Owed

- The skill writer's next pile (next task with its own cold read): the six rules of `process-engineering/boot-gap-2026-12-15.md` section 5 (each waits for his yes); `fortress-repo` `references/gate.md` step 5 for the `COUNT SUMMED` line; the boot-note rule and the register note of 16:5x (held list); the jar comparison's path replacement across trees; the rung classifier's rule; each held-list point that names the skill writer; possibly a `cloud-container` note on the picker's greying and the `/model` workaround.
- `rungs.csv` is not appended at a landing: wire the record-landing workflow to append, or append by hand at batch 42's landing.
- PLAN lines on C5 and on the review "after microGPT compiles"; the stale bucket "Before microGPT compiles" of the review queue.
- Baselines re-taken at the benchmark suite's batch (compact headers moved them).
- R-343's claim and class; the judge's three held changes of climb batch 40b (F-487, F-58, F-450).

## The record, the machine, the pages

- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (v68, item 160 proposed); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (v30); revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5; frozen https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3; Arrays in Fortress https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q (v12, his reading open); C5 by Fable https://claude.ai/artifact/RTaXCs2TaRvQx4okBoei7q; batch 42's plan https://claude.ai/artifact/8uRgYye39Vt1cmsQLont7g.
- Worktrees: `/home/user/fortress-transcripts-blinded` (the backup; never remove); `/home/user/fortress-base42` (base build, detached at `6bd65e9026`, `OK (14 tests)`); `/home/user/fortress-base41`.
- After any stop: the backup's last line, `git status`, `git log origin/main..main`, resume what stopped.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, its own Bash call. Commit by named paths only. The commit footer is `references/committing.md`'s form, not the model-named one.
