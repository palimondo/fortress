<!-- The report of the worker plans-b of the night of 2026-12-04 on the plan of the re-sort's chunk "comprises": its receiver and givers with their claims, its entries changed since the map's base, the points that the map left open for its writer, and the decisions taken. -->

# The chunk "comprises": its plan

Plan: `explorations/coordinator/overnight-2026-12-04/runs/chunks/comprises/plan.md`. It has a head written by hand, then the map's lines for the 29 entries in the map's order, made by `map-lines.py` as the README gives it (a second call left the file unchanged). All 29 entries have a line in the map, and each claims block was found.

## Receivers: the claims that leave the chunk, kept in their givers tonight

- F-65 (export) takes F-94's claim 3: a memo on the trait table keeps the count stage within its 900-second limit (R-688, FIXED). F-65 already holds that memo and that limit.

## Givers: the claims that come into the chunk, written by this chunk's writer

- F-421 (natives) sends claim 4 to F-21: `Maybe` has the getter `isNothing`, as the specification gives. F-21 also copies claims 7 and 8 (the source and the four tests); of these only `Library/FortressLibrary.fss` and `tests/MaybeIsNothingWalk.fss` serve claim 4, and the specification's declaration of `isNothing`, `basic-lib/convenience.tex:48`, is not among F-421's citations.
- F-76 (overloading) sends claim 6 to F-377: a generic declaration instantiated at an intersection type dies as it loads (R-559).
- F-76 (overloading) sends claim 7 to F-72: the checker checks a `comprises` clause only at the closed trait's immediate subtypes (R-487). F-72 already holds R-487's hole.
- F-281 (overloading) sends claim 8 to F-250: outside its trait, a self type whose `comprises` clause lists types at a `where`-clause variable is read as the trait type (`TypeAnalyzer.selfComprised`), so `AnyList`'s `||` is checked.
- F-406 (classes) sends claim 7 to F-225: a comprised object's functional method at a narrower return type than its trait's type checks, since the signatures read `self` at the trait (F-408).

## Changed since the map's base, `274357bd3`

I made a word diff of each line of the 29 entries, the receiver and the 4 givers. Each changed only in its row citations (`row N` to `R-N`), or not at all, with two exceptions, both named in the head:

- F-175 (`19b6ac5a5`): Appendix I's departures are now "two ... that hold in the tree", the sentence on R-547 now says that Appendix I states it and that the row is fixed, so the sentence is false, and its `changes.tex` citations moved.
- F-76, a giver (`b3b864c41`): its claim 8 (R-547) is gone; its claims 6 and 7, which come here, are unchanged.

## Left open by the map for the writer (section 8 and the map's lines)

- F-94 and F-227: with `Number` no longer closed, whether any library call still meets the closed-trait case (claim 1 of each, "false today").
- F-175: Appendix I still states R-547's departure (`changes.tex:3785-3787`, read tonight), and R-547 is FIXED; how F-171 holds that, beyond the map's cut of claim 7, is the writer's.
- F-225, claim 14: the Papers line, `CompilerAlgebra.fsi` and commit `655e65d53` were not checked.
- F-251, claim 2: `addLeft` and `addRight` stay in `AnyList` against P-151 (R-799, CONTESTED), unsaid.
- F-255, claim 7: no row holds the other readers of `extends` that ignore the condition.
- F-44 and F-270 each cite a thing that is gone or moved, unnamed.
- F-148: whether the checker reads an `extends` list as walk does.
- F-121: claims 4 and 5 name no row; the map's line gives claim 4 R-831, which is another refusal; claim 4 may be the team's ill-formed clause rather than a defect; claim 5 has F-65's subject but goes to F-62 by the map.
- F-184: the map's line says claims 1 and 3 name no row, section 8 says they name rows that no other entry names; the entry names none.
- Defects that name no row: F-46 claim 5, F-121 claims 4 and 5, F-171 claim 6, F-184 claims 1 and 3, F-255 claim 7, F-256 claim 3.
- F-167, F-171, F-175 and F-386: their behavioural claims were never read against the tree.
- F-227, claim 6: R-713 is CONTESTED.

## Decisions

- F-94 is merged into F-227 by the map, but its claim 3 leaves for F-65, whose chunk export runs tonight beside this one. To keep that claim in its giver, the plan has the writer keep F-94 as a line that holds claim 3 alone, cut its history claim 2, and move claims 1, 4 and 5 into F-227. Once export has landed, the applier cuts claim 3 and runs `merge F-94 into F-227`, with F-227's line unchanged. This follows the chunk runtime's plan for F-352.
- The writer gives F-94's repoints in `repoint.md` as for a merged entry, each to the entry that holds the cited claim once both chunks land (F-227, or F-65 for the memo); the applier applies them when it retires F-94.
- In the head, the brief's rule for tonight replaces `resort.md`'s rule for receivers: the writer does not write F-65. In `proposals.md` the writer names the kept claim as "kept in F-94 for the chunk export, which writes it into F-65".
- F-21 stays as it is in the map, but it takes a claim, so the head sends it to rewrite.
- F-121's claim 5 goes to F-62 as the map gives, not to F-65, since the map lists no crossing part for it and the chunk export would not write it; the writer names the point in `proposals.md`.
- The map copies no test with F-281's claim 8 or F-406's claim 7. The head names the giver's tests whose names fit, and the writer cites one only after reading that it checks the claim.

DONE
