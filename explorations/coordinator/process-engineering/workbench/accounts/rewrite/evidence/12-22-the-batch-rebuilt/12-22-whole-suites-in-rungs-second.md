# Whole suites in and beside a climb batch, 22 and 23 December 2026

Times are UTC. The first part was written before the account was opened.

## What these days were

**22 December, 13:43.** The last run of climb batch 42 had four skeptics at work at once, and after an hour none of the three slow ones was done. The curator asked what held them (`a95290b3-7435`). A copy of the coordinator looked: their work was finished, and they were waiting for whole test suites, four at a time on four processors. One `testSystem` took 38 and 50 minutes, against 8 at the gate before (`b1992f93-ec6e`). In the same look the cold caches came up, from two or three waits in one message; that is a topic of its own.

**13:49 and 13:50.** The curator said that the workers should run only the tests of what they changed, that the whole runs once at the end, and asked whether this was on record and what had changed (`e04ad373-3622`, `7b3fd593-7221`). They suspected Opus 5.6. The copy searched the history (`a43ae500af7753603`, told in `08fbf0f3-0856`): the first batch script of 19 September forbade suites in a rung. On 30 September one suite for each code state was allowed to checker and walk rungs, meant as a limit, with the curator's yes. On 8 October a redesign dropped the prohibition and let skeptics run suites after their fixes; a Fable review approved it "in the curator's stead", and nobody told the curator. Before 8 October 160 agents ran 3 suites, after it 521 ran 505, and the gate ran them all again. So the agents followed the text, and the text was wrong.

**13:56 to 14:01.** The rule went back into the workers' skill (`b00817dca2`, `0d87d80a85`, `281a4e34d1`): no whole suite in a batch, whatever the role. The script of the running batch still asked for suites and could not be changed, so the skill said that it holds over such a brief (`93e533ba-a9bc`).

**16:04.** The curator asked whether it had worked. None of the six skeptics that started after it ran a suite. But the last one held the batch for 27 minutes with the 52 team demos, one at a time, which the gather runs again. The coordinator had missed that sibling (`495c845b-2e39`, `f61f8a12-2a38`). In the evening the same waste was found in the gather, which repeated the rungs' tests just before the gate (`6b18bbdc-afa0`). Script and skill were corrected after the landing (`63356962e1`, `0e0d126e3e`, `d63af182e9`). The gate was green at its first run.

**23 December, 03:56.** It came back outside the batch. A worker that struck an "a" from a debug string had been busy for a very long time (`02b8669a-091e`). The edit took five minutes; then it ran `testOneLibrary` for 45, because the coordinator's brief sent it to the skill's rule for work outside a batch. A probe on the numeral rule ran whole suites because its brief ordered two, written seven hours after the coordinator had agreed to the rule. With nine research workers beside them, the load was 29 on four processors, and the last two checks of the planner of batch 43 were starved (`2f2970ee-e0aa`, `3edc86d9-dfdd`).

**04:00.** The coordinator tried to put these checks first by `nice`, and it did nothing. The kernel shares the processors between sessions first, and every Bash call is one; `nice` orders only the programs inside one call. So the skill's `nice -n 19` for runs beside a batch had protected none. What works is `echo 19 > /proc/self/autogroup` (`3e9993e0-6f68`, `13a8b20551`; explained to the curator at 07:45, `d8ed3b6b-9a37`). The skill got it at 10:04 (`d3a0174acf`), together with a line that makes the kernel kill the side work first when memory is full.

**04:01 to 04:29.** "Probes aren't supposed to run whole suites!?! Are they?" (`65aa661e-3886`). The coordinator blamed its briefs and not the model; the curator answered that Opus 5.6 wrote those briefs (`47486337-51bf`). A scout counted (`41fc515c-4dc7`, `dbc9390caa`): 9 of 24 probes before batch 42 had run suites, five of them ordered by the first brief. By model, Fable 5 ordered in 2 of 6 briefs, Opus 5.5 in 4 of 18, Opus 5.6 in 1 of 9. So no regression shows, in a small sample. The real gap: on the 22nd only the half of the rule for batches had been mended, and the half for work outside one still ordered suites. Now one principle stands for all (`45d92fa33d`, `3457f10689`, `db3c83326f`): the gate runs the suites, a worker runs its own tests and those that use the mechanism it changed, a change that lands alone is covered by the next gate, and a brief that wants a suite says what nothing smaller would show. The coordinator had said that nothing of the old half came from the curator; at 04:37 it corrected this: on 17 September they had asked for the whole suite after a change of the type checker, which the gate does (`af9d6237-9e0f`).

**After it.** Batch 43 ran four workers at once, at a load of about 20. The coordinator paused the disk-cache worker for it, and the curator called this overcorrecting; the worker went on, one big program at a time (`90245f38-40ad`, `5a263dd2-6911`). At 17:10 a study of 91 rungs gave the price of the old rule: in batch 41 the code was done after 35 to 53 minutes, and the ordered suites took 66 to 109 more, with no change of code after them (`e75a6dcd-3ab8`). At 17:00 the curator carried the same principle over to a gate's repair: it repeats only what it can change (`fa9a99ed-f776`). The rebuilt batch workflow, landed at 19:14, holds the rule in the roles' files.

**What I would tell a colleague.** Repeated work came from our texts and briefs each time. When a rule is mended, look for its siblings: demos, the gather, work outside a batch, the briefs one writes oneself. Before ordering a suite, ask what it can show that the next gate won't.

# The account held against these days

Read after the page above was saved: `tmp/rewrite/account/12-22-whole-suites-in-rungs.yaml`. I checked its claims on the history of the rule, the skill's texts, the measurement of `nice`, the scout's count and the demos at their commits and reports. I found no wrong statement of weight.

## What it lacks, the weightiest first

1. **The one known case in which a skeptic's suite was worth its time.** Under `open` the account says that a break now shows only in the gate, and that nobody counted how often. That is true. But the study of the same afternoon names a case: in batch 42, rung A, a skeptic's suites, step 7 and demos took about 105 of 142 minutes, and "One of these suites was needed, since it caught a fault in a repair" (`explorations/reviews/prebuilt-rungs-2026-12-23/REPORT.md`, line 126). Somebody who weighs the rule again needs this case most, because it is the evidence against the rule.
2. **The price of the old rule, measured.** The same study gives it for batch 41: the code was done after 35 to 53 minutes, then the ordered suites ran for 66 to 109 more, and no code changed after them (`e75a6dcd-3ab8`, 17:10 on 23 December, told to the curator). The account has the count of runs (505 by 521 agents) and single cases, but no figure for what the rule cost a rung. One sentence in `outcome` would do.
3. **The cold caches, as a pointer.** In the first answer on 22 December the coordinator called the tokens the "worse problem": about 11.5M of 14M were contexts written again during the waits for these suites. The curator took it up at 13:50, "really concerned by the high token spend on cold cache waiting" (`b1992f93-ec6e`, `7b3fd593-7221`). The account leaves it out without a word. It is rightly a topic of its own, but somebody who was there remembers both as one talk and will miss it. Half a sentence that names it and says that it is told elsewhere is enough.
4. **That the restored rule did no visible harm.** After the correction batch 42's gate was green at its first run (`01c12674-773f`). In batch 43 the one red line was a count of expected failures, which the batch had planned, and no break that a suite in a rung would have found earlier (`batch-43-review.md`, lines 148 to 155). That is two batches only, but it belongs beside the open question in point 1.
5. **Small:** the curator called the pause of the disk-cache worker "overcorrecting" (`90245f38-40ad`), and that is why it was lifted. The account tells the pause and its end without the cause, so a reader may take the quarter of an hour for a plan. It matters to the coordinator who has side work beside a batch: the curator wants it slowed, not stopped.

## What is not of these days' matter

Nothing is foreign. Two passages are longer than their use:

- The history of 8 October (the cold read, the redesign, the Fable review, the line that still forbade a suite) takes six sentences. The reader needs three facts: a permission became an order, a review settled a conflict of two texts in the wrong direction, and the curator was not told.
- The role files under `outcome` are a topic of their own. One sentence is enough here.

## What it has wrong

Nothing that would mislead. One number differs from what was said in the talk, and the account is right: it says that six of the nine probes ran suites by order of their first brief. The coordinator told the curator five, and one more by a later order (`41fc515c-4dc7`), and my page repeated that. The scout's list has six: X, frames fix, class version 69, getter finish, type-alias finish and rung F (`whole-suites-by-probes.md`, part 1). Its table gives the same, 2 of Fable and 4 of Opus 5.5. The account doesn't say that it departs from the chat here, and somebody who finds the message again may think the account wrong. Three words would prevent that.

## What it has better than mine

- It says why the half for work outside a batch stayed wrong: the copy that traced the rule proposed to keep it, since no gate stands behind a lone worker, and nobody told the curator. I had only the gap. This is the best lesson of the episode.
- It tells how the rule reached a running batch: the script was fixed, every agent loads the skill, and the skill had to name the sentence of the brief that it overrides.
- It has the curator's "why not now" on the demos (`11ed32e6-37c4`), which I missed.
- It gives the two commands for the processors in full, with the trap of `setsid`, the way to raise programs that already run, and both measurements. A reader can use the block as it stands.
- It says that the probe's brief had named a wrong result, so that the new exception might have let it through. That is a real hole in the rule, and nobody had seen it in those days.

## The three things

**Would somebody who was there find the days again?** Yes. The hour of waiting, the lost rule, the demos, the "a" and its 45 minutes, the load of 29 and the quarrel over the model and the briefs are all there, in their order and with their causes. They would miss the cold caches.

**What would somebody with the like work do differently?** They would order no suite in a brief without asking what the next gate won't show. After mending a rule they would look for its siblings (demos, the gather, work outside a batch) and would tell the curator which half stays as it was. They would use the autogroup line and not `nice`. They would correct a running batch through a text that its agents load at their start. They could not weigh the rule itself fairly, since the case against it and its measured price are missing.

**Grade: 4.** Points 1 to 3 are three or four sentences; the rest can stay.

**What in the way it is built brought the gaps about.** The account follows the thread from message to message and stops where the rule and the autogroup line landed, in the morning of 23 December. The figures that judge the rule came in the afternoon, in a study with another question (why finished patches took so long), so the thread did not lead there. The cold caches fell out by the cut between two accounts: each tells its own side, and no line says that the other exists. And `course` holds everything in the order of events, so the lesson on the sibling rules stands in its fifth paragraph and is said nowhere as a lesson.
