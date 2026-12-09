# Rung T (`rung-walk-transactions`), climb batch 39c: walk's transactions

- problem: R-985 and R-952 (`explorations/fortress-gap-ledger.md:1151`, `:1146` at 229ff3c188) and item 635's walk half, fork T1 (`explorations/coordinator/CLIMB-BATCH-39.md:862`)
- spec: `Specification/basic/expressions/atomic.tex:45-48` (tryatomic acts exactly like atomic), `:59-70` (abrupt completion; any variable reverts), `:72-81` (nesting; implicit threads synchronize through nested atomic expressions); `Specification/advanced/parallelism-locality/transactions.tex:34-38`
- precedent: the compiled path's `Transaction.TXCommit` and `TXLeave` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Transaction.java:302`, `:314`) and `BaseTask.leaveTransaction` (`runtimeSystem/BaseTask.java:295`); the code generator's way 2 (`explorations/reviews/transaction-checks-ways-2026-11-17.md:161-175`), as rung D builds it (`CodeGen.mutableLocalUses`, branch `wip/rung-compiled-transaction-numerals`, 680dbcd2ae)
- deviation: walk hands a nested block's reads over by making the parent a visible reader of each cell (`interpreter/env/ReferenceCell.java:197`), where the compiled path copies its read set into the parent's and validates it, since walk's STM aborts readers eagerly; the uncaptured local's rule is read at run time, by the transaction of the declaration (`ReferenceCell.java:241-283`), where the code generator counts blocks statically; walk's "task" is an atomic block that may run beside another part of the scope (`interpreter/evaluator/UncapturedLocals.java:100-115`), where rung D asks the compiled parallelism analyzer; the pass reads each declaration when walk first binds it, not each component at load (`UncapturedLocals.java:30-39`)
- historical: `ProjectFortress/src/com/sun/fortress/interpreter/env/ReferenceCell.java`, `interpreter/evaluator/BaseEnv.java`, `interpreter/evaluator/Evaluator.java`, `interpreter/evaluator/tasks/BaseTask.java`, `interpreter/evaluator/transactions/Transaction.java`, `ProjectFortress/tests/nestedTransactions3.fss`

Two launches: no. This launch seeded the worktree, wrote the tests, and made the three commits.

## What changed and why

Three rows, one at a time, each with its test first and its own commit, on branch `wip/rung-walk-transactions` from 229ff3c188 (whose code is that of run 2's landing, 2f1b01c2d1, the base build's commit; `git diff --name-only 2f1b01c2d1 229ff3c188` lists no file outside `explorations/`, `.claude/` and `docs/`).

1. **R-985, a nested block's reads (ce4bde5462).** A read records the reading transaction, the nested one (`interpreter/env/ValueNode.java:66-68` at 229ff3c188), and a writer aborts only active readers (`ValueNode.java:98-99`), which a nested transaction that has ended is not; so the commits of other blocks between the nested read and the outer write were lost. Now a nested transaction records each cell it reads (`ReferenceCell.getValue`, `ReferenceCell.java:183`; `Transaction.recordRead`, `interpreter/evaluator/transactions/Transaction.java:148`). At its commit it first makes its parent a reader of each such cell, under the cell's lock and while it is still active (`Transaction.answerForReadsAtParent`, `Transaction.java:161`, called from `commit`, `:268`; `ReferenceCell.addReaderFor`, `ReferenceCell.java:197`): a writer outside both then aborts the parent until it ends, and a writer that came between the read and the hand-over has already aborted the child, whose commit then fails. A transaction that does not commit is ended in `BaseTask.giveUpTransaction` (`interpreter/evaluator/tasks/BaseTask.java:147`, `leaveTransaction` at `:164`): its writes are discarded at once, where the team's walk left it active until the next access of a cell it wrote aborted it (`FortressTaskRunner.java:142-147` at 229ff3c188); a nested one hands its reads to its parent as at a commit; and where a writer has already aborted it, the nested block starts again in place of the exception, which was thrown on a stale read. A first form of the fix, which handed the reads over only for a transaction still active at the exception, kept x but lost u in 2 of 6 runs at four threads (`FAIL: x = 1100 of 1100 ..., u = 892 of 1100 after a nested block that threw`, and `u = 284`): the nested block had been aborted between its read and its `throw`, and its exception still reached the outer block's `catch`. The compiled path's `TXLeave` aborts in the same case; walk now does too. A top-level transaction's exception passes out as it is, as on the compiled path: its reads all came before any abort, since an aborted transaction's next access throws.
2. **R-952, tryatomic inside atomic (5caaa7c437).** `Evaluator.forTryAtomicExpr` (`interpreter/evaluator/Evaluator.java:216-225` at 229ff3c188) evaluated the body as plain code of an open transaction, under the team's 'Why is this?  It seems inconsistent with the rest of our transaction story.' Now it always runs the body through `FortressTaskRunner.doItOnce`, a nested transaction inside an open one, as atomic does, once (`Evaluator.java:217-246`); a conflict aborts it and throws `TryAtomicFailure`. An abort of the enclosing transaction is not a failure of the tryatomic: it throws `AbortedException` naming the enclosing transaction, which starts the enclosing block again (`Evaluator.java:234`).
3. **The bookkeeping skipped, fork T1 (7307463f5f).** A pass (`interpreter/evaluator/UncapturedLocals.java`, new) reads a local declaration's scope once, when walk first binds the declaration, and keeps the names of its mutable locals that one thread alone reaches: no closure (`FnExpr`), local function (`FnDecl`), object expression (`AbstractObjectExpr`, and every local of a scope that holds a `_RewriteObjectExprRef`, whose hoisted body closes over the whole environment), `Spawn` or arm of a `do ... also do` block names them, and every atomic block (`atomic`, `tryatomic`, an atomic `do`) that names them stands where nothing of the scope runs beside it, outside every other atomic block: not in an argument, an operand, a tuple element or another part that walk may evaluate as a task (`UncapturedLocals.java:88-115`). `BaseEnv.putVariable` (`interpreter/evaluator/BaseEnv.java:600-628`) gives such a local a `ReferenceCell.Local` (`ReferenceCell.java:241-283`), which records the transaction current at the declaration: an access at that transaction, outside every atomic block of the scope or inside a block that encloses the declaration, reads or replaces the value in place, once the nested blocks that wrote it have been settled; an access at any other transaction, inside a block that does not enclose the declaration, takes the bookkeeping, so the local reverts. The assignment code (`BaseEnv.assignValue`, `LHSEvaluator`) is unchanged. A local that a task captures keeps the bookkeeping, as item 510 asks.

## The tests: failing on the base, passing after

All three failing runs went through the harness on the base's code, in one call that ended at 20:05:32 UTC, before the first build of an edit (20:08):

    echo "Expected failure: AtomicNestedReadsKeptWalk red on the base, its run printing 'FAIL: x = ... of 1100' (fewer than 1100 kept), FAILURES!!! counting it"
    echo "Expected failure: TryAtomicInsideAtomicWalk red on the base, its assert failing with c + failures below 400 (350 to 374, no TryAtomicFailure)"
    echo "Expected: LocalRevertsInAtomicWalk and nestedTransactions3 green on the base (guards)"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh <scratch> ProjectFortress/tests/AtomicNestedReadsKeptWalk.fss ProjectFortress/tests/TryAtomicInsideAtomicWalk.fss ProjectFortress/tests/LocalRevertsInAtomicWalk.fss ProjectFortress/tests/nestedTransactions3.fss

    FAIL: a ZZ32: 265 =/= a ZZ32: 400; each tryatomic inside atomic keeps its update or throws TryAtomicFailure
    FAIL: x = 131 of 1100 after a nested block that wrote nothing, u = 109 of 1100 after a nested block that threw
    FAILURES!!!
    Tests run: 4,  Failures: 2,  Errors: 0

The tryatomic test kept 265 of 400 where the row measured 350 to 374: the test's counters are locals that the loop's closure captures, where the row's were top-level variables; the failure is of the expected kind. At one thread all four tests passed on the base (direct runs, `FORTRESS_THREADS=1`).

Passing, each through the same harness after the row's fix (`harness-one.sh ... h-985`, `h-952`), and all on the final code, the last run after the last change of code (20:31:11 UTC, the 26 tests of `tests/` whose names hold atomic, transact, abort, tryatomic, nestedTrans or LocalReverts):

    echo "Expected: all 26 transaction tests of tests/ green on the final code, AtomicNestedReadsKeptWalk, TryAtomicInsideAtomicWalk, LocalRevertsInAtomicWalk and nestedTransactions3 among them"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh <scratch> <the 26 files: ls ProjectFortress/tests/ | grep -i -E 'atomic|transact|abort|tryatomic|nestedTrans|LocalReverts' | grep '\.fss$'>
    OK (26 tests)

The races, by count of runs (direct runs of `bin/fortress tests/X.fss`):

| test | code | four threads | one thread |
|---|---|---|---|
| `AtomicNestedReadsKeptWalk` | base | red, 1 of 1 through the harness | PASS |
| `AtomicNestedReadsKeptWalk` | R-985 (ce4bde5462) | PASS 28 of 28 | — |
| `AtomicNestedReadsKeptWalk` | final (7307463f5f) | PASS 10 of 10 | PASS 1 of 1 |
| `TryAtomicInsideAtomicWalk` | base | red, 1 of 1 (265 of 400) | passes |
| `TryAtomicInsideAtomicWalk`, as a probe printing its counts | R-952 (5caaa7c437) | c + failures = 400 in 12 of 12, failures 1 to 29 | c = 400, failures = 0, 2 of 2 |
| `TryAtomicInsideAtomicWalk` | final | 10 of 10 | 1 of 1 |
| `LocalRevertsInAtomicWalk` | base, final | 1 of 1 through the harness; 10 of 10 on final | 1 of 1 each |

`ant testSystem` on 7307463f5f, the final code, once: `BUILD SUCCESSFUL`, `Total time: 6 minutes 55 seconds`; shards 238, 246, 245 and 249, every one `Failures: 0, Errors: 0`: 978 tests, the last gate's 976 (`climb-batch-39b/gate/summary.txt`: 249, 241, 248, 238) and this rung's two new tests. No program of the suite changed its verdict besides this rung's tests: the promoted test was an expected failure and is now a plain pass, and `nestedTransactions3` passes before and after its respelling.

## The count of the transaction log's entries for an uncaptured local

Walk's transaction log for a cell is its chain of `ValueNode`s: a write inside a transaction adds a node that holds the old one, each with a `ReadSet`, until the transaction ends. The probe, a program of the rung's scratch that is not committed (the brief commits nothing else under `explorations/`), runs under walk at one thread and holds inside its block until a class histogram is taken (`jcmd <pid> GC.class_histogram`, grepped for `interpreter.env.ValueNode` and `transactions.ReadSet`). Its first program, whole:

    component ProbeLogInBlock
    export Executable
    run(): () = do
      atomic do
        var n: ZZ32 := 0
        while n < 20000 do n := n + 1 end
        println("HOLD " n)
        deadline = nanoTime() + 25000000000
        while nanoTime() < deadline do () end
      end
    end
    end

The second declares `var n: ZZ32 := 0` before `atomic do`; the third writes `n` by `for i <- seq(1#20000) do n := n + 1 end` in place of the `while` loop. The live objects when it holds:

| program | base (229ff3c188) | after (7307463f5f) |
|---|---|---|
| `var n` declared in the block, written there 20,000 times | 20,054 `ValueNode`, 20,054 `ReadSet` | 54, 54 |
| `var n` declared outside the block, written in it 20,000 times | 20,054, 20,054 | 20,054, 20,054 |
| `var n` declared in the block, written 20,000 times by a `for i <- seq(1#20000)` body, a closure | 20,054, 20,054 (old code through `old-fortress.sh`) | 20,054, 20,054 |

So the uncaptured local declared in the block keeps 0 log entries where the base kept 20,000; the one declared outside keeps its log, so that it reverts; a local that a closure captures keeps it.

## Programs run, old against new

- `ProbeArmsBesideNested` (scratch, not committed): inside an atomic block a local `u`; one tuple arm runs 3,000 nested blocks that read `u` twice and print `SAW` when the reads differ, the other arm writes `u` 30,000 times outside a nested block. Old code: 0 `SAW` lines, `u = 30000`. Final code: 0, 0 and 0 in three runs at four threads. Built once without the pass's rule for an atomic block beside another part (that rule's one condition removed, then restored and rebuilt): 128, 93 and 27 `SAW` lines. The rule is what keeps R-984's walk answer for locals.
- `ProbeArrayNestedReads` (scratch, not committed): R-985's shape over an array element `a[0]` of `array[\ZZ32\](1)`: 1,100 of 1,100 in three runs at four threads and one at one, on the final code. Walk's arrays keep a nested block's reads (their own records, `transactions/AtomicFTypeArray.java`); no row.

## Where the fix belongs, and the precedent

`explorations/coordinator/map/modules-and-phases.md:81` and `:387` put walk's STM in `interpreter/evaluator/transactions/`, entered from `Evaluator.forAtomicExpr` and `forTryAtomicExpr`; `map/spec-to-implementation.md:176` maps `atomic` and `tryatomic` there and to the runtime's copy, which F-179 says is separate. The precedent for R-985 is the compiled path's hand-over at its two sites in `runtimeSystem/Transaction.java`, `TXCommit` (`:302`) and `TXLeave` (`:314`), both through `handOver`; walk has the same two sites, a commit and a block left by an exception, and both now hand over. For T1 the precedent is way 2 as rung D builds it; walk departs where its evaluator differs (the deviation line above).

## What the specification settles

`atomic.tex:72-75`: an inner atomic expression is atomic with respect to evaluations outside it but inside the enclosing one, and the enclosing one with respect to everything outside it, so the outer block answers for what the inner read. `atomic.tex:45-48` and `transactions.tex:34-38`: tryatomic acts exactly like atomic except that it may throw `TryAtomicFailure` and discard its body's effects, and may fail only where another thread accessed shared state; `atomic.tex:77-81`: implicit threads synchronize through nested atomic expressions. `atomic.tex:63-67`: a block that completes by an exception discards its writes and any variable reverts, which the uncaptured local keeps inside a block that does not enclose its declaration.

## Sentences of the specification made false

None. `grep -rn '~985\b\|~952\b' Specification --include=*.tex` prints nothing on the final tree, as on the base; no sentence of `Specification/` or `Documentation/` says that walk flattens tryatomic or loses a nested block's reads (`grep -rn -i 'tryatomic' Specification Documentation --include=*.tex`: the grammar, `atomic.tex:45-48` and `transactions.tex:34-39`, which the change makes true of walk). Appendix I holds no entry on transactions (`grep -n -i 'atomic\|transaction' Specification/appendices/changes.tex`: lines 6712 and 6761, on modifiers).

## Points to report

- Each row's fix, by file and member: R-985, `Transaction.recordRead`, `Transaction.answerForReadsAtParent`, `Transaction.commit`, `ReferenceCell.getValue`, `ReferenceCell.addReaderFor`, `BaseTask.giveUpTransaction`, `BaseTask.leaveTransaction`; R-952, `Evaluator.forTryAtomicExpr`; T1, `UncapturedLocals` (new), `ReferenceCell.Local`, `BaseEnv.variableCell` and the three `BaseEnv.putVariable`.
- Each test, failing on the base and passing after: `AtomicNestedReadsKeptWalk` and `TryAtomicInsideAtomicWalk` (above). Promoted: `tests/XXXAtomicNestedReadsKeptWalk.fss` to `tests/AtomicNestedReadsKeptWalk.fss`, its component line renamed, nothing else. The guard `LocalRevertsInAtomicWalk` passes on both.
- Rows not small: none.
- A team line respelled, the value kept: `tests/nestedTransactions3.fss:31`, before `assert(count, successes, "TryAtomic should be flattened to a noop")`, after `assert(count, successes + failures, "each tryatomic inside atomic succeeds or throws TryAtomicFailure")`. Team comments removed with the code they described: `Evaluator.java:220-221` at 229ff3c188 ('Inside a transaction tryAtomic is a noop', 'Why is this?  It seems inconsistent ...  chf'), and the commented-out `PanicException` check in `BaseTask.giveUpTransaction` (`BaseTask.java:151-153` at 229ff3c188).
- The count of the log's entries for an uncaptured local: 20,000 before, 0 after (20,054 and 54 live `ValueNode`s, above); each race test's count of runs: the table above.
- Sentences of the specification made false: none.
- Open rows that cite a file edited, beyond this section's, each kept by fork X3 (the rung fixes no row beyond its section's): `Evaluator.java`, R-144, R-29, R-919, R-1318, R-50, R-480, R-746, R-1040, R-1041, R-1042, R-1164, R-1085, none on transactions, and `forTryAtomicExpr` is their site for none; `BaseEnv.java`, R-1036, R-1176 (a generic function at a declared arrow type) and R-845 (`import java`), whose sites are not `putVariable`'s cell choice; `ReferenceCell.java`, R-948, the compiled path's runtime, which cites walk's cell for comparison. `BaseTask.java` and `Transaction.java` are cited by no other open row. R-1004 names the promoted test: its claim, a race in the expected failure, ends with the promotion; it is a settled fix for the gather to close (`record.md`).
- The files edited, for STAGE_BLIND: `ProjectFortress/src/com/sun/fortress/interpreter/env/ReferenceCell.java`, `interpreter/evaluator/BaseEnv.java`, `interpreter/evaluator/Evaluator.java`, `interpreter/evaluator/UncapturedLocals.java` (new), `interpreter/evaluator/tasks/BaseTask.java`, `interpreter/evaluator/transactions/Transaction.java`, and the tests `ProjectFortress/tests/AtomicNestedReadsKeptWalk.fss`, `LocalRevertsInAtomicWalk.fss`, `TryAtomicInsideAtomicWalk.fss`, `nestedTransactions3.fss`. `ReferenceCell.java` lies under `interpreter/env/`, outside the brief's list of stage-blind folders, but no class outside `interpreter/` names it (`grep -rln 'interpreter\.env\.ReferenceCell\|interpreter\.env\.\*' ProjectFortress/src/com/sun/fortress --include=*.java --include=*.scala | grep -v /interpreter/` prints nothing), and the section says the stages are none; neither stage ran. Named and not edited: `ValueNode.java`. Edited beyond the named files: none (`UncapturedLocals.java` is the pass's class).

## Decisions

1. **R-985's hand-over: the parent made a visible reader of each cell the child read, at the child's commit.** Ways not taken: (a) the compiled path's form, the child's read set merged into the parent's and validated at the parent's commit, which walk's STM has no versions to do, since it aborts readers eagerly (`ValueNode.resolveReadConflicts`); (b) `ReadSet.cleanup` keeping a committed child as a reader while an ancestor is active, which changes every read set's reading of `isActive` and the writer's ancestor test; (c) recording on the `ValueNode` read, as the brief's citation of `ValueNode.java:66-68` suggests, where a node is replaced by `cleanup` and its readers are not carried over (`ReadSet(ReadSet)` copies nothing, Defects below), so the cell's current node is the one to read through. Evidence: 28 of 28 runs at four threads.
2. **The exception path: writes discarded at once, the reads handed over, a stale nested block run again.** Ways not taken: the team's lazy discard, which leaves the transaction active (the plain cell of T1 would then read a discarded write); propagating the exception of a nested block that a writer aborted, which lost `u` in 2 of 6 runs; restarting a top-level block on the same condition, which the compiled path does not do and which atomicity does not need, since a top-level transaction's reads all precede its abort. The change sits in `BaseTask.giveUpTransaction`, a named file, which `doItOnce` calls on every way out; way not taken: a `catch` in `FortressTaskRunner.doItOnce`, a file the section does not name.
3. **R-952: tryatomic always through `doItOnce`.** An abort of the enclosing transaction throws `AbortedException` for it, not `TryAtomicFailure`; way not taken: `TryAtomicFailure` for every abort, which would let a dead enclosing block run on into a `catch` clause (`transactions.tex:38`: a failure needs a conflict of the tryatomic's own body).
4. **nestedTransactions3's respelled line keeps the value checked and changes its message**, which named the flattening; way not taken: the old message, false after the fix.
5. **The pass reads each declaration when walk first binds it, and keeps the answer by declaration** (`UncapturedLocals.marked`). Way not taken: a pass over each component at load in `ComponentWrapper.populateOne`, a file not named, which walk would run over the whole library on every run (the library loads from the cache); the answers are the same, read once per declaration either way.
6. **The rule is read at run time: an access at the transaction of the declaration is plain.** This covers "outside every atomic block of its scope" and "inside a block that encloses its declaration" at once, and a function called inside an outer block (its locals are declared in that block's transaction), the case where rung D's static depth departed from way 2. Way not taken: a static count of enclosing blocks, which walk's evaluator keeps nowhere.
7. **Walk's "task" capture: an atomic block that names the local where another part of the scope may run beside it**, besides closures, local functions, object expressions, spawns and multi-arm `do` blocks. Evidence: without it, `ProbeArmsBesideNested` saw 128, 93 and 27 torn reads. Ways not taken: every element of a list that walk may evaluate as tasks (arguments, operands, tuple elements, subscripts; `Evaluator.evalExprListParallel`), which marks almost every local captured, `x + 1` among them, and loses the change; the compiled parallelism analyzer, rung D's test, which walk does not run.
8. **A plain write replaces the value in its node** (`ReferenceCell.java:281`), where the bookkeeping makes a node per write; way not taken: a new node per plain write, the allocation the change removes.
9. **Only mutable locals are marked**, as the section says; a typed immutable local, which `LHSEvaluator` also binds in a `ReferenceCell`, keeps its cell.
10. **No stage ran**, by the section ("The stages. None"), though `interpreter/env/` is outside the brief's list of stage-blind folders (point above).

## Defects, each with its home

- R-985, a nested block's reads lost at the outer commit: home 1, `tests/AtomicNestedReadsKeptWalk.fss`, promoted.
- R-952, tryatomic inside atomic run as plain code: home 1, `tests/TryAtomicInsideAtomicWalk.fss`.
- Item 635's walk half, the bookkeeping at every mutable local: home 1, `tests/LocalRevertsInAtomicWalk.fss` (the guard) and the probe's count (no program's result shows the bookkeeping's absence).
- A nested block that a writer aborted between its read and its `throw` passed its exception to the outer block (the first form of R-985's fix showed it, u = 892 and 284 of 1,100): the same row, home 1, the `u` half of the promoted test.
- R-1004, the race of the old expected failure: moot with the promotion; home 1 by the gather's close.
- `ReadSet(ReadSet)` copies nothing: `myAdd` iterates the new set's own empty list (`interpreter/evaluator/transactions/ReadSet.java:38-42`), so `ReferenceCell.cleanup`'s "readers must be preserved" (`ReferenceCell.java:101-107`) keeps none. No run shows it: the readers it drops are ended transactions or ancestors of the writer. No row.

## For FACTS

Two entries, in `record.md`: walk's nested transactions (the hand-over and tryatomic), and walk's uncaptured local. F-401's sentence on walk's tryatomic is quoted there with the words that make it true.

## Commands

- The count of a cell's log entries: run a program under walk in the background that prints a marker and then holds inside its atomic block (a `while nanoTime() < deadline do () end` loop), wait for the marker in its output, and run `jcmd $(pgrep -f "java.*<Program>.fss") GC.class_histogram | grep -E 'interpreter\.env\.ValueNode$|transactions\.ReadSet$'`: the live `ValueNode`s are the log entries then. For the old code, run the program through `old-fortress.sh` the same way.

## Rules for the skills

- `gate.md:40`, on `tests/XXXAtomicNestedReadsKeptWalk` passing by a race (R-1004), no longer applies: the test is promoted.
- A test of walk's transactions that needs an abort writes `abort()` under a deadline, `if nanoTime() < deadline then abort() end`, so that the block commits once the deadline passes (`tests/LocalRevertsInAtomicWalk.fss`).

## Questions for the curator

None.
