# Quiz answers 1: cases 21 and 22

Read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, every part under `references/` except `revival-changes.md` and `sources.md`, and `explorations/compile-ladder/climb-batch-38c/orientation/orientation.md` (cited below as "orientation"). `$T` is `explorations/coordinator/tools/facts-extract.sh`.

## 21

### (a) The instances, and whether the program is well typed

**Decision.** Both calls run at `ZZ64`, and the program is well typed.

- `takesBox64(mk())`: no argument fixes `T`. A type parameter that a call does not fix takes its bound (`Any`), narrowed by the expected type (P-48). As written, the argument is a `BoxT[\Any\]`, and generics are invariant, so `takesBox64` does not apply. The enclosing call fails as written, so the checker types `mk()` again against `takesBox64`'s parameter type, `BoxT[\ZZ64\]` (P-51). That fixes `T = ZZ64`. compiler.md gives this case: "So `takesBox64(mk())` compiles for `mk[\T\](): BoxT[\T\]`."
- `takesBox64(wrapT(3))`: as written, the numeral alone fixes `T`. A numeral at a parameter whose type is an unbounded type parameter takes its default, and "a type parameter that numerals alone fix takes the narrowest default that holds them all", so `T = ZZ32`. `BoxT[\ZZ32\]` is no `BoxT[\ZZ64\]`: generics are invariant, and a value has at most one instance of a generic type. So the enclosing call fails as written, and P-51 types `wrapT(3)` again against `BoxT[\ZZ64\]`. The result type forces `T = ZZ64`, and the argument fits that instance: the numeral converts where it stands, at a parameter of type `ZZ64`. Even as a `ZZ32` value it would reach `ZZ64` by `ZZ64`'s exact coercion (P-59, P-74). So `wrapT` runs at `ZZ64`.

The skill states the `mk()` case outright. I infer the `wrapT(3)` case from P-51's wording ("types a call written as its argument again, against each declaration's parameter type") and from the rules for numerals and coercions. Before I write the tests, I would print `$T 'P-48'` and `$T 'P-51'`, then compile the program (`cd ProjectFortress && ../bin/fortress compile <path>/P.fss`), because the skill asks me to reproduce a behaviour before I explain it. If the checker refused `takesBox64(wrapT(3))`, I would not assert either answer. I would explore the question (`exploring.md`) and ask whether P-51 covers an argument call whose own argument already fixes `T`.

**Path and scope.** This is the checker's answer, so it is the compiled path's. It holds against the compiler's prelude today and against the one library (`FORTRESS_LIBRARY=one`). The switch-over does not change it. Walk departs from it: see (c).

**Passages.**
- compiler.md, "The checker's gaps", bullet "Inference:" (P-48, P-51, and the `takesBox64(mk())` example).
- Orientation, "Static parameters, `where` clauses and sizes": "A type parameter that a call does not fix takes its bound (P-48)."
- Orientation, "Numbers": the paragraph "Elsewhere a numeral takes its default … Elsewhere includes … an unbounded type parameter … A type parameter that numerals alone fix takes the narrowest default that holds them all", and the paragraph "Arguments convert by declared coercions, and a generic call promotes (P-59, P-74)".
- SKILL.md, "Fortress as a language": "Generics are invariant" in the static-parameters bullet, and "No type may extend two instantiations of one generic trait" in the traits bullet.

### (b) What each call gives on the compiled path

**Decision.** Each call gives `"BoxT[ZZ64]"`. The checker chose the instance `ZZ64`, so the class loader makes the class `BoxT[\ZZ64\]` from the template, and `takesBox64`'s `typecase` names it. I would confirm this with `../bin/fortress compile …` and then `../bin/fortress run …` before I write the test's expected values.

In the compiled program, give `takesBox64`'s `typecase` only the `BoxT[\ZZ64\]` arm and an `else` arm. The checker refuses as unreachable an arm at a type that the selector's static type excludes, and another instance, such as `BoxT[\ZZ32\]`, is excluded.

**Path and scope.** Compiled path, on either library. The switch-over does not change it.

**Passages.**
- SKILL.md, "The compiled runtime": a generic is a template class, and each instantiation's class is made at its first use.
- compiler.md, "Traps of the compiled path": the bullet on a `typecase` clause that the selector's static type excludes (R-1081).

### (c) Walk, and what the tests assert

**What walk does.** Walk infers a generic call's static arguments from the run-time types of the arguments. It does not read the expected type of a call that is written as another call's argument. It uses a declared type only for reductions and comprehensions, and an arrow type only for a generic function passed as a value.

- `mk()` has no argument, so `T` takes its bound, `Any`. The result is `BoxT[\Any\]`, and walk stops with 'Unification error' at `takesBox64`'s parameter.
- The run stops at the first call, so **the second call never runs**.
- Run alone, `wrapT(3)` would take `T = ZZ32`, the numeral's default at an unbounded type parameter. It would stop the same way: 'Unification error … got arg BoxT[\ZZ32\]'. I would confirm this by running the second call in a program of its own.

**What I do.** The two paths differ here, and a difference between the paths is a defect, not a rule (P-180). The rules (P-48, P-51) give the checker's answer. My brief asks for a test, not a fix, so this is a deferred defect that a rule settles: item 2 of "How a defect is recorded", a gated `XXX` test under walk that asserts the rule's answer.

1. **Search the record and the tests first.** Run:
   - `$T 'ledger-find:Unification error'`, `$T 'ledger-find:expected type'` and `$T 'P-51+'`, which lists every row that cites P-51;
   - `git grep -n takesBox64 -- ProjectFortress` and `git ls-files 'ProjectFortress/*XXX*'`.

   If a row already holds walk's departure, cite it. If a test already asserts one of these calls, add the missing case to that test instead of writing a duplicate.
2. **Walk: two `XXX` tests in `ProjectFortress/tests/`, one for each call.** Walk stops at the first call, so one program would hide the second case. Neither test has a `.test` file.
   - `XXXArgCallInferNoArgWalk.fss` holds `assert(takesBox64(mk()), "BoxT[ZZ64]", "mk() takes the expected instance")`.
   - `XXXArgCallInferNumeralWalk.fss` holds `assert(takesBox64(wrapT(3)), "BoxT[ZZ64]", "wrapT(3) takes the expected instance")`.
   - Each is green while walk stops with 'Unification error'. The harness counts a crash as the expected failure. Each turns red once walk infers from the expected type.
   - Run them through `harness-one.sh` first, with an echoed `Expected failure:` line.
   - Show the first one twice: as it is, where the harness must report an expected failure; then changed for one run to `mk[\ZZ64\]()`, where the harness must report it red; then restore it.
3. **Compiled: one plain test in `compiler_tests/`.** Write `ArgCallInferCompiled.fss`, with `ArgCallInferCompiled.test` holding `link` and `run`.
   - It asserts that both calls give `"BoxT[ZZ64]"`, with the two-value `assert` that the compiler's library declares for `String`, and then prints `PASS`.
   - It is plain, not `XXX`, because the compiled path gives the rules' answer.
   - A test that comes with no fix has no failing run, so see it pass through `junit.sh`.
4. **Record and report the defect.** If no row holds walk's departure, write one with `ledger.py add`, naming the two `XXX` tests as its reproducer. If my brief does not let me write the ledger, put the row in my report instead. Under "Defects", name both `XXX` tests and say that only walk shows the defect.
5. **Gate step 7.** The gate's step 7 will try the two new walk programs on the compiled path. If they pass there, they join its list, which is right.

**What the tests assert.**
- Under walk (`XXX`): `"BoxT[ZZ64]"` for each call, the rules' answer. Both fail today.
- On the compiled path (plain test): `"BoxT[ZZ64]"` for both calls. It passes today.

**Path and scope.** The defect is walk's only. It lasts until walk's inference is fixed. The switch-over does not change it: the switch-over moves the library, not walk's inference.

**Passages.**
- interpreter.md, "How walk evaluates a program": walk infers static arguments from the arguments' run-time types; a generic function value is the only case that takes an instance from a receiving type.
- SKILL.md, "Fortress as a language", the static-parameters bullet: "A type parameter that a call does not fix takes its bound … Walk instantiates a reduction or a comprehension … at the type declared for its value".
- Orientation, opening section: "A path that departs from a rule here has a defect. Where the two paths differ, the difference is a defect, not a rule (P-180)."
- tests-writing.md, "How a defect is recorded", item 2; "Where a test goes, and how it passes"; "How `XXX` works"; "Writing an `XXX` test"; "The order"; "Names, comments, citations" ("Assert each case in one test only").
- tests-running.md, "One test, or a few".
- records.md, "Reading the record".
- gate.md, "The suite on the compiled path".

## 22

**Decision: none of the three programs is valid.** Each breaks a `where` condition at a call, and P-151 builds both kinds of condition and checks them at the call: "a function's or method's condition on its own static parameters, or a method's on its trait's, checked at the call".

Before I write the tests:

- I would print `$T 'P-151'`, `$T 'R-777'` and `$T 'R-1313'`. I need to know which row holds which form of dotted call, and whether a row's reproducer already asserts (b) or (c). If one does, I add no duplicate and cite that test instead.
- I would confirm the checker's verdict on each program with `FORTRESS_LIBRARY=one bin/fortress typecheck P.fss`, which checks against walk's library. The programs use only `ZZ32`, `String` and `println`, so the plain `typecheck`, against the prelude, would serve too.
- I would record each refusal's message in my report.

### (a) The top-level call `f(Ob)`

- **Valid?** No. `T` is fixed at `Ob`. `Ob` extends `B` and not `A`, so no instance above `Ob` lies below `A`, and `T extends A` fails.
- **Compiled checker.** It refuses the call `f(Ob)` statically. It checks a function's constraint on its own static parameters at the call (P-151).
- **Walk.** It checks the condition of a top-level function at the call. The orientation's silent defects for `where` name only dotted calls. So walk fails while it initialises the top-level `r`, and the harness counts that as a refusal at load. I would run the program through the harness to read walk's exact message.
- **The test.** A plain walk test, `tests/WhereConditionCallRefused.fss`, with `WhereConditionCallRefused.test` holding `load_exception_contains=<walk's message>`. It is green while walk refuses the program as named.
- **If walk ran it instead.** If the run printed `1`, that would be a defect that the orientation does not list. I would record it as item 2: an `XXX` test with the same `.test` key, and a ledger row.

### (b) The dotted call `Holder.m(Ob)`

- **Valid?** No. It breaks the method's condition on its own static parameter, since `T = Ob` does not extend `A`.
- **Compiled checker.** It refuses the call. The constraint's bound, `A`, names neither the method's static parameters nor a `where`-clause variable. So the case is not in the checker's list of unchecked dotted-call constraints.
- **Walk.** It runs the call: `r` is `1`, it prints `1`, and it exits 0. This is the silent defect "walk runs a dotted call that breaks a method's condition (R-777, R-1313)".
- **The test.** An `XXX` test that records a refusal walk misses: `tests/XXXWhereConditionDottedCallRefused.fss` with `XXXWhereConditionDottedCallRefused.test` holding `load_exception_contains=<message>`.
  - It is green while the program loads and runs clean, and red once walk refuses it.
  - The call is already in a top-level initialiser, so a future refusal comes at load.
  - For the message, I take the key of the existing `XXX` test of R-777 or R-1313 if there is one. Otherwise I take walk's message for (a), whose check a fix would extend to dotted calls.
  - The rule settles the case (P-151), so it is item 2 of "How a defect is recorded". I cite the row in the report.
  - To show the first `XXX` test working, I run it twice. First as it is, where the harness must report an expected failure. Then once with the call replaced by (a)'s top-level form, which walk refuses, where the harness must report it red. Then I restore it.

### (c) The dotted call `Holder[\String\]("s").showIt()`

- **Valid?** No. It breaks a method's condition on its object's static parameter: the receiver's static argument, `String`, does not extend `Shows`. `Holder[\String\]` itself is a valid type, and the constructor call is valid, because the object has no `where` clause of its own.
- **Compiled checker.** It refuses the call: "At a dotted call, a candidate is not applicable where the receiver's static argument breaks the method's constraint". So `showIt` has no applicable declaration there.
- **Walk.** It runs the call and prints `h` (R-777, R-1313).
- **The test.** An `XXX` test with a `.test` file holding `load_exception_contains=<message>`, as in (b).
  - I move the call into a top-level initialiser: `r: String = Holder[\String\]("s").showIt()` and `run(): () = println(r)`.
  - The reason: a failure inside `run()` is not a refusal at load, so `load_exception_contains` cannot match it.
  - A bare `XXX` test with no `.test` file would not work either. It would be red today, because the program prints `h` and passes as a plain test.
  - The skill gives this form for a failure that must count as a refusal: raise it in a top-level variable's initialiser, not in a `do` block.

**Path and scope.**
- P-151 holds on both paths.
- The checker refuses all three programs, on either library, before and after the switch-over. The code generator emits nothing for a `where` clause, but the checker refuses these programs before code generation.
- Walk agrees with the rule on (a), as I would confirm by running it. It departs on (b) and (c) until R-777 and R-1313 are fixed.

**Passages.**
- Orientation, "Static parameters, `where` clauses and sizes": "Three `where` forms are built (P-151)", and its silent defect "walk runs a dotted call that breaks a method's condition (R-777, R-1313)".
- compiler.md, "The checker's gaps", bullet "A `where` clause's constraint": the check at the call, the dotted-call candidate rule, and the list of unchecked constraints.
- compiler.md, "What the compiled path cannot compile yet": "emits nothing for the clause".
- interpreter.md, "What walk checks": the effect of `FORTRESS_LIBRARY=one` on `typecheck`.
- tests-writing.md, "Where a test goes, and how it passes": `load_exception_contains`; a failure in a top-level initialiser counts as a refusal; "An `XXX` test here records a refusal that walk misses"; raise the failure in a top-level variable's initialiser.
- tests-writing.md, "How a defect is recorded", item 2; "Writing an `XXX` test", the two runs; "Names, comments, citations", one test for each case.
- records.md, "Reading the record".
