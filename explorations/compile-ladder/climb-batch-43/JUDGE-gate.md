<!-- The gate judge's ruling of climb batch 43, run 1: the gate is red on one line, testSystem's count one test down; the lost file is sound, no test failed, and the repair writes the expected failure that R-1681 owes, which puts the count back. -->

# Climb batch 43, run 1: the gate's judge

- escalated by: the gate on `main`, code head `084ebfb544`, red on one line, 'COUNT DOWN	system/SystemJUTest	1122 -> 1121'
- decision: **repair**, by one new test file. No rung's code is at fault, nothing is dropped, and the deleted test stays deleted. The batch owes walk's suite one expected failure, R-1681's; writing it now puts the count back at 1122
- first launch of this role: `explorations/compile-ladder/climb-batch-43/JUDGE-gate.md` did not exist, and `git log a45ec22ded..HEAD` held no commit of it

## The red

`gate_compare "$(last_landed_summary)"` on the gate's `summary.txt`, against `explorations/compile-ladder/climb-batch-42d/gate/summary.txt`, prints two lines, and only the first is red:

    COUNT DOWN	system/SystemJUTest	1122 -> 1121
    COUNT SUMMED	compiled-tracks	2784 -> 2809	fast-compiler/CompilerJUTest 1711 -> 1730, ...

testSystem runs each `.fss` and `.sh` file of `ProjectFortress/tests/`, once. The base has 1,121 `.fss` files and one `.sh` file, `HEAD` 1,120 and one (`git ls-tree --name-only <commit> ProjectFortress/tests/`). The two listings differ by one name:

    < ProjectFortress/tests/XXXNumeralBesideTypeParameterWalk.fss

So the line has one cause, and no `.test` file or `tests=` line of that folder is part of it.

The gate's results hold for `HEAD`: `git diff --stat 084ebfb544 HEAD -- ProjectFortress Library build.xml` prints nothing. Every other step is green: 0 failures and 0 errors in every suite row, 72 of 72 atomic runs, step 7 'LISTED	495	PASS 495	FAIL 0	LEAVES 0	GONE 0', the count 'COUNT SAME   0, declared none' and the distance 'DISTANCE SAME   0'.

## Ruling

### The deleted file is no lost test

Rung N's commit `82a6177fb4` deleted `tests/XXXNumeralBesideTypeParameterWalk.fss`, the expected failure of R-1017, because its patches repair that row. Its one assertion was `g(5)` giving `"nn32"`, for `g[\T\](x: T)` beside `g(x: NN32)`. The same two declarations now stand at `ProjectFortress/tests/NumeralMostSpecificWalk.fss:37-38`, and the assertion at `:118` with its value kept. That test was seen failing on the base's code, 'FAIL: J7/0:generic =/= J4/0:nn32' (`explorations/perf-probes/generic-equals/REPORT.md:92`), and it passes in the gate's run, 'interpret .../tests/NumeralMostSpecificWalk  OK'.

The skill asks for this: "Assert each case in one test only. Add a new case to the test that already asserts cases of its kind" (`.claude/skills/fortress-repo/references/tests-writing.md`, "Names, comments, citations"). The probe did it so (`perf-probes/generic-equals/REPORT.md:126`), the batch's record foresaw it (`explorations/coordinator/CLIMB-BATCH-43.md:92`, `:180`), and R-1017 is closed on the test that holds the case. Putting the file back under a plain name would assert the case twice, to feed a counter. It stays deleted.

### The gate read its rule right, and the rule stands in this run

The count's rule has no exception for a declared loss: `gate_compare` takes no such argument (`explorations/coordinator/tools/gate-functions.sh`, `gate_compare`), and the gate's brief calls every such line red. Earlier batches met it by keeping the count: climb batch 29b's fork A7 replaced two deleted library tests by two library tests (`explorations/coordinator/CLIMB-BATCH-29b.md:208`), and climb batch 8's record asked its rung I to do the same (`CLIMB-BATCH-8.md:345`). This batch's record foresaw the loss and asked for no replacement: that is the source of the red. I do not loosen the comparison here. Whether it should take declared losses is a question of form (judge-gate.1).

### The batch owes walk's suite a test

The review measured a defect and wrote its row without a test. R-1681 (`explorations/fortress-gap-ledger.md:952`): `i DIVREM n`, `i DIVMOD n` and `i DIVIDES n` for `i: ZZ32` and `n: ZZ64` are refused on both paths, under walk 'Failed to find any matching overload'. Its reproducer is `none`. The row is `NEGATIVE-VERIFIED`, so a rule settles it (`Specification/basic-lib/basic-integers.tex`, "Integers"), and `PLAN.md:88` holds the repair as settled by P-74 and P-47. For such a defect the skill asks for "a gated `XXX` test that asserts the rule's answer. Write it in the change that measured the defect, even if a later change will repair it" (tests-writing.md, "How a defect is recorded", 2). It is a defect that walk shows, in the library, so its place is `ProjectFortress/tests/`.

That file is owed whatever the counter says, and it is one test of testSystem. With one test more in one shard, `gate_compare` prints no `COUNT DOWN` line and returns 0; I tried it on a copy of the summary.

I looked at the two other tests that the review left owed. review-routed.1, `m(1, 2)` and `3037000500 + j`, is compiled, so it would run `testFast` again and would not move this count. review-routed.2 changes four messages and no count. Both stay where `PLAN.md` has them.

### What each side had right

- The gate: right on the line, on its cause, on the assertion's new place and pass, and on the rule that leaves it no choice. Right that nothing needs a repair of the source.
- Rung N: right to move the assertion and delete the file.
- The review: right on R-1681's fact and on its place in `PLAN.md`; wrong to leave the row with no gated test.
- `CLIMB-BATCH-43.md:92`: right on which suites change, but it names a loss that its own gate turns red.

## The test lines that the batch changed

Read from `git diff -U0 a45ec22ded...HEAD` of every file under `ProjectFortress/tests/` and the `*_tests/` folders. Every line below stays as it stands on `main`; the last column gives the rule that decides it.

| Lines on `main` | Change | Rule |
|---|---|---|
| `tests/`: `InferCoercionRungK.fss:12`, `InferExpectedTypeCall.fss:10`, `InferVarargs.fss:11`, `IntSemanticsRungI.fss:17`, `IntegerConversionsWalk.fss:16`, `IntegerMaxNumMinNum.fss:20`, `IntegerMinMaxRungM.fss:15`, `IntegerOrderNumerals.fss:16`, `IntegerPowerContractWalk.fss:30`, `NatValueZZ32Walk.fss:10`, `NativeHelperShiftPowerWalk.fss:32`, `NumeralLeftOfRR32Walk.fss:9`, `NumeralWithNN32.fss:15`, `RR32SiblingRungV.fss:10`, `StringAvFlat.fss:10`, `WrapOperatorsRungD.fss:17`, `ZZ32BigEndsWalk.fss:12` | `else => v.asString \|\| ...` to `else => "" \|\| v \|\| ...` | stays: `Any` declares no `asString` (`ProjectFortress/LibraryBuiltin/AnyType.fsi:14`; R-1293, `PLAN.md:89`); the text that each line gives is the same |
| `tests/ArrayFactoryNumberTypes.fss:40-45` | `b DOT b` moved into a `typecase` arm at `Vector[\ZZ32,2\]`; the value 8 is asserted as before, and the other arm gives 0, so a wrong type is still caught | stays: R-1653 |
| `tests/RR32SiblingRungV.fss:53` | `a^2.5` from `2.7556759606310752 : RR64` to `2.755676 : RR32` | stays: P-173, a numeral beside a value has the value's type |
| `tests/RR32SiblingRungV.fss:67` | the message of `a = 1.5`; the value is kept | stays: P-173 |
| `tests/SmallIntegerTypes.fss:260` | a `ZZ8` 1 and an `NN8` 1 from not `=` to `=` | stays: P-165, the two meet at `ZZ16` |
| `tests/XXXNumeralBesideTypeParameterWalk.fss`, deleted | its assertion at `tests/NumeralMostSpecificWalk.fss:118`, value kept, message shorter | stays: above |
| `compiler_tests/NumeralMostSpecificCompiled.fss:33-36` | `x^3` for an `x: RR64` is the power at `RR64`; the integer power is asserted at `x^three` | stays: P-173; both values are still asserted |
| `compiler_tests/XXXOverloadReturnEveryInstance.fss:13` | `c: Circle` to `c: Round` | stays: foreseen by the probe (`PLAN.md:201`) |
| `compiler_tests/XXXNumeralEqualsRR32Compiled.test`, with the new `NumeralEqualsRR32CompiledLink.test` | the compile's refusal, now cured, becomes a link that passes and a run that fails after `REACHED` | stays: the pair's form in tests-writing.md, "Writing an `XXX` test"; R-528 |
| `compiler_tests/`: `CrossComponentDispatchMethod`, `OverloadExistentialMeet`, `OverloadTwoGenericBare`, each with its `.test` files, and `InferManyLoneParameters`, once `XXXInferComboCap` | promoted without the `XXX`; the three run-time ones lose `println("REACHED")` and key on `PASS`; the last keys on its run's value in place of the refusal | stays: tests-writing.md, "Promoting an `XXX` test"; R-1307, R-537, R-506 |
| `compiler_tests/CrossComponentDispatchMethodLink.test`, deleted | its `link` now stands in `CrossComponentDispatchMethod.test` | stays: `CLIMB-BATCH-43.md:137` |
| `one_library_tests/OneLibraryFixedWidthOverflowRungB.test`, once `XXX` | a refused compile becomes a compile that passes; the refusal that is left, an `NN64` shifted by a numeral, is pinned by `XXXOneLibraryShiftNN64ByNumeral.test` | stays: R-1277 |

No assertion of the base is gone: each removed line above has its value asserted at the place named, or its new value by the decision named.

## Instructions for the repair

1. **The test**, `ProjectFortress/tests/XXXDivRemNarrowerIntegerFirstWalk.fss`, new, for R-1681:

       (* DIVREM, DIVMOD and DIVIDES of a ZZ32 on the left of a ZZ64 run at ZZ64, as they do with the ZZ64 on the left. *)
       component XXXDivRemNarrowerIntegerFirstWalk
       export Executable

       run(): () = do
           i: ZZ32 = -45
           n: ZZ64 = 7
           (q, r) = i DIVREM n
           assert(q, -6, "the truncating quotient of a ZZ32 -45 and a ZZ64 7")
           assert(r, -3, "the remainder of the truncating division")
           (fq, fr) = i DIVMOD n
           assert(fq, -7, "the floor quotient of a ZZ32 -45 and a ZZ64 7")
           assert(fr, 4, "the remainder of the floor division")
           five: ZZ32 = 5
           w: ZZ64 = 45
           assert(five DIVIDES w, "a ZZ32 5 divides a ZZ64 45")
           println("PASS")
         end

       end

   The values are those of `Specification/basic/operators/opr-overview.tex`, "Multiplication, Division, Modulo, and Remainder Operators" (`:137-141`). No `.test` file. It must fail for R-1681 and nothing else: if walk stops at the parse, at a name or at another line than `i DIVREM n`, correct the program.
2. **See it work, twice**, through `harness-one.sh` (tests-running.md, "Interpreter tests"), each run captured where your brief says. As it is: an expected failure whose output holds walk's 'Failed to find any matching overload', then 'OK (1 test)'. Then, for one run, with `i` and `five` declared `ZZ64`: the harness must report it red, which shows that every value above is right. Restore it, and run it once more as it is for the capture of your `testRuns` entry. No build is needed: no Java, Scala, grammar or library file changes.
3. **Change no other file that the gate reads.** Do not restore `XXXNumeralBesideTypeParameterWalk.fss`, and leave every line of the table "The test lines that the batch changed" as it is. No file of `compiler_tests/`, `one_library_tests/` or `library_tests/` changes: one would run `testFast` again. Do not edit `gate-functions.sh`, nor `explorations/compile-ladder/gate/suite-compiled.tsv`. The checker count and the distance stage are not run: neither reads `ProjectFortress/tests/`.
4. **The record, in the same commit.** (a) `ledger.py rewrite 1681 FILE`: the reproducer cell from `none` to `ProjectFortress/tests/XXXDivRemNarrowerIntegerFirstWalk.fss`, the row otherwise as it is (`explorations/fortress-gap-ledger.md:952`); it stays `NEGATIVE-VERIFIED`. (b) `record.py set` of F-421 (`explorations/coordinator/FACTS.md:479`): the new test joins its "Tests:", and "the calls over two types were run once, compiled against the one library and under walk" says that the test holds the refusal under walk and that the compiled refusal was run once. (c) `explorations/coordinator/PLAN.md:88`, the clause on `DIVIDES`, `DIVREM` and `DIVMOD`: "its test first, in `tests/DivRemDivModWalk.fss`" becomes "its expected failure `tests/XXXDivRemNarrowerIntegerFirstWalk.fss`, promoted by the repair". (d) `explorations/compile-ladder/climb-batch-43/RECORD.md`: after "The review's corrections", a short section on the gate's red line, this ruling and the new test; and in its line for the coordinator on rung B of `CLIMB-BATCH-44-notes.md` (`:193`), that rung B's step 1 has its program, this test, which its step 2 promotes. Then `ledger.py landing-check a45ec22dede17b4e365a38f7948c479ab2399a53` prints no finding.
5. **What you return.** `pathsChanged` as `git diff --name-only` prints it. In `testRuns`, the new file, suite `system`, 1 case, 'pass' for its expected failure. In `failingAnswered`, the gate's one failing line copied whole, answered by the new file: that file's run is the test that the count lacked. Left unanswered, the line sends the whole gate round again, since it names no file that you change (`climb-batch-workflow.js:1702-1710`). `stageRuns` is empty and `rowsOwed` too: R-1681 stays open.

What the gate after it shows: testSystem's shards sum to 1122, so no `COUNT DOWN` line. Step 7 tries the new file under both libraries and it is refused under both, a tried program that failed, which is not red.

## For the coordinator

Three questions of form; none goes to the curator, and none holds the landing.

- **judge-gate.1.** A batch that rightly deletes a test file turns its own gate red, even where its record foresaw it (`CLIMB-BATCH-43.md:92`). Two ways: `gate_compare` takes declared losses from the manifests, as step 7 takes its `LEAVES` and `checker_compare` its declared crash; or the planner's record names, beside each file that a rung deletes, the test that keeps its suite's count. The first says what is meant and costs an argument and a manifest field. The second is what climb batches 8 and 29b did.
- **judge-gate.2.** After this repair the script runs testSystem again, 7 min 25 s at this gate, and the whole of step 7 with it, about 52 minutes here (its log runs from 07:38 to 08:30), because it ties step 7 to testSystem (`climb-batch-workflow.js:1407-1410`, `:1739`). Step 7's 495 listed programs, their library and the compiler are unchanged by one new file of `tests/` that is not on the list, so only that file's own trial is new. A step 7 on the changed files alone would say the same in minutes.
- **judge-gate.3.** `CLIMB-BATCH-44-notes.md`, rung B: its steps 1 and 2 and "The test first" can name `tests/XXXDivRemNarrowerIntegerFirstWalk.fss`, to be promoted, in place of a program still to write.
