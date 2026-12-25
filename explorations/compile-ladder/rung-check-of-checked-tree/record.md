<!-- The lines of rung J of climb batch 46 for the project's record: FACTS, the ledger, the revival change. -->

# The record's lines of rung J

## FACTS

### New entry

- **After the type check and after the desugaring, `TreeCheck` asks every node of a component's tree for what the code generator reads of it, and stops the compile at a node that breaks a rule, unless its kind is in `TreeCheck.OPEN`.** `compiler/TreeCheck.java`, called by `compiler/phases/DesugarPhase.java`. The message is 'A defect of the compiler, found in the tree that the type check left' or '… that the desugaring left', with the node's place: the phase that it names, or one before it, wrote the node wrong, and not the program and not the code generator. The rules: an expression has a type, solved, in normal form and in scope; a call holds the declaration that the checker chose; a node's type fits its parts'. Limits: the compiled path alone, since walk checks no types; an api is asked only for nodes that a phase should have replaced; a type that is well formed and wrong in the same way at every node passes; and a kind in `OPEN` breaks its rule in good programs, each for the cause that the list gives. The choices a later worker would get wrong: to guard against a missing or raw type where it is read, and not to repair the phase that wrote it; to make a node with a factory of `ExprFactory` that leaves the type out (`makeBlock(span, exprs)`, `makeTupleExpr(span, exprs)`, `makeVarRef(span, id)`); and to read a node's type as that of the value on the stack: an ascription is dropped after the check (`TypeAscriptionDesugarer`), and its value stays at its own type inside a block, an atomic expression or a call that has the ascribed one. Tests: `scala_src/typechecker/TreeCheckJUTest`; good programs that it must let pass, `compiler_tests/AscriptionPassedOn`, `TypecaseClauseNamePassedOn`, `TypecaseNameOfTwoTypesInUnion`. Detail: `perf-probes/tree-check/REPORT.md`, "2. What each node holds" and "4. The causes, and what repairs each"; the ascription, `compile-ladder/rung-check-of-checked-tree/REPORT.md`, "3. The mend: what an ascription and a join leave above a value".

### Corrections

If rung C lands, its lines for F-640 and F-377 stand, and not these. Of F-640 its last choice, which named this change, is done either way.

| Entry | What is false now | What to write |
|---|---|---|
| F-640 | "the value of a body, of an arm of an `if` or a `try`, and of a `label` (`castResult`)" | "the value of a body, of an arm of an `if`, a `typecase` or a `try`, and of a `label` (`castResult`, from the type of the value that the arm passes on, `CodeGen.passedOn`: an ascribed value stays at its own type inside a block of the ascribed one)" |
| F-640 | "and a `typecase`'s clauses are not cast one by one, only the whole where its type, the union of its clauses' types, differs from the place's (R-1765), so whoever gives a `typecase` the join of its clauses' types adds `castResult` in `CodeGen.forTypecase`;" | leave it out. Tests besides: `TypecaseArmsLeftAtJoin`, `TypecaseArmAscribed` |
| F-377 | "at each arm of a conditional, a `case` expression or a `try`, at the conditional's type, and at a function expression's and a local function's result, also where the value is a typecase one of whose arms has self's type" | "at each arm of a conditional, a `case` expression, a `typecase` or a `try`, at the whole expression's type, and at a function expression's and a local function's result" |
| F-380 | "A `typecase` whose clauses are tuples of typed values alone keeps their union, so names cannot be bound to it where the types differ (R-1765)." | "The clauses of a `typecase` meet as the branches of an `if` do, also where they are tuples of typed values alone (`compiler_tests/TypecaseTupleClauseTakenApart`)." |
| F-492 | "and `assertAfterTypeChecking`'s `outFinder`" with its place `STypesUtil.scala:2853` | "and `TreeCheck`, which `assertAfterTypeChecking` calls" with `compiler/TreeCheck.java`, `forGrammarDecl` |
| F-290 | "(R-1481), and the leftover-node check then dies (R-1479)" | "(R-1481), and the check of the tree then stops the compile" |

## The ledger

### Rows closed

Commit: this rung's, as it lands.

| Row | Test |
|---|---|
| R-1479 | `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TreeCheckJUTest.scala`, `testANodeOfTheSourceThatTheTypeCheckLeft`. It is a unit test in Scala, so `ledger.py close` takes `none` with a note, and then the row gets this path as its reproducer |
| R-1765 | `ProjectFortress/compiler_tests/TypecaseTupleClauseTakenApart.test` |

R-1489: no line. Rung E closes it. The tree of its program was right, so no check of the tree reports it.

R-559 stays as it is. The program of its sixth route has a second case now, the tuple as a clause's value beside a throw, which was refused before.

### Rows changed, each a whole new line

| # | claim | status | class | spec citation | reproducer | found by | notes / workaround |
|---|---|---|---|---|---|---|---|
| 1481 | against the one library the compiled checker leaves no return type on `Library/SetClosure.fss`'s recursive local functions `closureLoop` and `closure2Loop`, written without one, and reports no error, so `fortress compile` of the component stops in the check of the tree | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/functions.tex`, "Local Function Declarations" | none | switch-over inventory probe | siblings: R-680. `FORTRESS_LIBRARY=one fortress compile Library/SetClosure.fss`: 'A defect of the compiler, found in the tree that the type check left: ... Library/SetClosure.fss:56:3-31: Juxt should be gone' and 13 nodes more (`compiler/TreeCheck.java`). `ProjectFortress/tests/generatorTest.fss` (from line 31) and `objectCC_shadowTest.fss:90`, a method of an object expression, are stopped in the same way. The distance stage's driver at `-order full` reports 'Return type is not inferred' (`Library/SetClosure.fss:50`, `:60`). Walk not tried; no workaround tried. |
| 1690 | compiled against the one library, a `case` whose comparison runs the library's general `=` stops the code generator, for an object with no `=` of its own as for an `RR64` beside a `ZZ64`: `case x of n => 1 else => 2 end` gives 'Error trying to close method scope'; walk gives 1 | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/expressions/case.tex`, "Case Expressions" | `explorations/reviews/equality-across-types-2026-12-23/CaseOfTwoTypes.fss` | equality across types, item 714 | siblings: R-340, R-526. `FORTRESS_LIBRARY=one`: 'Caused by: java.lang.NegativeArraySizeException: -1', in ASM's `Frame.merge`. `CaseExprDesugarer` applies the operator as a function, and not by an `OpExpr`; `compiler/TreeCheck.java` lists that kind as open. `if x = n` in its place compiles and runs, and so does a `case` at a type with its own `=`, also `ZZ64` beside `ZZ32`. The general `=` is generic since 82a6177fb4; the code before it was not run. No gated test yet. Workaround: write the `if`. |
| 1791 | the compiled checker stops at an api whose declaration has a contract that applies a function: 'A defect of the compiler, found in the tree that the type check left: ... Juxt should be gone', at the application in the api | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/functions.tex`, "Function Contracts" | `ProjectFortress/compiler_tests/XXXApiContractApplied.test` | climb batch 45 rung F, skeptic | siblings: R-1481. `half(x: ZZ32): ZZ32 requires { isPositive(x) }` in an api that a component exports, with the prelude and with the one library. So too where the application is an operand, as `half(x) > 0`. The same contract in a component alone checks, and a contract of operators and variables alone checks in an api too. The tree of an exported api keeps the application that the checker rewrites in a component. Walk runs a program over such an api. Workaround: leave the contract out of the api. |

### New rows

`NEW-J-4` counts only if rung C does not land: its tree runs the program. `NEW-J-1` and `NEW-J-2` are the probe's two drafts, with what this tree says.

| # | claim | status | class | spec citation | reproducer | found by | notes / workaround |
|---|---|---|---|---|---|---|---|
| NEW-J-1 | on the compiled path a `case` inside a `case`, in a clause or as its condition, stops the compile: 'A defect of the compiler, found in the tree that the desugaring left: ... CaseExpr should be gone'; walk runs it | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/expressions/case.tex`, "Case Expressions" | `ProjectFortress/compiler_tests/XXXCaseInCase.test` | perf probe tree-check | siblings: R-1480, R-1690. `CaseExprDesugarer.forCaseExpr` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/CaseExprDesugarer.java`) rewrites the outer `case` and does not go into its parts; before the check of the tree, the code generator stopped at the inner one, 'Can't compile CaseExpr'. The rewrite of a `case` in the checker cures it (`explorations/perf-probes/tree-check/REPORT.md`, section 6). Workaround: put the inner `case` into a function of its own. |
| NEW-J-2 | on the compiled path an ascription inside an ascription stops the code generator, `(x typed ZZ32) typed Object`: 'Can't compile AsExpr'; walk runs it | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/expressions/type-annotation.tex`, "Type Ascription" | `ProjectFortress/compiler_tests/XXXAscriptionInAscription.test` | perf probe tree-check | siblings: R-392. `TypeAscriptionDesugarer.forAsExpr` answers the inner expression without going into it. `AfterTypeChecking.test` type checks two such programs, `Compiled9.t` and `Compiled9.u`, and compiles neither. Workaround: bind the inner value to a variable. |
| NEW-J-3 | the compiled checker refuses a `typecase` or a `label` at an expected arrow type where one result is a function whose type only a coercion takes there, beside one that has the type: `String => same else => wide end` at `ZZ32 -> ZZ64`; an `if` of the two compiles, and walk runs all three | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/inference.tex`, "The Static Arguments of a Call" | `ProjectFortress/compiler_tests/XXXArrowResultsCoerced.test` | climb batch 46 rung J | siblings: R-1083. 'Function body has type OR(ZZ32->ZZ32,ZZ32->ZZ64), but declared return type is ZZ32->ZZ64.' The text lists a clause of a `typecase` and an `exit`'s value beside a branch of an `if` as places with the expected type of the whole. The checker coerces an `if`'s branches one by one, and the results of the two others as one value of their union, only where its types exclude each other (`CoercionOracle.checkCoercionUnion`), as two arrow types do not. At ad3f58c981 too. Workaround: write the function expression, `fn (x: ZZ32): ZZ64 => same(x)`. |
| NEW-J-4 | compiled, a call's argument that passes on the value of an ascribed pair dies where the pair is taken apart: `second(do ignore(1); (Disc, 1) typed (Shape, Any) end)` ends in 'IncompatibleClassChangeError: Class ...ConcreteTuple... does not implement the requested interface'; walk runs it | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/expressions/type-annotation.tex`, "Type Ascription" | `explorations/compile-ladder/rung-check-of-checked-tree/programs/AscribedArgument.fss` | climb batch 46 rung J | siblings: R-1719. So too for `atomic` and for a local declaration before the pair. `TypeAscriptionDesugarer` leaves the value at its own type inside a block that has the ascribed one, and `CodeGen.conditionallyCastParameter` reads the block's. The body of a function and an arm of a conditional are cast from the value's own type (`CodeGen.passedOn`). At ad3f58c981 too. Workaround: bind the pair to a variable of the ascribed type. |

## Revival change

Revival change: none. The specification gives a typecase the union of its clauses' types, and an ascription the ascribed type; the compiled path departed from the first, and follows it now, as walk does. The check of the tree looks at the compiler's own nodes, which are no part of the language.

## For the skills

For `references/compiler.md`:

- 'A defect of the compiler, found in the tree that … left' names the phase after which the tree was looked at. Look there, or before, for the code that wrote the node. `explorations/coordinator/tools/tree-check/run.sh OUT SCRATCH one P.fss` names the line that made each node.
- A phase that makes a node gives it a type. A new kind of node whose type must fit its parts gets a method in `TreeCheck`.
- Whoever repairs a cause takes its lines out of `TreeCheck.OPEN` and runs the count, `tools/tree-check/run.sh`, which says at its end which lines no node needs.
- The list there of what `references/compiler.md` calls limits gains two: a `case` inside a `case`, and an ascription inside an ascription.
