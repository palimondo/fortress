# Probe `place-and-form`: whoever compiles an expression says what is wanted of its value, and is told what was left

- **Question.** Probe 4 of `explorations/reviews/cleanup-batch-candidates-2026-12-24.md` (section 4), with pieces 14 and 15 of its section 1. The code generator is a visitor whose methods return nothing. Each leaves one pointer on the JVM's stack, and whoever asked casts it. The unboxing needs that whoever asks can say in which form it wants a value, a box or the bare `double`, and is told which form it got.
- **Answer.** The whole of piece 14 could be turned in the time, so it is built, on the second branch, `probe/place-and-form-build`. This report is its design, its proof and its words for the record. Of piece 15, the class is built and takes the place of the loads counted by hand in `CodeGen.java`. The dispatch methods' loads are designed only (section 7). No unboxing is built.
- The Java and Scala paths below are under `ProjectFortress/src/com/sun/fortress/`. The tests are in `ProjectFortress/compiler_tests/`.

## 1. What the branch brings, and how a rung takes it

`probe/place-and-form-build` is cut from `probe/entry` (`de8742fc45`), with `probe/one-evaluator` merged. Both are finished, and the branch holds the last commit of each: `43e6697f07` and `f5fce9771a`. `git log --first-parent --no-merges ca17721b5d..probe/place-and-form-build` lists this probe's own commits, where `ca17721b5d` is the first merge of the two. There is no patch file of `if`, `typecase` and a call beside this report, since the branch holds them with the other kinds.

| Commit | What it brings |
|---|---|
| `dfe48d40a8` | Step 1. `CodeGen.compile(e, wanted)` answers what is left. Each of the 28 kinds of expression is one method, of the form `Left forIf(If x, Wanted wanted)`, chosen by one `switch` (`leave`). The visitor stays for the declarations. No class file of either library changes. |
| `09ad67ac59` | Step 2. One rule says when a value needs a cast (`convert`), and what is wanted goes down to the arms of an `if`, a `typecase`, a `try` and a `label`, to a block's last statement and to a function's body. Eight cast functions are gone. |
| `11aabcacc0` | Step 3. A `try`, a `label` block and an `atomic` block start with an empty stack. |
| `91027e24cb` | Since step 3, every arm of a parallel group can run in line. The code that refused an arm with a `try` is gone. |
| `b10aad0202` | An object's constructor binds its value parameters as a function's body does. A parameter of type `()` has its value. |
| `5ad1490852` | A union's and an intersection's JVM descriptor is `Object`'s at a definition as at a call (the patch of `probe/entry`). |
| `93cbb6fd55` | Step 4. `Conversion.convert`, a class of its own, is the one place that converts. A mutable variable's read and the answer of a dispatch method's arm go through it. |
| `e8e6e4c87e` | A defect found on the way: an assignment to an api's variable that the component had not read before was dropped, with no message. |
| `738ce5d618` | Piece 15. `runtimeSystem/Slots.java` says in which local each JVM parameter lies. A local variable of a `long` takes two locals. |
| `8e89036ce1`, `02d0e62050` | R-1711. A value of a union type whose types convert into the declared one is converted: the `typecase` that the conversion becomes has no `else`, and its last clause takes what comes to it. |
| `f60c742212`, `6067ca7342` | A cast to a pair type leaves an element at a numeral's own type as it is, since no value has a class of that name. Closes R-1546. |
| `20cec825e7` | The checker's and the desugarer's converted pair has the type of its elements, as `probe/tree-check` asks. |
| `f775e9533d` | R-1711 again: a union in a union and a union in a tuple convert. The text and two tests are rung U's of climb batch 45, so that the two merge. |

**How a rung takes it.** Merge the branch after `probe/entry` and `probe/one-evaluator`, or merge it alone, which brings both. Then build, and run the suites. The rung must not repeat:
- the reading of the kinds of expression (section 2), nor the order of the steps, since they are done;
- the failures of the tests on the old code (section 6), which are quoted there;
- the reading of the class files' differences (section 5).

**What the merge meets.** Section 8 says what whoever puts this branch on top of `probe/together` must know: the answer to each conflict, one place that git does not show, and what then falls away.

**What is left open** is in section 11.

## 2. The form of the visitor

Three small classes in `compiler/codegen/`:

- **`Wanted`**: what whoever asks wants. `NOTHING`: the value is dropped, as a statement's is. `ANY`: the value as the expression makes it; whoever asks reads the answer. `at(T)`: the value as a variable, a parameter, a field or a result of the type `T` takes it.
- **`Left`**: what the code left on the operand stack. `NEVER`: the code does not come to its end. `NOTHING`: no value. `at(T)`: one value, held at the type `T`, so that whoever asked knows its JVM class. The type can be null, where nothing is known of the value.
- **`Conversion`**: `convert(mv, types, api, left, wanted)` makes of what was left what is wanted.

In `CodeGen`:

```java
private Left compile(Expr e, Wanted wanted) { return convert(leave(e, wanted), wanted); }
```

`leave` is the `switch` over the kinds. **A kind may leave its value as it makes it, and says so. `compile` alone converts.** So a method of a kind needs no line about casts, and `wanted` is advice to it: it tells the method which form costs no conversion. An `if` passes it on to its arms. A tuple expression makes its tuple at the type wanted. A literal ignores it today, and will leave a bare `double` where one is wanted.

**The kinds.** "Own type" is the type that the checker gave the expression. "What is wanted" means that the method passes `wanted` on, and answers what its part answered.

| Kind | It wants of its parts | It leaves |
|---|---|---|
| boolean, character, integer, float, string literal; `()` | | a box, at its own type |
| `VarRef` | | what the variable's `pushValue` answers: at the variable's type; a mutable variable's cell, at `Any` |
| `FnRef` as a value | | a closure at the arrow type wanted, where one can be made there; else at null |
| function expression | the body, at the declared result | the closure, at its own type |
| tuple | each element, at the element type of the tuple type wanted, else of its own | the tuple, at that type |
| call (`_RewriteFnApp`), `OpExpr`, method call | each argument, at the type that the chosen declaration's method takes; the receiver, at the type that has the method | the call's result, at the declaration's range; `NEVER` where the range is the empty type |
| `asif` | its expression, at the type named | the same |
| `if` | each condition, at its own type; each arm, what is wanted | what an arm that comes to its end left; `NEVER` if none does |
| `typecase` | the selector, as it is (`ANY`); each arm, what is wanted | the same as an `if`; without an `else` clause (a conversion from a union type), the clauses cover the selector's type, and the last one is not tested |
| `try` | the block and each clause, what is wanted; the `finally` clause, nothing | the same as an `if` |
| `label` | the block, what is wanted | what is wanted, since an `exit` can bring the value also where the block never ends |
| `exit` | its value, as it is | `NEVER` |
| `throw` | the exception, as it is | `NEVER` |
| `atomic` | its body, what is wanted | what the body left |
| block | each statement but the last, nothing; the last, what is wanted | what the last one left; `()` for an empty one |
| `do` | its block, what is wanted | what the block left |
| `do … also do …` | each block, at `()`, and drops it | `()` |
| local variable | the first value, at the variable's type; the rest of the block, what is wanted | what the rest left |
| local function | the function's body, at its declared result; the rest of the block, what is wanted | what the rest left |
| assignment | the value, at the variable's type | `()` |
| `while` | the condition, at its own type; the body, nothing | `()` |
| `SubscriptExpr`, `ChainExpr` | | an error of the compiler: the phases before rewrite both |

Where `wanted` is `ANY`, the arms of an `if`, a `typecase`, a `try` and a `label` are asked for the whole's own type (`ofArm`), so that they join at one JVM class.

**Against the review's text.** It counts 70 methods for kinds of expression and 57 calls of `accept(this)`. The 70 are all `for…` methods of the visitor, the declarations' among them. The `switch` has 29 kinds of expression. 27 are compiled, and two are the errors in the table's last row. The declarations keep the visitor: they leave no value.

## 3. The decisions

1. **An expression that never returns leaves `Left.NEVER`.** No caller converts it, casts it or counts it among an `if`'s arms. The code after it is written as before; ASM replaces code that no path reaches. A call is the one case where the JVM must be told: after a call whose range is the empty type, the generator writes a loop (`castToBottom`), so that the verifier sees no path past it. Before, only a call of a named function got the loop. A call of a closure, of a local function or of a method did not, and its class failed to load (section 6, `ClosureNeverReturnsCompiled`).
2. **A `try`, a `label` block and an `atomic` block start with an empty stack.** The JVM clears the operand stack at a handler. `CodeGenMethodVisitor.waiting` lists what waits on the stack while another expression is compiled. `onEmptyStack` moves these values into locals before such a block and back under its value after it. It costs nothing where nothing waits. **The rule for whoever adds code:** a value that stays on the stack while another expression is compiled is registered, by `above(left, …)`, or by handing the values to the evaluator with `STAYS`.
3. **A statement wants `NOTHING`.** `convert` pops what is there. Each arm of an `if` whose value nobody wants pops its own value, so the arms join on an empty stack. An expression whose value is always `()` still makes the `()` and it is popped. With the unboxing, `()` is a form of no slots, and the two instructions go (section 4).
4. **The methods can be turned one by one.** The `switch` had `default: e.accept(this); return own(e);` while the kinds were turned, since an unturned method leaves one box at the expression's own type. Step 1 was built so. Nothing of it is left.
5. **The type travels with the value, not only the form.** `Left` holds the Fortress type at which the value is held, because the JVM's class of a box depends on it: a tuple's or a function's object implements the interface of its own type alone. This is what the casts were for, so a form without the type would have left them all in place.
6. **The taker's type is the chosen declaration's, never the expression's own.** `Entry` and `Taken` (pieces 3 and 4) say it. The checker's type of an argument says nothing about the class of the object that arrives.
7. **`Conversion` is a class apart from `CodeGen`,** since the dispatch methods (`OverloadSet`) convert too.

## 4. The function that converts

Today's rule (`Conversion.convert`):

| Left | Wanted | Code |
|---|---|---|
| `NEVER` | anything | none |
| anything | `ANY` | none |
| a value | `NOTHING` | `POP` |
| `NOTHING` | `NOTHING` | none |
| at `S` | at `T`, and `holds(S, T)` | none |
| at `S`, or at null | at `T`, else | the cast to `T`'s class; at an arrow or a tuple type, the wrapping cast (`generalizedCastTo`) |

`holds(S, T)` is true where the JVM needs no cast: the types are equal; or `T` is `Any`, a union, an intersection or a trait that the JVM knows as an interface, which its verifier does not check; or `T` is a class and `S` is a class below it. It is false for each arrow type, tuple type and type variable that `S` is not equal to.

**The casts that it replaces**, all deleted: `castFor`, `castToTypeBelow`, `heldAboveDeclared`, `conditionallyCastParameter`, `castTupleElement`, `castReceiver`, `madeAt` and `makesTupleOf` in `CodeGen`; `VarCodeGen.castCellValue`; `OverloadSet.castArmResultToRange` and `armResultIsCastToRange`; the casts written in place at a captured variable, a variable's first value and an overloaded name that is called.

**The casts that stay**, since no expression's value is converted there:
- the bridges and forwarding methods (`tupleElementsBridge`, `functionalForwardingMethod`, `forwardToPrincipal`, `InstantiatingClassloader.forwardingMethod`), which pass a parameter on: piece 10's methods;
- a dispatch method's arguments, cast to the arm's parameter types after the arm's tests (`OverloadSet.generateCall`), and the receiver of an inherited arm (`invokeParticularMethod`);
- `emitVarargsArray`'s cast of an element of the array that it makes;
- `callAbove`'s cast of a closure to the arrow interface whose `apply` it calls;
- the cast to a number's payload class at a receiver (`compileReceiver`).

**With the unboxing**, a form stands beside the type in both classes. A form is `BOX`, or the list of the type's slots by kind, which is the table's row for the type (rung C1). The rules, decided:

| Left | Wanted | Code |
|---|---|---|
| slots of `T` | box at `T`, or at a type above | `F<T>.make`; for several slots, the constructor over them |
| box at `T` | slots of `T` | `getValue`; for several slots, a store in a local and one field read for each slot |
| box at `Any`, a union, a type above | slots of `T` | the cast to `T`'s class, then as above |
| slots of `T` | slots of `T` | none |
| slots of `T` | `NOTHING` | `POP` or `POP2` for each slot, from the top |
| no slots, `()` | box | `FVoid.make` |
| box | no slots, `()` | `POP` |

- `Wanted.at(T, form)`, and `Wanted.BOX` beside `ANY`: a box at whatever type. Five callers that say `ANY` today need it, since they hand the value to code that takes an object: the values of an `exit` and of a `throw`, the selector of a `typecase`, the tuple that a declaration takes apart, and the receiver of an assumed trait's method. An arm asked for `ANY` takes the form of the whole's own type.
- **A box is made only in `convert`.** A literal or an operation leaves slots, and `convert` makes the box where one is wanted. So "a box made and opened at once is never written" (`representation-design/01-table-and-codegen.md`) holds by construction. No later pass has to find such pairs.
- **A `()` value** is zero slots at the type `()`. `Wanted.NOTHING` differs from it: `NOTHING` has no type, and any value converts to it.
- **A union or an intersection type, a type variable, an arrow, a trait:** the table's row says `BOX`, so nothing here is special.
- **The result of a call in several slots** comes by a carrier (rung C4). The call reads the slots from the carrier at once and answers `Left.at(range, slots)`. Nobody else learns of the carrier.
- **A mutable variable's cell** answers `Left.at(Any, BOX)` until rung C7a, and a local variable that no other task and no closure names becomes slots by rule M: `VarCodeGen.pushValue` answers it, and no caller changes.

## 5. The proof: the class files

Each step was compared with the one before it, class file by class file, over the 583 class files of the prelude's five components and the 3,497 of the one library's fourteen (`explorations/coordinator/tools/library-same.py` names those that differ). The differences were taken method by method, as `javap -c` prints them, without offsets and pool numbers, and counted by the instruction that comes or goes. Each kind was then read in the methods that have it.

| Step | Prelude | One library | What differs |
|---|---|---|---|
| 1, `dfe48d40a8` | 0 | 0 | nothing |
| 2, `09ad67ac59` | 27 | 447 | Casts that no verifier needs are gone, and values of `()` made and dropped (about 910 `invokestatic` fewer, most of them casts of a tuple or an arrow). A `throw` makes its wrapper after the value (`DUP_X1`, `SWAP`). A statement's value is popped in each arm. A tuple is made at the taker's type. Dead code after an expression that never returns is gone |
| 3, `11aabcacc0` and `91027e24cb` | 0 | 8 | the arms of a `do … also do …` with a `try` in them have a copy that runs in line |
| `b10aad0202`, `5ad1490852` | 0 | 22 | the descriptor of a closure's `apply` whose result is a union or an intersection, now `Object` |
| 4, `93cbb6fd55` | 13 | 60 | the casts of a cell's read and of a dispatch arm's answer, where the type held is the type wanted |
| `e8e6e4c87e`, `738ce5d618` | 1 | 14 | one method each: the pedigree's value is one `long` local |
| `8e89036ce1`, `02d0e62050` | 0 | 1 | `strToFloat`, below |
| `f60c742212` to `f775e9533d` | 0 | 0 | nothing |
| All steps, against `ca17721b5d` | 40 | 500 | 79 and 747 methods |

- **`strToFloat`** of the one library has an `if` whose arms are a pair of a `String` and a `ZZ32`, and a pair of a `String` and the numeral `0`. The checker made the second pair at the numeral's own type, `ConcreteTuple⟦String, NaturalNumeral⟦1,10,0⟧⟧`, with a `ZZ32` box in it, then took it apart and made the pair again. The numeral converts where it stands now, and the pair is made once.
- **Sizes.** The class files shrink in all: the prelude's from 760,323 to 752,843 bytes, the one library's from 6,309,214 to 6,169,082.


## 6. The rows, each with its test

"Before" is the output of the merged base (`ca17721b5d`) through the harness.

| Row | Closed by | The test | Before |
|---|---|---|---|
| R-1715 | step 2 | `TupleBranchesWiderElement` (promoted) | `IncompatibleClassChangeError` |
| R-1542 | step 2 | `ThrowTraitValueCompiled` (new) | `VerifyError: Bad type on operand stack` |
| R-322 | step 3 | `AtomicBlockLaterArgument` (promoted and widened: `atomic`, `try`, `label`, as an argument, an operand, a method's argument, a tuple's element) | The compile stops: "Error trying to close method scope", `ArrayIndexOutOfBoundsException: Index -1` in ASM's `Frame.merge` |
| R-526 | step 3 | `TryOperandRungE` (promoted) | `VerifyError: Inconsistent stackmap frames at branch target 46` |
| R-1055 | `b10aad0202` | `ObjectTupleValueParameterCompiled` (promoted) | `ClassCastException`, … cannot be cast to `AnyTuple⟦2⟧` |
| R-1084 | `b10aad0202` | `ArrowCoercionThunk` (promoted) | `NoClassDefFoundError: ArrowCoercionThunk$CoercionDesugarer#1` |
| R-1706 | `b10aad0202` | `VoidParameterReadCompiled` (promoted) | `NoClassDefFoundError: VoidParameterReadCompiled$x` |
| R-1709 | `b10aad0202` | `ObjectVoidValueParameterCompiled` (promoted) | `VerifyError: Bad local variable type` |
| R-1710 | `b10aad0202` | `GenericMethodVoidParameterCompiled` (promoted) | `ClassCastException` |
| R-365 | `5ad1490852` | `UnionReturnRungS` (promoted) | `VerifyError: Bad return type` |
| R-1562 | `5ad1490852` | `ExtentRangeCompareCompiled` (new, in `one_library_tests/`) | `VerifyError: Bad return type` in `RangeInternals` |
| R-1421 | `5ad1490852` | `OverloadedFnValueCaptured` (promoted) | "Unable to read serialized data for Intersection" |
| R-1711 | `8e89036ce1`, `02d0e62050`, `f775e9533d` | `TypecaseClauseCoercedCompiled` (promoted; the text is rung U's, letter for letter) and `BranchesCoercedAtArgument` (new: pairs with and without numerals out of an `if` or a `typecase`, as an argument) | The compile stops: "Error trying to close method scope" |
| R-1546 | `f60c742212` | `GenericMethodAtTwoNumerals` (new) | `ClassCastException`, a `ZZ32` cast to `NaturalNumeral⟦1,10,1⟧` |

**The review's list** (R-322, R-365, R-526, R-1070, R-1459, R-1055, R-1542, R-1562) was made by reading. Six of the eight close here. R-1070 and R-1459 were fixed before the probe (`211f87a30`, `ff6e63686`), and their tests, `ComprisesValueAtTypecaseArmRun` and `VoidArgumentAtAnyCompiled`, still pass. R-1422, R-1719 and R-1707 close by `probe/one-evaluator`, which this branch holds.

**New rows, drafts. Each is repaired by the branch and has its test.**
- Compiled, a call of a closure, of a local function or of a method whose declared result is the empty type, as the value of a function or of an `if`'s arm, fails the JVM's verification as its class loads, 'VerifyError: Bad type on operand stack'; walk runs it. Test: `ClosureNeverReturnsCompiled`. Fixed `09ad67ac59`.
- Compiled, a call of an `if` whose arms are overloaded functions' names dies, 'IncompatibleClassChangeError'. Test: two cases of `OverloadedFnValue`. Fixed `09ad67ac59`.
- Compiled, a call of an overloaded function or method dies where its result is taken apart or called, 'IncompatibleClassChangeError', when the declaration that runs answers a tuple or a function of a narrower type than the declaration that the static types choose: `both(x: ZZ32): (ZZ32, ZZ32)` beside `both(x: Any): (Any, Any)`, `(a, b) = both(one)` for `one: Any = 1`. Test: `DispatchArmNarrowerResultCompiled`. Fixed `93cbb6fd55`. Siblings: R-1715, R-1719.
- Compiled, an assignment to a variable that an api exports is dropped, with no message, where nothing of the component reads the variable before it: `shared := 10`, then a call that answers `shared`, gives the old value. Test: `AssignImportedUnreadCompiled` ("1 =/= 10"). Fixed `e8e6e4c87e`.
- The open draft 4 of `probe/one-evaluator`'s report closes here: an overloaded function's name in a tuple at the end of a block, a branch, a clause or a `try` dies, "Unable to read serialized data for Intersection". What is wanted reaches the last expression now, so the name is made at the declared arrow type. Test: `OverloadedFnValueInBranch`. Fixed `09ad67ac59`.

- Compiled, a pair with a numeral that a function without a declared result answers dies where it stands at a wider pair type, 'ClassCastException', a `ZZ32` cast to `NaturalNumeral[\1,10,1\]`, or 'IncompatibleClassChangeError' where it is taken apart: `pick(k: ZZ32) = if k = 1 then (Disc, 1) else (square, 1) end`, and a second function without a declared result that gives `pick(k)` in one branch and `(anything, 1)` in the other. So does such a pair that an `exit` gives. Test: `NumeralPairAtWiderType`. Fixed `f60c742212`.

**A new open row, draft. It closes when `probe/tree-check` comes beside this branch** (section 8):
- The compiled checker refuses a `typecase` whose clause gives the value of another `typecase` (or of an `if` of unlike pairs) where some of the types convert into the declared type: "Function body has type OR(ZZ64,OR(ZZ64,ZZ32)), but declared return type is ZZ64". Without the inner one, the same types convert (R-1711). Walk runs it. Test: `XXXTypecaseInTypecaseCoercedCompiled`. The cause: the checker gives a `typecase` the union of its clauses' types as it stands (`impls/Misc.scala`, `NF.makeUnionType(toJavaSet(allTypes))`), where an `if` normalizes it. `CoercionOracle.checkCoercionUnion` then meets a union as a member of a union, or one type twice, and asks that all exclude each other. Workaround: name the inner value, `r: ZZ64 = typecase …`.

**A choice left as it is.** The checker converts the numerals of a pair where they stand also when the pair is a result of an `if`, a `try` and the like (`Functionals.numeralResult`). That does not change which declaration a call runs: for a join of pairs, the conversion ranks as a coercion that the call needs, as before (`02d0e62050`). So `over(if k = 1 then (1, 2) else (3, 4) end)` runs `over(p: Any)` beside `over(p: (ZZ64, ZZ64))`, as `over((1, 2))` does. By the curator's rule for numerals both would run the second. That is R-1705, for a written pair and for a join of them.

**Corrections of open rows.**
- R-559 stays open. Its tests `XXXCoverageReturnInferred` and `XXXTypecaseNameTupleIntersection` load their classes now and print REACHED, and die when the intersection's descriptor is read at run time, 'Unable to read serialized data for Intersection'. The two `.test` files say so. The cause: `MethodInstantiater.rttiReference` has a branch for `Union` and none for `Intersection`, and the run time has no class for an intersection's descriptor.
- R-1472 stays open, and has its cause beside R-559's: `Union.RTTIc.factory` takes two descriptors, and the call hands three.
- R-1714 stays open, with another message and a better cause. `first(if k = 1 then (1, 2) else (3, 4) end)` for `first[\S, T\](p: (S, T)): S` gives `S` the union of the numerals' own types. A numeral's value holds its default type (a `ZZ32` box), so no test at run time can tell `1` from `3` in such a union, and each clause of the conversion is a constant. With R-1711 repaired alone, the call answered 1 where walk answers 3. So the conversion of such a union is refused now, "Can't convert a value of one of several numerals' own types yet", and the test `XXXNumeralTupleJoinAtTypeParameter` expects these words. The repair is the checker's: `Functionals.preDefault` gives a type parameter that numerals alone fix their narrowest default at a numeral, a join of numerals and a written tuple. It must read a join of tuples too, element by element over all its tuples, also where the call has an expected type.
- R-1669 stays open, with another message. A call of a varargs function at one numeral, `va(7)` for `va[\T\](xs: T...)`, runs where the function does not read the value. Where it does, as `println(<|7|>)` does, the library's `cast` refuses it, 'CastError'. The cause is the checker's, as the row says: `T` is fixed at the numeral's own type.
- R-1482: its program already runs at `ca17721b5d`, on both libraries, so `probe/entry` or `probe/one-evaluator` closed it. No test of this branch holds it.
- R-339 stays open: a generic declaration at the static argument `()`. `b10aad0202` repairs the parameter of type `()`, not an instance whose type variable is `()`.

## 7. Piece 15: in which local a parameter lies

**Built: `runtimeSystem/Slots.java`.** It is made from a JVM signature, mangled or not: `Slots.ofStatic(signature)`, or `Slots.ofInstance(signature)`, which puts the receiver first. `Entry.slots()` makes it from an entry, which knows whether its method has a receiver. It answers `count()`, `local(i)`, `end()` (the first free local), and writes `load(mv, i)`, `loadFrom(mv, first)` and `loadAllBut(mv, i)`. `Slots.words(desc)` and `Slots.opcode(ILOAD, desc)` say how many words a kind has and which instruction moves it. It lies in `runtimeSystem`, since the class loader writes such loads too, and the run time may not call the compiler. `Flatten.parameters` is the one function that reads a signature's parameters apart; `Flatten.parameterCount` uses it.

**It replaces** the loads counted by hand in:
- `CodeGen`: `tupleElementsBridge`, `tupleMakingBridge`, `genericNarrowingFinder`, `generateGenericMethodClosureFinder`, `generateWrapperMethodCode`, `functionalMethodWrapper`, `functionalForwardingMethod`, the class of an overloaded function's value, an object's factory and its payload's constructor (`forObjectDeclPrePass`), `generateTaskInit`, `generateFnExprInit`, and the two methods of a varargs call;
- `InstantiatingClassloader.forwardingMethod`, whose callers no longer say how many parameters there are. `pushParamsNotSelf`, with its "TODO Need to get counting right here", is gone, as are `SignatureParser.width`, `asm_loadop` and `paramCount`, whose idea is `Slots`' own.

`CodeGenMethodVisitor.createCompilerLocal(name, descriptor)` counts a `long` and a `double` as two locals, and `disposeCompilerLocal` gives both back. Its first user is the pedigree's value of an arm that runs in line, one `long` local where two `int` locals were (`forkBeside`, `BaseTask.enterArmInLine`).

**Of the six methods that piece 15 shares with piece 14**, `forObjectDeclPrePass` and the in-line arm are turned as above. `forTry`, `generateTaskCompute` and `localFunctionClosure` load only `this` and locals that they made themselves, so nothing is counted there.

**Designed only: `OverloadSet`.** `probe/class-plan-switch` changes the same lines, so they are left to whoever has both:
- `generateCall`, `generateLeafCall` and `armCallsVarargsDeclaration` get one `Slots in`, made from the dispatch method's own `Entry` (`entry(null).slots()`), in the place of `firstArgIndex`;
- `argumentLocal(j, first)` becomes `argumentPlace(j)`: the place of the argument `j` in the method's parameter list, self's shift included. The load is `in.load(mv, argumentPlace(j))`;
- the first free local for the type descriptors of an arm's inference, today `tl.size()` or `parameters.size()`, is `in.end()`;
- an argument that arrives in slots and is tested by an arm needs no test where the slot's type is a leaf (rung C3), and is boxed by `Conversion.convert` before a test at `Any`.

The comments "DRC back this out" at these lines are then answered, and go.

## 8. Fit with the probes beside this one

- **`probe/entry`.** The branch is built on it. `Entry.slots()` is the one addition.
- **`probe/one-evaluator`.** Merged whole. Its evaluator (`evalBeside`, `evalArguments`) calls `compile(e, Wanted.at(taken))` and hands each value on with what it left. Its `castFor` and `makesTupleOf` are gone: `Left` says what `makesTupleOf` looked for.
- **`probe/tree-check`.** Built and tested with this branch, in a scratch worktree that is not pushed: 1,033 tests of `compiler_tests`, among them every expected failure, with three failures of two programs, both explained below.
- **`probe/class-plan-switch`, `probe/native-node`, rung U of climb batch 45.** Read against this branch, not built with it.

**Done since:** the branch is merge 9 of `probe/together`, `0ce4ff2eff`. `together/REPORT.md` says what stood at each place (sections 2 to 4) and what the runs showed (section 7.8), and where it differs from the text below, it is right: `ThrowInTupleCompiled` passes, and R-1421, R-365 and R-1562 keep the repair of `probe/runtime-alone`.

**For whoever puts this branch on top of `probe/together`** (tried with `git merge-tree` at `0dddd369ea`: 12 places in `CodeGen.java`, one in `CodeGenClassWriter.java`, none in `OverloadSet.java`).

*The rule.* Every method of a kind of expression, and every cast of an expression's value, is this branch's. So where `probe/together` has `accept(this)`, `evalFor`, `pushFor`, `castFor`, `castResult`, `castToTypeBelow`, `castTupleElement`, `needsCastTo`, `mentionsNumeralType` or `heldAboveDeclared`, take this branch's side. None of these names is left here.

| Place in `CodeGen.java` | What to take |
|---|---|
| the imports; `overloading_schema` in the call of a generic method (indentation alone) | either |
| the fields of evaluation after `STAYS` (`handOver`, against `evalFor`) | this branch's |
| `forTypecase`, two places | this branch's. The two calls of `castResult` fall away |
| a named function's closure, `entry.pushClosure` | this branch's |
| before `emitFnApp`: the block of cast functions | this branch's side, which is empty |
| `emitFnApp`'s head, against `forNativeOperation` | both: this branch's `emitFnApp`, and `forNativeOperation` turned, as below |
| `generateForwardingFor` | the plan's: `writePlanned` replaces it. Leave out the count of parameters in its three calls of `forwardingMethod` (`3`, `Flatten.parameterCount(e.toDesc)`, `Flatten.parameterCount(e.desc) + 1`). The signature gives the count now |
| the passes from `dumpOverloadedMethodChaining` to the bridges of later supertraits; `dumpTraitMethodSigs` | the plan's, which deletes them. Its `finderBridge` has the three loads of `genericNarrowingFinder`: `Slots.ofInstance(e.desc).loadFrom(mv, 0)` |
| `generateGenericMethodClosureFinder` | the plan's `closureTable(…)`, with this branch's `Slots in` and the lines after it for the loads |
| `CodeGenClassWriter.visitCGMethod` | both: `visitMethod` calls `visitCGMethod`, which first asks the plan's `flags(access, name, desc)` at the descriptor as it was given, then erases |

*What git does not show.* **`probe/native-node` adds a kind of expression, `NativeOperation`. Without a line for it, `leave` refuses every function with a `builtinPrimitive` body as it meets the first one, so no library compiles.** The line and the method, not built:

```java
case NativeOperation x -> forNativeOperation(x);

private Left forNativeOperation(NativeOperation x) {
    debug("forNativeOperation ", x);
    if (x.getHelper().isNone()) throw sayWhat(x, "No helper for " + x.getText());
    NativeHelper helper = x.getHelper().unwrap();
    List<Expr> args = x.getArgs();   // the declaration's parameters: none of them clears the stack
    for (int i = 0; i < args.size(); i++) {
        NativeHelper transfer = NativeTypes.argumentTransfer(helper, i);
        compile(args.get(i), Wanted.at(transfer == null ? NativeTypes.wrapperDomain(helper, i) : transfer.getDomain().get(0)));
        if (transfer != null) callNativeWrapper(x, transfer);
    }
    callNativeWrapper(x, helper);
    NativeHelper transfer = NativeTypes.resultTransfer(helper);
    if (transfer != null) callNativeWrapper(x, transfer);
    return Left.at(transfer == null ? NativeTypes.wrapperRange(helper) : transfer.getRange());
}
```

Its last three lines, which cast where the wrapper gives a wider type, fall away if `convert` casts from `Any` to a type variable and from `String` to a `FlatString`. By its rule it does. The byte oracle over the libraries shows it.

*The two repairs of `probe/together`.*
- `0dddd369ea`, a pair of a numeral that is cast: its change of `castFor` is needless here, and there is no `castFor`. Its test `NumeralPairWidened` is on this branch, letter for letter, and passes. The branch did have the fault, in shapes that the test does not hold: a pair that comes from a call or from an `exit`. Leaving out the cast, as `0dddd369ea` does, moves the failure of these shapes to where the pair is taken apart. So the cast stays, and makes the pair at the wider type, without a cast of the numeral (`InstantiatingClassloader.generalizedCastTo`). `NumeralPairAtWiderType` holds them.
- `d6866dea77`, the arms of a `typecase`: needless here. `forTypecase` asks each arm for its value at the type wanted of the `typecase`, or at its own type where any is wanted. With `probe/tree-check` in the tree, `TypecaseArmsLeftAtJoin` prints PASS with the one library, and `TypecaseWhereItStands.fss`, beside this report, prints what walk prints with either library: arms of different function and pair types, called, taken apart, passed on, in a `try`, in a `label`, in a generic function.
- **`TypecaseArmsLeftAtJoin` fails through the harness as it stands**, "disc 3 =/= disc3": the prelude's juxtaposition of a `String` and a `ZZ32` puts a space between them. Write `a.name() || n` in its line `a.name() n`. With that it passes with the prelude too.

*What `probe/tree-check` changes for this branch.*
- It found that a pair whose elements convert one by one had the wanted type on its node, not its elements' types: "TupleExpr has a type that does not fit its parts". The base has both places, and R-1711's repair reaches them more often. Repaired in `20cec825e7`.
- `XXXTypecaseInTypecaseCoercedCompiled` compiles, and its run prints PASS, since the checker joins a `typecase`'s types: promote it, and its draft row (section 6) closes.
- `ThrowInTupleCompiled`, a test of `probe/one-evaluator`, is refused by the tree check at its line 26: "Do holds a type that is not in normal form: ((BottomType, ZZ32), ZZ32) is BottomType". A pair whose element throws has the type of a pair, and the `do` around it repeats it. This branch does not touch that: the place holds no numeral and no conversion. So `probe/together` should show it without this branch. It is not repaired here.
- `TreeCheck.java` must be `probe/together`'s, which reads `getOverloading()`.

*Rung U of climb batch 45* (`39d81994d5`) repairs R-1711, R-1715, R-1542, R-1719 and R-1422 on `main`'s code generator, which this branch replaces.
- Its six tests of repaired programs pass on this branch, and with `probe/tree-check` too. `TypecaseClauseCoercedCompiled` and `TupleBranchesWiderElement` are the same here, letter for letter.
- `CodeGen.java`: this branch's side. `castResult` and `needsCastTo` fall away.
- `CoercionDesugarer.scala`: this branch's `desugarUnionCoercion`. It writes no `asif`, so the exception for an `asif` in `TreeCheck`, which the report of `probe/together` proposes (its section 8.2, item 2), is not needed. `constituents` and `SExprUtil.copyCoercion` are the same text in both.
- `XXXTypecaseTupleClauseTakenApart` prints PASS when run, with `probe/tree-check`: promote it. `XXXTupleBranchesWiderBesideNumeral` stays an expected failure.

*Rung N* (P-204, one reader of compiled names) comes with `main`. `Naming.isNumeralType` reads such a name with a pattern of its own; it should then ask N's `CompiledName`.

## 9. A `double` through a call, a `typecase` and an `if`

`HalfPick.fss`, beside this report:

    half(x: RR64): RR64 = 0.5 x
    pick(b: Boolean, v: Any, y: RR64): RR64 =
      half(typecase v of x: RR64 => if b then x else y end; else => y end)

**Today's code of `pick`** (`javap -c`, of the branch):

     0: aload_1                       // the selector, held at Any
     1: dup
     2: instanceof    FRR64
     5: ifne          11
     8: goto          30
    11: checkcast     FRR64           // convert: Any to x's type
    14: astore_3
    15: aload_0
    16: invokevirtual FBoolean.getValue:()Z
    19: ifeq          26
    22: aload_3                       // each arm leaves what half takes
    23: goto          27
    26: aload_2
    27: goto          32
    30: pop
    31: aload_2
    32: invokestatic  half:(LFRR64;)LFRR64;
    35: areturn

**The same after rung C2a**, in the method that takes and answers slots, `pick$u:(ZLAny;D)D`. `Slots.ofStatic` puts `b` in local 0, `v` in 1, `y` in 2 and 3, and the first free local is 4:

     0: aload_1
     1: dup
     2: instanceof    FRR64
        ifne L1; goto L4
    L1: checkcast     FRR64           // convert(at Any as a box, at RR64 as D):
        invokevirtual FRR64.getValue:()D  // the cast, then getValue
        dstore        4               // x is a local of two words
        iload_0                       // the condition is wanted as Z: no getValue
        ifeq L2
        dload         4
        goto L3
    L2: dload_2
    L3: goto L5
    L4: pop                           // the selector is one box: POP
        dload_2
    L5: invokestatic  half$u:(D)D
        dreturn

Who says what, from the outside in:

| Step | Wanted | Left |
|---|---|---|
| `pick$u`'s body | at `RR64`, `D` (the entry's result) | the call's |
| the call of `half` | the same | at `RR64`, `D`: the entry `half$u` answers slots |
| its argument, the `typecase` | at `RR64`, `D`: the entry's parameter | what its arms left |
| the selector `v` | a box | at `Any`, a box |
| the clause's name `x` | at `RR64`, `D`: a local variable of a type with one slot | `convert` writes the cast and `getValue` |
| the `if` | at `RR64`, `D` | what its arms left |
| the condition `b` | at `Boolean`, `Z` | at `Boolean`, `Z` |
| `x`, `y` | at `RR64`, `D` | at `RR64`, `D`: nothing to convert |

No box is made. A caller that has a box calls `pick`, whose body opens its two arguments, calls `pick$u` and makes the result's box: `convert` three times, in one method written from the two entries.

**What C2a changes in this code**, all of it places that hold one word today:
1. `Wanted` and `Left` get the form, and `convert` the rules of section 4.
2. `keep` and `onEmptyStack` move a value by its form (`Slots.opcode`), and a value of several slots by one local for each.
3. `VarCodeGen`: a local variable's and a parameter's `pushValue` and `assignValue` take the opcode from the descriptor. The locals are counted by words already.
4. `methodReturnAndFinish` takes the return instruction from the entry's result.
5. `generateTaskCompute` stores the result under the task by `SWAP`. A result of two words needs `DUP_X2`, `POP`.
6. The method of an operator that a native operation implements leaves its slots (the native template of piece 16), and a literal leaves the constant.
7. The conditions of `if` and `while` want a `Z`, and their call of `getValue` goes: `convert` writes it where a box comes.

A `typecase`'s `DUP` and `POP`, and the `DUP` and `SWAP` of a tuple that a declaration takes apart, stand on boxes and stay.

## 10. Checks

All on `f775e9533d`, the branch's last code, built whole with both libraries, unless a line says otherwise.

- **Tests of the compiled path**, through the harness. `compiler_tests`: OK (1031 tests) in one JVM. They are every expected failure of the folder, this branch's own tests, and those of numerals, tuples, joins, conversions, inference and overloading. The tests of the other mechanisms that the branch changed (calls, arrows, `if`, `typecase`, `try`, `label`, `atomic`, loops, mutable variables, dispatch, closures) ran at `1a6ecaa777`, with the rest: OK (1187 tests). `one_library_tests` with `FORTRESS_LIBRARY=one`: OK (253 tests) in one JVM, every expected failure among them; at `1a6ecaa777`, OK (367 tests). No whole suite and no gate ran.
- **JUnit**, the `JUTest` classes of `compiler`, `compiler/codegen`, `runtimeSystem` and `scala_src`, and `MethodSizeJUTest`: 37 classes, 144 tests, OK.
- **The byte oracle**, against `ca17721b5d`: every one of the 67 steps of each side has exit 0. The two Mandelbrot programs, the three quick checks and 24 of 24 atomic programs print PASS, and there is no `VerifyError`. The negative control caught 52 of 52 flips. 129 of 339 jars differ, as they should, since the branch changes the code:
  - the library's jars and each program's own classes, by the kinds of section 5;
  - the instances that the class loader makes, which are copies of the library's templates;
  - the tuple classes, in the method `castTo` alone, which answers a tuple of the type itself (`f5fce9771a`, of `probe/one-evaluator`);
  - two classes `…#2` more, each the second copy of a function expression that holds an `atomic` block, in an arm of a `do … also do …`: such an arm has a copy that runs in line now (step 3);
  - in the runs, 299 small interfaces `Arrow⟦…⟧` more over all programs. Where a cast is gone, the JVM's verifier loads the arrow type to see that it is an interface. With the verifier switched off, the four of `AtomicExprCompiled` are not loaded;
  - in five runs, `NaturalNumeral⟦1,10,0⟧` is no longer loaded, since `strToFloat` no longer names it.
- **The class check** (`link-check.sh`), on the caches of the oracle's side of this branch: "new: none" for both libraries.
- **Programs that tried to break it**, beside this report, each with what it tries in its first line. Compiled, at one thread and at four, and with `FORTRESS_LIBRARY=one`, each prints what walk prints. `DispatchAndGenerics` compiles with the one library alone, and `TypecaseWhereItStands` only with `probe/tree-check` in the tree, where it ran so too. On the prelude, the juxtaposition of a number and a string puts a space between them, which walk and the one library do not.
- **What the programs found**, each repaired: the dropped assignment (`e8e6e4c87e`); the answer of a dispatch arm at a narrower tuple type (`93cbb6fd55`); the `typecase` without an `else` clause, on which the compile stopped (R-1711); the pair of a numeral that a call or an `exit` gives (`f60c742212`); and three defects of R-1711's repair in its first form: a wrong answer at a union of numerals' own types, which is refused now (R-1714), a call that ran another declaration than before (`02d0e62050`), and a union in a union or in a tuple, on which the compile stopped (`f775e9533d`, found by rung U's test).

**A test that is gone.** `ArmInLineJUTest.testAnArmWithATryKeepsItsTask` held that an arm with a `try` never runs in line, since its handler would clear the waiting values. Since step 3 it can, so the test and the code that refused such an arm are gone. `AtomicBlockLaterArgument` holds the values now.

## 11. What is open, and for whom

- **The dispatch methods' loads** (section 7), after piece 10.
- **The descriptor of an intersection at run time** (R-559, R-1472, and the generic case of R-339): `MethodInstantiater.rttiReference` and a class beside `Union`.
- **An arm of a parallel group is compiled twice,** once for its task and once in line. This was so before the probe. Since an arm with a `try` now also runs in line, more arms have both copies: in the two libraries, the arms of eight classes. All in all the libraries' class files shrink (section 5).
- **A type parameter that numerals alone fix** (R-1669, R-1714, and the refusal "Can't convert a value of one of several numerals' own types yet"): the checker gives it the numerals' own type, or a union of them, which no value's class can tell apart. The repair is the checker's (`Functionals.preDefault`, section 6).
- **`SubscriptExpr`** keeps its method, which throws at its first line. It is the team's, and its idea, a direct call of a vector's subscript, lives in the method calls that the desugarer makes. `printExprAndClassInfo` is a debugging help of the team's without a caller. Both are left.

**Rules that the skill `fortress-repo` should learn** (`references/compiler.md`):
- The code generator compiles an expression by `compile(e, Wanted.…)`, and never by `accept`. A method of a kind says what it left, and writes no cast of its own value.
- A value that stays on the stack while another expression is compiled is registered (`above`, or the evaluator's `STAYS`). Otherwise a `try` in that expression loses it.
- A load of a parameter goes through `Slots`, made from the method's entry or signature.
- A `.test` that only runs a program needs the `.test` that links it in the same call of the harness. Alone it fails with "Could not load".

**Decisions not taken:** none.
