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
| `f93b36f3e` | The class loader's `castTo` answers a tuple that is of the type already, and makes no new one |

**The piece is finished.** Nothing of it is only designed.

**Rows closed**, each with its test in section 4: R-1056, R-1707, R-1719, R-1422, and the half of R-1420 where a declared arrow type receives the name. R-917 was closed before (section 6).

**How a rung takes it.** Merge the branch, or pick its five commits in order. They touch `CodeGen.java`, `Taken.java` (new), `OverloadSet.java` (two methods deleted), `NodeComparator.java` (one condition), `InstantiatingClassloader.java` (`castTo` of a tuple class) and a comment in `BaseTask.java`. No library file changes. The rung runs the gate, and no more of its own.

**What it must not repeat.** The failures of the tests on the old code (section 4), and the comparison of class files (section 5). With `probe/entry`, it takes the resolutions of section 7.

**What is left open:** two rows that this work found and does not close (section 6.1, drafts 4 and 5), and the unboxing, for which section 2.4 says where it goes.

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
3. **A function's result goes through the evaluator.** The brief names arguments. The result is the same question, one value for one declared type, and answering it in the same place closes two rows at three calls. It adds a cast where a result of an arrow or a tuple type is not made by a tuple expression, so the last two commits keep that cast from costing an object (section 5).
4. **`NodeComparator` finds two `BottomType`s equal**, as it does two `AnyType`s. Walk shares the class. It replaces a crash there and nothing else.
5. **An `if` or a block does not hand the taken type down to its last expression.** The value is cast after it. An overloaded function's name in a tuple at the end of a block still dies (section 6.1, draft 4).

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
- `ArmInLineJUTest`, at four threads: `OK (3 tests)`.
- No whole suite and no gate ran.

**Under walk** each program passes but `OverloadedFnValueVariable`. Walk cannot apply a function that an object's field holds (R-1721). The test runs compiled only.

**Programs that tried to break it** stand beside this report, with what each tries in its first line. Compiled, at one thread and at four, seven of the eight print what walk prints. The eighth, `NameInBlockTuple.fss`, dies compiled, on the base too (section 6.1, draft 4).

## 5. What was compared

**The byte oracle**, against `edd573470`, at `2afbab510`: "TOTAL jars 339, entries 33994, classes 26367, jars differing 143", and "FLIPS 52, caught 52" for its negative control. On both sides each program of its set passes: the 24 atomic runs, the three quick checks of microGPT and the two Mandelbrot programs. "VerifyError lines: 0".

**The differences are casts.** `CastDiff.java` beside this report compares the two sides instruction by instruction, with the casts left out:

| Folder | Classes the same | Differ by casts and stack frames alone | Differ otherwise |
|---|---|---|---|
| The prelude | 452 | 43 | 0 |
| The one library | 1,826 | 529 | 0 |
| The oracle's whole output, with the classes that the class loader made in the runs | 21,329 | 5,038 | 0 |

- **Gone:** 694 casts in the prelude and 2,679 in the one library, by the one rule of section 2.3. The most common, 1,069 in the one library, casts a `ZZ32` to `FZZ32`. `link-check.sh` finds "new: none" in the caches of each library, and in those of three programs beside this report after a run. Its check includes the JVM verifier's rules: 3,887 methods of the prelude, 19,313 of the one library. So no method needed a cast that is gone.
- **New:** 1 in the prelude and 59 in the one library. Each stands before the return of a function whose result is an arrow (39) or a tuple (21): 30 of the arrows are the results of getters and of other methods without parameters. A result that a tuple expression makes gets none.
- **101 classes more** that the class loader makes: 11 in the flat and in the APL quick check, 33 in the third program's, 13 or 14 in a Mandelbrot, one in most atomic programs. Each is an interface, as `Reduction⟦String⟧`. Where a cast to an interface is gone, the JVM's verifier loads the interface when it checks the method, to learn that it is one. The third program loads 2,580 classes where it loaded 2,547. A call with one argument has worked so since `castToTypeBelow` came.

**`castTo` at a tuple type.** The class loader's `castTo` made a new tuple at each cast, also of a tuple that was of the type already. At an arrow type it answers such a value itself. It does so at a tuple type now (`InstantiatingClassloader`, `f93b36f3e`), so the 21 new casts allocate nothing where the types agree, and neither do the older ones. No program can observe it, since a tuple has no identity. The oracle ran before this commit, which changes no compiled component, only the method `castTo` of each class `ConcreteTuple⟦…⟧` that the loader makes. Two programs were run with the class loader of `2afbab510` and with the new one, on the same jars: in `ResultsOfTuples` 10 of 53 classes differ, and each is a `ConcreteTuple⟦…⟧`. The tests of section 4 ran again after it, with the same counts, and the flat and the APL quick check: 7 of 7 values each.

**Nothing was timed.**

## 6. For the coordinator

### 6.1 Rows

**Closed**, by the tests of section 4: R-1056, R-1707, R-1719, R-1422.

- **R-917** was closed on `main` before this branch: fixed by `ff6e63686`, with the test `AnyNativesIntrinsicCompiled`. That test passes here.
- **R-1420**, in part. A declared arrow type now chooses the declaration, also `p: String -> () = println`. Its sentence "a variable's declared type is not read" is no longer true. The undeclared form, `f = gg` for two numbers of arguments, is still refused here, and `probe/entry` runs it.

**Still open:** R-1421, R-1574 and R-559 need no evaluator but a run-time type. R-1546 and R-1012 are the checker's. R-1475's method is `forkBeside` now, and it is as it was.

**New rows, as drafts, each closed by this branch:**

1. Compiled, an operator with one parameter that two operands reach together, as `<| a, b |>` for `opr <| x: Any |>`, stops the code generator: `IndexOutOfBoundsException: Index: 1, Size: 1`. Walk passes the pair. Test `EnclosingOperatorTupleParameter`.
2. Compiled, an overloaded function's name as an operand, a varargs argument, or a tuple's element, whose declared arrow type chooses one declaration, stops the compile, or dies at run time in a tuple: `Unable to read serialized data for Intersection⟦⟧`. Tests `OverloadedFnValueOperand`, `OverloadedFnValueTuple`, `OneLibraryVarargsOverloadedFunction`. Sibling: R-1420.
3. Compiled, the operands of an operator with a varargs parameter, the list constructor among them, run one after another, where a function's varargs arguments run at once. Test `OneLibraryVarargsOperandsFork`.

**New rows, as drafts, open:**

4. Compiled, an overloaded function's name in a tuple at the end of a block or of a branch dies at run time: `Unable to read serialized data for Intersection⟦⟧`, for `fns(a: ZZ32): (ZZ32 -> ZZ32, ZZ32) = do b = a + 1; (h, b) end` and `h(x: ZZ32)` beside `h(x: Any)`. The same on the base. Walk prints 1. Program `NameInBlockTuple.fss` beside this report. The declared type reaches the function's body, not the body's last expression. Sibling: R-1421.
5. An addition to R-1546: the same failure at an operator. `{/ n, 5 /}` for `opr {/ a: T, b: T /}` with `T` a type parameter dies with a `ClassCastException`, a `ZZ32` cast to `NaturalNumeral[\1,10,5\]`. `idy(n, 5)` and `{/ (n, 5) /}` run. The checker fixes `T` at the numeral's own type for several operands.

### 6.2 Corrections of the record

- **The review of 2026-12-24, piece 4**, says that a cast is left out where `receiveAt` is not called. It is the choice of a declaration (section 2.3). The review counts five methods beside `pushTupleBoxed`; the fields that joined them were six, not `paramCount` alone.
- **Names that are gone** and stand in entries: F-350, F-507, F-613 and R-1475 name `genParallelExprs` (now `evalBeside`, and `forkBeside` for its forked half); F-350, F-561 and F-636 name `evalArg` (`evalArguments`); F-390 names `evalVarargsArgs` (`evalVarargs`); F-473 names `forFnRef` (`pushFnRef`); `map/spec-to-implementation.md`, the row on implicit parallelism, names `forExprsParallel`.
- **F-473** says that a variable's declared type is not read. It is.
- **F-636** holds for an operator's operands now, too.

### 6.3 For a skill

- `compiler.md`, "Traps of the compiled path": the line on a generic operator applied to a pair (R-1056) goes.
- `compiler.md`, "Before an edit": a value that a declared type takes goes through `CodeGen.evalFor`. A new place that takes one calls it, and adds no cast of its own.
- `compiler.md`, "Testing an edit here": where an edit changes casts in many classes, `CastDiff.java` tells whether anything else differs.
- `session.md`, the line on `autogroup`: it is for a run beside a batch alone. Among four workers who do not use it, a run under it gets little of the processors.

### 6.4 The team's code that went

- `OverloadSet.getSignature` and `overloadedDomainSig` for an intersection of arrows (section 2.2).
- The commented-out body of `CodeGen.forChainExpr`, which showed how `paramCount` was to serve a chain. The desugarer turns a chain into calls, so the method refuses one.

## 7. The gather with `probe/entry`

Tried in a scratch worktree, at `de8742fc4` of `probe/entry` and `f93b36f3e` of this branch, with `git merge --no-ff -Xignore-space-change`. The option matters: this branch took one level of indentation out of `forMethodInvocation`, where `probe/entry` changes a few lines. `gather-with-entry.py` beside this report resolves the conflicts.

| Conflict | Resolution |
|---|---|
| `CodeGen`, the imports | both |
| `callStaticSingleOrOverloaded`, its body | `probe/entry`'s. The line that makes `sig` is this branch's |
| The field `paramCount` | gone. No code of either branch reads it |
| The comment on a generic functional method's closure class | `probe/entry`'s, with `callNamed` for `forFunctionalRef` |
| `pushFnRef`, a name that is no local function's | `probe/entry`'s |
| `callNamed`, the arrow at which the method is called | this branch's: the domain that the evaluator left |
| `OverloadSet`, its group on intersections of arrows (`getArrow`, `getRange`, `actuallyOverloaded`) | `probe/entry`'s deletion |

**One edit is needed beyond the conflicts.** `probe/entry` moved the choice of an overloaded value's declaration into `overloadedValue(x, sargs)`, which reads the fields `receivedFnRef` and `receivedArrow`. They are gone here. It takes the receiving type as a third parameter, which `pushFnRef` has.

**What was run on the merged tree:**

- It builds, and both libraries compile. Their class files are this branch's: of the 612 classes that both trees hold in the prelude's caches folder and the 2,355 in the one library's, 0 differ (`jarcmp.py`). `link-check.sh`: "new: none".
- This branch's tests: `OK (19 tests)` and `OK (4 tests)`. The one library's near tests: `OK (140 tests)`. `EntryJUTest`: `OK (9 tests)`. `ChosenDeclarationJUTest`: `OK (1 test)`.
- The prelude's near tests, with each test of `probe/entry`: 652 tests, one failure, "Saw wrong failure" at `XXXAsIfGenericTraitParamCompiled` (R-1088). Its program passes there now. `probe/entry` alone does this: its own code generator, without this branch's, prints PASS too. Its report does not name R-1088. **The gather, or `probe/entry`'s rung, promotes that test and closes the row.**

**Who owns what after it.** `Entry` says in which method the code stands and what each parameter is. `Taken` says what a call's arguments must become. `Taken` is made from the call's domain still, not from `Entry.parameters`: the steps 5 and 6 of `probe/entry`'s section 5.2 have the entry in hand at the call, and there `takenBy`, `callTakesTupleBoxed` and `genericMethodTakesOneParameter` can go.
