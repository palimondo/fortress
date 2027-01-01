# The script of the repair batch, 18 to 19 September

## My page, written before I opened the account

**What brought it up.** The repair batch (two repairs, R1 and R2) had been launched on 17 September from a script that ended after the workers and their skeptics. The later stages were to be added by resuming the run. The container died, with every worktree uncommitted, and about 798,000 tokens of work were gone; a run resumes only in its own session (83b0cf54-8c67, 9c544ac1-de1f). The script was fished out of the dead session's transcript, and at 17:56 it still lay only in a scratch folder. It was then committed as `explorations/coordinator/repair-batch-workflow.js` (4588a324-ae57, 35a470f4-1d07).

**The evening.** The coordinator, now on Fable, wanted to add the missing stages and launch. The curator first wanted the script "solid" (c0f6021a-fc07). Three things were settled.

1. *Which model does what.* The curator asked for Fable only at a point where a way is not found, "sparsely so that it doesn't have to gather all the contexts by running multiple tool calls". The coordinator warned that an agent without a model inherits the session's, so now all would have run on Fable. It proposed a judge at three points: after a skeptic's refusal, when a worker stops, and at a red gate; the judge decides, an Opus worker carries it out (a4b028d1-ba15). The curator agreed to all three, wanted the others pinned to "just opus", and wanted the judge to inherit the session's model, so that running out of Fable needs no edit (fe12b7c5-44f5).
2. *Where the workers keep their work.* The curator, from the loss, asked whether workers could commit as they go, on temporary branches. The coordinator found that the ban on commits had protected only the shape of the final commit, and that the branch need never be merged: the gather takes its net change against the base and makes one clean commit for each rung (ccc32edc-9e50). Pushing to other branches was forbidden, so it asked for an explicit yes, and got it for `wip/` branches (b1263b52-7e1f).
3. *Where the script lies.* In the repository, so that a new session can recover it (db8133c1-fd39), with the design text brought up to date (b44b21ea-dcad).

A probe of four tiny agents showed that two agents run at once, that the alias `opus` resolves, and that the shared opening of the prompts is not cached between agents, against what the plan had said. All of it was committed ten minutes after the yes (`aebca84c`, 41cfb4dc-a893), and the launch was written down as five steps before a compaction (`49ee5e91`, 87bd335c-a520).

**The night.** Launched at 22:57 on the curator's word (1d5da440-465f, 8b0553af-c585). At 23:22 the machine restarted. The disk and the pushed commits survived, the run did not. The coordinator added one clause to the prompts (a worker whose branch holds commits verifies them and goes on) and relaunched at 23:28 (78db2f7b-8466). To the curator's "Why not?" about resuming it answered that a resume replays only finished agents, and none had finished (d2ca515a-cf25). R1 was refused, the judge on Fable ruled once, the repair passed (2093d155-8dbd). Everything landed at 03:22 behind one green gate: 11 agents, 2.6 million tokens, 3 h 55 min (0a5f65ad-66ee).

**Batch 1.** On the curator's word to use the new script for the next climb (f6432d59-ab0c), it was copied for four rungs as `climb-batch-workflow.js` and launched at 07:15 (`cb242a2d8`, ab6d01a4-083d). That run died at 07:46, when a check-in turn of the coordinator was interrupted. At 07:50 the coordinator called the batch healthy, from the branches alone; the death was found at 08:22 (c6e8e090-a590, a22a3e04-2c62). The branches saved it again. The coordinator told the curator that their message had cut the turn. They objected, "I didn't interrupt you" (de95a0d7-ee3e), and were right: on 26 September a worker found that stopping a turn kills a run and a message does not (1fd3a11f-2ac2). Batch 1 landed at 11:35 with 15 agents and one judgement, on N (3b6e5bbd-0962).

**What came of it.** A review that the curator wanted at once, not after the batch (015e07f6-2acf), measured the script (`repair-batch-review.md`). Committing to the branches cost 2.5 % of the time and turned a total loss into some 20 minutes of checking, which also found two defects. The judge was called once in each batch, but not as lean as promised: 42 tool calls and 215,000 tokens, against "roughly 40k input, a handful of tool calls". Small things slipped through: two ledger rows that a skeptic had recommended were never opened, since the script had no field for them, and logs named `.out` were ignored by git. The coordinator's idea to reorder workers and skeptics was dropped when a reviewer's replay showed a gain of 0.3 minutes; the time lies in the serial stages at the end (f7b88309-9b45). On 19 September at 17:06 the script was made general, with only a manifest to change for each batch (`a0fcf0a966`). Judge, `wip/` branches and the single script still stand in the batches of December.

---

## The accounts, held against the days

Three accounts share these days: the judge (`09-18-judge-on-fable`), the branches (the evening and night in `09-17-lost-container`), and the script in the repository (the last part of `09-17-batch-design-not-run`). I checked their statements about these days against the talk, the commits, the script, `repair-batch-review.md` and the two `JUDGE.md` files. Almost all hold. The trouble is what lies between them.

**1. The morning run of batch 1 is told in none of them, and it is the event of these days that teaches most.** The run died at 07:46, when a turn of the coordinator was interrupted. At 07:50 the coordinator reported "healthy" from the pushed branches, which say nothing about whether an agent lives. It found the death at 08:22, by looking at the last time stamps of the transcripts and at the running JVMs. Then it told the curator that their message had cut the turn. They denied it, and a worker proved them right on 26 September: a stopped turn kills a run, a message does not (c6e8e090-a590, de95a0d7-ee3e, a22a3e04-2c62, 1fd3a11f-2ac2).
- The curator would miss this first: it was the quarrel of that morning.
- A newcomer learns from it to check life by time stamps and processes, and not to explain a death by what the curator did.
- `lost-container` claims the days to 19 September and says under `worked` only "on the first night". The branches' second rescue, seven hours later, is missing there too. I have not looked whether an account outside these three tells it.

**2. Nothing says that the three matters were one conversation.** In half an hour (18:54 to 19:23) the curator, with the loss of the 17th behind them, asked for a "solid" script before any launch. Model, branches and place of the script were settled one after the other and went into one commit, `aebca84c`. Each account tells its third as if it had come up alone, and none names the other two. Somebody who was there has to put the evening together again. Somebody who was not there does not see that the coordinator had proposed only to add the missing stages and launch (9286998b-c52b), and that the curator's wish to talk first brought the design that survived the night.

**3. On resuming a run, the accounts leave the reader with half the truth, and the half is out of date.** `lost-container` says "All stages are in one script, so that no run has to be resumed", and both 17 September accounts say that a run resumes only in its own session. That is right.
- After the restart, however, the session was the same one. The curator asked why the run was not resumed, and got the real rule: a resume gives back each finished agent and starts an unfinished one from its prompt; here none had finished (2504aebe-a3c0, d2ca515a-cf25). That exchange is in none of the three.
- Today a run that was stopped is resumed as a rule (`coordinator` skill, `references/delegating.md`, "Interrupts and process stops"). A reader of the account alone would relaunch and pay for finished agents twice. One sentence would prevent it.

**4. The judge's account does not say that the judge missed the curator's own condition.** Its `matter` gives the condition: no gathering of context by many calls. Its `method` says that the script hands the reading over. Its `worked` then gives "42 calls" without a word on it.
- The coordinator had promised "roughly 40k input, a handful of tool calls" (a4b028d1-ba15). It was 42 calls and 215,000 tokens, and 36 calls in batch 1, since the judge checked every cited line itself.
- This is the one measured answer to the curator's question of what such a judge costs. Somebody who plans the next costly role would reckon with the wrong size.

**5. Smaller errors and gaps.**
- The judge's account says that on the 18th the coordinator "was about to run on Fable". It had been on Fable since the talk began ("This session is now Fable", a4b028d1-ba15).
- Its `open` says that a stop and a red merged tree "had not come up yet". That is true for the two days. But on the next morning batch 2 called the judge for a blocking review and for a red gate (`fd6ad55c6f`, `a3dcd1a5b8`). Also, today a judge's first ruling runs on Opus and only the second on Fable. A reader who takes the account as the rule in force sets the wrong model.
- `lost-container` names the missing transcripts as part of the loss, but not the remedy: the backup was mended on the 18th to take in workflow agents, and a check-in every 30 minutes makes it run during a batch (1341c7e3-fd97, ccc32edc-9e50).
- None says that the script was copied on the 19th for four rungs and made general that evening as `climb-batch-workflow.js` (`cb242a2d8`, `a0fcf0a966`). The accounts point to `repair-batch-workflow.js`, which no later batch used.
- None gives the review's finding about the script itself: what a skeptic only recommended got lost, because the script had no field for it (71d73dc3-5485).

**What the accounts have better than my page.**
- The judge's account gives the reason for the judge's place, and then shows that the reason does not fit rungs 3 and 7, whose faults their skeptics had passed. I checked this, and it is a sharp and useful point. It also shows what the two rulings added beyond choosing a side; both `JUDGE.md` files bear that out.
- `lost-container` explains well why the ban on commits had seemed needed and was not, and gives the branch method in steps that can be followed. Its open point, that work between two milestones lies only on the disk, I had left out.
- `batch-design-not-run` shows why a script had to lie in the repository at all: a design in prose had been launched wrongly twice. My page lacks that reason.

**What is not of these days' matter.** Nothing that needs to go. The parts on 17 September in the last two accounts belong to their own topics.

## The three things asked

**Would somebody who was there find the days again?** In parts. The judge, the branches and the restart are recognisable and right. The evening as one talk is not there, and the morning of the 19th, with the dead run, the false "healthy" and the curator's protest, is missing altogether.

**What would somebody with the like work do differently?** They would let workers commit to branches of their own from the start, put all stages into one committed script, name the model of each agent, and place a costly judge only after a refusal, with its reading prepared. These are real gains. They would not learn how to tell whether a run is alive, that a stopped run can be resumed for the agents that had finished, or that a judge who verifies costs five times the reading that was planned.

**Grade: 3.** For the single accounts on their own matter: the judge 4, the branches 4, the script in the repository 4. Together, for these days, 3.

**What in the way they are built brought this about.** The days were cut by lesson, and each lesson became an account with a fixed set of fields. What belongs to one lesson is told well. What joined them, one conversation and one commit, belongs to no field and so to no account. Two of the three accounts are anchored in the loss of 17 September, so these days appear in them only as the happy end: `worked` closes with the landing of the repair batch at 03:22, and whatever went wrong after that had no place. And the accounts stop at their last day, so a statement that was corrected a week later, or a rule that changed since, stands without a pointer to what holds now.
