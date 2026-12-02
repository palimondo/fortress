<!-- The claims of the 6 FACTS entries of the sections "The specification and the repository's lineage" and "The territory map" that the sorting map's refresh of 2026-12-02 read again (changed or added since 2026-11-24, F-175, and the seven that the map kept whole across subjects), each with its kind, its role, its subject and its fate, in the form of the claims files of 2026-11-24 (`brief-claims.md`) with the body characterization taken in; written at base 274357bd3, judging each claim by the re-sort's rules of 2026-12-01. -->

# Claims refreshed: the sections "The specification and the repository's lineage" and "The territory map"

Conventions. Each claim is `cN · kind · role · subject · sentence → fate`. The kind is the claims files' (property, defect, history, plan, choice, detail, tests, pointer), the claim's kind at the base; where it was another on 2026-11-24, both are given. The role is the job the sentence does for its entry, one of the experiment's six parts of an entry body: claim, condition, mechanism, requirement (what the claim means for the work), evidence or history; a role other than claim names the claim it serves ("of c1"). The fate: stays; moves to F-n (a head claim with the claims that serve it, or a merge); is copied to F-n as well; is cut (the reader does not need it; the history keeps it); or is gone at the base. A defect keeps its bare verdict with its row's number, and its description goes to the row ("R-n"). A claim kept word for word from 2026-11-24 keeps its number and its sentence; a claim new at the base takes the next number. "Overlap" gives the search for each new claim; for the claims kept from 2026-11-24 the overlap of the claims file of that day stands. Ledger rows are cited `R-N`.

## F-163, "Of the two copies of the specification, `Specification/` is the one to search and change ..."

- Base: unchanged since 2026-11-24; one of the seven that the map kept whole across subjects. On 2026-11-24 (claims-spec.md): F-163 · not about the tree: the skill's `references/specification.md` says how to cite each copy · out: detail 4.
- Now: F-163 · stays as it is: "the specification: its two copies and Appendix I" (owner) · refreshed (was not about the tree).
- Claims:
  - c1 · property · requirement of c2 · the specification: its two copies and Appendix I · Of the two copies, `Specification/` is the one to search and change → stays
  - c2 · property · claim · the specification: its two copies and Appendix I · `Specification-1.0-frozen/` is byte for byte the Working Draft of 2011-02-02, shown by a `git diff --quiet` of two commits → stays
  - c3 · property · claim · the specification: its two copies and Appendix I · Only the frozen copy's `fortress.1.0.pdf` is the 1.0 text → stays
  - c4 · detail · evidence of c2 · the specification: its two copies and Appendix I · `2f8b4331a` is the team's last commit of the draft → stays
  - c5 · property · condition of c1 · the specification: its two copies and Appendix I · In the frozen copy Appendix I is a stub that the team left; in `Specification/` it holds the revival's changes (P-96) → stays
  - c6 · property · condition of c1 · the specification: its two copies and Appendix I · `Specification/fortress.pdf` is a draft build, so the team's `\note` boxes print → stays
  - c7 · pointer · condition of c1 · the specification: its two copies and Appendix I · A third text, the team's unfinished restart, is later on some topics (F-166) → stays
  - c8 · pointer · requirement of c1 · the specification: its two copies and Appendix I · The skill's `references/specification.md` says how to cite and change each copy → stays
  - c9 · pointer · evidence of c2 · the specification: its two copies and Appendix I · Detail in `reviews/spec-change-form.md` sections 5 and 7 → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-spec.md`, F-163; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: which copy of the specification to search and change, and what each copy is (c1 to c3); every body claim serves it.
- Verdict on the seven: kept whole, and about the tree. The claims put under other labels serve the opening: Appendix I (c5) is what differs between the two copies, the draft build (c6) is a property of one of them, and the restart (c7) is a pointer to F-166 on which text governs. c2, c3, c5 and c6 are properties of the tree's two copies, shown by a command (c2's `git diff --quiet`, with c4's commit as its evidence); c1 is what they mean for the work, and the skill's citing rule (c8) builds on them. On 2026-11-24 the map called the entry "not about the tree".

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

## F-175, "The specification reads a `comprises` clause at the level of values in every passage"

- Base: changed since 2026-11-24. On 2026-11-24 (claims-spec.md): F-175 · merged into F-171: the same value-level reading as F-171 · defects: R-487 (5); R-546 (6); R-547 (7) · check: a row's status disagrees.
- Now: F-175 · merged into F-171: the same value-level reading as F-171; Appendix I's three departures go with it as bare verdicts · cut: defect 7 · defects: R-487 (5); R-546 (6) · check: a ledger row's status disagrees · check: see its claims file · refreshed.
- Claims:
  - c1 · property · claim · the specification: comprises clauses · The specification reads a `comprises` clause at the level of values in every passage → moves to F-171
  - c2 · pointer · requirement of c1 · the specification: comprises clauses · It builds P-60; Appendix I's entry "Traits with comprises clauses read at the level of values" records the change → moves to F-171
  - c3 · property · condition of c1 · the specification: comprises clauses · A call whose argument's static type stands between two closed traits runs the declaration that covers its value → moves to F-171
  - c4 · property · condition of c3 · the specification: comprises clauses · Where its declarations have no static parameters, its type is the intersection of its most specific declarations' return types → moves to F-171
  - c5 · defect · condition of c1 · the specification: comprises clauses · The checker checks a `comprises` clause at the closed trait's immediate subtypes only (R-487) → moves to F-171; description to R-487
  - c6 · defect · condition of c1 · the specification: comprises clauses · The checker refuses the Meet Rule's example for closed traits when its declarations have static parameters (R-546) → moves to F-171; description to R-546
  - c7 · defect · condition of c1 · the specification: comprises clauses · The checker's verdict on an overload set can depend on the components compiled before it in the same JVM (R-547) → cut; description to R-547
  - c8 · pointer · evidence of c1 · the specification: comprises clauses · Detail: lines of `changes.tex`, and `rung-spec-overloading/decision-record.md` sections 8 and 9 → moves to F-171
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-spec.md`, F-175; a claim new at the base names its overlaps in its sentence.
- Checks: a ledger row's status disagrees; c7 is false today: R-547 is FIXED (`ec01be9f5`), as the plan's list of 2026-11-30 found. F-175 is corrected tonight apart from this map; the writer of its chunk reads the corrected entry, and its merge into F-171 stands.
- Shape: one subject. Title: the specification reads a `comprises` clause at the level of values in every passage (c1); the body serves it.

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

## F-180, "`import java` is wired on walk through `ForeignComponentWrapper` and `ClosureMaker`, but ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-arrays.md): F-180 · split: keeps "walk: import java" (owner) · parts: "the checker: the types of native helpers" (3) to F-321; "both paths: exceptions that native helpers raise" (6, 7) to F-336 · out: history 2; detail 9 · defects: no row named (1); R-845 (4) · check: cites a thing that is gone.
- Now: F-180 · rewritten in place: "walk: import java" (owner) · cut: detail 9; property 6 · defects: no row named (1); R-845 (4) · check: cites a thing that is gone · check: see its claims file · refreshed (was split).
- Claims:
  - c1 · defect · claim · walk: import java · `import java` is wired on walk through `ForeignComponentWrapper` and `ClosureMaker`, but four gaps stop it and no test uses it. → stays
  - c2 · history · evidence of c1 · walk: import java · In a probe, six Java patches closed the five gaps of the tree then, and a component with two `import java` declarations printed on walk what the compiled path prints. → stays
  - c3 · property · condition of c1 · walk: import java · Gap 1 is closed: in walk's world `NamingCzar.fortressTypeForForeignJavaType` reads a Java type as the one library's (F-298). → stays
  - c4 · defect · condition of c1 · walk: import java · So a component with one such import now stops at gap 3, 'Non-top-level reference to imported …' (R-845). → stays; description to R-845
  - c5 · pointer · requirement of c1 · walk: import java · P-58 chose another way, a `builtinPrimitive` string naming a static helper; its compiled half is built (F-298), and so is walk's (F-299). → stays
  - c6 · property · condition of c7 · both paths: exceptions that native helpers raise · A helper raises a Fortress exception by naming a class of the compiled prelude, which walk has no class for. → cut
  - c7 · property · condition of c1 · walk: import java · Walk's `builtinPrimitive` loader translates the raise (F-299), but through a written `import java` walk ends with a `FortressImplementationError` unless the probe's gap-5 patch is applied. → stays
  - c8 · property · condition of c1 · walk: import java · By reading, a helper whose parameters or results are compiled-path classes, such as `FZZ32Vector`, cannot take walk's values. → stays
  - c9 · detail · evidence of c8 · walk: import java · The probe's closure converts only Java numbers, booleans, strings and `BigInteger`, and the helpers had 50 such parameters or results by one `javap` read. → cut
  - c10 · pointer · condition of c8 · walk: import java · Walk's loader refuses at load a binding whose declared type no Java type carries (F-299). → stays
  - c11 · pointer · evidence of c1 · walk: import java · Detail in `perf-probes/prelude/natives-shape.md`, `natives-binding-probe.md`, `rung-natives-compiled/SKEPTIC.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-arrays.md`, F-180; a claim new at the base names its overlaps in its sentence.
- Checks: cites a thing that is gone or moved; c6 may be stale: F-336 says a helper passes the exception's simple name, which `LibraryNames` maps to the library in use, where c6 has it name a class of the compiled prelude. Cut here; F-336 holds the subject.
- Shape: one subject. Title: `import java` is wired on walk, but four gaps stop it and no test uses it (c1); the body serves it.
- Note: c3 (gap 1 closed) and c7 (gap 5 under a written `import java`) are the state of c1's gaps, so they stay and no longer move to F-321 and F-336. c2, the probe that closed the five gaps, is the evidence of what c1's gaps are and where the patches are. c9's count of 50 was read before a deletion and is cut.

## F-181, "The code generator compiles a function, method, object or trait declaration that carries ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-arrays.md): F-181 · split: keeps "the code generator: where clauses and contracts in a header" (owner) · parts: "the checker: where clauses and conditional extension" (3) to F-250; "the code generator: local functions" (9) to F-320 · defects: R-701 (2); R-781 (4); no row named (8); R-307 (11); R-867 (13).
- Now: F-181 · split: keeps "the code generator: where clauses and contracts in a header" (owner) · parts: "the code generator: what it refuses against the one library" (8) to F-34 · cut: property 9 · defects: R-701 (2); R-781 (4); R-774 (5); R-50 (8); R-1173 (11); R-812 (12); R-867 (13) · refreshed.
- Claims:
  - c1 · property · claim · the code generator: where clauses and contracts in a header · The code generator compiles a declaration that carries a `where` clause in its own header, emitting nothing for the clause. → stays
  - c2 · defect · claim · the code generator: where clauses and contracts in a header · It refuses every function or method with a contract (R-701). → stays; description to R-701
  - c3 · property · mechanism of c1 · the code generator: where clauses and contracts in a header · The clause's constraints are the checker's. → stays
  - c4 · defect · condition of c2 · the code generator: where clauses and contracts in a header · A trait's or object's contract is dropped by the disambiguator (R-781). → stays; description to R-781
  - c5 · pointer · condition of c1 · the code generator: where clauses and contracts in a header · F-255 says how each path reads a `where` clause on an `extends` entry (R-774). → stays; description to R-774
  - c6 · property · condition of c2 · the code generator: where clauses and contracts in a header · Walk checks a function's `requires` clause and raises `CallerViolation`. → stays
  - c7 · pointer · condition of c2 · the code generator: where clauses and contracts in a header · The skill's `compiler.md` gives the refusals and the constructs with no case. → stays
  - c8 · defect · claim · the code generator: what it refuses against the one library · An array comprehension has no case either. → moves to F-34; description to R-50
  - c9 · property · claim · the code generator: local functions · A local function compiles as a closure, except in the forms F-320 names. → cut
  - c10 · property · claim · the code generator: where clauses and contracts in a header · A trait whose `comprises` lists a type at a `where`-clause size compiles. → stays
  - c11 · defect · condition of c10 · the code generator: where clauses and contracts in a header · A call that opens its value to the size dies at load (R-1173). → stays; description to R-1173
  - c12 · property · condition of c10 · the code generator: where clauses and contracts in a header · Where a listed generic type gives a member's body, the member compiles (R-812, fixed; F-384). → stays; description to R-812
  - c13 · defect · condition of c1 · the code generator: where clauses and contracts in a header · A function's own clause that introduces a `where`-clause variable compiles, and the call dies with `NoClassDefFoundError` (R-867). → stays; description to R-867
  - c14 · tests · evidence of c1, c2, c10, c13 · the code generator: where clauses and contracts in a header · Five `WhereBound*`/`ComprisesWhere*` tests and three `XXX` tests or pairs. → stays
  - c15 · pointer · evidence of c1 · the code generator: where clauses and contracts in a header · Detail in `rung-codegen-where/REPORT.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-arrays.md`, F-181; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the code generator compiles a declaration with a `where` clause in its header and refuses every contract (c1, c2); the body serves it, with an array comprehension (c8) F-34's.
- Note: c3 (the clause's constraints are the checker's) is why the code generator emits nothing, so it stays and no longer moves to F-250. c9 points to F-320, which holds local functions, and is cut. c8 named no row on 2026-11-24; R-50 holds array comprehensions under walk, and the code generator's lack of a case is F-34's subject: a writer checks whether R-50 covers the compiled path.
