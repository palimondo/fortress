# The line `AnyIntegral comprises { ZZ }`, 20 to 22 September

## What these days were (written before the account was opened)

**What it was about.** Commit `02d09a39f` of 19 September, landed by workers while the curator was away, changed four things in the interpreter's library so that array-plus-number operators work for floats. One change was a single line: `AnyIntegral`, the only level of the number types without a list of what may stand directly below it, got the list `{ ZZ }`. The interpreter needs it to prove that types do not overlap. Without it the library with the new operators does not load.

**20 September.** The curator accepts extensions of the library only if they are proven to be in its own spirit, and asks for a detailed design review (4c1e5d6b-5ba9). The blinded review calls this line "defensible, not yet proven": the generic `Integral` also stands directly below `AnyIntegral`, so the list is false by the specification's rule, and the team had once written such a clause and deleted it (2bec37f7-9815). The curator does not know what "closure" means here and wants a turn for each finding (62f9fa54-60e8). The coordinator defines it, puts it on the list as item 14, and has a one-page explainer written (eb52ede7-7357). A probe counts the checker's errors: 92 without the line, 93 with it, 93 with the repair that the reviewer had proposed (5e972848-106b).

**21 September, 01:00 to 02:45.**
- The coordinator had kept naming the line as a small open choice. The curator suspects that it matches patterns on a summary of a summary (fed1cf37-f8a8). The coordinator admits it has read only two entries of FACTS, and drops the line "until you ask" (47ef656f-d5f0). The curator: wrong move, read the review and help me judge (e69aa7fe-ebf9).
- It reads, and explains from the top down with a new word, "seal" (9d813fe8-8b97). The curator is furious: plain English, this is not how you explained it before, go and find the earlier explanation; and why is this a question at all, what are the consequences, the evidence, the weights? (c22650b0-bb35). The coordinator answers question by question (e52a3df0-7a80). A worker finds the explanation of 19 September in the transcript, and the coordinator tells it again from the bottom up, in the old names (130c4b91-5493).
- The curator holds it to its own recommendation: run the exclusion trace, then we talk (9d34c0a8-10cc). They ask whether that repeats work already done (f4113b00-4144). It does not (963f1181-7edc).
- They ask where the line contradicts the specification, since approval looks like the only logical end (902175bc-10c0), and get the rule and the two lines of code (f2226718-7be3). Then they ask whether the library has precedents, and whether the cited rule is prose or generated from the library (75c65787-49b5). Only this makes the coordinator look. The team met the case three times and each time left the level open, with a `NOT YET` comment and `excludes` written by hand. It takes its "approve" back as premature (eee077d1-c520).
- It then writes as if the other three changes were approved. The curator objects (ead8040b-80c1), gets them explained (d4be1b62-5d87), and approves them (9d835390-cf94).
- The trace lands (c7140d34-1899). The team's pattern does not carry the float operators. 61 of the 64 exclusion errors come from one checker rule that the specification contradicts, and none from the `comprises` lists, which the coordinator had called "the real design question".

**21 September, 17:00.** After fourteen hours of other topics the coordinator says only "the closure, keep with the comment or remove". The curator does not remember (58842997-a6fa), gets the whole matter in one message (f98b9a07-7276), and says they are sure they had already approved it: write the NOT YET, and do what the trace recommends (d717898f-5d37). Recorded as `ee343d779`: the line stays, a comment goes to it, about five lines in the checker go into the first library batch.

**22 September.** The plan for batch 3 leaves the five checker lines out as unmeasured, and says openly that this departs from the curator's word (49b6bfa3-4881). It gives the curator pause (1aa2dd2e-8ba0). A shadow run the same day finds that the five lines would also accept a false list, and that a narrow form of fourteen lines does not (9970255b-8e2d). At the launch the coordinator calls it "the one open piece", out "unless you want it in" (118b11b3-34c1), and the curator says "Go" (bceb5101-edc6). The comment landed that night (`c2b4e2c959`). The checker lines did not, and the question came back on 28 September.

**What I would tell a successor.** The line was right to keep, but the reason was found only by the curator's question about precedent. One claim in the talk is wrong: twice the coordinator said that the interpreter runs identically with and without the line, "measured" (e52a3df0-7a80, f2226718-7be3). The probe had compared the line with the line plus the repair. Without the line the library does not load, as the coordinator says itself in the same message.

## The account against the days (written after it was opened)

Two files tell these days: `09-20-anyintegral-closure.yaml` (called "the closure account" here) and, in `09-20-yes-on-a-label.yaml`, point 4 of `done` on the earlier explanation of the number types ("the label account"). I judge that second file by this point only.

### What is wrong, the weightiest first

1. **The end of the story is out of date within its own days.** `open` says that the lines in the checker had not been tried and were left out of the batch on the 22nd for that reason. They were tried on the 22nd itself, two hours after the plan had said so: the five lines that the curator had approved would also accept a list that is plainly false, and a narrow form of fourteen lines does not (9970255b-8e2d; `perf-probes/nat/zero.md`, section 2, commit `ce36212ed9`). The batch still started without them, and the coordinator then called them "the one open piece" (118b11b3-34c1), although the curator's yes to them was on record. A worker who reads this account would try again what has been measured, or would write the five lines that are known to be unsound.
2. **What the interpreter gets from the line is told wrongly.** `matter` says that it can work out "that a number is never an array". The library already says that by hand: `Array3` and its like carry `excludes { Number, ... }`. What was missing is that a number is never one of the generic ordered types such as `StandardTotalOrder[\T\]`, whose own `MAX` stands beside the new one (`exclusion-trace.md`, section 6; c7140d34-1899). The slip came from the coordinator's own talk (9d813fe8-8b97). It makes point 4 of `wrong` impossible to follow, since "a number is never an array" can be said in an `excludes` clause, and the account says there that the needed fact cannot.
3. **The title gives the wrong lesson.** It says that the coordinator advised "before it read the sources". When it advised, it had read the review, the probe and the explainer (60c21c8a-146c, 9d813fe8-8b97), and it even named the three NOT YET notes. What it had not looked up was what the team did at those three places instead of the list. Points 2 and 3 of `wrong` have this right, so the title contradicts them.

### What is missing

1. **The explanation that failed, and the one that worked.** This was the loudest moment of these days (c22650b0-bb35), and the closure account has no word of it. The label account tells of the search for the old explanation, but only as an example of another topic, and does not say what came of it. The curator went on to a decision at once (9d34c0a8-10cc), and the full retelling in the afternoon used the same order and words and got the yes (f98b9a07-7276, d717898f-5d37). Neither file names the other, so a reader of one does not learn of the second half.
2. **The curator's questions on why this is a decision at all**: why is it on the table, what follows from each answer, what is the evidence, how is it weighed (c22650b0-bb35). The coordinator's answer (e52a3df0-7a80) is the first message in which the matter could be decided: the line is on the table only because it landed without the curator.
3. **The false "measured".** Twice the coordinator told the curator that the interpreter runs identically with and without the line (e52a3df0-7a80, f2226718-7be3). The probe had compared the line with the line plus the repair; without the line the library does not load. It stood unnoticed beside the opposite statement, and the curator called the line "the correct exit" between the two messages. No file tells it.
4. **The approval that had not been given.** The coordinator wrote of "your approval of the commit" for the other three changes, and the curator objected (ed75fe06-8612, ead8040b-80c1, d4be1b62-5d87). Told in neither file. Without it, the yes recorded for those three changes looks like a formality.
5. **What became of the line.** The comment landed in the night to the 23rd (`c2b4e2c959`). The checker question came back on 28 September (6e7c8f12-7422), and the list in today's library is another one. A half sentence with this would keep a reader from taking `{ ZZ }` for the present state.

### What it has better than my page

- The three questions in `worked` are the best part: is the broken rule prose or generated text, how has the team treated the same case, does the other way run on a copy. A worker can use them on any edit of the library. I had them only as events.
- It explains the contradiction with the specification so that a newcomer follows it, and it tells how the reviewer's repair was made the default and then refuted by the count.
- It has the evening of the 20th, when the coordinator put the line up as something to settle before the batch, then withdrew it (8cb4ca03-843e, b3ac37a5-9cc3). I left that out.
- Its figures hold: 92, 93, 93, and 62 exclusion errors of 93, 61 of them from one rule and none from the lists.

Nothing in the closure account is foreign to these days. In the label account, point 4 is right in what it says, but it belongs to this topic more than to that one.

### The three answers

**Would somebody who was there find the days again?** Mostly. The false line, the refused drop, the question about precedents, the trial and the second yes are all there and in order. The curator would miss their own anger about the explanation, their questions about why this was a decision, and the approval they had not given.

**What would somebody with the like work do differently?** They would ask the three questions before advising on an edit of the library, and try the team's own way on a copy. That is worth having. They would also be misled on two points: they would think the checker lines untried, and they would have a wrong idea of what the list proves.

**Grade: 3.** The core is sound and useful, but `open`, one sentence of `matter` and the title need correcting, and the explanation has to come back into this account.

**What in the build brought this about.** The talk was cut by lesson, not by topic: the explanation went to the account on requests for a yes, so the topic lost its turning point, and neither part points to the other. `open` was taken from the message that announced the plan (49b6bfa3-4881) and not checked against the rest of the same day. The sentence on numbers and arrays was taken from the coordinator's words in the talk and not from the trace, which the account names under `docs`.
