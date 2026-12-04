<!-- The plan of the re-sort's chunk "integers" (26 entries of FACTS) for the night of 2026-12-04, when the chunks run side by side: its receivers and givers outside the chunk by hand, each part across chunks written once, by the receiver's chunk; then the map's lines for each entry by map-lines.py; the clarity workflow's re-sort mode reads it (tools/record-clarity/resort.md). -->

# The plan of the chunk "integers"

The chunk is the sorting map's "Integer rules, the flat number types and equality" (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), 26 entries, eleventh in the map's order of application. Tonight the chunks run side by side, so no other chunk's run has written a part into this chunk or into its receivers, and each part that crosses chunks is written once, by the chunk that holds the receiver (the night's brief `overnight-2026-12-04/briefs/P01-chunk-plans.md`): this chunk writes its givers' claims into its own entries, and does not write its receivers.

Since the map's base, `274357bd3`, these entries, their receivers and their givers changed only in their row citations, written `R-N` now, with one change more: F-132's R-453 is now two rows, R-453 (the prelude's range generators split at `lo+hi`) and R-1208 (the prelude's range `#` is `lo : (lo+sz-1)`), by the ledger's split of 2026-12-02, so F-132 cites "(R-453, R-1208)" (a word diff of each line). The map's claims hold as it gives them.

## Givers: entries outside the chunk that send a claim to it

Add each claim to the receiver here, from the giver's text at the base, the entry's own words below; the giver's chunk keeps it, and the applier cuts it from the giver once this chunk has landed. Both parts run against the map's order (MAP.md section 6), which tonight's rule makes moot.

- F-90, of the chunk arrays ("the library: the array element bound and algebra"), sends its claim 8, "the library: the flat number types", to F-131, copying its claim 10, the test: "`QQ`'s `ceiling` and `truncate` raise `DivisionByZero` at +∞, −∞ and 0/0, P-54's present rule; P-54's later change, after the switch-over, is still to build." The map cuts the second half, "its later change is P-54's to state" (P-54 states it, R-795 holds it), and the checks of 2026-11-24 flagged that half's status words, "still to build", false today. The first half holds today: `Library/FortressLibrary.fss:708` and `:713` throw `DivisionByZero` at a zero denominator. Its test, from claim 10: `tests/NumberOrderListDeclarations.fss` checks the `QQ` part.
- F-366, of the chunk numerals ("both paths: a numeral at a call"), sends its claim 7, "the library: equality and equivalence", to F-280: "`Equality[\T\]` declares `opr =/=(self, other:T)` as the negation of the type's `=` (`Library/FortressLibrary.fss:102`), which a type that extends `Equality` reaches before the `=/=` over `Any` (`:98`)." F-280's claim 3 already says the same, with a pointer to F-366; the writer keeps it once, in F-280, and drops the pointer, which would then point to the giver's copy that the applier cuts. Lines `:98` and `:102` hold today.

## Receivers: entries outside the chunk that take a claim from it

Do not write these entries. Keep each claim in its entry here, worded as this chunk's rewrite needs; the receiver's chunk adds it to the receiver from the text at the base, and the applier cuts it from this chunk's entry once the receiver's chunk has landed.

- F-228, the owner of "walk: reduction instantiation" (chunk inference, the pilot's chunk, in its second run), takes F-131's claims 9 and 10: "Under walk `SUM <|1, 2, 3|>`, with no static argument, is 6, its list read at `ZZ32` (F-344), and an empty `SUM` over an additive group that is not a number dies (R-436)." The pilot's first run placed claim 10 in F-59, which owns the identity's fallback, the cause of R-436, not in F-228; the judge of the chunk `inference` names the home in its "For the chunks that follow", and the applier repoints each line that cites F-131 for claim 10 by that line.
- F-26, the owner of "walk: dispatch on declared domains" (chunk overloading), takes F-403's claims 7, 8 and 9, with copies of its claims 12 and 13: "Under walk, a program that imports the APL experiments' `AplCore` gets its infix `≡` and prefix `≢` over `RR64` and arrays in one overload set with the library's two: its own calls give the values that they gave without the library's two, and `t ≡ f` and `t ≢ f` of two booleans print `false` and `true`. No gated program and no line of microGPT imports `AplCore`. That one overload set is the one that P-181 asks: every visible declaration of the name." The copies: "Tests: `tests/BooleanEquivalenceWalk.fss`, `one_library_tests/OneLibraryBooleanEquivalence.test`. Detail: `compile-ladder/rung-boolean-equivalence/REPORT.md`, "What changed and why" and "R-184's own program, and the other programs"." F-403 keeps 12 and 13.
- F-252, the owner of "walk: the load check of a generic beside a plain declaration" (chunk overloading), takes F-379's claims 7 and 8, with a copy of its claim 12: "Walk's load check reads pairs over the five as over objects: a valid generic-beside-plain pair at `ZZ64` loads (R-550, fixed), and so do two kinds of invalid pair: a plain declaration with no written return type beside a generic one (R-1044), and two plain lists whose more specific one returns a type not below the other's, against the Subtype Rule, such as `f(x: Number): ZZ32` beside `f(x: ZZ64): String` (R-697)." The copy: "Detail: `compile-ladder/rung-number-objects/REPORT.md`, "What changed and why" and "What a program sees differently"." F-379 keeps 12.

The claim numbers are the map's (`map.json`, `cross_chunk_parts`); the claims blocks below give each claim's words, and the entry's own text is the source. None of the three receivers holds its claims yet.

## What the map left open for this chunk's writer (MAP.md section 8)

Settle each before rewording its claim; do not delete the claim meanwhile.

- F-131, claim 7: "`NN32` does not yet convert into `RR64`: P-75 decides that it will" names no row. R-575 (CONTESTED) is the ledger's row on `RR64`'s `coerce(x: NN32)`, which P-75 decides and the tree lacks; whether it is the claim's row is the writer's to read.
- F-138, claim 5: R-442's text does not hold the claim (`MIN`, `MAX`, `NN32` with `ZZ32` answering `ZZ`); it names `^` on `ZZ64`, shifts, `GCD` and `LCM` on `NN32` and `NN64`. F-173 cites the same row.
- F-263, claim 6: known by reading or by the distance stage only.
- F-316, claim 9: names review-queue item 333 (what `ZZ`'s `CHOOSE` answers at a negative `n`); the map cuts it, and the queue keeps the question.
- F-324, claim 3 (against the skill's `asRR64`): settled at the base, each number type declares the getter `asRR64`; the claim is gone.
- F-359, claims 1 and 2: the dated claims and the `git log -S` command were not run again.
- F-388 names R-1081, CONTESTED, without saying so; whether it should say "contested" is open.
- F-411, claim 5: the specification's trait `Boolean` gives `NOR` a typeset sentence that describes `OR`, beside the property `(a NOR b) = NOT (a OR b)` that the library follows; no row holds it.
- Defects that name no row, which the map sends to a new row (section 5): F-128, claim 8 (a varargs or keyword element of the tuple coercion is not converted, by the code, not measured); F-261, claim 3 (no test checks `2^unsigned(-1)`).
- F-361, a check of today: it cites `XXXGenericBesidePlainReturnParam`, now `tests/GenericBesidePlainReturnParam.fss`; the map merges F-361 into F-379 and cuts its history.

## The entries

F-313, F-124, F-125, F-126, F-128, F-130, F-131, F-132, F-138, F-139, F-261, F-263, F-280, F-305, F-316, F-324, F-326, F-331, F-388, F-403, F-411, F-361, F-379, F-168, F-172, F-359.


## The sorting map's lines for these entries

Data from the sorting map, sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-313
- The map's line: F-313 · stays as it is: "the library: integer conversions" (owner F-331) · defects: R-886 (5) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-conv "the library: integer conversions", owner F-331 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 5, ledger row 886.
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (not in this chunk, chunk natives), F-298 (not in this chunk, chunk natives), F-299 (not in this chunk, chunk natives), F-303 (not in this chunk, chunk natives), F-306 (not in this chunk, chunk natives), F-307 (not in this chunk, chunk natives), F-308 (not in this chunk, chunk natives), F-310 (not in this chunk, chunk natives), F-311 (not in this chunk, chunk natives), F-312 (not in this chunk, chunk natives), F-314 (not in this chunk, chunk natives), F-323 (not in this chunk, chunk natives), F-327 (not in this chunk, chunk natives), F-328 (not in this chunk, chunk natives), F-330 (not in this chunk, chunk natives), F-332 (not in this chunk, chunk natives), F-333 (not in this chunk, chunk natives), F-335 (not in this chunk, chunk runtime).
- Group of overlap O61, "Unsigned transfer and printing": R-886, unsigned printing; with F-118 (not in this chunk, chunk numerals), F-308 (not in this chunk, chunk natives).
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-125 (in this chunk), F-126 (in this chunk), F-132 (in this chunk), F-172 (in this chunk), F-261 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-314 (not in this chunk, chunk natives), F-316 (in this chunk), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role mechanism, serves 1, fate stays
  - claim 4: role mechanism, serves 1, fate stays
  - claim 5: role condition, serves 4, fate stays
  - claim 6: role condition, serves 1, fate stays
  - claim 7: role evidence, serves 1, fate stays
  - claim 8: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-313, "The compiled path prints an `NN32` or `NN64` unsigned and negates an `NN64` by wrapping ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-313 · split: keeps "the library: integer conversions" (owner F-331) · parts: "the library: native bindings of the number types" (2) to F-323 · out: detail 3, 4 · defects: R-886 (5).
- Now: F-313 · stays as it is: "the library: integer conversions" (owner F-331) · defects: R-886 (5) · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: integer conversions · The compiled path prints an `NN32` or `NN64` unsigned and negates an `NN64` by wrapping. → stays
  - c2 · property · mechanism of c1 · the library: integer conversions · So `NN64`'s `asString`, `asExprString`, getter `asRR64` and prefix `DOTMINUS` and `NN32`'s `CHOOSE` name helpers. → stays
  - c3 · detail · mechanism of c1 · the library: integer conversions · The helpers named and what each answers, `unsignedLongToDouble` ties to even as walk's glue. → stays
  - c4 · detail · mechanism of c1 · the library: integer conversions · The rewrite reads an argument declared `NN64` through the argument transfer (`BuiltinPrimitiveRewriter.java:189`). → stays
  - c5 · defect · condition of c4 · the library: integer conversions · A program's own trait `UnsignedLong` takes no transfer (R-886). → stays; description to R-886
  - c6 · property · condition of c1 · the library: integer conversions · Under walk these keep the glue's values; on the compiled path the prelude's `NN64` printing and prefix `BOXMINUS` move with the helpers. → stays
  - c7 · tests · evidence of c1 · the library: integer conversions · Five tests. → stays
  - c8 · pointer · evidence of c1 · the library: integer conversions · Detail in `rung-natives-unsigned` report. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-313; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the compiled path prints `NN32` and `NN64` unsigned and negates `NN64` by wrapping, so those bindings name helpers (c1, c2); the body serves it.
- Note: c2 names the bindings by which c1 holds, its mechanism, so it no longer moves to F-323; c3 and c4 are the route a worker needs.
~~~

### F-124
- The map's line: F-124 · split: keeps "the library: integer shifts" (owner) · parts: "the library: integer conversions" (2) to F-331; "the library: fixed-width overflow" (4, 5 with 6) to F-132 · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: L-shifts "the library: integer shifts", owner F-124 (claims 1, 3, 7, 9); L-conv "the library: integer conversions", owner F-331 (claims 2); L-overflow "the library: fixed-width overflow", owner F-132 (claims 4, 5, 6, 8).
- A part goes to another entry: claim 2, subject "the library: integer conversions", owner F-331, to F-331 (in this chunk).
- A part goes to another entry: claims 4, 5, subject "the library: fixed-width overflow", owner F-132, to F-132 (in this chunk).
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-125 (in this chunk), F-126 (in this chunk), F-132 (in this chunk), F-172 (in this chunk), F-261 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-313 (in this chunk), F-314 (not in this chunk, chunk natives), F-316 (in this chunk), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role claim, fate move F-331
  - claim 3: fate stays
  - claim 4: role claim, fate move F-132
  - claim 5: role claim, fate move F-132
  - claim 6: role mechanism, fate move F-132
  - claim 7: fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-124, "On the compiled path, at or beyond the width of `ZZ32` or `ZZ64`, `LSHIFT` gives 0"

- Claims:
  - c1 · property · the compiled runtime: integer shifts · At or beyond the width, `LSHIFT` gives 0 and `RSHIFT` the sign, both reversing on a negative count.
  - c2 · property · the compiled runtime: integer conversions · `ZZ64`'s and `NN64`'s `narrow` keeps the low 32 bits.
  - c3 · property · the compiled runtime: integer shifts · `<<`, `>>` and `<<<` keep their own rules, and `asZZ32` throws out of range.
  - c4 · property · the compiled runtime: integer overflow · Negation, absolute value and division overflow only at the minimum value, so `|0|`, `-0` and `0 DIV -1` answer 0.
  - c5 · property · the compiled runtime: integer overflow · Addition, subtraction and multiplication raise `IntegerOverflow` on every overflow, by sign tests and exact products.
  - c6 · detail · the compiled runtime: integer overflow · Multiplication uses `Math.multiplyExact` on `ZZ64` and a range-checked product on `ZZ32`.
  - c7 · property · the compiled runtime: integer shifts · `ZZ`'s `<<<` raises a catchable `IntegerOverflow` on a shift it cannot represent (R-386).
  - c8 · tests · the compiled runtime: integer overflow · Gated by `IntSemanticsRungB.fss` and, for addition and subtraction, the team's `Integer3.fss`.
  - c9 · pointer · · Detail in `rung-int-semantics-compiled/REPORT.md` section 1.
- Overlap:
  - c1: F-125 (walk's twin, same words), F-132 (shifts lose bits), F-172 (the specification's shift rule), F-327 (shifts as Fortress around bare bindings). Searched `LSHIFT`, `RSHIFT`.
  - c2: F-172 ("`narrow` converts a `ZZ64` to `ZZ32` ... keeping the low 32 bits"), F-331 (low-bits names keep the bits), F-132. Searched `narrow`, `low 32 bits`.
  - c3: F-331 and F-172 (`asZZ32` raises). Searched `asZZ32`.
  - c4: F-132 (walk: negation and absolute value raise). Searched `IntegerOverflow`, `DIV -1`.
  - c5: F-132 (walk), F-24 (a native raises a catchable exception). Searched `IntegerOverflow`, `multiplyExact` (F-124 only).
  - c7: none found (searched `row 386`, `<<<`).
- Checks: no finding. Scout: tests found; R-386 FIXED, the entry states the repaired behaviour, agrees.
- Shape: several subjects (the compiled runtime: integer shifts; integer conversions; integer overflow). Title: shifts and `narrow`; the body's overflow claims (c4, c5) go past the title.
~~~

### F-125
- The map's line: F-125 · merged into F-124: walk's twin of F-124, in the same words.
- Shape: one subject. Disposition: merged. Merged into F-124 (in this chunk): walk's twin of F-124, in the same words.
- Subjects of its claims: L-shifts "the library: integer shifts", owner F-124 (claims 1, 2, 3, 4, 5, 6, 7).
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-126 (in this chunk), F-132 (in this chunk), F-172 (in this chunk), F-261 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-313 (in this chunk), F-314 (not in this chunk, chunk natives), F-316 (in this chunk), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-124
  - claim 2: fate move F-124
  - claim 3: fate move F-124
  - claim 4: fate move F-124
  - claim 5: fate move F-124
  - claim 6: role evidence, fate move F-124
  - claim 7: fate move F-124
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-125, "Under `walk`, at or beyond the width ... `LSHIFT` gives 0"

- Claims:
  - c1 · property · walk: integer shifts · Under walk, at or beyond the width of the four fixed widths, `LSHIFT` gives 0 and `RSHIFT` the sign, reversing on a negative count.
  - c2 · pointer · · It builds P-69.
  - c3 · property · walk: integer shifts · `ZZ`'s `shift(x, k)` is ⌊x·2^k⌋.
  - c4 · property · walk: integer shifts · A nonzero `ZZ` shifted by more than 2^31 - 1, or past what `BigInteger` holds, raises a catchable `IntegerOverflow`; zero stays zero.
  - c5 · property · the compiled runtime: integer shifts · The compiled path declares no `shift` (F-126).
  - c6 · tests · walk: integer shifts · Gated by `IntSemanticsRungI.fss`.
  - c7 · pointer · · Detail in `rung-int-semantics-walk/REPORT.md` sections 4.3 and 4.4.
- Overlap:
  - c1: F-124 (compiled twin), F-132 ("the shifts `LSHIFT` and `RSHIFT`, which lose the bits shifted out (F-125)"), F-172, F-327. Searched `LSHIFT`.
  - c3: F-172 ("On `ZZ` they are `shift`, which is exact at any count"), F-327. Searched `` `shift` ``.
  - c4: F-24 (catchable native exception). Searched `BigInteger`, `2^31`.
  - c5: F-126 (whole claim). Searched `` `shift` ``.
- Checks: no finding. Scout: the test found.
- Shape: one subject (walk: integer shifts), with c5 borrowed from F-126. Title: walk's shift rules; the body serves it.
~~~

### F-126
- The map's line: F-126 · stays as it is: "the library: integer shifts" (owner F-124) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-shifts "the library: integer shifts", owner F-124 (claims 1, 2, 3, 4, 5).
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-125 (in this chunk), F-132 (in this chunk), F-172 (in this chunk), F-261 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-313 (in this chunk), F-314 (not in this chunk, chunk natives), F-316 (in this chunk), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role requirement, fate stays
  - claim 5: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-126, "`ZZ`'s functional method `shift` reserves the name `shift`"

- Claims:
  - c1 · property · the library: the name `shift` · `ZZ`'s functional method `shift` reserves the name `shift` in every program under walk.
  - c2 · property · the compiled runtime: integer shifts · The compiled path's prelude declares no `shift`, so the name is free there.
  - c3 · pointer · · The `fortress-repo` skill gives the general rule (`references/library.md`).
  - c4 · history · the library: the name `shift` · So the library's parameters that `shift` would shadow are named `amount`.
  - c5 · pointer · · Detail in `rung-int-semantics-walk/JUDGE.md` section 3 and `REPORT.md` section 5.
- Overlap:
  - c1: the skill (SKILL.md: "A functional method's name is reserved in every program that imports it"; library.md:35), per the scout. Searched `reserve`, `` `shift` ``: F-327, F-172 name `shift` but not the reservation.
  - c2: F-125 c5. Searched `declares no`.
- Checks: no finding. Scout: sources found; the rule is in the skill (SKILL.md:131, library.md:35).
- Shape: one subject; the general rule is the skill's. Title: `shift` reserved under walk and not compiled; the body serves it.
~~~

### F-128
- The map's line: F-128 · rewritten in place: "walk: coercion at its type checks" (owner) · defects: R-387 (3); R-513 (4); R-395 (5); R-1083 (6); R-1084 (7); no row named (8).
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: W-typechk "walk: coercion at its type checks", owner F-128 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Defect: claim 3, ledger row 387.
- Defect: claim 4, ledger row 513.
- Defect: claim 5, ledger row 395.
- Defect: claim 6, ledger row 1083.
- Defect: claim 7, ledger row 1084.
- Defect: claim 8, ledger row .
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
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-128, "Under `walk`, the interpreter converts by coercion at its three kinds of type check"

- Claims:
  - c1 · property · walk: coercion at type checks · Walk converts by coercion at a parameter (varargs included), at an overloaded call that no declaration fits without coercion (dispatched again), and at a typed binding or assignment.
  - c2 · property · walk: coercion at type checks · Walk chooses the coercion by the run-time value (P-59).
  - c3 · defect · walk: coercion at type checks · A value other than a numeral is not converted at a declared return (R-387); a numeral is (F-341).
  - c4 · defect · walk: coercion at type checks · A coercion with its own static parameter, other than a numeral coercion, is not converted (R-513).
  - c5 · defect · walk: coercion at type checks · An overloaded function's tuple parameter and a tuple-typed field are not converted (R-395).
  - c6 · defect · walk: arrow coercion · A function argument is not converted by the arrow coercion, and the call fails with 'Unification error' (R-1083).
  - c7 · defect · the code generator: arrow coercion · The compiled path converts it, but not to a function type of no parameters (R-1084).
  - c8 · defect · walk: coercion at type checks · A varargs or keyword element of the tuple coercion is not converted, by the code, not measured.
  - c9 · tests · walk: coercion at type checks · Gated by `tests/Coercion*RungC.fss`.
  - c10 · pointer · · Detail in `rung-interp-coercion/REPORT.md` and `rung-closure-name-once/SKEPTIC.md`.
- Overlap:
  - c1: the skill (revival-changes.md:103 "Walk converts a value other than a numeral at a call, a typed binding and an assignment"); F-26 (walk converts and dispatches again, at a generic's instance). Searched `Coercion`, `dispatches again`.
  - c2: none found in FACTS (searched `P-59`, `run-time value`).
  - c3: F-139 (a declared return does not convert an `RR32`, R-387); the skill's interpreter.md:30. Searched `row 387`.
  - c4, c5, c8: none found (searched `row 513`, `row 395`, `keyword`).
  - c6, c7: F-389 names the arrow coercion's wrapper for another subject. Searched `arrow coercion`, `row 1083`, `row 1084`.
- Checks: no finding. Scout: tests found; R-387, R-395, R-513, R-1083, R-1084 NEGATIVE-VERIFIED agree; the SKEPTIC "## 3" heading not checked.
- Shape: mostly a defect (six defect claims, one row each), around one subject (walk: coercion at type checks). Title: walk converts at three kinds of check; the body's list of what is not converted serves it as its limits.
~~~

### F-130
- The map's line: F-130 · stays as it is: "the library: wrapping operators" (owner) · defects: R-348 (3); R-700 (4) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-wrap "the library: wrapping operators", owner F-130 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 3, ledger row 348.
- Defect: claim 4, ledger row 700.
- Group of overlap O77, "Wrapping operators in the prelude": R-348; with F-32 (not in this chunk, chunk natives), F-306 (not in this chunk, chunk natives).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role requirement, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role requirement, serves 5, fate stays
  - claim 7: role evidence, serves 1, fate stays
  - claim 8: role evidence, serves 1, 5, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-130, "The specification's wrapping operators ∔, ∸ and ⨰ are declared in the interpreter's ..."

- Base: unchanged since 2026-11-24; one of the seven that the map kept whole across subjects. On 2026-11-24 (claims-landed-1.md): F-130 · rewritten in place: "the library: wrapping operators" (owner) · defects: R-348 (3); R-700 (4).
- Now: F-130 · stays as it is: "the library: wrapping operators" (owner) · defects: R-348 (3); R-700 (4) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the library: wrapping operators · The interpreter's library declares ∔, ∸ and ⨰, and the bodies and team tests that meant to wrap use them. → stays
  - c2 · pointer · requirement of c1 · the library: wrapping operators · It builds P-73. → stays
  - c3 · defect · condition of c1 · the library: wrapping operators · The compiler prelude's ∔ and ∸ saturate, and it declares no ⨰ (R-348). → stays; description to R-348
  - c4 · defect · condition of c1 · the library: wrapping operators · One library body uses the operators where wrapping is wrong, by reading, not run (R-700). → stays; description to R-700
  - c5 · property · condition of c1 · the library: wrapping operators · `LinearCongruential` wraps before it takes `MOD modulus`, so it is right only where no step overflows or the modulus divides 2^width. → stays
  - c6 · property · requirement of c5 · the library: wrapping operators · The library builds it only with the modulus 2^48, where it is right. → stays
  - c7 · tests · evidence of c1 · the library: wrapping operators · Gated by `WrapOperatorsRungD.fss`. → stays
  - c8 · pointer · evidence of c1, c5 · the library: wrapping operators · Detail in `rung-wrap-operators/REPORT.md` and `reviews/wrap-dependent-code.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-1.md`, F-130; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the wrapping operators are declared in the interpreter's library and its wrapping bodies use them (c1); every body claim serves it.
- Verdict on the seven: kept whole. The prelude's saturating operators (c3, R-348) and the one wrong use (c4, R-700) limit c1, each as a bare verdict at its row; `LinearCongruential` (c5, c6) is one of the bodies c1 names, and the condition under which its wrapping is right, with what the library builds. No claim answers another subject's question.
~~~

### F-131
- The map's line: F-131 · split: keeps "the library: the flat number types" (owner) · parts: "walk: reduction instantiation" (9, 10) to F-228 · defects: R-436 (10) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: L-flat "the library: the flat number types", owner F-131 (claims 1, 2, 3, 4, 5, 6, 7, 8, 11, 12); W-reduce "walk: reduction instantiation", owner F-228 (claims 9, 10).
- A part goes to another entry: claims 9, 10, subject "walk: reduction instantiation", owner F-228, to F-228 (not in this chunk, chunk inference).
- Defect: claim 10, ledger row 436.
- Group of overlap O10, "Instantiation exclusion: the rule and its kinds": what the rule compares, the Flag example (R-406) and R-414; with F-21 (not in this chunk, chunk comprises), F-44 (not in this chunk, chunk comprises), F-47 (not in this chunk, chunk comprises), F-48 (not in this chunk, chunk comprises), F-67 (not in this chunk, chunk sizes), F-129 (not in this chunk, chunk sizes), F-167 (not in this chunk, chunk comprises), F-184 (not in this chunk, chunk comprises).
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (not in this chunk, chunk numerals), F-73 (not in this chunk, chunk inference), F-74 (not in this chunk, chunk numerals), F-79 (not in this chunk, chunk numerals), F-118 (not in this chunk, chunk numerals), F-123 (not in this chunk, chunk numerals), F-140 (not in this chunk, chunk sizes), F-262 (not in this chunk, chunk numerals), F-263 (in this chunk), F-304 (not in this chunk, chunk numerals), F-326 (in this chunk), F-339 (not in this chunk, chunk numerals), F-340 (not in this chunk, chunk numerals), F-341 (not in this chunk, chunk numerals), F-342 (not in this chunk, chunk numerals), F-345 (not in this chunk, chunk numerals), F-347 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-402 (not in this chunk, chunk numerals), F-407 (not in this chunk, chunk numerals).
- Group of overlap O37, "Reduction instantiation under walk": the declared type, the join, the bound and the open F-bound (R-510, R-705, R-716, R-717); with F-55 (not in this chunk, chunk inference), F-114 (not in this chunk, chunk inference), F-137 (not in this chunk, chunk inference), F-141 (not in this chunk, chunk inference), F-143 (not in this chunk, chunk inference), F-144 (not in this chunk, chunk inference), F-170 (not in this chunk, chunk arrays), F-221 (not in this chunk, chunk inference), F-228 (not in this chunk, chunk inference), F-344 (not in this chunk, chunk inference).
- Group of overlap O74, "The flat tower and Number": RR32 a sibling, Number declares nothing (R-528); with F-79 (not in this chunk, chunk numerals), F-139 (in this chunk), F-151 (not in this chunk, chunk arrays), F-168 (in this chunk), F-227 (not in this chunk, chunk comprises), F-323 (not in this chunk, chunk natives), F-324 (in this chunk), F-366 (not in this chunk, chunk numerals).
- Group of overlap O79, "Equality": =/=, SEQV, Number's equality; with F-280 (in this chunk), F-324 (in this chunk), F-326 (in this chunk), F-328 (not in this chunk, chunk natives), F-341 (not in this chunk, chunk numerals), F-343 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-374 (not in this chunk, chunk runtime).
- Group of overlap O85, "The number types as value objects": the payload classes, the merger of the five types; with F-75 (not in this chunk, chunk overloading), F-136 (not in this chunk, chunk sizes), F-301 (not in this chunk, chunk natives), F-302 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-359 (in this chunk), F-361 (in this chunk), F-375 (not in this chunk, chunk overloading), F-379 (in this chunk), F-382 (not in this chunk, chunk sizes), F-388 (in this chunk), F-395 (not in this chunk, chunk natives), F-396 (not in this chunk, chunk runtime).
- Sent here by the map: claim 8 of F-90 (not in this chunk, chunk arrays), subject "the library: the flat number types", owner F-131.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role condition, fate stays
  - claim 4: role condition, fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role condition, fate stays
  - claim 8: fate stays
  - claim 9: role claim, fate move F-228
  - claim 10: role claim, fate move F-228
  - claim 11: role evidence, fate stays
  - claim 12: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-131, "The one library's number tower is flat"

- Claims:
  - c1 · property · the library: flat number tower · The eight number types and `Numeral` are siblings under `Number`, with the numeral types below `Numeral`.
  - c2 · pointer · · It builds P-43; each of the eight converts from the numeral types (F-79).
  - c3 · property · the checker: numeral defaults · The compiled checker gives a numeral its numeral type and converts it where it stands (F-342).
  - c4 · property · walk: numerals at places · Walk gives a numeral its default and converts it where its place fixes a type (F-341).
  - c5 · property · the library: coercions between number types · Each wider integer type converts from each narrower one, `RR64` from a `ZZ32`, and a `ZZ64` into `RR64` only when written out (P-74).
  - c6 · property · the library: coercions between number types · `QQ` converts from the five integer types, and `RR64` from `RR32` (F-139).
  - c7 · plan · the library: coercions between number types · `NN32` does not yet convert into `RR64`, and P-75 decides that it will.
  - c8 · pointer · · `Number` declares no `=`, each type declares its own (F-324).
  - c9 · property · walk: reduction instantiation · Under walk `SUM <|1, 2, 3|>` is 6, its list read at `ZZ32` (F-344).
  - c10 · defect · walk: reduction instantiation · An empty `SUM` over an additive group that is not a number dies (R-436).
  - c11 · tests · the library: flat number tower · Gated by `FlatTowerRungF.fss` but for `RR32` (F-139) and the numeral types (F-79).
  - c12 · pointer · · Detail in `rung-flat-tower/REPORT.md` sections 5 and 17.
- Overlap:
  - c1: F-168 ("The eight number types are siblings under `Number` (F-131)"), F-79 (`Numeral` a sibling of the number types), F-139 (`RR32` a sibling), the skill (SKILL.md "Numbers are siblings, not a tower"). Searched `siblings`, `flat`.
  - c3: F-342 (whole). Searched `numeral type`.
  - c4: F-341, F-74. Searched `default`.
  - c5: F-55, F-73, F-137 (P-74 promotion), F-168 ("They convert by the library's coercions (P-74)"). Searched `P-74`.
  - c6: F-139 (whole), F-79. Searched `RR32`.
  - c9: F-344 (list read at `ZZ32`). Searched `SUM <|`.
  - c10: F-243 (R-436, a cast at the identities' fallbacks). Searched `row 436`.
- Checks: no finding. Scout: the test found; R-436 agrees; history line 4075 (older text) said how to build `NN32` into `RR64` waits for the curator.
- Shape: several subjects (the library: flat number tower; coercions between number types; the checker and walk on numerals; walk: reduction instantiation). Title: the tower is flat; c3, c4, c9 and c10 are other entries' claims repeated.
~~~

### F-132
- The map's line: F-132 · rewritten in place: "the library: fixed-width overflow" (owner) · defects: R-453 (5); R-523, R-524, R-525 (6) · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: L-overflow "the library: fixed-width overflow", owner F-132 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 5, ledger row 453.
- Defect: claim 6, ledger rows 523, 524, 525.
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-125 (in this chunk), F-126 (in this chunk), F-172 (in this chunk), F-261 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-313 (in this chunk), F-314 (not in this chunk, chunk natives), F-316 (in this chunk), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: fate stays
  - claim 8: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-132, "Under `walk`, fixed-width integer arithmetic raises `IntegerOverflow`"

- Claims:
  - c1 · property · walk: fixed-width overflow · Under walk every fixed-width operation whose result can leave its type raises a catchable `IntegerOverflow`, `^`, `CHOOSE` and `LCM` included.
  - c2 · pointer · · It builds P-73.
  - c3 · property · walk: fixed-width overflow · The wrapping operators (F-130), the low-bits conversions (P-72, P-161; F-331) and the shifts (F-125) raise nothing.
  - c4 · tests · walk: fixed-width overflow · Gated by `FixedWidthOverflowRungB.fss` (`+`, `-`, `DOT`, `DIV`, negation, absolute value) and `PowChooseLcmRungE.fss`.
  - c5 · defect · the compiled runtime: integer overflow · The compiler prelude's ranges raise `IntegerOverflow` where their bounds sum beyond `ZZ32` (R-453).
  - c6 · defect · the compiled runtime: integer power · The compiled `^` saturates, throws an uncatchable Java exception or adds (R-523, R-524, R-525).
  - c7 · pointer · · The compiled `CHOOSE` raises as walk's does (F-305).
  - c8 · pointer · · Detail in `rung-overflow-natives/REPORT.md` and `rung-size-range/REPORT.md`.
- Overlap:
  - c1: F-24 ("`ZZ32.overflow()` does for `IntegerOverflow` (F-132)"), F-316 (a `GCD`, `LCM` or `CHOOSE` result that does not fit raises), F-172 (the specification's rules), F-124 (compiled twin). Searched `IntegerOverflow`, `FixedWidthOverflowRungB`.
  - c3: F-331, F-172 (low-bits names keep the bits), F-130, F-125. Searched `narrow`, `keep the bits`.
  - c5: none found (searched `row 453`).
  - c6: F-263 (R-523: the compiled power's overflow). Searched `row 523`.
- Checks: no finding. Scout: tests found; R-453, R-523, R-524, R-525 agree.
- Shape: several subjects (walk: fixed-width overflow; the compiled runtime: integer overflow and power). Title: walk raises on overflow; c5 and c6 list the compiled path's gaps, outside the title by its own words.
~~~

### F-138
- The map's line: F-138 · rewritten in place: "the library: integer MIN and MAX" (owner) · defects: R-442 (5) · check: a ledger row's status disagrees.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-minmax "the library: integer MIN and MAX", owner F-138 (claims 1, 2, 3, 4, 5, 6, 7).
- Defect: claim 5, ledger row 442.
- Today's checks: a ledger row's status disagrees.
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (not in this chunk, chunk inference), F-55 (not in this chunk, chunk inference), F-73 (not in this chunk, chunk inference), F-76 (not in this chunk, chunk overloading), F-78 (not in this chunk, chunk inference), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (not in this chunk, chunk inference), F-141 (not in this chunk, chunk inference), F-143 (not in this chunk, chunk inference), F-173 (not in this chunk, chunk inference), F-271 (not in this chunk, chunk inference), F-273 (not in this chunk, chunk inference).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-138, "Each integer type declares its own `MIN`, `MAX` and `MINMAX`"

- Claims:
  - c1 · property · the library: integer MIN and MAX · Each integer type declares its own `MIN`, `MAX`, `MINMAX`, `MAXNUM` and `MINNUM`.
  - c2 · property · walk: integer MIN and MAX · So under walk the family answers at the type its arguments promote to.
  - c3 · pointer · · It builds P-47.
  - c4 · property · walk: numerals with NN32 · Under walk an `NN32` operator with a numeral answers an `NN32`, the numeral converting into `NN32`.
  - c5 · defect · the compiled runtime: integer MIN and MAX · Compiled, `NN32` with `ZZ32` or `ZZ64` answers `ZZ` (R-442).
  - c6 · tests · the library: integer MIN and MAX · Gated by `IntegerMinMaxRungM.fss` and `IntegerMaxNumMinNum.fss`; c4 by `NumeralWithNN32.fss`.
  - c7 · pointer · · Detail in `rung-integer-minmax/REPORT.md`.
- Overlap:
  - c1, c2: none found (searched `MAXNUM`, `IntegerMinMaxRungM`, `MINMAX`).
  - c4: F-341 (a numeral converts where its place fixes a type). Searched `NN32`, `NumeralWithNN32`.
  - c5: F-173 (R-442: a `ZZ32` and an `NN32` instantiate at `ZZ`, `XXXInferPromoteNN32`). Searched `row 442`.
- Checks: stale: "R-442's text (read to 330 characters) names `^` on `ZZ64`, shifts, `GCD` and `LCM` on `NN32`/`NN64`, not MIN or MAX or 'NN32 with ZZ32 answers ZZ'. Kind: a ledger row's status disagrees. Source: scout-landed-1.md, F-138, Exists."
- Shape: one subject (integer MIN and MAX), with a side claim c4. Title: each type declares its own, so walk answers at the promoted type; the body serves it.
~~~

### F-139
- The map's line: F-139 · rewritten in place: "the library: the flat number types" (owner F-131) · defects: R-387 (3); R-528 (4); R-529 (5) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-flat "the library: the flat number types", owner F-131 (claims 1, 2, 3, 4, 5, 6, 7).
- Defect: claim 3, ledger row 387.
- Defect: claim 4, ledger row 528.
- Defect: claim 5, ledger row 529.
- Group of overlap O33, "A numeral at a call": the declaration that a numeral's coercion reaches (R-528); with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-341 (not in this chunk, chunk numerals), F-342 (not in this chunk, chunk numerals), F-349 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals).
- Group of overlap O74, "The flat tower and Number": RR32 a sibling, Number declares nothing (R-528); with F-79 (not in this chunk, chunk numerals), F-131 (in this chunk), F-151 (not in this chunk, chunk arrays), F-168 (in this chunk), F-227 (not in this chunk, chunk comprises), F-323 (not in this chunk, chunk natives), F-324 (in this chunk), F-366 (not in this chunk, chunk numerals).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role condition, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-139, "`RR32` is a sibling of `RR64` under `Number`"

- Claims:
  - c1 · property · the library: RR32's place · `RR32` is a sibling of `RR64` under `Number`, `RR64` converts from it, and nothing converts into it.
  - c2 · property · walk: RR32 arithmetic · Under walk two `RR32`s answer an `RR32`, and an `RR32` with an `RR64`, a float numeral or a `ZZ32` answers an `RR64`.
  - c3 · defect · walk: coercion at type checks · A typed binding converts an `RR32`, but a declared return does not (R-387).
  - c4 · defect · the compiled runtime: RR32 in the prelude · Compiled, `=` at the prelude's `RR32` overflows the stack, save `c = 0`, refused statically (R-528).
  - c5 · defect · the compiled runtime: RR32 in the prelude · Compiled, two `RR32`s answer an `RR64` (R-529).
  - c6 · tests · the library: RR32's place · Gated by `RR32SiblingRungV.fss`.
  - c7 · pointer · · Detail in `rung-rr32-sibling/REPORT.md`.
- Overlap:
  - c1: F-131 ("`RR64` converts from `RR32` too (F-139)"), F-79 (`RR32` from the numeral types), F-168, the skill (SKILL.md lists `RR32` among the siblings). Searched `RR32`, `siblings`.
  - c3: F-128 (R-387). Searched `row 387`.
  - c4: F-366 (`u = 0` at `RR32` refused, an ambiguous coercion, R-528). Searched `row 528`.
  - c5: none found (searched `row 529`).
- Checks: no finding. Scout: the test found; R-387, R-528, R-529 agree.
- Shape: one subject (RR32), across paths. Title: `RR32` a sibling; the body serves it.
~~~

### F-261
- The map's line: F-261 · merged into F-331: a consequence of F-331 and F-263 · parts: "the library: integer powers" (2 with 3) to F-263 · defects: no row named (3) · refreshed.
- Shape: one subject. Disposition: merged. Merged into F-331 (in this chunk): a consequence of F-331 and F-263.
- Subjects of its claims: L-conv "the library: integer conversions", owner F-331 (claims 1, 4); L-power "the library: integer powers", owner F-263 (claims 2, 3).
- A part goes to another entry: claim 2, subject "the library: integer powers", owner F-263, to F-263 (in this chunk).
- Defect: claim 3, ledger row .
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-125 (in this chunk), F-126 (in this chunk), F-132 (in this chunk), F-172 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-313 (in this chunk), F-314 (not in this chunk, chunk natives), F-316 (in this chunk), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-331
  - claim 2: role claim, fate move F-263
  - claim 3: role evidence, fate move F-263
  - claim 4: fate move F-331
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-261, "Under walk, `unsigned` reinterprets the bits"

- Claims:
  - c1 · property · walk: integer conversions · Under walk `unsigned` reinterprets the bits: `unsigned(-1)` is `4294967295`.
  - c2 · property · walk: integer power · So a negative exponent converted for an unsigned power overflows: `2^unsigned(-1)` raises `IntegerOverflow`, not a sign error.
  - c3 · defect · walk: integer power · No test checks it.
  - c4 · pointer · · Detail in `reviews/integer-power-fable-judgement.md` sections 8 and 9.
- Overlap:
  - c1: F-331 ("`narrow`, `widen`, `signed`, `unsigned` and `big` keep the bits"), F-172 (the same in the specification), F-132 (low-bits conversions raise nothing). Searched `unsigned`, `unsigned(-1)`.
  - c2: F-263 (a power at any other base raises `IntegerOverflow`), F-132. Searched `2^unsigned`, `negative exponent`.
- Checks: no finding. Scout: no test named, as the entry says.
- Shape: one subject, a consequence of F-331 and F-263. Title: `unsigned` reinterprets bits, so the power overflows; the body serves it.
~~~

### F-263
- The map's line: F-263 · rewritten in place: "the library: integer powers" (owner) · defects: R-441 (8); R-523 (9) · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: L-power "the library: integer powers", owner F-263 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11).
- Defect: claim 8, ledger row 441.
- Defect: claim 9, ledger row 523.
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (not in this chunk, chunk numerals), F-73 (not in this chunk, chunk inference), F-74 (not in this chunk, chunk numerals), F-79 (not in this chunk, chunk numerals), F-118 (not in this chunk, chunk numerals), F-123 (not in this chunk, chunk numerals), F-131 (in this chunk), F-140 (not in this chunk, chunk sizes), F-262 (not in this chunk, chunk numerals), F-304 (not in this chunk, chunk numerals), F-326 (in this chunk), F-339 (not in this chunk, chunk numerals), F-340 (not in this chunk, chunk numerals), F-341 (not in this chunk, chunk numerals), F-342 (not in this chunk, chunk numerals), F-345 (not in this chunk, chunk numerals), F-347 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-402 (not in this chunk, chunk numerals), F-407 (not in this chunk, chunk numerals).
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-125 (in this chunk), F-126 (in this chunk), F-132 (in this chunk), F-172 (in this chunk), F-261 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-313 (in this chunk), F-314 (not in this chunk, chunk natives), F-316 (in this chunk), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role requirement, fate stays
  - claim 8: fate stays
  - claim 9: fate stays
  - claim 10: role evidence, fate stays
  - claim 11: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-263, "In the interpreter's library each integer power is declared to answer its base's own type"

- Claims:
  - c1 · property · the library: integer power · In the interpreter's library each integer power answers its base's own type.
  - c2 · property · walk: integer power · Under walk, at a negative exponent, 1 and -1 give their exact power, 0 raises `DivisionByZero`, and any other base raises `IntegerOverflow`, on five types and any integer exponent type.
  - c3 · pointer · · It builds P-153.
  - c4 · property · walk: integer power · So `2^(-1)` raises `IntegerOverflow`, a numeral being a `ZZ32` (F-74) and the fold leaving it (F-262).
  - c5 · property · the library: integer power · `QQ`'s power takes any integer exponent type; for a fraction, write `2.0^(-1)` or `(2/3)^(-1)`.
  - c6 · property · the checker: integer power · The compiled checker accepts the library's own uses of these powers (the distance stage).
  - c7 · detail · the library: integer power · microGPT's only integer power is in `strToInt`, at a nonnegative exponent.
  - c8 · defect · the compiled runtime: integer power · The compiled library's `ZZ32` power gives 0 at a negative exponent for bases other than 0, 1, -1, and a raw `RuntimeException` at 0 (R-441).
  - c9 · defect · the compiled runtime: integer power · Its overflow throws a raw Java exception or saturates quietly (R-523), which P-153 lists.
  - c10 · tests · walk: integer power · `IntegerPowerContractWalk.fss`, `QQPowerExponent.fss`; compiled, the expected failure `XXXIntegerPowerContractCompiled.test`.
  - c11 · pointer · · Detail in `rung-integer-power/REPORT.md` and `perf-probes/integer-power/REPORT.md`.
- Overlap:
  - c1, c2: F-172 ("At a negative power, the bases 1 and -1 give their exact power, a base of 0 throws `DivisionByZero` ... The library follows the same power rule under walk; the compiled path's own library does not (F-263)"), F-327 (P-153 holds at the bare bindings), the skill (revival-changes.md:114). Searched `DivisionByZero`, `P-153`, `negative exponent`.
  - c4: F-262 (the fold leaves the base), F-261 (`2^unsigned(-1)` raises). Searched `2^`.
  - c6: none found (searched `distance stage` with power).
  - c8: none found (searched `row 441`).
  - c9: F-132 ("`^` saturates, throws an uncatchable Java exception or adds (R-523, R-524, R-525)"). Searched `row 523`.
- Checks: no finding. Scout: tests found; R-441, R-523 agree. History: the scrape "at the curator's word of 2026-10-22".
- Shape: several subjects (the library and walk: integer power; the compiled runtime: integer power). Title: each power answers its base's type, with walk's negative-exponent rule; the body serves it.
~~~

### F-280
- The map's line: F-280 · rewritten in place: "the library: equality and equivalence" (owner) · defects: R-807 (2).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-equal "the library: equality and equivalence", owner F-280 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 2, ledger row 807.
- Group of overlap O79, "Equality": =/=, SEQV, Number's equality; with F-131 (in this chunk), F-324 (in this chunk), F-326 (in this chunk), F-328 (not in this chunk, chunk natives), F-341 (not in this chunk, chunk numerals), F-343 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-374 (not in this chunk, chunk runtime).
- Sent here by the map: claim 7 of F-366 (not in this chunk, chunk numerals), subject "the library: equality and equivalence", owner F-280.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-280, "The library's `=/=` over `Any` and its three-argument `assert` see a value's own `=` only through a `FortressLibrary` trait"

- Claims:
  - c1 · property · the library: equality and =/= · The library's `=/=` over `Any` and its three-argument `assert` call `=` in `FortressLibrary`'s scope (`FortressLibrary.fss:98`, `:308`).
  - c2 · defect · the library: equality and =/= · A type's own `=` reaches them only through a `FortressLibrary` trait's `=`, such as `Equality`'s; otherwise they compare by identity (R-807).
  - c3 · property · the library: equality and =/= · A type extending `Equality` reaches `Equality`'s `=/=`, the negation of its `=` (`:102`; F-366), before the one over `Any`.
  - c4 · property · the library: list equality · `List` extends `Equality[\List[\E\]\]` outside its conditional order (`List.fsi:67`), so a list's `=` stays elementwise whatever the condition.
  - c5 · tests · the library: equality and =/= · `XXXNotEqualOwnEquality`, `ListEqualityElementwise`.
  - c6 · pointer · · Detail in `rung-slices-list-equality/REPORT.md`.
- Overlap:
  - c1, c2: the skill (tests-writing.md:32 "It and `=/=` call a type's own `=` only if the type extends a `FortressLibrary` trait that declares `=`, such as `Equality` (ledger R-807)"). Searched `row 807`, `=/=`.
  - c3: F-366 ("`Equality[\T\]` declares `opr =/=(self, other:T)` as the negation of the type's `=` (`Library/FortressLibrary.fss:102`), which a type that extends `Equality` reaches before the `=/=` over `Any` (`:98`)"). Searched `Equality[\`, `=/=`.
  - c4: none found (searched `ListEquality`, `List.fsi:67`).
- Checks: no finding. Scout: tests and files found; R-807 agrees.
- Shape: one subject (the library: equality), with c4 its consequence for `List`. Title: `=/=` and `assert` see a type's `=` only through a library trait, so `List` extends `Equality`; the body serves it.
~~~

### F-305
- The map's line: F-305 · stays as it is: "the library: GCD, LCM and CHOOSE" (owner F-316) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-gcd "the library: GCD, LCM and CHOOSE", owner F-316 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Group of overlap O59, "CHOOSE and divisors": R-887; with F-314 (not in this chunk, chunk natives), F-316 (in this chunk).
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-125 (in this chunk), F-126 (in this chunk), F-132 (in this chunk), F-172 (in this chunk), F-261 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-313 (in this chunk), F-314 (not in this chunk, chunk natives), F-316 (in this chunk), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role requirement, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role claim, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role evidence, serves 4, fate stays
  - claim 7: role evidence, serves 1, 4, fate stays
  - claim 8: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-305, "`CHOOSE` on `ZZ32` and `ZZ64` names its helper on both paths, and the helper is exact ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-2.md): F-305 · rewritten in place: "the library: GCD, LCM and CHOOSE" (owner F-316) · out: history 5; detail 6.
- Now: F-305 · stays as it is: "the library: GCD, LCM and CHOOSE" (owner F-316) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the library: GCD, LCM and CHOOSE · `CHOOSE` on `ZZ32` and `ZZ64` names its helper on both paths, `intOverflowingChoose` and `longOverflowingChoose` (`FortressLibrary.fss:918`, `:1030`). → stays
  - c2 · pointer · requirement of c1 · the library: GCD, LCM and CHOOSE · It builds P-73. → stays
  - c3 · property · condition of c1 · the library: GCD, LCM and CHOOSE · The prelude binds them too, `NN32`'s compiled `CHOOSE` through the `ZZ64` helper; the one library's `NN32` names `unsignedIntOverflowingChoose` (F-313). → stays
  - c4 · property · claim · the library: GCD, LCM and CHOOSE · The helpers are exact and raise `IntegerOverflow` past their tables, from `34 CHOOSE 17` on `ZZ32` and `68 CHOOSE 34` on `ZZ64`. → stays
  - c5 · property (on 2026-11-24 history) · claim · the library: GCD, LCM and CHOOSE · Each slow-path call has its own scratch array, so calls in parallel share no state. → stays
  - c6 · detail · evidence of c4 · the library: GCD, LCM and CHOOSE · Swept against the exact value, 64,649,240 `ZZ64` pairs and 6,023,925 `ZZ32` pairs give walk's glue arithmetic; code lines `simpleIntArith.java:174-175`, `:222-225` and others. → stays
  - c7 · tests · evidence of c1, c4 · the library: GCD, LCM and CHOOSE · Five helper tests and two guards, `ChooseHelperWalk.fss` to `ChooseZZ64Walk.fss`. → stays
  - c8 · pointer · evidence of c1 · the library: GCD, LCM and CHOOSE · Detail in `rung-natives-choose/REPORT.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-2.md`, F-305; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: `CHOOSE` on `ZZ32` and `ZZ64` names its helper, which is exact, raises `IntegerOverflow` where the result does not fit and shares no state (c1, c4, c5); the body serves it.
- Note: c5 is the opening's third claim (no state shared between calls), stated as a repair; c6 is the sweep that shows c4, observed.
~~~

### F-316
- The map's line: F-316 · rewritten in place: "the library: GCD, LCM and CHOOSE" (owner) · cut: plan 9 · defects: R-334, R-337, R-385 (7) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-gcd "the library: GCD, LCM and CHOOSE", owner F-316 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Claims to move out of the entry, by kind: plan 9.
- Defect: claim 7, ledger rows 334, 337, 385.
- Group of overlap O59, "CHOOSE and divisors": R-887; with F-305 (in this chunk), F-314 (not in this chunk, chunk natives).
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-125 (in this chunk), F-126 (in this chunk), F-132 (in this chunk), F-172 (in this chunk), F-261 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-313 (in this chunk), F-314 (not in this chunk, chunk natives), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: fate gone
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role requirement, serves 1, fate stays
  - claim 6: role requirement, serves 5, fate stays
  - claim 7: role evidence, serves 1, 2, fate stays
  - claim 8: role evidence, serves 1, fate stays
  - claim 9: role history, fate cut
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-316, "Under walk, `GCD` and `LCM` are nonnegative, `0 LCM 0` is 0, and on the five integer ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-2.md): F-316 · split: keeps "the library: GCD, LCM and CHOOSE" (owner) · parts: "the library: fixed-width overflow" (4) to F-132; "the library: ranges" (6) to F-133 · defects: R-887 (3).
- Now: F-316 · rewritten in place: "the library: GCD, LCM and CHOOSE" (owner) · cut: plan 9 · defects: R-334, R-337, R-385 (7) · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: GCD, LCM and CHOOSE · Under walk `GCD` and `LCM` are nonnegative and `0 LCM 0` is 0, on the four fixed widths and on `ZZ`. → stays
  - c2 · property · claim · the library: GCD, LCM and CHOOSE · On the five integer types `n CHOOSE k` answers 0 for `k < 0`, or `k > n` at a natural `n`; `ChooseZZOutOfRangeWalk.fss` gates `ZZ`'s case. → stays
  - c3 · defect · gone at the base · the library: GCD, LCM and CHOOSE · On `ZZ`, `CHOOSE` answers 1 there, where the specification gives 0 (R-887, `XXXChooseZZOutOfRangeWalk.fss`).
  - c4 · property · condition of c1 · the library: GCD, LCM and CHOOSE · A `GCD`, `LCM` or `CHOOSE` result its type cannot hold, such as `MIN GCD 0`, raises `IntegerOverflow` (F-132). → stays
  - c5 · property · requirement of c1 · the library: GCD, LCM and CHOOSE · `LCM` carries no sign, so code that takes a direction from it computes the sign itself, as the team's `RangePrototype.fss` does. → stays
  - c6 · property · requirement of c5 · the library: GCD, LCM and CHOOSE · The library's ranges do not depend on that sign. → stays
  - c7 · tests · evidence of c1, c2 · the library: GCD, LCM and CHOOSE · Gated by `IntSemanticsRungI.fss` (R-334, R-385, fixed) and `PowChooseLcmRungE.fss` (R-337, fixed). → stays; description to R-334, R-337, R-385
  - c8 · pointer · evidence of c1 · the library: GCD, LCM and CHOOSE · Detail in `rung-int-semantics-walk/REPORT.md`. → stays
  - c9 · plan · history · the library: GCD, LCM and CHOOSE · What `ZZ`'s `CHOOSE` should answer at a negative `n` is an open question, review-queue item 333. → cut
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-2.md`, F-316; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: under walk `GCD` and `LCM` are nonnegative, `0 LCM 0` is 0, and `CHOOSE` out of range answers 0 (c1, c2); the body serves it.
- Note: c4 (a result its type cannot hold overflows) limits c1, and c6 bounds what c5 means; both stay and no longer move to F-132 and F-133. c9 names a review-queue item, which an entry does not hold; c2's "at a natural `n`" already gives the limit. R-887 is fixed and c3 is gone.
~~~

### F-324
- The map's line: F-324 · split: keeps "the library: the flat number types" (owner F-131) · parts: "the library: equality and equivalence" (4 with 5) to F-280, copying 7 · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: L-flat "the library: the flat number types", owner F-131 (claims 1, 2, 3, 6, 7, 8, 9); L-equal "the library: equality and equivalence", owner F-280 (claims 4, 5).
- A part goes to another entry: claim 4, subject "the library: equality and equivalence", owner F-280, to F-280 (in this chunk).
- Group of overlap O60, "asFloat and asRR64": the conversions to RR64; with F-311 (not in this chunk, chunk natives), F-323 (not in this chunk, chunk natives).
- Group of overlap O74, "The flat tower and Number": RR32 a sibling, Number declares nothing (R-528); with F-79 (not in this chunk, chunk numerals), F-131 (in this chunk), F-139 (in this chunk), F-151 (not in this chunk, chunk arrays), F-168 (in this chunk), F-227 (not in this chunk, chunk comprises), F-323 (not in this chunk, chunk natives), F-366 (not in this chunk, chunk numerals).
- Group of overlap O79, "Equality": =/=, SEQV, Number's equality; with F-131 (in this chunk), F-280 (in this chunk), F-326 (in this chunk), F-328 (not in this chunk, chunk natives), F-341 (not in this chunk, chunk numerals), F-343 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-374 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role requirement, serves 1, fate stays
  - claim 3: fate gone
  - claim 4: role claim, fate move F-280
  - claim 5: role condition, serves 4, fate move F-280
  - claim 6: role requirement, serves 1, fate stays
  - claim 7: role evidence, serves 1, 9, 4, fate stays, copies F-280
  - claim 8: role evidence, serves 1, fate stays
  - claim 9: role claim, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-324, "The one library's `Number` declares nothing; each number type declares its own getter ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-2.md): F-324 · split: keeps "the library: the flat number types" (owner F-131) · parts: "the library: equality and equivalence" (4, 5) to F-280 · defects: no row named (3).
- Now: F-324 · split: keeps "the library: the flat number types" (owner F-131) · parts: "the library: equality and equivalence" (4 with 5) to F-280, copying 7 · refreshed.
- Claims:
  - c1 · property · claim · the library: the flat number types · The one library's `Number` declares nothing: its `comprises`, `asFloat`, `=` and `exactValue` are struck (`FortressLibrary.fss:381-382`, `.fsi:289-290`). → stays
  - c2 · pointer · requirement of c1 · the library: the flat number types · It builds P-160's second step and P-165. → stays
  - c3 · defect · gone at the base · the library: the flat number types · The types declare `asFloat`, not P-165's getter `asRR64` (no row).
  - c4 · property · claim · the library: equality and equivalence · 42 declarations give a pair of `=` for each of the 21 coercions, so two numbers of different types compare by value where a coercion joins them. → moves to F-280
  - c5 · property · condition of c4 · the library: equality and equivalence · Otherwise they compare by the fallback `a SEQV b` or a written `x.asRR64 = y`; a program's own number type by its own `=` or the fallback. → moves to F-280
  - c6 · property · requirement of c1 · the library: the flat number types · The vector norm is declared at each of the eight types, and the reflective generator chooses among the five formerly listed types. → stays
  - c7 · tests · evidence of c1, c9, c4 · the library: the flat number types · Nine tests, from `AsRR64GetterWalk` to the team's `ReflectiveQuickCheckTest`. → stays; copied to F-280
  - c8 · pointer · evidence of c1 · the library: the flat number types · Detail in `rung-number-open/REPORT.md` and, for the getter, `rung-as-rr64-getter/REPORT.md`. → stays
  - c9 · property · claim · the library: the flat number types · The eight types declare `getter asRR64(): RR64` in their apis, abstract in `QQ`, and no type declares `asFloat`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-2.md`, F-324; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the one library's `Number` declares nothing, and each number type declares its own getter `asRR64` (c1, c9); its `=` pairs (c4, c5) are F-280's.
~~~

### F-326
- The map's line: F-326 · rewritten in place: "the library: equality and equivalence" (owner F-280) · defects: R-908 (4); R-923 (7) · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: L-equal "the library: equality and equivalence", owner F-280 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 4, ledger row 908.
- Defect: claim 7, ledger row 923.
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (not in this chunk, chunk numerals), F-73 (not in this chunk, chunk inference), F-74 (not in this chunk, chunk numerals), F-79 (not in this chunk, chunk numerals), F-118 (not in this chunk, chunk numerals), F-123 (not in this chunk, chunk numerals), F-131 (in this chunk), F-140 (not in this chunk, chunk sizes), F-262 (not in this chunk, chunk numerals), F-263 (in this chunk), F-304 (not in this chunk, chunk numerals), F-339 (not in this chunk, chunk numerals), F-340 (not in this chunk, chunk numerals), F-341 (not in this chunk, chunk numerals), F-342 (not in this chunk, chunk numerals), F-345 (not in this chunk, chunk numerals), F-347 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-402 (not in this chunk, chunk numerals), F-407 (not in this chunk, chunk numerals).
- Group of overlap O79, "Equality": =/=, SEQV, Number's equality; with F-131 (in this chunk), F-280 (in this chunk), F-324 (in this chunk), F-328 (not in this chunk, chunk natives), F-341 (not in this chunk, chunk numerals), F-343 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-374 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role requirement, fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-326, "Both paths answer `SEQV` by the specification's rule"

- Claims:
  - c1 · property · walk: strict equivalence · Both paths answer `SEQV` by the specification's rule: different types never, value objects field by field, floats by bits, reference objects and strings only with themselves.
  - c2 · detail · walk: strict equivalence · Walk does it in its value classes and `FTypeObject`'s field list.
  - c3 · property · the compiled runtime: strict equivalence · The compiled path does it in `equality.sEquiv`, reading a `value` object by the mark `ValueObjectMark` that the code generator adds, and tuples element by element.
  - c4 · defect · the compiled runtime: strict equivalence · Until the switch-over a compiled `===` reaches the prelude's family first, which compares numbers, strings and booleans by `=` (P-38, R-908).
  - c5 · property · walk: numerals at places · Under walk a float numeral bound to `RR64` converts, so it is `SEQV` a computed `RR64` of the same bits (F-341).
  - c6 · pointer · · Two string literals of one text are one object on both paths (F-343).
  - c7 · defect · walk: strict equivalence · A tuple of four or more compares by `SEQV` (R-923).
  - c8 · tests · walk: strict equivalence · `StrictEquivalenceRuleWalk.fss`, `ValueObjectCC64Walk.fss`, `StrictEquivalenceRuleCompiled.fss`.
  - c9 · pointer · · Detail in `rung-seqv-meaning/REPORT.md`.
- Overlap:
  - c1: F-328 (`SEQV` over `Any` bound to `equality.sEquiv`), F-374 ("`SEQV` compares the cells by identity"), the skill (revival-changes.md:57, SKILL.md on value objects). Searched `SEQV`, `StrictEquivalence`.
  - c3: the skill (compiler.md:95 `ValueObjectMark`). Searched `ValueObjectMark`.
  - c4: none found (searched `row 908`, `===`).
  - c5: F-341 ("`y: RR64 = 0.5` is `SEQV` a computed 0.5"). Searched `SEQV`.
  - c7: none found (searched `row 923`).
- Checks: no finding. Scout: tests found; R-908, R-923 agree. History: the curator asked on 2026-11-08 that accidental divergences not be recorded as language features.
- Shape: several subjects (walk: strict equivalence; the compiled runtime: strict equivalence), one topic. Title: both paths follow the specification's `SEQV`; the body serves it.
~~~

### F-331
- The map's line: F-331 · rewritten in place: "the library: integer conversions" (owner) · defects: R-349 (7) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-conv "the library: integer conversions", owner F-331 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Defect: claim 7, ledger row 349.
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-125 (in this chunk), F-126 (in this chunk), F-132 (in this chunk), F-172 (in this chunk), F-261 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-313 (in this chunk), F-314 (not in this chunk, chunk natives), F-316 (in this chunk), F-327 (not in this chunk, chunk natives).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role condition, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: fate stays
  - claim 9: role evidence, fate stays
  - claim 10: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-331, "The integer types convert by checked `as…` getters ..."

- Claims:
  - c1 · property · the library: integer conversions · On the five integer types the getters `asZZ32` to `asZZ` keep the value or raise `IntegerOverflow`.
  - c2 · detail · the library: integer conversions · Of the 25 getters, 5 are identities, 7 equal the coercions, 13 can raise (8 Fortress bodies, 5 bare helper bindings).
  - c3 · property · the library: integer conversions · `bitsAsNN32`/`bitsAsNN64` equal `unsigned`, and `bitsAsZZ32`/`bitsAsZZ64` equal `signed`.
  - c4 · property · the library: integer conversions · `narrow`, `widen`, `signed`, `unsigned` and `big` keep the bits on every type where they apply, and return a value already of the result type.
  - c5 · property · the library: integer conversions · `ZZ` has `big` only, so `narrow(z)` of a `ZZ` finds no declaration (write `z.asZZ32`).
  - c6 · property · walk: integer conversions · Under walk no conversion goes through a coercion.
  - c7 · defect · the compiled runtime: integer conversions · Until the switch-over the compiled prelude has 8 of the 25 getters and no `big` (R-349).
  - c8 · pointer · · F-299 counts the bindings.
  - c9 · tests · the library: integer conversions · `IntegerConversionsWalk`, `IntegerConversionHelpersCompiled`, `XXXZZNarrowRungP`.
  - c10 · pointer · · Detail in `rung-integer-conversions/REPORT.md`.
- Overlap:
  - c1: F-172 ("The getters `asZZ32` ... keep the value or throw `IntegerOverflow`"), F-124 (`asZZ32` throws out of range), F-132, the skill (revival-changes.md:110). Searched `asZZ32`, `getter`.
  - c3: none found (searched `bitsAs`).
  - c4: F-172 ("`narrow`, `widen`, `signed`, `unsigned` and `big` keep the bits and throw nothing"), F-132, F-124 (`narrow` keeps the low 32 bits), F-261 (`unsigned` reinterprets). Searched `narrow`, `unsigned`.
  - c5: F-172 ("`ZZ` has neither `narrow` nor `widen`"). Searched `` `big` ``.
  - c7: none found (searched `row 349`).
- Checks: no finding. Scout: tests found; R-349 agrees.
- Shape: one subject. Title: checked getters, bit getters, low-bits names, and `ZZ` out only by getters; the body serves it, and F-172 says most of it of the specification.
~~~

### F-388
- The map's line: F-388 · stays as it is: "the library: the number types as value objects" (owner F-379) · defects: R-1081 (8); R-1082 (9) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-valobj "the library: the number types as value objects", owner F-379 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11).
- Defect: claim 8, ledger row 1081.
- Defect: claim 9, ledger row 1082.
- Group of overlap O1, "Boxing and the cost of compiled loops": the boxing of every number, its 6-7x cost, and what C2 inlines; with F-11 (not in this chunk, chunk runtime), F-12 (not in this chunk, chunk runtime), F-18 (not in this chunk, chunk sizes), F-40 (not in this chunk, chunk sizes), F-301 (not in this chunk, chunk natives), F-302 (not in this chunk, chunk runtime), F-358 (not in this chunk, chunk runtime).
- Group of overlap O14, "Native exceptions and helper raises": a native's raise that a catch sees, LibraryNames, division by zero; with F-24 (not in this chunk, chunk natives), F-180 (not in this chunk, chunk natives), F-299 (not in this chunk, chunk natives), F-306 (not in this chunk, chunk natives), F-308 (not in this chunk, chunk natives), F-312 (not in this chunk, chunk natives), F-332 (not in this chunk, chunk natives), F-336 (not in this chunk, chunk natives), F-353 (not in this chunk, chunk runtime), F-396 (not in this chunk, chunk runtime).
- Group of overlap O21, "Library selection and the one library compiled": FORTRESS_LIBRARY=one, the fourteen compiled to jars, the departures by row (1098, 1101, 1103, 1137); with F-9 (not in this chunk, chunk runtime), F-34 (not in this chunk, chunk runtime), F-288 (not in this chunk, chunk export), F-293 (not in this chunk, chunk natives), F-296 (not in this chunk, chunk overloading), F-336 (not in this chunk, chunk natives), F-352 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-381 (not in this chunk, chunk runtime), F-390 (not in this chunk, chunk runtime), F-396 (not in this chunk, chunk runtime), F-404 (not in this chunk, chunk harness), F-410 (not in this chunk, chunk runtime).
- Group of overlap O85, "The number types as value objects": the payload classes, the merger of the five types; with F-75 (not in this chunk, chunk overloading), F-131 (in this chunk), F-136 (not in this chunk, chunk sizes), F-301 (not in this chunk, chunk natives), F-302 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-359 (in this chunk), F-361 (in this chunk), F-375 (not in this chunk, chunk overloading), F-379 (in this chunk), F-382 (not in this chunk, chunk sizes), F-395 (not in this chunk, chunk natives), F-396 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role mechanism, serves 2, fate stays
  - claim 4: role mechanism, serves 2, fate stays
  - claim 5: role mechanism, serves 2, fate stays
  - claim 6: role requirement, serves 1, fate stays
  - claim 7: role requirement, serves 1, fate stays
  - claim 8: role requirement, serves 1, fate stays
  - claim 9: role requirement, serves 1, fate stays
  - claim 10: role evidence, serves 1, 6, fate stays
  - claim 11: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-388, "The compiler's prelude declares its seven number types as value objects, whose classes ..."

- Base: unchanged since 2026-11-24; one of the seven that the map kept whole across subjects. On 2026-11-24 (claims-landed-3.md): F-388 · rewritten in place: "the library: the number types as value objects" (owner F-379) · defects: R-1081 (8); R-1082 (9).
- Now: F-388 · stays as it is: "the library: the number types as value objects" (owner F-379) · defects: R-1081 (8); R-1082 (9) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the library: the number types as value objects · `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `RR32` and `RR64` are `value object`s in `CompilerBuiltin` → stays
  - c2 · property · claim · the library: the number types as value objects · Each object's class extends the abstract payload class `compiler/runtimeValues/F<T>`, which holds the JVM value → stays
  - c3 · property · mechanism of c2 · the library: the number types as value objects · Descriptors, stamped instances and the RTTI's `className()` name the type by the payload class, while the RTTI's class stays the object's, so the type lies below its traits at run time → stays
  - c4 · property · mechanism of c2 · the library: the number types as value objects · A dotted call casts its receiver to the object's class → stays
  - c5 · property · mechanism of c2 · the library: the number types as value objects · `F<T>.make` reaches the object class's `make` by the name that `LibraryNames` gives; under the selection the code generator writes the one library's seven over the same payload classes, by the second set's `LibraryNames` (F-396) → stays
  - c6 · property · requirement of c1 · the library: the number types as value objects · So a program's object below a number type is refused at the compile → stays
  - c7 · property · requirement of c1 · the library: the number types as value objects · An overloading at `ZZ32` beside one at a program's trait is valid → stays
  - c8 · defect · requirement of c1 · the library: the number types as value objects · A `typecase` clause at such a trait over a number is refused as unreachable (R-1081) → stays; description to R-1081
  - c9 · defect · requirement of c1 · the library: the number types as value objects · A number type named as a value does not compile (R-1082) → stays; description to R-1082
  - c10 · tests · evidence of c1, c6 · the library: the number types as value objects · Tests: three compiled tests → stays
  - c11 · pointer · evidence of c1 · the library: the number types as value objects · Detail in two reports, "The design as built (a point to report)" → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-388; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the compiler's prelude declares its seven number types as value objects over the run time's payload classes (c1, c2); every body claim serves it.
- Verdict on the seven: kept whole. The claims labelled by path are the parts of one design: c2 to c5 are its mechanism (payload classes, descriptors, the receiver's cast, `make` under each library), which a worker on either needs; c6 to c9 are what it means for a program, two of them bare verdicts at R-1081 and R-1082. No claim answers a question apart from the design.
~~~

### F-403
- The map's line: F-403 · split: keeps "the library: equality and equivalence" (owner F-280) · parts: "walk: dispatch on declared domains" (7 with 8, 9) to F-26, copying 12, 13 · cut: defect 10 · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: L-equal "the library: equality and equivalence", owner F-280 (claims 1, 2, 3, 4, 5, 6, 10, 11, 12, 13); W-domains "walk: dispatch on declared domains", owner F-26 (claims 7, 8, 9).
- A part goes to another entry: claim 7, subject "walk: dispatch on declared domains", owner F-26, to F-26 (not in this chunk, chunk overloading).
- Claims to move out of the entry, by kind: defect 10.
- Group of overlap O97, "The boolean operators' top-level form": the one library's top-level boolean operators, a default the curator has not decided; with F-411 (in this chunk).
- Group of overlap O100, "Walk's refusals at load of undeclared or cyclic names": what walk refuses at load that the compiled checker refuses statically; with F-416 (not in this chunk, chunk classes), F-419 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role mechanism, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role evidence, serves 2, fate stays
  - claim 7: role claim, fate move F-26
  - claim 8: role requirement, serves 7, fate move F-26
  - claim 9: role requirement, serves 7, fate move F-26
  - claim 10: role condition, serves 1, fate cut
  - claim 11: fate gone
  - claim 12: role evidence, serves 1, 2, 7, fate stays, copies F-26
  - claim 13: role evidence, serves 1, 7, fate stays, copies F-26
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-403, "The one library declares `EQV` (`≡`) and `NEQV` (`≢`) over two booleans, as top-level ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-403 · split: keeps "the library: equality and equivalence" (owner F-280) · parts: "walk: dispatch on declared domains" (7, 10) to F-26 · out: detail 3, 6, 8 · defects: R-1118 (10); R-1121 (11).
- Now: F-403 · split: keeps "the library: equality and equivalence" (owner F-280) · parts: "walk: dispatch on declared domains" (7 with 8, 9) to F-26, copying 12, 13 · cut: defect 10 · refreshed.
- Claims:
  - c1 · property · claim · the library: equality and equivalence · The one library declares `EQV` and `NEQV` over two booleans as top-level operators beside `<->`, and walk and the compiled path under the one library run them → stays
  - c2 · property · claim · the library: equality and equivalence · On a program's own objects each is a type error → stays
  - c3 · detail · mechanism of c1 · the library: equality and equivalence · `EQV`'s body is `if a then b else NOT b end`, which calls no `=`, and `NEQV`'s is `NOT (a EQV b)`, the specification's definition → stays
  - c4 · property · condition of c1 · the library: equality and equivalence · The specification and the compiler's prelude write both as methods of `Boolean`; the one library keeps top-level operators for the boolean operators, within P-37 → stays
  - c5 · choice · claim · the library: equality and equivalence · That form is a default of the batch's plan, which the curator has not decided → stays
  - c6 · detail · evidence of c2 · the library: equality and equivalence · The messages under walk and compiled for `a ≡ b` on a program's objects → stays
  - c7 · property · claim · walk: dispatch on declared domains · Under walk, a program that imports `AplCore` gets its `≡` and `≢` over `RR64` and arrays in one overload set with the library's two; its own calls give what they gave, and `t ≡ f`, `t ≢ f` print `false`, `true` → moves to F-26
  - c8 · detail · requirement of c7 · walk: dispatch on declared domains · No gated program and no line of microGPT imports `AplCore` → moves to F-26
  - c9 · pointer · requirement of c7 · walk: dispatch on declared domains · That one overload set is what P-181 asks: every visible declaration of the name → moves to F-26
  - c10 · pointer (on 2026-11-24 defect) · condition of c1 · the library: equality and equivalence · An equivalence operator that nothing declares, as `APPROX`, is refused at load under walk (F-416). → cut
  - c11 · defect · gone at the base · the library: equality and equivalence · The one library declares none of `Boolean`'s `⊕`, `⊼` and `⊽`, and no library `majority` (R-1121)
  - c12 · tests · evidence of c1, c2, c7 · the library: equality and equivalence · Tests: one walk, one one-library test → stays; copied to F-26
  - c13 · pointer · evidence of c1, c7 · the library: equality and equivalence · Detail in `rung-boolean-equivalence/REPORT.md` → stays; copied to F-26
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-403; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the one library declares `EQV` and `NEQV` over two booleans, which both paths run, and on a program's objects each is a type error (c1, c2); the `AplCore` overload set (c7) is F-26's.
- Note: c10 is a pointer at the base to F-416, which holds it, and is cut; c11 is gone (R-1121 is fixed; F-411 holds the four declarations). c6, the two observed messages, is c2's evidence.
~~~

### F-411
- The map's line: F-411 · stays as it is: "the library: boolean operators" (owner) · new since 2026-11-24.
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-bool "the library: boolean operators", owner F-411 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Group of overlap O97, "The boolean operators' top-level form": the one library's top-level boolean operators, a default the curator has not decided; with F-403 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role mechanism, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role condition, serves 3, fate stays
  - claim 6: role requirement, serves 1, fate stays
  - claim 7: role evidence, serves 1, 2, fate stays
  - claim 8: role evidence, serves 1, 5, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-411, "The one library declares `OPLUS` (`⊕`), `NAND` (`⊼`) and `NOR` (`⊽`) over two booleans ..."

- Base: new since 2026-11-24.
- Now: F-411 · stays as it is: "the library: boolean operators" (owner) · new since 2026-11-24.
- Claims:
  - c1 · property · claim · the library: boolean operators · The one library declares `OPLUS`, `NAND` and `NOR` over two booleans and `majority` over three, as top-level declarations beside `<->`, `EQV` and `NEQV`. → stays
  - c2 · property · claim · the library: boolean operators · Walk and the compiled path under the one library run them. → stays
  - c3 · property · mechanism of c1 · the library: boolean operators · `OPLUS`'s body is `XOR`'s, `NAND` and `NOR` are `NOT` of `AND` and `OR`, properties of the specification's trait `Boolean`, and `majority` is true where two or three of its arguments are. → stays
  - c4 · choice · condition of c1 · the library: boolean operators · The specification writes the four as methods of `Boolean` and the prelude the three operators; the one library keeps F-403's top-level form, a default that the curator has not decided. → stays
  - c5 · property · condition of c3 · the library: boolean operators · `NOR` follows the trait's property `(a NOR b) = NOT (a OR b)`, not its entry's typeset sentence, which describes `OR`. → stays
  - c6 · property · requirement of c1 · the library: boolean operators · The prelude declares no `majority`, so a program that calls it compiles only under the one library. → stays
  - c7 · tests · evidence of c1, c2 · the library: boolean operators · Tests: `BooleanOplusNandNorMajorityWalk.fss`, `OneLibraryBooleanOplusNandNorMajority.test`. → stays
  - c8 · pointer · evidence of c1, c5 · the library: boolean operators · Detail in `rung-boolean-operators-one-library/REPORT.md`. → stays
- Overlap:
  - c1, c4: F-403 (the top-level form, its default, c4 and c5 there). Searched `OPLUS`, `NAND`, `majority`, "top-level form". c5: none found (searched "typeset", `NOR`): a sentence of the specification's trait `Boolean` that disagrees with its property, which no ledger row holds (searched `ledger-find:NOR`).
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the one library declares `OPLUS`, `NAND`, `NOR` and `majority` over booleans as top-level declarations, which both paths run (c1, c2); the body serves it.
~~~

### F-361
- The map's line: F-361 · merged into F-379: the probe of which F-379 is the landed state · cut: detail 2; history 1, 3-5, 7 · check: cites a thing that is gone · refreshed.
- Shape: mostly history or plan. Disposition: merged. Merged into F-379 (in this chunk): the probe of which F-379 is the landed state.
- Subjects of its claims: L-valobj "the library: the number types as value objects", owner F-379 (claims 1, 2, 6, 7, 8); W-pairs "walk: the load check of a generic beside a plain declaration", owner F-252 (claims 3, 4); B-typecase "both paths: typecase and its bound names", owner F-382 (claims 5).
- Claims to move out of the entry, by kind: history 1, 3, 4, 5, 7; detail 2.
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (not in this chunk, chunk overloading), F-27 (not in this chunk, chunk overloading), F-155 (not in this chunk, chunk overloading), F-159 (not in this chunk, chunk arrays), F-174 (not in this chunk, chunk overloading), F-223 (not in this chunk, chunk overloading), F-252 (not in this chunk, chunk overloading), F-253 (not in this chunk, chunk overloading), F-257 (not in this chunk, chunk overloading), F-258 (not in this chunk, chunk overloading), F-269 (not in this chunk, chunk overloading), F-274 (not in this chunk, chunk overloading), F-275 (not in this chunk, chunk overloading), F-277 (not in this chunk, chunk overloading), F-296 (not in this chunk, chunk overloading), F-318 (not in this chunk, chunk overloading), F-375 (not in this chunk, chunk overloading), F-379 (in this chunk), F-405 (not in this chunk, chunk overloading).
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-27 (not in this chunk, chunk overloading), F-44 (not in this chunk, chunk comprises), F-49 (not in this chunk, chunk overloading), F-50 (not in this chunk, chunk overloading), F-75 (not in this chunk, chunk overloading), F-80 (not in this chunk, chunk overloading), F-142 (not in this chunk, chunk overloading), F-174 (not in this chunk, chunk overloading), F-223 (not in this chunk, chunk overloading), F-252 (not in this chunk, chunk overloading), F-257 (not in this chunk, chunk overloading), F-274 (not in this chunk, chunk overloading), F-296 (not in this chunk, chunk overloading), F-376 (not in this chunk, chunk sizes), F-405 (not in this chunk, chunk overloading).
- Group of overlap O85, "The number types as value objects": the payload classes, the merger of the five types; with F-75 (not in this chunk, chunk overloading), F-131 (in this chunk), F-136 (not in this chunk, chunk sizes), F-301 (not in this chunk, chunk natives), F-302 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-359 (in this chunk), F-375 (not in this chunk, chunk overloading), F-379 (in this chunk), F-382 (not in this chunk, chunk sizes), F-388 (in this chunk), F-395 (not in this chunk, chunk natives), F-396 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role history, fate cut
  - claim 2: role history, fate cut
  - claim 3: role history, fate cut
  - claim 4: role history, fate cut
  - claim 5: role history, fate cut
  - claim 6: fate move F-379
  - claim 7: role history, fate cut
  - claim 8: fate move F-379
- Its claims, from claims-arrays.md, word for word:

~~~
## F-361, "With the five number traits merged with their objects in a scratch tree ..."

- Claims:
  1. [history] {the library: number types as objects} In a scratch tree on `832f7d0d91`, the merge of five number traits with their objects kept the checker count and distance at 0 and microGPT's quick checks passing.
  2. [detail] {the library: number types as objects} The merge touched 12 files, the library and 78 lines of walk's Java, no checker or code generator file and no model line.
  3. [history] {walk: overload check at load} Of 830 `testSystem` tests 829 passed, and `XXXGenericBesidePlainReturnParam` passed for a wrong reason (R-550, R-998).
  4. [history] {walk: overload check at load} Two other gaps were widened: R-997 and R-542.
  5. [history] {walk: typecase} On that code a `typecase` arm naming a removed object matched every value (R-959).
  6. [property] {the library: number types as objects} On `main` the five are value objects (F-379), R-998, R-997, R-542, R-550 and R-959 are fixed, and an arm at a removed name is refused (F-382).
  7. [history] {the library: number types as objects} Measured once; no test holds it; the compiled tests and `testFast` were not run.
  8. [pointer] Detail in `plan-31/probes/number-object-merge.md`.
- Overlaps:
  - 1, 6: F-379 (the landed state), F-75 and F-375 ("With the five number types merged with their objects (P-178, F-379)") [merge, five number].
  - 3, 4: F-375 (R-998, R-997, R-550), F-75 (R-542) [R-998 ...].
  - 5: F-379 ("'Int is undefined.' (R-959, fixed; F-382)"), F-382 [R-959].
- Checks: the test `XXXGenericBesidePlainReturnParam` is not found; it is now `tests/GenericBesidePlainReturnParam.fss`: cites a thing that is gone or moved (stale, F-361). Rows all FIXED, agree with "fixed since" (scout 4).
- Shape: mostly history or plan.
- Title: states a probe's result and that its gaps are fixed; the body serves it; the present state (6) is F-379's.
~~~

### F-379
- The map's line: F-379 · split: keeps "the library: the number types as value objects" (owner) · parts: "walk: the load check of a generic beside a plain declaration" (7 with 8) to F-252, copying 12 · defects: R-959 (4); R-550 (7); R-697, R-1044 (8) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: L-valobj "the library: the number types as value objects", owner F-379 (claims 1, 2, 3, 4, 5, 6, 9, 10, 11, 12); W-pairs "walk: the load check of a generic beside a plain declaration", owner F-252 (claims 7, 8).
- A part goes to another entry: claim 7, subject "walk: the load check of a generic beside a plain declaration", owner F-252, to F-252 (not in this chunk, chunk overloading).
- Defect: claim 4, ledger row 959.
- Defect: claim 7, ledger row 550.
- Defect: claim 8, ledger rows 1044, 697.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (not in this chunk, chunk overloading), F-27 (not in this chunk, chunk overloading), F-155 (not in this chunk, chunk overloading), F-159 (not in this chunk, chunk arrays), F-174 (not in this chunk, chunk overloading), F-223 (not in this chunk, chunk overloading), F-252 (not in this chunk, chunk overloading), F-253 (not in this chunk, chunk overloading), F-257 (not in this chunk, chunk overloading), F-258 (not in this chunk, chunk overloading), F-269 (not in this chunk, chunk overloading), F-274 (not in this chunk, chunk overloading), F-275 (not in this chunk, chunk overloading), F-277 (not in this chunk, chunk overloading), F-296 (not in this chunk, chunk overloading), F-318 (not in this chunk, chunk overloading), F-361 (in this chunk), F-375 (not in this chunk, chunk overloading), F-405 (not in this chunk, chunk overloading).
- Group of overlap O65, "Type assumptions": asif at a receiver and an argument; with F-34 (not in this chunk, chunk runtime), F-325 (not in this chunk, chunk classes), F-391 (not in this chunk, chunk classes).
- Group of overlap O85, "The number types as value objects": the payload classes, the merger of the five types; with F-75 (not in this chunk, chunk overloading), F-131 (in this chunk), F-136 (not in this chunk, chunk sizes), F-301 (not in this chunk, chunk natives), F-302 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-359 (in this chunk), F-361 (in this chunk), F-375 (not in this chunk, chunk overloading), F-382 (not in this chunk, chunk sizes), F-388 (in this chunk), F-395 (not in this chunk, chunk natives), F-396 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role mechanism, serves 2, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role requirement, serves 1, fate stays
  - claim 6: role claim, fate stays
  - claim 7: role claim, fate move F-252
  - claim 8: role condition, serves 7, fate move F-252
  - claim 9: role condition, serves 1, fate stays
  - claim 10: role requirement, serves 1, fate stays
  - claim 11: role evidence, serves 1, 6, fate stays
  - claim 12: role evidence, serves 1, 7, fate stays, copies F-252
- Its claims, from evidence/claims-arrays.md, word for word:

~~~
## F-379, "The one library and walk declare `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` each as one ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-arrays.md): F-379 · split: keeps "the library: the number types as value objects" (owner) · parts: "walk: the load check of a generic beside a plain declaration" (6-8) to F-252 · out: detail 3 · defects: R-697, R-1044 (8).
- Now: F-379 · split: keeps "the library: the number types as value objects" (owner) · parts: "walk: the load check of a generic beside a plain declaration" (7 with 8) to F-252, copying 12 · defects: R-959 (4); R-550 (7); R-697, R-1044 (8) · refreshed.
- Claims:
  - c1 · property · claim · the library: the number types as value objects · The one library declares `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` each as one value object. → stays
  - c2 · property · mechanism of c1 · the library: the number types as value objects · Walk builds their native values from the glue classes of the same names, found by a table. → stays
  - c3 · detail · mechanism of c2 · the library: the number types as value objects · `FortressLibrary.fss:384`, `:846`, `:951`, `:1063`, `:1170`; `BuildEnvironments.java:459-470`. → stays
  - c4 · property · condition of c1 · the library: the number types as value objects · No `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong` is declared or used, and a `typecase` arm at one is refused on both paths (R-959, F-382). → stays; description to R-959
  - c5 · property · requirement of c1 · the library: the number types as value objects · So `asif` at one of the five is the identity. → stays
  - c6 · property · claim · the library: the number types as value objects · `object Mine extends ZZ32` is refused at load, 'Attempt to extend object type ZZ32'. → stays
  - c7 · property · claim · walk: the load check of a generic beside a plain declaration · Walk's load check reads pairs over the five as over objects, so a valid generic-beside-plain pair at `ZZ64` loads (R-550). → moves to F-252; description to R-550
  - c8 · defect · condition of c7 · walk: the load check of a generic beside a plain declaration · Two kinds of invalid pair load too: a plain declaration with no written return type beside a generic one (R-1044), and two plain lists against the Subtype Rule (R-697). → moves to F-252; description to R-1044, R-697
  - c9 · property · condition of c1 · the library: the number types as value objects · With `NN32` and `RR32`, seven of the eight number types are objects, `QQ` the trait; the prelude declares the same seven (F-388). → stays
  - c10 · pointer · requirement of c1 · the library: the number types as value objects · It builds P-178's one-library half. → stays
  - c11 · tests · evidence of c1, c6 · the library: the number types as value objects · `NumberTypesAreObjectsWalk`, `NumberTypeExtendRefusedWalk`. → stays
  - c12 · pointer · evidence of c1, c7 · the library: the number types as value objects · Detail in `rung-number-objects/REPORT.md`. → stays; copied to F-252
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-arrays.md`, F-379; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the one library and walk declare five number types as value objects, and a program's object below one is refused at load (c1, c6); walk's load check of pairs over them (c7, c8) is F-252's.
- Note: c6 is the opening's second claim (a program's object below a number type is refused at load); on 2026-11-24 it went to F-252 with c7 and c8, which left the opening without its evidence. c3's route (the table in `BuildEnvironments`) stays; its line numbers are the writer's to drop.
~~~

### F-168
- The map's line: F-168 · stays as it is: "the specification: the number chapters and integer rules" (owner) · refreshed.
- Shape: one subject. Disposition: stays.
- Subjects of its claims: S-numbers "the specification: the number chapters and integer rules", owner F-168 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Group of overlap O13, "Refused examples and the alternatives to the rule": the specification's examples that the rule refuses, the forest rule and route C; with F-45 (not in this chunk, chunk comprises), F-46 (not in this chunk, chunk comprises), F-47 (not in this chunk, chunk comprises), F-52 (not in this chunk, chunk comprises), F-136 (not in this chunk, chunk sizes), F-167 (not in this chunk, chunk comprises).
- Group of overlap O74, "The flat tower and Number": RR32 a sibling, Number declares nothing (R-528); with F-79 (not in this chunk, chunk numerals), F-131 (in this chunk), F-139 (in this chunk), F-151 (not in this chunk, chunk arrays), F-227 (not in this chunk, chunk comprises), F-323 (not in this chunk, chunk natives), F-324 (in this chunk), F-366 (not in this chunk, chunk numerals).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role condition, serves 1, fate stays
  - claim 7: role condition, serves 1, fate stays
  - claim 8: role condition, serves 1, fate stays
  - claim 9: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-spec.md, word for word:

~~~
## F-168, "The specification's number chapters describe the flat library, and its advanced chapter ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-spec.md): F-168 · stays as it is: "the specification: the number chapters and integer rules" (owner).
- Now: F-168 · stays as it is: "the specification: the number chapters and integer rules" (owner) · refreshed.
- Claims:
  - c1 · property · claim · the specification: the number chapters and integer rules · The specification's number chapters describe the flat library → stays
  - c2 · property · claim · the specification: the number chapters and integer rules · Its advanced chapter on rational quantities stays word for word under a callout that marks it superseded → stays
  - c3 · pointer · condition of c1 · the specification: the number chapters and integer rules · The eight number types are siblings under `Number` (F-131) → stays
  - c4 · property · condition of c1 · the specification: the number chapters and integer rules · They convert by the library's coercions (P-74), and every other conversion is explicit, such as `x.asRR64`. → stays
  - c5 · property · condition of c1 · the specification: the number chapters and integer rules · The sign-refined types are gone; a program tests a value's sign at run time (P-80) → stays
  - c6 · property · condition of c1 · the specification: the number chapters and integer rules · ℚ holds +∞, −∞ and 0/0, and claims neither a field nor a total order → stays
  - c7 · property · condition of c1 · the specification: the number chapters and integer rules · `QQ` extends four algebraic traits, and their laws hold for the finite rationals → stays
  - c8 · pointer · condition of c1 · the specification: the number chapters and integer rules · F-172 gives the integer chapter's rules → stays
  - c9 · pointer · evidence of c1 · the specification: the number chapters and integer rules · Detail in `rung-spec-numbers/decision-record.md` section 3, with lines of two chapters → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-spec.md`, F-168; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the number chapters describe the flat library, and the advanced chapter stays under a callout (c1, c2); the body serves it.
~~~

### F-172
- The map's line: F-172 · stays as it is: "the specification: the number chapters and integer rules" (owner F-168).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: S-numbers "the specification: the number chapters and integer rules", owner F-168 (claims 1, 2, 3, 4, 5, 6, 7, 9); L-power "the library: integer powers", owner F-263 (claims 8).
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-125 (in this chunk), F-126 (in this chunk), F-132 (in this chunk), F-261 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-313 (in this chunk), F-314 (not in this chunk, chunk natives), F-316 (in this chunk), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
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
- Its claims, from claims-spec.md, word for word:

~~~
## F-172 "The specification's integer chapter states the library's integer rules"

Claims:
1. The specification's integer chapter states the library's integer rules — the specification: integer rules — property
2. The getters `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ` keep the value or throw `IntegerOverflow` — the specification: integer rules — property
3. `narrow`, `widen`, `signed`, `unsigned` and `big` keep the bits and throw nothing; `narrow` keeps the low 32 bits, so a value that does not fit wraps — the specification: integer rules — property
4. `ZZ` has neither `narrow` nor `widen` — the specification: integer rules — property
5. `LSHIFT` and `RSHIFT` work on the five integer types; on `ZZ` they are `shift`, exact at any count; on a fixed-size type `LSHIFT` loses the bits shifted out and throws nothing — the specification: integer rules — property
6. `GCD` and `LCM` are nonnegative, and one that a fixed-size type cannot hold throws `IntegerOverflow` — the specification: integer rules — property
7. At a negative power, the bases 1 and -1 give their exact power, 0 throws `DivisionByZero`, and any other base throws `IntegerOverflow` — the specification: integer rules — property
8. The library follows the same power rule under walk; the compiled path's own library does not (F-263) — the library: integer powers — pointer
9. Detail in `rung-spec-integer-rules/decision-record.md` section 2, and lines of two chapters — the specification: integer rules — pointer

Overlap:
- 2: F-331 ("the getters `asZZ32`, … keep the value or raise"), F-124. Searched [asZZ32]. Skill: `revival-changes.md:110`.
- 3, 4: F-132 ("the low-bits conversions `narrow`, `widen`, `signed`, `unsigned` and `big`, which keep the bits"); F-124 ("`narrow` keeps the low 32 bits"); F-303 (`narrow` on `RR64`, unrelated). Searched [narrow].
- 5: F-124 (compiled shifts), F-125 (walk's shifts), F-132, F-327 (`ZZ`'s `shift`). Searched [LSHIFT].
- 6: F-314, F-316 ("Under walk, `GCD` and `LCM` are nonnegative"), F-339 (folding of `GCD`). Searched [GCD].
- 7: F-263 (the integer powers' types and rule). Searched [negative power], [F-263].

Checks: sound as checked; F-263 not checked by the scout.

Shape: one subject (the specification: integer rules), each rule also held by an entry of the library's behaviour.
Title: the integer chapter states the library's rules; the body serves it.
~~~

### F-359
- The map's line: F-359 · merged into F-388: the history of the prelude's number types that F-388 states now · refreshed.
- Shape: mostly history or plan. Disposition: merged. Merged into F-388 (in this chunk): the history of the prelude's number types that F-388 states now.
- Subjects of its claims: L-valobj "the library: the number types as value objects", owner F-379 (claims 1, 2, 6, 7, 8); L-flat "the library: the flat number types", owner F-131 (claims 3); P-papers "the repository: the type group's papers", owner F-271 (claims 4); R-box "the compiled runtime: boxing and the cost of loops", owner F-11 (claims 5).
- Group of overlap O85, "The number types as value objects": the payload classes, the merger of the five types; with F-75 (not in this chunk, chunk overloading), F-131 (in this chunk), F-136 (not in this chunk, chunk sizes), F-301 (not in this chunk, chunk natives), F-302 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-361 (in this chunk), F-375 (not in this chunk, chunk overloading), F-379 (in this chunk), F-382 (not in this chunk, chunk sizes), F-388 (in this chunk), F-395 (not in this chunk, chunk natives), F-396 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate move F-388
  - claim 2: role claim, fate move F-388
  - claim 3: role evidence, fate move F-388
  - claim 4: role evidence, fate move F-388
  - claim 5: role evidence, fate move F-388
  - claim 6: fate move F-388
  - claim 7: role evidence, fate move F-388
  - claim 8: fate move F-388
- Its claims, from claims-spec.md, word for word:

~~~
## F-359 "The prelude's built-in number types were objects when first written, and became traits to nest them and to hold the literal objects"

Claims:
1. The prelude's built-in number types were objects when first written: `object ZZ32 extends Number`, with `ZZ64`, `RR32` and `RR64`, of 2009-03-03, the shape of the interpreter's library — the repository: history of the number types — history
2. They became traits on 2009-03-30, to nest them and to hold the literal objects, and stayed traits when the tower was flattened on 2009-08-31; later built-in types followed the pattern — the repository: history of the number types — history
3. Both reasons are gone from both libraries — the library: the flat number types — property
4. A paper on the mapping calls the hand-written classes that carry these traits at run time special cases "for the time being" (`TypeMapping.tex:91-92`), and gives as the rule that a trait is an interface and an object a final class — the repository: the type group's papers — property
5. The plan for unboxing (`Unbox.java`) is written over objects and `comprises` clauses and has no case for an open trait — the code generator: the unboxing plan — property
6. So the trait form of a type that a hand-written class carries is later in date for every type, and the sources do not settle whether it is a decision of the team's in the sense of P-26 — the repository: history of the number types — property
7. Read in the history and the texts, with a `git log -S` command — the repository: history of the number types — detail
8. Detail in `reviews/carriers-ways-2026-11-13.md` — the repository: history of the number types — pointer

Overlap:
- 1, 2, 6: F-388 (the prelude's seven number types are value objects now: the state that this history ends in); F-379 (walk and the one library declare them as objects). Searched [became traits], [object ZZ32], [CompilerBuiltin].
- 3: F-131 (the flat tower). Searched [nest], [literal objects].
- 4: F-44 (`TypeMapping.tex:125`, trait relations as Java ones). Searched [TypeMapping], [special cases].
- 5: F-18 ("The plan in `compiler/optimization/Unbox.java` lists what to unbox"). Searched [Unbox].

Checks: sound as checked for the commits and files; the scout did not re-run the dated claims or the `git log -S` command.

Shape: mostly history or plan: one subject (the repository: history of the number types).
Title: the number types were objects, became traits for two reasons, and both reasons are gone; the body serves it.
~~~

