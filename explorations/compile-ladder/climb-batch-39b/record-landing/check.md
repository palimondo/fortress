<!-- The record-landing workflow's check of climb batch 39b's first round (worktree at b9bc77376): each change of owed.md, and each line of the writers' "Not in owed.md", against its ground, by coverage, fidelity, form, subject, direction and routing, with each failure's correction, then the failures of mech-1.md. -->

# The check of the first round, climb batch 39b

Read: `owed.md`; `record.apply`, `rows.rewrite`, `cut-only.txt`; the two reports; `mech-1.md`; `git diff b9bc77376 -- explorations/ ':!explorations/coordinator/PLAN-history.md'`; the rows that the changes name in `rows.md`; the reports and tests that the grounds cite. "Added" lists the sentences that the round added to an entry, each with the question of "What an entry is" ("The pass", step 5) that keeps it: Q1 another home holds it (a pointer), Q2 a worker acts otherwise, Q3 a misreading without it, Q4 its evidence or report section.

## FACTS: the pass

**C1** (F-37 split, its moved claim into F-380). Split done: F-380 holds "So a `typecase` that is a whole function body, whose clause values are numerals, compiles and runs (`compiler_tests/TypecaseBodyCoerceRungG`)"; `facts-extract.sh 'F-37+'` lists no entry that points to F-37. Added: "Not run: a `typecase` ... at a size ..." (Q2, rewrites the limit in the present); "Without a size such a body runs (F-380, ...)" (Q3).
- FAIL, direction. Passage: "R-340 holds the shapes that crash code generation, 'Error trying to close method scope'." The entry restates R-340's message, which only the row holds ("What an entry is": "Only the row holds the gap's error message"); and the sentence no longer says that the sized body is one of R-340's shapes, as the old "(R-340, a crash, ...)" did (rows.md row 340: "Shapes, measured before ..., not run since"). Correction: "Not run: a `typecase` that is a whole function body at a size, whose clause values are numerals, one of the shapes that crashed code generation when last measured (R-340)." and cut the message.

**C2** (F-53). Pass: unchanged; its gate figures stand.

**C3** (F-92). Pass. Added: the scope "Under walk" and "(observed in ...)" (Q4, the kind); "walk refuses ..." (Q3, the path); "The compiled checker refuses `(1,2) < (1,2.5)` under both libraries (R-1380)." (Q2; rows.md row 1380: step 7, both libraries). One subject, the order on pairs, triples and the comparison values.

**C4** (F-128). Pass: one subject, one opening, limits by row with their words, no skill, no status.

**C5** (F-129). Pass. The clause now "runs, instantiated when the call runs (F-456, the compiled call at an opened size)" (Q1); R-1369 is F-456's.

**C6** (F-137). Pass for the change asked: F-459's claims and tests are in, the sentence that rested on F-459 is gone. Added: the meeting of a type parameter's values (Q2); the expected type at a typed binding, a top-level variable, a field, an assignment and a declared return (Q2); the `id` and `idg` results (Q3); the five `XXXExpectedType*Walk` limits and R-706 (Q2). The evidence of the `idg` sentence is the failure listed under the entries writer's "Not in owed.md", line 1.

**C7** (F-181). Pass. The skill sentence cut (no live line cites it); the clause a pointer to F-456 (Q1). One subject.

**C8** (F-228). Pass. "since walk does not read the checker's types (P-12, walk's use of the checker's types after the switch-over)" (Q3) states the present, with P-12 as the decision and its subject.

**C9** (F-240). Pass: unchanged.

**C10** (F-251). Pass. "walk refuses a foreign element at load" (Q3, the path and the place, as the test's `load_exception_contains` shows); the line numbers left to rung B's report.

**C11** (F-270). Pass. Pointer to F-456 (Q1); R-1370 stays, the checker's.

**C12** (F-307). Pass. "By the code, ..." (Q4, the kind); the line numbers left to the report.

**C13** (F-342 split, walk's claims into F-341). Split done: F-342 keeps the checker's halves; F-341 takes walk's refusal at the default and the join of numerals alone. Added to F-341: "Where walk takes a radix-point numeral's default, at an untyped binding, a parameter or a varargs element, it refuses one that rounds to an infinity at `RR64` (...)" (Q2, Q3; rung W's REPORT.md section 1, `atDefault` at `forLValue`, `getValueNull`, `buildEnvFromParams`); "A join whose results are numerals alone ... (R-1317) ..." (Q2).
- FAIL, fidelity (the sort's omission, which the writer names in "Decisions not taken", 4). Passage, F-341: "a folded constant at a library number type converts from its exact value, outside the coercion; a numeral out of the type's range, one that rounds to an infinity at `RR32` or `RR64`, ... is refused there when it runs", with `NumeralFoldedRoundsToInfinityWalk.fss` among its tests. Source: R-1376, filed by this batch (rows.md row 1376): "under walk a constant that the numeral fold makes and that rounds to an infinity at `RR64` is that infinity, with no error: ... `e: RR64 = -1.5 TIMES 10^400` binds `-Infinity`" (rung W's REPORT.md section 7). The entry lets a reader conclude that every folded constant that rounds to an infinity at a typed place is refused. Correction: add to F-341, after that clause, the limit "a constant that the fold makes from a product or a power, as `e: RR64 = -1.5 TIMES 10^400`, binds the infinity with no error (R-1376)"; its test stays, for the form it shows (`wide: RR64 = 10^400`).
- FAIL, form. Passage, F-342: "... Source: ...; `CoercionOracle.buildCoercion`. It builds P-173's checker, ... A `typecase`'s selector is a place that fixes no type, so a numeral there takes its default (`compiler_tests/NumeralTypecaseSelector`). Tests: ...". A further claim stands after the entry's source and the decision that it builds ("its body's parts in their order"). Correction: add "a `typecase`'s selector" to the list of places that fix no type in the third sentence, and `NumeralTypecaseSelector` to the tests; cut the late sentence.

**C14** (F-368 split, its checker claim into F-448). Split done: F-448 holds "As a tuple's element at a tuple type that names an array type, ... accepted too (`one_library_tests/OneLibraryNumeralArrayInTuple`, `typecheck`)"; the opening widened to walk's array literal, declared or not; the departure from `aggregate.tex` stated and marked "a worker's choice, which the curator has not decided (... decision 4)" (the review's section 3: W1 (D), not his decision). Added: the places that declare the element type (Q2); the argument's case (Q2); the untyped literal's meeting (Q2); the departure, marked (Q2); R-12 (Q2, a silent wrong value).
- FAIL, fidelity (less than the source). Passage, old: "at `ZZ32[2]`, for a variable of tuple type and for a tuple binding over an `if` (`tests/TypedTupleArrayLiteralWalk.fss`)"; new: "Inside a tuple bound at a tuple type, `Coercions.coerceTuple` builds the literal at its element's array type ...". The case of a tuple binding over an `if` is gone, while F-137 now says that a type "does not pass through an `if` ... to a call", so a reader concludes that the `if` case is not built. Source: `tests/TypedTupleArrayLiteralWalk.fss:7`, `(arr, n): (ZZ32[2], ZZ32) = if flag then ([4 5], 6) else ([7 8], 9) end`. Correction: "Inside a tuple bound at a tuple type, also over an `if`, ...".
- FAIL, form. The body's parts are out of order: after how it works (`getValueNull`, `topLevelArray`) and what it means (R-1245) come further claims (the tuple, the argument, the untyped literal), then the worker's choice, then a defect (R-12), then a further claim, "A `var` bound in a block to a literal is mutable". Correction: the claims first (the places, the tuple, the argument, the untyped literal, the `var`), then the top level's mechanism and the declared size, then R-1245's meaning, then R-12, then the worker's choice, then Tests.

**C15** (F-373). Pass: the duplicate cut; the departure's clause keeps it.

**C16** (F-376). Pass. The trait's parameters folded into the sentence on how it works; the bare list of rows given its words (Q1, record.md's pointer rule), each matching its row (R-307, R-1366, R-1367).

**C17** (F-377). Pass: one subject, limits by row, the read-in-the-code limit marked, each worker's choice marked, no skill.

**C18** (F-378). Pass: one subject; the new claim and R-1368 hold by rows.md rows 1171 and 1368.

**C19** (F-393). Pass: "does not capture".

**C20** (F-426). Pass: the line number left to the report.

**C21** (F-443). Done as asked: R-1378, R-1379, R-1380 in, R-1369 to R-1371 by a pointer to F-456 (Q1), the evidence and the detail name step 7 and RECORD.md (Q4). Added: R-1379's sentence (Q2); R-1378's and R-1380's clauses (Q2).
- FAIL, coverage (the sort's omission). Passage: "A run dies at: ... and `every` of a rank-2 left range, as `((0,0)#).every(-1,-1)` (R-1280)." Source: R-1280 as C50 widens it, "a call of `atMost` at `Range`'s descriptor dies on some compiles", and R-996, the draw (the review, section 6: `tests/Array2SliceAtNonzeroBase.fss:15`, `AbstractMethodError`). F-443 lists where a compiled run dies, and omits the case that turned the gate red. Correction: "... and `every` of a rank-2 left range, as `((0,0)#).every(-1,-1)`, and on some compiles its `atMost` at `Range`'s descriptor (R-1280, R-996)".

**C22** (F-444). Pass. "still" cut; "it builds P-182, ..." (Q3, record.md asks the decision that a choice builds); the arm and the forwarder stay marked as read in the code.

**C23** (F-448 split, its moved claim into F-339). Split done: F-339 holds the fold in the orders of `fortress typecheck`, the `typecheck` key and `fortress desugar` (rung B's REPORT.md section 1: "the four that run `TYPECHECK` now all fold before it"); F-448 keeps "checks under `fortress typecheck` too (F-339, the fold before the checker)" (Q1); "(F-457)" gone from the opening. Added: the pointer to F-380 (Q1); the tuple case (Q2); R-1378's limit (Q2).
- FAIL, direction. Passage: "Limit: an argument is checked without its parameter's type, so a numerals' literal as a call's argument ... is refused, ... (R-1378)." The clause before "so" is R-1378's cause, which only the row holds (its notes: "an argument is checked without its parameter type, as R-1374's folded quotient is"). Correction: "Limit: a numerals' literal as a call's argument at a parameter of a wider element type is refused, as `sumA([1 2 3])` for `sumA(a: RR64[3])`, which walk builds at `RR64` (R-1378)."

**C24** (F-450). Done as asked: the first "now that" and "R-1335 is fixed" gone (no live line cites the latter).
- FAIL, form. Passage: "whether a run passes the mask, now that a matrix that the library builds loads (F-453, the library's matrices with the verifier on), is not measured." "now that" is the same state word that C24's ground cuts (record.md: "no words that ... state"), kept by the writer ("Decisions not taken", 3). Correction, the writer's own alternative: "whether a run passes the mask is not measured; a matrix that the library builds loads (F-453, the library's matrices with the verifier on)."

**C25** (F-451). Pass: "is not measured".

**C26** (F-455). The sort's pass found "nothing false".
- FAIL, coverage (the sort's omission). Passage: "Limits: ...; a declaration of a trait not below the inherited one's is not bridged to, as `LeftRange2D`'s `every` (R-1280)." Source: the review, section 6, and rows 996 and 1280 as C49 and C50 rewrite them: for `atMost`, `narrowingBridges` keeps the first of two candidates neither below the other, in an identity-hash order, so `Range2D`'s `atMost`, whose type is not below the inherited one's, is bridged to on one compile and not on another (`CodeGen.java:1574-1577`; two compiles of the base drew both). The limit, as written, is false for `atMost`. Correction: "a declaration whose return type is not below the inherited one's is not bridged to where it is the only candidate, as `LeftRange2D`'s `every` (R-1280); where it ties with the inherited declaration, neither below the other, the bridge follows the identity-hash order, so `LeftRange2D`'s `atMost` runs on one compile and dies on another (R-996)."

**C27** (F-456). Pass. "the ten programs of the compile ladder that stopped at load at such a size, as `V01Vec` and `V20Heads`, observed once on rung S's code, `ac5c0f3140`" (Q4; rung S's REPORT.md, "The ladder": ten programs at "load, R-1173", each "runs"); the limits read in the code stay marked.

**C28** (F-457 merged into F-380). Merge done: `record.apply` holds `merge F-457 into F-380` with F-380's new line; `facts-extract.sh 'F-457+'` finds no pointer, `git grep` none in the record, the ledger, PLAN, the queue or the skills. F-457's parts at their owners: the meeting rule and R-1373 in F-380; the type parameter's meeting in F-73; the folded quotient and R-1374 in F-339; its tests at F-380, F-448, F-339 and F-342; `preDefault` in F-73. Added to F-380: "This holds in every result position: ..." (Q2); the moved `typecase` body (Q2); "Where no type reaches, the results of a join meet by one rule: ..." (Q2); the pointers to F-342 and F-73 (Q1); R-1373's limit (Q2); "Source, read in the code" (Q4). Added to F-339: the orders (Q2) and the folded quotient at a declared float type with R-1374 (Q2).
- FAIL, fidelity (more than the evidence). Passage, F-73: "With no expected type, a type parameter whose arguments hold numerals meets them by the rule of a join (F-380): numerals alone at their narrowest default, ...". Source: R-1380, filed by this batch (rows.md row 1380): in `(1,2) < (1,2.5)` the pair order's `B` has the numerals 2 and 2.5 as elements of its arguments, "which the rule does not reach (not traced)", and the checker refuses the call under both libraries. Correction: add "; the rule does not reach numerals that stand as elements of a tuple argument, as `(1,2) < (1,2.5)` (R-1380)".

**C29** (F-458). Pass. One claim in the opening; walk's evaluation (Q2, with R-1318) and the visitor on neither path (Q2, the choice a worker would get wrong) in the body; the line numbers left to the report; `Evaluator.forAssignment` is the member at the cited lines.

**C30** (F-459 merged into F-137). Merge done: `merge F-459 into F-137` with F-137's new line; `facts-extract.sh 'F-459+'` finds no pointer. F-459's array literal claims are in F-368 (C14); its join and the folded quotient's limits in F-341.
- FAIL, fidelity. Passage, F-341: "At a typed binding, an assignment, a field, a parameter, a declared return type and a coercion it converts ...; a folded constant at a library number type converts from its exact value, outside the coercion;" beside the moved "A folded quotient of integer numerals converts from its exact value at a typed binding, an assignment and a declared return type only, not at a parameter (...; `XXXFoldedQuotientAtParameterWalk.fss`)" and "a folded quotient joins with an integer numeral at the taken numeral's default (`tests/XXXNumeralJoinQuotientWalk.fss`)". The first clause says that a folded constant converts at a parameter, which the second denies for a quotient; and the two cases from F-459's "Limits:" now read as claims, though their tests are expected failures (`XXXFoldedQuotientAtParameterWalk.fss` asserts `g(7/2)` is "RR64 3.5"; `XXXNumeralJoinQuotientWalk.fss` asserts "QQ 1"). Correction: narrow the first clause, "a folded constant at a library number type converts from its exact value, outside the coercion, a folded quotient of integer numerals only at a typed binding, an assignment and a declared return type", and write the two cases as limits: "Limits: a folded quotient at a parameter is not converted (`tests/XXXFoldedQuotientAtParameterWalk.fss`); joined with an integer numeral, it takes the taken numeral's default (`tests/XXXNumeralJoinQuotientWalk.fss`)." No row holds either: list them in the report for the coordinator.

## POSITIONS: the pass

**C31** (P-29). Pass: no skill, no status; its tension with P-30 is C101's item.

**C32** (P-30). Pass. Cut only (`words-subset.py`: pass). Decision, before and after: the check of microGPT under walk after a batch takes less than two minutes. Where, before and after: the three quick programs at once, by the commit stage, outside the gate. Requires, before and after: under two minutes, "there to spot a major performance regression". Before: "... less than two minutes.** A batch is a set of tasks, ... land together. The two minutes are the curator's limit for the check's three quick programs run at once, raised from one minute when the Fable form of C5 joined C4 and the APL program; the limit ..."; after: "... less than two minutes.** The two minutes are the curator's limit for the check's three quick programs run at once; the limit ...".

**C33** (P-87). Pass. Cut only. Before: "Decision D, still open and returning after the switch-over with the other array decisions (P-85), is such a diff"; after: "Decision D, returning after the switch-over with the other array decisions (P-85), is such a diff". His decision, its reach (the three programs and their vocabularies) and its requirement (no operator replaced by a call; a diff before a model line changes; nothing of decision D before microGPT compiles) unchanged.

## Entries that the landing made false

**C34**, **C35** (F-452). Pass. Before: "which `PreTypeCheckDesugarer` runs under both `Shell.useCompilerLibraries` and `useInterpreterLibraries`," and "the compiled run of the unsized array's write dies at the array's size read at run time, before the assignment (R-1173)"; after: "runs under the compile command, under either library, and not under walk (F-458, which path desugars an assignment)," and "whether the compiled run of the unsized array's write runs is not measured, a size read at run time running compiled (F-456)". Both as their grounds (R-1173 closed; `Shell.java:270-272`, `:432-433`).

**C36** (F-453). Pass. "The arm calls the member at its elements' descriptor, which the one library's matrices answer (F-378, ...; `one_library_tests/OneLibraryRunMatrixRead`)" (Q2), out of the limits; R-1171 closed by `c27be3936`.

**C37** (F-420). Pass: writer none, the clause true as written.

## POSITIONS sentences that the range made false

**C38** (P-76). Pass. Cut only. Before: "... by its value (F-341). Walk gaps: coercion through tuple and varargs parameters (R-395, R-511 and R-1249)."; after: "... by its value (F-341)." The decision, its reach (both paths) and what it requires unchanged; the three rows closed by `0bd4e6a5b`.

**C39** (P-173). Pass. Cut only. Before: "holds 1/2 and 3/2 (the checker refuses both, R-1151)."; after: "holds 1/2 and 3/2." R-1151 closed by `ea661910b`.

**C40** (P-151). Pass. Before: "move into `List` (R-799)."; after: "move into `List` (F-251 holds them there)." The decision unchanged; F-251 states `addLeft` and `addRight` "`List`'s alone" (the sort's ground).

**C41** (P-10). Done as asked. Before: "(P-30: the check's limit of one minute;"; after: "(P-30: the check's limit of two minutes;". Decision and reach unchanged.
- FAIL, direction. Passage: "(P-30: the check's limit of two minutes; what the check runs: the `fortress-repo` skill, `references/interpreter.md`, "The model program")". The entry names a part of a skill ("An entry's text names no skill or part of one"); the sentence is the one this change rewrites. P-30 states what the check runs (`mg-run.sh`, the quick versions of the three programs). Correction, a cut that changes no decision: "(P-30: the check's limit of two minutes)".

**C42** (P-45). Pass. Before: "and no line of microGPT's two programs changes"; after: "and no line of microGPT's three programs changes". The decision is unchanged; what it requires now reaches the Fable form of C5, by his word of 2026-12-08 22:18 UTC, "When I tell you to add C5 the same way we have C4 and the APL version of C4 to the landing, like all the same things should apply" (entries.md, P-87's block of 15:09Z), as P-29, P-30 and P-87 already read it ("The model is microGPT's three programs").

**C43** (P-27). Pass. "as both microGPT programs do" to "as the microGPT programs do"; decision and requirement unchanged.

**C44** (P-170). Pass. "and both microGPT programs import `System`" to "and the microGPT programs import `System`"; the reason now covers the Fable C5's quick checks.

## Gap-ledger rows

**C45** (row 25). Pass. "Compiled, it checks and runs (`compiler_tests/NatOpenRun`)." agrees with F-456.

**C46** (row 705).
- FAIL, fidelity. Passage: "Walk takes an expected type only at a typed binding, a field, an assignment or a declared return, not at an argument." Source: F-137, the owner of walk's inference: "A typed binding, a top-level variable, a field, an assignment and a declared return type pass their type to the call at their tail"; rung W's REPORT.md, "9. Decisions", 2, names the top-level variable among the new sources. "only" excludes a place that takes it. Correction: "Walk takes an expected type only at a typed binding, a top-level variable, a field, an assignment or a declared return, not at an argument." (22 characters more; the row is 1,109 of its 1,200.)

**C47** (row 1245). Pass. The new sentence agrees with F-448 ("accepted"); the stop is R-1245's own.

**C48** (row 1329). Pass. "Walk converts the `1` to `ZZ64` (the audit's cells va.5 and va.6, run on rung W's code, `5e2db81f39`)" (rung W's REPORT.md section 5: va.5 `ZZ64 1`, va.6 `ZZ64 7` and `ZZ64 1`); agrees with F-137.

**C49** (row 996). Pass. The claim and the notes give the site (`CodeGen.java:1574-1577`, `MultiMap.java:142-145`), the effect on which method a bridge calls, the two draws of the base's code and the delisted program, as the review's section 6 does; "No site traced" and the history cut; the status and the reproducer kept. The behaviour that it states makes F-455's limit false (C26) and F-443's list short (C21).

**C50** (row 1280). Pass. Widened to `atMost` at both descriptors, naming `tests/Array2SliceAtNonzeroBase.fss:15`, the library's repair widened, siblings R-996; matches the review's section 6.

**C51** (row 1380). Pass. "(P-173)" cut, the rule in words; "F-457's meeting rule" now "the checker's meeting rule"; "Review-queue item 527 answered `true`" now "The answer is `true`". Its behaviours agree with F-92; F-73 says more than this row allows (C28).

**C52** (row 1378). Pass. "(P-173)" cut; the rule in words; agrees with F-448 and F-368.

**C53** (row 1379). Pass. "The call should instantiate `T` at the narrowest type into which every element coerces, and convert each." states P-74 in words; agrees with F-137.

**C54** (row 1376). Pass. "(P-173)" cut. Its behaviour is right and F-341 departs from it (C13).

**C55** (row 1374). "(F-339)" cut, as asked.
- FAIL, fidelity (the row read whole). Passage: "Walk refuses both (R-1316)." Source: F-341, the owner of walk's numeral: "A folded quotient of integer numerals converts from its exact value at a typed binding, an assignment and a declared return type only, not at a parameter (`tests/FoldedQuotientAtRR64Walk.fss`; `XXXFoldedQuotientAtParameterWalk.fss`)"; R-1316 closed, walk's half by `0bd4e6a5b` (rows.md row 1316). The sentence was written on rung N's code, before rung W landed: walk now converts the second case, `9007199254740993/2` at a binding of `RR64`, and the row points to a closed row as if it held a gap. Correction: "Walk converts the second at a binding from its exact value, and not the first at a parameter (`tests/XXXFoldedQuotientAtParameterWalk.fss`)."

**C56** (row 1377). Pass. "P-151" cut; agrees with F-251.

**C57** (row 1370). Pass. "(P-51)" cut; agrees with F-270 and F-456.

**C58** (row 1317). Pass. "walk takes the checker's static types only after the switch-over" states P-12 in words; its join sentence agrees with F-341.

**C59** (row 1274). Pass. "(P-151)" cut; agrees with F-251.

**C60** (a new row). Pass: not filed, and the entries report names it as left, with its reason (C142's run on the landed build first, by the rule of `a0cfc66722`) and its draft.

**C61** (row 1364), **C62** (row 1359). Pass: writer none.

## PLAN.md

**C63** ("Runs."). Pass. Run 2's three 7 of 7; the four programs since run 2; "After run 1, 27 of the ladder's 53 programs ran compiled as written (`compile-ladder/plan-39/probes/ladder-after-run-1.md`, on `ed7fe1a9a3`)" (the file's header: "on ed7fe1a9a3"); the count after run 2 the coordinator's.

**C64** ("The live thread."). Pass: "At the last landed gate, climb batch 39b's (`2f1b01c2d`, ..." in the form that the page's script reads; the last review named.

**C65** ("Landed."). Pass: twenty-seven batches, to `2f1b01c2d`.

**C66** ("Next.").
- FAIL, routing. Passage: "Before its launch come the steps of run 2's review (...): R-996 and R-1280 rewritten in the ledger, the checker's acceptance of `idg(0.5)` ...". The rewrites of R-996 and R-1280 are C49 and C50 of this landing (the review's steps due, item 2, "owed now"), done in the same commit, so the line lists as due a step that the commit has done. Correction: cut "R-996 and R-1280 rewritten in the ledger,"; the rest stands.

**C67** (step 2's heading). Pass: writer none.

**C68**, **C69**, **C70** (lines 46 to 48). Pass: moved word for word under "Phase 4. The switch-over", each closed by `c27be3936`.

**C71** (line 49). Pass: rewritten to its open part, the ladder on run 2's landed build, its count reported to him.

**C72** (line 50). Pass: writer none.

**C73** (the batch's own line). Pass: moved; PLAN-history holds "- **Climb batch 39b**, phase 4's 27th batch, landed 2026-12-09 at `2f1b01c2d`; its review is `reviews/batch-39b-review.md`." in the landed form; PLAN keeps no line of 39b in its phase.

**C74** (line 56). Pass: writer none.

**C75** (step 3). Pass: the R-1173 sentence cut.

**C76** (Q-walk). Pass: rewritten to `asif`, R-437's walk half and R-1083.

**C77** (the numerals' line). Pass: rewritten to the audit's R-1329, which run 3's rung D takes; R-1318's walk half and R-1317's if.11 stand on the walk line and Q-walk.

**C78**, **C79** (lines 87, 88). Pass: moved.

**C80** (the triage's 33 fixes). Pass: writer none.

**C81** ("The checker:", R-1295's clause).
- FAIL, routing. Passage, cut: "R-1295, a numerals' array literal with a value or a negated numeral, beside R-1151 and R-1245;". R-1295 and R-1151 closed, but R-1245, the code generator's array literal, is open (`facts-extract.sh 'ledger:1245'`; C47), and this clause was its only line in PLAN (`grep R-1245 PLAN.md` at b9bc77376: line 96 alone; now none). The routing's step 2 files every open row with a batch or on a line of PLAN; `CLIMB-BATCH-39.md` lists it under "Left". Correction: put R-1245 on the code generator's line (PLAN.md:93), as "R-1245, an array literal, which the checker accepts against the one library and the code generator has no case for", and give the line in the report.

**C82** (the checker's `idg` row). Pass: one sentence on the checker's line, the row without a number until it is filed.

**C83** (the walk line). Pass: writer none.

**C84** (the code generator's line, R-996 and judge-gate.2). Pass: both left the line for the line of climb batch 39c (see the routing writer's "Not in owed.md", PLAN.md:48).

**C85** (the `namesStaticParameter` probe). Pass: the clause cut; rung S ran it.

**C86** (line 99, R-1333).
- FAIL, routing (the cause of `plan-moves.py`'s failure). The move of line 99 took the line break before line 100 too: PLAN.md:93 now ends "... so that the team's test checks its compile again.- The library: R-1273 with R-1159's open-range half ...", so the library's line, which stays (C87), runs on inside the code generator's line. PLAN lost a line, and `plan-moves.py` reads line 100 as taken out of PLAN. Correction: restore the line break, so that "- The library: R-1273 ..." stands as its own line (PLAN.md:94), word for word as at b9bc77376.

**C87** (the library's line). Pass as the sort gave it; its line's break is C86's failure.

**C88** (test edits). Pass: writer none.

**C89** (R-701's line). Pass: the sentence cut.

**C90** (phase 5, the APL base's `typecase`). Pass: "which other shape of R-340 the base meets is not traced".

**C91** (line 210). Pass: moved under "Off the path, parked".

**C92** (line 214). Pass: R-1025's clause cut.

**C93** to **C99**. Pass: writer none.

## The review queue

**C100** (item 30). Pass. "Landed:" gains the compiled call at an opened size (F-456; `compiler_tests/NatOpenRun`); "Its cost:" gains "the code generator's call at an opened size, which another way also undoes"; the default "way 4a, as built" and "Needed by: the switch-over" kept; the item stays open in (b).

**C101** (item 649). Pass. In (b), "How batches run": what is asked; the default "as P-30 reads", which the record holds (P-30, and PLAN-history's "The timed pairs of the walk check dropped, 2026-10-23"); the other way, its cost and its home; "Needed by: climb batch 39c's commit stage, which runs the walk check (set by the landing workflow)"; consequential, as the sort sets it. His quote matches `BOOT.md`, "His word of 15:07:33 UTC on 2026-12-09"; P-29's and P-30's quoted words match the entries. The head's new group and the counts follow (`queue-check.py`: pass).

**C102** (item 650). Pass. In (a), "Settled or stale at a landing", settled by P-173 and `Specification/basic/inference.tex:75-90`, no word of his claimed; its home names the checker's line, where its row goes after C142's run.

**C103** to **C112**. Pass: writer none; each item in (a) records its own time.

## INDEX

**C113** to **C121**. Pass: writer none.

## No home

**C122**, **C123**. Pass: writer none; no default that is not consequential became an item.

## For the coordinator

**C124** to **C134**. Pass: the skill writer's.

**C135** (the orientation update's list).
- FAIL, coverage (the sort's list). The list names the entries that the batch's range changed, F-37 to F-459 and P-29, P-30, P-87, and not those that this landing's own pass changes: F-73, F-339, F-341, F-452, F-453, P-10, P-27, P-45, P-76, P-151, P-170, P-173 (`record.apply`), while F-457 and F-459 no longer exist. Correction, for the coordinator, who owns the line: the orientation update takes the entries of `record.apply` beside the range's, less the two merged.

**C136** to **C155**. Pass: the coordinator's.

## The entries writer's "Not in owed.md"

**1. F-137, the expected type narrowed to rung W's decision 1.** The narrowing holds by its ground (rung W's REPORT.md, "9. Decisions", 1: a parameter that the return type mentions other than as its whole type is fixed, one that only the return type mentions is bounded, the arguments fix the others).
- FAIL, fidelity (evidence). Passage: "So `b: ZZ64 = id(3)` runs `id` at `ZZ32` and converts its result, and `q: QQ = idg(0.5)` for `idg[\T\](x: T): T` is refused." No test that the entry lists gates the `idg` refusal (`InferExpectedTypeCall` holds the `idK` control only); its evidence is the audit's cell gen.16, run once on rung W's code (REPORT.md section 5), and the entry states neither the kind nor the bound ("Every FACTS entry states its evidence and, in words, its kind"; the bound of a one-time measurement stays). Correction: "... and `q: QQ = idg(0.5)` for `idg[\T\](x: T): T` is refused, observed once on rung W's code, `5e2db81f39` (the audit's cell gen.16)", with section 5 in the entry's Detail.

**2. F-456, "at the call".** Pass. Ground: the review's section 3, "S1's 'no class name holds an opened size' holds at the call only: (C), R-1369".

**3. F-443, "give another value" in the opening.** Pass. Ground: R-1379, a run that gives a wrong value, which "die" and "refused" do not cover.

## The routing writer's "Not in owed.md"

**PLAN.md:192 (new), judge-gate.3.** Pass. Kind "left for the coordinator": RECORD.md's "Left for the coordinator" lists it; the script's only commit after the base is `9ae1a6f08b`; the line gives the file, what is owed, the batch and the review that left it, and its ground; named in "Left for the coordinator, not done".

**PLAN.md:48 (new), the line of climb batch 39c.** The planned batch's own line in its phase, not in the landed form, as the routing's brief asks; run 3's rungs as `CLIMB-BATCH-39.md`'s "The four runs" gives them; his quote matches `BOOT.md`.
- FAIL, routing. Passage: "With it goes judge-gate.2 of climb batch 39b's gate judge (...): R-996's traced site written into its notes, `narrowingBridges`' tie between incomparable candidates over `MultiMap`'s `HashSet` (...), which made a listed program's bridge a draw of the identity-hash order, then the candidates taken in their declarations' place order, its test first (...)". Its first half, the site written into R-996's notes, is C49 of this landing, done in the same commit (the ledger's row 996 now holds `CodeGen.java:1574-1577` and `MultiMap.java:142-145`). A line keeps only its open part. Correction: "With it goes judge-gate.2 of climb batch 39b's gate judge (...): the candidates of `narrowingBridges`' tie taken in their declarations' place order, its test first (settled by plain sense, a compile's output following its source, and F-408's place order)."

## The failures of mech-1.md

- `words-subset.py`, every POSITIONS line, exit 1 (information): the added words are the made-false changes, C41 (P-10: two, minutes), C43 (P-27: the), C42 (P-45: three), C40 (P-151: holds, them, F-251, there), C44 (P-170: the); each passes above; the four cut-only entries pass.
- `plan-moves.py`, FAIL, "PLAN.md:100 at b9bc77376 ... not in PLAN-history.md word for word": the line did not leave PLAN; it lost its line break and runs on at the end of PLAN.md:93, the code generator's line. Cause: the routing writer's move of line 99 (C86), beside the rewrites of line 98 (C84, C85). Fix in C86.
- Openings with a number, P-76 (information): its title's "(P-174)" stands at b9bc77376; C38 cut only a body sentence, and a number-free opening is a FACTS entry's rule. No change.
- `lengths.py` (information): the growth of F-137, F-339, F-341, F-368, F-380, F-443 and others asks no action.
