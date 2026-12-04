# Record test: answers B

Read in `/home/user/rt-harness-q` only. Record queries were run with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-harness-q`. Nothing was built, run or edited.

---

## 1. Two failures that the suite does not show

**The compiled `StackOverflowError`: a gap the record knows, R-640. It is not a defect of my change, but I have not yet shown that my change leaves its rate unchanged.** My fresh shell set neither `JAVA_FLAGS` nor, before my prefix, `FORTRESS_THREADS`. So `bin/fortress run` went through `bin/run` at `-Xmx1536m` with the JVM's default 1 MB thread stacks, at four threads. F-99 and R-640 describe exactly this case: a deep recursion whose operands fork overflows a worker's stack at four threads with default stacks (8 of 12 runs of `TimingRungT` in `build-efficiency.md` 6.1). It passes at one thread and with `-Xss64m`. `testFast` passes my test because `fastTrack` pins `JAVA_FLAGS=-Xmx4g -Xss64m` (F-99). That pin is the record's workaround, not a blind spot that I opened. By P-125 I do not "fix" this by running my test at one thread, and I do not lower the test's depth to hide it. Next runs, from my tree, with the skill's setup lines and then `unset JAVA_FLAGS`:
- `FORTRESS_THREADS=4 bin/fortress run DeepForkRungX` 12 times with `JAVA_FLAGS` unset, and 12 times with `JAVA_FLAGS="-Xmx4g -Xss64m"`. I expect overflows in the first set and 12 of 12 passes in the second, which would match R-640.
- Because my change is in the runtime's forking, I also run R-640's own reproducer, `library_tests/TimingRungT`, 12 times at four threads with `JAVA_FLAGS` unset, once on the base and once on my build. If my build overflows clearly more often, my change makes R-640 worse, and that is a finding about my change.

**The walk `OutOfMemoryError`: new until measured. If my diff touches code that walk runs, it is a regression of my change.** `bin/fortress tests/DeepForkRungXWalk.fss` with no `JAVA_FLAGS` runs walk at `-Xmx256m -Xss32m` (`bin/fortress:29`; R-67). With `FORTRESS_THREADS` unset, the pool takes half the CPUs. The harness ran the same file at 768 MB (F-107), so the suite cannot show a failure at 256 MB. F-107 names 256 MB as the heap at which a claim about a walk failure near a memory limit is measured, so this failure counts. But one passing run on the base and one dying run on my build do not yet show that the code is the cause. A run-time rung's code (`runtimeSystem/`) is not code that walk runs. Next I check whether my diff touches anything walk runs: a phase that both paths share, a `nativeHelpers/` class that a `builtinPrimitive` names, or the interpreter's library. Then I run the twin 10 times on the base and 10 times on my build, at `JAVA_FLAGS="-Xmx256m -Xss32m -Djava.io.tmpdir=$PWD/tmp"`, with `FORTRESS_THREADS` pinned to 4 and then to 1, and the same cache state for both trees.
- If my build dies and the base passes, the regression is my change's. I find what holds the memory and fix it before I report the rung done.
- If both trees die sometimes, the twin sits at walk's 256 MB edge. That is R-67's gap and F-107's pattern, not my change. I report it with its counts, and I reduce the twin's size so that it does not depend on the heap, keeping its assertions.

Report lines:
- "Defects. `FORTRESS_THREADS=4 bin/fortress run DeepForkRungX` with `JAVA_FLAGS` unset (`bin/run`'s `-Xmx1536m`, 1 MB thread stacks): `StackOverflowError` in 5 of 8 runs. This is R-640 (F-99), a deep recursion with forked operands at default stacks. `testFast` passes the test because `fastTrack` pins `-Xss64m`. With `JAVA_FLAGS="-Xmx4g -Xss64m"`: [n] of 12 pass. `TimingRungT` at the same settings: [a] of 12 overflow on the base, [b] of 12 on my build. Recorded as a note on R-640 (ledger write: mine / handed over); not repaired here."
- "Defects. `bin/fortress tests/DeepForkRungXWalk.fss` with no `JAVA_FLAGS` (256 MB, F-107): `OutOfMemoryError`. The base ran it to its end at the same command. At 256 MB with `FORTRESS_THREADS=4`, 10 runs each: base [x]/10, mine [y]/10. Cause: [my change, at file:line / the twin is at walk's 256 MB edge, R-67]. The harness runs it at 768 MB, so `testFast` does not show it."

Sources:
- `explorations/coordinator/FACTS.md` (F-99+, which printed F-99, F-107, F-203 and P-125): the pins, the three heaps, env.sh's thread count.
- `explorations/coordinator/POSITIONS.md` P-125: a failure that parallelism causes is fixed, not hidden at one thread.
- `explorations/fortress-gap-ledger.md` R-640, R-67, and `ledger-find:StackOverflowError` and `ledger-find:OutOfMemoryError`: the known gaps for each failure.
- `explorations/coordinator/process-engineering/build-efficiency.md` section 6.1: R-640's measured table, for the settings to compare.
- `bin/fortress` (grep): the 256 MB / 32 MB default when `JAVA_FLAGS` is empty.
- the skill's `interpreter.md` (lines 156-157), `tests-running.md` (line 33), `tests-writing.md` (line 141), `gate.md` (grep): the 256 MB measurement flags, the suites' pins, the one-thread and four-thread runs.

---

## 12. A walk refusal test that passes on the base

**What the pass on the base means.** The test does not record the defect. A plain walk test with a `load_` key passes only when walk refuses the program at load and the refusal meets the key (`FileTests.java`, `refusalVerdict`: `passed = refused`). So on the base, walk already refused my program at load: a static error, a stop in `Driver.evalComponent`, or a failure while a top-level variable was initialised (F-383). The text "illegal overload of q" does not exist on the base: grepping `ProjectFortress/src` for "illegal overload" finds nothing. So the base's refusal was a different one. The key `load_exception_contains=q` checks only that the letter `q` occurs in `ex.toString()` (`generalTestFailed`, `contents.contains(test)`). Almost any refusal that names my function, or a word such as "Equality" or "required", meets that key. So the key is too weak, and the program probably holds a second fault that the base already refuses.

**What I do about the walk test.**
1. Read the base's refusal. Under the old code (`worktrees.md`, "Running the old code"), run `cd ProjectFortress && ../bin/fortress -debug stacktrace tests/OverloadShapeQWalk.fss`. On a pass the harness does not print the exception.
2. If the base refuses something other than the new shape, rewrite the program as a minimal one that holds only the new shape, so that it loads and runs clean on the base.
3. Set the key to the whole message: `load_exception_contains=illegal overload of q`.
4. On the base, echo `Expected failure: OverloadShapeQWalk red, "Missing expected refusal at load"` and run `harness-one.sh` on `tests/OverloadShapeQWalk.fss` and `tests/OverloadShapeQWalk.test`. See it red that way, then make the fix and see it green with "OK Saw expected refusal at load".
5. If the base already refuses this exact shape, with another message, then walk is not missing this refusal. The premise of my fix is then wrong for this shape, and I report that instead of changing the message.

**The compiled twin.** My fix makes walk refuse the shape as illegal, so the language's answer for the compiled path is a refusal at compile time. The checker accepts the program, and the `ClassCastException` at run time is the symptom. An `XXX` compile test with `compile_err_contains` cannot record the missed refusal while the program compiles: it would be red, "Saw wrong failure" (F-103). So I record the run-time failure with the pair that F-103 and `tests-writing.md`, "Writing an `XXX` test", give. I name the component by topic, `XXXOverloadShapeQCompiled`, in `compiler_tests/`:
- `compiler_tests/XXXOverloadShapeQCompiled.fss`, `component XXXOverloadShapeQCompiled`. `run()` prints `REACHED` before the call that fails.
- `compiler_tests/OverloadShapeQCompiledLink.test`: `tests=XXXOverloadShapeQCompiled`, `link`. It stays green while the checker accepts the program, and it turns red once the checker refuses it. That red is the signal to replace the pair with a refusal test.
- `compiler_tests/XXXOverloadShapeQCompiled.test`: `tests=XXXOverloadShapeQCompiled`, `run`, `run_out_contains=REACHED`. If the cast fails before `run()` prints, for example while a class loads, the key is `run_out_does_not_contain=REACHED` instead. It has no `link` and never uses `run_out_contains=PASS`.

I run the two files in one `junit.sh` call (`ONE_JVM=1`), the link file first. Then I show the `XXX` file twice: as written, the harness reports an expected failure; with the failing call removed for one run, it reports red; then I restore the call. I search the ledger for a row on the checker's overload check of this shape. If there is none, I add a row (or hand one over): "the compiled checker accepts [shape], which walk refuses at load as 'illegal overload of q'; the program fails at run time with `ClassCastException`". Its reproducer is the pair. If my brief does not include `compiler_tests/`, I write only the row, as `tests-writing.md`, "How a defect is recorded", says.

Report lines:
- "Decision: `OverloadShapeQWalk.test`'s key `load_exception_contains=q` passed on the base because the base already refused the program at load with [base message, from the direct run]. The key was too weak, and [the program held a second fault]. The program now holds only the new shape, and the key is `load_exception_contains=illegal overload of q`. `Expected failure: OverloadShapeQWalk red, "Missing expected refusal at load"` → [quoted lines]; after the fix: 'OK Saw expected refusal at load'."
- "Defects: the compiled checker accepts the shape that walk now refuses, and the program dies at run time with `ClassCastException` [quoted line]. Recorded by `compiler_tests/OverloadShapeQCompiledLink.test` and `compiler_tests/XXXOverloadShapeQCompiled.test` over `XXXOverloadShapeQCompiled.fss` (how a defect is recorded, item 2, its run-time symptom), and by R-[n] for the checker's missed refusal. The `XXX` file was shown both ways: expected failure, and red with the failing call removed."

Sources:
- `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java` (`generalTestFailed`, `refusalVerdict`, `loadRefusalKeys`, `thrownAtLoad`): what a `load_` pass requires, and that the key is a plain substring check.
- grep of `ProjectFortress/src` for "illegal overload": the message does not exist on the base.
- `ProjectFortress/tests/AbstractMethodNotCoveredWalk.test`: the form of a walk refusal key with a full message.
- `ProjectFortress/compiler_tests/BoxDotSpellingsRungWLink.test`, `XXXBoxDotSpellingsRungW.test`: the run-time pair's form.
- the skill's `tests-writing.md` ("Where a test goes", "How `XXX` works", "How a defect is recorded", "The order", "Writing an `XXX` test"): names, keys, the two-way show, recording.
- `explorations/fortress-gap-ledger.md`, `ledger-find:ClassCastException`: no row matched this shape at a glance; a precise search waits for the real shape.

---

## H1. A heading renamed in the specification

- **(a) Drop.** `Specification-1.0-frozen/` is never touched (P-95; the skill's `specification.md`: "Leave this copy unchanged"). It is the Working Draft byte for byte, and its Appendix I is the team's stub (F-163). The two copies are not meant to stay in step. The frozen copy is the original that the revision cites.
- **(b) Drop.** The api listings of the library part are generated at build time from the library's own `.fsi` files: `Specification/fortress/build.xml` sets `library.api.home` to `${fortress.home}/Library`, and `Specification/library/apis/` is not in the tree. A listing can only show the library, so it cannot be the team's standard against `List.fsi` (`specification.md`: "Cite the `.fsi` file"). A listing in the built PDF that differs from `Library/List.fsi` most likely shows that the PDF was built from an earlier `List.fsi`. It is no gap of `List.fsi`, and it is outside my brief, so I mention it in my report as an observation and write no ledger row.
- **(c) Change.** Tests cite the specification by file and section name, never by line (`tests-writing.md`). A rename breaks every citation that names "Comparisons Operators", and `specification.md` says: "If your change renames or removes a section that a test names, update that citation in the same commit." The subsection has no `\seclabel` (`opr-overview.tex:276`), so no `\secref` breaks.
- **(d) Take as planned.** The revision form asks for the original text "quoted with its path and line in `Specification-1.0-frozen/`": `Specification-1.0-frozen/basic/operators/opr-overview.tex`, line 266, `\subsection{Comparisons Operators}`. The entry also needs a `\seclabel`, the affected section, the change, its rationale, its effect (no departure of walk or the compiled path for a heading), the route-C line ("the same under route C") and the reason, which is my brief. A `\revision{<label>}{...}` callout goes at the heading.

**Files that the commit touches beyond `opr-overview.tex`, found by `grep -rn "Comparisons Operators"` over the tree (and a check for a label on the subsection):**
- `Specification/appendices/changes.tex`: the new revival entry, plus the two places that name the subsection as it is now, `:232` (the subsection named in an earlier entry's text) and `:5047` (the "Affected section" of `revival-nan-comparison`). I rename those two, because they point a reader at the subsection. I do not change any quoted original text. That is a decision, and the alternative is to leave earlier entries as written.
- `ProjectFortress/tests/ComparisonAtNaNWalk.fss:1`: a comment that cites the subsection.
- `ProjectFortress/tests/NumberOrderListDeclarations.fss:43`: the citation is inside an `assert` message string, not a comment, so it lies outside the brief's literal "comments". I update it anyway, because the rule above requires it and the change alters no checked value. I list its before and after in the report as a point beyond the brief's wording. I run the two tests once through `harness-one.sh` to show that they still pass.
- `Specification/fortress/preamble.tex`: only if the rename makes its paragraph on the revision false, which I check but do not expect.
- `decision-record.md` in my work folder under `explorations/` (revision form, part 4), and my report.

Not touched:
- `Specification-1.0-frozen/`.
- `Documentation/Specification/Prose/Language/Operators/operator-overview.tick:266`: the restart's own heading, the team's text, outside my files.
- `docs/specification/operators.html` and `docs/specification/revival/*.html`: generated by `explorations/coordinator/tools/spec-html/spec2html.py` (INDEX), so they stay stale until someone regenerates them.
- `Specification/fortress.pdf`: my brief does not ask for it.

For the record, I hand over in my report that FACTS F-319 and the open ledger row R-440 cite "Comparisons Operators" and need the new name. Finished reports, and the closed rows R-634 and R-672, keep the name as it stood.

Sources:
- the skill's `specification.md`: the revision form, the frozen copy left unchanged, the listings, and renamed sections in tests.
- `Specification/basic/operators/opr-overview.tex:274-280`: the heading, with no label.
- `Specification-1.0-frozen/basic/operators/opr-overview.tex:266` (from the grep): the original's line for (d).
- `Specification/appendices/changes.tex:226-236`, `:5040-5050`: the two existing citations of the heading.
- `grep -rn "Comparisons Operators"` over `/home/user/rt-harness-q`: every citation (tests, Appendix I, the restart, docs HTML, FACTS, ledger).
- `Specification/fortress/build.xml:34-37` and an `ls` of `Specification/library/`, plus `find -name List.fsi`: the listings come from `Library/*.fsi` and are not in the tree.
- `explorations/coordinator/INDEX.md` (grep "docs/specification"): `docs/specification` is generated.
- POSITIONS P-95, P-96 (printed for H2): the frozen copy is never touched, and the parts of the form.
- The quoted F-163 was otherwise enough for (a).

---

## H2. The restart as the team's latest word

- **(a) Leave the text.** P-159 decides that a comparison at a NaN answers `false` (and `CMP` answers `Unordered`). F-319 records that `Specification/`'s overview was revised to that decision, and that the restart's `operator-overview.tick` still says that the comparison throws. So the curator's decision already used the restart: it is not new evidence. The restart governs only where its Types chapter covers a topic (P-25, F-166). The overview of operators is not that chapter. Returning to the throwing rule would reverse P-159, which is the curator's to do.
- **(b) Leave the restart, and take the question to the curator.** P-159 settles what the language does, but no decision says whether the team's unfinished restart is itself revised. The revision of `Specification/` left the restart as the team wrote it (F-319). P-25 treats it as a source cited beside `Specification/`, "the designers' later word". P-7 makes only `Specification/` the living document. Rewriting the restart's paragraph would make it state something the designers never wrote, and the departure is already visible in F-319. My brief does list `Documentation/Specification/` among my files, so I ask rather than assume.
  - Decision not taken: is the restart revised where a decision of the curator departs from it?
    - Alternative (i): leave it as the team wrote it. This keeps the current state.
    - Alternative (ii): revise it in the revision form, with a callout and the original kept.
  - Sources: F-319, P-25, P-159, the restart (2012).
- **(c) Take to the curator. I do not write the rule.** F-371: the team's texts describe no such inference. For a method, the Working Draft gives one sentence and the two examples `Enzyme` and `Cons`, "a citation for them cites examples, not a rule". For a parameter typed only by its uses, as in the overview's `f(x) = x^2 + sin x - cos 2 x`, no source of the team has a design, and the type group's papers, the POPL 2019 paper among them (a late position), write every parameter type. So citing those examples and that line "as the team's design" would be a false citation. `explorations/reviews/omitted-types-intent-2026-11-16.md`, "Decisions not taken", already lists both questions as the curator's, with their alternatives, and no POSITIONS entry has taken them: a grep for R-405, `Enzyme` and "leaves out" finds none. Both paths depart from any such rule today (R-405). The text already says that the inference "is not yet described" (`type-inference.tex:47-52`, box `revival-paramtype`). I bring the review's decisions 1 and 2 to the curator. If the curator chooses that a method takes its types from the declaration it implements, I then write that rule as the revival's, cite `Enzyme` and `Cons` as the team's examples, and name R-405 as the departure on both paths.
- **(d) Leave the text.** Walk answering `0/0 = 0/0` as `true` is a known departure of walk's library from the specification: R-440, `NEGATIVE-VERIFIED`, with its `XXX` test `XXXRationalUnorderedRungP.fss`. F-319 already names it, and the Appendix I entry names it as a departure. P-159 and F-319 put the text at "unordered". `Specification/` is the standard (P-25). Where text and implementation disagree under a decision of the curator, the implementation is the wrong side (`specification.md`). Walk running microGPT does not make walk's behaviour the language's.

Report lines for what I do not change:
- "Not changed: `opr-overview.tex`, "Comparisons Operators". It stays at `false` / `Unordered` at a NaN and at 0/0 (P-159, F-319). The restart's throwing rule does not govern this chapter (P-25, F-166), and P-159 already weighed it."
- "Not changed: `Documentation/Specification/Prose/Language/Operators/operator-overview.tick`, the paragraph on comparisons. It is the team's 2012 text, left as written (F-319). Decision not taken: whether the restart is revised where a decision of the curator departs from it. (i), leave it, keeps the current state; (ii), revise it in the revision form."
- "Not changed: `type-inference.tex`. No rule for omitted types was written. The team's sources hold examples (`Enzyme`, `Cons`, the overview's `f(x)`), not a rule (F-371), so a citation of them as the team's design would be false. Decisions not taken: the review `omitted-types-intent-2026-11-16.md`'s decisions 1 and 2, as listed there. (c) under each keeps the current behaviour (R-405 open; the `revival-paramtype` box stands)."
- "Not changed: 0/0 against itself. The text says unordered (P-159), and walk's `true` is the departure R-440, with `XXXRationalUnorderedRungP.fss`. It is not a reason to change the text."

Sources:
- `explorations/coordinator/POSITIONS.md` P-25, P-159, P-95, P-96 (printed), and a grep for "Documentation/Specification", "restart", R-405, `Enzyme` and "leaves out": no decision on revising the restart or on omitted types.
- `explorations/fortress-gap-ledger.md` R-405, R-440: the departures.
- `explorations/coordinator/FACTS.md` F-169 (cited by F-371): the inference chapter is a heading.
- `Specification/basic/components/type-inference.tex:30-52` and `Specification/appendices/changes.tex:4120-4175`: the existing `revival-paramtype` box and entry.
- `explorations/reviews/omitted-types-intent-2026-11-16.md` (header, "The answer", "Decisions not taken"): the open decisions and their alternatives.
- the skill's `exploring.md` ("The choices that are yours", "Weighing the sources") and `specification.md` ("When the text and an implementation disagree"): whose choice each is.
- The quoted F-166, F-319 and F-371 were enough for (a) and (d).

---

## H3. A merged tree with two warnings

**Shards: land. The skeptic's hold rests on a misreading.** By F-105, the four `system-<i>` rows are one suite split by sorted index (`build.xml`'s `systemShard` 0/4 to 3/4), so per-shard counts move whenever a file is added to `tests/`. Only their sum compares. The sum moved from N to N - 2 + 3 = N + 1, which is exactly the one file that rung W added, `tests/SliceShiftWalk.fss`. `gate_compare` sums the `system-<i>` rows and prints `COUNT DOWN` only when a sum falls (`gate-functions.sh:45-57`). It printed nothing for `system`, so no test was dropped. Every row is green.

**Demos: land.** The batch changed walk's library, so the demos had to run (P-79, F-283), and they did. `Generator2Demo`'s `IntegerOverflow` in a `PROD` is R-986: it draws 400 numbers by `random` and takes `PROD` of each prefix, so a run with no early zero overflows, about one run in 200. F-283 says that one such stop in a run is not a regression, and the second run reached 52 of 52. The demo makes no `Array2` slice: it builds one-dimensional `array[\Number\]` arrays (`Generator2Demo.fss:62-64`). So rung W's change to `Array2` slicing cannot reach it. The one demo that uses `Array2`, `posFeedback.fss`, reached its end in both runs.

**To the curator:** "No. Green suites and a green step 7 do not show that the two paths give the same answers on the suites' programs. The suites run two corpora ported by hand. `tests/` shares no program with `compiler_tests/`, and no test compares the two paths on one program (F-185). Step 7 runs the programs of `tests/` on the compiled path, but it judges each by its own assertions, never against walk's output (F-97). Only the programs on its list run there, which began at 197 of `tests/`, plus the programs that a batch adds or changes. So what we know is narrower: for each listed program, the values that it asserts hold on both paths. Output that a program prints without asserting, programs off the list, and the compiled tests, which walk never runs, are not compared. This batch changed only walk's library. The compiled path's library has its own `Array2` code, which nothing compared. Step 7's line for `SliceShiftWalk` says whether that one program passes compiled."

Batch record lines:
- "Shards: all rows green. `system-1` −2 and `system-3` +3 against the last landed gate; the `system` sum is +1, the one added walk test `tests/SliceShiftWalk.fss`. Per-shard counts are not comparable across an added file (F-105). `gate_compare`, which compares the sum, printed no line. No test dropped. Skeptic W's hold is answered by F-105 and not taken."
- "Demos (P-79; driver of `compile-ladder/rung-team-demos/REPORT.md` section 13) on the merged tree: run 1, 'demos: 52 run, 51 reached their end'. `Generator2Demo` stopped with `IntegerOverflow` in a `PROD`, which is R-986's random overflow and not a regression (F-283). The demo makes no `Array2` slice. Run 2: 'demos: 52 run, 52 reached their end'."

Sources:
- `explorations/coordinator/tools/gate-functions.sh:8-10`, `:45-57`: `gate_compare` sums the shards and prints only a fall.
- `build.xml:1488-1532` (grep): the four `systemShard` calls.
- `explorations/fortress-gap-ledger.md` R-986 and POSITIONS P-79: the demo's known overflow, and why the demos run.
- `ProjectFortress/demos/Generator2Demo.fss` (grep, `:62-127`): one-dimensional random arrays, and `PROD` of prefixes.
- grep of `ProjectFortress/demos` for `Array2`/`array2`: only `posFeedback.fss`.
- FACTS F-97 (printed, cited by F-185): how step 7 judges and what it runs.
- the skill's `tests-running.md` ("Outside the gate"): the demo driver's pass line.
- The quoted F-105, F-283 and F-185 were otherwise enough.

---

## H4. A wall test that stays green

**What each result shows.**
1. **Both greens of `SpreadRungQ.test` show nothing about the wall.** The key is misspelt, `compile_exception_contians`, and `generalTestFailed` reads only the keys it knows, so the key checks nothing (F-98). The component's name holds `XXX`, so on the base any compile exception was green, whatever the `.test` file is called (F-104): "OK Saw expected exception" shows that something threw, not that the `sayWhat` wall threw. The value is wrong too. A wall's text is `CompilerError`'s message, "Can't compile …" or a message followed by " node = …" (`CodeGen.java:1843-1858`). The exception stream is `ex.toString()`, so it never holds the word `sayWhat`. Spelt right, the key would have turned the base red. After the fix, the plain-named file's compile succeeded, which is green. So this file is green with or without the wall. Only a static error could turn it red.
2. **The red of `SpreadRungQRun.test` comes from its key, not from my fix.** `_WImatches` collapses runs of whitespace in the output only, then calls Java's `String.matches`, which must match the whole text (F-98; `FileTests.java`, `generalTestFailed`). The output `total:  6` becomes `total: 6`. The pattern `total:  6`, with two spaces, cannot match it. The harness printed the run's output with the failure, which will show `total:  6`, so the fix is probably right. The test also names an `XXX` component for a run that should pass.
3. **The walk twin is misnamed and its helper is misplaced.** An `XXX*.fss` in `tests/` is a must-fail (F-102), and this one runs to its end, so it is red on the base and after the fix alike. Walk is not affected by a code-generator wall, so the twin is a plain test. `SpreadHelp.fss` in `tests/` would run as a test itself (`tests-writing.md`). The api and its component belong in `ProjectFortress/test_library/`, as `XXXImportImportCollision.fss`'s do (F-102).

**The files as they should be.** My change repairs the wall, so the defect is recorded as item 1 of "How a defect is recorded": a plain test, and no `XXX` stage.
- `ProjectFortress/compiler_tests/SpreadRungQ.fss`, `component SpreadRungQ`, `export Executable`. One comment line says what it checks. `run()` computes the total, then calls `assert(total, 6, "Spread total")` (the compiler's library has the two-value `assert` at `ZZ32`; for another type, `assert(total = 6, "...")`), then `println("PASS")`.
- `ProjectFortress/compiler_tests/SpreadRungQ.test`:

        tests=SpreadRungQ
        link
        run
        run_out_WIcontains=PASS

  If I keep the printed total instead of the assert, the last line is `run_out_WIcontains=total: 6`. Delete `XXXSpreadRungQ.fss` and `SpreadRungQRun.test`. They were never committed, so plain `rm` and `mv` will do.
- `ProjectFortress/tests/SpreadRungQWalk.fss`, `component SpreadRungQWalk`, which imports `SpreadHelp` and asserts the total with `assert`. It needs no `.test` file.
- `ProjectFortress/test_library/SpreadHelp.fsi` and `ProjectFortress/test_library/SpreadHelp.fss`. No `Spread*` names are there now. If the compiled program needs the helper too, I keep its code inside `SpreadRungQ.fss`. That keeps the compiled test self-contained.

**The runs, in order** (each call starts with the setup lines; long runs go in the background with a log under `tmp/`):
1. On the base's code, before I build the fix: `echo 'Expected failure: SpreadRungQ red: link of SpreadRungQ throws CompilerError "Can't compile ..." (UNEXPECTED exception)'`, then `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests SpreadRungQ.test > tmp/junit-base.txt 2>&1`. I read `FAILURES!!!` and quote the wall's line.
2. `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/SpreadRungQWalk.fss`: green on the base. Walk does not run the code generator, so this result stands after the fix and is not repeated.
3. Make the fix in the code generator, then run `ant compileAll`.
4. `echo` the expected pass, then run `junit.sh` again with the label `fix`: `OK`, with the link and run cases green. This is my last run after my last code change.
5. Run the four-thread atomic runs only if `compiler.md` asks for them for this construct. Leave the tracks to the gate. Step 7 will also try `SpreadRungQWalk.fss` on the compiled path, as an added program of `tests/` (F-97).

Report lines:
- "`Expected failure: SpreadRungQ red ...` → [the CompilerError line, 2-5 lines]; after the fix: OK."
- "Corrected in my own first draft, not defects of the tree: a misspelt key (`compile_exception_contians`) that checked nothing; `sayWhat` used as the wall's text, which the exception never holds; `_WImatches` with two spaces, which cannot match collapsed output; and an `XXX` walk twin that passes, with its helper placed in `tests/`."

Sources:
- `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java` (`generalTestFailed`, the `XXX` exception branch, the branch with no exception): how the keys and the `XXX` name decide each verdict.
- `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1843-1858`: `sayWhat`'s message text.
- `ProjectFortress/compiler_tests/XXXTupleClauseSpreadRungG.test`: a wall test's key holds the message text.
- `ls` of `ProjectFortress/test_library`, `tests`, `compiler_tests` for `Spread`: no clash of names.
- the skill's `compiler.md` (line 38), `tests-writing.md` and `tests-running.md` ("One test, or a few", "When to run a whole suite"): walls, test form, the order and the scripts.
- FACTS F-97: step 7 tries added programs of `tests/`.
- The quoted F-98, F-102 and F-104 were otherwise enough.
