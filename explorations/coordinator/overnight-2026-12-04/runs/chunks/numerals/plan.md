<!-- The plan of the re-sort's chunk "numerals" (27 entries of FACTS) for the night of 2026-12-04, from the sorting map of 2026-12-02: its receivers and givers outside the chunk by hand, under the night's rule that a part crossing chunks is written only by the chunk that holds its receiver, then the map's lines for each entry by map-lines.py; the clarity workflow's re-sort mode reads it (tools/record-clarity/resort.md). -->

# The plan of the chunk "numerals"

The chunk is the sorting map's "Numerals: their defaults, folds, constants and places" (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), 27 entries, fifth in the map's order of application. Tonight the chunks run side by side, so no other chunk's run has written a part into this chunk or into its receivers, and none will: each part that crosses chunks is written once, by the chunk that holds the receiver (`explorations/coordinator/overnight-2026-12-04/briefs/P01-chunk-plans.md`, "The problem"). This rule replaces `resort.md`'s "Entries outside the chunk" for a receiver: the writer writes no entry outside the chunk.

Since the map's base, `274357bd3`, these 27 entries, their two receivers and their two givers changed only in their row citations, written `R-N` now (a word diff of each entry's line). F-123's R-363 is now two rows, R-363 (`asDebugString`) and R-1206 (`asExprString`), by the ledger's split of R-363 (`f8f0d57b5`). The map's claims hold as it gives them.

## Receivers: entries outside the chunk that take a claim from it

Do not write these entries, and keep the claims named below in the giver, in its new line, as they stand; the applier cuts them from the giver once the receiver's chunk has landed, with the repoints of that cut. In `proposals.md`, give each such claim's place as "stays in F-N until the chunk X lands, then F-M". Both parts are "against the order" in the map's section 6.

- F-67, the owner of "the checker: sizes" (chunk sizes), takes F-342's claim 6: "A `nat` or `int` parameter read as a value is a `ZZ32`". It copies F-342's claim 10, the source (`scala_src/typechecker/staticenv/KindEnv.scala`, `getType`; `CoercionOracle.buildCoercion`), and claim 11, the tests, of which `NatValueZZ32Compiled` gates claim 6. F-342 keeps claims 10 and 11 in any case; tonight it keeps claim 6 as well.
- F-280, the owner of "the library: equality and equivalence" (chunk integers), takes F-366's claim 7: "`Equality[\T\]` declares `opr =/=(self, other:T)` as the negation of the type's `=` (`Library/FortressLibrary.fss:102`), which a type that extends `Equality` reaches before the `=/=` over `Any` (`:98`)." F-280 already states it ("A type that extends `Equality` reaches `Equality`'s own `=/=` before the one over `Any`: the negation of its `=` (`:102`; F-366)"), so the cut later loses nothing; F-366 keeps claim 7 tonight, since its claim 4 (`u =/= 0` is `false`) rests on it.

The claim numbers are the map's (`map.json`, `cross_chunk_parts`); the claims blocks below give each claim's words, and the entry's own text is the source.

## Givers: entries outside the chunk that send a claim to it

Add each claim to the taking entry from the giver's text below (the giver's line at the base, unchanged since but for row citations); the giver keeps it until its own chunk lands, and its applier cuts it then.

- F-73, the owner of "the checker: static-argument inference" (chunk inference), sends its claim 5, subject "the checker: numeral defaults and types", to F-342: "When the tied declarations differ only at positions where the call passes a numeral, the checker reads the numeral as `ZZ32`, or as `ZZ64` or `ZZ` when its value does not fit; that reading builds P-173's rule for a tied integer numeral." F-73's tests of it are `compiler_tests/NatLitArgChecker`, `CoercionGenericFnCompiledRungC` and `InferCoercionShapes`, its detail `compile-ladder/rung-inference-checker/REPORT.md` section 3.2. F-342 already says that it "builds P-173's checker"; the claim adds the tie's reading. F-73's claim 4, a pointer to F-342 ("A type parameter that numerals alone fix, with no expected type, takes the narrowest default that holds them all"), stays in F-73, and F-342 already holds that rule (its claim 2).
- F-328, the owner of "walk: loading native helpers and its own operations" (chunk natives), sends its claims 3 and 4, subject "both paths: a value's printed form and type name", to F-123: "`Object.asString` is `self.ilkName`. Walk's ilk names each type by its own name, also inside static arguments, tuples and arrows (`interpreter/glue/prim/ObjectPrims.java:48-52`)". F-123 already states claim 3, in its clause on R-321 ("the one library's `Object`, whose `asString` is `self.ilkName`"); claim 4 is new to it. F-328's claim 5, which follows claim 4 after a colon (`ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` are objects of those names, F-379; a string object keeps its own name, F-344), stays in F-328.

## Points of the map's section 8 for this chunk

The assessor settles each by a bounded read before the writer rewords the claim (`MAP.md`, section 8; `resort.md`, "The assessor's part"):

- F-348: its clauses on top-level initializers and unnamed imports were not checked again, and no other entry holds them.
- F-57: whether `x + 1` under `T extends Integral[\T\]` still fails the checker on today's library.
- F-74: whether its content now belongs to F-341 (the map merges it); its R-962 is CONTESTED (so at the base and now), which it does not say.
- F-118, claim 3: which numerals reach the code generator's fallback names no row; the map sends it to a new row.
- F-259, claims 1 and 2: no other entry and no skill sentence holds them, and the cited section of `revival-changes.md` is missing.
- F-262, claim 1: known by reading or by the distance stage only.
- F-343, claims 4 and 5 (`'a' || 'b'`): no row, and a worker chose to leave it; check the specification and the team's design before calling it a defect.
- F-366, claim 3: whether the curator's words of 2026-11-16 ("Good. Makes sense.") make the subtyping order a decision.
- F-272, claim 6: no `.test` file was found beside the named walk tests; whether the harness needs one is open.
- F-345, claim 8: the specification's build and its warning count were not run.
- The claims of F-349, F-366, F-402 and F-407 (claims file `claims-landed-3.md`) and of F-272 (`claims-spec.md`): no source read their behavioural claims against the tree on 2026-11-24; "sound as checked" means only that the cited items exist.

## The entries

F-348, F-57, F-74, F-79, F-342, F-118, F-120, F-122, F-123, F-259, F-262, F-304, F-329, F-339, F-340, F-341, F-343, F-347, F-349, F-366, F-380, F-397, F-402, F-407, F-420, F-272, F-345.

## The sorting map's lines for these entries

Data from the sorting map, ../../sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-348
- The map's line: F-348 · rewritten in place: "the compiled runtime: component initialization and top-level variables" (owner) · cut: history 8 · check: unsettled, to investigate · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: R-init "the compiled runtime: component initialization and top-level variables", owner F-348 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Claims to move out of the entry, by kind: history 8.
- Today's checks: unsettled, to investigate.
- Group of overlap O17, "The compiled numeral place": one value per numeral place in a static field (R-957), component initialization; with F-118 (in this chunk), F-340 (in this chunk), F-347 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role claim, fate stays
  - claim 8: role history, fate cut
  - claim 9: role evidence, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-348, "A compiled program initializes the class of every component that it uses before `run` ..."

1. Claims
   - C1. A compiled program initializes each used component's class before `run`, in a root task on a one-thread pool. Subject: the compiled runtime: component initialization. Kind: property.
   - C2. The classes are the program's, then each named by its classes at any depth, found by class names in each jar. Subject: the compiled runtime: component initialization. Kind: property.
   - C3. The program's arguments are set first. Subject: the compiled runtime: component initialization. Kind: property.
   - C4. So a numeral's place is filled in a task with no transaction, its coercion's forks run in place, and its side effects come before the first output. Subject: the compiled runtime: numeral places. Kind: property.
   - C5. A top-level variable's initializer runs at the variable's first use, not in the class initializer. Subject: the compiled runtime: top-level variables. Kind: property.
   - C6. An imported component whose declarations no class names is not initialized so. Subject: the compiled runtime: component initialization. Kind: property.
   - C7. It adds about 40 ms to start: 249 to 313 ms against 214 to 263, five runs twice. Kind: detail.
   - C8. Measured on rung N's code, landed as `f36a651243`. Kind: history.
   - C9. Tests: `NumeralCoercionSpawnCompiled`, `NumeralCoercionSpawnImported`. Kind: tests.
2. Overlaps: C1-C3: F-347 [numeral's place made before the program runs, root task], F-337 [`MainWrapper`]; skill compiler.md:93 (scout). C4: F-347, F-340. C5: none found (searched "first use", "top-level variable's initializer"). C6: none found (searched "whose declarations no class names").
3. Checks: C5 and C6 unsettled (stale; followups, exec, "Not re-checked"). Rest sound (scout: `MainWrapper.java`, `FortressExecutable.java` agree; tests found).
4. Shape: several subjects (component initialization; numeral places; top-level variables). Title: initializes every used component before `run` in a root task; the body serves it.
~~~

### F-57
- The map's line: F-57 · merged into F-342: its claims repeat F-341, F-342 and F-79 · defects: no row named (5) · check: unsettled, to investigate · refreshed.
- Shape: several subjects. Disposition: merged. Merged into F-342 (in this chunk): its claims repeat F-341, F-342 and F-79.
- Subjects of its claims: C-num "the checker: numeral defaults and types", owner F-342 (claims 1, 3, 5, 6); L-numtypes "the library: the numeral types", owner F-79 (claims 2); W-num "walk: a numeral's type at its place", owner F-341 (claims 4).
- Defect: claim 5, ledger row .
- Today's checks: unsettled, to investigate.
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-73 (not in this chunk, chunk inference), F-74 (in this chunk), F-79 (in this chunk), F-118 (in this chunk), F-123 (in this chunk), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (in this chunk), F-263 (not in this chunk, chunk integers), F-304 (in this chunk), F-326 (not in this chunk, chunk integers), F-339 (in this chunk), F-340 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-345 (in this chunk), F-347 (in this chunk), F-366 (in this chunk), F-402 (in this chunk), F-407 (in this chunk).
- Group of overlap O33, "A numeral at a call": the declaration that a numeral's coercion reaches (R-528); with F-58 (not in this chunk, chunk runtime), F-139 (not in this chunk, chunk integers), F-341 (in this chunk), F-342 (in this chunk), F-349 (in this chunk), F-366 (in this chunk).
- Group of overlap O35, "The fold of numerals": folding before the checker, digits as written, joined naturals; with F-79 (in this chunk), F-169 (not in this chunk, chunk harness), F-339 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-343 (in this chunk), F-345 (in this chunk), F-397 (in this chunk), F-402 (in this chunk).
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-58 (not in this chunk, chunk runtime), F-59 (not in this chunk, chunk inference), F-60 (not in this chunk, chunk inference), F-81 (not in this chunk, chunk arrays), F-85 (not in this chunk, chunk inference), F-144 (not in this chunk, chunk inference), F-159 (not in this chunk, chunk arrays), F-220 (not in this chunk, chunk inference), F-221 (not in this chunk, chunk inference), F-228 (not in this chunk, chunk inference), F-229 (not in this chunk, chunk arrays), F-264 (not in this chunk, chunk arrays), F-285 (not in this chunk, chunk inference), F-364 (not in this chunk, chunk inference).
- Group of overlap O95, "Witness typecase and the factories": a factory's typecase on a witness and the Number case; with F-59 (not in this chunk, chunk inference), F-159 (not in this chunk, chunk arrays), F-229 (not in this chunk, chunk arrays).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-342
  - claim 2: role requirement, fate move F-342
  - claim 3: fate move F-342
  - claim 4: fate move F-342
  - claim 5: fate move F-342
  - claim 6: fate move F-342
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-57 "A numeral's type depends on the path and on the library in scope"

Claims:
1. A numeral's type depends on the path and the library in scope. *the checker: numerals* (and walk) | property
2. In generic code only `x.zero`, `x.one` and the witness `typecase` give a `T` on both paths (P-78). *the library: generic numerals* | property
3. The checker types a numeral by its own numeral type, declared by both libraries, and converts it into its default where nothing fixes a type. *the checker: numerals* | pointer (F-79, F-342)
4. Walk gives an integer numeral its default by magnitude, and converts where its place fixes a type. *walk: numerals* | pointer (F-341)
5. Under `T extends Integral[\T\]`, `x + 1` fails the checker and runs under walk, since no coercion into `T` can be declared. *the checker: numerals* | defect (no row)
6. The checker refuses an out-of-range numeral statically; walk when the place runs. *the checker: numerals* | pointer (F-342, F-341)

Overlap:
- 1, 3, 4, 6: F-79, F-341, F-342, F-74, F-407. Searched "NaturalNumeral", "default".
- 2: F-59 (witness `typecase`), F-159, F-229. Searched "witness", "x.zero".
- 5: F-47 ("refused as a cyclic hierarchy", for a coercion with its own static parameter). Searched "cyclic hierarchy", "Integral[\T\]".

Checks: `Types.java` names found (S1). Claim 5 measured before the numeral types were redesigned: unsettled (SC, F-57). `x.zero` by reading only (entry's own words).

Shape: several subjects (the checker: numerals; walk: numerals; the library: generic numerals). Title: a numeral's type depends on path and library; claims 3, 4 and 6 repeat F-341, F-342 and F-79.
~~~

### F-74
- The map's line: F-74 · merged into F-341: claims 1 and 2 repeat F-341 · cut: history 5 · defects: R-962 (4) · refreshed.
- Shape: one subject. Disposition: merged. Merged into F-341 (in this chunk): claims 1 and 2 repeat F-341.
- Subjects of its claims: W-num "walk: a numeral's type at its place", owner F-341 (claims 1, 2, 3, 5); W-sizes "walk: sizes", owner F-20 (claims 4).
- Claims to move out of the entry, by kind: history 5.
- Defect: claim 4, ledger row 962.
- Group of overlap O26, "Sizes as values and out of range": a size's range and its arithmetic (R-962, R-675, R-767); with F-129 (not in this chunk, chunk sizes), F-140 (not in this chunk, chunk sizes), F-146 (not in this chunk, chunk sizes), F-176 (not in this chunk, chunk sizes), F-222 (not in this chunk, chunk sizes), F-342 (in this chunk).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (in this chunk), F-73 (not in this chunk, chunk inference), F-79 (in this chunk), F-118 (in this chunk), F-123 (in this chunk), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (in this chunk), F-263 (not in this chunk, chunk integers), F-304 (in this chunk), F-326 (not in this chunk, chunk integers), F-339 (in this chunk), F-340 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-345 (in this chunk), F-347 (in this chunk), F-366 (in this chunk), F-402 (in this chunk), F-407 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-341
  - claim 2: fate move F-341
  - claim 3: fate move F-341
  - claim 4: fate move F-341
  - claim 5: role history, fate cut
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-74 "Under walk, an integer numeral where nothing fixes a type takes its default by its value"

Claims:
1. Under walk an integer numeral where nothing fixes a type is a `ZZ32`, `ZZ64` or `ZZ` by its value (P-173). *walk: numerals* | property
2. Where a place fixes a type walk converts it from its four numbers. *walk: numerals* | pointer (F-79, F-341)
3. Its run-time type is the one library's value object, so walk infers `Box(3)` as `Box[\ZZ32\]` and `<|1, 2, 3|>` as `ArrayList[\ZZ32\]`. *walk: numerals* | property (pointers F-379, F-344)
4. A size used as a value is a `ZZ32` up to 2^31-1 and a `ZZ64` above, where P-173 makes it a `ZZ32` (R-962). *walk: sizes as values* | defect (R-962)
5. The detail is a probe of an earlier design. *walk: numerals* | history

Overlap:
- 1, 2: F-341 ("An integer numeral is a `ZZ32`, `ZZ64` or `ZZ` by its value"), F-342, F-57. Searched "P-173", "by its value".
- 3: F-344, F-258, F-184 (`Box[\ZZ32\]`). Searched "Box[\ZZ32\]".
- 4: F-129, F-140 (R-962). Searched "R-962".

Checks: R-962 CONTESTED; the entry does not say so (S2 reports the status; SC lists no finding). `sources.md:1193` cites "R-962 (F-74, F-140)"; "F-74 is now F-341" (SC, skill sentences, from the writer of checker-2).

Shape: one subject (walk: numerals), with a size defect beside it. Title: walk's default by value; claims 1 and 2 repeat F-341.
~~~

### F-79
- The map's line: F-79 · split: keeps "the library: the numeral types" (owner) · parts: "the checker: numeral defaults and types" (4) to F-342 · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: L-numtypes "the library: the numeral types", owner F-79 (claims 1, 2, 3, 6); C-num "the checker: numeral defaults and types", owner F-342 (claims 4); W-num "walk: a numeral's type at its place", owner F-341 (claims 5).
- A part goes to another entry: claim 4, subject "the checker: numeral defaults and types", owner F-342, to F-342 (in this chunk).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (in this chunk), F-73 (not in this chunk, chunk inference), F-74 (in this chunk), F-118 (in this chunk), F-123 (in this chunk), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (in this chunk), F-263 (not in this chunk, chunk integers), F-304 (in this chunk), F-326 (not in this chunk, chunk integers), F-339 (in this chunk), F-340 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-345 (in this chunk), F-347 (in this chunk), F-366 (in this chunk), F-402 (in this chunk), F-407 (in this chunk).
- Group of overlap O35, "The fold of numerals": folding before the checker, digits as written, joined naturals; with F-57 (in this chunk), F-169 (not in this chunk, chunk harness), F-339 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-343 (in this chunk), F-345 (in this chunk), F-397 (in this chunk), F-402 (in this chunk).
- Group of overlap O74, "The flat tower and Number": RR32 a sibling, Number declares nothing (R-528); with F-131 (not in this chunk, chunk integers), F-139 (not in this chunk, chunk integers), F-151 (not in this chunk, chunk arrays), F-168 (not in this chunk, chunk integers), F-227 (not in this chunk, chunk comprises), F-323 (not in this chunk, chunk natives), F-324 (not in this chunk, chunk integers), F-366 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role claim, fate move F-342
  - claim 5: role requirement, serves 3, fate stays
  - claim 6: role evidence, serves 1, 3, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-79, "In the interpreter's library, the numeral types are `NaturalNumeral[\n, r, v\]` and ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-2.md): F-79 · split: keeps "the library: the numeral types" (owner) · parts: "the checker: numeral defaults and types" (4) to F-342.
- Now: F-79 · split: keeps "the library: the numeral types" (owner) · parts: "the checker: numeral defaults and types" (4) to F-342 · refreshed.
- Claims:
  - c1 · property · claim · the library: the numeral types · In the interpreter's library the numeral types are `NaturalNumeral[\n, r, v\]` and `RadixPointNumeral[\n, m, r, v\]`, below `Numeral`, a sibling of the number types under `Number` (P-174). → stays
  - c2 · property · condition of c1 · the library: the numeral types · They lie below `AnyNaturalNumeral` and `AnyRadixPointNumeral`, which exclude each other; none has a method or a run-time value, and no `=` ties them to a number type. → stays
  - c3 · property · claim · the library: the numeral types · The integer types and `QQ` convert from `NaturalNumeral` exactly, `QQ` from `RadixPointNumeral` exactly, and `RR64` and `RR32` from both by one rounding through named helpers. → stays
  - c4 · property · claim · the checker: numeral defaults and types · `Types.INT_LITERAL` and `FLOAT_LITERAL` name these types under both libraries, the prelude declaring them too. → moves to F-342
  - c5 · pointer · requirement of c3 · walk: a numeral's type at its place · Under walk a numeral reaches them where its place fixes a type. → stays
  - c6 · tests · evidence of c1, c3 · the library: the numeral types · Three walk tests and the count stage's 0. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-2.md`, F-79; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the numeral types of the interpreter's library and their coercions (c1 to c3); c4 is the checker's.
~~~

### F-342
- The map's line: F-342 · split: keeps "the checker: numeral defaults and types" (owner) · parts: "the checker: sizes" (6) to F-67, copying 10, 11 · defects: R-963 (9) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: C-num "the checker: numeral defaults and types", owner F-342 (claims 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13); C-sizes "the checker: sizes", owner F-67 (claims 6).
- A part goes to another entry: claim 6, subject "the checker: sizes", owner F-67, to F-67 (not in this chunk, chunk sizes).
- Defect: claim 9, ledger row 963.
- Group of overlap O26, "Sizes as values and out of range": a size's range and its arithmetic (R-962, R-675, R-767); with F-74 (in this chunk), F-129 (not in this chunk, chunk sizes), F-140 (not in this chunk, chunk sizes), F-146 (not in this chunk, chunk sizes), F-176 (not in this chunk, chunk sizes), F-222 (not in this chunk, chunk sizes).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (in this chunk), F-73 (not in this chunk, chunk inference), F-74 (in this chunk), F-79 (in this chunk), F-118 (in this chunk), F-123 (in this chunk), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (in this chunk), F-263 (not in this chunk, chunk integers), F-304 (in this chunk), F-326 (not in this chunk, chunk integers), F-339 (in this chunk), F-340 (in this chunk), F-341 (in this chunk), F-345 (in this chunk), F-347 (in this chunk), F-366 (in this chunk), F-402 (in this chunk), F-407 (in this chunk).
- Group of overlap O33, "A numeral at a call": the declaration that a numeral's coercion reaches (R-528); with F-57 (in this chunk), F-58 (not in this chunk, chunk runtime), F-139 (not in this chunk, chunk integers), F-341 (in this chunk), F-349 (in this chunk), F-366 (in this chunk).
- Group of overlap O34, "A numeral coercion's numbers and its place": conversion where the numeral stands; with F-340 (in this chunk), F-341 (in this chunk), F-347 (in this chunk), F-380 (in this chunk), F-407 (in this chunk).
- Group of overlap O35, "The fold of numerals": folding before the checker, digits as written, joined naturals; with F-57 (in this chunk), F-79 (in this chunk), F-169 (not in this chunk, chunk harness), F-339 (in this chunk), F-341 (in this chunk), F-343 (in this chunk), F-345 (in this chunk), F-397 (in this chunk), F-402 (in this chunk).
- Sent here by the map: claim 5 of F-73 (not in this chunk, chunk inference), subject "the checker: numeral defaults and types", owner F-342.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role condition, serves 3, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role claim, fate move F-67
  - claim 7: role condition, serves 1, fate stays
  - claim 8: role requirement, serves 1, fate stays
  - claim 9: role condition, serves 1, fate stays
  - claim 10: role mechanism, serves 6, 7, fate stays, copies F-67
  - claim 11: role evidence, serves 1, 3, 5, 6, fate stays, copies F-67
  - claim 12: role evidence, serves 1, fate stays
  - claim 13: role requirement, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-342, "The compiled checker converts a numeral where nothing fixes a type into its default ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-5.md): F-342 · split: keeps "the checker: numeral defaults and types" (owner) · parts: "the checker: sizes" (6) to F-67 · out: detail 10 · defects: R-963 (9).
- Now: F-342 · split: keeps "the checker: numeral defaults and types" (owner) · parts: "the checker: sizes" (6) to F-67, copying 10, 11 · defects: R-963 (9) · refreshed.
- Claims:
  - c1 · property · claim · the checker: numeral defaults and types · Where no place's type has a coercion from the numeral's type, a numeral becomes `ZZ32`, `ZZ64` or `ZZ` by its value, or `RR64` with a radix point. → stays
  - c2 · property · condition of c1 · the checker: numeral defaults and types · A type parameter that numerals alone fix takes the narrowest default holding them all, and that conversion ranks as no coercion. → stays
  - c3 · property · claim · the checker: numeral defaults and types · A numeral outside a bounded number type's range, or rounding to an infinity, is a static error, also in a tuple and in result positions of `if`, `case`, `do` and `try`. → stays
  - c4 · property · condition of c3 · the checker: numeral defaults and types · A program's type with no coercion from the numeral's type refuses a numeral. → stays
  - c5 · property · claim · the checker: numeral defaults and types · `NaturalNumeral` and `RadixPointNumeral` are written only as a parameter's type, never extended. → stays
  - c6 · property · claim · the checker: sizes · A `nat` or `int` parameter read as a value is a `ZZ32`. → moves to F-67
  - c7 · property · condition of c1 · the checker: numeral defaults and types · One of a numeral coercion's four numbers is a `ZZ` where nothing fixes a type and converts where a place fixes a bounded number type. → stays
  - c8 · pointer · requirement of c1 · the checker: numeral defaults and types · It builds P-173, P-174 (twice) and P-40; F-407. → stays
  - c9 · defect · condition of c1 · the checker: numeral defaults and types · A `typecase`'s selector keeps its own numeral type (R-963). → stays; description to R-963
  - c10 · detail · mechanism of c6, c7 · the checker: numeral defaults and types · `KindEnv.scala`, `getType`; `CoercionOracle.buildCoercion`. → stays; copied to F-67
  - c11 · tests · evidence of c1, c3, c5, c6 · the checker: numeral defaults and types · Nine tests from `LiteralDefaultCompiled` to `NumeralStaticDesignCompiled`. → stays; copied to F-67
  - c12 · pointer · evidence of c1 · the checker: numeral defaults and types · Detail in `rung-numeral-checker/REPORT.md`. → stays
  - c13 · property · requirement of c1 · the checker: numeral defaults and types · So a getter on a numeral or on a folded quotient of numerals is its default type's getter: `(2.5).asRR64` is `RR64`'s and `(1/256).asRR64` is `QQ`'s. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-5.md`, F-342; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the checker's numeral defaults, range refusals and the written-only numeral types (c1, c3, c5); the body serves it, with sizes read as values (c6) F-67's.
~~~

### F-118
- The map's line: F-118 · split: keeps "the code generator: numeral constants" (owner F-340) · parts: "both paths: a value's printed form and type name" (7) to F-123 · defects: no row named (3) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: G-numconst "the code generator: numeral constants", owner F-340 (claims 1, 2, 3, 4, 5, 6, 8, 9); B-print "both paths: a value's printed form and type name", owner F-123 (claims 7).
- A part goes to another entry: claim 7, subject "both paths: a value's printed form and type name", owner F-123, to F-123 (in this chunk).
- Defect: claim 3, ledger row .
- Group of overlap O17, "The compiled numeral place": one value per numeral place in a static field (R-957), component initialization; with F-340 (in this chunk), F-347 (in this chunk), F-348 (in this chunk).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (in this chunk), F-73 (not in this chunk, chunk inference), F-74 (in this chunk), F-79 (in this chunk), F-123 (in this chunk), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (in this chunk), F-263 (not in this chunk, chunk integers), F-304 (in this chunk), F-326 (not in this chunk, chunk integers), F-339 (in this chunk), F-340 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-345 (in this chunk), F-347 (in this chunk), F-366 (in this chunk), F-402 (in this chunk), F-407 (in this chunk).
- Group of overlap O61, "Unsigned transfer and printing": R-886, unsigned printing; with F-308 (not in this chunk, chunk natives), F-313 (not in this chunk, chunk integers).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role mechanism, fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role claim, fate move F-123
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-118, "A numeral's value reaches the compiled code intact"

- Claims:
  - c1 · property · the checker: numeral defaults · A numeral that no place types becomes its default through that type's own coercion, which the checker inserts (`defaultNumeral`).
  - c2 · property · the code generator: numeral constants · Only a numeral left without a coercion reaches the code generator's fallback, a `ZZ32`, `ZZ64` or `ZZ` by bit length (`forIntLiteralExpr`).
  - c3 · defect · the code generator: numeral constants · Which numerals reach that fallback is not measured (no row).
  - c4 · pointer · · A folded constant at a library type is that type's constant (F-340), and a numeral as written is its coercion folded (F-347).
  - c5 · property · the code generator: numeral constants · On the compiled path `4294967295` and `18446744073709551615` keep their values, as under walk.
  - c6 · pointer · · Under walk they are a `ZZ64` and a `ZZ` (F-74, F-341), and an untyped binding of the second is a `ZZ` (F-342).
  - c7 · property · the compiled runtime: printing of values · The compiled path prints an `NN32` or `NN64` value above its signed half unsigned.
  - c8 · tests · the code generator: numeral constants · `IntLiteralWrapRepairR2` gates the numerals at `ZZ`, `ZZ64`, `NN32`, `NN64`; `UnsignedPrintingCompiled` the printing.
  - c9 · pointer · · Detail in `repair-r2-literal-wrap/REPORT.md` and `rung-static-numerals/REPORT.md`.
- Overlap:
  - c1: F-342 ("converts a numeral where nothing fixes a type into its default"); F-74 (walk's default by value). Searched `defaultNumeral` (F-118 only), `default`.
  - c2: F-340 (`forIntLiteralExpr`, the constant at a typed place). Searched `forIntLiteralExpr`.
  - c3: none found (searched `not measured`, `fallback`).
  - c5: F-342 (a `ZZ64` or `ZZ` by its value), F-74, F-341 (walk). Searched `4294967295`: F-140, F-146, F-261 use it for sizes and `unsigned`.
  - c7: F-313 ("The compiled path prints an `NN32` or `NN64` unsigned", `UnsignedPrintingCompiled`). Searched `UnsignedPrinting`, `unsigned`.
- Checks: no finding. Scout: tests and `defaultNumeral`, `forIntLiteralExpr` found; the `rung-static-numerals` heading was not re-checked.
- Shape: several subjects (the checker: numeral defaults; the code generator: numeral constants; the compiled runtime: printing of values). Title: numerals reach compiled code intact, and large `NN` values print unsigned; the title joins two claims, and the second (c7) is F-313's.
~~~

### F-120
- The map's line: F-120 · stays as it is: "the compiled runtime: component initialization and top-level variables" (owner F-348).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: R-init "the compiled runtime: component initialization and top-level variables", owner F-348 (claims 1, 2, 3, 4).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role evidence, fate stays
  - claim 4: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-120, "A top-level variable imported through an api can be read, assigned"

- Claims:
  - c1 · property · the code generator: imported top-level variables · On the compiled path, a top-level variable imported through an api can be read, assigned and read back.
  - c2 · property · the checker: imported top-level variables · The checker asks the declaring api whether the name is mutable, and the code generator binds a mutable one to its cell.
  - c3 · tests · the code generator: imported top-level variables · Gated by `ExportVarRungX.test`, and the refusal to assign an immutable one by `XXXExportVarRungXFrozen.test`.
  - c4 · pointer · · Detail in `rung-export-var/REPORT.md`.
- Overlap:
  - c1: F-22 (a component named apart from its api is not found; `XXXExportVarRungXLinked`, R-320) is the neighbour, not the same claim. Searched `ExportVar`, `imported through an api`; F-282, F-288 name `ExportVar` tests in lists.
  - c2: none found (searched `mutable`, `declaring api`).
- Checks: no finding. Scout: both tests found.
- Shape: one subject. Title: an imported variable reads, assigns, reads back; the body serves it.
~~~

### F-122
- The map's line: F-122 · stays as it is: "the library: rounding of floats" (owner) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-round "the library: rounding of floats", owner F-122 (claims 1, 2, 3, 4, 5, 6).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role condition, fate stays
  - claim 4: role evidence, fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-122, "`round` on an `RR64` or an `RR32` sends an exact half to the even integer"

- Claims:
  - c1 · property · the library: rounding of floats · On both paths `round` sends an exact half of an `RR64` or `RR32` to the even integer.
  - c2 · property · the library: rounding of floats · NaN rounds to 0, and a value beyond the `ZZ64` range saturates to its bounds.
  - c3 · property · walk: numerals near a tie · A numeral within half an ulp of a tie rounds as its nearest double, by P-173's tie reading (P-172).
  - c4 · tests · the library: rounding of floats · Ties are gated by `RoundHalfEvenRungR.fss` (walk) and `RR64FunctionsRungF.fss` (compiled `RR64`); the guard `RoundNearTieNumeral.fss`.
  - c5 · detail · the library: rounding of floats · Compiled `RR32` ties, NaN and saturation were observed in a probe and read at `RR32.java:326` and `simpleDoubleArith.java:148-150`, and are not gated.
  - c6 · pointer · · Detail in `rung-round-half-even/REPORT.md`.
- Overlap:
  - c1: none found (searched `RoundHalfEven`, `half to the even`, `Math.rint`).
  - c2: none found (searched `saturat`, `NaN`).
  - c3: none found beyond P-172/P-173 (searched `half an ulp`, `tie`).
- Checks: no finding. Scout: tests and the two code lines found.
- Shape: one subject. Title: half to even on both paths; the body serves it, with its ungated parts named.
~~~

### F-123
- The map's line: F-123 · rewritten in place: "both paths: a value's printed form and type name" (owner) · defects: R-321 (3); R-363 (4) · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: B-print "both paths: a value's printed form and type name", owner F-123 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 3, ledger row 321.
- Defect: claim 4, ledger row 363.
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (in this chunk), F-73 (not in this chunk, chunk inference), F-74 (in this chunk), F-79 (in this chunk), F-118 (in this chunk), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (in this chunk), F-263 (not in this chunk, chunk integers), F-304 (in this chunk), F-326 (not in this chunk, chunk integers), F-339 (in this chunk), F-340 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-345 (in this chunk), F-347 (in this chunk), F-366 (in this chunk), F-402 (in this chunk), F-407 (in this chunk).
- Group of overlap O68, "Walk's type text": a value's type name and ilk; with F-328 (not in this chunk, chunk natives), F-344 (not in this chunk, chunk inference).
- Sent here by the map: claims 3, 4 of F-328 (not in this chunk, chunk natives), subject "both paths: a value's printed form and type name", owner F-123.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role requirement, fate stays
  - claim 6: role requirement, fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-123, "A compiled object with no `asString` of its own prints its bare type name"

- Claims:
  - c1 · property · the compiled runtime: printing of values · A compiled object with no `asString` of its own prints its bare type name, as walk does.
  - c2 · property · the compiled runtime: printing of values · A value whose Java class declares its own `toString`, such as the compiled `RR32`, prints by it.
  - c3 · defect · the compiled runtime: printing of values · Through the prelude's `Object`, an object with a zero-argument member `toString` overflows the stack when printed (R-321), not through the one library's.
  - c4 · defect · the compiled runtime: printing of values · `asDebugString` and `asExprString` print differently from walk's, where the specification is silent (R-363).
  - c5 · property · walk: instantiation at a string argument · For a string static argument both paths give `Cell[\String\]` (F-344).
  - c6 · property · the checker: numeral defaults · For a numeral argument both paths give its default: `Cell(3)` is a `Cell[\ZZ32\]` (F-341, F-342).
  - c7 · tests · the compiled runtime: printing of values · Gated by `DefaultRenderRungS`; c6 by `LanguageTypeInstancesWalk` and `LiteralDefaultCompiled`.
  - c8 · pointer · · Detail in `rung-default-rendering/REPORT.md`.
- Overlap:
  - c1: none found (searched `bare type name`, `ilkName`); F-328 binds `Object.ilkName`.
  - c3: none found (searched `row 321`).
  - c4: none found (searched `row 363`, `asDebugString`: F-286 lists members only).
  - c5: F-344 ("`Cell("s")` is ..."; walk reads a string object at `String`). Searched `Cell(`.
  - c6: F-74 ("`Box(3)` is a `Box[\ZZ32\]`"), F-342, F-341. Searched `Cell(3)`, `Box(3)`.
- Checks: no finding. Scout: tests found; R-321 and R-363 NEGATIVE-VERIFIED agree.
- Shape: several subjects (the compiled runtime: printing of values; walk: instantiation at a string argument; the checker: numeral defaults). Title: bare type name; c5 and c6 do not serve it and belong to F-344 and F-74/F-342.
~~~

### F-259
- The map's line: F-259 · split: keeps "both paths: extends Any as Object" (owner) · parts: "both paths: a value's printed form and type name" (4-6) to F-123 · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: B-anyobj "both paths: extends Any as Object", owner F-259 (claims 1, 2, 3, 7, 8, 9); B-print "both paths: a value's printed form and type name", owner F-123 (claims 4, 5, 6).
- A part goes to another entry: claims 4, 5, 6, subject "both paths: a value's printed form and type name", owner F-123, to F-123 (in this chunk).
- Group of overlap O40, "Library meets and the full check of operators": every operator checked, the 191 errors split, Index; with F-81 (not in this chunk, chunk arrays), F-82 (not in this chunk, chunk arrays), F-245 (not in this chunk, chunk overloading), F-276 (not in this chunk, chunk arrays), F-277 (not in this chunk, chunk overloading), F-278 (not in this chunk, chunk arrays), F-281 (not in this chunk, chunk overloading).
- Group of overlap O54, "String concatenation": the || routes and depth 0; with F-249 (not in this chunk, chunk arrays), F-269 (not in this chunk, chunk overloading), F-276 (not in this chunk, chunk arrays), F-343 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role claim, fate move F-123
  - claim 5: role claim, fate move F-123
  - claim 6: role claim, fate move F-123
  - claim 7: role evidence, fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-259, "An object or trait whose `extends` clause names `Any` alone is an `Object` on both paths"

- Claims:
  - c1 · property · the shared phases: extends Any as Object · An object or trait whose `extends` clause names `Any` alone is an `Object` on both paths, by the pre-disambiguation desugaring.
  - c2 · property · the shared phases: extends Any as Object · The desugaring leaves `Any`'s, `Object`'s and `Index`'s own declarations as written, and gives a clause naming only `Index` an `Object` beside it.
  - c3 · property · walk: extends Any as Object · The library's `Index` (F-278) and such an object expression under walk are the exceptions of the title.
  - c4 · property · the library: string conversion of Any · `opr ||(a:Any, b:String)` is `("" || a) || b`, and `opr ||(a:String, b:Any)` is `a || cast[\Object\](b).asString` (top-level since F-276).
  - c5 · property · the library: string conversion of Any · `FlatString`'s api states its component's header, with no `opr ||(a:FlatString, self)`.
  - c6 · property · the library: string conversion of Any · So a tuple or `()` concatenates on the left of a string, and a function or a tuple of seven or more elements beside one raises `CastError`.
  - c7 · history · the library: string conversion of Any · The team test `extendAny` prints `Infinity`, and the distance's three `String` sites are gone: 34 to 31, the count 30 to 28.
  - c8 · tests · the shared phases: extends Any as Object · `ExtendsAnyIsObjectWalk.fss`, `ExtendsAnyIsObject.test`, `ConcatAnyOnLeftWalk.fss`, and the distance stage.
  - c9 · pointer · · Detail in `rung-string-conversion/REPORT.md`.
- Overlap:
  - c1, c2: none found (searched `extends Any`, `{Object}`, `ExtendsAnyIsObject`); F-291, F-265, F-174 use `extends Any` for a type parameter's bound, another subject.
  - c3: F-278 (the library's `Index`, cited). Searched `Index`.
  - c4: F-276 ("`||`, `|||`, `//` and `///` are declared at `(Any, String)`, `(String, String)` and `(String, Any)`"). Searched `opr ||(a:Any`, `(Any, String)`.
  - c5, c6: none found (searched `CastError`, `seven`).
- Checks: no finding. Scout: tests found; sources.md:740 cites a revival-changes.md section "An object or trait declared `extends Any`" that the scout did not find.
- Shape: several subjects (the shared phases: extends Any as Object; the library: string conversion of Any). Title: `extends Any` is `Object`, with three exceptions; the title is hard to read, and c4 to c7 (string conversion) are a separate subject.
~~~

### F-262
- The map's line: F-262 · stays as it is: "both paths: the fold of numerals" (owner F-339) · refreshed (was split).
- Shape: several subjects. Disposition: stays.
- Subjects of its claims: B-fold "both paths: the fold of numerals", owner F-339 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (in this chunk), F-73 (not in this chunk, chunk inference), F-74 (in this chunk), F-79 (in this chunk), F-118 (in this chunk), F-123 (in this chunk), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-263 (not in this chunk, chunk integers), F-304 (in this chunk), F-326 (not in this chunk, chunk integers), F-339 (in this chunk), F-340 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-345 (in this chunk), F-347 (in this chunk), F-366 (in this chunk), F-402 (in this chunk), F-407 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role evidence, fate stays
  - claim 3: role mechanism, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-262, "A numeral's sign does not reach its type on either path"

- Claims:
  - c1 · property · the checker: numeral types · A numeral's sign does not reach its type on either path, so no overload on a numeral exponent's type can tell `x^16` from `x^(-16)`.
  - c2 · property · the specification: numerals · The numeral itself has no sign (`lexical-structure.tex:1053-1080`).
  - c3 · property · the checker: numeral types · The checker types every integer numeral by `NaturalNumeral[\n, r, v\]`, whose static arguments hold no sign, under both libraries (`Misc.scala:469-472`).
  - c4 · property · the shared phases: numeral fold · Both paths fold prefix `-` on a numeral into a negative numeral node, and `^` of numerals by an integer numeral up to 4096 (F-339).
  - c5 · property · the shared phases: numeral fold · They leave an integer base at a negative exponent: `10^(-16)` stays an operation (`IntegerLiteralFoldingVisitor.java:315-325`).
  - c6 · pointer · · Walk's numeral is its default, a `ZZ32` value (F-74, F-341).
  - c7 · property · the shared phases: numeral fold · A negated numeral at a program's own type is the type's prefix `-` applied to the coercion's result, on both paths (P-174).
  - c8 · detail · the checker: numeral types · That no overload can tell the two exponents apart is by reading.
  - c9 · pointer · · Detail in `reviews/integer-power-fable-judgement.md` section 9.
- Overlap:
  - c1: none found (searched `numeral's sign`, `x^16`).
  - c3: F-79 ("The compiled checker's `Types.INT_LITERAL` and `FLOAT_LITERAL` name these two types"), F-342 (the checker gives a numeral its numeral type). Searched `NaturalNumeral`.
  - c4: F-339 (`^` by an integer numeral up to 4096, prefix `-`). Searched `4096`, `fold`.
  - c5: F-263 ("the numeral fold leaves an integer base at a negative exponent (F-262)"). Searched `negative exponent`.
  - c7: none found (searched `NegativeNumeralOwnType`, `NumeralStaticDesignWalk`: F-79 names the second test).
- Checks: no finding. Scout: files and tests found; the entry names no gating test.
- Shape: several subjects (the checker: numeral types; the shared phases: numeral fold). Title: no overload can tell the exponents apart; the body serves it, partly by reading.
~~~

### F-304
- The map's line: F-304 · merged into F-340: it says nothing that F-79 and F-340 do not · refreshed.
- Shape: one subject. Disposition: merged. Merged into F-340 (in this chunk): it says nothing that F-79 and F-340 do not.
- Subjects of its claims: G-numconst "the code generator: numeral constants", owner F-340 (claims 1, 2, 5, 6); W-num "walk: a numeral's type at its place", owner F-341 (claims 3); S-numerals "the specification: static numerals", owner F-345 (claims 4).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (in this chunk), F-73 (not in this chunk, chunk inference), F-74 (in this chunk), F-79 (in this chunk), F-118 (in this chunk), F-123 (in this chunk), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (in this chunk), F-263 (not in this chunk, chunk integers), F-326 (not in this chunk, chunk integers), F-339 (in this chunk), F-340 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-345 (in this chunk), F-347 (in this chunk), F-366 (in this chunk), F-402 (in this chunk), F-407 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-340
  - claim 2: role mechanism, fate move F-340
  - claim 3: role mechanism, fate move F-340
  - claim 4: role evidence, fate move F-340
  - claim 5: role evidence, fate move F-340
  - claim 6: fate move F-340
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-304, "On both paths a numeral with a radix point becomes its `RR64` or `RR32` by one rounding"

- Claims:
  - c1 · property · the code generator: float numerals · On both paths a radix-point numeral becomes its `RR64` or `RR32` by one rounding of its exact value.
  - c2 · detail · the code generator: float numerals · Compiled, `CodeGen.forFloatLiteralExpr` rounds the exact quotient once (`roundToDouble`, `roundToFloat`; F-340).
  - c3 · detail · walk: numerals at places · Walk rounds once through `numeralToDouble` and `numeralToFloat` (F-79).
  - c4 · property · the specification: float literals · The specification asks "at most one floating-point rounding error" (`literals.tex`).
  - c5 · tests · the code generator: float numerals · `FloatNumeralOneRounding.test`.
  - c6 · pointer · · Detail in `rung-natives-float/REPORT.md`.
- Overlap:
  - c1: F-79 ("`RR64` and `RR32` from both by one rounding through `simpleDoubleArith.numeralToDouble` and `numeralToFloat`"), F-340 ("a float rounded once from its exact value"), F-341 (walk's radix-point numeral the `RR64` nearest its value), the skill (revival-changes.md:95). Searched `one rounding`, `roundToDouble`, `numeralToDouble`, `FloatNumeralOneRounding`.
- Checks: no finding. Scout: test and `literals.tex` found.
- Shape: one subject; each of its claims is said in F-79 or F-340. Title: one rounding on both paths; the body serves it.
~~~

### F-329
- The map's line: F-329 · stays as it is: "both paths: character literals and Char's asExprString" (owner) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: B-char "both paths: character literals and Char's asExprString", owner F-329 (claims 1, 2, 3, 4, 5, 6).
- Group of overlap O80, "Char's asExprString": one text on both paths; with F-308 (not in this chunk, chunk natives), F-420 (in this chunk), F-323 (not in this chunk, chunk natives).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role condition, serves 3, fate stays
  - claim 5: role evidence, serves 1, fate stays
  - claim 6: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-329, "A `Char`'s `asExprString` writes one text on both paths, which the parser reads back at ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-2.md): F-329 · rewritten in place: "both paths: character literals and Char's asExprString" (owner) · out: detail 2 · defects: R-924 (4).
- Now: F-329 · stays as it is: "both paths: character literals and Char's asExprString" (owner) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · both paths: character literals and Char's asExprString · A `Char`'s `asExprString` writes one text on both paths, which the parser reads back at every code point. → stays
  - c2 · detail · condition of c1 · both paths: character literals and Char's asExprString · Walk's binding and the prelude's name `simpleChar.charToExprString` (P-163), with its list of escapes and code forms, as `'é 00e9'`. → stays
  - c3 · property · condition of c1 · both paths: character literals and Char's asExprString · The parser reads codes of four to six digits in either case (`Literal.rats:460-466`). → stays
  - c4 · pointer (on 2026-11-24 defect) · condition of c3 · both paths: character literals and Char's asExprString · F-420 gives how the parser reads a character past U+FFFF written as itself. → stays
  - c5 · tests · evidence of c1 · both paths: character literals and Char's asExprString · `NativeHelperFamilyCharWalk`, `NativeHelperFamilyCharCompiled`, `CharExprStringReadBack`, `CharLiteralSupplementary`. → stays
  - c6 · pointer · evidence of c1 · both paths: character literals and Char's asExprString · Detail in `rung-char-expr-string/REPORT.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-2.md`, F-329; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: a `Char`'s `asExprString` writes one text on both paths, which the parser reads back (c1); the body serves it.
- Note: c2 is the text that c1 says is one, which a reader needs to read it back; c4 is a pointer at the base (R-924 fixed).
~~~

### F-339
- The map's line: F-339 · stays as it is: "both paths: the fold of numerals" (owner) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: B-fold "both paths: the fold of numerals", owner F-339 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (in this chunk), F-73 (not in this chunk, chunk inference), F-74 (in this chunk), F-79 (in this chunk), F-118 (in this chunk), F-123 (in this chunk), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (in this chunk), F-263 (not in this chunk, chunk integers), F-304 (in this chunk), F-326 (not in this chunk, chunk integers), F-340 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-345 (in this chunk), F-347 (in this chunk), F-366 (in this chunk), F-402 (in this chunk), F-407 (in this chunk).
- Group of overlap O35, "The fold of numerals": folding before the checker, digits as written, joined naturals; with F-57 (in this chunk), F-79 (in this chunk), F-169 (not in this chunk, chunk harness), F-341 (in this chunk), F-342 (in this chunk), F-343 (in this chunk), F-345 (in this chunk), F-397 (in this chunk), F-402 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-339, "Both paths fold an expression of numerals alone exactly into a numeral before the checker"

- Claims:
  - c1 · property · the shared phases: numeral fold · Both paths fold an expression of numerals alone exactly into a numeral before the checker.
  - c2 · detail · the shared phases: numeral fold · The fold phase is in walk's phase order too, INTEGERLITERALFOLDING after PRETYPECHECKDESUGAR (`PhaseOrder.java`).
  - c3 · property · the shared phases: numeral fold · It folds the arithmetic and comparison operators exactly (`/` by a nonzero numeral, `^` by an integer numeral up to 4096), and `DIV` to `MINMAX` over integers.
  - c4 · property · the shared phases: numeral fold · It leaves the wrapping, saturating and bitwise operators, the shifts, a division by zero and a possible `-0.0`.
  - c5 · property · the shared phases: numeral fold · A result is an integer numeral, a decimal, a quotient or a boolean, so under walk `2147483647 + 1` is 2147483648 and `0.1 + 0.2` is `0.3`.
  - c6 · property · the harness and the gate: tests of fixed-width arithmetic · A test that means fixed-width arithmetic writes typed operands.
  - c7 · tests · the shared phases: numeral fold · `NumeralFoldWalk.fss`, `LiteralFoldCompiled.test`, `NumeralFoldJUTest`.
  - c8 · pointer · · Detail in `rung-literal-fold/REPORT.md`.
- Overlap:
  - c1: the skill (SKILL.md "The phases", step 4; revival-changes.md:101; SKILL.md "an expression of numerals alone folds exactly"), F-262 (c4), F-402 (another fold, `||` of numerals, same tests). Searched `fold`, `NumeralFold`, `INTEGERLITERALFOLDING`.
  - c3, c4: F-262 ("fold `^` of numerals by an integer numeral up to 4096 (F-339)"). Searched `4096`.
  - c5: the skill (revival-changes.md:101 "`2147483647 + 1` is the `ZZ64` 2147483648"). Searched `2147483647 + 1`, `0.1 + 0.2`.
  - c6: none found (searched `typed operands`).
- Checks: no finding. Scout: tests and `PhaseOrder.java` found.
- Shape: one subject. Title: both paths fold numerals exactly before the checker; the body serves it, and the skill states it.
~~~

### F-340
- The map's line: F-340 · rewritten in place: "the code generator: numeral constants" (owner) · defects: R-957 (6) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: G-numconst "the code generator: numeral constants", owner F-340 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 6, ledger row 957.
- Group of overlap O17, "The compiled numeral place": one value per numeral place in a static field (R-957), component initialization; with F-118 (in this chunk), F-347 (in this chunk), F-348 (in this chunk).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (in this chunk), F-73 (not in this chunk, chunk inference), F-74 (in this chunk), F-79 (in this chunk), F-118 (in this chunk), F-123 (in this chunk), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (in this chunk), F-263 (not in this chunk, chunk integers), F-304 (in this chunk), F-326 (not in this chunk, chunk integers), F-339 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-345 (in this chunk), F-347 (in this chunk), F-366 (in this chunk), F-402 (in this chunk), F-407 (in this chunk).
- Group of overlap O34, "A numeral coercion's numbers and its place": conversion where the numeral stands; with F-341 (in this chunk), F-342 (in this chunk), F-347 (in this chunk), F-380 (in this chunk), F-407 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role mechanism, fate stays
  - claim 4: role mechanism, fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-340, "On the compiled path a folded constant at a typed place ... is that type's constant"

- Claims:
  - c1 · property · the code generator: numeral constants · On the compiled path a folded constant at a typed place of the seven number types is that type's constant, a float rounded once from its exact value.
  - c2 · property · the code generator: numeral constants · A numeral as written there is its type's own coercion folded (F-347).
  - c3 · detail · the checker: numeral coercions · The coercion desugarer types a folded constant at the place's type and leaves a numeral as written its coercion call (`CoercionDesugarer.scala`).
  - c4 · detail · the code generator: numeral constants · The code generator emits `make` for the first, a float from `roundToDouble`/`roundToFloat`, and folds the coercion's body for the second, so `x: RR64 = 0.9999999999999999` is below 1.0.
  - c5 · property · the code generator: numeral constants · A place whose value is no JVM constant is a static field `numeral$coercion$N` filled in the static initializer, and a raising coercion stops the program before `run()`.
  - c6 · defect · the code generator: numeral constants · A place whose type names a type parameter is not hoisted (R-957).
  - c7 · tests · the code generator: numeral constants · `FloatNumeralOneRounding.test`, `NumeralCoercionOnceCompiled.test`, `NumeralCoercionRaisesCompiled.test`, `NumeralFoldFloats.test`.
  - c8 · pointer · · Detail in `rung-literal-fold` and `rung-static-numerals` reports.
- Overlap:
  - c1: F-118 ("A folded constant that the coercion desugarer types at a library number type is that type's constant (F-340)"), F-304 (one rounding, `roundToDouble`). Searched `forIntLiteralExpr`, `roundToDouble`, `folded constant`.
  - c2, c5: F-347 (whole: a place is one value made before the program runs, a JVM constant or a static final), the skill (compiler.md:93). Searched `numeral$coercion`, `static initializer`.
  - c6: F-347 (R-957). Searched `row 957`.
- Checks: no finding. Scout: tests and files found; R-957 agrees.
- Shape: one subject (the code generator: numeral constants), shared with F-347. Title: a folded constant is the type's constant, a numeral its coercion folded; the body serves it.
~~~

### F-341
- The map's line: F-341 · stays as it is: "walk: a numeral's type at its place" (owner) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: W-num "walk: a numeral's type at its place", owner F-341 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (in this chunk), F-73 (not in this chunk, chunk inference), F-74 (in this chunk), F-79 (in this chunk), F-118 (in this chunk), F-123 (in this chunk), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (in this chunk), F-263 (not in this chunk, chunk integers), F-304 (in this chunk), F-326 (not in this chunk, chunk integers), F-339 (in this chunk), F-340 (in this chunk), F-342 (in this chunk), F-345 (in this chunk), F-347 (in this chunk), F-366 (in this chunk), F-402 (in this chunk), F-407 (in this chunk).
- Group of overlap O33, "A numeral at a call": the declaration that a numeral's coercion reaches (R-528); with F-57 (in this chunk), F-58 (not in this chunk, chunk runtime), F-139 (not in this chunk, chunk integers), F-342 (in this chunk), F-349 (in this chunk), F-366 (in this chunk).
- Group of overlap O34, "A numeral coercion's numbers and its place": conversion where the numeral stands; with F-340 (in this chunk), F-342 (in this chunk), F-347 (in this chunk), F-380 (in this chunk), F-407 (in this chunk).
- Group of overlap O35, "The fold of numerals": folding before the checker, digits as written, joined naturals; with F-57 (in this chunk), F-79 (in this chunk), F-169 (not in this chunk, chunk harness), F-339 (in this chunk), F-342 (in this chunk), F-343 (in this chunk), F-345 (in this chunk), F-397 (in this chunk), F-402 (in this chunk).
- Group of overlap O79, "Equality": =/=, SEQV, Number's equality; with F-131 (not in this chunk, chunk integers), F-280 (not in this chunk, chunk integers), F-324 (not in this chunk, chunk integers), F-326 (not in this chunk, chunk integers), F-328 (not in this chunk, chunk natives), F-343 (in this chunk), F-366 (in this chunk), F-374 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role condition, serves 2, fate stays
  - claim 4: role condition, serves 2, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role condition, serves 5, fate stays
  - claim 7: role requirement, serves 2, fate stays
  - claim 8: role claim, fate stays
  - claim 9: role evidence, serves 1, 2, 4, 8, fate stays
  - claim 10: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-341, "Walk's numeral is its default, carrying the numeral's four numbers, and converts from ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-2.md): F-341 · split: keeps "walk: a numeral's type at its place" (owner) · parts: "walk: static-argument inference" (6) to F-141 · out: detail 7.
- Now: F-341 · stays as it is: "walk: a numeral's type at its place" (owner) · refreshed (was split).
- Claims:
  - c1 · property · claim · walk: a numeral's type at its place · Walk's numeral is its default, carrying its four numbers: an integer numeral a `ZZ32`, `ZZ64` or `ZZ` by value, a radix-point one the nearest `RR64`, one value per site (`Numerals.java`). → stays
  - c2 · property · claim · walk: a numeral's type at its place · At a typed binding, assignment, field, parameter, declared return or coercion it converts through the place type's coercion from the numeral type, with the four numbers converting where they stand (F-407), one result per site and type. → stays
  - c3 · property · condition of c2 · walk: a numeral's type at its place · A folded constant at a library number type converts from its exact value, outside the coercion. → stays
  - c4 · property · condition of c2 · walk: a numeral's type at its place · A numeral out of range, rounding to an infinity, at a type with no coercion from it, or outside its coercion's `where` clause is refused when it runs; a store keeps its default. → stays
  - c5 · property · claim · walk: a numeral's type at its place · Dispatch fits it at its default, unless its own coercion reaches a declaration strictly below (F-366), else by its type's coercions, reading a tie at the default. → stays
  - c6 · property · condition of c5 · walk: a numeral's type at its place · A type parameter that several numerals fix takes the narrowest default holding them all. → stays
  - c7 · detail · requirement of c2 · walk: a numeral's type at its place · So `q: QQ = 0.1` is 1/10, `y: RR64 = 0.5` is `SEQV` a computed 0.5, and `h = 0.5` is `true` for `h: QQ = 1/2` by `QQ`'s `=` (F-366). → stays
  - c8 · property · claim · walk: a numeral's type at its place · At load walk refuses a numeral type written as an extended or listed type, a static argument, a return, variable, field or value-parameter type, a static parameter's bound or a `typecase` arm's type. → stays
  - c9 · tests · evidence of c1, c2, c4, c8 · walk: a numeral's type at its place · Ten numeral tests and the load check's `NumeralType*Walk.fss`. → stays
  - c10 · pointer · evidence of c1 · walk: a numeral's type at its place · Detail in five rung reports. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-2.md`, F-341; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: walk's numeral is its default, carrying its four numbers, and converts where its place fixes a type (c1, c2); the body serves it.
- Note: c6 (several numerals fixing a type parameter) is half of c5's sentence on how dispatch fits a numeral, and stays; c7 gives what the conversion means, with its test.
~~~

### F-343
- The map's line: F-343 · stays as it is: "both paths: string literals and their identity" (owner) · defects: no row named (4) · check: see its claims file · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: B-strlit "both paths: string literals and their identity", owner F-343 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 4, ledger row .
- Today's checks: c4 names no row, and a worker chose to leave it (c5); before c4 is called a defect, a writer checks whether `||` on two characters is the specification's or the team's design..
- Group of overlap O35, "The fold of numerals": folding before the checker, digits as written, joined naturals; with F-57 (in this chunk), F-79 (in this chunk), F-169 (not in this chunk, chunk harness), F-339 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-345 (in this chunk), F-397 (in this chunk), F-402 (in this chunk).
- Group of overlap O54, "String concatenation": the || routes and depth 0; with F-249 (not in this chunk, chunk arrays), F-259 (in this chunk), F-269 (not in this chunk, chunk overloading), F-276 (not in this chunk, chunk arrays).
- Group of overlap O79, "Equality": =/=, SEQV, Number's equality; with F-131 (not in this chunk, chunk integers), F-280 (not in this chunk, chunk integers), F-324 (not in this chunk, chunk integers), F-326 (not in this chunk, chunk integers), F-328 (not in this chunk, chunk natives), F-341 (in this chunk), F-366 (in this chunk), F-374 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role condition, serves 3, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role requirement, serves 1, 3, fate stays
  - claim 7: role requirement, serves 3, fate stays
  - claim 8: role evidence, serves 1, 3, fate stays
  - claim 9: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-343, "Two string literals of one text are one object on both paths, and a concatenation by `||` ..."

- Base: unchanged since 2026-11-24; one of the seven that the map kept whole across subjects. On 2026-11-24 (claims-landed-2.md): F-343 · rewritten in place: "both paths: string literals and their identity" (owner) · defects: no row named (4).
- Now: F-343 · stays as it is: "both paths: string literals and their identity" (owner) · defects: no row named (4) · check: see its claims file · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · both paths: string literals and their identity · Two string literals of one text are one object on both paths: walk interns a literal's text and compares flat strings by their Java strings. → stays
  - c2 · property · mechanism of c1 · both paths: string literals and their identity · The compiled path loads a literal with `ldc`, and `equality.sEquiv` compares two `FJavaString`s' strings by `==`. → stays
  - c3 · property · claim · both paths: string literals and their identity · The pre-typecheck desugaring folds infix `||` of string literals, or of string and character literals with a string among the first two. → stays
  - c4 · defect · condition of c3 · both paths: string literals and their identity · `'a' || 'b'` is not folded: neither library declares `||` on two characters, and both paths refuse the call. → stays
  - c5 · choice · claim · both paths: string literals and their identity · A worker left it so (climb batch 29's rung S, its decision 4). → stays
  - c6 · property · requirement of c1, c3 · both paths: string literals and their identity · So `"ab" SEQV "ab"` and `("foo" || "bar") SEQV "foobar"` are `true`, and a string built at run time is a new object, except where Java answers the same string. → stays
  - c7 · property · requirement of c3 · both paths: string literals and their identity · A concatenation of literals is a flat literal, so a test that needs a rope joins a literal with a variable. → stays
  - c8 · tests · evidence of c1, c3 · both paths: string literals and their identity · `StringLiteralIdentityWalk.fss`, `StringLiteralIdentityCompiled.test`. → stays
  - c9 · pointer · evidence of c1 · both paths: string literals and their identity · Detail in `rung-string-literals/REPORT.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-2.md`, F-343; a claim new at the base names its overlaps in its sentence.
- Checks: c4 names no row, and a worker chose to leave it (c5); before c4 is called a defect, a writer checks whether `||` on two characters is the specification's or the team's design.
- Shape: one subject. Title: two string literals of one text are one object, and a concatenation of literals is one literal before the checker (c1, c3); every body claim serves it.
- Verdict on the seven: kept whole. The two halves of the opening are one subject, string literals at the fold and at run time, and `("foo" || "bar") SEQV "foobar"` needs both. The labels of other subjects mark the claim's parts: the two paths' mechanisms (c1, c2), the fold's exception for two characters (c4) with the worker's choice to leave it (c5), the consequences (c6) and what the fold means for a test that needs a rope (c7).
~~~

### F-347
- The map's line: F-347 · rewritten in place: "the code generator: numeral constants" (owner F-340) · defects: R-957 (5) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: G-numconst "the code generator: numeral constants", owner F-340 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 5, ledger row 957.
- Group of overlap O17, "The compiled numeral place": one value per numeral place in a static field (R-957), component initialization; with F-118 (in this chunk), F-340 (in this chunk), F-348 (in this chunk).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (in this chunk), F-73 (not in this chunk, chunk inference), F-74 (in this chunk), F-79 (in this chunk), F-118 (in this chunk), F-123 (in this chunk), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (in this chunk), F-263 (not in this chunk, chunk integers), F-304 (in this chunk), F-326 (not in this chunk, chunk integers), F-339 (in this chunk), F-340 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-345 (in this chunk), F-366 (in this chunk), F-402 (in this chunk), F-407 (in this chunk).
- Group of overlap O34, "A numeral coercion's numbers and its place": conversion where the numeral stands; with F-340 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-380 (in this chunk), F-407 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: role condition, fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-347, "Every numeral's place on the compiled path whose type names no type parameter is one value made before the program runs"

- Claims:
  - c1 · property · the code generator: numeral constants · A compiled numeral place whose type names no type parameter is one value made before the program runs: a JVM constant where the coercion's fold ends in a primitive, else a static final filled once.
  - c2 · detail · the code generator: numeral constants · The code generator folds the coercion's body over a fragment of constants, bound names, natives and calls (`NumeralCoercionFold.java`).
  - c3 · property · the code generator: numeral constants · The method `coerce_T№natural` or `coerce_T№point` is compiled once in the declaring component and called from any component; a program type's minus on a negative constant runs once with it.
  - c4 · property · the code generator: numeral constants · A number of the four typed at a bounded number type converts from its `ZZ` in the method and in the fold (F-407).
  - c5 · defect · the code generator: numeral constants · A place whose type names a type parameter calls the method at each evaluation (R-957).
  - c6 · property · the compiled runtime: tasks in static initializers · A coercion body with two calls of the program's functions in one operator or argument list spawns a task, which runs in place inside the root task initializing the class (F-348).
  - c7 · property · walk: numerals at places · Under walk a folded constant at a library type converts from its exact value.
  - c8 · tests · the code generator: numeral constants · `NumeralCoercionFoldJUTest`, `NumeralFoldIntegers`, `NumeralFoldFloats`, `NumeralAcrossComponent`, `NumeralMinusOnceCompiled`, `NumeralCoercionOnceCompiled`.
  - c9 · pointer · · Detail in `rung-static-numerals/REPORT.md`.
- Overlap:
  - c1: F-340 (c2, c5: a numeral as written is its coercion folded; a static field filled in the static initializer), F-118 (c4), the skill (compiler.md:93). Searched `NumeralCoercionFold`, `static final`, `numeral$coercion`.
  - c3: none found (searched `coerce_T`).
  - c4: F-407 (whole), F-342. Searched `F-407`, `four numbers`.
  - c5: F-340 (R-957). Searched `row 957`.
  - c6: F-348 (cited; root task). Searched `root task`, `F-348`.
  - c7: F-341 (c3). Searched `exact value`.
- Checks: no finding. Scout: tests and files found; R-957 agrees. Stale lists F-348 as not re-checked by its writer (exec chunk).
- Shape: one subject (the code generator: numeral constants), shared with F-340. Title: each place is one value made before the run; the body serves it.
~~~

### F-349
- The map's line: F-349 · stays as it is: "walk: choice among declarations by coercion" (owner) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: W-bycoerce "walk: choice among declarations by coercion", owner F-349 (claims 1, 2, 3, 4, 6, 7, 8); B-numcall "both paths: a numeral at a call", owner F-366 (claims 5).
- Group of overlap O33, "A numeral at a call": the declaration that a numeral's coercion reaches (R-528); with F-57 (in this chunk), F-58 (not in this chunk, chunk runtime), F-139 (not in this chunk, chunk integers), F-341 (in this chunk), F-342 (in this chunk), F-366 (in this chunk).
- Group of overlap O93, "Coercion resolution": choice by specificity among coerced declarations; with F-272 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role evidence, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role mechanism, fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-349 "Walk chooses among declarations applicable with coercion by specificity"

Claims:
1. Walk chooses among declarations applicable only by coercion the one than which no other is more specific, reading specificity through other applicable declarations, where the relation has no cycle — walk: dispatch by coercion — property
2. That rule is the specification's, in "Coercion Resolution" — the specification: coercion resolution — property
3. A call with three declarations in a chain of coercions runs the first under walk, as compiled, with no 'Ambiguous coercion', shown by a probe without a test — walk: dispatch by coercion — property
4. A float numeral to the left of an `RR32` operand runs `RR32`'s operator — walk: dispatch by coercion — property
5. Walk's rule for a numeral at a call runs before this one (it is F-366's) — both paths: numeral at a call — pointer
6. Source lines `OverloadedFunction.java:2545`, `:2608-2628` — walk: dispatch by coercion — detail
7. Test `tests/NumeralLeftOfRR32Walk` — walk: dispatch by coercion — tests
8. Detail in `rung-numeral-leftovers/REPORT.md`, section 1 — walk: dispatch by coercion — pointer

Overlap:
- 1, 3: F-73 ("A tie among coerced declarations is refused, 'Ambiguous coercion'", the checker's side); F-408 (the checker chooses among a call's declarations by specificity). Searched [Ambiguous coercion], [more specific … coercion].
- 2: F-272 (the example of "Coercion Resolution" and its exclusions). Searched [Coercion Resolution].
- 4: none found. Searched [NumeralLeftOfRR32], [numeral … left of].
- Skill: `revival-changes.md:103` says that where none is more specific both paths stop, "Ambiguous coercion" (scout item 5).

Checks: sound as checked.

Shape: one subject (walk: dispatch by coercion), with a pointer to the numeral rule.
Title: walk's choice by specificity through other applicable declarations; the body serves it, claims 1 to 4.
~~~

### F-366
- The map's line: F-366 · split: keeps "both paths: a numeral at a call" (owner) · parts: "the library: equality and equivalence" (7) to F-280 · defects: R-528, R-1059 (5); R-1016 (14); R-1017 (15) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: B-numcall "both paths: a numeral at a call", owner F-366 (claims 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18); L-equal "the library: equality and equivalence", owner F-280 (claims 7); W-bycoerce "walk: choice among declarations by coercion", owner F-349 (claims 13).
- A part goes to another entry: claim 7, subject "the library: equality and equivalence", owner F-280, to F-280 (not in this chunk, chunk integers).
- Defect: claim 5, ledger rows 528, 1059.
- Defect: claim 14, ledger row 1016.
- Defect: claim 15, ledger row 1017.
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (in this chunk), F-73 (not in this chunk, chunk inference), F-74 (in this chunk), F-79 (in this chunk), F-118 (in this chunk), F-123 (in this chunk), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (in this chunk), F-263 (not in this chunk, chunk integers), F-304 (in this chunk), F-326 (not in this chunk, chunk integers), F-339 (in this chunk), F-340 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-345 (in this chunk), F-347 (in this chunk), F-402 (in this chunk), F-407 (in this chunk).
- Group of overlap O33, "A numeral at a call": the declaration that a numeral's coercion reaches (R-528); with F-57 (in this chunk), F-58 (not in this chunk, chunk runtime), F-139 (not in this chunk, chunk integers), F-341 (in this chunk), F-342 (in this chunk), F-349 (in this chunk).
- Group of overlap O74, "The flat tower and Number": RR32 a sibling, Number declares nothing (R-528); with F-79 (in this chunk), F-131 (not in this chunk, chunk integers), F-139 (not in this chunk, chunk integers), F-151 (not in this chunk, chunk arrays), F-168 (not in this chunk, chunk integers), F-227 (not in this chunk, chunk comprises), F-323 (not in this chunk, chunk natives), F-324 (not in this chunk, chunk integers).
- Group of overlap O79, "Equality": =/=, SEQV, Number's equality; with F-131 (not in this chunk, chunk integers), F-280 (not in this chunk, chunk integers), F-324 (not in this chunk, chunk integers), F-326 (not in this chunk, chunk integers), F-328 (not in this chunk, chunk natives), F-341 (in this chunk), F-343 (in this chunk), F-374 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role claim, fate move F-280
  - claim 8: fate stays
  - claim 9: fate stays
  - claim 10: fate stays
  - claim 11: role requirement, fate stays
  - claim 12: fate stays
  - claim 13: fate stays
  - claim 14: fate stays
  - claim 15: fate stays
  - claim 16: role mechanism, fate stays
  - claim 17: role evidence, fate stays
  - claim 18: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-366 "On both paths a numeral at a call leaves the declaration that fits it at its default only for one that its own coercion reaches"

Claims:
1. On both paths a numeral at a call leaves the declaration that fits it at its default only for one that its own coercion reaches and whose declared parameter types lie strictly below, by subtyping — both paths: numeral at a call — property
2. It builds P-46's rule for a numeral at a call — both paths: numeral at a call — pointer
3. P-46 does not word the order; the worker that built the rule chose subtyping, and the curator read the choice as landed and let it stand without a decision of his own — both paths: numeral at a call — choice
4. `u = 0` and `0 = u` are `true`, and `u =/= 0` is `false`, for a zero `u` of `NN32`, `NN64` or `RR32` — both paths: numeral at a call — property
5. On the compiled path until the switch-over the checker refuses `u =/= 0` at `RR32` and `RR64` (R-1059) and `u = 0` at `RR32` as an ambiguous coercion (R-528) — the checker: numeral at a call — defect (R-1059, R-528)
6. `h = 0.5` is `true` for `h: QQ = 1/2`, `k(5)` runs `k(x: NN32)` beside `k(x: Any)`, a `case` clause `0` matches a zero `NN32`, and a program's own number type compares with a numeral by its own `=` — both paths: numeral at a call — property
7. `Equality[\T\]` declares `=/=` as the negation of the type's `=` (`FortressLibrary.fss:102`), reached before the `=/=` over `Any` (`:98`) — the library: equality operators — property
8. The order between the default's declaration and the coercion's is subtyping on declared parameter types, not the coercion chapter's relation: `f(1.5)` runs the `RR64` declaration beside `RR32`, and `x^2` keeps its integer power — both paths: numeral at a call — property
9. A value's coercion is not ranked so — both paths: numeral at a call — property
10. Where a call reaches two unordered declarations only by coercion, the one whose parameter the numeral's default fits runs, so `1.0 s` for `s: ZZ32` checks at `RR64`'s juxtaposition — both paths: numeral at a call — property
11. So a model line may compare a number of any type with a numeral and write a float numeral beside an integer value, on both paths — the repository: microGPT's lines — property
12. The checker compares only where the fitting declaration has a numeral at a parameter not of the numeral's default type, so `i + 1` costs nothing more — the checker: numeral at a call — property
13. The report says which choices walk keeps in its dispatch cache — walk: dispatch cache — pointer
14. Under walk a numeral beside a value typed `Any` is converted by the value's run-time type (R-1016) — walk: numeral at a call — defect (R-1016)
15. On both paths a numeral at a bare type parameter's declaration does not go to a more specific one (R-1017) — both paths: numeral at a call — defect (R-1017)
16. Source: `numeralAttempt` and `numeralTie` in `Functionals.scala`, `bestMatchForNumerals` and `belowByNumerals` in `OverloadedFunction.java`, with lines — both paths: numeral at a call — detail
17. Tests: three compiled, three walk — both paths: numeral at a call — tests
18. Detail in `rung-numeral-most-specific/REPORT.md` — both paths: numeral at a call — pointer

Overlap:
- 1, 8, 9, 10: F-341 ("unless its own coercion reaches a declaration strictly below, which then runs (F-366)"); F-349 (restates the numeral rule as running before the coercion rule); F-57 (a numeral's type by path and library); F-342 (the checker's conversion where nothing fixes a type). Searched [strictly below], [numeralTie], [P-46]. Skill: `revival-changes.md:105` states 1.
- 3: none found among FACTS; the curator's words are in the history (scout item 6). Searched [chose subtyping], [let it stand].
- 4, 6: F-280 ("The library's `=/=` over `Any` … see a value's own `=` only through …"); F-341 ("`h = 0.5` is `true` for `h: QQ = 1/2`"); F-303 lists `=` and `=/=` among natives. Searched [`=/=`], [h = 0.5].
- 5: F-139 (R-528: "`=` at the prelude's `RR32` overflows the stack, save `c = 0`, refused statically (R-528)"). Searched [R-528], [R-1059]. Skill: `compiler.md:134`.
- 7: F-280 (the library's `=/=` over `Any`). Searched [`=/=`], [FortressLibrary.fss:102].
- 10, 11: F-58 ("line 77's `1.0 s` … check at `RR64`'s"). Searched [1.0 s].
- 12: none found. Searched [i + 1], [costs nothing].
- 14, 15: none found. Searched [R-1016], [R-1017].

Checks: sound as checked; R-528, R-1016, R-1017 and R-1059 are NEGATIVE-VERIFIED and agree.

Shape: several subjects (both paths: numeral at a call; the checker: numeral at a call; the library: equality operators; walk: numeral at a call), with one worker's choice.
Title: the numeral's move to a declaration below by its own coercion; most of the body serves it, but claims 5, 7 and 12 to 15 are separate facts of the checker, the library and walk.
~~~

### F-380
- The map's line: F-380 · stays as it is: "the checker: numeral defaults and types" (owner F-342) · defects: R-1060 (3); R-353 (8); R-1156 (9) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: C-num "the checker: numeral defaults and types", owner F-342 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 3, ledger row 1060.
- Defect: claim 8, ledger row 353.
- Defect: claim 9, ledger row 1156.
- Group of overlap O34, "A numeral coercion's numbers and its place": conversion where the numeral stands; with F-340 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-347 (in this chunk), F-407 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role condition, serves 3, fate stays
  - claim 5: role condition, serves 3, fate stays
  - claim 6: role evidence, serves 1, 3, 8, fate stays
  - claim 7: role evidence, serves 1, fate stays
  - claim 8: role claim, fate stays
  - claim 9: role condition, serves 3, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-380, "On the compiled path a numeral at the end of a block, a `case`, an atomic expression or a ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-380 · rewritten in place: "the checker: numeral defaults and types" (owner F-342) · defects: R-1074 (4); R-1075 (5).
- Now: F-380 · stays as it is: "the checker: numeral defaults and types" (owner F-342) · defects: R-1060 (3); R-353 (8); R-1156 (9) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the checker: numeral defaults and types · At a declared type the compiled checker converts a numeral that ends a block after a local declaration, and each numeral element of a tuple, by the type's own coercion, so the code generator folds it into a constant. → stays
  - c2 · property · condition of c1 · the checker: numeral defaults and types · Such a numeral outside the type's range is refused statically, as at a block's end without a declaration → stays
  - c3 · property · claim · the checker: numeral defaults and types · At a place that fixes no type, a numeral that ends a block after a local declaration or local function, and each numeral element of a tuple there, takes a numeral's default type (R-1060, fixed) → stays; description to R-1060
  - c4 · property (on 2026-11-24 defect) · condition of c3 · the checker: numeral defaults and types · So do the numerals that end a `try` without a `finally` clause, after a local declaration too. → stays
  - c5 · property (on 2026-11-24 defect) · condition of c3 · the checker: numeral defaults and types · So does each element of a `case`'s, a `try`'s or an atomic expression's numeral tuples at an untyped tuple binding. → stays
  - c6 · tests · evidence of c1, c3, c8 · the checker: numeral defaults and types · Tests: fourteen compiled tests, from `NumeralEndsBlockAfterDeclarationCompiled` to `TryAtomicExprNumeralArms`. → stays
  - c7 · pointer · evidence of c1 · the checker: numeral defaults and types · Detail in the `rung-numeral-block-end` report and skeptic's file, and `rung-checker-small-defects`'s, for the four numeral joins. → stays
  - c8 · property · claim · the checker: numeral defaults and types · At a declared type a numeral that is an `atomic` or `tryatomic` expression's value, or in its body's result positions, converts inside the transaction; the code generator stops at `tryatomic` (R-353). → stays; description to R-353
  - c9 · property · condition of c3 · the checker: numeral defaults and types · A `try` with a `finally` clause is typed with the finally block's `()` (R-1156). → stays; description to R-1156
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-380; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: on the compiled path a numeral at the end of a block, a `case`, an atomic expression, a `try` without `finally`, or in a tuple, converts where it stands (c1); the body serves it.
- Note: c4 and c5 are properties at the base (R-1074 and R-1075 fixed).
~~~

### F-397
- The map's line: F-397 · stays as it is: "both paths: the fold of numerals" (owner F-339) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: B-fold "both paths: the fold of numerals", owner F-339 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Group of overlap O35, "The fold of numerals": folding before the checker, digits as written, joined naturals; with F-57 (in this chunk), F-79 (in this chunk), F-169 (not in this chunk, chunk harness), F-339 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-343 (in this chunk), F-345 (in this chunk), F-402 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role requirement, serves 1, fate stays
  - claim 3: role mechanism, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role claim, fate stays
  - claim 7: role condition, serves 5, fate stays
  - claim 8: role evidence, serves 1, fate stays
  - claim 9: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-397, "A numeral with a radix point keeps its digits as written in the node that both paths ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-397 · rewritten in place: "both paths: the fold of numerals" (owner F-339) · out: detail 3.
- Now: F-397 · stays as it is: "both paths: the fold of numerals" (owner F-339) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · both paths: the fold of numerals · A radix-point numeral keeps its digits as written in the node that both paths read, so its digit count `n` counts leading zeros: `00.5` is `RadixPointNumeral[\3, 1, 10, 5\]` → stays
  - c2 · pointer · requirement of c1 · both paths: the fold of numerals · It builds P-174's digit count → stays
  - c3 · detail · mechanism of c1 · both paths: the fold of numerals · `ExprFactory.makeFloatLiteralExpr` removes only apostrophes and U+202F, as `makeIntLiteralExpr` does, and `NumeralNumbers.of` counts `n` from that text for both paths; the value, `m` and `v` are read as before → stays
  - c4 · property · condition of c1 · both paths: the fold of numerals · A message that quotes the numeral shows it as written → stays
  - c5 · property · claim · both paths: the fold of numerals · A folded `MIN`, `MAX` or `|x|` whose answer is a written radix-point operand keeps that operand's text, and a folded `+` takes its value's digits → stays
  - c6 · choice · claim · both paths: the fold of numerals · This rule for folded constants is a worker's choice, not a decision of the curator → stays
  - c7 · property · condition of c5 · both paths: the fold of numerals · No coercion reads a folded constant's numbers (P-174) → stays
  - c8 · tests · evidence of c1 · both paths: the fold of numerals · Tests: one walk, one compiled → stays
  - c9 · pointer · evidence of c1 · both paths: the fold of numerals · Detail in `rung-radix-point-leading-zeros/REPORT.md` → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-397; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: a radix-point numeral keeps its digits as written, so `n` counts its leading zeros (c1); the body serves it.
- Note: c3 names the two methods a worker changes, the route the rules keep.
~~~

### F-402
- The map's line: F-402 · rewritten in place: "both paths: the fold of numerals" (owner F-339) · cut: history 6 · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: B-fold "both paths: the fold of numerals", owner F-339 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Claims to move out of the entry, by kind: history 6.
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (in this chunk), F-73 (not in this chunk, chunk inference), F-74 (in this chunk), F-79 (in this chunk), F-118 (in this chunk), F-123 (in this chunk), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (in this chunk), F-263 (not in this chunk, chunk integers), F-304 (in this chunk), F-326 (not in this chunk, chunk integers), F-339 (in this chunk), F-340 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-345 (in this chunk), F-347 (in this chunk), F-366 (in this chunk), F-407 (in this chunk).
- Group of overlap O35, "The fold of numerals": folding before the checker, digits as written, joined naturals; with F-57 (in this chunk), F-79 (in this chunk), F-169 (not in this chunk, chunk harness), F-339 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-343 (in this chunk), F-345 (in this chunk), F-397 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role evidence, fate stays
  - claim 3: role mechanism, fate stays
  - claim 4: role condition, fate stays
  - claim 5: fate stays
  - claim 6: role history, fate cut
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-402 "Both paths fold two natural numerals of one radix joined by `||` into one natural numeral"

Claims:
1. Both paths fold two natural numerals of one radix joined by `||` into one natural numeral, before the checker: `deadc_16 || 0de_16` is `deadc0de_16`, digits in order, leading zeros kept — both paths: numeral folding — property
2. This follows the constant chapter (`constant.tex:80-82`), and the constant chapter's revision box states it — the specification: static numerals — property
3. The fold is in `IntegerLiteralFoldingVisitor.java` — both paths: numeral folding — detail
4. P-174 leaves out the binary chapter's numeral coercion and its `opr ||` with a numeral, and does not name this concatenation — the specification: static numerals — property
5. Folding it is a planner's default that rung F built (batch 29's fork F4, with rung T's text, fork T2), not a decision of the curator — both paths: numeral folding — choice
6. The way not taken drops it, so that `deadc_16 || 0de_16` finds no `||`, as on the base under walk — both paths: numeral folding — history
7. Tests: one walk, one compiled, one JUnit — both paths: numeral folding — tests
8. Detail in `coordinator/CLIMB-BATCH-29.md`, point 2 — both paths: numeral folding — pointer

Overlap:
- 1, 3: F-339 (both paths fold an expression of numerals alone exactly); F-343 ("a concatenation by `||` of string and character literals is one string literal"); F-262 (`IntegerLiteralFoldingVisitor.java`, a numeral's sign). Searched [`||`], [IntegerLiteralFolding], [concatenat], [leading zeros]. Skill: `revival-changes.md:64`, `:101` (strings only).
- 2, 4: F-345 ("The binary chapter's numeral declarations are expressible now and left out"; "The constant chapter gives the fold"). Searched [constant.tex], [binary chapter].
- 5: none found. Searched [fork F4], [planner's default] with [||].

Checks: sound as checked.

Shape: one subject (both paths: numeral folding), with a planner's default and its history.
Title: the fold of two natural numerals by `||`; the body serves it.
~~~

### F-407
- The map's line: F-407 · rewritten in place: "both paths: the four numbers of a numeral coercion" (owner) · defects: R-1131 (7); R-1132 (8).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: B-numcoerce "both paths: the four numbers of a numeral coercion", owner F-407 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Defect: claim 7, ledger row 1131.
- Defect: claim 8, ledger row 1132.
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (in this chunk), F-73 (not in this chunk, chunk inference), F-74 (in this chunk), F-79 (in this chunk), F-118 (in this chunk), F-123 (in this chunk), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (in this chunk), F-263 (not in this chunk, chunk integers), F-304 (in this chunk), F-326 (not in this chunk, chunk integers), F-339 (in this chunk), F-340 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-345 (in this chunk), F-347 (in this chunk), F-366 (in this chunk), F-402 (in this chunk).
- Group of overlap O34, "A numeral coercion's numbers and its place": conversion where the numeral stands; with F-340 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-347 (in this chunk), F-380 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: fate stays
  - claim 9: role evidence, fate stays
  - claim 10: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-407 "A numeral coercion's four numbers convert where they stand, on both paths, a `ZZ` where nothing fixes a type"

Claims:
1. A numeral coercion's four numbers convert where they stand, on both paths, and are a `ZZ` where nothing fixes a type — both paths: numeral coercion bodies — property
2. It builds P-174's rule for a coercion's body, with P-173's conversion — both paths: numeral coercion bodies — pointer
3. Walk binds each as a static number whose default is a `ZZ` (`Numerals.java`), which converts where its place fixes a type as a folded constant does and is refused there when the place runs — walk: numeral coercion bodies — property
4. The checker types it `ZZ`, keeps it so at a call that a declaration takes so, converts it where its place fixes a bounded number type, also in a result position of a join, and refuses a number that does not fit, for a coercion of the numeral's own component — the checker: numeral coercion bodies — property
5. The code generator converts it from the `ZZ` — the code generator: numeral coercion bodies — property
6. So `ZZ32`'s coercion is `= v` and a byte type's `Byte(v)` — the library: numeral coercions — property
7. A number that does not fit, in another component's coercion, is not refused statically on the compiled path (R-1131) — the checker: numeral coercion bodies — defect (R-1131)
8. A number at a call runs the declaration that takes a `ZZ` on the compiled path (R-1132) — the checker: numeral coercion bodies — defect (R-1132)
9. Tests: three walk tests and two compiled tests — both paths: numeral coercion bodies — tests
10. Detail in `rung-numeral-coercion-body/REPORT.md` — both paths: numeral coercion bodies — pointer

Overlap:
- 1, 3, 4, 5: F-342 ("one of a numeral coercion's four numbers is a `ZZ` where nothing fixes a type and converts where a place fixes one"); F-341 (walk's numeral carries the four numbers, `Numerals.java`); F-347 ("filled once by the coercion's method of the four numbers as `ZZ` values"; "folds the body of the coercion"); F-340 ("folds the coercion's body"); F-74, F-79. Searched [four numbers], [coercion's body], [Numerals.java].
- 6: none found. Searched [Byte(v)], [= v].
- 7, 8: none found. Searched [R-1131], [R-1132].

Checks: sound as checked; R-1131 and R-1132 NEGATIVE-VERIFIED agree.

Shape: one subject (both paths: numeral coercion bodies), with a part for each path.
Title: a coercion's four numbers convert where they stand, a `ZZ` by default; the body serves it.
~~~

### F-420
- The map's line: F-420 · stays as it is: "both paths: character literals and Char's asExprString" (owner F-329) · defects: R-912, R-931 (4) · new since 2026-11-24.
- Shape: one subject. Disposition: stays.
- Subjects of its claims: B-char "both paths: character literals and Char's asExprString", owner F-329 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 4, ledger rows 912, 931.
- Group of overlap O80, "Char's asExprString": one text on both paths; with F-308 (not in this chunk, chunk natives), F-329 (in this chunk), F-323 (not in this chunk, chunk natives).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role evidence, serves 1, 2, 3, fate stays
  - claim 6: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-420, "A character past U+FFFF is one code point on both paths"

- Base: new since 2026-11-24.
- Now: F-420 · stays as it is: "both paths: character literals and Char's asExprString" (owner F-329) · defects: R-912, R-931 (4) · new since 2026-11-24.
- Claims:
  - c1 · property · claim · both paths: character literals and Char's asExprString · A character past U+FFFF is one code point on both paths. → stays
  - c2 · property · condition of c1 · both paths: character literals and Char's asExprString · The parser reads it written as itself, alone or followed by its code, and reads a short name that begins with two hexadecimal digits, as `'BETA'`, as the name. → stays
  - c3 · property · claim · both paths: character literals and Char's asExprString · `Char`'s `asString`, `||` of a string and such a `Char`, and a `Writer`'s `write` of it give the whole character at every valid code point on both paths; at a value that is no valid code point each keeps the low 16 bits. → stays
  - c4 · defect · condition of c1 · both paths: character literals and Char's asExprString · Strings still index by 16-bit units (R-912), and a reader still splits such a character (R-931). → stays; description to R-912, R-931
  - c5 · tests · evidence of c1, c2, c3 · both paths: character literals and Char's asExprString · Observed in five walk tests, among them `CharLiteralSupplementary.fss`, and their compiled twins. → stays
  - c6 · pointer · evidence of c1 · both paths: character literals and Char's asExprString · Detail, with the grammar rules, the helpers and each test, in `rung-characters-past-ffff/REPORT.md`. → stays
- Overlap:
  - c2: F-329 (c4, its pointer here). c3: F-323 (c6, `flatConcat` past U+FFFF follows F-420). Searched "U+FFFF", "code point", "16 bits". c4: none found beyond the rows (searched "R-912", "R-931").
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: a character past U+FFFF is one code point on both paths (c1); the body serves it.
~~~

### F-272
- The map's line: F-272 · stays as it is: "the specification: coercion resolution" (owner) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: S-coerce "the specification: coercion resolution", owner F-272 (claims 1, 2, 3, 4, 5, 6, 7).
- Group of overlap O93, "Coercion resolution": choice by specificity among coerced declarations; with F-349 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-272 "The coercion example of the specification's 'Coercion Resolution' … declares the exclusions that the chapter's definitions need"

Claims:
1. The coercion example of "Coercion Resolution", over its own traits `ZZ32`, `ZZ64` and `ZZ128`, declares `ZZ32 excludes { ZZ64, ZZ128 }` and `ZZ64 excludes { ZZ128 }` — the specification: coercion resolution — property
2. A type `T` rejects `U` when every type that coerces to `T` excludes `U` — the specification: coercion resolution — property
3. `T` is no less specific than `U` when it is a subtype of `U`, or excludes, coerces to and rejects it, so the choice of the more specific declaration depends on the exclusions — the specification: coercion resolution — property
4. In the rung's probe, with the traits renamed `S32`, `S64`, `S128`, the revised example ran on both paths: `f(S32Of)` chose `f` on `S64` and gave 1 — the specification: coercion resolution — detail
5. No gated test runs the printed example — the specification: coercion resolution — property
6. R-394, fixed, names `tests/CoercionMostSpecificRungC.fss`, a walk test of the choice over three traits of the example's shape, each excluding both others — walk: dispatch by coercion — history
7. Detail in `rung-spec-integer-rules/decision-record.md` section 4, decision 6, and lines of `conversions-coercions.tex` — the specification: coercion resolution — pointer

Overlap:
- 1, 2, 3, 5: F-349 (walk's choice by the specification's "Coercion Resolution", the declaration than which no other is more specific). Searched [Coercion Resolution], [ZZ128], [rejects], [CoercionMostSpecific].
- 6: none found. Searched [R-394].

Checks: sound as checked; R-394 FIXED agrees; the scout found no `.test` beside `CoercionMostSpecificRungC.fss` and did not re-read the cited lines (the history says they moved on 2026-11-09).

Shape: one subject (the specification: coercion resolution).
Title: the example declares the exclusions that the definitions need; the body serves it.
~~~

### F-345
- The map's line: F-345 · stays as it is: "the specification: static numerals" (owner) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: S-numerals "the specification: static numerals", owner F-345 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (in this chunk), F-73 (not in this chunk, chunk inference), F-74 (in this chunk), F-79 (in this chunk), F-118 (in this chunk), F-123 (in this chunk), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (in this chunk), F-263 (not in this chunk, chunk integers), F-304 (in this chunk), F-326 (not in this chunk, chunk integers), F-339 (in this chunk), F-340 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-347 (in this chunk), F-366 (in this chunk), F-402 (in this chunk), F-407 (in this chunk).
- Group of overlap O35, "The fold of numerals": folding before the checker, digits as written, joined naturals; with F-57 (in this chunk), F-79 (in this chunk), F-169 (not in this chunk, chunk harness), F-339 (in this chunk), F-341 (in this chunk), F-342 (in this chunk), F-343 (in this chunk), F-397 (in this chunk), F-402 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role condition, serves 1, fate stays
  - claim 7: role mechanism, serves 1, fate stays
  - claim 8: role evidence, serves 1, fate stays
  - claim 9: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-spec.md, word for word:

~~~
## F-345, "The specification states, in the revision form, the static numerals (P-174, P-176) and ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-spec.md): F-345 · split: keeps "the specification: static numerals" (owner) · parts: "the specification: its two copies and Appendix I" (7) to F-163.
- Now: F-345 · stays as it is: "the specification: static numerals" (owner) · refreshed (was split).
- Claims:
  - c1 · property · claim · the specification: static numerals · The specification states, in the revision form, the static numerals (P-174, P-176) and P-171's string literals → stays
  - c2 · property · condition of c1 · the specification: static numerals · The literals chapter gives a numeral a compile-time numeral type, `NaturalNumeral[\n, r, v\]` or `RadixPointNumeral[\n, m, r, v\]` below `Numeral`, its four numbers as static arguments, and every number type's coercion generic over the four numbers, converted where it stands and folded → stays
  - c3 · property · condition of c1 · the specification: static numerals · It also gives the conversion where a place fixes a type and the default elsewhere, a program's type receiving a numeral as written, its minus on the coercion's result, any other static expression through the default's coercion, a `where` clause over the four numbers refused statically, and numeral types written only as parameter types (`literals.tex:98-302`) → stays
  - c4 · property · condition of c1 · the specification: static numerals · The constant chapter gives the fold, converted from its exact value at a library type (`constant.tex:80-126`) → stays
  - c5 · property · condition of c1 · the specification: static numerals · The numbers chapter gives the coercions, with no `=` pairs and no conversion into `RR64` on a numeral type (`numbers.tex:47-71`). → stays
  - c6 · property · condition of c1 · the specification: static numerals · The binary chapter's numeral declarations are expressible now and left out → stays
  - c7 · property · mechanism of c1 · the specification: static numerals · Appendix I gives three entries, whose Effects name each departure of the two implementations with its row → stays
  - c8 · tests · evidence of c1 · the specification: static numerals · Test: the specification's build (`ant genSource`, `ant tex`), 0 warnings by the skill's grep → stays
  - c9 · pointer · evidence of c1 · the specification: static numerals · Detail in `rung-static-numerals-spec/REPORT.md` → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-spec.md`, F-345; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the specification states the static numerals and P-171's string literals in the revision form (c1); the body serves it.
- Note: c7, the Appendix I entries, is the revision form that c1 names, so it stays and no longer moves to F-163.
~~~

