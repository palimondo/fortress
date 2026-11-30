# Rung P, climb batch 37: the front end and the build

- problem: the six small rows of the triage, `explorations/compile-ladder/plan-37/triage/slice-1.md` (702, 1116), `slice-2.md` (27), `slice-3.md` (127, 128, 1118; 1118 at `slice-3.md:121`); the batch record's section, `explorations/coordinator/CLIMB-BATCH-37.md:612`
- spec: `Specification/advanced/defining-dimensions.tex:25` (the `dim` grammar, `default` optional); `Specification/basic/expressions/object.tex:12` ("Object Expressions"); `Specification/basic/declarations.tex:408` ("Reach and Scope of Declarations"); none for rows 702 and 1116 (`grep -rn 'java.io.tmpdir\|testUntil' Specification --include=*.tex` prints nothing)
- precedent: `ProjectFortress/src/com/sun/fortress/parser/Expression.rats:709` (an absent optional clause as `Option.<Id>none()`); `ExprDisambiguator.scala:185-190` (`SObjectDecl` sets `inTraitOrObject`); `ExprDisambiguator.scala:498-503` (the `SOpExpr` case); `ProjectFortress/src/com/sun/fortress/nodes_util/NodeHashJUTest.java:73-82` (a JUnit test with a child JVM); `build.xml:1295` (the misc track's exclusion)
- deviation: `forObjectExpr` also saves and restores `inObject`, where the brief names only `inBlock` (`ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:170-178`); its defect is tested in `compiler_tests/XXXObjectMethodAfterObjectExpr.test`
- historical: `ProjectFortress/src/com/sun/fortress/parser/OtherDecl.rats:74-90`, `ProjectFortress/src/com/sun/fortress/parser/Fortress.java:18494`, `ProjectFortress/src/com/sun/fortress/parser/templateparser/TemplateParser.java` (both generated from the rule, tracked), `ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:170-178,344-349`, `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:342-345,509-516`, `ProjectFortress/src/com/sun/fortress/syntax_abstractions/rats/RatsUtil.java:138-149`, `build.xml:1343,1422`

One launch worked the rung. The worktree was seeded by `seed-worktree.sh` (exit 0, 5 s) and the branch pushed.

## What changed and why, row by row

Each row has its own commit, its test first (failing on the base through the harness, in the call of 23:17:22 UTC, before the first build of any edit), then the fix, then the test passing.

1. **Row 27** (`d489a72a32`, `14dbbef94f`). The `dim` rule (`parser/OtherDecl.rats:74-90`) took the absent `default` clause's `null` for a unit name and logged 'null is not a valid unit name.'. An absent clause now gives the declaration `Option.<Id>none()`, and only a clause that is no `Id` is logged. The second commit adds the two parsers that the build regenerates from the rule, `parser/Fortress.java` and `parser/templateparser/TemplateParser.java`, which are tracked: the precedent is `a10f1cd591` and `5c8055dee4`, each of which committed both with its `.rats` edit. `tests/dimensionUnitDecl.fss` is unchanged and passes. Test: `tests/DimWithoutDefaultWalk.fss`.
2. **Row 128** (`7ec9f88a98`). `SyntaxChecker.forObjectExpr` set only `inObject`, and `forFnDecl` tests `inBlock` first, so a getter of an object expression that ends a do block was 'getter cannot modify a local function, data'. `forObjectExpr` now saves `inObject` and `inBlock`, clears `inBlock` for the object's members, and restores both; `forBlock` restores `inBlock`'s old value at its end instead of clearing it. Test: `tests/ObjectExprGetterInBlockWalk.fss`.
3. **Row 127** (`85b2b88189`). `ExprDisambiguator`'s `SObjectExpr` case never set `inTraitOrObject`, so its `SVarDecl` case added each field to `topVars`: 'Top-level variable data is already declared.'. The case now saves the flag, sets it while it walks the expression's declarations, and restores it, as `SObjectDecl` sets it. The same flag keeps the expression's dotted methods out of `topFns` (`:287`). Test: `tests/ObjectExprFieldNamesWalk.fss`.
4. **Row 1118** (`3f2a53fed6`). `ExprDisambiguator.walk` had no case for a chain's `Link` (`ProjectFortress/astgen/Fortress.ast:1926`), so the link's `SOpRef` went through the generic `SOpRef` case, which reports nothing. A new `SLink` case beside `SOpExpr` checks the operator by `opRefHelper` and reports 'Operator X is not defined.' as `SOpExpr` does. The compiled path desugars a chain before the disambiguator (`compiler/PreDisambiguationDesugarer.java:96-97`), so only walk changes. Promotes `tests/XXXUndeclaredChainOperatorWalk.fss` and `.test` to `tests/UndeclaredChainOperatorWalk.fss` and `.test` (`git mv`, the component line renamed, the key unchanged).
5. **Row 702** (`877c28bf53`). `RatsUtil.getTempDir` made the folder by plt's `IOUtil.createAndMarkTempDirectory`, which marks only the folder `deleteOnExit`; a folder that holds files is not deleted. It now registers a shutdown hook that calls plt's `IOUtil.deleteRecursively` on the folder. Its one caller is `RatsParserGenerator.java:31`. Test: `syntax_abstractions/rats/RatsTempDirJUTest.java`, which testFast's misc track runs (`build.xml:1290`, `**/*JUTest.class`): a child JVM with a fresh `java.io.tmpdir` calls `getTempDir`, writes a file in a nested folder and exits; the test asserts that the folder was made under the fresh directory and that no `fortress*rats` folder is left.
6. **Row 1116** (`731c90a2bb`). `<exclude name="**/OneLibraryJUTest.class"/>` added to the fileset of `testUntil` and of `testCruiseControl`, as the misc track has at `build.xml:1295`. No test, as the brief gives it; no gate step runs these targets.

A defect found in passing (`7ec9f88a98`, test in `f9f0193adb` and `90d35a7bf7`): `forObjectExpr` set `inObject` false at the object expression's end, also where the expression sits in a method of an object declaration, so the syntax check of the object's later members no longer saw the object: the base loads an object with a method that lacks a body when it follows a method whose body is an object expression. The save and restore of `inObject` in row 128's edit repairs it. I made the fix with row 128's before I had a test of this case; the test, `compiler_tests/XXXObjectMethodAfterObjectExpr.test` (the compiled refusal form of `compiler_tests/XXX5aa.test`), was then run red on the old code through the harness and green on the edit. My first form of it, a walk test with `load_exception_contains` (`f9f0193adb`), could not pass: the walk harness does not count the syntax check's refusal as a refusal at load (row 1160); `90d35a7bf7` removed it.

## The failing runs and the passing runs

The four walk tests on the base's code, before any edit was built (the seeded base build), 23:17:22 UTC:

    echo "Expected failure: DimWithoutDefaultWalk red, refused at parse with 'null is not a valid unit name.'"
    echo "Expected failure: ObjectExprGetterInBlockWalk red, refused with 'getter cannot modify a local function, data'"
    echo "Expected failure: ObjectExprFieldNamesWalk red, refused with 'Top-level variable data is already declared.'"
    echo "Expected failure: UndeclaredChainOperatorWalk red, the program loads and prints 'loaded' where its key asks for the refusal 'APPROX is not defined.'"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-front-end-build/h1 ProjectFortress/tests/DimWithoutDefaultWalk.fss ProjectFortress/tests/ObjectExprGetterInBlockWalk.fss ProjectFortress/tests/ObjectExprFieldNamesWalk.fss ProjectFortress/tests/UndeclaredChainOperatorWalk.fss ProjectFortress/tests/UndeclaredChainOperatorWalk.test

    tmp/rung-front-end-build/h1/tests/DimWithoutDefaultWalk.fss:5:1-11:
        null is not a valid unit name.
    tmp/rung-front-end-build/h1/tests/ObjectExprGetterInBlockWalk.fss:12:5-27:
        getter cannot modify a local function, data
    . interpret tmp/rung-front-end-build/h1/tests/UndeclaredChainOperatorWalk
    loaded
     Missing expected refusal at load
    Tests run: 4,  Failures: 4,  Errors: 0

`ObjectExprFieldNamesWalk` failed another way in that run, 'Syntax Error' at 6:16: its trait's getter was named `value`, a keyword. Renamed `num`, it was run again on the base at 23:17:34 UTC, before any build:

    echo "Expected failure: ObjectExprFieldNamesWalk red, refused with 'Top-level variable data is already declared.'"
    tmp/rung-front-end-build/h1/tests/ObjectExprFieldNamesWalk.fss:13:5-7:
        Top-level variable data is already declared.
    Tests run: 1,  Failures: 1,  Errors: 0

Row 702's test on the base's code, after a build that added only the test class (no edit of code yet), 23:18:51 UTC:

    echo "Expected failure: RatsTempDirJUTest FAILURES!!!, its assertion 'parser folders left in ...: fortress...rats' with 1 folder left, since only the folder is marked for deletion"
    ant testOnly -DtestPattern=RatsTempDirJUTest
        [junit] Tests run: 1, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 0.248 sec
        [junit] parser folders left in ProjectFortress/test-tmp/ratstempdir14802136736146028085: fortress4118340688495146421rats expected:<0> but was:<1>
    BUILD FAILED

The nested object expression's compiled refusal on the old code, 23:37:16 UTC (`old-fortress.sh /home/user/fortress-base37 <tree>/tmp/rung-front-end-build/old-caches junit <tree>/ProjectFortress/compiler_tests/XXXObjectMethodAfterObjectExpr.test`):

    echo "Expected failure: XXXObjectMethodAfterObjectExpr red on the old code, 'Saw wrong failure' or a compile that reports no 'Object method n lacks a body.'"
        has no concrete implementation in the object O in component XXXObjectMethodAfterObjectExpr.
     Saw failure, but did not satisfy compile_err_contains; expected
    Object method n lacks a body.
    junit.framework.AssertionFailedError: Saw wrong failure. compile

The passing runs, each after its row's last edit and build:

- row 27, 23:21:54 UTC, `harness-one.sh ... DimWithoutDefaultWalk.fss dimensionUnitDecl.fss`: `OK (2 tests)`
- row 128, 23:23:22 UTC, `harness-one.sh ... ObjectExprGetterInBlockWalk.fss`: `OK (1 test)`
- row 127, 23:24:30 UTC, `harness-one.sh ... ObjectExprFieldNamesWalk.fss`: `OK (1 test)`
- row 1118, 23:25:37 UTC, `harness-one.sh ... UndeclaredChainOperatorWalk.fss UndeclaredChainOperatorWalk.test`: ` OK Saw expected refusal at load`, `OK (1 test)`
- row 702, 23:26:52 UTC, `ant testOnly -DtestPattern=RatsTempDirJUTest`: `[junit] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0`, `BUILD SUCCESSFUL`
- the nested object expression, 23:37:28 UTC, `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh objm ProjectFortress/compiler_tests XXXObjectMethodAfterObjectExpr.test`: ' Saw expected failure', `OK (1 test)`

The last change of code is `731c90a2bb`'s build file (`877c28bf53`'s `RatsUtil.java` is the last Java); every test above passed again in the whole suites below, which ran after it.

The gated grammar test, `syntax_abstraction_tests/ForUse.fss`, once on the edit (`ant testOnly -DtestPattern=SyntaxAbstractionJUTest`): `Testcase: ForUse.fss (type checking disabled)`, `Tests run: 1, Failures: 0, Errors: 0`. The pattern also matched the ungated `SyntaxAbstractionJUTestAll`, which no suite runs (`build.xml:1304`, the misc track's exclusion): 14 of its 17 failed, among them its walk form of `ForUse` and `CaseUse`. `CaseUse.fss` under walk exits 0 on the old code and on the edit (below); I did not chase the class's failures further, since no gate step runs it.

## Where the fix belongs, and the precedent search

- Row 27: the parser's `dim` rule is the only place that builds a `DimDecl` (`NodeFactory.makeDimDecl`, `nodes_util/NodeFactory.java:528-532`, which already takes `Option<Id>`); `Expression.rats:709` writes an absent optional clause as `Option.<Id>none()`. The other two `log(... " is not a valid unit name.")` sites, `OtherDecl.rats:56` (the `dim` alternative with a unit) and `:95` (the `unit` rule), read a clause that is present.
- Row 128: `SyntaxChecker` keeps three flags; `forTraitDecl`, `forObjectDecl` and `forObjectExpr` set and clear theirs (`:134,:167,:171-173` on the base); none saved an old value. The fix saves and restores in the two members the brief names.
- Row 127: `inTraitOrObject` is set by the `STraitDecl` and `SObjectDecl` cases (`:106,:175,:190,:264`) and read at `:287` and `:308`. The `SObjectExpr` case was the one declaration form without it.
- Row 1118: `SOpExpr` is the one case that reports an undeclared operator; a `Link` is the only other node that holds a `FunctionalRef` operator next to an operand in an expression chain. One site, one case.
- Row 702: `RatsUtil.getTempDir` has one caller (`RatsParserGenerator.java:31`). The other temporary folder of the parser, `parser_util/instrumentation/Util.getTempDir`, serves the instrumented-parser tool, which no run of a program reaches; it stays.
- Row 1116: the misc track's `<exclude>` at `build.xml:1295` is the precedent; the two sweeps are the only other filesets that include `**/*JUTest.class` (`grep -n 'JUTest.class"/>' build.xml`).

Ways the language and the tree offer, and the choice, are in "Decisions" below.

## What the specification settles

- Row 27: `defining-dimensions.tex:20-25` writes `dim Id [= Type] [default Id]`: the clause is optional, so a `dim` without it is valid.
- Rows 127 and 128: `object.tex`, "Object Expressions", lists field and method declarations as an object expression's members, with "Field initializers and methods may refer to any variables that are in scope in the context in which the object expression occurs": the members are the object's, not the block's or the top level's.
- Row 1118: `declarations.tex`, "Reach and Scope of Declarations": a name not in scope is a static error, as the test's comment line says.
- Rows 702 and 1116: silent.

`grep -rn '~27\b\|~128\|~127\|~1118\|~702\|~1116' Specification --include=*.tex` prints nothing. The sentences of the specification that my change makes false: none. `grep -n -i 'object expression' Specification/appendices/changes.tex` gives the notes at `:1675-1689`, `:3640`, `:4487`, `:4509`; none speaks of a field's or getter's name, a block or a chain, and each stays true.

## Old against new

- `tmp/rung-front-end-build/probe/NestedObjExprProbe.fss` (an object whose method returns an object expression, followed by a method without a body): old, `old-fortress.sh ... NestedObjExprProbe.fss`, prints `loaded`, exit 0; new, `bin/fortress NestedObjExprProbe.fss`, 'Object method n lacks a body.'.
- `syntax_abstraction_tests/CaseUse.fss` under walk: old exit 0, leaving two `fortress*rats` folders in `tmp/` (`fortress10366236514635822496rats`, `fortress17418201490803882045rats`); new exit 0, its one folder (`fortress13146576784376397062rats`) deleted at exit.

## Whole suites, the stages and the checker's time

- `ant testSystem` on `90d35a7bf7` (the code of `731c90a2bb`): `BUILD SUCCESSFUL`, `Total time: 7 minutes 42 seconds`; shards 227, 223, 234 and 228, 912 tests, 0 failures (the last gate, climb batch 36b, 909: the three new walk tests).
- `ant testQuick` on the same code: `BUILD SUCCESSFUL`, `Total time: 19 minutes 52 seconds`; compiler 1850 (gate 1849: the new compiled test), library 86, othercompiler 263, 0 failures.
- The count stage on `731c90a2bb`, the last code commit (later commits add or remove tests only): `diff explorations/compile-ladder/climb-batch-36b/gate/checker-count.txt tmp/rung-front-end-build/checker-count-postedit.txt` prints nothing: `#total 0`, `#locations 0`, `#crash none`.
- The distance stage on `90d35a7bf7` (the code of `731c90a2bb`): `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-36b/gate/distance.txt tmp/rung-front-end-build/distance-postedit.txt` prints `DISTANCE SAME   0`; `#total 0`, `#crash none`. `dist-post/errors.tsv` holds only its header, as `explorations/compile-ladder/gate/distance-sites.tsv` does: no site moved.
- The checker's time (P-148, the disambiguator being Scala under `scala_src/`): base, on the base build `/home/user/fortress-base37` before my edit, `time explorations/coordinator/tools/checker-count/run.sh <tree>/tmp/rung-front-end-build/count/base.txt ...`: `real 1m44.480s`; change, on `731c90a2bb`: `real 1m53.509s`, at a load of 3 to 5 from the batch's other rung. The base table equals the change's table (`diff` prints nothing), and the two `run.txt` files are equal after each tree's path and scratch path are replaced by one word (`diff` exit 0, 0 lines). The second pass: a JFR profile of the count stage on the change (`-XX:StartFlightRecording`, settings=profile; a profiled run, not a timed one) took 7098 execution samples, 49 with `ExprDisambiguator` on the stack and 11 with `SyntaxChecker`; the top frames are the generated `Walker.walkCases7$`, `walkCases0`, `walkCases4`, `walkCases2` and `walkCases1` (6.7, 5.2, 5.0, 4.8 and 4.0 per cent). The disambiguator holds 0.7 per cent of the samples, so no gain is there; the pass changed no code, and `change`'s results stand for `pass`'s.

`fortress typecheck` on the new walk tests, with this build: `ObjectExprGetterInBlockWalk` and `ObjectExprFieldNamesWalk` exit 0; `UndeclaredChainOperatorWalk` is refused, 'Operator APPROX is not defined.', as walk now refuses it; `DimWithoutDefaultWalk` throws 'java.lang.Error: Not yet implemented: class com.sun.fortress.nodes.DimDecl', row 26 (dimensions are not built), as for any `dim`.

The interpreter's suite on the compiled path: the list of programs of `ProjectFortress/tests/` that `suite-compiled.tsv` does not hold and that my change can make pass is empty. An object expression does not compile (row 375), so rows 127 and 128 reach no compiled run; the compiled path desugars chains before the disambiguator, so row 1118 does not change it; a `dim` stops the compiled checker (row 26). I ran no `suite-compiled/run.sh`.

## Sentences that my change makes false

- In the specification: none (above).
- F-403: "Under walk an equivalence operator that nothing declares, as `APPROX`, still loads and stops at its call with an internal error (row 1118)." (record.md gives the words that make it true).
- F-203 stays true: `env.sh` still removes old parser folders; my fix makes that removal needless for runs of this tree, which the record notes.
- The skill (for the skill writer, not edited): `build-and-caches.md:13`, the parser directory "... never deletes it"; `build-and-caches.md:39`, "When no run of yours is live, remove yours: `rm -rf <tree>/tmp/fortress*rats`"; `gate.md:32`, the deletion of `/tmp/fortress*rats` when the disk is low. A run that the JVM ends normally, or by a signal that runs shutdown hooks, now deletes its folder; a run killed by `SIGKILL` still leaves it.

## Points to report

- Each row's fix as made, by file and member: row 27, `parser/OtherDecl.rats`, the `dim` rule (and the two generated parsers); row 128, `SyntaxChecker.forObjectExpr` and `SyntaxChecker.forBlock`; row 127, `ExprDisambiguator.walk`, the `SObjectExpr` case; row 1118, `ExprDisambiguator.walk`, a new `SLink` case; row 702, `RatsUtil.getTempDir`; row 1116, `build.xml`, the filesets of `testUntil` and `testCruiseControl`.
- Each test failing on the base and passing after (above); the expected failure promoted: `tests/XXXUndeclaredChainOperatorWalk.fss`/`.test` to `tests/UndeclaredChainOperatorWalk.fss`/`.test`.
- No row turned out not to be small.
- The build file's filesets before and after: below.
- Walk's suite, the checker tracks, the two stages and the checker's time: above.
- Each sentence of the specification that my change makes false: none.
- The open rows that cite a file I edited, beyond my section's, and why each stays (P-180; fork X3), by `ledger.py find --cites FILE`: `OtherDecl.rats`, row 121 (triage medium, `slice-1.md:112`); `SyntaxChecker.java`, row 177 (large, `slice-1.md:53`) and row 838 (decision, CONTESTED, `slice-3.md:64`); `ExprDisambiguator.scala`, rows 92, 147 and 167 (decision, the no-shadowing rule, `slice-1.md:47,50,52`), row 852 (decision, CONTESTED, `slice-1.md:65`) and row 50 (large, `slice-5.md:52`); `RatsUtil.java`, none; `build.xml`, row 640 (large, `slice-5.md:110`) and row 268 (medium, `slice-1.md:93`).
- A file edited beyond those named: `parser/Fortress.java` and `parser/templateparser/TemplateParser.java`, generated from `OtherDecl.rats` by the build and tracked; `compiler_tests/XXXObjectMethodAfterObjectExpr.fss`/`.test`, the test of the defect found in passing.

### The two filesets before and after

`testUntil`, `build.xml:1335-1353` before:

        <fileset dir="${build}">
          <include name="**/*JUTest.class"/>
          <include name="**/*JUTests.class"/>

          <!-- Do not run the interpreter tests here. Only run the interpreter
               tests during nightly and CruiseControl testing. -->
          <exclude name="**/TopLevelEnvGenJUTest.class"/>
          <exclude name="**/NightlyCompilerJUTest.class"/>

          <exclude name="**/*$*.class"/>
          <exclude name="**/SyntaxAbstractionJUTestAll.class"/>
          <exclude name="**/ObjectExpressionVisitorJUTest.class"/>
          <exclude name="**/tools/AstJUTest.class"/>
        </fileset>

after, the same with one line after `NightlyCompilerJUTest`'s, at `build.xml:1343`:

          <exclude name="**/NightlyCompilerJUTest.class"/>
          <exclude name="**/OneLibraryJUTest.class"/>

`testCruiseControl`, `build.xml:1409-1425` before:

        <fileset dir="${build}">
          <include name="**/*JUTest.class"/>
          <include name="**/*JUTests.class"/>
          <include name="**/NightlyCompilerJUTest.class"/>
          ...
          <exclude name="**/CompilerJUTest.class"/>

          <!-- TopLevelEnvGen tests are broken, comment out for now -->
          <exclude name="**/TopLevelEnvGenJUTest.class"/>
          <exclude name="**/*$*.class"/>
          <exclude name="**/SyntaxAbstractionJUTestAll.class"/>
          <exclude name="**/ObjectExpressionVisitorJUTest.class"/>
          <exclude name="**/tools/AstJUTest.class"/>
        </fileset>

after, the same with one line after `TopLevelEnvGenJUTest`'s, at `build.xml:1422`:

          <exclude name="**/TopLevelEnvGenJUTest.class"/>
          <exclude name="**/OneLibraryJUTest.class"/>

## Decisions, each with the ways not taken

1. Row 27: an absent clause gives `Option.<Id>none()` (fork P1). Not taken: keep the bogus id as the default unit without the message, which would give the declaration a unit that the program never wrote.
2. Row 128: save and restore `inBlock` in `forObjectExpr` and in `forBlock` (fork P1), and also `inObject` in `forObjectExpr`. Not taken: test `inObject` before `inBlock` in `forFnDecl` (which would take a local function inside an object's method for a method); set `inBlock` false without restoring (which would leave a block's later local functions unchecked after an object expression). The `inObject` restore is past the brief's words; its measured defect (old `loaded`, new 'Object method n lacks a body.') made me keep it, with its test.
3. Row 127: save, set and restore `inTraitOrObject` around the walk of the expression's declarations (fork P1). Not taken: a guard in the `SVarDecl` case on an object-expression flag of its own, a second flag for one meaning.
4. Row 1118: a `SLink` case beside `SOpExpr` with the same message (fork P1). Not taken: report in the generic `SOpRef` case, which would refuse every unresolved operator reference, also those that the disambiguator leaves to later phases today; turn walk's chain desugaring on (`Shell.java:286-288`), a change of walk's evaluation.
5. Row 702: a shutdown hook registered by `getTempDir` that calls plt's `IOUtil.deleteRecursively` (fork P1). Not taken: plt's `IOUtil.deleteOnExitRecursively`, which marks only the files that exist when it is called, none yet; delete the folder once the parser classes are loaded (fork P1's way not taken: the class loader reads class files lazily); a script in place of the JUnit test.
6. Row 702's test: a JUnit test with a child JVM, on `NodeHashJUTest`'s model, with a fresh `java.io.tmpdir` under the JVM's own temporary directory, deleted in `finally`. Not taken: a test in the JVM of the suite, which cannot see its own exit.
7. Row 1116: one `<exclude>` in each sweep (fork P1). Not taken: set `FORTRESS_LIBRARY=one` for the sweeps, which would select the one library for every class they run.
8. The nested object expression's test: a compiled refusal (`compiler_tests/`, the form of `XXX5aa.test`). Not taken: a walk test with `load_exception_contains`, which the walk harness reports 'Failed after load' for the syntax check's refusal (row 1160), and a change of `FileTests.thrownAtLoad`, a file outside my section.
9. Each commit names its own paths; the generated parsers of row 27 went in a second commit, since the first missed them; no commit was amended or force-pushed.

## Every defect and its home

- Row 27, a `dim` without its default clause refused: home 1, `tests/DimWithoutDefaultWalk.fss`.
- Row 128, a getter of an object expression in a block refused: home 1, `tests/ObjectExprGetterInBlockWalk.fss`.
- Row 127, an object expression's fields read as top-level names: home 1, `tests/ObjectExprFieldNamesWalk.fss`.
- Row 1118, an undeclared operator in a chain an internal error under walk: home 1, `tests/UndeclaredChainOperatorWalk.fss` with its `.test` (promoted).
- Row 702, the grammar parser's folder left: home 1, `syntax_abstractions/rats/RatsTempDirJUTest.java`.
- Row 1116, the sweeps without the one library's selection: fixed by the build file's edit, which has no test.
- The syntax check missed an object's method without a body after a method whose body is an object expression (base `44f8a2e307`, `SyntaxChecker.java:170-174`): home 1, `compiler_tests/XXXObjectMethodAfterObjectExpr.test`.
- Row 1160, the walk harness counts no refusal of the syntax check as a refusal at load (`FileTests.java:875-885`): home 3, a row with reproducer none, since no gated test can pass while it shows and the specification says nothing of the harness; the row's notes give the run.

## Revival change

See record.md, "Revival change".
