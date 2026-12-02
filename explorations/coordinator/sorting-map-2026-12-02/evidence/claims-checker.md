<!-- The claims of the 45 FACTS entries of the section "The checker and the one library" that the sorting map's refresh of 2026-12-02 read again (changed or added since 2026-11-24, F-175, and the seven that the map kept whole across subjects), each with its kind, its role, its subject and its fate, in the form of the claims files of 2026-11-24 (`brief-claims.md`) with the body characterization taken in; written at base 274357bd3, judging each claim by the re-sort's rules of 2026-12-01. -->

# Claims refreshed: the section "The checker and the one library"

Conventions. Each claim is `cN · kind · role · subject · sentence → fate`. The kind is the claims files' (property, defect, history, plan, choice, detail, tests, pointer), the claim's kind at the base; where it was another on 2026-11-24, both are given. The role is the job the sentence does for its entry, one of the experiment's six parts of an entry body: claim, condition, mechanism, requirement (what the claim means for the work), evidence or history; a role other than claim names the claim it serves ("of c1"). The fate: stays; moves to F-n (a head claim with the claims that serve it, or a merge); is copied to F-n as well; is cut (the reader does not need it; the history keeps it); or is gone at the base. A defect keeps its bare verdict with its row's number, and its description goes to the row ("R-n"). A claim kept word for word from 2026-11-24 keeps its number and its sentence; a claim new at the base takes the next number. "Overlap" gives the search for each new claim; for the claims kept from 2026-11-24 the overlap of the claims file of that day stands. Ledger rows are cited `R-N`.

## F-35, "The `FortressLibrary` api has 9 declarations with a dead size: a size parameter that ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-1.md): F-35 · split: keeps "the library: dead sizes in FortressLibrary's api" (owner) · parts: "the checker: sizes" (4) to F-67 · out: history 5; detail 2 · defects: no row named (6).
- Now: F-35 · rewritten in place: "the library: dead sizes in FortressLibrary's api" (owner) · cut: history 5 · defects: no row named (6) · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: dead sizes in FortressLibrary's api · The `FortressLibrary` api has 9 declarations with a size parameter that occurs in no parameter or return type. → stays
  - c2 · detail · condition of c1 · the library: dead sizes in FortressLibrary's api · They are the five `subarray` methods and `Rank`, `Indexed1` to `Indexed3`, whose size tells instantiations apart. → stays
  - c3 · property · condition of c1 · the library: dead sizes in FortressLibrary's api · The component's `subarray` bodies read their offsets as values. → stays
  - c4 · property · requirement of c1 · the library: dead sizes in FortressLibrary's api · The api declarations check clean, since a size that reaches nothing is no error (P-40). → stays
  - c5 · history · history · the library: dead sizes in FortressLibrary's api · The census of 2026-09-21 found 25 and missed one; 17 vector and matrix operators lost their sizes since. → cut
  - c6 · defect · requirement of c1 · the library: dead sizes in FortressLibrary's api · The export checker reports an api declaration as missing where the component leaves out its dead size, since it compares static-parameter lists by length, name and kind. → stays; no row holds it
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-1.md`, F-35; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the 9 api declarations with a dead size (c1); the body serves it.
- Note: c4 states the checker's rule only as it applies to these 9 (they check clean, P-40); F-67 owns the rule. c6 is the export check's defect as it bears on these declarations; no row holds it (searched "dead size", "export static parameter length").

## F-39, "An operator static argument is a name substituted when the declaration is instantiated ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-1.md): F-39 · rewritten in place: "both paths: operator static parameters" (owner) · out: plan 6; detail 4 · defects: R-366 (5) · check: cites a thing that is gone, unsettled.
- Now: F-39 · rewritten in place: "both paths: operator static parameters" (owner) · defects: R-1157 (9) · check: cites a thing that is gone, unsettled, to investigate · check: see its claims file · refreshed.
- Claims:
  - c1 · property · claim · both paths: operator static parameters · An `opr` static argument is a name substituted at instantiation, by the specification and on both paths; no code reads it at run time. → stays
  - c2 · property · mechanism of c1 · both paths: operator static parameters · The compiled path carries it in the instantiation's class name; it has no descriptor. → stays
  - c3 · property · claim · both paths: operator static parameters · No live declaration of the one library has an `opr` parameter; `embiggen`'s and `Monoid`'s are in comments. → stays
  - c4 · detail · condition of c3 · both paths: operator static parameters · Nine test files in three test folders declare one. → stays
  - c5 · defect · gone at the base · both paths: operator static parameters · Compiled, `Op[\+\]()` dies with `NoSuchMethodError` on the descriptor's factory, where walk prints it (R-366, `XXXOprParamRungS`).
  - c6 · plan · gone at the base · both paths: operator static parameters · A three-line `MethodInstantiater` change, not landed, fixes R-366's probe program; the gated test was not run with it.
  - c7 · property · condition of c1 · both paths: operator static parameters · An operator static parameter is declared `opr`, as in `object Op[\opr ODOT\]() end`, and walk and the specification substitute its name into the declaring type's methods. → stays
  - c8 · property · claim · both paths: operator static parameters · Compiled, `Op[\+\]()` prints `Op[\+\]` as walk does: where no static argument is left after the `opr` ones, `MethodInstantiater.rttiReference` reads the RTTI class's singleton (`OprParamOnlyObjectCompiled`). → stays
  - c9 · defect · condition of c1 · both paths: operator static parameters · Walk dies on an object whose `opr` names its own operator method, which the compiled path runs (R-1157, `XXXOprParamMethodWalk`). → stays; description to R-1157
  - c10 · pointer · evidence of c1 · both paths: operator static parameters · Detail in `perf-probes/nat/opr-kind-history.md` sections 2 and 3. → stays
- Overlap:
  - c8: none found (searched `rttiReference`, `OprParamOnly`). c9: none found (searched "R-1157", `XXXOprParamMethod`).
- Checks: cites a thing that is gone or moved; unsettled, to investigate; settled at the base: the skeptic's probe that was gone is no longer cited. Open: "nine test files declare one" (c4) was not reproduced (a loose grep gives 15, a strict one 2), so a writer counts them before c4 stays.
- Shape: one subject. Title: an opr static argument is a name substituted at instantiation (c1); the body serves it.
- Note: c5 (R-366) and c6 (its fix, then a plan) are gone at the base: R-366 is FIXED and c8 states the fixed behaviour.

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

## F-44, "The compiled checker enforces the multiple instantiation exclusion rule and relies on it ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-1.md): F-44 · rewritten in place: "the checker: instantiation exclusion" (owner) · out: history 6 · defects: R-416 (4); R-458 (7) · check: cites a thing that is gone.
- Now: F-44 · rewritten in place: "the checker: instantiation exclusion" (owner) · defects: R-416 (4); R-458 (7) · check: cites a thing that is gone · refreshed.
- Claims:
  - c1 · property · claim · the checker: instantiation exclusion · The compiled checker enforces the rule that no type extends two instantiations of one generic trait, and relies on it. → stays
  - c2 · property · evidence of c1 · the checker: instantiation exclusion · With the rule relaxed alone, a program passes the checker and dies with `IncompatibleClassChangeError`. → stays
  - c3 · property · requirement of c1 · the checker: instantiation exclusion · The team's JVM type mapping relies on it too. → stays
  - c4 · defect · condition of c1 · the checker: instantiation exclusion · Walk applies no instantiation exclusion (R-416). → stays; description to R-416
  - c5 · pointer · requirement of c1 · the checker: instantiation exclusion · P-43 keeps the rule. → stays
  - c6 · property (on 2026-11-24 history) · claim · the checker: instantiation exclusion · The one library meets the rule by the flat number types and three changes: `TotalComparison`, `AnyMaybe` and `andCondCombine`. → stays
  - c7 · defect · requirement of c6 · the checker: instantiation exclusion · So under walk, `p1 ANDCOND p2` of two relational predicates is no longer a relational predicate (R-458). → stays; description to R-458
  - c8 · pointer · evidence of c6 · the checker: instantiation exclusion · The distance holds no exclusion error. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-1.md`, F-44; a claim new at the base names its overlaps in its sentence.
- Checks: cites a thing that is gone or moved
- Shape: one subject. Title: the checker enforces and relies on the exclusion rule, and the one library meets it (c1, c6); every body claim serves it.
- Verdict on the seven: kept whole. Each claim that the claims file labels with another subject serves the opening: walk's lack of the rule (c4, R-416) limits it to the compiled path; the JVM type mapping (c3) is why the rule cannot be relaxed; the library's three changes (c6) are now the opening's second half, and the walk defect that one of them causes (c7, R-458) and the distance's zero (c8) are what they mean and their evidence. The defect descriptions go to R-416 and R-458; the bare verdicts stay.
- Note: c6 lost its commit at the base and is now the opening's second claim, so it is no longer history. W-twoinst ("walk: two instantiations of one trait") needs no entry of its own: it is R-416's defect, which F-44, F-91, F-129 and F-252 name as a condition.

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

## F-80, "The compiled checker judges two functional methods of one name, abstract declarations ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-2.md): F-80 · split: keeps "the checker: the overloading rules" (owner F-75) · parts: "the checker: speed, memos and memory" (6) to F-65 · defects: R-570 (4).
- Now: F-80 · rewritten in place: "the checker: the overloading rules" (owner F-75) · defects: R-570 (4) · refreshed (was split).
- Claims:
  - c1 · property · claim · the checker: the overloading rules · The checker judges two functional methods of one name, abstract ones included, by the Meet Rule for Functional Methods in each type that provides both, compared without `self`. → stays
  - c2 · pointer · condition of c1 · the checker: the overloading rules · F-88 says what a type provides. → stays
  - c3 · property · claim · the checker: the overloading rules · An abstract functional method beside a concrete one with the same parameter types is refused by the No Duplicates Rule. → stays
  - c4 · defect · condition of c1 · the checker: the overloading rules · A pair that only an object expression provides is unchecked (R-570). → stays; description to R-570
  - c5 · pointer · condition of c1 · the checker: the overloading rules · It checks every operator, symbolic ones and named ones (F-281). → stays
  - c6 · property · condition of c1 · the checker: the overloading rules · The overloading memo keys a verdict on whether the pair is of dotted methods (F-43), so a pair accepted at the top level is not reused unchecked in a trait that provides it. → stays
  - c7 · tests · evidence of c1, c3 · the checker: the overloading rules · Tests and refusals. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-2.md`, F-80; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the Meet Rule for Functional Methods in each type that provides both (c1); the body serves it.
- Note: at the base c6 says only what the memo means for the Meet Rule, pointing to F-43 for the memo, so it no longer moves to F-65.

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

## F-225, "In a self-typed trait with no `comprises` clause, or one that lists only `...`, the ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-3.md): F-225 · split: keeps "the checker: self types and intersections" (owner) · parts: "the code generator: casts of self and intersection receivers" (9, 11, 12) to F-377; "walk: where clauses and conditional extension" (10) to F-148 · defects: R-1094 (5); R-355 (13).
- Now: F-225 · split: keeps "the checker: self types and intersections" (owner) · parts: "the code generator: casts of self and intersection receivers" (11, 12) to F-377, copying 15 · defects: R-1094 (2); R-1094 (5) · refreshed.
- Claims:
  - c1 · property · claim · the checker: self types and intersections · In a self-typed trait without a listing `comprises`, the checker types `self` in method bodies as `C[\X\] & X`, read from the F-bound. → stays
  - c2 · property · condition of c1 · the checker: self types and intersections · Signatures keep `self` at the plain trait type, except in the exclusion test (F-277) and the Return Type check of a dotted method redeclared below (R-1094). → stays; description to R-1094
  - c3 · property · claim · the checker: self types and intersections · The checker refuses an extender at another type, as `object Bad extends Integral[\ZZ32\]`. → stays
  - c4 · pointer · requirement of c1 · the checker: self types and intersections · It builds P-146. → stays
  - c5 · defect · condition of c2 · the checker: self types and intersections · The Return Type check reads `self` as the meet where an object's dotted method redeclares the trait's, refusing a narrower return, while a getter so redeclared compiles (F-394). → stays; description to R-1094
  - c6 · pointer · condition of c2 · the checker: self types and intersections · That reading departs from P-146 and P-157. → stays
  - c7 · choice · claim · the checker: self types and intersections · The checker takes a parameter bounded by a self-typed trait that the trait extends at that parameter, as `Containment` is: a default of the coordinator's. → stays
  - c8 · choice · claim · the checker: self types and intersections · In a trait whose `comprises` lists types, `self` in bodies is the trait met with their union, signatures keep the plain type and the exclusion test reads the meet. → stays
  - c9 · property · requirement of c1 · the checker: self types and intersections · The rule accepts every self-typed body of the library but `Integral`'s `numerator`, which each integer type declares. → stays
  - c10 · property · condition of c1 · the checker: self types and intersections · Walk has no such rule and loads what the checker refuses. → stays
  - c11 · property · claim · the code generator: casts of self and intersection receivers · A compiled default body that returns `self` at the self-type parameter runs, also at an object type, with F-377's cast at a conditional's arm and a closure's result. → moves to F-377
  - c12 · property · claim · the code generator: casts of self and intersection receivers · A default body that calls a method on a value of the self-type parameter runs, also where the object lists the trait first; F-385 gives how. → moves to F-377
  - c13 · defect · gone at the base · the checker: self types and intersections · The rule refuses the team's `PureList` `List`, rightly (R-355).
  - c14 · property · claim · the checker: self types and intersections · The prelude's `comprises T` spelling on `StandardTotalOrder` and `Equality` does not bind the one library, by Naden's text and Steele's commit message. → stays
  - c15 · tests · evidence of c1, c3, c11, c12 · the checker: self types and intersections · Gated by `SelfType*` and `XXXSelfType*`. → stays; copied to F-377
  - c16 · pointer · evidence of c1 · the checker: self types and intersections · Detail in `rung-self-type` and `rung-self-type-exclusion` reports. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-3.md`, F-225; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the checker's typing of `self` in a self-typed trait (c1 to c3); the body serves it, with the compiled bodies that run (c11, c12) F-377's.
- Note: c9 (what the rule means for the library) and c10 (walk has no such rule, which limits the claim to the compiled path) serve c1 and stay; on 2026-11-24 they moved to F-377 and F-148. c13 (R-355) is gone at the base.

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

## F-299, "Walk loads a `builtinPrimitive` string that names a static helper of `nativeHelpers/` ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-299 · split: keeps "walk: loading native helpers and its own operations" (owner) · parts: "the library: native bindings and their counts" (2) to F-32 · out: detail 9 · check: false today.
- Now: F-299 · split: keeps "walk: loading native helpers and its own operations" (owner) · parts: "the library: native bindings and their counts" (2 with 10) to F-32, copying 12 · cut: detail 9 · defects: R-551, R-846, R-864 (8) · check: false today · refreshed.
- Claims:
  - c1 · property · claim · walk: loading native helpers and its own operations · Walk loads a `builtinPrimitive` string that names a helper beside its glue classes. → stays
  - c2 · property · claim · the library: native bindings and their counts · 373 of the one library's 401 live bindings name a helper. → moves to F-32
  - c3 · pointer · requirement of c1 · walk: loading native helpers and its own operations · It builds P-58; F-298 gives the compiled half. → stays
  - c4 · property · mechanism of c1 · walk: loading native helpers and its own operations · The loader calls the overload whose Java types carry the declared types, `self` first, and raises a helper's `fortress.<Api>$<Name>` as the library's `<Name>`. → stays
  - c5 · property · condition of c1 · walk: loading native helpers and its own operations · It refuses at load a string naming no helper or fitting none, and a declared type no Java type carries. → stays
  - c6 · property · condition of c1 · walk: loading native helpers and its own operations · For 15 names it runs walk's own operations instead: `OWN_OPERATIONS`'s eight, and `arrayOps`' seven by one rule. → stays
  - c7 · property · condition of c1 · walk: loading native helpers and its own operations · The library's own `FlatString`, identified by its component, carries `self` in a Java `String`; a program's own `FlatString` or `JavaString` carries none. → stays
  - c8 · pointer · condition of c1 · walk: loading native helpers and its own operations · The skill's `interpreter.md`, "Natives", gives the carriers, messages, the refusal of a `String` parameter and the loader's departures (R-864, R-551, R-846). → stays; description to R-551, R-846, R-864
  - c9 · detail · evidence of c2 · the library: native bindings and their counts · The 373 by type, each with its entry (F-303 to F-337). → cut
  - c10 · pointer · condition of c2 · the library: native bindings and their counts · The other 28 name glue classes, `Reflect`'s (F-32). → moves to F-32
  - c11 · tests · evidence of c1 · walk: loading native helpers and its own operations · Fourteen tests named, and "the entries of the other families name their own tests". → stays
  - c12 · pointer · evidence of c1, c2 · walk: loading native helpers and its own operations · Detail in five reports. → stays; copied to F-32
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-299; a claim new at the base names its overlaps in its sentence.
- Checks: false today
- Shape: several subjects. Title: walk loads a binding that names a helper (c1), and 373 of the 401 live bindings name one (c2), F-32's count.
- Note: c9, the 373 by type with an entry for each family, is cut: each family's entry gives its own count, and the count's report holds the table.

## F-303, "Walk carries `RR64` in a Java `double`, so a helper binding with a parameter or result ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-303 · split: keeps "the library: native bindings of the number types" (owner F-323) · parts: "walk: loading native helpers and its own operations" (1) to F-299 · out: detail 5.
- Now: F-303 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · cut: detail 5 · refreshed (was split).
- Claims:
  - c1 · property · mechanism of c3 · the library: native bindings of the number types · Walk carries `RR64` in a Java `double`, so a helper binding with an `RR64` parameter or result loads. → stays
  - c2 · property · condition of c1 · the library: native bindings of the number types · A type named `Float` is undefined. → stays
  - c3 · property · claim · the library: native bindings of the number types · The object `RR64`'s 61 bindings and the top-level `fromRawBits` name `simpleDoubleArith`'s helpers. → stays
  - c4 · property · claim · the library: native bindings of the number types · Every value they give under walk is the glue classes'. → stays
  - c5 · detail · evidence of c3 · the library: native bindings of the number types · The 61, named. → cut
  - c6 · pointer · condition of c3 · the library: native bindings of the number types · F-299 counts the bindings that name a helper. → stays
  - c7 · tests · evidence of c1, c3, c4 · the library: native bindings of the number types · Five tests. → stays
  - c8 · pointer · evidence of c3 · the library: native bindings of the number types · Detail in three reports. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-303; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: walk carries `RR64` in a `double`, so `RR64`'s bindings load and name `simpleDoubleArith`'s helpers (c1, c3, c4); the body serves it.
- Note: c1 is why these bindings load, the carrier that the claim rests on, so it stays with c3 and no longer moves to F-299.

## F-306, "Under walk, 26 native bindings of the object `ZZ64` and 22 of the object `ZZ` name ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-306 · split: keeps "the library: native bindings of the number types" (owner F-323) · parts: "the library: integer division and division by zero" (3) to F-312; "walk: loading native helpers and its own operations" (7) to F-299 · out: detail 4, 6 · defects: R-348 (5).
- Now: F-306 · split: keeps "the library: native bindings of the number types" (owner F-323) · parts: "the library: integer division and division by zero" (3 with 6) to F-312, copying 8, 9 · defects: R-348 (5) · refreshed.
- Claims:
  - c1 · property · claim · the library: native bindings of the number types · Under walk, 26 bindings of `ZZ64` and 22 of `ZZ` name helpers of `nativeHelpers/`. → stays
  - c2 · property · claim · the library: native bindings of the number types · They keep every value the glue classes gave. → stays
  - c3 · property · claim · the library: integer division and division by zero · Their `DIV` by zero throws `DivisionByZero`. → moves to F-312
  - c4 · detail · condition of c1 · the library: native bindings of the number types · The 48 name 29 helpers that the prelude binds for the same operations and 11 new ones (F-312, F-314). → stays
  - c5 · defect · condition of c1 · the library: native bindings of the number types · `ZZ64`'s four wrapping bindings name the prelude's wrapping helpers under its `BOX` spellings (R-348). → stays; description to R-348
  - c6 · detail · mechanism of c3 · the library: integer division and division by zero · `longOverflowingDiv` and `div` raise the library's `DivisionByZero` under walk (F-24). → moves to F-312
  - c7 · property · mechanism of c1 · the library: native bindings of the number types · A `ZZ` helper takes only a `ZZ` value, walk's `FBigNum`, since walk's loader unboxes by `getBigInteger`; walk's coercions convert other operands first. → stays
  - c8 · tests · evidence of c1, c2, c3 · the library: native bindings of the number types · Four tests. → stays; copied to F-312
  - c9 · pointer · evidence of c1, c3 · the library: native bindings of the number types · Detail in `rung-natives-integers` report. → stays; copied to F-312
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-306; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: `ZZ64`'s and `ZZ`'s bindings name helpers and keep the glue's values (c1, c2), and their `DIV` by zero throws (c3), F-312's subject.
- Note: c7, how a `ZZ` helper gets its value, is the mechanism of c1 for `ZZ` and stays; c6 goes with c3, which it explains.

## F-307, "The small rest's eight native bindings name their helpers of `nativeHelpers/`, and walk's ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-307 · split: keeps "the library: native bindings of the number types" (owner F-323) · parts: "the checker: the types of native helpers" (3) to F-321; "the library: native bindings of strings" (6) to a new entry · out: detail 2 · defects: R-857 (5) · check: cites a thing that is gone.
- Now: F-307 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · cut: property 6 · defects: R-857 (5) · check: cites a thing that is gone, settled at the base: `NamingCzar.java:372-383`. · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: native bindings of the number types · The small rest's eight bindings (`ZZ64`'s and `ZZ`'s `asString` and `asExprString`, `NN32`'s and `NN64`'s `signed`, `Char`'s `codePoint`, top-level `char`) name helpers, with walk's values unchanged. → stays
  - c2 · detail · mechanism of c1 · the library: native bindings of the number types · Their places in `FortressLibrary.fss` and `FortressBuiltin.fss`. → stays
  - c3 · property · mechanism of c1 · the library: native bindings of the number types · The four over `NN32`, `NN64` and `Char` name the special names the checker reads at those types (`NamingCzar.java:371-382`). → stays
  - c4 · property · condition of c1 · the library: native bindings of the number types · `signed` above the signed half wraps, as a low-bits name does (F-331). → stays
  - c5 · defect · condition of c1 · the library: native bindings of the number types · `char` keeps a code point outside 0 to 1114111, as the glue classes did (R-857). → stays; description to R-857
  - c6 · property · claim · the library: native bindings of the number types · The top-level `printlnWithThread` and `getProperty` are natives over `FlatString` beside overloads over `String` (F-299). → cut
  - c7 · tests · evidence of c1 · the library: native bindings of the number types · Two tests. → stays
  - c8 · pointer · evidence of c1 · the library: native bindings of the number types · Detail in `rung-natives-small` report. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-307; a claim new at the base names its overlaps in its sentence.
- Checks: cites a thing that is gone or moved; settled at the base: `NamingCzar.java:372-383`.
- Shape: one subject. Title: the small rest's eight bindings name helpers with walk's values unchanged (c1); the body serves it.
- Note: c3 says why four of the strings name special names; it serves c1 and no longer moves to F-321. c6 repeats F-299's string family and is cut, so this entry gives nothing to "the library: native bindings of strings".

## F-308, "A `builtinPrimitive` binding over `NN32`, `NN64` or `Char` whose helper takes or answers ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-308 · split: keeps "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · parts: "the checker: the types of native helpers" (4) to F-321; "the library: native bindings of the number types" (5, 7) to F-323; "the library: integer division and division by zero" (6) to F-312 · out: detail 2 · defects: R-885, R-886 (3).
- Now: F-308 · split: keeps "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · parts: "the library: native bindings of the number types" (2 with 5, 7) to F-323, copying 9, 10; "the library: integer division and division by zero" (6) to F-312, copying 9 · defects: R-885, R-886 (3) · refreshed.
- Claims:
  - c1 · property · claim · the code generator: builtinPrimitive bodies and native wrappers · A binding over `NN32`, `NN64` or `Char` whose helper uses a Java `int` or `long` compiles through the six transfer helpers, as the prelude does; walk needs none. → stays
  - c2 · detail · claim · the library: native bindings of the number types · `NN32`'s 30, `NN64`'s 30 (F-299 counts 31 of 32) and `Char`'s 40 bindings name helpers. → moves to F-323
  - c3 · defect · condition of c1 · the code generator: builtinPrimitive bodies and native wrappers · A helper overloaded at its arity gets no transfer (R-885), nor does `self` in a generic owner; the declared type is read by its simple name (R-886). → stays; description to R-885, R-886
  - c4 · property · requirement of c1 · the code generator: builtinPrimitive bodies and native wrappers · The transfers are identities, so the checker passes whatever the helper computes: a binding over `NN32` to the signed `intLT` answers `true` for 2^31 < 1. → stays
  - c5 · property · evidence of c2 · the library: native bindings of the number types · Only the walk and compiled guards check that each names the unsigned helper, but `Char`'s `asExprString` and F-327's six. → moves to F-323
  - c6 · property · claim · the library: integer division and division by zero · Under walk those 93 keep the glue's values, but `NN32`'s and `NN64`'s `DIV`, `REM` and `MOD` by zero throw `DivisionByZero`. → moves to F-312
  - c7 · property · condition of c2 · the library: native bindings of the number types · All 100 bindings over these types name helpers, `NN64`'s getter `asRR64` among them; `Char`'s `asExprString` names `charToExprString` (F-329). → moves to F-323
  - c8 · pointer · mechanism of c1 · the code generator: builtinPrimitive bodies and native wrappers · The skill's `compiler.md` names the transfers. → stays
  - c9 · tests · evidence of c1, c2, c6 · the code generator: builtinPrimitive bodies and native wrappers · Eleven tests and guards. → stays; copied to F-323, F-312
  - c10 · pointer · evidence of c1, c2 · the code generator: builtinPrimitive bodies and native wrappers · Detail in batch 27's record and `rung-natives-hard`. → stays; copied to F-323
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-308; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the transfers compile bindings over `NN32`, `NN64` and `Char` (c1), and those types' bindings name helpers (c2), F-323's subject.
- Note: c2, the opening's second claim, was put "out" as detail on 2026-11-24; it is a claim and goes with c5 and c7 to F-323. c4, what the identity transfers let through, serves c1 and no longer moves to F-321.

## F-310, "Each of value object `RR32`'s 51 native bindings names a helper, and every value they ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-310 · split: keeps "the library: native bindings of the number types" (owner F-323) · parts: "walk: loading native helpers and its own operations" (2) to F-299; "the repository: CompilerSystem and the compiler's prelude" (6) to F-293 · out: detail 4 · cut: copied gate value (3).
- Now: F-310 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · cut: detail 4 · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: native bindings of the number types · Each of `RR32`'s 51 bindings names a helper, and every value under walk is the glue class `RR32`'s. → stays
  - c2 · property · mechanism of c1 · the library: native bindings of the number types · 50 name 47 helpers of `simpleFloatArith` over a Java `float`: walk carries `RR32` in a `float` and the checker reads a `float` as `RR32`, so each fits as a bare string. → stays
  - c3 · property · evidence of c2 · the library: native bindings of the number types · The distance stage checks each binding. → stays
  - c4 · detail · mechanism of c1 · the library: native bindings of the number types · Shared helpers: `floatToString`, `floatMul`; `^` at an `RR64` names `floatPowDouble` (F-323). → cut
  - c5 · pointer · condition of c1 · the library: native bindings of the number types · The 51st, the getter `asRR64`, names `floatToDouble` at `RR64` (F-311). → stays
  - c6 · property · condition of c1 · the library: native bindings of the number types · No file of the prelude imports `simpleFloatArith`. → stays
  - c7 · pointer · condition of c1 · the library: native bindings of the number types · F-299 counts the bindings. → stays
  - c8 · tests · evidence of c1 · the library: native bindings of the number types · Two tests. → stays
  - c9 · pointer · evidence of c1 · the library: native bindings of the number types · Detail in `rung-natives-rr32` report. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-310; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: each of `RR32`'s 51 bindings names a helper, with walk's values (c1); the body serves it.
- Note: c2 (why each fits as a bare string) and c6 (the prelude uses none of these helpers) serve c1, so they no longer move to F-299 and F-293; c3 is c2's gate, not a copied gate value.

## F-311, "`ZZ32`'s, `RR32`'s, `NN32`'s, `ZZ64`'s and `ZZ`'s getters `asRR64` answer `RR64`, as each ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-311 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · out: history 4; detail 5.
- Now: F-311 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · cut: detail 5; history 4 · refreshed.
- Claims:
  - c1 · property · claim · the library: native bindings of the number types · The five types' getters `asRR64` answer `RR64`, as each type's api declares (F-324). → stays
  - c2 · property · claim · the library: native bindings of the number types · They name `intToDouble`, `floatToDouble`, `unsignedIntToDouble`, `longToDouble` and `toDouble`, with walk's values unchanged. → stays
  - c3 · pointer · evidence of c1 · the library: native bindings of the number types · The specification writes the conversion `x.asRR64` (`numbers.tex:61`). → stays
  - c4 · history · history · the library: native bindings of the number types · The team declared the result `Float`, a name that is gone; walk carries `RR64` in a `double` (F-303). → cut
  - c5 · detail · mechanism of c2 · the library: native bindings of the number types · `longToDouble` and `toDouble` are new, `(double) a` and `a.doubleValue()`. → cut
  - c6 · tests · evidence of c1, c2 · the library: native bindings of the number types · Two tests. → stays
  - c7 · pointer · evidence of c1 · the library: native bindings of the number types · Detail in `rung-natives-asfloat` report. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-311; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the five types' getters `asRR64` answer `RR64` and name helpers (c1, c2); the body serves it.

## F-312, "`REM` and `MOD` on `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ` name helpers of ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-312 · split: keeps "the library: integer division and division by zero" (owner) · parts: "the library: native bindings of the number types" (1) to F-323; "both paths: exceptions that native helpers raise" (5) to F-336 · out: detail 3, 6.
- Now: F-312 · split: keeps "the library: integer division and division by zero" (owner) · parts: "the library: native bindings of the number types" (1 with 3, 6) to F-323, copying 7, 8 · refreshed.
- Claims:
  - c1 · property · claim · the library: native bindings of the number types · `REM` and `MOD` on the five integer types name helpers on both paths and keep every value the glue gave. → moves to F-323
  - c2 · property · claim · the library: integer division and division by zero · They throw `DivisionByZero` at a zero divisor. → stays
  - c3 · detail · mechanism of c1 · the library: native bindings of the number types · The ten bindings and the helpers they name, the unsigned ones through F-308's transfers. → moves to F-323
  - c4 · property · claim · the library: integer division and division by zero · `REM` is the remainder of truncating division, `MOD` of floor division with the divisor's sign, and on the naturals `MOD` equals `REM`. → stays
  - c5 · property · mechanism of c2 · the library: integer division and division by zero · A compiled helper raises `DivisionByZero` by its simple name, which `LibraryNames` maps to the compiled library's class (F-336); walk raises the library's (F-24). → stays
  - c6 · detail · evidence of c1 · the library: native bindings of the number types · 626 printed pairs are the old code's. → moves to F-323
  - c7 · tests · evidence of c1, c2 · the library: integer division and division by zero · Seven tests. → stays; copied to F-323
  - c8 · pointer · evidence of c1, c2 · the library: integer division and division by zero · Detail in `rung-natives-remainders` report. → stays; copied to F-323
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-312; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: `REM` and `MOD` name helpers and keep the glue's values (c1), F-323's subject, and throw at a zero divisor (c2).
- Note: c5, how the throw is raised on each path, serves c2 and no longer moves to F-336; c3 and c6 go with c1.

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

## F-314, "Under walk, `GCD` and `LCM` on the five integer types, `partitionL` on the four fixed ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-314 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · out: detail 3 · defects: R-75 (4); R-887 (5).
- Now: F-314 · stays as it is: "the library: native bindings of the number types" (owner F-323) · defects: R-75 (4) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the library: native bindings of the number types · Under walk, `GCD` and `LCM` on the five integer types, `partitionL` on the fixed widths, `CHOOSE` on `NN64` and `ZZ`, `ZZ`'s `cmp` and `nanoTime` name 18 new helpers, which share no state and keep the glue's values, but for `ZZ`'s `CHOOSE` out of range. → stays
  - c2 · pointer · requirement of c1 · the library: native bindings of the number types · It builds P-58, P-70 and P-73. → stays
  - c3 · detail · mechanism of c1 · the library: native bindings of the number types · Where the helpers stand, and that the fixed widths share one unsigned Euclid's algorithm. → stays
  - c4 · defect · condition of c1 · the library: native bindings of the number types · `nanoTime` answers `ZZ64` through a `long`, which the compiled checker reads as `ZZ64` (R-75). → stays; description to R-75
  - c5 · pointer (on 2026-11-24 defect) · condition of c1 · the library: native bindings of the number types · Out of range, `ZZ`'s `CHOOSE` answers as F-316 states for the five integer types. → stays
  - c6 · tests · evidence of c1 · the library: native bindings of the number types · Two tests. → stays
  - c7 · pointer · evidence of c1 · the library: native bindings of the number types · Detail in `rung-natives-divisors` report. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-314; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the 18 new helpers of the divisors, `nanoTime` and `cmp` keep the glue's values but `ZZ`'s `CHOOSE` out of range (c1); the body serves it.
- Note: c5 is a pointer at the base (R-887 fixed).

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

## F-321, "Against the interpreter's prelude the checker reads the whole helper class that a binding ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-321 · split: keeps "the checker: the types of native helpers" (owner) · parts: "the library: native bindings of strings" (3, 4) to a new entry; "the repository: CompilerSystem and the compiler's prelude" (5) to F-293 · out: history 8; detail 6, 7 · defects: no row named (2).
- Now: F-321 · split: keeps "the checker: the types of native helpers" (owner) · parts: "the repository: CompilerSystem and the compiler's prelude" (5) to F-293 · defects: no row named (2) · check: see its claims file · refreshed.
- Claims:
  - c1 · property · claim · the checker: the types of native helpers · The checker reads the whole helper class that a binding names, so a binding of a `systemOps` helper fails it. → stays
  - c2 · defect · mechanism of c1 · the checker: the types of native helpers · `systemOps.getArgs` answers an `FStringVector`, which `NamingCzar` maps to `FortressBuiltin.StringVector`, undeclared in the interpreter's `FortressBuiltin`, so the component stops. → stays
  - c3 · property · requirement of c1 · the checker: the types of native helpers · A binding passes only where every method of its class maps to the one library's types; `FlatString`'s line separator names `stringOps.lineSeparator` for this. → stays
  - c4 · property · requirement of c1 · the checker: the types of native helpers · No binding of the one library names `systemOps`: `System`'s `getEnvironment`, `getProperty` name `stringOps`, its `args` names `programArgs` (F-337). → stays
  - c5 · property · claim · the repository: CompilerSystem and the compiler's prelude · `CompilerSystem` still imports `systemOps`' `getArgs` and `getProperty`. → moves to F-293
  - c6 · detail · evidence of c4 · the checker: the types of native helpers · Checked alone on `ee14222d`, the checker over `System` against the one library reports no error; neither stage reads `System`. → stays
  - c7 · detail · evidence of c1 · the checker: the types of native helpers · No test checks it; the compiled tests use the prelude, which declares `StringVector`. → stays
  - c8 · history · evidence of c1 · the checker: the types of native helpers · Shown by the distance stage with `natLineSeparator` naming `systemOps.lineSeparator`, quoting its two messages. → stays
  - c9 · pointer · evidence of c1 · the checker: the types of native helpers · Detail in two reports. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-321; a claim new at the base names its overlaps in its sentence.
- Checks: R-895, the row of a `systemOps` binding that stops its component, is FIXED by `8ff5cb7ff`, which moved `System`'s strings to `stringOps`; the checker's reading of the whole class (c1, c2) has no open row, so a writer checks whether it is the team's design before c2 is called a defect.
- Shape: several subjects. Title: against the interpreter's prelude the checker reads the whole helper class, so a `systemOps` binding fails it (c1); the body serves it, with `CompilerSystem`'s imports (c5) F-293's.
- Note: c3 and c4 say what c1 means for the library's bindings, so they stay and give nothing to "the library: native bindings of strings". c8 is the command and output that show c1, which no test checks, so it is evidence.

## F-323, "The floats' natives over `Number` and `AnyIntegral` are declared at `RR64` or convert in ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-4.md): F-323 · rewritten in place: "the library: native bindings of the number types" (owner) · defects: no row named (4); R-872 (7).
- Now: F-323 · stays as it is: "the library: native bindings of the number types" (owner) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the library: native bindings of the number types · The floats' natives over `Number` and `AnyIntegral` are declared at `RR64` or convert in Fortress. → stays
  - c2 · property · claim · the library: native bindings of the number types · Six others name one-line helpers. → stays
  - c3 · property · condition of c1 · the library: native bindings of the number types · `random`, `atan2`, `printThreadInfo` and `^` take an `RR64`, which coercion reaches from `ZZ32`, `RR32` or a numeral; another number type writes the conversion with its getter, `x.asRR64` (P-165). → stays
  - c4 · defect · gone at the base · the library: native bindings of the number types · P-165 names the getter `x.asRR64`, which no type declares (no row).
  - c5 · property · mechanism of c1 · the library: native bindings of the number types · `RR64`'s power over `AnyIntegral` converts its exponent by each type's getter `asRR64` around a public bare `^` at `ZZ32` on `doublePowInt` (P-162). → stays
  - c6 · property · condition of c2 · the library: native bindings of the number types · The mixed powers, the floor and ceiling brackets, and `FlatString`'s `=` and `flatConcat` at a `Char` name new helpers that compute as their glue did, except that `flatConcat` past U+FFFF follows F-420. → stays
  - c7 · defect · gone at the base · the library: native bindings of the number types · `flatConcat` past U+FFFF keeps the low 16 bits (R-872).
  - c8 · property · condition of c1 · the library: native bindings of the number types · `printThreadInfo` at `RR64` is Fortress through `asString`, so a numeral prints as `3.0`. → stays
  - c9 · pointer · condition of c1 · the library: native bindings of the number types · F-299 and F-32 give the counts. → stays
  - c10 · tests · evidence of c1, c2 · the library: native bindings of the number types · Three tests. → stays
  - c11 · pointer · evidence of c1 · the library: native bindings of the number types · Detail in `rung-natives-float-number` report. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-4.md`, F-323; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the floats' natives over `Number` and `AnyIntegral` are at `RR64` or convert in Fortress, and six others name one-line helpers (c1, c2); the body serves it.
- Note: c4 and c7 are gone at the base (P-165's getter exists; R-872's low bits are F-420's fix).

## F-325, "The code generator compiles a type assumption at a method call's receiver, at a call ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-5.md): F-325 · rewritten in place: "both paths: type assumptions" (owner) · out: detail 4, 10 · defects: R-818 (6, 7); R-919, R-920, R-922 (8).
- Now: F-325 · rewritten in place: "both paths: type assumptions" (owner) · defects: R-818 (6); R-818 (7); R-919, R-922 (8) · refreshed.
- Claims:
  - c1 · property · claim · both paths: type assumptions · At a receiver, `(e asif T).m(args)` calls the body that `T` gives `m` as a static method, `self` first. → stays
  - c2 · property · claim · both paths: type assumptions · Where every dispatched argument is an assumption, the call runs the declaration that the checker resolves, without dispatch. → stays
  - c3 · property · claim · both paths: type assumptions · Where only some are, a call of an overloaded function or operator of its own component dispatches among the reachable declarations at or below the resolved one, on the other arguments' run-time types, as walk does. → stays
  - c4 · detail · mechanism of c3 · both paths: type assumptions · Such a call takes a direct call, the resolved dispatch method, or a dispatch method of its own in a class `<component>$asif@<span>`. → stays
  - c5 · property · claim · both paths: type assumptions · Elsewhere an assumption is the value at `T`. → stays
  - c6 · defect · condition of c3 · both paths: type assumptions · The partial calls of a functional method, of an overloaded method on an assumed receiver, a dotted call with an assumed argument, and one whose dispatch would hold a functional method are refused (R-818). → stays; description to R-818
  - c7 · defect · condition of c3 · both paths: type assumptions · A generic declaration at or below the resolved one, a generic method on an assumed receiver and an overloaded generic function are refused with messages of their own (R-818). → stays; description to R-818
  - c8 · defect · claim · both paths: type assumptions · Under walk an assumption stays on a bound value (R-919), a binding takes a tuple under one apart into its plain elements, and a generic method on an assumed receiver stops (R-922). → stays; description to R-919, R-922
  - c9 · property · claim · both paths: type assumptions · Under walk an overloaded method on an assumed receiver runs. → stays
  - c10 · detail · mechanism of c1, c2, c3 · both paths: type assumptions · The source methods are `forAsIfExpr`, `assumedReceiverCall`, `assumedArgumentsCall`, `partiallyAssumedCall`, `membersUnderAssumptions`, `generateDispatchAmong`. → stays
  - c11 · tests · evidence of c1, c2, c3, c8, c9 · both paths: type assumptions · `AsIfCallsCompiled`, `AsIfPartialCallCompiled`, `AsIfPartialDispatchCompiled`, `AsIfCallsWalk`, `AsIfOverloadedMethodWalk`. → stays
  - c12 · pointer · evidence of c1 · both paths: type assumptions · Detail in `rung-partial-assumption/REPORT.md` and `rung-codegen-asif/REPORT.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-5.md`, F-325; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: where the code generator compiles a type assumption and which partial calls stay refused (c1 to c7); the body serves it, with walk's side.
- Note: c4 and c10 are the route and the classes a worker searches for, so they stay; the refused forms and messages of c6 and c7 go to R-818, the verdict stays.

## F-327, "The integers' shifts and powers over `AnyIntegral` convert their count or exponent in ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-5.md): F-327 · split: keeps "the library: native bindings of the number types" (owner F-323) · parts: "the library: native bindings and their counts" (1, 2, 6) to F-32 · out: history 4; detail 3, 5.
- Now: F-327 · stays as it is: "the library: native bindings of the number types" (owner F-323) · refreshed (was split).
- Claims:
  - c1 · property · claim · the library: native bindings of the number types · The five integer types keep `LSHIFT`, `RSHIFT` and `^` over `AnyIntegral` (and `ZZ`'s `shift`) as Fortress around a public bare binding at a `ZZ32` or `ZZ64` count and a `ZZ32` exponent. → stays
  - c2 · property · mechanism of c1 · the library: native bindings of the number types · Private helpers keep `ZZ32.shiftCount`'s saturation and `ZZ32.powCount`'s sign and parity, a `ZZ` count clamped in `ZZ` then read by `.asZZ32`. → stays
  - c3 · detail · mechanism of c2 · the library: native bindings of the number types · The helpers are `shiftCount32`, `shiftCount64`, `powerCount32` (`FortressLibrary.fss:800-845`) and `countNN32`, `exponentNN32` (`FortressBuiltin.fss:234-260`). → stays
  - c4 · history · evidence of c1 · the library: native bindings of the number types · Ten new helpers and five existing; every value of the walk guard is the glue's. → stays
  - c5 · detail · requirement of c1 · the library: native bindings of the number types · The 16 bindings count among F-299's 373. → stays
  - c6 · property · requirement of c1 · the library: native bindings of the number types · A `ZZ32` count or exponent reaches its bare binding directly. → stays
  - c7 · pointer · requirement of c1 · the library: native bindings of the number types · P-69 and P-153 hold on both paths at these declarations. → stays
  - c8 · tests · evidence of c1 · the library: native bindings of the number types · `tests/NativeHelperShiftPowerWalk`, `compiler_tests/NativeHelperFamilyShiftPowerCompiled`. → stays
  - c9 · pointer · evidence of c1 · the library: native bindings of the number types · Detail in `rung-natives-shift-power/REPORT.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-5.md`, F-327; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the integers' shifts and powers over `AnyIntegral` convert in Fortress around bare bindings (c1); the body serves it.
- Note: on 2026-11-24 the label "the library: native helper bindings" was joined to "the library: native bindings and their counts", which sent c1, c2 and c6 to F-32; they are a family's bindings, F-323's subject, like F-303's to F-314's, so the entry stays beside F-323. c4's second half, every value of the walk guard is the glue's, is the evidence of c1; its first half is history for the writer to drop.

## F-330, "Walk carries `FortressLibrary`'s `JavaBufferedWriter` in a Java `FortressBufferedWriter` ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-5.md): F-330 · merged into F-332: the writer's twin of F-332's reader · parts: "walk: loading native helpers and its own operations" (2) to F-299; "the checker: the types of native helpers" (3) to F-321 · out: detail 8.
- Now: F-330 · merged into F-332: the writer's twin of F-332's reader, one case of its subject; its two mechanism claims go with it · cut: detail 8 · refreshed.
- Claims:
  - c1 · property · claim · the library: I/O streams · `JavaBufferedWriter`'s writes, `flush`, `close` and three factories are natives on `nativeHelpers/fileOps`. → moves to F-332
  - c2 · property · mechanism of c1 · the library: I/O streams · Walk's loader carries the trait through `FortressBuiltin`'s private native object `JavaBufferedWriterObject`. → moves to F-332
  - c3 · property · mechanism of c1 · the library: I/O streams · The checker's walk-world table reads `FortressBufferedWriter` and `FortressBufferedReader` as the one library's traits. → moves to F-332
  - c4 · property · condition of c1 · the library: I/O streams · A missing file raises the library's `FileNotFoundException`, which a `catch` sees. → moves to F-332
  - c5 · property · claim · the library: I/O streams · `BufferedWriter` keeps no buffer: each operation passes to the wrapped stream, while its api still takes a size. → moves to F-332
  - c6 · choice · claim · the library: I/O streams · A worker chose the unbuffered `BufferedWriter`, since a buffer in a `var` field would need `atomic` around I/O. → moves to F-332
  - c7 · property · claim · the library: I/O streams · `FileWriteStream` is a plain `WriteStream` over `JavaBufferedWriter`, with its `flush`. → moves to F-332
  - c8 · detail · evidence of c1 · the library: I/O streams · Line cites `FortressLibrary.fss:2072-2081`, `:2094-2099`, `StaticNativeApp.java:70`, `NamingCzar.java:488-489`, `Writer.fss:38-44`, `Writer.fsi:24`. → cut
  - c9 · tests · evidence of c1, c4, c5 · the library: I/O streams · `tests/NativeHelperWriterWalk`, `compiler_tests/NativeHelperFamilyWriterCompiled`. → moves to F-332
  - c10 · pointer · evidence of c1 · the library: I/O streams · Detail in `rung-io-writer/REPORT.md`. → moves to F-332
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-5.md`, F-330; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: walk carries `JavaBufferedWriter` in a Java writer, and the writers are plain Fortress objects over it (c1); the body serves it.
- Note: c2 and c3 say how walk and the checker carry the writer, the mechanism of c1, so they go with the merge, not to F-299 and F-321.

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

## F-336, "A compiled helper's raise builds the exception of the library in use, with its message ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-5.md): F-336 · rewritten in place: "both paths: exceptions that native helpers raise" (owner) · out: detail 6 · defects: R-1103 (3).
- Now: F-336 · stays as it is: "both paths: exceptions that native helpers raise" (owner) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · both paths: exceptions that native helpers raise · `Utility.makeFortressException` takes the exception's class by the name that the class path's `LibraryNames` gives its simple name. → stays
  - c2 · property · condition of c1 · both paths: exceptions that native helpers raise · It passes the message as an `FJavaString` to a constructor over that library's `String`. → stays
  - c3 · property (on 2026-11-24 defect) · condition of c2 · both paths: exceptions that native helpers raise · An exception object without value parameters and without that constructor, under either library, is the object itself, the class's field `ONLY`, without the message. → stays
  - c4 · property · requirement of c1 · both paths: exceptions that native helpers raise · A helper's `FailCalled`, `FileNotFoundException` and `IOFailure` reach a `catch` against the prelude, and its `IntegerOverflow` and `FileNotFoundException` against the one library. → stays
  - c5 · property · condition of c1 · both paths: exceptions that native helpers raise · Under walk a helper's raise becomes the library's object of the same name, without the message (F-299). → stays
  - c6 · detail · evidence of c3 · both paths: exceptions that native helpers raise · `Utility.java:40-70`. → stays
  - c7 · tests · evidence of c1, c3, c4 · both paths: exceptions that native helpers raise · Four tests, from `HelperRaiseMessageCompiled` to `OneLibraryRunHelperRaiseSingleton.test`. → stays
  - c8 · pointer · evidence of c1, c3 · both paths: exceptions that native helpers raise · Detail in three reports, the third for the field `ONLY`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-5.md`, F-336; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: a compiled helper's raise builds the exception of the library in use (c1, c2); the body serves it.
- Note: c3 is a property at the base (R-1103 fixed).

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

## F-353, "One build can serve the compiled path with either library, shown in a scratch tree: the ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-5.md): F-353 · merged into F-381: a probe whose present half F-381 owns · parts: "both paths: exceptions that native helpers raise" (7) to F-336 · out: history 1, 3-5, 11; detail 6 · defects: R-1101 (10).
- Now: F-353 · merged into F-381: a probe in a scratch tree whose present half F-381 and F-396 own; what stays true goes to F-381 · cut: history 1, 3-5, 11; property 7 · refreshed.
- Claims:
  - c1 · history · history · the compiled runtime: the one library on the compiled path · In F-352's scratch tree, nine hacks behind one environment variable let one build serve either library, with a second set of run-time classes put first on the class path. → cut
  - c2 · property · claim · the compiled runtime: the one library on the compiled path · One JVM serves one library. → moves to F-381
  - c3 · history · history · the compiled runtime: the one library on the compiled path · There the one-line program ran against both libraries, and the `Array1` and dot programs against the one library, by hand and through `fortress junit`. → cut
  - c4 · history · history · the compiled runtime: the one library on the compiled path · A sample of 137 of 876 `compiler_tests` files showed none disturbed; the whole tracks and walk were not run. → cut
  - c5 · history · history · the compiled runtime: the one library on the compiled path · There the second set's sources equalled the first's under a map of eight names. → cut
  - c6 · detail · mechanism of c8 · the compiled runtime: the one library on the compiled path · The classes that link against a prelude class by name were the thirteen, `FValue`, `MutableFValue`, `Utility`, `FException`, `FZZ32Vector`, `FStringVector`; 105 raise strings among other string mentions. → moves to F-381
  - c7 · property · claim · both paths: exceptions that native helpers raise · On `main` a raise string names the exception by its simple name (F-336). → cut
  - c8 · property · claim · the compiled runtime: the one library on the compiled path · `main` has its own selector (F-381) and builds such a second set by the same mechanism with its own files (F-396). → moves to F-381
  - c9 · property · condition of c8 · the compiled runtime: the one library on the compiled path · Its seven number types need no second set, since their payload classes serve the object classes for either library (F-388). → moves to F-381
  - c10 · property (on 2026-11-24 defect) · condition of c8 · the compiled runtime: the one library on the compiled path · The second set's `FValue` types the `asString` bridge that compiled generic code calls at the one library's `String` (F-410). → moves to F-381
  - c11 · history · history · the compiled runtime: the one library on the compiled path · The hacks did not land as such, and no test holds the runs. → cut
  - c12 · pointer · evidence of c2, c6 · the compiled runtime: the one library on the compiled path · Detail in `plan-31/probes/probe-y.md`. → moves to F-381
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-5.md`, F-353; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: mostly history or plan. Title: one build can serve either library, shown in a scratch tree (c1); history of a probe, with a present half.
- Note: c7 repeats F-336's c1 and is cut, not moved. c10 is a property at the base (R-1101 fixed by F-410's work). c6, which classes link to a prelude class by name, is the mechanism a worker needs to build a second set.

## F-396, "The one library compiles to jars over a second set of run-time classes, and a program ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-5.md): F-396 · split: keeps "the compiled runtime: the one library on the compiled path" (owner) · parts: "the library: the number types as value objects" (5) to F-379; "both paths: exceptions that native helpers raise" (6, 10) to F-336; "the checker: choice among a call's declarations" (14) to F-408 · defects: R-1098 (7); R-1101 (8); R-1102 (9); R-1103 (10); R-1137 (11); R-643, R-1138 (12); R-1140 (13) · check: false today, beyond its support, a row's status disagrees.
- Now: F-396 · split: keeps "the compiled runtime: the one library on the compiled path" (owner) · parts: "the checker: choice among a call's declarations" (14) to F-408 · cut: property 6 · defects: R-1098 (7); R-1137 (11); R-643, R-1138 (12); R-1140 (13); R-1149 (17); R-1151 (18) · check: beyond its support, false today, beyond its support, beyond its support, a ledger row's status disagrees · check: see its claims file · refreshed.
- Claims:
  - c1 · property · claim · the compiled runtime: the one library on the compiled path · Under `FORTRESS_LIBRARY=one` the onelibrary track compiles the fourteen components first, in one `.test`. → stays
  - c2 · property · claim · the compiled runtime: the one library on the compiled path · A program compiled against them runs with the verifier on, as `Hello`, a varargs call, a range reduction and a string comparison do. → stays
  - c3 · property · mechanism of c1 · the compiled runtime: the one library on the compiled path · The run time's classes that name a library's types come in two sets under one set of names: `build` for the prelude, `build-one` from `src-one` for the one library, first on the class path under the selection. → stays
  - c4 · property · condition of c2 · the compiled runtime: the one library on the compiled path · The one library's seven numbers, `Boolean`, `Char` and `FlatString` are objects whose classes the code generator writes over payload classes. → stays
  - c5 · property · condition of c4 · the compiled runtime: the one library on the compiled path · All of them are value objects but `FlatString`, a reference object. → stays
  - c6 · property · mechanism of c3 · both paths: exceptions that native helpers raise · A helper's raise names its exception by its simple name, which each set's `LibraryNames` maps to its library's class. → cut
  - c7 · defect · condition of c2 · the compiled runtime: the one library on the compiled path · `println` of a number or a boolean departs from walk (R-1098). → stays; description to R-1098
  - c8 · defect · gone at the base · the compiled runtime: the one library on the compiled path · `u.asString` in a generic body at `U extends ZZ32` departs (R-1101).
  - c9 · defect · gone at the base · the compiled runtime: the one library on the compiled path · The report of an uncaught exception departs (R-1102).
  - c10 · defect · gone at the base · the compiled runtime: the one library on the compiled path · A caught exception that a helper raises is not its object (R-1103).
  - c11 · defect · condition of c2 · the compiled runtime: the one library on the compiled path · A reduction over a zip of two lists, or `=` of two lists, departs (R-1137). → stays; description to R-1137
  - c12 · defect · condition of c2 · the compiled runtime: the one library on the compiled path · A `Vector`'s `+` and `-` (R-643) and its `copy` (R-1138) depart. → stays; description to R-643, R-1138
  - c13 · defect · condition of c2 · the compiled runtime: the one library on the compiled path · A failing `assert` with a message dies with an `AbstractMethodError` (R-1140). → stays; description to R-1140
  - c14 · property · claim · the checker: choice among a call's declarations · A call on `self` in `QQ comprises { Ratio }` takes `Ratio`'s declaration in every JVM (F-408). → moves to F-408
  - c15 · tests · evidence of c1, c2 · the compiled runtime: the one library on the compiled path · Nine `one_library_tests`, from `OneLibraryComponents.test` to `OneLibraryRunHelperRaiseSingleton.test`. → stays
  - c16 · pointer · evidence of c1 · the compiled runtime: the one library on the compiled path · Detail in `rung-first-run-one-library/REPORT.md` and `rung-one-library-run-walls/REPORT.md`. → stays
  - c17 · defect · condition of c2 · the compiled runtime: the one library on the compiled path · A string subscripted by a range open at its right end, as `s[2:]`, dies with an `AbstractMethodError` (R-1149). → stays; description to R-1149
  - c18 · defect · condition of c2 · the compiled runtime: the one library on the compiled path · An array literal of radix-point numerals bound at a declared `RR64` array type is refused by the checker (R-1151). → stays; description to R-1151
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-5.md`, F-396; a claim new at the base names its overlaps in its sentence.
- Checks: beyond its support; false today; beyond its support; beyond its support; a ledger row's status disagrees; settled at the base: R-1103 is fixed and gone from the entry. Open: "`=` of two lists" (R-1137) and the vector operators' tie to R-643 are beyond their support (the pilot's findings).
- Shape: several subjects. Title: the one library compiles to jars over a second set of run-time classes, and programs run against them (c1 to c3); the body gives its objects and its departures at rows.
- Note: c5, which of those objects are value objects, is half of c4's sentence and stays with it, no longer moving to F-379. c6 repeats F-336's c1 and is cut. c8 to c10 are gone at the base (R-1101, R-1102 and R-1103 fixed; F-410 and F-336 hold what they became).

## F-410, "Against the one library, the run time answers `asString` at the library's `String`, and ..."

- Base: new since 2026-11-24.
- Now: F-410 · rewritten in place: "the compiled runtime: the one library on the compiled path" (owner F-396) · cut: pointer 6 · new since 2026-11-24.
- Claims:
  - c1 · property · claim · the compiled runtime: the one library on the compiled path · Against the one library, the run time answers `asString` at the library's `String`. → stays
  - c2 · property · claim · the compiled runtime: the one library on the compiled path · It reports an uncaught exception by the exception's own `asString`. → stays
  - c3 · property · mechanism of c1 · the compiled runtime: the one library on the compiled path · The second set's `FValue.asString` is typed at `fortress.FortressLibrary.String`, through an interface added to the stub traits of `src-one/fortress/FortressLibrary.java`, so a generic body's `asString` on a payload class runs the object's getter. → stays
  - c4 · property · mechanism of c1 · the compiled runtime: the one library on the compiled path · `FValue.toString` reads `asFlatString` for a string whose `asString` is itself, as a `CatString`. → stays
  - c5 · property · mechanism of c2 · the compiled runtime: the one library on the compiled path · `FException` takes the report's text when the report first asks for it, never at the throw, and outside the task pool in a root task of its own. → stays
  - c6 · pointer · condition of c2 · both paths: exceptions that native helpers raise · On the compiled path a helper's raise of an object without value parameters gives the object itself, under either library (F-336). → cut
  - c7 · tests · evidence of c1, c2 · the compiled runtime: the one library on the compiled path · Tests: five `one_library_tests`, from `OneLibraryRunGenericAsString.test` to `OneLibraryThrowRunsNoAsString.test`. → stays
  - c8 · pointer · evidence of c1, c2 · the compiled runtime: the one library on the compiled path · Detail in `rung-one-library-run-time-names/REPORT.md`, items 1 and 2, and its `SKEPTIC.md` for when `FException` takes the text. → stays
- Overlap:
  - c1: F-396 (its departures at R-1101 and R-1102 were these), F-353 (c10: the second set's `FValue` types the bridge, F-410). Searched `asString`, `FException`, "uncaught". c2: none found beyond F-396's former R-1102. c6: F-336 (c3, the field `ONLY`), which holds it.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: against the one library the run time answers `asString` at the library's `String`, and reports an uncaught exception by its own `asString` (c1, c2); the body serves it.
