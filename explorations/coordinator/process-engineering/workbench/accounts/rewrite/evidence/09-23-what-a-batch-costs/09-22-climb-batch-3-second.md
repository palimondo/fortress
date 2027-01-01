# Climb batch 3 and the script that ran it, 22 to 24 September

## The days, before the account was opened

**What brought it up.** Batch 3 was the first batch of the library route: the compiler's checker was to accept the interpreter's library. That morning the script's gate had got a new stage which counts the checker's errors over that library (`7b93130a97`). The count could fall freely, but a rise had to equal, exactly, a number that a rung had declared in the manifest before the launch. The stage had come in under a "Prep please"; it was never put to the curator as a question of its own, although that had been promised (`checker-gate-review.md`, section 1). The batch's expected count had just moved from 2 to 23. The first number was a subtraction by the coordinator across separate measurements, and the checker hides later errors behind early ones (f8ea029e).

**The question.** The curator said "Go" (bceb5101), and the run started at 18:52 UTC. At 18:56 they asked whether numeric targets in the briefs could halt progress (b3a520fe). So the question came just after the launch. The coordinator answered that a missed number becomes a judge's ruling, "never a stop", and even described the case of only rung L landing with a count above its 102 (37e8ab35). It answered from its idea of the script. The script read the declarations once, at the launch, so no judge could change one.

**The run.** Rung P, the relaxation of the exclusion rule, stopped by design: the rule is the designers' own, and relaxing it alone is unsound (59e3fba2). Rung L's table had read 103 since 19:14, because the specification requires an ellipsis in one `comprises` clause. The health check at 20:07 still said 102. The gate at 00:43 was green in both suites and red only on 103 against 102. The review beside it refused twice, on records and missing test homes, and the script allows it one repair. So the run ended at 01:31, unlanded, before any judge was asked about the red count. The review's judge had even written "green on every stage" (55f9d292, 59b617e1).

**The finish.** A worker read out why it had stopped. The curator's "Finish" came at 03:57 (b421be82), 139 minutes after that report. One worker declared 103, mended the records, ran the full gate again and landed five of six rungs, at 04:37 (52e662bd). It also chose the homes of four ledger rows by itself, and that was flagged.

**The cost.** 30 agents, 8.19 M tokens, 6 h 39 min; 1.64 M per landed rung, against 1.25 M in batch 2 (24107031). Four refusals of skeptics took a third of it. Two were worth it (S, R). Two were textual, with the fix already written by the skeptic (M, C: 1.28 M). Six judges ran on the scarce Fable tier, 1.09 M. The curator then asked whether more repair loops would help (b450ce33). The answer was no: the count held the batch, no second skeptic had ever refused, and a further review round would have cost more and ended red as well (ce999514, `climb-batch-3-redesign.md`). The finish cost 0.61 M of workers' tokens and 186 minutes, 139 of them waiting for the curator.

**The changes.** The note's nine options came in one dense message with "my pick would be the first six". The curator "understood almost nothing" of it (f6a0ce6e), and later called it rejected (2b807337). What went through was put singly and in plain words:

- 23 September, `a2b4809a52`, on the curator's go (f3728d9b): the count reports and no longer stops. The review must tie each new or risen row to a rung's edit, and the skeptic compares a rung's table with its report. Still red are an undeclared change of the crash line, a stale checker copy, and a table without a total (f14339fc). Batch 3.5 ran on this script and landed at 04:44 on the 24th without a stop, but over its estimate: 17 agents, 4.85 M (f8169b6e).
- 24 September, `343ad91df0`: a judge's first ruling on a rung or on the merged tree runs on Opus, a second one on the session's tier. That was the curator's own reading of the proposal (abf33c81, bbdf8502).
- 24 September, `9ed2a2109e`, "Yes to both" after an explanation (ab85eabc, 0882c8f4): the review's judge no longer waits for the gate, and the gate writes under `tmp/` until the commit stage. The coordinator found while building it that the first of these now saves almost nothing, since the review itself waits for the gate's checker table (f86e592e).

**Left open.** Letting a skeptic or the review approve with required corrections, worth about 1 M tokens in a batch like this. The coordinator had recorded it as "not taken", and corrected that to "never explained, so open" (b90e2fca, `87ad36c6ea`). Rung P's fork went on as a topic of its own.

**What I would hand on.** An expected number that was measured on a copy must not be able to stop a run. Before saying what a script does in a case, read the lines for that case. Compare a rung's own number with its declaration when the rung ends, not at the gate. Put changes to the curator one at a time, with what each does.

## The account, held against the days

I checked the account's figures and its order of events against the talk, the two studies, the review of the stage and the commits. I found no wrong figure that would mislead a reader. What follows is in order of weight.

**What it lacks**

1. *Why the merged count rose at all.* The plan was a fall from 93 to 23, and a fall was green whatever its size. Only because rung P stopped did the merged tree show rung L's rise alone, and only then did the exact match with 102 matter. The account says that P stopped "for a good reason that has an episode of its own" and draws no line from there to the red gate. The coordinator had named exactly this case in its answer, as "the one real edge" (37e8ab35), and P had stopped by 20:07, more than four hours before the gate (59e3fba2). Somebody who was not there therefore takes the stop for a plain mismatch of one. They miss the useful lesson: when a rung drops out during a run, the expected numbers for the merged tree have to be looked at again. Two sentences would do: the planned 23, and that P's stop turned the fall into a rise.
2. *Where the 102 came from.* The account calls it what "the plan said". It had been measured, but on a copy of the library with a clause that the specification forbids, and not on the rung's own edit (`checker-gate-review.md`, section 2). Six minutes before the launch the coordinator had recommended the batch because the number "comes from a capture, not arithmetic" (118b11b3). Without this, a reader can conclude that measuring first would have helped. It had been measured.
3. *The earlier miss of the same evening.* The batch's declared count had been 2 and became 23, because the coordinator had subtracted across separate measurements. The curator asked for an explanation at 18:37 (e64d05dc, f8ea029e), nineteen minutes before the question with which the account opens. This is probably what the question came from, although nobody says so. The person who was there would look for it. One sentence is enough.

**What it has wrong, or leaves easy to misread**

4. It says that the question came "nine minutes after the go". That is right, but the batch had by then been running for four minutes (launch 18:52, question 18:56). The words of my task, "just before the launch", are wrong on this point, and the account does not clear it up. It matters a little: a correct answer could no longer have changed the declared number without stopping the run.
5. "Rung L repaired 30 plain defects" counts the checker's errors. The rung's record speaks of five defects, which made about 30 errors. This changes nothing for the lesson.
6. "The count reports and is never red", followed by "Still red is", contradicts itself for a moment. The total is never red; the stage still can be.

**What it has that is not of these days' matter**

Nothing of weight. The promise of 20 and 21 September to bring the stage back as its own plan lies before the days, but it explains how a doubted stage came to stop a batch, and it belongs here.

**What it has better than my page**

- It shows that the first explanation of the stop was overturned by the second study, and why. My page gives only the result.
- It says that the coordinator answered "without opening the script". The talk confirms it: no tool call lies between the question and the answer.
- Its section on method can be used as it stands for pricing another stop, above all the third step: ask first whether the other course would have landed the batch, and only then what it costs.
- It says why the count cannot tell progress from harm, and why two rungs' effects do not add up. My page leaves this out, and it is what somebody needs who wants to build such a measure again.
- It tells that the coordinator listed "the first six" again after the compaction, and that the curator had to reject it twice.
- It is honest about what was tried: batch 3.5 had no rise, so the new rule for a rise had not been tested.
- It keeps the rejected options with their reasons, among them the shared text in the system prompt, which the coordinator had first called the biggest saving.

## Three answers

**Would somebody who was there find the days again?** Yes. The question, the night, the "Finish", the costs, the message that was not understood, and the changes taken one by one are all there, in order and with the right weight. They would miss only the jump from 2 to 23 and the link between P's stop and the red gate.

**What would somebody with the like work do differently because of it?** They would not let an expected number stop a run, and would let a reviewer explain a change of it instead. They would read the script before saying what it does in a case. They would ask of a proposed longer loop whether it lands anything, before pricing it. They would put changes to the curator singly, each with what it does today, what changes, what it saves and what can go wrong. They would not learn from it to look again at the expected numbers when a rung drops out, or that a number measured on a copy is still a prediction.

**Grade: 4.** It is sound and can be used. It needs two or three sentences and no new structure.

**What in the way it is built brought the gaps about.** Rung P was given to another episode, and with it went P's part in this one: the account points away at the very place where the cause lies. In the same way the correction from 2 to 23 seems to have been counted as preparation of the batch and left outside. And because the account opens with the curator's question, it has no place that says what the batch was expected to do to the count. The sentence on the planned 23 belongs into `matter`, and the one on P's stop into the second paragraph of `course`.
