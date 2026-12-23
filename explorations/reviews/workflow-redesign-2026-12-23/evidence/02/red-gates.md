<!-- The eleven gates of the climb batches that turned red, one that stopped, and two failures of the commit stage's checks: which step showed each, whether any other step showed it too, and what the cause was; from gates.tsv beside this file, the judges' rulings and the reviews; 2026-12-23. -->

# Which step turned red, and was it the only one?

The base: `gates.tsv`, 90 results of gate agents from 2026-09-19 to 2026-12-22. 89 ran; 78 were green and 11 red; one stopped at its disk check. The gates of climb batches 13b and 15b ran by hand, outside the workflow, and are not in it; both landed green (their `gate/summary.txt`).

## The red gates, by date

1. **2026-09-20, climb batch 2, `gate:after-review`: the comparison of counts.** 'COUNT DOWN system-2/SystemJUTest 97 -> 95'. No test was lost: two files added to `ProjectFortress/tests/` had moved others along the shards. A false red. Every other step was clean. The first gate of the same run printed the same line, and its agent called it green. (`compile-ladder/climb-batch-2/JUDGE-gate.md`; since then the shards are compared by their sum, F-105.)
2. **2026-09-23, climb batch 3: the checker count.** 'COUNT UP   93 -> 103', declared 102. "No test failed in either suite." The edit was right. Since then the total is reported and never red (P-39; `coordinator/checker-gate-review.md`).
3. **2026-09-28, climb batch 6.5: testFast, compiler track.** `compiler_tests/WitnessIdentityRungG`, 1 failure of 815, 'Cast exception'. It failed again with the same shuffle seed and passed alone, 3 of 3: what the JVM had compiled before it chose the coercion (R-391). The gate's result: "It depends on test order." No other step showed it. (`reviews/batch-6.5-review.md`, item 78.)
4. **2026-09-29, climb batch 6.5b: testFast, library track.** `library_tests/XXXRR32EqualityRungV`, 1 failure of 86: a key in the `.test` file that the harness refuses. No other step showed it. (`compile-ladder/climb-batch-6.5b/JUDGE-gate.md`.)
5. **2026-11-17, climb batch 31: testFast, compiler track.** `compiler_tests/XXXOverloadGenericObjectTwoParams`: a crash of the checker that comes or not by what the same JVM compiled before; seven compiles alone gave the expected message. No other step showed it. (`compile-ladder/climb-batch-31/JUDGE-gate.md`.)
6. **2026-11-23, climb batch 35: testFast, onelibrary track.** Nine run tests, each 'java.lang.VerifyError' at the load of the one library's `QQ`: the checker had broken a tie by the JVM's identity hashes. "Every other gate step is clean." The old step 7 compiled against the prelude and could not see it. (`compile-ladder/climb-batch-35/JUDGE-gate.md`; `reviews/batch-35-review.md`, section 3.)
7. **2026-12-07, climb batch 38, `gate:after-review`: the count stage.** '#shadow STALE': the review's repair had edited `StaticChecker.java`, of which the stage runs a copy. No test failed. The distance stage's edits no longer matched either and it gave no table, which is not red. (`compile-ladder/climb-batch-38/JUDGE-gate.md`.)
8. **2026-12-09, climb batch 39b: step 7.** `tests/Array2SliceAtNonzeroBase.fss`, 'java.lang.AbstractMethodError': a bridge method whose target followed the identity hashes, so a compile of the library drew a good or a bad one. "Everything else is green." (`compile-ladder/climb-batch-39b/JUDGE-gate.md`; the order was fixed at climb batch 40b, R-996.)
9. **2026-12-11, climb batch 40b: step 7.** `tests/RationalTest.fss` no longer compiled: 'Ambiguous coercion in call to operator /' at line 34. A defect of the batch's checker change. Suites, atomic runs, count and distance were clean. (`reviews/batch-40b-review.md`, section 6.)
10. **2026-12-18, climb batch 42: testFast, onelibrary track.** `one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait`: the checker's new rule refused a program that the specification does not allow; the test was respelled. "Every other stage is clean." (`compile-ladder/climb-batch-42/JUDGE-gate.md`.)
11. **2026-12-20, climb batch 42c: two steps, two causes.** testSpecData alone: `SpecData/examples/basic/Trait.Method.e`, refused by a new check of walk that read a left-out parameter type at `Any`; a defect of the batch. testFast's misc track alone: `ArrayStoreJUTest.testFourTasksAddIntoOneElementInsideAtomic`, 60 s at a barrier; a test written wrong (R-1069), repaired in climb batch 42d. (`compile-ladder/climb-batch-42c/JUDGE-gate.md`; `reviews/batch-42c-review.md`, section 6.)

Stopped: 2026-11-07, climb batch 27, step 1: 305 MB free on the disk after its deletions, under the floor of 500 MB (`gates.tsv`; `reviews/batch-27-review.md`, section 7, point 2).

## The commit stage's checks

- **The walk check of microGPT** failed once, at climb batch 39: C5's quick program stopped at 'Ambiguous coercion' on a `MAX` that the batch had added to the library. The gate was green. It holds nothing, so the batch was pushed with it, and the repair came 17 minutes after (`compile-ladder/climb-batch-39/gate/summary.txt:165`; `reviews/batch-39-review.md:188`, `:271`).
- **The compiled check of microGPT** has run at five landings, 41 to 42d, and passed at each.

## By step

- testFast: red 6 times, 5 of them the only red step and once beside testSpecData with another cause. By track: compiler 2, library 1, onelibrary 2, misc 1, othercompiler 0.
- step 7: red 2 times in the 23 gates that ran it in today's form and returned, each time the only one.
- testSpecData: red once, the only step that showed that defect.
- the count stage: red 2 times, the only one each time, once by a rule since dropped and once because its own copy was old.
- the comparison of counts: red once, falsely.
- `ant compileAll`, testSystem and the atomic runs: never red.
- the distance stage: cannot be red.
- the ladder regression, step 7 until 2026-11-24: never red, and no landed comparison ever held a line, 0 of 51 (`coordinator/process-engineering/output-comparisons-2026-11-23.md`, section 1).

A caution on "testSystem never": until 2026-12-22 a rung that changed walk ran testSystem itself before the merge, so the gate was a second look (`.claude/skills/fortress-repo/references/sources.md:2321`). One red of that suite in a rung's run is on record, R-1004's race at climb batch 32. Since `0e0d126e3e` no agent but the gate runs a whole suite in a batch, so the gate's testSystem is now the first look.
