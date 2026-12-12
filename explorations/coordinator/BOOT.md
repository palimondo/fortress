<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 10:5x UTC on 2026-12-12** (11:5x his time). The session runs on Opus. He is here. He asked at 09:5x UTC whether to compact; it waited for climb batch 41's push, which came at 10:48 UTC.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot", the calibration check included. Read the curator profile at the first explanation.

**Write this note, the held list and every message in the register:** short sentences, active voice, no Claudisms, lists not tables. Read the clock before writing any time; take a past time from the transcript or a commit.

## His gos and decisions of 2026-12-11 and 2026-12-12

- Climb batch 41: his go, "go for batch 41 after the Fable review" (00:3x UTC). Launched 01:21 UTC, run `wf_d5f7e44f-2a1`; landed as `b8fccfd90d` at 10:48:17 UTC on 2026-12-12, pushed; the gate green at its first pass; distance 0, checker count 0, no crash; all six rungs approved by their skeptics, no judge; **all three microGPT programs compiled 7 of 7 against the one library at the commit stage's new step 0b** (APL 50 s, C4 40 s, C5 52 s, 143 s); walk 7 of 7 at 35, 30 and 24 s (89 s, a 2.30 GHz host).
- P-186 (one grain knob), P-187 (`drandom` and the pedigree into the one library), P-188 (`INVERSE` renamed `CONVERSE` everywhere), P-73 (the saturating operators before the switch-over), P-189 (05:5x UTC 2026-12-12: "I concur with the recommended option 3: Rename SYMMETRIC_PARTIAL to SQCAP everywhere"; batch 41's rung P built P-188 alone, so P-189's rename is PLAN's line for the next batch).
- The unboxing probes: his option 4 (measure before deciding) with probes for options 2 and 3 and the hybrid, Fable 5.2's plan, Opus probes: all done and merged. Then his "Fable 5.2 for that please" and "High would be sweet spot" for the page's pictures and the bounds probe.

## Now

- **Climb batch 41's landing steps:** tasks swept (12). **The post-batch review runs** (Agent `af550bf808597715a`, Opus xhigh, writes `explorations/reviews/batch-41-review.md`, commits and pushes on `main`; cost spans: 40b's landing `f0dc7e8ab3` 10:03:16 to `48d0cea34b` 13:08:42 UTC on 2026-12-11; the preparation to the launch at 01:21 UTC; the run to `b8fccfd90d` 10:48:17 UTC). Then: name each decision that landed in one line; run the record-landing workflow (`explorations/coordinator/tools/record-landing/README.md`, args `{batch, base, landing}`: batch 41, base `76ef521a45`, landing `b8fccfd90d`); read its FACTS and POSITIONS changes; one chat message to him when it ends. The workflow's result is in `/tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/tasks/w91hmg9zi.output` (43 `forCurator` items).
- **The array-design ask is put** (06:1x UTC): review-queue item 661, seven forks, `reviews/array-design-decisions-2026-12-12.md`; the review's and the coordinator's recommendation 1a, 2e, 3b 3c 3e, 4b, 5c, 6b, 7a, about 16 to 22 rungs. He asked for a walkthrough block by block on the "Arrays in Fortress" page: Part 3, version 6 (Opus), then version 7 with 14 pictures (Fable 5.2 at high effort, commit `a68f3185f3` on branch `page-arrays-2026-12-12`, merged on `main` as `b7450938a9`). Caveats told him: the log chart's bars for the store alone, 2a and 2c are estimates; fork 2's chart shows medians where the text gives paired differences. His answer is open; he reads the page.
- **His question at 09:3x UTC:** can the static sizes remove the bounds checks? No fork has it. The bounds probe runs (Fable 5.2, high effort, Agent `a019036e6e8da972c`, worktree `/home/user/fortress-ub3`, branch `probe-sized-bounds-2026-12-12`, report `perf-probes/sized-bounds/REPORT.md`): two layers, the library's `offset` check skipped where a size proves the index, and HotSpot's range-check elimination with the store made at the exact size. Timed runs held only while a java, ant, mg-run, mg-compiled or suite-compiled process of the main tree runs. When it ends: merge, the FACTS pass over its hand-over, then fork 8 into the review, item 661 and the page.
- **Records done today:** F-497 to F-502 added, F-18, F-135, F-302, F-11, F-333, F-489, F-358 rewritten (`274c4b262b`); P-84's "unmeasured" clause corrected and queue items 37 and 320 (`c8b6812c47`), told him with old and new words; P-189 and P-188's sentence (`cfba169812`), told him.

## Owed by the coordinator

- R-343's claim and class (walk only, though it reaches the compiled path).
- The judge's three held changes of climb batch 40b's record-landing (F-487, F-58, F-450): read the landing's `diff.md` and decide.
- The skill-writer points from 40b's landing (R-342's scope; the regression key's case 23), and the earlier owed skill-writer items of the boot note before this one.
- The leftover worktrees with uncommitted probe edits that the permission check refused to remove with `--force` (`fortress-p1435`, `-p1436`, `-papl`, `-pnaive`, `-pnaive-a`, `-pnaive-b`, `-pnaive-abc`, `-ub2`, `-ub2-f0`, `-ub3-f0`, `fortress-checker-numerals-meeting`); their patches are committed; the probes' `tmp/` scratch under ub2 and ub3 was deleted to free 6 G.
- The held list's points (his reading of 2026-12-11 is not said done).

## How to talk to him

- Short messages, lists not tables, one ask at a time in the skill's form. He often listens by Speak.
- Quote him only in his own words. Mark the coordinator's proposals as the coordinator's.

## The record, the machine, the pages

- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 64, next item 151); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 23, next change 282); revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5; frozen https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3; Arrays in Fortress https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q (version 7, source `explorations/coordinator/pages/arrays-in-fortress.html`, watched); C5 by Fable https://claude.ai/artifact/RTaXCs2TaRvQx4okBoei7q.
- Worktrees: `/home/user/fortress-transcripts-blinded` (the backup; never remove it); `/home/user/fortress-base41` (batch 41's base build); `/home/user/fortress-skills-1207` (the skill writer's); the leftovers above.
- The container restarted at 00:43:31 and 02:08:46 UTC on 2026-12-12, no rollback. Next process stop near 15:10 UTC. Check-ins in `<scratchpad>/batch41/checkins.txt`.
- After any restart or stop: the backup's last line, `git status` and `git log origin/main..main`, resume what stopped.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, as its own Bash call. Commit by named paths only.
