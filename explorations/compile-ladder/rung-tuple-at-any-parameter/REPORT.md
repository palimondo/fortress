<!-- Rung P of climb batch 44b: on the compiled path an argument is put on the stack as the parameter's type takes it, so a tuple or () at a parameter of type Any reaches the callee as one value; the place is CodeGen.evalArg, which a call and an operator of one operand ask. Closes R-1166, R-1080, R-1679, R-917, R-1459 and R-340. The skeptic's three repairs are in SKEPTIC.md. -->

# A tuple or the void value at a parameter of type Any, compiled

Base `04d3f8648b`. "The one library" is `FORTRESS_LIBRARY=one`. Every program named here gives the same answer under walk, unless the text says otherwise.

## What was wrong

A compiled call made the form of its argument from the argument's own type, and the callee's descriptor from the parameter's type (`NamingCzar.jvmSignatureFor`). The two agree where both are tuple types. Where the parameter has the type `Any`, they did not (`CodeGen.evalArg`, `CodeGen.java:9402-9482` on the base):

- **A tuple-typed argument** that is no tuple expression was spread into its elements. The callee, of one JVM parameter, took the last, and the others stayed on the stack. So `println(p)` for `p = (1, 2)` printed 2. In a `try` with a `catch` the class failed the JVM's verification, and at a dotted method or a function value the call was made on the pair's first element, an `IncompatibleClassChangeError` or a `VerifyError`.
- **A tuple expression** put nothing on the stack, with the comment "Passed to Any, probably.", and **a written `()`** neither. The compile stopped, 'Error trying to close method scope', or, in the body of a generic function, the class failed the verification, 'Operand stack underflow' (R-1459).
- **At a parameter of type `()`,** which takes no JVM parameter, the value of a variable or a call of type `()` stayed on the stack: `println("b " v(u))` printed `()v`. No row held this one. An operator over `()` did the same.
- **An argument whose type is no one tuple type,** as an `if` whose branches are pairs of different types, or a `typecase` clause's name in a generic function, went as one value to a callee of several JVM parameters, and the compile stopped (R-340).
- **A function over `Any` held at the type `() -> T`** was called with a Java null in the place of `()`, and answered for some other value.

## What changed, and where

`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `evalArg` (:9399). The parameter's type decides, by the question that the callee's binding (`addParams`) and its descriptor ask, `NamingCzar.spreadsTuple` at the role `PARAMETERS`:

- at `()`: a written `()` puts nothing on the stack, and any other argument is evaluated and dropped;
- at a tuple type: the elements, as before; a value whose own type is no one tuple type is cast to the parameter's first;
- at any other type, `Any` or the one library's `Index`: one value. A tuple expression makes its tuple by `forTupleExpr`, and a written `()` pushes the void value.

The dotted call, the call of a function value and the call of a function all put their argument on the stack here, so one place mends them. An operator of one operand asks it too, whatever the operand's type (`forOpExpr`, :7051). In `InstantiatingClassloader.instantiateWrappedArrow` (`runtimeSystem/`, :1118), the wrapper of a function at the type `() -> T` passes the void value. `callTakesTupleBoxed` stays as it was: it answers for a parameter that is a type parameter, whose type at the call is the tuple type itself.

The way followed is the team's and F-561's: one role gives a position its form, and both sides of a call ask it.

## What governs it

`Specification/basic/types-vals-vars.tex:327`: "Every tuple type is a subtype of `Any`." The same file, :548-550: "The type `()` is the type of the value `()`. Its only supertype (other than itself) is `Any`, and it excludes every other type." So a tuple and `()` are values that a parameter of type `Any` takes. That the callee gets the value and not its pieces is P-209 beside them.

## The tests

The four expected failures are plain tests now, and each holds the new cases of its kind. A deleted file's assertion is in the test beside it:

| deleted | holds its assertion now |
|---|---|
| `compiler_tests/XXXPairCallAtAnyCompiled.*` | `compiler_tests/PairCallAtAnyCompiled.*`, with `PairCallAtAnyCompiledLink.test` |
| `compiler_tests/XXXTupleArgumentAtAnyCompiled.*` | `compiler_tests/TupleArgumentAtAnyCompiled.*` |
| `compiler_tests/XXXVoidArgumentAtAnyCompiled.*` | `compiler_tests/VoidArgumentAtAnyCompiled.*` |
| `one_library_tests/XXXOneLibraryTryIgnorePair.*` | `one_library_tests/OneLibraryTryIgnorePair.*`, with `OneLibraryTryIgnorePairLink.test` |
| `compiler_tests/XXXTupleClauseSpreadRungG.*` | `compiler_tests/TupleClauseSpreadRungG.*`, the same two files as on rung A's branch |

- The first three each hold a function, a function value `h: Any -> String = show`, a dotted method of a trait and of an object, and a function that is declared twice.
- `TupleArgumentAtAnyCompiled` also holds a receiver of a type variable whose bound declares the method. The gather's paragraph names that program as still to be written, for P and G together.
- `VoidArgumentAtAnyCompiled` also holds `cast[\T\](())` in a generic function (R-1459) and a variable at a parameter of type `()`, a function's and an operator's, and a function over `Any` at the type `() -> String`.
- New: `compiler_tests/TupleBranchesArgumentCompiled`, an `if` whose branches are pairs of different types as the argument at two parameters, at one pair, at an operator, a function value and a dotted method, and a `typecase` clause's name in a generic function.
- `AnyNativesIntrinsicCompiled` has a new line for R-917: a pair at a native binding over `Any`, the call an operand of `||`.
- New: `one_library_tests/OneLibraryPrintPairArgument`, `println` of a pair out of a list, in a variable and written. Its check takes `(3,4)` and `(3, 4)`, since R-369 is about the space.

### The failing runs, on the code before the change

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests \
        PairCallAtAnyCompiledLink.test PairCallAtAnyCompiled.test TupleArgumentAtAnyCompiled.test VoidArgumentAtAnyCompiled.test

> Expected failure: PairCallAtAnyCompiled links, and its run dies as the class loads, VerifyError 'Bad type on operand stack' in run(), since Plain.own is called on the pair's first element; TupleArgumentAtAnyCompiled and VoidArgumentAtAnyCompiled stop at the link, 'Error trying to close method scope'

    . link ProjectFortress/compiler_tests/PairCallAtAnyCompiled  OK (time = 4511ms)
    ProjectFortress/compiler_tests/TupleArgumentAtAnyCompiled.fss:24:13-37:2: Error trying to close method scope.
    ProjectFortress/compiler_tests/VoidArgumentAtAnyCompiled.fss:23:13-33:2: Error trying to close method scope.
    Exception in thread "main" java.lang.VerifyError: Bad type on operand stack
    Tests run: 7,  Failures: 5,  Errors: 0

Two runs before it failed another way. In the first, my programs named a method `of`, a reserved word: a syntax error, respelled `tell`. In the second I had expected the wrong pair's element at the first assertion, but the object's method in the same `run()` keeps the class from loading, which the line above then says.

    FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh base ProjectFortress/one_library_tests \
        OneLibraryTryIgnorePairLink.test OneLibraryTryIgnorePair.test OneLibraryPrintPairArgument.test

> Expected failure: OneLibraryPrintPairArgument links and its run prints 4 and 6 in place of (3,4) and (5,6), so run_out_matches is not met; OneLibraryTryIgnorePair links and its run dies with a VerifyError, 'Inconsistent stackmap frames'

    . run ProjectFortress/one_library_tests/OneLibraryTryIgnorePair (427ms)
    Exception in thread "main" java.lang.VerifyError: Inconsistent stackmap frames at branch target 60
    . run ProjectFortress/one_library_tests/OneLibraryPrintPairArgument (1388ms) 4
    6
    Tests run: 5,  Failures: 2,  Errors: 0

For this run the test held its first two lines alone, since the written pair stops the whole compile on the base.

R-1459's case, the variable at `()` and R-917's line came after the change, so they ran on the old code: `old-fortress.sh <base build> <caches> junit`, the first two cut out of `VoidArgumentAtAnyCompiled` into programs of their own, `VoidCaseGeneric` and `VoidCaseVariable`, for the same reason.

> Expected failure: VoidCaseGeneric links and dies at load, VerifyError 'Operand stack underflow'; VoidCaseVariable and AnyNativesIntrinsicCompiled link, and die at the operand, a VerifyError or a ClassCastException, since || takes the value left on the stack

    Caused by: java.lang.VerifyError: Operand stack underflow
    Caused by: java.lang.ClassCastException: class com.sun.fortress.compiler.runtimeValues.FVoid cannot be cast to class fortress.CompilerBuiltin$String
    Caused by: java.lang.ClassCastException: class fortress.CompilerBuiltin$ZZ32 cannot be cast to class fortress.CompilerBuiltin$String
    Tests run: 6,  Failures: 3,  Errors: 0

### The passing runs, with the change

- `junit.sh` over 47 files of `compiler_tests/`, my own and those that name tuples, `()`, `Any`, function values, assumptions and dispatch at a pair: 'OK (84 tests)'.
- `junit.sh` over 28 files of `one_library_tests/`, my own, the matrices and arrays indexed by pairs, varargs, opened sizes: 'OK (71 tests)'.
- `TupleArgumentAtAnyCompiled` and `VoidArgumentAtAnyCompiled` again after their last edit: 'OK (4 tests)'.
- `PairCallAtAnyCompiled` after its last edit, which added the object's value parameter: 'OK (3 tests)'.
- The five programs under walk: `PASS`, and `(3,4)`, `(5,6)`, `(7,8)`.
- 29 small programs of mine ran on both paths, compiled against the one library, and gave the same lines: setters, local functions, function expressions, generic functions and methods at `[\Any\]`, a trait at `Any`, operators, subscripts, varargs, assumptions, `Index`, blocks and branches as arguments, throws, tasks at one and four threads. The exceptions are the defects below, R-1310, a `try` as an operand (R-526) and a native binding, which walk does not take.

These runs are of the code before the skeptic's repairs; SKEPTIC.md gives the runs after them. The three expected failures beside this change stay so: R-1055, R-1056 and R-1310.

## What the change does to the rest

- **The libraries' class files are the same.** `jarcmp.py` of the base build's `caches-one` and `caches` with this tree's, both libraries made anew by `library-build.sh`: 0 classes differ in the one library's fourteen jars and in the prelude's five.
- **microGPT meets none of the changed forms.** A copy of `CodeGen` that prints each argument which `evalArg` now treats otherwise compiled the three programs, C4's `MicroGptFlatQuick`, the APL program's `MicroGptAplQuick` and C5's `MicroGptQuick`, each exit 0, and printed nothing. C4's quick check also ran: '7 PASS, 0 FAIL of 7 -- ALL PASS'.
- **The point to report,** a call of the library or of microGPT whose compiled code now makes a tuple in a loop: none, by those two.
- **Step 7's list** gets the programs that pass by this change: `tests/DivRemDivModWalk.fss`, `tests/TypecaseTupleArmMixedBinderWalk.fss` and `tests/printTests.fss`. All three failed on the base. To find them, 112 unlisted programs with a tuple or an `Any` in a likely place ran through `suite-compiled/run.sh`, and the other 381 were compiled by the printing copy, which named three, of which `printTests` passes. Ten more unlisted programs pass, on the base too, so they are not mine to add: `FileWriteStreamParallelWalk`, `ImmutableArrayRangeSubscript`, `MethodStaticArgCases`, `NativeHelperReaderWalk`, `OverloadConstructor2`, `OverloadConstructor3`, `StringMembersPromisedWalk`, `realArith` and, as refusals, `TypecaseUndefinedArmWalk` and `TypecaseUndefinedNameInArmTypeWalk`.

No whole suite and no demo ran, and neither the count nor the distance: the change is in the code generator and the class loader, not in the checker.

## Decisions

1. **The parameter's type decides the form, at the one place where a call puts its argument on the stack.** Not taken: a case for `Any` beside the spreading by the argument's type, which leaves `Index` wrong; and `pushTupleBoxed` at each caller, as `callTakesTupleBoxed` does for a type parameter, which would ask the question in five places. What decided it: the callee's descriptor is made from that type.
2. **The value of type `()` at a parameter of type `()` is dropped in the same change.** It is the same fault in the same lines, though the section does not name it. Not taken: a row and an expected failure for it.
3. **A parameter of type `()` that the body reads (NEW-P-3) is recorded and not mended.** It lies in the callee, `addParams`, and its repair changes the class of every function of a lone `()`. The section does not ask for it.
4. **R-1310 stays.** `either(q)` for `q: (Any, Any)` beside `either(a: ZZ32, b: ZZ32)` got the pair's last element on the base; it now runs the declaration at `Any` with the whole pair, where walk runs the one of two numbers. That is R-1310's gap, a call that never reaches a declaration of another number of parameters.
5. **R-1558 stays walk's row, and the checker's half gets a row of its own,** NEW-P-2, as R-1509 and R-1510 divide the same rule for varargs. The code generator's stop had hidden it.

## Defects found

| defect | home |
|---|---|
| under walk, `c.x := ()` from outside the object leaves the field as it was | NEW-P-1, `tests/XXXFieldAssignedVoidWalk.fss` |
| the compiled checker does not let two numerals reach a pair, or two parameters, of `NN32` beside a parameter of type `Any` | NEW-P-2, `compiler_tests/XXXNumeralPairBesideAnyCompiled.test` |
| compiled, a parameter of type `()` read in the body dies, 'NoClassDefFoundError' | NEW-P-3, `compiler_tests/XXXVoidParameterReadCompiled.test` |
| a `throw` as a tuple's element stops the compile | NEW-P-4, `compiler_tests/XXXThrowInTupleCompiled.test` |
| compiled, a function over `Any` dies where it is passed at the type of a function of two parameters or of a pair | NEW-P-5, `compiler_tests/XXXFunctionOverAnyAtPairArrowCompiled.test` |
| compiled, an object whose one value parameter has the type `()` dies when it is constructed | NEW-P-6, `compiler_tests/XXXObjectVoidValueParameterCompiled.test` |
| compiled, a method with static parameters of its own and one parameter `()` dies at the call | NEW-P-7, `compiler_tests/XXXGenericMethodVoidParameterCompiled.test` |

`XXXFieldAssignedVoidWalk` was shown to work through `harness-one.sh`: as it is, 'OK Saw expected exception'; with the assignment moved into a method of the object, for one run, 'Missing expected failure'.

## Sentences of the specification made false

None. `grep -rn '~<row>' Specification --include=*.tex` prints nothing for rows 1166, 1080, 1679, 917 and 1459, and no sentence there speaks of a tuple at `Any` on the compiled path.

## For the skills

`references/compiler.md`, "Traps of the compiled path", the bullet "A tuple expression as the argument of a parameter of type `Any` stops the code generator" (R-1080) is false now, and `references/sources.md` cites it.

## Commands

The printing copy of the code generator: a `javac` of `CodeGen.java` with one `System.err` line in `evalArg`, its folder first on the class path of `com.sun.fortress.Shell`, as the skill's "Testing an edit here" gives it, and of `CompileSuite.java`, which compiled 381 programs in one JVM.
