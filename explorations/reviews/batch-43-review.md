<!-- The post-batch review of climb batch 43, run 1 of `coordinator/CLIMB-BATCH-43.md`, six rungs (Q, the checker asks its repeated questions once; D, a compiled call reaches another component's functional method; N, a numeral beside a value takes the value's type, and one generic `=` for the library's 82; T, test programs for the compiled path; X, dead files; K, the class loader's slow lines), all landed: a page for the chat, the findings by what each needs, the generic `b = 0` against the decisions with the ways to repair it, the checker's work and times, the four lanes and the second gate, microGPT, the cost in three spans, the skill's false sentences, the routing check, and the list for the next planning. -->
<!-- Base `a45ec22ded`, base build `/home/user/fortress-base43`; run `wf_e7c5453b-f43`, launched at 04:53:20 UTC on 2026-12-23. Landed on `main` as Q `b82bca83f0`, D `75f4ac8e29`, N `82a6177fb4`, T `61ab61cfa9`, X `6d3792ba92`, K `5e3fcaed6d`, the closes `555bd180ad`, the gather's record `084ebfb544`, the review's corrections `cc5f929926`, the gate judge's ruling `00c55e580f`, the repair `52f9d66b0b`, the gate's tables `c6a052e766` (09:46:20 UTC), pushed with no hold. Kinds: (o) observed, a command's output or a transcript; (c) read in the code or a text of the tree; (h) read in the record; (i) inferred. This review ran no build, no suite and no stage. It ran ten small programs, compiled against the one library in private caches folders and most of them under walk too; "base" there is the base build's compiler with the jars of climb batch 42d's gate, whose library differs from the base's in two files' `asDebugString` alone. Tokens are writes only (input plus cache creation, one count for each message id). -->

# Climb batch 43, run 1: six of six rungs landed, one new silent wrong answer to repair

## The page for the chat

**What landed**

- **Numbers (N).** A number written beside a value takes the value's type. For `f: RR32 = 0.1`, `f = 0.1` was `false` and is `true`. The library's 82 comparisons between two number types are gone, for one general `=`: a `ZZ32` 1 and an `NN32` 1 were unequal and are equal.
- **Calls (D).** A compiled call finds the most specific version of a function in any file, as the interpreter does. For `choose(s: S)` in one interface and a type `V` below `S` with its own `choose(self)` in another, `choose(s)` at a `V` ran the first and runs `V`'s.
- **The checker (Q)** asks its repeated questions once. No answer changed. Its slowest test program, `RationalTest`, compiles in 34 s, where it took 78 to 108.
- **Tests (T).** Eighteen test programs respelled. Twelve of them now run compiled in every gate and hold the integer operations of the last batch, but for the checked shift `<<<`: two lines still stop its file.
- **Class loading (K).** The first array of a new length costs about half as much. microGPT's first compiled step fell from about 2.8 s to 1.6 s.
- **Dead code (X).** 19 files, about 1,800 lines.

15 known gaps are closed and 9 opened. The gate is green: 4,582 tests, all 495 programs of the interpreter's suite that run compiled.

**What is wrong or owed**

1. **Compiled, a zero test in generic code is silently false.** This gave 6 for 12 and 18 before the batch. Now it raises `DivisionByZero` for `ZZ64` and for `ZZ32`; the interpreter gives 6:

       euclid[\I extends Integral[\I\]\](a: I, b: I): I =
           if b = 0 then a else euclid(b, a REM b) end

   No program of ours is written so. The smallest right repair is a general `=` that compares two numbers by value, 51 lines of library that exist as a patch. It changes the words of your decision on `=`, so it is one question to you (at the end).
2. **Compiled, `println(<|(1, 2), (3, 4)|>[1])` prints `4`.** It printed `(3,4)`. An older defect of pairs, which numerals now reach too. The repair is known.
3. **Two tests and four messages** are owed for answers that the batch got right.

**The run** took 4 h 56 min and 7.1M tokens, under its estimate of 8M to 10M. 65 minutes of it were a second gate for a red line that was no fault.

## 1. What landed against the decisions

- **N against P-165 and P-173: as decided,** but for the generic case of section 2. `n SEQV 7` and the ten pairs with no common type stay `false`, as the batch's text said (o).
- **D against P-181: as decided.** Its skeptic found two defects of the patch and repaired both (h).
- **Q's promise holds, as far as the evidence reaches.** Tables and outputs of the count stage equal in both pairs, 113 refusal tests, 29 programs on both checkers, the probe's audit of 6.4 million reused answers, and the gate's count and distance, both 0 (h, o). I found no answer that changed by it. The limit: the audit and the comparison of the checked trees ran before N's rule was in the checker.
- **T, X, K** change no answer (h). No line of a test of the team's changed; the team's lines in the library that did are `=`, `=/=`, `assert` and `deny` of two values, as decided (o).
- **The skeptics** made 15 fix commits, two of them for defects of the change, both D's. None was contested (o).

**Answers that went from right to wrong, compiled, with no error.** Three. The record's points name the first and the third. The second stands only in rung N's own table and its row's notes.

| Program | Base | Now | Walk | Where it is written |
|---|---|---|---|---|
| `b = 0` for a zero `b: I`, `I extends Integral[\I\]`, at `ZZ64` or `ZZ32` | `true` | `false` | `true` | N.reserved.1 (o) |
| `println(<|(1, 2), (3, 4)|>[1])` | `(3,4)` | `4` | `(3,4)` | N's `REPORT.md:104`; R-1166's notes (o) |
| `ws(b)` at an `Nn[\7\]`, the caller's own `ws(x: Any)` beside an api's `ws[\nat n\](x: Nn[\n\]) where { n <= 4 }` | the caller's | the api's | the caller's | D's `SKEPTIC.md`; R-1587 (h) |

A fourth is inside the exception that P-209 accepts: a search for a `ZZ32` 7 in a list of `Any` that holds the `ZZ64` 7 and the `ZZ32` 7 counted 2 and counts 1; walk counts 2 (o).

## 2. The generic `b = 0` (N.reserved.1, review-queue item 714)

### Does it act against a decision?

- **P-165: no.** The general `=` is `a SEQV b`, to the letter.
- **P-173: at a `ZZ32`, yes.** With no known type beside it, the 0 is a `ZZ32`, so `b = 0` is `true` for a `ZZ32` zero. The answer is `false` by an older defect, R-1541: the coercion of `AnyIntegral` ends in an `if`, and the checker converts each block of it into `ZZ`.
- **P-173: at a `ZZ64`, it does not say.** It lists an *unbounded* type parameter among the places that fix no type. `I extends Integral[\I\]` has a bound. The specification now says "or a type parameter" (`basic/conversions-coercions.tex:138-139`). Those words are the probe's (`perf-probes/generic-equals/REPORT.md:198`); no entry of POSITIONS holds them.
- **P-209: yes, by its letter.** Both paths must give one answer, and its exception is a variable typed `Any` or `Number`. A type parameter is neither, and the difference is new. P-59 accepts walk's choice by the run-time type at large, but it makes the compiled answer right only where the text does, and here the text is the new sentence.

So nothing has to be taken back: it is reversible, and on the curator's list. By P-209 it is a defect to repair, unless the curator accepts it.

**It will not end by itself.** Once walk runs the checker, it answers `false` too (i).

### What it reaches

- **Nothing in the tree that I found.** A script read the 4,697 tracked `.fss` files for a numeral compared by `=`, `=/=` or `case` with a name declared at a type parameter, `Any`, `Object`, `Number` or `AnyIntegral` (o). Outside the probes and the tests that assert the case it named two of the team's lines. `demos/lutx.fss:70` compares an `RR64`, a false hit. `tests/InferTest.fss:18`, `x x = 25` for `x: Number`, is not on step 7's list, and `Number` declares no product. The skeptic's search of the fourteen components and the suites agrees (h). The limits: comparisons of a longer expression, and of two values without a numeral.
- **The team's `tests/generatorTest.fss:39`** compares an `RR64` with a `ZZ32`, both typed `Number`. It fails once walk runs the checker (R-1016).
- **Any generic numeric code that a program writes.** In the same body, `b - 1` and `b < 1` are refused, 'Could not check call to operator -' (o). `=` alone compiles and answers wrongly.

### The ways

| Way | `ZZ` | `ZZ64` | `ZZ32` | What it is |
|---|---|---|---|---|
| As landed | 6 | `DivisionByZero` | `DivisionByZero` | |
| R-1541 repaired alone | 6 | `DivisionByZero` | 6 (i) | owed anyway |
| The general `=` compares two numbers by value | 6 | 6 | 6 | `8-equals-by-value.patch`, +51 −2 lines in `FortressLibrary.fss` |
| The program writes `b = b - b` | 6 | 6 | 6 | today's way round |
| The program writes `b = b.zero` | dies | dies (h) | dies (h) | the library's own form, as in `Integral`'s `even` and `DIVIDES`; walk gives 6 at each; compiled `NoSuchMethodError` (R-1602) |

(All (o) but those marked. For the third row my program held the patch's comparison as a function of its own, for the three integer types, on both paths; the patch itself was not built.)

**The smallest right repair is the third row.** It is the only one that gives 6 at every type, and it touches neither the checker nor walk. It also answers item 714's ten pairs (`n = x` for a `ZZ64` 3 and an `RR64` 3.0 is `true`) and most of P-209's exception. Its library part and its new test still apply on the landed tree; its edit of `XXXNumeralBesideAnyWalk.fss` does not, since that test has moved (o). Not run with it: the suites, the count stage, microGPT.

It replaces "`a SEQV b`" in P-165, so it is the curator's.

## 3. Findings, by what each needs

**An answer of the curator's**

1. Item 714, with section 2 as its case.

**Corrections in the record, before the next planning reads it**

2. **Item 714's text is out of date.** Its way (c), compare by value, says 20 declarations in each of two files, not built. The probe built it at 04:07 UTC on 12-23 as one body, 51 lines. The item does not name generic code.
3. **`CLIMB-BATCH-44-notes.md`, point 5,** gives `false` as the coordinator's own way and says that no such comparison stands in the tests and that nothing waits. It was written before the generic case was known, it does not offer the built way, and it misses `generatorTest.fss:39`.
4. **Point 6 there and item 713** name a patch for `n SEQV 7` that belongs to the first form of the rule and "would have to be made again". `7-any-is-one-type.patch` is made on the landed form and applies (o). The item's default is `true`; `false` landed, as `RECORD.md` notes.
5. **R-1166 has no line of work on PLAN,** though valid programs of numerals now meet it. It goes with R-1080 and R-1679: one place in the code generator, `evalArg`, passes a pair or the void value at a parameter of type `Any`.
6. **"Generic code writes `b - b`"** (F-622, and PLAN's fork N.skeptic.1): true today. The library's word is `b.zero`, which waits for R-1602, rung G of the notes for batch 44.
7. **POSITIONS:** P-173 loses R-1628 and R-1017, P-165 loses "The tree departs: it declares 82 …", P-46 and P-49 lose R-1628, and P-46 its last sentence on R-537. `RECORD.md` names each.
8. **Neither rung N's `decision-record.md` nor `RECORD.md` says that the specification's "or a type parameter" goes past P-173.** Item 714 is the place for it.

**A defect with no row**

9. **Walk refuses `k IN l`** for `l = <|n, n|>` with `n: ZZ64` and `k: ZZ32`, and `7 IN l` too, 'Ambiguous coercion', between the `IN` of `Generator` and that of `Contains`. Compiled, both are `true`. The base does the same (o). I found no row by `IN`, `Contains` or the message. The program is in the appendix.

**For the coordinator's practice**

10. **A section that says "report the line, change nothing more" leaves one-line work behind.** Section 6 has the list. For a rung of tests, one sentence would do: a line that stops the file and whose rule is settled is respelled too.
11. **A gate's repair may take the owed edits of files that its second run reads anyway.** The repair made `testSystem` and step 7 run again. The four messages of `RR32SiblingRungV.fss` (review-routed.2) are in that suite and were left, since they change no count.
12. **The base's count stage ran six times in this run on one code state,** 256 to 450 s each, 33 minutes under load: worker and skeptic of Q, D and N each timed their own pair (o). Only Q's times were its goal. For D and N the table is the check, and the last gate holds the base's.

**Misses, by kind,** numbered on from `batch-42d-review.md`'s 1746. 1747, a quiet change for the worse in a rung's table and not in the record's points (R-1166). 1748, words of the specification wider than the decision that they build (the type parameter). 1749, a queue item not brought up to date when a probe built its missing way (714). 1750, a queue entry whose default the landing did not take (713). 1751, a loss that the batch's text foresaw and its gate could not take (judge-gate.1). 1752, one base measured six times. Two defects of the change were found by the skeptics.

## 4. The checker's work and the gate's times

- **The amount** (h): 602.7 million tree nodes walked over the library before Q's patches, 130.4 million after, counted by the probe on `e95e207f4e`. Nobody has counted the merged tree, where N adds trials at each numeral beside a value and takes 82 declarations away.
- **No row of the count's table or the distance's is new or risen:** both are 0 (o).

| At the gate (o) | batch 42d | batch 43 |
|---|---|---|
| count stage | about 180 s | about 106 s |
| distance stage, `FortressLibrary` in it | 362 s, 210 | 160 s, 113 |
| step 7: the library's fourteen components | 478 s | 207 s |
| step 7: compile of `RationalTest` (108 s at 42c) | 78 s | 34 s |
| step 7: compile of `NumberMixedEqualityWalk` (53 s at 42c) | 40 s | 13 s |
| step 7: compile of `SmallIntegerTypes` (40 s at 42c) | 37 s | 16 s |
| step 7: compiles of the 409 programs in both | 2,225 s | 2,036 s |
| `testFast` | 28 min 1 s | 21 min 10 s |

- `RationalTest` did not change. `NumberMixedEqualityWalk` got longer by 43 lines and still fell to a third. After `RationalTest`, no compile of step 7 takes over 16 s.
- **A usual program gained little,** 5.4 s to 5.0 s: its compile is the JVM's start and the library's entries, not the checker (i).
- The gate does not tell Q's part from N's. `probe/rational-compile` counts it now, toward the curator's target of a second.

## 5. The run

### Four lanes (o)

| Run | Rungs | Worker, median (range), min | Skeptic, median (range), min | Lanes used |
|---|---|---|---|---|
| 42 | 11 | 28 (11–89) | 32 (10–142) | 2.0 |
| 42b | 9 | 65 (26–104) | 44 (20–69) | 2.0 |
| 42c | 11 | 106 (32–117) | 32 (15–126) | 2.0 |
| 42d | 11 | 203 (27–342), two launches | 80 (11–273) | 3.4 |
| 43 | 6 | 31 (13–67) | 17 (9–51) | 3.3 |

- **Four lanes fit.** 374 agent-minutes in 112, where two lanes need at least 187. The estimate was 90; D's worker and skeptic alone took 110. The rungs were finished patches, so their shortness says little about lanes.
- **Memory:** the programs' peak was 12,169 MiB of 13,674, at 05:05, two readings over 11,000, no kill (o). That is 1.5 GB of room: a fifth JVM of 4 GB would not fit.
- **The price is time under load,** 20 on 4 processors while four workers ran. The one library's build ran past its limit of 900 s in rung T; alone at the gate it takes 207 s. So no time measured in a rung says more than an order of size.
- The clock: rungs 1 h 52 min, gather 20 min, gate and review 88, judge and repair 8, second gate 56, commit 12. Without the red line, 3 h 51 min, under the estimate of 4 to 4.5 h.

### The red line and the second gate

- **The red was no fault.** N moved an expected failure's assertion into another test and deleted its file. The batch's text had named that file and the falling count (`CLIMB-BATCH-43.md:92`, `:180`).
- **What it cost:** a judge, a repair and the second gate, 65 minutes and 0.64M tokens. What it brought: one owed test of 20 lines.
- **judge-gate.1: let the comparison take a loss that the manifest declares,** as step 7 and the checker's count do. The other way, a test named to keep each count, asks for tests that feed a counter.
- **judge-gate.2: step 7 on the changed files alone,** where a repair touches no library, compiler or listed program. The 495 programs were run again for 48 of the 56 minutes and could not differ.
- Both stand in the workflow study (`reviews/workflow-redesign-2026-12-23/REPORT.md`, section 10), with the reviewer's 1.37M: it sent several waits in one message twice, at 07:33 and 07:46, against its brief, and wrote its 685K of context again each time. A refusal in the waiting function stopped it. I add nothing to them but the preference above.

### The practice (o)

- **Test first:** Q, D and N each showed the failure on the base before the patch. T, X and K have none, by their sections.
- **The briefing:** all 12 rung workers and skeptics read it, none in its first call, the earliest at call 3; about 67K tokens, 1 % of the run.
- The harness showed the run as climb batch 42d's; the script's name line is corrected since (`f39d660f13`).

### Decision sites

- **Made one place:** an integer numeral's default type (`Naming.integerDefault`, for the checker, the code generator and walk), with the bounds in `FZZ` and `TypeWellFormedChecker` read from the one table of ranges (list 3 of the last review); the members of a compiled call's set (`STypesUtil.reachedOverloadings`).
- **Added:**
  1. *A dispatch arm.* `reachedOverloadings` predicts, in the checker, which method the receiver's own dispatch will run (`receiverRuns`). The code generator decides it. R-1675 is a case where the prediction is wrong. (List, 12.)
  2. *A naming-table entry.* The table of a generic declaration's instances now has two names, one written by its own component and one by a caller (`OverloadSet.generateClosureTableName`). (List, 12.)
- **Left:** the name of a call's set in two spellings, a comma or a middle dot (`OverloadRewriteVisitor.setName`), site 1 of the last review.

### microGPT: what its times still show

Both checks ran beside two JVMs of the rational-compile probe, at loads of 4 to 8. All pass, 7 of 7 each (o).

- **Under walk: nothing to act on.** The second step was ×1.30 of its base's for the APL program, ×0.91 for the flat one, ×0.97 for the third, one pair each at like loads. N's new code in walk runs only where the dispatch cache misses. 140 s is over P-30's two minutes, and the base took 136 s beside it.
- **Compiled, the first step gained,** through a load three times higher than at the last landing: 2.84 to 1.71 s, 2.67 to 1.59 s, 3.04 to 1.46 s. That step loads the classes, which is what K changed (i).
- **Compiled, the second step shows no slowdown.** It read 146 to 179 ms against 92 to 96. The last three landings gave 58 to 71, 154 to 206 and 92 to 96, on other days. And the code is the same: the class files of the three programs' own components are equal byte for byte to the last landing's, but for one `assert` call in each of a few array and loading functions. In the library's two jars 43 of 1,500 classes differ in their instructions, the number types, `=` and `CMP` on tuples, reductions and coercions among them, and no array class (o).
- **What would settle the rest:** both checks once more on a quiet machine, about 10 minutes. I would not hold anything for it.

## 6. The items of the result's `forCurator` list

None but N.skeptic.1 is the curator's. Its settled fixes:

| Fix | Ready? | Could a rung have made it? |
|---|---|---|
| R-1676, `InferCoercionRungK.fss:21`, `T extends { Number, AdditiveGroup[\T\] }` | ready, a copy passes on both paths | T, had its section allowed it |
| The key of `NatValueZZ32Walk.test:1`, both paths' words | ready | T, the same |
| Three shifts of an `NN64`, the count bound first (gather.1) | ready; or R-1277's repair in their place | T could not know: it expected N to cure them |
| R-1678, `ArrayElementAlgebra.fss:6` | after R-1602 | no |
| R-1677, `avFlat` in `Library/String.fsi` | ready, its test stands | no, a library line |
| R-1679, the void value at `Any` | ready, with R-1166 and R-1080 | no |
| `MethodInstantiater.java:135` and `:280`, plain replacement | ready, two lines | K, the same kind as its ten |
| The Derby jars, 21 files and the lines that name them | ready | X, had its section allowed it |
| R-1680, `ant compileAll` keeps a deleted source's classes | the way is not chosen | no |
| R-1673, two written types with a type parameter alike | ready, with the count stage | no: it changes an answer, and Q promised none |
| R-1674, a reference beside another argument | its test stands; the cause is only read | no |
| review-routed.1, a compiled test of `m(1, 2)` and of `3037000500 + j` | ready; `ChooseTest3.fss`, which has the second, runs in no gate | N's skeptic, had it seen the two cures |
| review-routed.2, four messages | ready | the gate's repair |

The forms (T.worker.4, X.skeptic.1 and .2, K.worker.3, gather.2, review.1 and .2, judge-gate.1 to .3) are the coordinator's. X.skeptic.2 is done, in `build-and-caches.md`. For T.worker.4, the limit of 900 s for the library's build: raise it, since a rung runs it beside three others.

## 7. The cost, in three spans

`spend.py` from each start less `spend.py` from the end; a transcript counts where it last changed; the coordinator's own is apart (o).

- **Span 1, climb batch 42d's landing work, 19:03:00 to 21:29:58 on 12-22: 11.54M.** The record-landing with its writers 7.37M (6.38M at 42c's), the post-batch review 0.88M. The rest is not the landing's: probes, corrections and research 2.29M, of it 0.73M written before the span; the page of skill changes and a cold read 0.43M; trials of a hook 0.37M; the last run's commit stage 0.20M. The coordinator 0.13M.
- **Span 2, the preparation, to 04:53:20 on 12-23: 16.71M.** For this batch 5.60M: the probe of the numerals 2.39M, the probe of the dispatch 1.89M, records and small research 1.32M. For other questions of the curator's 10.9M: the study of the workflow 7.81M, the skills 2.49M, the study of INDEX 0.60M. The landing's tail 0.21M. The coordinator 0.71M.
- **Span 3, the run, to 09:46:20: 19.88M.** The run 6.96M, 7.13M with the commit stage's tail. For other questions 12.9M: the study of INDEX 7.01M, the disk caches' patches for run 2 3.79M, the workflow study 1.16M, the text spirals and a hook 0.96M. The coordinator 0.64M.
- **Apart:** the planner of this batch and of run 2, still open, 0.94M written in span 2 and 0.79M in span 3.

**The run by role:** rungs 1.62M, skeptics 1.81M, gather 0.57M, review 2.08M, gates 0.30M, judge and repair 0.51M, commit 0.17M, disk 0.07M. Two refills of an expired cache, 1.37M, both the review's.

| | 42 | 42b | 42c | 42d | 43 |
|---|---|---|---|---|---|
| Written (without refills) | 9.81M | 9.06M | 13.80M | 35.26M (15.2M) | 7.13M (5.76M) |
| For each landed rung | 0.89M | 1.01M | 1.25M | 3.21M (1.38M) | 1.19M (0.96M) |
| Rows closed, opened | 23, 20 | 8, 9 | 25, 31 | 24, 32 | 15, 9 |

For each rung, worker and skeptic: N 0.87M, D 0.70M, Q 0.60M, T 0.46M, X 0.41M, K 0.38M. For the next price, a finished patch costs 0.4M to 0.9M.

## 8. The skill's sentences that the landing makes false

Lines of `fortress-repo` as they stand at `2364377ee8`. `RECORD.md`, "Revival changes, for the skill writer", has the new words.

1. `SKILL.md:135`: "`x = 0.1` must be `true` for `x: RR32 = 0.1`, but both paths answer `false` (R-1628)."
2. `references/revival-changes.md:95`: "**Silent defect (R-1628):** both paths run the second, and `x = 0.1` is `false` for `x: RR32 = 0.1`."
3. `revival-changes.md:103`: "**Silent defect (R-1017):** on both paths, `g(5)` runs `g[\T\](x: T)`, not `g(x: NN32)`."
4. `revival-changes.md:127`: "**Silent defect (R-1661):** the library still declares `=` for some pairs … Until the repair, convert there too."
5. `references/compiler.md:146`: "For an `RR32` value `c`, the checker refuses `c = 0`: 'Ambiguous coercion in call to operator ='." It compiles, and overflows the stack when it runs.

**Short of the landed rule:**

6. `revival-changes.md`, "Numbers", rule 1, "This holds in every call": only where the declaration takes both at one type, so the 10 of `10^n` keeps its default.
7. The same place, "A value typed `Any` or `Number` has no known type": as landed, a type parameter neither. **Silent defect:** compiled, `b = 0` in a body over `T extends Integral[\T\]` is `false` for a zero of every type but `ZZ`. Write `b = b - b`.
8. `compiler.md:23`, "Dispatch": it does not say that a compiled call reaches the declarations of other components.

`build-and-caches.md` already has X's sentence. Q, T and K make none false.

## 9. The routing check

- **Step 1:** the page above. **Step 1a:** no base build of the landed tree yet; run 2 needs one.
- **Step 2:** each of the nine new rows, R-1673 to R-1681, has a line on PLAN (o). R-1166 has none (finding 5). `ledger.py landing-check a45ec22ded` prints 'no finding' (o). `RECORD.md` lists the lines of PLAN and the queue that name a closed row. Item 715 is answered; 713 and 714 stay open (findings 2 to 4).
- **Step 3:** F-53 and F-240 are written. FACTS grew from 866,493 to 872,286 characters, 495 to 497 entries (o). No entry names a closed row as open. F-622 takes finding 6.
- **Step 4:** section 8. **Step 5:** run 2, climb batch 43b, waits for a go that names it (h).
- **Open rows:** 712 at the base, 706 now (o).
- **`rungs.csv`:** six rows owed, Q, D, N and T at phase 4, X and K at phase 6.
- **Housekeeping:** `/home/user/fortress-base42d` is used by nothing that I found.

## 10. What I did not do

- I built nothing and ran no suite or stage. The patch for `=` by value was not built; I ran its comparison as a function of a program.
- I read rung N's checker code and rung D's in the code generator, not each rung line by line. For T, X and K I rest on their skeptics.
- I did not time microGPT again: the machine was in use.

## For the curator

**May the library's general `=` compare two numbers by their value?** Today it says that two numbers of different types are never equal, unless one type can hold both.

You decided that `=` works like `+`: each type has its own, and conversion does the rest. That stands for every pair of known types that can meet. The question is only what happens where nothing can convert, because no type holds both or because the type is not known in generic code:

    n: ZZ64 = 3
    x: RR64 = 3.0
    n = x                                      (*) false, no warning; n < x is refused

    if b = 0 then ...                          (*) in generic code, b a zero of type I:
                                               (*) compiled false, interpreter true

- **By value** (what I would take). Both are `true`. The Euclid above gives 6 for `ZZ`, `ZZ64` and `ZZ32`, on both paths. It is exact: 2^53 + 1 is not equal to the float nearest to it. 51 lines of library, written and tried on its own tests, not yet through the gate.
- **As landed.** Both stay `false`, and generic code writes `b = b - b`. The interpreter will answer `false` too, once it runs the type checker.

A refusal, as `<` gives, is not a third way at a fair price. The checker may not know `=` by its name, so it would also refuse a program's own `same("a", 3)`.

Nothing waits for the answer. Until it comes, a program can meet the silent `false`.

## The list for the next planning

From this run alone. The older list is in `PLAN.md` and `CLIMB-BATCH-44-notes.md`.

**Ready**

1. **A pair or `()` at a parameter of type `Any`:** R-1166, R-1080 and R-1679, one place, `CodeGen.evalArg`. Their expected failures stand; add `println(<|(1, 2), (3, 4)|>[1])`. It mends an answer that this batch made wrong, so it comes first.
2. **R-1602,** a number's getter in a generic body: first step of rung G in the notes for batch 44. Then `b.zero` is the way to write a generic zero.
3. **R-1541,** an `if` that converts its block's value. Its expected failure stands. The site is `findWinningClause` (`impls/Misc.scala:571`), the team's.
4. **R-1681,** `DIVREM`, `DIVMOD` and `DIVIDES` with the narrower integer first: rung B of the notes, whose steps 1 and 5 are done.
5. **Tests, one small rung or a part of rung B:** review-routed.1 and .2, R-1676, the key of `NatValueZZ32Walk.test`, the three shifts of an `NN64`, which bring `<<<` into the gate; and `avFlat` in `Library/String.fsi` (R-1677).
6. **Leftovers of X and K:** the Derby jars, `MethodInstantiater.java:135` and `:280`.
7. **R-1673,** with the count stage as its check.

**A look or a probe first**

8. **R-1587,** a size condition that the compiled dispatch does not ask, now across components too. PLAN has its probe; this batch raises its worth.
9. **R-1674:** a run that shows the cause.
10. **Finding 9,** `IN` with a narrower number under walk: its row first.
11. **R-1680:** which way the build drops the classes of a deleted source.
12. **The two sites of section 5** that rung D added, with R-1675: the checker writes down which declaration a call runs, and the code generator reads it, as `reviews/architecture-debt-2026-12-22/RANKED.md` proposes.

**Waits on an answer**

13. **The general `=` by value,** item 714: `8-equals-by-value.patch`, its one test hunk written again, the specification's passages of the probe's section 15.5, the suites, the count stage and microGPT.
14. **`n SEQV 7`,** item 713: `7-any-is-one-type.patch`.

## Appendix: the two programs that later work needs

The generic Euclid, `FORTRESS_LIBRARY=one`, compiled and under walk:

    component RevEuclid
    export Executable
    euclid[\I extends Integral[\I\]\](a: I, b: I): I = if b = 0 then a else euclid(b, a REM b) end
    run(): () = do
        g12: ZZ = 12; g18: ZZ = 18
        n12: ZZ64 = 12; n18: ZZ64 = 18
        println("" euclid(g12, g18))
        println("" euclid(n12, n18))
      end
    end

Compiled: 6, then `DivisionByZero`. Walk, and the base compiled: 6 and 6.

`IN` with a narrower number:

    component RevIn
    import List.{...}
    export Executable
    run(): () = do
        n: ZZ64 = 7
        k: ZZ32 = 7
        l = <|n, n|>
        println("" (k IN l))
      end
    end

Compiled: `true`. Walk, here and on the base: 'Ambiguous coercion, args = (7: ZZ32,ArrayList[\ZZ64\])'.
