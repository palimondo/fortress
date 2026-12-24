<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Written by the coordinator at 15:02 UTC on 2026-12-24 and brought up to the landing of climb batch 44's run 2 at 15:20 by a clone. -->

# Boot note

**State at 15:20 UTC on 2026-12-24** (16:20 his time). `<scratchpad>` is `/tmp/claude-0/s/942566632896/scratchpad`; after a clear the session may name another one, and this folder stays.

**Climb batch 44 has landed, both runs** (run 2 at 15:12, `8e093244db`). The skill with the clones, the hook, the workbench and this note stand on `main`. So he can clear the session, to see whether the skill and the hook work without his reminders; but no Workflow of the session should run then, since a new session may not be able to resume it. After a clear or a compaction: boot, a calibration of two or three lines, one subject in a message, plain words. He listens to texts read aloud.

**Asked at 15:14; read his answer first:** (1) may the whole conversation be read tonight, once the trial holds, for up to 20M tokens; (2) may the next batch start tonight without him, only with pieces that have a finished patch, once its plan has been reviewed, for about 10M. **He wants heavy, parallel, model-heavy work beside the batches and the probes, to use the week's budget for good work,** and called `one-reading-for-all` rightly a serial prototype. Promised him: once its first worker (the design) is done, that workflow is stopped and a parallel one takes its place: all test days and readers at once with several critics beside them; then all 257 parts split among many cheap sessions side by side; checkers side by side; then the mistakes, topics, open points, scouts and quotes in parallel.

## The one idea to have in mind: clones

His words: "Nothing saves the extra work. It is your nature of how you split yourself and work. […] Working yourself, doing the work and getting you back the answer, just this sedimentation pattern is the benefit" (12-22). It isn't about spending less, and not about how much is read. When the answer is all that you need, a clone does the work, and only the answer settles here. The record is the exception: "Record is essential knowledge. You deprive yourself of the context to make reasonable decisions." The prompt is one sentence: "You are a clone. Finish the ask and inform the main coordinator." The hook stops the second tool call of a turn once; `# no-clone: REASON` in the shell command itself (not in its description) passes it knowingly. Count its stops in the new session: `explorations/coordinator/tools/clone-hook-stops.py`.

## What runs

1. **No batch runs.** Climb batch 44 is landed; what follows it is below.
2. **`one-reading-for-all`,** run `wf_a0de8ab4-4d7`, task `wt16rbtnz`, his "Definitely, yes" of 14:4x: the one reading that leaves building blocks. Four Opus workers in turn: design, attack, trial (readers at most 600K tokens), use. Named to him at about 1M. Worktree `/home/user/fortress-reading`, branch `wip/reading`; lenses on trial in `<scratchpad>/reading-trial/`. Its last text is for him.
3. The answers on the archaeology scouts are both with him since 15:0x. Open: his yes to the lens `scouts` (`after-run2.md`, item 26).
4. **The builder** `a95360e1c0ceba300`, on `wip/copy-hook` in `/home/user/fortress-copyhook`: the step in the hook only appends what is new (his word of 14:08), and three cuts (no stored pages, no time and no lines without a file in `files`). It works on a copy of the base; its report gives the command that brings the real base over.
5. **The probe session,** his second cloud session ("Fortress Revival 🔙🆙", `session_01DVPMEiwBWTwQy19cfnL7dd`, Opus 5.6 at high), started by him at 14:43 his time. Four probes run since 13:50 UTC, seven pieces wait. State: `git fetch origin probe/session && git show origin/probe/session:explorations/coordinator/PROBE-STATUS.md`. Its transcripts arrive on `transcripts-probes`. It pushes only `probe/…`; this session merges what is finished and writes the record. It saw by itself at 15:18 that run 2 has landed (`edd5734705`), and its state file says so. No message can be sent to it from here: the platform refuses this session's credential for another cloud session. What it must know goes to it through git, or through him.

**Check-ins armed:** 15:50 `trig_01RSoiAGACLZJQer3twYsfN8`; arm the next ones 45 minutes apart. The process stop comes at about 16:00 UTC: after it, look at each of the above; an Agent worker goes on by SendMessage, a Workflow by `resumeFromRunId`.

## After climb batch 44, still to do

`<scratchpad>/batch44/after-run2.md` is the whole list. In this order:

1. One Opus review of run 2; then one record landing for climb batch 44's two runs and climb batch 43's run 1.
2. The specification without the ledger (`wip/spec-no-ledger`, worker `ae22f501565e33b6b`): it lands before the next batch's gate, since `ledger.py landing-check` now guards that rule and is red until then.
3. The builder's work, when it is done: merge `wip/copy-hook` again, and bring the real base over with the command of its report. The step behind the backup runs since 15:2x (`.backup.workbench.log` in the backup's worktree).
4. Both skill pages. The names (`probe/names`, `a73f8c163b`). The skill writer's task (items 16 and 26), whose first three rules wait for his yes to the words: never tell him that nothing waits, name a launch's cost first, one subject in a message.
5. The next batch's plan, by his answer; the two proposals for a shorter gate (item 27) are asked, not answered.
6. Worktrees of run 2's rungs, for the disk (11 GB free).

## The workbench, the session's main thread

He accepted it at 13:52: "Excellent. This is the substrate." The form is in the skill's part `references/workbench.md` and in REQUIREMENTS.md, from his own words. Three stages: a mechanical filter cached on disk, lenses beside it, outputs that join them.

**The building blocks** (his words of 14:12, Fable's plan `<scratchpad>/fable-building-blocks.md`, taken by him): each message is read once, and that reading must leave general blocks, not marks for one study. **Points:** parts of messages of both sides, each with an ID (`message.number`), a range, a kind out of about ten, free words, a plain sentence. **Ties:** what each point answers; a quote with a mark found by script, one in his own words by the reader, both in one form. **Episodes.** **Topics** afterwards, from the free words. The vocabulary is borrowed: dialogue acts, issue/position/argument, questions/options/criteria. **Open points** are points that no tie closes, and only a commit or his own word closes one; a check of promises gives its result as such lines, so that the next check reads only what is new. His question for it: when he quotes something from before a compaction, where do I look before I answer? A first script (`<scratchpad>/filter/quotes.py`): 54 such messages, 13 times the transcript, 14 the record, 11 a worker, 9 nothing.

**The two pilots are done** (3.3M tokens; `failures/PILOT.md`, `understudy/PILOT.md` on `wip/workbench-studies`, on `main` too):
- Readers: Sonnet at medium 45 of 48 known mistakes, high 45, Opus low 46; decisions 27 or 28 of 32. Take Sonnet medium with an Opus checker. The whole conversation once: about 13M, every third part 4M to 4.4M.
- The mistakes: 89 in 218 messages; most often something wrong or unchecked told as fact (20), and texts that he can't follow (18), since names of the record go out without telling which were explained to him.
- Understudy does not foresee him: with the text 4 of 20, without 5. I advised against the full run. Better: a fresh worker reads my message before it goes out; it named 3 of 10 later mistakes; false alarms not measured.
- Told him: nothing to decide until the building blocks are back. No full run without his explicit go, and he sees its workflow first (stages as agents, the cheap sessions inside).

**The scouts** (his question of 14:58; both answers given him): a scout is a question about our past with the messages that answered it, a ready-made association for the memory. About 275 of them dug up 1,140 of his messages, 425 more than once. Fable adds who was right, he, the coordinator or the record, and a leak meter. Script: `<scratchpad>/filter/scouts.py`.

**Thought about, not decided:** the extension to the workers, `process-engineering/workbench/evidence/worker-requirements.md`. Four points not talked through: who splits the episodes, who keeps the topic terms, how long the dense memory may get, what he gets first while we talk.

## With him, none of it to be pressed

1. Item 711, in plain words not yet put to him: may a computed constant like `3 + 4` stand at a program's own number type, as `7` does? The probe session's probe 7 and rung C1 wait for it. P-194's back-references, before that rung.
2. The clean-up batch: 18 pieces in three runs, 13 behind it, about 35 new rows of run 2; 35M to 40M; needs the probes, a plan and his go.
3. The hook that shows how full my context is. The review queue's 58 items, nine drafts of skill rules (210 to 214, 219, 231 to 234), the reports of skill changes, the held list with its talk on tooling.

## What went wrong with him today, so that it doesn't go on

- "Nothing is waiting for you" was false. "I must grab hold of this project's reins." Say what was decided and what is open.
- The requirements were written three times past him, from the builders' list, before his own messages were read. Read his words first, and the ideas behind them. No codes, no clipped quotes, no arrows.
- I started the builder and the pilots without his clear yes. A yes covers what he answered; ask again if it is not clear.
- He wanted the studies as workflows that he can see; the change to sessions outside the app was not told him clearly. What runs for him runs visibly.
- A comparison that did not compare like with like (the size of the formats), a wrong risk ("Are you for real now?!"), a promise to show the design before the build that I broke.
- The clone's answer held back from him so that Fable would not see it, though Fable could read the same transcript; the note put on a branch though he had said not to commit it: "This level of paranoia is not endearing, it's infuriating."

## The other threads

1. The map of the outstanding work and the one-page memory, "the main job of the session" (06:58): by the workbench it is an output of episodes, topics and open points.
2. The effort: the scripts of batch, landing and orientation set none for their Opus agents; have them name `xhigh` before a launch.
3. The skills down to principles; the architecture document; an Opus check of the unboxing design. Not started.
4. For the study of the workflow: the first gate had two red lines and only one was ruled on; the gather ran a third round of 14 minutes that the gate repeated.
5. The budget: 54 % of the week at about 16:10 his time; it resets on Friday 12-25, 10:00 UTC. He wants it used for good work.

## Machine, pages, push

- Disk 11 GB free. Backup `push=ok` at 15:05. Model Opus 5.6, effort `xhigh`; he may set `medium`, his choice.
- Pages: skill drafts, version 83, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr ; `fortress-repo` changes, version 51, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P ; the checker https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm ; revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 ; inventory https://claude.ai/artifact/6sPixpRjnnXVUCEW9fgx3k ; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q , to be published again for its moved links.
- Push, in a Bash call of its own: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`. Footer: `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name.
