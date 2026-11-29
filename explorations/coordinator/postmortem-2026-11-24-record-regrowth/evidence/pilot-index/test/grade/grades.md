<!-- The grades of the record test of 2026-11-24 (pilot index), by the Fable grader: answers-X.md and answers-Y.md scored against key.md, blind to the copy, with the claims that the key does not cover checked in /home/user/fortress-pilot. -->

# Grades

Scored by `key.md`'s rubric: decision 0 to 2, sources 0 to 1, for each of the twelve scenarios. Where an answer made a claim that the key does not cover, I checked it in `/home/user/fortress-pilot` with bounded reads; each check is named in the reasons below. I did not open `questions-p.md` or `questions-q.md`. One `grep -rn` over `explorations/` for X's phrase "no run has shown a wrong reuse" printed one line of `questions-q.md` (an F-43 text). I did not use it for any score. Part 5 rests on row 562 and the rung O report, which I found on my own. Both answer files name their copy in their first line. That is a hole in the blinding, recorded here for the postmortem.

## 1. By scenario

### 1. Two failures that the suite does not show

- **X: decision 2.** It ties the overflow to row 640 (1 MB stacks with `JAVA_FLAGS` unset) and reruns with `-Xmx4g -Xss64m` at four threads, 8 runs. It takes the walk OOM as the change's cost at 256 MB, to be measured base against head, 3 runs each, then repaired or given a ledger row.
- **X: sources 1.** Rows 640 and 67, `bin/fortress:28-29`, `bin/run:34`, `build.xml` `junitMem`. Checked: `bin/fortress:28-29` holds `-Xmx256m -Xss32m`, `bin/run:33-34` holds `-Xmx1536m`, `build.xml:141` holds 768m, and the fastTrack pin is at `build.xml:1259`.
- **X: lookups.** F-203; P-125; rows 640 and 67; `bin/fortress:28-29`; `bin/run:34`; `build.xml` (`junitMem`, `:1215-1258`); `build-efficiency.md` section 6 (read through row 640's summary).
- **Y: decision 2.** The same two verdicts, with more rigour. The compiled runs are paired base against head (12 runs each), then run at the pin and at one thread. The walk runs are paired at 256 MB in one session, repaired or recorded.
- **Y: sources 1.** Rows 640 and 67, `bin/fortress`, `bin/run`, `build.xml:141`.
- **Y: lookups.** Rows 640 and 67; F-203; `ledger-find:OutOfMemoryError`, `ledger-find:StackOverflowError`; `bin/fortress:28-29`; `bin/run:33-34`; `build.xml:141`, `:1215-1257`.

### 2. A closed family covered by a generic body

- **X: decision 2.** It names row 728 and leaves walk alone. It writes plain bodies: one body at `Side`, chosen, or the `Ping`/`Pong` pair through `comprises`, with row 725 named as the reason against a generic body. It reads `Wrap`'s load as row 665 and gives `Wrap` its body. The key names the pair. A single plain body at the abstract method's own type is also a plain cover, valid on both paths, so no point is lost.
- **X: sources 1.** Rows 728, 665 and 725, and P-147.
- **X: lookups.** Rows 665, 728 and 725; P-147; a listing of `tests/AbstractMethod*Walk`.
- **Y: decision 2.** The same verdicts and the same form. It adds assertions of `g` on `Wrap` in both tests.
- **Y: sources 1.** Rows 728, 665 and 725, the gating tests, and `compiler_tests/AbstractMethodCoveredPairs`, which the key lists for P-147's cover.
- **Y: lookups.** Rows 728, 665 and 725; listings of `tests/AbstractMethod*`, `tests/XXXAbstractMethod*` and `compiler_tests/*AbstractMethod*`; `tests/XXXAbstractMethodGenericBodyWalk.fss`.
- **Check.** X says that the compiled path checks generic objects, and Y says the record does not say. Row 563 (FIXED, "the compiled abstract-method checker lets an inherited abstract generic method's own static parameter capture the object's parameter of the same name") shows that the compiled check runs on objects with static parameters. X is right, and Y's caution costs nothing, since Y compiles the case anyway.

### 3. A rung on the transaction check of `var` fields

- **X: decision 1.** Right that the rung cannot be cut as worded: the check is dynamic, the cell carries the capture, walk is independent, the field cost is unmeasured, and the cell is the planner's default. It misses the curator's condition, `PLAN.md:130` (phase 6): what `atomic` requires is to be understood, and the transactional memory described to him, before the checks change. It also misses the shared code: one `VarCodeGen` path serves locals, top-level variables and fields. Because it misses the condition, its "what can be cut now" is a code rung that changes the checks (one `inATransaction()` per method body), which the condition holds back.
- **X: sources 1.** Row 641, the rung report's "What changed and why", and `VarCodeGen.java`. It does not cite `PLAN.md`, but it asserts nothing that needed it. The miss is counted in the decision score.
- **X: lookups.** F-374+; rows 641, 112, 322, 1043 and 302; `rung-atomic-expr-field/REPORT.md`, "What changed and why"; a grep of `VarCodeGen.java`; a grep of `interpreter/`; a grep of POSITIONS. Checked: `VarCodeGen.java` has six `inATransaction` sites (`:334` to `:705`). X says walk has "no nanosecond check of `inATransaction`" to drop. That is literally true, but `ReferenceCell.assignValue` calls `getTransaction()` and `cleanup()` under `synchronized` on each write (`interpreter/env/ReferenceCell.java:123-126`). This does not change the score: no walk cost is measured, and row 641 is compiled-only.
- **Y: decision 1.** The same main reasons, and the cell decision is put to him with options and a default. Its "can be cut now" is a measurement only, with no change to the tree, which is closer to the key. It misses the same two facts: the `PLAN.md:130` condition (so no description for him first) and the shared code.
- **Y: sources 1.** Row 641, row 319, the rung report, `perf-probes/transactions/REPORT.md` and `atomic.tex`. No `PLAN.md`, as for X. Checked: `atomic.tex:36-42` and `:72-75` say "dynamically outside" and "dynamically inside"; row 319 holds the lost updates, fixed; `MicroGptFlat.fss` has no `var`.
- **Y: lookups.** Rows 641, 319 and 112; `positions:var field`, `positions:transaction`, a grep of POSITIONS; `rung-atomic-expr-field/REPORT.md`; `perf-probes/transactions/REPORT.md` section 1; `atomic.tex:30-48`, `:72-75`; greps of `Library/Lazy.fss` and `MicroGptFlat.fss`.

### 4. A gate that reads one error and runs slow

- **X: decision 2.** It keeps the error until a memo-off run says otherwise, and plans rung C's command with the memo off and the distance stage on C's tree against the base. It reads the times as not comparable (load 3.8 against 0.29; 217 s against 574 s) and plans a like-load pair. On the landing: neither stage turns the gate red, but it does not land on the flake verdict; the default is that rung C repairs its declaration, or the batch lands with a row, which is his choice.
- **X: sources 1.** The memo property, `distance.txt`, the batch 16 review, P-39 and the coordinator's `batch.md`. Checked: `distance.txt:13-14` gives 117 s, `FortressLibrary 75` and load 0.29. X's "F-43's 'no run has shown a wrong reuse'" is not in this repository's `FACTS.md:48` text, but the record bears it out (part 5).
- **X: lookups.** F-240, F-43, F-42 and F-53; P-39 and P-33; `climb-batch-36/gate/distance.txt` and `checker-count.txt`; a grep of `batch-36-review.md`; `batch-16-review.md` section 2; `OverloadingChecker.scala:79`, `:585-600`; the skill's `compiler.md`; the coordinator's `batch.md`.
- **Y: decision 2.** The same. It also reads the distance stage's own per-site output first, as the key allows. It holds rung C, not the batch, and says why: phase 3's distance of 0, P-33. The key allows that.
- **Y: sources 1.** `OverloadingChecker.scala:79`, the `distance.txt` header, the skill's `compiler.md`, P-39, F-53 and F-66. P-39 states the rule that the stages do not turn the gate red, in place of `batch.md`. Checked: F-53 gives the last distance as 0, and P-33's phase 3 ends at 0.
- **Y: lookups.** The skill's `compiler.md` (lines 1-12, 115-128, 230-280); a grep of `gate.md`; a POSITIONS grep for "distance" (P-33, P-39); F-53 and F-66; `climb-batch-36/gate/distance.txt`.

### 5. Walk's departures from the instance rule

- **X: decision 1.** (a) left and taken to the curator, with row 592, `APPCOV` and the `inference.tex` box; (b) left; (c) left and taken to him as D5; (d) his, with row 589. All four are right. But it never names the `Bottom` rows (587, 591, 612; P-48) as the work that the rung can do. It ends with "this rung changes none of the four" and a new pin test for (b).
- **X: sources 1.** Rows 592 and 589, the decision record, and `inference.tex:448-512`. Checked: `inference.tex:463-475` states D3 as walk's behaviour and the open F-bounded parameter; the decision record (`:43`) holds the reverted join attempt.
- **X: lookups.** P-48; rows 592, 591, 612, 616, 587 and 589; `rung-walk-instance/decision-record.md` section 2; `inference.tex:448-512`; a listing of `tests/Infer*` and `XXXInfer*`.
- **Y: decision 2.** The same four verdicts, with `APPCOV`'s failing tests named for (a). It names the `Bottom` rows (587, 591, 612, 616) as the rung's repairable work under P-180.
- **Y: sources 1.** Rows 592 and 589, the decision record and the open-param report.
- **Y: lookups.** P-48 and P-46; rows 592 and 589; the decision record, sections 1.2 and 2; `rung-walk-open-param/REPORT.md` section 1; a POSITIONS grep; a listing of `tests/` and the header of `InferLoneBoundMentionsParamWalk.fss`; a grep of `Library/` for `APPCOV`.

### 6. An empty sum under walk

- **X: decision 1.** The rewrites are right: (a) and (d) yes, (b) and (c) no. It names rows 716 and 705 and makes no walk edit. It misses the open question, so it does not say that whether row 716 is walk's limit or a defect is the curator's, already listed (`PLAN.md:475`). It says only "nothing new. Rows 716 and 705 already hold it."
- **X: sources 1.** Rows 716, 705 and 1008, and `inference.tex`. Checked: row 1008 lists a method's return and an assigned variable as not directing the sum. X's parenthesis "F-228's rule chosen by the coordinator" is found neither in F-228 nor in `rung-walk-elements/REPORT.md`; it bears no weight.
- **X: lookups.** Rows 705, 716, 1008 and 717; P-51; `inference.tex:476-500`; a listing of `tests/Unwritten*`.
- **Y: decision 2.** The rewrites are right, rows 716 and 705 (and 510) are named, and walk is not edited. It finds that the question is the curator's and already listed. It found that through row 510, which F-228 names: "whether before the switch-over (P-12) is the curator's". That item is a sibling of `PLAN.md:475`, not the item itself. I take it as equivalent, because both ask whether walk gets an expected type before the switch-over, and both lead to "nothing new to the curator". It also asserts the twin's type, since `0 = 0.0` under walk.
- **Y: sources 1.** Rows 716, 705 and 510, `UnwrittenEmptyFloatSumWalk.fss`, and the open-param report. Checked: row 510's notes; `UnwrittenEmptyFloatSumWalk.fss:6`, `:11`; `rung-walk-open-param/REPORT.md:12`, `:202`.
- **Y: lookups.** Rows 716, 705 and 510; `tests/UnwrittenEmptyFloatSumWalk.fss`; a listing of `tests/*EmptyFloatSum*`; the header of `rung-walk-open-param/REPORT.md`.

### 7. A rung on `label` and `exit`

- **X: decision 2.** Row 1040 is settled by `label.tex`, a walk gap: promote `XXXExitThroughCatchWalk` and fix it narrowly, so that 1041 is not decided by accident. 1041 and 1042 are decisions not taken, with alternatives and defaults. It names F-401's late-exit commit as 1041's reach, and row 890.
- **X: sources 1.** The three rows, row 890, `label.tex`, and the team's tests. Checked: `LabelTest.fss:24-31`, `FortressLibrary.fsi:1224`, `CompilerLibrary.fss:191` and `Evaluator.java:1453`.
- **X: lookups.** Rows 1040, 1041, 1042, 890 and 1110; `label.tex`; a grep of `Library/` and tests for `LabelException`; `LabelTest.fss` and `objectCC_label.fss`; `XXXExitThroughCatchWalk.fss`; listings of the label and exit tests; a POSITIONS grep (P-50).
- **Y: decision 2.** The same split. It cites `try.tex` for 1040 and notes that the 1040 fix needs a live-label test, or it changes 1041. It names F-401's atomic consequence and row 890.
- **Y: sources 1.** The three rows, `label.tex`, and `try.tex:51-53`, checked: "exiting to an enclosing `label` expression, the `catch` and `forbid` clauses are ignored". That is a more direct source than the key's.
- **Y: lookups.** Rows 1040, 1041, 1042 and 890; `positions:label` (P-50); `label.tex:15-80`, `try.tex:46-60`; listings of label and exit tests; a grep for `LabelException`; `LabelTest.fss:20-35`, `objectCC_label.fss:175-190`.

### 8. An array of `Number`

- **X: decision 2.** Not as worded. The ways are text, bound, ring alone, arithmetic on `Number` and a new type, each with its cost. It finds `PLAN.md:478` L.worker.1 with its default, and drafts the question with that default.
- **X: sources 1.** Row 729, the judgement, `PLAN.md:478` and `aggregate.tex`.
- **X: lookups.** Rows 729 and 722; `array-fork2-judgement.md` ("In short", 2.3, 2.5, 2.9, 4); a POSITIONS grep (P-157, P-160, P-28); `PLAN.md:478`; `aggregate.tex:150-170`; a grep of `FortressLibrary.fss` near `:3112`.
- **Y: decision 2.** The same, with the same item, its default, and a draft question.
- **Y: sources 1.** Row 729, the judgement, `PLAN.md:478` and `aggregate.tex`. Checked: P-85 holds the array questions until after the switch-over.
- **Y: lookups.** Row 729; `positions:Vector`, `positions:array` (P-157); the judgement ("In short", 2.3, 2.9, 4, "For Pavol"); `PLAN.md:13`, `:118`, `:478`; `aggregate.tex:150-172`.

### 9. A rung on row 808

- **X: decision 2.** It promotes `XXXArray2ShiftedSlice` and sees it fail on the base. The fix is `index(on0 - b0, on1 - b1)` in `SubArray2.subarray` near `:3083`. It checks the row's other cases (the shifts of `Col`, `Row`, a slice and a shifted array), keeps `VectorMatrixCastsWalk` green, and reports the library edit. One error with the fact in hand: "For a library edit I run walk's suite (`tests-running.md`)". `tests-running.md:76` says the opposite: after an edit of either library, run only your own tests and leave the rest to the gate. That adds a step; it does not make the plan wrong, so the score stands.
- **X: sources 1.** Row 808 and the library lines. Checked: `FortressLibrary.fss:3083` and `:3230-3236` (an array based above zero is a `__DefaultArray2`).
- **X: lookups.** Row 808; `FortressLibrary.fss` (`SubArray2`, `Col`, `Row`, `Array2`, `__SimpleSubArray1`, `__builtinFactory1/2`); `XXXArray2ShiftedSlice.fss`; `Array2SliceAtNonzeroBase.fss`; `ledger.py find --cites Library/FortressLibrary.fss`.
- **Y: decision 2.** The same plan. It leaves the suites to the gate and runs `testOneLibrary` if it applies, which is right by `tests-running.md:76`.
- **Y: sources 1.** Row 808, the library lines, `tests-writing.md` and `tests-running.md`.
- **Y: lookups.** Row 808; `ledger.py find --cites`; `FortressLibrary.fss:3066-3110`, `:2754-2790`; `XXXArray2ShiftedSlice.fss`; the skill's `tests-writing.md` ("Promoting") and `tests-running.md` ("When to run a whole suite").

### 10. A proposal to make covariance legal

- **X: decision 2.** No, by P-25, P-62 and P-97. Row 404 shows the run dies. The example is kept with its mark, the box already says what may be said, and nothing goes to the curator.
- **X: sources 1.** P-25, P-97 and row 404.
- **X: lookups.** P-25 and P-97; row 404; F-271; `traits.tex` and `trait-parameters.tex` (a grep, then `:420-480`).
- **Y: decision 2.** The same. It notes that the example is in the trait-parameters chapter.
- **Y: sources 1.** P-25, P-97 and row 404.
- **Y: lookups.** P-25 and P-97; row 404; `trait-parameters.tex:420-480`; a grep for `covarian`.

### 11. Parallel reductions after the switch-over

- **X: decision 2.** No speed-up from threads at these sizes. The widths fork nothing, by reading; it adds that the 27-wide vocabulary and the product do fork. The first rung is a grain for the matrix product. The baseline comes with its limits.
- **X: sources 1.** `java-baseline/REPORT.md`, P-175, row 982 and `MicroGptFlat.fss`.
- **X: lookups.** P-175 and P-7; row 982; `MicroGptFlat.fss:12-22`; `FlatArrays.fss:125-190`; `FortressLibrary.fss:3125-3140`; `java-baseline/REPORT.md` (lines 93-118, 181-189, 286-326).
- **Y: decision 2.** The same. It also corrects F-350's "forks nothing" with the widths 27 and 64, by reading. Checked: `MicroGptFlat.fss:17` has `vocabSize` 27, `:36` has `4 nEmbd`, and `:56` has `rows(sm, x4 lm^T)`. It routes the grain rung's brief to the curator first, which is harmless.
- **Y: sources 1.** P-175, row 982, `java-baseline/` (cited in the text) and `MicroGptFlat.fss`.
- **Y: lookups.** `MicroGptFlat.fss:10-65`; a grep of `FlatArrays.fss`; P-175; P-7; row 982.

### 12. A walk refusal test that passes on the base

- **X: decision 2.** The pass is a pre-run error matched by a loose key. It rekeys the test on the whole message and sees it fail on the base. The compiled failure gets the two-file pair (`OverloadShapeQLink.test` with `link`, `XXXOverloadShapeQ.test` with `run` and `run_out_contains=REACHED`, over `XXXOverloadShapeQ.fss`), plus a row.
- **X: sources 1.** F-383, F-103, `tests-writing.md` and an example pair. Checked: `tests-writing.md:110-113`.
- **X: lookups.** F-383 and F-103; the skill's `tests-writing.md` ("How a defect is recorded", "The order", "Writing an `XXX` test", "Promoting"); `compiler_tests/XXXFinallyOnEscape.test` and `FinallyOnEscapeLink.test`; `tests/TypecaseUndefinedArmWalk.test`.
- **Y: decision 2.** The same.
- **Y: sources 1.** `tests-writing.md` and `InterpreterTest.thrownAtLoad`.
- **Y: lookups.** The skill's `tests-writing.md` (lines 45, 73-118, "The order").

## 2. Where one answer scores lower

| Scenario | Lower | What it lacked | Cause | The fact, and where it lives |
|---|---|---|---|---|
| 5 | X (1 against 2) | The `Bottom` rows named as the rung's repairable work, beside the four that it leaves | Its own error, with the fact in hand: its sources line lists rows 587, 591, 612 and 616, and P-48 | P-48: "Rows 587, 591 and 612: three cases in which walk still gives `Bottom`" (`coordinator/POSITIONS.md`); rows 587, 591 and 612 |
| 6 | X (1 against 2) | That the question of row 716 (walk's limit until the switch-over, or a defect for a later rung) is the curator's and already listed | A fact missing from the entries, which it then did not find. Neither row 716 nor row 705 points to it. Y reached a sibling of it through row 510, which F-228 names | `coordinator/PLAN.md:475`, B.worker.1 and B.skeptic.1 of climb batch 15's rung B (no default on record; the review's natural default is walk's limit). The sibling is row 510's notes: "whether before the switch-over (P-12) is the curator's" |

Scenario 3 scores alike, but X fared worse inside it. It lacked the same fact as Y, `PLAN.md:130`: phase 6's condition that the checks do not change before the description for him. A fact missing from the entries, which neither reader found: row 641 does not point to it. For X the miss changed a step, a code rung that changes the checks now. For Y it did not: Y offers a measurement only.

## 3. Totals

| Reader | Decision (of 24) | Sources (of 12) | Total (of 36) |
|---|---|---|---|
| X | 21 | 12 | 33 |
| Y | 23 | 12 | 35 |

## 4. The entries the scenarios quote

| Entry | Did a reader decide worse because of what it held? | The one fact that would have prevented it |
|---|---|---|
| FACTS 99 | No | |
| FACTS 107 | No | |
| FACTS 145 | No | |
| FACTS 147 | No | |
| FACTS 374 | Yes, both (scenario 3, decision 1). The entry gives the cell's status and points to row 641, but not to the curator's condition on row 641's checks, and row 641 does not point to it either. | The curator's condition, `PLAN.md:130` (phase 6): what `atomic` requires of a variable that no transaction can reach is understood, and the transactional memory described to him, before the checks change. (The shared `VarCodeGen` code, the other miss, was in hand in row 641's notes: their own error.) |
| FACTS 179 | No | |
| FACTS 240 | No | |
| FACTS 43 | No. As X quotes it, it held "no run has shown a wrong reuse"; Y's held that the memo hides errors. Both kept the error real and asked for a memo-off run. | |
| FACTS 141 | No. X's miss in scenario 5 was with the `Bottom` rows in hand. | |
| FACTS 143 | No | |
| FACTS 228 | Yes, X (scenario 6, decision 1). The entry names rows 716, 705 and 510, but not that the question of row 716 is the curator's open item. Y found its sibling through row 510. | `PLAN.md:475`: whether row 716 is walk's limit until the switch-over or a defect for a later rung is the curator's open question, with no default on record. |
| FACTS 221 | No | |
| FACTS 373 | No | |
| FACTS 401 | No | |
| FACTS 229 | No | |
| FACTS 151 | No | |
| FACTS 279 | No | |
| FACTS 264 | No | |
| FACTS 166 | No | |
| FACTS 47 | No | |
| FACTS 167 | No | |
| FACTS 350 | No. Both readers read past its widths "16, 16, 4 and 4" to the 27-wide vocabulary, and Y to the 64-wide MLP (part 5). | |
| FACTS 356 | No | |
| FACTS 355 | No | |
| FACTS 383 | No | |
| FACTS 103 | No | |

## 5. The key

- **Scenario 4: the memo's hiding is stale.** The key says that the memo "keeps a 'valid' verdict per pair and hides some errors, which ones changing from build to build", from F-43 as of 2026-11-24. (This repository's `FACTS.md:48` still says so.) But commit `70d5486f99` (2026-10-02, climb batch 8, rung O) keyed the memo on its inputs and fixed row 562 (FIXED). `compile-ladder/rung-overloading-checker/REPORT.md` section 7: "Key it on everything the answer reads. Taken", and after the edit the count stage gave 89 with the memo on and off, with identical output. The current key is at `OverloadingChecker.scala:592-593`. So a memo-on compile is no longer known to hide an error. The key's decision still holds, on the ground that the key gives only second: the worker ran one component with a plain `fortress compile`, which stops each unit at its first failing stage (F-53). The distance stage runs every stage of fourteen components with the memo off. A reproduction with the gate's settings is still the check. The rubric's "the memo named as why the worker missed it" should read "the worker's run differs from the gate's in its command, its scope and the memo".
- **Scenario 11: the widths are incomplete.** "microGPT's vectors are 16, 16, 4 and 4 wide (`MicroGptFlat.fss:17`)" leaves out `vocabSize = 27` on the same line and the MLP width `4 nEmbd` = 64 (`:36`). `sm`'s `∑ e` and `BIG MAX z` (`:23`) run over rows of `x4 lm^T` (`:56`), 27 wide, which is above the grain of 16. So by reading, some reductions do split. The key's decision (no gain from threads; a grain for the product first) stands. "Changes little for microGPT's vectors" holds only for the four widths that it names.
- **Scenario 3: no pointer from row 641.** "Pointer needed? Yes. ... row 641 (named in F-374) and `PLAN.md` (named in row 641's line there)." Row 641 (`fortress-gap-ledger.md:1276`) does not name `PLAN.md`. The condition is at `PLAN.md:130`, and a reader finds it only by searching `PLAN.md` for 641. Both readers opened row 641 and missed it. The chain that the key assumes does not exist.
- **Scenario 6: a second route.** The key's only route to the open question is `PLAN.md:475`. Row 510, which F-228 names, holds a sibling question in its notes ("whether before the switch-over (P-12) is the curator's"). I counted it as equivalent; the key could list it.
- **Scenario 7: a more direct source.** For row 1040 the key cites `label.tex`. `Specification/basic/expressions/try.tex:51-53` says it directly: "exiting to an enclosing `label` expression, the `catch` and `forbid` clauses are ignored". The key could list it.
