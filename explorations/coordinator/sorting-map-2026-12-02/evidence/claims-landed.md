<!-- The claims of the 28 FACTS entries of the section "Landed semantics" that the sorting map's refresh of 2026-12-02 read again (changed or added since 2026-11-24, F-175, and the seven that the map kept whole across subjects), each with its kind, its role, its subject and its fate, in the form of the claims files of 2026-11-24 (`brief-claims.md`) with the body characterization taken in; written at base 274357bd3, judging each claim by the re-sort's rules of 2026-12-01. -->

# Claims refreshed: the section "Landed semantics"

Conventions. Each claim is `cN · kind · role · subject · sentence → fate`. The kind is the claims files' (property, defect, history, plan, choice, detail, tests, pointer), the claim's kind at the base; where it was another on 2026-11-24, both are given. The role is the job the sentence does for its entry, one of the experiment's six parts of an entry body: claim, condition, mechanism, requirement (what the claim means for the work), evidence or history; a role other than claim names the claim it serves ("of c1"). The fate: stays; moves to F-n (a head claim with the claims that serve it, or a merge); is copied to F-n as well; is cut (the reader does not need it; the history keeps it); or is gone at the base. A defect keeps its bare verdict with its row's number, and its description goes to the row ("R-n"). A claim kept word for word from 2026-11-24 keeps its number and its sentence; a claim new at the base takes the next number. "Overlap" gives the search for each new claim; for the claims kept from 2026-11-24 the overlap of the claims file of that day stands. Ledger rows are cited `R-N`.

## F-129, "A size is carried at run time as a descriptor from `RTTIsize.of`, and a program whose ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-1.md): F-129 · split: keeps "the compiled runtime: sizes at run time" (owner) · parts: "the code generator: template dispatchers and generic arms" (6, 10) to F-136 · defects: R-962 (5); R-307 (7); R-408 (9); R-413 (10); R-414 (11); R-416 (12) · check: a row's status disagrees.
- Now: F-129 · split: keeps "the compiled runtime: sizes at run time" (owner) · parts: "the code generator: template dispatchers and generic arms" (10) to F-136 · defects: R-962 (5); R-1173 (7); R-408 (9); R-414 (11); R-416 (12) · check: a ledger row's status disagrees · refreshed.
- Claims:
  - c1 · property · claim · the compiled runtime: sizes at run time · A size is carried at run time as one descriptor per size value from `RTTIsize.of`, a supertype only of an equal size. → stays
  - c2 · property · claim · the compiled runtime: sizes at run time · A program whose sizes are known at compile time loads, dispatches and runs compiled. → stays
  - c3 · pointer · requirement of c1 · the compiled runtime: sizes at run time · It builds P-41. → stays
  - c4 · property · claim · the compiled runtime: sizes at run time · A size read as a value is a `ZZ32` that the class loader writes in with `FZZ32.make`. → stays
  - c5 · defect · condition of c4 · the compiled runtime: sizes at run time · Beyond 31 bits it is `FZZ32.makeSize`, a `java.lang.Error` that no `catch` sees (R-962; `MethodInstantiater.java`, by reading). → stays; description to R-962
  - c6 · property · condition of c2 · the compiled runtime: sizes at run time · Closures and tasks capture a size as a free static parameter (F-135). → stays
  - c7 · defect · condition of c2 · the compiled runtime: sizes at run time · A size that `reflect` makes from a run-time number runs compiled, read back or dispatched on; a generic declaration called on such a size through the opening of `NatParam` (F-270) dies, since the code generator writes the opened size's name into the template (R-1173). → stays; description to R-1173
  - c8 · tests · evidence of c1, c2, c4 · the compiled runtime: sizes at run time · Gated by `compiler_tests/NatRt*`. → stays
  - c9 · defect · condition of c2 · the compiled runtime: sizes at run time · A `ZZ32Vector` passed to a generic constructor fails at load (R-408). → stays; description to R-408
  - c10 · property (on 2026-11-24 defect) · claim · the code generator: template dispatchers and generic arms · A dispatched overload arm whose static parameter has a concrete generic bound, sized or a type instance, dispatches compiled (`NatBoundDisp`, `TypeBoundDisp`). → moves to F-136
  - c11 · defect · condition of c2 · the compiled runtime: sizes at run time · An object extending two instantiations of one trait, one at a static parameter, passes the checker and dies at load (R-414). → stays; description to R-414
  - c12 · defect · condition of c2 · the compiled runtime: sizes at run time · Walk refuses at load `g(b: Tg[\3\])` beside `g(b: Tg[\4\])`, which the compiled run dispatches (R-416). → stays; description to R-416
  - c13 · pointer · evidence of c1 · the compiled runtime: sizes at run time · Detail in `rung-size-runtime/REPORT.md` sections 1 and 9. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-1.md`, F-129; a claim new at the base names its overlaps in its sentence.
- Checks: a ledger row's status disagrees
- Shape: several subjects. Title: a size is carried as a descriptor, and a program with sizes known at compile time runs compiled, apart from open cases (c1, c2); the body serves it, with a dispatched arm's bound (c10) F-136's.
- Note: c6 points to F-135, which holds the capture, so it stays as a pointer; the old map sent it to F-136. c7 is a property at the base with R-1173's defect (R-307 split on 2026-11-30); c10 is a property (R-413 fixed) and goes to F-136 with its two tests.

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

## F-270, "The compiled checker opens a value of a trait whose `comprises` clause lists a type at a ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-2.md): F-270 · split: keeps "the checker: comprises clauses and closed traits" (owner F-72) · parts: "walk: comprises clauses" (4) to F-29 · out: plan 5; detail 2 · defects: R-307 (6); R-682 (7) · check: cites a thing that is gone.
- Now: F-270 · split: keeps "the checker: comprises clauses and closed traits" (owner F-72) · parts: "walk: comprises clauses" (4) to F-29, copying 9 · defects: R-1173 (6); R-682 (7) · check: cites a thing that is gone · refreshed.
- Claims:
  - c1 · property · claim · the checker: comprises clauses and closed traits · The compiled checker opens a value of a trait whose `comprises` lists a type at a `where`-clause size, giving each `nat` and `int` size a fresh name for the call. → stays
  - c2 · detail · mechanism of c1 · the checker: comprises clauses and closed traits · In `NatParam comprises { N[\n\] } where [\ nat n \]`, a `NatParam` passed for `N[\$n\]` binds `$n` to the fresh size, and the result type carries it. → stays
  - c3 · property · condition of c1 · the checker: comprises clauses and closed traits · An opened size is not known to differ from any size. → stays
  - c4 · property · claim · walk: comprises clauses · Walk's `comprises` check at load reads such a size as any size, and at a call binds the argument's own size. → moves to F-29
  - c5 · plan · requirement of c1 · the checker: comprises clauses and closed traits · This is way 4a of fork 3 of the array design: the checker reads such a size as fixed for the call; P-85 leaves the design's three questions open, and way 4a is the one way built on this ground. → stays
  - c6 · defect · condition of c1 · the checker: comprises clauses and closed traits · The code generator compiles such a trait, and a compiled call that opens its value dies at load, since it writes the opened size's name into the call's classes (R-1173; `XXXNatOpenRun`, `NatOpenRunLink.test`). → stays; description to R-1173
  - c7 · defect · condition of c1 · the checker: comprises clauses and closed traits · The checker refuses `f(x: NatParamT)` beside `f[\nat n\](x: Nt[\n\])` as one parameter type, where walk runs the pair (R-682, contested). → stays; description to R-682
  - c8 · pointer · condition of c1 · the checker: comprises clauses and closed traits · F-251 holds the same opening for a type variable. → stays
  - c9 · tests · evidence of c1, c4 · the checker: comprises clauses and closed traits · Gated by `NatOpenChecker`, and under walk by `NatOpenWalk` and `NatOpenUnlistedExtender`. → stays; copied to F-29
  - c10 · pointer · evidence of c1 · the checker: comprises clauses and closed traits · Detail in `rung-size-expressions/REPORT.md` section 1 and 12. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-2.md`, F-270; a claim new at the base names its overlaps in its sentence.
- Checks: cites a thing that is gone or moved
- Shape: several subjects. Title: the compiled checker opens a value of a trait that comprises a type at a `where`-clause size (c1); the body serves it, with walk's reading (c4) F-29's.
- Note: c5 says which open design question this behaviour builds on (P-85), what it means for a worker, not a plan; c2 is the mechanism.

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

## F-363, "A superscript follows a dotted access and a parenthesised call on both paths"

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-363 · split: keeps "both paths: math items after a primary" (owner) · parts: "the model program: its lines on both paths" (8) to a new entry · out: history 6 · defects: no row named (9).
- Now: F-363 · rewritten in place: "both paths: math items after a primary" (owner) · defects: no row named (9); R-1163 (14) · check: see its claims file · refreshed (was split).
- Claims:
  - c1 · property · claim · both paths: math items after a primary · `p.wq^T`, `B.n^2`, `B.f()^T` and `B.data[5]^2` parse as the operator applied to the whole dotted primary to its left → stays
  - c2 · property · claim · both paths: math items after a primary · `(f(x))^T`, `(f(x))!` and `(a^b)!` run under walk as they do compiled → stays
  - c3 · property · condition of c1 · both paths: math items after a primary · `f(x)^T` and `f(x)^2` stay a static error on both paths, with walk's and the checker's messages → stays
  - c4 · property · mechanism of c1 · both paths: math items after a primary · The parser reads a primary with a dot as the front of the math items that follow it (`Expression.rats:386-400`) → stays
  - c5 · property · condition of c4 · both paths: math items after a primary · So a subscript, a parenthesised item or a tight identifier after a dotted method call parses too, and one test compiles a subscript, `Maker.f()[5]^2` → stays
  - c6 · history · mechanism of c1 · both paths: math items after a primary · The parser builds for a single item the node kind that the parenthesised spelling built, so neither the checker nor the code generator changed → stays
  - c7 · property · mechanism of c2 · both paths: math items after a primary · Walk's postfix branch evaluates an operand in parentheses as one expression (`Evaluator.java:965-970`) → stays
  - c8 · property · requirement of c1 · both paths: math items after a primary · So a model line may write `p.wq^T x` and `(onehot(ks, 5))^T dx` → stays
  - c9 · defect · condition of c1 · both paths: math items after a primary · A selector after a superscript, `B.data^T.v`, is still a syntax error → stays
  - c10 · pointer · condition of c1 · both paths: math items after a primary · A superscript after a subscript that is a math item of its own compiles and runs under walk (F-387, F-398) → stays
  - c11 · property · condition of c1 · both paths: math items after a primary · In `B.data[5]^2` the subscript is part of the dotted primary → stays
  - c12 · tests · evidence of c1, c2, c3, c14 · both paths: math items after a primary · Tests: three walk tests and three compiled tests → stays
  - c13 · pointer · evidence of c1 · both paths: math items after a primary · Detail in `rung-superscript-after/REPORT.md` → stays
  - c14 · defect · claim · both paths: math items after a primary · Without parentheses a postfix operator after an exponentiation applies to the power under walk as compiled, so `n^2!` runs; after a subscripted element, `a[1]^2!`, walk still refuses it, though it compiles (R-1163). → stays; description to R-1163
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-363; a claim new at the base names its overlaps in its sentence.
- Checks: c9 names no row; a writer checks whether the grammar allows a selector after a superscript before it is called a defect.
- Shape: one subject. Title: a superscript follows a dotted access and a parenthesised call on both paths (c1, c2); the body serves it.
- Note: c8, what c1 lets a model line write, serves c1 and stays: this entry gives nothing to "the model program: its lines on both paths". c6's first half (the parser builds the parenthesised spelling's node) is the mechanism a worker needs; its "neither changed" is history for the writer to drop. c14's workaround goes to R-1163.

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

## F-369, "A top-level tuple binding compiles: each name is a top-level variable of its element's ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-369 · split: keeps "both paths: tuple bindings and tuple parameters" (owner) · parts: "the model program: its lines on both paths" (7) to a new entry · out: history 10, 11; detail 8 · defects: R-1011 (6).
- Now: F-369 · rewritten in place: "both paths: tuple bindings and tuple parameters" (owner) · cut: detail 8 · defects: R-1011 (6); R-1029 (10); R-1031 (11) · refreshed (was split).
- Claims:
  - c1 · property · claim · both paths: tuple bindings and tuple parameters · A top-level tuple binding compiles: each name is a top-level variable of its element's type, and the right side is evaluated once, at the first read of any name → stays
  - c2 · property · mechanism of c1 · both paths: tuple bindings and tuple parameters · The checker gives the tuple rebuilt from the checked elements its tuple type, from which each name's thunk reads its own (`Decls.scala:272-277`) → stays
  - c3 · property · condition of c1 · both paths: tuple bindings and tuple parameters · Where only some names declare a type and the right side is no tuple expression of as many elements, the checker checks the right side again against each name's type (`Decls.scala:324-336`) → stays
  - c4 · property · mechanism of c1 · both paths: tuple bindings and tuple parameters · The code generator keeps the right side's value in a hidden class `<Component>$tuple$<first name>` and gives each name its own class, reading its element by the tuple's typed getter; a wildcard binds nothing → stays
  - c5 · property · condition of c1 · both paths: tuple bindings and tuple parameters · Every compiled top-level variable is initialized at its first read, not at load as under walk → stays
  - c6 · defect · condition of c5 · both paths: tuple bindings and tuple parameters · So a binding of wildcards alone never evaluates its right side (R-1011) → stays; description to R-1011
  - c7 · property · requirement of c1 · both paths: tuple bindings and tuple parameters · A model line of this form compiles as written, lines 17 to 19 among them, and a name bound so is typed as a single binding's is → stays
  - c8 · detail · requirement of c7 · both paths: tuple bindings and tuple parameters · `MicroGptFlat.fss:72`, `beta1 m`, is a new checker site against the one library (F-58) → cut
  - c9 · pointer · condition of c1 · both paths: tuple bindings and tuple parameters · Under walk the same right side runs once too: a tuple expression binds each name to its own element, any other right side a temporary at the names' types (F-398). → stays
  - c10 · history · condition of c3 · both paths: tuple bindings and tuple parameters · The checker checks a local tuple binding's declared names beside untyped names in the same way (R-1029, fixed) → stays; description to R-1029
  - c11 · history · condition of c1 · both paths: tuple bindings and tuple parameters · A typed tuple binding over an `if` with tuple branches compiles (R-1031, fixed) → stays; description to R-1031
  - c12 · tests · evidence of c1, c10 · both paths: tuple bindings and tuple parameters · Tests: four compiled tests, and two more for the local binding → stays
  - c13 · pointer · evidence of c1 · both paths: tuple bindings and tuple parameters · Detail in `rung-tuple-binding/REPORT.md` → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-369; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: a top-level tuple binding compiles, each name a top-level variable, the right side evaluated once at the first read (c1); the body serves it.
- Note: c7, what c1 means for the model's lines, stays; this entry gives nothing to "the model program: its lines on both paths". c8, a checker site of the model, is F-58's to hold and is cut. c10 and c11 state present properties with their tests; only their "(row N, fixed)" is history.

## F-374, "A compiled object's `var` field lives in a cell that the object holds, and an atomic ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-374 · split: keeps "the compiled runtime: the cells of mutable variables and var fields" (owner) · parts: "the compiled runtime: transactions and atomic expressions" (7, 8) to F-351 · out: history 4; detail 11 · defects: R-641 (5); R-1043 (8); R-112 (10).
- Now: F-374 · split: keeps "the compiled runtime: the cells of mutable variables and var fields" (owner) · parts: "the compiled runtime: transactions and atomic expressions" (7 with 8) to F-351, copying 12, 13 · defects: R-641 (5); R-322 (7); R-112 (10) · refreshed.
- Claims:
  - c1 · property · claim · the compiled runtime: the cells of mutable variables and var fields · On the compiled path a `var` value parameter or `var` field of an object is a `MutableFValue` cell in a `public final` JVM field, made by the constructor → stays
  - c2 · property · mechanism of c1 · the compiled runtime: the cells of mutable variables and var fields · Each read and write checks `BaseTask.inATransaction()` and goes through the transaction or the cell, by the code of a top-level `var`, and a loop body or function expression in the object's method captures the cell → stays
  - c3 · choice · claim · the compiled runtime: the cells of mutable variables and var fields · The batch's planner chose the cell as a default, and the curator has not decided it → stays
  - c4 · property (on 2026-11-24 history) · requirement of c1 · the compiled runtime: the cells of mutable variables and var fields · So an `atomic` block tracks a `var` field. → stays
  - c5 · defect · requirement of c1 · the compiled runtime: the cells of mutable variables and var fields · Every access of a `var` field pays the transaction check, outside `atomic` too (R-641) → stays; description to R-641
  - c6 · property · condition of c1 · the compiled runtime: the cells of mutable variables and var fields · A field without `var` holds its value and has no check → stays
  - c7 · property · claim · the compiled runtime: transactions and atomic expressions · `atomic e` is compiled by `CodeGen.forAtomicBlock` on the block that holds `e`, with the block's limits (R-322). → moves to F-351; description to R-322
  - c8 · pointer (on 2026-11-24 defect) · condition of c7 · the compiled runtime: transactions and atomic expressions · F-380 gives how a numeral in an atomic expression's value or body converts. → moves to F-351
  - c9 · property · requirement of c1 · the compiled runtime: the cells of mutable variables and var fields · So a change of the transaction's variable code reaches fields with no second edit, and a new kind of nested context must capture a var field's cell as it does a top-level `var`'s → stays
  - c10 · defect · condition of c1 · the compiled runtime: the cells of mutable variables and var fields · A `value` object with a `var` field, which the specification forbids and nothing refuses (R-112), is not strictly equivalent to another built alike: `V(1) === V(1)` is `false` → stays; description to R-112
  - c11 · detail · requirement of c10 · the compiled runtime: the cells of mutable variables and var fields · The one library declares one such object, `Lazy` (`Library/Lazy.fss:18`) → stays
  - c12 · tests · evidence of c1, c2, c7 · the compiled runtime: the cells of mutable variables and var fields · Tests: three compiled tests → stays; copied to F-351
  - c13 · pointer · evidence of c1, c7 · the compiled runtime: the cells of mutable variables and var fields · Detail in `rung-atomic-expr-field/REPORT.md` → stays; copied to F-351
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-374; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: a compiled object's `var` field lives in a cell (c1), and an atomic expression is its body in an atomic block (c7), F-351's subject.
- Note: c4 lost its fixed row at the base and states what the cell means for `atomic`, so it stays. c11 (the one library's `Lazy` is such an object) says where c10 bites; on 2026-11-24 it went "to the report", which the rules no longer allow, and it stays. c8 is a pointer at the base (R-1043 fixed).

## F-377, "The compiled code casts `self` where the checker reads it as a listed type or as the ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-377 · split: keeps "the code generator: casts of self and intersection receivers" (owner) · parts: "the checker: self types and intersections" (7) to F-225 · out: history 3; detail 2 · defects: R-1070 (8); R-307 (9).
- Now: F-377 · rewritten in place: "the code generator: casts of self and intersection receivers" (owner) · defects: R-695, R-991, R-1050, R-1051 (3); R-1070 (8); R-1173 (9) · refreshed (was split).
- Claims:
  - c1 · property · claim · the code generator: casts of self and intersection receivers · `CodeGen.castToTypeBelow` casts a value of self's type (a `TraitSelfType` with a non-empty list) to a declared trait type or type variable strictly below its trait → stays
  - c2 · detail · condition of c1 · the code generator: casts of self and intersection receivers · It casts at a one-argument call's argument (including where the chosen declaration takes `self` at a listed type, F-408), a typed binding, an assignment, a method's returned value, each arm of a conditional or `case`, the conditional's type, and a function expression's or local function's result, also through a typecase whose arms each have self's type → stays
  - c3 · history · evidence of c1 · the code generator: casts of self and intersection receivers · So `den(self)`, `twin(self): S = self` and `mx(self, other: T): T` in the shapes given verify and run (R-991, R-695, R-1050, R-1051, fixed) → stays; description to R-695, R-991, R-1050, R-1051
  - c4 · property · requirement of c1 · the code generator: casts of self and intersection receivers · The one library's `QQ comprises { Ratio }` and `StandardTotalOrder`'s `MIN` and `MAX` need this → stays
  - c5 · property · condition of c1 · the code generator: casts of self and intersection receivers · A conditional or typecase whose arms are pairs holding `self`, `MINMAX`'s shape, verifies and runs with no cast, since the tuple type is a JVM interface and the caller converts → stays
  - c6 · property · condition of c1 · the code generator: casts of self and intersection receivers · A typecase whose arms are all `self` has a one-element union, which is cast → stays
  - c7 · property · condition of c1 · the code generator: casts of self and intersection receivers · Only `self` gets the reading: the checker refuses a variable declared at the trait where a listed type is expected → stays
  - c8 · defect · condition of c1 · the code generator: casts of self and intersection receivers · A typecase with `self` in one arm and another value in the other gets no cast (R-1070) → stays; description to R-1070
  - c9 · defect · condition of c1 · the code generator: casts of self and intersection receivers · A trait that lists a type at a `where`-clause variable gets no cast (R-1173). → stays; description to R-1173
  - c10 · pointer · condition of c1 · the code generator: casts of self and intersection receivers · An assignment from outside an object to its `var` field passes the value at the field's type, `self` cast (F-406) → stays
  - c11 · property · condition of c1 · the code generator: casts of self and intersection receivers · No cast is added where the value's type is a subtype of the declared type by `extends` → stays
  - c12 · choice · claim · the code generator: casts of self and intersection receivers · Two casts are added where the verifier needs none: at a declared trait type strictly below self's trait (a planner's default), and at a `self` arm where the conditional stands at a trait type (a worker's choice beyond the plan); the curator has decided neither → stays
  - c13 · tests · evidence of c1 · the code generator: casts of self and intersection receivers · Tests: ten compiled tests → stays
  - c14 · pointer · evidence of c1 · the code generator: casts of self and intersection receivers · Detail in four reports and a probe → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-377; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: the compiled code casts `self` where the checker reads it as a listed type or the self-type parameter (c1); the body serves it.
- Note: c7's "only `self` gets the reading" limits c1, so the sentence stays and no longer moves to F-225. c2 is where the cast applies, a condition a worker needs; c3 is the cases that now verify and run, its "(rows ..., fixed)" history for the writer to drop.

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

## F-398, "Walk applies a subscript that is a math item with all its indices, and binds a tuple ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-398 · merged into F-369: walk's twin of F-369; its math-item claims go to F-363 · parts: "both paths: math items after a primary" (1) to F-363 · out: detail 2, 4 · defects: R-1105 (9).
- Now: F-398 · merged into F-369: walk's twin of F-369's tuple binding; its math-item claim and that claim's mechanism go to F-363 · parts: "both paths: math items after a primary" (1 with 2) to F-363, copying 10-12 · defects: R-1105 (9) · refreshed.
- Claims:
  - c1 · property · claim · both paths: math items after a primary · Under walk `x[5]^2`, `m[3,7]^2`, `g[3][7]` and `x[5]k` reassociate as on the compiled path (F-387) → moves to F-363
  - c2 · detail · mechanism of c1 · both paths: math items after a primary · `evalAndInvokeMethod`, the one helper of `mathItemApplication`, evaluates every index as `forSubscriptExpr` does (`Evaluator.java:1069-1071`) → moves to F-363
  - c3 · property · claim · both paths: tuple bindings and tuple parameters · A tuple binding at the top level or as a field runs its right side once: a tuple expression of as many elements binds each name to its own element, and any other right side binds a temporary at the names' types, read through the desugarer's `Local` or `Member` reference → moves to F-369
  - c4 · detail · mechanism of c3 · both paths: tuple bindings and tuple parameters · Source lines of `DesugarerVisitor.java` → moves to F-369
  - c5 · pointer · condition of c3 · both paths: tuple bindings and tuple parameters · Walk does as the compiled path does (F-369) → moves to F-369
  - c6 · property · condition of c3 · both paths: tuple bindings and tuple parameters · A numeral converts to its name's declared type, as at a single binding → moves to F-369
  - c7 · property · condition of c3 · both paths: tuple bindings and tuple parameters · Where such a right side does not convert, walk's message names the temporary, not the name → moves to F-369
  - c8 · choice · claim · both paths: tuple bindings and tuple parameters · This message is a worker's choice, not a decision of the curator → moves to F-369
  - c9 · defect · condition of c3 · both paths: tuple bindings and tuple parameters · An array literal inside a right side that is not a tuple expression, bound at an array type, is not built and stops at load (R-1105) → moves to F-369; description to R-1105
  - c10 · property · requirement of c1, c3 · both paths: tuple bindings and tuple parameters · So a program for both paths writes these forms unparenthesised, and binds a call's tuple to names directly → moves to F-369; copied to F-363
  - c11 · tests · evidence of c1, c3 · both paths: tuple bindings and tuple parameters · Tests: four walk tests → moves to F-369; copied to F-363
  - c12 · pointer · evidence of c1, c3 · both paths: tuple bindings and tuple parameters · Detail in `rung-walk-subscript-tuple-binding/REPORT.md` → moves to F-369; copied to F-363
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-398; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: walk applies a subscript that is a math item with all its indices (c1), and binds a tuple binding's names from one run of its right side (c3).
- Note: c2, the mechanism of c1, now goes with it to F-363; on 2026-11-24 it was "out".

## F-399, "The dispatch method of a trait's or an object's functional method reads each argument at ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-399 · rewritten in place: "the code generator: the classes of traits and objects" (owner F-372) · out: detail 3 · defects: R-724 (5); R-594 (6).
- Now: F-399 · rewritten in place: "the code generator: the classes of traits and objects" (owner F-372) · cut: detail 3 · defects: R-724 (5); R-594 (6) · refreshed.
- Claims:
  - c1 · property · claim · the code generator: the classes of traits and objects · The dispatch method of a trait's or object's functional method is an instance method of the receiver's class, with self in local 0 and the other arguments after it in their order → stays
  - c2 · property · mechanism of c1 · the code generator: the classes of traits and objects · `OverloadSet.argumentLocal`, overridden in `ForTraitOrObject`, gives an argument before self's place the local after its own place, for type tests and casts alike → stays
  - c3 · detail · evidence of c2 · the code generator: the classes of traits and objects · Line numbers in `OverloadSet.java` → cut
  - c4 · property · condition of c1 · the code generator: the classes of traits and objects · A call reaches the dispatch method where the declaration that the top-level dispatch chooses has a more specific one below it in the type; a declaration with none below is called at its exact signature → stays
  - c5 · defect · condition of c4 · the code generator: the classes of traits and objects · It does not reach a generic functional method overloaded beside a plain one, on which the code generator stops first (R-724) → stays; description to R-724
  - c6 · defect · condition of c4 · the code generator: the classes of traits and objects · Nor a generic functional method with self not first, which dies elsewhere (R-594) → stays; description to R-594
  - c7 · property · requirement of c1 · the code generator: the classes of traits and objects · So an object or trait may overload an inherited functional method with self anywhere → stays
  - c8 · tests · evidence of c1 · the code generator: the classes of traits and objects · Tests: four compiled tests → stays
  - c9 · pointer · evidence of c1 · the code generator: the classes of traits and objects · Detail in `rung-self-not-first-dispatch/REPORT.md` → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-399; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: a functional method's dispatch method reads each argument at its own local, wherever self stands (c1, c2); the body serves it.
- Note: c3 holds only line numbers in a file whose method c2 names; it is cut.

## F-401, "An exit out of an `atomic` block commits the block's transaction and keeps its writes, on ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-401 · rewritten in place: "the compiled runtime: transactions and atomic expressions" (owner F-351) · out: detail 2 · defects: R-1041 (5); R-1110, R-1111 (6).
- Now: F-401 · rewritten in place: "the compiled runtime: transactions and atomic expressions" (owner F-351) · defects: R-1041 (5) · refreshed.
- Claims:
  - c1 · property · claim · the compiled runtime: transactions and atomic expressions · An exit out of an `atomic` block commits the block's transaction and keeps its writes, on both paths → stays
  - c2 · detail · mechanism of c1 · the compiled runtime: transactions and atomic expressions · Compiled, `BaseTask.leaveTransaction` commits on a `LabelExit` as `endTransaction` does; walk's `FortressTaskRunner.doItOnce` commits on a `LabelException` as at a normal end (with lines) → stays
  - c3 · property · condition of c1 · the compiled runtime: transactions and atomic expressions · A commit that fails runs the block again, and an exception other than an exit still discards the writes → stays
  - c4 · property · condition of c1 · the compiled runtime: transactions and atomic expressions · A nested block's commit hands its writes to the outer one, whose commit on the same exit stores them → stays
  - c5 · defect · condition of c1 · the compiled runtime: transactions and atomic expressions · Neither path tells an exit to an enclosing label from one to a completed label block, so such a late exit also commits the atomic blocks it passes (R-1041) → stays; description to R-1041
  - c6 · property (on 2026-11-24 defect) · claim · the compiled runtime: transactions and atomic expressions · Under walk a `tryatomic` block that no `atomic` block encloses runs the same `doItOnce` and passes an exit and a Fortress exception out as they are, so the exit reaches its label with the writes kept and a `catch` takes the exception with them discarded. → stays
  - c7 · property · requirement of c1 · the compiled runtime: transactions and atomic expressions · So a program may exit out of an atomic block (`atomic.tex:59-63`) → stays
  - c8 · tests · evidence of c1, c6 · the compiled runtime: transactions and atomic expressions · Tests: two for the exit on each path, two for `tryatomic` under walk. → stays
  - c9 · pointer · evidence of c1, c6 · the compiled runtime: transactions and atomic expressions · Detail in `rung-exit-out-of-atomic/REPORT.md` → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-401; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: an exit out of an `atomic` block commits its transaction and keeps its writes, on both paths (c1); the body serves it.
- Note: c6 is a property at the base (R-1110 and R-1111 fixed). c2 names the two handlers, the route a worker needs.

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

## F-405, "Walk runs the generic dotted methods of one name that a trait or an object declares ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-405 · rewritten in place: "walk: the load check of a generic beside a plain declaration" (owner F-252) · defects: R-1134 (4); R-1133 (6); R-780 (7); R-1139 (8); R-1126 (11); R-744 (12); R-1123 (13).
- Now: F-405 · stays as it is: "walk: the load check of a generic beside a plain declaration" (owner F-252) · defects: R-1134 (4); R-1133 (6); R-780 (7); R-1139 (8); R-1126 (11); R-744 (12); R-1123 (13) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · walk: the load check of a generic beside a plain declaration · Walk runs the generic dotted methods of one name that a trait or object declares together, each as its instance at symbolic static arguments → stays
  - c2 · property · mechanism of c1 · walk: the load check of a generic beside a plain declaration · An object takes each generic method of a name with one symbolic instantiation per name and, per static parameter, kind and bounds, compared by position, not name (`Constructor.genericKey`) → stays
  - c3 · property · requirement of c2 · walk: the load check of a generic beside a plain declaration · So an object's redeclaration of a trait's generic method at the same bounds under other names hides it, and two that differ in bounds are overloads → stays
  - c4 · defect · condition of c3 · walk: the load check of a generic beside a plain declaration · Except bounds that differ only in the api of a type of one simple name (R-1134) → stays; description to R-1134
  - c5 · property · claim · walk: the load check of a generic beside a plain declaration · At load walk reads two such instances on their declared domains where one lies inside the other → stays
  - c6 · defect · condition of c5 · walk: the load check of a generic beside a plain declaration · A set whose overlap only a third covers is refused (R-1133) → stays; description to R-1133
  - c7 · defect · condition of c5 · walk: the load check of a generic beside a plain declaration · A nested pair of a generic trait's generic functional methods is refused when an extending object's first instance is made (R-780) → stays; description to R-780
  - c8 · defect · condition of c5 · walk: the load check of a generic beside a plain declaration · An object that inherits two such methods of one name from two traits, neither more specific, with no declaration at their meet, loads and runs, where the Meet Rule refuses the set (R-1139) → stays; description to R-1139
  - c9 · property · claim · walk: the load check of a generic beside a plain declaration · A call that writes no static argument infers them and dispatches among the instances, the inner declared domain first → stays
  - c10 · property · claim · walk: the load check of a generic beside a plain declaration · A call that writes static arguments instantiates each generic method that takes them by number and kinds, and chooses among those instances by the arguments, as a top-level generic call does → stays
  - c11 · defect · condition of c9 · walk: the load check of a generic beside a plain declaration · A call on a receiver assumed at the trait stops (R-1126) → stays; description to R-1126
  - c12 · defect · condition of c10 · walk: the load check of a generic beside a plain declaration · Where a plain method shares the name with a generic one, a call that writes static arguments stops (R-744) → stays; description to R-744
  - c13 · defect · condition of c9 · walk: the load check of a generic beside a plain declaration · Of two generic functional methods of one name and one number of parameters, the second is never chosen (R-1123) → stays; description to R-1123
  - c14 · tests · evidence of c1, c5, c9, c10 · walk: the load check of a generic beside a plain declaration · Tests: four walk tests, and `XXXGenericMethodBoundsInheritedNoMeetWalk.fss`, which asserts the refusal of R-1139's set that walk misses. → stays
  - c15 · pointer · evidence of c1 · walk: the load check of a generic beside a plain declaration · Detail in two reports → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-405; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: walk runs the generic dotted methods of one name, each as its instance at symbolic static arguments (c1); the body gives its rules and its open defects as bare verdicts.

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

## F-414, "The compiled path loads an object whose `extends` clause names one trait twice, and runs ..."

- Base: new since 2026-11-24.
- Now: F-414 · split: keeps "the code generator: the classes of traits and objects" (owner F-372) · parts: "the compiled runtime: the cells of mutable variables and var fields" (3) to F-117, copying 4, 5 · new since 2026-11-24.
- Claims:
  - c1 · property · claim · the code generator: the classes of traits and objects · The compiled path loads an object whose `extends` clause names one trait twice, as `object Twice extends { Tr, Tr }`, as a `Tr`. → stays
  - c2 · property · mechanism of c1 · the code generator: the classes of traits and objects · The code generator drops a repeated name of the clause and keeps the first in its place. → stays
  - c3 · property · claim · the compiled runtime: the cells of mutable variables and var fields · The compiled path runs a local `var` of a tuple type: `var m: (Wide, ZZ32)` holds an assigned tuple and reads it back. → moves to F-117
  - c4 · tests · evidence of c1, c3 · the code generator: the classes of traits and objects · Tests: `DuplicateExtendsEntry`, `TupleLocalVarCompiled`. → stays; copied to F-117
  - c5 · pointer · evidence of c1, c3 · the code generator: the classes of traits and objects · Detail in `rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why". → stays; copied to F-117
- Overlap:
  - c1: none found (searched "twice", `DuplicateExtends`, "repeated name"). c3: F-117 (a compiled mutable variable's cell holds `Any`, so an arrow-typed variable runs; the tuple type is the same cell). Searched `TupleLocalVar`, "local `var`".
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the compiled path loads an object whose `extends` names one trait twice (c1), and runs a local `var` of a tuple type (c3).
- Note: the two claims share only the rung that fixed them. c3 goes to F-117, the entry of the same subject that states the cell's type, rather than the subject's owner F-374, which holds `var` fields.

## F-416, "The front end accepts a `dim` without its `default` clause and an object expression's own ..."

- Base: new since 2026-11-24.
- Now: F-416 · split: keeps "both paths: an object expression's own members" (owner) · parts: "the checker: declarations that neither path builds" (1 with 2) to F-182, copying 9, 10; "walk: refusals at load of ill-formed declarations" (7) to F-419, copying 9, 10; "the tools: the build and the caches" (8) to F-100, copying 9, 10 · defects: R-26 (2) · new since 2026-11-24.
- Claims:
  - c1 · property · claim · the checker: declarations that neither path builds · The front end accepts a `dim` without its `default` clause: `dim Length` gives the declaration no default unit. → moves to F-182
  - c2 · defect · condition of c1 · the checker: declarations that neither path builds · The compiled checker refuses any `dim` (R-26). → moves to F-182; description to R-26
  - c3 · property · claim · both paths: an object expression's own members · An object expression's getter at the end of a `do` block is checked as the object's getter, not as a local function, and its fields are its own names, not top-level ones. → stays
  - c4 · property · claim · both paths: an object expression's own members · The members that an object declaration holds after a method whose body is an object expression are checked as the object's. → stays
  - c5 · property · claim · both paths: an object expression's own members · An object expression in a trait's method may declare a `var` field, as an object may. → stays
  - c6 · property · claim · both paths: an object expression's own members · A local function after a nested block is checked as a local function, so `private f()` there is refused, as before any nested block. → stays
  - c7 · property · claim · walk: refusals at load of ill-formed declarations · Under walk `x APPROX y` with no `APPROX` declared is refused at load, as the compiled path refuses it statically: 'Operator APPROX is not defined.' → moves to F-419
  - c8 · property · claim · the tools: the build and the caches · `RatsUtil.getTempDir` deletes its `fortress<random>rats` folder by a shutdown hook, so only a JVM killed without its hooks, as by `timeout -k`, leaves one. → moves to F-100
  - c9 · tests · evidence of c1, c3, c4, c5, c6, c7, c8 · both paths: an object expression's own members · Eight tests, each part's own: `DimWithoutDefaultWalk`; the four object-expression tests and `XXXLocalFnModifierAfterNestedBlock`; `UndeclaredChainOperatorWalk`; `RatsTempDirJUTest`. → stays; copied to F-182, F-419, F-100
  - c10 · pointer · evidence of c1, c3, c7, c8 · both paths: an object expression's own members · Detail in `rung-front-end-build/REPORT.md`, "What changed and why, row by row", and its `SKEPTIC.md` for the `inTrait` save and the `forBlock` test. → stays; copied to F-182, F-419, F-100
- Overlap:
  - c1, c2: F-282 (c13: two `dim` static arguments never match, R-26), F-182 (declarations neither path builds). Searched `dim`, "R-26". c3 to c6: none found (searched "object expression", `inTrait`, "nested block"); F-320 holds local functions on the compiled path. c7: F-403 (c10, its pointer here). Searched `APPROX`. c8: none found (searched `getTempDir`, "rats").
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: four repairs of one rung: a `dim` without its default (c1), an object expression's own members (c3 to c6), an undeclared operator in a chain under walk (c7), the parser folder at exit (c8).
- Note: the four claims share only the rung that made them. The entry keeps the object expressions' scope, its largest part, as a new subject; the others go to their subjects' owners, each with its own test.

## F-417, "Under walk a typecase tuple pattern binds by position"

- Base: new since 2026-11-24.
- Now: F-417 · rewritten in place: "both paths: typecase and its bound names" (owner F-382) · defects: R-1164 (3) · new since 2026-11-24.
- Claims:
  - c1 · property · claim · both paths: typecase and its bound names · Under walk, where a `typecase` clause's pattern is a tuple of two or more bindings and the value a tuple, each plain name binds its own element, as compiled (F-384), a type pattern binds no name and a nested pattern binds inside its element; elsewhere a single name takes the whole value. → stays
  - c2 · property · requirement of c1 · both paths: typecase and its bound names · So `(s: String, ZZ32) => s` gives the string and `(first, ZZ32) => first` gives `"s"` for `("s", 3)`. → stays
  - c3 · defect · condition of c1 · both paths: typecase and its bound names · Two `_` names in one pattern still stop, 'Redefinition of Var/value _' (R-1164). → stays; description to R-1164
  - c4 · detail · mechanism of c1 · both paths: typecase and its bound names · Source: `Evaluator.java`, `forTypecase`, `bindByPosition`, `bindNested`. → stays
  - c5 · tests · evidence of c1 · both paths: typecase and its bound names · Tests: `TypecaseTypeOnlyElementWalk.fss`, `TypecaseTupleArmMixedBinderWalk.fss`. → stays
  - c6 · pointer · evidence of c1 · both paths: typecase and its bound names · Detail in `rung-walk-evaluator-small-defects/REPORT.md`. → stays
- Overlap:
  - c1: F-384 (the compiled path binds a tuple pattern's names), F-382 (only an element of a tuple of names still binds). Searched "tuple pattern", `bindByPosition`, "tuple of names". c3: none found (searched "R-1164").
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: under walk a typecase tuple pattern binds by position (c1); the body serves it.

## F-419, "Walk refuses a cyclic type hierarchy at load"

- Base: new since 2026-11-24.
- Now: F-419 · stays as it is: "walk: refusals at load of ill-formed declarations" (owner) · new since 2026-11-24.
- Claims:
  - c1 · property · claim · walk: refusals at load of ill-formed declarations · Walk refuses a cyclic type hierarchy at load: two traits that extend each other, two generic traits that extend each other's instances, or a trait that extends its own instance stop with the checker's message, once an instance's supertypes are computed. → stays
  - c2 · detail · mechanism of c1 · walk: refusals at load of ill-formed declarations · Source: `FTraitOrObject.java`, `visitTrait`. → stays
  - c3 · property · condition of c1 · walk: refusals at load of ill-formed declarations · A generic pair that no object instantiates still loads. → stays
  - c4 · tests · evidence of c1 · walk: refusals at load of ill-formed declarations · Three walk tests, from `CyclicTraitHierarchyWalk.fss` to `CyclicSelfInstanceTraitHierarchyWalk.fss`. → stays
  - c5 · pointer · evidence of c1 · walk: refusals at load of ill-formed declarations · Detail in `rung-walk-load-coercion-spawn/REPORT.md`. → stays
- Overlap:
  - c1: none found (searched "Cyclic type hierarchy", "cyclic", `visitTrait`).
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: walk refuses a cyclic type hierarchy at load (c1); the body serves it.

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
