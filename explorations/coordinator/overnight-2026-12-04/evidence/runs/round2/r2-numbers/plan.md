<!-- The plan of the re-sort's round-2 chunk "r2-numbers" (9 entries of FACTS, from the map's chunks "numerals", "sizes" and "natives"): the entries that round 1 held, and F-332 for the sentence that natives' Fable ruling owes it, with their parts that cross chunks as they stand after the night's landings, by hand, then the sorting map's lines by map-lines.py; the clarity workflow's re-sort mode reads it, with findings.md beside it. -->

# The plan of the chunk "r2-numbers"

Round 2 of the re-sort of FACTS. Its entries come from three chunks of the sorting map (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), each run in `explorations/coordinator/overnight-2026-12-04/runs/chunks/<chunk>/` and landed with holds: numerals at `148713438` (`overnight-2026-12-04/tests/numerals/gate.md`; `judge/FJ-numerals.md`), sizes at `c6645d778` (`tests/sizes/gate.md`; `judge/FJ-sizes.md`) and natives at `824d9a791` (`tests/natives/gate.md`; `judge/FJ-natives.md`). They share one subject, the number types' values and their native bindings, and two of them cross: F-342's claim 6 goes to F-67. `findings.md` beside this file gives, for each entry, the fault that held it or that its ruling names, the right reading and its ground.

## The entries

- **Held at round 1; each keeps its line as on `main`:** from numerals, F-79 and F-342 (the judge's group G1: F-79's claim 4 to F-342) and F-345; from sizes, F-67 and F-140 (F-140 held with F-67, since its new line cites F-67 for the checker's `ZZ32` reading of a size, which only F-67's new line holds), and F-268 and F-315 (the judge's group G5: F-315 split into its `forbid` clause and a new entry for the `test` and `override` modifiers, its claim 6 into F-268, with a new row and the repoint of `.claude/skills/fortress-repo/references/sources.md:1007`); from natives, F-322. Round 1's text of each is in `runs/chunks/<chunk>/proposals.apply` (F-315's split in `runs/chunks/sizes/splits/F-315/`), its placement of each claim in `proposals.md`, and its checks in `check.md` and `judgement.md` there.
- **Landed at round 1:** F-332 (natives, F-330 merged into it at `824d9a791`). A claim comes to it: the sentence that natives' Fable ruling owes it, from `rung-io-writer/REPORT.md`, "Decisions" 8, and `FortressBufferedWriter.java` (below, "The judges' lines"). Its line on `main` stays but for that sentence, which `findings.md` gives.

## Changed since the map's base, `274357bd3`, by more than row citations

- F-332: rewritten by round 1, F-330 merged in (`824d9a791`).
- F-79, F-342, F-345, F-67, F-140, F-268, F-315 and F-322: row citations only.
- Entries outside the chunk that round 1 changed and that these entries point to or share claims with: F-20 (sizes, landed) holds F-140's claims 4, 8 and 11 (walk's exact reading of a size, R-527's array size, the `ZZ32` return that passes a `ZZ64`), which F-140's held line also states; F-57, F-118, F-123, F-262, F-340 and F-341 (numerals, landed) point to F-79 or F-342 for claims that their held lines hold; F-57's removed claims 3 and 6 stand in F-79's and F-342's held lines.

## Receivers: entries outside the chunk that take a claim from it

- F-20 (sizes, landed) already holds F-140's claims 4, 8 and 11: F-140's new line points to F-20 for them and does not state them again (sizes' judge, G2).
- F-129 (sizes, landed) holds the read of a large size with F-20 (R-962, contested); F-140 points there.

## Givers: entries outside the chunk that send a claim to it

- None outside the chunk. Inside it: F-342's claim 6, "A `nat` or `int` parameter read as a value is a `ZZ32`;", goes to F-67 with `KindEnv.getType`, `NatValueZZ32Compiled` and F-342's condition on a numeral coercion's four numbers; F-342 keeps the clause after it, on the four numbers, and its sources (`runs/chunks/numerals/judgement.md` and `runs/chunks/sizes/judgement.md`, "For the chunks that follow"; G3 of sizes).

## The judges' lines for these entries

- `judge/FJ-numerals.md`, "For the coordinator": "Releases, each a few words: F-345's two phrases; R-327's one compile (queue item 3); G1's 'integer numerals' (queue items 1 and 2)." R-327, which names F-118, is not in this chunk: its release needs a compile of `ChooseTest3.fss`, which no step of the run makes.
- `judge/FJ-sizes.md` and `tests/sizes/gate.md`, "The holds": "Release: F-67's R-406 pointer takes back 'a part of P-40'; then both land as written." G5 waits on queue item 1 of `runs/chunks/sizes/queue.md` (a defect for a new row, or a limit).
- `runs/chunks/sizes/judgement.md`, "For the chunks that follow": when G5 lands, `sources.md:1007` takes `repoint.md`'s and `splits/F-315/repoint.md`'s lines, and `sources.md:1023`, which cites F-315 for "a refusal at `Bottom`, `Self` or an abbreviated type", cites F-268 too.
- `judge/FJ-natives.md`, section 4: "The next pass of F-332: one sentence from decision 8 and `FortressBufferedWriter.java`, that the Java `FortressBufferedWriter` under every writer holds a `java.io.BufferedWriter` that each `fileOps` factory builds." `runs/chunks/natives/judgement.md`: F-322's claim 3 has no row, and the map's new row for it waits for F-322's next pass.

## The map's points for these entries (section 8, and the checks of 2026-11-24)

- F-322, claim 3: no row (above). F-268 and F-315: line numbers gone or moved (held by the judge; round 1's text settles them). F-345, claim 8: "one measurement at the rung, not a gated test".

## The sorting map's lines for these entries

Data from the sorting map, ../../sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-79
- The map's line: F-79 · split: keeps "the library: the numeral types" (owner) · parts: "the checker: numeral defaults and types" (4) to F-342 · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: L-numtypes "the library: the numeral types", owner F-79 (claims 1, 2, 3, 6); C-num "the checker: numeral defaults and types", owner F-342 (claims 4); W-num "walk: a numeral's type at its place", owner F-341 (claims 5).
- A part goes to another entry: claim 4, subject "the checker: numeral defaults and types", owner F-342, to F-342 (in this chunk).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (not in this chunk, chunk numerals), F-73 (not in this chunk, chunk inference), F-74 (not in this chunk, chunk numerals), F-118 (not in this chunk, chunk numerals), F-123 (not in this chunk, chunk numerals), F-131 (not in this chunk, chunk integers), F-140 (in this chunk), F-262 (not in this chunk, chunk numerals), F-263 (not in this chunk, chunk integers), F-304 (not in this chunk, chunk numerals), F-326 (not in this chunk, chunk integers), F-339 (not in this chunk, chunk numerals), F-340 (not in this chunk, chunk numerals), F-341 (not in this chunk, chunk numerals), F-342 (in this chunk), F-345 (in this chunk), F-347 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-402 (not in this chunk, chunk numerals), F-407 (not in this chunk, chunk numerals).
- Group of overlap O35, "The fold of numerals": folding before the checker, digits as written, joined naturals; with F-57 (not in this chunk, chunk numerals), F-169 (not in this chunk, chunk harness), F-339 (not in this chunk, chunk numerals), F-341 (not in this chunk, chunk numerals), F-342 (in this chunk), F-343 (not in this chunk, chunk numerals), F-345 (in this chunk), F-397 (not in this chunk, chunk numerals), F-402 (not in this chunk, chunk numerals).
- Group of overlap O74, "The flat tower and Number": RR32 a sibling, Number declares nothing (R-528); with F-131 (not in this chunk, chunk integers), F-139 (not in this chunk, chunk integers), F-151 (not in this chunk, chunk arrays), F-168 (not in this chunk, chunk integers), F-227 (not in this chunk, chunk comprises), F-323 (not in this chunk, chunk natives), F-324 (not in this chunk, chunk integers), F-366 (not in this chunk, chunk numerals).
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
- A part goes to another entry: claim 6, subject "the checker: sizes", owner F-67, to F-67 (in this chunk).
- Defect: claim 9, ledger row 963.
- Group of overlap O26, "Sizes as values and out of range": a size's range and its arithmetic (R-962, R-675, R-767); with F-74 (not in this chunk, chunk numerals), F-129 (not in this chunk, chunk sizes), F-140 (in this chunk), F-146 (not in this chunk, chunk sizes), F-176 (not in this chunk, chunk sizes), F-222 (not in this chunk, chunk sizes).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (not in this chunk, chunk numerals), F-73 (not in this chunk, chunk inference), F-74 (not in this chunk, chunk numerals), F-79 (in this chunk), F-118 (not in this chunk, chunk numerals), F-123 (not in this chunk, chunk numerals), F-131 (not in this chunk, chunk integers), F-140 (in this chunk), F-262 (not in this chunk, chunk numerals), F-263 (not in this chunk, chunk integers), F-304 (not in this chunk, chunk numerals), F-326 (not in this chunk, chunk integers), F-339 (not in this chunk, chunk numerals), F-340 (not in this chunk, chunk numerals), F-341 (not in this chunk, chunk numerals), F-345 (in this chunk), F-347 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-402 (not in this chunk, chunk numerals), F-407 (not in this chunk, chunk numerals).
- Group of overlap O33, "A numeral at a call": the declaration that a numeral's coercion reaches (R-528); with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-139 (not in this chunk, chunk integers), F-341 (not in this chunk, chunk numerals), F-349 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals).
- Group of overlap O34, "A numeral coercion's numbers and its place": conversion where the numeral stands; with F-340 (not in this chunk, chunk numerals), F-341 (not in this chunk, chunk numerals), F-347 (not in this chunk, chunk numerals), F-380 (not in this chunk, chunk numerals), F-407 (not in this chunk, chunk numerals).
- Group of overlap O35, "The fold of numerals": folding before the checker, digits as written, joined naturals; with F-57 (not in this chunk, chunk numerals), F-79 (in this chunk), F-169 (not in this chunk, chunk harness), F-339 (not in this chunk, chunk numerals), F-341 (not in this chunk, chunk numerals), F-343 (not in this chunk, chunk numerals), F-345 (in this chunk), F-397 (not in this chunk, chunk numerals), F-402 (not in this chunk, chunk numerals).
- Sent here by the map: the whole of F-57 (not in this chunk, chunk numerals), merged into it.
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

### F-345
- The map's line: F-345 · stays as it is: "the specification: static numerals" (owner) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: S-numerals "the specification: static numerals", owner F-345 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (not in this chunk, chunk numerals), F-73 (not in this chunk, chunk inference), F-74 (not in this chunk, chunk numerals), F-79 (in this chunk), F-118 (not in this chunk, chunk numerals), F-123 (not in this chunk, chunk numerals), F-131 (not in this chunk, chunk integers), F-140 (in this chunk), F-262 (not in this chunk, chunk numerals), F-263 (not in this chunk, chunk integers), F-304 (not in this chunk, chunk numerals), F-326 (not in this chunk, chunk integers), F-339 (not in this chunk, chunk numerals), F-340 (not in this chunk, chunk numerals), F-341 (not in this chunk, chunk numerals), F-342 (in this chunk), F-347 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-402 (not in this chunk, chunk numerals), F-407 (not in this chunk, chunk numerals).
- Group of overlap O35, "The fold of numerals": folding before the checker, digits as written, joined naturals; with F-57 (not in this chunk, chunk numerals), F-79 (in this chunk), F-169 (not in this chunk, chunk harness), F-339 (not in this chunk, chunk numerals), F-341 (not in this chunk, chunk numerals), F-342 (in this chunk), F-343 (not in this chunk, chunk numerals), F-397 (not in this chunk, chunk numerals), F-402 (not in this chunk, chunk numerals).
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

### F-67
- The map's line: F-67 · rewritten in place: "the checker: sizes" (owner) · defects: R-406 (4) · check: false today · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-sizes "the checker: sizes", owner F-67 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 4, ledger row 406.
- Today's checks: false today.
- Group of overlap O10, "Instantiation exclusion: the rule and its kinds": what the rule compares, the Flag example (R-406) and R-414; with F-21 (not in this chunk, chunk comprises), F-44 (not in this chunk, chunk comprises), F-47 (not in this chunk, chunk comprises), F-48 (not in this chunk, chunk comprises), F-129 (not in this chunk, chunk sizes), F-131 (not in this chunk, chunk integers), F-167 (not in this chunk, chunk comprises), F-184 (not in this chunk, chunk comprises).
- Group of overlap O25, "Sizes in the checker": nat and int parameters checked, 'Could not infer static argument', R-400; with F-20 (not in this chunk, chunk sizes), F-38 (not in this chunk, chunk sizes), F-50 (not in this chunk, chunk overloading), F-68 (not in this chunk, chunk sizes), F-69 (not in this chunk, chunk sizes), F-146 (not in this chunk, chunk sizes), F-176 (not in this chunk, chunk sizes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role condition, fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-67 "The compiled type checker checks `nat` and `int` static parameters"

Claims:
1. The checker checks `nat` and `int` static parameters (P-40). *the checker: sizes* | property
2. A size is a parameter name, a literal or an operation on sizes; two sizes are equal when their written forms are once numerals are computed. *the checker: sizes* | pointer (F-146)
3. The checker refuses to infer a `bool`, `dim` or `unit` static argument. *the checker: sizes* | property
4. It does not compare `bool` arguments, so `Flag[\true\]` beside `Flag[\false\]` passes and code generation stops (R-406). *the checker: exclusion rule* | defect (R-406)
5. A call that leaves a size unknown is refused, "Could not infer static argument ... without context". *the checker: sizes* | property (pointer F-69)
6. The five `Nat*Checker` tests. *the checker: sizes* | tests

Overlap:
- 1: F-20 ("The compiled checker checks them (F-67)"), F-61. Searched "nat` and `int`".
- 2: F-146. Searched "m n".
- 3: F-36 ("the checker refuses the first three by name (F-67)"). Searched "XXXNatBoolChecker".
- 4: F-48, F-167 (the same example, R-406). Searched "R-406", "Flag[".
- 5: F-69 (same message). Searched "Could not infer static argument".

Checks: tests found; R-406 NEGATIVE-VERIFIED, agrees (S2). Status words cut ("still to build", "the curator has not decided", shared with F-75 and F-90): false today (SC, F-67).

Shape: one subject (the checker: sizes), with R-406 that F-48 owns. Title: sizes are checked; the body serves it.
~~~

### F-268
- The map's line: F-268 · rewritten in place: "the compiled runtime: the class loader's instances" (owner F-18) · defects: R-1158 (3) · check: cites a thing that is gone, false today · check: see its claims file · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: R-loader "the compiled runtime: the class loader's instances", owner F-18 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 3, ledger row 1158.
- Today's checks: cites a thing that is gone or moved; false today; settled at the base: the code is cited by `generateAnyTypeReference`, not by stale lines..
- Group of overlap O52, "The code generator at Any": same tests, R-889; with F-315 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role evidence, serves 1, 3, fate stays
  - claim 5: role evidence, serves 1, fate stays
  - claim 6: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-268, "The code generator emits `Any` as a static argument in an `extends` clause, also as an ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-3.md): F-268 · rewritten in place: "the compiled runtime: the class loader's instances" (owner F-18) · out: detail 2 · defects: R-889 (3) · check: false today, cites a thing that is gone.
- Now: F-268 · rewritten in place: "the compiled runtime: the class loader's instances" (owner F-18) · defects: R-1158 (3) · check: cites a thing that is gone, false today · check: see its claims file · refreshed.
- Claims:
  - c1 · property · claim · the compiled runtime: the class loader's instances · The code generator emits `Any` as a static argument in an `extends` clause, also as an element of a tuple or an arrow static argument. → stays
  - c2 · detail · mechanism of c1 · the compiled runtime: the class loader's instances · It emits `GETSTATIC fortress/AnyType$Any$RTTIc.ONLY` (`CodeGen.generateAnyTypeReference`, read in the code). → stays
  - c3 · defect · claim · the compiled runtime: the class loader's instances · On a tuple or arrow element that is itself a tuple or an arrow it stops with a null `id_or_op` (R-1158). → stays; description to R-1158
  - c4 · tests · evidence of c1, c3 · the compiled runtime: the class loader's instances · Tests: `ExtendsGenericAtAnyCompiled.test`, `ExtendsGenericAtTupleOfAny.test`, `XXXExtendsGenericAtNestedTuple.test`. → stays
  - c5 · pointer · evidence of c1 · the compiled runtime: the class loader's instances · Detail in the `rung-codegen-walls` and `rung-codegen-runtime-small-defects` reports. → stays
  - c6 · property · evidence of c1 · the compiled runtime: the class loader's instances · `Holder[\(Any, ZZ32)\]` and `Holder[\Any -> ZZ32\]` compile and run. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-3.md`, F-268; a claim new at the base names its overlaps in its sentence.
- Checks: cites a thing that is gone or moved; false today; settled at the base: the code is cited by `generateAnyTypeReference`, not by stale lines.
- Shape: one subject. Title: the code generator emits `Any` as a static argument, but crashes on a nested tuple or arrow (c1, c3); the body serves it.
- Note: R-889 (the crash at `(Any, ZZ32)`) is fixed at the base; c3 is R-1158's narrower case.
~~~

### F-315
- The map's line: F-315 · split: keeps "the code generator: try, forbid and modifiers" (owner) · parts: "the compiled runtime: the class loader's instances" (6) to F-268, copying 10 · cut: property 1 · defects: R-890 (3); no row named (6) · check: cites a thing that is gone · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: R-loader "the compiled runtime: the class loader's instances", owner F-18 (claims 1, 6); G-try "the code generator: try, forbid and modifiers", owner F-315 (claims 2, 3, 4, 5, 7, 8, 9, 10, 11).
- A part goes to another entry: claims , subject "the compiled runtime: the class loader's instances", owner F-18, to F-268 (in this chunk).
- Claims to move out of the entry, by kind: property 1.
- Defect: claim 3, ledger row 890.
- Defect: claim 6, ledger row .
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O41, "Varargs": ImmutableArray[\T, ZZ32\] on both sides (R-624); with F-86 (not in this chunk, chunk runtime), F-320 (not in this chunk, chunk classes), F-352 (not in this chunk, chunk runtime), F-390 (not in this chunk, chunk runtime).
- Group of overlap O42, "Override and inheritance": override, provision by inheritance, getters; with F-88 (not in this chunk, chunk classes), F-142 (not in this chunk, chunk overloading), F-145 (not in this chunk, chunk overloading), F-147 (not in this chunk, chunk overloading), F-394 (not in this chunk, chunk classes), F-400 (not in this chunk, chunk classes).
- Group of overlap O52, "The code generator at Any": same tests, R-889; with F-268 (in this chunk).
- Group of overlap O94, "R-340 and R-890": label and exit (R-340 with F-37, R-890 with F-315); with F-37 (not in this chunk, chunk sizes), F-373 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate cut
  - claim 2: role claim, fate stays
  - claim 3: role condition, serves 2, fate stays
  - claim 4: role mechanism, serves 5, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role condition, serves 1, fate move F-268
  - claim 7: role condition, serves 5, fate stays
  - claim 8: role requirement, serves 5, fate stays
  - claim 9: role requirement, serves 2, fate stays
  - claim 10: role evidence, serves 1, 2, 3, 5, fate stays, copies F-268
  - claim 11: role evidence, serves 2, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-315, "The code generator compiles a trait or object that extends a generic trait at `Any`, a ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-315 · split: keeps "the code generator: try, forbid and modifiers" (owner) · parts: "the compiled runtime: the class loader's instances" (1, 6) to F-18 · out: detail 4 · defects: R-890 (3); R-889 (6) · check: cites a thing that is gone.
- Now: F-315 · split: keeps "the code generator: try, forbid and modifiers" (owner) · parts: "the compiled runtime: the class loader's instances" (6) to F-268, copying 10 · cut: property 1 · defects: R-890 (3); no row named (6) · check: cites a thing that is gone · refreshed.
- Claims:
  - c1 · property · claim · the compiled runtime: the class loader's instances · The code generator compiles a trait or object that extends a generic trait at `Any`. → cut
  - c2 · property · claim · the code generator: try, forbid and modifiers · It compiles a `try` with a `forbid` clause: an unhandled listed exception is rethrown as a `ForbiddenException` chained to it. → stays
  - c3 · defect · condition of c2 · the code generator: try, forbid and modifiers · The `finally` clause does not run then (R-890). → stays; description to R-890
  - c4 · detail · mechanism of c5 · the code generator: try, forbid and modifiers · The guard of modifiers admits `test` and `override` (`CodeGen.java:3462-3465`, `fnDeclCompilableModifiers`). → stays
  - c5 · property · claim · the code generator: try, forbid and modifiers · A method declared `test` compiled and ran in one probe, and no test gates it. → stays
  - c6 · defect · condition of c1 · the compiled runtime: the class loader's instances · `Bottom`, `Self` or an abbreviated type as that static argument is refused; F-268 gives `Any` inside a tuple or an arrow. → moves to F-268
  - c7 · pointer · condition of c5 · the code generator: try, forbid and modifiers · The `override` modifier compiles (F-400). → stays
  - c8 · pointer · requirement of c5 · the code generator: try, forbid and modifiers · The library's `test stringifyChars` is emitted in F-34's measure, since varargs compile under the one library (F-390). → stays
  - c9 · pointer · requirement of c2 · the code generator: try, forbid and modifiers · F-34 gives what the code generator still refuses. → stays
  - c10 · tests · evidence of c1, c2, c3, c5 · the code generator: try, forbid and modifiers · Four tests. → stays; copied to F-268
  - c11 · pointer · evidence of c2 · the code generator: try, forbid and modifiers · Detail in `rung-codegen-walls` report and batch 25's review. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-315; a claim new at the base names its overlaps in its sentence.
- Checks: cites a thing that is gone or moved
- Shape: several subjects. Title: the code generator compiles a trait extending a generic trait at `Any`, a `try` with `forbid`, and the `test` modifier (c1, c2, c5); the first is F-268's.
- Note: c1 repeats F-268's c1, which states the same emission; its limit c6 goes to F-268, beside F-268's own tuple and arrow cases, not to F-18.
~~~

### F-140
- The map's line: F-140 · split: keeps "the checker: sizes" (owner F-67) · parts: "walk: sizes" (4, 8, 11) to F-20 · cut: plan 10 · defects: R-675 (6); R-527 (8); R-962 (9); no row named (11) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: C-sizes "the checker: sizes", owner F-67 (claims 1, 2, 3, 5, 6, 7, 9, 12); W-sizes "walk: sizes", owner F-20 (claims 4, 8, 11); S-sizes "the specification: sizes", owner F-176 (claims 10).
- A part goes to another entry: claims 4, 8, 11, subject "walk: sizes", owner F-20, to F-20 (not in this chunk, chunk sizes).
- Claims to move out of the entry, by kind: plan 10.
- Defect: claim 6, ledger row 675.
- Defect: claim 8, ledger row 527.
- Defect: claim 9, ledger row 962.
- Defect: claim 11, ledger row .
- Group of overlap O26, "Sizes as values and out of range": a size's range and its arithmetic (R-962, R-675, R-767); with F-74 (not in this chunk, chunk numerals), F-129 (not in this chunk, chunk sizes), F-146 (not in this chunk, chunk sizes), F-176 (not in this chunk, chunk sizes), F-222 (not in this chunk, chunk sizes), F-342 (in this chunk).
- Group of overlap O27, "Sizes at a where clause": the opening of where-clause variables and sizes in comprises (R-307); with F-121 (not in this chunk, chunk comprises), F-129 (not in this chunk, chunk sizes), F-146 (not in this chunk, chunk sizes), F-176 (not in this chunk, chunk sizes), F-181 (not in this chunk, chunk classes), F-222 (not in this chunk, chunk sizes), F-251 (not in this chunk, chunk comprises), F-270 (not in this chunk, chunk comprises), F-377 (not in this chunk, chunk comprises).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (not in this chunk, chunk numerals), F-73 (not in this chunk, chunk inference), F-74 (not in this chunk, chunk numerals), F-79 (in this chunk), F-118 (not in this chunk, chunk numerals), F-123 (not in this chunk, chunk numerals), F-131 (not in this chunk, chunk integers), F-262 (not in this chunk, chunk numerals), F-263 (not in this chunk, chunk integers), F-304 (not in this chunk, chunk numerals), F-326 (not in this chunk, chunk integers), F-339 (not in this chunk, chunk numerals), F-340 (not in this chunk, chunk numerals), F-341 (not in this chunk, chunk numerals), F-342 (in this chunk), F-345 (in this chunk), F-347 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-402 (not in this chunk, chunk numerals), F-407 (not in this chunk, chunk numerals).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role condition, fate stays
  - claim 4: role claim, fate move F-20
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: role evidence, fate stays
  - claim 8: role claim, fate move F-20
  - claim 9: role condition, fate stays
  - claim 10: role history, fate cut
  - claim 11: role claim, fate move F-20
  - claim 12: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-140, "A size beyond `NN32` or `ZZ32` is refused by the compiled checker when it is a literal"

- Claims:
  - c1 · property · the checker: size range · The checker refuses a literal or folded size outside its kind: 0 to 4294967295 for `nat`, `ZZ32`'s range for `int`.
  - c2 · pointer · · It builds P-40.
  - c3 · property · walk: size range · Walk refuses such a size at run time, where it binds it to a static parameter.
  - c4 · property · walk: size arithmetic · Walk reads and computes a size exactly: as a value, a `ZZ32` up to 2^31-1 and a `ZZ64` above.
  - c5 · property · the checker: size range · The checker types such a value `ZZ32` (P-173, F-342).
  - c6 · defect · the compiled runtime: class loader size checks · The class loader checks no size it computes: `next[\nat k\]()` answers 4294967296 at `k = 4294967295` (R-675; F-222).
  - c7 · tests · the checker: size range · Walk's reading by `NatBigSizeWalk`; the refusals by `XXXNatRangeChecker`, `XXXNatArithRangeChecker`, `NatRtBigSize` and five `XXX...Walk` tests, each passing because its program is refused.
  - c8 · defect · walk: size range · An array of a static size from 2^31 to 2^32-1 stops at its store's factory where no catch sees it (R-527).
  - c9 · defect · the compiled runtime: sizes at run time · A size of 2^31 or more read as a value raises an uncatchable `java.lang.Error` compiled, and is a `ZZ64` under walk, where P-173 makes it a `ZZ32` (R-962, contested).
  - c10 · plan · the specification: size range · No decision says where such a size is refused.
  - c11 · defect · walk: size range · Under walk a `ZZ32`-declared return passes such a size on as a `ZZ64`.
  - c12 · pointer · · Detail in `rung-size-range/REPORT.md`.
- Overlap:
  - c1: none found for the checker's range (searched `4294967295`, `XXXNatRangeChecker`).
  - c4: F-74 ("A size used as a value is a `ZZ32` up to 2^31-1 and a `ZZ64` above ... (F-140; R-962)"). Searched `row 962`.
  - c5: F-342 ("A `nat` or `int` parameter read as a value is a `ZZ32`"). Searched `read as a value`.
  - c6: F-146 ("The compiled class loader can make a size outside its kind's range ... (R-675)"), F-222 ("The compiled class loader checks no size it computes against its kind ... (R-675)"). Searched `row 675`.
  - c8: none found (searched `row 527`, `makeJavaArrayStore`).
  - c9: F-129 (R-962, the same error), F-74. Searched `row 962`.
- Checks: no finding. Scout: all tests found; R-527, R-675 agree, 962 CONTESTED and the entry says so.
- Shape: several subjects (the checker: size range; walk: size range and size arithmetic; the compiled runtime: class loader size checks). Title: the checker and walk refuse out-of-range sizes, walk reads sizes exactly; the body serves it, but c6 and c9 belong to F-146/F-222 and F-129.
~~~

### F-322
- The map's line: F-322 · rewritten in place: "the checker: the types of native helpers" (owner F-321) · defects: no row named (3) · refreshed (was split).
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: C-native "the checker: the types of native helpers", owner F-321 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 3, ledger row .
- Group of overlap O23, "Walk's native loader and own operations": the carriers, OWN_OPERATIONS and the private native objects; with F-299 (not in this chunk, chunk natives), F-303 (not in this chunk, chunk natives), F-310 (not in this chunk, chunk natives), F-328 (not in this chunk, chunk natives), F-330 (not in this chunk, chunk natives), F-332 (in this chunk), F-333 (not in this chunk, chunk natives), F-335 (not in this chunk, chunk runtime).
- Group of overlap O58, "The native helpers' typing": Java types read as the one library's; with F-298 (not in this chunk, chunk natives), F-308 (not in this chunk, chunk natives).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role condition, fate stays
  - claim 3: fate stays
  - claim 4: role requirement, fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
- Its claims, from claims-checker-4.md, word for word:

~~~
## F-322 "The compiled checker reads a helper's Java `String` parameter as the one library's `String`"

1. The checker reads a helper's Java `String` parameter as the one library's `String`. — *the checker: native helper typing*; kind: **property**; overlap: F-298 ("reads the Java types as the one library's"), compiler.md:123; checks: `NamingCzar.java:472` found (scout).
2. Walk refuses a helper parameter declared `String` at load, since a Java `String` cannot carry a string that is not flat (F-299). — *walk: native helper loader*; kind: **property**; overlap: F-299, interpreter.md:121; checks: sound (scout).
3. So the count and distance stages pass a binding that walk refuses. — *the checker: native helper typing*; kind: **defect** (no row); overlap: none found (searched "walk refuses"); checks: none.
4. The two readings differ, which bears on the design of the switch-over. — *the checker: native helper typing*; kind: **plan**.
5. Read in the code. — kind: **detail**.
6. Detail in `rung-string-natives` "Decisions" item 2 and a review. — kind: **pointer**.

- Shape: one subject (the checker: native helper typing), mostly a defect.
- Title: claim 1 with claim 3; the body serves it. Cited by none (scout).
~~~

### F-332
- The map's line: F-332 · stays as it is: "the library: I/O streams" (owner) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-io "the library: I/O streams", owner F-332 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Group of overlap O14, "Native exceptions and helper raises": a native's raise that a catch sees, LibraryNames, division by zero; with F-24 (not in this chunk, chunk natives), F-180 (not in this chunk, chunk natives), F-299 (not in this chunk, chunk natives), F-306 (not in this chunk, chunk natives), F-308 (not in this chunk, chunk natives), F-312 (not in this chunk, chunk natives), F-336 (not in this chunk, chunk natives), F-353 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers), F-396 (not in this chunk, chunk runtime).
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (not in this chunk, chunk natives), F-298 (not in this chunk, chunk natives), F-299 (not in this chunk, chunk natives), F-303 (not in this chunk, chunk natives), F-306 (not in this chunk, chunk natives), F-307 (not in this chunk, chunk natives), F-308 (not in this chunk, chunk natives), F-310 (not in this chunk, chunk natives), F-311 (not in this chunk, chunk natives), F-312 (not in this chunk, chunk natives), F-313 (not in this chunk, chunk integers), F-314 (not in this chunk, chunk natives), F-323 (not in this chunk, chunk natives), F-327 (not in this chunk, chunk natives), F-328 (not in this chunk, chunk natives), F-330 (not in this chunk, chunk natives), F-333 (not in this chunk, chunk natives), F-335 (not in this chunk, chunk runtime).
- Group of overlap O23, "Walk's native loader and own operations": the carriers, OWN_OPERATIONS and the private native objects; with F-299 (not in this chunk, chunk natives), F-303 (not in this chunk, chunk natives), F-310 (not in this chunk, chunk natives), F-322 (in this chunk), F-328 (not in this chunk, chunk natives), F-330 (not in this chunk, chunk natives), F-333 (not in this chunk, chunk natives), F-335 (not in this chunk, chunk runtime).
- Group of overlap O62, "I/O streams": FileWriteStream, FileNotFoundException; with F-330 (not in this chunk, chunk natives).
- Sent here by the map: the whole of F-330 (not in this chunk, chunk natives), merged into it.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role claim, fate stays
  - claim 7: role claim, fate stays
  - claim 8: role condition, serves 7, fate stays
  - claim 9: role evidence, serves 1, 7, fate stays
  - claim 10: role evidence, serves 1, 6, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-332, "Walk carries `FortressLibrary`'s `JavaBufferedReader` in a Java `FortressBufferedReader` ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-5.md): F-332 · split: keeps "the library: I/O streams" (owner) · parts: "walk: loading native helpers and its own operations" (2) to F-299.
- Now: F-332 · stays as it is: "the library: I/O streams" (owner) · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: I/O streams · `JavaBufferedReader`'s eight methods and two factories are natives on `nativeHelpers/fileOps`. → stays
  - c2 · property · mechanism of c1 · the library: I/O streams · Walk's loader carries the trait through `FortressBuiltin`'s private native object `JavaBufferedReaderObject`. → stays
  - c3 · property · condition of c1 · the library: I/O streams · `File` and `Reader` are plain components, each object holding its Java-backed value in the field `under`. → stays
  - c4 · property · condition of c1 · the library: I/O streams · `uncheckedReadChar` answers -1 at the end by the reader's `eof`, since `jbrRead` answers 0 there. → stays
  - c5 · property · claim · the library: I/O streams · `FileWriteStream`'s write of a non-flat string makes one write and no flush, where `Writer`'s flushes after it. → stays
  - c6 · choice · claim · the library: I/O streams · The rung's judge chose that difference to keep the file stream's buffering (climb batch 28, rung R). → stays
  - c7 · property · claim · the library: I/O streams · A missing file raises `FileNotFoundException` and a read after `consume` raises `IOFailure`, and a `catch` sees each on both paths. → stays
  - c8 · pointer · condition of c7 · the library: I/O streams · A compiled helper's raise builds the library's exception (F-336); F-299 counts the bindings. → stays
  - c9 · tests · evidence of c1, c7 · the library: I/O streams · `NativeHelperReaderWalk`, `NativeHelperFamilyReaderCompiled`, `FileOpsRaiseCaughtCompiled`. → stays
  - c10 · pointer · evidence of c1, c6 · the library: I/O streams · Detail in `rung-io-reader/REPORT.md` and `JUDGE.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-5.md`, F-332; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: walk carries `JavaBufferedReader` in a Java reader, and the streams are plain Fortress objects (c1); the body serves it.
~~~

