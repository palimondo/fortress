# What the coordinator asked of the curator from the evening of 20 September, and the talk about sizes in types

## First part: the days, written before the account was opened

**What brought it up.** On 20 September the curator had the coordinator write a boot note and compact at 432K tokens, to have it in its best state for consequential decisions (92f492b1-3103). At 23:25 the curator asked for three things: where the project stands, the goal, and which decisions would unblock a run through the night (de5b201f-f56e). The coordinator had booted from summaries. It answered with a batch of three rungs and asked for a yes to "one library", a yes to "the stage as the test" and a go, and it named "array decision F" in passing (8cb4ca03-843e).

**How the asking failed.**
- The curator did not understand a warning about the integer tower's closing line and asked twice. The second answer ended "I should not have raised it" (173ac179-f9c3, b282a531-e4f5, b3ac37a5-9cc3).
- They asked what their own concerns about the checker-count stage had been. The coordinator told them from the compaction's summary. No file held them, and a worker had to recover the words from the transcript (40ab641b-84b6, 039c3761-98c3, cbe8cdf4-8cac). Those words were: a count is not a measure of the work.
- At 00:37 they refused: "I'm not giving any yeses until I understand what I am agreeing to" (f59e4e2c-15db). The answer explained the names, and then asked for "go" on four workers at once (20aae468-daf1).
- At 00:50 they named the fault: they want to say yes, but "this is just pressuring me to give approval without understanding", a different failure from the unauthorised work of the 19th (05096164-1591). The coordinator put it as asking "for a yes on a label", and wrote the rule into POSITIONS, commit 43d4607a7: one ask per message; it says what the worker does, what comes out, what it touches and costs, what a yes commits to and what a no costs; explanation first, recommendation last (a35a8058-222b).
- At 01:01 they caught a false sentence: "nobody has yet looked inside the checker". The 677-line `nat-checking-plan.md` had done so (fed1cf37-f8a8, 47ef656f-d5f0). The coordinator then dropped the closure question altogether. That was wrong too: "Read the review behind them! Then help me judge and decide." The curator's diagnosis was that recorded knowledge is not found. 48 notes were missing from the index, and they were added (e69aa7fe-ebf9, 9d813fe8-8b97).

**What worked instead.** Primary documents were read first and there was one subject per message. The closure took an hour of questions. The question about precedents made the coordinator withdraw its own "approve" as premature (75c65787-49b5, eee077d1-c520). The curator ordered one worker, the exclusion trace, and it was the only probe of that night. No batch ran. The trace showed that one checker rule causes 61 of 64 exclusion errors, and that the team's own pattern would not carry the float operators (c7140d34-1899). The closure was approved on 21 September at 17:08 (d717898f-5d37). Two slips on the way: the coordinator wrote as if three other changes were approved (ead8040b-80c1), and it reverted a correctly recorded library decision on a misread message (447d92ba-0258 to 4a25574f-762d).

**Sizes in types (`nat`).** Three short lessons were given, on what a size is, on what the plan changes, and on what the "shadow" is (3f30b9da-c1a3, f40549c2-72f9, d716ec8f-5c5c). A shadow is the change built on copies beside the tree and measured, with nothing landed. After lesson two the curator chose the middle option, an unknown size is an error only where it is used, and approved the shadow (66d11883-ded2). Its results:
- The design works on small programs, and the 81 "not yet implemented" crashes are gone. The plan's "no Java" was wrong, and the run time has no notion of a size (cadf444b-3319).
- Two suspect slice errors were the new rule's fault, and a slowdown was the tree's (433856da-4e05). This follow-up had lain for hours because it was put as "one word" at the end of messages, until the curator asked why slices were not being cleared (4e0ecf91-c256, 80e33a92-b410).
- One Java helper takes the crashes from 41 to 5 (7e0b3719-8c86), and then they reach zero. Behind them lay 173 errors, later counted as 203, from rules that had never run (9970255b-8e2d, 2c7d7e27-afc3).

**The night work, second attempt.** On 22 September the curator was lost again and felt steered by a "go-go attitude". A picture in order of dependency helped (fe146b29-9716, 5a1c12d0-e736). They then set the planning rule: a fork that a probe can settle is probed during planning and not left to a worker (b0eaea4e-aa05, commit e9b325ac9). Two ways to carry a size at run time were built and compared, with A as the default (46204536-78c9). Batch 3 was explained on one page. The declared count of 2 turned out to be a subtraction and not a measurement (e64d05dc-248b, f8ea029e-5832). The "Go" came at 18:46 (bceb5101-edc6).

**What came of it.** Batch 3 ran that night. Rung P stopped on a real design rule (59e3fba2-7d7a). The run ended without landing, with the count 103 against a declared 102 (55f9d292-d907, 59b617e1-5add), and it landed after "Finish" on the 23rd (52e662bd-7e72). The size question stayed open past these days: design A was offered at the end of many messages and not answered. On 24 September it was put again as a full ask, now recommending B (8c609f75-06b1), and B was recorded (8fde7588-731f), because later probes had turned against A.

**What I would hand on.** Before asking, read the primary document. Say in the message what the work does and what a yes binds. Neither drop a question that was badly put nor bundle it. Keep the open asks visible as asks. Measure what a probe can measure before anyone has to decide.

## Second part: the account held against the days

What I checked against the talk, the briefs and the reports was right, apart from two small points at the end of this part. The faults that matter are omissions. I could not look at the neighbouring accounts, so where I say "not told", another file may tell it. This account then lacks the pointer.

**What it lacks, the weightiest first.**

1. **Design A was overturned two days later, and the account does not say so.** It ends with a trial that favours A, and a yes to A that is still open. On 24 September three more probes showed that under A a call which picks an overload at run time silently picks the wrong one (510a96ca-cdad, `explorations/perf-probes/nat/size-probes.md`). The curator then took B (8fde7588-731f). Somebody who was not there would carry on with A. They would also miss the lesson about the trial: the programs run on 22 September held no call that picks at run time among overloads generic in a size, so "both ran the same programs" proved less than it seemed. One sentence in `open` would mend this.

2. **The 23 errors never came about.** The account gives 23 as the measured result of the repairs of batch 3, and closes with the start of the batch. An hour and a quarter after the start, still within these days, the rung with the checker's repair stopped (59e3fba2-7d7a). The repair broke a rule that the designers had adopted on purpose, and a program accepted under it died at run time. The batch landed on the 23rd with the count at 103 (52e662bd-7e72). As it stands, a reader takes the relaxation for sound and the number for reached. The account needs one sentence and a pointer to the episode on that rule.

3. **The second request, the count as a stage of the gate, is never followed up.** The account names three requests at the start and tells how two of them went. It says that a worker had to look up the curator's doubts, but not what they were: the number was known already, and a count says nothing about how much work is left (1e9c357c-9a08, 8cf60847-1a39). The coordinator itself noted that no yes had been given (cbe8cdf4-8cac). The stage then went in as the second of two documents under the word "prep" (80e33a92-b410, 9c350319-9b75, 07af5c28-c140), without a word about those doubts. This is the account's own subject happening again after the rule was written. It also had a price, because this stage was the one red item in the gate of batch 3 (55f9d292-d907).

4. **Withdrawing everything was also wrong.** The account says that the coordinator withdrew all requests and offered lessons, which reads as the cure. In the same message it had dropped the question of the integer tower's closing line, and the curator answered: "Wrong move … Read the review behind them! Then help me judge and decide" (e69aa7fe-ebf9). Without this, somebody who is told off for a poor request learns to stop asking. The right move was to read, explain and ask again.

5. **The curator lost the thread a second time, and what helped is missing.** On 22 September at 04:52 they said that they were again being steered with a "go-go attitude" and did not feel in control (fe146b29-9716). Each request had been explained by then. What was missing was the whole: what is decided, what is only tried out, and what depends on what. A picture in order of dependency answered it, with the assurance that nothing lands without a batch and no batch starts without their go (5a1c12d0-e736). The account mentions this message only as "a survey of the work ahead" in which three letters stood unexplained. So it keeps the flaw of the message and loses its use.

**What is wrong or slightly off.**
- The heading says that decision F was ordered "once it was explained". The curator ordered the shadow after lesson two. What it would answer, and that it was decision F, came in the reply that also reported the launch (66d11883-ded2, d716ec8f-5c5c). The body has the order right.
- The account does not say whose the wrong subtraction to 2 was. The coordinator said it was its own and that it had handed the number to the worker (f8ea029e-5832). The text reads as if the worker who wrote the plan had made the promise.

**What is not of this matter.** Nothing is foreign to these days. The paragraph on the library decision that was recorded, taken back and recorded again belongs here in its first half, a request that need not have been made. The misread message in its second half could go.

**What it has better than my page.**
- It sees that the boot note had already told the coordinator to put one decision at a time and never to name a point by its number, and that this had not helped. That is the most useful sentence for anybody who thinks of writing another rule.
- It sees that the rule in POSITIONS leaves out the cause, which was not reading the documents first.
- It tells how a shadow is built and what made its numbers usable. I had left that out, and a worker could act on it.
- It notes that the request for A gave lines and speed but did not explain what the run time does. The curator's reply on 24 September bears this out (aa69e6ce-90ad).

## The three things

**Would somebody who was there find the days again?** Yes, for the night of the 20th and for the trials on sizes. They would miss the morning of the 22nd, when the curator asked for the whole picture. They would also look for the word "shadow", which everybody used, and find it once, in brackets, under `trial`.

**What would somebody with the like work do differently?** They would read the documents before asking, put into the request what the yes binds, and try out a known fork before the batch is written. They would build a trial with points to stop at and counts that can be compared. But they might also start from design A, rely on the relaxed checker rule, and believe that withdrawing a poor request is enough.

**Grade: 4.** It is accurate, clear and useful, and a few added sentences would mend it. The first two are needed, because without them the account points to results that did not last.

**What in the way it is built brought this about.**
- The account stops at the last day of its span, even where a result was overturned soon after. `open` says what was unanswered on that evening, and has no place for how it ended.
- It joins two subjects, how to ask and how the checker learns sizes. After the first third the second takes over, so later turns of the first (the "prep", the second loss of the thread) fall out or shrink to a remark in `outcome`.
