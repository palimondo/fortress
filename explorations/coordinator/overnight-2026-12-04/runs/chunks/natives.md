<!-- The report of the run plans-a of the night of 2026-12-04 on the chunk "natives": its plan's receivers and givers with their claims, the entries changed since the map's base, and what the map left open for the chunk's writer. -->

# The chunk "natives": its plan

Plan: `explorations/coordinator/overnight-2026-12-04/runs/chunks/natives/plan.md`, 30 entries in the map's order (MAP.md, section 6), the head by hand, then the map's lines by `map-lines.py` (30 entries, 30 with a line in the map; 139K characters).

## Receivers (5), each written by its own chunk tonight; the claims stay in this chunk's giver until that chunk lands

- F-11 (runtime) takes F-301's claims 6 and 7, copying 8: escape analysis removes every temporary box, and one box stays per assignment to a mutable variable per iteration, 16 bytes for `ZZ32`, 24 for `RR64`; the library's form and the prelude's allocate the same; observed once, while the number types were traits, no test. Against the map's order.
- F-123 (numerals) takes F-328's claims 3 and 4: `Object.asString` is `self.ilkName`; walk's ilk names each type by its own name, also inside static arguments, tuples and arrows.
- F-351 (runtime) takes F-333's claim 4: the compiled transaction keys an element of `FortressArrayStore` by array and index (`TXReadSlot`, `TXWriteSlot`). Against the map's order.
- F-92 (arrays) takes F-421's claim 1, copying 7 to 9: `CMP` agrees with `<`, and `LEXICO` at `Unordered` follows the specification's table.
- F-21 (comprises) takes F-421's claim 4, copying 7 and 8: `Maybe` has the getter `isNothing`.

## Givers

None: no part of `cross_chunk_parts` goes to `natives`, and no outside entry merges into it.

## Changed since the map's base, `274357bd3`

A word diff of each of the 35 lines (the 30 entries and the 5 receivers): every change is a row citation rewritten as `R-N`. F-24, F-395, F-32, F-298, F-299, F-306, F-307, F-308, F-314, F-333, F-106, F-180, F-183 changed so; the other 17 entries are unchanged. Of the receivers, F-11, F-351 and F-21 changed so; F-123 cites R-363 and R-1206 where it cited row 363, and F-92 cites R-1211 where it cited row 511, both by splits of the ledger. No entry changed beyond its row citations.

## What the map left open for the writer

MAP.md, section 8:
- F-299: its count, 373 of 401, is false today (372 and 402); the refresh sends the count to F-32, whose writer counts again.
- F-308: the counts 30, 30, 40, 93 and 100, and its 30 against F-299's 31 for `NN64`, not counted again.
- F-298: `NamingCzarJUTest.testForeignOneLibrary` not searched.
- F-309: no test; its design rule rests on one probe with a prototype.
- F-337: `mustUseSystemLoader` not checked.
- F-183, claim 1: the compiled path's only array-like types are the prelude's two, against the one library's arrays that compile under the selection (F-381, F-396).
- F-180, claim 6: a helper raises by naming a prelude class, against F-336 (simple name through `LibraryNames`); the refresh cuts it, F-336 holds the subject.
- F-321: R-895 is FIXED; whether the checker's reading of the whole helper class is the team's design or a defect is open. Its claim 2, and F-322's claim 3, name no row (the map sends each to a new row).
- F-421, claim 4: no subject of its own, sent to F-21.
- Settled at the base: F-314, claim 4 (R-75 is `nanoTime`'s type, open); F-336, claim 3 (R-1103 fixed, the field `ONLY` under either library).

`evidence/remains.md` also names: F-328 and F-333 (section 1, which tests and report pointers go with a moving part); F-321 (2), F-322 (3), F-180 (1), F-183 (5) (section 3, defects with no row); F-32 and F-298 (section 6, checks of 2026-11-24 not read again).

## Decisions

- Tonight's rule overrides `resort.md`'s "A receiver" for this chunk; the plan's head says so, so that neither the assessor nor the writer writes a receiver.
- The pointers that cite a giver for a claim that leaves, such as F-11's to F-301, are repointed by the applier when it cuts the claim, not by this run.
DONE
