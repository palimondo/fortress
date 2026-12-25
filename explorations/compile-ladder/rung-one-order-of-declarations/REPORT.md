# Rung O: one order of declarations, and the run time's tables by the library in use

Climb batch 45, rung O, on 4b11603bae. Row 1739 closes, two new rows, NEW-O-1 and NEW-O-2, open and close here, and a third, NEW-O-3, opens. No class file of either library changed.

## 1. One order of declarations

**Wrong.** The compiler sorts declarations before it writes from a set of them. Six comparisons said the order, four by the file's name and two by its whole path. A third way stood in `OverloadRewriteVisitor.overloadComparator`: it compared the text of two unambiguous names, which holds the whole path. So the same sources in other folders gave other class files. The test shows it at three places:

- the bridges of an object that narrows a method of two apis' traits (`CodeGen.PLACE_ORDER`);
- the head of a tied call, and with it the method that the call names (`DeclarationChoice`'s `place`). With the apis' folders one way round, `call` ran a dispatch method of its own component at `Left`; the other way round, it called the api's `choose` at `Right`. The same declaration ran both times;
- the name of that dispatch method, which lists the members in this order (`overloadComparator`).

**Changed.** `Span.comparePlaces` (`nodes_util/Span.java:92`) compares the file's name without its folder, then the line, then the column. Every sort of declarations by place asks it, and keeps what it compared after the place:

| place | before | after the place |
|---|---|---|
| `STypesUtil.declaredBefore` | file's name | the printed declaration |
| `Functionals.declaredBefore` | file's name | the printed arrow |
| `OverloadSet.ARM_ORDER` | line, column, then file's name | nothing: it stops, as before |
| `OverloadSet.MEMBER_ORDER` | file's name | the printed declaration, then the api |
| `CodeGen.PLACE_ORDER` | whole path | the providing type |
| `DeclarationChoice`, `Ranked.before` | whole path | the printed declaration (new, below) |
| `CoercionOracle`, the coercions into a type | whole path | nothing |
| `OverloadingChecker.duplicateError` | whole path (`writtenBefore`, deleted) | nothing |
| `OverloadRewriteVisitor.overloadComparator` | the name's text, path included | the api (new), then the name's text, then the type, as before |
| `ExportChecker.uncoveredAbove` | whole path | the printed declaration (`declaredBefore`) |
| `OverloadingChecker.checkOprParameterMethods` | the name, then the place's text, path included | the printed declaration (`declaredBefore`) |
| `CodeGen.inWrittenOrder`, `tabledInWrittenOrder`, `emitOrphanedFunctionalMethods` | line and column, no file | as before |

The first six are the section's. The others say the same order, so they ask the same function. `overloadComparator` changed class files. `CoercionOracle` and `writtenBefore` compared the whole path too: the coercions into a type stand in one file, so no program shows the first, and the second changed the words of a refusal. The next two sort declarations of one file, so nothing shows them. The last three left the file out, so that two declarations in two files could keep the order of a hashed set; no run shows it.

**Walk's sets keep their order.** `OverloadRewriteVisitor` names walk's overload sets too. There a member is the name as the program writes it, and a component's own member has the place of the reference, not of its declaration. So walk orders its members by their names' text, as before (`walksComparator`; `ApiFolderOrderJUTest.testWalksSetOfTwoReferences`).

**Files beyond the section's list:** `CoercionOracle.scala` (one line) and `OverloadingChecker.scala` (the deleted function and its one caller, and the sort in `checkOprParameterMethods`), which are rung D's; `ExportChecker.scala` (the end of `uncoveredAbove`), which is rung X's; and `OverloadRewriteVisitor.java`, which no rung edits. Neither D's branch at 0971243887 nor X's touches any of these lines.

**Two files of one name.** Two apis `a.Shapes` and `b.Shapes`, found as `a/Shapes.fsi` and `b/Shapes.fsi`, can declare at one line and column. Before, `DeclarationChoice` ordered such a pair by the whole path. With the place alone, the pair would keep the order in which the call offers it, and for a dotted method that is a hashed set's (`Common.findMethodsInTraitHierarchy`). So the printed declaration decides: a method's with its receiver's type, else the arrow as declared. Two that also print alike keep the offered order. `overloadComparator` decides such a pair by the api's name.

**The governing text.** Nothing in the specification says how class files are written: `grep -rn "folder\|class file" Specification --include=*.tex` finds three lines of Appendix I on other matters. What holds is that the order decides no call (P-181): "For each functional application expression, it should be a static error if there does not exist a statically most applicable declaration for that expression" (`Specification/advanced/overloading.tex:67-69`).

**The tests, first on the old code.** `compiler/codegen/ApiFolderOrderJUTest` compiles one program and two apis twice, with the apis' two folders the one way round and the other. `DeclarationChoiceJUTest.testTheFirstOfDeclarationsInTwoFilesWhateverTheirFolders` asks the choice alone.

    echo "Expected failure: both tests of ApiFolderOrderJUTest are red: testBridgesOfTwoApis at 'the bytes of ApiFolderBridges$O.class' and testTiedCallOfTwoApis at 'the bytes of ApiFolderTie.class'"
    java ... junit.textui.TestRunner com.sun.fortress.compiler.codegen.ApiFolderOrderJUTest
    1) testBridgesOfTwoApis ... AssertionFailedError: the bytes of ApiFolderBridges$O.class
    2) testTiedCallOfTwoApis ... AssertionFailedError: the bytes of ApiFolderTie.class
    Tests run: 2,  Failures: 2,  Errors: 0

    echo "Expected failure, on the old classes: testDuplicatesOfTwoApis is red with the first api in the folder two, where the refusal prints Tb; the two others are red as before"
        There are multiple declarations of pick with the same parameter type: Tb
    Tests run: 3,  Failures: 3,  Errors: 0

    echo "Expected failure, on the old classes: testTheFirstOfDeclarationsInTwoFilesWhateverTheirFolders is red at 'Aa.fsi's before Bb.fsi's, with their folders the other way round'"
    ... Aa.fsi's before Bb.fsi's, with their folders the other way round expected:<List(Bb, Bb)> but was:<List(Cc, Cc)>
    Tests run: 5,  Failures: 1,  Errors: 0

Two earlier runs of the first failed another way, since the test did not set the switches that the command `compile` sets (a NullPointerException, then "Can't compile Juxt"). It now runs that command on another program first. After the six comparisons were one, `testTiedCallOfTwoApis` was still red: that showed `overloadComparator`. `testMembersInFilesOfOneName` was red at its second assertion before that comparator read the api.

    ... ApiFolderOrderJUTest          OK (5 tests)
    ... DeclarationChoiceJUTest       OK (5 tests)

**Before the test,** a program of this shape was compiled by hand on the old code, to find the arrangement that shows the defect.

## 2. The run time's tables by the library in use

**Wrong.** `Naming`'s table of the types that a run-time class carries held the prelude's rows and the one library's, whichever library the program was compiled against. So a program's own type that has the name of a row of the other library was taken for that library's:

- on the prelude, a component `FlatString` with its `object FlatString` as a static argument (R-1739);
- on the one library, a component `CompilerBuiltin` with an `object JavaString`. No row named this direction.

A second table had the same fault: `LANGUAGE_TRAITS` in `nativeHelpers/stringOps.java`, by which the compiled default `asString` names the one library's string objects `String` and its ratio `QQ`. On the prelude, the program's own `FlatString` printed as `String` (NEW-O-2).

**Changed.** Each table enters the rows of the library that `ProjectProperties.compiledPathUsesOneLibrary` names (`runtimeSystem/Naming.java:344`, `nativeHelpers/stringOps.java:109`). `NamingCzar` and `LibraryNames` read the same flag, by way of `WellKnownNames`, and `bin/fortress_classpath` puts the second set of classes first by the same rule. Of the way that the section names, the class path, the flag is the one that a class of the first set can read.

**The governing text.** "Every component has a unique name, used for the purposes of component linking" (`Specification/basic/components/apis.tex:191-192`). The other library's components are not linked with the program, so the names do not clash. Under walk they do, and walk's message for that is R-878.

**The tests, first on the old code.**

    echo "Expected failure: the link of library_component_names/FlatString passes, and the run test ComponentOfUnreadLibraryName is red: the run dies with a VerifyError, 'not assignable to ... FJavaString', and prints no PASS"
    ONE_JVM=1 .../merged-tests/junit.sh old ProjectFortress/compiler_tests ComponentOfUnreadLibraryNameLink.test ComponentOfUnreadLibraryName.test
    . link ProjectFortress/compiler_tests/library_component_names/FlatString  OK (time = 11762ms)
        Type 'FlatString$FlatString' (current frame, stack[1]) is not assignable to 'com/sun/fortress/compiler/runtimeValues/FJavaString'
    Tests run: 2,  Failures: 1,  Errors: 0

    echo "Expected failure, on the old code: the link passes, and the run test OneLibraryRunComponentOfPreludeName is red with a VerifyError"
    FORTRESS_LIBRARY=one old-fortress.sh ... junit .../OneLibraryRunComponentOfPreludeNameLink.test .../OneLibraryRunComponentOfPreludeName.test
        Type 'CompilerBuiltin$JavaString' (current frame, stack[1]) is not assignable to 'com/sun/fortress/compiler/runtimeValues/FJavaString'
    Tests run: 2,  Failures: 1,  Errors: 0

    echo "Expected failure, on this build without the change of stringOps: the run test ComponentOfUnreadLibraryName is red, since the program prints String and PASS where the test wants FlatString PASS"
    . run ProjectFortress/compiler_tests/FlatString (798ms) String
    PASS
    Tests run: 2,  Failures: 1,  Errors: 0

On the final build:

    ONE_JVM=1 .../junit.sh new ProjectFortress/compiler_tests ComponentOfUnreadLibraryNameLink.test ComponentOfUnreadLibraryName.test
    OK (2 tests)
    FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh new1 ProjectFortress/one_library_tests OneLibraryRunComponentOfPreludeName{Link,}.test OneLibraryRunOwnTypeNames.test OneLibraryRunOwnTraitBoolean.test ObjectIlkAtTraitOneLibrary.test
    OK (8 tests)

**Where the programs lie.** Each is in a folder `library_component_names/` of its own below the test folder, with one `.test` file for the link, by its path, and one for the run, by its name (a run by a path is R-1560). In the test folder itself, `FlatString.fss` would stop every walk run of a program beside it, since `FortressLibrary` imports the api `FlatString` and walk looks in the program's folder first: '** bug! Failed to find overload member || for _RewriteFnOverloadDecl', seen in a scratch folder.

**No type of a library reads these rows.** In two programs with static arguments of the libraries' types, one on each library and one on the one library alone, a copy of `Naming` that printed each hit printed none: the code generator writes such an argument as its run-time class already. The rows stay, as the team wrote them.

## 3. What else was run

**The class files.** After `ant compileAll` and `library-build.sh` on the final code:

    python3 -I explorations/coordinator/tools/byte-oracle/jarcmp.py <base>/default_repository/caches default_repository/caches
    TOTAL jars 24, entries 602, classes 495, jars differing 0
    ... caches-one
    TOTAL jars 35, entries 3518, classes 2355, jars differing 0

The whole byte oracle was not run: its libraries are these, and the programs were chosen by the construct instead. The programs of `compiler_tests/` that import an api of the folder, declare an operator, `asString`, `print`, `println` or `assert`, or extend several types, 239 without the `XXX` ones, were compiled by the old and the new code, each in one JVM, at 2268de07e7's code. 178 compile on the prelude and give the same class files. The other 61 are refused with the same text. Of the programs of `tests/` that the gate's last step compiles on the one library, 96 declare an operator or extend several types. The first 70 of them, those that do both first, were compiled so on the final code, and 26 were left. One differs, `CrossComponentDispatchWalk`: its generic overload sets are named with their members in the other order, since `tests/` and `test_library/` no longer order them.

    TOTAL jars 105, entries 4476, classes 3174, jars differing 1
    in one only: ...$\=echo{CrossComponentDispatchWalk✦fss...·CrossDispWalkA✦CrossDispWalkA✦fsi...}...
    in one only: ...$\=echo{CrossDispWalkA✦CrossDispWalkA✦fsi...·CrossComponentDispatchWalk✦fss...}...

The 13 programs of that list whose apis lie in `test_library/` were then linked and run on the one library and under walk. Ten run. Two are refusals, by their names. `oddJuxt` does not link, on the base either ("Defects").

**The tests of the mechanism,** on the final build: 55 `.test` files of `compiler_tests/` whose text pins 'multiple declarations' or 'mbiguous', or whose name starts with `CrossComponent`, `TieAmong`, `OverrideBridge`, `NarrowingBridge`, `OnDemand` or `Namesake`: `OK (79 tests)`. 32 walk tests whose names start with `Overload`, `Dispatch`, `Operator`, `MeetRule` or `Override`: all pass, `OverrideNothingWalk` in a second call that named its `.test` file. The unit tests: `SiblingFolder` 1, `NeighbourCompiles` 14, `KeptChoice` 7, `NarrowingBridgeOrder` 2, `GenericFinderOrder` 1, `DispatchOrder` 6, `ForwarderOrder` 4, `ClosureTableOrder` 5, `DispatchInferenceOrder` 1, `NamingJUTest` 8, `NamingCzarJUTest` 3, all OK.

**An audit of the new comparator of a set's members,** in an instrumented copy: `overloadComparator` reads the place only of two members with two names, so it needs that one name has one place. Over 158 of the compiled tests and the one library's fourteen components, 9,646 sets with 289 pairs of members, no pair had one name, and no two names had one place.

**The checker's speed.** The count stage once on each tree, one right after the other, on a machine that other agents loaded (4 CPUs, Intel Xeon at 2.10 GHz, booted 2026-12-23 14:38:23, load 16 at each start, JDK 25):

    base    real 3m36.097s  user 3m0.861s   #total 0  #locations 0  #crash none
    change  real 5m40.505s  user 3m19.516s  #total 0  #locations 0  #crash none

The tables are equal, and so are the two `run.txt` files once each tree's path is replaced. The processor time is the figure to compare, since the runs shared the machine. There is nothing to mend.

## Decisions

1. **The comparison stands in `Span`,** as a static function of two spans. Not taken: `NodeUtil`, which takes nodes and names, where four of the callers hold spans.
2. **Every sort by place asks it, not the six alone.** Not taken: to leave the others and report them. The test of the tied call stayed red with the six alone, and three more copies of one decision would have stayed (P-204).
3. **`overloadComparator` orders by the place, not by the name's text without its folders.** Not taken: the text, which puts line 10 before line 9 and would be a second order. The five sets of the one library whose members lie in several files keep their names either way.
4. **`DeclarationChoice` gets a last comparison,** the printed declaration, for two files of one name ("Two files of one name"). Not taken: the offered order, a hashed set's for dotted methods, which F-354 does not allow.
5. **`stringOps`' table is mended too.** Not taken: a row alone. It is the same defect and the same line, and the section's own program shows it.
6. **The programs lie in folders of their own** ("Where the programs lie"). Not taken: `compiler_tests/FlatString.fss`, where the section's words put it.

## Points to report

None reached: no class file of either library changed.

## Defects

- NEW-O-1 and NEW-O-2, repaired here with their tests.
- `ProjectFortress/test_library/oddJuxtComp.fss:15` declares `trait T excludes { HasRank, String, AnyMultiplicativeRing }`, and its api, `oddJuxtComp.fsi:14`, `excludes {HasRank, String}`. So `fortress link tests/oddJuxt.fss` on the one library is refused, 'due to different excludes clauses for traits', on the base too. The refusal is right. The gate compiles `oddJuxt` and does not link it. Not repaired: the fault is in the test's own files, and they are not this rung's.
- What prints errors still orders by whole paths, and nothing else does: `StaticError.compareTo`, the errors of a compile; `MultiSpan.toString`, the places of one error; and `ExportChecker`'s `comp` and `bySpan`, the declarations and the aliases of one api that a component leaves out or defines otherwise. Each path stands in the text that it orders, so they stay.
- NEW-O-3, found by the skeptic: the compiled checker refuses as ambiguous a dotted call that an `override` and the method of an imported trait that it overrides both take. Not repaired: it is what decides which declaration a call names, which this rung must not touch. `compiler_tests/XXXOverrideOfImportedTrait.test` holds it.

## Sentences of the specification made false

None. No sentence says how class files are ordered. `grep -rn "FlatString" Specification --include=*.tex` finds three lines of Appendix I, on the library's own object.
