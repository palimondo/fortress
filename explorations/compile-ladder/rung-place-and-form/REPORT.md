<!-- Rung C of climb batch 46: what the finished patch place-and-form changes in the code generator and in the choice of a declaration, what differs from the patch as applied, the failing and the passing runs of its tests, the calls that run another declaration than before, and where the ideas of the team's removed methods live on. -->

# Rung place-and-form: whoever compiles an expression says what is wanted, and is told what was left

The change was worked out, built and run by the probe `explorations/perf-probes/place-and-form/REPORT.md`, and merged on the other pieces of the batch in `explorations/perf-probes/together/REPORT.md`, sections 8.10 to 8.12. This report says what stands on this branch and what was run here. For the design, the class files and the measurements it cites those two.

## What was wrong, and what changed

**Wrong.** Each method of the code generator left a value on the JVM's stack, and whoever asked cast it, by eight functions with a rule each. So:

- a `try`, a `label` or an `atomic` block after a value that waits on the stack did not compile, or failed the JVM's verification: a handler clears the stack (R-322, R-526);
- a call that never returns, of a closure, a local function or a method, failed the verification where a value was wanted;
- an assignment to a variable that an api exports was dropped where nothing of the component read it before;
- an overloaded function's name at the end of a branch, or as an `exit`'s value, inside a tuple, was made at its own type, an intersection, for which the run time has no class;
- names with types could not be bound to an `if` of two unlike pairs;
- a `typecase` without an `else` clause inside another's clause did not compile;
- a call whose argument holds a numeral beside a typed value ran, with no error, a declaration that only a coercion of the typed value reaches (R-1796).

**Changed,** in `ProjectFortress/src/com/sun/fortress/`:

- `compiler/codegen/CodeGen.java`: `compile(e, wanted)` is the one way to compile an expression. `leave` is one `switch` over the kinds, and each kind says what it left. `onEmptyStack` moves the values that wait (`CodeGenMethodVisitor.waiting`) into locals before a block with a handler, and back under its value. `answered` writes the loop after a call whose range is the empty type. `importedVar` brings an api's variable into scope for a read and for an assignment. `takenApart` gives the tuple type at which a value is taken apart.
- `compiler/codegen/Wanted.java`, `Left.java`, `Conversion.java`, new: what is wanted, what was left, and the one function that makes of the second the first. `compiler/OverloadSet.java`, `armAnswers`, converts a dispatch arm's answer by the same function.
- `runtimeSystem/Slots.java`, new: in which local a JVM parameter lies. The places in `CodeGen` and `InstantiatingClassloader.forwardingMethod` that counted by hand ask it.
- `compiler/desugarer/CoercionDesugarer.scala`: the coercion of a union's value is a `typecase` with one clause for each member and no `else`, the team's form. `compiler/desugarer/TypecaseExprDesugarer.java` goes into the parts of a `typecase`.
- `scala_src/typechecker/impls/Functionals.scala`: `numeralJoinInto` ranks an argument as a coercion where a typed value in it needs a declared one (`coercesTyped`). `heldAt` goes.

**The team's way that it follows.** They wrote the cast where the type held differs from the type wanted, with the remark "It might be worthwhile to do a simple walk of supertraits of the apparent_type to see if the subtyping is a trivial instance of will-work-in-Java" (`conditionallyCastParameter`), and at the loads of parameters "TODO Need to get counting right here" (`pushParamsNotSelf`). `Conversion.holds` and `Slots` do these two.

## The text that governs it

- Which declaration a call runs, `Specification/basic/conversions-coercions.tex:576-793`, "Coercion Resolution": "A numeral's own coercion is the one exception to this order: a declaration that it makes applicable, every other argument being applicable without coercion, and that is more specific, on the parameter types declared, than the most specific declaration applicable without coercion, is selected in its place" (lines 591-596). A `ZZ32` beside a numeral is such another argument, and is not applicable to a `ZZ64` without coercion.
- The value of a `try`, `Specification/basic/expressions/try.tex:50-52`: "the *provisional* value of the `try` expression is the value of the last expression in the `try` block". Of an atomic expression, `atomic.tex:42-43`: "The value and type of an `atomic` expression are the value and type of its body expression." Of a label block, `label.tex:59-65`. None of the three names a place where such an expression may not stand.
- `Specification/basic/expressions/typecase.tex:116-117`: "If no matched clause is found, a `MatchFailure` exception is thrown".
- `Specification/basic/types-vals-vars.tex:109`: "`throw` and `exit` expressions have the type `BottomType`".

**Sentences of the specification made false:** none. I searched `Specification/` for "compiled path", "compiled code" and "code generator", and read the sections above: no passage states a limit that this change takes away.

## The patch as applied

`3442966af2`, as two files by `explorations/compile-ladder/plan-46/manifest/patch46.sh`, on `5cde83ba8e`. Both applied with no change, and `git diff 3442966af2 -- ProjectFortress Library default_repository/configuration` printed nothing then. The code and the tests of the patch differ from it now in these two places, and one test of mine stands beside them ("Defects met"). The skeptic's repairs came after: a task's class, the value of an `exit`, and an argument that ends a block (`SKEPTIC.md`, "Findings and repairs"):

1. **A comment in `CodeGen.methodCall`** named `castReceiver`, which the patch removes. It names `compileReceiver`.
2. **The variable of `AssignImportedUnreadCompiled` is `tally`, not `shared`** (three files). Walk refuses `shared`, "Cannot assign to unbound variable shared", since its library declares a function of this name: R-343, another defect, which also stops the one library's compile. With `tally` walk prints PASS too, so the test asks its own question on both paths. It fails on the base build as before, and passes here.

## The failing run

On the base build, `ad3f58c981`, which holds none of the batch's pieces, through `old-fortress.sh`: `old-fortress.sh $BASE_BUILD <caches> junit <the 27 .test files>`, `Tests run: 50, Failures: 29`; and with `FORTRESS_LIBRARY=one` the two of the one library, `Tests run: 4, Failures: 2`.

| Test | On the base build |
|---|---|
| `AssignImportedUnreadCompiled` | `FAIL:  1 =/= 10; the exporting component's read after the assignment` |
| `AtomicBlockLaterArgument` | the compile stops, "Error trying to close method scope", `ArrayIndexOutOfBoundsException: Index -1` |
| `TryOperandRungE` | `VerifyError: Inconsistent stackmap frames at branch target 49` |
| `BranchesCoercedAtArgument` | `IncompatibleClassChangeError` at an earlier assertion, which a piece beneath repairs: on the nine the merge saw the test fail at its last assertion, "a pair of ZZ64s =/= any". That one is this piece's, and the fifth line of the table below |
| `JoinConvertedBesideWiderDeclaration` | `FAIL:  ZZ64s =/= any; a numeral beside a ZZ32 in each pair` |
| `ClosureNeverReturnsCompiled` | `VerifyError: Bad return type`, in `inBranch` |
| `OverloadedFnValueInBranch` | "Unable to read serialized data for Intersection" |
| `TypecaseInClauseNoMatch` | the compile stops, "Error trying to close method scope", `Index 1 out of bounds for length 1` |
| `TypedTupleBindingUnlikeBranches` | the compile stops, "binds 2 names to a right side that is no tuple of as many elements"; for a local and for a field alone, 'UnionType cannot be cast to class ... TupleType' |
| `OneLibraryForbidClause` | `VerifyError: Inconsistent stackmap frames`, by its second assertion, a `try` after a value (R-526). Its `forbid` clause compiles there: that defect was this patch's own, before its mend |
| `TypecaseInTypecaseCoercedCompiled` | refused by the checker: piece J repairs it |
| `UnionTypeValue`, `OneLibraryUnionResult`, `OverloadedFnValueCaptured`, and five neighbours `OverloadedFnValue…` | fail for what the pieces beneath repair, mostly R and A, whose tests they are |
| `DispatchArmNarrowerResultCompiled`, `GenericMethodAtTwoNumerals`, `NumeralPairAtWiderType`, `ThrowTraitValueCompiled`, `PairInPairCoercedCompiled`, `OverloadedFnValue` | pass, by climb batch 45. They hold more cases of the same constructs, or, `PairInPairCoercedCompiled`, a case that must stay as it is |

`ClosureNeverReturnsCompiled` says "Bad return type" where the probe saw "Bad type on operand stack": another method of the class is verified first. The cause is the same one, a call that never returns and whose class the verifier does not know.

**Limit.** The base build lacks the eight pieces beneath too, so a failure there does not prove by itself that this patch repairs it. For `AssignImportedUnreadCompiled`, `AtomicBlockLaterArgument`, `BranchesCoercedAtArgument`, `ClosureNeverReturnsCompiled` and `OverloadedFnValueInBranch`, the merge saw each fail on the nine pieces beneath (`together/REPORT.md`, 8.11).

## The passing run

After `ant compileAll` and `library-build.sh` on this branch, by `ONE_JVM=1 .../climb-batch-N/merged-tests/junit.sh`:

- `compiler_tests`, the 27 files above and `XXXNumeralJoinAtOverloadedFunction.test`: `OK (51 tests)`. The last one reports its expected failure with climb batch 45's message, "Ambiguous call to function one".
- `one_library_tests`, `OneLibraryForbidClause` and `OneLibraryUnionResult`, with `FORTRESS_LIBRARY=one`: `OK (4 tests)`.
- `ant testOnly`: `SlotsJUTest` 5 tests, `ArmInLineJUTest` 2, `TreeCheckJUTest` 19, no failure.
- After the renaming of its variable, `AssignImportedUnreadCompiled` again: `OK (2 tests)`.
- Under walk the programs of the repaired defects each print PASS, but `JoinConvertedBesideWiderDeclaration`, where walk chooses otherwise at five calls (the table below).

**What I left.** The section names no check beyond these. What changes is every kind of expression, so the search for gated programs would name them all. The merge ran 1,058 files of `compiler_tests/` and 458 tests of the one library on this code, and the gate before the launch ran every suite on the tree of all pieces.

**Three programs of my own,** in `programs/`, at the places that the section calls delicate:

- `WaitingValues`: a `try`, a `label` and an `atomic` block in a comparison chain, a concatenation, an assignment to a field, one and two subscripts, a generator's bounds, a recursive receiver, a tuple at `Any`, an `if`'s condition and a call of a branch's function. Compiled on both libraries and at one and four threads it prints what walk prints. On the base build it does not compile.
- `ImportedArms`: overloaded functions whose declarations stand in two components, so that a dispatch arm's type and the dispatcher's range are named in two apis. Both libraries give the same right answers, as the base build does.
- `JoinChoices`, the next table.

## The calls that run another declaration

`programs/JoinChoices.fss` prints for each call of `JoinConvertedBesideWiderDeclaration` which declaration runs. `k: ZZ32`, `w: ZZ64`. Both libraries agree.

| Call | base | here | walk | the rule |
|---|---|---|---|---|
| `pair(if … then (1, 2) else (3, 4) end)` | `ZZ64s` | `ZZ64s` | any | `ZZ64s` |
| `mixed(…)`, the same argument | `ZZ64, ZZ32` | `ZZ64, ZZ32` | any, any | `ZZ64, ZZ32` |
| `second(k, …)`, the same argument | `ZZ64s` | `ZZ64s` | any | `ZZ64s` |
| `pair(if … then (w, 2) else (3, w) end)` | `ZZ64s` | `ZZ64s` | `ZZ64s` | `ZZ64s` |
| **`pair(if … then (k, 2) else (3, k) end)`** | `ZZ64s` | any | any | any |
| `one(if … then k else 2 end)` | any | any | any | any |
| **`one(try k catch e Boom => 2 end)`** | `ZZ64` | any | any | any |
| **`one(typecase k of n: ZZ32 => k; else => 2 end)`** | `ZZ64` | any | any | any |
| `one(try w catch e Boom => 2 end)` | `ZZ64` | `ZZ64` | `ZZ64` | `ZZ64` |
| `second(k, (1, 2))` | `ZZ64s` | `ZZ64s` | any | `ZZ64s` |
| **`second(k, (k, 2))`** | `ZZ64s` | any | any | any |
| **`Holder.m("s", (k, 2))`** | `ZZ64s` | any | any | any |
| `Holder.m("s", (w, 2))` | `ZZ64s` | `ZZ64s` | any | `ZZ64s` |

Five calls of this test change, each to the declaration that the rule asks for and that walk runs. The skeptic found more of the same kind, at a `do`, a pair of a `ZZ32` and a trait's value, and a pair in a pair (`SKEPTIC.md`, "The choice of a declaration"). Walk is wrong at five others: by R-1558 where every element is a numeral, and at the last call by a defect that no row has ("Defects met", below). So the defect of R-1796 was wider than the row says: a `try`, a `typecase` and a written pair beside another argument had it too.

## Points to report

1. **The team's methods that go,** with the place where the idea lives on:
   - `CodeGen.conditionallyCastParameter`, two methods, the cast where the type held differs from the type wanted: `Conversion.convert` and `holds`.
   - `CodeGen.infiniteLoop`: their `castToBottom`, which it called, stays, and `answered` calls it after every call.
   - The visitor's methods of the kinds of expression, `forIf`, `forTry` and the others: private methods of the same names, which answer what they left. `forChainExpr`, an error alone, is one line of `leave`.
   - `CodeGen.doStatements`, whose comment asked "can we have multiple values on stack in future? … May require some tracking of abstract stack state": rewritten under its name. `Left` and `CodeGenMethodVisitor.waiting` are that tracking.
   - `VarCodeGen.sizeOnStack`, a field, always 1, "TODO: compute sizeOnStack correctly for non-pointer types": `Slots.words`.
   - `InstantiatingClassloader.pushParamsNotSelf`, and `width`, `asm_loadop` and `paramCount` of `SignatureParser`: `Slots`, and `Flatten.parameterCount`.
   - `TypecaseExprDesugarer.forTypecase`: `forTypecaseOnly` there, which gives the same `else` clause also inside another `typecase`.
   - `CoercionDesugarer.desugarUnionCoercion` comes back to the team's form, a clause for each member and no `else`.
2. **`CodeGen.popAll`, the team's, has no caller any more.** It pops the values of a statement. `Conversion.convert` does that where nothing is wanted. The patch leaves it, and so do I: it belongs on the list of unused code.

No class file was found that lost a cast which a verifier or a caller needs.

## Decisions

- **The renamed variable** (above). The other way was to leave `shared` and to write in the report that walk refuses it. A test that another defect stops on the second path asks less than it could.
- **Walk's defect gets a test and a row, and no repair.** This piece changes nothing of walk, and its choice for numerals is a mechanism of its own (`OverloadedFunction.belowByNumerals`). The repair belongs with R-1558's.
- **`R-1796` closes with both its tests, and no new row for the `try`, the `typecase` and the written pair.** They are one gap, with one cause, and their assertions stand in `JoinConvertedBesideWiderDeclaration`. The other way was a row that opens and closes at once.
- **The new rows are handed over open, each with its test,** to be closed with the commit that lands. `ledger.py close` needs that commit's hash.

## Defects met, not this piece's

- **Under walk a numeral in a written pair that is one of several arguments does not reach the more specific declaration:** `beside(k, (w, 2))` for a `ZZ64` `w` runs `beside(x: ZZ32, p: Any)` beside `beside(x: ZZ32, p: (ZZ64, ZZ64))`. Alone, `alone((w, 2))` runs the pair's, and the compiled path runs it in both. New test `ProjectFortress/tests/XXXNumeralInPairArgumentWalk.fss`, seen as an expected failure through `harness-one.sh`, "FAIL: any =/= ZZ64s", and red without its last assertion. The base build's walk fails in the same way. Compiled it passes on both libraries, so step 7 of the gate takes it into its list. Row `NEW-C-6`.
- `println(x "" y)` with a juxtaposition prints a space between the parts on the prelude, on the base build as here. The library's own comment says so (`Library/CompilerLibrary.fss:95`).
- **R-1689 has another message on this tree.** A call that opens a value to a type dies at the call, `NoClassDefFoundError: E#3$RTTIc`, where the base build's class fails to load, `VerifyError`: the argument is cast to the type wanted now, and no class has that type's name. `record.md` has the row's new line.
- `g = sgn` for `sgn(x: ZZ32)` beside `sgn(x: String)` is refused by the code generator with a clear message, where the base build dies when it runs: R-1574.

## The checker's work

`coercesTyped` runs once for each declaration into which `joinInto` has converted the argument, over the argument's results. `joinInto` walks the same results for the same declaration just before. So the new walk grows with the declarations of a name as the old one does, and adds no factor. No time was taken.

## Rules for the skill `fortress-repo`

- `references/compiler.md:162`, "An `atomic` block or expression, a `try` or a `label` block can fail with a `VerifyError` …": false now, as far as it rests on R-322 and R-526.
- `references/tests-writing.md`, "Writing an `XXX` test", and `sources.md:116` name `compiler_tests/XXXTryOperandRungE.test` as the example of a key for the run's error output. The file is gone. `compiler_tests/XXXTypecaseNameTupleIntersection.test` has such a key.
- New, from the probe: the code generator compiles an expression by `compile(e, Wanted.…)`, never by `accept`; a value that stays on the stack while another expression is compiled is registered by `above` or by the evaluator's `STAYS`; a load of a parameter goes through `Slots`.

**For FACTS, and the rows:** `record.md`, beside this file.
