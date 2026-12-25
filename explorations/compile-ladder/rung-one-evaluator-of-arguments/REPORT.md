<!-- Rung A of climb batch 46: one evaluator of a call's arguments, asked with what the called method takes, in place of five methods and six fields of the code generator. An overloaded name is the declaration that a declared type takes wherever one receives it, a generic operator takes a tuple, and the operands of an operator with a varargs parameter run in parallel, as under walk. -->

# Rung A, `rung-one-evaluator-of-arguments`: one evaluator of a call's arguments

The change is the finished patch of the probe `explorations/perf-probes/one-evaluator/REPORT.md` (below: the probe's report), as the commit `9cee5640ee` of the batch's stack has it. This report says what was put on, what ran on this tree, and what I decided. For the design, read the probe's report, sections 2 and 3. Paths without a folder are under `ProjectFortress/src/com/sun/fortress/`. Lines are those of this rung's tree.

## 1. What was wrong, and what changed

Five methods of `compiler/codegen/CodeGen.java` each evaluated the arguments of a call a little otherwise, and six fields told one method what another had left on the stack. What a program saw of it:

| Program | Before |
|---|---|
| An overloaded function's name as an operand, a varargs argument, a tuple's element, a first value, the right side of an assignment or a result, where its declared arrow type chooses one declaration, but the declarations take different numbers of arguments, or one is generic or varargs | the compile stops |
| A generic operator whose one parameter has its type parameter's type, at a pair (R-1056) or at `()` | `NoSuchMethodError` |
| An operator with one parameter that two operands reach together, as `<\| a, b \|>` for `opr <\| x: Any \|>` | `IndexOutOfBoundsException` in the code generator |
| The operands of an operator with a varargs parameter, as `<\| f(), g() \|>` | they run one after another |

A call now says with a `Taken` (`compiler/codegen/Taken.java`) what the called method's JVM parameters take. `evalArguments` (`CodeGen.java:7748`) leaves one value for each and answers with a `Taken`: what it left. The call names the method from the answer (`callNamed`, `:4267`). Each other place where a declared type takes a value goes through the evaluator's parts, `evalFor` (`:1607`) and `evalBeside` (`:1589`), with one rule for the cast, `castFor` (`:1628`). A function's result is one of these places. The six fields are gone.

The class loader's `castTo` of a tuple class answers a tuple that is of the type already (`runtimeSystem/InstantiatingClassloader.java:2243`), so a cast that turns out needless makes no object.

**The way of the team that it follows.** `forkBeside` is the body of their `genParallelExprs`, with their comment that a group forks and joins stack fashion. Their note in `evalArg`, "for now; need to dissect tuple and do more", is what `Taken` and `evalApart` do. Walk, their finished path, runs operands in parallel and gives one parameter the tuple.

## 2. The specification

`Specification/basic/expressions/operator-app.tex:58-59`, "Operator Applications":

> Like function calls, argument expressions are evaluated in parallel in separate implicit threads.

`Specification/basic/functions.tex:217-221`, "Function Applications", governs an overloaded name as a value:

> When an overloaded function of type T is called with an argument of type A, the call is "dispatched" to the declaration associated with the most specific type of T applicable to A

`Specification/basic/functions.tex:250-255`, the same section, governs a tuple at one parameter:

> If a function's argument type A is a tuple type, then function declarations with the following forms of parameter lists are considered to be applicable: (x: T) where A is a subtype of T

**Sentences made false: none.** I searched the chapters and Appendix I for what they say of the compiled path's order of evaluation and of an overloaded function as a value. No sentence says that operands run in order.

## 3. The patch as applied

| Commit | What |
|---|---|
| `1f8bf610c0` | `1-tests.patch`, 25 files |
| `9611cf79a0` | `2-code.patch`, 4 files |
| `3eded4848a` | a test of mine, `one_library_tests/OneLibraryOverloadedFnValueDeclared` |
| `e51cccff70` | a case of mine in the patch's `compiler_tests/GenericOperatorTupleOperandCompiled.fss` |

Both patches went on whole. After them, `git diff 9cee5640eeb3a22f704bc84d24d7a68d57b7c75e -- ProjectFortress Library default_repository/configuration` printed nothing. **No line of the code is changed.** With my two commits, that command shows the two tests and nothing else.

After this report the skeptic changed the code at two places, `heldAboveDeclared` and `evalVarargs`: `SKEPTIC.md` beside this file. Sections 4 and 5 were run before that.

Why the two additions:

- R-1420 names a generic and a varargs declaration beside the plain one, and `p: String -> () = println`. The patch's tests hold only declarations of different numbers of parameters. The new test holds the others, at a variable, a top-level variable, a field, an operand, an argument, a result and one of two variables.
- A generic operator takes `()` as one value now, as it takes a pair, and no test said so.

## 4. The tests

**The failing run**, on the base build `ad3f58c981`, after an `Expected failure:` line:

    explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base46 <caches> junit <the 12 .test files of compiler_tests that 1-tests.patch adds or changes>
    FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base46 <other caches> junit <its 2 of one_library_tests>

`Tests run: 21,  Failures: 13` and `Tests run: 4,  Failures: 3`.

| Test | On the old code |
|---|---|
| `OverloadedFnValueOperand`, `OverloadedFnValueVariable`, `OverloadedFnValueTuple`, `OverloadedFnValueReturned`, `OneLibraryVarargsOverloadedFunction` | link: "Can't compile an overloaded function as a value that no arrow type receives yet, …" |
| `EnclosingOperatorTupleParameter` | link: `IndexOutOfBoundsException: Index: 1, Size: 1` |
| `ThrowInTupleCompiled` | link: the same, by its operand case, `<\| throw Stop, k \|>`. So this run does not show how its three other new cases do there |
| `GenericOperatorTupleOperandCompiled` | run, after REACHED: `NoSuchMethodError: …postfix !!⟦Tuple⟦FZZ32,FZZ32⟧⟧…` |
| `OneLibraryVarargsOperandsFork` | run: "FAIL: the operands run at once" |

**Two tests pass on the old code, each for a reason:**

- `ResultAtSubtypeArrowReturned`. The batch's record expected its new case, a function expression's tuple, to fail. Climb batch 45 casts the body of a function expression too (`castResult`), so the case passed there already.
- `NumeralPairWidened`. It holds what this piece itself first broke, a cast to the class of a numeral's own type (`explorations/perf-probes/together/REPORT.md`, section 7.1). The base never made that cast.

`XXXThrowInFunctionResultTuple` fails as it should on both trees, with `NoClassDefFoundError: java/lang/Object$RTTIc`, and its link half passes.

**The passing run**, on `9611cf79a0`, after `ant compileAll` and `library-build.sh`:

| Command | Verdict |
|---|---|
| `ONE_JVM=1 …/junit.sh pass ProjectFortress/compiler_tests <the 12>` | `OK (21 tests)` |
| `FORTRESS_LIBRARY=one ONE_JVM=1 …/junit.sh one ProjectFortress/one_library_tests <the 2>` | `OK (4 tests)` |

**My additions:**

| Test | On the base build | Here |
|---|---|---|
| `OneLibraryOverloadedFnValueDeclared` | link: "Can't compile an overloaded function as a value that no arrow type receives yet, …" at the field, `Tests run: 2,  Failures: 2` | `OK (2 tests)` |
| `GenericOperatorTupleOperandCompiled`, `KEEP ()` | the test dies before the case. A program of the case alone: `NoSuchMethodError: 'FVoid …prefix KEEP⟦☃⟧….the_function()'` | `OK (3 tests)` |

Under walk, both print PASS, and so does `OverloadedFnValueVariable`, which walk could not run when the probe wrote it (R-1721, closed since).

## 5. Other checks

"Checks left" names none, and none of the runs that the probe or the merges made was made again: the byte oracle and the classes' comparison (the probe's report, section 5), the near tests, the expected failures and the class check (`explorations/perf-probes/together/REPORT.md`, section 8.4), and the gate over every program (`explorations/compile-ladder/plan-46/before-the-launch.md`). These small runs were mine, against the one library at four threads:

- **Effects in operands.** Section 7, the first point.
- **What one parameter takes.** `opr KEEP[\T\](x: T)` at `()`, a number and a pair; `{/ n, n, n /}` and `{/ n, 5 /}` for `opr {/[\T\] x: T /}`; `{// n, 5 //}` and two pairs for `opr {//[\T\] a: T, b: T //}`; a list of two pairs. Each compiled program prints what walk prints.
- **Rung E's expected failures.** Its report says that no run shows them on a later tree. `XXXOverloadedFnValueNoPrincipal`, `XXXOneLibraryOverloadedFnValueGeneric` and `XXXOneLibraryOverloadedFnValueVarargs` run on this tree: `OK (1 test)` and `OK (2 tests)`, "Saw expected exception".

## 6. Decisions

1. **The patch as it is.** I read each hunk and found nothing to change. The rule for the cast, `castFor`, is rung C's in the end, and I left it alone, as the section says.
2. **Two tests more** (section 3). The other way was to name in R-1420 what runs now without a test for it.
3. **No rows for the probe's three drafts that this change closes** (a tuple of operands, an overloaded name by its declared type, the operands in order). They were never in the ledger, and their tests hold them. The other way was to add three closed rows, which nobody would search for.
4. **R-1420 is one line for rungs E and A together.** E's record says that this rung's line stands if both land.

No decision waits for the curator.

## 7. Points to report

**A program whose operands ran in order and whose output changes: yes, by design.** `slow` waits and then prints, `quick` prints; both hold a loop, so `ParallelismAnalyzer` counts them. Four threads, the one library:

| Program | Base | Here | Walk |
|---|---|---|---|
| `<\| slow(1), quick(2) \|>` | slow 1, quick 2 | quick 2, slow 1 | quick 2, slow 1 |
| `<<\| slow(3), quick(4) \|>>` for `opr <<\| xs: ZZ32... \|>>` | slow 3, quick 4 | quick 4, slow 3 | quick 4, slow 3 |
| `(tie(slow(5), quick(6)), 7)` for `tie(xs: ZZ32...)` | quick 6, slow 5 | the same | the same |

The values are the same everywhere, and in the operands' order. No gated program changes its verdict: the merge ran those of the two compiled folders, and the gate before the launch ran all. `OneLibraryVarargsOperandsFork` is the test.

**A class file that differs by more than casts and stack frames: only where the point above says so, and in the class loader's `castTo`.** The probe compared the oracle's whole output instruction by instruction: 5,038 classes differ by casts and stack frames alone, none otherwise (its report, section 5). After that comparison came `castTo`: each class `ConcreteTuple⟦…⟧` that the class loader makes has the test for its own type. And a program with two or more operands that do work at a varargs operator gets a task class for each after the first. No component of either library and no program of the oracle's set has one.

**Each of the team's methods that goes:**

| Gone | Where its idea lives |
|---|---|
| `genParallelExprs` | `forkBeside`, its body, and `evalBeside`, the way in |
| `forExprsParallel`, `forExprsSerial` | `evalBeside`, which is told whether to fork, and what becomes of each value (`then`), where they took a list of variables or null |
| `forDoParallel` | `forDo`, which gives `evalBeside` the popping of the arms' values |
| `evaluateSubExprsAppropriately` | `evalArguments` |
| `evalArg` | `evalArguments`: its case of a tuple's value is `evalApart`, its others `Taken.at` and `evalFor` |
| `forFunctionalRef`, `forOpRef` | `callNamed`; a name as a value is `pushFnRef`. The two were one method that a field switched |
| the field `paramCount` | the `Taken` that `evalArguments` answers |
| the field `fnRefIsApply` | the two methods `callNamed` and `pushFnRef` |
| the commented-out body of `forChainExpr` | the desugarer, which turns a chain into calls before the code generator |

The rest that goes is the revival's: `evalVarargsArgs` (now `evalVarargs`), `pushTupleBoxed` (`Taken.whole`), `receiveAt`, and the fields `callArgsForAssumption`, `varargsDispatchDomain`, `receivedFnRef` and `receivedArrow`. The probe's report counts `resolveMethodAndSignature` and `OverloadSet.getSignature` over an intersection among its deletions. Here rung E's piece has deleted them already.

## 8. Defects

| Defect | Where it is recorded |
|---|---|
| A function expression without a declared result whose body is a pair with a throw dies where its closure is made; walk runs it | `NEW-A-1`, `compiler_tests/XXXThrowInFunctionResultTuple` |
| An overloaded name in a tuple at the end of a block or a branch dies at run time; walk runs it | rung C closes it (`OverloadedFnValueInBranch`); `NEW-A-2` if C does not land. `explorations/perf-probes/one-evaluator/NameInBlockTuple.fss` dies on this tree |
| `<\|[\(ZZ32, ZZ32)\] pr \|>`, a list of one pair, is refused by the checker; walk makes a list of one | R-1331 |
| A spread argument is dropped by the checker, so the evaluator's refusal of one is never reached | R-1085 |

The skeptic's finds are in `record.md`, `NEW-A-3`, `NEW-A-4` and the route for R-559.

No fault of a piece beneath this one came to light.

## 9. For FACTS

`record.md` beside this report has the new entry, the corrections of eleven entries, and the rows.

## 10. For the skills

- `compiler.md`, "Traps of the compiled path": the line on a generic operator applied to a pair (R-1056) goes.
- `compiler.md`, "Before an edit": a value that a declared type takes goes through `CodeGen.evalFor`. A new place that takes one calls it, and adds no cast of its own. Where rung C lands, that is `Conversion.convert`.
- `compiler.md`, "Testing an edit here": where an edit changes casts in many classes, `explorations/perf-probes/one-evaluator/CastDiff.java` tells whether anything else differs.
