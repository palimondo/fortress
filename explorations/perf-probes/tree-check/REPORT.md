<!-- The probe of the check of the checked tree (pieces 6 and 13 of the clean-up batch): what each kind of syntax-tree node must hold after the type check and after the desugaring, a walk that asks and refuses, the count of what breaks it over both libraries, the model programs and the compiled suites, the causes by the code that writes the node, and the design of the rung that repairs them, the case rewrite included. R-1012, R-1430, R-1479, R-1480, R-1481, R-1489, R-1690, R-1691. -->

# The check of the checked tree

Probe 6 of `explorations/reviews/cleanup-batch-candidates-2026-12-24.md`, with its pieces 6 and 13. Base: `edd573470`, merged into the branch. Base build: `/home/user/fortress-base-main`. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`, and line numbers are the branch's.

## 1. What the branch brings, and how a rung takes it

**Piece 6 is finished.** Take the branch as it is: merge it, or pick its commits. Nothing in it waits for another piece.

| file | what changes |
|---|---|
| `compiler/TreeCheck.java`, new | the walk: the rules, the kinds that are open with their causes (`OPEN`), the refusal, and a listener for whoever counts |
| `compiler/phases/DesugarPhase.java` | two calls, one before and one after the desugaring, where type checking is on |
| `scala_src/useful/STypesUtil.scala` | `assertAfterTypeChecking` keeps its name and its caller; its body is one call of `TreeCheck.refuseLeftNodes` |
| `scala_src/typechecker/impls/Misc.scala` | a typecase's type is the join of its arms' types, in normal form, no longer a raw union |
| `compiler/codegen/CodeGen.java` | `forTypecase` casts each arm to that type (`castToTypeBelow`), as `forIf` does; the union's branch of `heldAboveDeclared`, the workaround, is gone |
| `scala_src/typechecker/TreeCheckJUTest.scala`, new | 16 tests on small trees made by hand, each with one broken node; the misc track runs it |
| `compiler_tests/TypecaseJoinOfArmsRun.{fss,test}`, new | the typecase's type, through the harness |
| `compiler_tests/XXXTypecaseNameTupleBranches.{fss,test}`, `XXXTypecaseNameTupleIntersection.fss` | one shape moves from the first expected failure to the second: two names bound to a typecase whose clause is a tuple and whose `else` throws. The checker takes it now, and its run meets R-559 as the second test's other shape does |
| `explorations/coordinator/tools/tree-check/`, new | the count: `run.sh`, `TreeCount.java`, `shadow-uid.py`, `table.py` |
| `explorations/coordinator/tools/distance/shadow-patch.py` | the distance stage's tolerant mode, which sends trees with refused parts on to the desugarer, leaves the tree check out |
| `explorations/perf-probes/tree-check/`, new | this report, the count's tables (`COUNT.md`), the prototype of piece 13 (`evidence/`), five programs (`programs/`) |

**What the rung must not repeat.** The test of section 5 was seen to fail on the old code; the count of section 3 stands on the merged tree; the oracle and the class check of section 5 are run.

**What piece 1 still does in its own file.** `StaticChecker.java` is untouched. Its line `if (STypesUtil.assertAfterTypeChecking(…)) bug(…)` never answers true any more, since the refusal is thrown inside with the node's place. Piece 1 can write the call alone. The anchors by which `tools/distance/add-patch.py` and `shadow-patch.py` find that line and the call of `desugarComponents` are unchanged.

**What is left open.** The kinds in `OPEN` (section 4). Each has a comment with its cause in the code, and piece 13 takes them out one by one (section 6). **Piece 13 is designed only.** Its pieces were compiled and counted as a prototype, and section 6 says what that showed.

**For whoever adds a kind of node, or a phase that writes nodes.** The walk asks every expression for a type without being told. A new node whose type must fit its parts needs one method in `TreeCheck`, as piece 7's and piece 12's nodes will.

## 2. What each node holds

A rule is asked of a *kind*: the class of the node, with the part that the rule looks at, as `If.arm`. `TreeCheck.Rule` holds the ten rules, with the words of the refusal.

| rule | asked of | what holds |
|---|---|---|
| GONE | every node | no node is left that a phase before replaces. After the check: the kinds that `Fortress.ast` marks `OutAfterTypeChecking` (`Juxt`, `MathPrimary`, `MathItem`, `AmbiguousMultifixOpExpr`, `ArrayType`, `MatrixType`, an inference variable). After the desugaring also `DummyExpr`, and `CaseExpr`, `AsExpr`, `CoercionInvocation` and `FieldRef` where the switch of their desugaring is on (`Shell`) |
| TYPED | every expression, a variable's binding, a parameter, a function's result | it has a type |
| SOLVED | every type that a node holds, those of the candidates of an overloaded name included | no inference variable, no unknown type, no abbreviation |
| BOUND | the same | it names only static parameters that are in scope where it stands, or that the checker opened |
| NORMAL | every type but those of the candidates | it is what `analyzer.normalize` gives. An overloaded function as a value has the types of all its declarations, unreduced, since the code generator reads one by one how many arguments they take (`overloadedValueArity`) |
| INSTANCE | the type of every expression, and of the chosen declaration of a method call and a field | it has no static parameters of its own: they have been given their arguments |
| ARGUED | a function that is named and not called | each of its declarations takes as many static arguments as are written |
| CLOSED | a type as a static argument | it names no type that the checker opened, as `E#22`: there is no class of it at the run |
| CHOSEN | a reference, an operator, a method call, a field read, a field assigned to | it holds the type of the declaration that the checker chose, its schema where there are static arguments, and, for a reference and an operator, the declaration itself (`FnRef.declaration`) |
| FITS | the nodes that have parts | the table below |

What FITS asks, by kind of node:

- **A name.** `VarRef.binding`: its type is its binding's. The name of a typecase clause or of a pattern may have a type below its binding's, and a call of a variable that holds an overloaded function names the one arrow that it takes.
- **A node that passes on a value** has that value's type: `Block`, `Do` with one front, `LocalVarDecl`, `LetFn`, `AtomicExpr`, `TryAtomicExpr`. A value of type `Bottom` leaves the type free.
- **A node of arms** has a type that every arm is below: `If`, `Typecase`, `CaseExpr`, `Try`, `Label`. The value of an `exit` is below its label's type.
- **A node without a value** has type `()`: `While`, `Assignment`, an `if` without `else`, a `do … also`.
- **A condition** is `Boolean`: `If.test`, `While.test`.
- **A binding** takes a value below its type: `LocalVarDecl.value`, `VarDecl.value`, `Assignment.value`. `FieldRef.setter`: a field assigned to holds its setter, whose domain takes the field's type.
- **A function.** `FnDecl.body` is below the result. `FnExpr` has an arrow type whose domain is its parameters' types and whose range is above its body's.
- **A call** (`_RewriteFnApp`, `OpExpr`, `MethodInvocation`, `FieldRef`): the function has an arrow type, the argument is below its domain, and the call's type is the range or below it. `_RewriteFnApp.operator`: an operator is applied by an `OpExpr` and by nothing else.
- **A tuple** has the tuple of its parts' types, or a tuple type above it: among the results of a join, a written tuple has the join's type (`Functionals.joinInto`). **An ascription** has the ascribed type, and its value is below it. The literals `()`, `true` and `false` have their types.

**What the check does not ask.** It asks nothing of a type that broke an earlier rule, so one defect is told once. It does not ask an api, whose declarations have no bodies, for more than GONE. It does not enter a grammar, whose templates are checked where they expand. It cannot see a type that is well formed and wrong in the same way at every node.

**The refusal.** A node of a kind that is not open stops the compile with a `CompilerBug` at the node's place, and at most ten lines. The compile of `Library/SetClosure.fss` against the one library died with a `ClassCastException` before (R-1479), and says now:

    …/Library/SetClosure.fss:56:3-31:
    A defect of the compiler, found in the tree that the type check left:
            …/Library/SetClosure.fss:56:3-31: Juxt should be gone

## 3. The count

`explorations/coordinator/tools/tree-check/run.sh OUT SCRATCH` makes it, in less than half an hour, and `table.py OUT` writes the tables. They are whole in [`COUNT.md`](COUNT.md): one by rule and kind, and one by the code that wrote the node, each by library and phase. It was made on the merged tree: the prelude's at `c7a95b408`, and the one library's at `a31b3be60`, after which the check lost two lines, for a `For` and for a subscript as an assignment's place, which no tree of the count held.

| | prelude | the one library |
|---|---|---|
| sources: the library's components, the programs that the `.test` files of the compiled suites name, the interpreter's programs that the gate compiles, and, with the one library, the three model programs with their quick checks | 1251 | 985 |
| compiled | 639 | 866 |
| refused by the compiler, as their tests expect | 546 | 101 |
| stopped with an exception of the compiler, as their tests expect or at the base too | 66 | 18 |
| trees asked after the check, after the desugaring | 719, 726 | 941, 947 |

The check gave 5.7 million answers. It asked 390 pairs of a rule and a kind, and 375 of them hold at every node. Those are refused now. The 15 others are open. What breaks a rule, by its cause in section 4:

| cause | rule and kind | prelude: checked, desugared | one library: checked, desugared |
|---|---|---|---|
| 1 | TYPED Block, a local declaration's body | 2047, 2048 | 4264, 4236 |
| 2 | TYPED TupleExpr, the values of a tuple binding | 40, 38 | 89, 89 |
| 3 | TYPED Block, a coerced tuple's parts | 0, 5 | 0, 14 |
| 1 to 3, copied | TYPED Block and TupleExpr, made again from such a node | 0, 15 | 0, 34 |
| 4 | TYPED VarRef, a getter's body | 0, 415 | 0, 660 |
| 5 | INSTANCE OpRef, TYPED VarRef, TYPED `_RewriteFnApp`, FITS `_RewriteFnApp.function` and `.operator`, all of `case` | 14, 24 | 12, 10 |
| 6 | GONE AsExpr, FITS Block | 0, 3 | 0, 3 |
| 7 | FITS Block, an arm that keeps its own type | 2, 2 | 0, 0 |
| 8 | NORMAL TupleExpr | 1, 1 | 0, 0 |
| 9 | NORMAL VarRef and Block, a typecase clause's name | 4, 4 | 0, 0 |
| 10 | INSTANCE FnRef | 1, 1 | 3, 3 |
| 11 | CHOSEN `FnRef.declaration`, every coercion's reference | 5829, 5470 | 11217, 10271 |
| 12 | CLOSED `FnRef.argument` | 3, 3 | 5, 5 |

**What a rule about boxes would meet.** Causes 6 and 7 are the ones to repair before it: a block says a type that other values have too, and the value in it says `ZZ32`. So the number would stand in one form where the block promises the other. Causes 1 to 4 leave a node without a type, in every program. The code generator stops at a missing type in some places ('Missing type information for'), and in others leaves out the cast or the conversion that the type would ask for (`castToTypeBelow`, `convertNumber`), without a word. No program of the count goes wrong by it today.

**Beyond the count's programs.** The rules that are refused were also asked of 1975 further programs against the one library: the rest of `ProjectFortress/tests/`, `SpecData`, `demos`, `test_library` and `Library/`, and the programs under `explorations/`. 844 compiled, 966 were refused and 165 stopped with an exception. Four met a refused rule, and all four stopped at the base too:

- `Library/SetClosure.fss`, R-1479's program.
- `ProjectFortress/tests/generatorTest.fss` and `objectCC_shadowTest.fss`, whose local function or method the checker leaves unchecked (R-1481).
- `SpecData/examples/basic/LexStr.Words.fss`, an overloaded function as a value, for which the rule NORMAL was too narrow. The rule is repaired, and the count above has the repaired one.

**Kinds that no tree held:** `Accumulator`, `AmbiguousMultifixOpExpr`, `ArrayComprehension`, `ChainExpr`, `For`, `Juxt`, `MathPrimary`, `Spawn`, `SubscriptExpr`, `_RewriteFnRef` and the two `_RewriteObjectExpr`s. Phases before the check replace most of them. A `spawn` stops in the checker in both libraries. The walk asks all of them for a type if one ever comes.

## 4. The causes, and what repairs each

Each line of `OPEN` has one of these causes. "Prototype" says what the change of section 6 did to the count.

| # | the code that writes the node | what it writes | what it should write | how hard |
|---|---|---|---|---|
| 1 | `impls/Decls.scala:72` (`checkLetBody`) | the block of a local declaration's body, without a type, though the line returns the type beside it | the block with that type (`EF.makeBlock` takes one) | one line; prototype: gone |
| 2 | `impls/Decls.scala:398` | the tuple of the values of `(a, b) = (x, y)`, without a type | the tuple type of the values' types | two lines; prototype: gone |
| 3 | `compiler/desugarer/TempVarDecl.scala:41-50` | the block that binds a coerced tuple's parts to names: the declaration gets its type, its block none | both, by the factory that takes them | three lines; prototype: gone |
| 4 | `compiler/desugarer/DesugaringVisitor.java:216` (`makeGetter`) | the getter's body, the field's name without a type | the name at the field's type | one line; prototype: gone |
| 5 | `compiler/desugarer/CaseExprDesugarer.java:46-101` | an operator applied as a function (`_RewriteFnApp`), which the checker then takes for a function's reference and leaves with every declaration, the general `=` with its static parameters among them; a second check whose errors nobody reads; arms at the desugarer's place | what a program writes: an `OpExpr`, at the clause's place, checked once | the case rewrite of section 6, about 30 lines in place of 150; prototype: gone |
| 6 | `compiler/desugarer/TypeAscriptionDesugarer.java` | the value in place of the ascription, at its own type, which can be below the ascribed one, inside a node that has the ascribed one; and an ascription that stands inside another stays | nothing: the ascription goes on to the code generator | `CodeGen.forAsExpr`, one line; section 6, decision 6; prototype: gone |
| 7 | `impls/Functionals.scala:1600-1631` (`joinInto`) | each block, `do`, `atomic` and local declaration of an arm at the type of all arms together, though the value in it keeps its own where nothing converts it | the type of the value that it passes on | seven words; prototype: gone |
| 8 | `impls/Misc.scala:556` | the tuple type of parts of which one gives no value, `(Bottom, ZZ32)` | `analyzer.normalize` of it, which is `Bottom` | one word; prototype: gone |
| 9 | `impls/Misc.scala:268-273` (`met`) | a typecase clause's name at an intersection of which one member lies above another, or at that of the clause and a conditional's union | the normal form | it waits for R-367: the normal form of the second is a union, and the checker cannot call a method on a union (`impls/Common.scala:77`). The prototype tried it, and `TypecaseClauseNameAboveSelector` stopped there |
| 10 | `impls/Functionals.scala:2248` | a reference that is no call and has no static arguments, at the type of its declarations as they are written, a generic one's with its static parameters: a generic function where no arrow type is expected (R-1012), a functional method named in its own generic trait (R-1013), and a plain declaration beside a generic one, as `each(signum, a)` in C5's `ArrayAlgebra.fss:25` | the type of the declarations that need no static argument, and a static error where there is none; inside its trait, a functional method's type at the trait's parameters | about fifteen lines and the message; section 6, decision 8. Not in the prototype |
| 11 | `useful/STypesUtil.scala:1626` (`rewriteApplicand`), called by `CoercionOracle.scala:515` | the reference of every coercion without its declaration: the list of the declarations is emptied for a coercion | the declaration that was chosen, under the coercion's own name | `Nil` becomes `bestOverloading.toList`, and the oracle names each candidate `coerce` with the api of its type (`makeCoercionId`), at the span of its declaration. With the first alone, the code generator called the coercion in the program's own component (`NoSuchMethodError … CaseInCase.coerce…natural`). 8 lines come and 34 go; prototype: gone |
| 12 | `useful/STypesUtil.scala:1648`, from the trait's `where` clause that `KindEnv` opens | a static argument `E#22`, a type that no value names at the run, given to a generic function | the argument read off the value, as an opened size is (`CodeGen.openedSizeCall`) | a rung of its own: R-1430. Not in piece 13 |

Two things that the review expected are otherwise in the code:

- **A typecase's workaround was not in `castToTypeBelow` but in the function that it asks**, `heldAboveDeclared`, whose union branch is gone. The other place that looks at a `UnionType`, near `receiverType`, is F-639's and serves a conditional's union, so it stays.
- **Piece 13 does not refuse every kind.** Causes 9 and 12 stay open after it, each with its ledger row.

## 5. The evidence

**The test that was seen to fail.** `compiler_tests/TypecaseJoinOfArmsRun`, through the harness on the base: `FAILURES!!! Tests run: 2, Failures: 2`, with

    TypecaseJoinOfArmsRun.fss:40:5-20:
        Right-hand side has type OR((ZZ32, String),BottomType), but left-hand side is a tuple of 2 variables.

It passes now. The base refuses or dies on each of its other shapes too: a function that a typecase answers and that is called (`not applicable to an argument of type (OR(BottomType,ZZ32->ZZ32), NaturalNumeral…)`), and a method called on a typecase whose arms are an animal and a dog (`You should be able to call methods on this type,OR(Animal,Dog)but this is not yet implemented.`).

**The tests of the check itself.** `TreeCheckJUTest` makes small trees by hand and breaks one node in each: 16 tests, all pass (`ant testOnly -DtestPattern=TreeCheckJUTest`). No Fortress program can observe the check, since a program that meets it has met a defect of the compiler.

**The tests of what the change touches**, on the committed code: every `.test` file that names a program with a `typecase`, 118 of `compiler_tests` (296 tests), 45 of `one_library_tests` (`OK (93 tests)`) and one of `library_tests` (`OK (2 tests)`), and fourteen more that use a conditional's union, a self type or an overloaded function as a value. One failed, `XXXTypecaseNameTupleBranches`: it expected two refusals, and the change cures the first. The repaired pair of tests passes (section 1). `library-build.sh`: both libraries compile with the check that refuses.

**The class files.** The byte oracle against `edd573470`'s build: `TOTAL jars 339, entries 33994, classes 26367, jars differing 6`, `FLIPS 52, caught 52`. The six are one jar in six caches folders, `RangeInternals`, with the same 12 classes in each. They are the closures of the six `FORWARD_CMP`s whose body is a typecase (`Library/RangeInternals.fss:747`, `:806`, `:859`, `:927`, `:987`, `:1040`), and the classes of the ranges that make them. `javap` shows one difference in all 12, the name of the closure's result:

    before  Union⟦Union⟦EqualTo,GreaterThan⟧,java|lang|Object,Unordered,Union⟦LessThan,Unordered⟧,GreaterThan⟧
    now     Union⟦EqualTo,GreaterThan,LessThan,Unordered⟧

and, in the classes of the ranges, the same four in another order. The old name shows the raw union that the typecase had. No instruction differs, so no cast of a typecase's arm came or went in the two libraries and the model programs.

**R-1472 and R-1562**, which die in the same methods, die as they did. The class check gives the same lines for both sides, `new: none` for the one library, the prelude, the atomic programs and the three model programs, and also for the run of `TypecaseJoinOfArmsRun`.

**The checker over the library** (`checker-count/run.sh`): `#total 0`, `#crash none`.

**Further programs by a skeptic.** Section 3 says what 1975 programs outside the count showed. Two programs more, one for each library, hold an assignment to a tuple of fields, `label` and `exit` from inside a typecase, `try` with `throw`, `also`, `atomic`, setters, a pattern in a typecase, varargs, a comprehension with a filter, a chain of comparisons and an `asif`. Both compile and print what they should.

## 6. The design of piece 13

**What it makes true.** The checker writes a `case` once, as the tests that a program could have written, so nothing is checked a second time and no checker outlives its phase. Every node keeps the rules of section 2, except the two causes that belong to other rows (9 and 12 of section 4).

Each decision, with what was left:

1. **The checker rewrites the `case` where it checks it**, in `Functionals.checkExprFunctionals`, in place of its `SCaseExpr` clause. The choice of `=` or `∈` needs the types of the condition and of the guard, which only the checker has. Left: a rewrite before the check, which cannot choose the operator (the team's attempt, commented out in `PreTypeCheckDesugaringVisitor.java:590-640`); a rewrite after it that writes every type itself, which would need the dispatch of `=` and the join of the arms a second time.
2. **The shape is a program's own.** The condition's value is bound to a fresh name (`makeFreshName`, as the checker's other rewrites do), and one `if` has a clause for each guard, with the test `OpExpr(op, name, guard)` at the guard's place:

        case e of g1 => b1; g2 => b2; else => b end
        do  c = e;  if c = g1 then b1 elif c ∈ g2 then b2 else b end  end

   The whole is checked as any expression is, with the type that the place expects. So the arms convert their numerals as an `if`'s do, and the refusals stand at the clauses' own places. The condition's value is there before the first guard is evaluated. The specification has the two in separate implicit threads, and one after the other is one of their orders, today's too. Left: nested `if`s, as today, which give one block more for each clause.
3. **The operator** is the case's own where it has one. Else it is `∈` for a guard that is a `Contains` and a condition that is none, else `=`, the rule that stands in `checkFunctional` today, moved as it is. R-480 widens that rule later, in the same place. The guards and the condition are checked beforehand for their types alone, only where no operator is written, and by the checker that reports nothing (`makeTryChecker`), so that a wrong guard is refused once, in its test.
4. **No clause matches:** the last arm is `throw MatchFailure`, as today.
5. **`case most`** (an extremum) keeps its `CaseExpr` node and its 'Not yet implemented'. It is R-482's work. Its node reaches no later phase, so the check refuses a `CaseExpr` after the type check too (GONE at CHECKED).
6. **An ascription goes on to the code generator.** `TypeAscriptionDesugarer` goes, and `CodeGen.forAsExpr` writes the value. The node is then the one place where a value stands at a wider type than its own, which is where the unboxing rungs can change a number's form. The class files do not change today. Left: a block at the ascribed type around the value, which says the same with a node that means something else.
7. **The declaration in a coercion's reference** (cause 11) is the chosen one alone, under the name by which the code generator calls it: `coerce` with the api of the type that it makes. Its span is the declaration's, since the order of the candidates reads it (`DeclarationChoice.scala:289`). Left: the declaration's own name, which has no api, so that the call goes to the wrong class.
8. **A reference that is no call has the type of its declarations that need no static argument.** A generic declaration beside a plain one, as `signum` in `each(signum, a)`, stays among the reference's declarations and leaves its type. Where every declaration is generic and no arrow type is expected, the reference is a static error (R-1012), as the specification's section "The Static Arguments of a Call" says. The error stands at the reference, for a value and not for a call's function, which has a path of its own (`checkApplicand`). Its words are those of the refusal at a call of such a variable today: "a reference to a generic function takes its static arguments from the arrow type that receives it …" (`Functionals.scala:1052`). That refusal goes, since no such value is left, and the expected text of `GenericFunctionAsValueUntypedCompiled.test` moves to the binding's line. R-1010 closes with it. Inside its own trait, a functional method's reference drops the trait's static parameters from its type, since they are in scope there.
9. **`CaseClause.op` goes** from `Fortress.ast`, since nobody writes it any more. The interpreter does not read it.
10. **Walk keeps `Evaluator.forCaseExpr`.** It runs the unchecked tree until the switch-over, and after it the checker's rewrite reaches walk too.

**The prototype.** `evidence/piece-13-prototype.patch` holds decisions 1 to 7 and causes 1 to 8 and 11, on this branch. It shows that the design holds, and it is no finished piece: it leaves the old code beside the new. It was counted over 80 sources of the prelude, the ones in which the count found a cause and the programs with a `case`, a `typecase` or an ascription, and over 40 of the one library, its fourteen components among them:

- What it leaves is causes 9, 10 and 12, and nothing else.
- `Library/Tuple.fss` (R-1480) and `CaseOfTwoTypes.fss` (R-1690) compile, and the second prints `1`, as walk does. `CaseInCase.fss`, `AscriptionInAscription.fss`, `Compiled9.t` and `Compiled9.u` compile too. `CaseShapes.fss` prints what walk prints: an operator of its own, a condition with an effect that is run once, arms of two types, numerals in arms, `MatchFailure`.
- The class files of the one library's fourteen components are the same, but for one class, `RangeInternals$ExtentScalarRange`, whose `case` (`Library/RangeInternals.fss:459`) is written the new way.
- `Compiled9.ai.fss`, which has a guard that `=` does not take, is refused at the guard, where the compile died with a `ClassCastException`. That closes R-1691, as the specification asks ("It is a static error if the specified operator is not defined for these types"). `AfterTypeChecking.test` lists the program among those that pass the type check, so the rung takes it out of that list and gives it a test of its refusal. A wrong guard brings a second line, 'Filter expressions in generator clauses must have type Boolean', as the wrong test of an `if` does today.
- Every other source ends as before.

**Its size.** About 70 lines come and 290 go, tests apart: the prototype's 57 lines, some fifteen for decision 8; 130 lines of the two desugarers, 65 of the old `SCaseExpr` clause, 27 of the coercion oracle, some 60 of the map of checkers and of the clauses for a checked `CaseExpr`. It is one rung, with these tests: `CaseShapes`, `CaseInCase`, `AscriptionInAscription` and `GenericReferenceAtAny` beside this report, `Tuple.fss` in `OneLibraryComponents`' manner, and one program for each of decisions 2, 3, 4 and 8. The class files are the proof that nothing else changed.

**What goes with it.** `CaseExprDesugarer.java` and `TypeAscriptionDesugarer.java`; the map of checkers, in `AnalyzeResult` (the field, a constructor and `typeCheckers()`), `TypeCheckPhase.java:58`, `DesugarPhase.java:51`, `Desugarer.java:100-106` and `StaticChecker.java:99-160`; the clauses for a checked `CaseExpr` in `Functionals.resultLeaves`, `joinInto`, `CoercionOracle.outOfRangeAt` and `TypeWellFormedChecker.scala:486`, after a look that each reads only checked trees; 19 of the 25 lines of `OPEN`. The switch `compiledExprDesugaring` of `Shell` stays, since `PreTypeCheckDesugarer` reads it too. Two tools name what goes: the anchor of `tools/distance/shadow-patch.py` on `desugarComponents`, whose edit then has no purpose, and `tools/checker-count/shadow-src/…/StaticChecker.java`, a copy.

**Its order.** After piece 1, which owns `StaticChecker.java`. It goes beside piece 2: the prototype's patch applies on the merge of this branch with `probe/entry` (`aa35f09d9`), but for its one line in `DesugaringVisitor.makeGetter`, around which `probe/entry` wrote the end of the method anew. With R-1012's static error (decision 8) as its last commit. That and R-1691's are the two refusals that are new.

## 7. The ledger rows

| row | what the check says today | what closes it |
|---|---|---|
| R-1479 | **Closed by this branch.** The check that no intermediate node is left names each node and its place, and dies no more | `TreeCheckJUTest.testANodeOfTheSourceThatTheTypeCheckLeft` |
| R-1012 | It is counted at the reference: `INSTANCE FnRef … Box[\F\]->ZZ32` at `GenericReferenceAtAny.fss:8:15-18`. It is not refused, since a functional method of a generic trait, named inside it, breaks the same rule and has its test (R-1013), and so does one reference of C5's `ArrayAlgebra.fss:25`. The program still compiles and dies at the run | piece 13, decision 8 |
| R-1430 | Nothing at the program's own `\|\|`, whose tree is right. It is counted where `List` is compiled: `CLOSED FnRef.argument` at `Library/List.fss:88:40-41`, for `E#22`, `E#23` and `OR(E#22,E#23)`. Not refused, or `List` would not compile | its own rung: the argument read off the value at the run, as an opened size is |
| R-1489 | **Nothing: its tree is right.** The reference holds both declarations, and each takes the one static argument (ARGUED), as in `GenericNameWithArgument.fss`. The review expected a report at the line. The defect is the code generator's, which writes the call without giving the arguments; `probe/entry` has repaired it (its test `OverloadedGenericFnValue`) | `probe/entry` |
| R-1480 | After the check, the two operators of the `case` in `Library/Tuple.fss:31` are references without static arguments (`INSTANCE OpRef`). The compile then stops as the row says, in the desugarer's second check, before the check can look again | piece 13: no second check. The prototype compiles it |
| R-1690 | After the desugaring, `_RewriteFnApp.operator`: the operator `=` is applied as a function (`CaseOfTwoTypes.fss:5`). Not refused, since other `case`s break the rule in the same way and run. The code generator still stops | piece 13: the test is an `OpExpr`, as in `if x = n`. With the prototype the program prints `1`, as walk does |

R-1691 is seen too: a `case` whose guard `=` does not take leaves broken nodes of four open kinds after the desugaring (`Compiled9.ai.fss`). Piece 13 closes it.

R-1481 is the reason for R-1479's node. The checker leaves a recursive local function unchecked and says nothing, and the refusal now names each node in it. Two programs of `ProjectFortress/tests/` have it too, which the row does not name: `generatorTest.fss:28` (a local function with a loop inside another) and `objectCC_shadowTest.fss:90`. Both died before.

## 8. When `probe/entry` is merged too

`probe/entry` (at `aa35f09d9`) gives `FieldRef` and `MethodInvocation` one field, `Option<Overloading> getOverloading()`, in place of the type and the schema of the chosen declaration. The two branches merge without a conflict. The merged tree then does not compile, on three lines of `TreeCheck.java`, so nobody can forget the switch. Replace the three by these:

    private static Option<Type> choice(FieldRef that) { return typeOf(that.getOverloading()); }
    private static Option<Type> choice(MethodInvocation that) { return typeOf(that.getOverloading()); }
    private static Option<Type> schema(MethodInvocation that) {
        return that.getOverloading().isNone() ? Option.<Type>none() : (Option) that.getOverloading().unwrap().getSchema();
    }
    private static Option<Type> typeOf(Option<Overloading> o) {
        return o.isNone() ? Option.<Type>none() : (Option) o.unwrap().getType();
    }

With them the rule CHOSEN says of each field read, method call and setter that it holds its declaration, since `choice` is none where the declaration is missing. No line of `OPEN` changes.

**This was done once**, on a merge of the two branches that was built and not committed. The count over both libraries' sources ends with `Broken and refused: none` and `Listed as open and not found broken: none`. All 5,045 field reads and assignments after the check, and all 12,297 method calls of the two phases, the getters' calls among them, hold their declaration. The tests that `probe/entry` turned from expected failures into tests that pass keep the kind `INSTANCE FnRef` open: `FunctionalMethodValueGenericTraitCompiled` (R-1013) runs, though the type of its reference still names the trait's parameter.

## 9. For the record

**Row that closes:** R-1479, by the commits of this branch (section 7).

**Draft rows** (no numbers; each run on `edd573470`'s build and seen):

| # | claim | status | class | spec citation | reproducer | found by | notes / workaround |
|---|---|---|---|---|---|---|---|
| ? | on the compiled path a `case` inside a `case`, in an arm or as its condition, stops the code generator, 'Can't compile CaseExpr'; walk runs it | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/expressions/case.tex`, "Case Expressions" | `explorations/perf-probes/tree-check/programs/CaseInCase.fss` | probe tree-check | siblings: R-1480, R-1690. At edd573470. `CaseExprDesugarer.forCaseExpr` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/CaseExprDesugarer.java:86-101`) rewrites the outer `case` and does not go into its parts. Workaround: bind the inner `case` in a function of its own. The rewrite in the checker (`explorations/perf-probes/tree-check/REPORT.md`, section 6) cures it. |
| ? | on the compiled path an ascription inside an ascription stops the code generator, `(x typed ZZ32) typed Object`: 'Can't compile AsExpr'; walk runs it | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/expressions/type-annotation.tex`, "Type Ascription" | `explorations/perf-probes/tree-check/programs/AscriptionInAscription.fss` | probe tree-check | siblings: R-392. At edd573470. `TypeAscriptionDesugarer.forAsExpr` answers the inner expression without going into it. `AfterTypeChecking.test` type checks two such programs, `Compiled9.t` and `Compiled9.u`, and compiles neither. Workaround: bind the inner value to a variable. |

**Corrections:**

- **R-1489**, its class and claim stay; add that the checked tree is right, so that no check of the tree reports it.
- **R-1481**, add: `ProjectFortress/tests/generatorTest.fss:28` and `objectCC_shadowTest.fss:90` show the same, a local function or a method of an object expression that the checker leaves unchecked without a word. Since this branch, the compile names the nodes.
- **R-1690** says 'walk gives 2'. Under walk its program `CaseOfTwoTypes.fss` prints `1` today, `which(3.0, 3)`.
- **F-377**, "at each arm of a conditional, a `case` expression or a `try`, at the conditional's type": a `typecase` belongs in this list now, and its last words, "also where the value is a typecase one of whose arms has self's type", go. Each arm is cast to the typecase's type where it is left, not where the value is used.
- **The review** (`cleanup-batch-candidates-2026-12-24.md`): piece 6 says that R-1012, R-1430 and R-1489 "would be reported at the line". Today the first two are counted and not refused, and the third has a right tree. Piece 13 says that the check then "refuses every kind"; two causes stay, R-367's and R-1430's.

**For FACTS**, one fact:

- *After the type check and after the desugaring, `TreeCheck` asks every node of a component's tree for what the later phases read, and stops the compile at a node that breaks a rule, unless its kind is in `TreeCheck.OPEN`.* Limits: the compiled path alone, since walk checks no types; an api is asked only for left nodes; a type that is wrong and well formed at every node passes. What a worker would get wrong without it: that a node's type may be missing or raw, and needs a guard where it is read. Evidence: `TreeCheckJUTest`, sixteen trees; the count of section 3. Detail: section 2.

**Rules for the skills** (`references/compiler.md`):

- A phase that makes a node gives it a type. `ExprFactory`'s short factories (`makeBlock(span, exprs)`, `makeTupleExpr(span, exprs)`, `makeVarRef(span, id)`) leave it out, and four of the causes are calls of them.
- A new kind of node whose type must fit its parts gets a method in `TreeCheck`.
- 'A defect of the compiler, found in the tree that the type check left' names the phase before it. Look there for the code that wrote the node, not in the code generator. `tools/tree-check/run.sh OUT SCRATCH one P.fss` names the line that made each node.
- Whoever repairs a cause takes its lines out of `OPEN`, and runs the count, which says at its end which lines of `OPEN` no node needs.
- The distance stage's tolerant mode sends trees with refused parts on to the desugarer, so its copy of `DesugarPhase` leaves the tree check out (`tools/distance/shadow-patch.py`).

**Commands:** `explorations/coordinator/tools/tree-check/run.sh OUT SCRATCH` makes the count, and `table.py OUT` the tables of `COUNT.md`. `run.sh OUT SCRATCH one P.fss` counts the one library's components and `P.fss` alone.

## 10. Decisions

Taken, none of them covered by a decision of the curator:

1. **An overloaded function as a value keeps the types of all its declarations.** The normal form would drop one that another covers, and the code generator counts the arguments of each. Left: to normalize it and give the code generator the list in another field, which is `probe/entry`'s ground.
2. **Static arguments on a name of several generic declarations are right** where each takes them. Left: to refuse them, which would have reported R-1489 at the line, for a program that the specification allows.
3. **The refusal is a `CompilerBug` with a place**, and not an error of the program. It names at most ten nodes.
4. **The check runs in every compile** and not only at the gate, since the unboxing rules need it in every compile. In walk it does not run. Of the samples of the compiler's stack, taken each 20 ms in a cold JVM on a busy machine, 36 of 1732 stood in the check while `CompilerBuiltin` compiled and 3 of 614 while `CompilerAlgebra` did. That is a share and no timing.
5. **The open kinds are a list in the code**, with the cause of each, and not a file. The one who repairs a cause edits the same place, and the compiler reads no table at a compile.
6. **The count is a tool and no stage of the gate.** Every compile of the gate asks the same questions and refuses. The count is worth a run after a change of `OPEN`.

Not taken, for the curator: none.

