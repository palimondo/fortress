<!-- The plan of the re-sort's round-2 chunk "r2-integers" (11 entries of FACTS, from the map's chunk "integers"): the entries that round 1 held or that lost the few words of whose a decision is, their parts that cross chunks as they stand after the night's landings, by hand, then the sorting map's lines by map-lines.py; the clarity workflow's re-sort mode reads it, with findings.md beside it. -->

# The plan of the chunk "r2-integers"

Round 2 of the re-sort of FACTS. Every entry here comes from the sorting map's chunk "integers" (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), whose round 1 ran in `explorations/coordinator/overnight-2026-12-04/runs/chunks/integers/` and landed at `218489d2a`, with holds (`overnight-2026-12-04/tests/integers/gate.md`, "The holds"; `overnight-2026-12-04/judge/FJ-integers.md`). `findings.md` beside this file gives, for each entry, the fault that held it or that its landed text carries, the right reading and its ground.

## The entries

- **Held at round 1; each keeps its line as at the map's base:** F-124, F-125, F-132, F-261, F-263, F-331 and F-172 (the judge's group G1, which lands as one: F-125 into F-124, F-261 into F-263, F-124's compiled overflow to F-132 and its compiled `narrow` and `asZZ32` to F-331, F-132's power rows to F-263, F-172's pointer to F-124); F-305; F-403 and F-411, with F-411's new row for `NOR`. Round 1's text of each is in `runs/chunks/integers/proposals.apply`, its placement of each claim in `proposals.md`, and its checks in `check.md` and `judgement.md` there.
- **Landed at round 1:** F-326. Its line on `main` is round 1's text; its claims stand as `runs/chunks/integers/proposals.md` places them. Only the sentence that `findings.md` names is at issue.

## Changed since the map's base, `274357bd3`, by more than row citations

- F-132: "(R-453, R-1208)" where the base has R-453 (the ledger split R-453, `c9b80ca6a`).
- F-263: its "(F-74)" is "(F-341)", since the chunk numerals merged F-74 into F-341 (`148713438`).
- F-403: overloading's step 7 (`9d1a7992c`) cut its three `AplCore` sentences from the held line, overloading's new entry for imports holding them, and made its "(F-416)" for the undeclared `APPROX` "(F-430)", overloading's new entry for the chain operator (`overnight-2026-12-04/tests/overloading/apply.sh`, step 7).
- F-331: natives' applier (`824d9a791`) made its "F-299 counts the bindings" "F-32 counts the bindings" (natives' `final-repoint.md`, its part for the applier).
- F-326: rewritten by round 1 (`218489d2a`).
- F-124, F-125, F-261, F-305, F-411 and F-172: row citations only.

## Receivers: entries outside the chunk that take a claim from it

- F-429, the chunk overloading's new entry for imports (split off F-281, landed at `9d1a7992c`), holds F-403's claims 7 to 9, the `AplCore` sentences, already cut from F-403: F-403 does not take them back. F-430, overloading's new entry for the chain operator, holds the refusal of an undeclared `APPROX` that F-403 points to.
- F-342 (chunk numerals, held there, in the chunk "r2-numbers" of this round) and F-341 (numerals, landed): F-263 and F-132 point to them for the numeral's type; nothing moves.

## Givers: entries outside the chunk that send a claim to it

- F-313 (chunk integers, landed) gave up `NN32`'s `CHOOSE` binding to F-305 (the judge's group G4): F-313's line names no `NN32` `CHOOSE` binding, so F-305's line is the claim's one home ("`NN32`'s binding in the one library names `simpleUnsignedIntArith.unsignedIntOverflowingChoose` through the `NN32` argument transfer"). F-305 keeps it.
- No other giver: the integers judge's lines for F-90 (arrays) and F-366 (numerals) are done (both landed; F-90's claim 8 removed, F-366's claim 7 cut by step 7).

## The judges' lines for these entries

- `runs/chunks/integers/judgement.md`, "For the chunks that follow": "Held G1: F-124, F-125, F-132, F-261, F-263, F-331 and F-172 keep their base text. No other chunk's plan names them as giver or receiver; the pointers that chunk natives writes to F-132 (overflow under walk) and F-331 (a low-bits name wraps) hold with either text." G1's departures from the map, held with it: F-261 into F-263, not F-331; `Integer3.fss` with F-124's claim 5 to F-132.
- `judge/FJ-integers.md`, section 4: "The next run of F-403 and F-411: keep the new texts and put back 'which the curator has not decided' beside the rung's default (fork E1; fork B1); add the `NOR` row with E.skeptic.3 in its notes. The next run of F-305: the fold in the overflow sentence. The next run of G1: F-263's few words for R-524 (saturates at values that fit) and R-525 (adds)."
- `tests/integers/gate.md`, "For the applier and the coordinator": F-126's pointer to the `fortress-repo` skill and F-326's missing limit for a compiled value object with a `var` field (R-112) are notes for a later pass, not this chunk's findings.

## The map's points for these entries (section 8)

- F-263, claim 6: known by reading or the distance stage only.
- F-261, claim 3: no row named; the map sends it to a new row.
- F-411, claim 5: the specification's `NOR` sentence describes `OR`; no row (round 1's new row, held with F-411).

## The sorting map's lines for these entries

Data from the sorting map, ../../sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-124
- The map's line: F-124 · split: keeps "the library: integer shifts" (owner) · parts: "the library: integer conversions" (2) to F-331; "the library: fixed-width overflow" (4, 5 with 6) to F-132 · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: L-shifts "the library: integer shifts", owner F-124 (claims 1, 3, 7, 9); L-conv "the library: integer conversions", owner F-331 (claims 2); L-overflow "the library: fixed-width overflow", owner F-132 (claims 4, 5, 6, 8).
- A part goes to another entry: claim 2, subject "the library: integer conversions", owner F-331, to F-331 (in this chunk).
- A part goes to another entry: claims 4, 5, subject "the library: fixed-width overflow", owner F-132, to F-132 (in this chunk).
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-125 (in this chunk), F-126 (not in this chunk, chunk integers), F-132 (in this chunk), F-172 (in this chunk), F-261 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (not in this chunk, chunk natives), F-316 (not in this chunk, chunk integers), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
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
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-126 (not in this chunk, chunk integers), F-132 (in this chunk), F-172 (in this chunk), F-261 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (not in this chunk, chunk natives), F-316 (not in this chunk, chunk integers), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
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

### F-132
- The map's line: F-132 · rewritten in place: "the library: fixed-width overflow" (owner) · defects: R-453 (5); R-523, R-524, R-525 (6) · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: L-overflow "the library: fixed-width overflow", owner F-132 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 5, ledger row 453.
- Defect: claim 6, ledger rows 523, 524, 525.
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-125 (in this chunk), F-126 (not in this chunk, chunk integers), F-172 (in this chunk), F-261 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (not in this chunk, chunk natives), F-316 (not in this chunk, chunk integers), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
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

### F-261
- The map's line: F-261 · merged into F-331: a consequence of F-331 and F-263 · parts: "the library: integer powers" (2 with 3) to F-263 · defects: no row named (3) · refreshed.
- Shape: one subject. Disposition: merged. Merged into F-331 (in this chunk): a consequence of F-331 and F-263.
- Subjects of its claims: L-conv "the library: integer conversions", owner F-331 (claims 1, 4); L-power "the library: integer powers", owner F-263 (claims 2, 3).
- A part goes to another entry: claim 2, subject "the library: integer powers", owner F-263, to F-263 (in this chunk).
- Defect: claim 3, ledger row .
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-125 (in this chunk), F-126 (not in this chunk, chunk integers), F-132 (in this chunk), F-172 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (not in this chunk, chunk natives), F-316 (not in this chunk, chunk integers), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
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
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (not in this chunk, chunk numerals), F-73 (not in this chunk, chunk inference), F-74 (not in this chunk, chunk numerals), F-79 (not in this chunk, chunk numerals), F-118 (not in this chunk, chunk numerals), F-123 (not in this chunk, chunk numerals), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (not in this chunk, chunk numerals), F-304 (not in this chunk, chunk numerals), F-326 (in this chunk), F-339 (not in this chunk, chunk numerals), F-340 (not in this chunk, chunk numerals), F-341 (not in this chunk, chunk numerals), F-342 (not in this chunk, chunk numerals), F-345 (not in this chunk, chunk numerals), F-347 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-402 (not in this chunk, chunk numerals), F-407 (not in this chunk, chunk numerals).
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-125 (in this chunk), F-126 (not in this chunk, chunk integers), F-132 (in this chunk), F-172 (in this chunk), F-261 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (not in this chunk, chunk natives), F-316 (not in this chunk, chunk integers), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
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

### F-305
- The map's line: F-305 · stays as it is: "the library: GCD, LCM and CHOOSE" (owner F-316) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: L-gcd "the library: GCD, LCM and CHOOSE", owner F-316 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Group of overlap O59, "CHOOSE and divisors": R-887; with F-314 (not in this chunk, chunk natives), F-316 (not in this chunk, chunk integers).
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-125 (in this chunk), F-126 (not in this chunk, chunk integers), F-132 (in this chunk), F-172 (in this chunk), F-261 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-313 (not in this chunk, chunk integers), F-314 (not in this chunk, chunk natives), F-316 (not in this chunk, chunk integers), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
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

### F-326
- The map's line: F-326 · rewritten in place: "the library: equality and equivalence" (owner F-280) · defects: R-908 (4); R-923 (7) · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: L-equal "the library: equality and equivalence", owner F-280 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 4, ledger row 908.
- Defect: claim 7, ledger row 923.
- Group of overlap O32, "A numeral's default": the default where nothing fixes a type, by value under walk, through its coercion compiled; with F-57 (not in this chunk, chunk numerals), F-73 (not in this chunk, chunk inference), F-74 (not in this chunk, chunk numerals), F-79 (not in this chunk, chunk numerals), F-118 (not in this chunk, chunk numerals), F-123 (not in this chunk, chunk numerals), F-131 (not in this chunk, chunk integers), F-140 (not in this chunk, chunk sizes), F-262 (not in this chunk, chunk numerals), F-263 (in this chunk), F-304 (not in this chunk, chunk numerals), F-339 (not in this chunk, chunk numerals), F-340 (not in this chunk, chunk numerals), F-341 (not in this chunk, chunk numerals), F-342 (not in this chunk, chunk numerals), F-345 (not in this chunk, chunk numerals), F-347 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-402 (not in this chunk, chunk numerals), F-407 (not in this chunk, chunk numerals).
- Group of overlap O79, "Equality": =/=, SEQV, Number's equality; with F-131 (not in this chunk, chunk integers), F-280 (not in this chunk, chunk integers), F-324 (not in this chunk, chunk integers), F-328 (not in this chunk, chunk natives), F-341 (not in this chunk, chunk numerals), F-343 (not in this chunk, chunk numerals), F-366 (not in this chunk, chunk numerals), F-374 (not in this chunk, chunk runtime).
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
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-125 (in this chunk), F-126 (not in this chunk, chunk integers), F-132 (in this chunk), F-172 (in this chunk), F-261 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (not in this chunk, chunk natives), F-316 (not in this chunk, chunk integers), F-327 (not in this chunk, chunk natives).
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

### F-172
- The map's line: F-172 · stays as it is: "the specification: the number chapters and integer rules" (owner F-168).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: S-numbers "the specification: the number chapters and integer rules", owner F-168 (claims 1, 2, 3, 4, 5, 6, 7, 9); L-power "the library: integer powers", owner F-263 (claims 8).
- Group of overlap O73, "Integer rules": shifts, overflow, powers, conversions and the specification's integer chapter (R-887); with F-24 (not in this chunk, chunk natives), F-124 (in this chunk), F-125 (in this chunk), F-126 (not in this chunk, chunk integers), F-132 (in this chunk), F-261 (in this chunk), F-263 (in this chunk), F-299 (not in this chunk, chunk natives), F-305 (in this chunk), F-313 (not in this chunk, chunk integers), F-314 (not in this chunk, chunk natives), F-316 (not in this chunk, chunk integers), F-327 (not in this chunk, chunk natives), F-331 (in this chunk).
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

