<!-- The record-landing checker's verdict on climb batch 42b's first round: each change of owed.md, and each line of the writers' "Not in owed.md", passed or failed by coverage, fidelity, form, subject, direction and routing, with each failure's passage, source and correction. -->

# The check of climb batch 42b's record-landing, round 1

Read: `owed.md`, the two writers' reports, `record.apply`, `rows.rewrite`, `cut-only.txt`, `mech-1.md`, and the worktree's changes (`git diff 2e2334a29 -- explorations/`, PLAN-history's words left to `plan-moves.py`), each changed entry read whole with `facts-extract.sh` in the worktree. The entries of weight none whose only change was a citation's (a test's folder or a line) were read for form and direction, by their whole text where they changed in meaning (F-53, F-130, F-240, F-306, F-313, F-521) and otherwise by a scan for skill names, status words, history words and row statuses; subject does not apply to a citation's change. Every test name in the entries that the round rewrote was checked against `git ls-files` by M1's rule (a bare name reads in the last folder named before it): none stands in the wrong folder.

## The pass on each entry

- **C1** F-37: pass.
- **C2** F-38: pass.
- **C3** F-53: pass; its gate figures unchanged by the round.
- **C4** F-67, with F-48: pass. F-67's pointer "F-48 gives the kinds of static argument that the checker compares ..." keeps by question 1; F-48's added clause "so two instantiations that differ only in a `bool` argument pass the checker and stop in code generation (R-406, `compiler_tests/XXXBoolExtendsTwice`)" keeps by question 2, its ground R-406's claim and reproducer.
- **C5** F-71, **C6** F-73, **C7** F-75, **C8** F-119: pass.
- **C9** F-122: pass ("moved there" cut).
- **C10** F-130, **C11** F-134, **C12** F-136, **C13** F-181, **C14** F-226, **C15** F-233: pass.
- **C16** F-240: pass; its figures unchanged.
- **C17** F-255, **C18** F-256, **C19** F-264, **C20** F-277, **C21** F-282, **C22** F-297, **C23** F-306, **C24** F-313: pass.
- **C25** F-320: pass; the three `XXXLocalFunction*Compiled` stand in `compiler_tests/`.
- **C26** F-325, **C27** F-333, **C28** F-347, **C29** F-351: pass.

### C30, F-354: fail

- **subject.** The round widened the opening to three claims: "Two cold compiles of one source by one build of the compiler give the same class files ..., two runs of one compiled program stamp the same classes, and a comparison of the class files of two builds is the byte oracle that a behaviour-preserving change of the compiler changed no class." The body (12,224 characters) answers questions that change apart: one build's reproducibility (orders, counters, names without folders, the place order and its ties); the loader's stamped classes and their counts by class-file version (894, 887, 918; F-521's and F-536's subject); and the equality of two builds of different code, K1's 243 jars at `2350a5d511` and `dd28658a3a`, with its limit when one build compiles another tree's library (31 of 243 jars). The entries writer's own "Decisions not taken" names four subjects that change apart and keeps one entry; the rule fails such an entry whatever `owed.md` judged ("one subject otherwise"). Source: `record.md`, "What an entry is", the split rule; the entries report, "Decisions not taken", F-354.
- Correction: split with `record.py split`. F-354 keeps one build's reproducibility and the loader's (its opening as before the round: "Two cold compiles of one source by one build of the compiler give the same class files, whatever else their JVMs compiled and wherever the source sits, and two runs of one compiled program stamp the same classes"). A new entry takes the byte oracle across builds, opening such as "Two builds of different code, each compiling cold its own tree, give the same class files, entry by entry, where the change preserves behaviour: the byte oracle", with: R-996's 32 of 590 classes before the orders' fix (probe Y); K1's comparison (243 jars, 25,548 classes, 0 differing) and its sources; the limit of a build compiling another tree's library (31 of 243 jars, `List$minSize`, `CompilerLibrary$NN32_MAX`, cause not looked for); the rule of work on each side, kept until a skill states it (C171); and "a consolidation is checked by that comparison". Repoint F-561's "(F-354)" in its Evidence to the new entry.

- **C31** F-356: pass.
- **C32** F-366: pass. The added clause "and under walk two numerals do not reach a declaration of one pair parameter, or of two parameters, beside one of a single parameter of type `Any`, as `g(1, 2)` runs `g(p: Any)` beside `g(p: (NN32, NN32))` (R-1558)" holds against R-1558's claim and F-564's limit; question 3.
- **C33** F-370, **C34** F-372, **C35** F-373, **C36** F-374, **C37** F-377: pass.
- **C38** F-378: pass; "Both layers compute the spread form by one function (F-561, tuple spreading's one run-time function)" keeps by question 1.
- **C39** F-382, **C40** F-428: pass.
- **C41** F-435: pass. The removed limit is F-564's ("generic dotted methods are compared without receivers (R-1271)"); the search before the removal finds no other line; F-26's pointer still holds.
- **C42** F-444, **C43** F-451, **C44** F-456, **C45** F-479, **C46** F-482, **C47** F-484, **C48** F-490, **C49** F-492: pass.
- **C50** F-496: pass. "15 of the 40 now stand in `one_library_tests/` (F-565, the tests moved onto the one library), and the probe's `run-sample.sh` reads them at their old place" keeps by question 2; the measurement stays bounded to `eaf3b4ebc5`.
- **C51** F-507, **C52** F-512, **C53** F-513, **C54** F-521: pass.

### C55, F-522: fail

- Fidelity passes: the inventory reads in the past, "P-38's respelling list stands" and the false 433 are gone, the tracks' counts point to F-565 and step 7's to F-97, and the rungs' estimate keeps its day. Added clauses: "which the prelude no longer has (F-569)", question 3; the two pointers, question 1.
- **form.** The round rewrote the opening and kept a row's number in it: "Under the one library, 1,485 of the compiler prelude's 2,463 compiled JUnit tests passed as run, and 2,225 (90.3 %) without R-1299's cascade." An opening holds no number of a row and no defect (`record.md`, "What an entry is"; `mech-1.md`, "openings with a number: F-522"). Correction: "... and 2,225 (90.3 %) without one failed link's cascade."; the body already says "740 of the 911 are R-1299's one cascade".

- **C56** F-523, **C57** F-525, **C58** F-556: pass.
- **C59** F-557: pass; `NamingCzar.java:992-995` holds `gensymArrowClassName` at `09528d13be`.
- **C60** F-558: pass.
- **C61** F-561: pass. The per-role counts and "each for a later consolidation" are cut; "No call line of `jvmTypeDesc` ... passes a flag" keeps by question 2; the two limits stay marked "read in the code, no run shows it". Its Evidence pointer to F-354 moves with C30's split.
- **C62** F-562: pass. Cuts as owed; "It builds P-181, the order of declarations deciding no call." keeps (the form's decision part; the review, section 3, item 4).

### C63, F-563: fail

- The round's three changes pass: "the curator's to decide, R-1513" replaces the row's status; "one reading for the batch after" and the base's history are cut.
- **form** (the sort's pass missed it). Its test list keeps an account of how the test changed: "`compiler_tests/TypecaseBinderMethodCall.fss`, whose `SidedFlagged` inherited `getter side()` beside `side(n: ZZ32)`, respelled `tag`, every value kept." That is G.reserved.1, a point landed with its default (C93), now in PLAN-history; question 6. Correction: the test's name alone, "`compiler_tests/TypecaseBinderMethodCall.fss`", or a few words on what it checks at the landing; the respelling stays in PLAN-history and the rung's report.

- **C64** F-564: pass. The base's answers cut; "whether walk analyses the program or loads it from its cache" stays a present claim on W2's points; "It builds P-46's exception for a numeral's own conversion, and P-181, ..." keeps (the review, section 3, item 12).

### C65, F-565: fail

- The split's coverage passes (with C66): `record.apply` holds both entries' new lines; `facts-extract.sh 'F-566+'` lists no entry that points to F-566; F-496's and F-522's moved counts point to F-565.
- **fidelity.** "the moves raise the four compiled tracks' summed JUnit count by 3" gives the moves a rise that M2's report gives to the three in-place expected failures, F-566's: "goes from 2,745 to 2,748: the three in-place expected failures are new; every moved JUnit test is counted once in its new track" (`compile-ladder/rung-tests-move-other/REPORT.md`, "The counts"); M1's move left the sum unchanged (the old F-565). Correction: "the moves leave the four compiled tracks' summed JUnit count unchanged; the three in-place expected failures of F-566 add 3".
- **fidelity.** "The compiler track keeps 1,056 test files" reads as a count at the landing; it is the base's 1,225 `.test` files of `compiler_tests/` less the 169 moved, and the folder holds 1,058 at `09528d13be` (`git ls-tree`). Correction: "of `compiler_tests/`' 1,225 test files at `2350a5d511`, 1,056 stay", or cut the figure, since the gate's tracks give the counts.
- **form.** C65 (1) asked to replace the handle "the tests of this batch's rungs"; the round wrote "the tests that the rungs beside the move edited", a handle that still reads only in the batch. Correction: "the tests that the other rungs of climb batch 42b edited", or leave the clauses' list to M1's report, "The list, clause by clause", which the Detail names.
- Added sentences otherwise kept: the moved claims (question 2, as in F-566 before); "Three of the tracks' real gaps stand there too ...", question 2; "It builds P-37, ...", the decision part (the review, section 3, items 15 and 16).

### C66, F-566: fail

- The split passes: the move's claims, the intermediate 71, the false 433 and "Since climb batch 42's run 2" left F-566.
- **direction** (the sort's pass missed it). F-566 restates R-1560's message and cause where the row's number and a few words would do: "`CommandTest` compiles `join(dir, name + ".fss")` (`.../FileTests.java:765-768`) and `TestTest` runs `fortress run name` (`:552-555`), so `tests=../tests/X` compiles and links `tests/X.fss` under the one library, while its run prints 'Could not load ...tests.X', since `MainWrapper` turns the token's `/` into `.` and loads it as a class (`runtimeSystem/MainWrapper.java:81-97`; R-1560: `tests=../library_tests/ComparisonTest1` links, then 'ClassNotFoundException: ///library_tests/ComparisonTest1')". R-1560's claim and notes hold the same message, lines and cause (`rows.md`, row 1560). Correction: "A test file of `one_library_tests/` that names a program of another folder by a relative path, as `tests=../tests/X`, compiles and links it under the one library, and its run cannot load it (R-1560)." The rest of the entry stays.

### C67, F-567: fail

- The round's changes pass: the bare "(P-189)" became "It builds P-189, the meet's name `SQCAP`."; "the curator's to decide (R-363)"; "So `run` is added to `one_library_tests/ComparisonTest1OneLibrary.test` only once R-1559 and R-363 are settled." keeps by question 2, the fact under the old choice, with no premise of P-189's.
- **direction** (the sort's pass missed it). "its run stops at `:28`, `LessThan.asExprString` being `no expression for LessThan` (R-1559), and then at `:33-36`, `asDebugString` being `a LessThan: LessThan` (R-363)" restates R-1559's message (its claim: "`LessThan.asExprString` is `no expression for LessThan` ... stops there, at `:28`") and R-363's form. Correction: "its run stops at `:28`, at `LessThan.asExprString` (R-1559), and then at `:33-36`, at `asDebugString`'s form (R-363)".

### C68, F-568 into F-140, its postfix reader into F-547: fail

- Coverage passes: `record.apply` holds `merge F-568 into F-140` with F-140's new line; F-547's line takes `readPostfix`, `PostfixSize`, `foldSize`, `refusedInstance`, R-1563 and its choice; `facts-extract.sh 'F-568+'` finds the entry merged and no pointer. The cuts ("each for a later consolidation", the 'unNATural' history, the checker's times) pass.
- Added sentences kept: F-140's opening clause "by the class loader, each through one function, `Naming.sizeOutOfKind`", question 2; the range for both kinds or neither and the size not computed, question 2; the one set of words, question 2 (a test's key); the limits (R-1564; the loader's stamp and `FZZ32.makeSize`; the numerals' three tables), question 3 against "each through one function"; "The choice a later worker would get wrong: adding a kind's bound or a refusal's words anywhere but `Naming`.", question 2; the tests and the Detail, question 4. F-547's postfix reader and its writers, question 2; R-1563, question 2; its choice, question 2; its Detail, question 4.
- **form.** One added sentence no question keeps: "The callers of `sizeOutOfKind`: `Naming.refusedInstance` (`:1335-1337`), the checker's `TypeWellFormedChecker.sizeOutOfRange` (...`:181-189`) and `sizesReadAsValues` (`:228-229`), and walk's `EvalType.bindGenericParameters` (...`:281-284`, `:295-298`), `forIntBase` (`:474-478`) and `forIntBinaryOp`'s overflow (`:517-520`)." It is a list of sites with line numbers (question 5), and it stands before the entry's further claims and limits, out of the parts' order. Correction: cut it; Z2's report, sections 3 and 4, which F-140's Detail names, holds it.

### C69, F-569: fail

- The round's changes pass: "F-32 gives the one library's count of bindings that name a helper." (question 1); "(R-348, fixed)" cut; "It builds P-73, ..., and P-38, ..." (the review, section 3, item 10).
- **direction** (the sort's pass missed it). "Under walk an operator argument that the one library now declares at top level, as `BOXTIMES` for an `opr` parameter, stops with 'Failed to find any matching overload' where it stopped '** bug! Expect all oprefs to be top level' (R-1519)." restates both of R-1519's messages, its claim now and at the base (`rows.md`, row 1519), and "where it stopped" and "now" are history (question 6). Correction: "Under walk, a call of a functional method inherited through an `opr` parameter that the one library declares, as `BOXTIMES`, finds no overload (R-1519)."

- **C70** P-197: pass, cut only (`words-subset.py`: 0 add words). Before: "Type aliases are to be built as the Working Draft defines them, with the weighing of the specified types, once a probe has tried an implementation." After: "Type aliases are built as the Working Draft defines them, with the weighing of the specified types." What he decided (aliases as the Working Draft defines them, weighed with the specified types), where it applies (the language, both paths) and what it requires (the one library's double-struck spellings) are the same; the cut condition is met (the probe ran; F-549).

## Entries and rows that the landing made false

- **C71** F-132: pass. "Four kinds of operation raise nothing: the wrapping operators (F-130); the saturating operators ⊞, ⊟, ⊡ and ⊠, which stop at the type's bounds (F-569); ..." and the test `tests/SaturatingOperatorsWalk.fss` hold against F-569; question 3 and question 4.

### C72, F-97: fail

- The count passes: 439 `one` and 3 `prelude` of 442 at `09528d13be` (the three are `FixedWidthOverflowRungB`, `GenericMethodOverloadSetWalk`, `emptyLoop`; R-1277, R-747, R-1482).
- **fidelity.** "and no gate tries the 3 under the one library" is false for two of the three: the onelibrary track compiles `tests/FixedWidthOverflowRungB.fss` and `tests/emptyLoop.fss` under the one library as expected failures (`one_library_tests/XXXOneLibraryFixedWidthOverflowRungB.test`, `XXXOneLibraryEmptyLoop.test`; F-566 says so). Correction: "and step 7 does not try the 3 under the one library; the onelibrary track holds R-1277's and R-747's programs there as expected failures (F-566, a gap held in place), and R-1482's by a ledger note".
- **fidelity.** The Detail still names "the list's counts, `perf-probes/switchover-inventory/REPORT.md`, "2. The compiled tests' exposure to the prelude, by grep"", which holds the old 298 and 110 of 408. Correction: "the list's counts at the landing, `reviews/batch-42b-review.md`, section 5", or drop the clause, since the entry cites the list at `09528d13be`.

- **C73** F-32: pass. 402 of 430 at `6fbe7d22d1` holds against the gather's count (RECORD, "The corrections owed, made by the gather"), which the Detail now names; 430 − 402 = 28 glue bindings.
- **C74** F-87: pass; with the writer's extension below.
- **C75** F-250: pass.

### C76, F-308: fail

- The test folders pass (`one_library_tests/NativeHelperFamilyNN64Compiled`, then `compiler_tests/NativeHelperFamilyCharCompiled`).
- **direction** (the sort missed it; the entries writer named it and left it). The entry that the round rewrote names a skill: "The `fortress-repo` skill's `references/compiler.md`, "Natives", names the transfers." Correction: cut the sentence. Its removal changes no decision: a reader who changes a transfer reads the code and the tests that F-308 names; text runs from the record into the skills.

- **C77** F-380: pass; each bare name reads in the folder it stands in.
- **C78** F-408: pass.
- **C79** P-188: pass. Before: "With the comparisons' meet renamed `SQCAP` (P-189), the team's test `library_tests/ComparisonTest1.fss` then runs on the one library as written." After: "With the comparisons' meet renamed `SQCAP` (P-189), the team's test `one_library_tests/ComparisonTest1.fss` compiles and links on the one library as written; its run stops at its `asExprString` asserts (R-1559) and at its `asDebugString` asserts (R-363)." What he decided (`CONVERSE`; `INVERSE` renamed everywhere), where it applies and what it requires are unchanged; the false sentence changed by S's true words, condensed.

### C80, P-189: fail

- The rename's decision, its reach and its requirement are unchanged; "spells" became "spelled"; `FortressLibrary.fsi:1109-1202` holds the `Maybe` types' meet at `09528d13be`.
- **fidelity.** Before: "With P-188, the team's test `library_tests/ComparisonTest1.fss`, whose 16 asserts write `SQCAP` between comparisons, runs on the one library as written." After: "... `one_library_tests/ComparisonTest1.fss`, whose 16 asserts write `SQCAP` between comparisons, compiles and links on the one library as written; its run stops at its `asExprString` asserts, which the prelude's `Comparison` answers by its name and the one library's does not (R-1559), and at its `asDebugString` asserts, which expect the prelude's form (R-363)." The two "which" clauses state the rows' causes and go beyond the fewest words that make the sentence true (the curator's rule of 2026-10-31); P-188 shows the shorter form. Correction: "... compiles and links on the one library as written; its run stops at its `asExprString` asserts (R-1559) and at its `asDebugString` asserts (R-363)."

- **C81** P-73: pass. Before: "... come from Guy Steele's commit ... The saturating operators are not in the interpreter's library; they come in a step of their own (R-797), before the switch-over: the prelude's swapped spellings are fixed first (P-38), the one library declares the saturating operators over the existing saturating helpers of `nativeHelpers/`, each a `builtinPrimitive` binding (P-58), and the about 65 test lines that assert the prelude's saturation (R-348) are respelled to them." After: "... came from Guy Steele's commit ... The one library declares the saturating operators over the existing saturating helpers of `nativeHelpers/`, each a `builtinPrimitive` binding (P-58)." The rule (overflow raises under walk; dotted wrap, boxed saturate), its reach (both paths, the unsigned types) and its requirement (the spellings; the bindings over the existing helpers) are unchanged; the cut words were the plan of the step that rung B took, which changes no decision.
- **C82** P-38: pass. Before: "So the prelude's swapped spellings of them (R-348) take the specification's meaning, ..., and the compiled test lines that assert the swapped meaning, in eleven programs, are respelled once, ..." After: "So the prelude's spellings of them (R-348) took the specification's meaning, ..., and the compiled test lines that asserted the swapped meaning, in nine programs, were respelled once, ..." The decision (the prelude's text not repaired, a moving piece fixed in the prelude), its reach and its requirement unchanged; nine programs is F-569's.
- **C83** P-163: pass; `FortressBuiltin.fss:419` binds `simpleChar.charToExprString` at `09528d13be`.
- **C84** P-184: pass. `owed.md`'s ground was wrong (`:3413` is a `Matrix` operator); at the base `:3368` was already stale and `Array3`'s `getter asString` stood at `:3415`; the writer's `:3460-3485` holds it at `09528d13be`.

### C85, row 363: fail

- The stray "probe and" is gone, and every behaviour that the row states agrees with F-123, F-567 and P-91.
- **direction** (the sort missed it; the entries writer named it and left it). The row that the round rewrote cites an entry: "POSITIONS, "What an object with no `asString` prints": the debug marker lives in `asDebugString`." A row never cites a FACTS or POSITIONS entry; it states the decision in words. Correction: "By the curator's decision, a debug marker belongs in `asDebugString`, not in the printed form."

## Entries read against what they name

- **C86** to **C92**: pass; each read agrees (F-26, F-257, F-405, F-536, F-537, F-502, F-532, F-58, F-341, F-342, F-349, F-443, F-453, F-232, F-455, F-133, F-86, F-123, P-91, P-68, F-551, F-514, F-516, F-65 and the list of C92).

## The points landed with their defaults

- **C93** to **C99**: pass. PLAN-history's landing section names the seven reserved points with what each changed, "none consequential"; none is filed in the queue.

## The review queue

- **C100**, item 707: pass. Filed in (b), "Overloading and the Meet Rule", and in the head under "No planned work"; what is asked, the default as landed ((a) with (a1), a batch's default, so the item stays open), and "Needed by: no planned work; G's settled fix on PLAN's checker line holds under either reading (set by the landing workflow)".

### C101, item 708: fail

- Filing passes: in (b), "The library's generators, strings and comparisons", and in a new head group "Before the library rung that takes R-1559"; its default the test linked and unrun, as landed; its "Needed by" set by the workflow.
- **fidelity.** The item states a premise that this round makes false: "P-188 and P-189 say that the test runs on the one library as written; it cannot, even with R-1559 fixed." After C79 and C80, P-188 and P-189 say that the test compiles and links and that its run stops at R-1559 and R-363. Correction: "Before this landing, P-188 and P-189 said that the test runs on the one library as written; it cannot, even with R-1559 fixed." or cut the sentence.

- **C102**, item 694: pass; its "Needed by" and its group name run 3's launch, "No default on record" kept.
- **C103**, the head: pass; 70 open items, the groups named for run 3, the theme counts (6) and (9); `queue-check.py` passes.
- **C104**: pass.

## PLAN

- **C105** PLAN.md:9: pass; 37, 30 and 24 s, 91 s, the base right before at 87 s, 1.11, 1.00 and 1.04 for C4, the APL program and C5, and the compiled 57, 46 and 50 s, 154 s, all as `climb-batch-42b/gate/summary.txt` and the review's section 6 give them (the compiled times named in the routing report).
- **C106** :11, **C107** :12, **C108** :13: pass. Run 3's content agrees with `CLIMB-BATCH-42.md`, section 2, "The runs".
- **C109** :56: pass, moved, built by `686aec2953`; its open parts on the library's line and in item 708.
- **C110** :64: pass.
- **C111** :82 and **C112** :88 (`plan-moves.py`'s `LOOK` lines, now :80 and :86): pass; each names items 34 and 461 by their answer, and `owed.md` gives why it stays.
- **C113** :88: pass; R-1309's clause and W1's R-1550 clause cut, R-1551 and R-1552 kept.
- **C114** :88: pass; the clause stands as owed, `Coercions.java` in `interpreter/evaluator/values/`.
- **C115** :129: pass; moved, and PLAN-history holds the landed form (nine rungs with their commits, 8 rows closed, 9 opened, the gate green at its one run, 4,488 tests; the points; the fork and the ask as items 707 and 708). Run 3's new line: below, "Not in owed.md".
- **C116** :136: pass.
- **C117**, **C118**, **C119**, **C121**, **C122**, **C123**: pass; each moved, its rung's commit in PLAN-history's landed lines.
- **C120** :164: pass.
- **C124** to **C133**: pass; "Depends on: none." where K1, D, G, M1 and M2 landed (C126's clause on T and L cut with K1's, both landed in run 1).
- **C134** :256: pass, moved, landed at `b052d72a28`.
- **C135** :259, **C136** :263, **C137** :399: pass.
- **C138**, **C139**: pass.

## INDEX and other notes

- **C140**: pass; `check-index.sh` passes.
- **C141** `rungs.csv`: pass; nine rows, K1 at phase 6 and the rest at phase 4, `09528d13b` at 16:37:26Z, the landing commit's time.
- **C142**: pass.

## For the coordinator

- **C143** to **C176**: pass; each has writer none and its line holds its ground. C159 and C162 overlap the routing writer's new PLAN line for gather.1 (below), so that item now has a PLAN home.

## The writers' lines "Not in owed.md"

- Entries, **F-48** (with C4): pass, within C4's "if F-48 lacks it".
- Entries, **F-87** (with C74): pass. `InferResultOnlyAfterLocalDecl`, `InferResultOnlyCoerced`, `InferResultOnlyTypecaseBranch` and `InferLooseJuxtContext` stand in `one_library_tests/` (`git ls-files`), the others of both patterns in `compiler_tests/`; kind made false, ground named.
- Entries, **F-354** (with C30): the joined sentences and the reworded oracle sentence pass; the entry fails subject under C30.
- Entries, **F-547 and F-140** (with C68): judged under C68.
- Entries, **C84's line**: pass; the sort's line was wrong, the writer's holds.
- Routing, **PLAN.md:88, review-routed.1's clause cut**: pass; built by W2 (its `.test` at `09528d13be` holds the respelled key), W2's step 7 clause rewritten to stand alone with the owed `suite-compiled.tsv` line.
- Routing, **PLAN.md:182, "after F"**: pass; F landed in run 1.

### Routing, PLAN.md:461 and :462 (now :453 and :454): fail

- **routing.** Each open item's text now stands in its queue item (707, 708), and each PLAN line kept its whole text (1,701 and 1,121 characters) and only gained " Review-queue item 707." and " Review-queue item 708.". An open item whose text stands in another home becomes one line in PLAN: what is asked, its default and a pointer (`climb-batch-workflow.md`, "After the landing", step 2). Correction: ":453: Fork (R-1513): does an own member that redeclares an inherited member of the other kind break "Getter names may not overlap ordinary method names"? Default: no, (a) with (a1), as landed. Review-queue item 707." and ":454: Ask (R-363): are `ComparisonTest1`'s four `asDebugString` asserts respelled, or does the one library take the prelude's form? Default: the test linked and unrun, as landed. Review-queue item 708."
- **fidelity.** :454 keeps "P-188 and P-189 say that the test runs on the one library as written, which it cannot do even with R-1559 fixed.", false after C79 and C80; the correction above drops it.

- Routing, **PLAN.md, "Work that can start now", the new line for gather.1**: pass. Kind and ground given (RECORD, "Left for the coordinator"; the review, process finding 6); `ledger.py`'s last change is `7fb5e256db`; the section holds the reviews' tool changes. `owed.md` gave the item writer none (C162); the coordinator now finds it in PLAN.
- Routing, **left as they are** (PLAN.md:169, now :161; :279; :286): pass; each with its reason.

### Not named: PLAN.md:127, run 3's planned line in phase 6: fail

- **coverage.** The routing writer wrote a new line, "- **Climb batch 42c**, run 3 of `coordinator/CLIMB-BATCH-42.md`, on run 2's landed tree: I, the 8- and 16-bit integer types (P-196), and the rungs that build on runs 1 and 2, ...", which no change of `owed.md` lists; the report describes it inside C115's line, not in "Not in owed.md" as the sort's omission with its kind. Its content holds (`CLIMB-BATCH-42.md`, section 2, "The runs", run 3). Correction: name it in the routing report's "Not in owed.md", kind stale (the next run's planned line, which `update.py` reads), ground the review's Part 4 and `CLIMB-BATCH-42.md`, section 2.

## The mechanical checks of `mech-1.md`

Every check passes; the lines below are the information it lists.

- words-subset.py, every POSITIONS line, exit 1: P-38, P-163, P-188, P-189, P-73 and P-184 add words, as C82, C83, C79, C80, C81 and C84 rewrite them; P-189's extra words are C80's failure.
- openings with a number, exit 1: F-522's "R-1299", C55's form failure.
- lengths.py, 18 entries over 600 that grew: F-140 (+2,044) and F-547 (+613) by C68's merge, F-565 (+1,039) by C65's split; information, no action.
- record.py check, "reported, not failing": history `from:` lines and section names of earlier blocks; none falls in this round's history blocks (FACTS-history from line 20088, POSITIONS-history from line 5351).
- check-index.sh, two prose paths that resolve nowhere: earlier INDEX lines, no change of this round.
- plan-moves.py, `LOOK` PLAN.md:80 and :86: C111 and C112, each with its reason.
