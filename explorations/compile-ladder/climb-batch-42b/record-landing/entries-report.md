<!-- The entries writer's report for climb batch 42b's record-landing: for each change of owed.md whose writer is "entries", what changed in its entry or row, with its meaning and the question that keeps each added sentence. -->

# The entries writer's report, climb batch 42b

The files: `record.apply` (37 entry lines, one of them the new entry split from F-354, and one merge, each with its provenance line), `rows.rewrite` (row 363), `cut-only.txt` (P-197), `clean.txt` (the 37 new lines alone).

For each change below, "Old" and "New" give each passage that changed, word for word. Every other word of the line is as it stands in the worktree at `2e2334a29`. The whole new line is in `record.apply`. `record.py` keeps the whole old line in the history when `checks.sh` applies the file.

## The changes

Keep: the entries that owed.md gives weight "none" (C1 to C3, C5 to C8, C10 to C24, C26 to C29, C31, C33 to C37, C39, C40, C42 to C49, C51 to C54, C56 to C58, C60) have no line. The sort's pass found each right, against the ground that it names.

### C4, F-67, and F-48 with it

- F-67. Old: "It compares no `bool` arguments in the rule that no type extends two instantiations of one generic trait, so two instantiations that differ only in a `bool` argument pass it and stop in code generation (F-48; R-406, its repair a part of P-40)." New: "F-48 gives the kinds of static argument that the checker compares in the rule that no type extends two instantiations of one generic trait; the repair for `bool` arguments is a part of P-40 (R-406)."
- F-48. Old: "Two boolean arguments count as no exclusion (R-406), and neither does a static parameter beside another argument (R-414)." New: "Two boolean arguments count as no exclusion, so two instantiations that differ only in a `bool` argument pass the checker and stop in code generation (R-406, `compiler_tests/XXXBoolExtendsTwice`); a static parameter beside another argument counts as none either (R-414)."
- Meaning: unchanged. The claim that such a pair stops in code generation moved from F-67 to F-48, as C4 asks where F-48 lacks it. Its ground is R-406's claim and its reproducer, which is in `compiler_tests/`.
- Added sentence (F-67's pointer): question 1, another entry holds the claim.
- Added clause (F-48's code-generation stop): question 2. A worker who adds a `bool` case to the exclusion check needs to know where such a pair fails today.

### C9, F-122

- Old: "`one_library_tests/XXXRR64FunctionsRungF.fss`, moved there, is". New: "`one_library_tests/XXXRR64FunctionsRungF.fss` is".
- Meaning: unchanged. "moved there" is history (question 6).

### C25, F-320

- Old: "and `XXXLocalFunctionGenericCompiled`, `XXXLocalFunctionOverloadedCompiled` and `XXXLocalFunctionAtomicCompiled`." New: "and `compiler_tests/XXXLocalFunctionGenericCompiled`, `compiler_tests/XXXLocalFunctionOverloadedCompiled` and `compiler_tests/XXXLocalFunctionAtomicCompiled`."
- Meaning: unchanged. The three files stand in `compiler_tests/` (checked in the tree).

### C30, F-354

- The opening. Old: "... wherever the source sits, and two runs of one compiled program stamp the same classes." New: "... wherever the source sits, two runs of one compiled program stamp the same classes, and a comparison of the class files of two builds is the byte oracle that a behaviour-preserving change of the compiler changed no class."
- Old: "The choice a later worker would get wrong: each side of a byte oracle compiles its own tree's library, `FORTRESS_HOME` and the sources one tree. The choice a later worker would get wrong: a loop over ..." New: "The choices a later worker would get wrong: each side of a byte oracle compiles its own tree's library, `FORTRESS_HOME` and the sources one tree; and a loop over ..."
- Old: "Together these are the oracle that a behaviour-preserving change of the compiler changed no class: same entries before and after, for the cold compiles, the native wrappers and the stamped classes." New: "The oracle compares the same entries before and after, for the cold compiles, the native wrappers and the stamped classes."
- Meaning: unchanged. The opening now names what the body already held, so that a search for the byte oracle, which F-561 cites, leads here. The body's sentence no longer restates the opening.
- The rule of work on each side of the oracle stays: no skill states it (`git grep -i oracle .claude/skills` finds it only in `sources.md`). It is listed for the coordinator as C171.
- No sentence added.

### C32, F-366

- Old: "Three departures:". New: "Four departures:".
- Old: "as `widen(1) LSHIFT 40` (R-1277)." New: "as `widen(1) LSHIFT 40` (R-1277); and under walk two numerals do not reach a declaration of one pair parameter, or of two parameters, beside one of a single parameter of type `Any`, as `g(1, 2)` runs `g(p: Any)` beside `g(p: (NN32, NN32))` (R-1558)."
- Meaning: the entry's list of departures was incomplete. Ground: R-1558's claim, which climb batch 42b rung W2's skeptic opened, and F-564's limits.
- Added clause: question 3. Without it a reader takes the three departures as the whole list, and misreads the entry's rule as covering `g(1, 2)`.

### C38, F-378

- Old: "Both layers compute the spread form by one run-time function, `runtimeSystem/Flatten` (`spread`, `spreadParameter`, `tupleElements`), and each descriptor call of the code generator names its position's role, `Flatten.Role` (F-561)." New: "Both layers compute the spread form by one function (F-561, tuple spreading's one run-time function)."
- Meaning: unchanged. A pointer with its words now holds what F-561's opening states.

### C41, F-435

- Old: "...; a trait's own dotted method and an inherited one are compared only in an object that extends the trait (R-1552); walk's choice at a call reads no receiver between generic dotted methods (R-1271)." New: "...; and a trait's own dotted method and an inherited one are compared only in an object that extends the trait (R-1552)."
- Meaning: unchanged for the entry's subject, walk's load check. The removed limit is of walk's choice at a call, and F-564 states it ("generic dotted methods are compared without receivers (R-1271)").
- The search before the removal: `git grep -F "reads no receiver between generic"` finds only F-435. F-26's pointer "(F-435, the load check of generic dotted methods)" still holds. A worker who changes walk's load check reads F-435, and one who changes walk's choice at a call reads F-564, so each acts the same.

### C50, F-496

- Old: "were not run (26 and 3 of those two folders' test files run in `one_library_tests/` since climb batch 42's run 2, F-566). 15 of the 40 moved into `one_library_tests/` in climb batch 42's run 2 (`CoercionTieCovered`, ... `Overriding`); the probe's `run-sample.sh` reads them at their old place." New: "were not run. 15 of the 40 now stand in `one_library_tests/` (F-565, the tests moved onto the one library), and the probe's `run-sample.sh` reads them at their old place."
- Meaning: unchanged. The other folders' moved count is F-565's after the split (C66). The dates are history, and the 15 names are a list of sites (questions 5 and 6). The measurement stays bounded to `eaf3b4ebc5`.
- Added sentence ("15 of the 40 now stand ..."): question 2. It is the rewrite of the sentence that the reader acts on: the probe's script reads 15 of its tests at a place where they no longer are.

### C55, F-522

- The opening. Old: "... pass as run, and 2,225 (90.3 %) without R-1299's cascade; the tests' move onto it is about 6 to 8 mechanical rungs." New: "... passed as run, and 2,225 (90.3 %) without R-1299's cascade."
- Old: "fail 911, 35 and 32; since climb batch 42's run 2, 169 of `compiler_tests/`' test files, 463 JUnit tests, run in `one_library_tests/` (F-565), and 26 of `other_compiler_tests/`' and 3 of `library_tests/`' test files, so that the othercompiler and library tracks hold 105 and 69 JUnit tests (F-566, the library track's two fewer by `ComparisonTest1`'s move, F-567)." New: "failed 911, 35 and 32; the tests moved onto the one library since, and the tracks' counts after the move, are F-565's."
- Old: "R-348's reversed operators 5/13;" New: "R-348's reversed operators 5/13, which the prelude no longer has (F-569);"
- Old: "which since climb batch 42's run 2 stands in `one_library_tests/`" New: "which now stands in `one_library_tests/`".
- Old: "107 pass under the one library as written, and since climb batch 42's run 2 step 7's list runs them there, 433 programs under the one library and 3 under the prelude; the 3 failures" New: "107 passed under the one library as written, and step 7's list now runs them there (F-97, step 7's list and its count); the 3 failures".
- Old: "So the move is about 6 to 8 mechanical rungs, 13 to 15 with the seven real gaps fixed first." New: "From these counts the move was estimated at about 6 to 8 mechanical rungs, 13 to 15 with the seven real gaps fixed first."
- Old: "P-38's respelling list stands: R-348's operators fail 5 programs (13 tests), and `XXXShiftDeclRungI`'s expected failure is gone. By grep, beyond the runs: 75 programs of the corpora name a prelude-only spelling, and R-348's count is 11 programs," New: "`XXXShiftDeclRungI`'s expected failure was gone. By grep, beyond the runs: 75 programs of the corpora named a prelude-only spelling, and R-348's count was 11 programs,".
- Meaning: the measurement is of its day (`b8fccfd90d`, which the evidence names), so it reads in the past. "P-38's respelling list stands" was false since rung B fixed R-348; the count 5/13 stays in the class list. "433" was false at the landing (439 and 3) and is F-97's count. The tracks' counts are F-565's. The estimate of rungs left the opening, since two of its rungs landed; it stays as the estimate of its day.
- Added clauses: "which the prelude no longer has (F-569)", question 3, so that the class is not read as a present failure; the two pointers, question 1.

### C59, F-557

- Old: "(`$implementation<N>`, `:1011-1014`)". New: "(`$implementation<N>`, `:992-995`)".
- Meaning: unchanged. Checked at `09528d13be`: `NamingCzar.java:993` declares `gensymArrowClassName(String desc)`.

### C61, F-561

- Old: "The 102 call lines of `jvmTypeDesc` in `CodeGen`, `OverloadSet`, `VarCodeGen` and `FortressMethodAdapter` name CAST_TARGET 28, CLASS 25, FIELD 13, RESULT 12, PARAMETERS 9, INTERFACE 5, METHOD 5, ELEMENT 4 and LOCAL 1, and no line passes a flag." New: "No call line of `jvmTypeDesc` in `CodeGen`, `OverloadSet`, `VarCodeGen` and `FortressMethodAdapter` passes a flag."
- Old: "(`evalArg`, ..., reached from `forOpExpr`'s test at `:7065-7067`), each for a later consolidation." New: "... `:7065-7067`)."
- Meaning: unchanged. The counts by role are detail (question 5), in K1's REPORT, section 1. "each for a later consolidation" is a plan; PLAN.md:89 holds K1.skeptic.1's settled fix. The two limits read in the code stay marked so (C164, C165 are the coordinator's).
- The sentence that keeps "no line passes a flag": question 2; a worker who adds a position reads that no flag is the form.

### C62, F-562

- Cut: "The base compiled such a call at the instance of the declaration written first (R-1491, fixed)." and "The checker's count and distance are unchanged, and its time (base 95.4 s, change 87.1 s, one session)."
- Added before "Test:": "It builds P-181, the order of declarations deciding no call."
- Meaning: unchanged. The first cut is history (question 6); the second a measurement of the work (question 5), in Q's REPORT, section 6. The added sentence: the form's "the decision that it builds" part; ground, the review's section 3, item 4.

### C63, F-563

- Old: "(R-1513, `CONTESTED`: whether such a redeclaration breaks "Getter names may not overlap ordinary method names", `traits.tex:555`, is the curator's fork)". New: "(whether such a redeclaration breaks "Getter names may not overlap ordinary method names", `traits.tex:555`, the curator's to decide, R-1513)".
- Cut: ", one reading for the batch after" (a plan; PLAN.md:87 holds G.worker.2's settled fix) and "On the base both paths loaded an object that inherits a getter `x` from one trait and a method `x()` from another, walk running the first trait's body and the compiled path the second's (R-1494, fixed)." (history).
- Meaning: unchanged. The pointer no longer carries the row's status.

### C64, F-564

- Old: "beside `f(xs: Object...)` (R-1309, fixed), `f(1, 2)` runs `f(p: (NN32, NN32))` beside `f(a: Any, b: Any)` (R-1508, fixed) but". New: "beside `f(xs: Object...)`, `f(1, 2)` runs `f(p: (NN32, NN32))` beside `f(a: Any, b: Any)` but".
- Old: "also where the arguments convert, where the base stopped with 'Ambiguous coercion', whether walk analysed the program or loaded it from its cache (R-1550, fixed)." New: "also where the arguments convert, whether walk analyses the program or loads it from its cache."
- Added before "Tests:": "It builds P-46's exception for a numeral's own conversion, and P-181, the order of declarations deciding no call."
- Meaning: unchanged. The base's answers are history. The cache's case stays as a present claim: W2's points to report give R-1550's case green from walk's cache after the change. The added sentence: the decisions that it builds; ground, the review's section 3, item 12.

### C65 and C66, F-565 and F-566 (the split)

- F-566's opening. Old: "... not run it; 26 of `other_compiler_tests/`' and 3 of `library_tests/`' test files run there as written." New: "... not run it."
- F-566's body. Cut, and moved to F-565 where the claim stays true: the move of 29 test files (111 files), the three gaps moved (`XXXRR64FunctionsRungF`, `XXXStridedRangeRungT`, `XXXVarargsContractUse`), the tracks' counts, the summed count's rise by 3, the library track's 69 with its evidence, and the two limits on moved tests (a moved helper lost through `Shell.sourcePath`; R-1000's asserts not run). Cut and not moved: "the library track 71 of its 86" (an intermediate count), "Step 7's list holds 433 programs under the one library and 3 under the prelude, the three gaps" (false at the landing, and F-97's), "Since climb batch 42's run 2" (history), and the evidence "step 7's driver over the 107, 'LISTED 107 PASS 107 FAIL 0'" (step 7's list is F-97's subject; it stays in M2's REPORT). The Detail drops "The lists (step 1)", which went to F-565.
- F-565 is rewritten whole. Old opening: "169 of `compiler_tests/`' test files run in `one_library_tests/` against the one library, as written; the compiler track keeps 1,056." New opening: "198 test files of the team's and the revival's compiled tests run in `one_library_tests/` against the one library, as written: 169 of `compiler_tests/`, 26 of `other_compiler_tests/` and 3 of `library_tests/`."
- F-565, other changes: "Since climb batch 42's run 2" cut; "The four compiled tracks' summed JUnit count is unchanged" became "the moves raise the four compiled tracks' summed JUnit count by 3" (M1's move left it unchanged, M2's raised it by 3); "the tests of this batch's rungs", a handle of the batch, became "the tests that the rungs beside the move edited"; "It builds P-37, the one library as the library that the compiler checks." added; the evidence and the detail gained M2's run before the move and its report section.
- Meaning: unchanged; each claim moved to the entry that owns its question. The move's subject is F-565's; the harness's limit is F-566's.
- Added sentences in F-565: the moved claims, each kept by question 2 in F-566 before; "Three of the tracks' real gaps stand there too ...", question 2 (a worker who repairs R-1000, R-661 or R-701 finds the test there); "It builds P-37 ...", the form's decision part, ground the review's section 3, items 15 and 16.
- Repointed: F-496 (C50) and F-522 (C55), whose "(F-566)" meant the moved counts. `git grep -w F-566` over the record, PLAN, the queue, the ledger and the skills finds no other line.

### C67, F-567

- Old: "so a program that writes it is refused on both paths (P-189)." New: "so a program that writes it is refused on both paths."
- Old: "Limits: the run's two causes are open, the second an ask for the curator;" New: "Limits: the run's two causes are open, the second the curator's to decide (R-363);"
- Old: "The choice a later worker would get wrong: taking P-189's "runs as written" as true and adding `run` to the test file before those two causes are settled." New: "So `run` is added to `one_library_tests/ComparisonTest1OneLibrary.test` only once R-1559 and R-363 are settled. It builds P-189, the meet's name `SQCAP`."
- Meaning: unchanged. The choice rested on P-189's sentence that C80 corrects; it now states the fact itself. "an ask for the curator" became whose decision it is.
- Added sentences: "So `run` is added ...", question 2, what the fact means for the work; "It builds P-189 ...", the decision part, replacing the bare pointer.

### C68, F-568 merged into F-140, its postfix reader into F-547

- `merge F-568 into F-140`. Nothing points to F-568 (`git grep -w F-568` finds only its own line).
- F-140, rewritten whole. Old opening: "A `nat` or `int` size outside its kind's range is refused, by the compiled checker and by walk." New opening: "A `nat` or `int` size outside its kind's range is refused by the compiled checker, by walk and by the class loader, each through one function, `Naming.sizeOutOfKind`."
- F-140's new sentences, all F-568's: the class loader's refusal joined to the first sentence; the range for both kinds or neither, and a size not computed (`Naming.java:1305-1317`); the one set of words; the callers of `sizeOutOfKind`; the limits (R-1564; the loader's stamp and `FZZ32.makeSize`; the numerals' three tables); "The choice a later worker would get wrong: adding a kind's bound or a refusal's words anywhere but `Naming`."; the tests `IntArithBeyondRun`, `NatPowerOutOfRangeWalk` and `NatBigSizeWalk`; the detail of rung Z2's REPORT and SKEPTIC. "It builds P-40 ..." moved after the limits, the order of an entry's parts.
- F-547, added: the postfix reader `Naming.readPostfix` (`Naming.java:1406-1427`), `PostfixSize` (`:1375-1394`), `foldSize` and `refusedInstance`, into the sentence on the loader's reading of a type's conditions; the limit R-1563; "The choice a later worker would get wrong: a walk over a size's spelling anywhere but `Naming`."; the detail of Z2's REPORT, section 3.
- Cut: "each for a later consolidation" (a plan; PLAN.md:87 and :89); "walk's own words, among them the team's 'Negative nats are unNATural', are gone, and no size is accepted or refused otherwise than before" (history); "The checker's count and distance unchanged, and its time (base 87.4 s, change 85.0 s, one session)" (question 5).
- Meaning: unchanged; each claim stands in the entry that owns its question. The tests `SizeLoaderConditionCompiled` and `NatArithBeyondRun` were already in F-547 and F-140.
- Added sentences: each is a claim of F-568, kept by question 2 there (a worker who changes a size's fit, its words or its postfix spelling acts on it).

### C69, F-569

- Old: "So the one library's bindings are 430, 402 of them naming a helper." New: "F-32 gives the one library's count of bindings that name a helper."
- Old: "so each means the same under either library (R-348, fixed)." New: "so each means the same under either library."
- Added before "Gated by": "It builds P-73, the specification's dotted and boxed operators, and P-38, the defect of a piece that moves into the one library fixed in the prelude."
- Meaning: unchanged. The count is F-32's (C73). The added sentence: the decision part; ground, the review's section 3, item 10.

### C70, P-197 (cut only)

- Old opening: "Type aliases are to be built as the Working Draft defines them, with the weighing of the specified types, once a probe has tried an implementation." New: "Type aliases are built as the Working Draft defines them, with the weighing of the specified types."
- Before and after: the decision, that type aliases are built as the Working Draft defines them, weighed with the specified types; its reach, the whole language, both paths; its requirement, the Working Draft's rules for an alias and the one library's double-struck spellings. All three are unchanged. The removed words were a plan, now done: the probe ran and rung A of climb batch 42's run 1 built aliases on both paths (F-549; R-18 closed).
- Cut only.

### C71, F-132

- Old: "Three kinds of operation raise nothing: the wrapping operators (F-130) and the low-bits conversions" New: "Four kinds of operation raise nothing: the wrapping operators (F-130); the saturating operators ⊞, ⊟, ⊡ and ⊠, which stop at the type's bounds (F-569); the low-bits conversions".
- Old: "on the four fixed widths) and `tests/PowChooseLcmRungE.fss` (`^`, `CHOOSE` and `LCM`)." New: "on the four fixed widths), `tests/PowChooseLcmRungE.fss` (`^`, `CHOOSE` and `LCM`) and `tests/SaturatingOperatorsWalk.fss` (the saturating operators)."
- Meaning: the entry listed the operations that raise nothing; since rung B, a fourth kind exists. Ground: F-569 and B's REPORT, section 1, and the walk test.
- Added clause and test: question 3, else a reader takes "every operation ... raises" to cover ⊞.

### C72, F-97

- Old: "The list runs 110 of its 408 programs under the compiler's prelude only, each listed there because it did not pass under the one library when last tried, so the 408 are not the one library's coverage, and no gate tries the 110 under the one library (`compile-ladder/gate/suite-compiled.tsv` at `b8fccfd90d`: 298 `one`, 110 `prelude`)." New: "The list runs 439 of its 442 programs under the one library and 3 under the compiler's prelude only, each of the 3 a real gap under the one library (R-1277, R-747, R-1482), and no gate tries the 3 under the one library (`compile-ladder/gate/suite-compiled.tsv` at `09528d13be`: 439 `one`, 3 `prelude`)."
- Meaning: the count changed with the tree; read at `09528d13be` (`cut -f2 | sort | uniq -c`: 439 `one`, 3 `prelude`; the three are `FixedWidthOverflowRungB`, `GenericMethodOverloadSetWalk`, `emptyLoop`). "so the 408 are not the one library's coverage" goes with the 110, since the list now runs almost all its programs under the one library.

### C73, F-32

- Old: "Counted on the library of `47804212ca`, 377 of the one library's 405 live bindings name a helper." New: "Counted on the library of `6fbe7d22d1`, 402 of the one library's 430 live bindings name a helper."
- Old detail: "`compile-ladder/climb-batch-41/RECORD.md`, "The corrections owed, made by the gather", for the count of 377 of 405;" New: "`compile-ladder/climb-batch-42b/RECORD.md`, "The corrections owed, made by the gather", for the count of 402 of 430;".
- Meaning: the count changed with the tree. "The other 28 name glue classes" holds (430 − 402). The dated count of `a1f8c4b8b` stays.

### C74, F-87

- Old: "Gated by `compiler_tests/InferResultOnly*`, among them the type-check test `InferResultOnlyLabelBody`, `Infer*Context` and `InferCoercionShapes`." New: "Gated by `compiler_tests/InferResultOnly*` and `one_library_tests/InferResultOnly*`, among them the type-check test `compiler_tests/InferResultOnlyLabelBody`, by `Infer*Context` in both folders, and by `one_library_tests/InferCoercionShapes`."
- Meaning: unchanged. Beyond C74's `InferCoercionShapes`, three `InferResultOnly*` tests and `InferLooseJuxtContext` moved too (see "Not in owed.md").

### C75, F-250

- Old: "(`WhereBoundBesideUnboundedCompiled`)". New: "(`one_library_tests/WhereBoundBesideUnboundedCompiled`)". Meaning: unchanged.

### C76, F-308

- Old: "the family guards `NativeHelperFamilyNN32Compiled`, `NativeHelperFamilyNN64Compiled`, `NativeHelperFamilyCharCompiled` and `NativeHelperFamilyUnsignedCompiled`." New: "the family guards `NativeHelperFamilyNN32Compiled`, `one_library_tests/NativeHelperFamilyNN64Compiled`, `compiler_tests/NativeHelperFamilyCharCompiled` and `NativeHelperFamilyUnsignedCompiled`." Meaning: unchanged.

### C77, F-380

- Old: "`NumeralTryAfterDeclarationCompiled`, `NumeralTupleBranchesUntypedCompiled`; `AtomicExprNumeralArms`, `AtomicExprNumeralBody`, `TryAtomicExprNumeralArms`; `TypecaseBodyCoerceRungG`, `TryCompareCoerceRungE`, `LabelNumeralValueCompiled`;" New: "`one_library_tests/NumeralTryAfterDeclarationCompiled`, `compiler_tests/NumeralTupleBranchesUntypedCompiled`; `AtomicExprNumeralArms`, `one_library_tests/AtomicExprNumeralBody`, `TryAtomicExprNumeralArms`; `compiler_tests/TypecaseBodyCoerceRungG`, `one_library_tests/TryCompareCoerceRungE`, `compiler_tests/LabelNumeralValueCompiled`;". Meaning: unchanged. Each folder checked in the tree.

### C78, F-408

- Old: "`CoercionTieCovered`." New: "`one_library_tests/CoercionTieCovered`." Meaning: unchanged. The other names of the list stand in `compiler_tests/` (checked).

### C79, P-188

- Old: "With the comparisons' meet renamed `SQCAP` (P-189), the team's test `library_tests/ComparisonTest1.fss` then runs on the one library as written." New: "With the comparisons' meet renamed `SQCAP` (P-189), the team's test `one_library_tests/ComparisonTest1.fss` compiles and links on the one library as written; its run stops at its `asExprString` asserts (R-1559) and at its `asDebugString` asserts (R-363)."
- Before and after: the decision, that the comparison's flip is named `CONVERSE` in the one library and `INVERSE` is renamed everywhere; its reach, the one library and every use of the name; its requirement, the rename. All unchanged. Only the sentence on the team's test changed, to rung S's true words, condensed.
- Not cut only.

### C80, P-189

- Old: "where the interpreter's library spells the same declarations `SYMMETRIC_PARTIAL`". New: "... spelled ...".
- Old: "(`Library/FortressLibrary.fsi:1084-1177`)". New: "(`Library/FortressLibrary.fsi:1109-1202`)".
- Old: "With P-188, the team's test `library_tests/ComparisonTest1.fss`, whose 16 asserts write `SQCAP` between comparisons, runs on the one library as written." New: "With P-188, the team's test `one_library_tests/ComparisonTest1.fss`, whose 16 asserts write `SQCAP` between comparisons, compiles and links on the one library as written; its run stops at its `asExprString` asserts, which the prelude's `Comparison` answers by its name and the one library's does not (R-1559), and at its `asDebugString` asserts, which expect the prelude's form (R-363)."
- Before and after: the decision, that the comparisons' meet is named `SQCAP` in the one library and `SYMMETRIC_PARTIAL` is renamed everywhere; its reach, the one library, `RangeInternals` and every use; its requirement, the rename. All unchanged.
- Not cut only.

### C81, P-73

- Old: "come from Guy Steele's commit `9ce7d8189b`". New: "came from ...".
- Old: "The saturating operators are not in the interpreter's library; they come in a step of their own (R-797), before the switch-over: the prelude's swapped spellings are fixed first (P-38), the one library declares the saturating operators over the existing saturating helpers of `nativeHelpers/`, each a `builtinPrimitive` binding (P-58), and the about 65 test lines that assert the prelude's saturation (R-348) are respelled to them." New: "The one library declares the saturating operators over the existing saturating helpers of `nativeHelpers/`, each a `builtinPrimitive` binding (P-58)."
- Before and after: the decision, that fixed-width arithmetic raises `IntegerOverflow` under walk, the dotted operators wrap and the boxed operators saturate, with these spellings; its reach, both paths and the unsigned types; its requirement, the operators' meaning and spellings, and the saturating operators as bindings over the existing helpers. All unchanged. The removed words were the plan of a step that rung B took. The kept sentence is the requirement as built.
- Not cut only ("came").

### C82, P-38

- Old: "So the prelude's swapped spellings of them (R-348) take the specification's meaning, ..., and the compiled test lines that assert the swapped meaning, in eleven programs, are respelled once, so that each test means the same under either library." New: "So the prelude's spellings of them (R-348) took the specification's meaning, ..., and the compiled test lines that asserted the swapped meaning, in nine programs, were respelled once, so that each test means the same under either library."
- Before and after: the decision, that the prelude's own text is not repaired, but a piece that moves into the one library is fixed in the prelude; its reach, the prelude's moving pieces; its requirement, the fix in the prelude and the tests respelled once. All unchanged. Only the sentence on the operators reads in the past, with rung B's count.
- Not cut only.

### C83, P-163

- Old: "`FortressBuiltin.fss:409`". New: "`FortressBuiltin.fss:419`". Checked at `09528d13be`. Meaning, decision, reach and requirement unchanged.

### C84, P-184

- Old: "`Library/FortressLibrary.fss:3368-3392`". New: "`Library/FortressLibrary.fss:3460-3485`".
- The ground in owed.md is wrong: it gives `:3413`, the base line plus B's 45 lines. At the base `:3368` was already a `Matrix` operator, not `Array3.asString`. At `09528d13be`, `trait Array3` opens at `:3443` and its `getter asString()` runs from `:3460` to `:3485`. I wrote the lines that hold the getter.
- Meaning, decision, reach and requirement unchanged.

### C85, row 363

- Old: "... the debug marker lives in `asDebugString`. probe and The team's `one_library_tests/ComparisonTest1.fss:33-36` ..." New: "... the debug marker lives in `asDebugString`. The team's `one_library_tests/ComparisonTest1.fss:33-36` ...".
- Meaning: unchanged. Status unchanged.

## The fix round

The changes below came from `check.md`, `cold-read.md` and `mech-1.md`. Each provenance line in `record.apply` says what the fix round changed. Where a change above names an "Old" or "New" passage that the fix round changed again, the fix round's words hold.

### Failures of check.md, each fixed

- **C30, F-354 (subject): split.** F-354's opening is again the one before the round: "Two cold compiles of one source by one build of the compiler give the same class files, whatever else their JVMs compiled and wherever the source sits, and two runs of one compiled program stamp the same classes." The byte oracle across builds is a new entry, `F-?1` in `record.apply`, under "The harness and the gate". Its opening: "A comparison of the class files of two builds of the compiler, entry by entry, each build compiling cold its own tree, is the byte oracle that a behaviour-preserving change of the compiler changed no class." It takes from F-354, word for word: R-996's 32 of 590 classes (probe Y), K1's comparison (243 jars, the class counts), "A consolidation is checked by that comparison", the limit of 31 of 243 jars for a library compiled from another tree, and the rule of work on each side of the oracle. F-354 keeps "Wherever the source sits" holds for a program, not for a library component compiled from another tree (F-?1). F-561's "(F-354)" in its Evidence now points to the new entry. No other line means the moved claim: F-536, F-232, F-455 and PLAN.md:87 cite one build's reproducibility or its byte orders. Meaning: unchanged; each claim now stands in the entry that owns its question.
- **C55, F-522 (form).** Opening: "... without one failed link's cascade." The body keeps R-1299.
- **C63, F-563 (form).** The test list names `compiler_tests/TypecaseBinderMethodCall.fss` alone; its respelling is history (G.reserved.1).
- **C65, F-565 (fidelity, form).** New: "Of `compiler_tests/`' 1,225 test files at `2350a5d511`, 1,056 stay; of the othercompiler track's 263 JUnit tests, 105 stay; and of the library track's 86 JUnit tests, 69 stay, ... The moves leave the four compiled tracks' summed JUnit count unchanged; the three in-place expected failures of F-566 add 3." The handle became "the tests that the other rungs of climb batch 42b edited". Meaning: corrected from M2's REPORT, "The counts" (2,745 to 2,748 by the three expected failures).
- **C66, F-566 (direction).** The harness's mechanism and messages are cut; the row holds them. New: "For `tests=../tests/X`, the harness compiles and links `tests/X.fss` under the one library, and the run cannot load the program (R-1560)." Meaning: unchanged.
- **C67, F-567 (direction).** New: "its run fails the asserts at `:28`, at `LessThan.asExprString` (R-1559), and at `:33-36`, at `asDebugString`'s form (R-363)". The opening's "stopping" became "failing", for the cold reader's point. Meaning: unchanged.
- **C68, F-140 (form).** The sentence that listed `sizeOutOfKind`'s callers with their lines is cut (question 5). Rung Z2's REPORT, sections 3 and 4, which the Detail names, holds it.
- **C69, F-569 (direction).** New: "Under walk, an operator that the one library declares at top level, as `BOXTIMES`, passed for an `opr` parameter, finds no matching overload (R-1519)." I did not take the checker's words "a call of a functional method inherited through an `opr` parameter": no source that I read says so.
- **C72, F-97 (fidelity).** New: "... and step 7 does not try the 3 under the one library; the onelibrary track holds R-1277's and R-747's programs there as expected failures (F-566, a gap held in place), and R-1482's has a ledger note". The Detail now names the review's section 5 for the list's counts.
- **C76, F-308 (direction).** The sentence that named the skill is cut.
- **C80, P-189 (fidelity).** New: "... compiles and links on the one library as written; its run stops at its `asExprString` asserts (R-1559) and at its `asDebugString` asserts (R-363)." Not cut only. The decision, where it applies and what it requires are unchanged.
- **C85, row 363 (direction).** New: "By the curator's decision, a debug marker belongs in `asDebugString`, not in the printed form." in place of the citation of a POSITIONS entry.
- **mech-1.md:** "openings with a number: F-522" is fixed by C55's fix. Every other check passed.

### The cold reader's points, in the entries that I wrote

Reworded or answered:

- F-48: "beside another argument" became "compared with another argument at the same position". The gating `XXX` test is said to pass because its program is refused.
- F-67: "a call that leaves a size unknown is refused" against P-40. The entry now says that a call that leaves a size among its static arguments unknown is refused at the call, the worker's reading of P-40 that the rung's judge kept (`compile-ladder/rung-nat-checker/REPORT.md`, decision 3). "four numbers" became "a static parameter of a numeral coercion".
- F-522: the 90.3 % against the 112 programs. The entry now says that the 112 that fail again are among the 238 failures left (probe X's REPORT, section 2).
- F-562: the opening read as the opposite of the body. It now says "unless the call writes its static arguments". The quoted message stays as the code writes it.
- F-354: the counts of the frames fix (887) and the probe's registry (918) are cut; F-536 holds them. The landed 887 at version 69 stays. "Limits of that trial" now names the trial.
- F-565: "a live text" said in words. 'OK (522 tests)' is said to be the run of the listed tests in one JVM, with `OneLibraryComponents.test` first (M1's REPORT). The counts now say which unit each counts.
- F-140: the list of sizes that compile and raise is said by its callee, as R-1408's claim gives it.
- F-547 and F-561: "a walk over" became "a traversal of", since walk is the interpreter. F-547's entries of `PostfixSize` are said in words. F-561's "the design documents" are named, `representation-design/` (K1's REPORT, its precedent line).
- F-563: "The choice a later worker would get wrong", which named no choice, became the fact that what a type provides is read in four places, each apart.
- F-564: the dotted call that the compiled checker refuses is named, `x.m(n, n)`.
- F-569: `NN32`'s saturating product, read in the code at `09528d13be`: `simpleUnsignedIntArith.java:138` saturates where the 64-bit product has any of its high 32 bits set. New: "`NN32`'s saturates wherever the product leaves 32 bits, also where it reaches 2^63 (`simpleUnsignedIntArith.java:138`, read in the code)". Meaning: the old words could be read as a threshold of 2^63; the code's threshold is 32 bits.
- F-366: "where the declaration that fits has a numeral at a parameter" said as the numeral standing at that declaration's parameter.
- F-378: "the shape ... compiles and runs against the prelude" now says that a program in that shape does so, with its test. The rung's problem was the planner's `PTupleIndex.fss` under the prelude (`rung-tuple-parameter/REPORT.md`, its header).
- F-435: "two of one key" is given F-405's key in words. "an extending object reads" is said as the load check's reading.
- F-32: "live" bound to the count's own method.
- F-122: "no green test" said for either library.

Left, each with its reason:

- F-557, F-87, F-250, F-320, F-380 and F-408, and P-163 and P-184: a citation alone changed them, and the clause on findings keeps them as they stand.
- F-32: "owner", and 449 against 430. The 449 is the dated count of `a1f8c4b8b`, quoted from its source; each count names its commit.
- F-67: `dim` and `unit` kinds. The claim names the kinds that the checker refuses to infer; the skill's list of kinds is the skill writer's.
- F-366: "this builds P-173's rule that a numeral at a call takes its default as the last resort" against the example `1.0 s`. No source that I read settles it. The wording stays, with a question below.
- F-366's opening, "only one that its own coercion reaches": the opening is the entry's claim as it stood, and C32 did not touch it. "Only one" reads as "only a declaration that" in context.
- F-562: `Formula.reduce` and "the first branch of an `Or`". They are names in the checker's code (`Functionals.scala`), which a worker who changes the inference reads there.
- F-354: the code generator's terms (finder, narrowing bridge, closure table, orphaned functional method, instance-table field) and "stamp". See "Terms".
- F-354: the counts that differ between trials (241 and 242 classes; 2,194 and 2,196). Each count is of its own trial, at its own commit; the entry names each.
- F-561: "the closure field's second form". It names a form that the change removed; the REPORT's section 1, which the Detail names, holds it.
- F-565: a bare test name after a `compiler_tests/` path. The question is how to read the record's lists, a rule of reading that belongs in a skill. See "For the skill writer".
- P-38, P-73, P-188, P-189 and P-197: the points the reader raised (the time that "Then" names, why the `Maybe` block is named, "everywhere", what is built and what is left) are in sentences that the tree did not make false. By the curator's rule of 2026-10-31, a POSITIONS change rewrites only such a sentence.

## Not in owed.md

- F-?1, split from F-354 under C30 at the checker's word (subject): the byte oracle across two builds. F-561's pointer is repointed to it.
- F-48, changed with C4. C4 asks for F-48's clause on code generation "if F-48 lacks it", so this is within C4; it is named here because F-48 is not a home of owed.md.
- F-87 (C74): besides `InferCoercionShapes`, the moved tests `InferResultOnlyAfterLocalDecl`, `InferResultOnlyCoerced`, `InferResultOnlyTypecaseBranch` and `InferLooseJuxtContext` stand in `one_library_tests/`, so the patterns `compiler_tests/InferResultOnly*` and `Infer*Context` no longer named every gating test. I named both folders. Ground: `git ls-files` at the worktree.
- F-354 (C30): after the split, F-354 keeps one "The choice a later worker would get wrong" sentence (the loop over a set). The oracle's rule went with the oracle to the new entry.
- F-547 and F-140 (C68): the merge's targets, as C68 names them.
- C84's line: owed.md gives `:3413`; the getter is at `:3460-3485` (above).

## For the skill writer

- `.claude/skills/fortress-repo/references/compiler.md:51`: "Its `BOXPLUS`, `BOXMINUS`, `BOXDOT` and `BOXCROSS` wrap. Its `DOTPLUS`, `DOTMINUS` and `DOTCROSS` saturate, ... It declares no `DOTTIMES` (ledger R-348)." False against F-569 and F-132 (C143).
- `.claude/skills/fortress-repo/references/compiler.md:37`: "The case on record is the saturating and wrapping operators, whose spellings the prelude swaps (ledger R-348, P-73)." False against F-569 and P-73 (C144).
- `.claude/skills/fortress-repo/references/tests-writing.md:58`: the bullet on `one_library_tests/` lacks the moved team tests and the in-place expected failures of programs of other folders. Short of F-565 and F-566 (C149).
- `.claude/skills/fortress-repo/references/records.md`: the cold reader could not tell the folder of a bare test name after a `compiler_tests/` path in an entry's list. The record writes each moved test with `one_library_tests/`, and a bare name reads in the folder of the last path before it (the rule of climb batch 42b's rung M1). No passage states this rule. Against F-565.
- `.claude/skills/fortress-repo/references/tests-writing.md`, the definition of an `XXX` test as a recorded defect: an `XXX` test can also hold a correct refusal, passing because its program is refused (F-48, F-140). The cold reader found the two in conflict.
- `.claude/skills/fortress-repo/references/compiler.md`, the list of constructs that the code generator has no case for, which names an array literal: the cold reader found it in conflict with F-380's array-literal claims. F-380 was not rewritten here (its folders only), so this is listed, not judged.

## Terms

- step 7, step 7's list: the gate's step that runs the interpreter's suite compiled, and its list `suite-compiled.tsv`. Used in F-97, F-522, F-565.
- track (the compiler, othercompiler, library and onelibrary tracks): the parts of `ant testFast`. Used in F-522, F-565.
- the move's rule, its clause 5: the rule by which a test moves onto the one library (`coordinator/CLIMB-BATCH-42.md:873-887`). Used in F-565.
- spread form: a tuple parameter passed as its elements. Used in F-378, F-561.
- real gap: a failure that is a ledger row, not a prelude-only name. Used in F-97, F-522, F-565.
- stamp, stamped classes: the classes that the class loader makes from templates at run time. Used in F-354, F-140 and the new entry split from F-354.
- the code generator's finder, narrowing bridge, closure table, instance-table field and orphaned functional method. Used in F-354.
- rung: one unit of work in a climb batch. Used in F-522, F-565, F-561.

## Decisions not taken

- F-354 (C30): the fix round split off the byte oracle across builds, as the checker asked. F-354 still holds the reproducibility of one build's compiles, its byte orders and the loader's stamped classes. Alternatives: a further split of the byte orders and of the stamped classes into entries of their own; or the two entries as they stand now. I kept two entries, since the check asked for this split alone.
- F-522 (C55): the inventory's measurement is now mostly history, since two of its rungs landed. Alternatives: keep it as the measurement of its day (done); or remove the entry, its classes and figures going to the history, with F-565 and F-97 holding the present. A removal changes what the coordinator reads when planning the move's next rungs, so I kept it.
- P-188 and P-189 both state where `ComparisonTest1`'s run stops. Alternatives: keep both (done, the fewest words for each); or have P-188 point to P-189. That would change P-188 beyond its false sentence.

## Questions for the curator

- F-366 says that it "builds P-173's rule that a numeral at a call takes its default as the last resort". Its example is `1.0 s` for `s: ZZ32`, which checks against the one library at `RR64`'s juxtaposition, so the numeral keeps its default. A reader takes "last resort" to mean that the default comes last, and cannot match it with the example. Does your rule mean that a numeral's default is taken only where no coercion of the numeral reaches a more specific declaration? Until you answer, the entry keeps its words.
