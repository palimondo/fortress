<!-- The re-sort of FACTS, chunk "sizes", 2026-12-04: each line outside FACTS, POSITIONS and the gap ledger that cites an entry of the chunk which is merged, or which gave a claim to another entry, for that claim, in a text that says how the tree is now; and the pointers of entries outside the chunk that the applier changes. -->

# Repoints for the chunk "sizes"

## Lines to change

- `.claude/skills/fortress-repo/references/sources.md:1007`: "... a generic trait extended at `Any`, and not at `Bottom`, `Self` or an abbreviated type, F-315; ...". This second F-315 cites the refusal at `Bottom`, `Self` or an abbreviated type, which moved to F-268: cite F-268. (Its first F-315, for the `test` modifier, is in `splits/F-315/repoint.md`.)
- `explorations/coordinator/review-queue.md:610`: "Landed: The chapter's text as it is; the code generator binds the names (`5073eb2aaf`; F-384), and walk binds each name to its element ...". The compiled binding of a tuple pattern's names moved to F-417: cite F-417.

Checked and left as they stand:

- `explorations/coordinator/review-queue.md:482`, item 461, "... and is a `ZZ64` under walk (F-140; ...)": F-140 still states both halves of R-962, as a pointer to F-129 and F-20.
- `explorations/coordinator/PLAN.md:138`, which restates F-385's class-file read with no cache: F-385 keeps the claim.
- `explorations/coordinator/PLAN.md:187` and `review-queue.md:440-441`, item 36, which cite F-35 for the 9 dead sizes and the census's 25: F-35 keeps both.
- `explorations/coordinator/review-queue.md:472`, item 320, and POSITIONS P-84, which cite F-18 for the renaming loader and way A4: F-18 keeps both.
- `.claude/skills/fortress-repo/references/sources.md:1010`, `:1025`: they cite F-315 for the `forbid` clause, which F-315 keeps.
- F-40, merged: no live file cites it; its other citations are finished records of climb batches.

## FACTS and POSITIONS, for the applier

- F-74 (chunk numerals): "A size used as a value is a `ZZ32` up to 2^31-1 and a `ZZ64` above, where P-173 makes it a `ZZ32` (F-140; R-962)." It cites F-140; it should cite F-20, which now holds walk's reading of a size as a value.
- F-12 (chunk runtime): "(F-40, what a size costs at run time, whose sized loop pays the same check)". `record.py merge` would point it to F-129, which holds no loop cost: cut the pointer. The chunk runtime's line for F-12 already cuts it.
- F-342 (chunk numerals) keeps its claim 6, "A `nat` or `int` parameter read as a value is a `ZZ32`", until this chunk lands; then the applier cuts it from F-342, since F-67 holds it.
- P-40, P-41, P-55 and P-84 cite F-140, F-129, F-146, F-67 and F-18 for claims that those entries keep: no change.
