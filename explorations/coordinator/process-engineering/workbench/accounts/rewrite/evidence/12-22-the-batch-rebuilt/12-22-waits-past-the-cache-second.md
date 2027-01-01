# Waits past the cache, 22 to 24 December 2026

## The days, before the account was opened

**What brought it up.** Climb batch 42's last run (42d) stood still. At 13:43 UTC on 22 December the curator asked why the skeptics, the agents that attack a finished change, were still at work after an hour (a95290b3-7435). The coordinator had said that three were nearly done, without looking whether they still had suites to run. A copy of it looked: they only waited for whole test suites, four at once on four processors. The worse find was the tokens (b1992f93-ec6e). An agent's conversation stays in the prompt cache for five minutes after each request. The skeptics kept each wait under four minutes, but sent two or three in one message. These ran one after another for 8 to 12 minutes, and the next request wrote the whole context again. One skeptic went from 1.2M to almost 5M tokens while it only waited.

**Two causes, two repairs on the same day.**
- *The form of the wait.* The skill `fortress-repo` got "the only tool call of its message" at 13:46 (`e126371c8c`).
- *What they waited for.* The curator asked why skeptics ran suites at all, since the gate runs them once at the end (e04ad373-3622, 7b3fd593-7221). He was right: the prohibition of 19 September had been dropped in a redesign on 8 October, and nobody told him (08fbf0f3-0856). It went back into the skill at 13:56 (`b00817dca2`), and the script followed (`0e0d126e3e`).
- At 16:05 the coordinator measured again: 19M of 22M tokens wasted before the repair, 0.5M of 2.6M after it, by one skeptic that sent three waits together against the new rule (495c845b-2e39).

**The count.** On 23 December at 04:59 the curator asked for these figures over all batch runs, as the token side of the workflow's redesign (fb4dcde9-99e2), and at 07:43 for one place that holds everything on the cache (d8b1f3ac-51da). The study (b38d6784-bb75; `explorations/reviews/workflow-redesign-2026-12-23/evidence/08-tokens-and-waits.md`) found:
- 75 runs wrote 479M tokens, 91M of them only because a wait had outlived the cache. 66M fell in September, when our own function waited eight minutes, and 20M in 42d.
- The clock runs from sending to sending, about 312 seconds, so the model's thinking counts too.
- An hour in steps of four minutes writes about 12,000 tokens. One lost skeptic's context writes about 420,000.
- "One wait in a message" had stood in every brief since 6 November, with its reason. So the coordinator's statement that the repair could not reach the running skeptics was wrong. Opus 5.6 puts several commands into one message far more often than Opus 5.5 did; whether that is the model or the new program around it stayed open (22f33f9d-05e5).

**The turn from a sentence to a tool.** While the study ran, the review agent of climb batch 43 did the same twice, against its brief: 685K and 687K tokens. The coordinator could not write to it. But that agent read its waiting function from a file at each call, so the coordinator put a refusal of a second wait into the file, and it worked (fb660cbd-dfa6, eefe156a-6d51). The curator wanted this way of correcting a running agent kept, to be discussed later (7ecbfcdb-e87a).

**The talk, 17:15 to 17:48.** The curator did not understand the first explanation and asked to see the script (50731265-8ae2), then what the worker had really written (4a416c94-b9b9). It came out that there was no script, only a text in the skill: twelve agents had pasted it, ten of them shortened (7a39d352-8130). He recalled the earlier work on the four minutes, and that models vary a prescribed form, so the form should give way (66cfc8ce-9825). Two of three waits had a `tail` or the like behind them, so the script now prints the end of the log itself (184fa910-d313). He asked whether agents would block each other (5cb2bb0e-419a); the mark is kept for each worktree, and since 18:45 for each agent's folder in the main tree.

**What came of it.** `explorations/coordinator/tools/wait.sh` landed at 18:00 (`be94621276`, then `1eb4543dab`), and the skill names it since 19:29 (`5ba7f31d98`). The review no longer waits for the last step with its large context (eac2f5ba-12e4). `tmp/to-the-agents.txt`, shown by each wait, lets the coordinator reach running agents (`a66fc09e30`).

**Did it hold?** Climb batch 44's first run lost nothing. Its second, on 24 December, lost 1.71M in four conversations: one long command in the foreground, and three times a wait beside another command of 65 to 151 seconds (`explorations/reviews/batch-44b-review.md`, lines 147 and 201). The coordinator had named this gap on the 23rd (7a39d352-8130). The guard was not extended: `wait.sh` has not changed since 23 December. Batches 45 and 46 lost 1.38M and 0.87M; their reviews don't say by what.

## The account, held against the days

I read the sources of the main steps myself, and counted the guard's refusals and the lost caches of climb batches 44 to 46 again in their transcripts. I found no wrong statement in the account. What follows is ordered by weight.

**What it lacks**

1. **The curator's ruling of 5 November, on which its first open point touches.** The account leaves open "whether the script can learn when its message began", as the review of batch 44b proposed. On 5 November the coordinator had recommended something close to it: a wait that measures how much of the five minutes is already gone and shortens itself. The other way was an hour's cache for all agents, by one setting. The curator declined both: "let's stay with the 240 seconds. … Let's not overcomplicate things" (b4acb3a1-00f5, after 511e3b33-b884). The study says that no skill and no list of decisions holds this ruling, and I found it in neither POSITIONS, FACTS nor the skills. A copy brought it to the coordinator again on 23 December (report of a94ade28458cc851c), and the coordinator's answer left it out (184fa910-d313). Somebody who was not there reads the open point as free work and brings the curator a design that he has already declined, or proposes the hour's cache as new. The account should give the ruling with its reason, that a write for an hour costs more. It can add what is new since: Opus 5.6, and the losses below.

2. **What the command beside the wait mostly was.** The account says that three agents "had sent a wait in one message with another command of one to two and a half minutes". In two of these three the other command was a `sleep` of the agent's own, of 100 and 150 seconds, with a look at the same log behind it. So the agents still put two waits into one message, and one of them was not `wait.sh`. The account names "a loop of the agent's own" for the autumn, but not here. A reader takes the gap for an accident with a long build. The lesson for a brief is plainer: no `sleep` of your own, and nothing that takes a minute beside a wait.

3. **That the loss went on.** The account ends with batch 44b. By my count batch 45 lost six conversations (its review says five, 1.38M tokens), and batch 46 two, 0.87M. Of the twelve in the three runs, nine had `wait.sh` in one message with another command, and in six of these nine that was a `sleep` of the agent's own. This lies after the account's days, so one sentence is enough. But it tells the next reader that the gap is the usual form now, at about 1M to 1.7M tokens a batch, and not a leftover.

4. **The effect that was measured on the first day.** At 16:05 on 22 December the coordinator gave 19M of 22M tokens lost before the two repairs, and 0.5M of 2.6M after them (495c845b-2e39). The account cites this message and gives only "one of ten broke it". The two figures show how much the day's repairs brought. They cannot show which of the two did it, since the ban on whole suites came ten minutes after the sentence on waits. Of small weight.

**What is not of these days' matter.** Nothing that harms. The paragraph on whether one worker's wait blocks another's tells three steps of a small design question. The result, one mark for each agent's folder, would do for both readers.

**What it has wrong.** Nothing that I could find. Its count of the refusals, seven second waits by six agents and five proper ones, stands in no review, and the account does not say where it comes from. I counted the same from the runs `wf_74279671-fdb` and `wf_3cc86150-4f0`. A word on the source would spare the next reader that work.

**What it has better than my page**

- It is exact about the hour before the curator's question: three skeptics had looked close to the end, and two of these were still running.
- It says that 14M of the 20M tokens went into waits for whole suites. That ties the two repairs together. I named both and left the link out.
- It says why the rule had held for six weeks: Opus 5.5 hardly ever sent two waits together, so nothing had tested the sentence.
- It has the guard's work after the landing, the seven refusals and the five mistaken ones with their cause. My page asks whether the script held and answers only with the losses.
- It gives the method, how a loss is counted and how to call the script, so that a reader can use it without the study.

## The three questions

**Would somebody who was there find the days again?** Yes. The order is right, the turns are there, and each has its reason: the curator's question, the two repairs, the reviewer caught in the act, the correction of the coordinator, the talk in which it came out that there was no script.

**What would somebody with the like work do differently because of it?** They would put a rule that a model breaks by habit into the tool, and not write the sentence a third time. They would count a loss from sending to sending, let an agent with a small context do the waiting, and reach a running agent through a file that it reads at each call. They would not yet know that agents get around the script with a `sleep` of their own, nor that the curator has declined the two larger remedies.

**Grade: 4.** It is correct and useful, and two additions would make it a 5: the ruling of 5 November beside the open point, and the `sleep` beside the wait, with one sentence on batches 45 and 46.

**What in the way it is built brought this about.** The account takes its course from the messages of its three days. The ruling lies seven weeks earlier. It stands in the study that the account names under `docs`, in Part 2, "What the curator decided and asked", but no message of the three days repeats it. An open point is written as a question, and nothing in the form asks whether the curator has already answered a question like it. The cause of the three losses is taken from the sentence in the review of batch 44b, which says "a command of 65 to 151 seconds" and not which command. The account did go to the transcripts for the refusals, but not for this.
