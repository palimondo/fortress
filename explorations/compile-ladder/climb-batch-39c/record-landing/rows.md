<!-- The record-landing workflow's evidence of the gap ledger: each row that 229ff3c18..e62bfbded opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- rewritten: 323, 446, 996
- noted: 387, 1212, 1367, 1380
- closed as FIXED: 641, 713, 786, 871, 894, 952, 957, 962, 985, 1004, 1037, 1130, 1280, 1314, 1329, 1358, 1359
- opened: 1382, 1383, 1384, 1385, 1386, 1387, 1388, 1389, 1390, 1391, 1392, 1393, 1394, 1395, 1396, 1397, 1398

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 323, rewritten (claim, notes)

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a singleton object's field initializer that reads a top-level mutable variable declared later is refused, which the compiled path runs: `f: ZZ32 = d` in `object Holder` above `var d: ZZ32 = 5` gives 'Attempt to find type of uninitialized variable: thunk (IntLiteralExpr …)'
- Claim at the base: **`walk` rejects a singleton object's field initializer that reads a top-level *mutable* variable declared later in the component**, which the compiled path runs: `ProgramError: Attempt to find type of uninitialized variable: thunk (IntLiteralExpr …)` at the field's own line
- Reproducer: none
- Notes now: siblings: R-1023. Before its initialization the later variable's cell holds a thunk that a plain reference passes on unforced (R-1023's mechanism). With the later variable immutable, `d: ZZ32 = 5`, walk prints 'Holder.f = 5'. A typed or computing top-level reader of a later mutable variable fails too (R-1023); an untyped one that is only printed passes (`tests/InitOrderWithMutable.fss`). Run at d0991fccc6; outputs in `compile-ladder/rung-walk-overloading-names/REPORT.md`, "7. The ladder programs, and other programs run".
- The notes gained: siblings: R-1023. Before its initialization the later variable's cell holds a thunk that a plain reference passes on unforced (R-1023's mechanism). With the later variable immutable, `d: ZZ32 = 5`, walk prints 'Holder.f = 5'. A typed or computing top-level reader of a later mutable variable fails too (R-1023); an untyped one that is only printed passes (`tests/InitOrderWithMutable.fss`). Run at d0991fccc6; outputs in `compile-ladder/rung-walk-overloading-names/REPORT.md`, "7. The ladder programs, and other programs run".; they lost: Controls: with the later variable immutable (`d: ZZ32 = 5` for `d: ZZ32 := 5`) walk accepts the program, and `ProjectFortress/tests/InitOrderWithMutable.fss` shows walk accepts a *top-level* initializer reading a later mutable variable; the failure is specific to a singleton object's field. Compiled: `a = 11 b = 10 c = 12 Holder.f = 5 d = 5`. Probes `explorations/compile-ladder/repair-r1-atomic...

## Row 387, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under `walk`, a body whose return type is declared is not converted by coercion: `r(): Wide = NarrowOf(3)` returns the `NarrowOf`, and `r().big` ends the run with "Cannot find definition for method", where the compiled run converts and answers `3`
- Reproducer: `ProjectFortress/tests/XXXCoercionReturnRungC.fss`
- Notes now: siblings: R-153. The team switched the interpreter's return check off: `if (true \|\| t.typeMatch(x)) return x;` (`interpreter/evaluator/values/Simple_fcn.java:45` at c124c6b65), so a return converts nothing: `retR64(x: RR32): RR64 = x` answers `1.5 : RR32`. A numeral at a declared return type converts there (`ProjectFortress/tests/ZZOneGetterWalk.fss`). By the triage's answer to review-queue items 34 and 461, walk's `ZZ64` for a size of 2^31 or more read as a value is this row's, where a size read as a value is a `ZZ32` that raises `IntegerOverflow`: `tests/NatBigSizeWalk.fss` asserts the `ZZ64`. Workaround: write the value at the declared type (`1.0 headDim`). full text: history, R-387
- The notes gained: (`interpreter/evaluator/values/Simple_fcn.java:45` at c124c6b65), so a return converts nothing: `retR64(x: RR32): RR64 = x` answers `1.5 : RR32`. A numeral at a declared return type converts there (`ProjectFortress/tests/ZZOneGetterWalk.fss`). By the triage's answer to review-queue items 34 and 461, walk's `ZZ64` for a size of 2^31 or more read as a value is this row's, where a size read as a value is a `ZZ32` that raises `IntegerOverflow`: `tests/NatBigSizeWalk.fss` asserts the `ZZ64`.; they lost: (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Simple_fcn.java:45` at c124c6b65), so a return converts nothing: `retR64(x: RR32): RR64 = x` answers `1.5 : RR32`. A numeral at a declared return type converts there (climb batch 29 rung N), so `ZZ`'s `zero` and `one` getters, whose bodies the numeral fold makes numerals, answer `ZZ` values (`ProjectFortress/tests/ZZOneGetterWa...

## Row 446, rewritten (claim, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: a call whose argument's static type lies above a sized arm's domain, with a size the call cannot fix, as `ee(a)` for `a: Any` beside `ee[\nat n\](x: ZZ32)` reading `n` and `ee(x: Any)`, compiles, and at run time both paths run that arm with no size; compiled, a Java `NumberFormatException`
- Claim at the base: a call whose argument's static type lies above a sized arm's domain, with a size the call cannot fix, compiles, and at run time both paths run that arm with no size; where the arm reads its size the compiled run dies with a Java `NumberFormatException`
- Reproducer: none
- Notes now: siblings: R-400. The checker types `ee(a)` at `ee(x: Any)`, the one declaration applicable; dispatch then takes the sized arm for a `ZZ32` value: compiled 'NumberFormatException' (`MethodInstantiater.java:227` at c124c6b65), walk 'undefined variable [n]'. The numeral form `ee(5)` is refused, 'Could not infer static argument nat n without context' (`compiler_tests/XXXSizedArmUnfixableRefused`). The instance of a size that a call reaches only by dispatch is not described (`appendices/changes.tex`, "Passages not yet revised"). Workaround: write the static argument. Probe `explorations/compile-ladder/rung-unknown-size-arm/probes/skeptic/SkDynZZ32Val.fss`, in the parent of `ab067d9b6`.
- The notes gained: The checker types `ee(a)` at `ee(x: Any)`, the one declaration applicable; dispatch then takes the sized arm for a `ZZ32` value: compiled 'NumberFormatException' (`MethodInstantiater.java:227` at c124c6b65), walk 'undefined variable [n]'. The numeral form `ee(5)` is refused, 'Could not infer static argument nat n without context' (`compiler_tests/XXXSizedArmUnfixableRefused`). The instance of a size that a call reaches only by dispatch is not described (`appendices/changes.tex`, "Passages not yet revised"). Workaround: write the static argument. Probe `explorations/compile-ladder/rung-unknown-size-arm/probes/skeptic/SkDynZZ32Val.fss`, in the parent of `ab067d9b6`.; they lost: `ee[\nat n\](x: ZZ32): ZZ32 = n` beside `ee(x: Any): ZZ32 = 2`: `ee(a)` for `a: Any` holding a `ZZ32`, and `ee(5)`, its numeral read at `ee(x: Any)` and made a `ZZ32` (`scala_src/typechecker/impls/Functionals.scala:288-292` at b3a0639603), die compiled with 'NumberFormatException: For input string: "n"' (`MethodInstantiater.java:227` at `c124c6b65`); walk gives 'undefined variable [n]'; at the...

## Row 641, closed as FIXED

- Section: 15. Performance and program shape. Status: NEGATIVE-BOUNDED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled code calls `BaseTask.inATransaction()` before every read and write of a mutable local, top-level variable or `var` field, outside `atomic` …
- Claim at the base: compiled code calls `BaseTask.inATransaction()` before every read and write of a mutable local, top-level variable or `var` field, outside `atomic` too: about 1 to 2 ns a check, 64 % of a loop over an array with mutable locals (7 checks an element), 9 to 15 % of a scalar accumulator loop
- Reproducer: `ProjectFortress/src/com/sun/fortress/compiler/codegen/LocalTransactionCheckJUTest.java`
- Notes now: fixed `1232ddc85`; its test is the unit-test class compiler/codegen/LocalTransactionCheckJUTest, 'Tests run: 3, Failures: 0' on the merged tree; the check stays at a captured local, a top-level variable and a var field, by review-queue items 504 and 510, and at an access outside the blocks of a local that an atomic block of its scope names; full text: history, R-641
- The notes gained: fixed `1232ddc85`; its test is the unit-test class compiler/codegen/LocalTransactionCheckJUTest, 'Tests run: 3, Failures: 0' on the merged tree; the check stays at a captured local, a top-level variable and a var field, by review-queue items 504 and 510, and at an access outside the blocks of a local that an atomic block of its scope names; full text: history, R-641; they lost: Emitted by `compiler/codegen/VarCodeGen.java`: `LocalMutableVar` (a local), `MutableTaskVarCodeGen` (a variable captured by a task) and `MutableStaticBinding` (a top-level `var`; through `MutableFieldVar` an object's `var` field, whose cell the object holds), not by `MutableFValue`; an immutable field has no check. Measured on `8f0bc7389` at one thread by a shadow of `inATransaction()` returnin...

## Row 713, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: walk refuses at load, 'fails the Meet Rule', `f[\T extends { K, R[\T\] }\](x: T)` beside `f(x: Z)`, where `K comprises { A, B, C }`, `Z excludes { A, …
- Claim at the base: walk refuses at load, 'fails the Meet Rule', `f[\T extends { K, R[\T\] }\](x: T)` beside `f(x: Z)`, where `K comprises { A, B, C }`, `Z excludes { A, B }` and `C extends Z` but not `R`, which the compiled checker accepts and runs: only `C` could meet both, and the bound rules it out
- Reproducer: `ProjectFortress/tests/OverloadTwoBoundsClosedTraitExclusionWalk.fss`
- Notes now: fixed `e3c1f5413`; full text: history, R-713
- The notes gained: fixed `e3c1f5413`; full text: history, R-713; they lost: siblings: R-690, R-786. The pair is valid, since the exclusion test's reduction reads the static parameters' bounds, and walk must accept the pairs that the checker accepts, so walk's refusal is the defect. The checker's exclusion test reads `T` at the top of the meet as its bounds, `K & R[\#T\] & Z`, which its normal form makes Bottom (`TypeSchemaAnalyzer.meetEmptyWithBounds`; P-157): `compile...

## Row 786, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses two generic declarations whose type parameters' bounds exclude, a valid pair: `tint[\T extends Red\](x: Box[\T\])` beside …
- Claim at the base: the compiled checker refuses two generic declarations whose type parameters' bounds exclude, a valid pair: `tint[\T extends Red\](x: Box[\T\])` beside `tint[\T extends Blue\](x: Box[\T\])`, `Red`, `Blue` and `Box` objects, 'Invalid overloading of tint'; walk loads it
- Reproducer: `ProjectFortress/compiler_tests/ExclusionExcludingBoundsBox.test`
- Notes now: fixed `182160360`; full text: history, R-786
- The notes gained: fixed `182160360`; full text: history, R-786; they lost: siblings: R-741, R-740, R-713. Walk reads two type parameters whose bounds exclude as never one type (`mayBeEqual`, `OverloadedFunction.java:1539` at c124c6b65). The checker's reduction makes of the two one parameter bounded by both, `[\T$6 extends Blue Red\]Box[\T$6\]`; its exclusion test reads the bounds (`TypeSchemaAnalyzer.meetEmptyWithBounds`), but `Box[\Bottom\]` is an instance of that on...

## Row 871, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled overloading check reads no `where` constraint on a function's own static parameter as a bound: it accepts `pick[\U\](u: U): String where …
- Claim at the base: the compiled overloading check reads no `where` constraint on a function's own static parameter as a bound: it accepts `pick[\U\](u: U): String where { U extends Named }` beside `pick(z: ZZ32): String`, but refuses the pair with `U extends Named` in the header, 'Invalid overloading of pick'
- Reproducer: `ProjectFortress/compiler_tests/WhereBoundOverloadCompiled.test`
- Notes now: fixed `182160360`; full text: history, R-871
- The notes gained: fixed `182160360`; full text: history, R-871; they lost: siblings: R-787, R-537. By P-151 a `where` condition on a function's own static parameters bounds them, so each `where` pair gets its header twin's answer. `bin/fortress compile` accepts the `where` pick pair, whose run prints 'named cat', 'int', as walk's; the header pair: 'Invalid overloading of pick … [\U extends Named\]U->String'. The `h` pair, `A excludes { B }`, is refused with `where`, '...

## Row 894, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: CONTESTED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a generic top-level function inside the declared domain of a self-typed trait's functional method of its name loads, a static error that the compiled checker refuses, 'Overload violation: … is more specific than the declaration of the functional method PLUS'
- Claim at the base: the compiled checker refuses, 'Overload violation: the declaration of top-level function PLUS ... is more specific than the declaration of the functional method PLUS', a generic function inside a self-typed trait's functional method's declared domain whose return type holds, which walk loads
- Reproducer: `ProjectFortress/tests/GenericInsideTraitMethodRefusedWalk.fss`
- Notes now: fixed `e3c1f5413`; settled by the triage of 2026-12-08, item 356: `basic/components/source-code.tex`, "Import Statements", makes a top-level function more specific than a functional method a static error, also within one component; full text: history, R-894
- The notes gained: fixed `e3c1f5413`; settled by the triage of 2026-12-08, item 356: `basic/components/source-code.tex`, "Import Statements", makes a top-level function more specific than a functional method a static error, also within one component; full text: history, R-894; they lost: siblings: R-739, R-804. `PLUS[\T extends AddG[\T\]\](x: Sub[\T\], y: T): T` beside `AddG`'s `opr PLUS(self, other: T): T`, `Sub[\T\] extends AddG[\T\]`: the Return Type Rule holds at every instance; walk loads it and runs each object's own `PLUS`. The checker's `checkFancyRule` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:413-424` at c124c6b65) refuses e...

## Row 952, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk `tryatomic` inside an `atomic` block runs as plain code of the enclosing transaction, so that block's implicit threads lose updates through …
- Claim at the base: under walk `tryatomic` inside an `atomic` block runs as plain code of the enclosing transaction, so that block's implicit threads lose updates through it: 400 iterations of `tryatomic do c := c + 1 end` in a parallel `for` inside `atomic` leave 350 to 374 and throw no `TryAtomicFailure`
- Reproducer: `ProjectFortress/tests/TryAtomicInsideAtomicWalk.fss`
- Notes now: fixed `b8b4a41d3`; full text: history, R-952
- The notes gained: fixed `b8b4a41d3`; full text: history, R-952; they lost: `Evaluator.forTryAtomicExpr` evaluates the body directly when a transaction is open (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:205-214`), under the team's 'Why is this? It seems inconsistent ...' (`:210`); the threads share the enclosing transaction (`interpreter/evaluator/tasks/BaseTask.java:35`), and a cell that a transaction itself wrote is read and rewritten...

## Row 957, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a numeral at a place whose type names a type parameter of its generic declaration calls the coercion's method at each evaluation: …
- Claim at the base: on the compiled path a numeral at a place whose type names a type parameter of its generic declaration calls the coercion's method at each evaluation: in `object Box[\T\]`, `m(): Gen[\T\] = 3` gives two objects for two calls at one instance's type, where P-176 has one value for each instance
- Reproducer: `ProjectFortress/compiler_tests/NumeralGenericPlaceCompiled.test`
- Notes now: fixed `1232ddc85`; full text: history, R-957
- The notes gained: fixed `1232ddc85`; full text: history, R-957; they lost: siblings: R-971. A place whose type names no type variable, as `site(): Gen[\RR64\] = 3`, is one object (`compiler_tests/NumeralCoercionGenericTypeCompiled.test`). `numeralCoercionSiteDesc` (`compiler/codegen/CodeGen.java`) leaves a place whose type mentions a type variable to `emitNumeralCoercionCall` at each evaluation, since its value differs by instance and the component class holds one fie...

## Row 962, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a `nat` or `int` parameter of size 2^31 or more read as a value raises `java.lang.Error`, 'Not in range for ZZ32', which no …
- Claim at the base: on the compiled path a `nat` or `int` parameter of size 2^31 or more read as a value raises `java.lang.Error`, 'Not in range for ZZ32', which no `catch` sees: `sz64[\nat k\](b: Box[\k\]): ZZ64 = k` dies at `Box[\2147483648\](0)`, since a size read as a value is a `ZZ32` by the curator's decisions
- Reproducer: `ProjectFortress/compiler_tests/SizeAsValueOverflowCompiled.test`
- Notes now: fixed `1232ddc85`; walk's ZZ64 at such a size is R-387's; full text: history, R-962
- The notes gained: fixed `1232ddc85`; walk's ZZ64 at such a size is R-387's; full text: history, R-962; they lost: siblings: R-675, R-325. The class loader stamps a size read as a value as `FZZ32.makeSize` of its digits (`runtimeSystem/MethodInstantiater.java`, `natMethod`), which throws for more than 31 bits (`compiler/runtimeValues/FZZ32.java:26-30` at 8ec860f0b7). A numeral coercion's four numbers are not sizes at run time: its method takes them as `ZZ` values. By the decided rule, such a read is a `ZZ32...

## Row 985, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk an `atomic` block does not answer at its commit for what a nested `atomic` block read: where the nested block reads `x` and the outer block …
- Claim at the base: under walk an `atomic` block does not answer at its commit for what a nested `atomic` block read: where the nested block reads `x` and the outer block then assigns `x`, the commits of other blocks on `x` in between are lost
- Reproducer: `ProjectFortress/tests/AtomicNestedReadsKeptWalk.fss`
- Notes now: fixed `b8b4a41d3`; full text: history, R-985
- The notes gained: fixed `b8b4a41d3`; full text: history, R-985; they lost: By reading: a read records the reading transaction, the nested one (`ProjectFortress/src/com/sun/fortress/interpreter/env/ValueNode.java:66-68` at 13aeef114), and a writer aborts only active readers (`:98-99`), which a nested transaction that ended is not. 100 blocks `p = readX(); …; x := p + 1`, `readX()` an `atomic do x end`, beside 1,000 blocks `x := x + 1`: x = 109, 116 of 1,100 at four thr...

## Row 996, rewritten (claim, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: two compiles of one source by one build can write a class's methods, and a dispatch method's tests between arms whose types exclude each other, in different orders, since the code generator meets them in sets that the JVM's identity hashes order; no method that a call reaches changes
- Claim at the base: the code generator meets a name's candidates in an order that follows the JVM's identity hashes, so where a narrowing bridge has two candidates neither below the other, two compiles of one source bridge differently: `LeftRange2D`'s `atMost` calls the abstract method and dies, or `Range2D`'s body
- Reproducer: none
- Notes now: siblings: R-430, R-990. Two cold compiles of `LibraryBuiltin/CompilerBuiltin.fss` on d06e4710e5, one with `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`: 17 of its 241 classes differ, 16 in a dispatch method's order of tests between excluding arms (`GreaterThan` before or after `Unordered`; `FZZ32`, `FZZ64`, `FNN64`), 1 in the order of its methods. A narrowing bridge's tie takes its candidates by place since d06e4710e5 (`compiler_tests/BridgeTieByPlaceCompiled`).
- The notes gained: R-990. Two cold compiles of `LibraryBuiltin/CompilerBuiltin.fss` on d06e4710e5, one with `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`: 17 of its 241 classes differ, 16 in a dispatch method's order of tests between excluding arms (`GreaterThan` before or after `Unordered`; `FZZ32`, `FZZ64`, `FNN64`), 1 in the order of its methods. A narrowing bridge's tie takes its candidates by place since d06e4710e5 (`compiler_tests/BridgeTieByPlaceCompiled`).; they lost: R-990, R-1280. `narrowingBridges` keeps the first of two tied candidates it meets (`compiler/codegen/CodeGen.java:1574-1577`) in a `MultiMap` `HashSet` (`useful/MultiMap.java:142-145`) of `Tuple3`s that hash by identity, so the order of a name's candidates is the identity hashes'. Two compiles of the base c065187c33 drew both: abstract call, 'AbstractMethodError'; `Range2D`'s body (`reviews/bat...

## Row 1004, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-BOUNDED at the base, FIXED. Class: implementation gap (tests).
- Claim: the expected failure of `tests/XXXAtomicNestedReadsKeptWalk.fss` (R-985) depends on a race: in a run of `ant testSystem` the program can keep every …
- Claim at the base: the expected failure of `tests/XXXAtomicNestedReadsKeptWalk.fss` (R-985) depends on a race: in a run of `ant testSystem` the program can keep every update, print `PASS` and turn the suite red
- Reproducer: `ProjectFortress/tests/AtomicNestedReadsKeptWalk.fss`
- Notes now: fixed `b8b4a41d3`; its race was in the expected failure XXXAtomicNestedReadsKeptWalk, which the fix of R-985 promotes to a plain pass; full text: history, R-1004
- The notes gained: fixed `b8b4a41d3`; its race was in the expected failure XXXAtomicNestedReadsKeptWalk, which the fix of R-985 promotes to a plain pass; full text: history, R-1004; they lost: siblings: R-985. One run of `ant testSystem` at 285255aa77, four shards at four threads on four cores, load about 5: `interpret …/tests/XXXAtomicNestedReadsKeptWalk`, `PASS`, `Missing expected failure`, the suite's one failure of 832 (`Tests run: 207, Failures: 1`). Three runs of the test alone through `explorations/compile-ladder/rung-inference-walk/harness-one.sh` then gave `Saw expected fail...

## Row 1037, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses an object that reaches a generic trait's method along two paths, one of them through a trait that declares the method …
- Claim at the base: the compiled checker refuses an object that reaches a generic trait's method along two paths, one of them through a trait that declares the method again at the same parameter types, and accepts the same object where the traits have no static parameters; walk runs the lower trait's declaration
- Reproducer: `ProjectFortress/compiler_tests/TraitMethodDiamondRedeclaredGenericCompiled.test`
- Notes now: fixed `182160360`; full text: history, R-1037
- The notes gained: fixed `182160360`; full text: history, R-1037; they lost: siblings: R-990. Plain: `trait Top m(): String = "Top" end`, `trait Plain extends Top end`, `trait Again extends Top m(): String = "Again" end`, `object O extends { Plain, Again } end` compiles and prints `Again`, on c1ce2a35e1 and after rung M, in each order of the extends clause; the test asserts it. Generic: `P[\T extends P[\T\]\]` with `m(o: T)`, `A[\T\]` and `B[\T\]` below it, `B` declarin...

## Row 1130, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a compiled call between a generic and a plain declaration depends on the state of the caches: from caches that hold no analyzed entry of the api …
- Claim at the base: a compiled call between a generic and a plain declaration depends on the state of the caches: from caches that hold no analyzed entry of the api `Executable`, `f(a, b)` on two `ZZ32` runs `f[\T\](x: T)` over the plain `f(x: ZZ32, y: ZZ32)`
- Reproducer: `ProjectFortress/tests/OverloadSingleParamUnbounded.fss`
- Notes now: fixed `229ff3c18`; eight compiles on the base into caches with no analyzed Executable entry passed eight times; no commit traced (climb batch 39c rung D's REPORT.md, R-1130); full text: history, R-1130
- The notes gained: fixed `229ff3c18`; eight compiles on the base into caches with no analyzed Executable entry passed eight times; no commit traced (climb batch 39c rung D's REPORT.md, R-1130); full text: history, R-1130; they lost: siblings: R-996. On `4b0e3abd6a`, under the prelude, `tests/OverloadSingleParamUnbounded.fss` compiled into a copy of the caches the library order leaves fails its second assert, 'FAIL: 1 =/= 2; f(a, b) on two ZZ32 values runs the declaration of two parameters' (8 of 8 compiles); after any other program's compile, as `tests/fib.fss`'s, has written `analyzed_cache/Executable-<hash>.tfi`, its com...

## Row 1212, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: two generic declarations of one name whose type parameters share a name and have different bounds stop code generation on a duplicate jar entry for the arms' arrow class: `name[\T extends Shape\](x: T)` beside `name[\T extends Round\](x: T)`
- Reproducer: none
- Notes now: siblings: R-537. `bin/fortress compile GenBoundedFix.fss`, rc=1: 'java.util.zip.ZipException: duplicate entry: GenBoundedFix?$name????$\=?Arrow?T,...' (`reviews/overload-static-params-ways.md` §2.2, §2.3; probe `explorations/reviews/overload-static-params-ways/probes/GenBoundedFix.fss`, from 55ee35080, deleted by 84aef6a4f). With the second parameter renamed `U` the compile passes and the run dies (R-537). The checker accepts the set, also with the bounds as `where` conditions, `h[\U\](u: U): String where { U extends A }` beside the same with `B` (`compiler_tests/WhereBoundOverloadCompiled`, typechecked). PLAN phase 5 (`reviews/overloading-judgement.md` §3.7).
- The notes gained: `explorations/reviews/overload-static-params-ways/probes/GenBoundedFix.fss`, from 55ee35080, deleted by 84aef6a4f). With the second parameter renamed `U` the compile passes and the run dies (R-537). The checker accepts the set, also with the bounds as `where` conditions, `h[\U\](u: U): String where { U extends A }` beside the same with `B` (`compiler_tests/WhereBoundOverloadCompiled`, typechecked).; they lost: `explorations/reviews/overload-static-params-ways/probes/GenBoundedFix.fss` and `captures/GenBoundedFix.txt` beside it, from 55ee35080, deleted by 84aef6a4f). With the second parameter renamed `U` the compile passes and the run dies (R-537). The checker accepts the set.

## Row 1280, closed as FIXED

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: compiled against the one library, `LeftRange2D` defines `BoundedRange`'s abstract `every` and `atMost` only by bodies that return a `Range2D`, so …
- Claim at the base: compiled against the one library, `LeftRange2D` defines `BoundedRange`'s abstract `every` and `atMost` only by bodies that return a `Range2D`, so `every` dies ('AbstractMethodError') and `atMost` dies at `Range`'s and `BoundedRange`'s descriptors on a compile whose bridge is the abstract one
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunRangeAtMost.test`
- Notes now: fixed `1232ddc85`; also one_library_tests/OneLibraryRunRangeEvery.test, promoted from XXXOneLibraryRunRangeEvery; full text: history, R-1280
- The notes gained: fixed `1232ddc85`; also one_library_tests/OneLibraryRunRangeEvery.test, promoted from XXXOneLibraryRunRangeEvery; full text: history, R-1280; they lost: siblings: R-996. `LeftRange2D` (`Library/RangeInternals.fss:749-751`) inherits `abstract every(s: I): BoundedRange[\I\]` and `atMost(n: I): FullRange[\I\]` (`Library/FortressLibrary.fsi:2406-2407`), and `Range`'s `atMost(n: I): Range[\I\]` (`:2351`), beside `Range2D`'s `every` (`RangeInternals.fss:266`) and `atMost` (`:221`) returning `Range2D`; `RightRange2D` the same for `atMost`. No bridge r...

## Row 1314, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a generic declaration whose `where` clause bounds its static parameter is refused at load beside the same declaration without the clause, …
- Claim at the base: under walk, a generic declaration whose `where` clause bounds its static parameter is refused at load beside the same declaration without the clause, 'fails because their parameter lists have the same types': `f[\T\](x: T): ZZ32 where { T extends A }` beside `f[\U\](x: U): ZZ32`
- Reproducer: `ProjectFortress/tests/GenericWhereBesideUnboundedWalk.fss`
- Notes now: fixed `e3c1f5413`; full text: history, R-1314
- The notes gained: fixed `e3c1f5413`; full text: history, R-1314; they lost: siblings: R-1248, R-787, R-871. By P-151 the clause bounds `T`, so the first's declared domain is `A`, strictly inside the second's (P-45), and the pair is valid. The same with both parameters named `T`, and on the base, bec5d583c4. The reading on declared domains finds each declaration's instance holding the other's domain (`OverloadedFunction.genericPairValid`, `ProjectFortress/src/com/sun/fo...

## Row 1329, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled against the one library a generic varargs call whose numerals' narrowest default is `ZZ64` raises `CastError` when it runs: `vg("c", 1, …
- Claim at the base: compiled against the one library a generic varargs call whose numerals' narrowest default is `ZZ64` raises `CastError` when it runs: `vg("c", 1, 3000000000)` for `vg[\T\](c: String, xs: T...)`, which the checker types at `ZZ64`; at `RR64`, `vg("c", 1, 2.5)` converts both
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryVarargsNumeralsWide.test`
- Notes now: fixed `1232ddc85`; fixed by climb batch 39b's meeting rule (rung N); the test passes on the base 229ff3c188; full text: history, R-1329
- The notes gained: fixed `1232ddc85`; fixed by climb batch 39b's meeting rule (rung N); the test passes on the base 229ff3c188; full text: history, R-1329; they lost: siblings: 511, 978. `vgr(1, 3000000000)` for `vgr[\T\](xs: T...): T` is typed `ZZ64` (`chk/NpVarargsC.fss`). The non-varargs `pickb(3000000000, 1)` answers the `ZZ64` 1. Not traced; a likely cause is the `1` left at its `ZZ32` default in a `ZZ64` array, since a `ZZ32` is a subtype-free sibling. Walk converts the `1` to `ZZ64` (the audit's cells va.5 and va.6, run on rung W's code, `5e2db81f39`).

## Row 1358, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a dotted call that writes a generic method's static argument does not read the declarations' bounds: of `n[\T extends Object\](x: T)` in …
- Claim at the base: under walk, a dotted call that writes a generic method's static argument does not read the declarations' bounds: of `n[\T extends Object\](x: T)` in `trait A` and `n[\T extends String\](x: T)` in `trait B extends A`, `O.n[\String\]("s")` runs A's for `object O extends B`
- Reproducer: `ProjectFortress/tests/GenericMethodWrittenBoundsWalk.fss`
- Notes now: fixed `e3c1f5413`; full text: history, R-1358
- The notes gained: fixed `e3c1f5413`; full text: history, R-1358; they lost: siblings: R-1313, R-470, R-1271. Which runs changes with the calls before it and the order of the object's supertraits: in another program `O.n[\String\]("s")` and `O.n[\ZZ32\](4)` both ran B's, the second breaking B's bound; inferred, `O.n("s")` and `O.n(4)` run B's and A's. One declaration's bound is not read either: `Q.n[\ZZ32\](4)` runs `n[\T extends String\](x: T)`, which the compiled chec...

## Row 1359, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a call that only coercion makes applicable stops with 'Ambiguous coercion' where a generic declaration's instance has the parameter types …
- Claim at the base: under walk, a call that only coercion makes applicable stops with 'Ambiguous coercion' where a generic declaration's instance has the parameter types of a declaration declared strictly inside it, as `0 MAX m` beside a program's own `MAX[\nat r, nat c\](x: RR64, a: Matrix[\RR64,r,c\])`
- Reproducer: `ProjectFortress/tests/CoercedTieGenericInstanceWalk.fss`
- Notes now: fixed `e3c1f5413`; full text: history, R-1359
- The notes gained: fixed `e3c1f5413`; full text: history, R-1359; they lost: `bestMatchWithCoercion` and `mostSpecificThroughOthers` (`interpreter/evaluator/values/OverloadedFunction.java:2747-2832` at ed7fe1a9a3) compare the instances' domains; `bestMatchInternal` compares declared domains (`moreSpecificDeclaration`, :3089). Tied calls convert alike, and `CoercedCall` dispatches the converted arguments again (`Coercions.java:469-470`). A `ZZ32` value too; on the base t...

## Row 1367, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a call dispatched over a plain declaration and one generic in a `bool` or `opr` static parameter runs the plain one where the generic one is more specific: `pickO(o)` for an `OpBox[\+\]` runs `pickO(x: Shape)`, not `pickO[\opr ODOT\](x: OpBox[\ODOT\])`
- Reproducer: ProjectFortress/tests/XXXGenericArmBoolOprWalk.fss
- Notes now: siblings: R-761, R-1157. Walk's inference does not unify a `bool` or `opr` static argument, so the generic arm is no candidate: `onlyB(BoolBox[\true\]())` for `onlyB[\bool b\](x: BoolBox[\b\])` alone stops, 'Cannot unify BoolBox[\true\] … with BoolBox[\b\]'. `FTraitOrObject.unifyNonVarGeneric` (`interpreter/evaluator/types/FTraitOrObject.java:303-310` at 229ff3c188) unifies a type and a `nat` argument only; `FTypeOpr.unifyStaticArg` (`types/FTypeOpr.java:61-66`) is unimplemented. The checker refuses the bool form (R-307), crashes on the opr one (R-1366).
- The notes gained: Walk's inference does not unify a `bool` or `opr` static argument, so the generic arm is no candidate: `onlyB(BoolBox[\true\]())` for `onlyB[\bool b\](x: BoolBox[\b\])` alone stops, 'Cannot unify BoolBox[\true\] … with BoolBox[\b\]'. `FTraitOrObject.unifyNonVarGeneric` (`interpreter/evaluator/types/FTraitOrObject.java:303-310` at 229ff3c188) unifies a type and a `nat` argument only; `FTypeOpr.unifyStaticArg` (`types/FTypeOpr.java:61-66`) is unimplemented. The checker refuses the bool form (R-307), crashes on the opr one (R-1366).; they lost: The same at `pickB[\bool b\](x: BoolBox[\b\])`: 'FAIL: a ZZ32: 1 =/= a ZZ32: 2', at `2ac58ab65c`. A type parameter in the same shape runs the generic arm on both paths (rung S's probe `TypeArmTag`, PASS on each). The compiled checker refuses the bool form (R-307) and crashes on the opr one (R-1366). Walk's choice (`values/OverloadedFunction.java`) is not traced.

## Row 1380, noted

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses the order on pairs whose elements at one position are numerals of two defaults: `(1,2) < (1,2.5)`, 'Could not check call to operator <', the pair order `[\A, B\]((A, B), (A, B))` not applicable to the pairs of numeral types; walk gives `true`
- Reproducer: `ProjectFortress/tests/TupleOrderMixedWalk.fss`
- Notes now: siblings: 1211, 1373. Step 7 of climb batch 39b's gate, both libraries, at `:6` and `:7`. A type parameter that numerals alone fix takes the narrowest default that holds them all, `RR64` from 2 and 2.5; here they stand as elements of a pair at a tuple parameter, which the checker's meeting rule does not reach (not traced). Walk gives `true` (`Library/FortressLibrary.fsi:2815`). Workaround: write `2.0`. Likely the same cause: under the one library, `r.left.get = (0,0)` for `r = ((0,0)#).atMost(2,1)` is refused, 'NaturalNumeral cannot be written in a program except as a parameter's type.' (`one_library_tests/XXXPairOfNumeralsEqualsPair`).
- The notes gained: at `:6` and `:7`. A type parameter that numerals alone fix takes the narrowest default that holds them all, `RR64` from 2 and 2.5; here they stand as elements of a pair at a tuple parameter, which the checker's meeting rule does not reach (not traced). Walk gives `true` (`Library/FortressLibrary.fsi:2815`). Workaround: write `2.0`. Likely the same cause: under the one library, `r.left.get = (0,0)` for `r = ((0,0)#).atMost(2,1)` is refused, 'NaturalNumeral cannot be written in a program except as a parameter's type.' (`one_library_tests/XXXPairOfNumeralsEqualsPair`).; they lost: 2 errors, at `:6` and `:7`. A type parameter that numerals alone fix takes the narrowest default that holds them all, so `B` is `RR64` from 2 and 2.5, as the checker's meeting rule gives a type parameter's numerals; here they stand as elements of a pair at a tuple parameter, which the rule does not reach (not traced). The answer is `true`, which walk gives since R-1211's fix (`Library/FortressL...

## Row 1382, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a type that provides two dotted declarations of one name at one parameter type, neither return type below the other and none at their meet, where one takes the tuple as one parameter: `Wide[\I\]`'s `m(x: I)` at `(ZZ32, ZZ32)` beside `m(a: ZZ32, b: ZZ32)`
- Reproducer: none
- Notes: siblings: R-1073, R-1280. `object Both1() extends { Wide[\(ZZ32, ZZ32)\], Pairs }` compiles and runs (`compiler_tests/BridgeTieByPlaceCompiled`); with both declarations at one parameter `x: ZZ32` the checker refuses the object, 'Invalid overloading of m in object Both' (a probe on this rung's tree, whose checker is the base's). So it accepted `BoundedRange2D` beside `BoundedRange`'s and `Range2D`'s `atMost` until climb batch 39c gave it its own. Not traced. Walk runs the program too and prints PASS, the first trait's `m` (R-735). Its fix makes `BridgeTieByPlaceCompiled`'s program a refusal, a test then of the refusal.

## Row 1383, opened

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: against the one library, `SimpleMappedIndexed` (`Library/FortressLibrary.fss:4069`) has two getters `reverse`, `MappedGenerator`'s at `SimpleMappedGenerator[\E,F\]` (`:4053`) and `Indexed`'s at `Indexed[\F,I\]` (`:2235`), traits and return types neither below the other, none at their meet
- Reproducer: none
- Notes: siblings: R-1280, R-1073. Printed by rung D's probe of ties, with `typevars=true`, so `narrowingBridges` writes it no bridge, before or after the place order. No declaration fits the meet as the library stands, since `SimpleMappedGenerator` is an object type. The compiled checker accepts it, as two getters from sibling traits (R-1073's cause). `a.map[\ZZ32\](fn (x: ZZ32): ZZ32 => x + 1).reverse` for an `Array[\ZZ32, ZZ32\]` is an `Indexed` on both paths, through `Indexed` and `Generator`; no program of the compiled list calls `reverse`.

## Row 1384, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a numeral that is the body of a function expression whose return type is declared is not converted to that type: `fn (u: ZZ32): RR64 => 8` answers the `ZZ32` 8, where a function's declared return type converts its numeral and the compiled path answers the `RR64`
- Reproducer: `ProjectFortress/tests/XXXNumeralAtFnExprReturnWalk.fss`
- Notes: siblings: R-387, R-587. `fn (u: ZZ32): ZZ64 => 9` answers a `ZZ32` too, and `fn (u: ZZ32): Gen[\T\] => 8`, at a program type's numeral coercion, an 8 with no field `v`, 'Cannot find definition for method v given receiver 8: ZZ32', where a local function `loc(u: ZZ32): RR64 = 10` answers an `RR64`. Observed on the base 229ff3c188 through `old-fortress.sh` and on rung D's tree; compiled, each answers its declared type. Workaround: write the value at the declared type, as `8.0`.

## Row 1385, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a top-level function more specific than a functional method of its name loads where the pair check orders the two, a static error: `hop(x: Pl): ZZ32`, or `hop[\T extends SubPlain\](x: T): ZZ32` with `trait SubPlain extends Plain`, beside `hop(self): ZZ32` of `trait Plain`
- Reproducer: `ProjectFortress/tests/XXXPlainInsideTraitMethodRefusedWalk.fss`
- Notes: siblings: R-894. The pair check (`interpreter/evaluator/values/OverloadedFunction.java`) orders the pair, the function better at the self parameter, and does not read the rule of `basic/components/source-code.tex`, "Import Statements", which `traitMethodPairValid` reads for a generic function beside a generic trait's method. The generic form: `tests/XXXGenericInsidePlainTraitMethodRefusedWalk.fss`. Both on the base too. Compiled under the one library, the checker refuses each, 'Overload violation: … is more specific than the declaration of the functional method hop'. Workaround: declare the body as the object's own method.

## Row 1386, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a top-level call that writes the static argument of two generic functions differing in their bounds is refused at the call, 'fails because their parameter lists have the same types': `g[\String\]("s")` beside `g[\T extends Object\](x: T)` and `g[\T extends String\](x: T)`
- Reproducer: `ProjectFortress/tests/XXXGenericWrittenBoundsTopLevelWalk.fss`
- Notes: siblings: R-470. The instance factory (`interpreter/evaluator/values/OverloadedFunction.java`, `Factory.make`) instantiates each generic declaration whose static parameters take the written arguments in number and kind, reads no bound, and the overloaded function of the instances, equal in domain, fails walk's load check. A dotted call reads the bounds (`DottedMethodApplication.boundsHold`, at d0991fccc6). Compiled under the one library, the code generator fails, 'duplicate entry' (R-537). Workaround: leave the static argument to inference.

## Row 1387, opened

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a rank-3 array literal puts its horizontal elements on index 1, not its last: `[1 2; 3 4;; 5 6; 7 8]` holds 5 at (0,0,1) and 3 at (1,0,0), where the last index horizontal gives 2 and 5
- Reproducer: `ProjectFortress/tests/XXXRankThreeLiteralOrderWalk.fss`
- Notes: `LHSEvaluator.libraryArrayAt` (`interpreter/evaluator/LHSEvaluator.java:163-174` at 229ff3c188) swaps only the first two extents, and `IndexedArrayWrapper.put` and `get` (`interpreter/glue/IndexedArrayWrapper.java:49-87`) the first two indices. The team's library prints an `Array3` with index 1 horizontal (`Library/FortressLibrary.fss:3368-3392`), and the team's tests `array3test`, `arrayTest2` and `BadBounds` declare rank-3 literals at that layout, so the fix reaches them (read, not run). Compiled, 'Can't compile ArrayElements'.

## Row 1388, opened

- Section: 10. Strings, maps and printing. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: on the compiled path under the one library, the ilk of a string literal is `FlatString` and of a `QQ` value `Ratio`, the names of the objects that hold them, where the ilk is the trait's name, `String` and `QQ`, as walk now prints
- Reproducer: `ProjectFortress/one_library_tests/XXXObjectIlkAtTraitOneLibrary.fss`
- Notes: The curator's decision: the ilk is the trait's name on both paths, and no object that holds a value of a trait of the language is a type a program prints. `stringOps.typeName` (`ProjectFortress/src/com/sun/fortress/nativeHelpers/stringOps.java:97-107` at 229ff3c188) names the value's class, the one library's `FlatString` or `Ratio`; the compiler's prelude not run. Run: 'FAIL: J10/0:FlatString =/= J6/0:String'. `Cell(q)`'s ilk is `Cell[\QQ\]` on both paths. Walk prints `String` and `QQ` (6ee9b8b1ad, d93f1b21bf).

## Row 1389, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator names a generic dotted method's closure table by its erased header, so an object's two generic methods that differ only in `where` bounds, as `h[\U\](u: U) where { U extends A }` beside `h[\V\](v: V) where { V extends B }`, write one field twice, 'ClassFormatError'
- Reproducer: `ProjectFortress/compiler_tests/XXXWhereBoundMethodOverloadCompiled.test`
- Notes: siblings: R-1212, R-537. The field is `\=h??Arrow?fortress\|CompilerBuiltin\%Object,fortress\|CompilerBuiltin\%String??table` for both (`Naming.cacheTableName`, `compiler/codegen/CodeGen.java:3478` at 19f229e8b6, read in the code). With the bounds in the headers, `h[\U extends A\]` beside `h[\V extends B\]`, the object loads and each call runs its own method. The checker accepts the pair, a `where` condition on a method's own static parameter bounding it. Walk runs the first method for both calls, 'A' (R-1313).

## Row 1390, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker passes over a declaration whose size the call cannot fix, which the argument fits without a conversion or a numeral's default fits, to one only a coercion makes applicable: beside `ee[\nat n\](x: ZZ32): ZZ32 = n` and `ee(x: ZZ64): ZZ32 = 2`, `ee(5)` and `ee(z)`, `z: ZZ32`, run 2
- Reproducer: none
- Notes: siblings: R-446, R-400. By the curator's decisions a conversion never changes which declaration runs where one already fits, a numeral goes to the one its default fits where two are not ordered, and a call that cannot fix a size of the declaration it would choose is refused. The attempt without coercion holds only the sized declaration's unfixed-size error, so the attempt with coercion is kept (`keptAttempt`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1125` at fd5548e2d1), and `resolved`'s unfixed check (`:1201`) reads it alone. The same beside `ee(x: RR64)`. Walk runs the sized arm: 'undefined variable [n]'.

## Row 1391, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker orders a self-typed trait's dotted method by its self type, not its plain receiver: it accepts `object O extends { Again[\O\], Other }` with `m(o: T)` in self-typed `Again[\T\]` and `m(o: O)` in plain `Other`, neither below the other; compiled runs `Other`'s, walk `Again`'s
- Reproducer: none
- Notes: siblings: R-1037, R-735, R-1073. By the curator's decision only the exclusion test reads a self-typed trait's self as the trait met with its parameter; specificity keeps the plain signature. `toMethodArrows` gives a dotted arrow its self type as receiver (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:209-219` at fd5548e2d1), so `Again[\O\] & O`, below `Other`, wins; read plain, the two are unordered and meet at `O`, which declares no `m`, as plain siblings are refused, 'Invalid overloading of m in object'. Compiled at fd5548e2d1 and 2f1b01c2d1: 'Other'; walk: 'Again'.

## Row 1392, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk loads two generic declarations that overlap where one parameter is F-bounded and the other bounded by an object that extends that trait: `g[\T extends Cmp[\T\]\](x: T, y: String)` beside `g[\U extends K\](x: U, y: Any)`, `object K extends Cmp[\K\]`; the checker refuses it
- Reproducer: none
- Notes: siblings: R-713, R-786. `(K, "s")` lies in both declared domains, neither domain lies inside the other and no declaration is at their meet, so the pair breaks the Meet Rule; walk and the compiled checker are to accept the same pairs. Walk runs `g(K, "s")` as 'cmp' and `g(K, 3)` as 'k', on fd5548e2d1 and 2f1b01c2d1, also with `Box[\T\]` and `Box[\U\]` as the parameter types; the checker: 'Invalid overloading of g'. With a trait `A` for `Cmp[\T\]`, `object K extends A`, walk refuses at load. The same on e3c1f54137, with climb batch 39c rung V's walk; its gated expected failure is owed.

## Row 1393, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a call of a generic functional method among overloads runs a declaration whose own `where` condition the argument breaks: `hf(Hh, Ob)` gives "A" for `hf[\U\](self, u: U): String where { U extends A }` beside `hf[\V\](self, v: V): String where { V extends B }` in trait `H`, `Ob` a `B`
- Reproducer: none
- Notes: siblings: R-1313, R-777. A `where` condition on a method's own static parameters is checked at the call, by the curator's decision. With the bounds in the headers walk prints 'A', 'B'; with the clauses, 'A', 'A', on fd5548e2d1 and 2f1b01c2d1, `A excludes { B }`, `object Hh extends H`. The compiled checker accepts the pair; the code generator then stops as for its header twin, R-724's 'ClassCastException: FunctionalMethod cannot be cast to Method'. The same on e3c1f54137, with climb batch 39c rung V's walk; its gated expected failure is owed. Workaround: bound the parameters in the headers.

## Row 1394, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk loads an object that declares again without its `where` clause a generic method whose `where` condition in a trait bounds the method's own static parameter: `m[\U\](u: U): String where { U extends A }` in `T`, `m[\U\](u: U): String` in `object O extends T`; it refuses the header-bound form
- Reproducer: none
- Notes: siblings: R-1314. A `where` condition on a method's own static parameters bounds them, by the curator's decision, so `O`'s declaration does not replace `T`'s, whose parameter type differs; `O` provides both, which meet at `(O, A)` with no declaration there. With `U extends A` in the header walk refuses at load, 'Overloading of m[\U extends A\]', and the compiled checker refuses both forms, 'Invalid overloading of m in object O' (fd5548e2d1; the checker accepted the `where` form at 2f1b01c2d1). Walk runs `O.m(Oa)` as 'O', also on e3c1f54137, with climb batch 39c rung V's walk.

## Row 1395, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: both paths refuse an object whose generic method bounds its static parameter by a `where` condition, where the abstract method it implements has the bound in its header: `m[\U\](u: U): String where { U extends A } = "O"` in `object O extends T`, abstract `m[\U extends A\](u: U): String` in `T`
- Reproducer: none
- Notes: siblings: R-871. A `where` condition on a method's own static parameters bounds them, by the curator's decision, so `O`'s method implements `T`'s. The overloading check reads it so (`OverloadingChecker.boundedStaticParameters`), the abstract-method check does not: 'The inherited abstract method m[\U extends A\](u:U):String from the trait T has no concrete implementation in the object O' (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/AbstractMethodChecker.scala:116` at fd5548e2d1). Walk refuses at load: 'Object O does not define an abstract method declared in type T' (`interpreter/evaluator/values/Constructor.java:434`).

## Row 1396, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker refuses `truncate(-2.5)`, 'Ambiguous call to function truncate', between `RR64`'s `truncate` and `QQ`'s, where the declaration that the numeral's default `RR64` fits is to run; walk answers -2
- Reproducer: `ProjectFortress/tests/ExportAlignedMembersWalk.fss`
- Notes: siblings: 579, 1375. Step 7 of climb batch 39c's gate, one library, at `:49`: 'Ambiguous call to function truncate: of the declarations applicable to an argument of type RadixPointNumeral[\2,1,10,25\], none is more specific than every other: RR64->ZZ64; QQ->ZZ.'; `truncate(lit)` for `lit = 2.5` at `:48` checks. By the curator's decision, of two declarations that a numeral reaches and that are not ordered, the one that its default fits runs. Not traced; whether `truncate(2.5)` is refused too is not run. Workaround: bind the numeral first, `x = -2.5`.

## Row 1397, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: library bug (tests).
- Claim: `tests/ExportAlignedMembersWalk.fss:121` is ill-typed under the static rules, which walk does not check: `zz.generator` for `zz = "abc".zip[\Char\]("wxyz")` reads a getter that `zip`'s declared return type, `ZeroIndexed[\(Char, Char)\]`, does not provide, so the compiled checker refuses it
- Reproducer: `ProjectFortress/tests/ExportAlignedMembersWalk.fss`
- Notes: siblings: 1377. Step 7 of climb batch 39c's gate, one library: 'ZeroIndexed[\(Char, Char)\] has no getter called generator' at `:121`. `zip` is declared `zip[\F\](g: ZeroIndexed[\F\]): ZeroIndexed[\(E,F)\]` (`Library/FortressLibrary.fsi:1484`) and `generator` is `DelegatedIndexed`'s getter (`:1515`), which walk reaches on the run-time object, as the assertion's message says. Fix: generate the zip's pairs through its declared type, keeping the order checked.

## Row 1398, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: library bug (tests).
- Claim: `tests/StringPieces.fss` is ill-typed under the static rules at seven calls, which walk does not check: `first`, `second` (`:45-46`) and `javaSubstr` (`:106`) read on a `String`, `flatConcat` of two `String`s (`:116-117`), and `shouldRaise` given a function that answers a value (`:104`, `:147`)
- Reproducer: `ProjectFortress/tests/StringPieces.fss`
- Notes: siblings: 1377, 1274. Step 7 of climb batch 39c's gate, one library, seven errors: 'String has no getter called first' (`:45`), 'No such method String.javaSubstr.' (`:106`), 'Could not check call to function flatConcat', '(FlatString.FlatString, FlatString.FlatString)->String is not applicable to an argument of type (String, String).' (`:116`), and for `shouldRaise` '... is not applicable to an argument of type ()->String.' (`:104`). Its header says that it calls these declarations under walk, which dispatches on the run-time `CatString` and `FlatString`; climb batch 37's step 7 met the same seven. Fix: narrow by a `typecase`, keeping each value checked.
