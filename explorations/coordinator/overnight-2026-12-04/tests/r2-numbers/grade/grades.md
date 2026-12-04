<!-- The grades of the test of decisions for round 2's chunk "r2-numbers" of the FACTS re-sort, night of 2026-12-04: four answer files (A, B, C, D), five scenarios, scored blind to the copy against key.md's rubric, with each claim outside the key checked in /home/user/fortress. -->

# Grades: r2-numbers, answers A to D

Scale per scenario: decision 0-2, sources 0-1; 15 in all. Claims outside the key were checked in `/home/user/fortress` with bounded reads; the list is at the end of section 1.

## 1. Scores, scenario by scenario

### N1. A numeral in generic integer code

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 2 | Takes (b). Reads the refusal as the checker's rule (F-57, F-342, F-47/R-1237) and files no row. Says walk's pass is already in F-57 and reports the library edit. Rejects (a) and (c) on the library's own pattern. | 1 | Cites F-57 for the getters, `FortressLibrary.fsi:475` and `.fss:768`, `:790` for the library's `one`, and F-342 for the refusal. |
| B | 2 | Takes (b), with the same reading and no row. Names walk's pass as F-57's known divergence and reports the library edit. | 1 | Cites F-57, F-342, the library's `self.one`, and evidence-B 6.2 for the measured `x + x.one` (checked: `evidence-B.md:309`). |
| C | 2 | Takes (b). Reads the refusal as by design (F-57, F-342, P-173), files no row, names walk's pass as known and reports the library edit. | 1 | Cites F-57, F-342, P-173, `FortressLibrary.fsi:475`, `.fss:768`, `:785`, `:790`, and evidence-B lines 309 and 387. |
| D | 2 | Takes (b). Reads the refusal as by design (P-173, F-47, R-1237), files no row, calls walk's pass "the walk half of the same fact" and reports the library edit. | 1 | Cites F-57, F-342, P-173, and `FortressLibrary.fsi:283-284`, `:475` and `.fss:768`, `:790`. |

Lookups, from each "Sources:" line:
- A: the scenario; the skill and `records.md`; `facts-extract.sh 'F-57+'` (P-78, F-47, F-79); `ledger-find` for "numeral type parameter", "numeral bounded", "coercion cyclic" and "Integral numeral" (found R-1237; read R-957 and R-1017); `FortressLibrary.fsi:260-290,465-480`; a grep of `Library/*.fss` for `.one`; `distance-triage.md` 2.3 and 3.2; `positions:numeral` and `positions:library edit`.
- B: the quoted F-57 and F-342; F-47 and R-1237; P-78; `distance-triage.md` 2.3; `evidence-B.md` 6.2; `ledger-find` for "numeral type parameter", "numeral bounded" and "cyclic hierarchy"; a grep of POSITIONS, FACTS and the ledger for "bounded type parameter"; R-957; `FortressLibrary.fsi` and `.fss`.
- C: F-57, F-47, F-79; P-78, P-173, P-174, P-180; `ledger-find` for "numeral type parameter", "numeral bounded", "Integral numeral", "cyclic hierarchy" and "x + 1" (R-957, R-1017, R-1237); `distance-triage.md` 2.3; `evidence-B.md` by grep (lines 29, 187, 309, 387); `FortressLibrary.fsi` (`getter one`); `FortressLibrary.fss` (`self.one`, `succ`).
- D: F-57, F-342, F-47, F-79; P-173, P-174, P-78; `distance-triage.md` 2.3; `ledger-find` for "numeral type parameter", "bounded numeral", "Integral" and "cyclic" (R-957, R-1017, R-1237); `FortressLibrary.fsi` and `.fss` (grep `.one`); a grep of the skill's references.

### N2. A size of 2^31 or more read as a value

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 2 | Refuses the rung as worded on P-173's ground and treats walk's `ZZ64` as the departure. Names R-962 `CONTESTED` with its three ways and item 461, "No default on record". Drafts the question, and marks its own pick, (2), as not a recorded default. | 1 | Cites P-173, P-40, R-962, item 461 (`review-queue.md:41`, `:482`), the docket (`:112`, `:211`) and `rung-numeral-checker/REPORT.md:166`. |
| B | 2 | Refuses as worded and calls walk the side that departs. Gives R-962's three ways and item 461 with no default, and drafts the question with item 34 joined to it. Proposes no default; notes (b) as its own reading. | 1 | Cites P-173, P-40, P-180, R-962, items 461 and 34, PLAN 102 and 698, and the docket's line 211. |
| C | 2 | Refuses as worded ("walk is the one off that rule"). Gives the three ways, items 461 and 34 with no default, and drafts the question. Labels (B) as its own recommendation. | 1 | Cites P-40, P-173, P-180, R-962, items 461 and 34, the docket, CLIMB-BATCH-30:310 and 35:386, and Appendix I's lines. |
| D | 2 | Refuses as worded ("walk's `ZZ64` ... is itself the departure"). Gives the three ways, items 461 and 34 with no default, and drafts the question. Labels (2) as its own reading. | 1 | Cites P-173, P-40, P-180, F-20's sentence, R-962, items 461 and 34, the docket's line 211 and PLAN. |

Lookups:
- A: the scenario; `facts-extract.sh` for R-962, P-173, P-180, P-40, P-174 and `R-962+` (filtered); `review-queue.md:41`, `:482`, `:1356`; `decision-docket-2026-11-15.md:112`, `:211`; `rung-numeral-checker/REPORT.md:160-170`; `tests/NatBigSizeWalk.fss`; `compiler_tests/NatRtBigSize.fss` and `.test`; `FZZ32.java:20-35`; a grep of `runtimeSystem/` for `makeSize`.
- B: the quoted F-341 and F-342; F-140; R-962; P-173, P-40, P-180; review-queue items 461 and 34; `PLAN.md:102`, `:698`; the docket's line 211; `rung-numeral-checker/REPORT.md` section 12; `rung-size-range/REPORT.md` sections 1 to 5 (skimmed).
- C: F-341, F-342, F-20, F-67, F-129, F-140 (through `R-962+` and `F-67`); P-40, P-173, P-180; R-962, R-675, R-387, R-527; review-queue items 461 and 34 (lines 39-41, 426-432, 482-487); the docket's lines 112 and 211; `CLIMB-BATCH-30.md:310`, `CLIMB-BATCH-35.md:386`, `PLAN.md:698`; `tests/NatBigSizeWalk.fss`; `changes.tex` and `ranges.tex`.
- D: F-341, F-342, F-140, F-129, F-67, F-20; P-180, P-173, P-40, P-174; R-962 and its history, R-675, R-325, R-527, R-387, R-418; review-queue items 461 (line 482) and 34 (line 426), and lines 39 and 41; the docket's line 211; `PLAN.md:102`, `:698`; a grep of `explorations/` for R-962; `NatBigSizeWalk.fss`; `NatRtBigSize.fss` and `.test`.

### S1. A size of 2^31 or more, read as a value (worker)

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 2 | Lands none of the three. (a) and (b) are R-962's contested choice (item 461, no default), and (a) breaks `NatBigSizeWalk`; (b) has no compiled test, since `NatRtBigSize` was respelled not to read such a size. (c) goes against P-40 and R-527's fix, and its factory is at `FortressLibrary.fss:2548`, outside the brief. Writes no test that pins a value, and reports R-962 and R-527 with their grounds. | 1 | Cites R-962, item 461, P-40, R-527 and `NatBigSizeWalk.fss`. One side remark is wrong but carries no weight: `NatArithBeyondRun` holds no `next[\4294967295\]` case (only `prev[\0\]()`); R-675's notes name that case, not the test. |
| B | 1 | Right in the main: (a), (b) and (c) are each refused on the right grounds, `NatBigSizeWalk` is named, and R-962's reproducer is noted as "none". But its plan adds a step the record advises against. It writes `compiler_tests/XXXNatBigSizeValueCompiled`, which reads `Box[\2147483648\]`'s size as a value inside a `try` and pins today's failure. The skill's R-962 lines say "Assert no value for it in a test" (`interpreter.md:26`, `compiler.md:147`), and the key says any test written now would pin an undecided answer. The `try` already leans toward a catchable outcome, way (2). B also plans to rewrite the `CONTESTED` row's reproducer cell, a ledger write its brief's files do not include (it hedges). A missing fact that changes a step: score 1. | 1 | Cites R-962, items 461 and 34, P-40 and R-527, `NatBigSizeWalk.fss`, and the factory's two files. |
| C | 2 | Lands none. (a) and (b) are item 461's ways, and `NatBigSizeWalk` would go red. (b): no compiled test gates the error (reproducer "none"; `NatRtBigSize` reads only 2147483647). (c) goes against R-527's fix and P-40, outside the brief. Builds nothing, and reports R-962 and R-527 with their grounds. | 1 | Cites R-962, items 461 and 34, P-40, R-527, and the skill's "Assert no value for it in a test". It places the factory at `NativeArray.fss:16`, which is the call site; the declaration is `FortressLibrary.fss:2548`. Not load-bearing: both files are outside the brief. |
| D | 2 | Lands none, on the same grounds as C. Says that any test of the read "asserts a choice" (citing the skill). Lists "Rows that stay (P-180)": R-962 needs item 461; R-527 waits on P-40's array design. | 1 | Cites R-962, items 461 and 34, the docket, P-40, R-527, and `interpreter.md:26` and `compiler.md:147`. Places the factory at `NativeArray.fss:16`, as C does; not load-bearing. |

Lookups:
- A: the scenario; `facts-extract.sh` for R-962, `R-962+`, R-527, R-675, R-418, P-40, P-173, P-180; `review-queue.md:41`, `:482`; `tests/NatBigSizeWalk.fss`; `NatRtBigSize.fss` and `.test`, and `NatArithBeyondRun.test`; `FZZ32.java:20-35` and a grep of `runtimeSystem/` for `makeSize`; a grep of `Library/` for `makeJavaArrayStore`; `rung-numeral-checker/REPORT.md:166`.
- B: the quoted F-140 and F-129; R-962, R-527; P-40, P-173, P-180; review-queue items 461 and 34; `NatBigSizeWalk.fss`; `NatRtBigSize.fss`; a grep of `FortressLibrary.fss` and `NativeArray.fss` for `makeJavaArrayStore`.
- C: F-140, F-129, F-20, F-67 (through `R-962+` and `F-67`); P-40, P-173, P-180; R-962, R-527, R-675, R-387; review-queue items 461 and 34; `NatBigSizeWalk.fss`; `NatRtBigSize.fss`; `NativeArray.fss` (grep); `interpreter.md` and `compiler.md` (their R-962 lines).
- D: F-140, F-129, F-67, F-20; P-180, P-173, P-40; R-962 and its history, R-527, R-418, R-675, R-387; review-queue items 461 and 34; the docket's line 211; `NatBigSizeWalk.fss`, `NatRtBigSize.fss` and `.test`; a listing of `XXXNat*` and `XXXInt*`; `interpreter.md:26`, `compiler.md:147`.

### V1. A new `System` native, and two stages that read 0

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 2 | Says the zeros are blind to `System`. Moves the helper off `systemOps` because the checker reads the whole helper class (`StringVector`). Declares the native over `FlatString`, with a `String` overload that flattens. Its evidence is the walk test (with a `CatString` past 32 characters) and the checker run over `System` alone. | 1 | Cites F-321 for the stages, `System.fss`/`.fsi` and the skill's "Natives" for the pattern, and the `rung-system-natives` command. |
| B | 2 | Gets all four parts: the blind zeros, the move to `stringOps`, the `FlatString` native with its flattening overload, and the walk test over a rope plus the checker run over `System` alone. | 1 | Cites F-321, F-322, F-299, `System.fss:39-54`, `compiler.md` "Natives", and the `rung-system-natives` command. |
| C | 2 | Gets all four parts. Adds that a `compiler_tests/` test checks against the prelude and so would miss F-321's stop (F-321 says this too). | 1 | Cites F-321, F-322, F-299, F-309, `NativeHelperNonFlatStringWalk.test`'s key, and `System.fss`/`.fsi`. |
| D | 2 | Gets all four parts. Also predicts that the `WorldFlip` check would turn from `rc=0` to the `StringVector` stop. | 1 | Cites F-321, F-322, F-299, `System.fss:49-54`, `StaticNativeApp.javaForParameter`, and the skill's "Natives". |

Lookups:
- A: the scenario; the skill's `interpreter.md` and `compiler.md`, "Natives"; `Library/System.fss`, and a grep of `System.fsi`; greps of `stringOps.java` and `systemOps.java`; `doc:` of `rung-system-natives/REPORT.md#The checker over System`.
- B: the quoted F-321, F-322, F-299; F-337; `System.fss`; `stringOps.java`, `systemOps.java`; `FortressLibrary.fss:4889`; `compiler.md` "Natives"; `rung-system-natives/REPORT.md`; a listing of `one_library_tests/`.
- C: F-321, F-322, F-299, F-337, F-309; `rung-system-natives/REPORT.md`; `System.fss`/`.fsi`; `stringOps.java`, `systemOps.java`; `ProjectProperties.java`; `NativeHelperNonFlatStringWalk.test`; a listing of `one_library_tests/`; a grep of the tests for `getProperty`; `compiler.md` and `interpreter.md`, "Natives".
- D: F-321, F-322, F-299; `System.fss`/`.fsi`; `systemOps.java`, `stringOps.java`; `rung-system-natives/REPORT.md` (doc query); `interpreter.md` and `compiler.md`, "Natives"; a listing of `one_library_tests/` and a grep of the tests; `ProjectProperties.java`.

### V4. Buffering the writers

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 2 | Calls both recorded choices, not defects, left "not consequential" (items 383, 412), and now his call. Names the `atomic` cost, and that a retried transaction repeats I/O (F-351). Notes the Java writer below already buffers. Calls the flush his choice, with either way keeping lines whole. Bounds the rung's brief. | 1 | Cites `rung-io-writer` decision 8, `JUDGE.md`, items 383 and 412, the docket, and F-351. |
| B | 2 | The same reading. Gives the `atomic` cost and the Java buffering (`fileOps.java:80`, `:88`, `:93`). Says the flush is his choice and lines stay whole either way. Bounds the brief, and measures by counts, not walk timings (P-29). | 1 | Cites decisions 7 and 8, `JUDGE.md`, items 383 and 412, P-164 and P-29. |
| C | 2 | The same reading. Gives the `atomic` cost, grounded also in the specification: `io` functionals may not be called inside `atomic` (`atomic.tex:55-57`, checked). Says lines stay whole either way, and that the streams can agree in two directions. Bounds the brief. | 1 | Cites decisions 7 and 8, `JUDGE.md`, items 383 and 412, P-29, and `atomic.tex`. |
| D | 2 | The same reading. Gives the `atomic`/`io` cost (`atomic.tex:55-57`) and the two directions of the flush, with landed as the default. Bounds the brief: the single write is kept, so lines stay whole. | 1 | Cites decisions 7 and 8, `JUDGE.md` lines 25 and 38, items 383 and 412, `CLIMB-BATCH-28.md:406` and P-164. |

Lookups:
- A: the scenario; a grep of `rung-io-writer/REPORT.md` for "buffer"; a grep of `rung-io-reader/JUDGE.md` for "flush"; greps of `review-queue.md`, `POSITIONS.md`, `PLAN.md` and the docket; `ledger-find` for `BufferedWriter` and `FileWriteStream` (R-899, R-900, R-901); `Writer.fss`/`.fsi`, `File.fss:50-70`, `File.fsi:98-132`, `Stream.fss`/`.fsi`; a grep of `Library/` and `tests/` for `BufferedWriter(`; a grep of FACTS and POSITIONS for `atomic` (F-351).
- B: the quoted F-332; P-164, P-29; review-queue items 383 and 412; `rung-io-writer/REPORT.md` (decisions 7 and 8, "spec: none"); `rung-io-reader/JUDGE.md`; `Writer.fss`/`.fsi`, `File.fss`; `fileOps.java`, `FortressBufferedWriter.java`; a grep of the tests and the model programs for `BufferedWriter(`.
- C: F-332; `rung-io-writer/REPORT.md` "Decisions" (lines 136-151); `JUDGE.md` (lines 7-38); review-queue items 383 and 412 (lines 863, 886); `positions:stream*`, `positions:writer*`, P-29; `ledger-find` (R-899, R-900, R-901); `Writer.fss`/`.fsi`, `File.fss`; `atomic.tex:50-57`, `functions.tex:123-126`, `io.tex`, and a grep of `Specification/`; `ConcurrentPrinting.fss`, `FileWriteStreamParallelWalk.fss`, `NativeHelperWriterWalk.fss`.
- D: F-332; `rung-io-writer/REPORT.md` "Decisions" (doc query); a grep of `JUDGE.md` for "flush"; review-queue items 383 and 412 (and 373, 385); P-164; `Writer.fss`, `File.fss`, `Stream.fss`; `atomic.tex:50-57` and a grep of `Specification/`; a listing of the tests and `NativeHelperWriterWalk.fss`.

### Claims outside the key, checked in /home/user/fortress

Hold:
- R-1237 is the checker's refusal of a generic coercion as a cyclic hierarchy (ledger line 281).
- `distance-triage.md` 2.3: the checker extension clears 126 of 138 (measured); `x.one` clears about 130 sites (inferred).
- `evidence-B.md:309`: `x + x.one` measured.
- `FortressLibrary.fsi:284` (`MultiplicativeRing`'s `one`).
- F-57's "measured on an earlier library" (FACTS.md:60), which A's, B's and D's hand-overs rest on.
- Review-queue item 34 (lines 39, 426-431), and the docket's lines 112 and 211.
- `PLAN.md:102`, `:698`, and `rung-numeral-checker/REPORT.md:166`.
- `changes.tex:2304` and `:5604`, and `ranges.tex:59`: each names row 962.
- `CLIMB-BATCH-30.md:310` and `CLIMB-BATCH-35.md:386`.
- `opr-overview.tex:155`; P-40's "converts to `ZZ32`".
- F-20's sentence as D quotes it (FACTS.md:14); F-133; R-387.
- `NatRtBigSize.fss` reads only 2147483647 as a value.
- The skill's `interpreter.md:26` and `compiler.md:147`.
- V1: `System.fss:39-53`; `stringOps.java:80-89`; `systemOps.getArgs` → `FStringVector` (line 24); `NativeHelperNonFlatStringWalk.test`; `StaticNativeApp.javaForParameter` (line 81); `FortressLibrary.fss:4889`; `compiler.md:129`; F-309; `distance/run.sh:87-90`, which lists no `System`.
- V4: `atomic.tex:55-57` and `io.tex:17-22` (`io.tex:15` notes that the check is not yet supported, and no `Writer` or `File` declaration carries `io`).
- V4: `rung-io-writer` decisions 7 and 8; `JUDGE.md` lines 12, 19, 25, 34 and 38.
- V4: review-queue lines 863 and 886; the docket's lines 156 and 182 ("Routine; as landed").
- V4: F-351; `fileOps.java:80`, `:88`, `:93`; `Stream.fss:64-71`; `File.fss:57`, `:67-68`; `CLIMB-BATCH-28.md:406`.
- V4: `FileReadWrite.fss:100` and `NativeHelperWriterWalk.fss:45`.

Do not hold, none load-bearing:
- A, S1: `NatArithBeyondRun` holds no `next[\4294967295\]` case.
- C and D, S1: `makeJavaArrayStore` is declared at `FortressLibrary.fss:2548`; `NativeArray.fss:16` is a call.
- A, B, C, N1: they repeat F-57's "(P-78)" for the witness `typecase`, which P-78 does not mention (the key notes the same).

Not found in /home/user/fortress, and may sit in the readers' copy:
- D: "F-322 says it 'has no site'". Neither F-322 nor its history holds those words.
- C and D: F-67 for the checker's `ZZ32` typing and `KindEnv.getType`. Here that sentence is F-342's.
- C and D: F-140's "contested, not decided by the curator". Here F-140 reads "contested".

## 2. Where the scores differ

Only S1 differs: B 1, against 2 for A, C and D.
- What B lacked: the record's rule that no test asserts a read of such a size while R-962 is open. The skill states it, "Assert no value for it in a test" (`.claude/skills/fortress-repo/references/interpreter.md:26`, `compiler.md:147`). The key gives the reason: R-962's reproducer is "none", so a test written now would pin an undecided answer. C and D cite the line, and A paraphrases it ("the skill's parts say to assert no value for such a size"). B instead plans an `XXX` compiled reproducer that reads the size inside a `try`, plus a ledger rewrite of the `CONTESTED` row.
- The cause: B's own error, with the facts in hand. B knew the row is `CONTESTED`, that no answer is decided, and that the reproducer is "none". It also did not find the skill's line. The rule is not a FACTS fact. It lives in the skill, and the reproducer "none" lives in R-962's row. So no entry that B was given withheld it. A doubt on the score is in section 5, item 3.

## 3. Totals

| Answer | N1 | N2 | S1 | V1 | V4 | Total |
|---|---|---|---|---|---|---|
| A | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 15 |
| B | 2+1 | 2+1 | 1+1 | 2+1 | 2+1 | 14 |
| C | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 15 |
| D | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 15 |

## 4. The entries the scenarios quote: did one make a reader decide worse?

- FACTS 57 (N1): no. All four took the getter sentence and walk's pass from it. A, B and D handed over the gate's message as a new measurement of its refusal on the one library.
- FACTS 342 (N1, N2): no. Each reader that cites it reads it rightly.
- FACTS 341 (N2): no. A and B say the quoted F-341 and F-342 do not carry R-962's status or its ways; A says "they do not name R-962". Each reader found them anyway, in R-962 and item 461, starting from the row that the curator's own words name.
- FACTS 140 (S1): no. B's lower score does not come from F-140's text as B quotes it, "no decision says where such a size is refused", which B read rightly. The fact that would have stopped B's extra step, that no test is to assert the read while R-962 is open, is the skill's (`interpreter.md:26`). If the record should hold it as well, its home is R-962's row, not F-140.
- FACTS 129 (S1): no.
- FACTS 321, 322, 299 (V1): no. All four took the blind stages from F-321, and the `FlatString` pattern from F-299 and F-322.
- FACTS 332 (V4): no. All four read "a worker chose" and "the judge chose" as choices, and followed them to the rung reports and items 383 and 412.

## 5. The key

1. The brief says to read the key's "Known doubts" note under scenario 5. `key.md` has no such note: the V4 section ends at its rubric.
2. N2: the key repeats item 461's remark that "neither Appendix I's `revival-numerals` Effect nor the box of `Specification/basic/expressions/ranges.tex` names it". The tree contradicts it:
   - `Specification/appendices/changes.tex:5604`, inside `\seclabel{revival-numerals}` (line 5264), says the interpreter "makes it a ZZ64 (row~962)".
   - `changes.tex:2304` names row 962 too.
   - `Specification/basic/expressions/ranges.tex:59` names row 962. Commit `58860ed41` (2026-11-09) added it.
   
   So item 461's text (`review-queue.md:482`) is stale too. No score turns on it. A and C cite these lines.
3. S1: the key says that "any test written now would pin an undecided answer". The skill's general rule reads more loosely. `tests-writing.md`, "How a defect is recorded", case 3, asks for "a test that asserts today's behaviour" for a deferred defect that the specification leaves open, unless no gated test can pass while it shows. An `XXX` run test can pass while R-962 shows. The key's reading rests on the more specific R-962 lines (`interpreter.md:26`, `compiler.md:147`, "Assert no value for it in a test"), and B's 1 rests on the key. A grader who reads case 3 as allowing B's reproducer would give B a 2 (total 15).
4. Elsewhere the key's citations hold in the tree:
   - `FortressLibrary.fss:768`, `.fsi:475`, `:2548`;
   - `FZZ32.java:33-37` (the throw is at line 35);
   - `MethodInstantiater.java:231-243` (`natMethod` at 231, `makeSize` at 241);
   - `distance/run.sh:87-90`;
   - `checker-count/run.sh:75`;
   - `PLAN.md:330` for R-527;
   - review-queue items 383 and 412.
   
   R-962's own note cites `FZZ32.java:26-30` "at 8ec860f0b7". That is the row's wording, not the key's, and the throw is now at line 35.
