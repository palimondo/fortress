# The run time of testFast and testSystem, 2026-08-21 to 2026-08-23

## The days, written before the account was opened

**What brought it up.** Every step of the toolchain upgrade was held back until `ant testFast` and `ant testSystem` were green, and that took about 13 minutes. On 21 August, while the curator was reading back through a long conversation, they wrote that the tests "are always running for quite long" and asked whether that could be improved (c7fbd2b7). The coordinator put the question into a queue. Two minutes later the curator asked why it did not look into it now, since nothing else was running (0475e4a2).

**The investigation.** A scout read the harness and the logs, and the coordinator wrote `explorations/test-suite-speedup.md` (6aaf238e8) and a ranked proposal (be01c22c). Of the 11 minutes of testFast, 97% went to three suites run one after another: CompilerJUTest 256 s, LibraryJUTest 201 s, OtherCompilerJUTest 164 s. The largest single cost was that the first two each wiped the shared cache and then paid a cold rebuild of the library, 99 s and 120 s. testSystem took only about 2 minutes: 382 tests inside one JVM. The note also lists what not to try: threads inside one JVM, removing the 223 child processes, `forkmode="once"`. The proposal promised a gate of 5 to 6 minutes, and testSystem in 40 to 60 s. Nothing was changed without the curator's word.

**The changes.** The curator asked for it to be done for real and tested thoroughly, so that it could be cherry-picked early into the clean series and speed up each step there (a53411a9). The coordinator read this as the first intervention only: wipe the cache once per run. testFast went from 11 min to 8 min 53 s, green twice in a row (4b1e500ca, 5c8951c7). It held the rest for the curator's call, because it reached into the original tree. The answer was "do the full optimization, all your suggested parts, not just first one" (5ec1aae7). Then came four parallel tracks for testFast and four shards for testSystem, each with its own cache under `ProjectFortress/test-caches`. This needed the `bin` scripts to honor `FORTRESS_CACHES`, and `Shell.resetRepository` to wipe the configured cache and not a fixed path (e0f550094, 02ad3c04). testFast fell to 5 min 23 s, and OtherCompilerJUTest now sets its length. testSystem stayed at 2 min 8 s, because the interpreter had already used all four CPUs in one JVM. The coordinator said so plainly and kept the shards because the test runs no longer touch the tracked cache. The whole gate came to about 7.5 min, not the promised 5 to 6. Each shard runs with `FORTRESS_THREADS=1`, which was mentioned only in passing.

**Its place in the clean series.** On 22 August the curator noticed that the order of commits did not name this work: "I haven't heard you mention our unit test optimization pass" (33dbcea6). The coordinator admitted the omission. The order had been written before the speedup existed. It proposed to place it right after the tree is fully green, so that its own gate has something to be compared with (73462146). The curator agreed to the plan and asked for an independent check of it (f2e1e2aa). It became step B8.

On 23 August, with B7 running, the curator asked when the optimization lands, and whether it should not have come right after the first build that runs the tests (3057592f). The coordinator defended the order (5ac56710). B7 was to be the first fully green run of the 2012 tree, and it should be shown on the unchanged harness, so that nobody can suspect the parallel runs of hiding a failure. The price was about four slow testFast runs, 45 to 50 minutes. The curator did not come back to it. B8 landed next: on JDK 8, testFast 12 min 59 s to 6 min 35 s, testSystem 3 min 8 s to 2 min 30 s, with the same counts of 1,377 and 382 tests (dc782185).

**The questions about the numbers.** Asked for the delta, the coordinator gave these figures, about 17½ to 10½ minutes with the compile (06534b1f). The curator remembered about 25 minutes for testSystem (511c441a). A scout searched the transcripts: testSystem had always taken 2 to 3 minutes, and the 25 minutes were the coordinator's own padded estimates, about twice the real time (910e166c). Two phrases in that answer alarmed the curator.
- Some tests had "died early". The curator asked whether checks had been relaxed (e74e6fc0). They had not. Seven tests had failed since 2012 and were fixed on 19 August. The coordinator first said that they had failed "loudly", and after a second scout withdrew the word: the failures had been reported, but under headlines such as "nearly all green" (d500c2f4, 67350c0c).
- `testAll` had never been run (0c1c6b96). It adds little to the gate, but `testDemos` and `testsyntax` had never been run in the revival at all. The coordinator offered one trial run (0f04a648), and again when the series was complete (e32968a9). No answer came in these days.

Later the curator asked why the steps took so long. The gate alone is 11 to 12 minutes for each JDK (be0b45a6, 5a869570). Then the curator asked for short progress reports without "all the timings" (726ce13c).

**What came of it.** In the final history the work is one commit of the 14, "Speed up the test suite: single cache wipe, parallel tracks and shards" (002e997b84). It is the last one before the Scala upgrade, and the tag `modernization/jdk8-baseline` points at it (a070ed65, 60f96091).

## The account held against the days

I checked the account against the messages, the commits 4b1e500ca, e0f550094 and 002e997b84, and the note `test-suite-speedup.md` as it stood at e0f550094. The figures and the technical steps are right wherever I checked them. I could not check what the three workers were told, because their transcripts are not within reach of the script.

**What it has wrong or puts misleadingly, weightiest first**

1. The field `not_taken` opens with "An early place for the speedup in the clean series, which the curator had asked for". The speedup did get an early place. It was the last step of the base block (B8) and stood before every step that changed the toolchain (R1 to R8), so all of their test runs had the new speed. What was not taken was a place still earlier, straight after the first build that could run the tests (B3). The cost of 45 to 50 minutes belongs only to that difference. The account never says where B8 stands in relation to the upgrade. A reader who was not there concludes that the curator's wish was refused, and somebody who was there would object.
2. The field `wrong` gives half its space to the testFast with 223 failures that was run again because its output had been cut to 30 lines. This happened on the same afternoon (b2af9a27, 6cf6bfe6), but it belongs to the move to JDK 25, and nobody in the talk connects it with the question about the run time. The account does not give the cause, a launcher flag that JDK 25 had removed. A reader can take the 223 failures for a part of the problem that the speedup solved.
3. The account doubts the 38 seconds won on testSystem by pointing to an earlier run of 2:32 in one piece. The doubt is fair, and the measurement of 21 August supports it better. But the run of 2:32 (step B3) still had seven failing tests, and the coordinator reported that fixing them had made the suite about 12 seconds longer, since they had stopped early (910e166c, 695f4b24). The comparison needs that remark.

**What it lacks**

1. The whole second half of the talk on 23 August is missing, although the list of workers names the one who "gathered all measured times".
   - The curator remembered 25 minutes for testSystem. The search showed that the suite had always taken 2 to 3 minutes, and that the 25 minutes were the coordinator's own estimates, about twice the real time (511c441a, 910e166c). This is what the next coordinator can use most: give measured times, because a padded estimate stays in the curator's memory as a fact.
   - The curator was alarmed that tests had "died early", and asked whether checks had been relaxed. They had not, but the coordinator had to withdraw the word "loudly" for how the seven old failures had been reported (e74e6fc0, d500c2f4, 67350c0c).
   - `testAll` had never been run, and `testDemos` and `testsyntax` were not covered by any run of the revival. A trial run was offered twice and not answered in these days (0c1c6b96, 0f04a648, e32968a9). This belongs under `open`, where the account names only two smaller matters.
2. It does not say that the forecast for both runs together was 5 to 6 minutes and the result 7.5. It gives only the failed forecast for testSystem.
3. It does not say why the work came in two parts. The curator had asked for the optimization "for real", the coordinator did the first remedy and held the others because they reached into the original tree, and the curator answered that all the parts were meant (a53411a9, 5c8951c7, 5ec1aae7). In the account the second part reads like a new wish of the curator's.
4. It does not say what the commit became: one of the 14 of the final history, and the one that the tag `modernization/jdk8-baseline` points at (60f96091).

**What it has better than my page**

- It explains why the gains of the two steps did not add up: each track has its own cache and compiles the library anew, so LibraryJUTest went from 201 to 88 and back to 243 seconds.
- It explains by the 404 seconds of CPU time why splitting testSystem could win nothing, and that the worker had seen the cause without drawing the conclusion.
- It gives the reason for each of the three ways that lead nowhere, and says why the cache path had to become a setting before tests could run side by side.
- It gives the proof that belonged to each change, two runs in a row for the single wipe, and the unchanged number of tests.
- It keeps the remark that `ant compileAll` still wipes every cache in the repository.

**Would somebody who was there find the days again?** For 21 August, yes: the cause, the remedies, their order and the results are there. For 22 and 23 August only in part. The forgotten place in the series and the question about the order are there, but under a heading that turns the outcome around, and the curator's questions about the 25 minutes, the failing tests and `testAll` are gone.

**What would somebody with the like work do differently because of it?** They would read the times from an existing log before running anything, look for work that is done twice before running tests side by side, give each track its own cache, and measure the CPU time of a run before splitting it. That is real use. They would not learn to quote measured times to the curator, nor that some suites lie outside the two runs.

**Grade: 3.** The technical part alone would earn a 4.

**What in its build brought this about.** The account is cut into fixed fields, `wrong`, `why`, `method`, `not_taken`, `worked`, `open`, which fit one problem with one remedy. The talk of 23 August is neither a remedy nor a result, so it had no field and fell out without a trace. The field `not_taken` wanted something that was turned down, and so the place in the series, which was settled and carried out, was written as a refusal. The field `wrong` wanted a failure, and the nearest one of that afternoon was put in. A plain telling in order of time, with the technical findings after it, would have avoided all three.
