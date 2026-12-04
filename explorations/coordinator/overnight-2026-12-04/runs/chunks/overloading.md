<!-- The report of the run plans-a of the night of 2026-12-04 on the chunk "overloading": its plan's receivers and givers with their claims, the entries changed since the map's base, and what the map left open for the chunk's writer. -->

# The chunk "overloading": its plan

Plan: `explorations/coordinator/overnight-2026-12-04/runs/chunks/overloading/plan.md`, 32 entries in the map's order (MAP.md, section 6), the head by hand, then the map's lines by `map-lines.py` (32 entries, 32 with a line in the map; 159K characters).

## Givers (3), written into this chunk's entries; the giver's chunk keeps the claims until this chunk lands

- F-403 (integers) sends claims 7 to 9, copying 12 and 13, to F-26: under walk, a program that imports `AplCore` gets its `≡` and `≢` in one overload set with the library's two, and its own calls give what they gave; no gated program and no microGPT line imports `AplCore`; that overload set is P-181's.
- F-379 (integers) sends claims 7 and 8, copying 12, to F-252: walk's load check reads pairs over the five number types as over objects, a valid pair at `ZZ64` loads (R-550, fixed), and two kinds of invalid pair load too (R-1044, R-697).
- F-416 (classes) sends claim 7, copying the parts of 9 and 10 that are its own, to F-419: under walk an undeclared `APPROX` in a chain is refused at load, 'Operator APPROX is not defined.' Against the map's order, moot tonight.

## Receivers (4), each written by its own chunk tonight; the claims stay in this chunk's giver until that chunk lands

- F-377 (comprises) takes F-76's claim 6: a generic declaration instantiated at an intersection type dies as it loads (R-559).
- F-72 (comprises) takes F-76's claim 7: the checker checks `comprises` only at the closed trait's immediate subtypes (R-487). F-72 already holds R-487's hole.
- F-282 (export) takes F-281's claim 4: the export check reads every operator, each under its declared name only (F-287). F-282 already says so.
- F-250 (comprises) takes F-281's claim 8: outside its trait, a self type whose `comprises` lists types at a `where` variable is read as the trait type (`selfComprised`), so `AnyList`'s `||` is checked. F-281's claim 9, which stays, leans on it.

Inside the chunk: F-245 merges into F-281, F-292 into F-296; F-252's claim 17 goes to F-26; F-281's claims 5 to 7, "the checker: imports" (R-813, R-814), go to a new entry or a near one, the writer's choice (`evidence/remains.md`, section 5).

## Changed since the map's base, `274357bd3`

A word diff of each of the 39 lines (32 entries, 4 receivers, 3 givers): all but F-49, F-292, F-275, F-419 and F-223 changed their row citations to `R-N`. Beyond that:

- **F-76 lost its claim 8** (R-547, the verdict that depends on the components compiled before it): dropped on 2026-12-02 by the small-fixes worker, R-547 being FIXED. The map still has the claim as staying; the plan's head tells the writer it is gone.
- F-147 cites R-693 and R-1214, F-318 R-999 and R-1221, by splits of the ledger.
- The quoted headings "R-373" (F-252) and "R-184's own program" (F-403) match their reports' headings today.

## What the map left open for the writer

MAP.md, section 8:
- F-27: which walk `GenericBesidePlain*.fss` tests it means. Partly settled: `ProjectFortress/tests/` holds eleven such files and two `XXX` ones today; which its rung added is the writer's to read.
- F-43 against F-80: settled at the base (F-80 points to F-43).
- F-75: which status words were cut from it, not given.
- F-76: R-547 contested, now FIXED and its claim gone.
- F-77: whether its words about R-555 were wrong.
- F-265: whether walk still stops with an `InterpreterBug` at an `Object`-bounded type variable given a tuple; probe gone.
- F-292: its counts (86, 263, 1,318) not measured again.
- F-252, claims 12 and 14: beyond their support.
- F-155, claim 5: a defect with no row, sent to a new row.
- The chunk holds 32 entries with F-419, the most a chunk may hold.

`evidence/remains.md` also names: defects that name no row, F-26 (5), F-252 (5), F-253 (8), F-274 (2), F-155 (5) (section 3); the tests and pointers that go with the parts of F-76, F-281 and F-252 (section 1); checks of 2026-11-24 not read again for F-27, F-49, F-75, F-76, F-77, F-155, F-245, F-252, F-265, F-277, F-292, F-296 (section 6).

## Decisions

- Tonight's rule overrides `resort.md`'s "Entries outside the chunk" for the four receivers; the plan's head says so, so that neither the assessor nor the writer writes them.
- F-416's claims 9 and 10 list the tests and reports of four parts; the plan has F-419 copy only the `APPROX` part's own test and report section, as the integers plan did for F-90's copies.
- F-76's claim 8 is treated as gone, by the small-fixes worker's dated removal, though the map's line still holds it.
DONE
