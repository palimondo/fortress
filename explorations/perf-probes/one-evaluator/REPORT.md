# Probe `one-evaluator`: one evaluator of a call's arguments, asked with what the called method takes

- **Question.** Piece 4 of `explorations/reviews/cleanup-batch-candidates-2026-12-24.md` (section 1). The code generator evaluated the arguments of a call in five methods that did not do the same, and a field told one of them what another had left on the stack. A number is to travel without a box where the called method takes it so. The place that decides it must be one.
- **Branch.** `probe/one-evaluator`, cut from `edd573470`. The Java paths below are under `ProjectFortress/src/com/sun/fortress/`.

## 1. What the branch brings

| Commit | What it brings |
|---|---|
| `2914bb0d5` | The evaluator, `compiler/codegen/Taken.java`, and the deletion of what they replace |
| `f64265472` | A `throw` as an element of a tuple compiles (R-1707) |
| `5cc730939` | A function's result goes through the evaluator too (R-1719, R-1422) |
| `2afbab510` | The evaluator leaves out the cast of a tuple that its own expression makes at the type taken |

**The piece is finished.** Nothing of it is only designed.

**Rows closed**, each with its test in section 4: R-1056, R-1707, R-1719, R-1422, and the half of R-1420 where a declared arrow type receives the name. R-917 was closed before (section 6).

**How a rung takes it.** Merge the branch, or pick its four commits in order. They touch `CodeGen.java`, `Taken.java` (new), `OverloadSet.java` (two methods deleted), `NodeComparator.java` (one condition) and a comment in `BaseTask.java`. The rung runs the gate. No library file changes, so no cached entry of a source goes stale but by the build.

**What it must not repeat.** The failures of the tests on the old code (section 4), and the comparison of class files (section 5). With `probe/entry`, it takes the resolutions of section 7.

**What is left open:** section 8.

## 2. The evaluator

### 2.1 What a call asks and what it gets back

`Taken` says what the JVM parameters of a called method take: one type for each parameter, and the domain from which `NamingCzar.jvmSignatureFor` makes the descriptor.

- `Taken.at(domain)`: nothing at `()`, a tuple's elements at a tuple type, one value at any other type.
- `Taken.whole(type)`: one value, also where the type is a tuple type or `()`. A generic method takes it so, where its declaration has one parameter of a type parameter's type and the instance is a tuple type.

`evalArguments(x, args, at)` leaves one value for each JVM parameter, as the parameter takes it, and answers a `Taken`: what it left. The call makes the method's descriptor from the answer. The two differ only for a varargs declaration, where the number of arguments decides which method the call reaches.

### 2.2 The methods

| Method of `CodeGen` | What it does |
|---|---|
| `evalArguments` | The one way in, for a function call, a method call, an operator's operands, a call through a closure, a call under a type assumption and a call at an opened size |
| `evalBeside` | Expressions that stand beside each other: arguments, operands, a tuple's elements, the first values of variables and of fields, the arms of a parallel `do`. It runs them forked or in order. A callback says what becomes of each value |
| `evalFor` | One expression for one type: `pushFor`, then `castFor` |
| `pushFor` | The value. An overloaded function's name, and a tuple expression that holds one, are made at the type that receives them |
| `castFor` | The one rule for the cast (section 2.3) |
| `forkBeside` | The forked half of `evalBeside`: the body of the old `genParallelExprs` |
| `evalApart` | One argument of a tuple type for several parameters: its elements are read from it |
| `evalTogether` | Several operands for one parameter: the tuple of them |
| `evalVarargs` | The arguments of a varargs declaration |
| `callNamed` | The call itself, with the arguments and what the evaluator left as parameters |

**Gone:**

- The methods `genParallelExprs`, `forExprsParallel`, `forExprsSerial`, `forDoParallel`, `evaluateSubExprsAppropriately`, `evalVarargsArgs`, `evalArg`, `pushTupleBoxed`, `receiveAt`, `resolveMethodAndSignature`, `forFunctionalRef`, `forOpRef`.
- The fields `paramCount`, `fnRefIsApply`, `callArgsForAssumption`, `varargsDispatchDomain`, `receivedFnRef`, `receivedArrow`. Each told a later method what an earlier one had done. They are parameters and results now.
- In `OverloadSet`, `getSignature` and the static `overloadedDomainSig`, which only `resolveMethodAndSignature` called, for an arrow of an intersection type. No call has had one since a call's candidates are rewritten to one arrow. Their idea, the join of the declarations' domains, lives in `OverloadSet.getArrow`.

### 2.3 What the old methods left out

The review says that two methods "do not call `receiveAt`, so a cast that the others make is left out there". `receiveAt` made no cast. It noted which arrow type receives an overloaded function's name, so that `forFnRef` could choose the declaration. So what was missing was the choice, and the compile stopped. The differences that a program can see:

| Place | On the old code | Now |
|---|---|---|
| An overloaded function's name as an operand, a varargs argument, a tuple's element, a variable's or a field's first value, the right side of an assignment, or a result | The compile stops where the declarations take different numbers of arguments. In a tuple, the run dies | The declared arrow type chooses the declaration |
| A bracketing operator with one parameter of type `Any` or of a type parameter's type, and two operands | `IndexOutOfBoundsException` in the code generator | The operands' tuple is the value, as under walk |
| A generic operator at a tuple (R-1056) | `NoSuchMethodError` | It takes the tuple as one value |
| The operands of an operator with a varargs parameter, as in `<|f(), g()|>` | In order | Forked where `ParallelismAnalyzer` says so, as each other operator's operands are |
| `throw` as a tuple's element (R-1707) | The compile stops | It throws |
| A function's result of an arrow or a tuple type below the declared one (R-1719, R-1422) | `IncompatibleClassChangeError` at the caller | A value of the declared type |

Two rules for the cast had grown apart by accident. A group of several arguments cast wherever two static types differed. One argument cast to an arrow or a tuple type, and to another type only where `castToTypeBelow` finds that the JVM's verifier needs it. The second is now the one rule. The first cast to types that no class names, and compared two `BottomType`s (R-1707). The team's comment on it says that it "will insert unnecessary casts". Section 5 shows what this takes out of the class files.

### 2.4 What the unboxing will ask of it

`explorations/representation-design/01-table-and-codegen.md`, sections 4.1 to 4.3 and 4.10, and `00-rungs.md`, rung C2a. Nothing of this is built.

- **A form for each parameter.** `Taken.types` gets a form beside each type. `evalFor` is where a value takes its form: a flat expression leaves its slots, and a box is opened. No other method decides it.
- **From the entry.** After the gather, `Taken` can be made from `Entry.parameters` of `probe/entry`. `takenBy(op)`, which asks an operator's schema today, then asks its entry.
- **The answer.** The call takes its descriptor from what the evaluator left, so an unboxed entry's descriptor and its arguments come from one object.
- **A result.** The three places that compile a body call `evalFor(body, result)`. A flat result takes its form there.
- **The places that assume one slot for each value**, and must ask the form: the result field of a forked arm (`delegate`, `generateTaskCompute`, and the read in `forkBeside`), the locals in `evalVarargs` and `openedSizeCall`, `DUP` and `SWAP` in `evalApart`, and `POP` of an argument for `()` in `evalArguments`.

## 3. Decisions

The curator can overturn each.

1. **One rule for the cast**, the one that a single argument had (section 2.3).
2. **The operands of a varargs operator fork.** The specification makes an operator's operands implicit threads, the team's code forks them for each other operator, and the varargs arguments of a function already forked. The old method had left it out by its order of tests.
3. **A function's result goes through the evaluator.** The brief names arguments. The result is the same question, one value for one declared type, and answering it in the same place closes two rows with three lines.
4. **`NodeComparator` finds two `BottomType`s equal**, as it does two `AnyType`s. Walk shares the class. It replaces a crash there and nothing else.
5. **An `if` or a block does not hand the taken type down to its last expression.** The value is cast after it. An overloaded function's name in a tuple at the end of a block still dies (section 8).

**Not taken:** none waits for the curator.

## 4. The tests, and how they fail on the old code

Each ran through the harness on the base build, `old-fortress.sh /home/user/fortress-base-main <caches> junit <tests>`, after an `Expected failure:` line. All stand in gated folders.

| Test | What it holds | On the old code |
|---|---|---|
| `compiler_tests/OverloadedFnValueOperand` | an overloaded name as an operand | link: `CompilerError … Can't compile an overloaded function as a value that no arrow type receives yet, where a declaration has static parameters or varargs, or the declarations take different numbers of arguments node = g` |
| `OverloadedFnValueVariable` | as the value of a local, one of several, an object's field, a top-level variable, and an assignment to each kind of variable | link: the same |
| `OverloadedFnValueTuple` | as a tuple's element, nested, and in a top-level tuple binding | link: the same |
| `OverloadedFnValueReturned` (was `XXX…`) | R-1422: as a result, also in a tuple, and among two numbers of parameters | link: the same |
| `ResultAtSubtypeArrowReturned` (was `XXX…`) | R-1719: a function's, a method's, a branch's, a local function's and a function expression's result | run, after REACHED: `IncompatibleClassChangeError: Class ResultAtSubtypeArrowReturned$wide…Arrow⟦Any,ZZ32⟧ does not implement the requested interface …Arrow⟦ZZ32,ZZ32⟧` |
| `EnclosingOperatorTupleParameter` | two operands for one parameter, at `Any` and at a type parameter | link: `java.lang.IndexOutOfBoundsException: Index: 1, Size: 1`, `CodeGen.evaluateSubExprsAppropriately` |
| `GenericOperatorTupleOperandCompiled` (was `XXX…`) | R-1056 | run, after REACHED: `NoSuchMethodError: …Tuple⟦ZZ32,ZZ32⟧ GenericOperatorTupleOperandCompiled…postfix !!⟦Tuple⟦ZZ32,ZZ32⟧⟧…` |
| `ThrowInTupleCompiled` (was `XXX…`) | R-1707: a first element, a tuple in a tuple, a declared variable, an argument that the call takes apart, an operand | link: `subtypeCompareTo(class …BottomType class …BottomType) is not implemented!` |
| `one_library_tests/OneLibraryVarargsOverloadedFunction` | an overloaded name as a varargs argument | link: the `CompilerError` above |
| `one_library_tests/OneLibraryVarargsOperandsFork` | the operands of `<\|…\|>` run at once | run: `FAIL: the operands run at once` |

**On the new code** each passes.

- The new and promoted tests: `OK (19 tests)` in `compiler_tests`, and `OK (4 tests)` in `one_library_tests` with `FORTRESS_LIBRARY=one`.
- Every test of the two folders whose name says that it uses a call, a tuple, an arrow, an overloaded name, a result, a varargs declaration, a forked arm or a `typecase`: `OK (535 tests)` and `OK (140 tests)`. Among them are `CallArgumentsForkCompiled`, `TaskArmLocalSlot` and `AnyNativesIntrinsicCompiled`.
- No whole suite and no gate ran.

**Under walk** each program passes but `OverloadedFnValueVariable`. Walk cannot apply a function that an object's field holds (R-1721). The test runs compiled only.

**Programs that tried to break it** stand beside this report, with what each tries in its first line. Compiled and walk print the same.
