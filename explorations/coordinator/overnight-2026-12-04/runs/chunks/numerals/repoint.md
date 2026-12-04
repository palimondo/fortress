<!-- The re-sort, chunk "numerals", 2026-12-04: each line outside FACTS, POSITIONS and the gap ledger that cites a merged entry of the chunk (F-74, F-304) or an entry for a claim that left it (F-57's claims 1, 3, 4 and 6), with the number that it should cite. -->

# Repoints for the chunk "numerals"

A finished report and its evidence keep their citations. `sources.md:1089` and `:1190` name F-57 and F-74 as entries "folded in" to a skill text: dated provenance, which stays.

## Lines to change

- `.claude/skills/fortress-repo/references/sources.md:1193`: "R-962 (F-74, F-140)". Cite F-140 alone: F-140 holds R-962 and walk's reading of a size as a value; F-74 is merged into F-341, which does not.
- `.claude/skills/fortress-repo/references/sources.md:1269`: "F-341, F-57; P-173; R-967" for walk's refusal of a numeral that rounds to an infinity. Cut F-57: F-341 holds it.
- `explorations/coordinator/tools/orientation/regression/key.md:15`: "made walk refuse a numeral that rounds to an infinity ... as the checker does (F-341, F-57". Cite "F-341, F-342": F-57 no longer states it.
- `explorations/coordinator/tools/orientation/regression/key.md:198`: "which `NN32` converts from by its coercion generic over the four numbers (F-79, F-57". Cite "F-79, F-342": the line's first half, the checker typing the numeral by its own numeral type under either library, left F-57 (claim 3) and F-79 (claim 4) for F-342.
- `explorations/coordinator/tools/orientation/regression/key.md:202`: "**Evidence.** P-173, P-174, P-37, F-341, F-342, F-79, F-57, P-76". Cut F-57.
- `explorations/coordinator/tools/orientation/regression/key.md:443`: "is refused (P-173, F-341, F-342, F-57)". Cut F-57.
- `explorations/coordinator/tools/orientation/regression/key.md:445`: "the checker statically, walk when the place runs (F-57)". Cite "F-342, F-341".
- `explorations/coordinator/tools/orientation/regression/key.md:450`: "P-173, F-341, F-342, F-57". Cut F-57.

Lines that stay: `key.md:324` cites F-57 for `x + 1` in code generic over `Integral`, which F-57 still states. No live line cites F-304, F-118 for unsigned printing, F-347 for the forked task or for walk's folded constant, or F-79 for `Types.INT_LITERAL`.

## FACTS and POSITIONS, for the applier

`record.py merge` repoints the pointers to F-74 and F-304 (F-263's "(F-74)", and the "(F-74)" at `POSITIONS.md:93` on walk's default by value, become F-341). Nothing else outside the chunk points to a claim that moved.
