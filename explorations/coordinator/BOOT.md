<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole only before a compaction or a clear (coordinator SKILL.md, "The boot"), and pushed. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 07:3x UTC on 2026-12-19** (08:3x his time, CET; his clock is CET, never stamp his message times as UTC). Rewritten at his word "Come back now = compact now" (07:2x UTC). Every commit is pushed.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool; take every step of "The boot". He is present at the compaction, so give the calibration check after it, short. Register: plain short sentences, no coined labels; read the clock before writing a time.

## Model, effort, the machine

- Model Opus 5.5 (`claude-opus-5-5`), effort `xhigh` (get_session, 06:3x UTC). The weekly quota reset on 2026-12-18 10:00 UTC; status "allowed" at 06:3x.
- The VM restarted at 00:02:48 UTC on 2026-12-19 (process start 00:02:51); the disk was not rolled back. **The next process stop is at about 13:00 UTC**, inside run 2; the check-in "Batch 42 run 2 check-in after the cap stop" (13:06) resumes what it kills.

## Running

**Climb batch 42, run 2 (climb batch 42b), run `wf_e708c9eb-11a`, launched 06:35 UTC on 2026-12-19** from a check-in's turn on his go of 06:2x ("Apply the whole change now and launch run 2"). Base `2350a5d511c4210636eaf4522940b0dbe9884a6d`, base build `/home/user/fortress-base42b`. Nine rungs: K1, Q, G, S, B, W2, M1, M2, Z2. Estimate 8.15M tokens written (9.45M with the reserve), 10 h 45 min to 11 h 45 min, so the landing at about 17:30 to 18:30 UTC. **The check-in file is `/tmp/claude-0/s/942566632896/scratchpad/batch42/checkins.txt`**: the run ID, the resume line with the args byte for byte, and every check-in's trigger ID (07:20 to 18:20 UTC, 45 minutes apart, the 13:06 one after the stop; the 18:20 one arms a new series). Load `references/batch.md` and read "While it runs" before saying anything about it. From the gather's start until the batch's push, change nothing in the main tree.

**The skill writer, headless, on the coordinator skill** (Bash task `bokepakdb`, output `/tmp/claude-0/s/942566632896/scratchpad/skillw/out-draft-readable.txt`, task file `task-draft-readable.md` beside it): his point of 06:2x UTC today, "I skimmed the draft and it is not human readable. What are you trying to achieve there? What are the options? (Can't find them in the draft)": a document linked in an ask, or put to him for a yes to its exact words, opens with what the change achieves, what it changes in practice and the options; the exact words come after. It touches the asks, so it waits for his yes. The writer writes the proposal into `explorations/coordinator/process-engineering/skill-draft-readable-2026-12-19.md` (not into the skill, since run 2 uses the main tree), commits that file, pushes nothing. Done: the writer committed the proposal (`89f6d43dc5`, pushed; its draft offers three options, the third doing nothing, which "An ask" forbids); a cold read runs on it (an Agent-tool worker, report to `tmp/cold-read-draft-readable.md`). Next: the writer's fixes of its flags and of the third option (`skill-writer.sh resume` within the hour of 07:3x UTC, else `new` with the draft and the report), then put the exact words to him in chat and on the page of skill drafts under "Proposed changes". The same task lists a fault of the coordinator's for the report only: the ask said that the old prompts would make run 2's skeptics count a clean-up's missing failing test as a defect, while the worker prompt already spared clean-ups.

## When run 2 lands

`references/batch.md`, "The landing": sweep the tasks; one line for each decision that landed; the post-batch review (three spans: run 1's landing work from `a2c2e06c74` to `083f4d17c3`, the preparation from then to the launch at 06:35:xx UTC, the run); then the record-landing workflow with `{batch: '42b', base: '2350a5d511', landing: <the commit stage's last commit>}` (run 1 used batch '42'); then one chat message with the result and a push notification. Then run 3's amendment by the record's section 6, "Before each later run" (its step 3: the sources check of the specified-types inventory's Q-B, the R-1535 audit, rung I read again), a Fable read, a base build at `/home/user/fortress-base42c`, and the launch under his standing go for the batch's later runs ("Go for planning and launching batch 42", 15:1x UTC on 2026-12-18; the record's section 2, "The go").

## Waiting on him

- No ask waits. The next question: review-queue item 694 (whether a go waives the principle candidates' review before a launch); at run 2's launch he got the seven candidates as a list, not an ask (07:3x UTC), with no answer yet. Then the items whose "Needed by" is run 3's amendment: 663 to 669, 685, 689, 690 and 319; and items 682, 683 and 701, landed at their defaults by run 1, open for his word.
- Held for his reading (HELD.md): the principle candidates (its section of 2026-12-14 and the lines of 12-17 and 12-18).

## Told him since the boot of 00:1x UTC

The calibration check; the POSITIONS changes of run 1's landing (P-102, P-151, P-199, P-200) and P-197's two false sentences; run 1's landed decisions; the fortress-repo page at version 34 (the landing's update and the new rule on the onelibrary track, `68a92f5fa4`, `158614116f`); the test-first change in plain words and its options; the launch and the principle candidates. After this note: P-197 rewritten (`aa8922841b`), its two sentences cut and its opening's "P-196's weighing" made "the weighing of the specified types".

## The record, the machine, the pages

- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr ; `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 34; no read-up-to word since version 31) ; revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 (version 60) ; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q ; batch 42's plan https://claude.ai/artifact/8uRgYye39Vt1cmsQLont7g (stale since run 1's launch).
- Worktrees: `fortress-transcripts-blinded` (backup, never remove), `fortress-base42b` (run 2's base build), `fortress-base42` (run 1's, removable after run 2 lands), `fortress-sizeprobe` and `fortress-wordprobe` (probe scratch trees with uncommitted probe work whose patches are on main; the coordinator's to remove after a check).
- After any stop: the backup's last line, `git status`, `git log origin/main..main`, then resume what stopped.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, its own Bash call; commit by named paths; the footer `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name.
