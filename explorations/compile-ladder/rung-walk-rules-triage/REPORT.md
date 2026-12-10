# Climb batch 39d, rung H: walk's rules that the triage settled, and an array literal's written element type

<!-- Rung H of climb batch 39d (run 4 of CLIMB-BATCH-39.md): walk builds the review-queue triage's answers on an if clause of a Maybe, exits through a catch and out of a label's evaluation, an abstract declaration selected by type assumption, an implemented method's left-out types and a number type as a value, and reads an array literal's written element type. -->

- problem: the review queue's triage, items 599, 422, 551, 631 and 562 (`explorations/reviews/review-queue-triage-2026-12-08.md:37`, `:38`, `:39`, `:49`, `:60`), and R-12 from run 2's landing (`explorations/fortress-gap-ledger.md:46`)
- spec: `Specification/basic/expressions/if.tex:54`; `Specification/basic/expressions/label.tex:39-78`; `Specification/basic/expressions/type-annotation.tex:45-53`; `Specification/basic/objects.tex:212-217`; `Specification/basic/expressions/aggregate.tex:27`; for the method's types, `Specification-1.0-frozen/basic/traits.tex:536-544` and `Specification-1.0-frozen/basic/objects.tex:224-231`
- precedent: an evaluation's identity as `CodeGen.forLabel` gives it (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:2539`); a literal built at an element type by `LHSEvaluator.libraryArrayAt` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java:195`); an abstract method's match as `Constructor.definedBelow` reads it (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:569`), with the rule of rung C's `ApiTypeExtractor.fromImplemented` (branch `wip/rung-checker-declarations-triage`, 4408f489b4); the number type's message as rung C's checker gives it (same branch, a077da99ef)
- deviation: an exit is bound to its label's evaluation through the environment, under a name no program can write (`$label NAME`), where the compiled path captures a local variable, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:522-551`
- deviation: a number type's name is bound to a marker value that `forVarRef` refuses, not left unbound, so that the load's forcing of each singleton still finds a value, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildEnvironments.java:535-600`
- deviation: an array literal with any static arguments other than one type is refused, where the team's checker asks the whole list of the array type's static arguments, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:1049-1051`
- historical: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/MethodClosure.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildEnvironments.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildNativeEnvironment.java`, `ProjectFortress/tests/maybeTest.fss`, `ProjectFortress/tests/naturalsTest.fss`

One launch worked this rung. The worktree was seeded from `/home/user/fortress-base39d` (exit 0) and every build after it was this rung's own.

## 1. What changed and why, row by row

Each row has its commit on `wip/rung-walk-rules-triage`, in the section's order.

1. **R-746, an if clause of a Maybe** (3a4efb023a). `Evaluator.ifValue` took a value whose type is named `Just` of a trait named `Maybe` as true and `Nothing` as false; a clause without a binding "must be an expression of type Boolean" (`if.tex:54`), and a `Maybe` is tested by a binding. `maybeType` goes; any non-`Boolean` clause is refused, 'If clause did not return boolean'. The team's `maybeTest.fss` and `naturalsTest.fss`, lines 21-22, are respelled (section 6).
2. **R-1040, an exit through a catch** (ed8d068f7c). `Evaluator.tryValue` caught an exit as the library's object `LabelException` and offered it to the catch clauses. Each evaluation of a label block is now a `LabelEvaluation`, bound in its body's environment under `$label NAME` (and `$label ` for the innermost), running while its body runs. `forExit` looks it up in its own environment, where a function or an object made in the body finds the evaluation in which it was made, and throws `ExitTo`, a `NamedLabelException` that carries the evaluation, while that evaluation runs; `tryValue` no longer catches an exit, so only its finally clause runs on the exit's way (`label.tex:39-78`). An exit whose evaluation has completed, or that finds none, throws the library's `LabelException` as a Fortress exception (`FortressError`), which a catch clause may take and which, as an exception, discards an enclosing atomic block's writes (`FortressTaskRunner.doItOnce` commits only on a `LabelException` of Java), as the triage's item 562 answers and rung E builds compiled.
3. **R-1042, a label's evaluation** (1c32814b23). `labelValue` took any exit of its label's name; it now takes only an `ExitTo` whose target is its own `LabelEvaluation`. The recursive `descend` of `compiler_tests/LabelEvaluationIdentityCompiled` gives 102 under walk too.
4. **R-941's walk half, an abstract declaration by type assumption** (b7161ff9c7). `tag(O asif S, "d" asif String)`, where the assumed types choose `S`'s abstract `tag`, stopped with an `InterpreterBug` in `MethodClosure.applyMethod`. A declaration without a body now raises a `ProgramError` at the call: 'The call selects the abstract declaration tag(self:S,s:FortressLibrary.String):FortressLibrary.String…, which has no body to run'. The `InterpreterBug` stays for any other closure without a body.
5. **R-405's method half under walk** (531224faff). Walk typed a left-out parameter `Any` (`EvalType.paramsToParameters`), so an object's `scaled(k, what)` did not define `Shape`'s abstract `scaled(k: ZZ32, what: String)`: a plain object was refused at load and a generic one stopped at its first call on the abstract declaration. `Constructor.finishInitializing` now makes again each own method without static parameters that leaves out a parameter type other than `self`'s, where exactly one abstract declaration among those the object inherits (same name, self position and arity, no static parameters) has the method's type at each parameter the method types: the new closure takes that declaration's types at the left-out positions (`typedFromImplemented`), and replaces the old one in the object's method table. The return type stays the method's own. This is rung C's rule on the compiled path. A method that implements nothing keeps `Any`. Probes on the final code: a functional method `f(self, x)` implementing `f(self, x: ZZ32)` answers `f(O, 4)` = 5; `Square(3).scaled("x", "y")` is now refused, 'got arg "x" of type String' for `k:ZZ32`; a Cons-like generic list appends.
6. **R-1082's walk half, a number type as a value** (be4650cc6b). `x: Object = ZZ32` bound the native constructor's zero (`glue/prim/ZZ32.java`, `makeNativeObject`). The site is the singleton binding of `BuildEnvironments.forObjectDecl1` (ZZ32, ZZ64, ZZ, NN64 and RR64 of `FortressLibrary`) and of `BuildNativeEnvironment.forObjectDecl1` (NN32 and RR32 of `FortressBuiltin`): each of the seven names is now bound to `BuildEnvironments.TypeOfManyValues`, the constructor still made and registered (F-395's order kept), and `Evaluator.forVarRef` refuses it, 'ZZ32 is a type of many values, not a value.', rung C's checker message. Neither file is named by rung C or E.
7. **R-12, an array literal's written element type** (f0d01153e3). `forArrayElements` read no static argument, so `a = [[\RR64\] 1 2 3]` was a `ZZ32` array with no error. The outermost literal with one type argument is now built by `LHSEvaluator.libraryArrayAt` at that element type, the code that builds a typed binding's literal; any other static arguments are refused. The fix stays in `forArrayElements` and the paste it builds: small.

Two more commits record defects that the work measured: the Boolean name as a value (df427423da, NEW-H-1) and the checker's refusal of the literal that R-12 now builds (53695240bd, NEW-H-2). Section 9 gives both.

## 2. The tests: failing on the base, passing after

All eight failing runs are one harness call on the base's code, before the first build of any edit (`harness-one 2026-12-10T04:08:09Z; tree 4fda056c14`). The call echoed, before the harness command:

    Expected failure: IfMaybeClauseRefusedWalk red: walk takes the Just as true and loads, so the key 'If clause did not return boolean' is not seen
    Expected failure: ExitThroughCatchWalk red: the catch of Exception takes the exit, 'FAIL' on leave(1), 101 for 1
    Expected failure: LabelEvaluationIdentityWalk red: 'FAIL', 104 =/= 102
    Expected failure: AsIfAbstractDeclarationRefusedWalk red: the load stops with the InterpreterBug 'has neither body nor def instanceof Method', not the key
    Expected failure: MethodTypesFromImplementedWalk red: refused at load, 'does not define an abstract method declared in type Shape'
    Expected failure: NumberTypeAsValueRefusedWalk red: walk loads and prints the ZZ32 zero, no refusal
    Expected failure: NumberTypeAsValueBuiltinRefusedWalk red: walk loads and prints the RR32 zero, no refusal
    Expected failure: ArrayLiteralStaticArgsWalk red: 'FAIL', the element's ilkName is ZZ32, not RR64

Command: `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/rung-walk-rules-triage/h-base` with the eight programs and their `.test` files. Its lines, each failing as expected:

    Object Square does not define an abstract method declared in type Shape:
    FAIL: J4/0:ZZ32 =/= J4/0:RR64; the first element is an RR64
    Refused at load, but did not satisfy load_exception_contains; expected
    selects the abstract declaration tag(self:S,s:
    ** bug! MethodClosure tag(self:S,s:FortressLibrary.String):FortressLibrary.String… has neither body nor def instanceof Method
    FAIL: a ZZ32: 101 =/= a ZZ32: 1; the label's value is the exit's
    FAIL: a ZZ32: 104 =/= a ZZ32: 102; the exit made at depth 2 and run at depth 0 leaves the evaluation at depth 2
    0.0
     Missing expected refusal at load
    then
     Missing expected refusal at load
    Tests run: 8,  Failures: 8,  Errors: 0

`ExitThroughCatchWalk` is `tests/XXXExitThroughCatchWalk.fss` promoted: renamed with `git mv` and its component line respelled before the failing run.

Passing, each after its row's build, through the same harness:

- R-746 (04:09:39Z, tree 3a4efb023a's code): `OK (6 tests)`, with `maybeTest`, `naturalsTest` and the three `IfClause*Walk` tests.
- R-1040 (04:11:20Z): `ExitThroughCatchWalk` ` OK (time = 424ms)`, `LabelTest`, `objectCC_label` and the label tests green, `LabelEvaluationIdentityWalk` still red as R-1042 left it: `Tests run: 16,  Failures: 1`.
- R-1042 (04:13:02Z): `OK (10 tests)`, the label and exit tests.
- R-941 (04:14:24Z): ` OK Saw expected refusal at load`, `OK (1 test)`.
- R-405 (04:16:39Z): `OK (1 test)`.
- R-1082 (04:19:15Z): both tests ` OK Saw expected refusal at load`, `OK (4 tests)` with `ResultBoundsRungB` and `BooleanOps`.
- R-12 (04:21:09Z and 04:21:31Z): `ArrayLiteralStaticArgsWalk` ` OK (time = 496ms)`, with the twelve `*ArrayLiteral*` tests and `explicitStaticArgsToAggregates`; the three refusal tests among them pass with their keys, `OK (3 tests)`.

The last run of every test of this rung is the whole track on the final code (section 4), after the last change of code.

## 3. Where each fix belongs, and the ways not taken

The places: the evaluator's `forIf`, `forTry`, `forLabel`, `forExit`, `forArrayElements` and `forVarRef` (`interpreter/evaluator/Evaluator.java`), the method closure (`values/MethodClosure.java`), the object's method table at construction (`values/Constructor.java`) and the singleton binding (`BuildEnvironments.java`, `BuildNativeEnvironment.java`), all under `interpreter/` (`explorations/coordinator/map/spec-to-implementation.md:244`, `:247`, `:250` give `Evaluator.forIf`, `forLabel`, `forExit` and `forTry` as walk's sites of `if`, `label`/`exit` and `try`). Walk turns off none of the desugarings that these nodes pass through, so no phase that both paths run is edited.

Precedents searched: walk had no evaluation identity; the compiled path's `CodeGen.forLabel` makes a new target per evaluation and captures it as an immutable local (F-373), which walk's environment gives in the same way to every closure and object expression made in the body. The typed binding's array literal (`LHSEvaluator.libraryArray`, `libraryArrayAt`, F-368) is the one way walk builds a literal at an element type. The abstract method's match follows `Constructor.definedBelow` and `overriddenBy` in the same file, and rung C's rule for the checker.

## 4. Whole suites

`ant testSystem`, once, on the final code (df427423da; the commit after it adds only a compiled test): `BUILD SUCCESSFUL`, `Total time: 3 minutes 54 seconds`; shards 256, 245, 244 and 250 tests, `Failures: 0, Errors: 0` each, 995 in all. The checker count and the distance were not run: every path this rung edits is under `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/`, `ProjectFortress/tests/` or `ProjectFortress/one_library_tests/` (STAGE_BLIND), as the brief's section says. The demos and microGPT's checks are the gather's and the commit stage's.

At one thread, run directly: `ExitThroughCatchWalk`, `LabelEvaluationIdentityWalk`, `ExitOutOfAtomicWalk`, `ExitOutOfTryAtomicWalk`, `LabelTest`, `objectCC_label` and rung E's late-exit program exit 0 with no 'fail'.

`fortress typecheck` with `FORTRESS_LIBRARY=one` on each plain test of this rung, with this build: `ExitThroughCatchWalk` and `LabelEvaluationIdentityWalk` pass; `MethodTypesFromImplementedWalk` is refused, 'Missing parameter type for k', which rung C's item 551 removes; `ArrayLiteralStaticArgsWalk` is refused, 'Explicit static arguments do not match the required arguments for Array1 ([T, nat b0, nat s0].)' (NEW-H-2, section 9); `IfMaybeClauseRefusedWalk` is refused, 'Filter expressions in generator clauses must have type Boolean'; the asif, number-type and Boolean programs are accepted by this branch's checker, which rung C's commits make refuse them. `maybeTest` and `naturalsTest`, walk tests, are refused by the checker at the respelled line 21, 'Could not check call to function __cond', since `fail` answers `Any` where the binding's body must be `()`, as at the team's own line 24, 'Non-last expression in a block has type Any'.

## 5. What the specification settles

`if.tex:54` settles R-746; `label.tex:39-78` settles R-1040 and R-1042 (an exit completes abruptly until its label takes it, only finally clauses run, the target is scoped statically) with the triage's item 562 for the late exit; `type-annotation.tex:45-53` makes the assumed type the call's dynamic type, so an abstract declaration has no body to run (item 422); `objects.tex:212-217` makes a singleton a sole object, which a type of many values is not (item 599); the Working Draft's two printed examples are the ground of item 551. `aggregate.tex:27` gives an array expression static arguments but no meaning: the batch's fork H1 reads one as the element type.

## 6. Points to report reached

- Each row's fix as made, by file and member: R-746 `Evaluator.ifValue` (and `maybeType` removed); R-1040 `Evaluator.forExit`, `labelValue`, `tryValue`, with `LabelEvaluation`, `ExitTo`, `labelKey`; R-1042 `Evaluator.labelValue`; R-941 `MethodClosure.applyMethod`; R-405 `Constructor.finishInitializing`, `typedFromImplemented`, `sameType`, `sameTypes`; R-1082 `BuildEnvironments.forObjectDecl1`, `TypeOfManyValues`, `NUMBER_TYPES`, `isBuiltinNumberType`, `BuildNativeEnvironment.forObjectDecl1`, `Evaluator.forVarRef`; R-12 `Evaluator.forArrayElements`.
- Each test, failing on the base and passing after: section 2. Promoted: `tests/XXXExitThroughCatchWalk.fss` to `tests/ExitThroughCatchWalk.fss` (component `ExitThroughCatchWalk`).
- No row turned out not to be small.
- Team lines respelled, the value each checks kept: `ProjectFortress/tests/maybeTest.fss:21` and `ProjectFortress/tests/naturalsTest.fss:21`, `if a then fail("Nothing holds in if") end` to `if r <- a then fail("Nothing holds in if") end`; `:22` of each, `if b then () else fail("b holds in if") end` to `if r <- b then () else fail("b holds in if") end`. No asserted value or pinned message of a test changed. An uncaught exit without a label now ends a run with 'FortressException: LabelException' in place of Shell's 'exit from nonexistent label block NAME'; the three `XXXlabelExit*` tests and `XXXExitWithoutEnclosingLabel`, which no key pins, stay expected failures.
- R-12's test on the base and after: red on the base, 'FAIL: J4/0:ZZ32 =/= J4/0:RR64; the first element is an RR64'; green after. The fix is small.
- Sentences of the specification made false: section 7.
- Open rows that cite an edited file beyond the section's: section 8.
- Files edited, for STAGE_BLIND: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java`, `.../values/MethodClosure.java`, `.../values/Constructor.java`, and beyond those named, R-1082's site, `.../evaluator/BuildEnvironments.java` and `.../evaluator/BuildNativeEnvironment.java`; tests under `ProjectFortress/tests/` and two files under `ProjectFortress/one_library_tests/`.
- A walk test of an array literal whose verdict changes: none; the twelve `*ArrayLiteral*` tests and `explicitStaticArgsToAggregates` stay green (section 2). No program of the system suite is newly refused beyond this rung's tests: 995 tests, no failure.
- A reserved point that crosses rungs: rung E's `tests/XXXLateExitDiscardsAtomicWalk.fss` (its 08b29740aa, NEW-E-1) records walk's late exit keeping an atomic block's write. Commit ed8d068f7c repairs it: its program, renamed `LateExitDiscardsAtomicWalk` under this rung's `tmp/`, passes through the harness on the final code, ` OK (time = 6743ms)`, `OK (1 test)`, and at one thread. On the merged tree the expected failure turns red unless it is promoted, by `git mv` to `tests/LateExitDiscardsAtomicWalk.fss` and its component line respelled; NEW-E-1 is fixed by this branch.

## 7. Sentences of the specification made false

`grep -rn '~746\b\|~1040\b\|~1042\b\|~941\b\|~1082\b\|row~12\b' Specification --include=*.tex` prints nothing. For R-405, which stays open, `grep -rn '~405\b' Specification --include=*.tex` prints `Specification/appendices/changes.tex:4163` and `:4187`:

- `Specification/appendices/changes.tex:4185-4187`, Effect: "The interpreter, which has no static types, runs a top-level or local function whose parameter type is left out, and stops on a method that leaves it out and implements an abstract declaration (row~405)." False. True: "The interpreter, which has no static types, runs a top-level or local function whose parameter type is left out; a method that leaves it out takes it from the abstract declaration that it implements."
- `:4163`, "Before this change the compiled type checker refused such a parameter of a top-level function or a method with that message, which no passage stated (row~405 …)", tells the compiled path's past and stays true.

No passage of the chapters of R-746, R-1040, R-1042, R-941, R-1082 or R-12, and no `\note` box, describes walk's behaviour there; `Specification/basic/expressions/try.tex:51-53` ("in case of exiting to an enclosing label expression, the catch and forbid clauses are ignored") now holds under walk too.

## 8. The open rows of the edited files (P-180)

- `Evaluator.java` (12 open at the base): R-746, R-1040 and R-1042 closed here; R-1041 is the compiled path's, rung E's; R-1318's walk half, at `forAssignment`, climb batch 40's walk line; R-29, R-50, R-144, R-480, R-919, R-1085 and R-1164 left, none in a member this rung edits (fork X3).
- `values/MethodClosure.java`: R-864, a helper's binding refused only at an instance, at the constructor (`:36`), unrelated to `applyMethod`; left.
- `values/Constructor.java` (15 open): R-1395, a generic method bounded by a `where` condition: step 5 does not change its refusal. On the final code its program still stops at load, 'Object O does not define an abstract method declared in type T: … m(U@…):String', since `typedFromImplemented` reads only a method without static parameters that leaves a type out; its home is climb batch 40's walk line. The other 14, walk's generic methods and overrides (R-774, R-665, R-693, R-728, R-762, R-870, R-1214, R-430, R-444, R-735, R-1268, R-1269, R-1270, R-1272), are PLAN's walk line; none is in a member this rung edits.
- `BuildEnvironments.java`, beyond the section's files (8 open): R-754, R-755, R-551, R-597, R-598, R-665, R-1023 and R-1214, walk's comprises, override and initialization checks at load; none is at the singleton binding this rung edits; left. `BuildNativeEnvironment.java`: no open row.
- R-1384, a numeral that is a function expression's body at a declared return type: its conversion is the function closure's, which reads a declared return type only for an `FnDecl` (`values/FunctionClosure.java:212`), so a function expression's numeral body takes its default; read in the code, no run shows the cause; no step edits that file; climb batch 40's walk line.
- R-1400, an if of an integer numeral and a folded quotient: `Evaluator.numeralResults` (`Evaluator.java:814`) collects only `IntLiteralExpr` and `FloatLiteralExpr` results, so a folded quotient makes the join no join of numerals, beside `Numerals.atJoin` (`values/Numerals.java:379`); no step edits either member; climb batch 40's walk line.

## 9. Defects measured, each with its home

- R-746, R-1040, R-1042, R-12: home 1, each repaired with its plain test.
- R-941 and R-1082, walk's halves: home 1 (`AsIfAbstractDeclarationRefusedWalk`; `NumberTypeAsValueRefusedWalk`, `NumberTypeAsValueBuiltinRefusedWalk`); the checker's halves are rung C's.
- R-405's method half under walk: home 1 (`MethodTypesFromImplementedWalk`); the row stays open for a function's parameter (record.md gives its whole new line).
- NEW-E-1, rung E's, walk's late exit keeping an atomic write: home 1 on this branch (ed8d068f7c), its test rung E's expected failure, to be promoted at the merge (section 6).
- NEW-H-1, `Boolean` and `Char` as values under walk answer `true` and the character 0: home 2, `tests/XXXBooleanTypeAsValueWalk.fss` with `load_exception_contains=Boolean is a type of many values, not a value`, settled by `objects.tex:212-217` as the number types are. Shown red on a deliberate fix: with `ZZ32` for `Boolean` and the key's name, ' Refused at load as its keys name', `Tests run: 1,  Failures: 1`; green as written, ' Saw expected failure: loaded and ran, not refused at load'. Left for the batch after: item 599 names number types, and adding the two names to `NUMBER_TYPES` would widen R-1082's fix.
- NEW-H-2, the checker refuses `[[\RR64\] 1 2 3]`: home 2 under the batch's default H1, `one_library_tests/XXXArrayLiteralElementTypeArgChecker.test` (typecheck, green while refused): `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh arr ProjectFortress/one_library_tests XXXArrayLiteralElementTypeArgChecker.test` printed 'Explicit static arguments do not match the required arguments for Array1 ([T, nat b0, nat s0].)', ' Saw expected failure', `OK (1 test)`. The team's checker reads an array literal's static arguments as the array type's whole list (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala:880-897`, `:962-990` on the base; the same code at `:829` and `:917` in the team's last commit, a874948ac), the team's older walk test writes the element type alone (`ProjectFortress/tests/explicitStaticArgsToAggregates.fss:19`, `:23`), and H1 cites only the grammar: an ask for the curator (record.md).

## 10. Decisions

1. **The evaluation's identity through the environment.** Chosen: a `LabelEvaluation` bound in the label body's environment under a name no program can write, found by `forExit` in its own environment. Not taken: a per-thread stack of running evaluations, which finds the innermost one running, not the one in which the exit's function was made (R-1042's own defect); a rewrite pass that gives each label a variable, which edits the rewrite that both object expressions and closures read. Evidence: walk's closures and object expressions capture the environment where they are made (`Evaluator.forFnExpr`, `Constructor.applyOEConstructor` with `lex_env`), as the compiled path captures the target (F-373).
2. **A late exit as the library's exception.** Chosen: an exit whose evaluation has completed, or that finds none, throws `LabelException` as a Fortress exception, which a catch may take and which discards an atomic block's writes. Not taken: keeping it a Java `LabelException`, which `doItOnce` commits and which no catch then takes, since `tryValue` no longer offers exits to catches. Evidence: the triage's item 562; `LabelTest` and `objectCC_label`, the team's tests that catch it, stay green.
3. **R-405: a new closure, not a retyped one.** Chosen: make the method's closure again with the declaration's types and replace it in the object's method table. Not taken: setting the old closure's parameters again, which `NonPrimitive.setParams` refuses as a bug; typing at the syntax tree before closures are made, which needs each supertrait's instance types that only the constructor has. Evidence: `values/NonPrimitive.java:68-78`. The rule, one abstract declaration of the name, arity and self position without static parameters whose types match each typed parameter, is rung C's, so both paths take the same types.
4. **R-1082: a marker, refused at a reference.** Chosen: bind the name to `TypeOfManyValues` and refuse it in `forVarRef`. Not taken: a lazy cell that throws, which `forObjectDecl4` forces for every singleton at load; leaving the name unbound, which `forObjectDecl4` and the api copy would meet as a missing value; refusing in the native `makeNativeObject`, which runs at registration too. Evidence: `BuildEnvironments.java:704` (`bindInto.getLeafValue(fname); // Must be done!!!`). The message is the checker's on rung C's branch, so both paths say the same.
5. **R-1082: the seven number types, not Boolean and Char.** Chosen: the seven. Not taken: every native singleton of `FortressBuiltin`, which the same set would cover but which item 599 does not name (NEW-H-1).
6. **R-12: one type argument; anything else refused.** Chosen: build the literal at its one written type, and refuse other static arguments. Not taken: ignoring the rest (the defect's silence); reading the team checker's whole list (`[\T, b0, s0\]`) as well, which H1 does not name and which would widen the row; the ask in record.md carries it.
7. **R-941: the error at `MethodClosure`, raised for any call that reaches an abstract declaration.** Not taken: a check at the call's choice under `asif` alone, in `OverloadedFunction`, outside the section's files. The message names no type assumption, since any route that reaches the declaration has no body to run.

## 11. Revival change

Material for the skill writer, in record.md, "Revival change".

## 12. Commands

None beyond the skill's. For the record: `FORTRESS_LIBRARY=one bin/fortress typecheck tests/X.fss`, run from `ProjectFortress/`, checks a walk test against the one library.
