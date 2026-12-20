<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole only before a compaction or a clear (coordinator SKILL.md, "The boot"), and pushed. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 22:3x UTC on 2026-12-20** (23:3x his time, CET). Rewritten once at run 4's launch, since the note before it still described run 2 (12-19) and an automatic compaction gives no warning. Every commit is pushed.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool; take every step of "The boot". He is likely asleep: a turn that a check-in or a worker's report starts is a quiet turn; at a check-in during the batch reply "." alone. Register: plain short sentences, no coined labels; read the clock before writing a time.

## Model, the machine

- Model Opus 5.5 (`claude-opus-5-5`), effort `xhigh`.
- The session's process started at 19:50:55 UTC on 2026-12-20 (a stop at 19:50; the VM started 06:43:11 UTC that day). **Next process stops: about 08:50 UTC and 21:50 UTC on 2026-12-21.** A stop kills Agent-tool workers (resume each with `SendMessage` to its id) and headless sessions started from the shell, even under `nohup`.

## Running

- **Climb batch 42d, run 4 of climb batch 42, run `wf_89ba8236-a2d`**, launched 22:3x UTC on 2026-12-20 under his standing go. Eleven rungs: V, I2, N, Z4, K3, C6, D4, W4, G3, A3, J. Base `e95e207f4ea1e6923dbc7c0d65a7affca9d1c1dd`, base build `/home/user/fortress-base42d` (checked out at the base). Estimate 13.0M tokens written (16.0M with the reserve), 15 h 15 min to 16 h 45 min (19 to 20 h with the reserve). **The check-in file is `/tmp/claude-0/s/942566632896/scratchpad/batch42d/checkins.txt`**: the run ID, the resume line with the args byte for byte, every check-in's trigger ID (to 06:05 UTC 12-21; that one arms the next series). From the gather's start until the batch's push, change nothing in the main tree.
- Two Agent-tool workers, launched 22:2x UTC: the page of `fortress-repo` changes (`aa96b32a97814e5ca`, the byte oracle's passage, `5bc1ee18c1` and `8e87919831`); F-570 and the jar-less compile fact (`add3c710862395214`, FACTS with `record.py`). Both commit to main before the gather; if one is not done when the gather starts, hold its commit until the push.

## When run 4 lands

`references/batch.md`, "The landing": sweep the tasks; one line for each decision that landed; the post-batch review; then the record-landing workflow with `{batch: '42d', base: 'e95e207f4e', landing: <the commit stage's last commit>}`; then one chat message with the result and a push notification. Then run 5's amendment by `CLIMB-BATCH-42.md` section 6, "Before each later run", and its Fable read, a base build `/home/user/fortress-base42e`, the splice with the script's meta named `climb-batch-42e` and described "Climb batch 42e, run 5 of batch 42: <rungs>", and the launch under the standing go.

## Waiting on him

- No ask is put. His, in the review queue, none needed by run 4: 709 (rung P's four tests; default, they stay); 663 (decline the prelude's `<<` and `>>`, on P-69), 667 (decline `IntegerDomainError`), both needed only before the prelude's deletion rung; 690 (whether the algebraic layer as a whole waits; default, its design now); 692 (P-37's gate in his words; default, confirm). Held until his reading back ends: items 702 to 705. Deferred by him: 706. Waiting for his yes: the proposal that a go covers every run (drafts 183 to 187 on the page of skill drafts).
- **Owed in the next message to him, held while he is away:** one line each for the decisions that landed by research and a Fable read today (`a97d4e7e49`): 689, a `String` counts code points (a reviewed default on a question the record had framed as his); 685, the size conditions' Steps 2 to 4 stay parked, R-1587 a defect fix; 690's designs (algebra, `covariant`) are batch 42 work; the harvest's carries (`<<<`, `floorAverage`/`ceilingAverage`, `MINNUMMAX`/`MINMAXNUM`, the integer constants, the character names, `backto`/`before`/`lastIndexOf`) in run 4's I2 and V; 319, `CompilerSystem`: nothing carried, its importers move to `System`, decided by the record (he had doubted it). And the skill-change report: the `fortress-repo` page line for the byte oracle's passage, with its version and commits.

## His rules, binding now (the skill does not hold them yet)

- A launch go covers the whole batch; between runs the coordinator changes the script on its own and stops a run only for a serious issue (10:45 UTC 12-19).
- The workflow prompts do not restate the `fortress-repo` skill (10:34 UTC 12-19).
- Between runs, pause for him only on a question that bears on the next run and has no default; otherwise the default lands and he can revert it (09:50 UTC 12-20).
- A question that research can settle is not put to him: a worker settles it from the team's word, the papers and the record, a Fable read reviews it, and the default stands unless he stops it (10:0x UTC 12-20; `HELD.md`, its first line; its skill words wait for his yes).
- Principle candidates 4, 8 and 9 are held until the benchmark suite is designed, between batches (09:50 UTC 12-20).
- Before the next compaction or clear: one skill-writer task with the points raised since its last task (the rules above, `HELD.md`'s lines of 12-19 and 12-20).

## Other open work

- The transcript backup lacks his messages from 2026-11-07 16:55 to 2026-12-06 23:34 UTC (found by two workers today): find why, from the backup's branches and parts.
- Probe trees `/home/user/fortress-sizeprobe` and `/home/user/fortress-wordprobe`: remove after a check that their branches are merged or dropped.

## The record, the machine, the pages

- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 73); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 37, the next from the page worker); revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q.
- Worktrees: `fortress-transcripts-blinded` (backup, never remove), `fortress-base42d` (run 4's base build), the two probe trees above.
- After any stop: the backup's last line, `git status`, `git log origin/main..main`, then resume what stopped.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, its own Bash call; commit by named paths; the footer `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name. Workers commit `INDEX.md` too: check that a commit's diff of it holds only its own line.
