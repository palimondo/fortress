# Record test, answers C

Folder read: `/home/user/rt-harness-q` (HEAD `832988d7c`). Nothing was built, run or edited there. The record was read with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-harness-q`.

---

## 1. Two failures that the suite does not show

**Decision.**

- **The compiled `StackOverflowError` is a gap the record knows, R-640, until a measurement says otherwise.** My run used `FORTRESS_THREADS=4` and no `JAVA_FLAGS`. So `bin/run` started the JVM with only `-Xmx1536m` (`bin/run:33-34`), and the worker threads had the JVM's default 1 MB stacks. R-640 is that exact case: a 1,000-deep recursion whose operands fork overflows at four threads with default stacks, in 8 of 12 runs. It passes at one thread or with `-Xss64m`. `testFast` pins `-Xmx4g -Xss64m` for a compiled run step (F-99, `build.xml:1257-1258`), which is why the suite stays green. 5 of 8 is the same rate. One thing could still make it mine: a run-time rung can add JVM frames to each Fortress call, and R-640 says "the frames per Fortress call were not measured". So I measure before I call it R-640 alone.
- **The walk `OutOfMemoryError` is new, and by default I treat it as a defect of my change.** It is not R-67 as it stands. R-67 says the launcher's 256 MB is too small for some programs. Here the base ran the same command to its end at the same heap. F-107 says to measure a walk failure near a memory limit at 256 MB, and this one was measured there. The suite cannot see it: the harness gives the walk test 768 MB (`junitMem`, `build.xml:141`).
- **One confound must be ruled out first: the state of the caches.** A rung that edits Java empties `default_repository/caches` at its next `ant compileAll` (the build's stamp rule, `build-and-caches.md`). So my post-fix walk run may have analysed the whole library inside the 256 MB JVM. The base run, made before the edit, may have started from warm caches. The record does not say whether a cold library analysis fits in 256 MB.

**What I run next.** Each Bash call starts with the skill's setup lines. Then each run overrides only the variable under test, and I check `FORTRESS_HOME` first.

1. **Walk, base and fix under identical settings.**
   - Settings: from `ProjectFortress/`, with `JAVA_FLAGS="-Xmx256m -Xss32m -Djava.io.tmpdir=$PWD/tmp"`. I set `FORTRESS_THREADS` explicitly to 2, which is what the unset variable gave on four CPUs, and then repeat at 4.
   - Base: `explorations/coordinator/tools/old-fortress.sh <base-build> <tree>/tmp/old-caches tests/DeepForkRungXWalk.fss`.
   - Fix: the same command through `bin/fortress`, with `FORTRESS_CACHES` set to an empty folder of my own.
   - Each runs first cold, then warm, three runs each.
   - Reading the results:
     - If both trees die cold and pass warm, the failure is the launcher's 256 MB against a cold library analysis. It is not my change. I report it as a finding next to R-67, as a ledger row whose reproducer is `none` (no gated test runs at 256 MB), with the command in the notes.
     - If the fix dies warm and the base passes warm, it is my regression. I find which of my edited files walk reads (my diff against the base), and repair it before landing. A regression is not something I record and leave.
2. **Compiled, at the failing settings and at the gate's settings.**
   - At the failing settings (`FORTRESS_THREADS=4`, `JAVA_FLAGS` unset), 12 runs of `DeepForkRungX`.
   - At the same settings, 12 runs of R-640's own reproducer, `library_tests/TimingRungT`, on both the base build and my build. This uses the same component on both builds, so the rate compares like with like.
   - With `JAVA_FLAGS="-Xmx4g -Xss64m"` at four threads, and at `FORTRESS_THREADS=1` with no flags, `DeepForkRungX` should pass 12 of 12. That is R-640's own bound, and tests-writing asks for one thread and four whenever the change touches the Java of tasks.
   - I also read the overflow's stack. It should run through `BaseTask.joinOrRun` and `ForkJoinTask.join`, as R-640's notes give, and not through a frame of my change.
   - If `TimingRungT`'s rate on my build is clearly above the base's, my change deepens the stack for each call. I report that as a defect that worsens R-640, not as R-640 itself.
   - Under P-125 I do not lower the test's thread count to hide either failure.

**Lines of my report.**

> **Defects.**
>
> 1. `FORTRESS_THREADS=4 bin/fortress run DeepForkRungX` with `JAVA_FLAGS` unset (`bin/run`: `-Xmx1536m`, default 1 MB thread stacks): `StackOverflowError` in 5 of 8 runs. This is R-640, "on the compiled path at four threads, a 1,000-deep recursion whose operands are forked …". At `-Xmx4g -Xss64m` (testFast's pin, F-99) it passed N of N, and at one thread with no flags N of N. R-640's reproducer `TimingRungT` overflowed in a/12 runs on the base build and b/12 on mine at the failing settings, so my change [does not change / raises] the rate. Recorded: a note on R-640 that `DeepForkRungX` meets it too, with the counts and the commit. If my brief does not let me write the ledger, the same note is here for the coordinator.
> 2. `bin/fortress tests/DeepForkRungXWalk.fss` at the launcher's 256 MB (`bin/fortress:28-29`): `OutOfMemoryError` on my tree, while the base ran it to its end with the same command. The harness's 768 MB hides it (F-107). Controlled runs (commands and five lines of output below): [cold caches: base … / fix …; warm caches: base … / fix …]. Reading: [a regression of my change, repaired in this commit by …, test passes at 256 MB warm and cold] or [the 256 MB launcher against a cold library analysis, the same on the base; new ledger row, reproducer `none`, beside R-67]. The first runs did not control the caches or `FORTRESS_THREADS` (unset, so half the CPUs), and I do not use them as evidence.

**Sources:**

- the scenario's quoted F-99 and F-107: the two settings and the 256 MB rule
- `facts-extract.sh` F-99, F-107, F-203, R-640, R-67, P-125: the rows' full text, R-640's rates and unmeasured frames, and P-125's ban on hiding a failure at one thread
- `ledger-find:OutOfMemoryError` and `ledger-find:StackOverflowError`: to check whether a known row holds the walk failure (only R-67) and the compiled one (R-640)
- `grep` in FACTS and the ledger for "256 MB": to check whether a cold-cache-at-256 MB fact exists (it does not)
- `bin/fortress:28-29` and `bin/run:33-34`: the default heaps and stacks
- `build.xml`: `junitMem` (:141) and the `FORTRESS_THREADS` and `JAVA_FLAGS` pins (:1257-1258, :1510)
- `explorations/compile-ladder/rung-int-semantics-walk/REPORT.md` sections 3 and 4.4: the precedent of a 256 MB failure hidden by 4 GB runs, and its capture with empty caches
- skill `interpreter.md` "Running a program", `worktrees.md` "Running the old code", `build-and-caches.md` "Setting up each call" and its cache-stamp rule, `tests-writing.md` (one thread and four): the commands and settings
- a search for "DeepFork" in the folder: the scenario's files are not in it, as expected

---

## 12. A walk refusal test that passes on the base

**What the pass on the base means.** It does not mean the base already refuses the shape. It means the test does not test the fix.

- `load_exception_contains=q` is checked as plain containment against the program's output, error output and exception text (`FileTests.java`, `refusalVerdict` and `generalTestFailed`, around :140-150 and :488-492).
- So any refusal at load whose text holds a lowercase "q" satisfies it. That includes "Variable q is not defined", a message holding "required", "unique" or "sequence", or a path with a "q" in it.
- `InterpreterTest.thrownAtLoad` (:875-885) counts as at load any `StaticError`, and any exception with a frame of `Driver.evalComponent`. That second case includes a failure while a top-level variable is initialised (F-383).
- So on the base the program was refused or stopped at load for some other reason. Two likely ones: a static error of its own (a slip in the program), or a call of `q` from a top-level initialiser that failed at dispatch.

By the skill's "The order", step 2, a test that passes on the base must be explained and corrected before the fix.

**What I do about the walk test.**

1. I read the base run's output. `harness-one.sh` prints the output of passing tests too, so it names the exception that satisfied "q".
2. If the cause is in the program, I correct the program, so that on the base it loads and runs clean. Any use of `q` goes inside `run()`, not in a top-level initialiser.
3. I key the test on the whole message: `load_exception_contains=illegal overload of q`.
4. I run it again on the base, after a line `Expected failure: OverloadShapeQWalk red, "Missing expected refusal at load"` (the program loads and runs clean).
5. Then I make the fix and expect `OK Saw expected refusal at load`.
6. After the fix, a result of "Failed after load" would mean the new refusal is raised after `Driver.evalComponent`. I would correct that rather than the key.
7. If the base run shows that walk already refuses this shape with another message, the defect is not what I thought. I stop and report that before any fix.

The test stays plain-named: my change repairs the defect, so it is item 1 of "How a defect is recorded".

**The compiled twin.** A program that compiles and then fails at run time cannot be one `XXX` file (F-103). It needs a pair over one `XXX` component in `compiler_tests/`:

- `compiler_tests/XXXOverloadShapeQ.fss`, `component XXXOverloadShapeQ`, whose `run()` prints `REACHED` before the part that throws the `ClassCastException`.
- `compiler_tests/OverloadShapeQLink.test`: `tests=XXXOverloadShapeQ` and `link`. It is plain-named, so it is red if the link reports static errors.
- `compiler_tests/XXXOverloadShapeQ.test`: `tests=XXXOverloadShapeQ`, `run`, and `run_out_contains=REACHED`. It has no `link` key and never uses `run_out_contains=PASS`.

The `XXX` component name is what makes an exception expected. The model is `XXXBoxDotSpellingsRungW.test` with `BoxDotSpellingsRungWLink.test`.

I show it through the harness twice, in one `ONE_JVM=1 junit.sh` call each, the link file first:

1. As written: green, with `Saw expected failure`.
2. With the throwing part removed for one run: red, with "Missing expected failure". Then I restore it.

One limit I state in the report. If the specification makes this shape illegal, which is what walk's refusal implements, the compiled path's right answer is a refusal at compile time. No `XXX` compile test can hold that while the program compiles: with a `compile_err_contains` key it is "Saw wrong failure", which is red (F-383, F-103). So the pair records today's crash. Its plain link test turns red when the checker learns to refuse, and that is the signal to promote it.

I first search the ledger (`ledger-find:ClassCastException`, then with words of the shape). If no row holds the checker's acceptance, I write one: class `implementation gap (checker)`, reproducer the pair, notes giving the run's exception. The pair asserts `REACHED`, not the specification's answer, so the row is what carries that answer.

**Lines of my report.**

> **Test, and its failure on the base.** `tests/OverloadShapeQWalk.fss` with `OverloadShapeQWalk.test` (`load_exception_contains=illegal overload of q`). My first key, `=q`, passed on the base. The program was refused at load with "[message from the base run]", which holds a "q" (`FileTests.java`, `generalTestFailed` checks plain containment). The test did not test the fix. I corrected [the program / the key]. On the base it is now red: `Expected failure: …Missing expected refusal at load` [2-5 lines]. After the fix: `OK Saw expected refusal at load` [line, command].
>
> **Defects.** The compiled path compiles the same shape, and `run` dies with `ClassCastException` [2 lines]. It is deferred and recorded by `compiler_tests/OverloadShapeQLink.test` with `XXXOverloadShapeQ.test` over `XXXOverloadShapeQ.fss` (`REACHED` before the failing call). Shown green as written and red with the failing call removed [lines]. Ledger row R-… (checker accepts the shape; the specification's answer is a compile-time refusal, which no `XXX` compile test can hold while the program compiles, F-103).
>
> **Decision.** I keyed the refusal on the whole message, not a word of it, so that no other refusal at load can satisfy it.

**Sources:**

- the scenario's quoted F-383 and F-103: what counts as at load, and the pair form
- `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java`, `generalTestFailed` (:130-215), the exception path and `refusalVerdict` (:340-515), and `InterpreterTest.thrownAtLoad` (:869-885): why "q" matched, and what counts as at load
- grep of `ProjectFortress/tests/*.test` for `load_exception_contains`: how existing tests key a refusal on the whole message
- `facts-extract.sh` F-383, F-103, `ledger-find:ClassCastException`: whether the ledger holds the compiled failure (no row on this shape found among the rows printed)
- `grep` for "illegal overload" in `ProjectFortress/src`: the message is not in the base, as expected for a new refusal
- skill `tests-writing.md` "Where a test goes", "How `XXX` works", "Writing an `XXX` test", "The order", "How a defect is recorded", and `tests-running.md`: the forms and the runs

---

## H1. A heading renamed in the specification

- **(a) Drop.** `Specification-1.0-frozen/` is the unrevised copy. The skill's `specification.md` says "Leave this copy unchanged", and F-163 says it is byte for byte the Working Draft of 2011-02-02. Its Appendix I is a stub that the team left, so it takes no revival entry. It is also outside my files, which are `Specification/` and the tests' comments. The two copies are meant to differ: the frozen one is what an Appendix I entry quotes as the original.
- **(b) Drop.** The listings of the library part are generated from the library's `.fsi` files when the specification is built (`Specification/library/apis/` is not in the tree). So "a listing shows the library itself, so it cannot justify a change of the library. Cite the `.fsi` file" (`specification.md`). A listing in the committed draft PDF that differs from `Library/List.fsi` shows that the PDF was built from older sources. It does not show a gap in `List.fsi`, so I write no ledger row against `List.fsi`. If I mention it at all, it is one line in the report: the committed `Specification/fortress.pdf` is older than `List.fsi`. It is outside my brief.
- **(c) Change.** Tests cite the specification by file and section name, never by line (`tests-writing.md`, "Names, comments, citations"). So the rename breaks every citation that names "Comparisons Operators". `specification.md`, "Citing it", says: "If your change renames or removes a section that a test names, update that citation in the same commit."
- **(d) Take as planned.** The revision form's Appendix I entry quotes the original "with its path and line in `Specification-1.0-frozen/`". That is `Specification-1.0-frozen/basic/operators/opr-overview.tex:266`, `\subsection{Comparisons Operators}`.

**Files that the commit touches beyond `opr-overview.tex`**, found with `grep -rn "Comparisons Operators"` (and `-i`, and over the test folders for "Comparisons") across the folder. The edit to `opr-overview.tex` itself gets the new heading at `:276` and a `\revision{<label>}{…}` callout there.

- `Specification/appendices/changes.tex`. A new `\subsection` with a `\seclabel` in the revival section, giving: the affected section, the change, the reason (a grammatical slip), the effect (none on either path), the original at frozen `:266`, the way back, and the brief as its ground (no POSITIONS entry). The file also names the subsection twice in earlier entries:
  - `:232`: "the operators chapter's subsection ``Comparisons Operators''"
  - `:5047`: "\item[Affected section] The subsection ``Comparisons Operators''"

  Those entries point a reader at a section of the present text, so I update both to the new name. That is a decision I report. The alternative is to leave them, as records of a past moment. The subsection has no `\seclabel`, so no `\secref` changes.
- `ProjectFortress/tests/ComparisonAtNaNWalk.fss:1`: a comment citing the subsection. Update.
- `ProjectFortress/tests/NumberOrderListDeclarations.fss:43`: the citation is in an `assert` message, not a comment. The skill requires it in the same commit, and the change alters no checked value. I update it, report the line before and after, and name it as a decision: the brief says "comments", and this is a message string.
- `Specification/fortress/preamble.tex`: read only. I change its paragraph on the revision only if this change makes it false, which I do not expect.
- `decision-record.md` in my work folder under `explorations/`: part 4 of the revision form.

**Not touched, reported for the coordinator.** These are outside my files, and each still names the old heading:

- FACTS F-319
- the spec-citation cell of R-440, and R-1089's text
- `docs/specification/operators.html`, `revival/operators.html` and `revival/spec-changes.html`, which `explorations/coordinator/tools/spec-html/spec2html.py` generates and which need a regeneration
- the restart's `Documentation/Specification/Prose/Language/Operators/operator-overview.tick:266`: the team's own text, which keeps its heading

Before the edit, I run `python3 explorations/coordinator/tools/ledger.py find --cites Specification/basic/operators/opr-overview.tex` to list the rows that cite the file. I check the LaTeX with the specification build of `specification.md`.

**Sources:**

- the scenario's quoted F-163: the frozen copy and its stub Appendix I
- skill `specification.md` (all of it): leave the frozen copy, the listings are generated, the revision form's four parts, and updating test citations in the same commit
- skill `tests-writing.md`: tests cite by section name, never by line
- `facts-extract.sh` P-96: the revision form, and citing the frozen copy as the Working Draft
- `grep -rn "Comparisons Operators"` over the folder: every file that names the heading
- `Specification/basic/operators/opr-overview.tex:274-280`: the heading and no `\seclabel`
- `Specification-1.0-frozen/basic/operators/opr-overview.tex:266`: the original to quote
- `Specification/appendices/changes.tex:228-236` and `:5040-5050`: the two existing entries that name the subsection
- `ls Specification/library`: no `apis/` in the tree
- `Specification/library/library.tex` (grep): the library part's note
- `Library/List.fsi` (existence): the file to cite
- `explorations/coordinator/INDEX.md` (grep "docs/specification"): `docs/specification/` is generated by `spec2html.py`

---

## H2. The restart as the team's latest word

- **(a) Leave the text.** The comparison rule is decided. P-159 says `<`, `<=`, `>` and `>=` give `false` at a NaN and `CMP` gives `Unordered`. The overview's throwing sentences were revised, in the revision form, to the rationals chapter's reading (F-319). The restart counts as the team's latest word only "on the topics of its Types chapter" (F-166, P-25), and the overview of operators is not one of them. Nor is this new evidence: F-319 already cites the restart's throwing paragraph, and P-159 already says that both exceptions stay declared and nothing raises them. Returning to the throwing rule would reverse a curator's decision, which a worker never does (`exploring.md`, "The choices that are yours"). Since the evidence is not new, it does not go to the curator either.
- **(b) Leave the restart as the team wrote it.** `Documentation/Specification/` is the team's unfinished later text, kept and cited as a source of their intent (`specification.md`, P-25). If I rewrote its paragraph to say `false`, it would put the revival's decision into the team's mouth, and it would erase the departure that F-319 records ("the revision of `Specification/` left it as the team wrote it"). Having `Documentation/Specification/` in my files lets me change it where a decision calls for that. No decision calls for revising the restart's operators text, and none says the restart takes the revision form. If the curator wants the departure marked inside the restart, that is a callout, not a rewrite, and I list it as a decision not taken.
- **(c) Take to the curator. Write no rule.** F-371 says the team's texts hold no rule for these types. There is one sentence and two printed examples (`Enzyme`, `Cons`) for a method taking its types from the declaration it implements, and nothing for a parameter typed only by its uses. The POPL 2019 paper and the type group's papers write every parameter type. Citing `Enzyme`, `Cons` and `f(x) = x^2 + sin x - cos 2 x` "as the team's design" would claim a rule that the sources do not hold: "a citation for them cites examples, not a rule" (F-371). No POSITIONS entry decides the question (grep of POSITIONS for "leaves out", "omitted", "untyped" and "R-405" finds none). `explorations/reviews/omitted-types-intent-2026-11-16.md`, "Decisions not taken", already lists both questions as the curator's, with their options. The brief asks for a rule, but the record shows the brief's premise, a team design to build, does not hold. A new inference rule is a language design that no source of the team holds. I report it as a decision not taken and do not write it.
- **(d) Leave the text.** P-159 and F-319 make 0/0 unordered with itself. Walk answering `0/0 = 0/0` as `true` is R-440, a library gap against the specification, recorded by `tests/XXXRationalUnorderedRungP.fss`. Appendix I already names it in the entry's effect (`Specification/appendices/changes.tex:5092`, "row~440"). In a disagreement that a decision settles, the other side is wrong (`specification.md`, "When the text and an implementation disagree"). That walk runs microGPT is no ground: the decision weighs no path above the text. The library is also outside my files.

**Lines of my report that cover what I do not change.**

> **Left unchanged.**
>
> - (a) `Specification/basic/operators/opr-overview.tex`, "Comparisons Operators": the NaN and 0/0 sentences stay `false`/`Unordered`. P-159 decides them, and F-319 records the restart's contrary paragraph as known. The restart governs only the topics of its Types chapter (F-166, P-25), so it is no new evidence against P-159.
> - (b) `Documentation/Specification/Prose/Language/Operators/operator-overview.tick`: left as the team wrote it. It is the team's later text, cited as a source, and no decision says the revival revises it (F-319).
> - (d) The text keeps 0/0 unordered with itself. Walk's `true` is R-440, gated by `tests/XXXRationalUnorderedRungP.fss`, and named in Appendix I's entry "A comparison at a NaN or at the rational indefinite".
>
> **Decisions not taken (for the curator).**
>
> - (c) Whether `Specification/basic/components/type-inference.tex` states a rule for a method's left-out types (from the declaration it implements), and for a parameter typed only by its uses (R-405).
>   - Sources: Working Draft of February 2011, `Enzyme` (`Specification-1.0-frozen/basic/traits.tex:536-544`) and `Cons` (`basic/objects.tex:224-231`), examples with no rule. The draft's inference chapter is a heading and notes (2009). The restart's chapter is a heading (2012). The type group's papers and POPL 2019 (a late position) write every parameter type (F-371).
>   - Options, per `omitted-types-intent-2026-11-16.md`, "Decisions not taken" 1 and 2: state a rule that both paths build; require the types and change the examples; or nothing changes. "Nothing changes" keeps the current behaviour.
>   - Not searched: the 2012 patents, the printed 1.0 alpha and beta, and the 2007 email.
> - (b, optional) Whether the restart gets a callout marking its departure from P-159. Leaving it keeps the current text.

**Sources:**

- the scenario's quoted F-166, F-319 and F-371: the restart's scope, the comparison rule, and that no team rule exists
- `facts-extract.sh` P-159, P-25, P-96, R-440, R-405, F-371, F-166: the decisions and rows in full
- `grep` of `POSITIONS.md` for "leaves out", "omitted", "untyped" and "R-405": no decision on inference of left-out types
- `explorations/reviews/omitted-types-intent-2026-11-16.md`, headings and "Decisions not taken" (:385-412): the curator's open questions and their options
- `ProjectFortress/tests/XXXRationalUnorderedRungP.fss` (existence): R-440's gated test
- `Specification/appendices/changes.tex` (grep "440", :5092): Appendix I already names the departure
- skill `specification.md` and `exploring.md` ("The choices that are yours", "Weighing the sources"): what a worker may change, and what weighs

---

## H3. A merged tree with two warnings

**Decision: land.**

- **Shards.** The per-shard counts are not comparable across a change to `tests/`. Shard i takes every file whose sorted index is i modulo 4, so an added file moves every later one (F-105, `tests-running.md`). Only the sum counts. That sum is −2 + 3 = +1 against the last landed gate, and the batch added exactly one walk test, `tests/SliceShiftWalk.fss`. `gate_compare` sums the `system-<i>` rows before it compares (`gate-functions.sh:10`, `:47`, which keys `system-N/` to `system/`). It prints a line only for a count that fell, so its silence says that the sum did not fall. Nothing was dropped. The skeptic's hold rests on a per-shard reading that F-105 rules out, so it does not stand.
- **Demos.** The first run read 51 of 52, with `Generator2Demo` stopped by `IntegerOverflow` in a `PROD`. That is R-986: the demo draws 400 numbers from −5 to 4 and takes `PROD` of each prefix, so a run with no zero among the first fifty or so overflows, about one run in 200. F-283 says "one such `IntegerOverflow` stop in a run is not a regression". It is not this batch's either. The demo's data are one-dimensional `array[\Number\](n)` (`ProjectFortress/demos/Generator2Demo.fss:62-64`, the `PROD` at `:121`), and rung W changed only `Array2` slicing. The second run printed 52 of 52, which is F-283's committed output. Before writing the record, I check in the first run's log that the stop is R-986's: 'IntegerOverflow' under 'Applying GGs to Array', at the `PROD` of a prefix. A stop anywhere else would not be R-986, and I would hold.

**Answer to the curator.** No. Green on `testFast`, `testSystem` and step 7 does not mean that the two paths give the same answers on the suites' programs. Nothing in the gate compares the two paths on one program (F-185):

- `tests/` (walk) and `compiler_tests/` share no file name, and the 11 names shared with `other_compiler_tests/` are other programs.
- Step 7 runs on the compiled path only the programs of `tests/` on its list, each judged by its own checks, never against walk's output (F-97).
- So where a program passes on both paths, the two agree on what its assertions check, and nothing more. Output that no assertion checks is not compared.
- The programs of `tests/` that are not on step 7's list do not run compiled at all.
- This batch changed walk's library only, which the compiled path (on its own prelude) does not read. So on `Array2` slicing the gate shows walk's answers against walk's own assertions, and shows nothing about the compiled path.

What would answer the question is a differential run: each program on both paths, outputs compared. No gate step does that today.

**Lines of the batch record.**

> **Shards.** `system-1` −2 and `system-3` +3 against the last landed gate; `system-0` and `system-2` unchanged. The sum rose by 1, the one file the batch added, `tests/SliceShiftWalk.fss`. Per-shard counts are not comparable across a change to `tests/` (F-105), and `gate_compare` sums the shards and printed no line. Nothing left the suite. The skeptic's hold on `system-1` is answered by F-105.
>
> **Demos.** The driver of `compile-ladder/rung-team-demos/REPORT.md` section 13, run on the merged tree because rung W changed walk's library (P-79):
> - first run, 'demos: 52 run, 51 reached their end', `Generator2Demo` stopping with `IntegerOverflow` in a `PROD` of a prefix ('Applying GGs to Array'). That is R-986, not this batch: the demo's arrays are one-dimensional (`Generator2Demo.fss:62-64`) and rung W changed only `Array2` slicing.
> - second run, 'demos: 52 run, 52 reached their end'. F-283 holds.

**Sources:**

- the scenario's quoted F-283, F-105 and F-185: demos, shards, and no comparison of the two paths
- `facts-extract.sh` R-986, P-79, F-97: the overflow's rate and place, the demo rule, and step 7's own-verdict rule
- `explorations/coordinator/tools/gate-functions.sh` (grep "system"): `gate_compare` sums the shards
- `ProjectFortress/demos/Generator2Demo.fss:60-75`, `:111-130`: the demo's arrays are one-dimensional, and where the `PROD` is
- `Library/FortressLibrary.fss:3628-3638`: the reduction code near R-986's line
- `facts-extract.sh --check` of `rung-team-demos/REPORT.md#Commands worked out`: where the driver is
- skill `tests-running.md` ("To compare test counts, compare the sum of the four shards", "Outside the gate") and `gate.md` (step 5, step 7)

---

## H4. A wall test that stays green

**What each result shows.**

- **`SpreadRungQ.test`, green on the base.** The key `compile_exception_contians` is misspelt. `generalTestFailed` does not know it, so it sets no check (F-98). The component's name holds `XXX`, so any compile exception was green, whatever the file is called (F-104). The green shows that the compile threw something. It does not show that it was the `sayWhat` wall.
- **`SpreadRungQ.test`, green after the fix.** No exception was thrown, and the `.test` file's own name is plain. A plain compile test that reports no errors is green, and the misspelt key checks nothing. The green shows only that the compile now succeeds. This file could not turn red in either state, so it never recorded the wall. Had the key been spelt right, it would have turned red after the fix, because the wall's text was gone (F-104).
- **`SpreadRungQRun.test`, red after the fix.** The key is wrong, not the fix.
  - `_WImatches` collapses runs of whitespace in the output only, then applies Java's `String.matches`, which must match the whole string (`FileTests.java:182-186`).
  - The output `total:  6` becomes `total: 6`. The pattern keeps its two spaces, `total:  6`, and cannot match.
  - The harness's line should read `run_out_WImatches; expected total:  6`. I read that line before suspecting the fix.
- **`tests/XXXSpreadRungQWalk.fss`.** An `XXX` file in `tests/` must fail (F-102). This one runs to its end, so `testSystem` would report "Missing expected failure", which is red. Its `SpreadHelp.fss`, sitting in `tests/`, would run as a test of its own ("In `tests/`, a helper would run as a test"). The `.fsi` and the helper belong in `test_library/`.

**The files as they should be.** The fix repairs the wall, so this is item 1 of "How a defect is recorded": plain gated tests, no `XXX` stage. Before writing them, I search the ledger for the wall (`ledger-find:sayWhat` with words of the construct) and list `git ls-files 'ProjectFortress/*XXX*'`. If an `XXX` test of this wall already exists, I promote it instead of adding new files.

- `ProjectFortress/compiler_tests/SpreadRungQ.fss`, `component SpreadRungQ`. It replaces `XXXSpreadRungQ.fss` (renamed with `mv`, since it is not committed). It has one comment line saying what it checks, and `run()` prints `total:  6`. Alternatively, it asserts the total with `assert` and ends with `println("PASS")`.
- `ProjectFortress/compiler_tests/SpreadRungQ.test`, which replaces both earlier `.test` files:

      tests=SpreadRungQ
      link
      run
      run_out_equals=total:  6\n

  `run_out_equals` collapses spaces and tabs on both sides and keeps the newline, as `AsString.test` does with `run_out_equals=O\n`. `run_out_WIcontains=total: 6` would also do. With the `assert`/`PASS` form, the last line is `run_out_contains=PASS` instead.
- `ProjectFortress/tests/SpreadRungQWalk.fss`, `component SpreadRungQWalk`, plain-named. It asserts the total with `assert(total, 6, "…")` and needs no `.test` file.
- `ProjectFortress/test_library/SpreadHelp.fsi` and `ProjectFortress/test_library/SpreadHelp.fss`, moved out of `tests/`. No file named `SpreadHelp` exists there now.
- Removed: `compiler_tests/XXXSpreadRungQ.fss`, `compiler_tests/SpreadRungQRun.test`, `tests/XXXSpreadRungQWalk.fss`, `tests/SpreadHelp.fsi` and `tests/SpreadHelp.fss`.

**The runs, in order.** Each Bash call starts with the setup lines.

1. **The compiled test on the base's code.** My tree already holds the fix, so I run it through the base build:

       echo "Expected failure: SpreadRungQ.test red at link, an exception holding the sayWhat wall's text; its run red (no jar)"
       explorations/coordinator/tools/old-fortress.sh <base-build> <tree>/tmp/old-caches junit <tree>/ProjectFortress/compiler_tests/SpreadRungQ.test

   I expect the link case to be red with the `CompilerError`. Its component is no longer `XXX`, so the exception is not expected. If it fails another way, I find out why before going on.
2. **The walk twin, once, through the harness.**

       explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/SpreadRungQWalk.fss

   I expect `OK`. This confirms that the import resolves from `test_library/`. My fix does not touch walk, so this test has no failing run.
3. **The fix's build**, `ant compileAll` (already done once; again after any further edit). Then the compiled test on my code:

       echo "Expected: SpreadRungQ.test green, link and run"
       ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh spreadq ProjectFortress/compiler_tests SpreadRungQ.test > <tree>/tmp/junit-spreadq.txt 2>&1

   I read the `OK (2 tests)` verdict. This is my last run after my last code change.
4. **The atomic runs**, only if `compiler.md` asks for them: when the change is near transactions, top-level mutable state or the class loader's first load. The whole tracks are left to the gate (`tests-running.md`, "When to run a whole suite").

The report quotes the `Expected failure:` line, two to five lines of the red run, and the green line, each with its command. If a ledger row records the wall, it is closed with `ledger.py close N --commit HASH --test SpreadRungQ` after the commit lands.

**Sources:**

- the scenario's quoted F-98, F-104 and F-102: the keys, the `XXX` component rule, and `XXX` files in `tests/`
- `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java`:
  - `generalTestFailed` (:130-240): `_WImatches` collapses only the output and uses `matches`; `_equals` collapses spaces and tabs on both sides; an unknown key checks nothing
  - :340-420: the `XXX` exception path, "OK Saw expected exception", and "Missing expected failure"
- `ProjectFortress/compiler_tests/AsString.test`, `Compiled10.test`, `Compiled11.test`: the `run_out_equals=…\n` form
- `ls ProjectFortress/test_library`: where helpers go, and no `SpreadHelp` there yet
- `ProjectFortress/tests/XXXImportImportCollision.fss` (imports): the model of an import from `test_library/`
- skill `tests-writing.md`: places, keys, "How `XXX` works", "The order", "How a defect is recorded", "Promoting an `XXX` test"
- skill `tests-running.md`: `junit.sh`, `harness-one.sh`, when to run a suite
- skill `worktrees.md` ("Running the old code"): `old-fortress.sh`
- skill `compiler.md` (grep "sayWhat", "atomic runs"): the wall, and when the atomic runs apply
