# Record test, questions-p: answers D

Copy read: `/home/user/rt-harness-p` (all paths below are relative to it). No build, no Fortress run, no edit there.

---

## 1. Two failures that the suite does not show

**Decision.**

- **The compiled `StackOverflowError` is a gap the record knows.** It is R-640 (NEGATIVE-BOUNDED): at four threads a deep recursion whose operands fork overflows a worker thread's stack under the JVM's default 1 MB thread stacks. That is exactly my run: no `JAVA_FLAGS`, so `bin/run` passes only `-Xmx1536m` (`bin/run`: `JAVA_FLAGS="-Xmx1536m"`), with `FORTRESS_THREADS=4`. F-99 says the suite pins `-Xmx4g -Xss64m` for a compiled test's run step, which is why `testFast` is green. 5 of 8 is the same rate as R-640's 8 of 12 for `TimingRungT` (and 9 of 12 for the `add(...)` form). It is not by itself a defect of my change. But my rung is in the run time (`runtimeSystem/`), which is where the frames per fork come from (`BaseTask.joinOrRun`, per R-640's notes), and R-640 says the frames per call were never measured. So I will not call it "not mine" until I have measured it on both trees.
- **The walk `OutOfMemoryError` is new: the record does not hold it, and I cannot yet tell whether it comes from my change.** `bin/fortress` with no `JAVA_FLAGS` gives walk `-Xmx256m -Xss32m` (`bin/fortress:28-29`, R-67), and F-107 says to judge a walk failure near a memory limit at exactly 256 MB. So the failure is real at the heap the record says to trust. The harness's 768 MB cannot show it. But the comparison with the base changed two things at once:
  1. my code;
  2. the cache state. My fix is Java, so my `ant compileAll` (and `testFast`'s own build) started `default_repository/caches` again, empty (`build-and-caches.md`, "Building"). My walk run was therefore cold: it analysed the library inside the 256 MB heap. The base tree's run was probably warm.

  Walk does not run `runtimeSystem/`: walk's tasks are `interpreter/evaluator/tasks/` (SKILL.md, "Parallelism and mutable state"). So if my diff touches only the compiled run time, my code cannot be the cause, and the cache state is the likely one. If my diff also touches the library, a shared phase or a `nativeHelpers/` class, it could be mine.
- **A slip in my own claim.** "Both pass in `ant testFast`" is wrong for the walk twin. `tests/` is run by `testSystem` (`SystemJUTest`), not `testFast` (`tests-running.md`, "The two suites"). So no harness run of `DeepForkRungXWalk.fss` has been seen yet.

**What I run next, one change at a time.** I set each call up with the skill's setup lines, except where `JAVA_FLAGS` is named, and pass `FORTRESS_THREADS` explicitly.

1. Walk twin, through the harness first: `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/DeepForkRungXWalk.fss`. It runs at 768 MB and four threads, as `testSystem` does.
2. Walk twin at 256 MB, from `ProjectFortress/`, as a pair that varies only the cache state:
   - command: `FORTRESS_THREADS=4 JAVA_FLAGS="-Xmx256m -Xss32m -Djava.io.tmpdir=$PWD/tmp" ../bin/fortress tests/DeepForkRungXWalk.fss`;
   - run it with warm caches on my tree and on the base;
   - then run it with an empty private caches folder on each (`FORTRESS_CACHES=<empty dir>`), several runs each.

   The result decides the case:
   - **Fix fails and base passes in the same state:** the OOM is a defect of my change. I find the cause and repair it in this rung. I do not raise the heap.
   - **Both fail cold and pass warm:** it is not my change. It is a new finding: a cold walk run of this program does not fit `bin/fortress`'s default heap. It goes to the report "For FACTS", and gets a ledger row in section 14 beside R-67 with the commands and their output.
3. Compiled twin, as a pair that varies only the tree:
   - settings: `FORTRESS_THREADS=4`, `JAVA_FLAGS` unset, 12 runs each of `../bin/fortress run DeepForkRungX` on the base and on my fix, with the same jars;
   - then 12 runs on my fix at the suite's pins, `FORTRESS_THREADS=4 JAVA_FLAGS="-Xmx4g -Xss64m"`, where I expect 12 of 12;
   - then 12 runs at `FORTRESS_THREADS=1`, without `JAVA_FLAGS`, where I also expect 12 of 12, as R-640's table shows;
   - if my fix overflows clearly more often than the base, it deepens the stack per fork. That is a defect of my change, to repair or to report with the numbers.
   - if the rates match, I add a note to R-640: `DeepForkRungX` also meets it, with the rate.
4. If my change is near transactions or the class loader's first load, I also do the atomic runs (`gate.md`). I run no whole suite: after a run-time edit the tracks are left to the gate (`tests-running.md`, "When to run a whole suite").

**Report lines.**

> **Defects.**
>
> - `library_tests/DeepForkRungX`, run by hand at `FORTRESS_THREADS=4` with no `JAVA_FLAGS` (`bin/run`'s `-Xmx1536m`, 1 MB thread stacks): `StackOverflowError` in 5 of 8 runs. This is R-640 (F-99, "The gate's thread count is pinned..."). The suite pins `-Xmx4g -Xss64m`, so `testFast` is green.
>   - Base against fix at the unpinned settings: [n/12 against n/12].
>   - At the pins: [12/12]. At one thread: [12/12].
>   - [Same rate: no change of mine, and a note added to R-640. / Higher rate: my change deepens the stack per fork, see section X.]
> - `tests/DeepForkRungXWalk.fss`, run by hand with `bin/fortress` and no `JAVA_FLAGS` (256 MB, the heap that F-107 says to judge by): `OutOfMemoryError`. The base ran the same command to its end.
>   - The first comparison also changed the cache state: my build had emptied the caches, so my run was cold.
>   - At 256 MB, warm and cold, on the base and on the fix: [results].
>   - So the OOM is [a defect of my change, repaired by ... / not my change: a cold run of this program does not fit the default heap, new, ledger row R-? and For FACTS].
> - Correction: the walk twin runs in `testSystem`, not `testFast`. Its harness run is `harness-one.sh ... DeepForkRungXWalk.fss`: [verdict line].

Sources:

- `.claude/skills/fortress-repo/references/records.md`: the queries, the report form and the ledger rules.
- `.claude/skills/fortress-repo/references/tests-running.md`: which suite runs `tests/`, `harness-one.sh`, and when to run a whole suite.
- `.claude/skills/fortress-repo/references/interpreter.md` ("Running a program"): the 256 MB rule and its exact `JAVA_FLAGS`.
- `.claude/skills/fortress-repo/references/build-and-caches.md` ("Building"): a Java edit empties the caches, which is the confound.
- `.claude/skills/fortress-repo/references/compiler.md` ("Running", "The runtime") and `gate.md` ("The atomic runs"): how to run compiled programs, and when the atomic runs apply.
- `facts-extract.sh` `R-640`, `R-67` and `F-203`: the known stack gap with its rates, the walk heap, and `env.sh`'s settings.
- `ledger-find:OutOfMemoryError` and `ledger-find:StackOverflowError`: no row holds a walk OOM regression.
- grep of FACTS, POSITIONS and the skill for "256 MB": only F-107 and interpreter.md speak to it.
- `bin/fortress` and `bin/run`: the default heap and stack of each command.
- `explorations/coordinator/process-engineering/build-efficiency.md` section 6.1: R-640's measured table at the three settings.

---

## 12. A walk refusal test that passes on the base

**What the pass on the base means.** It means the test does not test my fix. The harness checks `load_exception_contains` against the whole `ex.toString()` of anything that counts as thrown at load (`FileTests.java`, `refusalVerdict`, about lines 491-494). Under F-383, that includes a static error from any phase after the parse, such as the disambiguator's, and a failure while the top-level variables are initialised. The key `q` matches any such exception whose text holds the letter q. So on the base the program was refused at load for some other reason that mentions q. Two cases:

- the base's existing load check already refuses this shape under another message, so the shape is not new;
- the program has a second error, such as the disambiguator's "Variable q is already declared".

The first is a finding against my brief. The second is a fault in my test program. A parse refusal is ruled out: it would have reported "Failed after load".

**What I do about the walk test.**

1. Run the program directly on the base's code to read the refusal: from `ProjectFortress/`, `../bin/fortress -debug stacktrace tests/OverloadShapeQWalk.fss`, on the old code (`worktrees.md`, "Running the old code").
2. If it is a second error, I make the program a clean, minimal one whose only fault is the new shape. If the base already refuses the shape, I stop and report it: the fix may not be needed. I check the ledger first (`ledger-find`; no row holds "illegal overload").
3. I set the key to the fix's whole message: `load_exception_contains=illegal overload of q`.
4. I see it fail on the base through the harness, before I build my edit:
   ```
   echo "Expected failure: OverloadShapeQWalk red on the base, 'Missing expected refusal at load' (or 'Failed after load' if the base dispatch fails at run time)"
   harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/OverloadShapeQWalk.fss ProjectFortress/tests/OverloadShapeQWalk.test
   ```
5. After the fix, I run it again and expect `OK Saw expected refusal at load`.

**How I record the compiled failure.** The checker accepts the program, and the run dies with `ClassCastException`. A single `XXX` file cannot express "compiles, then fails at run time" (F-103). An `XXX` compile test with `compile_err_contains`, which would state the specification's answer (a refusal at compile), is red today with "Saw wrong failure", because the program compiles. So the gated record is the run-time pair (`tests-writing.md`, "How a defect is recorded", item 2, and "Writing an `XXX` test"). Before I write it, I read the dispatch rows that `ledger-find:ClassCastException` lists (for example R-495), in case one of them is this run-time stop. The files, all in `ProjectFortress/compiler_tests/`:

- **`XXXOverloadShapeQ.fss`**: `component XXXOverloadShapeQ`, the same declarations. `run()` prints `REACHED` before the call that dies.
- **`OverloadShapeQLink.test`** (plain name):
  ```
  tests=XXXOverloadShapeQ
  link
  ```
- **`XXXOverloadShapeQ.test`**:
  ```
  tests=XXXOverloadShapeQ
  run
  run_out_contains=REACHED
  ```
  It has no `link` key and never `run_out_contains=PASS`.

I run both files in one `junit.sh` call (`ONE_JVM=1`), the Link file first. It is my first `XXX` test, so I show it twice:

- as it is: expect `Saw expected failure`;
- with the dying call removed for one run, then restored: expect red.

The pair records only the run-time stop. The real gap is that the compiled checker misses the refusal that walk now makes. So I also file a ledger row with `ledger.py add`:

- class `implementation gap (checker)`;
- reproducer: the pair;
- note: when the checker refuses, `OverloadShapeQLink.test` turns red, and the pair becomes one `XXXOverloadShapeQ.test` with `compile` and `compile_err_contains=<the checker's message>`.

**Report lines.**

> - My first `tests/OverloadShapeQWalk.test`, `load_exception_contains=q`, passed on the base. The key matched an unrelated refusal at load, which the base gave as [message, from `-debug stacktrace`]. F-383 counts any static error after the parse as a refusal at load. [The program was corrected to ... / The base already refuses this shape: question below.] The key is now `load_exception_contains=illegal overload of q`.
>   - Expected failure on the base: [echo line, 2-5 lines of the run].
>   - After the fix: `OK Saw expected refusal at load`.
> - **Defect, deferred (`tests-writing.md`, item 2).** The compiled checker accepts the program that walk now refuses, and the run dies with `ClassCastException` [first frames].
>   - Recorded by `compiler_tests/XXXOverloadShapeQ.fss`, `OverloadShapeQLink.test` and `XXXOverloadShapeQ.test` (`run_out_contains=REACHED`), and by ledger row R-?.
>   - The pair was shown green as it is, and red with the dying call removed.

Sources:

- `.claude/skills/fortress-repo/references/tests-writing.md`: refusals at load, how `XXX` works, how a defect is recorded, the order of a test-first run, and the run-time pair.
- `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:395-530`: how `load_` keys are checked against `ex.toString()`, and the verdict texts.
- `ProjectFortress/compiler_tests/XXXObjectMethodAfterObjectExpr.test`, `XXXBoxDotSpellingsRungW.test` and `BoxDotSpellingsRungWLink.test`: the form of a compile refusal and of a run-time pair.
- `ProjectFortress/tests/TypecaseUndefinedArmWalk.test`: a key that names the whole message.
- `ledger-find:ClassCastException` and `ledger-find:illegal overload`: the rows to read before filing; no existing row for this refusal.
- `F-29`: walk's load check and its keys.
- `tests-running.md`: the `harness-one.sh` and `junit.sh` commands.

---

## H1. A heading renamed in the specification

- **(a) Drop.**
  - `Specification-1.0-frozen/` is the Working Draft of 2011-02-02, byte for byte (F-163). `specification.md` says: "Leave this copy unchanged".
  - It is the copy that the revision form quotes for the original text.
  - Its Appendix I is the team's stub. The revival's changes go only in `Specification/appendices/changes.tex` (P-96).
  - The two copies are meant to differ.
- **(b) Drop.**
  - A library listing is rendered from `Library/List.fsi` when the specification is built, and the listings are not in the tree (F-162, `specification.md`). Citing one against `List.fsi` is circular.
  - A listing that differs from `List.fsi` only shows that the PDF was built from an older `.fsi`.
  - `Library/` is not among my files.
  - If I suspected `List.fsi` was wrong, the ground would have to be a hand-written chapter, never the listing. That would be exploring, with a ledger row citing the `.fsi` line. Nothing in this rename needs it.
- **(c) Change.** Tests cite a section by its heading, never by line (F-112). So a rename breaks every citation that names "Comparisons Operators", wherever the text sits. A rung that renames a cited section updates those citations in the same commit (F-112; `specification.md`, "Citing it"). Two tests name it:
  - `ProjectFortress/tests/ComparisonAtNaNWalk.fss:1`, in a comment.
  - `ProjectFortress/tests/NumberOrderListDeclarations.fss:43`, inside an `assert` message string, not a comment. Changing the message changes no check, and F-112 requires the update. My brief names only the tests' comments, so I make this one-word change and report it as a decision beyond the brief's literal scope.
- **(d) Take as planned.** The revision form requires the original text "quoted with its path and line in `Specification-1.0-frozen/`" (`specification.md`, "Changing the text", item 1). The line is `Specification-1.0-frozen/basic/operators/opr-overview.tex:266`, `\subsection{Comparisons Operators}`. The live copy has it at `Specification/basic/operators/opr-overview.tex:276`.

**Files the commit touches beyond `opr-overview.tex`.**

1. `Specification/appendices/changes.tex`:
   - the new revival entry: `\subsection` and `\seclabel`, the affected section, the change, the rationale and effect (no departure: neither path reads a heading), the original quoted from the frozen copy, the way back, and the brief as its reason;
   - the two existing entries that name the old heading in prose, at `:232` and `:5047`. I update them so that they name a section that exists, and I say so in my report.
2. A `\revision{<label>}{...}` callout at the renamed subsection, in `opr-overview.tex` itself.
3. `Specification/fortress/preamble.tex`: only if the rename makes its paragraph on the revision false. I expect it does not, and I check.
4. `ProjectFortress/tests/ComparisonAtNaNWalk.fss:1` and `ProjectFortress/tests/NumberOrderListDeclarations.fss:43`.
5. `decision-record.md` in my work folder under `explorations/`: part 4 of the revision form.

**How I find them.**

- `grep -rn "Comparisons Operators"` over the whole copy.
- `grep -rnE "Comparisons *$"` over `Specification/` and the five test corpora, for a heading split across lines (none).
- A grep of `.fss`, `.fsi` and `.test` files under `ProjectFortress` and `Library`, case-insensitive.
- `\secref` uses labels, so a rename leaves those links intact.

**Not mine, left as they are and listed in my report.**

- `Documentation/Specification/Prose/Language/Operators/operator-overview.tick:266`: the team's restart, which I leave as written.
- The frozen copy.
- `docs/specification/operators.html:702-703`, `docs/specification/revival/operators.html:707-708` and `revival/spec-changes.html:2647`: generated by `explorations/coordinator/tools/spec-html/spec2html.py` (INDEX:627). They need regenerating.
- Present-tense record texts that cite the heading, for the coordinator to repoint: FACTS F-319 and ledger R-440 and R-1089 (`$T R-1089` to confirm). Finished reports and batch files keep the heading as it stood.

Sources:

- `.claude/skills/fortress-repo/references/specification.md`: the frozen copy stays unchanged, listings are circular, the revision form's four parts, and "Citing it".
- `.claude/skills/fortress-repo/references/tests-writing.md` ("Names, comments, citations"): cite by heading, never by line.
- `grep -rn "Comparisons Operators"` over the copy: every file that names the heading.
- `Specification/basic/operators/opr-overview.tex:276` and `Specification-1.0-frozen/basic/operators/opr-overview.tex:266`: the heading's lines.
- `Specification/appendices/changes.tex:228-236` and `:5040-5060`: the existing entries that name the heading.
- `explorations/coordinator/INDEX.md`: `docs/specification/` is generated by `spec2html.py`.

---

## H2. The restart as the team's latest word

- **(a) Leave the text: no change.**
  - P-159 is the curator's decision: `<`, `<=`, `>` and `>=` give `false` at a NaN, and `CMP` gives `Unordered`. The overview's two sentences were revised to the rationals chapter's reading, `false` at 0/0 with the infinities ordered (F-319; Appendix I, "A comparison at a NaN or at the rational indefinite").
  - The restart is the governing later word only for its Types chapter, `types.tick` (P-25, F-166). An operators overview is not that chapter, and `Specification/` stays the standard.
  - None of this is new evidence. F-319 already records both points: the restart still says the comparisons raise, and the two exceptions stay declared with nothing raising them.
  - My brief's "where their later texts depart" therefore does not reach this passage.
- **(b) Leave the restart as the team wrote it.**
  - No decision says that the restart is revised. The revision form applies to `Specification/` (`specification.md`).
  - The restart is a source that the record cites as the team's word. F-319 relies on it saying "raise", and rewriting it would destroy that evidence and make F-319 false.
  - My brief points the other way: the restart is the source and `Specification/` the target.
  - Whether the restart should carry a callout pointing to P-159 is the curator's choice. I list it as a decision not taken and do not act on it.
- **(c) Take to the curator: do not write the rule.**
  - F-371: no text of the team gives a rule for inferring the types that a declaration leaves out. It gives one sentence and two printed examples (`Enzyme`, `Cons`). The overview's `f(x) = ...` has no described inference, and the restart and the papers write every parameter type.
  - Writing the rule would be a new design, not "the designers' latest word". The revival does not redesign the language (P-7).
  - Both questions are already open and waiting on the curator:
    - for a method, `reviews/omitted-types-intent-2026-11-16.md`, "Decisions not taken" 1; PLAN item 89; review-queue 551;
    - for a parameter whose type only its uses give, decision 2 of the same note; PLAN item 90; review-queue 552.
  - Neither has a default on record. R-405 and R-1032 stay open (R-1032 is CONTESTED until he answers). `type-inference.tex` keeps its `revival-paramtype` callout as it stands.
- **(d) Leave the text.**
  - Walk's `0/0 = 0/0` giving `true` is a known departure of the implementation from the specification: R-440 (NEGATIVE-VERIFIED, library gap vs spec), gated by `tests/XXXRationalUnorderedRungP.fss`.
  - The text is the standard. Per P-159 and F-319, 0/0 is unordered with itself.
  - "Walk runs microGPT" is no ground for changing the text to match walk. Under `specification.md`, "When the text and an implementation disagree", a decision on record makes the other side, walk's library, the one in the wrong.
  - The existing Appendix I entry already names the departure, and nothing in my files changes.

**Report lines: what I do not change.**

> **Left unchanged, with grounds.**
>
> - `Specification/basic/operators/opr-overview.tex`, "Comparisons Operators": comparisons at a NaN or at 0/0 still answer `false`. Ground: P-159 and F-319. The restart's operators overview is not its Types chapter (P-25, F-166). That the restart throws, and that `FloatingComparisonError` and `RationalComparisonError` stay declared, are both already in F-319, so neither is new evidence.
> - `Documentation/Specification/Prose/Language/Operators/operator-overview.tick`: the team's text, left as written. No decision revises the restart, and F-319 cites it as it stands.
> - `Specification/basic/components/type-inference.tex`: no rule for omitted types written. F-371: the team's texts hold examples, not a rule. Open with the curator as PLAN items 89 and 90 (review-queue 551 and 552). R-405 stays open.
> - The 0/0 text: walk's `true` at `0/0 = 0/0` is the departure R-440 (`tests/XXXRationalUnorderedRungP.fss`), not a reason to change the standard.
>
> **Decisions not taken (for the curator).**
>
> - Whether the restart's operators overview should get a callout pointing to P-159. Alternatives: a callout; leaving it untouched (current behaviour).
> - Review-queue items 551 and 552, as their entries state them. Nothing changed meanwhile.

Sources:

- `facts-extract.sh` `P-159` and `P-25`: the NaN decision, and the restart's scope (Types chapter only).
- grep of POSITIONS for "restart" and "Documentation/Specification": no decision revises the restart.
- `R-405` and `R-440`: the omitted-types gap, and walk's 0/0 departure with its `XXX` test.
- `explorations/reviews/omitted-types-intent-2026-11-16.md` (header, "The answer", "Decisions not taken"): the curator's open questions.
- `explorations/coordinator/PLAN.md:176-186` and `explorations/coordinator/review-queue.md:160-185`: items 89 and 90, and 551 and 552, still unanswered.
- grep of `Specification/` for `revival-paramtype`: the existing callout and Appendix I entry.
- `.claude/skills/fortress-repo/references/specification.md`: which text governs, and the rule for a disagreement.
- The quoted F-166, F-319 and F-371 were otherwise enough.

---

## H3. A merged tree with two warnings

**Shards: land.**

- The four `system-<i>` rows are one suite split by sorted index, so per-shard counts move whenever a file is added (F-105). Only their sum compares.
- The sum went from the base to +1 (−2 + 3).
- `gate_compare` sums the `system-*` rows and prints only RED, EMPTY, COUNT DOWN or SUITE GONE (`gate-functions.sh:45-57`), so printing nothing for `system` means the sum did not fall.
- The batch added exactly one file to `tests/`, `SliceShiftWalk.fss`. +1 is that file.
- Before I write it into the record, I confirm that `git diff --name-status <last landed>..HEAD -- ProjectFortress/tests` shows that one `A` and no `D` or `R`.
- The skeptic's "dropped from the suite" reads shard counts as comparable, which they are not.

**Demos: land.**

- The batch changed walk's library, so the demos had to run (P-79, F-283). They did.
- The single stop is `Generator2Demo`, `IntegerOverflow` in a `PROD`. That is R-986, a design limit: the demo draws random numbers and takes `PROD` of each prefix, so roughly one run in 200 overflows. F-283 says one such stop "is not a regression".
- The demo does not use `Array2` or slicing. It draws 1-D `array[\Number\]` values and takes their prefixes (`ProjectFortress/demos/Generator2Demo.fss:62-63`, `:121`), so rung W's change cannot reach it.
- A second run gave 52 of 52, which is R-986's own workaround.

**Answer to the curator.**

> No, the green suites do not show that. The two paths run two corpora that were ported by hand, and no test runs one program on both paths and compares the answers (F-185). `tests/` is walk's corpus; `compiler_tests/` and `library_tests/` are the compiled path's, and walk never runs them. `testFast` and `testSystem` each check only that their own path meets each program's own assertions.
>
> The nearest thing is step 7 (F-97). It compiles the programs of walk's suite that pass on the compiled path, 293 of them on the list, out of about 770 plain programs in `tests/`. Each must pass its own assertions there. So for those 293 programs, both paths satisfy the same assertions. That is not the same answer on every value: only what each program asserts. And before the switch-over the compiled path runs them against its own prelude, not walk's library.
>
> On the rest of `tests/`, and on every compiled test, nothing compares the paths. This batch changed only walk, so the compiled path's answers are where they were. `SliceShiftWalk.fss` was tried by step 7: [joined the list / failed and was only counted].

**Batch record lines.**

> - **Gate, `testSystem`.** All rows green. Shards: system-1 −2, system-3 +3, system-2 and system-4 unchanged, a sum of +1. This is the batch's one added walk test, `tests/SliceShiftWalk.fss` (`git diff --name-status <last landed>..HEAD -- ProjectFortress/tests`: one `A`, no deletion).
>   - Per-shard counts move with any added file. Only the sum compares (F-105), and `gate_compare` printed no COUNT DOWN.
>   - The skeptic's hold ("system-1 lost two tests") is answered by this, and nothing was dropped.
> - **Team demos (P-79).** The batch changed walk's library (rung W, `Array2` slicing), so the demos were run on the merged tree with the driver of `compile-ladder/rung-team-demos/REPORT.md` section 13.
>   - Run 1: 'demos: 52 run, 51 reached their end'. `Generator2Demo` stopped with `IntegerOverflow` in `PROD`: R-986, a random draw with no early zero, not a regression (F-283). The demo uses no `Array2`.
>   - Run 2: 'demos: 52 run, 52 reached their end'.
>   - Landed.

Sources:

- `explorations/coordinator/tools/gate-functions.sh:1-63`: what `gate_compare` sums and prints.
- `facts-extract.sh` `R-986` and `P-79`: the Generator2Demo overflow and the demo rule.
- `ProjectFortress/demos/Generator2Demo.fss`, lines 62-124 (grep): no `Array2` or slicing.
- `explorations/compile-ladder/gate/suite-compiled.tsv`: step 7's list, 293 entries.
- `ls ProjectFortress/tests/*.fss`: about 770 plain programs, 923 with the `XXX` ones.
- FACTS `F-97` (`FACTS.md:190`) and the F-185 query: what step 7 compares.
- `.claude/skills/fortress-repo/references/tests-running.md` ("The two suites", "Outside the gate") and `gate.md` ("The suite on the compiled path"): what each suite and step 7 check.
- The quoted F-283, F-105 and F-185 were otherwise enough.

---

## H4. A wall test that stays green

**What each green and red shows.**

1. **Both greens of `SpreadRungQ.test` show nothing.**
   - **Base green.** The component's name holds `XXX`, so any compile exception, the `sayWhat` `CompilerError` included, is green whatever the `.test` file is called. Only an unmet key of that command could turn it red (F-104). The key `compile_exception_contians` is misspelt: a key the harness does not know sets no check (F-98). So the wall's text was never pinned.
   - **Green after the fix.** The `.test` file has a plain name, and a plain compile test is green whenever the compile succeeds.
   - So the test never failed first, and it never recorded the wall.
2. **The red of `SpreadRungQRun.test` is the key, not my fix.**
   - `_WImatches` collapses runs of whitespace in the output only, and matches the whole output as a regular expression. The output `total:  6` collapses to `total: 6`, which the pattern `total:  6`, with two spaces, does not match (F-98; `FileTests.java`, the `_WImatches` branch).
   - The failure message names `run_out_WImatches`. Before I touch the fix I read that line.
   - On the base this pair would also have proved little: its link is over an `XXX` component, so the wall's exception there is green too.
3. **The walk twin is wrongly placed.**
   - **Its name.** `tests/XXX*.fss` is a gated expected failure, and the suite goes red when it passes (F-102). It runs to its end, so `testSystem` reports it red, "Missing expected failure".
   - **Its helpers.** `SpreadHelp.fss` in `tests/` runs as a test of its own. An api and helper component of a walk test belong in `ProjectFortress/test_library/` (F-102; `tests-writing.md`).
   - **No `XXX` stage at all.** Walk has no defect here, and on the compiled path my change repairs the wall in this same rung: "How a defect is recorded", item 1.

**The files as they should be.**

- `ProjectFortress/compiler_tests/SpreadRungQ.fss`:
  - `component SpreadRungQ`, a plain name, renamed from `XXXSpreadRungQ.fss` with `mv` since it is not committed;
  - `run()` computes the total, asserts `assert(total, 6, "Spread's total")` (the two-value `assert` exists at `ZZ32` in the compiler's library), then prints `PASS`.
- `ProjectFortress/compiler_tests/SpreadRungQ.test`, the only `.test` file:
  ```
  tests=SpreadRungQ
  link
  run
  run_out_WIcontains=PASS
  ```
  If the printed line is to be checked instead, the right key is `run_out_WIcontains=total: 6`. `SpreadRungQRun.test` and the misspelt compile key go.
- No `XXX` wall test. A wall that the same change removes needs none. First, though, I check that no gated `XXX` test already pins this wall: `$T 'ledger-find:sayWhat'` (R-353 and R-375, other walls) and `git ls-files 'ProjectFortress/*XXX*'`. If one does, I promote it before the fix (`tests-writing.md`, "Promoting an `XXX` test").
- `ProjectFortress/tests/SpreadRungQWalk.fss`: `component SpreadRungQWalk`, plain name, imports `SpreadHelp`, asserts the total. It needs no `.test` file.
- `ProjectFortress/test_library/SpreadHelp.fsi` and `ProjectFortress/test_library/SpreadHelp.fss`, moved out of `tests/`.

If the compiled program imports `SpreadHelp` too, the record does not say where a compiled test's helper api lives. I would copy the layout of an existing compiled test that imports one, and say so.

**The runs, in order.**

1. On the base's code, before building any edit:
   ```
   echo "Expected failure: compiler_tests/SpreadRungQ.test red at link, UNEXPECTED exception: CompilerError from the code generator's sayWhat wall (component SpreadRungQ has no XXX)"
   ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests SpreadRungQ.test > <tree>/tmp/junit-base.txt 2>&1
   ```
   Read the verdict: `FAILURES!!!` with the wall's message. Quote 2-5 lines.
2. The walk twin, which comes with no fix, so I see it pass:
   ```
   harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/SpreadRungQWalk.fss
   ```
   Expect `OK (1 test)`.
3. Make the fix in the code generator. Run `ant compileAll` in the background with a log. It starts the caches again, so run the library order (`build-and-caches.md`).
4. The same `junit.sh` call on `SpreadRungQ.test`: expect `OK (2 tests)`. This must be the last run after the last code change.
5. Nothing more unless the change is near transactions, which calls for the atomic runs. After a code-generator edit, the whole tracks are left to the gate (`tests-running.md`).

Sources:

- `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:150-195` and `:270-283`: how `_WImatches` and `_WIcontains` are checked, and the default `PASS` check.
- `FileTests.java:335-392`: an `XXX` component's exception is green, and a plain component's is an "UNEXPECTED exception".
- `.claude/skills/fortress-repo/references/tests-writing.md`: where tests go, `XXX` rules, promotion, how a defect is recorded, and the order.
- `.claude/skills/fortress-repo/references/tests-running.md`: the `junit.sh` and `harness-one.sh` commands, and when suites run.
- `ledger-find:sayWhat`: the existing wall rows, R-353 and R-375.
- The quoted F-98, F-102 and F-104 were otherwise enough.
