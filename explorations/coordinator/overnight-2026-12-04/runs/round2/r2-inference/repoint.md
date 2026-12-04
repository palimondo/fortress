<!-- The lines outside FACTS, POSITIONS and the ledger that cite an entry of chunk "r2-inference" which this chunk merges, and the pointers in FACTS outside the chunk that its changes make wrong, for the applier. -->

# Repoints of chunk "r2-inference"

## Lines to change when this chunk lands

- `.claude/skills/fortress-repo/references/sources.md:795`: "F-55, F-73, F-366, F-128, ..." in the sources of "Numbers". F-55 is merged into F-73. It was cited for inference with coercion on both paths (the paragraph "Arguments convert by declared coercions, and a generic call promotes" of `revival-changes.md`): F-73 holds the checker's half and F-137 walk's. The line becomes "F-73, F-137, F-366, F-128, ...".

No other live file cites F-55. F-51 stays, with the one claim that waits for a pass on F-119 and F-151; no live file cites it.

## FACTS and POSITIONS, for the applier

- F-250 (chunk comprises, landed): "and F-85's (`embiggen` typed `BigReduction[\T,T\]`)". It cites F-85, which does not state `embiggen` after this chunk: `embiggen`'s typing was climb batch 17's rung L (R-631, fixed `2b1cd8e63`), not one of F-85's repairs. Cut "F-85's" and keep "`embiggen` typed `BigReduction[\T,T\]`" as F-250's own words. No row number replaces it, since R-631 is closed.
- `record.py merge` repoints the FACTS and POSITIONS pointers to F-55. Today none points to it; R-510 cited it, and `proposals.rewrite` cuts that citation.
