# 2026-09-29: the slow backup hook at the end of each answer

## What these days were (written before the account was opened)

At 15:51 UTC the curator asked why it took so long, after an answer could be read, until the app showed it as finished and offered the play button, with which they have answers read aloud. They suspected the hook that backs up the transcripts after every answer, and asked for analysis only: "let's not break a working system" (e2782edf).

The coordinator read the times that the session itself records for each Stop hook. Over 88 stops, the backup took a median of 31 s and once 8 minutes; the platform's own git check took under half a second. In 43 of the 88, the git check complained of untracked or uncommitted files. That forced one more short turn over the whole context (the "." replies), after which both hooks ran again. It proposed (1) to ignore two `__pycache__` folders, (2) to run the backup in the background, and (3), only if needed, to copy only what had changed. It recommended 1 and 2, "one line each" (7deb92e5).

The coordinator had said that every run copied all 830 MB again. The curator doubted it. They wanted 1 and 2, an explanation of 3, no needless work for the machine, and thorough tests if the script was made smarter (ea0a73ff). Only then did the coordinator read the copier, and it corrected itself: only changed files were written, but all were read and parsed, twice. It excluded the folders in the clone's ignore file and gave a worker both 2 and 3, with five tests to pass before the live scripts were exchanged by an atomic rename (7fdf1374; brief of a4f700e7).

The worker measured about 17 s in the copier, about 7 s in the push, and little in git's other steps. Then auto mode's permission check blocked each of its commands, even `ls`. Nothing live had changed (fc399ae0). The curator switched to manual approval (70e85ce9). The coordinator resumed the same worker, and it never took another turn; that came out when the curator asked after three minutes whether it was running (fcbf5dff, 90d2420d). A fresh worker with the first one's measurements and drafts did the job from 16:18 to 16:55.

That worker found the accepted cause wrong. With the draft's single pass, a full run fell only from 21.5 to 19.4 s. A profile showed that the time went into building the 161 MiB transcript as one Python string, which a single emoji makes 640 MB large. The copier now works on bytes, and skips files whose size and time of change are as before. Old and new output were identical over 1012 files and 17 steps of edge cases; the hook was tried on a scratch clone with two quick stops and with kills halfway. It also cured a fault that the first worker had found by reading: git's background housekeeping inherited the backup's lock, and every backup asked for meanwhile was skipped in silence (report of afdfdbd0; commit 974d9be79 on `transcripts-blinded`).

The session now waited about 0.01 s instead of about 25 s; a pass takes about 10 s in the background. The price: a container that dies within those 10 s loses that turn's snapshot (784fa3dc). While the session stayed in manual mode, batch 6.5b's gate judge had waited about 30 minutes for an approval (462601cd). At the curator's wish the coordinator compared the remote branch's last commit and the count of records with the live file (eefa1a04), and the hook's recorded times before and after: median 26 s against 12 ms (b66d61f5, 27471c05).

What remained was the extra turn that the git check forces, now over 6.5b's unpushed commits. The curator did not recall that hook; it is the platform's (7535a063, 2d6cfcc7). They switched to manual mode again and asked to be rid of it (010d4a42). The coordinator put an empty script in its place. The launcher writes the hook back at each start of the process, and the coordinator promised to switch it off again each time (9bff78aa). At 17:27 auto mode refused to let it schedule that, so it took the promise back: after a restart it needs the curator (e71333e6).

At 18:07 the copies of the scripts and `remote-container.md` on main were brought up to date (74ecbba76e), and `__pycache__/` went into `.gitignore` (eb907bed29). On the next day, after a restart, the git check was back and cost turns again (a31e068e, 8bcd1e48). Much later, on 2026-10-19, a switch in the repository ended that (`cloud-container`, `references/hooks.md`).

## The account held against these days

I checked the account's figures and its order of events against the messages, the two workers' briefs and reports, the commit 974d9be79 and the script as it was committed. I found nothing wrong that would mislead a reader. What follows is small beside that.

**What it lacks, the weightiest first**

1. **What became of the git check.** `open` ends with "it would take manual approval or a permission rule", as if that still held. The hook came back with the next restart. On 2026-09-30 the curator complained of it again (a31e068e) and recalled "We killed the git-check last time" (5e45322c). The coordinator then only added a folder to the clone's ignore file (8bcd1e48). Since 2026-10-19 the repository's `.claude/hooks/git-check-off.sh` empties the script by itself at every start and every turn's end (commit 02ac0fb152; `.claude/skills/cloud-container/references/hooks.md`). A reader months later who meets a git-check reminder would, by this account, ask the curator for manual approval, which is no longer needed. One sentence with the path mends it. That lies after the episode's day, but `open` is the place where a reader looks for what still holds.

2. **What the coordinator took from the 30 minutes that the batch waited.** The account tells the wait, and that manual approval applies to every agent of the session. It leaves out how the wait came about and what followed. At 16:22 the coordinator had told the curator "Nothing else running needs this mode" (27f04a53), and did not say that batch 6.5b's agents would now wait for approvals too. Its message of 16:56, that the backup was done, did not ask for auto mode back either (784fa3dc); that came only at 17:13 (462601cd). At 18:16 it promised to say so the next time that the curator switches to manual mode while a batch runs (2bcce168). The account names this very message among its sources (`2bcce168-c37a.5,11`), but its text does not tell the promise. For a coordinator this is the one thing here to do differently towards the curator, and the reader has to work it out.

3. **Where the description of today stands.** `docs` names `remote-container.md` and the README of the reference copies. The instructions that are now in use, with the way to read the log and the blind spots, are in the `cloud-container` skill, `references/hooks.md`. The reader who has to repair the backup would be helped by that path. This is a small matter, since `remote-container.md` itself points to a skill, though under that skill's older name.

**What is slightly off**

- The account says that the push loop covered "what the hook protects, work that is not pushed". The hook also complains of work that is not committed, and the loop does not cover that. While a batch held main, the loop pushed to a backup branch and not to main. Neither changes what a reader would do.
- The account says that the true cause "stood in the worker's report and in the commit". That is so, but the commit's first paragraph still gives the old cause, the reading and parsing twice, and only a later paragraph gives the true one. Somebody who reads just the top of the commit is misled, which makes the account's own telling the more useful.

**What is not of these days' matter**

Nothing. The POPL paper, the audit's items and batch 6.5b ran through the same hours, and the account leaves them out except where the batch waited.

**What it has better than my page**

- It says that running in the background was alone enough to end the wait, and that the work on the copier served the machine. My page leaves the two mixed.
- It says that the coordinator never told the curator that its explanation, given twice, had been wrong. I had missed this, and the messages 784fa3dc and 462601cd bear it out.
- It explains the lost snapshots with their count, 32 of 2,077 runs, and marks this as what the worker supposed.
- `method` and `test` can be used again for any script that runs unattended and must not break: a request file with one runner, a second look after the lock is let go, old and new compared byte for byte, and exchange by renaming.

## The three things at the end

**Would somebody who was there find the days again?** Yes. The late play button, the doubt about the 830 MB, the worker that was reported as resumed and was not, the request for proof on the branch, and the hook that the curator did not remember are all there, in an order that can be followed. They would miss only the coordinator's promise to warn before the next switch to manual mode.

**What would somebody with the like work do differently because of it?** They would profile a slow script before they hand on a cause. They would read a script before they say what it does. They would start a fresh worker when the permission check has blocked one, and not send it a message. They would build the tests against the old output before they exchange a script that runs live, and they would check a backup at its far end. They would know that manual approval holds up every agent, but not that the coordinator is to say so beforehand. About the git check they would do something that is out of date.

**Grade: 4.** Two sentences would bring it to 5: one in `open` on the switch of 2026-10-19, and one in `course` on the promise of 18:16.

**What in its build brought the shortfall about.** The account stops at the last message of its day. That suits `course`, but `open` is written in the present tense and is read months later, and nobody looked there at what has happened since. The promise was lost in another way: the wait is told as a price of manual approval, a fact about the tool, and so the coordinator's own part in it, and what it resolved, had no place in the sentence, although the source was at hand.
