<!-- The re-sort pilot, chunk "inference", 2026-12-04: each line outside FACTS, POSITIONS and the gap ledger that cites a merged or removed entry of the chunk, or an entry for a claim that moved, in a text that says how the tree is now; with the number it should cite. -->

# Repoints for the chunk "inference"

## Lines to change

- `explorations/coordinator/review-queue.md:545`, item 188: "P-151 keeps his option 3 and names R-799 for the move, and F-243 holds climb batch 17's departure". Cite F-251 in place of F-243: F-251 now states that the bodies stay in `AnyList` (R-799).
- `explorations/coordinator/review-queue.md:547`, item 188: "the test `AnyListElementTypeWalk`, F-243 and F-251". Cut F-243: F-251 holds its claim.
- `explorations/coordinator/review-queue.md:548`, item 188: "Home: POSITIONS, P-151; FACTS F-243; R-799 (`CONTESTED`)". Cite FACTS F-251 in place of F-243.
- `explorations/coordinator/tools/orientation/regression/key.md:141`, an evidence list: "P-48, F-141, F-143, F-78, F-56, R-510, ...". F-143: cut, since its claims are in F-141, which the list already names. F-56: cite F-87, which now states the expected type at a call written `f(x)`.
- `.claude/skills/fortress-repo/references/sources.md:728`: "the `Any` method removed, F-248". Cite F-242.
- `.claude/skills/fortress-repo/references/sources.md:794`: "F-78, F-129, F-141, F-143, ...". Cut F-143: F-141 is listed.
- `.claude/skills/fortress-repo/references/sources.md:795`: "F-55, F-73, ...". Cut F-55: F-73 is listed.
- `.claude/skills/fortress-repo/references/sources.md:810`: "`OPEN` and the overload comparison at `Bottom`, F-143 (R11)". Cite F-141.
- `.claude/skills/fortress-repo/references/sources.md:1311`: "the call `pick((1, 2))` and R-663 (F-143)". Cite F-141.

## Lines that keep their citation

These are finished records. They cite an entry as it stood on their day, and the history of a merged entry keeps its last text.

- `explorations/reviews/popl2019-rules-map.md:7` (F-300): a finished review.
- `explorations/coordinator/review-queue.md` items in section "(a) Settled or stale" that cite F-243, F-248 or F-141 (lines 834, 1247, 1431): settled items, history.
- The batch records, landing files and evidence folders under `explorations/compile-ladder/` and `explorations/coordinator/` that cite F-51, F-55, F-56, F-143, F-220, F-243, F-248 or F-300.

## Ledger rows

`proposals.rewrite` cuts every number of a chunk entry from the rows that named one: R-510 (F-55, F-228), R-592 (F-141), R-589 (F-141), R-663 (F-143, F-144), R-716 (F-143), R-717 (F-228), R-825 (F-59), R-1008 (F-228) and the retired R-1175 (F-228, F-143).

## In FACTS

`record.py merge` repoints the pointers to a merged entry. One pointer from outside the chunk means a claim that moved to an existing entry: F-250 named F-85 for the casts at the identity fallbacks, which F-59 now states. F-250's new line in `proposals.apply` changes only that pointer. F-253's pointer to F-248 (the generic `distribute` runs nested reductions under walk) follows the merge to F-242, which holds that claim.
