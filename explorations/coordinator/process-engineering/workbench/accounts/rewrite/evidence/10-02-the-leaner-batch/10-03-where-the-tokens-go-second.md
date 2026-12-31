# Where the tokens of a climb batch go: the days, then the account

## What this day was (written before the account was opened)

**What brought it up.** On the morning of 3 October batch 9 had landed for 6.9M tokens, against 7.7M for batch 8. The curator was running out of the week's allowance and asked for "a review of where the waste is" (`e45ae90e-b7d9`, 04:35). The first figures were by stage only: workers 2.7M, first skeptics 1.2M, two refusal chains 1.4M, landing 1.6M (`e70024c1-9fd7`). They expected that the new sharing of builds would make batch 10 cheaper (`9b3164a3-fe6e`). It did not: a build costs machine time and hardly any tokens (`ab431e79-44e0`). Pricing all earlier batches confirmed it: 245 of 425 builds were avoidable, which cost 7.3 hours but only 0.87M tokens (`ce46f356-c974`). So savings had to come from what agents read and how many of them check.

**The question.** At 06:26 the curator said that totals per role were not enough (`a4feba64-496e`). They wanted to know what an agent does inside its role, whether all of it is justified, how the coordinator's prompt shapes it, why workers still explore although they get full context, and whether "there are some shared parts that could be amortized". Checking and rechecking they accept as the price of quality. The coordinator offered a measurement, two fresh workflow designs and a comparison (`8fc0eb90-bd3f`). The curator took all three (`b74fce7a-fb42`).

**The measurement.** One Sonnet worker read the 43 transcripts of batches 8 and 9, 14.6M tokens written (`a65c4632fd664fceb`, `process-engineering/labor.md`, commit `67497a77ff`; told in `b1937487-cee7`, 07:16).
- The fixed start is 19.5%. About 0.9M a batch of it is identical in every agent.
- The agents' own thinking is 27%, the largest class. Roles that check hold 43%, rung workers 37%.
- Exploring beyond the brief is 10% of a worker, and three quarters of that was already on record.
- 29% of the reading had been given to an earlier agent of the batch. Much of that is the checking itself, so it is a ceiling and not a saving.
- Eight levers, together 1M to 1.5M a batch: a cached start, several reads in one turn (0.3M to 0.4M), the review mending a one-sentence finding itself (0.3M), the gate as a script, and smaller ones.

**The shared start.** The first lever was noted as "if the harness allows it, which isn't confirmed". The curator remembered that this had been tried after the first climb, with a negative result, and named the reason: only a whole identical message hits the cache. They asked for the old finding and for a workaround (`88faad29-cff8`, 07:42). The record bore them out (`95d1c220-3150`), and so did a new test with three agents: the identical prompt read all 62K, and a prompt with another last line wrote its 27K message again (`25a89329-6e00`). The workaround was to put the shared text into the system prompt of an agent type of the project. The harness reads such types only when its process starts, so the test waited for the restart. At 12:43 it worked: the first agent wrote 21K, the next two read 17K and wrote 4K (`ee34cc83-9f5d`, FACTS in `3e0cb7c8b8`). The cache lives five minutes, so only agents that start close together gain. Keeping it warm was left untried. That message promised too much: it set the whole 1.5M of batch 10's starts against this, but most of a brief differs by role, and labor.md gives 0.15M to 0.24M without a longer cache life.

**What came of it.** The curator did not answer the result. They had moved on to a skill for the repository (`3f902948-2a32`). Batch 10 cost 6.3M, 1.5M of it starts and 1.7M three refusal rounds (`f141f375-e7f1`). Later:
- The redesign of 8 October cut the briefs by role and dropped the second round of checking. A batch then wrote 15% less, and the refusal rounds fell from 20 to 28% to 3 to 6% (`918f3931-408f`). That was the saving that came, and it was not among the eight levers.
- The agent type was deferred in that redesign, priced again on 10 October at 0.35M to 0.5M a batch, and I found no sign that it was ever built.
- The measuring scripts had been left in a scratch folder. The curator had them recovered from the worker's transcript (`5439f36f-8f39`); they are in `coordinator/tools/transcript-study/`.

**To take over from here:** ask first which cost is meant, tokens, time or allowance. Look at how many agents are started and how much each is handed before looking at what they read. Search the record before calling a cache question open.

## The account held against these days

I checked the figures and claims that the account has and my page lacks against `labor.md`, the plan of 18 September, the batch script and the usage records of the three agents of the last test. I found nothing false in it. What follows is ordered by weight.

**What it lacks**

1. **What became of the levers.** The account ends with "the other seven levers were neither chosen nor refused, and no batch had run with an agent type". That is true for the evening of 3 October. Somebody who reads it months later will take the list of levers for work that still waits. Five days later the workflow was redesigned: briefs were cut to what each role needs, which goes much further than the account's fifth lever, and most second skeptics, judges and repairs were dropped. A batch then wrote about 15 percent less, and the refusal rounds fell from 20 to 28 percent of a batch to 3 to 6 (`918f3931-408f`, `process-engineering/skill-effect.md`). The agent type was deferred in that redesign (`batch-redesign.md`, point 14) and priced again on 10 October at 0.35M to 0.5M a batch (`measures-judgement.md`). No committed script uses one today. One or two sentences in `open` would do.

2. **The biggest saving is not in view.** The count found that the refusal round (judge, repair, second skeptic) took 3.34M of the 14.6M, 22.9 percent, and batch 10 confirmed it with 1.7M of 6.3M (`f141f375-e7f1`). None of the eight levers touches it, except for the one-sentence case in the review. It was the part that was later cut with success. The account explains these roles in `matter`, but gives no figure for the round. So a reader looks for savings in caches and reading, and misses the number of rounds. The account does say, at the end of `outcome`, that the number of agents decides the cost most. That sentence is the most useful one for the next workflow, and it stands where few will weigh it.

3. **Where the scripts are now.** "The scripts stayed in the session's scratchpad and were not committed" makes a reader write them again. On 9 October the curator had them recovered from the worker's transcript (`5439f36f-8f39`). They lie in `explorations/coordinator/tools/transcript-study/labor/`, with a program that runs them on other batches. For somebody who has to count a batch, this is the most practical fact of all, and the account sends them the wrong way.

4. **A question that got no answer.** The curator also asked how the coordinator's prompt shapes what a worker does inside its role (`a4feba64-496e`). The count did not measure that, and nobody said so. The account leaves the question out, so the gap cannot be seen.

5. **The curator's own reason for the cache rule.** They did not only remember the result. They worked out why while speaking: the cache works by whole messages, and the workflow gives each agent its own part (`88faad29-cff8`). The account gives the rule as "the answer" of the earlier work. Somebody who was there will miss this a little; it changes nothing for the other reader.

**What it has that is not of this matter**

Nearly nothing. The question whether one fixed workflow is wrong gets three sentences and is then handed off, which is right. The probe that lost 6.6M to long waits appears in one sentence without its name. That is enough here, but somebody who was there would look for the name P1.

**What it has wrong**

Nothing that I could find. One place can mislead: `levers` names five levers and calls the other three "small or weakly supported". One of those three, the agents after the worker reading only the part of the record that the worker had not, was priced at 0.07M to 0.12M, twice the fifth lever that is listed. The figure does stand under `result`, but not as a lever.

**What it has better than mine**

- It gives the earlier decision its source and reckoning: the plan had closed the point as "not worth engineering around", on an opening of 7K tokens, which had since grown to 11K to 18K. This shows why a settled question was worth opening again. I had missed it.
- It noticed that an agent of the tested type started with 21K in all, less than the 35K of system prompt and tools of an ordinary agent. The usage records bear this out: the first agent wrote 21,070 and read nothing. So a type with few tools saves on every start, even without a warm cache. The account rightly says that no report of the day remarks on it.
- It sets right two statements of the coordinator: that no agent of batches 8 and 9 had paid for a long wait, and that the whole 1.5M of starts could be saved. My page has only the second.
- It tells how the count was made, step by step, and what it cannot say. It also says that the sum of the levers overlaps, and which two work against each other.
- My page says that the later saving "was not among the eight levers". That is too strong. The cut of the briefs by role was among them, in a much smaller form.

## The three answers

**Would somebody who was there find the days again?** Yes. The order of the day, the curator's question, their memory that proved right, the wait for the restart and the unanswered result are all there. They would miss the name P1 and the pressure of that morning, which belongs to other accounts.

**What would somebody with the like work do differently because of it?** They would not expect tokens from shared builds. They would put shared text into an agent type and not into the opening of a prompt, plan for the restart, and start the agents close together. They would not take the 29 percent of repeated reading for waste. They would split a role's cost into start, thinking and reading before they judge it. But they might take up levers that later work has overtaken, write the counting scripts again, and overlook the refusal rounds.

**Grade: 4.**

**What in its build brought the shortfall about.** The account stops at the last message of its day, and its closing part is written as if that were the present. It says "were not committed" and "were neither chosen nor refused" without a word on whether this still holds. A short part for what came later, with a date, would mend points 1 and 3. The second shortfall comes from following the worker's list of levers: what the count measured but the list did not name, the refusal round, dropped out with it.
