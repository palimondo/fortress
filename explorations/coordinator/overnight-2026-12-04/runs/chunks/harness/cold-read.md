# Cold read: harness chunk

File read: `explorations/coordinator/overnight-2026-12-04/runs/chunks/harness/clean.txt` (23 entries, all facts).
Context used: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and these references, to look up terms: `records.md`, `build-and-caches.md`, `tests-writing.md`, `tests-running.md`, `gate.md`, `interpreter.md`, `compiler.md`, `worktrees.md`, `specification.md`, `exploring.md`. Nothing else was read.

Two words recur across entries and are not in the skill:

- **"the coordinator"** (F-237, F-239): the skill defines only the curator. I cannot tell whether "the coordinator's choice" binds a worker as a curator's decision does, or is a provisional reading that a worker may reopen.
- **`R-?1`, `F-?1`** (F-17, F-?1): the skill uses `?` only in the number cell of a row not yet added. I read these as numbers not yet assigned. A worker cannot query or cite them as they stand.

---

## F-7 "Walk and the compiled path share the parser and the phases"

- **Established:** Both paths run the same parser and phases. The static type checker phase is in walk's phase list, but walk turns it off and no option turns it back on. So walk checks no static types of expressions. An ill-typed expression shows up only when it runs, as a failed dispatch or another run-time error, for example walk's refusal of an `if` on a value that is not a `Boolean` (F-239). At load, walk does refuse some ill-formed declarations: `comprises` clauses, the Meet Rule for Functional Methods, uncovered abstract methods and `override`.
- **Conditions:** Holds for walk as it is now. After the switch-over, P-12 has walk run the checker. Walk cannot do that today because "the Java checker is gone" and walk has no case for the `CoercionInvocation` nodes that the checker inserts (R-833).
- **Consequence:** Under walk, do not expect a type error before the run. Do not try to turn the checker on in walk. The work left for P-12 is making walk run the checker and handle `CoercionInvocation` nodes. For what walk checks at load, read `interpreter.md`, "What walk checks".
- **Evidence:** It cites F-29, F-142 and F-145 for the checks at load, the skill's "How a program runs", and `explorations/repo-internals.md`, "The two worlds". The entry names no test and no source line for "no switch turns it on".
- **Could not resolve:**
  - "the Java checker is gone" (unclear wording, missing context). The skill says only that the checker is Scala. It mentions no Java checker. There are two readings: (a) an older Java checker that walk could once have run was deleted, so the Scala checker is the only one; (b) something else, such as Java glue that ran the checker inside walk. The sentence is offered as a reason walk cannot run "the checker", but the checker P-12 means is presumably the Scala one, which is not gone. So the reason does not follow on either reading.
  - "P-12 has walk run the checker on its own programs" (unclear wording). Whose programs: the programs walk runs, or the checker's? I read it as the programs that walk runs.

## F-17 "The library order's five compiles can all report exit 0 and leave the bytecode cache without jars"

- **Established:** All five library-order compiles can exit 0 and still leave the bytecode cache missing jars. It has been seen once, and its cause is not known.
- **Conditions:** Seen once only. The workaround is in R-?1, and the entry does not state it.
- **Consequence:** Before a compiled run, check that the five jars are there (`build-and-caches.md`, "The library order", which lists them and says to run the five compiles again if one is missing).
- **Evidence:** One observation, held in R-?1. Detail: `perf-probes/boxing/REPORT.md` section 1. No test.
- **Could not resolve:**
  - `R-?1` (unclear wording). The row has no number yet, so a worker cannot print it to get the workaround, which this entry sends them to.
  - "without jars" (unclear wording, two readings). It could mean none of the five jars or some missing. `build-and-caches.md` says "a jar is missing".

## F-237 "The compiled checker's `TypeWellFormedChecker` reports an ill-formed type whose span lies outside the expression ... at that expression"

- **Established:** When the compiled checker's `TypeWellFormedChecker` finds an ill-formed type while checking an expression, and the type's source span lies outside that expression, it reports the error at the expression. This happens, for example, when the type comes from the callee's declaration. So a call whose static argument breaks a bound in the callee's result type is reported at the call. Further rules:
  - A call's type keeps the source spans of the callee's declared type.
  - The error goes at the innermost expression where the check met the type, once for each call that made it.
  - Expressions that the call's value flows into share its type node and add no error.
  - A second call with the same printed static argument gets its own error.
  - Of two nested calls of one callee whose static arguments print alike, only the inner one is reported (R-776).
  - A type that is ill-formed where it is written is reported at its declaration.
  - A local variable's right-hand side is checked before the lines that use the variable, so the error lands at the call, not at a later use.
- **Conditions:** Compiled checker only. The choice of location is "the coordinator's", made where the specification says nothing.
- **Consequence:** A compiled refusal test for such a case expects the error at the call, once per call. Nested calls of the same callee at static arguments that print alike give one error, not two.
- **Evidence:** `TypeWellFormedChecker.scala` (`check`, `error`, `outside`, `within`, the `SLocalVarDecl` case). Gated by the six `compiler_tests/XXX...` tests it names, one of which pins R-776's single error. Detail: `rung-checker-abstract-callsite/REPORT.md` sections 1 and 6, `SKEPTIC.md` 5.1 and 5.2, `JUDGE.md`.
- **Could not resolve:**
  - "the coordinator's choice" (unclear wording, role not defined). See the note at the top.
  - "breaks the bound of the callee's result type" (unclear wording, two readings). A result type has no bound of its own. I read it as: the result type instantiates a generic type, and the call's static argument breaks that type's bound on its parameter. The other reading is that the argument breaks the callee's own static-parameter bound, which would be an ordinary argument check at the call and would not need this rule.
  - "pins R-776's single error" (unclear wording). It does not say whether the single error is a defect, so that two errors are wanted, or the accepted behaviour. "Pins" in an `XXX`-named test could mean either that the test asserts today's single error or that it asserts the wanted two and fails today.
  - The six gating tests are all `XXX`-named. I understood them as compile-refusal tests that are green when the compile refuses as expected (tests-writing.md, F-383), not as defects. The entry does not say so. A reader who knows only the skill's definition of an `XXX` test ("asserts the answer that the specification gives, and fails today") could read them as open defects.

## F-98 "The harness checks three streams of a command ..."

- **Established:** For each command of a `.test` file (compile, link, run), the harness can check standard output, standard error and a thrown exception, through check keys that `FileTests.generalTestFailed` reads.
  - `_WIcontains` collapses runs of whitespace in both the output and the expected string, then tests containment.
  - `_WImatches` collapses them in the output only.
  - A key that `generalTestFailed` does not know sets no check, so a misspelt key silently checks nothing.
  - A run with no output check falls back to the default: the output must contain `pass` or `PASS`.
- **Conditions:** Compiled `.test` files, as `generalTestFailed` reads them.
- **Consequence:** Spell keys exactly, because a typo passes silently. For `_WImatches`, write the expected pattern with the output's whitespace already collapsed. Without a `run_out_*` key, print `PASS`.
- **Evidence:** Read in `FileTests.java`, `generalTestFailed`. No test named.
- **Could not resolve:**
  - "A `run_out` with no check" (unclear wording, two readings). It could mean a run with no `run_out_*` key, which is my reading and agrees with tests-writing.md, or a key spelt literally `run_out` with no check suffix.

## F-99 "The gate's thread count is pinned in the build file for the two suites"

- **Established:** `build.xml`'s `fastTrack` macro, which runs `testFast`, and its `systemShard` macro, which runs `testSystem`, set `FORTRESS_THREADS=4` (P-125). Without that, the suites would take the caller's value: half the CPUs if unset, or 1 under `env.sh`. `fastTrack` also pins `JAVA_FLAGS` to `-Xmx4g -Xss64m`, because a compiled test's run step takes its heap and stacks from it. With `JAVA_FLAGS` unset, `bin/run` gives threads the JVM's default 1 MB stacks, which are too small at four threads (R-640).
- **Conditions:** The two ant suites, `testFast` and `testSystem`.
- **Consequence:** The shell's `FORTRESS_THREADS` and `JAVA_FLAGS` do not change the suites. A run step composed by hand outside `fastTrack` needs `JAVA_FLAGS` set, or it risks stack overflow at four threads.
- **Evidence:** `build.xml` (the two macros). Detail: `process-engineering/build-efficiency.md` section 6. No test.
- **Could not resolve:**
  - The limits are not fully stated. The gate also runs `testSpecData`, and the entry does not say whether its thread count is pinned. The title says "the gate's thread count", but only two of the gate's suites are covered. A minor gap.

## F-100 "`ant compileAll` keeps the caches folders while the implementation is unchanged, and deletes them when it changed"

- **Established:** The build manages three caches folders: `default_repository/caches`, `local_repository/caches` and `default_repository/caches-one`. Each holds an untracked `global.map`.
  - **At the start,** `checkCaches` deletes a folder unless the sources and the build directory are as the last successful build left them, and the folder's stamp is that build's.
  - **At the end,** `stampCache` keeps a folder only if its `implementation.stamp` equals the new build's. Otherwise it deletes the folder and starts it again, empty, with the new stamp.
  - **After a deletion,** `fortress run` fails with `NoClassDefFoundError: fortress/CompilerLibrary$GeneratorZZ32` until the library order refills the five jars, which takes about 2 minutes.
  - **`ant cleanCache`** deletes all three folders whatever their stamp and re-stamps them with the built implementation's stamp, so that the next `compileAll` keeps whatever fills them.
  - **`Shell.resetRepository`** empties the calling run's caches folder. `CompilerJUTest`, `LibraryJUTest` and `OneLibraryJUTest` call it unless `fortress.junit.reset=false`, which `testFast` sets. `NightlyCompilerJUTest.main` always calls it.
  - **`fortress compile`** after a compiler rebuild does not clear the caches.
  - **The linker** rewrites a missing `global.map` as four zero bytes.
- **Conditions:** `ant compileAll`, `cleanCache`, the named JUnit classes, as of the current `build.xml`.
- **Consequence:** After a build that deleted the caches, run the library order before a compiled run. Do not expect `fortress compile` to clear stale caches. After `cleanCache`, the next build keeps what you fill in.
- **Evidence:** Read in `build.xml` (the comment "The caches and the implementation", `checkCaches`, `stampCache`, `cleanCache`) and in the code (`RepoState.initRepoState`). Detail: `build-efficiency.md` section 2. No test.
- **Could not resolve:**
  - `local_repository/caches` (missing context, possible conflict). The skill names only two folders (`default_repository/caches` and `caches-one`) and says "`ant cleanCache` deletes both folders". It never mentions `local_repository`, so I do not know what it is or who uses it.
  - The title against the body (two readings). The title says the folders are kept "while the implementation is unchanged". But `checkCaches` deletes at the start whenever the sources or the build directory differ from the last successful build. Does a source edit that leaves the implementation stamp unchanged, such as a comment in a Java file, delete the caches at the start? The body says yes, the title says no.
  - "A `fortress compile` after a rebuild of the compiler does not clear them" (unclear wording). If the rebuild is `ant compileAll`, the build itself already deleted or kept them. I read the sentence as saying that only the build clears caches and a compile never does, but the condition "after a rebuild" makes it read as a special case.

## F-102 "An `XXX*.fss` in the interpreter corpus is a gated expected-failure test"

- **Established:** `SystemJUTest` treats a file in `ProjectFortress/tests/` whose name starts with `XXX` as one that must fail, and the suite goes red if it passes. Such a test needs a `.test` file only to name a refusal at load, as any `tests/` program does. An `XXX` test that imports an api and its component takes them from `ProjectFortress/test_library/` and needs no new api folder. The compiled corpora follow a different rule (F-103).
- **Conditions:** The interpreter corpus `ProjectFortress/tests/` only.
- **Consequence:** To record a walk defect that is deferred, name the file `XXX...` in `tests/`. Put the api and helper component in `test_library/`. Add a `.test` file only for a load refusal.
- **Evidence:** `FileTests.java`, `InterpreterTest`'s constructor and `SourceFileTest`'s must-fail branch; `tests-writing.md`, "How `XXX` works".
- **Could not resolve:**
  - "needs no new api folder" (unclear wording, minor). I do not know what an "api folder" would be here, or why a reader would expect to need one. I read it as "no extra directory is needed for its imports".

## F-104 "A thrown `CompilerError` takes a third path through the test harness"

- **Established:** `Shell` does not catch a `CompilerError` from the code generator, such as a code-generator wall (`sayWhat`). So the harness sees it as an exception, which is the third stream beside output and error output, attributed to the component that the `.test` file's `tests=` line names. If that component's name contains `XXX`, a link or compile exception is green whatever the `.test` file is called, and only an unmet key of that command makes it red. A `compile_exception_contains` key pins the wall's text, so the test goes red when the wall goes away or its text changes.
- **Conditions:** Compiled tests whose compile or link throws a `CompilerError`.
- **Consequence:** To record a code-generator wall, name the component `XXX...` and add `compile_exception_contains=<text>`, as tests-writing.md says. An exception counts as expected because of the component's name, not the `.test` file's name.
- **Evidence:** Detail: `climb-batch-2/REPAIR-review.md` section 2. No source line or test named.
- **Could not resolve:** nothing blocking. The entry does not say what happens when the component's name has no `XXX`. I infer that the exception is red.

## F-113 "A harness run against another build's classes must point `FORTRESS_CACHES` at that build's caches as well as passing `-Dfortress.caches`"

- **Established:** A `.test` file's `run` step is a separate `bin/fortress run` process, which takes its class path from `FORTRESS_CACHES` (`bin/run_classpath`), not from `-Dfortress.caches`. So a harness run composed with `-Dfortress.caches` must also set `FORTRESS_CACHES`. Otherwise the run step looks in another caches folder and cannot find the program's jar. The expected message, 'Could not load ... Resource not found', is inferred from the mechanism and from R-757. It has not been seen in this case.
- **Conditions:** A harness run composed by hand against another build, such as the base build, with compiled `.test` files that have a `run` step.
- **Consequence:** Set `FORTRESS_CACHES` to the same caches folder as `-Dfortress.caches`, or use `old-fortress.sh`, which does this.
- **Evidence:** The mechanism, `bin/run_classpath`. The failure message is inferred, not observed. Detail: `rung-return-type-rule/REPORT.md` section 4; `worktrees.md`.
- **Could not resolve:**
  - "that build's caches" (unclear wording, two readings). It could mean the other build's own `default_repository/caches`, or the private folder that `-Dfortress.caches` names. `worktrees.md` says to set `FORTRESS_CACHES` to the same folder as the property, and says the base build's own caches must not be run into. Read literally, the entry points the variable at the base build's caches.
  - "The run step runs no checker code, so the tree's own classes serve it" (unclear wording). Which tree: the one the worker is in, or the other build's? I read it as saying the run step uses the current tree's classes and that this is harmless because it runs no checker code. The sentence does not say whether that still holds when the difference under test is in the runtime or the code generator's output.

## F-203 "`explorations/experiment/env.sh` sets up a shell for the gate's runners"

- **Established:** `env.sh` does the following:
  - It sets `FORTRESS_HOME` to the folder two levels above itself, which is the tree's root, replacing any earlier value. So sourcing another tree's `env.sh` runs that tree's code.
  - It sets the JDK, `FORTRESS_THREADS=1` and `JAVA_FLAGS`, and unsets `JAVA_TOOL_OPTIONS`.
  - It deletes a `/tmp/fortress*rats` folder only if nothing in it was written for an hour and every running `java` process started after its last write.

  These scripts source it, and each sets its own `JAVA_FLAGS` afterwards:
  - the ladder drivers: `run-ladder.sh` and its copy in `baseline-2026-09-19/`, `microgpt-phase.sh`, and `repair-r1-atomic-static/run-subset.sh`, which gate step 7 runs in copies;
  - `experiment/setup.sh`, which sources it too.

  `microgpt-phase.sh` names the main tree's `env.sh` by absolute path. Step 7 rewrites its copies of `run-subset.sh` to source their own tree's `env.sh`. The count stage's and distance stage's `run.sh` do not source it: their headers tell the caller to.
- **Conditions:** The listed scripts. A worker does not source it.
- **Consequence:** Do not source `env.sh`. Start each Bash call with the skill's setup lines, which give the same settings. Sourcing another tree's `env.sh` silently switches to that tree's code. Its `/tmp` cleanup does not break a live run.
- **Evidence:** Read in the scripts. The deletion rule is also in `build-efficiency.md` section 4. No test.
- **Could not resolve:**
  - An implied consequence is left unsaid. Because `microgpt-phase.sh` sources the main tree's `env.sh` by absolute path, I infer that run from a worktree it runs the main tree's code. The entry does not say this or say what to do about it.
  - There is a minor tension. The count stage's header tells the caller to source `env.sh`, and the entry says a worker does not source it. `build-and-caches.md` settles this by saying the setup lines do the same, but the entry could say so where it mentions the count stage.

## F-234 "The start of a fresh JVM for each Fortress command that a worker types itself costs too little to pay for a resident compiler"

- **Established:** The one-off Fortress commands that workers type are `bin/fortress`, `harness-one.sh`, `junit.sh` and `java` of a Fortress main class. Their JVM start-up cost is too small to justify a resident compiler, meaning a background JVM that serves commands, like Scala 2's `fsc`. The suites start one JVM per test class and per `testSystem` shard, not one per test. Only a compiled test's run step and `.sh` tests start an extra process. In one measurement over 267 worker transcripts:

  | Share | Value |
  |---|---|
  | One-off commands, of shell-command wall time | 17.5 % |
  | Suites, builds and stages, of shell-command wall time | 47.8 % |
  | One-off commands, of the workers' whole running time | 6.4 % (11.6 % if every untied wait was theirs) |
  | Saving if their JVM start-up were removed | at most 1.8 % |

  P-150 decides that no resident compiler is built.
- **Conditions:** The measurement covered command wall time only. What runs inside the suites and stages was not measured.
- **Consequence:** Do not build or propose a resident compiler (P-150).
- **Evidence:** The measurement in `process-engineering/fresh-jvm-commands.md` ("Summary", "What a resident compiler could save, at most", "Decisions not taken").
- **Could not resolve:**
  - "at most 1.8 %" (unclear wording, minor). It does not say 1.8 % of what. I read it as the workers' whole running time, the same base as the 6.4 %.

## F-283 "The 52 programs of the team's `DemoTests` reach their end under walk"

- **Established:** Each of the 52 `DemoTests` programs, run one at a time under walk from `ProjectFortress/demos`, exits 0 and prints no "fail", within 600 s and with empty input. `wordcount2` is run from the tree's root. `tennisRanking` is given the three files that `InterpreterTest` gives it.
- **Conditions:** Walk only. `Generator2Demo` can stop with `IntegerOverflow` on some of its random data, and one such stop in a run is not a regression (R-986). The compiled checker refuses `trips.fss` (R-817). The demos run in no suite.
- **Consequence:** A batch that changes walk or its library runs the demo driver again (P-79). The driver's last line must read 'demos: 52 run, 52 reached their end'.
- **Evidence:** No gated test. The command is the driver in `rung-team-demos/REPORT.md` section 13, and its output on `4445d848b` is quoted. Detail: the same report section 3; `climb-batch-27/REPAIR-review.md` section 2.
- **Could not resolve:**
  - "a batch" (undefined term). The skill speaks of a worker's change, not a batch. The scope also differs from `tests-running.md`, which asks for the driver after an edit of walk, the parser, a shared phase, a native helper bound by the interpreter's library, or that library. The entry names only "walk or its library". A worker cannot tell whether the entry narrows the rule or just abbreviates it.
  - "one such stop in a run is not a regression" (unclear wording). It does not say what to do with it: run `Generator2Demo` again, or accept 51 of 52 as a pass? It also does not say what two stops, or a stop that repeats, would mean.

## F-383 "Walk's harness counts a static error that a phase after the parse raises before the run as a refusal at load"

- **Established:** Under walk's harness, a static error that a phase after the parse raises before the run, such as a disambiguator error, counts as a refusal at load. A walk `.test` whose `load_` keys expect a refusal at load passes on such an error if its keys match. `InterpreterTest.thrownAtLoad` counts a `StaticError` in the exception's cause chain, or an exception with a `Driver.evalComponent` frame.

  Exceptions and related rules:
  - **Parser refusals** are not counted. A refusal by the parser's syntax check, such as 'Object method n lacks a body.', arrives as a `ProgramError` of the parse, and the harness reports 'Failed after load'. Such a refusal is asserted by a compiled test instead (R-1160).
  - **Compiled refusal tests** are `XXX`-named and green when the compile refuses as their keys expect. A plain-named compile test is red whenever the compile reports errors.
  - **Library `fail`** prints `FAIL:` before it throws, and the harness fails a plain test whose output holds `FAIL`. So a walk test can assert such a failure only as a stop at load, from a top-level initializer, with `load_exception_contains=FailCalled`.
- **Conditions:** Walk's harness (`InterpreterTest`).
- **Consequence:** Use `load_exception_contains` for disambiguator errors and for `fail` raised from a top-level initializer. Use a compiled `XXX` refusal test for parser syntax-check refusals. Do not try to assert a `fail` raised in `run()` under walk.
- **Evidence:** `FileTests.java` (`thrownAtLoad`), `Library/FortressLibrary.fss` (`fail`). Test: `tests/TypecaseUndefinedArmWalk.test`. Detail: two `REPORT.md` sections.
- **Could not resolve:**
  - R-1160 (unclear wording). It is not clear whether the parser refusal's 'Failed after load' is a defect of the harness, recorded in R-1160 and to be fixed, or the accepted rule. "A compiled test asserts such a refusal (R-1160)" could mean that a compiled test exists and is cited by R-1160, or that a worker must use a compiled test.
  - "from a plain top-level initializer" (unclear wording, two readings). "Plain" could modify the test (a plain-named test, not `XXX`) or the initializer (a simple top-level variable's initializer, as against something else). The entry also does not say how the `FAIL:` printed before the throw stops failing the test once the throw is at load. I infer that a test with `load_` keys is judged by those keys and not by the `FAIL` scan, but the entry does not state it.
  - Subject: the title is about static errors, but the last part is about a run-time `fail` in an initializer, which is not a static error. The link is that both count as a refusal at load, but the title does not cover it.

## F-404 "`explorations/coordinator/tools/seed-worktree.sh` copies `ProjectFortress/build` and `ProjectFortress/build-one`"

- **Established:** The seeding script copies `ProjectFortress/build` and, where the base build has them, `ProjectFortress/build-one` and `default_repository/caches-one`. The implementation stamp covers `build-one` (`build.xml`, macro `fingerprint`), so with the copy, a seeded worktree's first `ant` target keeps both seeded caches.

  Without the copy, a worktree seeded from a base build that has `build-one` behaves as follows:
  - its first target prints 'Sources and build as the last build left them? no', rebuilds the Scala and empties both `caches` and `caches-one`;
  - a compiled run under `FORTRESS_LIBRARY=one` fails with 'java.lang.Error: The type ZZ of the library ... is not compiled over ... FZZ of the run-time classes on the class path'.
- **Conditions:** Worktrees seeded from a base build that has `build-one`.
- **Consequence:** After seeding, the first `ant compileAll` should print '... yes' and keep the caches. There is no need to run the library order again.
- **Evidence:** No test. The observed output of the first `ant compileAll` in such a worktree (commit `88f286dc30`). Detail: `rung-boolean-equivalence/REPORT.md`, "Defects, and their homes".
- **Could not resolve:**
  - "a compiled run under `FORTRESS_LIBRARY=one` before it stops, '...'" (unclear wording, two readings). It could mean "a compiled run made before the first target stops with this error", or "a compiled run, before it [the target] runs, stops". I read it as a one-library compiled run made before the first `ant` target, in a worktree seeded without `build-one`. The sentence's grammar does not settle it.

## F-239 "Under walk, an `if` clause without a binding takes a `Boolean` by its value ..."

- **Established:** Under walk, an `if` clause without a binding accepts:
  - a `Boolean`, by its value;
  - any object named `Just` of a trait named `Maybe`, as true, whatever it holds;
  - an object named `Nothing`, as false.

  Walk matches by names only, so a program's own `Maybe` and `Just` count too. It refuses every other value with "If clause did not return boolean": a number, a string, `()`, a tuple, a function, or another object. A refusal while a top-level variable is initialised counts as a refusal at load.
- **Conditions:** Walk only. This departs on purpose from the specification's `if` chapter, which allows only `Boolean` (R-746, class `deliberate`). It is "the coordinator's choice", made to keep the team's tests `maybeTest` and `naturalsTest`, which use `if` on a `Maybe`.
- **Consequence:** Do not "fix" walk to refuse `Maybe` in `if`. Do not name a program's own types `Just` or `Maybe` unless this reading is wanted.
- **Evidence:** Gated by `tests/IfClauseObjectWalk`, `IfClauseNumberWalk`, `IfClauseStringWalk`, `maybeTest`, `naturalsTest`. Spec: `Specification/basic/expressions/if.tex`, "If Expressions". Detail: `rung-walk-overload-if/REPORT.md` section 1, "R-673".
- **Could not resolve:**
  - "an `if` clause without a binding" (a language concept I lack, not in the skill). The skill does not describe a binding form of `if`, such as `if x <- e then`. I cannot tell what an `if` with a binding does or whether it follows the same rule.
  - "the coordinator's choice" (unclear wording, role not defined). See the note at the top. Without it I cannot tell whether a worker may treat the departure as settled.
  - Class `deliberate` (unclear wording). The skill says a ledger class is "a kind and an area", such as `implementation gap (checker)`, and does not list `deliberate`. I read it as a departure made on purpose.
  - The compiled path is not covered. The entry does not say whether the compiled path accepts `if` on a `Maybe`, so a worker writing a program for both paths cannot tell whether it is safe.

## F-163 "`Specification-1.0-frozen/` is byte for byte the team's Working Draft of 2011-02-02"

- **Established:** `Specification-1.0-frozen/` is identical to the team's Working Draft of 2011-02-02, and `Specification/` is the copy the revival searches and edits. Only the frozen copy's `fortress.1.0.pdf` is the 1.0 text. The frozen copy's Appendix I is the team's stub. `Specification/`'s Appendix I holds the revival's changes (P-96). `Specification/fortress.pdf` is a draft build, so the team's `\note` boxes print in it. A third text, the unfinished restart, is later on some topics (F-166).
- **Conditions:** As of the two commits named.
- **Consequence:** Cite the frozen copy for the team's text and change only `Specification/`. Follow `specification.md` for how to cite and change each copy.
- **Evidence:** The command `git diff --quiet 2f8b4331a:Specification c02fa44d0:Specification-1.0-frozen` succeeds. `2f8b4331a` is the team's last commit of the draft. Detail: `reviews/spec-change-form.md` sections 5 and 7.
- **Could not resolve:**
  - "Only the frozen copy's `fortress.1.0.pdf` is the 1.0 text" (unclear wording, minor). The folder is the Working Draft byte for byte, yet holds a PDF that is the 1.0 release. I cannot tell whether the 1.0 PDF says something different from the Working Draft's LaTeX, and so which to cite when they differ.

## F-166 "On the topics of its Types chapter, the team's latest word is the unfinished restart"

- **Established:** On the topics its Types chapter covers, the team's latest text is the unfinished, never-adopted restart `Documentation/Specification/`, not `Specification/`. That chapter restates the exclusion rule as "instantiation exclusion" and adds `covariant`. On the rest of static parameters, on traits beyond the restart's stub, and on exceptions, components and the numeric library, `Specification/` is the only statement. The type group's POPL 2019 paper is later than both (F-271).
- **Conditions:** "Latest" is not the same as "governing": P-25 rules which text governs.
- **Consequence:** For a types question, read the restart's Types chapter beside `Specification/` and cite it as the designers' later word. Then apply P-25 to decide which governs.
- **Evidence:** Detail: `coordinator/spec-lineage.md` section 6 and "Coordinator's check (2026-09-26)".
- **Could not resolve:**
  - "adds `covariant`" (a language concept I lack). The skill says generics are invariant, with no `+T` or `-T`. I cannot tell what `covariant` is in the restart: a modifier on a type parameter, a keyword, or a rule. I also cannot tell whether any of it applies to revived Fortress.
  - The entry depends on P-25. It does not say what P-25 decides, so a worker cannot act on "latest word" without printing P-25.

## F-169 "The Working Draft never wrote static-argument inference, never named the type that a library gives an integer numeral, and never named a range's integer type"

- **Established:** The Working Draft says nothing usable on three things:
  - **Static-argument inference:** its inference chapter is a heading and notes.
  - **The type of an integer numeral:** it describes numeral types such as `NaturalNumeral[\n,10,v\]` and says that libraries define coercions from numerals to integers and rationals. But its own note leaves the hierarchy of numeral types undescribed, and it names no type that a library declares for a numeral.
  - **A range's integer type:** its ranges section names none.

  The restart adds nothing on any of the three. So `Specification/`'s current text on them is the revival's, and a citation of it cites the revival, not the team. That text states F-173's inference rule and F-170's ranges, and gives an integer numeral the type `NaturalNumeral[\n, r, v\]` (P-174).
- **Conditions:** The three topics only.
- **Consequence:** On these topics, cite `Specification/` as the revival's text, not as the team's design.
- **Evidence:** Detail: `reviews/numerics-plan-coordinator/evidence-B.md` sections 1 and 2; `Specification-1.0-frozen/basic/expressions/literals.tex`, "Literals"; `Specification/basic/expressions/literals.tex`, "Literals".
- **Could not resolve:**
  - "its four numbers as static arguments" (unclear wording or an error). `NaturalNumeral[\n, r, v\]` shows three static arguments, not four.
  - `NaturalNumeral[\n,10,v\]` (a language concept I lack). The skill mentions numeral types only by pointing to `revival-changes.md`, "Numbers", which I may not read. I cannot tell what `n`, `r` (or `10`) and `v` stand for.

## F-319 "A comparison at a NaN or at 0/0 answers `false`, on the specification's word too"

- **Established:** `<`, `<=`, `>` and `>=` answer `false` at a floating-point NaN and at the rational 0/0. `CMP` answers `Unordered` at a NaN. -1/0 and 1/0 are ordered below and above every finite rational. The revised specification now says the same (P-159; `opr-overview.tex`, "Comparisons Operators"; Appendix I).
  - Walk answers this way, except at 0/0 compared with itself (R-440).
  - The compiled path answers this way at a NaN. Its library has no `CMP` on floats.
  - Nothing raises `FloatingComparisonError` or `RationalComparisonError`, though both stay declared.
  - The restart's operator overview still says that both comparisons raise. The revision did not touch it.
- **Conditions:** The four order operators and `CMP`, at a NaN and at 0/0.
- **Consequence:** Assert `false` for these comparisons. Do not raise the two errors. Expect walk to differ at 0/0 against itself. Do not cite the restart on this point.
- **Evidence:** Tests: `tests/ComparisonAtNaNWalk`, the NaN asserts of `compiler_tests/NativeHelperFamilyFloatCompiled` and `NativeHelperFamilyRR32Compiled`. Detail: `rung-spec-nan-comparison/REPORT.md` sections 1, 2 and 7.
- **Could not resolve:**
  - The compiled path at 0/0 is not covered. It is only said to answer correctly "at a NaN". I cannot tell whether it has rationals and answers wrongly at 0/0, or has none to test.
  - "Walk departs at 0/0 against itself" (unclear wording, minor). It does not say what walk answers there, or which operators are affected.

## F-371 "The team's texts describe no inference of the types that a declaration leaves out, beyond copying them from the exported api"

- **Established:** The team describes only one way to fill in types that a declaration leaves out: copying them from the exported api.
  - For a method that takes its types from the declaration it implements, the Working Draft gives one sentence and two printed examples (`catalyze(reaction)` in `Enzyme`, `append(xs)` in `Cons`), and no rule.
  - Its whole-program inference chapter is a heading and notes, and the 2012 restart's chapter is a heading.
  - The type group's papers, POPL 2019 included, infer only a call's type arguments and write every parameter type.

  So neither R-405's gap nor a parameter whose type only its uses could give, as in `f(x) = x^2 + sin x - cos 2 x`, has a team design to build. A citation for them cites examples, not a rule.
- **Conditions:** The searched sources: the specification, the restart and `Papers/`. Not searched: the 2012 patents, the printed 1.0 alpha and beta, and an email of 2007 that the draft's note cites.
- **Consequence:** Do not claim a team rule for this inference. Cite the examples as examples.
- **Evidence:** Reading of the sources above. Detail: `reviews/omitted-types-intent-2026-11-16.md`, two named sections.
- **Could not resolve:**
  - "R-405's gap" (missing context). The entry builds its conclusion on R-405 without saying what that gap is. I guess it is the method whose types come from the declaration it implements, but a worker must print the row to know.
  - The consequence for the work is not stated. With no team design, the entry does not say whether this is a conflict for the curator, a design the revival may make, or something not to build.

## F-182 "Both paths refuse a `type` alias, a `test` declaration ..., and a `property` declaration, in the index builder that both paths run"

- **Established:** `IndexBuilder` (`scala_src/typechecker/IndexBuilder.scala`), which both paths run, answers each of these declarations with `bug("Not yet implemented: " + d)`, also when they are written inside an object:

  | Declaration | Row | Observed |
  |---|---|---|
  | `type` alias | R-18 | under walk, `typecheck` and `compile` |
  | `test Id[gens] = Expr` | R-121 | under walk; compiled path by reading the shared code |
  | `property` | R-122 | under walk; compiled path by reading the shared code |

  A function with the `test` modifier is a different form, and it runs under `fortress test` (R-120, measured).
- **Conditions:** The three forms above. A `test` function is not affected.
- **Consequence:** Do not write these forms in a program for either path. The rows hold each case's messages.
- **Evidence:** The three rows; `explorations/aliases-units-report.md`, "Q1.3 Probes".
- **Could not resolve:**
  - "refuse" (unclear wording, minor). `bug(...)` reads as an internal error, not an orderly static error. I cannot tell whether the refusal is a clean error message or a crash with a stack trace.
  - This entry and F-7 seem to disagree, though they can be reconciled. F-7 says walk switches off the static type checker. This entry says walk runs `IndexBuilder`, which lives in the `typechecker` package. I take the index builder to be a separate phase from the type check, but neither entry says so.

## F-185 "The suites run two corpora ported by hand, and no test compares the two paths on one program"

- **Established:**
  - `tests/` shares no file name with `compiler_tests/`. Its 11 names shared with `other_compiler_tests/` are different programs.
  - `fortress.unittests.noopt=true` in `default_repository/configuration` turns off the bytecode optimizer's tests.
  - The multi-threaded check in `TransactionJUTest.testReadSet` is commented out in `TestTask.java`, as the team left it.
  - By "the map's one count", 121 `.fss` files in the suites' directories run in no test, and some directories are orphaned.
- **Conditions:** The current suites.
- **Consequence:** A program passing on one path says nothing about the other. Do not assume the optimizer or the multi-threaded transaction read-set is tested.
- **Evidence:** Detail: `coordinator/map/test-coverage.md` sections A.1, A.4, C.1.
- **Could not resolve:**
  - "two corpora ported by hand" (unclear wording). Ported from what to what? The body gives no evidence of porting, and only shows that the corpora share no programs.
  - "no test compares the two paths on one program" (possible conflict with the skill). `gate.md` step 7 runs the programs of `tests/` on the compiled path. That is one program on both paths, though it judges each by its own checks rather than comparing them. The entry does not mention step 7, so a reader may think nothing runs walk's programs compiled.
  - "By the map's one count" (unclear wording). I read "the map" as `coordinator/map/`, and "one count" as meaning the number was counted once and not re-checked. That is a guess.
  - The entry mixes subjects (corpus overlap, the optimizer, a commented-out check, orphan files). The common thread seems to be "what the suites do not check", but the title names only the first.

## F-?1 "`RatsUtil.getTempDir` deletes its `fortress<random>rats` parser folder by a shutdown hook"

- **Established:** The parser folder that `RatsUtil.getTempDir` makes is deleted by a JVM shutdown hook. Only a JVM killed without running its hooks leaves one behind, for example one killed by `timeout -k`. `env.sh` deletes such a leftover only when it is idle (F-203).
- **Conditions:** JVMs that exit normally or on a signal that runs the hooks.
- **Consequence:** Leftover parser folders come only from killed JVMs.
- **Evidence:** Test: `syntax_abstractions/rats/RatsTempDirJUTest.java`. Detail: `rung-front-end-build/REPORT.md`, "What changed and why, row by row".
- **Could not resolve:**
  - `F-?1` (unclear wording). The entry has no number yet and cannot be cited.
  - Conflict with the skill. `build-and-caches.md` says of the parser directory: "The run makes it in its JVM's temporary directory and never deletes it". It tells workers to remove `tmp/fortress*rats` by hand. This entry says a shutdown hook deletes it. I cannot tell which is current. Presumably the entry describes a newer change and the skill is stale, but a cold reader cannot know, or whether the manual cleanup is still needed.
  - "killed so by `timeout -k`" (unclear wording, minor). `timeout -k N` sends TERM first and KILL only after N more seconds. TERM runs the hooks, so only a JVM that outlives the grace period is killed without them. The entry reads as if any `timeout -k` stop leaves the folder.
