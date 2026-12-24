# Rung J: a compile leaves nothing for the next one, and the gate's last step compiles in one JVM

Climb batch 44, run 1. Branch `wip/rung-one-compile-after-another`, from `5f8704a944`. The change was finished as four patches (`explorations/coordinator/evidence/climb-batch-44-rehearsal/J/`), and its report is `explorations/reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/BUILT.md`. This report says what landed, what is new against the patches, and what I ran.

## What was wrong, and what changed

A compile could give something else after another compile in its JVM than in a JVM of its own. BUILT.md, "What one compile left for the next", has the twelve states with their repairs. Ten are here, and rung C cures the other two, the interface of one name in another folder and the numbers of opened types.

| commit | what | patch |
|---|---|---|
| `8e4018a284` | ten kinds of state no longer reach the next compile (R-1607, R-1299, R-882); `NeighbourCompilesJUTest` | 0001 |
| `5aea2e4ec4` | the name of a class holds no part of a sibling folder's name (R-1668); `SiblingFolderJUTest` | 0002 |
| `e9c4a1a789` | step 7 of the gate compiles in one JVM, `CompileSuite.java` | 0003 |
| `d72a4bbe7e` | `testFast` starts its longest track first | 0004 |
| `a8ee057e98` | **new**: the parser's rule for an array literal's elements ends with them | none |

After these, the skeptic repaired three more leaks, two of which come from identity hashes: `ffed5c95bb`, `69a74dcec9` and `167c426a31`. `SKEPTIC.md` beside this file has them, with their tests.

The four patches applied by `git apply --index` without a change. I left nothing of them out.

The way that they follow is the tree's own. A counter is the unit's, never the JVM's (F-354), as `DesugarerUtil.beginUnit` does it. What a loop writes goes in the order of the declarations, as `declaredBefore` and `PLACE_ORDER` order it.

## The thirteenth leak

**This is the rung's first point to report: a kept thing that a neighbour could still see, beyond BUILT.md's section "What stays from one compile to the next, and why it is right".**

`Resolver.noSpace` (`ProjectFortress/src/com/sun/fortress/parser_util/precedence_resolver/Resolver.java:43`) is a switch of the parser's precedence resolver. `resolveOpsNoSpace`, which reads an element of an array literal, set it to true, and nothing set it back. After a program with an array literal, the refusal of `-a! -b` had another message at another place:

    println(-a! -b), first in its JVM          7.11: Prefix operator - near loose juxtaposition.
    the same, after a program with [1 2 3]     7.12: Failed to process juxtaposition.

The switch is read at one place, `resolvePrefix` (`:241`), and both ways from there refuse the expression: without the first refusal two expressions stand side by side, which `resolveInfixStack` refuses (`:400-425`). So the leak changed a message and never a verdict, a tree or a class file.

The repair ends the rule with the element, in a `finally`. The test is `NeighbourCompilesJUTest.testTheParseAfterAnArrayLiteral`. The rule that refuses the expression is the specification's:

> it is a static error for an operand of a tight infix or tight prefix operator to be a loose juxtaposition (`Specification/basic/operators/precedence.tex:194-195`)

**For the gate:** this edits the parser, which both paths run. By `batch-roles/gate.md`, step 3, `gate-beside.sh` then gets `demos`.

## The sweep

BUILT.md's list was made by reading the static fields. `Sweep.java` beside this file reads them by reflection, the fields of Scala's objects too, after the compile of one small program, and again after 1,484 other compiles and the same small one, all in one JVM: every `.fss` of `compiler_tests`, `other_compiler_tests`, `library_tests`, `parser_tests` and the `not_working_*` folders, and seven of mine. It ran on this branch at `d72a4bbe7e`, without C, against the prelude.

    1484 programs, 707 fields before, 1820 after

What a neighbour changed was the repository of the newest command, the switches made anew, the names of the library's types made anew (`Types`), `defaultCache.apis` (C's), `ManglingClassWriter.WRITTEN` (started again with each jar), `SimpleClassLoader.reloadEnvs` (walk's) and `UIDObject.prevUID`. Of the fields of classes loaded later, the ones that are neither constants nor on BUILT.md's list were `Resolver.noSpace`, true, and `Formula.stackLevel`, 0 ("Defects", below). It does not see what goes by identity hashes and is kept nowhere: `Repeat.java` beside this file shows that (`SKEPTIC.md`, "Repeat"). `Formula.openedSizes`, 281, and `KindEnv.opened`, 222 names, are C's.

Its limits: it ran no program that imports a grammar on purpose, and nothing against the one library; and of a class loaded later it does not print a field that holds a plain object, only that object's collections, numbers and texts, one level deep. The command, from `ProjectFortress/`, with a private caches folder `C`, a folder of classes `K` that holds `Sweep.class`, and the lines that set up a call:

    java -XX:+UseCompactObjectHeaders --add-opens java.base/java.lang=ALL-UNNAMED -Xmx3g -Xss64m \
        -Dfortress.caches=$C -cp "$K:$(FORTRESS_CACHES=$C ../bin/fortress_classpath | tail -1)" Sweep <small.fss> <list>

## The specification

Nothing in it says that a compile may depend on the compiles before it. What it says of a compile is that "a project is compiled directly into a single component, which is installed in the compiling fortress" (`Specification/basic/components/source-code.tex:30-32`). I searched `Specification/` for "separately compil", "recompil", "incremental" and "in its JVM", and found no other passage on it.

**Sentences made false: none.** `grep -rn '~<row>' Specification --include=*.tex` prints nothing for 1607, 1299, 882 and 1668.

## The failing run

On the base's code, each test in a JVM of its own, on a private copy of the caches. The two test classes were compiled into a folder of their own, so that the base's build stayed as it was. Ten fail as `red.txt` of the probe says, and the eleventh is green there too, since the old code sends its notes to another stream:

| test | the line that shows it |
|---|---|
| `testARefusedVarianceAnnotation` | `expected:<0:> but was:<-1:…` 'static parameter T is declared to be covariant but appears in a contravariant position', 'File NbInvariant.fss has 1 error.' |
| `testARefusedJavaImport` | 'No Fortress type (yet) for foreign Java type descriptor 'Lcom/sun/fortress/compiler/codegen/NbRefusedHelper;'', 'File NbJavaGood.fss has 1 error.' |
| `testTheWrappersOfAJavaImport` | 'the wrapper that the same compile writes later in the JVM' |
| `testTheSwitchesOfAnotherCommand` | 'java.lang.Error: The Java version of the type checker is gone now.' |
| `testTheNotesOfARefusedObject` | 'the notes before it: …', which are not there |
| `testTheNotesOfARefusedGenericMethod` | OK (1 test); red on the build with the first repairs (the probe's `red.txt`, its last block) |
| `testTheNamesOfARefusedOverloading` | the two names in the other order |
| `testTheOrderOfAnOverloadedNamesTypes` | 'the analyzed tree of the same compile again' |
| `testTheParseAfterACompile` | `expected:<0:Ok…> but was:<-1:…` 'builtinPrimitive names no static helper' |
| `testTheClassesOfAComponentWhoseJarIsGone` | 'the bytes of NbJoin.class' |
| `testAFolderBesideTheTreeWithItsNameAtTheStart` | 'the bytes of SiblingFolder.class' |

The test of the thirteenth leak, on the branch at `d72a4bbe7e`, before its repair:

    1) testTheParseAfterAnArrayLiteral(…NeighbourCompilesJUTest)junit.framework.ComparisonFailure: the same compile again
       expected:<...29: Prefix operator - near loose...> but was:<...30: Failed to process...>
    Tests run: 1,  Failures: 1,  Errors: 0

## The passing run

    FORTRESS_THREADS=4 ant testOnly -DtestPattern=NeighbourCompilesJUTest
        at d72a4bbe7e   Tests run: 10, Failures: 0, Errors: 0
        at a8ee057e98   Tests run: 11, Failures: 0, Errors: 0        BUILD SUCCESSFUL
    FORTRESS_THREADS=4 ant testOnly -DtestPattern=SiblingFolderJUTest
        at d72a4bbe7e   Tests run: 1, Failures: 0, Errors: 0         BUILD SUCCESSFUL
    ant testOnly -DtestPattern=ParserJUTest
        at a8ee057e98   Tests run: 191, Failures: 0, Errors: 0       BUILD SUCCESSFUL

`ParserJUTest` reads `parser_tests/`, array pasting among them. Under walk, `harness-one.sh` passed 8 of 8: `ArrayLiteralArgument`, `ArrayLiteralLocalVar`, `TopLevelArrayLiteral`, `ObjectFieldArrayLiteral`, `PostfixAfterSubscriptPower`, `matrixOps`, `arrayTest1`, and one of mine with `[-a (-b) 7]` and `-a b`.

I ran nothing that the probe or the rehearsal ran: no step 7, no comparison of class files, no trial of the driver. Their numbers stand in BUILT.md, "The proof", and in `explorations/coordinator/evidence/climb-batch-44-rehearsal.md`. The driver's three files here are byte for byte those of the rehearsal's tree. Nothing but the gate's log shows the order of `testFast`'s tracks.

## Where J meets C and D

I read the three together on the rehearsal's tree, for a thing that one keeps and another empties. I found no place that is not already tested.

- J starts `ForeignJava.only` anew in `Shell.specificRepository`. C calls that method in no compile: it checks a library component in the midst of another's compile inside the same `GraphRepository`, whose `foreignJava` stays.
- C keeps the imports of each source over the JVM (`GraphRepository.imports`). J's empty `ForeignJava` is filled from them again, since `collectExplicitImports` runs `processJavaImport` for each compile.
- J empties `WRITTEN` and `READ` when a jar starts. C empties `READ` when a component starts, and its check of another component writes no jar.
- J starts the count of fresh names at each check, and C's 0009 gives it back after a check in the midst of another (`ComponentFactsJUTest`).
- D's kept answers live in a component's analyzers, and hold positions in the order of the declarations, which J fixes (`KeptChoiceJUTest.testDeclarationsInAnotherOrderGiveTheSameOne`).

**For the merged tree.** Only C and J together show that nothing is left:

1. `NeighbourCompilesJUTest`, 14 tests and not the 10 of the batch's record, `SiblingFolderJUTest`, 1, and `ComponentStoreJUTest`, whose `testAnInterfaceOfOneNameInAnotherFolder` is the leak that this branch still has.
2. `Sweep.java`, by the command above. On the merged tree `Formula.openedSizes` and `KindEnv.opened` should no longer grow with the programs, and `Resolver.noSpace` should be false. Any other CHANGED or NEW line that is no constant and is not named here or in BUILT.md is a new leak.

## Decisions

| choice | taken | not taken | what decided it |
|---|---|---|---|
| the thirteenth leak | repaired here, its test first | reported alone | the section's "a leftover is a defect of the compiler, and it is repaired there", the curator's word of 16:44 UTC on 23 December, and P-211 |
| how | the rule ends with the element, in a `finally` | the switch and `resolveOpsNoSpace` deleted; the switch reset at each parse | the switch is the team's, and its idea, a rule for elements, stays; reset at each parse, a literal higher in one file would still change the message of an expression below it |
| `Formula.stackLevel` | reported; then the skeptic repaired it, `69a74dcec9` | leaving it | the curator's word above: a leftover is repaired in the compiler. C edits another place of the file, and the two merge without a conflict |
| the red run | the two test classes compiled into a folder of their own | `ant testOnly` on the tests alone | `ant` would have built the tree a second time for the same lines |
| a ledger row for the thirteenth leak | none | a new row, closed at once | the change repairs it, and a plain gated test holds it (`tests-writing.md`, "How a defect is recorded", way 1) |

## Points to report

- **A kept thing that a neighbour could still see:** `Resolver.noSpace`, above. Repaired.
- **A verdict of the last step that differs between the two drivers:** none. I did not run the step. The rehearsal's run had 496 of 496, and the probe's one difference was a time-out of `CrossComponentDispatchWalk` in its link at a load of 24, which passes alone.

## Defects

- `Formula.stackLevel` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Formula.scala:307-315`) counts the nesting of `forall`, and stops the compiler at ten, 'forall stack overflow'. An exception inside `forall` leaves it raised, for every later compile of the JVM: such a compile then stops at a smaller nesting, or, after that stop itself, never. No program showed it: it was 0 after each of the 1,484 compiles of the sweep, and none reaches ten. Repaired in `69a74dcec9`; `FormulaJUTest.testImpliesAfterOneThatAnExceptionEnds` was red before, 'forall stack overflow'.
- A call that passes an overloaded function beside an argument of its result's type is taken or refused by the order of the function's declarations. The base does the same. Two tests hold it, and its row is in `record.md`; `SKEPTIC.md`, "What stays open".
- Of the three things that BUILT.md left ("Three that are not right"), two are as they were. The third, the identity hash in the name of an inference variable, is now its number (`167c426a31`).
