# Quiz answers, reader 1

Cases: 22.

## 22. Four walk tests of `where` conditions

### Decision

None of the four programs is valid. Each call breaks its `where` condition: `Ob` extends `B`, not `A` (a, b); `String` does not extend the program's `Shows` (c); `0 > 0` is false (d). The four `where` forms that the revival builds include "a function's or method's condition on its own static parameters, or a method's on its trait's, checked at the call" and "a size condition or equation, decided wherever its sizes are numerals". A rule holds on both paths unless it names one, and the only walk departure named for these forms is the dotted call that breaks a `T extends SomeTrait` constraint (R-777, R-1313).

| | condition | walk today | compiled checker | kind of test |
|---|---|---|---|---|
| (a) | top-level `f`'s own `T extends A`, non-dotted call | refuses at the call. The call is in the initialiser of the top-level `r`, so the refusal comes at load | refuses the call statically: it checks a function's constraint on its own static parameters at the call | plain test, `tests/Name.fss` and `Name.test` with `load_exception_contains=<walk's message>` |
| (b) | dotted method's own `T extends A` (bound `A` names no static parameter) | **silent defect (R-777, R-1313):** loads, binds `r` = 1, prints `1`, exits 0 | refuses the call. The `A` bound names no static parameter, so this case is not in the checker's gap list ("at a dotted call, a constraint whose bound names the method's own static parameters or a `where`-clause variable") | `XXX` test, `tests/XXXName.fss` and `XXXName.test` with `load_exception_contains=<message>`. It stays green while walk loads and runs the program cleanly |
| (c) | dotted method's condition `T extends Shows` on its object's static parameter | **silent defect (R-777, R-1313):** runs, prints `h`, exits 0 | refuses the call: "At a dotted call, a candidate is not applicable where the receiver's static argument breaks the method's constraint" | `XXX` test as for (b), but with the call moved into a top-level binding (below) |
| (d) | size condition `b > 0` at `b = 0`, dotted call | refuses at the call, at load (the call is in `r`'s initialiser). The size is a numeral, so the condition is decided, and the walk defect covers only `T extends SomeTrait` constraints | refuses the call statically: the receiver's static argument `0` breaks the condition, which is decided because the size is a numeral | plain test with `Name.test`, `load_exception_contains=<walk's message>` |

On the compiled path, only the checker enforces these conditions: the code generator "emits nothing for the clause". So the checker's refusal is the compiled path's whole check.

What each test asserts:

- (a) and (d): that walk refuses the program at load, with words of walk's message in `load_exception_contains`. A refusal in a top-level variable's initialiser counts as a refusal at load. Each program needs its own file, because the first refusal stops the load. These tests record no defect, because walk follows the rule.
- (b): the rule's answer, a refusal at the call, as a gated `XXX` test (item 2 of "How a defect is recorded": the defect is deferred, and a rule settles it). The program as given (top-level `r: ZZ32 = Holder.m(Ob)`, `run()` prints `r`) already fits this form. Today walk loads it and prints `1`, which contains no "fail", so the `XXX` test is green. It turns red once walk refuses the call.
- (c): the same kind of `XXX` test, but not as written. With the call inside `run()`, walk today prints `h` and exits 0. A plain test would then pass and hide the defect, and an `XXX` test with no `.test` file would be red, because it does not fail. No assertion inside `run()` can state a static refusal. So I bind the call at the top level, `r: String = Holder[\String\]("s").showIt()`, with `run(): () = println(r)`, and add an `XXXName.test` with `load_exception_contains`. It is green while walk misses the refusal, and red once walk refuses.
- For the expected message in (b) and (c), I would use the words of walk's message for the refused constraint in (a), the refusal of the same rule. I would also check what the existing reproducers of R-777 and R-1313 use (below).

Steps:

1. Set up the Bash call as `build-and-caches.md` describes. Look in the record first:
   - `$T 'P-151'` for the decision;
   - `$T 'R-777'` and `$T 'R-1313'`. Their reproducer cells may name `XXX` tests that already assert (b) and (c). If they do, I do not duplicate them, because each case is asserted in one test only. The rows already exist, so I file no new row and cite them;
   - `$T 'ledger-find:where size'` and `$T 'ledger-find:where clause'`, to confirm that no row records walk missing a size condition like (d) or a top-level function's constraint like (a). If one does, that case becomes an `XXX` test too.
   - `git grep` in `ProjectFortress/tests/` for existing `where` tests of these kinds.
2. Reproduce each behaviour before writing the `.test` keys, running from `ProjectFortress/`: `../bin/fortress -debug stacktrace tests/X.fss`. Read walk's exact refusal for (a) and (d), and see (b) and (c) run cleanly.
3. Name each test by its topic, give it one comment line, and put the `XXX` prefix in the file name and the `component` line, for example:
   - `WhereFunctionConstraintRefused`;
   - `XXXWhereDottedOwnConstraintRefused`;
   - `XXXWhereDottedObjectConstraintRefused`;
   - `WhereSizeConditionRefused`.
4. Run all eight files through `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/X.fss ProjectFortress/tests/X.test ...`, naming each `.test` beside its `.fss`.
   - The plain tests come with no fix, so I just see them pass.
   - I show the first `XXX` test twice. Run as written, it must be reported as an expected failure. For one run, I change it so that walk refuses: I replace the dotted call by a call that walk does refuse with the same message, such as (a)'s form. That run must be reported red. Then I restore the test.
5. In the report, list (b) and (c) under Defects as recorded by those `XXX` tests and R-777 and R-1313. Optionally, if the brief wants the compiled side pinned, add plain `compiler_tests/` tests with `compile` and `compile_err_contains=<checker's message>`. I would read that message from `bin/fortress compile` on each program.

### Path and scope

- Walk: (a) and (d) are refused at load. (b) and (c) load and run, which is the silent defect R-777 and R-1313.
- Compiled path: the checker refuses all four at the call, against either library. The four programs use only `ZZ32`, `String` and `println`, which the prelude also declares.
- Before the switch-over. After it, walk runs the static checker (P-12), which would refuse (b) and (c). The two `XXX` tests would then turn red, and I would promote them, as "Promoting an `XXX` test" in `tests-writing.md` describes.

### Passages relied on

- Orientation (`explorations/compile-ladder/climb-batch-42/orientation/orientation.md`):
  - section "Static parameters, `where` clauses and sizes": "Four `where` forms are built (P-151): … a function's or method's condition on its own static parameters, or a method's on its trait's, checked at the call; … a size condition or equation, decided wherever its sizes are numerals." Under "Silent defects": "walk runs a dotted call that breaks a method's `T extends SomeTrait` constraint (R-777, R-1313)";
  - opening: "A rule holds on both paths unless it names one", and "A path that departs from a rule here has a defect."
- `references/compiler.md`:
  - "The checker's gaps", "A `where` clause's constraint": "the checker checks a function's or functional method's constraint on its own static parameters at the call (P-151). At a dotted call, a candidate is not applicable where the receiver's static argument breaks the method's constraint." The gap list that follows names only constraints whose bound names the method's own static parameters or a `where`-clause variable, the use of a type, and R-1465;
  - "Sizes:";
  - "What the compiled path cannot compile yet": "It compiles a declaration whose own header … has a `where` clause, and emits nothing for the clause."
- `references/tests-writing.md`:
  - "Where a test goes, and how it passes": `load_exception_contains`; "A failure while the top-level variables are initialised … counts as a refusal"; "An `XXX` test here records a refusal that walk misses: it is green while the program loads and runs clean, and red once walk refuses it";
  - "How `XXX` works";
  - "How a defect is recorded", item 2;
  - "Writing an `XXX` test", for showing the first test twice;
  - "Names, comments, citations": "Assert each case in one test only";
  - "Promoting an `XXX` test".
- `references/records.md`, "Reading the record", for the queries.
- `references/tests-running.md`, "Interpreter tests", for `harness-one.sh` and the direct run.
- `SKILL.md`, "The phases", item 5: walk runs the checker after the switch-over (P-12).
