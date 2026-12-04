<!-- The report of the worker plans-a of the night of 2026-12-04 on the plan of the re-sort's chunk "export": its receivers and givers with their claims, its entries changed since the map's base, the points that the map left open for its writer, and the decisions taken. -->

# The chunk "export": its plan

Plan: `explorations/coordinator/overnight-2026-12-04/runs/chunks/export/plan.md`. It has a head written by hand, then the map's lines for the 29 entries in the map's order, made by `map-lines.py` as the README gives it. All 29 entries have a line in the map, and each claims block was found.

## Receivers: none

No entry of the chunk gives a claim outside it: `cross_chunk_parts` has no row from `export`, and every part that leaves an entry of the chunk goes to F-286, inside it (from F-282, F-287, F-288 and F-297). The three merges are inside too: F-54 into F-53, F-254 into F-370, F-289 into F-111.

## Givers: the claims that come into the chunk, written by this chunk's writer

- F-73 (inference) sends claim 3 to F-408: a coerced declaration ranks below one that needs no coercion, and a tie among coerced declarations is refused, "Ambiguous coercion", outside three cases. F-408 holds nothing on coercion yet. The test `XXXInferAmbiguousCoercion` and the report's section 3.2 serve the claim.
- F-94 (comprises; merged into F-227 there) sends claim 3 to F-65: a memo on the trait table keeps the count stage within its 900-second limit (R-688). This is the ground-answers memo (`fortress.analyzer.ground.cache`), not F-65's memo of `parents` and `excludesClause`. R-688 is FIXED.
- F-365 (inference) sends claim 7 to F-65: the memo of normalized arrow types keys an arrow type by its static parameters (`normalizeArrowTypeMemo`, `TypeAnalyzer.scala`). F-365's report section says nothing on the memo, and no test is named for it.
- F-281 (overloading) sends claim 4 to F-282: the export check reads every operator, each under its declared name only (F-287). F-282 already holds this.
- F-396 (runtime) sends claim 14 to F-408: a call on `self` in `QQ comprises { Ratio }` takes `Ratio`'s declaration in every JVM. F-408 already holds this.

## Changed since the map's base, `274357bd3`

I made a word diff of each line of the 29 entries and the 5 givers, reading `row N` as `R-N`. Each one changed only in its row citations. These changed so: F-43, F-231, F-232, F-266, F-282, F-287, F-290, F-294, F-297, F-370, F-408, F-108 and F-354, and all five givers. No entry changed more than that.

## Left open by the map for the writer (section 8, remains.md, the checks of 2026-11-24)

- F-42 cites F-53 for a claim that F-53 no longer holds.
- F-43: settled against F-80 at the base. Its exclusion test reads signatures that the memo's key does not hold. Section 8 lists this as a defect with no row, so the writer decides whether it is a limit or needs a new row.
- F-53: "nothing crashes (F-233)" is beyond its support. F-54 may have the same problem.
- F-63: it gives a stale reason for the abstract `split` pair, and its "no test gates that edit" is stale in part. Not settled: the ground of the `Condition.map` error and what its history sentences refer to. It overlaps F-286 and F-297, and does not name R-355 or R-357.
- F-65: the environment-variable name is in no source. The code reads `fortress.analyzer.clauses.cache`.
- F-66 is to be removed, since it is not about the tree. Its status words and checks remain open.
- F-235: "the solver's three memos" is beyond its support.
- F-240: its times have not been read against the gate's files.
- F-254: what `FortressLibrary.fss:131` should hold is unsettled.
- F-266 and F-370 state R-1032's behaviour without saying that R-1032 is CONTESTED.
- F-286 cites a moved line.
- F-290: its counts are from one tree and were not measured again.
- F-295, claim 4, names no row.
- F-111: its sentence on how the count stage calls the checker is false today.
- F-354: "590 of 590" is beyond its support.

## Decisions

- "The checker: imports" is one of this chunk's subjects by the map, with no owner. Its only claims are F-281's 5 to 7, and they go to a new entry. The overloading chunk's plan for tonight already treats that part as inside its own chunk and leaves it to its writer, a split of F-281. So that the part is written once, this chunk's plan makes no entry for it.
- The map copies no test or report pointer with the five incoming parts, and none was judged (`remains.md`, section 1). The head names what in each giver serves the claim and leaves the copy to the writer under `resort.md`. It does not add copies on its own.
- For F-281's claim 4 and F-396's claim 14, F-282 and F-408 already hold the claim. The head has the writer keep each claim in the new line and add nothing more for it.

DONE
