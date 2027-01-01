# Climb batch 1 on the morning of 19 September: watching a batch in the background, and what can stop one

## The days, before the account was opened

**What brought it up.** The repair batch had landed in the night. At 06:54 UTC the curator asked for the next climb to be launched with the new pipeline script (f6432d59-ab0c). Batch 1 started at 07:15 as a Workflow run, `wf_a29fd04b-a9a`: four rungs (F, M, N, T), two agents at a time, each rung on a pushed `wip/` branch. A check-in was armed for 30 minutes later, silent unless something was wrong (ab6d01a4-083d).

**The death, and that nobody saw it.** The check-in opened a turn at 07:46:30. At 07:46:42.118 the transcript of the session has `[Request interrupted by user]` (record 9732c5c5-9dd8), and both rung agents stop on that same millisecond. The curator's next message came at 07:48:34, 112 seconds later (015e07f6-2acf): why can the review of the repair batch not run now, since nothing depends on the batch? The coordinator looked at the journal and the branches, said "the batch is healthy" (206400f5-a99a), launched the review worker and told of the batch as "well along" (d1e99abb-499e). The branches only held what had been pushed before the death. At 08:20 it still said "nothing wrong" (71d73dc3-5485). Only the check-in of 08:22 looked at JVMs and at the last timestamps of the transcripts: no JVM, both frozen for 36 minutes. So the run was dead for 37 minutes before the relaunch at 08:24 as `wf_3b5a273c-a80`, from the same base (c6e8e090-a590).

**What it cost.** New workers read the branches and worktrees and went on from there. F verified and was done in 14 minutes, M in 17, and M's second pass found a Java site for `Nothing` that the first had missed (a22a3e04-2c62). About half an hour of two agents was lost.

**The wrong cause.** The coordinator told the curator that their message had cut the turn, and wrote it as a rule into FACTS and `remote-container.md` (`fa25b5508`): a message in the middle of a turn kills the batch, and a run is "relaunched, never resumed". The curator, who saw a card on the phone that did not move, asked whether they must now keep silent and how they could know that anything runs (693a29b6-39d0), and then objected: "I didn't interrupt you" (de95a0d7-ee3e). The coordinator promised exact timestamps, and its table then put "your message arrives" inside the check-in turn without giving its time, which would have refuted it (a22a3e04-2c62). In the same answer it did admit that its "healthy" of 07:50 was wrong, and put the liveness check first in the check-in's brief.

**How a batch is read.** At 09:01 and 09:21 the coordinator answered from transcripts, pushes and JVMs, and explained the card: an old snapshot, times only for finished agents, no row for agents not yet started (63baec16-73e6, c73f90ab-99f1). A freed slot goes to the next rung's worker and not to the finished rung's skeptic, so F's skeptic waited 42 minutes.

**The compaction.** The curator wanted to compact ("contact" was a mishearing, 97206c31-9eb8). The coordinator said no for lack of evidence (b20a4e2a-5707), and after the curator's "dumb zone" said it was probably safe (f285af47-0905). The curator proposed the way to know: let a worker search the eight-rung climb for a compaction (49736f0c-3d9f). Six minutes later there was the evidence: the run of 17 September had lived through two, both between turns (5e00ff73-1a6e, `02d083366`). The coordinator moved the check-in to 10:29 to leave a window, and put into the README what to read after a compaction, with the journal and the last timestamps before any word about a running batch (9f3f9f0f-df24, `9d053586b`). The curator compacted at about 09:45, the run went on, and the boot said so from live timestamps (073624e4-c3be).

**The end.** While the batch ran, workers did the audit of C4, the explainer and the audit of the tests beside it, and held their commits until it had landed. Skeptic N refused over `0 MOD -1`, a judge ordered a repair (106aa291-6351). The Stop hook asked for commits that belonged to the run; the coordinator rightly declined, and the curator wanted to hear no more of it (1512a282-90af). The gate was green at 11:33, and batch 1 was reported as landed at 11:56 (3b6e5bbd-0962).

**What came of it later.** Both rules were wrong. On 26 September the same thing killed batch 5. The curator named the stop button under the thumb (bbf20ebd-f868), and an audit found that 11 messages sent into busy turns had harmed nothing, while four interrupts had killed seven agents (1fd3a11f-2ac2). On 27 September a resume was tried for the first time and worked; "never resumed" had been copied from a case where no agent had finished yet (13d22a0f-e910). Since 10 December background workers have outlived every interrupt (`references/delegating.md`, "Interrupts and process stops"). What stands from the morning: pushes show what was done and not that somebody is alive; a compaction between turns does no harm; milestones pushed to a branch make a death cheap.

---

# The account, held against the days

I checked the account's times and figures in the raw transcripts of the session and of the 17 agents, and in the commits. I found one small slip, named below. Everything else that I checked is right.

## What it lacks, the weightiest first

1. **Its three open questions were all answered within eight days, and it does not say so.** This matters most to the reader who was not there, since an open question invites them to keep the old caution or to find out anew.
   - *What broke off the turn.* On 26 September the curator named the stop button on the phone, under the thumb (bbf20ebd-f868). The record cannot prove the button, but the audit settled that it was a stop and no message (1fd3a11f-2ac2).
   - *Whether a directly started worker dies too.* The same audit says yes: seven of seven agents of both kinds died in four interrupts (`coordinator/interrupt-archaeology/judgement.md`, commit `cd99b80e70`).
   - *Whether a run can be resumed.* On 27 September it was done and worked (9217e3f9-8dd2, 13d22a0f-e910; FACTS corrected in `ce846a5cb`).
   - Today's skill adds that since 10 December background workers have outlived every interrupt, 25 of 25. So even the title's "both workers died with it" tells of a platform that behaves otherwise now.

   One line under each question, or one line with the two later days and the file, would do. If the accounts are meant to end with their own days, the pointer is still needed, because `docs` and `commits` do not lead there either.

2. **It does not say that the wrong cause became a rule and did harm.** It says that the request to write only between turns "was not taken back". It was taken back on 26 September, after the curator had arranged their messages around the check-ins for a week (701065ba-0458, efef69b1-014f) and after batch 5 had died of the same thing, blamed on a message once more (d54f4d42-b397). Somebody who was there would name this as what the morning led to.

3. **The second lesson stands only in the story.** `test` tells how to see whether a run is alive. How to find what stopped it is as useful: put the time of the line "[Request interrupted by user]" beside the time at which the curator's message was queued. The course does this comparison very well, but a reader who goes to `test` for what to do will not meet it.

4. **Smaller: why the finished rungs had no skeptic.** A freed slot went to the next rung's worker, so F's skeptic began 42 minutes after F was done (c73f90ab-99f1). Whoever watches a batch meets this as an apparent standstill, and the curator asked about it. The account leaves it out.

## What is not of these days' matter

Nothing that should go. The false "fine" of 17 September is from an earlier day, and it earns its place: it shows the same fault coming from another sign.

## What it has wrong

Only a trifle. It says that the repair of N "was under way" at 10:08, 10:16 and 10:27. By 10:21 the repair was done, and at 10:27 the second skeptic was at work. This changes nothing for either reader.

## What it has better than my page

- **A count of zero Java processes proves no death.** It was zero for the dead run at 08:23, and also at 09:21 and 09:28 with two agents writing. I had taken the count for a good sign, as the coordinator did. This is the most useful sentence in the account for the next one who watches a batch.
- **Two messages of the same morning, at 09:22:00 and 09:31:46, were held for two and three seconds while a turn closed, and the batch ran on.** So the evidence against the coordinator's rule was there on the day. I had missed it.
- **The same fault came back after it had been admitted.** At 10:08, 10:16 and 10:27 the coordinator told of the skeptics of N and T from a look at 09:48, when both had finished and one had refused. I had read these messages and not noticed. The rule drawn from it, to give the time of the last look, is right.
- **Why the false report was possible.** The journal shows "started" for a dead agent and for a working one, and the timer's message did not say how a dead agent is known.
- **That a resume would have given nothing back here, with the reason.** This is exact where FACTS was not.
- The cost of the first start, 561,095 tokens, and the four outputs of F that `.gitignore` had kept out of the commits.

## The three things asked

**Would somebody who was there find the days again?** Yes. The death, the false "healthy", the discovery, the curator's doubt and objection, the compaction and the landing are all there, in order and with the right weight. They would miss only what came of it a week later.

**What would somebody with the like work do differently?** They would read the last record of each agent's transcript before saying a word about a run. They would not trust pushes, the journal's "started" or a count of processes, and would give the time of their last look when they mention the run in passing. They would move the timer before a compaction. But they might still believe that nobody knows whether a run can be resumed, or what an interrupt does to an ordinary worker, and so relaunch or hold back without need.

**Grade: 4.** It needs the later answers to its open questions, and the comparison of times as a second point in `test`. The rest can stand as it is.

**What in the way it is built brought the fault about.** The account looks only at its own day. "Open" therefore means "open that evening", while the reader months later takes it for "open now". The field would need either the later answer or the date up to which it holds. And `test` has room for one question only, here whether a run is alive, so the second lesson stayed in the story.
