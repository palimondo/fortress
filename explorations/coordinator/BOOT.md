<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Written at 13:20 UTC on 2026-12-24 by a clone of the coordinator, before the clear that the curator plans, while climb batch 44's run 2 held the main tree; so it lay in the scratch folder (`batch44/BOOT-next.md`) and on the branch `wip/boot-next` until run 2's push. It takes the place of the note before it: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 13:20 UTC on 2026-12-24** (14:20 his time). `<scratchpad>` is `/tmp/claude-0/s/942566632896/scratchpad`; after a clear the session may name another one, and this folder stays.

**He clears the session on purpose,** to see whether the skill, the note after a clear and the hook now work without his reminders. So: boot, a calibration of two or three lines, one subject in a message, plain words. No summary of the day unless he asks. He is tired and works at the house for Christmas; he listens to texts read aloud.

## The one idea to have in mind: clones

His words: "Nothing saves the extra work. It is your nature of how you split yourself and work. […] Working yourself, doing the work and getting you back the answer, just this sedimentation pattern is the benefit" (12-22). It isn't about spending less, and not about how much is read. When the answer is all that you need, a clone does the work, and only the answer settles here. The record is the exception: "Record is essential knowledge. You deprive yourself of the context to make reasonable decisions" (11:59). The prompt is one sentence: "You are a clone. Finish the ask and inform the main coordinator." The hook stops the second tool call of a turn once; `# no-clone: REASON` inside the shell command passes it knowingly. Count its stops in the new session: `explorations/coordinator/tools/clone-hook-stops.py`. His words behind it: `<scratchpad>/copy-idea.md`.

## What runs

1. **Climb batch 44, run 2** (ten rungs): run `wf_3cc86150-4f0`, task `wrhvkdhy2`, base `04d3f8648bf544997bdd94b8f5998a21de3726ff`, `baseBuild` `/home/user/fortress-base44b`. The gate was red on `one_library_tests/CondExtendInheritedMember`, the review refused the tree for the same cause, a judge ruled for a repair of the code generator, and the repair is made (`f54c946765`, `6a6a4717b7`, `aa4dd763c2`, on `main`, not pushed). **The run stopped at 13:20, not landed.** The second gate (about 12:14 to 13:16) was green but for one program of step 7: `tests/XXXWhereVariableObjectWalk.fss` compiles and dies with a `ClassCastException`, which it did not before the batch. The gate's judge ruled "stop", since the rules allow it no second repair; it found the cause (rung G's first step casts the receiver to a bound that names a `where`-clause variable) and wrote the small repair as numbered steps: `explorations/compile-ladder/climb-batch-44b/JUDGE-gate.md`, "The repair, as a settled fix" (`6febefdcb8`, on `main`, not pushed). After it the whole gate runs again, about an hour. The judge asks for a go; how it goes on was the main coordinator's to settle with him at 13:2x. `main` is 29 commits ahead of GitHub. **Until its push nothing changes in the main tree.** If it stopped: the manual, "A resume", with the script of the launch commit. A run can be resumed only by the session that started it, so the clear waits for its landing.
2. **The workbench's builder,** a fresh Opus worker, `a95360e1c0ceba300`: steps 1 to 3 (below). It has eleven messages with his words since its launch. It works in the worktrees `fortress-transcript-tool`, `fortress-workbench`, `fortress-workbench-studies`, with uncommitted scripts (`conversation.py`, `lenses.py`, `rows.py`) at 13:17. If it is gone after a stop, its brief is `DESIGN.md` and this note.

**Check-ins armed:** 13:35 `trig_0198MaMijHjWNP2xGuTppCBx`, 14:20 `trig_01Q6aGN3c6dWSUUCqg4iygUk`; arm the next ones 45 minutes apart. The next process stop about 16:00 UTC.

## When run 2 has landed, before he clears

`<scratchpad>/batch44/after-run2.md` is the whole list. First, in this order, since a clear reads them from the main tree:

1. `wip/copy-hook` (`bc6c5ea4cd`; it contains `wip/transcript-tool` as of `6553ef9ff7` and `wip/skill-words`): the skill with the clones and the new part `references/workbench.md`, the note after a clear, the hook with its settings. Merge the builder's later commits of `wip/transcript-tool` too, once they are there. Then remove the machine's own copy: `~/.claude/settings.json`, `~/.claude/hooks/clone-question.sh`, `~/.claude/hooks/copy-question.sh`.
2. This note as `BOOT.md`; `<scratchpad>/threads.md` into `HELD.md`.
3. Push, then tell him that he can clear.

Then: `wip/workbench` and `wip/workbench-studies`; the landing's steps (tasks swept, one Opus review of run 2, one record landing for both runs and climb batch 43's run 1); the specification without the ledger (`wip/spec-no-ledger`, worker `ae22f501565e33b6b`); the two skill pages; the names (`probe/names`, `a73f8c163b`); the skill writer's next task (item 16), whose first three rules wait for his yes to the words: never tell him that nothing waits, name a launch's cost first, one subject in a message.

## The workbench, the session's main thread

**What it is, in his words** (12:41): "a mechanical scripted transformation, a filtered lens on top of the transcript file. And we are just caching it on disk"; then "tools that are post-processing it and saving their results in structured files we call lenses. And then … scripts tooling that connect those together to useful outputs for our purposes." Three stages: filter, lenses, outputs. The skill's part `references/workbench.md` holds the form; the requirements, from his own words: https://github.com/palimondo/fortress/blob/wip/workbench/explorations/coordinator/process-engineering/workbench/REQUIREMENTS.md , `DESIGN.md` beside it.

**He decided today:**
- A folder for each lens under `workbench/`, beside the raw transcripts, the same file name in each: `GUID.start|comp-<12>|clear-<12>.jsonl`. No extra file for the order: jq on the first lines gives it. File dates from the first and the last message.
- A record is named by the first twelve digits of its own uuid, with the dash.
- The conversation keeps the transcript's own fields and only the relevant subset: his words, the coordinator's words, for each call the tool, the description and what it touched, that it failed, model and token numbers once an answer, a compaction as an event. No commands, no summaries, nothing that the harness wrote. Trial: `<scratchpad>/filter/trial3.py`, 6,253 KB to 224 KB.
- The split transcripts are joined first: `.parts/` pieces, and the three `.until-` copies of the main session.
- Lens `files`: only files whose text was loaded into the context, taken from the commands in the raw transcript; where a program opens files itself, the call's description covers it. Lens `commits`: the commits that the messages name, checked against git, with the full hash.
- A lens starts on trial, ignored by git, and is made permanent when it proves useful. Scripted ones run in the hook, a model's never. Workers' conversations come later. No mention of BookMinder.

**Open with him:**
- The go for one pilot of both studies, the coordinator's mistakes and Understudy, about 5M tokens (asked at 10:57 and since; at 12:15 he named the order: build, pilots, the rest). The full run after it: 13M to 15M for every third part, 23M to 27M for all; a go of its own.
- What comes after the studies, the episodes with the topic map or something else, and whether the list of open work belongs to the workbench.

**For the pilot's launch:** `wip/workbench-studies`, `reading/`, `failures/`, `understudy/`, each with `args-trial.json`. Its `steps` name scripts by their paths on `main`, so either that branch lands first or the paths are changed. The prepared texts are in `<scratchpad>/studies/trial`, the key of 80 known cases in `<scratchpad>/studies-key/known.jsonl`. While a gate runs, four readers at a time.

## With him besides, none of it to be pressed

1. The hook that shows the coordinator how full its context is.
2. The second cloud session ("Fortress Revival 🔙🆙", `session_01DVPMEiwBWTwQy19cfnL7dd`) is the probe session, at his word of 13:3x UTC: its brief and its state are `explorations/coordinator/PROBE-SESSION.md` and `PROBE-STATUS.md` on the branch `probe/session`; its transcripts go to `transcripts-probes`. He starts it himself with the text that the coordinator gave him. It builds the probes of the clean-up batch and finished patches; this session merges them. `after-run2.md`, item 24.
3. P-194's back-references: measured, they save under one percent more; before that rung. Item 711.
4. The review queue's 58 items, nine drafts of skill rules (210 to 214, 219, 231 to 234), the reports of skill changes, the held list with its talk on tooling; `model-check.sh`'s small change.

## What went wrong with him today

- "Nothing is waiting for you" was false, for the 78th time since August. His words, 10:26: "A trust on that level has to be earned, and you didn't. … This must end. I must grab hold of this project's reins." Say what was decided and what is open.
- **The requirements were written three times past him,** from the builders' list, before his own messages were read. He can't steer by a text full of codes, clipped quotes and arrows. Read his words first, and the ideas behind them.
- He says a thing once, in passing, and expects it kept: the folders, the split at compactions and the JSONL fields each came back as "I told you".
- He was given a comparison that did not compare like with like (the size of the formats) and saw it at once. He was told a wrong risk ("Are you for real now?!").
- A launch that costs more than a small check names its cost and purpose first.

## The other threads

1. **The map of the outstanding work and the one-page memory,** his words of 06:58: "This will be the main job of the session while the climb batch runs. … The goal here is not to lose the ball." Done: `HISTORY.md`, `QUESTIONS.md` and `evidence/attack.md` in `reviews/project-memory-2026-12-24/`; the three designs are scrapped. By the workbench it is an output, made from the conversation and the topic lens. That it waits for the workbench is the coordinator's decision.
2. The clean-up batch: probe 3 (names) done; the others are the probe session's, once he has started it. The question of item 711 is still to be put to him. Its launch needs his go.
3. The effort: Anthropic starts both models at `medium`, and more bought almost nothing on repository work (`reviews/opus-5-6-system-card-2026-12-24.md`). Proposed: one kind of rung at both levels in the next batch.
4. The skills down to principles: ask of each rule whether he wanted it or an agent invented it (the coordinator's proposal). The architecture document; an Opus check of the unboxing design. A third session for the library, once the second works. Not started.
5. The budget: 48 % of the week at 10:55; it resets on Friday 12-25, 10:00 UTC. "I need to start spending the token budget soon" (12:15).

## Machine, pages, push

- **The effort:** he may run this session at `medium` (`/effort medium`); that is his choice. A clone runs at the session's level. The batch, landing and orientation scripts set no effort for their Opus agents, so these would run at `medium` too: have the scripts name `xhigh` before a launch.
- Disk 13 GB free. Backup `push=ok` at 13:15; `push=failed` right after a headless session's end is the known fault, the next turn pushes. Model Opus 5.6.
- Pages: skill drafts, version 83, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr ; `fortress-repo` changes, version 51, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P ; the checker https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm ; revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 ; inventory https://claude.ai/artifact/6sPixpRjnnXVUCEW9fgx3k ; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q , to be published again for its moved links.
- Push, in a Bash call of its own: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`. Footer: `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name.
