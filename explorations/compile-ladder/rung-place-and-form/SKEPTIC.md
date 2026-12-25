<!-- The skeptic of rung C of climb batch 46, place-and-form: the programs that attacked the patch, its three faults and their repairs, four defects that it did not make, and the verdict. -->

# Skeptic: rung place-and-form

**Verdict: approved, with two repairs of the code generator.** The worker's head is `0945e7552b`. The design held in more than 40,000 cases that took each way of handing a value on to each place that takes one. Three shapes were wrong: one was the patch's own and showed only at two threads and more, and two were siblings that it left of a defect that it repairs.

The branch holds the patch `3442966af2`, the three differences that the report names, and nothing else unexplained. The worker's transcript has the line `Expected failure:` in the call that first ran the tests on the base build (15:44:51), before the code went in (15:46:18), and the passing run after the last edit of code (16:09:40).

## Findings and repairs

### 1. A task's class lacked the static parameters of the type that its value is converted to

The patch's own fault. Since it, the class of a task converts the value into the type that takes it (`CodeGen.forkBeside`, `delegate`), where the code before converted it after the join. The class is a template over the type variables of the argument's own text. A type that takes the value can name another one:

```
takes[\T\](a: T, f: T -> Any): Any = f(a)
arrowArm[\T\](x: T): Any = takes[\T\](idd[\T\](x), mk(5))      mk(k: ZZ32): Any -> ZZ32
```

`mk(5)` names no `T`, and `T -> Any` does. At four threads the worker's code died, `NoClassDefFoundError: T$RTTIc`, from `\=AbstractArrow⟦T,Any⟧.<clinit>` in `SkForkw$task@0.body`. The base build prints 5. At one thread the arm runs in line and no class of a task loads, so the program ran. It needs two arguments that hold a loop, since only then does the generator fork (`ParallelismAnalyzer`), a function with a static parameter, and an argument of a narrower function type. No gated program met it: the merge and the gate before the launch ran them all.

**Repair,** `17bddbd7b0`: the task's class is a template over the variables of the type taken too. Test: `compiler_tests/TaskValueAtTypeVariable`, an argument, an element of a tuple, a tuple in a tuple and a method of a generic object. On the base build `OK (2 tests)`. On the worker's code `F. run`, 'NoClassDefFoundError: T$RTTIc'. Now `OK`.

### 2. An overloaded function's name in a pair, as the value of an exit

The patch repairs such a name at the end of a block, a branch, a clause and a `try` (NEW-C-3). A `label` block's value can also come from an `exit`, and `forExit` compiled that value at `Wanted.ANY`. So `label out if a > 1 then exit out with (h, a) end; (h, 10) end out` still died, "Unable to read serialized data for Intersection".

**Repair,** `b20b30df7a`: what is wanted of a label block is kept by its name (`CodeGen.labels`), and each exit's value is made so, from a loop's body, a function expression, a local function and a task as well. Such a class gets the static parameters of the type wanted, as in finding 1 (`getFreeVars`).

### 3. The same name in a pair, at the end of a block or in each branch, as the one argument

`applied(do b = a + 1; (h, b) end)` for `applied(p: (ZZ32 -> ZZ32, ZZ32))` died with the same message. A call's one argument that is a tuple's value is taken apart into the parameters, and `takenApart` had it made at its own type, which names the intersection.

**Repair,** in the same commit: where that type names an intersection, the value is made at the parameters' types. Test of 2 and 3: seven new assertions in `compiler_tests/OverloadedFnValueInBranch`. They fail on the worker's code, those of 3 also with the repair of 2 alone, and pass now.

## Defects that are not this rung's

Each is on the base build too, has a test and, in `record.md`, a row.

- **NEW-C-9:** an `if` of numerals runs the declaration over `Any` beside a generic one that a numeral alone runs, with no error. `compiler_tests/XXXNumeralJoinBesideGenericCompiled`.
- **NEW-C-7:** the checker refuses `(s, n) := if … then (Square, k) else (Circle, "two") end`, where the binding of names with types runs since this rung. `compiler_tests/XXXTupleAssignedUnlikeBranches`.
- **NEW-C-8:** the checker converts a number at a type assumption, `k asif ZZ64`, where the specification asks for a subtype. `compiler_tests/AssumptionConvertsNumber`.
- `x: Any = (over, k)` for an overloaded `over` dies: R-559, its route 3, whose new line says so.

Met and known: R-1541 (an `if` of two number types has the wider one), R-1708 (a function over `Any` at `T -> Any`, where `T` is a pair), R-339 (a generic function at `()`), R-1705 and R-1558 (a numeral in a written pair).

## The attack

The programs are in `programs/skeptic/`. Each ran under walk and compiled on the prelude, `SkArr` and `SkNums` on the one library in its place. What the table says of the base build ran through `old-fortress.sh`.

| Programs | What they take | Answer |
|---|---|---|
| `forms.py`: 22 programs | 11 kinds of value (a function, a pair, a pair in a pair, a trait's value, an overloaded name, `()`, a value to convert, …), handed on by 20 expressions (each kind of branch, block and closure, alone and nested), to 24 places (parameter, result, variable, cell, captured cell, field, tuple, closure's argument, generic argument, `exit`, top level, beside a waiting value, in a task, …) | as walk, but one program stops at a generic function at `()`, by R-339 |
| `forms_generic.py`: 21 programs | the same in functions with a static parameter `T`, and in methods of a generic object, at a `ZZ32`, a pair, a function, a trait, an object and `Any` | as walk, but the three programs of a function at `T -> Any` stop at the pair, by R-1708 |
| `SkWait` | a `try`, `label` or `atomic` block beside a waiting value: constructor, generic receiver, subscript, nested exits through a `finally`, arms of a parallel `do`, a loop's test, a local function, a thrown value, a selector, a type assumption | as walk, but three lines that the order of the arguments decides |
| `SkNever` | a call that never returns at 45 places | as walk, on both libraries; one line names another argument, which the order decides |
| `SkFork4`, `SkArr`, `SkAtom` | tasks in methods of generic and of self-typed traits; arrays, lists, varargs; atomic blocks in a parallel loop | as walk, at one and four threads |
| `SkDisp`, `SkTwoApi`, `SkFnv` | dispatch arms, generic beside plain, inherited, from two apis whose types' names this component uses for others; functions of every kind at wider arrow types | as walk; the first and the third on both libraries |
| `SkTup`, `SkNums`, `SkExit` | bindings of unlike pairs, number types, exits | as walk, on both libraries |

Of the 43 programs that the two scripts write, 36 ran after the last edit of code, 34 of them at one and at four threads: about 45,000 lines, all as walk up to the four stops in the table. The other seven ran on the worker's build alone. `SkOpair` and `FkOpair` stopped there, by findings 2 and 3. On the one library `FkOpair`, `SkFpair`, `SkWpair` and the pair's program of `forms_generic.py` ran too, and answered as walk. The programs written by hand ran after the last edit of code, but `SkChooseB`, which no later edit touches.

### The choice of a declaration

`SkChooseB` has 57 calls. Five answer otherwise than on the base build. In each a typed value needs a coercion, so the declaration that takes the argument as it is is right, and walk runs it:

- a `do` that ends in `(k, 2)`;
- `(k, Square(1))` beside `(2, Circle)` at `(ZZ64, Shape)`, and `(k, "a")` beside `(2, k)` at `(ZZ64, Any)`;
- `(1, (2, 3))` beside `(4, (k, 6))` at `(ZZ64, (ZZ64, ZZ64))`;
- `(k, 2)` beside `(3, w)` as a second argument: the base converted both into `(ZZ64, ZZ64)`. Now the call dispatches on the value, and `(k, 2)` runs the declaration over `(ZZ32, ZZ32)`.

No call that the base answers right answers otherwise now. Compiled, some calls answer otherwise than the rule asks, on the base build too: a written pair of numerals as the one argument (R-1705), and an `if` of numerals beside a generic declaration (NEW-C-9). Two more, `one(if c then k else w end)` for a `ZZ32` and a `ZZ64`, with and without a numeral beside them, run the `ZZ64` declaration where walk runs the one over `Any`: the checker gives such an `if` the type `ZZ64`, which is R-1541.

## The questions

- **Is it right?** With the repairs, yes.
- **Did the test come first?** Yes, above.
- **Does each test say what the specification says?** I read the new tests' cases against the sections that they cite. One point to know: `BranchesCoercedAtArgument` and `JoinConvertedBesideWiderDeclaration` hold the exception for numerals, `conversions-coercions.tex:591-596`, element by element in a pair, as R-1705 reads it.
- **Is it where it belongs, and complete?** One `switch`, one function that converts. The siblings that I found are repaired.
- **Is it the smallest change?** I trimmed nothing. `CodeGen.popAll` stays without a caller, the team's (P-210), as the report says.
- **Has a loud failure become a quiet value?** `TypecaseInClauseNoMatch`'s compile stopped on the base; it throws `MatchFailure` now, as the text asks. The last clause of a union's coercion is not tested: the clauses cover the union.
- **Is the record true?** I opened each line that the report cites. I corrected three sentences of `REPORT.md`, and in `record.md` the line F-640, the claim of NEW-C-3 and the row of R-559.
- **Speed, P-212.** `Functionals.coercesTyped` walks the results of a join once for each declaration of the name, as `joinInto` does just before it, and adds no factor. No time was taken, by the batch's word.

## Runs after the last edit of code

`ant compileAll` and `library-build.sh` on `b20b30df7a`'s code; the later commits touch tests and texts.

- `junit.sh`, `compiler_tests`: 70 files, the rung's own, every test with a `label`, an `exit`, a parallel `do` or an overloaded name as a value, and the forks: `OK (120 tests)`.
- `junit.sh`, `one_library_tests`, 13 files of the same kinds: `OK (25 tests)`.
- `ant testOnly`: `SlotsJUTest` 5, `ArmInLineJUTest` 2, `MethodSizeJUTest` 2, no failure.
- `link-check.sh` on the caches of both libraries: `new: none`.
- The three new tests of defects that stay, each seen red once with a program that lacks the defect.

**Points to report.** The rung reaches the three that the section names: the team's methods that go, as the report lists them; calls that run another declaration, the report's five and those above; and a cast that a caller needs and lost, finding 1, repaired.
