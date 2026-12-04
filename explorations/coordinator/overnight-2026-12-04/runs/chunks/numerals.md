<!-- The report of the run plans-b of the night of 2026-12-04 on the plan of the re-sort's chunk "numerals": its receivers and givers outside the chunk with their claims, the entries changed since the sorting map's base, and the points that the map's section 8 leaves to the chunk's writer. -->

# The chunk "numerals": its plan

Plan: `explorations/coordinator/overnight-2026-12-04/runs/chunks/numerals/plan.md` (about 118K characters): the head by hand, then the map's lines for the 27 entries in the map's order by `map-lines.py` (27 of 27 with a line in the map, every claims block found).

## Receivers (outside the chunk; not written tonight, the claims stay in the giver)

- F-67 (chunk sizes) takes F-342's claim 6, "A `nat` or `int` parameter read as a value is a `ZZ32`", copying claims 10 (`KindEnv.scala`, `getType`; `CoercionOracle.buildCoercion`) and 11 (the nine tests). Against the map's order.
- F-280 (chunk integers) takes F-366's claim 7, `Equality[\T\]`'s `=/=` as the negation of the type's `=` (`FortressLibrary.fss:102`), reached before the `=/=` over `Any` (`:98`). Against the map's order. F-280 already states it, citing F-366, so the later cut loses nothing.

## Givers (outside the chunk; the writer adds their claims)

- F-73 (chunk inference) gives its claim 5 to F-342: where tied declarations differ only at numeral positions, the checker reads the numeral as `ZZ32`, or `ZZ64` or `ZZ` when its value does not fit, building P-173's rule for a tied integer numeral.
- F-328 (chunk natives) gives its claims 3 and 4 to F-123: `Object.asString` is `self.ilkName`; walk's ilk names each type by its own name, also inside static arguments, tuples and arrows (`ObjectPrims.java:48-52`). F-123 already states claim 3; claim 4 is new to it.

## Changed since the map's base, `274357bd3`

By a word diff of each entry's line, of the 27 and of F-73, F-328, F-67 and F-280: only row citations changed, `row N` to `R-N`, in F-74, F-342, F-123, F-340, F-341, F-347, F-366, F-380, F-407, F-420, F-272, F-73, F-67 and F-280. One changed more than its form: F-123's R-363 is now R-363 and R-1206, by the ledger's split of R-363 (`f8f0d57b5`; R-363 `asDebugString`, R-1206 `asExprString`). The head says so. No entry changed in its claims.

## What the map left open for the chunk's writer (section 8)

F-348 (top-level initializers and unnamed imports, unchecked); F-57 (whether `x + 1` under `T extends Integral[\T\]` still fails the checker); F-74 (its R-962 is CONTESTED, unsaid; it merges into F-341); F-118 claim 3 (no row); F-259 claims 1 and 2 (no other home; cited skill section missing); F-262 claim 1 (by reading or the distance stage only); F-343 claims 4 and 5 (`'a' || 'b'`, no row, check the specification before calling it a defect); F-366 claim 3 (whether "Good. Makes sense." is a decision); F-272 claim 6 (no `.test` beside the walk tests); F-345 claim 8 (the specification's build not run); and the behavioural claims of F-349, F-366, F-402, F-407 (`claims-landed-3.md`) and F-272 (`claims-spec.md`), never read against the tree. All are listed in the plan's head.

## Decisions

- The night's rule replaces `resort.md`'s "Entries outside the chunk" for a receiver; the head says so, and tells the writer to give each kept claim's place in `proposals.md` as "stays in F-N until chunk X lands, then F-M", and that the repoints of a cut come with the cut.
- The head adds the map's section 8 points for the chunk, which the pilot's head did not, so that the assessor finds them in one place.

DONE
