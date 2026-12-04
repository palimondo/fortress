<!-- The plan of the re-sort's round-2 chunk "r2-whose" (9 entries of FACTS, from the map's chunks "comprises", "classes" and "overloading"): the entries whose few words of whose a decision is round 1 cut, or wrote as a worker's choice where a batch plan's default stands, held or landed, with their parts that cross chunks as they stand after the night's landings, by hand, then the sorting map's lines by map-lines.py; the clarity workflow's re-sort mode reads it, with findings.md beside it. -->

# The plan of the chunk "r2-whose"

Round 2 of the re-sort of FACTS. Its entries come from three chunks of the sorting map (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), each run in `explorations/coordinator/overnight-2026-12-04/runs/chunks/<chunk>/`: comprises, landed at `54fa1d2e2`; classes, landed at `78012a770`; overloading, landed at `9d1a7992c` with F-277 and F-375 held (`overnight-2026-12-04/tests/overloading/gate.md`; `judge/FJ-overloading.md`). They share one fault: the few words beside a mark or a pointer that say whose a decision is, which `judge/R07-pilot-2.md` (section 3, item 1; section 6, rule 5) proved to be what a reader's decision turns on. `findings.md` beside this file gives, for each entry, the sentence at issue, the right reading and its ground.

## The entries

- **Held at round 1; each keeps its line as on `main`:** F-372 and F-406 (classes; `tests/classes/gate.md`, "The holds"; `judge/FJ-classes.md`); F-277 and F-375 (overloading; `tests/overloading/gate.md`, "The holds"). Round 1's text of each is in `runs/chunks/<chunk>/proposals.apply`, its placement of each claim in `proposals.md`, and its checks in `check.md` and `judgement.md` there. Each is one phrase from release, by its ruling.
- **Landed at round 1:** F-62, F-225 and F-377 (comprises), F-391 (classes), F-75 (overloading). Each line on `main` is round 1's text, its claims placed as that chunk's `proposals.md` says. Only the sentence that `findings.md` names is at issue.

## Changed since the map's base, `274357bd3`, by more than row citations

- F-62 (F-121 merged into it), F-225 and F-377: rewritten by comprises' round 1 (`54fa1d2e2`).
- F-391: rewritten by classes' round 1 (`78012a770`); it holds F-352's claim 8 (the trait table's search stays), against the map's F-372.
- F-406: classes' step 7 cut its claim 7 from the held line (`78012a770`); F-225 states it.
- F-75: rewritten by overloading's round 1 (`9d1a7992c`).
- F-277 and F-375 stand at their old lines; overloading's step 7 changed no word of them (`tests/overloading/apply.sh`).
- F-372, F-277 and F-375: row citations only.

## Receivers: entries outside the chunk that take a claim from it

- None. The cuts that the night's step 7 owed from these entries are done: F-406's claim 7 into F-225, and F-352 retired at runtime's landing (`eaa08de31`), its claim 8 in F-391.

## Givers: entries outside the chunk that send a claim to it

- F-379 (chunk integers, landed) keeps its load-check sentence for F-375, the overloading chunk's home for it: "Walk's load check reads pairs over the five as over objects: a valid generic-beside-plain pair at `ZZ64` loads, and so do two kinds of invalid pair: a plain declaration with no written return type beside a generic one (R-1044), and two plain lists whose more specific one returns a type not below the other's, against the Subtype Rule, such as `f(x: Number): ZZ32` beside `f(x: ZZ64): String` (R-697)." Round 1's F-375 states it ("so `f(x: Number): ZZ32` beside `f(x: ZZ64): String` loads, against the Subtype Rule (R-697)"); F-379 keeps it, since F-375 was held at overloading's landing, until F-375 lands here, and this chunk's applier then cuts it from F-379 by these words (`tests/overloading/apply.sh`, step 7, has the cut, gated on F-375's words).

## The judges' lines for these entries

- `judge/FJ-classes.md`, section 4: "The next run of F-372: the new line with 'the batch plan's defaults (forks M1 and M2), which the curator has not decided (review-queue item 559)' in place of 'are a worker's choice (...)'. Of F-406: the new line with '; the curator has decided neither' restored." "A later pass: F-391's 'a worker's choice' to 'the batch plan's default (fork R1)'."
- `tests/overloading/gate.md`, gate 1: F-75's new line dropped "and the curator has not decided it" beside the width's choice, applied since scenario 19 showed its readers unaffected (R07's item 5 excepts such an entry from a hold; its rule 5 is the form).
- `tests/overloading/gate.md`, "The holds", and `judge/FJ-overloading.md`: F-277's release, "a batch's choice at a default, which the curator has not decided (F-225)"; F-375's, the choices' sentence ending "the curator has decided none of them".
- `judge/FJ-comprises.md`, section 1: the removal of F-121's claim 7 (the open question of making the team's clause live, "whose default leaves it") stood, and a pointer from F-62 to review-queue item 284 is not endorsed, since item 284 cites F-62 and the pointer would run both ways. That ruling came before R07's rule 5.
- `runs/chunks/comprises/judgement.md`, "For the chunks that follow": F-225's claim 12 is F-385's (chunk sizes), which holds it.

## The sorting map's lines for these entries

Data from the sorting map, ../../sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-62
- The map's line: F-62 · split: keeps "the checker: comprises clauses and closed traits" (owner F-72) · parts: "walk: comprises clauses" (4) to F-29 · defects: R-595, R-596 (3); R-407 (4) · refreshed (was rewritten).
- Shape: several subjects. Disposition: split.
- Subjects of its claims: C-compr "the checker: comprises clauses and closed traits", owner F-72 (claims 1, 2, 3); W-compr "walk: comprises clauses", owner F-29 (claims 4).
- A part goes to another entry: claim 4, subject "walk: comprises clauses", owner F-29, to F-29 (not in this chunk, chunk comprises).
- Defect: claim 3, ledger rows 595, 596.
- Defect: claim 4, ledger row 407.
- Group of overlap O6, "The value-level reading of comprises": R-487, R-489, R-490, R-546, R-547 and R-407: generic subtraits, the tower closure and coverage; with F-29 (not in this chunk, chunk comprises), F-46 (not in this chunk, chunk comprises), F-72 (not in this chunk, chunk comprises), F-76 (not in this chunk, chunk overloading), F-121 (not in this chunk, chunk comprises), F-145 (not in this chunk, chunk overloading), F-171 (not in this chunk, chunk comprises), F-175 (not in this chunk, chunk comprises).
- Sent here by the map: the whole of F-121 (not in this chunk, chunk comprises), merged into it.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role condition, fate stays
  - claim 4: role claim, fate move F-29
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-62 "The tower closure, `AnyIntegral`'s `comprises` clause, checks as written"

Claims:
1. `AnyIntegral`'s `comprises` clause checks as written on the compiled checker, under the specification's reading (P-44). *the checker: comprises clauses* | property
2. The checker admits the unlisted `Integral[\I\]` by F-72's rule, which the specification states; the frozen 1.0 draft refuses it. *the checker: comprises clauses* | pointer (F-72, F-171)
3. Walk does not read the library's `comprises` clauses (R-595, R-596). *walk: comprises clauses* | defect (R-595, R-596)
4. The compiler library's `comprises I` idiom passes the checker and overflows walk's exclusion test (R-407). *walk: comprises clauses* | defect (R-407)

Overlap:
- 1, 2: F-72, F-171, F-121. Searched "AnyIntegral", "P-44".
- 3: F-29 (walk's load check on closed traits of the main component). Searched "rows 595", "row 595".
- 4: F-171 (walk overflows on a bare type variable, R-407), F-121. Searched "R-407", "comprises I".

Checks: R-595, R-596, R-407 NEGATIVE-VERIFIED, agree (S1). No SC finding.

Shape: several subjects (the checker: comprises clauses; walk: comprises clauses). Title: the tower closure checks; the walk defects are beside it.

---
~~~

### F-225
- The map's line: F-225 · split: keeps "the checker: self types and intersections" (owner) · parts: "the code generator: casts of self and intersection receivers" (11, 12) to F-377, copying 15 · defects: R-1094 (2); R-1094 (5) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: C-self "the checker: self types and intersections", owner F-225 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 14, 15, 16); G-selfcast "the code generator: casts of self and intersection receivers", owner F-377 (claims 11, 12).
- A part goes to another entry: claims 11, 12, subject "the code generator: casts of self and intersection receivers", owner F-377, to F-377 (in this chunk).
- Defect: claim 2, ledger row 1094.
- Defect: claim 5, ledger row 1094.
- Group of overlap O48, "Self types": C[\X\] & X, casts of self, getters (R-713, R-786); with F-227 (not in this chunk, chunk comprises), F-258 (not in this chunk, chunk overloading), F-277 (in this chunk), F-318 (not in this chunk, chunk overloading), F-377 (in this chunk), F-385 (not in this chunk, chunk sizes), F-394 (not in this chunk, chunk classes), F-406 (in this chunk), F-408 (not in this chunk, chunk export).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role requirement, serves 1, fate stays
  - claim 5: role condition, serves 2, fate stays
  - claim 6: role condition, serves 2, fate stays
  - claim 7: role claim, fate stays
  - claim 8: role claim, fate stays
  - claim 9: role requirement, serves 1, fate stays
  - claim 10: role condition, serves 1, fate stays
  - claim 11: role claim, fate move F-377
  - claim 12: role claim, fate move F-377
  - claim 13: fate gone
  - claim 14: role claim, fate stays
  - claim 15: role evidence, serves 1, 3, 11, 12, fate stays, copies F-377
  - claim 16: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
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
~~~

### F-377
- The map's line: F-377 · rewritten in place: "the code generator: casts of self and intersection receivers" (owner) · defects: R-695, R-991, R-1050, R-1051 (3); R-1070 (8); R-1173 (9) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: G-selfcast "the code generator: casts of self and intersection receivers", owner F-377 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14).
- Defect: claim 3, ledger rows 695, 991, 1050, 1051.
- Defect: claim 8, ledger row 1070.
- Defect: claim 9, ledger row 1173.
- Group of overlap O27, "Sizes at a where clause": the opening of where-clause variables and sizes in comprises (R-307); with F-121 (not in this chunk, chunk comprises), F-129 (not in this chunk, chunk sizes), F-140 (not in this chunk, chunk sizes), F-146 (not in this chunk, chunk sizes), F-176 (not in this chunk, chunk sizes), F-181 (not in this chunk, chunk classes), F-222 (not in this chunk, chunk sizes), F-251 (not in this chunk, chunk comprises), F-270 (not in this chunk, chunk comprises).
- Group of overlap O48, "Self types": C[\X\] & X, casts of self, getters (R-713, R-786); with F-225 (in this chunk), F-227 (not in this chunk, chunk comprises), F-258 (not in this chunk, chunk overloading), F-277 (in this chunk), F-318 (not in this chunk, chunk overloading), F-385 (not in this chunk, chunk sizes), F-394 (not in this chunk, chunk classes), F-406 (in this chunk), F-408 (not in this chunk, chunk export).
- Group of overlap O63, "Candidate order and hashes": the linear extension, identity hashes, order of emitted code; with F-76 (not in this chunk, chunk overloading), F-108 (not in this chunk, chunk export), F-232 (not in this chunk, chunk export), F-334 (not in this chunk, chunk export), F-354 (not in this chunk, chunk export), F-396 (not in this chunk, chunk runtime), F-408 (not in this chunk, chunk export).
- Sent here by the map: claim 6 of F-76 (not in this chunk, chunk overloading), subject "the code generator: casts of self and intersection receivers", owner F-377.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role evidence, serves 1, fate stays
  - claim 4: role requirement, serves 1, fate stays
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role condition, serves 1, fate stays
  - claim 7: role condition, serves 1, fate stays
  - claim 8: role condition, serves 1, fate stays
  - claim 9: role condition, serves 1, fate stays
  - claim 10: role condition, serves 1, fate stays
  - claim 11: role condition, serves 1, fate stays
  - claim 12: role claim, fate stays
  - claim 13: role evidence, serves 1, fate stays
  - claim 14: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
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
~~~

### F-391
- The map's line: F-391 · split: keeps "the code generator: the classes of traits and objects" (owner F-372) · parts: "both paths: type assumptions" (4, 5) to F-325 · defects: R-1088 (5) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: G-classes "the code generator: the classes of traits and objects", owner F-372 (claims 1, 2, 3, 6, 7, 8); B-asif "both paths: type assumptions", owner F-325 (claims 4, 5).
- A part goes to another entry: claims 4, 5, subject "both paths: type assumptions", owner F-325, to F-325 (not in this chunk, chunk classes).
- Defect: claim 5, ledger row 1088.
- Group of overlap O64, "The trait table and api traits": entries naming each trait; with F-338 (not in this chunk, chunk classes), F-352 (not in this chunk, chunk runtime), F-372 (in this chunk).
- Group of overlap O65, "Type assumptions": asif at a receiver and an argument; with F-34 (not in this chunk, chunk runtime), F-325 (not in this chunk, chunk classes), F-379 (not in this chunk, chunk integers).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role claim, fate move F-325
  - claim 5: role claim, fate move F-325
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-391, "The code generator gathers a trait's methods with entries that name each trait as the trait table finds it ..."

- Claims:
  1. [property] {the code generator: trait table} `STypesUtil.gatherMethods` names the trait of a type's own declarations by the name the table was asked for.
  2. [property] {the code generator: trait table} A functional method's special arrow names its trait with the api of its self type (`nameBySelfType`).
  3. [property] {the code generator: trait table} So an object's overload beside a method inherited from an api's trait, a call at an assumption of such a trait and the one library's `Array1` compile.
  4. [property] {the code generator: type assumptions} A call at an assumption runs the trait's body, also over an object's override (`hasBodyInItsTrait`).
  5. [defect] {the code generator: type assumptions} Except a method of a generic trait whose parameter has the trait's type parameter, where the code generator stops (R-1088).
  6. [property] {the code generator: trait table} No compiled test reaches the trait table's search by the prelude's names.
  7. [tests] {the code generator: trait table} Five `compiler_tests` and `OneLibraryArray1.test`.
  8. [pointer] Detail in `rung-api-method-index/REPORT.md`.
- Overlaps:
  - 1-3: F-338 (title: an imported api's trait as first supertrait [imported api]); F-372 (forwards to a body of an imported api's trait).
  - 4: F-325 (claims 1-3, the assumption forms) [assumption].
  - 5: none found [R-1088].
  - 6: F-352 ("the search stays, and no compiled test reaches it, F-391") [trait table].
- Checks: all found; `hasBodyInItsTrait` not grepped; R-1088 NEGATIVE-VERIFIED, agrees (scout 4). No stale finding.
- Shape: several subjects: the code generator: trait table; the code generator: type assumptions.
- Title: states the naming and that no test reaches the prelude-name search; the body serves it, with assumption claims (4-5) on F-325's subject.
~~~

### F-372
- The map's line: F-372 · rewritten in place: "the code generator: the classes of traits and objects" (owner) · defects: R-1037 (6) · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: G-classes "the code generator: the classes of traits and objects", owner F-372 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Defect: claim 6, ledger row 1037.
- Group of overlap O64, "The trait table and api traits": entries naming each trait; with F-338 (not in this chunk, chunk classes), F-352 (not in this chunk, chunk runtime), F-391 (in this chunk).
- Group of overlap O84, "Methods in a compiled class": inherited methods, dispatch methods, bridges; with F-88 (not in this chunk, chunk classes), F-325 (not in this chunk, chunk classes), F-354 (not in this chunk, chunk export), F-399 (not in this chunk, chunk classes), F-400 (not in this chunk, chunk classes), F-409 (not in this chunk, chunk classes).
- Sent here by the map: claim 8 of F-352 (not in this chunk, chunk runtime), subject "the code generator: the classes of traits and objects", owner F-372.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role requirement, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: role claim, fate stays
  - claim 8: fate stays
  - claim 9: role evidence, fate stays
  - claim 10: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-372 "The code generator writes each inherited method once into a trait's or an object's class"

Claims:
1. For a trait's or object's class the code generator leaves out each declaration that a type strictly below redeclares at the same parameter types, self apart, and runs the lowest type's declaration — the code generator: inherited methods in a class — property
2. A dispatch method's gathering still compares declarations as schemas over each trait's own bounds, not at the instance — the code generator: functional method dispatch — property
3. So the choice is a relation between two declarations, and the library's shape of P-47 (`MAX` in `StandardMinMax`, `StandardTotalOrder` and a type below) does not stop a class at load (R-990, fixed) — the code generator: inherited methods in a class — history
4. A method that an imported api's trait declares without `abstract` counts as a body in that trait's class, so a trait not first in an extends clause gives its body (R-732, fixed) — the code generator: inherited methods in a class — property
5. The batch's planner chose both readings as defaults, and the curator has not decided them — the code generator: inherited methods in a class — choice
6. By the traits chapter, an object that reaches one method along two paths, one through a trait that redeclares it, inherits both declarations, and the checker refuses that form where the traits are self-typed and generic (R-1037) — the checker: inherited declarations on two paths — defect (R-1037)
7. A functional method with self not first is written once, not again beside the dispatch method of its name (R-571, fixed), so such a class loads — the code generator: functional method dispatch — history
8. Its dispatch method reads each argument at its own local (F-399) — the code generator: functional method dispatch — pointer
9. Tests: four compiled tests — the code generator: inherited methods in a class — tests
10. Detail in `rung-method-forwarders/REPORT.md` — the code generator: inherited methods in a class — pointer

Overlap:
- 1, 4: F-409 ("A class that the code generator writes holds each method once …: a bridge, a forwarder to an inherited body and a dispatch method among inherited declarations are written only where …"); F-352 (R-990 and R-732 as hacks of the scratch tree, "a method written twice (R-990)"). Searched [inherited method], [R-990], [R-732], [same parameter types].
- 2: F-409 (dispatch method among inherited declarations); F-354 (the order of a dispatch method's tests). Searched [dispatch method].
- 5: none found. Searched [planner chose both].
- 6: none found. Searched [R-1037], [TraitMethodDiamond].
- Skill: none (scout item 5).

Checks: sound as checked; R-571, R-732 and R-990 FIXED, R-1037 NEGATIVE-VERIFIED, agree.

Shape: several subjects (the code generator: inherited methods in a class; the code generator: functional method dispatch; the checker: inherited declarations on two paths), with a planner's choice.
Title: inherited methods written once, the lowest declaration, and forwarding to an api trait's body; the body serves it, and adds the self-not-first repair, which F-399 owns.
~~~

### F-406
- The map's line: F-406 · split: keeps "the code generator: the classes of traits and objects" (owner F-372) · parts: "the checker: self types and intersections" (7) to F-225 · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: G-classes "the code generator: the classes of traits and objects", owner F-372 (claims 1, 2, 3, 4, 5, 6, 8, 9); C-self "the checker: self types and intersections", owner F-225 (claims 7).
- A part goes to another entry: claim 7, subject "the checker: self types and intersections", owner F-225, to F-225 (in this chunk).
- Group of overlap O48, "Self types": C[\X\] & X, casts of self, getters (R-713, R-786); with F-225 (in this chunk), F-227 (not in this chunk, chunk comprises), F-258 (not in this chunk, chunk overloading), F-277 (in this chunk), F-318 (not in this chunk, chunk overloading), F-377 (in this chunk), F-385 (not in this chunk, chunk sizes), F-394 (not in this chunk, chunk classes), F-408 (not in this chunk, chunk export).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
  - claim 7: role claim, fate move F-225
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-406 "A compiled setter's call passes its value at the field's type, and a compiled call of several declarations names an overload method that the class holds"

Claims:
1. The code generator passes the value of `c.t := v`, a call with no arrow, at the setter's parameter type at the receiver's instance (`CodeGen.setterParamType`), also on a receiver typed by a type variable whose bounds hold the setter, cast below self's trait where it has self's type (F-377) — the code generator: setters and overload methods — property
2. It writes the overload method that a call names where the checker leaves several declarations, its set split with its principal member (`for_RewriteFnOverloadDecl`) — the code generator: setters and overload methods — property
3. Where the call's arrow is not the principal member's, it writes a method at the call's signature that passes its arguments on (`forwardToPrincipal`) — the code generator: setters and overload methods — property
4. The written method is a default of the batch's plan, and the forwarder a worker's choice beyond the plan; the other way was to make each call through the trait; the curator has decided neither — the code generator: setters and overload methods — choice
5. So `c.t := High`, `s.r := self` at a listed type, `num(R)` beside `num(self)`, a call on `self` in such a trait, and a call taken by one declaration without coercion and another by a coercion run compiled — the code generator: setters and overload methods — property
6. The one library's `FortressLibrary` holds the overload methods `numerator{...}` and `denominator{...}` — the code generator: measure on the one library — detail
7. A comprised object's functional method at a narrower return type than its trait's type checks, since the signatures read `self` at the trait (F-408) — the checker: self at a listed type — property
8. Tests: four compiled tests — the code generator: setters and overload methods — tests
9. Detail in `rung-compiled-missing-methods/REPORT.md` — the code generator: setters and overload methods — pointer

Overlap:
- 1: F-377 ("An assignment from outside an object to its `var` field passes the value at the field's type, `self` at a listed type cast to it (F-406)"). Searched [setter], [setterParamType], [`var` field].
- 2, 3, 6: F-225 ("`Integral`'s `numerator`, which each integer type declares instead"), a related site only. Searched [overload method], [forwardToPrincipal], [numerator].
- 4: none found. Searched [beyond the plan] with [forwarder].
- 7: F-408 (the checker's choice among declarations at a listed type); F-225 (narrower return type in a self-typed trait). Searched [narrower return type].

Checks: sound as checked.

Shape: several subjects (the code generator: setters and overload methods; the checker: self at a listed type), with a planner's default and a worker's choice.
Title: two code-generator facts joined by "and", the setter's value type and the overload method; the body serves both.
~~~

### F-75
- The map's line: F-75 · rewritten in place: "the checker: the overloading rules" (owner) · defects: R-1048 (7) · check: false today · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-over "the checker: the overloading rules", owner F-75 (claims 1, 2, 3, 4, 5, 6, 7, 9); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 8).
- Defect: claim 7, ledger row 1048.
- Today's checks: false today.
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-27 (not in this chunk, chunk overloading), F-44 (not in this chunk, chunk comprises), F-49 (not in this chunk, chunk overloading), F-50 (not in this chunk, chunk overloading), F-80 (not in this chunk, chunk overloading), F-142 (not in this chunk, chunk overloading), F-174 (not in this chunk, chunk overloading), F-223 (not in this chunk, chunk overloading), F-252 (not in this chunk, chunk overloading), F-257 (not in this chunk, chunk overloading), F-274 (not in this chunk, chunk overloading), F-296 (not in this chunk, chunk overloading), F-361 (not in this chunk, chunk integers), F-376 (not in this chunk, chunk sizes), F-405 (not in this chunk, chunk overloading).
- Group of overlap O85, "The number types as value objects": the payload classes, the merger of the five types; with F-131 (not in this chunk, chunk integers), F-136 (not in this chunk, chunk sizes), F-301 (not in this chunk, chunk natives), F-302 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-359 (not in this chunk, chunk integers), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-382 (not in this chunk, chunk sizes), F-388 (not in this chunk, chunk integers), F-395 (not in this chunk, chunk natives), F-396 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: fate stays
  - claim 9: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-75 "The compiled checker checks the Return Type Rule over every instance ... and a positional rule"

Claims:
1. The checker checks the Return Type Rule over every instance, save those whose domain cannot meet an object type. *the checker: overloading rules* | property
2. It checks a positional rule: two generic declarations in the more-specific relation with as many static parameters agree in kind by position, and the return types compare by position. *the checker: overloading rules* | property
3. The equal-count scope and the comparison of kinds are the rung's choices. *the checker: overloading rules* | choice
4. The exception for instances that cannot meet is a worker's width, not the curator's. *the checker: overloading rules* | choice
5. The 2011 paper sets aside every instance whose domain is `Bottom`. *the specification: overloading model* | property
6. So `ident[\T\]` beside `ident(x: Circle)` is accepted and runs (R-542, fixed; F-376). *the checker: overloading rules* | property
7. At a tuple of object types the rule still compares instances that cannot meet, and wrongly refuses the pair (R-1048). *the checker: overloading rules* | defect (R-1048)
8. In the interpreter's library the two rules refuse no pair (F-53). *the harness and the gate: checker count and distance* | pointer
9. The accepting and refusing tests. *the checker: overloading rules* | tests

Overlap:
- 1, 2: F-174 (the specification gives the positional restriction as the compiled path's), F-50 ("by its Return Type Rule and by its positional rule"), F-44. Searched "positional rule", "Return Type Rule".
- 3, 4: none found as choices elsewhere. Searched "rung's choices", "a worker chose".
- 6: F-361, F-376 (R-542). Searched "row 542".
- 7: F-174 (R-1048). Searched "row 1048".

Checks: tests found; R-542 FIXED, 1048 NEGATIVE-VERIFIED, agree (S2). Status words cut ("the curator has not decided", shared with F-67 and F-90): false today (SC, F-75).

Shape: one subject (the checker: overloading rules), with two worker's choices. Title: the two rules as built; the body serves it.
~~~

### F-277
- The map's line: F-277 · rewritten in place: "the checker: the overloading rules" (owner F-75) · cut: history 6 · defects: R-786 (7); R-713 (8) · check: cites a thing that is gone · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-over "the checker: the overloading rules", owner F-75 (claims 1, 2, 3, 4, 5, 7, 8, 10, 11); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 6); W-cover "walk: the load check of a family's cover", owner F-27 (claims 9).
- Claims to move out of the entry, by kind: history 6.
- Defect: claim 7, ledger row 786.
- Defect: claim 8, ledger row 713.
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (not in this chunk, chunk overloading), F-27 (not in this chunk, chunk overloading), F-155 (not in this chunk, chunk overloading), F-159 (not in this chunk, chunk arrays), F-174 (not in this chunk, chunk overloading), F-223 (not in this chunk, chunk overloading), F-252 (not in this chunk, chunk overloading), F-253 (not in this chunk, chunk overloading), F-257 (not in this chunk, chunk overloading), F-258 (not in this chunk, chunk overloading), F-269 (not in this chunk, chunk overloading), F-274 (not in this chunk, chunk overloading), F-275 (not in this chunk, chunk overloading), F-296 (not in this chunk, chunk overloading), F-318 (not in this chunk, chunk overloading), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-405 (not in this chunk, chunk overloading).
- Group of overlap O40, "Library meets and the full check of operators": every operator checked, the 191 errors split, Index; with F-81 (not in this chunk, chunk arrays), F-82 (not in this chunk, chunk arrays), F-245 (not in this chunk, chunk overloading), F-259 (not in this chunk, chunk numerals), F-276 (not in this chunk, chunk arrays), F-278 (not in this chunk, chunk arrays), F-281 (not in this chunk, chunk overloading).
- Group of overlap O48, "Self types": C[\X\] & X, casts of self, getters (R-713, R-786); with F-225 (in this chunk), F-227 (not in this chunk, chunk comprises), F-258 (not in this chunk, chunk overloading), F-318 (not in this chunk, chunk overloading), F-377 (in this chunk), F-385 (not in this chunk, chunk sizes), F-394 (not in this chunk, chunk classes), F-406 (in this chunk), F-408 (not in this chunk, chunk export).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role mechanism, fate stays
  - claim 6: role history, fate cut
  - claim 7: fate stays
  - claim 8: role condition, fate stays
  - claim 9: fate stays
  - claim 10: role evidence, fate stays
  - claim 11: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-277 "The compiled checker's overloading exclusion test reads the `self` of a trait whose self type comes from its F-bound as `C[\X\] & X`"

1. The exclusion test reads `self` of an F-bound self-typed trait as `C[\X\] & X`. — *the checker: overloading exclusion test*; kind: **property**; overlap: F-225 ("save in the overloading check's exclusion test (F-277)"), F-318 (walk's same reading); checks: sound (scout).
2. It reads each static parameter at the top of the two domains' meet as its declared bounds; every other overloading rule keeps the plain signatures. — *the checker: overloading exclusion test*; kind: **property**; overlap: F-258 (`meetEmptyWithBounds`, "reads each static parameter at the top of the meet as its declared bounds"); checks: sound (scout).
3. It builds P-157. — kind: **pointer**.
4. It reads a listing `comprises` trait's `self` as the trait met with the union too, a batch's default (F-225). — *the checker: overloading exclusion test*; kind: **choice**; overlap: F-225 (same default); checks: sound (scout).
5. The second arrow is built from the declaration's own parameters only where they differ from `parameters()`, and the bounds are read in one more conjunct, `meetEmptyWithBounds`. — *the checker: overloading exclusion test*; kind: **detail**; checks: stale: names `FunctionalMethod.ast`, which does not exist; the file is `compiler/index/FunctionalMethod.java` (cites a thing that is gone).
6. With the full check on, the 8 pairs between `AdditiveGroup`'s `+` and `-` and the generic scalar block clear (191 to 183), and the count stage is 98. — *the harness and the gate: distance and count*; kind: **history**.
7. `tint` stays refused, `Box[\Bottom\]` being in both domains (R-786). — *the checker: overloading exclusion test*; kind: **defect** (R-786); overlap: F-258 (R-786); checks: R-786 CONTESTED (scout).
8. R-713's pair is accepted and runs, and walk refuses it at load. — *walk: load checks of overloading*; kind: **defect** (R-713); overlap: F-227 (R-713); checks: R-713 CONTESTED (scout).
9. Walk loads the vector pairs' shape in a program's own component, reading `self` so (F-318). — *walk: load checks of overloading*; kind: **pointer**.
10. Gated by `Exclusion*`, `XXXExclusion*`, `OverloadTwoBoundsClosedTraitExclusion`. — kind: **tests**; checks: found (scout).
11. Detail in `rung-self-type-exclusion` report. — kind: **pointer**.

- Shape: one subject (the checker: overloading exclusion test), with walk's view.
- Title: claims 1 and 2; the body serves it.
~~~

### F-375
- The map's line: F-375 · rewritten in place: "walk: the load check of a generic beside a plain declaration" (owner F-252) · cut: history 10 · defects: R-1044 (4); R-550 (5); R-697 (6) · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: W-pairs "walk: the load check of a generic beside a plain declaration", owner F-252 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13).
- Claims to move out of the entry, by kind: history 10.
- Defect: claim 4, ledger row 1044.
- Defect: claim 5, ledger row 550.
- Defect: claim 6, ledger row 697.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (not in this chunk, chunk overloading), F-27 (not in this chunk, chunk overloading), F-155 (not in this chunk, chunk overloading), F-159 (not in this chunk, chunk arrays), F-174 (not in this chunk, chunk overloading), F-223 (not in this chunk, chunk overloading), F-252 (not in this chunk, chunk overloading), F-253 (not in this chunk, chunk overloading), F-257 (not in this chunk, chunk overloading), F-258 (not in this chunk, chunk overloading), F-269 (not in this chunk, chunk overloading), F-274 (not in this chunk, chunk overloading), F-275 (not in this chunk, chunk overloading), F-277 (in this chunk), F-296 (not in this chunk, chunk overloading), F-318 (not in this chunk, chunk overloading), F-361 (not in this chunk, chunk integers), F-379 (not in this chunk, chunk integers), F-405 (not in this chunk, chunk overloading).
- Group of overlap O85, "The number types as value objects": the payload classes, the merger of the five types; with F-75 (in this chunk), F-131 (not in this chunk, chunk integers), F-136 (not in this chunk, chunk sizes), F-301 (not in this chunk, chunk natives), F-302 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-359 (not in this chunk, chunk integers), F-361 (not in this chunk, chunk integers), F-379 (not in this chunk, chunk integers), F-382 (not in this chunk, chunk sizes), F-388 (not in this chunk, chunk integers), F-395 (not in this chunk, chunk natives), F-396 (not in this chunk, chunk runtime).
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
  - claim 10: role history, fate cut
  - claim 11: fate stays
  - claim 12: role evidence, fate stays
  - claim 13: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-375 "Walk's load check reads a generic declaration beside a plain one over an object type by the Return Type Rule"

Claims:
1. Under walk a plain declaration whose domain lies inside an own generic's declared domain is read on the declared domains even where the lists differ only at object types — walk: load check of overloads — property
2. The pair loads where the plain result lies below the generic's by one of three readings, and is refused in the rule's name where none holds (`returnRuleAtObjectArguments`; R-998, fixed) — walk: load check of overloads — property
3. The reading at object arguments compares a tuple result element by element (R-1058, fixed) — walk: load check of overloads — property
4. A declaration that writes no return type is not judged there (R-1044) — walk: load check of overloads — defect (R-1044)
5. A `comprises` clause is not read (R-550's pair at `ZZ64` is fixed since `ZZ64` is an object, F-379) — walk: load check of overloads — defect (no open row named; R-550 FIXED)
6. Two plain lists keep the team's shortcut (R-697) — walk: load check of overloads — defect (R-697)
7. `FTraitOrObject.enforceValueness` refuses a declared type that is not a value type below a value type, and passes a type parameter's symbolic type (R-997, fixed) — walk: value types — property
8. The coordinator chose to read no `comprises` clause and to leave unjudged a declaration with no return type; the planner chose the value check and both repairs in one step; a worker chose the three readings; the curator has decided none — walk: load check of overloads — choice
9. With the five number types merged with their objects (P-178, F-379), every generic-beside-plain pair over them is read on its declared domains — walk: load check of overloads — property
10. Walk's suite loads every pair that it loaded before, and none of its expected-failure tests moves between a refusal at load and a failure at run time — walk: load check of overloads — history
11. The reports run the pairs found to change, old against new — walk: load check of overloads — pointer
12. Tests: seven walk tests — walk: load check of overloads — tests
13. Detail in three reports — walk: load check of overloads — pointer

Overlap:
- 1, 2, 3, 9: F-27 ("Walk's load check reads again two kinds of overload pair … (generic beside plain)"); F-252 ("reads the pair again on its declared domains, by the No Duplicates, Return Type and Meet Rules"); F-257 (the messages of refused pairs); F-258 (`validOnDeclaredDomains`'s generic-beside-plain reading); F-361 ("generic beside a plain declaration at an object type (R-998)"); F-379 ("a valid generic-beside-plain pair at `ZZ64` loads (R-550, fixed)"). Searched [Return Type Rule], [generic beside plain], [R-998], [R-1058], [R-550].
- 4: F-379 ("a declaration with no written return type beside a generic one (R-1044)"). Searched [R-1044].
- 5: F-361, F-379 (R-550). Searched [R-550].
- 6: F-379 ("`f(x: Number): ZZ32` beside `f(x: ZZ64): String` (R-697)"). Searched [R-697].
- 7: F-361 ("a type parameter bounded by a value type through a trait's generic method (R-997, passed in the scratch tree …)"). Searched [R-997], [enforceValueness].
- 8: none found. Searched [three readings], [coordinator chose].

Checks: sound as checked; R-550, R-997, R-998, R-1058 FIXED; R-697, R-1044 NEGATIVE-VERIFIED; agree.

Shape: several subjects (walk: load check of overloads; walk: value types), with choices of three actors.
Title: walk's Return Type Rule on a generic beside a plain declaration at object types, and the value-type check; the body serves both, and claims 9 and 10 retell the merger of the number types, which F-379 owns.
~~~

