<!-- The repair of climb batch 43, run 1, on the merged tree: the expected failure that R-1681 owes, written and seen green as it stands and red without the defect, which puts testSystem's count back at 1122; the record that names it, and one deviation from the ruling's wording. -->

# Climb batch 43, run 1: the repair of the gate on the merged tree

- role: the repair on the merged tree, carrying out `JUDGE-gate.md` (committed in `00c55e580f`)
- first launch of this role: the log held no commit after `00c55e580f`, the tree had no uncommitted edit, this file did not exist, and no build, test or Java process ran
- head before: `00c55e580f`; the code head that the gate built and measured: `084ebfb544`
- one commit, this file's: the test and the record. No Java, Scala, grammar or library file changes, so no build ran

## What was done, by the ruling's steps

1. **The test**, `ProjectFortress/tests/XXXDivRemNarrowerIntegerFirstWalk.fss`, as the ruling gives it, line for line. Its values are those of `Specification/basic/operators/opr-overview.tex:129-141`: -45 by 7 truncates to -6 with the remainder -3, and floors to -7 with the remainder 4. It has no `.test` file.
2. **Seen to work, twice, then once more**, by `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h-repair-gate ProjectFortress/tests/XXXDivRemNarrowerIntegerFirstWalk.fss`, on the gate's build:
   - As it is, at 2026-12-23T08:38:50Z:

            Expected failure: walk refuses 'i DIVREM n' at line 8, 'Failed to find any matching overload'; the harness reports it green, as an expected failure, OK (1 test)
            com.sun.fortress.exceptions.ProgramError: ... XXXDivRemNarrowerIntegerFirstWalk.fss:8:14:
             OK Saw expected exception
            OK (1 test)

     Line 8, column 14 is `i DIVREM n`. The whole message, by `cd ProjectFortress && timeout -k 5 120 ../bin/fortress tests/XXXDivRemNarrowerIntegerFirstWalk.fss`, which exits 1:

            Failed to find any matching overload, args = (-45: ZZ32,7: ZZ64), overload = {
                Integral[\I extends Integral[\I\]\](uninstantiated)[\I extends Integral[\I\]\].DIVREM(self:(Integral[\I\] & {I}),b:I):(I, I) ... FortressLibrary.fss:800:5-57

     That is R-1681's refusal, at the body that the row names.
   - With `i` and `five` declared `ZZ64` for one run, at 2026-12-23T08:39:26Z, which shows that every asserted value is right:

            Expected failure: with i and five at ZZ64 every assertion holds, so the program prints PASS and the harness reports the XXX test red, FAILURES!!!
            PASS
             Missing expected failure
            Tests run: 1,  Failures: 1,  Errors: 0

   - Restored, compared byte for byte, and run as it is again at 2026-12-23T08:39:31Z: ' OK Saw expected exception', 'OK (1 test)'.
3. **No other file that the gate reads changed.** `ProjectFortress/tests/` holds 1,121 `.fss` files and one `.sh` file, so `testSystem` runs 1122 tests, the count of the last landing. The checker count and the distance stage did not run: neither reads that folder.
4. **The record.**
   - R-1681's reproducer names the test (`ledger.py rewrite 1681`); the row stays `NEGATIVE-VERIFIED`, its other cells as they were.
   - F-421's tests name it (`record.py set`): the test holds the refusal under walk, and the compiled refusal was run once.
   - `PLAN.md`, phase 4, the library's line: `tests/XXXDivRemNarrowerIntegerFirstWalk.fss` is the expected failure that the repair of `DIVIDES`, `DIVREM` and `DIVMOD` promotes.
   - `RECORD.md`: the section "The gate's red line, and its repair", the sentence on rung B's step 1, and the three questions of form.
   - `ledger.py landing-check a45ec22dede17b4e365a38f7948c479ab2399a53` prints 'no finding'; `record.py check` gives 0 failures.

## Deviations from the ruling, each with its source

- **The harness's output does not hold 'Failed to find any matching overload'**, as step 2 of the ruling expects. For an expected exception the harness prints the first line of its text only, which ends at the source position (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:363-367`). The message is quoted above from a direct run of the same file.
- **F-421 keeps one thing more than the ruling words.** The replaced sentence also covered the calls that answer, `n DIVREM i` and `100 DIVREM n`. The test asserts neither, so the entry still says that they were run once, on both paths.

## What the test does not show alone

Walk stops at the first refused call, so today's run shows `DIVREM`'s refusal. Those of `DIVMOD` and `DIVIDES` were run by the review (`RECORD.md`, "The review's corrections"). The test stays an expected failure until all three answer, so a repair that reaches only one or two of them leaves it green under its `XXX` name.

## Rows owed

None. The commit fixes no row: R-1681 stays open, with its expected failure in place.

## Points to report

None reached. No line of a test changed, and no step was taken that acts against a decision on record.

## Items left open

The three of the ruling are questions of form, listed in `RECORD.md`, "Left for the coordinator": judge-gate.1, judge-gate.2 and judge-gate.3. None goes to the curator. For FACTS: none beyond F-421's rewrite.
