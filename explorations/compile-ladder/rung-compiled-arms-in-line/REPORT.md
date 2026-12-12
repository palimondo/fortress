# Rung T, climb batch 41: a group's later arm runs in line where nothing forks

problem: the compiled step makes a task object for every arm of a parallel group after the first, also where nothing forks, 10 to 12 % of C4's and C5's step at one thread (R-1461, `explorations/fortress-gap-ledger.md:1593`; the naive-costs probe's measurement, `explorations/perf-probes/naive-costs/REPORT.md:115-130`)
spec: "Threads and Parallelism": implicit threads run fork-join style, and an implementation may serialize portions of any group of implicit threads, `Specification/basic/evaluation/parallelism.tex:89-99`
precedent: the naive-costs probe's final form, `explorations/perf-probes/naive-costs/b-arm-in-line.patch:1-302`; `BaseTask.joinOrRun`'s save and restore of the current task round an arm it runs (`ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java:265-285`); `CodeGen.genericNumeralPlace`'s read of a place's static field (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:9598`)
deviation: where the probe made two numeral places for a place whose code is compiled twice, it is one place, found by its node, `CodeGen.placeOf`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:9491`
deviation: where the probe's trace printed `BaseTask$ArmInLine`, the stand-in gives the task trace its task class's name as loaded: `BaseTask.traceName`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java:202-215`; `CodeGen.generateTaskTraceName`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:6793-6803`; `ProjectFortress/src/com/sun/fortress/nativeHelpers/runtime.java:45`
deviation: one line is edited in a file beyond those that the section names, `ProjectFortress/src/com/sun/fortress/nativeHelpers/runtime.java:45`
historical: four files of the team's last commit, `a874948ac`: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/FortressTaskRunner.java`, `ProjectFortress/src/com/sun/fortress/nativeHelpers/runtime.java`

Two launches worked this rung. Branch `wip/rung-compiled-arms-in-line`, cut from `76ef521a45`; seeded from `/home/user/fortress-base41` with `seed-worktree.sh` (exit 0). The first launch made the commits `98e58463a3` (the tests), `81d263d543` (the fix), `182e188f7e` (the trace's name for an arm of a generic function) and `152ab4e0c3` (this report's first form, pushed); a restart of the machine (boot 2026-12-12 02:08:46, `uptime -s`) ended it during `ant testQuick`, whose log stops without its verdict. The second launch took over at `152ab4e0c3`: it read the first launch's transcript for the order of the test, its failure and the fix (below, as quoted), read each finished log's verdict and ran none of them again, ran the seeding command again ("already has a build; left as it is") and `ant compileAll` (nothing compiled; "Caches … caches kept", "caches-one kept"), so the build is `182e188f7e`'s, and then ran what had not run: the whole tracks, the gate's step 7 list, and the compiled tests of exits and groups directly at one thread (below). The final code is `182e188f7e`; the second launch changed no code.

## What changed and why

Every group of parallel parts on the compiled path (the arms of `do … also do … end`, which carry the one library's split of a parallel range and its matrix product, the elements of a forked tuple, and the arguments that `ParallelismAnalyzer` marks) goes through `CodeGen.genParallelExprs`. Before, for each arm after the first it emitted at the group's start `new <task>(free variables)`, then `forkIfProfitable`, and at the arm's join `joinOrRun` and `getfield result`; the question whether to fork was asked only of a made task, so at one thread every such task was made, run in line by `joinOrRun` and dropped.

Now (`CodeGen.java:2592-2726`, `genParallelExprs`), for an arm that may run in line (`mayRunInLine`, `:2577`: it holds no `try`, `label` block, `atomic` block or expression, whose handler would go on with an operand stack that the earlier arms' results are on, R-322), the group's start asks `BaseTask.armInLine()` (`BaseTask.java:171`: in the pool, a `FortressTaskRunner`, and `!unsafeWorthSpawning()`, exactly where `forkIfProfitable` would neither fork nor hand the task to the pool). Where it answers yes, the group takes the arm's place in the pedigree there, `BaseTask.childGamma()` (`:230`, the current task's `makeNewChild()`, what the task's constructor takes), keeps it in two `int` locals, and makes no task (its local holds `null`). At the arm's join a `null` task runs the arm in line (`runArmInLine`, `CodeGen.java:2542`): `BaseTask.enterArmInLine` (`:238`) makes the worker's reusable stand-in for that depth (`BaseTask.ArmInLine`, `:184`; `FortressTaskRunner.pushArmInLine`, `FortressTaskRunner.java:74-92`) the current task with what `BaseTask(BaseTask)` gives a task (parent, transaction, depth, next magic number, the gamma taken at the start), and `leaveArmInLine` (`:249`) makes the parent current again by any way out, a catch-all handler rethrowing. Where `armInLine()` answers no, the code is the team's: the task is made and offered to `forkIfProfitable`. `joinForkedArms`, the group's abrupt path, skips a `null` task. This is the probe's final `b-arm-in-line.patch`, applied unchanged first (`git apply`, clean) and read against the section.

Two additions:

1. **One numeral place for an arm compiled twice (P-176).** The arm's code is compiled twice, in its task class and in line (and a later arm nested inside another later arm once more for each copy of the enclosing arm, each time with a new task class: `SKEPTIC.md`, finding 1). Each numeral place at a program's own type registered a new static field and coercion call in the component's static initializer, so a program's own numeral coercion in such an arm ran twice (measured below: `2 =/= 1`). Now `numeralSite` and `genericNumeralPlace` first look the place up by its node (`placeOf`, `CodeGen.java:9491`) in the component's one list, which now also records the places whose type names a type variable, each with the class that holds its field (`NumeralCoercionSite.owner`, `:9465`); the second copy reads the first copy's field (`readPlace`, `:9498`), the owner rewritten per instance by the class loader as for any field owner (`runtimeSystem/MethodInstantiater.java:71-72`). The static initializer fills only the component's own places (`emitNumeralCoercionSites`, `emitNumeralSiteInitializers`, `:9643`, `:9655`).
2. **The task trace names the arm's task class.** `runtime.printTaskTrace` prints each task's class from the current task through its parents (`nativeHelpers/runtime.java:40-47`; it reads `BaseTask.parent` by reflection, `:71-90`, which the probe's report said nothing read). With the probe's patch the trace of an arm in line printed `Task: com.sun.fortress.runtimeSystem.BaseTask$ArmInLine`, and `RuntimeOwnOperationsCompiled`'s pattern failed at one thread (measured below). Now each task class fills a static field `traceName$` in its initializer with its own name as loaded (`CodeGen.generateTaskTraceName`, `:6795`, called from `delegate`; `BaseTask.callerClassName`, `:222`, by `StackWalker`), the in-line path passes that field to `enterArmInLine`, and `printTaskTrace` prints `t.traceName()` (`BaseTask.traceName`, `:213`, a task's class's name, the stand-in's task's). A first form passed a string constant, which the class loader does not rewrite (`MethodInstantiater.visitLdcInsn`, `:199-201`), so an arm of a generic function printed its template's name (measured below); the field fixes that.

Size: `CodeGen.java` +204 −29, `BaseTask.java` +90, `FortressTaskRunner.java` +21, `runtime.java` 1 line changed (`git diff --numstat 76ef521a45 HEAD`).

## The tests, failing and passing

Tests (commit `98e58463a3`):
- `ProjectFortress/src/com/sun/fortress/compiler/codegen/ArmInLineJUTest.java`, in `ForkByWorkJUTest`'s form: compiles a component whose `both` forks `do a := n + 1 also do b := n + 2 end` and whose `guarded` holds a `try` in its later arm, reads both methods from the jar, and asserts that `both` calls `armInLine` before its `new` of the task class, calls `childGamma` before it too, and calls `enterArmInLine` and then `leaveArmInLine`; and that `guarded` makes its task and asks nothing.
- `ProjectFortress/compiler_tests/ArmInLineNumeralOnceCompiled.fss`/`.test`: `object Tally(v) extends Number` with a numeral coercion that counts its runs in a top-level `var` inside `atomic`, `t := 7` written once in a later arm that a loop runs 300 times, and the generic `Tag[\T\]` with `t := 9` in a later arm of a recursion nine deep; asserts one coercion run for each place (at `Tag[\RR64\]`, one), one object for every evaluation.
- `ProjectFortress/compiler_tests/ArmInLinePedigreeCompiled.fss`/`.test`: `drandomZZ32` drawn in the later arms of nested three-arm groups (a recursion seven deep), in a later arm that throws `Stop` out of its group, and after the `catch` round the group; asserts the sum 253020, which the base gives at one thread and at four.

The failing runs on the base's code, before the fix was first built:

    echo "Expected failure: ant testOnly -DtestPattern=ArmInLineJUTest reports FAILURES, 2 of 3 failing on the base: testTheArmAsksBeforeItsTaskIsMade ('both asks armInLine') and testTheArmHasItsInLinePath (no childGamma, enterArmInLine), while testAnArmWithATryKeepsItsTask passes; BUILD FAILED"
    ant testOnly -DtestPattern=ArmInLineJUTest          # ended 01:36:24Z, on the base's code with the test class built
        [junit]   testTheArmAsksBeforeItsTaskIsMade(com.sun.fortress.compiler.codegen.ArmInLineJUTest) FAIL
        [junit]   testTheArmHasItsInLinePath(com.sun.fortress.compiler.codegen.ArmInLineJUTest) FAIL
        [junit]   testAnArmWithATryKeepsItsTask(com.sun.fortress.compiler.codegen.ArmInLineJUTest) OK
        [junit] Tests run: 3, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 3.552 sec
        [junit] both asks armInLine: [inATransaction, getCurrentTransaction, inATransaction, getCurrentTransaction, new task, inATransaction, ...]

The two run tests are green on the base, as the section asks:

    echo "Expected: green on the base (no failure): ArmInLineNumeralOnceCompiled and ArmInLinePedigreeCompiled both pass, OK (4 tests)"
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests ArmInLineNumeralOnceCompiled.test ArmInLinePedigreeCompiled.test   # 01:33:51Z
        . run ProjectFortress/compiler_tests/ArmInLineNumeralOnceCompiled (1117ms) PASS
        . run ProjectFortress/compiler_tests/ArmInLinePedigreeCompiled (476ms) PASS
        OK (4 tests)
    cd ProjectFortress; ../bin/fortress compile compiler_tests/<P>.fss; FORTRESS_THREADS=<1|4> ../bin/fortress run <P>    # base
        base ArmInLineNumeralOnceCompiled threads=1 ... PASS      base ArmInLineNumeralOnceCompiled threads=4 ... PASS
        base ArmInLinePedigreeCompiled threads=1 ... PASS         base ArmInLinePedigreeCompiled threads=4 ... PASS
        base DrandomScheduleFreeCompiled threads=1 ... PASS       base DrandomScheduleFreeCompiled threads=4 ... PASS

The numeral test fails on the probe's patch alone (built, library order run), before the places were shared, as its first `XXX`-free guard should:

    echo "Expected failure: on the probe's patch alone, junit.sh fails ArmInLineNumeralOnceCompiled's run with 'FAIL:  2 =/= 1; the coercion runs once for the arm's one numeral' ...; ArmInLinePedigreeCompiled passes"
    ONE_JVM=1 .../junit.sh part1 ProjectFortress/compiler_tests ArmInLineNumeralOnceCompiled.test ArmInLinePedigreeCompiled.test   # 01:38:45Z
        FAIL:  2 =/= 1; the coercion runs once for the arm's one numeral
        F. run ProjectFortress/compiler_tests/ArmInLinePedigreeCompiled (471ms) PASS
        FAILURES!!!
        Tests run: 4,  Failures: 1,  Errors: 0

And on the probe's patch alone, the trace at one thread (`RuntimeOwnOperationsCompiled`, run directly, since the suites run at four):

    echo "Expected failure: RuntimeOwnOperationsCompiled run directly at FORTRESS_THREADS=1 on the probe's patch prints 'Task: com.sun.fortress.runtimeSystem.BaseTask$ArmInLine' where the base printed 'Task: fortress.CompilerLibrary$task0', so its run_out_matches pattern would fail"
        Task: com.sun.fortress.runtimeSystem.BaseTask$ArmInLine
        Task: RuntimeOwnOperationsCompiled

and on `81d263d543`, the trace of a later arm of a generic function at one thread (`tmp/` probe `GenericArmTrace.fss`, a generic `traced[\T\]` whose later arm calls `printTaskTrace`, run by `old-fortress.sh` and by the tree):

        base: Task: GenericArmTrace$\=task0?com\|sun\|fortress\|compiler\|runtimeValues\|FRR64?|Task: GenericArmTrace|7|
        mine: Task: GenericArmTrace$task0?T?|Task: GenericArmTrace|7|

The passing runs, on the final code `182e188f7e`:

    ant testOnly -DtestPattern=ArmInLineJUTest; ant testOnly -DtestPattern=ForkByWorkJUTest     # 01:56Z
        [junit] Tests run: 3, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 4.215 sec
        [junit] Tests run: 5, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 4.695 sec
    ONE_JVM=1 .../junit.sh groups ProjectFortress/compiler_tests <74 files, below>              # 01:57:10Z, four threads
        OK (124 tests)
    FORTRESS_THREADS=<1|4> ../bin/fortress run <P>      # after compile, the final code
        final ArmInLineNumeralOnceCompiled threads=1 rc=0 PASS=1 FAIL=0     ... threads=4 rc=0 PASS=1 FAIL=0
        final ArmInLinePedigreeCompiled threads=1 rc=0 PASS=1 FAIL=0        ... threads=4 rc=0 PASS=1 FAIL=0
        final DrandomScheduleFreeCompiled threads=1 rc=0 PASS=1 FAIL=0      ... threads=4 rc=0 PASS=1 FAIL=0
        final RuntimeOwnOperationsCompiled threads=1 rc=0 PASS=1 FAIL=0     ... threads=4 rc=0 PASS=1 FAIL=0
    RuntimeOwnOperationsCompiled's output against its .test pattern (python re.fullmatch), threads 1 and 4: run_out_matches: True, True
    GenericArmTrace at one thread, final: Task: GenericArmTrace$\=task0?com\|sun\|fortress\|compiler\|runtimeValues\|FRR64?|Task: GenericArmTrace|7|   (the base's line)

The pedigree tests' power, checked once on a deliberate wrong form (the pedigree's value taken at the join, the probe's first form, by a shadow `BaseTask` on the run's class path; `tmp/` only, not committed):

    echo "Expected failure (a deliberate wrong form, the pedigree's value taken at the join): ArmInLinePedigreeCompiled and DrandomScheduleFreeCompiled fail at FORTRESS_THREADS=1 with their sums"
        FAIL:  252285 =/= 253020; the sum of the draws, at every schedule
        FAIL:  4046514 =/= 4114035; the sum where each node draws before its group, which no unrestored task reaches

The 74 files of the groups run, in one JVM (the probe's own 21 are named in the record only by their first and last, `AlsoArmThrowsJoinsCompiled.test` to `LocalBindingForkedNumeralCompiled.test`, so this is a superset: every compiled test whose program holds an `also` group, a draw, a task trace or a numeral coercion, and the tests of atomic arms, exits and forked arguments): AlsoArmThrowsJoinsCompiled ArmInLineNumeralOnceCompiled ArmInLinePedigreeCompiled AtomicBlockLaterArgumentLink AtomicEndsArmCompiled AtomicExprCompiled AtomicExprNumeralArms AtomicExprNumeralBody AtomicExprNumeralBodyLink AtomicFieldCompiled AtomicNestedReadsKeptCompiled AtomicNestedSameBodyCompiled AtomicNestedViewCompiled AtomicOwnWriteNestedCompiled AtomicSharedReadsCompiled AtomicThrowRevertsCompiled AtomicTopLevelObjectVar AtomicTopLevelVar CallArgumentsForkCompiled DrandomScheduleFreeCompiled ExitAfterLabelCompletedCompiled ExitOutOfAtomicCompiled ExitOutOfAtomicCompiledLink FirstLoadThreadsRungG FloatLiteralValuePrint FloatLiteralValuePrintLink ForkedArgumentsStackOverflowCompiled GroupJoinsOnJvmErrorCompiled LabelEvaluationIdentityCompiled LabelExitCompiled LabelNumeralValueCompiled LiteralDefaultCompiled LocalBindingForkedNumeralCompiled LocalFunctionGenericContextCompiled LocalRevertsInAtomicCompiled MutableTopLevelVarInLoop NatRtTask NatRtTaskLink NegativeNumeralOwnType NegativeNumeralOwnTypeLink NestedAtomicAbortCompiled NestedAtomicAbortCompiledLink NumeralCoercionBodyCompiled NumeralCoercionGenericTypeCompiled NumeralCoercionGenericTypeCompiledLink NumeralCoercionNumberAtCallCompiledLink NumeralCoercionOnceCompiled NumeralCoercionRaisesCompiled NumeralCoercionSpawnCompiled NumeralCoercionSpawnCompiledLink NumeralGenericPlaceCompiled NumeralGenericPlaceCompiledLink NumeralMinusOnceCompiled NumeralStaticDesignCompiled NumeralTieDefaultCompiled RadixPointLeadingZerosCompiled RadixPointLeadingZerosCompiledLink RuntimeOwnOperationsCompiled TaskArmLocalSlot TaskArmLocalSlotLink TryAtomicExprNumeralArms TryInArmRungG TryInArmRungGLink XXX10a XXXAtomicBlockLaterArgument XXXLiteralTypeUnwritable XXXNumeralCoercionNumberAtCallCompiled XXXNumeralCoercionNumberRangeCompiled XXXNumeralFoldedNegativeOwnTypeRefused XXXNumeralNegativeNoMinusCompiled XXXNumeralStaticExprRefusedCompiled XXXNumeralTypeExtendedRefused XXXNumeralTypeParameterRefused XXXNumeralWhereRefusedCompiled (each `.test`). `CompilerBuiltinComponent.test` and `CompilerLibraryComponent.test` were left out: `junit.sh` removes its named components' jars from the tree's caches, which would take the prelude's jars away. The same 74 also passed on `81d263d543` (01:46:15Z, `OK (124 tests)`).

The four-thread atomic runs (`gate.md`, "The atomic runs"), with a fourth run of each at one thread, where every eligible arm runs in line: 24 programs, 96 runs, `PASS` in 96 (`# atomic <P> threads=<4|1> PASS`), on `81d263d543` (01:52Z) and again on the final code (02:01Z).

The compiled tests of exits and groups, run directly at one thread on the final code by the second launch (ended 02:15Z), each compiled, run with `FORTRESS_THREADS=1`, and judged by its `.test`'s keys (`run_out_contains`, `run_exits_nonzero`, `run_err_contains`, no `FAIL`):

    echo "Expected: each passes by its .test keys at one thread, where every arm without a handler runs in line"
    cd ProjectFortress; ../bin/fortress compile compiler_tests/<P>.fss; FORTRESS_THREADS=1 ../bin/fortress run <P>
        # one-thread LabelExitCompiled compile-rc=0 run-rc=0 judged=yes
        # one-thread ExitAfterLabelCompletedCompiled compile-rc=0 run-rc=0 judged=yes
        # one-thread ExitOutOfAtomicCompiled compile-rc=0 run-rc=0 judged=yes
        # one-thread GroupJoinsOnJvmErrorCompiled compile-rc=0 run-rc=1 judged=no
        # one-thread ForkedArgumentsStackOverflowCompiled compile-rc=0 run-rc=1 judged=yes

15 of 16 by their keys: also `LabelEvaluationIdentityCompiled`, `LabelNumeralValueCompiled`, `TaskArmLocalSlot`, `TryInArmRungG`, `LocalBindingForkedNumeralCompiled`, `LocalFunctionGenericContextCompiled`, `NatRtTask`, `AtomicEndsArmCompiled`, `AtomicNestedReadsKeptCompiled`, `AlsoArmThrowsJoinsCompiled`, `CallArgumentsForkCompiled`. `GroupJoinsOnJvmErrorCompiled` asserts what four threads do (its second arm started on another worker and joined); at one thread its second arm is never forked, so it is not run (F-350), and the final code prints `at the group's end: started 0, flag 0` and exits 1. The base does the same:

    echo "Expected: the base at one thread prints the same line, 'started 0, flag 0', and exits non-zero"
    $OLD run GroupJoinsOnJvmErrorCompiled          # OLD: old-fortress.sh /home/user/fortress-base41 <tree>/tmp/old-caches, FORTRESS_THREADS=1, after $OLD compile
        at the group's end: started 0, flag 0
        base run rc=1

At four threads it passes (the groups run above).

## R-640, run once after the fix

Its row's command: `library_tests/TimingRungT.fss` compiled, its run step at `FORTRESS_THREADS=4` with `JAVA_FLAGS` unset (`bin/run`'s `-Xmx1536m`, the JVM's default 1 MB thread stacks), twelve runs on the base's code (`old-fortress.sh /home/user/fortress-base41 <tree>/tmp/old-caches`) and twelve on the tree, each `StackOverflowError` counted:

    before run1 rc=0 StackOverflowError-lines=0 PASS=1   ... before run12 rc=0 StackOverflowError-lines=0 PASS=1   (12 of 12 pass)
    after run1 rc=0 StackOverflowError-lines=0 PASS=1    ... after run12 rc=0 StackOverflowError-lines=0 PASS=1    (12 of 12 pass, 81d263d543)
    after-final run1 rc=0 StackOverflowError-lines=0 PASS=1 ... after-final run12 ... PASS=1                        (12 of 12 pass, 182e188f7e)

The overflow does not reproduce on the base at `76ef521a45`, at a load of 4 to 10 on four CPUs: the cause that the row names was gone before this change, so the change did not remove it, and the row does not close (a note with the counts in `record.md`).

## Where the fix belongs, and the precedent

The place: the code generator's one site that makes a task, `genParallelExprs` (`delegate`'s only caller, `CodeGen.java:2644`; `grep -n 'delegate(\|forkIfProfitable'` over `compiler/codegen/`), and the compiled run time's tasks (`runtimeSystem/`, `explorations/coordinator/map/modules-and-phases.md`, B.11). The feature table's row for `also do` names `CodeGen.forDoParallel` and `forDo`, which call `genParallelExprs` (`explorations/coordinator/map/spec-to-implementation.md:175`). The map was read after the edit, not before; the probe's report and the code had named the place.

The precedent: the team's own step against the cost of tasks, arm 0 compiled in place (`d6bf064d50`, the probe's section 3), and `joinOrRun`'s save and restore of the current task round an arm it runs in line (`BaseTask.java:265-285`). No other site in the file makes a task, so no other site repeats the defect (0 other sites). For the numeral places, `numeralSite` and `genericNumeralPlace` were the file's two readers of a place's field; both now read through `readPlace`.

The ways the language and the run time offer, and the choice: see "Decisions".

## What the specification settles

`Specification/basic/evaluation/parallelism.tex:89-99`: implicit threads run fork-join style, all threads of a group are created together and must complete before the group completes, and "a Fortress implementation may choose to serialize portions of any group of implicit threads". An arm run in line is such a serialization; the group still completes only when each arm has (the abrupt path unchanged, `:102-108`). No sentence names the arms' tasks, the pedigree or the task trace. The pedigree is the team's library design (`nativeHelpers/DeterministicRandom.java:51-56`) and P-187 keeps it.

## Programs run old against new

- `ArmInLinePedigreeCompiled`, `DrandomScheduleFreeCompiled`, `ArmInLineNumeralOnceCompiled`: base and final at `FORTRESS_THREADS=1` and `4`, each `PASS` (above). The pedigree's sums: 253020 and 4114035 on both, at both thread counts (the assertions).
- `RuntimeOwnOperationsCompiled` at one thread: base prints `Task: fortress.CompilerLibrary$task0` then `Task: RuntimeOwnOperationsCompiled`; the final code prints the same two lines.
- `GenericArmTrace` (scratch probe) at one thread: the final code prints the base's lines (above).
- `TimingRungT` at four threads, default stacks: 12 of 12 on both (above).
- `GroupJoinsOnJvmErrorCompiled` at one thread: base and final both print `at the group's end: started 0, flag 0` and exit 1 (above).
- A program's own numeral coercion in an arm run in line: it runs once on the base, twice on the probe's patch alone, once on the final code (`plainRuns`, asserted 1; the `Tag[\RR64\]` place, asserted 1).

## Sentences of the specification made false

None. `grep -rn 'forkIfProfitable\|genParallelExprs\|task object\|pedigree\|DeterministicRandom\|printTaskTrace\|BaseTask' Specification Documentation --include=*.tex` finds only `Specification/appendices/changes.tex:5145` and `:5155`, which name `printTaskTrace` among the helpers that the one library binds; they stay true. `grep -rn '~1461' Specification --include=*.tex` and `grep -rn '~640' Specification --include=*.tex` print nothing.

## The stages

None, as the section says (STAGE_BLIND): the edits are in the code generator, the compiled run time's tasks and the body of one helper, which neither stage runs; no helper's signature changed. Files: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/FortressTaskRunner.java`, `ProjectFortress/src/com/sun/fortress/nativeHelpers/runtime.java`; tests `ProjectFortress/src/com/sun/fortress/compiler/codegen/ArmInLineJUTest.java`, `ProjectFortress/compiler_tests/ArmInLineNumeralOnceCompiled.{fss,test}`, `ProjectFortress/compiler_tests/ArmInLinePedigreeCompiled.{fss,test}`.

## Whole tracks and the listed programs

On the final code, `182e188f7e`, run by the second launch one after another, each once (the first launch's `ant testQuick` was cut off by the restart and gave no verdict):

    ant testQuick                  # 02:15Z to 02:31Z
        [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 192.776 sec      (LibraryJUTest)
        [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 279.822 sec     (OtherCompilerJUTest)
        [junit] Tests run: 2098, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 917.507 sec    (CompilerJUTest)
        BUILD SUCCESSFUL
        Total time: 15 minutes 24 seconds
    ant testOneLibrary             # 02:31Z to 02:39Z
        [junit] Tests run: 220, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 454.932 sec     (OneLibraryJUTest)
        BUILD SUCCESSFUL
        Total time: 7 minutes 39 seconds

The gate's step 7 list on the same code, as the gate runs it (each program at `FORTRESS_THREADS=1`, where every eligible arm runs in line; 294 under the one library, 110 under the prelude):

    explorations/coordinator/tools/suite-compiled/run.sh explorations/compile-ladder/gate/suite-compiled.tsv - tmp/rung-compiled-arms-in-line/listed tmp/rung-compiled-arms-in-line/listed-out    # 02:39Z to 03:26Z
        LISTED	404	PASS 404	FAIL 0	LEAVES 0	GONE 0
        CANDIDATES	0	JOINS 0
        EXIT=0

No listed program fails, none leaves, and the list after the run equals `explorations/compile-ladder/gate/suite-compiled.tsv` (`diff` of the two, less their `#` lines, prints nothing). No step-10 list was run: no program outside the list can pass by this change (decision 10).

## Points to report reached

1. **The fix as made, by file and member, and its size.** `CodeGen.java` (+204 −29): `genParallelExprs` (`:2592`), `joinForkedArms` (`:2480`, skips a null task), `runArmInLine` (`:2542`), `mayRunInLine` (`:2577`), `delegate` (`:6824`, one call added) with `TASK_TRACE_NAME` and `generateTaskTraceName` (`:6793-6803`), the comment of the field `numeralCoercionSites` (`:300-308`), `NumeralCoercionSite` (`:9465`), `placeOf` (`:9491`), `readPlace` (`:9498`), `numeralSite` (`:9510`), `genericNumeralPlace` (`:9598`), `emitNumeralCoercionSites` (`:9643`), `emitNumeralSiteInitializers` (`:9655`). `BaseTask.java` (+90): `armInLine` (`:171`), `ArmInLine` (`:184`), `traceName` (`:213`), `callerClassName` (`:222`), `childGamma` (`:230`), `enterArmInLine` (`:238`), `leaveArmInLine` (`:249`). `FortressTaskRunner.java` (+21): `armsInLine`, `armsInLineDepth`, `pushArmInLine`, `popArmInLine` (`:72-92`). `runtime.java` (1 line): `printTaskTrace` (`:45`). Declarations beyond the section's list: `delegate` (one call), the numeral places' members (the section's "sharing of an arm's numeral sites"), and `runtime.printTaskTrace`.
2. **Each test, failing on the base and passing after, and the runs at one thread and four.** Above: `ArmInLineJUTest` 2 of 3 failing on the base, 3 of 3 after; the two run tests green on the base and after at `FORTRESS_THREADS=1` and `4`, the numeral test failing on the probe's patch alone.
3. **The pedigree.** `DrandomScheduleFreeCompiled` at one thread and at four, base and final: `PASS` in all four runs (sum 4114035); `ArmInLinePedigreeCompiled` likewise (253020).
4. **A program's own numeral coercion in an arm run in line.** Once on the base, twice on the probe's patch alone (`FAIL:  2 =/= 1`), once on the final code, at one thread and at four.
5. **The compiled tests of groups, exits, atomic arms and forked arguments, once on the final tree.** `OK (124 tests)` over 74 files in one JVM, the probe's 21 among them (decision 8), and `ForkByWorkJUTest` `Tests run: 5, Failures: 0`; and 16 of them directly at one thread, 15 passing by their keys and `GroupJoinsOnJvmErrorCompiled`, a test of four threads, printing at one thread what the base prints (decision 13).
6. **R-640 run once after the fix.** 12 of 12 pass at four threads before and after, no `StackOverflowError`; the row stays open, with a note.
7. **Each open row that cites a file I edited, beyond the section's, and why it stays.** `BaseTask.java`: R-640 (above) and R-1461 (this rung's). `FortressTaskRunner.java`, `runtime.java`: none. `CodeGen.java` (`ledger.py find --open --all --cites ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, 39 rows): R-1255, R-406, R-320, R-375, R-594, R-1212, R-1257, R-1310, R-1389, R-1420, R-1422, R-1457, R-352, R-353, R-526, R-304, R-377, R-701, R-964, R-995, R-1001, R-1055, R-1067, R-1070, R-1088, R-1106, R-1203, R-1204, R-1217, R-1218, R-1219, R-1230, R-1245, R-1251, R-1344, R-1345, R-1455, R-1460, R-1461. Each but R-1461 is a defect of another construct or declaration (dispatch, overloading, assumptions, `typecase`, local functions, overrides, literals, tuples, contracts, the RTTI writer, the opened-size table, top-level variables), which this change neither reaches nor repairs, and the rung fixes no row beyond its section's (fork X3). R-526 and its sibling R-322 are the reason an arm with a `try`, `label` or `atomic` keeps its task (`mayRunInLine`); they stay open, as walls of a call's later argument. The rows that cite `CodeGen.java` by line past `:2474` now point some lines off (the file grew by 175 lines there); none was rewritten.
8. **The files edited, for STAGE_BLIND, and a file beyond those named.** Listed under "The stages"; `nativeHelpers/runtime.java` is beyond the section's files (one line, `printTaskTrace`), for the trace (decision 4). It is rung G's file too (`runtime.loopChunk`); the two edits are in different declarations.

No step taken cannot be undone or acts against a decision on record. The reserved points: the pedigree's sums and the numeral counts above do not change, and no compiled test of groups, exits or atomic changes its verdict (124 of 124, 96 of 96 atomic runs). One printed value does change: at one thread the task trace of a later arm nested inside another later arm names a copy of its task class, `$task2` where the base prints `$task1` (the skeptic's run, `SKEPTIC.md`, finding 1; row NEW-T-1 in `record.md`).

## Decisions

1. **The probe's final form, then the numeral places shared, as fork T1's default**, not each task's body as a static method that both paths call. Sharing the places was small (`placeOf` and `readPlace`, about 60 lines), so the default held. Evidence: the numeral test, `2 =/= 1` on the patch alone, `PASS` after.
2. **Places found by their node, for every place compiled twice**, not only while an in-line copy is compiled. A flag for "inside an in-line copy" would be a new field of `CodeGen` copied by its copy constructor, which rung K's fix also edits (`openedSizeTables`, the probe's `a-opened-size-table.patch:12-24`), and no two rungs edit one declaration (fork X1). By reading, each node is compiled once in the tree except an in-line arm's: `delegate` has one caller, a later supertrait's methods and a functional method's wrappers are forwarders that compile no body (`CodeGen.java:1102-1165`, `functionalMethodWrapper`), and a local function's closure is compiled once per block (`forLetFn`). So the rule changes nothing but the second copy; and where a place were compiled twice elsewhere, one value is P-176's answer there too.
3. **The generic places recorded in the component's one list, with their owner, and skipped by the two emitters**, not a second list, which would be a second new field (decision 2's constructor).
4. **The stand-in gives the trace its task's class name**, not the trace left naming `BaseTask$ArmInLine` (which fails `RuntimeOwnOperationsCompiled` at one thread, measured) and not that test's pattern widened (which would assert less than it does). P-187 keeps the arm's place in the pedigree, and the trace prints that chain. It costs one line in `nativeHelpers/runtime.java`, a file beyond the section's.
5. **The name from a static field that each task class fills in its initializer** (`BaseTask.callerClassName`, a `StackWalker`'s caller class), not a string constant (the class loader does not rewrite a constant, `MethodInstantiater.java:199-201`: an arm of a generic function printed its template's name, measured), not a class constant (not rewritten either, so it would name a class that the loader cannot make), and not `MethodHandles.lookup()` in the generated initializer, which would put names with `$` that the loader's renaming reads into generated code (not tried). The field's owner is rewritten per instance like any field owner.
6. **An arm with a `try`, a `label` or an `atomic` keeps its task**, as the probe has it, not an operand stack cleared round an arm in line (the probe's decision 6); R-322 and R-526 are the same wall for a call's later arguments.
7. **The tests**: the JUnit test with a third case, an arm with a `try` that keeps its task, as the guard of `mayRunInLine`; the numeral test with a generic place beside the plain one, since the sharing covers both (its generic case catches a second place only where both paths run, at four threads; its plain case catches it at any thread count); the pedigree test's value from the base at one thread and at four (253020 at both).
8. **The groups run over a superset of 74 files**, since the record names the probe's 21 only by their first and last; `CompilerBuiltinComponent` and `CompilerLibraryComponent` left out, since `junit.sh` removes the named components' jars from the tree's caches. The probe's own run named these 21 (its `junit.sh groups` call in the probe's worktree), each among the 74: AlsoArmThrowsJoinsCompiled, AtomicEndsArmCompiled, AtomicNestedReadsKeptCompiled, AtomicNestedViewCompiled, AtomicOwnWriteNestedCompiled, AtomicSharedReadsCompiled, AtomicTopLevelVar, CallArgumentsForkCompiled, LabelExitCompiled, LocalFunctionGenericContextCompiled, MutableTopLevelVarInLoop, NatRtTaskLink, NatRtTask, TaskArmLocalSlotLink, TaskArmLocalSlot, TryInArmRungGLink, TryInArmRungG, DrandomScheduleFreeCompiled, ForkedArgumentsStackOverflowCompiled, GroupJoinsOnJvmErrorCompiled, LocalBindingForkedNumeralCompiled (each `.test`).
9. **R-640's before on the base's code through `old-fortress.sh`**, as the section asks for twelve runs before and after; a run's count is not a timing.
10. **No step-10 list of programs to add**: the change alters no value that a program computes or prints (the pedigree, the trace, the numeral places, verified above), so no program outside the gate's list can pass because of it. Of the 39 programs of `ProjectFortress/tests/` that stopped at their run in `explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv` and are not listed, none holds an `also` group, a draw or a task trace, and none stopped on a stack overflow.
11. **The team's header comment of `BaseTask` (`:26-37`) left as written**; `armInLine`'s comment says that the task is still made wherever a fork can pay, as the header says.
12. **No closure table of an arm to share on this branch**, so the sharing that fork T1 names covers the numeral places only. On the base no expression's code makes a static table: a generic declaration's closure table is the class's, one per declaration, made in the class's static initializer (`generateGenericMethodClosureFinder`, `CodeGen.java:3930-3949`; the component's tables, `:3094-3102`, in `tabledInWrittenOrder`'s order, `:1326`), and a call at an opened size makes a fresh table at each run (`openedSizeCall`, `:9903`, its `new` at `:9970`), which rung K's fix replaces by a static table per call site. A function expression in an arm compiled twice becomes two classes, neither with static state (`forFnExpr`, `:4870-4935`): code only. Ways not taken: a general per-node registry that K's table would read, which edits `openedSizeCall`, K's declaration (fork X1); and fork T1's other way, the task's body as a static method that both paths call, since the numeral places were small. After the merge, K's per-site table in an arm compiled twice is two tables (defect 5).
13. **The compiled tests of exits and groups run once more, directly at one thread** (16 programs), since the suites and the groups run go at four threads, where most arms fork, and only at one thread does every eligible arm run in line; judged by each `.test`'s keys. One of them, `GroupJoinsOnJvmErrorCompiled`, is a test of four threads: at one thread its second arm is never forked, so it is not run, and the base prints the same line and exit code (below).

## Defects and their homes

1. **R-1461, a task made for every later arm where nothing forks**: home 1, repaired; `ArmInLineJUTest`. The gather closes it.
2. **A program's own numeral coercion in an arm compiled twice runs twice** (the probe's open point; measured on the probe's patch alone): home 1, repaired before landing; `ArmInLineNumeralOnceCompiled`. Not a defect of the base.
3. **The trace of an arm in line named the stand-in, then a generic arm's template**: home 1, repaired before landing; measured by direct runs at one thread (`RuntimeOwnOperationsCompiled`, `GenericArmTrace`). No gated test can show it: the suites run at four threads, where the top group forks. Not a defect of the base.
4. **R-640 does not reproduce at `76ef521a45`**: 12 of 12 pass before and after. Home 3's row exists; a note with the counts (`record.md`).
5. **No run shows it: rung K's per-call table at an opened size, in a later arm compiled twice, will be made twice** once K's `openedSizeTable` (the probe's `a-opened-size-table.patch:56-92`) and this change are merged: each copy keeps its own static field. A table holds the same instances, so only its cost doubles. Not on this branch; for the batch after (`forCurator`).
6. **No run shows it: a numeral place whose type names a type variable, in code held by an interface, has no place** (`genericNumeralPlace` answers false where `cw.isInterface()`, `CodeGen.java:9601`), so its coercion runs at each evaluation; read in the code, unchanged by this rung.
7. **(The skeptic's.) A later arm nested inside another later arm is compiled again, with a new task class, for each copy of the enclosing arm**, so that at one thread its task trace names the copy's class, `$task2` where the base prints `$task1`: home 3, row NEW-T-1 (`record.md`); no gated test can show the trace, since the suites run at four threads, and the class count is a cost (`SKEPTIC.md`, finding 1).

## Competing declarations

Each name that the rung adds was grepped, whole word, over `ProjectFortress/src/com/sun/fortress`, `ProjectFortress/src-one`, `ProjectFortress/tests`, `ProjectFortress/*_tests`, `Library` and `ProjectFortress/LibraryBuiltin` (`.java`, `.scala`, `.fss`, `.fsi`, `.test`): `ArmInLineJUTest`, `ArmInLineNumeralOnceCompiled`, `ArmInLinePedigreeCompiled`, `armInLine`, `childGamma`, `enterArmInLine`, `leaveArmInLine`, `ArmInLine`, `traceName`, `callerClassName`, `pushArmInLine`, `popArmInLine`, `armsInLine`, `runArmInLine`, `mayRunInLine`, `placeOf`, `readPlace`, `TASK_TRACE_NAME`, `generateTaskTraceName`. Each is found only in the rung's own files (`BaseTask.java`, `FortressTaskRunner.java`, `CodeGen.java`, `runtime.java`, `ArmInLineJUTest.java` and the two tests): no competing declaration. `src-one` holds no copy of `BaseTask`, `FortressTaskRunner` or `runtime`, so no second set needed the change.

## Commands worked out

- The run tests and their direct runs: `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh <label> ProjectFortress/compiler_tests <files>`; `cd ProjectFortress; ../bin/fortress compile compiler_tests/P.fss; FORTRESS_THREADS=1 ../bin/fortress run P`.
- A runtime class shadowed for one run, without a build: `javac -cp "$(bin/run_classpath | tail -1)" -d <dir> BaseTask.java`, then `java $JAVA_FLAGS -Dfile.encoding=UTF-8 -cp "<dir>:$(bin/run_classpath | tail -1)" com.sun.fortress.runtimeSystem.MainWrapper P` from `ProjectFortress/` (`bin/run` takes no class-path prefix).
- A `.test`'s `run_out_matches` checked on a direct run's output: `python3 -c 'import re,sys; print(bool(re.fullmatch(PATTERN, sys.stdin.read())))'`.

## Rules for the skills

- The compiled path's tasks: a later arm of a group is made a task only where `BaseTask.armInLine()` answers that it may fork; else it runs in line under a per-thread stand-in, `BaseTask$ArmInLine`, that holds the arm's pedigree place and gives the trace its task class's name. A change to how tasks are made must keep the pedigree's order: the child's gamma is taken at the group's start (the probe's first form, taken at the join, fails `DrandomScheduleFreeCompiled`). Evidence: the shadow run above.
- `nativeHelpers/runtime.printTaskTrace` reads `BaseTask.parent` through reflection (`runtime.java:71-90`): a change to how tasks are linked must keep its chain.
- The class loader rewrites a field's or method's owner per instance, but not an `ldc` constant (`MethodInstantiater.java:71-72`, `:199-201`): generated code that names an instance class must do it through an owner, not a string or class constant.

## For FACTS

See `record.md`.
