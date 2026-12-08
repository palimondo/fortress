<!-- Climb batch 38c, rung E (rung-walk-evaluator-where): walk's evaluator and where clauses (R-1163, R-1105, R-1157, R-1248, R-1256, R-1247) and the specification's export rule (P-182); base bec5d583c4d0a4236250dd82b08d029f134efff4, branch wip/rung-walk-evaluator-where. -->
# Rung E: walk's evaluator and where clauses, and the export rule's text

- problem: the batch record's rung E (`explorations/coordinator/CLIMB-BATCH-38.md`, section 4, E) and its six rows, `explorations/fortress-gap-ledger.md:96` (R-1163), `:970` (R-1105), `:280` (R-1157), `:543` (R-1248), `:290` (R-1256), `:542` (R-1247), each measured on the base by the harness run of section 2.
- spec: `Specification/basic/operators/juxtameaning.tex:150-151` (only a subscripting or an exponentiation may not follow an exponentiation); `Specification/basic/expressions/aggregate.tex:117` ("Array Expressions"); `Specification/basic/trait-parameters.tex:351-352` ("Where Clauses": static parameters may have constraints placed on them in a where clause); `Specification/advanced/overloading.tex:531` ("Declarations with Static Parameters"); `Specification-1.0-frozen/basic/types-vals-vars.tex:135-136` ("Relationships between Types"); `Specification/basic/components/source-code.tex:356-370` ("Export Statements").
- precedent: R-1006's removal of the same 2008 refusal from the operator expression (`6fdfb985db`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:954-967`); a variable's array literal at an array type (`LHSEvaluator.topLevelArray`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java:160-168`); walk's check of an object's own where constraint and its words (`BuildEnvironments.java:1041-1043`, `FType.mustExtend`, `types/FType.java:619`); the key's own comparison of bounds (`values/GenericFunctionOrMethod.java:59-65` at the base) and `OverloadedFunction.whereOf` (`values/OverloadedFunction.java:1567-1570`); walk's unification error (`types/FType.java:579-588`); the Appendix I entry "An abstract method of an exported trait" (`Specification/appendices/changes.tex:4782-4871`).
- deviation: R-1256's refusal is located at the function's declaration with the call in its context, since `typeApply` names the declaration as the instance's site (`values/FGenericFunction.java:192-199`); R-1247's message names the bound in walk's words, 'Cannot unify ZZ32 with Shape, the bound of T', not the trait route's verbatim text with Java class names; R-1248 is taken after R-1256 (decision 4); the export sentence says "overloaded with the exported declaration" for the note's "an overloaded exported declaration" and adds the return clause of the sentence before it (fork E1).
- historical: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/FGenericFunction.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/GenericFunctionOrMethod.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/GenericConstructor.java`, `Specification/appendices/changes.tex`, `Specification/basic/components/source-code.tex` (`Coercions.java` is the revival's).

One launch worked this rung. The worktree was seeded by `seed-worktree.sh` (exit 0, no warning that the build was the base's).

## 1. What changed and why

Commits on `wip/rung-walk-evaluator-where`, each pushed:

| commit | row | file and member |
|---|---|---|
| `b1d4abb81e` | R-1163 | `interpreter/evaluator/Evaluator.java`, `forMathPrimary(MathPrimary, boolean)` (`:1235-1262`): the refusal 'an exponentiation should not be immediately followed by a postfix operator' (base `:1255-1259`) goes; the loop's refusal of a subscripting or an exponentiation after an exponentiation (`:1248-1251`) stays; the comment above it says the rule as it now holds. |
| `db390ed9e8` | R-1105 | `interpreter/evaluator/values/Coercions.java`, `coerceTuple` (`:320-339`) and a new `arrayAt` (`:340-353`): a tuple element that is an array literal, at an element type that is the library's array of its rank, is built at that type by `LHSEvaluator.libraryArray`; where it is not, or an element does not fit, the element converts by coercion as before, or the tuple does not convert, and the binding's own check refuses it. |
| `22412b08b1` | R-1256 | `interpreter/evaluator/values/FGenericFunction.java`, the instance factory `Factory.make` (`:108-115`) calls a new `checkWhere` (`:119-152`): at an instance whose static arguments are not symbolic, each constraint `T extends S` of the function's own where clause on one of its type parameters must hold, else 'Ob must subtype A'; a where clause that introduces variables of its own is not checked. A call of an overload set catches the refusal as any instantiation failure and skips the declaration (`OverloadedFunction.java:2691-2695`), so the other declaration runs. |
| `be824e3ded` | R-1248 | `interpreter/evaluator/values/GenericFunctionOrMethod.java`, `GenericComparer.compare` (`:73`) ends with a new `compareWhere` (`:82-94`), over the `T extends S` constraints that the symbolic instance reads (`SingleFcn.createSymbolicInstantiation`), by `extendsOf` and `whereOf` (`:96-115`); `FGenericFunction.getSymbolic` (`:49-51`) and `GenericConstructor.getSymbolic` (`:172-181`) lose the team's TODO, and the constructor reads its object's where clause where its symbolic instance is made, through a new `GenericConstructor.getWhere` (`:196-198`). |
| `08a1c4ead0` | R-1247 | `interpreter/evaluator/EvaluatorBase.java`, `BoundingIntervals.joinPut` (`:144-150`): a type joined into a type parameter's interval that shares no subtype with its upper end is a unification error, 'Cannot unify ZZ32 with Shape, the bound of T', where the lattice's meet stopped with '** bug! Meet(ZZ32, Shape) not a singleton: []' (`types/TypeLatticeOps.java:42`). |
| `f2fbdbd575` | P-182 | `Specification/basic/components/source-code.tex:362-378` (the sentence and its box), `Specification/appendices/changes.tex:4873-4960` (the entry), `explorations/compile-ladder/rung-walk-evaluator-where/decision-record.md`. |

R-1157 is not fixed (section 4): its rename was taken back before any commit, and `tests/XXXOprParamMethodWalk.fss` stays as it was.

Why each: R-1163, the team's 2008 refusal (`d115a03b46`) that its later word overrules (`juxtameaning.tex:150-151`), so by P-26 it goes, as R-1006's did; the compiled path runs `V[1]^2!` (R-1163's notes). R-1105, an array literal at an array type is that array (`aggregate.tex`, "Array Expressions"), as walk already builds it for a whole value at an array type. R-1256, P-151: a where condition on a function's own static parameters bounds them, checked at the call; the compiled checker refuses the call (step 10 below). R-1248, the key must tell apart what the symbolic instance reads, and P-45 lets overloads differ in their static parameters' bounds. R-1247, an argument outside a written bound is a type error by "Relationships between Types"; walk's trait route already gives it.

## 2. The failing runs and the passing runs

All six tests were run on the base's code in one harness call, before the first build of any edit (the tree was `bec5d583c4` with only the test renames and the two new test files). The call echoed:

```
Expected failure: PostfixAfterSubscriptPower red, walk refuses a[1]^2! with 'Syntax Error: an exponentiation should not be immediately followed by a postfix operator.'
Expected failure: TypedTupleArrayLiteralWalk red, at load 'Type mismatch binding ((1,2),3)' for t: (ZZ32[2], ZZ32) = ([1 2], 3)
Expected failure: OprParamMethodWalk red, a NullPointerException at FTypeGeneric.java:101 ('tt' is null) for Opv[\+\](3) + Opv[\+\](4)
Expected failure: GenericWhereOverloadsSameParamNameWalk red, refused at load, 'fails because their parameter lists have the same types'
Expected failure: WhereBoundFunctionCallWalk red, the program loads and runs clean (f(Ob) gives 1), so its load_exception_contains key is unmet
Expected failure: GenericMethodBoundObjectRefusedWalk red, refused at load with the InterpreterBug '** bug! Meet(ZZ32, Shape) not a singleton: []', which does not contain 'Cannot unify'
```

Command, from the worktree's root, at 05:18:16 to 05:18:28 UTC: `explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-walk-evaluator-where/h1 ProjectFortress/tests/PostfixAfterSubscriptPower.fss ProjectFortress/tests/TypedTupleArrayLiteralWalk.fss ProjectFortress/tests/OprParamMethodWalk.fss ProjectFortress/tests/GenericWhereOverloadsSameParamNameWalk.fss ProjectFortress/tests/WhereBoundFunctionCallWalk.fss ProjectFortress/tests/WhereBoundFunctionCallWalk.test ProjectFortress/tests/GenericMethodBoundObjectRefusedWalk.fss ProjectFortress/tests/GenericMethodBoundObjectRefusedWalk.test`. Each failed as expected:

```
# harness-one 2026-12-08T05:18:16Z; tree bec5d583c4; nproc=4; load 1.14 1.12 0.71; ... FORTRESS_THREADS=4; cache empty
Caused by: java.lang.NullPointerException: Cannot invoke "com.sun.fortress.interpreter.evaluator.types.FTraitOrObjectOrGeneric.finishFunctionalMethods()" because "tt" is null
Overloading of f[\T\](x:T):FortressLibrary.ZZ32 ...:10:1-45 and f[\T\](x:T):FortressLibrary.ZZ32 ...:9:1-44 fails because their parameter lists have the same types
 Refused at load, but did not satisfy load_exception_contains; expected
Cannot unify ... ** bug! Meet(ZZ32, Shape) not a singleton: []
Type mismatch binding ((1,2),3): ((ZZ32,ZZ32),ZZ32) (type ((ZZ32,ZZ32),ZZ32)) to t (type (Array1[\ZZ32,0,2\],ZZ32))
 Missing expected refusal at load
Syntax Error: an exponentiation should not be immediately followed by a postfix operator.
FAILURES!!!
Tests run: 6,  Failures: 6,  Errors: 0
```

Passing, each after its row's build, with the same script on the named files: R-1163, `PostfixAfterSubscriptPower.fss PostfixAfterExponentiation.fss SubscriptThenSuperscriptWalk.fss`, 'OK (3 tests)'; R-1105, `TypedTupleArrayLiteralWalk.fss`, 'OK (1 test)'; R-1256, `WhereBoundFunctionCallWalk` with its `.test` and nine neighbours that hold a where clause, 'OK (10 tests)', its line ' OK Saw expected refusal at load'; R-1248, `GenericWhereOverloadsSameParamNameWalk.fss` with the neighbours and the shared-instance tests `GenericOverloadBoundsApart`, `GenericPairExcludesTogetherWalk`, 'OK (10 tests)'; R-1247, `GenericMethodBoundObjectRefusedWalk` with its `.test`, 'OK (1 test)'.

The last run after the last change of code (`08a1c4ead0`) is walk's whole suite (section 6), whose log holds each test:

```
$ ant testSystem      (tree at 08a1c4ead0)
    [junit]  interpret ProjectFortress/tests/GenericMethodBoundObjectRefusedWalk  OK Saw expected refusal at load
    [junit]  interpret ProjectFortress/tests/GenericWhereOverloadsSameParamNameWalk  OK (time = 917ms)
    [junit]  interpret ProjectFortress/tests/PostfixAfterSubscriptPower  OK (time = 967ms)
    [junit]  interpret ProjectFortress/tests/TypedTupleArrayLiteralWalk  OK (time = 759ms)
    [junit]  interpret ProjectFortress/tests/WhereBoundFunctionCallWalk  OK Saw expected refusal at load
```

The promotions: `XXXPostfixAfterSubscriptPower.fss` to `PostfixAfterSubscriptPower.fss`; `XXXTypedTupleArrayLiteralWalk.fss` to `TypedTupleArrayLiteralWalk.fss`; `XXXGenericWhereOverloadsSameParamNameWalk.fss` to `GenericWhereOverloadsSameParamNameWalk.fss`; `XXXWhereBoundFunctionCallWalk.fss` and `.test` to `WhereBoundFunctionCallWalk.fss` and `.test`. New: `GenericMethodBoundObjectRefusedWalk.fss` and `.test`. No new `XXX` test.

The lines of tests that changed, beside each `component` line's prefix:
- `WhereBoundFunctionCallWalk.fss`: `run(): () = println(f(Ob))` became `r: ZZ32 = f(Ob)` and `run(): () = println(r)`, so that the refusal comes at load; the `.test` key, `load_exception_contains=Ob must subtype A`, is the message walk gives after the fix and stands unchanged. It checks that the call is refused.
- `GenericWhereOverloadsSameParamNameWalk.fss`: `object Oa extends A end` and `object Ob extends B end` added; `run(): () = println("loaded")` became a `do` block with `assert(f(Oa), 1, ...)` and `assert(f(Ob), 2, ...)`; its comment line adds "and a call runs the one whose clause its argument meets". It checks that the pair loads and each call runs the declaration its clause admits.
- The other two promotions change only the `component` line.
- `PostfixAfterExponentiation.fss` is unchanged (section 3).

## 3. R-1163's second case: a postfix operator after a postfix application

The form cannot be written with two postfix operator tokens. The parser takes a postfix operator only before whitespace and a primary, a prefix operator or a left encloser, or at the end (`TightInfixPostfix`, `ProjectFortress/src/com/sun/fortress/parser/Expression.rats:315-353`), and `x!!` lexes as the operator `!!`. Probes on the base, each with `!`, `†` and a word operator `MYOPR` declared postfix over `ZZ32`:

```
$ timeout -k 5 120 bin/fortress PostPost2.fss     (one per spelling, tmp/rung-walk-evaluator-where/probes/)
== n!MYOPR      ...PostPost2.fss:10:20:  Syntax Error
== n†!          ...PostPost2.fss:10:16:  Syntax Error
== n MYOPR!     ...PostPost2.fss:10:20:  Syntax Error
== nMYOPR!      ...PostPost2.fss:10:13-17:  Variable nMYOPR is not defined.
```

and `n!†` alone, `PostPost.fss:9:16: Syntax Error`. The one form that writes a postfix operator after an unparenthesised postfix application is a superscript operator then a postfix one, `n^T!` (`^T` is a postfix operator, `OprUtil.isPostfix`, `nodes_util/OprUtil.java:32-36`), and `tests/PostfixAfterExponentiation.fss` already asserts it, `n^T!` is 1103. So no case is added.

## 4. R-1157 is not small

The trace, on this tree (the path is unchanged from the base):

```
$ timeout -k 5 120 bin/fortress OprOne.fss      (a = Opv[\+\](3) alone, tmp/rung-walk-evaluator-where/probes/)
com.sun.fortress.exceptions.ProgramError: toplevel:
Missing value: + in environment:
.../OprOne.fss:1:1-13:2
$ timeout -k 5 120 bin/fortress -debug stacktrace OprOne.fss
	at com.sun.fortress.interpreter.evaluator.BaseEnv.getRootValue(BaseEnv.java:456)
	at com.sun.fortress.interpreter.evaluator.types.FTraitOrObjectOrGeneric.finishFunctionalMethods(FTraitOrObjectOrGeneric.java:161)
	at com.sun.fortress.interpreter.evaluator.types.FTypeGeneric.flushPendingTraitFMs(FTypeGeneric.java:101)
	at com.sun.fortress.interpreter.evaluator.values.GenericConstructor$Factory.make(GenericConstructor.java:58)
```

The generic `Opv` registers its functional method at load under the declared name, `ODOT` (`FTraitOrObjectOrGeneric.initializeFunctionalMethods`, `types/FTraitOrObjectOrGeneric.java:73-104`). Its instance at `+` is built from the declaration with `ODOT` read as `+` (`FTypeGeneric.Factory.make` and `FTypeGeneric.make`, `types/FTypeGeneric.java:156-196`, `:199-`), and the pending flush looks `+` up in the component's top level (`:161`), which holds no `+` of the object: the library's `+` is not a root value there. The flush nulls each entry before it finishes it (`types/FTypeGeneric.java:98-101`), so the throw leaves the null in the list, and the second instance of the test, `Opv[\+\](4)`, whose constructor is not memoized after the throw, meets it: the `NullPointerException` of the row. A cure in the pending flush alone (skip a null, clear on a throw) only turns the NPE into 'Missing value: +'. The cure is to put an instance's renamed operator method into the overload set of the name it now bears, at run time, beside the library's `+` that the component imports, so that a call of `+` reaches it: walk's functional methods are otherwise registered at load under their declared names. So the cure is not in the instantiation's pending functional methods, and by the brief and fork X3 the row stays open with its whole new line (record.md). `tests/XXXOprParamMethodWalk.fss` stays, and so does its entry of the gate's step 7 list, `explorations/compile-ladder/gate/suite-compiled.tsv:225` (the brief's `:224`): no promoted program exists to run through the step 7 runner, so that run was not made.

## 5. Where the fix belongs, and the precedent search

The map (`explorations/coordinator/map/modules-and-phases.md`) puts walk's evaluation of a math primary in `Evaluator`, its bindings' conversion in `Coercions` (the revival's), and its generic instantiation in `values/` and `EvaluatorBase`; an edit under `interpreter/` changes walk only (skill, interpreter.md). Each fix is in the member that the brief names except R-1247's, whose site is `EvaluatorBase`'s bounding map, named by the brief's file list as "the instantiation at a call".

Precedents and their sites: R-1006's removal (`6fdfb985db`) took the helper `isExponentiation` and one branch of `forOpExpr`; the one other site of the 2008 rule in `Evaluator.java` was `forMathPrimary`'s, now gone (`git grep -n "immediately followed by a postfix" ProjectFortress/src` prints nothing). The array literal at an array type has three sites: `LazilyEvaluatedCell.getValueNull` (`env/LazilyEvaluatedCell.java:71-74`), `BuildEnvironments` for a mutable top-level variable (`evaluator/BuildEnvironments.java:792-795`), and now `Coercions.coerceTuple`, which both reach through `Coercions.coerce` for a tuple. Walk's where-clause check of a type is one site (`BuildEnvironments.processWhereClauses`, `:978-1050`, its check at `:1043`); `FGenericFunction.Factory.make` is the one instance factory of a generic function, and `GenericFunctionalMethod` inherits it with a where clause of none (`values/GenericFunctionalMethod.java:114-117`). The key has one comparer, shared by the function's and the constructor's symbolic instances; the private `OverloadedFunction.whereOf` reads the declaration's clause for the load check and is not a competing declaration.

## 6. Walk's suite

`ant testSystem` once, on the final code, `08a1c4ead0` (the specification's commit `f2fbdbd575` changes no code):

```
$ ant testSystem
    [junit] Tests run: 230, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 244.396 sec
    [junit] Tests run: 235, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 245.263 sec
    [junit] Tests run: 238, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 250.766 sec
    [junit] Tests run: 243, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 267.026 sec
BUILD SUCCESSFUL
```

946 tests, against the last gate's 945 (`explorations/compile-ladder/climb-batch-38b/gate/summary.txt:63-66`): the one new test file. No test failed, so no program of the suite changed its verdict.

## 7. The stages and the compiled suite

None, as the section says (STAGE_BLIND). Every path the rung changes: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java`, `.../evaluator/EvaluatorBase.java`, `.../evaluator/values/Coercions.java`, `.../evaluator/values/FGenericFunction.java`, `.../evaluator/values/GenericConstructor.java`, `.../evaluator/values/GenericFunctionOrMethod.java`, `ProjectFortress/tests/` (seven files), `Specification/appendices/changes.tex`, `Specification/basic/components/source-code.tex`, `explorations/compile-ladder/rung-walk-evaluator-where/` (`git diff --name-only bec5d583c4..HEAD`). All lie under `interpreter/evaluator/`, `ProjectFortress/tests/`, `Specification/` or `explorations/`, so neither stage can move, and the change is not on the compiled path: no program of the compiled suite was run.

Step 10's check of the plain tests against the compiled checker, `FORTRESS_LIBRARY=one bin/fortress typecheck` with a private caches folder, once each with this build:

```
=== GenericWhereOverloadsSameParamNameWalk
.../GenericWhereOverloadsSameParamNameWalk.fss:10:1-45:
.../GenericWhereOverloadsSameParamNameWalk.fss:9:1-44:
    There are multiple declarations of f with the same parameter type: T
=== WhereBoundFunctionCallWalk
.../WhereBoundFunctionCallWalk.fss:9:11-13:
    Could not check call to function f
    - [\T extends A\]T->ZZ32 is not applicable to an argument of type Ob.
=== GenericMethodBoundObjectRefusedWalk
.../GenericMethodBoundObjectRefusedWalk.fss:11:16-30:
    Could not check method invocation Holder.pick
    - [\T extends Shape\]T->ZZ32 is not applicable to an argument of type ZZ32.
=== TypedTupleArrayLiteralWalk           (no error)
=== PostfixAfterSubscriptPower           (no error)
```

The two refusals agree with the tests. The checker's refusal of the where pair is R-871's ("The `h` pair, `A excludes { B }`, is refused with `where`, 'There are multiple declarations of h …'"): by P-151 a where condition on a function's own static parameters bounds them, and by P-45 overloads may differ in their bounds, so the declared domains are `A` and `B`, which exclude, and the pair is valid (`advanced/overloading.tex`, "Declarations with Static Parameters"). The test pins the specification's answer; R-871's notes said walk refused the pair too, and its whole new line is in record.md.

## 8. What the specification settles

- R-1163: `juxtameaning.tex:150-151` refuses only a subscripting or an exponentiation after an exponentiation; P-26 takes that later word over the team's 2008 rule (`d115a03b46`).
- R-1105: an array literal at an array type is that array (`aggregate.tex`, "Array Expressions"); a tuple's element type is a place that fixes the type, as the variable's is.
- R-1256 and R-1248: `trait-parameters.tex:351-352` and P-151; P-45 for the pair.
- R-1247: the verdict, a refusal, was right; the specification does not say how a run reports it (R-471's notes); the brief's fork E1 gives the trait's type error.
- The export rule: P-182 and fork E1; section 9.

## 9. The export section's passage, before and after, and its entry

Before (`Specification/basic/components/source-code.tex:356-370` at the base, the Working Draft's `:355-370`): the union sentence, "A top-level function declaration is satisfied by a set of top-level function and functional method declarations the union of whose parameter types is the parameter type of the exported declaration, and each of whose return types is a subtype of the return type of the exported declaration.", then Victor Luchangco's note: "Victor: it may also be satisfied by a declaration or set of declarations whose parameter type is a supertype of the exported declaration's parameter type provided that there is an overloaded exported declaration whose parameter type is a supertype of the satisfying declarations. (This comment also applied to the method declarations below. We need a term for this concept.)"

After (`source-code.tex:356-388`): the union sentence; then "It is also satisfied by a declaration, or a set of such declarations, whose parameter type is a supertype of the parameter type of the exported declaration, and each of whose return types is a subtype of the return type of the exported declaration, provided that the \apiN\ declares a function of the same name, overloaded with the exported declaration, whose parameter type is a supertype of the parameter types of the satisfying declarations."; then the box `\revision{revival-export-cover}{...}`; then the note, as written. The method sentence (`:430-435`) stands.

The entry, `Specification/appendices/changes.tex:4873-4960`, "A wider declaration that satisfies an exported function" (`\seclabel{revival-export-cover}`): affected section, the change, the rationale (the curator's decision of 7 December 2026, P-182; Sukyoung Ryu's `f765207b0` of 2009 and Guy Steele's `06b72ca72` of 22 February 2012; what a reversal would need), the effect, the original text of `Specification-1.0-frozen/basic/components/source-code.tex:355-370`, and route C. The departures that its effect names, each as its row stands on the base: R-1266 (the cover takes a covering declaration of wider return type), R-1098 (the compiled call of a covered declaration dies, `NoSuchMethodError`), R-769 (a set whose parameter types unite to the exported one's is refused), R-834 (a strict subtype return type is refused; contested), R-841 (walk compares no component with its apis). Rung D's steps 2 and 3 repair R-1098 and R-1266 in this run; the two sentences of the effect on them (`changes.tex:4921-4928`) are then false, for the gather.

The specification builds once (`cd Specification/fortress && ./ant genSource && ./ant tex`): both 'BUILD SUCCESSFUL', and the count of reference, label and undefined-control-sequence warnings in `fortress.log` is 0; the box renders as "REVISED BY THE 2026 REVIVAL / SEE Section I.1.47". The front matter's paragraph on the revision (`Specification/fortress/preamble.tex:58-70`) stays true: it speaks of revisions in general.

## 10. Programs run old against new

The base's output from a run on the base's code before the first build, or the row's or brief's cited output; the new from this tree after the row's build.

| program (`tmp/rung-walk-evaluator-where/probes/`) | base | after |
|---|---|---|
| `WhereRenamed.fss`: `f[\T\] where { T extends A } = 1` beside `f[\U\] where { U extends B } = 2`, `f(Oa)`, `f(Ob)` | `1`, `1` (run before the first build) | `1`, `2` |
| `BoundCall.fss`: `g[\T extends A\](x: T)` at `Ob` | '** bug! Meet(Ob, A) not a singleton: []' (run before the first build) | 'Unification error: Cannot unify Ob with A, the bound of T' |
| `GenericMethodBoundObjectWalk.fss` (R-1247's probe) | '** bug! Meet(ZZ32, Shape) not a singleton: []' (the row) | 'Unification error: Cannot unify ZZ32 with Shape, the bound of T' |
| `GenericMethodBoundTraitWalk.fss` | 'Cannot unify ZZ32 ... with Shape' (the row) | 'Unification error: ...:7:19-22: Cannot unify ZZ32(class ...FTypeObject)', unchanged |
| `TupleObjectBound.fss`, `R471.fss`: R-471's `k((1, 2))`, `k(())`, `k(fn ...)`, `ident((1, "a"))`, `ident("a")` | 'Meet(...) not a singleton' (R-471's row) | 'Unification error: Cannot unify (ZZ32,ZZ32) with Object, the bound of T'; '() with Object'; 'ZZ32->ZZ32 with Object'; '(ZZ32,String) with Index, the bound of I'; 'String with Index, the bound of I' |
| `WhereExplicit.fss`: `f[\Oa\](Oa)`, `f[\Ob\](Ob)` | not run on the base | `1`, then 'Ob must subtype A' |
| `TupArr.fss`: `t: (ZZ32[2], ZZ32) = ([1 "a"], 3)` and `([1 2 3], 3)` | not run on the base | 'Type mismatch binding ((1,a),3) ...' and 'Type mismatch binding (__DefaultVector[\ZZ32,3\],3) ...', refused at load |

So the R-1247 cure is R-471's: every case of R-471 now gives walk's type error. R-471 is not this rung's row (fork X3), no test of this rung pinned its own cases (the skeptic added `tests/GenericBoundObjectTupleRefusedWalk.fss` for its first), and it is a question for the curator (forCurator).

## 11. Sentences of the specification and the record that the change makes false

- `grep -rn '~1163\|~1105\|~1157\|~1248\|~1256\|~1247' Specification --include=*.tex` prints one line, `Specification/appendices/changes.tex:6599` at the base (`:6687` after the entry's insert): "and the interpreter stops on an object whose \KWD{opr} static parameter names an operator method of that object (row~1157)". R-1157 is not fixed, so the clause stays true and is not edited.
- The export passage, before and after, in section 9.
- The effect's sentences on R-1098 and R-1266 in the new entry, once rung D lands (section 9).
- No other sentence of `Specification/` says what walk does with the six rows (grep of the interpreter sentences on where clauses, bounds, postfix and tuples in `Specification/`, read).
- FACTS: F-363's "after the exponentiation of a subscripted element, `a[1]^2!`, walk refuses it, though it compiles (R-1163)"; F-369's "Under walk an array literal inside a right side that is not a tuple expression, bound at an array type, is not built (R-1105)"; F-253's "The same method declared in an object stops with an internal error, '** bug! Meet(ZZ32, Shape) not a singleton: []', where a type error is due, observed in a probe (R-1247)"; F-265's "So no library declaration meets walk's internal error at an argument outside such a bound, a tuple, `()` or an arrow (R-471)", which no longer has an internal error to meet. F-39's sentence on R-1157 stays true. record.md gives the words that make each true.
- R-871's notes, "as walk refuses it" (record.md gives its whole new line).

## 12. Points to report reached

- Each row's fix as made, by file and member: section 1.
- Each test failing on the base and passing after, and each promotion: section 2.
- R-1157 not small, with its whole new line: section 4 and record.md.
- Each line of a test that changed: section 2.
- Walk's suite on the final code: no test failed (section 6).
- The sentences of the specification made false: section 11; the export passage and its entry, before and after, and each departure the entry names: section 9.
- Open rows that cite an edited file, beyond the section's, and why each stays (section 13).
- The files edited, for STAGE_BLIND: section 7; no file beyond the section's list is edited; `EvaluatorBase.java`, named in the list as "the instantiation at a call", holds R-1247's fix.

## 13. Open rows that cite an edited file, and why each stays (P-180; fork X3)

From `python3 explorations/coordinator/tools/ledger.py find --cites FILE --open --all`:

- `Evaluator.java`: R-29 (multifix), R-49 (an untyped array literal), R-50 (array comprehensions), R-144 (a call followed by a postfix, a design limit), R-480 (checker), R-746 (deliberate), R-919 (`asif`), R-952 (`tryatomic`), R-1040, R-1041, R-1042 (`exit` and `label`), R-1085 (spread arguments), R-1164 (typecase `_`): each a construct other than the math primary's postfix that R-1163's fix touches, outside the section.
- `Coercions.java`: R-395 (tuple parameters and fields not converted), R-1211 (tuples of mixed widths not promoted): conversion and promotion of tuple elements by coercion, not array literals.
- `GenericConstructor.java`: R-1157, not small (section 4).
- `EvaluatorBase.java`: R-384, R-511, R-589, R-591, R-592, R-612, R-1018, R-1021, R-1249: inference and promotion rules that the bounding map's new refusal does not change (each asks a different instance or applicability); R-1291 (a generic override's bound in a trait's member environment), given by PLAN to the walk rung with R-1268, R-1269, R-1270, R-1271, R-1272 and R-1289 (phase 4, "Beside the steps", walk); R-471, whose cases the R-1247 cure now answers with a type error (section 10), left to the curator since X3 fixes no row beyond the section's.
- `source-code.tex`: R-770 (CONTESTED, review-queue item 636) asks of note 2 (`:443` at the base), which the revision does not touch; R-1146, R-1147, R-1267 and R-1287 cite "Import Statements", which it does not touch; R-769, R-834, R-841, R-1098 and R-1266 are the departures its entry names; R-1141 and R-1143 are rung D's dispatch; R-30, R-132, R-173, R-215, R-237, R-320, R-343, R-354, R-357, R-465, R-813, R-814, R-835, R-844, R-1263, R-1264 and R-1296 are other parts of the chapter or other checks, outside the section.
- `changes.tex`: R-405, R-537, R-538, R-713, R-893, R-1212 and R-1241 cite other entries of Appendix I; the rung adds one entry and edits none of theirs.
- `FGenericFunction.java`, `GenericFunctionOrMethod.java`: only R-1248, fixed.

## 14. Decisions

1. R-1163: the refusal taken out of `forMathPrimary`, as the brief and fork E1 give. Ways not taken: keep it and refuse `a[1]^2!` as the 2008 rule did (P-26 overrules it); move the check to the parser (no grammar change is asked, and the parser already parses the form).
2. R-1105: the literal built in `coerceTuple` through `LHSEvaluator.libraryArray`, with the literal's own location. Ways not taken: in `LazilyEvaluatedCell` for a tuple whole (would miss the mutable top-level variable and an assignment, which reach `Coercions.coerce`); `topLevelArray`, which reports an element that the array refuses as an error of its own, where a tuple element that does not fit should leave the tuple unconverted for the binding's own message ('Type mismatch binding', as measured in `TupArr.fss`).
3. R-1256: the check at the instance factory, `FGenericFunction.Factory.make`, in the words walk gives an object's own constraint, 'Ob must subtype A' (which the promoted test's key already named). Ways not taken: at the call in `EvaluatorBase.inferAndInstantiateGenericFunction` (misses a written static argument, `f[\Ob\](Ob)`, which now is refused too, `WhereExplicit.fss`); as a bound installed in the inference's interval map (it would answer R-1247's message, 'Cannot unify', and change the instance that inference picks within the bound); a check of a where clause that introduces variables of its own (no built form needs it, P-151).
4. R-1256 before R-1248 (fork X3's order otherwise kept). R-1248's test as the section gives it asserts that a call on a B runs the declaration whose clause a B meets; on the base, with the parameter renamed, walk runs `f(Ob)` by the first declaration (`WhereRenamed.fss`: `1`, `1`), so the test passes only once a call checks the clause. Ways not taken: the section's order, with R-1248's commit red until R-1256's; the test with the A call alone, narrower than the section.
5. R-1248: the key compares the `T extends S` constraints that the symbolic instance reads, structurally, by name and supers; the constructor's symbolic instance reads its object's where clause, as the brief asks. Ways not taken: the clause compared whole, by its printed form (the interpreter would depend on `tools.FortressAstToConcrete`, and a constraint the instance does not read, such as a numeral coercion's `v < 256`, would split instances for nothing); a new public method on the interface `GenericFunctionOrMethod` (four implementers to change, `FGenericFunction.getWhere` made public); leaving the constructor's instance without its clause (the key and the instance would then disagree for a generic object with a where clause).
6. R-1247: the refusal in `EvaluatorBase.BoundingIntervals.joinPut`, the call's bounding map, before the lattice's meet. Ways not taken: `TypeLatticeOps.meet` answering the empty type for an empty meet (it would also make two bounds with no declared common subtype, as `T extends { A, B }`, an empty interval, and refuse a valid call, R-591's case); a check of each lone-parameter argument against its bound before unification (misses an argument whose type mentions the parameter inside, as `List[\T\]`); the trait route's text verbatim, which prints Java class names.
7. R-1157 reported not small (section 4), as the brief and fork X3 give.
8. R-1163's second case not added: it cannot be written (section 3).
9. The export revision: the sentence for top-level functions only, the note kept as written, the method sentence unchanged, its return clause the sentence before it's, as fork E1 gives; "overloaded with the exported declaration" for the note's "overloaded exported declaration". Way not taken: the rule stated for method declarations too (fork E1), whose departures no row holds.
10. The six tests' failing runs taken in one harness call before the first build (each row's test still came before its fix). Way not taken: one call per row, each but the first on the old code by hand (the brief asks the failing run through the harness).

## 15. Defects and their homes

- R-1163, R-1105, R-1256, R-1248, R-1247: home 1, each an assertion of the plain gated test named in section 2.
- R-1157: home 2 kept, `tests/XXXOprParamMethodWalk.fss`, its row's whole new line in record.md.
- The cases of R-471 (a tuple, `()` or an arrow under `Object`, a value outside `Index`) and a top-level generic function's argument outside its trait bound (`BoundCall.fss`, the form of R-471's `ident("a")`): the R-1247 change repairs them; no test of this rung asserted them (R-471 is not the section's; the skeptic added `tests/GenericBoundObjectTupleRefusedWalk.fss` for the tuple under `Object`); forCurator.
- The compiled checker's refusal of the where pair: R-871's, home 3 already (its row), its notes rewritten.
- No new defect.

## 16. Commands worked out

- The postfix probes and the `-debug stacktrace` trace of section 4, run from `tmp/rung-walk-evaluator-where/probes/` with `$FORTRESS_HOME/bin/fortress`.
- `FORTRESS_LIBRARY=one FORTRESS_CACHES=<tree>/tmp/rung-walk-evaluator-where/tc-caches bin/fortress typecheck P.fss` for step 10, from a folder under `tmp/` that holds copies of the tests, run detached with a log.

## 17. Rules for the skills

- A walk test whose program writes a refusal at a call inside `run()` is not a refusal at load; the call goes in a top-level variable's initializer (the brief's instruction for R-1256; `tests-writing.md`, "Where a test goes").
- After a stack trace of walk shows a `NullPointerException` in `FTypeGeneric.flushPendingTraitFMs`, run the program with a single instantiation: the flush leaves a null after an earlier instantiation's throw, which hides the first error (section 4).
