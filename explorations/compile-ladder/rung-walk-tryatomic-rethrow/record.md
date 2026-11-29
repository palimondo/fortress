# Rung T, rung-walk-tryatomic-rethrow: record lines

## Findings

- **Under walk, a `tryatomic` block that no `atomic` block encloses now passes an exit to an enclosing label and a Fortress exception out of it as they are, as an `atomic` block does.** Conditions: walk, at one thread and at four; the block not inside a transaction (inside one, `forTryAtomicExpr` evaluates the body as plain code, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:211-214`, row 952, unchanged). Evidence: `forTryAtomicExpr` now rethrows a `RuntimeException` unwrapped before its `catch (Exception e)` arm (`Evaluator.java:229-231`), as `forAtomicExpr` does (`Evaluator.java:196-198`); `LabelException` and `FortressError` are `RuntimeException`s through `FortressException` (`exceptions/FortressException.java:25`). The `AbortedException` arm (`Evaluator.java:224-228`), which raises `TryAtomicFailure`, stays first. Tests `ProjectFortress/tests/ExitOutOfTryAtomicWalk.fss` (the exit reaches `label done`, `t` is 3) and `ProjectFortress/tests/ThrowOutOfTryAtomicWalk.fss` (the `catch` takes `Boom`, `t` reverts to 0), promoted from their `XXX` names: on the base, `harness-one.sh` printed 'java.lang.RuntimeException: java.lang.RuntimeException: FortressException: Boom', '... ExitOutOfTryAtomicWalk.fss:10:7-15: exit from nonexistent label block done', 'Tests run: 2,  Failures: 2,  Errors: 0'; after, 'OK (4 tests)' at `FORTRESS_THREADS=4` (with `ExitOutOfAtomicWalk.fss` and `tryatomicTest.fss`), and each direct run at `FORTRESS_THREADS=1` exited 0 with no output. What it means: a program may exit or throw out of a `tryatomic` under walk; the commit on an exit is `FortressTaskRunner.doItOnce`'s (F-401), which `tryatomic` already called.
- `ant testSystem` on the fix (commit 754d937430): four shards 'Tests run: 224', '224', '228', '232', each 'Failures: 0, Errors: 0'; 'BUILD SUCCESSFUL', 'Total time: 8 minutes 39 seconds'.
- The gate's atomic runs (`gate.md`, "The atomic runs") after the library order on the fix's build: 24 programs, 3 runs each at four threads, 72 of 72 'PASS'. The change is not on the compiled path (`tryatomic` does not compile, row 353), so these runs check only that nothing shared moved.

## FACTS

- Rewrite F-401's sentence "Under walk an exit or an exception out of a `tryatomic` block that no `atomic` block encloses is wrapped in a `RuntimeException` and reaches neither its label nor a `catch` (rows 1110 and 1111)." to: "Under walk a `tryatomic` block that no `atomic` block encloses runs the same `doItOnce`, and passes an exit and a Fortress exception out as they are, so the exit reaches its label with the writes kept and a `catch` around it takes the exception with the writes discarded (`interpreter/evaluator/Evaluator.java:229-231`)." Add to its tests: `tests/ExitOutOfTryAtomicWalk.fss`, `tests/ThrowOutOfTryAtomicWalk.fss`. Detail: `compile-ladder/rung-walk-tryatomic-rethrow/REPORT.md`, "What changed and why" and "The tests: failing on the base, passing after".

## Ledger

- Close row 1110: `ledger.py close 1110 --commit 754d937430 --test ProjectFortress/tests/ExitOutOfTryAtomicWalk.fss` (the hash as it lands on main).
- Close row 1111: `ledger.py close 1111 --commit 754d937430 --test ProjectFortress/tests/ThrowOutOfTryAtomicWalk.fss`.
- No new row (no NEW-T-n), and no note: the rung measured no other defect. Row 952 (a `tryatomic` inside `atomic`) is unchanged, since the branch it names is not touched. No row line is given, so none was linted.

## Handover

Rung T landed walk's `tryatomic` rethrow: an exit and a Fortress exception leave a `tryatomic` that no `atomic` encloses as they are (`Evaluator.java:229-231`); rows 1110 and 1111 close by `tests/ExitOutOfTryAtomicWalk.fss` and `tests/ThrowOutOfTryAtomicWalk.fss`; testSystem 908 of 908, the atomic runs 72 of 72.

## Revival change

**The change.** The team's walk wrapped every exception other than `AbortedException` that left a `tryatomic` block outside a transaction in a Java `RuntimeException` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:229-230` on the base), so an `exit` out of it never reached its label ('exit from nonexistent label block done') and a Fortress exception out of it never reached a `catch` ('java.lang.RuntimeException: java.lang.RuntimeException: FortressException: Boom'). The tree now passes both out as they are, as walk's `atomic` block does: `tests/ExitOutOfTryAtomicWalk.fss` (the exit reaches its label, the block's write kept) and `tests/ThrowOutOfTryAtomicWalk.fss` (the `catch` takes the exception, the write discarded). The reason: the specification says a `tryatomic` "acts exactly like `atomic`" except that it may throw `TryAtomicFailure` (`Specification/basic/expressions/atomic.tex:45-48`), and that an `atomic` expression whose body completes abruptly "completes abruptly in the same way", an exit keeping the writes and an exception discarding them (`atomic.tex:59-66`).

**Provenance.** Ledger rows 1110 and 1111; the fork T1, "Walk's `tryatomic` lets an exit and a Fortress exception leave it as they are, as `atomic` does", default taken; climb batch 36b, rung T.
