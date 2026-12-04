<!-- The run of each gap-ledger row filed since 2026-12-03 23:00 UTC from reading the code alone, by the curator's rule of 2026-12-04 21:4x UTC: for each row the smallest program on the path it names, the command, the output and the verdict, the rows rewritten with their reproducers, three new rows for defects met on the way, and the FACTS sentences that the runs make stale. -->

# The rows filed by reading, run

Base: `main` at `3edc90114` when the ledger was written; every program ran in the worktree `/home/user/fortress-rbr`, detached at `eb486e094`, built there by `ant compileAll` and the library order (no base build passed the three checks of `worktrees.md`). Tests and probes were copied unchanged into the main tree. `bin/fortress` is walk, `bin/fortress compile` the compiled checker and code generator against the compiler's prelude, and `FORTRESS_LIBRARY=one` the one library. Harness runs: `explorations/compile-ladder/rung-inference-walk/harness-one.sh` (walk) and `explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh` with `ONE_JVM=1` (compiled), both at `FORTRESS_THREADS=4`.

## Which rows

The brief's six: R-1240, R-1241, R-1246, R-1247, R-1248, R-1252. From `git log -p --since='2026-12-03 23:00' -- explorations/fortress-gap-ledger.md`, the rows added or rewritten since then with reproducer `none` are R-18, R-122, R-300, R-368, R-407, R-470, R-501, R-700, R-845, R-908, R-962, R-1089, R-1113, R-1115, R-1175, R-1237 to R-1253 (less R-1251, which has a reproducer). Of these, the notes of these say that the row, or a half of it, is known by reading, and they were added to the list:

- whole row: R-700 ("By reading, not run"), R-1113 ("By reading, not run"), R-1115 ("By reading."), R-1253 ("By reading."), R-1245 ("By reading at a8e937ab8 ... the message was not observed"), R-1244 ("Unobserved ... no program in the tree shows it");
- one half: R-122 (the compiled path "by reading"), R-908 ("The string half is by reading"), R-1237 (the specification's own example, "inferred, not run").

Left out, with the reason: R-18, R-300, R-407, R-470, R-501, R-845, R-962, R-1089, R-1238, R-1239, R-1242, R-1249 cite a run (a probe, a capture or a command and its output); R-1175 is retired; R-1243 was run (its probes "gave that message; walk printed 7 and 12"), only its mechanism is read. R-368 and R-1250 cite no run and do not say "by reading": their claims rest on `FortressMethodAdapter.java:257-302`; they are listed here for the next pass, not run.

## Each row

### R-1240, `TypeAnalyzer.ancestors` ignores a conditional parent (compiled)

Program `ProjectFortress/compiler_tests/XXXConditionalParentExclusionChecker.fss`: `trait P[\E\] extends { G[\ZZ32\] where { E extends Fine } }`, `trait Q[\E\] extends G[\String\]`, `f(x: P[\Yes\])` beside `f(x: Q[\Yes\])`, `Yes extends Fine`.

    bin/fortress compile CondParentExcl.fss
        Invalid overloading of f in component CondParentExcl:
         P[\Yes\]->ZZ32 @ .../CondParentExcl.fss:11:1-24
     and Q[\Yes\]->ZZ32 @ .../CondParentExcl.fss:12:1-25
    File CondParentExcl.fss has 1 error.

Control, the parent written unconditionally (`trait P[\E\] extends G[\ZZ32\]`): `compile` rc 0, `bin/fortress run CondParentExclCtl` prints `3`. Verdict: confirmed through `checkP` (instantiation exclusion). The `above` reader of the same claim is not run by this program. Reproducer: the `XXX` test.

### R-1252, the inherited `excludes` clause read at every instance (compiled)

Program `ProjectFortress/compiler_tests/XXXConditionalParentExcludesChecker.fss`: `trait A excludes { B }`, `trait P[\E\] extends { A where { E extends Fine } }`, `object Both extends { P[\String\], B }`.

    bin/fortress compile CondParentExcludes.fss
    .../CondParentExcludes.fss:8:23-31:
        Types P[\String\] and B exclude each other.  Both must not extend them.
    ...
    File CondParentExcludes.fss has 4 errors.

`String` does not extend `Fine`, so `P[\String\]` is no `A`. Verdict: confirmed. Reproducer: the `XXX` test.

### R-1241, Appendix I's stale sentence on R-547 (specification)

The sentence, `sed -n 3785,3787p Specification/appendices/changes.tex` at eb486e094:

    for declarations with static parameters (row~546 of the revival's gap ledger);
    and its verdict on a trait between the two that provides both declarations of a
    functional method can depend on the components it compiled before (row~547).

R-547's program is `compiler_tests/XXXFunctionalMethodMeetBetweenTraits`. `ONE_JVM=1 junit.sh alone ProjectFortress/compiler_tests XXXFunctionalMethodMeetBetweenTraits.test`, then `ONE_JVM=1 junit.sh after ProjectFortress/compiler_tests CoverageReturnGood.test XXXFunctionalMethodMeetBetweenTraits.test`: both runs print

        Invalid overloading of choose in trait M:
    File XXXFunctionalMethodMeetBetweenTraits.fss has 1 error.
     Saw expected failure

with `OK (1 test)` and `OK (4 tests)`. The verdict does not depend on what compiled before. Verdict: confirmed. Reproducer: that test; the defect itself is text, which no program gates.

### R-1246, no code-generator case for an array comprehension (compiled)

Program `a = [ i |-> 2 i | i <- 0#3 ]` in a block.

    bin/fortress compile ArrComp.fss                       (prelude)
    FORTRESS_LIBRARY=one bin/fortress compile ArrComp.fss  (one library)
    .../ArrComp.fss:5:9:
        Variable i is not defined.
    .../ArrComp.fss:5:17:
        Variable i is not defined.
    File ArrComp.fss has 2 errors.

Both libraries stop at name binding, as walk does (R-50), so no program reaches the code generator. Verdict: not confirmed, and not confirmable now: the row's gap is in code that no run reaches. Rewritten to `CONTESTED`, reproducer `none`, with the command and output in its notes and what settles it (a compile once R-50's name binding lands). R-50's notes say "the compiled path was not tried": these runs try it, for the next pass.

### R-1247, an object's generic method outside its bound (walk)

Probe `explorations/gap-ledger-probes/reproducers/GenericMethodBoundObjectWalk.fss`, `Holder().pick(n)` for `pick[\T extends Shape\](x: T)` in `object Holder()` and `n: ZZ32 = 3`; beside it `GenericMethodBoundTraitWalk.fss`, the method in a trait.

    bin/fortress GenericMethodBoundObjectWalk.fss
    com.sun.fortress.exceptions.InterpreterBug: .../GenericMethodBoundObjectWalk.fss:12:11-25:
    ** bug! Meet(ZZ32, Shape) not a singleton: []

    bin/fortress GenericMethodBoundTraitWalk.fss
    com.sun.fortress.exceptions.ProgramError: .../GenericMethodBoundTraitWalk.fss:13:11-25:
    Unification error: .../GenericMethodBoundTraitWalk.fss:7:19-22:
    Cannot unify ZZ32(class com.sun.fortress.interpreter.evaluator.types.FTypeObject)

Verdict: confirmed, except the message's text: today it names `ZZ32`, where the row quoted 'Meet(Int, Shape)' from the skeptic's capture. The claim is rewritten with `ZZ32`. Reproducer: a probe, not a gated test (decision 1).

### R-1248, two generic overloads share one symbolic instantiation (walk)

Program `ProjectFortress/tests/XXXGenericWhereOverloadsSameParamNameWalk.fss`: `f[\T\](x: T): ZZ32 where { T extends A }` beside `f[\T\](x: T): ZZ32 where { T extends B }`, `trait A excludes { B }`; `run` prints `loaded`.

    harness-one.sh .../h1 ProjectFortress/tests/XXXGenericWhereOverloadsSameParamNameWalk.fss
    com.sun.fortress.exceptions.ProgramError: ... XXXGenericWhereOverloadsSameParamNameWalk.fss:8:1-45: and
     OK Saw expected exception

Direct run of the same pair (`WhereSameT.fss`): '... fails because their parameter lists have the same types'. Control, the second declaration's parameter renamed `U` and nothing else (`tmp/p/WhereRenamed.fss`): `bin/fortress WhereRenamed.fss` prints `loaded`, rc 0. The rename alone changes the verdict, as the key of `symbolicStaticsByPartition`, `GenericComparer` (`interpreter/evaluator/values/GenericFunctionOrMethod.java`), compares the name, static parameters and bounds but not the `where` clause. Verdict: confirmed. Reproducer: the `XXX` test.

### R-700, `LinearCongruential` wraps before it reduces (walk, library)

Program `ProjectFortress/tests/XXXLinearCongruentialWrapStep.fss`: `LinearCongruential[\ZZ64\](999999, 4611686018427387903, 11, 1000003).random()` against `(mult state + add) MOD modulus` computed in `ZZ`.

    harness-one.sh .../h1 ProjectFortress/tests/XXXLinearCongruentialWrapStep.fss
    FAIL: a ZZ: 162344 =/= a ZZ: 649331; one step is (mult state + add) MOD modulus, computed in ZZ
     OK Saw expected exception

Python gives the same two numbers: the true step 649331, and the 64-bit wrapped product plus 11, reduced, 162344. Verdict: confirmed for `random`; `perturbed` has the same expression and is not run. Reproducer: the `XXX` test.

### R-1113, a field's type follows the order of a bound's list (compiled)

Program `ProjectFortress/compiler_tests/XXXGetterBoundOrderChecker.fss`: `fld: ZZ32` in `trait A`, `fld: String` in `trait B`, `readAB[\X extends { A, B }\](x: X): ZZ32 = x.fld` and `readBA[\X extends { B, A }\](x: X): ZZ32 = x.fld`. Run first as two files:

    bin/fortress compile GetterTieAB.fss      rc=0
    bin/fortress compile GetterTieBA.fss
    .../GetterTieBA.fss:10:43-46:
        Function body has type String, but declared return type is ZZ32.
    File GetterTieBA.fss has 1 error.

Verdict: confirmed; the row's "Settles it" program now exists. Status `CONTESTED` to `NEGATIVE-VERIFIED` (decision 2). The setter half is not run. Reproducer: the `XXX` test, which holds both orders and expects one error.

### R-1115, the integers chapter presents `ZZ` as a trait (specification)

`grep -n trait Specification/basic-lib/basic-integers.tex` prints `:16` "The trait \EXP{\mathbb{Z}}", `:106` "Here we present only the trait", `:229` `\KWD{trait}\ ... \mathbb{Z}`. The libraries: `Library/FortressLibrary.fsi:294`, `:518`, `:579`, `:649`, `:720` and `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:103`, `:147`, `:210`, `:332`, `:401` declare `RR64`, `NN64`, `ZZ32`, `ZZ64`, `ZZ` each `value object`. Probe `explorations/gap-ledger-probes/reproducers/IntegerTypesAreObjects.fss`, `object Mine extends ZZ`:

    bin/fortress IntegerTypesAreObjects.fss
    Attempt to extend object type ZZ, saw Local@0/0
    bin/fortress compile IntegerTypesAreObjects.fss
        Invalid type in extends clause: ZZ

Verdict: confirmed. Reproducer: the probe (the library half; the text no program gates).

### R-1253, the `NOR` entry describes `OR` (specification)

`sed -n 293,294p Specification/basic-lib/booleans.tex`: "returns \VAR{false} if both arguments are \VAR{false}; otherwise it returns \VAR{true}." The property, `:138`: `(a \nor b) = \neg (a \vee b)`. The library half: `harness-one.sh .../h1 ProjectFortress/tests/BooleanOplusNandNorMajorityWalk.fss` prints `PASS`, ` OK (time = 515ms)`; it asserts `a NOR b` against `NOT (a OR b)` and `false NOR false` against `true`. Verdict: confirmed. Reproducer: that test.

### R-1245, no code-generator case for an array literal (compiled)

Program `ProjectFortress/one_library_tests/XXXArrayLiteralCompiled.fss`, `a = [1 2 3]` in a block.

    FORTRESS_LIBRARY=one bin/fortress compile ArrLit.fss
    Exception in thread "main" com.sun.fortress.exceptions.CompilerError:
    .../ArrLit.fss:5:8-12:
        Can't compile ArrayElements at .../ArrLit.fss:5.8
        at com.sun.fortress.compiler.codegen.CodeGen.sayWhat(CodeGen.java:1845)
        at com.sun.fortress.compiler.codegen.CodeGen.defaultCase(CodeGen.java:2097)

    bin/fortress compile ArrLit.fss    (prelude)
        Type CompilerLibrary.Array is not available.
    File ArrLit.fss has 3 errors.

Verdict: confirmed with the one library; the prelude stops earlier, in the checker. Status `CONTESTED` to `NEGATIVE-VERIFIED`: the row was contested only because the message was not observed. The top-level and field forms are not run. Reproducer: the `XXX` test.

### R-1244, a template's two methods equal only at an instance (compiled)

Two programs: in `object Two[\T\]()`, `m(x: Box[\T\])` beside `m(x: Box[\ZZ32\])` (`TwoAtInstBox.fss`), and `m(x: T, y: ZZ32)`, `m(x: ZZ32, y: T)`, `m(x: ZZ32, y: ZZ32)` (`TwoAtInst.fss`), each called at `Two[\ZZ32\]()`.

    bin/fortress compile TwoAtInstBox.fss
        Invalid overloading of m in object Two:
         (Two[\T\], Box[\T\])->ZZ32 @ ...
     and (Two[\T\], Box[\ZZ32\])->ZZ32 @ ...
    bin/fortress TwoAtInstBox.fss
    ... fails because their parameter lists have the same types

The second program gives the same two refusals. Verdict: not confirmed; no program here reaches the class writer. The row stays `CONTESTED`, reproducer `none`, its notes now naming the programs tried and what settles it.

### R-122, the compiled half of `property` (compiled)

Program `ProjectFortress/tests/XXXPropertyDeclTopLevel.fss`, `property squaresNonnegative = FORALL (x: ZZ32) x x >= 0`.

    bin/fortress compile XXXPropertyDeclTopLevel.fss
    ** bug! Not yet implemented: PropertyDecl at .../XXXPropertyDeclTopLevel.fss:5.1
    File XXXPropertyDeclTopLevel.fss has 1 error.
    harness-one.sh .../h1 ProjectFortress/tests/XXXPropertyDeclTopLevel.fss
    . interpret tmp/h1/tests/XXXPropertyDeclTopLevel com.sun.fortress.exceptions.InterpreterBug: ** bug! Not yet implemented: PropertyDecl at ...:5.1
     OK Saw expected exception

Verdict: confirmed on both paths for the top-level form; the form inside an object is not run here. Reproducer: the `XXX` test.

### R-908, the string half of the prelude's `===` (compiled)

Probe `explorations/gap-ledger-probes/reproducers/PreludeStrictEquivalenceCompiled.fss`.

    bin/fortress compile PreludeStrictEquivalenceCompiled.fss ; bin/fortress run PreludeStrictEquivalenceCompiled
    zero  true
    nan  false
    strings  true

Verdict: confirmed, both halves. Reproducer: a probe, since the prelude's text is not repaired (F-326; P-38).

### R-1237, a coercion between instantiations, and the specification's example (compiled)

Program `ProjectFortress/compiler_tests/XXXGenericCoercionBetweenInstancesChecker.fss`, `coerce[\S extends T\](c: C[\S\]) = C[\T\](c.v)` in `object C[\T\](v: T)`:

    bin/fortress compile CoerceInst.fss
        Cyclic type hierarchy: Type C transitively extends/coerces to itself.

The specification's example (`Specification/basic/conversions-coercions.tex:289-292`), `coerce[\S extends Number\](x: Vec[\S\]) where { T widens or coerces S }`:

    bin/fortress compile CoerceVecSpec.fss ; bin/fortress CoerceVecSpec.fss
    .../CoerceVecSpec.fss:5:62:
        Syntax Error

With `where { T coerces S }`, in `object Vec[\T extends Number\]()` with body `Vec[\T\]()`, and also with no `where` clause: 'Cyclic type hierarchy: Type Vec transitively extends/coerces to itself.' Verdict: the claim is confirmed; the inferred half disagrees in part: the example as the specification writes it stops at the parser (new R-1254) before the checker; written with `coerces`, the checker refuses it as inferred. Rewritten. Reproducer: the `XXX` test.

## Defects met on the way, new rows

- R-1254 (parser): `where { T widens or coerces U }` is a 'Syntax Error' on both paths; `WhereConstraint` (`ProjectFortress/src/com/sun/fortress/parser/MayNewlineHeader.rats`) lists `Type widens Type` before `Type widens or coerces Type`. Reproducer `ProjectFortress/parser_tests/XXXWhereWidensOrCoerces.test`.
- R-1255 (parser): `coerce(x: ZZ32) widens = Wd()` is refused on both paths, 'widens cannot modify a method, coerce'. Reproducer `ProjectFortress/parser_tests/XXXWideningCoercionModifier.test`.
- R-1256 (walk): `f(Ob)` runs, printing `1`, for `f[\T\](x: T): ZZ32 where { T extends A }` and `object Ob extends B`; the compiled checker refuses it, 'Could not check call to function f ... [\T extends A\]T->ZZ32 is not applicable to an argument of type Ob.' Reproducer `ProjectFortress/tests/XXXWhereBoundFunctionCallWalk.fss` with its `.test`.

The `XXX` tests, through the harness, before any change (none was made):

    Expected failure: each of the four walk XXX tests reports Saw expected failure (LCG assert FAIL; where-overloads refused at load as same types; property NYI); the where-call test with its .test reports Saw expected failure: loaded and ran
    harness-one.sh $PWD/tmp/h1 ProjectFortress/tests/XXXLinearCongruentialWrapStep.fss ...XXXGenericWhereOverloadsSameParamNameWalk.fss ...XXXPropertyDeclTopLevel.fss ...XXXWhereBoundFunctionCallWalk.fss ...XXXWhereBoundFunctionCallWalk.test ...BooleanOplusNandNorMajorityWalk.fss
     Saw expected failure: loaded and ran, not refused at load
    OK (5 tests)

    Expected failure: each compiled XXX compile test reports Saw expected failure ...
    ONE_JVM=1 junit.sh comp ProjectFortress/compiler_tests XXXConditionalParentExclusionChecker.test XXXConditionalParentExcludesChecker.test XXXGetterBoundOrderChecker.test XXXGenericCoercionBetweenInstancesChecker.test
    OK (4 tests)
    ONE_JVM=1 junit.sh pars ProjectFortress/parser_tests XXXWhereWidensOrCoerces.test XXXWideningCoercionModifier.test
    OK (2 tests)
    FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh one ProjectFortress/one_library_tests XXXArrayLiteralCompiled.test
     OK Saw expected exception
    OK (1 test)

The first `XXX` test shown red, `XXXLinearCongruentialWrapStep` with its expected value set for one run to the wrapped 162344 and then restored: ' Missing expected failure', 'Tests run: 1,  Failures: 1,  Errors: 0'.

## FACTS sentences that the runs make stale

FACTS is not edited here. For the next pass:

- F-253 (R-1247): "The same method declared in an object stops with an internal error, '** bug! Meet(Int, Shape) not a singleton: []' in the skeptic's capture, where a type error is due (R-1247)." Today the message is '** bug! Meet(ZZ32, Shape) not a singleton: []'.
- F-130 (R-700): "One library body, `Random`'s `LinearCongruential`, uses them where wrapping gives wrong numbers for some moduli, by reading, not run (R-700)." Now run: `tests/XXXLinearCongruentialWrapStep.fss`.
- F-182 (R-122): "the other two forms are observed under walk, and on the compiled path by reading, from the shared index builder." The `property` form's top-level case is now observed compiled (`tests/XXXPropertyDeclTopLevel.fss`'s program under `bin/fortress compile`).
- F-409 (R-1244): "Two methods whose descriptors become equal only at an instance of a generic class are not caught (R-1244)." No run shows it: the two programs tried are refused by the checker before the class writer; R-1244 stays `CONTESTED`.

No FACTS or POSITIONS entry cites R-1246, R-1248, R-1113 or R-1115. F-255, F-171, F-411, F-326, P-168, F-368 and F-47 cite rows of this run, and their sentences hold.

## Decisions

1. R-1247's reproducer is a probe under `explorations/`, not a gated test. Alternatives: an `XXX` walk test (green whenever walk fails, so still green once the message is a type error); an `XXX` test with a `load_exception_contains` key (passes only on a clean run, `FileTests.java:473-481`); a plain test pinning 'not a singleton' (asserts the defect). No decision of the curator covers it.
2. R-1113 and R-1245 moved from `CONTESTED` to `NEGATIVE-VERIFIED`: each was contested for want of an observed consequence, which now ran. For R-1113 the reading is that `{ A, B }` and `{ B, A }` name one intersection, so a verdict that follows the order is a defect; which getter's type is right stays open, and the test expects only that the two orders agree. R-1246 moved from `NEGATIVE-VERIFIED` to `CONTESTED`: its gap is not observable while R-50 holds. No decision of the curator covers these.
3. Three defects met on the way got rows (R-1254, R-1255, R-1256) and `XXX` tests, as `tests-writing.md` asks of every measured defect.
4. R-700's test is an `XXX` test though its row's citation is `silent`: the library's own api text (`Library/Random.fsi`, object `LinearCongruential`, "Linear congruential generator") defines the step.

## For FACTS

- Under walk, a call of a generic function runs where its argument breaks the function's own `where` clause; the compiled checker refuses it. Limits: one-parameter function with a trait constraint; dotted calls are R-777. Defect R-1256. Evidence: `tests/XXXWhereBoundFunctionCallWalk.fss` (run). Detail: this note, "Defects met on the way".
- The parser refuses `T widens or coerces U` in a `where` clause and the modifier `widens` on a coercion, on both paths (R-1254, R-1255). Evidence: `parser_tests/XXXWhereWidensOrCoerces.test`, `XXXWideningCoercionModifier.test` (run); the cause of R-1254 inferred from the grammar's order and the error's column, not traced.

## Commands

- `FORTRESS_LIBRARY=one bin/fortress compile P.fss` in a fresh worktree compiles a program to the code generator against the one library without `OneLibraryComponents.test` first; the compile analyses the library itself.
