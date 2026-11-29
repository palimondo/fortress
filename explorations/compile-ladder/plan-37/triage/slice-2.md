<!-- The open rows of the gap ledger's section 2, "Types: generics, static parameters, inference and coercion", sorted by the size of their fix, for the batch that clears the small defects, 2026-11-29, by the brief `explorations/compile-ladder/plan-37/triage/brief.md`. -->

# Section 2 of the gap ledger, sorted by the size of the fix

The section holds 84 open rows (`ledger.py section "2. Types: generics, static parameters, inference and coercion"`, statuses `NEGATIVE-VERIFIED`, `NEGATIVE-BOUNDED`, `CONTESTED`), read at `f9d6b40514`. Counts: small 5, medium 47, large 16, decision 11, goes 5, stale 0.

Runs made for this table, under walk or compiled on the main tree's build at `f9d6b40514`, programs in the gitignored `tmp/triage2/` (each cited row's reproducer):

- row 27, `dim Length` (the row's probe `q3_bare_dim.fss`, from `e879b6a44^`): 'null is not a valid unit name.'; `dim Length default meter` with `unit meter: Length` prints its line, so the program loads once the clause is optional.
- row 18, `p2_alias_minimal.fss`: '** bug! Not yet implemented: TypeAlias'.
- row 23, `f[\nat n\](a: RR64[n])` on `array[\RR64\](3).fill(1.5)`: 'Cannot unify __DefaultVector[\RR64,3\] ... with ArrayType'.
- row 471, `k((1, 2))` for `k[\T extends Object\]`: '** bug! Meet((ZZ32,ZZ32), Object) not a singleton: []'.
- row 1077: prints `bound`, then '** bug! Couldn't figure out Matrix [\RR64\]^(3) <: Object'.
- row 761, `tests/XXXBoolStaticArgMethod.fss`: 'subtypeCompareTo(class ...BoolArg class ...BoolArg) is not implemented!'; the same two calls as top-level functions print 7 and 8.
- row 1019, `tests/XXXGenericFunctionTopLevelVariableWalk.fss`: prints `done` (its `.test` wants a load exception: still red as a plain test, so the `XXX` test still holds the defect).
- rows 1020, 387, 755, 843: their `XXX` walk tests stop as their rows say ('Missing type T', 'Cannot find definition for method big given receiver NarrowOf', 'Missing type E', 'Cannot unify (ZZ32,String)->String').
- rows 366 and 396, compiled: `XXXOprParamRungS` prints `REACHED`, then 'NoSuchMethodError: ... XXXOprParamRungS$Op?+?$RTTIc.factory()'; `XXXTupleLocalVarCompiledRungC` dies 'ClassFormatError: Illegal class name "LXXXTupleLocalVarCompiledRungC$Wide;"'.

No row was found stale: every reproducer run above still shows its defect, and the code that each `small` row names is still there.

## The table

Paths: W walk, C the compiled path, B both.

| # | subject | paths | class | fix, and its `XXX` test | checked in the code (small) | row's text |
|---|---|---|---|---|---|---|
| 18 | `type` alias stops the component | B | large | index builder refuses `TypeAlias`; the checker's expansion unreachable, walk has none: both paths' alias support | | right |
| 23 | `T[n]` parameter refuses a run-time array under walk | W | medium | `FType.unify` of an `ArrayType` against a library array instance (`interpreter/evaluator/types/FType.java`); no `XXX` test | | right (reproduced) |
| 24 | `T^n` parameter takes no library array under walk | W (C refuses `T^n`) | medium | read `T^n` as the library's `Vector`/`Array1` in `EvalType.java:594-601`; no test | | right |
| 25 | `nat` static argument cannot be a run-time value; `reflect` escape | B | large | design limit of static sizes; compiled half is row 307 | | right |
| 26 | dimensions and units not built | B | large | the feature is unbuilt (spec marks it so) | | right |
| 27 | `dim X` without `default` refused at parse, 'null is not a valid unit name.' | B (parser) | small | in the `dim` rule, take an absent `a3` as no default unit: `Option.none` for `null`, log only a non-`Id` | `ProjectFortress/src/com/sun/fortress/parser/OtherDecl.rats:74-80` today: `if ( a3 instanceof Id ) ... else { log(span, a3 + " is not a valid unit name."); unitId = NodeFactory.bogusId(span); }`, then `Option.<Id>wrap(unitId)`. No test asserts the message (grep of the test folders); `tests/dimensionUnitDecl.fss` writes `dim` with clauses only. New test: a walk test with `dim Length` that prints. Parser edit: rebuild. | lines 75-83 now 74-80 |
| 83 | `nat` generic mis-unifies through an api | W | decision | CONTESTED: no reproducer; whether to retire it is the curator's | | right |
| 96 | comprehension over two `nat` instances of one object fails in `CovariantCollection` | W | large | needs a join of two instantiations (the specification's union) that walk lacks | | right |
| 307 | checker refuses to infer `bool`/`dim`/`unit` parameters; run-time sizes do not run compiled | C | large | `makeInferenceArg` for `bool`, plus class-loader and verification work; `XXXNatBoolChecker`, `XXXNatOpenRun` | | right |
| 366 | object with `opr` static parameter only: compiled `NoSuchMethodError` on `factory()` | C | small | in `MethodInstantiater.rttiReference`, when no parameter is left after the `opr` ones are removed, `GETSTATIC` the RTTI class's `ONLY` as the non-generic branch does, not `INVOKESTATIC factory`; test `compiler_tests/XXXOprParamRungS.test` | `ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java:114-132` today: `parameters = Useful.exclude(parameters, filter)` at :120, the factory call at :130-132; the non-generic branch's `GETSTATIC ... Naming.RTTI_SINGLETON` at :140. Reproduced. Changes: `XXXOprParamRungS` promoted (its assert of `Op[\+\]`). | lines 119-132 now 114-132 |
| 387 | walk does not coerce a body at its declared return type | W | medium | the return check switched off at `Simple_fcn.java:45` (`if (true \|\| ...)`): convert there; changes every return's value under walk; `tests/XXXCoercionReturnRungC.fss` | | right (reproduced) |
| 391 | compiled overloading checkers read no coercion: ambiguous-by-coercion pairs compile | C | medium | teach the `OverloadingChecker` coercion applicability; no gated test possible | | right |
| 392 | compiled ascription `typed` coerces | C | medium | check a `typed` subexpression by subtyping, not as an expected type (`impls/Misc.scala:684-686`); no gated test | | right |
| 393 | coercion cycles accepted on both paths | B | medium | a cycle check of the extends-plus-coerce graph in the checker; owes an `XXX` compile test | | right |
| 395 | walk: tuple-typed overloaded parameter or field not coerced | W | medium | tuple case in `Coercions.coercionFor`/`moreSpecific`; `tests/XXXCoercionTupleOverloadRungC.fss` | | right |
| 396 | compiled local `var` of tuple type: `ClassFormatError` | C | small | in `LocalMutableVar.pushValue` and `MutableTaskVarCodeGen.pushValue`, cast to the boxed tuple's class name, as `CodeGen` does with `generalizedCastTo(mv, NamingCzar.jvmBoxedTypeName(...))`, not `CHECKCAST jvmTypeDesc(fortressType, ifNone, false)`; test `compiler_tests/XXXTupleLocalVarCompiledRungC.test` | `ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java:550` and `:733` today, each `mv.visitTypeInsn(Opcodes.CHECKCAST, NamingCzar.jvmTypeDesc(fortressType, ifNone, false))`; `jvmBoxedTypeName` at `compiler/NamingCzar.java:1261`; `CodeGen.java:2580`, `:2677` cast tuples so. The store side (the cell's `getValue` answers `Any`) not traced further. Reproduced. Changes: `XXXTupleLocalVarCompiledRungC` (its keys assert the `ClassFormatError`) promoted. | `:547`, `:730` now `:550`, `:733` |
| 404 | declaration-site variance accepted, not carried to run time | B | large | future work, P-62 | | right |
| 406 | checker compares no `bool` arguments in instantiation exclusion | C | medium | a `bool` case in `checkP`'s `cP` (`scala_src/types/TypeAnalyzer.scala:548-554`, "Todo" at :550) needs a bool equivalence; `pEqv(BoolArg, BoolArg)` answers `pTrue` always (:384); and code generation of one bool instantiation waits on a decision; `XXXBoolExtendsTwice` | | omits that `pEqv` counts every two booleans equal (:384) |
| 408 | `ZZ32Vector` to a generic constructor: `NoClassDefFoundError ...$RTTIc` | C | goes | `ZZ32Vector` is the prelude's (`LibraryBuiltin/CompilerBuiltin.fsi`), deleted at the switch-over (P-37, P-38) | | right |
| 414 | declaration rule unchecked when an extended argument is a static parameter | C | medium | a declaration-rule check of its own at `TypeHierarchyChecker.scala:297`; `XXXNatExtendsTwice` | | right |
| 416 | walk applies no instantiation exclusion in overloading | W | medium | a case for two instances of one generic in `FType.excludesOther`; `tests/XXXNatSizeExclusionWalk.fss` | | right |
| 470 | checker does not check a written static argument of a top-level call against its bound | C | medium | bound and `where` check in `staticInstantiation` (`STypesUtil.scala`), as the dotted call does; no gated test (F-70) | | right |
| 471 | walk: tuple/`()`/arrow at an `Object`-bounded parameter is an `InterpreterBug` | W | medium | turn the empty meet into a type error at the call; the same `meet` bug serves rows 591, 616, so the change is shared | | `EvaluatorBase.java:907` is now `:585`/`:989` (reproduced) |
| 506 | checker's coercion attempt capped at 64 combinations | C | medium | choose lone parameters one at a time where the expected type allows (`impls/Functionals.scala:394`); `XXXInferComboCap` | | right |
| 507 | checker's coercion attempt refuses an untyped function argument | C | medium | run argument inference inside `checkApplicableWithCoercion` (`Functionals.scala:296-305`); `XXXInferLambdaArg` | | right |
| 509 | paths run one generic body at different instances where static type is wider | B | goes | deliberate: walk promotes by run-time types until it runs the checker (P-59, P-12) | | right |
| 510 | walk: a typed binding does not fix a result-only static argument | W | decision | the row: whether before the switch-over (P-12) is the curator's; `tests/XXXInferExpectedTypeRungK.fss` | | right |
| 511 | walk: varargs and tuple generic calls not promoted | W | medium | promote in the first pass (`EvaluatorBase.java:606-637`) and a tuple case in `Coercions.coercionTargets`; `tests/XXXInferVarargsRungK.fss` | | right |
| 513 | walk: a generic trait's coercion with its own static parameter not applied | W | medium | `Coercions.genericCoercionFor` to fix the leading parameters from the target, the rest from the value; `tests/XXXCoercionOwnStaticRungK.fss` | | right |
| 527 | walk: array size 2^31..2^32-1 stops at the store's factory | W | goes | P-40: the length check waits for the array design (P-85) | | right |
| 555 | walk: lone F-bounded parameter over arguments with two minimal supertypes | W | decision | CONTESTED: the example breaks the exclusion rule, and the F-bounded case is unsettled (the report's P1) | | the example is not legal Fortress (row says so) |
| 559 | compiled: instance at an intersection type dies, 'Intersection??' | C | large | a run-time class for intersection types; `XXXCoverageReturnInferred` and others | | right |
| 575 | `RR64`'s `coerce(x: NN32)` (P-75) against P-74 | B | decision | P-75 leaves the way to the curator | | right |
| 587 | walk: untyped function expression's result is `BOTTOM` | W | large | walk would infer an elided return type, which the specification does not describe yet; `tests/XXXInferUntypedLambdaResultWalk.fss` | | right |
| 591 | walk: two unrelated bounds give `BottomType` | W | large | walk has no intersection type (P-48 gives the intersection); `tests/XXXInferSeveralBoundsWalk.fss` | | right |
| 592 | walk: a parameter fixed through another's bound takes its instance | W | decision | deliberate (F-141); the row: "Open for the curator: whether walk moves once it has one" | | right |
| 612 | walk: above-bounded parameter whose bound names another stays `BottomType` | W | medium | meet `boundAtInstances` with the interval's upper end in `instanceOf`'s last loop (`EvaluatorBase.java:375`, `:397-399` at c124c6b65); `tests/XXXInferAboveBoundMentionsParamWalk.fss` | | right |
| 616 | walk: two upper bounds from function arguments it cannot meet | W | large | needs an intersection type in walk (row 591); `tests/XXXInferAboveTwoBoundsWalk.fss` | | right |
| 675 | class loader computes a size beyond its kind (`prev[\0\]` is -1) | C | medium | a kind check in `Naming.foldSize`, which needs `nat`/`int` told apart (one spelling `XL_INTNAT`); `NatArithBeyondRun.test` asserts today's value and changes | | right |
| 683 | checker counts two size parameters as different | C | decision | CONTESTED: which reading of "Types" is the curator's | | right |
| 691 | checker accepts extra arguments to a generic call, code drops them | C | medium | arity check in the generic application path of the checker; no test | | right |
| 705 | walk: an argument call gets no expected type | W | large | walk fixes no static argument by an expected type; tied to row 510's decision; `tests/XXXInferCallArgumentWalk.fss` | | right |
| 712 | checker refuses a call over a caller's parameter with a closed trait and a ground bound | C | medium | `normConjunct`/`pNorm` distribution (`TypeAnalyzer.scala:776-800`) traced; the fix itself not given; `XXXInferCallerTwoGroundBoundsClosedTrait` | | right |
| 714 | checker refuses an unfixed self-bounded parameter | C | large | not traced; the rule for such a bound is not described; `XXXInferUnfixedSelfBoundedParam` | | right |
| 717 | walk: nested comprehension built at its elements' run-time types | W | large | an expected type for the inner clause form, which walk does not carry; `tests/XXXNestedComprehensionObjectElementsWalk.fss` | | right |
| 747 | checker types `fail`'s `T` at `Any` in a reduction's `if`-generator `else` | C | large | NEGATIVE-BOUNDED, not traced, no stage shows it (the site writes `fail[\ZZ32\]`); program blocked first by `XXXIfGeneratorClause` | | right |
| 751 | checker opens a comprises-where trait at a function type's result once for all | C | medium | stop opening in `pSubInner`'s arrow range case (`TypeAnalyzer.scala`); no gated test | | right |
| 752 | checker does not open a comprises-where parent through an unlisted subtrait | C | large | design limit chosen against a second opening (`throughParent`, `TypeAnalyzer.scala:308-317`); `XXXOpenTypeThroughSubtraitChecker` | | right |
| 754 | walk: comprises check reads a bounded where-variable at every type | W | medium | read the binding's bound in `BuildEnvironments.java:1463-1467`; `tests/XXXComprisesWhereBoundExtender.fss` | | right |
| 755 | walk: member type naming a comprises where-variable: 'Missing type E' | W | medium | bind the clause's variables where `BuildTraitEnvironment.forFnDecl3` reads member types; `tests/XXXWhereVariableMemberWalk.fss` | | right (reproduced) |
| 756 | checker crashes on an outside call of such a member | C | decision | CONTESTED: the text does not say the call's type | | right |
| 761 | walk: method over a `bool`-argument type stops at load, `subtypeCompareTo(BoolArg, BoolArg)` | W | small | give `NodeComparator.subtypeCompareTo(StaticArg, StaticArg)` its `BoolArg` case: a `compare(BoolArg, BoolArg)` that orders two `BoolBase` values and answers 0 otherwise, as `compare(IntArg, IntArg)` does for `IntBase`; test `tests/XXXBoolStaticArgMethod.fss` | `ProjectFortress/src/com/sun/fortress/nodes_util/NodeComparator.java:410-428` today: `if (left instanceof BoolArg) { //return compare((BoolArg) left, (BoolArg) right); }` at :411-412, falling to the `InterpreterBug` at :425; the `IntArg` model at :325-335; `BoolBase(boolean boolVal)` and `BoolRef` in `astgen/Fortress.ast:1365`, `:1371`. Reproduced; the same calls as top-level functions print 7 and 8, so dispatch past the sort works. Changes: `XXXBoolStaticArgMethod` promoted. | right |
| 764 | checker: method's written `bool` static argument, `ClassCastException` | C | medium | keep a `bool` parameter a `BoolRef` in `FnNameInfo.normalizedSchema` (`compiler/codegen/FnNameInfo.java:168-206`, F-36); `XXXBoolStaticArgMethodWritten` | | right |
| 767 | neither path infers a parameter written inside size arithmetic | B | large | a solver of size arithmetic; `XXXNatArithInferFromSum`, `tests/XXXNatArithInferFromSumWalk.fss` | | right |
| 772 | compiled: `wrap` on `ZZ32` and `RR64` infers `Any` | C | goes | the prelude's `RR64` has no `coerce(x: ZZ32)`; waits for the one library (P-38) | | right |
| 773 | checker lets a conditionally-extended member be called where the condition fails | C | medium | check the extension's `where` at a dotted call, as row 748's fix does for a method's own clause; no test | | right |
| 774 | walk and compiled run time read a conditional extension unconditionally | B | medium | read the clause in `Constructor.boundsUnread` (walk) and the run-time type test; changes walk's `<` on lists of tuples and floats (P-154); `tests/XXXConditionalExtensionTypeTestWalk.fss` | | right |
| 776 | checker reports only the inner of two nested calls' ill-formed types | C | medium | key messages by the call's span (`TypeWellFormedChecker.scala:50-56`), which changes printed spans; `XXXStaticArgBoundNestedCall` | | right |
| 777 | walk runs a dotted call that breaks a method's `where` on its object's parameter | W | medium | check the constraint at the dotted call; `tests/XXXWhereBoundDottedCallWalk.fss` | | right |
| 778 | walk: a comprises where-variable captures a bound's name elsewhere | W | medium | scope the clause's variable to its trait; `tests/XXXWhereVariableScopeWalk.fss` | | right |
| 805 | checker refuses a tuple at an `Index` parameter | C | medium | keep the whole argument list for an `Index` domain in `checkApplicableWithoutInference` (`Functionals.scala:452-494`); no gated test (prelude has no `Index`) | | right |
| 825 | walk: comprehension at an open self-bounded parameter ends in `CastError` | W | decision | CONTESTED: the `revival-inference` callout is silent on a generic type holding the open type | | right |
| 831 | front end refuses a comprises-where trait that declares a coercion | B | medium | `CoercionLifter.makeLiftedCoercion`'s return type (`CoercionLifter.scala:156`); a 12-line probe fix in `perf-probes/anyintegral-comprises-where/REPORT.md`; no test | | right |
| 843 | walk: `List.map` over tuple elements cannot infer `G` | W | medium | walk's unify of a tuple-domain arrow with `E->G`; `tests/XXXListMapPairFunctionWalk.fss` | | right (reproduced) |
| 850 | checker's exclusion reads parameters as invariant under `covariant` | C | decision | CONTESTED; variance is future work (P-62) | | right |
| 854 | checker does not check bound order of static parameters | C | decision | CONTESTED; settled by phase 5's dispatcher design (row 538) | | right |
| 868 | walk: a method's own where-clause variable, 'Missing type n' | W | medium | bind where-clause variables for methods as for top-level functions; `tests/XXXWhereVariableMethodWalk.fss` | | right |
| 869 | walk: an object's or trait's own where-clause variable refused at use | W | medium | the same for object and trait clauses; `tests/XXXWhereVariableObjectWalk.fss` | | right |
| 962 | compiled: a size of 2^31 or more read as a value raises `java.lang.Error` | C | decision | CONTESTED: refuse at load, raise `IntegerOverflow`, or not a `ZZ32` | | right |
| 977 | walk: no promotion of a radix-point numeral beside `QQ` or a numeral beside a program's number type | W | medium | promote numerals by the other argument's coercions in walk's generic call; no test | | right |
| 978 | checker instantiates `same(u, 0)` at a union with a numeral type | C | medium | make the numeral's coercion take part in the instantiation (P-74, P-174); no test | | right |
| 1007 | checker refuses an unwritten `BIG MIN_MAX` (two static parameters) | C | medium | write all static arguments of a big operator (`Functionals.scala:656-666`); no test | | right |
| 1010 | checker stops 'F is not in the kind env' on `g = count` | C | medium | refuse the untyped binding of a generic function in `impls/Decls.scala`; no test | | right |
| 1012 | checker accepts a generic function at a non-arrow expected type | C | medium | refuse the reference where the expected type is not an arrow (`Functionals.scala:1695`); no gated test | | right |
| 1015 | checker reports a reduction body's error as the big operator's refusal | C | medium | keep the try checker's errors in `reductionBodyType` (`Functionals.scala:700`); no test | | right |
| 1018 | walk: generic function at `T -> T` where another argument fixes `T` | W | medium | let a generic function argument constrain the callee's parameter in `unifyArgument`; `tests/XXXGenericFunctionAtTypeParameterWalk.fss` | | right |
| 1019 | walk: immutable top-level variable of arrow type keeps the generic function | W | small | in `Coercions.coerceToDeclared`, return `Fcn.received(ft, v)` where `ft.typeMatch(v)` holds, so the lazy cell of a typed top-level variable receives the instance; test `tests/XXXGenericFunctionTopLevelVariableWalk.fss` | `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Coercions.java:342-357` today, `if (ft.typeMatch(v)) return v;` at :346; its only caller is `env/LazilyEvaluatedCell.java:75`, the cell that `BuildEnvironments.forVarDecl1` makes with the declared type (:714-716); `Fcn.received` at `values/Fcn.java:74-78` changes only a generic function at an arrow type. The mutable top-level form already receives (`BaseEnv.java:333`, `:614`). Changes: `XXXGenericFunctionTopLevelVariableWalk` promoted (prints `done` today). | the repair is in `Coercions.coerceToDeclared`, which the cell calls, not in `forVarDecl4`'s check |
| 1020 | walk: a local generic function, 'Missing type T' | W | medium | bind a local function's static parameters where its header is evaluated; `tests/XXXLocalGenericFunctionWalk.fss` | | right (reproduced) |
| 1021 | walk: an unreceived generic function reference runs, instantiated per application | W | goes | design limit: it ends when walk runs the checker (P-12) | | right |
| 1036 | walk: generic function at a declared arrow return type or arrow field stays generic | W | medium | the return form needs row 387's return conversion; the field form a `Fcn.received` at the field's binding; `tests/XXXGenericFunctionArrowReturnWalk.fss` | | right |
| 1077 | walk: printing a `T^n` variable, 'Couldn't figure out ... <: Object' | W | medium | `FTypeMatrix.subtypeOf` against `Object` (`types/FTypeMatrix.java:42-43`); which value carries the type not traced; sibling of 24; no test | | right (reproduced) |
| 1083 | walk does not coerce a function argument's arrow type | W | medium | arrow case in walk's coercions, as `CoercionDesugarer.scala:184` wraps; `tests/XXXArrowCoercionFnArgument.fss` | | right |
| 1084 | compiled: arrow coercion of a `() -> T` function dies, `NoClassDefFoundError` | C | medium | the wrapper's parameter at domain `()` (`CoercionDesugarer.scala:165`, `:184`); not traced further; `XXXArrowCoercionThunk` | | right |
| 1093 | checker: method call through a type variable bounded by a type variable | C | medium | follow a variable's bound's bound in method lookup, then `CodeGen.typeVariableMethodOwner`; `XXXMethodThroughTypeVariableBound` | | right |

## The `small` rows, by the file their fix edits

- `ProjectFortress/src/com/sun/fortress/parser/OtherDecl.rats`: row 27 (the `dim` rule, :74-80).
- `ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java`: row 366 (`rttiReference`, :114-132).
- `ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java`: row 396 (`LocalMutableVar.pushValue` :550, `MutableTaskVarCodeGen.pushValue` :733).
- `ProjectFortress/src/com/sun/fortress/nodes_util/NodeComparator.java`: row 761 (`subtypeCompareTo(StaticArg, StaticArg)`, :410-428).
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Coercions.java`: row 1019 (`coerceToDeclared`, :346).

## The rows found `stale`

None. The reproducers run (rows 18, 23, 27, 366, 387, 396, 471, 755, 761, 843, 1019, 1020, 1077) all still show their defects, as quoted above; the others were judged by reading.

## The rows whose text is wrong or too wide

- 27: `OtherDecl.rats:75-83` is now :74-80.
- 366: `MethodInstantiater.java:119-132` is now :114-132.
- 396: `VarCodeGen.java:547` and `:730` are now `:550` and `:733`.
- 406: it omits that `pEqv(BoolArg, BoolArg)` answers `pTrue` for every two booleans (`TypeAnalyzer.scala:384`), which a `bool` case in `cP` would meet.
- 471: `EvaluatorBase.java:907` (`abm.meetPut`) is now `:585` and `:989`.
- 555: its program extends two instantiations of `Cmp`, which Fortress forbids; the row says so, and has no legal form of its claim.
- 1019: its repair, "`Fcn.received` where that cell's value is checked", points at `forVarDecl4`'s check; the conversion of the cell's value is `Coercions.coerceToDeclared`, called from `LazilyEvaluatedCell.getValueNull`.
