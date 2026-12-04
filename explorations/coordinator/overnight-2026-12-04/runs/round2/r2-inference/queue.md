<!-- Round 2 of the FACTS re-sort, chunk "r2-inference", 2026-12-04: the review-queue items that the judge files. No entry is held, so the one item is the open question that proposals.md writes for an applied entry, F-137. -->

# Chunk "r2-inference": queue

1. **Under walk, does a lone integer numeral reach a type parameter whose bound a `ZZ32` neither extends nor coerces into?** F-137 says, by inference and not measured, that walk's inference with coercion does not reach this case, since walk reads such a numeral as a `ZZ32` (P-76). An example is `f[\T extends B\](x: T)` called as `f(3)`, for a bound `B` that a numeral converts into but that `ZZ32` neither extends nor coerces into. The specification asks for the case ("The Static Arguments of a Call": the narrowest type within the bounds that every argument converts into). No ledger row holds it. One run of one program settles it, so a worker's probe can answer it before the curator does.
   - Entry: F-137 (applied).
   - The default that stands: F-137's sentence as the record holds it and as its final text keeps it, marked as not measured, with no row.
   - The other way: one run of the program under walk. If walk refuses the call, a new row of class `implementation gap (walk)` holds it and F-137 names that row. If walk runs it at the bound, the sentence is cut.
   - Sources: F-137; P-76; `Specification/basic/inference.tex`, "The Static Arguments of a Call"; `compile-ladder/rung-inference-walk/REPORT.md` sections 2 and 9; `proposals.md` in this folder, "Questions for the curator", 1; `assessment.md` in this folder, F-137; `sorting-map-2026-12-02/evidence/remains.md`, section 3.
   - Needed by: no planned work.
