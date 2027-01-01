# Climb batch 1, the morning of 19 September 2026: watching a batch in the background, and what stopped one

All times are UTC. This page was written from the talk, the raw transcript, the commits and the workers' times, before the account was opened.

## The days

**What brought it up.** At 06:54 the curator asked for the next climb to be launched with the repair batch's script, and for the repair to be reviewed while it ran (`f6432d59-ab0c`). The coordinator launched climb batch 1 at 07:15 as a Workflow run in the background, `wf_a29fd04b-a9a`, with four rungs: F (functions on `RR64`), M (`Maybe`), N (integer operators), T (timing). It set a timer to wake itself after 30 minutes (`e8639416-7885`, `ab6d01a4-083d`). The timer's text told it to read the run's journal and the four `wip/` branches, and to speak only if something was wrong.

**The death, and the report that missed it.** The timer fired at 07:46:30. At 07:46:42.118, with the coordinator still thinking, the transcript has the line "[Request interrupted by user]". The transcripts of both running agents, F and M, end on the same line at the same millisecond. The curator's next message came at 07:48:34, 112 seconds later. It asked why the review of the repair batch could not start now (`015e07f6-2acf`). The coordinator looked at the journal, the branches and the disk, and answered "The batch is healthy" (`206400f5-a99a`, 07:50). It was dead. The journal said "started" twice, as it would for a live run, and the branches held what had been pushed before the death. The review worker, launched at 07:51, ran to its end at 08:19, and the coordinator still wrote "nothing wrong" at 08:20 (`71d73dc3-5485`).

**Found and relaunched.** The next timer turn, at 08:22, also counted the Java processes and found none. So the coordinator looked at the last time in each agent's transcript, and asked the harness for the task, which it no longer knew. At 08:24 it launched the same script from the same base, as `wf_3b5a273c-a80` (`c6e8e090-a590`). The new timer text asked for the transcripts' last times. New workers read the branches and the worktrees and checked what was there. F took 14 minutes, M 17. Their second look found things the first had missed: a Java site that handles `Nothing`, outside the folders M's brief had named, and captured outputs that `.gitignore` had kept out of the commits.

**The curator could not see whether it ran.** At 09:00 the card on the phone stood still, and they asked whether anything was running at all, and whether they must not write while a batch runs (`693a29b6-39d0`). The coordinator answered from the transcripts' times, the journal and the Java processes: F and M done, N and T working, the card stale (`63baec16-73e6`). It added that a message of theirs had cut its turn and killed the first run, and that a message is harmless only while it is idle.

**They objected, and were right.** At 09:05: "I didn't interrupt you". They had sent a message, the coordinator had answered it and called the batch healthy, so how could that be the moment (`de95a0d7-ee3e`)? The coordinator admitted that "healthy" had been wrong, and why: it had read branches and not asked whether the agents lived. But it kept the cause: "a message that lands while a turn is in flight cuts that turn to deliver itself" (`a22a3e04-2c62`). Its own table gave no time for the message. The time, 07:48:34, refutes the claim.

**May the coordinator be compacted while a batch runs?** At 09:21 the curator asked, was misheard through the speech input ("contact"), and was then told no, for want of evidence (`2c31a615-d970`, `b20a4e2a-5707`). They named the pressure, the "dumb zone", and had the idea that settled it: a compaction had probably happened during the climb of 17 September, so let a worker look (`49736f0c-3d9f`). In five minutes the worker found two in that run, both between turns, and the run had finished all eight rungs (`5e00ff73-1a6e`, commit `02d0833662`). Before the compaction the coordinator moved its timer out of the way, and wrote into its README how to boot while a batch runs: read the batch's record, then the journal and the transcripts' last times, before saying anything about it (`9f3f9f0f-df24`, commit `9d053586b7`). The compaction ran from 09:44 to 09:47, and the batch went on through it (`073624e4-c3be`).

**The same fault once more, smaller.** At 10:08, 10:16 and 10:27 the coordinator told the curator that skeptics N and T were running (`992c4ab5-661b`, `1a23b6c7-940d`, `c96f6c8e-a6ec`), without having looked since 09:48. T's skeptic had finished at 09:50. N's had refused the rung at 09:53, a judge had ruled by 10:04, and a repair was at work. The timer had been moved from 09:59 to 10:29 for the compaction, so the curator heard of the refusal at 10:31 (`106aa291-6351`). Nobody remarked on it.

**How it ended.** The gate was green, and the batch was on `main` at 11:35, 3 hours 11 minutes after the relaunch (`3b6e5bbd-0962`). The run also showed that two agents work at a time and that a freed slot goes to the next rung's worker before a finished rung's skeptic (`c73f90ab-99f1`). The coordinator wanted to change that. A reviewer replayed the times the same day and found that it would save nothing (`ff7d7a319f`), so it was dropped.

**What it cost.** Two agents, 561,095 tokens and 261 tool calls were in the first run. The batch stood still for 37 minutes, from 07:46 to 08:24. Most of the work survived, because the rungs push as they go.

## What became of it

- **The wrong cause stood for a week.** Commit `fa25b55083` recorded at 08:24 that an interrupt of the turn kills the run, which was right, and that workers of the Agent tool are not affected, which was wrong: the one it cites was launched after the interrupt. On 20 September the message as the cause went into POSITIONS (`238a61fc89`), and the curator set a countdown timer so as not to write during a check-in (`701065ba-0458`).
- **On 26 September batch 5 died the same way**, and the coordinator blamed a message again. The curator asked whether they had pressed stop by accident, and named the stop button under the right thumb on the phone (`3d965ed9-7fe8`, `bbf20ebd-f868`). Two workers then read the transcripts. Eleven messages sent into a busy turn had killed nothing. Four interrupts had killed all seven agents alive, Agent-tool workers included. Five compactions had killed nothing (`explorations/coordinator/interrupt-archaeology/judgement.md`, commit `cd99b80e70`; `1fd3a11f-2ac2`). For 19 September the stop button is likely and not shown.
- **"Relaunched, never resumed"**, written in the same commit, was wrong as a rule. Here there was nothing to resume, since no agent had finished. On 27 September a resume brought back three finished agents (`ce846a5cb8`, `resume-rule-archaeology.md`).
- **The harness has changed since.** Since 10 December background workers went on through an interrupt in all 25 cases (`.claude/skills/coordinator/references/delegating.md`, "Interrupts and process stops"). What lasts is the test for life: a file in the run's folder changed in the last minutes, or a program of its agents is running.

**What I would tell a colleague.** A branch or a journal shows what was done, never that somebody is still at work. Look at the last write of the agents before you say "running", each time you say it. And when the curator says that your explanation does not fit what they did, put the time of their act beside the time of the event before you answer.

# The account held against the days

Read after the page above was saved: `episodes/09-19-batch-killed-by-an-interrupt.yaml`. I checked its statements in the raw transcript, and found none about the events of these days that is false. Its faults are two sentences that lead a reader wrong today, and matters that it leaves out. The weightiest come first.

## Where it falls short

1. **It states as a lasting truth what no longer holds.** "So a workflow, although it runs in the background, is bound to the coordinator's turn" stands in the present tense, without a date. It was true of the harness of September. Since 10 December background workers went on through an interrupt in all 25 cases (`.claude/skills/coordinator/references/delegating.md`, "Interrupts and process stops"). Somebody who reads the account now would take a batch for dead after an interrupt, and might start it a second time beside the live one.

2. **Its "open" field asks what was answered a week later, and does not say so.** The judgement of 26 September settled that a worker started directly died in the same way at that time, that messages sent into a busy turn killed nothing (eleven cases), and that the interrupt was the likely work of the stop button, without proof for 19 September. The account names `interrupt-archaeology/judgement.md` under `docs`, but not that the answers are in it. A reader goes away with two open questions, and with a sentence in FACTS that "still stood" and was corrected long ago.

3. **The question of the compaction is missing.** "What can stop one" had two halves on that morning. From 09:21 to 09:31 the curator asked whether they could compact the coordinator while the batch ran. They were told no for want of evidence, and had the idea to look at the climb of 17 September. A worker found in five minutes that two compactions between turns had left that run alive (`2c31a615-d970`, `49736f0c-3d9f`, `5e00ff73-1a6e`, commit `02d0833662`). Then the coordinator moved its timer, wrote into the README how to boot while a batch runs, and was compacted at 09:44 with the batch running. Somebody who was there remembers this as the longer part of the talk on the topic. For the other reader it holds the one piece of good method of the morning: ask the record for a past case before you forbid something.

4. **"They were right" is too kind about the reports after the new check.** The reports of 08:56, 09:01, 09:21 and 09:28 were right, each after a look. But at 10:08, 10:16 and 10:27 the coordinator said that skeptics N and T were running, without a look since 09:48. T's skeptic had ended at 09:50, N's had refused the rung at 09:53, and a judge and a repair had followed (`992c4ab5-661b`, `1a23b6c7-940d`, `c96f6c8e-a6ec`, against `106aa291-6351`). So the remedy held for the timer's turns and not for what was said in passing. This is what the next coordinator is most likely to repeat.

5. **Its check takes the count of Java processes for a sign of life.** At 08:22 the count was zero and the run was dead. At 09:21 and 09:28 it was zero too, and the run was alive, since the agents were reading and writing. Only the time of the last record told the two apart. The account puts both side by side as the test, so a reader could call a live batch dead. The other way round, processes of dead agents can run on, as on 26 September.

6. **One more false report belongs to the count.** At 08:20:43 the coordinator wrote "nothing wrong" about the batch, two minutes before it found it dead (`71d73dc3-5485`). The account stops at 07:51. The report shows that the false "healthy" was passed on without a new look.

7. **What the curator was up against is missing.** At 09:00 the card on the phone stood still, and they asked how they should know that anything was running (`693a29b6-39d0`). The account says only that both want to know whether the batch is alive. Their question made the coordinator answer with the last act of each agent.

## What is not of these days

The two sentences on 17 September, a worker called healthy when it was dead, are of another day. They are true (`33f865cc-0386`, `8ebeb2a6-bf22`) and they earn their place, because they show that the fault had come before. They would be clearer in one place. Now the event stands under `wrong` and its cause at the end of `why`.

## What it has better than my page

- It explains why "to the millisecond" convinced: what agreed was the end of the turn with the end of the two transcripts, and nobody had looked up the time of the message. My page gives the refuting time but not this step.
- It says that the workflow tool had nothing to give back because no agent had finished. That is right, and better than the note of that day, which made "never resumed" a rule.
- It says plainly that the request to write only between turns had no ground and was not taken back that day.
- It sees that the coordinator's proof about directly started workers shows nothing, because that worker was started after the interrupt.
- It names the earlier case of 17 September, which my page lacks.

## The three things

**Would somebody who was there find the days again?** The death, the false "healthy", the relaunch and the quarrel over the cause, yes, and truly told. The morning as a whole, only in part: the still card on the phone, and the talk on compacting while the batch ran, are missing.

**What would somebody with the like work do differently?** They would look at the time of each agent's last record before they call a batch healthy, and they would put the time of a supposed cause beside the time of the event. Both are worth having. But they would also believe that an interrupt kills a batch today, would hold two settled questions for open, and would give weight to a count of Java processes that was zero twice during a live run.

**Grade: 3.** What it tells is checked and well reasoned. It needs a dated sentence on what held then and what holds now, the answers of 26 September, the compaction, and a correction to the check and to "they were right".

**What in the way it is built brought this about.** The account is cut at the end of its day, so a field called `open` keeps questions open that the project has closed, and nothing in the form asks what became of them. It is also built around one fault, with the fields `wrong`, `why` and `done`. What went well on the same topic, here the question of the compaction, has no fault to hang on and falls out. And `worked` was judged by the reports that came right after the remedy, not by those of the next hour.
