<!-- The plan of the re-sort's round-2 chunk "r2-inference" (11 entries of FACTS, from the map's chunk "inference", the pilot's): the entries that the pilot's second run held, and F-228 for the three rows that name it and were held, their parts that cross chunks as they stand after the night's landings, by hand, then the sorting map's lines by map-lines.py; the clarity workflow's re-sort mode reads it, with findings.md beside it. -->

# The plan of the chunk "r2-inference"

Round 2 of the re-sort of FACTS. Every entry here comes from the sorting map's chunk "inference" (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), whose pilot's second run is `explorations/coordinator/overnight-2026-12-04/runs/pilot-2/inference/`, landed at `efa97ac60` with holds (`overnight-2026-12-04/tests/pilot-2/gate.md`, "The holds"; `overnight-2026-12-04/judge/R07-pilot-2.md`, section 4). `findings.md` beside this file gives, for each entry, the fault that held it, the right reading and its ground.

## The entries

- **Held at round 1; each keeps its line as on `main`:** F-51, F-55, F-73, F-78 and F-137, with the row R-510 (the judge's group G1, which lands as one: F-55 into F-73; F-51's claim 1 to F-73 for the checker and to F-137 for walk; F-55's claim 5 to F-78; R-510 rewritten without its entry and decision numbers; `.claude/skills/fortress-repo/references/sources.md:795` repointed); F-85 and F-285 (the group G4: F-285's claims 2 and 6 to F-85); F-60; F-141; F-271. Round 1's text of each is in `runs/pilot-2/inference/proposals.apply`, its placement of each claim in `proposals.md`, and its checks in `check.md` and `judgement.md` there.
- **Landed at round 1, for its rows:** F-228. Its line on `main` is round 1's text and stays. The rows R-717, R-1008 and R-510 name it ("(F-228)"), and the pilot's judge held their rewrites (`runs/pilot-2/inference/judgement.md`, "Rows"): each lands rewritten here, without the entry's number, with its fault repaired (`findings.md`).

## Changed since the map's base, `274357bd3`, by more than row citations

- F-73: step 7 of the chunks export (`ca0d11e17`) and numerals (`148713438`) cut its claims 3 and 5 from the held line: claim 3 ("A coerced declaration ranks below one that needs no coercion. A tie among coerced declarations is refused ...", with `XXXInferAmbiguousCoercion`) stands in F-408, and claim 5 (the tied numeral read as `ZZ32`, `ZZ64` or `ZZ`) in F-366. F-73 does not take them back.
- F-85: its pointer for R-628's fix names F-422, the pilot's split of F-144 (`efa97ac60`).
- F-137: "(R-511, R-1211)" where the base has R-511 (the ledger split R-511).
- F-228: rewritten by round 1 (`efa97ac60`); F-141's claims 6 and 7 stand in it.
- F-51, F-55, F-60, F-78, F-141, F-271 and F-285: row citations only.

## Receivers: entries outside the chunk that take a claim from it

- F-119 and F-151 (chunk arrays, landed at `63c3f1451`) are the homes of F-51's claim 2 (the array-scalar and matrix-scalar operators under walk), by the pilot's judge ("whoever lands G1 later keeps it in F-51 until a pass on F-119 and F-151 takes it"). Arrays' plan did not name it, and neither entry states it. F-51 keeps it, as its own sentence that a later applier can cut by its words.
- F-408 (chunk export) and F-366 (chunk numerals) already hold F-73's claims 3 and 5 (above): nothing more crosses.
- F-228 (in this chunk) already holds F-141's claims 6 and 7 (the clause-form rule and the coordinator's choice), and R-589's notes hold F-141's claim 14 in words: F-141's new line does not hold them again.

## Givers: entries outside the chunk that send a claim to it

- None. F-131's `SUM` sentence (chunk integers) was cut by the pilot's step 7, F-59 holding it; F-243 is retired; F-365's memo sentence goes to F-235 (chunk "r2-tree" of this round), not here.

## The judges' lines for these entries

- `runs/pilot-2/inference/judgement.md`, "For the chunks that follow": "Homes that depart from the map, held with G1 and G4, for the pass that re-rules them: F-51's claim 2 to F-119 and F-151 (chunk arrays), not F-73 ... F-55's claim 5 to F-78. F-285's claims 2 and 6 to F-85." "FACTS and POSITIONS, for the applier: F-250 (chunk comprises) cites F-85 for the casts at the identities' fallbacks, which F-59 now states" (done by the pilot's step 7: F-250 cites F-59 for the casts and F-85 for `embiggen`). "For the ledger pass, or the next rewrite of these rows: R-717's and R-1008's notes; R-510's `(F-55)`, `(F-228)` and `(P-12)`, held with G1."
- `judge/R07-pilot-2.md`, section 1, gate 1: F-141's release is one phrase, R-589's pointer taking back "the curator's to decide" or "its repair the curator's".
- `tests/pilot-2/gate.md`, "The holds": F-60's release is one phrase; F-285 keeps "twelve components" in its held line, where round 1's text has the fourteen.
- `.claude/skills/fortress-repo/references/sources.md:795` lists, after the numerals chunk's step 7, "F-55, F-73, F-366, F-128, ..." in the sources of "Numbers": G1's repoint cites F-73 once and cuts F-55.

## The map's points for these entries (section 8, and the checks of 2026-11-24)

- F-78: `Functionals.scala:962-966` (stale-claims); F-285: "twelve components" (stale-claims); F-137: claim 7 (`remains.md`). Round 1's texts settled each; they stand in the held old lines.

## The sorting map's lines for these entries

Data from the sorting map, ../../sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-51
- The map's line: F-51 · merged into F-73: one case of F-73's inference with coercion · refreshed.
- Shape: one subject. Disposition: merged. Merged into F-73 (in this chunk): one case of F-73's inference with coercion.
- Subjects of its claims: C-infer "the checker: static-argument inference", owner F-73 (claims 1, 3, 4); L-bound "the library: the array element bound and algebra", owner F-151 (claims 2).
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-55 (in this chunk), F-73 (in this chunk), F-76 (not in this chunk, chunk overloading), F-78 (in this chunk), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (in this chunk), F-138 (not in this chunk, chunk integers), F-141 (in this chunk), F-143 (not in this chunk, chunk inference), F-173 (not in this chunk, chunk inference), F-271 (in this chunk), F-273 (not in this chunk, chunk inference).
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
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (in this chunk), F-73 (in this chunk), F-76 (not in this chunk, chunk overloading), F-78 (in this chunk), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (in this chunk), F-138 (not in this chunk, chunk integers), F-141 (in this chunk), F-143 (not in this chunk, chunk inference), F-173 (not in this chunk, chunk inference), F-271 (in this chunk), F-273 (not in this chunk, chunk inference).
- Group of overlap O37, "Reduction instantiation under walk": the declared type, the join, the bound and the open F-bound (R-510, R-705, R-716, R-717); with F-114 (not in this chunk, chunk inference), F-131 (not in this chunk, chunk integers), F-137 (in this chunk), F-141 (in this chunk), F-143 (not in this chunk, chunk inference), F-144 (not in this chunk, chunk inference), F-170 (not in this chunk, chunk arrays), F-221 (not in this chunk, chunk inference), F-228 (in this chunk), F-344 (not in this chunk, chunk inference).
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

### F-60
- The map's line: F-60 · stays as it is: "the library: reductions, their identities and static arguments" (owner F-59).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-reduce "the library: reductions, their identities and static arguments", owner F-59 (claims 1, 2, 3, 4, 5).
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (not in this chunk, chunk inference), F-81 (not in this chunk, chunk arrays), F-85 (in this chunk), F-144 (not in this chunk, chunk inference), F-159 (not in this chunk, chunk arrays), F-220 (not in this chunk, chunk inference), F-221 (not in this chunk, chunk inference), F-228 (in this chunk), F-229 (not in this chunk, chunk arrays), F-264 (not in this chunk, chunk arrays), F-285 (in this chunk), F-364 (not in this chunk, chunk inference).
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
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (in this chunk), F-55 (in this chunk), F-76 (not in this chunk, chunk overloading), F-78 (in this chunk), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (in this chunk), F-138 (not in this chunk, chunk integers), F-141 (in this chunk), F-143 (not in this chunk, chunk inference), F-173 (not in this chunk, chunk inference), F-271 (in this chunk), F-273 (not in this chunk, chunk inference).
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
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (in this chunk), F-55 (in this chunk), F-73 (in this chunk), F-76 (not in this chunk, chunk overloading), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (in this chunk), F-138 (not in this chunk, chunk integers), F-141 (in this chunk), F-143 (not in this chunk, chunk inference), F-173 (not in this chunk, chunk inference), F-271 (in this chunk), F-273 (not in this chunk, chunk inference).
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
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (not in this chunk, chunk inference), F-60 (in this chunk), F-81 (not in this chunk, chunk arrays), F-144 (not in this chunk, chunk inference), F-159 (not in this chunk, chunk arrays), F-220 (not in this chunk, chunk inference), F-221 (not in this chunk, chunk inference), F-228 (in this chunk), F-229 (not in this chunk, chunk arrays), F-264 (not in this chunk, chunk arrays), F-285 (in this chunk), F-364 (not in this chunk, chunk inference).
- Group of overlap O45, "Repairs in forms the library uses": one rung's repairs; with F-83 (not in this chunk, chunk arrays), F-84 (not in this chunk, chunk arrays).
- Group of overlap O49, "Fusion and the generic distribute": the fusion pairs, the method condition, the casts at the fallbacks; with F-242 (not in this chunk, chunk inference), F-243 (not in this chunk, chunk inference), F-248 (not in this chunk, chunk inference), F-250 (not in this chunk, chunk comprises), F-253 (not in this chunk, chunk overloading).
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

### F-285
- The map's line: F-285 · rewritten in place: "the library: reductions, their identities and static arguments" (owner F-59) · cut: detail 4 · defects: R-1159 (10) · check: false today · check: see its claims file · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-reduce "the library: reductions, their identities and static arguments", owner F-59 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12).
- Claims to move out of the entry, by kind: detail 4.
- Defect: claim 10, ledger row 1159.
- Today's checks: false today; settled at the base: "the twelve components ... beside `List`'s two imports" are the fourteen..
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (not in this chunk, chunk export), F-43 (not in this chunk, chunk export), F-53 (not in this chunk, chunk export), F-54 (not in this chunk, chunk export), F-61 (not in this chunk, chunk runtime), F-66 (not in this chunk, chunk export), F-111 (not in this chunk, chunk export), F-245 (not in this chunk, chunk overloading), F-281 (not in this chunk, chunk overloading), F-287 (not in this chunk, chunk export), F-288 (not in this chunk, chunk export), F-289 (not in this chunk, chunk export), F-290 (not in this chunk, chunk export), F-295 (not in this chunk, chunk export), F-296 (not in this chunk, chunk overloading).
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (not in this chunk, chunk inference), F-60 (in this chunk), F-81 (not in this chunk, chunk arrays), F-85 (in this chunk), F-144 (not in this chunk, chunk inference), F-159 (not in this chunk, chunk arrays), F-220 (not in this chunk, chunk inference), F-221 (not in this chunk, chunk inference), F-228 (in this chunk), F-229 (not in this chunk, chunk arrays), F-264 (not in this chunk, chunk arrays), F-364 (not in this chunk, chunk inference).
- Sent here by the map: the whole of F-220 (not in this chunk, chunk inference), merged into it.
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

### F-137
- The map's line: F-137 · rewritten in place: "walk: static-argument inference" (owner F-141) · defects: R-509 (5); R-510, R-511 (6); no row named (7) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: W-infer "walk: static-argument inference", owner F-141 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 5, ledger row 509.
- Defect: claim 6, ledger rows 510, 511.
- Defect: claim 7, ledger row .
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (in this chunk), F-55 (in this chunk), F-73 (in this chunk), F-76 (not in this chunk, chunk overloading), F-78 (in this chunk), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-138 (not in this chunk, chunk integers), F-141 (in this chunk), F-143 (not in this chunk, chunk inference), F-173 (not in this chunk, chunk inference), F-271 (in this chunk), F-273 (not in this chunk, chunk inference).
- Group of overlap O37, "Reduction instantiation under walk": the declared type, the join, the bound and the open F-bound (R-510, R-705, R-716, R-717); with F-55 (in this chunk), F-114 (not in this chunk, chunk inference), F-131 (not in this chunk, chunk integers), F-141 (in this chunk), F-143 (not in this chunk, chunk inference), F-144 (not in this chunk, chunk inference), F-170 (not in this chunk, chunk arrays), F-221 (not in this chunk, chunk inference), F-228 (in this chunk), F-344 (not in this chunk, chunk inference).
- Group of overlap O78, "Walk's dispatch and inference for generic methods": R-1134, R-21, R-744; with F-26 (not in this chunk, chunk overloading), F-141 (in this chunk), F-248 (not in this chunk, chunk inference), F-253 (not in this chunk, chunk overloading), F-405 (not in this chunk, chunk overloading).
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
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (in this chunk), F-55 (in this chunk), F-73 (in this chunk), F-76 (not in this chunk, chunk overloading), F-78 (in this chunk), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (in this chunk), F-138 (not in this chunk, chunk integers), F-143 (not in this chunk, chunk inference), F-173 (not in this chunk, chunk inference), F-271 (in this chunk), F-273 (not in this chunk, chunk inference).
- Group of overlap O37, "Reduction instantiation under walk": the declared type, the join, the bound and the open F-bound (R-510, R-705, R-716, R-717); with F-55 (in this chunk), F-114 (not in this chunk, chunk inference), F-131 (not in this chunk, chunk integers), F-137 (in this chunk), F-143 (not in this chunk, chunk inference), F-144 (not in this chunk, chunk inference), F-170 (not in this chunk, chunk arrays), F-221 (not in this chunk, chunk inference), F-228 (in this chunk), F-344 (not in this chunk, chunk inference).
- Group of overlap O78, "Walk's dispatch and inference for generic methods": R-1134, R-21, R-744; with F-26 (not in this chunk, chunk overloading), F-137 (in this chunk), F-248 (not in this chunk, chunk inference), F-253 (not in this chunk, chunk overloading), F-405 (not in this chunk, chunk overloading).
- Sent here by the map: the whole of F-143 (not in this chunk, chunk inference), merged into it.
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

### F-228
- The map's line: F-228 · rewritten in place: "walk: reduction instantiation" (owner) · defects: R-716 (8); R-717 (9); R-510, R-705 (10) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: W-reduce "walk: reduction instantiation", owner F-228 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12).
- Defect: claim 8, ledger row 716.
- Defect: claim 9, ledger row 717.
- Defect: claim 10, ledger rows 510, 705.
- Group of overlap O36, "Reductions' static arguments and identities": SUM's identity from its static argument, the written arguments, the casts at the fallbacks; with F-57 (not in this chunk, chunk numerals), F-58 (not in this chunk, chunk runtime), F-59 (not in this chunk, chunk inference), F-60 (in this chunk), F-81 (not in this chunk, chunk arrays), F-85 (in this chunk), F-144 (not in this chunk, chunk inference), F-159 (not in this chunk, chunk arrays), F-220 (not in this chunk, chunk inference), F-221 (not in this chunk, chunk inference), F-229 (not in this chunk, chunk arrays), F-264 (not in this chunk, chunk arrays), F-285 (in this chunk), F-364 (not in this chunk, chunk inference).
- Group of overlap O37, "Reduction instantiation under walk": the declared type, the join, the bound and the open F-bound (R-510, R-705, R-716, R-717); with F-55 (in this chunk), F-114 (not in this chunk, chunk inference), F-131 (not in this chunk, chunk integers), F-137 (in this chunk), F-141 (in this chunk), F-143 (not in this chunk, chunk inference), F-144 (not in this chunk, chunk inference), F-170 (not in this chunk, chunk arrays), F-221 (not in this chunk, chunk inference), F-344 (not in this chunk, chunk inference).
- Sent here by the map: claims 9, 10 of F-131 (not in this chunk, chunk integers), subject "walk: reduction instantiation", owner F-228.
- Sent here by the map: claims 2, 3 of F-143 (not in this chunk, chunk inference), subject "walk: reduction instantiation", owner F-228.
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

### F-271
- The map's line: F-271 · stays as it is: "the repository: the type group's papers" (owner).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: P-papers "the repository: the type group's papers", owner F-271 (claims 1, 2, 3, 4, 5, 6).
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (in this chunk), F-55 (in this chunk), F-73 (in this chunk), F-76 (not in this chunk, chunk overloading), F-78 (in this chunk), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (in this chunk), F-138 (not in this chunk, chunk integers), F-141 (in this chunk), F-143 (not in this chunk, chunk inference), F-173 (not in this chunk, chunk inference), F-273 (not in this chunk, chunk inference).
- Group of overlap O92, "The POPL 2019 paper": P-48's instance rule; with F-166 (not in this chunk, chunk harness), F-273 (not in this chunk, chunk inference), F-300 (not in this chunk, chunk inference).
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

