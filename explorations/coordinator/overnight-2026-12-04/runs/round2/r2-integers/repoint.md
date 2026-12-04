<!-- The re-sort, round 2, chunk "r2-integers": each line outside FACTS, POSITIONS and the ledger that cites an entry which this chunk merges, or cites an entry for a claim that moved, with the number that it should cite now. -->

# Repoints

## Live files

None needs a change.

- `explorations/coordinator/review-queue.md:1243`, item 251, "Does F-125 take the clarity pass's rewrite?", asks about F-125 itself. A repoint to F-124 would change what it asks, so it keeps F-125, a retired number that is never reused.
- `explorations/coordinator/tools/orientation/README.md:16` and `orientation.js:23` name `F-261` as an example of the tool's argument, not for its claim.
- Finished reports and batch records that cite F-125 or F-261 keep their citations.

## FACTS and POSITIONS, for the applier

None. `record.py merge` repoints each pointer in FACTS to F-125 or F-261. No entry outside the chunk cites F-124 for a claim that moved to F-132 or F-331, or F-132 for the power rows that moved to F-263. F-24 and F-316 cite F-132 for overflow under walk, F-307 and F-428 cite F-331 for the low-bits names and `asNN32`, and P-73 cites F-132 for what is built: each still holds.

## Ledger

No row names an entry of this chunk.
