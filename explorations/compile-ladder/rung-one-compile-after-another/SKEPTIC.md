# Rung J: the skeptic

Climb batch 44, run 1. Judged: `355c22bfda`, on the base `5f8704a944`. Verdict: **approved**, with the repairs below. The branch held a verdict that went by the compiles before it, the very fault that the rung is for.

## What I attacked

The branch holds the four patches as they are: `git patch-id` of each commit is the patch's. The driver's two new files are those of the rehearsal's tree. The one thing beside the patches is `a8ee057e98`, which the report explains, and which is right: both ways from the parser's switch refuse the expression (`Resolver.java`, `resolvePrefix`, then `resolveInfixStack`).

The probe compiled its programs in two orders, and the worker compared static fields. Neither sees well what goes by identity hashes, since a set of two gives the same order half of the time. So I compiled each program many times over in one JVM.

## Repeat

`Repeat.java` beside this file compiles each program of a list so many times in one JVM, its own entries deleted before each, and compares the exit code, the messages, the analyzed trees and every class file. From `ProjectFortress/`, with a private caches folder `C`, a folder of classes `K` that holds `Repeat.class`, and the lines that set up a call:

    java -XX:+UseCompactObjectHeaders -XX:-OmitStackTraceInFastThrow -Xmx3g -Xss64m -Dfile.encoding=UTF-8 \
        -Dfortress.caches=$C -cp "$K:$(FORTRESS_CACHES=$C ../bin/fortress_classpath | tail -1)" Repeat <list> 5 <out>

Under the one library, set `FORTRESS_LIBRARY=one` and give the `java` line `-Dfortress.library=one`.

| programs | times | the build | what differs |
|---|---|---|---|
| 1,151 of `compiler_tests` | 5 | the worker's | nothing |
| 326 of `parser_tests`, `other_compiler_tests`, `library_tests`, `not_working_*` | 5 | the worker's | nothing |
| 625 of `tests`, those that step 7's list lacks, the one library | 3 | with the first two repairs | the analyzed tree of `ArrayOperatorsBesideLibrary`, in the places that inferred sizes name; the message of a crash that HotSpot drops |
| these two, and 419 of `one_library_tests` | 4 | with all repairs | the parser generator's progress lines, which BUILT.md names |
| 70 of mine | 12 | the worker's | **17 programs**, 11 of them in the exit code and the class files |
| the same 70 | 12 | with all repairs | nothing |

Aside in each row is the tree of a program's own api, which the first compile writes and a later one finds in memory. So the suites' programs do not reach the faults, and the gate would not have shown them.

## The findings

**1. A call's verdict went by the JVM's hashes.** This program compiled with a jar in 12 of 40 compiles in one JVM, and was refused in 28:

    many(x: ZZ32): ZZ32 = 1        many(x: String): ZZ32 = 2      many(x: Boolean): String = "a"
    many(x: ZZ64): Boolean = true  many(x: RR64): ZZ64 = 1        many(x: Character): RR64 = 1.5
    many(x: ()): Character = 'c'
    give[\T, U\](f: T -> U, y: U): U = y
    call(): Any = give(many, true)

    - [\T, U\](T->U, U)->U fits the call's arguments at more than one instance, [\(), OR(Character,Boolean)\], ... and [\ZZ64, Boolean\], ...

The solver takes the first solution that an `Or` of constraints gives (`Formula.slv`, `Formula.un`). A set of more than four goes by hashes, and an inference variable's identity was a `new Object()`, whose hash the JVM draws. Another call of the same function got one of two refusals (`twice(many, many, 1)`).

Repaired in `167c426a31`. The hash of an inference variable is its number (`NodeFactory.InferenceId`), in the way of `TypeAnalyzer.Renamed`, "so a renaming asks the JVM for no identity hash". `Phase.run` counts each phase's own from 1 and gives the count back after, so a check in the midst of another compile, as rung C makes one, does not move the numbers of the one outside. Tests: `NeighbourCompilesJUTest.testTheVerdictOnACallOfManyInstances` and `testAPhaseInsideAnotherGivesBackItsCount`.

    before   F  testTheVerdictOnACallOfManyInstances   the compile's exit code and messages expected:<...fits the call's
                arguments at more than one instance, ...> but was:<...is not applicable to an argument of type ...>
    after    OK

**2. A refusal of an overloading named another pair.** Where three declarations are alike, or a function stands below two functional methods, more than one pair would do, and `OverloadingChecker` named the first that its sets gave. This is leak 11 of BUILT.md at a place that it did not reach. Repaired in `ffed5c95bb`: the four lists that the checks read hold the declarations in the order of their places (`STypesUtil.declaredBefore`, `providedBefore`). Test: `testThePairsOfARefusedOverloading`.

    before   F  testThePairsOfARefusedOverloading   the same compile again expected:<...4:1-20: There are multiple declarations of f ...
    after    OK

**3. `Formula.stackLevel`,** which the worker read in the code and left. After nine exceptions inside an implication, the next compile of the JVM dies at its first one. Repaired in `69a74dcec9` with a `finally`, since the section says that a leftover is repaired in the compiler. The exception is one that programs meet: a matrix type on the prelude gives 'Not in the trait table: CompilerLibrary.Array2' (R-1087). None of mine threw it inside an implication. Test: `FormulaJUTest.testImpliesAfterOneThatAnExceptionEnds`.

    before   E  InterpreterBug: ** bug! forall stack overflow
    after    OK (2 tests)

**4. Lines of the report and the record** that these repairs, or the numbers, made false: corrected in the commit of this file.

## What stays open

**A call that the order of declarations decides,** on the base as here. `give(hh, true)` compiles where `hh(x: ZZ64): Boolean` stands before `hh(x: ZZ32): ZZ32`, and is refused where it stands after it. The attempt with coercion takes the solver's first solution (`Functionals.checkApplicableWithCoercion`, `select`). With five declarations or more it goes by the numbers of the inference variables, so one more generic call above it can turn it. It is always the same in every JVM now, which is this rung's promise. The repair belongs in the choice of a declaration, which rung D moves into a module of its own, so it is not made here. `80f5482e1e` holds the two orders in two tests, and `record.md` has the row.

**Under walk** two programs of one JVM share the Java imports: `ForeignJava.only` starts anew for the compiled path alone. A second program printed the first one's import in a line that walk writes for each. No verdict or value differed, walk refuses no such import, and no test or library imports Java under walk (F-180). I left it.

**A link in one JVM** keeps the components that it linked in memory, so a later command for one of them writes nothing where its files have been deleted since. The driver links in a JVM of its own, and C's store asks the store itself. I left it.

## The questions

- **Is it right?** With the repairs. A compile of my 70 programs gives the same 12 times over. The class files of both libraries are those of the base: `jarcmp.py` on the prelude's 5 jars and the one library's 14, 'jars differing 0' for each.
- **Did the test come first?** Yes. The worker's calls `yAi37S` and `mShHQQ`: `Expected failure:` before each test on the base's build, ten red and one green as named, then the pass at `a8ee057e98`.
- **Does each test say what the specification says?** The refusals that they need are the specification's or a known limit's. None pins a doubtful one: mine on `give` asserts that the verdict stays, not which it is.
- **Is it where it belongs, and complete?** It is with findings 1 to 3. I read the mutable statics of `compiler/`, `nodes_util/`, `parser_util/`, `repository/` and `scala_src/`, and the code generator's sets of declarations, which earlier rungs put in order. I found no other.
- **Is it the smallest change, and does it slow anything?** Yes, and no: below.
- **Has a loud failure become a quiet value?** No.
- **Is the record true?** With the corrections.
- **Where one rung keeps what another empties:** I read C at `2c9f936ae8` and D at `64e4ebcee1`, and found no such place. A trial merge (`git merge-tree`) of this branch with C has no conflict, and with D the known one in `Functionals.scala` alone.

## The checker count

The count stage, once on the base build and once on `167c426a31`. After it only tests changed.

| | total | time |
|---|---|---|
| base | 0 | 139 s |
| `167c426a31` | 0 | 115 s |

The two tables are equal, and so are the two `run.txt` with the paths replaced. Other agents' work ran beside both.

## The tests

At `167c426a31`, or later where the test is newer:

    ant testOnly -DtestPattern=NeighbourCompilesJUTest       Tests run: 14, Failures: 0, Errors: 0
    ... SiblingFolderJUTest 1, FormulaJUTest 6, ConstraintJUTest 4, ReductionMemoJUTest 3, AnswersMemoJUTest 5,
        TypeAnalyzerJUTest 4, TypeSchemaAnalyzerJUTest 5, DispatchInferenceOrderJUTest 1, DispatchOrderJUTest 6,
        GenericFinderOrderJUTest 1, OpenedSizeTableJUTest 2, ClosureTableOrderJUTest 5, ForwarderOrderJUTest 4,
        NarrowingBridgeOrderJUTest 2, MethodSizeJUTest 2, NamingCzarJUTest 3, SyntaxAbstractionJUTest 1: no failure
    junit.sh, 198 .test files of compiler_tests whose messages or inference the repairs touch     OK (239 tests)

`SyntaxAbstractionJUTestAll`, which no gate runs, fails 14 of 17 here and on the worker's build alike.

## For the merged tree

1. `NeighbourCompilesJUTest`, 14 tests, `SiblingFolderJUTest`, 1, `FormulaJUTest`, 6, and `ComponentStoreJUTest`: all pass.
2. `Repeat` by the command above, on the `.fss` files of `compiler_tests`, five times each: no `DIFFER` line but `[FIRST tree <program>-….tfi]`, a program's own api. It takes about ten minutes, and only C and J together show that nothing of the opened types is left without the reset that `Repeat` makes for J alone.
