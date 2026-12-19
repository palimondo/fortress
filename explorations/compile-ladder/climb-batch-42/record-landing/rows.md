<!-- The record-landing workflow's evidence of the gap ledger: each row that cc98657cc..bde02a523 opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- closed as FIXED: 18, 444, 675, 1073, 1113, 1440, 1477, 1490, 1493, 1496, 1497, 1499, 1500, 1515, 1517, 1518, 1521, 1522, 1523, 1524, 1525, 1531, 1534
- noted: 735, 1048, 1071, 1313, 1336, 1366, 1368, 1501, 1511, 1512, 1516
- rewritten: 764
- opened: 1536, 1537, 1538, 1539, 1540, 1541, 1542, 1543, 1544, 1545, 1546, 1547, 1548, 1549, 1550, 1551, 1552, 1553, 1554, 1555

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 18, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: a `type` alias stops its component on both paths: `type Idx = ZZ32` at top level gives `** bug! Not yet implemented: TypeAlias`, though the …
- Claim at the base: a `type` alias stops its component on both paths: `type Idx = ZZ32` at top level gives `** bug! Not yet implemented: TypeAlias`, though the specification defines aliases
- Reproducer: `ProjectFortress/tests/TypeAliasExpansion.fss`
- Notes now: fixed `cab4f642e`; with TypeAliasImported, TypeAliasRecursiveRefused, TypeAliasOverloadRefused, ExportTypeAliasMissing, ExportTypeAliasDiffers, DoubleStruckNumberAliases and one_library_tests/ExportTypeAliasSame; the where-clause alias is R-1537, the comparison as text R-1536; full text: history, R-18
- The notes gained: fixed `cab4f642e`; with TypeAliasImported, TypeAliasRecursiveRefused, TypeAliasOverloadRefused, ExportTypeAliasMissing, ExportTypeAliasDiffers, DoubleStruckNumberAliases and one_library_tests/ExportTypeAliasSame; the where-clause alias is R-1537, the comparison as text R-1536; full text: history, R-18; they lost: The index builder that both paths run refuses the declaration (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/IndexBuilder.scala:187`); the checker's expansion of an alias is written but unreachable (`TypeAnalyzer.scala:716` at 0b8ac2c5c9, `TypeAliasIndex`). Walk, `typecheck` and `compile` on `type Idx = ZZ32`: `** bug! Not yet implemented: TypeAlias at …:8.1` (`explorations/aliase...

## Row 444, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, an overloading of a dotted method across inheritance that the Meet Rule refuses is accepted and dispatched: `m(x: ZZ32)` in `trait Tm` …
- Claim at the base: under walk, an overloading of a dotted method across inheritance that the Meet Rule refuses is accepted and dispatched: `m(x: ZZ32)` in `trait Tm` beside `m(x: Any)` in `object Om extends Tm` prints 1 and 2
- Reproducer: `ProjectFortress/tests/DottedMethodMeetOwnWiderWalk.fss`
- Notes now: fixed `5456aba7e`; full text: history, R-444
- The notes gained: fixed `5456aba7e`;; they lost: siblings: R-544, R-735. `Om` provides no `m` for `(Om, ZZ32)`, and neither `(Om, Any)` nor `(Tm, ZZ32)` is below the other. At d90e35fd11 the reproducer prints `T.m(x: ZZ32)` under walk; both libraries refuse, 'Invalid overloading of m in object O'. So with a size on `Tm`'s `m`, at c124c6b65. One `OverloadedMethod` compares an object's inherited and own `m` without the receiver (`interpreter/ev...

## Row 675, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: the compiled class loader makes a size computed at instantiation beyond its kind: with `prev[\nat k\](): ZZ64 = sz64[\k - 1\](Box[\k - 1\](0))`, …
- Claim at the base: the compiled class loader makes a size computed at instantiation beyond its kind: with `prev[\nat k\](): ZZ64 = sz64[\k - 1\](Box[\k - 1\](0))`, `prev[\0\]()` answers -1, where walk refuses a `nat` below 0 when it binds it
- Reproducer: `ProjectFortress/compiler_tests/NatArithBeyondRun.test`
- Notes now: fixed `5ef54866a`; the class loader refuses an instance whose size is outside its kind, 'the static argument -1 is out of range for a nat parameter'; full text: history, R-675
- The notes gained: fixed `5ef54866a`; the class loader refuses an instance whose size is outside its kind, 'the static argument -1 is out of range for a nat parameter'; full text: history, R-675; they lost: siblings: R-962. `Naming.foldSize` (`runtimeSystem/Naming.java:1238-1257` at c124c6b65) computes exactly and checks no kind: a `nat` and an `int` share one spelling, `Naming.XL_INTNAT` (`compiler/NamingCzar.java:1951`). The checker checks a size folded from numerals (`XXXNatArithRangeChecker`) but not one computed from static parameters. The test asserts today's value, red on a fix. Above 42949...

## Row 735, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk an object that inherits two dotted declarations of one signature from sibling traits keeps the one of the first trait in its extends clause: two bodies run that one's, and an abstract one beside a body is refused or runs the body by the order
- Reproducer: `ProjectFortress/tests/XXXDottedMethodMeetInheritedWalk.fss`
- Notes now: siblings: 444, 572. Methods keyed by signature (`interpreter/evaluator/values/Constructor.java:182-183`), the first met kept (`putIfAbsent`, `:846-859`), by the extends order: `m()` "a" in `A`, "b" in `B`: `{ A, B }` prints `a`, `{ B, A }` `b`; with `A`'s abstract, `{ B, A }` runs `b`, `{ A, B }` is refused. The checker refuses all four. The test: `{ B, A }`, `A` abstract. Two inherited getters alike: walk prints 'binder shape side' where the checker refuses the pair (`compile-ladder/plan-42/probes/getter-method-checking/GmBinderGetterRun.fss`). `DelegatedIndexed`'s `size` (`Library/FortressLibrary.fss:2101`) wins over `Sized`'s (`compile-ladder/rung-export-last/SKEPTIC.md`, `SkMix2`).
- The notes gained: (`interpreter/evaluator/values/Constructor.java:182-183`), the first met kept (`putIfAbsent`, `:846-859`), by the extends order: `m()` "a" in `A`, "b" in `B`: `{ A, B }` prints `a`, `{ B, A }` `b`; with `A`'s abstract, `{ B, A }` runs `b`, `{ A, B }` is refused. The checker refuses all four. The test: `{ B, A }`, `A` abstract. Two inherited getters alike: walk prints 'binder shape side' where the checker refuses the pair (`compile-ladder/plan-42/probes/getter-method-checking/GmBinderGetterRun.fss`). `DelegatedIndexed`'s `size` (`Library/FortressLibrary.fss:2101`) wins over `Sized`'s (`compile-ladder/rung-export-last/SKEPTIC.md`, `SkMix2`).; they lost: (`interpreter/evaluator/values/Constructor.java:182-183`) and the first met is kept (`putIfAbsent`, `:846-859`), by the extends order: `m()` "a" in `A`, "b" in `B`: `extends { A, B }` prints `a`, `{ B, A }` `b`; with `A`'s abstract, `{ B, A }` runs `b`, `{ A, B }` is refused. The checker refuses all four, 'Invalid overloading of m in trait O'. The test: `{ B, A }`, `A` abstract. `DelegatedIndex...

## Row 764, rewritten (claim, notes)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker stops on a `bool` static argument at a method call, 'ClassCastException: TraitType cannot be cast to BoolExpr': a method's own `bool` parameter written at the call, `O.unflag[\true\](Flag[\true\](7))`, and a receiver's, `f.isOn()` for `f: Flag[\true\]`
- Claim at the base: the compiled checker stops on a method's own `bool` static parameter written at the call, 'ClassCastException: TraitType cannot be cast to BoolExpr': `O.unflag[\true\](Flag[\true\](7))` for `unflag[\bool b\](f: Flag[\b\])` in `object O`
- Reproducer: `ProjectFortress/compiler_tests/XXXBoolStaticArgMethodWritten.test`
- Notes now: siblings: R-307, R-761, R-763. `FnNameInfo.normalizedSchema` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/FnNameInfo.java:185-206` at c124c6b65), called from `Functionals.checkExprFunctionals` (`scala_src/typechecker/impls/Functionals.scala:1735`), replaces each static parameter by `boundsFor`, a type argument for a `bool` one (`FnNameInfo.java:168-182`), so a `BoolRef` becomes a `TraitType` (`compiler/typechecker/StaticTypeReplacer.java:121-131`). A generic function's written `[\true\]` passes (R-763). The receiver's case, `isOn(): Boolean = b` in `object Flag[\bool b\]()`, one library, alias or not: `explorations/compile-ladder/plan-42/probes/type-aliases/AliasBoolParam.fss`.
- The notes gained: one (`FnNameInfo.java:168-182`), so a `BoolRef` becomes a `TraitType` (`compiler/typechecker/StaticTypeReplacer.java:121-131`). A generic function's written `[\true\]` passes (R-763). The receiver's case, `isOn(): Boolean = b` in `object Flag[\bool b\]()`, one library, alias or not: `explorations/compile-ladder/plan-42/probes/type-aliases/AliasBoolParam.fss`.; they lost: parameter (`FnNameInfo.java:168-182`), so the `BoolRef` `b` in `Flag[\b\]` becomes a `TraitType` (`compiler/typechecker/StaticTypeReplacer.java:121-131`). A generic function's written `[\true\]` passes the checker (763).

## Row 1048, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker's Return Type Rule refuses a generic declaration beside a plain one whose domain is a tuple of object types, a pair the rule accepts: `ident[\T\](x: T): T` beside `ident(x: (Circle, Circle)): (Circle, Circle)`, `Circle` an object
- Reproducer: `ProjectFortress/compiler_tests/XXXOverloadReturnTupleDomain.test`
- Notes now: siblings: R-542, R-853. Refused: 'the return type of (Circle, Circle)->(Circle, Circle) ...'. Every instance that takes a `(Circle, Circle)` has `T` at or above it. `meetingInstances` (`ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala:140` at f145926e3b) reads `T` as its union with an object type only where both domains have as many positions. Walk loads and runs the pair. An arrow type is not such a case (R-1049). Two parameters alike: `swap[\T\](x: T): T` beside `swap(x: Pt, y: Pt): (Pt, Pt)` (`tests/GenericReturnRuleHoldsWalk.fss`, typecheck at ed663e994f); walk loads it.
- The notes gained: Two parameters alike: `swap[\T\](x: T): T` beside `swap(x: Pt, y: Pt): (Pt, Pt)` (`tests/GenericReturnRuleHoldsWalk.fss`, typecheck at ed663e994f); walk loads it.

## Row 1071, noted

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a getter of the listed type read on `self` in a trait with a `comprises` clause: `den(): ZZ32 = self.d` in `trait Q comprises { R }`, `d` a field of `R`, is refused, '(Q & {R}) has no getter called d'; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXComprisesSelfGetterCompiled.test`
- Notes now: siblings: R-540, R-1051. `self` there has the type `Q ∩ R` (`basic/expressions/var-ref.tex`, "Identifier References"), which equals the named type `R`, and the checker types it as `Q & {R}`, on which `SFieldRef` finds no getter `d` (`scala_src/typechecker/impls/Misc.scala:346-354`, at `1609258002`). Climb batch 31's rung K met it (its REPORT.md, program C) and recorded no row. The same for a conditional of self's type, `(if c then R(0, 7) else self end).d`. Walk prints 2. Workaround: bind `self` at the listed type first, `r: R = self`, and read `r.d`. A method of `R` on `self` is refused alike, 'No such method (Q & {R}).mm.', by the shared lookup (the getter probe's `GmComprisesSelf.fss`).
- The notes gained: A method of `R` on `self` is refused alike, 'No such method (Q & {R}).mm.', by the shared lookup (the getter probe's `GmComprisesSelf.fss`).

## Row 1073, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts an object that inherits two getters of one name from sibling traits, `getter side(): String` in `Shape` and `getter …
- Claim at the base: the compiled checker accepts an object that inherits two getters of one name from sibling traits, `getter side(): String` in `Shape` and `getter side(): ZZ32` in `Marked`, where it refuses two dotted methods `m(): String` so inherited, 'Invalid overloading of m in object'
- Reproducer: `ProjectFortress/compiler_tests/XXXGetterSetterMeetRuleInherited.test`
- Notes now: fixed `0b73ed09d`; toMethodArrows reads getters and setters as dotted methods, getterArrow deleted; walk's half is R-735's case; full text: history, R-1073
- The notes gained: fixed `0b73ed09d`; toMethodArrows reads getters and setters as dotted methods, getterArrow deleted; walk's half is R-735's case; full text: history, R-1073; they lost: siblings: R-735, R-540. `fortress compile` of `object BothShape extends { Shape, Marked } end` exits 0; the same program's `object PandQ extends { P, Q } end` over two `m(): String = ...` is refused, 'Invalid overloading of m in object PandQ'. Walk runs it too. In a `typecase` arm `s': Marked` over `s: Shape`, `"binder " \|\| s'.side` prints 'binder shape side' under walk (R-735's order of the...

## Row 1113, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker takes a field's getter, or its setter, by `min(Ordering.fromLessThan(smaller))` over the subtyping of their self types, a partial …
- Claim at the base: the compiled checker takes a field's getter, or its setter, by `min(Ordering.fromLessThan(smaller))` over the subtyping of their self types, a partial order, so where two of them have unrelated self types the one taken, and the field's type, follows the order of their list
- Reproducer: `ProjectFortress/compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.test`
- Notes now: fixed `0b73ed09d`; the setter half by ProjectFortress/compiler_tests/SetterTwoBoundsOneApplies.test; a read and an assignment judged as dotted calls (checkDottedCall), getGetterType, getSetterType and smaller deleted; full text: history, R-1113
- The notes gained: fixed `0b73ed09d`; the setter half by ProjectFortress/compiler_tests/SetterTwoBoundsOneApplies.test; a read and an assignment judged as dotted calls (checkDottedCall), getGetterType, getSetterType and smaller deleted; full text: history, R-1113; they lost: siblings: R-935. The test, at eb486e094: with `fld: ZZ32` in `trait A` and `fld: String` in `trait B`, `x.fld` returned at `ZZ32` compiles for `X extends { A, B }` and is refused for `{ B, A }`. Getters are taken at `scala_src/typechecker/impls/Common.scala:69`, setters at `:82` (e03ad90feb); `min` is a fold. A run, at 2a995cfa23: with `v(): Dog` in `A`, `v(): Animal` in `B`, `tag(x.v)` is reif...

## Row 1313, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a dotted call of a generic method runs where its argument breaks the method's own `where` clause: `Holder.m(Ob)` gives `1` for `m[\T\](x: T): ZZ32 where { T extends A } = 1` in `object Holder` and `object Ob extends B`
- Reproducer: `ProjectFortress/tests/XXXWhereBoundOwnParamMethodCallWalk.fss`
- Notes now: siblings: R-1256, R-777. The same for a generic object's method, `Hold[\ZZ32\](0).m(Ob)`, and on the base, bec5d583c4. A generic method's instance factory binds its static arguments and reads no `where` clause (`GenericMethod.Factory.make`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/GenericMethod.java:67-79`, at 8243ae9b71), where a generic function's refuses such an instance, 'Ob must subtype A' (`FGenericFunction.checkWhere`, R-1256). The compiled checker refuses the call: '[\T extends A\]T->ZZ32 is not applicable to an argument of type Ob.' Workaround: bound the parameter in the method's header. The factory now decides size conditions, not trait constraints.
- The notes gained: The factory now decides size conditions, not trait constraints.

## Row 1336, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: on the compiled path, inside an object, a naked call of the name of one of its dotted methods runs the top-level function of that name, which the method shadows: `pick(x, k, 100)` in `O`'s `pick(x: ZZ32)` prints PASS; walk calls the method and stops, 'Unification error ... got arg (1,5,100)'
- Reproducer: explorations/compile-ladder/plan-39/probes/static-hyperparameters/ShpShadow.fss
- Notes now: siblings: 1511. A dotted method declared in an object shadows a top-level function of its name within the object (`basic/declarations.tex`, "Reach and Scope of Declarations"), and a call without a receiver there is a naked method invocation (`basic/expressions/function-calls.tex`), so the call is a static error of arity. The checker accepts it and the code runs the top-level `pick`; not traced. Where both fit, it refuses the valid call as ambiguous (explorations/compile-ladder/rung-tests-dispatch-edge-suite/probes/DottedOwnBesideShadowed.fss, at cc98657cc4). Walk's answer is the rule's. Workaround: give the method and the function different names.
- The notes gained: siblings: 1511. A dotted method declared in an object shadows a top-level function of its name within the object (`basic/declarations.tex`, "Reach and Scope of Declarations"), and a call without a receiver there is a naked method invocation (`basic/expressions/function-calls.tex`), so the call is a static error of arity. The checker accepts it and the code runs the top-level `pick`; not traced. Where both fit, it refuses the valid call as ambiguous (explorations/compile-ladder/rung-tests-dispatch-edge-suite/probes/DottedOwnBesideShadowed.fss, at cc98657cc4). Walk's answer is the rule's.; they lost: A dotted method declared in an object shadows a top-level function of its name within the object (`basic/declarations.tex`, "Reach and Scope of Declarations"; `advanced/overloading.tex`, "Principles of Overloading"), and a call without a receiver there is a naked method invocation (`basic/expressions/function-calls.tex`), so the call is a static error of arity. The checker accepts it and the co...

## Row 1366, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker crashes, 'ClassCastException: NamedOp cannot be cast to Id', comparing a declaration whose type has an `opr` static parameter: `pick[\opr ODOT\](x: OpBox[\ODOT\])` beside `pick(x: Shape)`, or an object `OpBox[\opr ODOT\]` with a trait's method
- Reproducer: ProjectFortress/compiler_tests/XXXOprArmDispatch.test
- Notes now: siblings: R-366, R-1157. Four sites read the parameter's name as an `Id`: `SNodeUtil.alphaRenameTypeSchema` (`scala_src/useful/SNodeUtil.scala:197`) and the inference variables of `TypeSchemaAnalyzer` (`scala_src/types/TypeSchemaAnalyzer.scala:353`, `:375`, `:497`), at 921b98d2b6. With the first renamed as an operator name and the others skipping it, in a scratch build, the checker refuses the valid pair by the Return Type Rule: 'the return type of [\opr ODOT\]OpBox[\ODOT\]->OpBox[\ODOT\] ... should be a subtype of the return type of Shape->Shape'. Walk runs both forms, its dispatch apart (R-1367). So does an `opr`-generic object's functional method beside a top-level operator of its name.
- The notes gained: So does an `opr`-generic object's functional method beside a top-level operator of its name.

## Row 1368, noted

- Section: 9. Arrays, vectors and matrices. Status: FIXED. Class: implementation gap (codegen).
- Claim: compiled, a dotted call at a pair's elements on a generic trait that an object instantiates at the pair dies, 'NoSuchMethodError: … …
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait.test`
- Notes now: fixed `3a681df65`; promoted from XXXOneLibraryRunTupleElementsThroughGenericTrait; since climb batch 42's gate repair the test's Grid bounds J by Index and its two-parameter pick takes an object Tag, because R-1440's rule (e88e7ecd0) refuses the unbounded form beside String; full text: history, R-1368
- The notes gained: since climb batch 42's gate repair the test's Grid bounds J by Index and its two-parameter pick takes an object Tag, because R-1440's rule (e88e7ecd0) refuses the unbounded form beside String;

## Row 1440, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a generic trait's two dotted methods of one name that meet where its type parameter is a pair: `m(x: I): ZZ32` beside …
- Claim at the base: the compiled checker accepts a generic trait's two dotted methods of one name that meet where its type parameter is a pair: `m(x: I): ZZ32` beside `m(a: ZZ32, b: ZZ32): String` in `trait W[\I\]`, read at `(W[\I\], I)` and `(W[\I\], ZZ32, ZZ32)`, which exclude by their lengths
- Reproducer: `ProjectFortress/compiler_tests/XXXTypeParameterBesideTupleDomain.test`
- Notes now: fixed `e88e7ecd0`; trait W, the row's case, refused 'Invalid overloading of m in trait W'; full text: history, R-1440
- The notes gained: fixed `e88e7ecd0`; trait W, the row's case, refused 'Invalid overloading of m in trait W'; full text: history, R-1440; they lost: siblings: R-1382. With `m(x: ZZ32): String` in place of the second, the checker refuses the trait, 'Invalid overloading of m in trait W'. An object that extends `W[\(ZZ32, ZZ32)\]` is refused since `tupleParamSpread` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:242` at 6cf31b398c), but no such object need exist. At 0f595ad34f and 6cf31b398c `fortress typ...

## Row 1477, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled class files carry stack-map frames that record `java/lang/Object` where a join needs a real type: seven of the one library's number classes …
- Claim at the base: compiled class files carry stack-map frames that record `java/lang/Object` where a join needs a real type: seven of the one library's number classes fail the JVM's type-checking verifier, load only by HotSpot's fallback at class-file version 50, and die with `VerifyError` at version 51
- Reproducer: none
- Notes now: fixed `ac1974640`; its test is the unit class ProjectFortress/src/com/sun/fortress/compiler/codegen/StackMapJoinJUTest.java (misc track), red on the base, 'Tests run: 2, Failures: 2', green on the merged tree, 'Tests run: 2, Failures: 0'; the tool takes no class outside the test folders; full text: history, R-1477
- The notes gained: fixed `ac1974640`; its test is the unit class ProjectFortress/src/com/sun/fortress/compiler/codegen/StackMapJoinJUTest.java (misc track), red on the base, 'Tests run: 2, Failures: 2', green on the merged tree, 'Tests run: 2, Failures: 0'; the tool takes no class outside the test folders; full text: history, R-1477; they lost: At e188e9ab72, `FORTRESS_LIBRARY=one fortress run CC64MandelbrotStored` with `-Xlog:verification=info` logs a fall-back to the old verifier for `FortressLibrary$ZZ`, `$ZZ32`, `$RR64`, `$ZZ64`, `$NN64`, `FortressBuiltin$NN32`, `$RR32`. Raised to version 51 in a scratch caches copy, `$ZZ32` fails: 'VerifyError: Bad return type', frame `Object` where the join is `FZZ32`. Cause, read: `getCommonSup...

## Row 1490, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: compiled, a generic method's instances are cached under a 64-bit hash of the static arguments' text and a hit is returned unchecked, so two instances …
- Claim at the base: compiled, a generic method's instances are cached under a 64-bit hash of the static arguments' text and a hit is returned unchecked, so two instances whose texts hash alike run one: `pick[\Tybrndbggz靯\]` runs `pick[\Tvouafossg深\]`'s instance
- Reproducer: `ProjectFortress/one_library_tests/GenericInstanceCacheCollisions.test`
- Notes now: fixed `6676e8b21`; case 1, pick at two names whose texts hash to -3929608742078234921; full text: history, R-1490
- The notes gained: fixed `6676e8b21`; case 1, pick at two names whose texts hash to -3929608742078234921; full text: history, R-1490; they lost: At 2a995cfa23 the call pushes `MagicNumbers.hashStringLong` of the text (`compiler/codegen/CodeGen.java:9246`), the finder reads the table by it (`:4068`), and `RTHelpers.loadClosureClass` returns the table's entry after loading the class wanted, never comparing the two (`runtimeSystem/RTHelpers.java:136`). Both texts hash to 8097432090069901467 (`HashCollide.java check`, beside the probe); wit...

## Row 1493, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: compiled, a program's own top-level `main()` runs in place of `run()`: on the prelude the run prints `main`'s output; on the one library it dies …
- Claim at the base: compiled, a program's own top-level `main()` runs in place of `run()`: on the prelude the run prints `main`'s output; on the one library it dies before `run`, 'ClassCastException: class java.lang.Thread cannot be cast to class …FortressTaskRunner'
- Reproducer: `ProjectFortress/one_library_tests/OwnMainBesideRun.test`
- Notes now: fixed `ab29419b1`; MainWrapper takes the springboard main by its descriptor ()V; full text: history, R-1493
- The notes gained: fixed `ab29419b1`; MainWrapper takes the springboard main by its descriptor ()V; full text: history, R-1493; they lost: At 2a995cfa23 the code generator writes the entry point `static void main()` into the component class (`compiler/codegen/CodeGen.java:724`), beside the program's `static FVoid main()`, and `MainWrapper.main` looks it up by name and parameters, `cl.getDeclaredMethod("main")` (`runtimeSystem/MainWrapper.java:96`), which may return either. On the one library the program's `main` runs outside any t...

## Row 1496, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: compiled, a dispatch method's generic arm keeps its instances under a sum of the static arguments' serial numbers, a hit unchecked, so two instances …
- Claim at the base: compiled, a dispatch method's generic arm keeps its instances under a sum of the static arguments' serial numbers, a hit unchecked, so two instances whose sums meet share one and the run dies: 'ClassCastException: class LoaderSumKey$\=Box⟦…O0⟧ cannot be cast to class LoaderSumKey$\=Box⟦…O2⟧'
- Reproducer: `ProjectFortress/one_library_tests/GenericInstanceCacheCollisions.test`
- Notes now: fixed `6676e8b21`; case 2, pickAll at two instances whose serial-number sums meet; a shared table's other kind passed over, GenericInstanceTableJUTest; full text: history, R-1496
- The notes gained: fixed `6676e8b21`; case 2, pickAll at two instances whose serial-number sums meet; a shared table's other kind passed over, GenericInstanceTableJUTest; full text: history, R-1496; they lost: siblings: R-415. At 2a995cfa23 `RTHelpers.loadClosureClass(BAlongTree, String, RTTI[])` sums `getSN()*MagicNumbers.a(i)` (`runtimeSystem/RTHelpers.java:164`) and returns any entry under the sum (`:168-169`); an opened-size call reaches it too (`CodeGen.openedSizeCall`). With the second call's fifth argument `p4` for `p3`, the compiled run prints `RIGHT`. Walk prints `RIGHT`. Both libraries. At...

## Row 1497, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts, in `object Q[\T\]`, `m(x: T)` beside `m(a: ZZ32, b: ZZ32)` or `m(p: (ZZ32, ZZ32))`, one domain at `T = (ZZ32, ZZ32)`, …
- Claim at the base: the compiled checker accepts, in `object Q[\T\]`, `m(x: T)` beside `m(a: ZZ32, b: ZZ32)` or `m(p: (ZZ32, ZZ32))`, one domain at `T = (ZZ32, ZZ32)`, where it refuses `m(x: T)` beside `m(x: String)`; `Q[\(ZZ32, ZZ32)\]` then dies as it loads, 'ClassFormatError: Duplicate method name "m"'
- Reproducer: `ProjectFortress/compiler_tests/XXXTypeParameterBesideTupleDomain.test`
- Notes now: fixed `e88e7ecd0`; objects Q and R refused, 'Invalid overloading of m in object Q'; the guard object Ident accepted; full text: history, R-1497
- The notes gained: fixed `e88e7ecd0`; objects Q and R refused, 'Invalid overloading of m in object Q'; the guard object Ident accepted; full text: history, R-1497; they lost: siblings: R-1310, R-1056. Beside `m(x: String)` or `m(x: ZZ32)` the checker refuses, 'Invalid overloading of m in object Q'. Walk refuses the instance when it is made, 'fails because their parameter lists have the same types'. At 2a995cfa23 the class loader writes the element method of `m(x: T)` without consulting the methods written (`runtimeSystem/Instantiater.java:187-189`; `written` is cons...

## Row 1499, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, an object or trait named `task<N>` collides with the component's task class of that number, and the compile dies: `object task0` beside a …
- Claim at the base: compiled, an object or trait named `task<N>` collides with the component's task class of that number, and the compile dies: `object task0` beside a parallel call, 'ZipException: duplicate entry: TaskObjectName$task0.class'
- Reproducer: `ProjectFortress/one_library_tests/ObjectNamedLikeTaskClass.test`
- Notes now: fixed `1b3d62b26`; a task class is named <component>$task@<N>; full text: history, R-1499
- The notes gained: fixed `1b3d62b26`; a task class is named <component>$task@<N>; full text: history, R-1499; they lost: siblings: R-1488. At 2a995cfa23 `NamingCzar.gensymTaskName` (`compiler/NamingCzar.java:1001-1003`) names a task class `<component>$task<count>`, and `makeInnerClassName` (`:1040-1042`) a type `<component>$<name>`; neither checks the other. Walk prints `9`, `7`. Since R-1488's fix numbers task classes per component, the collision no longer depends on what else the JVM compiled: it needs only `N`...

## Row 1500, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: a program's own top-level function whose name starts `coerce_` stops walk and the compiled path before the checker, 'ClassCastException: … VarType …
- Claim at the base: a program's own top-level function whose name starts `coerce_` stops walk and the compiled path before the checker, 'ClassCastException: … VarType cannot be cast to … TraitType' at `compiler/index/Coercion.java:67`: `coerce_Celsius(x: ZZ32): Celsius`
- Reproducer: `ProjectFortress/tests/OwnFunctionNamedLikeCoercionWalk.fss`
- Notes now: fixed `88376828f`; The same cause had a silent form under walk: a program's own `coerce_Box(s: String): Box[\ZZ32\]`, whose return type is a generic instance and so passes `Coercion`'s cast, was taken for a coercion into `Box` by walk's `Coercions.java`, and `b: Box[\ZZ32\] = "hello"` loaded and printed 5, where the compiled checker refused it, 'Right-hand side has type String, but declared type is Box[\ZZ32\].'; with the fix both paths refuse it (`tests/OwnFunctionNamedLikeCoercionIsNoCoercionWalk`, `f99f4460f5`).; full text: history, R-1500
- The notes gained: fixed `88376828f`; The same cause had a silent form under walk: a program's own `coerce_Box(s: String): Box[\ZZ32\]`, whose return type is a generic instance and so passes `Coercion`'s cast, was taken for a coercion into `Box` by walk's `Coercions.java`, and `b: Box[\ZZ32\] = "hello"` loaded and printed 5, where the compiled checker refused it, 'Right-hand side has type String, but declared type is Box[\ZZ32\].'; with the fix both paths refuse it (`tests/OwnFunctionNamedLikeCoercionIsNoCoercionWalk`, `f99f4460f5`).; full text: history, R-1500; they lost: At 2a995cfa23 `NodeUtil.isLiftedCoercion` (`nodes_util/NodeUtil.java:1546-1549`) takes a function whose name starts `"coerce_"` (`compiler/NamingCzar.java:111`) for a coercion that the desugarer lifted, and `scala_src/typechecker/IndexBuilder.scala:449-451` builds a `Coercion`, whose constructor casts the return type to `TraitType` (`compiler/index/Coercion.java:62-67`). Walk, the prelude and t...

## Row 1501, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts two varargs functions of one name whose expansions meet, `f(x: ZZ32...)` beside `f(y: String...)`, both `f()` at no arguments, and the code generator then stops: 'Likely bug in static analysis, apparently malformed overload set not rejected'
- Reproducer: explorations/compile-ladder/fix-deterministic-compile/probes/VarargsTwoEmpty.fss
- Notes now: siblings: 1485, 1518. The overloading check reads a varargs declaration at one varargs argument (`STypesUtil.paramToType`); R-1485's fix (c39d3ee3f5) reads it at other numbers only beside a declaration without varargs (`OverloadingChecker.checkOverloading`). `CodeGen.partitionByArgCount` expands both at no arguments. At d90e35fd11 on both libraries, and so for `f(xs: ZZ32...)` beside `f(ys: Any...)`, whose element types nest (`explorations/reviews/dispatch-edge-suite-2026-12-17/probes/RvVarargsSubtypeMeetEmpty.fss`). Walk refuses the pair at load, `tests/VarargsExpansionsMeetEmptyRefused.fss`. Workaround: give one of the two another name.
- The notes gained: refuses the pair at load, `tests/VarargsExpansionsMeetEmptyRefused.fss`.; they lost: loads the pair, R-1518.

## Row 1511, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts, inside a trait whose dotted `m(x: String)` shadows a top-level `m(x: ZZ32)`, a call `m(n)` at `n: ZZ32`, and the run calls the shadowed top-level function; so for another type's functional method `m(self)`; walk stops the call
- Reproducer: explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeNakedCallShadowedRefused.fss
- Notes now: siblings: 1336. A dotted method declaration in a trait shadows a top-level declaration of its name, and a functional method of its name that another type provides, within the trait, so `m` there names only the dotted method, which the argument does not fit: a static error. At d90e35fd11 both libraries compile the probe and print `top-level m(x: ZZ32)`, and `functional U.m(self)` for `m(u)` (`RvDottedShadowsFunctional.fss` beside the probe); walk stops each, 'Unification error: Closure/Constructor for m param 1 (x:String) got arg'. Where the calls fit (`DeNakedCallShadowed.fss`), the paths agree. Walk's half is gated by `tests/DottedMethodShadowsRefused.fss`.
- The notes gained: siblings: 1336. A dotted method declaration in a trait shadows a top-level declaration of its name, and a functional method of its name that another type provides, within the trait, so `m` there names only the dotted method, which the argument does not fit: a static error. At d90e35fd11 both libraries compile the probe and print `top-level m(x: ZZ32)`, and `functional U.m(self)` for `m(u)` (`RvDottedShadowsFunctional.fss` beside the probe); walk stops each, 'Unification error: Closure/Constructor for m param 1 (x:String) got arg'. Where the calls fit (`DeNakedCallShadowed.fss`), the paths agree. Walk's half is gated by `tests/DottedMethodShadowsRefused.fss`.; they lost: A dotted method declaration in a trait shadows a top-level declaration of its name, and a functional method of its name that another type provides, within the trait, so `m` there names only the dotted method, which the argument does not fit: a static error. At d90e35fd11 both libraries compile the probe and print `top-level m(x: ZZ32)`, and `functional U.m(self)` for `m(u)` (`RvDottedShadowsFun...

## Row 1512, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts one operator passed for two operator parameters with infix methods, `object O extends Q[\BOXTIMES, BOXTIMES\]` for `trait Q[\opr OPA, opr OPB\]`; the code generator then stops: 'Likely bug in static analysis, apparently malformed overload set not rejected'
- Reproducer: explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeOprSameActual.fss
- Notes now: siblings: 1366, 1486, 1502, 1548. Restriction 1: where a trait declares or inherits operator methods of one fixity for two operator parameters, the actual operators of an instantiation must differ. At d90e35fd11 walk refuses the object at load, its two methods 'fails because their parameter lists have the same types'; both libraries stop in the code generator. Restriction 2 is R-1548. Walk's refusal is gated by `tests/OprParamOverloadRefused.fss`, which holds R-1502's case and restriction 2's beside it on `OTIMES`.
- The notes gained: 1502, 1548. Restriction 1: where a trait declares or inherits operator methods of one fixity for two operator parameters, the actual operators of an instantiation must differ. At d90e35fd11 walk refuses the object at load, its two methods 'fails because their parameter lists have the same types'; both libraries stop in the code generator. Restriction 2 is R-1548. Walk's refusal is gated by `tests/OprParamOverloadRefused.fss`, which holds R-1502's case and restriction 2's beside it on `OTIMES`.; they lost: 1502. Restriction 1: where a trait declares or inherits operator methods of one fixity for two operator parameters, the actual operators of an instantiation must differ. At d90e35fd11 walk refuses the object at load, its two methods 'fails because their parameter lists have the same types'; both libraries stop in the code generator. Restriction 2 is not reachable while R-1366 crashes the checker.

## Row 1515, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: walk loads `f[\T\](x: T): Box[\T\]` beside `f(a: ZZ32, b: ZZ32): Box[\ZZ32\]`, which the Return Type Rule refuses: at `T = (ZZ32, ZZ32)` the generic …
- Claim at the base: walk loads `f[\T\](x: T): Box[\T\]` beside `f(a: ZZ32, b: ZZ32): Box[\ZZ32\]`, which the Return Type Rule refuses: at `T = (ZZ32, ZZ32)` the generic returns `Box[\(ZZ32, ZZ32)\]`, which `Box[\ZZ32\]` is not below
- Reproducer: `ProjectFortress/tests/ReturnRuleTupleInstanceRefused.fss`
- Notes now: fixed `5456aba7e`; full text: history, R-1515
- The notes gained: fixed `5456aba7e`; full text: history, R-1515; they lost: siblings: 1048, 1044. An unbounded type parameter holds tuples, so the plain declaration lies inside the generic's domain, and no instance of the generic applicable to a pair returns a supertype of `Box[\ZZ32\]`. At d90e35fd11 both libraries refuse: 'the return type of (ZZ32, ZZ32)->Box[\ZZ32\] ... should be a subtype of the return type of [\T\]T->Box[\T\]'. Walk prints `END`. Batch 42's rung W...

## Row 1516, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a type that has a dotted method and a functional method of one name, in one body or inherited from two traits: `m(x: String)` beside `m(self, x: ZZ32)`; `O.m("s")` and `m(O, a)` each run
- Reproducer: explorations/reviews/dispatch-edge-suite-2026-12-17/probes/RvDottedAndFunctionalOneName.fss
- Notes now: siblings: 1517. "A trait or object declaration or object expression must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance." At d90e35fd11 both libraries compile both probes and print `dotted`, `functional`; one body: `RvDottedAndFunctionalOneBody.fss` beside the probe. Walk refuses both at load, R-1517's half, `tests/DottedAndFunctionalOneNameRefused.fss`. A field beside a functional method of its name checks clean too, `object O(m: ZZ32)` with `m(self, x: ZZ32)` (`explorations/compile-ladder/rung-walk-load-check-overloads/probes/FieldBesideFunctionalMethod.fss`), which walk refuses.
- The notes gained: refuses both at load, R-1517's half, `tests/DottedAndFunctionalOneNameRefused.fss`. A field beside a functional method of its name checks clean too, `object O(m: ZZ32)` with `m(self, x: ZZ32)` (`explorations/compile-ladder/rung-walk-load-check-overloads/probes/FieldBesideFunctionalMethod.fss`), which walk refuses.; they lost: loads both too, R-1517.

## Row 1517, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: walk loads a type that has a dotted method and a functional method of one name, in one body or inherited from two traits: `m(x: String)` beside …
- Claim at the base: walk loads a type that has a dotted method and a functional method of one name, in one body or inherited from two traits: `m(x: String)` beside `m(self, x: ZZ32)`; `O.m("s")` and `m(O, a)` each run
- Reproducer: `ProjectFortress/tests/DottedAndFunctionalOneNameRefused.fss`
- Notes now: fixed `5456aba7e`; the checker's half is R-1516; full text: history, R-1517
- The notes gained: fixed `5456aba7e`; the checker's half is R-1516; full text: history, R-1517; they lost: siblings: 1516. No type may have a functional method and a dotted method of one name, directly or by inheritance. At d90e35fd11 walk prints `dotted`, `functional` for both probes; one body: `RvDottedAndFunctionalOneBody.fss` beside the probe. The checker accepts both too, R-1516. Batch 42's rung W1 is planned to fix walk's half, its test then the reproducer.

## Row 1518, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, two varargs functions of one name whose expansions meet load and run: `f(x: ZZ32...)` beside `f(y: String...)`, both `f()` at no …
- Claim at the base: under walk, two varargs functions of one name whose expansions meet load and run: `f(x: ZZ32...)` beside `f(y: String...)`, both `f()` at no arguments, and `f(z, z)` prints 1, where the expansion makes the pair duplicates
- Reproducer: `ProjectFortress/tests/VarargsExpansionsMeetEmptyRefused.fss`
- Notes now: fixed `5456aba7e`; with tests/VarargsExpansionsMeetEmptyNestedRefused.fss; the checker's half is R-1501; full text: history, R-1518
- The notes gained: fixed `5456aba7e`; with tests/VarargsExpansionsMeetEmptyNestedRefused.fss; the checker's half is R-1501; full text: history, R-1518; they lost: siblings: 1485, 1501. Walk keeps the team's check for a pair with a rest parameter (`interpreter/evaluator/values/OverloadedFunction.java`, its message 'fails because of ambiguity in overlapping rest (...) parameters'), which refuses `f(x: ZZ32...)` beside `f()` but passes two rest parameters of excluding types, and of nesting ones, `f(xs: ZZ32...)` beside `f(ys: Any...)` (`explorations/reviews...

## Row 1521, closed as FIXED

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: a size condition of a `where` clause written with the ASCII `<=` or `>=` does not parse, on both paths: `object W[\nat b\](x: ZZ32) where { b <= 4 }` …
- Claim at the base: a size condition of a `where` clause written with the ASCII `<=` or `>=` does not parse, on both paths: `object W[\nat b\](x: ZZ32) where { b <= 4 }` stops with 'Syntax Error' at the `4`, where the binary chapter writes `b <= maxBinaryWordBitLog`; `<`, `>`, `=`, `LE`, `GE`, `≤` and `≥` parse there
- Reproducer: `ProjectFortress/tests/SizeConditionComparisonsWalk.fss`
- Notes now: fixed `5ef54866a`; full text: history, R-1521
- The notes gained: fixed `5ef54866a`; full text: history, R-1521; they lost: The comparisons are `"<=":op` and `">=":op` (`parser/Symbol.rats:217`, `:219` at 059a990bb5), and `op` never yields a `compOp` (read by the probe). Walk and `fortress compile` alike, at 059a990bb5, whose source is HEAD's at this row's filing: 'SizeLeWhereParse.fss:5:41: Syntax Error'. The size-conditions probe's patch fixes it (`explorations/compile-ladder/plan-43/probes/size-conditions/size-co...

## Row 1522, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a size condition in a trait's or object's `where` clause stops the program at load: `object W[\nat b\](x: ZZ32) where { b < 5 }` gives …
- Claim at the base: under walk, a size condition in a trait's or object's `where` clause stops the program at load: `object W[\nat b\](x: ZZ32) where { b < 5 }` gives 'InterpreterBug: Where clause IntConstraint'; compiled, the program runs and prints 1
- Reproducer: `ProjectFortress/tests/SizeConditionTypeLoadsWalk.fss`
- Notes now: fixed `5ef54866a`; full text: history, R-1522
- The notes gained: fixed `5ef54866a`; full text: history, R-1522; they lost: `BuildEnvironments.processWhereClauses` raises the bug on every constraint but a type bound (`interpreter/evaluator/BuildEnvironments.java:1074`, `:1105` at 059a990bb5). Shown at 059a990bb5, whose source is HEAD's at this row's filing, with a filled private cache. The compiled path reads the clause not at all: the probe's `Word[\9\]` under `b < 5` also compiles and runs. The size-conditions pro...

## Row 1523, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, making an object forms each member's declared type at its sizes, so an object whose member's type is ill-formed there cannot be made: …
- Claim at the base: under walk, making an object forms each member's declared type at its sizes, so an object whose member's type is ill-formed there cannot be made: `W[\0\](1)` for `low(): W[\b-1\] where { b > 0 }` in `object W[\nat b\]` stops, 'Negative nats are unNATural: -1'; compiled, it is made and prints 1
- Reproducer: `ProjectFortress/tests/SizeConditionMemberUnformedWalk.fss`
- Notes now: fixed `5ef54866a`; an unformed member is left out of its overload set too, the skeptic's fix; full text: history, R-1523
- The notes gained: fixed `5ef54866a`; an unformed member is left out of its overload set too, the skeptic's fix; full text: history, R-1523; they lost: The chain, traced by the probe: `Constructor.finishInitializing`, `FTypeObject.getMembers`, `BuildTraitEnvironment.forFnDecl3`, `FunctionClosure.finishInitializing`, `FTypeGeneric.make`, then `EvalType.bindGenericParameters`, which raises at -1 (`interpreter/evaluator/EvalType.java:256` at 059a990bb5). Shown at 059a990bb5, whose source is HEAD's at this row's filing. So the binary chapter's wor...

## Row 1524, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a setter assignment on an object that only an inherited setter applies to: with `setter v(d: Dog)` in `object Both …
- Claim at the base: the compiled checker refuses a setter assignment on an object that only an inherited setter applies to: with `setter v(d: Dog)` in `object Both extends B` and `setter v(a: Animal)` in `B`, `o.v := Cat` is refused, 'Could not assign an expression of type Cat to field Both.v of type Dog.'
- Reproducer: `ProjectFortress/compiler_tests/SetterTwoBoundsOneApplies.test`
- Notes now: fixed `0b73ed09d`; o.v := Cat on an object receiver compiles and runs B's setter; getSetterType deleted; full text: history, R-1524
- The notes gained: fixed `0b73ed09d`; o.v := Cat on an object receiver compiles and runs B's setter; getSetterType deleted; full text: history, R-1524; they lost: siblings: 1113. `getSetterType` (`scala_src/typechecker/impls/Common.scala:73` at 059a990bb5) takes the object's own setter over the inherited one that applies, by the probe's reading; R-1113's setter half is the same cause through two bounds. Shown at 059a990bb5, whose source is HEAD's at this row's filing, compiled on the compiler's prelude; walk prints 'B animal' and 'Both dog'. The getter p...

## Row 1525, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a subtrait's dotted varargs method beside an inherited plain one of the same expanded parameter types is refused at load, though more …
- Claim at the base: under walk, a subtrait's dotted varargs method beside an inherited plain one of the same expanded parameter types is refused at load, though more specific by its receiver: `m(x: ZZ32, y: ZZ32)` in `trait T`, `m(x: ZZ32...)` in `trait U extends T`, 'ambiguity in overlapping rest (...) parameters'
- Reproducer: `ProjectFortress/tests/DottedVarargsMethodDispatch.fss`
- Notes now: fixed `5456aba7e`; the call at two arguments is R-1550; full text: history, R-1525
- The notes gained: fixed `5456aba7e`; the call at two arguments is R-1550; full text: history, R-1525; they lost: siblings: 1485. The expansion at two arguments has the receiver `U`, below `T`'s, so the Subtype Rule accepts the pair; the compiled checker accepts it, before and after R-1485's fix. Walk keeps the team's check for a pair with a rest parameter (`interpreter/evaluator/values/OverloadedFunction.java`), which reads no receiver. Workaround: give the varargs method another name.

## Row 1531, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: the code generator makes each numeral's place a `static final` field and fills it from the place's own method, outside `<clinit>`; from class-file …
- Claim at the base: the code generator makes each numeral's place a `static final` field and fills it from the place's own method, outside `<clinit>`; from class-file version 53 the JVM refuses that write, 'IllegalAccessError: Update to static final field', so every program dies at load
- Reproducer: none
- Notes now: fixed `ac1974640`; No test of its own: at class-file version 69 without the change every compiled program dies at load, 'IllegalAccessError: Update to static final field', so the compiled tracks catch a regression. Each numeral place's final field is written in <clinit> alone, its value made into a private field by the place's method.; full text: history, R-1531
- The notes gained: fixed `ac1974640`; No test of its own: at class-file version 69 without the change every compiled program dies at load, 'IllegalAccessError: Update to static final field', so the compiled tracks catch a regression. Each numeral place's final field is written in <clinit> alone, its value made into a private field by the place's method.; full text: history, R-1531; they lost: siblings: 1477, 1483. The place and its method: `compiler/codegen/CodeGen.java:9820-9847` at 059a990bb5. Latent while the version is 50, so no program in the tree shows it. Shown at 059a990bb5 with the frames fix's patch and the version raised (`explorations/perf-probes/frames-probe/raise-69/raise-69.patch`): at 69, 768 compiled tests fail, all with this message, and with the fields not `final`...

## Row 1534, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a trait that inherits two setters of one name from sibling traits, `setter v(d: Dog)` in `A` and `setter v(a: Animal)` in …
- Claim at the base: the compiled checker accepts a trait that inherits two setters of one name from sibling traits, `setter v(d: Dog)` in `A` and `setter v(a: Animal)` in `B`, with none at their meet, where it refuses two dotted methods `s` so inherited, 'Invalid overloading of s in trait BothM'
- Reproducer: `ProjectFortress/compiler_tests/XXXGetterSetterMeetRuleInherited.test`
- Notes now: fixed `0b73ed09d`; BothG's two inherited setters refused, 'has 3 errors'; full text: history, R-1534
- The notes gained: fixed `0b73ed09d`; BothG's two inherited setters refused, 'has 3 errors'; full text: history, R-1534; they lost: siblings: R-1073 (the getters of the same trait). A setter is a dotted method (`basic/traits.tex`, "Method Declarations"). Compiled at 059a990bb5 against the prelude: 'File GmMeetInherited.fss has 2 errors.', both of `BothM` (`m`, `s`); `trait BothG extends { A, B } end` draws none. Cause: `toMethodArrows` builds the dotted arrows from declared methods only (`scala_src/typechecker/OverloadingCh...

## Row 1536, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: both paths compare an exported type alias with the component's after expansion, not as written: a component's `type A = B`, with `type B = ZZ32`, satisfies its api's `type A = ZZ32`, which the export rule refuses, the declarations differing as text
- Reproducer: `explorations/compile-ladder/plan-42/probes/type-aliases/AliasExportText.fss`
- Notes: `TypeAliasExpander.expand(Component)` expands the component and each exported api's aliases, each in its own unit, then calls `ExportChecker.checkTypeAliases`, whose `equalTypeAliases` compares the static parameters and the expanded types (`compiler/TypeAliasExpander.java:90-115`, `scala_src/typechecker/ExportChecker.scala:443-515` at d6e0c7ad15). The rule's footnote compares the declarations after ASCII conversion and scanning. Walk prints 'AliasExportText accepted: type A = B satisfied type A = ZZ32', rc 0; with the one library, compile rc 0 and run the same. The fix keeps an api's alias declarations unexpanded for the comparison.

## Row 1537, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: a type alias declared in a `where` clause is undefined where its declaration uses it, on both paths: `same[\T\](x: U): U where { type U = T } = x` gives 'U is undefined.' at the parameter and the return type, under walk at load and in the compiled checker on both libraries
- Reproducer: `explorations/compile-ladder/plan-42/probes/type-aliases/AliasWhere.fss`
- Notes: siblings: R-18. The clause holds a `WhereTypeAlias` (`ProjectFortress/astgen/Fortress.ast`), which the disambiguator binds in no scope of its declaration and `compiler/TypeAliasExpander.java` does not expand. Workaround: a top-level alias with the same static parameters.

## Row 1538, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: a `where` clause's constraint on a `bool` static parameter is decided on neither path: `f[\true\]()` for `f[\bool p\](): ZZ32 where { NOT p } = 1` runs under walk, prints 1, and compiles
- Reproducer: none
- Notes: siblings: R-406, R-763. The rule is the curator's that a function's or method's condition on its own static parameters is checked at the call. The shared evaluator (`nodes_util/SizeConditions.java`) reads a `bool` parameter as unbound, so the condition stays open: at a call it is not refused, and walk passes over it (`EvalType.sizesOf` reads sizes only). Command, on the size-conditions tree: `bin/fortress P.fss` prints 'REACHED 1', exit 0; `bin/fortress compile P.fss` exits 0. A size condition at a call is refused on both paths.

## Row 1539, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker does not decide a function's size condition at a call whose static arguments are written: `g[\1\]()` for `g[\nat n\](): ZZ32 where { n > 1 } = n` compiles and runs, printing 1, where walk refuses it, 'Function g is not applicable: its where clause requires 1 > 1.'
- Reproducer: none
- Notes: siblings: R-1313. Written static arguments instantiate the arrow before `Functionals.checkApplicable`, and `STypesUtil.clearStaticParams` drops the arrow's where clause there (`scala_src/useful/STypesUtil.scala:494-497`), so `unmetCondition` finds none (read in the code). Inferred arguments are decided (`compiler_tests/XXXSizeConditionFunctionRefusedCompiled`). On the base both paths ran the call. Command: `bin/fortress compile P.fss` exits 0, `bin/fortress run P` prints 'REACHED 1'; `bin/fortress P.fss` exits 1.

## Row 1540, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the one library's `FortressBuiltin`, compiled alone with the other thirteen components' jars and analyzed entries present, writes 8 of its 49 classes otherwise than its compile in `OneLibraryComponents.test`'s cold order (the numeral places numbered otherwise among them)
- Reproducer: none
- Notes: siblings: 1484. At 059a990bb5, the base build's `caches-one` jar against `old-fortress.sh <base> <copy of caches-one without the component's jar and .tfs> compile LibraryBuiltin/FortressBuiltin.fss` with `FORTRESS_LIBRARY=one`: `jarcmp_norm.py` 8 differ, `$Boolean`, `$Char`, `$NN32`, `$RR32`, `$Object$DefaultTraitMethods`, the component class, a closure, a `coerce_RR32` instance; the same 8 with rung F's patch. Detail: `explorations/perf-probes/frames-probe/REPORT.md`, "The patch, finished".

## Row 1541, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: compiled on the one library, an `if` whose branches are a `ZZ32` value and a float numeral converts the value: for `k: ZZ32` 3, `if b then k else 2.5 end` taking `k` is the `RR64` 3.0, at an untyped binding, a binding at `Any` and an argument at `Any`; walk gives the `ZZ32` 3
- Reproducer: `explorations/compile-ladder/rung-compiled-frames-registry-69/probes/skeptic/SkIfJoinProbe.fss`
- Notes: siblings: 1444, 1317. The text: an `if`'s type is the union of its blocks' types, and its result the result of the block evaluated. R-1444's claim names this `RR64` as the compiled join beside an array literal's. The compiler's prelude gives the `ZZ32` 3. At cc98657cc4 and with rung F's patch alike, `FORTRESS_LIBRARY=one fortress compile` and `run` of the probe: 'untyped binding: RR64', 'binding at Any: RR64', 'argument at Any: RR64'; walk: 'untyped binding: ZZ32' and the same for the other two. The case's home once fixed: `tests/NumeralJoinNarrowestWalk.fss`.

## Row 1542, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, `throw f()` where `f`'s declared result is an exception trait, as `mkOdd(): UncheckedException`, fails the JVM's verification as its class loads: the trait's value is passed where the thrown wrapper's constructor takes `FValue`, 'VerifyError: Bad type on operand stack'; walk catches it
- Reproducer: `explorations/compile-ladder/rung-compiled-frames-registry-69/probes/skeptic/SkThrowTraitValue.fss`
- Notes: With rung F's patch on either library, and at cc98657cc4 on the one library, `fortress compile` and `run` of the probe: 'VerifyError: Bad type on operand stack ... SkThrowTraitValue.run()... @7: invokespecial ... Type 'fortress/FortressLibrary$UncheckedException' (current frame, stack[2]) is not assignable to 'com/sun/fortress/compiler/runtimeValues/FValue''; at 50 the fall-back verifier refuses it too. Walk prints 'caught: odd'. A local bound to the object, `ex: UncheckedException = Odd; throw ex`, runs on both paths.

## Row 1543, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts, in `object Q[\T\]`, `m(x: T)` beside `m()`, one domain at `T = ()`, then refuses `Q[\()\].m()` as ambiguous, where it refuses `m(x: T)` beside `m(x: String)` or `m(a: ZZ32, b: ZZ32)`
- Reproducer: none
- Notes: siblings: R-1439, R-1497. `OverloadingChecker.atOneParameter` reads a dotted method over a type parameter beside one of two or more parameters at one tuple (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:887` at 95a97936e0); `m()`'s domain is the receiver alone, which excludes `(Q[\T\], T)` by its length. At 95a97936e0 `fortress compile`, with `run` calling `Q[\()\].m()`: 'Ambiguous method invocation Q[\()\].m: of the declarations applicable to an argument of type (), none is more specific than every other: T->String; ()->String.' Walk refuses the instance.

## Row 1544, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: on both paths an overloading of dotted methods that the Return Type Rule refuses at a tuple instance loads: `m[\U\](x: U): U` beside `m(a: ZZ32, b: ZZ32): ZZ32` in `object O`, where at `U = (ZZ32, ZZ32)` the generic returns the pair and the more specific `m` a `ZZ32`
- Reproducer: none
- Notes: siblings: R-1048, R-1515. The checker reads the rule at the written arrows (`OverloadingChecker.scala:781` at 6659c41856); read at `atOneParameter`'s grouped pair (`:887`) it would refuse R-1048's valid pair too, so it waits for R-1048's repair. Walk's `methodPairValid` reads no generic method beside a plain one of another length. At 6659c41856 and cc98657cc4 it compiles and `run` prints `o.m(1, 2) = 3`, walk too; so with `Box[\T\]` results (`compile-ladder/rung-walk-load-check-overloads/probes/GenericDottedTupleInstanceReturnRule.fss`, at 28c0b1834d). Gated walk tests of the shape: `tests/GenericMethodBesideAbstract1.fss` to `3`, `genericMethod4.fss`, `GenericMethodOverloadSetWalk.fss`.

## Row 1545, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk loads and runs a generic object's two dotted methods that are valid at each instance made but that the overloading rules, read over the object's type parameter, refuse: `m(x: T)` beside `m(x: Box[\T\])` or `m(a: T, b: T)` in `object Q[\T\]`, which both libraries refuse
- Reproducer: none
- Notes: siblings: R-1269, R-1497. Read with the receiver `Q[\T\]` over every `T`, neither declaration is applicable to every call of the other (at `Q[\ZZ32\]` only one takes a `Box[\ZZ32\]`), they meet at `Q[\Any\]`, and nothing covers the meet, so the Meet Rule refuses the set: 'Invalid overloading of m in object Q' (both libraries: the `Box` form at cc98657cc4, both forms at 95a97936e0; the prelude at 6659c41856). Walk checks the pair at each instance made, where it is valid: `Q[\ZZ32\]` prints `one` and `box`, or `one` and `two`.

## Row 1546, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a generic dotted method called with two numerals dies: `o.m(1, 2)` for `m[\U\](x: U): String` in `object O` raises `ClassCastException`, a `ZZ32` cast to `NaturalNumeral[\1,10,1\]`; walk prints its result
- Reproducer: none
- Notes: siblings: R-1482, R-1315. The prelude, at 6659c41856 and cc98657cc4: the frame `\=ConcreteTuple?...NaturalNumeral?1,10,1?,...NaturalNumeral?1,10,2??.castTo`, called from `run`, so `U` is fixed at the numerals' own types while the arguments arrive as `ZZ32` values, as R-1482 finds for one numeral against the one library. The same with a plain `m(a: ZZ32, b: ZZ32)` beside it; at top level the call runs (the row beside it). Workaround: `ZZ32` variables. The one library was not run (no jars in the tree's caches).

## Row 1547, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a pair of numerals runs a generic declaration of one type parameter beside a declaration of two `ZZ32` parameters, the numerals' default types: `m(1, 2)` for `m[\U\](x: U)` beside `m(a: ZZ32, b: ZZ32)` prints the generic's result; walk runs `m(a, b)`
- Reproducer: none
- Notes: siblings: R-1017, R-1508. A numeral takes its default type where nothing fixes another, an unbounded type parameter among such places, so both declarations apply at `(ZZ32, ZZ32)` and `m(a, b)` is the more specific. The prelude, at 6659c41856 and cc98657cc4: `fortress run` prints `m(1, 2) = generic`, and `m(a, b) = pair` for `ZZ32` variables; walk prints `pair` for both. Not traced; the dotted form dies instead (the row beside it). Workaround: `ZZ32` variables.

## Row 1548, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts an operator parameter given the name of another operator method of its type: `R[\OTIMES\]` for `object R[\opr ODOT\]` with infix methods `opr ODOT` and `opr OTIMES`; the code generator stops, 'Likely bug in static analysis, apparently malformed overload set not rejected'
- Reproducer: explorations/compile-ladder/rung-tests-dispatch-edge-suite/probes/OprO3.fss
- Notes: siblings: 1366, 1512. Restriction 2: the operator passed for an operator parameter must not be one for which the type also declares or inherits an operator method of the same fixity. At cc98657cc4 both libraries compile the probe to that stop, 'File OprO3.fss has 1 error.'; walk refuses it at load, 'fails because their parameter lists have the same types', a refusal that no gated test holds. With `+`, beside a top-level `opr OTIMES`, or where a trait declares both methods and an object extends its instance (`OprParamOwnMethodTrait.fss` beside the probe), the checker crashes first (R-1366).

## Row 1549, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk's load check refuses two declarations over unrelated traits whose overlap a generic declaration bounded by both covers: `v(x: Aa)` and `v(x: Bb)` beside `v[\T extends {Aa, Bb}\](x: T)`, 'first parameters x:[Bb] and x:[Aa] are unrelated'; both compiled libraries accept and run it
- Reproducer: explorations/compile-ladder/rung-tests-dispatch-edge-suite/probes/PlainPairGenericMeetCover.fss
- Notes: siblings: 97, 539. The Meet Rule holds for a pair where some declaration of the set is more specific than both and applicable to every call to which both are applicable: the generic is, its declared domain their meet. At cc98657cc4 walk refuses the probe at load: its cover search for a pair without static parameters skips every generic declaration (`interpreter/evaluator/values/OverloadedFunction.java:2176`). Both libraries compile the probe and pass its five calls, the generic's at `Both` held at `Aa` or `Bb` too. The generic beside `v(x: Aa)` alone loads (`tests/GenericBesidePlainTwoBounds.fss`).

## Row 1550, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a dotted call that a subtrait's varargs `m(xs: ZZ32...)` and an inherited `m(x: ZZ32, y: ZZ32)` both take at two arguments runs either one by the order of the overloads, not the varargs one, which its receiver makes more specific
- Reproducer: explorations/compile-ladder/rung-walk-load-check-overloads/probes/DottedVarargsTwoArgumentCall.fss
- Notes: siblings: 1525, 1309. Walk's choice at a call reads no receiver (`OverloadedFunction.bestMatchInternal`, `preferredDeclaration`, `interpreter/evaluator/values/OverloadedFunction.java` at 85ec412382), so the overloads' order decides: at 28c0b1834d the probe printed `U.var` in each first run, which analysed it, and `T.two` in each run from walk's cache, at 1 and 4 threads; a harness test asserting `U.m` at `x.m(1, 2)` failed once in three. The converse, `m(xs: ZZ32...)` in `T` beside `m(x: ZZ32, y: ZZ32)` in `U` (`explorations/compile-ladder/rung-walk-load-check-overloads/probes/DottedVarargsConverseCall.fss`), ran `T`'s in 1 of 23 runs. The load check accepts both since R-1525's fix.

## Row 1551, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk loads `f(x: Any): String` beside `f(a: ZZ32, b: ZZ32): ZZ32`, which the Subtype Rule refuses: the pair's parameter type `(ZZ32, ZZ32)` lies below `Any`, and `ZZ32` does not lie below `String`; `f(n, n)` runs the second
- Reproducer: explorations/compile-ladder/rung-walk-load-check-overloads/probes/PlainAnyBesideTwoParamsReturnRule.fss
- Notes: siblings: 1515, 806. Walk's load check reads no pair of declarations without static parameters whose parameter lists differ in length and hold no varargs (`OverloadedFunction.validOnDeclaredDomains`, NOT_READ, `interpreter/evaluator/values/OverloadedFunction.java:934` at 28c0b1834d): R-1515's fix reads only an own generic of one parameter so. Both libraries refuse it, 'the return type of (ZZ32, ZZ32)->ZZ32 ... should be a subtype of the return type of Any->String'. Walk prints `6`, `any`, alike on cc98657cc4.

## Row 1552, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a trait whose own dotted `m(x: Any)` stands beside an inherited `m(x: ZZ32)`, which the Meet Rule for dotted methods refuses in the trait, loads where no object extends it: `trait U extends T`
- Reproducer: explorations/compile-ladder/rung-walk-load-check-overloads/probes/TraitOwnWiderNoObject.fss
- Notes: siblings: 444, 1269. Walk compares a type's dotted methods with their receivers only in an object's `Constructor` (`interpreter/evaluator/values/Constructor.java:399-403` at 28c0b1834d). Both libraries refuse it, 'Invalid overloading of m in trait U'. With `object O extends U` walk refuses it at load, 'fails the Meet Rule' (R-444's fix). Alike on cc98657cc4: walk prints `loaded`.

## Row 1553, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses as ambiguous a dotted call that a subtrait's varargs `m(xs: ZZ32...)` and an inherited `m(x: ZZ32, y: ZZ32)` both take at two arguments, where the varargs one is more specific by its receiver: `x.m(n, n)` at `x: U`
- Reproducer: explorations/compile-ladder/rung-walk-load-check-overloads/probes/DottedVarargsTwoArgumentCall.fss
- Notes: siblings: 1525. 'Ambiguous method invocation U.m: of the declarations applicable to an argument of type (ZZ32, ZZ32), none is more specific than every other: (ZZ32, ZZ32)->String; (ZZ32...)->String.' (`FORTRESS_LIBRARY=one fortress typecheck`, the checker of cc98657cc4). The expansion at two arguments has the receiver `U`, below `T`'s (`basic/overloading.tex`, "Applicability to Dotted Method Calls"). The checker accepts the declarations, and the converse, the plain one in `U`, checks clean. Walk's half: R-1550.

## Row 1554, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts two varargs methods of one name whose expansions meet at no varargs argument: an object's dotted `m(xs: ZZ32...)` beside `m(ys: String...)`, both `O.m()`; a trait's `m(self, xs: ZZ32...)` beside `m(self, ys: String...)`, both `m(O)`
- Reproducer: explorations/compile-ladder/rung-walk-load-check-overloads/probes/DottedVarargsMeetEmpty.fss
- Notes: siblings: 1501. R-1501's pair as methods: `FORTRESS_LIBRARY=one fortress typecheck` reports no error on the probe or on `tests/VarargsExpansionsMeetFunctionalMethodRefused.fss`, the checker of cc98657cc4; on the prelude `fortress compile` of either stops with `edu.rice.cs.plt.tuple.OptionUnwrapException`, where a varargs function gets 'Can't compile VarArgs yet' (R-604). Walk refuses both at load since R-1518's fix, '... at their expansions to 0 arguments' and '... to 1 argument'. Step 7 of climb batch 42's gate: the one library's compile of the test stops so too (`OverloadSet.java:174` at 5456aba7eb).

## Row 1555, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: design limit (checker).
- Claim: the compiled checker refuses, by its positional rule for generic overloads, a valid pair whose more specific declaration returns an object type: `pin[\U extends Round\](x: U, y: Circle): Circle` beside `pin[\T extends Shape\](x: T, y: T): T`; walk loads and runs it
- Reproducer: ProjectFortress/tests/GenericReturnRuleHoldsWalk.fss
- Notes: siblings: R-398, R-499, R-1048. The specification states the rule as the compiled implementation's restriction, not the language's: two generic declarations of as many static parameters are compared with those identified by position. The pair meets the Return Type Rule at every instance. Climb batch 42's step 7 compiled the test at 5456aba7eb: the one library's checker gave 'For pin, the static parameters of [\U extends Round\](U, Circle)->Circle ... should correspond position by position' (its other error, `swap`'s, is R-1048's); the prelude stops first at `assert` (R-314). Walk passes the test.
