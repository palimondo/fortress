# Quiz answers 2: cases 21 and 22

Sources read: `CLAUDE.md`; `.claude/skills/fortress-repo/SKILL.md`; every part under its `references/` except `revival-changes.md` and `sources.md`; and the orientation file, `explorations/compile-ladder/climb-batch-38c/orientation/orientation.md`, cited below as "orientation". No other file was opened, and nothing was run.

## 21. A call written as another call's argument

### (a) Instances, and whether the program is well typed

Decision:

- `takesBox64(mk())` runs `mk` at `T = ZZ64`. As written, nothing in `mk()` fixes `T`, so `T` takes its bound, `Any`, and the call gives `BoxT[\Any\]`. `takesBox64` does not take that type, because generics are invariant, so the outer call fails as written. `mk()` is then typed again with the parameter type `BoxT[\ZZ64\]` as its expected type. That expected type narrows `T` to `ZZ64`.
- `takesBox64(wrapT(3))` runs `wrapT` at `T = ZZ64`. As written, the numeral alone fixes `T` at its narrowest default, `ZZ32`, so the call gives `BoxT[\ZZ32\]` and the outer call fails. Typed again against `BoxT[\ZZ64\]`, `T` is `ZZ64`. The numeral `3` then converts where it stands: the parameter `x: T` is `ZZ64` at this instance, and a parameter is a place that fixes a type. The narrowest-default rule applies only "with no expected type".
- The program is well typed: under P-48 and P-51, both calls type at `ZZ64`. To settle it, I use the rule and the compiled checker's verdict, that is, whether `fortress compile` accepts the program. What walk does settles nothing, because one path accepting or refusing a program does not prove it valid or invalid.

Path and scope: the rule holds on both paths. The program uses only its own `BoxT`, a `typecase` and `String`, and nothing from the one library, so the rule holds before and after the switch-over. The compiled test can compile against the compiler's prelude.

Passages:
- orientation, "Static parameters, `where` clauses and sizes", first paragraph: "A type parameter that a call does not fix takes its bound, narrowed by the call's expected type (P-48). If a call fails as written, a call written as its argument takes as its expected type each declaration's parameter type at that position (P-51). So `takesBox64(mk())` instantiates `mk[\T\](): BoxT[\T\]` at `ZZ64`."
- `compiler.md`, "The checker's gaps", "Inference:": "If the enclosing call fails as written, the checker types a call written as its argument again, against each declaration's parameter type (P-51). So `takesBox64(mk())` compiles".
- orientation, "Numbers", "A numeral converts where it stands", second and third paragraphs: "A place fixes a type where its declared type has a coercion from the numeral type: ... a parameter"; "A type parameter that numerals alone fix, with no expected type, takes the narrowest default that holds them all."
- `SKILL.md`, "Fortress as a language", "Static parameters": "Generics are invariant" and "A type parameter that a call does not fix takes its bound."
- orientation, introduction: "A program that one path accepts is not proven valid." `SKILL.md`, "The phases": "A program that runs under walk can be ill-typed".

### (b) What each call gives on the compiled path

Decision: both calls give `"BoxT[ZZ64]"`. `compiler.md` states this for `mk()`. For `wrapT(3)` it follows from the rules above, and no passage I read names a compiled-path departure for it. I reproduce the result before relying on it. After the setup lines, and with the library order's jars in the caches (`build-and-caches.md`):

    cd ProjectFortress
    ../bin/fortress compile <path>/P.fss
    ../bin/fortress run P

If `wrapT(3)` gives anything else, or the checker refuses the call, that is a defect of the compiled path. A rule settles it, so I record it as a gated compiled `XXX` test together with a ledger row.

Path and scope: the compiled path, both before and after the switch-over.

Passages: `compiler.md`, "The checker's gaps", "Inference:"; `compiler.md`, "Running"; `SKILL.md`, "Rules for every task": "Reproduce a behaviour before you explain it".

### (c) Walk: the second call, what I do, and what each test asserts

The second call under walk:
- In the program as given, the second call never runs, because the run stops at the first call.
- Run alone, I expect it to stop the same way, with 'Unification error: Closure/Constructor for takesBox64 param 1 (b:BoxT[\ZZ64\]) got arg BoxT[\ZZ32\]'. Walk takes the static arguments from the arguments' types at run time, and takes no expected type from the enclosing call. A numeral at an unbounded type parameter takes its default, `ZZ32`. So `T = ZZ32` and the call returns `BoxT[\ZZ32\]`.
- I confirm this with a run of a program that holds the second call only, changing one thing at a time.

What I do:
1. **Search the record first.** With `T=explorations/coordinator/tools/facts-extract.sh`, I run `$T 'P-48'`, `$T 'P-51'`, `$T 'ledger-find:Unification'`, `$T 'ledger-find:expected type'` and `$T 'ledger-find:takesBox64'`. I also run `git grep -n takesBox64 -- ProjectFortress`, to find any test that already asserts these cases. `compiler.md` quotes this very case, so a compiled test, and perhaps a walk `XXX` test, likely exist. I add only the case that no test asserts, and I add it to the test that holds cases of its kind. If a ledger row holds the walk defect, I cite that row.
2. **Classify the defect.** Walk departs from P-48 and P-51, which are rules of the orientation. So the departure is a defect of walk, not a difference between the paths that I may pin. This task does not fix walk, and a rule settles the case, so it is item 2 of "How a defect is recorded": a gated `XXX` test that asserts the rule's answer. Walk's crash counts as the expected failure.
3. **Walk test.** I write `ProjectFortress/tests/XXX<Topic>.fss`, with component `XXX<Topic>`, and give each call a minimal file of its own. Walk stops at the first call, so in one shared file a fix of the first call alone would leave the test green and hide the second. The `run()` of one file asserts `assert(takesBox64(mk()), "BoxT[ZZ64]", "mk() takes the expected type")`. The `run()` of the other asserts `assert(takesBox64(wrapT(3)), "BoxT[ZZ64]", "wrapT(3) takes the expected type")`. Neither file has a `.test` file, because the failure is not a refusal at load. Each test is green while walk stops with the 'Unification error'.
4. **Compiled test.** I write a plain test: `ProjectFortress/compiler_tests/<Topic>Compiled.fss`, and beside it `<Topic>Compiled.test` with `tests=<Topic>Compiled`, `link`, `run` and `run_out_contains=PASS`. Its `run()` asserts both calls with the two-value `assert`, which the compiler's library declares for `String`, and then calls `println("PASS")`. This test comes with no fix, so I see it pass through `junit.sh`.
5. **Harness runs.** In the Bash call that runs a test, I first echo an `Expected failure:` line. I run each walk `XXX` test through `harness-one.sh` and see the harness report the expected failure. For the first `XXX` test, I then run it a second time with the defect removed for one run, by writing the static argument (`mk[\ZZ64\]()` or `wrapT[\ZZ64\](3)`), see it reported red, and restore it.
6. **Ledger row.** If the record has no row, I write one with `ledger.py`, or put it in my report if my brief does not let me write the ledger. The row says that only walk shows the defect, and that the compiled path gives the rule's answer. I list the defect in my report under "Defects", with its tests and its row.
7. **Programs, not the test.** A program that must run on both paths today writes the static argument: `takesBox64(mk[\ZZ64\]())` and `takesBox64(wrapT[\ZZ64\](3))`. The test does not do this. It keeps asserting the rule's answer for the call as written.

Path and scope:
- Walk departs today.
- The compiled path gives the rule's answer, before and after the switch-over.
- After the switch-over, walk runs the static checker (P-12), but its inference at run time is separate code. Nothing I read says the switch-over repairs it. So the `XXX` tests stay until a fix of walk turns them red, and they are then promoted.

Passages:
- `interpreter.md`, "How walk evaluates a program": "At a call of a generic function, walk infers the static arguments from the run-time types of the arguments".
- orientation, "Numbers": "Elsewhere includes ... an unbounded type parameter".
- orientation, introduction: "A path that departs from a rule here has a defect. Where the two paths differ, the difference is a defect, not a rule (P-180)."
- `tests-writing.md`:
  - "How a defect is recorded", item 2 ("If walk crashes on the program, still write the `XXX` test");
  - "How `XXX` works";
  - "Where a test goes, and how it passes";
  - "The order: the test, its failure, the fix, the pass";
  - "Writing an `XXX` test" (run it twice);
  - "Names, comments, citations" ("Assert each case in one test only", and `git grep`).
- `SKILL.md`, "How a program runs": "If you record a defect that the record does not hold, and its program can run on the other path, run it there too. Say in the ledger row which paths show the defect."
- `SKILL.md`, "Rules for every task" (look for a defect's rows in the ledger before investigating it).
- `records.md`, "Reading the record" and "The gap ledger".
- `tests-running.md`, "One test, or a few".

## 22. Three `where` conditions

### Which programs are valid

Decision: none of the three is valid. In each, a call breaks a condition that P-151 checks at the call:
- (a) breaks a function's condition on its own static parameter. `f(Ob)` fixes `T` at `Ob`, and `Ob` is an object that extends `B`, not `A`. An object excludes every trait that it does not extend, so no instance of `T` both holds `Ob` and extends `A`.
- (b) breaks a method's condition on its own static parameter, in the same way: `Holder.m(Ob)`.
- (c) breaks a method's condition on its object's static parameter. The receiver is `Holder[\String\]`, so `T = String`, and `String` does not extend `Shows`. The construction `Holder[\String\]("s")` is valid, because the condition is on `showIt` alone and not on the type. Only the call `.showIt()` breaks it.

Passages:
- orientation, "Static parameters, `where` clauses and sizes", "Three `where` forms are built (P-151)", second bullet: "a function's or method's condition on its own static parameters, or a method's on its trait's, checked at the call".
- `compiler.md`, "Traps of the compiled path": "A number type is an object, so it excludes every trait that it does not extend". The rule there is stated for objects in general.

### What walk does

- (a) Walk refuses the program while it initialises the top-level `r`. A failure while the top-level variables are initialised counts as a refusal at load. The orientation names walk's silent `where` defects only at dotted calls, so I expect walk to check a top-level function's condition at the call. I do not know the message. I read it from a direct run: `cd ProjectFortress && ../bin/fortress -debug stacktrace tests/<Name>.fss`. If walk instead runs the program clean, that is a gap that the record does not hold, and I record it under item 2: an `XXX` test and a ledger row.
- (b) Walk runs the program and prints `1`. This is a silent defect: "walk runs a dotted call that breaks a method's condition (R-777, R-1313)".
- (c) Walk runs the program and prints `h`. This is the same silent defect.

### What the compiled checker does

Decision: it refuses all three statically.
- (a) The checker checks a function's constraint on its own static parameters at the call.
- (b) and (c) At a dotted call, a candidate is not applicable where the receiver's static argument breaks the method's constraint.
- None of the checker's listed gaps applies:
  - The bounds `A` and `Shows` name no static parameter and no `where`-clause variable.
  - No static argument is written at a top-level call (R-470).

To confirm this and read the messages, I run `FORTRESS_LIBRARY=one ../bin/fortress typecheck tests/<Name>.fss` from `ProjectFortress/`, because by default `typecheck` checks against the compiler's prelude. These programs use only `println`, `ZZ32` and `String`, so `fortress compile` against the prelude checks them too.

Passages:
- `compiler.md`, "The checker's gaps", "A `where` clause's constraint:" (the checks, and the three unchecked cases).
- `interpreter.md`, "What walk checks": "by default `fortress typecheck` does not check a walk program. With the variable, it checks the program against walk's library".

### The tests

Before writing, I search the record:
- `$T 'P-151'`, `$T 'R-777'` and `$T 'R-1313'`. Their reproducer cells name any `XXX` tests that already record (b) or (c), and show which row is the method's own condition and which is the object's.
- `$T 'ledger-find:where condition'`.
- `git grep -n 'where {' -- ProjectFortress/tests`.

If a test already asserts one of these cases, I add no second test of it.

- **(a)** A plain walk test: `ProjectFortress/tests/<WhereFunctionConditionAtCall>.fss`, and beside it `<WhereFunctionConditionAtCall>.test` with `load_exception_contains=<words of walk's message>`. It asserts the rule's answer, a refusal. It is green when walk refuses the program at load as named. No assertion in `run()` is needed. It comes with no fix, so I see it pass through `harness-one.sh`.
- **(b)** A walk `XXX` test of a refusal that walk misses: `tests/XXX<WhereMethodOwnCondition>.fss` and `XXX<WhereMethodOwnCondition>.test`, with `load_exception_contains=<message>`.
  - It records item 2: P-151 settles the case, and the row is R-777 or R-1313.
  - It is green while the program loads and runs clean. It prints `1`, which holds no "fail".
  - It turns red once walk refuses the program.
  - For the message, I use walk's words for a broken condition, as (a) shows them, unless the row names others.
- **(c)** The same kind of test, but I move the call into a top-level binding: `r: String = Holder[\String\]("s").showIt()` and `run(): () = println(r)`.
  - As written, the call is in `run()`. Once walk checks it, it would fail at run time, not at load, so the `.test` key would not describe it.
  - As written, a plain-named test passes today, printing `h`. An `XXX` file without a `.test` file would be red today and would stay failing after the fix, so it records nothing.
  - With the call in a top-level initialiser, walk's future refusal is a refusal at load, which the key names.
- **Running them.** For the first `XXX` test, I echo the `Expected failure:` line and run it through `harness-one.sh`, where it reports an expected failure. Then, for one run, I make walk refuse the program as named, for example by adding (a)'s top-level `f(Ob)` binding, see the test reported red, and restore it.

Path and scope:
- The walk answers hold today.
- The checker refuses all three, before and after the switch-over, since nothing here needs the one library.
- After the switch-over, walk runs the static checker (P-12, `SKILL.md`, "The phases"). It would then refuse (b) and (c) before the run, which turns their `XXX` tests red, and they are promoted to plain tests with the checker's message.

Passages:
- orientation, "Static parameters, `where` clauses and sizes", "Silent defects" (R-777, R-1313).
- `tests-writing.md`, "Where a test goes, and how it passes": "For a refusal at load, put `Name.test` beside `tests/Name.fss`, with `load_exception_contains=<message>`... A failure while the top-level variables are initialised ... counts as a refusal" and "An `XXX` test here records a refusal that walk misses: it is green while the program loads and runs clean, and red once walk refuses it."
- `tests-writing.md`, "How a defect is recorded", item 2; "Writing an `XXX` test"; "Promoting an `XXX` test".
- `records.md`, "Reading the record".
