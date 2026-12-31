# Members, the methods rung: what the record takes over

`Members` is `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Members.scala`. A test without a folder is in `ProjectFortress/compiler_tests/`. "Before" is `d1bbbfa4ca`.

## Rows that end

| row | what holds now | test |
|---|---|---|
| R-367 | A union has the methods of the nearest types above all its arms. Its call compiles and runs. | `UnionReceiverMember`, was `XXXUnionMethodRungS` |
| R-694 | A declaration that the receiver has replaced is no candidate, also where numerals convert. | `OverrideBesideOwnNarrower`, `Wider.add(3, 4)` and `WiderOf[\S\].addTo(s, 4)` |
| R-1071 | `self` has the methods of the types that its trait comprises. The code generator casts to the listed type only where the trait has no method of the name. | `ComprisesSelfGetterCompiled`, was `XXX…` |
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
- **R-773** stays, for the curator's choice. The report has the evidence for way (a).
- **R-1852** stays. It is no question of membership: `self` has the listed type's functional method in the table, and the choice of the declaration refuses the call. It belongs to `takes`.
- **R-77, R-78** stay, by P-60.
- **R-1303, R-1846, R-375, R-597, R-1312**: the object expressions, the second rung.
- **R-1519** (walk) also stands for the new parts of `OperatorParameterMethods` and of the two `OprParam…` tests: walk stops at each call of an operator that is inherited so.

## New rows, drafts

- under walk, an object that overrides a generic method by a generic one with a wider bound is refused at load, 'Overloading of put …', though the `override` overrides it: `override put[\U\](x: Object, u: U): U` over `put[\U\](x: Fruit, u: U): Any` | implementation gap (walk) | `basic/traits.tex`, "Method Declarations" | `ProjectFortress/tests/XXXOverrideGenericByGenericWalk.fss` | siblings: R-1271, R-1289, R-1291. Compiled it runs (`compiler_tests/OverrideGenericMethodCompiled`).

- under walk, a type whose two static parameters bound each other, as `object Scale[\T extends Fruit, S extends T\](t: T, s: S) where { T extends S }`, overflows the stack at load where the bound has to tell two overloads apart: `FType.computeTransitiveExcludes` and `getExcludes` call each other without end | implementation gap (walk) | `basic/trait-parameters.tex`, "Where Clauses" | `ProjectFortress/tests/XXXMutualConstraintsOverloadWalk.fss` | siblings: R-1825. Compiled it runs.

## Facts whose text changes

- **F-88:** for `STypesUtil.providedAndOverridden` read `Members`, for `STypesUtil.takesAsMany` `Members.takesAsMany`. New: this one answer is read by the checks, by the calls and by the code generator.
- **F-226:** for `commonInheritedMethods` read `Members.dotted`, at a call, and `Members.inherited`, for what a trait's body sees. The latter leaves out the methods that the trait has replaced.
- **F-250:** for `AbstractMethodChecker.domainApart` read `Members.parameters`, which renames through `Signature.apart` once `takes` is in, and through `STypesUtil.ownStaticParamsApart` until then.
- **F-255:** for `STypesUtil.providedAndOverridden` read `Members`, for the sets of constraints in `OverloadingChecker.checkProvider` `Members.readings`. The limit R-1407 goes. New: `AbstractMethodChecker` reads the same sets.
- **F-267** goes. An object that defines the method under the actual operator's name implements it (R-1243).
- **F-386, F-377, F-392, F-553:** the limits R-1072, R-1071 and R-1093 go. For `CodeGen.intersectionMethodOwner` read `CodeGen.methodOwner` over `Members.types`.
- **F-391:** for `STypesUtil.gatherMethods` read `Members.of`.
- **F-408:** the third of the four steps goes, an `override` that decides a tie: a declaration that the receiver has replaced is not among the candidates (`DeclarationChoice.isThere` for a functional method, `Members.dotted` for a dotted one). So the limits R-1760 and R-1583 and the clause about "strictly narrower" go, and so does the last limit on `XXXOverrideReturnTypeTieNoValueCall`, which has one error now. `decideByOverride` is gone.
- **F-442:** for `STypesUtil.allMethodsOfObjectExpr` read `Members.ofExpression`.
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
