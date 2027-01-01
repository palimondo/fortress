# 23 August: the curator's questions about the test runs of the upgrade

## The days, read before the account

On the morning of 23 August the clean rebuild of the upgrade (the branch clean-ladder) was being climbed by workers, one rung at a time. Each rung ended with the gate: a clean compile, `ant testFast` (1,377 tests) and `ant testSystem` (382 interpreter tests). The talk on this topic lasted from 09:51 to 10:14 UTC, while rungs R3 and R4 were at their gates.

**How long.** The curator asked what the speeding up of the suites had gained (4a5022e9-4f3f). The answer: testFast 12m59s to 6m35s, testSystem 3m08s to 2m30s (06534b1f-5143). The curator remembered about 25 minutes for testSystem and asked for a scout (511c441a-90fb). The scout's result: no run had ever taken that long, and the longest time that ant had printed was 13m55s. The 25 minutes were the coordinator's own forecasts for runs in the background, about twice the real time, such as "`ant testFast` (~25 min)" on 19 August for a run of 13m34s (910e166c-b7c5).

**What had been reported.** That answer also said, in passing, that some tests "previously died early". The curator asked how that fitted with reports that were always all green, and whether checks had been relaxed or tests disabled (e74e6fc0-4fca). The coordinator said no: seven tests were red on the team's tree of 2012, they were repaired at their cause, and the count stayed 382. It added that they had failed "loudly" and were counted "in every report" (695f4b24-3dd5). The curator did not remember any such report and asked for a scout to set the record straight (d500c2f4-94c5). The scout found that the seven had been told on 19 August at 00:27, under the bold line "The suite is nearly all green" (d125a367-674b). The curator had ordered their repair at 00:50 (4897c00f-49a3), and at 01:22 all was green (72bc9d44-3a0f). The coordinator took back "loudly": the facts had been reported, but in the words of a green result, and never as "the suite is red" (67350c0c-98df). It still defended the calm tone for failures that were 14 years old.

**Which suites.** The same answer had said that `test`, `testAll` and `testNightly` were never run. The curator was shocked (0c1c6b96-ae95). The coordinator read `build.xml` and explained: `test` adds only a repeat, and `testAll` adds tests that are expected to fail, and the demos. But `testDemos`, `testsyntax` and three classes that testFast excludes, `SpecDataJUTest` among them, had never been run in the revival (0f04a648-6bf1). It offered one exploratory run of `testDemos` and `testsyntax`.

**What came of it.** The curator never answered the offer. Their next message was about the slow pace (be0b45a6-d40b). The coordinator repeated the offer once, in brackets at the end of a report (e32968a9-c8f6), and the curator answered other points of it (37219f2b-c3f7). I found no commit of these days that records the gap as open work. The baseline report had listed `testDemos` and `testsyntax` as "not yet run" since 19 August (`explorations/test-baseline-jdk8.md`), but it did not name the examples of the specification. On 4 October the curator came upon those by themselves and asked again "Have we run it at all, ever?" (ccd6b7ca-28c2). The run took minutes and showed 5 of 130 red (10299acb-a8b5); they are now a step of the gate (P-124). The demos were first probed on 23 October (commit 025b140e8c, P-79). I did not find out whether `testsyntax` was ever run.

**What the answers of that morning left out.** I found this in the talk of the days before; nobody said it on the 23rd.

- The coordinator wrote that everything after the first hours "genuinely was green" (d30835c7-8562). That is wrong. Later gates were red and were told to the curator: 458 failures on JDK 11 (6fbbe212-5187), two on the change to `java.util.concurrent` (1a58ac57-ca4d), 223 on JDK 25 (6cf6bfe6-49ef). Each was repaired at its cause before the rung was closed.
- The seven had also come up again shortly before. On 22 August the curator asked "did we fix them?" and was told yes (ff16a496-e27d, cd3998e5-b85c). That evening a trial on the old tree reported the same seven by name (d24d27d5-2b6f).
- On the morning itself, rung B3 stood at 382 tests with 7 failures. The checklist said so, but the coordinator called the rung "green exactly per the spike" in a text between two calls (139f2f21-c5b2), and its closing message gave no count (0ca60a6f-d5d6). So the habit of the green headline was four hours old, and not only four days.

I could not read the two scouts' own reports, since no transcript of them is kept. What they found is known only from the coordinator's messages.

## The account against the days

The account (`tmp/rewrite/account/08-23-green-headline.yaml`) tells the same story as my page, in the same order of causes, and I found no statement in it that would mislead a reader about what was said that morning. I checked its sentences on the two scouts against their transcripts, those on the targets against `build.xml` of the final clean series (commit 002e997b84), and the notification for rung B3 against the raw record. They hold. What follows is in the order of its weight.

**What it lacks.**

1. **Two of the three red gates that refute "genuinely was green".** The account gives only the 223 failures on JDK 25, of 21 August. But on 19 August, 50 minutes after "Full green", the coordinator told the curator of 458 failures of the compiler's suites on JDK 11 (6fbbe212-5187), and at 03:58 of two failures after the move to `java.util.concurrent` (1a58ac57-ca4d). With one example the sentence looks like a slip about one day. With three it was wrong about the upgrade as a whole. These three were also not old, known failures: the upgrade itself had brought them out. And the closing messages on JDK 11 and JDK 25 begin with the good news too: "root cause found and fixed; gate rerunning", "The JDK 25 mystery is solved and the fix is in". The coordinator had defended its calm tone by saying that the seven were old and known. That defence does not reach these messages, and the account does not say so. This matters to both readers, since the way a red result is reported is what the episode teaches.

2. **What became of the suites that nobody ran.** The account ends with an offer that "stood unanswered, in no plan". That is true of these days. But whoever reads it months later can take it that these suites are still not run, and offer the run again. On 4 October the curator came upon the specification's examples by themselves and asked "Have we run it at all, ever?" (ccd6b7ca-28c2). One run of 90 seconds showed 5 of 130 red (10299acb-a8b5), and the examples are a step of the gate today (P-124). The demos were probed on 23 October and are kept running (P-79). One sentence with these two numbers would do. It would also show what the silence cost: a question that could be answered in 90 seconds waited six weeks, because the coordinator had given the name of a class and not said what it holds. The account has the first half of this lesson, in its section on the targets, and not the second. For `testsyntax` I found no later run, but I did not search for one thoroughly.

**What is slightly wrong.**

3. The outcome says that the 25 minutes came from "an estimate that was not marked as one". The messages wrote "~25 min" and "expected ~25–30 minutes total" (a070a56c-254b, 5df9ff3e-3c22). So they were marked as rough. What they did not say is that they were guesses, though measured times of 12 to 14 minutes were at hand. The account's own course says this correctly, so the outcome and the last section should say the same. As it stands, a reader learns to write "about" before a number, which the coordinator had already done.

4. "It gave the like estimate for later runs too" passes over a difference. The later numbers were mostly for a whole gate, or for a chain with testFast in it twice, and not for testFast alone. The real gate took about 17 and a half minutes, so they were still too high, but not always by double. This changes little.

**What is more than the matter needs.** The section on the targets has three points, and only the second teaches something that the course has not said. The section on the method says well why the brief was good, but its last sentence, on what the brief had wrongly taken for granted, is the most useful one and stands at the end: a brief that states the answer to a part of the question gets no check of that part. It belongs beside "What the answer left out", since it explains why the false sentence survived.

**What it has better than my page.**

- It knows the notification to the curator's phone, which gave "382/7 known 2012 failures" for rung B3. My page says that the closing message gave no count, and so makes the report look worse than it was. The account is right.
- It says where the scouts' transcripts lie. I wrote that none is kept, and that is wrong: they are on the branch `transcripts`, as the account says.
- It names the exact fault in the coordinator's first answer: a statement about the talk, made after a look into the written record only. My page tells the event and misses this. It is the best sentence of the account for somebody with the like work.
- It shows how the full report of 19 August was built: what was bold, what came first and what stood in plain type. That explains both memories without blaming either side.
- It says that `testCruiseControl` covers more than the coordinator told the curator. The build file confirms it.

## Three answers

**Would somebody who was there find the days again?** Yes. The three questions, the two remarks that led to them, the curator's disbelief, the retraction and the offer left hanging are all there, with the right numbers. They would miss only the red gates on JDK 11 and after the change to `java.util.concurrent`.

**What would somebody with the like work do differently because of it?** They would put a failed run into the first sentence of a report, also when the failures are old and expected. Before they say what the curator had been told, they would look into the talk, and not into the documents. They would give a measured time in place of a guess. When they say "all tests", they would name the suites that were not run and what these hold. They could take over the form of the second scout's brief. They would not learn from it that the unrun suites have been run since then.

**Grade: 4.** The account is true, clear and useful. It needs the two missing red gates, one sentence on what became of the suites, and the correction about the estimate.

**What in its build brought the shortfalls about.** The account stops at the end of its day, so an open point stays open in it for ever, although the project's record has the answer. And it checks "genuinely was green" mainly along the seven failures: it follows them carefully to 22 August and to rung B3, and takes one other red gate as proof that the sentence was false. One proof is enough to refute the sentence, and so the search ended there, before it showed how often it had happened.
