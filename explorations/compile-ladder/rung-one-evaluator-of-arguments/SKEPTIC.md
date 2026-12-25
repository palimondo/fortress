<!-- The skeptic's report on rung A of climb batch 46: one evaluator of a call's arguments. Approved with two repairs of the code: a call that never returns, as an argument, died where the base ran it; and the one argument of a varargs call is read by its type. Two older defects get an expected failure and a row. -->

# Skeptic of rung A, `rung-one-evaluator-of-arguments`

**Verdict: approved, with the repairs below.** Head judged: `11b7aee9a3`. Paths without a folder are under `ProjectFortress/src/com/sun/fortress/`, and lines are those of this branch's end. "Base" is the base build `ad3f58c981`, "the stack" the tree of rung C at `883dd46b5e`, which holds all nine pieces and C's skeptic's repairs. Compiled runs are against the one library at four threads, unless a line says otherwise.

## 1. The patch on the branch

After the worker's two patch commits the tree is `9cee5640ee`'s. The worker's own commits add one test file pair and one case to a test. Nothing else is on the branch. The transcript shows the tests' run on the base build at 16:28, after the line `Expected failure:`, the build at 16:30, and the passing run at 16:38, after the last edit of code.

## 2. Faults found and repaired

### 2.1 A call that never returns, among several arguments, died where the base ran it (a defect of the change)

A method, a function expression or a local function that only throws has a result of type `BottomType`, which the JVM knows as `java/lang/Object`. The old methods cast each of several arguments whose type differs from the parameter's. The one rule, `castFor`, asks `castToTypeBelow`, which did not know this case.

    two(a: ZZ32, b: ZZ32): ZZ32 = a + b
    object Dier  die(n: ZZ32) = throw Stop  end
    two(n, Dier.die(n))

| Place | Base | Worker's head | Now | Walk |
|---|---|---|---|---|
| one of two arguments, an operand, a varargs operand, one of two arguments that run as tasks, a tuple's element | stops | `VerifyError: Bad type on operand stack … 'java/lang/Object' … is not assignable to '…FZZ32'` | stops | stops |
| the one argument, a variable's first value, an assignment, a result, an arm of an `if` | `VerifyError` | `VerifyError` | stops | stops |

The program that showed it first has 17 such places. On the base it ran 16 of them and died at the variable. On the worker's head it died at the third, the first with a method. No test of the patch has such a program: `ThrowInTupleCompiled` throws in place, where the code after the `throw` is dead.

**Repair**, `72dff9ade8`: `heldAboveDeclared` answers that a value of type `BottomType` needs the cast where the declared type is a class (`compiler/codegen/CodeGen.java:7997`). Test: `compiler_tests/MethodNeverReturnsCompiled`, ten places. On the worker's head and on the base its run dies, `VerifyError: Bad return type`, at `asResult`, whose class is verified first. `Specification/basic/types-vals-vars.tex`, "Special Types", settles it: all types are supertypes of `BottomType`.

Rung C closes this in its own way (`Conversion.convert`, `Left.NEVER`): the stack passes the test and the 17 places.

### 2.2 The one argument of a varargs call was read by its form, not by its type (left by the change)

The evaluator takes an argument apart for plain parameters where two branches make tuples of different types, and drops an argument of type `()`. Its varargs half did neither.

| Call | Base and worker's head | Now | Walk |
|---|---|---|---|
| `count(if b then (Square, Circle) else (Circle, Square) end)` for `count(xs: Shape...): ZZ32 = \|xs\|` | `ClassCastException`: a `ConcreteTuple` cannot be cast to `Shape` | 2 | 2 |
| the same for `xs: Any...`, and for an operator's one operand | **1, without an error** | 2 | 2 |
| `cnt(u())` for `u(): ()` and `cnt(xs: ZZ32...)` | `ClassCastException`: `FVoid` cannot be cast to `FZZ32` | 0 | 0 |
| `{/ () /}` for `opr {/ xs: Any... /}` | **1, without an error** | 0 | 0 |

`Specification/basic/functions.tex`, "Function Applications", settles the second half: where the argument's type is `()`, `(x: T...)` binds `x` to an empty sequence. For the first half, the checker accepts the call only by the tuples' elements, and walk passes them (P-209).

**Repair**, `79a4044435` and `804f3aa48f`: `evalVarargs` (`:7831`) asks the argument's type, by `tupleSize`, and leaves an argument of type `()` to `evalArguments`, which drops it already. Test: `one_library_tests/OneLibraryVarargsOneArgument`, eleven calls. On the base and on the worker's head its run dies, `ClassCastException`. Walk prints PASS.

### 2.3 Corrections

`ed74d2fe4a`: `XXXThrowInFunctionResultTuple.test` named no failure, so any other would have kept it green. It names `NoClassDefFoundError: java/lang/Object` now. The stack fails with the same words. `e4939e50b5`: the report's lines, moved by the repairs, and `record.md`: the new entry, F-636, and the rows of section 3.

No repair is contested: the worker argued for none of the behaviour that changed, and a source settles each.

## 3. Older defects, recorded

Both fail on the base, on this branch and on the stack. Each has an expected failure. The first was also seen red, with both parameters at one arrow type.

- **`NEW-A-3`**, `compiler_tests/XXXVariableBelowVariableAtArrow`: a value of one type parameter where another, its bound, is wanted dies at an arrow or a tuple instance: `ClassCastException` on the base and the stack, `IncompatibleClassChangeError` here. The class loader turns the template's `CHECKCAST` of a variable into one of the instance's interface, not into a `castTo`. Not repaired: it changes each cast to a type variable in both libraries, and the section leaves the rule for the cast to C.
- **`NEW-A-4`**, `compiler_tests/XXXPairAtAnyTwoParameters`: a call at `Any` whose value is a pair runs `taken(x: Any)` in silence, beside `taken(x: Any, y: Any)`. A varargs parameter reads such a value as one too.
- **R-559, one more route**: a tuple with an overloaded name that no arrow type receives, `keep(ov, 3)` for `keep(x: Any)`, dies in the run. `record.md` has the sentence for the line that rungs R and C give.

Known already: `"a " x` for `x: Any` stops the compile with no message and exit 0 (R-1671); `dis("s")` beside a varargs declaration (R-1507); a `try` as a second operand that does not fork (R-526, closed by C).

## 4. What I attacked

Each program ran under walk and compiled, and most on the base too. Those of the rows without a fault printed under walk and compiled the same lines.

| Construct | Shapes |
|---|---|
| An operator with one parameter of a type parameter's type | prefix, postfix and bracketing; at a number, a pair, a triple, `()`, a pair in a pair; from a generic function at a number and a pair, from a method of a generic object and of an object below a generic trait; overloaded beside a declaration of `(A, B)`; one application in another; declared by another component |
| One parameter of type `Any` or `Object` | one to three operands, `()`, overloaded beside `(Any, Any)` and `ZZ32`; type assumptions among the operands (walk keeps the assumed type of the elements, R-919) |
| Overloaded names by a declared arrow type | an object's parameters and fields, a setter, a getter's result, functional, generic and dotted methods with one parameter and two, a generic function and object, varargs after a plain parameter, a pair in a pair, top-level tuples with `_`, assignments to a local, a top-level variable and a tuple; at `ZZ32 -> Any` and at `() -> ZZ32`; names of another component; an element beside arguments that run as tasks |
| Varargs | functions, dotted methods, subscript operators and brackets; none to four arguments, `()` beside others, a pair's variable, pairs as elements, a plain parameter that takes a pair, numerals beside `ZZ64`, generic ones, a list in a list, list displays |
| Effects in operands that ran in order | below |
| `self` among several arguments | in a trait that lists one object, in a trait with a self-type parameter, a `typecase` clause's name: as argument, operand, element, constructor argument, generic method's argument. As the base |
| Bounded variables | `if` over two variables below a third, at numbers and at objects: runs, though the cast is gone, since the class loader gives each instance its own frames |

**Effects**, at one thread and at four. `slow` and `quick` each hold a loop and print:

| Program | Four threads | One thread | Walk |
|---|---|---|---|
| `{/ slow(1), quick(2) /}`, value 12 | quick 2, slow 1 | slow 1, quick 2 | quick 2, slow 1 |
| `{// slow(3), quick(4), quick(5) //}`, a plain parameter before | slow 3 last | in order | slow 3 last |
| `<\| slow(1), quick(2) \|>[0]` | 1; quick 2 first | 1 | 1 |
| two operands of one parameter at `Any` | quick first, value `(6, 7)` | in order | quick first |
| `(sum(slow(1), quick(2)), {/ slow(3), quick(4) /})` | 12 34 | 12 34 | 12 34 |

A mutable local that four operands add to in `atomic` gives 400 of 400, a field of an object 300 of 300, inside one `atomic` block 500, and 40 rounds of a bracket in a bracket 12700. A mutable local that one operand assigns has the value after the call. An operand that throws, first or last, is caught round the call. The operands of a generic function's bracket fork too. So the cells of captured variables follow the new forks: `mutableLocalUses` asks `ParallelismAnalyzer`, as `evalBeside` does. An `atomic` block or a `label` as a second operand that forks died on the base, `VerifyError: Inconsistent stackmap frames`, and runs now.

**A spread argument** is dropped by the checker (R-1085), so `refuseSpreadAndKeywords` is not reached.

## 5. The questions

- **Do the tests say what the specification says?** Yes. I read the cases against `operator-app.tex`, `functions.tex` and `types-vals-vars.tex`. `OneLibraryVarargsOperandsFork` compares with what a parallel `do` reaches on the same machine, so one processor does not turn it red.
- **Is it complete?** With section 2. The six fields and the methods of the report's table are gone, and no name of theirs is left in the code generator.
- **Is it the smallest change?** The patch is the probe's, and `castFor` with its `makesTupleOf` is C's to replace. A result that a call hands on at its own arrow or tuple type gets a cast that finds the value fit and does nothing. C takes it out.
- **Has a loud failure become a quiet value?** One, before the repair of 2.2, was near: the array's own cast kept it loud. None is left that I found. The compile's refusal of an overloaded name in a tuple at `Any` is a loud failure at the run now (R-559's route, by rung E).
- **Is the record true?** Each sentence that the corrections quote stands in FACTS, or for F-473 in rung E's text.
- **Numbers.** The checker does not change, so there are no counts to take.

## 6. The runs after the last edit

`ant compileAll` and `library-build.sh`, then `junit.sh` with `ONE_JVM=1`:

| What | Verdict |
|---|---|
| `compiler_tests`: my three tests, and those whose names say an overloaded name as a value, a `throw`, a result at a subtype, a tuple of branches, a `typecase` clause's name, a varargs parameter or an operator over a tuple | `OK (75 tests)` |
| `one_library_tests`, `FORTRESS_LIBRARY=one`: those whose names say a varargs parameter, an overloaded name as a value or a union | `OK (46 tests)` |
| the 17 places of 2.1, ten more in generic functions and arms, and the programs of 2.2 | as under walk |

No whole suite and no gate.

## 7. For the gather

**With rung C.** Git reports two conflicts of my repairs with C's piece, in `CodeGen.java` alone:

1. In `evalVarargs`, C's form of the call stands under my test: `if (elements != 0) evalApart(args.get(0), ts);`.
2. C deletes `castToTypeBelow`, `heldAboveDeclared` and `conditionallyCastParameter`: they go, my line with them. `MethodNeverReturnsCompiled` passes with C's rule.

The answer that shows both right: `OneLibraryVarargsOneArgument` and `MethodNeverReturnsCompiled` print PASS on the merged tree. The first fails on the stack as it was launched, `ClassCastException`.
