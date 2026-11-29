<!-- The open rows of the gap ledger's sections 3 ("Traits, objects and components") and 4 ("Operators and overloading under walk"), sorted by the size of their fix, for the planner of the batch that clears the small defects, 2026-11-29. Written by a triage worker under `explorations/compile-ladder/plan-37/triage/brief.md`; read only, no fix made, no ledger row written. Line numbers are at `120f21792c`. -->

# Sections 3 and 4 of the gap ledger, sorted by the size of their fix

105 open rows: 53 in section 3, 52 in section 4 (`ledger.py section`, status `NEGATIVE-VERIFIED`, `NEGATIVE-BOUNDED` or `CONTESTED`).

Counts by class: small 12, medium 57, large 12, decision 21, goes 2, stale 1.

Runs of this triage (walk, `FORTRESS_THREADS=1`, at `120f21792c`, programs under the worker's `tmp/slice3/`, not committed):

- row 127, `g4b_two_same.fss` from `22ea0cd90^`: `Top-level variable data is already declared.` at `:13:5-7`.
- row 128, `g4b_capture.fss` from `22ea0cd90^`: `getter cannot modify a local function, data` at `:12` and `:20`.
- row 372, `trait X extends Y end` with `trait Y extends X end`: `StackOverflowError`, 1023 frames of `FTraitOrObject.visitTrait(FTraitOrObject.java:253)`.
- row 1118, `println(a APPROX b)` for two `Pt(1)`: `InterpreterBug ... ** bug! Expect all oprefs to be top level APPROX`.
- row 1121, `t OPLUS f` for booleans: `Operator OPLUS is not defined.`
- row 920, `(a, k) = (Leaf, 3) asif (Named, ZZ32)`: `RHS does not yield a tuple`.
- row 878, `component FlatString export Executable` run alone in its folder: `java.lang.NullPointerException`.
- rows 77 and 78, `bin/fortress compile` of `p20.fss` and `p10.fss` from `c69cb2064^`: `No such method Tree.tsum.` three times; `Could not check call to function tsum`, `Leaf->RR64 is not applicable to an argument of type Tree.`
- row 297, the row's reduced copy (no `FlatArrays2`, `fill` made `tabulate`, rank-3 body `t`), with an empty private cache (`FORTRESS_CACHES` a new folder, 25 MB filled by the run): prints `(1) m^T = [0#3,0#2]` and `(2) t^T = [0#2,0#2,0#3]`, rc 0.

## The table

| row, subject | paths | class | fix (file, function); `XXX` test | checked in the code (small) | row's text |
|---|---|---|---|---|---|
| 68, component name must equal file name | both | decision | none: the specification's own note requires it (`Specification/basic/components/intro.tex:29`, `Specification-1.0-frozen/basic/components/intro.tex:19`); retiring the row is the curator's | | not a gap against the text: the note it cites states the rule |
| 77, checker: dotted call on a closed trait of a method only its listed types declare | compiled | decision | P-60 gives coverage to the overloading rules only, "not in its general subtype test"; the call needs it there | | still shows (run above); the row does not name P-60's limit |
| 78, checker: call on a closed trait whose overloads cover only its listed types | compiled | decision | as row 77: applicability at `Tree` is the subtype test that P-60 leaves out | | still shows (run above); does not name P-60 |
| 112, `value object` with a `var` field | both | medium | refuse a `var` field in a value object (syntax check or checker, and walk), and redesign `Library/Lazy.fss:18`'s value object; no `XXX` test | | |
| 124, fields before methods in an object body | both | decision | none: the grammar orders them (`GoInAnObject`); retiring is the curator's | | records the grammar's own rule, not a gap |
| 125, a `property` after a method refused by the ordering check | both | small | `ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java`, `isFieldLike`: drop `d instanceof PropertyDecl`; no `XXX` test | `isFieldLike` is at `:1529-1534` with the `PropertyDecl` clause at `:1533`; `checkMembers` at `:1552-1569`, its only caller; the test can assert only that the message is no longer the ordering one, as properties then stop at row 122 | |
| 126, a method cannot reach a getter by its naked name | walk | decision | none: `Specification/basic/traits.tex:438-439` says getters are called as `receiver.getterName`; retiring is the curator's | | records the text's rule, not a gap |
| 127, object-expression fields registered as top-level names | both | small | `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala`, the `SObjectExpr` case: save `inTraitOrObject`, set it true while walking `decls`, restore it; no `XXX` test | `SObjectExpr` case at `:329-348` never sets `inTraitOrObject`; `SVarDecl` case `:308-313` adds to `topVars` when it is false; the same flag keeps the object expression's methods out of `topFns` (`:287`), so the fix also stops its methods colliding with top-level names | |
| 128, getter in an object expression inside a `do` block refused | both | small | `ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java`, `forObjectExpr`: save `inBlock`, set it false for the object's members, restore it (and make `forBlock` restore, not clear); no `XXX` test | `forObjectExpr` `:170-174` sets only `inObject`; `forFnDecl` tests `inBlock` first (`:285-288`); `forBlock` `:340-344` sets `inBlock` false at its end, not to its old value | |
| 313, singleton object's field initializer lazy compiled, eager under walk | both | medium | the code generator initialises a top-level object's fields in the component's initialisation order, not in its own `<clinit>`; no `XXX` test | | |
| 320, api implemented by a component of another name does not link | both | large | the linker's api-to-component map (`Linker.whoIsImplementingMyAPI`) and the code generator's naming; several rungs | | |
| 323, walk: object field initializer reads a later mutable top-level variable | walk | medium | force the `LazilyEvaluatedCell` where a reference reads it (`BuildEnvironments.java`), with rows 1023 and 1027, one mechanism; no `XXX` test for this form | | |
| 343, walk: exported top-level variable named like a library name (`shared`) is undefined | walk | medium | `BuildApiEnvironment.forVarDecl` binds the component's own declaration first; the static error of two declarations needs the checker too | | |
| 354, checker refuses every api extender of a `comprises { ..., ... }` trait | compiled | medium | `TypeHierarchyChecker.scala` `:338-341`: two parts, (a) spare a listed extender, (b) refuse an unlisted one outside the component exporting the api (`rung-library-defects/REPORT.md`); `XXX3q.test`, `XXX10p.test` | | |
| 357, `Library/IntMap.fsi` extends a trait whose clause is `{ ... }` alone | compiled | small | `Library/IntMap.fsi:20-22`: clause `comprises { NonEmptyIntMap[\Val\], ... }`; only after row 354 part (a) lands; no `XXX` test | clause at `IntMap.fsi:20-22`, extender at `:64`; the component's clause at `IntMap.fss:26`, as the row says (not re-run: no gated test compiles `IntMap`) | its capture is gone |
| 371, walk: `excludes` not checked against `extends` | walk | medium | run the checker's two exclusion checks under walk at load (`FTraitOrObject`, or `TypeHierarchyChecker`'s rule ported); no `XXX` test | | |
| 372, walk: cyclic trait hierarchy overflows the stack | walk | small | `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/FTraitOrObject.java`, `visitTrait`: an in-progress set, and a `ProgramError` 'Cyclic type hierarchy' at a type met again; no `XXX` test | `visitTrait` is at `:242-257`, recursing at `:253` with no mark (the run above: 1023 frames there); not checked whether the generic forms (`X[\T\] extends Y[\T\]`, `T[\X extends N\] extends T[\N\]`) overflow at the same frame | line numbers old (`:237-252`, `:245-247`) |
| 375, compiled path cannot compile an object expression | compiled | large | lift object expressions to declarations before code generation (`Shell.getObjExprDesugaring`) or a `forObjectExpr`; `XXXObjExprRungS.test` | | |
| 407, walk: a trait that `comprises` its own type parameter overflows | walk | medium | stop the exclusion test at a clause's type variable (`FType.excludesOther`; unapplied `explorations/perf-probes/self-type-idiom/self-type-idiom.patch`); no `XXX` test | | |
| 487, checker reads `comprises` at immediate subtypes only | compiled | large | a sound check at object declarations across units; P-44 and P-60 bound it | | |
| 489, checker reads a subtrait's clause in its own variable names | compiled | decision | the row: the repair changes approved code (P-44, P-60), so it is the curator's | | |
| 490, checker finds extenders by the simple text of a name | compiled | medium | `TypeHierarchyChecker.scala:410`: compare declarations (qualified names), not `getText`; no `XXX` test; the probes are gone | | |
| 551, walk: `comprises` outside the main component not checked | walk | medium | `checkComprisesClauses` reads every unit's clauses (`BuildEnvironments.java`); blocked by the decisions of rows 595 and 596, which a fix would turn into load refusals; `XXXComprisesLibraryTraitUnlistedExtender.fss` | | |
| 595, `Reflect[\T\]` below none of `Type`'s listed types | both | decision | the row: the repair is the curator's (`Reflect` below a listed type, or `Type`'s clause revised) | | |
| 596, team tests extend `Exception` directly | both | decision | the row: a team-test edit, the curator's | | |
| 597, walk: object expression not read against `comprises` | walk | medium | `ComprisesCheck.check` (`BuildEnvironments.java`) reads lifted object expressions' `extends` clauses; `XXXComprisesObjectExpressionUnlisted.fss` | | |
| 598, walk: listed type not checked to extend the trait at every instance | walk | medium | add the clause's other half to `ComprisesCheck.check`; `XXXComprisesListedTypeExtendsEachInstance.fss` | | |
| 665, walk: abstract-method check skips generic objects | walk | medium | check each generic object through its stand-in (`Constructor.checkForDef`, `:263`, `:431`), asking coverage (P-147); `XXXAbstractMethodUndefinedGenericWalk.fss` | | |
| 693, walk: `override` over a parameter-typed declaration not refused in two shapes | walk | medium | give the lifted object expression its where clauses (`ExprFactory.java:1127`) and read a conditional extension (`BuildEnvironments.java:1085`); `XXXOverrideObjectExpressionOverParamWalk.fss` | | |
| 725, checker splits no tuple through `comprises` with static parameters | compiled | medium | `AbstractMethodChecker.coveredByParts` (`:135-145`) splits generic domains too; `XXXAbstractMethodCoveredPairsGeneric.test` | | |
| 728, walk: a covering generic body refused | walk | medium | `Constructor.checkForDef`/`definedBelow` reads a body with its own static parameter at its bound; cause not located; `XXXAbstractMethodGenericBodyWalk.fss` | | |
| 762, walk: generic dotted method bounded by its trait's parameter, 'Missing type R' | walk | medium | `SingleFcn.createSymbolicInstantiation` evaluates the bound in the trait's environment (`Constructor.finishInitializing`); `XXXTraitBoundGenericMethod.fss` | | |
| 768, export check: `bool` static argument never matches | compiled | small | `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala`, `equalStaticArgs`: a case for two `SBoolArg`s, comparing their `BoolExpr` (`BoolBase` value, `BoolRef` name) and `lifted`; `compiler_tests/XXXExportBoolStaticArg.test` | `equalStaticArgs` is at `:674-681`, with only `STypeArg` and `SIntArg` cases and `case _ => false`; the `XXX` test asserts the refusal's text (`compile_err_contains=does not define all declarations`), so it goes red at the fix and is promoted | the opr, dim and unit cases are by reading; the fix for `OpArg` is the same shape |
| 769, export check: function satisfied by a set of declarations refused | compiled | medium | `existsMatching` (`ExportChecker.scala:431-437`) asks a set whose parameter types' union is the api's; `XXXExportSetOfDeclarations.test` | | |
| 817, the checker refuses demo `trips.fss` with 18 errors | compiled | large | causes not each established | | NEGATIVE-BOUNDED |
| 830, `Library/Avl.fss` names getters without a receiver | both | medium | write `self.` before `key`, `val`, `depth`, `asDebugStriing` in `Library/Avl.fss` (25 sites); what stops it after name binding is unknown | | |
| 834, export check asks an equal return type | compiled | decision | CONTESTED: the check's rule, or the text's with a bridge | | |
| 835, export check: functional method never satisfies an api function | compiled | medium | `uncoveredDeclarations` (`ExportChecker.scala:613-620`) and `coverOverloading` keep functional methods, and the code generator links the api call to them; `XXXExportOperatorFunctionalMethod.test` | | |
| 836, export check compares static parameters by name | compiled | decision | CONTESTED: equal names, or a renaming with the template named at the api's | | |
| 838, `var` on an api object's parameter refused | both | decision | CONTESTED: may an api write it | | |
| 839, export check ignores an object's value parameter names | compiled | small | `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala`, `equalOptListParams`: also compare the two lists' parameter names (`equalNames`); no `XXX` test | `equalParams` `:693-705` binds both names and compares neither; `equalOptListParams` `:713-719` is used only for object headers (`:375`, `:738`), functions use `equalListParams` at `:647`; run the count stage after it, since a library object whose api names a parameter otherwise would then be refused (not searched) | |
| 841, walk compares no component with its apis | walk | goes | the row's home is P-12's step: walk runs the compiled checker, with its export check, after the switch-over | | |
| 842, export check refuses a getter standing for an api field | compiled | small | `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala`, `equalMember` (or `handleOne` in `equalListMembers`): match an api's immutable `SVarDecl` by a component getter of its name, no parameters and its type (a `var` field by a getter and a setter); `compiler_tests/XXXExportFieldByGetter.test` | `equalMember` `:878-891` matches a field only by a field; `equalAbstractMember` `:862-875` has the reverse case to copy; `handleOne` `:835-851` emits 'different field'; the `XXX` test asserts that text and is promoted at the fix; a client's compiled read of the field through the getter is not tested | |
| 844, export check drops `var` on an object parameter | compiled | decision | CONTESTED: whether the rule compares that `var` | | |
| 870, walk: generic method's `where` on the trait's parameter, `ClassCastException` | walk | medium | `SingleFcn.createSymbolicInstantiation` (`:231`) reads a where clause on an enclosing parameter, with row 762; `XXXGenericMethodTraitWhereWalk.fss` | | |
| 878, walk: a program named like a library component, `NullPointerException` | walk | small | `ProjectFortress/src/com/sun/fortress/interpreter/Driver.java`, `injectTraitMembersForDesugaring`: where `getExportedCW` answers null, raise a `ProgramError` that names the clash (component X takes the name of api X, which it does not export); no `XXX` test | `api_cw = from_cw.getExportedCW(from_apiname)` at `:282`, dereferenced at `:316` (`getTopLevelRewriteNames`); `commandLineComponent` at `:476` puts the program's wrapper under its own name (`:494`); the run above gives the NPE | the dereference is at `:316`, not `:315` |
| 928, walk: a program's object extends `JavaBufferedWriter` | walk | large | a design: `comprises` clauses naming private natives, or a refusal; nobody has chosen | | |
| 1023, walk: typed top-level initializer reads a later mutable variable | walk | medium | with 323 and 1027: force the cell at a plain reference (`BuildEnvironments.java:722-723`); `XXXTopLevelVarForwardRead.fss` | | |
| 1027, walk: initializer's call reads a later mutable variable | walk | medium | as 1023; `XXXInitializerCallReadsLaterMutableWalk.fss` | | |
| 1033, the fortress operations other than compile, link, run, api | both | large | the components chapter's tools; several rungs | | |
| 1034, `fortress api` departs from the Working Draft | both | decision | the revised chapter 2 states the tree's behaviour (Appendix I, `revival-environment`); retiring is the curator's | | too wide: the departure is from the Working Draft only |
| 1035, api arrow-notation function does not run compiled | compiled | medium | the code generator names a function declared in arrow notation as a function, not as the variable class `<api>$echo`; `XXXArrowNotationDecl.test` | | |
| 1071, checker: getter of the listed type on `self` in a closed trait | compiled | medium | `SFieldRef` in `impls/Misc.scala:346-354` reads `Q & {R}` as `R`; `XXXComprisesSelfGetterCompiled.test` | | |
| 29, multifix dispatch absent under walk | walk | large | multifix operators under walk: a design (`Evaluator.java:994`) | | |
| 30, a program's top-level `opr` invisible to library generic code | walk | decision | by the import rules a library's call does not see a program's declaration; whether that is a gap is the curator's (P-181 says "visible") | | |
| 37, algebraic-constraints library not shipped | both | large | 1894 lines of library | | |
| 97, Meet Rule asks a meet that cannot be written | walk | large | needs intersection types or `Bottom` as a written type: a design | | |
| 145, `AND`/`OR` evaluate both operands | both | decision | none: only an operator followed by `:` is conditional (`conditionalops.tex`); retiring is the curator's | | deliberate, as the text says: not a gap |
| 164, untyped lambda fits two arrow-type overloads | walk | large | walk gives an untyped lambda's result `BottomType` (`FunctionClosure.java:257`); a fix needs a return type walk does not have | | |
| 165, an operator is not a function value | both | large | the grammar gives operators no primary form: a design; the `InterpreterBug` for `(×)` is a separate walk gap | | too wide: two defects in one row |
| 216, `,` takes no operator declaration, `⌈ ⌊` are enclosers | both | decision | the APL design's note on the grammar; no defect named | | an APL design note, not a defect |
| 255, a comparison of two scalars is a `Boolean` | walk | decision | APL design; the workaround is in place in `explorations/apl/base/AplCore.fss` | | not a defect of the tree |
| 280, `⌈ ⌉ ⌊ ⌋` are enclosers | both | decision | as the Working Draft's operator appendix states; no defect named | | an APL design note, not a defect |
| 297, `Array[\RR64,(ZZ32,ZZ32,ZZ32)\]` beside `Matrix` refused | walk | stale | none: the pair loads cold today (run above) | | the row says so itself; close it as found (the rank-2 pair is row 416) |
| 342, walk caches a component before the overload check | walk | medium | `ComponentWrapper.populateOne`: run the check before the cache write (`:112`, `:121`) and on a cache hit; no `XXX` test | | |
| 384, walk stringifies a rejected generic candidate's self argument | walk | small | `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java`, `inferAndInstantiateGenericFunction`: name the argument's type, not the value, in the 'Non-generic-instance type for self argument' message; no `XXX` test | the `else return error(errorMsg("Non-generic-instance type for self argument ", selfArg, ...))` is at `:959-962`; `errorMsg` concatenates eagerly (`ProgramError.java:48-54`); no test matches the text | line numbers old (`:876-879`) |
| 430, walk's ambiguity message order varies | walk | medium | order the pair canonically (by source position) where the overload check iterates, or at each of its messages (`OverloadedFunction.java:601`, `:619`, `:1023`, `:1030`, `:2216`); `XXXInheritedOverload.fss` | | |
| 444, walk accepts a dotted overload across inheritance the Meet Rule refuses | walk | medium | compare an object's inherited and own `m` with the receiver (`Constructor.java`, `OverloadedMethod`); no `XXX` test | | |
| 465, walk: a component-only overload is callable through its api | walk | medium | cause not located | | |
| 539, walk refuses the POPL 2019 overload set | walk | medium | `matchApart` reads supertypes (`OverloadedFunction.java`); `XXXOverloadExistentialMeetWalk.fss` | | |
| 589, walk: generic not applicable at several minimal common supertypes | walk | decision | F-141 holds the repair for the curator | | |
| 697, walk counts object-typed parameter lists as excluding | walk | medium | remove the shortcut (`OverloadedFunction.java:511`) with row 785's fix; `XXXReturnRuleObjectParamWalk.fss` | | |
| 706, walk: generic reached only by its return type runs at its bound | walk | goes | P-12: walk gains the checker's static types after the switch-over | | |
| 723, walk: generic functional method beside a plain one, 'Missing type T' | walk | medium | `GenericMethod.finishInitializing` (`GenericMethod.java:138-153`) reads parameter types with the method's own static parameters bound symbolically, as `FGenericFunction` does; one fix with 760; `XXXGenericFunctionalMethodBesidePlainWalk.fss` | | |
| 735, walk keeps the first trait's inherited dotted declaration | walk | medium | refuse the pair (Meet Rule, P-181) in `Constructor` instead of `putIfAbsent`; `XXXDottedMethodMeetInheritedWalk.fss` | | |
| 744, walk: explicit static arguments to a plain-and-generic dotted overload | walk | medium | `DottedMethodApplication.typeApply` (`:157`) resolves the overload; no `XXX` test | | |
| 760, walk: generic dotted method beside a plain one, 'Missing type T' | walk | medium | as 723; `XXXDispatchGenericMethodBesidePlain.fss` | | |
| 779, walk refuses two nested generic functional methods | walk | medium | `genericPairValid`/`instanceHolding` (`OverloadedFunction.java`); not traced further; `XXXGenericFunctionalMethodsNestedWalk.fss` | | |
| 780, walk: nested generic functional methods of a generic trait | walk | medium | read the pair on declared domains at load; `XXXGenericTraitFunctionalMethodsNestedWalk.fss` | | |
| 785, walk refuses a more specific declaration without a return type | walk | medium | the Subtype Rule branch (`OverloadedFunction.java:519-527`); the failing comparison is unsettled; no `XXX` test | | |
| 787, walk: pair excluding together refused where one has a `where` clause | walk | medium | read the where clause in `domainsExcludeTogether` (`:1013`) and `genericMeetCovered`; `XXXGenericPairWhereExcludesTogetherWalk.fss` | | |
| 788, walk: object type over a static parameter read as excluding | walk | medium | withdraw the exclusion for a generic beside a plain declaration (`FType.excludesOtherSimply`, `OverloadedFunction.java:441`, `:470`); `XXXGenericObjectInstanceBesidePlainWalk.fss` | | |
| 806, walk: function over `Index` beside one over a pair | walk | medium | compare lists of different lengths through the tuple rule (`OverloadedFunction.java:381`); `XXXIndexBesideTupleOverloadWalk` | | |
| 807, walk: `=/=` and `assert` compare by identity a program's own `=` | walk | large | a library's call reaching a program's functional method: the cross-component dispatch of row 30 | | |
| 893, walk: extender of a self-typed trait at a type it is not | walk | medium | the extender rule of P-146 at load; `XXXSelfTypeExtenderOtherTypeWalk.fss` | | |
| 919, walk: a type assumption outlives its call | walk | medium | drop the `FAsIf` wrapper at a binding and at a branch's value (`BuildLetEnvironments`, `Evaluator`); `XXXAsIfBoundWalk.fss` | | |
| 920, walk: binding a tuple under a type assumption | walk | small | `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildLetEnvironments.java`, `forLocalVarDecl`: unwrap an `FAsIf` (`getValue()`) before the `instanceof FTuple` test and bind the plain elements; `XXXAsIfTupleWalk.fss` | the test `if (!(val instanceof FTuple))` and the error are at `:105-106`; `FAsIf.getValue()` exists (`values/FAsIf.java`); the `XXX` test asserts `a.name` is "Leaf", so the elements must be bound unwrapped (as row 919's rule asks), not each wrapped at its assumed type | |
| 922, walk: generic method on an assumed receiver | walk | medium | the `Juxt` of a `Selection` on an `FAsIf` receiver (`Evaluator`); `XXXAsIfGenericMethodWalk.fss` | | |
| 923, `=` declared on pairs and triples only | walk | decision | a library design: declare `=` on longer tuples or not; the plain test `StrictEquivalenceRuleWalk.fss` asserts today's `false` | | |
| 936, walk: cover through a further `comprises` clause refused | walk | medium | the cover reads nested clauses (F-27); `XXXComprisesCoverNestedWalk.fss` | | |
| 999, walk: two self-typed cases refused | walk | medium | `selfTypeParameter`, `traitMethod` in `OverloadedFunction.java`; no `XXX` test | | NEGATIVE-BOUNDED, by reading |
| 1044, walk: plain declaration without a return type beside a generic | walk | medium | judge it by the Return Type Rule (`writesReturnType`, `OverloadedFunction.java:862`), with row 785; `XXXGenericBesidePlainObjectNoReturnTypeWalk.fss` | | |
| 1049, walk: Return Type Rule over an arrow type | walk | medium | the generic's instance at an arrow type in the load check; no test | | |
| 1064, `typecase` tuple arm with an undefined name binds | both | decision | CONTESTED | | |
| 1073, checker accepts two inherited getters of one name | compiled | medium | `OverloadingChecker.toMethodArrows` (`:210`) keeps getters; can change the library's verdicts; no `XXX` test | | |
| 1109, walk: an object's `override` hides every inherited overload | walk | medium | `Constructor` gathers the inherited declarations the override does not override (`:243-250`, `:833`, `:844`); `XXXOverrideKeepsOtherOverloadsWalk.fss` | | |
| 1118, walk: undeclared operator as a chain's link, `InterpreterBug` | walk | small | `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala`, `walk`: a `case SLink(info, op, expr)` beside `SOpExpr`'s that calls `opRefHelper(op)` and reports 'Operator X is not defined.'; `tests/XXXUndeclaredChainOperatorWalk.fss` | the `SOpExpr` case at `:498-503` is the model; there is no `SLink` or `ChainExpr` case in the file; `Link(FunctionalRef op, Expr expr)` (`astgen/Fortress.ast:1926`); the compiled path desugars chains before the disambiguator, so only walk changes | |
| 1121, one library lacks `OPLUS`, `NAND`, `NOR`, `majority` on booleans | both | medium | declare them beside `XOR` (`Library/FortressLibrary.fsi:2784`, `.fss:4914`); `XXXBooleanOplusNandNorMajorityWalk.fss`; not small: `tests/FileConversion.fss`, `fmTest2.fss`, `fmTest3.fss`, `XXXextendOprParam2.fss` declare their own `OPLUS`, which then meet the library's at load | | |
| 1123, walk: second of two excluding generic functional methods never chosen | walk | medium | `OverloadedMethod.getApplicableMethod`; not traced; `XXXGenericFunctionalMethodsExcludingWalk.fss` | | |
| 1126, walk: assumed receiver, overloaded generic dotted methods | walk | medium | with 760's fix in `DottedMethodApplication.asMethodOverloads`; `XXXAsIfGenericMethodOverloadsWalk.fss` | | |
| 1133, walk: generic dotted methods differing in bounds, covered by a third | walk | medium | `methodPairValid` and the Meet Rule's readers read `GenericMethod`; `XXXGenericMethodBoundsMeetWalk.fss` | | |
| 1134, walk: two bounds of one simple name share a key | walk | medium | `Constructor.genericKey` writes apis, and the instantiation reads each bound in its own environment; `XXXGenericMethodBoundSameNameWalk.fss` | | |
| 1139, walk loads two inherited generic dotted methods the Meet Rule refuses | walk | medium | refuse at load as the checker does; the plain test `GenericMethodBoundsDifferWalk.fss` then changes | | the reproducer is a plain test that pins the set as valid, the row's opposite |
| 1146, walk: own overloads covered by an imported declaration refused | walk | medium | the load check reads imported declarations of the name; reproducer under `climb-batch-36/probes/` | | |
| 1147, walk loads two imports of one signature | walk | medium | refuse them as duplicates (P-181); reproducer under `climb-batch-36/probes/` | | |

## The small rows, by the file that their fix edits

- `ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java`: 125.
- `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala`: 127, 1118.
- `ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java`: 128.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/FTraitOrObject.java`: 372.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java`: 384.
- `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala`: 768, 839, 842.
- `ProjectFortress/src/com/sun/fortress/interpreter/Driver.java`: 878.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildLetEnvironments.java`: 920.
- `Library/IntMap.fsi`: 357, only after row 354's part (a).

## The stale rows

- 297: the row's reduced program loads and runs cold on `120f21792c`, `(1) m^T = [0#3,0#2]`, `(2) t^T = [0#2,0#2,0#3]`, rc 0, with an empty private cache. The row itself says so; it can close by that run. The rank-2 `Array` beside the rank-3 one is row 416.

## The rows whose text is wrong or too wide

- 68, 124, 126, 145: each records a rule that the specification states (the components chapter's note; the grammar's order of members; the getters note at `traits.tex:438-439`; the conditional operators). None is a gap.
- 216, 255, 280: notes of the APL design, not defects of the tree.
- 1034: the departure is from the Working Draft only; the revised chapter 2 states the tree's behaviour.
- 165: two defects in one row: the design limit of the grammar and walk's `InterpreterBug` for `(×)`.
- 77, 78: they do not name P-60, which keeps coverage out of the general subtype test that the calls need.
- 1139: its reproducer is a plain test that asserts the set valid, the opposite of the row's claim.
- 297: stale (above).
- 372: line numbers old: `visitTrait` is at `FTraitOrObject.java:242-257`, the recursion at `:253`.
- 384: line numbers old: the message is at `EvaluatorBase.java:959-962`.
- 878: the dereference is at `Driver.java:316`, not `:315`.
