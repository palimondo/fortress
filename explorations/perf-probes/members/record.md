# Members, the methods rung: what the record takes over

`Members` is `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Members.scala`. A test without a folder is in `ProjectFortress/compiler_tests/`. "Before" is `d1bbbfa4ca`.

## Rows that end

| row | what holds now | test |
|---|---|---|
| R-367 | A union has the methods of the nearest types above all its arms. Its call compiles and runs. | `UnionReceiverMember`, was `XXXUnionMethodRungS` |
| R-694 | A declaration that the receiver has replaced is no candidate, also where numerals convert. For a functional method of an imported trait it holds since `0d1eb9099e`, the reader's; so do R-1760 and R-1817. | `OverrideBesideOwnNarrower`, `Wider.add(3, 4)` and `WiderOf[\S\].addTo(s, 4)`; `OverrideOfImportedTrait`, `inks(Goose, Tile, 4)` |
| R-1071 | `self` has the methods of the types that its trait comprises. The code generator casts to the type that has the declaration which the call chose, also where the trait has another of the name (`d3713011e9`). | `ComprisesSelfGetterCompiled`, was `XXX…` |
| R-1072 | An intersection has the methods of all its parts, a type variable among them. | `TypecaseBinderParameterBound`, was `XXX…` |
| R-1093 | A type variable has the methods of its bounds, through other type variables too. | `MethodThroughTypeVariableBound`, was `XXX…` |
| R-1243 | A method that an operator parameter names has the passed operator's name in each type below, so a body under that operator implements it. | `OperatorParameterMethods`, `Given` and `GivenOf` |
| R-1407 | The object's own method replaces the one that it inherits under the condition, so one is left. | `CondExtendDottedMemberCall`, was `XXX…` |
| R-1486 | Of the types of a component that inherit one operator method at one instance, one gives the component's function. | `OprParamTwoObjectsOneInstance`, was `XXX…`; `OprParamThroughSubtrait`, was `XXX…` with a link test of its own |
| R-1569 | The provider check reads inherited operator methods under the passed operators' names. It accepts two at two operators and refuses two that meet at one. | `OperatorParameterMethods`, `Both` and `BothBelow`; `XXXOperatorParameterMethodMeet` |
| R-1583 | The call names the override. Only the class file shows it: `f(B, 17)` of `programs/R1583.fss` was compiled to a call of `f:(A, FZZ32)Any` and is one of `f:(B, Number)String` now. | none, since both give one answer |
| R-1655 | As R-694, at a generic trait's method. | `one_library_tests/OneLibraryFillNumeral`, was `XXX…` |
| R-1760 | As R-1817. The api in the trait's name no longer matters. | `OverrideOfImportedTrait`, was `XXX…` |
| R-1799 | The five lines are printed only where the checker is debugged (`-debug checker 1`). | `XXXReabstractedMethodNotImplemented`, key `compile_out_does_not_contain` |
| R-1817 | The replaced declaration is no candidate. | `OverrideBesideOwnNarrower`, was `XXX…` |
| R-1825 | It ends here, with `5e9fe1925a` (its test) and `c9aba6ece8` (the code). The third rung of `takes` takes these two commits as they are. The table leaves out a condition that holds in any case, as `T extends T`, and the exclusion test hands its open questions on, so that `S extends T, T extends S` ends too. | `ConditionBetweenOneArgument`, was `XXX…` |

## Rows that change

- **R-1513** stays open for walk, by P-209. Compiled, `O.x` is refused, 'O has no getter called x' (`XXXMemberNotProvided`, with a generic object, a type variable, and a member that only one arm of a union has). Walk runs all four and prints 2.
- **R-773:** the third rung ends it, below.
- **R-1852** stays. It is no question of membership: `self` has the listed type's functional method in the table, and the choice of the declaration refuses the call. It belongs to `takes`.
- **R-77, R-78** stay, by P-60.
- **R-1303, R-1846, R-375, R-597, R-1312**: the object expressions, the second rung.
- **R-1519** (walk) also stands for the new parts of `OperatorParameterMethods` and of the two `OprParam…` tests: walk stops at each call of an operator that is inherited so.

## New rows, drafts

- under walk, an object that overrides a generic method by a generic one with a wider bound is refused at load, 'Overloading of put …', though the `override` overrides it: `override put[\U\](x: Object, u: U): U` over `put[\U\](x: Fruit, u: U): Any` | implementation gap (walk) | `basic/traits.tex`, "Method Declarations" | `ProjectFortress/tests/XXXOverrideGenericByGenericWalk.fss` | siblings: R-1271, R-1289, R-1291. Compiled it runs (`compiler_tests/OverrideGenericMethodCompiled`).

- under walk, a type whose two static parameters bound each other, as `object Scale[\T extends Fruit, S extends T\](t: T, s: S) where { T extends S }`, overflows the stack at load where the bound has to tell two overloads apart: `FType.computeTransitiveExcludes` and `getExcludes` call each other without end | implementation gap (walk) | `basic/trait-parameters.tex`, "Where Clauses" | `ProjectFortress/tests/XXXMutualConstraintsOverloadWalk.fss` | siblings: R-1825. Compiled it runs.

- a type that extends a conditional trait at itself overflows the stack in the checker: `trait Celled[\E extends Object\] extends { Shown where { E extends Shown } }`, `object InCell extends { Shown, Celled[\InCell\] }`. Whether `InCell` extends `Shown` asks the condition, and that asks the same again | implementation gap (checker) | `basic/trait-parameters.tex`, "Where Clauses" | `ProjectFortress/compiler_tests/XXXCondExtendAtItselfCompiled.fss` | siblings: R-1825, which ended only the loops through type variables. On `d1bbbfa4ca` too; walk runs it. The repair would be in `TypeAnalyzer.condition`, where a condition that is asked already answers no; its cost has to be measured, since the open questions are part of the memo's key (`READER.md`).

- (The draft on `WhereClauseMemberImplementsAbstract` is not to be opened: the third rung ends the defect.)

## Facts whose text changes

- **F-88:** for `STypesUtil.providedAndOverridden` read `Members`, for `STypesUtil.takesAsMany` `Members.takesAsMany`. New: this one answer is read by the checks, by the calls and by the code generator.
- **F-226:** for `commonInheritedMethods` read `Members.dotted`, at a call, and `Members.inherited`, for what a trait's body sees. The latter leaves out the methods that the trait has replaced, and those that a supertype has only under a condition of its own.
- **F-250:** for `AbstractMethodChecker.domainApart` read `Members.parameters`, which renames through `Signature.apart` once `takes` is in, and through `STypesUtil.ownStaticParamsApart` until then.
- **F-255:** for `STypesUtil.providedAndOverridden` read `Members`, for the sets of constraints in `OverloadingChecker.checkProvider` `Members.readings`. The limit R-1407 goes. New: `AbstractMethodChecker` reads the same sets.
- **F-267** goes. An object that defines the method under the actual operator's name implements it (R-1243).
- **F-386, F-377, F-392, F-553:** the limits R-1072, R-1071 and R-1093 go. For `CodeGen.intersectionMethodOwner` read `CodeGen.methodOwner` over `Members.types`.
- **F-391:** for `STypesUtil.gatherMethods` read `Members.of`.
- **F-408:** the third of the four steps goes, an `override` that decides a tie: a declaration that the receiver has replaced is not among the candidates (`DeclarationChoice.isThere` over `Members.isNamed` for a functional method, `Members.dotted` for a dotted one). So the limits R-1760 and R-1583 and the clause about "strictly narrower" go, and so does the last limit on `XXXOverrideReturnTypeTieNoValueCall`, which has one error now. `decideByOverride` is gone.
- **F-442:** for `STypesUtil.allMethodsOfObjectExpr` read `Members.ofExpression`; the second rung replaces that too.
- **F-455:** for `STypesUtil.overriddenNotProvided` read `Members.Reading.overridden`; the conditions of a supertype come from `Members.conditionsTo`.
- **F-573, F-614:** the limits R-1569 and R-1486 go.

## Sentences of the skills that change

- `references/compiler.md`, "The checker's gaps": the point on a `typecase` binder (R-1072), the one on a getter of a listed type read on `self` (R-1071) and the one on a type variable bounded by another (R-1093) go. In the point 'Ambiguous method invocation', the last three sentences go; in their place: "A method that the receiver's type has replaced does not count."
- `references/sources.md`: the lines that give the sources of these points.

## The team's pieces that go, and where their ideas live on (P-210)

All of `scala_src/useful/STypesUtil.scala`, but for the last two.

| piece | its idea | where it lives on |
|---|---|---|
| `inheritedMethods` (4), `gatherMethods` (2), `allMethods`, `declaredMethods`, `nullStaticTypeReplacer`, `debugInheritedMethods` | every method of a type, with what puts its static arguments in place and the type that declares it | `Members.gathered`, `all`, `Declaration` |
| `properlyInheritedMethods` (2), `properlyInheritedMethodsNotIdenticallyCovered`, `allMethodsNotIdenticallyCovered`, `removeIdenticallyCoveredMethods`, `fullyReplacedMethodDomain` | without those that a lower type's declaration at the same parameter types covers | `Members.Named.isBehind`, `running` |
| `commonInheritedMethods` | the methods that a receiver or a body sees, instantiated | `Members.dotted`, `inherited` |
| `oldInheritedMethods` | a map from a name to its inherited declarations, those that an oracle leaves; it was unfinished and gave `null` | `Members.named` |
| `allMethodsOfObjectExpr` | the same for an object expression, "does not work properly", by its note, since the checker has no name for its type | `Members.ofExpression` |
| `paramTySchemaWithoutSelf`, `makeLiftedArrowWithoutSelfFromFunctional` | a method's parameter types without self as a type schema; the first with their note "Remove this" | `Members.parameters` |
| `Common.traitTypesCallable` | the trait types as which a value can be called, with the union as an open case | `Members.types`, the union's case built |
| `CodeGen`'s reading of inherited operator methods over these functions | the same | the same place, over `Members` |

# The object expressions rung: what the record takes over

"Before" is `d944027a41`, the methods rung with `takes`' first rung taken in. The code is `1b706049d2`, with `4a8086e6cf`, `9cb7b06ed8` and the reader's four repairs (`READER-OBJECTS.md`).

## Rows that end

| row | what holds now | test |
|---|---|---|
| R-375 | An object expression compiles and runs: the checker's `ObjectExpressions.named` gives it a name and a header, and `ObjectExpressions.lifted` makes it an object declaration at the end of the desugarer. | `ObjectExpressions`, was `XXXObjExprRungS`: the row's reproducer |
| R-1303 | An object expression that leaves an inherited abstract method without a body is refused, with its place. | `XXXObjectExpressionMembersRefused`; also `XXX6an`, of the team |
| R-1312 | An object expression that extends a value trait is refused, 'non-value subtype of value type'. | `XXXObjectExpressionMembersRefused` |
| R-1846 | A method of an object expression finds the others that it alone declares, also one without a result type. | `ObjectExpressions`, `ownMembers` |
| R-1826 | `BottomType` has a run-time type below every other, `RTTIbottom` (`8f39d82e76`). So a function whose result type it is, or whose result holds it, can be made and tested. An exit out of an object expression in a generic function is such a one. | `ThrowInFunctionResult`, was `XXXThrowInFunctionResultTuple`; `ObjectExpressions`, `outOf` |

## Rows that change

- **R-597** stays, for walk alone. Compiled, the program is refused, 'Invalid comprises clause', as before. Walk prints `f(S)`: `ComprisesCheck` reads declared types alone.
- **R-405:** its part on an object expression ends: `ApiTypeExtractor` walks an object expression as an object. Its reproducer, `XXXObjectExpressionMethodTypesFromImplemented`, is `ObjectExpressionMethodTypesFromImplemented` now, so the row needs another: a function's untyped parameter, compiled, and walk's `tests/XXXTraitMethodTypesFromImplementedWalk.fss`. In the row's first field, "and an object expression's" goes.
- **R-1445** is wider than its text: the call with its static argument written stops under walk also where only a second generic object declares the name, with no top-level function (`programs/reader-objects/We1.fss`).
- **R-774** holds for an object expression too: a type test takes its conditional `extends` entry as holding, on both paths.
- **R-693, R-665** stand, for walk: the same programs are refused compiled.
- Rows that name `XXXObjExprRungS` or 'Can't compile ObjectExpr' as what stops a program: R-1303, R-1312, R-1846, in their last field.

## New rows, drafts

- a function in the initial value of an object's field that writes the object's `var` parameter stopped at run time, `IllegalAccessError`: `object Around(var w: ZZ32) add: ZZ32 -> () = fn (k) => w := w + k end` | FIXED, `b397f87364` | implementation gap (codegen) | `basic/objects.tex`, "Object Declarations" | `ProjectFortress/one_library_tests/VarFieldCapturedCompiled.fss`
- a getter's or a setter's own `where` clause was not read: `Holder[\String\]("s").shown` ran for `getter shown(): String where { T extends Shows }` | FIXED, `9cb7b06ed8` | implementation gap (checker) | `basic/trait-parameters.tex`, "Where Clauses" | `ProjectFortress/compiler_tests/XXXWhereBoundDottedCallChecker.fss` | siblings: R-777, walk's.
- under walk, a call that only a coercion makes fit counts a functional method that the object's `override` has replaced: 'Ambiguous coercion' at `m(O, k)`, for `T` with `m(self, x: Deg)` and `O extends T` with `override m(self, x: W)`, where `Deg extends W` and both take a `ZZ32` by coercion | implementation gap (walk) | `basic/traits.tex`, "Method Declarations" | `ProjectFortress/tests/XXXOverrideBesideCoercionWalk.fss` | siblings: R-694, R-1760. Compiled it runs (`compiler_tests/OverrideOfImportedTrait`).
- under walk, an object expression in a generic function lacks the functional methods of a generic trait that another component declares: 'Missing value: gtag in environment' at the call, for `taggedAt[\T extends Object\](t: T, k: String): G[\T\] = object extends G[\T\] gtag(self, n: ZZ32): String = k || n end` | implementation gap (walk) | `basic/expressions/object.tex`, "Object Expressions" | `ProjectFortress/tests/XXXObjectExpressionImportedTraitWalk.fss` | siblings: R-648. It runs in a function without static parameters, with a trait of the same component, and compiled. Read, not tried: `FTraitOrObjectOrGeneric.finishFunctionalMethods` looks for the name at the component's top level, where only a declaration or an expression without static parameters has put it.
- under walk, an object expression's functional method of an inherited name, at other parameters than the trait's, is not found by the expression's own methods: 'Failed to find any matching overload' at `size(self, k)`, for `object extends Pile size(self): ZZ32 = n; size(self, k: ZZ32): ZZ32 = k + n; grown(self, k: ZZ32): ZZ32 = size(self, k) end` | implementation gap (walk) | `basic/expressions/object.tex`, "Object Expressions" ("only with a name that is already declared by one of its supertraits") | `ProjectFortress/tests/XXXObjectExpressionFunctionalOverloadWalk.fss` | the row above. A declared object's runs, and so does this one compiled.

- under walk, a compound assignment to a tuple of left sides applies the operator to each pair of elements, a wrong answer without a word: `(a, b) += (10, 20)` with a `+` on pairs gives `11 22`, and compiled `21 12` | implementation gap (walk) | `basic/expressions/bindings.tex`, "Assignments" | `ProjectFortress/tests/XXXCompoundAssignTupleOperatorWalk.fss` | `DesugaringVisitor.forAssignment` takes the tuple apart before it applies the operator. With the repair, a program that has no `+` on tuples is refused, as it is compiled; walk runs such programs today.
- a generic functional method that overrides one of a trait with another number of static parameters stopped the checker, 'Number of args does not equal number of parameters in StaticTypeReplacer', and with as many in another order it was refused | FIXED, `f8247e02cd` | implementation gap (checker) | `basic/overloading.tex`, "Declarations with Static Parameters" | `ProjectFortress/compiler_tests/GenericTraitFunctionalMethodOverride.fss`
- under walk, an object expression lacked a static parameter that only it names, 'Missing type m', and each size that a type names | FIXED, `a2b3b228ce` | implementation gap (walk) | `basic/expressions/object.tex`, "Object Expressions" | `ProjectFortress/tests/ObjectExpressionStaticParametersWalk.fss` | siblings: R-665, R-693
- under walk, a compound assignment to a field evaluated its receiver twice | FIXED, `59ec8db63c` | implementation gap (walk) | `basic/expressions/bindings.tex`, "Assignments" | `ProjectFortress/tests/CompoundAssignReceiverOnceWalk.fss`

- `typecheck -out F P.fss` after a compile of `P` wrote the compile's finished tree, in which a call has no overloadings, and not the one that the command makes | FIXED, `12e7179e89` | implementation gap (tooling) | | `ComponentStoreJUTest`, `testATreeThatACommandWritesIsItsOwnAfterACompileToo` | `desugar -out` did the same since `1b706049d2`

**Not to be opened where `takes` lands too.** The defect behind this expected failure is ended by `takes`' `Signature`; the test passes there and is promoted (`0c975024fd` on `probe/together-2`):

- the compiled checker reads a constraint of a functional method's `where` clause, on its type's static parameter, as a bound of the method's own, where the call writes the method's static argument: `beside[\Plain\](Bag[\Word\](Word), Plain)` for `beside[\U extends Object\](self, u: U): String where { T extends Shown }` is refused, 'The static argument Plain does not satisfy the corresponding bound Shown.' | implementation gap (checker) | `basic/trait-parameters.tex`, "Where Clauses" | `ProjectFortress/compiler_tests/XXXFunctionalMethodWhereStaticArgument.fss` | siblings: R-1465; `XXXFunctionalMethodTypeConditionCompiled` on `probe/dispatch`. On `d1bbbfa4ca` too. Without the written argument it runs. Walk stops at the call of such a method, 'FTypeObject cannot be cast to class … SymbolicInstantiatedType' (R-870).

## Facts whose text changes

- **F-589:** new after "for a command that stops early, the phase, as `until TYPECHECK`": "Such a command takes a finished tree too, if one of the same settings is there, unless it writes its tree out with `-out`."
- **F-625:** both paths turn an object expression into a declaration of its own. Compiled, `ObjectExpressions` does it in two steps: a name and a header before the check, since the checker needs a type for `self`, and the declaration after it, since only then the types of the captured variables are known. A captured variable becomes a hidden value parameter. One that can change becomes a function that reads it and one that writes it, over the cell that the code generator makes for a captured variable. An exit becomes a function, and the `self` around it a parameter. `Shell.getObjExprDesugaring()` is set by `compile`, `link` and `build`.
- **F-256:** what it says of a dotted call holds for a use of a getter or a setter too, whose own clause was not read. In the check of an accessor's type against its field's, the accessor's clause holds. Tests: `XXXWhereBoundDottedCallChecker`, `AccessorTypeWhereBound`.
- **F-255:** an object expression has a type that it extends under a condition where the condition holds at its place (`ObjectExpressions`, `loaded`).
- **F-442:** for `OverloadingChecker.objectExpressions`, `STypesUtil.allMethodsOfObjectExpr` and `IndexBuilder.buildObjectExprIndex` read `ObjectExpressions.declaredIn`, whose objects `IndexBuilder` puts into the component's table, so that the checks of an object read them. Its three limits go (R-375, R-1846, R-1303).
- **F-469:** the types that a method leaves out, compiled: an object expression's method too. The sentence "a method with static parameters of its own, an object expression's method (R-405) and a local function are not read" loses its second item, and its test is `ObjectExpressionMethodTypesFromImplemented`.
- **The fact on value traits** (`traits.tex`, "Value Traits"; its limit names R-1312): the limit goes.
- **The fact on the glue classes** (its sentence "No object expression compiles (R-375)"): the sentence goes.

## Sentences of the skills that change

- `references/compiler.md`, "What the compiled path cannot compile yet", its first sentence: "The code generator has no case for `spawn` and an array literal, such as `[1 2 3]`."
- `references/compiler.md`, the point '... should be a subtype of the ...': its last sentence goes ("In an object expression, test the rule with a `typecheck` test, as …"). `XXXObjectExpressionGetterReturnType` stays as it is.
- `references/revival-changes.md`, "Write every parameter type": "A trait's or object's method also takes it" becomes "A method of a trait, an object or an object expression also takes it", and the sentence "The compiled checker refuses an object expression's untyped parameter, also where an inherited abstract method gives its type." goes.
- `references/sources.md`: the lines that give the sources of these, and the one that names `compiler_tests/XXXObjExprRungS`.
- `references/tests-writing.md`, "Writing an `XXX` test", and `references/sources.md` name `compiler_tests/XXXThrowInFunctionResultTuple.test` as the example of the key `run_err_contains`. It is a plain test now. `compiler_tests/XXXBoolParameterAsValueCompiled.test` has the key too.
- New, for `references/compiler.md`: "An object expression is compiled as an object: `ObjectExpressions` names it before the check and lifts it after. A message names it by its place, `object expression at 19:12`."

## The team's pieces that go, and where their ideas live on (P-210)

| piece | its idea | where it lives on |
|---|---|---|
| `IndexBuilder.buildObjectExprIndex` | an index for an object expression, "helpful" in "some circumstances", with their note that its functions should reach the component's own maps | `IndexBuilder`, over `ObjectExpressions.declaredIn`: they do now |
| `AbstractMethodChecker.checkObjectExpression`, `traceObjectExprMethods` | the check of the inherited abstract methods, switched off since "the typechecker needs for object expression types to have names" | `checkObjectDeclaration`, which reads it as an object |
| the comment in `Functionals` on the "bogosity" of `self` in an object expression | a naked method call is rewritten after the check, to work around `self` having the type of the supertraits alone | not needed: `self` has the expression's own type |
| `compiler/desugarer/ObjectExpressionVisitor.java`, gone since `9e6082f875` | the lifting | `ObjectExpressions.lifted`. Their container for a mutable variable lives on in the code generator's cell |

# The rung of a member's own condition: what the record takes over

"Before" is `a52f6e2279`, the two rungs above without their last three repairs. The code is `1dbb6f3c03`, walk's, and `1d117669b6`, the checker's, with the reader's five repairs, `04e9d2c4af` to `d2f64ac30f`.

The rung lands only together with `dispatch` and `probe/together-2`, with `programs/reader-where/together-2/class-plan-condition.patch` (`REPORT.md`, "The third rung"). So a draft row that these end is marked: it is not opened. "The base" is `d1bbbfa4ca`.

## Rows that end

| row | what holds now | test |
|---|---|---|
| R-773 | A member is checked without the conditions of the `extends` entries, unless its own `where` clause states them, and then it is there only where they hold. `lt` without a clause is refused at its body, 'No such method E.lt.' | `XXXCondExtendRefuseChecker`, 11 errors |
| R-1716 | The row's program is rightly refused: its coercion uses the condition and does not state it. With the clause it runs, on both paths, on `d1bbbfa4ca` too. That such a coercion does not apply where its clause fails comes with `takes`' third rung. | `XXXCondExtendRefuseChecker`; `CondExtendCoercionCompiled`, was `XXX…` |
| R-777 | Walk refuses the call, 'Method showIt is not applicable: its where clause requires String to extend Shows.' Beside the member an overload, or the method that it overrides, runs. | `tests/WhereBoundDottedCallWalk`, was `XXX…`; `tests/WhereBoundMemberWalk` |
| R-870 | The symbolic instance of a generic method leaves out a constraint on the trait's parameter, which the instance decides. | `tests/GenericMethodTraitWhereWalk`, was `XXX…` |
| R-1313 | A dotted generic method's own trait constraint is read, as a generic function's is. | `tests/WhereBoundOwnParamMethodCallWalk`, was `XXX…` |
| R-1538 | A boolean constraint is decided as a size condition is, on both paths: `f[\true\]()` for `f[\bool p\]() where { NOT p }` is refused, and a member or a type with such a condition is there where it holds. | `tests/BooleanConditionFunctionRefusedWalk`, `tests/BooleanConditionMethodRefusedWalk`, `tests/WhereBoundMemberWalk`; `XXXBooleanConditionRefusedCompiled`, `WhereBoundFunctionCompiled`, `WhereBoundMemberScope` |

## Rows that change

- **R-774** stays, on both paths. New for its notes: walk asks `object Silent extends Mid[\Plain\] end` for the abstract methods that `Mid[\E\]` has from a conditional entry which `Plain` does not meet ('does not define an abstract method declared in type Sized'). The compiled checker accepts it now. Its sibling R-773 has ended.
- **R-1393** (generic functional methods under walk): the call stops now with the condition, 'Method hf is not applicable: its where clause requires Ob to extend A.', where it stopped in the body before. Its test expects that (`tests/XXXGenericFunctionalMethodWhereAtCallWalk`).
- **R-342:** it also decides whether `tests/TraitConditionBesideGenericOperatorWalk` sees its refusal: on `d1bbbfa4ca` too, only the first run with an empty cache refuses.

## New rows, drafts

To be opened:

- under walk, two overloads of a type of which one is more specific than the other, or excludes it, only where its own `where` clause holds are refused at load, 'fails the Meet Rule': `how(self, a: Shape)` beside `how(self, a: T) where { T extends Shape }`, and in a generic object the dotted ones too | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/trait-parameters.tex`, "Where Clauses" | `ProjectFortress/tests/XXXWhereBoundMemberOrderWalk.fss` | the symbolic instance leaves out a constraint on the trait's parameter (`SingleFcn.createSymbolicInstantiation`). The checker accepts them. On the base too
- compiled, two overloads whose parameter types are the same at an instance where the `where` clause of one fails give that instance's class two methods of one name and descriptor, 'ClassFormatError: Duplicate method name': `told(a: Plain)` beside `told(a: T) where { T extends Shows }` at `T = Plain`, where `Shows` excludes `Plain` | NEGATIVE-VERIFIED | implementation gap (runtime) | the same | `ProjectFortress/compiler_tests/XXXWhereBoundOverloadDuplicateCompiled.fss` | the class loader writes a template's methods before the condition is decided. Walk refuses the program at load. The checker of the base refuses it too
- compiled, a call of an overloaded function with every argument at a type assumption passes over a declaration whose `where` clause the scope leaves open, and says nothing: `f(b asif Bag[\T\])` for `f(b: Any)` beside `f[\T\](b: Bag[\T\]) where { T extends Shows }` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/expressions/type-annotation.tex`, "Type Assumption" | `ProjectFortress/compiler_tests/XXXAsIfFunctionClauseCompiled.fss` | siblings: R-1251, R-1216. On the base too. `probe/together-2-asif` can end it before it opens
- compiled, a call at a type assumption is refused where the clause of a member of the assumed type names a static parameter that the scope leaves open: `(self asif Bag[\T\]).size()` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/expressions/type-annotation.tex`, "Type Assumption" | `ProjectFortress/compiler_tests/XXXAsIfConditionalMemberCompiled.fss`, `XXXAsIfConditionalOperatorCompiled.fss`, `XXXAsIfSizeConditionMemberCompiled.fss` | siblings: R-818, R-1217. Walk is right. `probe/together-2-asif` can end it before it opens

Not to be opened, since `probe/together-2` ends them:

- compiled, a member whose own `where` clause does not hold at an instance runs there in place of the method that it overrides: `Bag[\Plain\](Plain).size()` gives `bag`, not `sized`, for `size(): String where { T extends Shows } = "bag"` in `object Bag[\T\](x: T) extends Sized[\T\]`; the same with a size condition. On the base too. Ended by `8b549f6073` (`WhereBoundOverrideCompiled`, `XXX…` on this branch)
- compiled, of two overloads of which one is more specific only where its clause holds the less specific one runs, and says nothing, where the caller knows the argument at the wider type: `kind(a: V) where { V extends Shape }` in `Bag[\V\]` over an inherited `kind(a: Shape)`. Ended by `class-plan-condition.patch` (`WhereBoundMemberOrderCompiled`, `XXX…` on this branch)

Found and mended:

- an object was asked for the abstract methods of a trait that it extends at a type which breaks the condition of the trait's own `extends` entry: `object Untold extends Told[\String\]` for `trait Told[\E\] extends { Sized where { E extends A } }` | FIXED, `1d117669b6` | implementation gap (checker) | `basic/trait-parameters.tex`, "Where Clauses" | `ProjectFortress/compiler_tests/WhereBoundImplementsAbstract.fss`
- a member with a size condition counted as the body of an inherited abstract method at every size, and an inherited method was not found where the size condition of the one that overrides it fails | FIXED, `1d117669b6` | implementation gap (checker) | the same | `ProjectFortress/compiler_tests/XXXWhereClauseMemberImplementsAbstract.fss`, `WhereBoundImplementsAbstract.fss`
- under walk, a member whose own clause does not hold at an instance took the place of the inherited method there: a call was refused, or ran the member | FIXED, `1dbb6f3c03` | implementation gap (walk) | the same | `ProjectFortress/tests/WhereBoundMemberWalk.fss`
- under walk, a program refused inside an instantiation left `FTypeGeneric.instantiationDepth` raised, so later programs in the same JVM did not finish their functional methods | FIXED, `1dbb6f3c03` | test infrastructure | | none: `tests/XXXObjectExpressionImportedTraitWalk.fss` passed after such a program and fails alone

- under walk, a member with static parameters of its own, under a size condition that fails at an instance, stopped the program where the object was made, although the inherited method is there | FIXED, `04e9d2c4af` | implementation gap (walk) | the same | `ProjectFortress/tests/WhereBoundMemberWalk.fss`, `kind`
- the Return Type Rule read a functional method without its own clause and refused what it takes from a dotted one; and each call that a generic member with a clause and a more specific one both take was ambiguous, the second on the base too | FIXED, `1e78b5a8c8` | implementation gap (checker) | the same, and `advanced/overloading.tex` | `ProjectFortress/compiler_tests/WhereBoundMemberOverloads.fss`
- under walk, a call at a type assumption was refused where the clause of the assumed type's member fails, although the inherited method is there | FIXED, `c7b9d5da92` | implementation gap (walk) | `basic/expressions/type-annotation.tex`, "Type Assumption" | `ProjectFortress/tests/AsIfConditionalMemberWalk.fss`

## A decision not taken: two members of one signature under clauses that exclude each other

**The question.** May a type declare two members of one signature, if no instance has both?

```
object Bits[\nat b\]()
  size(): String where { b > 0 } = "some"
  size(): String where { b = 0 } = "none"
end
```

**Now** the checker refuses it, 'There are multiple declarations of size with the same parameter type', for size conditions and for trait constraints alike (`programs/reader-where/Complement.fss`, `ComplementT.fss`). So it is on the base, and no program runs wrongly. Walk runs both programs and gives each instance its own member. On the base it refused the second.

**The curator's decision on R-773 doesn't settle it.** It says where a member with a clause is there, and nothing of a second one beside it.

**The sources:**

| source | date | what it says |
|---|---|---|
| `Specification-1.0-frozen/appendices/internal-document.tex`, "`where` Clauses on Methods" | the team's, in git since 6 December 2011 | `IntegerValue` declares `opr /(self, other: IntegerValue[\neg,mag\])` twice: one `where { mag =/= 0 }` that answers a `RationalValue`, and one without a clause that answers an `ExtendedRationalValue`. `ExtendedIntegerValue` does the same. So the team sketched two declarations of one signature, told apart by a clause. But theirs don't exclude each other: where the clause holds, both are there, and the one with the clause is meant. And the clause is on the method's own static parameter. |
| `Specification/advanced/overloading.tex`, "Declarations with Static Parameters", the No Duplicates Rule | the revival's text of 2026, after the type group's papers of 2011 and 2019 | Two declarations "are not each applicable to every call to which the other is applicable". Read by the calls, the two `size` pass: neither takes a call of the other. The checker compares parameter types alone, and by these they are duplicates. |
| `Specification/basic/trait-parameters.tex`, "Where Clauses" | the revival's text of 31 December 2026 | A member whose clause is false doesn't exist at that instance. So no instance has both. It says nothing of the declarations in one type. |
| the papers under `Papers/` | 2010 to 2019 | no source text there has a `where` clause on a declaration |

**The ways:**

1. **Refuse, as now.** It keeps the current behaviour and costs nothing. The author writes one member with an `if` or a `typecase`, or an inherited method with one override under a clause. Walk would have to refuse the two as well, which it will when it runs the checker (P-12).
2. **Accept two whose clauses cannot both hold.** The checker has to show that two conditions exclude each other: for sizes by the evaluator's comparisons, for trait constraints by the exclusion of the bounds. The code generator has one method of a name and descriptor in a template class, so it has to give the two other names and choose at the run. The row on 'Duplicate method name' needs the same.
3. **Accept the team's pair too,** where the one with the clause is taken as the more specific. That changes what "more specific" means: today it is read from the parameter types alone.

Nothing in the library or in a gated program asks for 2 or 3.

## Decisions whose text changes

- **P-151:** its words "its members are checked with the condition holding", by the curator's decision on R-773.

## Facts whose text changes

- **F-255:** "The `extends` entry itself and every member are checked with the constraints holding" becomes "The `extends` entry itself is checked with the constraints holding. A member is checked without them, unless its own `where` clause states them (F-256)." The limit R-773 goes. "Inside a type the code generator reads the constraints as holding too" becomes "Inside a type the code generator reads the type's own `where` clause alone, as the checker does; the class that all instances share holds what the type has where every condition that can hold does (`Members.inside`)."
- **F-256:** new at its start: "A declaration whose `where` clause states a trait constraint or a size condition, a boolean one among them, on its type's static parameter is there only where that holds: a call finds none elsewhere, and it neither implements nor overrides there (`Members.stated`)." Its sentence "Walk runs a dotted call that breaks a method's condition (R-777)" goes. The limit stays for a condition that names a static parameter or a variable of the method itself.
- **F-446:** `checkWhere` is `EvalType.firstUnmetBound` now, which a dotted generic method's instance and a member's closure (`FunctionClosure.unmetCondition`) read too. The limits R-1313 and R-777 go.
- **F-547:** a member's size condition is read in `Members` too, not at the call alone. New beside the sizes: `SizeConditions` reads `bool` static parameters, so a boolean constraint is a size condition and is decided by the same evaluator.
- **F-392:** in its list of the bounds that the checker read the calling member with, "the conditions of its conditional `extends` entries" goes.

## Sentences of the skills that change

- `references/revival-changes.md`, "Static parameters, `where` clauses and sizes": the point on conditional extension ends "The type extends the parent only where the constraints hold." New after it: "a member is there at each instantiation, and is checked without the entry's condition. One that needs the condition states it in its own `where` clause, and is there only where it holds: `lt(o: Lst[\E\]): Boolean where { E extends Ord[\E\] } = a.lt(o.a)`. A field takes no clause: write a getter;". The point on R-777 and R-1313 goes.
- `references/sources.md`: the lines on these.

## The team's pieces that go

None. What goes is the revival's: `KindEnv.withExtendsConditions` (climb batch 18, rung X), `OverloadingChecker.memberWhere`, `Functionals.unmetWhere`, and walk's `FGenericFunction.checkWhere` (`compile-ladder/rung-walk-evaluator-where`).
