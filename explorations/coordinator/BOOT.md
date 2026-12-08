<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 12:2x UTC on 2026-12-08** (13:2x his time). The session runs on Opus. He is at the phone. Climb batch 38 is whole and its landing is done; nothing of a batch runs.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot".

## Done since the last compaction (10:4x UTC)

- **Climb batch 38c's record-landing workflow** (`wf_303e7767-6a4`) ended at 12:0x UTC: record `7b82691436`, PLAN and queue `65b0cace4e`; `fortress-repo` `f391a389c3`, `f43e5fd012`, `657ea59a34`, folders `d6603502e5`; the page of `fortress-repo` changes at version 11 (items 264, a new rule: a checker memo's key holds every input its answer reads, F-235; and 265, walk's R-705 named). Its revival page step stopped on `update.py`'s base pattern (38c's RECORD.md says "cut from"); the coordinator taught the script that form (`2c836a453f`), ran it, committed `48bdd552ed` and republished the revival page, version 51. The regression key's case 21 corrected and committed with cases 21 and 22 (`2c836a453f`). `/home/user/fortress-base38c` removed.
- POSITIONS changes of the landing, each decision unchanged: P-48's reason (the POPL 2019 instance rule, F-271, in place of the team's later word); P-91's false last sentence cut; P-166's stale line citations cut; P-173's sentence order; P-182's "dies today (R-1098)" now "names the api's wider declaration". Told him with the landing's message.
- The writer's new rule (the memo's key, `compiler.md`, the speed pass, step 5) taken: it moves F-235's rule of work into the skill. No rule dropped.

## Done after the landing

- **Pushed at his word** ("Yes, of course", 12:4x UTC): `1edad3218a`, the batch tools from climb batch 38c's review, process findings 1, 3, 4 and 5, whose worker's push the session's permission check had refused ("[Destructive or Unwanted Actions]", its only reason; the worker's command was the committing part's `git push --atomic` of three refs); `d47293ff7c`, the ladder's note; the boot note.
- **The ladder on `690f0eaa69`** (`compile-ladder/plan-39/probes/ladder.md`): 11 of 53 run compiled as written (8 before): R-1098, R-1137 and R-1149's kind gone. The walls in order: R-1054 (a matrix or rank-3 array fails to load; 32 programs first), R-1234 (the write's missing `offset`, behind it), R-1169, R-643, R-1173, R-1171, R-1170, the model's own types (F-58, decision D, no row), two generic `^T` of one name from an api (no row, R-537's kind: a row owed), R-1172. Climb batch 39's target list.
- **Climb batch 39's base build:** `/home/user/fortress-base39` at `690f0eaa69`, clean, both caches folders full (`caches-one` with the fourteen jars).

## The push and the allow rules (settled 2026-11-30, finished 2026-12-08)

- His rule of 2026-11-30 10:58 UTC: "You need to check whether the worker skill gives them the command they should run in the form that is permitted by the permissions. And if they need the exit code, then let's add it into the permissions and make them execute that form." Today a worker still added `; echo rc=$?` and was refused. At 13:1x UTC he said he dislikes the echo form: the skill is to say that the Bash tool reports the exit code, so nothing is added; the echo form is allowed in the settings only as a fallback, "so that you finally shut up about that". So: the settings allow the bare atomic push and, as the fallback, the form with `; echo rc=$?` (`6955dd6de5`; the rule for `echo rc=$?` alone is the coordinator's addition, in case each part of a compound command is checked apart). The skill, the batch and landing workflows and the coordinator use the bare command, as its own call.
- In flight: the skill writer (`/home/user/fortress-skills-1207`, session `631c6b57-1df6-4d31-beaf-0f04b8876780`): its first commit `5ad9395608` gave `committing.md` the echo form; its second task, `tmp/skill-writer/push-exit-code-fix-2026-12-08.md`, returns the bare command with one sentence that the Bash tool reports the exit code, and the maintainers' line in `sources.md`. Then the cold read of the net change against `main` (`skill-cold-read-brief.md`), its fixes, the merge to `main`, and the page of `fortress-repo` changes.
- After the next process stop (near 15:2x UTC): read the start's warnings. If it still says "Ignoring 7 permissions.allow entries ... this workspace has not been trusted" (as at 06:56 UTC today), the trust flag set this morning did not take, no allow rule applies, and every push goes to the automatic check: tell him. If a worker's bare push is still refused after a clean start, the rule does not reach workers: tell him.

## Next with him

- **Item 634 is open, not answered.** At 11:19 UTC he did not take option 2 ("I don't think like the correct move here is to answer did I accept your option 2, because I do not at the moment. Like I don't know what I'm doing here.") and asked the coordinator to reflect his thoughts back and organize them, "in the context of whole work", so as not to "preclude or make wrong decisions here that make later changes more costly": his four threads were (1) why the Java models stored boxed numbers (answered: on purpose, to price compiled Fortress's boxes; the inline-depth effect was the helper-calls probe on compiled Fortress, F-11, F-302); (2) value objects as structs, Valhalla, an arena per field (answered from `reviews/speed-roadmap-2026-11-20.md`, stage 6; struct-of-arrays not studied); (3) the matrix product and tiling (the library's `mul` is the team's cache-oblivious recursion to single elements, F-356; the roadmap's stage 2 plans a GEMM kernel with register tiling and packing over the unboxed store with offsets and strides); (4) the whole road and what is on the critical path. The coordinator's inference, marked as its own: the store's design must keep a matrix one flat primitive array with views as offset and strides, or stage 2 is redone. The coordinator offered a page of the whole road from today to fast; **his answer to that offer is awaited.** 634 waits until he has the picture; climb batch 39 does not need it.
- Climb batch 39's planner: the last ask, 13:10 UTC, unanswered (the session was cleared at 14:4x UTC): launch it with the target by rank: rank 1 R-1169, R-643, R-1170; ranks 2 and 3 R-1054, R-1234, R-1171; a size made at run time R-1173; the two generic `^T` of one name from an api, a row owed. At 13:09 UTC he disagreed that R-1173 is phase 5's, and the coordinator agreed: PLAN's step 3 and phase 5 lines that name R-1173 move to climb batch 39 with his answer on the target. Then the record's Fable read, then his go. **At 15:2x UTC he said he will say when to launch the planner: do not ask it again ("stop pushing"; held list).** At 14:5x UTC, after the clear, he asked to go on with the array discussion (sizes: can constant propagation size all of microGPT's arrays statically); answered from the specification's static expressions and the library's `array` factory. At 15:3x UTC he asked for a probe of the coordinator's proposed route with no language change, the hyperparameters as `nat` static parameters of a generic object (`Gpt[\16, 16, 4, 4, 27\]`): an Opus Agent-tool worker launched at 15:3x UTC, in `/home/user/fortress-probe-static-hp` seeded from `fortress-base39`, report to `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`; estimate 2M tokens written. Report its result to him when it ends. At 15:4x UTC he added (his words, cleaned): "I am willing to touch the C4 source now, to more canonical Fortress ... we will keep the APL shapes [and] the current C4, [which] makes sense for the DSL APL. But we can try to derive a better canonical form for Fortress here. I don't know whether we would call it C5"; his criterion: a canonical form is short, "spatial economy", where transliteration imports foreign concepts. A direction, not yet a decision or a go. The probe was told to test the nine weight matrices as statically shaped views over the one flat array; two Sonnet scouts launched: his past words on packing all parameters in one array (serialization against run time), and the genesis of C4's flat layout.
- Then the triage's asks, sorted by the coordinator first (215, 219, 224 and 236 read as record corrections, which the coordinator makes), one at a time in the work's order.
- Still open with him: the form of a check-in's reply during a batch (held list).

## Owed by the coordinator, from the landing (`climb-batch-38c/record-landing/diff.md`, "For the coordinator"; `owed.md` C148 to C164)

- A skill-writer task for `fortress-repo` with its cold read: the core's "The phases", step 5, P-12's sentence that walk gains the checker's static types after the switch-over, in P-12's words (the orientation judgement, "Conditions of the install", item 3); the admission's items 6 to 9 (`climb-batch-38c/orientation/admission.md:145-163`); R-1008's workaround in the orientation, which P-180 bars; `revival-changes.md:62`'s "If a call fails as written".
- F-235's sentence "A new memo of the checker follows the same rule", to cut now that the skill states it.
- R-1323: a probe at the landed tree (F-368 says walk binds `RR64[2]` in a typed tuple), then the row closed or narrowed.
- C151, the generic cover's reproducer and row (already in climb batch 39's list as a probe); C159, the sweep of the other "has not decided" and "curator's to decide" markers in FACTS (the review's process finding 2); C163, `plan-moves.py`'s misses; PLAN's checker line still names item 632 as open.

## His points, held

- The held list (`HELD.md`): change 97 and change 98 of the page of skill drafts, for the skill writer when he says his reading is done ("Skill review pause at item 99", 22:3x UTC on 12-07); the R-1151 case for analysis (the review's process finding 1 is its batch-side fix); the check-in reply's form.

## His asks, open, one at a time (older)

1. REPORT.md section 5 (`overnight-2026-12-04/REPORT.md`) asks 6 (cut `P-N` pointers from 108 ledger rows), 8 (entry pointers to review-queue items) and 10 ("what it means for the work" required).
2. The specification cleanup's ask from the night of 2026-12-02: only the 223 row pointers, or every sentence that states a departure (`overnight-2026-12-02/QUESTIONS.md`, "For him"; default option 2).

## Owed by the coordinator (older)

- The held FACTS items, as clarity chunks with their decision tests: the integer group G1 (F-124, F-125, F-132, F-261, F-263, F-331, F-172; F-263's added sentence false: `tests/NativeHelperFloatMixedWalk.fss` asserts `RR64` `2.0^-2 = 0.25`), F-235 (its "the arrow memo is the team's" false), the one-phrase fixes (F-142 commit `d19ade2fb`, F-421 sources, F-255, R-1172, F-240's pointer to P-39), the 17 entries that name a skill, F-383's test citation.
- New rows from the 616 probes: R-1263, R-1264.
- owed.md's C78 (the rebuilt container's JDK 25.0.5.1 and its `_JAVA_OPTIONS`, a line for `cloud-container`'s `machine.md`) for the next writer task; C87 (FACTS's growth) as a measure. `setup.sh` lacks matplotlib and an unshallow fetch: add them by the environment tools only if he wants.
- Before any rerun of the night's tools: `overnight-2026-12-04/evidence/make-args.py` (its root) and `evidence/decision-test.js` (its absolute `briefs/` path).
- A headless review cannot set the JDK for walk: an allow rule or a committed wrapper before the next such review. A headless session on a tier other than Opus or Fable needs `FORTRESS_HEADLESS=1`.
- `writer.md`'s sentence that stops new positive rows needs his yes. Some ledger `siblings:` cells hold bare numbers.

## How to talk to him

- Short messages, one point at a time. Report each landing in a line, with its commits and the page.
- A landed default goes to him as what landed, taught with a Fortress case, never as an open question. Before calling anything open, apply the team's text, the library, the design's intent and plain sense; a settled point is a fix, not his question.
- Before framing a fork or proposing machinery, find out why the thing exists, by its archaeology; a leftover is a cleanup, not a design question.
- When the frame of a subject changes, give its items again in the new frame, in one message; never refer him back to an earlier message.
- When he asks to see a subject whole before deciding, give him the picture first and hold the ask.
- State what a team member's code does separately from what he meant; say "by reading" for a reading, and give his own words where he wrote any.
- Read the clock before writing any time.

## The record, the machine, the pages

- Pages: the page of `fortress-repo` changes, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 11, next item 266; no comment of his; source `explorations/coordinator/pages/fortress-repo-changes.html`, `2c836a453f`). The frozen page https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3 (version 42; no source in the tree). The page of skill drafts, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 50, `36c66a11be`, next item 146; no draft waits; items 97 and 98 stay for his comments), source `explorations/coordinator/pages/skill-drafts.html`. The revival page https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 (version 51, `48bdd552ed`). Watched: both skill pages and the revival page.
- The main tree `/home/user/fortress` on `main`; worktrees: `/home/user/fortress-transcripts-blinded` (the backup; never remove it), `/home/user/fortress-base39` (climb batch 39's base build at `690f0eaa69`; nobody compiles there), `/home/user/fortress-skills-1207` (the skill writer's worktree, branch `skills-2026-12-08`, merged; reset it to `main` before each task; writer session `63ca459b-a465-4c9b-b584-d99815b6221e`, from 06:52 UTC). Disk about 43G free.
- The machine's last start: 02:26:53 UTC (a VM restart); the next process stop near 15:2x UTC. No check-in armed.
- After any restart: the backup's last line (`.backup.log`), and resume any run that the harness's notice says stopped.
