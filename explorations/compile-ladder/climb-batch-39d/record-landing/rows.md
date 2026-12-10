<!-- The record-landing workflow's evidence of the gap ledger: each row that 4fda056c1..2e30118be opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- closed as FIXED: 12, 746, 770, 876, 890, 891, 941, 987, 1040, 1041, 1042, 1064, 1082, 1349, 1350
- noted: 104, 773, 1399
- rewritten: 405, 538, 747, 996
- opened: 1401, 1402, 1403, 1404, 1405, 1406, 1407, 1408, 1409, 1410, 1411, 1412, 1413, 1414, 1415, 1416, 1417, 1418, 1419

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 12, closed as FIXED

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, an array literal's static arguments, the specification's `[[\T\] 1 2 3]`, parse but are ignored: bound without a type, `[[\RR64\] 1 2 3]` …
- Claim at the base: under walk, an array literal's static arguments, the specification's `[[\T\] 1 2 3]`, parse but are ignored: bound without a type, `[[\RR64\] 1 2 3]` is the array of its elements' narrowest type, `ZZ32`; `[\T\ 1 2 3]`, not the specification's form, is an unmatched delimiter
- Reproducer: `ProjectFortress/tests/ArrayLiteralStaticArgsWalk.fss`
- Notes now: fixed `7e658f5af`; full text: history, R-12
- The notes gained: fixed `7e658f5af`; full text: history, R-12; they lost: The form parses (`ProjectFortress/src/com/sun/fortress/parser/NoSpaceLiteral.rats:25-39`, `ExprFactory.addStaticArgsToArrayExpr`); walk's `forArrayElements` reads no static argument, and an untyped literal is built at its elements' meet (`Numerals.pasteDefault`, at d4dcc1e9b2 on wip/rung-walk-numeral-places): `a = [[\RR64\] 1 2 3]` then `a[0]` is the `ZZ32` 1, where it stopped, 'Can't infer ele...

## Row 104, noted

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: an array literal assigned to a variable declared with a runtime-sized type (`Array[\RR64,ZZ32\]`, `Array[\RR64,(ZZ32,ZZ32)\]`) evaluates without error and leaves the variable **unbound**
- Reproducer: none
- Notes now: siblings: R-49, R-142. The first use gives `undefined variable [w]`. `LHSEvaluator.forLValue`'s `if`-chain (`LHSEvaluator.java:178-202`) has no arm for `Array[\E,I\]` and stores nothing; `explorations/gap-ledger-probes/g19.fss` shows it swallowing a paste too (R-107). A literal that writes its element type is built before the binding since R-12's fix: `b: Array[\RR64,ZZ32\] = [[\RR64\] 1 2 3]` binds an `RR64` array, and a top-level one loads, which the base refused. Workaround: a literal size (`RR64[2]`, `Array1[\RR64,0,2\]`), or the element type written. Probe `explorations/run-b/probes/c02f_silent_unbound.fss`.
- The notes gained: first use gives `undefined variable [w]`. `LHSEvaluator.forLValue`'s `if`-chain (`LHSEvaluator.java:178-202`) has no arm for `Array[\E,I\]` and stores nothing; `explorations/gap-ledger-probes/g19.fss` shows it swallowing a paste too (R-107). A literal that writes its element type is built before the binding since R-12's fix: `b: Array[\RR64,ZZ32\] = [[\RR64\] 1 2 3]` binds an `RR64` array, and a top-level one loads, which the base refused. Workaround: a literal size (`RR64[2]`, `Array1[\RR64,0,2\]`), or the element type written. Probe `explorations/run-b/probes/c02f_silent_unbound.fss`.; they lost: statement after the declaration prints, then the first *use* gives `undefined variable [w]`. `LHSEvaluator.forLValue`'s `if`-chain (`LHSEvaluator.java:178-202`) has no arm for `Array[\E,I\]` and stores nothing. `explorations/gap-ledger-probes/g19.fss` shows it swallowing even a paste that succeeds with a literal-sized type (R-107). Workaround: a literal size (`Vector[\RR64,2\]`, `RR64[2]`, `Arr...

## Row 405, rewritten (claim, spec, reproducer, notes)

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: a function's untyped value parameter that no exported api types is refused compiled, as is a method's that no api or implemented declaration types, and an object expression's; walk runs a function's at `Any`, and keeps a trait's method's at `Any` where it implements one, refusing an object below it
- Claim at the base: a function's or method's untyped value parameter that no exported api types is refused on the compiled path (an object's own stops the checker, R-1032), and under walk fails when its method implements an abstract declaration, so the specification's `Cons` fails on both paths
- Reproducer: `ProjectFortress/compiler_tests/XXXObjectExpressionMethodTypesFromImplemented.test`
- Notes now: siblings: R-1213, R-1032. `scala_src/typechecker/staticenv/STypeEnv.scala:200`. Compiled, a trait's or object's method takes the type from the one abstract declaration it implements (`ApiTypeExtractor.fromImplemented`), not an object expression's; walk, an object's or object expression's (`values/Constructor.java`, `typedFromImplemented`), not a trait's, as the Working Draft's `Enzyme`, 'Object Square does not define an abstract method declared in type Shape' (`tests/XXXTraitMethodTypesFromImplementedWalk.fss`). Workaround: write the types. probe and full text: history, R-405
- The notes gained: `scala_src/typechecker/staticenv/STypeEnv.scala:200`. Compiled, a trait's or object's method takes the type from the one abstract declaration it implements (`ApiTypeExtractor.fromImplemented`), not an object expression's; walk, an object's or object expression's (`values/Constructor.java`, `typedFromImplemented`), not a trait's, as the Working Draft's `Enzyme`, 'Object Square does not define an abstract method declared in type Shape' (`tests/XXXTraitMethodTypesFromImplementedWalk.fss`).; they lost: Compiled: `Missing parameter type for x` (`scala_src/typechecker/staticenv/STypeEnv.scala:200` at d4d454f9d; a local function, `:72-75`). Walk runs a function and a method implementing nothing. Of a method implementing an abstract one, walk refuses a non-generic object at load, 'Object One does not define an abstract method ...'; a generic one, as `Cons` (`SpecData/examples/basic/Object.Decl.Co...

## Row 538, rewritten (claim, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the compiled path instantiates a generic declaration at the value's type where only dispatch reaches it, and at the checker's instance where the static call selected it, where the text gives its bound under the call's static type: `wrapAny[\T extends Number\](x: T): Any` at `ZZ32` makes `Box⟦ZZ32⟧`
- Claim at the base: the compiled path instantiates a generic declaration reached only at run time at the value's type, where the specification gives its bound under the call's static return type: `wrap[\T extends Number\](x: T, k: Key): Box[\T\]` beside `wrap(x: Any, k: Any): Any` makes `Box⟦ZZ32⟧`
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericInstanceUnfixed.test`
- Notes now: siblings: R-496, R-699, R-706. Dispatch: `wrap(z, k)` beside `wrap(x: Any, k: Any): Any` gives `Box⟦ZZ32⟧`, 'Box[ZZ32] =/= Box[Number]'; the dispatcher reads an arm's static arguments from the value (`OverloadSet.java:1484` at c124c6b65) and is not passed the call's static return type (`:2048`). The selected declaration runs at the checker's instance: `Box⟦ZZ32⟧` at a `ZZ32` argument, `Box⟦Number⟧` at a `Number` one (probe `explorations/compile-ladder/rung-spec-triage-export/probes/ProbeDispatchInstanceStatic.fss`). Where the value fixes the parameter (R-496, R-499) the rules agree. PLAN phase 5.
- The notes gained: Dispatch: `wrap(z, k)` beside `wrap(x: Any, k: Any): Any` gives `Box⟦ZZ32⟧`, 'Box[ZZ32] =/= Box[Number]'; the dispatcher reads an arm's static arguments from the value (`OverloadSet.java:1484` at c124c6b65) and is not passed the call's static return type (`:2048`). The selected declaration runs at the checker's instance: `Box⟦ZZ32⟧` at a `ZZ32` argument, `Box⟦Number⟧` at a `Number` one (probe `explorations/compile-ladder/rung-spec-triage-export/probes/ProbeDispatchInstanceStatic.fss`). Where the value fixes the parameter (R-496, R-499) the rules agree. PLAN phase 5.; they lost: Called `wrap(z, k)` with `z: ZZ32` and `k: Any` holding a `Key`, the call resolves to the plain declaration, and the run gives `Box⟦ZZ32⟧`, 'Box[ZZ32] =/= Box[Number]'; the text gives `Box[\Number\]`. The dispatcher reads a dispatched arm's static arguments from the value's descriptor (`OverloadSet.java:1484` at c124c6b65) and is not passed the call's static return type (`:2048`); PLAN phase 5....

## Row 746, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: walk's `if` takes a clause without a binding whose value is a `Just` or a `Nothing` of a trait named `Maybe` as true or false, where the chapter says …
- Claim at the base: walk's `if` takes a clause without a binding whose value is a `Just` or a `Nothing` of a trait named `Maybe` as true or false, where the chapter says such a clause "must be an expression of type Boolean"; every other value that is not a `Boolean` is refused
- Reproducer: `ProjectFortress/tests/IfMaybeClauseRefusedWalk.fss`
- Notes now: fixed `7e658f5af`; full text: history, R-746
- The notes gained: fixed `7e658f5af`; full text: history, R-746; they lost: The reproducer asserts walk's reading, which departs from the chapter (`Specification/basic/expressions/if.tex:54`). `forIf` and `maybeType` test the names `Just`, `Nothing` and `Maybe` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:595`, `:617-621`, at c124c6b65). The team's `maybeTest` and `naturalsTest` (their lines 21-22, at 5a68404fd) write `if` on a `Maybe`. T...

## Row 747, rewritten (claim, notes)

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-BOUNDED. Class: implementation gap (checker).
- Claim: the compiled checker types `fail`'s result-only `T` at its bound `Any` in a branch of an `if` with a generator clause, in a block as inside a reduction's body: `if r <- a then fail("…") end` for `a = Nothing[\ZZ32\]` is refused, 'Could not check call to function __cond'
- Claim at the base: the compiled checker types `fail`'s result-only `T` at its bound `Any` in the `else` of an `if` with a generator clause inside a reduction's body, 'ZZ32->ZZ32 is not applicable to an argument of type Any'
- Reproducer: `explorations/perf-probes/integer-power/REPORT.md`
- Notes now: siblings: 560, 642, 438. Against the one library, step 7 of climb batch 39d's gate: `tests/maybeTest.fss:21`, 'not applicable to an argument of type (Nothing[\ZZ32\], ZZ32->Any)'; `:22`, `:24`, an `else fail("…")`, 'Non-last expression in a block has type Any' (its `:38` is R-1419). The first site, `strToInt`'s `SUM[\ZZ32\]` with `else fail("…")`, gave 'ZZ32->ZZ32 is not applicable to an argument of type Any'; it writes `fail[\ZZ32\]` since (`Library/FortressLibrary.fss:4597`, at c124c6b65). Which context drops the expected type is not traced. Against the prelude `if d <- e` is refused first (R-463). Workaround: `fail[\T\]`. full text: history, row 747
- The notes gained: Against the one library, step 7 of climb batch 39d's gate: `tests/maybeTest.fss:21`, 'not applicable to an argument of type (Nothing[\ZZ32\], ZZ32->Any)'; `:22`, `:24`, an `else fail("…")`, 'Non-last expression in a block has type Any' (its `:38` is R-1419). The first site, `strToInt`'s `SUM[\ZZ32\]` with `else fail("…")`, gave 'ZZ32->ZZ32 is not applicable to an argument of type Any'; it writes `fail[\ZZ32\]` since (`Library/FortressLibrary.fss:4597`, at c124c6b65). Which context drops the expected type is not traced. Against the prelude `if d <- e` is refused first (R-463). Workaround: `fail[\T\]`.; they lost: Its site, `strToInt`'s `SUM[\ZZ32\]`, now writes `fail[\ZZ32\]` (`Library/FortressLibrary.fss:4597`, at c124c6b65), so no stage shows it; its body was `if d <- digit(s[i], radix) then d radix^(n-i) else fail("…") end` (`fail[\T\]`, `Library/FortressLibrary.fsi:37`). The measure: the count stage on a copy with `fail(` there, in a seeded worktree; not run since `0856f3e6a`. Which context drops th...

## Row 770, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (specification).
- Claim: the export section's note 2 says that a component trait's method without a body satisfies an api's method that is not `abstract` where each type its …
- Claim at the base: the export section's note 2 says that a component trait's method without a body satisfies an api's method that is not `abstract` where each type its `comprises` clause lists defines it, against the export check, which rightly refuses `num(self): ZZ32` in `trait Q comprises { R }`
- Reproducer: `ProjectFortress/compiler_tests/XXXApiFunctionalMethodOfComprisedObject.test`
- Notes now: fixed `4fb4cbd29`; the export section states the team's 2012 rule; the test is the right refusal, its name and keys kept; full text: history, R-770
- The notes gained: fixed `4fb4cbd29`; the export section states the team's 2012 rule; the test is the right refusal, its name and keys kept; full text: history, R-770; they lost: The refusal is the team's 2012 rule: `9f26d81d64` (Tristan King, "Bug fix: enforcement of abstract") made `equalMember` compare `abstract` (`ExportChecker.scala:1009-1020`, at 997e7f2ed6), which `AbstractDesugarer` puts on a bodiless method, and `aadfc4befe` wrote `abstract` in the api where the component's method had no body (`explorations/reviews/bodiless-export-636-archaeology-2026-12-08.md`...

## Row 773, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker lets a member that it checked under a conditional extension's condition be called where the condition fails: `Lst[\Fn\](Fn(inc), Fn(inc)).lt(...)` is accepted for `object Lst[\E\](a: E, b: E) extends { Ord[\Lst[\E\]\] where { E extends Ord[\E\] } }`
- Reproducer: none
- Notes now: siblings: R-774, R-1407. `lt(o: Lst[\E\]): Boolean = a.lt(o.a)` is checked with `E extends Ord[\E\]` holding (`scala_src/typechecker/impls/Decls.scala`, the object's case); the dotted call reads `lt` at every instance. The object's value parameters are checked with its header, not under the condition (`TypeWellFormedChecker.scala`, the object's case, at 7386b4c4fa), and the call is still accepted: `bin/fortress typecheck` prints no error there. Compiled, the run dies, 'NoSuchMethodError: ... CondExtendMember$Fn.lt(CondExtendMember$Fn)'; walk stops, 'Cannot find definition for method lt given receiver Fn'. A method's own `where` clause is checked at a dotted call (R-748, fixed).
- The notes gained: R-774, R-1407. `lt(o: Lst[\E\]): Boolean = a.lt(o.a)` is checked with `E extends Ord[\E\]` holding (`scala_src/typechecker/impls/Decls.scala`, the object's case); the dotted call reads `lt` at every instance. The object's value parameters are checked with its header, not under the condition (`TypeWellFormedChecker.scala`, the object's case, at 7386b4c4fa), and the call is still accepted: `bin/fortress typecheck` prints no error there. Compiled, the run dies, 'NoSuchMethodError: ... CondExtendMember$Fn.lt(CondExtendMember$Fn)'; walk stops, 'Cannot find definition for method lt given receiver Fn'. A method's own `where` clause is checked at a dotted call (R-748, fixed).; they lost: R-774. `lt(o: Lst[\E\]): Boolean = a.lt(o.a)` is checked with `E extends Ord[\E\]` holding (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Decls.scala:134-136` at c124c6b65); the dotted call reads `lt` at every instance. With `trait Ord[\T extends Ord[\T\]\] lt(o: T): Boolean end` and `object Fn(f: ZZ32 -> ZZ32) end`, `bin/fortress compile` exits 0, the run dies, 'NoSuchMetho...

## Row 876, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: CONTESTED at the base, FIXED. Class: implementation gap (runtime).
- Claim: the compiled `drandom` and `drandomZZ32` (`DeterministicRandom`) give values that depend on the schedule above one thread: a binary tree of tasks that …
- Claim at the base: the compiled `drandom` and `drandomZZ32` (`DeterministicRandom`) give values that depend on the schedule above one thread: a binary tree of tasks that draws at every node sums to a different value in each of three runs at `FORTRESS_THREADS=4`
- Reproducer: `ProjectFortress/compiler_tests/DrandomScheduleFreeCompiled.test`
- Notes now: fixed `cf04c3bed`; settled by the review queue's triage of 2026-12-08, item 511: drandom must not depend on the schedule; full text: history, R-876
- The notes gained: fixed `cf04c3bed`; settled by the review queue's triage of 2026-12-08, item 511: drandom must not depend on the schedule; full text: history, R-876; they lost: A draw advances the current task's pedigree (`DeterministicRandom.java:52-56`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java:108-111`); a compiled `compute` sets the current task and never restores it (`CodeGen.java:5028-5033`), `joinOrRun` restores it only round a forked join (`ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java:146-177`), at c124c6b65. `draws(...

## Row 890, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a `try`'s `finally` clause does not run when an exception leaves the `try` block: one that no `catch` clause takes is passed on, …
- Claim at the base: on the compiled path a `try`'s `finally` clause does not run when an exception leaves the `try` block: one that no `catch` clause takes is passed on, and one the `forbid` clause lists is thrown on as a `ForbiddenException`, both before the `finally` clause runs
- Reproducer: `ProjectFortress/compiler_tests/FinallyOnEscape.test`
- Notes now: fixed `cf04c3bed`; full text: history, R-890
- The notes gained: fixed `cf04c3bed`; full text: history, R-890; they lost: siblings: 891. `CodeGen.forTry` emits the `finally` block only after the label that the body's normal completion and a taken `catch` clause reach; the rethrow (`ATHROW`) and `throwForbiddenException` throw before it (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:2533-2556` at 5657631793). A `catch` that misses and a `finally` that appends to a log leave the log empty; a li...

## Row 891, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a function holding a `try` with a `finally` clause and no `catch` or `forbid` clause, whose block can throw, fails verification …
- Claim at the base: on the compiled path a function holding a `try` with a `finally` clause and no `catch` or `forbid` clause, whose block can throw, fails verification at class load: `VerifyError: Bad return type`, the handler's `FException` left on the stack
- Reproducer: `ProjectFortress/compiler_tests/TryFinallyNoCatch.test`
- Notes now: fixed `cf04c3bed`; by R-890's fix, a try with only a finally clause installing no FException handler; full text: history, R-891
- The notes gained: fixed `cf04c3bed`; by R-890's fix, a try with only a finally clause installing no FException handler; full text: history, R-891; they lost: siblings: R-890. `CodeGen.forTry` installs its handler whatever the clauses, and with neither a `catch` nor a `forbid` clause emits no rethrow, so the handler falls into the `finally` block with the exception on the stack (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:2546-2556` at 5657631793). The verifier: 'Type 'com/sun/fortress/compiler/runtimeValues/FException' (curre...

## Row 941, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-BOUNDED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk a call whose arguments are type assumptions stops with an internal error, 'has neither body nor def instanceof Method', where the assumed …
- Claim at the base: under walk a call whose arguments are type assumptions stops with an internal error, 'has neither body nor def instanceof Method', where the assumed types choose an abstract functional method, as `tag(O asif S, "d" asif String)` with `S`'s `tag` abstract and the body in `O`
- Reproducer: `ProjectFortress/compiler_tests/XXXAsIfAbstractDeclarationRefused.test`
- Notes now: fixed `4068ffc2a`; walk's half by 7e658f5aff, tests/AsIfAbstractDeclarationRefusedWalk.fss; the compiled dotted call with an argument that is no assumption, and the getter, are R-1411; full text: history, R-941
- The notes gained: fixed `4068ffc2a`; walk's half by 7e658f5aff, tests/AsIfAbstractDeclarationRefusedWalk.fss; the compiled dotted call with an argument that is no assumption, and the getter, are R-1411; full text: history, R-941; they lost: siblings: R-940. Probe at 157323e51's walk: `trait S abstract tag(self, n: ZZ32): String; abstract tag(self, s: String): String end`, `object O extends S tag(self, n: ZZ32): String = "n"; tag(self, s: String): String = s end`, `run(): () = println(tag(O asif S, "d" asif String))`; `bin/fortress P.fss`: 'InterpreterBug ... ** bug! MethodClosure tag(self:S,s:FortressLibrary.String):FortressLibrar...

## Row 987, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: CONTESTED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path the parallelism analyzer counts a call as worth a task by where its function is declared, not by its work: every call of a named …
- Claim at the base: on the compiled path the parallelism analyzer counts a call as worth a task by where its function is declared, not by its work: every call of a named function whose declaration starts above the call counts, a recursive call too, and a call of one declared below does not; by reading, not run
- Reproducer: `ProjectFortress/src/com/sun/fortress/compiler/codegen/ForkByWorkJUTest.java`
- Notes now: fixed `cf04c3bed`; settled by the review queue's triage of 2026-12-08, item 501: the analyzer's two defects are fixed, a call counted by its function's work; its test is the unit-test class compiler/codegen/ForkByWorkJUTest, 'Tests run: 5, Failures: 0' on the merged tree; a for loop and a reduction count as work since the rung's skeptic's d405ec5394; full text: history, R-987
- The notes gained: fixed `cf04c3bed`; settled by the review queue's triage of 2026-12-08, item 501: the analyzer's two defects are fixed, a call counted by its function's work; its test is the unit-test class compiler/codegen/ForkByWorkJUTest, 'Tests run: 5, Failures: 0' on the merged tree; a for loop and a reduction count as work since the rung's skeptic's d405ec5394; full text: history, R-987; they lost: siblings: R-982, R-951. `ParallelismAnalyzer.forFnDeclDoFirst` adds a function's name to the compute-intensive set when the visit reaches its declaration; `forFnDeclOnly` removes the declaration's node, not the name, so no name leaves the set (`compiler/codegen/ParallelismAnalyzer.java:214-226` at d89fc0fda4). A call counts where its function's name is in the set (`:204-209`). A tuple, an opera...

## Row 996, rewritten (claim, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: two compiles of one source by one build can write a component class's closure-table fields, some classes' bridge methods and a generic function class's local slots in different orders, since the code generator meets them in an order that the JVM's identity hashes set
- Claim at the base: two compiles of one source by one build can write a dispatch method's tests between arms that neither is more specific than the other, and a class's methods, in different orders, since the code generator meets them in an order that the JVM's identity hashes set
- Reproducer: none
- Notes now: siblings: R-430, R-990. A dispatch method's tests and a trait's forwarders take one order (`DispatchOrderJUTest`, `ForwarderOrderJUTest`, `compiler/codegen/`). Two cold compiles at 85e5eb1568, one under `-XX:hashCode=0`, compared class by class: 3 of `CompilerBuiltin`'s 241 classes differ, 37 of the one library's 14 components' 2,189. Sites: the closure tables, a loop over a `HashSet` of `Functional`s (`compiler/codegen/CodeGen.java:2910-2913` at 85e5eb1568); the bridges, whose place order within a name stands; the locals, not traced. By reading, no method that runs changes.
- The notes gained: A dispatch method's tests and a trait's forwarders take one order (`DispatchOrderJUTest`, `ForwarderOrderJUTest`, `compiler/codegen/`). Two cold compiles at 85e5eb1568, one under `-XX:hashCode=0`, compared class by class: 3 of `CompilerBuiltin`'s 241 classes differ, 37 of the one library's 14 components' 2,189. Sites: the closure tables, a loop over a `HashSet` of `Functional`s (`compiler/codegen/CodeGen.java:2910-2913` at 85e5eb1568); the bridges, whose place order within a name stands; the locals, not traced. By reading, no method that runs changes.; they lost: Read in the code: `OverloadSet.split` takes arms from a set of `TaggedFunctionName`s hashed by identity, and `TopSort.depthFirstArray` keeps its order among unordered arms (`OverloadSet.java:139-141`, `:392-402`, `:466` at 5591d372a); fix: `TopSort.prioritized` by `TaggedFunctionName.compareTo`. Methods' site not traced. On d06e4710e5 two hash modes change 17 of `CompilerBuiltin`'s 241 classes;...

## Row 1040, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk a `catch` clause of `Exception`, in a `try` between an `exit` and its `label`, takes the exit: the clause's body runs and the label block …
- Claim at the base: under walk a `catch` clause of `Exception`, in a `try` between an `exit` and its `label`, takes the exit: the clause's body runs and the label block goes on after the `try`; compiled, the exit passes the clause
- Reproducer: `ProjectFortress/tests/ExitThroughCatchWalk.fss`
- Notes now: fixed `7e658f5af`; full text: history, R-1040
- The notes gained: fixed `7e658f5af`; full text: history, R-1040; they lost: siblings: R-81. `leave(1)` of the test gives 101 for 1 and counts one catch. Walk's `try` offers an exit that passes it to the `catch` clauses as the library's object `LabelException`, an `UncheckedException` (`interpreter/evaluator/Evaluator.java:1453-1456`; `Library/FortressLibrary.fsi:1234`). The specification names no `LabelException`: an exit completes abruptly until its label takes it, an...

## Row 1041, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: an `exit` that runs after its `label` block has completed, from a function made in the block and kept, ends a compiled program with an uncaught …
- Claim at the base: an `exit` that runs after its `label` block has completed, from a function made in the block and kept, ends a compiled program with an uncaught `LabelExit`; under walk a `try` around the call catches it as `LabelException`
- Reproducer: `ProjectFortress/compiler_tests/ExitAfterLabelCompletedCompiled.test`
- Notes now: fixed `cf04c3bed`; full text: history, R-1041
- The notes gained: fixed `cf04c3bed`; full text: history, R-1041; they lost: siblings: R-81, R-1039. Compiled: 'com.sun.fortress.runtimeSystem.LabelExit: exit from a label block that has completed', status 1; no `catch` takes it. Walk: without a `try`, 'exit from nonexistent label block gone'; `catch e LabelException` takes it (`interpreter/evaluator/Evaluator.java:1456-1459`). Codegen never throws the libraries' `LabelException` (`Library/CompilerLibrary.fss:191`). Suc...

## Row 1042, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: the paths differ on which evaluation of a `label` block an `exit` leaves where the block is evaluated again inside itself: compiled, the evaluation in …
- Claim at the base: the paths differ on which evaluation of a `label` block an `exit` leaves where the block is evaluated again inside itself: compiled, the evaluation in which the exit's function was made; under walk, the innermost one running, matched by the label's name
- Reproducer: `ProjectFortress/tests/LabelEvaluationIdentityWalk.fss`
- Notes now: fixed `7e658f5af`; full text: history, R-1042
- The notes gained: fixed `7e658f5af`; full text: history, R-1042; they lost: siblings: R-81. A recursive `descend` whose body is `label here`: the function `fn () => exit here with 100`, made at depth 2 and called at depth 0, gives 102 compiled and 104 under walk. Walk's `forLabel` takes any exit of its name (`interpreter/evaluator/Evaluator.java:628-645`); `CodeGen.forLabel` gives each evaluation an identity. The specification scopes the target statically, and says tha...

## Row 1064, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: CONTESTED at the base, FIXED. Class: implementation gap (checker).
- Claim: a `typecase` arm that is a tuple of names binds each element whose name no declaration defines, so that element takes a value of every type: under …
- Claim at the base: a `typecase` arm that is a tuple of names binds each element whose name no declaration defines, so that element takes a value of every type: under walk `(NoSuchTypeHere, ZZ32) =>` takes `("s", 3)` and `(2.5, 3)`, where the chapter's grammar reads each element as a type
- Reproducer: `ProjectFortress/tests/TypecaseTupleArmUndefinedNameRefusedWalk.fss`
- Notes now: fixed `4068ffc2a`; settled by the review queue's triage of 2026-12-08, item 592: an undefined name in a typecase tuple arm is refused, as in a bare arm (way 1b); full text: history, R-1064
- The notes gained: fixed `4068ffc2a`; settled by the review queue's triage of 2026-12-08, item 592: an undefined name in a typecase tuple arm is refused, as in a bare arm (way 1b); full text: history, R-1064; they lost: siblings: R-959, R-964, R-498. The disambiguator spares only an element of a tuple arm from 'X is undefined.' and rewrites the arm into a pattern whose undefined names bind over `Any` (`compiler/disambiguator/TypeDisambiguator.java`, `forTypecaseClause`, `typeToPatternBinding`): the team's binding form, which `compiler_tests/Compiled7.PatternMatching.a.fss` uses (`AfterTypeChecking.test`). Unse...

## Row 1082, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a built-in number type named as a value does not compile: `x: Object = ZZ32` stops the code generator, 'Can't compile the number …
- Claim at the base: on the compiled path a built-in number type named as a value does not compile: `x: Object = ZZ32` stops the code generator, 'Can't compile the number type ZZ32 as a value yet', where the type, a value object without value parameters, is a singleton declaration
- Reproducer: `ProjectFortress/compiler_tests/XXXNumberTypeAsValueCompiled.test`
- Notes now: fixed `4068ffc2a`; walk's half by 7e658f5aff, tests/NumberTypeAsValueRefusedWalk.fss; Boolean and Char under walk are R-1409; full text: history, R-1082
- The notes gained: fixed `4068ffc2a`; walk's half by 7e658f5aff, tests/NumberTypeAsValueRefusedWalk.fss; Boolean and Char under walk are R-1409; full text: history, R-1082; they lost: siblings: R-866, R-1003. A payload object's class has no field that holds a sole value (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `forObjectDeclPrePass`, `isSingletonObject`), so `forVarRef` refuses its name. Before that refusal, at rung N's head f7ad195d7b, the program compiled and its run died, 'NoSuchFieldError: Class fortress.CompilerBuiltin$ZZ32 does not have me...

## Row 1349, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, an object's field whose initializer reads a field declared before it dies when the object is built, 'NoClassDefFoundError: CONST', with or …
- Claim at the base: compiled, an object's field whose initializer reads a field declared before it dies when the object is built, 'NoClassDefFoundError: CONST', with or without types: `twice: ZZ32 = sz + sz` after `sz = a + b` or `sz: ZZ32 = a + b`; walk prints PASS
- Reproducer: `ProjectFortress/compiler_tests/FieldInitializerReadsEarlierField.test`
- Notes now: fixed `cf04c3bed`; full text: history, R-1349
- The notes gained: fixed `cf04c3bed`; full text: history, R-1349; they lost: siblings: 837, 313. Read in the code, at d503b733f2: the constructor's code for an initializer finds no binding for the earlier field (`CodeGen.forVarRef`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:7345-7357`), and `isSizeInValuePosition` (`:7336-7343`) reads the `ZZ32` reference as a size, so the code calls `CONST`, which no class answers; the run names `Pair.<init>`...

## Row 1350, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses an object expression's field declared without a type, 'Cannot handle (LValue ...', where it types an object's from its …
- Claim at the base: the compiled checker refuses an object expression's field declared without a type, 'Cannot handle (LValue ...', where it types an object's from its initializer: `sz = a + b` in `object extends Sized ... end`; walk prints PASS
- Reproducer: `ProjectFortress/compiler_tests/ObjectExpressionFieldWithoutType.test`
- Notes now: fixed `4068ffc2a`; full text: history, R-1350
- The notes gained: fixed `4068ffc2a`; full text: history, R-1350; they lost: siblings: 837. The object expression's case binds each field for its methods and later fields from the untyped lvalue (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala:403-406` and `:416-418`, at d503b733f2), which `STypeEnv.extractNodeBindings` refuses. An object's field takes its initializer's type through `Thunker.typedFields`, R-837's repair, the way for these tw...

## Row 1399, noted

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a folded quotient of integer numerals is not converted at a parameter of a float type: `g(7/2)` for `g(x: RR64)` fails 'Unification error: Closure/Constructor for g param 1 (x:RR64) got arg QQ of type QQ', where a typed binding converts it
- Reproducer: `ProjectFortress/tests/XXXFoldedQuotientAtParameterWalk.fss`
- Notes now: siblings: 1374. A folded quotient converts from its exact value at a typed binding, an assignment and a declared return type only (`tests/FoldedQuotientAtRR64Walk.fss` passes). The revision box of "Literals" rounds the constant once where a float type is declared, and a parameter type fixes a type, as it does for a numeral. Run under walk on 5591d372a1. Workaround: write `3.5`. Also at an array's `init` parameter, under walk: `b: RR64[2] = [1/2 1]` fails, 'Unification error: Closure/Constructor for init param 2 (v:RR64) got arg QQ of type QQ', on 4fda056c14 and on rung H's head, and since R-12's fix so does `[[\RR64\] 1/2 1]`, which the base built as a `QQ` array.
- The notes gained: Also at an array's `init` parameter, under walk: `b: RR64[2] = [1/2 1]` fails, 'Unification error: Closure/Constructor for init param 2 (v:RR64) got arg QQ of type QQ', on 4fda056c14 and on rung H's head, and since R-12's fix so does `[[\RR64\] 1/2 1]`, which the base built as a `QQ` array.

## Row 1401, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker crashes on a `while` clause that binds, 'NoSuchElementException: last of empty list' (`Misc.scala:544`), as `while i <- w.indexOf(' ') do ... end`, since the desugaring writes `while __whileCond(...) do end` with a `do` of no block; walk runs it
- Reproducer: explorations/compile-ladder/plan-40/probes/recheck/WhileBindCompiled.fss
- Notes: siblings: R-463. `ExprFactory.makeWhile(Span, Expr)` (`nodes_util/ExprFactory.java:1573-1577` at 5591d372a1) builds `makeDo(sp, Collections.<Block>emptyList())`, beside the team's comment 'empty Do may be naughty'; its callers are `PreTypeCheckDesugaringVisitor.forWhile` (`:360`) and `PreDisambiguationDesugaringVisitor` (`:413`); the checker's `SDo` case reads `fs.last` (`scala_src/typechecker/impls/Misc.scala:533-546`). Walk prints 'k 2 w ef'. An `if` that binds compiles and runs. The Fable C5's `load` meets it.

## Row 1402, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a generic object's own generic functional method dies at its call: `glue(a, b)` for `glue[\nat e\](self, b: Bx[\r,e\]): Bx[\p,e\]` in `object Bx[\nat p, nat r\]` gives 'NoSuchFieldError', and the same as `opr juxtaposition[\nat e\]` 'NoSuchMethodError'; walk prints 3
- Reproducer: explorations/compile-ladder/plan-40/probes/recheck/GenObjGenFn.fss
- Notes: siblings: R-564, R-594, R-565. At 5591d372a1 with `FORTRESS_LIBRARY=one`: 'NoSuchFieldError: Class GenObjGenFn⟦$glue⟦4⟧⟧$…Bx⟦p,r⟧… does not have member field …Bx⟦2,3⟧…'; `GenObjGenOpr.fss` dies 'NoSuchMethodError … $juxtaposition⟦4⟧ … the_function(Bx⟦2,3⟧, Bx⟦3,4⟧)'. The closure's class keeps the object's `p` and `r` unfilled. The Fable C5's `Blocks⟦p,r,c⟧` product (`lib/ArrayAlgebra.fss:62`) meets it. Not traced; R-564 is a trait's form.

## Row 1403, opened

- Section: 11. Parallelism, exceptions and control flow. Status: FIXED. Class: implementation gap (walk).
- Claim: under walk an `exit` that runs after its `label` block has completed, inside an `atomic` block, throws `LabelException`, which a `catch` takes, but …
- Reproducer: `ProjectFortress/tests/LateExitDiscardsAtomicWalk.fss`
- Notes: fixed `7e658f5af`; filed by rung E at cf04c3bed4, repaired by rung H's late exit; its expected failure promoted; full text: history, R-1403

## Row 1404, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: compiled, an object's field initializer that names a top-level variable which a later field of the object shadows passes the checker, where neither declaration is in scope there, and dies when the object is built, 'NullPointerException'
- Reproducer: `ProjectFortress/compiler_tests/XXXFieldInitializerShadowedName.test`
- Notes: siblings: R-1349, R-1405. `n: ZZ32 = 5` at top level and `object P() m: ZZ32 = n + 1; n: ZZ32 = 2 end`: the field `n` shadows the top-level `n` in all of `P`, and is not in scope before its declaration, so `n` in `m`'s initializer is a static error. The checker accepts it, though it refuses a later field that shadows nothing ('Variable 'k' not found.'). The constructor reads `this.n` before it is set, every field being in an initializer's scope (`CodeGen.forObjectDecl`, step 4, `compiler/codegen/CodeGen.java:6061` at d405ec5394); on the base, 'NoClassDefFoundError: CONST'. Walk prints 3 (R-1405). Link test: `compiler_tests/FieldInitializerShadowedNameLink.test`.

## Row 1405, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk an object's field initializer that names a field declared after it loads and runs and reads that field, where the name is not in scope: `early: ZZ32 = later + 1` before `later: ZZ32 = a` gives 3; the compiled checker refuses such a name, 'Variable 'k' not found.'
- Reproducer: `ProjectFortress/tests/XXXFieldInitializerReadsLaterFieldWalk.fss`
- Notes: siblings: R-1404, R-323. A field's scope leaves out every point that textually precedes its declaration, and only the previous fields are in scope of an initial-value expression (`basic/objects.tex`, "Field Declarations"). Walk's load check passes the name and the constructor reads the later field's value; with that field renamed, walk refuses 'Variable later is not defined', the test's expected refusal. The same reading gives the shadowed name of R-1404 the later field's value under walk, 'm 3'.

## Row 1406, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk loads a function whose parameter type is a numeral type, where a numeral type is written only as a coercion's or an operator's parameter type: `choose(b: Boolean, lo: NaturalNumeral[\1, 10, 4\], hi: ZZ32)` loads, and fails only at a call
- Reproducer: `ProjectFortress/tests/XXXNumeralTypeParameterWalk.test`
- Notes: By the curator's decision a numeral type is written only as a coercion's or an operator's parameter type. `BuildEnvironments.checkNumeralTypesWritten` (`interpreter/evaluator/BuildEnvironments.java`, at 4fda056c14) refuses one at a return, variable, field, value parameter, extends, comprises, static argument or typecase type, and reads no function's, method's or function expression's parameter types. The call `choose(false, 4, 9)` stops, 'Unification error: Closure/Constructor for choose param 2 (lo:NaturalNumeral[\1,10,4\]) got arg 4: ZZ32 of type ZZ32'. The compiled checker refuses the declaration. Workaround: write a number type.

## Row 1407, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses as ambiguous a dotted call of an object's method that implements a conditionally inherited abstract method, where the condition holds: `Lst[\Num\](Num(1)).lt(Lst[\Num\](Num(2)))` for `object Lst[\E\](a: E) extends { Ord[\Lst[\E\]\] where { E extends Ord[\E\] } }`
- Reproducer: `ProjectFortress/compiler_tests/XXXCondExtendDottedMemberCall.test`
- Notes: siblings: R-773. 'Ambiguous method invocation Lst[\Num\].lt: of the declarations applicable to an argument of type Lst[\Num\], none is more specific than every other: T->Boolean; Lst[\E\]->Boolean.' The same call on an unconditional entry passes, and walk runs this one and prints true. Not traced: the candidates hold `Ord`'s abstract `lt` at the instance beside `Lst`'s own, which nothing orders as the implementation of the other. Workaround: call a generic function bounded by the trait, as `less[\T extends Ord[\T\]\](x: T, y: T): Boolean = x.lt(y)`.

## Row 1408, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a size of 2^31 or more that a callee reads as a value where it infers it at the call, or the callee is overloaded, a method or another component's: `sz64(Box[\2147483648\](0))` for `sz64[\nat k\](b: Box[\k\]): ZZ64 = k` compiles, and the run raises IntegerOverflow
- Reproducer: `ProjectFortress/compiler_tests/SizeAsValueOverflowCompiled.test`
- Notes: siblings: R-962. By the curator's answer a size used as a value that does not fit a ZZ32 is refused where the checker knows it, else raises IntegerOverflow. `TypeWellFormedChecker.sizesReadAsValues` (at 798b60d5aa) refuses a written static argument of the unit's own generic function; an inferred size, a method's, an imported function's and an object's are not seen, nor a written size at a name of several declarations: `over[\2147483648\](1)` for `over[\nat k\](x: ZZ32): ZZ32 = k` beside `over[\nat k\](x: String)` compiles and raises IntegerOverflow. The reproducer asserts today's run-time IntegerOverflow.

## Row 1409, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk the names `Boolean` and `Char` used as values answer their native objects' defaults: `x: Object = Boolean` binds `true` and `Char` the character 0, where a type of many values is no singleton object and its name denotes no value
- Reproducer: `ProjectFortress/tests/XXXBooleanTypeAsValueWalk.fss`
- Notes: siblings: R-1082. `BuildNativeEnvironment.forObjectDecl1` binds each singleton of the native component `FortressBuiltin` to a lazy cell that runs its constructor (`interpreter/evaluator/BuildNativeEnvironment.java:165-179` at df427423da); the seven number types are bound instead to `BuildEnvironments.TypeOfManyValues`, which `Evaluator.forVarRef` refuses, 'ZZ32 is a type of many values, not a value.'; the repair adds `Boolean` and `Char` to that set. Run at df427423da: `Boolean` prints `true`, `Char` a NUL.

## Row 1410, opened

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses an array literal that writes its element type alone, `[[\RR64\] 1 2 3]`, 'Explicit static arguments do not match the required arguments for Array1': it reads them as the array type's whole list, where walk builds the literal at that element type
- Reproducer: `ProjectFortress/one_library_tests/XXXArrayLiteralElementTypeArgChecker.test`
- Notes: siblings: R-12, R-1245. The batch's default reads one written static argument as the literal's element type, as the team's walk test writes it (`tests/explicitStaticArgsToAggregates.fss:19`); the team's checker asks the whole list, the element type then each axis's lower bound and size (`scala_src/typechecker/impls/Misc.scala:880-897`, `:962-990` at 53695240bd), and with it gives a literal of several elements no type (`:990`). The grammar (`aggregate.tex:27`) gives the static arguments no meaning. Open: whether the whole-list form stands beside the element type alone.

## Row 1411, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: on the compiled path a dotted call on a receiver assumed at a trait whose method is abstract, with an argument that is no assumption, as `(O asif S).tag("d")`, and a getter read on such a receiver, `(O asif S).nm`, run the object's body, where walk refuses both at the call
- Reproducer: none
- Notes: siblings: R-941, R-818. On the base 4fda056c14, `old-fortress.sh compile` then `run`, `S` with an abstract getter `nm` and an abstract `tag(s: String)`, `O extends S` with bodies: 'O tag d', 'O nm', 'PASS'. Rung C's refusal (`scala_src/typechecker/impls/Functionals.scala`, `checkMethodInvocation`, fe08a1a1a0) reads only a call whose receiver and every argument are assumptions, so the dotted call stays accepted, read in the code; the getter's path is not traced. Item 422 makes it a static error; walk's tests: `AsIfAbstractDottedRefusedWalk`, `AsIfAbstractGetterRefusedWalk`.

## Row 1412, opened

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk an untyped array literal whose elements are arrays stops, 'Can't infer element type for array construction': `u = [1 2]; v = [3 4]; w = [u v]`, where at a declared type, `w: ZZ32[4] = [u v]`, the vectors are pasted
- Reproducer: `ProjectFortress/tests/XXXArrayPasteUntypedWalk.fss`
- Notes: siblings: R-49, R-105, R-12. Run on the base 4fda056c14 and on the head alike. Since R-12's fix builds a literal that writes its element type as an array, `[ [[\RR64\] 1 2] [[\RR64\] 3 4] ]` stops the same way, where the base pasted its pieces at `ZZ32` with no error; an element that is an array is pasted (`aggregate.tex:180-184`). `Numerals.pasteDefault` keeps the paste where an element is an array (`interpreter/evaluator/values/Numerals.java:317-326`), and the untyped binding refuses it (`interpreter/evaluator/LHSEvaluator.java:267`).

## Row 1413, opened

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk an untyped array literal of a typed value beside a numeral that does not convert into the value's type is built at their join: `[k 2.5]` for `k: ZZ32` is a `PrimitiveArray[\Number,2\]`, where the elements meet as a type parameter's arguments do, at `RR64`
- Reproducer: `explorations/compile-ladder/rung-spec-triage-export/probes/ProbeArrayLiteralElementType.fss`
- Notes: siblings: R-1373, R-1317. 'RHS expression type PrimitiveArray[\Number,2\] is not assignable to LHS type Array1[\RR64,0,2\]' at the probe's `wm: RR64[2] = mixed` (at 4fda056c14). `Numerals.meet` (`interpreter/evaluator/values/Numerals.java:813`) meets numerals beside typed values only at a typed value's type that each numeral converts into, else at the join; the whole-type rule of `basic/inference.tex` chooses among the types the elements convert into, `RR64` here (2.5's tie reads `RR64`). Workaround: write the place's type, `m: RR64[2] = [k 2.5]`, which walk builds at `RR64`.

## Row 1414, opened

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: design limit (walk).
- Claim: under walk an untyped array literal of values none of whose types is narrowest is built at their join, where the text gives their union: `[Ci Sq]` for two objects of a trait `Sh` binds to an `Sh[2]`, which the compiled checker refuses, 'Right-hand side has type Array1[\OR(Ci,Sq),0,2\]'
- Reproducer: `explorations/compile-ladder/rung-spec-triage-export/probes/ProbeArrayLiteralNoNarrowest.fss`
- Notes: siblings: R-1373, R-1413. Walk instantiates a library array at a named type, so `Numerals.meet` (`interpreter/evaluator/values/Numerals.java:813`, at 4fda056c14) takes the join of the elements' run-time types; the text keeps the original's union, the narrowest type that holds every element. Walk takes the checker's types only after the switch-over. Workaround: write the place's type, `ws: Sh[2] = [Ci Sq]`.

## Row 1415, opened

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker types an untyped array literal of typed values alone at the union of their types, converting none: `[k l]` for `k: ZZ32` and `l: ZZ64` is an `Array1[\OR(ZZ32,ZZ64),0,2\]`, where the elements meet as a type parameter's arguments do, at `ZZ64`
- Reproducer: `explorations/compile-ladder/rung-spec-triage-export/probes/ProbeArrayLiteralElementType.fss`
- Notes: siblings: R-1373, R-1245, R-1416. `FORTRESS_LIBRARY=one bin/fortress typecheck` on the probe at 4fda056c14: 'Right-hand side has type Array1[\OR(ZZ32,ZZ64),0,2\], but declared type is Array1[\ZZ64,0,2\].' `numeralMeeting` (`scala_src/typechecker/impls/Functionals.scala:1494`) meets the elements only where a numeral is among them; typed elements alone keep their union. Walk builds `ZZ64`.

## Row 1416, opened

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: at a place whose declared type is an array type the compiled checker converts a literal's numerals into the element type but types the literal at the union of its other elements' types, so it refuses `ws: Sh[2] = [Ci Sq]` for objects of `Sh` and `m: RR64[2] = [k 2.5]` for `k: ZZ32`, which walk runs
- Reproducer: `explorations/compile-ladder/rung-spec-triage-export/probes/ProbeArrayLiteralTypedPlace.fss`
- Notes: siblings: R-1378, R-1415, R-1245. `FORTRESS_LIBRARY=one bin/fortress typecheck` on the probe at 4fda056c14: 'Right-hand side has type Array1[\OR(Ci,Sq),0,2\], but declared type is Array1[\Sh,0,2\].', and the same at `Array1[\OR(ZZ32,RR64),0,2\]` and `Array1[\OR(ZZ32,ZZ64),0,2\]`. `SArrayElements` passes the expected element type to the numerals only (`scala_src/typechecker/impls/Misc.scala`, `arrayElementType`). Past the checker the code generator stops at the literal (R-1245).

## Row 1417, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (specification).
- Claim: the export section lets a component's trait declare a method that its api does not export, where the compiled export check refuses one that has no body and is not private, by the team's 2012 rule: 'Asbtract method k ... is not declared in the API'
- Reproducer: `explorations/compile-ladder/rung-spec-triage-export/probes/ProbeAbstractMethodNotExported.fss`
- Notes: siblings: R-770, R-637, R-841. The text: "A satisfying trait or object declaration may contain method and field declarations not exported by the API". `allAbstractsMadePublic` (`scala_src/typechecker/ExportChecker.scala`) is Tristan King's "the export checker ensures that abstract method are revealed in API" (`aadfc4befe`, 2012-05-03); a private member is spared since R-637's fix. Walk compares no component with its api and runs the probe (R-841). The repair is text: state the 2012 rule beside the sentence.

## Row 1418, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker accepts a `typecase` tuple clause that writes a name that names no type beside an element with an identifier, as `x` in `(x, k: ZZ32) =>`, which the parser reads as a binder without a type, where the grammar reads the bare name as a type, undefined, and refuses the clause
- Reproducer: `explorations/compile-ladder/rung-spec-triage-export/probes/ProbeTypecaseBareUndefinedName.fss`
- Notes: siblings: R-964, R-1064. `fortress typecheck` on the probe exits 0 with no error at 4fda056c14 and on rung C's build (03d961ffc5), whose disambiguator refuses an undefined name in a tuple arm of types alone (R-1064, the review queue's item 592: an undefined name in a tuple arm is refused); here `PatternPlainParam` takes the bare `BindId` as a binder (`parser/MayNewlineHeader.rats`). Walk stops when the clause runs, 'typecase match failure!', as the code generator does (R-964). Workaround: name a type, or give the element its identifier and type.

## Row 1419, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: library bug (tests).
- Claim: `tests/maybeTest.fss:38` and `tests/naturalsTest.fss:38` are ill-typed under the static rules, which walk does not check: `fail(x)` for `x: ZZ32`, in a `for` over `Nothing[\ZZ32\]`, passes a `ZZ32` where `fail` takes a `String`, so the compiled checker refuses the loop
- Reproducer: `ProjectFortress/tests/maybeTest.fss`
- Notes: siblings: 1274, 1397, 747. Step 7 of climb batch 39d's gate, one library, at `:36`: 'Could not check method invocation Nothing[\ZZ32\].loop', 'Could not check call to function fail', '[\T\]String->T is not applicable to an argument of type ZZ32.' (`fail[\T\](s:String):T`, `Library/FortressLibrary.fsi:37`). Walk never runs the line: a `Nothing` generates no element. The two files differ only in their component's name and one space. The same runs refuse `:21-24` (R-747); under the prelude `NOTIN` at `:33`, `:35`, which the prelude does not declare, and `__cond` (R-463) refuse them. Fix: `fail("" \|\| x)`.
