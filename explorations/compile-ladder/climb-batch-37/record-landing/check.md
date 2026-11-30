<!-- The record-landing workflow's check of climb batch 37's first round (worktree at 42f5d2a91): for each change of owed.md, pass, or each failure with its class, its passage, its source and its correction. -->

# The check of climb batch 37's record landing, round 1

The sources were read through `facts-extract.sh`, `ledger.py` and `git diff 42f5d2a91 -- explorations/ ':!explorations/coordinator/PLAN-history.md'`. The code that a citation names was read on the worktree. Count, by change number (C1 to C84): 79 pass, 5 fail. All 5 are fidelity: C23, C30, C32 and C41 (one entry, F-380, two passages), and C80. Coverage, form and routing have 0.

## FACTS: the pass on each entry

- **C1, F-39**: pass. Kept; it holds F-414's all-`opr` claim and row 1157 ("Compiled, `Op[\+\]()` prints `Op[\+\]`").
- **C2, F-44**: pass. The commit and the line ranges go to the history; its provenance line holds `952892a00` and `:5181-5189` (`andCondCombine` is at `Library/FortressLibrary.fss:5181` on the tree).
- **C3, F-53**: pass (weight none). Unchanged in the diff; the gate's figures stand.
- **C4, F-82**: pass. "(row 580, fixed)" goes to the history, and the `reverse` sentence keeps rung A's fact.
- **C5, F-83**: pass. "`String`'s api matches its component (F-286)" is the pointer of question 5; the `StringPieces` sentence now names the three cases.
- **C6, F-106**: pass. The "before ... skipped private methods" clause is in the provenance line (12b36526f7); "Row 368 holds the refusal for a public method" keeps the row's words.
- **C7, F-129**: pass. Kept; it holds `NatBoundDisp`, `TypeBoundDisp`.
- **C8, F-152**: pass. Kept at 649 characters, by question 1.
- **C9, F-180**: pass.
- **C10, F-225**: pass. The `PureList` sentence and the fixed-row pointers go to the history, whose provenance line holds them. See C80 for the queue item that still cites F-225 for this sentence.
- **C11, F-240**: pass (weight none). Unchanged.
- **C12, F-264**: pass.
- **C13, F-268**: pass. The full path and two Detail pointers go to the reports. The provenance line names them. `XXXExtendsGenericAtNestedTuple.test` moves to "Tests".
- **C14, F-276**: pass.
- **C15, F-279**: pass. The title is now one sentence ("and so does a shifted `Array2`"), and row 1161's sentence agrees with the row ("`shift` is declared at the unsized `Array[\T,(ZZ32,ZZ32)\]` ... the compiled checker refuses `s[:, 2]`"). Its growth to 894 characters is kept by question 2, as the report says.
- **C16, F-282**: pass. See C40.
- **C17, F-285**: pass. Row 1159's sentence agrees with the row ("PureList's api declares no range subscript, so the compiled checker types ... at `ZeroIndexed`'s"). Kept by question 2.
- **C18, F-286**: pass.
- **C19, F-287**: pass.
- **C20, F-288**: pass. "matches an object's value parameters as F-282 gives".
- **C21, F-294**: pass.
- **C22, F-297**: pass. "F-282 gives how a component's getter meets an api's field".
- **C23, F-301**: FAIL, fidelity (the evidence does not hold the claim).
  - Passage: F-301, "unboxes each argument with `getValue`, calls the helper and boxes its result with `make` ... (`compiler/nativeInterface/FortressMethodAdapter.java:306-330`...)". The report kept it ("Decisions not taken").
  - Source: on the tree, `:304-316` is the end of the converter lookup (`conversionTable.get(stripped)`, "Can't generate header for method"), and `generateNewBody`, the method that builds the wrapper body, starts at `:318`. The writer found this and kept the range. C23's ground is "re-mapped only", and the review's re-map carried a wrong range forward. The pass needs a citation that holds the claim ("Evidence: the cited support exists and holds the claim").
  - Correction: cite `FortressMethodAdapter.generateNewBody` by name (with `:318` onward if a line is kept), in place of `:306-330`. Give the change a provenance line.
- **C24, F-303**: pass.
- **C25, F-307**: pass.
- **C26, F-315**: pass. "F-268 gives `Any` inside a tuple or an arrow static argument"; "still" cut.
- **C27, F-321**: pass.
- **C28, F-330**: pass. `NamingCzar.java:492-493` holds the `JavaBufferedReader` and `JavaBufferedWriter` lines on the tree. "(climb batch 27's rung W, its decision 8)" is in the provenance line, and "a worker chose it" stays.
- **C29, F-356**: pass.
- **C30, F-369**: FAIL, fidelity (the evidence does not hold the claim).
  - Passage: F-369, "gives each name its own class, whose initializer takes its element out by the tuple's typed getter (`compiler/codegen/CodeGen.java:6999`)". The report kept it ("Decisions not taken").
  - Source: `CodeGen.java:6999` is the end of a Javadoc comment. `:7000` is `tupleVarDeclHolderClass`, which names the holder class. The initializer that reads the element by the typed getter is in `forTupleVarDeclPrePass` (`:7014`): `TUPLE_TYPED_ELT_PFX` and `visitMethodInsn(INVOKEINTERFACE, tupleDesc, getter, getterDesc)` at `:7042-7049`.
  - Correction: cite `CodeGen.forTupleVarDeclPrePass` (`compiler/codegen/CodeGen.java:7042-7049`, or the name alone) in place of `:6999`. Give the change a provenance line.
- **C31, F-374**: pass. "F-380 gives how a numeral in its value or its body converts". The fixed-row pointers go to the history. The condition that C32 drops is in the history's old line, so it can be restored in F-380 (C32).
- **C32, F-380**: FAIL, fidelity. See C41.
- **C33, F-399**: pass.
- **C34, F-403**: pass. "refused at load under walk (F-416)"; F-416 keeps "as the compiled path refuses it statically: 'Operator APPROX is not defined.'"
- **C35, F-412**: pass. `record.apply` merges it into F-282 (C40).
- **C36, F-413**: pass. `record.apply` merges it into F-380 (C41).
- **C37, F-414**: pass. See C42.
- **C38, F-415**: pass. See C43.
- **C39, F-416**: pass. See C44. ", as by `timeout -k`," rests on the review's finding 3 and keeps the guards that F-203 states.

## FACTS: merges and splits

- **C40, F-412 into F-282**: pass. `record.apply` holds the merge and F-282's new line. F-282 now holds the getter and setter rule, the `hidden` field, the `bool` and `opr` static arguments, `dim` and `unit` never (row 26), and the value parameters "by their names in order". "By value where both are literals and by name where both name a parameter" is supported by `rung-checker-small-defects/REPORT.md`, item 2 ("two `BoolBase`s by value, two `BoolRef`s by name"). F-297's pointer now names F-282, and `F-412+` finds nothing. The "Gated by" sentence is 668 characters. The report keeps it by question 1: a worker who changes the export check runs these tests.
- **C41, F-413 into F-380**: FAIL, fidelity. The merge and the repoint are done (`F-413+` finds nothing, and F-374 names F-380). The sentence on the four numeral joins is left in the reports, which hold it (REPORT item 6, SKEPTIC item 1), and the report gives its reason. Two passages fail:
  1. Passage, the new title: "On the compiled path a numeral at the end of a block, a `try`, a `case` or an atomic expression, or in a tuple, converts where it stands." Source: the same entry, "A `try` with a `finally` clause is typed with the finally block's `()` (row 1156)"; and "the code generator stops at `tryatomic` (row 353)". With "a `try`" added unqualified, the title claims a conversion for a `try` with a `finally` clause, which the text says does not occur (scope). Correction: "a `try` without a `finally` clause", e.g. "On the compiled path a numeral at the end of a block, a `case`, an atomic expression or a `try` without a `finally` clause, or in a tuple, converts where it stands."
  2. Passage: "At a declared type the numerals of an `atomic` or `tryatomic` expression's value or body convert too, inside the transaction". Source: F-374's old line, which this merge replaces with a pointer: "a numeral as its value, or in its body's result positions, at a place of declared type converts inside the transaction"; `rung-checker-small-defects/REPORT.md` item 6: `numeralResult`, `joinNumerals` and `joinInto` pass the atomic expression to its body, and these find the numerals in a join's result positions. The new sentence drops the condition "in its body's result positions", so it reads as any numeral in the body. Correction: "At a declared type a numeral that is an `atomic` or `tryatomic` expression's value, or that stands in its body's result positions, converts too, inside the transaction; ..."
- **C42, F-414 split**: pass. F-39, F-129, F-268 and F-106 hold the four claims, each in the words that the sort quotes. F-414's title narrows to rows 790 and 396. "drops a repeated name of the clause and keeps the first in its place" is from `rung-codegen-runtime-small-defects/REPORT.md` (row 790: "a repeated name is dropped, the first kept in its place"). `F-414+` lists no pointer.
- **C43, F-415 split**: pass. F-383 holds the `fail`/`FAIL:` rule and the stop at load. F-415 names F-383, and its title keeps "which a `catch` sees".
- **C44, F-416 split**: pass. Row 1160's sentence is in F-383 and is gone from F-416. The only entry that points to F-416 is F-403, and it means the `APPROX` claim, which stays in F-416.

## FACTS: made false

- **C45, F-383**: pass. Old title: "counts a static error that a phase raises before the run". New title: "a phase after the parse ... it reports a refusal of the parser's syntax check as 'Failed after load'". This agrees with row 1160 ("counts only a `StaticError` in the cause chain or a frame of `Driver.evalComponent`"; workaround `compiler_tests/XXXObjectMethodAfterObjectExpr.test`, which exists). C43's and C44's claims are in the entry. Kept at 1485 characters by question 1.
- **C46, F-203**: pass (weight none). Unchanged.

## The gap ledger

- **C47, row 1160; C48, row 837; C49, row 368**: pass (weight none). No `rows.rewrite`, and `ledger.py landing-check` prints 'no finding'.

## PLAN

- **C50**, "Runs.": pass. "from climb batch 11 to climb batch 37".
- **C51**, "The live thread.": pass. It names climb batch 37's gate (`5e0ff14a7a`, run 1, `compile-ladder/climb-batch-37/gate/`) and the batch-37 review's section at the head of the list.
- **C52**, "Landed.": pass. "and climb batch 37's run 1 (phase 4's first twenty-one lines), the last at `5e0ff14a7a` on 2026-11-30".
- **C53**, "Next.": pass. The review commit `f802c76365` is climb batch 37's post-batch review. Next is climb batch 37b, after the steps that the review leaves due.
- **C54**, the new phase-4 line: pass. Every element of the sort is there. "21st" in place of "twenty-first" is explained in the routing report (`update.py:111`'s `\w+`), and that point is filed for the coordinator. Note: row 368 now has two homes in PLAN, N5's line (the names batch) and this line ("with the mediums"), and C49's ground says "with the code generator's next small rows". The writer took the sort's words and reported the conflict, so it is the coordinator's to settle, not a failure of this round.
- **C55**, climb batch 36's list: pass. Rows 1118 and 1129 leave it, with the commits.
- **C56**, review-routed.1: pass. "By its words the step falls to climb batch 37b's rung N, whose section does not name the file; the coordinator places it in run 2's record".
- **C57, C58, C59**: pass.
- **C60, C61, C62, C63**: pass (weight none). The lines stay. `mech-1.md`'s LOOK lines `PLAN.md:101` (item 91) and `:245` (40302280cd) are C61 and C62, and `owed.md` gives the reason each stays.
- **C64, C65, C66, C67, C68, C69**: pass. The moves and rewrites are in the diff. The reasons in the routing report are "built" with the named commits (`b465ba04a`, `bdee2a4c6`, `e0b8983db`).
- **C70**: pass (weight none).
- **C71 to C79**: pass. The group "Climb batch 37, listed for his review" is gone from PLAN. Each reason in the routing report is the sort's: C72 and C74 close as landed and are named on climb batch 37's line ("the preamble's rewording, row 932's stop-at-load test and P.reserved.1 landed at their defaults"). C75 and C77 are settled by the decision P-180 and are not moved to (a). C73 and C78 go to the skill writer. C76 is routing. C79 is a step for the manual. No default is invented.
- Not in owed.md, `PLAN.md:107` (the paragraph that closes phase 4): pass. The line was made stale by the landing, and the routing report gives its ground.

## The review queue, INDEX and other notes

- **C80, item 212**: FAIL, fidelity (a pointer to an entry that no longer holds the claim).
  - Passage: `review-queue.md:152`, "`PureList`'s `List` (row 355) checks since climb batch 37's rung A wrote its component's header in the api (`b465ba04a`, F-225)."
  - Source: C10 cut from F-225 the sentence "The rule refused, rightly, a team declaration, `PureList`'s api's `List` extending `Equality[\E\]`; the api now declares its component's header". It is in F-225's history now, and no sentence of F-225 names `PureList`. The record's rule says that when a cut text named a queue item, the item names an entry that holds it, and this pointer sends a reader to an entry without the claim. The rest of the sentence agrees with the tree: row 1159's notes say "row 355's header fix let the api check".
  - Correction: drop "F-225" from the parenthesis ("(`b465ba04a`)"), or name the entry history (`history:F-225`). Do not put the sentence back into F-225.
- **C81, C82, C83**: pass (weight none). `queue-check.py`: 0 new items. `check-index.sh`: 0 notes missing.
- **C84, `CLIMB-BATCH-37.md:874`**: pass. Both guards stay, because row 702's fix is a shutdown hook that `timeout -k` skips (`RatsUtil.java:141`; the review's finding 3).

## The failures of mech-1.md

- None: every check passes. Things it reports that do not fail: `lengths.py`, four entries over 600 that grew (F-279 +154, F-282 +780, F-285 +163, F-380 +434), from C15, C40, C17 and C41, each kept by question 1 or 2 in `entries-report.md`. `plan-moves.py`, two LOOK lines, `PLAN.md:101` and `:245`, which are C61 and C62 and stay with their reasons in `owed.md`.
