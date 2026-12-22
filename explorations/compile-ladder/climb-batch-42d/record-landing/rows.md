<!-- The record-landing workflow's evidence of the gap ledger: each row that e95e207f4..8d28c2eb3 opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- rewritten: 342, 404, 436, 537, 757, 852, 914, 1540, 1576, 1592
- noted: 363, 453, 1001, 1307, 1331, 1444, 1478, 1514, 1520, 1533, 1571
- closed as FIXED: 1069, 1306, 1492, 1516, 1559, 1561, 1565, 1567, 1577, 1578, 1584, 1585, 1586, 1589, 1590, 1591, 1593, 1595, 1596, 1597, 1598, 1599, 1600
- opened: 1602, 1603, 1604, 1605, 1606, 1607, 1608, 1609, 1610, 1611, 1612, 1613, 1614, 1615, 1616, 1617, 1618, 1619, 1620, 1621, 1622, 1623, 1624, 1625, 1626, 1627, 1628, 1629, 1630, 1631, 1632, 1633, 1634, 1635, 1636, 1637, 1638, 1639, 1640, 1641, 1642, 1643, 1644, 1645, 1646, 1647, 1648, 1649, 1650, 1651, 1652, 1653, 1654, 1655, 1656, 1657, 1658, 1659, 1660

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 342, rewritten (claim, reproducer, notes)

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk refuses a pair of operators only on the run that analyses their component, and loads the pair on each run that reads the component back from walk's cache, the library's among them: the load check compares the two names' fixities by identity
- Claim at the base: walk writes a component to its cache before it runs the overload check, and skips the check on a component it reads back, so a declaration-time overload rejection appears once, on a cold cache, and never again
- Reproducer: `explorations/reviews/disk-caches-2026-12-22/scripts/e4-walk.sh`
- Notes now: siblings: 611, 1520, 1425. `OverloadedFunction.java:516-519` (`compare`) takes two operators as excluding where `getFixity() != getFixity()`; the parser's names share one object, and `Unprinter.java:573` makes one for each name that it reads (at e95e207f4e). The reproducer's `Coins.fss`, its own `+` beside the library's, is refused over an empty folder on its first run alone; `opr OTIMES(self, y: ZZ32): ZZ32` beside `opr OTIMES(a: Any, b: ZZ32): String` in one component so too; the pair named `h` on every run. With `equals` there, the second run refuses. That repair brings R-1520's refusals to a filled cache, so R-1520 goes first. Workaround: judge a load cold. full text: history, R-342
- The notes gained: 611, 1520, 1425. `OverloadedFunction.java:516-519` (`compare`) takes two operators as excluding where `getFixity() != getFixity()`; the parser's names share one object, and `Unprinter.java:573` makes one for each name that it reads (at e95e207f4e). The reproducer's `Coins.fss`, its own `+` beside the library's, is refused over an empty folder on its first run alone; `opr OTIMES(self, y: ZZ32): ZZ32` beside `opr OTIMES(a: Any, b: ZZ32): String` in one component so too; the pair named `h` on every run. With `equals` there, the second run refuses. That repair brings R-1520's refusals to a filled cache, so R-1520 goes first.; they lost: R-611. `populateOne` caches the component (`ProjectFortress/src/com/sun/fortress/interpreter/env/ComponentWrapper.java:112` at c124c6b65) before building the environment that checks it (`:121`); a hit (`getCached`, `:53-57`) skips `:108-114`, and `getFunctionals()` (`:199-203`) reads the cached tree. The check runs only when walk analyses the library again (`explorations/run-c4/cold-cache/CAPTU...

## Row 363, noted

- Section: 10. Strings, maps and printing. Status: NEGATIVE-VERIFIED. Class: implementation gap (prelude).
- Claim: **`asDebugString` of an object with no `asString` of its own differs between the paths**: walk prints `a Box: Box`, the compiled path `Box`
- Reproducer: none
- Notes now: The one library's `asDebugString` is article + `ilkName` + `": "` + `asString` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:41-46`); the compiled `Object`'s under the prelude is `self.asString` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:357`), the article body commented out. `ProjectFortress/not_working_library_tests/Comparison1.fss:33-36` asserts `U.asDebugString = "Unordered"`, the prelude's form. By the curator's decision, a debug marker belongs in `asDebugString`, not in the printed form. The team's `one_library_tests/ComparisonTest1.fss:33-36` asserts the one library's form, `a Unordered: Unordered`, and runs compiled on it. full text: history, R-363
- The notes gained: The one library's `asDebugString` is article + `ilkName` + `": "` + `asString` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:41-46`); the compiled `Object`'s under the prelude is `self.asString` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:357`), the article body commented out. `ProjectFortress/not_working_library_tests/Comparison1.fss:33-36` asserts `U.asDebugString = "Unordered"`, the prelude's form. By the curator's decision, a debug marker belongs in `asDebugString`, not in the printed form. The team's `one_library_tests/ComparisonTest1.fss:33-36` asserts the one library's form, `a Unordered: Unordered`, and runs compiled on it.; they lost: Walk's `asDebugString` is article + `ilkName` + `": "` + `asString` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:42-47`); the compiled `Object`'s is `self.asString` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:357`), the article body commented out, lacking a compiled `ilkName`. `ProjectFortress/not_working_library_tests/Comparison1.fss:33-36` asserts `U.asDebugString = "Unordere...

## Row 404, rewritten (claim, reproducer, notes)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: **the compiled checker accepts declaration-site variance (`covariant`, `contravariant`) and neither path carries it to run time**: under `trait C[\covariant S\]`, a `CImpl[\Dog\]` bound at `C[\Animal\]` compiles; a call on it dies, and a `typecase` and a dispatch miss it silently
- Claim at the base: **the compiled checker accepts declaration-site variance (`covariant`, `contravariant`) and neither path carries it to run time**: binding a `CImpl[\Dog\]` to `a: C[\Animal\]` under `trait C[\covariant S\]` type-checks and the compiled run dies with `IncompatibleClassChangeError`; walk refuses it
- Reproducer: `explorations/perf-probes/variance/CovRead.fss`
- Notes now: siblings: R-850, R-538, R-1620, R-1621. The call: `IncompatibleClassChangeError`; walk refuses the binding. At e95e207f4e, `CovTypecase.fss` beside it prints 'no C of Animal', `CovDispatch.fss` 'the arm at Object', and a contravariant `D` dies alike (`ContraNumber.fss`). The team's design: keywords `26718e298`, subtyping `20a8febe9`, `Documentation/Specification/Prose/Language/types.tick:322-360`; `compiler_tests/VarianceTest*` test the checker only. Workaround: widening functions (`Library/CovariantCollection.fss`). Future work, by the curator's decision; its run-time design: `explorations/representation-design/05-variance.md`
- The notes gained: R-850, R-538, R-1620, R-1621. The call: `IncompatibleClassChangeError`; walk refuses the binding. At e95e207f4e, `CovTypecase.fss` beside it prints 'no C of Animal', `CovDispatch.fss` 'the arm at Object', and a contravariant `D` dies alike (`ContraNumber.fss`). The team's design: keywords `26718e298`, subtyping `20a8febe9`, `Documentation/Specification/Prose/Language/types.tick:322-360`; `compiler_tests/VarianceTest*` test the checker only. Workaround: widening functions (`Library/CovariantCollection.fss`). Future work, by the curator's decision; its run-time design: `explorations/representation-design/05-variance.md`; they lost: R-850. A contravariant `D` bound the same way dies alike. Probe: `explorations/reviews/spec-refused-examples/probes/AltCovariantVariance.fss`, and its contravariant twin AltEveryContraObject beside it, read from the parent of `84aef6a4f`. The team's design: keywords `26718e298`, subtyping by variance `20a8febe9`, `Documentation/Specification/Prose/Language/types.tick:320-339`; the ten `compiler...

## Row 436, rewritten (claim, notes)

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED. Class: library gap vs spec (library).
- Claim: a `SUM` or `PROD` at a type that is not a library number type ends in `CastError` on both paths, with terms or with none: the identity's fallback casts the numeral `0` to the type, not its `zero`
- Claim at the base: under walk, an empty or filtered `SUM` over an additive group that is not a number type ends in `CastError`: the identity's fallback casts the numeral `0` to the group, not its `zero`
- Reproducer: `ProjectFortress/tests/XXXEmptyGroupSumRungF.fss`
- Notes now: siblings: 716, 1356. `SUM[\M7\][i <- 0#n] M7(i)` raises it at 0, 4 and 40 terms (`explorations/perf-probes/user-zz128/GroupSum.fss`), as a range's sequential leaf starts from `red.empty()` (`Library/RangeInternals.fss:1450`, `:1694` at e95e207f4e). `SumReduction.empty()` calls `additiveIdentity`, whose `else => cast[\T\](0)` (`Library/FortressLibrary.fss:3902`) casts a numeral; `multiplicativeIdentity` alike (`:3931`). So `Vector`'s `dot` fails too. Workaround: accumulate in a `seq` loop from the type's `zero`. Repair: `HasIdentity` (`perf-probes/where-clauses/REPORT.md` B.4). full text: history, R-436
- The notes gained: siblings: 716, 1356. `SUM[\M7\][i <- 0#n] M7(i)` raises it at 0, 4 and 40 terms (`explorations/perf-probes/user-zz128/GroupSum.fss`), as a range's sequential leaf starts from `red.empty()` (`Library/RangeInternals.fss:1450`, `:1694` at e95e207f4e). `SumReduction.empty()` calls `additiveIdentity`, whose `else => cast[\T\](0)` (`Library/FortressLibrary.fss:3902`) casts a numeral; `multiplicativeIdentity` alike (`:3931`). So `Vector`'s `dot` fails too. Workaround: accumulate in a `seq` loop from the type's `zero`. Repair: `HasIdentity` (`perf-probes/where-clauses/REPORT.md`; they lost: `SUM[\M7\][i <- 0#0] M7(i)` (a user `AdditiveGroup[\M7\]` with its `zero`) ends in `CastError`, and so does `SUM[\M5\][i <- 1#4, i > 2] M5(i)`; an unfiltered nonempty sum runs. `SumReduction.empty()` (`Library/FortressLibrary.fss:3702` at 5657631793) calls `additiveIdentity`, whose `else => cast[\T\](0)` (`:3663`) casts a numeral; `multiplicativeIdentity`'s `else => cast[\T\](1)` (`:3680`) does...

## Row 453, noted

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED. Class: library bug (prelude).
- Claim: on the compiled path the compiler prelude's range generators split at the midpoint `z = lo+hi`, so a range whose bounds sum beyond `ZZ32` raises `IntegerOverflow` before its first element
- Reproducer: `ProjectFortress/compiler_tests/XXXSeqMidpointRungO.fss`
- Notes now: At c124c6b65 the splits are `Library/CompilerLibrary.fss:361`, `:375`, `:385`, `:393`, `:402`, `:412`, each under "Danger of overflow here". `seq(1073741824:1073741826)` raises in `countedseqloop` (`:375`), where walk counts 3; so do ranges near the minimum and the parallel form. The range's `#` is a row of its own. Fix: the switch-over; the prelude's text is not repaired (P-38). Its overflow-free `floorAverage` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:746-747`) shows a split without `lo+hi`. The one library declares this split as `floorAverage` and `ceilingAverage` in `Integral` (`Library/FortressLibrary.fss`, `Integral`). full text: history, R-453
- The notes gained: The one library declares this split as `floorAverage` and `ceilingAverage` in `Integral` (`Library/FortressLibrary.fss`, `Integral`).

## Row 537, rewritten (claim, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: two generic declarations of one name whose parameters have different bounds compile and link, and the compiled run dies at the call's overload class, unloadable: `name[\T extends Shape\](x: T)` beside `name[\U extends Round\](x: U)`
- Claim at the base: two generic declarations of one name whose parameters have different bounds compile and link, and the compiled run dies, "Unable to read serialized data" for the overload's class: `name[\T extends Shape\](x: T)` beside `name[\U extends Round\](x: U)`
- Reproducer: `ProjectFortress/compiler_tests/XXXOverloadTwoGenericBare.test`
- Notes now: siblings: 413. The checker accepts these sets. Where the set's principal is generic (also `XXXOverloadExistentialMeet`) the call names its template at the principal's schema, as the writer does (climb batch 42d's C6), and the loader cuts the instance's name at the set name's first `,`: 'NoClassDefFoundError'. Else (`XXXGenericBoundsMeet`, `tests/XXXGenericOverload2.fss`) it names it at the members' intersection schema, 'Unable to read serialized data'. With both parameters named `T` code generation stops first, a row of its own. PLAN phase 5. full text: history, row 537
- The notes gained: checker accepts these sets. Where the set's principal is generic (also `XXXOverloadExistentialMeet`) the call names its template at the principal's schema, as the writer does (climb batch 42d's C6), and the loader cuts the instance's name at the set name's first `,`: 'NoClassDefFoundError'. Else (`XXXGenericBoundsMeet`, `tests/XXXGenericOverload2.fss`) it names it at the members' intersection schema, 'Unable to read serialized data'. With both parameters named `T` code generation stops first, a row of its own.; they lost: same message ends `XXXOverloadExistentialMeet`, `XXXGenericBoundsMeet` and `tests/XXXGenericOverload2.fss`; with both parameters named `T` code generation stops first, a row of its own. The checker accepts these sets. First failure, by plan 42's C6 mechanism probe (section 10): the call names the set's template at its members' intersection schema, the writer at its principal's,, its name's `,`...

## Row 757, rewritten (claim, reproducer, notes)

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `fortress compile` never looks at the jar: after `fortress typecheck` of the same file it writes none and exits 0, so with an older jar there, a program edited, type-checked, compiled and run prints what it printed before the edit, and with none, `fortress run` stops, 'Could not load P'
- Claim at the base: `fortress compile` of a file after `fortress typecheck` of the same unchanged file writes no jar and exits 0, so `fortress run` of it stops with 'Could not load P' and 'Resource not found : P.class'
- Reproducer: `explorations/reviews/disk-caches-2026-12-22/scripts/e1-names-and-states.sh`
- Notes now: siblings: 1242, 1612, 1613, 1614. The old program runs at e95e207f4e (the script's 2): `Step` compiled, edited, `typecheck`, `compile`, exit 0, `run`: the old text. No jar at 3aea3da53, also with the jars deleted and the analysis cached: five prelude compiles exit 0, no jar. `repository/GraphRepository.java:283` takes a component whose `analyzed_cache` entry is no older than its source as done, and `isStale` (`:614`) compares source dates and foreign classes, never the jar. Workaround: compile before any typecheck of the file; else `touch` it.
- The notes gained: siblings: 1242, 1612, 1613, 1614. The old program runs at e95e207f4e (the script's 2): `Step` compiled, edited, `typecheck`, `compile`, exit 0, `run`: the old text. No jar at 3aea3da53, also with the jars deleted and the analysis cached: five prelude compiles exit 0, no jar. `repository/GraphRepository.java:283` takes a component whose `analyzed_cache` entry is no older than its source as done, and `isStale` (`:614`) compares source dates and foreign classes, never the jar. Workaround: compile before any typecheck of the file; else `touch` it.; they lost: On the base 3aea3da53, with a private caches folder: `explorations/coordinator/tools/old-fortress.sh <base> <caches> typecheck` of a probe SkTcThenCompile.fss, then `compile` of it (exit 0, no SkTcThenCompile.jar in the caches' bytecode_cache), then `run`. By reading, at c124c6b65: `repository/GraphRepository.java:283` takes a component whose analyzed_cache entry is no older than its source as...

## Row 852, rewritten (reproducer, notes)

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: a declaration with two parameters, or two static parameters, of one name loads on both paths: `f(x: ZZ32, x: ZZ32): ZZ32 = x` runs and `f(1, 2)` prints 2; `g[\T, T\](x: T): T = x` runs and `g[\ZZ32, ZZ32\](3)` prints 3, under walk and compiled
- Reproducer: `explorations/reviews/architecture-debt-2026-12-22/programs/DuplicateParameterNames.fss`
- Notes now: The text makes it a static error (`declarations.tex:426-431`). `ExprDisambiguator.scala` gathers the names into a `Set[Id]` (`extractParamNames`, `:908-912`; `extractStaticExprVars`, `:889-897`). Two `Id`s of one text are equal whatever their spans, since `SpanInfo.equals` compares no field (`nodes/SpanInfo.java:46-55`), so the set drops the second before `checkForShadowingVars` (`:837-857`) sees it. A repair gives that check a list, and corrects its loops, which never reach the last name (`:847-848`). The paper's premises: `distinct` in [D-Method], [T-Closure], [D-Trait], [D-Object] (`Papers/Variance/lang.tex:168`, `:187`, `:211`, `:215`; `resolve.tex:10`).
- The notes gained: The text makes it a static error (`declarations.tex:426-431`). `ExprDisambiguator.scala` gathers the names into a `Set[Id]` (`extractParamNames`, `:908-912`; `extractStaticExprVars`, `:889-897`). Two `Id`s of one text are equal whatever their spans, since `SpanInfo.equals` compares no field (`nodes/SpanInfo.java:46-55`), so the set drops the second before `checkForShadowingVars` (`:837-857`) sees it. A repair gives that check a list, and corrects its loops, which never reach the last name (`:847-848`). The paper's premises: `distinct` in [D-Method], [T-Closure], [D-Trait], [D-Object] (`Papers/Variance/lang.tex:168`, `:187`, `:211`, `:215`; `resolve.tex:10`).; they lost: `bin/fortress` of `DupParam` prints 2 and `bin/fortress` of `DupStaticParam` prints 3, rc 0; `bin/fortress compile` of each succeeds and `bin/fortress run` prints the same. `ExprDisambiguator.scala:837-841` gathers the names into a `Set[Id]`, whose `equals` compares the node's span with it (`nodes/Id.java:54-72`); `checkForShadowingVars` (`ExprDisambiguator.scala:766-783`) loops `i` below `size...

## Row 914, rewritten (claim, notes)

- Section: 10. Strings, maps and printing. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: on the one library, on both paths, `String`'s `upto`, `beyond`, `backto`, `before` and `lastIndexOf` stop with `EmptyReduction` at a character past U+FFFF that the string holds, as `"a😀b".upto('1F600')`; compiled, the prelude's `beyond` answers a string that starts with a lone surrogate
- Claim at the base: under walk `String`'s `upto` and `beyond` stop with `EmptyReduction` at a character past U+FFFF that the string holds, as `"a😀b".upto('1F600')`; compiled, the prelude's `beyond` cuts one unit early and answers a string that starts with the lone surrogate U+DE00
- Reproducer: none
- Notes now: siblings: 912. `upto`, `beyond` and `lastIndexOf`, which `backto` and `before` read, test `c IN self`, which a `FlatString` answers by Java's `indexOf(int)`, finding the code point; then `BIG MIN` or `BIG MAX` takes each `i` with `self[i]=c`, but `self[i]` is a unit, so none matches (`Library/FortressLibrary.fss:4981-5002`, `Library/FlatString.fss:113`). The prelude's `beyond` takes `substring(k+1, \|self\|)` (`CompilerBuiltin.fss:446`): size 2, first code point 56832. Each of the five over `"a" \|\| char(128512) \|\| "b"` through a `try`, walk and compiled: 'EmptyReduction: no identity, no elements'. Its repair is the unit that a `String` counts by, with R-912.
- The notes gained: siblings: 912. `upto`, `beyond` and `lastIndexOf`, which `backto` and `before` read, test `c IN self`, which a `FlatString` answers by Java's `indexOf(int)`, finding the code point; then `BIG MIN` or `BIG MAX` takes each `i` with `self[i]=c`, but `self[i]` is a unit, so none matches (`Library/FortressLibrary.fss:4981-5002`, `Library/FlatString.fss:113`). The prelude's `beyond` takes `substring(k+1, \|self\|)` (`CompilerBuiltin.fss:446`): size 2, first code point 56832. Each of the five over `"a" \|\| char(128512) \|\| "b"` through a `try`, walk and compiled: 'EmptyReduction: no identity, no elements'. Its repair is the unit that a `String` counts by, with R-912.; they lost: `upto` and `beyond` test `c IN self`, which a `FlatString` answers by `javaIndexOf`, Java's `indexOf(int)`, which finds the code point; then `BIG MIN` takes each `i` with `self[i]=c`, but `self[i]` is a unit, so none matches (`Library/FortressLibrary.fss:4408-4418`, `Library/FlatString.fss:115`, at 1176c7979). Expected: 'a' and 'b'. The prelude's `beyond` takes `substring(k+1, \|self\|)` (`Proj...

## Row 1001, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a local variable declared without an initial value stops the code generator, `OptionUnwrapException`, also in a valid program that assigns before it reads, as `var x: ZZ32` then `x := 3` then `println x`
- Reproducer: none
- Notes now: siblings: R-1154. `fortress compile` dies, `OptionUnwrapException` at `CodeGen.forLocalVarDecl` (`CodeGen.java:4464` at d9918f9098, `d.getRhs().unwrap()`); the checker accepts the program. Walk runs it and prints 3. The missing definite-assignment check is R-1154. Workaround: give each local variable its initial value where it is declared. `tests/setterTest.fss` passes the checker under the one library since climb batch 42d's rung G3 and stops here, at `:28` (`var x: ZZ32`); it joins step 7's list once this row is fixed. full text: history, R-1001
- The notes gained: `tests/setterTest.fss` passes the checker under the one library since climb batch 42d's rung G3 and stops here, at `:28` (`var x: ZZ32`); it joins step 7's list once this row is fixed.

## Row 1069, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-BOUNDED at the base, FIXED. Class: implementation gap (tests).
- Claim: `ArrayStoreJUTest.testFourTasksAddIntoOneElementInsideAtomic` timed out at its `CyclicBarrier(4)` when another worker took the first of its four …
- Claim at the base: `ArrayStoreJUTest.testFourTasksAddIntoOneElementInsideAtomic` can time out at its barrier: four tasks forked from the primordial task of a pool of exactly four threads must wait at a `CyclicBarrier(4)` at once, a schedule that the pool need not give; alone it passes in 0.08 s
- Reproducer: none
- Notes now: fixed `7263291eb`; its test is the repaired case of the unit-test class ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrayStoreJUTest.java (misc track), 'Tests run: 8, Failures: 0, Errors: 0'; probes that force the schedule time out on the base and pass on the repair (compile-ladder/rung-tests-array-store-barrier/REPORT.md, SKEPTIC.md); the tool takes no class outside the test folders; full text: history, R-1069
- The notes gained: fixed `7263291eb`; its test is the repaired case of the unit-test class ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrayStoreJUTest.java (misc track), 'Tests run: 8, Failures: 0, Errors: 0'; probes that force the schedule time out on the base and pass on the repair (compile-ladder/rung-tests-array-store-barrier/REPORT.md, SKEPTIC.md); the tool takes no class outside the test folders; full text: history, R-1069; they lost: Seen twice: in testFast at `3f3984e82f`, load 9 to 12 on 4 CPUs, 'took 60.01 sec … java.lang.AssertionError'; at climb batch 42c's gate at `7030dbaf41`, load 1.66 to 4.91, 'TimeoutException' at `:207`. At `369be63bc` the barrier is `ArrayStoreJUTest.java:205`, the forks and in-order joins `:219-220`; the primordial task holds one of the four threads while it joins. The cause is inferred from th...

## Row 1306, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a compiled call whose chosen declaration is generic, its static arguments inferred, never runs another component's more specific plain declaration: …
- Claim at the base: a compiled call whose chosen declaration is generic, its static arguments inferred, never runs another component's more specific plain declaration: `q(o)` at `o: Object = 3`, with one api's `q[\T\](x: T)` and another's `q(x: ZZ32)`, runs the generic body
- Reproducer: `ProjectFortress/compiler_tests/CrossComponentDispatchGenericReach.test`
- Notes now: fixed `5de6ed842`; full text: history, R-1306
- The notes gained: fixed `5de6ed842`; full text: history, R-1306; they lost: siblings: 1141, 537. The checker keeps such a call's applicable set (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1295-1297` at b3d243863a): a caller's overload method with a generic member dies at run time, 'Unable to read serialized data' for its class, as rung D's dispatch did before 984b73ce80. Walk prints 'ZZ32'; the base's compiled run 'generic'.

## Row 1307, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a compiled call never runs another component's more specific functional method: `choose(s)` at `s: S = Vo`, with an api's `choose(s: S)` and another api's trait `V extends S` that declares `choose(self)`, runs `choose(s: S)`
- Reproducer: ProjectFortress/compiler_tests/XXXCrossComponentDispatchMethod.test
- Notes now: siblings: 1141, 894. The call's set adds no functional method (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1248` at b3d243863a), and a caller's overload method has no arm for one. With the trait and both declarations in one component, the compiled call runs the method. Walk prints 'method at V'; the base's compiled run 'top-level at S', as the rung's. It reaches the one library: compiled, `=/=` and a call of `=` at `Any` run `SEQV` where the left operand is a `FortressBuiltin` number and the right another type: for `a: ZZ16 = 3` and `r: RR64 = 3.0`, `a = r` and `a =/= r` are both `true`; so for `NN32` with `ZZ64` and `RR32` with `RR64`.
- The notes gained: It reaches the one library: compiled, `=/=` and a call of `=` at `Any` run `SEQV` where the left operand is a `FortressBuiltin` number and the right another type: for `a: ZZ16 = 3` and `r: RR64 = 3.0`, `a = r` and `a =/= r` are both `true`; so for `NN32` with `ZZ64` and `RR32` with `RR64`.

## Row 1331, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the checker refuses a list display of one value of a type parameter: `wrap[\T\](x: T): List[\T\] = <\|x\|>` gives 'Could not check call to operator <\|_\|> - [\E\](E...)->List.List[\E\] is not applicable to an argument of type T.'; walk runs it
- Reproducer: `explorations/reviews/numeral-places-audit/chk/NpSideListTC.fss`
- Notes now: The generic varargs operator `opr <\|[\E\] xs: E... \|>` (`Library/List.fsi:114`) is not applicable to one argument of an unbounded type parameter `T`. Not traced. Workaround: a generic of another shape, as `wrapB[\T\](x: T): Box[\T\]`. Climb batch 42d rung W4: the same refusal at one pair argument: compiled against the one library, `tests/MapTest.fss:36` and `:56`, `{ k \|-> v }` against `Map`'s `opr {\|->[\Key,Val\] xs: (Key,Val)... }` (`Library/Map.fsi:97`): 'Could not check call to operator {\|->_} ... not applicable to an argument of type (String, ZZ32)'; walk runs it. R-1578's refused `member` stopped the check there before.
- The notes gained: Climb batch 42d rung W4: the same refusal at one pair argument: compiled against the one library, `tests/MapTest.fss:36` and `:56`, `{ k \|-> v }` against `Map`'s `opr {\|->[\Key,Val\] xs: (Key,Val)... }` (`Library/Map.fsi:97`): 'Could not check call to operator {\|->_} ... not applicable to an argument of type (String, ZZ32)'; walk runs it. R-1578's refused `member` stopped the check there before.

## Row 1444, noted

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker meets a `ZZ32` value and a float numeral at `RR64` in an array literal or a join, but at one type parameter at their union, the value unconverted: `[k 2.5]` is an `RR64[2]`, `firstA(k, 2.5)` for `firstA[\T\](x: T, y: T): T` an `OR(ZZ32,RR64)`
- Reproducer: none
- Notes now: siblings: 1373, 1413, 1415. The candidates tie, `QQ` and `RR64` for `k` and 2.5: `numeralMeeting` (`impls/Functionals.scala`) reads it at its default there, as row 1413 reads 2.5's tie, but the promotion in `checkApplicableWithCoercion` reads numerals only where numerals alone fix the parameter, so the union stands. The same with 3000000000 at `OR(ZZ32,ZZ64)`, and at `ZZ8`, `ZZ16`, `NN8` and `NN16` since each coerces into `RR64`: compiled, `firstA(k, 3000000000)` for `k: ZZ16` ran at `ZZ64` before. Walk gives `RR64` 3.0 and `ZZ64` 3. `FORTRESS_LIBRARY=one fortress typecheck` of `x1 = firstA(k, 2.5); y1: String = x1`: 'Right-hand side has type OR(ZZ32,RR64), but declared type is String.'
- The notes gained: The candidates tie, `QQ` and `RR64` for `k` and 2.5: `numeralMeeting` (`impls/Functionals.scala`) reads it at its default there, as row 1413 reads 2.5's tie, but the promotion in `checkApplicableWithCoercion` reads numerals only where numerals alone fix the parameter, so the union stands. The same with 3000000000 at `OR(ZZ32,ZZ64)`, and at `ZZ8`, `ZZ16`, `NN8` and `NN16` since each coerces into `RR64`: compiled, `firstA(k, 3000000000)` for `k: ZZ16` ran at `ZZ64` before.; they lost: A literal's element type is chosen as a type parameter's arguments are (aggregate.tex). The candidates tie, `QQ` and `RR64` for `k` and 2.5: `numeralMeeting` (`impls/Functionals.scala`) reads the numeral at its default there, as row 1413 reads 2.5's tie, but the promotion in `checkApplicableWithCoercion` reads numerals only where numerals alone fix the parameter, so the union instance stands. T...

## Row 1478, noted

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: a read of an array element that was never written stops the program on both paths with an error that no `catch` takes, not a Fortress exception: walk's `ProgramError` "Access to uninitialized element", compiled `IllegalStateException`
- Reproducer: none
- Notes now: At ead9745a60: `array1[\RR64, 4\]()`, write `a[0]`, then `try` reading `a[2]` `catch e Exception`, under walk and compiled (one library): neither catch runs, the run stops. Walk: `ArrayOps.get` (`interpreter/glue/prim/ArrayOps.java:31-41`) calls `error(...)`, a `ProgramError`; compiled: `FortressArrayStore.get` (`compiler/runtimeValues/FortressArrayStore.java:39-44`) throws `IllegalStateException`, which names no library exception. The specification asks a failing program to "fail gracefully by throwing an exception" (`memory-model.tex:42-43`). Probe: `explorations/reviews/uninit-read-peers-2026-12-14.md`, section 2. Whether such a read raises at all is the curator's open question (3e, 3f).
- The notes gained: (`compiler/runtimeValues/FortressArrayStore.java:39-44`); they lost: (`compiler/runtimeValues/FortressArrayStore.java:45-50`)

## Row 1492, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a compiled call whose chosen declaration is an imported generic one never runs the caller's own more specific plain declaration: `ident(s)` at `s: …
- Claim at the base: a compiled call whose chosen declaration is an imported generic one never runs the caller's own more specific plain declaration: `ident(s)` at `s: Object = Sq(1)`, with api `GenTab`'s `ident[\T extends Object\](x: T): T` and the component's own `ident(x: Sq): Sq`, runs the generic body
- Reproducer: `ProjectFortress/tests/CrossComponentDispatchWalk.fss`
- Notes now: fixed `5de6ed842`; full text: history, R-1492
- The notes gained: fixed `5de6ed842`; full text: history, R-1492; they lost: siblings: R-1306. Compile `GenTab.fss` first, from `xcomp/`. At 2a995cfa23 compiled prints `sq1`, walk `sq101`. R-1306 is the case where the plain declaration is another component's. With the three declarations in one component (`GenTabOne.fss` beside it), the compiled run prints `sq101`. Whether it runs through R-1306's mechanism, the checker keeping the call's applicable set (`scala_src/usefu...

## Row 1514, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk refuses a valid overload set whose meet only a varargs declaration's expansion declares: `f(a: ZZ32, b: Any)`, `f(a: Any, b: ZZ32)` and `f(x: ZZ32...)`, '(first) a is less specific than (second) a'
- Reproducer: explorations/compile-ladder/fix-deterministic-compile/probes/VarargsMeetOnly.fss
- Notes now: siblings: 1504. Valid overloadings with varargs are judged on the expansion (`advanced/overloading.tex`, "Principles of Overloading"); at two arguments it is `f(ZZ32, ZZ32)`, the meet of the other two. At d90e35fd11 and 8773d1c5c7. The compiled checker accepts the set (`compiler_tests/VarargsExpansionMeetThird.test`, its `g`). Its repair moves that case into `tests/VarargsExpansionDispatch.fss` as calls whose declaration it asserts. Since climb batch 42d's rung W4 also at two lengths: `m(x: Any)` in A, `m(a: ZZ32, b: ZZ32)` in B, `m(xs: ZZ32...)` in C extending both, which walk loaded and ran before; the checker accepts it.
- The notes gained: Since climb batch 42d's rung W4 also at two lengths: `m(x: Any)` in A, `m(a: ZZ32, b: ZZ32)` in B, `m(xs: ZZ32...)` in C extending both, which walk loaded and ran before; the checker accepts it.

## Row 1516, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: both paths load a type that declares a dotted and a functional method of one name in its own body, `m(x: String)` beside `m(self, x: ZZ32)`, or a …
- Claim at the base: both paths load a type that declares a dotted and a functional method of one name in its own body, `m(x: String)` beside `m(self, x: ZZ32)`, or a field beside a functional method of its name, and a type below it that inherits the pair from it alone; `O.m("s")` and `m(O, a)` each run
- Reproducer: `ProjectFortress/tests/DottedAndFunctionalOneNameRefused.test`
- Notes now: fixed `b335c9cf2`; with compiler_tests/XXX9c.test, the team's pinned list; full text: history, R-1516
- The notes gained: fixed `b335c9cf2`; with compiler_tests/XXX9c.test, the team's pinned list; full text: history, R-1516; they lost: siblings: 1517. Name binding refuses the pair on both paths where one is inherited and its members come from two bodies or more (`tests/DottedAndFunctionalOneNameRefused`), not a pair of one body. The letter, "either directly or by inheritance", refuses it, the reading that the team's sources settle (`explorations/reviews/run3-questions-2026-12-20.md`, section 4.4): the repair restores `3f7d8ea...

## Row 1520, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk with an empty cache, an `opr`-parameter method is judged against the library's operators, not only its own component's: `opr OP(self, y: ZZ32): ZZ32` in `trait Baz[\opr OP\] excludes { String, HasRank }` is refused by the library's `=(a: Any, b: Any): Boolean` once the program calls `=`
- Reproducer: explorations/reviews/operator-diamond-local-function-2026-12-18/probes/OdExclEq.fss
- Notes now: siblings: 342, 1486, 1502. Walk: 'fails the Return Type Rule: the first is more specific'. It pairs the uninstantiated method with each library operator that the program calls: juxtaposition in R-1486's probe, `+` in its OrphanSingle.fss, juxtaposition `2 n` in an api's component beside `trait Baz[\opr OP\]`. An importer's sets leave an imported api's such method out (`ExprDisambiguator.opRefHelper`). The rule (also in the 2012 restart, with "This restriction will be relaxed") names "every operator declaration in the same component".
- The notes gained: OrphanSingle.fss, juxtaposition `2 n` in an api's component beside `trait Baz[\opr OP\]`. An importer's sets leave an imported api's such method out (`ExprDisambiguator.opRefHelper`).; they lost: OrphanSingle.fss. Judged so, no infix `opr`-parameter method that answers other than a Boolean is valid in a program that compares with `=`.

## Row 1533, noted

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: on the compiled path, writes inside a failed `atomic` block to an object that the block allocated are discarded: a `var` field written to 7 there reads 0 after the block, and an array that the block makes and writes reads as never written, 'Access to uninitialized element 1 of an array'
- Reproducer: explorations/coordinator/process-engineering/week-review-2026-12-18/probes/AtomicNewObjectRetained.fss
- Notes now: siblings: 1478. The specification keeps writes to newly allocated objects when the block throws. The reproducer prints 'var field written in the failed block: 0' on the prelude and on the one library; the array, `AtomicNewArrayRetained.fss` beside it, on the one library (the prelude has no `Array1`). The store sends every access inside a transaction to the write set (`FortressArrayStore.java:46-51`), which an exception drops (`Transaction.TXLeave`): read in the code, `representation-design/03-store-and-semantics.md`, section 5.4. Shown at 059a990bb5, whose source is HEAD's at this row's filing.
- The notes gained: (`FortressArrayStore.java:46-51`),; they lost: (`FortressArrayStore.java:52-57`),

## Row 1540, rewritten (claim, reproducer, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a library component's class files depend on what was compiled before it: the one library's `FortressBuiltin` writes 8 of its 49 classes otherwise after `FortressLibrary` than before it, and the prelude's `CompilerLibrary` 67 of its 213 otherwise after `CompilerBuiltin` than before it
- Claim at the base: the one library's `FortressBuiltin`, compiled alone with the other thirteen components' jars and analyzed entries present, writes 8 of its 49 classes otherwise than its compile in `OneLibraryComponents.test`'s cold order (the numeral places numbered otherwise among them)
- Reproducer: `explorations/reviews/disk-caches-2026-12-22/scripts/e12-link-builds-the-library.sh`
- Notes now: siblings: 1576, whose cause it shares, and 1484. At e95e207f4e. The prelude, by the reproducer: `fortress link` from an empty folder compiles `CompilerLibrary` before `CompilerBuiltin`, the library order after it. The one library: `old-fortress.sh <base> <copy of caches-one without FortressBuiltin's jar and .tfs> compile LibraryBuiltin/FortressBuiltin.fss` with `FORTRESS_LIBRARY=one`, against the jar of `OneLibraryComponents.test` (`byte-oracle/jarcmp.py`): the cold jar holds 34 numerals at `ZZ32`, `ZZ64` and `RR64` as coercion places, the other none; with `FortressLibrary-*.tfs` removed from the copy too, no class differs.
- The notes gained: 1576, whose cause it shares, and 1484. At e95e207f4e. The prelude, by the reproducer: `fortress link` from an empty folder compiles `CompilerLibrary` before `CompilerBuiltin`, the library order after it. The one library: `old-fortress.sh <base> <copy of caches-one without FortressBuiltin's jar and .tfs> compile LibraryBuiltin/FortressBuiltin.fss` with `FORTRESS_LIBRARY=one`, against the jar of `OneLibraryComponents.test` (`byte-oracle/jarcmp.py`): the cold jar holds 34 numerals at `ZZ32`, `ZZ64` and `RR64` as coercion places, the other none; with `FortressLibrary-*.tfs` removed from the copy too, no class differs.; they lost: 1484. At 059a990bb5, the base build's `caches-one` jar against `old-fortress.sh <base> <copy of caches-one without the component's jar and .tfs> compile LibraryBuiltin/FortressBuiltin.fss` with `FORTRESS_LIBRARY=one`: `jarcmp_norm.py` 8 differ, `$Boolean`, `$Char`, `$NN32`, `$RR32`, `$Object$DefaultTraitMethods`, the component class, a closure, a `coerce_RR32` instance; the same 8 with rung F's...

## Row 1559, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (library).
- Claim: the one library's `Comparison` declares no `asExprString`, so `LessThan.asExprString` is `no expression for LessThan` on both paths, where the …
- Claim at the base: the one library's `Comparison` declares no `asExprString`, so `LessThan.asExprString` is `no expression for LessThan` on both paths, where the compiler's prelude answers `LessThan`, an expression equal to the value; the team's `one_library_tests/ComparisonTest1` stops there, at `:28`
- Reproducer: `ProjectFortress/one_library_tests/ComparisonTest1OneLibrary.test`
- Notes now: fixed `802b5fccb`; full text: history, R-1559
- The notes gained: fixed `802b5fccb`; full text: history, R-1559; they lost: siblings: R-1206, R-363. The prelude's `Comparison` declares `getter asExprString(): String = self.asString` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1451`); the one library's (`Library/FortressLibrary.fss:133-148`) inherits `Object`'s `"no expression for " self.asString` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:47-48`), whose api says the text "when considered as Fortre...

## Row 1561, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (library).
- Claim: the one library's api declares no lazy meet of comparisons, `opr SQCAP(self, other:()->Comparison)`, which its component declares and the compiler's …
- Claim at the base: the one library's api declares no lazy meet of comparisons, `opr SQCAP(self, other:()->Comparison)`, which its component declares and the compiler's prelude exports, so the compiled checker refuses `a SQCAP (fn (): Comparison => b)` and `a SQCAP: b` under the one library, where walk runs them
- Reproducer: `ProjectFortress/tests/ComparisonSqcapWalk.fss`
- Notes now: fixed `802b5fccb`; full text: history, R-1561
- The notes gained: fixed `802b5fccb`; full text: history, R-1561; they lost: siblings: R-1000, R-841. `Library/FortressLibrary.fss:146`, `:156` declare it on `Comparison` and `Unordered`; the api's `Comparison` (`Library/FortressLibrary.fsi:101-110`) declares the lazy `LEXICO` and not the lazy meet, which the prelude's api does (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:672`). At 42a20dcb3e, `FORTRESS_LIBRARY=one bin/fortress compile` of `m(a: Comparison, b: C...

## Row 1565, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (library).
- Claim: the 8- and 16-bit integer types `ZZ8`, `ZZ16`, `NN8` and `NN16` declare no implicit coercion into `RR64`, though every value of each is exact there …
- Claim at the base: the 8- and 16-bit integer types `ZZ8`, `ZZ16`, `NN8` and `NN16` declare no implicit coercion into `RR64`, though every value of each is exact there and the curator's rule makes such an exact conversion implicit: `z16 + r` for `z16: ZZ16` and `r: RR64` is refused
- Reproducer: `ProjectFortress/tests/SmallIntegerTypes.fss`
- Notes now: fixed `c870dfca0`; full text: history, R-1565
- The notes gained: fixed `c870dfca0`; full text: history, R-1565; they lost: siblings: 575. `RR64` coerces from `ZZ32` alone of the integer types (`Library/FortressLibrary.fsi:296`); walk at 8d7128af67: 'Failed to find any matching overload, args = (3: ZZ16,0.5:RR64)'; `x.asRR64` writes it (`dMax.asRR64` in the test). By the decision, an exact conversion into a float is a coercion into `RR64` where it leaves the narrowest common type one: the four edges do, `ZZ16` with...

## Row 1567, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts dotted methods that the Return Type Rule refuses where one's lone parameter has the type `Any`: `m(x: Any): String` …
- Claim at the base: the compiled checker accepts dotted methods that the Return Type Rule refuses where one's lone parameter has the type `Any`: `m(x: Any): String` beside `m(): ZZ32`, or beside `m(a: ZZ32, b: ZZ32): ZZ32`, in `object O`, though `O.m()` and `O.m(1, 2)` each run the more specific `m`, of `ZZ32`
- Reproducer: `ProjectFortress/tests/ReturnRuleDottedAnyBesideTwoParamsRefused.test`
- Notes now: fixed `124078e48`; with tests/NullaryBesideLoneParameterRefused.test, the pair beside a method of no parameters; full text: history, R-1567
- The notes gained: fixed `124078e48`; with tests/NullaryBesideLoneParameterRefused.test, the pair beside a method of no parameters; full text: history, R-1567; they lost: siblings: 1543, 1544, 1551. A dotted call's argument is one type, `()` for none (`basic/overloading.tex`, "Applicability to Dotted Method Calls"), and `Any` holds `()` and every tuple, so the other `m` is the more specific and `ZZ32` is not below `String`. `OverloadingChecker.atOneParameter` groups only a lone parameter of a type parameter's type, and the Return Type Rule reads the written arro...

## Row 1571, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker checks neither restriction on operator parameters at an instantiation written as a type: `f(x: Q[\OTIMES, OTIMES\])` for `trait Q[\opr OPA, opr OPB\]` with an infix method each compiles, and the run stops loading the instance's class, 'ClassFormatError: Duplicate method name'
- Reproducer: none
- Notes now: siblings: 1512, 1548. The restrictions hold for any instantiation of the type; `OverloadingChecker.checkOprInstances` reads only an extends entry and a generic object's constructor with static arguments, as `nodes_util/TypeInstances.java` finds them, which walk's load check reads too. Restriction 2 so too: `g(x: R[\OTIMES\])` for `object R[\opr ODOT\](v: ZZ32)` with infix `ODOT` and `OTIMES` methods. The same at 47ec9dd496, under both libraries. Walk loads the second and runs it. Programs SkTypeAnn and SkTypeAnnR2: `compile-ladder/rung-checker-operator-parameter-refusals/SKEPTIC.md`.
- The notes gained: arguments, as `nodes_util/TypeInstances.java` finds them, which walk's load check reads too.; they lost: arguments (`oprInstancesWalked`, `OverloadingChecker.scala:708-750`, at feb5bc1e70).

## Row 1576, rewritten (claim, status, reproducer, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-BOUNDED at the base, NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path one source compiled by one build gives two sets of class files: a numeral at a built-in number type is a constant only where `analyzed_cache` holds, no older than its source, the entry of the library component that declares the coercion, `CompilerBuiltin` or `FortressLibrary`
- Claim at the base: on the compiled path one source compiled by one build gives two sets of class files: a numeral at a built-in number type compiles to a constant where the compile reads the prelude's apis from `analyzed_cache`, and through a numeral coercion place where it analyzes them in its own JVM
- Reproducer: `explorations/reviews/architecture-debt-2026-12-22/programs/NumeralPlaces.fss`
- Notes now: siblings: 1540, 1610, 1611. At e95e207f4e, compiled into a copy of the base build's caches, `NumeralPlaces$total.<clinit>` reads `iconst_0; invokestatic FZZ32.make`; less `CompilerBuiltin-*.tfs`, or with it dated before its source, the field `numeral%coercion%0`, a null test and a call. With `FORTRESS_LIBRARY=one`, `FortressLibrary-*.tfs` decides. Of 404 programs of `compiler_tests/`, 290 differ so (`disk-caches-2026-12-22/scripts/e2-states.sh`). Cause: `NumeralCoercionFold.cached` (`:108-124`) answers null, with no error. Both forms run alike while the coercion's body stays as it was (1611). Compare jars only from caches in one state.
- The notes gained: 1540, 1610, 1611. At e95e207f4e, compiled into a copy of the base build's caches, `NumeralPlaces$total.<clinit>` reads `iconst_0; invokestatic FZZ32.make`; less `CompilerBuiltin-*.tfs`, or with it dated before its source, the field `numeral%coercion%0`, a null test and a call. With `FORTRESS_LIBRARY=one`, `FortressLibrary-*.tfs` decides. Of 404 programs of `compiler_tests/`, 290 differ so (`disk-caches-2026-12-22/scripts/e2-states.sh`). Cause: `NumeralCoercionFold.cached` (`:108-124`) answers null, with no error. Both forms run alike while the coercion's body stays as it was (1611). Compare jars only from caches in one state.; they lost: 1540. At 47ec9dd496, the old code compiled one component, with a top-level `var total: ZZ32 := 0` and other numerals at `ZZ32`, four ways: into a copy of the base build's caches, `C$total.<clinit>` reads `iconst_0; invokestatic FZZ32.make`; into an empty folder, or the copy less `analyzed_cache/*`, `getstatic C."\=numeral\%coercion\%0"` and a call of `\=numeral\%init\%0`; into the copy less its...

## Row 1577, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, an object's two dotted methods of different numbers of parameters are not read by the Subtype Rule: `m(x: Any): String` beside `m(a: ZZ32, …
- Claim at the base: under walk, an object's two dotted methods of different numbers of parameters are not read by the Subtype Rule: `m(x: Any): String` beside `m(a: ZZ32, b: ZZ32): ZZ32` in `object O` loads, and `O.m(n, n)` runs the second; the compiled checker accepts the object too
- Reproducer: `ProjectFortress/tests/ReturnRuleDottedAnyBesideTwoParamsRefused.test`
- Notes now: fixed `124078e48`; full text: history, R-1577
- The notes gained: fixed `124078e48`; full text: history, R-1577; they lost: siblings: 1551, 1545. A dotted call's tuple `(ZZ32, ZZ32)` lies below `Any` (`basic/overloading.tex`, "Applicability to Dotted Method Calls"), so the second is more specific and `ZZ32` must lie below `String`. Walk reads two lengths only over a generic object's instances (`OverloadedFunction.refuseOverInstances`); read at every object and instance, as `b21c822cc6` did, it refuses the library's...

## Row 1578, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (library).
- Claim: the library's trait `Map` declares `member(x: Key): Maybe[\Val\]` beside `member(x: Key, v: Val): Val`, which the rules refuse over every instance: …
- Claim at the base: the library's trait `Map` declares `member(x: Key): Maybe[\Val\]` beside `member(x: Key, v: Val): Val`, which the rules refuse over every instance: where `Key` holds a pair the second is more specific and `Val` is not below `Maybe[\Val\]`; the checker refuses `Library/Map.fss`; walk loads it
- Reproducer: `ProjectFortress/tests/MapMemberPairKey.fss`
- Notes now: fixed `124078e48`; full text: history, R-1578
- The notes gained: fixed `124078e48`; full text: history, R-1578; they lost: siblings: 1577, 1545. `FORTRESS_LIBRARY=one fortress typecheck Map.fss` on a copy: 'Invalid overloading of member in trait Map', 1 error. At 8d7128af67 walk runs the second for a one-argument call: `m.member(p)` is `7`, a `ZZ32`, for `m: Map[\Any, ZZ32\]` and `p: Any = ("b", 7)`; the library makes that instance (`Library/QuickCheck.fss:1069`). Repair, settled from the team's sources (`explorati...

## Row 1584, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker does not hold an object's size condition as stated inside its own coercions, as it does inside its methods: in a coercion of …
- Claim at the base: the compiled checker does not hold an object's size condition as stated inside its own coercions, as it does inside its methods: in a coercion of `object Box[\nat k\](w: ZZ32) where { k < 4 }`, `g(x)` for `g[\nat n\](v: Vec[\n\]): ZZ32 where { n < 4 }` is refused, 'k < 4, which nothing here states'
- Reproducer: `ProjectFortress/compiler_tests/SizeConditionsCompiled.test`
- Notes now: fixed `4376d876e`; full text: history, R-1584
- The notes gained: fixed `4376d876e`; full text: history, R-1584; they lost: siblings: 1585. The default met here: a condition open at a call is met where a clause around it states it alike, and the object's where clause is around its coercion. The same call in a method of Box compiles; walk runs the program, prints 3 and PASS. Probe, compiled on the prelude: `coerce(x: Vec[\k\]) = Box[\k\](g(x))` and `m(x: Vec[\k\]): ZZ32 = g(x)` in Box, `b: Box[\3\] = Vec[\3\](7)` in...

## Row 1585, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker decides an object's size condition at a constructor call whose static arguments it infers, and leaves it to the instance at one …
- Claim at the base: the compiled checker decides an object's size condition at a constructor call whose static arguments it infers, and leaves it to the instance at one that writes them: in `mk[\nat j\](v: Vec[\j\]): Any`, `Box(v)` is refused, 'j < 4, which nothing here states', `Box[\j\](v)` compiles; walk runs both
- Reproducer: `ProjectFortress/compiler_tests/SizeConditionsCompiled.test`
- Notes now: fixed `4376d876e`; full text: history, R-1585
- The notes gained: fixed `4376d876e`; full text: history, R-1585; they lost: siblings: 1584. `object Box[\nat k\](v: Vec[\k\]) where { k < 4 }`. The type environment's constructor arrow carries the object's where clause (`typechecker/staticenv/STypeEnv.scala:249-258`), which unmetCondition decides at an inferred call; `STypesUtil.makeArrowFromFunctional` gives a constructor's arrow none, as the object's conditions are decided where its type is used, which a written call...

## Row 1586, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker does not decide a generic function's size condition at a reference whose static arguments are written and that is passed as a …
- Claim at the base: the compiled checker does not decide a generic function's size condition at a reference whose static arguments are written and that is passed as a value: `app(g[\1\])` for `g[\nat n\](): ZZ32 where { n > 1 } = n` and `app(f: () -> ZZ32): ZZ32 = f()` compiles and runs, printing 1
- Reproducer: `ProjectFortress/compiler_tests/XXXSizeConditionWrittenCallRefusedCompiled.test`
- Notes now: fixed `4376d876e`; full text: history, R-1586
- The notes gained: fixed `4376d876e`; full text: history, R-1586; they lost: siblings: R-1539. Walk refuses the reference, 'Function g is not applicable: its where clause requires 1 > 1.'. The written arguments instantiate the reference's arrow with its size comparisons kept (`scala_src/useful/STypesUtil.scala:494-514`, clearStaticParams, at eae2497ba5), and only `Functionals.checkApplicable` decides them, where an arrow is applied: a local bound to the reference, `h =...

## Row 1589, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: both paths refuse an object whose hidden field `x` stands beside an inherited method `x(s: String)`, 'Getter/setter declarations should not be …
- Claim at the base: both paths refuse an object whose hidden field `x` stands beside an inherited method `x(s: String)`, 'Getter/setter declarations should not be overloaded with method declarations.', though a hidden field declares no getter
- Reproducer: `ProjectFortress/tests/HiddenFieldBesideFunctionalMethod.fss`
- Notes now: fixed `b335c9cf2`; full text: history, R-1589
- The notes gained: fixed `b335c9cf2`; full text: history, R-1589; they lost: "A field declared with modifier hidden has no implicit getter method", and the field shadows the inherited method inside the object (`basic/declarations.tex`, "Reach and Scope of Declarations"). `ExprDisambiguator.checkAccessorsBesideInherited` counts every field as a getter (`ExprDisambiguator.scala:1037-1048` at 55114c94f4), where the desugarer makes none for a hidden one (`DesugaringVisitor....

## Row 1590, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: both paths refuse an exported type alias of an array type that the component declares the same, 'due to a different declaration of the type alias': …
- Claim at the base: both paths refuse an exported type alias of an array type that the component declares the same, 'due to a different declaration of the type alias': `type V3 = RR64[3]` in an api and in its component, with nothing else in either
- Reproducer: `ProjectFortress/tests/ExportTypeAliasDiffers.test`
- Notes now: fixed `d71d78137`; full text: history, R-1590
- The notes gained: fixed `d71d78137`; full text: history, R-1590; they lost: siblings: 1536. `ExportChecker.equalTypeAliases` compares the two declarations as written through `equalTypes`, which has no case for an `ArrayType` or a `MatrixType` and answers false (`scala_src/typechecker/ExportChecker.scala:543-578` at b800a0070b); its comment calls them removed after type checking, and the alias check runs before it. Program: api `ArrayAliasApi` with `type V3 = RR64[3]`,...

## Row 1591, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: both paths compare an exported type alias with the component's as parsed, its names as resolved, not as scanned text: a component's `type P = ZZ32` …
- Claim at the base: both paths compare an exported type alias with the component's as parsed, its names as resolved, not as scanned text: a component's `type P = ZZ32` satisfies an api's `type P = (ZZ32)`, and one text `type X = T` that names `NameA.T` in the api and `NameB.T` in the component is refused
- Reproducer: `ProjectFortress/tests/ExportTypeAliasDiffers.test`
- Notes now: fixed `d71d78137`; full text: history, R-1591
- The notes gained: fixed `d71d78137`; full text: history, R-1591; they lost: siblings: 1536. `ExportChecker.equalTypeAliases` compares the two syntax trees by `equalTypes` (`scala_src/typechecker/ExportChecker.scala:512-578` at d42561c1ff): the parser keeps no redundant parenthesis, and `equalIds` compares each name's api. The footnote compares them after ASCII conversion and scanning, which is not built. Probes: api `ExpParen`, `type P = (ZZ32)`, its component `type P...

## Row 1592, rewritten (claim, notes)

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: neither path refuses a method's size parameter that has the name of a size variable of its trait's `where` clause: `m[\nat q\](x: Bytes[\q\]): ZZ32 = x.n` in `trait AnyW comprises { W[\q\] } where [\nat q\]` loads, compiles and runs, though the two declarations' reaches overlap
- Claim at the base: neither path refuses a type declaration whose name a type declaration of overlapping reach declares: `f[\A\]` beside a trait `A` runs, and a where clause's alias `A` in `f(x: B): String where { type A = ZZ32 }`, beside a trait `A` and `type B = A`, also replaces the `A` that `B` names
- Reproducer: none
- Notes now: siblings: 852. The text makes two declarations of one name in one namespace with overlapping reaches a static error, and lets no static variable shadow. The other cases are fixed (`tests/TypeAliasDeclaredTwiceRefused`): a static parameter or a `where` alias named as a type of its reach, a clause's type variable `E` named again by `m[\E\]`, and a size parameter named as its trait's own are refused, 'Type E is already declared.' (`compiler/disambiguator/TypeDisambiguator.java`). At 7263291eb8, with `object Bytes[\nat k\](n: ZZ32) end`, `object W[\nat b\](w: ZZ32) extends AnyW end` and `println(W[\3\](1).m(Bytes[\5\](42)))`: `bin/fortress`, and `fortress compile` then `run`, print 42.
- The notes gained: error, and lets no static variable shadow. The other cases are fixed (`tests/TypeAliasDeclaredTwiceRefused`): a static parameter or a `where` alias named as a type of its reach, a clause's type variable `E` named again by `m[\E\]`, and a size parameter named as its trait's own are refused, 'Type E is already declared.' (`compiler/disambiguator/TypeDisambiguator.java`). At 7263291eb8, with `object Bytes[\nat k\](n: ZZ32) end`, `object W[\nat b\](w: ZZ32) extends AnyW end` and `println(W[\3\](1).m(Bytes[\5\](42)))`: `bin/fortress`, and `fortress compile` then `run`, print 42.; they lost: error unless one shadows the other, and no type declaration shadows. The disambiguator lets a static parameter (`LocalStaticParamEnv`) and a where alias (`LocalTypeAliasEnv`, d42561c1ff) hide a type of their name; the expander looks a where alias up where `B` is used, so `f` takes a `ZZ32`: compiled 'No such method ZZ32.name.', walk 'Unification error: ... f param 1 (x:ZZ32) got arg AObj'. `f[\...

## Row 1593, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled export check ignores the `where` clause of an exported trait's or object's header: a component's `trait Lab[\T\]` with `abstract lab(): …
- Claim at the base: the compiled export check ignores the `where` clause of an exported trait's or object's header: a component's `trait Lab[\T\]` with `abstract lab(): T` satisfies an api's `trait Lab[\T\] where { type L = T }` with `abstract lab(): L`
- Reproducer: `ProjectFortress/compiler_tests/XXXExportTraitWhereClause.test`
- Notes now: fixed `d71d78137`; full text: history, R-1593
- The notes gained: fixed `d71d78137`; full text: history, R-1593; they lost: siblings: 841. The text satisfies a trait or object declaration only by one with the same header, and its footnote lets only the order of the modifiers, of the clauses and of the types in the extends, excludes and comprises clauses differ. `scala_src/typechecker/ExportChecker.scala:78` ignores where clauses 'for now', and the expander drops a where alias from both declarations before the check...

## Row 1595, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: on the compiled path the class loader stops with `NumberFormatException`, 'Illegal embedded sign character', where it makes an instance that reads as …
- Claim at the base: on the compiled path the class loader stops with `NumberFormatException`, 'Illegal embedded sign character', where it makes an instance that reads as a value a size that is a power at a negative exponent, `isz[\2^e\]` at `e = -1` for `isz[\int k\](b: IBox[\k\]): ZZ32 = k`, not refusing that size
- Reproducer: `ProjectFortress/compiler_tests/IntPowerNegativeExponentRun.test`
- Notes now: fixed `4376d876e`; full text: history, R-1595
- The notes gained: fixed `4376d876e`; full text: history, R-1595; they lost: siblings: 1563, 1564. The loader's stamp of a size read as a value parses the instance's size as a number before `Naming.sizeOutOfKind` fits it (`runtimeSystem/MethodInstantiater.java:225` at 7030dbaf41); a power that `Naming.sizeOp` leaves uncomputed is no numeral there. Walk refuses the program at load, 'The static argument 2^-1 is out of range for a nat parameter'. The gate's step 7 at 7030d...

## Row 1596, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, an `opr`-parameter method of a type that its component instantiates nowhere is not held to the overloading rules with its component's …
- Claim at the base: under walk, an `opr`-parameter method of a type that its component instantiates nowhere is not held to the overloading rules with its component's operators: `opr OP(self, y: ZZ32): ZZ32` in `trait Baz[\opr OP\]` beside `opr OTIMES(a: Any, b: ZZ32): String` loads and runs
- Reproducer: `ProjectFortress/tests/OprParamNoInstanceOverloadRefused.fss`
- Notes now: fixed `54a7b190c`; full text: history, R-1596
- The notes gained: fixed `54a7b190c`; full text: history, R-1596; they lost: siblings: 1502, 1520, 342. The checker refuses it at `OTIMES`, 'For OTIMES, the return type of (Baz[\OTIMES\], ZZ32)->ZZ32 ... should be a subtype of the return type of (Any, ZZ32)->String', by its reading of the rule, settled from the team's sources: at each instance at the operator it passes, and over the type's parameters at every operator of the unit where no instance fixes it. At 8d7128af6...

## Row 1597, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a component that imports an api declaring a trait with an `opr`-parameter method stops at its first call, also with no instance of the …
- Claim at the base: under walk, a component that imports an api declaring a trait with an `opr`-parameter method stops at its first call, also with no instance of the trait: `println("imported")` stops, '** bug! Failed to find overload member OP for _RewriteFnOverloadDecl'
- Reproducer: `ProjectFortress/tests/OprParamTraitImportedWalk.fss`
- Notes now: fixed `54a7b190c`; full text: history, R-1597
- The notes gained: fixed `54a7b190c`; full text: history, R-1597; they lost: siblings: 1519, 1157. `bin/fortress OprB6.fss` at 8d7128af67, the api `OprA2.fsi` declaring `trait Baz[\opr OP\]` with `opr OP(self, y: ZZ32): ZZ32`: the message above at `OprB6.fss:4:13-30`; the base 47ec9dd496 stops the same way on `OprB3.fss` (the research's run). The same trait declared in the program's own component runs. Programs `OprA2.fsi`, `OprA2.fss`, `OprB6.fss`: `explorations/review...

## Row 1598, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker crashes, `OptionUnwrapException` in `STypesUtil.gatherMethods`, on a component that instantiates a trait with an `opr` parameter …
- Claim at the base: the compiled checker crashes, `OptionUnwrapException` in `STypesUtil.gatherMethods`, on a component that instantiates a trait with an `opr` parameter that an imported api declares: `object Qux extends Baz[\OCIRC\]` for the api's `trait Baz[\opr OP\]` with `opr OP(self, y: ZZ32): ZZ32`
- Reproducer: `ProjectFortress/one_library_tests/OprParamImportedInstance.test`
- Notes now: fixed `54a7b190c`; full text: history, R-1598
- The notes gained: fixed `54a7b190c`; full text: history, R-1598; they lost: siblings: 1569, 1571. `fortress typecheck OprB3.fss` at 8d7128af67: 'edu.rice.cs.plt.tuple.OptionUnwrapException', at `STypesUtil.gatherMethods` (`scala_src/useful/STypesUtil.scala:1877`) from `allMethods` (`:1868`) and `OverloadingChecker.providedBy` (`scala_src/typechecker/OverloadingChecker.scala:781`), which climb batch 42c's rung D3 added; the base before it, 47ec9dd496, exits 0 (the resea...

## Row 1599, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a component that imports an api declaring a trait with an `opr`-parameter method and declares a top-level operator of its …
- Claim at the base: the compiled checker refuses a component that imports an api declaring a trait with an `opr`-parameter method and declares a top-level operator of its own, 'Operator not found', at the api's method: `opr OTIMES(a: ZZ32, b: ZZ32): String` beside `object Qux extends Baz[\OTIMES\]`
- Reproducer: `ProjectFortress/one_library_tests/OprParamImportedOwnOperator.test`
- Notes now: fixed `54a7b190c`; full text: history, R-1599
- The notes gained: fixed `54a7b190c`; full text: history, R-1599; they lost: siblings: 1569, 1598. `fortress typecheck OprB5.fss` at 8d7128af67, and at 47ec9dd496 by the research's run: 'OprA2.fsi:3:7-8: Operator not found: ...OprA2.fsi:3:3-4:1', 'File OprB5.fss has 1 error.' The program is valid: `ZZ32` excludes `Baz[\OTIMES\]`. Without its own operator the importer gets the checker's crash on an imported `opr` trait instead (R-1598). Programs `OprA2.fsi`, `OprA2.fss`,...

## Row 1600, closed as FIXED

- Section: 10. Strings, maps and printing. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: the one library's `Object.asDebugString` gives the article `a` before a type name that starts with a capital `A`, `E`, `I` or `O`, as `a EqualTo: …
- Claim at the base: the one library's `Object.asDebugString` gives the article `a` before a type name that starts with a capital `A`, `E`, `I` or `O`, as `a EqualTo: EqualTo`, since it compares the name's first character with the lowercase `a`, `e`, `i` and `o` only, on both paths
- Reproducer: `ProjectFortress/tests/AnyNativesIntrinsicWalk.fss`
- Notes now: fixed `802b5fccb`; full text: history, R-1600
- The notes gained: fixed `802b5fccb`; full text: history, R-1600; they lost: siblings: 363. `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:43-44` at 8d7128af67: `firstChar = ilk[0]` and `if firstChar = 'a' OR: firstChar = 'e' OR: firstChar = 'i' OR: firstChar = 'o' then "an " else "a " end`; `ilkName` spells the declared type name, capitalised. Walk, and compiled under the one library, at 8d7128af67: `a EqualTo: EqualTo`, `a Owl: Owl`, `a Apple: Apple` for the libr...

## Row 1602, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: compiled against the one library, a getter of a built-in number read in a generic body on a value of the type parameter dies at run time, `NoSuchMethodError`: `v.zero` for `v: T`, `T extends { Number, MultiplicativeRing[\T\] }`, at `RR64`; so the library's `matrix[\RR64,2,2\](1.5)` dies
- Reproducer: `explorations/reviews/architecture-debt-2026-12-22/programs/NumberGetterInGenericBody.fss`
- Notes: siblings: 1101. At e95e207f4e: '… FRR64.zero()'. Beside it, `IntegerOneInGenericBody.fss` (`v.one` at `ZZ32`) and `MatrixOfNumber.fss` (`Library/FortressLibrary.fss:3457`) die so too. Walk runs all three. `x.zero` on an `RR64` outside a generic, and a value object of the program's in a generic, run compiled. Read: the loader writes the payload class `FRR64` for `T` as the call's owner, where the getter is in `fortress/FortressLibrary$RR64` (`CodeGen.java:682-704`, `MethodInstantiater.java:263-279`); `asString` runs, since `FValue` holds one. No gated test yet. So at `ZZ64`, `ZZ`, `NN32`, `ZZ8`; `QQ`, a trait, runs.

## Row 1603, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a dotted method with a size parameter that a subtrait declares again with a narrower result dies, `AbstractMethodError`, where a call at the supertrait's type reaches an object whose extends clause, or a trait's above it, lists the subtrait after another trait
- Reproducer: `explorations/reviews/architecture-debt-2026-12-22/programs/SizedMethodLaterSupertrait.fss`
- Notes: siblings: 1170, 1464. At e95e207f4e, under either library. `w.atSize[\2\](1)` for `w: Wide = Later`, `object Later extends { Other, Narrow }`, dies; with `Narrow` first, with a type parameter for the size, or at `Later`'s own type it runs. Walk runs all. In the one library, `r.subarray[\0,2,1\](1)` for a vector at `ReadableArray1` dies so (`SubarrayThroughReadable.fss` beside it): `Vector` lists `AnyVector` before `Array1`. Read: `CodeGen.laterSupertraitBridges` skips a method for which `parameterTypesAtInstance` gives null, as for a static parameter that is not a type (`CodeGen.java:1492-1493`, `:1639`). No gated test yet.

## Row 1604, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker can take a generic type for another instance of its trait where a loaded api declares a type of the trait's name without static parameters: `takes(FullCrate[\String\]())` for `takes(c: Crate[\ZZ32\])` compiles and runs, and whether it does varies with the state of the caches
- Reproducer: `explorations/reviews/architecture-debt-2026-12-22/programs/CrateOfAnother.fss`
- Notes: siblings: 404, 850. At e95e207f4e, prelude: compiled with neither api of the program in `analyzed_cache`, accepted, the run prints 1; with both there, refused, 'not applicable'; one library, accepted. Walk refuses the call. `TypeAnalyzer.scala:268` finds the static parameters of `C[\A\] <: C[\B\]` by the trait's bare text (`TraitTable.declaredTypeCons`), the first match in a set in identity-hash order; from a trait with fewer parameters, `zip` drops the arguments left. A repair uses the index that the case's guard has. Workaround: another name.

## Row 1605, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a component whose one function satisfies the same declaration of two exported apis, neither containing the other: `twice(x: ZZ32): ZZ32` in both; the same at a trait is refused, 'Multiple exported API declarations must not be satisfied by a single definition'
- Reproducer: `explorations/reviews/architecture-debt-2026-12-22/programs/TwoExportsOneFunction.fss`
- Notes: The team's note: "A definition in a component must not match more than one declaration in exported APIs" (`basic/components/intro.tex:41`); its test `compiler_tests/XXX1i` refuses the trait. At e95e207f4e, either library. `ExportChecker.scala` records an exported name only inside the test that it is recorded already (functions `:140-153`), so never; read, the same for variables, `opr` parameters, dimensions and units, not run. Types have the right braces. Not run under walk, which checks no exports but type aliases (R-841).

## Row 1606, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker's error on a component's second exported api lists the first api's declarations too: with `firstOnly` missing for `LacksFirst` and `secondOnly` for `LacksSecond`, the error on `LacksSecond` lists both as missing from it
- Reproducer: `explorations/reviews/architecture-debt-2026-12-22/programs/TwoExportsLacking.fss`
- Notes: At e95e207f4e: 'but does not define all declarations in LacksSecond. Missing declarations: {firstOnly(x:ZZ32):ZZ32 at …/LacksFirst.fsi, secondOnly(x:ZZ32):ZZ32 at …/LacksSecond.fsi}'. `ExportChecker.checkExports` sets `missingDecls`, `multipleDecls` and `wrongDecls` before its loop over the exported apis and does not empty them in it (`ExportChecker.scala:98-100`); read, so a component wrong for its first api alone is refused for each later one too.

## Row 1607, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses every component that it checks after one with a variance error in the same JVM, with the earlier component's error: `VarianceAfter`, 'VarianceRefused.fss:5:12: Type error: static parameter T is declared to be covariant but …'
- Reproducer: `explorations/reviews/architecture-debt-2026-12-22/programs/VarianceAfter.test`
- Notes: siblings: 404, 1299. At e95e207f4e, `fortress junit VarianceRefused.test VarianceAfter.test` fails both, 'File VarianceAfter.fss has 1 error.'; compiled in a JVM of its own, `VarianceAfter` has no error. `VarianceChecker` keeps its errors in a list of the singleton object, which nothing empties (`VarianceChecker.scala:48`). So a gated test that refuses a program by this check would fail each compiled test after it in its JVM; no suite has one (`compiler_tests/VarianceTest*` are accepted).

## Row 1608, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker leaves the numerals of tuples in a `typecase`'s clauses, or at a `label`'s end and exits, at their numeral types: for `q = typecase x of String => (1, 2) else => (3, 4) end`, `(c, d) = q` is refused, 'Right-hand side has type OR((NaturalNumeral[\1,10,1\], …'
- Reproducer: `explorations/reviews/architecture-debt-2026-12-22/programs/NumeralTupleTypecase.fss`
- Notes: siblings: 1324, the same with single numerals. At e95e207f4e, either library; the label, `NumeralTupleLabel.fss` beside it. An `if` of the same tuples compiles and runs. Walk runs both programs. `Functionals.tupleJoin` (`Functionals.scala:1801`) has cases for a block, a `do`, an `if`, a `case`, a `try` and an atomic block, and none for a `typecase` or a `label`, which `resultLeaves` has. Workaround: a declared type, `q: (ZZ32, ZZ32) = …`, which runs.

## Row 1609, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a numeral outside its place's type in a `try` with a `finally` clause: `n: ZZ32 = try 3000000000 finally g() end` compiles, and its class fails verification, 'VerifyError'; without the `finally` it is refused, 'out of range for ZZ32'
- Reproducer: `explorations/reviews/architecture-debt-2026-12-22/programs/OutOfRangeFinally.fss`
- Notes: siblings: 1156. At e95e207f4e, either library. The run: 'Inconsistent stackmap frames'. The text: a numeral outside the range of its place's type is a static error (`literals.tex:226`). `NumeralConversion.outOfRangeAt` takes a `try` only where it has no `finally` (`CoercionOracle.scala:709`). A numeral in range there runs. Walk refuses the binding as it runs, after the `finally` clause: 'RHS expression type ZZ64 is not assignable to LHS type ZZ32'.

## Row 1610, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a component's class file depends on whether the jar of a component whose api it imports lies in `bytecode_cache` when it compiles: the stack-map frame at a join of two types of the other component names their common class with the jar there, and `java/lang/Object` without it
- Reproducer: `explorations/reviews/disk-caches-2026-12-22/scripts/e6-order.sh`
- Notes: siblings: 1576, 1540. At e95e207f4e: `UseShapes` compiled before `Shapes` and after it gives two `UseShapes.class`, 1,932 and 1,948 bytes; both print 9, 4, 42. Without the library's five jars, 15 of 404 compiled tests differ, and run alike. Cause: `ManglingClassWriter.componentJar` (`compiler/codegen/ManglingClassWriter.java:102-124`) reads the jar around the repository, and a missing one answers `Object`. No dependency is recorded. Workaround: compare jars compiled from folders in one state.

## Row 1611, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a compiled program keeps the constant that its numeral was folded to when the library component whose coercion body gave it changes and is compiled again: `fortress compile` of the program writes nothing, and it runs with the old value beside a new program with the new one
- Reproducer: `explorations/reviews/disk-caches-2026-12-22/scripts/e10-coercion-body.sh`
- Notes: siblings: 1576. At e95e207f4e, over a copy of the prelude: `x: RR64 = 7` in `Seven`, then `RR64`'s coercion edited to divide by the radix and `CompilerBuiltin` compiled: `Seven`, compiled again, prints 7.0, and `Later`, the same text, 0.7. `NumeralCoercionFold.cached` (`compiler/codegen/NumeralCoercionFold.java:108-124`) tells the repository nothing, and a component's staleness follows apis alone (`repository/GraphRepository.java:576-640`). Any fact read from another component's tree has the same fault.

## Row 1612, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: a compile of one of two programs of one name, in two folders, leaves the other's jar in place and exits 0, so `fortress run` runs the wrong program: `a/Twin`, `b/Twin`, then `a/Twin` compiled again, prints b's text
- Reproducer: `explorations/reviews/disk-caches-2026-12-22/scripts/e1-names-and-states.sh`
- Notes: siblings: 757. The chapter: the newly installed component "shadows the old one". An entry of `analyzed_cache` is named by the component and a hash of its source's path (`compiler/NamingCzar.java:263-265`), its jar by the component alone (`compiler/codegen/CodeGen.java:482`), and the repository never looks at the jar. Run at e95e207f4e (the script's 1, `programs/twin/`). Workaround: a caches folder for each program, as `mg-compiled.sh` does.

## Row 1613, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: a source replaced by a file with an older date is taken as unchanged: `fortress compile` writes nothing and exits 0, and `fortress run` runs the program that was there before
- Reproducer: `explorations/reviews/disk-caches-2026-12-22/scripts/e1-names-and-states.sh`
- Notes: siblings: 757. At e95e207f4e (the script's 3): `Step.fss` compiled and run, then replaced by `cp -p` of an older file, then compiled, exit 0, and run: it prints the replaced text. An entry holds nothing of its source but the path; the test is `youngest source > entry` by file dates (`repository/GraphRepository.java:614`), so `mv`, `cp -p` or an unpacked archive goes unseen, on both paths by reading. Workaround: `touch` the source.

## Row 1614, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: `fortress compile` reads back an api's entry that an earlier phase left, as if it were finished: after `fortress disambiguate` of a component or an api whose api declares a type alias, a valid component is refused, "does not define all declarations", or the checker dies with a `MatchError`
- Reproducer: `explorations/reviews/disk-caches-2026-12-22/scripts/e1-names-and-states.sh`
- Notes: siblings: 757. At e95e207f4e (the script's 4, `programs/alias/`): without the `disambiguate`, `Lengths` and `UseLengths` compile and print 42. The commands `disambiguate`, `grammar`, `desugar` and `typecheck` write the same files of `analyzed_cache` as `compile` (`Shell.java:74-75`, `repository/CacheBasedRepository.java:104-141`), and no entry says which phase it reached; the alias is expanded in a later phase. Workaround: a caches folder of its own for each of these commands.

## Row 1615, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: the entry of a root api of the library is never made again when an api that it imports changes: with `StandardTotalOrder` renamed in `CompilerAlgebra.fsi`, which `CompilerBuiltin.fsi` imports by its old name, a compile from a filled folder passes, and one from an empty folder reports 3 errors
- Reproducer: `explorations/reviews/disk-caches-2026-12-22/scripts/e5-roots.sh`
- Notes: At e95e207f4e. The roots, which every unit depends on (`compiler/WellKnownNames.java:117-142`), are `CompilerLibrary`, `CompilerBuiltin`, `CompilerAlgebra` and `AnyType`, or `FortressLibrary`, `FortressBuiltin` and `AnyType`. Their nodes get no edge: the line is commented out (`repository/GraphRepository.java:155`) since the team's f86b10acf5 of 2009-07-14, with no reason. Under walk, an edit of `Stream.fsi` leaves `FortressLibrary`'s api entry. Workaround: `touch` the root apis after an edit of an api that they import.

## Row 1616, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: a cache entry that its writer did not finish stops every later run that reads it, with a message that names no file, until it is deleted by hand: walk killed while it writes `FortressLibrary`'s api entry, then walk twice, "bug! Error reading node type FnHeader", exit 1
- Reproducer: `explorations/reviews/disk-caches-2026-12-22/scripts/e8-torn.sh`
- Notes: siblings: 1576. At e95e207f4e, one SIGKILL under walk, and entries cut in half: an api's or the program's own entry stops `compile` ("Error reading node type Param"), `FortressLibrary`'s two trees stop walk, and `CompilerBuiltin`'s tree makes the numeral fold print `EOFException` and compile other bytecode, exit 0. `ASTIO.writeJavaAst` writes in place (`nodes_util/ASTIO.java:115-120`), and the new date makes the entry valid. A second process that reads meanwhile can meet the same (no run). Workaround: delete the entry.

## Row 1617, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: a helper's method renamed at the same signature is not seen as a change of the helper class: `fortress compile` of a program that binds it writes nothing and exits 0, and the run dies with `NoSuchMethodError`, where a compile without the program's entry refuses, "names no static helper"
- Reproducer: `explorations/reviews/disk-caches-2026-12-22/scripts/e11-helper.sh`
- Notes: At e95e207f4e, with a helper class of the probe's own. `ForeignJava.subsetHash` (`repository/ForeignJava.java:419-436`) hashes the types of each public method, not its name. A changed result type is seen. `ant compileAll` hides it in the tree's own caches, which it empties when a helper changes; a private folder keeps it. Repair: hash the name too.

## Row 1618, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: the caches folder is worked out twice, by Java and by two shell scripts, and they differ: with `JAVA_FLAGS="-Dfortress.caches=F"`, the form that `default_repository/configuration` prints as its example, a compile writes to F, and `fortress run` looks in the default folder, "Could not load Step"
- Reproducer: `explorations/reviews/disk-caches-2026-12-22/scripts/e1-names-and-states.sh`
- Notes: siblings: 757. At e95e207f4e (the script's 5). `ProjectProperties.CACHES` (`repository/ProjectProperties.java:299-302`) reads the property, the variable, then the configuration files, `.fortress/` and `~/.fortress/` among them; `bin/fortress_classpath` and `bin/run_classpath` read only the variable. The same split holds for `-Dfortress.library=one`. Workaround: set `FORTRESS_CACHES` and `FORTRESS_LIBRARY`.

## Row 1619, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tools).
- Claim: one private caches folder used with both libraries can keep a jar of the other library: a component compiled with the prelude, with `FORTRESS_LIBRARY=one`, then with the prelude again leaves the one library's jar, and the last compile writes nothing and exits 0
- Reproducer: `explorations/reviews/disk-caches-2026-12-22/scripts/e7-both-libraries.sh`
- Notes: siblings: 757. At e95e207f4e: `Greeting.jar` has 552 bytes after the first compile, 536 after the second and the third. The two libraries' api entries lie side by side in the folder, so after one compile with each both look current, and no entry of a program says which library it was compiled with. The default folders are apart (`repository/ProjectProperties.java:299-302`), so only a folder named by `FORTRESS_CACHES` meets this. The switch-over ends it. Workaround: one folder for each library.

## Row 1620, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker takes `covariant` on an object's static parameter and reads the object type as covariant: for `value object Tag[\covariant S\](x: RR64)`, `read(t: Tag[\Animal\])` of a `Tag[\Dog\]` compiles, and the program dies at load, `VerifyError`
- Reproducer: `explorations/perf-probes/variance/CovObject.fss`
- Notes: siblings: R-404, R-850. The team gives the modifier to a trait's parameter alone (`Documentation/Specification/Prose/Language/types.tick:322-323`), and an object's parameters are "always invariant" (`Papers/Variance/lang.tex:113-115`). `VarianceChecker` passes each declaration that is no trait (`VarianceChecker.scala:113-114`), and the subtype test reads any declaration's mark (`TypeAnalyzer.scala:266-283`). The table of representations rests on the rule: an unboxed `Tag` would lose which type its value has (`explorations/representation-design/05-variance.md`, section 5.1). Fix before rung C2a: refuse the modifier there

## Row 1621, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker does not check a covariant parameter's place in an `extends` clause: for `trait Q[\covariant X\] extends P[\X\]`, `P` invariant, a `QImpl[\Dog\]` is taken as a `P[\Animal\]`, and `p.takes(Cat)` type-checks for `P`'s `takes(x: X)`
- Reproducer: `explorations/perf-probes/variance/CovOverInvariant.fss`
- Notes: siblings: R-404, R-850. The value would lie in two instantiations of `P`, which exclude each other. Naden's note: "we cannot declare a type parameter to be covariant and then use it in a invariant position in the extends clause" (`Papers/RuntimeInstantiation/2012-7-12 using constraints.txt:243-244`). `VarianceChecker` reads the trait's own members only (`VarianceChecker.scala:105-111`); the same method written in `Q` is refused (`CovDirect.fss` beside it). The run dies at the call as R-404's does. No library line uses the modifier

## Row 1622, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: compiled, a `typecase` clause at a static parameter `T`, stamped at a tuple type, matches only a tuple of exactly those element types, with no error: `fits[\(Animal, Animal)\]` of a pair of `Dog`s takes the `else`, where a clause written at `(Animal, Animal)` fits; walk fits both
- Reproducer: `explorations/perf-probes/variance/TupleAtT.fss`
- Notes: siblings: R-404. At e95e207f4e the stamped method holds `instanceof Tuple⟦Animal,Animal⟧` (read in the run's expanded classes). Stamping passes the type instruction on (`runtimeSystem/MethodInstantiater.java:341-345`), and the writer under it opens union types only (`compiler/codegen/ManglingMethodVisitor.java:117-130`), where code written at the type calls the test by elements (`InstantiatingClassloader.generalizedInstanceOf`). An arrow type at `T`: by reading, alike, not run. Workaround: write the type in the clause

## Row 1623, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a generic object whose getter or method answers its own static parameter dies at a call through a supertrait that declares it at a wider type, `AbstractMethodError`: `Generic[\S\](item: S)` below `trait AnyC`, whose `item` is of type `Any`; a plain object at `ZZ32` runs, and walk runs both
- Reproducer: `explorations/perf-probes/variance/NarrowAtParameter.fss`
- Notes: siblings: R-1603. At e95e207f4e: 'Receiver class ...Generic⟦FZZ32⟧ does not define or inherit an implementation of the resolved method abstract Any item()'. `narrowsReturnType` (`compiler/codegen/CodeGen.java:1534-1545`) asks both result types to be trait types, so a static parameter gets no bridge. Alike with the getter written out, for a dotted method, and at a bound `Object`. The library's `Singleton[\T\]` below `AnySingleton`'s `x(): Any` has the shape; no library line calls it so. Workaround: a getter of another name in the supertrait, with a body that calls the first

## Row 1624, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: compiled against the one library, a computed integer constant does not reach a program's own number type through the type's coercion from the constant's default: `x: ZZ128 = 3 + 4` is refused though `ZZ128` coerces from `ZZ32`, and `seven() = 3 + 4` is `false`
- Reproducer: `explorations/perf-probes/user-zz128/Consts128.fss`
- Notes: siblings: 1452, 1131. The curator's decision: the constant reaches such a type as its default, by the type's coercion from that. At e95e207f4e `buildNonTuple` gives no coercion for a constant of kind `STATIC` at a type that no library api declares (`scala_src/typechecker/CoercionOracle.scala:221`), and `defaultFits` (`impls/Functionals.scala`) takes the default by subtyping only. So `=` runs over `(Any, Any)`. At a place: 'has type NaturalNumeral[\1,10,7\], but declared type is UserZZ128.ZZ128' (`ConstPlaces128.fss`). Walk converts (`Coercions.java:70`), and at `ZZ64` both paths do. `= 14/2` is `false` on both paths, a `QQ`. Workaround: write the digits, or bind it at `ZZ32` first.

## Row 1625, opened

- Section: 6. Integer arithmetic. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: on both paths a shift or a power whose count or exponent is a program's own `Integral` ends in `MatchFailure`: the one library reads an `AnyIntegral` count by a `typecase` over its nine integer types with no `else`
- Reproducer: `explorations/perf-probes/user-zz128/Checks128.fss`
- Notes: siblings: 487. `e1` to `e4` there: `ZZ128`, `ZZ64` and `QQ` bases and `ZZ64 LSHIFT`. `shiftCount32`, `shiftCount64` and `powerCount32` (`Library/FortressLibrary.fss:829-879` at e95e207f4e) and `QQ`'s `^` (`:710-721`) name `ZZ`, `ZZ64`, `ZZ32`, `NN64`, `NN32` and the 8- and 16-bit types; a value object below `Integral[\ZZ128\]`, which the checker accepts, is none. Repair: a getter `asZZ` on `AnyIntegral`, which each integer has, and an `else` that reads it (`openings.patch` beside the program; under walk the four then run). Workaround: convert the count, as `n LSHIFT k.asZZ32`.

## Row 1626, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a static argument inferred from a value whose object lies below a program's own trait is the object, where the library's `Ratio` is read as `QQ`: `takesM(keep(m()))` for `m(): Mark = Dot(1)`, `keep[\T\](x: T): Cell[\T\]` and `takesM(c: Cell[\Mark\])` is refused
- Reproducer: `explorations/perf-probes/user-zz128/TraitArg.fss`
- Notes: siblings: 705, 364. 'Unification error: … takesM param 1 (c:Cell[\Mark\]) got arg Cell[\Dot\]'. Compiled, it runs: the static type `Mark` gives `T`. Walk reads five library objects as the trait that they stand for, `Ratio` as `QQ` and four string objects as `String`, from a table by name (`interpreter/evaluator/types/LanguageTypes.java:28-35` at e95e207f4e), so `takesQ(keep(q()))` runs. Walk has no static type to read. Workaround: write the static argument, `keep[\Mark\](m())`.

## Row 1627, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: on both paths a number of a numeral coercion does not convert into a program's own number type: `Price(v)` in the numeral coercion of `value object Price(p: Cents)`, where `Cents` takes a numeral, is refused; at a library number type it converts
- Reproducer: `explorations/perf-probes/user-zz128/Nested.fss`
- Notes: siblings: 1131, 1132. By the curator's decision each of the four numbers converts where it stands, as a numeral does, into the type that its place fixes. Compiled against the one library: 'Cents->Price is not applicable to an argument of type ZZ'; walk: 'got arg 7:ZZ of type ZZ'. The checker converts a number at the ten bounded library types by a table of names (`numberTargetNames`, `scala_src/typechecker/CoercionOracle.scala:606`, `:213-216` at e95e207f4e), and into `QQ` by its coercion from `ZZ`. Workaround: call the inner type's constructor, `Price(Cents(v))`.

## Row 1628, opened (changed after the landing)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: on both paths, under the one library, a call can take a numeral at another type than the value's beside it: `n = 7` for `n: ZZ64` runs `ZZ64`'s `=` with a `ZZ32`, and `f = 0.1` is `false` for `f: RR32 = 0.1`
- Reproducer: `explorations/perf-probes/numeral-pairs/NumeralValues.fss`
- Notes: siblings: 1016, 1017. The curator's rule: a numeral beside a value of a known type takes the value's type; the section named here still states the default's order. For `x: RR64 = 3000000000`, `x = 3000000001` is `true`: the narrowest type that takes it, `RR32`, rounds it (`numeralAttempt`, `Functionals.scala:1365`, at e95e207f4e). `<=` answers right. A program's `f(n, 7)` runs `f(a: ZZ64, b: ZZ32)` beside `f(a: ZZ64, b: ZZ64)` (`NumeralOwn.fss`, beside the reproducer). Repair with a prototype: `explorations/reviews/numerals-beside-typed-values-2026-12-22.md`, section 5. Workaround: bind the numeral at the value's type.

## Row 1629, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: a component's own function that bears an imported variable's name, `limit(x: ZZ32)` beside an imported `limit: ZZ32`, is accepted on both paths, where the specification refuses it: walk runs the function, and compiled its call dies, `NoClassDefFoundError: P$limit`
- Reproducer: `ProjectFortress/tests/XXXFunctionNamedAsImportedVariableWalk.fss`
- Notes: siblings: 343, 1235, 1592. The text: 'any nonfunctional declaration must not be overloaded'. Name binding, which both paths run, leaves a name with a variable and a function in scope a variable reference (`ExprDisambiguator.scala:471`, `case _ => return vref`), so the code generator reads the component's class for a variable that it does not have. At e95e207f4e under either library with a program's own api, and under the prelude with `characterMaxRadix`. A component's own variable of an imported name is accepted too, and its value is read on both paths. Two such declarations in one component are refused: 'Top-level variable limit is already declared.' Workaround: a free name.

## Row 1630, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: on the compiled path the class loader renames a field read after a static parameter of the code around it: in `get[\nat n\](x: Bx): ZZ32 = x.n` for `object Bx(n: ZZ32)`, `get[\3\](Bx(7))` dies, 'NoSuchMethodError: ... FZZ32 FieldNamedAsSize$Bx.3()', where walk prints 7
- Reproducer: none
- Notes: The loader's stamp translates a called method's name through the instance's static arguments (`runtimeSystem/MethodInstantiater.java:284`, `xlation.getMethodName`; `InstantiationMap.java:33-44` and `:365-384`, at e95e207f4e), so the getter `n` becomes `3`, read in the code. Probe at e95e207f4e, the program above with `run()` printing REACHED, the call and PASS: `bin/fortress compile` exits 0, `bin/fortress run FieldNamedAsSize` prints REACHED and dies; `bin/fortress FieldNamedAsSize.fss` prints 7 and PASS. Workaround: name the static parameter apart from the fields that the body reads.

## Row 1631, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: on the compiled path the class loader makes an instance at a size that `Naming.sizeOp` leaves uncomputed, a power at a negative exponent: `mk[\0 - 1\]()` for `mk[\int e\](): Any = IBox[\2^e\](0)` and `object IBox[\int k\](v: ZZ32)` runs on, where walk refuses the size
- Reproducer: none
- Notes: siblings: 1595. `Naming.refusedInstance` passes over a size that is not a numeral (`runtimeSystem/Naming.java:1350-1362`, `isSizeNumeral`, at e95e207f4e), and an uncomputed size stays its postfix spelling; only a size read as a value is refused, at the loader's stamp. Probe at e95e207f4e, `run()` printing REACHED, binding `x = mk[\0 - 1\]()` and printing 'PASS: the instance at 2^-1 was made': `bin/fortress compile NegPowNoValue.fss` exits 0, `bin/fortress run NegPowNoValue` prints REACHED and the PASS line.

## Row 1632, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a reference with written static arguments to an overloaded name passed where only a declaration whose size condition fails at them fits: `app(k[\0\])` for `k[\nat n\](): ZZ32 where { n > 1 }` beside `k[\nat n\](x: ZZ32): ZZ32` and `app(f: () -> ZZ32)`; walk refuses it
- Reproducer: none
- Notes: siblings: 1009, 559. The reference is refused only where no declaration meets its conditions at the written arguments (`scala_src/typechecker/impls/Functionals.scala:2523-2533` at 60a364e973); its type is still the intersection of every declaration's arrow, the failing one's among them. Probe RefOverloaded, `run()` printing `app(k[\0\])` and PASS, at e95e207f4e and at Z4's head: `bin/fortress compile` exits 0 and the run dies, 'Unable to read serialized data for ... Intersection' (R-559's crash); `bin/fortress RefOverloaded.fss` refuses, 'Function k is not applicable: its where clause requires 0 > 1.'

## Row 1633, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a coercion that writes its object's type where the object's clause constrains a type parameter: `coerce(y: Holder[\T\]) = BoxS[\T\](y.v.area())` in `object BoxS[\T extends Object\](a: ZZ32) where { T extends Shape }`, 'Ill-formed type: BoxS[\T\]'; walk runs it
- Reproducer: none
- Notes: siblings: 1584. The message goes on 'The static argument T does not satisfy the corresponding bound Shape.' The desugarer lifts a coercion out of its object with the coercion's own clause alone (`compiler/desugarer/CoercionLifter.scala:142-164`), and the well-formedness check reads that clause (`scala_src/typechecker/TypeWellFormedChecker.scala:333-342` at 3534825660); the body's type check reads the object's too since rung Z4 (`impls/Decls.scala:53-69`), so the base's 'No such method T.area.' is gone. In a method the body compiles. Probe SkCoerceTypeWhere at e95e207f4e and at 3534825660: `bin/fortress compile` exits 255; `bin/fortress SkCoerceTypeWhere.fss` prints 9, 16 and PASS.

## Row 1634, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a reference with written static arguments to a functional method of a generic trait, passed as a value: `app(fm[\3\])` for `fm[\nat n\](self): ZZ32` in `trait T[\nat k\]`, `object P extends T[\2\]` and `app(f: P -> ZZ32)`; walk prints 3
- Reproducer: none
- Notes: siblings: 1012. The message: 'P->ZZ32->ZZ32 is not applicable to an argument of type T[\k\]->ZZ32.' The probe's method has `where { n > k }`, met at 3 > 2. The reference's arrow keeps the trait's lifted static parameter `k`, which only a call fixes (`scala_src/typechecker/impls/Functionals.scala:2479-2495`, `rewriteOverloading`, at 60a364e973). The same method of a trait without static parameters is passed and called. Probe SkLiftedFmRefOk at e95e207f4e: `bin/fortress compile` exits 255; `bin/fortress SkLiftedFmRefOk.fss` prints REACHED, 3 and PASS.

## Row 1635, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a call whose chosen declaration is plain never runs another component's more specific generic declaration: `gb(s)` at `s: Any = "s"`, with the caller's own `gb(x: Any)` and an api's `gb[\X extends Object\](x: X)`, runs the plain body
- Reproducer: explorations/compile-ladder/rung-compiled-generic-call-reaches-plain/probes/skeptic/GenBelowPlain.fss
- Notes: siblings: R-1306, R-538. The mirror of R-1306. Compile `GenBelowA.fss` first, from `probes/skeptic/`. Walk prints 'generic plain', both libraries 'plain plain', on the base e95e207f4e and after C6. The checker adds to a call's set no declaration whose static parameters the call does not fix (`STypesUtil.reachedOverloadings`, `scala_src/useful/STypesUtil.scala`); an arm for one would run at the value's type, R-538's reading. With both declarations in one component the dispatch reaches the generic one.

## Row 1636, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a generic operator whose name holds a slash, as `opr ///[\X extends Object\](a: X, b: X)`, kills its caller's class load, 'ClassFormatError: Illegal class name "SlashGeneric⚙$///..."'
- Reproducer: ProjectFortress/compiler_tests/XXXGenericOperatorSlash.test
- Notes: Walk prints 'generic'. The template's class takes the operator's name unescaped (`runtimeSystem/Naming.java`, `genericFunctionPkgClass`), and the name's mangling reads `/` as a package's separator. On the base e95e207f4e and after C6. A plain operator of such a name runs, as the library's string `//` does. Workaround: another operator name.

## Row 1637, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a mutable local of arrow type, captured by a closure or not, dies with `ClassCastException` when read after an assignment of a function of a strict subtype, `f := fn (x: Any): ZZ32 => 8` for `var f: ZZ32 -> ZZ32`; a top-level `var` and a `var` field so assigned run, as walk does
- Reproducer: none
- Notes: at 9350d22731 `CodeGen.forAssignment` stores the function uncast, where a declaration's first value is cast to the arrow type (`conditionallyCastParameter`) and runs; `LocalMutableVar` and `MutableTaskVarCodeGen` read it by `VarCodeGen.castCellValue` (`VarCodeGen.java:405-410`), a `CHECKCAST` to the arrow's interface; a top-level `var` and a `var` field read by `InstantiatingClassloader.generalizedCastTo`, which wraps it. Programs and output: `compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md`, section 4; the same on both libraries. Workaround: write the function at the variable's arrow type.

## Row 1638, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (specification).
- Claim: the specification gives an implicit setter to a `settable` field alone, where both paths give one to an object's `var` field and to one initialized by `:=`, hidden or not, by the team's later rule: `o.x := 7` outside `object O` with `var x: ZZ32 = 0` runs
- Reproducer: ProjectFortress/tests/setterTest.fss
- Notes: The text: "the var modifier without settable only affects implementations". It came into the tree with the whole specification at `0f49d86983` (2009-11-06), before the decisions since 1.0 beta were added. The team gave a mutable field its setter at `3a97529083` ('Fixed a bug recognizing settable fields without modifiers') and `56afbe7a16`, both of 2008-08-18, which added to `setterTest.fss` the `:=` and the `var` field that it assigns from outside; `Compiled6.bj.fss`: 'Should be no setter, since z is not mutable'. By the curator's rule the team's later decision wins. The desugarer and the index read `NodeUtil.declaresSetter`. Repair: the text, in the revision form.

## Row 1639, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: both paths accept an explicit getter whose return type is not a supertype of its field's type: `x: ZZ32 = 5` beside `getter x(): String = "a"` loads, and `O.x` is the string
- Reproducer: `ProjectFortress/tests/XXXFieldGetterTypeRefusedWalk.fss`
- Notes: siblings: 1304. "the type of the field must be a subtype of the return type of any getter and a supertype of the parameter type of any setter". `OverloadingChecker.checkSetters` compares a setter with the getter of its name, never a getter with its field (`OverloadingChecker.scala:557-573` at ea3f608116). `fortress compile` under the one library accepts the same object, and the program prints a.

## Row 1640, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: both paths accept a trait's field named without `self` in the trait's body, `g(): ZZ32 = v` in `trait T` with `v: ZZ32`, and die where it is read: walk 'undefined variable [$v]', compiled 'NoClassDefFoundError: CONST'
- Reproducer: `ProjectFortress/tests/XXXNakedTraitFieldRefusedWalk.fss`
- Notes: siblings: 126. The section's note of 2008-11-08: naked references to a field "within trait declarations are not allowed", "We require a dotted field access"; name binding's own comment agrees, then puts the trait's fields in scope all the same (`ExprDisambiguator.scala:165-168` at ea3f608116). `objects.tex`, "Field Declarations", says in passing that such a reference invokes the getter, so today's answer is wrong on either reading. Workaround: `self.v`.

## Row 1641, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts an object that leaves an inherited abstract field undefined, `object I extends R end` with `trait R` declaring `y: ZZ32`, and a read of `r.y` dies, 'AbstractMethodError'; walk refuses the object at load, 'does not define an abstract method'
- Reproducer: `ProjectFortress/compiler_tests/XXXAbstractFieldUndefined.test`
- Notes: siblings: 1303. An abstract field is an implicit declaration of an abstract getter. `AbstractMethodChecker.isAbstractMethod` reads a field's implicit getter as abstract only where the field has the modifier `abstract` (`AbstractMethodChecker.scala:264-268` at ea3f608116); an explicit `getter y(): ZZ32` left undefined is refused, 'has no concrete implementation in the object'. A hidden field `y` of the object, which declares no getter, leaves it undefined too.

## Row 1642, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, an `opr`-parameter method of a type that its component instantiates is held to the overloading rules at an instance's operator only where the run calls it: `object Qux extends Baz[\OTIMES\]` beside `opr OTIMES(a: Any, b: ZZ32): String` loads and runs where nothing calls `OTIMES`
- Reproducer: none
- Notes: siblings: 1596, 1520, 1269. The checker refuses it, 'For OTIMES, the return type of (Baz[\OTIMES\], ZZ32)->ZZ32 ... should be a subtype of the return type of (Any, ZZ32)->String'. Program `OprAOnlyNoCall`: `trait Baz[\opr OP\]` with `opr OP(self, y: ZZ32): ZZ32 = y`, `object Bar extends Baz[\ODOT\]`, `object Qux extends Baz[\OTIMES\]`, that `OTIMES`, `run(): () = println("loaded")`; `bin/fortress` prints `loaded` from a filled cache at a83474f2e2 and at e95e207f4e. From an empty cache R-1520 refuses it. A call of `OTIMES` on a `Qux` is refused. An instance that passes a parameter around it, `trait Sub[\opr OQ\] extends Baz[\OQ\]` alone (SkFwd), loads too.

## Row 1643, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: neither path refuses a component's instance of an imported api's `opr`-parameterised trait whose method breaks the overloading rules with its own operator: `object Qux extends Baz[\OTIMES\]`, the api's `Baz[\opr OP\]` with `opr OP(self, y: ZZ32): ZZ32`, beside `opr OTIMES(a: Any, b: ZZ32): String`
- Reproducer: none
- Notes: siblings: 1569, 1597, 1598. Walk too. The declarations a component declares or imports satisfy the overloading rules, and `Qux` inherits `OTIMES` (`basic/trait-parameters.tex`, "Operator Parameters"). Program `OprB9`, importing the research's `OprA2.fsi`: at a83474f2e2 `bin/fortress typecheck` exits 0 on the one library and `bin/fortress` prints `loaded`; on the base it met R-1598 and R-1597 first. With a plain imported trait declaring `opr OTIMES(self, y: ZZ32): ZZ32` (`OprB10`) both paths refuse, 'For OTIMES, the return type of (OprA4.Plain, ZZ32)->ZZ32 ... should be a subtype of ... (Any, ZZ32)->String'.

## Row 1644, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a component's operator named like an `opr` parameter of its trait is read beside every operator that the component calls, so a valid program is refused at load: `opr OTIMES(a: String, b: String): String` beside `trait Caz[\opr OTIMES\]` with `opr OTIMES(self, y: ZZ32): ZZ32`
- Reproducer: none
- Notes: siblings: 1520, 1597. Program SkOwnName, with `run(): () = println("a" OTIMES "b")`: `bin/fortress` refuses it on e95e207f4e and b05a9d4ab8, from a filled cache too: 'Overloading of juxtaposition(a:String,b:String) ... and OTIMES(a:String,b:String) ... fails because their parameter lists have the same types'; `fortress typecheck` on the one library exits 0. `ExprDisambiguator.opRefHelper` lists the unit's `opr`-parameter methods, by the parameter's name, for each operator reference, and walk binds that name to the operator too. An imported api's are left out. Workaround: name the parameter otherwise.

## Row 1645, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator crashes on a call of the operator that an instance takes from an imported api's `opr`-parameterised trait: `Qux OCIRC 5` for `object Qux extends Baz[\OCIRC\]`, the api's `trait Baz[\opr OP\]` declaring `opr OP(self, y: ZZ32): ZZ32`
- Reproducer: none
- Notes: siblings: 1599, 1569, 1519. The checker accepts it since R-1599's repair, which it was refused by before. `fortress compile` on the one library at b05a9d4ab8 (program SkUse, api SkA): 'NullPointerException: Cannot invoke "...TypeConsIndex.staticParameters()" because "tst_tci" is null', at `CodeGen.forFunctionalRef` (`CodeGen.java:5588`), which looks the trait up in the component's own `typeConses` alone. The same trait declared in the component (SkUseO) compiles and prints `got 5`. Under walk both stop, 'Expect all oprefs to be top level OCIRC' (R-1519). Workaround: declare the trait in the component.

## Row 1646, opened

- Section: 4. Operators and overloading under walk. Status: FIXED. Class: implementation gap (walk).
- Claim: under walk, the load check of a generic object's own dotted methods over every instance read a method that leaves out a parameter type at `Any`, not …
- Reproducer: `ProjectFortress/tests/MethodTypesFromImplementedWalk.fss`
- Notes: fixed `124078e48`; full text: history, R-1646

## Row 1647, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a dotted method of no parameters beside one whose lone parameter has the type `Any` is not read by the Subtype Rule: `k(x: Any): String` beside `k(): ZZ32` in an object loads, though the call's argument `()` lies below `Any`; the compiled checker refuses the pair
- Reproducer: `ProjectFortress/tests/XXXReturnRuleDottedAnyBesideNullaryRefusedWalk.fss`
- Notes: siblings: 1577, 1648. `OverloadedFunction.acrossLengths` reads one parameter beside more only. Read beside none too, it refused `FortressLibrary`'s `Box[\T\]` (`Library/FortressLibrary.fss:5399`): after the desugarer walk cannot tell a field's getter `val()` and setter `val(param_val: T)`, which the checker reads as kinds apart (`OverloadingChecker.scala:644-650`), from two methods. The checker's half is in `tests/NullaryBesideLoneParameterRefused.fss`, where walk refuses another pair first. The `XXX` test: walk prints `7` and `any`. Beside an inherited `m()`, which the Meet Rule refuses, `O.m()` runs either method, from run to run.

## Row 1648, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a top-level function of no parameters beside one whose lone parameter has the type `Any` is not read by the Subtype Rule: `f(x: Any): String` beside `f(): ZZ32` loads and `f()` gives `7`, where the compiled checker refuses the pair
- Reproducer: `ProjectFortress/tests/XXXReturnRuleAnyBesideNullaryRefusedWalk.fss`
- Notes: siblings: 1551, 1647. `OverloadedFunction.validOnDeclaredDomains` reads two top-level functions of different lengths by `acrossLengths`, which reads one parameter beside more only (`OverloadedFunction.java:1404`). Probe `f(x: Any): String = "any"`, `f(): ZZ32 = 7` (the `XXX` test's pair): walk prints `f() = 7`, `f(n) = any`; `FORTRESS_LIBRARY=one fortress typecheck`: 'For f, the return type of ()->ZZ32 ... should be a subtype of the return type of Any->String', 1 error.

## Row 1649, opened

- Section: 10. Strings, maps and printing. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: the library's `Map` compares its keys by `CMP` and `<` though `Key` is unbounded: the compiled checker refuses `Library/Map.fss`, and under walk a `Map[\Any, ZZ32\]` holding the key `"a"` stops at `member(("b", 7))`, 'Failed to find any matching overload' at `Map.fss:53`
- Reproducer: none
- Notes: siblings: 1578, 1448, 1660. The api's refused `member` pair masked the component's errors: on a copy, `FORTRESS_LIBRARY=one fortress typecheck Map.fss` gives 'Missing parameter type for kv1' (`Map.fss:151`, R-405's form), and with `lt` typed 14 errors, 'Could not check call to operator CMP ... not applicable to an argument of type (Key, Key)' (`:53`, `:336`, `:343`, `:350`, `:357`, `:386`), `<` (`:152`), `fromCovariantCollection` (`:185`), 'No such method ... ivgen' (`:281-282`). The repair, a bound on `Key` or another order, is a design.

## Row 1650, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, an `override` whose one parameter has the type `Any` overrides no inherited method of another number of parameters: `override m(x: Any)` over `m(a: ZZ32, b: ZZ32)` is refused at load, 'does not override any inherited declaration'; the compiled checker accepts it
- Reproducer: `ProjectFortress/tests/XXXOverrideAnyBesideTwoParamsWalk.fss`
- Notes: siblings: 1577, 1652. An `override` overrides an inherited declaration whose parameter type is a strict subtype of its own, and a dotted call's `(ZZ32, ZZ32)` is one of `Any` (`basic/overloading.tex`, "Applicability to Dotted Method Calls"). `Constructor.overriddenBy` (`Constructor.java:1011` at 85e625dc40) passes over an inherited method of another length. Also at e95e207f4e. Since W4, `m(x: Any)` without the modifier there is refused by the Meet Rule. Workaround: declare `m(a, b)` in the object too.

## Row 1651, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: on both paths a dotted varargs method of two plain parameters beside one whose lone parameter has the type `Any` is not read by the Subtype Rule: `m(x: Any): String` beside `m(a: ZZ32, b: ZZ32, xs: ZZ32...): ZZ32` in an object loads, and `O.m(n, n)` runs the second
- Reproducer: `ProjectFortress/tests/XXXReturnRuleDottedAnyBesideVarargsRefused.fss`
- Notes: siblings: 1567, 1577, 1503. Walk: `OverloadedFunction.acrossLengths` reads no varargs method, so the top-level pair loads too, which the checker refuses. Checker: `checkOverloading` reads a varargs method beside a plain one at the plain one's own number of parameters alone (`OverloadingChecker.scala:995` at 2a2caa7d9d), one here, which two plain parameters never take, and `atOneParameter` leaves varargs pairs to that loop. Also at e95e207f4e.

## Row 1652, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator dies on an `override` whose one parameter has the type `Any` over an inherited method of two parameters, which the checker accepts: `override m(x: Any)` over `m(a: ZZ32, b: ZZ32)` stops the compile, 'IndexOutOfBoundsException: Index 1 out of bounds for length 1'
- Reproducer: `ProjectFortress/compiler_tests/XXXOverrideAnyBesideTwoParamsCompiled.test`
- Notes: siblings: 1106, 1230, 1650. `CodeGen.generateForwardingFor` (`CodeGen.java:982`, from `dumpOverloadedMethodChaining`, `:2051`) forwards the inherited method's two parameters to the override's one, and `InstantiatingClassloader.pushParamsNotSelf` (`:933`) reads past its arguments. At e95e207f4e and 85e625dc40.

## Row 1653, opened

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: library bug (tests).
- Claim: `tests/ArrayFactoryNumberTypes.fss:40` is ill-typed under the static rules: `b DOT b` for `b = array1[\ZZ32,2\]().fill(2)`, typed `Array1[\ZZ32,0,2\]`, names the library's `DOT`, declared over vectors and matrices, so the compiled checker refuses it where walk dispatches on the run-time `Vector`
- Reproducer: `ProjectFortress/tests/ArrayFactoryNumberTypes.fss`
- Notes: siblings: R-1276. `array1[\T, nat s0\]():Array1[\T,0,s0\]` (`Library/FortressLibrary.fsi:1958`) builds a `Vector` by a `typecase` at run time (F-229). Step 10 at 97e7d92a28, one library: 'Could not check call to operator DOT', each declaration 'not applicable to an argument of type (Array1[\ZZ32,0,2\], Array1[\ZZ32,0,2\])'. The line dates from a0f839ad7e2; the program stopped so on 2026-11-24 (`explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv:99`). Fix: take `v DOT v` in a `typecase` arm `v: Vector[\ZZ32,2\] =>`.

## Row 1654, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: library gap vs spec (library).
- Claim: `CMP` of an integer with a `QQ` second is refused where the `QQ` first is taken: `z CMP q` for `z: ZZ32` and `q: QQ`, while `q CMP z` and `z < q` answer; `QQ` alone of the ordered number types declares no `CMP` of its own
- Reproducer: `ProjectFortress/tests/XXXRationalCmpIntegerFirst.fss`
- Notes: siblings: R-517. The specification's `QQ` declares `opr CMP(self, other: QQ): Comparison`, and each integer type coerces into `QQ`; the library's `QQ` inherits `StandardPartialOrder`'s (`Library/FortressLibrary.fsi:182`), whose `self` is the trait, into which no integer coerces. Walk on 2e96b6f9b0: 'Failed to find any matching overload, args = (5: ZZ32,QQ)'; the checker, one library: 'Could not check call to operator CMP'. Fix: `QQ`'s own `CMP`, with the trait's body. Workaround: `q CMP z` turned round.

## Row 1655, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker refuses a numeral at the `fill` of an array whose element type is not the numeral's default: `array1[\ZZ64,2\]().fill(1)` is an ambiguous coercion between two declarations of one type, 'E->T; E->T'; at `ZZ32` it compiles, and walk runs both
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryFillNumeral.test`
- Notes: siblings: R-694. `StandardMutableArrayType` declares `fill(v:E):T` with a body over the abstract `fill(v:E):T` of its parent `StandardImmutableArrayType` (`Library/FortressLibrary.fsi:1833`, `:1843`), and the choice by coercion keeps both, as R-694's keeps an overridden declaration; by reading, not traced. Seen on the base e95e207f4e and on the rung, at `array1` and `array2`. Workaround: the factory that takes a value, `array1[\ZZ64,2\](1)`.

## Row 1656, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled export check ignores the `where` clause of a method of an exported trait or object: a component's `abstract pick[\U\](x: U): U` satisfies its api's `abstract pick[\U\](x: U): U where { U extends Mw }`
- Reproducer: none
- Notes: siblings: 1593. The text satisfies an exported abstract method only by one with the same header. `ExportChecker.equalFnHeaders` binds each header's where clause and compares none (`scala_src/typechecker/ExportChecker.scala:964` at 2da8aa925c), as `equalTraitTypeHeaders` did before R-1593's fix; the expander also drops a method's where-clause alias from both declarations. Probe: api `ExpMethodWhere`, `trait Mw` with the method above, its component without the clause: `bin/fortress compile ExpMethodWhere.fss` rc 0, no error, at 2da8aa925c. Walk compares no member of an api (R-841).

## Row 1657, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled export check ignores the `where` clause of an entry of an exported trait's or object's extends clause: a component's `trait Cx[\E\] extends Base` satisfies its api's `trait Cx[\E\] extends Base where { E extends Base }`
- Reproducer: none
- Notes: siblings: 1593. The text satisfies a trait or object declaration only by one with the same header, and its footnote lets only the order of the types in the extends clause differ. `ExportChecker.equalTraitTypeWheres` binds the entry's where clause and compares only its type (`scala_src/typechecker/ExportChecker.scala:1158` at 2da8aa925c). Probe: api `ExpExtendsWhere` with `trait Base end` and the trait above, its component with `extends Base`: `bin/fortress compile ExpExtendsWhere.fss` rc 0, no error, at 2da8aa925c.

## Row 1658, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a component's untyped parameter that its exported api's declaration types, where another parameter of the declaration has an array type: api `f(a: RR64[3], n: ZZ32): ZZ32`, component `f(a: RR64[3], n): ZZ32 = n`, 'Missing parameter type for n'
- Reproducer: none
- Notes: siblings: 405. The text expands each construct of an exported api's declaration to include the api's types. `ApiTypeExtractor.sameParamTypes` (`scala_src/typechecker/ApiTypeExtractor.scala:207-219`) compares the parameter types by `ExportChecker.equalTypes`; read in the code, not run apart: the api's index holds its normalized `Array1[\RR64,0,3\]` and the component is read before its normalization (`compiler/StaticChecker.java:195-209`). Probe: `ArrParam.fsi` and `.fss` as above, `FORTRESS_LIBRARY=one bin/fortress compile ArrParam.fss`: 'Missing parameter type for n', rc 255, on the base and at 2da8aa925c.

## Row 1659, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: both paths refuse a component's own trait or object whose name an on-demand import offers, the library's own names among them: `trait T end` beside `import ReachB.{...}`, whose api declares a `trait T`, 'Type name may refer to: T, ReachB.T'
- Reproducer: none
- Notes: siblings: 813, 1592. The text imports a name on demand only where the component provides no explicit declaration of it. `TopLevelEnv.explicitTypeConsNames` adds the on-demand names to the unit's own (`compiler/disambiguator/TopLevelEnv.java:342` at 95bfc4937d), against `TypeNameEnv`'s comment, and the trait's self type then names two types (`TypeDisambiguator.handleTypeName`). Probes, base and 95bfc4937d alike: `StarOwn`, as above, walk and compiled on the prelude, rc 255; `OwnMaybe`, `trait Maybe end` with no import, walk 'Type name may refer to: Maybe, FortressLibrary.Maybe', rc 255.

## Row 1660, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: the library's `quicksort[\T\](xs: List[\T\])` compares two values of its unbounded `T` by `<`: the compiled checker refuses `Library/QuickSort.fss`, which `Map` imports, so a compiled program that uses `Map` is refused when it is linked; walk runs the program
- Reproducer: `ProjectFortress/tests/MapMemberPairKey.fss`
- Notes: siblings: 1649, 1466. `Library/QuickSort.fss:56` at f4ed6c702d. The gate's step 7, one library: the program compiles, and `fortress link` stops, 'QuickSort.fss:56:81-85: Could not check call to operator <', each declaration 'not applicable to an argument of type (T, T)'. The array's overload beside it bounds `T extends StandardTotalOrder[\T\]` (`:48`). That bound here refuses `Library/QuickCheck.fss:1080`, which sorts a `List[\Any\]` (`:823`), and `:1128`, a list of pairs, so the repair waits on R-1649's answer. Workaround: pass the order, `quicksort(lt, xs)`.
