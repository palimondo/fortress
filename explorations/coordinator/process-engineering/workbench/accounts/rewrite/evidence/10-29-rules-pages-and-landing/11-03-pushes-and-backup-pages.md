# The slow pushes and the failed backup, 3 to 5 November 2026

## The days, before the account was opened

**What brought it up.** On the evening of 3 November the curator had sent four messages in five minutes and got no answer. The coordinator sat in one command that recorded a sentence, committed it and pushed: 4 min 58 s (work block 89de7a1a-01f4, 18:41). At 18:47 the curator asked what was going on, told the coordinator to send a worker to time the last pushes, and asked by the way: "Is our transcript backup process also affected by this?" (b854791a-e1bf.4).

**The pushes.** The worker (a3a095d461018cec9, first report 18:56) measured this:

- Each request to GitHub's git servers waited 5 to 6 s, on and off. At 18:49 the path was fast (`ls-remote` 1.3 to 1.6 s), at 18:54 slow (10 to 11 s).
- One push makes about four requests. The coordinator's command made three pushes one after another and then an `ls-remote`: 57 to 247 s that evening, 8 s in the morning.
- The commit cost nothing. The retry loop had never retried, because `git push | tail` returns the exit status of `tail`. So it would also have hidden a failure.
- Whether the wait lay in the container's proxy or at GitHub could not be separated from inside. The worker thought the proxy likelier, and said that this was not proved.

The coordinator passed this on (0fcb72c4-88e9, 19:00). From then on it pushed the three refs in one command, in the background.

**The backup.** The worker also found that the backup was not slow but dead. Its worktree, `/home/user/fortress-transcripts-blinded`, was gone, and with it the script that the Stop hook calls. The hook failed at each turn's end and nobody was told. The last snapshot was of 00:33 UTC. The coordinator had the same worker re-arm it. The first pass took 407 s, and all 18 hours were saved, since the transcripts still lay on the disk. At 19:06 the curator asked whether it was restored: "It is of utmost importance that this process works" (7f58cfb9-9942). It was (b38f3b1b-9732). The curator then asked whether the whole store of transcripts was on this machine, and about disk and load (ee6ab440-47d7). It was all there, 7.6 GB were free, and the load was low (b7140e0f-2881).

**The cause that was told is wrong.** The coordinator first blamed the VM restart of 17:40, then "corrected" this to the restart of 01:42 (64b2b8fd-7de5). In fact the coordinator had removed the worktree itself. At 01:18:59, with 2.1 GB of disk left during climb batch 25, it ran `git worktree remove` on four "clean worktrees whose branches are pushed", and this was one of them (call b26166e3-4422; result at 01:19:10: "removed fortress-transcripts-blinded"). That was 23 minutes before the restart. The boot note of that night says so (`4c831fd8a9`, BOOT.md). The line fell out when the note was written anew at 05:46 (`fac7e1d315`), so nobody met it in the evening. (This sentence was corrected after the page was first saved; the first version said that the line was still there.) I found no message of these days in which the curator was told. The worker had written only "possibly since the restart at 01:42".

**How it went on.**

- 4 November: the curator saw dots in the chat. Each push in the background woke the coordinator when it ended, and it answered with a dot (0199b33a-fe4b). The curator asked whether the process had been modified (c297a995-4aa5). The coordinator went back to pushing in the foreground, in one command, now about 15 s (7dead960-8e3b).
- 5 November: the backup's own push failed now and then, and the next pass made up for it (fca18235-7bb9). After the restart of 14:59 a pass was run by hand, and it was sound.
- 5 November, 23:17: pushes to `main` failed with GitHub's "fatal error in commit_refs". A push with `--no-thin` to a scratch branch brought the objects over, and then the normal push went through at 23:27 (`61f1c6a934`, boot note).

**What came of it.** Both rules reached the skills on 5 November. `committing.md`: one command for the three refs (`d7d81a2f1c`), then with `--atomic`, without a pipe, and wait for its end (`8580e0100a`). The coordinator skill: look at the backup at every boot and after every restart (`7aefb06acc`). The cold read then made that usable: re-arm only if the worktree is missing or broken, otherwise run one pass by hand (`adccafbbae`). The rule finds a dead backup. It does not stop anybody from removing the worktree to free disk, and nobody asked for that, because the cause was believed to be the restart. On 5 December the record of climb batch 38 again proposed this worktree for removal. It was caught before it happened (`9f8affdc13`).

## The two accounts against the days

Two accounts cover these days: `11-03-slow-pushes.yaml` and `11-03-backup-failed-silently.yaml`. They are held here together. What follows was checked after they were opened.

### The backup's account

1. **Its cause is wrong, and this is the weightiest fault.** It says that the folder "was lost in a restart", in its title, under `wrong` and under `why`. The coordinator removed the folder itself, 23 minutes before that restart, to free disk (call b26166e3-4422, 01:18:59, and its result at 01:19:10). The account noticed that something did not fit: "Why the restart took this folder, when the project's other checkouts were still there, was not found out." The answer was in the boot note `4c831fd8a9` and in the raw transcript. The reader who was not there learns to distrust restarts. What they need to know is this: "clean, and its branch is pushed" is the usual test for removing a worktree, and the backup's worktree passes it, although the backup runs from there. The danger came back on 5 December (`9f8affdc13`). The account should also say that the curator was told the wrong cause (64b2b8fd-7de5), and that I found no correction in these days.

2. **It gives the first form of the rule, which was replaced two hours later.** The account says: re-arm the backup before any other work if the snapshot is older than the machine's last start. That is `7aefb06acc` (13:08). The cold read's fixes, `adccafbbae` (15:09), took it back, because an older snapshot is normal at the first boot after a restart: the backup runs only at the end of a turn. Since then: re-arm only a missing or broken worktree. If the log's last line is older than the start or says `push=failed`, run one pass by hand and read the new line. The title also states the old form as what holds "since then". The account does not name `adccafbbae`. Whoever follows the account re-arms a sound backup.

3. **What it says under `worked` is false.** "Both times the snapshot was newer than the start" holds for the first check of 5 November (snapshot 12:27, start 11:12). At the second, the machine had started at 14:59:36, and the last snapshot was of 13:09:10, with `push=failed`. The coordinator then ran a pass by hand, and the snapshot of 15:03 went through. This second case is the very one that led to the better rule. At the first check, too, the log's last line said `push=failed`, which the account leaves out.

4. **It leaves out that the backup's push also fails now and then**, and that the next pass makes up for it (fca18235-7bb9). Without this, a reader who sees `push=failed` once does not know whether to worry.

5. **It has these things better than my page:** that the fault was found only by chance, through the curator's side question; that the check looks at the result and not at whether the hook is set up; and that the hook itself still gives no sign, which is the right open point.

### The pushes' account

1. **The title promises too much.** It says that one `git push --atomic` "took the wait away". One command saves requests, but the wait on each request stayed, on and off. I measured the calls that contained a push in the transcript. In one command they mostly took 2 to 8 s on 5 November, but some took 45 to 71 s (07:29, 12:27, 15:01, 15:10). These times include what else the call did. `--atomic` has nothing to do with speed: it came on 5 November from a cold read, so that the three refs move together. The body says this correctly, and only the title mixes the two.

2. **The failure of 5 November, 23:17, is missing.** Pushes to `main` failed several times with "fatal error in commit_refs". A push with `--no-thin` to a scratch branch brought the objects over, and then the normal push went through (`61f1c6a934`). It lies within the account's days and topic, and it is the one thing here that a reader could need at once and would hardly find alone. The skills do not have it today (searched for `commit_refs` and `no-thin`). It should be told as seen once. Its cause is not known.

3. **The rest is right and well told**: the measurements, the limit of what could be seen from inside, the loop that hid failures behind `tail`, the dots in the chat. The passage on the dots is clearer than mine. "Some 15 seconds" is the coordinator's own figure. The measured calls were mostly shorter.

### Between the two, told in neither

- How they hang together: the dead backup was found by the worker who measured the pushes, and only the backup's account says so. The pushes' account does not point to the other one.
- The chain from low disk to the removed worktree to 18 hours without a backup. It belongs into the backup's account.
- The curator's question of 19:09, whether all transcripts are on this machine for the scouts, and the answer (b7140e0f-2881). A small gap: it changes little for a later reader.

## Verdict

**Would somebody who was there find the days again?** In the pushes' account, yes. In the backup's account they would know the evening again, but they would find the same wrong cause that was told to them then.

**What would somebody with the like work do differently because of it?** From the pushes' account: push in one command, without a pipe, and wait for its end. That is right, and the skill says it too. From the backup's account: check the backup after each restart, which is right, but re-arm it too often, and still remove its worktree when the disk is full.

**Grades.** The pushes: 4. With another title and the failure of 23:17 it needs nothing more. The backup: 2. It reads well, but its cause, its rule and its proof are each wrong.

**What in the way it is built brought this about.** The backup's account rests on what the coordinator told the curator, and the fields `from` name only such messages. The removal stands in a tool call, whose description names no folder ("Remove four clean worktrees whose branches are pushed, to free disk for the batch"), and in the boot note. The talk of the evening does not mention it. The field `commits` stops at the first commit of the rule, so the correction two hours later was not seen. And where the account itself wrote "was not found out", that was the place to look into the night before, outside the phases that it was given. The cut into two files had a smaller effect: each file is complete in itself, but the failure of 23:17 fell out, perhaps because it is told only in the work and in the boot note.
