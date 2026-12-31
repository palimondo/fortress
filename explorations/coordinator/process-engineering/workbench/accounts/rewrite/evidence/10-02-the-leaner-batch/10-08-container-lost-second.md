# The coordinator's cloud container on 8 October: a second look

## The days, as I read them (written before I opened the account)

**What stood before.** A container had been lost once already, on 17 September, because the branch from which its session was created was gone from GitHub. The record held that lesson: if the branch is gone, a rebuilt container finds nothing to clone. But it named the wrong branch for the present session. The committing rule said that the push to `claude/worker-brief-fable-vnnuv8` keeps the rebuild branch current. In truth the session had been created from `blinded-fable`. The curator deleted that branch on 2 October in a cleaning of old branches, after a check that its content was in `main` (fb94990c). Nobody asked whether a live session hung on it. Nothing happened for six days, since the old disk lived on.

**First warning, 15:52 UTC.** The machine restarted, and its disk came back as it had been at about 14:10. A refused push showed it. The coordinator rebased onto GitHub, and no commit was lost (6e74a285). The curator asked "Are we fine?", and the coordinator said yes (d26aaec2, 4aad85ca). It recorded that the backup's log ended at 14:09, but did not check that the backup still pushed. It did not: the last snapshot of that day from the old machine is of 15:41.

**The loss, 16:50:56.** The platform had to rebuild the container and failed with `ref_not_found`. The run of the two test suites at four threads, the skill writer's uncommitted fixes, all worktrees and the scratch files were gone. Everything pushed was safe (4ccbe6cf).

**Two sessions.** At 17:07 the curator opened a new session and asked it to restore the container before any boot (39ac8ceb). It ran `setup.sh`, which took a few minutes, and looked up the old session's own record with `get_session`. That gave the cause at once: created from `blinded-fable`, which was deleted (42474533). It asked whether to recreate the branch. The curator did not answer this and settled into the new session (af55db65). At 17:17 the old session came back by itself, in a fresh container with an empty clone. It fetched `main`, ran `setup.sh` and relaunched the lost work, and wrote into FACTS that the cause was not known (810d810e, `66f7efebe6`). The curator still saw only the red error (36120abb). For a while both sessions worked as the coordinator. The new one had its corrections ready, saw two foreign commits on `origin/main` before it committed, stopped, and asked which of the two should go on (5a17d40f).

**The choice, 17:29.** The curator kept the old session and stopped the new one as a reserve, its backup hook first, so that the transcripts would not be damaged (22e230e8). Then he carried messages between the two by hand, with the order to treat the other as an "unreliable narrator and verify" (4c8133c8). That paid, since each was wrong about something and the other's check found it:
- The old session confirmed the cause. At the curator's yes it recreated `blinded-fable`, and since then every push also goes there (1e5aa2c0, 6dcca84e, 26d62331).
- The old session said that its short transcript (6 MB) had replaced the full one (250 MB) on the backup branch. That was true only of its local copy. Its pushes had all been refused, because the other session had pushed to the same branch (3bfdb6ee, 0a039503). It now saved the full transcript under a name of its own before its next push.
- The new session said that nothing had left it since 17:29. It had removed the backup hook in one of two settings files, and after a restart it pushed twice more (0a039503, fe680555). `setup.sh` had registered the hook a second time, and this was mended (33e1ef1a, `b07cc09cf8`).

**What came of it.** The lost work was done again: the writer's fixes for about 185K tokens written to the cache (a7870723), and the suites, which passed at four threads (044f0fdb). They could not be taken from the writer's transcript, because the backup had stopped after the 15:52 restart. The curator was worn out: "I'm fucking out of my mind" (866be7a7). At 18:12 all was pushed, the boot note was written anew and he rebooted the old session (0775f55b, be60bfdc). The `cloud-container` skill got the recovery steps the same evening (`9a5c09e5d4`), and the push to `blinded-fable` stands in `committing.md` to this day. On 7 November a container was lost again. The clone was there after a fetch, the setup took some minutes, the full transcript was put under its own name, and the lost planner was started again within a quarter of an hour (28aa3330, e5d12e1c).

**What I would tell a successor.** Look up the source branch with `get_session` instead of trusting a note. Before a branch is deleted, ask which live session was created from it. After any restart, check that the backup pushes. Let only one session coordinate and back up, and look at `origin/main` before the first commit after a recovery. Let workers commit early.

---

# The account held against the days

The account is `10-08-container-lost.yaml`. My page above was saved before I opened it and is unchanged since. One sentence there claims too much: I did not check in what state the repository was found on 7 November. The coordinator says only that it was "fetching `main`" (28aa3330).

I found no false statement about 8 October in the course. The faults lie in the method and in what the account calls open, and they come from what happened later.

## What it lacks or has wrong, the weightiest first

1. **Step 5 of the method is overtaken, and nothing says so.** It tells the reader to hold the backup's lock, run `git reset --hard` on the backup branch and copy the full transcript aside by hand.
   - Since 23 December the backup script does this itself. Commit `ff6f255a41` on `transcripts-blinded` is titled "The backup keeps the old snapshot of a transcript that no longer starts with it". I read the script and its commit title, and did not run it.
   - A reader in a lost container would do delicate hand work on the only copy of the transcripts for no gain. This is the one place where the account could do harm.
   - The account should tell the step as what was done on 8 October, and say that the script now does it.

2. **The step did not fit the ordinary case even before that.** It says to compare the transcripts "before a backup is pushed", but step 1 runs `setup.sh`, whose last stage makes a backup and pushes it. On 8 October the push was refused only because a second session was pushing. With one session it goes through.
   - That happened on 7 November. Snapshot `5fea714b24` took the full transcript off the branch on GitHub, and `d3db6f2b66` brought it back from the snapshot before (e5d12e1c).
   - The account half sees this ("here it was the first of those that were refused"), but does not say what to do when the push succeeds: take the full transcript from the git history of the branch.

3. **Something is called open that was closed the same evening.** The account says that the script of the climb batches still named only the old branch and that this was put on a list. The redesigned script of 22:20 UTC pushes to `blinded-fable` as well (`e020159857`; the line is `PUSH_BRANCHES` in `climb-batch-workflow.js`). A reader would look for a fault that is gone.

4. **The end of the other open point is missing.** The account rightly says that nobody looked at the backup after the restart at 15:52, and it explains well why the backup stopped. The skill now has the answer: after a rollback, read the last line of the backup's log (`cloud-container`, `references/stops.md`, step 4 of the recovery). The account leaves the reader with a gap.

5. **Two lessons can only be guessed from the course.**
   - Before a branch is deleted, ask whether a live session was created from it. The account tells the fault very well ("whether a branch still held something, and not whether something still used it"), but the method begins after the loss and has no step that prevents one.
   - Workers should commit as they go. The writer's edits were lost only because they were not committed. On 7 November a planner was lost in the same way, and only then was it told to commit as it went.

6. **A small thing for the one who was there.** The curator's state at the end is reduced to "had lost two hours". He wrote that he was "out of my mind" from losing the container, restoring it and switching back, and he asked how to get back on track (866be7a7). The coordinator then wrote the boot note anew, and he rebooted it. This is how the episode ended, and the account stops at 17:55, before it.

The cost of 185,000 tokens is what was written to the cache. The coordinator named 56,000 tokens of output beside it (a7870723). This changes little.

## What does not belong

Nothing is foreign to the topic. Steps 1 and 2 of the method repeat the `cloud-container` skill (`references/container-loss.md`), which is loaded for such a case and is kept current. A pointer to it would age better than a copy. The field `docs` names the older `remote-container.md` and not this part of the skill.

## What it has better than my page

- It found that the curator's report of 2 October named the branch to the coordinator, which answered the other points and passed over this one (0b140b15). I had only seen that nobody asked.
- It explains why the full transcript survived by luck, and that an ordinary merge and push would have destroyed it.
- It says that no warning came when backups failed, neither in the afternoon nor in the evening.
- Its step 4, on taking the hook out of both files and then looking on GitHub, is more exact than anything on my page.
- It keeps apart what was known and what was only inferred, for example that nobody found out why the platform rebuilt the container.

## The three things

**Would somebody who was there find the days again?** Yes. The order, the two sessions, the choice, the messages carried by hand and the error that each found in the other are all there and right. Only the exhausted end is missing.

**What would somebody with the like work do differently because of it?** They would look up the source branch with `get_session` instead of trusting a note, look at `origin/main` before the first commit after a recovery, have one session chosen before either works on, and check a session's claim about its backup on GitHub. All of this is worth having, and the third and fourth steps stand in the skill less clearly or not at all. But they would also do step 5 by hand, which the script now does.

**Grade: 4.** The course needs no change but its end. The method needs step 5 rewritten, and the open points need their later answers.

**What in its build brought this about.** The account closes with its own day. Its field `method` is written as an instruction for today, but was drawn only from what was done on 8 October, and `open` was drawn from what was said that evening. Neither was held against the later scripts and skills. For each instruction and each open point, one look at the present script or skill would have shown the faults 1, 3 and 4.
