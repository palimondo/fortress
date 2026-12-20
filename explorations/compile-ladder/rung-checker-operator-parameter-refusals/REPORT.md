# Rung D3 (`rung-checker-operator-parameter-refusals`): the checker's overloading check over operator parameters

- problem: the gap ledger's rows R-1502, R-1512, R-1548 and R-1366 (`explorations/fortress-gap-ledger.md:798`, `:803`, `:812`, `:773`); step 7 of run 1's gate tried `tests/OprParamOverloadRefused.fss` and did not take it, "refused at compile, not as its .test names" (`explorations/compile-ladder/climb-batch-42/gate/suite-compiled/verdicts.tsv:449-450`).
- spec: `Specification/basic/trait-parameters.tex:245-267` (the two restrictions) and `:278-284` (an opr-parameter method satisfies the overloading rules with every operator declaration of its component); `:273-275` (a subtrait inherits such methods under the actual operators' names); `Specification/basic/overloading.tex`, "Overloading Resolution".
- precedent: `OverloadingChecker.objectExpressions` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:661-681` at the base), a walker that carries the enclosing static parameters; `checkProvider`'s report of a refusal once, by the errors' text (`:646-650` at the base); `TypeSchemaAnalyzer.boundsSubstitution`, which keeps a size parameter as it is (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:636-637` at the base).
- deviation: an opr-parameter method is checked at each operator that an instance in its unit passes, its type's static arguments in place, and over its type's parameters at every operator of the unit only where no instance fixes the operator, where the specification's letter checks it at every operator declaration of the component (`trait-parameters.tex:282-284`), by the brief and by fork X29 for `other_compiler_tests/OprPa3.fss` (section 9); `OverloadingChecker.scala:791-848`.
- deviation: the promoted test is a pair whose run half keeps the prefix, `XXXOprArmDispatch.test`, over the plain component `OprArmDispatch`, where `tests-writing.md`'s pair names the component `XXX`: a plain component lets its link test be red at the checker's crash; `ProjectFortress/compiler_tests/OprArmDispatchLink.test:1`.
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/useful/SNodeUtil.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala` (each in the 2012 tree at `a874948ac`).

## 1. What changed and why

The commits, on `wip/rung-checker-operator-parameter-refusals` from `47ec9dd496`:

- `715a25cde1`, step 1: `ProjectFortress/tests/OprParamOverloadRefused.test` names the checker's count of the family's refusals beside walk's words (form RF): `load_exception_matches=(?s).*(Overloading of OTIMES\\(self:Q.*fails because their parameter lists have the same types|OprParamOverloadRefused\\.fss has 3 errors\\.).*`.
- `00df2e505d`, step 2 (R-1366): an `opr` static parameter is read as an operator name where the checker compares declarations. `SNodeUtil.alphaRenameTypeSchema` (`SNodeUtil.scala:192-210`) renames it to a fresh operator name, not an `Id` (`makeFreshName` keeps the kind of name; the renamed parameter is made with the `StaticParam` constructor, the `Id` case still by `NF.makeStaticParam`). The three inference-variable sites of `TypeSchemaAnalyzer` (`replaceTypeParametersWithInferenceVariables`, `reduceED`, `emptyWithBounds`; `TypeSchemaAnalyzer.scala:354`, `:376`, `:498`) take a parameter named by an `Id` only, so an `opr` parameter stays itself, as a size does in effect. `boundsSubstitution` keeps an `opr` parameter in the reduced existential (`:638-641`), as it keeps a size: it dropped it, so the Return Type Rule's special arrow lost the parameter and refused the valid pair (the reserved point, section 7). `compiler_tests/XXXOprArmDispatch` is promoted to `OprArmDispatch.fss` with `OprArmDispatchLink.test`; its run stays an expected failure, `XXXOprArmDispatch.test`, for the dispatch defect it then showed (NEW-D3-1).
- `7088007496`, step 3 (R-1502): `checkOprParameterMethods` (`OverloadingChecker.scala:791-848`), called at the end of `checkOverloading()` (`:546`). Each operator method whose name is an `opr` parameter of its trait or object (`isOprParameterMethod`, `:768-771`) is read at each instance of its type that the unit makes (`oprInstances`, `:698-750`), its type's static arguments in place: at the operator the instance passes for the parameter, or at every operator that the unit declares where the instance passes an `opr` parameter of a declaration around it; with no instance, over the type's parameters at every operator of the unit. So read, it is checked by `checkFunctionOverloading` with the unit's declarations of that operator, less those its own type declares or inherits (`providedBy`, `:775-778`: the restrictions' share) and less the other opr-parameter methods, whose names are parameters; the refusals kept are those the set gives with the method and not without it.
- `a86fe5aad4`, step 4 (R-1512, R-1548): `checkOprInstances` (`:858-880`), called before it (`:545`). At each instance: 1) where the type declares or inherits operator methods of one fixity for two `opr` parameters, the operators passed for them must differ; 2) where it declares or inherits an operator method for an `opr` parameter and one of the same fixity for an operator that is not a parameter, the parameter must not be given that operator. An inherited method's name is the one the type gives it (`StaticTypeReplacer.replaceIn`), its fixity its operator name's (`NodeUtil.makeOpHeaderFront`, `nodes_util/NodeUtil.java:1651-1676`). The words: 'The opr parameters OPA and OPB of Q are both given OTIMES, though Q declares or inherits operator methods of one fixity for both: the operators passed for them must differ.' and 'The opr parameter ODOT of R is given OTIMES, the name of an operator method of the same fixity that R also declares or inherits: an opr parameter must not be given such a name.'
- `ba422dc28d`, step 5, the second pass (P-148): `oprInstances` walks a unit only where it or an api of its environment declares a trait or object with an `opr` parameter (`:698-706`), never the case in the library.

`oprInstances` and `passedOperators` (`:758-766`) are the one reading of what an instance passes, which both new checks share. An instance is an entry of an extends clause of a trait, object or object expression, or a reference to a generic object's constructor with its static arguments (`FnRef`, `VarRef`): where an instance of a type is made, as the brief's step 4 asks.

## 2. The tests: failing on the base, passing after

The family test through the gate's driver over my own list, on the base's code (the worktree before its first build of an edit), its list `tests/OprParamOverloadRefused.fss	one`:

    Expected failure: the driver prints 'FAIL	one	tests/OprParamOverloadRefused.fss	refused at compile, not as its .test names: ...' (the base checker crashes, ClassCastException: NamedOp cannot be cast to Id, before it counts any refusal), and the log ends EXIT=1
    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-checker-operator-parameter-refusals/family-list.tsv - tmp/.../fam-base-work tmp/.../fam-base-out
    LISTED	1	PASS 0	FAIL 1	LEAVES 0	GONE 0
    FAIL	one	tests/OprParamOverloadRefused.fss	refused at compile, not as its .test names: load_exception_matches=(?s).*(Overloading of OTIMES\(self:Q.*fails because their parameter lists have the same types|OprParamOverloadRefused\.fss has 3 errors\.).*
    EXIT=1

The compile's own output in the driver's work folder: 'Exception in thread "main" java.lang.ClassCastException: class com.sun.fortress.nodes.NamedOp cannot be cast to class com.sun.fortress.nodes.Id', `at com.sun.fortress.scala_src.useful.SNodeUtil$.alphaRenameTypeSchema(SNodeUtil.scala:197)`. Walk's half with the widened key, `harness-one.sh ProjectFortress/tests/OprParamOverloadRefused.fss ProjectFortress/tests/OprParamOverloadRefused.test`: `OK (1 test)`.

The promoted test on the base's code, `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh oprarm-base2 ProjectFortress/compiler_tests OprArmDispatchLink.test XXXOprArmDispatch.test`:

    Expected failure: on the base build, OprArmDispatchLink.test is red at its link, 'ClassCastException: ... NamedOp cannot be cast to ... Id'; XXXOprArmDispatch.test is red too, its run finding no program and so no REACHED
    . link ProjectFortress/compiler_tests/OprArmDispatch 
     UNEXPECTED exception 
    java.lang.ClassCastException: class com.sun.fortress.nodes.NamedOp cannot be cast to class com.sun.fortress.nodes.Id ...
    FAILURES!!!
    Tests run: 2,  Failures: 2,  Errors: 0

(An earlier run of the same program under the name `OprArmDispatch.test`, with `link`, `run` and `run_out_contains=PASS`, failed the same way at the link; its run on the fixed checker then printed 'FAIL: 1 =/= 2', the dispatch defect, so the test became the pair above.)

After the fix (`00df2e505d` built), the same command, `oprarm-fix`:

    . link ProjectFortress/compiler_tests/OprArmDispatch  OK (time = 5493ms)
    . run ProjectFortress/compiler_tests/OprArmDispatch (869ms) REACHED
    FAIL:  1 =/= 2; overloading.tex, section "Overloading Resolution": the generic arm takes an OpBox
    Saw expected failure (Exit code != 0)
    OK (2 tests)

The first `XXX` test added, red on a deliberate fix (`oprarm-deliberate`: the first assert set to the plain arm's tag, 1, for one run, then restored):

    . run ProjectFortress/compiler_tests/OprArmDispatch (931ms) REACHED
    PASS
    Did not see expected failure
    FAILURES!!!
    Tests run: 2,  Failures: 1,  Errors: 0

The family test passing, the driver on `a86fe5aad4` over my list of section 6:

    tests/OprParamOverloadRefused.fss	one	listed	PASS	refused at compile as its .test names
    tests/OprParamOverloadRefused.fss	prelude	listed	PASS	refused at compile as its .test names

The checker's words for the three, `fortress typecheck` on the test's copy: 'For OTIMES, the return type of (Baz[\OTIMES\], ZZ32)->ZZ32 ... should be a subtype of the return type of (Any, ZZ32)->String', the restriction 1 and restriction 2 words above, 'File OprParamOverloadRefused.fss has 3 errors.' The final code's runs: section 5.

## 3. Where the fix belongs, and the precedent search

The map's place (`map/modules-and-phases.md`, B.7 overloading): the overloading check runs after the type check and the well-formedness check (`compiler/StaticChecker.java:285-292`). The restrictions are put there too, not in `TypeWellFormedChecker` (A2's and Z3's file in this run) and not in the type checker, whose errors would stop the stage before the overloading check and hide the method's refusal; the overloading check is the checker's place for a set of declarations an instance makes. Each check reuses the one place that decides the overloading rules, `checkFunctionOverloading`, D2's `checkOverloading(containingKindAndName, ...)` unedited. The precedent's other sites in its file: one more walker with enclosing parameters (`objectExpressions`), and one more de-duplication by error text (`checkProvider`, `:646-650` at the base).

The ways the language and the tree offered: (a) the instance read where it is written (taken); (b) the `opr` arguments read from the code generator's naming, `NamingCzar`, the compile-time front, which runs after the checker; (c) the provider check keyed by the names at the type (NEW-D3-2's settled fix, past this section's members); (d) a separate pair loop beside `checkOverloading(containingKindAndName, ...)`, a second copy of the pair rules, a drift finding by the batch's rule.

## 4. What the specification settles

The specification settles each case: an instantiation substitutes the actual operator's name (`trait-parameters.tex:273-275`); the two restrictions (`:245-267`); the overloading of an opr-parameter method with the component's operators (`:278-284`). Only the reach of the last is read two ways (section 9).

## 5. Suites, stages and timing

The whole suites that a change of the checker asks (`tests-running.md`, "When to run a whole suite"), once, on `ba422dc28d`, after the last edit of code:

    ant testQuick        BUILD SUCCESSFUL, Total time: 10 minutes 10 seconds
        CompilerJUTest       Tests run: 1689, Failures: 0, Errors: 0, Skipped: 0
        LibraryJUTest        Tests run: 69, Failures: 0, Errors: 0, Skipped: 0
        OtherCompilerJUTest  Tests run: 105, Failures: 0, Errors: 0, Skipped: 0
    ant testOneLibrary   BUILD SUCCESSFUL, Total time: 14 minutes 1 second
        OneLibraryJUTest     Tests run: 892, Failures: 0, Errors: 0, Skipped: 0

In the compiler track: `link .../compiler_tests/OprArmDispatch  OK`, its run 'REACHED', then 'FAIL:  1 =/= 2; ... the generic arm takes an OpBox' and 'Saw expected failure (Exit code != 0)'; `typecheck .../compiler_tests/Compiled10.m  OK`, `compile .../compiler_tests/OpParam3` and `OpParam4`, 'Saw expected failure' (their pinned errors unchanged), `OprParamOnlyObjectCompiled` passed. Walk is not changed, so `testSystem` is the gate's; the family's walk half ran through `harness-one.sh` (section 2).

The count stage, the change's, on `a86fe5aad4`, and the pass's, on `ba422dc28d`, the final code; the newest landed gate's table (`explorations/compile-ladder/climb-batch-42b/gate/checker-count.txt`) against the pass's: `diff` prints nothing, `#total 0`, `#locations 0`, `#crash none`. The distance stage on `ba422dc28d`, `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42b/gate/distance.txt tmp/.../distance-postedit.txt`:

    DISTANCE SAME   0

`dist-post/errors.tsv` holds its header alone: no site moved, and the per-site list (`explorations/compile-ladder/gate/distance-sites.tsv`) holds none. No declaration of either library is refused by the new checks: the library declares no trait or object with an `opr` parameter (`Library/FortressLibrary.fss:3610`, `Monoid`, is inside a comment).

The checker's time (`compiler.md`, "The checker's time"), on 4 CPUs, `model name: Intel(R) Xeon(R) Processor @ 2.10GHz`, `cpu family: 6`, `model: 207`, `cpu MHz: 2100.000`, booted `2026-12-19 23:45:30`, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`, one session, other agents' work beside it:

| run | commit | load at start | real | user |
|---|---|---|---|---|
| base | `47ec9dd496` (the base build) | 3.53 | 115.9 s | 168.4 s |
| change | `a86fe5aad4` | 4.74 | 112.1 s | 160.1 s |
| pass | `ba422dc28d` | 14.86 | 138.8 s | 157.2 s |

The command, `time explorations/coordinator/tools/checker-count/run.sh $W/tmp/count/$N.txt $W/tmp/count/$N`, the base's from the base build. `diff base.txt change.txt` and `diff change.txt pass.txt` print nothing; the `run.txt` files, each tree's and scratch's path replaced by one word, are equal (`diff` exit 0, 34 lines each). The pass's real time is the load's (14.86 at its start against 4.74); its user time is the change's.

The second pass: a JFR profile of the change's count stage (`JAVA_TOOL_OPTIONS=-XX:StartFlightRecording=...,settings=profile`), 7,241 execution samples. Top frames by `jfr view hot-methods`: `Walker.walkCases7$` 8.87 %, `ASTGenHelper$.scalaify` 6.63 %, `Walker.walkCases3` 4.23 %, `Walker.walkCases5` 4.10 %, `Walker.walkCases4` 3.88 %. 88 samples hold the new walker (`OverloadingChecker$finder$3$`), 1.2 %, run over every unit of the library, beside 66 for `objectExpressions`' walker; no sample's top 300 frames name either new check outside the walk. The gain taken: no walk where no type with an `opr` parameter can be named (`ba422dc28d`). No memo, so no audit. testQuick and testOneLibrary ran on `ba422dc28d` alone (above), the pass's code.

## 6. The interpreter's suite on the compiled path (step 10)

My list, `tests/OprParamOverloadRefused.fss` and `tests/XXXGenericArmOprWalk.fss`, each under both libraries: the programs off the list that the change can make pass (the other walk tests with `opr` parameters, `tests/conditionalExtension.fss` and `tests/XXXextendOprParam2.fss`, stop on the prelude at errors of their own, 'Cyclic type hierarchy: Type RationalQuantity transitively extends itself.' and 'The static argument Chicken does not satisfy the corresponding bound Monoidish[\Chicken,EGG\].'). `explorations/coordinator/tools/suite-compiled/run.sh tmp/.../suite-list.tsv - tmp/.../suite tmp/.../suite-out` on `a86fe5aad4`:

    LISTED	4	PASS 2	FAIL 2	LEAVES 0	GONE 0
    FAIL	one	tests/XXXGenericArmOprWalk.fss	run exit 1: FAIL: a ZZ32: 1 =/= a ZZ32: 3; overloading.tex, section "Overloading Resolution": the opr arm takes an OpBox
    FAIL	prelude	tests/XXXGenericArmOprWalk.fss	run exit 1: FAIL:  1 =/= 3; ...

`OprParamOverloadRefused` passes under both, refused at compile as its key names. Its line is not added to `explorations/compile-ladder/gate/suite-compiled.tsv` in this branch: the section has it come as section 6 of the batch record says, a candidate whose `.test` changed, which the gate's step 7 tries and lists (decision 6). `XXXGenericArmOprWalk` compiles now and fails at its run, NEW-D3-1.

## 7. Points to report

- Each test, failing on the base and passing after: section 2. The promoted test: `compiler_tests/XXXOprArmDispatch.fss` became `compiler_tests/OprArmDispatch.fss` (`git mv`), `XXXOprArmDispatch.test` became `OprArmDispatchLink.test` (`git mv`), and a new `XXXOprArmDispatch.test` holds the run's expected failure (NEW-D3-1).
- Each check as made, by file and member, and its words: section 1.
- The count's and the distance's tables against the last landed gate's: section 5; no new refusal in the one library.
- The checker's timing: section 5.
- The drift check's places: section 8.
- Each declaration of either library that the new checks refuse, and fork X29: none in either library. A team test that the wider reading refuses: `other_compiler_tests/OprPa3.fss`, which no `.test` names and no suite runs; X29 landed the narrower reading (section 9).
- The Return Type Rule's comparison at an `opr` parameter (a reserved point): step 2 showed it refusing the valid pair once the crash was gone. An instrumented copy of `OverloadingOracle.satisfiesReturnTypeRule` printed `fa = [\opr ODOT$4\]OpBox[\ODOT$4\]->OpBox[\ODOT$4\] sp List(opr ODOT$4)`, `ra = OpBox[\ODOT$4\]->Shape sp List()`, `result = false`: `boundsSubstitution` had dropped the parameter from the special arrow. Fixed in step 2's commit (`TypeSchemaAnalyzer.scala:638-641`); its case is `OprArmDispatchLink.test`.
- Each open row that cites a file I edited, beyond my section's (`ledger.py find --open --all --cites FILE`): `SNodeUtil.scala`, none; `TypeSchemaAnalyzer.scala`, R-853 (specificity by a `Bottom` instance, another reading); `OverloadingChecker.scala`, R-817 (the demo `trips.fss`), R-835 and R-813 (the export check and imports), R-1304 (walk's setter check), R-545 (CONTESTED, a design limit), R-814 (`except` of an infix operator), R-918 (the library's operators, after the switch-over), R-1438 (a comprising trait's dotted method), R-1439 and R-1543 (D2's rows in this run), R-1544 (both paths, the Return Type Rule at a tuple instance), R-1096 (the overloading stage's crash on three components): each stays, as none is an operator parameter's and X3 fixes no row beyond the section's.
- Each sentence of the specification that the change makes false: none (section 10).

## 8. The drift check's places

The sites this diff adds or widens, of the batch's five kinds: the declarations that a call can run, as the overloading check judges them, at an operator that an instance passes. Each, and the search of the tree for what it decides:

- What an instance passes for an `opr` parameter: `oprInstances` and `passedOperators` (`OverloadingChecker.scala:698-766`), read by both new checks and nowhere else in the checker. Other places that decide an instance's operator, by a search for `KindOp`, `isOpParam` and `OpArg` under `ProjectFortress/src`: `StaticTypeReplacer.updateNode`/`forOpArg` (`compiler/typechecker/StaticTypeReplacer.java:121-139`, `:214-218`), which names an inherited method at a supertype's instance and which `providedBy` uses for the restrictions, the one replacer the checker has; the code generator's mangled names (`compiler/codegen/CodeGen.java:654`, `:7492-7576`); walk's `EvalType.forOpArg` (`interpreter/evaluator/EvalType.java:313`, `:562`) and `OprInstantiaterVisitor` (`interpreter/rewrite/OprInstantiaterVisitor.java:76`). One checker place does not read it and should: `checkProvider` keys a provider's methods by their declared names (NEW-D3-2), past this section's members, reported for the batch after.
- An `opr` parameter read as an `Id`: after this diff the checker casts a static parameter's name to `Id` where the parameter is a type parameter (`OverloadingOracle.scala:156`, `:164`, `KindEnv.scala:177`, filtered by `KindType`), where its name is an `Id` (`STypesUtil.scala:1256`, `:2277`), or where a `where` clause's `extends` names it (`OverloadingChecker.scala` `boundedStaticParameters`, `STypesUtil.scala:252`). Three sites rename a method's own static parameter that has a name of its type's to a fresh `Id` whatever its kind (`OverloadingChecker.ownStaticParamsApart`, `STypesUtil.scala:2100`, `AbstractMethodChecker.scala:206`); a program that reaches them with an `opr` parameter crashes before them, in `StaticTypeReplacer.forStaticParam`, on the base too, and the specification refuses its shadowing (NEW-D3-3).

## 9. Decisions

1. The reading of R-1502's rule. Taken: an opr-parameter method read at each instance its unit makes, the instance's static arguments in place, at the operator the instance passes; over the type's parameters at every operator of the unit only where an instance passes an `opr` parameter of a declaration around it or the unit makes none. Ways not taken: the specification's letter, the method over its type's parameters at every operator declaration of the component (`trait-parameters.tex:282-284`), which refuses `other_compiler_tests/OprPa3.fss` ('Invalid overloading of ABOVE in component OprPa3: (String, String)->Boolean and [\T extends Compareish[\T,<=,ABOVE\], opr <=\](Compareish[\T,<=,ABOVE\], T)->Boolean', seen in a scratch build of step 3's first form) and accepts nothing more than the landed reading refuses; the brief's names with the type's other parameters generic, step 3's first form, which refuses `OprPa3` too. Evidence: the brief's step 3; fork X29's default, "the rung lands the narrower reading that keeps the declaration valid"; `OprPa3` compiles on the landed code (rc=0) and crashed on the base (R-1366). The wider reading's sites, the reserved point: `OprPa3`, and a program whose instance passes `ODOT` beside a top-level `opr OTIMES(a: Any, b: ZZ32): String` (P2, section 11), each accepted here and refused by the letter.
2. The restrictions' place: in the overloading check, after the type check, where the method's refusal is also counted, so the family's three refusals are one stage's. Ways not taken: `TypeWellFormedChecker`, another rung's file in this run; the type checker's extends-clause check, whose errors stop the checker before the overloading check.
3. A pair that a restriction refuses is not also an overloading refusal: the method's own type's declarations are left out of its set (`providedBy`). Way not taken: the instance's methods in the overloading set too, which reports one defect twice ('There are multiple declarations of OTIMES' beside the restriction's words).
4. An opr-parameter method's own name is no operator of the unit: such methods are left out of both a method's set and the unit's operator names. Way not taken: a parameter's name read as an operator, which pairs two types' unrelated methods by their parameters' names.
5. The R-1502 check reuses `checkFunctionOverloading` and keeps the refusals that the set gives with the method and not without it (the de-duplication by text of `checkProvider`, `:646-650` at the base). Way not taken: a pair loop of its own, a second copy of the pair rules.
6. `tests/OprParamOverloadRefused.fss` is not added to step 7's list in this branch: the section's "For the landing" has its line come as section 6 of the batch record says, the gate trying it as a candidate whose `.test` changed (`CLIMB-BATCH-42.md:2544`). Way not taken: the line added here by step 10's general rule, which would list it before the gate's run.
7. The promoted test as a pair over a plain component: `OprArmDispatchLink.test` (link, red on the base at the crash) and `XXXOprArmDispatch.test` (run, the dispatch defect). Ways not taken: the run in the promoted test's key, red at the gate since the code generator's dispatch, not this rung's file, runs the plain arm; the pair's `XXX`-named component, whose link test is green on the base's crash, the harness reading any exception of an `XXX` component as expected.
8. The second pass guards the walk by the unit's and its environment's types. Way not taken: the walk merged with `objectExpressions`' walk, which runs for components alone and keeps the walk over the library.
9. NEW-D3-2 and NEW-D3-3 are rows with programs in this report, not tests: fork X18 keeps a case that a defect still breaks for the rung that fixes it, and the brief writes nothing else under `explorations/`.

## 10. The specification's sentences

None is made false. `grep -rn '~1502\|~1512\|~1548\|~1366' Specification --include=*.tex` prints nothing. The chapter's note (`Specification/basic/trait-parameters.tex:15-20`) names no `opr` support either way; Appendix I's sentence on `opr` arguments (`Specification/appendices/changes.tex:6793-6798`) is walk's (R-1367, R-1157); `:2052` lists the chapter's undescribed static arguments.

## 11. Defects, each with its home

- R-1366, R-1502, R-1512, R-1548: home 1, repaired, by `compiler_tests/OprArmDispatchLink.test` and `tests/OprParamOverloadRefused.fss` (the three refusals counted by the checker).
- NEW-D3-1, the compiled dispatch over an `opr`-generic arm runs the plain arm: home 2, a gated `XXX` test in the family's home, `compiler_tests/XXXOprArmDispatch.test`, and a row. The code generator is not this rung's (the section's "Not").
- NEW-D3-2, the provider check reads an inherited opr-parameter method under its parameter's name: home 3 by fork X18, a row with its programs here.
- NEW-D3-3, the checker crashes on a method's own `opr` parameter named as its type's: home 3 by fork X18, a row with its programs here.
- R-1367 rewritten (record.md): its last sentence named the checker's crash.

The programs (each run on `ba422dc28d`'s build unless said; `ProvSplit` and `OprClash` crashed on the base with R-1366's and NEW-D3-3's exceptions):

`ProvSplit` (NEW-D3-2; refused, 'Invalid overloading of ODOT in object Z: (A[\OTIMES\], ZZ32)->ZZ32 ... and (B[\OCIRC\], ZZ32)->String'; walk refuses it at load by R-1520, against the library's juxtaposition):

    component ProvSplit
    export Executable
    trait A[\opr ODOT\]
      opr ODOT(self, y: ZZ32): ZZ32 = 1
    end
    trait B[\opr ODOT\]
      opr ODOT(self, y: ZZ32): String = "b"
    end
    object Z extends { A[\OTIMES\], B[\OCIRC\] } end
    run(): () = do
      n: ZZ32 = 3
      assert(Z OTIMES n, 1, "A's method")
      assert(Z OCIRC n, "b", "B's method")
      println("PASS")
    end
    end

`ProvMeetNoCall` (NEW-D3-2; compiles and prints `declared`; walk refuses it at load, 'Invalid overloading of OTIMES in X: X provides the functional methods OTIMES(self, ZZ32) of A[\OTIMES\] and OTIMES(self, ZZ32) of C, ...'; with a call `X OTIMES n` the checker refuses the call, 'Ambiguous call to operator OTIMES'):

    component ProvMeetNoCall
    export Executable
    trait A[\opr ODOT\]
      opr ODOT(self, y: ZZ32): ZZ32 = 1
    end
    trait C
      opr OTIMES(self, y: ZZ32): String = "c"
    end
    object X extends { A[\OTIMES\], C } end
    run(): () = do
      n: ZZ32 = 3
      println("declared")
    end
    end

`OprClash` (NEW-D3-3; 'java.lang.ClassCastException: class com.sun.fortress.nodes.TraitType cannot be cast to class com.sun.fortress.nodes.IdOrOp', `at com.sun.fortress.compiler.typechecker.StaticTypeReplacer.forStaticParam(StaticTypeReplacer.java:210)`, the same on the base; walk: 'No matches for instantiation of overloaded method get with [OCIRC]'); `OprClashFn` is the same with `pick[\opr ODOT\]` in `trait Tb[\opr ODOT\]`, same crash:

    component OprClash
    export Executable
    object Box[\opr ODOT\](v: ZZ32)
      get[\opr ODOT\](x: ZZ32): ZZ32 = v + x
      get(x: String): ZZ32 = v
    end
    run(): () = do
      b = Box[\OTIMES\](3)
      println(b.get[\OCIRC\](4))
    end
    end

P2, a reserved point's program (accepted, prints 3; the letter refuses it):

    component P2
    export Executable
    trait Baz[\opr OP\]
      opr OP(self, y: ZZ32): ZZ32 = y
    end
    object Bar extends Baz[\ODOT\] end
    opr OTIMES(a: Any, b: ZZ32): String = "t"
    run(): () = println(Bar ODOT 3)
    end

Other programs run on the change (scratch builds of steps 3 and 4, then the built tree): with no instance, `trait Baz[\opr OP\]` beside `opr OTIMES(a: Any, b: ZZ32): String` refused by the Return Type Rule at `OTIMES`; `trait L[\opr OPPP\] extends Baz[\OPPP\]`, `object Bar extends L[\ODOT\]` beside that `OTIMES`, refused at every operator of the unit; `Baz[\OTIMES\]` with a `String` method beside it, accepted and run; restriction 1 with a prefix and an infix method given one operator, accepted (the specification's "of the same fixity"); `S[\OTIMES\]` with its own `OTIMES`, `Q2[\ODOT, ODOT\]` inheriting `Q`'s two methods of one fixity whose parameter types differ, `trait L[\opr OPPP\] extends Q[\OPPP, OPPP\]`, `Z[\+\]` with its own `+`: each refused with its restriction's words; the four rows' reproducers (`OprOwnOperator.fss`, `DeOprSameActual.fss`, `OprO3.fss`, `OprParamOwnMethodTrait.fss`), each refused, 1 error; `compiler_tests/Compiled10.m.fss`, `other_compiler_tests/OprPa1.fss` and `OprPa3.fss`, accepted.

## 12. For FACTS

none beyond record.md's entry.

## 13. Commands worked out

- The count stage under JFR: `JAVA_TOOL_OPTIONS="-XX:StartFlightRecording=filename=$W/tmp/count/prof/rec-%p.jfr,settings=profile" explorations/coordinator/tools/checker-count/run.sh ...` records each JVM the stage starts, the checker's the larger file; `jfr view hot-methods FILE` and `jfr print --events jdk.ExecutionSample --stack-depth 300 FILE` with an `awk` count per event of a frame's name give the share of a method.
- The base's count stage, timed from the base build with outputs in the worktree: `cd <base build>`, the call's setup lines with `TMPDIR` in the worktree, then step 2's command.

## 14. Names added, and competing declarations

`grep -rlw NAME ProjectFortress/src/com/sun/fortress ProjectFortress/tests ProjectFortress/*_tests` for each name added: `oprInstances`, `oprInstancesWalked`, `oprParameterTexts`, `passedOperators`, `isOprParameterMethod`, `checkOprParameterMethods`, `checkOprInstances` occur in `OverloadingChecker.scala` alone; `providedBy` also names a local function of `STypesUtil.providedMethods` (`scala_src/useful/STypesUtil.scala:1982`) and a private method of walk's `OverloadedFunction` (`interpreter/evaluator/values/OverloadedFunction.java:2616`), neither in the checker's class, so no declaration competes. Mine reads `allMethods`, what a type declares or inherits, as `checkOverloading()`'s loop over the unit's types reads it (`OverloadingChecker.scala:520` at the base), not `providedMethods`, which leaves out what an `override` overrides: the restrictions name methods that a type "declares or inherits". `OprArmDispatch` and `OprArmDispatchLink` occur in the three test files alone.

## 15. Programs run old against new

The old code is the base build through `old-fortress.sh` (or this worktree before its first build of an edit, for the harness runs of section 2); the new, this branch's build.

| program | base `47ec9dd496` | this branch |
|---|---|---|
| `tests/OprParamOverloadRefused.fss`, compiled, both libraries | crash, 'NamedOp cannot be cast to Id' | refused, 3 errors, as its key names |
| `compiler_tests/OprArmDispatch.fss` | crash at the link | links; run 'FAIL: 1 =/= 2' (NEW-D3-1) |
| `other_compiler_tests/OprPa3.fss`, `typecheck` | crash, 'NamedOp cannot be cast to Id' | accepted (rc 0) |
| `ProvSplit` (section 11) | crash, 'NamedOp cannot be cast to Id' | refused, 'Invalid overloading of ODOT in object Z' (NEW-D3-2) |
| `ProvMeetNoCall` (section 11) | compiles | compiles, runs, prints `declared` (NEW-D3-2) |
| `OprClash` (section 11) | crash, 'TraitType cannot be cast to IdOrOp' | the same (NEW-D3-3) |
| the checker count over the interpreter's library | `#total 0` | `#total 0`, same table and `run.txt` |

