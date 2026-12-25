<!-- The record-landing workflow's evidence of the gap ledger: each row that 4b11603ba..f66edcb33 opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- noted: 322, 353, 365, 375, 513, 559, 1147, 1317, 1367, 1452, 1472, 1647, 1700, 1713
- rewritten: 368, 851, 1079, 1181, 1505, 1659
- closed as FIXED: 852, 1055, 1084, 1227, 1250, 1422, 1471, 1506, 1542, 1546, 1630, 1636, 1658, 1665, 1673, 1680, 1692, 1694, 1701, 1702, 1703, 1706, 1707, 1709, 1710, 1711, 1712, 1714, 1715, 1718, 1719, 1720, 1721, 1728, 1730, 1731, 1733, 1734, 1735, 1738, 1739
- opened: 1746, 1747, 1748, 1749, 1750, 1751, 1752, 1753, 1754, 1755, 1756, 1757, 1758, 1759, 1760, 1761, 1762, 1763, 1764, 1765, 1766, 1767, 1768, 1769, 1770, 1771, 1772, 1773, 1774, 1775, 1776, 1777, 1778, 1779, 1780, 1781, 1782, 1783, 1784, 1785, 1786, 1787, 1788, 1789, 1790, 1791, 1792, 1793, 1794, 1795

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 322, noted

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: an `atomic do … end` block, a `try … catch` or a `label` block as a call's argument after the first, where the arguments run in order, produces a class that fails verification on the compiled path: `VerifyError`, the stack's size at a branch target
- Reproducer: `ProjectFortress/compiler_tests/XXXAtomicBlockLaterArgument.test`
- Notes now: siblings: R-526. `CodeGen.forAtomicBlock`, `forTry` and `forLabel` branch from a handler, which clears the operand stack, to a label reached with the earlier arguments on it, so each needs an empty stack. `two(k, atomic do … end)`, `two(k, try boomVal(k) catch e Boom => e.code end)` and `two(k, label out … end out)` fail when the class loads. So does a generic call's first argument, `idt(label … end out)`: the closure stands below it. Not met in an arm of a `do … also`, in an argument that forks (`compiler_tests/AtomicEndsArmCompiled`) or as a `throw`'s value (`compiler_tests/ThrowTraitValue`). Walk is right. Workaround: bind the value first. full text: history, R-322
- The notes gained: needs an empty stack. `two(k, atomic do … end)`, `two(k, try boomVal(k) catch e Boom => e.code end)` and `two(k, label out … end out)` fail when the class loads. So does a generic call's first argument, `idt(label … end out)`: the closure stands below it. Not met in an arm of a `do … also`, in an argument that forks (`compiler_tests/AtomicEndsArmCompiled`) or as a `throw`'s value (`compiler_tests/ThrowTraitValue`). Walk is right. Workaround: bind the value first.; they lost: is right only on an empty stack. `two(k, atomic do … end)`, `two(k, try boomVal(k) catch e Boom => e.code end)` and `two(k, label out … end out)` fail when the class loads; the test's `bump`, `caught` and `left`. Not met in an arm of a `do … also`, nor in an argument that forks, which runs in a task on an empty stack (`compiler_tests/AtomicEndsArmCompiled`, `one_library_tests/TryInArmRungG`). W...

## Row 353, noted

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the compiled path cannot compile a `tryatomic` expression: `fortress compile` dies with `CompilerError: Can't compile TryAtomicExpr`, while walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXTryAtomicCodegenRungB.test`
- Notes now: `CodeGen.java` has no `forTryAtomicExpr`, so it falls through `NodeAbstractVisitor_void.forTryAtomicExpr` to `CodeGen.defaultCase` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1675-1677`, `throw sayWhat(x)`, at c124c6b65). Walk: `tryatomic do 1 + 1 end` yields 2, and `tryatomic do n += 1 end` in a `try` commits, `n=1`, at 1 and 4 threads (`SkepTryAtomicVal.fss` and `SkepTryAtomicState.fss` of `explorations/compile-ladder/rung-tryatomic/probes/skeptic/`, in the parent of `ab067d9b6`). It is all `tests/tryatomicTest.fss` and `tests/nestedTransactions3.fss` wait on; `tests/DrandomTryAtomicWalk.fss`, valid, stops so on the one library. full text: history, R-353
- The notes gained: it falls through `NodeAbstractVisitor_void.forTryAtomicExpr` to `CodeGen.defaultCase` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1675-1677`, `throw sayWhat(x)`, at c124c6b65). Walk: `tryatomic do 1 + 1 end` yields 2, and `tryatomic do n += 1 end` in a `try` commits, `n=1`, at 1 and 4 threads (`SkepTryAtomicVal.fss` and `SkepTryAtomicState.fss` of `explorations/compile-ladder/rung-tryatomic/probes/skeptic/`, in the parent of `ab067d9b6`). It is all `tests/tryatomicTest.fss` and `tests/nestedTransactions3.fss` wait on; `tests/DrandomTryAtomicWalk.fss`, valid, stops so on the one library.; they lost: the expression falls through `NodeAbstractVisitor_void.forTryAtomicExpr` to `CodeGen.defaultCase` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1675-1677`, `throw sayWhat(x)`, at c124c6b65), rc=1. Walk: `tryatomic do 1 + 1 end` yields 2, and `tryatomic do n += 1 end` in a `try` commits, `n=1`, at 1 and 4 threads (`explorations/compile-ladder/rung-tryatomic/probes/skeptic/...

## Row 365, noted

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a function with no declared return type whose body is an `if` of two object types fails at class load on the compiled path: `pick(b: Boolean) = if b then Box(1) else Pt(2) end` compiles and dies with `VerifyError: Bad return type`
- Reproducer: `ProjectFortress/compiler_tests/XXXUnionReturnRungS.test`
- Notes now: siblings: R-367, R-695. The method descriptor returns the union class `Union⟦Pt,Box⟧` (`NamingCzar.jvmTypeDesc`'s `forUnionType`), while `areturn` has `java/lang/Object` on the stack. A function expression dies so too, in its class's `apply`: `g = fn (n: ZZ32) => if flag(n) then Lo else Hi end`, called as `g(5)` (`explorations/perf-probes/names/programs/UnionClosure.fss`, run at c9d43626d0); one method that answers a name and a descriptor for both sides would hold the repair. Workaround: declare `: Object`; the program then prints `Box`, `Pt`. Walk runs both. full text: history, R-365
- The notes gained: `forUnionType`), while `areturn` has `java/lang/Object` on the stack. A function expression dies so too, in its class's `apply`: `g = fn (n: ZZ32) => if flag(n) then Lo else Hi end`, called as `g(5)` (`explorations/perf-probes/names/programs/UnionClosure.fss`, run at c9d43626d0); one method that answers a name and a descriptor for both sides would hold the repair. Workaround: declare `: Object`; the program then prints `Box`, `Pt`. Walk runs both.; they lost: `forUnionType`, `ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:1444-1447`, at c124c6b65) while `areturn` has `java/lang/Object` on the stack; where the joined `Object` is returned without a cast was not located. Workaround: declare `: Object`; the program then prints `Box`, `Pt`. Walk runs both. Probes `explorations/compile-ladder/rung-default-rendering/probes/skeptic/SkUnionRet...

## Row 368, rewritten (reproducer, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the compiled path refuses a whole imported Java class if a public method has a parameter or result type that no Fortress type maps: the import where the type is of another Java package, as `java.lang.Class` or `java.util.List`, the native-wrapper generator where it is a class of the helper's package
- Reproducer: `ProjectFortress/compiler_tests/XXXJavaImportBesideOtherPackage.test`
- Notes now: siblings: R-895, R-874, R-1250. `FortressMethodAdapter.visitMethod` skips a private method, not a package-private one. A public method over the helper class itself fails the wrapper, 'No Fortress type (yet) for foreign Java type descriptor ...', which names the method and its class (`toImplFFFF`; `compiler_tests/XXXJavaImportOwnClassType.test`); one over `Class<?>`, `java.util.List<?>` or `java.io.File` fails the import first, 'Attempt to import an API not in the repository: java.lang' (`java.util`, `java.io`). Whether such a method is skipped, or refused only where a program binds it, is not settled. Workaround: give each public helper a mappable signature.
- The notes gained: method, not a package-private one. A public method over the helper class itself fails the wrapper, 'No Fortress type (yet) for foreign Java type descriptor ...', which names the method and its class (`toImplFFFF`; `compiler_tests/XXXJavaImportOwnClassType.test`); one over `Class<?>`, `java.util.List<?>` or `java.io.File` fails the import first, 'Attempt to import an API not in the repository: java.lang' (`java.util`, `java.io`). Whether such a method is skipped, or refused only where a program binds it, is not settled.; they lost: method (`ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java:257-275`), not a package-private one. A public method over the helper class itself fails the wrapper, 'No Fortress type (yet) for foreign Java type descriptor' (`toImplFFFF`, `:295-302`); one over `Class<?>`, `java.util.List<?>` or `java.io.File` fails the import first, 'Attempt to import an API no...

## Row 375, noted

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the compiled path cannot compile an object expression: `o: Shape = object extends Shape end` stops `fortress compile` with `CompilerError: Can't compile ObjectExpr at file:line`
- Reproducer: `ProjectFortress/compiler_tests/XXXObjExprRungS.test`
- Notes now: siblings: R-570, R-127, R-128. `CodeGen.defaultCase` throws it: `CodeGen` has no `forObjectExpr`, and no pass lifts one into a declaration. The team's converter, `compiler/desugarer/ObjectExpressionVisitor.java`, went in `9e6082f875`. Its programs stay, `ProjectFortress/tests/objectCC*.fss`; nothing reads the switch `Shell.getObjExprDesugaring()` that `fortress desugar` sets. Walk runs it. Valid too: `tests/DottedMethodShadowsField.fss`, `tests/TraitFieldThroughReceiverWalk.fss`, `tests/ObjectExpressionFieldAppliedWalk.fss`, `tests/GetterNameInObjectExpressionWalk.fss`. Over two traits, code generation stops earlier, `emitDesc of type AND(A,B) failed` (R-570). full text: history, R-375
- The notes gained: one into a declaration. The team's converter, `compiler/desugarer/ObjectExpressionVisitor.java`, went in `9e6082f875`. Its programs stay, `ProjectFortress/tests/objectCC*.fss`; nothing reads the switch `Shell.getObjExprDesugaring()` that `fortress desugar` sets. Walk runs it. Valid too: `tests/DottedMethodShadowsField.fss`, `tests/TraitFieldThroughReceiverWalk.fss`, `tests/ObjectExpressionFieldAppliedWalk.fss`, `tests/GetterNameInObjectExpressionWalk.fss`.; they lost: an object expression into a declaration. The team's converter, `compiler/desugarer/ObjectExpressionVisitor.java` with four helpers, left on 2010-07-26 (`9e6082f875`; read it at `9e6082f875^`). Its programs stay, `ProjectFortress/tests/objectCC*.fss`; nothing reads the switch `Shell.getObjExprDesugaring()` that `fortress desugar` sets. Walk runs the same program, and `tests/DottedMethodShadowsFi...

## Row 513, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under `walk`, a generic trait's coercion that declares its own static parameter is not applied, unless it is a numeral coercion: `fR(x: WideR[\ZZ32\])` with a `TagROf[\String\]`, where `trait WideR[\T\]` declares `coerce[\S\](x: TagR[\S\])`, is refused, "Unification error"; the compiled run converts
- Reproducer: `ProjectFortress/tests/XXXCoercionOwnStaticRungK.fss`
- Notes now: siblings: R-389. The lifted coercion's static parameters are the trait's followed by its own (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/CoercionLifter.scala:151-153`); `Coercions.genericCoercionFor` skips one whose static parameters outnumber the target's, so `coercionFor` infers from the value alone and fails. A coercion generic over a numeral's four numbers, as `Gen[\T\]`'s, walk applies through `Coercions.numeralCoercions` with the four numbers bound as values (`tests/NumeralGenericOwnTypeWalk.fss`). The checker fixes the leading ones from the target's arguments, the rest from the value. The same for a type without static parameters.
- The notes gained: The same for a type without static parameters.

## Row 559, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: on the compiled path a generic declaration or a tuple at an intersection type dies loading its instance, 'Unable to read serialized data for Intersection⟦⟧', and the checker gives such an instance by six routes
- Reproducer: `ProjectFortress/compiler_tests/XXXCoverageReturnInferred.test`
- Notes now: siblings: R-448, R-616, R-1067. No class for one. Route 1, an intersection fixes a bare parameter: `pass[\X\](x: X): X` on `choose(m)`. 2, a bound meets an unrelated expected trait (`XXXInferBoundMeetsExpectedTrait`). 3, an overloaded function passed to `idy[\X\]`. 4, a function expression so typed (`XXXIntersectionClosureResult`). 5, two arrow arguments' meet, `tag2(fa, fb)` (`explorations/reviews/jvm-name-collisions-2026-12-17/probes/ChkMeetOrder.fss`); walk refuses it. 6, a tuple of a `typecase` clause's name, where the clause's type is beside the selector's (`XXXTypecaseNameTupleIntersection`) or above a union of more traits; refused in branches (`XXXTypecaseNameTupleBranches`).
- The notes gained: it. 6, a tuple of a `typecase` clause's name, where the clause's type is beside the selector's (`XXXTypecaseNameTupleIntersection`) or above a union of more traits; refused in branches; they lost: only this. 6, a tuple of a `typecase` clause's name, where the clause's type is beside the selector's (`XXXTypecaseNameTupleIntersection`) or above a union; refused in branches of numerals

## Row 851, rewritten (claim, status, reproducer, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: CONTESTED at the base, NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the compiled dispatcher infers a static parameter from an arrow type's parameter type at invariance, not contravariance: `which[\T extends Shape\](f: T -> ZZ32, b: Box[\T\])` is passed over for a `Shape -> ZZ32` beside a `Box[\Circle\]`, where walk runs it
- Claim at the base: the compiled dispatcher matches the domain of an arrow-typed parameter at invariance, not contravariance: `fortress.disable.contravariance`, true by default, gives an arrow's domain positions the variance 0, where the POPL 2019 paper's [M-Arrow-Arrow] flips it; by reading, not run
- Reproducer: `ProjectFortress/compiler_tests/XXXArrowDomainInferenceCompiled.test`
- Notes now: `fortress.disable.contravariance`, true by default (`repository/ProjectProperties.java`), gives an arrow's parameter positions the variance 0 (`OverloadSet.java:1340` at c9d43626d0). With it false the code generator stops at such a declaration, 'non-invariant inference with contravariance not implemented' (`:1953`). The team's `c35aac139` turned it off (`explorations/coordinator/map/dormant-code.md:186`). An arrow type without a static parameter is matched right: `which(f: Circle -> ZZ32)` takes a `Shape -> ZZ32` on both paths.
- The notes gained: `fortress.disable.contravariance`, true by default (`repository/ProjectProperties.java`), gives an arrow's parameter positions the variance 0 (`OverloadSet.java:1340` at c9d43626d0). With it false the code generator stops at such a declaration, 'non-invariant inference with contravariance not implemented' (`:1953`). The team's `c35aac139` turned it off (`explorations/coordinator/map/dormant-code.md:186`). An arrow type without a static parameter is matched right: `which(f: Circle -> ZZ32)` takes a `Shape -> ZZ32`; they lost: By reading, not run (`explorations/reviews/popl2019-rules-map.md`, finding 2, at 501140f96): `ProjectProperties.java:327-328` sets the flag; `OverloadSet.java:1188` passes 0, `INVARIANT` (`:989`), for the domain (the map's section 20 says covariant); its branch for a contravariant occurrence throws, 'non-invariant inference with contravariance not implemented' (`:1708-1709`). The team's `c35aac...

## Row 852, closed as FIXED

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: a declaration with two value parameters of one name loads on both paths: `f(x: ZZ32, x: ZZ32): ZZ32 = x` runs and `f(1, 2)` prints 2, under walk and …
- Claim at the base: a declaration with two value parameters of one name loads on both paths: `f(x: ZZ32, x: ZZ32): ZZ32 = x` runs and `f(1, 2)` prints 2, under walk and compiled
- Reproducer: `ProjectFortress/tests/TwoParametersOfOneNameRefused.test`
- Notes now: fixed `e8f82b5ac`; full text: history, R-852
- The notes gained: fixed `e8f82b5ac`; full text: history, R-852; they lost: siblings: R-1592. The text makes it a static error. `ExprDisambiguator.scala` gathers the names into a `Set[Id]` (`extractParamNames`, `:908-912` at 04d3f8648b). Two `Id`s of one text are equal whatever their spans, since `SpanInfo.equals` compares no field (`nodes/SpanInfo.java:46-55`), so the set drops the second before `checkForShadowingVars` (`:837-857`) sees it. A repair gives that check a...

## Row 1055, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path an object whose one value parameter has a tuple type dies when it is constructed, `ClassCastException` in its constructor: …
- Claim at the base: on the compiled path an object whose one value parameter has a tuple type dies when it is constructed, `ClassCastException` in its constructor: `Holder((1, 2)).pr` for `object Holder(pr: (ZZ32, ZZ32))`; walk gives the pair
- Reproducer: `ProjectFortress/compiler_tests/ObjectTupleValueParameterCompiled.test`
- Notes now: fixed `374bc8ac3`; full text: history, R-1055
- The notes gained: fixed `374bc8ac3`; full text: history, R-1055; they lost: siblings: R-397, R-992. 'ClassCastException: class …FZZ32 cannot be cast to class AnyTuple⟦2⟧ … at Holder.<init>(…:4)': the factory passes the pair's elements as two JVM parameters (`compiler/codegen/CodeGen.java:4824` at 647163a9c4, 'if only a single parameter which is a tuple, signature will give them individually'), and the constructor casts the first to the tuple. Alike on the base and afte...

## Row 1079, rewritten (claim, reproducer, notes)

- Section: 15. Performance and program shape. Status: NEGATIVE-BOUNDED. Class: design limit (library).
- Claim: compiled, the first array of each new size makes its classes anew, since a size is part of an instance class's name: `array[\RR64\](k)` loads 39 classes, about 40 ms, at each new length `k`
- Claim at the base: compiled, `array1[\RR64,n\]` makes the `Array1` classes of all eight number types at each new size `n`, since its `typecase` tests one arm after another, `RR64` last, and each test loads its arm's classes: 269 classes made for the arrays page's `Dot`, 153 for `Arr`
- Reproducer: explorations/compile-ladder/plan-44/probes/ManySizes.fss
- Notes now: Counted against the one library in the log of `-Xlog:class+load`: 6,729 classes for `k` from 1 to 100, 4,797 for 1 to 50. Timed at one thread, `k` from 1 to 200: 7.4 to 8.5 s the first time, 0.013 s the second (`explorations/compile-ladder/rung-loader-first-error-array-witness/REPORT.md`, "3. The array factories' witness", with the machine). `RR64` elements and rank 1 only. The factories add no class of another number type: since `f915db8ac1` the `typecase` of `array1` (`Library/FortressLibrary.fss`) tests a witness that holds no length.
- The notes gained: Counted against the one library in the log of `-Xlog:class+load`: 6,729 classes for `k` from 1 to 100, 4,797 for 1 to 50. Timed at one thread, `k` from 1 to 200: 7.4 to 8.5 s the first time, 0.013 s the second (`explorations/compile-ladder/rung-loader-first-error-array-witness/REPORT.md`, "3. The array factories' witness", with the machine). `RR64` elements and rank 1 only. The factories add no class of another number type: since `f915db8ac1` the `typecase` of `array1` (`Library/FortressLibrary.fss`) tests a witness that holds no length.; they lost: Seen once, in the page's scratch tree (the reproducer, sections 6 and 11), by the loader's flag `fortress.bytecodes.expanded.directory`, which saves its classes. `array1` (`Library/FortressLibrary.fss:2854-2865` at 835caab15) tests `__thrower[\Array1[\T,0,s0\]\]` against `() -> Array1[\X,0,s0\]` for the eight number types. `Dot`, over `Array1[\RR64,0,1000\]`, made `Array1⟦X,0,1000⟧` for all eig...

## Row 1084, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a function whose arrow type of no parameters coerces to its parameter's, as `() -> ZZ32` at `() -> ZZ64`, dies when called: the …
- Claim at the base: on the compiled path a function whose arrow type of no parameters coerces to its parameter's, as `() -> ZZ32` at `() -> ZZ64`, dies when called: the coercion's function expression reads its own parameter as a top-level variable, 'NoClassDefFoundError: XXXArrowCoercionThunk$CoercionDesugarer#1'
- Reproducer: `ProjectFortress/compiler_tests/ArrowCoercionThunk.test`
- Notes now: fixed `374bc8ac3`; full text: history, R-1084
- The notes gained: fixed `374bc8ac3`; full text: history, R-1084; they lost: siblings: R-315. The coercion desugarer wraps the argument in `fn x => coerce(f(x))`, `x` of the domain type (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/CoercionDesugarer.scala:165`, `:184`); at the domain `()` the wrapper's `apply` reads `x` as a member of the component's class; not traced further. The base's code and rung W's alike; at one parameter the coercion runs (`compiler_...

## Row 1147, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk loads a unit that imports two declarations of one signature from two apis, and runs one of the two bodies by no rule of the language: `import ImportsDuplicateSignatureA.{...}` and `import ImportsDuplicateSignatureZ.{...}`, each declaring `pick(x: ZZ32): String`, print one api's body
- Reproducer: `ProjectFortress/tests/XXXImportsDuplicateSignatureWalk.fss`
- Notes now: siblings: R-1142, R-813, R-1267, R-1287, R-1288. P-181: two imports of one signature are refused as duplicates. The set that joins a unit's declarations of a name with its imports adds an import that declares the name once as checked already (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildTopLevelEnvironments.java:179` at ad7490902), so it is compared with nothing. Checking it refuses the pair, and also `Library/QuickCheck.fss` (R-1287) and two team tests (R-1288), so it waits for their repair. The compiled checker refuses the pair, 'There are multiple declarations of pick'. An operator too: one import's functional method beside another's function.
- The notes gained: An operator too: one import's functional method beside another's function.

## Row 1181, rewritten (claim, class, spec, reproducer, found by, notes)

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: an import alias of a variable or an operator binds nothing on both paths: after `import SkVarApi.{counter => ctr}` a use of `ctr` is refused, 'Variable ctr is not defined.', and `import A.{ opr + => BOXPLUS }` leaves `BOXPLUS` the library's alone; an alias of a type or an object binds
- Claim at the base: an import alias binds nothing: the implementation's `=>` form parses, but after `import SkVarApi.{counter => ctr}` both paths refuse a read and an assignment of `ctr`, `Variable ctr is not defined.`
- Reproducer: `ProjectFortress/tests/XXXImportAliasOperatorWalk.fss`
- Notes now: siblings: R-13, R-1775, R-1777. The variable: `explorations/compile-ladder/rung-export-var/probes/skeptic/SkAlias.fss`, in the parent of `ab067d9b6`. The operator: walk 'Failed to find any matching overload', compiled 'Could not check call to operator'. Name binding keeps the aliases of the functions and the types that an import names (`ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TopLevelEnv.java`, `addAliasesFrom`), and none of a variable (`aliasIds`); why an operator's is not found there was not looked at. An aliased function: walk runs it (`tests/ImportAliasFunctionWalk.fss`).
- The notes gained: R-13, R-1775, R-1777. The variable: `explorations/compile-ladder/rung-export-var/probes/skeptic/SkAlias.fss`, in the parent of `ab067d9b6`. The operator: walk 'Failed to find any matching overload', compiled 'Could not check call to operator'. Name binding keeps the aliases of the functions and the types that an import names (`ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TopLevelEnv.java`, `addAliasesFrom`), and none of a variable (`aliasIds`); why an operator's is not found there was not looked at. An aliased function: walk runs it (`tests/ImportAliasFunctionWalk.fss`).; they lost: R-13. The parser's `AliasedSimpleName` (`ProjectFortress/src/com/sun/fortress/parser/Compilation.rats:308-336` at c124c6b65) takes `=>` where the specification writes `as` (R-13). The `=>` form fails with `Seq is undefined.` (`explorations/alias-units-probes/p12_import_arrow.fss`, in the parent of `e879b6a44`). Both paths refuse `ctr` at 1 and 4 threads (`explorations/compile-ladder/rung-export...

## Row 1227, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (tools).
- Claim: `fortress api` departs from the Working Draft's text on generated apis: it declares what another exported api declares, as `run`
- Reproducer: `ProjectFortress/src/com/sun/fortress/nodes_util/ApiMakerJUTest.java`
- Notes now: fixed `5207d47c8`; full text: history, R-1227
- The notes gained: fixed `5207d47c8`; full text: history, R-1227; they lost: siblings: R-320, R-1034, R-1605. `fortress api Blargh.fss`, for a component that exports `Executable`, prints 'run(): ()'. The Working Draft: the generated api holds what is "not declared in other APIs exported by C". The revised chapter 2 states the tree's behaviour (Appendix I, `revival-environment`). Run at `3b907f8559`. The compiled export check refuses the component with the written api: '...

## Row 1250, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: the native-wrapper generator's refusal of a Java method with an unmapped type names the type and not the method: 'No Fortress type (yet) for foreign …
- Claim at the base: the native-wrapper generator's refusal of a Java method with an unmapped type names the type and not the method: 'No Fortress type (yet) for foreign Java type descriptor ...'
- Reproducer: `ProjectFortress/compiler_tests/XXXJavaImportOwnClassType.test`
- Notes now: fixed `5207d47c8`; full text: history, R-1250
- The notes gained: fixed `5207d47c8`; full text: history, R-1250; they lost: siblings: R-368, the refusal of the whole import. `toImplFFFF` is given the method's name and throws with the type's descriptor alone (`ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java:295-302`, at e0b8983db). Its fix, naming the method from `inputClassName` and `method_name` there, passed an `XXX` compile test of a helper whose class has a public method...

## Row 1317, noted

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk an untyped binding of an `if` whose branches end in a numeral and a value of a wider type takes the taken numeral at its own default: `y = if c then 1 else k end` for `k: ZZ64` binds the `ZZ32` 1, where `k` fixes the type and the numeral converts into `ZZ64`
- Reproducer: `explorations/reviews/numeral-places-audit/walk/NpIf.fss`
- Notes now: siblings: 1296. Walk evaluates one result. A join whose results are numerals alone gives the taken numeral at the narrowest default of them all, read from the tree (`Evaluator.numeralJoin`, `Numerals.atJoin`, at 61a4803b56 on wip/rung-walk-numeral-places), but a typed result's type is known only where its branch runs: cell if.11 of `explorations/reviews/numeral-places-audit-2026-12-08.md`; walk takes the checker's static types only after the switch-over. Workaround: bind the numeral at the type first, `w: ZZ64 = 1`. So with an element of a tuple: `(a, b) = if c then ("one", r) else ("two", 0) end` for `r: RR64` binds the `ZZ32` 0.
- The notes gained: So with an element of a tuple: `(a, b) = if c then ("one", r) else ("two", 0) end` for `r: RR64` binds the `ZZ32` 0.

## Row 1367, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a call dispatched over a plain declaration and one generic in an `opr` static parameter runs the plain one where the generic one is more specific: `pickO(o)` for an `OpBox[\+\]` runs `pickO(x: Shape)`, not `pickO[\opr ODOT\](x: OpBox[\ODOT\])`
- Reproducer: ProjectFortress/tests/XXXGenericArmOprWalk.fss
- Notes now: siblings: R-761, R-1157. The `bool` half is fixed (`tests/GenericArmBoolWalk.fss`). The generic arm is no candidate: inference unifies an instance's static arguments without its `opr` ones (`interpreter/evaluator/types/FTraitOrObject.java:300`, `getTypeParams()`), `FTypeOpr.unifyStaticArg` is unimplemented, and with both repaired in a trial an instance still declares `x: OpBox[\ODOT\]`, since `EvalType.forOpArg` (`interpreter/evaluator/EvalType.java:323-325`) makes the operator of the written name and reads no binding: 'got arg OpBox[\+\] of type OpBox[\+\]'. Compiled, the checker accepts it and the dispatch runs the plain one too (R-1568). Its call alone stops: 'Unification error'.
- The notes gained: Its call alone stops: 'Unification error'.

## Row 1422, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, an overloaded function returned at a declared arrow type dies where its result is called, 'IncompatibleClassChangeError': `getH(): ZZ32 -> …
- Claim at the base: compiled, an overloaded function returned at a declared arrow type dies where its result is called, 'IncompatibleClassChangeError': `getH(): ZZ32 -> ZZ32 = hh` for `hh(x: ZZ32)` beside `hh(x: Any)`, then `getH()(z)` (walk prints 1)
- Reproducer: `ProjectFortress/compiler_tests/OverloadedFnValueReturned.test`
- Notes now: fixed `c37b63a42`; full text: history, R-1422
- The notes gained: fixed `c37b63a42`; full text: history, R-1422; they lost: siblings: R-448. Where no call's parameter receives the name, its closure is the overloaded function at the arrow joined over its declarations, here `Any -> ZZ32` (`CodeGen.forFnRef`, `OverloadSet.getArrow`), and only a call through a local variable that holds it casts it (`compiler/codegen/CodeGen.java:9992-9998` at 5627679dd2); a return passes it on uncast: 'Class ...$\=hh{...}...Arrow⟦AnyTyp...

## Row 1452, noted

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker types a quotient of integer numerals that the fold leaves as a `QQ` value, not as a constant whose default is `QQ`, at a call, a join and an array literal's element: `k(7/2)` runs `k(x: Any)` beside `k(x: RR64)`, and `b: RR64[2] = [1/2 1]` is refused
- Reproducer: none
- Notes now: siblings: R-1374, R-1399, R-1416. A folded quotient converts as a numeral does: `k(7/2)` runs `k(x: RR64)`, `two(7/2, 2.5)` for `two[\T\](a: T, b: T)` and `if c then 2.5 else 7/2 end` take `RR64`, and at a typed array place it converts into the element type. Compiled on the base 0f595ad34f: 'k(7/2): k Any QQ 7/2', 'two(7/2, 2.5): QQ 7/2, QQ 5/2'; on climb batch 40b's merged code, after R-1374's fix, 'k(7/2): k Any', 'two(7/2, 2.5): QQ'; its gate's step 7: `tests/NumeralJoinQuotientWalk.fss:18` gives `QQ` 7/2, and `tests/FoldedQuotientAtParameterWalk.fss:15`, `:17` are refused, 'Right-hand side has type Array1[\OR(QQ,RR64),0,2\]'. Walk runs all. So in tuples: `(1, 2)` beside `(1/3, 4)`.
- The notes gained: So in tuples: `(1, 2)` beside `(1/3, 4)`.

## Row 1471, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: a draw of `drandom` or `drandomZZ32` inside an `atomic` block that a conflict makes run again draws again, so its value, and on the compiled path …
- Claim at the base: a draw of `drandom` or `drandomZZ32` inside an `atomic` block that a conflict makes run again draws again, so its value, and on the compiled path every later draw of its task, depends on the schedule, on both paths
- Reproducer: `ProjectFortress/compiler_tests/DrandomAtomicRetryCompiled.test`
- Notes now: fixed `42ac55f41`; walk: `tests/DrandomAtomicRetry.fss`, `tests/DrandomTryAtomicWalk.fss`; full text: history, R-1471
- The notes gained: fixed `42ac55f41`; walk: `tests/DrandomAtomicRetry.fss`, `tests/DrandomTryAtomicWalk.fss`; full text: history, R-1471; they lost: An abandoned evaluation's effects are discarded (the section), and the curator decided that a draw depends on its task's place, not on the schedule; the draw advances the dot product outside the transaction (`runtimeSystem/BaseTask.java:108-111`, walk's `interpreter/evaluator/tasks/BaseTask.java:61-64`, at 6cc4619103). `for i <- 0#4000 do atomic do acc := acc + drandomZZ32(1000) end end`: walk...

## Row 1472, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `CMP` of a bounded range and a left range dies at run time, `NoSuchMethodError: ... Union$RTTIc.factory(RTTI, RTTI, RTTI)`, in `LeftScalarRange`'s `FORWARD_CMP`: `(0#3) CMP (1:)` and `(2:) CMP (0#5)`; walk answers `Unordered` for each
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryRunRangeAgainstLeftRange.test`
- Notes now: siblings: R-512. The binding `if otherLeft <- other.left then typecase ... end` of `LeftScalarRange.FORWARD_CMP` (`Library/RangeInternals.fss:717-730`, at 6cc4619103) answers one of three comparison objects, and the arrow class of its closure calls `Union$RTTIc.factory` with three RTTIs, which no method of that class takes. The old code at 76ef521a45 dies the same way, so the rename at `Library/FortressLibrary.fss:4456`, which `(0#3) CMP (1:)` passes through, neither causes nor repairs it; it is the wall that keeps `tests/RangeTest.fss` off the compiled list. So does, under either library, a tuple that holds a conditional of three objects: `(if … Sq elif … Ci else El end, k)`.
- The notes gained: So does, under either library, a tuple that holds a conditional of three objects: `(if … Sq elif … Ci else El end, k)`.

## Row 1505, rewritten (reproducer, notes)

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a generic declaration of one parameter of an unbounded type runs in place of a varargs declaration whose expansion is more specific: beside `f(xs: ZZ32...)`, `f(a)`, `f(a, a)` and `f()` for `a: ZZ32` run `f[\T\](x: T)`
- Reproducer: `explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeVarargsBesideGenericOne.fss`
- Notes now: siblings: R-1309, R-1506. The expansions at one, two and no arguments, `(ZZ32)`, `(ZZ32, ZZ32)` and `()`, lie strictly inside the generic's declared domain, so the varargs declaration is the more specific at each. At d90e35fd11 walk prints `f[T](x: T)` at all five calls of the probe; `f(s)` and `f(a, s)` rightly run the generic. Compiled against the one library, every call is right: `one_library_tests/VarargsBesideGenericOneParameter.test`.
- The notes gained: R-1309, R-1506. The expansions at one, two and no arguments, `(ZZ32)`, `(ZZ32, ZZ32)` and `()`, lie strictly inside the generic's declared domain, so the varargs declaration is the more specific at each. At d90e35fd11 walk prints `f[T](x: T)` at all five calls of the probe; `f(s)` and `f(a, s)` rightly run the generic. Compiled against the one library, every call is right: `one_library_tests/VarargsBesideGenericOneParameter.test`.; they lost: 1309, 1506. The expansions at one, two and no arguments, `(ZZ32)`, `(ZZ32, ZZ32)` and `()`, lie strictly inside the generic's declared domain, so the varargs declaration is the more specific at each. At d90e35fd11 walk prints `f[T](x: T)` at all five calls of the probe; `f(s)` and `f(a, s)` rightly run the generic. Against the one library the compiled run is right at `f(a)`, R-1506 for the rest.

## Row 1506, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `f(a, a)` for `a: ZZ32` runs `f[\T\](x: T)` beside the more specific `f(xs: ZZ32...)`, and `f()` then dies, …
- Claim at the base: compiled against the one library, `f(a, a)` for `a: ZZ32` runs `f[\T\](x: T)` beside the more specific `f(xs: ZZ32...)`, and `f()` then dies, 'AbstractMethodError: ... does not define or inherit an implementation of ... apply()'
- Reproducer: `ProjectFortress/one_library_tests/VarargsBesideGenericOneParameter.test`
- Notes now: fixed `5207d47c8`; the commit is that of the test; the commit that mended the dispatch is not known; full text: history, R-1506
- The notes gained: fixed `5207d47c8`; the commit is that of the test; the commit that mended the dispatch is not known; full text: history, R-1506; they lost: siblings: 1086, 1228, 1308, 1505. At d90e35fd11 `f(a)` runs the varargs body, as it should. The mechanism is not read; `CodeGen.partitionByArgCount` groups declarations by their number of parameters, a varargs one counted once (R-1086's notes). The prelude refuses the varargs parameter. Walk runs the generic at every call, R-1505. On 04d3f8648b and 23f5436ec4 the probe runs the right declaratio...

## Row 1542, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, `throw f()` where `f`'s declared result is an exception trait, as `mkOdd(): UncheckedException`, fails the JVM's verification as its class …
- Claim at the base: compiled, `throw f()` where `f`'s declared result is an exception trait, as `mkOdd(): UncheckedException`, fails the JVM's verification as its class loads: the trait's value is passed where the thrown wrapper's constructor takes `FValue`, 'VerifyError: Bad type on operand stack'; walk catches it
- Reproducer: `ProjectFortress/compiler_tests/ThrowTraitValue.test`
- Notes now: fixed `c37b63a42`; full text: history, R-1542
- The notes gained: fixed `c37b63a42`; full text: history, R-1542; they lost: With rung F's patch on either library, and at cc98657cc4 on the one library, `fortress compile` and `run` of the probe: 'VerifyError: Bad type on operand stack ... SkThrowTraitValue.run()... @7: invokespecial ... Type 'fortress/FortressLibrary$UncheckedException' (current frame, stack[2]) is not assignable to 'com/sun/fortress/compiler/runtimeValues/FValue''; at 50 the fall-back verifier refuse...

## Row 1546, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a generic dotted method called with two numerals dies: `o.m(1, 2)` for `m[\U\](x: U): String` in `object O` raises …
- Claim at the base: on the compiled path a generic dotted method called with two numerals dies: `o.m(1, 2)` for `m[\U\](x: U): String` in `object O` raises `ClassCastException`, a `ZZ32` cast to `NaturalNumeral[\1,10,1\]`; walk prints its result
- Reproducer: `ProjectFortress/compiler_tests/NumeralTupleJoinAtTypeParameter.test`
- Notes now: fixed `20da3df3f`; full text: history, R-1546
- The notes gained: fixed `20da3df3f`; full text: history, R-1546; they lost: siblings: R-1482, R-1315. The prelude, at 6659c41856 and cc98657cc4: the frame `\=ConcreteTuple?...NaturalNumeral?1,10,1?,...NaturalNumeral?1,10,2??.castTo`, called from `run`, so `U` is fixed at the numerals' own types while the arguments arrive as `ZZ32` values, as R-1482 finds for one numeral against the one library. The same with a plain `m(a: ZZ32, b: ZZ32)` beside it; at top level the cal...

## Row 1630, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: on the compiled path the class loader renames a field read after a static parameter of the code around it: in `get[\nat n\](x: Bx): ZZ32 = x.n` for …
- Claim at the base: on the compiled path the class loader renames a field read after a static parameter of the code around it: in `get[\nat n\](x: Bx): ZZ32 = x.n` for `object Bx(n: ZZ32)`, `get[\3\](Bx(7))` dies, 'NoSuchMethodError: ... FZZ32 FieldNamedAsSize$Bx.3()', where walk prints 7
- Reproducer: `ProjectFortress/compiler_tests/FieldNamedAsStaticParameter.test`
- Notes now: fixed `161dcd700`; full text: history, R-1630
- The notes gained: fixed `161dcd700`; full text: history, R-1630; they lost: The loader's stamp translates a called method's name through the instance's static arguments (`runtimeSystem/MethodInstantiater.java:284`, `xlation.getMethodName`; `InstantiationMap.java:33-44` and `:365-384`, at e95e207f4e), so the getter `n` becomes `3`, read in the code. Probe at e95e207f4e, the program above with `run()` printing REACHED, the call and PASS: `bin/fortress compile` exits 0, `...

## Row 1636, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a generic operator whose name holds a slash, as `opr ///[\X extends Object\](a: X, b: X)`, kills its caller's class load, 'ClassFormatError: …
- Claim at the base: compiled, a generic operator whose name holds a slash, as `opr ///[\X extends Object\](a: X, b: X)`, kills its caller's class load, 'ClassFormatError: Illegal class name "SlashGeneric⚙$///..."'
- Reproducer: `ProjectFortress/compiler_tests/GenericOperatorSlash.test`
- Notes now: fixed `161dcd700`; full text: history, R-1636
- The notes gained: fixed `161dcd700`; full text: history, R-1636; they lost: Walk prints 'generic'. The template's class takes the operator's name unescaped (`runtimeSystem/Naming.java`, `genericFunctionPkgClass`), and the name's mangling reads `/` as a package's separator. On the base e95e207f4e and after C6. A plain operator of such a name runs, as the library's string `//` does. Workaround: another operator name.

## Row 1647, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a dotted method of no parameters beside one whose lone parameter has the type `Any` is not read by the Subtype Rule: `k(x: Any): String` beside `k(): ZZ32` in an object loads, though the call's argument `()` lies below `Any`; the compiled checker refuses the pair
- Reproducer: `ProjectFortress/tests/XXXReturnRuleDottedAnyBesideNullaryRefusedWalk.fss`
- Notes now: siblings: R-1577, R-1648. `OverloadedFunction.methodPairValid` leaves out a method of no parameters beside one of one, which two functions are read with (`acrossLengths`). Read too, it refused the library's `Box[\T\]` (`Library/FortressLibrary.fss:5436` at 23f5436ec4): after the desugarer walk cannot tell a field's getter `val()` and setter `val(param_val: T)`, which the checker reads as kinds apart (`OverloadingChecker.checkProvider`), from two methods. The checker's half: `tests/NullaryBesideLoneParameterRefused.fss`. Beside an inherited `m()`, which the Meet Rule refuses, `O.m()` runs either, from run to run; an `override m(x: Any): ()` there loads. An inherited `m(x: ())` alike.
- The notes gained: An inherited `m(x: ())` alike.

## Row 1658, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a component's untyped parameter that its exported api's declaration types, where another parameter of the declaration has …
- Claim at the base: the compiled checker refuses a component's untyped parameter that its exported api's declaration types, where another parameter of the declaration has an array type: api `f(a: RR64[3], n: ZZ32): ZZ32`, component `f(a: RR64[3], n): ZZ32 = n`, 'Missing parameter type for n'
- Reproducer: `ProjectFortress/one_library_tests/ApiTypesUntypedBesideArray.test`
- Notes now: fixed `a339c50d7`; full text: history, R-1658
- The notes gained: fixed `a339c50d7`; full text: history, R-1658; they lost: siblings: 405. The text expands each construct of an exported api's declaration to include the api's types. `ApiTypeExtractor.sameParamTypes` (`scala_src/typechecker/ApiTypeExtractor.scala:207-219`) compares the parameter types by `ExportChecker.equalTypes`; read in the code, not run apart: the api's index holds its normalized `Array1[\RR64,0,3\]` and the component is read before its normalizat...

## Row 1659, rewritten (reproducer)

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: both paths refuse a component's own trait or object whose name an on-demand import offers, the library's own names among them: `trait T end` beside `import ReachB.{...}`, whose api declares a `trait T`, 'Type name may refer to: T, ReachB.T'
- Reproducer: `ProjectFortress/tests/XXXImportLocalCollision.fss`

## Row 1665, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a call of an operator that two on-demand imports bring, one as a trait's functional method and one as a top-level declaration, stops with …
- Claim at the base: under walk, a call of an operator that two on-demand imports bring, one as a trait's functional method and one as a top-level declaration, stops with an InterpreterBug, '** bug! Expect all oprefs to be top level'
- Reproducer: `ProjectFortress/tests/OnDemandOperatorMethodBesideFunctionWalk.fss`
- Notes now: fixed `8730a8638`; full text: history, R-1665
- The notes gained: fixed `8730a8638`; full text: history, R-1665; they lost: siblings: R-184. At 8d28c2eb3a: `import DfmOprT.{...}` with `opr CIRCLEDAST(x: Any, y: Any)` beside `import DfmShapes.{...}`, whose `trait Rd` declares `opr CIRCLEDAST(self, other: Rd)`. The bug is `Evaluator.getOp`'s check of the reference's lexical depth (`interpreter/evaluator/Evaluator.java:1159`). A function in place of the operator runs (`DfmPlain.fss`), and so does the operator imported...

## Row 1673, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-BOUNDED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker never finds two written types with a type parameter alike, the same text twice included, so …
- Claim at the base: the compiled checker never finds two written types with a type parameter alike, the same text twice included, so `TypeSchemaAnalyzer.removeDuplicates`, which drops the duplicates from the type of a reference, keeps them
- Reproducer: `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzerJUTest.scala`
- Notes now: fixed `b5d7c8326`; full text: history, R-1673
- The notes gained: fixed `b5d7c8326`; full text: history, R-1673; they lost: `syntacticEqGeneric` (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:274` at 80be5e7e54) instantiates each bound with the type's static arguments (`:301`); a bound declares no static parameter, so `staticInstantiation` answers `None` (`useful/STypesUtil.scala:752`). In a Scala program over `TypeParser.typeSchema`, `syntacticEq` of `[T]List[T]` with itself is `fal...

## Row 1680, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (tools).
- Claim: `ant compileAll` keeps the class files of a deleted Java or Scala source in `ProjectFortress/build`, so a test that reads every built class judges …
- Claim at the base: `ant compileAll` keeps the class files of a deleted Java or Scala source in `ProjectFortress/build`, so a test that reads every built class judges code that the tree no longer has, and passes or fails by the build's history
- Reproducer: `ProjectFortress/src/com/sun/fortress/useful/BuildSweepJUTest.java`
- Notes now: fixed `5246a31dd`; full text: history, R-1680
- The notes gained: fixed `5246a31dd`; full text: history, R-1680; they lost: no step of `compileAll` removes a class without a source (`build.xml:808-860` at `68de004c44`). There, over a build of `a45ec22ded`, the 22 classes of 19 deleted sources stayed, and `ant testOnly -DtestPattern=MethodSizeJUTest` failed: "HygienicRenamer.walk is 11599 bytes of bytecode, more than 8000". After `ant clean` and `ant compileAll` it passed. `${build}` is on the compile class path (`bu...

## Row 1692, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk a program that imports by name an operator that the library declares too never starts: `import PlusOf.{Foo, opr +}`, for a component's own …
- Claim at the base: under walk a program that imports by name an operator that the library declares too never starts: `import PlusOf.{Foo, opr +}`, for a component's own `opr +(a: Foo, b: Foo): ZZ32`, leaves the loader in an endless loop with no message; with `import PlusOf.{...}` it prints 7, and compiled it prints 7
- Reproducer: `ProjectFortress/tests/ImportedOperatorNamedAsLibrarysWalk.fss`
- Notes now: fixed `8730a8638`; full text: history, R-1692
- The notes gained: fixed `8730a8638`; full text: history, R-1692; they lost: siblings: R-1665. The fixed point of `Driver.evalComponent` (`interpreter/Driver.java:198-207`, at fa0f616657), seen in stack dumps of two programs. Read: `DesugarerVisitor.injectAtTopLevel` (`:438-458`) drops a name that two sources give differently into `excludedImportNames`; the import by name (`Driver.java:301`) and `injectLibraryTraits` (`:339-353`) put it back without looking there. A typ...

## Row 1694, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a numeral in a pair of one branch, beside a number of another type than `ZZ32` in the other branch's pair, dies where the pair is bound to …
- Claim at the base: compiled, a numeral in a pair of one branch, beside a number of another type than `ZZ32` in the other branch's pair, dies where the pair is bound to names, 'NoClassDefFoundError: fortress/FortressLibrary$v': `(s, z) = if c then ("one", first) else ("two", 0) end` for `first: RR64`; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/NumeralTupleUnlikeDefaults.test`
- Notes now: fixed `20da3df3f`; full text: history, R-1694
- The notes gained: fixed `20da3df3f`; full text: history, R-1694; they lost: siblings: 1608, 1030. At f39d660f13, under either library; at `ZZ` alike, at `ZZ32` it runs. The binding calls the class of the coercion itself, `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])` of `RR64`, where other places of a numeral have the coercion's body compiled with the numbers put in. In that class `v` is a `ZZ`, and `CodeGen.isSizeInValuePosition` (`CodeGen.java:8364-837...

## Row 1700, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker takes or refuses a call by the order of an overloaded function's declarations: `give(hh, true)`, for `give[\T, U\](f: T -> U, y: U): U`, compiles where `hh(x: ZZ64): Boolean` stands before `hh(x: ZZ32): ZZ32`, and is refused where it stands after it
- Reproducer: `ProjectFortress/compiler_tests/XXXOverloadedFnValueBesideResult.test`
- Notes now: siblings: R-1491, R-1746. The refusal: 'fits the call's arguments at more than one instance, [\ZZ32, OR(ZZ32,Boolean)\] and [\ZZ64, Boolean\]'. The attempt by subtyping finds both. The attempt with coercion (`Functionals.checkApplicableWithCoercion`, `select`) takes the solver's first branch for the whole value, and holds only where that branch's result is `Boolean`. From five declarations on, the branch goes by hashes, the numbers of the inference variables: what the component declares before the call decides. The order must not decide; which verdict is right is open: one instance has no union, and the arrows give two. `OverloadedFnValueBesideResult.test` holds the other order.
- The notes gained: R-1491, R-1746.; they lost: R-1491.

## Row 1701, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses to bind two names to an expression whose results are tuples of numerals with unlike defaults at one position: `(a, b) = …
- Claim at the base: the compiled checker refuses to bind two names to an expression whose results are tuples of numerals with unlike defaults at one position: `(a, b) = if c then (1, 2) else (3000000000, 4) end`, 'Right-hand side has type OR((NaturalNumeral[\1,10,1\], …'; walk gives each tuple its own defaults
- Reproducer: `ProjectFortress/compiler_tests/NumeralTupleUnlikeDefaults.test`
- Notes now: fixed `20da3df3f`; walk: `tests/NumeralJoinNarrowestWalk.fss`; full text: history, R-1701
- The notes gained: fixed `20da3df3f`; walk: `tests/NumeralJoinNarrowestWalk.fss`; full text: history, R-1701; they lost: siblings: R-1608, R-1317, R-1694. The text: numerals in the branches take the narrowest default that holds them all, so 1 is a `ZZ64`; under walk it is a `ZZ32`. `Functionals.tupleJoin` (`scala_src/typechecker/impls/Functionals.scala:1511` at 23f5436ec4) gives each tuple its defaults and asks that the tuples then have one type. The defaults of the numerals at one position together (`numeralDefa...

## Row 1702, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled export check refuses an object whose field is `var x: ZZ32 = 1` or `x: ZZ32 := 1` where its api declares `settable x: ZZ32`, 'due to …
- Claim at the base: the compiled export check refuses an object whose field is `var x: ZZ32 = 1` or `x: ZZ32 := 1` where its api declares `settable x: ZZ32`, 'due to different field x', though the field has an implicit setter
- Reproducer: `ProjectFortress/compiler_tests/ExportSettableFieldByMutableField.test`
- Notes now: fixed `a339c50d7`; full text: history, R-1702
- The notes gained: fixed `a339c50d7`; full text: history, R-1702; they lost: siblings: 844. "A field declaration is satisfied by a (possibly implicit) getter and/or setter declaration, depending on whether the field is declared to be hidden and/or settable by the exported declaration"; a mutable field has a setter (`basic/objects.tex`, "Field Declarations"). `ExportChecker.equalLValue` compares the modifiers other than `var`, so `settable` differs from none, and `fieldB...

## Row 1703, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: both paths accept, in the body of a trait or object, a naked name of a getter that the type provides where a top-level variable or function has the …
- Claim at the base: both paths accept, in the body of a trait or object, a naked name of a getter that the type provides where a top-level variable or function has the name: beside a top-level `v: ZZ32 = 7`, `g(): ZZ32 = v` in `object O` with `getter v(): ZZ32 = 1` dies under walk, 'CastError', and compiled reads 7
- Reproducer: `ProjectFortress/tests/GetterNamedNakedRefusedWalk.test`
- Notes now: fixed `e8f82b5ac`; full text: history, R-1703
- The notes gained: fixed `e8f82b5ac`; full text: history, R-1703; they lost: siblings: 126, 1640. A getter is a dotted method declaration, which shadows there a top-level declaration, and the note in `basic/traits.tex`, "Method Declarations": "Getters must always be called with the special syntax: receiver.getterName". Without the top-level name both paths refuse, 'Variable v is not defined.' The same for an inherited getter or abstract field; there the compiled checker...

## Row 1706, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a parameter of type `()` that its body reads dies when the body runs, 'NoClassDefFoundError: Component$x', in a function and in a function …
- Claim at the base: compiled, a parameter of type `()` that its body reads dies when the body runs, 'NoClassDefFoundError: Component$x', in a function and in a function expression: `same(x: ()): Any = x` called as `same(())`
- Reproducer: `ProjectFortress/compiler_tests/VoidParameterReadCompiled.test`
- Notes now: fixed `374bc8ac3`; full text: history, R-1706
- The notes gained: fixed `374bc8ac3`; full text: history, R-1706; they lost: siblings: R-339. Under both libraries, also on 04d3f8648b. `CodeGen.addParams` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:4439` at 23f5436ec4) binds no variable for a lone parameter `()`, which takes no JVM parameter, so the name is read as a top-level variable's class. So dies `tests/singleArgInference.fss`, a list comprehension over a generator of `()`. By reading, a...

## Row 1707, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a `throw` expression as an element of a tuple stops the compile, 'subtypeCompareTo(class ...BottomType class ...BottomType) is not implemented!': `t: …
- Claim at the base: a `throw` expression as an element of a tuple stops the compile, 'subtypeCompareTo(class ...BottomType class ...BottomType) is not implemented!': `t: Any = (throw Stop, k)`
- Reproducer: `ProjectFortress/compiler_tests/ThrowInTupleCompiled.test`
- Notes now: fixed `374bc8ac3`; full text: history, R-1707
- The notes gained: fixed `374bc8ac3`; full text: history, R-1707; they lost: siblings: R-761. `BottomType` is a subtype of every type, so the tuple expression is valid and throws. Under both libraries, also on 04d3f8648b. `NodeComparator` (`ProjectFortress/src/com/sun/fortress/nodes_util/NodeComparator.java`) has no comparison of two `BottomType`s, and `CodeGen.conditionallyCastParameter` asks for one at the element, whose type and whose place in the tuple are both `Bot...

## Row 1709, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, an object whose one value parameter has the type `()` dies when it is constructed, `VerifyError` in its constructor: `Holder(())` for …
- Claim at the base: compiled, an object whose one value parameter has the type `()` dies when it is constructed, `VerifyError` in its constructor: `Holder(())` for `object Holder(v: ())`
- Reproducer: `ProjectFortress/compiler_tests/ObjectVoidValueParameterCompiled.test`
- Notes now: fixed `374bc8ac3`; full text: history, R-1709
- The notes gained: fixed `374bc8ac3`; full text: history, R-1709; they lost: siblings: R-1055, R-1706. 'Bad local variable type ... Holder.<init>()V @4: aload_1': the constructor's descriptor has no parameter for `()`, and its body reads one. Under both libraries, also on 04d3f8648b. Walk runs it. Workaround: a second value parameter, as `object Holder(v: (), n: ZZ32)`, which runs.

## Row 1710, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a call of a dotted method with static parameters of its own, whose one parameter has the type `()`, dies, `ClassCastException`: …
- Claim at the base: compiled, a call of a dotted method with static parameters of its own, whose one parameter has the type `()`, dies, `ClassCastException`: `Teller.name[\ZZ32\](())` for `name[\T\](v: ()): String`
- Reproducer: `ProjectFortress/compiler_tests/GenericMethodVoidParameterCompiled.test`
- Notes now: fixed `374bc8ac3`; full text: history, R-1710
- The notes gained: fixed `374bc8ac3`; full text: history, R-1710; they lost: siblings: R-339, R-832. The method's closure takes the receiver and the `()`, and the call casts it to an arrow of the receiver alone: `CodeGen.genericMethodTakesOneParameter` answers no for the domain `()` (`compiler/codegen/CodeGen.java:9048` at 23f5436ec4). Under both libraries, also on 04d3f8648b. A method without parameters, and a generic function over `()`, run. Walk runs it. Workaround:...

## Row 1711, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: the code generator stops, 'Error trying to close method scope', where the results of a `typecase`, a `label` or a `try` have two types that convert …
- Claim at the base: the code generator stops, 'Error trying to close method scope', where the results of a `typecase`, a `label` or a `try` have two types that convert into the declared type: `wide(x: Any, k: ZZ32, w: ZZ64): ZZ64 = typecase x of s: String => k; else => w end`
- Reproducer: `ProjectFortress/compiler_tests/TypecaseClauseCoercedCompiled.test`
- Notes now: fixed `c37b63a42`; full text: history, R-1711
- The notes gained: fixed `c37b63a42`; full text: history, R-1711; they lost: siblings: R-340, R-1541. Either library; walk runs it, and an `if` compiles, since the checker converts each branch. The checker converts the union's value as one, and `desugarUnionCoercion` (`compiler/desugarer/CoercionDesugarer.scala:193-219` at 23f5436ec4) writes a `typecase` whose clauses are patterns of one name, which `CodeGen.forTypecase` reads as tuples of one element, with no `else`. A...

## Row 1712, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker takes `covariant` and `contravariant` on a static parameter of a function, a method or a type alias, where they mean nothing: …
- Claim at the base: the compiled checker takes `covariant` and `contravariant` on a static parameter of a function, a method or a type alias, where they mean nothing: `idy[\covariant T\](x: T): T = x` compiles and runs
- Reproducer: `ProjectFortress/compiler_tests/XXXVarianceOfFunctionParameter.test`
- Notes now: fixed `e8f82b5ac`; full text: history, R-1712
- The notes gained: fixed `e8f82b5ac`; full text: history, R-1712; they lost: siblings: R-404, R-1620, R-1621. The team gives the modifier to a trait's parameter alone (`Documentation/Specification/Prose/Language/types.tick:322-323`), and a method's parameters have bounds and no variance in `Papers/Variance/lang.tex:122-124`; `VarianceChecker`'s comment says that a function cannot have variance clauses. Nothing reads the mark, so no program goes wrong by it. An object's...

## Row 1713, noted

- Section: 7. Numerals, floats and comparisons. Status: CONTESTED. Class: implementation gap (checker).
- Claim: the compiled checker refuses to bind names without types to an expression whose results are tuples of unlike types that are no numerals alone: `(a, b) = if c then (n, k) else (k, n) end` for `n: ZZ64`, `k: ZZ32`, and `(n, 7)` beside `(7, n)`; walk runs both
- Reproducer: `explorations/compile-ladder/rung-checker-accepts-what-dies/programs/TypedTuplesUnlike.fss`
- Notes now: siblings: R-1701, R-1317. 'Right-hand side has type OR((ZZ32, ZZ64),(ZZ64, ZZ32)), but left-hand side is a tuple of 2 variables.' Unsettled: the type of an `if` is the union of its blocks' types (`basic/expressions/if.tex`), a union of two tuple types is no tuple type, and no sentence says how names bind to it: each at the union of its position's types, or at the narrowest type that they convert into, as the branches of `if c then n else 7 end` meet at `ZZ64`. `(n, 7)` is `programs/NineBesideN.fss` beside it. So at one type parameter, `<\|(k, 2), (3000000000, 4)\|>`. Workaround: declared types, `(a, b): (ZZ64, ZZ64) = if …` (`compiler_tests/TypecaseClauseCoercedCompiled.test`).
- The notes gained: So at one type parameter, `<\|(k, 2), (3000000000, 4)\|>`. Workaround: declared types, `(a, b): (ZZ64, ZZ64) = if …` (`compiler_tests/TypecaseClauseCoercedCompiled.test`).; they lost: Workaround: declared types for `(n, 7)`; for two typed pairs, which then meet R-1711, convert in the branch.

## Row 1714, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled path leaves the numerals of tuples among an argument's results at their own types where a type parameter takes them: `first(if k = 1 then …
- Claim at the base: the compiled path leaves the numerals of tuples among an argument's results at their own types where a type parameter takes them: `first(if k = 1 then (1, 2) else (3, 4) end)` for `first[\S, T\](p: (S, T)): S` stops the code generator, 'Error trying to close method scope'
- Reproducer: `ProjectFortress/compiler_tests/NumeralTupleJoinAtTypeParameter.test`
- Notes now: fixed `20da3df3f`; full text: history, R-1714
- The notes gained: fixed `20da3df3f`; full text: history, R-1714; they lost: siblings: R-1608, R-1315. A type parameter that numerals alone fix takes their narrowest default; the checker gives `S` the union of the numerals' own types. `(a, b) = gen(if … end)` for `gen[\T\](x: T): T` is refused, 'Right-hand side has type OR((NaturalNumeral[\1,10,3\], …'. A `typecase` alike; walk runs both. `Functionals.preDefault` (`Functionals.scala:1730-1810` at 23f5436ec4) knows a num...

## Row 1715, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a pair out of an `if` whose branches are pairs of unlike element types, one below the other, dies where it is bound to names: `(a, n) = if k …
- Claim at the base: compiled, a pair out of an `if` whose branches are pairs of unlike element types, one below the other, dies where it is bound to names: `(a, n) = if k = 1 then (Disc, k) else (s, k) end` for `s: Shape`, `object Disc extends Shape`, 'IncompatibleClassChangeError'
- Reproducer: `ProjectFortress/compiler_tests/TupleBranchesWiderElement.test`
- Notes now: fixed `c37b63a42`; with numerals: R-1766; full text: history, R-1715
- The notes gained: fixed `c37b63a42`; with numerals: R-1766; full text: history, R-1715; they lost: siblings: R-1713, R-1694, R-1622. Either library; walk runs it. The `if` has the wider pair's type, `(Shape, ZZ32)`, and the narrower branch makes a `ConcreteTuple⟦Disc,…⟧`, which is no `Tuple⟦Shape,…⟧` at run time. `q: (Shape, ZZ32) = p` for a `p: (Disc, ZZ32)` runs. With numerals, `(Disc, 1)` beside `(s, 2)`, the checker refuses the binding, since `Functionals.tupleJoin` asks for one type. Li...

## Row 1718, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses to take apart a `typecase` clause's name bound at a tuple type over a pair that holds a conditional of two objects: `(s, …
- Claim at the base: the compiled checker refuses to take apart a `typecase` clause's name bound at a tuple type over a pair that holds a conditional of two objects: `(s, n) = q` for `q: (Shape, ZZ32) =>` over `(if b then Sq else Ci end, 3)`, 'Right-hand side has type AND((Shape, ZZ32),(OR(Ci,Sq), ZZ32))'
- Reproducer: `ProjectFortress/compiler_tests/TypecaseTupleNameOverUnion.test`
- Notes now: fixed `20da3df3f`; full text: history, R-1718
- The notes gained: fixed `20da3df3f`; full text: history, R-1718; they lost: siblings: R-367, R-559, R-1067. `Misc.met` gives a clause's name the lower of the clause's type and the selector's, but keeps the intersection where the selector's is a union, on which the checker finds no method. Taken element by element, the intersection of two tuple types would be the tuple `(Shape, ZZ32)`, each element with its own intersection. Refused on 04d3f8648b too; walk runs the test...

## Row 1719, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a function's result whose type is a strict subtype of its declared arrow or tuple type dies where the caller uses it, …
- Claim at the base: compiled, a function's result whose type is a strict subtype of its declared arrow or tuple type dies where the caller uses it, 'IncompatibleClassChangeError': `narrow(f: Any -> ZZ32): ZZ32 -> ZZ32 = f`, then `narrow(g)(1)`; `shapes(p: (Sq, ZZ32)): (Shape, ZZ32) = p`, then the tuple taken apart
- Reproducer: `ProjectFortress/compiler_tests/ResultAtSubtypeArrowReturned.test`
- Notes now: fixed `c37b63a42`; full text: history, R-1719
- The notes gained: fixed `c37b63a42`; full text: history, R-1719; they lost: siblings: R-1422, R-1637. A closure and a boxed tuple implement the interface of their own type alone. An argument, a declaration's first value and an assignment are cast to the place's type (`CodeGen.conditionallyCastParameter`), a body's value is not. Also an `if` whose arm has the narrower arrow type. A name of a function returned directly runs, since its closure is made at the declared type...

## Row 1720, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `fill` on an immutable array of a static size dies, `NoSuchMethodError` at a closure's constructor: …
- Claim at the base: compiled against the one library, `fill` on an immutable array of a static size dies, `NoSuchMethodError` at a closure's constructor: `immutableArray1[\ZZ32,2\]().fill(7)`; so `tests/VectorMatrixCastsWalk.fss` dies there
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunImmutableArrayFill.test`
- Notes now: fixed `374bc8ac3`; the cause was not `CodeGen.getFreeVars` but the map of `FreeVarTypes`, kept by the equality of nodes (`compiler_tests/EqualTextClosuresCompiled.test`); full text: history, R-1720
- The notes gained: fixed `374bc8ac3`; the cause was not `CodeGen.getFreeVars` but the map of `FreeVarTypes`, kept by the equality of nodes (`compiler_tests/EqualTextClosuresCompiled.test`); full text: history, R-1720; they lost: siblings: R-1602. The class of the function in `fill`'s loop (`Library/FortressLibrary.fss:2914` at 23f5436ec4) is a template over `T` and `s0` alone, where its field `self` has the type `ImmutableArray1[\T,b0,s0\]`, so `b0` stays in the constructor's descriptor. `CodeGen.getFreeVars` adds a captured variable's type to the template's parameters only where that type is itself a type variable. Th...

## Row 1721, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a function that a field of an object's body holds cannot be applied in the object's methods: `g(3)` for `g: ZZ32 -> ZZ32 = fn (x: ZZ32): …
- Claim at the base: under walk, a function that a field of an object's body holds cannot be applied in the object's methods: `g(3)` for `g: ZZ32 -> ZZ32 = fn (x: ZZ32): ZZ32 => x + 1`, 'Unexpected method value ... when invoking method'; one that a value parameter holds is applied
- Reproducer: `ProjectFortress/tests/BodyFieldOfArrowTypeAppliedWalk.fss`
- Notes now: fixed `8730a8638`; full text: history, R-1721
- The notes gained: fixed `8730a8638`; full text: history, R-1721; they lost: siblings: R-91, R-1176. Walk reads the call as the method `g` of `self` and finds the field's value, no method (`interpreter/evaluator/values/DottedMethodApplication.java:114`). Compiled, the test's program runs. Workaround: bind the field first, `h = g`, then `h(3)`.

## Row 1728, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a functional method whose one parameter beside `self` has a tuple type replaces an inherited one of the tuple's elements: with `m(self, a: …
- Claim at the base: under walk, a functional method whose one parameter beside `self` has a tuple type replaces an inherited one of the tuple's elements: with `m(self, a: ZZ32, b: ZZ32)` in `T` and `m(self, p: (ZZ32, ZZ32))` in `O` below it, `m(O, 3, 3)` runs `O`'s
- Reproducer: `ProjectFortress/tests/FunctionalPairBesideTwoParamsWalk.fss`
- Notes now: fixed `8730a8638`; full text: history, R-1728
- The notes gained: fixed `8730a8638`; full text: history, R-1728; they lost: siblings: R-1310. The call's argument type has three elements and the parameter type of `O`'s method two, so only `T`'s applies; the compiled run answers so. `SingleFcn.getNormalizedDomain` (`interpreter/evaluator/values/SingleFcn.java:53-61`) reads one tuple parameter as its elements for a functional method too, as is right for a dotted one, so the two have one signature. Also at 04d3f8648b.

## Row 1730, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: a size parameter written where a type stands is not refused: `object Held[\nat q\](x: q) end` loads and type-checks, and `m(x: q)` in `trait A[\nat …
- Claim at the base: a size parameter written where a type stands is not refused: `object Held[\nat q\](x: q) end` loads and type-checks, and `m(x: q)` in `trait A[\nat q\]` that an object extends at `A[\3\]` stops both paths, 'ClassCastException: IntBase cannot be cast to Type'
- Reproducer: `ProjectFortress/tests/SizeParameterAsTypeRefused.test`
- Notes now: fixed `e8f82b5ac`; full text: history, R-1730
- The notes gained: fixed `e8f82b5ac`; full text: history, R-1730; they lost: siblings: R-764, R-1570. `TypeDisambiguator.handleTypeName` answers a name that is a static parameter of any kind as a type variable (`hasTypeParam`), and `StaticTypeReplacer.forVarType` (`compiler/typechecker/StaticTypeReplacer.java:149`) then puts the size where a type stands. A `where` clause's size variable written so is refused, 'q is undefined.'. Workaround: none needed, the program is wr...

## Row 1731, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a program that imports a type of its own api, with the library's type of that name left out of the import, gets the library's: `object Yes …
- Claim at the base: under walk, a program that imports a type of its own api, with the library's type of that name left out of the import, gets the library's: `object Yes extends Boolean` beside `import OwnBooleanApi.{...}` stops at load, 'Attempt to extend object type Boolean'
- Reproducer: `ProjectFortress/tests/ImportedTypeNamedAsLibrarysWalk.fss`
- Notes now: fixed `8730a8638`; full text: history, R-1731
- The notes gained: fixed `8730a8638`; full text: history, R-1731; they lost: siblings: R-343, R-1692. `Driver.injectLibraryTraits` (`interpreter/Driver.java:339-353`) gives every component each name of the library, and reads no `except` clause; the two sources of the name then drop it (`DesugarerVisitor.injectAtTopLevel`), as in R-1692. Read, not tried. A type declared in the component itself is found. Compiled under the one library the program runs clean. Workaround: a...

## Row 1733, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled export check refuses a component's trait whose extends, excludes or comprises clause lists the api's types in another order: `trait Below …
- Claim at the base: the compiled export check refuses a component's trait whose extends, excludes or comprises clause lists the api's types in another order: `trait Below extends { B, A }` for `trait Below extends { A, B }`
- Reproducer: `ProjectFortress/compiler_tests/ExportHeaderOrder.test`
- Notes now: fixed `a339c50d7`; full text: history, R-1733
- The notes gained: fixed `a339c50d7`; full text: history, R-1733; they lost: The footnote on "the same header": the order of the modifiers, the clauses, and the types in these three clauses may differ. `ExportChecker.equalListTraitTypeWheres` and `equalListTypes`, for the other two, compare the lists place by place (`scala_src/typechecker/ExportChecker.scala:1112`, `:322`, `:1127` at 23f5436ec4). A `comprises` clause with `...` is compared by membership. The bounds of a...

## Row 1734, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled export check refuses a component that exports a compound api, or an api and its constituent, where a header or a signature of the …
- Claim at the base: the compiled export check refuses a component that exports a compound api, or an api and its constituent, where a header or a signature of the constituent names a type that it declares: `held(x: ZZ32): Held` beside `trait Held`
- Reproducer: `ProjectFortress/compiler_tests/ExportWholeOwnType.test`
- Notes now: fixed `a339c50d7`; full text: history, R-1734
- The notes gained: fixed `a339c50d7`; full text: history, R-1734; they lost: siblings: R-1605. The component's `Held` is qualified by one of the exported apis that hold it, the last that `component.exports()` gives (`compiler/disambiguator/TopLevelEnv.java:355`, `apiQualifyIfComponentExports`), and `ExportChecker.equalIds` compares the names of the apis, so the declaration does not match in the other: 'Missing declarations: {held(x:ZZ32):XXXExportWholeOwnTypePart.Held ....

## Row 1735, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: compiled against the one library, a numeral in a tuple that a type parameter takes whole keeps its own type in the instance: `Cell((s, 7))` for …
- Claim at the base: compiled against the one library, a numeral in a tuple that a type parameter takes whole keeps its own type in the instance: `Cell((s, 7))` for `object Cell[\T\](x: T)` and a `String` `s` is no `Cell[\(String, ZZ32)\]`, which walk makes, and `Cell((1, 7))` no `Cell[\(ZZ32, ZZ32)\]`
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryPairWithNumeralInstance.test`
- Notes now: fixed `20da3df3f`; full text: history, R-1735
- The notes gained: fixed `20da3df3f`; full text: history, R-1735; they lost: siblings: R-1546, R-1669, R-1670. The text converts a numeral into its default at a type parameter without a bound, as in `Cell(3)`, a `Cell[\ZZ32\]`, which compiled is right. For the tuple the inferred argument holds the numeral's type: a call of `idT[\T\](x: T): T` at `(x, 7)` names its instance `Tuple⟦FRR64,NaturalNumeral⟦1,10,7⟧⟧`. So a `typecase` or an overload over the instance goes anoth...

## Row 1738, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a call at `T` = `()` of a generic function without parameters beside one of the name with one parameter of type `T` is refused: …
- Claim at the base: under walk, a call at `T` = `()` of a generic function without parameters beside one of the name with one parameter of type `T` is refused: `mk[\()\]()` for `mk[\T\]()` beside `mk[\T\](x: T)`, and so the library's `array1[\(), 2\]()`; the compiled path runs the first on both libraries
- Reproducer: `ProjectFortress/tests/GenericNullaryBesideOneAtVoid.fss`
- Notes now: fixed `8730a8638`; full text: history, R-1738
- The notes gained: fixed `8730a8638`; full text: history, R-1738; they lost: siblings: R-339. The declared domains, `()` and `Any`, are valid, one inside the other, and the program loads. At the instance both parameter lists are `()`, and walk stops: 'Overloading of mk[\T\](x:T) ... and mk[\T\]() ... fails because their parameter lists have the same types', from the parameter-by-parameter check (`interpreter/evaluator/values/OverloadedFunction.java:747` at 04d3f8648b, r...

## Row 1739, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: compiled against the prelude, a program whose component has the name of the one library's component `FlatString` dies where its own `object …
- Claim at the base: compiled against the prelude, a program whose component has the name of the one library's component `FlatString` dies where its own `object FlatString` is a static argument: `Box[\FlatString\](FlatString)`, 'VerifyError: … not assignable to … FJavaString'; under a free name it runs
- Reproducer: `ProjectFortress/compiler_tests/ComponentOfUnreadLibraryName.test`
- Notes now: fixed `bb4897f48`; full text: history, R-1739
- The notes gained: fixed `bb4897f48`; full text: history, R-1739; they lost: siblings: R-878, R-1495. The class loader finds the class that carries a type's values by the component's name and the type's (`bl` in `runtimeSystem/Naming.java`, `:371` at 23f5436ec4), and its one table holds the one library's rows under the prelude too, where the program's component is another. The compiler's own table goes by the library in use (R-1495). Also on 04d3f8648b. Walk stops at th...

## Row 1746, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker takes a call that passes a function beside a value which the function's result type does not hold, at the union of the two types: `give(one, true)`, for `give[\T, U\](f: T -> U, y: U): U` and `one(x: ZZ32): ZZ32`, has the type `OR(ZZ32,Boolean)`
- Reproducer: `explorations/compile-ladder/climb-batch-44b/record-landing/programs/GiveOneTyped.fss`
- Notes: siblings: R-1700, R-504. 'Function body has type OR(ZZ32,Boolean), but declared return type is String.'; at the return type `Any`, `GiveOneUnion.fss` beside it compiles, exit 0, on 7f970db527 against the prelude. By the chapter the argument at `f` fixes `U`, and no static argument is the union of the arguments' types, which the curator's decision on the instance rule says too. What the call gets in its place, a refusal or an instance at `Any`, hangs on the answer for R-1700. `GiveNarrower.fss` beside it, a function to an object beside a value of its trait, compiles too, at the trait, and the chapter's letter would refuse it. Walk gives `true`.

## Row 1747, opened

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED. Class: implementation gap (parser).
- Claim: both paths take a `typecase` clause with a name of its own before a tuple pattern whose elements have names, `p: (n: ZZ32, s: String) => s`, which the grammar lacks, and bind `p` alone: compiled, the class dies at load, `NoClassDefFoundError: ClauseNameBeforeTuple$s`; walk, 'undefined variable [s]'
- Reproducer: `explorations/compile-ladder/climb-batch-44b/record-landing/programs/ClauseNameBeforeTuple.fss`
- Notes: siblings: R-498, R-1301. The grammar gives a clause a name before a type, or names before the types of a parenthesized sequence, not both. `DelimitedExpr.rats`, `TypecaseClause`, reads a name before any `TypeOrPattern`, and neither the checker nor walk's load asks more. On 7f970db527, against the prelude, `fortress compile` gives exit 0 and the run dies when the clause is taken; walk stops there too. With no element's name read in the body, `p: (n: ZZ32, s: String) => "pair"` runs. Workaround: leave the clause's own name out.

## Row 1748, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `fortress run` starts a program that was only compiled with a component that was compiled since against another form of its api: after `part(x: ZZ32): ZZ32` became `part(x: ZZ32): String` in api and component, the program dies at the call, `NoSuchMethodError`, with no word on what to compile again
- Reproducer: `explorations/compile-ladder/climb-batch-44b/record-landing/programs/PartUser.fss`
- Notes: siblings: R-1610. By the curator's decision a compile after any change gives what a build from nothing gives; `run` compiles nothing and compares nothing, it takes the jar that each link of `bytecode_cache/` leads to. On 7f970db527, against the prelude: `PartUser` prints 2, `PartLib` is changed and compiled, `run PartUser` gives `NoSuchMethodError: ... FZZ32 PartLib.part(...FZZ32)`, and after `fortress compile PartUser.fss` it prints `one`. The build empties the caches folders for this reason. Workaround: compile the program again, or `fortress link` it, since a linked program keeps its parts.

## Row 1749, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator stops, 'Expecting a TypeArg when checking genericity', at an overloaded set with a declaration whose static parameter is bounded by a type at an operator argument: `pick[\T extends Op[\+\]\](b: Box[\T\])` beside `pick(b: Object)`
- Reproducer: `ProjectFortress/compiler_tests/XXXOprBoundInSet.test`
- Notes: siblings: R-413, R-1568. `OverloadSet.isGeneric` (`compiler/OverloadSet.java:2133-2146` at c9d43626d0) reads type and size arguments and throws a `CompilerError` at any other. Walk runs the program.

## Row 1750, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: compiled, an object at an operator argument whose name holds two slashes together does not load: `Op[\///\](5)` for `object Op[\opr ODOT\](v: ZZ32)` dies, 'ClassFormatError: Illegal class name "...$Op❮///❯$RTTIc"'
- Reproducer: `ProjectFortress/compiler_tests/XXXSlashesInOprArgument.test`
- Notes: siblings: R-1636, the same in a generic operator's own name. The class of the type descriptor holds the operator between heavy angles (`Naming.oprArgAnnotatedRTTI`, `runtimeSystem/Naming.java:1051` at c9d43626d0), and the escaping takes a slash there for a package's end: it counts the Oxford brackets alone as nesting. At one slash, `Op[\/\](4)`, the name is legal and the program runs. A trait at `///` dies so too. At 4b11603bae too. Walk runs the program.

## Row 1751, opened

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a top-level variable that an `atomic` block reads first is initialised inside that block's transaction: where the block throws, or starts again, what the initialiser wrote to other variables is discarded, though the initialiser never runs again
- Reproducer: `ProjectFortress/compiler_tests/XXXInitialiserInAtomicThatThrows.test`
- Notes: siblings: R-1011, R-313, R-1344. The initialiser is the `<clinit>` of the variable's own class (`CodeGen.generateVarDeclInnerClass`), which the JVM runs once, at the first read, in the reader's task. `count` reads 0 for 1, on both libraries; walk 1. It also draws in that task's place: with `lucky: ZZ32 = drandomZZ32(1000000)` first read in a block that `abort()` starts again, `lucky` and the task's next draw are both 691653, where a block that runs once leaves 656937 for the next draw. The section has the variable initialised before `run`, as walk does. Workaround: read the variable before the block.

## Row 1752, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker does not read a trait constraint in a coercion's `where` clause: `v: Word = Tag[\Octet\](5)` compiles for `coerce[\U\](x: Tag[\U\]) where { U extends Shape }` in `value object Word`, `Octet` no `Shape`, and the run converts
- Reproducer: `ProjectFortress/compiler_tests/XXXCoercionWhereBoundCondition.test`
- Notes: siblings: R-1716, R-513. The claim's program, `explorations/compile-ladder/rung-checker-doubles/programs/CoercionWhereBound.fss`, prints 4 and 5. The test holds a valid program that is refused: beside a second type that takes any `Tag`, `take(Tag[\Octet\](5))` is an 'Ambiguous coercion'. Written as a bound, `coerce[\U extends Shape\]`, the same use is refused. A function's constraint becomes a bound of its arrow's static parameter (`STypesUtil.makeArrowFromFunctional`, `declWhere`), which has no case for a `Coercion`; `CoercionOracle.whereHolds` reads the size conditions alone (at c9d43626d0). Workaround: write the bound in the coercion's header.

## Row 1753, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker gives a variable of a coercion's `where` clause no value, so a coercion whose size condition names one never applies: `coerce[\U\](x: U) where [\nat n\] { U extends {X[\n\]}, n >= 1 }` is refused at a `U` that extends `X[\1\]`
- Reproducer: `ProjectFortress/compiler_tests/XXXCoercionWhereVariableCondition.test`
- Notes: siblings: R-1716, R-867, R-1755. A function `f[\U\](x: U)` under the same clause is accepted, and refused under `n >= 2`, 'its where clause requires 1 >= 2': its arrow takes the clause's variables as static parameters (`STypesUtil.makeArrowFromFunctional`, `declWhere`), a coercion's does not (at c9d43626d0). So the condition stays open and nothing around states it. No program of the library or the tests writes such a coercion.

## Row 1754, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a numeral at a program's number type whose size is a static parameter of the code around it dies when the component's class loads, 'NoClassDefFoundError: b$RTTIc': `w: Word[\b\] = 5` in `five[\nat b\](): ZZ32`, for a `Word[\nat b\]` with a numeral coercion; walk prints 5
- Reproducer: `ProjectFortress/compiler_tests/XXXNumeralAtSizeParameter.test`
- Notes: siblings: R-1694. At 4b11603bae alike. At a type parameter, `Word[\B\]`, it runs: such a place is filled at each instance (`CodeGen.genericNumeralPlace`). `CodeGen.mentionsTypeVariable` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:9986` at c9d43626d0) looks for a `VarType` alone, so a type that names a size is taken for one that names no static parameter, and its coercion is called in the component's static initializer, where `b` is no class. Workaround: write the coercion's result out, `Word[\b\](5)`.

## Row 1755, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker does not find a size that only a type parameter's bound names where an argument fixes that parameter inside a type: `sizeOf[\nat n, U extends X[\n\]\](x: Tag[\U\]): ZZ32` is refused at a `Tag[\O\]` for `object O extends {X[\1\]}`; walk answers 1
- Reproducer: `ProjectFortress/compiler_tests/XXXSizeFixedThroughBound.test`
- Notes: siblings: R-749, R-1753. 'is not applicable to an argument of type Tag[\O\]'. At `x: U` the call is accepted, and so is a type in the size's place, `[\T, U extends Y[\T\]\](x: Tag[\U\])`. The same with `n` a `where`-clause variable. At 4b11603bae alike. Workaround: write the static arguments.

## Row 1756, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses each call of a function whose parameter type names a variable of its `where` clause, where the clause holds no trait constraint: `valueOf(x: Tag[\n\]): ZZ32 where [\nat n\] { n >= 1 }` at a `Tag[\1\]`; walk stops at the declaration, 'Missing type n'
- Reproducer: `ProjectFortress/compiler_tests/XXXWhereVariableInParameterType.test`
- Notes: siblings: R-749, R-1238, R-1220. 'is not applicable to an argument of type Tag[\1\]'. `STypesUtil.makeArrowFromFunctional` makes the clause's variables static parameters of the arrow only where a constraint `U extends …` stands in the clause (`scala_src/useful/STypesUtil.scala:260-269` at c9d43626d0). At 4b11603bae alike. Workaround: a static parameter, `valueOf[\nat n\](x: Tag[\n\])`.

## Row 1757, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a call runs where a size condition that names a `where`-clause variable is false: `g(O)` for `g[\U\](x: U): ZZ32 where [\nat n\] { U extends {X[\n\]}, n > 1 } = 5` answers 5 for `object O extends {X[\1\]}`; compiled it is refused, 'its where clause requires 1 > 1'
- Reproducer: `ProjectFortress/tests/XXXSizeConditionWhereVariableWalk.fss`
- Notes: siblings: R-1220, R-1313, R-1587. Walk decides a function's conditions at the values of its static parameters alone, and passes over one that reads another name (`interpreter/evaluator/values/FunctionClosure.java:286-290` at c9d43626d0, `SizeConditions.firstFalse`). With the static arguments written and `n` a static parameter, walk refuses the call.

## Row 1758, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: FIXED. Class: implementation gap (codegen).
- Claim: a compiled program's class files change with the folders of its sources: of two apis in two folders, the one whose folder's path sorts first comes …
- Reproducer: `ProjectFortress/src/com/sun/fortress/compiler/codegen/ApiFolderOrderJUTest.java`
- Notes: fixed `bb4897f48`; full text: history, R-1758

## Row 1759, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: FIXED. Class: implementation gap (runtime).
- Claim: compiled against the prelude, `println(FlatString)` for an `object FlatString` of a component named `FlatString` prints `String`, and a …
- Reproducer: `ProjectFortress/compiler_tests/ComponentOfUnreadLibraryName.test`
- Notes: fixed `bb4897f48`; full text: history, R-1759

## Row 1760, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses as ambiguous a dotted call that an object's `override` and the method of an imported trait that it overrides both take: `Quill.draw(x)`, for `override draw(x: Shape)` over the api's `draw(x: Square)`; with the trait in the component itself it takes the override
- Reproducer: `ProjectFortress/compiler_tests/XXXOverrideOfImportedTrait.test`
- Notes: siblings: R-694, R-1583. 'Ambiguous method invocation Quill.draw: … none is more specific than every other', on either library, and at 4b11603bae too. Walk runs the override. Read in the code: `DeclarationChoice.inherits` compares by text the name in the `extends` clause, which holds the api, with the declaring trait's, which does not. Workaround: call through the trait, `p: Pen = Quill`, `p.draw(x)`, which runs the override. A functional method's call checks.

## Row 1761, opened

- Section: 6. Integer arithmetic. Status: FIXED. Class: implementation gap (runtime).
- Claim: `ZZ`'s `CHOOSE` answers `1` at a negative `n` with `k >= 0`, where the zero rule gives `0`: `(-5) CHOOSE 3` is `1` for `ZZ` variables on both paths, …
- Reproducer: `ProjectFortress/tests/ChooseZZOutOfRangeWalk.fss`
- Notes: fixed `8ecaf1cfd`; compiled: `one_library_tests/ChooseZZOutOfRangeCompiled.test`; at every operand: `IntegerHelpersJUTest`; full text: history, R-1761

## Row 1762, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on both paths, an object with a `var` field or `var` value parameter of type `()` does not load, since its getter and its setter take the same parameters: `object Cell(var v: (), n: ZZ32)`, compiled 'ClassFormatError: Duplicate method name "v"'
- Reproducer: `ProjectFortress/compiler_tests/XXXVoidVarFieldCompiled.test`
- Notes: siblings: R-1360, R-1647, R-1704. The desugaring of getters and setters (`compiler/desugarer/DesugaringVisitor.java`) gives the field `v` the methods `v()` and `v(param_v: ())`. Compiled, a lone parameter `()` takes no JVM parameter, so both have one descriptor, and the class load stops before `run()`. Under walk the load refuses the pair: 'Overloading of v(param_v:()):() ... and v():() ... fails because their parameter lists have the same types'. Workaround: an immutable field, or a `var` field of type `Any`.

## Row 1763, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a function expression that captures a variable whose type names an `opr` static parameter dies when it is made, `NoSuchMethodError` at the closure's constructor: `later[\opr OPA\](x: Tagged[\OPA\]): () -> ZZ32 = fn () => x.k`
- Reproducer: `ProjectFortress/compiler_tests/XXXOprParameterCapturedCompiled.test`
- Notes: siblings: R-763, R-1720. The closure's class is a template over the type variables and sizes that `FreeVarTypes` collects (`compiler/codegen/FreeVarTypes.java`), and an operator in a type is none of them, so `OPA` stays in the constructor's descriptor. `CodeGen.templateOverFreeTypes` writes every parameter's kind as a type, while the class loader puts an `opr` argument in by its kind, so the template must learn the kinds. By reading, a `bool` parameter is left out in the same way; its values do not run yet (R-763). Walk stops at the call of `later` (R-1367). Workaround: bind `x.k` in a local and capture that.

## Row 1764, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a call of a dotted method that has static parameters of its own and a varargs parameter dies, `ClassCastException`: `Counter.count[\String\](4)` for `count[\T\](xs: ZZ32...): ZZ32`
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryVarargsGenericMethod.test`
- Notes: siblings: R-1086, R-1710. 'class fortress.FortressLibrary$ZZ32 cannot be cast to class ... ImmutableArray': the call of the method's closure passes the arguments as the call writes them, boxed as one tuple or alone, or the `()` of a call without arguments, where the closure takes the varargs array (`compiler/codegen/CodeGen.java:8986` at c9d43626d0). The same at 4b11603bae, and for a method that an object inherits from a trait. A function with a static parameter and a varargs parameter runs, and so does a dotted method without the static parameter. Walk runs it. Workaround: a function, or no static parameter of the method's own.

## Row 1765, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: compiled, the pairs of a `typecase`'s clauses, one element type below the other's, cannot be taken apart: `(a, n) = typecase x of t: String => (Disc, k); else => (s, k) end` is refused; walk runs it, and an `if`, a `label` and a `try` of the two pairs run compiled
- Reproducer: `ProjectFortress/compiler_tests/XXXTypecaseTupleClauseTakenApart.test`
- Notes: siblings: R-1715, R-1713, R-1479. For `s: Shape`, `object Disc extends Shape`: 'Right-hand side has type OR(...), but left-hand side is a tuple of 2 variables'. The checker gives a `typecase` the raw union of its clauses' types (`scala_src/typechecker/impls/Misc.scala:768` at c9d43626d0), where an `if` gets their join, `(Shape, ZZ32)`. With declared types, `(a: Shape, n: ZZ32) = typecase ...`, the code generator stops, 'UnionType cannot be cast to class ... TupleType'. Once the type is the join, `CodeGen.forTypecase` has to cast each clause to it (`castResult`), as `forIf` does. Workaround: `p: (Shape, ZZ32) = typecase ...` first, then `(a, n) = p`.

## Row 1766, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses to bind names to an `if` of a pair of an object and a numeral beside a pair of its trait and a numeral: `(a, n) = if k = …
- Reproducer: `ProjectFortress/compiler_tests/TupleBranchesWiderBesideNumeral.test`
- Notes: fixed `0918afe9d`; full text: history, R-1766

## Row 1767, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk refuses at load a valid pair of generic declarations whose results are function types that name the type parameter: `given[\A\](x: A, y: Object): ZZ32 -> A` beside `given[\B\](x: B, y: ZZ32): ZZ32 -> B`, 'fails the Return Type Rule'; the compiled checker accepts the pair, and it runs compiled
- Reproducer: `ProjectFortress/tests/XXXReturnRuleArrowOfParameterWalk.fss`
- Notes: siblings: R-1044, R-1049, R-1048. With `ZZ32 -> Object` beside `Any -> Object` as the results, or `(Shape, T)` beside `(Sq, T)`, walk loads the pair. Workaround: one declaration, or results at `Object`.

## Row 1768, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses to take apart a `typecase` clause's name bound at a tuple type where an element has two traits, the clause's and one beside it: `(s, n) = q` in `q: (Solid, ZZ32) =>` over `(a, 3)` for `a: Named`, 'Right-hand side has type AND((Solid, ZZ32),(Named, ZZ32))'
- Reproducer: `ProjectFortress/compiler_tests/XXXTypecaseTupleNameTwoTraits.test`
- Notes: siblings: R-1718, R-559, R-1067, R-1713. So over a conditional of two objects that share a second trait. The element's type is the intersection, for which the run time has no class in a tuple (R-559). So also where the clause's type lies above the one trait that the objects share, as `(Object, ZZ32)`: with that trait the checker accepts, and the program dies, 'IncompatibleClassChangeError', since `CodeGen.clauseNameType` holds the name at the clause's type. `Misc.met` keeps the intersection of the two tuple types, at which a call at either trait runs. Walk runs the test. Workaround: name the elements, `(s: Solid, n: ZZ32) =>`.

## Row 1769, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a call of an overloaded function whose argument is an `if` of numerals, or of tuples of them: `one(if k = 1 then 1 else 3 end)` for `one(x: ZZ32)` beside `one(x: RR64)`, 'Ambiguous call to function one'; walk runs the `ZZ32` one, as for `one(1)`
- Reproducer: `ProjectFortress/compiler_tests/XXXNumeralJoinAtOverloadedFunction.test`
- Notes: siblings: R-1705, R-1714. Where the conversions of a numeral tie, it reads as its default; `DeclarationChoice` settles such a tie for an argument that is a numeral, not for one whose results are. At 4b11603bae too. A typed binding, a type parameter and one declaration alone take the same `if`. Workaround: bind the argument first.

## Row 1770, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, no element of a pair in a pair converts at the parameter of a generic function: `nested(((k, k), "a"))` for `nested[\S\](p: ((S, ZZ64), String))` and `k: ZZ32`, 'Cannot unify ((ZZ32,ZZ32),String) with ((S, ZZ64), String)'; the compiled path runs it
- Reproducer: `ProjectFortress/tests/XXXGenericNestedPairConvertsWalk.fss`
- Notes: siblings: R-395. At a pair that is not nested, `p: (S, ZZ64)`, and at declared types alone, `p: ((ZZ64, ZZ64), String)`, walk converts. A numeral in the inner pair fails alike. At 4b11603bae too. Workaround: convert the element first.

## Row 1771, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, pairs of numerals at one type parameter do not meet position by position where no one pair holds the widest numeral of each: `former((3000000000, 1), (2, 3000000000))` for `former[\T\](x: T, y: T): T` answers a `ZZ64` and the `ZZ32` 1; compiled, a `ZZ64` 1
- Reproducer: `ProjectFortress/tests/XXXNumeralPairsAtTypeParameterWalk.fss`
- Notes: siblings: R-1317, R-1714. `Numerals.meet` (`interpreter/evaluator/values/Numerals.java`) reads a pair as a value of its type at its own defaults, and takes the narrowest of the pairs' types that holds every pair, which here is none; `former((1, 2), (3000000000, 4))` meets. At 4b11603bae too. Workaround: written static arguments.

## Row 1772, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled export check refuses a component's object whose field stands for its api's explicit getter or setter: `var x: ZZ32 = 1` for `getter x(): ZZ32` and `setter x(v: ZZ32): ()`, 'different method x', though the field declares both implicitly
- Reproducer: `ProjectFortress/compiler_tests/XXXExportAccessorsByField.test`
- Notes: siblings: R-1702. A method declaration is satisfied by method declarations, and "By default, a field declaration implicitly declares a getter method for the field". `ExportChecker.equalMember` compares two methods alone; `equalAbstractMember` lets a field meet an abstract getter, not an abstract setter (`scala_src/typechecker/ExportChecker.scala:1266`, `:1370` at c9d43626d0). The mirror, an api's field met by accessors, is `satisfiedField`. A repair also has `equalListMembers` count no members, since one field can meet two methods. Workaround: write the field in the api, `settable x: ZZ32`.

## Row 1773, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `fortress disambiguate` stops with an exception on a component that imports a DSL grammar, a `MacroError` out of the grammar's templates, where `fortress grammar`, which runs the same phases and one more, reads it
- Reproducer: `ProjectFortress/one_library_tests/XXXGrammarImportDisambiguate.test`
- Notes: siblings: R-1614. The words follow the grammar: 'Don't know what to do with PreTransformerDef' for `syntax_abstraction_tests/ForUse.fss` and `explorations/apl/mg/MicroGptApl.fss` (`syntax_abstractions/phases/ComposingSyntaxDefTranslator.java:99` at 4b11603bae), 'Malformed variable binding, bound to nonsensible symbol: x Id' for `one_library_tests/GrammarParenGapUse.fss`. The command's phases end before GRAMMAR (`compiler/phases/PhaseOrder.java:101-104`), which rewrites the templates that the component's parse needs, by reading. Workaround: `fortress grammar` or `typecheck`.

## Row 1774, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: neither path takes an object with two parameters named `_`: for `object Pair(_: ZZ32, _: ZZ32)` walk refuses the load, 'Overloading of _() ... fails because their parameter lists have the same types', and the compiled one stops, 'Likely bug in static analysis, apparently malformed overload set'
- Reproducer: none
- Notes: The section calls `_` "the ignored identifier", the grammar lets it stand for any parameter, and a function takes it twice (`tests/UnderscoreParametersWalk`), so an object's `_` names no getter either. Here each of the two declares an implicit getter `_`, by reading (`NodeUtil.declaresGetter`), and the two getters are one declaration twice. Run at 4b11603bae and c9d43626d0, the object with a method `m(): ZZ32 = 3` and `run()` printing `Pair(1, 2).m()`: `bin/fortress P.fss`, and `FORTRESS_LIBRARY=one bin/fortress compile P.fss`, print the two messages. Workaround: two names.

## Row 1775, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call of a function, or of an object with parameters, by the alias that an import statement gives it dies at run time: after `import A.{ P1, pick => choose }`, `choose(P1)` compiles and stops, `NoSuchMethodError: A.choose`; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXImportAliasFunction.test`
- Notes: siblings: R-13, R-1181. On both libraries; an object with parameters, `Bar => Car`, dies so at its construction, `Car(4)`. The code calls the api's class by the alias, which that class does not declare. An alias of a type and of an object without parameters runs compiled (`tests/ImportAliasTypeWalk.fss`). Workaround: import the function by its own name. The gate's step 7 stops so at `tests/ImportAliasFunctionWalk.fss`, a valid program.

## Row 1776, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts an object that leaves undefined an inherited abstract functional method of two parameters beside `self`, where the object declares one that takes a pair: `m(self, p: (ZZ32, ZZ32))` below `m(self, a: ZZ32, b: ZZ32)`; the call `m(O, 3, 3)` dies, `AbstractMethodError`
- Reproducer: `ProjectFortress/compiler_tests/XXXAbstractFunctionalTwoByPair.test`
- Notes: siblings: R-1641, R-1693. On both libraries. The parameter type of a functional method holds `self` in its place, so the two have two and three elements. `AbstractMethodChecker` compares the domains without `self` (`domainApart`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/AbstractMethodChecker.scala`), where both are the pair; for a dotted method that is right. So too the other way round, a trait's `m(self, x: E)` at a pair type defined by `m(self, a: ZZ32, b: ZZ32)`. Walk refuses the object at load (`tests/AbstractFunctionalTwoByPairWalk.fss`).

## Row 1777, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: both paths refuse a type by the alias that an import gives it where another import offers the type's own name, the library's among them: `import OwnBooleanApi.{ Boolean => Truth }`, then `extends Truth`: 'Type name may refer to: OwnBooleanApi.Boolean, FortressBuiltin.Boolean'
- Reproducer: `ProjectFortress/tests/XXXImportAliasBesideLibrarysTypeWalk.fss`
- Notes: siblings: R-1181, R-1659. The text: the alias must be used instead of the name declared, so `Truth` names the one type. Name binding puts the declared name in the alias's place and then looks it up in every import (`ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TopLevelEnv.java`, `explicitTypeConsNames`), read in the code, not tried. The library's own `Boolean` is refused in such a component too. Workaround: leave the other out, `import FortressBuiltin.{...} except { Boolean }` (`tests/ImportAliasTypeWalk.fss`).

## Row 1778, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: both paths refuse a type that an import statement names where another api, imported on demand, declares a type of that name: `import A.{ Maybe }` beside `import B.{...}`: 'Type name may refer to: A.Maybe, B.Maybe'
- Reproducer: `ProjectFortress/tests/XXXImportedTypeByNameHidesOnDemandWalk.fss`
- Notes: siblings: R-813, the same of a function on the compiled path alone; R-1659, of a component's own type. The text imports a name on demand only where the component does not import it explicitly, so the name is `A`'s alone. Name binding joins the types of all imports (`ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TopLevelEnv.java`, `initializeOnDemandTypeConsNames`). Workaround: `import B.{...} except { Maybe }`.

## Row 1779, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: an import that gives a function an alias still binds the function's own name on both paths: after `import A.{ said => told }`, `said(x)` runs `A`'s; beside the unit's own `said` at the same parameter type, a call of `said` stops, walk 'undefined variable [said{said,A.said}]'
- Reproducer: `ProjectFortress/tests/XXXImportAliasBesideOwnFunctionWalk.fss`
- Notes: siblings: R-1181, R-1775, R-1777. The text: the alias must be used instead of the name declared, and the rule against two declarations of a name applies to the alias. Compiled: 'apparently malformed overload set'. Name binding reads an api's functions under their declared names whatever the import's aliases (`ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TopLevelEnv.java`, `explicitFunctionNames`, `unambiguousFunctionNames`), read in the code, not tried. Two imports, one of them under an alias, clash so too. Workaround: another name for the unit's own function.

## Row 1780, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk refuses at load overloads whose overlap a third declaration holds, where the overlap lies in a parameter of a tuple type beside another parameter: `m(n: ZZ32, p: (Aa, Any))` and `m(n: ZZ32, p: (Any, Bb))` beside `m(n: ZZ32, p: (Aa, Bb))`, 'are unrelated ... no excluding pair is present'
- Reproducer: `ProjectFortress/tests/XXXPairParameterOverlapCoveredWalk.fss`
- Notes: siblings: R-539, R-1781. A functional method's one pair beside `self` is refused so too. Compiled, both programs run and choose right. A lone tuple parameter of a function is read as its elements and loads. The search for a covering declaration reads a tuple type as one type and never element by element (`OverloadedFunction.overlapCoveredBy`, `intersectionPieces`), read in the code, not tried. At 4b11603bae too. Workaround: parameters of their own for the elements.

## Row 1781, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk refuses an object whose bodies together cover an inherited abstract method only through an element of a tuple parameter: `m(self, p: (A1, ZZ32))` and `m(self, p: (A2, ZZ32))` below `m(self, p: (Aa, ZZ32))`, `Aa comprises { A1, A2 }`, 'does not define an abstract method'
- Reproducer: `ProjectFortress/tests/XXXAbstractPairCoveredByPartsWalk.fss`
- Notes: siblings: R-725, R-1780. Compiled, the program runs. `Constructor.coverParts` splits a type by its own `comprises` clause, which a tuple type has none of, read in the code, not tried. The compiled checker refuses it as well where the pair stands beside another parameter, as in a dotted `m(n: ZZ32, p: (Aa, ZZ32))`. At 4b11603bae too. Workaround: parameters of their own for the elements.

## Row 1782, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a reference that writes the static argument of an overloaded generic function dies when its value is called, where two of the declarations take the argument: `k = mk[\ZZ32\]`, then `k()`, for `mk[\T\]()` beside `mk[\T\](x: T)`, 'Unable to read serialized data for ... Intersection'
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericOverloadedValueAtWritten.test`
- Notes: siblings: R-1421, R-559. On both libraries; walk runs it. A direct call `mk[\ZZ32\]()` runs, and so does the value where one declaration alone has the name. The value's class is asked for by the intersection of the arrows of the whole set, for which no template exists, read from the message, not traced. Workaround: a function expression, `fn (): String => mk[\ZZ32\]()`.

## Row 1783, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `fortress api` dies at a component that declares a dimension, a unit, a property or a test at top level: 'IllegalArgumentException: Visitor ...ApiMaker does not support visiting values of type ...SpanInfo'
- Reproducer: none
- Notes: siblings: R-1227. `fortress api` on `component AmDim export AmDim dim Length end`, and on one with `unit meter`, `property p = FORALL (x: ZZ32) x = x` or `test t[x <- 0#3] = f()`, each at c9d43626d0 and at 4b11603bae; also on `tests/dimensionUnitDecl.fss`. `nodes_util/ApiMaker.java` visits each declaration and has a case for a trait, an object, a variable, a function and a type alias alone. The text: the api holds 'declarations for all definitions' of the component. Whether a test or a property counts as one, the text does not say. Workaround: take the declaration out for the command.

## Row 1784, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `fortress api` dies at a component whose header holds a type alias in a where clause or a boolean literal in a contract: 'Visitor ...FortressAstToConcrete does not support visiting values of type ...WhereTypeAlias' (`...BooleanLiteralExpr`)
- Reproducer: none
- Notes: siblings: R-1227. `fortress api` on `same[\T\](x: U): U where { type U = T } = x`, and on `f(x: ZZ32): ZZ32 requires { true } = x`, each in a component of its own, at c9d43626d0; also on `compiler_tests/ExportTraitWhereClause.fss` and `compiler_tests/XXXOutcomeOutsideEnsures.fss`. The printer of trees, `tools/FortressAstToConcrete.java`, has no case for the two nodes, so `fortress unparse` of such a tree has none either, by reading. Workaround: write the api by hand.

## Row 1785, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `fortress api` writes an operator in forms that the parser refuses: an enclosing or subscripting one with a stray `_`, `opr <\| x: RR64 _\|>: String` and `opr  i: ZZ32 _[_]: ZZ32`; a postfix one against the colon, `opr (x: ZZ32)!: ZZ32`; one of an import's except list without `opr`
- Reproducer: none
- Notes: siblings: R-1227. At c9d43626d0, `fortress api -out P.fsi P.fss`, then `fortress parse P.fsi`, refused: `tests/Brackets.fss`, `Library/CaseInsensitiveString.fss` (its `opr [i:ZZ32]`), `tests/PostfixAfterExponentiation.fss`, `compiler_tests/XXXImportExceptOperator.fss` (`except -`). The printer, `tools/FortressAstToConcrete.java:645-664`, prints an enclosing operator's halves with the mark `_` of its name. Workaround: correct the written api by hand.

## Row 1786, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `fortress api` writes the `var` of an object's value parameter into the api, `object Ctr(var n: ZZ32)`, which the parser refuses there: 'var cannot modify an object parameter, n'
- Reproducer: none
- Notes: siblings: R-1227. At c9d43626d0, `fortress api -out P.fsi P.fss` on a component with the claim's object, then `fortress parse P.fsi`; `compiler_tests/AtomicFieldCompiled.fss` alike; of 2,439 apis that the tool writes for the components of the library, the test folders and the demos, 25 are refused so. `ApiMaker.forVarDecl` drops `var` from a field, as its comment says, and `forObjectDecl` copies the parameters as they stand. Workaround: take `var` out of the written api.

## Row 1787, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `fortress api` writes a top-level variable that is mutable by `:=` alone, `count: ZZ32 := 1`, as an immutable one, and the export check refuses the component with it: 'due to different mutabilities'
- Reproducer: none
- Notes: siblings: R-1227. `fortress api -out OaMut.fsi OaMut.fss`, then `fortress typecheck OaMut.fss`, on `component OaMut export { OaMut, Executable } count: ZZ32 := 1 run(): () = count := 2 end`, at c9d43626d0 and 4b11603bae; 13 of the 605 components of `compiler_tests/` and `library_tests/` tried so. `nodes_util/ApiMaker.java`, `forVarDecl`, hands on the modifiers as written, and `:=` sets none; an api needs `var count: ZZ32` (`basic/variables.tex`, "Top-Level Variable Declarations"). Workaround: write `var` in the component.

## Row 1788, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `fortress api` drops `covariant` and `contravariant` from a static parameter, `trait Source[\covariant T\]`, and the export check refuses the component with the written api: 'due to different static parameters'
- Reproducer: none
- Notes: siblings: R-1227. `fortress api -out`, then `fortress typecheck`, on a component with `trait Source[\covariant T\] next(): T end`, at c9d43626d0 and 4b11603bae; 7 of the 605 components of `compiler_tests/` and `library_tests/` tried so, as `VarianceTest2`. The printer, `tools/FortressAstToConcrete.java`, `forStaticParamOnly`, writes the name and the bounds and no variance. Workaround: write the variance into the written api.

## Row 1789, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `fortress api` writes a component's `import java` into the api without the word `java`, and the api is refused: 'Could not find an implementation for API com.sun.fortress.nativeHelpers.simplePrintln'
- Reproducer: none
- Notes: siblings: R-1227. `fortress api -out`, then `fortress typecheck`, on a component with `import java com.sun.fortress.nativeHelpers.{simplePrintln.nativePrintln => jPrintln}`, at c9d43626d0 and 4b11603bae; also `compiler_tests/Compiled0.fss`. The printer, `tools/FortressAstToConcrete.java`, `forImportNamesOnly`, reads no foreign language, and `ApiMaker.forComponent` hands on every import of the component, also one that no declaration of the api needs. Workaround: take the import out of the written api.

## Row 1790, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `fortress api` writes a tuple type whose first and last elements are in parentheses without its own: `f(p: ((ZZ32, ZZ32), (ZZ32, ZZ32))): ZZ32` as `f(p: (ZZ32, ZZ32), (ZZ32, ZZ32)): ZZ32`, a function of two parameters
- Reproducer: none
- Notes: siblings: R-1227. `fortress api` on a component with that function, at c9d43626d0 and 4b11603bae; the export check then finds no definition of the written one, 'Missing declarations'. The printer, `tools/FortressAstToConcrete.java:194-197`, `inParentheses`, takes a text that starts with `(` and ends with `)` for one that is in parentheses already. Workaround: correct the written api by hand.

## Row 1791, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker stops at an api whose declaration has a contract that applies a function: '** bug! Result of typechecking still contains intermediate nodes. Api at ...'
- Reproducer: `ProjectFortress/compiler_tests/XXXApiContractApplied.test`
- Notes: siblings: R-1479. `half(x: ZZ32): ZZ32 requires { isPositive(x) }` in an api that a component exports, with the prelude and with the one library, also at 4b11603bae. The same contract in a component alone checks, and a contract of operators and variables alone checks in an api too. Where the application is an operand, as `half(x) > 0`, the crash is R-1479's ClassCastException. By the message, the tree of an exported api keeps the application that the checker rewrites in a component. Walk runs a program over such an api. Workaround: leave the contract out of the api.

## Row 1792, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a call that runs an object's generic method `m[\T\](x: T)` beside its varargs method `m(xs: ZZ32...)` dies as the method's class loads: 'VerifyError: Operand stack underflow'
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryVarargsMethodBesideGeneric.test`
- Notes: siblings: R-1086, R-1506, R-1724. `O.m("s")` in an object `O`, also at 4b11603bae. A call that runs the varargs method answers right, and so does the same pair of functions at top level (`one_library_tests/VarargsBesideGenericOneParameter.test`); beside `m(x: ZZ32)` in place of the varargs one, the generic method runs. Walk runs the program. The mechanism is not read: the class that fails holds one call, of a method with fewer or more arguments than it hands on. Workaround: give the varargs method its own name.

## Row 1793, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `fortress parse` names no fault at a plain syntax error: at an api that holds `opr <\| x: RR64 _\|>: String` it ends with exit code 1 and prints 'Turn on "-debug interpreter" for Java-level stack trace.' alone, where `fortress typecheck` of a component that imports it names the place
- Reproducer: none
- Notes: siblings: R-1785. `fortress parse Zapi.fsi` on `api Zapi opr <\| x: RR64 _\|>: String end`, one part a line, at c9d43626d0 and 4b11603bae. `Shell.parse` prints the error's message only where the Java stack trace is on, which the hint does not say: `-debug stacktrace` prints it, `-debug interpreter` does not. What the parser reports with words of its own, as a wrong delimiter or 'a numeral contains letters', is printed. Workaround: `fortress parse -debug stacktrace FILE`.

## Row 1794, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: design limit (prelude).
- Claim: compiled against the compiler's prelude, a program that imports the interpreter's library, `import FortressLibrary.{...} except { Maybe }`, itself or through an api, is refused at name binding, 'Type name may refer to: FortressLibrary.Exception, CompilerBuiltin.Exception'
- Reproducer: `ProjectFortress/tests/ImportExceptLibrarysWalk.fss`
- Notes: siblings: R-71, R-288. The program is valid; walk runs it, and so does the one library. The prelude is imported beside the library that the program names, so a name of both stands for two things, and one that the prelude lacks is undefined, 'DelegatedIndexed is undefined.': 1793 errors. An api that imports `FortressBuiltin` stops its client so too, 294 errors. In `tests/`: `ImportAliasTypeWalk`, `ImportAliasFunctionWalk`, `ImportedOperatorNamedAsLibrarysWalk`, `InheritedMethodUnimportedApiWalk`, `OnDemandOperatorMethodBesideFunctionWalk`, `XXXImportAliasBesideLibrarysTypeWalk`. The switch-over deletes the prelude. Workaround: `FORTRESS_LIBRARY=one`.

## Row 1795, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: library gap vs spec (prelude).
- Claim: the compiler's prelude declares no `abort`, the function that leaves an `atomic` block and runs it again: a call `abort()` compiled against it is refused, 'Variable abort is not defined.'; walk and the one library have it
- Reproducer: `ProjectFortress/tests/DrandomTryAtomicWalk.fss`
- Notes: siblings: R-344, R-353. `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:604` declares it, and no api of the prelude does. On the one library the same program stops later, at its `tryatomic` (R-353). The switch-over deletes the prelude. Workaround: the program binds the helper itself, `abortC(): () = builtinPrimitive("com.sun.fortress.nativeHelpers.runtime.abort")`, as `ProjectFortress/compiler_tests/NestedAtomicAbortCompiled.fss:5` does.
