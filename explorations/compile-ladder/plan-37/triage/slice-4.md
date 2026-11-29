<!-- The open rows of the gap ledger's sections 5, "Overloading on the compiled path: checker and dispatch", 6, "Integer arithmetic", and 7, "Numerals, floats and comparisons", sorted by the size of their fix, for the batch that clears the small defects, 2026-11-29, by the brief `explorations/compile-ladder/plan-37/triage/brief.md`. Read at `f9d6b40514`; each small row's place checked in the code at that commit. -->

# Sections 5, 6 and 7 of the gap ledger, sorted by the size of the fix

The three sections hold 97 open rows (`ledger.py section TITLE`, statuses `NEGATIVE-VERIFIED`, `NEGATIVE-BOUNDED`, `CONTESTED`): 47 in section 5, 22 in section 6, 28 in section 7. Counts: small 11, medium 36, large 15, decision 17, goes 16, stale 2.

Paths: W walk, C the compiled path, B both. Line numbers in the "checked" cell are today's, at `f9d6b40514`. Walk probes were run from a scratch folder with the setup lines of `references/build-and-caches.md`.

## Section 5: Overloading on the compiled path

| row, subject | paths | class | fix; XXX test | checked in the code | row's text |
|---|---|---|---|---|---|
| 400, unfixed size in an arm's parameter type: checker drops the arm | B | medium | build the refusing candidate also where the inferred domain holds an inference variable (`Functionals.scala`, near `:257` of the row's commit); and walk's unbound `n` | | |
| 413, dispatched arm with a concrete generic bound: "Expecting a TypeArg", "Unable to read serialized data" | C | small | apply the measured six-line patch (`git show ab067d9b6^:explorations/compile-ladder/rung-size-runtime/probes/xxx-red-demo-fix.patch`): in `OverloadSet.generateRTTIfromStaticType` emit a size by `MethodInstantiater.sizeReference` and call the stem's RTTI factory (`CodeGen.stemFromId`, `Naming.stemClassToRTTIclass`); in `OverloadSet.isGeneric` take an `IntArg` holding an `IntRef` as generic. Tests `compiler_tests/XXXNatBoundDisp.test`, `XXXTypeBoundDisp.test` | `OverloadSet.java:1905-1923` (the throw "Expected TypeArg for RTTI generation" at `:1913`, the factory call by `jvmTypeDesc` at `:1917-1918`) and `:1940` ("Expecting a TypeArg when checking genericity"), unchanged from the patch's context; every helper the patch calls exists (`MethodInstantiater.java:157`, `Naming.java:1062`, `CodeGen.java:9109`, `NamingCzar.java:2018`). Promotes the two XXX tests | line numbers old (`:1873`, `:1850-1851`); now `:1905-1944` |
| 446, sized arm reached above its domain runs with no size | B | medium | refuse statically when any arm the argument can reach leaves a size unfixed (P-40's refusal read over all arms), `Functionals.scala` | | |
| 448, overloaded function as a value crashes `OverloadSet.join` | C | medium | `CodeGen.forFnRef` to build an overloaded function value whose arity comes from the arrow type, not `paramCount`; `XXXOverloadedFnValue.test` | | |
| 495, generic dotted methods' dispatch, renamed arms or `ZZ32` | C | large | PLAN phase 5, generic dotted methods' dispatch; `XXXDispatchMethodArmRungG.test` | | |
| 496, generic beside plain reached at `Any` | C | large | PLAN phase 5, a dispatcher that is a template and gets the static return type; `XXXGenericBesidePlainStatic.test` | | |
| 499, positional generic overloads | C | large | PLAN phase 5, beside 496 (review-queue item 159, closed); `XXXGenericPositionalBox.test` | | |
| 537, two generics with different bounds: "Unable to read serialized data" | C | large | PLAN phase 5 (`reviews/overloading-judgement.md` §3.7); `XXXOverloadTwoGenericBare.test` | | |
| 538, dispatched generic instantiated at the value's type | C | large | PLAN phase 5, the dispatcher receives the static return type; `XXXGenericInstanceUnfixed.test` | | |
| 545, top-level function beside functional methods over two closed traits | B | decision | which Meet Rule governs; the specification does not settle it (CONTESTED) | | |
| 546, Meet Rule's comprises case for generic declarations | C | large | `coversOverlap` extended to declarations with static parameters, outside the proof addendum's scope; `XXXComprisesMeetGenericFunctions.fss` | | |
| 547, checker's verdict depends on earlier components in one JVM | C | stale | | the row's own note: at `c124c6b65` `fortress junit` refuses `SkFnBetween` alone and after `CoverageReturnGood.test`, so the dependence no longer shows; the reproducer folder `climb-batch-N/merged-tests/` is gone (`ab067d9b6`), not rerun | claim no longer holds by its own note |
| 564, generic functional method of a generic trait: `NoSuchFieldError` | C | large | not traced; PLAN phase 5's list; `XXXGenericTraitGenericFunctionalMethod.test` | | |
| 565, wrapper class written twice, 'duplicate entry' | C | medium | give the overriding wrapper a distinct name in `CodeGen.functionalMethodWrapper` (`NamingCzar.genericMethodName`); `XXXGenericTraitFunctionalMethodOverride.test` | | |
| 570, object expressions not checked per provider | C | medium | visit object expressions in `OverloadingChecker`'s per-provider loop (`typeConses`); with 1097 and 1108; `XXXFunctionalMethodMeetObjectExpression.fss` | | |
| 594, generic functional method with `self` second: `NoSuchMethodError` | C | large | not located (first look: `CodeGen.functionalMethodWrapper`); `XXXGenericFunctionalMethodSelfSecond.test` | | |
| 682, `f(x: NatParamT)` beside `f[\nat n\](x: Nt[\n\])` refused | C | decision | review-queue item 30, way 4a (CONTESTED); `XXXNatOpenOverloadChecker.test` | | |
| 694, dotted call with numerals keeps an overridden declaration | C | medium | drop declarations that the receiver's `override` overrides before the coercion choice, in the checker's dotted-call resolution | | |
| 699, generic reached by dispatch whose parameter only the return type names: `VerifyError` | C | large | PLAN phase 5, with 538; `XXXGenericInstanceReturnOnly.test` | | |
| 713, walk refuses a pair the checker accepts by bounds | W | decision | Appendix I, "Passages not yet revised" (CONTESTED) | | |
| 724, object's generic functional method beside a plain one: `ClassCastException` | C | medium | `OverloadSet$ForTraitOrObject.getFunctionToCall` to handle a `FunctionalMethod` member; `XXXGenericFunctionalMethodBesidePlain.test` | | |
| 770, api trait and object below it both declare a functional method | C | medium | `ExportChecker` to match the object's member with the api's; untraced past `:791-850`; `XXXApiFunctionalMethodOfComprisedObject.test` | | |
| 786, generics with excluding bounds over `Box` | B | decision | which path moves (CONTESTED; P-26 points to the checker) | | |
| 789, 'V is not in the kind env' in place of 'Invalid overloading' | C | medium | find where the checker's overloading check loses the second declaration's kind environment; untraced | | |
| 803, solver recursion in `Formula.tImplies`/`primImp` | C | medium | a recursion guard on the `tImplies` path, as `forall`'s `stackLevel`; no plain program reaches it (NEGATIVE-BOUNDED) | | |
| 813, explicit import does not hide the on-demand one | C | medium | checker's `importsOnDemand` and the name binding both; the row shows a checker-only change moves the stop to the code generator; `XXXImportExplicitHidesOnDemand.test` | | |
| 814, `except { opr - }` leaves the operator imported | B | medium | disambiguator `TopLevelEnv` and checker `importsOnDemand` to compare operator names by text; `XXXImportExceptOperator.test` | | |
| 851, dispatcher reads arrow domains invariantly | C | decision | whether phase 5's dispatcher turns contravariance on (CONTESTED) | | |
| 853, specificity holds by a `Bottom` instance | C | medium | `subEDsolution` to solve to bounds (`toBounds`), then re-measure the one library's pairs | | |
| 871, `where` constraint not read as a bound by the overloading check | C | medium | read P-151's `where` bounds in the overloading check | | |
| 894, `checkFancyRule` refuses a generic function inside a functional method's domain | C | decision | whether the rule is the language's (CONTESTED; `reviews/popl2019-rules-map.md` §18) | | |
| 918, checker over the one library accepts a trait's `+` beside the library's array `+` | C | medium | the checker's cross-component overloading check of a program's functional method against an imported one | | |
| 1009, overloaded generic name as a value refused | C | medium | `instantiatedReference` for several declarations; behind it row 448 | | |
| 1037, generic diamond with a redeclared method refused | C | decision | which answer the traits chapter gives is not decided (the row's notes) | | |
| 1048, Return Type Rule refuses a tuple-of-objects domain | C | medium | `meetingInstances` (`OverloadingOracle.scala`) to read `T` against a tuple domain; `XXXOverloadReturnTupleDomain.test` | | |
| 1054, object's dotted method overloaded at a pair: `VerifyError` | C | medium | the dispatch method of `generateTopLevelOverloads` to unpack the tuple value for the pair arm; `XXXOverloadedMethodTupleParameterCompiled.test` | | |
| 1094, narrower return type in an object's redeclaration refused | C | medium | `toMethodArrows` to read the receiver as the declaring type for the override check; `XXXSelfTypedMethodNarrowedReturn`, `XXXComprisesDottedMethodNarrowedReturn` | | |
| 1097, object expression's getters not checked against the inherited | C | medium | with 570 | | |
| 1107, `override` under a conditional extension refused | C | medium | read the `where` condition when the overloading table takes `A`'s `f`; `XXXOverrideConditionalExtensionChecker.test` | | |
| 1108, `override` in an object expression not checked | C | medium | with 570 | | |
| 1113, field getter chosen by `min` over a partial order | C | decision | CONTESTED; no program shows a consequence | | |
| 1136, unit's own tie kept by place | C | medium | P-181: refuse 'Ambiguous call' in `Functionals.head`'s `ofThisUnit` branch; `XXXGenericTieImportedAmbiguous`; `GenericTieInUnitFirstByPlace.test` pins today's | | |
| 1141, compiled call dispatches only over one component's declarations | C | large | P-181's cross-component dispatch: checker and `CodeGen` overload sets over every visible declaration | | |
| 1142, two on-demand imports of one signature not refused | C | medium | No Duplicates over on-demand imports in the checker (P-181) | | |
| 1143, comprises-covered tie across components decided by file order | C | large | with 1141 | | |
| 1144, coercion choice follows identity hashes | C | medium | P-181: decide by the cover rule or refuse, in `CoercionOracle.scala:363-383` | | |
| 1145, error reported follows the first declaration by place | C | medium | report the decided declaration's error (`Functionals.scala:1019-1024`) | | |

## Section 6: Integer arithmetic

| row, subject | paths | class | fix; XXX test | checked in the code | row's text |
|---|---|---|---|---|---|
| 327, `ChooseTest3.fss` misses the ZZ64 boundary | C | small | bind the constant at `ZZ64`, `fastSlowBoundary: ZZ64 = 3037000500`, and call `verifyChoose(fastSlowBoundary+j, 2)`, as `library_tests/IntegerChoose2.fss:56`, `:115`; no XXX test, no gate runs the file | `ProjectFortress/library_tests/ChooseTest3.fss:125` holds `verifyChoose(3037000500+j, 2)`; the file is named by no `.test`. No test changes | too wide: under walk `j: ZZ32 = 1; 3037000500 + j` prints `3037000501` (probe at `f9d6b40514`), so only the compiled reading misses the boundary |
| 348, prelude's BOX/DOT spellings inverted | C | goes | P-38: the compiled tests respell them at the switch-over | | |
| 349, prelude has 8 of 25 checked getters | C | goes | P-37, switch-over | | |
| 350, `IntegerOverflow` carries no value | B | medium | pass the operands or result in the message on both paths: `Utility.makeFortressException` with a message in each native helper's throw, and walk's glue `overflow()` | | |
| 381, `ZZ32 LSHIFT` a `ZZ64` count differs by path | C | goes | P-38, switch-over | | |
| 383, `shift` declared under walk only | C | goes | P-38/P-69, switch-over; then `XXXShiftDeclRungI` promoted | | |
| 429, no unary ∔, + or ⊞ | B | decision | P-73 names the binary wrapping operators only; the unary forms wait for a decision (the row) | | |
| 431, `genZZ.perturb` shifts left | W | small | `Library/QuickCheck.fss:322`: `perturb(big(obj.asZZ64 LSHIFT 32), …)` becomes `perturb(obj RSHIFT 32, …)`; `ZZ` declares `RSHIFT(self, b: ZZ32): ZZ` (`Library/FortressLibrary.fsi:766`); no XXX test | the line is there at `:322`; the change reaches only a `ZZ` outside 32 bits; `tests/AnyGenPerturbOtherType.fss` perturbs by `ZZ32` values only, so no assert changes | |
| 441, compiled `ZZ32 ^` at a negative exponent | C | goes | P-38: the one library binds `intPower` | | |
| 500, three `property` lines on `shift` wrong | spec | decision | nothing settles the intended properties (the row); a change of the text's meaning takes a decision (`references/specification.md`, the revision form) | | |
| 501, GCD and LCM named idempotent | spec | decision | the repair is text ("on the natural numbers", `Specification/advanced-lib/algebraic-constraints.tex:1160`), but a change of the text's meaning takes the revision form and a decision or a brief's reason; none is on record | | |
| 523, compiled `ZZ32 ^` overflows unchecked | C | goes | P-38: the one library binds no `intExp` | | |
| 524, compiled `NN32 ^` saturates | C | goes | P-38, with a helper for walk's `NN32$Pow` that the compiled path runs (switch-over's natives) | | |
| 525, compiled `NN64 ^` adds | C | goes | P-38, with a helper for walk's `NN64 ^` (switch-over's natives) | | |
| 581, `(3).minimum` refused against the one library | C | stale | | `FORTRESS_LIBRARY=one bin/fortress typecheck` of a program printing `(3).minimum` and `(3).maximum`: rc 0, no error; the control with `(3).noSuchGetterHere`: 'NaturalNumeral[\1,10,3\] has no getter called noSuchGetterHere', 'File S4c.fss has 1 error.', rc 255 (at `f9d6b40514`) | wrong today, as its own notes say |
| 700, `LinearCongruential` wraps before `MOD` | W | medium | compute the step at `ZZ` and narrow back to `N`, generic over `N` (`Library/Random.fss:239`, `:245`); right at the library's own 2^48 | | |
| 792, `IntegerDivisionByZero` in the listing | spec | decision | CONTESTED; route of item 195 (`coordinator-work-2026-11-05.md`): the next edit of the chapter writes `DivisionByZero` | | |
| 797, no saturating operators in the one library | B | medium | P-73: a step of its own after the wrapping operators | | |
| 881, no `DIVREM`, `DIVMOD` | B | small | declare on `Integral[\I\]` in `Library/FortressLibrary.fsi` (near `:471-500`) and `.fss` (near `:752-795`): `opr DIVREM(self, b: I): (I, I) = (self DIV b, self REM b)`, `opr DIVMOD(self, b: I): (I, I) = ((self - self MOD b) DIV b, self MOD b)`; `tests/XXXDivRemDivModWalk.fss` | `Integral` declares `DIV`, `REM`, `MOD` abstract and gives bodies beside them (`DIVIDES` at `FortressLibrary.fss:783`); no `opr DIVREM` in `Library/` but the unloaded draft. Promotes the XXX test; the count stage must stay at 0; compiled half goes at the switch-over | |
| 887, `ZZ CHOOSE` answers 1 out of range | B | small | `simpleArbitraryPrecisionArith.choose`: return `BigInteger.ZERO` where `k < 0`, or `n >= 0` and `k > n`, and fix the comment at `:175`; negative `n` stays item 333's; `tests/XXXChooseZZOutOfRangeWalk.fss` | `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleArbitraryPrecisionArith.java:176-189`, bound by `Library/FortressLibrary.fss:1256-1257`; probe at `f9d6b40514`: `3 CHOOSE 5` and `5 CHOOSE -1` at `ZZ` print `1 1`. `compiler_tests/NativeHelperFamilyDivisorsCompiled.fss:273-279` asserts in-range values only, unchanged | cites `interpreter/glue/prim/BigNum.java`, which no longer exists; walk binds the helper now |
| 905, Appendix I cites library apis by line | spec | small | cite each declaration by name in `Specification/appendices/changes.tex`; Appendix I is the revival's own text, so no revision entry | the line citations of `Library/FortressLibrary.fsi` stand at `:1636`, `:1671`, `:1808`, `:1921`, `:1962`, `:2823`; more by line for `CompilerLibrary.fsi` (`:1312`, `:1425`, `:4785`), `CompilerBuiltin.fsi/.fss` (`:2827`, `:2896`, `:3927`, `:5203`), `FortressBuiltin` (`:2822`, `:3923`), `NatReflect.fss` `:1651`, `List.fsi` `:1662`, `CompilerAlgebra.fsi` `:4505` (`grep -n nolinkurl{Library\|LibraryBuiltin`). No test | too narrow: more than nine places, and its `changes.tex` lines are old |
| 1115, `ZZ` presented as a trait | spec | medium | rewrite the chapter's `trait ZZ` to `value object` under P-178, with the revision form's Appendix I entry and callout (`Specification/basic-lib/basic-integers.tex:16`, `:106`, `:229`), and `booleans.tex` alike | | |

## Section 7: Numerals, floats and comparisons

| row, subject | paths | class | fix; XXX test | checked in the code | row's text |
|---|---|---|---|---|---|
| 94, `pi` only in `Constants` | B | large | the specification's `RationalValueTimesPi` object is not designed in the library | | |
| 95, no `∞` object | B | large | the specification's infinity object, its syntax and operators | | |
| 140, `strToFloat` mis-parses a sign, overflows | W | small | in `strToFloat` (`Library/FortressLibrary.fss:4861-4867`) strip and remember a leading `-`, and sum at `ZZ` (`ten: ZZ`, `SUM[\ZZ\]`) so a long mantissa does not overflow; no XXX test | the body is there, "Quick and dirty implementation", `SUM[\ZZ32\]` over every character; probe at `f9d6b40514`: `strToFloat("-1.5")` prints `-28.5`. `tests/FlatTowerRungF.fss:128` asserts `"3.25 : RR64"`, unchanged if the result stays `RR64` | lines old (`:4606-4611`); now `:4861-4867` |
| 330, float `floor`/`ceiling`/brackets types | B | goes | P-68's rung after the switch-over | | |
| 440, `QQ` 0/0 equal to itself | W | medium | `QQ`'s `=` false at 0/0 (`Library/FortressLibrary.fss:597-598` of the row's commit), and `MIN`, `MAX`, `MINMAX`, `MINNUM`, `MAXNUM`, which find 0/0 by `=`, rewritten; the team's comment says the opposite, P-154 says 0/0 compares with nothing; `tests/XXXRationalUnorderedRungP.fss` | | |
| 456, `LessThan`/`GreaterThan` `CMP` answer the converse | W | small | `Library/FortressLibrary.fss:187`: `LessThan`'s `CMP(self, other: TotalComparison)` answers `LessThan`; `:199`: `GreaterThan`'s answers `GreaterThan`; no XXX test (a plain test pins today's) | both lines there at `f9d6b40514`; probe: `LessThan < EqualTo` `true`, `LessThan CMP EqualTo` `GreaterThan`. Changes `tests/ExclusionRemainderRungH.fss:24`, `:25`, `:29`, `:30`, `:55` (five asserts); `LibraryMeetDeclarations.fss:31-32` (equal cases) unchanged | |
| 457, total comparison `LEXICO Unordered` | W | small | in `TotalComparison` (`Library/FortressLibrary.fss:160-182`) add `opr LEXICO(self, other: Unordered): Comparison = self`, and in `EqualTo` (`:207-216`) `opr LEXICO(self, other: Unordered): Comparison = other`, and their api lines; `tests/XXXLexicoUnorderedRungH.fss` | only `Comparison`'s `LEXICO(self, other: Comparison) = Unordered` (`:139`) applies today; `TotalComparison` has `LEXICO` at `TotalComparison` and thunks (`:177-179`); probe: `LessThan LEXICO Unordered` prints `Unordered`. Promotes the XXX test; `ExclusionRemainderRungH.fss:39` (`EqualTo LEXICO Unordered` is `Unordered`) unchanged | |
| 462, total comparison against `Unordered` differs by path | B | decision | which governs is undecided (the row); the prelude goes at the switch-over | | |
| 528, prelude `RR32 =` overflows the stack | C | goes | P-37, switch-over | | |
| 529, prelude `RR32` arithmetic answers `RR64` | C | goes | switch-over | | |
| 579, brackets and `round` of a `ZZ32` against the one library | C | small | state in `Integral`'s api (`Library/FortressLibrary.fsi`, the trait at `:471`) the three that its component declares: `opr |\self/|: I`, `opr |/self\|: I`, `round(self): I`; no XXX test | the component's `Integral` declares them at `FortressLibrary.fss:792-794`; the api's `Integral` (`:471-500`) does not. The count stage of `FortressLibrary` must stay at 0 | lines old (`:725-727`, `:449`) |
| 795, `QQ` `floor`/`ceiling` | W | goes | P-54's step after the switch-over | | |
| 863, float division by zero: NaN or infinity | B | decision | which clause governs (CONTESTED) | | |
| 880, `nextUp(-0.0)` | B | decision | which reading governs (CONTESTED) | | |
| 908, prelude `===` on floats by `=` | C | goes | P-38/P-167, switch-over | | |
| 956, fold leaves an expression where no operator is written | B | medium | `IntegerLiteralFoldingVisitor` to make its own operator reference for prefix minus and `/`; `tests/XXXNumeralFoldNoPrefixMinusWalk.fss` | | |
| 957, numeral at a generic place coerced at each evaluation | C | medium | a static field per instantiation, filled at class load (`CodeGen.numeralCoercionSiteDesc`); `XXXNumeralGenericPlaceCompiled.test` | | |
| 963, numeral `typecase` selector keeps its numeral type | C | medium | give the selector its default in `Misc.scala`'s `typecase` case; changes `XXX5r.test` and `XXXPatternMatchingc.test` (then row 964); `XXXNumeralTypecaseSelector.test` | | |
| 980, radix-point numeral rounding to infinity at its default | B | decision | whether the default refuses it (CONTESTED, the curator's) | | |
| 1000, `RR64`'s `round` only in the component | W | goes | P-68's rung (row 330) | | |
| 1016, walk converts a numeral beside an `Any` value by its run-time type | W | goes | P-12/P-59: walk runs the checker after the switch-over | | |
| 1017, numeral beside an unbounded type parameter | B | medium | both paths read the declared `T`, not the instance (`Functionals.scala` `open`, `OverloadedFunction.belowByNumerals`); `tests/XXXNumeralBesideTypeParameterWalk.fss` | | |
| 1059, prelude has no `=/=` on floats | C | goes | P-37, switch-over | | |
| 1092, `RR32` has no `exp`, `log`, trig | B | medium | declare them on `RR32` with float natives that both paths run | | |
| 1131, numeral at another component's type not refused statically | C | large | a refusal that needs the other component's lifted coercions, which the row says would hang on compile order | | |
| 1132, coercion's number at a call resolved as `ZZ` | C | large | check the coercion body at each numeral's instance (design limit) | | |
| 1135, walk loads a numeral type as a bound or a `typecase` arm | W | small | in `BuildEnvironments.checkNumeralTypesWritten` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildEnvironments.java:1212-1261`) add `forStaticParam`, refusing each type of its `extendsClause`, and `forTypecaseClause`, refusing in its `matchType`, both by `refuseNumeralTypesIn`; `tests/XXXNumeralTypeBoundWalk.fss`, `XXXNumeralTypeTypecaseWalk.fss` | the visitor holds `forTraitTypeWhere`, `forTypeArg`, `forTraitDecl`, `forFnHeader`, `forLValue`, `forObjectDecl` and no other; `StaticParam.extendsClause` and `TypecaseClause.matchType` are fields (`astgen/Fortress.ast:1545`, `:1664`). Promotes both XXX tests; the refusal tests `NumeralTypeWrittenWalk`, `NumeralTypeExtendedWalk` unchanged | |
| 1148, numeral coercions call methods | B | decision | P-174 allows no method in a coercion's body, and `AnyIntegral`'s coercion needs one; rung N kept them (D10) | | |

## The small rows, by the file that their fix edits

- `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`: 413.
- `ProjectFortress/library_tests/ChooseTest3.fss`: 327.
- `Library/QuickCheck.fss`: 431.
- `Library/FortressLibrary.fss` and `Library/FortressLibrary.fsi`: 881 (`Integral`), 457 (`TotalComparison`, `EqualTo`).
- `Library/FortressLibrary.fss`: 140 (`strToFloat`), 456 (`LessThan`, `GreaterThan`).
- `Library/FortressLibrary.fsi`: 579 (`Integral`'s api).
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleArbitraryPrecisionArith.java`: 887.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildEnvironments.java`: 1135.
- `Specification/appendices/changes.tex`: 905.

## The stale rows

- 547: by its own note, at `c124c6b65` the checker refuses `SkFnBetween` alone and after `CoverageReturnGood.test` in one JVM, so its verdict no longer depends on the order; the reproducer folder was removed at `ab067d9b6`, so it was not rerun.
- 581: at `f9d6b40514`, `FORTRESS_LIBRARY=one bin/fortress typecheck` of a program printing `(3).minimum` and `(3).maximum` exits 0 with no error, where the same program with `(3).noSuchGetterHere` is refused, 'NaturalNumeral[\1,10,3\] has no getter called noSuchGetterHere'.

## The rows whose text is wrong or too wide

- 327: under walk the line reaches the boundary (`3037000500 + j` for a `ZZ32` `j` prints `3037000501`); only the compiled reading stops.
- 413: its `OverloadSet.java` lines are old; the two sites are now `:1905-1944`.
- 547: its claim no longer holds, by its own notes.
- 581: its claim is false today.
- 579: its lines are old: the component's `Integral` declares the three at `FortressLibrary.fss:792-794`, the api's `Integral` is at `:471`.
- 140: `strToFloat` is now `Library/FortressLibrary.fss:4861-4867`.
- 887: it cites `interpreter/glue/prim/BigNum.java`, which no longer exists; walk binds `simpleArbitraryPrecisionArith.choose` itself.
- 905: too narrow: Appendix I cites by line more files than `FortressLibrary.fsi`, and more than nine places; its `changes.tex` lines are old.
