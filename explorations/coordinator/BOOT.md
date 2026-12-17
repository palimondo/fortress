<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole only before a compaction or a clear (coordinator SKILL.md, "The boot"), and pushed. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 03:5x UTC on 2026-12-17** (04:5x his time). Rewritten before the automatic compaction, the context at about 73 %. Nothing runs. Every commit is pushed; `main` at `9ebf30d829` or later.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool; take every step of "The boot", the calibration check included; read the curator profile at the first explanation. Register: plain short sentences, no compressed references he has not read, no ritual words ("test first" as a badge). Before any test, check or measurement goes into a brief or a plan, answer the three questions (SKILL.md, "The standing goal"). Read the clock before writing a time. Put an ask to him only after the team's sources are worked through (held list, 00:5x on 12-17).

## The machine and the model

- VM restarts at 22:56 UTC 12-15, 01:05 and 00:42 UTC 12-17, no rollback. Disk: 27 GiB free; batch 42 needs 28 (remove the finished scratch worktrees, "Before the launch" step 8).
- Model: Opus 5.5 by his `/model claude-opus-5-5` "for this session only" (configured Fable 5.1); retype after a restart. The iOS picker greys models because the runner reports an empty Claude Code version (113 starts since 12-07).
- Weekly limit: status `allowed_warning`; resets Friday 18 Dec 10:00 UTC. He read 82 % at about 23:3x UTC 12-16; much spent since.

## Landed 12-16 and 12-17: the build is deterministic

- R-1484 (`808c6ef236`), R-1487 (`9aacbb04ca`), R-1488 (`45c00cbbf1`), the desugarer temporaries, folders in names, SourceFile, DSL binders (`406622cbf3`, `a0655dde47`): a component's class files depend only on its source (F-354). Left, reported: span text across two files, `PLACE_ORDER`'s absolute paths (`NAMES-SKEPTIC.md`).
- R-1485, varargs beside a plain declaration refused (`f3777331a8`). R-1486 not built: options A/B/C in `compile-ladder/fix-deterministic-compile/CRASHES.md`; check them against the sources before an ask.
- The adversarial review of colliding JVM names: `reviews/jvm-name-collisions-2026-12-17/` (four reports, four verified, `RANKED.md`, `SETTLED.md`: R-1491 and R-1113 are static errors by P-181). Rows R-1489 to R-1518.
- The dispatch edge-case suite: `reviews/dispatch-edge-suite-2026-12-17.md`, designed, reviewed and improved by Fable 5.2 (section 10); its later rungs in PLAN, "Work that can start now".
- Decisions: P-73 (box saturates, dot wraps, `BOXTIMES`/`DOTTIMES`; Steele's 2011 reversal a mistake); P-38 (a prelude piece moving into the one library must be correct). Skill: the three questions and the promise rule (`961ace7cb9` to `53c689dc43`); the batch workflow's test-first and skeptic prompts (`84f3077666`, his approved words).

## Waiting on his go: climb batch 42, sixteen rungs

- `coordinator/CLIMB-BATCH-42.md`: K1, F, S, B, M1, M2; H, E, T, L, G, D (the collision fixes); U, W1, W2, Q (the edge-case suite). About 12.9M tokens written, 15.1M with the reserve, 15.5 to 19 hours; 19 to 28 points of a fresh week. Launch after Friday's reset, at his explicit go only.
- Before the launch: the fresh Fable reader's check of the new and changed sections; steps 6 and 12 of "Before the launch" are stale (both fixes landed); disk cleanup; base42 at `059a990bb5` matches main's code (check `git diff --stat 059a990bb5 main -- ProjectFortress Library bin build.xml`); spend.py and the panel; the page republished (https://claude.ai/artifact/8uRgYye39Vt1cmsQLont7g); check-ins.

## Since 03:5x UTC 12-17 (before the compaction)

- P-195 (his): every floating-point rounding operator of the specification implemented; on the JVM by the exact software correction; the slowdown in the implementation's documentation, never the specification; hardware rounding for a later native backend. P-73's ⊡ (`BOXDOT`) kept as the specification's second spelling, at his word.
- The value-types overview: `reviews/value-types-overview-2026-12-17.md` (`c76aa113f1`), with receipts; Fable 5.2 reviews and improves it now (in flight at the compaction: check its commit on `main`; relaunch by the same brief if absent). Then put his open decisions to him one at a time, sources first: (1) C1's rows with a storage kind narrower than `int` from the start, the overview's recommendation (b); (3) a mixed-kind stored stress program; (7) the specification's ZZ8 to NN16 and `BinaryWord`; (8) Float16 and bfloat16; (10) byte input and output. File the overview's draft row (F-326's NaN flaw, shown by probe P1) and fix the stale citations it lists.
- Strings (`reviews/strings-in-fortress-2026-11-07.md`): `String` is stored and indexed in UTF-16 units, so `s[i]` can be half a character; the coordinator told him otherwise at 07:0x and corrected it. Its question 80 (code points or units) is unanswered.
- Attribution, his word of 07:2x: name a rule by its source (the specification's, the team's code, or his decision that adopts one); never "his rule" for the specification's.

## Running since 13:3x UTC 12-17

- The getter probe finished (`9d88e7c32d`, about 290K tokens). Since 14:1x UTC its same worker, resumed at his word ("launch it now", at 95 % of the week's quota), builds the prototype of its draft rung C in a scratch worktree: `prototype.patch` and `PROTOTYPE.md` beside `compile-ladder/plan-42/probes/getter-method-checking/REPORT.md`; estimate 1M to 2M tokens written. Its results go into climb batch 42's plan before the launch ("Before the launch" step 18).
- Since 23:1x UTC 12-17, the raise-to-69 probe, an Opus Agent-tool worker at `xhigh`, at his question whether the tree works at version 69 before batch 42 (review-queue item 670): the frames fix plus version 69 in a scratch worktree seeded from `fortress-base42`, every gate track, the atomic runs and microGPT compiled; report `perf-probes/frames-probe/raise-69/REPORT.md`; estimate 0.5M to 1.5M tokens written, one to two hours for the suites.
- P-196's two workers and the alias probe have finished; their reports are on `main`.
- Check-in armed for the reset, 10:00 UTC 12-18: "Weekly reset: start the post-reset work".

## Open, in order

1. Before an ask, sources first: R-1486's options; L1 (a local function named like a top-level function, refused on every path; the design's section 9).
2. R-1491: optional, whether he wants a rule that picks an instance; default the static error, which rung Q builds.
3. His principles review (held list, first sections), with the test-first reading of 00:32 on 12-17.
4. Items 670, 671 (class-file version, the frames model), 675 (A1), 663 to 669 (the harvest).
5. Skill-writer pile: the study's fixes 2, 4, 5 (`process-engineering/held-list-loop-2026-12-16.md`, his yes needed for 2 and 4); the held points that name the skill writer; `fortress-repo` `compiler.md:37` and `:51` after rung B.

## The record, the machine, the pages

- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (v69); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P; revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q; batch 42's plan https://claude.ai/artifact/8uRgYye39Vt1cmsQLont7g (stale: republish before the launch ask).
- Worktrees: `fortress-transcripts-blinded` (backup, never remove), `fortress-base42` (base build), `fortress-base41`; scratch, removable: `fortress-b3chk`, `-rv-cg`, `-rv-names`, `-vchk`, `-vloader`, `-vnames`, `-wloader`, `-dsuite`, `-dreview`, `-settled`.
- After any stop: the backup's last line, `git status`, `git log origin/main..main`, resume what stopped.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, its own Bash call; commit by named paths; the footer is `references/committing.md`'s.
