<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 00:1x UTC on 2026-12-13** (01:1x his time). The session was compacted and booted; he switched it to Fable 5 (`claude-fable-5`) and said "🥾🆙". The P-190 record pass is merged (`2693831d2f`) and the Arrays page published at version 10.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot", the calibration check included. Read the curator profile at the first explanation.

**Write this note, the held list and every message in the register:** short sentences, active voice, no Claudisms, lists not tables. Read the clock before writing any time; take a past time from the transcript or a commit.

## His gos and decisions of 2026-12-12

- Climb batch 41 landed (`b8fccfd90d`, 10:48 UTC); its record-landing ended at about 13:15 UTC; all told him.
- **P-190, his rule of 13:11 UTC:** the compiler holds no fast path built only for specific library functions. It declines fork 8's 8c, a table of named library functions in the checker. His "Yes, 8c and 8f" of 13:04 UTC is withdrawn; fork 8 has no answer.
- His words on the Fable 5.1 review (15:5x UTC): a waste of tokens, "because you biased out by recording P-190". His yes to the blind test, run at 23:15 UTC: Fable 5.1, blind, offered the checker's table as its default (`reviews/sized-bounds-blind-2026-12-12.md`), told him.
- His ask of 23:3x UTC: design a fair, terse, token-efficient test of whether the fast-path failure is a Fable 5.2 regression against Fable 5.1 and Fable 5; "Don't run it yet"; attack it and improve it with Opus workers; then present it to him.

## Now

- **The model test:** he rejected the 240-run trial at 00:1x UTC on 12-13 (the held list's 00:1x line holds why); the designer (Agent `aaf3712b3cf1817b3`) cut it to his shape, `f40533311a`, pushed: one prompt, the unboxing planner's task with a context pack from before any table framing; at his word of 00:4x UTC, three headless runs each of Fable 5.2, Fable 5.1, Fable 5 and Opus 5.5 (not a Workflow: a Workflow agent would carry CLAUDE.md and the skills, which name P-190), graded blind by Sonnet 5.5 and Haiku 5.5, him reading only the 12 verdicts with quoted sentences; about 240K tokens (`96a53b1869`, pushed). **His go at 01:0x UTC on 12-13; running.** Preflight passed, all six identifiers served exactly. The 12 tested runs go in the background (estimate 25 to 60 minutes, ~150K tokens written), folder `model-regression-test/run/`. When they end: `run.sh blind`, `grade`, `verdicts` with `D=<abs>/run`; rerun any run the blind step sets aside; commit the run folder with the verdicts output and give him the verdicts.
- **Done: the P-190 record pass** (Agent `a27195dc671d309f4`), merged `2693831d2f`: F-18, F-497, F-500, F-501 rewritten, PLAN phase 6, review-queue items 37, 320 and 661, the Arrays page source at version 10, published. Its report: `process-engineering/p190-record-pass-2026-12-13.md`. Carried out by the coordinator: P-84's prototype sentence now says the loader prototype's keying is ruled out by P-190 (the pass's words); the held list's 13:11 and 15:5x lines extended. Still open from it: the P-43 rewording (section 3, POSITIONS item 2) waits for his yes; the five skill changes (section 3, "The skills") go to the skill writer at the next opportunity.
- **Fork 2 answered (00:0x UTC on 12-13):** (c), no Java product; the product stays Fortress. P-190 rewritten at his approved words: its letter now covers the library (no Java body for a function written for speed), beside the compiler. His correction: the fork dispositions do not belong in the entry; they are in item 661 and F-500.
- **Owed after the offset-cost probe** (`perf-probes/offset-cost/REPORT.md`, merged `614b4babe1`, told him): the three `offset`s rewritten with plain `<` tests keep all of the check's cost away, with the error kept; fork 8's text (review and page) to take it before the array-design question returns to him; review-queue item 661's line still says the review is to be redone under P-190 (done in version 9).

- **Running at his go of 01:2x UTC on 12-13:** (1) the base-measures worker (Opus, background; estimate 150K to 300K written): base build at `b8fccfd90d` in `fortress-base41`, the composition checks (expected 40, 40, 14), the steady step at one and four threads, the ladder; report `compile-ladder/plan-42/probes/base-measures/REPORT.md`, committed not pushed — when it ends, run the pass, push, bring the numbers to him. (2) The skill writer (headless, `skill-writer.sh`, log `tmp/skill-writer-p190.log`; estimate 100K written): the record pass's five skill changes plus the two brief rules into `delegating.md`; change 8 (SKILL.md, the sort of findings) written only as `tmp/skill-writer/draft-8.md`, for the page of skill drafts, waits for his yes — when it ends, run the cold read (`explorations/coordinator/skill-cold-read-brief.md`), have the writer fix kept flags, push, update the two skill pages, tell him with commits and links.

## Owed by the coordinator

- The FACTS pass over the hand-overs of the sized-bounds probe, the same-host worker (`process-engineering/mg-same-host-2026-12-12.md`) and the offset-cost probe; the same-host worker's skill points (`interpreter.md:179` and `:187` on `MG_BASE`, and the false 'MicroGPT runs only under walk') for the skill writer. The pass writes the sized-bounds hand-over's item 3 with the stamped kernels' keying, a hook that names `mul`, which P-190 rules out, and their general form, 8h; its item 5's proof made in the checker over `loop`, as 8a, which P-190's words reach; its item 1's counter, put in by a loader hook, as a measuring device. The offset-cost hand-over's items are general.
- The held list's points for the skill writer: P-190 into every brief that touches an optimization; a brief for a comparison of models withholds what the first model lacked; and the earlier ones.
- R-343's claim and class; the judge's three held changes of climb batch 40b's record-landing (F-487, F-58, F-450); the skill-writer points from 40b's landing.
- The page of `fortress-repo` changes is 713K bytes, and a publish needs it read whole: propose a cut.
- Leftover worktrees (the permission check refused `--force`): `fortress-p1435`, `-p1436`, `-papl`, `-pnaive`, `-pnaive-a`, `-pnaive-b`, `-pnaive-abc`, `-ub2`, `-ub2-f0`, `-ub3`, `-ub3-f0`, `fortress-checker-numerals-meeting`; and today's `fortress-fork8`, `-mgsh`, `-p190`, `-offcost`, `-blind51` (the last holds the cut report, uncommitted, on purpose).

## How to talk to him

- Short messages, lists not tables, one ask at a time in the skill's form. He often listens by Speak.
- Quote him only in his own words. Mark the coordinator's proposals as the coordinator's.
- He is angry at fast paths keyed to named library functions and at reward hacking; check every recommendation against P-190 and the design's generality, not only against its measured gain.

## The record, the machine, the pages

- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 67, next item 157; no draft waits); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 27, next change 285); both rewritten into the fixed frame (`SKILL.md`, "Pages") at his yes of 01:44 UTC on 12-13; revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 (version 57); frozen https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3; Arrays in Fortress https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q (version 11, source `explorations/coordinator/pages/arrays-in-fortress.html`, watched; a publish may be refused once with the live diff: check it holds only the wrapper, then publish again); C5 by Fable https://claude.ai/artifact/RTaXCs2TaRvQx4okBoei7q.
- Worktrees: `/home/user/fortress-transcripts-blinded` (the backup; never remove it); `/home/user/fortress-base41` (batch 41's base build); `/home/user/fortress-skills-1207` (the skill writer's); the leftovers above.
- The machine restarted at 14:25:05 UTC on 2026-12-12, no rollback. Next process stop about 13 hours after the process started, near 03:25 UTC. No check-in is armed; arm `send_later` check-ins 45 minutes apart for any long run. Check-ins and run notes in `<scratchpad>/batch41/checkins.txt`.
- After any restart or stop: the backup's last line, `git status` and `git log origin/main..main`, resume what stopped.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, as its own Bash call. Commit by named paths only.
