<!-- The plan of the re-sort's chunk "export" (29 entries of FACTS), from the sorting map of 2026-12-02, for its run beside the other chunks on the night of 2026-12-04: its receivers and givers outside the chunk by hand, then the map's lines for each entry by map-lines.py; the clarity workflow's re-sort mode reads it (tools/record-clarity/resort.md). -->

# The plan of the chunk "export"

The chunk is the sorting map's "The export check, the gate's checker stages and the checker's speed" (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), 29 entries, second in the map's order of application. Tonight, 2026-12-04, the twelve chunks run side by side, so no other chunk's run has written a part into this chunk, and none will before this run ends. Each part that crosses chunks is written once, by the chunk that holds the receiver (`explorations/coordinator/overnight-2026-12-04/briefs/P01-chunk-plans.md`, "The problem"). This chunk holds the receiver of each of its five crossing parts, so its writer writes all five.

Since the map's base, `274357bd3`, the chunk's 29 entries and its five givers changed only in their row citations, written `R-N` now (a word diff of each entry's line, with `row N` read as `R-N`). The entries that changed so: F-43, F-231, F-232, F-266, F-282, F-287, F-290, F-294, F-297, F-370, F-408, F-108 and F-354, and the five givers. The other 16 are unchanged. The map's claims hold as it gives them.

## Receivers: entries outside the chunk that take a claim from it

None. No entry of this chunk gives a claim to an entry outside it: `map.json`'s `cross_chunk_parts` holds no row whose `from_chunk` is `export`, and each part that leaves an entry of the chunk goes to F-286, in the chunk (from F-282, F-287, F-288 and F-297). The chunk's three merges also stay inside it: F-54 into F-53, F-254 into F-370, F-289 into F-111.

**"The checker: imports"**, a subject of this chunk by the map's section 3, has no owner entry and no home entry. Its only claims are F-281's claims 5, 6 and 7 (R-813, R-814), which the map sends "to a new entry" (`evidence/remains.md`, section 5). F-281 is in the chunk overloading, whose plan for tonight holds this part as one inside its own chunk, for its writer to settle by a split of F-281 (`runs/chunks/overloading/plan.md`, "Parts inside the chunk"). So that the part is written once, this chunk's writer makes no entry for the subject and adds none of those claims here.

## Givers: entries outside the chunk that send a claim to it

Add each claim to its taking entry, from the giver's words below, which are its text at the base. The giver keeps the claim: its own chunk, running beside this one, does not cut it, and the applier cuts it once this chunk has landed. The map copies no test or report pointer with these five parts (`map.json`, `copies` empty), and no step judged which go with them (`evidence/remains.md`, section 1, which names F-73, F-94, F-281 and F-365); the notes below say what in the giver serves each claim, for the writer to judge by `resort.md`, "Where a claim goes". F-408, F-65 and F-282 each take a claim here, so each goes to rewrite; all three are rewritten by the map in any case.

- **F-73**, the owner of "the checker: static-argument inference" (chunk inference), sends its claim 3 to F-408. F-73's words: "A coerced declaration ranks below one that needs no coercion. A tie among coerced declarations is refused, "Ambiguous coercion", outside three narrow cases (the report's section 3.2)." What serves it in F-73: "the refusal of a tie by `XXXInferAmbiguousCoercion`", and the detail `compile-ladder/rung-inference-checker/REPORT.md` section 3.2, which the claim itself cites; F-73 keeps both for its own claims. F-408 holds nothing on coercion now (a read of its line). F-349, walk's choice among coerced declarations, is the claim's twin on the other path (the claims file's overlap).
- **F-94**, merged into F-227 by the map (chunk comprises), sends its claim 3 to F-65. F-94's words: "A memo on the trait table keeps the count stage within its 900-second limit (R-688)." This is not F-65's memo. R-688 is FIXED (`3c67d5204`), and its notes name the memo: "the trait table shares context-free subtype and exclusion answers (`fortress.analyzer.ground.cache`)", `TraitTable.scala`'s `cacheGround`, whose test is the count stage; the row's notes cite `explorations/perf-probes/checker-speed/REPORT.md`. F-65's memo is that of `parents` and `excludesClause`, `fortress.analyzer.clauses.cache`. By `resort.md`, a closed row's number is cut unless the row is the entry's evidence. F-94's tests (`OverloadTwoBoundsClosed*`, `*TwoBoundsClosedTrait`) gate the bound, not the memo. How the chunk comprises keeps the claim in F-94 or F-227 while F-94 merges is that chunk's to settle; this chunk adds it to F-65 from the words above.
- **F-365**, of the chunk inference (its subject's owner is F-87), sends its claim 7 to F-65. F-365's words: "the memo of normalized arrow types keys an arrow type by its static parameters too, so that a generic function's type and an instance written alike are not taken for each other." The memo is `normalizeArrowTypeMemo` in `scala_src/types/TypeAnalyzer.scala`, keyed by the arrow's static parameters, with the switch `fortress.analyzer.normalize.arrow.cache` (a read of the file). F-365's report section (`compile-ladder/rung-static-argument-inferred/REPORT.md`, "Step 2") holds no sentence on the memo (a grep for "memo", "normaliz" and "cache"); its tests gate the reference, and none is named for the memo.
- **F-281**, of the chunk overloading (its subject's owner is F-75), sends its claim 4 to F-282. F-281's words: "the export check reads every operator too, each under its declared name only (F-287)." F-282 already holds it: "it reads every top-level operator under its declared name (F-287)", and F-287, in this chunk, owns its detail (`isCheckedName`, the span key never read). The writer checks that F-282's new line keeps it, and adds nothing else for it.
- **F-396**, the owner of "the compiled runtime: the one library on the compiled path" (chunk runtime), sends its claim 14 to F-408. F-396's words: "A call on `self` in `QQ comprises { Ratio }` takes `Ratio`'s declaration in every JVM (F-408)." F-408 already holds it: "So a call's choice and type no longer follow the JVM's identity hashes, and the one library's calls on `self` in `QQ` take `Ratio`'s declarations", gated by `compiler_tests/ComprisesSelfListedTypeCompiled` among its tests. The writer checks that F-408's new line keeps it, and adds nothing else for it. The runtime chunk's plan names the same part, kept in F-396 tonight.

The claim numbers are the map's (`map.json`, `cross_chunk_parts`). The claims blocks of the five givers are in the claims files that `map.json` names for them (`claims-checker-2.md` to `-5.md` of 2026-11-24 for F-73, F-94, F-281 and F-365; `evidence/claims-checker.md` for F-396); the entry's own text is the source.

## Points that the map left open for this chunk's writer

From the map's section 8, `evidence/remains.md`, the checks of 2026-11-24 (`postmortem-2026-11-24-record-regrowth/evidence/stale-claims.md`) and the map's lines below. The writer settles each by a bounded read before it rewords the claim, as `resort.md` says; where no read settles it, the claim stays as it stands and the question goes to `proposals.md`. The checks were not read again since 2026-11-24 for F-42, F-65, F-66, F-235, F-254, F-266, F-370, F-111 and F-354 (`remains.md`, section 6).

- F-42 cites F-53 for the count's early return, and F-53 no longer holds that claim (cites a thing that is gone).
- F-43 against F-80: settled at the base; F-43 says that the memo reuses a verdict only between contexts of one key (R-562 fixed). Section 8 still lists F-43's "memo's hidden errors" as a defect with no row. At the base F-43 says that the exclusion test reads a self-typed trait's own signatures, which the key does not hold, and that no run has shown a wrong hit from it; whether that is a limit or a defect for a new row is the writer's to settle. F-43 stays as it is by the map.
- F-53: "nothing crashes (F-233)" is beyond its support; the support is the count table's '#crash none' line. F-54, merged into F-53: whether its pointer to F-233 is unsupported in the same way.
- F-63: its reason for the abstract `split` pair is stale (the component declares both without a body, `FlatString` gives them bodies; the form holds); "no test gates that edit" is stale in part (the count stage runs the export check to its end and reads 0); the `QQ` clause of its report is `comprises { ... }` now; the ground of the `Condition.map` error and the referents of its history sentences (claims 5 and 7) are unsettled; it shares the `split` claim with F-286 and F-297, and R-355 and R-357 bear on it unnamed.
- F-65: the literal `FORTRESS_ANALYZER_CLAUSES_CACHE` is in no source file; the code reads the property `fortress.analyzer.clauses.cache` (`TraitTable.scala`).
- F-66 is not about the tree (the gate's procedure): removed, once each pointer to it is cut or repointed. Its checks: a `#stopped` table made true, and `gate/checker-count.txt` lives under `compile-ladder/climb-batch-N/gate/`. F-66, F-67, F-75 and F-90 lost status words, and which entry held which is not given.
- F-235: "the solver's three memos" are not all the checker's memos (beyond its support).
- F-240: its times, 110 s and 199 s at climb batch 37b's gate, were not read against the gate's log and `climb-batch-37b/gate/distance.txt`.
- F-254 (merged into F-370): what `Library/FortressLibrary.fss:131` should hold for its claim is unsettled.
- F-266 and F-370 state R-1032's Java exception as plain fact, and R-1032 is CONTESTED: `resort.md` keeps a contested row's behaviour as a limit, with its row.
- F-286 cites a comment line of `List.fsi`; `AnyList`'s `excludes` clause is two lines below. A line number is cut in any case.
- F-290: its counts (624, 92, 25) are of one tree and were not measured again.
- F-295, claim 4: a defect that names no row (`remains.md`, section 3). Before a writer treats it as a defect, he checks whether the team built the behaviour on purpose.
- F-111: "the count stage calls `Shell.compilerPhases` with `PhaseOrder.compilerPhaseOrder`" is false today: since 2026-10-24 the count stage runs `WorldFlip -stop check`, the same six phases as the distance stage. Its line numbers of `WorldFlip.java` are wrong, and cut in any case.
- F-354: "two cold compiles by one build give equal classes, 590 of 590" is beyond its support: the source shows it for the base build's code, and this tree's `CompilerBuiltin` compiled twice with 16 of 312 classes differing (`compile-ladder/plan-31/probes/probe-y.md`).

## The entries

F-42, F-43, F-53, F-54, F-63, F-65, F-66, F-231, F-232, F-235, F-236, F-240, F-254, F-266, F-282, F-286, F-287, F-288, F-289, F-290, F-294, F-297, F-334, F-370, F-408, F-108, F-111, F-295, F-354.

## The sorting map's lines for these entries

Data from the sorting map, ../../sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-42
- The map's line: F-42 · rewritten in place: "the gate: how the count and distance stages run" (owner F-111) · cut: property 2, 3 · check: cites a thing that is gone.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: H-stages "the gate: how the count and distance stages run", owner F-111 (claims 1); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 2, 3).
- Claims to move out of the entry, by kind: property 2, 3.
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-43 (in this chunk), F-53 (in this chunk), F-54 (in this chunk), F-61 (not in this chunk, chunk runtime), F-66 (in this chunk), F-111 (in this chunk), F-245 (not in this chunk, chunk overloading), F-281 (not in this chunk, chunk overloading), F-285 (not in this chunk, chunk inference), F-287 (in this chunk), F-288 (in this chunk), F-289 (in this chunk), F-290 (in this chunk), F-295 (in this chunk), F-296 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate cut
  - claim 3: fate cut
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-42 "The compiled checker skips a compilation unit's overloading and return-type checks"

Claims:
1. `StaticChecker` skips a unit's overloading and return-type checks when an earlier stage of that unit reported an error. *the checker: stage order* | property
2. So clearing an early error can raise the checker count. *the harness and the gate: checker count and distance* | property
3. The distance runs every stage of every unit, so these errors are not hidden from it. *the harness and the gate: checker count and distance* | property

Overlap:
- 1: none found as a rule; F-53 states that each unit stops at its first failing stage in the count. Searched "early return", "OverloadingChecker", "first failing".
- 2, 3: F-53 (the count's and the distance's scopes), F-295 (the distance counts each api's errors). Searched "checker count", "distance".

Checks: `StaticChecker.java:268-279` agrees (S1). The pointer to F-53 for the early return no longer holds after the pilot's rewrite of F-53: cites a thing that is gone (SC, F-42). Detail cite "its opening section" has no number (S1).

Shape: one subject (the checker: stage order), with its effect on the gate's numbers. Title: the skip of later checks; the body serves it.
~~~

### F-43
- The map's line: F-43 · stays as it is: "the checker: speed, memos and memory" (owner F-65) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: C-speed "the checker: speed, memos and memory", owner F-65 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11).
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (in this chunk), F-53 (in this chunk), F-54 (in this chunk), F-61 (not in this chunk, chunk runtime), F-66 (in this chunk), F-111 (in this chunk), F-245 (not in this chunk, chunk overloading), F-281 (not in this chunk, chunk overloading), F-285 (not in this chunk, chunk inference), F-287 (in this chunk), F-288 (in this chunk), F-289 (in this chunk), F-290 (in this chunk), F-295 (in this chunk), F-296 (not in this chunk, chunk overloading).
- Group of overlap O29, "The overloading memo": whether the memo keeps every input or hides errors across traits; with F-80 (not in this chunk, chunk overloading).
- Group of overlap O53, "Memos and speed": the memos, the 8,000-byte limit, the stage times; with F-65 (in this chunk), F-94 (not in this chunk, chunk comprises), F-231 (in this chunk), F-235 (in this chunk), F-236 (in this chunk), F-240 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate gone
  - claim 2: fate gone
  - claim 3: fate gone
  - claim 4: role requirement, serves 5, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role mechanism, serves 5, fate stays
  - claim 7: role condition, serves 5, fate stays
  - claim 8: role condition, serves 5, fate stays
  - claim 9: role evidence, serves 5, fate stays
  - claim 10: role evidence, serves 5, fate stays
  - claim 11: role evidence, serves 5, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-43, "The overloading checker's memo reuses a "valid" verdict only between contexts with the ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-1.md): F-43 · rewritten in place: "the checker: speed, memos and memory" (owner F-65) · cut: copied gate value (4) · defects: no row named (1, 3).
- Now: F-43 · stays as it is: "the checker: speed, memos and memory" (owner F-65) · refreshed (was rewritten).
- Claims:
  - c1 · defect · gone at the base · the checker: speed, memos and memory · The overloading checker's memo hides some errors, which ones changing from build to build.
  - c2 · property · gone at the base · the checker: speed, memos and memory · It keeps a "valid" verdict per pair, so a pair valid for one inheriting trait is taken as valid for the next, in hash-set order.
  - c3 · defect · gone at the base · the checker: speed, memos and memory · The memo is on by default, so a plain `fortress compile` can miss these errors.
  - c4 · property · requirement of c5 · the checker: speed, memos and memory · The JVM property `-Dfortress.analyzer.overload.cache=false` turns the memo off, and the gate's count and distance stages set it. → stays
  - c5 · property · claim · the checker: speed, memos and memory · The overloading checker's memo reuses a "valid" verdict only between contexts with the same key. → stays
  - c6 · property · mechanism of c5 · the checker: speed, memos and memory · The key holds the pair's two signatures as instantiated, their `self` positions, every signature of the context, whether they are dotted methods and the static parameters in scope, which fix each context's oracle (R-562, fixed). → stays
  - c7 · property · condition of c5 · the checker: speed, memos and memory · The exclusion test also reads a self-typed trait's own signatures, which the key does not hold; no run has shown a wrong hit from it. → stays
  - c8 · property · condition of c5 · the checker: speed, memos and memory · The memo is on by default (`OverloadingChecker.scala:79`). → stays
  - c9 · history · evidence of c5 · the checker: speed, memos and memory · At the fix the count stage gave the same errors with the memo on and off, in one run; no run has compared them since. → stays
  - c10 · tests · evidence of c5 · the checker: speed, memos and memory · Gated by `XXXFunctionalMethodMeetJoinOfClosedTraits`, which the harness compiles with the memo on. → stays
  - c11 · pointer · evidence of c5 · the checker: speed, memos and memory · Detail in `rung-overloading-checker/REPORT.md` section 7 and the post-mortem's `pilot-2/f43-settled.md` section 2. → stays
- Overlap:
  - c5, c6: none found beyond F-65's memos (searched "memo", "overload.cache"). c4: F-111 states how the stages run (searched "overload.cache": F-43 alone).
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the overloading memo reuses a verdict only between contexts of one key, and the gate runs with it off (c5, c4); the body serves it.
- Note: c1 to c3 are gone at the base: the memo no longer hides errors (R-562 is FIXED). c4 was cut on 2026-11-24 as a copied gate value; at the base it is half of the opening and tells how the gate's stages read the checker, so it stays.
~~~

### F-53
- The map's line: F-53 · rewritten in place: "the gate: the values of the checker count and the distance" (owner) · check: beyond its support · check: see its claims file · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 1, 2, 3, 4, 5, 6, 7).
- Today's checks: beyond its support; open: "nothing crashes (F-233)" is beyond its support; the support is the count table's '#crash none' line, not F-233..
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (in this chunk), F-43 (in this chunk), F-54 (in this chunk), F-61 (not in this chunk, chunk runtime), F-66 (in this chunk), F-111 (in this chunk), F-245 (not in this chunk, chunk overloading), F-281 (not in this chunk, chunk overloading), F-285 (not in this chunk, chunk inference), F-287 (in this chunk), F-288 (in this chunk), F-289 (in this chunk), F-290 (in this chunk), F-295 (in this chunk), F-296 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role requirement, serves 1, fate stays
  - claim 7: role requirement, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-53, "At the last landed gate, climb batch 37b's, the distance to the switch-over is 0 errors ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-1.md): F-53 · rewritten in place: "the gate: the values of the checker count and the distance" (owner) · out: detail 1, 7 · check: beyond its support.
- Now: F-53 · rewritten in place: "the gate: the values of the checker count and the distance" (owner) · check: beyond its support · check: see its claims file · refreshed.
- Claims:
  - c1 · detail · claim · the gate: the values of the checker count and the distance · At the last landed gate, climb batch 37b's, the distance to the switch-over is 0 errors and the checker count is 0. → stays
  - c2 · property · condition of c1 · the gate: the values of the checker count and the distance · The distance counts the checker's distinct errors over fourteen components of the interpreter's library and their apis. → stays
  - c3 · property · condition of c1 · the gate: the values of the checker count and the distance · It runs every stage of each component whatever earlier stages reported, and classes errors by root cause. → stays
  - c4 · pointer · condition of c1 · the gate: the values of the checker count and the distance · At that gate it checks `value object Char` to its end. → stays
  - c5 · property · condition of c1 · the gate: the values of the checker count and the distance · The count checks only `FortressLibrary` with its imported apis, each unit stopping at its first failing stage; it reads 0, and nothing crashes. → stays
  - c6 · pointer · requirement of c1 · the gate: the values of the checker count and the distance · A rise in either turns no gate red on its own; the count stage can still turn it red on F-66's faults (P-39). → stays
  - c7 · detail · requirement of c1 · the gate: the values of the checker count and the distance · A rung takes the last landed gate's tables as its starting values, at the paths given. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-1.md`, F-53; a claim new at the base names its overlaps in its sentence.
- Checks: beyond its support; open: "nothing crashes (F-233)" is beyond its support; the support is the count table's '#crash none' line, not F-233.
- Shape: one subject. Title: the distance and the count at the last landed gate (c1); the body serves it.
- Note: c1 is the count's current value, which this entry holds for the record (the coordinator skill's record part: one entry holds a count that each landing changes); c7 tells a rung where its starting values are.
~~~

### F-54
- The map's line: F-54 · merged into F-53: it repeats F-53.
- Shape: one subject. Disposition: merged. Merged into F-53 (in this chunk): it repeats F-53.
- Subjects of its claims: H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 1, 2, 3).
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (in this chunk), F-43 (in this chunk), F-53 (in this chunk), F-61 (not in this chunk, chunk runtime), F-66 (in this chunk), F-111 (in this chunk), F-245 (not in this chunk, chunk overloading), F-281 (not in this chunk, chunk overloading), F-285 (not in this chunk, chunk inference), F-287 (in this chunk), F-288 (in this chunk), F-289 (in this chunk), F-290 (in this chunk), F-295 (in this chunk), F-296 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-53
  - claim 2: fate move F-53
  - claim 3: fate move F-53
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-54 "The gate classes the distance to the switch-over by root cause"

Claims:
1. The gate classes the distance by root cause in `#class` rows, such as X1, BR and OT, assigned by `classify.py`; at 0 there are none. *the harness and the gate: checker count and distance* | property
2. F-53 gives the last total. *the harness and the gate: checker count and distance* | pointer
3. That gate's `distance.txt` reads '#crash none': `Char` and `FortressLibrary` are checked to their end. *the harness and the gate: checker count and distance* | pointer (F-334, F-233)

Overlap:
- 1: F-295 (classify.py), F-53 ("classes the errors by root cause (F-54)"). Searched "classify.py", "#class".
- 3: F-53, F-281, F-288, F-334. Searched "#crash".

Checks: `classify.py`, `table.py:112` agree; 0 `#class` rows and '#crash none' at climb batch 36 (S1). No SC finding; the same pointer to F-233 as F-53's (SC, F-53) applies to claim 3's words "the `FortressLibrary` component to its end too (F-233)" by the same reading, not stated by SC for F-54.

Shape: one subject (the harness and the gate: checker count and distance). Title: classes by cause; the body serves it, and repeats F-53.
~~~

### F-63
- The map's line: F-63 · rewritten in place: "the library: the api's members against its components" (owner F-286) · check: false today, false today, cites a thing that is gone, unsettled, to investigate, unsettled, to investigate, cites a thing that is gone, unsettled, to investigate · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-apialign "the library: the api's members against its components", owner F-286 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Today's checks: cites a thing that is gone or moved; false today; unsettled, to investigate.
- Group of overlap O7, "The ellipsis comprises": the refusal of a type that extends a trait whose comprises has ... (R-354); with F-64 (not in this chunk, chunk comprises), F-72 (not in this chunk, chunk comprises).
- Group of overlap O56, "The export check and abstract members": the rule, R-834, R-839, R-842, the abstract members counted; with F-83 (not in this chunk, chunk arrays), F-281 (not in this chunk, chunk overloading), F-282 (in this chunk), F-286 (in this chunk), F-287 (in this chunk), F-288 (in this chunk), F-294 (in this chunk), F-297 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role claim, fate stays
  - claim 5: role evidence, serves 1, 2, fate stays
  - claim 6: role claim, fate stays
  - claim 7: role evidence, serves 3, fate stays
  - claim 8: role requirement, serves 4, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-63, "The one library's api declares `String`'s `split` and `splitWithOffsets` once, abstract ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-2.md): F-63 · split: keeps "the library: the api's members against its components" (owner F-286) · parts: "the checker: comprises clauses and closed traits" (8) to F-64 · out: history 5, 7 · check: false today, cites a thing that is gone, unsettled.
- Now: F-63 · rewritten in place: "the library: the api's members against its components" (owner F-286) · check: false today, false today, cites a thing that is gone, unsettled, to investigate, unsettled, to investigate, cites a thing that is gone, unsettled, to investigate · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: the api's members against its components · The api declares `String`'s `split` and `splitWithOffsets` once, abstract. → stays
  - c2 · property · claim · the library: the api's members against its components · `List` redeclares no `zip`; the inherited `ZeroIndexed.zip` serves. → stays
  - c3 · property · claim · the library: the api's members against its components · `Condition.map` returns `Condition[\G\]`, the component's type. → stays
  - c4 · property · claim · the library: the api's members against its components · `QQ` is closed by `comprises { ... }`, since its one value type `Ratio` is private. → stays
  - c5 · history · evidence of c1, c2 · the library: the api's members against its components · In their earlier forms the pair and `List`'s `zip` made the checker refuse the api; the other repairs tried read the same count. → stays
  - c6 · choice · claim · the library: the api's members against its components · The forms kept follow the specification's export rules (the report's Decisions). → stays
  - c7 · history · evidence of c3 · the library: the api's members against its components · The `Condition.map` error was seen only under a checker change that did not land; otherwise it is read from the export check, and no test gates the edit. → stays
  - c8 · property · requirement of c4 · the library: the api's members against its components · No api-declared type extends `QQ`, so F-64's refusal does not arise. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-2.md`, F-63; a claim new at the base names its overlaps in its sentence.
- Checks: false today; false today; cites a thing that is gone or moved; unsettled, to investigate; unsettled, to investigate; cites a thing that is gone or moved; unsettled, to investigate
- Shape: one subject. Title: the four api declarations (c1 to c4); the body serves it.
- Note: c8 tells what closing `QQ` by `...` means (F-64's refusal does not arise), so it goes with c4; c5 and c7 are the measured and the inferred evidence of c1 to c3.
~~~

### F-65
- The map's line: F-65 · rewritten in place: "the checker: speed, memos and memory" (owner) · check: cites a thing that is gone · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-speed "the checker: speed, memos and memory", owner F-65 (claims 1, 2, 3, 4, 5, 6).
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O53, "Memos and speed": the memos, the 8,000-byte limit, the stage times; with F-43 (in this chunk), F-94 (not in this chunk, chunk comprises), F-231 (in this chunk), F-235 (in this chunk), F-236 (in this chunk), F-240 (in this chunk).
- Sent here by the map: claim 3 of F-94 (not in this chunk, chunk comprises), subject "the checker: speed, memos and memory", owner F-65.
- Sent here by the map: claim 7 of F-365 (not in this chunk, chunk inference), subject "the checker: speed, memos and memory", owner F-65.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: role requirement, fate stays
  - claim 6: fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-65 "The checker memoizes `TypeAnalyzer.parents` and `excludesClause` per trait table"

Claims:
1. The checker memoizes `parents` and `excludesClause` per trait table, and the memo changes no answer. *the checker: trait-table memo* | property
2. `FORTRESS_ANALYZER_CLAUSES_CACHE=false` turns it off. *the checker: trait-table memo* | detail
3. By reading, both functions depend only on the table and the type. *the checker: trait-table memo* | property
4. A differential on climb batch 7C's tree gave the same 626 and 75 errors with the memo off and on. *the checker: trait-table memo* | history
5. With the memo off the count stage took 1,149 s against 112 s. *the checker: time* | detail
6. F-240 gives today's time with the memo on; with it off, not measured since. *the checker: time* | pointer

Overlap:
- 1, 3: F-255 (reads `excludesClause`; "none of these readers moved a result"). Searched "excludesClause", "parents", "memo" (F-43, F-80 are the overloading memo, another memo).

Checks: `TraitTable.scala:116-121` agrees (S2). The literal `FORTRESS_ANALYZER_CLAUSES_CACHE` is not in the source; the code reads `fortress.analyzer.clauses.cache`: cites a thing that is gone (SC, F-65; S2).

Shape: one subject (the checker: trait-table memo). Title: the memo changes no answer; the body serves it, with timings as detail.
~~~

### F-66
- The map's line: F-66 · not about the tree: the gate's procedure · check: false today, cites a thing that is gone · refreshed.
- Shape: not about the tree. Disposition: not about the tree.
- Subjects of its claims: H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 1, 2, 3, 4, 5).
- Today's checks: cites a thing that is gone or moved; false today.
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (in this chunk), F-43 (in this chunk), F-53 (in this chunk), F-54 (in this chunk), F-61 (not in this chunk, chunk runtime), F-111 (in this chunk), F-245 (not in this chunk, chunk overloading), F-281 (not in this chunk, chunk overloading), F-285 (not in this chunk, chunk inference), F-287 (in this chunk), F-288 (in this chunk), F-289 (in this chunk), F-290 (in this chunk), F-295 (in this chunk), F-296 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role condition, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-66 "The checker-count stage's table, `gate/checker-count.txt`, lands with every batch"

Claims:
1. The checker-count table lands with every batch beside the gate's `summary.txt`. *the harness and the gate: checker count and distance* | property
2. Its total at the last landed gate is F-53's count. *the harness and the gate: checker count and distance* | pointer
3. Step 8 of a batch's gate compares it with the newest landed table. *the harness and the gate: checker count and distance* | detail
4. The total is never red on its own (P-39), since a fix can raise it and two rungs' effects do not add. *the harness and the gate: checker count and distance* | property (pointer P-39)
5. The gate is red on an undeclared crash line, a table with no total, and a stale shadow `StaticChecker`. *the harness and the gate: checker count and distance* | property

Overlap:
- 1, 4, 5: F-53 (the tables, "turns no gate red on its own", "the faults that F-66 names"). Searched "checker-count.txt", "P-39", "expectedCheckerCrash", "shadow".

Checks: `run.sh`, the shadow copy and the tracked `StaticChecker` found (S2). "A `#stopped` table is red" was made true: false today (SC, F-66). `gate/checker-count.txt` is under `climb-batch-N/gate/`, not `compile-ladder/gate/`: cites a thing that is gone (SC, F-66; S2).

Shape: about how the project works (the gate's procedure), one subject. Title: the table lands with each batch; the body serves it.
~~~

### F-231
- The map's line: F-231 · rewritten in place: "the checker: speed, memos and memory" (owner F-65) · cut: history 4 · refreshed.
- Shape: mostly history or plan. Disposition: rewritten.
- Subjects of its claims: C-speed "the checker: speed, memos and memory", owner F-65 (claims 1, 2, 3, 4, 5, 6, 7).
- Claims to move out of the entry, by kind: history 4.
- Group of overlap O53, "Memos and speed": the memos, the 8,000-byte limit, the stage times; with F-43 (in this chunk), F-65 (in this chunk), F-94 (not in this chunk, chunk comprises), F-235 (in this chunk), F-236 (in this chunk), F-240 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role requirement, fate stays
  - claim 3: role evidence, fate stays
  - claim 4: role history, fate cut
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-231 "The generated AST walker is split into eight methods that the JVM compiles"

1. `Walker.walk` in the generated `FortressAst.scala` is split into eight methods under HotSpot's 8,000-byte limit. — *the checker: speed and memos*; kind: **property**; overlap: F-236 ("`WalkerJUTest` still guards `Walker` (F-231)"), compiler.md:263; checks: sound (scout).
2. As one method of 31,704 bytes it ran interpreted, and every substitution and normalization goes through it. — *the checker: speed and memos*; kind: **history**.
3. The split took the count stage from 911 s to about 340 s and the distance stage from 2,375 s to 931 s, on climb batch 15's code. — *the harness and the gate: stage times*; kind: **detail**.
4. About 95 % of the remaining type-check time was the solver reducing formulas again, which the memos now answer (F-235). — *the checker: speed and memos*; kind: **history**.
5. F-240 gives the stages' times now. — kind: **pointer**.
6. Gated by `WalkerJUTest`, which fails past 8,000 bytes and checks the split's answers. — kind: **tests**; checks: found (scout).
7. Detail in `checker-speed-2/REPORT.md`. — kind: **pointer**.

- Shape: one subject (the checker: speed and memos), mostly history and detail.
- Title: claim 1; the body serves it with its history and timings.
~~~

### F-232
- The map's line: F-232 · rewritten in place: "both paths: deterministic order" (owner) · defects: R-430 (5).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: B-order "both paths: deterministic order", owner F-232 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 5, ledger row 430.
- Group of overlap O51, "Omitted types": a type left out taken from the api (R-405, R-1032); with F-254 (in this chunk), F-266 (in this chunk), F-297 (in this chunk), F-370 (in this chunk), F-371 (not in this chunk, chunk harness).
- Group of overlap O63, "Candidate order and hashes": the linear extension, identity hashes, order of emitted code; with F-76 (not in this chunk, chunk overloading), F-108 (in this chunk), F-334 (in this chunk), F-354 (in this chunk), F-377 (not in this chunk, chunk comprises), F-396 (not in this chunk, chunk runtime), F-408 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-232 "The syntax tree's hashes do not depend on the JVM's identity hashes"

1. Every generated node's hash starts from its class name's hash, written by makeAST's post-processing and the in-repo generators. — *the checker: node hashes*; kind: **property**; overlap: none found (searched `NodeHash`, "identity hash": F-354 and F-408 name identity hashes for other orders); checks: `build.xml:698-716` found (scout).
2. A field whose type holds an `Option` is hashed by `NodeHash.of`, since PLT `Option` hashes by identity. — *the checker: node hashes*; kind: **property**; overlap: none found; checks: sound (scout).
3. So hash maps and sets of nodes, and the apis that `checkApis` takes, iterate in one order. — *the checker: node hashes*; kind: **property**; overlap: none found; checks: sound (scout).
4. An inference variable's id hashes by identity, but no count-stage output moves through it. — *the checker: node hashes*; kind: **property**; overlap: none found; checks: `NodeFactory.java:1166-1184` found (scout).
5. Walk's `_WrappedFValue` hashes by walk's own hash, which can be an identity hash (R-430). — *walk: value hashes*; kind: **defect** (R-430); overlap: none found (searched "R-430"); checks: R-430 NEGATIVE-VERIFIED, agrees (scout).
6. `DeclaredFunction`s still hash by identity, but no choice of `ApiTypeExtractor` (F-254) nor among a call's declarations (F-408) depends on their order. — *the checker: node hashes*; kind: **property**; overlap: F-254 (same claim, "does not depend on the JVM's identity-hash order"), F-408 ("no longer follow the JVM's identity hashes"); checks: R-737 FIXED (scout).
7. Gated by `NodeHashJUTest`, and R-737's repair by `OmittedReturnTypeFromApi`. — kind: **tests**; checks: found (scout).
8. Detail in `rung-ast-hashes` report. — kind: **pointer**.

- Shape: one subject (the checker: node hashes), with a walk defect.
- Title: claims 1 to 4; the body serves it.
~~~

### F-235
- The map's line: F-235 · rewritten in place: "the checker: speed, memos and memory" (owner F-65) · check: beyond its support · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-speed "the checker: speed, memos and memory", owner F-65 (claims 1, 2, 3, 4, 5, 6, 7).
- Today's checks: beyond its support.
- Group of overlap O53, "Memos and speed": the memos, the 8,000-byte limit, the stage times; with F-43 (in this chunk), F-65 (in this chunk), F-94 (not in this chunk, chunk comprises), F-231 (in this chunk), F-236 (in this chunk), F-240 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role mechanism, fate stays
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-235 "The compiled checker reduces a formula once in each analyzer"

1. The checker memoizes formula reduction per analyzer, exclusion questions with renamed inference variables per trait table, and type lookup by name per trait table. — *the checker: speed and memos*; kind: **property**; overlap: F-65 (another memo, `parents` and `excludesClause`), F-43 (the overloading checker's memo, which hides errors), F-94 (trait-table memo); checks: stale: these three are not all the checker's memos (beyond its support; followups-checker-3).
2. Each memo's key holds every input its answer reads; a context-reading answer is marked and one that opened a size is not kept. — *the checker: speed and memos*; kind: **property**; overlap: none found (searched "memo"); checks: cited line ranges not checked (scout).
3. Each memo has a switch, default on (`fortress.analyzer.reduce.cache`, `.exclusion.cache`, `.typecons.cache`). — *the checker: speed and memos*; kind: **detail**; checks: switches found (scout).
4. The count stage went from 437 s to 97 s with equal outputs, and audits found 0 differences. — *the harness and the gate: stage times*; kind: **detail**.
5. A new memo of the checker follows the same rule. — *the checker: speed and memos*; kind: **choice** (a rule for later work, no decision named); overlap: compiler.md:277 ("If the pass reuses an answer ... as a memo does, audit it"); checks: none.
6. Gated by `ReductionMemoJUTest`, `ExclusionMemoJUTest`, `TraitTableMemoJUTest`. — kind: **tests**; checks: found, as `.scala` (scout).
7. Detail in `rung-solver-speed` report. — kind: **pointer**.

- Shape: one subject (the checker: speed and memos).
- Title: claim 1; the body serves it.
~~~

### F-236
- The map's line: F-236 · stays as it is: "the gate: the method-size guard" (owner) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: H-methsize "the gate: the method-size guard", owner F-236 (claims 1, 2, 3, 4, 5).
- Group of overlap O53, "Memos and speed": the memos, the 8,000-byte limit, the stage times; with F-43 (in this chunk), F-65 (in this chunk), F-94 (not in this chunk, chunk comprises), F-231 (in this chunk), F-235 (in this chunk), F-240 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role condition, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-236 "Every method of the build is within HotSpot's 8,000-byte limit but twelve"

1. Every method of the build is under 8,000 bytes but twelve. — *the harness and the gate: method-size guard*; kind: **property**; overlap: F-231 (the same limit, for `Walker`), compiler.md:263 and :280; checks: 12 `listed(` entries, names match (scout).
2. `MethodSizeJUTest` fails on an unlisted method past the limit and on a listed one gone or back under it. — *the harness and the gate: method-size guard*; kind: **property**; overlap: compiler.md:263; checks: found (scout).
3. The twelve are named, with `HygienicRenamer.walk` never constructed and four test-data methods that no suite runs. — *the harness and the gate: method-size guard*; kind: **detail**; checks: match (scout).
4. `WalkerJUTest` still guards `Walker` (F-231). — kind: **pointer**.
5. Detail in `rung-solver-speed/REPORT.md` section 8. — kind: **pointer**.

- Shape: one subject (the harness and the gate: method-size guard).
- Title: claims 1 and 2; the body serves it.
~~~

### F-240
- The map's line: F-240 · rewritten in place: "the gate: how the count and distance stages run" (owner F-111) · cut: detail 4; history 2, 3, 5 · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: H-stages "the gate: how the count and distance stages run", owner F-111 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Claims to move out of the entry, by kind: history 2, 3, 5; detail 4.
- Group of overlap O53, "Memos and speed": the memos, the 8,000-byte limit, the stage times; with F-43 (in this chunk), F-65 (in this chunk), F-94 (not in this chunk, chunk comprises), F-231 (in this chunk), F-235 (in this chunk), F-236 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role history, fate cut
  - claim 3: role history, fate cut
  - claim 4: role history, fate cut
  - claim 5: role history, fate cut
  - claim 6: role evidence, serves 1, fate stays
  - claim 7: role requirement, serves 1, fate stays
  - claim 8: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-240, "The checker's count stage takes about 110 s and its distance stage 199 s at the last ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-3.md): F-240 · rewritten in place: "the gate: how the count and distance stages run" (owner F-111) · out: history 2, 3, 5; detail 1, 4.
- Now: F-240 · rewritten in place: "the gate: how the count and distance stages run" (owner F-111) · cut: detail 4; history 2, 3, 5 · refreshed.
- Claims:
  - c1 · detail · claim · the gate: how the count and distance stages run · The checker's count stage takes about 110 s and its distance stage 199 s at the last landed gate, climb batch 37b's. → stays
  - c2 · history · history · the gate: how the count and distance stages run · At climb batch 15b's gate they took 325 s and 1,075 s; the solver's memos make most of the difference. → cut
  - c3 · history · history · the gate: how the count and distance stages run · The rise from about 90 s at batch 21b is the library check now run past its type errors into the export check, by one rung run each. → cut
  - c4 · detail · history · the gate: how the count and distance stages run · Checking every symbolic operator costs the count stage about 15 to 25 %. → cut
  - c5 · history · history · the gate: how the count and distance stages run · From batch 22's gate to 26's the stage stayed between 150 s and 180 s; both halved at batch 27's, cause not measured. → cut
  - c6 · property · evidence of c1 · the gate: how the count and distance stages run · The count table records no seconds, so the times are the file times of the gate's log; the distance stage ran under `testFast`'s load, against 196 s at a lighter load at climb batch 37's. → stays
  - c7 · property · requirement of c1 · the gate: how the count and distance stages run · Load can lengthen a stage more than twofold (217 s at load 3.3 against 574 s at 4.6 to 5.3), so times compare only under like load. → stays
  - c8 · pointer · evidence of c1 · the gate: how the count and distance stages run · Source the gate log; detail in twelve batch reviews. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-3.md`, F-240; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the two stages' times at the last landed gate (c1); the body serves it, with its history of past gates to cut.
- Note: c1, the opening's claim, was put "out" as detail on 2026-11-24; it is the entry's present value. c8 keeps only the sources of c1, c6 and c7: the gate's log, `climb-batch-37b/gate/distance.txt` and the review that states the load rule.
~~~

### F-254
- The map's line: F-254 · merged into F-370: F-370 owns the wider rule · cut: history 5 · check: unsettled, to investigate · refreshed.
- Shape: one subject. Disposition: merged. Merged into F-370 (in this chunk): F-370 owns the wider rule.
- Subjects of its claims: C-export "the checker: the export check and types taken from the api", owner F-282 (claims 1, 2, 3, 6, 7, 8); B-order "both paths: deterministic order", owner F-232 (claims 4); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 5).
- Claims to move out of the entry, by kind: history 5.
- Today's checks: unsettled, to investigate.
- Group of overlap O51, "Omitted types": a type left out taken from the api (R-405, R-1032); with F-232 (in this chunk), F-266 (in this chunk), F-297 (in this chunk), F-370 (in this chunk), F-371 (not in this chunk, chunk harness).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-370
  - claim 2: fate move F-370
  - claim 3: fate move F-370
  - claim 4: role condition, fate move F-370
  - claim 5: role history, fate cut
  - claim 6: role evidence, fate move F-370
  - claim 7: role evidence, fate move F-370
  - claim 8: fate move F-370
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-254 "In the compiled checker, a function or method that leaves out its return type takes it from the one declaration of the exported api"

1. A function or method that leaves out its return type takes it from the one api declaration whose parameter types are its own. — *the checker: omitted types from the api*; kind: **property**; overlap: F-370 ("takes each type that a component's declaration leaves out from the exported api's declaration ... F-254 gives the api declaration"); checks: sound (scout).
2. `ApiTypeExtractor` compares parameter types as the export check does, an untyped parameter matching any type. — *the checker: omitted types from the api*; kind: **property**; overlap: F-370; checks: `equalTypes` at :195, :199 (scout).
3. With no match or several, it takes none and leaves the declaration as written. — *the checker: omitted types from the api*; kind: **property**; overlap: none found beyond F-370; checks: sound (scout).
4. So the choice does not follow identity-hash order, and no stage output is known to move with it (F-232). — *the checker: node hashes*; kind: **property**; overlap: F-232 (same claim from the other side); checks: sound (scout).
5. The error at `FortressLibrary.fss:131` (`BIG LEXICO`'s omitted return type), which came and went, is gone from both stages. — *the harness and the gate: distance and count*; kind: **history**; checks: stale: the scout reads `:131` as `BIG LEXICO` text without saying which claim it holds (unsettled).
6. Evidence read in `ApiTypeExtractor.scala:77-126`, `:193-209`. — kind: **detail**.
7. Tests: `OmittedReturnTypeFromApi`, `OmittedMethodReturnTypeFromApi`. — kind: **tests**; checks: found (scout).
8. Detail in `rung-checker-four-rows` report. — kind: **pointer**.

- Shape: one subject (the checker: omitted types from the api), with a node-hash claim.
- Title: claim 1; the body serves it. F-370 owns the wider rule.
~~~

### F-266
- The map's line: F-266 · rewritten in place: "the checker: the export check and types taken from the api" (owner F-282) · cut: history 3 · defects: R-405 (4); R-1032 (5) · check: a ledger row's status disagrees · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-export "the checker: the export check and types taken from the api", owner F-282 (claims 1, 2, 3, 4, 5, 6, 7).
- Claims to move out of the entry, by kind: history 3.
- Defect: claim 4, ledger row 405.
- Defect: claim 5, ledger row 1032.
- Today's checks: a ledger row's status disagrees.
- Group of overlap O51, "Omitted types": a type left out taken from the api (R-405, R-1032); with F-232 (in this chunk), F-254 (in this chunk), F-297 (in this chunk), F-370 (in this chunk), F-371 (not in this chunk, chunk harness).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role requirement, fate stays
  - claim 3: role history, fate cut
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
  - claim 7: role evidence, fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-266 "The compiled checker refuses a local function's parameter that has no type"

1. The checker refuses an untyped local function parameter, "Missing parameter type for i", as at top level. — *the checker: untyped parameters*; kind: **property**; overlap: F-370 ("F-266, on a local function's"), revival-changes.md:136; checks: `STypeEnv.scala:75`, `:200` agree (scout).
2. Write the type: the specification asks for inference of a left-out type and does not describe it. — *the specification: parameter type inference*; kind: **property**; overlap: F-371 (the team's texts describe no inference); checks: Appendix I section found (scout).
3. Such a local function crashed the checker before the fix (R-620, R-621). — kind: **history**; checks: rows FIXED (scout).
4. Compiled, an untyped parameter is refused where no api gives its type (R-405); under walk it fails only where its method implements an abstract one. — *the checker: untyped parameters*; kind: **defect** (R-405); overlap: F-370 (R-405); checks: R-405 NEGATIVE-VERIFIED (scout).
5. An object's own untyped value parameter stops the checker with a Java exception (R-1032). — *the checker: untyped parameters*; kind: **defect** (R-1032); overlap: F-370 (same, R-1032); checks: stale: R-1032 is CONTESTED, the entry states it as plain fact (a ledger row's status disagrees).
6. Gated by `XXXLocalFunctionUntypedParam`, `XXXLocalFunctionUntypedParamInLoop`. — kind: **tests**; checks: found (scout).
7. The code is `STypeEnv.scala:75` and `:200`. — kind: **detail**.

- Shape: one subject (the checker: untyped parameters), with a specification reading.
- Title: claim 1; the body serves it. F-370 says claims 4 and 5 too.
~~~

### F-282
- The map's line: F-282 · split: keeps "the checker: the export check and types taken from the api" (owner) · parts: "the library: the api's members against its components" (5 with 6-8) to F-286, copying 10, 11 · defects: R-26 (13) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: C-export "the checker: the export check and types taken from the api", owner F-282 (claims 1, 2, 3, 4, 9, 10, 11, 12, 13); L-apialign "the library: the api's members against its components", owner F-286 (claims 5, 6, 7, 8).
- A part goes to another entry: claim 5, subject "the library: the api's members against its components", owner F-286, to F-286 (in this chunk).
- Defect: claim 13, ledger row 26.
- Group of overlap O56, "The export check and abstract members": the rule, R-834, R-839, R-842, the abstract members counted; with F-63 (in this chunk), F-83 (not in this chunk, chunk arrays), F-281 (not in this chunk, chunk overloading), F-286 (in this chunk), F-287 (in this chunk), F-288 (in this chunk), F-294 (in this chunk), F-297 (in this chunk).
- Group of overlap O99, "Dimensions": `dim` declarations: the front end, the export check and the compiled checker's refusal (R-26); with F-416 (not in this chunk, chunk classes), F-182 (not in this chunk, chunk harness).
- Sent here by the map: claim 4 of F-281 (not in this chunk, chunk overloading), subject "the checker: the export check and types taken from the api", owner F-282.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role claim, fate stays
  - claim 5: role claim, fate move F-286
  - claim 6: role condition, serves 5, fate move F-286
  - claim 7: role condition, serves 5, fate move F-286
  - claim 8: role evidence, serves 5, fate move F-286
  - claim 9: role condition, serves 1, fate stays
  - claim 10: role evidence, serves 1, 2, 3, 4, 12, 13, 5, fate stays, copies F-286
  - claim 11: role evidence, serves 1, 5, fate stays, copies F-286
  - claim 12: role condition, serves 1, fate stays
  - claim 13: role condition, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-282, "The compiled export check matches an api's members by name and header and reads ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-282 · split: keeps "the checker: the export check and types taken from the api" (owner) · parts: "the library: the api's members against its components" (5-7) to F-286 · cut: copied gate value (8) · defects: R-839 (2).
- Now: F-282 · split: keeps "the checker: the export check and types taken from the api" (owner) · parts: "the library: the api's members against its components" (5 with 6-8) to F-286, copying 10, 11 · defects: R-26 (13) · refreshed.
- Claims:
  - c1 · property · claim · the checker: the export check and types taken from the api · The export check matches an api member with a component member of the same name and header. → stays
  - c2 · property (on 2026-11-24 defect) · condition of c1 · the checker: the export check and types taken from the api · It matches a field by its name, its modifiers other than `var` and its type, and an object's value parameters by their names in order, their modifiers and their types; a function's parameter names do not count. → stays
  - c3 · property · condition of c1 · the checker: the export check and types taken from the api · It matches a top-level variable by its type, its mutability (`var` or `:=`) and its other modifiers. → stays
  - c4 · property · claim · the checker: the export check and types taken from the api · It asks the component to declare each api member written `abstract`, at its header, with or without a body, and an abstract getter also by a field (F-297); it compares the component's abstract members against the api's. → stays
  - c5 · property · claim · the library: the api's members against its components · `FortressLibrary.fsi` states its component's members at the component's headers: the 66 written `abstract`, `String`'s nine among them, and the others restated. → moves to F-286
  - c6 · property · condition of c5 · the library: the api's members against its components · It leaves out subscripts the component never built; where the api's type is the contract the component takes it, as `RR64`'s `truncate` at `ZZ64`. → moves to F-286
  - c7 · property · condition of c5 · the library: the api's members against its components · `String`'s api writes `abstract` on members its trait leaves bodyless or does not declare, and its `excludes` is the component's (F-286). → moves to F-286
  - c8 · property · evidence of c5 · the library: the api's members against its components · So the export check finds no difference among the members it reads, and the distance holds no export error, with every api member counted. → moves to F-286
  - c9 · pointer · condition of c1 · the checker: the export check and types taken from the api · It reads every top-level operator under its declared name (F-287). → stays
  - c10 · tests · evidence of c1, c2, c3, c4, c12, c13, c5 · the checker: the export check and types taken from the api · Gated by twenty `compiler_tests` of the export check, the distance stage's per-site list, and `ExportAlignedMembersWalk.fss` for walk's values of the moved members. → stays; copied to F-286
  - c11 · pointer · evidence of c1, c5 · the checker: the export check and types taken from the api · Detail in five rung reports. → stays; copied to F-286
  - c12 · property · condition of c1 · the checker: the export check and types taken from the api · An api field that is not `hidden` is also met by a component getter of its name and type, and a `settable` or `var` one by that getter and a setter; a `hidden` field by a field only. → stays
  - c13 · property · condition of c1 · the checker: the export check and types taken from the api · Two `bool` static arguments match by value or by name, two `opr` ones by their operator; two `dim` or `unit` ones never match (R-26). → stays; description to R-26
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-282; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: how the export check matches members (c1 to c4), and the `FortressLibrary` component matches its api (c5 to c8); the second is F-286's subject.
- Note: c2 is a property at the base (R-839 is fixed). c8, cut on 2026-11-24 as a copied gate value, is at the base the evidence of the opening's second half and moves with it.
~~~

### F-286
- The map's line: F-286 · rewritten in place: "the library: the api's members against its components" (owner) · check: cites a thing that is gone · check: see its claims file · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-apialign "the library: the api's members against its components", owner F-286 (claims 1, 2, 3, 4, 5, 6, 7).
- Today's checks: cites a thing that is gone or moved; open: `List.fsi:55` is a comment line; `AnyList`'s exclusion is at `:57`..
- Group of overlap O56, "The export check and abstract members": the rule, R-834, R-839, R-842, the abstract members counted; with F-63 (in this chunk), F-83 (not in this chunk, chunk arrays), F-281 (not in this chunk, chunk overloading), F-282 (in this chunk), F-287 (in this chunk), F-288 (in this chunk), F-294 (in this chunk), F-297 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role evidence, serves 1, fate stays
  - claim 5: fate gone
  - claim 6: role evidence, serves 1, 2, fate stays
  - claim 7: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-286, "The api's `String` writes `abstract` on every member that its component's trait leaves ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-286 · rewritten in place: "the library: the api's members against its components" (owner) · cut: copied gate value (4) · defects: R-607 (5) · check: cites a thing that is gone.
- Now: F-286 · rewritten in place: "the library: the api's members against its components" (owner) · check: cites a thing that is gone · check: see its claims file · refreshed.
- Claims:
  - c1 · property · claim · the library: the api's members against its components · The api's `String` writes 14 members `abstract`, and the component's trait declares all 14 without a body. → stays
  - c2 · property · claim · the library: the api's members against its components · `FlatString`, `CatString`, `EmptyString` and `SubString` each define all 14 under walk. → stays
  - c3 · property · condition of c1 · the library: the api's members against its components · `String`'s `excludes` is `{ Number, Char, AnyMultiplicativeRing }` on both sides, and `AnyList` states its exclusion of `String` itself. → stays
  - c4 · property · evidence of c1 · the library: the api's members against its components · So `String` has no entry in the export error (F-282). → stays
  - c5 · defect · gone at the base · the library: the api's members against its components · `CatString`'s `rangeContains` answers what its halves answer, so it carries R-607's miss.
  - c6 · tests · evidence of c1, c2 · the library: the api's members against its components · Gated by `StringMembersPromisedWalk.fss` and the per-site list. → stays
  - c7 · pointer · evidence of c1 · the library: the api's members against its components · Detail in `rung-string-members` report. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-286; a claim new at the base names its overlaps in its sentence.
- Checks: cites a thing that is gone or moved; open: `List.fsi:55` is a comment line; `AnyList`'s exclusion is at `:57`.
- Shape: one subject. Title: the api's `String` writes `abstract` on its bodiless members, and every string object defines them (c1, c2); the body serves it.
- Note: c5 (R-607) is gone at the base. c4 is the claim's evidence by the export check (F-282), not a copied gate value.
~~~

### F-287
- The map's line: F-287 · split: keeps "the checker: the export check and types taken from the api" (owner F-282) · parts: "the library: the api's members against its components" (2 with 4) to F-286, copying 7, 8 · defects: R-834 (5); R-835, R-836 (6) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: C-export "the checker: the export check and types taken from the api", owner F-282 (claims 1, 3, 5, 6, 7, 8); L-apialign "the library: the api's members against its components", owner F-286 (claims 2, 4).
- A part goes to another entry: claim 2, subject "the library: the api's members against its components", owner F-286, to F-286 (in this chunk).
- Defect: claim 5, ledger row 834.
- Defect: claim 6, ledger rows 835, 836.
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (in this chunk), F-43 (in this chunk), F-53 (in this chunk), F-54 (in this chunk), F-61 (not in this chunk, chunk runtime), F-66 (in this chunk), F-111 (in this chunk), F-245 (not in this chunk, chunk overloading), F-281 (not in this chunk, chunk overloading), F-285 (not in this chunk, chunk inference), F-288 (in this chunk), F-289 (in this chunk), F-290 (in this chunk), F-295 (in this chunk), F-296 (not in this chunk, chunk overloading).
- Group of overlap O56, "The export check and abstract members": the rule, R-834, R-839, R-842, the abstract members counted; with F-63 (in this chunk), F-83 (not in this chunk, chunk arrays), F-281 (not in this chunk, chunk overloading), F-282 (in this chunk), F-286 (in this chunk), F-288 (in this chunk), F-294 (in this chunk), F-297 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate move F-286
  - claim 3: role mechanism, serves 1, fate stays
  - claim 4: role condition, serves 2, fate move F-286
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role condition, serves 1, fate stays
  - claim 7: role evidence, serves 1, 2, fate stays, copies F-286
  - claim 8: role evidence, serves 1, 2, fate stays, copies F-286
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-287, "The export check reads every top-level operator of an api under its declared name, and ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-287 · split: keeps "the checker: the export check and types taken from the api" (owner F-282) · parts: "the library: the api's members against its components" (2) to F-286 · out: history 4; detail 3 · defects: R-834 (5); R-835, R-836 (6).
- Now: F-287 · split: keeps "the checker: the export check and types taken from the api" (owner F-282) · parts: "the library: the api's members against its components" (2 with 4) to F-286, copying 7, 8 · defects: R-834 (5); R-835, R-836 (6) · refreshed.
- Claims:
  - c1 · property · claim · the checker: the export check and types taken from the api · The export check reads every top-level operator of an api under its declared name. → stays
  - c2 · property · claim · the library: the api's members against its components · The 157 top-level operator declarations of the apis match their components. → moves to F-286
  - c3 · detail · mechanism of c1 · the checker: the export check and types taken from the api · It admits a name by `isCheckedName` and only a key under which a function is filed by its own name, never the span key. → stays
  - c4 · history · condition of c2 · the library: the api's members against its components · The 9 that differed are stated once on both sides, by the library's rule: the component's `#` and `:` at the api's `CompactFullRange` types, the api's `BIG ||` and `BIG |||` generic, and `List`'s api at its component's comprehension type. → moves to F-286
  - c5 · defect · condition of c1 · the checker: the export check and types taken from the api · A narrower return type in the component is refused at the api's header, which the text accepts (R-834). → stays; description to R-834
  - c6 · defect · condition of c1 · the checker: the export check and types taken from the api · An api operator is not satisfied by a functional method of the component (R-835), nor by a declaration with renamed static parameters (R-836). → stays; description to R-835, R-836
  - c7 · tests · evidence of c1, c2 · the checker: the export check and types taken from the api · Gated by `XXXExportOperatorHeader`, `ExportOperatorMatch`, the per-site list. → stays; copied to F-286
  - c8 · pointer · evidence of c1, c2 · the checker: the export check and types taken from the api · Detail in `rung-export-operators` report. → stays; copied to F-286
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-287; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the export check reads every top-level operator under its declared name (c1), and the 157 operator declarations match their components (c2), F-286's subject.
~~~

### F-288
- The map's line: F-288 · split: keeps "the gate: how the count and distance stages run" (owner F-111) · parts: "the library: the api's members against its components" (4 with 5) to F-286, copying 7, 8 · cut: property 2 · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: H-stages "the gate: how the count and distance stages run", owner F-111 (claims 1, 3, 6, 7, 8); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 2); L-apialign "the library: the api's members against its components", owner F-286 (claims 4, 5).
- A part goes to another entry: claim 4, subject "the library: the api's members against its components", owner F-286, to F-286 (in this chunk).
- Claims to move out of the entry, by kind: property 2.
- Group of overlap O21, "Library selection and the one library compiled": FORTRESS_LIBRARY=one, the fourteen compiled to jars, the departures by row (1098, 1101, 1103, 1137); with F-9 (not in this chunk, chunk runtime), F-34 (not in this chunk, chunk runtime), F-293 (not in this chunk, chunk natives), F-296 (not in this chunk, chunk overloading), F-336 (not in this chunk, chunk natives), F-352 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-381 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers), F-390 (not in this chunk, chunk runtime), F-396 (not in this chunk, chunk runtime), F-404 (not in this chunk, chunk harness), F-410 (not in this chunk, chunk runtime).
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (in this chunk), F-43 (in this chunk), F-53 (in this chunk), F-54 (in this chunk), F-61 (not in this chunk, chunk runtime), F-66 (in this chunk), F-111 (in this chunk), F-245 (not in this chunk, chunk overloading), F-281 (not in this chunk, chunk overloading), F-285 (not in this chunk, chunk inference), F-287 (in this chunk), F-289 (in this chunk), F-290 (in this chunk), F-295 (in this chunk), F-296 (not in this chunk, chunk overloading).
- Group of overlap O56, "The export check and abstract members": the rule, R-834, R-839, R-842, the abstract members counted; with F-63 (in this chunk), F-83 (not in this chunk, chunk arrays), F-281 (not in this chunk, chunk overloading), F-282 (in this chunk), F-286 (in this chunk), F-287 (in this chunk), F-294 (in this chunk), F-297 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role evidence, serves 1, fate cut
  - claim 3: role evidence, serves 1, fate stays
  - claim 4: role claim, fate move F-286
  - claim 5: role condition, serves 4, fate move F-286
  - claim 6: role requirement, serves 1, fate stays
  - claim 7: role evidence, serves 1, 4, fate stays, copies F-286
  - claim 8: role evidence, serves 1, 4, fate stays, copies F-286
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-288, "The fourteen components the distance checks are closed under import, and the compiled ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-288 · split: keeps "the gate: how the count and distance stages run" (owner F-111) · parts: "the library: AnyList and List" (4, 6) to a new entry · out: detail 3 · cut: copied gate value (1, 2) · defects: R-839 (5).
- Now: F-288 · split: keeps "the gate: how the count and distance stages run" (owner F-111) · parts: "the library: the api's members against its components" (4 with 5) to F-286, copying 7, 8 · cut: property 2 · refreshed.
- Claims:
  - c1 · property · claim · the gate: how the count and distance stages run · The fourteen components the distance checks are closed under import. → stays
  - c2 · property · evidence of c1 · the gate: the values of the checker count and the distance · The checker checks them to their end and finds no error: '#total 0', '#crash none'. → cut
  - c3 · detail · evidence of c1 · the gate: how the count and distance stages run · `List` imports `CovariantCollection` and `OneShotFlag`, which import nothing. → stays
  - c4 · property · claim · the library: the api's members against its components · `CovariantCollection`'s api states its component's members, and its `upward` takes its target type from its first argument. → moves to F-286
  - c5 · pointer (on 2026-11-24 defect) · condition of c4 · the library: the api's members against its components · The export check matches an object's value parameters as F-282 gives. → moves to F-286
  - c6 · property · requirement of c1 · the gate: how the count and distance stages run · Every `ArrayList` holds `OneShot` fields and every list comprehension goes through `covariantCompr`, so after the switch-over `List` compiles only with both. → stays
  - c7 · tests · evidence of c1, c4 · the gate: how the count and distance stages run · Tests: the distance stage, `ExportVarObjectParameter`, `CovariantCollectionArmsWalk.fss`. → stays; copied to F-286
  - c8 · pointer · evidence of c1, c4 · the gate: how the count and distance stages run · Detail in `rung-list-imports` report and batch 28's review. → stays; copied to F-286
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-288; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the fourteen components are closed under import (c1), and the checker finds no error in them (c2, F-53's value).
- Note: c3 is the evidence of c1, not detail. c6 says why the two imports matter after the switch-over, so it stays with c1. c4, `CovariantCollection`'s api against its component, is F-286's subject: with it there and c6 staying, F-288 gives nothing to "the library: AnyList and List". c2 repeats F-53's value: the opening keeps a pointer to F-53.
~~~

### F-289
- The map's line: F-289 · merged into F-111: the setting of the stages that F-111 describes · cut: history 3 · refreshed.
- Shape: one subject. Disposition: merged. Merged into F-111 (in this chunk): the setting of the stages that F-111 describes.
- Subjects of its claims: H-stages "the gate: how the count and distance stages run", owner F-111 (claims 1, 2, 4, 5); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 3).
- Claims to move out of the entry, by kind: history 3.
- Group of overlap O15, "The default bound Any": the compile command's bound Any (Shell.java:378) and its runs; with F-291 (not in this chunk, chunk overloading), F-292 (not in this chunk, chunk overloading), F-296 (not in this chunk, chunk overloading).
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (in this chunk), F-43 (in this chunk), F-53 (in this chunk), F-54 (in this chunk), F-61 (not in this chunk, chunk runtime), F-66 (in this chunk), F-111 (in this chunk), F-245 (not in this chunk, chunk overloading), F-281 (not in this chunk, chunk overloading), F-285 (not in this chunk, chunk inference), F-287 (in this chunk), F-288 (in this chunk), F-290 (in this chunk), F-295 (in this chunk), F-296 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-111
  - claim 2: role mechanism, fate move F-111
  - claim 3: role history, fate cut
  - claim 4: role evidence, fate move F-111
  - claim 5: fate move F-111
- Its claims, from claims-checker-4.md, word for word:

~~~
## F-289 "The distance stage runs under the compile command's own setting, the bound `Any`, and gives 0"

1. The distance stage runs under the compile command's setting, the bound `Any`, and gives 0. — *the tools: distance stage*; kind: **property**; overlap: F-296 ("The distance stage's default setting, `compile`, reads that line at each run and gives 0 (F-289)"); checks: sound (scout).
2. `run.sh`'s default setting `compile` takes the extends-`Object` switch from `useCompilerLibraries()`'s first line at each run, which turns it off. — *the tools: distance stage*; kind: **detail**; checks: `DistanceMulti.java:79-92`, `Shell.java:378` agree (scout).
3. With the switch on, the twelve gave 685 errors, 580 on the bound `Object`, on batch 22's code. — *the harness and the gate: distance and count*; kind: **history**.
4. Test: the stage's own run, quoting its header and '#total 0'. — kind: **tests**.
5. Detail in `rung-bound-any` report section 6. — kind: **pointer**.

- Shape: one subject (the tools: distance stage).
- Title: claim 1; the body serves it. F-296 says the same.
~~~

### F-290
- The map's line: F-290 · rewritten in place: "the checker: errors outside the distance" (owner) · defects: R-830 (3) · refreshed.
- Shape: mostly history or plan. Disposition: rewritten.
- Subjects of its claims: C-rest "the checker: errors outside the distance", owner F-290 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 3, ledger row 830.
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (in this chunk), F-43 (in this chunk), F-53 (in this chunk), F-54 (in this chunk), F-61 (not in this chunk, chunk runtime), F-66 (in this chunk), F-111 (in this chunk), F-245 (not in this chunk, chunk overloading), F-281 (not in this chunk, chunk overloading), F-285 (not in this chunk, chunk inference), F-287 (in this chunk), F-288 (in this chunk), F-289 (in this chunk), F-295 (in this chunk), F-296 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, fate stays
  - claim 3: fate stays
  - claim 4: role requirement, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role condition, fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-checker-4.md, word for word:

~~~
## F-290 "On climb batch 22's code, outside the twelve, the compiled checker finds 624 component errors"

1. On batch 22's code, outside the twelve, the checker found 624 component errors in 30 of 40 components, at least 92 api errors in 10 apis, and 25 crashes. — *the checker: the rest of the library*; kind: **detail** (one measurement); checks: not re-measured (scout).
2. The driver, the exclusions, and an api counted up to its first failing stage. — *the checker: the rest of the library*; kind: **detail**.
3. `Avl.fss`, a program kept in the library, stops at name binding on both paths (R-830). — *the library: Avl*; kind: **defect** (R-830); overlap: none found (searched `Avl`, "R-830"); checks: R-830 NEGATIVE-VERIFIED (scout).
4. MicroGPT's imports on that code: `System` 2, `File` 4, `FileSupport` 24, `FortressAst` 1. — *the checker: the rest of the library*; kind: **detail**.
5. On `832f7d0d91`, `System` reads no error (F-321), `File` 1 export error, `FileSupport` 24; none is among the fourteen. — *the checker: the rest of the library*; kind: **detail**; overlap: F-321 (`System` reads no error).
6. `CovariantCollection` (12 errors, 2 crashes) and `OneShotFlag` (1) are among the fourteen since batch 22c, at 0 there (F-288). — *the harness and the gate: distance and count*; kind: **history**.
7. No test checks it. — kind: **detail**.
8. Detail in four reports. — kind: **pointer**.

- Shape: mostly history or plan (one measurement and its update), one subject (the checker: the rest of the library).
- Title: claim 1, a measurement of one batch's code; the body serves it. F-352 holds "624" too (search); P-12 and P-33 cite it (scout).
~~~

### F-294
- The map's line: F-294 · stays as it is: "the specification: the export rule" (owner) · defects: R-844 (4); R-834 (7) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: S-export "the specification: the export rule", owner F-294 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 4, ledger row 844.
- Defect: claim 7, ledger row 834.
- Group of overlap O56, "The export check and abstract members": the rule, R-834, R-839, R-842, the abstract members counted; with F-63 (in this chunk), F-83 (not in this chunk, chunk arrays), F-281 (not in this chunk, chunk overloading), F-282 (in this chunk), F-286 (in this chunk), F-287 (in this chunk), F-288 (in this chunk), F-297 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: fate gone
  - claim 6: fate gone
  - claim 7: role condition, serves 1, fate stays
  - claim 8: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-294, "The specification's export rule asks a component to declare each field and method of an ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-294 · rewritten in place: "the specification: the export rule" (owner) · out: history 2; detail 8 · defects: R-844 (4); R-839 (5); R-842 (6); R-834 (7).
- Now: F-294 · stays as it is: "the specification: the export rule" (owner) · defects: R-844 (4); R-834 (7) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the specification: the export rule · The specification's export rule asks a component to declare each field and method of an api's trait or object, the abstract ones at their header with or without a body. → stays
  - c2 · history · condition of c1 · the specification: the export rule · The Working Draft asked no declaration of an abstract method; the revision follows P-158. → stays
  - c3 · property · condition of c1 · the specification: the export rule · `apis.tex:252-256` asks no body of an abstract member, and stays. → stays
  - c4 · defect · condition of c1 · the specification: the export rule · The compiled check takes an object's value parameter written `var` in the component (R-844). → stays; description to R-844
  - c5 · defect · gone at the base · the specification: the export rule · It compares no name of an object's value parameter (R-839).
  - c6 · defect · gone at the base · the specification: the export rule · It takes only a field, not a getter, for an api trait's field (R-842).
  - c7 · defect · condition of c1 · the specification: the export rule · For a non-abstract method it asks the same header, return type included, where the rule takes a narrower one (R-834). → stays; description to R-834
  - c8 · detail · evidence of c1 · the specification: the export rule · Read in the source. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-294; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the specification's export rule (c1); the body gives its copies and the compiled check's two departures.
- Note: c2 tells which copy of the specification holds the rule (the Working Draft asked no declaration of an abstract method), so it is a condition, not history. c4 and c7 are the departures that the Appendix I entry names, as bare verdicts. c5 and c6 are gone (R-839 and R-842 fixed).
~~~

### F-297
- The map's line: F-297 · split: keeps "the checker: the export check and types taken from the api" (owner F-282) · parts: "the library: the api's members against its components" (2) to F-286, copying 8 · cut: detail 6 · defects: R-841 (7) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: C-export "the checker: the export check and types taken from the api", owner F-282 (claims 1, 3, 4, 5, 7, 8, 9); L-apialign "the library: the api's members against its components", owner F-286 (claims 2, 6).
- A part goes to another entry: claim 2, subject "the library: the api's members against its components", owner F-286, to F-286 (in this chunk).
- Claims to move out of the entry, by kind: detail 6.
- Defect: claim 7, ledger row 841.
- Group of overlap O51, "Omitted types": a type left out taken from the api (R-405, R-1032); with F-232 (in this chunk), F-254 (in this chunk), F-266 (in this chunk), F-370 (in this chunk), F-371 (not in this chunk, chunk harness).
- Group of overlap O56, "The export check and abstract members": the rule, R-834, R-839, R-842, the abstract members counted; with F-63 (in this chunk), F-83 (not in this chunk, chunk arrays), F-281 (not in this chunk, chunk overloading), F-282 (in this chunk), F-286 (in this chunk), F-287 (in this chunk), F-288 (in this chunk), F-294 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate move F-286
  - claim 3: role mechanism, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role condition, serves 4, fate stays
  - claim 6: role history, fate cut
  - claim 7: role condition, serves 1, fate stays
  - claim 8: role evidence, serves 1, 2, 4, fate stays, copies F-286
  - claim 9: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-297, "The compiled export check asks the component to declare each member its api writes ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-297 · split: keeps "the checker: the export check and types taken from the api" (owner F-282) · parts: "the library: the api's members against its components" (2) to F-286 · out: detail 3, 6 · defects: R-842 (5); R-841 (7).
- Now: F-297 · split: keeps "the checker: the export check and types taken from the api" (owner F-282) · parts: "the library: the api's members against its components" (2) to F-286, copying 8 · cut: detail 6 · defects: R-841 (7) · refreshed.
- Claims:
  - c1 · property · claim · the checker: the export check and types taken from the api · The export check asks the component to declare each api member written `abstract`, at the api's header, with or without a body. → stays
  - c2 · property · claim · the library: the api's members against its components · The `FortressLibrary` component declares them all. → moves to F-286
  - c3 · detail · mechanism of c1 · the checker: the export check and types taken from the api · `equalListMembers` counts every api member and matches an abstract one through `equalAbstractMember`, the team's 2009 comparison, with two refusal messages. → stays
  - c4 · property · condition of c1 · the checker: the export check and types taken from the api · An abstract getter is also met by a non-`hidden`, non-`private` component field of its name and type, since a field declaration declares its getter. → stays
  - c5 · pointer (on 2026-11-24 defect) · condition of c4 · the checker: the export check and types taken from the api · F-282 gives how a component's getter meets an api's field. → stays
  - c6 · detail · history · the library: the api's members against its components · The 12 members the traits lacked (named) are declared bodyless; the prelude declares its 85. → cut
  - c7 · defect · condition of c1 · the checker: the export check and types taken from the api · Walk compares no component with its apis (R-841). → stays; description to R-841
  - c8 · tests · evidence of c1, c2, c4 · the checker: the export check and types taken from the api · Gated by five `compiler_tests` and the per-site list. → stays; copied to F-286
  - c9 · pointer · evidence of c1 · the checker: the export check and types taken from the api · Detail in `rung-abstract-declared` report and `JUDGE.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-297; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the export check asks each abstract api member at its header (c1), and the component declares them all (c2), F-286's subject.
- Note: c5 is a pointer at the base (R-842 fixed).
~~~

### F-334
- The map's line: F-334 · rewritten in place: "the checker: choice among a call's declarations" (owner F-408) · cut: property 6 · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: C-choice "the checker: choice among a call's declarations", owner F-408 (claims 1, 2, 3, 4, 5, 7, 8); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 6).
- Claims to move out of the entry, by kind: property 6.
- Group of overlap O63, "Candidate order and hashes": the linear extension, identity hashes, order of emitted code; with F-76 (not in this chunk, chunk overloading), F-108 (in this chunk), F-232 (in this chunk), F-354 (in this chunk), F-377 (not in this chunk, chunk comprises), F-396 (not in this chunk, chunk runtime), F-408 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate cut
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-334, "The compiled checker orders a call's candidates, a coercion's candidates and a trait's ancestors by a linear extension ..."

- Claims:
  1. [property] {the checker: candidate order} The checker orders candidates and ancestors by a linear extension of their partial order, read once a pair, so no call stops it at 32 candidates or more.
  2. [detail] {the checker: candidate order} `PartialOrder.scala` gives `minimal` and `linear`, used at `Functionals.scala:972`, `:1101-1121`, `CoercionOracle.scala:363-382`, `Formula.scala:610`.
  3. [property] {the checker: candidate order} A call's candidates come in the order of their declarations' places.
  4. [pointer] F-408 gives how a tie among the most specific is decided.
  5. [history] {the checker: candidate order} On the one library the results are those of the sort it replaced.
  6. [property] {the checker: distance stage} The distance stage checks `value object Char` to its end (`#crash none`).
  7. [tests] {the checker: candidate order} `PartialOrderCandidatesCompiled`, `TieAmongMostSpecificCompiled`, `PartialOrderJUTest`, the distance stage.
  8. [pointer] Detail in `rung-checker-partial-order/REPORT.md`.
- Overlaps:
  - 1: none found [linear, 32 candidates, PartialOrder]; F-92, F-168 name `StandardPartialOrder`, another subject.
  - 3: F-408 ("The candidates are in the order of their declarations' places, file then line then column" [by place]).
  - 6: F-53, F-54 ("checks `value object Char` to its end (F-334)" [value object]); F-281, F-288, F-295, F-296, F-121 cite `#crash` [#crash].
- Checks: all found (scout 4). No stale finding.
- Shape: several subjects: the checker: candidate order; the checker: distance stage.
- Title: states the linear-extension order; the body serves it, with the distance's `Char` (6) owned by F-53 and F-54.
~~~

### F-370
- The map's line: F-370 · rewritten in place: "the checker: the export check and types taken from the api" (owner F-282) · defects: R-841 (4); R-405 (6); R-1032 (7) · check: a ledger row's status disagrees · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-export "the checker: the export check and types taken from the api", owner F-282 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Defect: claim 4, ledger row 841.
- Defect: claim 6, ledger row 405.
- Defect: claim 7, ledger row 1032.
- Today's checks: a ledger row's status disagrees.
- Group of overlap O51, "Omitted types": a type left out taken from the api (R-405, R-1032); with F-232 (in this chunk), F-254 (in this chunk), F-266 (in this chunk), F-297 (in this chunk), F-371 (not in this chunk, chunk harness).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: role evidence, fate stays
  - claim 9: role evidence, fate stays
  - claim 10: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-370, "The compiled checker takes each type that a component's declaration leaves out from the exported api's declaration of it."

- Claims:
  1. [property] {the checker: types from the api} The checker takes a parameter, return, value-parameter, field or top-level variable type that a component leaves out from the exported api's declaration.
  2. [property] {the checker: types from the api} A method is covered only where the api's declaration of its own trait or object lists it.
  3. [property] {the checker: types from the api} So a component may leave all its types to its api on both paths, and the checker checks the bodies with the api's types.
  4. [defect] {walk: export check} Walk compares no component with its api (R-841).
  5. [pointer] F-254 gives the api declaration that an overloaded name's return type comes from.
  6. [defect] {the checker: types from the api} Where no api gives the type, a parameter is refused (F-266; R-405).
  7. [defect] {the checker: types from the api} An object's untyped value parameter stops the checker with a Java exception (R-1032).
  8. [detail] {the checker: types from the api} Observed by a component that writes no type; read in `ApiTypeExtractor.scala:52-188`.
  9. [tests] {the checker: types from the api} `OmittedReturnTypeFromApi` gates the return type only; no test gates the whole.
  10. [pointer] Detail in `reviews/omitted-types-intent-2026-11-16.md`.
- Overlaps:
  - 1-3: F-254 ("the one declaration of the exported api whose parameter types are the function's own" [ApiTypeExtractor]); F-371 ("beyond copying them from the exported api" [from the exported api]); F-232 [ApiTypeExtractor].
  - 4: F-297 ("Walk compares no component with its apis (R-841)") [R-841].
  - 6: F-266, F-371 [R-405].
  - 7: F-266 ("an object's own untyped value parameter stops the checker with a Java exception (R-1032)") [R-1032].
- Checks: R-841, R-405 NEGATIVE-VERIFIED agree; R-1032 is CONTESTED while the entry states its exception as plain fact: a ledger row's status disagrees (scout 4; stale, F-370).
- Shape: one subject (the checker: types from the api), with a walk defect (4).
- Title: states the rule; the body serves it.
~~~

### F-408
- The map's line: F-408 · rewritten in place: "the checker: choice among a call's declarations" (owner) · defects: R-1136, R-1143, R-1145 (3); R-1136 (7).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: C-choice "the checker: choice among a call's declarations", owner F-408 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12).
- Defect: claim 3, ledger rows 1136, 1143, 1145.
- Defect: claim 7, ledger row 1136.
- Group of overlap O38, "Intersection types and coverage": the Meet Rule by coverage, the intersection, R-546, R-547; with F-76 (not in this chunk, chunk overloading), F-175 (not in this chunk, chunk comprises), F-227 (not in this chunk, chunk comprises), F-384 (not in this chunk, chunk sizes), F-386 (not in this chunk, chunk comprises).
- Group of overlap O48, "Self types": C[\X\] & X, casts of self, getters (R-713, R-786); with F-225 (not in this chunk, chunk comprises), F-227 (not in this chunk, chunk comprises), F-258 (not in this chunk, chunk overloading), F-277 (not in this chunk, chunk overloading), F-318 (not in this chunk, chunk overloading), F-377 (not in this chunk, chunk comprises), F-385 (not in this chunk, chunk sizes), F-394 (not in this chunk, chunk classes), F-406 (not in this chunk, chunk classes).
- Group of overlap O63, "Candidate order and hashes": the linear extension, identity hashes, order of emitted code; with F-76 (not in this chunk, chunk overloading), F-108 (in this chunk), F-232 (in this chunk), F-334 (in this chunk), F-354 (in this chunk), F-377 (not in this chunk, chunk comprises), F-396 (not in this chunk, chunk runtime).
- Sent here by the map: claim 3 of F-73 (not in this chunk, chunk inference), subject "the checker: choice among a call's declarations", owner F-408.
- Sent here by the map: claim 14 of F-396 (not in this chunk, chunk runtime), subject "the checker: choice among a call's declarations", owner F-408.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: fate stays
  - claim 9: fate stays
  - claim 10: fate stays
  - claim 11: role evidence, fate stays
  - claim 12: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-408, "The compiled checker chooses among a call's declarations by their signatures as declared, takes them in the order of their places ..."

- Claims:
  1. [property] {the checker: choice among declarations} The checker chooses among a call's declarations by their declared signatures, with `self` in them (P-45, P-60, F-225).
  2. [property] {the checker: candidate order} The candidates are in the order of their declarations' places, file then line then column.
  3. [defect] {the checker: candidate order} Where the order decides a call, the tree departs from P-181 (R-1136, R-1143, R-1145).
  4. [property] {the checker: choice among declarations} Of a tie's candidates, a declaration met twice counts once, and one more specific than every other on its declared arrow decides.
  5. [property] {the checker: choice among declarations} P-60's tie is typed by its intersection where the tied declarations, and every more specific one the call may run, have no static parameters.
  6. [property] {the checker: choice among declarations} Any other tie is 'Ambiguous call', save one the overloading check reports instead, among the unit's own declarations or duplicates.
  7. [defect] {the checker: choice among declarations} A tie that no rule decides among the unit's own declarations, in a set the overloading check accepts, keeps the first by place with no error (R-1136).
  8. [pointer] The code generator casts `self` where the chosen declaration takes a listed type (F-377).
  9. [property] {the checker: choice among declarations} So a call's choice and type no longer follow the JVM's identity hashes.
  10. [property] {the checker: choice among declarations} The one library's calls on `self` in `QQ` take `Ratio`'s declarations.
  11. [tests] {the checker: choice among declarations} Five `compiler_tests`.
  12. [pointer] Detail in `rung-checker-most-specific/REPORT.md`.
- Overlaps:
  - 1, 5: F-76 ("returns the intersection of the return types of its most specific declarations, when they tie", P-60), F-27, F-386, F-175 [P-60].
  - 2: F-334 ("a call's candidates come in the order of their declarations' places") [by place].
  - 3, 7: F-403 (P-181's overload set) [P-181]; none for R-1136, R-1143, R-1145 [R-1136].
  - 9: F-232 ("The syntax tree's hashes do not depend on the JVM's identity hashes, except ..."), F-354 (the code generator's order follows identity hashes, R-996) [identity hash].
  - 10: F-396 claim 14, F-377 [Ratio].
- Checks: all found; R-1136, R-1143, R-1145 NEGATIVE-VERIFIED, agree (scout 4). The curator's words of 2026-11-24, "File order cannot decide! There must be a language rule that decides definitively or its static error!", are in the history (scout 6; review-queue item 419). No stale finding.
- Shape: several subjects: the checker: choice among declarations; the checker: candidate order.
- Title: states the choice by declared signatures, the order by place and the kept tie; the body serves it.
~~~

### F-108
- The map's line: F-108 · rewritten in place: "both paths: deterministic order" (owner F-232) · defects: R-430 (1) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: B-order "both paths: deterministic order", owner F-232 (claims 1, 2, 3, 4).
- Defect: claim 1, ledger row 430.
- Group of overlap O63, "Candidate order and hashes": the linear extension, identity hashes, order of emitted code; with F-76 (not in this chunk, chunk overloading), F-232 (in this chunk), F-334 (in this chunk), F-354 (in this chunk), F-377 (not in this chunk, chunk comprises), F-396 (not in this chunk, chunk runtime), F-408 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role requirement, fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-108, "The interpreter's overload-ambiguity message names its two declarations in an order that is not a property of the program."

1. Claims
   - C1. Walk's overload-ambiguity message names its two declarations in an order that varies from run to run as `bin/fortress` and the suites run walk. Subject: walk: ambiguity message order. Kind: defect (R-430).
   - C2. With three JVM flags set together the order is fixed for a given library, and a library edit can flip it. Subject: walk: ambiguity message order. Kind: property.
   - C3. Which of the three fixes the order is not known. Subject: walk: ambiguity message order. Kind: property.
   - C4. The harness reads only that the `XXX` test fails, and no gate stage compares the message (P-103). Subject: the harness and the gate: XXX tests. Kind: property.
2. Overlaps: C1: F-232 [R-430, walk's `_WrappedFValue` identity hash]. Searched "ambiguity": only F-108. Skill `interpreter.md:109` (pilot).
3. Checks: sound; consistency fails with the skill, whose `interpreter.md:109` names one core as the cause (pilot; stale's skill list: the skill is wrong).
4. Shape: one subject (ambiguity message order). Title matches.
~~~

### F-111
- The map's line: F-111 · rewritten in place: "the gate: how the count and distance stages run" (owner) · check: false today, cites a thing that is gone · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: H-stages "the gate: how the count and distance stages run", owner F-111 (claims 1, 2, 3, 4, 5, 6).
- Today's checks: cites a thing that is gone or moved; false today.
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (in this chunk), F-43 (in this chunk), F-53 (in this chunk), F-54 (in this chunk), F-61 (not in this chunk, chunk runtime), F-66 (in this chunk), F-245 (not in this chunk, chunk overloading), F-281 (not in this chunk, chunk overloading), F-285 (not in this chunk, chunk inference), F-287 (in this chunk), F-288 (in this chunk), F-289 (in this chunk), F-290 (in this chunk), F-295 (in this chunk), F-296 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role claim, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-111, "The checker-count and distance stages read only the compiler's phases ..."

1. Claims
   - C1. The checker-count and distance stages read only the compiler's phases, so edits under the specification, documentation, tests, walk's evaluator and natives, or `explorations/` outside their folders cannot move their counts. Subject: the tools: checker-count and distance stages. Kind: property.
   - C2. Both stages run the compiled checker on the interpreter's library, not on the tests. Subject: the tools: checker-count and distance stages. Kind: property.
   - C3. The count stage runs `PhaseOrder.compilerPhaseOrder`; the distance stage its first six phases. Subject: the tools: checker-count and distance stages. Kind: detail.
   - C4. None of these phases is walk's own, and compiler code that names walk's classes does not change the checker's report. Subject: the tools: checker-count and distance stages. Kind: property.
   - C5. The library names walk's natives in strings, a glue class or a helper read through the compiled rewrite (F-298, F-299). Subject: the tools: checker-count and distance stages. Kind: property.
   - C6. Evidence read in the code, not measured; file lines. Kind: detail.
2. Overlaps: C1-C2: F-53 [the distance and the checker count], F-66 [checker-count table], F-34, F-289 [distance stage]; coordinator `batch.md:63` (`STAGE_BLIND`) builds on it (pilot). C5: F-298, F-299. Searched "WorldFlip": only F-111.
3. Checks: C3 false today: since 2026-10-24 the count stage stops after the type check, as the distance stage does; `WorldFlip.java:25`, `:42` cite moved lines (stale; pilot). C1's conclusion holds (pilot); the "cannot move" claim not measured (pilot, "could not check").
4. Shape: one subject (the stages). Title matches; C3 and C6 are a code tour.
~~~

### F-295
- The map's line: F-295 · rewritten in place: "the gate: how the count and distance stages run" (owner F-111) · defects: no row named (4) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: H-stages "the gate: how the count and distance stages run", owner F-111 (claims 1, 2, 3, 4, 5).
- Defect: claim 4, ledger row .
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (in this chunk), F-43 (in this chunk), F-53 (in this chunk), F-54 (in this chunk), F-61 (not in this chunk, chunk runtime), F-66 (in this chunk), F-111 (in this chunk), F-245 (not in this chunk, chunk overloading), F-281 (not in this chunk, chunk overloading), F-285 (not in this chunk, chunk inference), F-287 (in this chunk), F-288 (in this chunk), F-289 (in this chunk), F-290 (in this chunk), F-296 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-295, "The distance stage counts each api's own errors and crashes ..."

1. Claims
   - C1. The distance stage counts each api's own errors and crashes, so an error in an api that only a later target checks cannot hide. Subject: the tools: checker-count and distance stages. Kind: property.
   - C2. `table.py` turns `#total` into `none:` for an api with `errors=` above 0 and no `@@SC` line of its own. Subject: the tools: checker-count and distance stages. Kind: detail.
   - C3. It turns an `@@TC API-CRASH` line into a `#crash` row of kind `api`. Subject: the tools: checker-count and distance stages. Kind: property.
   - C4. It does not read the `@@TC COMPONENT-CRASH` lines of `shadow-patch.py`. Subject: the tools: checker-count and distance stages. Kind: defect (no row).
   - C5. Test: `test_classify.py`, `Readings`. Kind: tests.
2. Overlaps: C1, C3: F-53 [distance counts], F-54 [`table.py`, '#crash none']. Searched "@@TC": only F-295. C4: none found (searched "COMPONENT-CRASH").
3. Checks: sound (pilot: read and tested; `table.py` holds no `COMPONENT-CRASH`). Comprehension fails: `@@TC`, `@@SC` defined nowhere (pilot).
4. Shape: one subject. Title matches; C2 is detail.
~~~

### F-354
- The map's line: F-354 · rewritten in place: "both paths: deterministic order" (owner F-232) · defects: R-996 (2) · check: beyond its support · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: B-order "both paths: deterministic order", owner F-232 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 2, ledger row 996.
- Today's checks: beyond its support.
- Group of overlap O63, "Candidate order and hashes": the linear extension, identity hashes, order of emitted code; with F-76 (not in this chunk, chunk overloading), F-108 (in this chunk), F-232 (in this chunk), F-334 (in this chunk), F-377 (not in this chunk, chunk comprises), F-396 (not in this chunk, chunk runtime), F-408 (in this chunk).
- Group of overlap O84, "Methods in a compiled class": inherited methods, dispatch methods, bridges; with F-88 (not in this chunk, chunk classes), F-325 (not in this chunk, chunk classes), F-372 (not in this chunk, chunk classes), F-399 (not in this chunk, chunk classes), F-400 (not in this chunk, chunk classes), F-409 (not in this chunk, chunk classes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
- Its claims, from claims-harness.md, word for word:

~~~
### F-354, "Two compiles of one source by different builds of the compiler need not give the same bytes ..."

1. Claims
   - C1. Two compiles of one source by different builds of the compiler need not give the same bytes, so a jar comparison cannot show a change left the code as it was. Subject: the code generator: order of emitted code. Kind: property.
   - C2. The code generator orders a class's methods and a dispatcher's tests by the JVM's identity hashes (R-996). Subject: the code generator: order of emitted code. Kind: defect (R-996).
   - C3. Two cold compiles of the prelude by one build give equal classes, 590 of 590, as the default identity hash repeats. Subject: the code generator: order of emitted code. Kind: property.
   - C4. Under another hash mode 18 of `CompilerBuiltin`'s 312 classes differ. Kind: detail.
   - C5. So the tests, not the bytes, show that a compiler change left the prelude undisturbed, and an order-dependent result can come and go between builds. Subject: the code generator: order of emitted code. Kind: property.
   - C6. Measured once on `832f7d0d91`'s code. Kind: detail.
2. Overlaps: C2: F-232 [identity hashes of the syntax tree and `DeclaredFunction`s], F-408 [the checker takes declarations in the order of their places]. Searched "R-996": only F-354.
3. Checks: C3 beyond its support: the source shows it for the base build's code, and shows this tree's `CompilerBuiltin` compiled twice with 16 of 312 differing (stale; pilot).
4. Shape: one subject. Title matches; C3 is stated wider than its evidence.
~~~

