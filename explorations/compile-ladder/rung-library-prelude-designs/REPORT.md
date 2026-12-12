# Climb batch 41, rung P: the prelude's two designs in the one library

- problem: the planner's harvest of the compiler prelude, H3 (`drandom`, `drandomZZ32`) and H12 (`CONVERSE`), which the curator moved into the one library (P-187, P-188): `explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md:138`, `:240`
- spec: none: `grep -rln 'INVERSE\|CONVERSE\|drandom\|DeterministicRandom\|pedigree' Specification/ Documentation/` prints nothing; the implicit threads that a draw's place could follow are `Specification/basic/evaluation/parallelism.tex:57-86`
- precedent: the prelude's headers and bodies, `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:742-743`, `CompilerBuiltin.fss:1591-1592`, bound as the one library binds `random` (`Library/FortressLibrary.fss:4839`); the compiled pedigree, `ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java:57-111`; the thread test of `nativeHelpers/runtime.java:35`
- deviation: `drandomZZ32`'s body calls a binding private to the component, `__drandomBetween` (`Library/FortressLibrary.fss:4843-4844`), where the prelude calls an `import java` name (`CompilerBuiltin.fss:1592`); walk's pedigree is an object of its own that a task swaps while it runs an element in sequence (`interpreter/evaluator/tasks/BaseTask.java:38-64`, `:125-133`), where the compiled task keeps four fields (`runtimeSystem/BaseTask.java:63-66`); the specification's spelling: none
- historical: `Library/FortressLibrary.fsi`, `Library/FortressLibrary.fss`, `Library/FlatString.fss`, `Library/Relation.fsi`, `Library/Relation.fss`, `CompilerLibrary/FortressLibrary.fsi`, `ProjectFortress/compiler_tests/Compiled17ee.fss`, `ProjectFortress/not_passing_yet/FunctionalMethodLookup.fss`, `ProjectFortress/tests/RangeTest.fss`, `ProjectFortress/tests/SetTest.fss`, `ProjectFortress/src/com/sun/fortress/nativeHelpers/DeterministicRandom.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/tasks/BaseTask.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/tasks/FortressTaskRunner.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java`: each in the team's last commit `a874948ac`

Two launches worked this rung. The first made the four commits 080ccf9dd6, 7019d9c4ee, 873cef6244 and 4c73033bb1, ran the stages, the compiled suite's candidates and the microGPT checks, and wrote `record.md`; a restart of the machine at 02:08:46 ended it while `ant testSystem` and the team demos ran (`uptime -s` prints `2026-12-12 02:08:46`). The second verified those commits against the first launch's transcript, ran again only what the restart cut off (the three whole tracks and the demos), recorded the one defect left without a home, and wrote this report. Both launches built nothing but what is named below: the build after the Java edits (01:39, `BUILD SUCCESSFUL`), and after the restart one `ant compileAll` that compiled nothing and kept both caches folders (`Caches .../default_repository/caches kept`).

## What changed and why

1. **`INVERSE` is `CONVERSE` everywhere (P-188), commit 080ccf9dd6.** The operator that turns `a CMP b` into `b CMP a` is renamed at 46 lines: the one library's comparison traits in the api and the component, `Range`'s `FORWARD_CMP`, `FlatString`'s two `CMP` bodies, `Relation`'s flip and its two uses, `Compiled17ee`'s copy of the comparison traits, the three walk tests, and the two team files that no suite runs. Every value is kept: each renamed line computes what it computed. `git grep -nw INVERSE -- . ':!explorations'` now prints only `ProjectFortress/third_party/unicode/UnicodeData.500.txt`, where `INVERSE` names characters, and the rendered specification under `docs/` ("Sentences of the specification made false").
2. **`drandom` and `drandomZZ32` are the one library's (P-187), commit 7019d9c4ee.** Declared beside `random` at the prelude's headers (`Library/FortressLibrary.fsi:2729-2735`): `drandom(i: RR64): RR64` a `builtinPrimitive` binding of `nativeHelpers.DeterministicRandom.deterministicRandomDouble`, and `drandomZZ32(x: ZZ32): ZZ32 = __drandomBetween(0, x)`, the prelude's body, over a binding private to the component of `deterministicRandomInt` (`Library/FortressLibrary.fss:4841-4844`). The helper's Java is the team's; the two bindings are the library's 402nd and 403rd, both helpers.
3. **Walk's tasks keep the pedigree, and `drandom` runs under walk, commit 873cef6244.** On the base the helper casts the current thread to the compiled `FortressTaskRunner` (`DeterministicRandom.java:53` at 76ef521a45), so a call under walk ends the run. Now:
   - `interpreter/evaluator/tasks/BaseTask.java:38-64`: `BaseTask.Pedigree`, the compiled task's four values (depth, the next magic number, gamma, the dot product) with the compiled task's arithmetic: `primordial()` (`:51-53`), `child()`, which advances the place's gamma by one magic number and gives the child's (`:56-59`), and `makeNewRandom()` (`:61-64`).
   - Where a child takes its place: `BaseTask(BaseTask p)` takes `p.pedigree.child()` (`:77`), so a `TupleTask` (`TupleTask.java:27-28`) takes the next child's place of the task that makes it: one for each block of a `do … also do` with two or more blocks (`Evaluator.forDo`, `Evaluator.java:272-285`, unchanged), and one for each element of a tuple, an operator's operands or a call's arguments where `TupleTask.worthSpawning` judges it worth it (`Evaluator.java:371-376`). `BaseTask()` gives a task made on a walk thread, a spawned task (`SpawnTask.java:50`, made by `glue/prim/Thread.java:57`), the next child's place of the task that spawns it, and the primordial task (`Driver.java:551`, `:567`, made on the main thread) the root's (`BaseTask.java:103-112`).
   - What an element run in sequence takes: where `evalExprListParallel` runs two or more elements in sequence because `worthSpawning` judged a task not worth it, each element, the first included, runs in the next child's place, the place its task would have taken (`BaseTask.enterChildPlace`, `leaveChildPlace`, `:125-133`; `Evaluator.java:357-370`). A single element, and a single block, run in the parent's place, as walk makes no task for either (`Evaluator.java:355-356`, `:258-269`).
   - The read: walk's `FortressTaskRunner` implements a new interface of `nativeHelpers`, `TaskPedigree`, with the one method `makeNewRandom()` (`nativeHelpers/TaskPedigree.java`; `FortressTaskRunner.java:26`, `:57-59`); `DeterministicRandom.deterministicRandomDouble` keeps the team's read of the compiled task behind an `instanceof` test and reads walk's through the interface (`DeterministicRandom.java:52-63`). `nativeHelpers` names none of walk's classes, and neither the compiled `BaseTask` nor its `FortressTaskRunner` changed (fork P2).
4. **An expected-failure test of `SQCAP` between comparisons, commit 4c73033bb1** (NEW-P-1, fork P0 at its default (a)).
5. **An expected-failure test of a static parameter named `Self` with a bound,** `tests/XXXStaticParameterNamedSelf.fss` (NEW-P-3), the cause of `Compiled17ee`'s parse failure, which the rename met and did not cause.

## The tests: their failures on the base and their passes

The order of each run below is in the first launch's transcript; its times are UTC on 2026-12-12.

**The three renamed walk tests and the two walk `drandom` tests, on the base's code, before any library edit** (01:29:17; the rename at 01:30:34, the first library edit):

    echo "Expected failure: the harness reports each of the five tests failed (FAILURES!!!, 5 failures): ExclusionRemainderRungH, RangeTest and SetTest with 'CONVERSE is undefined'; DrandomScheduleFreeWalk and DrandomRangeWalk with 'drandomZZ32 is undefined'"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/$S/h-base ProjectFortress/tests/ExclusionRemainderRungH.fss ProjectFortress/tests/RangeTest.fss ProjectFortress/tests/SetTest.fss ProjectFortress/tests/DrandomScheduleFreeWalk.fss ProjectFortress/tests/DrandomRangeWalk.fss

    tmp/rung-library-prelude-designs/h-base/tests/RangeTest.fss:33:21-27:
        Operator prefix CONVERSE is not defined.
    tmp/rung-library-prelude-designs/h-base/tests/DrandomScheduleFreeWalk.fss:6:17-26:
        Variable drandomZZ32 is not defined.
    Tests run: 5,  Failures: 5,  Errors: 0

`DrandomRangeWalk` failed another way in that run, 'Syntax Error' at `:9:33`: its block wrote `drandomZZ32(1000) + SUM[j <- 0#40] drandomZZ32(1000)`, a reduction as an unparenthesized operand. Parenthesized, the next run (01:29:36) stopped at the parse again, 'Equality testing expressions should be parenthesized.' at `:19:3-65`, the nested tuple binding `((x, y), z) = ((…, …), …)`; written as a flat triple, the run of 01:29:47 failed as expected, 'Variable drandomZZ32 is not defined.' at six places, `Tests run: 1,  Failures: 1`.

**The two one-library tests, on the base's code** (01:29:59, through `junit.sh` in one JVM):

    echo "Expected failure: the harness reports FAILURES!!! with the three tests red: OneLibraryComparisonConverse's link and run with 'CONVERSE is not defined' (static errors at link), OneLibraryRunDrandomScheduleFreeLink and OneLibraryRunDrandomScheduleFree with 'drandomZZ32 is not defined' and 'drandom is not defined'"
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/one_library_tests OneLibraryComparisonConverse.test OneLibraryRunDrandomScheduleFreeLink.test OneLibraryRunDrandomScheduleFree.test

    ProjectFortress/one_library_tests/OneLibraryComparisonConverse.fss:7:10-16:
        Operator prefix CONVERSE is not defined.
    ProjectFortress/one_library_tests/OneLibraryRunDrandomScheduleFree.fss:15:13-18:
        Variable drandom is not defined.
    Tests run: 5,  Failures: 5,  Errors: 0

**`drandom` under walk with the library's declarations and the helper as the team wrote it** (01:39:06, the Java edits made in the source but not yet built):

    echo "Expected failure: with drandom declared and the helper as the team wrote it, the harness reports both walk tests failed, each at its first draw with a ClassCastException: walk's task runner is not the compiled FortressTaskRunner"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/$S/h-mid ProjectFortress/tests/DrandomScheduleFreeWalk.fss ProjectFortress/tests/DrandomRangeWalk.fss

    com.sun.fortress.exceptions.ProgramError: com.sun.fortress.exceptions.ProgramError: Library/FortressLibrary.fss:4842:30-50:
    Wrapped exception java.lang.ClassCastException: class com.sun.fortress.interpreter.evaluator.tasks.FortressTaskRunner cannot be cast to class com.sun.fortress.runtimeSystem.FortressTaskRunner

**`DrandomSpawnWalk`, on the old code** (01:41:49, through `old-fortress.sh` under walk at `FORTRESS_THREADS=4`, judged as the harness judges a walk test):

    echo "Expected failure: on the old code walk refuses DrandomSpawnWalk before the run, 'Variable drandomZZ32 is not defined.', and exits non-zero"
    FORTRESS_THREADS=4 explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base41 <tree>/tmp/rung-library-prelude-designs/old-caches DrandomSpawnWalk.fss

    .../spawn-old/DrandomSpawnWalk.fss:6:16-25:
        Variable drandomZZ32 is not defined.
    rc=255

This test is beyond the section: the first launch wrote it after the build of walk's pedigree (01:39:30), to hold the spawned task's place, which `BaseTask()` now gives; its failure on the base is the old code's run above (`worktrees.md`'s way for a tree that holds the fix), not a harness run before the build. Its deliberate break below shows it red against code that gives a spawned task the root's place.

**The passes, on the final code** (the code of 873cef6244; 4c73033bb1 adds only a test):

- Walk, through the harness at four threads (01:46:17): `harness-one.sh $PWD/$S/h-ped` over `DrandomScheduleFreeWalk`, `DrandomRangeWalk`, `DrandomSpawnWalk`, `ExclusionRemainderRungH`, `RangeTest`, `SetTest`: `OK (6 tests)`.
- Walk, directly (01:44:21, and the three renamed tests at 02:15 after the restart): `FORTRESS_THREADS=1` and `=4 ../bin/fortress tests/<T>.fss`: `DrandomScheduleFreeWalk FORTRESS_THREADS=1 exit=0`, `=4 exit=0`, the same for `DrandomRangeWalk` and `DrandomSpawnWalk`, each with no output; `ExclusionRemainderRungH`, `RangeTest` and `SetTest` at `FORTRESS_THREADS=1`, `exit=0`, no `fail` in their output.
- Compiled under the one library, through `junit.sh` with `OneLibraryComponents.test` first (01:47:44, after the Java change and the library order): `. run ProjectFortress/one_library_tests/OneLibraryComparisonConverse (1781ms) PASS`, `. run ProjectFortress/one_library_tests/OneLibraryRunDrandomScheduleFree (2107ms) PASS`, `OK (19 tests)`; directly, `FORTRESS_THREADS=1` and `=4 FORTRESS_LIBRARY=one ../bin/fortress run <P>`: `OneLibraryRunDrandomScheduleFree FORTRESS_THREADS=1: PASS  exit=0`, `=4: PASS  exit=0`, and the same for `OneLibraryComparisonConverse`.
- Compiled under the prelude, after the Java change: `junit.sh prelude-drandom ProjectFortress/compiler_tests DrandomScheduleFreeCompiled.test`: `OK (2 tests)`; `other_compiler_tests/TestDrandom.test`: `OK (2 tests)`; directly, `DrandomScheduleFreeCompiled (prelude) FORTRESS_THREADS=1: PASS` and `=4: PASS`.
- `Compiled17ee`, through the harness with a scratch `.test` (`compile`), on the base (01:30:16) and after the rename (01:31:09): 'Syntax Error' at `Compiled17ee.fss:21:22` both times, `Tests run: 1,  Failures: 1`: the file does not parse before or after, at a line the rename does not touch (NEW-P-3).

**The expected-failure test of NEW-P-3,** with no fix, beside a scratch copy whose parameter is named `T`, which runs clean (03:15:37, the second launch, after the whole tracks and the demos):

    echo "Expected failure: the harness reports XXXStaticParameterNamedSelf green as an expected failure (Saw expected exception, a Syntax Error at the parse of line 5), and the scratch copy with the parameter named T red (Missing expected failure), since it runs clean"
    harness-one.sh $PWD/$S/h-self ProjectFortress/tests/XXXStaticParameterNamedSelf.fss $S/self-t/XXXStaticParameterNamedT.fss
    . interpret tmp/rung-library-prelude-designs/h-self/tests/XXXStaticParameterNamedSelf com.sun.fortress.exceptions.ProgramError: nulltmp/rung-library-prelude-designs/h-self/tests/XXXStaticParameterNamedSelf.fss:5:14:
     OK Saw expected exception
    . interpret tmp/rung-library-prelude-designs/h-self/tests/XXXStaticParameterNamedT
     Missing expected failure

and compiled, `cd ProjectFortress && ../bin/fortress compile tests/XXXStaticParameterNamedSelf.fss`: `XXXStaticParameterNamedSelf.fss:5:14:`, `Syntax Error`, `compile rc=255`.

**The expected-failure test of NEW-P-1, the rung's first `XXX` test,** green as it is and red on a deliberate fix (01:53:55, 01:54:25):

    echo "Expected failure: the harness reports the XXX test as an expected failure (OK, 1 test): walk finds no SQCAP for two comparisons when the first assert runs"
    harness-one.sh $PWD/$S/h-xxx ProjectFortress/tests/XXXComparisonSqcapWalk.fss
     OK Saw expected exception
    OK (1 test)

    echo "Expected: with SQCAP declared on two comparisons for this one run, the harness reports the XXX test red (FAILURES!!!, 1 failure), since the program runs clean"
    harness-one.sh $PWD/$S/h-xxx $S/xxx-fix/XXXComparisonSqcapWalk.fss     # the test with opr SQCAP(a: Comparison, b: Comparison): Comparison = a SYMMETRIC_PARTIAL b
     Missing expected failure
    Tests run: 1,  Failures: 1,  Errors: 0

**Two deliberate breaks of walk's pedigree** (01:45:11; each class compiled into a scratch folder and run first on the class path, the tree's build untouched): A, the sequential path of `evalExprListParallel` as on the base, every element in the parent's place; B, a spawned task at the root's place.

    variant A DrandomScheduleFreeWalk FORTRESS_THREADS=1 exit=1 FAIL: a ZZ32: 4072950 =/= a ZZ32: 4093851; the sum of the tree's draws
    variant A DrandomScheduleFreeWalk FORTRESS_THREADS=4 exit=1 FAIL: a ZZ32: 4059829 =/= a ZZ32: 4093851; the sum of the tree's draws
    variant A DrandomRangeWalk FORTRESS_THREADS=4 exit=1 FAIL: a ZZ32: 490200 =/= a ZZ32: 489792; the sum of a draw at each index of 0#1000
    variant B DrandomSpawnWalk FORTRESS_THREADS=1 exit=1 FAIL: a ZZ32: 691653 =/= a ZZ32: 775317; the first spawned thread's draw

Under A the sum differs between one thread and four: without the child's place, a draw depends on whether `worthSpawning` let a task be made, that is on the schedule.

## Where the fix belongs, and the precedent search

- The rename is the library's text and its tests' (`library.md`, "Designing a change"); the prelude already spells `CONVERSE` (`CompilerBuiltin.fsi:670-673`, `.fss:1442-1444`), so no file of the compiler's own changes.
- The declarations follow the prelude's headers and bodies (`CompilerBuiltin.fsi:742-743`, `.fss:1591-1592`) and the one library's form for a native, a `builtinPrimitive` binding of a helper (`random`, `FortressLibrary.fss:4839`; `library.md`, "Designing a change"). The private two-argument binding follows the component's own helpers that its api does not export, as `__arr1` (`FortressLibrary.fss:2507`).
- The pedigree under walk belongs to walk's tasks (`interpreter/evaluator/tasks/`), where the compiled path keeps it in its `BaseTask` (`runtimeSystem/BaseTask.java:57-111`); walk's fork sites are two, `forDo` and `evalExprListParallel` (`Evaluator.java:288`, `:379`, every `invokeAll` under `interpreter/`), and every other parallel evaluation goes through the second (`LHSToLValue.java:49`, `Evaluator.java:761`, `:1049`, `:1230-1236`, `:1299`, `:1332`, `:1665`, and a tuple's elements at `:1750`). The helper's read follows `runtime.abort`'s test of the thread (`nativeHelpers/runtime.java:35`).
- No precedent repaired the same defect: the prelude's `drandom` never ran under walk, and no other helper reads a task.

## What the specification settles

Nothing of the rung: the specification names neither `INVERSE`, `CONVERSE`, `SQCAP` between comparisons, nor `drandom` (the grep of the provenance lines). Its implicit threads (`parallelism.tex:57-86`) say which constructs make a group of threads, every element of a tuple and every argument of a call among them; they define no random draw, so they do not say whose tree places a draw (NEW-P-2).

## Old against new

- `not_passing_yet/FunctionalMethodLookup.fss` under walk, old and new (01:31:18): both `rc=1`, the same refusal at load, 'Invalid overloading of EQL in TotalComp', before the renamed lines run.
- A probe of `Relation`'s flip (02:01:09), `CONVERSE rel`, `rel.symmetricClosure()` and its `isSymmetric()`, with `INVERSE` on the old code and `CONVERSE` on the new: the same three lines, `converse: Relation {0|->{1}, 1|->{2}, 2|->{3}, 3|->{4}}`, `symmetric closure: Relation {0|->{1}, 1|->{0,2}, 2|->{1,3}, 3|->{2,4}, 4|->{3}}`, `is symmetric: true`, both `exit=0`.
- The team's `library_tests/ComparisonTest1.fss`, compiled with `FORTRESS_LIBRARY=one` and a private copy of the tree's `caches-one` (`FORTRESS_CACHES=$S/ct1-caches-base ../bin/fortress compile library_tests/ComparisonTest1.fss`): on the base, `File ComparisonTest1.fss has 8 errors.`, each 'Operator prefix CONVERSE is not defined.' at `:89-92`; after the rename, `File ComparisonTest1.fss has 16 errors.`, the first

      ProjectFortress/library_tests/ComparisonTest1.fss:72:10:
          Could not check call to operator SQCAP
          - (Just[\T\], Just[\T\])->Maybe[\T\] is not applicable to an argument of type (Unordered, Unordered).

  and none at `CONVERSE`. `SQCAP` is the one name it still lacks (NEW-P-1).

## Sentences of the specification made false

- `Specification/appendices/changes.tex:5112`, "373 of the 401 bindings of \library\ name a helper": true on the base (a count by the method of F-32 prints `helper 373 glue 28 total 401` at 76ef521a45) and false after: `helper 375 glue 28 total 403`. After: "375 of the 403 bindings". With it, the list of `:5145-5146`, "the functions \VAR{abort}, \VAR{printTaskTrace}, \VAR{char}, \VAR{fromRawBits}, \VAR{nanoTime}, \VAR{random} and \VAR{match}", omits `drandom` and the private binding under `drandomZZ32`; after: "… \VAR{nanoTime}, \VAR{random}, \VAR{drandom} and \VAR{match}, with the private function under \VAR{drandomZZ32}, …". The gather corrects both.
- The rendered revised edition, `docs/specification/revival/default-libraries.html:46`, says that its chapter 29 lists `Library/FortressLibrary.fsi` "as the specification's build makes it"; its listing shows `INVERSE` at `:370`, `:393`, `:510`, `:566`, `:615`, `:683` and no `drandom`, which the next rendering changes. The team's edition, `docs/specification/default-libraries.html`, is the Working Draft of February 2011 and stays.
- No ledger row closes, so no `~<row>` line applies.

## The stages

Both ran once, on 873cef6244, the final code (4c73033bb1 adds a test only), after the build of 01:39, with the base's commands of the brief into `tmp/rung-library-prelude-designs/`.

- The count: `diff explorations/compile-ladder/climb-batch-40b/gate/checker-count.txt tmp/rung-library-prelude-designs/checker-count-postedit.txt` prints nothing: every api 0, `#total 0`, `#crash none`, the same as the last landed gate's.
- The distance: `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-40b/gate/distance.txt tmp/rung-library-prelude-designs/distance-postedit.txt` prints `DISTANCE SAME   0`; `dist-post/errors.tsv` holds only its header, as `explorations/compile-ladder/gate/distance-sites.tsv` does: no site moved. Its `#total 0`, `#crash none`, `#seconds 173 FortressLibrary 123`.

## The interpreter's suite on the compiled path

The list `tmp/rung-library-prelude-designs/suite-list.tsv` held the six programs of `ProjectFortress/tests/` that the rename or `drandom` could make pass and that `explorations/compile-ladder/gate/suite-compiled.tsv` does not hold, each under both libraries; `explorations/coordinator/tools/suite-compiled/run.sh <list> - tmp/…/suite tmp/…/suite-out` on 4c73033bb1 (01:55):

    LISTED	12	PASS 0	FAIL 12	LEAVES 0	GONE 0
    FAIL	one	tests/ExclusionRemainderRungH.fss	compile exit 1: Exception in thread "main" com.sun.fortress.exceptions.CompilerError:
    FAIL	one	tests/DrandomScheduleFreeWalk.fss	run exit 1: FAIL: a ZZ32: 4114035 =/= a ZZ32: 4093851; the sum of the tree's draws
    FAIL	one	tests/DrandomRangeWalk.fss	run exit 1: FAIL: a ZZ32: 502372 =/= a ZZ32: 489792; the sum of a draw at each index of 0#1000

None passes, so the gate's list gains none. The renamed three stop where they stopped on 2026-11-24 (`suite-compiled-2026-11-24/programs.tsv`), at walls the rename does not reach: 'Can't compile ArrayElements' at `ExclusionRemainderRungH.fss:93` and `SetTest.fss:61` under the one library, `ImmutableArray is undefined.` in `CovariantCollection.fsi` under the prelude, a `NoSuchMethodError` on `Union$RTTIc.factory` in `RangeTest`'s run; `DrandomSpawnWalk` at 'Can't compile Spawn'. The two `drandom` programs compile and run on both libraries and assert walk's values, which the compiled path does not draw (NEW-P-2).

## The whole tracks, the demos and the model

Run once each on 4c73033bb1 (the code of 873cef6244), one after another under `nice -n 19`, after the restart, in one detached loop, `for t in testSystem testQuick testOneLibrary; do ant $t; done`, then the demos:

- `ant testSystem` (02:14:54): `BUILD SUCCESSFUL`, `Total time: 6 minutes 51 seconds`; its four shards `Tests run: 270`, `253`, `266`, `253`, each `Failures: 0, Errors: 0`: 1,042 tests.
- `ant testQuick` (02:21:46): `BUILD SUCCESSFUL`, `Total time: 15 minutes 7 seconds`; compiler `Tests run: 2094, Failures: 0, Errors: 0`, othercompiler `263`, library `86`, each with no failure.
- `ant testOneLibrary` (02:36:54): `BUILD SUCCESSFUL`, `Total time: 8 minutes 30 seconds`; `Tests run: 225, Failures: 0, Errors: 0`.
- The team demos under walk, by the driver of `rung-team-demos/REPORT.md`, "Commands worked out", `bash run-demos.sh tmp/demos2` (02:45:24 to 03:15:27): `demos: 52 run, 52 reached their end`.

- MicroGPT's quick checks under walk, `explorations/coordinator/tools/mg-run.sh <tree>/tmp/mg p`, on 4c73033bb1 (02:00:50): `VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS` for each of the three, `rc=0 secs=35 MicroGptFlatQuick`, `rc=0 secs=46 MicroGptAplQuick`, `rc=0 secs=26 MicroGptQuick`, `all 3: secs=107 passed=3 of 3`. No model line changed.

## Points to report

- **Each line renamed, by file, before and after.** The team's lines are those of every file but `ExclusionRemainderRungH.fss`: `git blame` gives each of them to the team's history (the conversion's boundary commit `5a68404fdf`, 2012-07-19), and `ExclusionRemainderRungH.fss:42` to the revival's `952892a00fc`.
  - `CompilerLibrary/FortressLibrary.fsi:119`: `abstract opr INVERSE(self): Comparison` → `abstract opr CONVERSE(self): Comparison`
  - `CompilerLibrary/FortressLibrary.fsi:127`: `opr INVERSE(self): Comparison` → `opr CONVERSE(self): Comparison`
  - `CompilerLibrary/FortressLibrary.fsi:142`: `abstract opr INVERSE(self): TotalComparison` → `abstract opr CONVERSE(self): TotalComparison`
  - `CompilerLibrary/FortressLibrary.fsi:153`: `opr INVERSE(self): TotalComparison` → `opr CONVERSE(self): TotalComparison`
  - `CompilerLibrary/FortressLibrary.fsi:163`: `opr INVERSE(self): TotalComparison` → `opr CONVERSE(self): TotalComparison`
  - `CompilerLibrary/FortressLibrary.fsi:174`: `opr INVERSE(self): TotalComparison` → `opr CONVERSE(self): TotalComparison`
  - `Library/FlatString.fss:75`: `opr CMP(self, other:String):TotalComparison = INVERSE (other CMP self)` → `opr CMP(self, other:String):TotalComparison = CONVERSE (other CMP self)`
  - `Library/FlatString.fss:78`: `opr CASE_INSENSITIVE_CMP(self, other:String): TotalComparison = INVERSE (other CASE_INSENSITIVE_CMP self)` → `opr CASE_INSENSITIVE_CMP(self, other:String): TotalComparison = CONVERSE (other CASE_INSENSITIVE_CMP self)`
  - `Library/FortressLibrary.fsi:109`: `abstract opr INVERSE(self): Comparison` → `abstract opr CONVERSE(self): Comparison`
  - `Library/FortressLibrary.fsi:117`: `opr INVERSE(self): Comparison` → `opr CONVERSE(self): Comparison`
  - `Library/FortressLibrary.fsi:140`: `abstract opr INVERSE(self): TotalComparison` → `abstract opr CONVERSE(self): TotalComparison`
  - `Library/FortressLibrary.fsi:151`: `opr INVERSE(self): TotalComparison` → `opr CONVERSE(self): TotalComparison`
  - `Library/FortressLibrary.fsi:161`: `opr INVERSE(self): TotalComparison` → `opr CONVERSE(self): TotalComparison`
  - `Library/FortressLibrary.fsi:174`: `opr INVERSE(self): TotalComparison` → `opr CONVERSE(self): TotalComparison`
  - `Library/FortressLibrary.fss:147`: `opr INVERSE(self): Comparison` → `opr CONVERSE(self): Comparison`
  - `Library/FortressLibrary.fss:157`: `opr INVERSE(self): Comparison = Unordered` → `opr CONVERSE(self): Comparison = Unordered`
  - `Library/FortressLibrary.fss:182`: `opr INVERSE(self): TotalComparison` → `opr CONVERSE(self): TotalComparison`
  - `Library/FortressLibrary.fss:194`: `opr INVERSE(self): TotalComparison = GreaterThan` → `opr CONVERSE(self): TotalComparison = GreaterThan`
  - `Library/FortressLibrary.fss:205`: `opr INVERSE(self): TotalComparison = LessThan` → `opr CONVERSE(self): TotalComparison = LessThan`
  - `Library/FortressLibrary.fss:211`: `opr CMP(self, other:TotalComparison): TotalComparison = INVERSE other` → `opr CMP(self, other:TotalComparison): TotalComparison = CONVERSE other`
  - `Library/FortressLibrary.fss:219`: `opr INVERSE(self): TotalComparison = EqualTo` → `opr CONVERSE(self): TotalComparison = EqualTo`
  - `Library/FortressLibrary.fss:4456`: `opr FORWARD_CMP(self, other: Range[\I\]): Comparison = INVERSE (other FORWARD_CMP self)` → `opr FORWARD_CMP(self, other: Range[\I\]): Comparison = CONVERSE (other FORWARD_CMP self)`
  - `Library/Relation.fsi:24`: `opr INVERSE(self): Relation[\T\]` → `opr CONVERSE(self): Relation[\T\]`
  - `Library/Relation.fss:43`: `opr INVERSE(self): Relation[\T\] =` → `opr CONVERSE(self): Relation[\T\] =`
  - `Library/Relation.fss:46`: `opr INVERSE(self): Relation[\T\] =` → `opr CONVERSE(self): Relation[\T\] =`
  - `Library/Relation.fss:109`: `self UNION (INVERSE self)` → `self UNION (CONVERSE self)`
  - `Library/Relation.fss:246`: `println ("Inverse is " || INVERSE rel)` → `println ("Inverse is " || CONVERSE rel)`
  - `ProjectFortress/compiler_tests/Compiled17ee.fss:42`: `opr INVERSE(self): Comparison` → `opr CONVERSE(self): Comparison`
  - `ProjectFortress/compiler_tests/Compiled17ee.fss:52`: `opr INVERSE(self): Comparison = Unordered` → `opr CONVERSE(self): Comparison = Unordered`
  - `ProjectFortress/compiler_tests/Compiled17ee.fss:69`: `opr INVERSE(self): TotalComparison` → `opr CONVERSE(self): TotalComparison`
  - `ProjectFortress/compiler_tests/Compiled17ee.fss:81`: `opr INVERSE(self): TotalComparison = GreaterThan` → `opr CONVERSE(self): TotalComparison = GreaterThan`
  - `ProjectFortress/compiler_tests/Compiled17ee.fss:92`: `opr INVERSE(self): TotalComparison = LessThan` → `opr CONVERSE(self): TotalComparison = LessThan`
  - `ProjectFortress/compiler_tests/Compiled17ee.fss:98`: `opr CMP(self, other:TotalComparison): TotalComparison = INVERSE other` → `opr CMP(self, other:TotalComparison): TotalComparison = CONVERSE other`
  - `ProjectFortress/compiler_tests/Compiled17ee.fss:104`: `opr INVERSE(self): TotalComparison = EqualTo` → `opr CONVERSE(self): TotalComparison = EqualTo`
  - `ProjectFortress/not_passing_yet/FunctionalMethodLookup.fss:23`: `opr INVERSE(self): Comp` → `opr CONVERSE(self): Comp`
  - `ProjectFortress/not_passing_yet/FunctionalMethodLookup.fss:35`: `opr INVERSE(self): Comp = Unord` → `opr CONVERSE(self): Comp = Unord`
  - `ProjectFortress/not_passing_yet/FunctionalMethodLookup.fss:54`: `opr INVERSE(self): TotalComp` → `opr CONVERSE(self): TotalComp`
  - `ProjectFortress/not_passing_yet/FunctionalMethodLookup.fss:67`: `opr INVERSE(self): TotalComp = GreaterTh` → `opr CONVERSE(self): TotalComp = GreaterTh`
  - `ProjectFortress/not_passing_yet/FunctionalMethodLookup.fss:79`: `opr INVERSE(self): TotalComp = LessTh` → `opr CONVERSE(self): TotalComp = LessTh`
  - `ProjectFortress/not_passing_yet/FunctionalMethodLookup.fss:88`: `opr CMP(self, other:Comp): Comp = INVERSE other` → `opr CMP(self, other:Comp): Comp = CONVERSE other`
  - `ProjectFortress/not_passing_yet/FunctionalMethodLookup.fss:93`: `opr INVERSE(self): TotalComp = EqTo` → `opr CONVERSE(self): TotalComp = EqTo`
  - `ProjectFortress/tests/ExclusionRemainderRungH.fss:42`: `assert(INVERSE LessThan, GreaterThan, "today's value: INVERSE LessThan")` → `assert(CONVERSE LessThan, GreaterThan, "today's value: CONVERSE LessThan")`
  - `ProjectFortress/tests/ExclusionRemainderRungH.fss:43`: `assert(INVERSE EqualTo, EqualTo, "today's value: INVERSE EqualTo")` → `assert(CONVERSE EqualTo, EqualTo, "today's value: CONVERSE EqualTo")`
  - `ProjectFortress/tests/ExclusionRemainderRungH.fss:44`: `assert(INVERSE GreaterThan, LessThan, "today's value: INVERSE GreaterThan")` → `assert(CONVERSE GreaterThan, LessThan, "today's value: CONVERSE GreaterThan")`
  - `ProjectFortress/tests/RangeTest.fss:33`: `assert(b CMP a, INVERSE expect, "InvComp ", a, " and ", b)` → `assert(b CMP a, CONVERSE expect, "InvComp ", a, " and ", b)`
  - `ProjectFortress/tests/SetTest.fss:18`: `assert(b SETCMP a, INVERSE c, " inverse set comparison")` → `assert(b SETCMP a, CONVERSE c, " inverse set comparison")`
- **`ComparisonTest1` compiled on the one library:** on the base, 8 errors, 'Operator prefix CONVERSE is not defined.' at `:89-92`; after, 16 errors, all `SQCAP` between two comparisons at `:72-87`, the first 'Could not check call to operator SQCAP' at `:72:10`; the name it still lacks is `SQCAP` (NEW-P-1; "Old against new").
- **The declarations as made:** `Library/FortressLibrary.fsi:2729-2735`, a doc comment and `drandom(i: RR64): RR64`, `drandomZZ32(x: ZZ32): ZZ32`; `Library/FortressLibrary.fss:4841-4844`, `drandom(i: RR64): RR64 = builtinPrimitive("com.sun.fortress.nativeHelpers.DeterministicRandom.deterministicRandomDouble")`, `drandomZZ32(x: ZZ32): ZZ32 = __drandomBetween(0, x)`, `__drandomBetween(least: ZZ32, exclusiveMax: ZZ32): ZZ32 = builtinPrimitive("com.sun.fortress.nativeHelpers.DeterministicRandom.deterministicRandomInt")`. The helper's change: `DeterministicRandom.java:52-63`, the read behind an `instanceof` test of the compiled `FortressTaskRunner`, and walk's through `TaskPedigree` (`nativeHelpers/TaskPedigree.java`, new).
- **Walk's pedigree as made, by file and member:** "What changed and why", item 3: `BaseTask.Pedigree` (`BaseTask.java:38-64`), `BaseTask(BaseTask)` (`:77`, where a child takes its place, every `TupleTask`), `BaseTask()` (`:103-112`, a spawned task the next child's place of its spawner, the primordial task the root's), `enterChildPlace` and `leaveChildPlace` (`:125-133`, what an element run in sequence takes: the next child's place), `Evaluator.evalExprListParallel` (`:357-370`), `FortressTaskRunner` (`:26`, `:57-59`). A block of a `do … also do` of two or more blocks is always a task, so a block takes a child's place; a lone block or element stays in its parent's place.
- **Each test, failing on the base and passing after, on each path, at one thread and at four:** "The tests". In a table:

  | test | path | on the base | after, one thread | after, four threads |
  |---|---|---|---|---|
  | `tests/ExclusionRemainderRungH`, `RangeTest`, `SetTest` | walk | harness, red: 'Operator prefix CONVERSE is not defined.' | direct, `exit=0` each | harness, `OK (6 tests)` with the three below |
  | `tests/DrandomScheduleFreeWalk`, `DrandomRangeWalk` | walk | harness, red: 'Variable drandomZZ32 is not defined.' | direct, `exit=0` each | direct, `exit=0`; harness, `OK (6 tests)` |
  | `tests/DrandomSpawnWalk` | walk | old code by `old-fortress.sh` at four threads, `rc=255`: 'Variable drandomZZ32 is not defined.' | direct, `exit=0` | direct, `exit=0`; harness, `OK (6 tests)` |
  | `one_library_tests/OneLibraryComparisonConverse` | compiled, one library | `junit.sh`, red: 'Operator prefix CONVERSE is not defined.' at link | `run`, `PASS exit=0` | `run`, `PASS exit=0`; `junit.sh`, `OK (19 tests)` |
  | `one_library_tests/OneLibraryRunDrandomScheduleFree` and its `Link` | compiled, one library | `junit.sh`, red: 'Variable drandomZZ32 is not defined.', 'Variable drandom is not defined.' | `run`, `PASS exit=0` | `run`, `PASS exit=0`; `junit.sh`, `OK (19 tests)` |
  | `compiler_tests/DrandomScheduleFreeCompiled`, `other_compiler_tests/TestDrandom` (the team's) | compiled, prelude | passing; the rung changes the helper they run | `run`, `PASS` | `run`, `PASS`; `junit.sh`, `OK (2 tests)` each |
  | `tests/XXXComparisonSqcapWalk` | walk | no fix: green as an expected failure | direct, `exit=1`, 'Failed to find any matching overload, args = (LessThan,LessThan)' | harness, `OK Saw expected exception` |
  | `tests/XXXStaticParameterNamedSelf` | walk; the parse both paths share | no fix: green as an expected failure | `fortress compile`, `Syntax Error` at `:5:14`, `rc=255` | harness, `OK Saw expected exception` |
- **The team's schedule-free sum under walk:** 4093851 (`tests/DrandomScheduleFreeWalk`, the program of `compiler_tests/DrandomScheduleFreeCompiled`), beside the compiled 4114035 under either library; the same at one thread and at four on each path. Filed as NEW-P-2 (fork R1).
- **The count's and the distance's tables:** the same as the last landed gate's ("The stages").
- **Each open row that cites a file the rung edited, beyond the section's, and why it stays** (P-180; fork X3). None concerns the comparison's flip, `drandom` or walk's pedigree, and none is in the section, so each stays for the change that takes its own subject:
  - `Library/FortressLibrary.fsi` (51 rows): 147, 1347, 300, 343, 1275, 145, 214, 225, 249, 255, 465, 383, 429, 700, 792, 797, 1115, 330, 880, 1000, 1092, 1277, 100, 661, 35, 53, 58, 224, 254, 292, 293, 466, 729, 798, 1161, 1183, 1184, 1276, 1342, 138, 141, 965, 75, 305, 314, 316, 344, 1159, 1273, 1346, 162. Of these only R-255 cites a line inside an edited region (`:180`, the end of the comparison traits): a comparison of two scalars is a `Boolean`, not APL's 0 or 1, a design limit of the APL program's vocabulary. R-700 is `random`'s own source, `LinearCongruential`, which `drandom` does not use.
  - `Library/FortressLibrary.fss` (66 rows): 25, 747, 1077, 357, 928, 30, 37, 735, 785, 807, 923, 381, 525, 797, 174, 189, 330, 440, 462, 795, 1000, 1148, 1152, 1232, 100, 160, 221, 436, 458, 609, 661, 716, 53, 54, 56, 58, 150, 169, 170, 246, 281, 294, 729, 1161, 1356, 1435, 192, 369, 374, 913, 914, 1207, 463, 1209, 75, 76, 339, 1159, 120, 123, 162, 639, 986, 298, 299, 1079. Only R-462 cites a line inside an edited region (`:167-168`): `TotalComparison`'s `<` and `CMP` against `Unordered` disagree between walk's library and the prelude, a change of bodies beside the renamed ones, not a name; it also cites `tests/ExclusionRemainderRungH.fss`, whose renamed lines assert `CONVERSE`'s values only. R-986 (a demo's random data) is `random`'s, not `drandom`'s. R-609 and R-1435 are rungs G's and K's.
  - `Library/FlatString.fss` (5 rows): 138, 141, 912, 913, 914, on a string's search, split, size by Java's 16-bit units and its order; R-913 cites `:85-86`, the order of `CMP` by 16-bit units, which the flip at `:75` keeps.
  - `CompilerLibrary/FortressLibrary.fsi` (1 row): R-1346, a checker message at a generic operator's call; the file is dead.
  - `interpreter/evaluator/Evaluator.java` (9 rows): 144, 29, 919, 1318, 50, 480, 1164, 1085, 1462. R-1462 is the one on walk's forks: walk makes every block of a `do … also do` a task with no `worthSpawning` test. It stays (its repair is a cost of walk, which the rung does not take), and the rung gives it a note: a fix that runs a block in sequence must run it in the child's place its task would take (`record.md`). The others are other constructs' evaluation.
  - `interpreter/evaluator/tasks/BaseTask.java` (1 row): R-1461, the compiled group's cost, which `ledger.py find --cites` matches by the file's name alone; rung T's.
  - `ProjectFortress/tests/ExclusionRemainderRungH.fss` (1 row): R-462, above.
- **Each sentence of the specification made false, before and after:** "Sentences of the specification made false".

## Decisions

1. **The rename's reach: every file that names the operator outside the compiler's own, the two that no suite runs among them,** by the curator's "everywhere" (P-188), and `Relation`'s flip with the comparisons', the converse relation being mathematics' own word. Kept: the `INVERSE` of `UnicodeData.500.txt`, which names characters, and the printed label "Inverse is " of `Relation.fss:246`, a text of the component's own test function, not the operator. Way not taken: leaving the two unrun team files or `Relation` as they were, which "everywhere" excludes.
2. **`drandomZZ32` over a private binding of the team's two-argument helper,** `__drandomBetween(0, x)` (the prelude's `jDeterministicRandomInt(0, x)`), so the one library draws what the prelude draws and no Java changes for it. Ways not taken: a new one-argument helper in `DeterministicRandom` (fork P2's other form), a Java edit for no gain; `narrow |\drandom(x)/|`, `randomZZ32`'s own form (`FortressLibrary.fss:4840`), which leaves the prelude's body.
3. **Walk's pedigree as an object that a task swaps while it runs an element in sequence** (`enterChildPlace`, `leaveChildPlace`), so the element runs on its own task with that task's transaction, and every fork the element makes numbers from the child's place. Ways not taken: a stand-in task for each element (as rung T's compiled stand-in), which walk's `TupleTask` would make in full and run in line, changing the current task and its transaction for nothing a draw needs; a `TupleTask` made for every element whatever `worthSpawning` says, which changes walk's cost.
4. **The interface on walk's task runner, not on its task:** `DeterministicRandom` holds only the current thread, and walk's current task is reached through its thread (`FortressTaskRunner.task()`); an interface on the task would need a reference from `nativeHelpers` to walk's runner to find it. Way not taken: a glue class for walk (fork P2's way not taken), which only walk runs.
5. **A spawned task takes the next child's place of its spawner,** read in `BaseTask()` from the current thread, as every other child takes its maker's; without it every spawned task drew the root's numbers (variant B: both spawned threads and the spawner draw 691653). Way not taken: the root's place for a spawned task, as the code had it.
6. **The walk tests' values are those of `FORTRESS_THREADS=1` on the fixed code** (the section), and `DrandomRangeWalk` asserts after all its draws: each call of two or more arguments takes child places under walk, an `assert` among them, so an `assert` between two draws moves the second: with the check of the sum between the sum and the tuple, the tuple drew 720, 596772 and 845; with every check after the draws, 129, 367523 and 685, at one thread and at four alike (the first launch's probes of 01:42:59 and 01:43:34). Way not taken: assertions between the draws, whose values would then pin the asserts' own places.
7. **NEW-P-1 recorded as an `XXX` walk test and a row** (home 2): the team's later name of the operation, `SQCAP`, with its rule stated in the prelude's comment (`CompilerBuiltin.fss:1438-1440`), settles that the name is wanted, and the walk harness shows the defect at the library's level for both paths. Ways not taken: `SQCAP` added now (fork P0's (b)), which the brief leaves to the curator; a compiled one-library `XXX` test, whose refusal `ComparisonTest1`'s compile already shows.
8. **NEW-P-2 filed `CONTESTED`** with walk's value pinned by `tests/DrandomScheduleFreeWalk` (home 3), its repair the curator's choice between fork R1's (b) and (c).
9. **NEW-P-3 recorded as an `XXX` walk test and a `NEGATIVE-VERIFIED` row** (home 2): the specification's reserved words, the list that "Reserved Words" inputs from `SpecData/tables/fortress-keywords`, do not hold `Self`, so the text settles that `Self` is an identifier and may name a bounded static parameter; the parser's self-type parameter has no text, no checker rule and no use in the library or the tests, so it does not make the language's rule against the list. Ways not taken: a `CONTESTED` row, as a conflict of the parser with the list; a repair of the parser, past the rung (fork X3); `Compiled17ee`'s parameter renamed, a team line beyond the rename, in a test that no suite runs.

## Points the record reached

- The record does not settle whether the two paths' draws agree: fork R1 at its default (a), NEW-P-2.
- The one library lacks `SQCAP` between comparisons: fork P0 at its default (a), NEW-P-1.

## Defects and their homes

- **NEW-P-1**, `SQCAP` between comparisons missing from the one library: home 2, `tests/XXXComparisonSqcapWalk.fss`, and the row in `record.md`; the team's later name settles it, the form is the curator's (fork P0).
- **NEW-P-2**, walk's draws against the compiled path's: home 3, `tests/DrandomScheduleFreeWalk.fss` asserts walk's value, and the row in `record.md`; no rule settles which tree places a draw.
- **NEW-P-3**, a static parameter named `Self` takes no bound: home 2, `tests/XXXStaticParameterNamedSelf.fss`, and the row in `record.md`; the specification's reserved words settle it.
- The base's walk could not run the helper at all ('ClassCastException' above): home 1, repaired by 873cef6244, asserted by the three walk `drandom` tests.
- The one library lacked `CONVERSE`, `drandom` and `drandomZZ32`: home 1, asserted by `OneLibraryComparisonConverse`, `OneLibraryRunDrandomScheduleFree` and the renamed walk tests.
- **NEW-P-4**, filed by the skeptic: a draw inside an `atomic` block that a conflict makes run again draws again, on both paths: the row in `record.md` only, since no gated test fails reliably where only contention shows it (`SKEPTIC.md`).
- **NEW-P-5**, filed by the skeptic: compiled against the one library, `CMP` of a bounded range and a left range dies with 'NoSuchMethodError: ... Union$RTTIc.factory', on the old code too, the wall of `RangeTest`'s compiled run named above: home 2, `one_library_tests/XXXOneLibraryRunRangeAgainstLeftRange` with its `Link` test, and the row in `record.md`.

## For FACTS

`record.md`, "For FACTS": a new entry on walk's pedigree and `drandom` on both paths, and what F-350 gains. F-32's count, dated at `a2fdc0b4b`, stays true as dated; on this rung's tree the count is 375 helpers of 403 bindings.

## Rules for the skills

- `interpreter.md`, "Natives": a helper can read the current task on both paths: `DeterministicRandom` reads the compiled task through `runtimeSystem.FortressTaskRunner` and walk's through `nativeHelpers.TaskPedigree`, which walk's `FortressTaskRunner` implements; a new helper that needs walk's task reads it through such an interface of `nativeHelpers`, never by a cast to a class of walk's or of the compiled run time's.
- Under walk every call of two or more arguments numbers child places in the tasks' pedigree, so a test of `drandom` asserts after its last draw.

## Commands

- The count of the one library's native bindings by F-32's method, for the sentence of Appendix I: this script, `python3 count-bindings.py <rev>` from the tree's root, reads the `builtinPrimitive` strings of `Library/` and `ProjectFortress/LibraryBuiltin/` at a revision, the compiler's files, `AnyType`, `Library/incomplete/` and comments left out. It printed `76ef521a45… helper 373 glue 28 total 401` and `HEAD helper 375 glue 28 total 403`.

      import re,subprocess,sys
      rev=sys.argv[1]
      files=subprocess.run(['git','ls-tree','-r','--name-only',rev,'Library','ProjectFortress/LibraryBuiltin'],capture_output=True,text=True).stdout.split()
      files=[f for f in files if (f.endswith('.fss') or f.endswith('.fsi')) and not re.search(r'/Compiler[A-Za-z]*\.fs[si]$',f) and not f.endswith('AnyType.fss') and not f.endswith('AnyType.fsi') and '/incomplete/' not in f]
      helper=glue=0
      for f in files:
          s=subprocess.run(['git','show',rev+':'+f],capture_output=True,text=True).stdout
          # drop (* *) comments, nested, and (*) line comments
          out=[];depth=0;i=0
          while i<len(s):
              if s.startswith('(*)',i) and depth==0:
                  j=s.find('\n',i); i=len(s) if j<0 else j; continue
              if s.startswith('(*',i): depth+=1; i+=2; continue
              if s.startswith('*)',i) and depth>0: depth-=1; i+=2; continue
              if depth==0: out.append(s[i])
              i+=1
          t=''.join(out)
          for m in re.finditer(r'builtinPrimitive\s*\(\s*"([^"]*)"',t):
              if '.nativeHelpers.' in m.group(1): helper+=1
              else: glue+=1
      print(rev, 'helper',helper,'glue',glue,'total',helper+glue)

## Questions for the curator

None new: forks P0 and R1, the rows NEW-P-1 and NEW-P-2, are review-queue items 659 and 660.
