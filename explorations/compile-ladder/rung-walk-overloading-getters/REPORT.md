# Climb batch 40b, rung W1: walk's overloading and its getters

- problem: twelve rows of walk's overloading that climb batch 39's runs, the plan-40 probes and climb batch 40's run 1 filed, each reproduced red through the harness on the base, `explorations/fortress-gap-ledger.md:594` (R-1385) to `:603` (R-1429), `:447` (R-1360), `:738` (R-1395)
- spec: `Specification/basic/overloading.tex:291-412` ("Overloading Resolution"); `Specification/advanced/overloading.tex:259-529` ("Meet Rule"); `Specification/basic/traits.tex:424-716` ("Method Declarations")
- precedent: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/DottedMethodApplication.java:196-236` (`genericOverloadsAt`, a dotted call's written static arguments read by bounds and equal domains), `OverloadedFunction.java` `traitMethodPairValid` (the top-level-inside-method refusal for a generic trait's method), `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/IntNat.java:127-147` (a size unified with its static parameter)
- deviation: a written static argument's bounds choose only among instances of equal domain, where the dotted precedent drops every instance whose bounds fail, since `Library/Set.fss:86` and `:110` call bounded declarations at tuple types (below); none from the specification's spelling
- historical: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/FTraitOrObject.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/Bool.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/SymbolicType.java`

One launch of this role worked the rung. The worktree was seeded from `/home/user/fortress-base40b` (base build at eaf3b4ebc5, an ancestor of the base 0f595ad34f whose later commits change only `explorations/`, `.claude/` and `docs/`), and every row ran on its own build.

## What changed and why, row by row

Commits on `wip/rung-walk-overloading-getters`, oldest first: 72281c1aca (R-1385), a5d5256a5b (R-1386), d2bcd4a3de (R-1367's `bool` half), a840981315 (R-1423), 4971b81302 (R-1424), e4ad3a05d0 (R-1429), bf73edbb4a (R-1392), b45ff13166 (expected failures for R-1393, R-1394, R-1395, R-1360), 88feb07c20 (two corrections that the whole suite asked for, R-1385 and R-1386).

1. **R-1385, fixed.** `OverloadedFunction.OverloadComparisonResult.completeOverloadingCheck` now refuses a pair of a top-level function, plain or generic, and a functional method whose declared domain holds the function's (`topLevelInsideFunctionalMethod`, `topLevelFunction`, called through `refuseTopLevelInsideMethod`), with the message the existing generic-trait case gave, 'the top-level function is more specific than the functional method'. It runs after every other reading of the pair, so a pair that another rule refuses keeps that rule's message (`tests/GenericInsideTraitMethodReturnRuleWalk`, 'fails the Return Type Rule'). The parameter-by-parameter check had passed the plain pair because it reads the object `Pl` as excluding the trait `Plain` (R-697's reading), and the generic pair because `T extends SubPlain` is ordered below `Plain`. Tests promoted: `XXXPlainInsideTraitMethodRefusedWalk` to `PlainInsideTraitMethodRefusedWalk`, `XXXGenericInsidePlainTraitMethodRefusedWalk` to `GenericInsidePlainTraitMethodRefusedWalk`.
2. **R-1386, fixed.** `OverloadedFunction.Factory.make` (a top-level call's written static arguments) instantiates each generic declaration whose static parameters take the arguments, as before, and of two instances whose domains are equal keeps one whose header bounds and own `where` clause the arguments meet (`boundsHold`) beside one whose bounds they do not, and otherwise the one whose declared domain lies strictly inside the other's (`declaredStrictlyInside`), as `DottedMethodApplication.genericOverloadsAt` does for a dotted call. Test promoted: `XXXGenericWrittenBoundsTopLevelWalk` to `GenericWrittenBoundsTopLevelWalk`.
3. **R-1367, its `bool` half fixed, its `opr` half reported.** `FTraitOrObject.unifyNonVarGeneric` passes a `bool` static argument to `unifyStaticArg`, and `Bool.unifyStaticArg` binds the `bool` static parameter the declared type writes, as `IntNat` binds a size. The `opr` half is not small: inference skips an instance's `opr` arguments (`getTypeParams()` leaves them out, `FTraitOrObject.java:300`), `FTypeOpr.unifyStaticArg` is unimplemented, and with both repaired in a trial build the instance still declares `x: OpBox[\ODOT\]`, since `EvalType.forOpArg` (`interpreter/evaluator/EvalType.java:323-325`, rung W2's file) makes the operator of the written name and reads no binding: 'Unification error: Closure/Constructor for onlyO param 1 (x:OpBox[\ODOT\]) got arg OpBox[\+\] of type OpBox[\+\]'. The trial's two repairs were taken back. Tests: `XXXGenericArmBoolOprWalk` split into the plain `GenericArmBoolWalk` (the `bool` arm and the plain arm) and the expected failure `XXXGenericArmOprWalk` (the `opr` arm).
4. **R-1423, fixed.** `Factory.make` gives a generic trait's or object's functional method whose own static parameters take the written arguments its instance at those alone (`ownArgsInstance`): the trait's parameters stay symbolic, and the instance, a `GenericFunctionalMethod.OwnClosure`, invokes the receiver's method at the written arguments, as walk's instance for an instantiated generic trait does. It is made only where no instance of the same declaration at a trait's instance takes the arguments, so `tests/GenericTraitGenericFunctionalMethodWalk` keeps its one instance. Test promoted: `XXXGenericObjectFunctionalMethodStaticArgWalk` to `GenericObjectFunctionalMethodStaticArgWalk`, renamed in `explorations/compile-ladder/gate/suite-compiled.tsv`.
5. **R-1424, fixed.** `validOnDeclaredDomains` reads a pair of two generic traits' functional methods, neither with static parameters of its own, as two own generics (`genericPairValid`), where the parameter-by-parameter check refused it. New test `GenericTraitNumberFirstMethodWalk`: the pair within one component, a self-typed `Grp` and a generic trait `Vc` with an element-first `plus`, refused on the base and run after. The row's program, promoted to `GenericTraitNumberFirstOperatorWalk`, needed one more line: its trait `Vec` beside `AdditiveGroup` also meets the library's number-first `+` of an array (`Library/FortressLibrary.fss:5280`), a pair that the Meet Rule refuses because a type can extend both `Vec` and an array (P-160, as revival-changes "Dispatch and overloading" gives it); after the fix walk refuses the row's program by that pair on an empty cache, 'fails the Meet Rule'. The promoted test's trait now `excludes { AnyMultiplicativeRing, HasRank }`, and runs. With that clause the base's walk also runs it (below, "Programs run old against new"), so the plain-named promoted test shows no failure on the base; `GenericTraitNumberFirstMethodWalk` is the fix's test. Renamed in the gate's compiled list.
6. **R-1429, fixed.** The trace put the cause in `SymbolicType.excludesOtherInner` (flipped there from `FType.excludesOtherInner`): `T`'s bound `MultiplicativeRing[\T\]` was read with `T` symbolic against the object `RR64`, whose supertypes hold `MultiplicativeRing[\RR64\]`, so `RR64` was read as excluding `T`, and the pair passed as distinct. A trace print in the pair check, taken out again, showed it: `TRACE1429 k=0 p1=RR64 (FTypeObject) p2=T@… (SymbolicInstantiatedType) excludes=true ownPair=true` and `TRACE1429 distinct=true differAtObjects=false p1better=-1 p2better=-1 unrelated=1 sym=true/true`. `boundAtLeaf` reads a bound that names the static parameter at its own static arguments, at an object type in the parameter's place. Test promoted: `XXXNumberTimesArrayBesideGenericVectorWalk` to `NumberTimesArrayBesideGenericVectorWalk`.
7. **R-1392, fixed, by R-1429's cause.** The same reading between two static parameters' bounds: `Cmp[\T\]`, `T`'s bound, at `K`, `U`'s bound, an object that extends `Cmp[\K\]`. New test `FBoundedPairOverlapRefusedWalk`, the row's program, refused 'fails the Meet Rule'.
8. **R-1393, R-1394, R-1395's walk half: expected failures, not small.** Each asserts the rule's answer (P-151: a `where` condition on a method's own static parameters bounds them). R-1393 (`XXXGenericFunctionalMethodWhereAtCallWalk`): the functional method calls the receiver's dotted overloads, which walk chooses by their domains, a generic method's instance reading no `where` clause (R-1313's cause, `GenericMethod.java`), beyond this section's members. R-1394 (`XXXWhereDroppedRedeclarationRefusedWalk`): mechanism not traced. R-1395 (`XXXWhereBoundImplementsAbstractMethodWalk`): read in the code, walk shares one symbolic instance among generic declarations whose header bounds and `where` clauses compare equal (`GenericFunctionOrMethod.GenericComparer`), so `[\U extends A\]` and `[\U\] where { U extends A }` give `U` two symbolic types and `Constructor.definedBelow` finds no body at the abstract method's domain; the repair is in that comparer, shared by every generic's symbolic instance, not at `Constructor.java:443-450`.
9. **R-1360: expected failure, not small.** `XXXGetterCalledWithParensRefusedWalk` (the call in a top-level variable's initialiser, `load_exception_contains=No such method`). Walk cannot tell a getter from a method nor `t.g` from `t.g()`: the getter and setter desugaring, which walk runs (`Shell.java:1288`, default on), drops the `getter` modifier (`compiler/desugarer/DesugaringVisitor.java:604`) and rewrites `t.g` as `t.g(())` (`:494-498`). Walk's cached tree of the plan-40 probe shows it: both calls are `MethodInvocation`s of `g` with a `VoidLiteralExpr`, their spans apart, and the `FnDecl`s of `g` carry `_mods=""` (`default_repository/caches/interpreter_cache/GetterParens-*.tfs`, read with grep). The repair reaches that shared phase, beyond this rung's files; the probe on the base: `bin/fortress GetterParens.fss` printed `field access: true` and `with parentheses: true`. No library or test program needed respelling, since nothing was refused.
10. **R-1425: expected failure kept, not small.** The program's one `+` is never in an overload set with `Vector`'s: the sets that join a unit's declarations with the library's are made by the shared phases (`compiler/OverloadRewriter.java`, `_RewriteFnOverloadDecl`) and read at load (`interpreter/evaluator/BuildTopLevelEnvironments.java:122-185`), where the program declares two or more of the name and on an empty cache (R-342). R-1385's fix refuses such a pair wherever walk checks it. The test stays `XXXProgramVectorPlusBesideLibraryMethodWalk`, unrenamed.

R-1427 is left, as the section asks: its pair is C4's own `×` (`explorations/run-c4/src/FlatArrays.fss:25`).

## The failing runs and the passing runs

The failing run of all thirteen tests, through the harness on the base's code, before any build of an edit:

    COLD_CACHE=1 explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/rung-walk-overloading-getters/h1 <the thirteen .fss and their .test files>

Each test's `Expected failure:` line was echoed in that call before the harness ran (the transcript holds them), for example "Expected failure: PlainInsideTraitMethodRefusedWalk and GenericInsidePlainTraitMethodRefusedWalk load and run, no load exception 'is more specific than the functional method' (R-1385)". Lines of that run:

    # harness-one 2026-12-10T23:56:03Z; tree 0f595ad34f; nproc=4; load 1.84 2.62 4.29; ... FORTRESS_THREADS=4; cache empty
    No matches for instantiation of overloaded function {
    FAIL: J1/0:A =/= J1/0:B; a B meets only the second declaration's where condition
    FAIL: a ZZ32: 1 =/= a ZZ32: 2; overloading.tex, section "Overloading Resolution": the bool arm takes a BoolBox
    Tests run: 13,  Failures: 13,  Errors: 0

Each of the thirteen failed as its line said: `Missing expected refusal at load` for the seven refusal tests, 'No matches for instantiation' (R-1423), 'with generic type, at least one pair of parameters must have excluding types' naming `AdditiveGroup`'s `+` and `Vec`'s (R-1424), 'Object O does not define an abstract method declared in type T' (R-1395), 'fails because their parameter lists have the same types' (R-1386), and the two assertions quoted.

Tests written or split after the first build ran on the old code first (`explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base40b <tree>/tmp/old-caches P.fss`, from a folder under `tmp/`), each with its `Expected failure:` line:

    GenericArmBoolWalk:  FAIL: a ZZ32: 1 =/= a ZZ32: 2; overloading.tex, section "Overloading Resolution": the bool arm takes a BoolBox    rc=1
    GenericTraitNumberFirstMethodWalk:  ...plus(self:(Grp[\G\] & {G}),other:G):G ... have parameters / with generic type, at least one pair of parameters must have excluding types    rc=1

The first expected failure added, `XXXGenericArmOprWalk`, was shown red on a deliberate change (its asserted 3 set to 1 for one run, then restored): `Missing expected failure`, `Tests run: 1,  Failures: 1,  Errors: 0`.

The last run of the rung's tests after the last change of code is the whole suite's, `ant testSystem` on 88feb07c20, which ran all fifteen, for example:

    [junit]  interpret …/ProjectFortress/tests/PlainInsideTraitMethodRefusedWalk  OK Saw expected refusal at load
    [junit]  interpret …/ProjectFortress/tests/GenericWrittenBoundsTopLevelWalk  OK (time = 1120ms)
    [junit]  interpret …/ProjectFortress/tests/GenericTraitNumberFirstMethodWalk  OK (time = 951ms)
    [junit]  interpret …/ProjectFortress/tests/NumberTimesArrayBesideGenericVectorWalk  OK Saw expected refusal at load
    [junit]  interpret …/ProjectFortress/tests/XXXGetterCalledWithParensRefusedWalk  Saw expected failure: loaded and ran, not refused at load

The run of the fifteen alone on bf73edbb4a's code (`COLD_CACHE=1 … harness-one.sh <tree>/tmp/rung-walk-overloading-getters/hfinal <the fifteen>`) gave `OK (15 tests)`.

## The whole suites

- `ant testSystem`, on 88feb07c20: `BUILD SUCCESSFUL`, `Total time: 5 minutes 46 seconds`; shards `Tests run: 246`, `252`, `261`, `258`, each `Failures: 0, Errors: 0`.
- The run before it, on b45ff13166: `BUILD FAILED`, two failures, which 88feb07c20 corrects: `tests/GenericInsideTraitMethodReturnRuleWalk` ('Refused at load, but did not satisfy load_exception_contains', the new refusal ahead of the Return Type Rule's) and `tests/ReflectTest` ('No matches for instantiation of overloaded function { BIG {_BIG }[\T extends StandardTotalOrder[\T\]\]… } with ((String,Type))', `ReflectTest.fss:175`, then, with the first correction, 'Failed to find any matching overload, args = (PrimitiveArray[\(String,Type),4\])' at `Library/Set.fss:86`, the `StandardTotalOrder`-bounded `quicksort` dropped).
- `ant testQuick`: see "testQuick" at the end.
- The microGPT checks under walk, `explorations/coordinator/tools/mg-run.sh <tree>/tmp/mg w1`, on 88feb07c20: `VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS` for each of the three, `all 3: secs=88 passed=3 of 3`. An earlier run on e4ad3a05d0 (after R-1429's fix, each check from an empty cache) gave the same verdicts.

## The stages

None: every path the rung changes is walk's (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/`, which the brief's stage-blind list holds), its tests (`ProjectFortress/tests/`) and the gate's compiled list (`explorations/`). STAGE_BLIND: `interpreter/evaluator/values/OverloadedFunction.java`, `interpreter/evaluator/types/FTraitOrObject.java`, `interpreter/evaluator/types/Bool.java`, `interpreter/evaluator/types/SymbolicType.java`, the tests listed above, `explorations/compile-ladder/gate/suite-compiled.tsv`.

## Where the fixes belong, and the precedent search

The load check and the instance factory are `OverloadedFunction`'s (`explorations/coordinator/map/modules-and-phases.md`, walk's overloading); exclusion is the types' own (`FType`, `SymbolicType`); a static argument's unification is the instance type's (`FTraitOrObject.unifyNonVarGeneric`, `IntNat`, `SymbolicNat`). Precedents followed: R-1386 and R-1423 as `DottedMethodApplication.genericOverloadsAt` and `GenericFunctionalMethod.OwnClosure` (the one site of each kind); R-1385 as `traitMethodPairValid`'s refusal and message (one site); R-1367 as `IntNat.unifyStaticArg` and `SymbolicNat.unifyStaticArg` (two sites); R-1424 as `traitMethodPairValid`'s reading through `genericPairValid` (one site).

## What the specification settles

`Specification/basic/components/source-code.tex`, "Import Statements" (no top-level function more specific than a functional method) settles R-1385 and R-1425; `basic/overloading.tex`, "Overloading Resolution" and `advanced/overloading.tex`, "Declarations with Static Parameters" (a declaration applicable only at an instance within its bounds) settle R-1386; "Meet Rule" settles R-1392, R-1424 and R-1429; P-151 settles R-1393 to R-1395; `basic/traits.tex`, "Method Declarations" settles R-1360. Each fix or expected failure asserts that answer.

## Programs run old against new

- `GenericTraitNumberFirstOperatorWalk` with its trait excluding `HasRank`: the old code ran it (`PASS`, rc=0), the new runs it.
- The row's own R-1424 program (the trait not excluding `HasRank`), copied: the old code refused it, 'at least one pair of parameters must have excluding types' (`AdditiveGroup`'s `+` and `Vec`'s); the new code, with an empty caches folder, 'fails the Meet Rule' (the library's number-first array `+` and `Vec`'s); with a filled cache both run it (R-342).
- The plan-40 probe `GetterParens.fss`: the old code printed `true` twice (R-1360 unchanged by the rung).

## Sentences of the specification made false

The rows' own grep, `grep -rn '~1385\b\|~1386\b\|~1367\b\|~1360\b\|~1395\b\|~1423\b\|~1424\b\|~1425\b\|~1429\b\|~1392\b\|~1393\b\|~1394\b' Specification --include=*.tex`, prints nothing. A grep of the text for what the interpreter does with a `bool` parameter finds two, both from R-1367's `bool` half, for the batch after (rung D edits the specification in this run):

- `Specification/basic/inference.tex:530-533`, made false. Before: "Neither implementation infers a \KWD{bool} parameter yet: the compiled type checker refuses by name to infer a \KWD{bool}, \KWD{dim} or \KWD{unit} parameter, and the interpreter does not unify a \KWD{bool} one (row~307 of the revival's gap ledger)." After, in substance: the compiled type checker refuses by name to infer a `bool`, `dim` or `unit` parameter (row 307); the interpreter unifies a `bool` static argument with the `bool` parameter that a parameter type writes, as it does a size, but not an operator one (row 1367).
- `Specification/appendices/changes.tex:6794-6796`, "\KWD{bool} is not usable (row~307), and the interpreter stops on an object whose \KWD{opr} static parameter names an operator method of that object (row~1157)": made false for the interpreter, which now runs a declaration generic in a `bool` parameter at a `bool` argument (`tests/GenericArmBoolWalk.fss`); true still of the compiled checker.

No sentence of `basic/overloading.tex`, `advanced/overloading.tex`, `basic/traits.tex`, `basic/components/source-code.tex` or `basic/trait-parameters.tex` says what walk does at the other rows; `appendices/changes.tex:3273-3280` (an object type over a static parameter read as excluding, R-788's shape) stays true, since R-1429's reading changes an F-bound at an object, not `Box[\T\]` beside `Box[\ZZ32\]`.

## Points to report

- Each row's fix as made: R-1385 `OverloadedFunction.topLevelInsideFunctionalMethod`, `topLevelFunction`, `refuseTopLevelInsideMethod`; R-1386 `OverloadedFunction.Factory.make`, `boundsHold`, `sameInstanceDomain`, `declaredStrictlyInside`; R-1367 `FTraitOrObject.unifyNonVarGeneric`, `Bool.unifyStaticArg`; R-1423 `OverloadedFunction.Factory.make`, `ownArgsInstance`; R-1424 `OverloadedFunction.validOnDeclaredDomains`; R-1429 and R-1392 `SymbolicType.excludesOtherInner`, `boundAtLeaf`.
- Tests: promoted `XXXPlainInsideTraitMethodRefusedWalk` to `PlainInsideTraitMethodRefusedWalk`, `XXXGenericInsidePlainTraitMethodRefusedWalk` to `GenericInsidePlainTraitMethodRefusedWalk`, `XXXGenericWrittenBoundsTopLevelWalk` to `GenericWrittenBoundsTopLevelWalk`, `XXXGenericObjectFunctionalMethodStaticArgWalk` to `GenericObjectFunctionalMethodStaticArgWalk`, `XXXGenericTraitNumberFirstOperatorWalk` to `GenericTraitNumberFirstOperatorWalk`, `XXXNumberTimesArrayBesideGenericVectorWalk` to `NumberTimesArrayBesideGenericVectorWalk`; split `XXXGenericArmBoolOprWalk` into `GenericArmBoolWalk` and `XXXGenericArmOprWalk`; new plain `FBoundedPairOverlapRefusedWalk`, `GenericTraitNumberFirstMethodWalk`; new expected failures `XXXGenericFunctionalMethodWhereAtCallWalk`, `XXXWhereDroppedRedeclarationRefusedWalk`, `XXXWhereBoundImplementsAbstractMethodWalk`, `XXXGetterCalledWithParensRefusedWalk`, `XXXGenericArmOprWalk`.
- A changed line of a test, its asserted values kept: `tests/GenericTraitNumberFirstOperatorWalk.fss:7`, `excludes { AnyMultiplicativeRing }` to `excludes { AnyMultiplicativeRing, HasRank }`, and its comment line, `:4`, which now names the library's number-first `+` of an array.
- Rows not small, each with its whole new line in record.md: R-1367 (its `opr` half), R-1393, R-1394, R-1395 (walk's half), R-1360, R-1425.
- Programs that walk refuses after the change: none of the library, of microGPT or of the walk suites (testSystem green; mg-run 7 of 7 three times). The suite's run on b45ff13166 found two that the first forms refused or ran differently, `tests/ReflectTest` through `Library/Set.fss:86` and `:110` and `tests/GenericInsideTraitMethodReturnRuleWalk`; 88feb07c20 changed the code, not the programs.
- Open rows that cite a file edited, beyond the section, each staying by fork X3 (the rung fixes no row beyond its section's): on `OverloadedFunction.java` R-416, R-97, R-384, R-539, R-589, R-697, R-779, R-785, R-787, R-788, R-806, R-893, R-999, R-1044, R-1221, R-1270, R-1271, R-1289, R-611 (R-1187, R-615, R-1016 and R-458 are not defects of the file's code); on `FTraitOrObject.java` R-371, R-846; on `SymbolicType.java` R-407.
- Sentences of the specification made false: `basic/inference.tex:530-533` and `appendices/changes.tex:6794-6796`, each before and after in "Sentences of the specification made false".
- Files edited: the four Java files above, the tests above, `explorations/compile-ladder/gate/suite-compiled.tsv`; `Bool.java` and `SymbolicType.java` lie beyond the files that the section names (`SymbolicType.excludesOtherInner` is where R-1429's trace put the cause; `Bool` is `IntNat`'s sibling for `bool` arguments).

## Decisions

1. **R-1386's bounds read only among equal domains.** Chosen: drop an instance only beside one of equal domain whose bounds hold, else by declared domain. Not taken: drop every instance whose bounds fail, as the dotted precedent does, which made `tests/ReflectTest` stop, since `Library/Set.fss` instantiates the `StandardTotalOrder`-bounded `BIG {}` and `quicksort` at a tuple type (above); and no bound read at all, which leaves R-1386. A written argument outside every declaration's bounds still runs under walk, as a single generic's instance does (`FGenericFunction.Factory.make` reads no header bound).
2. **R-1385's refusal after every other reading.** Chosen: `refuseTopLevelInsideMethod` at the end of the pair check and at its two early returns. Not taken: the refusal first, which renamed `GenericInsideTraitMethodReturnRuleWalk`'s refusal; and a reading inside `validOnDeclaredDomains` alone, which the plain pair never reaches (its parameter-by-parameter reading counts it distinct).
3. **R-1367 split.** Chosen: the `bool` half fixed in walk's types, the `opr` half reported with its cause in `EvalType.java`, a file of rung W2, which this rung does not edit. Not taken: the trial's `FTypeOpr.unifyStaticArg` and `getTypeParamsForName()` loop, kept out since no passing test reads them.
4. **R-1423 by a symbolic instance whose call invokes the receiver's method.** Chosen: `OwnClosure` at the trait's symbolic static arguments, in `OverloadedFunction.java`. Not taken: a new member of `GenericFunctionalMethod`, a file beyond the section's list, which the same package's access made needless.
5. **R-1424's tests.** Chosen: a new in-component test that fails on the base, and the promoted program corrected to the form P-160 asks for. Not taken: a gated refusal test of the row's program by the Meet Rule, since walk reads the library's pairs only on an empty cache (R-342) and the suite's shards fill their caches.
6. **R-1429 and R-1392 by the bound read at a leaf.** Chosen: `boundAtLeaf` in `SymbolicType`. Not taken: skipping an F-bound in exclusion, which would make walk read too little exclusion (an object outside `MultiplicativeRing` would no longer exclude `T`).
7. **R-1393, R-1394, R-1395, R-1360 and R-1425 as expected failures.** Their repairs reach `GenericMethod.java` (R-1313's cause), `GenericFunctionOrMethod.GenericComparer`, the shared getter desugaring or the shared overload rewriter, beyond the section's files (fork X3).

## Defects and their homes

- R-1385, R-1386, R-1423, R-1424, R-1429, R-1392: home 1, the rung's plain tests.
- R-1367's `bool` half: home 1 (`GenericArmBoolWalk`); its `opr` half: home 2 (`XXXGenericArmOprWalk`).
- R-1393, R-1394, R-1395's walk half, R-1360: home 2 (the four new expected failures; P-151 and `basic/traits.tex` settle them).
- R-1425: home 2 (its expected failure kept).
- R-1424's reproducer breaking the Meet Rule beside the library's number-first array `+`: no defect of the tree; walk refuses it on an empty cache only, R-342's defect, its row open.

## testQuick

`ant testQuick` on 88feb07c20 (the compiler, othercompiler and library tracks; the rung changes none of their code, and the brief asks for the run): `BUILD SUCCESSFUL`, `Total time: 10 minutes 22 seconds`.

## The checker on the plain tests that assert a valid program

`FORTRESS_LIBRARY=one bin/fortress typecheck`, once each with this build, from a copy under `tmp/`:

- `GenericTraitNumberFirstMethodWalk.fss`: no error, rc=0, so the checker accepts the pair that walk now loads.
- `GenericArmBoolWalk.fss`: 'Static argument inference for the bool static parameter b is not supported by the type checker.', rc=255. That is the checker's own limit (R-307); the static call's inference of a `bool` argument is a case that `basic/inference.tex:427-429` does not yet describe, and the walk test asserts the dispatch at run time, where `basic/overloading.tex`, "Overloading Resolution" makes the generic declaration applicable at the instance that the value fixes.
- `GenericObjectFunctionalMethodStaticArgWalk` and `GenericTraitNumberFirstOperatorWalk` are on the gate's compiled list, renamed there, and the gate judges them; `GenericTraitNumberFirstOperatorWalk`'s added `HasRank` exclusion is not seen by the compiled path before the gate.

## Questions for the curator

One fork, met by decision 1 and not taken: whether a tuple type whose elements are totally ordered meets a `StandardTotalOrder[\T\]` bound. P-154 leaves the tuples' rule open; the library as the team wrote it instantiates bounded declarations at tuple types (`Library/Set.fss:86`, `:110`, a set of pairs in `tests/ReflectTest.fss:175`), and the subtype rules make no tuple type a subtype of a trait. The rung's fix reads bounds only between instances of equal domain, which leaves the question as it was.
