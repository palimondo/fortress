# Cold read 2: chunk `harness`

File read: `explorations/coordinator/overnight-2026-12-04/runs/chunks/harness/clean.txt` (23 entries, all FACTS entries).
Context used: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and the skill's `references/` `build-and-caches.md`, `records.md`, `tests-writing.md`, `tests-running.md`, `interpreter.md`, `gate.md`, `worktrees.md`, `specification.md`, and the head of `compiler.md` plus greps of it and `library.md`. Nothing else.

---

## F-7 "Walk and the compiled path share the parser and the phases ..."

- **Established:** Both ways of running a program go through the same parser and the same phases, but only `fortress compile` runs the static type checker. Walk turns the checker off, and no setting can turn it back on. So walk never checks the static type of an expression. An ill-typed expression shows up only when it runs, as a failed dispatch or another run-time error. One example is F-239's refusal of an `if` whose clause is not a `Boolean`. Walk does refuse some ill-formed declarations when it loads a program: the `comprises` clauses, the Meet Rule for Functional Methods, uncovered abstract methods and `override` (listed in `interpreter.md`, "What walk checks").
- **Conditions:** Holds today, before the switch-over. After the switch-over, P-12 says walk runs the checker on the programs it runs. Walk cannot do that yet, for three reasons. It turns the Scala checker off. The Java checker it would run in its place has been deleted. Its evaluator has no case for the `CoercionInvocation` nodes that the checker inserts. The last point was found by reading the code, not by running it (R-833).
- **Consequence:** Do not rely on walk to find a type error. A program that runs under walk can still be ill-typed, so run it on the compiled path to check its types. Work toward P-12 must turn the checker on in walk's phase list without a Java checker, and must teach walk's evaluator to handle `CoercionInvocation` nodes.
- **Evidence:** R-833, found by reading. F-29, F-142 and F-145 support the checks at load. Detail: `explorations/repo-internals.md`, "The two worlds". No evidence is given for "no switch turns it on".
- **Could not resolve:**
  - "`CoercionInvocation` nodes": a syntax-tree node I do not have, and the skill does not define it. I infer that it is an explicit coercion call that the checker inserts, while walk applies coercions at dispatch (`interpreter.md`, "Where a fix of walk belongs"). Missing concept.
  - "the Java checker that it would run instead is gone": I can read it two ways. (a) Walk's code is wired to a Java checker, not the Scala one, and that Java checker was deleted. (b) If the Scala checker is off, walk would fall back to a Java checker that no longer exists. Either way the step for P-12 is unclear: should walk be rewired to the Scala checker? Unclear wording.
  - "no switch turns it on": "switch" could mean a command-line flag or property, or the desugaring and phase switches in `Shell.java`. Unclear wording, but minor.

## F-17 "The library order's five compiles can all report exit 0 and leave the bytecode cache with no jar."

- **Established:** All five library-order compiles can exit 0 and still leave a library jar missing from `bytecode_cache/`. This was seen once, and its cause is unknown.
- **Conditions:** One observation. The ledger row R-?1 holds it with its workaround. In `build-and-caches.md` the workaround is to run the five compiles again, and to keep the caches rather than delete them.
- **Consequence:** Before a compiled run, check that the five jars are present (`build-and-caches.md`, "The library order").
- **Evidence:** One observation. Detail: `perf-probes/boxing/REPORT.md` section 1.
- **Could not resolve:**
  - "R-?1": looks like a placeholder for a ledger row with no number yet (`records.md` uses `?` in a row's number cell before `ledger.py add`). It cannot be looked up, so I cannot tell whether the row exists. Unclear wording, a citation that leads nowhere.
  - "with no jar": I can read it two ways. Either (a) none of the five jars is there, or (b) one of them is missing. `build-and-caches.md` says "a jar is missing", which supports (b). The title reads like (a). Unclear wording.
  - "seen once" against `build-and-caches.md`'s "Sometimes": the entry and the skill disagree on how often this happens. A small tension, not a blocker.

## F-237 "The compiled checker's `TypeWellFormedChecker` reports an ill-formed type whose span lies outside the expression ..."

- **Established:** Suppose the compiled checker finds an ill-formed type while checking an expression, and the type's source position lies outside that expression. It reports the error at the expression. The type of a call carries the source positions of the callee's declared type. So if a call passes a static argument that breaks the bound of a static parameter of the callee's result type, the error is reported at the call. Each call that produced the type gets one error, at the innermost expression where the check met it:
  - Expressions that the call's value flows into share the same type node and add no error.
  - A second, separate call with a static argument that prints the same way gets its own error.
  - If the type is ill-formed where it is written, the error stays at that declaration.
  - A local variable's right-hand side is checked before the lines that use the variable. So when a variable holds the call's value, the error is at the call, not at a later use.
- **Conditions:** Compiled checker only. The specification is silent on where the error goes, and the coordinator chose this place (`coordinator/CLIMB-BATCH-16.md`, call 4). There is a known gap. When two calls of one callee are nested and their static arguments print alike, only the inner call is reported and the outer call is not (R-776). The program is still refused.
- **Consequence:** Expect the checker's bound errors at the call site, once per call. Do not expect a second error at later uses, or at the outer call of a nested pair. A test that pins today's single error for the nested case, `XXXStaticArgBoundNestedCall`, will change when R-776 is fixed.
- **Evidence:** `TypeWellFormedChecker.scala` (`check`, `error`, `outside`, `within`, the `SLocalVarDecl` case). Gated by the six `compiler_tests/XXX...` tests listed. Detail: `compile-ladder/rung-checker-abstract-callsite/REPORT.md` sections 1 and 6, `SKEPTIC.md` 5.1 and 5.2, and `JUDGE.md`.
- **Could not resolve:**
  - "the coordinator's choice": the skill defines the curator but not the coordinator. From `CLAUDE.md` I guess it is the coordinating session. I cannot tell whether a coordinator's choice binds a worker as a curator's position does, or whether a worker may treat it as open. Missing concept: authority unclear.
  - Gated by `XXX...` tests: `tests-writing.md` defines an `XXX` test as a deferred defect that fails today. Read with that, these six look like defect records. F-383, later in this chunk, says a compiled test of a correct refusal is also `XXX`-named. Without F-383 I could not tell which of the six assert correct behaviour and which assert a gap. Only `XXXStaticArgBoundNestedCall` is marked as the gap. Unclear wording, resolved only by another entry.
  - The gap's mechanism: I cannot see why two separate calls with alike-printing arguments each get an error while two nested calls get one. The entry states the behaviour, not why. Not a blocker.

## F-98 "The harness checks three streams of a command ..."

- **Established:** For each command in a `.test` file, the harness can check three things: standard output, standard error, and a thrown exception. It uses the keys that `FileTests.generalTestFailed` reads.
  - `_WIcontains` collapses runs of whitespace in both the output and the expected text.
  - `_WImatches` collapses them in the output only.
  - A key that `generalTestFailed` does not know sets no check, so a misspelt key silently checks nothing.
  - A `run` step with no `run_out_*` key must produce output that contains `pass` or `PASS`.
- **Conditions:** Applies to all `.test` files.
- **Consequence:** Spell keys exactly. A typo turns a check off without any warning. Give a `run` step a `run_out_*` key, or make it print `PASS`.
- **Evidence:** Found by reading `FileTests.java`, `generalTestFailed`. No test is named.
- **Could not resolve:**
  - `_WImatches` is not in `tests-writing.md`'s list of checks. The entry makes clear it exists, so this is not a blocker. Clear otherwise.

## F-99 "The gate's thread count is pinned in the build file for the two suites, not in the calling shell."

- **Established:** `build.xml` sets `FORTRESS_THREADS=4` for both suites: in the `fastTrack` macro (`testFast`) and the `systemShard` macro (`testSystem`). That is P-125. Without the pin, the suites would inherit the caller's count: half the CPUs if it is unset, or 1 under `env.sh`. `fastTrack` also pins `JAVA_FLAGS=-Xmx4g -Xss64m`, because a compiled test's run step takes its heap and stack sizes from `JAVA_FLAGS`. If `JAVA_FLAGS` is unset, `bin/run` gives threads the JVM's default 1 MB stack. At four threads, that is too small for a deep recursion whose operands fork (R-640).
- **Conditions:** Applies to the two ant suites. The 1 MB stack applies to a compiled run step started with `JAVA_FLAGS` unset, for example outside the suites.
- **Consequence:** A worker's shell settings do not change the suites' thread count. When running compiled tests by hand, set `JAVA_FLAGS` (the setup lines do), or deep forking recursion can overflow its stack.
- **Evidence:** `build.xml` macros, P-125 and R-640. Detail: `build-efficiency.md` section 6.
- **Could not resolve:** Nothing that blocks. Clear.

## F-100 "`ant compileAll` deletes the caches folders when the sources or the implementation changed since the last successful build, and keeps them otherwise."

- **Established:** The build manages three caches folders: `default_repository/caches`, `local_repository/caches` and `default_repository/caches-one`.
  - At the start, `checkCaches` deletes a folder unless two things hold: the sources and the build directory are as the last successful build left them, and the folder's stamp is that build's.
  - At the end, `stampCache` keeps a folder only if its `implementation.stamp` equals the new build's. Otherwise it deletes the folder and recreates it, empty, with the new stamp.
  - After a deletion, `fortress run` fails with `NoClassDefFoundError: fortress/CompilerLibrary$GeneratorZZ32` until the library order refills the five jars, which takes about 2 minutes.
  - `ant cleanCache` deletes all three folders whatever their stamp. If the tree holds a successful build, it then stamps each folder with that build's stamp, so the next `compileAll` keeps whatever fills them.
  - `Shell.resetRepository` empties the calling run's caches folder. `CompilerJUTest`, `LibraryJUTest` and `OneLibraryJUTest` call it unless `fortress.junit.reset=false`, which `testFast` sets. `NightlyCompilerJUTest`'s `main` always calls it.
  - No `fortress` command compares the caches with the implementation, so `fortress compile` after a compiler rebuild clears nothing.
  - The linker rewrites a missing `global.map` as four zero bytes.
- **Conditions:** Only for the three folders the build manages. A private caches folder is not touched by the build (`build-and-caches.md`).
- **Consequence:**
  - After a build that changed the implementation, run the library order before any compiled run.
  - After `cleanCache` on a built tree, the next `compileAll` keeps the refilled caches.
  - A caches folder that the build does not manage keeps stale entries after a rebuild, because no command checks them.
- **Evidence:** Found by reading `build.xml` (comment "The caches and the implementation", `checkCaches`, `stampCache`, `cleanCache`) and the code. That a compile after a rebuild leaves the jars was run (`build-efficiency.md` section 2).
- **Could not resolve:**
  - `local_repository/caches`: the skill names only `default_repository/caches` and `caches-one`, and says `cleanCache` deletes "both folders". I do not know what `local_repository` is or what reads it. Missing concept, and it disagrees with the skill's count of folders.
  - "with the linker's untracked `global.map` in each that a compiled run has used": I can read "untracked" two ways. Either (a) not tracked by git, which is true of every cache file anyway, or (b) not covered by the stamp, so it survives something. I also cannot tell why it matters here. Unclear wording.
  - "the sources" in the title and in `checkCaches`: I can read this two ways. Either (a) the implementation's sources (Java, Scala, grammars, `Fortress.ast`), or (b) also the Fortress `.fss`/`.fsi` sources. Under (b), editing a library file would make `compileAll` delete the caches. I believe (a), but the entry does not say. Unclear wording.
  - "a `fortress compile` after a rebuild of the compiler clears nothing": a rebuild with `ant compileAll` would already have deleted the managed folders. So I cannot tell which case is meant: a private caches folder, or a rebuild done some other way than through ant. Unclear wording.

## F-102 "An `XXX*.fss` in the interpreter corpus is a gated expected-failure test."

- **Established:** `SystemJUTest` treats a file in `ProjectFortress/tests/` whose name starts with `XXX` as a test that must fail. The suite goes red if the test passes. The test needs a `.test` file only to name a refusal at load, like any program in `tests/` (F-383). An `XXX` test that imports an api together with its component, as `XXXImportImportCollision.fss` does, gets them from `ProjectFortress/test_library/`.
- **Conditions:** Interpreter corpus only. The compiled corpora have a different rule (F-103).
- **Consequence:** To record a defect that walk shows, name the file `tests/XXXName.fss`. When the defect is fixed, the test turns red and must be promoted. Put any helper api and component in `test_library/`, not in a new folder.
- **Evidence:** `FileTests.java` (`InterpreterTest`'s constructor and `SourceFileTest`'s branch for must-fail tests). `tests-writing.md`, "How `XXX` works". No gated test is named for the fact itself.
- **Could not resolve:**
  - "so it needs no new api folder": I do not know what an "api folder" is, or when a test would need one. Perhaps some other corpus keeps its apis in a folder of its own. Unclear wording.
  - It does not say how an `XXX` file with a `load_` `.test` behaves. `tests-writing.md` says such a test is green while walk loads the program and red once walk refuses it. The entry leaves this to F-383 and the skill. Not a blocker.

## F-104 "A thrown `CompilerError` takes a third path through the test harness ..."

- **Established:** `Shell` does not catch a `CompilerError` thrown by the code generator, such as a code-generator wall (`sayWhat`). So the harness sees it as an exception of the component named on the `.test` file's `tests=` line. If that component's name contains `XXX`, a compile or link exception counts as green, whatever the `.test` file is called. Only an unmet key of that command makes it red. A `compile_exception_contains` key pins the wall's text, so the test turns red when the wall disappears or its message changes.
- **Conditions:** Applies to exceptions from the code generator on the compiled path, keyed by the component that `tests=` names.
- **Consequence:** To record a wall, write an `XXX`-named component and a `.test` file with `compile_exception_contains=<text>`. Do not rely on the `.test` file's own name for the `XXX` effect.
- **Evidence:** Detail: `climb-batch-2/REPAIR-review.md` section 2. No test is named.
- **Could not resolve:** Nothing that blocks. Clear.

## F-113 "A harness run against another build's classes must set `FORTRESS_CACHES` to the folder that it names with `-Dfortress.caches`."

- **Established:** Suppose you run the harness with another build's classes and a private caches folder (`-Dfortress.caches=<folder>`). Each `.test` `run` step starts a separate `bin/fortress run`, which takes its class path from `FORTRESS_CACHES` (`bin/run_classpath`). So `FORTRESS_CACHES` must name the same folder. If it does not, the run step looks in a different caches folder and cannot find the program's jar. If the two builds differ only in the checker, the run step can use the tree's own classes, because a run executes no checker code.
- **Conditions:** Only for a harness run composed by hand against another build's classes. The failure message 'Could not load ... Resource not found' is inferred from the mechanism and was not observed in this case.
- **Consequence:** Set `FORTRESS_CACHES` to the `-Dfortress.caches` folder in any such run.
- **Evidence:** The class-path mechanism (`bin/run_classpath`). The message is inferred by analogy with R-757. Detail: `rung-return-type-rule/REPORT.md` section 4, and `worktrees.md`.
- **Could not resolve:**
  - "the tree's own classes serve the run step": I take this to mean the run step always uses the tree's own classes, not the other build's. The entry does not say what to do when the two builds differ in the code generator or the runtime, where those classes would be wrong. The limit is implied but not stated. Unclear wording.

## F-203 "`explorations/experiment/env.sh` sets up a shell for the gate's runners ..."

- **Established:**
  - `env.sh` sets `FORTRESS_HOME` to two folders above itself, which is its tree's root, and overwrites any earlier value. So sourcing another tree's `env.sh` runs that tree's code.
  - It sets the JDK, `FORTRESS_THREADS=1` and `JAVA_FLAGS`, and unsets `JAVA_TOOL_OPTIONS`.
  - It deletes a `/tmp/fortress*rats` folder only when nothing in it was written for an hour and every running `java` process started after that last write.
  - These scripts source it: `run-ladder.sh` and its copy in `baseline-2026-09-19/`, `microgpt-phase.sh`, `repair-r1-atomic-static/run-subset.sh` (run in copies by gate step 7), and `experiment/setup.sh`. Each ladder driver sets its own `JAVA_FLAGS` afterwards.
  - `microgpt-phase.sh` names the main tree's `env.sh` by absolute path. Step 7 rewrites its copies' `source` line to their own tree's `env.sh`.
  - The count stage's and distance stage's `run.sh` do not source it. Their headers tell the caller to source it first.
- **Conditions:** Holds for the scripts listed.
- **Consequence:** A worker does not source `env.sh`. A worker uses the skill's setup lines, which give the same settings. Running `microgpt-phase.sh` from a worktree runs the main tree's code. I infer this from the absolute path and the overwrite of `FORTRESS_HOME`; the entry does not say it.
- **Evidence:** Found by reading the scripts. The deletion rule is also in `build-efficiency.md` section 4.
- **Could not resolve:**
  - "the gate's runners": I can read this two ways. Either (a) the scripts that run the gate's stages, or (b) the agents that run the gate. Unclear wording.
  - Running the count or distance stage: their headers say to source `env.sh`, and this entry says a worker never does. I read "use the setup lines in its place", but the entry does not say so for these two stages. Unclear wording, a mild tension.

## F-234 "The start of a fresh JVM for each Fortress command that a worker types itself costs too little to pay for a resident compiler."

- **Established:** Starting a fresh JVM costs little compared with the rest of the work. This applies to one-off commands that a worker types: `bin/fortress`, `harness-one.sh`, `junit.sh`, or `java` of a Fortress main class. So a background "resident compiler" JVM, like Scala 2's `fsc`, would not pay for itself.
  - The suites start one JVM per test class and one per `testSystem` shard, not one per test. Only a compiled test's run step and a `.sh` test start another process.
  - Measured over 267 worker transcripts, the one-off commands took 17.5% of the wall time of workers' shell commands. Suites, builds and stages took 47.8%.
  - Of the workers' whole running time, the one-off commands took 6.4%, or 11.6% at most. Removing their JVM start-up would save at most 1.8%.
  - P-150 decides that no resident compiler is built.
- **Conditions:** One measurement. The time spent inside suites and stages was not measured.
- **Consequence:** Do not build a resident compiler (P-150).
- **Evidence:** `coordinator/process-engineering/fresh-jvm-commands.md` ("Summary", "What a resident compiler could save, at most", "Decisions not taken").
- **Could not resolve:**
  - "at most 1.8 % of that time": "that time" most likely means the workers' whole running time, but could mean the one-off commands' share. Unclear wording, but minor.

## F-283 "The 52 programs of the team's `DemoTests` reach their end under walk."

- **Established:** Each of the 52 demos, run alone from `ProjectFortress/demos` under walk, exits 0 within 600 s and prints no "fail". The conditions are an empty standard input, `wordcount2` run from the tree's root, and `tennisRanking` given its three data files. No suite runs the demos. P-79 keeps them running, and `tests-running.md`, "Outside the gate", says when to run the driver. `Generator2Demo` can stop with `IntegerOverflow` on some random data. One such stop is not a regression; run it again (R-986). The compiled checker refuses `trips.fss` (R-817).
- **Conditions:** Under walk. Checked on the code that `4445d848b` committed.
- **Consequence:** After a change to walk, the parser, a shared phase, a native helper or the interpreter's library, run the demo driver. Its output must read 'demos: 52 run, 52 reached their end'.
- **Evidence:** No gated test. The command is the driver in `rung-team-demos/REPORT.md` section 13, and its output on `4445d848b` is quoted. Detail: the same report section 3, and `climb-batch-27/REPAIR-review.md` section 2.
- **Could not resolve:**
  - "one such stop in a run is not a regression ... run it again": the entry does not say what a second stop after the rerun means. Unclear wording, but minor.
  - Why the compiled checker's refusal of `trips.fss` belongs here. I take it as a note that the demos are not checked on the compiled path. Not a blocker.

## F-383 "Walk's harness counts as a refusal at load a static error that a phase after the parse raises before the run, and a failure while a top-level variable is initialised ..."

- **Established:** `InterpreterTest.thrownAtLoad` counts an error as a refusal at load if it has a `StaticError` in its cause chain or a `Driver.evalComponent` frame. Two kinds of error qualify, and a walk `.test` file asserts either with its `load_` keys:
  - a static error raised by a phase after the parse and before the run, such as the disambiguator's;
  - a failure while a top-level variable is initialised.

  A refusal from the parser's syntax check, such as 'Object method n lacks a body.', arrives as a `ProgramError` of the parse. The harness reports it as 'Failed after load'. This is a defect: no plain walk test can assert such a refusal, so a compiled test asserts it instead (R-1160). A compiled test of a refusal is `XXX`-named and green when the compile refuses as its keys expect. A plain-named compile test is red whenever the compile reports errors. The library's `fail` prints `FAIL:` before it throws, and the harness fails any plain test whose output holds `FAIL`.
- **Conditions:** Walk's harness only. The gap for parser-syntax refusals is R-1160.
- **Consequence:**
  - Assert a parser-syntax refusal with an `XXX`-named compiled test, not a walk test.
  - A walk test can assert a `fail` failure only as a stop at load: a top-level initializer that throws it directly, not from a `do` block, with `load_exception_contains=FailCalled`.
- **Evidence:** `FileTests.java`, `InterpreterTest.thrownAtLoad`. `Library/FortressLibrary.fss`, `fail`. Test: `tests/TypecaseUndefinedArmWalk.test`. Detail: `rung-typecase-unbound-arm/REPORT.md` "10. Decisions", and `rung-library-arrays-strings/REPORT.md` section 1 item 8.
- **Could not resolve:**
  - "from a top-level initializer that throws it directly, not from a `do` block": I can read this two ways.
    - (a) The initializer calls `fail`. But then `FAIL:` is printed, and the previous sentence says that fails a plain test. Do `load_` keys skip the output check?
    - (b) The initializer throws `FailCalled` itself with `throw`, bypassing `fail`'s print. In that case the "failure that the library raises with `fail`" is not what is asserted.

    I also cannot tell why a `do` block would not work. Unclear wording, and the reader cannot write this test with confidence.

## F-404 "`explorations/coordinator/tools/seed-worktree.sh` copies `ProjectFortress/build` and `ProjectFortress/build-one` ..."

- **Established:** The seeding script copies `ProjectFortress/build` and, where the base build has them, `build-one` and `default_repository/caches-one`. The implementation stamp covers `build-one`. So a seeded worktree's first `ant` target finds sources and build unchanged and keeps both seeded caches. Without the `build-one` copy, two things would go wrong:
  - The first target prints 'Sources and build as the last build left them? no', rebuilds the Scala, and empties both `caches` and `caches-one`.
  - A compiled run under `FORTRESS_LIBRARY=one` before that target fails with the 'type ZZ ... not compiled over ... FZZ' error.
- **Conditions:** A worktree seeded from a base build that has `build-one`.
- **Consequence:** After seeding, the first `ant compileAll` should print '... yes' and keep both caches. If it prints 'no', the seed is wrong.
- **Evidence:** No test. In such a worktree the first `ant compileAll` prints '... yes' and keeps both caches (`88f286dc30`). Detail: `rung-boolean-equivalence/REPORT.md`, "Defects, and their homes".
- **Could not resolve:**
  - "(`88f286dc30`)": I cannot tell whether this is the commit that made the script copy `build-one`, or the commit at which the 'yes' output was observed. Unclear wording, but minor.

## F-239 "Under walk, an `if` clause that binds no name takes a `Boolean` by its value, an object named `Just` of a trait named `Maybe` as true and one named `Nothing` as false ..."

- **Established:** Under walk, a plain `if` clause (not the generator form `if x <- e then`) accepts three kinds of value:
  - a `Boolean`, by its value;
  - an object named `Just` (of a trait named `Maybe`), as true, whatever it holds;
  - an object named `Nothing`, as false.

  It refuses everything else with "If clause did not return boolean": numbers, strings, `()`, tuples, functions, and other objects. Walk goes by names only, so a program's own `Just` under its own `Maybe` counts. A refusal during a top-level initialisation counts as a refusal at load. The compiled checker refuses any non-`Boolean` clause. The specification allows only `Boolean`, so walk departs from it deliberately (R-746). The team's tests `maybeTest` and `naturalsTest` use `if` on a `Maybe`.
- **Conditions:** Walk only. This is a deliberate departure from `Specification/basic/expressions/if.tex`.
- **Consequence:** Keep this behaviour in walk; the gated tests fail if it changes. A program meant for both paths must use a `Boolean` clause.
- **Evidence:** Gated by `tests/IfClauseObjectWalk`, `IfClauseNumberWalk`, `IfClauseStringWalk`, `maybeTest` and `naturalsTest`. Detail: `rung-walk-overload-if/REPORT.md` section 1, "R-673".
- **Could not resolve:**
  - Whether walk checks the trait's name `Maybe`, or only the object's name. "an object named `Just` of a trait named `Maybe`" and "a program's own `Just` below its own trait `Maybe` counts" suggest both names are checked. "an object that is neither a `Just` nor a `Nothing`" suggests only the object's name. So would a `Just` that does not extend a `Maybe` count as true? Unclear wording.
  - "the coordinator's choice": as in F-237, I cannot tell whether this binds a worker as a curator's position does. Missing concept.
  - "of class `deliberate`": the ledger's class `deliberate` is not defined in the skill. `records.md` gives "a kind and an area". I guess it means a departure kept on purpose, not to be fixed. Missing concept.

## F-163 "`Specification-1.0-frozen/` is byte for byte the team's Working Draft of 2011-02-02 ..."

- **Established:** `Specification-1.0-frozen/` is exactly the team's Working Draft of 2011-02-02. `git diff --quiet` between the team's last draft commit `2f8b4331a` and `c02fa44d0` succeeds. `Specification/` is the copy the revival searches and changes. Only `fortress.1.0.pdf` in the frozen folder (2008) is the 1.0 text. In the frozen copy, Appendix I is the team's stub. In `Specification/` it records the revival's changes (P-96). `Specification/fortress.pdf` is a draft build, so the `\note` boxes print. A third text, the restart, is later on some topics (F-166).
- **Conditions:** Holds as stated.
- **Consequence:** Cite the frozen folder as the 2011 Working Draft, not as "1.0". Change only `Specification/`. Follow `specification.md` to cite and change each copy.
- **Evidence:** The `git diff --quiet` command. Detail: `reviews/spec-change-form.md` sections 5 and 7.
- **Could not resolve:**
  - What commit `c02fa44d0` is (presumably the revival commit that added the frozen copy). Not a blocker. Clear.

## F-166 "On the topics of its Types chapter, the team's latest word is the unfinished restart ..."

- **Established:** On topics that the restart's Types chapter covers, `Documentation/Specification/` is the team's latest statement, though never adopted. It restates the exclusion rule as "instantiation exclusion" and adds `covariant`. On everything else it is silent or a stub, and `Specification/` is the only statement. That covers the rest of static parameters, traits beyond the stub, exceptions, components, and the numeric library. P-25 decides which text governs, including on `covariant`. The type group's POPL 2019 paper is later than both (F-271).
- **Conditions:** Topics of the restart's Types chapter only.
- **Consequence:** Being "latest" is not the same as governing. Consult P-25 for which text governs. Cite the restart beside `Specification/` where it covers a topic (`specification.md`).
- **Evidence:** Detail: `coordinator/spec-lineage.md` section 6, and "Coordinator's check (2026-09-26)".
- **Could not resolve:**
  - "On the rest of static parameters, and on traits beyond a stub, exceptions, components and the numeric library": the phrase list is hard to parse. I read "traits beyond a stub" as "traits, where the restart has only a stub". Unclear wording, but minor.
  - `covariant`: a variance modifier. The skill says generics are invariant in the revival. Whether `covariant` is in or out depends on P-25, which I have not read. Not a blocker.

## F-169 "The Working Draft never wrote static-argument inference, never named the type that a library gives an integer numeral, and never named a range's integer type."

- **Established:** The Working Draft leaves three things unwritten, and the restart adds nothing on any of them:
  - Its inference chapter is only a heading and notes.
  - It describes numeral types such as `NaturalNumeral[\n,10,v\]`, and says libraries define coercions from numerals to integers and rationals. But a note of its own leaves the numeral types' hierarchy undescribed, and it names no type that a library declares for a numeral.
  - Its ranges section names no integer type.

  So the current specification text on these topics is the revival's. The revised text states F-173's inference rule and F-170's ranges. It gives an integer numeral the type `NaturalNumeral[\n, r, v\]`, with its numbers as static arguments (P-174).
- **Conditions:** Working Draft and restart only.
- **Consequence:** Citing `Specification/` on these topics cites the revival, not the team. Do not attribute them to the designers.
- **Evidence:** `reviews/numerics-plan-coordinator/evidence-B.md` sections 1 and 2. `Specification-1.0-frozen/basic/expressions/literals.tex`, "Literals". `Specification/basic/expressions/literals.tex`, "Literals".
- **Could not resolve:**
  - "never named the type that a library gives an integer numeral" against "gives an integer numeral the Working Draft's `NaturalNumeral[\n, r, v\]`": the Draft did name `NaturalNumeral`, and the revision adopts that very type. So I cannot tell what was missing. Two readings:
    - (a) The Draft named the numeral types but never said that a library declares them as a numeral's type.
    - (b) "The type a library gives" means a default integer type such as `ZZ32`, which the Draft never named.

    Unclear wording; the title and the last sentence pull apart.
  - What `n`, `r` and `v` stand for. `r` is plausibly the radix (10 in the example). `n` and `v` I cannot place. The skill points to `revival-changes.md` "Numbers", which I may not read. Missing concept.

## F-319 "A comparison at a NaN or at 0/0 answers `false`, on the specification's word too."

- **Established:** The specification's overview of operators, with an Appendix I entry, now says:
  - `<`, `<=`, `>` and `>=` return `false` at a floating-point NaN and at the rational 0/0;
  - `CMP` returns `Unordered` at a NaN;
  - -1/0 and 1/0 order below and above every finite rational.

  Walk does this, and so does the compiled path at a NaN. The compiled library has no `CMP` on floats and no `QQ`. Nothing raises `FloatingComparisonError` or `RationalComparisonError`, though both are still declared. Walk departs when 0/0 is compared with itself (R-440). The restart's operator overview still says both comparisons raise; the revision did not touch it.
- **Conditions:** The compiled path covers NaN only, with no `QQ` and no float `CMP`. Walk departs at 0/0 against 0/0.
- **Consequence:** Expect `false` from these comparisons and no exception. Do not cite the restart's operator text on this point.
- **Evidence:** Test: `tests/ComparisonAtNaNWalk`, and the NaN asserts of `compiler_tests/NativeHelperFamilyFloatCompiled` and `NativeHelperFamilyRR32Compiled`. Detail: `rung-spec-nan-comparison/REPORT.md` sections 1, 2 and 7.
- **Could not resolve:**
  - "It builds P-159": "builds" could mean "implements" or "extends". I read it as "this fact is how P-159 is carried out". Unclear wording, but minor.
  - "Walk departs at 0/0 against itself": the entry does not say how walk departs, whether by answering `true`, raising, or something else. Unclear wording; a worker cannot tell the bad answer without R-440.
  - "both comparisons raise": I can read "both" two ways. Either (a) the float and the rational comparisons, or (b) the NaN and the 0/0 cases. Unclear wording, but minor.

## F-371 "The team's texts describe no inference of the types that a declaration leaves out, beyond copying them from the exported api."

- **Established:** The team describes only one way to fill in a type that a declaration leaves out: copy it from the exported api. Nothing else is described:
  - For a method that takes its types from the declaration it implements, the Working Draft has one sentence and two examples (`catalyze(reaction)` in `Enzyme`, `append(xs)` in `Cons`), but no rule.
  - The whole-program inference chapter is a heading and notes, and the 2012 restart's chapter is a heading.
  - The type group's papers infer only a call's type arguments, and write every parameter type.

  So R-405's gap has no design from the team to build. That gap covers an untyped parameter that no exported api types, and a parameter whose type only its uses could supply, such as `f(x) = x^2 + sin x - cos 2 x`.
- **Conditions:** Not searched: the 2012 patents, the printed 1.0 alpha and beta, and a 2007 email that a note cites.
- **Consequence:** A citation for such inference cites examples, not a rule. Building it would be new design, not revival.
- **Evidence:** Read in the specification, the restart and `Papers/`. Detail: `reviews/omitted-types-intent-2026-11-16.md`, two sections.
- **Could not resolve:**
  - It does not say what a worker should do on meeting R-405's gap, for example switch to exploring or treat it as a question for the curator. `SKILL.md`, "When to explore", suggests a conflict or gap goes to exploring. The entry stops at "no design to build". Unclear wording; the consequence is not stated.

## F-182 "Both paths refuse a `type` alias, a `test` declaration of the form `test Id[gens] = Expr`, and a `property` declaration, in the index builder that both paths run."

- **Established:** At top level, `IndexBuilder` meets three declaration forms with an internal error, `bug("Not yet implemented: ...")`: `TypeAlias`, `TestDecl` and `PropertyDecl`. Both paths run this index builder.
  - The ledger rows hold each case's messages, including the forms inside an object: the type alias R-18, the `test` declaration R-121, the `property` declaration R-122. Inside an object, a `test` declaration does not parse.
  - R-18 was observed under walk, `typecheck` and `compile`. The other two were observed under walk, and found by reading for the compiled path.
  - A function with the `test` modifier is a different form, and it runs under `fortress test` (R-120).
- **Conditions:** At top level. Forms inside an object are in the rows.
- **Consequence:** Do not write these three forms in a program. Use a `test`-modified function for tests run by `fortress test`.
- **Evidence:** The three rows, and `explorations/aliases-units-report.md`, "Q1.3 Probes".
- **Could not resolve:**
  - "`test Id[gens] = Expr`": I take `gens` to be a list of generators, but the skill does not describe this form. Missing concept, but minor.
  - "refuse": the refusal is an internal error (a crash, `bug`), not a proper static error. Clear once read, not a blocker.

## F-185 "The suites run two corpora ported by hand, and no test compares the two paths on one program."

- **Established:**
  - `tests/` shares no file name with `compiler_tests/`. The 11 names it shares with `other_compiler_tests/` belong to different programs.
  - `fortress.unittests.noopt=true` in `default_repository/configuration` turns off the bytecode optimizer's tests.
  - `TransactionJUTest.testReadSet`'s multi-threaded check is commented out in `TestTask.java`, as the team left it.
  - Gate step 7 runs the programs of `tests/` on the compiled path too, each judged by its own verdict, not against walk's (F-97).
  - One unrepeated count found 121 `.fss` files in the suites' directories that no test runs, and some directories orphaned.
- **Conditions:** The count of 121 is from one count, not repeated.
- **Consequence:** A difference between walk and the compiled path on the same program is caught by no test. Step 7 checks only that a program passes on the compiled path. A file in a test directory may not run at all.
- **Evidence:** Detail: `coordinator/map/test-coverage.md` sections A.1, A.4 and C.1.
- **Could not resolve:**
  - "two corpora ported by hand": I cannot tell what was ported from what. One reading is that the compiled tests were hand-translated from walk tests, or the reverse, so no file is shared. Another is that each corpus was written separately. Unclear wording.
  - How the optimizer switch and the commented-out `testReadSet` check relate to the title, "no test compares the two paths". They read as separate subjects in one entry, so I cannot tell what a worker should take from them here. Unclear wording.
  - "orphaned": I read it as "run by no suite". Minor.

## F-?1 "`RatsUtil.getTempDir` deletes its `fortress<random>rats` parser folder by a shutdown hook, so only a JVM killed without its hooks leaves one."

- **Established:** A JVM that makes a parser directory deletes it on exit, through a shutdown hook. A folder is left behind only when the JVM is killed without running its hooks, such as by `SIGKILL`, which `timeout -k` sends once its grace period ends. `env.sh` deletes a left-over folder in `/tmp` only once it is idle (F-203).
- **Conditions:** Every JVM that makes a parser directory through `RatsUtil.getTempDir`.
- **Consequence:** Left-over `fortress*rats` folders come from killed runs. `timeout -k` leaves one when it has to kill.
- **Evidence:** Test: `syntax_abstractions/rats/RatsTempDirJUTest.java`. Detail: `rung-front-end-build/REPORT.md`, "What changed and why, row by row".
- **Could not resolve:**
  - "F-?1": a placeholder number. The entry cannot be cited, and I cannot tell whether it has been added to FACTS. Unclear wording.
  - It contradicts the skill. `build-and-caches.md` defines the parser directory as one that "The run makes ... in its JVM's temporary directory and never deletes it". The skill also warns that hundreds once filled the disk and tells you to remove them by hand. The entry says the JVM deletes it. A reader cannot tell which holds now, or whether the manual `rm -rf <tree>/tmp/fortress*rats` advice still applies. Unclear: the record and the skill disagree.
