<!-- The skeptic's record of rung P, climb batch 44b: about 45 programs against the compiled call of a tuple or () at Any; the worker's change holds, three faults of the same kind that it left are mended (an operator at (), an argument whose type is a union or an intersection at a tuple's elements, a null for () in the wrapper of a function over Any), three defects of the base are recorded. Approved. -->

# Rung P: what was attacked, what was mended

Judged: b6325f1b8a, on the base 04d3f8648b. The verdict is **approved**. The worker's change is right in every case that it names; the three repairs below complete it.

## What was run

Each program under walk and compiled, on the rung's build; those that found something also on the old code (`old-fortress.sh`). "One" is `FORTRESS_LIBRARY=one`; the rest ran against the prelude. Where nothing is said, the two paths gave the same lines.

| construct | what it tried |
|---|---|
| dotted methods | a trait's and an object's name declared at `(x: Any)` beside `(a: ZZ32, b: ZZ32)`, beside `()` and beside `(a: String, b: ZZ32)`; each at a variable, a written pair, a pair of other types, a triple and `()`; 15 cases |
| functions declared several times | `f(x: Any)` beside `f(x: ZZ32)`, beside one parameter of a pair and one of a triple, beside no parameter; 17 cases. A pair held at `Any` runs the less specific declaration where walk does not: R-1310, as the report says |
| generics | `(x, x)`, `(x, 1)`, `(y, x)` at `Any` in generic functions and in a generic object's methods, a field of type `(T, T)`, a trait at `[\Any\]`, instances at a pair; 14 cases |
| generic dotted methods | one parameter `Any`, `(u: U, y: Any)`, `(u: U)` at `[\Any\]` and at a pair, on the object and through the trait; function values in a field, in a `var`, curried, applied where they are written; 20 cases |
| elements | `()`, a function, a function expression, `self` in a trait's body and in an object's, nested pairs, an `if` and a `do` as elements of a tuple at `Any`; 11 cases |
| tasks | arguments that fork, a parallel `for` over 40, at one and at four threads; pairs out of `atomic`, `label`, a call in an `atomic` block |
| components | an api's functions, operators, object with a value parameter `Any`, trait with a body, all over `Any` or `()`; 17 cases |
| one library | pairs out of a comprehension, arrays of pairs and of `Any`, `Just`, `addRight`, `assert`, `identity`, `ignore`; a parameter of type `Index`. A written tuple at `Index` is refused by the checker: R-805. `println(b[2])` for a `()` held at `Any` prints `()`, and an empty line under walk: R-1310 |
| spread, keyword | `show((1, xs...))` and `show(1, y = 3)` drop the part on both paths, on the old code too: R-1085. No loud failure became a quiet value |

Not one of these found a fault in what the worker's change claims.

## Findings, each mended

**1. An operator over `()` kept the fault that the rung mended at a function** (`CodeGen.forOpExpr`, `CodeGen.java:7070-7084` at b6325f1b8a). `"" || (VOIDLY u)` for `opr VOIDLY(x: ()): String` and `u: () = ()`:

    ClassCastException: class ...FVoid cannot be cast to class fortress.CompilerBuiltin$String

The operand was treated as no operand only where it was a written `()`. One operand at an operator whose domain is `()` or a tuple type now goes through `evalArg`, whatever its form; two conditions became one. Commit 500c338bdd; `compiler_tests/VoidArgumentAtAnyCompiled`, 'a variable at an operator's parameter of type ()'.

**2. Where the parameters take a tuple's elements, the argument's own type still decided** (`CodeGen.evalArg`, `CodeGen.java:9443-9444` at b6325f1b8a). `two(if k > 1 then (Round, k) else (Square, k) end)` for `two(s: Shape, n: ZZ32)`: the `if` has the union of two tuple types (`expressions/if.tex`, "If Expressions"), which is no tuple type, so the pair went as one value to a callee of two JVM parameters. The same at one pair, at a function value, at a dotted method, and for a `typecase` clause's name in a generic function, whose type is an intersection:

    TupleBranchesArgumentCompiled.fss:28:3-31:4: Error trying to close method scope.

Such a value is now cast to the parameters' tuple type, as `pushTupleBoxed` casts it for a method that takes the tuple whole, and its elements are passed. Commit dff1f441af; new test `compiler_tests/TupleBranchesArgumentCompiled`. The repair also makes `compiler_tests/XXXTupleClauseSpreadRungG` run, the reproducer of R-340, so it is promoted, with the two files of rung A's branch, which promotes it by another change.

**3. A function over `Any` at the type of a function without parameters got a Java null** (`InstantiatingClassloader.java:1220` at b6325f1b8a). `thunk(show)` for `thunk(f: () -> String): String = f()`: an arrow type is contravariant in its parameter type (`types-vals-vars.tex`, "Arrow Types"), so `show` gets the void value. Compiled, with no error:

    FAIL:  other =/= the void value; a function over Any at the type of a function without parameters

The team's call that makes the void value stood there, commented out, beside the null. Commit 94d46f2dce; `compiler_tests/VoidArgumentAtAnyCompiled`.

Each case was seen to fail on the worker's code through `junit.sh`: 'Tests run: 4,  Failures: 3' for the first two, and 'Tests run: 2,  Failures: 1' for the third, with the operator's line left out for that run.

**4. The record.** The report cited `types-vals-vars.tex:547-549`, which is :548-550, and named `evalArg` as the only place; both corrected, and the text for FACTS with them.

After the last edit of code, one build and both libraries:

- 107 files of `compiler_tests/`, the worker's 47, those on arrows, closures, operators and local functions, and the new ones: 'Tests run: 160,  Failures: 1', the one being `XXXTupleClauseSpreadRungG`, which passed as a program. Promoted, it and the others of this change ran again: 'OK (8 tests)'.
- The worker's 28 files of `one_library_tests/`: 'OK (71 tests)'.
- The libraries' class files, against the worker's build: 0 of 5 jars of the prelude and 0 of 14 of the one library differ (`jarcmp.py`). So the point to report, a tuple newly made in a loop of the library, is still not reached.
- The three plain tests under walk: `PASS`.

## Defects of the base, recorded

Each is on 04d3f8648b too, under both libraries, and walk runs each. Each has a gated expected failure and a row in `record.md`.

- NEW-P-5: a function over `Any` dies where it is passed at the type of a function of two parameters or of a pair, `ClassCastException`. Its repair needs a new kind of wrapper in the class loader, one that makes the pair, so it is not made here.
- NEW-P-6: an object whose one value parameter has the type `()` dies when it is constructed, `VerifyError`. The pair's twin is R-1055.
- NEW-P-7: a generic dotted method whose one parameter has the type `()` dies at the call, `ClassCastException`.

Met and already recorded: numerals in the branches of such an `if`, as `(Round, 1)` beside `(Square, 2)`, still stop the compile. The checker converts the union as one value, and the desugarer's `typecase` for it cannot be compiled: rung A's NEW-A-2 (`CoercionDesugarer.desugarUnionCoercion`). Its expected failures and those of its other rows fail in the same way on this tree.

## The other questions

- **Did the tests come first?** Yes. The worker's transcript has the lines `Expected failure:` and the failing runs at 05:45:03 to 05:45:42, the edit of `CodeGen.java` at 05:55:06, and the passing runs from 06:14:52 on. The case of an object's value parameter came after the change with no failing run of its own; on the old code it answers 'a ZZ32' for the pair.
- **Do the tests say what the specification says?** Yes: a tuple type and `()` lie below `Any`, and a declaration of two parameters takes the pair's elements.
- **Is it where it belongs, and the smallest change?** Yes. `evalArg` is the one place, and the change removed a branch that did nothing.
- **Does it slow anything?** No class of either library changes. The wrapper of a `() -> T` function makes one call that returns a constant, in place of a null.
- **The checker** is not touched, so no count was run.

## For the gather

- **With rung A:** git stops at a rename of `compiler_tests/XXXTupleClauseSpreadRungG.test`. It takes A's new file `XXXTypecaseClauseCoercedCompiled.test` for the old one renamed. Keep A's file; `TupleClauseSpreadRungG.fss` and `.test` are the same on both branches.
- **With rung B:** the two add neighbouring lines to `explorations/compile-ladder/gate/suite-compiled.tsv`; keep both.
- **With rung G:** no conflict. In `evalArg`, G's cast of each element stands behind this rung's cast of the whole, and both are needed.

## Contested

None.
