# Skeptic: rung T, rung-walk-tryatomic-rethrow

Head judged: 1488d9ab81 (the worker's last commit). One launch of the skeptic worked this rung. The branch already carried REPORT.md and record.md, so the journal step wrote nothing.

## What I checked

1. **Stages.** None ran. `git diff --name-only 557de08c7d8ad1545b3a89a4169417c55df74e22...HEAD` lists `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java`, the two tests under `ProjectFortress/tests/`, and the rung's REPORT.md and record.md: no path outside the stage-blind set. The checker's Scala is not touched.
2. **Test first**, in the worker's transcript. `git mv` of the two `XXX` tests at 18:55:15; the first run of the promoted tests, call `zSXD7e` at 18:55:25, echoes its "Expected failure:" line before `harness-one.sh`, on 'tree 557de08c7d', and prints 'java.lang.RuntimeException: java.lang.RuntimeException: FortressException: Boom', '... ExitOutOfTryAtomicWalk.fss:10:7-15: exit from nonexistent label block done', 'Tests run: 2,  Failures: 2,  Errors: 0', the lines recordedFailure quotes and the failure the line states. The edit followed (18:55:48, 18:55:53), then `ant compileAll` (started 18:55:59, 'BUILD SUCCESSFUL', 'EXIT=0'). The last run, call `FX9nn7` at 18:57:13, after the last change of code, printed 'OK (4 tests)' at 'FORTRESS_THREADS=4' and rc=0 for both direct runs at one thread. Holds.
3. **The diff.** One arm, `catch (RuntimeException re) { throw re; }` (`Evaluator.java:229-231`), after the `AbortedException` arm, which stays first (`AbortedException extends java.lang.RuntimeException`, `exceptions/transactions/AbortedException.java:18`), so `TryAtomicFailure` is still raised. It is the form of `forAtomicExpr` (`Evaluator.java:196-198`) and fork T1's rule exactly, neither narrower nor broader. Nothing smaller fits: no trim.
4. **Precedent and place.** `forAtomicExpr` in the same file is the precedent; `FortressTaskRunner.doItOnce` (`interpreter/evaluator/tasks/FortressTaskRunner.java:122-148`) already commits on a `LabelException` and rethrows a `FortressError`, so the wrap was the whole defect. No other site of the wrap around a transaction in `Evaluator.java`; the compiled path cannot compile `tryatomic` (row 353).
5. **The tests.** Each holds one comment line naming `atomic.tex, section "Atomic Expressions"`, no line; named by topic beside `ExitOutOfAtomicWalk.fss`. Their assertions (the exit keeps `t = 3`; the catch takes `Boom` and `t` reverts to 0) are what `Specification/basic/expressions/atomic.tex:45-48` and `:59-66` say. No checker judgement is asserted (tryatomic does not compile), so no typecheck was run.
6. **The differential** (my programs under `tmp/rung-walk-tryatomic-rethrow/skeptic/`; new code with the rung's `bin/fortress`, old with `old-fortress.sh` on the base build; each at `FORTRESS_THREADS=1` and `=4`, the same output at both):
   - `SkTaExitValue` (an exit with a value and a field write; an exception with a field, thrown through a call, a field write and a variable write discarded; a `tryatomic` inside a `tryatomic`; a catch by `Exception`; a normal end). New: 'pick=42 c.v=7', 'got=11 t=0 c.v=7', 'nested=1 t=8', 'g2=1', 'x=21 t=20', rc=0. Old: 'java.lang.RuntimeException: java.lang.RuntimeException: .../SkTaExitValue.fss:14:7-24: exit from nonexistent label block found', rc=1. The new answers are atomic.tex's.
   - `SkTaParallel` (a parallel `for` of 8 whose even iterations throw out of a `tryatomic`; an exit from a parallel loop body out of a `tryatomic`). New: 'count=4 caught=4', 'r=5', rc=0. Old: 'java.lang.RuntimeException: java.lang.RuntimeException: FortressException: Boom', rc=1.
   - `SkTaLateExit` (row 1041's late exit, called inside a `tryatomic`, in a `try` with `catch e Exception =>`). New: 'caught exception', 't=4'. Old: '... exit from nonexistent label block gone', rc=1. Its `atomic` form `SkAtLateExit` prints 'caught exception', 't=4' on both codes, so `tryatomic` now acts as `atomic` here too.
   - Compiled path: `fortress compile SkTaExitValue.fss` on both codes: 'Can't compile TryAtomicExpr at .../SkTaExitValue.fss:12.5' (row 353), unchanged.
7. **Homes.** Rows 1110 and 1111: home 1, repaired, each asserted by its promoted test. The late exit is row 1041's, a known row; its walk claim now covers `tryatomic` too (below).
8. **Ledger and siblings.** `ledger.py find tryatomic`: rows 352, 353, 952, 1110, 1111. Row 952 (a `tryatomic` inside `atomic`) is the branch at `Evaluator.java:211-214`, untouched. Row 353 is the compiled path, outside the section.
9. **The report.** The five provenance lines open to what they claim (`fixes-36.md:15-16`, `atomic.tex:45-48`, `Evaluator.java:196-198`, `:229-231`). `grep -rn '~1110\|~1111' Specification --include=*.tex` printed nothing (rc=1): no sentence made false. testSystem ran on 754d937430, whose code is the head's: shards 224, 224, 228, 232, 'Failures: 0, Errors: 0'. The atomic runs: 72 of 72 PASS. F-401's quoted sentence is in FACTS.md:300 word for word, and the new text is true by the tests and my programs.
10. **Competing declarations.** The rung adds no name but the two component names, which no other file under `ProjectFortress/` declares.
11. **Failure mode.** The rung turns two crashes, a wrapped `RuntimeException` that ended the run, into the specification's answers: the exit reaches its label, the exception its `catch`. One quiet value follows: a late exit (row 1041) out of a `tryatomic` is now kept and caught by a `catch` of `Exception` as a `LabelException`, as out of `atomic` (row 1040's walk behaviour); before, it ended the run. The specification is silent on a late exit (row 1041, "silent"); reported, not repaired.

## Fixes

- 90ed2c78e0, a correction: REPORT.md's "Not measured: whether a late exit (row 1041) out of a `tryatomic` now also commits" is now measured by `SkTaLateExit` above; record.md's Ledger section gains a note for row 1041 with the lines it rests on. The worker's account of its decisions is not edited.

No defect of the change; no fix contested. The report's tables are none: neither stage ran, as the path list shows.

## Verdict

Approved.
