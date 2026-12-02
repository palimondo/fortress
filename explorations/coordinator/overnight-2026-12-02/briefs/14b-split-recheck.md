<!-- Brief of step S14b, added by the coordinator at G3: an Opus check of each written split against step 2 of brief 14 as amended after S20's check, before its repoints are written. -->

# S14b: check the written splits before they are repointed

Read first: `briefs/00-common.md` beside this file; `briefs/14-split-texts.md` whole, with its section "Added at G3"; and `explorations/coordinator/row-splits-2026-12-02/CHECK.md`, S20's check of the first seven, above all its failure on R-30.

The split writers (S14) wrote a split for each row of your chunk, in `/home/user/fortress/tmp/overnight/splits/<row>/` (`WRITTEN`, `halves.md`, `kept.row`, `new-<k>.row`). Nothing of them is applied yet. S20 found one failure in seven: a writer made a second row out of a reading that the row's notes keep as no row of its own, and the new row's claim was false. Brief 14's step 2 now forbids that, and also asks that a part which states a behaviour that FACTS states as built is no defect.

For each row of your chunk:

1. Read the row (`explorations/coordinator/tools/facts-extract.sh 'R-<row>'`), its split folder, and the FACTS entries that the row or the split names.
2. Judge each new part by the curator's test (a defect that can be fixed, tested and closed apart) and by step 2 as amended. Check a part's claim against the code or FACTS where the part rests on a reading rather than a measurement.
3. Act:
   - every part holds: leave the folder as it is;
   - a part fails and the others hold: rewrite the folder's files so that the failed part's text goes back into the kept row's notes or into the part it serves, as brief 14 says for a split's texts, and say so in `halves.md`;
   - no second defect is left: write the file `REJECTED` in the folder with one line of reason, as the split writers did.
4. Change nothing outside the split folders. Commit nothing.

Write your output file as `fanout.js` asks: one line per row, `<row> PASS`, `<row> REPAIRED: <what>`, or `<row> REJECTED: <why>`, then a line `DONE`.
