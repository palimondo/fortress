# The checker's repeated comparisons, answered once

problem: the checker's work over the library grew from 383.0 to 602.7 million tree nodes with the four small integer types; three habits make 86 % of the rise: `explorations/perf-probes/checker-library-growth/REPORT.md:12`
spec: none; the specification says nothing on the checker's time (`grep -rniE 'memoi|checking time|time of (the )?(checker|type check)' Specification/basic Specification/basic-lib --include=*.tex` prints no line)
precedent: the exclusion memo `dExc`, whose rule F-235 states: `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:429`; the tests' form: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ReductionMemoJUTest.scala:13`
deviation: `TypeAnalyzer.answered` is one memo with the judgement's name in its key, where `dExc` has a map of its own: `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:463`
deviation: a shared answer is not copied into the analyzer's own map, as `dExc` copies it: `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:476`
deviation: the memo of a type's coercion arrows has no switch, since its answer depends on the table and the name alone: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TraitTable.scala:172`
historical: eight files of the 2012 tree, all under `ProjectFortress/src/com/sun/fortress/scala_src/`: `overloading/OverloadingOracle.scala`, `typechecker/CoercionOracle.scala`, `typechecker/TraitTable.scala`, `types/TypeAnalyzer.scala`, `types/TypeSchemaAnalyzer.scala`, `types/TypeSchemaAnalyzerJUTest.scala`, `useful/SExprUtil.scala`, `useful/STypesUtil.scala`

(In the five kinds of line above, a kind with several entries has a line for each.)

## 1. What changed and why

The four patches of `explorations/perf-probes/checker-library-growth/patches/`, a commit each, in order, one build after the last. They change no answer of the checker.

| commit | patch | what it does |
|---|---|---|
| 7b303ecee0 | `1-type-of-a-reference` | compares a reference's types only within one outline, and builds the two intersections only where they are used |
| 6ae7cb4275 | `2-answers-asked-once` | `TypeAnalyzer.answered`, a memo of yes-or-no judgements on two types, for the ranking of candidates and for "does it coerce" |
| 4811f55792 | `3-coercions-of-a-type` | keeps the coercion arrows of a type without static arguments in the trait table; refuses an argument at once where nothing is to infer |
| 9800646599 | `4-overloading-without-inference` | compares two domains without static parameters by plain subtyping; `TypeSchemaAnalyzer`'s three maps go through `answered` |
| 80be5e7e54 | the two unit tests | section 2 |

**Each patch as applied is the probe's file.** For each commit, the added and removed lines have the patch's hash (`git show --format= HASH | grep '^[+-]' | grep -v '^+++\|^---' | sha256sum`, and the same `grep` on the patch file):

    7b303ecee0 patch 1: commit beedcab104c4595d file beedcab104c4595d
    6ae7cb4275 patch 2: commit 13c5bf85871592e4 file 13c5bf85871592e4
    4811f55792 patch 3: commit 5b1614a9e1b7eba3 file 5b1614a9e1b7eba3
    9800646599 patch 4: commit b687532a1ded7b2d file b687532a1ded7b2d

Only places moved: `CoercionOracle.scala`'s hunks by 1 line, `STypesUtil.scala`'s by 11. Seven commits edited the checker between the probe's base e95e207f4e and this one (`git log e95e207f4e..a45ec22ded -- ProjectFortress/src/com/sun/fortress/scala_src`), none of them inside a hunk.

**Where the fix belongs:** in the checker's shared code, where the probe put it. No path names a type or a function of the library.

## 2. The two unit tests

No Fortress program can observe an amount of work, so the tests are unit tests. The misc track of `testFast` runs both classes.

**The first:** `TypeSchemaAnalyzerJUTest.testRemoveDuplicatesComparesOnlyTypesOfOneOutline`. 32 types of 16 outlines, each written twice; `removeDuplicates` must keep each once, in its place, and make at most 16 comparisons. The counter is an override of `syntacticEq`, so the same test compiles on both codes.

On the base's code, in this worktree before the patches were applied (`FORTRESS_THREADS=4 ant testOnly -DtestPattern=TypeSchemaAnalyzerJUTest`; it ended at 04:59 UTC, the patches were committed after it and first built at 05:07):

    Expected failure: TypeSchemaAnalyzerJUTest reports testRemoveDuplicatesComparesOnlyTypesOfOneOutline failed by its count, AssertionFailedError '32 types of 16 outlines take 256 comparisons'; its other four tests pass

    [junit] Tests run: 5, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 2.181 sec
    [junit] Testcase: testRemoveDuplicatesComparesOnlyTypesOfOneOutline took 0.028 sec
    [junit] 	FAILED
    [junit] junit.framework.AssertionFailedError: 32 types of 16 outlines take 256 comparisons

On 80be5e7e54, the same command:

    [junit] Tests run: 5, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1.878 sec
    BUILD SUCCESSFUL

**One run before it failed another way.** My first form of the test wrote each type twice up to the name of a type parameter, as `[T](List[T], Aa) -> Aa` and `[U](List[U], Aa) -> Aa`. It failed on its first assertion, 'each type is kept once, in its place', because the base kept all 32. The cause is a defect of the comparison itself (section 5). I rewrote the test with plain types, `(Aa, Bb) -> Aa`, the form of `=`'s declarations on the number types.

**The counts on both trees**, from a scratch program with the test's counter, run once on each tree's classes:

| 32 types of 16 outlines | base: kept, comparisons | this tree: kept, comparisons |
|---|---|---|
| plain | 16, 256 | 16, 16 |
| with a type parameter | 32, 496 | 32, 16 |

**The second:** `AnswersMemoJUTest`, a new class in the form of `ReductionMemoJUTest` and `ExclusionMemoJUTest`. The base has no `answered`, so it has no failing run there. A counter in the judgement gives 1 computation for a question asked twice. The other tests hold the memo's rule: an answer that read no context is shared by the analyzers of one trait table; an answer over a type variable is each analyzer's own, and asking it again counts as a read of the context; a judgement that opened a size is computed each time.

    [junit] Testsuite: com.sun.fortress.scala_src.types.AnswersMemoJUTest
    [junit] Tests run: 5, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.814 sec

## 3. The nearest tests

All on 80be5e7e54, the last change of code.

**The unit classes** of the probe's section 5 with the new one, each by `FORTRESS_THREADS=4 ant testOnly -DtestPattern=CLASS`, each `BUILD SUCCESSFUL`: `TypeSchemaAnalyzerJUTest` 5 tests, `AnswersMemoJUTest` 5, `TypeAnalyzerJUTest` 4, `ExclusionMemoJUTest` 4, `ReductionMemoJUTest` 3, `TraitTableMemoJUTest` 2, `OverloadingJUTest` 1, `STypesUtilJUTest` 1, `FormulaJUTest` 5, `MethodSizeJUTest` 2. No failure, no error.

**The refusals**, against the prelude, after the library order, each list in one JVM. First, the 103 `.test` files of `compiler_tests/` that have, outside their comments, the words 'ambiguous', 'Invalid overloading', 'multiple declarations' or 'return type'.

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh refusals ProjectFortress/compiler_tests $(cat LIST)
    OK (103 tests)

LIST is what this prints in `ProjectFortress/compiler_tests/`:

    for t in *.test; do grep -v '^#' $t | grep -qiP 'ambiguous|invalid(\\\\s\+|\s)+overloading|multiple(\\\\s\+|\s)+declarations|return(\\\\s\+|\s)+type' && echo $t; done

Then ten that this list misses: the nine whose keys hold only the other half of the Return Type Rule's message, 'should be a subtype of', and `XXXSetterTypeNotGetterType`.

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh more ProjectFortress/compiler_tests XXXGetterReturnTypeNotSubtype.test XXXNatDispRTRChecker.test XXXObjectExpressionDottedReturnType.test XXXObjectExpressionGetterReturnType.test XXXReturnRuleMeetCrossing.test XXXReturnTypeRuleSizeArithCompiled.test XXXSelfTypedMethodWidenedReturn.test XXXSetterTypeNotGetterType.test XXXTieErrorOrderA.test XXXTieErrorOrderB.test
    OK (10 tests)

**Not run:**

- a whole suite, a demo, a profile or a second pass for speed: the brief leaves them out;
- the distance stage: the section asks for the count stage only. The probe's audit covers the distance stage's fourteen components with no difference, and the batch record's byte oracle covers the merged patches (`explorations/coordinator/CLIMB-BATCH-43.md:48`);
- the interpreter's suite on the compiled path: no answer of the checker changes, so no program that the gate's list lacks can start to pass.

## 4. The count stage

One run of each tree, in one session, `time explorations/coordinator/tools/checker-count/run.sh W/tmp/count/N.txt W/tmp/count/N`:

| run | code | real | user | load at start |
|---|---|---|---|---|
| base | `/home/user/fortress-base43`, a45ec22ded | 449.9 s | 345.3 s | 20.25 13.47 9.52 |
| change | this tree, 80be5e7e54 | 151.7 s | 152.4 s | 23.40 22.46 16.31 |

Machine: nproc 4, `Intel(R) Xeon(R) Processor @ 2.10GHz`, cpu family 6, model 207, cpu MHz 2100.000, booted 2026-12-23 03:30:06, JDK 25.0.5.1, `FORTRESS_THREADS=1`. Other agents' JVMs loaded the machine through both runs.

- **The tables are equal:** `diff base.txt change.txt` prints nothing. Both read `#total 0`, `#locations 0`, `#crash none`.
- **The outputs are equal:** `cmp` on the two `run.txt` files, each tree's path replaced by `TREE`, finds no difference. They have 34 lines each, since the library has no error to print. The strong check of the answers is the probe's comparison of the checked trees.
- **No second pass** for speed: this rung is that pass, by the brief.

## 5. Defects

1. **The comparison of written types never finds two types with a type parameter alike, the same text twice included.** Home 3, the ledger row alone: NEW-Q-1 in `record.md`. No Fortress program is known to show it, and a unit test that passes today would pin the wrong answer.
   - The cause: `TypeSchemaAnalyzer.syntacticEqGeneric` (`types/TypeSchemaAnalyzer.scala:274`) instantiates each parameter's bound with the type's own static arguments (`:301`). A bound declares no static parameter, so `staticInstantiation` finds more arguments than parameters and answers `None` (`useful/STypesUtil.scala:752`), and the comparison answers `false`. Every type parameter has a bound, `Any` where its declaration gives none (`useful/STypesUtil.scala:614`).
   - The run, a scratch program over `TypeParser.typeSchema` and `syntacticEq`, on the base's code in this worktree and again on the patched build, with the same lines from both:

         List[Aa] alike List[Aa]: true
         [T]List[T] alike [T]List[T]: false
         [T]List[T] alike [U]List[U]: false
         bound Some(AND(Object)) instantiated: None

   - It is wider than defect 1 of the probe's report, which names only the types with a lifted static parameter. Patch 1 answers those `false` at once (`:278`), as before.
   - It is not repaired here: a repair changes which types a reference's type holds, and this rung changes no answer.
2. **The slowdown itself.** Home 1: this rung repairs it, held by the test of the amount.

## 6. Sentences of the specification made false

None. No row closes, so there is no `~<row>` to look for.

## 7. Decisions

No decision of the curator covers these but the first, which follows P-148 and the brief.

1. **The patches land as they are.** The way not taken: repairing `syntacticEqGeneric` inside patch 1. The brief lets no rung repair a patch's design, and the repair changes an answer.
2. **The first test uses plain types.** The ways not taken: types with a type parameter, whose right answer the base and the patches both miss (section 5); and asserting only the count for them, which would leave the wrong answer unsaid in a test.
3. **The counter overrides `syntacticEq`.** The way not taken: a counter inside `TypeSchemaAnalyzer`, which is code for a test alone and which the base lacks.
4. **The memo's test is a class of its own beside `TypeAnalyzer`,** as `ExclusionMemoJUTest` is. The way not taken: more tests in `ReductionMemoJUTest`, whose subject is `Formula.reduce`.
5. **The memo's test holds all of the memo's rule, not only 'asked again is not computed again'.** Sharing across contexts is the risk that the probe names for patch 2. The way not taken: the one test that the brief names.
6. **The refusals run are 113 files, chosen by the words of their keys.** The way not taken: the files that hold one of the section's exact phrases anywhere. Those are 88. They miss the ambiguous methods, getters and setters, and the messages 'declared return type is'.

## 8. Points to report

- Each patch as applied: the probe's file, line for line (section 1).
- The two unit tests: 256 comparisons on the base and 16 here; the memo's question asked twice is computed once here, and the base has no memo (section 2).
- The count stage: 449.9 s and 151.7 s, tables equal, outputs equal (section 4).
- An answer of the checker that changes: none found.

## 9. For the skills

- **Commands:** none beyond those quoted here.
- **Rules:** none.
- I ran the scratch counting program once with the base build's classes on the class path, by `java` and not by `old-fortress.sh`, which runs `bin/fortress` only. It had a private caches folder in this worktree, and `git status` in the base build stayed clean.
- **Questions for the curator:** none.
