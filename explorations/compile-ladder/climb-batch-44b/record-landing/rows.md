<!-- The record-landing workflow's evidence of the gap ledger: each row that a45ec22de..4c2932f31 opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- rewritten: 320, 387, 405, 528, 537, 559, 764, 852, 854, 883, 1016, 1079, 1225, 1277, 1430, 1449, 1486, 1541, 1587, 1639
- closed as FIXED: 327, 340, 506, 757, 882, 917, 1017, 1067, 1070, 1080, 1166, 1241, 1293, 1299, 1307, 1444, 1459, 1468, 1495, 1514, 1540, 1547, 1566, 1570, 1576, 1592, 1602, 1603, 1604, 1605, 1606, 1607, 1608, 1609, 1611, 1612, 1613, 1614, 1615, 1616, 1617, 1618, 1619, 1620, 1628, 1631, 1632, 1633, 1635, 1637, 1638, 1640, 1641, 1645, 1648, 1650, 1651, 1652, 1653, 1654, 1656, 1657, 1661, 1662, 1663, 1664, 1667, 1668
- noted: 339, 354, 368, 375, 417, 440, 501, 539, 546, 551, 616, 661, 663, 705, 706, 763, 807, 818, 885, 893, 923, 936, 1033, 1131, 1212, 1223, 1224, 1227, 1230, 1238, 1242, 1250, 1294, 1422, 1437, 1456, 1503, 1506, 1507, 1558, 1588, 1647
- opened: 1673, 1674, 1675, 1676, 1677, 1678, 1679, 1680, 1681, 1682, 1683, 1684, 1685, 1686, 1687, 1688, 1689, 1690, 1691, 1692, 1693, 1694, 1695, 1696, 1697, 1698, 1699, 1700, 1701, 1702, 1703, 1704, 1705, 1706, 1707, 1708, 1709, 1710, 1711, 1712, 1713, 1714, 1715, 1716, 1717, 1718, 1719, 1720, 1721, 1722, 1723, 1724, 1725, 1726, 1727, 1728, 1729, 1730, 1731, 1732, 1733, 1734, 1735, 1736, 1737, 1738, 1739, 1740, 1741, 1742, 1743, 1744, 1745

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 320, rewritten (claim, notes)

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: an api implemented by a component of another name does not link unless the user maps the api to it by hand: a reference to its exported variable or function resolves to a class named after the api, which no component emits
- Claim at the base: an api implemented by a component of another name does not link: a reference to its exported variable or function resolves to a class named after the api, which no component emits
- Reproducer: `ProjectFortress/compiler_tests/XXXExportVarRungXLinked.test`
- Notes now: siblings: R-1684, R-1685. The declaring class is named after the component (`CodeGen.java:479`), a reference to it after the api (`NamingCzar.jvmClassForToplevelDecl`), and `Linker.whoIsImplementingMyAPI` returns the api's own name without a map entry (`linker/Linker.java:62-76`). So `fortress link` and walk (`GraphRepository.java:347`) refuse, 'Could not find an implementation for API'; files compiled one by one die `NoClassDefFoundError: P8Api$shared`. The map, `bin/comp/tlink alink API COMPONENT`, or `clink` for one importer, links functions (`explorations/reviews/repository-harvest-2026-12-23/REPORT.md`, 3.4). Workaround: name the api after its component. full text: history, R-320
- The notes gained: siblings: R-1684, R-1685. The declaring class is named after the component (`CodeGen.java:479`), a reference to it after the api (`NamingCzar.jvmClassForToplevelDecl`), and `Linker.whoIsImplementingMyAPI` returns the api's own name without a map entry (`linker/Linker.java:62-76`). So `fortress link` and walk (`GraphRepository.java:347`) refuse, 'Could not find an implementation for API'; files compiled one by one die `NoClassDefFoundError: P8Api$shared`. The map, `bin/comp/tlink alink API COMPONENT`, or `clink` for one importer, links functions (`explorations/reviews/repository-harvest-2026-12-23/REPORT.md`, 3.4).; they lost: Fixed half: mutability crosses the api (`Operators.scala:467`, `CodeGen.forVarRef`), fixed 4e4b80253, test `ExportVarRungX`. Open: `packageAndClassName` is the component's (`CodeGen.java:397`); `functionalRefToPackageClassAndMethod` (`:4055-4115`) and `NamingCzar.jvmClassForToplevelDecl` (`NamingCzar.java:1699-1702`) resolve to the api's; `Linker.whoIsImplementingMyAPI` returns the api's own na...

## Row 327, closed as FIXED

- Section: 6. Integer arithmetic. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (tests).
- Claim: `ProjectFortress/library_tests/ChooseTest3.fss:125` does not reach the `ZZ64` algorithm's fast/slow boundary that its comment at `:122-123` names: …
- Claim at the base: `ProjectFortress/library_tests/ChooseTest3.fss:125` does not reach the `ZZ64` algorithm's fast/slow boundary that its comment at `:122-123` names: compiled, in `verifyChoose(3037000500+j, 2)` the numeral is taken at `ZZ32`, `j`'s type, which does not hold it; walk reaches it
- Reproducer: `ProjectFortress/tests/SmallIntegerTypes.fss`
- Notes now: fixed `82a6177fb`; ChooseTest3.fss, which no gate runs, runs to PASS compiled at 084ebfb544, its line 125 at ZZ64; full text: history, R-327
- The notes gained: fixed `82a6177fb`; ChooseTest3.fss, which no gate runs, runs to PASS compiled at 084ebfb544, its line 125 at ZZ64;; they lost: Compiled, the numeral keeps its value (F-118), so the call stops with `Not in range for ZZ32: 3037000500`, as the identical line of `IntegerChoose2.fss` did before it was repaired (`explorations/compile-ladder/repair-r2-literal-wrap/REPORT.md`, "What part one uncovered"); not run on this file. Walk: `j: ZZ32 = 1; 3037000500 + j` prints `3037000501` (at f9d6b40514, plan-37 triage slice 4). Fix:...

## Row 339, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a generic function or object instantiated at the void type `()` compiles and dies at run time, `AbstractMethodError` or `NoSuchMethodError`, when a parameter has the static parameter's type, also when dispatch picks a generic overload: `h[\T\](x: T): ZZ32 = 1` called as `h(())`
- Reproducer: ProjectFortress/one_library_tests/XXXOneLibraryLoopOverDefaultSeq.test
- Notes now: siblings: R-832. `h` dies so (`perf-probes/bound-any-compiled/REPORT.md`); under the one library a `for` over `seq(a.reverse)`, the default seq's `generate` at `R = ()` (`Library/FortressLibrary.fss:4288-4294`), dies, 'NoSuchMethodError: FVoid Arrow⟦☃,☃⟧.apply(FVoid)'. The closure `id⟦☃⟧` defines `apply(LFVoid;)`, `Arrow⟦☃,☃⟧` declares `apply()`: `NamingCzar` writes `☃` for no parameter and for `()` alike (`compiler/NamingCzar.java:1212`, `:1305-1306`, at c124c6b65), and the class loader's void cases add no nullary bridge (`InstantiatingClassloader.java:604`, `:1009`). Workaround: walk. So dies `SUFFIX_SUM`'s loop (`tests/IntegerOrderNumerals.fss:60`). full text: history, R-339
- The notes gained: So dies `SUFFIX_SUM`'s loop (`tests/IntegerOrderNumerals.fss:60`).

## Row 340, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a `typecase` tuple clause spread into a call, and the other shapes below, crash the code generator where two paths reach a coercion at unlike stacks: …
- Claim at the base: a `typecase` tuple clause spread into a call, and the other shapes below, crash the code generator where two paths reach a coercion at unlike stacks: 'Error trying to close method scope'
- Reproducer: `ProjectFortress/compiler_tests/TupleClauseSpreadRungG.test`
- Notes now: fixed `572d18036`; its shape of two result types that convert into the declared type is R-1711, a numeral-valued `try` operand R-526; full text: history, R-340
- The notes gained: fixed `572d18036`; its shape of two result types that convert into the declared type is R-1711, a numeral-valued `try` operand R-526;; they lost: siblings: R-498, R-526. ASM's `Frame.merge` fails. Shapes, measured before the checker converted a numeral at the expected type where it stands, not run since: an `if` argument coerced to an overloaded method's parameter; a size read in a clause; a numeral-valued `try` operand (R-526); a `ZZ32` function's `try` body with a numeral `catch` value. A `typecase` body, a `try` compared with a numera...

## Row 354, noted

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses, in an api, every declared type that extends a trait whose `comprises` clause has `...`, listed or not, so the grammar's listed-plus-ellipsis form cannot be written in an api that declares the listed type
- Reproducer: `ProjectFortress/compiler_tests/XXX3q.test`
- Notes now: siblings: R-357. The refusal, 'Invalid comprises clause: a trait with a comprises ..., such as T, should not be extended', is a test of `isApi` and the ellipsis alone (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeHierarchyChecker.scala:338-341` at c124c6b65). The team's `ProjectFortress/test_library/Compiled3.q.fsi:12-15` has the shape; `compiler_tests/XXX3q.test` and `XXX10p.test` pin the refusal. Workaround: declare the extender in the component. Repair: `explorations/compile-ladder/rung-library-defects/REPORT.md`. full text: history, R-354
- The notes gained: nothing; they lost: A red/green run must clear the component's `analyzed_cache` and `bytecode_cache` entries, or a stale cache shows the `XXX` test red.

## Row 368, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the compiled path refuses a whole imported Java class if a public method has a parameter or result type that no Fortress type maps: the import where the type is of another Java package, as `java.lang.Class` or `java.util.List`, the native-wrapper generator where it is a class of the helper's package
- Reproducer: none
- Notes now: siblings: R-895, R-874, R-1250. `FortressMethodAdapter.visitMethod` skips a private method (`ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java:257-275`), not a package-private one. A public method over the helper class itself fails the wrapper, 'No Fortress type (yet) for foreign Java type descriptor' (`toImplFFFF`, `:295-302`); one over `Class<?>`, `java.util.List<?>` or `java.io.File` fails the import first, 'Attempt to import an API not in the repository: java.lang' (`java.util`, `java.io`) (compiles at dc5a8bd2c and 2212ddf1f). No gated test yet; one can stand since R-1299's repair. Workaround: give each public helper a mappable signature.
- The notes gained: 2212ddf1f). No gated test yet; one can stand since R-1299's repair.; they lost: 2212ddf1f, climb batch 38b rung M and its skeptic). No gated test: R-1299.

## Row 375, noted

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the compiled path cannot compile an object expression: `o: Shape = object extends Shape end` stops `fortress compile` with `CompilerError: Can't compile ObjectExpr at file:line`
- Reproducer: `ProjectFortress/compiler_tests/XXXObjExprRungS.test`
- Notes now: siblings: R-570, R-127, R-128. `CodeGen.defaultCase` throws it: `CodeGen` has no `forObjectExpr`, and no pass lifts an object expression into a declaration. The team's converter, `compiler/desugarer/ObjectExpressionVisitor.java` with four helpers, left on 2010-07-26 (`9e6082f875`; read it at `9e6082f875^`). Its programs stay, `ProjectFortress/tests/objectCC*.fss`; nothing reads the switch `Shell.getObjExprDesugaring()` that `fortress desugar` sets. Walk runs the same program, and `tests/DottedMethodShadowsField.fss` and `tests/TraitFieldThroughReceiverWalk.fss`, valid too. Over two traits, code generation stops earlier, `emitDesc of type AND(A,B) failed` (R-570). full text: history, R-375
- The notes gained: R-570, R-127, R-128. `CodeGen.defaultCase` throws it: `CodeGen` has no `forObjectExpr`, and no pass lifts an object expression into a declaration. The team's converter, `compiler/desugarer/ObjectExpressionVisitor.java` with four helpers, left on 2010-07-26 (`9e6082f875`; read it at `9e6082f875^`). Its programs stay, `ProjectFortress/tests/objectCC*.fss`; nothing reads the switch `Shell.getObjExprDesugaring()` that `fortress desugar` sets. Walk runs the same program, and `tests/DottedMethodShadowsField.fss` and `tests/TraitFieldThroughReceiverWalk.fss`, valid too. Over two traits, code generation stops earlier, `emitDesc of type AND(A,B) failed` (R-570).; they lost: R-570. `CodeGen.defaultCase` throws it (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1675-1677`, `throw sayWhat(x)`, at c124c6b65): `CodeGen` has no `forObjectExpr`, and the desugaring that would lift an object expression into a declaration runs only under `fortress desugar` (`Shell.getObjExprDesugaring()`, `ProjectFortress/src/com/sun/fortress/Shell.java:262-264`, set at...

## Row 387, rewritten (spec) (changed after the landing)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under `walk`, a body whose return type is declared is not converted by coercion: `r(): Wide = NarrowOf(3)` returns the `NarrowOf`, and `r().big` ends the run with "Cannot find definition for method", where the compiled run converts and answers `3`
- Reproducer: `ProjectFortress/tests/XXXCoercionReturnRungC.fss`

## Row 405, rewritten (spec) (changed after the landing)

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: a function's untyped value parameter that no exported api types is refused compiled, as is a method's that no api or implemented declaration types, and an object expression's; walk runs a function's at `Any`, and keeps a trait's method's at `Any` where it implements one, refusing an object below it
- Reproducer: `ProjectFortress/compiler_tests/XXXObjectExpressionMethodTypesFromImplemented.test`

## Row 417, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: FIXED. Class: implementation gap (runtime).
- Claim: the compiled run's first load of an instantiated closure class is not safe on two threads
- Reproducer: `ProjectFortress/compiler_tests/FirstLoadThreadsRungG.test`
- Notes now: fixed fd5cb4864 (climb batch 6.5, rung G). A name whose load failed gave null at each later request; since f915db8ac1 it gives its first error (`compiler_tests/SizeLoaderConditionTwiceCompiled.test`); full text: history, R-417
- The notes gained: A name whose load failed gave null at each later request; since f915db8ac1 it gives its first error (`compiler_tests/SizeLoaderConditionTwiceCompiled.test`);; they lost: Unchanged, by reading: a name whose load failed stays in `history`, and a later load of it returns null (`ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java:189-193` at 052a7c3fe);

## Row 440, noted

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: library gap vs spec (library).
- Claim: under `walk`, `QQ` answers 0/0 compared with itself with `true` for `=`, `<=` and `>=`, and with `EqualTo` for `CMP`, where the specification makes 0/0 unordered with itself, so that the five comparisons are false and `CMP` answers `Unordered`
- Reproducer: `ProjectFortress/tests/XXXRationalUnorderedRungP.fss`
- Notes now: `QQ`'s `opr =` (`Library/FortressLibrary.fss:597-598` at c124c6b65) compares numerators and denominators, under the team's comment "0/0 = 0/0 is supposed to be true (//unlike// the behavior of floating-point NaN)" (`:596`); its `<=` and `>=` (`:605`, `:607`) and `StandardPartialOrder`'s `CMP` (`:224-229`), whose body `QQ`'s own `CMP` has now, answer from it, while `0/0 < 0/0` is `false` and `0/0 CMP 1` `Unordered`. `MIN`, `MAX` and `MINMAX` (`:610-619`), `MINNUM` and `MAXNUM` (`:658-661`) find 0/0 by `=`. The prelude has no `QQ`. 0/0 against a finite value is gated by `ProjectFortress/tests/ComparisonAtNaNWalk.fss`. Full text: history, R-440
- The notes gained: (`:224-229`), whose body `QQ`'s own `CMP` has now,; they lost: (`:224-229`)

## Row 501, noted (changed after the landing)

- Section: 6. Integer arithmetic. Status: NEGATIVE-VERIFIED. Class: design limit (specification).
- Claim: the specification names `GCD` and `LCM` among the idempotent (semilattice) operators, which they are on the nonnegative integers only: `-4 GCD -4` and `-4 LCM -4` are `4` on `ZZ32` and `ZZ64`, on both paths
- Reproducer: none
- Notes now: The passage is `Specification/advanced-lib/algebraic-constraints.tex:1158-1159`; the results are nonnegative by `Specification/basic-lib/basic-integers.tex:584-592` (at 832988d7c), and under walk on the five integer types (`tests/IntSemanticsRungI.fss`). The lattice sentence of `:594-596` already says "strictly positive integers". The repair is text, for example 'on the natural numbers'. No program gates a passage of the specification. Probe `explorations/compile-ladder/rung-spec-integer-rules/probes/skeptic/SkGcdIdem.fss`, in the parent of ab067d9b6. full text: history, R-501
- The notes gained: `Specification/advanced-lib/algebraic-constraints.tex:1158-1159`;; they lost: `Specification/advanced-lib/algebraic-constraints.tex:1159-1160`;

## Row 506, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: **the compiled checker's coercion attempt tries at most 64 combinations of the types it chooses for a generic's lone type parameters, and refuses a …
- Claim at the base: **the compiled checker's coercion attempt tries at most 64 combinations of the types it chooses for a generic's lone type parameters, and refuses a call beyond them**: `g4(z, z, z, z, z)` for a `ZZ32` `z` with `g4[\A, B, C, D\](a: A, b: B, c: C, d: D, m: ZZ64)` is refused
- Reproducer: `ProjectFortress/compiler_tests/InferManyLoneParameters.test`
- Notes now: fixed `82a6177fb`; full text: history, R-506
- The notes gained: fixed `82a6177fb`;; they lost: siblings: R-507. The cap is `combos.size > 64` (`scala_src/typechecker/impls/Functionals.scala:394` at fa13e6383c). A lone parameter that numerals alone fix takes their default, its one choice, so `g3(1, 2, 3, 4)` is accepted. A `ZZ32` argument has four choices on the prelude (none, `ZZ32`, `ZZ64`, `ZZ`), so three such parameters make 64 and pass, and four make 256. Cured by patch 3 of `explora...

## Row 528, rewritten (claim, notes)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: library gap vs spec (prelude).
- Claim: on the compiled path the prelude's `RR32` declares no `=` and takes `Equality`'s, which calls `===`, whose `RR32` declaration calls `=`: `a = b` over two `RR32` values, `a = 1.5` and `c = 0` compile clean and overflow the stack when they run
- Claim at the base: on the compiled path the prelude's `RR32` declares no `=` and takes `Equality`'s, which calls `===`, whose `RR32` declaration calls `=`: `a = b` over two `RR32` values and `a = 1.5` compile clean and overflow the stack when they run, and `c = 0` is refused, 'Ambiguous coercion in call to operator ='
- Reproducer: `ProjectFortress/library_tests/XXXRR32EqualityRungV.test`
- Notes now: siblings: R-529, R-1059. At 647163a9c4 the prelude's `RR32` declares only its numeral coercions (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:955-958`), `Equality`'s `=` is `(self === other)` (`Library/CompilerAlgebra.fss:26`) and `opr ===(a:RR32, b:RR32)` is `a=b` (`Library/CompilerLibrary.fss:67`): 'java.lang.StackOverflowError'. The numeral of `c = 0` has the type of `c`, so the call reaches that `=` (`compiler_tests/XXXNumeralEqualsRR32Compiled.test`, with its link `NumeralEqualsRR32CompiledLink.test`). Repair: the one library's `RR32` at the switch-over; the curator's decision adds no prelude declaration. Workaround: bind `r: RR64 = c` and compare `r`.
- The notes gained: The numeral of `c = 0` has the type of `c`, so the call reaches that `=` (`compiler_tests/XXXNumeralEqualsRR32Compiled.test`, with its link `NumeralEqualsRR32CompiledLink.test`). Repair: the one library's `RR32` at the switch-over; the curator's decision; they lost: At `c = 0` both `Equality[\RR32\]`'s `=`, its `self` read at the trait, and `RR64`'s need a coercion, and neither is more specific (`compiler_tests/XXXNumeralEqualsRR32Compiled`). Repair: the one library's `RR32` at the switch-over; P-37

## Row 537, rewritten (claim, reproducer, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call over generic declarations none of which is less specific than every other dies at its overload class, 'Unable to read serialized data': `sort[\P extends A\](x: ListI[\P\])` beside `sort[\Q extends B\](x: ListI[\Q\])` and `sort[\R extends { A, B }\](x: ListI[\R\])`
- Claim at the base: two generic declarations of one name whose parameters have different bounds compile and link, and the compiled run dies at the call's overload class, unloadable: `name[\T extends Shape\](x: T)` beside `name[\U extends Round\](x: U)`
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericBoundsMeet.test`
- Notes now: siblings: 413. The checker accepts the set, and the program links. The set has no principal member, so the call names its template at the members' intersection schema (`CodeGen.genericTemplate`, `compiler/codegen/CodeGen.java`), and the run finds no class of that name. The value `f[\A, B\]` of `tests/XXXGenericOverload2.fss`, a set of two, ends so too. A call whose set has a generic principal member runs (`compiler_tests/OverloadTwoGenericBare`, `OverloadExistentialMeet`). With both parameters named `T` code generation stops first, a row of its own. PLAN phase 5. full text: history, row 537
- The notes gained: the set, and the program links. The set has no principal member, so the call names its template at the members' intersection schema (`CodeGen.genericTemplate`, `compiler/codegen/CodeGen.java`), and the run finds no class of that name. The value `f[\A, B\]` of `tests/XXXGenericOverload2.fss`, a set of two, ends so too. A call whose set has a generic principal member runs (`compiler_tests/OverloadTwoGenericBare`, `OverloadExistentialMeet`).; they lost: these sets. Where the set's principal is generic (also `XXXOverloadExistentialMeet`) the call names its template at the principal's schema, as the writer does (climb batch 42d's C6), and the loader cuts the instance's name at the set name's first `,`: 'NoClassDefFoundError'. Else (`XXXGenericBoundsMeet`, `tests/XXXGenericOverload2.fss`) it names it at the members' intersection schema, 'Unable t...

## Row 539, noted (changed after the landing)

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk refuses at load the POPL 2019 paper's valid overload set, `m[\P\](x: ArraySeq[\P\])`, `m[\Q extends Num\](y: Seq[\Q\])` and `m[\R extends Num\](z: ArraySeq[\R\])`: the first two are refused, 'fails the Meet Rule', though the third holds their overlap
- Reproducer: `ProjectFortress/tests/XXXOverloadExistentialMeetWalk.fss`
- Notes now: siblings: R-416, R-550, R-779. For the Meet Rule walk seeks a third declaration on a generic pair's overlap only where `matchApart` matches each position as equal types, a static parameter or instances of one generic type (`interpreter/evaluator/values/OverloadedFunction.java:1374`, called from `genericMeetCovered` at `:1251`, at c124c6b65). It reads no supertype, so `ArraySeq[\P\]` against `Seq[\Q\]` matches nothing, and `domainsExcludeTogether` (`:1006`) finds no exclusion. The other two pairs load. Compiled, the checker accepts it and the run dies (R-537). full text: history, R-539
- The notes gained: nothing; they lost: Appendix I's 'Overloading with static parameters' names it.

## Row 546, noted (changed after the landing)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses the Meet Rule's closed-trait case for declarations with static parameters: the Meet Rule's own `comprises` example made generic, `tag[\X\]` on `S[\X\]`, `T[\X\]` and `V[\X\]`, is refused 'Invalid overloading of tag'
- Reproducer: `ProjectFortress/compiler_tests/XXXComprisesMeetGenericFunctions.fss`
- Notes now: siblings: R-543, R-566. The coverage check answers false for any declaration with static parameters (`coversOverlap`, `ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala:190`, at d4d454f9d), its stated scope; the proof addendum leaves generic families out (`explorations/reviews/comprises-type-level-proof-addendum.md`, "Source and scope"). Without static parameters the example compiles (`compiler_tests/ComprisesMeetCompiled.fss`). The same family as functional methods runs (`ComprisesMeetGenericTrait.test`; R-566); walk runs it, `tag(s) = 3`. full text: history, R-546
- The notes gained: nothing; they lost: Appendix I's 'The Meet Rule for traits with comprises clauses' names this row.

## Row 551, noted (changed after the landing)

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, the load check does not check a `comprises` clause declared outside the main component, so a type below none of its listed types loads and can dispatch to whichever of two incomparable declarations was written first
- Reproducer: `ProjectFortress/tests/XXXComprisesLibraryTraitUnlistedExtender.fss`
- Notes now: siblings: R-487, R-595, R-596, R-597, R-598. Main component's half fixed `7ed2a8387`; `checkComprisesClauses` skips another unit's clause (`interpreter/evaluator/BuildEnvironments.java:1239`, at 046c410c43); a two-trait case in history. The reproducer's `object Value extends AnyIntegral`, below none of `AnyIntegral`'s listed types, loads and prints `Value`. A program's object below `ZZ32`, `ZZ64`, `ZZ`, `NN64` or `RR64` is refused at load, 'Attempt to extend object type ZZ32', each being an object (`ProjectFortress/tests/NumberTypeExtendRefusedWalk.fss`). full text: history, R-551
- The notes gained: nothing; they lost: A fix revises Appendix I's "The traits that extend a closed trait".

## Row 559, rewritten (claim, notes)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: on the compiled path a generic declaration or a tuple at an intersection type dies loading its instance, 'Unable to read serialized data for Intersection⟦⟧', and the checker gives such an instance by six routes
- Claim at the base: on the compiled path, a generic declaration instantiated at an intersection type dies loading its instance, 'Unable to read serialized data for Intersection⟦⟧', and the checker gives such an instance by five routes
- Reproducer: `ProjectFortress/compiler_tests/XXXCoverageReturnInferred.test`
- Notes now: siblings: R-448, R-616, R-1067. No class for one. Route 1, an intersection fixes a bare parameter: `pass[\X\](x: X): X` on `choose(m)`. 2, a bound meets an unrelated expected trait (`XXXInferBoundMeetsExpectedTrait`). 3, an overloaded function passed to `idy[\X\]`. 4, a function expression so typed (`XXXIntersectionClosureResult`). 5, two arrow arguments' meet, `tag2(fa, fb)` (`explorations/reviews/jvm-name-collisions-2026-12-17/probes/ChkMeetOrder.fss`); walk refuses only this. 6, a tuple of a `typecase` clause's name, where the clause's type is beside the selector's (`XXXTypecaseNameTupleIntersection`) or above a union; refused in branches of numerals (`XXXTypecaseNameTupleBranches`).
- The notes gained: R-616, R-1067. No class for one. Route 1, an intersection fixes a bare parameter: `pass[\X\](x: X): X` on `choose(m)`. 2, a bound meets an unrelated expected trait (`XXXInferBoundMeetsExpectedTrait`). 3, an overloaded function passed to `idy[\X\]`. 4, a function expression so typed (`XXXIntersectionClosureResult`). 5, two arrow arguments' meet, `tag2(fa, fb)` (`explorations/reviews/jvm-name-collisions-2026-12-17/probes/ChkMeetOrder.fss`); walk refuses only this. 6, a tuple of a `typecase` clause's name, where the clause's type is beside the selector's (`XXXTypecaseNameTupleIntersection`) or above a union; refused in branches of numerals (`XXXTypecaseNameTupleBranches`).; they lost: R-616. No run-time class for an intersection; each ends in `xlationForGeneric` (`InstantiatingClassloader.java:2519` at c124c6b65). Route 1, an intersection argument fixes a bare parameter: `pass[\X\](x: X): X` on `choose(m)`. Route 2, the meet of a bound and an unrelated expected trait (`XXXInferBoundMeetsExpectedTrait.test`). Route 3, an overloaded function passed to `idy[\X\]`. Route 4, a fu...

## Row 616, noted (changed after the landing)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a call fails when its function arguments place on a type parameter bounded only from above two upper bounds that walk cannot meet: `ap2[\T\](g: T -> ZZ32, h: T -> ZZ32)` given `fn (x: Red)` and `fn (x: Round)` stops with a unification error
- Reproducer: `ProjectFortress/tests/XXXInferAboveTwoBoundsWalk.fss`
- Notes now: siblings: R-591. The error: 'Cannot unify Round->ZZ32(...) with T->FortressLibrary.ZZ32(...) abm=T=(BOTTOM,Red)'. The specification gives the intersection of the upper bounds, `Red` ∩ `Round`; walk has no intersection type (R-591). Compiled, the instance dies loading 'Intersection??' (R-559). full text: history, R-616
- The notes gained: nothing; they lost: The box in `Specification/basic/inference.tex` and Appendix I's entry "The inference of a call's static arguments" name the case.

## Row 661, noted

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED. Class: library gap vs spec (library).
- Claim: against the one library a strided range `a:b:c` is declared `Range[\ZZ32\]`, which is no generator and has no size, so the compiled checker refuses `seq(a:b:c)`, a `for` or a reduction over it, and `\|a:b:c\|`, where walk runs each
- Reproducer: `ProjectFortress/one_library_tests/XXXStridedRangeRungT.fss`
- Notes now: siblings: R-514. `opr :[\I\](r: Range[\I\], stride:I): Range[\I\]` (`Library/FortressLibrary.fsi:2421` at c124c6b65), under the team's comment that a `FullRange` form "doesn't obey the subtyping rule"; `Range` extends no `Generator` (`:2189`), while walk builds a strided full range, which `RangeInternals` gives `seq`. The reproducer compiles `seq(0:10:3)`, 'Could not check call to function seq'. Step 7 at de505ec51f: 'Could not check call to function seq', 'No such method Range[\ZZ32\].loop.' (`tests/StridedGrainWalk.fss:10`), 'Could not check call to operator \|_\|' (`tests/StridedSpanWalk.fss:10`). Workaround, for stride -1: `seq((0 # n).reverse)`. Also `Library/Shuffle.fss:23`.
- The notes gained: Also `Library/Shuffle.fss:23`.

## Row 663, noted (changed after the landing)

- Section: 8. Generators, reductions and ranges. Status: CONTESTED. Class: implementation gap (walk).
- Claim: under walk, a tuple of values is not below a tuple type over a self-bounded type parameter that nothing fixed when overloads are compared: in a `Holder[\OPEN\]`, `pick((1, 2))` runs `pick(x: Any)` beside `pick(x: (T,T))`, while a lone `one(x: (T,T))` runs
- Reproducer: `ProjectFortress/tests/OpenTupleDispatchWalk.fss`
- Notes now: siblings: R-825. Unsettled: walk leaves such a parameter open, so that it admits every value that walk checks against that type (`explorations/reviews/p1-judgement.md`), and no source speaks of a tuple or generic type that holds it. The library holds no such pair: `AssociativeReduction`'s abstract `simpleJoin` is typed at `R`. A probe measured it with methods: `sj(a: (T,T), b: (T,T))` beside an inherited abstract `sj(a: Any, b: Any): Any` is not chosen for two pairs (`compile-ladder/rung-walk-open-param/REPORT.md`, section 5). Workaround: write the static argument.
- The notes gained: walk leaves such a parameter open, so that it admits every value that walk checks against that type (`explorations/reviews/p1-judgement.md`), and no source speaks; they lost: the `revival-inference` callout of `basic/inference.tex` says the open parameter admits every value where walk checks a value against that type, and nothing

## Row 705, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a call written as another call's argument gets no expected type, so a static argument only its result mentions takes its bound: `takesBox64(mk())` with `mk[\T\](): BoxT[\T\]` fails at run time, 'got arg BoxT[\Any\]'
- Reproducer: `ProjectFortress/tests/XXXInferCallArgumentWalk.fss`
- Notes now: siblings: R-510. 'Unification error: Closure/Constructor for takesBox64 param 1 (b:BoxT[\ZZ64\]) got arg BoxT[\Any\]' at `XXXInferCallArgumentWalk.fss:15`; `takesBox64(wrapT(3))` gets `BoxT[\ZZ32\]` the same way. Walk takes an expected type only at a typed binding, a top-level variable, a field, an assignment or a declared return, not at an argument. Where another declaration accepts the argument at its bound, walk runs it: `s: String = f(mk())` runs `f(x: Any): Any`, not `f(b: BoxT[\ZZ64\])`. The compiled checker retries such an argument against each declaration's parameter type (`DeclarationChoice`'s `retyped`, R-455's fix). Workaround: write the static argument, `mk[\ZZ64\]()`.
- The notes gained: (`DeclarationChoice`'s `retyped`,; they lost: (`Functionals.retypedApplication`,

## Row 706, noted (changed after the landing)

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: design limit (walk).
- Claim: under walk, a generic declaration reached by dispatch whose type parameter only its return type mentions runs at its bound, not at the call's static type: `sort[\P\](x: Ltwo): Sorted[\P\]` beside `sort(x: Lst): Sorted[\A\]` gives `Sorted[\Any\]`, and `merge` of it with a `Sorted[\A\]` fails
- Reproducer: `ProjectFortress/tests/XXXGenericInstanceReturnOnlyWalk.fss`
- Notes now: siblings: R-510, R-538, R-699. 'Unification error: Closure/Constructor for merge param 1 (x:Sorted[\Any\]) got arg Sorted[\A\] of type Sorted[\A\]'. Walk has no static types, so no static type of the call bounds the instance, where the section asks for that bound. The paper's p. 11:7 `sort`/`merge` example, made invariant. `explorations/reviews/popl2019-examples.md`
- The notes gained: instance, where the section asks for that bound.; they lost: instance; the section's `\revision{revival-dispatch}` callout states walk's departure but names no row.

## Row 757, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (tools).
- Claim: `fortress compile` never looks at the jar: after `fortress typecheck` of the same file it writes none and exits 0, so with an older jar there, a …
- Claim at the base: `fortress compile` never looks at the jar: after `fortress typecheck` of the same file it writes none and exits 0, so with an older jar there, a program edited, type-checked, compiled and run prints what it printed before the edit, and with none, `fortress run` stops, 'Could not load P'
- Reproducer: `ProjectFortress/src/com/sun/fortress/repository/ComponentStoreJUTest.java`
- Notes now: fixed `7ab68ae34`; test method `testAnEditThatWasTypecheckedFirstIsCompiled`; full text: history, R-757
- The notes gained: fixed `7ab68ae34`; test method `testAnEditThatWasTypecheckedFirstIsCompiled`; full text: history, R-757; they lost: siblings: 1242, 1612, 1613, 1614. The old program runs at e95e207f4e (the script's 2): `Step` compiled, edited, `typecheck`, `compile`, exit 0, `run`: the old text. No jar at 3aea3da53, also with the jars deleted and the analysis cached: five prelude compiles exit 0, no jar. `repository/GraphRepository.java:283` takes a component whose `analyzed_cache` entry is no older than its source as done,...

## Row 763, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path, a value whose type has a `bool` static argument does not run: `unflagTrue(Flag[\true\](8))`, for `unflagTrue(f: Flag[\true\])` and `object Flag[\bool b\](v: ZZ32)`, compiles and stops at run time, 'NoClassDefFoundError: true$RTTIc'
- Reproducer: `ProjectFortress/compiler_tests/XXXBoolStaticArgRun.test`
- Notes now: siblings: R-406, R-761, R-764. The instance `Flag[\true\]` names `true` as a class, where a size takes its descriptor from `RTTIsize.of`. The same in a method's parameter type and at a generic function's written `[\true\]`, `unflagF[\true\](Flag[\true\](7))`. Not traced further. Walk runs the test's program.
- The notes gained: `RTTIsize.of`.; they lost: `RTTIsize.of`; the code generator gives a `bool` static parameter a type argument (`FnNameInfo.boundsFor`).

## Row 764, rewritten (claim, class, notes)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a method's own `bool` parameter written at the call, `O.unflag[\true\](Flag[\true\](7))`, and a receiver's, `f.isOn()` for `f: Flag[\true\]`, stop when the program runs, 'NoClassDefFoundError: true$RTTIc'
- Claim at the base: the compiled checker stops on a `bool` static argument at a method call, 'ClassCastException: TraitType cannot be cast to BoolExpr': a method's own `bool` parameter written at the call, `O.unflag[\true\](Flag[\true\](7))`, and a receiver's, `f.isOn()` for `f: Flag[\true\]`
- Reproducer: `ProjectFortress/compiler_tests/XXXBoolStaticArgMethodWritten.test`
- Notes now: siblings: R-307, R-761, R-763. The checker's half is repaired: `FnNameInfo.boundsFor` lets a `bool` parameter stand for itself, so both calls are checked and compiled (`BoolStaticArgMethodWrittenLink.test`). What is left is R-763's cause, a value's type that has a `bool` argument. The receiver's case: `explorations/compile-ladder/plan-42/probes/type-aliases/AliasBoolParam.fss`, on the one library. Walk runs both.
- The notes gained: The checker's half is repaired: `FnNameInfo.boundsFor` lets a `bool` parameter stand for itself, so both calls are checked and compiled (`BoolStaticArgMethodWrittenLink.test`). What is left is R-763's cause, a value's type that has a `bool` argument. The receiver's case: `explorations/compile-ladder/plan-42/probes/type-aliases/AliasBoolParam.fss`, on the one library. Walk runs both.; they lost: `FnNameInfo.normalizedSchema` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/FnNameInfo.java:185-206` at c124c6b65), called from `Functionals.checkExprFunctionals` (`scala_src/typechecker/impls/Functionals.scala:1735`), replaces each static parameter by `boundsFor`, a type argument for a `bool` one (`FnNameInfo.java:168-182`), so a `BoolRef` becomes a `TraitType` (`compiler/typechecker...

## Row 807, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (library).
- Claim: under walk, the library's `=/=` and three-argument `assert` compare by identity two values whose own `=` no `FortressLibrary` trait declares: for `object P(x: ZZ32)` with `opr =(self, other: P)`, `P(1) = P(1)` and `P(1) =/= P(1)` are both `true`, and `assert(P(1), P(1), msg)` fails
- Reproducer: `ProjectFortress/tests/XXXNotEqualOwnEquality.fss`
- Notes now: `opr =/=[\T\](a:T, b:T) = NOT (a=b)` and `assert` of two values, which tests `x =/= y`, call `=` in `FortressLibrary`'s scope (`Library/FortressLibrary.fss:98`, `:314`), where a functional `=` reaches a value's own body only through a `FortressLibrary` trait such as `Equality`; else `a SEQV b` (`:96`). With `extends Equality[\P\]` the test passes. `List` extends `Equality[\List[\E\]\]` for this reason (R-774). Compiled against the one library, `=/=` does so too (`Plain` in `explorations/perf-probes/generic-equals/programs/InGeneric.fss`, at 5e3fcaed6d); on the prelude it is refused, 'Could not check call to operator NE'. Workaround: extend `Equality[\T\]`, or write `assert(x = y, msg)`.
- The notes gained: =/=[\T\](a:T, b:T) = NOT (a=b)` and `assert` of two values, which tests `x =/= y`, call `=` in `FortressLibrary`'s scope (`Library/FortressLibrary.fss:98`, `:314`), where a functional `=` reaches a value's own body only through a `FortressLibrary` trait such as `Equality`; else `a SEQV b` (`:96`). With `extends Equality[\P\]` the test passes. `List` extends `Equality[\List[\E\]\]` for this reason (R-774). Compiled against the one library, `=/=` does so too (`Plain` in `explorations/perf-probes/generic-equals/programs/InGeneric.fss`, at 5e3fcaed6d); on the prelude it is refused, 'Could not check call to operator NE'. Workaround: extend `Equality[\T\]`,; they lost: =/=(a:Any, b:Any) = NOT (a=b)` and `assert(x:Any, y:Any, ...)`, which tests `x =/= y`, call `=` in `FortressLibrary`'s scope (`Library/FortressLibrary.fss:98`, `:307` at 00f2e1bdc), where a functional `=` reaches a value's own body only through a `FortressLibrary` trait such as `Equality`; else `opr =(a:Any, b:Any) = a SEQV b` (`:96`). With `extends Equality[\P\]` the test passes. `List` extend...

## Row 818, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator refuses a call with a type assumption at some of its dispatched arguments but not all where it calls a functional method or a dotted method, as `tag(Leaf asif Named, n)`: "Can't compile a dispatched call whose arguments are not all type assumptions"
- Reproducer: XXXAsIfPartialMethodCompiled
- Notes now: An overloaded function of the component compiles: the call dispatches on the others' run-time types among the declarations at or below the resolved one that take the assumed types (AsIfPartialDispatchCompiled). Same message: an assumed receiver (XXXAsIfPartialReceiverCompiled), a dotted call's argument (XXXAsIfPartialDottedArgCompiled), a dispatch holding a functional method (XXXAsIfPartialWithFunctionalMethodCompiled). Also at a receiver of a type variable whose bound overloads the method, `p.m(s asif Object)`, which ran the wrong declaration without a word until 211f87a304.
- The notes gained: Also at a receiver of a type variable whose bound overloads the method, `p.m(s asif Object)`, which ran the wrong declaration without a word until 211f87a304.

## Row 852, rewritten (claim, reproducer, notes)

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: a declaration with two value parameters of one name loads on both paths: `f(x: ZZ32, x: ZZ32): ZZ32 = x` runs and `f(1, 2)` prints 2, under walk and compiled
- Claim at the base: a declaration with two parameters, or two static parameters, of one name loads on both paths: `f(x: ZZ32, x: ZZ32): ZZ32 = x` runs and `f(1, 2)` prints 2; `g[\T, T\](x: T): T = x` runs and `g[\ZZ32, ZZ32\](3)` prints 3, under walk and compiled
- Reproducer: `ProjectFortress/tests/XXXTwoParametersOfOneNameRefused.fss`
- Notes now: siblings: R-1592. The text makes it a static error. `ExprDisambiguator.scala` gathers the names into a `Set[Id]` (`extractParamNames`, `:908-912` at 04d3f8648b). Two `Id`s of one text are equal whatever their spans, since `SpanInfo.equals` compares no field (`nodes/SpanInfo.java:46-55`), so the set drops the second before `checkForShadowingVars` (`:837-857`) sees it. A repair gives that check a list, and corrects its loops, which never reach the last name (`:847-848`). Two static parameters of one list are refused, 'Type T is already declared.' (`TypeDisambiguator.refuseDeclaredInReach`, `tests/TypeAliasDeclaredTwiceRefused`).
- The notes gained: siblings: R-1592. The text makes it a static error. `ExprDisambiguator.scala` gathers the names into a `Set[Id]` (`extractParamNames`, `:908-912` at 04d3f8648b). Two `Id`s of one text are equal whatever their spans, since `SpanInfo.equals` compares no field (`nodes/SpanInfo.java:46-55`), so the set drops the second before `checkForShadowingVars` (`:837-857`) sees it. A repair gives that check a list, and corrects its loops, which never reach the last name (`:847-848`). Two static parameters of one list are refused, 'Type T is already declared.' (`TypeDisambiguator.refuseDeclaredInReach`, `tests/TypeAliasDeclaredTwiceRefused`).; they lost: The text makes it a static error (`declarations.tex:426-431`). `ExprDisambiguator.scala` gathers the names into a `Set[Id]` (`extractParamNames`, `:908-912`; `extractStaticExprVars`, `:889-897`). Two `Id`s of one text are equal whatever their spans, since `SpanInfo.equals` compares no field (`nodes/SpanInfo.java:46-55`), so the set drops the second before `checkForShadowingVars` (`:837-857`) se...

## Row 854, rewritten (claim, notes)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: CONTESTED. Class: implementation gap (checker).
- Claim: the compiled checker does not check that a static parameter's bound names only parameters declared before it, the POPL 2019 paper's [Binding-Step] restriction (1); only the code generator's dispatch refuses a bound that is a later parameter, and walk runs it
- Claim at the base: the compiled checker does not check that a static parameter's bound names only parameters declared before it, the POPL 2019 paper's [Binding-Step] restriction (1); only the code generator's dispatch inference refuses a bare-variable bound that names a later one; by reading, no consequence shown
- Reproducer: none
- Notes now: `u2[\A extends B, B extends S\](x: A, y: B)` beside `u2(x: Any, y: Any)` stops the compile, 'Bad Scoping of static parameters found during runtime inference codegen' (at a45ec22ded; since climb batch 43's rung D also with `where { A extends B }`). The checker binds the parameters together (`KindEnv.scala:40-51`); `OverloadSet.generateCall` reads `Y extends X`, `X` earlier, as a lower bound on `X` (`explorations/reviews/popl2019-rules-map.md`, finding 5). The rule (`Papers/Variance/lang.tex:407-411`, `:438-439`) lets dispatch solve a call's parameters right to left in one pass (`resolve.tex:509-523`). Settles it: phase 5's dispatcher design (R-538), which must fix one orientation.
- The notes gained: `u2[\A extends B, B extends S\](x: A, y: B)` beside `u2(x: Any, y: Any)` stops the compile, 'Bad Scoping of static parameters found during runtime inference codegen' (at a45ec22ded; since climb batch 43's rung D also with `where { A extends B }`). The checker binds the parameters together (`KindEnv.scala:40-51`); `OverloadSet.generateCall` reads `Y extends X`, `X` earlier, as a lower bound on `X` (`explorations/reviews/popl2019-rules-map.md`, finding 5).; they lost: By reading, not run (`explorations/reviews/popl2019-rules-map.md`, finding 5 and section 4, at 501140f96): the checker binds a declaration's static parameters together (`KindEnv.scala:40-51`); `OverloadSet.java:1501-1515` reads `Y extends X`, `X` earlier, as a lower bound on `X`, the dual of the paper's orientation, and stops on a later name, 'Bad Scoping of static parameters found during runti...

## Row 882, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: the natives' rewrite is switched by one static flag that the JVM's newest repository sets, so `fortress parse` and `fortress api`, which make none, …
- Claim at the base: the natives' rewrite is switched by one static flag that the JVM's newest repository sets, so `fortress parse` and `fortress api`, which make none, rewrite only after a compile in the same JVM: a misspelt helper string parses 'Ok' alone, and after a compile 'builtinPrimitive names no static helper'
- Reproducer: `ProjectFortress/src/com/sun/fortress/compiler/codegen/NeighbourCompilesJUTest.java`
- Notes now: fixed `29a40812a`; test method `testTheParseAfterACompile`; full text: history, R-882
- The notes gained: fixed `29a40812a`; test method `testTheParseAfterACompile`; full text: history, R-882; they lost: siblings: R-849, R-865. `BuiltinPrimitiveRewriter.setEnabled` (`ProjectFortress/src/com/sun/fortress/compiler/BuiltinPrimitiveRewriter.java:46-48`) is called by `Shell.specificRepository` for each repository (`ProjectFortress/src/com/sun/fortress/Shell.java:101-107`); `parse` and `api` parse with none (`Shell.java:561`, `:702`). `bin/fortress junit` of a `parse` and an `api` .test of `f(x: ZZ32...

## Row 883, rewritten (claim, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: design limit (parser).
- Claim: on the compiled path, a component whose text names a `nativeHelpers` helper is parsed whole three times for one compile, each time with its pre-parse, where a component without one is parsed whole once
- Claim at the base: on the compiled path, a component whose text names a `nativeHelpers` helper is parsed whole four times for one compile, each time with its pre-parse, where a component without one is parsed whole once
- Reproducer: none
- Notes now: For such a file `Parser.importCollector` parses the whole component, its `builtinPrimitive` bodies rewritten (`compiler/Parser.java:157-159`). `GraphRepository.readCUFor` calls it once for a source's content in a JVM and keeps the result, `macroParse` calls it again (`compiler/Parser.java:117`) and then parses the file (`compiler/Parser.java:132`). An instrumented copy of `Parser` printing each `parseCU`, `preParser` and `ImportCollector`, `fortress compile` of a new component with one binding: 3 full parses and 3 pre-parses; of one without: 1 full parse, 1 pre-parse and 2 import-only parses. A cost, not a wrong answer: no program observes it.
- The notes gained: (`compiler/Parser.java:157-159`). `GraphRepository.readCUFor` calls it once for a source's content in a JVM and keeps the result, `macroParse` calls it again (`compiler/Parser.java:117`) and then parses the file (`compiler/Parser.java:132`). An instrumented copy of `Parser` printing each `parseCU`, `preParser` and `ImportCollector`, `fortress compile` of a new component with one binding: 3 full parses and 3 pre-parses; of one without: 1 full parse, 1 pre-parse and 2; they lost: (`compiler/Parser.java:157-159`, at c124c6b65); `GraphRepository.readCUFor` calls it, twice in one compile (`repository/GraphRepository.java:1025`), and `macroParse` calls it again (`compiler/Parser.java:117`) and then parses the file (`compiler/Parser.java:132`). An instrumented copy of `Parser` printing each `parseCU` and `preParser` call, `fortress compile` of a new component with one bindin...

## Row 885, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (parser).
- Claim: on the compiled path, a binding over `NN32`, `NN64` or `Char` to a helper with two methods of one name and arity gets no transfer, and the checker refuses it: `bazN(n: NN32): JavaString` on `simpleOverload.baz`, 'ZZ32->JavaString is not applicable to an argument of type NN32.', walk prints 'baz -1'
- Reproducer: `ProjectFortress/compiler_tests/XXXNativeHelperOverloadedNN32Compiled.test`
- Notes now: siblings: R-849. The transfers are composed only where `BuiltinPrimitiveRewriter.soleMethod` finds one method (`ProjectFortress/src/com/sun/fortress/compiler/BuiltinPrimitiveRewriter.java:135-145`, `:196-206`); `simpleOverload.baz` takes a `String` or an `int`. Walk takes the overload whose Java types carry the declared types. The same declaration over `ZZ32` compiles (`NativeHelperBindingCompiled`). An open limit of the rewrite beside R-883, R-884 and R-886. No library binding names an overloaded helper.
- The notes gained: nothing; they lost: R-882,

## Row 893, noted (changed after the landing)

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, an object that extends a self-typed trait at a type it is not a subtype of loads, a static error by the specification; walk's load check reads that trait's `self` as `C[\X\] & X`, so a call that the trait's operator and a generic array operator both fit runs one of them
- Reproducer: `ProjectFortress/tests/XXXSelfTypeExtenderOtherTypeWalk.fss`
- Notes now: siblings: R-804. `object Bad extends { Arry[\Rr\], AddG[\Rr\] }` beside `MINUS[\T extends { Numb, AddG[\T\] }\](x: Arry[\T\], y: T)`: `Bad MINUS Rr` prints 'array minus number', where `AddG[\Rr\]`'s `MINUS` fits too and neither is more specific. Walk's exclusion test reads the self parameter so (`selfTypeParameter`, `OverloadedFunction.java:845-867` at c124c6b65), and walk applies no extender rule of P-146; the checker refuses `Bad`, 'whose self parameter is Rr, but Bad is not a subtype of Rr.'
- The notes gained: P-146;; they lost: P-146 (`Specification/appendices/changes.tex:4308-4309`);

## Row 917, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-BOUNDED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path, a program's one-parameter native binding over `Any`, called with a tuple-typed variable, stops with a `ClassCastException` when …
- Claim at the base: on the compiled path, a program's one-parameter native binding over `Any`, called with a tuple-typed variable, stops with a `ClassCastException` when the call stands inside a juxtaposition: `println("t: " tName(t1))` for `t1: (ZZ32, ZZ32)` and `tName(x: Any): String` on `stringOps.typeName`
- Reproducer: `ProjectFortress/compiler_tests/AnyNativesIntrinsicCompiled.test`
- Notes now: fixed `ff6e63686`; full text: history, R-917
- The notes gained: fixed `ff6e63686`; full text: history, R-917; they lost: Compiled scratch program `TupNameP.fss` at 551b02858: after 'REACHED', `a: Any = t1; s: String = tName(a)` printed 'tuple via Any: (ZZ32,ZZ32)', and `println("tuple direct: " tName(t1))` stopped: 'class com.sun.fortress.compiler.runtimeValues.FZZ32 cannot be cast to class fortress.CompilerBuiltin$String'. Tried: through an `Any` variable, which runs. Not tried: a function over `Any` that is not...

## Row 923, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: design limit (library).
- Claim: the library declares `=` on pairs and triples only, so a tuple of four or more elements compares by the fallback `a SEQV b`: under walk two such tuples whose strings are equal but built apart are not equal, `(s1, 1, 2, 3) = (s2, 1, 2, 3)` is `false` for `s1 = s2`
- Reproducer: `ProjectFortress/tests/StrictEquivalenceRuleWalk.fss`
- Notes now: `opr =[\A,B\]` and `opr =[\A,B,C\]` over tuples (`Library/FortressLibrary.fss:5232`, `:5288`); a longer tuple reaches `opr =[\T\](a:T, b:T) = a SEQV b` (`:96`), element by element (`interpreter/evaluator/values/FTupleLike.java:78`), and strings are reference objects (P-168). The test asserts the pair and the triple `true` and the 4-tuple `false`. Before strings were reference objects walk answered `true`. Workaround: compare the elements, or nest a pair or triple. Compiled: the prelude declares no tuple `=`. Two string literals of one text are one object (P-171), so `("ab", 1, 2, 3) = ("ab", 1, 2, 3)` is `true` (climb batch 29 rung S, a probe); the test builds its strings at run time.
- The notes gained: (`Library/FortressLibrary.fss:5232`, `:5288`); a longer tuple reaches `opr =[\T\](a:T, b:T); they lost: (`Library/FortressLibrary.fss:4775`, `:4831`); a longer tuple reaches `opr =(a:Any, b:Any)

## Row 936, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk's load check refuses two overloads on closed traits whose overlap declarations below both cover only through a further `comprises` clause: `f(x: P)` beside `f(x: Q)`, with `P comprises { X, Pv }`, `Q comprises { X, Qv }`, `X extends { P, Q } comprises { Xa, Xb }`, `f(x: Xa)` and `f(x: Xb)`
- Reproducer: `ProjectFortress/tests/XXXComprisesCoverNestedWalk.fss`
- Notes now: siblings: R-492, R-539. At `157323e51` walk refuses it at load, 'first parameters x:[Q] and x:[P] are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present', and loads it where `P` and `Q` list `Xa` and `Xb` themselves, or with `f(x: X)` declared: its cover cuts the overlap by the clauses of `P` and `Q` only. The compiled checker accepts the set, and the compiled run gives `f(Xa)`'s value for an `X` that holds an `Xa`, on the base's code and on rung K's. So too `f(a: S, b: Any)` and `f(a: Any, b: S)`, for `S comprises { P, Q }`, beside the four declarations over `P` and `Q`.
- The notes gained: So too `f(a: S, b: Any)` and `f(a: Any, b: S)`, for `S comprises { P, Q }`, beside the four declarations over `P` and `Q`.

## Row 1016, rewritten (claim, notes)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: design limit (walk).
- Claim: under walk a numeral or a number beside a value typed `Any`, `Number`, `AnyIntegral` or by a type parameter is converted by the value's run-time type, where the text converts nothing: `a SEQV 0` is `true` for an `a: Any` holding a zero `NN32`, and `same(a, 0)` runs `same(a: NN32, b: NN32)`
- Claim at the base: under walk a numeral beside a value whose static type is `Any` is converted by the value's run-time type: for `a: Any` holding a zero `NN32`, `a = 0` is `true` and `same(a, 0)` runs `same(a: NN32, b: NN32)`, where the text gives the numeral its default, so `false` and `same(a: Any, b: Any)`
- Reproducer: `ProjectFortress/tests/XXXNumeralBesideAnyWalk.fss`
- Notes now: siblings: R-19, R-973. Walk has no static types, so it reads the arguments' values (`Numerals.besideValues`, `OverloadedFunction.bestMatchForNumerals`). `=` on two of the library's numbers hides it: both paths compare them by value. What differs: the choice among a program's overloads; `a SEQV 7`; a numeral that rounds, `b = 0.1` for the `RR32` nearest 0.1 typed `Any`; and a program's own number type, `m = Wide(big(7))`, whose coercion walk applies. Each is `true` under walk, `false` compiled. The reproducer asserts the text's answers and passes compiled. The row ends once walk runs the checker; the curator accepts it until then. Workaround: give each operand its number type.
- The notes gained: types, so it reads the arguments' values (`Numerals.besideValues`, `OverloadedFunction.bestMatchForNumerals`). `=` on two of the library's numbers hides it: both paths compare them by value. What differs: the choice among a program's overloads; `a SEQV 7`; a numeral that rounds, `b = 0.1` for the `RR32` nearest 0.1 typed `Any`; and a program's own number type, `m = Wide(big(7))`, whose coercion walk applies. Each is `true` under walk, `false` compiled. The reproducer asserts the text's answers and passes compiled. The row ends once walk runs the checker; the curator accepts it until then. Workaround: give each operand its number type.; they lost: types (P-12), so its choice for a call with a numeral reads the arguments' values (`OverloadedFunction.belowByNumerals`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:2372` at 5466455249). The compiled checker gives the numeral its default: `same(a, 0)` prints `any` on the prelude (`compiler_tests/NumeralMostSpecificCompiled`), and against the one li...

## Row 1017, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: on both paths a numeral beside a declaration whose parameter is a type parameter without a bound does not go to a more specific one that its own …
- Claim at the base: on both paths a numeral beside a declaration whose parameter is a type parameter without a bound does not go to a more specific one that its own coercion reaches: `g(5)` for `g[\T\](x: T)` beside `g(x: NN32)` runs the generic declaration at `ZZ32`, where beside `k(x: Any)` it runs `k(x: NN32)`
- Reproducer: `ProjectFortress/tests/NumeralMostSpecificWalk.fss`
- Notes now: fixed `82a6177fb`; full text: history, R-1017
- The notes gained: fixed `82a6177fb`; full text: history, R-1017; they lost: siblings: R-973. Both paths seek a declaration below the fitting one only where that one has the numeral at a parameter not of its default type, and read the instance's type, `ZZ32`, not the declared `T` (`open`, `Functionals.scala:827-831`; `OverloadedFunction.belowByNumerals`, `:2378-2385`, at 5e436b5b19). Walk and the compiled run on the prelude print `generic`. Under walk `va(5)` for `va(xs...

## Row 1033, noted

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: the fortress operations `upgrade` and `upgradeAll` of the components chapter exist on neither path: they are no commands of `bin/fortress`, and the api `Upgradable` is in no library
- Reproducer: none
- Notes now: siblings: R-320. `Shell.java:405-489` names neither command; `bin/fortress upgrade Gary` prints the usage message ('Usage:', then ' parse [-out file] ...'). `Upgradable` and `Fortress.Components` are in no library. The preface lists 'components linking' as not yet supported (`Specification-1.0-frozen/fortress/preamble.tex:95`). Detail: `explorations/reviews/fortresses-intent-2026-11-16.md`. The scripts of January 2012 hold a prototype, `bin/comp/fupgrade`, which runs with `explorations/reviews/repository-harvest-2026-12-23/evidence/component-system.patch` (that study's 3.6).
- The notes gained: The scripts of January 2012 hold a prototype, `bin/comp/fupgrade`, which runs with `explorations/reviews/repository-harvest-2026-12-23/evidence/component-system.patch` (that study's 3.6).

## Row 1067, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a compiled `typecase` clause's name bound at a trait above its selector's object type fails the JVM's verification at a method call on it: `typecase a …
- Claim at the base: a compiled `typecase` clause's name bound at a trait above its selector's object type fails the JVM's verification at a method call on it: `typecase a of x: Shape => x.nm()` for `a: Sq`, `object Sq extends Shape`, alone and in a tuple pattern
- Reproducer: `ProjectFortress/compiler_tests/TypecaseClauseNameAboveSelector.test`
- Notes now: fixed `211f87a30`; full text: history, R-1067
- The notes gained: fixed `211f87a30`; full text: history, R-1067; they lost: siblings: R-351, R-964. The checker types the name as the meet of the selector's type and the guard, `Sq`, and the call is emitted on `Sq`'s class, but `bindAndGenerateClauseBody` and `bindElementsAndGenerateClauseBody` store the name at the guarding type (`compiler/codegen/CodeGen.java:2676-2684`, `:2696-2721` at 5657631793): 'Type 'Shape' (current frame, stack[0]) is not assignable to 'Sq''....

## Row 1070, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a compiled `typecase` with `self` in one arm and a value of the listed type in the other, at a type that the `comprises` clause of self's trait lists, …
- Claim at the base: a compiled `typecase` with `self` in one arm and a value of the listed type in the other, at a type that the `comprises` clause of self's trait lists, fails the JVM's verification at class load: `typecase x of s: String => self else => R(0, 0) end` at `R` in `trait Q comprises { R }`
- Reproducer: `ProjectFortress/compiler_tests/ComprisesValueAtTypecaseArmRun.test`
- Notes now: fixed `211f87a30`; full text: history, R-1070
- The notes gained: fixed `211f87a30`; full text: history, R-1070; they lost: siblings: R-1051. 'VerifyError: Bad return type … Q$DefaultTraitMethods.chosen … @37: areturn'. The arms leave the trait's interface and R's class, which the verifier merges to `Object`. The typecase's type is the union of its arms' types, and `CodeGen.castToTypeBelow` (`compiler/codegen/CodeGen.java`) casts a union only where each element is self's type; `forTypecase` casts no arm, where `forI...

## Row 1079, rewritten (reproducer)

- Section: 15. Performance and program shape. Status: NEGATIVE-BOUNDED. Class: design limit (library).
- Claim: compiled, `array1[\RR64,n\]` makes the `Array1` classes of all eight number types at each new size `n`, since its `typecase` tests one arm after another, `RR64` last, and each test loads its arm's classes: 269 classes made for the arrays page's `Dot`, 153 for `Arr`
- Reproducer: explorations/coordinator/evidence/arrays-primer-2026-11-17.md

## Row 1080, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a tuple expression written as the argument of a function whose one parameter has type `Any` stops the code generator: `f((k, k))` …
- Claim at the base: on the compiled path a tuple expression written as the argument of a function whose one parameter has type `Any` stops the code generator: `f((k, k))` for `f(x: Any)` ends 'Error trying to close method scope'
- Reproducer: `ProjectFortress/compiler_tests/TupleArgumentAtAnyCompiled.test`
- Notes now: fixed `ff6e63686`; full text: history, R-1080
- The notes gained: fixed `ff6e63686`; full text: history, R-1080; they lost: siblings: R-819, R-805. The same on the base's code (c799851472) and on rung N's tree. The tuple bound first, `p: Any = (k, k)` and then `f(p)`, compiles and runs. Walk runs the call. Not traced.

## Row 1131, noted

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: on the compiled path a numeral at a type of another component, whose numeral coercion converts one of its four numbers into a bounded number type that the number does not fit, is not refused statically: class initialization raises `IntegerOverflow`, or at `RR64` binds an infinity
- Reproducer: XXXNumeralCoercionNumberRangeImported
- Notes now: The checker's refusal (`NumeralConversion.numberRefusals`, `scala_src/typechecker/CoercionOracle.scala`, at 786aeae138) reads the lifted numeral coercions of the component it checks only; another component's checked body reaches the code generator alone, as facts that the component publishes, made where the store has none (`GraphRepository.facts`), so a refusal there needs no order of the compiles. The compiled method raises in `FZZ.numberAsZZ32`; `FZZ.numberAsRR64` rounds to `Infinity` with no error (`XXXNumeralCoercionNumberInfinityImported`). In the numeral's own component the checker refuses: `XXXNumeralCoercionNumberRangeCompiled`. Walk refuses on both.
- The notes gained: reaches the code generator alone, as facts that the component publishes, made where the store has none (`GraphRepository.facts`), so a refusal there needs no; they lost: is in its analyzed cache only where that component was analyzed first and is on the source path, as `NumeralCoercionFold.components` reads it, so a refusal there would hang on the

## Row 1166, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a pair-valued call as the argument of a function whose one parameter has type `Any` passes the pair as two JVM arguments: the …
- Claim at the base: on the compiled path a pair-valued call as the argument of a function whose one parameter has type `Any` passes the pair as two JVM arguments: the callee gets the second element, the first stays on the stack: `show(pairOf(k))` answers for a `ZZ32`; in a `try` with a `catch`, verification fails
- Reproducer: `ProjectFortress/compiler_tests/PairCallAtAnyCompiled.test`
- Notes now: fixed `ff6e63686`; also `OneLibraryPrintPairArgument.test` and `OneLibraryTryIgnorePair.test` in `one_library_tests/`; full text: history, R-1166
- The notes gained: fixed `ff6e63686`; also `OneLibraryPrintPairArgument.test` and `OneLibraryTryIgnorePair.test` in `one_library_tests/`; full text: history, R-1166; they lost: siblings: R-1080, R-917, R-322, R-526, R-891. `ignore(f())` for `f: () -> (ZZ32, ZZ32)` compiles to both elements, then `invokestatic FortressLibrary.ignore:(Lfortress/AnyType$Any;)`, one parameter; the first element left at the `try`'s join gives 'Inconsistent stackmap frames at branch target 60' (`one_library_tests/XXXOneLibraryTryIgnorePair.test`) (javap at dc5a8bd2c). Walk passes the pair....

## Row 1212, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: two generic declarations of one name whose type parameters share a name and have different bounds stop code generation on a duplicate jar entry for the arms' arrow class: `name[\T extends Shape\](x: T)` beside `name[\T extends Round\](x: T)`
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericBoundsSharedNameCompiled.test`
- Notes now: siblings: R-537. 'java.util.zip.ZipException: duplicate entry: ...$name⟦⟧✉$\=✚Arrow⟦T,...String⟧'. The arms' classes are named by the name, an empty static-parameter part and the generic arrow, which names `T` and not its bound, at the definition (`compiler/codegen/CodeGen.java`, `nonCollidingClosureName`) and at the arm (`compiler/OverloadSet.java`, `generateCall`). With the second parameter renamed `U` the program compiles and runs (`compiler_tests/OverloadTwoGenericBare`). The checker accepts the set, also with the bounds as `where` conditions (`compiler_tests/WhereBoundOverloadCompiled`).
- The notes gained: program compiles and runs (`compiler_tests/OverloadTwoGenericBare`).; they lost: compile passes and the run dies as R-537's does, so this row's fix alone runs neither call.

## Row 1223, noted

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: the fortress operations `extract` and `install` of the components chapter exist on neither path: they are no commands of `bin/fortress`, and the api `Installable` is in no library
- Reproducer: none
- Notes now: siblings: R-320, R-1033. `Shell.java:405-489` names neither command; `bin/fortress extract Gary` prints the usage message ('Usage:', then ' parse [-out file] ...'). `Installable` and `Fortress.Components` are in no library. Detail: `explorations/reviews/fortresses-intent-2026-11-16.md`. The scripts of January 2012 hold a prototype of `extract`, `bin/comp/fextract`, which runs with `explorations/reviews/repository-harvest-2026-12-23/evidence/component-system.patch` (that study's 3.6); of `install`, none.
- The notes gained: The scripts of January 2012 hold a prototype of `extract`, `bin/comp/fextract`, which runs with `explorations/reviews/repository-harvest-2026-12-23/evidence/component-system.patch` (that study's 3.6); of `install`, none.

## Row 1224, noted

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: the advanced fortress operations `hide` and `constrain` of the components chapter exist on neither path: they are no commands of `bin/fortress`
- Reproducer: none
- Notes now: siblings: R-320, R-1033. `Shell.java:405-489` names neither command. `Fortress.Components` is in no library. Detail: `explorations/reviews/fortresses-intent-2026-11-16.md`. The scripts of January 2012 hold a prototype of `constrain`, `bin/comp/fconstrain`, which runs with `explorations/reviews/repository-harvest-2026-12-23/evidence/component-system.patch` (that study's 3.6); `bin/comp/fhide` is empty.
- The notes gained: The scripts of January 2012 hold a prototype of `constrain`, `bin/comp/fconstrain`, which runs with `explorations/reviews/repository-harvest-2026-12-23/evidence/component-system.patch` (that study's 3.6); `bin/comp/fhide` is empty.

## Row 1225, rewritten (claim, notes)

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: no class builds a compound component of the components chapter on either path: `fortress link` takes one component, makes other code of it with component names in the place of api names, and keeps a list of its parts (`linker/Linker.java:98-145`); it makes no new named component
- Claim at the base: no class builds a compound component of the components chapter on either path: `fortress link` takes one component and rewrites api names to component names in its jar (`linker/Linker.java:213-269`); it makes no new named component
- Reproducer: none
- Notes now: siblings: R-320, R-1033. The preface lists 'components linking' as not yet supported (`Specification-1.0-frozen/fortress/preamble.tex:95`). `Fortress.Components` is in no library. Detail: `explorations/reviews/fortresses-intent-2026-11-16.md`. The team's scripts of January 2012 build one, `bin/comp/flink`: with the three small changes of `explorations/reviews/repository-harvest-2026-12-23/evidence/component-system.patch` they run (`component-system.txt` beside it). A compound component that `fortress compile` reads becomes an empty class (R-1683). That study's 3.5 and 3.6.
- The notes gained: The team's scripts of January 2012 build one, `bin/comp/flink`: with the three small changes of `explorations/reviews/repository-harvest-2026-12-23/evidence/component-system.patch` they run (`component-system.txt` beside it). A compound component that `fortress compile` reads becomes an empty class (R-1683). That study's 3.5 and 3.6.

## Row 1227, noted

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `fortress api` departs from the Working Draft's text on generated apis: it declares what another exported api declares, as `run`
- Reproducer: none
- Notes now: siblings: R-320, R-1034, R-1605. `fortress api Blargh.fss`, for a component that exports `Executable`, prints 'run(): ()'. The Working Draft: the generated api holds what is "not declared in other APIs exported by C". The revised chapter 2 states the tree's behaviour (Appendix I, `revival-environment`). Run at `3b907f8559`. The compiled export check refuses the component with the written api: 'Multiple declarations: {(ApiRun.run,Executable.run)}' (R-1605). `nodes_util/ApiMaker.java`, `forComponent`, reads no exported api. Workaround: take `run` out of the written api.
- The notes gained: R-1034, R-1605. `fortress api Blargh.fss`, for a component that exports `Executable`, prints 'run(): ()'. The Working Draft: the generated api holds what is "not declared in other APIs exported by C". The revised chapter 2 states the tree's behaviour (Appendix I, `revival-environment`). Run at `3b907f8559`. The compiled export check refuses the component with the written api: 'Multiple declarations: {(ApiRun.run,Executable.run)}' (R-1605). `nodes_util/ApiMaker.java`, `forComponent`, reads no exported api. Workaround: take `run` out of the written api.; they lost: R-1034. `fortress api Blargh.fss`, for a component that exports `Executable`, prints 'run(): ()'. The Working Draft: the generated api holds what is "not declared in other APIs exported by C". The revised chapter 2 states the tree's behaviour (Appendix I, `revival-environment`). Run at `3b907f8559`.

## Row 1230, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator refuses an override of or by a method with static parameters of its own, as `override f[\U\](x: U)` over `f(x: ZZ32)`, which walk runs
- Reproducer: `ProjectFortress/compiler_tests/XXXOverrideGenericMethodCompiled.test`
- Notes now: siblings: R-650. `checkOverrideCompilable` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1204-1213` at c5c2bd6d7a) stops: 'Can't compile an override of or by a method with static parameters of its own yet.' A generic method compiles to a closure finder that a bridge does not reach. Walk runs it (`tests/disp1.fss`). So `tests/OverrideKeepsOtherOverloadsWalk.fss`, valid, stops compiled at its `k`.
- The notes gained: So `tests/OverrideKeepsOtherOverloadsWalk.fss`, valid, stops compiled at its `k`.

## Row 1238, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: walk and the compiled path refuse a function's or a method's type `where`-clause variable at name binding, 'E is undefined.', though the specification lets a functional declaration bind a static variable in its `where` clause
- Reproducer: none
- Notes now: The text: "All static variables in a trait, object, or functional declaration must occur either as a static parameter or as a where-clause variable." Probes `SkTypeVar749` and `SkTypeVarMethod`, gone, measured on the rung's base and head (`explorations/compile-ladder/rung-checker-where-checks/SKEPTIC.md`). The curator's decision builds only the `where` forms that the team wrote, and the team wrote a type `where`-clause variable only on `comprises` clauses (`Library/SkipList.fss:103-106`), so the case was left unbuilt. Workaround: make the variable a static parameter. An object does the same on both paths at 7f970db527: `object W[\U\](u: U) where [\A\]{U extends {X[\A\]}}`, 'A is undefined.'
- The notes gained: An object does the same on both paths at 7f970db527: `object W[\U\](u: U) where [\A\]{U extends {X[\A\]}}`, 'A is undefined.'

## Row 1241, closed as FIXED (changed after the landing)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (specification).
- Claim: Appendix I still says that the compiled checker's verdict on a trait between two closed traits that provides both declarations of a functional method …
- Claim at the base: Appendix I still says that the compiled checker's verdict on a trait between two closed traits that provides both declarations of a functional method can depend on the components it compiled before, a departure whose row is fixed
- Reproducer: none
- Notes now: fixed `e790ac08d`; the sentence is cut from Appendix I, with every other report of a defect; no program can show a sentence of the text; full text: history, R-1241
- The notes gained: fixed `e790ac08d`; the sentence is cut from Appendix I, with every other report of a defect; no program can show a sentence of the text; full text: history, R-1241; they lost: The sentence is `Specification/appendices/changes.tex:3785-3787`, "(row~547)", at eb486e094. R-547 is fixed (`ec01be9f5`): the test, R-547's program, run through `junit.sh` with `ONE_JVM=1` at eb486e094, is refused 'Invalid overloading of choose in trait M' alone and after `CoverageReturnGood.test` in the same JVM. The repair is text: cut the sentence, keeping the subsection's two departures th...

## Row 1242, noted

- Section: 14. Contracts, tests and tools. Status: CONTESTED. Class: implementation gap (tools).
- Claim: the library order's five `fortress compile` commands can each report exit 0 and leave the bytecode cache with no jar, though the analysis caches fill, so a compiled run that follows finds no library
- Reproducer: none
- Notes now: siblings: R-757. Seen once, on 2026-09-15, over folders emptied by hand; the cause was never found (`explorations/perf-probes/boxing/REPORT.md`, section 1; `libcompile.out`). It cannot pass in silence any more, read in the code: a compile hashes its jar and moves it into the store, so with no jar it stops with an error (`GraphRepository.keep`, `ComponentCode.keep`), and a compile that finds the component in the store reads its jar first (`ComponentCode.has`). Close it if no run shows it again. Workaround: check the five jars before a compiled run.
- The notes gained: 2026-09-15, over folders emptied by hand; the cause was never found (`explorations/perf-probes/boxing/REPORT.md`, section 1; `libcompile.out`). It cannot pass in silence any more, read in the code: a compile hashes its jar and moves it into the store, so with no jar it stops with an error (`GraphRepository.keep`, `ComponentCode.keep`), and a compile that finds the component in the store reads its jar first (`ComponentCode.has`). Close it if no run shows it again. Workaround: check the five jars before a compiled run.; they lost: 2026-09-15; no later run of it is recorded; the cause is not known. After `rm -rf default_repository/caches/*_cache default_repository/caches/logs`, the five compiles of `AnyType`, `CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra` and `CompilerSystem` reported `exit=0`, and `bytecode_cache/` stayed empty (`explorations/perf-probes/boxing/REPORT.md`, section 1; `libcompile.out`). R-757 may...

## Row 1250, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the native-wrapper generator's refusal of a Java method with an unmapped type names the type and not the method: 'No Fortress type (yet) for foreign Java type descriptor ...'
- Reproducer: none
- Notes now: siblings: R-368, the refusal of the whole import. `toImplFFFF` is given the method's name and throws with the type's descriptor alone (`ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java:295-302`, at e0b8983db). Its fix, naming the method from `inputClassName` and `method_name` there, passed an `XXX` compile test of a helper whose class has a public method over the class itself, run alone; it was reverted, since no such test could be gated then (climb batch 38b rung M). Since R-1299's repair it can, so the fix and its test can land.
- The notes gained: it was reverted, since no such test could be gated then (climb batch 38b rung M). Since R-1299's repair it can, so the fix and its test can land.; they lost: no such test can be gated (R-1299), so the fix was reverted (climb batch 38b rung M).

## Row 1277, rewritten (claim, reproducer, notes)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker counts no declaration whose parameter at a numeral has a trait type that the numeral's default extends, as `AnyIntegral`, so a call that another reaches by coercion is 'Ambiguous coercion': `w LSHIFT 3` for `w: NN64`, between `(NN64, ZZ64)` and `(ZZ, ZZ32)`; walk runs it
- Claim at the base: the compiled checker counts no declaration whose parameter at a numeral has a trait type that the numeral's default extends, as `AnyIntegral`, so a call that another reaches by coercion is 'Ambiguous coercion': `widen(1) LSHIFT 40` between `(ZZ64, ZZ64)` and `(ZZ, ZZ32)`
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryShiftNN64ByNumeral.test`
- Notes now: siblings: R-579. `NN64` declares `opr LSHIFT(self,b:AnyIntegral):NN64` (`Library/FortressLibrary.fss`), which `3` takes at its default `ZZ32`; by the curator's rule its own coercion can reach the more specific `LSHIFT(self,b:ZZ64)`. So `RSHIFT` (`tests/ShiftNN64ByNumeralWalk.fss`, valid). A numeral that a value gives its type is not met: `n LSHIFT 3` for `n: ZZ64` compiles, since `ZZ64` takes a count at itself (`one_library_tests/OneLibraryFixedWidthOverflowRungB.test`). A program's own `k(a:W,b:ZZ64)`, `k(a:W,b:AnyIntegral)` beside `k(a:V,b:ZZ32)`, `V` with `coerce(w:W)`: `k(W, 40)` is refused so; walk runs `k(W, ZZ64)`. Workaround: `three: ZZ64 = 3`, then `w LSHIFT three`.
- The notes gained: `NN64` declares `opr LSHIFT(self,b:AnyIntegral):NN64` (`Library/FortressLibrary.fss`), which `3` takes at its default `ZZ32`; by the curator's rule its own coercion can reach the more specific `LSHIFT(self,b:ZZ64)`. So `RSHIFT` (`tests/ShiftNN64ByNumeralWalk.fss`, valid). A numeral that a value gives its type is not met: `n LSHIFT 3` for `n: ZZ64` compiles, since `ZZ64` takes a count at itself (`one_library_tests/OneLibraryFixedWidthOverflowRungB.test`). A program's own `k(a:W,b:ZZ64)`, `k(a:W,b:AnyIntegral)` beside `k(a:V,b:ZZ32)`, `V` with `coerce(w:W)`: `k(W, 40)` is refused so; walk runs `k(W, ZZ64)`. Workaround: `three: ZZ64 = 3`, then `w LSHIFT three`.; they lost: `ZZ64` declares `opr LSHIFT(self,b:AnyIntegral):ZZ64` (`Library/FortressLibrary.fsi:705`), which `40` takes at its default `ZZ32`; by the curator's rule its own coercion can reach the more specific `LSHIFT(self,b:ZZ64)`. A program's own `k(a:W,b:ZZ64)`, `k(a:W,b:AnyIntegral)` beside `k(a:V,b:ZZ32)`, `V` with `coerce(w:W)`: under the one library at 9262c7c41, 'Ambiguous coercion ...: (W, ZZ64)->...

## Row 1293, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (tests).
- Claim: seventeen programs of `ProjectFortress/tests/` read `asString` on a `typecase`'s variable of type `Any` in its `else` clause, `else => v.asString`, …
- Claim at the base: seventeen programs of `ProjectFortress/tests/` read `asString` on a `typecase`'s variable of type `Any` in its `else` clause, `else => v.asString`, which the compiled checker refuses against the one library, 'Any has no getter called asString'; walk runs them
- Reproducer: `ProjectFortress/tests/IntegerMaxNumMinNum.fss`
- Notes now: fixed `61ab61cfa`; full text: history, R-1293
- The notes gained: fixed `61ab61cfa`; full text: history, R-1293; they lost: siblings: 1128. The `else` clause has no guarding type, so the variable keeps its type there; `Any` declares no member (`ProjectFortress/LibraryBuiltin/AnyType.fsi:14`) and `Object` the getter (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:32-34`). The programs, each `tests/X.fss`: InferCoercionRungK, InferExpectedTypeCall, InferVarargs, IntSemanticsRungI, IntegerConversionsWalk, IntegerM...

## Row 1294, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker types a variable that a `typecase` without a binding narrows, in a clause not below its type, at its own type, not at their intersection: for `s: Shape`, `Marked => s.mark()`, 'No such method Shape.mark.', and for `x: X` of a type parameter, `ZZ32 => x + 1`; walk runs both
- Reproducer: `ProjectFortress/compiler_tests/XXXTypecaseNarrowsToIntersection.test`
- Notes now: siblings: 1128, 1072, 1067, 559. `checkClause` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala`, at 4b6d14689) rebinds the variable only where the clause's type is strictly below its own. Rebound at an intersection (cee49adc0), programs the base runs fail: a bound's method on a type parameter's value or a local bound to `self`, 'No such method AND(Marked,X).name.' (R-1072); the value returned at a type parameter instantiated at an object, a VerifyError (repaired, R-1067); passed to a generic, 'Unable to read serialized data for Intersection' (R-559). Workaround: name the binder, `m: Marked => s.name() \|\| m.mark()`.
- The notes gained: (repaired, R-1067);; they lost: (R-1067);

## Row 1299, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a compile whose Java import is refused leaves the refusal in its JVM: a later link in the same JVM, of a program that imports no …
- Claim at the base: on the compiled path a compile whose Java import is refused leaves the refusal in its JVM: a later link in the same JVM, of a program that imports no Java, fails with the same errors, so a gated test of such a refusal fails every compiled test after it in its track
- Reproducer: `ProjectFortress/src/com/sun/fortress/compiler/codegen/NeighbourCompilesJUTest.java`
- Notes now: fixed `29a40812a`; test method `testARefusedJavaImport`; full text: history, R-1299
- The notes gained: fixed `29a40812a`; test method `testARefusedJavaImport`; full text: history, R-1299; they lost: siblings: R-368, R-1250, R-882. At 9529a3f89, `fortress junit` of an `XXX` compile test binding a helper whose class has a public method over itself, then `PlainAfter.test`, in one JVM: the link fails, 'No Fortress type (yet) for foreign Java type descriptor ...'; alone, all pass. In `ant testQuick` at 235f21f48, 217 tests failed after one. Probe X measured it at b8fccfd90d, `FORTRESS_LIBRARY=o...

## Row 1307, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a compiled call never runs another component's more specific functional method: `choose(s)` at `s: S = Vo`, with an api's `choose(s: S)` and another …
- Claim at the base: a compiled call never runs another component's more specific functional method: `choose(s)` at `s: S = Vo`, with an api's `choose(s: S)` and another api's trait `V extends S` that declares `choose(self)`, runs `choose(s: S)`
- Reproducer: `ProjectFortress/compiler_tests/CrossComponentDispatchMethod.test`
- Notes now: fixed `75f4ac8e2`; full text: history, R-1307
- The notes gained: fixed `75f4ac8e2`; full text: history, R-1307; they lost: siblings: 1141, 894. The call's set adds no functional method (`scala_src/useful/STypesUtil.scala:1248` at b3d243863a), and a caller's overload method has no arm for one. With the trait and both declarations in one component, the compiled call runs the method. Walk prints 'method at V'. It reaches the one library: compiled, `=/=` and a call of `=` at `Any` run `SEQV` where the left operand is a...

## Row 1422, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, an overloaded function returned at a declared arrow type dies where its result is called, 'IncompatibleClassChangeError': `getH(): ZZ32 -> ZZ32 = hh` for `hh(x: ZZ32)` beside `hh(x: Any)`, then `getH()(z)` (walk prints 1)
- Reproducer: `ProjectFortress/compiler_tests/XXXOverloadedFnValueReturned.test`
- Notes now: siblings: R-448. Where no call's parameter receives the name, its closure is the overloaded function at the arrow joined over its declarations, here `Any -> ZZ32` (`CodeGen.forFnRef`, `OverloadSet.getArrow`), and only a call through a local variable that holds it casts it (`compiler/codegen/CodeGen.java:9992-9998` at 5627679dd2); a return passes it on uncast: 'Class ...$\=hh{...}...Arrow⟦AnyType%Any,FZZ32⟧ does not implement the requested interface ...Arrow⟦FZZ32,FZZ32⟧'. On 206b7614a0 the compile crashed in `OverloadSet.join`. Workaround: return a function expression, `fn (x: ZZ32): ZZ32 => hh(x)`. R-1719 has the same at any value of a strict subtype.
- The notes gained: R-1719 has the same at any value of a strict subtype.

## Row 1430, rewritten (claim, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `AnyList`'s `\|\|` of two lists of different element types dies at run time, 'NoClassDefFoundError: E#22$RTTIc': `a \|\| <\|[\String\] "x"\|>` for `a = <\|[\ZZ32\] 1, 2\|>`; walk answers a list of the three elements
- Claim at the base: compiled against the one library, `AnyList`'s `\|\|` of two lists of different element types dies at run time, 'NoClassDefFoundError: E#160$RTTIc': `a \|\| <\|[\String\] "x"\|>` for `a = <\|[\ZZ32\] 1, 2\|>`; walk answers a list of the three elements
- Reproducer: `ProjectFortress/tests/AnyListElementTypeWalk.fss`
- Notes now: siblings: R-867, R-1274. Step 7 of climb batch 40's gate, one library, at `:11`: the program compiles, and its run dies in the static initializer of the arrow class of the instance of `app` that `AnyList`'s `opr \|\|(self, f:AnyList): AnyList = app(self,f)` calls (`Library/List.fss:88`, `app` at `:91`), whose name holds the `where`-clause variables `E#22` and `E#23` of `AnyList comprises { List[\E\] } where [\E\]` (`:86-87`) and their union; no RTTI class of such a variable exists. Not traced further. Workaround: concatenate two lists of one element type, by `List`'s own `\|\|` (`:121`). The same at 5fbd97a3cc, which makes a static argument's string at load, and at a753eff0a0.
- The notes gained: `E#22` and `E#23` of `AnyList comprises { List[\E\] } where [\E\]` (`:86-87`) and their union; no RTTI class of such a variable exists. Not traced further. Workaround: concatenate two lists of one element type, by `List`'s own `\|\|` (`:121`). The same at 5fbd97a3cc, which makes a static argument's string at load, and at a753eff0a0.; they lost: `E#160` and `E#161` of `AnyList comprises { List[\E\] } where [\E\]` (`:86-87`) and their union; no RTTI class of such a variable exists. Not traced further. Workaround: concatenate two lists of one element type, by `List`'s own `\|\|` (`:121`). Unchanged by 5fbd97a3cc, which makes a static argument's string at load: E#160$RTTIc again.

## Row 1437, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a generic declaration whose type parameter types two arguments, or a pair's two elements, is not applicable at dispatch to values of two run-time types: `both(n, s)` for `both[\T extends Object\](a: T, b: T)` beside `both(a: Any, b: Any)` runs the plain one, walk the generic
- Reproducer: `ProjectFortress/compiler_tests/XXXDispatchGenericArgumentsOfTwoTypes.test`
- Notes now: siblings: R-589, R-538, R-1353. `n: Any = 1`, `s: Any = "s"`; also `pairOf[\T extends Object\](p: (T, T))` at `(1, "s")`. The dispatch method's run-time inference (`compiler/OverloadSet.java`, `generateCall`) takes a type parameter's first invariant place, a whole parameter type or a tuple's element, and requires each other place's run-time type equal to it, where the text applies any instance whose static arguments satisfy their bounds, here `T = Object`. On the base 0f595ad34f and at c11a33b179. Linked by `DispatchGenericArgumentsOfTwoTypesLink.test`. Walk's sibling is R-589. So `(n, x) = (x, n)` typed `Any`, for a `ZZ64` and an `RR64` 7, is `false` compiled.
- The notes gained: So `(n, x) = (x, n)` typed `Any`, for a `ZZ64` and an `RR64` 7, is `false` compiled.

## Row 1444, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker meets a `ZZ32` value and a float numeral at `RR64` in an array literal or a join, but at one type parameter at their union, the …
- Claim at the base: the compiled checker meets a `ZZ32` value and a float numeral at `RR64` in an array literal or a join, but at one type parameter at their union, the value unconverted: `[k 2.5]` is an `RR64[2]`, `firstA(k, 2.5)` for `firstA[\T\](x: T, y: T): T` an `OR(ZZ32,RR64)`
- Reproducer: `ProjectFortress/tests/NumeralMeetingRuleWalk.fss`
- Notes now: fixed `82a6177fb`; full text: history, R-1444
- The notes gained: fixed `82a6177fb`; full text: history, R-1444; they lost: siblings: 1373, 1413, 1415. The candidates tie, `QQ` and `RR64` for `k` and 2.5: `numeralMeeting` (`impls/Functionals.scala`) reads it at its default there, but the promotion in `checkApplicableWithCoercion` reads numerals only where numerals alone fix the parameter, so the union stands. The same with 3000000000 at `OR(ZZ32,ZZ64)`, and at the 8- and 16-bit types. Cured by patch 3 of `exploratio...

## Row 1449, rewritten (claim, notes)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker refuses a negated numeral with a radix point that rounds to an infinity at `RR64` by a mismatch of types, with no word of the infinity: `w: RR64 = -1.5 TIMES 10^400` gives 'Right-hand side has type QQ, but declared type is RR64.'
- Claim at the base: against the one library the compiled checker accepts a numeral with a radix point, written or folded, that rounds to an infinity at `RR64` where it is an operand of `RR64`'s `+` or prefix `-`: `(1.5 TIMES 10^400) + d` for `d: RR64`, and `w: RR64 = -1.5 TIMES 10^400`, but refuses one at a receiver
- Reproducer: none
- Notes now: siblings: R-1376, R-980, R-1375. `FORTRESS_LIBRARY=one bin/fortress typecheck ProjectFortress/tests/NumeralFoldedInfinityNegatedWalk.fss` prints it. The other operands say so: `(1.5 TIMES 10^400) + d` for `d: RR64` and a written one (`NumeralFoldedInfinityAtOperandWalk.fss`, `NumeralPointInfinityAtOperandWalk.fss`) give 'Could not check call to operator +', then 'The numeral ... rounds to infinity in RR32.' and the same for `RR64`. Walk refuses all, 'rounds to an infinity at RR64'. The fold writes the negative constant as prefix minus on the numeral (`IntegerLiteralFoldingVisitor.written`); the mismatch is not traced.
- The notes gained: typecheck ProjectFortress/tests/NumeralFoldedInfinityNegatedWalk.fss` prints it. The other operands say so: `(1.5 TIMES 10^400) + d` for `d: RR64` and a written one (`NumeralFoldedInfinityAtOperandWalk.fss`, `NumeralPointInfinityAtOperandWalk.fss`) give 'Could not check call to operator +', then 'The numeral ... rounds to infinity in RR32.' and the same for `RR64`. Walk refuses all, 'rounds to an infinity at RR64'. The fold writes the negative constant as prefix minus on the numeral (`IntegerLiteralFoldingVisitor.written`); the mismatch is not traced.; they lost: typecheck` exits 0 on `ProjectFortress/tests/NumeralFoldedInfinityAtOperandWalk.fss`, `NumeralFoldedInfinityNegatedWalk.fss` and `NumeralPointInfinityAtOperandWalk.fss`, and on `NumeralFoldedInfinityAtReceiverWalk.fss` reports 'The numeral (150…0.0) rounds to infinity in RR64.', at 64cdc68266; walk refuses all four. The fold writes the negative constant as prefix minus on the numeral (`IntegerL...

## Row 1456, noted

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker refuses `1.0 / 3000000000.0`, which the fold writes as `1.0 / 3000000000`, 'Ambiguous coercion in call to operator /' between `(QQ, QQ)->QQ` and `(RR32, RR32)->RR32`, at `assert`'s parameter of type `Any`; the base refuses it too
- Reproducer: `ProjectFortress/tests/XXXFoldedQuotientWideDenominatorWalk.fss`
- Notes now: siblings: R-1451, R-1374, R-1452. The fold's radix-point form `p.0 / d` (`compiler/desugarer/IntegerLiteralFoldingVisitor.java:247-248`): `decideByNumerals` (`scala_src/typechecker/DeclarationChoice.scala`) reads `1.0` at `RR64` and `3000000000` at `ZZ64`, which no `/` takes. `FORTRESS_LIBRARY=one bin/fortress compile` of the file, on the base `0f595ad34f` and at `235febbc74` alike: 'Ambiguous coercion in call to operator /' at `:9:15-16` and `:10:29-30`. Its first case, `1/(0/1)` (`tests/RationalTest.fss:34`), fixed by `235febbc74`: the fold's constant `0 / 1` (`:232-233`, read back `:178-185`), placed at `RR32` by `placedAt`, went unread by it.
- The notes gained: `decideByNumerals` (`scala_src/typechecker/DeclarationChoice.scala`) reads `1.0` at `RR64` and `3000000000` at `ZZ64`, which no `/` takes. `FORTRESS_LIBRARY=one bin/fortress compile` of the file, on the base `0f595ad34f` and at `235febbc74` alike: 'Ambiguous coercion in call to operator /' at `:9:15-16` and `:10:29-30`. Its first case, `1/(0/1)` (`tests/RationalTest.fss:34`), fixed by `235febbc74`: the fold's constant `0 / 1` (`:232-233`, read back `:178-185`), placed at `RR32` by `placedAt`, went unread by it.; they lost: `numeralTie` (`scala_src/typechecker/impls/Functionals.scala`) reads `1.0` at `RR64` and `3000000000` at `ZZ64`, which no `/` takes. `FORTRESS_LIBRARY=one bin/fortress compile` of the file, on the base `0f595ad34f` and at `235febbc74` alike: 'Ambiguous coercion in call to operator /' at `:9:15-16` and `:10:29-30`. Its first case, `1/(0/1)` (`tests/RationalTest.fss:34`), fixed by `235febbc74`: t...

## Row 1459, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a generic function whose body is `cast[\T\](())` compiles, and its class fails the JVM's verification as it loads, 'VerifyError: Operand …
- Claim at the base: compiled, a generic function whose body is `cast[\T\](())` compiles, and its class fails the JVM's verification as it loads, 'VerifyError: Operand stack underflow': `w[\T\](): T = cast[\T\](())`, used as a witness in a `typecase`, on either library; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/VoidArgumentAtAnyCompiled.test`
- Notes now: fixed `ff6e63686`; full text: history, R-1459
- The notes gained: fixed `ff6e63686`; full text: history, R-1459; they lost: siblings: R-1080. `bin/fortress compile UnitCastWitness.fss`, rc=0, then `run UnitCastWitness`: at `the_function()` @3 `invokeinterface`, 'Attempt to pop empty stack.', bytecode `b200 14b9 0019 0200 b0`, rc=1, against the prelude and with `FORTRESS_LIBRARY=one`, at e795b7e487: the call pushes no argument for `()`. Walk prints 'a ZZ32 witness'. One form seen. The library's own witness body, `thr...

## Row 1468, closed as FIXED

- Section: 13. Syntax extension: grammars, templates and sub-languages. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: a grammar api's entry in the analyzed cache keeps no template gap's info, so a gap that the template writes in parentheses arrives unparenthesized …
- Claim at the base: a grammar api's entry in the analyzed cache keeps no template gap's info, so a gap that the template writes in parentheses arrives unparenthesized where a later JVM reads the api back: a second program of R-1441's form is refused, 'Could not determine all parameter types of function expression.'
- Reproducer: `ProjectFortress/src/com/sun/fortress/nodes_util/TreeReadBackJUTest.java`
- Notes now: fixed `f915db8ac`; test method `testATreeReadBackIsTheTreeThatWasWritten`; full text: history, R-1468
- The notes gained: fixed `f915db8ac`; test method `testATreeReadBackIsTheTreeThatWasWritten`; full text: history, R-1468; they lost: siblings: R-1441, R-290. `NodeReflection.getPrintableFields` gives a `TemplateGap` only its declared fields (`nodes_util/NodeReflection.java:224-238`), so the printer writes no `_info` and the reader gives the gap `makeExprInfo(span)`, unparenthesized (`:106-120`), at 23a8cdb106. Two copies of `one_library_tests/GrammarParenGapUse.fss`, compiled one after the other with `FORTRESS_LIBRARY=one bi...

## Row 1486, rewritten (claim, reproducer, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a method that one `opr`-parameterised trait gives at one instance to two types of a component, as two objects below `Baz[\OCIRC\]`, stops the code generator, 'Two arms of a dispatch method that their order cannot tell apart', or the class load, 'ClassFormatError: Duplicate method name'
- Claim at the base: the code generator stops on an object that inherits one `opr`-parameterised functional method through two traits, `trait L extends Baz[\BOXTIMES\]`, `trait R extends Baz[\BOXTIMES\]`, `object Bar extends { L, R }`: 'Two arms of a dispatch method that their order cannot tell apart'
- Reproducer: `ProjectFortress/compiler_tests/XXXOprParamTwoObjectsOneInstance.test`
- Notes now: siblings: R-1519, R-1520. Two objects stop the compile, and so does an object that inherits the method through two traits, `object Bar extends { L, R }` (`explorations/compile-ladder/fix-deterministic-compile/probes/OrphanDiamondB.fss`, at 808c6ef236); an object below a trait that extends the instance stops the load (`XXXOprParamThroughSubtrait.test`). The trait in the component or in an api, on 04d3f8648b too. Valid: one declaration inherited at one instance; walk refuses or stops by defects of its own. Read: the code generator makes one top-level method for each type that inherits it (`orphanedFunctionalMethods`), and its check for a copy misses copies whose self types differ.
- The notes gained: siblings: R-1519, R-1520. Two objects stop the compile, and so does an object that inherits the method through two traits, `object Bar extends { L, R }` (`explorations/compile-ladder/fix-deterministic-compile/probes/OrphanDiamondB.fss`, at 808c6ef236); an object below a trait that extends the instance stops the load (`XXXOprParamThroughSubtrait.test`). The trait in the component or in an api, on 04d3f8648b too. Valid: one declaration inherited at one instance; walk refuses or stops by defects of its own. Read: the code generator makes one top-level method for each type that inherits it (`orphanedFunctionalMethods`), and its check for a copy misses copies whose self types differ.; they lost: At 808c6ef236, `fortress compile` stops with a CompilerError from `ARM_ORDER` (`compiler/OverloadSet.java:415`), in `TopSort.prioritized` called by `OverloadSet.split` from `CodeGen.generateTopLevelOverloads`; its two arms are `L.?(self:Baz[\?\], y:ZZ32):ZZ32` and `R.?(...)`, the one inherited method once for each trait. The same at 3bd0dea8a6. Walk refuses it at load: 'fails the Meet Rule' bet...

## Row 1495, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a program's own type named as a type that a run-time class carries is written in descriptors as that class, and the run dies: `Character`, …
- Claim at the base: compiled against the one library, a program's own type named `Character`, `JavaString`, `ZZ32Vector`, `StringVector` or `FlatString` is written in descriptors as the run-time class of that name,, and the run dies: 'NoSuchMethodError: …FCharacter CgCharacterName.Character(…FZZ32)'
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunOwnTypeNames.test`
- Notes now: fixed `d1fffa28d`; full text: history, R-1495
- The notes gained: fixed `d1fffa28d`; full text: history, R-1495; they lost: siblings: R-877. At 2a995cfa23 the special-descriptor table enters each row under its bare name too (`compiler/NamingCzar.java:578-581`) and compares trait types by the Id's text alone (`PartialTypeComparator`, `:527-551`); `jvmTypeDesc` reads it for every trait type (`:1645-1655`), so a component's own type, whose Id has no api, matches. Walk prints `mine`, `130`; renamed `Charactr`, so does t...

## Row 1503, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a Meet Rule failure between a varargs function's expansion and a function of more parameters stops the load with `IndexOutOfBoundsException`, not the rule's message: `f(a: ZZ32, x: Any...)` beside `f(a: Any, b: ZZ32, c: ZZ32)`
- Reproducer: ProjectFortress/compiler_tests/XXXVarargsExpansionMeet.fss
- Notes now: `OverloadedFunction.parameterName` (`interpreter/evaluator/values/OverloadedFunction.java:771` at d90e35fd11), from `formatParameterComparison` (`:756`) in `describeOverloadingFailure`, reads the varargs declaration's parameter at the other's index: 'Index 2 out of bounds for length 2'. Walk refuses the pair, as it should, but with no message. The compiled checker refuses it, 'Invalid overloading of f' (the reproducer). Run: `bin/fortress -debug stacktrace` on the reproducer's program. So too where the third declaration of a valid set is a varargs one beside a generic (R-1722).
- The notes gained: So too where the third declaration of a valid set is a varargs one beside a generic (R-1722).

## Row 1506, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `f(a, a)` for `a: ZZ32` runs `f[\T\](x: T)` beside the more specific `f(xs: ZZ32...)`, and `f()` then dies, 'AbstractMethodError: ... does not define or inherit an implementation of ... apply()'
- Reproducer: explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeVarargsBesideGenericOne.fss
- Notes now: siblings: 1086, 1228, 1308, 1505. At d90e35fd11 `f(a)` runs the varargs body, as it should. The mechanism is not read; `CodeGen.partitionByArgCount` groups declarations by their number of parameters, a varargs one counted once (R-1086's notes). The prelude refuses the varargs parameter. Walk runs the generic at every call, R-1505. On 04d3f8648b and 23f5436ec4 the probe runs the right declaration at each call, compiled: which commit mended it is not known, and no gated test holds it, so the row waits for one.
- The notes gained: On 04d3f8648b and 23f5436ec4 the probe runs the right declaration at each call, compiled: which commit mended it is not known, and no gated test holds it, so the row waits for one.

## Row 1507, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `f(a, a)` for `a: ZZ32` dies beside `f(xs: ZZ32...)` and `f(a: Any, b: Any)`, 'NoSuchMethodError: ... f(FZZ32, FZZ32)': the dispatch calls a method of two parameters that no declaration emits
- Reproducer: explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeVarargsBesideTwoAny.fss
- Notes now: siblings: 1086, 1228. The expansion at two arguments, `(ZZ32, ZZ32)`, is more specific than `(Any, Any)`, so the call runs the varargs body, as walk does at d90e35fd11; `f(a, s)` runs `f(a: Any, b: Any)`. The compile exits 0. Also at one argument between two varargs declarations: beside `f(x: ZZ32, xs: ZZ32...)` and `f(y: String, ys: String...)`, `f(a)` dies, 'NoSuchMethodError: ... f(FZZ32)' (`RvVarargsValidTwin.fss` beside the probe). The mechanism is not read. The prelude refuses the varargs parameter. So too one argument beside a parameter of type `Any`: `f(n)` for `f(x: Any)` and `f(xs: ZZ32...)`.
- The notes gained: So too one argument beside a parameter of type `Any`: `f(n)` for `f(x: Any)` and `f(xs: ZZ32...)`.

## Row 1514, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: walk refuses a valid overload set whose meet only a varargs declaration's expansion declares: `f(a: ZZ32, b: Any)`, `f(a: Any, b: ZZ32)` and `f(x: …
- Claim at the base: walk refuses a valid overload set whose meet only a varargs declaration's expansion declares: `f(a: ZZ32, b: Any)`, `f(a: Any, b: ZZ32)` and `f(x: ZZ32...)`, '(first) a is less specific than (second) a'
- Reproducer: `ProjectFortress/tests/VarargsExpansionDispatch.fss`
- Notes now: fixed `c6cb96b66`; full text: history, R-1514
- The notes gained: fixed `c6cb96b66`; full text: history, R-1514; they lost: siblings: 1504. Valid overloadings with varargs are judged on the expansion (`advanced/overloading.tex`, "Principles of Overloading"); at two arguments it is `f(ZZ32, ZZ32)`, the meet of the other two. At d90e35fd11 and 8773d1c5c7. The compiled checker accepts the set (`compiler_tests/VarargsExpansionMeetThird.test`, its `g`). Its repair moves that case into `tests/VarargsExpansionDispatch.fss`...

## Row 1540, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a library component's class files depend on what was compiled before it: the one library's `FortressBuiltin` writes 8 of its 49 classes otherwise …
- Claim at the base: a library component's class files depend on what was compiled before it: the one library's `FortressBuiltin` writes 8 of its 49 classes otherwise after `FortressLibrary` than before it, and the prelude's `CompilerLibrary` 67 of its 213 otherwise after `CompilerBuiltin` than before it
- Reproducer: `ProjectFortress/src/com/sun/fortress/compiler/codegen/ComponentFactsJUTest.java`
- Notes now: fixed `7ab68ae34`; test method `testTheCheckOfAnAskedComponentServesItsCompileAndChangesNoOther`; a link from an empty folder and the library order give the prelude's 581 class files alike (`explorations/compile-ladder/rung-store-of-components/REPORT.md`, "3. The tests"); full text: history, R-1540
- The notes gained: fixed `7ab68ae34`; test method `testTheCheckOfAnAskedComponentServesItsCompileAndChangesNoOther`; a link from an empty folder and the library order give the prelude's 581 class files alike (`explorations/compile-ladder/rung-store-of-components/REPORT.md`, "3. The tests"); full text: history, R-1540; they lost: siblings: 1576, whose cause it shares, and 1484. At e95e207f4e. The prelude, by the reproducer: `fortress link` from an empty folder compiles `CompilerLibrary` before `CompilerBuiltin`, the library order after it. The one library: `old-fortress.sh <base> <copy of caches-one without FortressBuiltin's jar and .tfs> compile LibraryBuiltin/FortressBuiltin.fss` with `FORTRESS_LIBRARY=one`, against t...

## Row 1541, rewritten (claim, reproducer, notes)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: compiled on the one library, an `if` whose blocks have two number types converts the value of the block evaluated into the wider: for `k: ZZ32` 7, `if b then k else w end` with `w: ZZ64` is a `ZZ64` at `Any`, and `if b then k else 2.5 end` an `RR64`; walk gives the `ZZ32` 7
- Claim at the base: compiled on the one library, an `if` whose branches are a `ZZ32` value and a float numeral converts the value: for `k: ZZ32` 3, `if b then k else 2.5 end` taking `k` is the `RR64` 3.0, at an untyped binding, a binding at `Any` and an argument at `Any`; walk gives the `ZZ32` 3
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryIfBranchConverted.test`
- Notes now: siblings: R-1444, R-1317. The text: an `if`'s type is the union of its blocks' types, and its result the result of the block evaluated. The checker coerces every block into the one type that all the others convert into (`findWinningClause`, `impls/Misc.scala`, the team's). The coercion of `AnyIntegral` from a numeral ended in such an `if`, and gave a `ZZ` for 7; it writes the type of its blocks now, `z.asZZ32 typed AnyIntegral` (`Library/FortressLibrary.fss`), so that a numeral there is its default (`tests/NumeralEqualsNumberWalk.fss`). Workaround: write the wider type at each block, `k typed Any`.
- The notes gained: R-1444, R-1317. The text: an `if`'s type is the union of its blocks' types, and its result the result of the block evaluated. The checker coerces every block into the one type that all the others convert into (`findWinningClause`, `impls/Misc.scala`, the team's). The coercion of `AnyIntegral` from a numeral ended in such an `if`, and gave a `ZZ` for 7; it writes the type of its blocks now, `z.asZZ32 typed AnyIntegral` (`Library/FortressLibrary.fss`), so that a numeral there is its default (`tests/NumeralEqualsNumberWalk.fss`). Workaround: write the wider type at each block, `k typed Any`.; they lost: 1444, 1317. The text: an `if`'s type is the union of its blocks' types, and its result the result of the block evaluated. R-1444's claim names this `RR64` as the compiled join beside an array literal's. The compiler's prelude gives the `ZZ32` 3. At cc98657cc4 and with rung F's patch alike, `FORTRESS_LIBRARY=one fortress compile` and `run` of the probe: 'untyped binding: RR64', 'binding at Any:...

## Row 1547, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a pair of numerals runs a generic declaration of one type parameter beside a declaration of two `ZZ32` parameters, the numerals' …
- Claim at the base: on the compiled path a pair of numerals runs a generic declaration of one type parameter beside a declaration of two `ZZ32` parameters, the numerals' default types: `m(1, 2)` for `m[\U\](x: U)` beside `m(a: ZZ32, b: ZZ32)` prints the generic's result; walk runs `m(a, b)`
- Reproducer: `ProjectFortress/compiler_tests/NumeralMostSpecificCompiled.fss`
- Notes now: fixed `82a6177fb`; full text: history, R-1547
- The notes gained: fixed `82a6177fb`; full text: history, R-1547; they lost: siblings: R-1017, R-1508. A numeral takes its default type where nothing fixes another, an unbounded type parameter among such places, so both declarations apply at `(ZZ32, ZZ32)` and `m(a, b)` is the more specific. The prelude, at 6659c41856 and cc98657cc4: `fortress run` prints `m(1, 2) = generic`, and `m(a, b) = pair` for `ZZ32` variables; walk prints `pair` for both. Not traced; the dotted...

## Row 1558, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk two numerals do not reach a declaration of one pair parameter, or of two parameters, beside one of a single parameter of type `Any`: `g(1, 2)` runs `g(p: Any)` beside `g(p: (NN32, NN32))`, and `h(1, 2)` runs `h(p: Any)` beside `h(a: NN32, b: NN32)`
- Reproducer: explorations/compile-ladder/rung-walk-choice-varargs-numerals/probes/NumeralPairBesideAnyParam.fss
- Notes now: siblings: R-1508, R-1509, R-1705. By the curator's rule for numerals at a call, a numeral reaches by its own coercion a declaration more specific than the one that its default fits, and a tuple coerces element by element; `(NN32, NN32)` lies strictly below `Any`. Walk's `belowByNumerals` seeks only overloads whose normalized domain has as many types as the one that fits at the default (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:3023` at a72e2d6a8d). The probe printed `g(p: Any)` and `h(p: Any)` on 2350a5d511 and on a72e2d6a8d. The compiled checker chooses the same: R-1705.
- The notes gained: R-1508, R-1509, R-1705. By the curator's rule for numerals at a call, a numeral reaches by its own coercion a declaration more specific than the one that its default fits, and a tuple coerces element by element; `(NN32, NN32)` lies strictly below `Any`. Walk's `belowByNumerals` seeks only overloads whose normalized domain has as many types as the one that fits at the default (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:3023` at a72e2d6a8d). The probe printed `g(p: Any)` and `h(p: Any)` on 2350a5d511 and on a72e2d6a8d. The compiled checker chooses the same: R-1705.; they lost: 1508, 1509, 1080. By the curator's rule for numerals at a call, a numeral reaches by its own coercion a declaration more specific than the one that its default fits, and a tuple coerces element by element; `(NN32, NN32)` lies strictly below `Any`. Walk's `belowByNumerals` seeks only overloads whose normalized domain has as many types as the one that fits at the default (`ProjectFortress/src/com...

## Row 1566, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: compiled against the one library, an integer numeral left of an integer operator is converted into the right operand's type, which cannot hold it: …
- Claim at the base: compiled against the one library, an integer numeral left of an integer operator is converted into the right operand's type, which cannot hold it: `5000000000 + u`, `u: NN32`, gives the `NN32` 705032904 and `300 + c`, `c: NN8`, raises `IntegerOverflow`; walk: the `ZZ64` 5000000200, the `ZZ32` 500
- Reproducer: `ProjectFortress/tests/SmallIntegerTypes.fss`
- Notes now: fixed `82a6177fb`; full text: history, R-1566
- The notes gained: fixed `82a6177fb`; full text: history, R-1566; they lost: siblings: 1449. On the right of the operator the numeral runs the wider type's operator on both paths: `u + 5000000000` gives the `ZZ64` 5000000200. At 47ec9dd496, `FORTRESS_LIBRARY=one`, compiled `100000000000000000000 + w` for `w: NN64` 1000 prints the `NN64` 7766279631452242920, walk the `ZZ` 100000000000000001000. At the 8- and 16-bit types the helper raises: `100000 - d` for `d: NN16` 1000...

## Row 1570, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker crashes, 'ClassCastException: TraitType cannot be cast to IdOrOp', on a method whose own `opr` static parameter has the name of …
- Claim at the base: the compiled checker crashes, 'ClassCastException: TraitType cannot be cast to IdOrOp', on a method whose own `opr` static parameter has the name of an `opr` parameter of its object or trait, `get[\opr ODOT\](x: ZZ32)` in `object Box[\opr ODOT\](v: ZZ32)`, where it should refuse the shadowing
- Reproducer: `ProjectFortress/tests/TypeAliasDeclaredTwiceRefused.fss`
- Notes now: fixed `d71d78137`; full text: history, R-1570
- The notes gained: fixed `d71d78137`; full text: history, R-1570; they lost: The section permits no shadowing but the three kinds it lists, so the program is a static error. The crash is in `StaticTypeReplacer.forStaticParam` (`compiler/typechecker/StaticTypeReplacer.java:210`), at 47ec9dd496 and at ba422dc28d, for a functional method's own parameter (`Tb[\opr ODOT\]`'s `pick[\opr ODOT\]`) too. Walk loads it and stops at the call, 'No matches for instantiation of overlo...

## Row 1576, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path one source compiled by one build gives two sets of class files: a numeral at a built-in number type is a constant only where …
- Claim at the base: on the compiled path one source compiled by one build gives two sets of class files: a numeral at a built-in number type is a constant only where `analyzed_cache` holds, no older than its source, the entry of the library component that declares the coercion, `CompilerBuiltin` or `FortressLibrary`
- Reproducer: `ProjectFortress/src/com/sun/fortress/compiler/codegen/ComponentFactsJUTest.java`
- Notes now: fixed `7ab68ae34`; test method `testANumeralIsTheConstantOfTheSourcesAsTheyStand`; full text: history, R-1576
- The notes gained: fixed `7ab68ae34`; test method `testANumeralIsTheConstantOfTheSourcesAsTheyStand`; full text: history, R-1576; they lost: siblings: 1540, 1610, 1611. At e95e207f4e, compiled into a copy of the base build's caches, `NumeralPlaces$total.<clinit>` reads `iconst_0; invokestatic FZZ32.make`; less `CompilerBuiltin-*.tfs`, or with it dated before its source, the field `numeral%coercion%0`, a null test and a call. With `FORTRESS_LIBRARY=one`, `FortressLibrary-*.tfs` decides. Of 404 programs of `compiler_tests/`, 290 diffe...

## Row 1587, rewritten (reproducer, notes)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a call among overloads runs a declaration whose size condition is false at the call's static arguments, though the checker types the call by another: `pk(Vec[\3\](0))` for `pk[\nat n\](x: Vec[\n\]): ZZ32 where { n > 5 } = 1` beside `pk(x: Any): ZZ32 = 2` prints 1; walk prints 2
- Reproducer: `ProjectFortress/compiler_tests/XXXSizeConditionDispatchCompiled.test`
- Notes now: siblings: R-1588. The checker reads the declaration as not applicable. The dispatch method tests the arguments' types and a type parameter's bounds only; a condition in dispatch is Step 4 of `explorations/reviews/size-conditions-design-2026-12-18.md`, parked. Also across components: beside the caller's `ws(x: Any)`, an api's `ws[\nat n\](x: Nn[\n\]) where { n <= 4 }` runs at an `Nn[\7\]`. Also at written static arguments: `pk[\3\](0)` for `pk[\nat n\](x: ZZ32): ZZ32 where { n > 5 } = 1` beside `pk[\nat n\](x: Object): ZZ32 = 2` prints 1, and so does the reference passed as a value, `via(pk[\3\], 0)` for `via(f: Object -> ZZ32, x: Object)`, where the run died before (R-1632).
- The notes gained: R-1588. The checker reads the declaration as not applicable. The dispatch method tests the arguments' types and a type parameter's bounds only; a condition in dispatch is Step 4 of `explorations/reviews/size-conditions-design-2026-12-18.md`, parked. Also across components: beside the caller's `ws(x: Any)`, an api's `ws[\nat n\](x: Nn[\n\]) where { n <= 4 }` runs at an `Nn[\7\]`. Also at written static arguments: `pk[\3\](0)` for `pk[\nat n\](x: ZZ32): ZZ32 where { n > 5 } = 1` beside `pk[\nat n\](x: Object): ZZ32 = 2` prints 1, and so does the reference passed as a value, `via(pk[\3\], 0)` for `via(f: Object -> ZZ32, x: Object)`, where the run died before (R-1632).; they lost: 1588. The checker reads the declaration as not applicable (`explorations/reviews/size-conditions-design-2026-12-18.md`, section 3.1): with `pk(x: Any): Any`, `b: ZZ32 = pk(Vec[\3\](0))` is refused, 'Right-hand side has type Any'. The dispatch method tests the arguments' types only; a condition in dispatch is that design's Step 4, parked. Since eae2497ba5 a written call does the same: `pk[\3\](0...

## Row 1588, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a call with written static arguments stops where its most specific declaration's size condition is false though another applies: `pk[\3\](0)` for `pk[\nat n\](x: ZZ32): ZZ32 where { n > 5 } = 1` beside `pk[\nat n\](x: Number): ZZ32 = 2` stops, 'Function pk is not applicable'
- Reproducer: none
- Notes now: siblings: 1587. In an overload set a declaration whose condition is false is not applicable (`explorations/reviews/size-conditions-design-2026-12-18.md`, section 3.1), so the call runs the second declaration and answers 2, as the compiled checker types it since eae2497ba5. At inferred static arguments walk does so: `pk(Vec[\3\](0))` for `pk[\nat n\](x: Vec[\n\]) where { n > 5 }` beside `pk(x: Any)` prints 2. Probe at 47ec9dd496 and eae2497ba5: `bin/fortress P.fss` prints 1 for `pk[\9\](0)`, then exits 1: 'its where clause requires 3 > 5.' A written reference stops too: `g = pick[\1\]` for `pick[\nat n\]() where { n > 1 }` beside `pick[\nat n\](x: ZZ32)`; compiled, `g(6)` runs the second.
- The notes gained: A written reference stops too: `g = pick[\1\]` for `pick[\nat n\]() where { n > 1 }` beside `pick[\nat n\](x: ZZ32)`; compiled, `g(6)` runs the second.

## Row 1592, closed as FIXED

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: neither path refuses a size named twice in one reach: a method's size parameter that has the name of a size variable of its trait's `where` clause, or …
- Claim at the base: neither path refuses a method's size parameter that has the name of a size variable of its trait's `where` clause: `m[\nat q\](x: Bytes[\q\]): ZZ32 = x.n` in `trait AnyW comprises { W[\q\] } where [\nat q\]` loads, compiles and runs, though the two declarations' reaches overlap
- Reproducer: `ProjectFortress/tests/TypeAliasDeclaredTwiceRefused.fss`
- Notes now: fixed `d1fffa28d`; full text: history, R-1592
- The notes gained: fixed `d1fffa28d`; full text: history, R-1592; they lost: siblings: 852. The text makes two declarations of one name in one namespace with overlapping reaches a static error, and lets no static variable shadow. The other cases are fixed (`tests/TypeAliasDeclaredTwiceRefused`): a static parameter or a `where` alias named as a type of its reach, a clause's type variable `E` named again by `m[\E\]`, and a size parameter named as its trait's own are refus...

## Row 1602, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: compiled against the one library, a getter of a built-in number read in a generic body on a value of the type parameter dies at run time, …
- Claim at the base: compiled against the one library, a getter of a built-in number read in a generic body on a value of the type parameter dies at run time, `NoSuchMethodError`: `v.zero` for `v: T`, `T extends { Number, MultiplicativeRing[\T\] }`, at `RR64`; so the library's `matrix[\RR64,2,2\](1.5)` dies
- Reproducer: `ProjectFortress/tests/ZZOneGetterWalk.fss`
- Notes now: fixed `211f87a30`; full text: history, R-1602
- The notes gained: fixed `211f87a30`; full text: history, R-1602; they lost: siblings: 1101. At e95e207f4e: '… FRR64.zero()'. Beside it, `IntegerOneInGenericBody.fss` (`v.one` at `ZZ32`) and `MatrixOfNumber.fss` (`Library/FortressLibrary.fss:3457`) die so too. Walk runs all three. `x.zero` on an `RR64` outside a generic, and a value object of the program's in a generic, run compiled. Read: the loader writes the payload class `FRR64` for `T` as the call's owner, where th...

## Row 1603, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a dotted method with a size parameter that a subtrait declares again with a narrower result dies, `AbstractMethodError`, where a …
- Claim at the base: on the compiled path a dotted method with a size parameter that a subtrait declares again with a narrower result dies, `AbstractMethodError`, where a call at the supertrait's type reaches an object whose extends clause, or a trait's above it, lists the subtrait after another trait
- Reproducer: `ProjectFortress/compiler_tests/GenericNarrowThroughLaterSupertrait.test`
- Notes now: fixed `211f87a30`; full text: history, R-1603
- The notes gained: fixed `211f87a30`; full text: history, R-1603; they lost: siblings: 1170, 1464. At e95e207f4e, under either library. `w.atSize[\2\](1)` for `w: Wide = Later`, `object Later extends { Other, Narrow }`, dies; with `Narrow` first, with a type parameter for the size, or at `Later`'s own type it runs. Walk runs all. In the one library, `r.subarray[\0,2,1\](1)` for a vector at `ReadableArray1` dies so (`SubarrayThroughReadable.fss` beside it): `Vector` list...

## Row 1604, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker can take a generic type for another instance of its trait where a loaded api declares a type of the trait's name without static …
- Claim at the base: the compiled checker can take a generic type for another instance of its trait where a loaded api declares a type of the trait's name without static parameters: `takes(FullCrate[\String\]())` for `takes(c: Crate[\ZZ32\])` compiles and runs, and whether it does varies with the state of the caches
- Reproducer: `ProjectFortress/compiler_tests/XXXNamesakeTraitInstance.test`
- Notes now: fixed `572d18036`; full text: history, R-1604
- The notes gained: fixed `572d18036`; full text: history, R-1604; they lost: siblings: 404, 850. At e95e207f4e, prelude: compiled with neither api of the program in `analyzed_cache`, accepted, the run prints 1; with both there, refused, 'not applicable'; one library, accepted. Walk refuses the call. `TypeAnalyzer.scala:268` finds the static parameters of `C[\A\] <: C[\B\]` by the trait's bare text (`TraitTable.declaredTypeCons`), the first match in a set in identity-has...

## Row 1605, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a component whose one function satisfies the same declaration of two exported apis, neither containing the other: …
- Claim at the base: the compiled checker accepts a component whose one function satisfies the same declaration of two exported apis, neither containing the other: `twice(x: ZZ32): ZZ32` in both; the same at a trait is refused, 'Multiple exported API declarations must not be satisfied by a single definition'
- Reproducer: `ProjectFortress/compiler_tests/XXXExportOneDefinitionTwice.test`
- Notes now: fixed `136a67f64`; full text: history, R-1605
- The notes gained: fixed `136a67f64`; full text: history, R-1605; they lost: The team's note: "A definition in a component must not match more than one declaration in exported APIs" (`basic/components/intro.tex:41`); its test `compiler_tests/XXX1i` refuses the trait. At e95e207f4e, either library. `ExportChecker.scala` records an exported name only inside the test that it is recorded already (functions `:140-153`), so never; read, the same for variables, `opr` parameter...

## Row 1606, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker's error on a component's second exported api lists the first api's declarations too: with `firstOnly` missing for `LacksFirst` …
- Claim at the base: the compiled checker's error on a component's second exported api lists the first api's declarations too: with `firstOnly` missing for `LacksFirst` and `secondOnly` for `LacksSecond`, the error on `LacksSecond` lists both as missing from it
- Reproducer: `ProjectFortress/compiler_tests/XXXExportErrorsOfEachApi.test`
- Notes now: fixed `136a67f64`; full text: history, R-1606
- The notes gained: fixed `136a67f64`; full text: history, R-1606; they lost: At e95e207f4e: 'but does not define all declarations in LacksSecond. Missing declarations: {firstOnly(x:ZZ32):ZZ32 at …/LacksFirst.fsi, secondOnly(x:ZZ32):ZZ32 at …/LacksSecond.fsi}'. `ExportChecker.checkExports` sets `missingDecls`, `multipleDecls` and `wrongDecls` before its loop over the exported apis and does not empty them in it (`ExportChecker.scala:98-100`); read, so a component wrong fo...

## Row 1607, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses every component that it checks after one with a variance error in the same JVM, with the earlier component's error: …
- Claim at the base: the compiled checker refuses every component that it checks after one with a variance error in the same JVM, with the earlier component's error: `VarianceAfter`, 'VarianceRefused.fss:5:12: Type error: static parameter T is declared to be covariant but …'
- Reproducer: `ProjectFortress/src/com/sun/fortress/compiler/codegen/NeighbourCompilesJUTest.java`
- Notes now: fixed `29a40812a`; test method `testARefusedVarianceAnnotation`; full text: history, R-1607
- The notes gained: fixed `29a40812a`; test method `testARefusedVarianceAnnotation`; full text: history, R-1607; they lost: siblings: 404, 1299. At e95e207f4e, `fortress junit VarianceRefused.test VarianceAfter.test` fails both, 'File VarianceAfter.fss has 1 error.'; compiled in a JVM of its own, `VarianceAfter` has no error. `VarianceChecker` keeps its errors in a list of the singleton object, which nothing empties (`VarianceChecker.scala:48`). So a gated test that refuses a program by this check would fail each co...

## Row 1608, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker leaves the numerals of tuples in a `typecase`'s clauses, or at a `label`'s end and exits, at their numeral types: for `q = …
- Claim at the base: the compiled checker leaves the numerals of tuples in a `typecase`'s clauses, or at a `label`'s end and exits, at their numeral types: for `q = typecase x of String => (1, 2) else => (3, 4) end`, `(c, d) = q` is refused, 'Right-hand side has type OR((NaturalNumeral[\1,10,1\], …'
- Reproducer: `ProjectFortress/compiler_tests/NumeralTupleBranchesUntypedCompiled.test`
- Notes now: fixed `572d18036`; full text: history, R-1608
- The notes gained: fixed `572d18036`; full text: history, R-1608; they lost: siblings: 1324, the same with single numerals. At e95e207f4e, either library; the label, `NumeralTupleLabel.fss` beside it. An `if` of the same tuples compiles and runs. Walk runs both programs. `Functionals.tupleJoin` (`Functionals.scala:1801`) has cases for a block, a `do`, an `if`, a `case`, a `try` and an atomic block, and none for a `typecase` or a `label`, which `resultLeaves` has. Workar...

## Row 1609, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a numeral outside its place's type in a `try` with a `finally` clause: `n: ZZ32 = try 3000000000 finally g() end` …
- Claim at the base: the compiled checker accepts a numeral outside its place's type in a `try` with a `finally` clause: `n: ZZ32 = try 3000000000 finally g() end` compiles, and its class fails verification, 'VerifyError'; without the `finally` it is refused, 'out of range for ZZ32'
- Reproducer: `ProjectFortress/compiler_tests/XXXNumeralJoinBeyondRange.test`
- Notes now: fixed `572d18036`; full text: history, R-1609
- The notes gained: fixed `572d18036`; full text: history, R-1609; they lost: siblings: 1156. At e95e207f4e, either library. The run: 'Inconsistent stackmap frames'. The text: a numeral outside the range of its place's type is a static error (`literals.tex:226`). `NumeralConversion.outOfRangeAt` takes a `try` only where it has no `finally` (`CoercionOracle.scala:709`). A numeral in range there runs. Walk refuses the binding as it runs, after the `finally` clause: 'RHS ex...

## Row 1611, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a compiled program keeps the constant that its numeral was folded to when the library component whose coercion body gave it changes and is compiled …
- Claim at the base: a compiled program keeps the constant that its numeral was folded to when the library component whose coercion body gave it changes and is compiled again: `fortress compile` of the program writes nothing, and it runs with the old value beside a new program with the new one
- Reproducer: `ProjectFortress/src/com/sun/fortress/compiler/codegen/ComponentFactsJUTest.java`
- Notes now: fixed `7ab68ae34`; test method `testANumeralIsTheConstantOfTheSourcesAsTheyStand`; full text: history, R-1611
- The notes gained: fixed `7ab68ae34`; test method `testANumeralIsTheConstantOfTheSourcesAsTheyStand`; full text: history, R-1611; they lost: siblings: 1576. At e95e207f4e, over a copy of the prelude: `x: RR64 = 7` in `Seven`, then `RR64`'s coercion edited to divide by the radix and `CompilerBuiltin` compiled: `Seven`, compiled again, prints 7.0, and `Later`, the same text, 0.7. `NumeralCoercionFold.cached` (`compiler/codegen/NumeralCoercionFold.java:108-124`) tells the repository nothing, and a component's staleness follows apis alo...

## Row 1612, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (tools).
- Claim: a compile of one of two programs of one name, in two folders, leaves the other's jar in place and exits 0, so `fortress run` runs the wrong program: …
- Claim at the base: a compile of one of two programs of one name, in two folders, leaves the other's jar in place and exits 0, so `fortress run` runs the wrong program: `a/Twin`, `b/Twin`, then `a/Twin` compiled again, prints b's text
- Reproducer: `ProjectFortress/src/com/sun/fortress/repository/ComponentStoreJUTest.java`
- Notes now: fixed `7ab68ae34`; test method `testTheLastCompiledOfTwoProgramsOfOneNameIsThere`; full text: history, R-1612
- The notes gained: fixed `7ab68ae34`; test method `testTheLastCompiledOfTwoProgramsOfOneNameIsThere`; full text: history, R-1612; they lost: siblings: 757. The chapter: the newly installed component "shadows the old one". An entry of `analyzed_cache` is named by the component and a hash of its source's path (`compiler/NamingCzar.java:263-265`), its jar by the component alone (`compiler/codegen/CodeGen.java:482`), and the repository never looks at the jar. Run at e95e207f4e (the script's 1, `programs/twin/`). Workaround: a caches fol...

## Row 1613, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (tools).
- Claim: a source replaced by a file with an older date is taken as unchanged: `fortress compile` writes nothing and exits 0, and `fortress run` runs the …
- Claim at the base: a source replaced by a file with an older date is taken as unchanged: `fortress compile` writes nothing and exits 0, and `fortress run` runs the program that was there before
- Reproducer: `ProjectFortress/src/com/sun/fortress/repository/ComponentStoreJUTest.java`
- Notes now: fixed `7ab68ae34`; test method `testASourceReplacedByAnOlderFileIsCompiled`; full text: history, R-1613
- The notes gained: fixed `7ab68ae34`; test method `testASourceReplacedByAnOlderFileIsCompiled`; full text: history, R-1613; they lost: siblings: 757. At e95e207f4e (the script's 3): `Step.fss` compiled and run, then replaced by `cp -p` of an older file, then compiled, exit 0, and run: it prints the replaced text. An entry holds nothing of its source but the path; the test is `youngest source > entry` by file dates (`repository/GraphRepository.java:614`), so `mv`, `cp -p` or an unpacked archive goes unseen, on both paths by rea...

## Row 1614, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (tools).
- Claim: `fortress compile` reads back an api's entry that an earlier phase left, as if it were finished: after `fortress disambiguate` of a component or an …
- Claim at the base: `fortress compile` reads back an api's entry that an earlier phase left, as if it were finished: after `fortress disambiguate` of a component or an api whose api declares a type alias, a valid component is refused, "does not define all declarations", or the checker dies with a `MatchError`
- Reproducer: `ProjectFortress/src/com/sun/fortress/repository/ComponentStoreJUTest.java`
- Notes now: fixed `7ab68ae34`; test method `testAnEntryOfAnEarlierPhaseIsNotTakenAsFinished`; full text: history, R-1614
- The notes gained: fixed `7ab68ae34`; test method `testAnEntryOfAnEarlierPhaseIsNotTakenAsFinished`; full text: history, R-1614; they lost: siblings: 757. At e95e207f4e (the script's 4, `programs/alias/`): without the `disambiguate`, `Lengths` and `UseLengths` compile and print 42. The commands `disambiguate`, `grammar`, `desugar` and `typecheck` write the same files of `analyzed_cache` as `compile` (`Shell.java:74-75`, `repository/CacheBasedRepository.java:104-141`), and no entry says which phase it reached; the alias is expanded...

## Row 1615, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (tools).
- Claim: the entry of a root api of the library is never made again when an api that it imports changes: with `StandardTotalOrder` renamed in …
- Claim at the base: the entry of a root api of the library is never made again when an api that it imports changes: with `StandardTotalOrder` renamed in `CompilerAlgebra.fsi`, which `CompilerBuiltin.fsi` imports by its old name, a compile from a filled folder passes, and one from an empty folder reports 3 errors
- Reproducer: `ProjectFortress/src/com/sun/fortress/repository/ComponentStoreJUTest.java`
- Notes now: fixed `7ab68ae34`; test method `testAnApiThatARootApiImportsIsReadByIt`; full text: history, R-1615
- The notes gained: fixed `7ab68ae34`; test method `testAnApiThatARootApiImportsIsReadByIt`; full text: history, R-1615; they lost: At e95e207f4e. The roots, which every unit depends on (`compiler/WellKnownNames.java:117-142`), are `CompilerLibrary`, `CompilerBuiltin`, `CompilerAlgebra` and `AnyType`, or `FortressLibrary`, `FortressBuiltin` and `AnyType`. Their nodes get no edge: the line is commented out (`repository/GraphRepository.java:155`) since the team's f86b10acf5 of 2009-07-14, with no reason. Under walk, an edit o...

## Row 1616, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (tools).
- Claim: a cache entry that its writer did not finish stops every later run that reads it, with a message that names no file, until it is deleted by hand: walk …
- Claim at the base: a cache entry that its writer did not finish stops every later run that reads it, with a message that names no file, until it is deleted by hand: walk killed while it writes `FortressLibrary`'s api entry, then walk twice, "bug! Error reading node type FnHeader", exit 1
- Reproducer: `ProjectFortress/src/com/sun/fortress/repository/ComponentStoreJUTest.java`
- Notes now: fixed `7ab68ae34`; test methods `testAnEntryCutInHalfIsMadeAgain` and `testAnEntryOfWalkCutInHalfIsMadeAgain`; full text: history, R-1616
- The notes gained: fixed `7ab68ae34`; test methods `testAnEntryCutInHalfIsMadeAgain` and `testAnEntryOfWalkCutInHalfIsMadeAgain`; full text: history, R-1616; they lost: siblings: 1576. At e95e207f4e, one SIGKILL under walk, and entries cut in half: an api's or the program's own entry stops `compile` ("Error reading node type Param"), `FortressLibrary`'s two trees stop walk, and `CompilerBuiltin`'s tree makes the numeral fold print `EOFException` and compile other bytecode, exit 0. `ASTIO.writeJavaAst` writes in place (`nodes_util/ASTIO.java:115-120`), and the...

## Row 1617, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (tools).
- Claim: a helper's method renamed at the same signature is not seen as a change of the helper class: `fortress compile` of a program that binds it writes …
- Claim at the base: a helper's method renamed at the same signature is not seen as a change of the helper class: `fortress compile` of a program that binds it writes nothing and exits 0, and the run dies with `NoSuchMethodError`, where a compile without the program's entry refuses, "names no static helper"
- Reproducer: `ProjectFortress/src/com/sun/fortress/repository/ComponentStoreJUTest.java`
- Notes now: fixed `7ab68ae34`; test method `testARenamedHelperIsRefusedAtTheCompile`; full text: history, R-1617
- The notes gained: fixed `7ab68ae34`; test method `testARenamedHelperIsRefusedAtTheCompile`; full text: history, R-1617; they lost: At e95e207f4e, with a helper class of the probe's own. `ForeignJava.subsetHash` (`repository/ForeignJava.java:419-436`) hashes the types of each public method, not its name. A changed result type is seen. `ant compileAll` hides it in the tree's own caches, which it empties when a helper changes; a private folder keeps it. Repair: hash the name too.

## Row 1618, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (tools).
- Claim: the caches folder is worked out twice, by Java and by two shell scripts, and they differ: with `JAVA_FLAGS="-Dfortress.caches=F"`, the form that …
- Claim at the base: the caches folder is worked out twice, by Java and by two shell scripts, and they differ: with `JAVA_FLAGS="-Dfortress.caches=F"`, the form that `default_repository/configuration` prints as its example, a compile writes to F, and `fortress run` looks in the default folder, "Could not load Step"
- Reproducer: `ProjectFortress/src/com/sun/fortress/repository/ComponentStoreJUTest.java`
- Notes now: fixed `7ab68ae34`; test method `testTheScriptsAndTheCompilerNameOneFolder`; full text: history, R-1618
- The notes gained: fixed `7ab68ae34`; test method `testTheScriptsAndTheCompilerNameOneFolder`; full text: history, R-1618; they lost: siblings: 757. At e95e207f4e (the script's 5). `ProjectProperties.CACHES` (`repository/ProjectProperties.java:299-302`) reads the property, the variable, then the configuration files, `.fortress/` and `~/.fortress/` among them; `bin/fortress_classpath` and `bin/run_classpath` read only the variable. The same split holds for `-Dfortress.library=one`. Workaround: set `FORTRESS_CACHES` and `FORTRE...

## Row 1619, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (tools).
- Claim: one private caches folder used with both libraries can keep a jar of the other library: a component compiled with the prelude, with …
- Claim at the base: one private caches folder used with both libraries can keep a jar of the other library: a component compiled with the prelude, with `FORTRESS_LIBRARY=one`, then with the prelude again leaves the one library's jar, and the last compile writes nothing and exits 0
- Reproducer: `ProjectFortress/src/com/sun/fortress/repository/ComponentStoreJUTest.java`
- Notes now: fixed `7ab68ae34`; test method `testTheLastCompilesLibraryGivesTheJar`; full text: history, R-1619
- The notes gained: fixed `7ab68ae34`; test method `testTheLastCompilesLibraryGivesTheJar`; full text: history, R-1619; they lost: siblings: 757. At e95e207f4e: `Greeting.jar` has 552 bytes after the first compile, 536 after the second and the third. The two libraries' api entries lie side by side in the folder, so after one compile with each both look current, and no entry of a program says which library it was compiled with. The default folders are apart (`repository/ProjectProperties.java:299-302`), so only a folder nam...

## Row 1620, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker takes `covariant` on an object's static parameter and reads the object type as covariant: for `value object Tag[\covariant S\](x: …
- Claim at the base: the compiled checker takes `covariant` on an object's static parameter and reads the object type as covariant: for `value object Tag[\covariant S\](x: RR64)`, `read(t: Tag[\Animal\])` of a `Tag[\Dog\]` compiles, and the program dies at load, `VerifyError`
- Reproducer: `ProjectFortress/compiler_tests/XXXObjectParameterVariance.test`
- Notes now: fixed `572d18036`; full text: history, R-1620
- The notes gained: fixed `572d18036`; full text: history, R-1620; they lost: siblings: R-404, R-850. The team gives the modifier to a trait's parameter alone (`Documentation/Specification/Prose/Language/types.tick:322-323`), and an object's parameters are "always invariant" (`Papers/Variance/lang.tex:113-115`). `VarianceChecker` passes each declaration that is no trait (`VarianceChecker.scala:113-114`), and the subtype test reads any declaration's mark (`TypeAnalyzer.sc...

## Row 1628, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: on both paths, under the one library, a call can take a numeral at another type than the value's beside it: `n = 7` for `n: ZZ64` runs `ZZ64`'s `=` …
- Claim at the base: on both paths, under the one library, a call can take a numeral at another type than the value's beside it: `n = 7` for `n: ZZ64` runs `ZZ64`'s `=` with a `ZZ32`, and `f = 0.1` is `false` for `f: RR32 = 0.1`
- Reproducer: `ProjectFortress/tests/NumeralEqualsNumberWalk.fss`
- Notes now: fixed `82a6177fb`; full text: history, R-1628
- The notes gained: fixed `82a6177fb`; full text: history, R-1628; they lost: siblings: 1016, 1017. The curator's rule: a numeral beside a value of a known type takes the value's type; the section named here still states the default's order. For `x: RR64 = 3000000000`, `x = 3000000001` is `true`: the narrowest type that takes it, `RR32`, rounds it (`numeralAttempt`, `Functionals.scala:1365`, at e95e207f4e). `<=` answers right. A program's `f(n, 7)` runs `f(a: ZZ64, b: ZZ...

## Row 1631, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: on the compiled path the class loader makes an instance at a size that `Naming.sizeOp` leaves uncomputed, a power at a negative exponent: `mk[\0 - …
- Claim at the base: on the compiled path the class loader makes an instance at a size that `Naming.sizeOp` leaves uncomputed, a power at a negative exponent: `mk[\0 - 1\]()` for `mk[\int e\](): Any = IBox[\2^e\](0)` and `object IBox[\int k\](v: ZZ32)` runs on, where walk refuses the size
- Reproducer: `ProjectFortress/compiler_tests/IntPowerUncomputedInstanceRun.test`
- Notes now: fixed `9f69d006f`; full text: history, R-1631
- The notes gained: fixed `9f69d006f`; full text: history, R-1631; they lost: siblings: 1595. `Naming.refusedInstance` passes over a size that is not a numeral (`runtimeSystem/Naming.java:1350-1362`, `isSizeNumeral`, at e95e207f4e), and an uncomputed size stays its postfix spelling; only a size read as a value is refused, at the loader's stamp. Probe at e95e207f4e, `run()` printing REACHED, binding `x = mk[\0 - 1\]()` and printing 'PASS: the instance at 2^-1 was made': `...

## Row 1632, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a reference with written static arguments to an overloaded name passed where only a declaration whose size condition …
- Claim at the base: the compiled checker accepts a reference with written static arguments to an overloaded name passed where only a declaration whose size condition fails at them fits: `app(k[\0\])` for `k[\nat n\](): ZZ32 where { n > 1 }` beside `k[\nat n\](x: ZZ32): ZZ32` and `app(f: () -> ZZ32)`; walk refuses it
- Reproducer: `ProjectFortress/compiler_tests/XXXSizeConditionWrittenCallRefusedCompiled.test`
- Notes now: fixed `9f69d006f`; the valid reference: `SizeConditionsCompiled.test`; full text: history, R-1632
- The notes gained: fixed `9f69d006f`; the valid reference: `SizeConditionsCompiled.test`; full text: history, R-1632; they lost: siblings: 1009, 559. The reference is refused only where no declaration meets its conditions at the written arguments (`scala_src/typechecker/impls/Functionals.scala:2523-2533` at 60a364e973); its type is still the intersection of every declaration's arrow, the failing one's among them. Probe RefOverloaded, `run()` printing `app(k[\0\])` and PASS, at e95e207f4e and at Z4's head: `bin/fortress c...

## Row 1633, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a coercion that writes its object's type where the object's clause constrains a type parameter: `coerce(y: Holder[\T\]) = …
- Claim at the base: the compiled checker refuses a coercion that writes its object's type where the object's clause constrains a type parameter: `coerce(y: Holder[\T\]) = BoxS[\T\](y.v.area())` in `object BoxS[\T extends Object\](a: ZZ32) where { T extends Shape }`, 'Ill-formed type: BoxS[\T\]'; walk runs it
- Reproducer: `ProjectFortress/tests/WhereBoundCoercionWalk.fss`
- Notes now: fixed `9f69d006f`; with f69391cc7b, by which the code generator reads the clause too; full text: history, R-1633
- The notes gained: fixed `9f69d006f`; with f69391cc7b, by which the code generator reads the clause too; full text: history, R-1633; they lost: siblings: 1584. The message goes on 'The static argument T does not satisfy the corresponding bound Shape.' The desugarer lifts a coercion out of its object with the coercion's own clause alone (`compiler/desugarer/CoercionLifter.scala:142-164`), and the well-formedness check reads that clause (`scala_src/typechecker/TypeWellFormedChecker.scala:333-342` at 3534825660); the body's type check rea...

## Row 1635, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a call whose chosen declaration is plain never runs another component's more specific generic declaration: `gb(s)` at `s: Any = "s"`, with …
- Claim at the base: compiled, a call whose chosen declaration is plain never runs another component's more specific generic declaration: `gb(s)` at `s: Any = "s"`, with the caller's own `gb(x: Any)` and an api's `gb[\X extends Object\](x: X)`, runs the plain body
- Reproducer: `ProjectFortress/compiler_tests/CrossComponentDispatchGenericBelow.test`
- Notes now: fixed `75f4ac8e2`; full text: history, R-1635
- The notes gained: fixed `75f4ac8e2`; full text: history, R-1635; they lost: siblings: R-1306, R-538. The mirror of R-1306. Compile `GenBelowA.fss` first, from `probes/skeptic/`. Walk prints 'generic plain', both libraries 'plain plain', on the base e95e207f4e and after C6. The checker adds to a call's set no declaration whose static parameters the call does not fix (`STypesUtil.reachedOverloadings`, `scala_src/useful/STypesUtil.scala`); an arm for one would run at the...

## Row 1637, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a mutable local of arrow type, captured by a closure or not, dies with `ClassCastException` when read after an assignment of a function of a …
- Claim at the base: compiled, a mutable local of arrow type, captured by a closure or not, dies with `ClassCastException` when read after an assignment of a function of a strict subtype, `f := fn (x: Any): ZZ32 => 8` for `var f: ZZ32 -> ZZ32`; a top-level `var` and a `var` field so assigned run, as walk does
- Reproducer: `ProjectFortress/compiler_tests/ArrowVariableAssignedSubtype.test`
- Notes now: fixed `211f87a30`; full text: history, R-1637
- The notes gained: fixed `211f87a30`; full text: history, R-1637; they lost: at 9350d22731 `CodeGen.forAssignment` stores the function uncast, where a declaration's first value is cast to the arrow type (`conditionallyCastParameter`) and runs; `LocalMutableVar` and `MutableTaskVarCodeGen` read it by `VarCodeGen.castCellValue` (`VarCodeGen.java:405-410`), a `CHECKCAST` to the arrow's interface; a top-level `var` and a `var` field read by `InstantiatingClassloader.general...

## Row 1638, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (specification).
- Claim: the specification gives an implicit setter to a `settable` field alone, where both paths give one to an object's `var` field and to one initialized by …
- Claim at the base: the specification gives an implicit setter to a `settable` field alone, where both paths give one to an object's `var` field and to one initialized by `:=`, hidden or not, by the team's later rule: `o.x := 7` outside `object O` with `var x: ZZ32 = 0` runs
- Reproducer: `ProjectFortress/tests/setterTest.fss`
- Notes now: fixed `2552ca2ea`; the specification changed, `basic/traits.tex` and `basic/objects.tex`; full text: history, R-1638
- The notes gained: fixed `2552ca2ea`; the specification changed, `basic/traits.tex` and `basic/objects.tex`; full text: history, R-1638; they lost: The text: "the var modifier without settable only affects implementations". It came into the tree with the whole specification at `0f49d86983` (2009-11-06), before the decisions since 1.0 beta were added. The team gave a mutable field its setter at `3a97529083` ('Fixed a bug recognizing settable fields without modifiers') and `56afbe7a16`, both of 2008-08-18, which added to `setterTest.fss` the...

## Row 1639, rewritten (claim, class, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk accepts an explicit getter whose return type is not a supertype of its field's type, and an explicit setter whose parameter type is not a subtype of it: `x: ZZ32 = 5` beside `getter x(): String = "a"` loads, and `O.x` is the string
- Claim at the base: both paths accept an explicit getter whose return type is not a supertype of its field's type: `x: ZZ32 = 5` beside `getter x(): String = "a"` loads, and `O.x` is the string
- Reproducer: `ProjectFortress/tests/XXXFieldGetterTypeRefusedWalk.fss`
- Notes now: siblings: R-1304. "the type of the field must be a subtype of the return type of any getter and a supertype of the parameter type of any setter". The compiled checker refuses both, 'The type of the field x, ZZ32, must be a subtype of the return type of a getter' (`OverloadingChecker.checkFieldAccessors`; `compiler_tests/XXXAccessorTypeNotFieldType.test`). Walk compares no static types, so its half waits until it runs the compiled checker.
- The notes gained: R-1304. "the type of the field must be a subtype of the return type of any getter and a supertype of the parameter type of any setter". The compiled checker refuses both, 'The type of the field x, ZZ32, must be a subtype of the return type of a getter' (`OverloadingChecker.checkFieldAccessors`; `compiler_tests/XXXAccessorTypeNotFieldType.test`). Walk compares no static types, so its half waits until it runs the compiled checker.; they lost: 1304. "the type of the field must be a subtype of the return type of any getter and a supertype of the parameter type of any setter". `OverloadingChecker.checkSetters` compares a setter with the getter of its name, never a getter with its field (`OverloadingChecker.scala:557-573` at ea3f608116). `fortress compile` under the one library accepts the same object, and the program prints a.

## Row 1640, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: both paths accept a trait's field named without `self` in the trait's body, `g(): ZZ32 = v` in `trait T` with `v: ZZ32`, and die where it is read: …
- Claim at the base: both paths accept a trait's field named without `self` in the trait's body, `g(): ZZ32 = v` in `trait T` with `v: ZZ32`, and die where it is read: walk 'undefined variable [$v]', compiled 'NoClassDefFoundError: CONST'
- Reproducer: `ProjectFortress/tests/NakedTraitFieldRefusedWalk.fss`
- Notes now: fixed `2552ca2ea`; full text: history, R-1640
- The notes gained: fixed `2552ca2ea`; full text: history, R-1640; they lost: siblings: 126. The section's note of 2008-11-08: naked references to a field "within trait declarations are not allowed", "We require a dotted field access"; name binding's own comment agrees, then puts the trait's fields in scope all the same (`ExprDisambiguator.scala:165-168` at ea3f608116). `objects.tex`, "Field Declarations", says in passing that such a reference invokes the getter, so toda...

## Row 1641, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts an object that leaves an inherited abstract field undefined, `object I extends R end` with `trait R` declaring `y: ZZ32`, …
- Claim at the base: the compiled checker accepts an object that leaves an inherited abstract field undefined, `object I extends R end` with `trait R` declaring `y: ZZ32`, and a read of `r.y` dies, 'AbstractMethodError'; walk refuses the object at load, 'does not define an abstract method'
- Reproducer: `ProjectFortress/compiler_tests/XXXAbstractFieldUndefined.test`
- Notes now: fixed `2552ca2ea`; full text: history, R-1641
- The notes gained: fixed `2552ca2ea`; full text: history, R-1641; they lost: siblings: 1303. An abstract field is an implicit declaration of an abstract getter. `AbstractMethodChecker.isAbstractMethod` reads a field's implicit getter as abstract only where the field has the modifier `abstract` (`AbstractMethodChecker.scala:264-268` at ea3f608116); an explicit `getter y(): ZZ32` left undefined is refused, 'has no concrete implementation in the object'. A hidden field `y`...

## Row 1645, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: the code generator crashes on a call of the operator that an instance takes from an imported api's `opr`-parameterised trait: `Qux OCIRC 5` for …
- Claim at the base: the code generator crashes on a call of the operator that an instance takes from an imported api's `opr`-parameterised trait: `Qux OCIRC 5` for `object Qux extends Baz[\OCIRC\]`, the api's `trait Baz[\opr OP\]` declaring `opr OP(self, y: ZZ32): ZZ32`
- Reproducer: `ProjectFortress/one_library_tests/OprParamImportedInstance.test`
- Notes now: fixed `211f87a30`; full text: history, R-1645
- The notes gained: fixed `211f87a30`; full text: history, R-1645; they lost: siblings: 1599, 1569, 1519. The checker accepts it since R-1599's repair, which it was refused by before. `fortress compile` on the one library at b05a9d4ab8 (program SkUse, api SkA): 'NullPointerException: Cannot invoke "...TypeConsIndex.staticParameters()" because "tst_tci" is null', at `CodeGen.forFunctionalRef` (`CodeGen.java:5588`), which looks the trait up in the component's own `typeCons...

## Row 1647, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a dotted method of no parameters beside one whose lone parameter has the type `Any` is not read by the Subtype Rule: `k(x: Any): String` beside `k(): ZZ32` in an object loads, though the call's argument `()` lies below `Any`; the compiled checker refuses the pair
- Reproducer: `ProjectFortress/tests/XXXReturnRuleDottedAnyBesideNullaryRefusedWalk.fss`
- Notes now: siblings: R-1577, R-1648. `OverloadedFunction.methodPairValid` leaves out a method of no parameters beside one of one, which two functions are read with (`acrossLengths`). Read too, it refused the library's `Box[\T\]` (`Library/FortressLibrary.fss:5436` at 23f5436ec4): after the desugarer walk cannot tell a field's getter `val()` and setter `val(param_val: T)`, which the checker reads as kinds apart (`OverloadingChecker.checkProvider`), from two methods. The checker's half: `tests/NullaryBesideLoneParameterRefused.fss`. Beside an inherited `m()`, which the Meet Rule refuses, `O.m()` runs either, from run to run; an `override m(x: Any): ()` there loads.
- The notes gained: R-1577, R-1648. `OverloadedFunction.methodPairValid` leaves out a method of no parameters beside one of one, which two functions are read with (`acrossLengths`). Read too, it refused the library's `Box[\T\]` (`Library/FortressLibrary.fss:5436` at 23f5436ec4): after the desugarer walk cannot tell a field's getter `val()` and setter `val(param_val: T)`, which the checker reads as kinds apart (`OverloadingChecker.checkProvider`), from two methods. The checker's half: `tests/NullaryBesideLoneParameterRefused.fss`. Beside an inherited `m()`, which the Meet Rule refuses, `O.m()` runs either, from run to run; an `override m(x: Any): ()` there loads.; they lost: 1577, 1648. `OverloadedFunction.acrossLengths` reads one parameter beside more only. Read beside none too, it refused `FortressLibrary`'s `Box[\T\]` (`Library/FortressLibrary.fss:5399`): after the desugarer walk cannot tell a field's getter `val()` and setter `val(param_val: T)`, which the checker reads as kinds apart (`OverloadingChecker.scala:644-650`), from two methods. The checker's half is...

## Row 1648, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a top-level function of no parameters beside one whose lone parameter has the type `Any` is not read by the Subtype Rule: `f(x: Any): …
- Claim at the base: under walk, a top-level function of no parameters beside one whose lone parameter has the type `Any` is not read by the Subtype Rule: `f(x: Any): String` beside `f(): ZZ32` loads and `f()` gives `7`, where the compiled checker refuses the pair
- Reproducer: `ProjectFortress/tests/ReturnRuleAnyBesideNullaryRefused.test`
- Notes now: fixed `c6cb96b66`; full text: history, R-1648
- The notes gained: fixed `c6cb96b66`; full text: history, R-1648; they lost: siblings: 1551, 1647. `OverloadedFunction.validOnDeclaredDomains` reads two top-level functions of different lengths by `acrossLengths`, which reads one parameter beside more only (`OverloadedFunction.java:1404`). Probe `f(x: Any): String = "any"`, `f(): ZZ32 = 7` (the `XXX` test's pair): walk prints `f() = 7`, `f(n) = any`; `FORTRESS_LIBRARY=one fortress typecheck`: 'For f, the return type of...

## Row 1650, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, an `override` whose one parameter has the type `Any` overrides no inherited method of another number of parameters: `override m(x: Any)` …
- Claim at the base: under walk, an `override` whose one parameter has the type `Any` overrides no inherited method of another number of parameters: `override m(x: Any)` over `m(a: ZZ32, b: ZZ32)` is refused at load, 'does not override any inherited declaration'; the compiled checker accepts it
- Reproducer: `ProjectFortress/tests/OverrideAnyBesideTwoParamsWalk.fss`
- Notes now: fixed `c6cb96b66`; full text: history, R-1650
- The notes gained: fixed `c6cb96b66`; full text: history, R-1650; they lost: siblings: 1577, 1652. An `override` overrides an inherited declaration whose parameter type is a strict subtype of its own, and a dotted call's `(ZZ32, ZZ32)` is one of `Any` (`basic/overloading.tex`, "Applicability to Dotted Method Calls"). `Constructor.overriddenBy` (`Constructor.java:1011` at 85e625dc40) passes over an inherited method of another length. Also at e95e207f4e. Since W4, `m(x: A...

## Row 1651, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: on both paths a dotted varargs method of two plain parameters beside one whose lone parameter has the type `Any` is not read by the Subtype Rule: …
- Claim at the base: on both paths a dotted varargs method of two plain parameters beside one whose lone parameter has the type `Any` is not read by the Subtype Rule: `m(x: Any): String` beside `m(a: ZZ32, b: ZZ32, xs: ZZ32...): ZZ32` in an object loads, and `O.m(n, n)` runs the second
- Reproducer: `ProjectFortress/tests/ReturnRuleDottedAnyBesideVarargsRefused.test`
- Notes now: fixed `c6cb96b66`; full text: history, R-1651
- The notes gained: fixed `c6cb96b66`; full text: history, R-1651; they lost: siblings: 1567, 1577, 1503. Walk: `OverloadedFunction.acrossLengths` reads no varargs method, so the top-level pair loads too, which the checker refuses. Checker: `checkOverloading` reads a varargs method beside a plain one at the plain one's own number of parameters alone (`OverloadingChecker.scala:995` at 2a2caa7d9d), one here, which two plain parameters never take, and `atOneParameter` leave...

## Row 1652, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: the code generator dies on an `override` whose one parameter has the type `Any` over an inherited method of two parameters, which the checker accepts: …
- Claim at the base: the code generator dies on an `override` whose one parameter has the type `Any` over an inherited method of two parameters, which the checker accepts: `override m(x: Any)` over `m(a: ZZ32, b: ZZ32)` stops the compile, 'IndexOutOfBoundsException: Index 1 out of bounds for length 1'
- Reproducer: `ProjectFortress/compiler_tests/OverrideAnyBesideTwoParamsCompiled.test`
- Notes now: fixed `c6cb96b66`; an override of or by a varargs method stays refused, R-1725; full text: history, R-1652
- The notes gained: fixed `c6cb96b66`; an override of or by a varargs method stays refused, R-1725; full text: history, R-1652; they lost: siblings: 1106, 1230, 1650. `CodeGen.generateForwardingFor` (`CodeGen.java:982`, from `dumpOverloadedMethodChaining`, `:2051`) forwards the inherited method's two parameters to the override's one, and `InstantiatingClassloader.pushParamsNotSelf` (`:933`) reads past its arguments. At e95e207f4e and 85e625dc40.

## Row 1653, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (tests).
- Claim: `tests/ArrayFactoryNumberTypes.fss:40` is ill-typed under the static rules: `b DOT b` for `b = array1[\ZZ32,2\]().fill(2)`, typed …
- Claim at the base: `tests/ArrayFactoryNumberTypes.fss:40` is ill-typed under the static rules: `b DOT b` for `b = array1[\ZZ32,2\]().fill(2)`, typed `Array1[\ZZ32,0,2\]`, names the library's `DOT`, declared over vectors and matrices, so the compiled checker refuses it where walk dispatches on the run-time `Vector`
- Reproducer: `ProjectFortress/tests/ArrayFactoryNumberTypes.fss`
- Notes now: fixed `61ab61cfa`; full text: history, R-1653
- The notes gained: fixed `61ab61cfa`; full text: history, R-1653; they lost: siblings: R-1276. `array1[\T, nat s0\]():Array1[\T,0,s0\]` (`Library/FortressLibrary.fsi:1958`) builds a `Vector` by a `typecase` at run time (F-229). Step 10 at 97e7d92a28, one library: 'Could not check call to operator DOT', each declaration 'not applicable to an argument of type (Array1[\ZZ32,0,2\], Array1[\ZZ32,0,2\])'. The line dates from a0f839ad7e2; the program stopped so on 2026-11-24 (...

## Row 1654, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library gap vs spec (library).
- Claim: `CMP` of an integer with a `QQ` second is refused where the `QQ` first is taken: `z CMP q` for `z: ZZ32` and `q: QQ`, while `q CMP z` and `z < q` …
- Claim at the base: `CMP` of an integer with a `QQ` second is refused where the `QQ` first is taken: `z CMP q` for `z: ZZ32` and `q: QQ`, while `q CMP z` and `z < q` answer; `QQ` alone of the ordered number types declares no `CMP` of its own
- Reproducer: `ProjectFortress/tests/RationalCmpIntegerFirst.fss`
- Notes now: fixed `d64982b2c`; full text: history, R-1654
- The notes gained: fixed `d64982b2c`; full text: history, R-1654; they lost: siblings: R-517. The specification's `QQ` declares `opr CMP(self, other: QQ): Comparison`, and each integer type coerces into `QQ`; the library's `QQ` inherits `StandardPartialOrder`'s (`Library/FortressLibrary.fsi:182`), whose `self` is the trait, into which no integer coerces. Walk on 2e96b6f9b0: 'Failed to find any matching overload, args = (5: ZZ32,QQ)'; the checker, one library: 'Could not...

## Row 1656, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled export check ignores the `where` clause of a method of an exported trait or object: a component's `abstract pick[\U\](x: U): U` satisfies …
- Claim at the base: the compiled export check ignores the `where` clause of a method of an exported trait or object: a component's `abstract pick[\U\](x: U): U` satisfies its api's `abstract pick[\U\](x: U): U where { U extends Mw }`
- Reproducer: `ProjectFortress/compiler_tests/XXXExportMethodWhereClause.test`
- Notes now: fixed `136a67f64`; a type alias in such a clause is R-1732; full text: history, R-1656
- The notes gained: fixed `136a67f64`; a type alias in such a clause is R-1732; full text: history, R-1656; they lost: siblings: 1593. The text satisfies an exported abstract method only by one with the same header. `ExportChecker.equalFnHeaders` binds each header's where clause and compares none (`scala_src/typechecker/ExportChecker.scala:964` at 2da8aa925c), as `equalTraitTypeHeaders` did before R-1593's fix; the expander also drops a method's where-clause alias from both declarations. Probe: api `ExpMethodWh...

## Row 1657, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled export check ignores the `where` clause of an entry of an exported trait's or object's extends clause: a component's `trait Cx[\E\] …
- Claim at the base: the compiled export check ignores the `where` clause of an entry of an exported trait's or object's extends clause: a component's `trait Cx[\E\] extends Base` satisfies its api's `trait Cx[\E\] extends Base where { E extends Base }`
- Reproducer: `ProjectFortress/compiler_tests/XXXExportTraitWhereClause.test`
- Notes now: fixed `136a67f64`; full text: history, R-1657
- The notes gained: fixed `136a67f64`; full text: history, R-1657; they lost: siblings: 1593. The text satisfies a trait or object declaration only by one with the same header, and its footnote lets only the order of the types in the extends clause differ. `ExportChecker.equalTraitTypeWheres` binds the entry's where clause and compares only its type (`scala_src/typechecker/ExportChecker.scala:1158` at 2da8aa925c). Probe: api `ExpExtendsWhere` with `trait Base end` and th...

## Row 1661, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: `=` of two equal numbers of different types is `false` on both paths where neither type coerces into the other, though a third type takes both: `i = …
- Claim at the base: `=` of two equal numbers of different types is `false` on both paths where neither type coerces into the other, though a third type takes both: `i = u` for `i: ZZ32 = 1` and `u: NN32 = 1`, beside `i <= u` `true` and `i CMP u` `EqualTo`
- Reproducer: `ProjectFortress/tests/NumberMixedEqualityWalk.fss`
- Notes now: fixed `82a6177fb`; full text: history, R-1661
- The notes gained: fixed `82a6177fb`; full text: history, R-1661; they lost: siblings: 1628. The curator's decision: the library's general `=` becomes generic, so a pair compares at the narrowest type that both convert into. At 386ad87512 the library declares a pair of `=` for each of its 41 coercions between number types; any other pair reaches `opr =(a:Any, b:Any) = a SEQV b` (`Library/FortressLibrary.fss:96`), `false` at two types. 15 pairs have a common type and no...

## Row 1662, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, two functional methods of one component with `self` at different places are not ordered: `pair(p, o)` with `pair(self, x: Object)` in `P` …
- Claim at the base: compiled, two functional methods of one component with `self` at different places are not ordered: `pair(p, o)` with `pair(self, x: Object)` in `P` and `pair(x: P, self)` in `R` runs `P`'s at an `R` held as an `Object`
- Reproducer: `ProjectFortress/compiler_tests/FunctionalMethodOverloadSelfPlaces.test`
- Notes now: fixed `75f4ac8e2`; full text: history, R-1662
- The notes gained: fixed `75f4ac8e2`; full text: history, R-1662; they lost: siblings: R-1307, R-573. At 8d28c2eb3a: compiled 'pair pair P', walk 'pair pair R'; `rap(z, a)` likewise. `OverloadingOracle.lteq(Functional, Functional)` (`scala_src/overloading/OverloadingOracle.scala:55-65`) appends each method's declaring trait to its domain, so two with `self` at different places compare as unrelated, and `OverloadSet.split` puts no order between their arms. With the trait...

## Row 1663, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a component's dispatch runs a generic declaration whose bound the value breaks: `name(q)` at `q: Shape = Square`, with `name[\T extends …
- Claim at the base: compiled, a component's dispatch runs a generic declaration whose bound the value breaks: `name(q)` at `q: Shape = Square`, with `name[\T extends Shape\](x: T)` beside `name[\U extends Round\](x: U)`, runs the one bounded by `Round`
- Reproducer: `ProjectFortress/compiler_tests/OverloadGenericArmBoundUnmet.test`
- Notes now: fixed `75f4ac8e2`; full text: history, R-1663
- The notes gained: fixed `75f4ac8e2`; full text: history, R-1663; they lost: siblings: R-537, R-1437. At 8d28c2eb3a: compiled 'name round\|round', walk 'name round\|shape', with no error. `OverloadSet.atTemplateParams` (`compiler/OverloadSet.java:1527`) reads the arm at the template's static parameters, by position, without asking whether they meet the arm's own bounds. Read at the values' types where they do not, the program and `compiler_tests/XXXOverloadTwoGenericBar...

## Row 1664, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a call whose set has one member alone of its number of parameters, an api's plain declaration that its component meets by a generic one, …
- Claim at the base: compiled, a call whose set has one member alone of its number of parameters, an api's plain declaration that its component meets by a generic one, dies: 'NoSuchMethodError: DfmFw.cv(S, S)'
- Reproducer: `ProjectFortress/compiler_tests/CrossComponentDispatchGenericCover.test`
- Notes now: fixed `75f4ac8e2`; full text: history, R-1664
- The notes gained: fixed `75f4ac8e2`; full text: history, R-1664; they lost: siblings: R-1332, R-1333, R-1310. At 8d28c2eb3a; walk prints 'forward cv generic'. The api declares `cv(x: S, y: S)` and `cv[\X extends Object\](x: X, y: X)`, its component the generic one, another api `cv(p: (V, V))`. `CodeGen.forwardToMember` (`compiler/codegen/CodeGen.java:10480`) asks `apiDeclarationAbove` alone, where an arm and a direct call ask `genericCoverAbove` too. Asked there, the p...

## Row 1667, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: a component's jar depends on what else its JVM checked, where a class name holds a type or size that the checker opened from a `comprises` clause: …
- Claim at the base: a component's jar depends on what else its JVM checked, where a class name holds a type or size that the checker opened from a `comprises` clause: against the one library, `List.jar` names `E#160` and `E#161` compiled after seven other components, and `E#22` and `E#23` compiled alone
- Reproducer: `ProjectFortress/src/com/sun/fortress/repository/ComponentStoreJUTest.java`
- Notes now: fixed `7ab68ae34`; test method `testTheNamesOfOpenedTypesFromOneCompileToTheNext`; full text: history, R-1667
- The notes gained: fixed `7ab68ae34`; test method `testTheNamesOfOpenedTypesFromOneCompileToTheNext`; full text: history, R-1667; they lost: siblings: 1488, 1430. At 386ad87512: one class differs, `List$AnyList$DefaultTraitMethods`, by the numbers alone; so do `OpenTypeChecker` and `OpenTypeWhereConstraintChecker` of `compiler_tests/`. `Formula.openedSizes` (`scala_src/typechecker/Formula.scala:148-149`) counts over the JVM. No run shows a program that behaves otherwise. Repair, tried: `patches/0002-opened-sizes-numbered-in-a-compon...

## Row 1668, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a compiled program's class file holds a part of its folder's name where the folder's path begins with the tree's own path text, as …
- Claim at the base: a compiled program's class file holds a part of its folder's name where the folder's path begins with the tree's own path text, as `/home/user/fortress-99mK` beside `/home/user/fortress`: the instance table of a generic function is named `_-99mKTupleStaticArgDispatchCompiled…table`
- Reproducer: `ProjectFortress/src/com/sun/fortress/compiler/codegen/SiblingFolderJUTest.java`
- Notes now: fixed `29a40812a`; test method `testAFolderBesideTheTreeWithItsNameAtTheStart`; full text: history, R-1668
- The notes gained: fixed `29a40812a`; test method `testAFolderBesideTheTreeWithItsNameAtTheStart`; full text: history, R-1668; they lost: siblings: 1488. At 386ad87512's code. `NodeFactory.terseSpan` (`nodes_util/NodeFactory.java:452-458`) writes `_` for the tree's path without asking for a `/` after it, so `Naming.withoutFolders` (`runtimeSystem/Naming.java:293-303`) does not know the rest for a folder. 54 of 405 programs of `compiler_tests/` got other jars from such a folder. No run shows a program that behaves otherwise. The p...

## Row 1673, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-BOUNDED. Class: implementation gap (checker).
- Claim: the compiled checker never finds two written types with a type parameter alike, the same text twice included, so `TypeSchemaAnalyzer.removeDuplicates`, which drops the duplicates from the type of a reference, keeps them
- Reproducer: none
- Notes: `syntacticEqGeneric` (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:274` at 80be5e7e54) instantiates each bound with the type's static arguments (`:301`); a bound declares no static parameter, so `staticInstantiation` answers `None` (`useful/STypesUtil.scala:752`). In a Scala program over `TypeParser.typeSchema`, `syntacticEq` of `[T]List[T]` with itself is `false`; `removeDuplicates` keeps 32 such types of 16 texts. By reading, `:278` answers a type with a lifted static parameter `false` too. No run shows a wrong result in a Fortress program.

## Row 1674, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a reference to an overloaded name with a generic declaration beside another argument, though a plain declaration has the parameter's arrow type: `beside(name, Ball)` stops with 'Unbound type: T', where `alone(name)` is accepted
- Reproducer: `XXXReferenceBesideArgument`
- Notes: siblings: R-1009. Older than the rung: its base refuses it in the same words. The check of a reference leaves out the types of its declarations (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala:448-456` at 80be5e7e54), but the type of a tuple of arguments holds them, and there the generic one's domain is read without its static parameters in scope (`:427`), by reading. Either order of the arguments and a method's call stop alike. Walk runs the test's program. Against the prelude. Workaround: pass a function of one declaration, which may be generic.

## Row 1675, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a method that a generic trait or object declares at its own static parameter never runs where a call reaches the object at a supertrait whose method is wider: `p.m(s)` at `p: P = Qs`, `s: Object = "s"` runs `P`'s `m(x: Object)`, not `Q[\T\]`'s `m(x: T)`
- Reproducer: ProjectFortress/compiler_tests/XXXMethodNarrowedAtTraitParameter.test
- Notes: siblings: R-1464, R-1307. At a45ec22ded and after the rung; walk runs `Q`'s. So too for an object `Bd[\T\](v: T) extends P` that declares `m(x: T)`. A functional method `m(self, x: T)` runs where one component declares it and the wider one, whose own dispatch holds it, and not across components: `STypesUtil.reachedOverloadings` leaves it to the receiver's dispatch (`receiverRuns`), which does not run it. Not traced.

## Row 1676, opened

- Section: 3. Traits, objects and components. Status: FIXED. Class: library bug (tests).
- Claim: `tests/InferCoercionRungK.fss:21` is ill-typed under the static rules: `sameAddK[\T extends Number\]` adds two `T` values, `a + b`, and `Number` …
- Reproducer: `ProjectFortress/tests/InferCoercionRungK.fss`
- Notes: fixed `d64982b2c`; full text: history, R-1676

## Row 1677, opened

- Section: 10. Strings, maps and printing. Status: FIXED. Class: library bug (library).
- Claim: `Library/String.fsi` declares no getter `avFlat` on the object `StringStats`, which `Library/String.fss:529` defines, so the compiled checker refuses …
- Reproducer: `ProjectFortress/tests/StringAvFlat.fss`
- Notes: fixed `d64982b2c`; full text: history, R-1677

## Row 1678, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: FIXED. Class: library bug (tests).
- Claim: `tests/ArrayElementAlgebra.fss:6` is ill-typed under the static rules: `shown(v: Any)` reads `v.asString` and `v.ilkName`, and `Any` declares no …
- Reproducer: `ProjectFortress/tests/ArrayElementAlgebra.fss`
- Notes: fixed `211f87a30`; full text: history, R-1678

## Row 1679, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path the void value written as the argument of a function whose one parameter has type `Any` stops the code generator: `f(())` for …
- Reproducer: `ProjectFortress/compiler_tests/VoidArgumentAtAnyCompiled.test`
- Notes: fixed `ff6e63686`; full text: history, R-1679

## Row 1680, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `ant compileAll` keeps the class files of a deleted Java or Scala source in `ProjectFortress/build`, so a test that reads every built class judges code that the tree no longer has, and passes or fails by the build's history
- Reproducer: none
- Notes: no step of `compileAll` removes a class without a source (`build.xml:808-860` at `68de004c44`). There, over a build of `a45ec22ded`, the 22 classes of 19 deleted sources stayed, and `ant testOnly -DtestPattern=MethodSizeJUTest` failed: "HygienicRenamer.walk is 11599 bytes of bytecode, more than 8000". After `ant clean` and `ant compileAll` it passed. `${build}` is on the compile class path (`build.xml:192-194`), so a source that still uses a deleted class should compile too (read, not run). Workaround: `ant clean` once, then `ant compileAll`, in each tree built before the deletion

## Row 1681, opened

- Section: 6. Integer arithmetic. Status: FIXED. Class: library gap vs spec (library).
- Claim: `DIVREM`, `DIVMOD` and `DIVIDES` of a narrower integer beside a wider one are refused on both paths where the wider first is taken: `i DIVREM n` for …
- Reproducer: `ProjectFortress/tests/DivRemNarrowerIntegerFirstWalk.fss`
- Notes: fixed `d64982b2c`; full text: history, R-1681

## Row 1682, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a functional method of a generic trait, called on an instance of a generic object beside an argument that must convert, stops with 'Ambiguous coercion': `k IN l` for `k: ZZ32` and a list or array `l` of `ZZ64`, and `7 IN l`; compiled, both are `true`
- Reproducer: `explorations/reviews/batch-43-review.md`
- Notes: siblings: R-1359. The program is `RevIn`, in the review's appendix. One declaration is enough: `has(k, Bag[\ZZ64\](n))` for `trait Holds[\T\] has(elt: T, self): Boolean = true end` and `object Bag[\T\](v: T) extends Holds[\T\] end`. The message lists each declaration twice, at the trait's instance and as the generic one instantiated; their domains are equal, so neither is more specific (`OverloadedFunction.java:3488-3496` at 5e3fcaed6d; read). `n IN l` for an `n: ZZ64` runs, and so does an object without static parameters. No gated test yet. Workaround: convert first, `k.asZZ64 IN l`, or bind the numeral, `m: ZZ64 = 7`.

## Row 1683, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `fortress compile` and `link` accept a compound component, `component Gary comprises { Ralph, Blargh } end`, exit 0 and write a class of 189 bytes with no code; its constituents are not compiled, nor looked for: `comprises { Nobody, Nowhere }` passes too
- Reproducer: `explorations/reviews/repository-harvest-2026-12-23/evidence/programs/link/Gary.fss`
- Notes: siblings: R-1225. At 54323c51ee (`evidence/linker.sh` of that study, 6): `run Gary` stops with `NoSuchMethodException: Gary.main()V`. With `export Executable` in it the compile stops, 'Undefined API in export clause: Executable': the parser takes imports and exports there (`parser/Compilation.rats:102`), the first pass drops them (`parser/import_collector/Compilation.rats:77-90`). `GraphRepository.addComponentComprisesDependencies` (`:353`, Eric Allen, 2009-09-01) would add the constituents; nothing calls it.

## Row 1684, opened

- Section: 3. Traits, objects and components. Status: FIXED. Class: implementation gap (tools).
- Claim: a program linked through the linker's table (`tlink alink Greeter Ralph`) loses its link when it is edited and linked again: `fortress link` exits 0 …
- Reproducer: `ProjectFortress/src/com/sun/fortress/repository/ComponentStoreJUTest.java`
- Notes: fixed `7ab68ae34`; test method `testAProgramLinkedToAnotherImplementationIsLinkedAgain`; full text: history, R-1684

## Row 1685, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: the linker renames an api to its component in the names of functions alone: with `tlink alink Colors Paint`, a program that uses an object or a trait of the api `Colors` links with exit 0 and stops at the run, `NoClassDefFoundError: Colors$Red`
- Reproducer: `explorations/reviews/repository-harvest-2026-12-23/evidence/programs/link/UsePaint.fss`
- Notes: siblings: R-320. At 54323c51ee (`evidence/linker.sh` of that study, 4). `ClassRewriter.rewrite` (`linker/ClassRewriter.java:160-216`) replaces a constant that is the api's name whole, `Colors`, and leaves those that begin with it or hold it: `Colors$Red`, `LColors$Red;`, `Colors$Color$DefaultTraitMethods`. A function's owner is the bare name, so functions link. Workaround: name the api after its component.

## Row 1686, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: FIXED. Class: implementation gap (checker).
- Claim: the compiled checker crashes at a dotted call of a method with an `opr` static parameter of its own, 'ClassCastException: TraitType cannot be cast to …
- Reproducer: `ProjectFortress/compiler_tests/GenericNarrowThroughLaterSupertrait.test`
- Notes: fixed `211f87a30`; full text: history, R-1686

## Row 1687, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a generic dotted method that a subtrait declares again with a narrower result and a wider bound, on a type parameter that no parameter's type names, dies, `AbstractMethodError`, where a call at the supertrait's type reaches an object that lists the subtrait after another trait
- Reproducer: `explorations/perf-probes/dying-programs/programs/BoundsApart.fss`
- Notes: siblings: R-1603. At 26837a83fe, against the prelude: `w.pick[\Sq\](1)` for `pick[\T extends Shape\](x: ZZ32): Wide` in `Wide` and `pick[\T extends Object\](x: ZZ32): Narrow` in `Narrow`, at `object Later extends { Other, Narrow }`. With `Narrow` first it runs; walk runs both. `CodeGen.parameterTypesAtInstance`, by which `laterSupertraitBridges` pairs two declarations, compares the bounds' text.

## Row 1688, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call at the supertrait's type runs a subtrait's generic dotted method outside its bound, in silence, where the subtrait narrows the bound of a type parameter that no parameter's type names: `w.pick[\String\](1)` runs `pick[\T extends Shape\](x: ZZ32): Narrow`
- Reproducer: `explorations/perf-probes/dying-programs/programs/BoundsNarrower.fss`
- Notes: siblings: R-1464. At 26837a83fe, against the prelude, `Wide` declaring `pick[\T extends Object\](x: ZZ32): Wide`: the supertrait's body is the only one that applies. So where the object lists `Narrow` first; where it lists it after another trait, the call dies, `AbstractMethodError`. Walk stops too, 'No matches for instantiation of method pick … a bound is not met'. Read: `CodeGen.dumpOverloadedMethodChaining` compares the two domains by the oracle, which reads no bound of a parameter that the domain does not name.

## Row 1689, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a call that opens a value to a type fails the JVM's verification: `inside(b)` for `b: AnyBox`, `trait AnyBox comprises Box[\E\] where [\E extends Shape\]`, `inside[\E extends Shape\](b: Box[\E\]): ZZ32`: 'VerifyError: … AnyBox … is not assignable to … Box⟦E#3⟧'
- Reproducer: `explorations/perf-probes/dying-programs/programs/ReceiverOpened.fss`
- Notes: siblings: R-1173, R-1369, R-1430. At 26837a83fe; walk runs it. The checker opens the variable at the call and gives it a fresh type; the code generator then names the callee's class at that type. At a size, such a call reads the size off the value when it runs (`CodeGen.openedSizeCall`), and there is no such reading for a type.

## Row 1690, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a `case` whose comparison runs the library's general `=` stops the code generator, for an object with no `=` of its own as for an `RR64` beside a `ZZ64`: `case x of n => 1 else => 2 end` gives 'Error trying to close method scope'; walk gives 2
- Reproducer: `explorations/reviews/equality-across-types-2026-12-23/CaseOfTwoTypes.fss`
- Notes: siblings: R-340, R-526. At 28bcf32b31, `FORTRESS_LIBRARY=one`: 'Caused by: java.lang.NegativeArraySizeException: -1', in ASM's `Frame.merge`. `if x = n` in its place compiles and runs, and so does a `case` at a type with its own `=`, also `ZZ64` beside `ZZ32`. The general `=` is generic since 82a6177fb4; the code before it was not run. No gated test yet. Workaround: write the `if`.

## Row 1691, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a `case` whose `=` takes no two values of those types, where the text asks for a static error: on the prelude `case x of n => 1 else => 2 end` for an `RR64` `x` and a `ZZ64` `n` passes the check, and the code generator dies, 'ClassCastException'; `x = n` is refused
- Reproducer: `explorations/reviews/equality-across-types-2026-12-23/CaseOfTwoTypes.fss`
- Notes: siblings: R-480. `checkOp` tries the operator with a checker that reports nothing and, where no declaration applies, returns it as it was (`impls/Functionals.scala:2971-2984`, at 28bcf32b31). The team's `compiler_tests/Compiled9.ai.fss`, `case 5#10 of … 1 => 1 …`, reads as such a program and is gated as passing the check, so a repair meets it. With the one library's general `=` every pair has a declaration, and nothing shows. No gated test yet.

## Row 1692, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a program that imports by name an operator that the library declares too never starts: `import PlusOf.{Foo, opr +}`, for a component's own `opr +(a: Foo, b: Foo): ZZ32`, leaves the loader in an endless loop with no message; with `import PlusOf.{...}` it prints 7, and compiled it prints 7
- Reproducer: `explorations/reviews/equality-across-types-2026-12-23/ImportOperatorByName.fss`
- Notes: siblings: R-1665. The fixed point of `Driver.evalComponent` (`interpreter/Driver.java:198-207`, at fa0f616657), seen in stack dumps of two programs. Read: `DesugarerVisitor.injectAtTopLevel` (`:438-458`) drops a name that two sources give differently into `excludedImportNames`; the import by name (`Driver.java:301`) and `injectLibraryTraits` (`:339-353`) put it back without looking there. A type's name does the same, `import OwnBoolean.{ Boolean }` beside the library's left out. An operator that the library lacks imports by name (`tests/CrossComponentDispatchWalk.fss`). No gated test yet: an endless load has no expected failure. Workaround: `{...}`.

## Row 1693, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts an object that leaves undefined an abstract field of an imported api's trait, and a read of it dies, `AbstractMethodError`: `object I extends R end` for the api's `trait R` declaring `y: ZZ32`; walk refuses the object at load, 'does not define an abstract method'
- Reproducer: `explorations/perf-probes/batch-44-trials/programs/FieldOfApiUser.fss`
- Notes: siblings: R-1641, the same for a trait of the object's own component, whose tried repair does not reach this one. At 26837a83fe, against the prelude. The api cannot say whether the field is defined: its component may give it by a getter with a body, which the object then inherits, as `FieldOfApiConcreteUser.fss` beside the program does on both paths. `AbstractMethodChecker.isAbstractFnDecl` treats a method of an api's trait without a body alike. Workaround: define the field in the object.

## Row 1694, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a numeral in a pair of one branch, beside a number of another type than `ZZ32` in the other branch's pair, dies where the pair is bound to names, 'NoClassDefFoundError: fortress/FortressLibrary$v': `(s, z) = if c then ("one", first) else ("two", 0) end` for `first: RR64`; walk runs it
- Reproducer: `explorations/coordinator/tools/link-check/programs/NumeralInBranchPair.fss`
- Notes: siblings: 1608, 1030. At f39d660f13, under either library; at `ZZ` alike, at `ZZ32` it runs. The binding calls the class of the coercion itself, `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])` of `RR64`, where other places of a numeral have the coercion's body compiled with the numbers put in. In that class `v` is a `ZZ`, and `CodeGen.isSizeInValuePosition` (`CodeGen.java:8364-8371`) takes a static parameter for a size only at `ZZ32`, so `v` is read as an object of the library's. The library's own `strToFloat` has the shape, at `ZZ32`. Workaround: name the numeral first, `zero: RR64 = 0`

## Row 1695, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a method of a trait that the trait's api does not declare has no body in an object of another component that lists the trait after another one: the trait's own component calls `s.secret()` on it and dies, `AbstractMethodError`; walk runs it, and so does an object that lists the trait first
- Reproducer: `explorations/coordinator/tools/link-check/programs/MethodNotInApi.fss`
- Notes: siblings: 1693. At f39d660f13, under either library. An object's class extends the class of the default methods of its first supertrait, which holds every method, and forwards those of the others (`CodeGen.dumpMethodChaining`), of which it knows what the api declares. In the one library, `isNaN` and `isInfinite` of `Integral` (at `NN32` and the other number types of `FortressBuiltin`), `region` of `Indexed` (at strings, booleans and ranges) and the subscript by `:` of `ZeroIndexed` (at strings) lack a body so; no program has been seen to call them. Workaround: declare the method in the api, or list the trait first

## Row 1696, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, an object that overloads a generic dotted method of another component's trait dies where a call must run the inherited one, 'NoClassDefFoundError: P$Base$DefaultTraitMethods': `m[\T\](x: Narrow[\T\])` in `object D extends Base`, `m[\T\](x: Wide[\T\])` in `Base`; walk runs it
- Reproducer: `explorations/coordinator/tools/link-check/programs/GenericOverloadOfImported.fss`
- Notes: siblings: 1464. At f39d660f13, under either library. The object's dispatch method names the inherited declaration's trait as one of the program's own component: `OverloadSet.generateClosureTableOwner` (`OverloadSet.java:2926-2938`) makes the class's name with the component being compiled. The object's own declaration runs. `Diag` of `explorations/run-c4/src/FlatArrays.fss` has such an arm for `Matrix`'s `mul`, in the classes `FlatArrays$Matrix$RTTIi` and `FlatArrays$Matrix[\16\]$DefaultTraitMethods`; its first arm takes every argument, so no call reaches it. Workaround: declare the wider method in the object too

## Row 1697, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a functional method whose result a subtrait narrows dies, `AbstractMethodError`, where a component that knows only the supertrait calls it on an object that lists the subtrait second: `mix(self, other: Colour): Pastel` in `Pastel`, on `object Second extends { Named, Pastel }`; walk runs it
- Reproducer: `explorations/coordinator/tools/link-check/programs/FunctionalNarrowed.fss`
- Notes: siblings: 1603, 1687, 1623. At f39d660f13, under either library. `CodeGen.laterSupertraitBridges` writes the bridge to the narrower result for dotted methods alone: it leaves out each method with `self` among its parameters (`CodeGen.java:1482-1484`). The same program with a dotted `mix` runs, and so does an object that lists `Pastel` first. In a component that sees `Pastel` too, the arm for `Pastel` is tried first, so the call runs. In the one library, `CMP` at `Char` and `INTERSECTION` at the ranges over pairs and triples lack the bridge so. Workaround: list the narrowing trait first

## Row 1698, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path with the compiler's prelude, a call of a generic method of `Boolean` dies as its class loads, `VerifyError`: `b.cond[\ZZ32\](fn () => 1, fn () => 2)` for `b: Boolean`; so for `generate`, `map`, `cross` and `mapReduce`; the one library runs it, and so does walk
- Reproducer: `explorations/coordinator/tools/link-check/programs/BooleanGenericMethod.fss`
- Notes: siblings: 365. At f39d660f13. 'Type fortress/CompilerBuiltin$Boolean is not assignable to com/sun/fortress/compiler/runtimeValues/FBoolean': the class of the method takes `self` as the prelude's trait class and calls `FBoolean.getValue` on it without a cast, for the `if self` of its body (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:974-988`). `cond` was run; the others are read in the class files, which the tool refuses alike. Goes with the prelude at the switch-over. Workaround: an `if`

## Row 1699, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: on both paths a quotient with a radix point that the numeral fold writes is refused at `QQ`: `q: QQ = 1.0/3.0`, and `g(1.0/3.0)` for `g(x: QQ)`, where `1.0/4.0`, which the fold writes as one numeral, converts to `1/4`
- Reproducer: `ProjectFortress/one_library_tests/XXXFoldedRadixQuotientAtQQ.test`
- Notes: siblings: R-1374, R-1452, R-1456. Walk's half: `ProjectFortress/tests/XXXFoldedRadixQuotientAtQQWalk.fss`, 'RHS expression type RR64 is not assignable to LHS type QQ'. The fold writes `1.0 / 3` (`compiler/desugarer/IntegerLiteralFoldingVisitor.java`, `written`), of type `RR64`, and the checker places a folded quotient anew at a float type alone (`scala_src/typechecker/STypeChecker.scala`, `foldedQuotientAt`). So beside a `QQ`, `pick(q, 1.0/3.0)` runs `pick(a: QQ, b: RR64)`, not `pick(a: QQ, b: QQ)`. Compiled against the one library. Workaround: write `1/3`. The program is right, the checker wrong (`Specification/basic/expressions/literals.tex:339-346`).

## Row 1700, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker takes or refuses a call by the order of an overloaded function's declarations: `give(hh, true)`, for `give[\T, U\](f: T -> U, y: U): U`, compiles where `hh(x: ZZ64): Boolean` stands before `hh(x: ZZ32): ZZ32`, and is refused where it stands after it
- Reproducer: `ProjectFortress/compiler_tests/XXXOverloadedFnValueBesideResult.test`
- Notes: siblings: R-1491. The refusal: 'fits the call's arguments at more than one instance, [\ZZ32, OR(ZZ32,Boolean)\] and [\ZZ64, Boolean\]'. The attempt by subtyping finds both. The attempt with coercion (`Functionals.checkApplicableWithCoercion`, `select`) takes the solver's first branch for the whole value, and holds only where that branch's result is `Boolean`. From five declarations on, the branch goes by hashes, the numbers of the inference variables: what the component declares before the call decides. The order must not decide; which verdict is right is open: one instance has no union, and the arrows give two. `OverloadedFnValueBesideResult.test` holds the other order.

## Row 1701, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses to bind two names to an expression whose results are tuples of numerals with unlike defaults at one position: `(a, b) = if c then (1, 2) else (3000000000, 4) end`, 'Right-hand side has type OR((NaturalNumeral[\1,10,1\], …'; walk gives each tuple its own defaults
- Reproducer: `ProjectFortress/compiler_tests/XXXNumeralTupleUnlikeDefaults.test`
- Notes: siblings: R-1608, R-1317, R-1694. The text: numerals in the branches take the narrowest default that holds them all, so 1 is a `ZZ64`; under walk it is a `ZZ32`. `Functionals.tupleJoin` (`scala_src/typechecker/impls/Functionals.scala:1511` at 23f5436ec4) gives each tuple its defaults and asks that the tuples then have one type. The defaults of the numerals at one position together (`numeralDefault`) would give it. With declared types, `(a, b): (ZZ64, ZZ32) = …`, the same `if` compiles and runs, which is the workaround.

## Row 1702, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled export check refuses an object whose field is `var x: ZZ32 = 1` or `x: ZZ32 := 1` where its api declares `settable x: ZZ32`, 'due to different field x', though the field has an implicit setter
- Reproducer: `ProjectFortress/compiler_tests/XXXExportSettableFieldByMutableField.test`
- Notes: siblings: 844. "A field declaration is satisfied by a (possibly implicit) getter and/or setter declaration, depending on whether the field is declared to be hidden and/or settable by the exported declaration"; a mutable field has a setter (`basic/objects.tex`, "Field Declarations"). `ExportChecker.equalLValue` compares the modifiers other than `var`, so `settable` differs from none, and `fieldByAccessors` looks for explicit accessors alone (`ExportChecker.scala:1264-1272`, `:1346-1356` at 04d3f8648b). Repair: read `NodeUtil.declaresSetter`. Workaround: write `settable` on the component's field too.

## Row 1703, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: both paths accept, in the body of a trait or object, a naked name of a getter that the type provides where a top-level variable or function has the name: beside a top-level `v: ZZ32 = 7`, `g(): ZZ32 = v` in `object O` with `getter v(): ZZ32 = 1` dies under walk, 'CastError', and compiled reads 7
- Reproducer: `ProjectFortress/tests/XXXGetterNamedNakedRefusedWalk.fss`
- Notes: siblings: 126, 1640. A getter is a dotted method declaration, which shadows there a top-level declaration, and the note in `basic/traits.tex`, "Method Declarations": "Getters must always be called with the special syntax: receiver.getterName". Without the top-level name both paths refuse, 'Variable v is not defined.' The same for an inherited getter or abstract field; there the compiled checker refuses wrongly, 'Function body has type ()->ZZ32'. Name binding keeps accessors out of scope, and so finds the top-level name (`ExprDisambiguator`, `extendWithMethods`). Workaround: `self.v`, or a free name.

## Row 1704, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, an assignment of `()` to an object's field from outside the object changes nothing: after `c.x := ()` for `object Cell(var x: Any)`, `c.x` holds its old value; so too where the `()` is a variable's or a call's value
- Reproducer: `ProjectFortress/tests/XXXFieldAssignedVoidWalk.fss`
- Notes: siblings: R-1360, R-1647. An assignment to a field calls its setter with the value. After the getter and setter desugaring a field `x` has the methods `x()` and `x(v)`, which walk cannot tell apart at an argument `()`, as rows 1360 and 1647 say; that the call runs the getter is read, not traced. An assignment inside the object, `x := ()`, stores the value. Compiled, `c.x` holds `()`. Workaround: a method of the object that assigns the field.

## Row 1705, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker does not let two numerals reach a declaration of one pair parameter, or of two parameters, beside one of a single parameter of type `Any`: `g(1, 2)` runs `g(p: Any)` beside `g(p: (NN32, NN32))`, and `h(1, 2)` runs `h(p: Any)` beside `h(a: NN32, b: NN32)`
- Reproducer: `ProjectFortress/compiler_tests/XXXNumeralPairBesideAnyCompiled.test`
- Notes: siblings: R-1558, R-1510. By the curator's rule for numerals at a call, a numeral reaches by its own coercion a declaration more specific than the one that its default fits, and a tuple coerces element by element; `(NN32, NN32)` lies strictly below `Any`. Until a compiled call could pass a tuple at a parameter of type `Any`, the code generator stopped at such a call and hid the choice. Under both libraries. Walk chooses the same, R-1558. Workaround: a typed value, `a: NN32 = 1`.

## Row 1706, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a parameter of type `()` that its body reads dies when the body runs, 'NoClassDefFoundError: Component$x', in a function and in a function expression: `same(x: ()): Any = x` called as `same(())`
- Reproducer: `ProjectFortress/compiler_tests/XXXVoidParameterReadCompiled.test`
- Notes: siblings: R-339. Under both libraries, also on 04d3f8648b. `CodeGen.addParams` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:4439` at 23f5436ec4) binds no variable for a lone parameter `()`, which takes no JVM parameter, so the name is read as a top-level variable's class. So dies `tests/singleArgInference.fss`, a list comprehension over a generator of `()`. By reading, a local variable of that name set to the void value mends it. Walk is right. Workaround: write `()` in the body.

## Row 1707, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a `throw` expression as an element of a tuple stops the compile, 'subtypeCompareTo(class ...BottomType class ...BottomType) is not implemented!': `t: Any = (throw Stop, k)`
- Reproducer: `ProjectFortress/compiler_tests/XXXThrowInTupleCompiled.test`
- Notes: siblings: R-761. `BottomType` is a subtype of every type, so the tuple expression is valid and throws. Under both libraries, also on 04d3f8648b. `NodeComparator` (`ProjectFortress/src/com/sun/fortress/nodes_util/NodeComparator.java`) has no comparison of two `BottomType`s, and `CodeGen.conditionallyCastParameter` asks for one at the element, whose type and whose place in the tuple are both `BottomType` (the Java trace). Walk throws. Workaround: `throw` in a statement of its own.

## Row 1708, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: compiled, a function over `Any` dies where it is passed at the type of a function of several parameters or of one tuple, `ClassCastException`: `atTwo(show)` for `show(x: Any): String` and `atTwo(f: (ZZ32, ZZ32) -> String)`
- Reproducer: `ProjectFortress/compiler_tests/XXXFunctionOverAnyAtPairArrowCompiled.test`
- Notes: siblings: R-851, R-1084. An arrow type is contravariant in its parameter type, so the call is valid; walk runs it. Under both libraries, also on 04d3f8648b. So dies a type parameter fixed at a pair: `app(kind, p)` for `app[\T\](f: T -> String, x: T)`. By reading: `castTo` of the pair's arrow class casts the closure to the arrow of two objects (`runtimeSystem/InstantiatingClassloader.java:1470` at 23f5436ec4), which a closure of one parameter does not implement; no wrapper makes the pair. At `() -> String`, `show` runs. Workaround: `fn (a: ZZ32, b: ZZ32): String => show(a, b)`.

## Row 1709, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, an object whose one value parameter has the type `()` dies when it is constructed, `VerifyError` in its constructor: `Holder(())` for `object Holder(v: ())`
- Reproducer: `ProjectFortress/compiler_tests/XXXObjectVoidValueParameterCompiled.test`
- Notes: siblings: R-1055, R-1706. 'Bad local variable type ... Holder.<init>()V @4: aload_1': the constructor's descriptor has no parameter for `()`, and its body reads one. Under both libraries, also on 04d3f8648b. Walk runs it. Workaround: a second value parameter, as `object Holder(v: (), n: ZZ32)`, which runs.

## Row 1710, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call of a dotted method with static parameters of its own, whose one parameter has the type `()`, dies, `ClassCastException`: `Teller.name[\ZZ32\](())` for `name[\T\](v: ()): String`
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericMethodVoidParameterCompiled.test`
- Notes: siblings: R-339, R-832. The method's closure takes the receiver and the `()`, and the call casts it to an arrow of the receiver alone: `CodeGen.genericMethodTakesOneParameter` answers no for the domain `()` (`compiler/codegen/CodeGen.java:9048` at 23f5436ec4). Under both libraries, also on 04d3f8648b. A method without parameters, and a generic function over `()`, run. Walk runs it. Workaround: write the method without the parameter.

## Row 1711, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator stops, 'Error trying to close method scope', where the results of a `typecase`, a `label` or a `try` have two types that convert into the declared type: `wide(x: Any, k: ZZ32, w: ZZ64): ZZ64 = typecase x of s: String => k; else => w end`
- Reproducer: `ProjectFortress/compiler_tests/XXXTypecaseClauseCoercedCompiled.test`
- Notes: siblings: R-340, R-1541. Either library; walk runs it, and an `if` compiles, since the checker converts each branch. The checker converts the union's value as one, and `desugarUnionCoercion` (`compiler/desugarer/CoercionDesugarer.scala:193-219` at 23f5436ec4) writes a `typecase` whose clauses are patterns of one name, which `CodeGen.forTypecase` reads as tuples of one element, with no `else`. Also with a numeral beside a `ZZ32` or a size. Also `label`, `try`, and an `if` of unlike pairs at declared types: `explorations/compile-ladder/rung-checker-accepts-what-dies/programs/LabelWide.fss`, `TryWide`, `UnlikeDeclared`. Workaround: convert in the clause, `do r: ZZ64 = k; r end`.

## Row 1712, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker takes `covariant` and `contravariant` on a static parameter of a function, a method or a type alias, where they mean nothing: `idy[\covariant T\](x: T): T = x` compiles and runs
- Reproducer: `explorations/compile-ladder/rung-checker-accepts-what-dies/programs/FnVariance.fss`
- Notes: siblings: R-404, R-1620, R-1621. The team gives the modifier to a trait's parameter alone (`Documentation/Specification/Prose/Language/types.tick:322-323`), and a method's parameters have bounds and no variance in `Papers/Variance/lang.tex:122-124`; `VarianceChecker`'s comment says that a function cannot have variance clauses. Nothing reads the mark, so no program goes wrong by it. An object's parameter is refused (`XXXObjectParameterVariance.test`). No line of the library, the tests or the demos has it there.

## Row 1713, opened

- Section: 7. Numerals, floats and comparisons. Status: CONTESTED. Class: implementation gap (checker).
- Claim: the compiled checker refuses to bind names without types to an expression whose results are tuples of unlike types that are no numerals alone: `(a, b) = if c then (n, k) else (k, n) end` for `n: ZZ64`, `k: ZZ32`, and `(n, 7)` beside `(7, n)`; walk runs both
- Reproducer: `explorations/compile-ladder/rung-checker-accepts-what-dies/programs/TypedTuplesUnlike.fss`
- Notes: siblings: R-1701, R-1317. 'Right-hand side has type OR((ZZ32, ZZ64),(ZZ64, ZZ32)), but left-hand side is a tuple of 2 variables.' Unsettled: the type of an `if` is the union of its blocks' types (`basic/expressions/if.tex`), a union of two tuple types is no tuple type, and no sentence says how names bind to it: each at the union of its position's types, or at the narrowest type that they convert into, as the branches of `if c then n else 7 end` meet at `ZZ64`. `(n, 7)` is `programs/NineBesideN.fss` beside it. Workaround: declared types for `(n, 7)`; for two typed pairs, which then meet R-1711, convert in the branch.

## Row 1714, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled path leaves the numerals of tuples among an argument's results at their own types where a type parameter takes them: `first(if k = 1 then (1, 2) else (3, 4) end)` for `first[\S, T\](p: (S, T)): S` stops the code generator, 'Error trying to close method scope'
- Reproducer: `ProjectFortress/compiler_tests/XXXNumeralTupleJoinAtTypeParameter.test`
- Notes: siblings: R-1608, R-1315. A type parameter that numerals alone fix takes their narrowest default; the checker gives `S` the union of the numerals' own types. `(a, b) = gen(if … end)` for `gen[\T\](x: T): T` is refused, 'Right-hand side has type OR((NaturalNumeral[\1,10,3\], …'. A `typecase` alike; walk runs both. `Functionals.preDefault` (`Functionals.scala:1730-1810` at 23f5436ec4) knows a numeral, a join of numerals and a written tuple, no join of tuples; the written `first((1, 2))` runs. Workaround: bind the argument first.

## Row 1715, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a pair out of an `if` whose branches are pairs of unlike element types, one below the other, dies where it is bound to names: `(a, n) = if k = 1 then (Disc, k) else (s, k) end` for `s: Shape`, `object Disc extends Shape`, 'IncompatibleClassChangeError'
- Reproducer: `ProjectFortress/compiler_tests/XXXTupleBranchesWiderElement.test`
- Notes: siblings: R-1713, R-1694, R-1622. Either library; walk runs it. The `if` has the wider pair's type, `(Shape, ZZ32)`, and the narrower branch makes a `ConcreteTuple⟦Disc,…⟧`, which is no `Tuple⟦Shape,…⟧` at run time. `q: (Shape, ZZ32) = p` for a `p: (Disc, ZZ32)` runs. With numerals, `(Disc, 1)` beside `(s, 2)`, the checker refuses the binding, since `Functionals.tupleJoin` asks for one type. Link test: `TupleBranchesWiderElementLink.test`. Workaround: `s1: Shape = Disc` first.

## Row 1716, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker checks an object's coercion without its conditional extensions' conditions: `coerce(y: Holder[\T\]) = Box[\T\](y.v.area())` in `object Box[\T extends Object\](a: ZZ32) extends { Sized[\T\] where { T extends Shape } }` is refused, 'No such method T.area.'; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXCondExtendCoercionCompiled.test`
- Notes: siblings: R-773, R-1633. A method with the same body compiles: the type's members are checked under `KindEnv.withExtendsConditions` (`scala_src/typechecker/impls/Decls.scala`, the trait's and the object's case), a lifted coercion under its own and its type's `where` clause alone (`STypesUtil.whereInside`). Climb batch 42d's rung Z4 left the conditions out, since a coercion checked under them would still apply where they fail, as R-773's member stays callable. The repair is one line in `whereInside`, best with 773's. Workaround: state the constraint in the object's own `where` clause.

## Row 1717, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a reference with written static arguments to a name of several generic declarations dies where it is passed at a parameter of an arrow type: `at5(pick[\2\])` for `pick[\nat n\](): ZZ32` beside `pick[\nat n\](x: ZZ32): ZZ32` and `at5(f: ZZ32 -> ZZ32)`; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXWrittenReferenceOverloadedGeneric.test`
- Notes: siblings: R-559, R-1009, R-1489, R-1632. The run dies, 'Unable to read serialized data for ... Intersection'. `CodeGen.forFnRef` names a generic reference's template by its overloading schema, here the intersection of the declarations' arrows; the branch without static arguments takes the declaration that the parameter's arrow type takes (`declarationReceivedAt`), this one does not. Where size conditions leave one declaration, it runs (R-1632). Bound to a variable, R-1489. Workaround: pass a function expression, `fn (x: ZZ32): ZZ32 => pick[\2\](x)`.

## Row 1718, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses to take apart a `typecase` clause's name bound at a tuple type over a pair that holds a conditional of two objects: `(s, n) = q` for `q: (Shape, ZZ32) =>` over `(if b then Sq else Ci end, 3)`, 'Right-hand side has type AND((Shape, ZZ32),(OR(Ci,Sq), ZZ32))'
- Reproducer: `ProjectFortress/compiler_tests/XXXTypecaseTupleNameOverUnion.test`
- Notes: siblings: R-367, R-559, R-1067. `Misc.met` gives a clause's name the lower of the clause's type and the selector's, but keeps the intersection where the selector's is a union, on which the checker finds no method. Taken element by element, the intersection of two tuple types would be the tuple `(Shape, ZZ32)`, each element with its own intersection. Refused on 04d3f8648b too; walk runs the test. Workaround: name the elements, `(s: Shape, n: ZZ32) =>`.

## Row 1719, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a function's result whose type is a strict subtype of its declared arrow or tuple type dies where the caller uses it, 'IncompatibleClassChangeError': `narrow(f: Any -> ZZ32): ZZ32 -> ZZ32 = f`, then `narrow(g)(1)`; `shapes(p: (Sq, ZZ32)): (Shape, ZZ32) = p`, then the tuple taken apart
- Reproducer: `ProjectFortress/compiler_tests/XXXResultAtSubtypeArrowReturned.test`
- Notes: siblings: R-1422, R-1637. A closure and a boxed tuple implement the interface of their own type alone. An argument, a declaration's first value and an assignment are cast to the place's type (`CodeGen.conditionallyCastParameter`), a body's value is not. Also an `if` whose arm has the narrower arrow type. A name of a function returned directly runs, since its closure is made at the declared type. The same on the base, at 04d3f8648b. Walk runs the test. Workaround: bind the value first, `r: ZZ32 -> ZZ32 = f`, and answer `r`.

## Row 1720, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `fill` on an immutable array of a static size dies, `NoSuchMethodError` at a closure's constructor: `immutableArray1[\ZZ32,2\]().fill(7)`; so `tests/VectorMatrixCastsWalk.fss` dies there
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryRunImmutableArrayFill.test`
- Notes: siblings: R-1602. The class of the function in `fill`'s loop (`Library/FortressLibrary.fss:2914` at 23f5436ec4) is a template over `T` and `s0` alone, where its field `self` has the type `ImmutableArray1[\T,b0,s0\]`, so `b0` stays in the constructor's descriptor. `CodeGen.getFreeVars` adds a captured variable's type to the template's parameters only where that type is itself a type variable. The functions at :3032 and :3036 have the same two parameters, not run. A program's own trait of this shape ran. The same on the base, at 04d3f8648b. Walk runs the test. Workaround: `tabulate(fn (i) => v)`.

## Row 1721, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a function that a field of an object's body holds cannot be applied in the object's methods: `g(3)` for `g: ZZ32 -> ZZ32 = fn (x: ZZ32): ZZ32 => x + 1`, 'Unexpected method value ... when invoking method'; one that a value parameter holds is applied
- Reproducer: `ProjectFortress/tests/XXXBodyFieldOfArrowTypeAppliedWalk.fss`
- Notes: siblings: R-91, R-1176. Walk reads the call as the method `g` of `self` and finds the field's value, no method (`interpreter/evaluator/values/DottedMethodApplication.java:114`). Compiled, the test's program runs. Workaround: bind the field first, `h = g`, then `h(3)`.

## Row 1722, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: on both paths a varargs declaration's expansion does not serve as the third declaration of a meet beside a generic one: `f[\T extends Sh\](a: T, b: Any)`, `f(a: Any, b: Sh)` and `f(xs: Sh...)` is refused by walk at load, and the compiled checker accepts it and refuses `f(Ci, Ci)` as ambiguous
- Reproducer: `ProjectFortress/tests/XXXVarargsMeetBesideGenericWalk.fss`
- Notes: siblings: R-1503, R-1505, R-1514. At two arguments the third is `f(Sh, Sh)`, the meet. Walk: `OverloadedFunction.overlapCoveredBy` leaves a varargs third out beside a generic, since a call's choice reads a varargs declaration beside a generic by its declared length (`moreSpecificDeclaration`, R-1505); the load stops with R-1503's `IndexOutOfBoundsException`. Checker: 'Ambiguous call to function f: ... (Ci, Ci)'. The same where both others are generic, or the varargs one alone (`compile-ladder/rung-walk-load-check-override-any/probes/`, `TwoGenericsBesideVarargsMeet`, `GenericVarargsMeet`). Workaround: declare `f(a: Sh, b: Sh)` too.

## Row 1723, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: on both paths a call whose arguments only one parameter of a varargs declaration's expansion takes, as one tuple, is refused: `f("a", "b")` for `f(x: Any, ys: ZZ32...)`, whose expansion to one argument, `f(x: Any)`, takes the pair
- Reproducer: `ProjectFortress/tests/XXXVarargsExpansionTakesPair.fss`
- Notes: siblings: R-1651. The section: "A declaration with a varargs parameter is applicable to a call if any one of the expanded declarations is applicable." Both paths read a varargs declaration at the call's own number of arguments alone: walk 'Unification error: Closure/Constructor for init param 2 (v:ZZ32) got arg "b" of type String', the checker '(Any, ZZ32...)->String is not applicable to an argument of type (String, String)'. So neither overloading check reads `f(x: Any, ys: ZZ32...): String` beside `f(a: String, b: String): ZZ32` by the Subtype Rule, and both run it.

## Row 1724, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the compiler reads an inherited method's varargs parameter as a plain one of its element type where it asks whether a type's own method replaces it: an object's own `m(x: ZZ32)` beside an inherited `m(xs: ZZ32...)` compiles, and its class fails verification
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryOwnMethodBesideVarargs.test`
- Notes: siblings: R-1086. `STypesUtil.paramToType` gives a varargs parameter its element type, so `providedAndOverridden` takes the two for equal parameter types: 'VerifyError: Operand stack underflow'. The overloading check then misses the inherited one: `m(x: Any)` and `m(xs: ZZ32...)` inherited by an object whose own `m()` and `m(x: ZZ32)` leave their overlap at two arguments open are accepted (`explorations/compile-ladder/rung-walk-load-check-override-any/probes/OwnMethodHidesVarargs.fss`). Walk runs the first program and refuses the second. Also at 04d3f8648b.

## Row 1725, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator refuses an override between a varargs method and one without the same varargs parameter: `override m(x: Any)` over `m(xs: ZZ32...)`, `override m(xs: Any...)` over `m(a: ZZ32, b: ZZ32)` or over `m(xs: ZZ32...)`, which the checker accepts and walk runs
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryVarargsOverridden.test`
- Notes: siblings: R-1086, R-1106, R-1230, R-1652. 'Can't compile an override of or by a varargs method yet, ...' (`CodeGen.checkOverrideCompilable`). A varargs parameter is one JVM parameter that holds the array of its arguments, which the override's bridge handed on as it is: at 04d3f8648b the first ran with the array in place of the value, silently, the second stopped the compile, 'Index 1 out of bounds for length 1', and the third died, 'IncompatibleClassChangeError'. A bridge must take the array apart into a tuple of its length, or make one. The same varargs parameter on both sides compiles. `tests/OverrideAnyBesideTwoParamsWalk.fss`, valid, stops at the first form.

## Row 1726, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call that two varargs functions take, at a number of arguments that no declaration of the name has as its own number of parameters, runs the less specific one or dies: `k(n, n, n)` runs `k(a: ZZ32, b: Any, xs: Any...)` beside `k(xs: ZZ32...)`
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryVarargsPairChoice.test`
- Notes: siblings: R-1506, R-1507. `CodeGen.partitionByArgCount` makes a dispatch method for each number of parameters that a declaration of the name has, a varargs one counted as one, and holds the expansions at those numbers alone; a call at another number calls the one declaration that the checker names. `h(n, n)` for `h(a: ZZ32, xs: Any...)` beside `h(a: ZZ32, b: ZZ32, xs: ZZ32...)` dies, 'NoSuchMethodError' (`explorations/compile-ladder/rung-walk-load-check-override-any/probes/VarargsPairNumbers.fss`). Also at 04d3f8648b. Walk runs the more specific one at each (`tests/VarargsExpansionsMeetThirdWalk.fss`).

## Row 1727, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk refuses at load an override with the return type `()` and one parameter of type `Any` over an inherited method of no parameters that writes no return type: `override m(x: Any): ()` over `m() = println("T")`, 'does not override any inherited declaration'
- Reproducer: `ProjectFortress/tests/XXXOverrideAnyOverUntypedNullaryWalk.fss`
- Notes: siblings: R-1360, R-1647, R-1650. The checker accepts the program and the compiled run is right. After the desugarer walk tells a setter and a getter from two methods by what they answer alone, and a declaration without a return type answers no known type, so the inherited one may be a getter (`Constructor.setterBesideGetter`). The cure is that of R-1360 and R-1647: the modifiers kept past the desugarer. Workaround: write `m(): ()`.

## Row 1728, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a functional method whose one parameter beside `self` has a tuple type replaces an inherited one of the tuple's elements: with `m(self, a: ZZ32, b: ZZ32)` in `T` and `m(self, p: (ZZ32, ZZ32))` in `O` below it, `m(O, 3, 3)` runs `O`'s
- Reproducer: `ProjectFortress/tests/XXXFunctionalPairBesideTwoParamsWalk.fss`
- Notes: siblings: R-1310. The call's argument type has three elements and the parameter type of `O`'s method two, so only `T`'s applies; the compiled run answers so. `SingleFcn.getNormalizedDomain` (`interpreter/evaluator/values/SingleFcn.java:53-61`) reads one tuple parameter as its elements for a functional method too, as is right for a dotted one, so the two have one signature. Also at 04d3f8648b.

## Row 1729, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call through the trait of a method that an override of one parameter of type `Any` overrides runs the override where the object's own narrower method of the overridden one's number of parameters takes the arguments too: `override m(x: Any)` beside `m(a: Ci, b: Ci)` in `O`
- Reproducer: `ProjectFortress/compiler_tests/XXXOverrideAnyBesideOwnNarrower.test`
- Notes: siblings: R-1310, R-1652. `t.m(c, c)` for `t: T = O`, `T`'s `m(a: Sh, b: Sh)` and `c: Sh = Ci`. The bridge from the overridden method (`CodeGen.tupleMakingBridge`) calls the override's name at one parameter, whose dispatch holds the methods of one parameter alone, R-1310's grouping; an override of two parameters there reaches the narrower one. Before the bridge the compile died (R-1652). Walk runs the narrower one. Workaround: write the override at two parameters too.

## Row 1730, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: a size parameter written where a type stands is not refused: `object Held[\nat q\](x: q) end` loads and type-checks, and `m(x: q)` in `trait A[\nat q\]` that an object extends at `A[\3\]` stops both paths, 'ClassCastException: IntBase cannot be cast to Type'
- Reproducer: `ProjectFortress/tests/XXXSizeParameterAsTypeRefused.fss`
- Notes: siblings: R-764, R-1570. `TypeDisambiguator.handleTypeName` answers a name that is a static parameter of any kind as a type variable (`hasTypeParam`), and `StaticTypeReplacer.forVarType` (`compiler/typechecker/StaticTypeReplacer.java:149`) then puts the size where a type stands. A `where` clause's size variable written so is refused, 'q is undefined.'. Workaround: none needed, the program is wrong.

## Row 1731, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a program that imports a type of its own api, with the library's type of that name left out of the import, gets the library's: `object Yes extends Boolean` beside `import OwnBooleanApi.{...}` stops at load, 'Attempt to extend object type Boolean'
- Reproducer: `ProjectFortress/tests/XXXImportedTypeNamedAsLibrarysWalk.fss`
- Notes: siblings: R-343, R-1692. `Driver.injectLibraryTraits` (`interpreter/Driver.java:339-353`) gives every component each name of the library, and reads no `except` clause; the two sources of the name then drop it (`DesugarerVisitor.injectAtTopLevel`), as in R-1692. Read, not tried. A type declared in the component itself is found. Compiled under the one library the program runs clean. Workaround: a free name, or the declaration in the component.

## Row 1732, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled export check does not see a type alias that the `where` clause of a method or of an extends clause's entry declares: a component's `abstract pick[\U\](x: U): U` satisfies its api's `abstract pick[\U\](x: L): U where { type L = U }`
- Reproducer: none
- Notes: siblings: R-1593, R-1656. The text satisfies an exported abstract method, and a trait or object, only by a declaration with the same header. `TypeAliasExpander.recurOnOptionOfWhereClause` (`compiler/TypeAliasExpander.java:239`) drops the alias from the api's clause and the component's before the check, but for a trait's or object's own clause, which `headerWhereClause` keeps. Probe: api `AliasMethod` with the method above in `trait P`, and `trait Q[\T\] extends Base[\T\] where { type L = T }`; its component writes both without the clause: `bin/fortress compile AliasMethod.fss` rc 0, no error. A function or a concrete method is satisfied by its types, where an alias changes nothing.

## Row 1733, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled export check refuses a component's trait whose extends, excludes or comprises clause lists the api's types in another order: `trait Below extends { B, A }` for `trait Below extends { A, B }`
- Reproducer: `ProjectFortress/compiler_tests/XXXExportHeaderOrder.test`
- Notes: The footnote on "the same header": the order of the modifiers, the clauses, and the types in these three clauses may differ. `ExportChecker.equalListTraitTypeWheres` and `equalListTypes`, for the other two, compare the lists place by place (`scala_src/typechecker/ExportChecker.scala:1112`, `:322`, `:1127` at 23f5436ec4). A `comprises` clause with `...` is compared by membership. The bounds of a static parameter and of a where constraint are compared by place too, also at a function, which the text satisfies by its parameter type: `f[\T extends { M2, M1 }\](x: T)` for `f[\T extends { M1, M2 }\](x: T)`. Workaround: write the api's order.

## Row 1734, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled export check refuses a component that exports a compound api, or an api and its constituent, where a header or a signature of the constituent names a type that it declares: `held(x: ZZ32): Held` beside `trait Held`
- Reproducer: `ProjectFortress/compiler_tests/XXXExportWholeOwnType.test`
- Notes: siblings: R-1605. The component's `Held` is qualified by one of the exported apis that hold it, the last that `component.exports()` gives (`compiler/disambiguator/TopLevelEnv.java:355`, `apiQualifyIfComponentExports`), and `ExportChecker.equalIds` compares the names of the apis, so the declaration does not match in the other: 'Missing declarations: {held(x:ZZ32):XXXExportWholeOwnTypePart.Held ...}'. The same on 04d3f8648b. No rule asks for one name: the two apis hold one declaration. Walk runs such a component (R-841). Workaround: export the constituent alone.

## Row 1735, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: compiled against the one library, a numeral in a tuple that a type parameter takes whole keeps its own type in the instance: `Cell((s, 7))` for `object Cell[\T\](x: T)` and a `String` `s` is no `Cell[\(String, ZZ32)\]`, which walk makes, and `Cell((1, 7))` no `Cell[\(ZZ32, ZZ32)\]`
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryPairWithNumeralInstance.test`
- Notes: siblings: R-1546, R-1669, R-1670. The text converts a numeral into its default at a type parameter without a bound, as in `Cell(3)`, a `Cell[\ZZ32\]`, which compiled is right. For the tuple the inferred argument holds the numeral's type: a call of `idT[\T\](x: T): T` at `(x, 7)` names its instance `Tuple⟦FRR64,NaturalNumeral⟦1,10,7⟧⟧`. So a `typecase` or an overload over the instance goes another way than under walk, with no error. The base 04d3f8648b does the same, by `fortress run`. Where the checker infers it is not traced. Workaround: bind the numeral first, `one: ZZ32 = 7`.

## Row 1736, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a numeral at a call of a function value is converted by the parameter types of the function that the value holds, not by those of its arrow type: for `f: (ZZ64, ZZ32) -> String` that holds `second(a: Any, b: Any)`, `f(n, 7)` for `n: ZZ64` hands on a `ZZ64` 7, where compiled it is a `ZZ32`
- Reproducer: `ProjectFortress/tests/XXXNumeralAtFunctionValueWalk.fss`
- Notes: siblings: R-1016, R-1083. A function value carries no arrow type under walk (`Fcn.received` instantiates a generic function alone), so `NonPrimitive.atValuesBeside` reads the function's own parameters. At `(ZZ64, Any) -> String` the 7 is a `ZZ64` too; at `(Any, Any) -> String` a value that is `parted[\Any, Any\]`, for `parted[\A, B\](a: A, b: B)`, gets a `ZZ32`, where the arrow type gives a `ZZ64`. Before climb batch 44 the first two were right and `(Any, Any)` over `second` was wrong. The reproducer passes compiled. Workaround: bind the numeral first, `k: ZZ32 = 7`.

## Row 1737, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker converts no whole quotient of integer numerals at an integer type: `n: ZZ64 = 14/2` is refused, and `n SEQV 14/2` is `false` for a `ZZ64` 7, the quotient staying a `QQ`; walk binds 7 and answers `true`
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryWholeQuotientAtInteger.test`
- Notes: siblings: R-1316, R-1374, R-1452. The text: where a place fixes a number type of the libraries, a constant is converted into it from its exact value. `foldedQuotientAt` and `roundedQuotientAt` (`scala_src/typechecker/STypeChecker.scala`) take a float type alone, and `readsNumerals` there, which the key of a kept choice rests on, says the same of the values, so a repair changes both. A parameter refuses too: '(ZZ64, ZZ64)->String is not applicable to an argument of type (ZZ64, QQ).' The base 04d3f8648b refuses the same; there `n SEQV 14/2` was `false` on both paths. `n = 14/2` is `true`. Workaround: write `7`, or `14 DIV 2`.

## Row 1738, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a call at `T` = `()` of a generic function without parameters beside one of the name with one parameter of type `T` is refused: `mk[\()\]()` for `mk[\T\]()` beside `mk[\T\](x: T)`, and so the library's `array1[\(), 2\]()`; the compiled path runs the first on both libraries
- Reproducer: `ProjectFortress/tests/XXXGenericNullaryBesideOneAtVoid.fss`
- Notes: siblings: R-339. The declared domains, `()` and `Any`, are valid, one inside the other, and the program loads. At the instance both parameter lists are `()`, and walk stops: 'Overloading of mk[\T\](x:T) ... and mk[\T\]() ... fails because their parameter lists have the same types', from the parameter-by-parameter check (`interpreter/evaluator/values/OverloadedFunction.java:747` at 04d3f8648b, read). `array[\()\](2)` stops so too, since `__arr1` calls `array1[\E,n\]()`.

## Row 1739, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: compiled against the prelude, a program whose component has the name of the one library's component `FlatString` dies where its own `object FlatString` is a static argument: `Box[\FlatString\](FlatString)`, 'VerifyError: … not assignable to … FJavaString'; under a free name it runs
- Reproducer: explorations/compile-ladder/rung-own-type-beside-runtime-class/programs/FlatString.fss
- Notes: siblings: R-878, R-1495. The class loader finds the class that carries a type's values by the component's name and the type's (`bl` in `runtimeSystem/Naming.java`, `:371` at 23f5436ec4), and its one table holds the one library's rows under the prelude too, where the program's component is another. The compiler's own table goes by the library in use (R-1495). Also on 04d3f8648b. Walk stops at the name (R-878). Workaround: another name for the component.

## Row 1740, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, an object runs a method that its supertrait has replaced, without an error: `object One[\E extends Object\] extends { Named, Seq[\E\] }` runs the `same` of `Seq`'s conditional parent, where `Seq` declares `same` again at the same parameter type; walk runs `Seq`'s
- Reproducer: `ProjectFortress/compiler_tests/XXXLaterSupertraitConditionalParent.test`
- Notes: siblings: R-774, R-1464. Either library, also on 04d3f8648b. With `same(o: Object)` in the parent the call overflows the stack. The object names `Seq` as a later supertrait, and its class forwards each declaration that no other replaces (`STypesUtil.allMethodsNotReplaced`, `STypesUtil.scala:2214` at f54c946765); there `Seq[\E\]` does not lie below its conditional parent, since the object's own `E` has no such bound. By reading, the mend: where a class is laid out, read a conditional parent as a parent at every instance, as the class is built. Link test: `LaterSupertraitConditionalParentLink.test`. Workaround: name `Seq` first, or bound the object's `E`.

## Row 1741, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a dotted method called through `trait AnyBox comprises { Box[\E\] } where [\E\]` runs `AnyBox`'s body, without an error, where `Box[\E\]` overloads it at `Box[\E\]` and the argument is one: `x.cat(y)` for two values of `Box[\ZZ32\]`; walk runs `Box`'s
- Reproducer: `ProjectFortress/compiler_tests/XXXComprisesWhereDottedOverload.test`
- Notes: siblings: R-1430. Either library, also on 04d3f8648b, at one result type or a narrower one. `Box`'s class gets no dispatch method: `CodeGen.dumpOverloadedMethodChaining` (`CodeGen.java:2215` at f54c946765) compares the domains as schemas over `E`, and `AnyBox` lies below `Box[\E\]` at some `E`, so `Box`'s `cat` counts as one that shadows. Right without the clause, for a functional method, whose top-level dispatch runs first, and where `Box` has a conditional parent, whose condition bounds `E` (`CondParentOverload`). By reading, the mend: inside the type its own static parameters are in scope and no longer the schema's (`MemberOracle`). Link test: `ComprisesWhereDottedOverloadLink.test`.

## Row 1742, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator refuses a dotted call of a generic method on a value of a type variable where only a trait at a `where`-clause variable declares the method: `u.same[\String\]("s")` in `object W[\U\](u: U) where [\nat n\]{U extends {X[\n\]}}`, with `same[\A\](a: A): A` in `X[\nat n\]`
- Reproducer: `ProjectFortress/compiler_tests/XXXWhereVariableBoundGenericMethod.test`
- Notes: siblings: R-867, R-869. 'Can't compile a call of a generic method that only a trait at a where-clause variable declares yet' (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `forMethodInvocation`). The call casts the method's closure to an arrow type that names the declaring trait, `X[\n\]`, and no template carries `n`; at 04d3f8648b the program links and dies, ClassCastException, 'O cannot be cast to class X?n?'. A method without static parameters runs, and so does a generic one that a supertype without the variable declares (`compiler_tests/WhereVariableBoundReceiverCompiled`). Workaround: declare the method in such a supertype.

## Row 1743, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call in an object's or trait's body whose static argument is a variable of the type's own `where` clause links and dies at load: `size(u)` for `size[\nat m\](x: X[\m\])` in `object W[\U\](u: U) where [\nat n\]{U extends {X[\n\]}}`, NumberFormatException, 'For input string: "n"'
- Reproducer: `ProjectFortress/compiler_tests/XXXWhereVariableStaticArgument.test`
- Notes: siblings: R-867, R-869. The call names the instance of `size` at the checker's static argument, the variable `n`, which the template of `W` does not carry, so the class loader reads the letter as a size (`ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java:229` at 7f970db527). The base, 04d3f8648b, dies there too, 'The static argument n is out of range for a nat parameter'. Link test: `WhereVariableStaticArgumentLink.test`. Walk refuses the object, R-869. Workaround: give the type the size as a static parameter of its own.

## Row 1744, opened (changed after the landing)

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: an abstract function declaration at the top level runs on neither path: `area(s: Shape): ZZ32` beside `area(s: Circle): ZZ32 = 3` and `area(s: Square): ZZ32 = 4`, for `trait Shape comprises { Circle, Square }`, stops walk and the code generator
- Reproducer: none
- Notes: Walk: '** bug! Function definition should have a body expression.' `bin/fortress compile`: 'Abstract function declarations are only supported in traits. node = area(s:Shape):ZZ32'. In a trait an abstract declaration works on both paths. Workaround: leave the abstract declaration out.

## Row 1745, opened (changed after the landing)

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: neither path checks the modifier `io`: a function without it calls one that has it, `plain(): () = say("x")` for `io say(s: String): () = println(s)`, and the program runs under walk and compiled, where the specification forbids the call
- Reproducer: none
- Notes: Both paths print the line. `println` itself carries no `io` in the library's api (`Library/FortressLibrary.fsi:2857`), so a check would refuse most programs until the library declares it.
