<!-- The report of the run plans-a of the night of 2026-12-04 on the chunk "sizes": its plan's receivers and givers with their claims, the entries changed since the map's base, and what the map left open for the chunk's writer. -->

# The chunk "sizes": its plan

Plan: `explorations/coordinator/overnight-2026-12-04/runs/chunks/sizes/plan.md`, 28 entries in the map's order (MAP.md, section 6; twelfth and last chunk), the head by hand, then the map's lines by `map-lines.py` (28 entries, 28 with a line in the map, every claims block found; about 103K characters).

## Givers (1), written here: the writer adds the claim to the receiver of this chunk

- F-342 (numerals) gives its claim 6 to F-67, copying 10 and 11: "A `nat` or `int` parameter read as a value is a `ZZ32`" (`KindEnv.scala`, `getType`; tests). Of the nine tests of claim 11 only `NatValueZZ32Compiled` checks claim 6, and of claim 10 only `getType` serves it (`CoercionOracle.buildCoercion` serves F-342's claim 7); the head says that F-67 takes those two. F-67 holds nothing of the claim today. Against the map's order. F-342 keeps claims 6, 10 and 11 tonight (the numerals plan says the same); the applier cuts claim 6 from F-342 once this chunk lands.

## Receivers

None: no part of `cross_chunk_parts` leaves `sizes`, and no merge crosses its border. Its inner parts (F-37's claim 3 to F-382; F-129's 10 to F-136; F-140's 4, 8, 11 to F-20; F-315's 6 to F-268, copying 10; F-40 merged into F-129) are written by its own writer as usual.

## Changed since the map's base, `274357bd3`

A word diff of each of the 29 lines (the 28 entries and F-342): F-18, F-35, F-36, F-40, F-41, F-68 and F-135 are unchanged; every other change is a row citation rewritten as `R-N`, except F-71: "Row 460 records both refusals" is now "R-460 and R-1209 record both refusals", by the ledger's split of R-460 (`d6bc36b9c`, `6718db431`). R-1209, the binding form `typecase x = e of`, is CONTESTED, and F-71 does not say so. The head names it.

## What the map left open for the writer

MAP.md, section 8, and `evidence/remains.md`, all in the plan's head:
- F-20 and F-40: "no optimization uses a size" rests on a code reading of 2026-09-24.
- F-67: the 2026-11-24 check found its status words false today ("still to build", shared with F-75 and F-90); it still reads "a part of P-40 still to build" at R-406; which entry held which cut word is not given.
- F-129, claim 5, against F-140, claim 9: R-962 is plain fact in one, contested in the other (CONTESTED today).
- F-382 names R-1064, CONTESTED, without saying so (and F-71 now R-1209 likewise).
- F-385, claim 4: the skill says no test covers R-1052's generic object; R-1052 is FIXED.
- F-315, claim 5: the probe's `test` method and F-34's measure on `dbf4825e0` not run again; its check: cites a thing gone or moved.
- F-176, claim 9: `IntNat.java:126-147` against the method's `:127` to about `:146`.
- F-35, claim 6: the export checker's missing-declaration report on a dead size has no row; the map sends it to a new row.
- F-376, claim 3: a row that no other entry names.
- Defects with no row (`remains.md` section 3): F-35 (6), F-36 (2), F-315 (6), F-134 (5), F-136 (3, 4), F-140 (11).
- Parts whose tests and report pointers no step judged (`remains.md` section 1): F-37, F-140, both inside the chunk.
- Behavioural claims never read against the tree: F-382, F-384, F-385 (`claims-landed-3.md`), F-176 (`claims-spec.md`).

## Decisions

- Tonight's rule replaces `resort.md`'s "Entries outside the chunk" for this chunk: the writer adds F-342's claim to F-67 and writes no entry outside the chunk.
- F-67 takes from the copies of F-342's claims 10 and 11 only what serves claim 6 (`getType`, `NatValueZZ32Compiled`), by `resort.md`'s rule that a claim takes its own tests and evidence with it ("A claim takes its own conditions, meaning, tests, evidence and report section with it"), the copies of the map read as what serves claim 6; F-342 keeps both whole.
DONE
