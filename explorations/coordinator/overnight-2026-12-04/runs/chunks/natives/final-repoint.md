<!-- The re-sort of FACTS, chunk "natives", 2026-12-04: the judge's final-repoint.md, every line of repoint.md, since each names an applied entry: each line outside FACTS, POSITIONS and the gap ledger that cites F-330 (merged into F-332), or F-299 for the count of the bindings (moved to F-32), with what it should cite now; the pointers in FACTS and POSITIONS for the applier. The citations of F-299's string family and of F-308's family bindings, which move to new entries, are in final-splits/F-299/repoint.md and final-splits/F-308/repoint.md; record.py split repoints every citation of a line, so PLAN.md:66's first F-299 goes to the new entry with its second and is then set to F-32 by hand, as below. -->

# Repoints for the chunk "natives"

## Lines to change

### The count of the bindings, from F-299 to F-32

- `explorations/coordinator/tools/revival-page/update.py:168-177` and `:434`. The tool reads the count from F-299's opening with the pattern `and (\d+) of the one library's (\d+) live bindings name one\.$`, and the glue count from its body with `[Tt]he other (\d+) name glue classes`. The count is now in F-32's body: "Counted on the library of `a2fdc0b4b`, 373 of the one library's 401 live bindings name a helper." and "The other 28 name glue classes, `Reflect`'s, off microGPT's path." Change the tool to fetch F-32, to read the count from the body with a pattern such as `(\d+) of the one library's (\d+) live bindings name a helper\.`, and to keep its glue pattern, which still matches. Change its messages and its line 7 comment from F-299 to F-32. The tool stops with an error until this is done.
- `explorations/coordinator/tools/revival-page/README.md:39`: "FACTS, `explorations/coordinator/tools/facts-extract.sh 'F-299'`, the entry's headline sentence". Cite F-32, its sentence on the 373 of 401.
- `.claude/skills/fortress-repo/references/interpreter.md:116`: "F-299 counts both kinds". Cite F-32.
- `explorations/coordinator/PLAN.md:65`: "only `Reflect`'s 28 still name glue classes (F-299, F-32)". Cite F-32 alone.
- `explorations/coordinator/review-queue.md:860`: "F-299 holds the current one (373 of 401)". Cite F-32.
- `explorations/coordinator/PLAN.md:66`, its first citation: "those moved are in F-299, F-303 and F-305 to F-307". It cites F-299's table of the 373 by type, which is removed. Cite F-32, which holds the count and the 449's split, in place of F-299; the line's second F-299, the string family, is in `splits/F-299/repoint.md`.
- `explorations/coordinator/tools/plan-consolidate/brief-A.md:16`: "What moved stands in F-299, F-303 and F-305 to F-307." The same claim: cite F-32 in place of F-299.
- `explorations/coordinator/tools/plan-consolidate/brief-common.md:24`: "N1 and N2, A's 154 and B's 59: ... (F-299; review-queue items 327 and 310)." The same claim: cite F-32 in place of F-299.

### F-330, merged into F-332

- `explorations/coordinator/PLAN.md:71`: "the writer rung in climb batch 27 (F-330)". Cite F-332.
- `explorations/coordinator/review-queue.md:863`: "`BufferedWriter` keeps no buffer, while its api still takes a size ... F-330 states it." Cite F-332.
- `explorations/coordinator/review-queue.md:876`, item 397: "rung W's forks inside P-164, each reversible; F-330 states them". Cite F-332.

Every other line that cites F-299 cites the loader, which stays (`review-queue.md:844`, `:1340`; `brief-A.md` and `brief-common.md` elsewhere). Every other line that cites F-308 cites the transfers, which stay.

Two closed items of the review queue cite F-299 for a count that leaves it: `review-queue.md:1332`, item 307 ("the 21 bindings as landed (F-299)", the first family's count), and `:1438`, item 363 (`FlatString`'s `=` and `flatConcat`, "F-323; F-299", the string family). They are left as they stand, as a finished report keeps its citation. If the coordinator rules that a closed item is repointed like a live line, :1332 cites F-32 and :1438 the new entry of the string natives (NEW1 of F-299). The lines that cite F-301, F-328, F-333 and F-421 for a claim that leaves for another chunk are repointed when that chunk lands.

## FACTS and POSITIONS, for the applier

- F-331 (chunk integers): "F-299 counts the bindings." F-299 no longer holds the count: cite F-32, or cut the sentence by its chunk's decision test.
- F-111 (chunk export): "(F-298, F-299)", for the loader of a helper. It stays F-299.
- P-164 (POSITIONS line 75): "(F-330)" and "(F-330, F-332)". `record.py merge` repoints them to F-332.
- P-169 (POSITIONS line 77): "walk's loader carries no element, `Thread` or literal (F-299)". It cites the loader and stays F-299.
- P-162 (POSITIONS line 73): "climb batch 26's five pairs over `FlatString` (F-299)". It means the string natives' new entry, and `splits/F-299/repoint.md` lists it.
