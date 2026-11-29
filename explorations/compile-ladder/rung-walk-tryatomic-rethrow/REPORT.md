# Rung T, rung-walk-tryatomic-rethrow: walk's tryatomic passes an exit and an exception through unwrapped

- problem: rows 1110 and 1111, `tests/XXXExitOutOfTryAtomicWalk.fss` and `tests/XXXThrowOutOfTryAtomicWalk.fss` failing on the base with the wrapped exception (`explorations/compile-ladder/plan-36/probes/fixes-36.md:15-16`)
- spec: `Specification/basic/expressions/atomic.tex:45-48` (`tryatomic` acts exactly like `atomic`) and `atomic.tex:59-66` (an abrupt completion of the body is the block's)
- precedent: `forAtomicExpr`'s `catch (RuntimeException re) { throw re; }`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:196-198`
- deviation: none
- historical: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:229-231`

One launch worked this rung: the worktree did not exist when it started.

## What changed and why

`Evaluator.forTryAtomicExpr` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:205-236`) runs the body through `FortressTaskRunner.doItOnce` when no transaction encloses it. On the base it caught an `AbortedException` and raised `TryAtomicFailure`, and wrapped every other exception in `new RuntimeException(e)`. An `exit` is a `LabelException` and a Fortress exception a `FortressError`, both `RuntimeException`s through `FortressException` (`ProjectFortress/src/com/sun/fortress/exceptions/FortressException.java:25`, `LabelException.java:17`, `FortressError.java:18`). Wrapped, the label's handler and the `catch` clause saw neither. `doItOnce` already commits on an exit and rethrows a `FortressError` (`interpreter/evaluator/tasks/FortressTaskRunner.java:133-144`, F-401), so the wrap alone stood in the way, as rows 1110 and 1111 read.

The edit adds one arm after the `AbortedException` arm and before `catch (Exception e)`:

    catch (RuntimeException re) {
        throw re;
    }

(`Evaluator.java:229-231`). `AbortedException` is a `RuntimeException` too (`exceptions/transactions/AbortedException.java:18`), and its arm stays first, so `TryAtomicFailure` is raised as before. A checked exception still gets the wrap, as in `forAtomicExpr`. The branch inside a transaction (`Evaluator.java:211-214`, row 952) is unchanged.

## The tests: failing on the base, passing after

The two `XXX` tests were promoted with `git mv` to `ProjectFortress/tests/ExitOutOfTryAtomicWalk.fss` and `ProjectFortress/tests/ThrowOutOfTryAtomicWalk.fss`, their `component` lines renamed, their bodies and comment lines unchanged. The failing run, before the edit, on the seeded base build (2026-11-29T18:55:25Z; the build of the edit started after it, at about 18:56):

    echo "Expected failure: both tests red on the base's code (Tests run: 2, Failures: 2): ExitOutOfTryAtomicWalk dies with 'java.lang.RuntimeException: ... exit from nonexistent label block done', ThrowOutOfTryAtomicWalk with 'java.lang.RuntimeException: java.lang.RuntimeException: FortressException: Boom'"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-walk-tryatomic-rethrow/h1 ProjectFortress/tests/ExitOutOfTryAtomicWalk.fss ProjectFortress/tests/ThrowOutOfTryAtomicWalk.fss

printed:

    # harness-one 2026-11-29T18:55:25Z; tree 557de08c7d; nproc=4; load 1.80 2.29 4.57; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=4; cache empty
    java.lang.RuntimeException: java.lang.RuntimeException: FortressException: Boom
    java.lang.RuntimeException: java.lang.RuntimeException: tmp/rung-walk-tryatomic-rethrow/h1/tests/ExitOutOfTryAtomicWalk.fss:10:7-15: exit from nonexistent label block done
    FAILURES!!!
    Tests run: 2,  Failures: 2,  Errors: 0

After `ant compileAll` of the edit ('BUILD SUCCESSFUL', 'Total time: 1 minute 3 seconds'), at four threads through the harness, with the two neighbours `ExitOutOfAtomicWalk.fss` and `tryatomicTest.fss`:

    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-walk-tryatomic-rethrow/h2 ProjectFortress/tests/ExitOutOfTryAtomicWalk.fss ProjectFortress/tests/ThrowOutOfTryAtomicWalk.fss ProjectFortress/tests/ExitOutOfAtomicWalk.fss ProjectFortress/tests/tryatomicTest.fss

    . interpret tmp/rung-walk-tryatomic-rethrow/h2/tests/ExitOutOfTryAtomicWalk
     OK (time = 733ms)
    . interpret tmp/rung-walk-tryatomic-rethrow/h2/tests/ThrowOutOfTryAtomicWalk
     OK (time = 710ms)
    OK (4 tests)

(the header reads 'tree 557de08c7d' because the edit was not yet committed; the build was the edit's). At one thread, by direct runs from `ProjectFortress/`: `FORTRESS_THREADS=1 ../bin/fortress tests/ExitOutOfTryAtomicWalk.fss` and the same for `ThrowOutOfTryAtomicWalk.fss`, each 'rc=0' with no output. That was the last run of the two tests, and no code changed after it. The fix and the tests are commit 754d937430.

## The whole suite and the atomic runs

`ant testSystem` on 754d937430, once:

    [junit] Tests run: 224, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 468.283 sec
    [junit] Tests run: 224, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 470.032 sec
    [junit] Tests run: 232, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 485.394 sec
    [junit] Tests run: 228, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 512.505 sec
    BUILD SUCCESSFUL
    Total time: 8 minutes 39 seconds

908 tests, none failed. The build had emptied the caches, so the library order ran first (five compiles, each 'rc=0', five jars), then the gate's atomic runs as `gate.md`, "The atomic runs", gives them, from `ProjectFortress/`: 72 lines '# atomic <program> run<i> threads=4 PASS', 24 programs times 3, and no other line (last: '# atomic nestedTransactions2 run3 threads=4 PASS'). The change is not on the compiled path, which cannot compile `tryatomic` (row 353), so these only show nothing shared moved.

## Where the fix belongs and the precedent search

The node is walk's own: `TryAtomicExpr` is evaluated in `Evaluator.forTryAtomicExpr` (`interpreter.md`, "Where a fix of walk belongs"; the compiled path refuses it, row 353). The precedent is in the same file: `forAtomicExpr` has the same `doIt` call and the `catch (RuntimeException re) { throw re; }` arm (`Evaluator.java:196-198`). Of the two transaction sites in the file (`grep -n "doIt(\|doItOnce(" Evaluator.java`: `:189` and `:216`), the atomic one already rethrows and the tryatomic one was the only site that wrapped; no other caller of `doItOnce` or `doIt` is under `interpreter/`.

Ways the code offers:
1. Rethrow every `RuntimeException` as it is, after the `AbortedException` arm (taken): the atomic block's own form, so the two blocks treat an abrupt end alike, which atomic.tex asks.
2. Catch only `FortressException` (exits and Fortress exceptions) and rethrow it; wrap the rest. Not taken: it departs from the atomic block's form for no case the specification names, and an `OrphanedException` or a Java error would be fatal either way.
3. Change `doItOnce` to unwrap or to convert. Not taken: `doItOnce` already passes both through (`FortressTaskRunner.java:133-144`), and `forAtomicExpr` uses it too.

## What the specification settles

`atomic.tex:45-48`: a `tryatomic` "acts exactly like `atomic`" except that it may throw `TryAtomicFailure` and discard its body's effects. `atomic.tex:59-66`: a body that completes abruptly makes the block complete abruptly in the same way; an exit keeps the block's writes, an uncaught exception discards them. `Specification/advanced/parallelism-locality/transactions.tex:34-39` defines `atomic` from `tryatomic` with a `catch` of `TryAtomicFailure` only, so other exceptions leave it. The tests assert these answers.

## Old against new

The only programs run on both codes are the two tests: on the base's code (the seeded build before the edit) and on the edit, as quoted above. No other program was run against the old code; the briefing's probe of the base (`fixes-36.md:15-16`) is the before, and matches the failing run.

## Stages

Neither the count nor the distance ran. Every path the rung adds or changes (`git diff --name-only 557de08c7d8ad1545b3a89a4169417c55df74e22`) is under `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/`, `ProjectFortress/tests/` or `explorations/`:

    ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java
    ProjectFortress/tests/ExitOutOfTryAtomicWalk.fss   (from XXXExitOutOfTryAtomicWalk.fss)
    ProjectFortress/tests/ThrowOutOfTryAtomicWalk.fss  (from XXXThrowOutOfTryAtomicWalk.fss)
    explorations/compile-ladder/rung-walk-tryatomic-rethrow/REPORT.md
    explorations/compile-ladder/rung-walk-tryatomic-rethrow/record.md

The interpreter's suite on the compiled path (step 10) was not run: the change is not on that path. The demos and the microGPT checks were not run, as the brief has it.

## Sentences of the specification made false

None. `grep -rn '~1110\|~1111' Specification --include=*.tex` printed nothing (exit 1). `grep -rn tryatomic Specification --include=*.tex` finds `atomic.tex:45-48` and `transactions.tex:34-39`, which the change now follows, and grammar lines; no Appendix I effect or note on walk names `tryatomic`.

## Points to report

- The fix as made, by file and member: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:229-231`, `Evaluator.forTryAtomicExpr`, one arm `catch (RuntimeException re) { throw re; }`.
- The two expected failures promoted, each failing on the base and passing after, at one thread and at four: `tests/ExitOutOfTryAtomicWalk.fss` and `tests/ThrowOutOfTryAtomicWalk.fss`; failing 'Tests run: 2,  Failures: 2' on the base, 'OK (4 tests)' at four threads after, 'rc=0' at one thread after.
- Walk's suite: no test failed after the change (908 of 908, 'BUILD SUCCESSFUL').
- The files edited, for STAGE_BLIND: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java` and the two tests; no file beyond those named.
- Reserved points: no model line changed; no atomic run failed (72 of 72 PASS).

## Decisions

- The mechanism: way 1 above, the atomic block's rethrow of a `RuntimeException`, over a catch of `FortressException` alone and over a change of `doItOnce`. Evidence: `Evaluator.java:196-198`, `FortressTaskRunner.java:133-144`; fork T1's default.
- The promoted names: `ExitOutOfTryAtomicWalk` and `ThrowOutOfTryAtomicWalk`, the `XXX` names without the prefix, by topic, as the sibling `ExitOutOfAtomicWalk.fss` is named. Way not taken: new names; the bodies already assert the specification's answers.
- The test comment lines kept as the team of the revival wrote them, each one line naming what it checks and the specification's section.

## Defects and their homes

- Row 1110, the exit wrapped: home 1, repaired; `tests/ExitOutOfTryAtomicWalk.fss` asserts it. Closes.
- Row 1111, the exception wrapped: home 1, repaired; `tests/ThrowOutOfTryAtomicWalk.fss` asserts it, the writes discarded included. Closes.
- No other defect was measured. Not measured: whether a late exit (row 1041) out of a `tryatomic` now also commits, as it does out of `atomic`; by reading it does, since both run `doItOnce`.

## For FACTS

F-401's sentence on `tryatomic` becomes false; `record.md` gives its new text.

## Questions for the curator

None.
