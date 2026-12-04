<!-- The report of the run plans-b of the night of 2026-12-04 on the plan of the re-sort's chunk "classes": its receivers and givers outside the chunk with their claims, the entries changed since the sorting map's base, and the points that the map's section 8 leaves to the chunk's writer. -->

# The chunk "classes": its plan

Plan: `explorations/coordinator/overnight-2026-12-04/runs/chunks/classes/plan.md` (about 123K characters): the head by hand, then the map's lines for the 30 entries in the map's order by `map-lines.py` (30 of 30 with a line in the map, every claims block found).

## Receivers (outside the chunk; not written tonight, the claims stay in the giver)

- F-182 (chunk harness) takes F-416's claims 1 and 2: the front end accepts `dim Length` without its `default` clause; the compiled checker refuses any `dim` (R-26). Copies the test `DimWithoutDefaultWalk` and the rung's report.
- F-419 (chunk overloading) takes F-416's claim 7: under walk `x APPROX y` with no `APPROX` declared is refused at load, 'Operator APPROX is not defined.' Copies `UndeclaredChainOperatorWalk` and the report. Against the order. F-403's pointer "(F-416)" for it is repointed to F-419 with the cut.
- F-100 (chunk harness) takes F-416's claim 8: `RatsUtil.getTempDir` deletes its `fortress<random>rats` folder by a shutdown hook, so only a JVM killed without hooks (`timeout -k`) leaves one. Copies `RatsTempDirJUTest` and the report.
- F-225 (chunk comprises) takes F-406's claim 7: a comprised object's functional method at a narrower return type than its trait's checks, since the signatures read `self` at the trait (F-408). F-225 already states the reading it rests on; the example is new to it.
- F-117 (chunk runtime) takes F-414's claim 3: a compiled local `var m: (Wide, ZZ32)` holds an assigned tuple and reads it back. Copies `TupleLocalVarCompiled` and the report. Against the order.
- F-34 (chunk runtime) takes F-181's claim 8: an array comprehension has no case in the code generator (the map gives R-50). Against the order; whether R-50 covers the compiled path is open (section 8).

None of the six receivers states its claim today.

## Givers (outside the chunk; the writer adds their claims)

- F-352 (chunk runtime, merged there into F-396) gives its claim 8 to F-372: the trait table's search by the prelude's api names stays (after R-942's fix), and no compiled test reaches it (F-391). F-391, in this chunk and of the same subject, already holds the second half as its claim 6, which stays; the head asks the writer to give the claim one home, F-372 by the map, or F-391 with the reason in `proposals.md`.

## Changed since the map's base, `274357bd3`

By a word diff of each entry's line, of the 30 and of F-352, F-182, F-100, F-419, F-225, F-117 and F-34: F-88, F-233, F-267, F-338, F-387, F-389, F-406, F-409, F-414, F-100, F-117 and F-419 did not change; the rest changed only in row citations, `row N` to `R-N`, but for three that now name rows made by the ledger's splits of 2026-12-02:

- F-320: R-304 split into R-304, R-1203, R-1204 (`42eef9876`); the map's claim 3 has R-304 alone.
- F-325: R-818 split into R-818, R-1216, R-1217 (and R-1218, R-1219, not named here) (`473af17db`); "its reproducer" became "their reproducers"; the map's claims 6 and 7 have R-818 alone.
- F-400: R-1106 split into R-1106, R-1230 (`ee309cb94`); the map's claim 5 has R-1106 alone.

The head says so and tells the writer to read those rows from the entry. No entry changed in its claims.

## What the map left open for the chunk's writer (section 8)

F-39 (whether nine test files declare an `opr` parameter); F-267 (whether the checker still refuses the subtrait; no row, no test, probes gone); F-320 claim 5 (the `test` method probe and F-34's measure on `dbf4825e0` not run again); F-391's `hasBodyInItsTrait` and F-393's rehearsal patch (not checked by the scout); F-409 claim 6 (no row; to a new row); rows that only the entry names: F-181 claims 2, 6, 8, 13, F-325 claims 6 to 8, F-368 claims 6 to 9, F-392 claim 3, F-394 claims 5 and 7; F-363 claim 9 (a selector after a superscript, no row: check the specification before calling it a defect); F-416 claims 1 and 2 (whether a `dim` belongs with F-182); F-181 claim 8 (whether R-50 covers the compiled path); and the behavioural claims of F-362, F-372, F-378, F-387, F-389, F-400 and F-406 (`claims-landed-3.md`), never read against the tree. All are in the plan's head, with F-54's pointer to F-233 (chunk export's point) noted for information.

## Decisions

- The night's rule replaces `resort.md`'s "Entries outside the chunk" for a receiver; the head says so, and asks the writer to give each kept claim's place in `proposals.md` as "stays in F-N until the chunk X lands, then F-M", with the repoints of a cut coming with the cut (F-403's pointer to F-416 named).
- F-352's claim 8 overlaps F-391's claim 6 inside this chunk. The head keeps the map's receiver, F-372, as the brief asks, and leaves the writer to choose the one home with a stated reason, rather than writing the claim twice.
- F-181's claims block comes from the refresh's `evidence/claims-spec.md`, but its 2026-11-24 file was `claims-arrays.md`, so the section 8 point on the unread claims of the chunks `landed-3` and `spec` is applied to the seven `claims-landed-3.md` entries and not to F-181.

DONE
