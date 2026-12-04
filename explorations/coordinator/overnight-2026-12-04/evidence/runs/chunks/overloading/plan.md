<!-- The plan of the re-sort's chunk "overloading" (32 entries of FACTS) for the night of 2026-12-04, when the chunks run side by side: its receivers and givers outside the chunk by hand, each part across chunks written once, by the chunk that holds the receiver; then the map's lines for each entry by map-lines.py; the clarity workflow's re-sort mode reads it (tools/record-clarity/resort.md). -->

# The plan of the chunk "overloading"

The chunk is the sorting map's "The overloading rules and walk's load check" (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), 32 entries, seventh in the map's order of application; with F-419 it holds the most entries that a chunk may hold (MAP.md, section 8, "Raised by the refresh"). Tonight the chunks run side by side, not one after another (`explorations/coordinator/overnight-2026-12-04/briefs/P01-chunk-plans.md`, "The problem"): each part that crosses chunks is written once, by the chunk that holds its receiver. So this chunk writes its three givers' claims into its own entries, and does not write its four receivers. No earlier chunk's run has written a part into this chunk or into its receivers: by the map, the pilot's chunk, `inference`, gives none to them and takes none from them. Its first run, not applied, changed F-253's pointer to F-248 into one to F-242, since the map merges F-248 into F-242; this chunk's writer keeps F-253's pointer as it stands at the base, and `record.py merge` or the applier repoints it when the chunk `inference` lands.

## Changed since the map's base, `274357bd3`

A word diff of each line (the 32 entries, the four receivers and the three givers): every change is a row citation written `R-N`, with three changes more.

- **F-76 has lost its claim 8.** "Its verdict on an overload set can depend on the components compiled before it in the same JVM (row 547)" was dropped on 2026-12-02 by the small-fixes worker, R-547 being FIXED (`FACTS-history.md`, F-76, 2026-12-02 00:50Z). The map's line still gives "defects: R-547 (8)" and claim 8 as staying; the claim is gone at the base, and the writer does not bring it back.
- F-147 cites "(R-693, R-1214)" where it cited row 693, and F-318 "(R-999, R-1221)" where it cited row 999, both by splits of the ledger.
- F-252's "R-373" and F-403's "R-184's own program" are headings of their reports, quoted; each report's heading now reads so (`rung-walk-overload-if/REPORT.md:13`, `rung-boolean-equivalence/REPORT.md:103`).

F-49, F-292, F-275, F-419 and F-223 are unchanged. The map's claims hold as it gives them, but for F-76's claim 8.

## Givers: entries outside the chunk that send a claim to it

Add each claim to the receiver here, from the giver's text at the base, the entry's own words below, with the copies named. The giver's chunk keeps the claim, and the applier cuts it from the giver once this chunk has landed. None of the three receivers holds its claims yet (a search of each for the claims' words).

- F-403, of the chunk integers ("the library: equality and equivalence", owner F-280), sends its claims 7, 8 and 9, "walk: dispatch on declared domains", to F-26, copying its claims 12 and 13: "Under walk, a program that imports the APL experiments' `AplCore` gets its infix `≡` and prefix `≢` over `RR64` and arrays in one overload set with the library's two: its own calls give the values that they gave without the library's two, and `t ≡ f` and `t ≢ f` of two booleans print `false` and `true`. No gated program and no line of microGPT imports `AplCore`. That one overload set is the one that P-181 asks: every visible declaration of the name." The copies: "Tests: `tests/BooleanEquivalenceWalk.fss`, `one_library_tests/OneLibraryBooleanEquivalence.test`. Detail: `compile-ladder/rung-boolean-equivalence/REPORT.md`, "What changed and why" and "R-184's own program, and the other programs"." F-403 keeps 12 and 13.
- F-379, of the chunk integers ("the library: the number types as value objects", its own owner), sends its claims 7 and 8, "walk: the load check of a generic beside a plain declaration", to F-252, copying its claim 12: "Walk's load check reads pairs over the five as over objects: a valid generic-beside-plain pair at `ZZ64` loads (R-550, fixed), and so do two kinds of invalid pair: a plain declaration with no written return type beside a generic one (R-1044), and two plain lists whose more specific one returns a type not below the other's, against the Subtype Rule, such as `f(x: Number): ZZ32` beside `f(x: ZZ64): String` (R-697)." "The five" are F-379's `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64`; the writer names them in F-252. The copy: "Detail: `compile-ladder/rung-number-objects/REPORT.md`, "What changed and why" and "What a program sees differently"." F-379 keeps 12. F-375, in this chunk, already names R-1044, R-550 and R-697.
- F-416, of the chunk classes ("both paths: an object expression's own members", its own owner), sends its claim 7, "walk: refusals at load of ill-formed declarations", to F-419, copying its claims 9 and 10, each only as far as it is this claim's own: "Under walk `x APPROX y` with no `APPROX` declared is refused at load, as the compiled path refuses it statically: 'Operator APPROX is not defined.'" The copies: the test `tests/UndeclaredChainOperatorWalk.fss`; the detail `compile-ladder/rung-front-end-build/REPORT.md`, "What changed and why, row by row". F-416 keeps 9 and 10. Against the map's order, which tonight's rule makes moot. F-403's claim 10, its pointer to F-416 for `APPROX`, is cut by the map; it is the integers chunk's.

## Receivers: entries outside the chunk that take a claim from it

As `resort.md`, "Entries outside the chunk", says: the writer does not write the receiver, and the assessor does not add it to the entries to rewrite. The writer keeps each claim that leaves in its giving entry here, placed by the rules as any other claim, and says in `proposals.md` that it stays until its receiver's chunk lands; the applier cuts it from the giver then, and repoints then each pointer that cites the giver for it. Each receiver's own chunk adds the claim from the giver's text at the base.

- F-377, the owner of "the code generator: casts of self and intersection receivers" (chunk comprises), takes F-76's claim 6: "a generic declaration instantiated at an intersection type dies as it loads (R-559)", on the compiled path. F-76's claim 5, the method call on a value typed by the intersection that runs on the chosen conjunct (F-386), is a pointer of the same subject and stays in F-76 by the map.
- F-72, the owner of "the checker: comprises clauses and closed traits" (chunk comprises), takes F-76's claim 7: "The checker checks a `comprises` clause only at the closed trait's immediate subtypes, so a type in another component below a generic subtrait escapes it (R-487)." F-72 already gives R-487 as the hole that P-44 leaves, an extender in another compilation unit.
- F-282, the owner of "the checker: the export check and types taken from the api" (chunk export), takes F-281's claim 4: "the export check reads every operator too, each under its declared name only (F-287)." F-282 already says that it reads every top-level operator under its declared name (F-287).
- F-250, the owner of "the checker: where clauses and conditional extension" (chunk comprises), takes F-281's claim 8: "Outside its trait, a self type whose `comprises` clause lists types at a `where`-clause variable is read as the trait type (`TypeAnalyzer.selfComprised`), so `AnyList`'s `||` is checked". F-281's claim 9, "such a program also compiles where a listed generic type gives a member's body (R-812, fixed; F-384)", stays in F-281 by the map, and leans on claim 8 for "such a program": the writer words it to stand alone.

The claim numbers are the map's (`map.json`, `cross_chunk_parts`); the claims blocks below give each claim's words, and the entry's own text is the source.

## Parts inside the chunk

- F-245 merges into F-281, and F-292 into F-296.
- F-252's claim 17, "walk: dispatch on declared domains", goes to F-26.
- F-281's claims 5 to 7, "the checker: imports" (R-813, R-814), go to "a new entry": the subject has no owner, and whether a new entry is made or the claims go to an entry of a near subject is the writer's to settle (`sorting-map-2026-12-02/evidence/remains.md`, section 5).

## What the map left open for this chunk's writer (MAP.md, section 8)

Settle each before rewording its claim; do not delete the claim meanwhile.

- F-27's `GenericBesidePlain*.fss` tests were found only under `compiler_tests/`, so which walk tests the entry means was not known. Today `ProjectFortress/tests/` holds eleven `GenericBesidePlain*.fss` files and two `XXXGenericBesidePlain*.fss` (an `ls` of the folder), `GenericBesidePlainNoMeetWalk` and `GenericBesidePlainReturnRuleWalk` among them; which of them the entry's rung added is the writer's to read in `compile-ladder/rung-walk-dispatch/REPORT.md`.
- F-43 against F-80: settled at the base; F-43 says that the memo reuses a verdict only between contexts of one key (R-562 fixed), and F-80 points to it.
- F-75 (with F-66, F-67, F-90): status words were cut, and which entry held which word is not given.
- F-76: R-547, named without "contested", is FIXED at the base, and its claim is gone (above).
- F-77: whether its words about R-555 were wrong; the scout and the writer of 2026-11-24 disagree.
- F-265: whether walk still stops with an `InterpreterBug` at an `Object`-bounded type variable given a tuple; its probe is gone.
- F-292 (merged into F-296): its counts 86, 263 and 1,318 are of one tree and were not measured again.
- F-252, claims 12 and 14: beyond their support by the pilot, though the scout found the tests.
- F-155, claim 5 (one family across two imported apis): a defect with no row; the map sends it to a new row.
- Defects that name no row (`evidence/remains.md`, section 3): F-26 (5), F-252 (5), F-253 (8), F-274 (2), F-155 (5). Before such a sentence is treated as a defect, the writer checks whether the team built the behaviour on purpose; if not, its description goes to a new row.
- `evidence/remains.md`, section 1: which tests and report pointers go with each part that still moves, for F-76, F-281 and F-252, was not judged; section 6: the checks of 2026-11-24 were not read again for F-27, F-49, F-75, F-76, F-77, F-155, F-245, F-252, F-265, F-277, F-292 and F-296.

## The entries

F-26, F-27, F-269, F-291, F-49, F-50, F-75, F-76, F-77, F-80, F-245, F-265, F-277, F-281, F-292, F-296, F-142, F-145, F-147, F-252, F-253, F-257, F-258, F-274, F-275, F-318, F-375, F-405, F-419, F-155, F-174, F-223.

## The sorting map's lines for these entries

Data from the sorting map, sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-26
- The map's line: F-26 · rewritten in place: "walk: dispatch on declared domains" (owner) · defects: no row named (5); R-1134 (6); R-478 (9).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: W-domains "walk: dispatch on declared domains", owner F-26 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Defect: claim 5, ledger row .
- Defect: claim 6, ledger row 1134.
- Defect: claim 9, ledger row 478.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-27 (in this chunk), F-155 (in this chunk), F-159 (not in this chunk, chunk arrays), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-253 (in this chunk), F-257 (in this chunk), F-258 (in this chunk), F-269 (in this chunk), F-274 (in this chunk), F-275 (in this chunk), F-277 (in this chunk), F-296 (in this chunk), F-318 (in this chunk), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-405 (in this chunk).
- Group of overlap O78, "Walk's dispatch and inference for generic methods": R-1134, R-21, R-744; with F-137 (not in this chunk, chunk inference), F-141 (not in this chunk, chunk inference), F-248 (not in this chunk, chunk inference), F-253 (in this chunk), F-405 (in this chunk).
- Sent here by the map: claim 7 of F-403 (not in this chunk, chunk integers), subject "walk: dispatch on declared domains", owner F-26.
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
  - claim 10: role evidence, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-26, "Under walk, when one of two applicable declarations has static parameters of its own, the call chooses on their declared domains ..."

1. Claims
   - C1. Under walk, where one of two applicable declarations has its own static parameters, the call chooses on declared domains where exactly one lies inside the other. Subject: walk: dispatch on declared domains. Kind: property.
   - C2. It builds P-45 under walk. Kind: pointer.
   - C3. Defines "own static parameters" and "declared domain" (walk's symbolic instance). Subject: walk: dispatch on declared domains. Kind: property.
   - C4. Otherwise, walk compares the instances that the call makes. Subject: walk: dispatch on declared domains. Kind: property.
   - C5. So a functional method of a generic trait or object is compared on its instance, save two generic ones one inside the other, which stop with an error (F-405). Subject: walk: dispatch on declared domains. Kind: defect (via F-405).
   - C6. A generic dotted method is chosen by F-253, except two whose bounds differ only in the api of a same-named type (R-1134). Subject: walk: generic dotted methods. Kind: defect (R-1134).
   - C7. If the chosen generic declaration takes an argument only by a conversion, walk converts and dispatches again. Subject: walk: dispatch after conversion. Kind: property.
   - C8. No second dispatch for an overloaded dotted method, or where `coercionFor` finds no conversion. Subject: walk: dispatch after conversion. Kind: property.
   - C9. Two generic overloads alike in static parameters share one symbolic instance even if their `where` clauses differ; nothing has such a pair (R-478). Subject: walk: dispatch on declared domains. Kind: defect (R-478).
   - C10. Gated by `DispatchDeclaredDomain.fss`, `DispatchConvertedAgain.fss`. Kind: tests.
2. Overlaps: C1, C3, C4: F-252 [load check on declared domains], F-253 [generic method chosen on declared domains], F-257, F-274, F-375 [declared domains], F-174 and F-408 [P-45 on the compiled side], skill revival-changes.md "Dispatch and overloading" and interpreter.md:61, :68 (scout). C5: F-405 [generic dotted methods of one name, symbolic static arguments]. C6: F-253, F-405 [R-1134]. C7-C8: none found (searched "dispatches the converted", "coercionFor"); F-55 is near [static arguments inferred with coercion]. C9: none found (searched "R-478", "symbolic instance": F-257 only uses the term).
3. Checks: sound (scout: tests found; R-1134 NEGATIVE-VERIFIED, R-478 FIXED, agree). Followups: the skill's `revival-changes.md` sentence should be narrowed to match; F-253's pointer should name F-26.
4. Shape: several subjects (walk: dispatch on declared domains; walk: generic dotted methods; walk: dispatch after conversion). Title: declared domains where one has own static parameters; the body serves it, C7-C8 answer a second question.
~~~

### F-27
- The map's line: F-27 · rewritten in place: "walk: the load check of a family's cover" (owner) · defects: R-539 (7) · check: cites a thing that is gone.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: W-cover "walk: the load check of a family's cover", owner F-27 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 7, ledger row 539.
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (in this chunk), F-155 (in this chunk), F-159 (not in this chunk, chunk arrays), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-253 (in this chunk), F-257 (in this chunk), F-258 (in this chunk), F-269 (in this chunk), F-274 (in this chunk), F-275 (in this chunk), F-277 (in this chunk), F-296 (in this chunk), F-318 (in this chunk), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-405 (in this chunk).
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-44 (not in this chunk, chunk comprises), F-49 (in this chunk), F-50 (in this chunk), F-75 (in this chunk), F-80 (in this chunk), F-142 (in this chunk), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-257 (in this chunk), F-274 (in this chunk), F-296 (in this chunk), F-361 (not in this chunk, chunk integers), F-376 (not in this chunk, chunk sizes), F-405 (in this chunk).
- Group of overlap O43, "The Meet Rule and cover at load": the cover search on both paths; with F-7 (not in this chunk, chunk harness), F-80 (in this chunk), F-88 (not in this chunk, chunk classes), F-142 (in this chunk), F-145 (in this chunk), F-245 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: role evidence, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-27, "Walk's load check reads again two kinds of overload pair ..."

1. Claims
   - C1. Walk's load check reads again two kinds of pair that its parameter check refuses: a generic beside a plain one, and two plain top-level functions whose overlap `comprises` clauses cover. Subject: walk: load checks of overloads. Kind: property.
   - C2. The cover test cuts the overlap by the `comprises` clauses, each combination must lie inside one declaration without static parameters below both, and an unsettled search refuses. Subject: walk: comprises cover of overloads. Kind: property.
   - C3. A generic beside a plain one passes where one declared domain lies strictly inside the other with the inner return type below. Subject: walk: load checks of overloads. Kind: property.
   - C4. Where neither lies inside, the pair needs the cover or exclusion read whole (F-258); equal declared domains are refused. Subject: walk: load checks of overloads. Kind: property.
   - C5. It builds P-46 and P-60 under walk. Kind: pointer.
   - C6. Two generic declarations are read on declared domains too (F-252). Kind: pointer.
   - C7. Walk still refuses the valid POPL 2019 example of three generic declarations (R-539). Subject: walk: load checks of overloads. Kind: defect (R-539).
   - C8. Gated by `ComprisesMeetWalk.fss`, `GenericBesidePlain*.fss`. Kind: tests.
2. Overlaps: C1, C3: F-252 [reads the pair again on its declared domains], F-375 [generic beside a plain one], F-257, F-274 [equal declared domains refused]; skill interpreter.md:61 (scout). C2: F-145 [`comprises` read for coverage, P-147], F-76 [compiled coverage check for the Meet Rule]. C4: F-258 [exclusion over the whole parameter type], F-274. C7: F-252, F-174 [R-539].
3. Checks: C8 cites a thing that is gone or moved: `GenericBesidePlain*` is found only under `compiler_tests/`, none under `tests/` (stale; scout). Rest sound (R-539 agrees). Followups: the skill's "What walk checks" first bullet should be narrowed to C1.
4. Shape: several subjects (walk: load checks of overloads; walk: comprises cover). Title: the two kinds of pair re-read; the body serves it.
~~~

### F-269
- The map's line: F-269 · rewritten in place: "walk: the load check of a family's cover" (owner F-27) · cut: detail 4; history 3 · defects: R-342 (1); R-341 (2); R-342 (5) · refreshed.
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: W-cover "walk: the load check of a family's cover", owner F-27 (claims 1, 2, 3, 4, 5, 6, 7).
- Claims to move out of the entry, by kind: history 3; detail 4.
- Defect: claim 1, ledger row 342.
- Defect: claim 2, ledger row 341.
- Defect: claim 5, ledger row 342.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (in this chunk), F-27 (in this chunk), F-155 (in this chunk), F-159 (not in this chunk, chunk arrays), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-253 (in this chunk), F-257 (in this chunk), F-258 (in this chunk), F-274 (in this chunk), F-275 (in this chunk), F-277 (in this chunk), F-296 (in this chunk), F-318 (in this chunk), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-405 (in this chunk).
- Group of overlap O9, "The cold-cache check of library operators": a program's declarations of a library operator checked only with a cold cache (R-341); with F-119 (not in this chunk, chunk arrays), F-151 (not in this chunk, chunk arrays), F-155 (in this chunk), F-318 (in this chunk).
- Group of overlap O54, "String concatenation": the || routes and depth 0; with F-249 (not in this chunk, chunk arrays), F-259 (not in this chunk, chunk numerals), F-276 (not in this chunk, chunk arrays), F-343 (not in this chunk, chunk numerals).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role history, fate cut
  - claim 4: role evidence, fate cut
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-269, "Under walk, a program's declarations of a library operator name are checked against the library's only when ..."

1. Claims
   - C1. Under walk, a program's declarations of a library operator name are checked against the library's only when there are two or more, and only on a cold cache. Subject: walk: load checks of overloads. Kind: defect (R-342).
   - C2. Two or more can be refused beside the library's generic declarations even where more specific. Subject: walk: load checks of overloads. Kind: defect (R-341).
   - C3. It refused C4's former `MAX` pair, which C4 dropped for F-119's scalar extension. Kind: history.
   - C4. It refuses the `Matrix`-specialised `×` of `elemwise_nat_probe.fss` (F-155). Subject: walk: load checks of overloads. Kind: detail.
   - C5. Walk writes a component to its cache before the check and skips it on read-back, so a refusal appears once, on a cold cache. Subject: walk: caches and load checks. Kind: defect (R-342).
   - C6. The check runs only when walk analyses the library again; deleting the program's entries does not bring it back. Subject: walk: caches and load checks. Kind: property.
   - C7. So a test that depends on this check must run from an empty cache. Subject: walk: caches and load checks. Kind: property.
2. Overlaps: C1, C5: F-119 ["checks such overloads against the library's only on a cold cache (F-269)"]. C2-C4: F-155 [R-341, `elemwise_nat_probe`, refused at load], F-119. C5: F-276 [R-342, other context]. Searched "cold cache": F-119, F-269.
3. Checks: sound (scout: R-341 FIXED, R-342 NEGATIVE-VERIFIED, agree).
4. Shape: several subjects (load check of overloads; caches and load checks), mostly a defect. Title: checked only at two or more and on a cold cache; the body serves it.
~~~

### F-291
- The map's line: F-291 · rewritten in place: "the checker: the default bound Any" (owner F-296) · defects: R-339 (2); R-1056 (3); R-470 (8) · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: C-any "the checker: the default bound Any", owner F-296 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Defect: claim 2, ledger row 339.
- Defect: claim 3, ledger row 1056.
- Defect: claim 8, ledger row 470.
- Group of overlap O15, "The default bound Any": the compile command's bound Any (Shell.java:378) and its runs; with F-289 (not in this chunk, chunk export), F-292 (in this chunk), F-296 (in this chunk).
- Group of overlap O39, "R-470": a static argument checked against its bound, where clauses; with F-70 (not in this chunk, chunk comprises), F-244 (not in this chunk, chunk comprises), F-250 (not in this chunk, chunk comprises), F-256 (not in this chunk, chunk comprises).
- Group of overlap O83, "Tuples": tuple bindings, tuple parameters, arrays of rank 2 and 3 (R-1054, R-1056); with F-58 (not in this chunk, chunk runtime), F-89 (not in this chunk, chunk arrays), F-91 (not in this chunk, chunk arrays), F-369 (not in this chunk, chunk classes), F-378 (not in this chunk, chunk classes), F-393 (not in this chunk, chunk classes), F-398 (not in this chunk, chunk classes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: role evidence, fate stays
  - claim 8: role condition, fate stays
  - claim 9: fate stays
  - claim 10: role evidence, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-291, "With the bound `Any`, the compiled path compiles, loads and runs generics at tuple and arrow static arguments ..."

1. Claims
   - C1. With the bound `Any`, the compiled path compiles, loads and runs generics at tuple and arrow static arguments as with `extends Any` written. Subject: the compiled runtime: tuple and arrow generics. Kind: property.
   - C2. `()` fails whatever the bound (R-339). Subject: the compiled runtime: tuple and arrow generics. Kind: defect (R-339).
   - C3. A generic operator whose one parameter has the type parameter's type fails applied to a tuple (R-1056). Subject: the compiled runtime: tuple and arrow generics. Kind: defect (R-1056).
   - C4. Measured once over these shapes; the loader made the same classes and the jars read the same under `javap`. Kind: detail.
   - C5. So the switch to `Any` costs the run time no work for these shapes; its test cost is F-292. Subject: the compiled runtime: tuple and arrow generics. Kind: property.
   - C6. A generic dotted method with one tuple-typed parameter runs (R-832, fixed since). Kind: history.
   - C7. Not run: several shapes (the one library's own instantiations, longer and nested tuples, ...). Subject: the compiled runtime: tuple and arrow generics. Kind: plan.
   - C8. With `extends Object` written they are refused or pass unchecked (R-470). Subject: the checker: static arguments against bounds. Kind: defect (R-470).
   - C9. The compile command's bound is `Any` (`Shell.java:378`). Subject: the checker: default bound Any. Kind: property.
   - C10. No gated test. Kind: detail.
2. Overlaps: C1, C5: F-292 [tracks pass under the bound `Any`], F-289 [distance stage under the bound `Any`]. C2: none found (searched "R-339"). C3: F-378 [row 1056]. C6: F-296 [row 832]. C8: F-70, F-244, F-250, F-256 [R-470]. C9: F-296 [bounds an unbounded type parameter by `Any`, `Shell.java:378`], F-289, F-34, F-49, F-174 ["bound `Any`"].
3. Checks: sound (scout: R-339, R-1056, R-470 NEGATIVE-VERIFIED and 832 FIXED agree; `Shell.java:378` agrees).
4. Shape: several subjects (tuple and arrow generics; static arguments against bounds; default bound). Title: generics at tuples and arrows run under `Any`, with two failures; the body serves it.
~~~

### F-49
- The map's line: F-49 · rewritten in place: "walk: dispatch on declared domains" (owner F-26) · check: cites a thing that is gone · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: W-domains "walk: dispatch on declared domains", owner F-26 (claims 1, 2); L-fill "the library: fill and tabulate", owner F-158 (claims 3).
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-27 (in this chunk), F-44 (not in this chunk, chunk comprises), F-50 (in this chunk), F-75 (in this chunk), F-80 (in this chunk), F-142 (in this chunk), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-257 (in this chunk), F-274 (in this chunk), F-296 (in this chunk), F-361 (not in this chunk, chunk integers), F-376 (not in this chunk, chunk sizes), F-405 (in this chunk).
- Group of overlap O87, "Fill and tabulate": at Vector and Matrix; with F-158 (not in this chunk, chunk arrays), F-264 (not in this chunk, chunk arrays).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role condition, fate stays
  - claim 3: fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-49 "Under walk, a value form and a function form of one name"

Claims:
1. Under walk, a value form and a function form of one name are chosen by the argument's run-time type, so with element type `Any` a function goes to the function form. *walk: dispatch on run-time types* | property
2. The checker refuses such a pair under the bound `Any`. *the checker: bound Any* | property
3. The one library has no such pair: `fill` takes a value and `tabulate` a function. *the library: fill and tabulate* | pointer (F-158)

Overlap:
- 1: none found. Searched "value form", "FillBoxAny".
- 2: F-174 (both paths refuse overloading a single parameter typed by a parameter with the bound `Any`). Searched "bound `Any`", "checkBoundAny".

Checks: the probe `FillBoxAny` is not in the tree: cites a thing that is gone (SC, F-49; S1).

Shape: several subjects (walk: dispatch on run-time types; the checker: bound Any). Title: walk chooses by run-time type; the body serves it.
~~~

### F-50
- The map's line: F-50 · stays as it is: "the checker: the overloading rules" (owner F-75).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: C-over "the checker: the overloading rules", owner F-75 (claims 1, 2, 3); G-tmpl "the code generator: template dispatchers and generic arms", owner F-136 (claims 4); C-sizes "the checker: sizes", owner F-67 (claims 5).
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-27 (in this chunk), F-44 (not in this chunk, chunk comprises), F-49 (in this chunk), F-75 (in this chunk), F-80 (in this chunk), F-142 (in this chunk), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-257 (in this chunk), F-274 (in this chunk), F-296 (in this chunk), F-361 (not in this chunk, chunk integers), F-376 (not in this chunk, chunk sizes), F-405 (in this chunk).
- Group of overlap O25, "Sizes in the checker": nat and int parameters checked, 'Could not infer static argument', R-400; with F-20 (not in this chunk, chunk sizes), F-38 (not in this chunk, chunk sizes), F-67 (not in this chunk, chunk sizes), F-68 (not in this chunk, chunk sizes), F-69 (not in this chunk, chunk sizes), F-146 (not in this chunk, chunk sizes), F-176 (not in this chunk, chunk sizes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-50 "The compiled checker lets overloads differ in static parameters"

Claims:
1. The checker lets overloads differ in static parameters, as the OOPSLA 2011 model does and the specification states. *the checker: overloading rules* | property
2. It refuses as ambiguous only pairs it cannot prove unambiguous: pairs over open traits, and pairs that exclude only through the exclusion rule and a bound, as `CAP` on `ScalarRange` beside `Range2D`. *the checker: overloading rules* | property
3. It refuses some pairs the paper accepts, by its Return Type Rule and its positional rule. *the checker: overloading rules* | pointer (F-75)
4. Two generic arms on a bare type variable fail compiled (R-537). *the compiled runtime: generic arms* | pointer (F-174)
5. Walk runs an arm whose size the call leaves unfixed, where the checker drops it or refuses the call (R-400). *the checker: sizes* | pointer (F-69)

Overlap:
- 1: F-174 (the specification's 2011 model), F-26, F-252 (walk's side). Searched "static parameters", "P-45".
- 2: none found. Searched "open traits", "ScalarRange".

Checks: R-537, R-400 NEGATIVE-VERIFIED, agree (S1). No SC finding.

Shape: one subject (the checker: overloading rules), with three pointers. Title: overloads may differ in static parameters; the body serves it.
~~~

### F-75
- The map's line: F-75 · rewritten in place: "the checker: the overloading rules" (owner) · defects: R-1048 (7) · check: false today · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-over "the checker: the overloading rules", owner F-75 (claims 1, 2, 3, 4, 5, 6, 7, 9); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 8).
- Defect: claim 7, ledger row 1048.
- Today's checks: false today.
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-27 (in this chunk), F-44 (not in this chunk, chunk comprises), F-49 (in this chunk), F-50 (in this chunk), F-80 (in this chunk), F-142 (in this chunk), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-257 (in this chunk), F-274 (in this chunk), F-296 (in this chunk), F-361 (not in this chunk, chunk integers), F-376 (not in this chunk, chunk sizes), F-405 (in this chunk).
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

### F-76
- The map's line: F-76 · split: keeps "the checker: the overloading rules" (owner F-75) · parts: "the code generator: casts of self and intersection receivers" (6) to F-377; "the checker: comprises clauses and closed traits" (7) to F-72 · defects: R-546 (3); R-559 (6); R-487 (7); R-547 (8) · check: a ledger row's status disagrees · refreshed (was rewritten).
- Shape: several subjects. Disposition: split.
- Subjects of its claims: C-over "the checker: the overloading rules", owner F-75 (claims 1, 2, 3, 4, 8, 9); G-selfcast "the code generator: casts of self and intersection receivers", owner F-377 (claims 5, 6); C-compr "the checker: comprises clauses and closed traits", owner F-72 (claims 7).
- A part goes to another entry: claim 6, subject "the code generator: casts of self and intersection receivers", owner F-377, to F-377 (not in this chunk, chunk comprises).
- A part goes to another entry: claim 7, subject "the checker: comprises clauses and closed traits", owner F-72, to F-72 (not in this chunk, chunk comprises).
- Defect: claim 3, ledger row 546.
- Defect: claim 6, ledger row 559.
- Defect: claim 7, ledger row 487.
- Defect: claim 8, ledger row 547.
- Today's checks: a ledger row's status disagrees.
- Group of overlap O6, "The value-level reading of comprises": R-487, R-489, R-490, R-546, R-547 and R-407: generic subtraits, the tower closure and coverage; with F-29 (not in this chunk, chunk comprises), F-46 (not in this chunk, chunk comprises), F-62 (not in this chunk, chunk comprises), F-72 (not in this chunk, chunk comprises), F-121 (not in this chunk, chunk comprises), F-145 (in this chunk), F-171 (not in this chunk, chunk comprises), F-175 (not in this chunk, chunk comprises).
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (not in this chunk, chunk inference), F-55 (not in this chunk, chunk inference), F-73 (not in this chunk, chunk inference), F-78 (not in this chunk, chunk inference), F-84 (not in this chunk, chunk arrays), F-92 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (not in this chunk, chunk inference), F-138 (not in this chunk, chunk integers), F-141 (not in this chunk, chunk inference), F-143 (not in this chunk, chunk inference), F-173 (not in this chunk, chunk inference), F-271 (not in this chunk, chunk inference), F-273 (not in this chunk, chunk inference).
- Group of overlap O38, "Intersection types and coverage": the Meet Rule by coverage, the intersection, R-546, R-547; with F-175 (not in this chunk, chunk comprises), F-227 (not in this chunk, chunk comprises), F-384 (not in this chunk, chunk sizes), F-386 (not in this chunk, chunk comprises), F-408 (not in this chunk, chunk export).
- Group of overlap O63, "Candidate order and hashes": the linear extension, identity hashes, order of emitted code; with F-108 (not in this chunk, chunk export), F-232 (not in this chunk, chunk export), F-334 (not in this chunk, chunk export), F-354 (not in this chunk, chunk export), F-377 (not in this chunk, chunk comprises), F-396 (not in this chunk, chunk runtime), F-408 (not in this chunk, chunk export).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role claim, fate move F-377
  - claim 7: role claim, fate move F-72
  - claim 8: fate stays
  - claim 9: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-76 "The compiled checker accepts the specification's `comprises` example of the Meet Rule"

Claims:
1. The checker accepts the specification's `comprises` example of the Meet Rule by a coverage check used only in overload checking (P-60). *the checker: Meet Rule by coverage* | property
2. It types a call whose argument lies between closed traits and their listed types by the intersection of its most specific declarations' return types, when they tie without coercion. *the checker: Meet Rule by coverage* | property
3. Coverage refuses a pair when a declaration has static parameters (R-546). *the checker: Meet Rule by coverage* | defect (R-546)
4. It takes the intersection only where the tied and more specific declarations have no static parameters; F-408 gives the other ties. *the checker: Meet Rule by coverage* | property (pointer)
5. A method call on a value typed by the intersection runs on the chosen conjunct (F-386). *the code generator: intersection receivers* | pointer
6. A generic declaration instantiated at an intersection type dies as it loads (R-559). *the compiled runtime: intersection types* | defect (R-559)
7. The checker checks `comprises` only at the closed trait's immediate subtypes (R-487). *the checker: comprises clauses* | defect (R-487)
8. Its verdict can depend on the components compiled before it in the same JVM (R-547). *the checker: Meet Rule by coverage* | defect (R-547)
9. `*Comprises*`, `*CoverageReturn*`. *the checker: Meet Rule by coverage* | tests

Overlap:
- 1, 2: F-175 (the specification reads `comprises` at the level of values; the intersection), F-27, F-408, F-386. Searched "P-60", "coverage", "intersection".
- 3, 8: F-175 (R-546, R-547). Searched "row 546", "row 547".
- 6: F-78 (R-559). Searched "row 559".
- 7: F-72, F-171, F-175 (R-487). Searched "row 487".

Checks: tests found; the specification's section and label found (S2). The entry calls R-487, R-546, R-547, R-559 open; R-547 is CONTESTED: a ledger row's status disagrees (SC, F-76; S2).

Shape: several subjects (the checker: Meet Rule by coverage; the checker: comprises clauses; the compiled runtime: intersection types). Title: the coverage check and the intersection typing; the defects are beside it, and three repeat F-175.
~~~

### F-77
- The map's line: F-77 · rewritten in place: "the checker: the overloading rules" (owner F-75) · defects: R-555, R-589 (4) · check: a ledger row's status disagrees · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-over "the checker: the overloading rules", owner F-75 (claims 1, 2, 3, 4, 5).
- Defect: claim 4, ledger rows 555, 589.
- Today's checks: a ledger row's status disagrees.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role condition, fate stays
  - claim 4: role requirement, fate stays
  - claim 5: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-77 "The one library repairs its refused overload families with its own exclusions"

Claims:
1. The one library repairs its refused overload families with its own exclusions (P-45). *the library: overload families* | property
2. The checker accepts its `seq` pairs by the rule for functional methods. *the checker: overloading rules* | pointer (F-80)
3. `StandardMin`, `StandardMax`, `SequentialGenerator`, `FilterGenerator` exclude `HasRank`, `String` excludes `AnyMultiplicativeRing`, `TotalComparison` extends `StandardMinMax` (P-98). *the library: overload families* | detail
4. Marker traits instead would give two ordered types several minimal common supertypes, which walk mishandles (R-555, R-589). *walk: several minimal supertypes* | defect (R-555, R-589)
5. `LibraryOverloadFamilies.fss`. *the library: overload families* | tests

Overlap:
- 1, 3: F-44 (`TotalComparison extends StandardMinMax`), F-286 (`String`'s `excludes` clause). Searched "HasRank", "TotalComparison", "AnyMultiplicativeRing".
- 4: F-141 (R-589). Searched "row 589", "row 555".

Checks: test found; R-555 CONTESTED, 589 NEGATIVE-VERIFIED (S2). R-555 was not called contested; it now is: a ledger row's status disagrees; the scout and the writer disagree (SC, F-77).

Shape: one subject (the library: overload families). Title: repairs by exclusions; the body serves it.
~~~

### F-80
- The map's line: F-80 · rewritten in place: "the checker: the overloading rules" (owner F-75) · defects: R-570 (4) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-over "the checker: the overloading rules", owner F-75 (claims 1, 2, 3, 4, 5, 6, 7).
- Defect: claim 4, ledger row 570.
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-27 (in this chunk), F-44 (not in this chunk, chunk comprises), F-49 (in this chunk), F-50 (in this chunk), F-75 (in this chunk), F-142 (in this chunk), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-257 (in this chunk), F-274 (in this chunk), F-296 (in this chunk), F-361 (not in this chunk, chunk integers), F-376 (not in this chunk, chunk sizes), F-405 (in this chunk).
- Group of overlap O29, "The overloading memo": whether the memo keeps every input or hides errors across traits; with F-43 (not in this chunk, chunk export).
- Group of overlap O43, "The Meet Rule and cover at load": the cover search on both paths; with F-7 (not in this chunk, chunk harness), F-27 (in this chunk), F-88 (not in this chunk, chunk classes), F-142 (in this chunk), F-145 (in this chunk), F-245 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role condition, serves 1, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role condition, serves 1, fate stays
  - claim 7: role evidence, serves 1, 3, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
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
~~~

### F-245
- The map's line: F-245 · merged into F-281: its lasting claim, every operator checked, is F-281's; the rest is the breakdown of one run · cut: detail 4; history 1, 3, 6 · defects: R-611 (5) · check: beyond its support · refreshed.
- Shape: mostly history or plan. Disposition: merged. Merged into F-281 (in this chunk): its lasting claim, every operator checked, is F-281's; the rest is the breakdown of one run.
- Subjects of its claims: H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 1, 4); C-over "the checker: the overloading rules", owner F-75 (claims 2, 7); H-stages "the gate: how the count and distance stages run", owner F-111 (claims 3); W-cover "walk: the load check of a family's cover", owner F-27 (claims 5, 6).
- Claims to move out of the entry, by kind: history 1, 3, 6; detail 4.
- Defect: claim 5, ledger row 611.
- Today's checks: beyond its support.
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (not in this chunk, chunk export), F-43 (not in this chunk, chunk export), F-53 (not in this chunk, chunk export), F-54 (not in this chunk, chunk export), F-61 (not in this chunk, chunk runtime), F-66 (not in this chunk, chunk export), F-111 (not in this chunk, chunk export), F-281 (in this chunk), F-285 (not in this chunk, chunk inference), F-287 (not in this chunk, chunk export), F-288 (not in this chunk, chunk export), F-289 (not in this chunk, chunk export), F-290 (not in this chunk, chunk export), F-295 (not in this chunk, chunk export), F-296 (in this chunk).
- Group of overlap O40, "Library meets and the full check of operators": every operator checked, the 191 errors split, Index; with F-81 (not in this chunk, chunk arrays), F-82 (not in this chunk, chunk arrays), F-259 (not in this chunk, chunk numerals), F-276 (not in this chunk, chunk arrays), F-277 (in this chunk), F-278 (not in this chunk, chunk arrays), F-281 (in this chunk).
- Group of overlap O43, "The Meet Rule and cover at load": the cover search on both paths; with F-7 (not in this chunk, chunk harness), F-27 (in this chunk), F-80 (in this chunk), F-88 (not in this chunk, chunk classes), F-142 (in this chunk), F-145 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role history, fate cut
  - claim 2: fate move F-281
  - claim 3: role history, fate cut
  - claim 4: role history, fate cut
  - claim 5: fate move F-281
  - claim 6: role history, fate cut
  - claim 7: fate move F-281
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-245 "With every symbolic operator checked for overloading, the compiled checker finds 5 errors"

1. With every symbolic operator checked, the checker found 5 library errors on climb batch 21's first run's code, where the base gave 191. — *the harness and the gate: distance and count*; kind: **history**; checks: stale: a measurement without its bounds (beyond its support).
2. The checker checks every operator, so the distance stage is this check; it gives 0 since batch 22. — *the checker: operator overloading check*; kind: **property**; overlap: F-281 ("So the distance stage is the full check of F-245"), F-53; checks: `distance.txt` `#total 0` (scout).
3. The 191 came from a full-check stage, a copy of the checker whose edits no longer match the tree; it caught the `AnyList` crash on `||` (R-809). — *the tools: full-check stage*; kind: **history**; checks: R-809 FIXED (scout).
4. Of the 186 beyond the 5, the known fixes clear 54 (F-276), the index bound 124 (F-278) and the exclusion test 8 (F-277); together nothing comes. — *the harness and the gate: distance and count*; kind: **detail**; checks: stale: holds for batch 21's base, the 8 cited to P-157 (beyond its support).
5. Walk's meet check skips symbolic operators (R-611). — *walk: load checks of overloading*; kind: **defect** (R-611); overlap: F-142 (walk's Meet Rule check); checks: R-611 NEGATIVE-VERIFIED, agrees (scout).
6. Widened the same way, walk's check refused only `EmptyString`'s `||` (F-142). — *walk: load checks of overloading*; kind: **history**.
7. Detail in five reports. — kind: **pointer**.

- Shape: mostly history or plan.
- Title: claim 1, a measurement of one batch; the body is its breakdown, with claim 2 the only lasting property, which F-281 owns.
~~~

### F-265
- The map's line: F-265 · rewritten in place: "the checker: the default bound Any" (owner F-296) · defects: R-471 (2) · check: beyond its support, unsettled, to investigate · refreshed.
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: C-any "the checker: the default bound Any", owner F-296 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 2, ledger row 471.
- Today's checks: beyond its support; unsettled, to investigate.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role condition, fate stays
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-265 "No static parameter of the interpreter's library is bounded by `Object`"

1. No static parameter of the interpreter's library is bounded by `Object`. — *the library: static parameter bounds*; kind: **property**; overlap: F-291 and F-292 (`extends Object` in compiled tests), F-21; checks: `git grep` prints nothing (scout).
2. Under walk, a tuple, `()` or arrow argument at a type variable bounded by `Object` stops the program with an `InterpreterBug`, not a type error (R-471). — *walk: Object bound*; kind: **defect** (R-471); overlap: none found (searched "R-471", `InterpreterBug`; interpreter.md:136 names R-864 for another `InterpreterBug`); checks: stale: evidence not stated, a probe no longer in the tree (beyond its support); does walk still stop so? (unsettled).
3. The stop needs a written `Object`, since walk installs a written bound before it unifies. — *walk: Object bound*; kind: **property**; overlap: none found; checks: as claim 2.
4. The library's result-only parameters are unbounded, as P-48 decides (F-84). — kind: **pointer**.
5. Six functions write `extends Any`: `cast`, `instanceOf`, `identity`, `shared`, `localize`, `copy`. — *the library: static parameter bounds*; kind: **detail**; checks: lines 33 to 72 found (scout).
6. The specification's examples and the compiler tests write `extends Object`. — *the specification: static parameter bounds*; kind: **property**; overlap: F-292 (compiled tests that write `T extends Object`); checks: not checked (scout).
7. R-471 has no test; evidence by `git grep`. — kind: **detail**; checks: R-471 has reproducer `none` (scout).
8. Detail in `rung-result-bounds/REPORT.md` section 10. — kind: **pointer**.

- Shape: several subjects (the library: static parameter bounds; walk: Object bound), mostly a defect.
- Title: claims 1 and 2; the body serves it, but the walk defect is unsupported today.
~~~

### F-277
- The map's line: F-277 · rewritten in place: "the checker: the overloading rules" (owner F-75) · cut: history 6 · defects: R-786 (7); R-713 (8) · check: cites a thing that is gone · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-over "the checker: the overloading rules", owner F-75 (claims 1, 2, 3, 4, 5, 7, 8, 10, 11); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 6); W-cover "walk: the load check of a family's cover", owner F-27 (claims 9).
- Claims to move out of the entry, by kind: history 6.
- Defect: claim 7, ledger row 786.
- Defect: claim 8, ledger row 713.
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (in this chunk), F-27 (in this chunk), F-155 (in this chunk), F-159 (not in this chunk, chunk arrays), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-253 (in this chunk), F-257 (in this chunk), F-258 (in this chunk), F-269 (in this chunk), F-274 (in this chunk), F-275 (in this chunk), F-296 (in this chunk), F-318 (in this chunk), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-405 (in this chunk).
- Group of overlap O40, "Library meets and the full check of operators": every operator checked, the 191 errors split, Index; with F-81 (not in this chunk, chunk arrays), F-82 (not in this chunk, chunk arrays), F-245 (in this chunk), F-259 (not in this chunk, chunk numerals), F-276 (not in this chunk, chunk arrays), F-278 (not in this chunk, chunk arrays), F-281 (in this chunk).
- Group of overlap O48, "Self types": C[\X\] & X, casts of self, getters (R-713, R-786); with F-225 (not in this chunk, chunk comprises), F-227 (not in this chunk, chunk comprises), F-258 (in this chunk), F-318 (in this chunk), F-377 (not in this chunk, chunk comprises), F-385 (not in this chunk, chunk sizes), F-394 (not in this chunk, chunk classes), F-406 (not in this chunk, chunk classes), F-408 (not in this chunk, chunk export).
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

### F-281
- The map's line: F-281 · split: keeps "the checker: the overloading rules" (owner F-75) · parts: "the checker: the export check and types taken from the api" (4) to F-282; "the checker: imports" (5-7) to a new entry; "the checker: where clauses and conditional extension" (8) to F-250 · cut: property 2, 10 · defects: R-813 (6); R-814 (7) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: C-over "the checker: the overloading rules", owner F-75 (claims 1, 3, 11, 12); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 2, 10); C-export "the checker: the export check and types taken from the api", owner F-282 (claims 4); C-imports "the checker: imports", owner new (claims 5, 6, 7); C-where "the checker: where clauses and conditional extension", owner F-250 (claims 8); C-compr "the checker: comprises clauses and closed traits", owner F-72 (claims 9).
- A part goes to another entry: claim 4, subject "the checker: the export check and types taken from the api", owner F-282, to F-282 (not in this chunk, chunk export).
- A part goes to another entry: claims 5, 6, 7, subject "the checker: imports", owner new, to a new entry (not in this chunk).
- A part goes to another entry: claim 8, subject "the checker: where clauses and conditional extension", owner F-250, to F-250 (not in this chunk, chunk comprises).
- Claims to move out of the entry, by kind: property 2, 10.
- Defect: claim 6, ledger row 813.
- Defect: claim 7, ledger row 814.
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (not in this chunk, chunk export), F-43 (not in this chunk, chunk export), F-53 (not in this chunk, chunk export), F-54 (not in this chunk, chunk export), F-61 (not in this chunk, chunk runtime), F-66 (not in this chunk, chunk export), F-111 (not in this chunk, chunk export), F-245 (in this chunk), F-285 (not in this chunk, chunk inference), F-287 (not in this chunk, chunk export), F-288 (not in this chunk, chunk export), F-289 (not in this chunk, chunk export), F-290 (not in this chunk, chunk export), F-295 (not in this chunk, chunk export), F-296 (in this chunk).
- Group of overlap O40, "Library meets and the full check of operators": every operator checked, the 191 errors split, Index; with F-81 (not in this chunk, chunk arrays), F-82 (not in this chunk, chunk arrays), F-245 (in this chunk), F-259 (not in this chunk, chunk numerals), F-276 (not in this chunk, chunk arrays), F-277 (in this chunk), F-278 (not in this chunk, chunk arrays).
- Group of overlap O46, "Where clauses": the three forms the checker builds (R-470, R-748, R-752, R-773, R-774); with F-70 (not in this chunk, chunk comprises), F-181 (not in this chunk, chunk classes), F-244 (not in this chunk, chunk comprises), F-250 (not in this chunk, chunk comprises), F-251 (not in this chunk, chunk comprises), F-255 (not in this chunk, chunk comprises), F-256 (not in this chunk, chunk comprises), F-320 (not in this chunk, chunk classes).
- Group of overlap O56, "The export check and abstract members": the rule, R-834, R-839, R-842, the abstract members counted; with F-63 (not in this chunk, chunk export), F-83 (not in this chunk, chunk arrays), F-282 (not in this chunk, chunk export), F-286 (not in this chunk, chunk export), F-287 (not in this chunk, chunk export), F-288 (not in this chunk, chunk export), F-294 (not in this chunk, chunk export), F-297 (not in this chunk, chunk export).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate cut
  - claim 3: role mechanism, fate stays
  - claim 4: role claim, fate move F-282
  - claim 5: role claim, fate move a new entry
  - claim 6: role claim, fate move a new entry
  - claim 7: role claim, fate move a new entry
  - claim 8: role claim, fate move F-250
  - claim 9: fate stays
  - claim 10: fate cut
  - claim 11: role evidence, fate stays
  - claim 12: fate stays
- Its claims, from claims-checker-4.md, word for word:

~~~
## F-281 "The compiled checker checks the overloading of every operator, symbolic ones included"

1. The checker checks the overloading of every operator, symbolic ones included. — *the checker: operator overloading check*; kind: **property**; overlap: F-245 ("The checker checks every operator (F-281)"), F-81 ("the checker checks every operator (F-281)"), F-278; checks: `OverloadingChecker.scala:828` `isCheckedName` (scout).
2. With them checked, the distance and count are 0, with no crash. — *the harness and the gate: distance and count*; kind: **property**; overlap: F-53 (the current values); checks: sound (scout).
3. Its three loops read `isCheckedName`, which admits every operator. — *the checker: operator overloading check*; kind: **detail**; checks: sound (scout).
4. The export check reads every operator too, each under its declared name only (F-287). — *the checker: export check*; kind: **property**; overlap: F-287 (same, "It admits a name by `isCheckedName`"); checks: sound (scout).
5. An on-demand import adds an api's declarations once and leaves out an `except`-listed name. — *the checker: imports*; kind: **property**; overlap: none found (searched "on-demand", `except`); checks: sound (scout).
6. The check still reads an on-demand api's declaration of a name imported by name from another api (R-813). — *the checker: imports*; kind: **defect** (R-813); overlap: none found (searched "R-813"); checks: R-813 NEGATIVE-VERIFIED (scout).
7. An `except` that lists an operator leaves it imported on both paths (R-814). — *the checker: imports*; kind: **defect** (R-814); overlap: none found (searched "R-814"); checks: R-814 NEGATIVE-VERIFIED (scout).
8. Outside its trait, a self type whose `comprises` lists types at a `where` variable is read as the trait type (`selfComprised`), so `AnyList`'s `||` is checked. — *the checker: where clauses*; kind: **property**; overlap: none found (searched `selfComprised`); checks: found in `TypeAnalyzer.scala` (scout).
9. Such a program also compiles where a listed generic type gives a member's body (R-812, fixed; F-384). — *the code generator: comprises clauses*; kind: **pointer**; checks: R-812 FIXED (scout).
10. So the distance stage is the full check of F-245. — *the harness and the gate: distance and count*; kind: **property**; overlap: F-245 (same); checks: sound (scout).
11. Gated by five `compiler_tests` and the stages. — kind: **tests**; checks: found (scout).
12. Detail in `rung-symbolic-check` report and batch 28's review. — kind: **pointer**.

- Shape: several subjects (the checker: operator overloading check; the checker: imports; the checker: where clauses).
- Title: claims 1 and 2; the import rows (claims 5 to 7) and the `selfComprised` reading answer other questions.
~~~

### F-292
- The map's line: F-292 · merged into F-296: one run under F-296's bound · cut: history 1-3 · check: cites a thing that is gone, false today · refreshed.
- Shape: mostly history or plan. Disposition: merged. Merged into F-296 (in this chunk): one run under F-296's bound.
- Subjects of its claims: R-one "the compiled runtime: the one library on the compiled path", owner F-396 (claims 1); C-any "the checker: the default bound Any", owner F-296 (claims 2, 4, 5, 6, 7); P-compsys "the repository: CompilerSystem and the compiler's prelude", owner F-293 (claims 3).
- Claims to move out of the entry, by kind: history 1, 2, 3.
- Today's checks: cites a thing that is gone or moved; false today.
- Group of overlap O15, "The default bound Any": the compile command's bound Any (Shell.java:378) and its runs; with F-289 (not in this chunk, chunk export), F-291 (in this chunk), F-296 (in this chunk).
- Group of overlap O57, "CompilerSystem": the fourth file of the compiler's library; with F-293 (not in this chunk, chunk natives), F-321 (not in this chunk, chunk natives).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role history, fate cut
  - claim 2: role history, fate cut
  - claim 3: role history, fate cut
  - claim 4: role evidence, fate move F-296
  - claim 5: fate move F-296
  - claim 6: fate move F-296
  - claim 7: fate move F-296
- Its claims, from claims-checker-4.md, word for word:

~~~
## F-292 "Under the compile command's bound `Any`, the compiled test tracks pass"

1. Under the bound `Any` the compiled test tracks pass: library 86, othercompiler 263, compiler 1318, on rung B's tree. — *the harness and the gate: compiled tracks*; kind: **history** (one run of one tree); checks: counts not re-run (scout).
2. The ten tests that pinned the bound `Object` keep their values respelled. — *the checker: implicit bound Any*; kind: **history**.
3. The 23 `.test` files that import `CompilerSystem` pass. — *the repository: CompilerSystem*; kind: **history**; checks: stale: 0 `.test` files name it, 27 `.fss` do (false today).
4. `XXXImplicitBoundAny` was promoted to `ImplicitBoundAny`; `XXX6bu`, `XXX6bv`, `XXXInferCallArgumentControls` pin the new text; four `comprises` tests write `where [\E\]`. — kind: **tests**; checks: stale: `XXXImplicitBoundAny` not found, only `ImplicitBoundAny` (cites a thing that is gone, as a promotion).
5. `XXXOverrideGenericReturnTypeNotSubtype` writes `T extends Object` since under `Any` its override overrides nothing, which the checker refuses (F-400). — *the checker: implicit bound Any*; kind: **property**; overlap: F-400 ("the checker refuses an `override` that overrides nothing"); checks: test found (scout).
6. `CoercionGenericFnCompiledRungC` writes `T extends Object` for the prelude's `||` at `Object` until the switch-over. — *the checker: implicit bound Any*; kind: **property**; overlap: F-296 (prelude's `||`, `print`, `println` at `Object`); checks: test found (scout).
7. Detail in `rung-bound-any` report sections 2 and 9. — kind: **pointer**.

- Shape: mostly history or plan.
- Title: claim 1 with the respelled tests; the body is the record of one landing's tests. F-291 cites it (scout).
~~~

### F-296
- The map's line: F-296 · rewritten in place: "the checker: the default bound Any" (owner) · defects: R-339, R-832 (7) · check: false today · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-any "the checker: the default bound Any", owner F-296 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 7, ledger rows 339, 832.
- Today's checks: false today.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (in this chunk), F-27 (in this chunk), F-155 (in this chunk), F-159 (not in this chunk, chunk arrays), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-253 (in this chunk), F-257 (in this chunk), F-258 (in this chunk), F-269 (in this chunk), F-274 (in this chunk), F-275 (in this chunk), F-277 (in this chunk), F-318 (in this chunk), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-405 (in this chunk).
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-27 (in this chunk), F-44 (not in this chunk, chunk comprises), F-49 (in this chunk), F-50 (in this chunk), F-75 (in this chunk), F-80 (in this chunk), F-142 (in this chunk), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-257 (in this chunk), F-274 (in this chunk), F-361 (not in this chunk, chunk integers), F-376 (not in this chunk, chunk sizes), F-405 (in this chunk).
- Group of overlap O15, "The default bound Any": the compile command's bound Any (Shell.java:378) and its runs; with F-289 (not in this chunk, chunk export), F-291 (in this chunk), F-292 (in this chunk).
- Group of overlap O21, "Library selection and the one library compiled": FORTRESS_LIBRARY=one, the fourteen compiled to jars, the departures by row (1098, 1101, 1103, 1137); with F-9 (not in this chunk, chunk runtime), F-34 (not in this chunk, chunk runtime), F-288 (not in this chunk, chunk export), F-293 (not in this chunk, chunk natives), F-336 (not in this chunk, chunk natives), F-352 (not in this chunk, chunk runtime), F-353 (not in this chunk, chunk runtime), F-381 (not in this chunk, chunk runtime), F-388 (not in this chunk, chunk integers), F-390 (not in this chunk, chunk runtime), F-396 (not in this chunk, chunk runtime), F-404 (not in this chunk, chunk harness), F-410 (not in this chunk, chunk runtime).
- Group of overlap O28, "The checker count and the distance": the values at the last gate, the fourteen against the twelve, how the stages run; with F-42 (not in this chunk, chunk export), F-43 (not in this chunk, chunk export), F-53 (not in this chunk, chunk export), F-54 (not in this chunk, chunk export), F-61 (not in this chunk, chunk runtime), F-66 (not in this chunk, chunk export), F-111 (not in this chunk, chunk export), F-245 (in this chunk), F-281 (in this chunk), F-285 (not in this chunk, chunk inference), F-287 (not in this chunk, chunk export), F-288 (not in this chunk, chunk export), F-289 (not in this chunk, chunk export), F-290 (not in this chunk, chunk export), F-295 (not in this chunk, chunk export).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-checker-4.md, word for word:

~~~
## F-296 "`fortress compile` bounds a type parameter declared without a bound by `Any`, as walk does"

1. `fortress compile` bounds a type parameter declared without a bound by `Any`, as walk does (P-42). — *the checker: implicit bound Any*; kind: **property**; overlap: F-289 (same switch), SKILL.md ("An unbounded type parameter is bounded by `Any`"); checks: `Shell.java:378` agrees (scout).
2. The twelve commands of `Shell.java:411-469` that call `useCompilerLibraries()`, named, read an empty `extends` as `Any`. — *the checker: implicit bound Any*; kind: **detail**; checks: stale: 11 call lines lie in 411-469, 12 with :471 (false today).
3. Tuple and arrow static arguments compile. — *the code generator: implicit bound Any*; kind: **property**; overlap: F-291 (compiles at tuple and arrow static arguments); checks: sound (scout).
4. The distance stage's default setting reads that line and gives 0 (F-289). — kind: **pointer**.
5. The No Duplicates Rule now refuses `g[\T\](a: T)` beside `g(a: Any)` on the compile command too (R-759). — *the checker: implicit bound Any*; kind: **property**; overlap: F-274 (walk's No Duplicates Rule, R-759); checks: R-759 FIXED (scout).
6. Until the switch-over, a generic that concatenates or prints such a value bounds it by `Object`, for the prelude's `||`, `print`, `println`. — *the checker: implicit bound Any*; kind: **property**; overlap: F-292 (`CoercionGenericFnCompiledRungC` writes `T extends Object` for the prelude's `||`); checks: `CompilerBuiltin.fsi` lines agree (scout).
7. R-339 is reached and stays open; R-832 is fixed. — *the checker: implicit bound Any*; kind: **defect** (R-339); overlap: F-291 (R-339, "`()` fails whatever the bound"); checks: R-339 NEGATIVE-VERIFIED, 832 FIXED (scout).
8. Test: `ImplicitBoundAny`. — kind: **tests**; checks: found (scout).
9. Detail in `rung-bound-any` report. — kind: **pointer**.

- Shape: one subject (the checker: implicit bound Any).
- Title: claim 1; the body serves it.
~~~

### F-142
- The map's line: F-142 · rewritten in place: "walk: the load check of a family's cover" (owner F-27) · defects: R-611 (4) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: W-cover "walk: the load check of a family's cover", owner F-27 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 4, ledger row 611.
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-27 (in this chunk), F-44 (not in this chunk, chunk comprises), F-49 (in this chunk), F-50 (in this chunk), F-75 (in this chunk), F-80 (in this chunk), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-257 (in this chunk), F-274 (in this chunk), F-296 (in this chunk), F-361 (not in this chunk, chunk integers), F-376 (not in this chunk, chunk sizes), F-405 (in this chunk).
- Group of overlap O42, "Override and inheritance": override, provision by inheritance, getters; with F-88 (not in this chunk, chunk classes), F-145 (in this chunk), F-147 (in this chunk), F-315 (not in this chunk, chunk sizes), F-394 (not in this chunk, chunk classes), F-400 (not in this chunk, chunk classes).
- Group of overlap O43, "The Meet Rule and cover at load": the cover search on both paths; with F-7 (not in this chunk, chunk harness), F-27 (in this chunk), F-80 (in this chunk), F-88 (not in this chunk, chunk classes), F-145 (in this chunk), F-245 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-142, "Walk checks at load the Meet Rule for Functional Methods per providing type"

- Claims:
  - c1 · property · walk: Meet Rule for functional methods · Walk checks at load the Meet Rule for Functional Methods per providing type, over every trait, object and object expression.
  - c2 · property · walk: Meet Rule for functional methods · A type provides what it declares and inherits, not what its `override` declarations override.
  - c3 · property · walk: Meet Rule for functional methods · A generic type is checked through one type that stands for all its instances (F-145), skipping pairs whose parameter types mention a static parameter.
  - c4 · defect · walk: Meet Rule for functional methods · Symbolic operators are skipped, though the compiled checker checks them (F-281; R-611).
  - c5 · detail · walk: Meet Rule for functional methods · Checked, they would refuse only `EmptyString`'s `||`, which one declaration clears (F-245, measured at `d212b2c1f`).
  - c6 · pointer · · Walk's other refusals at load are in the skill's `references/interpreter.md`.
  - c7 · tests · walk: Meet Rule for functional methods · Gated by `tests/FunctionalMethodMeet*`.
  - c8 · pointer · · Detail in `rung-walk-meet/REPORT.md`.
- Overlap:
  - c1: F-7 ("F-142 (the Meet Rule for Functional Methods)"), F-80 (the checker's twin: the Meet Rule per providing type). Searched `Meet Rule for Functional Methods`, `FunctionalMethodMeet`.
  - c2: F-88 (the checker: what a type provides). Searched `provides`.
  - c3: F-145 (the same one-type reading of a generic type). Searched `stands for all`.
  - c4: F-245 ("Walk's meet check skips symbolic operators (R-611)"), F-276 (a program's own `||` meeting `String`, R-342). Searched `row 611`, `symbolic operator`.
- Checks: no finding. Scout: tests found; R-611 agrees; `d212b2c1f` not checked.
- Shape: one subject. Title: walk checks the Meet Rule per providing type; the body serves it.
~~~

### F-145
- The map's line: F-145 · rewritten in place: "walk: the load check of a family's cover" (owner F-27) · defects: R-665 (4); R-728 (5); R-725 (7) · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: W-cover "walk: the load check of a family's cover", owner F-27 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Defect: claim 4, ledger row 665.
- Defect: claim 5, ledger row 728.
- Defect: claim 7, ledger row 725.
- Group of overlap O6, "The value-level reading of comprises": R-487, R-489, R-490, R-546, R-547 and R-407: generic subtraits, the tower closure and coverage; with F-29 (not in this chunk, chunk comprises), F-46 (not in this chunk, chunk comprises), F-62 (not in this chunk, chunk comprises), F-72 (not in this chunk, chunk comprises), F-76 (in this chunk), F-121 (not in this chunk, chunk comprises), F-171 (not in this chunk, chunk comprises), F-175 (not in this chunk, chunk comprises).
- Group of overlap O42, "Override and inheritance": override, provision by inheritance, getters; with F-88 (not in this chunk, chunk classes), F-142 (in this chunk), F-147 (in this chunk), F-315 (not in this chunk, chunk sizes), F-394 (not in this chunk, chunk classes), F-400 (not in this chunk, chunk classes).
- Group of overlap O43, "The Meet Rule and cover at load": the cover search on both paths; with F-7 (not in this chunk, chunk harness), F-27 (in this chunk), F-80 (in this chunk), F-88 (not in this chunk, chunk classes), F-142 (in this chunk), F-245 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: role condition, fate stays
  - claim 8: fate stays
  - claim 9: role evidence, fate stays
  - claim 10: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-145, "Walk refuses at load an object that leaves an inherited abstract method uncovered"

- Claims:
  - c1 · property · walk: abstract method coverage · Walk refuses at load an object that leaves an inherited abstract method uncovered.
  - c2 · property · walk: abstract method coverage · Narrower bodies cover an abstract method only where they cover its parameter types with `comprises` clauses read, each combination inside one body (P-147).
  - c3 · property · walk: abstract method coverage · A search that does not settle refuses the object: a cycle, a symbolic or unreadable type, 10,000 steps or 4,096 combinations.
  - c4 · defect · walk: abstract method coverage · A generic object is not checked (R-665).
  - c5 · defect · walk: abstract method coverage · An object whose one covering definition has a static parameter of its own is refused though valid (R-728); the compiled path runs it.
  - c6 · property · the checker: abstract method coverage · The compiled checker covers the same way within the same bounds.
  - c7 · defect · the checker: abstract method coverage · Where the abstract method or a body has static parameters of its own, the checker does not split, and refuses an object whose cover needs a split (R-725).
  - c8 · pointer · · Walk's `override` check is F-147's and its Meet Rule check F-142's.
  - c9 · tests · walk: abstract method coverage · Gated by `tests/AbstractMethod*Walk` and `compiler_tests/AbstractMethodCoveredPairs`.
  - c10 · pointer · · Detail in `rung-walk-coverage` and `rung-duplicates-coverage` reports.
- Overlap:
  - c1: F-7 ("F-145 (uncovered abstract methods and `override`)"), F-88 ("an object below a trait that redeclares an inherited method abstract must define it", the checker); the skill (revival-changes.md:34). Searched `uncovered`, `abstract method`.
  - c2, c3: F-27 (the same cut of the overlap by `comprises` clauses and a search that does not settle, for overload covers). Searched `combination`, `does not settle`.
  - c4: F-144 (R-665, cited for another claim); the skill (revival-changes.md:34). Searched `row 665`.
  - c5, c7: none found (searched `row 728`, `row 725`).
  - c6: F-88. Searched `AbstractMethodCovered`.
- Checks: no finding. Scout: tests found; R-665, R-725, R-728 agree.
- Shape: several subjects (walk: abstract method coverage; the checker: abstract method coverage). Title: walk refuses uncovered objects; the body serves it.
~~~

### F-147
- The map's line: F-147 · rewritten in place: "walk: the load check of a family's cover" (owner F-27) · defects: R-693 (6).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: W-cover "walk: the load check of a family's cover", owner F-27 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 6, ledger row 693.
- Group of overlap O42, "Override and inheritance": override, provision by inheritance, getters; with F-88 (not in this chunk, chunk classes), F-142 (in this chunk), F-145 (in this chunk), F-315 (not in this chunk, chunk sizes), F-394 (not in this chunk, chunk classes), F-400 (not in this chunk, chunk classes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-147, "Walk refuses an `override` that overrides nothing"

- Claims:
  - c1 · property · walk: override check · Walk refuses an `override` that overrides nothing.
  - c2 · property · walk: override check · An inherited declaration is overridden where each non-self parameter type is a subtype of the `override`'s and not all are equal (`traits.tex:585-589`).
  - c3 · property · walk: override check · At an instance of a generic trait that a non-generic object extends, equal parameter types still count as overridden.
  - c4 · property · walk: override check · Walk checks a generic type's `override` once, at its declaration.
  - c5 · property · walk: override check · An object below an abstract `override` with no body is refused at load (R-614, R-649).
  - c6 · defect · walk: override check · Walk does not read all static parameter bounds in an object expression or under a `where` clause, so it accepts some invalid `override`s (R-693).
  - c7 · pointer · · The skill gives the rule's cases (`references/interpreter.md`).
  - c8 · tests · walk: override check · Gated by `tests/Override*Walk.fss` and `AbstractOverrideUndefinedWalk`.
  - c9 · pointer · · Detail in `rung-walk-override/REPORT.md`.
- Overlap:
  - c1: F-400 ("the checker refuses an `override` that overrides nothing ... as the traits chapter and walk do"); the skill (interpreter.md:89, revival-changes.md:32). Searched `override`, `overrides nothing`.
  - c2: the skill (revival-changes.md:32 "strictly narrower"); F-400 ("equal parameter types included"). Searched `strict subtype`.
  - c5: F-88 (the checker: an object below a redeclared abstract method must define it), F-145. Searched `row 614`, `row 649` (no other entry).
  - c6: F-400 (R-1107, R-1108: the checker's own `where`-clause and object-expression gaps). Searched `row 693`.
- Checks: no finding. Scout: tests found; R-614, R-649 FIXED, cited as evidence, agree; R-693 agrees; `traits.tex:585-589` found.
- Shape: one subject. Title: walk refuses empty overrides and states the overriding rule; the body serves it.
~~~

### F-252
- The map's line: F-252 · split: keeps "walk: the load check of a generic beside a plain declaration" (owner) · parts: "walk: dispatch on declared domains" (17) to F-26 · defects: no row named (5); R-416 (11); R-539 (13) · check: beyond its support, beyond its support · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: W-pairs "walk: the load check of a generic beside a plain declaration", owner F-252 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19); W-domains "walk: dispatch on declared domains", owner F-26 (claims 17).
- A part goes to another entry: claim 17, subject "walk: dispatch on declared domains", owner F-26, to F-26 (in this chunk).
- Defect: claim 5, ledger row .
- Defect: claim 11, ledger row 416.
- Defect: claim 13, ledger row 539.
- Today's checks: beyond its support.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (in this chunk), F-27 (in this chunk), F-155 (in this chunk), F-159 (not in this chunk, chunk arrays), F-174 (in this chunk), F-223 (in this chunk), F-253 (in this chunk), F-257 (in this chunk), F-258 (in this chunk), F-269 (in this chunk), F-274 (in this chunk), F-275 (in this chunk), F-277 (in this chunk), F-296 (in this chunk), F-318 (in this chunk), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-405 (in this chunk).
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-27 (in this chunk), F-44 (not in this chunk, chunk comprises), F-49 (in this chunk), F-50 (in this chunk), F-75 (in this chunk), F-80 (in this chunk), F-142 (in this chunk), F-174 (in this chunk), F-223 (in this chunk), F-257 (in this chunk), F-274 (in this chunk), F-296 (in this chunk), F-361 (not in this chunk, chunk integers), F-376 (not in this chunk, chunk sizes), F-405 (in this chunk).
- Group of overlap O11, "Walk's R-416": walk refuses two instantiations of one trait (R-416); with F-44 (not in this chunk, chunk comprises), F-48 (not in this chunk, chunk comprises), F-91 (not in this chunk, chunk arrays), F-129 (not in this chunk, chunk sizes), F-155 (in this chunk), F-167 (not in this chunk, chunk comprises).
- Group of overlap O44, "Ranges": the range kinds over ZZ32, narrowToRange, strided ranges; with F-44 (not in this chunk, chunk comprises), F-82 (not in this chunk, chunk arrays), F-89 (not in this chunk, chunk arrays), F-90 (not in this chunk, chunk arrays), F-91 (not in this chunk, chunk arrays), F-129 (not in this chunk, chunk sizes), F-155 (in this chunk).
- Sent here by the map: claim 7 of F-379 (not in this chunk, chunk integers), subject "walk: the load check of a generic beside a plain declaration", owner F-252.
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
  - claim 10: fate stays
  - claim 11: role condition, fate stays
  - claim 12: fate stays
  - claim 13: fate stays
  - claim 14: fate stays
  - claim 15: fate stays
  - claim 16: fate stays
  - claim 17: role claim, fate move F-26
  - claim 18: role evidence, fate stays
  - claim 19: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-252, "Under walk, where the parameter-by-parameter check refuses two declarations with static parameters of their own"

- Claims:
  - c1 · property · walk: generic pairs at load · Where the parameter check refuses two own generics, or one beside a generic trait's functional method with none of its own, walk reads the pair again on its declared domains by the No Duplicates, Return Type and Meet Rules.
  - c2 · property · walk: generic pairs at load · A declaration has static parameters of its own if it is a generic function, a generic object's constructor, or a functional method with static parameters in a non-generic type.
  - c3 · property · walk: generic pairs at load · A pair that the parameter check finds excluding loads, except a plain declaration inside an own generic's domain differing only at object types (F-375).
  - c4 · property · walk: exclusion of generic pairs · Two generic functions of one name and one list are read at one shared symbolic instantiation, and two instances of one generic object as excluding object types.
  - c5 · defect · walk: exclusion of generic pairs · So `o[\T\](x: P[\T\])` beside `o[\T\](x: Q[\T\])` excludes at one `T`, though a type extending `P[\ZZ32\]` and `Q[\String\]` has both.
  - c6 · property · walk: exclusion of generic pairs · Walk then withdraws such an exclusion where the instances do not exclude: instances of one generic type exclude only where their static arguments cannot be equal.
  - c7 · property · walk: exclusion of generic pairs · Any other exclusion stands where the pair still excludes with static parameters renamed apart, or where shared generic supertypes force equal arguments, as `Array` and `ImmutableArray` through `ReadableArray`.
  - c8 · property · walk: generic pairs at load · A withdrawn or refused pair is read on its declared domains, each over all its own instances, and loads if it meets the three rules.
  - c9 · property · walk: generic pairs at load · An own generic beside such a functional method is read as two own generics (F-318).
  - c10 · pointer · · A pair the parameter check orders is read only for No Duplicates (F-274); F-275 holds the Return Type Rule.
  - c11 · defect · walk: exclusion of instantiations · The parameter check does not find `Tg[\3\]` and `Tg[\4\]` excluding, so two plain declarations so typed are refused (R-416).
  - c12 · property · walk: exclusion of generic pairs · Two own generics so typed load where the whole-type reading finds the instances apart, as the `h[\I\]`/`h[\J\]` `Array` pair (F-155, F-258).
  - c13 · defect · walk: Meet Rule at load · For the Meet Rule walk looks for a covering third declaration only where each position is equal, a static parameter, or matching instances of one generic (R-539).
  - c14 · property · walk: Meet Rule at load · This search reads a self-naming bound from the declarations, so two such bounds meet, and unifies a symbolic size with a size parameter.
  - c15 · property · walk: exclusion of generic pairs · A pair whose domains exclude read whole also loads, where neither declaration has its own `where` clause (F-258; R-787).
  - c16 · property · walk: load check messages · A pair with a varargs parameter is not read again and keeps the parameter check's refusal (F-257).
  - c17 · property · walk: dispatch on declared domains · At a call, walk compares a functional method of a generic type on the call's instance; F-253 gives the generic dotted method.
  - c18 · tests · walk: generic pairs at load · Gated by fourteen tests in three groups (load and dispatch, the expected failure `XXXOverloadExistentialMeetWalk`, refusals and programs that load).
  - c19 · pointer · · Detail in `rung-walk-generic-pairs/REPORT.md` and `rung-walk-overload-if/REPORT.md`.
- Overlap:
  - c1, c8: F-27 ("Two generic declarations are read on their declared domains too (F-252: the No Duplicates, Return Type and Meet Rules, each over its own instances)"), F-257 (which pairs are read), F-405 (generic dotted methods at load), the skill (interpreter.md:61). Searched `declared domains`, `No Duplicates`.
  - c2: F-26 (the same definition: "A declaration has static parameters of its own if it is a generic function or constructor, or a functional method with static parameters in a trait or object without any"). Searched `static parameters of its own`.
  - c3: F-375 (whole). Searched `object types`.
  - c4-c7, c12, c15: F-258 (exclusion over the whole parameter type, `domainsExcludeTogether`), F-155 (the `h` pair loads), F-44 (no type extends two instantiations). Searched `exclude`, `domainsExcludeTogether`, `existential`, `row 787`.
  - c5: none found as a stated defect (searched `P[\T\]`, `shared symbolic`).
  - c9: F-318 (whole). Searched `genericPairValid`.
  - c11: F-129 c12, F-44, F-91, F-155 (R-416). Searched `row 416`.
  - c13: F-27 ("Walk still refuses the valid example of the POPL 2019 paper ... (R-539)"), F-174 (R-539). Searched `row 539`.
  - c14: none found (searched `symbolic size`).
  - c16: F-257 (whole). Searched `varargs`.
  - c17: F-26 (whole claim), F-253. Searched `on the instance`.
- Checks: stale (from the pilot): "'unifies a symbolic size with a size parameter' is in none of the sections the old text cites (its source is `rung-walk-overload-if/SKEPTIC.md` section 2, commit `aa4b46d6e`, gated by `tests/GenericSizePairNestedWalk.fss`). Kind: beyond its support. Source: pilot/pilot.md, F-252, Findings 2." And: "'loads and runs (F-155, F-258)' for the `h` pair has no test and was observed once ...; the cited section 5 ... shows the pair 'refused, the same (R-416)' and predates the whole-type reading. Kind: beyond its support. Source: pilot/pilot.md, F-252, Findings 1." Two sources differ: the scout found all 14 tests and R-416, R-539, R-787 agreeing.
- Shape: several subjects (walk: generic pairs at load; exclusion of generic pairs; Meet Rule at load; exclusion of instantiations; dispatch on declared domains). Title: the load check reads refused own-generic pairs again by the three rules; the body serves it but holds the exclusion and withdrawal rules, which F-258 also owns.
~~~

### F-253
- The map's line: F-253 · rewritten in place: "walk: dispatch on declared domains" (owner F-26) · defects: R-1134 (3); no row named (8).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: W-domains "walk: dispatch on declared domains", owner F-26 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11).
- Defect: claim 3, ledger row 1134.
- Defect: claim 8, ledger row .
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (in this chunk), F-27 (in this chunk), F-155 (in this chunk), F-159 (not in this chunk, chunk arrays), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-257 (in this chunk), F-258 (in this chunk), F-269 (in this chunk), F-274 (in this chunk), F-275 (in this chunk), F-277 (in this chunk), F-296 (in this chunk), F-318 (in this chunk), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-405 (in this chunk).
- Group of overlap O49, "Fusion and the generic distribute": the fusion pairs, the method condition, the casts at the fallbacks; with F-85 (not in this chunk, chunk inference), F-242 (not in this chunk, chunk inference), F-243 (not in this chunk, chunk inference), F-248 (not in this chunk, chunk inference), F-250 (not in this chunk, chunk comprises).
- Group of overlap O78, "Walk's dispatch and inference for generic methods": R-1134, R-21, R-744; with F-26 (in this chunk), F-137 (not in this chunk, chunk inference), F-141 (not in this chunk, chunk inference), F-248 (not in this chunk, chunk inference), F-405 (in this chunk).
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
  - claim 10: role evidence, fate stays
  - claim 11: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-253, "Under walk, a call of a generic method that writes no static argument infers the method's own static arguments"

- Claims:
  - c1 · property · walk: generic method inference · Under walk a generic method call with no static argument infers the method's own static arguments from the arguments' run-time types, dotted or not, alone or among overloads.
  - c2 · property · walk: dispatch on declared domains · Among a receiver's overloads, where one is a generic dotted method and exactly one declared domain lies inside the other, walk chooses the inner one, else compares on the call's instance (F-252).
  - c3 · defect · walk: dispatch on declared domains · Two generic dotted methods whose bounds differ only in the api of one simple type name keep the object's (R-1134, F-405).
  - c4 · property · walk: generic method inference · A trait's generic method reads its bounds and conversion targets in the trait's method environment, so it takes the same instance as an object's: `ZZ32` and `ZZ64` give `Box[\ZZ64\]`.
  - c5 · property · walk: generic method inference · A bounded type parameter that nothing fixes takes its bound.
  - c6 · property · walk: generic method inference · An inherited generic functional method is chosen beside the object's plain one where only it applies.
  - c7 · property · walk: generic method inference · Where inference with conversion finds no instance, walk falls back to unification.
  - c8 · defect · walk: generic method inference · For a trait's method, unification reads the parentless member environment, not the bound, and fails with 'Cannot unify ZZ32 ... with Shape'; an object's fails with 'Meet(ZZ32, Shape) not a singleton'.
  - c9 · pointer · · This inference lets the team's generic `distribute` run nested reductions (F-248).
  - c10 · tests · walk: generic method inference · Gated by six tests, `MethodStaticArgInference.fss` to `InheritedGenericFunctionalMethodBesidePlain.fss`.
  - c11 · pointer · · Detail in `rung-walk-method-sargs` and `rung-walk-trait-method-bounds` reports.
- Overlap:
  - c1: the skill (interpreter.md:14, for generic functions); F-137 (inference with coercion for generic calls); F-405 ("A call that writes no static argument infers them and dispatches among the instances"). Searched `MethodStaticArg`, `infers`.
  - c2: F-26 ("a generic dotted method is chosen by F-253 (a generic method at a dotted call, also chosen on declared domains)"), F-405 ("the inner declared domain first"), the skill (revival-changes.md:15). Searched `declared domains`, `inner`.
  - c3: F-26 and F-405 (R-1134, the same words). Searched `row 1134`.
  - c4: F-137 (`ZZ32` with `ZZ64` gives `ZZ64`). Searched `Box[\ZZ64`.
  - c5: F-141. Searched `takes its bound`.
  - c6: none found (searched `InheritedGenericFunctionalMethod`).
  - c7, c8: F-20 ("Cannot unify", another case). Searched `Cannot unify`, `not a singleton`.
- Checks: no finding. Scout: tests found; R-1134 agrees.
- Shape: several subjects (walk: generic method inference; walk: dispatch on declared domains). Title: walk infers a generic method's static arguments; c2 and c3 (dispatch) are F-26's and F-405's.
~~~

### F-257
- The map's line: F-257 · rewritten in place: "walk: the load check of a generic beside a plain declaration" (owner F-252) · defects: R-539, R-779 (5).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: W-pairs "walk: the load check of a generic beside a plain declaration", owner F-252 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 5, ledger rows 539, 779.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (in this chunk), F-27 (in this chunk), F-155 (in this chunk), F-159 (not in this chunk, chunk arrays), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-253 (in this chunk), F-258 (in this chunk), F-269 (in this chunk), F-274 (in this chunk), F-275 (in this chunk), F-277 (in this chunk), F-296 (in this chunk), F-318 (in this chunk), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-405 (in this chunk).
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-27 (in this chunk), F-44 (not in this chunk, chunk comprises), F-49 (in this chunk), F-50 (in this chunk), F-75 (in this chunk), F-80 (in this chunk), F-142 (in this chunk), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-274 (in this chunk), F-296 (in this chunk), F-361 (not in this chunk, chunk integers), F-376 (not in this chunk, chunk sizes), F-405 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-257, "Under walk, a pair of declarations that the load check refuses after it reads the pair on its declared domains is refused in the name of the rule"

- Claims:
  - c1 · property · walk: load check messages · A pair refused after reading on its declared domains is refused in the name of the rule it breaks.
  - c2 · property · walk: generic pairs at load · The pairs read on declared domains are the own-generic pairs (F-252, F-27, F-318), plain-inside-generic at object types (F-375), and two nested generic dotted methods (`methodPairValid`).
  - c3 · pointer · · A pair that the check orders is read only for No Duplicates (F-274).
  - c4 · property · walk: load check messages · The messages open "fails the Return Type Rule:", "fails the Meet Rule:" and "fails because their parameter lists have the same types".
  - c5 · defect · walk: generic pairs at load · The first two contain "not found" because walk's reading is narrower than the rules: R-539 and R-779 hold valid pairs walk refuses.
  - c6 · property · walk: load check messages · A pair not read on declared domains keeps the parameter check's message: varargs, lengths that differ, an error reading instances, two functional methods of generic traits (R-780), or an explicit instantiation's pair (`XXXGenericOverload2`).
  - c7 · property · walk: load check messages · The message does not decide which pairs load.
  - c8 · tests · walk: load check messages · Gated by nine tests in three groups (Return Type, Meet, No Duplicates).
  - c9 · pointer · · Detail in `rung-walk-trait-method-bounds/REPORT.md`.
- Overlap:
  - c1, c4: none found beyond F-274's quotation of the No Duplicates message. Searched `fails the`, `same types`.
  - c2: F-252 (c1), F-27, F-318, F-375, F-405 (generic dotted methods at load). Searched `declared domains`, `methodPairValid`.
  - c5: F-27, F-174, F-252 (R-539); F-174 ("In R-779 and R-780, walk fai..."). Searched `row 539`, `row 779`.
  - c6: F-405 (R-780), F-174. Searched `row 780`, `XXXGenericOverload2`.
- Checks: no finding. Scout: tests found; R-539, R-779, R-780 agree.
- Shape: one subject (walk: load check messages), with F-252's scope repeated in c2. Title: refused in the rule's name; the body serves it.
~~~

### F-258
- The map's line: F-258 · rewritten in place: "walk: the load check of a generic beside a plain declaration" (owner F-252) · defects: R-786 (6); R-787 (7); R-788 (8) · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: W-pairs "walk: the load check of a generic beside a plain declaration", owner F-252 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Defect: claim 6, ledger row 786.
- Defect: claim 7, ledger row 787.
- Defect: claim 8, ledger row 788.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (in this chunk), F-27 (in this chunk), F-155 (in this chunk), F-159 (not in this chunk, chunk arrays), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-253 (in this chunk), F-257 (in this chunk), F-269 (in this chunk), F-274 (in this chunk), F-275 (in this chunk), F-277 (in this chunk), F-296 (in this chunk), F-318 (in this chunk), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-405 (in this chunk).
- Group of overlap O48, "Self types": C[\X\] & X, casts of self, getters (R-713, R-786); with F-225 (not in this chunk, chunk comprises), F-227 (not in this chunk, chunk comprises), F-277 (in this chunk), F-318 (in this chunk), F-377 (not in this chunk, chunk comprises), F-385 (not in this chunk, chunk sizes), F-394 (not in this chunk, chunk classes), F-406 (not in this chunk, chunk classes), F-408 (not in this chunk, chunk export).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role mechanism, fate stays
  - claim 4: role mechanism, fate stays
  - claim 5: role evidence, fate stays
  - claim 6: role condition, fate stays
  - claim 7: fate stays
  - claim 8: fate stays
  - claim 9: role evidence, fate stays
  - claim 10: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-258, "Walk and the compiled checker read exclusion between two declarations ... over the whole parameter type, by existential reduction"

- Claims:
  - c1 · property · walk: exclusion of generic pairs · Walk and the checker read exclusion of two declarations with static parameters over the whole parameter type, by existential reduction.
  - c2 · property · walk: exclusion of generic pairs · Two domains exclude where the equalities that shared generic supertypes force cannot hold together, or where at the forced instance some position excludes.
  - c3 · detail · walk: exclusion of generic pairs · Walk's Meet branches ask `domainsExcludeTogether` (`OverloadedFunction.java:935`), which reads bounds and no `where` clause, varargs or lengths that differ, and `excludesAtMeet` (`:1041`).
  - c4 · property · the checker: exclusion of generic pairs · The checker's `OverloadingOracle.excludes` asks `emptyED` beside `subtypeED`, the reduction's first premise without bounds, and `meetEmptyWithBounds` (F-277).
  - c5 · detail · the checker: exclusion of generic pairs · On the interpreter's library `emptyED` is never reached: `subtypeED` shows all 691 meets the count stage tests empty.
  - c6 · defect · the checker: exclusion of generic pairs · The paths differ on two type parameters whose bounds exclude (R-786).
  - c7 · defect · walk: exclusion of generic pairs · Walk refuses a pair one of whose declarations has a `where` clause, which the checker accepts (R-787).
  - c8 · defect · walk: exclusion of generic pairs · Walk's parameter check reads `g[\T\](x: Box[\T\], y: ZZ32)` apart from `g(x: Box[\ZZ32\], y: Any)`, which walk loads and the checker refuses (R-788).
  - c9 · tests · walk: exclusion of generic pairs · Gated by four tests that load and three that are refused, on both paths.
  - c10 · pointer · · Detail in `rung-existential-reduction/REPORT.md`.
- Overlap:
  - c1, c2: F-252 (c4-c7, c15), F-27 ("declared domains that exclude each other read whole (F-258, exclusion over the whole parameter type)"), F-155. Searched `existential`, `exclude`, `whole parameter type`.
  - c3: F-318 (`domainsExcludeTogether`'s meet reads self-typed `self`). Searched `domainsExcludeTogether`, `genericPairValid`.
  - c4: F-277 (the checker's exclusion test, `meetEmptyWithBounds`). Searched `emptyED`, `meetEmptyWithBounds`.
  - c6: F-277 (`tint` refused, R-786). Searched `row 786`.
  - c7: F-252 (R-787). Searched `row 787`.
  - c8: none found (searched `row 788`).
- Checks: no finding. Scout: tests and the three source files found; R-786 CONTESTED, 787, 788 agree. Line numbers inside the entry were not re-read (stale-claims, last paragraph).
- Shape: several subjects (walk: exclusion of generic pairs; the checker: exclusion of generic pairs). Title: both paths read exclusion over the whole type; the body serves it, with code sites (c3, c5) that are detail.
~~~

### F-274
- The map's line: F-274 · rewritten in place: "walk: the load check of a generic beside a plain declaration" (owner F-252) · defects: no row named (2) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: W-pairs "walk: the load check of a generic beside a plain declaration", owner F-252 (claims 1, 2, 3, 4, 5, 6, 7).
- Defect: claim 2, ledger row .
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (in this chunk), F-27 (in this chunk), F-155 (in this chunk), F-159 (not in this chunk, chunk arrays), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-253 (in this chunk), F-257 (in this chunk), F-258 (in this chunk), F-269 (in this chunk), F-275 (in this chunk), F-277 (in this chunk), F-296 (in this chunk), F-318 (in this chunk), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-405 (in this chunk).
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-27 (in this chunk), F-44 (not in this chunk, chunk comprises), F-49 (in this chunk), F-50 (in this chunk), F-75 (in this chunk), F-80 (in this chunk), F-142 (in this chunk), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-257 (in this chunk), F-296 (in this chunk), F-361 (not in this chunk, chunk integers), F-376 (not in this chunk, chunk sizes), F-405 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role condition, fate stays
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-274, "Under walk, two declarations whose declared domains are equal are refused by the No Duplicates Rule"

- Claims:
  - c1 · property · walk: No Duplicates Rule at load · Under walk two declarations with equal declared domains, one with static parameters of its own, are refused by the No Duplicates Rule, whether or not the parameter check orders them.
  - c2 · defect · walk: generic pairs at load · The parameter check reads a type parameter as strictly below its bound, so it orders `h[\T extends Number\](x: T, y: T)` before `h(x: Number, y: Number)`.
  - c3 · property · walk: No Duplicates Rule at load · Walk compares the declared domains over all instances and refuses: "fails because their parameter lists have the same types" (F-257).
  - c4 · property · walk: No Duplicates Rule at load · A parameter bounded by `Any` counts: walk refuses `g[\T\](a: T)` beside `g(a: Any)`.
  - c5 · property · the checker: No Duplicates Rule · The compiled checker refuses that pair too (R-759; `XXXNoDuplicatesRuleUnboundedBesideAny.test`).
  - c6 · tests · walk: No Duplicates Rule at load · Gated by `GenericBesideGenericSameDomain`, `GenericBesidePlainSameDomain`, `NoDuplicatesRuleWalk`, `NoDuplicatesRuleSizeWalk`.
  - c7 · pointer · · Detail in `rung-walk-generic-pairs` and `rung-existential-reduction` reports.
- Overlap:
  - c1, c3: F-27 ("Equal declared domains are refused"), F-252 (c10), F-257 (the message), F-223 ("those two refusals by `tests/GenericBesidePlainSameDomain` and `GenericBesideGenericSameDomain`"). Searched `No Duplicates`, `GenericBesideGenericSameDomain`.
  - c2: none found (searched `strictly below its bound`).
  - c4, c5: F-296 ("The No Duplicates Rule now refuses `g[\T\](a: T)` beside `g(a: Any)` on the compile command too (R-759)"), F-223 (the checker applies the rule). Searched `row 759`.
- Checks: no finding. Scout: tests found; R-759 FIXED (`1bc0a9083`); the named `XXX...` file exists beside the row's reproducer.
- Shape: one subject (the No Duplicates Rule), across paths. Title: walk refuses equal declared domains; the body serves it.
~~~

### F-275
- The map's line: F-275 · stays as it is: "walk: the load check of a generic beside a plain declaration" (owner F-252) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: W-pairs "walk: the load check of a generic beside a plain declaration", owner F-252 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (in this chunk), F-27 (in this chunk), F-155 (in this chunk), F-159 (not in this chunk, chunk arrays), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-253 (in this chunk), F-257 (in this chunk), F-258 (in this chunk), F-269 (in this chunk), F-274 (in this chunk), F-277 (in this chunk), F-296 (in this chunk), F-318 (in this chunk), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-405 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-275, "Under walk, ... the load check reads the Return Type Rule at one instance of the outer one"

- Claims:
  - c1 · property · walk: Return Type Rule at load · Where the parameter check refuses two own generics and one lies inside the other, walk reads the Return Type Rule at one instance of the outer one, found by inference at the inner one's parameter types.
  - c2 · property · walk: Return Type Rule at load · Walk refuses the pair unless that instance stands for every applicable instance, since an argument of the inner one can select a smaller instance.
  - c3 · property · walk: Return Type Rule at load · The instance stands for all where each static parameter in the outer return type is fixed by a parameter type's static argument.
  - c4 · property · walk: Return Type Rule at load · Or where the outer one returns its own type parameter and the inner one returns a matching type parameter of its own, or has an object type below its return type at such a position.
  - c5 · property · walk: Return Type Rule at load · Otherwise walk refuses the pair, "fails the Return Type Rule" (F-257).
  - c6 · property · the checker: Return Type Rule · The two `Shape`/`Round` example pairs are refused by walk and by the compiled checker.
  - c7 · tests · walk: Return Type Rule at load · Gated by `GenericReturnRuleOuterParamWalk`, `GenericReturnRuleInvariantWalk` (refused) and `GenericReturnRuleHoldsWalk`.
  - c8 · pointer · · Detail in `rung-walk-generic-pairs/SKEPTIC.md` section 2.
- Overlap:
  - c1-c5: F-252 (c10: "F-275 holds the Return Type Rule"), F-257 (the message), F-27 ("the inner one's return type lies below the outer one's", for generic beside plain), F-375 (generic beside plain at object types). Searched `Return Type Rule`, `GenericReturnRule`, `one instance of the outer`.
  - c6: F-44, F-50, F-75, F-225, F-394 (the checker's Return Type Rule in other cases). Searched `Return Type Rule`.
- Checks: no finding. Scout: tests found.
- Shape: one subject. Title: the rule read at one instance of the outer declaration; the body serves it.
~~~

### F-318
- The map's line: F-318 · rewritten in place: "walk: the load check of a generic beside a plain declaration" (owner F-252) · cut: history 5 · defects: R-999 (6); R-893 (7); R-894 (8) · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: W-pairs "walk: the load check of a generic beside a plain declaration", owner F-252 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Claims to move out of the entry, by kind: history 5.
- Defect: claim 6, ledger row 999.
- Defect: claim 7, ledger row 893.
- Defect: claim 8, ledger row 894.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (in this chunk), F-27 (in this chunk), F-155 (in this chunk), F-159 (not in this chunk, chunk arrays), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-253 (in this chunk), F-257 (in this chunk), F-258 (in this chunk), F-269 (in this chunk), F-274 (in this chunk), F-275 (in this chunk), F-277 (in this chunk), F-296 (in this chunk), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-405 (in this chunk).
- Group of overlap O9, "The cold-cache check of library operators": a program's declarations of a library operator checked only with a cold cache (R-341); with F-119 (not in this chunk, chunk arrays), F-151 (not in this chunk, chunk arrays), F-155 (in this chunk), F-269 (in this chunk).
- Group of overlap O48, "Self types": C[\X\] & X, casts of self, getters (R-713, R-786); with F-225 (not in this chunk, chunk comprises), F-227 (not in this chunk, chunk comprises), F-258 (in this chunk), F-277 (in this chunk), F-377 (not in this chunk, chunk comprises), F-385 (not in this chunk, chunk sizes), F-394 (not in this chunk, chunk classes), F-406 (not in this chunk, chunk classes), F-408 (not in this chunk, chunk export).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role history, fate cut
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: role condition, fate stays
  - claim 9: role evidence, fate stays
  - claim 10: fate stays
- Its claims, from claims-landed-2.md, word for word:

~~~
## F-318, "Under walk, the load check reads an own generic beside a functional method of a generic trait on their declared domains"

- Claims:
  - c1 · property · walk: generic pairs at load · Under walk the load check reads an own generic beside a generic trait's functional method on declared domains, as two own generics (`genericPairValid`).
  - c2 · pointer · · It builds P-157 and P-152.
  - c3 · property · walk: self-typed traits at load · In `domainsExcludeTogether`'s meet, `self` of a trait self-typed directly is read as `C[\X\] & X`.
  - c4 · property · walk: self-typed traits at load · So a program's generic operators between a number array and a number, beside a self-typed additive group's own, load and run as on the compiled path.
  - c5 · history · walk: self-typed traits at load · In a scratch copy with `Number`'s `comprises` removed, before F-324 removed it, walk loaded and ran `BooleanOps`, `ArrayScalarExtension`, `ArrayOperatorsBesideLibrary`, `extendNumber`.
  - c6 · defect · walk: self-typed traits at load · A trait self-typed through another, and a method with its own static parameters, are not read so and keep the refusal (R-999).
  - c7 · defect · walk: self-typed traits at load · Walk applies no extender rule of P-146, so an object extending a self-typed trait at a wrong type loads and runs one of two fitting declarations (R-893).
  - c8 · defect · the checker: self-typed traits · The checker refuses a generic function more specific than such a method, which walk loads (R-894).
  - c9 · tests · walk: self-typed traits at load · Gated by four load-and-dispatch tests and two refusals, `ExclusionVectorScalarWalk` to `GenericInsideTraitMethodReturnRuleWalk`.
  - c10 · pointer · · Detail in `rung-walk-vector-scalar/REPORT.md`.
- Overlap:
  - c1: F-252 (c9: "An own generic beside such a functional method is read as two own generics ... (F-318)"), F-257, F-258 (`genericPairValid`). Searched `genericPairValid`.
  - c3: F-277 (the checker reads `self` of an F-bounded self type as `C[\X\] & X`), F-225 (`self` in bodies as `C[\X\] & X`). Searched `C[\X\] & X`, `self-typed`.
  - c4: F-119 (the scalar extension), F-151. Searched `ArrayScalarExtension`.
  - c7: F-225 (the checker refuses an extender at another type, P-146), the skill (interpreter.md:74). Searched `P-146`, `row 893`.
  - c6, c8: none found (searched `row 999`, `row 894`).
- Checks: no finding. Scout: tests found; R-893 NEGATIVE-VERIFIED, 894 CONTESTED, 999 NEGATIVE-BOUNDED agree.
- Shape: several subjects (walk: generic pairs at load; walk: self-typed traits at load; the checker: self-typed traits). Title: the load check reads the pair on declared domains with `self` as an intersection; the body serves it.
~~~

### F-375
- The map's line: F-375 · rewritten in place: "walk: the load check of a generic beside a plain declaration" (owner F-252) · cut: history 10 · defects: R-1044 (4); R-550 (5); R-697 (6) · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: W-pairs "walk: the load check of a generic beside a plain declaration", owner F-252 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13).
- Claims to move out of the entry, by kind: history 10.
- Defect: claim 4, ledger row 1044.
- Defect: claim 5, ledger row 550.
- Defect: claim 6, ledger row 697.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (in this chunk), F-27 (in this chunk), F-155 (in this chunk), F-159 (not in this chunk, chunk arrays), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-253 (in this chunk), F-257 (in this chunk), F-258 (in this chunk), F-269 (in this chunk), F-274 (in this chunk), F-275 (in this chunk), F-277 (in this chunk), F-296 (in this chunk), F-318 (in this chunk), F-361 (not in this chunk, chunk integers), F-379 (not in this chunk, chunk integers), F-405 (in this chunk).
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

### F-405
- The map's line: F-405 · stays as it is: "walk: the load check of a generic beside a plain declaration" (owner F-252) · defects: R-1134 (4); R-1133 (6); R-780 (7); R-1139 (8); R-1126 (11); R-744 (12); R-1123 (13) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: W-pairs "walk: the load check of a generic beside a plain declaration", owner F-252 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15).
- Defect: claim 4, ledger row 1134.
- Defect: claim 6, ledger row 1133.
- Defect: claim 7, ledger row 780.
- Defect: claim 8, ledger row 1139.
- Defect: claim 11, ledger row 1126.
- Defect: claim 12, ledger row 744.
- Defect: claim 13, ledger row 1123.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (in this chunk), F-27 (in this chunk), F-155 (in this chunk), F-159 (not in this chunk, chunk arrays), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-253 (in this chunk), F-257 (in this chunk), F-258 (in this chunk), F-269 (in this chunk), F-274 (in this chunk), F-275 (in this chunk), F-277 (in this chunk), F-296 (in this chunk), F-318 (in this chunk), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers).
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-27 (in this chunk), F-44 (not in this chunk, chunk comprises), F-49 (in this chunk), F-50 (in this chunk), F-75 (in this chunk), F-80 (in this chunk), F-142 (in this chunk), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-257 (in this chunk), F-274 (in this chunk), F-296 (in this chunk), F-361 (not in this chunk, chunk integers), F-376 (not in this chunk, chunk sizes).
- Group of overlap O78, "Walk's dispatch and inference for generic methods": R-1134, R-21, R-744; with F-26 (in this chunk), F-137 (not in this chunk, chunk inference), F-141 (not in this chunk, chunk inference), F-248 (not in this chunk, chunk inference), F-253 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role requirement, serves 2, fate stays
  - claim 4: role condition, serves 3, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role condition, serves 5, fate stays
  - claim 7: role condition, serves 5, fate stays
  - claim 8: role condition, serves 5, fate stays
  - claim 9: role claim, fate stays
  - claim 10: role claim, fate stays
  - claim 11: role condition, serves 9, fate stays
  - claim 12: role condition, serves 10, fate stays
  - claim 13: role condition, serves 9, fate stays
  - claim 14: role evidence, serves 1, 5, 9, 10, fate stays
  - claim 15: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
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
~~~

### F-419
- The map's line: F-419 · stays as it is: "walk: refusals at load of ill-formed declarations" (owner) · new since 2026-11-24.
- Shape: one subject. Disposition: stays.
- Subjects of its claims: W-load "walk: refusals at load of ill-formed declarations", owner F-419 (claims 1, 2, 3, 4, 5).
- Group of overlap O100, "Walk's refusals at load of undeclared or cyclic names": what walk refuses at load that the compiled checker refuses statically; with F-403 (not in this chunk, chunk integers), F-416 (not in this chunk, chunk classes).
- Sent here by the map: claim 7 of F-416 (not in this chunk, chunk classes), subject "walk: refusals at load of ill-formed declarations", owner F-419.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role evidence, serves 1, fate stays
  - claim 5: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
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
~~~

### F-155
- The map's line: F-155 · rewritten in place: "walk: the load check of a generic beside a plain declaration" (owner F-252) · defects: R-416 (1); no row named (5) · check: beyond its support, a ledger row's status disagrees · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: W-pairs "walk: the load check of a generic beside a plain declaration", owner F-252 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 1, ledger row 416.
- Defect: claim 5, ledger row .
- Today's checks: a ledger row's status disagrees; beyond its support.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (in this chunk), F-27 (in this chunk), F-159 (not in this chunk, chunk arrays), F-174 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-253 (in this chunk), F-257 (in this chunk), F-258 (in this chunk), F-269 (in this chunk), F-274 (in this chunk), F-275 (in this chunk), F-277 (in this chunk), F-296 (in this chunk), F-318 (in this chunk), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-405 (in this chunk).
- Group of overlap O9, "The cold-cache check of library operators": a program's declarations of a library operator checked only with a cold cache (R-341); with F-119 (not in this chunk, chunk arrays), F-151 (not in this chunk, chunk arrays), F-269 (in this chunk), F-318 (in this chunk).
- Group of overlap O11, "Walk's R-416": walk refuses two instantiations of one trait (R-416); with F-44 (not in this chunk, chunk comprises), F-48 (not in this chunk, chunk comprises), F-91 (not in this chunk, chunk arrays), F-129 (not in this chunk, chunk sizes), F-167 (not in this chunk, chunk comprises), F-252 (in this chunk).
- Group of overlap O44, "Ranges": the range kinds over ZZ32, narrowToRange, strided ranges; with F-44 (not in this chunk, chunk comprises), F-82 (not in this chunk, chunk arrays), F-89 (not in this chunk, chunk arrays), F-90 (not in this chunk, chunk arrays), F-91 (not in this chunk, chunk arrays), F-129 (not in this chunk, chunk sizes), F-252 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
  - claim 6: fate stays
- Its claims, from claims-arrays.md, word for word:

~~~
## F-155, "Under walk, two plain declarations of one name that differ only in the element type are refused at load ..."

- Claims:
  1. [defect] {walk: overload check at load} Walk refuses at load two plain declarations of one name that differ only in an instance's static argument, "are unrelated" (R-416).
  2. [property] {walk: overload check at load} Two generic ones, `h[\I\]` over `Array[\RR64,I\]` beside `h[\J\]` over `Array[\ZZ32,J\]`, load and run (F-252).
  3. [property] {walk: overload check at load} A rank-specialised declaration beside an index-generic one, `k` over `Array` beside `k` over `Vector`, loads and dispatches.
  4. [history] {walk: overload check at load} The probe's rank-specialised `×` passes its own pair, then is refused beside the library's `MultiplicativeRing.×` (R-341).
  5. [defect] {walk: overload check at load} Walk checks as one family the overloads of one name that two imported apis declare, and an import alias does not separate them, so two such vocabularies cannot stand in one component.
  6. [pointer] Detail in `apl/mg/NOTES-swap.md` items 5 and 6; `rung-walk-generic-pairs/REPORT.md` section 5.
- Overlaps:
  - 1: F-252 ("so two plain declarations so typed are refused (R-416)"), F-44, F-91 [R-416].
  - 2, 3: F-252 (title and "Two declarations with static parameters of their own so typed load"), F-27, F-257 [F-252].
  - 4: F-269 ("It refuses the `Matrix`-specialised elementwise `×` of `apl/mg/elemwise_nat_probe.fss` (F-155)") [R-341, elemwise_nat_probe].
  - 5: none found [two imported apis, import alias, vocabularies].
- Checks:
  - 2: beyond its support: no test writes the `h` pair; one walk run observed it; F-155 and F-252 cite each other; the cited section 5 shows the pair refused (stale, F-155, from pilot/pilot.md, F-252, finding 1).
  - 4: R-341 is FIXED and the entry does not say so: a ledger row's status disagrees (stale, F-155, from scout).
  - 1: R-416 NEGATIVE-VERIFIED, agrees (scout 4).
- Shape: one subject (walk: overload check at load).
- Title: states three load verdicts; the body serves it, with the two-api family rule (5) on another question.
~~~

### F-174
- The map's line: F-174 · rewritten in place: "the specification: overloading with static parameters" (owner) · defects: R-1048 (9); R-537 (10); R-539 (11); R-779, R-780 (12) · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: S-over "the specification: overloading with static parameters", owner F-174 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13).
- Defect: claim 9, ledger row 1048.
- Defect: claim 10, ledger row 537.
- Defect: claim 11, ledger row 539.
- Defect: claim 12, ledger rows 779, 780.
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (in this chunk), F-27 (in this chunk), F-155 (in this chunk), F-159 (not in this chunk, chunk arrays), F-223 (in this chunk), F-252 (in this chunk), F-253 (in this chunk), F-257 (in this chunk), F-258 (in this chunk), F-269 (in this chunk), F-274 (in this chunk), F-275 (in this chunk), F-277 (in this chunk), F-296 (in this chunk), F-318 (in this chunk), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-405 (in this chunk).
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-27 (in this chunk), F-44 (not in this chunk, chunk comprises), F-49 (in this chunk), F-50 (in this chunk), F-75 (in this chunk), F-80 (in this chunk), F-142 (in this chunk), F-223 (in this chunk), F-252 (in this chunk), F-257 (in this chunk), F-274 (in this chunk), F-296 (in this chunk), F-361 (not in this chunk, chunk integers), F-376 (not in this chunk, chunk sizes), F-405 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role condition, fate stays
  - claim 6: fate stays
  - claim 7: role condition, fate stays
  - claim 8: fate stays
  - claim 9: role condition, fate stays
  - claim 10: role condition, fate stays
  - claim 11: role condition, fate stays
  - claim 12: role condition, fate stays
  - claim 13: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-174 "The specification states the type group's 2011 overloading model"

Claims:
1. The specification states the type group's 2011 overloading model: declarations of one name may differ in static parameters, and a generic declaration is read as one declaration over all its instances within its bounds — the specification: overloading with static parameters — property
2. It states P-45 and P-42 — the specification: overloading with static parameters — pointer
3. The section "Declarations with Static Parameters" states the OOPSLA 2011 paper's three rules: No Duplicates, Return Type and Meet — the specification: overloading with static parameters — property
4. It gives as the compiled path's, not the language's, the restriction that two generic declarations, one more specific with as many static parameters, declare them of the same kinds position by position — the specification: overloading with static parameters — property
5. The more specific one's return type must be a subtype of the other's with static parameters matched by position, so the checker refuses an override whose return type reorders them (R-398, fixed) — the checker: overloading rules — property
6. "Principles of Overloading" forbids overloading a functional whose one parameter's type is a type parameter with `T extends Any` written; one with no `extends` clause is exempt — the specification: overloading with static parameters — property
7. Both paths refuse such an overload: the checker in `OverloadingChecker.checkBoundAny`, walk since R-534's fix — the checker: overloading rules — property
8. Neither path runs every set that the rules allow; Appendix I's entry names the sets each path fails — the specification: overloading with static parameters — property
9. The checker refuses a generic declaration beside a plain one over a tuple of object types (R-1048) — the checker: overloading rules — defect (R-1048)
10. The code generator fails on two generic declarations whose bounds differ (R-537) — the code generator: generic overloads — defect (R-537)
11. Walk refuses at load the 2019 paper's valid set over an array list and a list (R-539) — walk: load check of overloads — defect (R-539)
12. Walk fails on two generic functional methods one of whose declared domains lies inside the other's: refused at load without static parameters, stopped at an extending object's first instance with them (R-779, R-780) — walk: load check of overloads — defect (R-779, R-780)
13. Detail: lines of `overloading.tex`, and `rung-spec-overloading/decision-record.md` sections 3 and 4 — the specification: overloading with static parameters — pointer

Overlap:
- 1, 3: F-50 ("lets overloads differ in static parameters, as the model of the OOPSLA 2011 paper does, which the specification now states (F-174)"); F-223 (the No Duplicates Rule). Searched [OOPSLA], [No Duplicates], [Meet Rule].
- 4, 5: F-50 (the checker's positional rule). Searched [R-398], [positional].
- 6, 7: F-49 ("The compiled checker refuses such a pair under the bound `Any`: a functional whose one parameter has a parametric type bounded …"). Searched [checkBoundAny], [T extends Any], [R-534], [bound `Any`].
- 9: F-75 ("`ident[\T\](x: T): T` beside `ident(x: (Circle, Circle))` (R-1048)"). Searched [R-1048].
- 10: F-50 ("generic arms on a bare type variable fail compiled (F-174, R-537)"). Searched [R-537].
- 11: F-27 ("a set of three generic declarations (R-539)"); F-252 (R-539). Searched [R-539].
- 12: F-257 ("two functional methods of generic traits (R-780)"); F-405 ("a nested pair of a generic trait's generic functional methods (R-780)"). Searched [R-779], [R-780].

Checks: sound as checked; R-398 and R-534 FIXED; R-537, R-539, R-779, R-780, R-1048 NEGATIVE-VERIFIED; agree.

Shape: several subjects (the specification: overloading with static parameters; the checker: overloading rules; the code generator: generic overloads; walk: load check of overloads).
Title: the specification states the 2011 model; claims 1 to 8 serve it, claims 9 to 12 list each path's gaps, which other entries also hold.
~~~

### F-223
- The map's line: F-223 · stays as it is: "the specification: overloading with static parameters" (owner F-174) · refreshed (was split).
- Shape: several subjects. Disposition: stays.
- Subjects of its claims: S-over "the specification: overloading with static parameters", owner F-174 (claims 1, 2, 3, 4, 5); C-over "the checker: the overloading rules", owner F-75 (claims 6, 7).
- Group of overlap O4, "Walk's load check of a generic beside a plain declaration": the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550; with F-26 (in this chunk), F-27 (in this chunk), F-155 (in this chunk), F-159 (not in this chunk, chunk arrays), F-174 (in this chunk), F-252 (in this chunk), F-253 (in this chunk), F-257 (in this chunk), F-258 (in this chunk), F-269 (in this chunk), F-274 (in this chunk), F-275 (in this chunk), F-277 (in this chunk), F-296 (in this chunk), F-318 (in this chunk), F-361 (not in this chunk, chunk integers), F-375 (in this chunk), F-379 (not in this chunk, chunk integers), F-405 (in this chunk).
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-27 (in this chunk), F-44 (not in this chunk, chunk comprises), F-49 (in this chunk), F-50 (in this chunk), F-75 (in this chunk), F-80 (in this chunk), F-142 (in this chunk), F-174 (in this chunk), F-252 (in this chunk), F-257 (in this chunk), F-274 (in this chunk), F-296 (in this chunk), F-361 (not in this chunk, chunk integers), F-376 (not in this chunk, chunk sizes), F-405 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role condition, fate stays
  - claim 3: role condition, fate stays
  - claim 4: role condition, fate stays
  - claim 5: role condition, fate stays
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-223 "The specification's No Duplicates Rule is the papers' non-strict rule, and the compiled checker applies it"

Claims:
1. The specification's No Duplicates Rule is the papers' non-strict rule: two declarations of one name may not each be applicable to every call to which the other is, as in the papers of 2011 and 2019 (P-26) — the specification: overloading with static parameters — property
2. The compiled checker applies it to functional methods wherever their `self` parameters stand, abstract ones included, with its message naming the first declaration's domain — the checker: overloading rules — property
3. It checks symbolic operators too (F-281): `opr ||(self, y: S)` beside `opr ||(x: S, self)` is refused — the checker: overloading rules — property
4. Walk refuses at load such a pair of two generic declarations whose parameter types mention their static parameters, as `dup[\T\](x: Box[\T\])` beside `dup[\U\](x: Box[\U\])` — walk: load check of overloads — property
5. Walk refuses too a generic declaration beside one whose parameter types are its bounds, with its message — walk: load check of overloads — property
6. Gated by six compiled `XXXNoDuplicatesRule*` tests and three walk tests — the checker: overloading rules — tests
7. Detail in four report sections — the checker: overloading rules — pointer

Overlap:
- 1: F-174 (the specification states the three rules). Searched [No Duplicates], [non-strict].
- 2, 3: F-80 ("a functional method beside a concrete one in the same trait, with the same parameter types, is refused by the No Duplicates Rule"; its tests include `XXXNoDuplicatesRuleAbstract`); F-296 ("The No Duplicates Rule now refuses `g[\T\](a: T)` beside `g(a: Any)`"); F-274 (R-759's message 'There are multiple declarations of g with the same parameter type: T'). Searched [XXXNoDuplicatesRule], [same parameter type].
- 4, 5: F-274 ("Under walk, two declarations whose declared domains are equal are refused by the No Duplicates Rule …"; gated by `GenericBesideGenericSameDomain`, `GenericBesidePlainSameDomain`, `NoDuplicatesRuleWalk`); F-252, F-257 (walk's declared-domain reading by the No Duplicates Rule). Searched [GenericBesideGenericSameDomain], [No Duplicates].

Checks: sound as checked; all named tests found.

Shape: several subjects (the specification: overloading with static parameters; the checker: overloading rules; walk: load check of overloads).
Title: the rule is the papers' non-strict one, and the checker applies it; the body serves both, and adds walk's refusals, which F-274 holds with the same tests.
~~~

