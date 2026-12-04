<!-- The report of the worker plans-a of the night of 2026-12-04 on the plan of the re-sort's chunk "runtime": its receivers and givers with their claims, its entries changed since the map's base, the points that the map left open for its writer, and the decisions taken. -->

# The chunk "runtime": its plan

Plan: `explorations/coordinator/overnight-2026-12-04/runs/chunks/runtime/plan.md`. It has a head written by hand, then the map's lines for the 30 entries in the map's order, made by `map-lines.py` as the README gives it. All 30 entries have a line in the map, and each claims block was found.

## Receivers: the claims that leave the chunk, kept in their givers tonight

- F-7 (harness) takes F-9's claims 6 and 7: walk cannot run the checker as it stands (type checking and the Scala checker are off, and the Java checker is gone; no row), and walk has no case for `CoercionInvocation` (R-833).
- F-372 (classes) takes F-352's claim 8: the trait table's search by the prelude's api names stays, and no compiled test reaches it (F-391; R-942 is fixed).
- F-408 (export) takes F-396's claim 14: a call on `self` in `QQ comprises { Ratio }` takes `Ratio`'s declaration in every JVM.

## Givers: the claims that come into the chunk, written by this chunk's writer

- F-301 (natives) sends claims 6 and 7 to F-11: escape analysis removes the temporary boxes, and one box stays per assignment to a mutable variable per iteration (16 bytes for `ZZ32`, 24 for `RR64`). The library's form and the prelude's allocate the same. F-11 also copies claim 8, the evidence (observed once, while numbers were traits; no test).
- F-333 (natives) sends claim 4 to F-351: the compiled transaction keys a `FortressArrayStore` element by array and index (`TXReadSlot`, `TXWriteSlot`).
- F-414 (classes) sends claim 3 to F-117: the compiled path runs a local `var` of a tuple type. F-117 also copies claims 4 and 5, the tests and the report section.
- F-181 (classes) sends claim 8 to F-34: an array comprehension has no case in the code generator. The writer first checks whether R-50 covers the compiled path.

## Changed since the map's base, `274357bd3`

I made a word diff of each line of the 30 entries, the 3 receivers and the 4 givers. Each changed only in its row citations (`row N` to `R-N`), with one exception. F-390's claim 5 now cites R-1086 and R-1228: R-1086 was split on 2026-12-02, and R-1228, the varargs function with static parameters, was added beside R-1086, the varargs method. The head names it.

## Left open by the map for the writer (section 8 and the map's lines)

- F-19: "walk makes each block a task" is unsettled.
- F-11: "no such kernel compiles yet" has not been checked against F-352, F-358 and F-396.
- F-58: whether its 42 sites still hold is unsettled.
- F-302 and F-351 each cite a thing that is gone.
- F-390: it cites six `OneLibraryVarargs*.test` files, and the scout found 7. Its claim 2 names no row, and a row's status disagrees.
- F-396: R-1137's "`=` of two lists" and the tie of the vector operators to R-643 are beyond their support.
- F-117, claim 2: no test runs an arrow-typed variable.
- F-373, claim 10, against the skill: `catch` of `Exception` or of `LabelException`.
- F-373 and F-401 name the CONTESTED rows R-1041 and R-1042 without saying that they are contested.
- F-418 and F-335 against R-82's own claim.
- F-357, claim 1, names no row.
- F-97's microGPT sentence is kept.
- F-109's finding is settled at the base.

## Decisions

- F-352 is merged into F-396 by the map, but its claim 8 leaves for F-372, whose chunk classes runs tonight beside this one. To keep that claim in its giver, the plan has the writer keep F-352 as a line that holds claim 8 alone, and move claims 2, 7, 9 and 12 into F-396. Once classes has landed, the applier cuts claim 8 and runs `merge F-352 into F-396`, with F-396's line unchanged.
- In the head, the brief's rule for tonight replaces `resort.md`'s rule for receivers: the writer does not write F-7, F-372 or F-408. In `proposals.md` the writer names each kept claim as "kept in F-N for the chunk NAME, which writes it into F-M".
- F-34 and F-117 stay as they are in the map, but each takes a claim, so the head sends both to rewrite.

DONE
