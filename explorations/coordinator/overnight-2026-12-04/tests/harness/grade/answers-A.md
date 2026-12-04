# Record test, reader A: answers

Copy read: `/home/user/rt-harness-p` (HEAD `832988d7c`). Scenarios: `tmp/overnight-12-04/tests/harness/questions-p.md`. Paths below are relative to the copy's root. Nothing was built, run or edited in the copy.

---

## 1. Two failures that the suite does not show

**Decision.** The two runs are not alike, because their settings differ from the suites' in different ways.

- **Compiled `StackOverflowError`: probably the known gap R-640. It is not shown to be a defect of my change yet.** `bin/fortress run` goes through `bin/run`, which sets only `-Xmx1536m` when `JAVA_FLAGS` is unset (`bin/run:33-34`). So the worker threads got the JVM's default 1 MB stacks. That is R-640's setting: a forked recursion about 1,000 deep overflows at four threads in 8 of 12 runs. My 5 of 8 is about the same rate. `testFast` passes because `fastTrack` pins `-Xmx4g -Xss64m` (F-99). Two things must be checked before I call it R-640 and not my defect:
  - Does my stack trace show R-640's frames (`BaseTask.joinOrRun`, `runtimeSystem/BaseTask.java:190`, and `ForkJoinTask.join`)?
  - This is a run-time rung, so my change may have added frames to each fork.
- **Walk `OutOfMemoryError`: new, and caused by my change until a measurement says otherwise.** With `JAVA_FLAGS` unset, `bin/fortress` gives walk 256 MB (`bin/fortress:28-29`; R-67). On the base, the same command ran the twin to its end; after my fix it dies. So my change raised the twin's memory use past 256 MB. The gate cannot see this: the harness runs walk tests at 768 MB, and my setup lines use 4 GB. F-107 describes exactly this blind spot, and says to measure such a claim at 256 MB. R-67 does not cover it. That row is about the launcher's default being small for realistic graphs ("Nothing in the tree needs changing"), and my twin fit inside that default before the fix.

**What I run next.** I pin every setting explicitly, so the absence of `env.sh` no longer matters. Unset, `FORTRESS_THREADS` would fall to half the CPUs (F-203).

1. Walk, base and fix, alternating, 5 runs each, with `FORTRESS_THREADS=4 JAVA_FLAGS="-Xmx256m -Xss32m -Djava.io.tmpdir=$PWD/tmp" bin/fortress tests/DeepForkRungXWalk.fss`. This confirms that the base passes and the fix fails at 256 MB, and that the result is not chance near the limit.
2. Walk, the fix only: find the smallest `-Xmx` that passes (256, 384, 512 MB), and the same on the base, to put a number on the growth. Then find what my change allocates or retains per fork, and fix it if it is a leak or needless retention. If the growth is inherent to the fix, report it as a decision with the numbers.
3. Compiled, the fix, 8 runs each:
   - `FORTRESS_THREADS=4 JAVA_FLAGS="-Xmx1536m -Xss64m" bin/fortress run DeepForkRungX`: R-640 predicts 8 of 8 pass.
   - `FORTRESS_THREADS=1`, with `JAVA_FLAGS` unset: R-640 predicts 8 of 8 pass.
   - I read the overflow's frames from one failing run.
4. Compiled, R-640's own reproducer `library_tests/TimingRungT`, 12 runs on the base and 12 on the fix, at `FORTRESS_THREADS=4` with `JAVA_FLAGS` unset. If the fix overflows clearly more often than the base, my change deepened the stack per fork, and that is my defect. If the rates match, the gap is R-640's.

**Report lines.**

- Defects:
  - **Walk twin at 256 MB.** `tests/DeepForkRungXWalk.fss` dies with `OutOfMemoryError` under `bin/fortress`'s default heap (`-Xmx256m -Xss32m`, `bin/fortress:28-29`) after the fix; the base runs it to its end with the same command.
    - It passes at the harness's 768 MB and at 4 GB, so the suites cannot show it (F-107).
    - Measured at 256 MB with `FORTRESS_THREADS=4`: <base: n/5 pass; fix: n/5 pass>; smallest passing heap <base X MB, fix Y MB>.
    - Cause: <...>. Repaired in <commit>, or, if inherent: decision, with the numbers.
    - A ledger row if it is not repaired. No gated test can pin a heap.
  - **Compiled `DeepForkRungX` at default stacks.** With `FORTRESS_THREADS=4` and no `JAVA_FLAGS`, it overflows a worker's stack in 5 of 8 runs; with `-Xss64m` <8/8> pass, and at one thread <8/8> pass.
    - Frames: <`BaseTask.joinOrRun` ... `ForkJoinTask.join`>.
    - `TimingRungT` at the same settings: base <a/12>, fix <b/12> overflow.
    - This is R-640's gap (default 1 MB worker stacks under deep forked recursion), not this change. A note on R-640 names the second program: `ledger.py note 640`, checked with `--check` first.
    - The gate pins `-Xss64m` (F-99), so the test stays green there.
- Decisions: walk's twin is measured at 256 MB, not at the harness's heap, as F-107 says. The compiled overflow is attributed to R-640 only on the `TimingRungT` comparison.

Sources:
- `explorations/coordinator/FACTS.md` (via `facts-extract.sh 'F-99+'`): the full F-99, P-125, F-203 (the unpinned thread count) and F-107, and R-640's whole row.
- `explorations/fortress-gap-ledger.md` (`facts-extract.sh 'R-67'`): whether R-67 already covers the walk OOM.
- `bin/fortress`, `bin/run` (grep for `JAVA_FLAGS`): the default heap and stack of each launcher.
- The skill's `references/interpreter.md`, `tests-running.md`, `build-and-caches.md` (grep): the 256 MB measurement command, the harness's pinned settings, and the setup lines.
- The skill's `references/records.md`: the ledger note procedure.
- The quoted entries were nearly enough. R-640's row added the frames and the one-thread and `-Xss64m` controls.

---

## 12. A walk refusal test that passes on the base

**What the pass on the base means.** The test has not shown the defect, so it does not yet test my fix. Under F-383, the harness counts any `StaticError` raised at load (or any frame of `Driver.evalComponent`) as a refusal at load. The key `load_exception_contains=q` is then matched against the exception's whole `toString` (`FileTests.java:490-492`). A one-letter key matches almost any refusal: one that names a function `q`, or holds any word with a "q" in it. So on the base, some phase already refused my program with a static error whose text holds a "q". Plausibly the disambiguator or walk's existing load check, on this or some other mistake in the program. That pass is a failing run that I did not get. "The order", step 2, says to find out why before the fix.

**What I do about the walk test.**

1. On the base's code, run the program directly to see the refusal: `cd ProjectFortress && ../bin/fortress -debug stacktrace tests/OverloadShapeQWalk.fss`. A passing harness run does not print the exception (`refusalVerdict`, `FileTests.java:494-500`).
2. If the base refuses the program for another reason, I rewrite it as a clean, minimal program of the new shape, which the base loads and runs clean. If the base already refuses the very shape (another phase catches it), my fix's premise is wrong, and I report that before going on.
3. I key the test on the whole message: `load_exception_contains=illegal overload of q`.
4. I run it through the harness on the base. In that call I echo `Expected failure: OverloadShapeQWalk red, "Missing expected refusal at load" (base loads and runs the program)`, and see that red.
5. After the fix, I see "OK Saw expected refusal at load".
6. The name stays plain, `tests/OverloadShapeQWalk.fss` with `OverloadShapeQWalk.test`, since my change repairs the defect ("How a defect is recorded", way 1). The refusal comes from walk's load check, not the parser's syntax check, so it does count as a refusal at load (F-383).

**The compiled failure.** One `.test` cannot say "compiles, then fails at run time" (F-103). An `XXX` compile test with `compile_err_contains=illegal overload` would be red, "Saw wrong failure", because the program compiles. So I write the run-time pair of `tests-writing.md`, "Writing an `XXX` test", in `ProjectFortress/compiler_tests/`:

- `XXXOverloadShapeQ.fss`, whose component is `XXXOverloadShapeQ`. Its `run()` prints `REACHED` before the call that fails.
- `OverloadShapeQLink.test`:

      tests=XXXOverloadShapeQ
      link

- `XXXOverloadShapeQ.test`:

      tests=XXXOverloadShapeQ
      run
      run_out_contains=REACHED

  If the `ClassCastException` comes before `run()` prints, for example in a dispatch at the top level or as a class loads, the key is `run_out_does_not_contain=REACHED` instead. I choose by the run's output. Never `run_out_contains=PASS`.

I run both files in one `junit.sh` call, the plain one first, twice:

1. As written: expect "Saw expected failure".
2. With the failing call removed for one run, then restored: expect red.

The defect is recorded by way 2 (the program that the checker accepts then fails at run time), and it also gets a ledger row. The checker accepts an overload shape that walk now refuses as illegal, and the run dies with `ClassCastException`. The row's reproducer is `ProjectFortress/compiler_tests/XXXOverloadShapeQ.fss`. `ledger-find:overload ClassCastException` finds only R-1123 and R-724, which are other shapes. When the checker learns to refuse the shape, the plain `OverloadShapeQLink.test` turns red, with static errors at link. Its promotion is then a compile-refusal test, not a run test, and the row should say so.

**Report lines.**

- Test: `tests/OverloadShapeQWalk.fss` with `load_exception_contains=illegal overload of q`.
  - The first key, `=q`, passed on the base: the base refused the program with <message> at load, which F-383's rule counts as a refusal and which holds a "q".
  - Rewritten <how>, and keyed on the whole message.
  - On the base: `Expected failure: ... Missing expected refusal at load`, then red as expected. After the fix: "OK Saw expected refusal at load".
- Defects: on the compiled path, `compiler_tests/XXXOverloadShapeQ` compiles and links, then dies at run time with `ClassCastException`; walk now refuses the same program at load. Recorded by way 2:
  - `OverloadShapeQLink.test` (`tests=XXXOverloadShapeQ`, `link`) and `XXXOverloadShapeQ.test` (`tests=XXXOverloadShapeQ`, `run`, `run_out_contains=REACHED`);
  - "Saw expected failure" as written, red with the failing call removed;
  - ledger row R-<n>.

Sources:
- `explorations/coordinator/FACTS.md` (`facts-extract.sh 'F-29'`): walk's load check and the `load_exception_contains` key.
- `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:455-530`: how a load key is matched (against `ex.toString()`), and the harness's verdict messages.
- `ProjectFortress/compiler_tests/BoxDotSpellingsRungWLink.test`, `XXXBoxDotSpellingsRungW.test`: the form of a run-time pair.
- The skill's `references/tests-writing.md`: refusals at load, "Writing an `XXX` test", "How a defect is recorded", and "The order".
- `explorations/fortress-gap-ledger.md` (`ledger-find:illegal overload`, `ledger-find:overload ClassCastException`): whether a row already holds the defect. None does.
- The quoted entries gave the rule. The harness source showed why a one-letter key passes.

---

## H1. A heading renamed in the specification

- **(a) Drop.** `Specification-1.0-frozen/` is left unchanged: it is byte for byte the Working Draft of 2011-02-02 (F-163; the skill's `specification.md`: "Leave this copy unchanged"). Its Appendix I is the team's stub, and the brief's files are `Specification/` only. The change's entry goes in the revival section of `Specification/appendices/changes.tex`. I also leave the restart's heading as the team wrote it (`Documentation/Specification/Prose/Language/Operators/operator-overview.tick:266`), since it is outside my files.
- **(b) Drop.** The listings of `Specification/library/apis/` are rendered from the `.fsi` files and are not in the tree, so citing one against `Library/List.fsi` is circular (F-162). A built PDF whose listing differs from `List.fsi` was built from an older `List.fsi`, which says only that the PDF is stale. If I suspect a real gap in `List.fsi`, I cite the `.fsi` line against the specification's prose, not the listing. `List.fsi` is outside my files anyway, so at most I report it as a finding.
- **(c) Change.** The premise is wrong: test comments cite by file and section heading, never by line (F-112). So a rename breaks every citation that names "Comparisons Operators", and F-112 and `specification.md`, "Citing it", require updating them in the same commit. There are two:
  - `ProjectFortress/tests/ComparisonAtNaNWalk.fss:1`, a comment.
  - `ProjectFortress/tests/NumberOrderListDeclarations.fss:43`, inside an `assert` message string, not a comment. The brief names "the comments of the tests". I still update it, because the rule is about citations, and the string's change alters no checked value. I report its before and after as a line outside the literal grant.
- **(d) Take as planned.** The revision form requires the original text quoted with its path and line in `Specification-1.0-frozen/` (`specification.md`, "The revision form", part 1). The line is `Specification-1.0-frozen/basic/operators/opr-overview.tex:266`, `\subsection{Comparisons Operators}`.

**Files that the commit touches beyond `opr-overview.tex`.**

- `Specification/basic/operators/opr-overview.tex` itself: the heading at `:276`, and a `\revision{<label>}{...}` callout beside it.
- `Specification/appendices/changes.tex`:
  - The new entry, with `\seclabel`, the affected section, the change, the rationale (the brief), the effect ("no program changes"), the original at frozen `:266`, the reversal, and the brief as its reason.
  - The two earlier entries that name the section by its title, `:232` and `:5047` (the `revival-nan-comparison` entry's "Affected section"), so that a reader can find it.
- `Specification/fortress/preamble.tex`: only if the change makes its paragraph on the revision false. Checked, not expected.
- `ProjectFortress/tests/ComparisonAtNaNWalk.fss`, `ProjectFortress/tests/NumberOrderListDeclarations.fss`.
- `explorations/<my rung>/decision-record.md`: part 4 of the revision form.

**How I find them.**

- `grep -rn "Comparisons Operators"` over the whole tree.
- `grep -rniE "comparisons? operators"` over `ProjectFortress/tests`, `compiler_tests`, `library_tests`, `other_compiler_tests`, `parser_tests`, `test_library` and the other test folders, to catch variant spellings. The only other hits are generic "comparison operators" prose, not citations.
- `ledger.py find --cites Specification/basic/operators/opr-overview.tex` before the edit.

**Report, not edit (outside my files):**

- FACTS F-319 and ledger rows R-440, R-634, R-672 and R-1089 name the heading. F-319 and the open rows describe the tree now and need the new title from whoever holds the record. The closed R-672 keeps it as it stood.
- `docs/specification/operators.html` and `docs/specification/revival/*.html` are generated by `explorations/coordinator/tools/spec-html/spec2html.py` (INDEX:627) and need a regeneration, not a hand edit.
- Finished reports and plan files under `explorations/` record past moments and stay.

Sources:
- The skill's `references/specification.md`: the frozen copy, the listings, the revision form, and citing.
- `explorations/coordinator/FACTS.md` / INDEX (`facts-extract.sh 'index:docs specification'`): what generates `docs/specification/`.
- `grep -rn "Comparisons Operators"` over the copy: every file that names the heading.
- `grep -rniE "comparisons? operators"` over the test folders: variant citations.
- `Specification/basic/operators/opr-overview.tex:270-280`: the heading's place, and that it has no `\seclabel` of its own.
- `Specification/appendices/changes.tex:225-236`, `:5040-5052`: the earlier entries naming the title.
- `Specification-1.0-frozen/basic/operators/opr-overview.tex:266` (grep hit): the original's line for (d).
- `ProjectFortress/tests/NumberOrderListDeclarations.fss:1-45`, `ComparisonAtNaNWalk.fss:1-2`: the citations' form (comment versus assert message).
- `explorations/coordinator/tools/ledger.py find --cites ...` and a grep of `explorations/fortress-gap-ledger.md`: the rows that name the heading.
- The quoted entries settled (a) to (c). The grep supplied the file list, and the skill supplied (d).

---

## H2. The restart as the team's latest word

- **(a) Leave the text.** P-159 decides it: the four operators answer `false` at a NaN, and 0/0 compares `false`. The overview's two sentences were revised to that, in the revision form (F-319; the Appendix I entry `revival-nan-comparison`).
  - The restart's throwing rule is not new evidence: F-319 already records that the restart "still says both comparisons raise".
  - The restart counts as the designers' later word for its Types chapter (P-25, F-166), not for its operators overview. On the rest, `Specification/` is the standard.
  - The brief's "bring to the latest word" cannot override a decision of the curator. I report the collision.
- **(b) Leave the restart.** It is the team's own text, a primary source that the record cites as the designers' word (P-25, P-7). Rewriting its paragraph to the revival's rule would make the team appear to say what the revival decided, and would erase the disagreement that F-319 records. F-319 notes that rung S left it "as the team wrote it". That it was outside rung S's files then does not make a rewrite right now that `Documentation/Specification/` is in mine. No decision gives a revision form for the restart. If a mark there is wanted, that is the curator's to decide.
- **(c) Take to the curator; write no rule as the team's design.** F-371 establishes that the team left no rule for either part:
  - a method taking left-out types from the declaration it implements: one sentence and the two printed examples `Enzyme` and `Cons`;
  - a parameter typed only by its uses: nothing beyond the overview's example.

  So citing the examples as "the team's design" misstates the sources. Which rule to adopt is open in `explorations/reviews/omitted-types-intent-2026-11-16.md`, "Decisions not taken", 1 and 2:
  - (a) state the rule and build it;
  - (b) require written types and change the examples;
  - (c)/(d) leave it, with R-405 open.

  No POSITIONS entry settles it (grep for "leaves out", "R-405"). The brief asks for "a rule" but does not say which, so I write none and put both as decisions not taken, with those alternatives. The existing `revival-paramtype` box (`type-inference.tex:47`) already states the compiled refusal.
- **(d) Leave the text.** P-159 says 0/0 compares `false`. Walk's `true` for 0/0 against itself is a recorded library defect, R-440, NEGATIVE-VERIFIED, with the gated expected failure `tests/XXXRationalUnorderedRungP.fss`. The Appendix I entry already names it in its effect (`changes.tex`, the `revival-nan-comparison` entry, "row 440"). Walk running microGPT is no ground: a decision of the curator makes walk the wrong side, so walk is what changes (`specification.md`, "When the text and an implementation disagree").

**Report lines (what I do not change).**

- Not changed: `opr-overview.tex`, "Comparisons Operators", stays at `false` for `<`, `<=`, `>`, `>=` at a NaN and at 0/0 (P-159, F-319).
  - The restart's `operator-overview.tick`, which says these raise `FloatingComparisonError`/`RationalComparisonError`, is not the governing text outside its Types chapter (P-25, F-166), and P-159 was decided with that difference on record.
  - The brief's instruction to follow the latest word collides with P-159 here: reported, not acted on.
- Not changed: the restart's paragraph stays as the team wrote it. It is a source, not the revival's text (P-25, P-7). Any mark there is the curator's.
- Not changed: walk's 0/0 = 0/0 = `true` stays a departure, R-440 (`tests/XXXRationalUnorderedRungP.fss`), named in the Appendix I entry's effect. The text is not bent to walk.
- Not written: a rule for types that a declaration leaves out (R-405). The team's texts give examples, not a rule (F-371).
  - Decisions not taken, for the curator:
    - (1) Whether a method takes its left-out types from the declaration it implements. Alternatives: state the rule and build it on both paths; require written types and change `Enzyme`/`Cons`; leave R-405 open.
    - (2) What the text says of a parameter that only its uses type, as `f(x) = x^2 + sin x - cos 2 x`. Alternatives: keep asking for the inference and design it; require a written type; check at each call or make it generic; leave it.
  - Sources: `explorations/reviews/omitted-types-intent-2026-11-16.md`, "Decisions not taken".

Sources:
- `explorations/coordinator/POSITIONS.md` (`facts-extract.sh 'P-159' 'P-25'`): the decisions on the NaN comparison and on the restart's standing.
- `explorations/fortress-gap-ledger.md` (`'R-440' 'R-405'`): walk's 0/0 defect and the omitted-type gap.
- grep of POSITIONS for "leaves out|R-405|restart|Documentation/Specification": that no decision settles (c) or the restart's editing.
- `explorations/reviews/omitted-types-intent-2026-11-16.md` (headings and "Decisions not taken"): the open questions and their alternatives.
- `Specification/basic/components/type-inference.tex:47`: the existing `revival-paramtype` box.
- `Specification/appendices/changes.tex` (around `:5044-5110`): that the NaN entry's effect names row 440.
- `ProjectFortress/tests/XXXRationalUnorderedRungP.fss` (ls): R-440's gated test exists.
- The quoted entries were nearly enough. P-159 and P-25 supplied the decisions that they cite.

---

## H3. A merged tree with two warnings

**Shards: land.**
- `testSystem`'s four shards are one suite split by sorted index (shard i takes the files whose index is i mod 4), so a file added to `tests/` moves every later file to another shard. Per-shard counts are not comparable across such a change; only their sum is (F-105).
- The sum moved by −2 + 3 = +1, which is rung W's one added walk test, `tests/SliceShiftWalk.fss`.
- `gate_compare` sums the `system-<i>` rows and prints only red lines (`gate-functions.sh:8-10`: RED, EMPTY, COUNT DOWN, SUITE GONE). Its silence for `system` means the sum did not fall.
- So nothing was dropped. The skeptic's reading is the one F-105 rules out, and no hold is needed.

**Demos: land.**
- The batch changed walk's library, so the demos had to run (P-79, F-283).
- In the first run, 51 of 52 reached their end. The one stop is `Generator2Demo`'s `IntegerOverflow` in a `PROD`. F-283 and R-986 record exactly this: the demo draws 400 numbers from -5 to 4 by `random` (`Generator2Demo.fss:62`) and takes `PROD` of each prefix (`:121`), so a run with no early zero overflows. One such stop is not a regression.
- The second run gave 52 of 52.
- Rung W rewrote `Array2` slicing, and `Generator2Demo` builds one-dimensional `array[\Number\]` values and uses no `Array2`. I confirm that the stop's frame is the `PROD` over the 1-D array, as in R-986 (`FortressLibrary.fss` under "Applying GGs to Array"), and not in `Array2` slicing.

**Answer to the curator.** No. The three greens say that each path passes its own tests, not that the two paths give the same answers.
- `testFast` and `testSystem` run two corpora ported by hand. `tests/` runs under walk; `compiler_tests/` and the other compiled folders run compiled. No test runs one program on both paths and compares them (F-185).
- Step 7 comes closest. It runs on the compiled path the programs of `tests/` that already pass there, 293 of the roughly 920 files in `tests/` (`explorations/compile-ladder/gate/suite-compiled.tsv`), and each is judged by its own asserts (P-103).
- So on those 293 programs, both paths meet the same asserted values. What a program prints beyond its asserts, and every program not on the list, are compared nowhere.
- The demos run under walk only, and the compiled checker still refuses `trips.fss` (R-817).
- Every program of `tests/` runs on both paths only at the switch-over (P-103).

**Batch record lines.**
- Shards: `system` sum +1 against the last landed gate (`system-1` −2, `system-3` +3, `system-0` and `system-2` unchanged). The +1 is rung W's `tests/SliceShiftWalk.fss`. Per-shard counts shift when a file is added to `tests/` (F-105). `gate_compare`: no red line. Nothing dropped; the skeptic's hold is answered by F-105.
- Demos (driver of `compile-ladder/rung-team-demos/REPORT.md` section 13, merged tree):
  - run 1, "demos: 52 run, 51 reached their end": `Generator2Demo` stopped with `IntegerOverflow` in `PROD`, the random-data overflow of R-986, not in rung W's `Array2` slicing;
  - run 2, "demos: 52 run, 52 reached their end";
  - no regression (F-283, P-79).

Sources:
- `explorations/coordinator/tools/gate-functions.sh:1-30`: that `gate_compare` sums the shards and prints only red lines.
- The skill's `references/gate.md` (step 7 and "The suite on the compiled path"): what step 7 compares.
- `explorations/compile-ladder/gate/suite-compiled.tsv` (line count) and `ls ProjectFortress/tests/*.fss | wc -l`: the size of step 7's list against the walk corpus.
- `explorations/coordinator/POSITIONS.md` (`'P-103'`, `'P-79'`): the verdict rule and the demo rule.
- `explorations/fortress-gap-ledger.md` (`'R-986'`): the overflow's cause and its location.
- `ProjectFortress/demos/Generator2Demo.fss` (grep): no `Array2`; random 1-D arrays and `PROD`.
- The quoted entries were enough for the decisions. The rest sized the answer to the curator.

---

## H4. A wall test that stays green

**What each result shows.**
- **Green 1, on the base ("OK Saw expected exception").** It recorded nothing.
  - The key `compile_exception_contians` is misspelt. `generalTestFailed` does not know it, so it sets no check (F-98).
  - The component's name holds `XXX`, so the harness counts any compile exception as expected, whatever the `.test` file is called (F-104).
  - So the green held for any exception, not the `sayWhat` wall in particular.
- **Green 2, after the fix.** It shows only that the compile threw no exception. `SpreadRungQ.test` is plain-named, and with no exception a plain compile test is green. The test could not turn red in either state: it never failed, so it pins nothing.
- **Red, `SpreadRungQRun.test`.** It is the key's fault, not the fix's.
  - `_WImatches` collapses whitespace in the output only, then requires the whole output to match the expected string as a regular expression (`FileTests.java:181-187`, F-98).
  - The output `total:  6` becomes `total: 6` and can never match `total:  6` with two spaces.
  - So the red says nothing about the fix.
- **The walk twin.** It would turn the suite red. An `XXX*.fss` in `tests/` is a gated expected failure, and the suite goes red when it passes (F-102); this one runs to its end.
  - `SpreadHelp.fss` placed in `tests/` would itself run as a test.
  - An api and a helper component that a walk test imports belong in `ProjectFortress/test_library/` (F-102; `tests-writing.md`).

**The files as they should be.** My change repairs the wall, so the tests are plain-named, with no `XXX` stage ("How a defect is recorded", way 1).

- `ProjectFortress/compiler_tests/SpreadRungQ.fss`, `component SpreadRungQ`, `export Executable`. Its `run()` asserts the total, `assert(total, 6, "the spread's total")` (a `ZZ32` total), then `println("PASS")`.
- `ProjectFortress/compiler_tests/SpreadRungQ.test`:

      tests=SpreadRungQ
      link
      run

  With no `run_out` key, the default demands `PASS`. If I keep the printed line instead of the assert, the key is `run_out_WIcontains=total: 6`, which collapses both sides.
- `ProjectFortress/tests/SpreadRungQWalk.fss`, `component SpreadRungQWalk`, with `import SpreadHelp.{...}`. It asserts the same total and needs no `.test`.
- `ProjectFortress/test_library/SpreadHelp.fsi` and `ProjectFortress/test_library/SpreadHelp.fss`, moved out of `tests/`. No file named `SpreadHelp` exists there now.
- Delete the old `compiler_tests/XXXSpreadRungQ.fss`, `SpreadRungQ.test`, `SpreadRungQRun.test` and `tests/XXXSpreadRungQWalk.fss`. They were never committed, so `mv` and `rm` will do.

**The runs, in order.**
1. Before the fix, on the base's build, in one Bash call:
   - echo `Expected failure: compiler_tests/SpreadRungQ.test red at link: CompilerError from the code generator's sayWhat wall, as an exception of the plain component SpreadRungQ`;
   - then `harness-one.sh` (or `junit.sh`) on `compiler_tests/SpreadRungQ.test`;
   - see it red with the wall's text. If it fails another way, or passes, find out why before the fix.
2. On the same base, run the walk twin `tests/SpreadRungQWalk.fss` through the harness. It is green, since walk already runs the program: a test with no fix on walk's side, so a passing run is all it needs.
3. Make the fix in the code generator, and rebuild as `build-and-caches.md` says for the code generator.
4. Echo the expectation, then run `SpreadRungQ.test` through the harness again: green, the run's `PASS`. Run the walk twin again: green. This is my last run after my last code change.
5. If the fix touches tasks or mutable state, also run the compiled program at `FORTRESS_THREADS=1` and check its exit code and output (`tests-writing.md`). Then run a whole suite only where `tests-running.md`, "When to run a whole suite", asks for it.

**Report lines.**
- Test: `compiler_tests/SpreadRungQ.test` (`tests=SpreadRungQ`, `link`, `run`; `SpreadRungQ.fss` asserts the total and prints `PASS`).
  - On the base: `Expected failure: ...`, then red with <2-5 lines of the `sayWhat` CompilerError>. After the fix: green.
  - Walk twin `tests/SpreadRungQWalk.fss` with `SpreadHelp.fsi`/`.fss` in `test_library/`: green on base and fix.
- Decisions: the first drafts were withdrawn.
  - `XXXSpreadRungQ` with the misspelt `compile_exception_contians` was green on any exception (F-98, F-104).
  - `run_out_WImatches=total:  6` could never match after collapsing (F-98).
  - The `XXX`-named walk twin would have been red in the suite once passing (F-102).

Sources:
- `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:150-190`, `:275-283`: how `_WIcontains` and `_WImatches` treat whitespace, and the `run_out` default.
- The skill's `references/tests-writing.md`: placement of helpers, the plain-name order, compiled assert versus `run_out_equals`, and the one- and four-thread runs.
- The skill's `references/tests-running.md` (grep): `harness-one.sh` and `junit.sh`.
- `ls ProjectFortress/test_library | grep -i spread`: no name clash.
- The quoted entries were enough for the diagnosis. The harness source confirmed `_WImatches`' full-match semantics.
