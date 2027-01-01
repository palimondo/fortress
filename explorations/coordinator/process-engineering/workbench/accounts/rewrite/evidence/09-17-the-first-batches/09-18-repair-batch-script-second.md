# The script of the repair batch, 18 to 19 September: my own page, written before the account was opened

**What brought it up.** The first launch of the repair batch (17 September, 19:26) died with its container. Its script had only the scatter (worker, skeptic, repair, second skeptic). The curator had already objected that evening that gather, review and gate belonged in the script (e7897bdb-ea2d). They were to be added by resuming the run, which a new session cannot do. The workers had been forbidden to commit, so the work of four agents was lost. On the 18th the script was recovered from the dead session's transcript. It lay only in a scratchpad until the coordinator committed it, when the curator asked what would survive a compaction and the switch to Fable (dff2081a-8ce6, 4588a324-ae57, commit 4aae6fdf5e).

**The evening (18:45 to 19:23).** The curator wanted the script solid before any rerun, and asked for a point in it where a hard redesign goes to Fable, sparsely, with the context handed over ready (c0f6021a-fc07). The coordinator found a trap: an agent with no `model` inherits the session's model, so now every worker would run on Fable. It proposed a judge at three points: after a skeptic's refusal, when a worker stops, and on a red gate. The judge gets the structured reports, reads little and decides; an Opus worker carries the decision out (a4b028d1-ba15). The curator agreed and added two things (fe12b7c5-44f5). Workers are pinned to `opus` by its alias, so that the script does not age, and the judge inherits the session's model, so that running out of Fable needs no edit. And could the workers commit as they go? The coordinator saw that the ban had protected only the shape of the landed commit. Workers now commit and push to `wip/<slug>`; the gather takes the branch's net change and composes one commit per rung; the branch is never merged (ccc32edc-9e50). Pushing there needed an explicit yes, and got it (b1263b52-7e1f). The curator did not recognise "cap and alias probe" and the three "decisions" as anything to decide. The probe ran: two agents at once, and the alias resolves (570325de-4574).

Three messages came while the script was being written: it must live in the repository and be recoverable from a new session (db8133c1-fd39); do agents share the prompt cache through an identical prefix (ea0fe80c-70ab); update the older document of the phases too (b44b21ea-dcad). Commit aebca84cf8 did the first and third. The second was answered, no, in the plan's section 8; the curator was told only that the claim there was corrected (41cfb4dc-a893).

**The night.** The curator had the state persisted, compacted, and said go (cc22d53c-c790, 1d5da440-465f). Launched 22:57. At 23:22 the machine restarted. The `wip/` branches held the milestones; a clause "if your branch already carries commits" was added (1ab188abe6), and the batch was relaunched at 23:28. The curator asked why it was not resumed. The right answer was given in the talk: a resume returns finished agents, and none had finished (2504aebe-a3c0, d2ca515a-cf25). But the record kept "cannot be resumed, only relaunched" (e6db75e8e5), which cost a needless rerun on 27 September (13d22a0f-e910). R1 was refused because it turned a working program into a stack overflow. The judge, its only call and on Fable, ordered a repair, and the second skeptic approved (2093d155-8dbd). Landed 03:26, gate green, 11 agents, 3 h 55 min (0a5f65ad-66ee).

**Batch 1.** The script was copied and generalised to four rungs (cb242a2d8c) and launched at 07:15. It died at 07:46:42 when a turn of the coordinator's was interrupted. At 07:50 the coordinator called it healthy from the branches alone, without looking whether the agents lived (206400f5-a99a, a22a3e04-2c62). It was relaunched at 08:24. The coordinator blamed the curator's message, though that was sent at 07:48:34; on 26 September it withdrew this: stopping a turn kills a run, a message does not (1fd3a11f-2ac2). A compaction between turns is safe (5e00ff73-1a6e). The judge was called once, for N. Landed 11:35, 15 agents (3b6e5bbd-0962).

**What came of it.** A review of the repair batch proposed eight changes to the script (71d73dc3-5485). The coordinator's own plan to reorder workers and skeptics was dropped after a fresh reviewer replayed batch 1 and found that it saves nothing; running the gate beside the review was taken instead (f7b88309-9b45). On the curator's go (34534a08-84a6) a worker made the script general, with a manifest block as the only part that a batch changes (a0fcf0a966). Model per role, `wip/` branches and the script in the repository all stayed.

---

# The account held against the days

I checked the account's figures and its less obvious claims against the talk, the commits, the workers' records, the two JUDGE.md files and the review of the repair batch. I found no wrong fact: times, counts of calls and tokens, the 2.5 percent, the 22 places, the missed passage and the order of events all hold.

## What it lacks, the weightiest first

1. **What broke off the turn at 07:46, and what to do about it.** The account says only that "a turn of the coordinator's was broken off, and the run died with it". A reader with a batch running needs the rule. On the 19th the coordinator told the curator that their message had cut the turn, and asked them not to write during a check-in (c6e8e090-a590, 63baec16-73e6, a22a3e04-2c62). The curator objected at once: "I didn't interrupt you" (de95a0d7-ee3e). The message is from 07:48:34, two minutes after the death. On 26 September the coordinator withdrew the claim: stopping a turn kills everything that runs in the background, a message kills nothing (1fd3a11f-2ac2). The curator would look for this quarrel and not find it. The other reader learns that a run can die this way, but not how to avoid it.

2. **That the record kept the wrong rule about resuming.** The account gives the right answer (finished agents come back, a cut-off one starts again). It does not say that this answer stayed in the talk, while the project's files said "cannot be resumed, only relaunched" (e6db75e8e5, and again fa25b55083). That line led to a needless rerun on 27 September (9217e3f9-8dd2, 13d22a0f-e910). Both relaunches in this account were right only because no agent had finished. Since the account shows two relaunches and no resume, a reader could take relaunching as the habit. One sentence would prevent it: look in the run's journal first, and resume if an agent has finished.

3. **The plan to reorder workers and skeptics, and why it fell.** The tool gives a free slot to the next rung's worker and not to the finished rung's skeptic, so F's skeptic began 42 minutes after F was done. The coordinator called this the first change to make. The reviewer replayed batch 1 and found that it saves 0.3 minutes, because the time lies in the stages at the end, which run one after another (3b6e5bbd-0962, f7b88309-9b45). The account says that the gate now runs beside the review, but not that this took the place of the rejected plan. Somebody who works on the script again is likely to have the same idea.

4. **Two smaller things.** The check every 30 minutes has a reason that is not given: it ends a turn, and only then are the agents' transcripts saved (ccc32edc-9e50). And a compaction between turns does not harm a running batch, which was established on the 19th from the record of the first climb (5e00ff73-1a6e).

## What could mislead

The account says that the trial "answered" the curator's question about the prompt cache. The answer went into the plan. The curator was told only that the claim there had been corrected (41cfb4dc-a893). This is small, but the curator may not remember an answer.

## What is not of these days' matter

Nothing that should go. The passage on rungs 3 and 7 of the first climb, under `open`, comes from 17 September, but it tests the reason given for the judge's place and is worth keeping.

## What it has better than my page

- It says what the judge really cost: 42 and 36 calls and contexts of 215,000 and 194,000 tokens, against the 40,000 that had been reckoned with, and why. The curator's wish for a lean judge can be measured by this.
- It notes that the reason for the judge's place does not fit the two bad rungs, whose skeptics had approved them, and that two of the three moments were never tried. I had missed both.
- `method` can be carried out as it stands: the worktrees and branches, the net change, the paragraph for a second start with its words, the form of a ruling.
- It shows what the check of inherited work found (the data race, the variables that hold a function), and why the skeptic's recommended rows were lost: the form had no field for them.

## The three things

**Would somebody who was there find the days again?** Yes. The evening is there in its order and with its reasons, and so are the night and the two deaths. The curator would miss the quarrel over who killed batch 1.

**What would somebody with the like work do differently because of it?** They would name a model for every agent, let workers push to branches of their own from the start, put all stages into one script, tell a relaunched worker to verify and not to redo, check that the agents live and not only what the branches hold, give a skeptic's recommendations a field, and expect a judge to read far more than it is handed. They would not learn from it to keep off the stop button, to look for finished agents before relaunching, or to leave the order of workers and skeptics alone.

**Grade: 4.** It is right, full and usable. Points 1 to 3 need about one sentence each.

**What in the way it is built brought the gaps about.** The account keeps strictly to its two days. Points 1 and 2 were wrongly concluded in those days and put right a week later, so the writer could tell them only by looking beyond the days. It seems to have seen the trouble in point 1, since it avoids naming a cause, but it does not tell the reader that there is a question. Point 3 fell out because the second review is told in one sentence, by what was built in and not by what was rejected.
