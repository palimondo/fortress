<!-- The lines outside FACTS, POSITIONS and the ledger that cite an entry of chunk "inference" which this chunk merges or removes, or that cite an entry for a claim that moves; then the pointers in FACTS outside the chunk, for the applier. -->

# Repoints of chunk "inference"

## Lines to change when this chunk lands

- `.claude/skills/fortress-repo/references/sources.md:795`: "F-55, F-73, F-128, ..." in the sources of "Numbers". F-55 is merged into F-73: cite F-73 once, and cut F-55.
- `.claude/skills/fortress-repo/references/sources.md:728`: "the `Any` method removed, F-248 (flags 35, 36)". F-248 is merged into F-242, which holds the catch-all's removal: cite F-242.
- `explorations/coordinator/tools/orientation/regression/key.md:141`: "P-48, F-141, F-143, F-78, F-56, R-510, ...". F-56 is merged into F-87: cite F-87.
- `explorations/coordinator/review-queue.md:1247`: "**255, Does F-248 take the clarity pass's rewrite, whose definition of a fused…**". F-248 is merged into F-242: cite F-242.
- `explorations/coordinator/review-queue.md:1431`: "a `cast`, landed by climb batch 17's rung L (`2b1cd8e63`; F-243, F-250)". The casts at the identities' fallbacks are now F-59's: cite F-59 and F-250.

F-300 is removed. No live file cites it; the finished review `explorations/reviews/popl2019-rules-map.md:7` keeps its citation. F-51 and F-243 stay, each with the one claim that waits for a receiver's chunk; their citers are below.

## Lines to change when another chunk lands

- When chunk comprises lands and F-251 takes F-243's last claim: `explorations/coordinator/review-queue.md:545`, `:547` and `:548` (item 188: "F-243 and F-251"; "Home: POSITIONS, P-151; FACTS F-243; R-799"). Cite F-251, and cut F-243.
- When chunk numerals lands and F-342 takes F-73's reading of a tied numeral: `explorations/coordinator/review-queue.md:1351` (item 209, "Home: ... F-73"), and `.claude/skills/fortress-repo/references/sources.md:1190` ("folded in: F-57, F-73, ..." in the sources of "A numeral converts where it stands"). Cite F-342 for the tied numeral.

## FACTS and POSITIONS, for the applier

- F-250 (chunk comprises): "and F-85's (`additiveIdentity`'s and `multiplicativeIdentity`'s fallbacks written `cast[\T\](0)` and `cast[\T\](1)`, and `embiggen` typed `BigReduction[\T,T\]`)". It cites F-85, which never stated the casts. It should cite F-59 for the casts at the fallbacks. F-85's new line does not state `embiggen` either; no entry of this chunk holds it.
- F-253 (chunk overloading): "This inference lets the team's generic `distribute` over `K` run nested reductions under walk (F-248)". `record.py merge` repoints it to F-242, which holds the generic `distribute`. No other change.
- F-131 (chunk integers): its claims 9 ("Under walk `SUM <|1, 2, 3|>`, with no static argument, is 6, its list read at `ZZ32` (F-344)") and 10 ("an empty `SUM` over an additive group that is not a number dies (R-436)") now stand in F-59, not in F-228 as the map gives. When this chunk lands, F-131's chunk cuts them from F-131, with F-59 as their home.
