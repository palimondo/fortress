<!-- The plan of the re-sort's chunk "arrays" (28 entries of FACTS) for the night of 2026-12-04, from the sorting map of 2026-12-02: its receiver and giver outside the chunk by hand, under the night's rule that a part crossing chunks is written only by the chunk that holds its receiver, then the map's lines for each entry by map-lines.py; the clarity workflow's re-sort mode reads it (tools/record-clarity/resort.md). -->

# The plan of the chunk "arrays"

The chunk is the sorting map's "Arrays, generators, ranges and strings" (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), 28 entries, eighth in the map's order of application. Tonight the chunks run side by side, so no other chunk's run has written a part into this chunk or into its receiver, and none will: each part that crosses chunks is written once, by the chunk that holds the receiver (`explorations/coordinator/overnight-2026-12-04/briefs/P01-chunk-plans.md`, "The problem"). This rule replaces `resort.md`'s "Entries outside the chunk" for a receiver: the writer writes no entry outside the chunk.

Since the map's base, `274357bd3`, a word diff of each entry's line finds that F-81, F-82, F-89, F-93, F-119, F-151, F-156, F-159, F-230, F-249, F-264, F-284 and F-317 did not change, and that the others changed only in their row citations, `row N` written `R-N` now, but for one, where the ledger split a row (one defect per row) and the entry now names the new row:

- F-92: R-511 is now R-511 (a generic call over mixed widths through a varargs parameter `T...`) and R-1211 (through a tuple parameter `(T, T)`, and a lone `T` over tuples of mixed widths), by `c02903809`; the entry now cites "(R-1211)" where the map's line and claim 3 have R-511. R-1211 is the row of the pair order's refusal, `(1,2) < (1,2.5)`, which `tests/TupleOrderMixedRefused.fss` asserts; cite R-1211, not R-511.

No entry changed in its claims. No row that another entry of the chunk cites was split since the base. The giver F-421 did not change; the receiver F-131 changed only in its row citation (R-436).

## Receivers: entries outside the chunk that take a claim from it

Do not write this entry, and keep the claim named below in the giver, in its new line, as it stands; the applier cuts it from the giver once the receiver's chunk has landed. In `proposals.md`, give the claim's place as "stays in F-90 until the chunk integers lands, then F-131". The map gives the claim's test as copied: the giver keeps it in any case.

- F-131, the owner of "the library: the flat number types" (chunk integers), takes F-90's claim 8, copying claim 10: "`QQ`'s `ceiling` and `truncate` raise `DivisionByZero` at +∞, −∞ and 0/0, P-54's present rule; P-54's later change, after the switch-over, is still to build." Its test, from claim 10: "`tests/NumberOrderListDeclarations.fss` check[s] the ... `QQ` part". Against the order. F-131 does not state it today. The map cuts the claim's second half, "its later change is P-54's to state, and is cut here": P-54 states the change after the switch-over and R-795 holds it; the checks of 2026-11-24 flagged that half's status words, "still to build", as cut words ("false today", `claims-checker-2.md`, F-90). The writer may make that cut now, since it moves nothing: keep the first half and its test in F-90 until the cut of the move. No other entry points to F-90.

## Givers: entries outside the chunk that send a claim to it

Add the claim to the taking entry from the giver's text below (the giver's line at the base, unchanged since); the giver keeps it until its own chunk lands, and its applier cuts it then.

- F-421, of the chunk natives ("the library: integer division and division by zero", owner F-312), sends its claim 1, subject "the library: order on tuples and comparison values", to F-92, copying claims 7 to 9: "`CMP` agrees with `<`, `LEXICO` at `Unordered` follows the specification's table (a total comparison gives itself, `EqualTo` gives `Unordered`)", which the opening of F-421 gives as "The one library's `CMP` [and] `LEXICO` ... follow the specification." The copies, as F-421's text holds them: the specification's section for this claim, `Specification/advanced-lib/comparison.tex`, "Top-level Total Comparison Values" (the section on division in `opr-overview.tex` and the source `Integral` are claim 2's); the source `Library/FortressLibrary.fss` (the comparison values' `LEXICO` and `CMP` near lines 139 to 180, read 2026-12-04); the test that is this claim's own, `tests/LexicoUnorderedWalk.fss`; and the detail, `compile-ladder/rung-library-numbers-comparisons/REPORT.md`, "What changed and why, row by row" (its `SKEPTIC.md` is for `DIVMOD`'s body, claim 3's). With it F-92's subject becomes "the library: order on tuples and comparison values"; its claim 5 ("Unordered deciding elements give `false`, or `Unordered` for `CMP`") is the overlap that the map's claims file names, so the two join without a repeat. No entry points to F-421.

## The subject without an entry

The map lists "the library: AnyList and List" in this chunk's subjects with no owner and no home entry: its only claims are F-243's claims 3 and 5 (chunk inference), and `map.json`'s `cross_chunk_parts` moves them nowhere. The chunk inference settles them in its own run; its pilot's assessment (`explorations/coordinator/resort-pilot-2026-12-03/evidence/inference/assessment.md`, not committed on 2026-12-04) found claim 5 a repeat of F-255's, claim 3's first half F-251's, and its second half, the choice that R-799 holds, bound for a new entry or for F-251. Write no new entry for this subject here.

## Points of the map's section 8, and of today's checks, for this chunk

The assessor settles each by a bounded read before the writer rewords the claim (`MAP.md`, section 8; `resort.md`, "The assessor's part"):

- F-90: status words were cut and a `#stopped` rule made true, but which entry held which word is not given (checker-2). The checks of 2026-11-24 found its "(F-53, which lists the five)" a pointer to a thing that is gone: F-53 lists no five today (it names fourteen components); its claim 9 stays, with the pointer mended.
- F-84: its citation `research/extracts/ParkPOPL2019.txt:437-438` was not checked.
- F-93: whether its design is a worker's choice or the coordinator's; the map's check finds it "beyond its support".
- F-230, claims 4 and 5: a key repeated with the same value throws, where the specification names only a different value; whether this is a departure is open.
- F-151, claim 5: a plan, "no run measures what keeps a scalar `T` apart from `String`", that no other entry holds; the map keeps it as the limit of claim 4's evidence.
- F-159, claim 7: walk's present load check has not been run on the pair, and no later entry settles it. F-159 merges into F-229.
- Rows that no other entry names: F-152, claims 3 to 6; F-157, claims 4 and 5; F-279, claims 3 and 4. The map sends each description to its row and leaves the row's number in the entry.
- No row named: F-91, claim 4 (`(:)`'s five cutting methods fail, P-56), and F-156, claim 1 (the map's lines, "no row named").
- Today's checks: F-156 cites a thing that is gone; F-276's ledger row's status disagrees with the entry.
- F-170 (claims file `claims-spec.md`): no source read the behavioural claims of the chunk `spec` against the tree on 2026-11-24; "sound as checked" means only that the cited items exist.
- For information: F-92's claims file of 2026-11-24 proposed a sentence in the skill's `revival-changes.md` and F-92's leaving FACTS; the map keeps F-92, as the owner of its subject, rewritten in place.

## The entries

F-81, F-82, F-83, F-84, F-89, F-90, F-91, F-92, F-93, F-276, F-278, F-119, F-133, F-230, F-249, F-151, F-152, F-154, F-156, F-157, F-158, F-159, F-229, F-264, F-279, F-284, F-317, F-170.

## The sorting map's lines for these entries

Data from the sorting map, ../../sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-81
- The map's line: F-81 · rewritten in place: "the library: declarations on the meet, and the Index bound" (owner) · cut: history 5, 6 · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-meets "the library: declarations on the meet, and the Index bound", owner F-81 (claims 1, 3, 5, 6, 8); C-over "the checker: the overloading rules", owner F-75 (claims 2); L-strings "the library: strings and their concatenation", owner F-83 (claims 4); L-reduce "the library: reductions, their identities and static arguments", owner F-59 (claims 7).
- Claims to move out of the entry, by kind: history 5, 6.
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (not in this chunk, chunk inference), F-60 (not in this chunk, chunk inference), F-85 (not in this chunk, chunk inference), F-144 (not in this chunk, chunk inference), F-159 (in this chunk), F-220 (not in this chunk, chunk inference), F-221 (not in this chunk, chunk inference), F-228 (not in this chunk, chunk inference), F-229 (in this chunk), F-264 (in this chunk), F-285 (not in this chunk, chunk inference), F-364 (not in this chunk, chunk inference).
- Group of overlap O40, "Library meets and the full check of operators": every operator checked, the 191 errors split, Index; with F-82 (in this chunk), F-245 (not in this chunk, chunk overloading), F-259 (not in this chunk, chunk numerals), F-276 (in this chunk), F-277 (not in this chunk, chunk overloading), F-278 (in this chunk), F-281 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role requirement, fate stays
  - claim 4: fate stays
  - claim 5: role history, fate cut
  - claim 6: role history, fate cut
  - claim 7: fate stays
  - claim 8: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-81 "In the interpreter's library, every Meet Rule pair inside one type ... has a declaration on its meet"

Claims:
1. In the interpreter's library every Meet Rule pair inside one type that the checker checks has a declaration on its meet. *the library: meets* | property
2. The checker checks every operator (F-281). *the checker: overloading rules* | pointer
3. `String`'s juxtaposition is three top-level operators, since functional methods with `self` at different positions have no meet. *the library: strings* | property
4. `String`'s `||`, `|||`, `//`, `///` are three top-level operators each too (F-276). *the library: strings* | pointer
5. `Indexed`'s three subscripts were invalid in 17 types, valid since the index bound (F-278). *the library: meets* | history (pointer F-245)
6. The rung also set declared types to what bodies answer. *the library: meets* | history
7. `__bigOperator2`'s fused branch casts to `O0` (F-85). *the library: generators and reductions* | pointer
8. `LibraryMeetDeclarations.fss`, and the distance stage. *the library: meets* | tests

Overlap:
- 1: F-82 (ranges' meets), F-245, F-281. Searched "LibraryMeetDeclarations", "meet".
- 3: F-276 ("as juxtaposition's are"). Searched "juxtaposition".

Checks: test found (S2). No SC finding.

Shape: one subject (the library: meets), much of it pointers and history. Title: every pair has a meet; the body serves it in part.
~~~

### F-82
- The map's line: F-82 · split: keeps "the library: declarations on the meet, and the Index bound" (owner F-81) · parts: "the library: ranges" (4) to F-133, copying 5 · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: L-meets "the library: declarations on the meet, and the Index bound", owner F-81 (claims 1, 2, 3); L-ranges "the library: ranges", owner F-133 (claims 4, 5).
- A part goes to another entry: claim 4, subject "the library: ranges", owner F-133, to F-133 (in this chunk).
- Group of overlap O40, "Library meets and the full check of operators": every operator checked, the 191 errors split, Index; with F-81 (in this chunk), F-245 (not in this chunk, chunk overloading), F-259 (not in this chunk, chunk numerals), F-276 (in this chunk), F-277 (not in this chunk, chunk overloading), F-278 (in this chunk), F-281 (not in this chunk, chunk overloading).
- Group of overlap O44, "Ranges": the range kinds over ZZ32, narrowToRange, strided ranges; with F-44 (not in this chunk, chunk comprises), F-89 (in this chunk), F-90 (in this chunk), F-91 (in this chunk), F-129 (not in this chunk, chunk sizes), F-155 (not in this chunk, chunk overloading), F-252 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role claim, fate move F-133
  - claim 5: role evidence, serves 1, 4, fate stays, copies F-133
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-82, "In the interpreter's library, the range types declare a method on the meet for each of ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-2.md): F-82 · split: keeps "the library: ranges" (owner F-133) · parts: "the library: declarations on the meet, and the Index bound" (1) to F-81 · defects: R-603 (4).
- Now: F-82 · split: keeps "the library: declarations on the meet, and the Index bound" (owner F-81) · parts: "the library: ranges" (4) to F-133, copying 5 · refreshed.
- Claims:
  - c1 · property · claim · the library: declarations on the meet, and the Index bound · The range types declare a method on the meet for each Meet Rule pair that the checker checks, and their declared types match their bodies. → stays
  - c2 · property · condition of c1 · the library: declarations on the meet, and the Index bound · Among the meets are `CAP` at each rank and `FullRange`'s abstract `IN`, so a numeral `IN` a `#` or `:` range type-checks. → stays
  - c3 · pointer · condition of c1 · the library: declarations on the meet, and the Index bound · `Indexed`'s subscripts need no meet since the index bound (F-278). → stays
  - c4 · property (on 2026-11-24 defect) · claim · the library: ranges · The full sequential ranges' `map` answers a `SimpleMappedSeqIndexed`, whose `reverse` is a `SimpleMappedIndexed` over the range's reverse, so `seq(0:6:2).map(fn x => x + 1).reverse.asString` prints `mapped(7,5,3,1)`. → moves to F-133
  - c5 · tests · evidence of c1, c4 · the library: ranges · `RangeDeclarations.fss` pins that string and gates the meets. → stays; copied to F-133
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-2.md`, F-82; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the range types' meets (c1); c2 and c3 are its conditions, and c4, the mapped range's reverse, is a claim on ranges.
- Note: at the base c4 states a property, not R-603's defect (R-603 is fixed), and c2's fixed row is gone. With c2 a condition of the title's claim, the entry's home is the title's subject, "the library: declarations on the meet", and the ranges' claim moves to F-133; on 2026-11-24 it was the reverse.
~~~

### F-83
- The map's line: F-83 · rewritten in place: "the library: strings and their concatenation" (owner) · defects: R-609 (7) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-strings "the library: strings and their concatenation", owner F-83 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 7, ledger row 609.
- Group of overlap O45, "Repairs in forms the library uses": one rung's repairs; with F-84 (in this chunk), F-85 (not in this chunk, chunk inference).
- Group of overlap O56, "The export check and abstract members": the rule, R-834, R-839, R-842, the abstract members counted; with F-63 (not in this chunk, chunk export), F-281 (not in this chunk, chunk overloading), F-282 (not in this chunk, chunk export), F-286 (not in this chunk, chunk export), F-287 (not in this chunk, chunk export), F-288 (not in this chunk, chunk export), F-294 (not in this chunk, chunk export), F-297 (not in this chunk, chunk export).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role claim, fate stays
  - claim 7: role claim, fate stays
  - claim 8: role evidence, serves 6, 7, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-83, "In the interpreter's library, the string components `String.fss` and `FlatString.fss` ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-2.md): F-83 · rewritten in place: "the library: strings and their concatenation" (owner) · defects: R-607 (6); R-609 (7).
- Now: F-83 · rewritten in place: "the library: strings and their concatenation" (owner) · defects: R-609 (7) · refreshed.
- Claims:
  - c1 · property · claim · the library: strings and their concatenation · `String.fss` and `FlatString.fss` hold no site of the distance. → stays
  - c2 · choice · claim · the library: strings and their concatenation · The rung's repairs are in forms that the library already uses. → stays
  - c3 · property · condition of c1 · the library: strings and their concatenation · The trait `String` is declared in `FortressLibrary`, not in `String.fss`. → stays
  - c4 · pointer · condition of c1 · the library: strings and their concatenation · `String`'s api matches its component (F-286). → stays
  - c5 · property · claim · the library: strings and their concatenation · `FlatString`'s api declares its component's header and no `opr ||(a:FlatString, self)` (F-259). → stays
  - c6 · property (on 2026-11-24 defect) · claim · the library: strings and their concatenation · `FlatString.rangeContains` finds the character at any index of the range, and `CatString`'s `rangeContains` and `SubString`'s `IN` answer through it. → stays
  - c7 · defect · claim · the library: strings and their concatenation · An implicit strided subscript `[:b:c]` is completed from the right end: `"abcdef"[:3:2]` is `bd` (R-609). → stays; description to R-609
  - c8 · tests · evidence of c6, c7 · the library: strings and their concatenation · `StringPieces.fss` asserts that `rangeContains` and `IN` answer `true` where only a later occurrence is in the range; `XXXSubscriptImplicitStridedRange.fss` holds the specification's answer to c7. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-2.md`, F-83; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the string components hold no site of the distance and their repairs are in the library's forms (c1, c2); the body serves it.
- Note: c6 is a property at the base (R-607 is fixed).
~~~

### F-84
- The map's line: F-84 · rewritten in place: "the library: result-only type parameters" (owner) · cut: history 2 · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: L-resultonly "the library: result-only type parameters", owner F-84 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Claims to move out of the entry, by kind: history 2.
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (not in this chunk, chunk inference), F-55 (not in this chunk, chunk inference), F-73 (not in this chunk, chunk inference), F-76 (not in this chunk, chunk overloading), F-78 (not in this chunk, chunk inference), F-92 (in this chunk), F-136 (not in this chunk, chunk sizes), F-137 (not in this chunk, chunk inference), F-138 (not in this chunk, chunk integers), F-141 (not in this chunk, chunk inference), F-143 (not in this chunk, chunk inference), F-173 (not in this chunk, chunk inference), F-271 (not in this chunk, chunk inference), F-273 (not in this chunk, chunk inference).
- Group of overlap O45, "Repairs in forms the library uses": one rung's repairs; with F-83 (in this chunk), F-85 (not in this chunk, chunk inference).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role history, fate cut
  - claim 3: role mechanism, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role condition, fate stays
  - claim 8: fate stays
  - claim 9: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-84 "In the interpreter's library, the result-only type parameters of `fail`, `builtinPrimitive` and ... are unbounded"

Claims:
1. The result-only type parameters of `fail`, `builtinPrimitive` and `BIG <|[\T\]|>` are unbounded, as the team declared them. *the library: result-only parameters* | property
2. The same rung repaired 25 of the checker's 60 one-off sites, in forms the library already uses. *the library: number and order repairs* | history
3. P-48 gives a result-only parameter the intersection of its bounds, narrowed by the expected type, so where `()` is expected it is `()`. *the checker: static-argument inference* | property
4. `MatchFailure` is an unchecked exception (R-590). *the library: exceptions* | property (R-590 fixed)
5. The sites it left have rows. *the library: number and order repairs* | pointer
6. F-263 holds the powers' types, F-255 `List`'s ordering. *the library: number and order repairs* | pointer
7. The compiler's prelude has instead `fail(s: String): Zilch`, put there in `0886e9654` (2011). *the compiled runtime: prelude* | history
8. That form is not carried into the one library, since `Bottom` is inexpressible in a program by the team's later word, and walk cannot evaluate `Zilch`. *the library: result-only parameters* | choice
9. `NumberOrderListDeclarations.fss`. *the library: number and order repairs* | tests

Overlap:
- 1, 3: F-78 (the intersection of bounds), F-141, F-271, F-173. Searched "P-48", "result-only".
- 4: none found. Searched "MatchFailure", "R-590".
- 8: none found. Searched "Zilch".

Checks: `CompilerLibrary.fsi:33`, commit `0886e9654`, `FortressLibrary.fsi:1264` agree; R-590 FIXED, agrees; `ParkPOPL2019.txt:437-438` not checked (S2). No SC finding.

Shape: several subjects (the library: result-only parameters; the library: number and order repairs; the compiled runtime: prelude). Title: two claims joined by "and the same rung", a batch's origin; the body serves both in part.
~~~

### F-89
- The map's line: F-89 · stays as it is: "the library: ranges" (owner F-133).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-ranges "the library: ranges", owner F-133 (claims 1, 2, 3, 4).
- Group of overlap O44, "Ranges": the range kinds over ZZ32, narrowToRange, strided ranges; with F-44 (not in this chunk, chunk comprises), F-82 (in this chunk), F-90 (in this chunk), F-91 (in this chunk), F-129 (not in this chunk, chunk sizes), F-155 (not in this chunk, chunk overloading), F-252 (not in this chunk, chunk overloading).
- Group of overlap O83, "Tuples": tuple bindings, tuple parameters, arrays of rank 2 and 3 (R-1054, R-1056); with F-58 (not in this chunk, chunk runtime), F-91 (in this chunk), F-291 (not in this chunk, chunk overloading), F-369 (not in this chunk, chunk classes), F-378 (not in this chunk, chunk classes), F-393 (not in this chunk, chunk classes), F-398 (not in this chunk, chunk classes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-89 "The one library's ranges of rank 2 and 3 have bounded kinds"

Claims:
1. The ranges of rank 2 and 3 have bounded kinds: `BoundedRange2D` and `BoundedRange3D` are meets, and the left, right and full kinds extend them. *the library: ranges* | property
2. The generic range traits declare `CMP`, `FORWARD_CMP` and the compact kinds' size abstract, and the `ZZ32` kinds of rank 1 to 3 define them. *the library: ranges* | property
3. `#0`, `#(0,n)` and `#(0,n,m)` are empty. *the library: ranges* | property
4. `RangeKindBodies.fss`. *the library: ranges* | tests

Overlap:
- 1 to 3: F-82 points here for the ranks' kinds. Searched "BoundedRange2D", "#(0,n)", "RangeKindBodies".

Checks: test found (S2). No SC finding.

Shape: one subject (the library: ranges). Title: bounded kinds, comparisons, empty `#(0,n)`; the body serves it.
~~~

### F-90
- The map's line: F-90 · split: keeps "the library: the array element bound and algebra" (owner F-151) · parts: "the library: ranges" (6) to F-133, copying 9, 10; "the library: strings and their concatenation" (7) to F-83, copying 10; "the library: the flat number types" (8) to F-131, copying 10 · defects: R-661 (6) · check: false today, cites a thing that is gone · refreshed (was rewritten).
- Shape: several subjects. Disposition: split.
- Subjects of its claims: L-bound "the library: the array element bound and algebra", owner F-151 (claims 1, 2, 3, 4, 5, 9, 10); L-ranges "the library: ranges", owner F-133 (claims 6); L-strings "the library: strings and their concatenation", owner F-83 (claims 7); L-flat "the library: the flat number types", owner F-131 (claims 8).
- A part goes to another entry: claim 6, subject "the library: ranges", owner F-133, to F-133 (in this chunk).
- A part goes to another entry: claim 7, subject "the library: strings and their concatenation", owner F-83, to F-83 (in this chunk).
- A part goes to another entry: claim 8, subject "the library: the flat number types", owner F-131, to F-131 (not in this chunk, chunk integers).
- Defect: claim 6, ledger row 661.
- Today's checks: cites a thing that is gone or moved; false today.
- Group of overlap O44, "Ranges": the range kinds over ZZ32, narrowToRange, strided ranges; with F-44 (not in this chunk, chunk comprises), F-82 (in this chunk), F-89 (in this chunk), F-91 (in this chunk), F-129 (not in this chunk, chunk sizes), F-155 (not in this chunk, chunk overloading), F-252 (not in this chunk, chunk overloading).
- Group of overlap O47, "Closed traits and the element bound": the normal form's expansion and Number's case (R-686, R-687, R-688, R-689, R-690); with F-94 (not in this chunk, chunk comprises), F-151 (in this chunk), F-227 (not in this chunk, chunk comprises), F-229 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role claim, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role claim, fate move F-133
  - claim 7: role claim, fate move F-83
  - claim 8: role claim, fate move F-131
  - claim 9: role evidence, serves 2, 3, 4, 5, 6, fate stays, copies F-133
  - claim 10: role evidence, serves 2, 3, 4, 5, 6, 7, 8, fate stays, copies F-133, F-83, F-131
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-90, "In the interpreter's library, several array and matrix declarations and `SUFFIX_SUM` are ..."

- Base: unchanged since 2026-11-24; one of the seven that the map kept whole across subjects. On 2026-11-24 (claims-checker-2.md): F-90 · rewritten in place: "the library: the array element bound and algebra" (owner F-151) · out: history 7; plan 8 · defects: R-661 (6) · check: false today, cites a thing that is gone.
- Now: F-90 · split: keeps "the library: the array element bound and algebra" (owner F-151) · parts: "the library: ranges" (6) to F-133, copying 9, 10; "the library: strings and their concatenation" (7) to F-83, copying 10; "the library: the flat number types" (8) to F-131, copying 10 · defects: R-661 (6) · check: false today, cites a thing that is gone · refreshed (was rewritten).
- Claims:
  - c1 · pointer · claim · the library: the array element bound and algebra · `__DefaultVector`, `__DefaultMatrix` and `TransposedMatrix` declare the array family's bound, which F-151 owns. → stays
  - c2 · property · claim · the library: the array element bound and algebra · `__immutableFactory1` answers an `ImmutableArray1`, its 0-based branch cast (F-264). → stays
  - c3 · property · claim · the library: the array element bound and algebra · `__ImmutableSubArray1` has no `put`. → stays
  - c4 · property · claim · the library: the array element bound and algebra · `Matrix`'s `mul` writes its two parallel calls as a `do … also do … end` block. → stays
  - c5 · property · claim · the library: the array element bound and algebra · `TransposedMatrix`'s `add`, `subtract`, `negate` call `Matrix`'s operators. → stays
  - c6 · defect · claim · the library: ranges · `SUFFIX_SUM` loops over `seq((0 # (|x| - 1)).reverse)`, since the checker refuses `seq(a:b:c)` on a strided range (R-661). → moves to F-133; description to R-661
  - c7 · property (on 2026-11-24 history) · claim · the library: strings and their concatenation · `String`'s `left` and `right` answer `Just(c)` (P-53). → moves to F-83
  - c8 · property (on 2026-11-24 plan) · claim · the library: the flat number types · `QQ`'s `ceiling` and `truncate` raise `DivisionByZero` at +∞, −∞ and 0/0, P-54's present rule; its later change is P-54's to state, and is cut here. → moves to F-131
  - c9 · pointer · evidence of c2, c3, c4, c5, c6 · the library: the array element bound and algebra · The distance shows the checker accepts these declarations (F-53). → stays; copied to F-133
  - c10 · tests · evidence of c2, c3, c4, c5, c6, c7, c8 · the library: the array element bound and algebra · Under walk `TransposedMatrixAndFreeze.fss` checks c2 to c5 and `IntegerOrderNumerals.fss` c6; no test covers the bound; `StringPieces.fss` and `NumberOrderListDeclarations.fss` check c7 and c8. → stays; copied to F-133, F-83, F-131
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-2.md`, F-90; a claim new at the base names its overlaps in its sentence.
- Checks: false today; cites a thing that is gone or moved
- Shape: several subjects. Title: several array and matrix declarations and `SUFFIX_SUM` are written so that the checker accepts them (c1 to c6); c7 and c8 are other declarations of the same change.
- Verdict on the seven: split. What unites c1 to c8 is the batch that wrote them, not one subject. The array and matrix declarations (c1 to c5) stay on "the library: the array element bound and algebra", beside F-151; `SUFFIX_SUM`'s loop, which rests on a strided range being no generator (c6, R-661), moves to F-133 (ranges); `String`'s `left` and `right` (c7) to F-83 (strings); `QQ`'s `ceiling` and `truncate` at infinities (c8) to F-131 (the flat number types), its plan half cut. Each part takes its own test.
~~~

### F-91
- The map's line: F-91 · rewritten in place: "the library: ranges" (owner F-133) · defects: R-416 (2); no row named (4) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-ranges "the library: ranges", owner F-133 (claims 1, 2, 3, 4, 5).
- Defect: claim 2, ledger row 416.
- Defect: claim 4, ledger row .
- Group of overlap O11, "Walk's R-416": walk refuses two instantiations of one trait (R-416); with F-44 (not in this chunk, chunk comprises), F-48 (not in this chunk, chunk comprises), F-129 (not in this chunk, chunk sizes), F-155 (not in this chunk, chunk overloading), F-167 (not in this chunk, chunk comprises), F-252 (not in this chunk, chunk overloading).
- Group of overlap O44, "Ranges": the range kinds over ZZ32, narrowToRange, strided ranges; with F-44 (not in this chunk, chunk comprises), F-82 (in this chunk), F-89 (in this chunk), F-90 (in this chunk), F-129 (not in this chunk, chunk sizes), F-155 (not in this chunk, chunk overloading), F-252 (not in this chunk, chunk overloading).
- Group of overlap O83, "Tuples": tuple bindings, tuple parameters, arrays of rank 2 and 3 (R-1054, R-1056); with F-58 (not in this chunk, chunk runtime), F-89 (in this chunk), F-291 (not in this chunk, chunk overloading), F-369 (not in this chunk, chunk classes), F-378 (not in this chunk, chunk classes), F-393 (not in this chunk, chunk classes), F-398 (not in this chunk, chunk classes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role requirement, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-91 "The one library's `narrowToRange` and its bounds check are declared at the range kinds over `ZZ32`"

Claims:
1. `narrowToRange` and its bounds check are declared at the range kinds over `ZZ32` of rank 1 to 3, each with the meet with an `OpenRange` that the checker requires. *the library: ranges* | property
2. The checks are named by rank, since walk refuses overloads of one name over two instantiations of `Range` (R-416). *walk: exclusion rule* | defect (R-416)
3. At rank 2 and 3 the check and the arrays' range subscripts build P-52. *the library: ranges* | pointer
4. `(:)`'s five cutting methods fail (P-56). *the library: ranges* | defect (pointer P-56)
5. `RangeNarrowKinds.fss`. *the library: ranges* | tests

Overlap:
- 2: F-44, F-129, F-155, F-252 (R-416). Searched "R-416".
- 1, 4: none found. Searched "narrowToRange", "checkSelection", "P-56".

Checks: test found; R-416 NEGATIVE-VERIFIED, agrees (S2). No SC finding.

Shape: one subject (the library: ranges), with walk's R-416 as the reason. Title: declared at the `ZZ32` kinds; the body serves it.
~~~

### F-92
- The map's line: F-92 · rewritten in place: "the library: order on tuples and comparison values" (owner) · defects: R-511 (3) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-tuples "the library: order on tuples and comparison values", owner F-92 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 3, ledger row 511.
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (not in this chunk, chunk inference), F-55 (not in this chunk, chunk inference), F-73 (not in this chunk, chunk inference), F-76 (not in this chunk, chunk overloading), F-78 (not in this chunk, chunk inference), F-84 (in this chunk), F-136 (not in this chunk, chunk sizes), F-137 (not in this chunk, chunk inference), F-138 (not in this chunk, chunk integers), F-141 (not in this chunk, chunk inference), F-143 (not in this chunk, chunk inference), F-173 (not in this chunk, chunk inference), F-271 (not in this chunk, chunk inference), F-273 (not in this chunk, chunk inference).
- Group of overlap O102, "Integer division pairs and comparison values": `DIVREM`, `DIVMOD`, `REM`, `MOD` and `DIV` at a zero divisor; `CMP` and `LEXICO`; `Maybe`; with F-421 (not in this chunk, chunk natives), F-312 (not in this chunk, chunk natives), F-306 (not in this chunk, chunk natives), F-21 (not in this chunk, chunk comprises).
- Sent here by the map: claim 1 of F-421 (not in this chunk, chunk natives), subject "the library: order on tuples and comparison values", owner F-92.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role condition, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-92 "The one library's order operators on pairs and triples bound each element by `StandardPartialOrder`"

Claims:
1. The order operators on pairs and triples bound each element by `StandardPartialOrder`, so walk refuses at the call a tuple with an element of another type. *the library: tuple orders* | property
2. It refuses also where earlier elements decide, as `(1,()) < (2,())`. *the library: tuple orders* | property
3. Numbers of two run-time types at one position are refused, walk taking their join (R-511). *walk: static-argument inference* | defect (R-511)
4. Operands declared with one type convert and compare. *the library: tuple orders* | property
5. Unordered deciding elements give `false`, or `Unordered` for `CMP`. *the library: tuple orders* | property
6. `TupleOrder*`. *the library: tuple orders* | tests

Overlap:
- 1: F-168 (`StandardPartialOrder` in the number chapters, another point). Searched "StandardPartialOrder", "TupleOrder".
- 3: F-137 (R-511, mixed widths at a tuple parameter). Searched "R-511".
- 5: F-319 (a comparison at NaN answers `false`). Searched "Unordered".

Checks: tests found; R-511 NEGATIVE-VERIFIED, agrees (S2). The skill's `revival-changes.md` already states the rule and R-511; a sentence is to be added there and F-92 then leaves FACTS (SC, skill sentences, from the writer of checker-2).

Shape: one subject (the library: tuple orders). Title: elements bounded by `StandardPartialOrder`; the body serves it.

---
~~~

### F-93
- The map's line: F-93 · rewritten in place: "the library: generators and their sizes" (owner) · check: beyond its support.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-gens "the library: generators and their sizes", owner F-93 (claims 1, 2, 3, 4, 5, 6).
- Today's checks: beyond its support.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-93 "A generator's size is a counted default on `Generator`"

1. `Generator` gives a generator's size as a counted default, and a type with its own `|self|` keeps it. — *the library: generators and sizes*; kind: **property**; overlap: none found (searched `GeneratorSize`, "counted default", `SimpleIndexValuePairs`); checks: stale: stated as established, where PLAN gives it as a worker's choice (beyond its support).
2. The relational predicate reads neither a size nor an index. — *the library: generators and sizes*; kind: **property**; overlap: F-44 names relational predicates, on `ANDCOND` fusion, not on sizes; checks: sound (scout).
3. `Indexed`'s default index-value pairs keep the indexed value's own indices. — *the library: generators and sizes*; kind: **property**; overlap: none found (searched "index-value", `IndexValuePairsDefault`); checks: sound (scout).
4. Two answers differ from the team's library: `increasing((0#4).reverse)` fails, and the pairs of a value indexed from 5 start at 5. — *the library: generators and sizes*; kind: **property** (a departure from the team's library); overlap: none found (searched `increasing(`); checks: sound (scout).
5. Gated by `tests/GeneratorSize.fss`. — kind: **tests**; checks: test found (scout).
6. Detail in `rung-generator-size/REPORT.md` sections 1 and 6. — kind: **pointer**.

- Shape: one subject (the library: generators and sizes).
- Title: the three properties of claims 1 to 3; the body serves it, and adds the departure (claim 4). Stale finding: the design is a worker's choice, which the entry does not say.
~~~

### F-276
- The map's line: F-276 · rewritten in place: "the library: strings and their concatenation" (owner F-83) · cut: detail 4; history 3 · defects: R-342 (5) · check: a ledger row's status disagrees · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-strings "the library: strings and their concatenation", owner F-83 (claims 1, 2, 4, 5, 6, 7); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 3).
- Claims to move out of the entry, by kind: history 3; detail 4.
- Defect: claim 5, ledger row 342.
- Today's checks: a ledger row's status disagrees.
- Group of overlap O40, "Library meets and the full check of operators": every operator checked, the 191 errors split, Index; with F-81 (in this chunk), F-82 (in this chunk), F-245 (not in this chunk, chunk overloading), F-259 (not in this chunk, chunk numerals), F-277 (not in this chunk, chunk overloading), F-278 (in this chunk), F-281 (not in this chunk, chunk overloading).
- Group of overlap O54, "String concatenation": the || routes and depth 0; with F-249 (in this chunk), F-259 (not in this chunk, chunk numerals), F-269 (not in this chunk, chunk overloading), F-343 (not in this chunk, chunk numerals).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role history, fate cut
  - claim 4: role history, fate cut
  - claim 5: role requirement, serves 1, fate stays
  - claim 6: role evidence, serves 1, 2, fate stays
  - claim 7: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-276, "String's four concatenation families are three top-level operators each, as ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-3.md): F-276 · rewritten in place: "the library: strings and their concatenation" (owner F-83) · out: history 3; detail 4 · defects: R-342 (5) · check: a row's status disagrees.
- Now: F-276 · rewritten in place: "the library: strings and their concatenation" (owner F-83) · cut: detail 4; history 3 · defects: R-342 (5) · check: a ledger row's status disagrees · refreshed.
- Claims:
  - c1 · property · claim · the library: strings and their concatenation · `||`, `|||`, `//` and `///` are each declared at `(Any, String)`, `(String, String)` and `(String, Any)`. → stays
  - c2 · property · mechanism of c1 · the library: strings and their concatenation · The `(String, String)` `||` reaches `FlatString`'s and `Concatenable`'s own `||` by `typecase`, so under walk `"ab" || "cd"` stays a `FlatString` of depth 0. → stays
  - c3 · history · history · the gate: the values of the checker count and the distance · With the known fixes (named), the full check lost the library's 54 known-fix errors, 191 to 137, on batch 21's base; the count stayed 3 and the distance 5. → cut
  - c4 · detail · history · the library: strings and their concatenation · The known fixes are `EmptyString`'s meet, `Integral`'s and `ZZ`'s `=`, `DelegatedIndexed`, `Maybe`'s and `Float`'s meets, and six vector and matrix operators out. → cut
  - c5 · defect · requirement of c1 · the library: strings and their concatenation · Under walk, a program's own trait with a functional `||` family operator that can meet `String` needs `excludes { String }` or the meet, where walk analyses the library afresh (R-342). → stays; description to R-342
  - c6 · tests · evidence of c1, c2 · the library: strings and their concatenation · Tests: `StringConcatenationFamiliesWalk.fss`, the distance stage, `XXXFunctionalMethodMeetOperator.fss`. → stays
  - c7 · pointer · evidence of c1 · the library: strings and their concatenation · Detail in `rung-symbolic-library` report. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-3.md`, F-276; a claim new at the base names its overlaps in its sentence.
- Checks: a ledger row's status disagrees
- Shape: one subject. Title: the four concatenation families as three top-level operators each (c1); its second half, the 54 errors that the known fixes removed on climb batch 21's base, is history.
~~~

### F-278
- The map's line: F-278 · rewritten in place: "the library: declarations on the meet, and the Index bound" (owner F-81) · cut: history 3 · defects: R-805 (7); R-806 (8) · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: L-meets "the library: declarations on the meet, and the Index bound", owner F-81 (claims 1, 2, 4, 5, 6, 7, 8, 9, 10); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 3).
- Claims to move out of the entry, by kind: history 3.
- Defect: claim 7, ledger row 805.
- Defect: claim 8, ledger row 806.
- Group of overlap O40, "Library meets and the full check of operators": every operator checked, the 191 errors split, Index; with F-81 (in this chunk), F-82 (in this chunk), F-245 (not in this chunk, chunk overloading), F-259 (not in this chunk, chunk numerals), F-276 (in this chunk), F-277 (not in this chunk, chunk overloading), F-281 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role history, fate cut
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: fate stays
  - claim 9: role evidence, fate stays
  - claim 10: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-278 "The library's subscripts over a generic index type are a valid overloading at every instance"

1. The library's subscripts over a generic index type are a valid overloading at every instance, the index bounded by `Index`, which `ZZ32` extends and the ranges exclude. — *the library: index bound*; kind: **property**; overlap: F-81 and F-82 ("valid since the index bound (F-278)"), revival-changes.md:48; checks: sound (scout).
2. A tuple of `Index` types is an `Index`, outside `Object`, on both paths. — *the library: index bound*; kind: **property**; overlap: F-259 ("but the library's `Index` (F-278)"); checks: `FortressLibrary.fsi:2180` (scout).
3. Under the full check the 124 subscript errors are gone (191 to 67 with this alone, batch 21's base). — *the harness and the gate: distance and count*; kind: **history**.
4. The checker and walk read the library's trait by its qualified name; walk refuses a program's own top-level `Index` or `Indexed` as ambiguous. — *walk: index bound*; kind: **property**; overlap: none found (searched "Type name may refer to"); checks: sound (scout).
5. `()` is no `Index`; a type extending only `Index` is an `Object`; a program's generic over an index parameter must bound it by `Index` for the checker. — *the library: index bound*; kind: **property**; overlap: F-259 (an `extends Any` type is an `Object`, except `Index`); checks: sound (scout).
6. A numeral at `Index` takes its default `ZZ32` on both paths (F-342). — *the library: index bound*; kind: **pointer**.
7. The checker refuses a tuple expression at a function over `Index` (R-805). — *the checker: index bound*; kind: **defect** (R-805); overlap: none found (searched "R-805"); checks: R-805 NEGATIVE-VERIFIED (scout).
8. Walk loads a function over `Index` beside one over a tuple type whose elements neither lie below nor exclude `Index`, which the checker refuses (R-806). — *walk: index bound*; kind: **defect** (R-806); overlap: none found (searched "R-806"); checks: R-806 NEGATIVE-VERIFIED (scout).
9. Gated by `TupleIndexBoundWalk.fss`, `TupleIndexExclusionWalk.fss`, and the distance stage. — kind: **tests**; checks: found (scout).
10. Detail in `rung-index-bound` report. — kind: **pointer**.

- Shape: several subjects (the library: index bound; the checker: index bound; walk: index bound), all on `Index`.
- Title: claims 1 and 2; the body serves it.
~~~

### F-119
- The map's line: F-119 · stays as it is: "the library: the scalar extension" (owner) · refreshed (was split).
- Shape: several subjects. Disposition: stays.
- Subjects of its claims: L-scalarext "the library: the scalar extension", owner F-119 (claims 1, 2, 3, 4, 5, 6).
- Group of overlap O9, "The cold-cache check of library operators": a program's declarations of a library operator checked only with a cold cache (R-341); with F-151 (in this chunk), F-155 (not in this chunk, chunk overloading), F-269 (not in this chunk, chunk overloading), F-318 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role evidence, fate stays
  - claim 4: role condition, fate stays
  - claim 5: fate stays
  - claim 6: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-119, "The library's scalar extension is eight generic declarations"

- Claims:
  - c1 · property · the library: scalar extension of arrays · The scalar extension is eight generic declarations: `+`, `-`, `MIN`, `MAX` between an `Array[\T,I\]` and a scalar `T`, in both orders.
  - c2 · property · the library: scalar extension of arrays · `T` is bounded by `Number` with `AdditiveGroup[\T\]`, `StandardMin[\T\]` or `StandardMax[\T\]` by operator.
  - c3 · tests · the library: scalar extension of arrays · Gated by `ArrayScalarExtension.fss` and `ArrayOperatorsBesideLibrary.fss`, the second importing the fixture `ArrayOperatorVocabulary`.
  - c4 · property · walk: library operator overload check · Walk checks a program's overloads against the library's only on a cold cache (F-269).
  - c5 · property · the harness and the gate: cold-cache tests · So `ArrayOperatorsBesideLibrary` shows coexistence with the library only from an empty cache.
  - c6 · pointer · · Detail in `reviews/library-scalar-extension-review.md`, change 1.
- Overlap:
  - c1: F-151 ("The scalar extension, the eight operators between an array and a scalar ... (F-119)"); F-269 (C4's `MAX` pair dropped when the scalar extension took its place); F-318 (walk loads `ArrayScalarExtension`). Searched `scalar extension`, `ArrayScalarExtension`.
  - c2: F-151 ("has bounds of its own, also with `Number`"). Searched `StandardMin`, `AdditiveGroup`.
  - c4: F-269 (whole entry: "only on a cold cache"). Searched `cold cache`.
  - c5: F-269 ("a refusal appears once, on a cold cache"). Searched `cold cache`.
- Checks: no finding. Scout: tests and fixture found; the review file found, "change 1" not checked as a heading.
- Shape: several subjects (the library: scalar extension; walk: library operator overload check). Title: the extension's eight declarations; c4 and c5 serve the test's reading, not the title, and are F-269's.
~~~

### F-133
- The map's line: F-133 · rewritten in place: "the library: ranges" (owner) · defects: R-479, R-481, R-514 (4); R-480 (5); R-522 (8).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: L-ranges "the library: ranges", owner F-133 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 4, ledger rows 479, 481, 514.
- Defect: claim 5, ledger row 480.
- Defect: claim 8, ledger row 522.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-133, "The one library's scalar ranges are over `ZZ32` alone"

- Claims:
  - c1 · property · the library: scalar ranges · The one library's scalar ranges are over `ZZ32` alone.
  - c2 · pointer · · It builds P-77.
  - c3 · property · the library: scalar ranges · A range that reaches `ZZ32`'s minimum or maximum has the right size and elements, unless strided with a bound difference outside `ZZ32`.
  - c4 · defect · the compiled runtime: compiler library ranges · The compiler library has no strided range (R-514), and its range `IN` and `=` are always `false` (R-479, R-481).
  - c5 · defect · the checker: case without operator · Reading the one library, the checker compares a `case` with no operator by `=` where the guard's type is bounded by a `Contains` type or a union of them, so the clause never matches (R-480).
  - c6 · property · the checker: case without operator · Over the compiler library the checker picks ∈.
  - c7 · tests · the library: scalar ranges · Gated by `RangeZZ32RungJ`, `RangeBoundsRungO`, `SeqRangeTopRungO`, `RangeEmptyHashRungO`.
  - c8 · defect · walk: strided ranges · Under walk a strided range whose bound difference leaves `ZZ32` raises `IntegerOverflow` at construction (R-522).
  - c9 · pointer · · Detail in `rung-ranges-zz32/REPORT.md`.
- Overlap:
  - c1: the skill (library.md:22 "Scalar ranges are over `ZZ32` only"); F-90 (a strided range is declared `Range[\ZZ32\]`). Searched `Range[\ZZ32`, `ZZ32 alone`.
  - c3: none found (searched `minimum or maximum`).
  - c4: none found (searched `row 514`, `row 479`, `row 481`).
  - c5: none found (searched `row 480`, `Contains`: F-83, F-286, F-297 name `Contains` for other subjects).
  - c8: none found (searched `row 522`).
- Checks: no finding. Scout: tests found; R-479, R-480, R-481, R-514, R-522 agree.
- Shape: several subjects (the library: scalar ranges; the compiled runtime: compiler library ranges; the checker: case without operator; walk: strided ranges). Title: ranges over `ZZ32`; c5 and c6 (the checker's `case`) do not serve it.
~~~

### F-230
- The map's line: F-230 · stays as it is: "the library: IntMap's union" (owner) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-intmap "the library: IntMap's union", owner F-230 (claims 1, 2, 3, 4, 5, 6, 7).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role mechanism, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-230, "`IntMap`'s `UPLUS` throws `KeyOverlap` on any shared key"

- Claims:
  - c1 · property · the library: IntMap union · `IntMap`'s `UPLUS` throws `KeyOverlap` on any shared key, in either order.
  - c2 · property · the library: IntMap union · So every `IntMap` comprehension and map expression with a repeated key throws, since `fromCC` builds them by `UPLUS`.
  - c3 · detail · the library: IntMap union · The paths are `NodeIM`'s `UPLUS` with a `SingletonIM` (`IntMap.fss:520`) and `nodeNode` for two many-entry maps.
  - c4 · property · the library: IntMap union · A key repeated with the same value throws too, as in `Map`'s comprehension (`Map.fss:161-168`).
  - c5 · property · the specification: comprehensions · The specification names only a different value as an error (`comprehensions.tex`).
  - c6 · tests · the library: IntMap union · Gated by `IntMapUplusSingleton`, `IntMapUplusManyEntry` and `IntMapComprehensionRepeatedKey`.
  - c7 · pointer · · Detail in `rung-library-factories/REPORT.md`.
- Overlap:
  - c1, c2, c4: none found (searched `UPLUS`, `KeyOverlap`, `IntMap`, `repeated key`); F-228 names only the test `IntMapComprehensionTypedWalk`.
  - c5: none found (searched `comprehensions.tex`, `different value`).
- Checks: no finding. Scout: tests and files found; the skill's sources.md:654 cites a revival-changes.md section "`UPLUS` of `IntMap`s on a shared key" that the scout did not find in revival-changes.md.
- Shape: one subject, with a departure from the specification unnamed by any row (c4 against c5). Title: `UPLUS` throws on any shared key; the body serves it.
~~~

### F-249
- The map's line: F-249 · rewritten in place: "the library: strings and their concatenation" (owner F-83) · cut: history 6 · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-strings "the library: strings and their concatenation", owner F-83 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Claims to move out of the entry, by kind: history 6.
- Group of overlap O54, "String concatenation": the || routes and depth 0; with F-259 (not in this chunk, chunk numerals), F-269 (not in this chunk, chunk overloading), F-276 (in this chunk), F-343 (not in this chunk, chunk numerals).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role history, fate cut
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-249, "Under walk, a program that imports only the prelude reaches the string objects' own `||`"

- Claims:
  - c1 · property · walk: string concatenation dispatch · Under walk the top-level `opr ||(a:String, b:String)` reaches the string objects' own `||` through its `typecase`.
  - c2 · property · the library: string concatenation · The objects' own `||` are `FlatString`'s and `EmptyString`'s, and `Concatenable`'s for `CatString` and `SubString`.
  - c3 · property · the library: string concatenation · `FortressLibrary` sees them only where an imported api states them, as `FlatString`'s api and `String.fsi:17-19`, `:29-31` do.
  - c4 · property · walk: string concatenation dispatch · So `"ab" || t` is a `FlatString` of depth 0, as while `String`'s abstract `||` stood (F-276).
  - c5 · pointer · · A concatenation of two literals is folded before walk (F-343).
  - c6 · history · walk: string concatenation dispatch · A probe's top-level meet with `Concatenable`'s body gave a `CatString` of depth 1.
  - c7 · tests · walk: string concatenation dispatch · Gated by `StringConcatenationFamiliesWalk.fss`.
  - c8 · pointer · · Detail in `rung-symbolic-library/REPORT.md` and `perf-probes/symbolic-operators/REPORT.md`.
- Overlap:
  - c1, c3, c4: F-276 ("the `(String, String)` `||` reaches `FlatString`'s and `Concatenable`'s own `||` by `typecase`, which String's api states (`Library/String.fsi:17-19`, `:29-31`), so under walk `"ab" || "cd"` stays a `FlatString` of depth 0"). Searched `Concatenable`, `depth 0`.
  - c2: F-83, F-286, F-344 name the four string objects. Searched `CatString`, `FlatString`.
- Checks: no finding. Scout: test and `String.fsi` found; no skill sentence.
- Shape: one subject. Title: the top-level `||` reaches the objects' own; the body serves it, and F-276 says the same.
~~~

### F-151
- The map's line: F-151 · stays as it is: "the library: the array element bound and algebra" (owner) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-bound "the library: the array element bound and algebra", owner F-151 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13).
- Group of overlap O9, "The cold-cache check of library operators": a program's declarations of a library operator checked only with a cold cache (R-341); with F-119 (in this chunk), F-155 (not in this chunk, chunk overloading), F-269 (not in this chunk, chunk overloading), F-318 (not in this chunk, chunk overloading).
- Group of overlap O47, "Closed traits and the element bound": the normal form's expansion and Number's case (R-686, R-687, R-688, R-689, R-690); with F-90 (in this chunk), F-94 (not in this chunk, chunk comprises), F-227 (not in this chunk, chunk comprises), F-229 (in this chunk).
- Group of overlap O74, "The flat tower and Number": RR32 a sibling, Number declares nothing (R-528); with F-79 (not in this chunk, chunk numerals), F-131 (not in this chunk, chunk integers), F-139 (not in this chunk, chunk integers), F-168 (not in this chunk, chunk integers), F-227 (not in this chunk, chunk comprises), F-323 (not in this chunk, chunk natives), F-324 (not in this chunk, chunk integers), F-366 (not in this chunk, chunk numerals).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role evidence, serves 4, fate stays
  - claim 6: role condition, serves 1, fate stays
  - claim 7: role condition, serves 1, fate stays
  - claim 8: role requirement, serves 7, fate stays
  - claim 9: role condition, serves 1, fate stays
  - claim 10: role condition, serves 1, fate stays
  - claim 11: role evidence, serves 1, fate stays
  - claim 12: role claim, fate stays
  - claim 13: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-arrays.md, word for word:

~~~
## F-151, "In the interpreter's library, `Vector`, `Matrix` and their factories and operators bound ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-arrays.md): F-151 · split: keeps "the library: the array element bound and algebra" (owner) · parts: "the library: array factories and the witness typecase" (8) to F-229 · out: history 12; plan 5.
- Now: F-151 · stays as it is: "the library: the array element bound and algebra" (owner) · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: the array element bound and algebra · `Vector`, `Matrix`, their factories and operators bound their element by `T extends { Number, MultiplicativeRing[\T\] }`. → stays
  - c2 · property · mechanism of c1 · the library: the array element bound and algebra · `Number` declares no arithmetic, so the checker accepts the bodies' arithmetic only through `MultiplicativeRing[\T\]`. → stays
  - c3 · property · condition of c1 · the library: the array element bound and algebra · `Number` stays in the bound though it has no `comprises` clause now (F-324). → stays
  - c4 · property · condition of c1 · the library: the array element bound and algebra · The four juxtapositions of a vector or matrix with a scalar stand beside those with a `String`, and the checker finds no error in them (F-53). → stays
  - c5 · plan · evidence of c4 · the library: the array element bound and algebra · No run measures what now keeps a scalar `T` apart from `String`. → stays
  - c6 · property · condition of c1 · the library: the array element bound and algebra · The vector norm is declared at each of the eight number types, and converts by its element type's getter `asRR64`, save at `RR64` (F-324). → stays
  - c7 · property · condition of c1 · the library: the array element bound and algebra · The eight number types meet the bound; `Number` and the numeral types do not, so `Vector[\Number,n\]` is not well-formed. → stays
  - c8 · property · requirement of c7 · the library: the array element bound and algebra · `array1` and `array2` have no branch for `Number` and give a plain array there (F-229). → stays
  - c9 · property · condition of c1 · the library: the array element bound and algebra · The checker accepts a call whose argument's type is built from the caller's own type parameter under the same bound, such as `squaredNorm(me)` (F-227). → stays
  - c10 · pointer · condition of c1 · the library: the array element bound and algebra · The scalar extension has bounds of its own (F-119). → stays
  - c11 · tests · evidence of c1 · the library: the array element bound and algebra · `tests/ArrayElementAlgebra.fss`, under walk. → stays
  - c12 · history · claim · the library: the array element bound and algebra · The bound is the default that `reviews/array-fork2-judgement.md` recommended. → stays
  - c13 · pointer · evidence of c1 · the library: the array element bound and algebra · Detail in that judgement, sections 2.5, 2.9, way 3 and 4. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-arrays.md`, F-151; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: `Vector`, `Matrix`, their factories and operators bound their element type by `T extends { Number, MultiplicativeRing[\T\] }` (c1); the body serves it.
- Note: c8 (`Number` gets no branch in `array1` and `array2`) is the consequence of c7 that a worker meets, so it stays and no longer moves to F-229. c5 says what no run measured, the limit of c4's evidence. c12 marks the bound as a recommended default, not the curator's decision, so it stays as a choice.
~~~

### F-152
- The map's line: F-152 · stays as it is: "the library: the array element bound and algebra" (owner F-151) · defects: R-292 (3); R-371 (5); R-24 (6) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-bound "the library: the array element bound and algebra", owner F-151 (claims 1, 2, 3, 4, 5, 6, 7).
- Defect: claim 3, ledger row 292.
- Defect: claim 5, ledger row 371.
- Defect: claim 6, ledger row 24.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role requirement, serves 1, fate stays
  - claim 6: role condition, serves 1, fate stays
  - claim 7: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-arrays.md, word for word:

~~~
## F-152, "`Vector` and `Matrix` are the only array traits with an algebra, `AdditiveGroup`, and ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-arrays.md): F-152 · rewritten in place: "the library: the array element bound and algebra" (owner F-151) · defects: R-292 (3); R-371 (5); R-24 (6).
- Now: F-152 · stays as it is: "the library: the array element bound and algebra" (owner F-151) · defects: R-292 (3); R-371 (5); R-24 (6) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the library: the array element bound and algebra · `Vector` and `Matrix` are the only array traits with an algebra, `AdditiveGroup`, and their element must be a `Number`. → stays
  - c2 · property · condition of c1 · the library: the array element bound and algebra · They inherit `+`, `-`, unary `-` and `zero`, and nothing from another algebraic trait. → stays
  - c3 · defect · condition of c1 · the library: the array element bound and algebra · `Array3` has no algebra (R-292). → stays; description to R-292
  - c4 · property · condition of c1 · the library: the array element bound and algebra · `×` reaches no array, by design: juxtaposition is the inner product (R-293); the elementwise product is `pmul`, on `Vector` and `Matrix`. → stays
  - c5 · defect · requirement of c1 · the library: the array element bound and algebra · Walk accepts unchecked a carrier that extends both `Matrix` and `MultiplicativeRing`, and its `+` then fails (R-371). → stays; description to R-371
  - c6 · defect · condition of c1 · the library: the array element bound and algebra · The specification's `T^n` denotes these traits (R-24), and neither path takes it. → stays; description to R-24
  - c7 · pointer · evidence of c1 · the library: the array element bound and algebra · Detail in `reviews/array-design-ways.md`, section 2. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-arrays.md`, F-152; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: `Vector` and `Matrix` are the only array traits with an algebra, and their element is a `Number` (c1); the body serves it.
~~~

### F-154
- The map's line: F-154 · stays as it is: "the library: array products and shapes" (owner) · refreshed (was rewritten).
- Shape: several subjects. Disposition: stays.
- Subjects of its claims: L-shapes "the library: array products and shapes", owner F-154 (claims 1, 2, 3, 4, 5).
- Group of overlap O8, "Shape mismatch at dispatch": a product of the wrong shapes stops at dispatch (R-254); with F-20 (not in this chunk, chunk sizes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
- Its claims, from claims-arrays.md, word for word:

~~~
## F-154, "The library declares its matrix and vector products with shared `nat`s, so under walk a product of the wrong shapes stops the run at dispatch."

- Claims:
  1. [property] {the library: array products and shapes} The library declares its matrix and vector products with shared `nat` size parameters, as `m` in `DOT` and in the juxtaposition of two matrices.
  2. [property] {walk: shape mismatch} Under walk a product of the wrong shapes stops at dispatch, "Failed to find any matching overload", a `ProgramError` that no `catch` takes.
  3. [property] {walk: shape mismatch} A declaration that is not overloaded fails instead with a unification error that names the size; no library product is such.
  4. [history] {walk: shape mismatch} Observed for a mismatched `DOT` (R-254) and in a probe of the model's sized declarations, where a `try` caught nothing.
  5. [pointer] Detail in `apl/mg/NOTES-swap.md`.
- Overlaps:
  - 2: F-20 ("product ... whose inner sizes differ, is a `ProgramError`, 'Failed to find any matching overload', that no `catch` takes (R-254)") [R-254, Failed to find any matching overload].
  - 1, 3: none found [shared `nat`].
- Checks: R-254 NEGATIVE-VERIFIED, agrees; the heading has an added ": the mismatch probe" not matched (scout 1, 4). No stale finding.
- Shape: several subjects: the library: array products and shapes; walk: shape mismatch.
- Title: states the declaration and its consequence; the body serves it.
~~~

### F-156
- The map's line: F-156 · rewritten in place: "the library: the array vocabulary" (owner) · defects: no row named (1) · check: cites a thing that is gone · refreshed.
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: L-vocab "the library: the array vocabulary", owner F-156 (claims 1, 2, 3, 4, 5).
- Defect: claim 1, ledger row .
- Today's checks: cites a thing that is gone or moved.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role requirement, fate stays
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
- Its claims, from claims-arrays.md, word for word:

~~~
## F-156, "The interpreter's library declares no reshape, plane, gather, outer product or ravel over its arrays."

- Claims:
  1. [defect] {the library: array vocabulary} The library declares no reshape, plane, gather, outer product or ravel over its arrays.
  2. [property] {the model program: C4 vocabulary} So Run C4's vocabulary, `FlatArrays.fsi`, declares `view`, `heads`, `plane`, `gather`, `onehot` and `flat` itself.
  3. [plan] {the library: array vocabulary} Such an operation belongs in the library (the skill's `library.md`).
  4. [detail] {the library: array vocabulary} Read by a search of `Library/*.fsi`.
  5. [pointer] Detail in `run-c4/probes/vocabulary/REPORT.md`, question 5 and section A.
- Overlaps:
  - 1: none found [reshape, ravel]; F-58 names C4's `gather` and `view` sites [gather].
  - 2: F-58 (`FlatArrays` 31 distance sites), F-61 ("No minimal `Array` ... can serve C4's `FlatArrays`"), F-362 [FlatArrays].
- Checks: "question 5" is not a heading of the cited report (it is item (5) under "The five questions"): cites a thing that is gone or moved (stale, F-156). The grep of the apis agrees with claim 1 (scout 4).
- Shape: mostly a defect.
- Title: states the absence; the body serves it.
~~~

### F-157
- The map's line: F-157 · rewritten in place: "the library: array views and slices" (owner) · defects: R-298 (4); R-299 (5) · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: L-views "the library: array views and slices", owner F-157 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 4, ledger row 298.
- Defect: claim 5, ledger row 299.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role evidence, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
- Its claims, from claims-arrays.md, word for word:

~~~
## F-157, "An array is a trait with `get` and `put`, and a view is an object that implements it over other storage ..."

- Claims:
  1. [property] {the library: array views} An array is a trait with `get` and `put`, and a view is an object that implements it over other storage, as `TransposedMatrix` is.
  2. [property] {walk: array views} Under walk a subtype of `Matrix` that overrides `mul` gets its own product through the library's juxtaposition and `DOT`, with no api line.
  3. [history] {walk: array views} The override was measured under walk only.
  4. [defect] {the library: array views} At `b176a4b79`, the row slice `m[i,:]` took five times as long as a six-line user view (R-298).
  5. [defect] {the library: array views} The library's product with a plain `Matrix` diagonal view took 13 times a row-scaling operator at n = 16, and 58 to 63 times at n = 64 (R-299, which says 54).
  6. [pointer] Detail in `reviews/c4-flatarrays-review.md` and `run-c4/probes/vocabulary/diag-override.md`.
- Overlaps:
  - 1: F-90 (names `TransposedMatrix` in the family) [TransposedMatrix]; none for the idiom.
  - 2: F-90 (`Matrix`'s `mul`) [mul`]; none for the override.
  - 4, 5: none found [R-298, R-299].
- Checks: commit and rows found; R-298, R-299 POSITIVE-VERIFIED; the entry notes R-299's 54 (scout 4). No stale finding.
- Shape: several subjects: the library: array views; walk: array views.
- Title: states the idiom; the timings (4-5) answer what views cost, another question.
~~~

### F-158
- The map's line: F-158 · stays as it is: "the library: fill and tabulate" (owner) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-fill "the library: fill and tabulate", owner F-158 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Group of overlap O87, "Fill and tabulate": at Vector and Matrix; with F-49 (not in this chunk, chunk overloading), F-264 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-arrays.md, word for word:

~~~
## F-158, "`fill` takes a value and `tabulate` a function, both defined where the array diamond meets."

- Claims:
  1. [property] {the library: fill and tabulate} `fill` takes a value and `tabulate` a function.
  2. [property] {the library: fill and tabulate} `StandardMutableArrayType` and `ImmutableArray1`, the meet of the array diamond, define them.
  3. [pointer] It builds P-89.
  4. [property] {the library: fill and tabulate} `Vector` and `Matrix` redeclare them at their own type, with the meet's bodies (F-264).
  5. [property] {the checker: Meet Rule} A method declared only in each leaf leaves the meet refused by the Meet Rule, so `copy` is declared on the meet too (R-467).
  6. [detail] {the library: fill and tabulate} The factories are `tabulatedArray1` to `tabulatedArray3` and `tabulatedVector`.
  7. [tests] {the library: fill and tabulate} `tests/TabulateRungA.fss`.
  8. [pointer] Detail in `rung-tabulate/REPORT.md`, section 2.
- Overlaps:
  - 1: F-49 ("The one library has no such pair: `fill` takes a value and `tabulate` a function (F-158)") [tabulate]; the skill's `library.md:27`.
  - 4: F-264 ("`Vector` and `Matrix` redeclare those two at their own type (F-158)").
  - 5: F-81, F-82 (Meet Rule pairs in the library each with a meet declaration), F-80, F-142 [Meet Rule]; none for R-467.
- Checks: test found; R-467 FIXED, consistent (scout 4). No stale finding.
- Shape: one subject (the library: fill and tabulate), with one checker claim (5).
- Title: states the two methods and where they are defined; the body serves it.
~~~

### F-159
- The map's line: F-159 · merged into F-229: probes whose present state F-229 holds · cut: detail 3 · refreshed.
- Shape: mostly history or plan. Disposition: merged. Merged into F-229 (in this chunk): probes whose present state F-229 holds.
- Subjects of its claims: L-factories "the library: array factories and the witness typecase", owner F-229 (claims 1, 2, 3, 4, 5, 6, 8, 10, 11); W-pairs "walk: the load check of a generic beside a plain declaration", owner F-252 (claims 7); L-stores "the library: array stores", owner F-333 (claims 9).
- Claims to move out of the entry, by kind: detail 3.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (not in this chunk, chunk overloading), F-27 (not in this chunk, chunk overloading), F-155 (not in this chunk, chunk overloading), F-174 (not in this chunk, chunk overloading), F-223 (not in this chunk, chunk overloading), F-252 (not in this chunk, chunk overloading), F-253 (not in this chunk, chunk overloading), F-257 (not in this chunk, chunk overloading), F-258 (not in this chunk, chunk overloading), F-269 (not in this chunk, chunk overloading), F-274 (not in this chunk, chunk overloading), F-275 (not in this chunk, chunk overloading), F-277 (not in this chunk, chunk overloading), F-296 (not in this chunk, chunk overloading), F-318 (not in this chunk, chunk overloading), F-361 (not in this chunk, chunk integers), F-375 (not in this chunk, chunk overloading), F-379 (not in this chunk, chunk integers), F-405 (not in this chunk, chunk overloading).
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (not in this chunk, chunk inference), F-60 (not in this chunk, chunk inference), F-81 (in this chunk), F-85 (not in this chunk, chunk inference), F-144 (not in this chunk, chunk inference), F-220 (not in this chunk, chunk inference), F-221 (not in this chunk, chunk inference), F-228 (not in this chunk, chunk inference), F-229 (in this chunk), F-264 (in this chunk), F-285 (not in this chunk, chunk inference), F-364 (not in this chunk, chunk inference).
- Group of overlap O90, "Per-type storage": unboxed per-type storage and decision A; with F-18 (not in this chunk, chunk sizes), F-270 (not in this chunk, chunk comprises), F-317 (in this chunk), F-333 (not in this chunk, chunk natives).
- Group of overlap O95, "Witness typecase and the factories": a factory's typecase on a witness and the Number case; with F-57 (not in this chunk, chunk numerals), F-59 (not in this chunk, chunk inference), F-229 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role evidence, fate move F-229
  - claim 2: fate move F-229
  - claim 3: role history, fate cut
  - claim 4: role requirement, fate move F-229
  - claim 5: role evidence, fate move F-229
  - claim 6: role condition, fate move F-229
  - claim 7: role evidence, fate move F-229
  - claim 8: fate move F-229
  - claim 9: role requirement, fate move F-229
  - claim 10: role evidence, fate move F-229
  - claim 11: fate move F-229
- Its claims, from claims-arrays.md, word for word:

~~~
## F-159, "In probes of 2026-09-29, a generic factory with a written static argument selected a store written for `RR64` alone ..."

- Claims:
  1. [history] {the library: array factories} In probes of 2026-09-29, a generic factory selected an `RR64`-only store through a witness `typecase` whose branch result was cast, on both paths.
  2. [property] {the library: witness typecase} A witness is `__thrower[\X\]`, a `() -> X` never called, on which a `typecase` chooses a branch by `X`.
  3. [detail] {the library: array factories} The probes declared their own `Arr[\T\]`, `DStore` and `BStore`, and used the prelude for compiled runs.
  4. [history] {the checker: witness typecase} The compiled checker refused the uncast body, typed `OR(DStore,BStore[\T\])`, and accepted it with the branch result through `cast[\Arr[\T\]\]`.
  5. [history] {the library: array factories} Both paths then gave `DStore` at `RR64` and `BStore` at `ZZ32`.
  6. [history] {the checker: generic beside plain} A plain `RR64` factory beside the generic one was accepted by the checker and dispatched to the plain one; walk refused that pair at load.
  7. [plan] {walk: overload check at load} Walk's present load check (F-27) has not been run on that pair.
  8. [pointer] `array1` and `array2` take a witness of the result type for F-229's reason.
  9. [plan] {the library: array stores} It bears on array decision A, how a number array gets its unboxed store, which is open (P-85).
  10. [history] {the library: array factories} No gated test holds it, and the probes are in the history before `84aef6a4f`.
  11. [pointer] Detail in `reviews/array-design-ways.md`, sections 0 and 3.
- Overlaps:
  - 2: F-57 ("the witness `typecase` is a `typecase` over ..."), F-59 ("a witness `typecase`, a `typecase` over a `() -> T` function"), F-229 [witness].
  - 4: F-85, F-250 (`additiveIdentity`'s `cast`) [cast[\].
  - 9: F-18 ("way A4 of array decision A (P-85)"), F-333 (`PrimImmutableRR64Array` with no factory, P-84, P-85), F-270 [P-85]; F-317 [unboxed].
- Checks: commit `84aef6a4f` found; cited entries not checked (scout 4). The curator's word of 2026-11-08 widened P-84 and P-85 (scout 6). No stale finding.
- Shape: mostly history or plan.
- Title: states a dated probe; the body serves it.
~~~

### F-229
- The map's line: F-229 · rewritten in place: "the library: array factories and the witness typecase" (owner) · cut: property 9 · defects: R-729 (5) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-factories "the library: array factories and the witness typecase", owner F-229 (claims 1, 2, 3, 4, 5, 6, 7, 8, 10); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 9).
- Claims to move out of the entry, by kind: property 9.
- Defect: claim 5, ledger row 729.
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (not in this chunk, chunk inference), F-60 (not in this chunk, chunk inference), F-81 (in this chunk), F-85 (not in this chunk, chunk inference), F-144 (not in this chunk, chunk inference), F-159 (in this chunk), F-220 (not in this chunk, chunk inference), F-221 (not in this chunk, chunk inference), F-228 (not in this chunk, chunk inference), F-264 (in this chunk), F-285 (not in this chunk, chunk inference), F-364 (not in this chunk, chunk inference).
- Group of overlap O47, "Closed traits and the element bound": the normal form's expansion and Number's case (R-686, R-687, R-688, R-689, R-690); with F-90 (in this chunk), F-94 (not in this chunk, chunk comprises), F-151 (in this chunk), F-227 (not in this chunk, chunk comprises).
- Group of overlap O95, "Witness typecase and the factories": a factory's typecase on a witness and the Number case; with F-57 (not in this chunk, chunk numerals), F-59 (not in this chunk, chunk inference), F-159 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role condition, fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: role requirement, fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate cut
  - claim 10: fate stays
- Its claims, from claims-arrays.md, word for word:

~~~
## F-229, "`array1` and `array2` give a vector and a matrix only at the eight number types ..."

- Claims:
  1. [property] {the library: array factories} `array1` and `array2` give a vector or a matrix only at the eight number types, chosen by a `typecase` over a witness of their result type, and a plain array otherwise.
  2. [property] {the library: array factories} Each branch builds the array at its type and returns it through `cast`, in `additiveIdentity`'s shape.
  3. [property] {the library: array factories} `Array1` and `Array2` are invariant, so a branch matches only its own number type exactly.
  4. [property] {the library: array element bound} `Number` and `AnyIntegral` get a plain array, since `Vector[\Number,n\]` is not well-formed (F-151).
  5. [defect] {the specification: array expressions} The specification's "Array Expressions" makes an array of `Number` elements a vector (R-729, contested).
  6. [property] {walk: generic instantiation} Under walk a type parameter inferred from a `ZZ32`, `ZZ64` or `RR64` value is that type, so it gets a vector.
  7. [history] {the library: array factories} The witness is of the result type because a witness of the element type failed while walk's `ZZ32` values were of a native object `Int`, now gone (R-722).
  8. [tests] {the library: array factories} `ArrayInferredElementVectorWalk`, `ArrayFactoryNumberTypes`, `ArrayFactoryAbstractNumber`.
  9. [property] {the checker: distance stage} The distance stage measures the checker's acceptance; it reports and does not turn the gate red.
  10. [pointer] Detail in `rung-library-factories/REPORT.md`.
- Overlaps:
  - 1, 2: F-151 ("`array1` and `array2` have no branch for `Number`"), F-159 ("take a witness of their result type"), F-57, F-59 [array1, witness]; the skill's `revival-changes.md:99`.
  - 4: F-151 claim 7 [Vector[\Number].
  - 5: none found [R-729].
  - 6: F-74, F-344 (walk infers at the value object).
  - 7: F-361, F-379 (`Int` removed) [Int`]; none for R-722.
- Checks: tests found; R-729 CONTESTED, agrees with "contested"; R-722 FIXED, consistent (scout 4). No stale finding.
- Shape: one subject (the library: array factories), with the bound (4) and a walk claim (6).
- Title: states the factories' rule; the body serves it.
~~~

### F-264
- The map's line: F-264 · rewritten in place: "the library: array casts" (owner) · cut: history 10 · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-casts "the library: array casts", owner F-264 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12).
- Claims to move out of the entry, by kind: history 10.
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (not in this chunk, chunk inference), F-60 (not in this chunk, chunk inference), F-81 (in this chunk), F-85 (not in this chunk, chunk inference), F-144 (not in this chunk, chunk inference), F-159 (in this chunk), F-220 (not in this chunk, chunk inference), F-221 (not in this chunk, chunk inference), F-228 (not in this chunk, chunk inference), F-229 (in this chunk), F-285 (not in this chunk, chunk inference), F-364 (not in this chunk, chunk inference).
- Group of overlap O87, "Fill and tabulate": at Vector and Matrix; with F-49 (not in this chunk, chunk overloading), F-158 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role mechanism, serves 1, fate stays
  - claim 5: role mechanism, serves 1, fate stays
  - claim 6: role condition, serves 1, fate stays
  - claim 7: role evidence, serves 1, fate stays
  - claim 8: role claim, fate stays
  - claim 9: role requirement, serves 1, fate stays
  - claim 10: role evidence, serves 8, fate cut
  - claim 11: role evidence, serves 8, fate stays
  - claim 12: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-arrays.md, word for word:

~~~
## F-264, "In the interpreter's library, ten `Vector` and `Matrix` operators and three branches of ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-arrays.md): F-264 · split: keeps "the library: array casts" (owner) · parts: "the library: fill and tabulate" (6) to F-158 · out: history 10; detail 3 · cut: copied gate value (7).
- Now: F-264 · rewritten in place: "the library: array casts" (owner) · cut: history 10 · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: array casts · Ten `Vector` and `Matrix` operators, three factory branches and the `Array2` column and row subscripts get their declared type through `cast`. → stays
  - c2 · property · mechanism of c1 · the library: array casts · `cast[\T\](x)` returns `x` if it has type `T`, and raises `CastError` if not. → stays
  - c3 · detail · condition of c1 · the library: array casts · The nine operators, the three factory branches and the two subscripts, by name. → stays
  - c4 · property · mechanism of c1 · the library: array casts · Each operator builds its result with the inherited `map` or `ivmap`, typed `Array1` or `Array2`, through `replica`. → stays
  - c5 · property · mechanism of c1 · the library: array casts · Each subscript builds its sub-array with a range subscript, which answers an unsized `Array`. → stays
  - c6 · property · condition of c1 · the library: array casts · Five bodies build with `fill` or `tabulate` and need no cast (F-158). → stays
  - c7 · property · evidence of c1 · the library: array casts · So the compiled checker accepts all these bodies. → stays
  - c8 · property · claim · the library: array casts · Under walk each cast holds at the eight number types. → stays
  - c9 · property · requirement of c1 · the library: array casts · A `Vector` or `Matrix` whose `replica` answers another kind raises `CastError` at the ten operators. → stays
  - c10 · history · evidence of c8 · the library: array casts · When the casts landed, no walk value moved in 42 test files and four demos, and the suite and microGPT's quick pair passed. → cut
  - c11 · tests · evidence of c8 · the library: array casts · `tests/VectorMatrixCastsWalk.fss`. → stays
  - c12 · pointer · evidence of c1 · the library: array casts · Detail in `rung-array-sites/REPORT.md` and `SKEPTIC.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-arrays.md`, F-264; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: ten operators, three factory branches and two subscripts get their declared type through `cast` (c1); the body serves it.
- Note: c6 (which bodies need no cast) limits c1 and stays, no longer moving to F-158; c7 is the claim's gate, the distance stage, not a copied value; c10, the comparison made when the casts landed, is cut, since c8 has its test.
~~~

### F-279
- The map's line: F-279 · rewritten in place: "the library: array views and slices" (owner F-157) · cut: detail 2 · defects: R-1161 (7) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-views "the library: array views and slices", owner F-157 (claims 1, 2, 3, 4, 5, 6, 7).
- Claims to move out of the entry, by kind: detail 2.
- Defect: claim 7, ledger row 1161.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role evidence, serves 1, fate cut
  - claim 3: role claim, fate stays
  - claim 4: role claim, fate stays
  - claim 5: role evidence, serves 1, 3, 4, fate stays
  - claim 6: role evidence, serves 1, fate stays
  - claim 7: role condition, serves 4, fate stays
- Its claims, from evidence/claims-arrays.md, word for word:

~~~
## F-279, "Under walk an `Array2` or `Array3` based above zero slices like a 0-based one, and so ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-arrays.md): F-279 · rewritten in place: "the library: array views and slices" (owner F-157) · out: detail 2 · defects: R-808 (3, 4).
- Now: F-279 · rewritten in place: "the library: array views and slices" (owner F-157) · cut: detail 2 · defects: R-1161 (7) · refreshed.
- Claims:
  - c1 · property · claim · the library: array views and slices · `Array2.subarray` and `Array3.subarray` hand their 0-based views the offset less the base, and `Array3`'s `[:]` passes its base, as `Array1`'s do. → stays
  - c2 · detail · evidence of c1 · the library: array views and slices · `FortressLibrary.fss:2999`, `:3401`, `:3380`, `:2711`, `:3083`. → cut
  - c3 · property (on 2026-11-24 defect) · claim · the library: array views and slices · `SubArray2`'s own `subarray` subtracts its own base, so a slice of a shifted `Array2` reads the right elements. → stays
  - c4 · property (on 2026-11-24 defect) · claim · the library: array views and slices · So does the `shift` of a slice, of a column, of a row or of a shifted `Array2`. → stays
  - c5 · tests · evidence of c1, c3, c4 · the library: array views and slices · Tests: `Array2SliceAtNonzeroBase`, `Array3SliceAtNonzeroBase`, `Array2ShiftedSlice`. → stays
  - c6 · pointer · evidence of c1 · the library: array views and slices · Detail in the `rung-slices-list-equality` and `rung-library-arrays-strings` reports. → stays
  - c7 · defect · condition of c4 · the library: array views and slices · Compiled under the one library, a column or row subscript of a shifted `Array2` is refused, since `shift` answers the unsized `Array` (R-1161). → stays; description to R-1161
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-arrays.md`, F-279; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: under walk an `Array2` or `Array3` based above zero, and a shifted `Array2`, slice like a 0-based one (c1, c3); the body serves it.
- Note: c3 and c4 are properties at the base (R-808 fixed). c2 holds only line numbers and is cut.
~~~

### F-284
- The map's line: F-284 · stays as it is: "the library: generators and their sizes" (owner F-93) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-gens "the library: generators and their sizes", owner F-93 (claims 1, 2, 3, 4, 5, 6).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role evidence, fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
- Its claims, from claims-arrays.md, word for word:

~~~
## F-284, "Under walk, `Generator22D`'s `rects` gives every contiguous rectangle of an `Array2` once."

- Claims:
  1. [property] {the library: generators} Under walk, `Generator22D`'s `rects` gives every contiguous rectangle of an `Array2` once.
  2. [property] {the library: generators} `rectsImpl` counts with `DIV`, since `/` on integers answers a rational.
  3. [detail] {the library: generators} `Generator22D.fss:144`, `:145`, `:150`; `opr-overview.tex:125-128`.
  4. [property] {the compiled runtime: prelude} The compiled prelude has no `Generator22D`.
  5. [tests] {the library: generators} `tests/Generator22DRects.fss`.
  6. [pointer] Detail in `rung-team-demos/REPORT.md`, section 2.
- Overlaps:
  - 1, 2: none found [Generator22D]; `/` answering a rational is restated nowhere searched [DIV hits F-24, F-124, F-132, F-306, F-308, F-316, F-339 on other questions].
- Checks: all found (scout 4). No stale finding.
- Shape: one subject (the library: generators).
- Title: states the behaviour; the body serves it.
~~~

### F-317
- The map's line: F-317 · not about the tree: a provenance of a comment, for `reviews/array-design-ways.md` · refreshed.
- Shape: not about the tree. Disposition: not about the tree.
- Subjects of its claims: P-author "the repository: authorship of comments", owner F-317 (claims 1, 2, 3, 4, 5, 6).
- Group of overlap O90, "Per-type storage": unboxed per-type storage and decision A; with F-18 (not in this chunk, chunk sizes), F-159 (in this chunk), F-270 (not in this chunk, chunk comprises), F-333 (not in this chunk, chunk natives).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role claim, fate stays
  - claim 3: fate stays
  - claim 4: role requirement, fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
- Its claims, from claims-arrays.md, word for word:

~~~
## F-317, "The comment on the library's scalar-extension block is the revival's, not the team's ..."

- Claims:
  1. [property] {the repository: authorship} The comment on the scalar-extension block in `FortressLibrary.fsi` is the revival's, written in September 2026 (`c2b4e2c95`, `581356f32`).
  2. [property] {the library: scalar extension} The comment says a static checker loses a sized argument's rank and size in the block's result.
  3. [property] {the repository: authorship} The team's statement on per-type storage is Maessen's commit `353818213` of 2008-07-28, "Immutable arrays of unboxed RR64".
  4. [plan] {the repository: authorship} So a claim of the team's intent on per-type array storage cites that commit.
  5. [detail] {the repository: authorship} Read by `git blame` and `git show`.
  6. [pointer] Detail in `reviews/array-design-ways.md`, section 9.
- Overlaps:
  - 1, 3: F-359 cites another Maessen commit, `76c267f987`, on the number traits [Maessen]; none for `353818213`.
  - 2: F-119 (the block) [scalar extension].
- Checks: commits found; the comment is at `FortressLibrary.fsi:2854-2865` (scout 4). No stale finding.
- Shape: about how the project works and not about the tree (provenance of a comment), one subject (the repository: authorship).
- Title: states the provenance and the rule for citing; the body serves it.
~~~

### F-170
- The map's line: F-170 · stays as it is: "the library: ranges" (owner F-133) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-ranges "the library: ranges", owner F-133 (claims 1, 2, 3, 4, 5, 6).
- Group of overlap O37, "Reduction instantiation under walk": the declared type, the join, the bound and the open F-bound (R-510, R-705, R-716, R-717); with F-55 (not in this chunk, chunk inference), F-114 (not in this chunk, chunk inference), F-131 (not in this chunk, chunk integers), F-137 (not in this chunk, chunk inference), F-141 (not in this chunk, chunk inference), F-143 (not in this chunk, chunk inference), F-144 (not in this chunk, chunk inference), F-221 (not in this chunk, chunk inference), F-228 (not in this chunk, chunk inference), F-344 (not in this chunk, chunk inference).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-170 "The specification's ranges are over ℤ32"

Claims:
1. The specification's ranges are over ℤ32, and its own ranges over wider integer types are respelled — the specification: ranges — property
2. An integer numeral, and a `nat` or `int` parameter, used as an operand of an explicit range converts to ℤ32 (R-485, fixed) — the specification: ranges — property
3. An operand of any other integer type is a static error — the specification: ranges — property
4. A loop whose counter needs a wider type runs over a range of ℤ32 and widens each element — the specification: ranges — property
5. The two examples that built `ZZ64` ranges run over ℤ32, and `ant testSpecData`, a gate step, runs both (F-114) — the harness and the gate: the specification's examples — detail
6. Detail in `rung-spec-ranges/decision-record.md`, and lines of `ranges.tex` — the specification: ranges — pointer

Overlap:
- 1 to 4: F-133 ("The one library's scalar ranges are over `ZZ32` alone", the library's side). Searched [ranges over], [R-485], [a#n].
- 5: F-114 (`ant testSpecData` runs 130 of the extracted examples). Searched [testSpecData].

Checks: sound as checked; R-485 FIXED agrees; `testSpecData` target found at `build.xml:1457`.

Shape: one subject (the specification: ranges).
Title: the specification's ranges are over ℤ32; the body serves it.
~~~

