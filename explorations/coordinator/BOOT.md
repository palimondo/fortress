<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 23:42 UTC on 2026-12-12** (00:42 his time on 12-13). The session runs on Opus. He is here and asked "Compaction?".

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot", the calibration check included. Read the curator profile at the first explanation.

**Write this note, the held list and every message in the register:** short sentences, active voice, no Claudisms, lists not tables. Read the clock before writing any time; take a past time from the transcript or a commit.

## His gos and decisions of 2026-12-12

- Climb batch 41 landed (`b8fccfd90d`, 10:48 UTC); its record-landing ended at about 13:15 UTC; all told him.
- **P-190, his rule of 13:11 UTC:** the compiler holds no fast path built only for specific library functions. It declines fork 8's 8c, a table of named library functions in the checker. His "Yes, 8c and 8f" of 13:04 UTC is withdrawn; fork 8 has no answer.
- His words on the Fable 5.1 review (15:5x UTC): a waste of tokens, "because you biased out by recording P-190". His yes to the blind test, run at 23:15 UTC: Fable 5.1, blind, offered the checker's table as its default (`reviews/sized-bounds-blind-2026-12-12.md`), told him.
- His ask of 23:3x UTC: design a fair, terse, token-efficient test of whether the fast-path failure is a Fable 5.2 regression against Fable 5.1 and Fable 5; "Don't run it yet"; attack it and improve it with Opus workers; then present it to him.

## Now

- **Running: the test's designer** (Opus xhigh, Agent `aaf3712b3cf1817b3`, launched 23:3x UTC): `explorations/coordinator/process-engineering/model-regression-test/DESIGN.md`, committed on `main`, not pushed. When it ends: launch two fresh Opus attackers on the design, in parallel (one on fairness and priming, one on cost and statistical power), each writing its attack to a file beside the design; send both attacks to the designer by SendMessage to revise; then push and present the design to him with its cost. Do not run the test.
- **Running: the P-190 record pass** (Opus xhigh, Agent `a27195dc671d309f4`, launched 23:2x UTC, local branch `record-p190-2026-12-13`): every live text that presents a build keyed to named library classes marked as ruled out by P-190; FACTS by `record.py`, PLAN, the review queue and the page sources edited; changes to POSITIONS, the boot note, the held list and the skills only proposed. When it ends: read its summary and diff, merge, push; bring the skill changes to the skill writer.
- **The ask open with him (14:0x UTC):** does a Java body for the matrix product fit P-190: (a) a library native, (b) a general mark, (c) no Java product; the coordinator recommends (c), as version 9 of the Arrays page does.
- **Owed after the offset-cost probe** (`perf-probes/offset-cost/REPORT.md`, merged `614b4babe1`, told him): the three `offset`s rewritten with plain `<` tests keep all of the check's cost away, with the error kept; fork 8's text (review and page) to take it before the array-design question returns to him; review-queue item 661's line still says the review is to be redone under P-190 (done in version 9).

## Owed by the coordinator

- The FACTS pass over the hand-overs of the sized-bounds probe, the same-host worker (`process-engineering/mg-same-host-2026-12-12.md`) and the offset-cost probe; the same-host worker's skill points (`interpreter.md:179` and `:187` on `MG_BASE`, and the false 'MicroGPT runs only under walk') for the skill writer.
- The held list's points for the skill writer: P-190 into every brief that touches an optimization; a brief for a comparison of models withholds what the first model lacked; and the earlier ones.
- R-343's claim and class; the judge's three held changes of climb batch 40b's record-landing (F-487, F-58, F-450); the skill-writer points from 40b's landing.
- The page of `fortress-repo` changes is 713K bytes, and a publish needs it read whole: propose a cut.
- Leftover worktrees (the permission check refused `--force`): `fortress-p1435`, `-p1436`, `-papl`, `-pnaive`, `-pnaive-a`, `-pnaive-b`, `-pnaive-abc`, `-ub2`, `-ub2-f0`, `-ub3`, `-ub3-f0`, `fortress-checker-numerals-meeting`; and today's `fortress-fork8`, `-mgsh`, `-p190`, `-offcost`, `-blind51` (the last holds the cut report, uncommitted, on purpose).

## How to talk to him

- Short messages, lists not tables, one ask at a time in the skill's form. He often listens by Speak.
- Quote him only in his own words. Mark the coordinator's proposals as the coordinator's.
- He is angry at fast paths keyed to named library functions and at reward hacking; check every recommendation against P-190 and the design's generality, not only against its measured gain.

## The record, the machine, the pages

- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 64, next item 151); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 24, next change 282); revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 (version 57); frozen https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3; Arrays in Fortress https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q (version 9, source `explorations/coordinator/pages/arrays-in-fortress.html`, watched; a publish may be refused once with the live diff: check it holds only the wrapper, then publish again); C5 by Fable https://claude.ai/artifact/RTaXCs2TaRvQx4okBoei7q.
- Worktrees: `/home/user/fortress-transcripts-blinded` (the backup; never remove it); `/home/user/fortress-base41` (batch 41's base build); `/home/user/fortress-skills-1207` (the skill writer's); the leftovers above.
- The machine restarted at 14:25:05 UTC on 2026-12-12, no rollback. Next process stop about 13 hours after the process started, near 03:25 UTC. No check-in is armed; arm `send_later` check-ins 45 minutes apart for any long run. Check-ins and run notes in `<scratchpad>/batch41/checkins.txt`.
- After any restart or stop: the backup's last line, `git status` and `git log origin/main..main`, resume what stopped.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, as its own Bash call. Commit by named paths only.
