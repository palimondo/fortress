# Rung K, rung-checker-small-defects: the checker's small defects (climb batch 37)

problem: seven open ledger rows of the compiled checker, each a few lines in one function: rows 842, 768, 839 (the export check), 1074, 1075, 1043 (the numeral joins) and 1129 (an array literal), classed small in `explorations/compile-ladder/plan-37/triage/slice-3.md:57,65,67` and `slice-6.md:62,68,69,88`
spec: `Specification/basic/components/source-code.tex:288-448` ("Export Statements"; the field rule at :407-411); `Specification/basic/expressions/literals.tex`, "Literals", with P-173, for the numeral joins; row 1129 is silent (its row's spec citation), none by `grep -n 'head of empty\|array literal' Specification/basic/expressions/aggregate.tex` finding no rule on a checker crash
precedent: `ExportChecker.scala:863-875` at the base (`equalAbstractMember`, the reverse case, a field for an abstract getter); `ExportChecker.scala:674-681` at the base (`equalStaticArgs`' `SIntArg` case); `Functionals.scala:1434-1435`, `:1410-1415`, `:1450` at the base (`numeralResult`'s `STry` case, `tupleJoin`'s `SIf` case, the `SDo` cases); `Misc.scala:916-917` at the base (the early `return expr` of the same case)
deviation: the getter-and-setter match is in `handleOne` and in `allAbstractsMadePublic` (`ExportChecker.scala:811`, `:851-853`), not in `equalMember`, which compares one pair of members: a settable field needs two of the component's members, and `allAbstractsMadePublic` refused the component's abstract getter as 'not declared in the API'; the refusal tests are named `XXX<Name>.test` over a plain component, the form of `compiler_tests/XXXNumeralWhereRefusedCompiled.test`, since a plain compiled test cannot assert a refusal (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:383-386`); the value-parameter test is two components, `ExportValueParameterNames` and `ExportValueParameterNamesSwapped`, one pair each, not one file
historical: ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:73-955, ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1392-1498, ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala:907-908, Specification/appendices/changes.tex:4855-5598 (all four files are in the 2012 tree; the members edited in Functionals.scala and the Effects edited in changes.tex are the revival's)

One launch worked this rung. The worktree was seeded by `seed-worktree.sh` (exit 0, 6 s) and the branch pushed.

## What changed and why

Each row has its own commit, test first; the test and the fix share it.

1. **Row 842, commit f7638f1582.** `ExportChecker.scala:893-955` adds `fieldByAccessors`, `standsForField`, `needsSetter`, `isGetterFor` and `isSetterFor`. `handleOne` (`:851-853`) takes an api field that is not `hidden` as met when the component has a getter of each name, with no static or value parameters and the field's type, and, where the field is `settable` or `var`, a setter of that name with one value parameter of the field's type and no return type or `()`; `allAbstractsMadePublic` (`:811`) takes such a getter or setter as declared by the api's field. A `hidden` field keeps today's match, by a field. The base refused the pair twice: 'due to different field x' and 'Asbtract method x @ ... is not declared in the API'. Tests: `ExportFieldByGetter` (promoted from `XXXExportFieldByGetter`; its api and component gain `mk(): T` and `object O`, for the client), `ExportFieldByGetterRead` (a client of the api reads `mk().x` through the getter, compiled and run: 7, PASS), `ExportSettableFieldByAccessors`, `XXXExportSettableFieldGetterOnly` (a settable field with a getter alone stays refused).
2. **Row 768, commit b5b545755f.** `equalStaticArgs` (`ExportChecker.scala:671-682`) gains an `SBoolArg` case, through the new `equalBoolExprs` (`:685-691`: two `BoolBase`s by value, two `BoolRef`s by name), and an `SOpArg` case by `equalIdOrOps`, each with `lifted`; dimension and unit arguments stay unequal, row 26. The header's list of ignored static arguments (`:73-74`) now names only `DimArg` and `UnitArg`. The `opr` case was tested first: `ExportOprStaticArg` was refused on the base ('does not define all declarations in ExportOprStaticArg'), so the case was built. Tests: `ExportBoolStaticArg` (promoted), `ExportOprStaticArg`, `XXXExportBoolStaticArgDiffers`.
3. **Row 839, commit 3ed03028ca.** `equalOptListParams` (`ExportChecker.scala:722-734`), used only for an object's header (`:372`, `:753`), compares the two lists' parameter names in order by `equalNames`; functions keep `equalListParams`. Tests: `XXXExportValueParameterNames`, `XXXExportValueParameterNamesSwapped`; `ExportVarObjectParameter` stays green.
4. **Row 1074, commit f6cc06a073.** `joinNumerals` (`Functionals.scala:1476-1477`) gains `case STry(_, body, catchC, _, None) => all(body :: <the catch clauses' bodies>)`. Tests: `NumeralEndsUntypedTryCompiled` (promoted, now `link` and `run`), and `NumeralTryAfterDeclarationCompiled`, the row's second form: after a local declaration the old code stopped in the code generator, 'Error trying to close method scope.'; the same fix cures it, since the join now gives the `try`'s numerals their default before the code generator meets them. The brief and the triage expected that form to stay.
5. **Row 1075, commit 27e0d0f2bd.** `tupleJoin` (`Functionals.scala:1418-1432`) gains an `SCaseExpr` case and an `STry` case built as its `SIf` case, mapping `block` over the branches and asking `same` of their types, with a local `all` helper. Test: `NumeralTupleBranchesUntypedCompiled` (promoted, `link` and `run`). `TupleBindingIfBranchesCompiled` stays green.
6. **Row 1043, commit f286893b37.** `numeralResult`, `joinNumerals` and `joinInto` (`Functionals.scala:1449-1450`, `:1470-1471`, `:1495-1498`) pass an `SAtomicExpr` and an `STryAtomicExpr` to their body, as the `SDo` cases do. Tests: `AtomicExprNumeralArms` (promoted, `link` and `run`), `AtomicExprNumeralBody` (promoted from `XXXAtomicExprNumeralBody`, its pair `AtomicExprNumeralBodyLink.test` renamed inside; the `REACHED` line dropped): `atomic 1` at a declared `ZZ32` failed verification on the old code and runs now, since its coercion now stands inside the transaction; `TryAtomicExprNumeralArms`, a `typecheck`, since the code generator compiles no `tryatomic` (row 353, 'Can't compile TryAtomicExpr').
7. **Row 1129, commit 724431766b.** `Misc.scala:907-908` returns the expression where an element failed and no element gave dimensions, before `dims.head`. Test: `XXXArrayLiteralElementFailsCompiled` over `ArrayLiteralElementFailsCompiled`: the element's own 'Could not check call to function g' is reported; under the prelude a second error follows, 'Type CompilerLibrary.Array is not available.', as for every array literal there.
8. **Appendix I, commit e331d24c28.** The clauses that the fixes make false are taken out (section "Sentences of the specification made false").

## The failing runs and the passing runs

The first failing run, before any build of an edit (the build started 23:25):

    echo "Expected failure: ExportFieldByGetter red, its compile refused 'due to different field x'; ExportFieldByGetterRead red, its link refused for the same field; ExportSettableFieldByAccessors red, 'different field x'; ExportSettableFieldGetterOnly green (refused 'different field x'); ExportBoolStaticArg red, 'does not define all declarations in ExportBoolStaticArg'; ExportOprStaticArg unknown (green if the base matches an opr argument); ExportValueParameterNames and ExportValueParameterNamesSwapped red, each compiles where 'different parameters for object constructors' is expected; NumeralEndsUntypedTryCompiled red, 'NaturalNumeral cannot be written'; NumeralTupleBranchesUntypedCompiled red, 'but left-hand side is a tuple of 2 variables'; AtomicExprNumeralArms red, 'NaturalNumeral cannot be written'; ArrayLiteralElementFailsCompiled red, the checker throws 'head of empty list'"
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests ExportFieldByGetter.test ... ArrayLiteralElementFailsCompiled.test   (23:20:19Z)

         due to different field x @ ProjectFortress/compiler_tests/ExportFieldByGetter.fsi:5:5-6:2, Asbtract method x @ ProjectFortress/compiler_tests/ExportFieldByGetter.fss:6:5-7:1 is not declared in the API)
        Missing declarations: {f(x:ExportBoolStaticArg.Flag[\true\]):ZZ32 at ProjectFortress/compiler_tests/ExportBoolStaticArg.fsi:5:1-7:1}
        NaturalNumeral cannot be written in a program except as a parameter's type.
        Right-hand side has type OR((NaturalNumeral[\1,10,3\], NaturalNumeral[\1,10,4\]),(NaturalNumeral[\1,10,1\], NaturalNumeral[\1,10,2\])), but left-hand side is a tuple of 2 variables.
    java.util.NoSuchElementException: head of empty list
    Tests run: 16,  Failures: 16,  Errors: 0

Two failed another way, and were corrected before any edit: `ExportOprStaticArg` was a 'Syntax Error' at `object Opd[\opr O\]` (an `opr` parameter's name must be an operator name; respelled `ODOT`), and the four refusal tests named plainly were red whatever the checker said, since a plain compiled test fails on any static error (`FileTests.java:383-386`); they were renamed `XXX<Name>.test`. The second run, before any build:

    echo "Expected failure: ExportOprStaticArg unknown (green if the base matches an opr argument, red 'does not define all declarations' if not); XXXExportSettableFieldGetterOnly green, 'Saw expected failure' on 'different field x'; XXXExportValueParameterNames and XXXExportValueParameterNamesSwapped red, 'Missing expected failure' (each compiles); XXXArrayLiteralElementFailsCompiled red, 'head of empty list' where 'Could not check call to function g' is expected"
    ONE_JVM=1 .../junit.sh base2 ProjectFortress/compiler_tests ExportOprStaticArg.test XXXExportSettableFieldGetterOnly.test XXXExportValueParameterNames.test XXXExportValueParameterNamesSwapped.test XXXArrayLiteralElementFailsCompiled.test   (23:22:05Z)

        Missing declarations: {f(x:ExportOprStaticArg.Opd[\+\]):ZZ32 at ProjectFortress/compiler_tests/ExportOprStaticArg.fsi:6:1-8:1}
     Saw failure, but did not satisfy compile_err_contains; expected
    different parameters for object constructors
    java.util.NoSuchElementException: head of empty list
    Tests run: 5,  Failures: 4,  Errors: 0

(The two value-parameter tests report 'Saw failure, but did not satisfy': the compile succeeds, and the harness counts the missing error so.) Three tests were added after the tree held a fix and were run through the harness on the old code (`explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base37 <tree>/tmp/old-caches junit ...`):

    echo "Expected failure: on the old code, NumeralTryAfterDeclarationCompiled red, its link stops in the code generator, 'Error trying to close method scope', and its run finds no class"
        ProjectFortress/compiler_tests/NumeralTryAfterDeclarationCompiled.fss:5:13-17:2: Error trying to close method scope.
    Tests run: 2,  Failures: 2,  Errors: 0

    echo "Expected failure: on the old code, TryAtomicExprNumeralArms red, its typecheck refused 'NaturalNumeral cannot be written'; AtomicExprNumeralBody red, its link passes and its run dies at class load, 'VerifyError: Inconsistent stackmap frames'"
        NaturalNumeral cannot be written in a program except as a parameter's type.
    . run AtomicExprNumeralBody (253ms) Exception in thread "main" java.lang.VerifyError: Inconsistent stackmap frames at branch target 3
    Tests run: 4,  Failures: 2,  Errors: 0

The first `XXX` test added, `XXXExportSettableFieldGetterOnly`, was shown red once with a setter `x` added to its component for one run, then restored (`junit.sh red`): 'Saw failure, but did not satisfy compile_err_contains; expected / different field x', 'Tests run: 1,  Failures: 1'.

The passing runs, each after its row's build and the library order:

    junit.sh r842 ... ExportFieldByGetter.test ExportFieldByGetterRead.test ExportSettableFieldByAccessors.test XXXExportSettableFieldGetterOnly.test   OK (5 tests)
    junit.sh r768 ... ExportBoolStaticArg.test ExportOprStaticArg.test   OK (2 tests);  junit.sh r768b ... XXXExportBoolStaticArgDiffers.test   OK (1 test)
    junit.sh r839 ... XXXExportValueParameterNames.test XXXExportValueParameterNamesSwapped.test ExportVarObjectParameter.test   OK (3 tests)
    junit.sh r1074b ... NumeralEndsUntypedTryCompiled.test NumeralTryAfterDeclarationCompiled.test   OK (4 tests)
    junit.sh r1075 ... NumeralTupleBranchesUntypedCompiled.test TupleBindingIfBranchesCompiled.test   OK (4 tests)
    junit.sh r1043b ... AtomicExprNumeralArms.test TryAtomicExprNumeralArms.test AtomicExprNumeralBodyLink.test AtomicExprNumeralBody.test   OK (6 tests)
    junit.sh r1129 ... XXXArrayLiteralElementFailsCompiled.test   OK (1 test)

The last run after the last change of code is the whole track (below): every one of these tests is in it.

The whole tracks, once, on the final code (e331d24c28, whose code is 724431766b's):

    nice -n 19 ant testQuick
        [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 339.836 sec
        [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 484.494 sec
        [junit] Tests run: 1865, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1,159.103 sec
    BUILD SUCCESSFUL
    nice -n 19 ant testOneLibrary
        [junit] Tests run: 62, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 277.545 sec
    BUILD SUCCESSFUL

The compiler track's 1865 is the last gate's 1849 (`explorations/compile-ladder/climb-batch-36b/gate/summary.txt:2`) and the rung's 16 new JUnit cases.

## Where the fix belongs, and the precedent

All seven are in the compiled checker (`explorations/coordinator/map/modules-and-phases.md`: the export check is the checker's third stage, `compiler/StaticChecker.java`; the joins and the array literal's case are the type check's). Each fix copies its function's own nearest case: `equalAbstractMember`'s getter-for-field case reversed (one site of its kind in the file); `equalStaticArgs`' `SIntArg` case (two cases, now four); `numeralResult`'s and `joinInto`'s `STry` cases (two sites, now three with `joinNumerals`); `tupleJoin`'s `SIf` case (one site, now three); the `SDo` cases (four sites: `tupleJoin`, `numeralResult`, `joinNumerals`, `joinInto`; the atomic cases follow it in three of them, as fork K2 asks); and the same case's `return expr` at `Misc.scala:919` (one site, now two).

## What the specification settles

`source-code.tex`, "Export Statements", settles rows 842 (the field rule), 768 (a declaration is satisfied by one "that is the same"; `basic/types-vals-vars.tex`, "Types"), and 839 (a trait or object declaration is satisfied by one "that has the same header", and an object's header holds its value parameters, which name its fields). `literals.tex`, "Literals", with P-173, settles rows 1074, 1075 and 1043 (a numeral takes its place's type, or its default where nothing fixes one). Row 1129 is a crash, which no text allows.

## Programs run old against new

- `tmp/.../probe/TryAfterDecl.fss` and `TryAfterDecl2.fss` (row 1074's second form, block and one-line): old code `compile rc=1`, 'Error trying to close method scope.'; new code `compile rc=0`, run 'PASS'.
- The gated tests above, through the harness, each on both.
- `fortress compile tests/TopLevelArrayLiteralElement.fss` on the new code: three located errors, 'Unbound type: CompilerLibrary.Array1', 'Unknown type: CompilerLibrary.Array1', 'Type CompilerLibrary.Array is not available.'; on the base the record holds 'head of empty list' (row 1129).

## The stages and the checker's time

Both stages ran once on the final code, e331d24c28 (no change of code followed either start). Comparand: `explorations/compile-ladder/climb-batch-36b/gate/checker-count.txt` and `distance.txt` (the newest landed gate, `git log -1 --name-only -- 'explorations/compile-ladder/climb-batch-*/gate/summary.txt'` at c1e4e30855) and `explorations/compile-ladder/gate/distance-sites.tsv`.

- Count: `diff explorations/compile-ladder/climb-batch-36b/gate/checker-count.txt tmp/rung-checker-small-defects/checker-count-postedit.txt` prints nothing: '#total 0', '#locations 0', '#crash none'.
- Distance: `explorations/coordinator/tools/distance/compare.sh ... distance-postedit.txt` prints 'DISTANCE SAME   0'; the tables differ only in `#seconds` (188 against 265) and `#machine` (the load). `dist-post/errors.tsv` and the per-site list hold their header only: no site moved. So no object of the library names a value parameter in its api otherwise than in its component, and row 839 stays small (fork K1).
- The checker's time (P-148; compiler.md, "The checker's time"): `time explorations/coordinator/tools/checker-count/run.sh` on the base build (from `/home/user/fortress-base37`, its output in this tree's `tmp/`) before the first edit, `real 1m55.636s` (load at start 1.96), and on the final code, `real 2m11.211s` (load at start 13.72, other agents running); nproc 4, Intel(R) Xeon(R) Processor @ 2.10GHz, 2100 MHz, OpenJDK 25.0.4.1, FORTRESS_THREADS=1. The two tables are equal (`diff` prints nothing), and the two `run.txt` files are equal once each tree path and scratch path is replaced by one word. The difference is within the load's noise.
- The second pass: a JFR profile (`settings=profile`) of one count run on the final code, 7928 execution samples. Top frames: `Walker.walkCases7$` 508, `walkCases0` 404, `walkCases4` 384, `walkCases2` 349, `walkCases1` 304, `walkCases3` 303, `walkCases5` 272, `List.prependedAll` 227, `walkCases6` 222, `Statics.anyHash` 200, `BoxesRunTime.equals2` 199, `ASTGenHelper$.scalaify` 191. The rung's members appear in 12 samples in all (`numeralResult` 2, `tupleJoin` 2, the export check's comparisons 8). So the pass shows no gain to take and changed no code; `change`'s results stand for `pass`'s, and neither the count nor testQuick ran again.

## The interpreter's suite on the compiled path

`tmp/rung-checker-small-defects/suite-list.tsv`: the 64 programs of `tests/` outside `explorations/compile-ladder/gate/suite-compiled.tsv` whose typecheck stopped in `explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv` and that hold `atomic`, `tryatomic` or `try`, each under both libraries (128 lines); array literals were left out, since under the prelude every array literal is refused and under the one library row 1129's crash did not occur. `explorations/coordinator/tools/suite-compiled/run.sh <list> - tmp/.../suite tmp/.../suite-out`: 128 FAIL, 0 PASS (`awk -F'\t' '{print $4}' suite-out/verdicts.tsv | sort | uniq -c`). So no program is added to the list.

## Sentences of the specification made false

`grep -rn '~842\|~768\|~839\|~1074\|~1075\|~1043\|~1129' Specification --include=*.tex` on the base printed `Specification/appendices/changes.tex:4861`, `:4866`, `:5611`, `:5613`; each is made false and taken out (commit e331d24c28). After it, the grep prints nothing.

- Before, `changes.tex:4857-4863`: "The compiled type checker compares no name of a value parameter of an object declaration: a component's object declaration whose value parameter is named \VAR{z} satisfies an exported one whose value parameter is named \VAR{a}, so that a compiled client that reads the field \VAR{a} stops at run time with \texttt{NoSuchMethodError}, and one whose two value parameters have each other's names satisfies the exported one too (row~839 of the revival's gap ledger)." After: removed; the Effect's sentence on `var` (row 844) now ends at `:4855` and is followed by the sentence on row 834.
- Before, `changes.tex:4863-4867`: "The compiled type checker takes only a field declaration as satisfying a field declaration of an exported trait, where \secref{export-statements} takes a getter declaration too: a component's trait that declares a getter \VAR{x} for the exported trait's field \VAR{x} is refused (``different field'', row~842 of the revival's gap ledger)." After: removed.
- Before, `changes.tex:5609-5614`, the clause "at a binding without a declared type, the compiled path keeps a numeral's own type where a \KWD{try} ends in numerals, and refuses the program (row~1074), and refuses a tuple binding whose right side is a \KWD{case} or a \KWD{try} whose branches are tuples of numerals (row~1075);". After, `changes.tex:5597-5598`: "... and the interpreter makes it a \EXP{\mathbb{Z}64} (row~962); and both leave an expression of numerals alone ...", the sentence's other clauses whole.
- No sentence names row 768, 1043 or 1129. Appendix I's sentences on a `bool` static argument (`changes.tex:2174`, `:2420`) are walk's load check (row 761), which this change does not touch.

## Points to report

- Each row's fix, by file and member: rows 842, 768, 839 in `ExportChecker.scala` (`handleOne`, `allAbstractsMadePublic`, the new `fieldByAccessors`, `standsForField`, `needsSetter`, `isGetterFor`, `isSetterFor`; `equalStaticArgs` and the new `equalBoolExprs`; `equalOptListParams`); rows 1074, 1075, 1043 in `Functionals.scala` (`joinNumerals`; `tupleJoin`; `numeralResult`, `joinNumerals`, `joinInto`); row 1129 in `Misc.scala` (the `SArrayElements` case).
- Each test, failing on the base and passing after (section above); the promotions: `XXXExportFieldByGetter` to `ExportFieldByGetter`, `XXXExportBoolStaticArg` to `ExportBoolStaticArg`, `XXXNumeralEndsUntypedTryCompiled` to `NumeralEndsUntypedTryCompiled`, `XXXNumeralTupleBranchesUntypedCompiled` to `NumeralTupleBranchesUntypedCompiled`, `XXXAtomicExprNumeralArms` to `AtomicExprNumeralArms`, `XXXAtomicExprNumeralBody` to `AtomicExprNumeralBody` (with `AtomicExprNumeralBodyLink.test` renamed inside).
- No row turned out not to be small. Two did more than expected: row 1074's second form and row 1043's `atomic 1`, which the brief expected to stay, are cured by the same fixes, so both rows close whole.
- Lines of a test whose asserted value or pinned message changed: each promoted `.test`'s key `compile_err_contains=...` became a plain `compile` (`ExportFieldByGetter`, `ExportBoolStaticArg`) or `link`, `run`, `run_out_contains=PASS` (the three numeral tests); `XXXAtomicExprNumeralBody.test`'s `run_out_does_not_contain=REACHED` became `AtomicExprNumeralBody.test`'s `run_out_contains=PASS`, and its program's `println("REACHED")` went. Each program's asserted values are unchanged. These are the revival's tests, not the team's.
- The stages' tables against the comparand, and the checker's timing: section "The stages and the checker's time".
- Sentences of the specification made false: the section above.
- Open rows that cite a file edited, beyond the section's (P-180; fork X3), each stays: `ExportChecker.scala`: 769, 835, 770 (medium in the triage), 834, 836, 844, 1098 (decisions, CONTESTED), 603 (small, the library's, rung A's). `Functionals.scala`: 400, 446, 1009, 1136, 1145, 1017, 480, 1085 (medium), 1143, 1008, 482 (large); 470, 506, 507, 705, 756, 764, 805, 1007, 1012, 1015 (not in the batch's triage, so not small by it). `Misc.scala`: 1071, 963 (medium), 604 (goes at the switch-over), 26, 392 (not in the triage). `changes.tex`: 405, 537, 538 (large), 893 (medium), 713 (a decision), 905 (small, Appendix I's citations of the library, the record's run 2's rung N by fork N1).
- Files edited beyond those named: none. Members beyond those named: `allAbstractsMadePublic` (`ExportChecker.scala:811`) and the header comment (`:73-74`), both in the named file; `handleOne` beyond its message.

## Decisions

1. **Where the field's getter and setter are matched: `handleOne` and `allAbstractsMadePublic`, with helpers, not `equalMember` alone.** Ways not taken: an `equalMember` case for (field, getter), which compares one member pair, so a settable field would pass with a getter alone, and `allAbstractsMadePublic` would still refuse the getter unless it called the same case; a rewrite of `equalListMembers` around a member set. Evidence: the base's run, 'due to different field x ..., Asbtract method x ... is not declared in the API' (`junit.sh base`), and `XXXExportSettableFieldGetterOnly`, which the chosen way keeps refused.
2. **A setter's return type: absent or `()`.** Ways not taken: no check of it; asking `()` written. Evidence: `compiler_tests/Compiled6.bh.fss:15` writes `setter m(new_m:ZZ32):()`, `Compiled6.ar.fss:17` writes none.
3. **The `opr` case of row 768: built.** Way not taken: leaving it out. Evidence: `ExportOprStaticArg` was refused on the base, 'does not define all declarations in ExportOprStaticArg' (`junit.sh base2`), which the brief makes the condition.
4. **Refusal tests as `XXX<Name>.test` over a plain component.** Ways not taken: plain `.test` files with `compile_err_contains`, which the harness counts red on any static error (`FileTests.java:383-386`; seen in `junit.sh base`, 'Must satisfy FAIL or fail should not appear in output'); an `XXX` component name. Evidence: `compiler_tests/XXXNumeralWhereRefusedCompiled.test` over `NumeralWhereRefusedCompiled.fss`.
5. **Row 839's test as two components, not one file with both pairs.** Way not taken: one component with `Np` and `Tq`, whose one key cannot show that both are refused. Evidence: the harness's keys are one per property (`FileTests.java:148`).
6. **`tryatomic`'s test a `typecheck`.** Ways not taken: a `link` and `run` test, red by row 353's wall ('Can't compile TryAtomicExpr', seen in `junit.sh r1043`); no test for the `tryatomic` case. Evidence: the brief's step 3 and fork X3: no case fixed without its test.
7. **Row 1074's second form: a new plain test, `NumeralTryAfterDeclarationCompiled`, and the row closed whole.** Ways not taken: a whole new line of row 1074, or a new row, as the brief foresaw for a form the fix did not cure. Evidence: the old code's harness run, 'Error trying to close method scope.', and the new code's 'OK (4 tests)'.
8. **Row 1043's `atomic 1` promoted, and the row closed whole.** Way not taken: a whole new line for that half. Evidence: `XXXAtomicExprNumeralBody` passed its run on the new code ('REACHED / PASS / Failed to satisfy run_out_does_not_contain', `junit.sh r1043`), as the brief's step 6 asks.
9. **The suite-compiled candidates: programs that hold `atomic`, `tryatomic` or `try` and stopped at the typecheck.** Ways not taken: every program that stopped at the typecheck (744 lines); array literals, which under the prelude meet 'Type CompilerLibrary.Array is not available.' after the fix too. Evidence: `programs.tsv` and the fixed cases.
10. **The ExportFieldByGetter api gains `mk(): T` and its component an object, for the client.** Way not taken: a second api pair for the client. Evidence: `compiler_tests/ExportAbstractGetterFieldApi.fsi`, the same shape.

No decision of the curator covers the choices above beyond forks K1 and K2, which they follow.

## Defects and their homes

- Row 842, a getter refused for an api field: home 1, `ExportFieldByGetter`, `ExportFieldByGetterRead`, `ExportSettableFieldByAccessors`.
- Row 768, `bool` and `opr` static arguments never matched: home 1, `ExportBoolStaticArg`, `ExportOprStaticArg`.
- Row 839, an object's value parameter names not compared: home 1, `XXXExportValueParameterNames`, `XXXExportValueParameterNamesSwapped` (refusal tests of the repaired behaviour).
- Row 1074, both forms: home 1, `NumeralEndsUntypedTryCompiled`, `NumeralTryAfterDeclarationCompiled`.
- Row 1075: home 1, `NumeralTupleBranchesUntypedCompiled`.
- Row 1043, both halves: home 1, `AtomicExprNumeralArms`, `AtomicExprNumeralBody`, `TryAtomicExprNumeralArms`.
- Row 1129: home 1, `XXXArrayLiteralElementFailsCompiled`.
- `tryatomic` does not compile (met in `junit.sh r1043`): already row 353, home 2 by its `XXXTryAtomicCodegenRungB.test`; nothing new.
- Every array literal under the prelude, 'Type CompilerLibrary.Array is not available.': a limit of the compiler's prelude until the switch-over (revival-changes.md, "Until the switch-over"); no new row.

## For FACTS

Two entries, in `record.md`, "For FACTS"; and six sentences of FACTS that the change makes false, with the words that make each true, in `record.md`.

## Commands worked out

- `tmp/rung-checker-small-defects/liborder.sh`: the five library compiles of build-and-caches.md, "The library order", in one script, after each build (each build emptied the caches).
- The profile: a copy of `checker-count/run.sh` with `-XX:StartFlightRecording=filename=...,settings=profile` after its `java`, then `jfr print --events jdk.ExecutionSample` and a count of each sample's top frame.
