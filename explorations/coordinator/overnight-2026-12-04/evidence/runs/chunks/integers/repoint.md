<!-- The re-sort's chunk "integers": each line outside FACTS, POSITIONS and the ledger that cites an entry which this chunk merges, with the number that it should cite now, for the applier. -->

# Repoints for the chunk "integers"

## Live files

- `explorations/coordinator/review-queue.md:1373`, item 515: "...; `compile-ladder/plan-31/probes/number-object-merge.md`; R-1003; F-379, F-361". Cite F-379 only: F-361 merges into it, and F-379 now names the probe's report.
- `explorations/coordinator/PLAN.md:12`: "... `reviews/carriers-ways-2026-11-13.md`; F-352, F-353, F-355, F-356, F-358, F-359, F-361)". Cite F-388 for F-359 and F-379 for F-361: "F-352, F-353, F-355, F-356, F-358, F-388, F-379".

## Citations that stay

- `explorations/coordinator/tools/orientation/README.md:16` and `explorations/coordinator/tools/orientation/orientation.js:23` name `F-261` as an example of the tool's argument, not for its claim. They need no repoint.
- `explorations/coordinator/review-queue.md:1243`, item 251, "Does F-125 take the clarity pass's rewrite?", asks about F-125 itself, among the items moved at the cleanup of 2026-11-05. A repoint to F-124 would change what it asks, so it keeps F-125, a retired number that is never reused.
- Finished reports and batch records that cite F-125, F-261, F-359 or F-361 keep their citations.

## FACTS and POSITIONS, for the applier

None. Each pointer in FACTS to F-125, F-261, F-359 or F-361 is repointed by `record.py merge`. No entry outside the chunk cites F-124 for a claim that moved to F-132 or F-331.
