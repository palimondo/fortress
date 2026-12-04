<!-- The plan of the re-sort pilot's second run, chunk "inference" (30 entries of FACTS), on the night of 2026-12-04, beside the other eleven chunks: its receivers and its giver outside the chunk by hand, each part across chunks written once, by the chunk that holds the receiver, then the map's lines for each entry by map-lines.py, as in the first run; the clarity workflow's re-sort mode reads it (tools/record-clarity/resort.md). -->

# The plan of the chunk "inference", second run

The chunk is the sorting map's "Inference, the expected type and reductions" (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), 30 entries, sixth in the map's order of application. This is the pilot's second run, on the briefs as R04 corrected them from the two judgements of the first run (`explorations/coordinator/overnight-2026-12-04/judge/R03-reader.md`, `R03-upkeep.md`). The first run (`explorations/coordinator/resort-pilot-2026-12-03/evidence/inference/`) was not applied, so this run starts from the same old entries. The other eleven chunks run beside it, so no other chunk's run has written a part into this chunk or into its receivers. Each part that crosses chunks is written once, by the chunk that holds its receiver (`tools/record-clarity/resort.md`, "Entries outside the chunk"): this chunk writes its giver's claims into its own entries, and writes no entry outside the chunk.

Since the map's base, `274357bd3`, these entries and their receivers and giver changed only in their row citations, written `R-N` now, and F-137's R-511 is now two rows, R-511 (varargs) and R-1211 (a tuple parameter), by the ledger's split of 2026-12-02; the map's claims hold as it gives them.

## Receivers: entries outside the chunk that take a claim from it

Do not write these entries. Keep each claim below in its giver, in the giver's new line, as a sentence of its own with the test and report pointer that serve it, and quote it in `proposals.md` with its place, "kept in F-N until the chunk X lands, then F-M". The receiver's own chunk adds the claim to the receiver tonight, from the giver's text at the base. Once that chunk has landed, the applier cuts the claim from the giver and repoints each line that cites the giver for it.

- F-408, the owner of "the checker: choice among a call's declarations" (chunk export, which writes it), takes F-73's claim 3: a coerced declaration ranks below one that needs no coercion, and a tie among coerced declarations is refused, "Ambiguous coercion", outside three narrow cases. F-73 keeps it, with `XXXInferAmbiguousCoercion`, which gates it, and the report pointer, `compile-ladder/rung-inference-checker/REPORT.md` section 3.2.
- F-342, the owner of "the checker: numeral defaults and types" (chunk numerals, which writes it), takes F-73's claim 5: where the tied declarations differ only at positions where the call passes a numeral, the checker reads the numeral as `ZZ32`, or as `ZZ64` or `ZZ` when its value does not fit, which builds P-173's rule for a tied integer numeral. F-73 keeps it, with the tests and the report pointer that serve it.
- F-65, the owner of "the checker: speed, memos and memory" (chunk export, which writes it), takes F-365's claim 7: the memo of normalized arrow types keys an arrow type by its static parameters too, so that a generic function's type and an instance written alike are not taken for each other. F-365 keeps it.

The first run wrote these three receivers and cut the claims from F-73 and F-365; its check held the three receivers for that reason (`tests/pilot-1/gate.md`, "The holds").

The claim numbers are the map's (`map.json`, `cross_chunk_parts`); the claims blocks below give each claim's words, and the entry's own text is the source.

## Givers: entries outside the chunk that send a claim to it

- F-131, the owner of "the library: the flat number types" (chunk integers), sends its claims 9 and 10, "walk: reduction instantiation", to F-228: under walk `SUM <|1, 2, 3|>` with no static argument is 6, its list read at `ZZ32`, and an empty `SUM` over an additive group that is not a number dies (R-436). Add them from F-131's text. F-131 keeps them until this chunk lands; then the applier cuts them from F-131. The first run placed claim 10 in F-59, which owns the identity's fallback, the cause of R-436, not in F-228 as the map gives; place each by `resort.md`, and name its home in the judge's "For the chunks that follow".

## Entries of other chunks that the first run wrote

The first run also wrote three entries of other chunks, which this run does not write (`resort.md`, "Entries outside the chunk"): F-250 (chunk comprises), its pointer for the casts at the identities' fallbacks moved from F-85, which never stated them, to the entry that took F-243's claim 4; F-251 (chunk comprises), one sentence with R-799 from F-243's claim 3; and F-253 (chunk overloading), its pointer to F-248 moved to F-242 by the merge. A pointer to an entry that this chunk merges is repointed by `record.py merge` when the chunk is applied. A pointer of F-250 that must follow a claim that this chunk moves goes to `repoint.md`'s part for the applier. A claim whose home is F-251 is kept in its giver, with that home named, as `resort.md` says; the plan of the chunk comprises already raises R-799 for F-251.

## The entries

F-28, F-51, F-55, F-56, F-59, F-60, F-73, F-78, F-85, F-87, F-220, F-221, F-242, F-243, F-285, F-344, F-364, F-365, F-114, F-137, F-141, F-143, F-144, F-228, F-248, F-367, F-173, F-271, F-273, F-300.

## The sorting map's lines for these entries

Data from the sorting map, ../../sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-28
- The map's line: F-28 · rewritten in place: "walk: static-argument inference" (owner F-141) · defects: no row named (3) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: W-infer "walk: static-argument inference", owner F-141 (claims 1, 2, 3, 4).
- Defect: claim 3, ledger row .
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-28, "Walk instantiates a generic declaration declared to return `Any`."

1. Claims
   - C1. Walk instantiates a generic declaration declared to return `Any`. Subject: walk: generic instantiation. Kind: property.
   - C2. `MakeInferenceSpecific` treats `Any` as a trait type (R-157, fixed). Kind: history.
   - C3. Its visitor has no case for 11 of 18 concrete type classes, of which only the dimension forms can be a return type. Subject: walk: generic instantiation. Kind: defect (no row).
   - C4. Gated by `GenericReturningAny.fss`. Kind: tests.
2. Overlaps: C1-C3: none found (searched "MakeInferenceSpecific", "R-157", "returning `Any`").
3. Checks: sound (scout: test found; R-157 FIXED).
4. Shape: one subject. Title matches; C3 is a residual defect without a row.
~~~

### F-51
- The map's line: F-51 · merged into F-73: one case of F-73's inference with coercion · refreshed.
- Shape: one subject. Disposition: merged. Merged into F-73 (in this chunk): one case of F-73's inference with coercion.
- Subjects of its claims: C-infer "the checker: static-argument inference", owner F-73 (claims 1, 3, 4); L-bound "the library: the array element bound and algebra", owner F-151 (claims 2).
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-55 (in this chunk), F-73 (in this chunk), F-76 (not in this chunk, chunk overloading), F-78 (in this chunk), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (in this chunk), F-138 (not in this chunk, chunk integers), F-141 (in this chunk), F-143 (in this chunk), F-173 (in this chunk), F-271 (in this chunk), F-273 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-73
  - claim 2: role requirement, fate move F-73
  - claim 3: fate move F-73
  - claim 4: role evidence, fate move F-73
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-51 "A generic call converts a narrower argument"

Claims:
1. A generic call converts a narrower argument for a parameter typed by a type variable that another argument fixes, on both paths (R-388, fixed). *the checker: static-argument inference* (and walk) | property
2. So under walk the library's array-scalar and matrix-scalar operators take a `ZZ32` scalar with `RR64` elements. *the library: array-scalar operators* | property
3. F-73 and F-137 give each path's rule. *the checker: static-argument inference* | pointer
4. `InferCoercionRungK`, `InferCoercionShapes`. *the checker: static-argument inference* | tests

Overlap:
- 1: F-55 (inference with coercion on both paths), F-73, F-137. Searched "InferCoercionRungK", "InferCoercionShapes", "R-388".
- 2: none found. Searched "array-scalar".

Checks: tests found (`InferCoercionRungK` is a `.fss` with no `.test`); R-388 FIXED, agrees (S1). No SC finding.

Shape: one subject (the checker: static-argument inference, with walk's twin). Title: narrower argument converted; the body serves it.
~~~

### F-55
- The map's line: F-55 · merged into F-73: it repeats F-73 and F-137 · defects: R-510 (4).
- Shape: one subject. Disposition: merged. Merged into F-73 (in this chunk): it repeats F-73 and F-137.
- Subjects of its claims: C-infer "the checker: static-argument inference", owner F-73 (claims 1, 2, 3, 5); W-infer "walk: static-argument inference", owner F-141 (claims 4).
- Defect: claim 4, ledger row 510.
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (in this chunk), F-73 (in this chunk), F-76 (not in this chunk, chunk overloading), F-78 (in this chunk), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (in this chunk), F-138 (not in this chunk, chunk integers), F-141 (in this chunk), F-143 (in this chunk), F-173 (in this chunk), F-271 (in this chunk), F-273 (in this chunk).
- Group of overlap O37, "Reduction instantiation under walk": the declared type, the join, the bound and the open F-bound (R-510, R-705, R-716, R-717); with F-114 (in this chunk), F-131 (not in this chunk, chunk integers), F-137 (in this chunk), F-141 (in this chunk), F-143 (in this chunk), F-144 (in this chunk), F-170 (not in this chunk, chunk arrays), F-221 (in this chunk), F-228 (in this chunk), F-344 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-73
  - claim 2: fate move F-73
  - claim 3: fate move F-73
  - claim 4: fate move F-73
  - claim 5: fate move F-73
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-55 "Static arguments are inferred with coercion on both paths"

Claims:
1. Static arguments are inferred with coercion on both paths: the checker from static types and the expected type, walk from run-time types. *the checker: static-argument inference* (and walk) | property
2. A mixed-width call takes the narrowest type into which its arguments convert (P-74). *the checker: static-argument inference* | property
3. F-73, F-137 and F-87 give the rules and contexts. *the checker: static-argument inference* | pointer
4. Under walk a typed binding does not fix a call's static arguments, so `a: BoxK[\ZZ64\] = wrapK(3)` is refused (R-510). *walk: static-argument inference* | defect (R-510)
5. A parameter with no written bound is bounded by `Any` on both paths, so an unfixed one takes `Any`. *the checker: static-argument inference* | pointer (F-78)

Overlap:
- 1, 2: F-73, F-137, F-51, F-173. Searched "narrowest", "P-74".
- 4: F-137 (R-510). Searched "R-510".
- 5: F-296 (`fortress compile` bounds an unbounded parameter by `Any`), F-78. Searched "bounded by `Any`".

Checks: tests found; R-510 NEGATIVE-VERIFIED, agrees (S1). No SC finding.

Shape: one subject (the checker: static-argument inference, with walk's twin), much of it pointers. Title: inference with coercion on both paths; the body serves it, and repeats F-73 and F-137.
~~~

### F-56
- The map's line: F-56 · merged into F-87: one context of F-87's list · refreshed.
- Shape: one subject. Disposition: merged. Merged into F-87 (in this chunk): one context of F-87's list.
- Subjects of its claims: C-expected "the checker: the expected type", owner F-87 (claims 1, 2, 3).
- Group of overlap O31, "The expected type": the contexts that give a call its expected type; with F-87 (in this chunk), F-221 (in this chunk), F-364 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-87
  - claim 2: role requirement, fate move F-87
  - claim 3: role evidence, fate move F-87
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-56 "The compiled checker keeps the expected type ... at a call written `f(x)`"

Claims:
1. The checker keeps the expected type for inference at a call written `f(x)`, which the parser builds as a tight juxtaposition, and at a method call and an operator. *the checker: expected type* | property
2. Only desugarings reach the `fnApp = true` path of `Operators.scala:88-90`, so an edit of that path alone changes nothing for `f(x)`. *the checker: expected type* | detail
3. `InferCoercionShapes`. *the checker: expected type* | tests

Overlap:
- 1: F-87 (lists the other contexts). Searched "tight juxtaposition", "expected type".

Checks: `Operators.scala:88-90` agrees; test found (S1). No SC finding.

Shape: one subject (the checker: expected type). Title: expected type kept at `f(x)`; the body serves it.
~~~

### F-59
- The map's line: F-59 · rewritten in place: "the library: reductions, their identities and static arguments" (owner) · check: cites a thing that is gone.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: L-reduce "the library: reductions, their identities and static arguments", owner F-59 (claims 1, 5, 6); C-expected "the checker: the expected type", owner F-87 (claims 2, 3, 7); W-reduce "walk: reduction instantiation", owner F-228 (claims 4).
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-60 (in this chunk), F-81 (not in this chunk, chunk arrays), F-85 (in this chunk), F-144 (in this chunk), F-159 (not in this chunk, chunk arrays), F-220 (in this chunk), F-221 (in this chunk), F-228 (in this chunk), F-229 (not in this chunk, chunk arrays), F-264 (not in this chunk, chunk arrays), F-285 (in this chunk), F-364 (in this chunk).
- Group of overlap O86, "The sum sign at the model's lines": microGPT's sum lines; with F-58 (not in this chunk, chunk runtime), F-362 (not in this chunk, chunk classes).
- Group of overlap O95, "Witness typecase and the factories": a factory's typecase on a witness and the Number case; with F-57 (not in this chunk, chunk numerals), F-159 (not in this chunk, chunk arrays), F-229 (not in this chunk, chunk arrays).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-59 "`SUM` and `PROD` take their identity from the static argument"

Claims:
1. `SUM` and `PROD` take their identity from the static argument, by a witness `typecase` (P-78). *the library: reductions' identities* | property
2. The checker writes an unwritten static argument of a self-bounded big operator as the reduction's expected type, else its body's type. *the checker: reductions' static arguments* | pointer (F-364)
3. A plain-bounded big operator takes its bound, or the expected type where the bound does not fit. *the checker: reductions' static arguments* | pointer (F-221)
4. Walk instantiates the big operator at its value's declared type, else its elements' join, else leaves it open. *walk: reductions' static arguments* | pointer (F-228, F-143)
5. C4's one clause-form sum writes no static argument and both paths sum at `ZZ32`; the team's tests and the library write it. *the model program: reductions* | property (pointer F-285)
6. `SUM e` over a collection and `x DOT y` need none. *the library: reductions' identities* | property
7. `WitnessIdentityRungG`, `InferBigOperatorUnwritten`, `InferBigOperatorSelfBound`. *the checker: reductions' static arguments* | tests

Overlap:
- 1: F-57, F-159, F-229 (witness `typecase`), F-60. Searched "witness", "identity".
- 5, 6: F-364 ("the model's one clause-form sum does not (F-59)"), F-285. Searched "BIG MAX", "P-78", "SUM".

Checks: tests found (S1). "Table 2" is a bold line, not a heading: cites a thing that is gone (SC, F-59). `sources.md` cites F-59 for the reductions rule, should cite F-364, P-78 and F-285 (SC, skill sentences).

Shape: several subjects (the library: reductions' identities; the checker and walk: reductions' static arguments; the model program). Title: identity from the static argument and the checker's inference of it; claims 2 to 4 restate F-364, F-221, F-228.
~~~

### F-60
- The map's line: F-60 · stays as it is: "the library: reductions, their identities and static arguments" (owner F-59).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-reduce "the library: reductions, their identities and static arguments", owner F-59 (claims 1, 2, 3, 4, 5).
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (in this chunk), F-81 (not in this chunk, chunk arrays), F-85 (in this chunk), F-144 (in this chunk), F-159 (not in this chunk, chunk arrays), F-220 (in this chunk), F-221 (in this chunk), F-228 (in this chunk), F-229 (not in this chunk, chunk arrays), F-264 (not in this chunk, chunk arrays), F-285 (in this chunk), F-364 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-60 "The coercions between number types carry a sum's zero and a product's one"

Claims:
1. Coercions between number types carry a sum's zero and a product's one into every wider type, on both paths. *the library: reductions' identities* | property
2. They do not carry a maximum's identity, the type's least element; `ZZ` and `QQ` have none. *the library: reductions' identities* | property
3. The generic `BIG MAX` and `BIG MIN` have no identity, so an empty one raises `EmptyReduction`. *the library: reductions' identities* | property
4. `tests/simpleSum` asserts it for `BIG MIN`; `BIG MAX` raised under walk when measured. *the library: reductions' identities* | tests (and detail)
5. A reduction makes its identity at its own type (P-78). *the library: reductions' identities* | pointer

Overlap:
- 3: F-144 (the identity-less reductions are typed at their element type). Searched "EmptyReduction", "BIG MAX", "identity".

Checks: `simpleSum.fss` found, not run (S1). No SC finding.

Shape: one subject (the library: reductions' identities). Title: coercions carry zero and one but not a max's identity; the body serves it.
~~~

### F-73
- The map's line: F-73 · split: keeps "the checker: static-argument inference" (owner) · parts: "the checker: choice among a call's declarations" (3) to F-408; "the checker: numeral defaults and types" (5) to F-342 · defects: R-507 (6); R-506 (7) · refreshed.
- Shape: one subject. Disposition: split.
- Subjects of its claims: C-infer "the checker: static-argument inference", owner F-73 (claims 1, 2, 6, 7, 8); C-choice "the checker: choice among a call's declarations", owner F-408 (claims 3); C-num "the checker: numeral defaults and types", owner F-342 (claims 4, 5).
- A part goes to another entry: claim 3, subject "the checker: choice among a call's declarations", owner F-408, to F-408 (not in this chunk, chunk export).
- A part goes to another entry: claim 5, subject "the checker: numeral defaults and types", owner F-342, to F-342 (not in this chunk, chunk numerals).
- Defect: claim 6, ledger row 507.
- Defect: claim 7, ledger row 506.
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (in this chunk), F-55 (in this chunk), F-76 (not in this chunk, chunk overloading), F-78 (in this chunk), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (in this chunk), F-138 (not in this chunk, chunk integers), F-141 (in this chunk), F-143 (in this chunk), F-173 (in this chunk), F-271 (in this chunk), F-273 (in this chunk).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (not in this chunk, chunk numerals), F-74 (not in this chunk, chunk numerals), F-79 (not in this chunk, chunk numerals), F-118 (not in this chunk, chunk numerals), F-123 (not in this chunk, chunk numerals), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (not in this chunk, chunk numerals), F-263 (not in this chunk, chunk integers), F-304 (not in this chunk, chunk numerals), F-326 (not in this chunk, chunk integers), F-339 (not in this chunk, chunk numerals), F-340 (not in this chunk, chunk numerals), F-341 (not in this chunk, chunk numerals), F-342 (not in this chunk, chunk numerals), F-345 (not in this chunk, chunk numerals), F-347 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-402 (not in this chunk, chunk numerals), F-407 (not in this chunk, chunk numerals).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: role claim, fate move F-408
  - claim 4: fate stays
  - claim 5: role claim, fate move F-342
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-73 "The compiled checker infers a generic's static arguments with coercion"

Claims:
1. A type parameter that is the whole type of each parameter it occurs in takes the narrowest type that all its arguments convert into and its bound permits (P-74, P-49). *the checker: static-argument inference* | property
2. It looks among the arguments' types, their coercion targets and its bound, the bound only when a trait other than `Object` or `Any`. *the checker: static-argument inference* | detail
3. A coerced declaration ranks below one that needs no coercion; a tie among coerced ones is refused, "Ambiguous coercion", outside three cases. *the checker: overload choice with coercion* | property
4. A parameter fixed by numerals alone takes the narrowest default holding them. *the checker: numerals* | pointer (F-342)
5. Where tied declarations differ only at numeral positions, the checker reads the numeral as `ZZ32`, `ZZ64` or `ZZ` (P-173). *the checker: numerals* | property
6. The coercion attempt refuses a call with an untyped function argument (R-507). *the checker: static-argument inference* | defect (R-507)
7. It refuses a call beyond 64 combinations of candidate types (R-506). *the checker: static-argument inference* | defect (R-506)
8. Four tests. *the checker: static-argument inference* | tests

Overlap:
- 1: F-55, F-51, F-137 (walk's twin), F-173. Searched "narrowest", "P-74", "NatLitArgChecker".
- 3: F-349 (walk's choice among coerced declarations). Searched "Ambiguous coercion".
- 5: F-74, F-342, F-407 (P-173). Searched "P-173".
- 6: F-78 (R-507). Searched "row 507".
- 7: none found. Searched "row 506".

Checks: tests found; R-506, R-507 NEGATIVE-VERIFIED, agree (S2). No SC finding.

Shape: one subject (the checker: static-argument inference), with numeral and ranking rules beside it. Title: inference with coercion; the body serves it.
~~~

### F-78
- The map's line: F-78 · rewritten in place: "the checker: static-argument inference" (owner F-73) · defects: R-559 (6) · check: cites a thing that is gone · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-infer "the checker: static-argument inference", owner F-73 (claims 1, 2, 3, 4, 5, 6, 7).
- Defect: claim 6, ledger row 559.
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (in this chunk), F-55 (in this chunk), F-73 (in this chunk), F-76 (not in this chunk, chunk overloading), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (in this chunk), F-138 (not in this chunk, chunk integers), F-141 (in this chunk), F-143 (in this chunk), F-173 (in this chunk), F-271 (in this chunk), F-273 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-78 "The compiled checker instantiates a type parameter that nothing at a call fixes at the intersection of its upper bounds"

Claims:
1. A type parameter that nothing at a call fixes takes the intersection of its upper bounds, never `BottomType` (P-48). *the checker: static-argument inference* | property
2. Where the call has an expected type, its attempts are: subtyping without it, subtyping with it, coercion with it, coercion without it. *the checker: static-argument inference* | property
3. The second lets a call whose untyped function argument only the expected type fixes check, since the coercion attempt cannot (R-507). *the checker: static-argument inference* | property (R-507)
4. P-49 decides the first and the third; the second and the fourth are the instance-bound rung's choice (D4). *the checker: static-argument inference* | choice
5. An argument of intersection type fixes a parameter at the whole intersection (R-541). *the checker: static-argument inference* | property (R-541 fixed)
6. The run time has no class for an intersection, so such an instance dies as it loads (R-559). *the compiled runtime: intersection types* | defect (R-559)
7. `InferResultOnly*`, `InferContextKeepsFit`. *the checker: static-argument inference* | tests

Overlap:
- 1: F-84 (P-48 "the intersection of its upper bounds"), F-141 and F-143 (walk's twins), F-173, F-271. Searched "BottomType", "P-48", "intersection".
- 2: F-87 (contexts of the expected type). Searched "D4", "InferResultOnly".
- 3: F-73 (R-507). Searched "R-507".
- 4: none found. Searched "D4", "an agent's choice".
- 6: F-76 (R-559). Searched "R-559".

Checks: tests found; R-507 NEGATIVE-VERIFIED, 541 FIXED, 559 NEGATIVE-VERIFIED (S2). `Functionals.scala:962-966` does not hold the attempt order: cites a thing that is gone (SC, F-78; S2).

Shape: one subject (the checker: static-argument inference), with one run-time defect. Title: the instance at the bounds and the order of attempts; the body serves it.
~~~

### F-85
- The map's line: F-85 · rewritten in place: "the library: reductions, their identities and static arguments" (owner F-59) · cut: history 5 · defects: R-632 (2) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-reduce "the library: reductions, their identities and static arguments", owner F-59 (claims 1, 2, 3, 4, 5, 6).
- Claims to move out of the entry, by kind: history 5.
- Defect: claim 2, ledger row 632.
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (in this chunk), F-60 (in this chunk), F-81 (not in this chunk, chunk arrays), F-144 (in this chunk), F-159 (not in this chunk, chunk arrays), F-220 (in this chunk), F-221 (in this chunk), F-228 (in this chunk), F-229 (not in this chunk, chunk arrays), F-264 (not in this chunk, chunk arrays), F-285 (in this chunk), F-364 (in this chunk).
- Group of overlap O45, "Repairs in forms the library uses": one rung's repairs; with F-83 (not in this chunk, chunk arrays), F-84 (not in this chunk, chunk arrays).
- Group of overlap O49, "Fusion and the generic distribute": the fusion pairs, the method condition, the casts at the fallbacks; with F-242 (in this chunk), F-243 (in this chunk), F-248 (in this chunk), F-250 (not in this chunk, chunk comprises), F-253 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role evidence, serves 2, fate stays
  - claim 4: role claim, fate stays
  - claim 5: role history, fate cut
  - claim 6: role evidence, serves 2, 4, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-85, "In the interpreter's library, the rung's repairs of the generator, condition, reduction ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-2.md): F-85 · rewritten in place: "the library: reductions, their identities and static arguments" (owner F-59) · out: history 5.
- Now: F-85 · rewritten in place: "the library: reductions, their identities and static arguments" (owner F-59) · cut: history 5 · defects: R-632 (2) · refreshed.
- Claims:
  - c1 · choice · claim · the library: reductions, their identities and static arguments · The rung's repairs of the generator, condition, reduction and nested-generator declarations are in forms the library already uses. → stays
  - c2 · property · claim · the library: reductions, their identities and static arguments · `__bigOperator2`'s fused branch passes its result through `cast[\O0\]` (`FortressLibrary.fss:1670`), so the checker no longer types it `OR(I0,O0)` (R-632). → stays; description to R-632
  - c3 · pointer · evidence of c2 · the library: reductions, their identities and static arguments · No site of these declarations is on the distance. → stays
  - c4 · property · claim · the library: reductions, their identities and static arguments · Each `Condition` body that calls `cond` writes its static argument. → stays
  - c5 · history · history · the library: reductions, their identities and static arguments · The sites left were cleared by other work, held by F-250, F-93 (R-629) and F-144 (R-628). → cut; description to R-628, R-629
  - c6 · tests · evidence of c2, c4 · the library: reductions, their identities and static arguments · `GeneratorDeclarations.fss`, `NestedReductionFusion.fss`, and the distance stage. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-2.md`, F-85; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the rung's repairs are in forms the library uses, and the fused branch's cast (c1, c2); the body serves it.
~~~

### F-87
- The map's line: F-87 · rewritten in place: "the checker: the expected type" (owner) · check: cites a thing that is gone.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-expected "the checker: the expected type", owner F-87 (claims 1, 3, 4, 5, 7); S-infer "the specification: type inference", owner F-173 (claims 2); C-infer "the checker: static-argument inference", owner F-73 (claims 6).
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O31, "The expected type": the contexts that give a call its expected type; with F-56 (in this chunk), F-221 (in this chunk), F-364 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-87 "Besides the contexts that it already had ... the compiled checker gives a call its expected type in ..."

Claims:
1. The checker gives a call its expected type in an `if` without `else`, a block's last expression, a `typecase` clause, a juxtaposition, a repeated operator, a `label` body and its `exit` values, and another call's argument by retry. *the checker: expected type* | property
2. The inference chapter lists every context. *the specification: inference* | pointer
3. In a juxtaposition or repeated operator, the expression's expected type goes to the application it makes. *the checker: expected type* | property
4. The `label` contexts build P-50. *the checker: expected type* | pointer
5. At another call's argument it retries the enclosing call per declaration (P-51, F-221). *the checker: expected type* | pointer
6. F-226 and F-70 hold related rules. *the checker: static-argument inference* | pointer
7. `InferResultOnly*`, `Infer*Context`. *the checker: expected type* | tests

Overlap:
- 1: F-56 (expected type at `f(x)`, method calls, operators), F-221 (the retry), F-364. Searched "if` without `else", "expected type", "P-51".

Checks: tests found; `inference.tex` section found (S2). "The expected type" is no heading of `inference.tex`: cites a thing that is gone (SC, F-87; S2).

Shape: one subject (the checker: expected type). Title: the list of contexts; the body serves it.
~~~

### F-220
- The map's line: F-220 · merged into F-285: one line of the library that F-285 and F-228 cover · cut: property 2.
- Shape: one subject. Disposition: merged. Merged into F-285 (in this chunk): one line of the library that F-285 and F-228 cover.
- Subjects of its claims: L-reduce "the library: reductions, their identities and static arguments", owner F-59 (claims 1, 3, 4); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 2).
- Claims to move out of the entry, by kind: property 2.
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (in this chunk), F-60 (in this chunk), F-81 (not in this chunk, chunk arrays), F-85 (in this chunk), F-144 (in this chunk), F-159 (not in this chunk, chunk arrays), F-221 (in this chunk), F-228 (in this chunk), F-229 (not in this chunk, chunk arrays), F-264 (not in this chunk, chunk arrays), F-285 (in this chunk), F-364 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-285
  - claim 2: fate cut
  - claim 3: fate move F-285
  - claim 4: fate move F-285
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-220 "`__bigOperator`'s local function `body` declares its parameter's type"

1. `__bigOperator`'s local `body` is declared `body(i: I): L` in `Library/FortressLibrary.fss`. — *the library: big operator static arguments*; kind: **property**; overlap: F-228 ("the library types `__bigOperator`'s local function `body(i: I)` at the element type `I`"); checks: line found at `:1511` (scout).
2. The compiled checker accepts the line; the distance and count find no error there. — *the harness and the gate: distance and count*; kind: **property**; overlap: F-53 (distance and count at 0); checks: sound (scout).
3. F-228 holds how walk runs a reduction without a static argument. — kind: **pointer**.
4. Detail in `rung-walk-elements/REPORT.md` section 6. — kind: **pointer**.

- Shape: one subject (the library: big operator static arguments), with a copied gate count.
- Title: claim 1 with claim 2; the body serves it, and is mostly pointers.
~~~

### F-221
- The map's line: F-221 · rewritten in place: "the checker: the expected type" (owner F-87) · defects: R-705 (5) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-expected "the checker: the expected type", owner F-87 (claims 1, 2, 3, 4, 5, 6, 7).
- Defect: claim 5, ledger row 705.
- Group of overlap O31, "The expected type": the contexts that give a call its expected type; with F-56 (in this chunk), F-87 (in this chunk), F-364 (in this chunk).
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (in this chunk), F-60 (in this chunk), F-81 (not in this chunk, chunk arrays), F-85 (in this chunk), F-144 (in this chunk), F-159 (not in this chunk, chunk arrays), F-220 (in this chunk), F-228 (in this chunk), F-229 (not in this chunk, chunk arrays), F-264 (not in this chunk, chunk arrays), F-285 (in this chunk), F-364 (in this chunk).
- Group of overlap O37, "Reduction instantiation under walk": the declared type, the join, the bound and the open F-bound (R-510, R-705, R-716, R-717); with F-55 (in this chunk), F-114 (in this chunk), F-131 (not in this chunk, chunk integers), F-137 (in this chunk), F-141 (in this chunk), F-143 (in this chunk), F-144 (in this chunk), F-170 (not in this chunk, chunk arrays), F-228 (in this chunk), F-344 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role condition, fate stays
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-221 "The compiled checker retries a call written as another call's argument"

1. The checker retries an argument call against each enclosing declaration's parameter type, only where the enclosing call is not accepted otherwise. — *the checker: expected type and inference*; kind: **property**; overlap: F-87 ("by a retry of the enclosing call, another call's argument ... as P-51 decides (F-221)"); checks: sound (scout).
2. It builds P-51 under P-49, so a declaration that accepts the call as written is never passed over. — kind: **pointer** (to decisions).
3. A plain-bounded big operator, an argument of `__bigOperator`, takes the reduction's expected type; a self-bounded one takes it, else its body's. — *the checker: expected type and inference*; kind: **property**; overlap: F-59 (same sentence on plain and self-bounded big operators), F-364 (inference of an unwritten argument); checks: sound (scout).
4. A chain `a OPLUS b OPLUS c` that only the retry makes acceptable to a multifix declaration now runs it, not the binary one. — *the checker: expected type and inference*; kind: **property**; overlap: none found (searched "multifix"); checks: sound (scout).
5. Walk gives such an argument no expected type (R-705). — *walk: expected types*; kind: **defect** (R-705); overlap: none found (searched "R-705"); checks: R-705 NEGATIVE-VERIFIED, agrees (scout).
6. Gated by `InferCallArgument*` and `InferBigOperatorExpectedType`. — kind: **tests**; checks: found (scout).
7. Detail in `rung-argument-context` report and its `SKEPTIC.md`. — kind: **pointer**.

- Shape: one subject (the checker: expected type and inference), with a walk defect.
- Title: claim 1; the body serves it.
~~~

### F-242
- The map's line: F-242 · rewritten in place: "the library: reductions, their identities and static arguments" (owner F-59) · cut: history 7 · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-reduce "the library: reductions, their identities and static arguments", owner F-59 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Claims to move out of the entry, by kind: history 7.
- Group of overlap O49, "Fusion and the generic distribute": the fusion pairs, the method condition, the casts at the fallbacks; with F-85 (in this chunk), F-243 (in this chunk), F-248 (in this chunk), F-250 (not in this chunk, chunk comprises), F-253 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role requirement, fate stays
  - claim 6: fate stays
  - claim 7: role history, fate cut
  - claim 8: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-242 "`SUM`'s fusion pairs with `MAX` and `MIN` hold no site of the distance"

1. `SUM`'s fusion pairs with `MAX` and `MIN` hold no distance site. — *the library: reductions and fusion*; kind: **property**; overlap: F-243 ("The method condition and the generic `distribute` clear the fusion pairs' 6 (F-242)"); checks: sound (scout).
2. A `where` condition on each of `SumReduction`'s two `distribute` overloads clears their four unmet bounds. — *the library: reductions and fusion*; kind: **property**; overlap: F-250 ("the `where` conditions on `SumReduction`'s `distribute` overloads for `MAX` and `MIN`"); checks: sound (scout).
3. `ActualReduction`'s generic `distribute`, result over its own `K`, clears their two return-type errors. — *the library: reductions and fusion*; kind: **property**; overlap: F-250 ("the generic `distribute`"); checks: sound (scout).
4. The fusion pairs are `MaxSumReductionPair`, `MinSumReductionPair` and the two overloads, for one-pass max or min of sums. — *the library: reductions and fusion*; kind: **property**; overlap: none found (searched `MaxSumReductionPair`); checks: sound (scout).
5. The team's commented text with `PossibleReductionPair[\R\]` would only move the two errors to the generic. — *the library: reductions and fusion*; kind: **history**.
6. The fusion stays (P-151). — kind: **pointer** (to a decision).
7. R-433 is fixed, and F-250 gives the landing and test. — kind: **history**; checks: R-433 FIXED (scout).
8. Detail in two perf-probe reports. — kind: **pointer**.

- Shape: one subject (the library: reductions and fusion).
- Title: claims 1 to 3; the body serves it. No test named (scout).
~~~

### F-243
- The map's line: F-243 · merged into F-242: the history of the fusion pairs that F-242 holds · cut: history 1, 6 · refreshed.
- Shape: mostly history or plan. Disposition: merged. Merged into F-242 (in this chunk): the history of the fusion pairs that F-242 holds.
- Subjects of its claims: H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 1); L-reduce "the library: reductions, their identities and static arguments", owner F-59 (claims 2, 4, 6, 7); L-anylist "the library: AnyList and List", owner new (claims 3, 5).
- Claims to move out of the entry, by kind: history 1, 6.
- Group of overlap O49, "Fusion and the generic distribute": the fusion pairs, the method condition, the casts at the fallbacks; with F-85 (in this chunk), F-242 (in this chunk), F-248 (in this chunk), F-250 (not in this chunk, chunk comprises), F-253 (not in this chunk, chunk overloading).
- Group of overlap O50, "AnyList and List": the comprises ... where clause and conditional LexicographicOrder; with F-251 (not in this chunk, chunk comprises), F-255 (not in this chunk, chunk comprises).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role history, fate cut
  - claim 2: fate move F-242
  - claim 3: fate move F-242
  - claim 4: role condition, fate move F-242
  - claim 5: fate move F-242
  - claim 6: role history, fate cut
  - claim 7: fate move F-242
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-243 "The 13 errors that were filed as waiting on `where` clauses ... are all cleared"

1. The 13 distance errors filed as waiting on `where` clauses, at the gates of batches 15b and 16, are all cleared. — *the harness and the gate: distance and count*; kind: **history**.
2. The fusion pairs' 6 by the method condition and generic `distribute` (F-242). — *the library: reductions and fusion*; kind: **pointer**.
3. `AnyList`'s 4 by its `comprises ... where [\E\]` clause made live, its bodies respelled within `AnyList` (F-251). — *the library: AnyList*; kind: **pointer**.
4. 2 by a `cast` at `additiveIdentity`'s and `multiplicativeIdentity`'s fallbacks (R-436). — *the library: reductions and fusion*; kind: **history**; checks: R-436 is about walk's empty `SUM` ending in `CastError` (NEGATIVE-VERIFIED), cited here for a distance site (scout).
5. The list comparisons' site by conditional extension, `ZeroIndexed[\E\]` and element-wise `=` outside the condition (F-255; R-634). — *the library: AnyList*; kind: **pointer**; checks: R-634 FIXED (scout).
6. Library edits without new language would also have cleared 12 of them. — *the library: reductions and fusion*; kind: **history** (a counterfactual of the probe).
7. Detail in the where-clauses probe and batch 17's review. — kind: **pointer**.

- Shape: mostly history or plan.
- Title: claim 1, a history of 13 errors; the body is a breakdown that points to F-242, F-251, F-255 and F-85. No test named (scout).
~~~

### F-285
- The map's line: F-285 · rewritten in place: "the library: reductions, their identities and static arguments" (owner F-59) · cut: detail 4 · defects: R-1159 (10) · check: false today · check: see its claims file · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-reduce "the library: reductions, their identities and static arguments", owner F-59 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12).
- Claims to move out of the entry, by kind: detail 4.
- Defect: claim 10, ledger row 1159.
- Today's checks: false today; settled at the base: "the twelve components ... beside `List`'s two imports" are the fourteen..
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (not in this chunk, chunk export), F-43 (not in this chunk, chunk export), F-53 (not in this chunk, chunk export), F-54 (not in this chunk, chunk export), F-61 (not in this chunk, chunk runtime), F-66 (not in this chunk, chunk export), F-111 (not in this chunk, chunk export), F-245 (not in this chunk, chunk overloading), F-281 (not in this chunk, chunk overloading), F-287 (not in this chunk, chunk export), F-288 (not in this chunk, chunk export), F-289 (not in this chunk, chunk export), F-290 (not in this chunk, chunk export), F-295 (not in this chunk, chunk export), F-296 (not in this chunk, chunk overloading).
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (in this chunk), F-60 (in this chunk), F-81 (not in this chunk, chunk arrays), F-85 (in this chunk), F-144 (in this chunk), F-159 (not in this chunk, chunk arrays), F-220 (in this chunk), F-221 (in this chunk), F-228 (in this chunk), F-229 (not in this chunk, chunk arrays), F-264 (not in this chunk, chunk arrays), F-364 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role requirement, serves 1, fate stays
  - claim 4: role evidence, serves 1, fate cut
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role mechanism, serves 2, fate stays
  - claim 7: role evidence, serves 1, 2, fate stays
  - claim 8: role condition, serves 1, fate stays
  - claim 9: role requirement, serves 1, fate stays
  - claim 10: role condition, serves 9, fate stays
  - claim 11: role evidence, serves 1, 9, 10, fate stays
  - claim 12: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-285, "The interpreter's library writes the static argument of every clause form whose big ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-285 · split: keeps "the library: reductions, their identities and static arguments" (owner F-59) · parts: "walk: reduction instantiation" (9, 10) to F-228 · out: detail 4 · cut: copied gate value (7) · defects: R-824 (10) · check: false today.
- Now: F-285 · rewritten in place: "the library: reductions, their identities and static arguments" (owner F-59) · cut: detail 4 · defects: R-1159 (10) · check: false today · check: see its claims file · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: reductions, their identities and static arguments · The library writes the static argument of every clause form whose big operator's bound names its parameter, and of every list comprehension, in the components the distance checks. → stays
  - c2 · property · claim · the library: reductions, their identities and static arguments · `__bigOperator2`'s fused arm casts its result to `O0`. → stays
  - c3 · pointer · requirement of c1 · the library: reductions, their identities and static arguments · It follows P-78. → stays
  - c4 · detail · evidence of c1 · the library: reductions, their identities and static arguments · The sites: `BIG MIN[\ZZ32\]` in `upto` and `beyond`, `<|[\E\] ...|>` in `List`'s range subscript, `SUM[\T\]` and `SUM[\ZZ32\]` lines, `transpose`. → cut
  - c5 · property · condition of c1 · the library: reductions, their identities and static arguments · The clause forms left unwritten are of plain-bounded big operators (`BIG ||`, `BIG AND`, `BIG OR`), taken at their bound, or of `BIG LEXICO`, which has none. → stays
  - c6 · property · mechanism of c2 · the library: reductions, their identities and static arguments · The fused arm uses the library's cast device (F-264), as `__builtinFactory1`'s `N[\0\]` arm does. → stays
  - c7 · property · evidence of c1, c2 · the library: reductions, their identities and static arguments · So the distance holds no site of an unwritten argument or of the fused arm. → stays
  - c8 · pointer · condition of c1 · the library: reductions, their identities and static arguments · The checker now infers such an argument (F-364); the library's sites stay written. → stays
  - c9 · property · requirement of c1 · the library: reductions, their identities and static arguments · Under walk the written comprehension makes `List`'s strided subscript answer a `List[\E\]`. → stays
  - c10 · defect · condition of c9 · the library: reductions, their identities and static arguments · Under walk `PureList`'s strided subscript writes the argument too and answers a `List[\E\]`; compiled under the one library a pure list's range subscript is refused, since `PureList`'s api declares none (R-1159). → stays; description to R-1159
  - c11 · tests · evidence of c1, c9, c10 · the library: reductions, their identities and static arguments · Tests: the distance stage and three walk tests. → stays
  - c12 · pointer · evidence of c1 · the library: reductions, their identities and static arguments · Detail in `rung-body-arguments` report. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-285; a claim new at the base names its overlaps in its sentence.
- Checks: false today; settled at the base: "the twelve components ... beside `List`'s two imports" are the fourteen.
- Shape: one subject. Title: the library writes the static argument of every such clause form and list comprehension, and the fused arm's cast (c1, c2); the body serves it.
- Note: c9 and c10 say what the written argument means under walk, so they serve c1 and no longer move to F-228; R-824 is fixed at the base, and c10's compiled half is R-1159. c4's site list is cut: the distance stage (c7) gates the claim. c7, cut on 2026-11-24 as a copied gate value, is the claim's gate.
~~~

### F-344
- The map's line: F-344 · stays as it is: "walk: static-argument inference" (owner F-141) · refreshed (was split).
- Shape: several subjects. Disposition: stays.
- Subjects of its claims: W-infer "walk: static-argument inference", owner F-141 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Group of overlap O37, "Reduction instantiation under walk": the declared type, the join, the bound and the open F-bound (R-510, R-705, R-716, R-717); with F-55 (in this chunk), F-114 (in this chunk), F-131 (not in this chunk, chunk integers), F-137 (in this chunk), F-141 (in this chunk), F-143 (in this chunk), F-144 (in this chunk), F-170 (not in this chunk, chunk arrays), F-221 (in this chunk), F-228 (in this chunk).
- Group of overlap O68, "Walk's type text": a value's type name and ilk; with F-123 (not in this chunk, chunk numerals), F-328 (not in this chunk, chunk natives).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role requirement, fate stays
  - claim 3: role mechanism, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-344, "Under walk, a value of the four string objects is read at its trait where walk infers a static argument ..."

- Claims:
  1. [property] {walk: generic instantiation} Where walk infers a static argument, a value of `FlatString`, `CatString`, `EmptyString` or `SubString` is read as `String`, also inside tuple types.
  2. [property] {walk: type names and ilk} Walk's type text prints each of the four by its trait.
  3. [detail] {walk: generic instantiation} Told by its declaring component (`LanguageTypes.java:13-33`), at `EvaluatorBase`'s three reads and `FTraitOrObject.toString`.
  4. [property] {walk: generic instantiation} So `Cell("s")` is a `Cell[\String\]`, and `Cell(3)` a `Cell[\ZZ32\]`, `<|1, 2, 3|>` an `ArrayList[\ZZ32\]`.
  5. [pointer] Numbers need no such reading since the five are objects (F-379).
  6. [property] {walk: type names and ilk} The ilk still names a string object by its own name.
  7. [tests] {walk: generic instantiation} `tests/LanguageTypeInstancesWalk`.
  8. [pointer] Detail in `rung-walk-language-types/REPORT.md`.
- Overlaps:
  - 1, 4: F-123 ("`Cell(3)` is a `Cell[\ZZ32\]` (`tests/LanguageTypeInstancesWalk`" [Cell(]); F-74 (walk infers `Box(3)` at the value object); F-328 ("walk instantiates a generic at its trait (F-344)").
  - 6: F-328 claim 4 [ilk, FlatString].
- Checks: all found (scout 4). No stale finding.
- Shape: several subjects: walk: generic instantiation; walk: type names and ilk.
- Title: states both; the body serves it.
~~~

### F-364
- The map's line: F-364 · rewritten in place: "the checker: the expected type" (owner F-87) · defects: R-1008 (6); R-1007 (7); R-1015 (8) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-expected "the checker: the expected type", owner F-87 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12).
- Defect: claim 6, ledger row 1008.
- Defect: claim 7, ledger row 1007.
- Defect: claim 8, ledger row 1015.
- Group of overlap O31, "The expected type": the contexts that give a call its expected type; with F-56 (in this chunk), F-87 (in this chunk), F-221 (in this chunk).
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (in this chunk), F-60 (in this chunk), F-81 (not in this chunk, chunk arrays), F-85 (in this chunk), F-144 (in this chunk), F-159 (not in this chunk, chunk arrays), F-220 (in this chunk), F-221 (in this chunk), F-228 (in this chunk), F-229 (not in this chunk, chunk arrays), F-264 (not in this chunk, chunk arrays), F-285 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role requirement, fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: fate stays
  - claim 9: role evidence, fate stays
  - claim 10: role mechanism, fate stays
  - claim 11: role evidence, fate stays
  - claim 12: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-364, "The compiled checker instantiates a reduction that writes no static argument by its expected type ..."

- Claims:
  1. [property] {the checker: reduction inference} For a reduction with no written static argument, the checker first checks the call as written, then writes the argument as the expected type, then as the body's type, within the bounds, taking the first form that is accepted and converts.
  2. [property] {the checker: reduction inference} A reduction accepted as written is unchanged, and the elements are converted to the instance.
  3. [property] {the checker: reduction inference} A call's argument has no expected type where the call is accepted without one (P-51), so a reduction there runs at its body's type.
  4. [property] {the checker: reduction inference} `SUM`, `PROD`, `BIG MIN` and `BIG MAX` need no written static argument for the checker.
  5. [property] {the library: reduction sites} The library still writes it (F-285), and the model's one clause-form sum does not (F-59).
  6. [defect] {the checker: reduction inference} The two paths give such a reduction different instances at a method's return type, a field, a top-level variable and an assignment (R-1008).
  7. [defect] {the checker: reduction inference} A big operator with two or more static parameters is refused (R-1007).
  8. [defect] {the checker: reduction inference} Where the bound names its parameter, a type error in an unwritten reduction's body is reported as the big operator's refusal (R-1015).
  9. [history] {the checker: reduction inference} Observed once in copies without the argument: the library's two `BIG MIN` sites, its list comprehension and the model's sum give no error.
  10. [detail] {the checker: reduction inference} `reductionApplication` in `Functionals.scala`; `MicroGptFlat.fss:38`.
  11. [tests] {the checker: reduction inference} `InferBigOperatorSelfBound`; guards `InferBigOperatorExpectedType`, `InferBigOperatorUnwritten`.
  12. [pointer] Detail in `rung-static-argument-inferred/REPORT.md`.
- Overlaps:
  - 1, 4: F-59 ("the compiled checker takes an unwritten one from the reduction's expected type, else from the type of its body"); F-221 ("one whose bound names its parameter takes that type, else its body's (F-364)") [F-364, expected type].
  - 3: F-56, F-78 (expected type at a call) [expected type].
  - 5: F-285 ("The checker now infers such an unwritten argument itself (F-364); the library's sites stay written"); F-58 (line 38's sum) [F-364].
  - 6, 7, 8: none found [R-1008, R-1007, R-1015]; the skill's `revival-changes.md:122` on the two paths (scout 5).
- Checks: all found; R-731 FIXED, R-1007, R-1008 NEGATIVE-VERIFIED and 1015 NEGATIVE-BOUNDED, agree; line 38 not checked (scout 4). Stale lists a skill pointer (`sources.md` cites F-59 where F-364 is meant), not a finding on this entry.
- Shape: one subject (the checker: reduction inference), with defects and a library pointer.
- Title: states the rule; the body serves it.
~~~

### F-365
- The map's line: F-365 · split: keeps "the checker: the expected type" (owner F-87) · parts: "the checker: speed, memos and memory" (7) to F-65 · defects: R-1009, R-1010 (9); R-1012, R-1013 (10) · refreshed.
- Shape: one subject. Disposition: split.
- Subjects of its claims: C-expected "the checker: the expected type", owner F-87 (claims 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12); C-speed "the checker: speed, memos and memory", owner F-65 (claims 7).
- A part goes to another entry: claim 7, subject "the checker: speed, memos and memory", owner F-65, to F-65 (not in this chunk, chunk export).
- Defect: claim 9, ledger rows 1009, 1010.
- Defect: claim 10, ledger rows 1012, 1013.
- Group of overlap O67, "A generic function as a value": the arrow type that receives it, on each path; with F-367 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role claim, fate move F-65
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
  - claim 10: fate stays
  - claim 11: role evidence, fate stays
  - claim 12: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-365, "The compiled checker instantiates a reference to a generic function by the arrow type that receives it ..."

- Claims:
  1. [property] {the checker: generic function as value} A reference with one generic declaration, no written static arguments and an expected arrow type takes the static arguments that make its instance a subtype of that type.
  2. [property] {the checker: generic function as value} As an argument it is typed again in the retry with each candidate's parameter type (`retypable`).
  3. [property] {the checker: generic function as value} A static parameter that the arrow's domain does not fix is refused, with a message naming it.
  4. [property] {the checker: generic function as value} An arrow type that carries its own static parameters is a subtype of no arrow type and coerces to nothing.
  5. [property] {the checker: generic function as value} The applied value of an untyped binding is refused with a message.
  6. [property] {the checker: generic function as value} A function's own static parameter counts as unbound also where the kind environment holds its name for another declaration (`carriesOwnStaticParams`).
  7. [property] {the checker: memos} The memo of normalized arrow types keys an arrow type by its static parameters too.
  8. [plan] {the checker: generic function as value} No test compiles the model's row-lift form, `rows(rmsn, x)`, a generic callee whose sizes its other argument fixes.
  9. [defect] {the checker: generic function as value} A name with several declarations of which one is generic (R-1009), and an untyped binding never applied (R-1010), are still refused or stopped.
  10. [defect] {the checker: generic function as value} A reference at a non-arrow expected type (R-1012) and a generic trait's functional method passed inside the trait (R-1013) are accepted and dead at run time.
  11. [tests] {the checker: generic function as value} Four tests, `GenericFunctionAsValue*`.
  12. [pointer] Detail in `rung-static-argument-inferred/REPORT.md`, step 2.
- Overlaps:
  - 1: F-367 (walk's side: "Under walk a generic function is a value, received at the arrow type of its parameter or variable" [F-367, generic function]); the skill's `compiler.md:154` (scout 5).
  - 6: F-384 ("The code generator's kind environment holds the static parameters in scope", another phase) [kind env].
  - 7: F-235 (the checker's memos) [memo]; none for the arrow memo.
  - 9, 10: none found [R-1009, R-1010, R-1012, R-1013].
- Checks: all found; `instantiatedReference` not grepped; R-758 FIXED, 1009, 1010, 1012, 1013 NEGATIVE-VERIFIED, agree (scout 4). No stale finding.
- Shape: one subject (the checker: generic function as value), with a memo claim (7).
- Title: states the rule and the refusal; the body serves it.
~~~

### F-114
- The map's line: F-114 · rewritten in place: "the harness: the specification's examples" (owner) · defects: R-424 (4) · check: false today, unsettled, to investigate · check: see its claims file · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: H-specex "the harness: the specification's examples", owner F-114 (claims 1, 2, 3, 4, 5).
- Defect: claim 4, ledger row 424.
- Today's checks: false today; settled at the base: the counts 135 and five. Open: whether the five examples of c4 pass by walk's open parameter or by F-228's join.; unsettled, to investigate.
- Group of overlap O37, "Reduction instantiation under walk": the declared type, the join, the bound and the open F-bound (R-510, R-705, R-716, R-717); with F-55 (in this chunk), F-131 (not in this chunk, chunk integers), F-137 (in this chunk), F-141 (in this chunk), F-143 (in this chunk), F-144 (in this chunk), F-170 (not in this chunk, chunk arrays), F-221 (in this chunk), F-228 (in this chunk), F-344 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role requirement, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-harness.md, word for word:

~~~
## F-114, "`ant testSpecData` runs 130 of the specification's 135 extracted examples under walk, as ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-harness.md): F-114 · split: keeps "the harness: the specification's examples" (owner) · parts: "walk: static-argument inference" (4) to F-141 · check: false today, unsettled.
- Now: F-114 · rewritten in place: "the harness: the specification's examples" (owner) · defects: R-424 (4) · check: false today, unsettled, to investigate · check: see its claims file · refreshed (was split).
- Claims:
  - c1 · property · claim · the harness: the specification's examples · `ant testSpecData` runs 130 of the specification's 135 extracted examples under walk, as a gate step, and all 130 pass. → stays
  - c2 · property · condition of c1 · the harness: the specification's examples · `SpecDataJUTest` runs `basic`, `preliminaries` and `advanced`, not `library/`'s five, and `testFast` excludes it. → stays
  - c3 · pointer · requirement of c1 · the harness: the specification's examples · It builds P-124. → stays
  - c4 · property · condition of c1 · the harness: the specification's examples · Five examples write no static argument on a generic big operator with an F-bound and pass only because walk leaves it open (F-143; R-424 fixed). → stays; description to R-424
  - c5 · pointer · evidence of c1 · the harness: the specification's examples · The count and time are in the last gate's `summary.txt`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-harness.md`, F-114; a claim new at the base names its overlaps in its sentence.
- Checks: false today; unsettled, to investigate; settled at the base: the counts 135 and five. Open: whether the five examples of c4 pass by walk's open parameter or by F-228's join.
- Shape: one subject. Title: `testSpecData` runs 130 of the 135 examples under walk, and all pass (c1); the body serves it.
- Note: c4 limits c1's "all pass" (five pass only because walk leaves a parameter open), so it stays and no longer moves to F-141.
~~~

### F-137
- The map's line: F-137 · rewritten in place: "walk: static-argument inference" (owner F-141) · defects: R-509 (5); R-510, R-511 (6); no row named (7) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: W-infer "walk: static-argument inference", owner F-141 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 5, ledger row 509.
- Defect: claim 6, ledger rows 510, 511.
- Defect: claim 7, ledger row .
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (in this chunk), F-55 (in this chunk), F-73 (in this chunk), F-76 (not in this chunk, chunk overloading), F-78 (in this chunk), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-138 (not in this chunk, chunk integers), F-141 (in this chunk), F-143 (in this chunk), F-173 (in this chunk), F-271 (in this chunk), F-273 (in this chunk).
- Group of overlap O37, "Reduction instantiation under walk": the declared type, the join, the bound and the open F-bound (R-510, R-705, R-716, R-717); with F-55 (in this chunk), F-114 (in this chunk), F-131 (not in this chunk, chunk integers), F-141 (in this chunk), F-143 (in this chunk), F-144 (in this chunk), F-170 (not in this chunk, chunk arrays), F-221 (in this chunk), F-228 (in this chunk), F-344 (in this chunk).
- Group of overlap O78, "Walk's dispatch and inference for generic methods": R-1134, R-21, R-744; with F-26 (not in this chunk, chunk overloading), F-141 (in this chunk), F-248 (in this chunk), F-253 (not in this chunk, chunk overloading), F-405 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role requirement, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-137, "Under `walk`, a generic call's static arguments are inferred with coercion"

- Claims:
  - c1 · property · walk: static argument inference · Under walk a generic call's static arguments are inferred with coercion by P-74's promotion, also for the declaration an overloaded call chooses (P-46).
  - c2 · property · walk: static argument inference · A lone type parameter takes the narrowest of its arguments' run-time types, their coercion targets and its bounds that admits every argument.
  - c3 · detail · walk: static argument inference · So `ZZ32` with `ZZ64` gives `ZZ64`, and `ZZ64` with `RR64` gives the declared bound.
  - c4 · property · walk: static argument inference · With no narrowest candidate it takes its bound where every argument is below it (F-141), else the join.
  - c5 · defect · walk: static argument inference · Since walk promotes from run-time types, the two paths instantiate differently where a static type is wider than its value (R-509).
  - c6 · defect · walk: static argument inference · The rule misses a static argument that only the result mentions, at a typed binding (R-510), and a varargs or tuple parameter over mixed widths (R-511).
  - c7 · defect · walk: static argument inference · By inference, not measured, it misses a `ZZ32`-fitting numeral for a parameter whose bound a `ZZ32` neither extends nor coerces into (P-76).
  - c8 · tests · walk: static argument inference · Gated by `InferCoercionRungK.fss`.
  - c9 · pointer · · Detail in `rung-inference-walk/REPORT.md`.
- Overlap:
  - c1: F-55 ("Static arguments are inferred with coercion on both paths ... F-137 walk's"), F-73 (the checker's rule), F-173 (the specification's rule). Searched `InferCoercionRungK`, `P-74`, `narrowest`.
  - c2: F-141 (the lone type parameter's definition), F-73, F-173 (the same rule for the checker and the specification). Searched `lone type parameter`, `narrowest`.
  - c4: F-141 (whole claim). Searched `its bound`.
  - c5: none found (searched `row 509`).
  - c6: F-55 (R-510's program), F-92 (R-511). Searched `row 510`, `row 511`.
  - c7: none found (searched `P-76`).
- Checks: no finding. Scout: the test found; R-509, R-510, R-511 agree. History (scout's Words): applied at the curator's word "apply all the improvements drafted", 2026-10-22, without review of each change.
- Shape: one subject. Title: walk infers with coercion; the body serves it.
~~~

### F-141
- The map's line: F-141 · split: keeps "walk: static-argument inference" (owner) · parts: "walk: reduction instantiation" (6, 7) to F-228 · cut: plan 14 · defects: R-591, R-616 (10); R-612 (11); R-587 (12); R-589 (13) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: W-infer "walk: static-argument inference", owner F-141 (claims 1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 13, 14, 15, 16); W-reduce "walk: reduction instantiation", owner F-228 (claims 6, 7).
- A part goes to another entry: claims 6, 7, subject "walk: reduction instantiation", owner F-228, to F-228 (in this chunk).
- Claims to move out of the entry, by kind: plan 14.
- Defect: claim 10, ledger rows 591, 616.
- Defect: claim 11, ledger row 612.
- Defect: claim 12, ledger row 587.
- Defect: claim 13, ledger row 589.
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (in this chunk), F-55 (in this chunk), F-73 (in this chunk), F-76 (not in this chunk, chunk overloading), F-78 (in this chunk), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (in this chunk), F-138 (not in this chunk, chunk integers), F-143 (in this chunk), F-173 (in this chunk), F-271 (in this chunk), F-273 (in this chunk).
- Group of overlap O37, "Reduction instantiation under walk": the declared type, the join, the bound and the open F-bound (R-510, R-705, R-716, R-717); with F-55 (in this chunk), F-114 (in this chunk), F-131 (not in this chunk, chunk integers), F-137 (in this chunk), F-143 (in this chunk), F-144 (in this chunk), F-170 (not in this chunk, chunk arrays), F-221 (in this chunk), F-228 (in this chunk), F-344 (in this chunk).
- Group of overlap O78, "Walk's dispatch and inference for generic methods": R-1134, R-21, R-744; with F-26 (not in this chunk, chunk overloading), F-137 (in this chunk), F-248 (in this chunk), F-253 (not in this chunk, chunk overloading), F-405 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role claim, fate move F-228
  - claim 7: role claim, fate move F-228
  - claim 8: fate stays
  - claim 9: fate stays
  - claim 10: fate stays
  - claim 11: fate stays
  - claim 12: fate stays
  - claim 13: fate stays
  - claim 14: role history, fate cut
  - claim 15: role evidence, fate stays
  - claim 16: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-141, "Under `walk`, a type parameter that nothing at a call fixes takes its declared bound"

- Claims:
  - c1 · property · walk: static argument inference · Under walk a type parameter that nothing at a call fixes takes its declared bound.
  - c2 · pointer · · It builds P-48.
  - c3 · property · walk: static argument inference · A lone one with no narrowest candidate takes its bound where every argument is below it, else the join (F-137).
  - c4 · property · walk: static argument inference · A parameter seen only in function domains an odd number of arrows deep is bounded from above and takes the meet of its bound and the arguments' bounds.
  - c5 · pointer · · An F-bounded parameter stays open (F-143).
  - c6 · property · walk: reduction instantiation · A reduction or comprehension with no static argument is fixed by its value's declared type, else its elements' join (F-228).
  - c7 · choice · walk: reduction instantiation · That rule is the coordinator's call.
  - c8 · choice · walk: static argument inference · By default D3, a parameter that only another fixed parameter's bound mentions takes that parameter's instance (R-592).
  - c9 · choice · walk: static argument inference · By default D5, a lone one whose bound mentions a static parameter takes the arguments' narrowest common supertype, never its bound.
  - c10 · defect · walk: static argument inference · Two bounds walk cannot meet (R-591), and two upper bounds from two function arguments (R-616), fail.
  - c11 · defect · walk: static argument inference · A bound only from above that mentions another static parameter keeps `Bottom` (R-612).
  - c12 · defect · walk: static argument inference · A parameter that only an untyped function expression's result fixes takes `Bottom` (R-587).
  - c13 · defect · walk: static argument inference · A generic is passed over at dispatch when its arguments have several minimal common supertypes (R-589).
  - c14 · plan · walk: static argument inference · R-589's repair changes which declaration runs, and is the curator's to decide.
  - c15 · tests · walk: static argument inference · Gated by `tests/Infer*Walk.fss`.
  - c16 · pointer · · Detail in `rung-walk-instance`, `rung-walk-elements`, `rung-walk-meet` reports.
- Overlap:
  - c1: the skill (revival-changes.md:68, P-48); F-78 (the checker's rule: the intersection of upper bounds); F-55 ("a parameter that nothing fixes takes `Any`"); F-173. Searched `its bound`, `declared bound`.
  - c3: F-137 (whole), F-173 ("at its bound where no argument type is narrowest, on both paths"). Searched `lone type parameter`, `narrowest`.
  - c4: none found (searched `arrows deep`, `meet of its declared bound`).
  - c6: F-228 (whole), F-143. Searched `reduction or comprehension`.
  - c7: F-228 ("decision 6"); none other found (searched `coordinator's call`: F-239 uses it for another subject).
  - c8, c9: none found (searched `D3`, `D5`, `row 592`).
  - c10, c11: none found (searched `row 591`, `row 612`, `row 616`).
  - c12: F-173 ("the return type `BottomType` that walk gives a function expression that declares none (R-587)"). Searched `row 587`, `BottomType`.
  - c13: none found (searched `row 589`).
- Checks: no finding. Scout: tests found; R-587, R-589, R-591, R-592, R-612, R-616 agree.
- Shape: several subjects (walk: static argument inference; walk: reduction instantiation), with choices and a decision to take. Title: an unfixed parameter takes its bound; the body serves it but carries F-137's and F-228's rules and five defects.
~~~

### F-143
- The map's line: F-143 · merged into F-141: the exception, an F-bounded parameter left open, of F-141's rule; its reduction claims go to F-228 · parts: "walk: reduction instantiation" (2, 3) to F-228 · defects: R-716 (3); R-663 (4); R-825 (6) · refreshed.
- Shape: one subject. Disposition: merged. Merged into F-141 (in this chunk): the exception, an F-bounded parameter left open, of F-141's rule; its reduction claims go to F-228.
- Subjects of its claims: W-infer "walk: static-argument inference", owner F-141 (claims 1, 4, 5, 6, 7, 8); W-reduce "walk: reduction instantiation", owner F-228 (claims 2, 3).
- A part goes to another entry: claims 2, 3, subject "walk: reduction instantiation", owner F-228, to F-228 (in this chunk).
- Defect: claim 3, ledger row 716.
- Defect: claim 4, ledger row 663.
- Defect: claim 6, ledger row 825.
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (in this chunk), F-55 (in this chunk), F-73 (in this chunk), F-76 (not in this chunk, chunk overloading), F-78 (in this chunk), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (in this chunk), F-138 (not in this chunk, chunk integers), F-141 (in this chunk), F-173 (in this chunk), F-271 (in this chunk), F-273 (in this chunk).
- Group of overlap O37, "Reduction instantiation under walk": the declared type, the join, the bound and the open F-bound (R-510, R-705, R-716, R-717); with F-55 (in this chunk), F-114 (in this chunk), F-131 (not in this chunk, chunk integers), F-137 (in this chunk), F-141 (in this chunk), F-144 (in this chunk), F-170 (not in this chunk, chunk arrays), F-221 (in this chunk), F-228 (in this chunk), F-344 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-141
  - claim 2: role claim, fate move F-228
  - claim 3: role claim, fate move F-228
  - claim 4: fate move F-141
  - claim 5: role evidence, fate move F-141
  - claim 6: fate move F-141
  - claim 7: role evidence, fate move F-141
  - claim 8: fate move F-141
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-143, "Under walk, a type parameter whose bound mentions itself ... is left open"

- Claims:
  - c1 · property · walk: open F-bounded parameter · Under walk an F-bounded type parameter that nothing at a call fixes is left open, printed `OPEN`, below every type.
  - c2 · property · walk: reduction instantiation · A reduction or comprehension is first instantiated by its declared type or its elements' join (F-228), so the open parameter reaches only the cases neither fixes.
  - c3 · defect · walk: reduction instantiation · An empty `SUM` or `PROD` that no declared type directs takes `ZZ32`'s identity whatever its body's type (R-716).
  - c4 · defect · walk: open F-bounded parameter · Among overloads, a tuple, arrow or generic type holding the open type admits no more than at `BottomType`, so `pick(x: (T,T))` does not take `(1, 2)` beside `pick(x: Any)` (R-663, contested).
  - c5 · detail · walk: open F-bounded parameter · In a skeptic's probe, a method over an open `T` was the most specific and chosen for every argument; no gated test holds it.
  - c6 · defect · walk: open F-bounded parameter · A list comprehension at such an open parameter, and `List`'s strided range subscript on such a list, end in `CastError` at `List.fss:179` (R-825, contested).
  - c7 · tests · walk: open F-bounded parameter · Gated by `InferUnfixedFBoundedWalk`, `OpenTupleDispatchWalk`, `OpenParameterListComprehensionWalk`.
  - c8 · pointer · · Detail in `rung-walk-open-param` and `rung-body-arguments` reports.
- Overlap:
  - c1: the skill (revival-changes.md:68, SKILL.md "Under walk, one whose bound names the parameter itself stays open"); F-141 c5, F-228 ("an F-bounded parameter stays open"); F-114 (examples pass by the open parameter). Searched `F-bound`, `OPEN`, `stays open`.
  - c2: F-228 (whole), F-141 c6. Searched `elements' join`.
  - c3: F-228 (R-716). Searched `row 716`.
  - c4: none found (searched `row 663`).
  - c6: none found (searched `row 825`, `List.fss:179`).
- Checks: no finding. Scout: tests found; `List.fss:179` is the cast line; R-663, R-825 CONTESTED and 716 NEGATIVE-VERIFIED agree, contested stated. Stale lists for F-114 that its examples may now pass by F-228's join, unsettled.
- Shape: one subject, with F-228's rule repeated (c2, c3). Title: an F-bounded parameter is left open; the body serves it.
~~~

### F-144
- The map's line: F-144 · split: keeps "walk: reduction instantiation" (owner F-228) · parts: "the library: reductions, their identities and static arguments" (1, 4) to F-59 · defects: R-665 (3) · check: a ledger row's status disagrees · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: L-reduce "the library: reductions, their identities and static arguments", owner F-59 (claims 1, 4); W-reduce "walk: reduction instantiation", owner F-228 (claims 2, 3, 5, 6, 7, 8, 9).
- A part goes to another entry: claims 1, 4, subject "the library: reductions, their identities and static arguments", owner F-59, to F-59 (in this chunk).
- Defect: claim 3, ledger row 665.
- Today's checks: a ledger row's status disagrees.
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (in this chunk), F-60 (in this chunk), F-81 (not in this chunk, chunk arrays), F-85 (in this chunk), F-159 (not in this chunk, chunk arrays), F-220 (in this chunk), F-221 (in this chunk), F-228 (in this chunk), F-229 (not in this chunk, chunk arrays), F-264 (not in this chunk, chunk arrays), F-285 (in this chunk), F-364 (in this chunk).
- Group of overlap O37, "Reduction instantiation under walk": the declared type, the join, the bound and the open F-bound (R-510, R-705, R-716, R-717); with F-55 (in this chunk), F-114 (in this chunk), F-131 (not in this chunk, chunk integers), F-137 (in this chunk), F-141 (in this chunk), F-143 (in this chunk), F-170 (not in this chunk, chunk arrays), F-221 (in this chunk), F-228 (in this chunk), F-344 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate move F-59
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role claim, fate move F-59
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-144, "The identity-less reductions are typed at their element type"

- Claims:
  - c1 · property · the library: identity-less reductions · `AssociativeReduction[\R\]` lifts to `Maybe[\R\]`, and its `simpleJoin` and every `lift` take `R`.
  - c2 · property · walk: identity-less reductions · Walk refuses at load a reduction extending `AssociativeReduction` whose `simpleJoin` is at `Any`.
  - c3 · defect · walk: identity-less reductions · One with static parameters escapes that check and stops at its first join (R-665).
  - c4 · property · the library: identity-less reductions · A static argument that names the lifted type is `Maybe[\R\]`; with `AnyMaybe` the program stops under walk.
  - c5 · property · walk: identity-less reductions · With the element type unwritten, `BIG MINMAX` and the four tuple forms run under walk.
  - c6 · pointer · · A plain-bounded monoid operator with no static argument is instantiated as F-228 says, so `List`'s `BIG CONCAT` runs.
  - c7 · detail · walk: identity-less reductions · `BIG SQCUP` and `BIG SQCAP` ran in one measurement each with no test; `PrefixSet`'s `BIG UNION` and `PureList`'s `BIG CONCAT` were not measured.
  - c8 · tests · walk: identity-less reductions · Gated by `UnwrittenBigMinMaxWalk`, `UnwrittenTupleMinMaxWalk`, `UnwrittenBigOperatorsWalk`, `UnwrittenComprehensionElementsWalk`, `ReductionSimpleJoinAtAnyWalk`.
  - c9 · pointer · · Detail in `rung-reduction-types` and `rung-walk-elements` reports.
- Overlap:
  - c1: F-85 ("how the reductions without an identity are typed at their element type (R-628)"); the skill (revival-changes.md:130). Searched `AssociativeReduction`, `simpleJoin`, `identity`.
  - c2: none found (searched `simpleJoin`, `ReductionSimpleJoinAtAny`).
  - c3: F-145 (R-665: generic objects skip the cover check). Searched `row 665`.
  - c4: none found (searched `AnyMaybe`: F-44 names it for another subject).
  - c5: none found (searched `BIG MINMAX`, `MIN_MAX`).
- Checks: stale: "R-665's text is about the load check of an inherited abstract method that 'skips generic objects'; the entry cites it for a reduction with static parameters that 'stops at its first join'. Kind: a ledger row's status disagrees. Source: scout-landed-1.md, F-144, Exists."
- Shape: several subjects (the library: identity-less reductions; walk: identity-less reductions). Title: the reductions are typed at the element type; the body serves it.
~~~

### F-228
- The map's line: F-228 · rewritten in place: "walk: reduction instantiation" (owner) · defects: R-716 (8); R-717 (9); R-510, R-705 (10) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: W-reduce "walk: reduction instantiation", owner F-228 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12).
- Defect: claim 8, ledger row 716.
- Defect: claim 9, ledger row 717.
- Defect: claim 10, ledger rows 510, 705.
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (in this chunk), F-60 (in this chunk), F-81 (not in this chunk, chunk arrays), F-85 (in this chunk), F-144 (in this chunk), F-159 (not in this chunk, chunk arrays), F-220 (in this chunk), F-221 (in this chunk), F-229 (not in this chunk, chunk arrays), F-264 (not in this chunk, chunk arrays), F-285 (in this chunk), F-364 (in this chunk).
- Group of overlap O37, "Reduction instantiation under walk": the declared type, the join, the bound and the open F-bound (R-510, R-705, R-716, R-717); with F-55 (in this chunk), F-114 (in this chunk), F-131 (not in this chunk, chunk integers), F-137 (in this chunk), F-141 (in this chunk), F-143 (in this chunk), F-144 (in this chunk), F-170 (not in this chunk, chunk arrays), F-221 (in this chunk), F-344 (in this chunk).
- Sent here by the map: claims 9, 10 of F-131 (not in this chunk, chunk integers), subject "walk: reduction instantiation", owner F-228.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role requirement, fate stays
  - claim 7: role condition, fate stays
  - claim 8: fate stays
  - claim 9: fate stays
  - claim 10: fate stays
  - claim 11: role evidence, fate stays
  - claim 12: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-228, "Under walk, a reduction or a comprehension that writes no static argument instantiates its big operator"

- Claims:
  - c1 · property · walk: reduction instantiation · Under walk a reduction or comprehension with no static argument instantiates its big operator by a declared type, else its elements' join, else its bound, an F-bounded parameter staying open.
  - c2 · pointer · · It builds P-48.
  - c3 · property · walk: reduction instantiation · The declared type is a local variable's or a function's declared return type, also where the clause form ends a block; eight other contexts do not direct it.
  - c4 · property · walk: reduction instantiation · Otherwise the clauses run once into `__elemsOf`, which keeps the elements in order at their join, and the reduction runs over them, each body once.
  - c5 · property · walk: reduction instantiation · A type or join that does not fit falls back to the bound, or open for an F-bound (F-143), so a `SUM` of `ZZ32` and `RR64` runs each `+` at its operands' types.
  - c6 · property · the library: big operator bodies · So instantiated, the library types `__bigOperator`'s local `body(i: I)` at the element type `I`.
  - c7 · history · walk: reduction instantiation · A big operator whose declared result is a trait of its own is read through the trait it extends (R-718, fixed).
  - c8 · defect · walk: reduction instantiation · An empty clause form that no declared type directs takes its bound or stays open (R-716).
  - c9 · defect · walk: reduction instantiation · A comprehension that no declared type reaches is built at its elements' join, which a declared `List[\Shape\]` of `Circle`s refuses (R-717).
  - c10 · defect · walk: reduction instantiation · A clause form that is a call's argument gets no declared type (R-510, R-705).
  - c11 · tests · walk: reduction instantiation · Gated by seven tests, `UnwrittenListMapComprehensionWalk` to `UserBigOperatorResultTraitWalk`.
  - c12 · pointer · · Detail in `rung-walk-elements/REPORT.md` (decision 6) and `rung-walk-overload-if/REPORT.md`.
- Overlap:
  - c1: F-141 ("A reduction or comprehension that writes no static argument fixes its big operator's parameter by the declared type of its value, else by its elements' join (F-228)"), F-143, F-144, the skill (SKILL.md and revival-changes.md:122). Searched `reduction or comprehension`, `join of`, `elements' join`.
  - c3: the skill (revival-changes.md:122). Searched `declared return type`.
  - c4: none found (searched `__elemsOf`).
  - c5: F-143 (open F-bound reaches only these cases). Searched `F-bound`.
  - c6: none found (searched `__bigOperator`: F-85 names `__bigOperator2`'s fused branch, another subject).
  - c8: F-143 ("an empty `SUM` or `PROD` that no declared type directs, which takes `ZZ32`'s identity", R-716). Searched `row 716`.
  - c9: none found (searched `row 717`).
  - c10: F-137 (R-510), F-221 ("Walk gives such an argument no expected type (R-705)"), F-55 (R-510). Searched `row 510`, `row 705`.
- Checks: no finding. Scout: tests found; R-510, R-705, R-716, R-717 agree, 718 FIXED agrees.
- Shape: one subject (walk: reduction instantiation). Title: the three-step instantiation; the body serves it.
~~~

### F-248
- The map's line: F-248 · merged into F-242: a probe of the generic distribute beside F-242's fusion pairs · defects: R-21 (3); R-744 (5) · refreshed.
- Shape: mostly history or plan. Disposition: merged. Merged into F-242 (in this chunk): a probe of the generic distribute beside F-242's fusion pairs.
- Subjects of its claims: L-reduce "the library: reductions, their identities and static arguments", owner F-59 (claims 1, 2, 5, 6); W-domains "walk: dispatch on declared domains", owner F-26 (claims 3, 4).
- Defect: claim 3, ledger row 21.
- Defect: claim 5, ledger row 744.
- Group of overlap O49, "Fusion and the generic distribute": the fusion pairs, the method condition, the casts at the fallbacks; with F-85 (in this chunk), F-242 (in this chunk), F-243 (in this chunk), F-250 (not in this chunk, chunk comprises), F-253 (not in this chunk, chunk overloading).
- Group of overlap O78, "Walk's dispatch and inference for generic methods": R-1134, R-21, R-744; with F-26 (not in this chunk, chunk overloading), F-137 (in this chunk), F-141 (in this chunk), F-253 (not in this chunk, chunk overloading), F-405 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-242
  - claim 2: fate move F-242
  - claim 3: fate move F-242
  - claim 4: role evidence, fate move F-242
  - claim 5: fate move F-242
  - claim 6: fate move F-242
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-248, "Under walk, the team's generic `distribute` over `K`, with the `Any` method gone, keeps every fused answer"

- Claims:
  - c1 · property · the library: generic distribute · Under walk the team's generic `distribute` over `K`, the `Any` method gone, keeps every fused answer.
  - c2 · property · the library: generic distribute · `GeneratorDeclarations` and microGPT's quick pair keep their answers, and `MAX`/`MIN` over `SUM` and `SUM` over `PROD` still fuse.
  - c3 · defect · walk: generic method inference · A `SUM` of `SUM`s over a generator of generators stops without walk's inference of a generic method's static arguments (R-21).
  - c4 · history · walk: generic method inference · With that inference, on the tree that holds both, `NestedReductionFusion`'s `SUM` of `SUM`s is 11.
  - c5 · defect · the library: generic distribute · The team's explicit `r.distribute[\L1\](q)` stops every fused pair (R-744).
  - c6 · pointer · · Detail in `perf-probes/generic-distribute/REPORT.md` section 5.
- Overlap:
  - c1, c2: F-242 (`ActualReduction`'s generic `distribute`, clearing the fusion pairs' errors), F-243, F-250 (the library edits of the generic `distribute`), F-85 (`GeneratorDeclarations` and `NestedReductionFusion` run the arm fused). Searched `distribute`, `fus`.
  - c3: F-253 ("This inference lets the team's generic `distribute` over `K` run nested reductions under walk (F-248)"); F-20 cites R-21 for "Cannot unify". Searched `row 21`, `NestedReductionFusion`.
  - c5: F-405 (R-744, for another subject). Searched `row 744`.
- Checks: no finding. Scout: no "Gated by" list; `GeneratorDeclarations.fss`, `NestedReductionFusion.fss` and the quick pair found; R-744 agrees. R-21 is stated as open in c3 while c4 says the tree holds the inference (F-253); the scout did not check R-21.
- Shape: mostly history or plan (a probe's result), with two subjects (the library: generic distribute; walk: generic method inference). Title: the generic `distribute` keeps every fused answer; the body serves it, but c3 depends on F-253's later inference.
~~~

### F-367
- The map's line: F-367 · rewritten in place: "walk: a generic function as a value" (owner) · defects: R-1012, R-1021 (5); R-1018 (8); R-1020 (9) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: W-genval "walk: a generic function as a value", owner F-367 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12).
- Defect: claim 5, ledger rows 1021, 1012.
- Defect: claim 8, ledger row 1018.
- Defect: claim 9, ledger row 1020.
- Group of overlap O67, "A generic function as a value": the arrow type that receives it, on each path; with F-365 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role condition, serves 2, fate stays
  - claim 4: role condition, serves 2, fate stays
  - claim 5: role condition, serves 4, fate stays
  - claim 6: role claim, fate stays
  - claim 7: fate gone
  - claim 8: role condition, serves 2, fate stays
  - claim 9: role condition, serves 1, fate stays
  - claim 10: role mechanism, serves 2, fate stays
  - claim 11: role evidence, serves 1, 2, fate stays
  - claim 12: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-367, "Under walk a generic function is a value, received at the arrow type of its parameter or ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-367 · rewritten in place: "walk: a generic function as a value" (owner) · out: detail 10 · defects: R-1021 (5); R-1019 (7); R-1018 (8); R-1020 (9).
- Now: F-367 · rewritten in place: "walk: a generic function as a value" (owner) · defects: R-1012, R-1021 (5); R-1018 (8); R-1020 (9) · refreshed.
- Claims:
  - c1 · property · claim · walk: a generic function as a value · Under walk a function with static parameters has a type of its own as a value (`FTypeGenericArrow`), below `Any` and below each arrow type it can be received at → stays
  - c2 · property · claim · walk: a generic function as a value · A parameter of a function or a constructor, a local variable with an arrow type, a top-level variable of arrow type, mutable or not, and a variable of arrow type at an assignment receive the instance that a direct call with the arrow's domain types runs. → stays
  - c3 · property · condition of c2 · walk: a generic function as a value · A generic callee's static parameters are fixed by its other arguments first, so `rows(rmsn, x)` runs with a sized `rmsn` → stays
  - c4 · property · condition of c2 · walk: a generic function as a value · Where the arrow type leaves a static parameter open, and at `Any`, a type parameter or an untyped place, the value stays generic and each application infers its static arguments → stays
  - c5 · defect · condition of c4 · walk: a generic function as a value · The compiled checker refuses those forms (R-1021, walk's departure), except at `Any`, where it accepts the reference and the compiled run dies (R-1012; F-365). → stays; description to R-1021, R-1012
  - c6 · property · claim · walk: a generic function as a value · An overloaded name keeps its whole overload set as a value, with its generic overloads, so `pick(twice)` runs the `pick` declared over an arrow type, not `pick(x: Any)`; no test pins this → stays
  - c7 · defect · gone at the base · walk: a generic function as a value · An immutable top-level variable keeps the generic value (R-1019)
  - c8 · defect · condition of c2 · walk: a generic function as a value · A callee's type parameter fixed only by a value's run-time type refuses the function (R-1018) → stays; description to R-1018
  - c9 · defect · condition of c1 · walk: a generic function as a value · A function declared in a block with static parameters of its own does not run under walk, called or passed (R-1020) → stays; description to R-1020
  - c10 · detail · mechanism of c2 · walk: a generic function as a value · Source names `Fcn.received`, `EvaluatorBase.instanceReceivedAt`, `OverloadedFunction.java:3067` → stays
  - c11 · tests · evidence of c1, c2 · walk: a generic function as a value · Tests: four walk tests. → stays
  - c12 · pointer · evidence of c1 · walk: a generic function as a value · Detail in `rung-generic-function-value/REPORT.md` → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-367; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: under walk a generic function is a value, received at the arrow type of its parameter or variable (c1, c2); the body serves it.
- Note: c7 is gone at the base (R-1019 fixed; c2 holds the top-level variable). c10 is the route a worker needs.
~~~

### F-173
- The map's line: F-173 · rewritten in place: "the specification: type inference" (owner) · defects: R-442 (7); R-587 (8) · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: S-infer "the specification: type inference", owner F-173 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Defect: claim 7, ledger row 442.
- Defect: claim 8, ledger row 587.
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (in this chunk), F-55 (in this chunk), F-73 (in this chunk), F-76 (not in this chunk, chunk overloading), F-78 (in this chunk), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (in this chunk), F-138 (not in this chunk, chunk integers), F-141 (in this chunk), F-143 (in this chunk), F-271 (in this chunk), F-273 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role condition, fate stays
  - claim 8: role condition, fate stays
  - claim 9: role evidence, fate stays
  - claim 10: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-173 "The specification's type-inference chapter states the rule that the compiled checker builds"

Claims:
1. The type-inference chapter states the rule that the compiled checker builds: the declaration is chosen first, then its static arguments are inferred — the specification: type inference — property
2. It states P-46, P-48 and P-49 — the specification: type inference — pointer
3. A type parameter that a parameter's type mentions inside another type is fixed by the argument at that position — the specification: type inference — property
4. One that is the whole declared type of one or more parameters, and that nothing else fixes, takes the narrowest type within its bounds that every such argument has or converts into: `ZZ64` for a `ZZ32` and an `NN32` — the specification: type inference — property
5. Where there is none and no numeral settles the tie, it takes its bound, narrowed by the expected type's need of the return type (P-48); so does a type parameter that nothing fixes — the specification: type inference — property
6. Inference never gives a type parameter `BottomType` — the specification: type inference — property
7. The compiled prelude lacks the coercion of `NN32` into `ZZ64`, so a `ZZ32` and an `NN32` instantiate at `ZZ`; no callout names this (R-442, `XXXInferPromoteNN32`) — the checker: type inference — defect (R-442)
8. The callouts at `inference.tex:285-347` and `:448-512` give walk's departures, such as the return type `BottomType` of a function expression that declares none (R-587) — walk: type inference — defect (R-587)
9. Plain tests gate the bound rule for a lone type parameter on both paths: `InferLone*` — the specification: type inference — tests
10. Detail in `rung-instance-bound/REPORT.md` and `inference.tex:45-125` — the specification: type inference — pointer

Overlap:
- 1, 3, 4, 5: F-55 ("a mixed-width call takes the narrowest type into which its arguments convert, as P-74 decides"); F-73 ("takes the narrowest type that every one of its arguments converts into and its bound"); F-78 (the checker instantiates at the intersection of upper bounds, never `BottomType`); F-137, F-141 (walk's inference). Searched [narrowest type], [P-46], [InferLone].
- 6: F-78 ("never `BottomType`"). Searched [BottomType].
- 7: F-138 ("Compiled, `NN32` with `ZZ32` or `ZZ64` answers `ZZ` (R-442)"). Searched [R-442], [XXXInferPromoteNN32].
- 8: F-141 ("which takes `Bottom` (R-587)"). Searched [R-587].
- Skill: `revival-changes.md:68`.

Checks: sound as checked; R-442 and R-587 NEGATIVE-VERIFIED agree.

Shape: several subjects (the specification: type inference; the checker: type inference; walk: type inference).
Title: the inference chapter states the checker's rule; claims 1 to 6 serve it, claims 7 and 8 list departures held also in F-138 and F-141.
~~~

### F-271
- The map's line: F-271 · stays as it is: "the repository: the type group's papers" (owner).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: P-papers "the repository: the type group's papers", owner F-271 (claims 1, 2, 3, 4, 5, 6).
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (in this chunk), F-55 (in this chunk), F-73 (in this chunk), F-76 (not in this chunk, chunk overloading), F-78 (in this chunk), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (in this chunk), F-138 (not in this chunk, chunk integers), F-141 (in this chunk), F-143 (in this chunk), F-173 (in this chunk), F-273 (in this chunk).
- Group of overlap O92, "The POPL 2019 paper": P-48's instance rule; with F-166 (not in this chunk, chunk harness), F-273 (in this chunk), F-300 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-271 "The type group's POPL 2019 paper gives P-48's instance rule, and its soundness proof does not cover the library's F-bounded functions"

Claims:
1. The type group's POPL 2019 paper gives P-48's instance rule: a type parameter that a call's arguments do not fix takes the intersection of its upper bounds — the repository: the type group's papers — property
2. The paper is later than both the specification and the team's restart (F-166) — the repository: the type group's papers — property
3. Its calculus does not let a method type parameter occur in an upper bound, so F-bounded method parameters, as in `SUM` and `BIG MAX`, are outside its soundness proof — the repository: the type group's papers — property
4. It also leaves out top-level functions and functional methods, among other limits — the repository: the type group's papers — property
5. `reviews/decisions-review/popl-recheck.md` checks the curator's decisions against the paper — the repository: the type group's papers — pointer
6. Detail in `ParkPOPL2019-extract.md` sections 6 and 8 — the repository: the type group's papers — pointer

Overlap:
- 1: F-78 (the checker instantiates at the intersection of upper bounds); F-84 ("P-48 gives it the intersection of its upper bounds"); F-273 (the specification's run-time instance by the paper's rule). Searched [POPL 2019], [intersection of its upper bounds].
- 2: F-166 ("The type group's POPL 2019 paper is later than both (F-271)"). Searched [POPL 2019].
- 3: F-141, F-228 ("An F-bounded parameter stays open" under walk). Searched [F-bounded].
- 4: none found. Searched [functional methods] with [paper], [calculus].

Checks: sound as checked.

Shape: one subject (the repository: the type group's papers).
Title: the paper gives P-48's rule, and its proof does not cover F-bounded functions; the body serves both halves.
~~~

### F-273
- The map's line: F-273 · rewritten in place: "the specification: type inference" (owner F-173) · defects: R-538 (7); R-496 (8) · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: S-infer "the specification: type inference", owner F-173 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 7, ledger row 538.
- Defect: claim 8, ledger row 496.
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (in this chunk), F-55 (in this chunk), F-73 (in this chunk), F-76 (not in this chunk, chunk overloading), F-78 (in this chunk), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (in this chunk), F-138 (not in this chunk, chunk integers), F-141 (in this chunk), F-143 (in this chunk), F-173 (in this chunk), F-271 (in this chunk).
- Group of overlap O75, "Template dispatchers": an arm called at the dispatcher (R-496); with F-45 (not in this chunk, chunk comprises), F-136 (not in this chunk, chunk sizes).
- Group of overlap O92, "The POPL 2019 paper": P-48's instance rule; with F-166 (not in this chunk, chunk harness), F-271 (in this chunk), F-300 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: role condition, fate stays
  - claim 8: role condition, fate stays
  - claim 9: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-273 "The specification gives the run-time instance of a generic declaration that dispatch reaches, and that the static call did not select, by the POPL 2019 paper's rule"

Claims:
1. The specification gives the run-time instance of a generic declaration that dispatch reaches, and that the static call did not select, by the POPL 2019 paper's rule — the specification: type inference — property
2. It builds P-48 — the specification: type inference — pointer
3. A declaration that the static call selected runs at the instance inferred for the call (F-173) — the specification: type inference — pointer
4. Where an argument's value fixes a type parameter, as a value of `Tag[\X\]` fixes `X`, the rule and both paths agree — the specification: type inference — property
5. Where a type parameter is a parameter's whole type, the argument's run-time type only bounds it from below; the rule gives it its declared bound, narrowed by the call's static type's need of the return type — the specification: type inference — property
6. The dispatch paragraph's callout says both paths take the argument's run-time type there instead; walk always will, having no static types (P-48) — walk: run-time instance of generics — property
7. The compiled path does so because its dispatcher is not given the call's static type (R-538, `XXXGenericInstanceUnfixed`) — the code generator: run-time instance of generics — defect (R-538)
8. The compiled path does not yet run the paragraph's second example, a generic declaration beside a plain one, reached through an argument of static type `Any` (R-496) — the code generator: run-time instance of generics — defect (R-496)
9. Detail: `overloading.tex:312-349`, and `rung-spec-overloading/decision-record.md` sections 5 and 6 — the specification: type inference — pointer

Overlap:
- 1, 4, 5: F-173 (the declaration the static call selected); F-271 (the paper's instance rule); F-55 ("walk from their run-time types"). Searched [dispatch reaches], [run-time type only bounds], [POPL 2019].
- 6: F-55, F-137, F-141 (walk's inference from run-time types). Searched [run-time type].
- 7: none found. Searched [R-538], [XXXGenericInstanceUnfixed].
- 8: F-136 ("through an argument of static type `Any` at a program's object (R-496), still die with `ClassCastException`"). Searched [R-496].

Checks: sound as checked; R-538 and R-496 NEGATIVE-VERIFIED agree.

Shape: several subjects (the specification: type inference; walk: run-time instance of generics; the code generator: run-time instance of generics).
Title: the specification's run-time instance by the paper's rule; claims 1 to 5 serve it, claims 6 to 8 give each path's departure.
~~~

### F-300
- The map's line: F-300 · not about the tree: `Papers/Variance/README.md` holds the detail..
- Shape: not about the tree. Disposition: not about the tree.
- Subjects of its claims: P-papers "the repository: the type group's papers", owner F-271 (claims 1, 2, 3, 4, 5, 6).
- Group of overlap O92, "The POPL 2019 paper": P-48's instance rule; with F-166 (not in this chunk, chunk harness), F-271 (in this chunk), F-273 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-300 "The type group's POPL 2019 paper, its technical report and the report's LaTeX sources are in `Papers/Variance/`"

Claims:
1. The POPL 2019 paper, its technical report and the report's LaTeX sources are in `Papers/Variance/` — the repository: the type group's papers — property
2. The paper (Park, Hong, Steele and Ryu, doi:10.1145/3290324) is `3290324-popl19w.pdf`, under the CC BY-NC 4.0 licence that its first page prints — the repository: the type group's papers — property
3. The technical report, with the formalization in its appendices, is `3290324-popl19-TR.pdf`; the report and its sources are included with Sukyoung Ryu's permission, and the report prints no licence — the repository: the type group's papers — property
4. ACM's `acmart.cls` and `ACM-Reference-Format.bst` there carry ACM's own terms — the repository: the type group's papers — property
5. The working notes on the paper, its full text and its talk's transcript stay in `research/extracts/` — the repository: the type group's papers — property
6. Read in the tree; detail in `Papers/Variance/README.md`, "Permission and licence" — the repository: the type group's papers — pointer

Overlap:
- 1 to 5: none found. Searched [Papers/Variance], [licence], [license] (F-46 hit: "licenses that identification", unrelated).

Checks: sound as checked: every named file found.

Shape: about how the project works and not about the tree's code: one subject (the repository: the type group's papers).
Title: where the paper, report and sources are; the body serves it, with their licences.
~~~

