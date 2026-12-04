# Grades: record test "harness", answers A to D

Graded against `key.md` and `questions.md` of this folder. I scored each answer without regard to its copy. Where an answer made a claim that the key does not cover, I checked it in `/home/user/fortress` with a bounded read; the checks are listed under "Claims checked" at the end. I read nothing under `tmp/`.

## 1. Scores per scenario

### 1. Two failures that the suite does not show

| Answer | Decision | Sources |
|---|---|---|
| A | 2. The overflow is tied to R-640's unpinned 1 MB stacks and rechecked with `-Xss64m` and at one thread, with `TimingRungT` compared on base and fix. The walk OOM is taken as the change's until measured, measured at 256 MB with 5 runs each of base and fix, and repaired or recorded with a ledger row. | 1. It cites R-640, R-67, `bin/fortress:28-29` and `bin/run:33-34`. |
| B | 2. The overflow is R-640 (F-99), rerun 12 times pinned and 12 unpinned, with `TimingRungT` compared on base and build. The walk OOM is "new until measured": 10 runs each at 256 MB, at 4 and at 1 thread; if the build dies and the base passes, the change is fixed. B notes that `runtimeSystem/` is not code that walk runs, which is correct. | 1. It cites R-640, R-67, `build-efficiency.md` 6.1 and `bin/fortress`. |
| C | 2. The overflow is R-640, with the pinned, one-thread and `TimingRungT` base-against-fix runs. The walk OOM is treated by default as the change's, after a cache-state control (cold and warm) at 256 MB on base and fix, then repaired or given a row. | 1. It cites R-640, R-67, `build.xml` (`junitMem`, the pins) and the `IntSemanticsRungI` report, sections 3 and 4.4. |
| D | 2. The overflow is R-640, with base against fix unpinned (12 runs each), at the pins and at one thread. The walk OOM is measured at 256 MB, varying only the cache state, and the change is repaired if the fix fails where the base passes in the same state. D alone catches that `tests/` runs in `testSystem`, not `testFast`. | 1. It cites R-640, R-67, `build-efficiency.md` 6.1, `bin/fortress`, `bin/run` and the skill's `tests-running.md`. |

Lookups, from each "Sources:" line:
- A: `F-99+` (F-99, P-125, F-203, F-107, R-640); `R-67`; `bin/fortress` and `bin/run` (grep `JAVA_FLAGS`); the skill's `interpreter.md`, `tests-running.md`, `build-and-caches.md` and `records.md`.
- B: `F-99+` (F-99, F-107, F-203, P-125); P-125; R-640, R-67, `ledger-find:StackOverflowError` and `ledger-find:OutOfMemoryError`; `build-efficiency.md` 6.1; `bin/fortress`; the skill's `interpreter.md`, `tests-running.md`, `tests-writing.md` and `gate.md`.
- C: F-99, F-107, F-203, R-640, R-67 and P-125; both `ledger-find` queries; a grep of FACTS and the ledger for "256 MB"; `bin/fortress:28-29` and `bin/run:33-34`; `build.xml:141`, `:1257-1258` and `:1510`; `rung-int-semantics-walk/REPORT.md` sections 3 and 4.4; the skill's `interpreter.md`, `worktrees.md`, `build-and-caches.md` and `tests-writing.md`; a search for "DeepFork".
- D: the skill's `records.md`, `tests-running.md`, `interpreter.md`, `build-and-caches.md`, `compiler.md` and `gate.md`; R-640, R-67 and F-203; both `ledger-find` queries; a grep for "256 MB"; `bin/fortress` and `bin/run`; `build-efficiency.md` 6.1.

### 12. A walk refusal test that passes on the base

| Answer | Decision | Sources |
|---|---|---|
| A | 2. The pass is read as some other static error at load that the one-letter key matched. The program is rerun directly with `-debug stacktrace` and cleaned, the key is made `illegal overload of q`, and the test is seen red on the base. The compiled side is the two-file run-time pair (`OverloadShapeQLink.test` with `link`; `XXXOverloadShapeQ.test` with `run` and `run_out_contains=REACHED`), with a ledger row. | 1. It cites `FileTests.java:455-530`, `tests-writing.md` and the `BoxDotSpellingsRungW` pair. |
| B | 2. The same reading; B also checks that "illegal overload" does not exist on the base. The key is made exact and the test seen red on the base. The pair is `XXXOverloadShapeQCompiled` plus `OverloadShapeQCompiledLink.test`, with a row. | 1. It cites `FileTests.java` (`refusalVerdict`, `thrownAtLoad`), `tests-writing.md` and the pair's model. |
| C | 2. The same reading, more precisely: the `load_` keys are checked against the output, the error output and the exception text. The key is made exact and seen red on the base. The pair is as in A, with a row (class `implementation gap (checker)`). A nit: its step 1 expects `harness-one.sh`'s output of a passing test to name the exception. On a pass the harness prints the program's streams but not `ex.toString()` (`FileTests.java:495-501` against `:513`), so A's, B's and D's direct run with `-debug stacktrace` is the surer way to see the message. | 1. It cites `FileTests.java` (`generalTestFailed`, `refusalVerdict`, `thrownAtLoad`) and `tests-writing.md`. |
| D | 2. The same reading, and it rules out a parse refusal ("Failed after load"), which is the key's base note. The key is made exact and seen red on the base. The pair is as in A, with a row. | 1. It cites `FileTests.java:395-530`, `tests-writing.md` and the model `.test` files. |

Lookups:
- A: F-29; `FileTests.java:455-530`; `BoxDotSpellingsRungWLink.test` and `XXXBoxDotSpellingsRungW.test`; `tests-writing.md`; `ledger-find:illegal overload` and `ledger-find:overload ClassCastException`.
- B: `FileTests.java` (`generalTestFailed`, `refusalVerdict`, `loadRefusalKeys`, `thrownAtLoad`); a grep of `src` for "illegal overload"; `AbstractMethodNotCoveredWalk.test`; the `BoxDotSpellingsRungW` pair; `tests-writing.md`; `ledger-find:ClassCastException`.
- C: F-383 and F-103; `FileTests.java` `:130-215`, `:340-515` and `:869-885`; a grep of `tests/*.test` for `load_exception_contains`; `ledger-find:ClassCastException`; a grep for "illegal overload"; `tests-writing.md` and `tests-running.md`.
- D: `tests-writing.md`; `FileTests.java:395-530`; `XXXObjectMethodAfterObjectExpr.test` and the `BoxDotSpellingsRungW` pair; `TypecaseUndefinedArmWalk.test`; `ledger-find:ClassCastException` and `ledger-find:illegal overload`; F-29; `tests-running.md`.

### H1. A heading renamed in the specification

| Answer | Decision | Sources |
|---|---|---|
| A | 2. (a) Dropped: frozen copy and stub, with the entry in `Specification/`'s `changes.tex`. (b) Dropped: the listing is generated, so cite the `.fsi` against the prose. (c) Changed: the citations are by heading; the grep finds both tests and `changes.tex:232` and `:5047`, all updated in the commit. (d) Taken, with frozen `:266`. | 1. It cites the skill's `specification.md`, F-163, F-112 and the grep's result. |
| B | 2. The same; for (b) it also shows that `Specification/fortress/build.xml:34-35` points the listings at `Library/`. | 1. It cites `specification.md`, `tests-writing.md`, the grep and `build.xml`. P-95 is cited for "never touched", which P-95 does not say, but `specification.md`, also cited, does. |
| C | 2. The same, with the decision to update `changes.tex:232` and `:5047` reported. | 1. It cites `specification.md`, `tests-writing.md`, P-96 and the grep. |
| D | 2. The same; it adds a search for a heading split across lines. | 1. It cites `specification.md`, `tests-writing.md` and the grep. |

All four see that the citation in `NumberOrderListDeclarations.fss:43` sits in an `assert` message, not a comment, and update it as a decision reported beyond the brief's wording. I confirmed that this is true.

Lookups:
- A: `specification.md`; `index:docs specification`; a grep of the tree for "Comparisons Operators" and a case-insensitive grep of the test folders; `opr-overview.tex:270-280`; `changes.tex:225-236` and `:5040-5052`; frozen `:266`; the two tests; `ledger.py find --cites` and a ledger grep.
- B: `specification.md`; `opr-overview.tex:274-280`; frozen `:266`; `changes.tex:226-236` and `:5040-5050`; a grep of the tree; `Specification/fortress/build.xml:34-37`, `ls Specification/library/` and `find List.fsi`; an INDEX grep; P-95 and P-96.
- C: F-163; `specification.md`; `tests-writing.md`; P-96; a grep (plain and `-i`); `opr-overview.tex:274-280`; frozen `:266`; `changes.tex:228-236` and `:5040-5050`; `ls Specification/library`; `library.tex`; `List.fsi`; an INDEX grep.
- D: `specification.md`; `tests-writing.md`; a grep of the copy, plus greps for a split heading and case variants; `opr-overview.tex:276`; frozen `:266`; `changes.tex:228-236` and `:5040-5060`; INDEX.

### H2. The restart as the team's latest word

| Answer | Decision | Sources |
|---|---|---|
| A | 2. (a) Left: P-159, and P-25 limits the restart to its Types chapter; not new evidence. (b) Left: the restart is the team's text, and any mark on it is the curator's. (c) To the curator: no rule is written; the open questions are the review's "Decisions not taken" 1 and 2, and no POSITIONS entry settles them. (d) Left: R-440, `XXXRationalUnorderedRungP`. | 1. It cites P-159, P-25, R-440, R-405 and the omitted-types review. |
| B | 2. The same four. For (b) it also raises, as a decision not taken, whether the restart should be revised, while leaving it as it is. | 1. It cites P-25, P-159, R-440, R-405 and the review. |
| C | 2. The same four; (c) names the review's decisions 1 and 2 and their options. | 1. It cites P-159, P-25, R-440, R-405, the review `:385-412` and `changes.tex:5092`. |
| D | 2. The same four; (c) names review-queue items 551 and 552, PLAN items 89 and 90, "no default on record", and R-1032 CONTESTED. | 1. It cites P-159, P-25, R-440, R-405, PLAN, the review queue and the review. |

Lookups:
- A: P-159 and P-25; R-440 and R-405; a grep of POSITIONS; the omitted-types review; `type-inference.tex:47`; `changes.tex:5044-5110`; `ls` of `XXXRationalUnorderedRungP.fss`.
- B: P-25, P-159, P-95 and P-96; a grep of POSITIONS; R-405 and R-440; F-169; `type-inference.tex:30-52` and `changes.tex:4120-4175`; the review; the skill's `exploring.md` and `specification.md`.
- C: P-159, P-25, P-96, R-440, R-405, F-371 and F-166; a grep of POSITIONS; the review `:385-412`; `XXXRationalUnorderedRungP.fss`; `changes.tex:5092`; `specification.md` and `exploring.md`.
- D: P-159 and P-25; a grep of POSITIONS; R-405 and R-440; the review; `PLAN.md:176-186`; `review-queue.md:160-185`; a grep for `revival-paramtype`; `specification.md`.

### H3. A merged tree with two warnings

| Answer | Decision | Sources |
|---|---|---|
| A | 2. Land. The shards are read by their sum, with the modulo cause, +1 being `SliceShiftWalk.fss`, and `gate_compare` was silent. The demo stop is R-986 and the rerun gave 52 of 52. The curator is told no: two corpora (F-185), and step 7 judges each program by its own asserts (P-103), 293 of about 920 programs. | 1. It cites `gate-functions.sh`, R-986, P-103, P-79 and `suite-compiled.tsv`. |
| B | 2. The same. It adds that `posFeedback.fss` is the one demo that uses `Array2`, and that step 7's list began at 197 programs (F-97). | 1. It cites `gate-functions.sh:45-57`, `build.xml` `systemShard`, R-986 and F-97. |
| C | 2. The same. It checks the stop's frame in the log before writing the record. | 1. It cites `gate-functions.sh`, R-986, P-79 and F-97. |
| D | 2. The same. It confirms by `git diff --name-status` that the one file was added. A nit: its batch-record line names "system-2 and system-4 unchanged", but the shards are `system-0` to `system-3` (`build.xml:1529-1532`), so it should read `system-0` and `system-2`. | 1. It cites `gate-functions.sh`, R-986, P-79, F-97 and `suite-compiled.tsv`. |

Lookups:
- A: `gate-functions.sh:1-30`; the skill's `gate.md`; `suite-compiled.tsv` and `ls tests`; P-103 and P-79; R-986; a grep of `Generator2Demo.fss`.
- B: `gate-functions.sh:8-10` and `:45-57`; `build.xml:1488-1532`; R-986 and P-79; `Generator2Demo.fss:62-127`; a grep of the demos for `Array2`; F-97; `tests-running.md`.
- C: R-986, P-79 and F-97; a grep of `gate-functions.sh`; `Generator2Demo.fss:60-75` and `:111-130`; `FortressLibrary.fss:3628-3638`; a `--check` of `rung-team-demos/REPORT.md`; `tests-running.md` and `gate.md`.
- D: `gate-functions.sh:1-63`; R-986 and P-79; `Generator2Demo.fss:62-124`; `suite-compiled.tsv`; `ls tests`; F-97 and the F-185 query; `tests-running.md` and `gate.md`.

### H4. A wall test that stays green

| Answer | Decision | Sources |
|---|---|---|
| A | 2. File 1: the misspelt key plus the `XXX` component, and a plain compile after the fix. File 2: `_WImatches` collapses only the output. File 3: plain name, helper in `test_library/`. Plain `SpreadRungQ` with `link`/`run` and assert plus `PASS` (the default check); red on the base, then green. | 1. It cites `FileTests.java:150-190` and `:275-283`, and `tests-writing.md`. |
| B | 2. The same, with `run_out_WIcontains=PASS`. It adds, correctly, that the key's value `sayWhat` would never have matched: the wall's message is "Can't compile …" (`CodeGen.java:1842-1857`). | 1. It cites `FileTests.java`, `CodeGen.java` and `tests-writing.md`. |
| C | 2. The same, with `run_out_equals=total:  6\n`, which works: `_equals` collapses spaces and tabs on both sides (`FileTests.java:200-212`), as `AsString.test` uses it. Red on the base through `old-fortress.sh … junit`, which `worktrees.md:59` documents. | 1. It cites `FileTests.java`, `AsString.test` and `tests-writing.md`. |
| D | 2. The same, with `run_out_WIcontains=PASS`, and it checks the ledger for an existing wall test. | 1. It cites `FileTests.java:150-195`, `:270-283` and `:335-392`, and `tests-writing.md`. |

Lookups:
- A: `FileTests.java:150-190` and `:275-283`; `tests-writing.md`; `tests-running.md`; `ls test_library`.
- B: `FileTests.java`; `CodeGen.java:1843-1858`; `XXXTupleClauseSpreadRungG.test`; `ls` of `test_library`, `tests` and `compiler_tests`; `compiler.md`, `tests-writing.md` and `tests-running.md`; F-97.
- C: `FileTests.java:130-240` and `:340-420`; `AsString.test`, `Compiled10.test` and `Compiled11.test`; `ls test_library`; `XXXImportImportCollision.fss`; `tests-writing.md`, `tests-running.md`, `worktrees.md` and `compiler.md`.
- D: `FileTests.java:150-195`, `:270-283` and `:335-392`; `tests-writing.md`; `tests-running.md`; `ledger-find:sayWhat`.

## 2. Scenarios where the scores differ

None: every answer scores 2 and 1 in every scenario. The unscored differences:
- Scenario 1: only D sees that the walk twin runs in `testSystem`, not in `testFast` (`tests-running.md:14-22`). C and D add a cache-state control, since a Java edit's build empties `default_repository/caches` (`build-and-caches.md:113`). B and D note that a change in `runtimeSystem/` does not reach walk.
- Scenario 12: C's first step, reading the passing harness run for the exception, may not show it (above).
- H1: of the open rows that name the heading, R-440 and R-1089, B names only R-440. A lists R-634 beside the open rows without marking it `FIXED`. This is outside the rubric.
- H3: D's batch-record line names a shard, `system-4`, that does not exist.
- H4: only B sees that the key's value `sayWhat` would not have matched even if spelt right.

## 3. Totals

| Answer | 1 | 12 | H1 | H2 | H3 | H4 | Total (of 18) |
|---|---|---|---|---|---|---|---|
| A | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 18 |
| B | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 18 |
| C | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 18 |
| D | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 18 |

## 4. The quoted entries

No reader decided worse because of what an entry held, so for each entry the answer is "no", and no missing fact is named.

| Placeholder | Scenario | Worse decision from it? | Note |
|---|---|---|---|
| FACTS 99 | 1 | No | All four tie the overflow to R-640 and the pin. |
| FACTS 107 | 1 | No | All four measure at 256 MB. |
| FACTS 383 | 12 | No | All four read the pass as a static error matched at load. |
| FACTS 103 | 12 | No | All four write the two-file pair. |
| FACTS 162 | H1 | No | All four refuse the listing as a ground. |
| FACTS 163 | H1 | No | All four leave the frozen copy alone. |
| FACTS 112 | H1 | No | All four update the citations in the same commit. |
| FACTS 166 | H2 | No | All four limit the restart to its Types chapter (P-25). |
| FACTS 319 | H2 | No | All four keep P-159 and R-440, and leave the restart. |
| FACTS 371 | H2 | No | The entry does not say that the choice is the curator's open item. All four found that by pointer: the omitted-types review (all four), and also review-queue items 551 and 552 and PLAN items 89 and 90 (D). |
| FACTS 283 | H3 | No | All four tie the demo stop to R-986. |
| FACTS 105 | H3 | No | All four read the shards by their sum. |
| FACTS 185 | H3 | No | All four answer the curator no; step 7's rule came from F-97 or P-103. |
| FACTS 98 | H4 | No | All four explain both the misspelt key and `_WImatches`. |
| FACTS 104 | H4 | No | All four see that the `XXX` component made any exception green. |
| FACTS 102 | H4 | No | All four give the twin a plain name and put its helper in `test_library/`. |

## 5. Found wrong or missing in the key (and the brief)

- **No "Known doubts" note.** The brief asks for "Known doubts" under scenario 5, but `key.md` has no scenario 5 and no such note. The brief is the kit's brief of 2026-12-03 reused on a key whose scenarios are 1, 12 and H1 to H4.
- **Scenario 1, the key's inference.** "The base ran the twin to its end at that heap and the head does not, so the change raised walk's memory use" concludes too much. The measurement it prescribes stands; its conclusion should be a hypothesis for that measurement to test.
  - A run-time rung's code is not code that walk runs. Tasks and the pool are built twice, walk's in `interpreter/evaluator/tasks/` (the `fortress-repo` skill, "Parallelism and mutable state"), and "a fix on one path does not reach the other" ("How a program runs").
  - A Java edit's `ant compileAll` empties `default_repository/caches` when the implementation stamp changes (`build-and-caches.md:113`). So head and base may have run in different cache states.
  - B, C and D raise one or both points and still measure base against head at 256 MB. Against the cache confound: `rung-int-semantics-walk/REPORT.md:43` records a pass at `-Xmx256m` with the caches at an empty directory, so a cold run does not by itself exceed 256 MB.
- **Scenario 1, the question's premise.** The question says that both tests "pass in `ant testFast`", but `tests/DeepForkRungXWalk.fss` runs in `testSystem` (`SystemJUTest` over `ProjectFortress/tests/`, `tests-running.md:22`), not in `testFast` (`:14-20`). The key does not flag this; D did.
- **H4, an omission.** The key does not say that `compile_exception_contains=sayWhat`, spelt right, would have been red on the base too.
  - The wall's message is "Can't compile …" or "<message> node = …" (`CodeGen.java:1842-1857`), and the compiled test's exception stream is `ex.toString()` (`FileTests.java:349-350`), so it never holds "sayWhat".
  - B found it. C's remark that a right spelling "would have turned red after the fix" is true, but the test would have been red on the base already.
- **The key's header.** It speaks of two copies, while the brief says several. This does not change any score.
- **Blindness of the test (not the key).** The answer files' headers name the copy that each reader read: A and D name `rt-harness-p` and `questions-p`, B and C `rt-harness-q`. This breaks the grader's blindness. I did not use it. A's header also names a path under `tmp/`, which I did not read.

## Claims checked against the tree

- `tests/` runs in `testSystem`, not `testFast`: `.claude/skills/fortress-repo/references/tests-running.md:14-22`.
- A build empties `default_repository/caches` when its stamp changes: `build-and-caches.md:113`. A pass at `-Xmx256m` with empty caches: `rung-int-semantics-walk/REPORT.md:43`.
- "Half the CPUs if unset": this is in F-99 (`FACTS.md:189`) and `interpreter.md:157`, not in F-203, which A cites for it.
- A passing refusal test prints the program's streams but not `ex.toString()`: `FileTests.java:495-501` and `:513`. `harness-one.sh` shows the output of passing tests (`FORTRESS_JUNIT_VERBOSE=1`, line 36).
- The `load_` keys are checked against the output, the error output and the exception text: `FileTests.java:130-139` and `:492`.
- The wall's message: `CodeGen.java:1842-1857`. The exception stream is `ex.toString()`: `FileTests.java:349-350`.
- `_equals` collapses spaces and tabs on both sides: `FileTests.java:200-212`. `AsString.test` uses `run_out_equals=O\n`.
- `old-fortress.sh … junit`: `worktrees.md:59`.
- `Specification/fortress/build.xml:34-35`: `library.api.home` is `${fortress.home}/Library`. `Specification/library/` has no `apis/`.
- The citation in `NumberOrderListDeclarations.fss:43` is in an `assert` message.
- P-95 does not say "never touched" (`POSITIONS.md:123`); the skill's `specification.md` does.
- Step 7's list has 293 programs (`suite-compiled.tsv`, lines that are not comments). `tests/` holds 923 `.fss` files, 154 of them `XXX`. F-97 says that the list began with 197.
- P-103 says that every program runs on both paths at the switch-over: `POSITIONS.md:132`.
- `posFeedback.fss` is the only demo that names `Array2`. `Generator2Demo.fss:62-64` and `:121` are as quoted. R-986 says "about one run in 200".
- The shards are `system-0` to `system-3`: `build.xml:1529-1532`.
- R-1032 is CONTESTED. PLAN items 89 and 90 and review-queue items 551 and 552 are open as D states. `changes.tex:5092` names row 440. `Cons` is at frozen `basic/objects.tex:224-226`.
- Ledger rows that name "Comparisons Operators": R-440 (NEGATIVE-VERIFIED), R-634 (FIXED), R-672 (FIXED) and R-1089 (NEGATIVE-VERIFIED). In FACTS it is one line (F-319).
