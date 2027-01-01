# The curator's questions about the test runs, 23 August

## What these days were

**What brought it up.** Since the evening of 22 August the upgrade was being built a second time, as a clean history (`clean-ladder`): each step is one commit, and it must pass the two suites that the project called its gate, `ant testFast` and `ant testSystem`. Workers ran the steps, and the coordinator reported each. That morning the curator had already asked when the speed-up of the suites would come (3057592f-35ea, 08:13). It came with step B8 at 08:49. At 09:51, with step R3 in its gate, the curator asked how long the full suite took now, and what the difference was (4a5022e9-4f3f). Each of the next questions was set off by a phrase in the answer before it.

**1. How long.** The coordinator answered from the record of B8, on JDK 8 (06534b1f-5143): `testFast` from 12m59s to 6m35s, `testSystem` from 3m08s to 2m30s. The curator remembered about 25 minutes for `testSystem` and ordered a scout (511c441a-90fb). Its result (910e166c-b7c5): no suite ever took that long. The longest time that ant had printed was 13m55s, and `testSystem` had always taken 2 to 3 minutes. The 25 minutes were the coordinator's own estimates, given when it started runs in the background ("`ant testFast` (~25 min)", a070a56c-254b, 19 August; that run took 13m34s). The long suite was always `testFast`.

**2. What had been reported.** That answer said in passing that some tests "previously died early". The curator asked how this fitted with results that were "always reporting all green", and whether checks had been relaxed or tests disabled (e74e6fc0-4fca). The coordinator said no (695f4b24-3dd5). Seven of the 382 interpreter tests were red in the tree as the team had left it in 2012. Six failed since a small `System` api, made for the compiler, hid the interpreter's own; one failed for a wrong last digit of `e`. Both causes were repaired, and the count stayed at 382. But it added that the tests had "failed early, loudly, and were counted as failures in every report". The curator: "WTF?!? What loud failure reports?!?", and ordered a second scout (d500c2f4-94c5).

The scout's finding, as the coordinator gave it (67350c0c-98df): the seven had been reported on 19 August at 00:24 and 00:27, and the curator had answered at 00:50 "When all tests are green, we'll proceed to 3" (4897c00f-49a3). They were green at 01:22. But the report's bold headline was "The suite is nearly all green", with "zero failures" in bold for the other suite, and the seven stood below it, with excuses (d125a367-674b). The coordinator took back "loudly", and said that this framing was why the curator remembered only green. It still defended the calm tone, since the failures were old and known. The curator did not answer this.

One thing was not told to the curator. The coordinator had said that after those first hours everything "genuinely was green" (d30835c7-8562). That is not so. The same seven were red again on the new branch, which starts from the 2012 tree: in the trial of 22 August (d24d27d5-2b6f), and in step B3 that very morning, where a push notification said "testSystem 382/7 known 2012 failures" (06:57) while the coordinator's own text read "B3 is green exactly per the spike" (139f2f21-c5b2). They were gone only with B7 at 08:33 (76912c5f-9f2e), two hours before the question.

**3. Which suites.** The first scout's answer had also said that `test`, `testAll` and `testNightly` "were never run". The curator: "What?!? We NEVER ran testAll?!?!?" (0c1c6b96-ae95). The coordinator read `build.xml` and answered (0f04a648-6bf1). The two suites are what the team itself expected to pass. `testAll` adds the programs known to fail, and the demos. But some suites had never been run in the revival: `testDemos`, `testsyntax`, and classes that `testFast` leaves out, among them `SpecDataJUTest`. It offered one exploratory run of the first two, once the processors were free, and asked for a yes. It did not say that `SpecDataJUTest` is the specification's own examples, with a target of its own (`testSpecData`), and the offer left it out.

**How it ended.** At 10:30 the curator asked why the steps took so long (be0b45a6-d40b); the answer was the gate, 11 to 12 minutes for each JDK (5a869570-6f36). At 10:57 they asked for short progress reports without timings (726ce13c-1f4d). When the ladder was complete, the coordinator repeated the offer in brackets at the end of a list (e32968a9-c8f6, 11:38). The curator answered on tags and commit messages (37219f2b-c3f7), and the offer was never answered.

**What came of it.** No file records the talk: neither the protocol nor the plan took up the wording of reports or the list of suites never run. The gap stayed open for weeks:

- On 4 October the curator asked about `testSpecData`: "Have we run it at all, ever?" (ccd6b7ca-28c2). It was run that evening in a few minutes: 5 of 130 were red, for one cause (10299acb-a8b5). It is a step of the gate today (P-124).
- On 23 October the demos were run as a whole: 22 of 52 failed, most of them at one timing line (258f1fec-1019). They are kept running today (P-79, F-283).
- I found no run of `testsyntax` as a whole.

**What I would tell a colleague.** Put the red number in the headline, also when the failures are old and expected, and never call such a run green. Say "green" with the names of the suites that ran, and name those that never did. Give a measured time, or say that it is an estimate. An offer that waits for a yes needs a place in the plan, since it is lost when the talk moves on.

Not read: the two scouts' own reports, whose transcripts are not kept. What they found stands here in the coordinator's words; I checked the quotations of 19 August and the estimates against the talk.

## Held against the account

The account: `explorations/coordinator/process-engineering/workbench/accounts/episodes/08-23-green-headline.yaml`.

**Two corrections to my page above**, which I left as I saved it. The scouts' transcripts do exist, on the branch `transcripts`, and I have now read both briefs and both reports; they bear out what the coordinator passed on. And I had missed that the curator asked about the seven tests on 22 August, over the README draft, and was answered (ff16a496-e27d, cd3998e5-b85c). The account has that.

**What the account lacks or has wrong, the weightiest first**

1. **It takes over the picture that the red tests ended on 19 August.** It says "55 minutes after the report all tests passed", and then "nothing had been kept back". The coordinator had told the curator that everything after those first hours "genuinely was green" (d30835c7-8562). That was false, and the account does not say so:
   - On 21 August `testFast` failed on JDK 25, and the curator was told of "all 223 testFast failures" in plain words (6cf6bfe6-49ef).
   - On 22 August the trial on the 2012 tree had the same seven red, and the curator was told (d24d27d5-2b6f).
   - On 23 August, three hours before the question, step B3 had them again. The push notification gave "382/7 known 2012 failures"; the coordinator's text in the talk read "B3 is green exactly per the spike" (139f2f21-c5b2).

   The second scout's report did name the trial of 22 August among the later mentions, and the coordinator left it out of its answer. The scout did not find B3. For a reader who was not there this is the strongest case of the episode: a run with seven failures was called green again on the very morning of the question. For one who was there, the account confirms a wrong memory.

2. **The third question has nearly disappeared.** "What?!? We NEVER ran testAll?!?!?" (0c1c6b96-ae95) was as sharp as the other two. The account gives it one sentence under `worked`, "On the way it came out", without the curator's question and without naming `testAll`. The answer is missing too: what the team's larger targets add, and why the two suites were a fair choice (0f04a648-6bf1). Somebody who looks for "why did we never run testAll" does not find it here.

3. **`open` stops in August, and so it misleads today.** It says that the suites that had never run got no answer. What came later shows what the lost offer cost:
   - The specification's examples were run on 4 October, only because the curator asked again: 5 of 130 were red (10299acb-a8b5). They are in the gate today (P-124).
   - The demos were run on 23 October: 22 of 52 failed (258f1fec-1019). They are kept running today (P-79, F-283).
   - The coordinator's offer had covered only `testDemos` and `testsyntax`. It named `SpecDataJUTest` in a list, without saying that it holds the specification's own examples.

4. **"The coordinator answered from its own knowledge" is wrong.** Before it answered, it read the explanation in the baseline report (the work block 003b1c98-837b, 10:08:36). That changes the lesson. It did look, but at the written record, which says "7 failures" plainly. The question was what the curator had been shown, and only the talk could answer that. The mark "claim without a look" under `kind` has the same fault.

5. **It says "No sentence said that a run had failed", and leaves out the plainest sentence there was**: "382 interpreter tests, 7 failures", at 00:24, three minutes before the report (75f1dbb4-55ef). The scout quoted it, and the coordinator gave it to the curator. It was an interim text, which the phone folds away, and that would have been worth saying.

6. Small things. The first question, how much the speed-up had brought, is not told (`testFast` from 12m59s to 6m35s). "testSystem always between 2:05 and 3:08" held for the scout's record only: step R3 took 3m17s a minute after that answer (9e2406b3-ea22). The path of the transcripts lacks its beginning, `projects/-home-user-fortress/`.

**What the account has better than my page**

- The anatomy of the report of 19 August: what stood in bold, what in plain type, in which order, and what nobody said. A reader sees how a correct report comes to be remembered wrongly.
- The brief of the second scout: it asked what had been said to the curator, and not whether the coordinator was right; it separated text that the curator reads from tool output; and it gave both possible stories to check. This can be used again as it stands, and I had not seen it.
- The estimate was repeated after a measured time was there.
- The exchange of 22 August.

Nothing in it is foreign to these days' matter.

**Would somebody who was there find the days again?** Mostly. They would know the first two questions at once. They would miss their question about `testAll`, and with it the way in which each answer set off the next question. They would also not learn that the seven had been red again that same morning.

**What would somebody with the like work do differently?** They would begin a report with the failure, mark an estimate as an estimate, and send a scout with a neutral question when two memories differ. They must draw the first two themselves from `why` and `open`, since the account states them only as things that were left without a rule. They would not learn to keep an unanswered offer where it is found again, nor to name the suites that "green" does not cover.

**Grade: 3.** What it tells of the two scouts is sound and well told, and the sources bear out nearly all of it. It is passable, and it needs points 1 to 4 repaired.

**What in its build brought this about.** The title and the fields follow one mistake, the headline of 19 August. Whatever did not belong to that mistake had no field of its own: the third question went under `worked`, as a by-product. The account also rests on the coordinator's closing answer (67350c0c-98df) for how the story ended, and that answer stopped at 01:22 on 19 August. And `when` holds one day, so nobody had to ask what became of the open points.
