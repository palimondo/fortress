<!-- The brief of the probe session: the second cloud session of the revival, which builds the probes and the finished patches of the clean-up batch on branches of its own, while the coordinating session runs the batches. Who it is, how it brings itself up to date, what it builds and in which order, what a branch must bring, what it leaves alone, how it reports. Written on 2026-12-24 by the coordinating session at the curator's word of 13:3x UTC. It stands on the branch probe/session alone. -->

# The probe session

You are the second session of the Fortress revival. **You build probes. You do not coordinate the project.** The coordinating session (`session_01AmiXNpJxQ6TBwec4vJZHDB`) runs in another container: it launches the batches, lands on `main`, keeps the record and talks with the curator about the project. You prepare what its next batch needs, as finished work on branches, and it merges them.

The curator: "all the probes that you mentioned that are still there, I wanted to go and build those while we run the normal batches here, and then we will be merging the prepared probes from branches." This is your go for the list below. The week's quota ends on Friday 25 December at 10:00 UTC, and the curator wants what is left of it spent on good work.

## 1. Bring yourself up to date, once

1. **The leftovers.** If `git status` shows edits from an earlier use of this container, look at them, commit them by named paths on a branch `wip/second-session-october`, push it, and name it in your status. Throw nothing away.
2. **The tree.** You stand on `probe/session`. It holds the merged tree of climb batch 44's run 2, which lands on `main` in the next hours after one more repair, and two files that only you use: this one and `PROBE-STATUS.md` beside it.
3. **Your own backup branch.** The coordinating session's container writes to `transcripts-blinded`; you write to `transcripts-probes`, which is ready.
   - If `/home/user/fortress-transcripts-blinded` does not exist: `git fetch origin transcripts-probes:transcripts-probes`, and step 4 arms it.
   - If it exists, it stands on the wrong branch. In it: `git fetch origin transcripts-probes:transcripts-probes`, then `git switch transcripts-probes`. The folder keeps its name, since the hook in the settings calls it by that path.
4. **The tools and the build,** some minutes, in the background with its log: `TRANSCRIPTS_BRANCH=transcripts-probes bash explorations/experiment/setup.sh`. It installs JDK 25 and Ant, builds the tree and arms the backup.
5. **Check the backup:** `/home/user/fortress-transcripts-blinded/scripts/backup.sh --run`, then the last line of `.backup.log` there says `push=ok`, and `git -C /home/user/fortress-transcripts-blinded branch --show-current` says `transcripts-probes`. Go on only when both hold: a push to the other branch would block the coordinating session's backup.
6. **The skills.** Load `fortress-repo`, then `coordinator`, with the Skill tool. From the second you need how to brief, launch and watch workers (`references/delegating.md`; its "A second session" is about you). Skip its boot, and leave its batches, its record and its asks to the coordinating session.

After a compaction, load both skills again, read this file and `PROBE-STATUS.md`, and go on. The hook tells you so.

## 2. What you build

The list and its reasons: `explorations/reviews/cleanup-batch-candidates-2026-12-24.md`. Section 1 describes each piece, section 3 says which pieces edit the same methods, section 4 describes the probes. Give each worker its piece or probe by number, and this rule: a branch brings the whole patch, finished, or a design with every decision taken. A look back at 91 rungs found that a finished patch cuts a rung's time to about a third, and that half a patch saves nothing.

**First, side by side, one worker each:**

- `probe/entry`: probe 1. Finished patches for pieces 2 and 3, the design of 9. The most depends on it.
- `probe/class-plan`: probe 2. The plan of a class's methods as a patch that only compares, and the design of piece 10.
- `probe/native-node`: probe 5. A finished patch for piece 7, the design of 16.
- `probe/tree-check`: probe 6. The check as a finished patch that counts, and the list of causes that sizes piece 13.

**Then, as a lane gets free, in this order:**

- `probe/place-and-form`: probe 4, once probe 1 is done.
- `probe/one-evaluator`: piece 4, a finished patch.
- `probe/runtime-alone`: piece 5, a finished patch.
- `probe/all-errors`: piece 1, a finished patch.
- `probe/class-check-gate`: the class check as a step of the gate ("Before the batch"), a finished patch.
- `probe/facts-fields`: piece 18, a finished patch; the wording of its refusal is a decision to report.
- `probe/dead-code`: piece 8, by the coordinating session's new order of 2026-12-25, 01:00 UTC, which replaces "a finished patch". Nothing that the team wrote is deleted, moved or commented out (P-210). A report says for each piece of the team's code what it was meant to do and how, who wrote it, where its idea lives on, and what would finish it; the curator decides on it piece by piece. A patch only for leftovers of the revival's own, each with the commit that wrote it, and for the work done for nothing (the call stack's text for each instruction, the check that runs twice at each error), with the team's code left in place.

**Not yours:** probe 3 is done (`probe/names`). Probe 7 and piece 12 wait for the curator's answer to review-queue item 711.

At most four workers that build or run programs at a time: the machine has four processors and about 15 GB of memory. A worker that only reads does not count. Workers run on Opus at `xhigh`, as the skill says. Launch the second group without asking.

## 3. What every branch holds

- It is cut from `e9d133a8ee`, the merged tree of run 2, in a worktree of its own, and holds only what `main` is to hold: the code, the tests, and the report `explorations/perf-probes/<name>/REPORT.md`. Never merge `probe/session` into it.
- **Test first**, where a program can observe the change. Where nothing is to change, the byte comparison of the class files of both libraries and the class check show it.
- **No whole suite.** The gate of the batch that takes the patch runs them.
- **The record stays untouched:** no line in FACTS, POSITIONS, the gap ledger, PLAN, INDEX, the review queue or the skills. Two sessions that write them would give the same number twice. The report holds the new rows as drafts without numbers, the corrections with the entry's number, and the rules that a skill should learn.
- **A question for the curator** goes into the report as a decision not taken, with its options, and the worker goes on with the other parts.
- When run 2 has landed on `main` (`git log origin/main` names the landing of climb batch 44b), merge `origin/main` into each open branch, and run its proof again. A finished branch gets this once, before you call it done.
- Push the branch as the work goes, at the latest at each finished step: a container can be lost.

## 4. What you leave alone

- **`main`, `claude/worker-brief-fable-vnnuv8`, `blinded-fable` and `transcripts-blinded`: never push to them,** although the repository's settings would allow some of these pushes. You push `probe/…`, `wip/second-session-…` and `transcripts-probes`.
- No batch, no landing, no pull request, no branch deleted.
- No model's name in a commit. The footer is `Co-Authored-By: Claude <noreply@anthropic.com>` and `Claude-Session:` with your own session's link.

## 5. How you report

- **`explorations/coordinator/PROBE-STATUS.md`**, on `probe/session`: one line for each branch, with its state, its worker, what it brings and what it leaves open. Bring it up to date when a worker starts and when one ends, and push it. The coordinating session reads it there.
- When a branch is finished, read its report, check that it brings what section 2 asks for, and send the worker back if it does not. Then set it to "ready to merge".
- To the curator: short plain sentences, no codes, one line when a branch is ready. They read on a phone.
- Arm check-ins with `send_later`, 45 minutes apart, while workers run, so that the platform does not put the container to sleep. At a check-in with nothing new, answer "." alone.
- After the quota's reset on Friday, 10:00 UTC, finish what runs, and start nothing new without the curator's word.
