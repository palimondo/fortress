# Skeptic: rung Y, rung-one-library-run-time-names (climb batch 36b)

Head judged: b5008c3f38 (the worker's). Head after: the commit of this file. One launch of the skeptic worked the rung. The worker's REPORT.md and record.md were on the branch already, so the journal step wrote nothing.

## What I checked

1. Stages. The rung's section says "The stages. None."; no count or distance stage ran. `git diff --name-only 557de08c7d...b5008c3f38` lists `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/Utility.java` and four files under `ProjectFortress/src-one/`, outside the folders that need no stage; the section, not that list, settles it: the edit changes no checker, no code generator and no library text.
2. Test first, in the worker's transcript. The "Expected failure:" line is echoed in the command that first ran the tests (call txMnfA, 18:03:45), before the harness; that run ended at 18:08 ('Tests run: 22,  Failures: 4'), before the first code edit (18:08:57, FValue.java by python). `HelperRaiseSingletonCompiled` was written after the Utility edit and seen red on the old code through old-fortress.sh junit (18:21:35, its line echoed first), as the brief allows. The last pass on the worker's code (18:15:59, after the last edit at 18:15:51, `ant compileAll` first) printed 'OK (24 tests)'; the prelude's compiled exception tests 'OK (9 tests)'; `ant testOneLibrary` 52 of 52 after the commit. As recordedFailure and recordedPass quote.
3. The diff, line by line. Utility's `singletonException` reads the field `ONLY` only where it is static, of the class's own type and declared there (`CodeGen.java:5184-5196`, `NamingCzar.java:131`), else the constructor: right, and both raises without a message use it. FValue's `asString` at the one library's String, with the stub interface beside the other stubs: right, and smaller than the ways the report lists. FValue.toString's `asFlatString` where `asString` is the value itself: right for a CatString. FException: wrong, below.
4. Precedent. The first set's FValue types `asString` at its library's String (`src/.../FValue.java:21`); the stub follows `src-one/fortress/FortressLibrary.java`'s own stubs; the singleton follows the code generator's field. My fix follows `FortressExecutable.initializeInRootTask` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/FortressExecutable.java:113-141`) for running library code from outside the pool.
5. The tests: each exercises its row; one comment line each; no specification line numbers in messages.
6. My programs, under tmp/rung-one-library-run-time-names/skeptic/, compiled under `FORTRESS_LIBRARY=one` with the rung's build (private caches `new-one`) and with the base build (old-fortress.sh, private caches `old-one`), and under walk on both:
   - `SkGenAsStr` (generic `u.asString` at bounds ZZ64, RR64, Boolean, Char, NN32, String): new compiled '<3000000000>', '<2.5>', '<true>', '<q>', '<7>', '<abcd>', 'DONE', as walk; old compiled 'Caused by: java.lang.NoSuchMethodError: 'fortress.FortressLibrary$String com.sun.fortress.compiler.runtimeValues.FZZ64.asString()''. The fix reaches every sibling payload class.
   - `SkUserEx` (a program's exception with its own asString, caught and uncaught): new 'FortressException: class SkUserEx$Bare with string Bare exception'; old '... with string Bogus value from FValue.asString()'.
   - `SkTopLevelFail` (a fail in a top-level variable's initializer) and `SkParFail` (a fail inside a parallel `for`, at FORTRESS_THREADS=1 and 4): new 'with string FAIL: top 3', 'with string FAIL: par 5' at both thread counts; old the placeholder.
   - `SkLoopRaise` (200000 throws and catches of an exception with a concatenating asString): new 'time 1.747s', old 'time 1.830s' on the worker's code; 'time 1.481s' after my fix.
   - `SkAsStrRaises` (a throw of an exception whose asString fails, caught): see the finding.
   - `SkUncaughtOdd` (the same exception, uncaught): see the fix.
7. Homes. Rows 1101, 1102 and 1103: home 1 the promoted and new tests the report names. The defect below: home 1 `one_library_tests/OneLibraryThrowRunsNoAsString.test` and `OneLibraryUncaughtAsStringFails.test`; it never landed on main, so it has no row.
8. Ledger and siblings: `ledger.py find asString` gives rows 321, 363, 872 and 1140 near the rung, none repaired by it; row 1140 stays, as the section says. The other payload classes are covered (`SkGenAsStr`).
9. The report's provenance lines, opened: `objects.tex:213-217`, `CodeGen.java:5184-5196`, `NamingCzar.java:131`, `FortressLibrary.fsi:2590`, `FortressLibrary.fss:2039-2041`, `CompilerBuiltin.fss:673`, `Utility.java` at 5a68404fdf (2012-07-19, `getConstructor()` at :47), `compiler.md:50`, `:51`, `:153`: each says what is claimed. No sentence of the specification names the three rows.
10. Competing declarations: the new component names and `singletonException` occur nowhere else; `interface String` in the stub stands beside the prelude's in `src/fortress/CompilerBuiltin.java`, in another class.
11. Failure modes: row 1101 turns a NoSuchMethodError into the number's text; row 1102 turns a placeholder into the exception's text; my fix reports an asString that raises at the report as '(its asString threw ...)', and the run still exits non-zero.

## Finding, and its fix (settled)

**Finding.** The worker's second-set `FException` took the report's text in its constructor (`src-one/.../FException.java:28-47` at b5008c3f38), so every compiled throw ran the exception's `asString`. A throw of an exception whose `asString` fails then raises that failure in place of the exception, and the program's `catch` of the thrown exception does not take it:

    NOWALK=1 ./diff.sh SkAsStrRaises   (tmp/rung-one-library-run-time-names/skeptic/out-SkAsStrRaises.txt)
    == NEW compiled one (SkAsStrRaises, threads 1)
    REACHED
    FAIL: asString of Odd
    FortressException: class fortress.FortressLibrary$FailCalled with string FAIL: asString of Odd
    == OLD compiled one (SkAsStrRaises)
    REACHED
    CAUGHT
    AFTER

Walk prints REACHED, true, AFTER for the same program. It is settled by `Specification/basic/expressions/throw.tex`, "Throw Expressions": "A throw expression evaluates its subexpression to an exception value and throws the exception value". The worker's decision 2 argues for where the text is taken (in the constructor, in the program's task), against the ClassCastException that its `toString` form met outside the pool; it argues for no behaviour of a throw.

**Ways.** (a) The worker's form with the `asString` guarded by a catch: the throw is caught, but the `asString` still runs at every throw and its print shows. (b) The text taken at the report: on a task thread directly, off the pool in a root task on a pool of one thread of its own, as `FortressExecutable.initializeInRootTask` runs a program's class initializers (taken). (c) The report run in a task by `MainWrapper`, or the text forced where the root task ends: the code generator writes that task's `compute`, outside the section's files.

**Test, red on the worker's head.** `one_library_tests/OneLibraryThrowRunsNoAsString.test`, its "Expected failure:" line echoed first:

    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skhead ProjectFortress/one_library_tests OneLibraryThrowRunsNoAsString.test   (2026-11-29T19:21:29Z, b5008c3f38's build)
    . run ProjectFortress/one_library_tests/OneLibraryThrowRunsNoAsString (2551ms) REACHED
    FAIL: the asString of Odd ran
    FortressException: class fortress.FortressLibrary$FailCalled with string FAIL: the asString of Odd ran
    Tests run: 2,  Failures: 1,  Errors: 0

**A second defect, of my first form, before it was committed.** Way (b) alone hung an uncaught exception whose `asString` prints: `Throwable.printStackTrace` holds `System.err`'s lock while it calls `toString`, and the root task's `errorPrintln` waits for it (jstack: '"main" ... at com.sun.fortress.compiler.runtimeValues.FException.errorString(FException.java:51) - locked ... at java.lang.Throwable.printStackTrace(Throwable.java:697) - locked <0x00000000a57eefe0> (a java.io.PrintStream)'; '"ForkJoinPool-4-worker-1" ... BLOCKED ... - waiting to lock <0x00000000a57eefe0> (a java.io.PrintStream)'). `FException` now takes its text in `printStackTrace` before the stream is locked. Its test, `one_library_tests/OneLibraryUncaughtAsStringFails.test`, red on the worker's head (rebuilt at 19:42 with the head's FException; the first run, without `OneLibraryComponents.test`, met an emptied caches-one, 'NoClassDefFoundError: fortress/FortressLibrary$UncheckedException', and the next command named the cause):

    FORTRESS_LIBRARY=one ONE_JVM=1 ... junit.sh skhead3 ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryUncaughtAsStringFails.test   (2026-11-29T19:43:28Z)
    . run ProjectFortress/one_library_tests/OneLibraryUncaughtAsStringFails (1096ms) REACHED
    FAIL: the asString of Odd ran
    FortressException: class fortress.FortressLibrary$FailCalled with string FAIL: the asString of Odd ran
    Tests run: 16,  Failures: 1,  Errors: 0

**Passing, on the fix (546aa43fb2's code, `ant compileAll` first).**

    FORTRESS_LIBRARY=one ONE_JVM=1 ... junit.sh skfix2 ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryGenericAsString.test OneLibraryHelperRaiseSingleton.test OneLibraryRunGenericAsString.test OneLibraryRunHelperRaiseSingleton.test OneLibraryUncaughtRaise.test OneLibraryUncaughtLongFail.test OneLibraryCatchHelperRaises.test OneLibraryThrowRunsNoAsString.test OneLibraryUncaughtAsStringFails.test
    OK (28 tests)
    ant testOneLibrary
    [junit] Tests run: 56, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 294.731 sec
    BUILD SUCCESSFUL

My programs on the fix: `SkAsStrRaises` 'REACHED', 'CAUGHT', 'AFTER'; `SkUserEx`, `SkTopLevelFail` and `SkParFail` (threads 4) report as before the fix, the exception's own text. The fix changes only the second set's `FException`, so the prelude's runs and walk are untouched; the whole suite it reaches is the onelibrary track, run above.

Commits: 546aa43fb2 (the fix and its two tests), 2a2a2c2d2c (record.md: finding 2, the FACTS entry, the row-1102 note and finding 4 name the text taken at the report, the new tests, and testOneLibrary on the final code).

## Where I differ from REPORT.md

REPORT.md, "What changed and why", item 2, its "Deviation" line and decision 2 describe the worker's constructor form, which my fix replaced: the text is now taken at the report, never at the throw. Its testOneLibrary count, 52, is the worker's code; on the final code it is 56. The rest of the report stands.

## Points to report

- Each fix as made: the worker's, as REPORT.md lists them; mine, the second set's `FException`: its constructor, `errorString`, `errorText`, `toString` and the two `printStackTrace` (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FException.java`), a file beyond those the section names, as the worker's edit of it already was.
- The two tests of my fix in `one_library_tests/`, a folder that the section's list of files covers as "your tests".

## Verdict

Approved, with my fix, which the specification settles.
