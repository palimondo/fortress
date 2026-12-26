<!-- The record-landing workflow's evidence of the gap ledger: each row that ad3f58c98..2109f3d16 opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- noted: 305, 314, 387, 846, 864, 1212, 1264, 1310, 1389, 1437, 1472, 1475, 1659, 1708, 1794
- closed as FIXED: 322, 365, 526, 537, 594, 724, 763, 764, 849, 865, 877, 883, 884, 885, 886, 1013, 1056, 1088, 1106, 1230, 1244, 1286, 1292, 1298, 1354, 1421, 1464, 1479, 1481, 1489, 1562, 1610, 1623, 1671, 1675, 1687, 1688, 1696, 1697, 1717, 1729, 1740, 1741, 1748, 1765, 1782, 1796, 1797
- rewritten: 368, 559, 845, 1086, 1228, 1257, 1420, 1430, 1480, 1483, 1574, 1669, 1689, 1690, 1695, 1724, 1754, 1791, 1792
- opened: 1800, 1801, 1802, 1803, 1804, 1805, 1806, 1807, 1808, 1809, 1810, 1811, 1812, 1813, 1814, 1815, 1816, 1817, 1818, 1819, 1820, 1821, 1822, 1823, 1824, 1825, 1826, 1827, 1828, 1829, 1830, 1831, 1832, 1833, 1834, 1835, 1836, 1837, 1838, 1839, 1840, 1841, 1842, 1843, 1844, 1845, 1846, 1847, 1848, 1849, 1850, 1851, 1852

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 305, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: library gap vs spec (prelude).
- Claim: the compiled path has no array type: `Array`, `Array1`/`2`/`3` and `Vector` are undefined and there is no generic `array[\T\]` constructor; the prelude ships only `ZZ32Vector` and `StringVector`
- Reproducer: `explorations/run-c4/src/FlatArrays.fss`
- Notes now: siblings: R-310. `fortress compile` of `explorations/run-c4/src/FlatArrays.fss` stops in DISAMBIGUATE (77 errors at `b176a4b79`), and so do three microGPT-shaped kernels, whose `SQRT`, `^` and `RR64` juxtaposition compile. `array[\RR64\](4)` gives `Function array is not defined.` No minimal shim: `FlatArrays` uses the array protocol, `NativeArray.fss` plus about 1,000 lines of `FortressLibrary` (R-310). `JavaArrayStore`, the type of the arrays' store, is undefined too: `tests/NativeHelperOwnOperationFormsWalk.fss`, valid, runs on the one library. Vectors: `CompilerBuiltin.fsi:563`, `:582`. Report `explorations/perf-probes/kernels/REPORT.md`. full text: history, R-305
- The notes gained: `b176a4b79`), and so do three microGPT-shaped kernels, whose `SQRT`, `^` and `RR64` juxtaposition compile. `array[\RR64\](4)` gives `Function array is not defined.` No minimal shim: `FlatArrays` uses the array protocol, `NativeArray.fss` plus about 1,000 lines of `FortressLibrary` (R-310). `JavaArrayStore`, the type of the arrays' store, is undefined too: `tests/NativeHelperOwnOperationFormsWalk.fss`, valid, runs on the one library.; they lost: `b176a4b79`: `Array is undefined.` 60, `Array3` 11, `Vector` 6), and so do three microGPT-shaped kernels, whose `SQRT`, `^` and `RR64` juxtaposition compile. `array[\RR64\](4)` gives `Function array is not defined.` No minimal shim: `FlatArrays` uses the array protocol (`fill`, `map`, `ivmap`, `t()`, `get`/`put`/`init0`/`replica`, `import NatReflect`), `NativeArray.fss` plus about 1,000 lines o...

## Row 314, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (prelude).
- Claim: the compiled path's prelude lacks the specification's comparing `assert(x: Any, y: Any, failMsg: Any...)` and its `deny`, declaring them only at `ZZ32`, `String` and `Character`, so a call such as `assert(3 IN C, true, "...")` is refused: `Could not check call to function assert`
- Reproducer: none
- Notes now: siblings: R-604. `Library/CompilerLibrary.fsi:45-58` declare `assert` at `(ZZ32, ZZ32)` and `(String, String)`, with or without a message, and at `(Character, Character, String)`, and `deny` at the three-argument shapes; a `(Boolean, Boolean, String)` call, a pair of objects or a second message value is refused, as in the team's four `objectCC_*mutVar*` tests. So is `tests/XXXNativeHelperWiderResultWalk.fss`, valid, which compares a `Number`; it runs on the one library. The `Any` form cannot be copied: `opr ===` over `Any` compares boxes, and a varargs parameter's use is refused there (R-604). Workaround: `assert(3 IN C, "...")` (`:36`). full text: history, R-314
- The notes gained: tests. So is `tests/XXXNativeHelperWiderResultWalk.fss`, valid, which compares a `Number`; it runs on the one library.; they lost: tests (`explorations/compile-ladder/baseline-2026-09-19/ladder.tsv:315-318`).

## Row 322, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: an `atomic do … end` block, a `try … catch` or a `label` block as a call's argument after the first, where the arguments run in order, produces a …
- Claim at the base: an `atomic do … end` block, a `try … catch` or a `label` block as a call's argument after the first, where the arguments run in order, produces a class that fails verification on the compiled path: `VerifyError`, the stack's size at a branch target
- Reproducer: `ProjectFortress/compiler_tests/AtomicBlockLaterArgument.test`
- Notes now: fixed `d53c2829b`; full text: history, R-322
- The notes gained: fixed `d53c2829b`;; they lost: siblings: R-526. `CodeGen.forAtomicBlock`, `forTry` and `forLabel` branch from a handler, which clears the operand stack, to a label reached with the earlier arguments on it, so each needs an empty stack. `two(k, atomic do … end)`, `two(k, try boomVal(k) catch e Boom => e.code end)` and `two(k, label out … end out)` fail when the class loads. So does a generic call's first argument, `idt(label...

## Row 365, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a function with no declared return type whose body is an `if` of two object types fails at class load on the compiled path: `pick(b: Boolean) = if b …
- Claim at the base: a function with no declared return type whose body is an `if` of two object types fails at class load on the compiled path: `pick(b: Boolean) = if b then Box(1) else Pt(2) end` compiles and dies with `VerifyError: Bad return type`
- Reproducer: `ProjectFortress/compiler_tests/UnionReturn.test`
- Notes now: fixed `1af6cf137`; full text: history, R-365
- The notes gained: fixed `1af6cf137`;; they lost: siblings: R-367, R-695. The method descriptor returns the union class `Union⟦Pt,Box⟧` (`NamingCzar.jvmTypeDesc`'s `forUnionType`), while `areturn` has `java/lang/Object` on the stack. A function expression dies so too, in its class's `apply`: `g = fn (n: ZZ32) => if flag(n) then Lo else Hi end`, called as `g(5)` (`explorations/perf-probes/names/programs/UnionClosure.fss`, run at c9d43626d0); on...

## Row 368, rewritten (claim, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the compiled path refuses a whole imported Java class if a public method has a parameter or result type that no Fortress type maps: the import, or the wrapper's generator where the type is a class of the helper's package
- Claim at the base: the compiled path refuses a whole imported Java class if a public method has a parameter or result type that no Fortress type maps: the import where the type is of another Java package, as `java.lang.Class` or `java.util.List`, the native-wrapper generator where it is a class of the helper's package
- Reproducer: `ProjectFortress/compiler_tests/XXXJavaImportBesideOtherPackage.test`
- Notes now: siblings: R-895, R-874, R-1250. A public method over the helper class itself fails the wrapper, 'No Fortress type (yet) for foreign Java type descriptor …' (`XXXJavaImportOwnClassType.test`); one over `Class<?>` fails the import, 'Attempt to import an API not in the repository: java.lang'; one over a `byte`, a `short` or, under the one library, an `int[]`, too (`one_library_tests/XXXJavaImportArrayOneLibrary.test`). A `builtinPrimitive` binding beside such a method passes the checker and stops there with a Java stack trace: `systemOps.getProperty` under the one library (`explorations/perf-probes/native-node/programs/UnmappedNeighbour.fss`). Workaround: a mappable signature.
- The notes gained: A public method over the helper class itself fails the wrapper, 'No Fortress type (yet) for foreign Java type descriptor …' (`XXXJavaImportOwnClassType.test`); one over `Class<?>` fails the import, 'Attempt to import an API not in the repository: java.lang'; one over a `byte`, a `short` or, under the one library, an `int[]`, too (`one_library_tests/XXXJavaImportArrayOneLibrary.test`). A `builtinPrimitive` binding beside such a method passes the checker and stops there with a Java stack trace: `systemOps.getProperty` under the one library (`explorations/perf-probes/native-node/programs/UnmappedNeighbour.fss`). Workaround:; they lost: `FortressMethodAdapter.visitMethod` skips a private method, not a package-private one. A public method over the helper class itself fails the wrapper, 'No Fortress type (yet) for foreign Java type descriptor ...', which names the method and its class (`toImplFFFF`; `compiler_tests/XXXJavaImportOwnClassType.test`); one over `Class<?>`, `java.util.List<?>` or `java.io.File` fails the import first...

## Row 387, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under `walk`, a body whose return type is declared is not converted by coercion: `r(): Wide = NarrowOf(3)` returns the `NarrowOf`, and `r().big` ends the run with "Cannot find definition for method", where the compiled run converts and answers `3`
- Reproducer: `ProjectFortress/tests/XXXCoercionReturnRungC.fss`
- Notes now: siblings: R-153. The team switched the interpreter's return check off: `if (true \|\| t.typeMatch(x)) return x;` (`interpreter/evaluator/values/Simple_fcn.java:45` at c124c6b65), so a return converts nothing, `retR64(x: RR32): RR64 = x` as `(k, k)` at `(ZZ64, ZZ64)`. A numeral at a declared return type converts there. By the triage's answer to review-queue items 34 and 461, walk's `ZZ64` for a size of 2^31 or more read as a value is this row's, where a size read as a value is a `ZZ32` that raises `IntegerOverflow`: `tests/NatBigSizeWalk.fss` asserts the `ZZ64`. Workaround: write the value at the declared type (`1.0 headDim`). full text: history, R-387
- The notes gained: nothing, `retR64(x: RR32): RR64 = x` as `(k, k)` at `(ZZ64, ZZ64)`. A numeral at a declared return type converts there.; they lost: nothing: `retR64(x: RR32): RR64 = x` answers `1.5 : RR32`. A numeral at a declared return type converts there (`ProjectFortress/tests/ZZOneGetterWalk.fss`).

## Row 526, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a `try` expression used as an operand or call argument after another value, `"a" \|\| (try f() catch e InvalidRange => "c" end)`, …
- Claim at the base: on the compiled path a `try` expression used as an operand or call argument after another value, `"a" \|\| (try f() catch e InvalidRange => "c" end)`, compiles and then fails verification at load, 'Inconsistent stackmap frames'
- Reproducer: `ProjectFortress/compiler_tests/TryOperandRungE.test`
- Notes now: fixed `d53c2829b`; full text: history, R-526
- The notes gained: fixed `d53c2829b`;; they lost: siblings: R-322. By reading, consistent with the verifier: `CodeGen.forTry` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:2478`) emits the handler inline and the JVM clears the operand stack at a handler, so the value pushed before the `try` is gone on the `catch` path, which reaches the join with one value where the normal path has two. Also for a `try` that throws nothi...

## Row 537, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a call over generic declarations none of which is less specific than every other dies at its overload class, 'Unable to read serialized …
- Claim at the base: compiled, a call over generic declarations none of which is less specific than every other dies at its overload class, 'Unable to read serialized data': `sort[\P extends A\](x: ListI[\P\])` beside `sort[\Q extends B\](x: ListI[\Q\])` and `sort[\R extends { A, B }\](x: ListI[\R\])`
- Reproducer: `ProjectFortress/compiler_tests/GenericBoundsMeet.test`
- Notes now: fixed `0336ea678`; full text: history, R-537
- The notes gained: fixed `0336ea678`; full text: history, R-537; they lost: siblings: 413. The checker accepts the set, and the program links. The set has no principal member, so the call names its template at the members' intersection schema (`CodeGen.genericTemplate`, `compiler/codegen/CodeGen.java`), and the run finds no class of that name. The value `f[\A, B\]` of `tests/XXXGenericOverload2.fss`, a set of two, ends so too. A call whose set has a generic principal m...

## Row 559, rewritten (claim, notes) (changed after the landing)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: on the compiled path a generic declaration or a tuple at an intersection type dies when the run reads the type's descriptor, 'Unable to read serialized data for Intersection⟦⟧', and the checker gives such an instance by six routes
- Claim at the base: on the compiled path a generic declaration or a tuple at an intersection type dies loading its instance, 'Unable to read serialized data for Intersection⟦⟧', and the checker gives such an instance by six routes
- Reproducer: `ProjectFortress/compiler_tests/XXXCoverageReturnInferred.test`
- Notes now: siblings: R-448, R-616, R-1067. `MethodInstantiater.rttiReference` has a case for a union, none for an intersection. Route 1, a bare parameter: `pass[\X\](x: X): X` on `choose(m)`. 2, a bound and an unrelated expected trait (`XXXInferBoundMeetsExpectedTrait`). 3, an overloaded name passed to `idy[\X\]`, or in a tuple that no tuple type receives: `x: Any = (over, k)`. 4, a function expression so typed (`XXXIntersectionClosureResult`), or a generic function's result (`XXXIntersectionResultGeneric`). 5, two arrow arguments' meet, `tag2(fa, fb)`. 6, a tuple of a `typecase` clause's name (`XXXTypecaseNameTupleIntersection`; in branches refused, `XXXTypecaseNameTupleBranches`).
- The notes gained: `MethodInstantiater.rttiReference` has a case for a union, none for an intersection. Route 1, a bare parameter: `pass[\X\](x: X): X` on `choose(m)`. 2, a bound and an unrelated expected trait (`XXXInferBoundMeetsExpectedTrait`). 3, an overloaded name passed to `idy[\X\]`, or in a tuple that no tuple type receives: `x: Any = (over, k)`. 4, a function expression so typed (`XXXIntersectionClosureResult`), or a generic function's result (`XXXIntersectionResultGeneric`). 5, two arrow arguments' meet, `tag2(fa, fb)`. 6, a tuple of a `typecase` clause's name (`XXXTypecaseNameTupleIntersection`; in branches refused, `XXXTypecaseNameTupleBranches`).; they lost: No class for one. Route 1, an intersection fixes a bare parameter: `pass[\X\](x: X): X` on `choose(m)`. 2, a bound meets an unrelated expected trait (`XXXInferBoundMeetsExpectedTrait`). 3, an overloaded function passed to `idy[\X\]`. 4, a function expression so typed (`XXXIntersectionClosureResult`). 5, two arrow arguments' meet, `tag2(fa, fb)` (`explorations/reviews/jvm-name-collisions-2026-12...

## Row 594, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a generic functional method whose `self` parameter is not the first dies at run time with `NoSuchMethodError`, where the same method with …
- Claim at the base: compiled, a generic functional method whose `self` parameter is not the first dies at run time with `NoSuchMethodError`, where the same method with `self` first runs
- Reproducer: `ProjectFortress/compiler_tests/GenericFunctionalMethodSelfSecond.test`
- Notes now: fixed `0336ea678`; full text: history, R-594
- The notes gained: fixed `0336ea678`; full text: history, R-594; they lost: siblings: R-724, R-1402. In a plain `trait Shape`, `tag[\R extends Any\](x: R, self): R = x`, with `object Ci extends Shape end`, `tag("t", Ci)` compiles, links and dies: 'NoSuchMethodError: ... XXXGenericFunctionalMethodSelfSecond$Shape.\=tag⟦1⟧⟦Arrow⟦CompilerBuiltin%Object,AnyType%Any⟧⟧(long, java.lang.String)', also at 79a7ac53aa, which names a generic type's functional method's closure at t...

## Row 724, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: the code generator stops on an object, or a trait that an object extends, that overloads a functional method with a static parameter of its own beside …
- Claim at the base: the code generator stops on an object, or a trait that an object extends, that overloads a functional method with a static parameter of its own beside a plain one of the same name: `ClassCastException: FunctionalMethod cannot be cast to Method` in `OverloadSet.getFunctionToCall`
- Reproducer: `ProjectFortress/compiler_tests/GenericFunctionalMethodBesidePlain.test`
- Notes now: fixed `b8a0323de`; full text: history, R-724
- The notes gained: fixed `b8a0323de`; full text: history, R-724; they lost: siblings: R-723, R-594, R-565, R-779, R-780. `OverloadSet$ForTraitOrObject.getFunctionToCall` casts the member to `Method` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2786` at dc5a8bd2c), as do `functionName`, `generateClosureTableName` and `generateClosureTableOwner`, and `makeTypeStructure` to `DeclaredMethod` (`:1359`). Converted as a `FunctionalMethod`, the arm stops at...

## Row 763, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path, a value whose type has a `bool` static argument does not run: `unflagTrue(Flag[\true\](8))`, for `unflagTrue(f: Flag[\true\])` …
- Claim at the base: on the compiled path, a value whose type has a `bool` static argument does not run: `unflagTrue(Flag[\true\](8))`, for `unflagTrue(f: Flag[\true\])` and `object Flag[\bool b\](v: ZZ32)`, compiles and stops at run time, 'NoClassDefFoundError: true$RTTIc'
- Reproducer: `ProjectFortress/compiler_tests/BoolStaticArgRun.test`
- Notes now: fixed `b8a0323de`; the test's plain form in c2b0374e03; full text: history, R-763
- The notes gained: fixed `b8a0323de`; the test's plain form in c2b0374e03; full text: history, R-763; they lost: siblings: R-406, R-761, R-764. The instance `Flag[\true\]` names `true` as a class, where a size takes its descriptor from `RTTIsize.of`. The same in a method's parameter type and at a generic function's written `[\true\]`, `unflagF[\true\](Flag[\true\](7))`. Not traced further. Walk runs the test's program.

## Row 764, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a method's own `bool` parameter written at the call, `O.unflag[\true\](Flag[\true\](7))`, and a receiver's, `f.isOn()` for `f: …
- Claim at the base: compiled, a method's own `bool` parameter written at the call, `O.unflag[\true\](Flag[\true\](7))`, and a receiver's, `f.isOn()` for `f: Flag[\true\]`, stop when the program runs, 'NoClassDefFoundError: true$RTTIc'
- Reproducer: `ProjectFortress/compiler_tests/BoolStaticArgMethodWritten.test`
- Notes now: fixed `b8a0323de`; the test's plain form in c2b0374e03; full text: history, R-764
- The notes gained: fixed `b8a0323de`; the test's plain form in c2b0374e03; full text: history, R-764; they lost: siblings: R-307, R-761, R-763. The checker's half is repaired: `FnNameInfo.boundsFor` lets a `bool` parameter stand for itself, so both calls are checked and compiled (`BoolStaticArgMethodWrittenLink.test`). What is left is R-763's cause, a value's type that has a `bool` argument. The receiver's case: `explorations/compile-ladder/plan-42/probes/type-aliases/AliasBoolParam.fss`, on the one libra...

## Row 845, rewritten (claim, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a component that writes `import java` of a `nativeHelpers` method does not run: a call of the imported name ends with a Java `NullPointerException`, 'Cannot invoke "…Applicable.stringName()" because "this.a" is null', after walk prints a line for each method of the helper's class
- Claim at the base: under walk, a component that writes `import java` of a `nativeHelpers` method does not run: a call of the imported name ends with `InterpreterBug` 'Non-top-level reference to imported com.sun.fortress.nativeHelpers.simpleIntArith.intLT', after walk prints a line for each method of the helper's class
- Reproducer: none
- Notes now: siblings: R-368. `interpreter/env/ClosureMaker.java` makes a `NativeFn` for the method (it prints the lines too, 61 for `simpleIntArith`), and nothing gives it its declaration, which `NonPrimitive.fixupArgCount` asks for (`interpreter/evaluator/values/NonPrimitive.java:392`). The Java types are read at the one library's (`compiler/NativeTypes.java`, `importRow`). No library, test or demo component under walk writes one. Command: `bin/fortress` on a program holding `import java com.sun.fortress.nativeHelpers.{simpleIntArith.intLT => jLT}` and `println(jLT(1, 2))`; rc 1. Workaround, the library's form: a `builtinPrimitive` body naming the helper.
- The notes gained: siblings: R-368. `interpreter/env/ClosureMaker.java` makes a `NativeFn` for the method (it prints the lines too, 61 for `simpleIntArith`), and nothing gives it its declaration, which `NonPrimitive.fixupArgCount` asks for (`interpreter/evaluator/values/NonPrimitive.java:392`). The Java types are read at the one library's (`compiler/NativeTypes.java`, `importRow`).; they lost: Gap 3 of `perf-probes/prelude/natives-shape.md`, section 1: `bug` at `interpreter/evaluator/BaseEnv.java:535-537`; the printed lines are `interpreter/env/ClosureMaker.java:99`, 55 for `simpleIntArith`. The foreign-type reading in walk's world (`compiler/NamingCzar.java:369-372`) passes gap 1, 'FortressBuiltin.ZZ32 is undefined.'.

## Row 846, noted (changed after the landing)

- Section: 10. Strings, maps and printing. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a native that a program binds over `String` to a glue class receives a non-flat string's type text, not its characters: `env(name: String, d: String)` bound to `StringPrim$GetEnvironment` answers `String` at an unset name and a string made by `\|\|`
- Reproducer: `ProjectFortress/tests/NativeGlueNonFlatStringWalk.fss`
- Notes now: siblings: R-877, R-897. `StringPrim$PrintlnWithThread` receives the same text. The glue's `SS2B` and `S2V` (`interpreter/glue/prim/Util.java`) take `v.getString()`, which `FObject.getString` answers with `type().toString()`, a string object's text being `String` (`interpreter/evaluator/types/FTraitOrObject.java`, `toString`); `NativeApp` hands a glue class walk's values as they come (`interpreter/glue/NativeApp.java`). A helper over a Java `String` is not touched: bound in a method of the trait `String`, or at a `String` parameter, it is refused at load. Workaround: flatten first, or bind over `FlatString`. full text: history, R-846
- The notes gained: `SS2B` and `S2V` (`interpreter/glue/prim/Util.java`) take `v.getString()`, which `FObject.getString` answers with `type().toString()`, a string object's text being `String` (`interpreter/evaluator/types/FTraitOrObject.java`, `toString`); `NativeApp` hands a glue class walk's values as they come (`interpreter/glue/NativeApp.java`). A helper over a Java `String` is not touched: bound in a method of the trait `String`, or at a `String` parameter, it is refused at load.; they lost: `Util.SS2B` and `S2V` take `v.getString()` (`interpreter/glue/prim/Util.java:254`, `:286`), which `FObject.getString` answers with `type().toString()` (`interpreter/evaluator/values/FObject.java:33-35`), a string object's text being `String` (`interpreter/evaluator/types/FTraitOrObject.java:184-193`); `NativeApp` hands a glue class walk's values as they come (`interpreter/glue/NativeApp.java:17...

## Row 849, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: on the compiled path, a `builtinPrimitive` string naming a `nativeHelpers` helper in a declaration with a varargs parameter is not rewritten into a …
- Claim at the base: on the compiled path, a `builtinPrimitive` string naming a `nativeHelpers` helper in a declaration with a varargs parameter is not rewritten into a call of the helper: `sumOf(a:ZZ32...):ZZ32` bound to `simpleIntArith.intOverflowingAdd` stops 'Variable builtinPrimitive is not defined.'
- Reproducer: `ProjectFortress/compiler_tests/XXXNativeHelperVarargsCompiled.test`
- Notes now: fixed `d51a5be51`; refused with its reason: no Java type carries a varargs parameter's array; full text: history, R-849
- The notes gained: fixed `d51a5be51`; refused with its reason: no Java type carries a varargs parameter's array; full text: history, R-849; they lost: siblings: R-865, R-884. `BuiltinPrimitiveRewriter.fn` returns such a declaration unchanged (`ProjectFortress/src/com/sun/fortress/compiler/BuiltinPrimitiveRewriter.java:117`, at c124c6b65), as its class comment says (`:30-31`); the revised comment of `builtinPrimitive` has the compiler rewrite every such body (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:14-29`), as P-58 does for every b...

## Row 864, noted (changed after the landing)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a `builtinPrimitive` helper bound in a dotted method of a generic trait or object that no Java type carries is refused only where an instance's method is made, not at load: a program that makes no instance loads and runs, and one that makes one stops there
- Reproducer: `ProjectFortress/tests/NativeHelperUncarriedSelfGenericObjectWalk.fss`
- Notes now: siblings: R-847. The check of `self` (`interpreter/glue/StaticNativeApp.java:189-193`, at c124c6b65) runs where a closure is made; an instance's dotted methods get theirs when the instance is made (`interpreter/evaluator/values/MethodClosure.java:36`). So too a generic function that is not overloaded, at its instance, and a local function, at its block. `println("before"); println(Box[\ZZ32\](3).len())` prints 'before', then stops: 'no Java type carries Box, the type of self.', an `InterpreterBug`. A generic trait's functional method and a method with static parameters of its own are refused at load. Fix: check a generic type's helper bindings where it is declared.
- The notes gained: So too a generic function that is not overloaded, at its instance, and a local function, at its block.; they lost: The reproducer asserts the load: a program with no instance prints 'loaded'.

## Row 865, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: on the compiled path, a `builtinPrimitive` string naming a helper in a local function is not rewritten into a helper call: `g(x: ZZ32): ZZ32` bound to …
- Claim at the base: on the compiled path, a `builtinPrimitive` string naming a helper in a local function is not rewritten into a helper call: `g(x: ZZ32): ZZ32` bound to `simpleIntArith.intNeg` in a block stops 'Variable builtinPrimitive is not defined.', where walk answers `g(4)` -4
- Reproducer: `ProjectFortress/compiler_tests/NativeHelperLocalFunctionCompiled.test`
- Notes now: fixed `d51a5be51`; full text: history, R-865
- The notes gained: fixed `d51a5be51`; full text: history, R-865; they lost: siblings: R-849, R-884. `BuiltinPrimitiveRewriter.rewrite` reaches a component's declarations (`ProjectFortress/src/com/sun/fortress/compiler/BuiltinPrimitiveRewriter.java:59`) and, through `decl`, its traits' and objects' members only (`:75-87`, at c124c6b65), never a body's local declarations; `builtinPrimitive`'s comment has the compiler rewrite the body (`ProjectFortress/LibraryBuiltin/Fort...

## Row 877, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a `builtinPrimitive` helper binding with a parameter declared at a program's own type named `FlatString` or `JavaString` loads, and its …
- Claim at the base: under walk, a `builtinPrimitive` helper binding with a parameter declared at a program's own type named `FlatString` or `JavaString` loads, and its call passes the type's name: `slen(x: FlatString): ZZ32` bound to `simpleConcatenate.nativeStrlen`, beside `object FlatString end`, answers 10
- Reproducer: `ProjectFortress/tests/NativeHelperOwnFlatStringWalk.fss`
- Notes now: fixed `d51a5be51`; both halves: also NativeHelperOwnFlatStringResultWalk, NativeHelperOwnJavaStringWalk, NativeHelperOwnZZ8ResultWalk and NativeHelperOwnZZ8SelfWalk; full text: history, R-877
- The notes gained: fixed `d51a5be51`; both halves: also NativeHelperOwnFlatStringResultWalk, NativeHelperOwnJavaStringWalk, NativeHelperOwnZZ8ResultWalk and NativeHelperOwnZZ8SelfWalk; full text: history, R-877; they lost: siblings: R-847, R-846. `StaticNativeApp.javaFor` carries a parameter's declared type by its name, `FlatString` and `JavaString` in `String` (`interpreter/glue/StaticNativeApp.java:67`, at 5657631793); `unbox` takes `v.getString()` (`:290`), which `FObject.getString` answers with the type's name (`interpreter/evaluator/values/FObject.java:33-35`). `bin/fortress` on the program of `explorations/...

## Row 883, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: design limit (parser).
- Claim: on the compiled path, a component whose text names a `nativeHelpers` helper is parsed whole three times for one compile, each time with its pre-parse, …
- Claim at the base: on the compiled path, a component whose text names a `nativeHelpers` helper is parsed whole three times for one compile, each time with its pre-parse, where a component without one is parsed whole once
- Reproducer: none
- Notes now: fixed `d51a5be51`; no program observes it; the parse of the whole component for its imports (Parser.importCollector) is deleted, and nothing rewrites a component after its one parse; full text: history, R-883
- The notes gained: fixed `d51a5be51`; no program observes it; the parse of the whole component for its imports (Parser.importCollector) is deleted, and nothing rewrites a component after its one parse; full text: history, R-883; they lost: For such a file `Parser.importCollector` parses the whole component, its `builtinPrimitive` bodies rewritten (`compiler/Parser.java:157-159`). `GraphRepository.readCUFor` calls it once for a source's content in a JVM and keeps the result, `macroParse` calls it again (`compiler/Parser.java:117`) and then parses the file (`compiler/Parser.java:132`). An instrumented copy of `Parser` printing each...

## Row 884, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: on the compiled path, a `builtinPrimitive` helper string in a component that imports a grammar is not rewritten into a helper call: with row 289's …
- Claim at the base: on the compiled path, a `builtinPrimitive` helper string in a component that imports a grammar is not rewritten into a helper call: with row 289's shims, `f(x: ZZ32): ZZ32` bound to `simpleIntArith.intNeg` beside `import TwiceP.{...}` stops 'Variable builtinPrimitive is not defined.'
- Reproducer: `ProjectFortress/one_library_tests/GrammarNativeHelperUse.test`
- Notes now: fixed `d51a5be51`; full text: history, R-884
- The notes gained: fixed `d51a5be51`; full text: history, R-884; they lost: siblings: 849, 865, 288. `Parser.macroParse` parses such a component with `parseWithGrammars` (`ProjectFortress/src/com/sun/fortress/compiler/Parser.java:135`, `:262-285`), which applies no `BuiltinPrimitiveRewriter.rewrite`, unlike `parseFileConvertExn` (`:329`). Without the shims, row 288's wall stops the compile first, so no gated test reaches it. The shims are `git show fc89ee7a5^:explorati...

## Row 885, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: on the compiled path, a binding over `NN32`, `NN64` or `Char` to a helper with two methods of one name and arity gets no transfer, and the checker …
- Claim at the base: on the compiled path, a binding over `NN32`, `NN64` or `Char` to a helper with two methods of one name and arity gets no transfer, and the checker refuses it: `bazN(n: NN32): JavaString` on `simpleOverload.baz`, 'ZZ32->JavaString is not applicable to an argument of type NN32.', walk prints 'baz -1'
- Reproducer: `ProjectFortress/compiler_tests/NativeHelperOverloadedNN32Compiled.test`
- Notes now: fixed `d51a5be51`; full text: history, R-885
- The notes gained: fixed `d51a5be51`; full text: history, R-885; they lost: siblings: R-849. The transfers are composed only where `BuiltinPrimitiveRewriter.soleMethod` finds one method (`ProjectFortress/src/com/sun/fortress/compiler/BuiltinPrimitiveRewriter.java:135-145`, `:196-206`); `simpleOverload.baz` takes a `String` or an `int`. Walk takes the overload whose Java types carry the declared types. The same declaration over `ZZ32` compiles (`NativeHelperBindingCompi...

## Row 886, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: on the compiled path, the natives' rewrite reads a declared type by its simple name, so a program's own trait `Char` takes the library's character …
- Claim at the base: on the compiled path, the natives' rewrite reads a declared type by its simple name, so a program's own trait `Char` takes the library's character transfer, and the checker refuses the binding by the transfer
- Reproducer: `ProjectFortress/compiler_tests/XXXNativeHelperOwnCharCompiled.test`
- Notes now: fixed `d51a5be51`; full text: history, R-886
- The notes gained: fixed `d51a5be51`; full text: history, R-886; they lost: siblings: R-885. `BuiltinPrimitiveRewriter.simpleName` reads a trait type's name only (`ProjectFortress/src/com/sun/fortress/compiler/BuiltinPrimitiveRewriter.java:169-173`, at 046c410c43); `transfer` matches `Char` or `Character` (`:186-188`). `code(c: Char): ZZ32` at `simpleIntArith.intNeg`: 'Character->ZZ32 is not applicable to an argument of type Char.' A refusal is right, as no Java type c...

## Row 1013, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a functional method of a generic trait named as a value inside the trait and passed at an arrow type links and dies at run time with …
- Claim at the base: compiled, a functional method of a generic trait named as a value inside the trait and passed at an arrow type links and dies at run time with `NoSuchMethodError`: `useFm(fm, self, x)` in `trait Tr[\T extends Object\]` for `fm(self, x: T): ZZ32`
- Reproducer: `ProjectFortress/compiler_tests/FunctionalMethodValueGenericTraitCompiled.test`
- Notes now: fixed `0336ea678`; full text: history, R-1013
- The notes gained: fixed `0336ea678`; full text: history, R-1013; they lost: siblings: R-594, R-643, R-448. The checker accepts the call: the method's arrow type carries the trait's static parameter as a lifted one, which the trait's kind environment binds (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:323`). The run, on db352c1776 and at e5c519a425: "NoSuchMethodError: 'FZZ32 X.fm(X$Tr[FZZ32], FZZ32)'", the class names shortened here. Walk wa...

## Row 1056, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a generic operator whose one parameter has its type parameter's type, applied to a tuple, compiles and dies at the call, …
- Claim at the base: on the compiled path a generic operator whose one parameter has its type parameter's type, applied to a tuple, compiles and dies at the call, `NoSuchMethodError`: `pr!!` for `opr (x: T)!![\T\] : T = x`, `pr = (1, 2)`; walk gives the pair
- Reproducer: `ProjectFortress/compiler_tests/GenericOperatorTupleOperandCompiled.test`
- Notes now: fixed `3bd6f4a7a`; full text: history, R-1056
- The notes gained: fixed `3bd6f4a7a`; full text: history, R-1056; they lost: siblings: R-819, R-832, R-339. The call passes the pair's elements (`CodeGen.forOpExpr`, rung T) to `the_function(FZZ32, FZZ32)` of the instance class `postfix !!⟦Tuple⟦FZZ32,FZZ32⟧⟧`, which has no such method; the class loader makes the twin of the elements only for a method that is not static (`runtimeSystem/Instantiater.java:131`). On the base 647163a9c4 the compile stopped instead, 'Negativ...

## Row 1086, rewritten (claim, reproducer, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator refuses a varargs method of a trait or object beside another of its name with as many parameters, where some arguments can fit both: 'Can't compile a varargs method beside another of its name with as many parameters yet'
- Claim at the base: the code generator stops with `OptionUnwrapException` on a varargs method of a trait or object beside another of its name with as many parameters: its dispatch method does not read it by the expansion rule
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryVarargsMethodOverlap.test`
- Notes now: siblings: R-624, R-1724, R-1792. `ClassPlan.varargsBesideAnother`, which counts each generic method as one that some arguments can fit too. A dispatch would have to choose between an argument and an array of arguments, which no arm tests yet. Where no arguments fit both, the type compiles and runs (`one_library_tests/OneLibraryVarargsMethodOverloaded`). Walk runs the method form. The generic function form fails at another site, its own row. Workaround: give the varargs declaration its own name. full text: history, R-1086
- The notes gained: R-624, R-1724, R-1792. `ClassPlan.varargsBesideAnother`, which counts each generic method as one that some arguments can fit too. A dispatch would have to choose between an argument and an array of arguments, which no arm tests yet. Where no arguments fit both, the type compiles and runs (`one_library_tests/OneLibraryVarargsMethodOverloaded`).; they lost: R-624. `CodeGen.partitionByArgCount` expands only a top-level varargs function without static parameters (`OverloadSet.VarargsExpansion.expands`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:222`), and `partitionByMethodArgCount` none; the unexpanded method reaches `OverloadSet.overloadedParamType` (`:918`), which unwraps the varargs parameter's absent declared type.

## Row 1088, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: the code generator stops at a call at an assumption of a generic trait of a method whose parameter has the trait's type parameter, as `stamp(Q asif …
- Claim at the base: the code generator stops at a call at an assumption of a generic trait of a method whose parameter has the trait's type parameter, as `stamp(Q asif Tagged[\String\], s asif String)` for `stamp(self, x: T)` in `Tagged[\T\]`: 'Can't find the body that Tagged[\String\] gives stamp at ...'
- Reproducer: `ProjectFortress/compiler_tests/AsIfGenericTraitParamCompiled.test`
- Notes now: fixed `0336ea678`; full text: history, R-1088
- The notes gained: fixed `0336ea678`; full text: history, R-1088; they lost: siblings: R-818, R-940. So too a dotted call, `(Q asif Tagged[\String\]).seal(s asif String)`; a method whose parameters do not name `T` compiles. `emitBodyGivenBy` (`CodeGen.java:7291-7316`) finds the body, whose signature differs from the call's; not traced further. The base stops so at a local trait; at an imported api's generic trait it ran the object's override, and since rung R's `hasBody...

## Row 1106, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: the code generator refuses the modifier `override` in a generic trait or object where the override's parameter types or the overridden declaration's …
- Claim at the base: the code generator refuses the modifier `override` in a generic trait or object where the override's parameter types or the overridden declaration's name a static parameter, which walk runs
- Reproducer: `ProjectFortress/compiler_tests/OverrideOverStaticParameterCompiled.test`
- Notes now: fixed `b8a0323de`; full text: history, R-1106
- The notes gained: fixed `b8a0323de`; full text: history, R-1106; they lost: siblings: R-650. `checkOverrideCompilable` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1204-1213` at c5c2bd6d7a) stops: 'Can't compile an override in a trait or object with static parameters, ...'. At an instance that makes the two parameter types equal, as `G[\Any\]` over `A[\T\]`'s `f(x: T)`, the class held the bridge and the override under one signature: 'ClassFormat...

## Row 1212, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: two generic declarations of one name whose type parameters share a name and have different bounds stop code generation on a duplicate jar entry for the arms' arrow class: `name[\T extends Shape\](x: T)` beside `name[\T extends Round\](x: T)`
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericBoundsSharedNameCompiled.test`
- Notes now: siblings: R-1813. 'java.util.zip.ZipException: duplicate entry: ...$name⟦⟧✉$\=✚Arrow⟦T,...String⟧'. The arms' classes are named by the name, an empty static-parameter part and the generic arrow, which names `T` and not its bound, at the definition (`Entry.templateData`) and at the arm (`compiler/OverloadSet.java`, `generateCall`). With the second parameter renamed `U` the program compiles and runs (`compiler_tests/OverloadTwoGenericBare`). The checker accepts the set, also with the bounds as `where` conditions (`compiler_tests/WhereBoundOverloadCompiled`).
- The notes gained: R-1813. 'java.util.zip.ZipException: duplicate entry: ...$name⟦⟧✉$\=✚Arrow⟦T,...String⟧'. The arms' classes are named by the name, an empty static-parameter part and the generic arrow, which names `T` and not its bound, at the definition (`Entry.templateData`); they lost: R-537. 'java.util.zip.ZipException: duplicate entry: ...$name⟦⟧✉$\=✚Arrow⟦T,...String⟧'. The arms' classes are named by the name, an empty static-parameter part and the generic arrow, which names `T` and not its bound, at the definition (`compiler/codegen/CodeGen.java`, `nonCollidingClosureName`)

## Row 1228, rewritten (claim, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator refuses a varargs function with static parameters beside another declaration of its name with as many parameters: its dispatch method does not read it by the expansion rule
- Claim at the base: the code generator stops with `OptionUnwrapException` on a varargs function with static parameters beside another of its name with as many parameters: its dispatch method does not read it by the expansion rule
- Reproducer: ProjectFortress/one_library_tests/XXXOneLibraryVarargsGenericOverloaded.test
- Notes now: siblings: R-624, R-1086. "Can't compile a varargs declaration with static parameters yet beside another declaration of its name of as many parameters", by `OverloadSet.writeDispatch`. `CodeGen.partitionByArgCount` expands only a top-level varargs function without static parameters (`OverloadSet.VarargsExpansion.expands`); without the refusal, the dispatch method for the unexpanded one is a class that the JVM refuses. Walk refuses the form at load. The method form is R-1086. Workaround: give the varargs declaration its own name.
- The notes gained: "Can't compile a varargs declaration with static parameters yet beside another declaration of its name of as many parameters", by `OverloadSet.writeDispatch`. `CodeGen.partitionByArgCount` expands only a top-level varargs function without static parameters (`OverloadSet.VarargsExpansion.expands`); without the refusal, the dispatch method for the unexpanded one is a class that the JVM refuses.; they lost: `CodeGen.partitionByArgCount` expands only a top-level varargs function without static parameters (`OverloadSet.VarargsExpansion.expands`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:222`); the unexpanded generic function reaches `OverloadSet.sParamTaggedTypeFromParam` (`:912`), which unwraps the varargs parameter's absent declared type.

## Row 1230, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: the code generator refuses an override of or by a method with static parameters of its own, as `override f[\U\](x: U)` over `f(x: ZZ32)`, which walk …
- Claim at the base: the code generator refuses an override of or by a method with static parameters of its own, as `override f[\U\](x: U)` over `f(x: ZZ32)`, which walk runs
- Reproducer: `ProjectFortress/compiler_tests/OverrideGenericMethodCompiled.test`
- Notes now: fixed `b8a0323de`; full text: history, R-1230
- The notes gained: fixed `b8a0323de`; full text: history, R-1230; they lost: siblings: R-650. `checkOverrideCompilable` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1204-1213` at c5c2bd6d7a) stops: 'Can't compile an override of or by a method with static parameters of its own yet.' A generic method compiles to a closure finder that a bridge does not reach. Walk runs it (`tests/disp1.fss`). So `tests/OverrideKeepsOtherOverloadsWalk.fss`, valid, st...

## Row 1244, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: CONTESTED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a class instantiated from a template that the code generator writes may hold one method twice, where two methods' descriptors differ in the template …
- Claim at the base: a class instantiated from a template that the code generator writes may hold one method twice, where two methods' descriptors differ in the template and become equal only at the instance: the class writer's check by name and descriptor does not see that case
- Reproducer: `ProjectFortress/compiler_tests/MethodsMeetAtInstance.test`
- Notes now: fixed `b8a0323de`; settled by the choice between two declarations is made on them as they are written, by the team's paper of 2012 (Papers/Welterweight/inference.tick, lines 9 to 17) and their type checker, so the more specific one runs; full text: history, R-1244
- The notes gained: fixed `b8a0323de`; settled by the choice between two declarations is made on them as they are written, by the team's paper of 2012 (Papers/Welterweight/inference.tick, lines 9 to 17) and their type checker, so the more specific one runs; full text: history, R-1244; they lost: Unobserved: a limit that the worker and the skeptic named (`explorations/compile-ladder/rung-one-library-run-walls/SKEPTIC.md`, "The failure-mode question"). Two programs tried at eb486e094 reach no class writer: in `object Two[\T\]()`, `m(x: Box[\T\])` beside `m(x: Box[\ZZ32\])`, and `m(x: T, y: ZZ32)` beside `m(x: ZZ32, y: T)` and `m(x: ZZ32, y: ZZ32)`; `bin/fortress compile` refuses each, 'I...

## Row 1257, rewritten (claim, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a compiled call that writes static arguments runs a declaration that they leave out: `f[\ZZ32\](n)` beside `f(x: ZZ32)` and `f[\T\](x: T)` runs the plain one, and `g[\A\](c)` runs `g[\U extends C\](x: U)` beside `g[\T extends A\](x: T)`, for `C` below `A`; walk runs the other
- Claim at the base: a compiled call that writes static arguments to a name with a plain and a generic declaration runs the plain one, which its checker left out: `f[\ZZ32\](n)` beside `f(x: ZZ32)` and `f[\T\](x: T)` runs 'plain', and so does `Ob.m[\ZZ32\](n)` with `Ob`'s plain `m` beside an inherited `m[\U\]`
- Reproducer: ProjectFortress/compiler_tests/XXXStaticArgsPlainBesideGenericCompiled.test
- Notes now: siblings: R-744, R-1290. The code generator names the component's generic dispatch template of `f` (`CodeGen.genericTemplate`), which also holds the declarations that the checker left out. So does the reference as a value, `h = f[\ZZ32\]`. No node tells the code generator that the static arguments were written, where an inferred call rightly names that template. Dotted methods too: `Ob.m[\ZZ32\](n)` with `Ob`'s plain `m` beside an inherited `m[\U\]` (`XXXDottedStaticArgsPlainBesideGenericCompiled.test`), and of two generic ones the narrower (`XXXStaticArgBeyondNarrowedBound.test`, a function and a method).
- The notes gained: R-1290. The code generator names the component's generic dispatch template of `f` (`CodeGen.genericTemplate`), which also holds the declarations that the checker left out. So does the reference as a value, `h = f[\ZZ32\]`. No node tells the code generator that the static arguments were written, where an inferred call rightly names that template. Dotted methods too: `Ob.m[\ZZ32\](n)` with `Ob`'s plain `m` beside an inherited `m[\U\]` (`XXXDottedStaticArgsPlainBesideGenericCompiled.test`), and of two generic ones the narrower (`XXXStaticArgBeyondNarrowedBound.test`, a function and a method).; they lost: R-1290, R-724. The checker leaves the call the one generic overloading; the code generator names the component's generic dispatch template of `f` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:4764` at 2c6e4b5c6a), which also holds the plain declaration, the generic's body renamed beside it (`:4137`). No node tells the code generator that the static arguments were written,...

## Row 1264, noted

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled export check accepts a component's trait that overloads an exported member with a member its api does not export, which the text forbids: a trait `Shape` declaring `area(self, tag: String)` beside its api's `area(self, scale: ZZ32)` compiles
- Reproducer: none
- Notes now: siblings: R-1263, R-816, R-1695. `equalListMembers` asks only that each api member have a component member (`ExportChecker.scala:919-945` at 921b98d2b6). Refusing each component method that matches no api member and has an api method's name refuses the prelude, in a scratch build: `TotalComparison`'s `opr CMP(self, other: Unordered)`. Probe: component and api `ExportExtraOverload` as in the claim; `fortress compile` exits 0. Second shape: a trait whose unexported `m(x: Object)` replaces its supertrait's exported one: another component's object runs one or the other, in silence, by the order of its extends clause (`explorations/perf-probes/class-plan/programs/UnexportedOverride.fss`).
- The notes gained: R-816, R-1695. `equalListMembers` asks only that each api member have a component member (`ExportChecker.scala:919-945` at 921b98d2b6). Refusing each component method that matches no api member and has an api method's name refuses the prelude, in a scratch build: `TotalComparison`'s `opr CMP(self, other: Unordered)`. Probe: component and api `ExportExtraOverload` as in the claim; `fortress compile` exits 0. Second shape: a trait whose unexported `m(x: Object)` replaces its supertrait's exported one: another component's object runs one or the other, in silence, by the order of its extends clause (`explorations/perf-probes/class-plan/programs/UnexportedOverride.fss`).; they lost: R-816. `equalListMembers` asks only that each api member have a component member (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:919-945` at 921b98d2b6). Refusing there each component method that matches no api member and has an api method's name refuses the compiler's prelude, in a scratch build: `TotalComparison`'s `opr CMP(self, other: Unordered)` (`ProjectFo...

## Row 1286, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: beside another error of the type check, the compiled checker reports a call of the tie that a set the overloading check refuses leaves as ambiguous, …
- Claim at the base: beside another error of the type check, the compiled checker reports a call of the tie that a set the overloading check refuses leaves as ambiguous, not the set's refusal: `Both.tb(n)` beside `s: String = n` gives 'Ambiguous method invocation Both.tb' with the type error
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericMethodNoMeetTieBesideTypeError.test`
- Notes now: fixed `fdc518571`; full text: history, R-1286
- The notes gained: fixed `fdc518571`; full text: history, R-1286; they lost: siblings: R-1285, R-1136. The call holds a tie among a unit's own declarations (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1291`); `ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java:257-261` sets held errors aside only where they are all of the type check's errors, else reports them, and the checker stops before the overloading check (true...

## Row 1292, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: where the overloading check would refuse an override whose return type is no subtype of the overridden one's, a call of a library declaration on the …
- Claim at the base: where the overloading check would refuse an override whose return type is no subtype of the overridden one's, a call of a library declaration on the pair's tie, which the tie rule types by an intersection with no value, is refused 'Ambiguous call' and the checker stops before the override's refusal
- Reproducer: `ProjectFortress/compiler_tests/XXXOverrideReturnTypeTieNoValueCall.test`
- Notes now: fixed `fdc518571`; full text: history, R-1292
- The notes gained: fixed `fdc518571`; full text: history, R-1292; they lost: siblings: 1286, 1285. `A`'s `f(self, other: ZZ32): String`, `object B extends A` with `override f(self, other: Number): ZZ32`, `println(f(B, 17))`: 'Ambiguous call to function println: of the declarations applicable to an argument of type BottomType, ...'. `impls/Functionals.scala:1278-1284` types the tie by `String & ZZ32`; `println` is the library's, so its error is not held (`:1291`), and `c...

## Row 1298, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: on the compiled path a call of a value of static type `Any`, `(v(3)).asString` for `v: Any`, is reported nowhere: `fortress typecheck` and `fortress …
- Claim at the base: on the compiled path a call of a value of static type `Any`, `(v(3)).asString` for `v: Any`, is reported nowhere: `fortress typecheck` and `fortress compile` print nothing and exit 0, the compile writes no jar, and `fortress run` stops 'Could not load'; walk runs the call
- Reproducer: `ProjectFortress/compiler_tests/XXXAnyValueApplied.test`
- Notes now: fixed `fdc518571`; with R-1671: STypesUtil.isArrows held for Any; full text: history, R-1298
- The notes gained: fixed `fdc518571`; with R-1671: STypesUtil.isArrows held for Any; full text: history, R-1298; they lost: The same on the base (dc5a8bd2c) and on 32835391a, under the prelude, with fresh caches, so not R-757. `fortress compile -debug stacktrace` prints an empty line and a stack from `ApplicationErrorFactory.makeApplicationError` at `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1181` (`resolved`, at 32835391a). By the text a value whose type is no arrow type is...

## Row 1310, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a compiled call never runs a more specific declaration of another number of parameters, a lone tuple parameter counted one: `g(a, b)` at `Object`s runs `g(x: Object, y: Object)` beside `g(p: (ZZ32, ZZ32))`; `f(t)` at `t: Any = (3, 4)` runs `f(x: Any)` beside `f(a: ZZ32, b: ZZ32)`
- Reproducer: ProjectFortress/compiler_tests/XXXCrossComponentDispatchTupleParam.test
- Notes now: siblings: R-1141, R-1507, R-1726. An overload method groups its members by their number of parameters (`CodeGen.partitionByArgCount`; the arms of a type's method, `ClassPlan`), and the call reaches only its own group; walk runs the more specific. The second form: `XXXPairAtAnyTwoParameters.test`; there a varargs parameter reads the pair as one value too. A name of both kinds as a value that no arrow type receives is refused (`XXXOverloadedFnValueTupleBesideElements.test`). A pair or `()` at `Any`, also among methods, which a fix by the tuple's elements misses: `explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeTupleHeldAtAny.fss`, `DeUnitHeldAtAny.fss`.
- The notes gained: R-1141, R-1507, R-1726. An overload method groups its members by their number of parameters (`CodeGen.partitionByArgCount`; the arms of a type's method, `ClassPlan`), and the call reaches only its own group; walk runs the more specific. The second form: `XXXPairAtAnyTwoParameters.test`; there a varargs parameter reads the pair as one value too. A name of both kinds as a value that no arrow type receives is refused (`XXXOverloadedFnValueTupleBesideElements.test`). A pair or `()` at `Any`, also among methods, which a fix by the tuple's elements misses: `explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeTupleHeldAtAny.fss`, `DeUnitHeldAtAny.fss`.; they lost: 1141. An overload method groups its members by their number of parameters (`compiler/codegen/CodeGen.java:10476` at 2a995cfa23), and the call reaches only its own group; walk runs the more specific. Probes, both libraries: `explorations/reviews/jvm-name-collisions-2026-12-17/probes/CgTupleParamArity.fss`, `...Method.fss`; a pair or `()` at `Any`, also beside `f[\T\](x: T)` and among methods (d9...

## Row 1354, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path an object's own method beside a generic method that it inherits dies where a call reaches the inherited arm, …
- Claim at the base: on the compiled path an object's own method beside a generic method that it inherits dies where a call reaches the inherited arm, 'IndexOutOfBoundsException' in the class loader: `Sm[\ZZ32\].distribute(Sm[\ZZ32\])`, `Red`'s `distribute[\K\]` beside `Sm`'s `distribute(r: Mx[\T\])`; walk gives `none`
- Reproducer: `ProjectFortress/compiler_tests/InheritedGenericBesidePlainMethod.test`
- Notes now: fixed `b8a0323de`; full text: history, R-1354
- The notes gained: fixed `b8a0323de`; full text: history, R-1354; they lost: siblings: R-495, R-21. The arm takes the inherited declaration at `Sm`'s one parameter where `Red` has two, `Sm` extending `Red[\T, T\]`, at three sites of `compiler/OverloadSet.java`: the closure table's owner (`generateClosureTableOwner`), `Red⟦T⟧$DefaultTraitMethods`, 'Index 1 out of bounds for length 1'; with it named at the self type's `Red[\T, T\]` (a trial, reverted, not committed), the...

## Row 1389, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator names a generic dotted method's closure table by its erased header, so an object's two generic methods that differ only in `where` bounds, as `h[\U\](u: U) where { U extends A }` beside `h[\V\](v: V) where { V extends B }`, write one field twice, 'ClassFormatError'
- Reproducer: `ProjectFortress/compiler_tests/XXXWhereBoundMethodOverloadCompiled.test`
- Notes now: siblings: R-1212, R-1814. A finder's name, and so its table's, has each static parameter at its header's bound: read in the code. With the bounds in the headers each call runs its own method. Walk runs the first for both (R-1313). So too, 'ClassFormatError', `h[\X\](x: X, y: Any)` beside `h[\X\](x: X, y: E)` in a trait `G[\E\]`, which walk runs (`explorations/perf-probes/class-plan/programs/GenericMethodAtTraitParameter.fss`). Where an object repeats its trait's method with a narrower `where` bound, each call runs the object's, in silence, under walk too (`explorations/compile-ladder/rung-one-plan-of-a-class/evidence/WhereBoundRepeated.fss`).
- The notes gained: R-1814. A finder's name, and so its table's, has each static parameter at its header's bound: read in the code. With the bounds in the headers each call runs its own method. Walk runs the first for both (R-1313). So too, 'ClassFormatError', `h[\X\](x: X, y: Any)` beside `h[\X\](x: X, y: E)` in a trait `G[\E\]`, which walk runs (`explorations/perf-probes/class-plan/programs/GenericMethodAtTraitParameter.fss`). Where an object repeats its trait's method with a narrower `where` bound, each call runs the object's, in silence, under walk too (`explorations/compile-ladder/rung-one-plan-of-a-class/evidence/WhereBoundRepeated.fss`).; they lost: R-537. The field is `\=h??Arrow?fortress\|CompilerBuiltin\%Object,fortress\|CompilerBuiltin\%String??table` for both. The table's name is the finder's with a suffix (`Naming.cacheTableName(method_name)`, `compiler/codegen/CodeGen.java`, `generateGenericMethod`), so the finders share a name too, and a call names its finder from the checker's schema (`genericMethodFinderName`), which erases each...

## Row 1420, rewritten (claim, reproducer, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, an overloaded name as a value that no arrow type receives is refused where one of its declarations has static parameters or varargs: `g = sg` for `sg(x: RR64)` beside `sg[\nat n\](v: Vector[\RR64,n\])`; walk runs it
- Claim at the base: compiled, an overloaded function as a value that no call's arrow-typed parameter takes stops the code generator where its declarations differ in arity or one is generic or varargs: `f = gg` for `gg(x: ZZ32)` beside `gg(x: ZZ32, y: ZZ32)`, and `p: String -> () = println` (walk runs both)
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryOverloadedFnValueGeneric.test`
- Notes now: siblings: R-448, R-1009, R-1574. "Can't compile this reference to an overloaded function yet: no parameter of an arrow type receives it, and a declaration has static parameters or varargs", by `CodeGen.overloadedValue`: no one closure takes a call at every instance. The varargs form, `XXXOneLibraryOverloadedFnValueVarargs`. At a declared arrow type, as `g: RR64 -> String = sg`, a field's, an operand's or a result's too, it runs (`OneLibraryOverloadedFnValueDeclared`). So do declarations of different numbers of arguments (`compiler_tests/OverloadedFnValueArities`), and generic ones with written static arguments (`OverloadedGenericFnValue`). Workaround: declare the variable's type.
- The notes gained: R-1009, R-1574. "Can't compile this reference to an overloaded function yet: no parameter of an arrow type receives it, and a declaration has static parameters or varargs", by `CodeGen.overloadedValue`: no one closure takes a call at every instance. The varargs form, `XXXOneLibraryOverloadedFnValueVarargs`. At a declared arrow type, as `g: RR64 -> String = sg`, a field's, an operand's or a result's too, it runs (`OneLibraryOverloadedFnValueDeclared`). So do declarations of different numbers of arguments (`compiler_tests/OverloadedFnValueArities`), and generic ones with written static arguments (`OverloadedGenericFnValue`). Workaround: declare the variable's type.; they lost: R-1009. 'Can't compile an overloaded function as a value that no arrow type receives yet' by `CodeGen.overloadedValueArity` (`compiler/codegen/CodeGen.java:5183` at 5627679dd2): the closure is of one arrow type, the overloaded function at one number of arguments (`OverloadSet.getArrow`). A call's argument takes the declaration that its parameter's arrow type takes (`CodeGen.declarationReceivedA...

## Row 1421, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, an overloaded function as a value held in a local variable that a function expression captures, or in a top-level variable, dies at run …
- Claim at the base: compiled, an overloaded function as a value held in a local variable that a function expression captures, or in a top-level variable, dies at run time, 'Unable to read serialized data for Intersection??': `f = hh`, `c = fn (y: ZZ32): ZZ32 => f(y)` for `hh(x: ZZ32)` beside `hh(x: Any)` (walk runs it)
- Reproducer: `ProjectFortress/compiler_tests/OverloadedFnValueCaptured.test`
- Notes now: fixed `1af6cf137`; full text: history, R-1421
- The notes gained: fixed `1af6cf137`; full text: history, R-1421; they lost: siblings: R-448, R-559. The variable's type is the name's intersection of arrows, for which no run-time class exists, as in R-559's routes; not traced to the field that names it. The top-level form, `ff = hh` and `ff(z)` in `run()`, dies the same way. A local variable called directly or passed at an arrow-typed parameter runs (`compiler_tests/OverloadedFnValue`). On 206b7614a0 both crashed the...

## Row 1430, rewritten (claim, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `AnyList`'s `\|\|` of two lists of different element types dies at run time, `IncompatibleClassChangeError`: `a \|\| <\|[\String\] "x"\|>` for `a = <\|[\ZZ32\] 1, 2\|>`; walk answers a list of the three elements
- Claim at the base: compiled against the one library, `AnyList`'s `\|\|` of two lists of different element types dies at run time, 'NoClassDefFoundError: E#22$RTTIc': `a \|\| <\|[\String\] "x"\|>` for `a = <\|[\ZZ32\] 1, 2\|>`; walk answers a list of the three elements
- Reproducer: `ProjectFortress/tests/AnyListElementTypeWalk.fss`
- Notes now: siblings: R-1689, R-867, R-1274. Seen at c2b0374e03, 'Class ArrayList⟦FZZ32⟧ does not implement the requested interface List⟦E#22⟧'; the program compiles. `AnyList`'s `opr \|\|(self, f:AnyList): AnyList = app(self,f)` calls `app` (`Library/List.fss:88`, `:91`) at the `where`-clause variables of `AnyList comprises { List[\E\] } where [\E\]` (`:86-87`), a call at an opened type as in R-1689. Not traced further. Before climb batch 46 it died in the static initializer of an arrow class, 'NoClassDefFoundError: E#22$RTTIc'. Workaround: concatenate two lists of one element type, by `List`'s own `\|\|` (`:121`).
- The notes gained: R-1689, R-867, R-1274. Seen at c2b0374e03, 'Class ArrayList⟦FZZ32⟧ does not implement the requested interface List⟦E#22⟧'; the program compiles. `AnyList`'s `opr \|\|(self, f:AnyList): AnyList = app(self,f)` calls `app` (`Library/List.fss:88`, `:91`) at the `where`-clause variables of `AnyList comprises { List[\E\] } where [\E\]` (`:86-87`), a call at an opened type as in R-1689. Not traced further. Before climb batch 46 it died in the static initializer of an arrow class, 'NoClassDefFoundError: E#22$RTTIc'. Workaround: concatenate two lists of one element type, by `List`'s own `\|\|` (`:121`).; they lost: R-867, R-1274. Step 7 of climb batch 40's gate, one library, at `:11`: the program compiles, and its run dies in the static initializer of the arrow class of the instance of `app` that `AnyList`'s `opr \|\|(self, f:AnyList): AnyList = app(self,f)` calls (`Library/List.fss:88`, `app` at `:91`), whose name holds the `where`-clause variables `E#22` and `E#23` of `AnyList comprises { List[\E\] } wh...

## Row 1437, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a generic declaration whose type parameter types two arguments, or a pair's two elements, is not applicable at dispatch to values of two run-time types: `both(n, s)` for `both[\T extends Object\](a: T, b: T)` beside `both(a: Any, b: Any)` runs the plain one, walk the generic
- Reproducer: `ProjectFortress/compiler_tests/XXXDispatchGenericArgumentsOfTwoTypes.test`
- Notes now: siblings: R-589, R-538, R-1353. `n: Any = 1`, `s: Any = "s"`; also `pairOf[\T extends Object\](p: (T, T))` at `(1, "s")`. The run-time inference (`compiler/OverloadSet.java`, `generateCall`) takes a type parameter's first invariant place, a whole parameter type or a tuple's element, and requires each other place's run-time type equal to it (the text: any instance within the bounds, here `T = Object`). So too in a nested pair: `f7[\T extends Any\](x: (ZZ32, (T, ZZ32)))` beside `f7(x: Any)` at `a: (ZZ32, Any) = (1, (2, 3))`. Linked by `DispatchGenericArgumentsOfTwoTypesLink.test`. So `(n, x) = (x, n)` typed `Any`, a `ZZ64` and an `RR64` 7, is `false`.
- The notes gained: run-time inference (`compiler/OverloadSet.java`, `generateCall`) takes a type parameter's first invariant place, a whole parameter type or a tuple's element, and requires each other place's run-time type equal to it (the text: any instance within the bounds, here `T = Object`). So too in a nested pair: `f7[\T extends Any\](x: (ZZ32, (T, ZZ32)))` beside `f7(x: Any)` at `a: (ZZ32, Any) = (1, (2, 3))`. Linked by `DispatchGenericArgumentsOfTwoTypesLink.test`. So `(n, x) = (x, n)` typed `Any`, a `ZZ64` and an `RR64` 7, is `false`.; they lost: dispatch method's run-time inference (`compiler/OverloadSet.java`, `generateCall`) takes a type parameter's first invariant place, a whole parameter type or a tuple's element, and requires each other place's run-time type equal to it, where the text applies any instance whose static arguments satisfy their bounds, here `T = Object`. On the base 0f595ad34f and at c11a33b179. Linked by `DispatchG...

## Row 1464, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a trait's generic dotted method that a subtrait declares again at a narrower parameter type runs the trait's body where a call …
- Claim at the base: on the compiled path a trait's generic dotted method that a subtrait declares again at a narrower parameter type runs the trait's body where a call reaches an object of the subtrait at the trait's type: `w.kind[\String\](Only, "s")` gives `"wide"` for `w: Wide = Only`
- Reproducer: `ProjectFortress/compiler_tests/GenericMethodNarrowedBySubtrait.test`
- Notes now: fixed `b8a0323de`; full text: history, R-1464
- The notes gained: fixed `b8a0323de`; full text: history, R-1464; they lost: siblings: R-1457, R-724, R-1389. Prelude, on 76ef521a45 and on b612414ea2, with the subtrait first or later in the object's extends clause, and from the declaring component or another; the later-supertrait dispatch (`CodeGen.laterSupertraitOverloadNames`) leaves out a declaration with static parameters of its own. A call on the object's own type, `Only.kind[\String\](Only, "s")`, runs the narro...

## Row 1472, noted (changed after the landing)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `CMP` of a bounded range and a left range dies at run time, `NoSuchMethodError: ... Union$RTTIc.factory(RTTI, RTTI, RTTI)`, in `LeftScalarRange`'s `FORWARD_CMP`: `(0#3) CMP (1:)` and `(2:) CMP (0#5)`; walk answers `Unordered` for each
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryRunRangeAgainstLeftRange.test`
- Notes now: siblings: R-512, R-559. `if otherLeft <- other.left then typecase ... end` there (`Library/RangeInternals.fss`) answers one of several comparison objects, and its closure's arrow class asks for their union's descriptor. `MethodInstantiater.rttiReference` hands the factory (`src/Union.java`) one descriptor for each member, and it takes two. A factory for an array closes it, with all in `RTTI.unionMembers`, by which a call tests a union: one left out lets a call run the wrong declaration, in silence. `(3:) = (5:)` dies the same way, and, under either library, a tuple that holds a conditional of three objects, `(if … Sq elif … Ci else El end, k)`. It keeps `RangeTest` off step 7's list.
- The notes gained: R-512, R-559. `if otherLeft <- other.left then typecase ... end` there (`Library/RangeInternals.fss`) answers one of several comparison objects, and its closure's arrow class asks for their union's descriptor. `MethodInstantiater.rttiReference` hands the factory (`src/Union.java`) one descriptor for each member, and it takes two. A factory for an array closes it, with all in `RTTI.unionMembers`, by which a call tests a union: one left out lets a call run the wrong declaration, in silence. `(3:) = (5:)` dies the same way, and, under either library, a tuple that holds a conditional of three objects, `(if … Sq elif … Ci else El end, k)`. It keeps `RangeTest` off step 7's list.; they lost: R-512. The binding `if otherLeft <- other.left then typecase ... end` of `LeftScalarRange.FORWARD_CMP` (`Library/RangeInternals.fss:717-730`, at 6cc4619103) answers one of three comparison objects, and the arrow class of its closure calls `Union$RTTIc.factory` with three RTTIs, which no method of that class takes. The old code at 76ef521a45 dies the same way, so the rename at `Library/FortressL...

## Row 1475, noted

- Section: 15. Performance and program shape. Status: NEGATIVE-BOUNDED. Class: design limit (codegen).
- Claim: compiled, a later arm of a parallel group nested inside another later arm is compiled again, with a new task class, for each copy of the enclosing arm: at nesting depth d, 2^d copies and 2^(d-1) task classes; at one thread the task trace names the copy's class
- Reproducer: none
- Notes now: `CodeGen.forkBeside` compiles a later arm in its task class (`delegate`) and in line (`runArmInLine`); the enclosing arm's second copy compiles the nested group again, and `delegate` names a new task class each time. At 182e188f7e, a later arm holding `do c := n + 2 also do printTaskTrace(); d := n + 3 end`: the jar holds `$task0` to `$task2` (base: `$task0`, `$task1`) and four copies of the inner arm (base: one); at `FORTRESS_THREADS=1` the trace prints `Task: P$task2` where the base prints `P$task1`. Numeral places stay one (`CodeGen.placeOf`). Not tried: one task class for each arm node.
- The notes gained: `CodeGen.forkBeside` compiles a later arm in its task class (`delegate`) and in line (`runArmInLine`); the enclosing arm's second copy compiles the nested group again, and `delegate` names a new task class each time. At 182e188f7e, a; they lost: `CodeGen.genParallelExprs` compiles a later arm in its task class (`delegate`, `CodeGen.java:2644`) and in line (`runArmInLine`, `:2542`); the enclosing arm's second copy compiles the nested group again, and `delegate` names a new task class each time, at 182e188f7e. A

## Row 1479, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker's check that no intermediate node is left after the type check dies with `ClassCastException` where it finds one, in place of its …
- Claim at the base: the compiled checker's check that no intermediate node is left after the type check dies with `ClassCastException` where it finds one, in place of its 'Result of typechecking still contains intermediate nodes' report
- Reproducer: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TreeCheckJUTest.scala`
- Notes now: fixed `bf2c0a0b3`; held by TreeCheckJUTest.testANodeOfTheSourceThatTheTypeCheckLeft, a unit test in Scala; full text: history, R-1479
- The notes gained: fixed `bf2c0a0b3`; held by TreeCheckJUTest.testANodeOfTheSourceThatTheTypeCheckLeft, a unit test in Scala; full text: history, R-1479; they lost: siblings: R-1481. At b8fccfd90d, `FORTRESS_LIBRARY=one fortress compile Library/SetClosure.fss`: 'class scala.runtime.BoxedUnit cannot be cast to class com.sun.fortress.nodes.Expr' at `STypesUtil.assertAfterTypeChecking` (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:2523-2535`): its walker's `walk` answers `()` (the assignment `result = true`) for the node it finds, a...

## Row 1480, rewritten (claim, reproducer, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compile stops, 'T is not in the kind env', at a `case` in a generic function or method where the check needs the bound of a static parameter, on both libraries: `case i of 1 => x else => "else" end` for `x: T`, and `Library/Tuple.fss`'s `tupleFromIndexed[\T\]`; walk runs the first
- Claim at the base: against the one library `fortress compile Library/Tuple.fss` stops, 'T is not in the kind env' at `Library/FortressLibrary.fsi:1460`: the case-expression desugarer checks `tupleFromIndexed[\T\]`'s `case` again without the function's static parameter
- Reproducer: `ProjectFortress/compiler_tests/XXXCaseArmTypes.test`
- Notes now: siblings: R-822, R-1239, R-1829. `CaseExprDesugarer.forCaseExpr` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/CaseExprDesugarer.java`) makes an `if` of the `case` after the check and has it checked again, by a checker that has none of the declaration's static parameters in scope. So the join of the arms, here `T` and `String`, asks for a bound that it cannot find; arms of `T` and of `U extends T` stop so too (`XXXCaseOfTypeParameters.test`). Arms of one type pass. `FORTRESS_LIBRARY=one fortress compile Library/Tuple.fss` stops at `Library/FortressLibrary.fsi:1576`, at c2b0374e03; walk not tried there. Workaround: an `if`.
- The notes gained: R-1239, R-1829. `CaseExprDesugarer.forCaseExpr` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/CaseExprDesugarer.java`) makes an `if` of the `case` after the check and has it checked again, by a checker that has none of the declaration's static parameters in scope. So the join of the arms, here `T` and `String`, asks for a bound that it cannot find; arms of `T` and of `U extends T` stop so too (`XXXCaseOfTypeParameters.test`). Arms of one type pass. `FORTRESS_LIBRARY=one fortress compile Library/Tuple.fss` stops at `Library/FortressLibrary.fsi:1576`, at c2b0374e03; walk not tried there. Workaround: an `if`.; they lost: R-1239. At b8fccfd90d with `-debug stacktrace`: `CompilerBug` from `TypeAnalyzer.staticParam` (`TypeAnalyzer.scala:1124`), reached from `STypeChecker.checkExpr` called by `CaseExprDesugarer.forCaseExpr` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/CaseExprDesugarer.java:101`) on `case \|x\| of` with `x = x0[:]`, `x0: Indexed[\T,ZZ32\]` (`Library/Tuple.fss:29-43`). The checker's own...

## Row 1481, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker leaves no return type on `Library/SetClosure.fss`'s recursive local functions `closureLoop` and …
- Claim at the base: against the one library the compiled checker leaves no return type on `Library/SetClosure.fss`'s recursive local functions `closureLoop` and `closure2Loop`, written without one, and reports no error, so `fortress compile` of the component dies
- Reproducer: `ProjectFortress/compiler_tests/XXXLocalFunctionErrorReported.test`
- Notes now: fixed `fdc518571`; the cause was an error in the function that was not told; the errors that remain in SetClosure are R-1832; full text: history, R-1481
- The notes gained: fixed `fdc518571`; the cause was an error in the function that was not told; the errors that remain in SetClosure are R-1832; full text: history, R-1481; they lost: siblings: R-680, R-1479. At b8fccfd90d, `FORTRESS_LIBRARY=one fortress compile Library/SetClosure.fss` dies with `ClassCastException` in the check that no intermediate node is left (R-1479). The distance stage's driver at `-order full` reports for both functions 'Return type is not inferred' (`Library/SetClosure.fss:50`, `:60`), and at `-order check` no error. At climb batch 22's code the check...

## Row 1483, rewritten (claim, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: the compiled path reads components' class files with the bundled ASM 9.10.1, which refuses class-file version 72: a class of version 72.65535 in a component's jar stops the listing of the classes that its code names, so ASM must be replaced before any version raise past 71
- Claim at the base: the class loader's component scan reads every class of a component's jar with the bundled ASM 9.10.1, which refuses class-file version 72: a 72.65535 class in a component jar stops the program before it runs, so ASM must be replaced before any version raise past 71
- Reproducer: explorations/perf-probes/valhalla-ea/REPORT.md
- Notes now: 'IllegalArgumentException: Unsupported class file major version 72' at `ClassReader.<init>`. The listing is `ProgramParts.namesIn` (`runtimeSystem/`): a compile makes it when it keeps the code, and a run only where no list lies beside the code. Observed on JDK 25 with a program whose classes were set to 72.65535 by hand: that message without the list, and with it the JVM's own `UnsupportedClassVersionError`. ASM 9.10.1 accepts majors up to 71 (`Opcodes.V27`, read). `MethodInstantiater` reads class files the same way (read, no run). No program fails today: nothing writes version 72. Fix: a newer ASM or the JDK's class-file API. Probe: report section 4.2.
- The notes gained: 'IllegalArgumentException: Unsupported class file major version 72' at `ClassReader.<init>`. The listing is `ProgramParts.namesIn` (`runtimeSystem/`): a compile makes it when it keeps the code, and a run only where no list lies beside the code. Observed on JDK 25 with a program whose classes were set to 72.65535 by hand: that message without the list, and with it the JVM's own `UnsupportedClassVersionError`. ASM 9.10.1 accepts majors up to 71 (`Opcodes.V27`, read). `MethodInstantiater`; they lost: At 2114edecbe on JDK 28 EA, a value-class `CC64` converted to 72.65535 and put in a scratch caches copy of `CC64MandelbrotStored`'s jar: 'IllegalArgumentException: Unsupported class file major version 72' at `ClassReader.<init>`, from `ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java:201` (`componentClasses`). ASM 9.10.1 accepts majors up to 71 (`Opcodes.V27`, `C...

## Row 1489, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a reference with written static arguments to a name of several generic declarations, bound to a variable, dies when its component class …
- Claim at the base: compiled, a reference with written static arguments to a name of several generic declarations, bound to a variable, dies when its component class loads, 'NoClassDefFoundError: T': `f = gg[\ZZ32\]` for `gg[\T extends Object\](x: T): T` beside `gg[\T extends Object\](x: T, y: T): T` (walk runs it)
- Reproducer: `ProjectFortress/compiler_tests/OverloadedGenericFnValue.test`
- Notes now: fixed `0336ea678`; full text: history, R-1489
- The notes gained: fixed `0336ea678`; full text: history, R-1489; they lost: siblings: 1009, 1421. The component class calls `gg:(LT;)LT;` and `gg:(LT;LT;)LT;`, with the static parameter in the descriptors. At 961ace7cb9 and after 9aacbb04ca; detail: `compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md`, section 4.2.

## Row 1562, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `CMP` of an extent range dies at class load, `VerifyError: Bad return type`, in `ExtentScalarRange`'s `FORWARD_CMP`: …
- Claim at the base: compiled against the one library, `CMP` of an extent range dies at class load, `VerifyError: Bad return type`, in `ExtentScalarRange`'s `FORWARD_CMP`: `(#3) CMP (#4)`; walk answers `LessThan`
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryUnionResult.test`
- Notes now: fixed `1af6cf137`; full text: history, R-1562
- The notes gained: fixed `1af6cf137`; full text: history, R-1562; they lost: siblings: R-365, R-1472. The `elif`/`else` part of `if ext <- other.extent then ... elif ... then Unordered else LessThan end` (`Library/RangeInternals.fss:531-538`, at 42a20dcb3e) becomes a closure whose `apply` is declared to return the union of `LessThan` and `Unordered` while it returns an `Object`, R-365's mechanism: 'Bad return type' at `RangeInternals$\=fn@534\!9-538\!10.apply()`. Progra...

## Row 1574, rewritten (claim, reproducer, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, an overloaded name bound to a variable that no arrow type receives is refused where none of its declarations is less specific than each other one: `g = pick` for `pick(x: ZZ32)` beside `pick(x: String)`; walk runs it
- Claim at the base: compiled, an overloaded function whose declarations have no principal member, bound to a local variable and called, dies at the call with `NoSuchMethodError`: `g = pick`, `g(k)` for `pick(x: ZZ32)` beside `pick(x: String)` (walk runs it)
- Reproducer: `ProjectFortress/compiler_tests/XXXOverloadedFnValueNoPrincipal.test`
- Notes now: siblings: R-1420. "Can't compile this reference to an overloaded function yet: no parameter of an arrow type receives it, and no declaration of 1 parameters is less specific than each other one", by `CodeGen.overloadedValue`. A component's set writes a dispatch method only at a declaration that is less specific than each other one (`OverloadSet.generateAnOverloadDefinitionInner`), so such a set has none that the value could call; a type's set has one, at the join of its members' signatures (`ForTraitOrObject`). With `pick(x: Any)` beside the two it runs (`compiler_tests/OverloadedFnValue`). Workaround: bind a function expression.
- The notes gained: R-1420. "Can't compile this reference to an overloaded function yet: no parameter of an arrow type receives it, and no declaration of 1 parameters is less specific than each other one", by `CodeGen.overloadedValue`. A component's set writes a dispatch method only at a declaration that is less specific than each other one (`OverloadSet.generateAnOverloadDefinitionInner`), so such a set has none that the value could call; a type's set has one, at the join of its members' signatures (`ForTraitOrObject`). With `pick(x: Any)` beside the two; they lost: R-1420, R-1421. Prelude, on 47ec9dd496: compile rc 0, run rc 1, 'NoSuchMethodError: ...FZZ32 ValueNoPrincipal.\=pick{ValueNoPrincipal\,fss\!4\!1-27,...}(fortress.AnyType$Any)'; walk prints PASS. The value's closure calls the overloaded method at the joined arrow, which no code writes: the dispatch method is written only where the set has a principal member (`OverloadSet.generateAnOverloadDefini...

## Row 1610, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a component's class file depends on whether the jar of a component whose api it imports lies in `bytecode_cache` when it …
- Claim at the base: on the compiled path a component's class file depends on whether the jar of a component whose api it imports lies in `bytecode_cache` when it compiles: the stack-map frame at a join of two types of the other component names their common class with the jar there, and `java/lang/Object` without it
- Reproducer: `ProjectFortress/src/com/sun/fortress/compiler/codegen/ComponentFactsJUTest.java`
- Notes now: fixed `13c234512`; its testAClassFileIsTheSameWhateverJarsAreThere; full text: history, R-1610
- The notes gained: fixed `13c234512`; its testAClassFileIsTheSameWhateverJarsAreThere; full text: history, R-1610; they lost: siblings: 1576, 1540. At e95e207f4e: `UseShapes` compiled before `Shapes` and after it gives two `UseShapes.class`, 1,932 and 1,948 bytes; both print 9, 4, 42. Without the library's five jars, 15 of 404 compiled tests differ, and run alike. Cause: `ManglingClassWriter.componentJar` (`compiler/codegen/ManglingClassWriter.java:102-124`) reads the jar around the repository, and a missing one answe...

## Row 1623, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a generic object whose getter or method answers its own static parameter dies at a call through a supertrait that declares it at a wider …
- Claim at the base: compiled, a generic object whose getter or method answers its own static parameter dies at a call through a supertrait that declares it at a wider type, `AbstractMethodError`: `Generic[\S\](item: S)` below `trait AnyC`, whose `item` is of type `Any`; a plain object at `ZZ32` runs, and walk runs both
- Reproducer: `ProjectFortress/compiler_tests/ResultNarrowedToStaticParameter.test`
- Notes now: fixed `b8a0323de`; full text: history, R-1623
- The notes gained: fixed `b8a0323de`; full text: history, R-1623; they lost: siblings: R-1603. At e95e207f4e: 'Receiver class ...Generic⟦FZZ32⟧ does not define or inherit an implementation of the resolved method abstract Any item()'. `narrowsReturnType` (`compiler/codegen/CodeGen.java:1534-1545`) asks both result types to be trait types, so a static parameter gets no bridge. Alike with the getter written out, for a dotted method, and at a bound `Object`. The library's `...

## Row 1659, noted

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: both paths refuse a component's own trait or object whose name an on-demand import offers, the library's own names among them: `trait T end` beside `import ReachB.{...}`, whose api declares a `trait T`, 'Type name may refer to: T, ReachB.T'
- Reproducer: `ProjectFortress/tests/XXXImportLocalCollision.fss`
- Notes now: siblings: 813, 1592. The text imports a name on demand only where the component provides no explicit declaration of it. `TopLevelEnv.explicitTypeConsNames` adds the on-demand names to the unit's own (`compiler/disambiguator/TopLevelEnv.java:342` at 95bfc4937d), against `TypeNameEnv`'s comment, and the trait's self type then names two types (`TypeDisambiguator.handleTypeName`). Probes, base and 95bfc4937d alike: `StarOwn`, as above, walk and compiled on the prelude, rc 255; `OwnMaybe`, `trait Maybe end` with no import, walk 'Type name may refer to: Maybe, FortressLibrary.Maybe', rc 255. The prelude's names too: `object JavaString end`, `tests/NativeHelperOwnJavaStringWalk.fss`.
- The notes gained: The prelude's names too: `object JavaString end`, `tests/NativeHelperOwnJavaStringWalk.fss`.

## Row 1669, rewritten (claim, notes)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: compiled against the one library, a call whose one argument at a generic varargs parameter is a numeral dies where the function reads the value: `println(<\|7\|>)` raises `CastError`; walk prints `<\|7\|>`
- Claim at the base: compiled against the one library, a call whose one argument at a generic varargs parameter is a numeral dies when it runs: `println(<\|7\|>)` raises `ClassCastException`, a `ZZ32` cast to `NaturalNumeral[\1,10,7\]`; walk prints `<\|7\|>`
- Reproducer: explorations/perf-probes/generic-equals/programs/ListNumeralEq.fss
- Notes now: siblings: R-1331, R-1482, R-1546. Seen at c2b0374e03. The library's `cast` refuses the value, a `ZZ32`, at `T`. A program's own `va(7)` for `va[\T\](xs: T...)` runs where it does not read `xs`; `<\|7, 8\|>` runs. At a typed place, `l: List[\ZZ32\] = <\|7\|>`, the checker refuses the call: 'not applicable to an argument of type NaturalNumeral[\1,10,7\]'. By the text the numeral takes its default, a `ZZ32`, where nothing fixes a type. From the messages, `T` is fixed at the numeral's own type; not traced. The probe's patches beside the reproducer do not cure it. Workaround: write the static argument, `<\|[\ZZ32\] 7\|>`.
- The notes gained: Seen at c2b0374e03. The library's `cast` refuses the value, a `ZZ32`, at `T`. A program's own `va(7)` for `va[\T\](xs: T...)` runs where it does not read `xs`; `<\|7, 8\|>` runs.; they lost: At 24bdfead8e `<\|2.5\|>` dies so too, and a program's own `va(7)` for `va[\T\](xs: T...)`; `<\|7, 8\|>`, `va(7, 8)` and `va(1, 7)` for `va[\T\](x: ZZ32, xs: T...)` run.

## Row 1671, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: compiled against the one library, a juxtaposition that begins with a value of static type `Any` is refused with no message: for `sh(v: Any): String = …
- Claim at the base: compiled against the one library, a juxtaposition that begins with a value of static type `Any` is refused with no message: for `sh(v: Any): String = v "x"`, `fortress compile` prints nothing, exits 0 and writes no jar, and `fortress run` stops, 'Could not load'; walk runs it
- Reproducer: `ProjectFortress/one_library_tests/AnyValueJuxtaposed.test`
- Notes now: fixed `fdc518571`; full text: history, R-1671
- The notes gained: fixed `fdc518571`; full text: history, R-1671; they lost: siblings: R-1298. The library declares `opr juxtaposition(a:Any, b:String)`, and by the text a value whose type is no arrow type is a non-function element, so the pair is that operator's. At 24bdfead8e `"" v " : ZZ32"`, the reproducer's, fails so too, with or without its `typecase`; `"x" v`, `("" v) " : ZZ32"`, `"" \|\| v \|\| " : ZZ32"`, and `v "x"` for a `v` of type `Object` or `Number` compi...

## Row 1675, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a method that a generic trait or object declares at its own static parameter never runs where a call reaches the object at a …
- Claim at the base: on the compiled path a method that a generic trait or object declares at its own static parameter never runs where a call reaches the object at a supertrait whose method is wider: `p.m(s)` at `p: P = Qs`, `s: Object = "s"` runs `P`'s `m(x: Object)`, not `Q[\T\]`'s `m(x: T)`
- Reproducer: `ProjectFortress/compiler_tests/MethodNarrowedAtTraitParameter.test`
- Notes now: fixed `b8a0323de`; full text: history, R-1675
- The notes gained: fixed `b8a0323de`; full text: history, R-1675; they lost: siblings: R-1464, R-1307. At a45ec22ded and after the rung; walk runs `Q`'s. So too for an object `Bd[\T\](v: T) extends P` that declares `m(x: T)`. A functional method `m(self, x: T)` runs where one component declares it and the wider one, whose own dispatch holds it, and not across components: `STypesUtil.reachedOverloadings` leaves it to the receiver's dispatch (`receiverRuns`), which does n...

## Row 1687, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a generic dotted method that a subtrait declares again with a narrower result and a wider bound, on a type parameter that no parameter's …
- Claim at the base: compiled, a generic dotted method that a subtrait declares again with a narrower result and a wider bound, on a type parameter that no parameter's type names, dies, `AbstractMethodError`, where a call at the supertrait's type reaches an object that lists the subtrait after another trait
- Reproducer: `ProjectFortress/compiler_tests/MethodBoundWidenedBySubtrait.test`
- Notes now: fixed `b8a0323de`; full text: history, R-1687
- The notes gained: fixed `b8a0323de`; full text: history, R-1687; they lost: siblings: R-1603. At 26837a83fe, against the prelude: `w.pick[\Sq\](1)` for `pick[\T extends Shape\](x: ZZ32): Wide` in `Wide` and `pick[\T extends Object\](x: ZZ32): Narrow` in `Narrow`, at `object Later extends { Other, Narrow }`. With `Narrow` first it runs; walk runs both. `CodeGen.parameterTypesAtInstance`, by which `laterSupertraitBridges` pairs two declarations, compares the bounds' text.

## Row 1688, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a call at the supertrait's type runs a subtrait's generic dotted method outside its bound, in silence, where the subtrait narrows the bound …
- Claim at the base: compiled, a call at the supertrait's type runs a subtrait's generic dotted method outside its bound, in silence, where the subtrait narrows the bound of a type parameter that no parameter's type names: `w.pick[\String\](1)` runs `pick[\T extends Shape\](x: ZZ32): Narrow`
- Reproducer: `ProjectFortress/compiler_tests/MethodBoundNarrowedBySubtrait.test`
- Notes now: fixed `b8a0323de`; full text: history, R-1688
- The notes gained: fixed `b8a0323de`; full text: history, R-1688; they lost: siblings: R-1464. At 26837a83fe, against the prelude, `Wide` declaring `pick[\T extends Object\](x: ZZ32): Wide`: the supertrait's body is the only one that applies. So where the object lists `Narrow` first; where it lists it after another trait, the call dies, `AbstractMethodError`. Walk stops too, 'No matches for instantiation of method pick … a bound is not met'. Read: `CodeGen.dumpOverloade...

## Row 1689, rewritten (claim, notes)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call that opens a value to a type dies when it runs: `inside(b)` for `b: AnyBox`, `trait AnyBox comprises Box[\E\] where [\E extends Shape\]`, `inside[\E extends Shape\](b: Box[\E\]): ZZ32`: 'ClassCastException: class Box⟦Sq⟧ cannot be cast to class Box⟦E#3⟧'; walk runs it
- Claim at the base: compiled against the one library, a call that opens a value to a type fails the JVM's verification: `inside(b)` for `b: AnyBox`, `trait AnyBox comprises Box[\E\] where [\E extends Shape\]`, `inside[\E extends Shape\](b: Box[\E\]): ZZ32`: 'VerifyError: … AnyBox … is not assignable to … Box⟦E#3⟧'
- Reproducer: `explorations/perf-probes/dying-programs/programs/ReceiverOpened.fss`
- Notes now: siblings: R-1173, R-1369, R-1430. Seen at c2b0374e03; the code before the call runs. The checker opens the variable at the call and gives it a fresh type; the code generator then names the callee's class, and casts the argument, at that type. At a size, such a call reads the size off the value (`CodeGen.openedSizeCall`); for a type there is no such reading. A generic function's, operator's or dotted method's call so compiles (`compiler_tests/OpenTypeCallsCompiled.test`; `compiler/TreeCheck.java` lists the three as open) and dies. A dotted method's: 'NoClassDefFoundError: CONST', `climb-batch-46/record/programs/OpenedTypeMethodCall.fss`; `link-check/known.tsv` holds the test's.
- The notes gained: Seen at c2b0374e03; the code before the call runs. The checker opens the variable at the call and gives it a fresh type; the code generator then names the callee's class, and casts the argument, at that type. At a size, such a call reads the size off the value (`CodeGen.openedSizeCall`); for a type there is no such reading. A generic function's, operator's or dotted method's call so compiles (`compiler_tests/OpenTypeCallsCompiled.test`; `compiler/TreeCheck.java` lists the three as open) and dies. A dotted method's: 'NoClassDefFoundError: CONST', `climb-batch-46/record/programs/OpenedTypeMethodCall.fss`; `link-check/known.tsv` holds the test's.; they lost: At 26837a83fe; walk runs it. The checker opens the variable at the call and gives it a fresh type; the code generator then names the callee's class at that type. At a size, such a call reads the size off the value when it runs (`CodeGen.openedSizeCall`), and there is no such reading for a type.

## Row 1690, rewritten (claim, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a `case` whose comparison runs the library's general `=` stops the code generator, for an object with no `=` of its own as for an `RR64` beside a `ZZ64`: `case x of n => 1 else => 2 end` gives "Can't compile =[\Any\]"; walk gives 1
- Claim at the base: compiled against the one library, a `case` whose comparison runs the library's general `=` stops the code generator, for an object with no `=` of its own as for an `RR64` beside a `ZZ64`: `case x of n => 1 else => 2 end` gives 'Error trying to close method scope'; walk gives 2
- Reproducer: `explorations/reviews/equality-across-types-2026-12-23/CaseOfTwoTypes.fss`
- Notes now: siblings: R-340, R-1480. Seen at c2b0374e03, `FORTRESS_LIBRARY=one`: thrown by `CodeGen.sayWhat`, which `CodeGen.leave` calls for a kind of node that it has no method for. `CaseExprDesugarer` applies the operator as a function, and not by an `OpExpr`; `compiler/TreeCheck.java` lists that kind as open. `if x = n` in its place compiles and runs, and so does a `case` at a type with its own `=`, also `ZZ64` beside `ZZ32`. No gated test yet. Workaround: write the `if`.
- The notes gained: R-1480. Seen at c2b0374e03, `FORTRESS_LIBRARY=one`: thrown by `CodeGen.sayWhat`, which `CodeGen.leave` calls for a kind of node that it has no method for. `CaseExprDesugarer` applies the operator as a function, and not by an `OpExpr`; `compiler/TreeCheck.java` lists that kind as open. `if x = n` in its place compiles and runs, and so does a `case` at a type with its own `=`, also `ZZ64` beside `ZZ32`.; they lost: R-526. At 28bcf32b31, `FORTRESS_LIBRARY=one`: 'Caused by: java.lang.NegativeArraySizeException: -1', in ASM's `Frame.merge`. `if x = n` in its place compiles and runs, and so does a `case` at a type with its own `=`, also `ZZ64` beside `ZZ32`. The general `=` is generic since 82a6177fb4; the code before it was not run.

## Row 1695, rewritten (claim, reproducer, notes)

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a method of a trait that the trait's api does not declare, beside one of its name that the api does declare, has no body in another component's object that lists the trait after another one: the trait's own component calls `z.pick(Whole)` and dies, `AbstractMethodError`; walk runs it
- Claim at the base: compiled, a method of a trait that the trait's api does not declare has no body in an object of another component that lists the trait after another one: the trait's own component calls `s.secret()` on it and dies, `AbstractMethodError`; walk runs it, and so does an object that lists the trait first
- Reproducer: `ProjectFortress/compiler_tests/XXXUnexportedMethodBesideExported.test`
- Notes now: siblings: R-1693, R-1264. Under either library. The trait's component writes each method that no api declares as a default method in an interface beside the trait's (`ClassPlan.interfaceEntries`), from which another component's object has it (`compiler_tests/UnexportedTraitMethods`). `ClassPlan.known` asks by the name alone, so one beside an exported method of its name gets none. In the one library, the subscript by `:` of `ZeroIndexed` at strings; no program has been seen to call it. The text forbids such an overload (R-1264). Workaround: declare the method in the api, or list the trait first
- The notes gained: R-1693, R-1264. Under either library. The trait's component writes each method that no api declares as a default method in an interface beside the trait's (`ClassPlan.interfaceEntries`), from which another component's object has it (`compiler_tests/UnexportedTraitMethods`). `ClassPlan.known` asks by the name alone, so one beside an exported method of its name gets none. In the one library, the subscript by `:` of `ZeroIndexed` at strings; no program has been seen to call it. The text forbids such an overload (R-1264).; they lost: 1693. At f39d660f13, under either library. An object's class extends the class of the default methods of its first supertrait, which holds every method, and forwards those of the others (`CodeGen.dumpMethodChaining`), of which it knows what the api declares. In the one library, `isNaN` and `isInfinite` of `Integral` (at `NN32` and the other number types of `FortressBuiltin`), `region` of `Index...

## Row 1696, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, an object that overloads a generic dotted method of another component's trait dies where a call must run the inherited one, …
- Claim at the base: compiled, an object that overloads a generic dotted method of another component's trait dies where a call must run the inherited one, 'NoClassDefFoundError: P$Base$DefaultTraitMethods': `m[\T\](x: Narrow[\T\])` in `object D extends Base`, `m[\T\](x: Wide[\T\])` in `Base`; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/OverloadedImportedMethod.test`
- Notes now: fixed `0336ea678`; a plain trait below which an object with static parameters overloads the method, by rung M, R-1354; full text: history, R-1696
- The notes gained: fixed `0336ea678`; a plain trait below which an object with static parameters overloads the method, by rung M, R-1354; full text: history, R-1696; they lost: siblings: 1464. At f39d660f13, under either library. The object's dispatch method names the inherited declaration's trait as one of the program's own component: `OverloadSet.generateClosureTableOwner` (`OverloadSet.java:2926-2938`) makes the class's name with the component being compiled. The object's own declaration runs. `Diag` of `explorations/run-c4/src/FlatArrays.fss` has such an arm for `...

## Row 1697, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a functional method whose result a subtrait narrows dies, `AbstractMethodError`, where a component that knows only the supertrait calls it …
- Claim at the base: compiled, a functional method whose result a subtrait narrows dies, `AbstractMethodError`, where a component that knows only the supertrait calls it on an object that lists the subtrait second: `mix(self, other: Colour): Pastel` in `Pastel`, on `object Second extends { Named, Pastel }`; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/FunctionalNarrowedOfImported.test`
- Notes now: fixed `b8a0323de`; full text: history, R-1697
- The notes gained: fixed `b8a0323de`; full text: history, R-1697; they lost: siblings: 1603, 1687, 1623. At f39d660f13, under either library. `CodeGen.laterSupertraitBridges` writes the bridge to the narrower result for dotted methods alone: it leaves out each method with `self` among its parameters (`CodeGen.java:1482-1484`). The same program with a dotted `mix` runs, and so does an object that lists `Pastel` first. In a component that sees `Pastel` too, the arm for `P...

## Row 1708, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: compiled, a function over `Any` dies where it is passed at the type of a function of several parameters or of one tuple, `ClassCastException`: `atTwo(show)` for `show(x: Any): String` and `atTwo(f: (ZZ32, ZZ32) -> String)`
- Reproducer: `ProjectFortress/compiler_tests/XXXFunctionOverAnyAtPairArrowCompiled.test`
- Notes now: siblings: R-851, R-1084. An arrow type is contravariant in its parameter type, so the call is valid; walk runs it. Under both libraries, also on 04d3f8648b. So dies a type parameter fixed at a pair: `app(kind, p)` for `app[\T\](f: T -> String, x: T)`. By reading: `castTo` of the pair's arrow class casts the closure to the arrow of two objects (`runtimeSystem/InstantiatingClassloader.java:1470` at 23f5436ec4), which a closure of one parameter does not implement; no wrapper makes the pair. At `() -> String`, `show` runs. Workaround: `fn (a: ZZ32, b: ZZ32): String => show(a, b)`. So dies `h = pr`, `h((1, 2))` for `pr(p: (ZZ32, ZZ32))` beside `pr(x: Any)`: the value is one function over `Any`.
- The notes gained: So dies `h = pr`, `h((1, 2))` for `pr(p: (ZZ32, ZZ32))` beside `pr(x: Any)`: the value is one function over `Any`.

## Row 1717, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a reference with written static arguments to a name of several generic declarations dies where it is passed at a parameter of an arrow type: …
- Claim at the base: compiled, a reference with written static arguments to a name of several generic declarations dies where it is passed at a parameter of an arrow type: `at5(pick[\2\])` for `pick[\nat n\](): ZZ32` beside `pick[\nat n\](x: ZZ32): ZZ32` and `at5(f: ZZ32 -> ZZ32)`; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/WrittenReferenceOverloadedGeneric.test`
- Notes now: fixed `0336ea678`; full text: history, R-1717
- The notes gained: fixed `0336ea678`; full text: history, R-1717; they lost: siblings: R-559, R-1009, R-1489, R-1632. The run dies, 'Unable to read serialized data for ... Intersection'. `CodeGen.forFnRef` names a generic reference's template by its overloading schema, here the intersection of the declarations' arrows; the branch without static arguments takes the declaration that the parameter's arrow type takes (`declarationReceivedAt`), this one does not. Where size...

## Row 1724, rewritten (claim, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator refuses an object's own `m(x: ZZ32)` beside an inherited `m(xs: ZZ32...)`, which walk runs; and the checker takes the inherited one for replaced, since it reads a varargs parameter there as a plain one of its element type
- Claim at the base: the compiler reads an inherited method's varargs parameter as a plain one of its element type where it asks whether a type's own method replaces it: an object's own `m(x: ZZ32)` beside an inherited `m(xs: ZZ32...)` compiles, and its class fails verification
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryOwnMethodBesideVarargs.test`
- Notes now: siblings: R-1086. The refusal is R-1086's, 'Can't compile a varargs method beside another of its name with as many parameters yet' (`ClassPlan.varargsBesideAnother`). `STypesUtil.paramToType` gives a varargs parameter its element type, so `providedAndOverridden` takes the two for equal parameter types. The overloading check then misses the inherited one: it accepts `m(x: Any)` and `m(xs: ZZ32...)` inherited by an object whose own `m()` and `m(x: ZZ32)` leave their overlap at two arguments open (`explorations/compile-ladder/rung-walk-load-check-override-any/probes/OwnMethodHidesVarargs.fss`), a program that walk refuses.
- The notes gained: The refusal is R-1086's, 'Can't compile a varargs method beside another of its name with as many parameters yet' (`ClassPlan.varargsBesideAnother`). `STypesUtil.paramToType` gives a varargs parameter its element type, so `providedAndOverridden` takes the two for equal parameter types. The overloading check then misses the inherited one: it accepts `m(x: Any)` and `m(xs: ZZ32...)` inherited by an object whose own `m()` and `m(x: ZZ32)` leave their overlap at two arguments open (`explorations/compile-ladder/rung-walk-load-check-override-any/probes/OwnMethodHidesVarargs.fss`), a program that walk refuses.; they lost: `STypesUtil.paramToType` gives a varargs parameter its element type, so `providedAndOverridden` takes the two for equal parameter types: 'VerifyError: Operand stack underflow'. The overloading check then misses the inherited one: `m(x: Any)` and `m(xs: ZZ32...)` inherited by an object whose own `m()` and `m(x: ZZ32)` leave their overlap at two arguments open are accepted (`explorations/compile-...

## Row 1729, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a call through the trait of a method that an override of one parameter of type `Any` overrides runs the override where the object's own …
- Claim at the base: compiled, a call through the trait of a method that an override of one parameter of type `Any` overrides runs the override where the object's own narrower method of the overridden one's number of parameters takes the arguments too: `override m(x: Any)` beside `m(a: Ci, b: Ci)` in `O`
- Reproducer: `ProjectFortress/compiler_tests/OverrideAnyBesideOwnNarrower.test`
- Notes now: fixed `b8a0323de`; full text: history, R-1729
- The notes gained: fixed `b8a0323de`; full text: history, R-1729; they lost: siblings: R-1310, R-1652. `t.m(c, c)` for `t: T = O`, `T`'s `m(a: Sh, b: Sh)` and `c: Sh = Ci`. The bridge from the overridden method (`CodeGen.tupleMakingBridge`) calls the override's name at one parameter, whose dispatch holds the methods of one parameter alone, R-1310's grouping; an override of two parameters there reaches the narrower one. Before the bridge the compile died (R-1652). Walk r...

## Row 1740, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, an object runs a method that its supertrait has replaced, without an error: `object One[\E extends Object\] extends { Named, Seq[\E\] }` …
- Claim at the base: compiled, an object runs a method that its supertrait has replaced, without an error: `object One[\E extends Object\] extends { Named, Seq[\E\] }` runs the `same` of `Seq`'s conditional parent, where `Seq` declares `same` again at the same parameter type; walk runs `Seq`'s
- Reproducer: `ProjectFortress/compiler_tests/ConditionalParentOverloadInherited.test`
- Notes now: fixed `b8a0323de`; its first half, compiler_tests/LaterSupertraitConditionalParent; full text: history, R-1740
- The notes gained: fixed `b8a0323de`; its first half, compiler_tests/LaterSupertraitConditionalParent; full text: history, R-1740; they lost: siblings: R-774, R-1464. Either library, also on 04d3f8648b. With `same(o: Object)` in the parent the call overflows the stack. The object names `Seq` as a later supertrait, and its class forwards each declaration that no other replaces (`STypesUtil.allMethodsNotReplaced`, `STypesUtil.scala:2214` at f54c946765); there `Seq[\E\]` does not lie below its conditional parent, since the object's own...

## Row 1741, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a dotted method called through `trait AnyBox comprises { Box[\E\] } where [\E\]` runs `AnyBox`'s body, without an error, where `Box[\E\]` …
- Claim at the base: compiled, a dotted method called through `trait AnyBox comprises { Box[\E\] } where [\E\]` runs `AnyBox`'s body, without an error, where `Box[\E\]` overloads it at `Box[\E\]` and the argument is one: `x.cat(y)` for two values of `Box[\ZZ32\]`; walk runs `Box`'s
- Reproducer: `ProjectFortress/compiler_tests/ComprisesWhereDottedOverload.test`
- Notes now: fixed `b8a0323de`; full text: history, R-1741
- The notes gained: fixed `b8a0323de`; full text: history, R-1741; they lost: siblings: R-1430. Either library, also on 04d3f8648b, at one result type or a narrower one. `Box`'s class gets no dispatch method: `CodeGen.dumpOverloadedMethodChaining` (`CodeGen.java:2215` at f54c946765) compares the domains as schemas over `E`, and `AnyBox` lies below `Box[\E\]` at some `E`, so `Box`'s `cat` counts as one that shadows. Right without the clause, for a functional method, whose...

## Row 1748, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (tools).
- Claim: `fortress run` starts a program that was only compiled with a component that was compiled since against another form of its api: after `part(x: ZZ32): …
- Claim at the base: `fortress run` starts a program that was only compiled with a component that was compiled since against another form of its api: after `part(x: ZZ32): ZZ32` became `part(x: ZZ32): String` in api and component, the program dies at the call, `NoSuchMethodError`, with no word on what to compile again
- Reproducer: `ProjectFortress/src/com/sun/fortress/repository/ProgramPartsJUTest.java`
- Notes now: fixed `13c234512`; its testAnotherInterface; full text: history, R-1748
- The notes gained: fixed `13c234512`; its testAnotherInterface; full text: history, R-1748; they lost: siblings: R-1610. By the curator's decision a compile after any change gives what a build from nothing gives; `run` compiles nothing and compares nothing, it takes the jar that each link of `bytecode_cache/` leads to. On 7f970db527, against the prelude: `PartUser` prints 2, `PartLib` is changed and compiled, `run PartUser` gives `NoSuchMethodError: ... FZZ32 PartLib.part(...FZZ32)`, and after `...

## Row 1754, rewritten (claim, notes)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a numeral at a program's number type whose size is a static parameter of the code around it dies at the call, 'NoSuchFieldError: Class ... does not have member field': `w: Word[\b\] = 5` in `five[\nat b\](): ZZ32`, for a `Word[\nat b\]` with a numeral coercion; walk prints 5
- Claim at the base: compiled, a numeral at a program's number type whose size is a static parameter of the code around it dies when the component's class loads, 'NoClassDefFoundError: b$RTTIc': `w: Word[\b\] = 5` in `five[\nat b\](): ZZ32`, for a `Word[\nat b\]` with a numeral coercion; walk prints 5
- Reproducer: `ProjectFortress/compiler_tests/XXXNumeralAtSizeParameter.test`
- Notes now: siblings: R-1694. At a type parameter, `Word[\B\]`, it runs: such a place is filled at each instance (`CodeGen.genericNumeralPlace`). `CodeGen.mentionsTypeVariable` looks for a `VarType` alone, so a type that names a size is taken for one that names no static parameter. Its coercion is called in the component's static initializer, at the size `b` by its name, and `five`'s instance at 3 looks for a field of its own. Until climb batch 46 the component's class did not load. Workaround: write the coercion's result out, `Word[\b\](5)`.
- The notes gained: a type parameter, `Word[\B\]`, it runs: such a place is filled at each instance (`CodeGen.genericNumeralPlace`). `CodeGen.mentionsTypeVariable` looks for a `VarType` alone, so a type that names a size is taken for one that names no static parameter. Its coercion is called in the component's static initializer, at the size `b` by its name, and `five`'s instance at 3 looks for a field of its own. Until climb batch 46 the component's class did not load.; they lost: 4b11603bae alike. At a type parameter, `Word[\B\]`, it runs: such a place is filled at each instance (`CodeGen.genericNumeralPlace`). `CodeGen.mentionsTypeVariable` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:9986` at c9d43626d0) looks for a `VarType` alone, so a type that names a size is taken for one that names no static parameter, and its coercion is called in the co...

## Row 1765, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: compiled, the pairs of a `typecase`'s clauses, one element type below the other's, cannot be taken apart: `(a, n) = typecase x of t: String => (Disc, …
- Claim at the base: compiled, the pairs of a `typecase`'s clauses, one element type below the other's, cannot be taken apart: `(a, n) = typecase x of t: String => (Disc, k); else => (s, k) end` is refused; walk runs it, and an `if`, a `label` and a `try` of the two pairs run compiled
- Reproducer: `ProjectFortress/compiler_tests/TypecaseTupleClauseTakenApart.test`
- Notes now: fixed `bf2c0a0b3`; full text: history, R-1765
- The notes gained: fixed `bf2c0a0b3`; full text: history, R-1765; they lost: siblings: R-1715, R-1713, R-1479. For `s: Shape`, `object Disc extends Shape`: 'Right-hand side has type OR(...), but left-hand side is a tuple of 2 variables'. The checker gives a `typecase` the raw union of its clauses' types (`scala_src/typechecker/impls/Misc.scala:768` at c9d43626d0), where an `if` gets their join, `(Shape, ZZ32)`. With declared types, `(a: Shape, n: ZZ32) = typecase ...`,...

## Row 1782, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a reference that writes the static argument of an overloaded generic function dies when its value is called, where two of the declarations …
- Claim at the base: compiled, a reference that writes the static argument of an overloaded generic function dies when its value is called, where two of the declarations take the argument: `k = mk[\ZZ32\]`, then `k()`, for `mk[\T\]()` beside `mk[\T\](x: T)`, 'Unable to read serialized data for ... Intersection'
- Reproducer: `ProjectFortress/compiler_tests/GenericOverloadedValueAtWritten.test`
- Notes now: fixed `0336ea678`; full text: history, R-1782
- The notes gained: fixed `0336ea678`; full text: history, R-1782; they lost: siblings: R-1421, R-559. On both libraries; walk runs it. A direct call `mk[\ZZ32\]()` runs, and so does the value where one declaration alone has the name. The value's class is asked for by the intersection of the arrows of the whole set, for which no template exists, read from the message, not traced. Workaround: a function expression, `fn (): String => mk[\ZZ32\]()`.

## Row 1791, rewritten (claim, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker stops at an api whose declaration has a contract that applies a function: 'A defect of the compiler, found in the tree that the type check left: ... Juxt should be gone', at the application in the api
- Claim at the base: the compiled checker stops at an api whose declaration has a contract that applies a function: '** bug! Result of typechecking still contains intermediate nodes. Api at ...'
- Reproducer: `ProjectFortress/compiler_tests/XXXApiContractApplied.test`
- Notes now: `half(x: ZZ32): ZZ32 requires { isPositive(x) }` in an api that a component exports, with the prelude and with the one library. So too where the application is an operand, as `half(x) > 0`. The same contract in a component alone checks, and a contract of operators and variables alone checks in an api too. The tree of an exported api keeps the application that the checker rewrites in a component. Walk runs a program over such an api. Workaround: leave the contract out of the api.
- The notes gained: `half(x: ZZ32): ZZ32 requires { isPositive(x) }` in an api that a component exports, with the prelude and with the one library. So too where the application is an operand, as `half(x) > 0`. The same contract in a component alone checks, and a contract of operators and variables alone checks in an api too. The; they lost: siblings: R-1479. `half(x: ZZ32): ZZ32 requires { isPositive(x) }` in an api that a component exports, with the prelude and with the one library, also at 4b11603bae. The same contract in a component alone checks, and a contract of operators and variables alone checks in an api too. Where the application is an operand, as `half(x) > 0`, the crash is R-1479's ClassCastException. By the message, the

## Row 1792, rewritten (claim, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator refuses an object's generic method `m[\T\](x: T)` beside its varargs method `m(xs: ZZ32...)`, which walk runs: 'Can't compile a varargs method beside another of its name with as many parameters yet'
- Claim at the base: compiled against the one library, a call that runs an object's generic method `m[\T\](x: T)` beside its varargs method `m(xs: ZZ32...)` dies as the method's class loads: 'VerifyError: Operand stack underflow'
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryVarargsMethodBesideGeneric.test`
- Notes now: siblings: R-1086, R-1506, R-1724. Against the one library. `ClassPlan.varargsBesideAnother` counts each generic method as one that the varargs one's arguments can fit. The same pair of functions at top level runs (`one_library_tests/VarargsBesideGenericOneParameter.test`), and so does the generic method beside `m(x: ZZ32)` in place of the varargs one. A dispatch between the two is not built: a class with both died as a call ran the generic one, 'VerifyError: Operand stack underflow'. Workaround: give the varargs method its own name.
- The notes gained: Against the one library. `ClassPlan.varargsBesideAnother` counts each generic method as one that the varargs one's arguments can fit. The same pair of functions at top level runs (`one_library_tests/VarargsBesideGenericOneParameter.test`), and so does the generic method beside `m(x: ZZ32)` in place of the varargs one. A dispatch between the two is not built: a class with both died as a call ran the generic one, 'VerifyError: Operand stack underflow'.; they lost: `O.m("s")` in an object `O`, also at 4b11603bae. A call that runs the varargs method answers right, and so does the same pair of functions at top level (`one_library_tests/VarargsBesideGenericOneParameter.test`); beside `m(x: ZZ32)` in place of the varargs one, the generic method runs. Walk runs the program. The mechanism is not read: the class that fails holds one call, of a method with fewer...

## Row 1794, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: design limit (prelude).
- Claim: compiled against the compiler's prelude, a program that imports the interpreter's library, `import FortressLibrary.{...} except { Maybe }`, itself or through an api, is refused at name binding, 'Type name may refer to: FortressLibrary.Exception, CompilerBuiltin.Exception'
- Reproducer: `ProjectFortress/tests/ImportExceptLibrarysWalk.fss`
- Notes now: siblings: R-71, R-288. The program is valid; walk and the one library run it. Both libraries are imported, so a name of both stands for two things, and one that the prelude lacks is undefined, 'DelegatedIndexed is undefined.'. An import of `FortressBuiltin`, also in an api, does so too. In `tests/`: `ImportAliasTypeWalk`, `ImportAliasFunctionWalk`, `ImportedOperatorNamedAsLibrarysWalk`, `InheritedMethodUnimportedApiWalk`, `OnDemandOperatorMethodBesideFunctionWalk`, `XXXImportAliasBesideLibrarysTypeWalk`; and `NativeHelperOwnZZ8ResultWalk` and `NativeHelperOwnZZ8SelfWalk`, to be refused for their binding. The switch-over deletes the prelude. Workaround: `FORTRESS_LIBRARY=one`.
- The notes gained: and the one library run it. Both libraries are imported, so a name of both stands for two things, and one that the prelude lacks is undefined, 'DelegatedIndexed is undefined.'. An import of `FortressBuiltin`, also in an api, does so too. In `tests/`: `ImportAliasTypeWalk`, `ImportAliasFunctionWalk`, `ImportedOperatorNamedAsLibrarysWalk`, `InheritedMethodUnimportedApiWalk`, `OnDemandOperatorMethodBesideFunctionWalk`, `XXXImportAliasBesideLibrarysTypeWalk`; and `NativeHelperOwnZZ8ResultWalk` and `NativeHelperOwnZZ8SelfWalk`, to be refused for their binding.; they lost: runs it, and so does the one library. The prelude is imported beside the library that the program names, so a name of both stands for two things, and one that the prelude lacks is undefined, 'DelegatedIndexed is undefined.': 1793 errors. An api that imports `FortressBuiltin` stops its client so too, 294 errors. In `tests/`: `ImportAliasTypeWalk`, `ImportAliasFunctionWalk`, `ImportedOperatorName...

## Row 1796, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: compiled, a call whose argument is a branch of pairs with a numeral beside a typed value runs a declaration that only a coercion of the value reaches: …
- Claim at the base: compiled, a call whose argument is a branch of pairs with a numeral beside a typed value runs a declaration that only a coercion of the value reaches: `g(if k = 1 then (k, 2) else (3, k) end)` for `k: ZZ32` runs `g(p: (ZZ64, ZZ64))` beside `g(x: Any)`
- Reproducer: `ProjectFortress/compiler_tests/JoinConvertedBesideWiderDeclaration.test`
- Notes now: fixed `d53c2829b`; full text: history, R-1796
- The notes gained: fixed `d53c2829b`; full text: history, R-1796; they lost: siblings: R-1705, R-1769. Since 20da3df3f7, with no error, on both libraries. Walk, and the written pair `g((k, 2))`, run `g(x: Any)`. Read in the code: `Functionals.numeralJoinInto` takes a join of tuples too, and `joinInto` converts `k` with the numerals, where only a numeral's own conversion may choose a declaration. Where every element is a numeral, `(1, 2)` beside `(3, 4)`, the join runs t...

## Row 1797, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: compiled, a program can stop for good at two or more threads: the class of an imported component is initialized at its first use inside `run`, and …
- Claim at the base: compiled, a program can stop for good at two or more threads: the class of an imported component is initialized at its first use inside `run`, and where a numeral's coercion there forks a task, the task waits for the class and the class for the task
- Reproducer: `ProjectFortress/compiler_tests/NumeralPlaceFilledBeforeRun.test`
- Notes now: fixed `13c234512`; full text: history, R-1797
- The notes gained: fixed `13c234512`; full text: history, R-1797; they lost: siblings: R-979, whose repair this undoes, and R-1751. Since 7ab68ae34c, on both libraries; d0b2d3534e prints 514229. `InstantiatingClassloader.componentJar` asks for a jar `X.jar`, and the class path gives the store's `X-<hash>.jar`, so no imported component is initialized before `run`. The program ends at one thread. An imported coercion's output also comes after the program's first line, and...

## Row 1800, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: FIXED. Class: implementation gap (codegen).
- Claim: compiled, a captured variable whose type is a union dies when the closure is made, 'NoSuchMethodError: void …
- Reproducer: `ProjectFortress/compiler_tests/UnionTypeValue.test`
- Notes: fixed `1af6cf137`; full text: history, R-1800

## Row 1801, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator refuses a call at an assumption of a generic trait whose static argument is a tuple type, where a parameter has the trait's type parameter as its type: `(q asif Tagged[\(ZZ32, ZZ32)\]).stamp((1, 2))`, "Can't find the body that ..."; walk runs the trait's body
- Reproducer: `ProjectFortress/compiler_tests/XXXAsIfTupleStaticArgumentCompiled.test`
- Notes: siblings: R-818. `CodeGen.emitBodyGivenBy` looks for the body by the call's JVM parameters: the body takes its one parameter of type `T` as one value, and the call has the tuple's two elements. At a static argument that is no tuple type it runs (`compiler_tests/AsIfGenericTraitParamCompiled`).

## Row 1802, opened

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: a block of more than about 175 local variables crashes both paths, `StringIndexOutOfBoundsException: Range [0, 532) out of bounds for length 531`, before the program runs
- Reproducer: `ProjectFortress/tests/XXXManyLocalVariables.fss`
- Notes: On ad3f58c981 too, compiled and under walk; 170 run, 180 do not. The writer of the syntax tree indents each line by a substring of one string of 531 blanks (`Printer.indent`, `ProjectFortress/src/com/sun/fortress/nodes_util/Printer.java:65`), and each local variable's scope lies in the one before, three blanks deeper. Any other nesting as deep dies so too. Workaround: put part of the block in a function.

## Row 1803, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a `case` inside a `case`, in a clause or as its condition, stops the compile: 'A defect of the compiler, found in the tree that the desugaring left: ... CaseExpr should be gone'; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXCaseInCase.test`
- Notes: siblings: R-1480, R-1690. `CaseExprDesugarer.forCaseExpr` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/CaseExprDesugarer.java`) rewrites the outer `case` and does not go into its parts; before the check of the tree, the code generator stopped at the inner one, 'Can't compile CaseExpr'. The rewrite of a `case` in the checker cures it (`explorations/perf-probes/tree-check/REPORT.md`, section 6). Workaround: put the inner `case` into a function of its own.

## Row 1804, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path an ascription inside an ascription stops the code generator, `(x typed ZZ32) typed Object`: 'Can't compile AsExpr'; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXAscriptionInAscription.test`
- Notes: siblings: R-392. `TypeAscriptionDesugarer.forAsExpr` answers the inner expression without going into it. `AfterTypeChecking.test` type checks two such programs, `Compiled9.t` and `Compiled9.u`, and compiles neither. Workaround: bind the inner value to a variable.

## Row 1805, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a `typecase` or a `label` at an expected arrow type where one result is a function whose type only a coercion takes there, beside one that has the type: `String => same else => wide end` at `ZZ32 -> ZZ64`; an `if` of the two compiles, and walk runs all three
- Reproducer: `ProjectFortress/compiler_tests/XXXArrowResultsCoerced.test`
- Notes: siblings: R-1083. 'Function body has type OR(ZZ32->ZZ32,ZZ32->ZZ64), but declared return type is ZZ32->ZZ64.' The text lists a clause of a `typecase` and an `exit`'s value beside a branch of an `if` as places with the expected type of the whole. The checker coerces an `if`'s branches one by one, and the results of the two others as one value of their union, only where its types exclude each other (`CoercionOracle.checkCoercionUnion`), as two arrow types do not. At ad3f58c981 too. Workaround: write the function expression, `fn (x: ZZ32): ZZ64 => same(x)`.

## Row 1806, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a native binding with a contract loads and stops at its first call: `neg(x: ZZ32): ZZ32 requires { x > 0 }` bound to `simpleIntArith.intNeg`, 'Cannot evaluate the node NativeOperation'
- Reproducer: `ProjectFortress/tests/XXXNativeHelperContractWalk.fss`
- Notes: siblings: R-781. Walk's rewrite puts the contract's checks and the body into one block (`interpreter/rewrite/DesugarerVisitor.java`, `forFnDecl`), and the loader looks for a native that is the whole body (`interpreter/glue/NativeApp.java`, `checkAndLoadNative`). Before the rung the call ended in the library's `fail`, 'Implementation should not invoke builtinPrimitive'. The code generator refuses every function with a contract. No library binding has one. Workaround: a function with the contract that calls the binding. Compiled, the program stops at R-701.

## Row 1807, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk refuses at load a native binding whose declared result is wider than the helper's, which the compiled path runs: `neg(x: ZZ32): Number` bound to `simpleIntArith.intNeg`, 'no Java type carries the declared result type.'; and one without a result type, 'Please specify a Fortress return type.'
- Reproducer: `ProjectFortress/tests/XXXNativeHelperWiderResultWalk.fss`
- Notes: siblings: R-864. The checker asks whether the row's type is below the declared one (`scala_src/typechecker/impls/Natives.scala`, `gives`), walk whether it is the declared one (`interpreter/glue/StaticNativeApp.java`, `gives`): when walk makes the closure, the types' `extends` clauses may not be read yet. No library binding has the shape. Workaround: declare the helper's own type.

## Row 1808, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: the helper `stringOps.typeName` names a function value by its closure's class and `()` as `Void`, where walk's own operation in its place gives the type: bound over `Any` or an arrow type, `fn@6:20-42` for `fn (x: ZZ32): ZZ32 => x`, under walk `ZZ32->ZZ32`; `Void`, under walk `()`
- Reproducer: none
- Notes: siblings: R-321. The library binds the helper in `Object`'s `ilkName` alone, and neither value is an `Object`, so only a program's own binding shows it. Command: compile and run, and walk, a program with `nameOf(p: ZZ32 -> ZZ32): String = builtinPrimitive("com.sun.fortress.nativeHelpers.stringOps.typeName")`.

## Row 1809, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled and under walk, a trait's method that its api does not declare is replaced, in silence, by a method of its name in an object of another component: the trait's component calls `s.secret(x)` and runs the object's own `secret`
- Reproducer: `ProjectFortress/compiler_tests/XXXUnexportedMethodName.test`
- Notes: siblings: R-1695, R-1264. Under walk: `tests/XXXUnexportedMethodName.fss`. A declaration that satisfies no exported one is not visible outside its component, and the designers' dispatch paper says that the two methods "should not interact" (`Papers/Dispatch/body.tex`, "Conclusions and Future Work"). The JVM name and walk's lookup hold the method's name and no component. So an object that lists after another trait two traits of one component, each with its own unexported `tag()`, dies, `IncompatibleClassChangeError` (`explorations/perf-probes/class-plan/programs/UnexportedTwoTraits.fss`).

## Row 1810, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a call runs a plain method beside a varargs one that has fewer parameters and is more specific at the run-time types: `T.tag("a", y, y)`, for `y: Object` that holds a string, runs `tag(x: Object, y: Object, z: Object)` beside `tag(x: Object, rest: String...)`
- Reproducer: `explorations/perf-probes/class-plan/programs/VarargsBesideMoreParameters.fss`
- Notes: siblings: R-1086, R-1726. The sets of a type's dispatch methods are keyed by the number of JVM parameters, a varargs one counted once, so neither stands in the other's. The expansion at three arguments, `(Object, String, String)`, is more specific than `(Object, Object, Object)`. Walk runs it. For functions, `CodeGen.partitionByArgCount` holds the expansions. Workaround: another name for the varargs method.

## Row 1811, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a type with two methods that take the same arguments at one instance is refused where that instance is made, and the compiled path runs the more specific one as written: `m(x: T)` beside `m(x: Object)` in `object Q[\T extends Object\]()`, at `Q[\Object\]()`
- Reproducer: `ProjectFortress/compiler_tests/MethodsMeetAtInstance.test`
- Notes: siblings: R-1244. The two paths have to give one answer. The team's paper of 2012 makes the choice between two declarations on them as they are written (`Papers/Welterweight/inference.tick`, lines 9 to 17), and their type checker judges a type once, with its parameters open, and accepts the program. Walk compares the two at the instance: 'Overloading of … and … fails because their parameter lists have the same types'. So with functional methods too. The reproducer's program shows it, run under walk.

## Row 1812, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: FIXED. Class: implementation gap (codegen).
- Claim: compiled, a functional method that an object inherits at an instance of its trait overflows the stack beside the object's own: `name(self, x: Object)` …
- Reproducer: `ProjectFortress/compiler_tests/FunctionalMethodAtSwappedInstance.test`
- Notes: fixed `b8a0323de`; full text: history, R-1812

## Row 1813, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: FIXED. Class: implementation gap (codegen).
- Claim: compiled, of two generic methods whose bounds alone differ, beside an inherited third, a call at the wider one's type runs it where the argument is …
- Reproducer: `ProjectFortress/compiler_tests/GenericMethodBoundsBesideInherited.test`
- Notes: fixed `b8a0323de`; full text: history, R-1813

## Row 1814, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call of a functional method that an instance of its type makes alike to another overflows the stack where a third is more specific: `pick(self, x: Object)`, `pick(self, x: T)` and `pick(self, x: S)` in `object Shelf[\T extends Object, S extends T\]`, at `Shelf[\Object, Apple\]`
- Reproducer: `ProjectFortress/compiler_tests/XXXFunctionalMethodChainMeetsAtInstance.test`
- Notes: siblings: R-1244, R-1389. 'java.lang.StackOverflowError'; before, the class did not load, 'ClassFormatError'. Walk refuses the instance (R-1811). The component keeps one table of closures for each declaration, and the dispatch that the declaration heads and its own code, two templates, share it (`RTHelpers.loadClosureClass`, read in the code). Dotted methods in such a chain run (`compiler_tests/MethodChainMeetsAtInstance`).

## Row 1815, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call of two functional methods that an instance makes alike in their parameters, the more specific one with the narrower result, dies, `NoSuchMethodError`: `name(self, x: Object): Object` beside `name(self, x: T): String` in `trait Named[\T extends Object\]`, at `Kind[\Object\]`
- Reproducer: `ProjectFortress/compiler_tests/XXXFunctionalMethodMeetsNarrowerResult.test`
- Notes: siblings: R-1244. At ad3f58c981 too. Walk refuses the instance (R-1811). The call names the dispatch of the two at the more specific one's result, and the component writes it at the other's.

## Row 1816, opened

- Section: 3. Traits, objects and components. Status: FIXED. Class: implementation gap (codegen).
- Claim: compiled, of two methods that no api declares, a trait's and its subtrait's more specific one, an object of another component runs the wider, in …
- Reproducer: `ProjectFortress/compiler_tests/UnexportedMethodBesideSupertrait.test`
- Notes: fixed `b8a0323de`; full text: history, R-1816

## Row 1817, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses as ambiguous a call that a method which the object overrides and the object's own narrower one both take: `Narrow.kind(Lemon)`, `override kind(x: Object)` and `kind(x: Fruit)` in `Narrow` over the trait's `kind(x: Citrus)`
- Reproducer: `ProjectFortress/compiler_tests/XXXOverrideBesideOwnNarrower.test`
- Notes: siblings: R-1760, R-694. 'Ambiguous method invocation Narrow.kind', at ad3f58c981 too; walk runs the object's narrower one. The overridden declaration is not inherited, so it is no candidate, and `kind(x: Fruit)` is the more specific of the two that remain.

## Row 1818, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: FIXED. Class: implementation gap (codegen).
- Claim: compiled, a method that a type inherits through an operator parameter is held under the parameter's name, not the operator's: `A BOXPLUS "s"` runs the …
- Reproducer: `ProjectFortress/compiler_tests/OperatorParameterMethods.test`
- Notes: fixed `b8a0323de`; full text: history, R-1818

## Row 1819, opened

- Section: 3. Traits, objects and components. Status: FIXED. Class: implementation gap (codegen).
- Claim: compiled, a trait with a method `m()` beside `m(x: Node)`, `Node` the trait itself, both with the same result, does not load: 'ClassFormatError: …
- Reproducer: `ProjectFortress/compiler_tests/MethodBesideOneTakingItsTrait.test`
- Notes: fixed `b8a0323de`; full text: history, R-1819

## Row 1820, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, two traits of one component each narrow a method that no api declares, at types that exclude each other: a call on an object of another component that has both traits dies, 'IncompatibleClassChangeError: Conflicting default methods'
- Reproducer: `ProjectFortress/compiler_tests/XXXUnexportedMethodsOfTwoTraits.test`
- Notes: siblings: R-1695, R-1809. At ad3f58c981 it ran the first trait's choice, in silence; walk runs the right one. An object of the traits' component answers right. Each trait's component writes its choice as a default method, and the object's component, which does not know of the methods, writes none (`ClassPlan.interfaceEntries`), so the JVM finds two and neither is below the other. Two traits that each replace the method at the same parameter types are the ambiguous case of it, which no component refuses. Workaround: declare the method in the api.

## Row 1821, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call runs a method whose `where` clause does not hold at the receiver's static argument, where a wider one applies: `First[\String\]().kind("s")` runs `kind(x: T): String where { T extends Shape }`, not `kind(x: Object)`
- Reproducer: `ProjectFortress/compiler_tests/XXXMethodConditionInDispatch.test`
- Notes: siblings: R-777, R-1587, R-774. The checker leaves the method out, and the dispatch of the receiver's class tests the arguments' types and no condition on the type's own static parameters. Walk does the same. So at ad3f58c981 where the object lists the trait first; where it listed it later, the object had no dispatch: it ran `kind(x: Object)` also where the condition holds. A condition in dispatch is Step 4 of `explorations/reviews/size-conditions-design-2026-12-18.md`.

## Row 1822, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call of a functional method that an operator parameter names dies where a subtrait declares the method again: `m + "s"` for `object Plus extends Mon[\String, +\]`, 'ClassCastException'
- Reproducer: `ProjectFortress/compiler_tests/XXXOperatorParameterMethodRedeclared.test`
- Notes: siblings: R-1486, R-1818. At ad3f58c981 too. The component's dispatch among the two declarations finds the static arguments of the subtrait's from the values, and no run-time type holds an operator, so it asks for `Mon` at `()` in its place (`OverloadSet.generateCall`). Without the second declaration the call runs. Under walk the call stops, by R-1519.

## Row 1823, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call that infers the static arguments of a trait with an operator parameter dies for an object that has the trait through another such trait: `kind[\T\](x: Mag[\T, BOXPLUS\])` at `object Through extends Mid[\String, BOXPLUS\]`, 'AbstractMethodError'
- Reproducer: `ProjectFortress/compiler_tests/XXXRunTimeTypeThroughOperatorTrait.test`
- Notes: siblings: R-1572. At ad3f58c981 too. The class of the object's run-time type lacks the methods that give the static arguments of the trait above, `Mag❮⊞❯$RTTIi`. An object that lists the trait itself has them, and so has one below a trait with a size in the operator's place. The cause was not looked for.

## Row 1824, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator stops at two generic methods of one name in a generic trait where one's bound names the trait's static parameter: `put[\X extends T\](x: X, y: Object)` beside `put[\X extends T\](x: X, y: String)` in `Basket[\T\]`, 'Bad Scoping of static parameters'
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericMethodBoundedByItsTraitParameter.test`
- Notes: siblings: R-854, R-1465. At ad3f58c981 too; walk runs it. The arm of a dispatch lists a method's own static parameters before its trait's, and takes a bound that is a later one for bad scoping (`OverloadSet.generateCall`). The trait's arguments are found from the receiver, before the method's, so the bound could be tested. Second shape: an object below the trait at an instance, `Wicker extends Basket[\Fruit\]`, stops the checker, 'T is not in the kind env'.

## Row 1825, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker overflows the stack where a type gives one argument for the two static parameters between which a trait has a condition: `trait Low[\T, S\] extends { Top where { S extends T } }` and `object Both[\T\]() extends Low[\T, T\]` with an overload of `Top`'s method
- Reproducer: `ProjectFortress/compiler_tests/XXXConditionBetweenOneArgument.test`
- Notes: siblings: R-773, R-803. At ad3f58c981 too; walk runs it. The condition becomes `T extends T`, which the checker adds to the bounds of `T`; its exclusion test then follows the bound to `T` without end (`TypeAnalyzer.pExc`, `normConjunct`). Without the overload the program checks.

## Row 1826, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a function expression without a declared result whose body is a tuple of which one element throws dies where its closure is made, `NoClassDefFoundError: java/lang/Object$RTTIc`: `pairing = fn (n: ZZ32) => (n, throw Stop)`; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXThrowInFunctionResultTuple.test`
- Notes: siblings: R-408, R-559. The result's type is `(ZZ32, BottomType)`. `NamingCzar` writes `BottomType` as `java/lang/Object`, so the static initializer of `AbstractArrow⟦FZZ32,Tuple⟦FZZ32,Object⟧⟧`, which the class loader makes, asks for a run-time type class that no class is. Linked by `ThrowInFunctionResultTupleLink.test`. A tuple with a throw that stands in the code around it runs (`ThrowInTupleCompiled`). Workaround: declare the result, as `fn (n: ZZ32): (ZZ32, ZZ32) => (n, throw Stop)`.

## Row 1827, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: compiled, a value of one type parameter that stands where another, its bound, is wanted dies when both are instantiated at arrow or tuple types: `(hold[\ZZ32 -> Any, ZZ32 -> ZZ32\](f, g))(2)` for `hold[\T, U extends T\](x: U, y: T): T = first[\T\](x, y)`; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXVariableBelowVariableAtArrow.test`
- Notes: siblings: R-559. A closure and a tuple implement the interface of their own type alone, so the value needs a `castTo` there. The template has a `CHECKCAST` of the variable's name, and the class loader makes a `CHECKCAST` of the instance's interface of it (`runtimeSystem/MethodInstantiater.visitTypeInsn`), not a `castTo`: `ClassCastException`, at ad3f58c981 too. Linked by `VariableBelowVariableAtArrowLink.test`. Workaround: a function expression of the wider type.

## Row 1828, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: FIXED. Class: implementation gap (codegen).
- Claim: compiled, an object with an operator among its static parameters dies at the call of its overloaded generic dotted method, 'NoClassDefFoundError: …
- Reproducer: `ProjectFortress/compiler_tests/OprArmOfOwner.test`
- Notes: fixed `b8a0323de`; the test's plain form in c2b0374e03; full text: history, R-1828

## Row 1829, opened (changed after the landing)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker crashes, 'T is not in the kind env', where a call's argument or operand is a reference to a generic function whose undeclared result is a union: `app(orNone)` for `orNone[\T extends Any\](x: T, b: Boolean) = if b then x else "none" end`; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXUnionResultReference.test`
- Notes: siblings: R-1009, R-1012. The call first asks whether the reference's generic arrow type lies below the parameter's (`Functionals.checkApplicableWithoutInference`), and `TypeAnalyzer.normalize` reduces the union in it, so it asks for the bounds of `T`, which only the arrow type declares. ad3f58c981 crashes the same way. A variable, a result or a tuple's element of a declared arrow type takes the reference (runs at `f65be402a1`). Workaround: write the static argument, `app(orNone[\String\])`.

## Row 1830, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiler refuses a name without a type bound to a reference whose static argument makes the undeclared result's union smaller, 'A defect of the compiler ... LValue holds a type that is not in normal form': `f = orNone[\String\]`, the result `if b then x else "none" end` for `x: T`; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXUnionResultReferenceBound.test`
- Notes: siblings: R-1829. The reference's type keeps the result as it is declared, `(String, Boolean)->OR(String,String)`, by which the code generator names the closure's method, and whatever takes over the type of a value takes that. Before the check of the tree came, the program died at the run, `NoSuchMethodError`. What it needs: the reference as a value has the reduced type, and the code generator casts the closure to it. Workaround: declare the name's type, `f: (String, Boolean) -> String = orNone[\String\]`.

## Row 1831, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: compiled, an object made at the union of a type parameter and another type is not of the type at the one type that the union is equal to, and a call runs the wrong declaration in silence: `Cell(if b then x else "none" end)` for `x: T`, at `String`, is no `Cell[\String\]`; walk's is
- Reproducer: `ProjectFortress/compiler_tests/XXXUnionStaticArgument.test`
- Notes: siblings: R-559, R-1472. The instance's class is named by the static argument's spelling, `Cell⟦Union⟦String,String⟧⟧`; so too where one type lies below the other, and where two unions name their types in another order, also outside a generic: `Cell(z)` and `Cell(w)` for `z` of `if b then one() else str() end` and `w` of its arms exchanged. ad3f58c981 runs this last form alike; the others died. A cast to the reduced type is a `ClassCastException`. Needed: one spelling for each union within a static argument, reduced where stamping puts the arguments in (`InstantiationMap`), the checker's order beside it; `src/Union.java` asks at its factory where to canonicalize.

## Row 1832, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: the library's `closure` and `closure2` write `BIG UNION[\T\]` at a `T` without a bound, where the operator asks `T extends StandardTotalOrder[\T\]`: the compiled checker refuses `Library/SetClosure.fss` at three places
- Reproducer: none
- Notes: siblings: R-1466. `FORTRESS_LIBRARY=one bin/fortress compile Library/SetClosure.fss`: 'SetClosure.fss:53:17-26: Ill-formed call of BIG CUP: The static argument T does not satisfy the corresponding bound StandardTotalOrder[\T\].', the same at :63 and :64, 'File SetClosure.fss has 3 errors.' The operator is `Library/Set.fsi:59-60`. The text is the team's, unchanged. By R-1466 `Set`'s api is unbounded and its component bounded, so the bound of `closure` waits on that row's answer. Walk not tried.

## Row 1833, opened

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED. Class: implementation gap (parser).
- Claim: the place that an error gives ends before its code does, by one column at a name, a numeral or a call, by two at a string literal: `aaa` at columns 26 to 28 is told as 26-27, `size(aa)` at 26 to 33 as 26-32, `"text"` at 15 to 20 as 15-18
- Reproducer: `ProjectFortress/compiler_tests/XXXErrorsOfEveryStage.test`
- Notes: siblings: R-359, R-1834. `fortress typecheck` of `id(aaa: ZZ32): String = aaa` gives ':26-27: Function body has type ZZ32, but declared return type is String.', at ad3f58c981 too. A string literal's rule makes the span from `yyStart` and `yyCount` (`parser/Literal.rats`, `StringLiteralExpr`), and it is as long as the text without its quotes; why each is short was not looked into. The test pins a literal's place, among others.

## Row 1834, opened

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED. Class: implementation gap (parser).
- Claim: an error at an operator application gives the place of one operand, not of the whole: `aa + bb` at columns 35 to 41 is told as 35, `-aa` at 25 to 27 as 26, and `aa + bb + aa` at 37 to 48 as 42-37, which ends before it begins
- Reproducer: `ProjectFortress/compiler_tests/XXXErrorsBesideRefusedApi.test`
- Notes: siblings: R-359, R-1833. `fortress typecheck` of `two(aa: ZZ32, bb: ZZ32): String = aa + bb` gives ':3:35: Function body has type ZZ32, but declared return type is String.', at ad3f58c981 too. A comparison has its whole place, `aa < 3` at 25 to 30 as 25-30. The test pins `22:25` for `c ODOT "one"`. Where the span is made was not looked into.

## Row 1835, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: FIXED. Class: implementation gap (codegen).
- Claim: compiled, a call of a closure, of a local function or of a method whose result is the empty type fails the JVM's verification where a value of another …
- Reproducer: `ProjectFortress/compiler_tests/ClosureNeverReturnsCompiled.test`
- Notes: fixed `d53c2829b`; full text: history, R-1835

## Row 1836, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: FIXED. Class: implementation gap (codegen).
- Claim: compiled, an assignment to a variable that an api exports is dropped, with no message, where nothing of the component reads the variable before it: …
- Reproducer: `ProjectFortress/compiler_tests/AssignImportedUnreadCompiled.test`
- Notes: fixed `d53c2829b`; full text: history, R-1836

## Row 1837, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: FIXED. Class: implementation gap (codegen).
- Claim: compiled, an overloaded function's name in a tuple or as the value at the end of a branch, a clause or a `try`, or as an `exit`'s value, stops the run …
- Reproducer: `ProjectFortress/compiler_tests/OverloadedFnValueInBranch.test`
- Notes: fixed `d53c2829b`; full text: history, R-1837

## Row 1838, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: FIXED. Class: implementation gap (codegen).
- Claim: the compile stops, 'Error trying to close method scope', at a `typecase` without an `else` clause that stands in a clause of another `typecase` or is …
- Reproducer: `ProjectFortress/compiler_tests/TypecaseInClauseNoMatch.test`
- Notes: fixed `d53c2829b`; full text: history, R-1838

## Row 1839, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: FIXED. Class: implementation gap (codegen).
- Claim: the compile stops at names with types bound to an `if`, a `typecase`, a `try` or a `label` whose results are tuples of unlike types: `(s: Shape, n: …
- Reproducer: `ProjectFortress/compiler_tests/TypedTupleBindingUnlikeBranches.test`
- Notes: fixed `d53c2829b`; full text: history, R-1839

## Row 1840, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a numeral in a written pair that is one of several arguments does not reach the more specific declaration that takes it: `beside(k, (w, 2))` for `w: ZZ64` runs `beside(x: ZZ32, p: Any)` beside `beside(x: ZZ32, p: (ZZ64, ZZ64))`
- Reproducer: `ProjectFortress/tests/XXXNumeralInPairArgumentWalk.fss`
- Notes: siblings: R-1558. The pair as the only argument, `alone((w, 2))`, and a pair of two `ZZ64` values run the right declaration. So does the compiled path in each case, on both libraries. A dotted method chooses in the same way. No error tells of it. Workaround: write the numeral's type, `two: ZZ64 = 2`.

## Row 1841, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses an assignment to several variables whose right side is an `if` of unlike pairs, each element of its variable's type: `(s, n) := if k = 1 then (Square, k) else (Circle, "two") end` for `s: Shape` and `n: Any`; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXTupleAssignedUnlikeBranches.test`
- Notes: siblings: R-1713, R-1839. 'Right-hand side has type OR(...), but left-hand side is a tuple of 2 variables.' The type of the right side must be a subtype of the left side's, and it is one. The assignment is rewritten, before the type check, into a binding of names without types, which R-1713 is about, and an assignment of each. On both libraries, at ad3f58c981 too. Workaround: bind names with types first, `(t: Shape, m: Any) = if ...`, then assign each.

## Row 1842, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a type assumption at a type into which the expression only converts, and converts it: `kind(k asif ZZ64)` for `k: ZZ32` runs the declaration over `ZZ64`; walk refuses it when it runs, 'Type of expression, ZZ32, not a subtype of ZZ64.'
- Reproducer: `ProjectFortress/compiler_tests/AssumptionConvertsNumber.test`
- Notes: "The type of the subexpression must be a subtype of the given type." `impls/Misc.scala` checks the expression against the given type as a typed place does, where a coercion helps. At ad3f58c981 too. The test is green while the program compiles. Workaround: none needed; a typed binding says what is meant, `w: ZZ64 = k`.

## Row 1843, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: compiled, an `if` of numerals runs the declaration over `Any` beside a generic one that one numeral runs: `gen(if c then 1 else 2 end)` for `gen[\T extends ZZ64\](x: T)` beside `gen(x: Any)`; walk, and `gen(1)` compiled, run the generic one
- Reproducer: `ProjectFortress/compiler_tests/XXXNumeralJoinBesideGenericCompiled.test`
- Notes: siblings: R-1705, R-1769. No error tells of it. So also where another argument fixes the static parameter, `held[\T\](h: Holder[\T\], x: T)`. A declaration without static parameters takes the same `if` (`compiler_tests/JoinConvertedBesideWiderDeclaration`). By the text a declaration with static parameters is applicable when some instance of it is. At ad3f58c981 too. Not traced; read in the code: `DeclarationChoice.numeralAttempt`, which seeks what a numeral's own coercion reaches, asks for an argument that is a numeral, not for one whose results are. Workaround: bind the argument first, `n: ZZ64 = if ...`.

## Row 1844, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a `bool` static parameter read as a value dies, 'NoClassDefFoundError: XXXBoolParameterAsValueCompiled$b': `on[\bool b\](): Boolean = b`, called as `on[\true\]()`; walk answers `true`
- Reproducer: `ProjectFortress/compiler_tests/XXXBoolParameterAsValueCompiled.test`
- Notes: siblings: R-763, R-764. By the text such a parameter may "appear in any context that a variable of type Boolean can appear". From the message, the parameter's name is taken for a class; not traced. At ad3f58c981 too. So dies the method `unflag` of `explorations/compile-ladder/plan-42/probes/type-aliases/AliasBoolParam.fss`, which answers its own parameter.

## Row 1845, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator stops at a call dispatched over a declaration whose parameter type has a `bool` static argument, 'Only handling some static args of generic types': `pick(x: Flag[\true\])` beside `pick(x: Lamp)`, for `object Flag[\bool b\]() extends Lamp`; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXBoolStaticArgDispatch.test`
- Notes: siblings: R-307, R-411, R-763. The message is that of `OverloadSet.makeTypeStructure`, which makes the test of a dispatch's arm. At ad3f58c981 too. A value of such a type runs where no dispatch asks for the argument (`compiler_tests/BoolStaticArgRun`).

## Row 1846, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker does not find, in an object expression's method, another method that the expression alone declares: 'No such method Tw.foo' at `foo(3)` in `object extends Tw foo(x: ZZ32): ZZ32 = 3 callFoo(): String = "v: " foo(3) end`; walk runs it
- Reproducer: `explorations/compile-ladder/climb-batch-46/record/programs/ObjectExpressionOwnMethod.fss`
- Notes: siblings: R-375, R-1303. `bin/fortress compile` on the prelude, at c2b0374e03. The message names the trait, so the checker reads `self` there at the trait's type alone, by inference. Where `foo` has no written result type, no error is told and the check of the tree stops the compile, 'A defect of the compiler ... Juxt should be gone' (`ProjectFortress/tests/objectCC_shadowTest.fss:90`, both forms run). The same methods in a named object compile. No object expression compiles yet (R-375). Workaround: a named object.

## Row 1847, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker stops with a Java exception, 'Not in the trait table: Foo', at a function that overloads an imported object's constructor where the function's domain lies above the constructor's or the object is generic: `Foo(s: Any): String` beside `object Foo(x: ZZ32)`; walk runs it
- Reproducer: `explorations/compile-ladder/climb-batch-46/record/programs/FunctionBesideConstructor.fss`
- Notes: siblings: R-1087, R-1848. At ad3f58c981 and c2b0374e03, on the prelude. By the stack, `OverloadingChecker.returnTypeCheck` compares the two result types, and the constructor's is `Foo` without its api, which the client's trait table does not hold. `Foo(s: String)` beside the same object compiles and runs. For `object Bax[\T\](x: T)`, `Bax(s: ZZ32, k: ZZ32)` is enough. Workaround: a name of its own for the function.

## Row 1848, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator stops at a function that overloads the constructor of an object of its component where the function's domain lies above the constructor's, 'Unimplemented arm of jvm signature Foo($x:ZZ32)': `Foo(s: Any): String` beside `object Foo(x: ZZ32)`; walk runs it
- Reproducer: `explorations/compile-ladder/climb-batch-46/record/programs/FunctionBesideOwnConstructor.fss`
- Notes: siblings: R-1847. At ad3f58c981 and c2b0374e03, on the prelude. `OverloadSet.staticParametersOf`, which the arm of a dispatch asks, has no case for a constructor and throws, as the team left it. A function whose domain excludes the constructor's needs no dispatch and runs. Workaround: a name of its own for the function.

## Row 1849, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a call whose one argument for a varargs parameter is an `if` of pairs in which a numeral has to convert: `vf(if c then (a, 2) else (3, a) end)` for `vf(xs: ZZ64...)` and `a: ZZ64`; walk runs it
- Reproducer: `explorations/compile-ladder/climb-batch-46/record/programs/VarargsAtBranchesWithNumerals.fss`
- Notes: siblings: R-1510, R-1705, R-1843. Against the one library: '(ZZ64...)->ZZ32 is not applicable to an argument of type OR((NaturalNumeral[\1,10,3\], ZZ64),(ZZ64, NaturalNumeral[\1,10,2\])).' A dotted method and pairs of numerals alone are refused so too. By the text the declaration is applicable with coercion where its expansion at two arguments is. A declaration over `(ZZ64, ZZ64)` takes the same `if`, and `vf` takes the written pair `(a, 2)`, pairs of `ZZ64` values, and at `ZZ32...` numerals at their default. At ad3f58c981 too. No gated test yet. Workaround: name the numeral's type first, `two: ZZ64 = 2`.

## Row 1850, opened (changed after the landing)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library, a compile accepts a `builtinPrimitive` string outside the native helpers' package, as a glue class of walk's: `absOf(n: ZZ32): ZZ32` bound to `java.lang.Math.abs` compiles, and its call stops the run, 'Implementation should not invoke builtinPrimitive java.lang.Math.abs'
- Reproducer: `ProjectFortress/compiler_tests/XXXNativeHelperOutsidePackageCompiled.fss`
- Notes: siblings: R-1806. Run at `a67d6e4a2a` as a plain test with `FORTRESS_LIBRARY=one` (`explorations/compile-ladder/plan-46/probes/tests-move/evidence/hand.tsv`), and again at `f65be402a1`. The first desugaring leaves such a body a call (`PreDisambiguationDesugaringVisitor.withNativeOperation`), and `FortressBuiltin` declares `builtinPrimitive` with a body that fails. The compiler's prelude declares no such name, so the test's own compile stops. The curator's decision: the compiled path refuses a string that names no helper. The library's `Reflect` keeps its glue classes, for walk only. Workaround: bind a helper of `nativeHelpers/`.

## Row 1851, opened (changed after the landing)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call dies whose type parameter the checker infers from the `self` of a trait that lists a type at a size: the default body `idy(self)`, for `idy[\X\](x: X): X = x` in `trait NatParamT comprises { Nt[\n\] } where [\nat n\]`, 'NumberFormatException: For input string: "n"'; walk runs it
- Reproducer: `explorations/compile-ladder/climb-batch-46/record/facts-clarity/programs/SelfAtSizeInferred.fss`
- Notes: siblings: R-1689, R-1173. Run at `661ef5f6a3` against the prelude; walk prints 3. Passed on to `size[\nat n\](x: Nt[\n\])`, the answer dies as 'ClassCastException: class Nt⟦3⟧ cannot be cast to class Nt⟦n⟧', and so does `Bx(self)` for `object Bx[\T\](x: T)` (`explorations/compile-ladder/climb-batch-46/record/facts-clarity/dispatch/judgement.md`, "The runs", 2). The inferred type names the size, for which the class loader has no value. A parameter of the listed type, the trait or `Any` takes `self`. Workaround: write the static argument, `idy[\Any\](self)`.

## Row 1852, opened (changed after the landing)

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses, on the `self` of a trait that lists a type at a size, a functional method of the listed type alone: `sizeAnd(self, k)` in `trait NatParamT comprises { Nt[\n\] } where [\nat n\]`, 'is not applicable to an argument of type ((NatParamT & {Nt[\n\]}), ZZ32)'; walk runs it
- Reproducer: `explorations/compile-ladder/climb-batch-46/record/facts-clarity/programs/SelfAtSizeListedMethod.fss`
- Notes: siblings: R-1071. Run at `661ef5f6a3` against the prelude; walk prints 4. The same call runs on the `self` of a trait that lists a plain type, `trait Q comprises { R }`, and so does here a call of a top-level `size[\nat n\](x: Nt[\n\])` (`explorations/compile-ladder/climb-batch-46/record/facts-clarity/dispatch/judgement.md`, "The runs", 2). R-1071: a getter or a dotted method so called.
