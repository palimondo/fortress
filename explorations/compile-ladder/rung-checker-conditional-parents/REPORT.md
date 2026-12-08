# Rung C of climb batch 38c: conditional parents, a value trait's extenders, an abbreviated array type in an extends clause

- problem: the five rows' reproducers refused or accepted on the base, `bec5d583c4`: R-1240 (`explorations/fortress-gap-ledger.md:412`), R-1252 (`:413`), R-1259 (`:414`), R-1260 (`:291`), R-1302 (`:674`).
- spec: `Specification/basic/trait-parameters.tex:386-399` ("Where Clauses", a type "extends the entry's type exactly where the constraints hold"); `Specification/basic/traits.tex:957-960` ("Value Traits"); `Specification/basic/expressions/aggregate.tex:129-137` ("Array Expressions", the abbreviated array type).
- precedent: the subtype relation's reading of a conditional parent, `TypeAnalyzer.withConditionalParents` and `condition` (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:1010-1029` at `bec5d583c4`); `STypesUtil.providedAndOverridden`'s `heldFor` (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1743-1751`); walk's `FTraitOrObject.enforceValueness` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/FTraitOrObject.java:102-109`); `TypeNormalizer.normalize` (`ProjectFortress/src/com/sun/fortress/compiler/typechecker/TypeNormalizer.java:38`).
- deviation: `ancestors` decides a conditional parent's constraints to a yes or no (`TypeAnalyzer.scala:1039-1045`), where the subtype relation keeps them as a formula: an undecided constraint, as on an inference variable, leaves the parent out; the provider's readings drop a constraint on a type variable that the analyzer does not bind, as `heldFor` does (`OverloadingChecker.scala:558-562`).
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeHierarchyChecker.scala` (each in the team's tree at `a874948ac`).

One launch worked this rung. Branch `wip/rung-checker-conditional-parents`, cut from `bec5d583c4`, seeded from `/home/user/fortress-base38c` (the seeding script exited 0).

## What changed and why

Commits, in order, each a row with its test:

1. `84c0217f7d`, R-1240. `TypeAnalyzer.ancestors` (`TypeAnalyzer.scala:1049-1053`) went through `parents`, which drops every conditional entry (`:981-986`), so a conditional parent was an ancestor at no instance. It now adds `heldConditionalParents(t)` (`:1044-1045`): each conditional parent whose constraints hold at the instance, each constraint read by `holds` (`:1039-1040`) through the subtype relation's own `condition` (`:1029-1035`, its bound parameter widened from `BaseType` to `Type`), a constraint on a type variable that the analyzer does not bind held, as there. Instantiation exclusion's `checkP` (`:553-565`) and the overloading checker's `above` (`OverloadingChecker.scala:146-152`) read it, unchanged. Test: `compiler_tests/XXXConditionalParentExclusionChecker` promoted to `ConditionalParentExclusionChecker` (`.fss` renamed, `.test` rewritten): a link and a run that prints `3`, `run_out_equals=3\n`.
2. `da09461552`, R-1302. Run once after commit 1, the expected-failure test still showed the refusal (below), so the fix is in `checkProvider` (`OverloadingChecker.scala:527-608`). It checked every declaration a provider provides with one oracle at the provider's static parameters. It now walks the provider's hierarchy once (`reach`, `:544-569`), noting for each declarer the sets of conditional entries' constraints under which the provider reaches it; the readings are the closure of those sets under union (`:576`); for each name, the declarations provided in each reading are checked together, with the reading's constraints holding (an analyzer extended by them as a where clause, `:570-573`, `:586-589`, as `heldFor` builds it), a reading that adds no declaration skipped, and a pair refused in an earlier reading reported once (`:598-601`). `typeAnalyzer` and `staticParamsInScope` are swapped for the reading and restored, so `toFunctionalMethodArrows` and the overload memo's key read them. Test: `compiler_tests/XXXOverloadConditionalExtensionChecker` promoted to `OverloadConditionalExtensionChecker`, a typecheck that passes.
3. `98de856308`, R-1252. `TypeAnalyzer.excludesClause` (`:1088-1103`) gathered the `excludes` clauses of every `extends` entry, so a type inherited a conditional parent's clause at every instance. It now follows `parents` only (`:1097`), so its memo (`TraitTable.memoExcludesClause`) stays a function of the type, and the exclusion test's `checkEC` (`:531-538`) reads the clauses of every ancestor with the type itself, the ancestors of commit 1, which `checkP` now shares (`:529-530`). `TypeHierarchyChecker` asks exclusion of the analyzer, so its checks follow. Test: `compiler_tests/XXXConditionalParentExcludesChecker` promoted to `ConditionalParentExcludesChecker`, a compile that passes, with a case added where the clause holds: `f(x: P[\Yes\])` beside `f(x: B)` is valid, `P[\Yes\]` inheriting `A`'s `excludes { B }`.
4. `55af51821f`, R-1259. The checker read the modifier `value` nowhere. `TypeHierarchyChecker.checkDeclComprises` (`TypeHierarchyChecker.scala:311-314`) now refuses a declared trait or object without `value` whose `extends` entry names a trait declared `value`, in walk's words: 'O: non-value subtype of value type T'. Test: `compiler_tests/NonValueBelowValueTraitChecker.fss` with `XXXNonValueBelowValueTraitChecker.test`, `compile_err_contains=non-value subtype of value type`.
5. `bea7b62fae`, R-1260. `StaticChecker.checkCompilationUnit` builds the `TypeHierarchyChecker` on the index made before the checker's normalizer (`ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java:189`, the normalizer at `:210`, the index rebuilt at `:211`), and runs `checkDeclComprises` after it (`checkAcyclicHierarchy`, `:219`) with an analyzer over the normalized trait table. So `object O extends Holder[\RR64[3]\]` was compared, written abbreviated, with its own parent `Holder[\Array1[\RR64,0,3\]\]`, and `checkP` found the two instances different: 'Type O excludes Holder but it extends Holder.' The check now reads each entry as the normalizer writes it (`TypeHierarchyChecker.scala:288-293`, `TypeNormalizer.normalize`). Test: `one_library_tests/AbbreviatedArrayExtendsOneLibrary` (`compile`, `run`, `run_out_contains=holder`).
6. `d5b9919e88`: step 7's list gains `tests/NonValueBelowValueTypeWalk.fss` and `tests/NonValueOfValue.fss` under the one library (below).

The brief read `checkDeclComprises` as running before the normalizer (`StaticChecker.java:188-189`): it runs after it (`:219`), on the index built before it (`:189`), which has the same effect.

## Runs: the failure on the base, the pass after

Each failing run below ended before the first build of an edit, which started about 05:56Z; the R-1302 run is on commit 1's build, the code before its own edit, as the brief orders.

R-1240, R-1252 and R-1259, at 05:54:12Z on `bec5d583c4` with the tests added:

    Expected failure: ConditionalParentExclusionChecker.test red, its link refused: 'Invalid overloading of f in component ConditionalParentExclusionChecker' (checkP finds no G[\ZZ32\] above P[\Yes\]); its run then fails, no class
    Expected failure: ConditionalParentExcludesChecker.test red, its compile refused: 'Types P[\String\] and B exclude each other.'
    Expected failure: XXXNonValueBelowValueTraitChecker.test red, 'Saw wrong failure' or no failure: the program compiles on the base
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base1 ProjectFortress/compiler_tests ConditionalParentExclusionChecker.test ConditionalParentExcludesChecker.test XXXNonValueBelowValueTraitChecker.test
        Invalid overloading of f in component ConditionalParentExclusionChecker:
         P[\Yes\]->ZZ32 @ ProjectFortress/compiler_tests/ConditionalParentExclusionChecker.fss:12:1-24
        Types P[\String\] and B exclude each other.  Both must not extend them.
    3) ProjectFortress/compiler_tests/NonValueBelowValueTraitChecker(...)junit.framework.AssertionFailedError: Saw wrong failure. compile
    Tests run: 4,  Failures: 4,  Errors: 0

R-1260, at 05:54:26Z on `bec5d583c4`:

    Expected failure: AbbreviatedArrayExtendsOneLibrary.test red, its compile refused: 'Type O excludes Holder but it extends Holder.'; its run then fails
    $ FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base2 ProjectFortress/one_library_tests AbbreviatedArrayExtendsOneLibrary.test
    . compile ProjectFortress/one_library_tests/AbbreviatedArrayExtendsOneLibrary ProjectFortress/one_library_tests/AbbreviatedArrayExtendsOneLibrary.fss:6:18-33:
        Type O excludes Holder but it extends Holder.
    Tests run: 2,  Failures: 2,  Errors: 0

R-1302, its expected-failure test run once after commit 1's fix, at 05:58:02Z, the refusal still shown:

    Expected: ... XXXOverloadConditionalExtensionChecker.test run once after R-1240's fix: green if the refusal 'Invalid overloading of f in trait G' still shows, red 'Saw wrong failure' if it type checks
    $ ONE_JVM=1 .../junit.sh r1240 ProjectFortress/compiler_tests ConditionalParentExclusionChecker.test XXXOverloadConditionalExtensionChecker.test
        Invalid overloading of f in trait G:
         (A[\T\], T)->String @ ProjectFortress/compiler_tests/XXXOverloadConditionalExtensionChecker.fss:6:3-23
     Saw expected failure

then promoted and seen failing on commit 1's build, at 06:01:10Z:

    Expected failure: OverloadConditionalExtensionChecker.test red on the code before R-1302's edit (R-1240's build): its typecheck refused, 'Invalid overloading of f in trait G'
    $ ONE_JVM=1 .../junit.sh r1302pre ProjectFortress/compiler_tests OverloadConditionalExtensionChecker.test
        Invalid overloading of f in trait G:
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

The R-1252 test with its added case, on the old code (`old-fortress.sh` from the base build), at 06:06:38Z:

    Expected failure (old code): ConditionalParentExcludesChecker.test red, its compile refused: 'Types P[\String\] and B exclude each other.'
    $ explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base38c <tree>/tmp/old-caches junit <tree>/ProjectFortress/compiler_tests/ConditionalParentExcludesChecker.test
        Types P[\String\] and B exclude each other.  Both must not extend them.
    File ConditionalParentExcludesChecker.fss has 4 errors.
    Tests run: 1,  Failures: 1,  Errors: 0

The first expected-failure test added, shown red on a deliberate change: with `object O` declared `value object O` for one run, after the fix, at 06:08:58Z, then restored:

    Expected: XXXNonValueBelowValueTraitChecker.test red, 'Saw wrong failure', with O declared value for this one run: the program compiles
    $ ONE_JVM=1 .../junit.sh r1259red ProjectFortress/compiler_tests XXXNonValueBelowValueTraitChecker.test
    1) ProjectFortress/compiler_tests/NonValueBelowValueTraitChecker(...)junit.framework.AssertionFailedError: Saw wrong failure. compile
    Tests run: 1,  Failures: 1,  Errors: 0

The passes, in the last runs after the last change of code, `ant testQuick` and `ant testOneLibrary` on `bea7b62fae`:

    $ ant testQuick
    [junit]  compile .../compiler_tests/ConditionalParentExcludesChecker  OK (time = 252ms)
    [junit]  typecheck .../compiler_tests/OverloadConditionalExtensionChecker  OK (time = 16ms)
    [junit]  compile .../compiler_tests/NonValueBelowValueTraitChecker  Saw expected failure
    [junit]  link .../compiler_tests/ConditionalParentExclusionChecker  OK (time = 193ms)
    [junit]  run .../compiler_tests/ConditionalParentExclusionChecker (352ms) Passed
    $ ant testOneLibrary
    [junit]  compile .../one_library_tests/AbbreviatedArrayExtendsOneLibrary  OK (time = 42ms)
    [junit]  run .../one_library_tests/AbbreviatedArrayExtendsOneLibrary (759ms) Passed

## The whole tracks

On `bea7b62fae`, after the last edit, once each:

    $ ant testQuick
    [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 87.455 sec     (library)
    [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 127.113 sec   (othercompiler)
    [junit] Tests run: 1951, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 440.343 sec  (compiler)
    BUILD SUCCESSFUL
    Total time: 7 minutes 24 seconds
    $ ant testOneLibrary
    [junit] Tests run: 80, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 190.12 sec
    BUILD SUCCESSFUL

## Where the fix belongs, and the precedent

`explorations/coordinator/map/modules-and-phases.md`, B.6 and B.7: the type checker and the overloading check, Scala under `scala_src/`, run by the compiled path only (walk switches the checker off), so the fixes touch no walk code. The record names each site (section 10 of `compile-ladder/rung-checker-conditional-extension/REPORT.md`; the brief's "Files").

The precedent for a conditional parent is the subtype relation's: `withConditionalParents` and `condition` (`TypeAnalyzer.scala:1010-1029` at the base), which reads a constraint as a formula and a constraint on a type variable that the analyzer does not bind as holding. `heldFor` (`STypesUtil.scala:1743-1751`) builds the same constraints into an analyzer by a where clause. Neither file had another reader of the parents that applied the condition: `ancestors` is the one reader of the parents, and the seven call sites in `scala_src` read it (`TypeAnalyzer.scala:546`, `OverloadingChecker.scala:149`, `Formula.scala:610`, `TypeHierarchyChecker.scala:92`, `Functionals.scala:474`, `:1437`, `:2196` at the base). The valueness check follows walk's (`FTraitOrObject.java:102-109`), which reads the direct `extends` entries and the declaration's own modifier.

## What the specification settles

- R-1240, R-1252, R-1302: "the declared trait or object extends the entry's type exactly where the constraints hold: an instance whose static arguments satisfy them is of that type, and an instance whose static arguments do not satisfy them is not" (`trait-parameters.tex:389-392`). So an ancestor, the `excludes` clauses inherited and the declarations inherited are the conditional parent's exactly where its constraints hold.
- R-1259: "all subtraits of that trait must also have the modifier \KWD{value}, and all objects extending that trait are required to be value objects" (`traits.tex:957-960`).
- R-1260: an array type `Array`k`[\T, 0, n0, ...\]` "can be abbreviated as T[n0, ...]" (`aggregate.tex:129-137`): the abbreviation is the trait type.

## The readers of section 10, changed and left

- `TypeAnalyzer.ancestors`: changed (commit 1). Its readers follow: instantiation exclusion's `checkP` (the test), the overloading checker's `above`, the solver's single-lower-bound heuristic (`Formula.scala:610`, whose candidates it verifies), the hierarchy check of an object expression (`TypeHierarchyChecker.scala:92`) and `Functionals.scala:474`, `:1437`, `:2196` (numeral readings and the generator test). No program here runs `above` differently: two probes, a generic trait `Q[\E extends Fine\] comprises { R[\E\] }` with an abstract `num(self)` and `object R[\E extends Fine\]` implementing it, its parent `Q[\E\]` written unconditionally (`AboveUncond`) and under `where { E extends Fine }` (`AboveCond`), both compile on the base and after, and both run `1` after (below); `above` is changed through `ancestors`, read in the code.
- `TypeAnalyzer.excludesClause`: changed (commit 3), with the exclusion test's `checkEC`.
- `ExclusionOracle.transitivelyExcludes`: left. No code constructs an `ExclusionOracle`: `grep -rn 'new ExclusionOracle\|ExclusionOracle(' ProjectFortress/src` prints only its own class line (`ExclusionOracle.scala:48`); `StaticChecker.java:43` and `OverloadingJUTest.scala:20` import it and use it nowhere. No program reaches it, so no test can show a fix, and the rule is the test first.
- `TypeHierarchyChecker`: its exclusion questions (`checkDeclComprises`, `:302`, `:315`) go through the analyzer, so commits 1 and 3 change them; commit 5 changes how `checkDeclComprises` reads the entries. Left: `checkDeclSelfParams`, `checkDeclAcyclicity`, `checkAcyclicity`, `everyKnownSubtypeListed` and `extendsContains`, which read the clause itself for acyclicity, self parameters and the extenders of a `comprises` clause, where a conditional entry is an entry; the section names no defect of them and no run shows one. `checkDeclComprises` still checks the declared type's own conditional entry against its other entries without the entry's constraints, as `trait-parameters.tex:396-399` says of "the other entries of its extends clause".
- `STypesUtil`'s members a type inherits and the override relation: rung D's file, R-773's mechanism; left.
- Walk's type hierarchy and the code generator's class (R-774): outside the checker; left.
- The overloading check of each provider (R-1302): after commit 1, still refused ('Saw expected failure' above), since `checkProvider` read the pair with one oracle; after commit 2, the typecheck passes.

## Old code against new

Each probe under `timeout -k 5 120`, the old code by `old-fortress.sh /home/user/fortress-base38c <tree>/tmp/old-caches`, the new from the tree with a private caches folder:

- `AboveUncond`, `AboveCond` (above): old, compile rc 0 each; new, compile rc 0 and `run` prints `1` each.
- `HeldDrop`: `trait P[\E\] extends { A where { E extends Fine } }`, `trait A excludes { B }`, `f(x: P[\String\])` beside `f(x: B)`. Old: compile rc 0. New: 'Invalid overloading of f in component HeldDrop: B->ZZ32 ... and P[\String\]->ZZ32'. `P[\String\]` does not extend `A`, so it does not exclude `B`: an object that extends `P[\String\]` and `B`, as the R-1252 test's `Both`, is a value of both. The new answer is the specification's.
- `AbbrevObjOnly`, under the compiler's prelude: `trait Holder[\T\] end`, `object O extends Holder[\RR64[3]\] end`. Old: 'AbbrevObjOnly.fss:4:18-33: Type O excludes Holder but it extends Holder.', rc 255. New: 'Exception in thread "main" java.lang.RuntimeException: Not in the trait table: CompilerLibrary.Array1', rc 1: the prelude declares no array type, and the entry now meets R-1087's crash, as `RR64[3]` at a parameter type already did.
- `AbbrevPrelude`, the R-1260 test's program under the prelude: old and new both crash, 'Not in the trait table: CompilerLibrary.Array1', old at the parameter of `name` (`:6:17-22`), new at the entry (`:5:26-31`).

## The stages and the checker's time

The count stage, timed, in one session, with the same command (`time explorations/coordinator/tools/checker-count/run.sh $W/tmp/rung-checker-conditional-parents/count/$N.txt $W/tmp/rung-checker-conditional-parents/count/$N`, under `nice -n 19`), `base` from the base build before the first edit, `change` from this tree at `bea7b62fae`, all five fixes committed. Machine: nproc 4, Intel(R) Xeon(R) Processor @ 2.30GHz, 2300.000 MHz, openjdk 25.0.5.1, FORTRESS_THREADS=1; load at start 2.91 (base) and 3.91 (change), rung D running beside.

    base     real 1m21.996s   user 2m4.953s
    change   real 1m21.016s   user 2m2.247s

`diff base.txt change.txt` prints nothing; the two `run.txt` files, each tree path and scratch path replaced by one word, are equal. Both tables read '#total 0', '#locations 0', '#crash none', '#shadow matches the tracked StaticChecker'. The `change` table is the count's after on the final tree; `diff explorations/compile-ladder/climb-batch-38b/gate/checker-count.txt` against it prints nothing.

The second pass: a JFR profile of the same checker run on `bea7b62fae` (`-XX:StartFlightRecording=...,settings=profile`, 4,791 execution samples). The rung's code is under 1 % of the samples: `heldConditionalParents` 13 (0.3 %), `conditionalParents` 20 (0.4 %), `excludesClause` 20 (0.4 %), the provider walk `reach` 2, `TypeNormalizer.normalize` 1; `ancestors` 87 (1.8 %, most of it its own recursion, before the rung as after). The top frames: `Walker.walkCases7$` 6.8 %, `walkCases5` 3.7 %, `walkCases4` 3.5 %, `List.prependedAll` 3.4 %, `BoxesRunTime.equals2` 3.3 %; under `checkProvider` (24.7 % inclusive) `checkOverridingReturnType` takes 784 samples (16 %), a member this rung does not edit. No gain within the rung's code: the pass changes nothing, so no `pass` run and no second `ant testQuick`; the `change` results stand. No memo was added, so no audit.

The distance stage on `bea7b62fae` (`explorations/coordinator/tools/distance/run.sh tmp/rung-checker-conditional-parents/distance-postedit.txt tmp/rung-checker-conditional-parents/dist-post`): '#total 0', every '#kind' 0, '#crash none', '#seconds 115 FortressLibrary 72', '#shadow every shadow edit matched the tracked sources'.

    $ explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-38b/gate/distance.txt tmp/rung-checker-conditional-parents/distance-postedit.txt
    DISTANCE SAME   0

`dist-post/errors.tsv` holds its header alone, and `explorations/compile-ladder/gate/distance-sites.tsv` holds its header alone: no site moved. No code change followed either stage's start.

## The interpreter's suite on the compiled path

The programs of `ProjectFortress/tests/` that the list did not hold and that the change can make pass: the walk refusal tests of a non-value type below a value trait, whose `.test` files name walk's words, `tests/NonValueBelowValueTypeWalk.fss` (`load_exception_contains=non-value subtype of value type Stamp`) and `tests/NonValueOfValue.fss` (`... value type T`); no program of `tests/` writes an abbreviated array type in an `extends` clause, and the one with a conditional entry, `XXXConditionalExtensionTypeTestWalk.fss`, tests the run time (R-774). Each on two lines:

    $ explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-checker-conditional-parents/suite-list.tsv - tmp/rung-checker-conditional-parents/suite tmp/rung-checker-conditional-parents/suite-out
    LISTED	4	PASS 4	FAIL 0	LEAVES 0	GONE 0
    tests/NonValueBelowValueTypeWalk.fss	one	listed	PASS	refused at compile as its .test names
    tests/NonValueOfValue.fss	one	listed	PASS	refused at compile as its .test names

Both join `explorations/compile-ladder/gate/suite-compiled.tsv` under the one library (`d5b9919e88`).

## Sentences of the specification made false

- `Specification/appendices/changes.tex:239-241`, Appendix I, "Conditional extension", Effect. Before: "Its other readers of an \KWD{extends} clause, the members a type inherits and its checks of the type hierarchy, read the entry as extended at every instance." After: "Its readers of a type's ancestors and of the \KWD{excludes} clauses that it inherits, which its exclusion test and so its checks of the type hierarchy read, and its overloading check of the declarations that a type provides, read the entry where the constraints hold; its other readers, the members a type inherits and the checks of the hierarchy's acyclicity and of a \KWD{comprises} clause's extenders, read the entry as extended at every instance."
- `grep -rn '~1240\|~1302\|~1252\|~1259\|~1260' Specification --include=*.tex` prints nothing in the tree: no sentence names a closed row.
- No sentence of the specification says that the checker accepts a reference object below a value trait or refuses an abbreviated array type in an `extends` clause (`grep -n -i 'non-value\|abbreviat' Specification/appendices/changes.tex` names neither).

Beside the specification, these sentences of the record and the skill become false (the gather and the skill writer correct them; record.md quotes them with the words that make them true): F-255's sentences on `ancestors`, `excludesClause` and the provider's check; F-268's "written abbreviated, as `RR64[3]`, the checker refuses the declaration against either library (R-1260)"; the `fortress-repo` skill's `references/compiler.md`, "What the compiled path cannot compile yet": "With one there, the checker refuses the declaration on either library: `object O extends Holder[\RR64[3]\]` gives 'Type O excludes Holder but it extends Holder.' (ledger R-1260). Write the type in full, as `Array1[\RR64,0,3\]`, and compile against the one library."

## Open rows that cite the edited files (P-180, fork X3)

Each stays: it lies outside the members this rung's section names, or needs a decision.

- `TypeAnalyzer.scala`: R-18 (type aliases), R-406 (instantiation exclusion does not compare boolean arguments: `checkP`'s `cP`, whose arguments the rung does not touch), R-712, R-751, R-752, R-756 (CONTESTED), R-767, R-803 (inference and `where`-clause variables), R-850 and R-682 (CONTESTED: variance, size families), R-1013 (a functional method as a value).
- `OverloadingChecker.scala`: R-817, R-835, R-1073, R-545 (CONTESTED), R-813, R-814, R-894 (CONTESTED), R-918 (`checkDuplicatesBesideLibrary`), R-1096, R-1304 (walk's setter check): none is in `checkProvider`'s per-name loop or in `above`.
- `TypeHierarchyChecker.scala`: R-414 (the declaration rule at a static-parameter argument, the pair check of `checkDeclComprises` at `:302`, not small: it is instantiation exclusion with a static parameter), R-354, R-487, R-489, R-490 (`comprises` checks), R-371 and R-597 (walk).
- `compiler/StaticChecker.java` (R-1286, R-1292) is not edited.

## Points to report

- Each row's fix: R-1240, `TypeAnalyzer.ancestors` with `heldConditionalParents`, `holds` and `condition`'s parameter (`TypeAnalyzer.scala:1029-1053`); R-1302, `OverloadingChecker.checkProvider` (`OverloadingChecker.scala:532-602`); R-1252, `TypeAnalyzer.excludesClause` and the exclusion test's `checkEC` (`TypeAnalyzer.scala:527-538`, `:1084-1103`); R-1259, `TypeHierarchyChecker.checkDeclComprises` (`TypeHierarchyChecker.scala:311-314`); R-1260, the same member's reading of its entries (`TypeHierarchyChecker.scala:288-293`).
- Each test, failing on the base and passing after (above); promoted: `XXXConditionalParentExclusionChecker` to `ConditionalParentExclusionChecker`, `XXXOverloadConditionalExtensionChecker` to `OverloadConditionalExtensionChecker`, `XXXConditionalParentExcludesChecker` to `ConditionalParentExcludesChecker`; new: `NonValueBelowValueTraitChecker` with `XXXNonValueBelowValueTraitChecker.test`, `one_library_tests/AbbreviatedArrayExtendsOneLibrary`.
- Rows not small: none.
- The readers of section 10 changed and left, and the provider's check after commit 1 and after its own: above.
- Types below a value trait without `value`: none in `Library/`, `ProjectFortress/LibraryBuiltin/` or the compiled test folders (`library_tests/`, `other_compiler_tests/`, `compiler_tests/` but the new test, `one_library_tests/`, `parser_tests/`): each extender of `AnyMaybe`, `Maybe`, `AnyUniqueItem`, `UniqueItem`, `Lazy`, the prelude's `Maybe` and `Option`, and the tests' `TestMaybe`, is declared `value`. Walk's two refusal tests, `tests/NonValueBelowValueTypeWalk.fss` and `tests/NonValueOfValue.fss`, are now refused compiled in walk's words, and join step 7's list.
- The stages on the final tree against the comparand: count equal, 'DISTANCE SAME 0'; the checker's time 82.0 s base, 81.0 s change (above).
- The sentence of the specification made false, before and after: above.
- Open rows citing the edited files: above.
- A file edited beyond those named: none. `explorations/compile-ladder/gate/suite-compiled.tsv`, which step 10 of the brief names.
- Reserved points: a model line: none; a line of the library or of a team test whose verdict under the checker changes: none (the count equal, the distance 'SAME 0', `ant testQuick` and `ant testOneLibrary` green); a type of the prelude that the checker now refuses: none (the library order compiles each prelude component rc 0 after each build). Under the prelude a program's abbreviated array type in an `extends` entry now crashes the checker where it was refused (`AbbrevObjOnly`, above), R-1087's crash.

## Decisions

No decision of the curator covers these beyond fork C1, which each follows.

1. R-1240, `ancestors` decides each conditional parent's constraints to a yes or no (`holds`, `isTrue` of `condition`'s formula), and stays a set. Ways not taken: a formula over the constraints in `checkP` alone, more exact for inference variables, but leaving `above`, the solver's heuristic and `Functionals` without the parent; adding the conditional entries to `parents`, which is memoized by the type (`TraitTable.memoParents`) and which the subtype relation reads beside `withConditionalParents`, so a parent read twice; a new member beside `ancestors` for `checkP` only. A constraint on an unbound type variable is held, as `condition` reads it for the subtype relation.
2. R-1302, readings inside `checkProvider`. Ways not taken: one oracle for each pair, which `checkOverloading(...)` would need, a member the section leaves alone, and which loses the third declarations that the Meet Rule reads; a fix in `providedAndOverridden`, in `STypesUtil.scala`, rung D's file; reading only the conditional declarations under their constraints, which leaves the pairs of two conditional declarations from different entries unread. The duplicate refusals of later readings are dropped by text.
3. R-1252, the memo kept a function of the type: `excludesClause` follows the unconditional parents and `checkEC` adds the clauses of the held ancestors. Ways not taken: keying the memo by the analyzer's context (`TraitTable.scala`, a file the section does not name); carrying each clause's constraints as a formula, as the subtype relation does, which `checkEC` could read, but at the cost of a second walk of the hierarchy where `checkP` already computes the ancestors.
4. R-1252, `ExclusionOracle.transitivelyExcludes` left (above). Way not taken: an edit with no test.
5. R-1252, a case added to the promoted test where the clause holds, so that the fix cannot drop a held clause unseen; the test was seen failing on the old code with the case in it.
6. R-1259, the refusal's words are walk's, the declaration's name then the entry, in the entry loop of `checkDeclComprises`, where the section places it. Ways not taken: a check method of its own; checking object expressions, which are no declared types and whose walk reading is not traced; reading inherited entries, which walk does not.
7. R-1260, the entries read through `TypeNormalizer.normalize` inside `checkDeclComprises`. Ways not taken: running the hierarchy check after the normalizer on the new index in `StaticChecker.java`, which would make the count stage's instrumented copy of that file stale (`explorations/coordinator/tools/checker-count/run.sh:40-44`, its `#shadow` row) and change every check that reads the old index; reading the declared type's index from the analyzer's trait table.
8. The R-1240 test prints the sum and checks it, `run_out_equals=3\n`, as the brief's "a run that prints ... 3" reads, in place of `assert` and `PASS`.
9. The second pass changes nothing: the profile puts the rung's code under 1 %.

## Defects and their homes

- R-1240, R-1302, R-1252, R-1259, R-1260: home 1, repaired, each with its plain gated test (above).
- Under the compiler's prelude, an abbreviated array type in an `extends` entry crashes the checker, 'Not in the trait table: CompilerLibrary.Array1': R-1087's crash, which the entry now meets as a parameter type already did. Home 3, R-1087's existing row, its whole new line in record.md: the prelude declares no array type until the switch-over, and no gated test can pass while the checker crashes.
- `ExclusionOracle` is constructed by no code (`grep`, above); no run shows a defect of it.

## Commands worked out

- The checker's profile: the count stage's java line, with `-XX:FlightRecorderOptions:stackdepth=256 -XX:StartFlightRecording=filename=<f>.jfr,settings=profile,dumponexit=true`, on the stage's scratch classes (`-cp "<scratch>/classes:$(bin/fortress_classpath | tail -1)" WorldFlip -stop check Library/FortressLibrary.fss`), then `jfr print --events jdk.ExecutionSample --stack-depth 256 <f>.jfr` and a count of frames.

## Rules for the skills

- The setup lines are needed in every call that starts a JVM, also for a script run in the foreground: a call without them ran Java 21, 'UnsupportedClassVersionError: com/sun/fortress/Shell has been compiled by a more recent version of the Java Runtime (class file version 69.0)' (twice in this rung, each rerun with the setup).
- `fortress junit` on a compiled `.test` compiles a missing library jar itself where the caches lack it (a link passed on caches that held four of the five prelude jars); run the library order after a build anyway, as `build-and-caches.md` says.
