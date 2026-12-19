<!-- Quiz answers of a fresh reader (cases file: quiz-cases.txt, case 22), from CLAUDE.md, the fortress-repo skill's core and area parts, and orientation.md only. -->

# Quiz answers: case 22

Sources read: `CLAUDE.md`; `.claude/skills/fortress-repo/SKILL.md`; every area part under `.claude/skills/fortress-repo/references/` except `revival-changes.md` and `sources.md`; the orientation, `explorations/compile-ladder/climb-batch-42/orientation/orientation.md`. Nothing was run: each behaviour below is what those texts say, and the decision says which run confirms it before a test is written.

## Question 22: four walk tests of a `where` condition

### Decision

**Validity.** None of the four programs is valid. Each call breaks a built `where` form at static arguments that are known at the call:

- (a) `f(Ob)`: `T` must be a supertype of `Ob` (`Ob`, `B`, `Object`, `Any`) that extends `A`. None does. This is a function's condition on its own static parameter, checked at the call.
- (b) `Holder.m(Ob)`: the same constraint, on a dotted method's own static parameter. Checked at the call.
- (c) `Holder[\String\]("s").showIt()`: a method's condition on its object's static parameter. The receiver's static argument, `String`, does not extend `Shows`.
- (d) `Holder[\0\](1).lowHalf()`: a size condition. Its size is the numeral `0`, so it is decided at the call, and `0 > 0` is false.

**What each path does (by the texts; confirmed by a run first, below).**

| | Valid | Walk | Compiled checker |
|---|---|---|---|
| (a) | no | refuses at the call. The call is in the initialiser of the top-level `r`, so the refusal is a refusal at load. | refuses the call `f(Ob)` |
| (b) | no | **silent defect (R-777, R-1313):** runs the dotted call, prints `1`, exits 0 | refuses the call `Holder.m(Ob)`. The bound `A` names no static parameter, so this case is not among the checker's listed gaps. |
| (c) | no | **silent defect (R-777, R-1313):** runs the dotted call, prints `h`, exits 0 | refuses: at a dotted call, a candidate is not applicable where the receiver's static argument breaks the method's constraint |
| (d) | no | refuses at the call, so at load. No named departure covers a size condition, so the rule holds on walk too. | refuses: the size condition is decided at the numeral `0` |

On the compiled path, the checker is the only check. The code generator compiles a declaration with a `where` clause and emits nothing for the clause, so compiled code would never check one at run time. None of the four clauses introduces a `where`-clause variable, so the run-time `NoClassDefFoundError` of R-867 does not apply.

**Steps before writing.**

1. Read the record (`T=explorations/coordinator/tools/facts-extract.sh`):
   - `$T 'P-151'`: the decision on the built `where` forms.
   - `$T 'R-777'` and `$T 'R-1313'`: which row is the method's own static parameter (b) and which the object's (c), and what each row's reproducer cell names.
   - `$T 'ledger-find:where clause'` and `$T 'ledger-find:where size*'`: any row on (a) or (d).
   - `git grep -l 'where *{' ProjectFortress/tests/`: an existing test of the same case. If a row's reproducer or an existing test already asserts a case, I add no second test of it ("Assert each case in one test only") and cite that test instead.
2. Reproduce before writing (setup lines of `build-and-caches.md` in each call). Write the four programs in their test files, without their `.test` files yet, and run them through the harness in one JVM:

       explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h22 \
           ProjectFortress/tests/WhereFunctionConstraintRefused.fss \
           ProjectFortress/tests/XXXWhereMethodConstraintRefused.fss \
           ProjectFortress/tests/XXXWhereReceiverConstraintRefused.fss \
           ProjectFortress/tests/WhereSizeConditionRefused.fss

   Read walk's message for (a) and (d). For the whole diagnostic, run `cd ProjectFortress && ../bin/fortress -debug stacktrace tests/X.fss`. Then run the checker against walk's library on each program: `cd ProjectFortress && FORTRESS_LIBRARY=one ../bin/fortress typecheck tests/X.fss`. With the variable, `typecheck` checks against the interpreter's library. Record each refusal's text.
3. If a run differs from the table, it is a finding:
   - If walk runs (a) or (d), that is a departure the orientation does not name. Search the ledger, then record it under item 2 of "How a defect is recorded": the rule settles it, so turn that test into an `XXX` test as for (b). Report it under Defects.
   - If walk refuses (b) or (c), the rows may be fixed. Read the rows' status, and write plain tests as for (a).

**The tests.** Each goes in `ProjectFortress/tests/`, which is gated with no `.test` file needed. Each has one comment line saying what it checks, with no pointer to the record. Each is a gated walk test whose `.test` file names a refusal at load. Programs (a) and (b) declare `trait A end`, `trait B end` and `object Ob extends B end`.

- **(a) Plain test with a load refusal:** `WhereFunctionConstraintRefused.fss`, component `WhereFunctionConstraintRefused`. It holds the program as the question gives it: `f[\T\](x: T): ZZ32 where { T extends A } = 1`, `r: ZZ32 = f(Ob)` and `run(): () = println(r)`. Beside it, `WhereFunctionConstraintRefused.test` holds `load_exception_contains=<words of walk's refusal, read in step 2>`.
  - It asserts that walk refuses the program while the top-level variables are initialised, with the rule's refusal.
  - No fix comes with it, so it has no failing run. I see it green through `harness-one.sh` with both files named.
- **(b) `XXX` test of a refusal walk misses:** `XXXWhereMethodConstraintRefused.fss`, component `XXXWhereMethodConstraintRefused`. It holds the program as given: `object Holder` with `m[\T\](x: T): ZZ32 where { T extends A } = 1`, `r: ZZ32 = Holder.m(Ob)` and `run(): () = println(r)`. Beside it, `XXXWhereMethodConstraintRefused.test` holds `load_exception_contains=<the same words as (a)'s key>`.
  - It asserts the rule's answer, a refusal at load. The rule settles the case (P-151), so this is item 2: an `XXX` test, not item 3's test of today's behaviour.
  - It is green while walk loads it and runs it clean, printing `1`, and red once walk refuses it. Then it is promoted.
  - It is the first `XXX` test that the work adds, so I show it through the harness twice. First as it is: an expected failure. Then changed for one run so that walk refuses it, by replacing the dotted call with (a)'s top-level `f(Ob)`: red. Then I restore it.
  - It must not be written as a plain test that asserts the printed `1`. That would pin the defect.
- **(c) `XXX` test of a refusal walk misses:** `XXXWhereReceiverConstraintRefused.fss`, component `XXXWhereReceiverConstraintRefused`. It declares `trait Shows show(): String end` and `object Holder[\T\](x: T)` with `showIt(): String where { T extends Shows } = "h"`.
  - I move the call into a top-level binding: `r: String = Holder[\String\]("s").showIt()` and `run(): () = println(r)`. Beside the program, `XXXWhereReceiverConstraintRefused.test` holds the same key as (b).
  - It asserts a refusal at load. Today walk runs it and prints `h`, so the test is green as an expected failure. It turns red once walk refuses.
  - Why I move the call (a decision, below): with the call inside `run()`, as the question writes it, the program passes as a plain test today. An `XXX` file without a `.test` would then be red. A `.test` key could not name the refusal either, because a failure inside `run()` is not a refusal at load.
- **(d) Plain test with a load refusal:** `WhereSizeConditionRefused.fss`, component `WhereSizeConditionRefused`. It holds the program as given: `object Holder[\nat b\](x: ZZ32)` with `lowHalf(): ZZ32 where { b > 0 } = x`, `r: ZZ32 = Holder[\0\](1).lowHalf()` and `run(): () = println(r)`. Beside it, `WhereSizeConditionRefused.test` holds `load_exception_contains=<words of walk's refusal, read in step 2>`.
  - It asserts that walk refuses at load, as for (a).
  - If step 2 shows that walk runs it, it becomes `XXXWhereSizeConditionRefused` with the same key, under item 2, and is reported as a defect.

No test compares printed output, and no expected-output file is added. The checker's refusals are not part of these walk tests: the brief asks for walk tests. If a brief asked to pin them, the form would be a plain `compiler_tests/` test with `compile` and `compile_err_contains=<the refusal's text>`.

**Decisions** (no decision of the curator covers them):

- **(c)'s call moves into a top-level binding.** The alternative is to keep it in `run()`, which no harness key can turn into a gated expected failure. The evidence is `tests-writing.md`, "Where a test goes, and how it passes".
- **The `XXX` keys of (b) and (c) use the words of walk's refusal of the same rule in (a).** The alternative is to guess the words of a future dotted-call refusal. The key is set to the fix's actual message when the test is promoted.

### Path and scope

- **Walk.** Today walk refuses (a) and (d) at load, and runs (b) and (c) silently (R-777, R-1313). The check is dynamic: walk checks no static types, and the condition is checked at the call.
- **Compiled checker.** It refuses all four, against the interpreter's library (`FORTRESS_LIBRARY=one`) and against the compiler's prelude alike. The programs use only `println` on a `ZZ32` and a `String`, both `Object`s, so the prelude's limits do not touch them.
- **Compiled code.** It checks no `where` clause at run time on either library.
- **After the switch-over.** Walk runs the static checker too (P-12). Then (b) and (c) would be refused statically under walk, their `XXX` tests turn red, and they are promoted, if a fix of walk's dynamic check has not promoted them earlier.

### Passages relied on

- `orientation.md`, "Static parameters, `where` clauses and sizes":
  - "Four `where` forms are built (P-151)", the second bullet ("a function's or method's condition on its own static parameters, or a method's on its trait's, checked at the call") and the fourth ("a size condition or equation, decided wherever its sizes are numerals");
  - "**Silent defects:** ... walk runs a dotted call that breaks a method's `T extends SomeTrait` constraint (R-777, R-1313)".
- `orientation.md`, opening paragraphs: "A rule holds on both paths unless it names one." "A path that departs from a rule here has a defect. ... Record or fix it as `tests-writing.md`, 'How a defect is recorded', says." "A passage marked 'Silent defect' names a defect that gives no error on at least one path."
- `references/compiler.md`, "The checker's gaps", "A `where` clause's constraint":
  - the checker checks a function's or functional method's constraint on its own static parameters at the call;
  - "At a dotted call, a candidate is not applicable where the receiver's static argument breaks the method's constraint";
  - the unchecked cases are only bounds that name the method's own static parameters or a `where`-clause variable, and R-1465.
- `references/compiler.md`, "The checker's gaps", "Sizes:": sizes compare by their written form after numeral arithmetic.
- `references/compiler.md`, "What the compiled path cannot compile yet": the code generator "compiles a declaration whose own header or `extends` entry has a `where` clause, and emits nothing for the clause", and R-867 for a clause that introduces a `where`-clause variable.
- `references/tests-writing.md`, "Where a test goes, and how it passes":
  - a `.test` beside the `.fss` with `load_exception_contains`;
  - "A failure while the top-level variables are initialised ... counts as a refusal";
  - "An `XXX` test here records a refusal that walk misses: it is green while the program loads and runs clean, and red once walk refuses it."
- `references/tests-writing.md`:
  - "How a defect is recorded", item 2;
  - "Writing an `XXX` test", the two runs of the first `XXX` test;
  - "The order", where a test with no fix has no failing run;
  - "Names, comments, citations", one comment line and each case asserted in one test only;
  - "How `XXX` works", where an `XXX` test without a `.test` is green only when it fails as a plain test would.
- `SKILL.md`, "Rules for every task": reproduce a behaviour before you explain it, and look for a defect's ledger rows before you investigate it. `SKILL.md`, "The phases", item 5: walk runs the checker after the switch-over (P-12).
- `references/records.md`, "Reading the record": the `$T` queries.
- `references/tests-running.md`, "Interpreter tests": `harness-one.sh` and the direct run with `-debug stacktrace`.
- `references/interpreter.md`, "What walk checks": with `FORTRESS_LIBRARY=one`, `fortress typecheck` checks against walk's library.
