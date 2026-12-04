<!-- The plan of the re-sort's chunk "comprises" (29 entries of FACTS), from the sorting map of 2026-12-02, for its run beside the other chunks on the night of 2026-12-04: its receivers and givers outside the chunk by hand, then the map's lines for each entry by map-lines.py; the clarity workflow's re-sort mode reads it (tools/record-clarity/resort.md). -->

# The plan of the chunk "comprises"

The chunk is the sorting map's "Comprises, where clauses, self types and exclusion" (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), 29 entries, third in the map's order of application. Tonight, 2026-12-04, the twelve chunks run side by side, so no other chunk's run has written a part into this chunk or into its receiver, and none will before this run ends; by the map, the pilot's chunk, `inference`, neither gives a claim to this chunk nor takes one from it (but see "From the pilot's first run"). Each part that crosses chunks is therefore written once, by the chunk that holds the receiver (`explorations/coordinator/overnight-2026-12-04/briefs/P01-chunk-plans.md`, "The problem"). The tool's `resort.md`, "Entries outside the chunk", now states this rule: the writer does not write this chunk's receiver.

## Changed since the map's base, `274357bd3`

A word diff of each entry's line, at the base and now, for the chunk's 29 entries, its receiver F-65 and its givers F-76, F-281, F-406 and F-421. All changed only in their row citations (`row N` written `R-N` now), or not at all (F-45, F-46, F-52, F-148, F-65, F-406, F-421), with two exceptions:

- **F-175** (commit `19b6ac5a5`, "F-175: R-547 is fixed, so Appendix I's sentence on it is false; lines re-anchored"). "Appendix I names three places where the compiled path departs" now reads "two places ... departs that hold in the tree"; "The checker's verdict on an overload set can depend on the components compiled before it in the same JVM (row 547)" now reads "Appendix I also says that the checker's verdict ... (R-547); that row is fixed, so the sentence is false"; the citations moved, `changes.tex:3492-3687` to `:3518-3714`, `:1677` to `:1679`, `:3752-3755` to `:3785-3787`. The map's claims file already judged claim 7 false at the base and cuts it; F-175's merge into F-171 stands (the map's line for F-175, below). What the corrected sentence now claims is a point below.
- **F-76**, a giver (commit `b3b864c41`, "F-76: R-547 is fixed, so its sentence on the checker's verdict depending on earlier components is dropped"): its claim 8 (R-547) is gone. Its claims 6 and 7, which come here, are unchanged.

Otherwise the map's claims hold as it gives them.

## Receivers: entries outside the chunk that take a claim from it

Do not write this entry. Keep the claim below in its giver of this chunk, in the giver's new line, with its row and its words as they stand. The receiver's own chunk adds the claim to the receiver tonight. Once that chunk has landed, the applier cuts the claim from the giver. In `proposals.md`, give the claim's place as "kept in F-94 for the chunk export, which writes it into F-65".

- **F-65**, the owner of "the checker: speed, memos and memory" (chunk export), takes F-94's claim 3. F-94's words: "A memo on the trait table keeps the count stage within its 900-second limit (row 688)", written "(R-688)" now. R-688 is FIXED. F-65 already holds the memo of `TypeAnalyzer.parents` and `excludesClause` per trait table and the 900-second limit, measured with the memo off and on; whether the claim adds anything to F-65 is the export chunk's to judge.

F-94 is merged into F-227 by the map ("the followups merged it into F-227"), and its claim 3 leaves for F-65. A merged entry keeps no claim, so tonight F-94 is not yet merged. The writer writes F-94's new line with claim 3 alone, as above, its history claim 2 cut as the map gives, and moves its claims that stay in the chunk (1, 4 and 5) into F-227. Once the chunk export has landed, the applier cuts claim 3 and retires F-94 as merged into F-227 (`merge F-94 into F-227`, with F-227's line unchanged), with the note of where each claim went. In `repoint.md` the writer gives F-94's lines as for a merged entry, each to the entry that holds the claim that the line cites after both chunks land (F-227, or F-65 for the memo), and the applier applies them when it retires F-94. This is the reading of the brief's rule that keeps the map's merge, as the chunk runtime's plan reads it for F-352.

## Givers: entries outside the chunk that send a claim to it

Add each claim to its taking entry, from the giver's words below, which are its text at the base. The giver keeps the claim: its own chunk, running beside this one, does not cut it, and the applier cuts it once this chunk has landed. Each taking entry (F-21, F-72, F-225, F-250, F-377) is in this chunk; F-21 stays as it is in the map, but it takes a claim here, so it goes to rewrite.

- **F-421**, "The one library's `CMP`, `LEXICO`, `DIVREM`, `DIVMOD` and `isNothing` follow the specification" (chunk natives; the owner of its kept subject is F-312), sends its claim 4 to F-21, and F-21 copies claims 7 and 8. Claim 4, from F-421's opening and body: "`Maybe` has the getter `isNothing`" (the opening: the one library's `isNothing` follows the specification). Claim 7, the source: "Source: `Library/FortressLibrary.fss`, `Integral`", with the specification's sections that the entry cites, `Specification/advanced-lib/comparison.tex`, "Top-level Total Comparison Values", and `Specification/basic/operators/opr-overview.tex`, "Multiplication, Division, Modulo, and Remainder Operators". Claim 8: "Tests: `tests/ExclusionRemainderRungH.fss`, `tests/LexicoUnorderedWalk.fss`, `tests/DivRemDivModWalk.fss`, `tests/MaybeIsNothingWalk.fss`." Of these, only the file `Library/FortressLibrary.fss` and the test `tests/MaybeIsNothingWalk.fss` serve claim 4: `isNothing` is `Maybe`'s getter at `Library/FortressLibrary.fss:1833` (`getter isNothing(): Boolean = NOT self.holds`), not `Integral`'s, and the specification declares it in `Specification/basic-lib/convenience.tex:48`, which F-421 does not cite (found by a grep tonight). F-421's report, `compile-ladder/rung-library-numbers-comparisons/REPORT.md`, "What changed and why, row by row", is claim 9, which the map copies to F-92 only. The map gives the claim to F-21 because it has no subject of its own and F-21 is the entry of `Maybe`'s `Nothing` (MAP.md, section 8, "Raised by the refresh").
- **F-76**, "The compiled checker accepts the specification's `comprises` example of the Meet Rule ..." (chunk overloading; the owner of its kept subject is F-75), sends two claims:
  - its claim 6 to F-377: "a generic declaration instantiated at an intersection type dies as it loads (row 559)", written "(R-559)" now. The claims file gives its subject as "the compiled runtime: intersection types"; the map gives it to F-377's subject, "the code generator: casts of self and intersection receivers". F-76's claim 5, the pointer "a method call on a value typed by the intersection runs on the conjunct that has the checker's chosen declaration (F-386)", stays in F-76.
  - its claim 7 to F-72: "The checker checks a `comprises` clause only at the closed trait's immediate subtypes, so a type in another component below a generic subtrait escapes it (row 487)", written "(R-487)" now. F-72 already says "an extender in another compilation unit escapes the check, the hole that P-44 leaves (R-487)"; the writer adds what F-76's words hold beyond it, if anything, and records the claim's place in F-72.
  F-76's tests, `compiler_tests/*Comprises*` and `*CoverageReturn*` (claim 9), and its report stay in F-76; the map copies none with claims 6 and 7.
- **F-281**, "The compiled checker checks the overloading of every operator, symbolic ones included ..." (chunk overloading; the owner of its kept subject is F-75), sends its claim 8 to F-250. F-281's words: "Outside its trait, a self type whose `comprises` clause lists types at a `where`-clause variable is read as the trait type (`TypeAnalyzer.selfComprised`), so `AnyList`'s `||` is checked". Its claim 9, "such a program also compiles where a listed generic type gives a member's body (row 812, fixed; F-384)", stays in F-281 by the map. The map copies no test with claim 8. F-281's gate list (claim 11) names `compiler_tests/ComprisesWhereFunctionalMethodChecker` and `XXXComprisesWhereFunctionalMethodBounds`, whose names fit claim 8; the writer cites one only after reading that it checks the claim.
- **F-406**, "A compiled setter's call passes its value at the field's type, and a compiled call of several declarations names an overload method that the class holds" (chunk classes; the owner of its kept subject is F-372), sends its claim 7 to F-225. F-406's words: "A comprised object's functional method at a narrower return type than its trait's type checks, since the signatures read `self` at the trait (F-408)." The map copies no test; F-406's tests (claim 8) include `compiler_tests/FunctionalMethodComprisedObject`, whose name fits the claim, and the same rule applies to it.

The claim numbers are the map's (`map.json`, `cross_chunk_parts`). The claims blocks of the givers are in the claims files that the map names (`claims-arrays.md` of 2026-12-02 for F-421; `claims-checker-2.md`, `claims-checker-4.md` and `claims-landed-3.md` of 2026-11-24 for F-76, F-281 and F-406), and the entry's own text is the source.

## From the pilot's first run

The pilot's first run on the chunk `inference` (`explorations/coordinator/resort-pilot-2026-12-03/evidence/inference/`) wrote two entries of this chunk, which its judges named for this chunk (`overnight-2026-12-04/judge/R03-upkeep.md`, section 4). That run is not applied; its second run, beside this one, writes no entry outside its chunk. So this chunk's writer settles both here, by `resort.md`:

- F-250 points to F-85 for the casts at the identities' fallbacks (`additiveIdentity`'s and `multiplicativeIdentity`'s), which F-85 never stated. At the base F-243 states them (its claim 4), and the chunk `inference` moves them (the first run to F-59, the map to F-242). Keep the pointer as it stands here. The applier changes its number by the line of the inference chunk's judge, once both chunks have landed.
- F-251: the first run added one sentence, R-799's claim as a bare verdict: `addLeft` and `addRight` stay in `AnyList`, a departure from P-151 (R-799, `CONTESTED`). It is F-251's subject, and the point of the map's section 8 on F-251's claim 2 below asks the same.

## Inside the chunk

The map's other moves fall inside the chunk: F-62's claim 4 and F-270's claim 4 (copying 9) to F-29; F-225's claims 11 and 12 (copying 15) to F-377; and four merges, F-94 into F-227 (above), F-121 into F-62, F-175 into F-171 and F-244, a summary, into F-250. Each is written by this chunk's writer, as `resort.md` gives.

## Points that the map left open for this chunk's writer

From the map's section 8 and the map's lines below. The writer settles each by a bounded read before it rewords the claim, as `resort.md` says.

- F-94 and F-227: with `Number` no longer closed, whether any library call still meets the closed-trait case. Each one's claim 1 is "false today" as to the library (followups-checker-3).
- F-175: the map cuts claim 7 (R-547) as false. The corrected entry now says that Appendix I still states R-547's departure, and that sentence is in the tree (`Specification/appendices/changes.tex:3785-3787`, "its verdict ... can depend on the components it compiled before (row~547)", read tonight). Whether that stale sentence of the specification is a claim that F-171 keeps, a defect for a row, or removed, the writer settles; the specification itself is out of scope tonight (GOAL.md). F-175 also names R-546 and R-487 as Appendix I's departures; R-547 is FIXED (`ec01be9f5`).
- F-225, claim 14: the Papers line, `CompilerAlgebra.fsi` and commit `655e65d53` were not checked; F-377 and F-385, which claims 11 and 12 rest on, were not read (checker-3). Claim 13 (R-355) is gone at the base.
- F-251, claim 2: `AnyList`'s `comprises { List[\E\] } where [\E\]` is live, but `addLeft` and `addRight` stay in `AnyList`, departing from P-151 (R-799, contested), which the entry does not say ("false today").
- F-255, claim 7: the checker's other readers of `extends` ignore the condition; no ledger row holds it ("unsettled, to investigate").
- F-44 and F-270: each "cites a thing that is gone or moved" (the checks of 2026-11-24); the map does not name which.
- F-148: no other entry gives walk's rule for an `extends` list, so whether the checker reads it the same is open (landed-1).
- F-121: claims 4 and 5 name no row (section 8); the map's line gives claim 4 "R-831", but the claims file says no row holds it and R-831 is the front end's refusal on a trait with a coercion, which the entry cites beside it. Claim 4 says that the team's clause is ill-formed, since `where [\I\]` binds `I` without `Integral`'s bound: before it becomes a row, the writer checks whether the checker's report is right and the defect is the team's clause (`resort.md`, "Defects and ledger rows"). Claim 5 (the checker's memory on `FortressLibrary`) has F-65's subject, "the checker: speed, memos and memory", but the map moves it to F-62 with the merge and lists no crossing part; tonight it goes to F-62, as the map gives, and the writer names the point in `proposals.md`.
- F-184: the map's line and its claims file say that claims 1 and 3 name no row; section 8 lists "F-184, claims 1 to 3" among claims that name rows no other entry names. The entry at the base names R-331 only, in claim 5. The writer searches the ledger before a new row.
- Defects that name no row: F-46 claim 5, F-121 claims 4 and 5, F-171 claim 6, F-184 claims 1 and 3, F-255 claim 7, F-256 claim 3. Before a writer treats such a sentence as a defect, he checks whether the team built the behaviour on purpose (`remains.md`).
- F-167, F-171, F-175 (claims files of `spec`) and F-386 (`landed-3`): no source read their behavioural claims against the tree; "sound as checked" means only that the cited items exist.
- F-227, claim 6: R-713 is CONTESTED, which the claims file notes; `resort.md` keeps a contested row's behaviour as a limit, with its row.
- F-421's claim 4, here F-21's: the copied claims 7 and 8 serve it only in part (above).

## The entries

F-21, F-29, F-44, F-45, F-46, F-47, F-48, F-52, F-62, F-64, F-70, F-72, F-94, F-225, F-227, F-244, F-250, F-251, F-255, F-256, F-121, F-148, F-270, F-377, F-386, F-167, F-171, F-175, F-184.

## The sorting map's lines for these entries

Data from the sorting map, ../../sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-21
- The map's line: F-21 · stays as it is: "both paths: the bare Nothing" (owner) · refreshed (was split).
- Shape: several subjects. Disposition: stays.
- Subjects of its claims: B-nothing "both paths: the bare Nothing", owner F-21 (claims 1, 2, 3, 4, 5).
- Group of overlap O10, "Instantiation exclusion: the rule and its kinds": what the rule compares, the Flag example (R-406) and R-414; with F-44 (in this chunk), F-47 (in this chunk), F-48 (in this chunk), F-67 (not in this chunk, chunk sizes), F-129 (not in this chunk, chunk sizes), F-131 (not in this chunk, chunk integers), F-167 (in this chunk), F-184 (in this chunk).
- Group of overlap O12, "The bare Nothing": the draft's bare Nothing and the forms that exclusion refuses; with F-167 (in this chunk), F-184 (in this chunk).
- Group of overlap O102, "Integer division pairs and comparison values": `DIVREM`, `DIVMOD`, `REM`, `MOD` and `DIV` at a zero divisor; `CMP` and `LEXICO`; `Maybe`; with F-421 (not in this chunk, chunk natives), F-312 (not in this chunk, chunk natives), F-306 (not in this chunk, chunk natives), F-92 (not in this chunk, chunk arrays).
- Sent here by the map: claim 4 of F-421 (not in this chunk, chunk natives), subject "both paths: the bare Nothing", owner F-21.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role requirement, fate stays
  - claim 5: role requirement, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-21, "The February 2011 Working Draft's bare `Nothing` ... is accepted on neither path ..."

1. Claims
   - C1. The draft's bare `Nothing`, one object for every `T`, is accepted on neither path. Subject: both paths: bare Nothing. Kind: property.
   - C2. Both paths stop at a syntax error at `excludes`, since an object has no `excludes` clause. Subject: both paths: bare Nothing. Kind: property.
   - C3. Without that clause both report `T is undefined`: an object's `where` clause binds no type variable of its `extends` clause, as R-17 holds for a trait. Subject: both paths: where-clause variables in extends. Kind: property.
   - C4. Today's specification refuses the form by instantiation exclusion and marks it "Not allowed" (F-167). Subject: the specification: instantiation exclusion. Kind: property.
   - C5. P-90 calls the bare `Nothing` future work that waits for such `where` clauses. Subject: the library: Nothing. Kind: plan.
2. Overlaps: C1-C2: F-184 [bare `Nothing`, P-90, compiled prelude's own `Nothing`]. C3: F-167 [bars a `where`-clause variable from an `extends` clause], R-17 (FIXED). C4: F-167 ["Not allowed"].
3. Checks: sound. Scout: the cited line `convenience.tex:40` is a TeX comment; R-17 is FIXED and its notes agree in substance.
4. Shape: several subjects (both paths: bare Nothing; where-clause variables; specification). Title: bare `Nothing` accepted on neither path; the body serves it.
~~~

### F-29
- The map's line: F-29 · rewritten in place: "walk: comprises clauses" (owner) · cut: plan 7 · defects: R-551, R-597 (4); R-598 (5); R-595, R-596 (6) · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: W-compr "walk: comprises clauses", owner F-29 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Claims to move out of the entry, by kind: plan 7.
- Defect: claim 4, ledger rows 551, 597.
- Defect: claim 5, ledger row 598.
- Defect: claim 6, ledger rows 595, 596.
- Group of overlap O6, "The value-level reading of comprises": R-487, R-489, R-490, R-546, R-547 and R-407: generic subtraits, the tower closure and coverage; with F-46 (in this chunk), F-62 (in this chunk), F-72 (in this chunk), F-76 (not in this chunk, chunk overloading), F-121 (in this chunk), F-145 (not in this chunk, chunk overloading), F-171 (in this chunk), F-175 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role condition, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role history, fate cut
  - claim 8: role evidence, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-29, "Under walk, the load check refuses a trait or object that extends a closed trait ..."

1. Claims
   - C1. Under walk the load check refuses an extender of a closed trait of the main component that its `comprises` clause does not allow. Subject: walk: comprises closure check. Kind: property.
   - C2. The check reads every trait and object of every component, the library's included, as a possible extender. Subject: walk: comprises closure check. Kind: property.
   - C3. An extender is allowed in three cases (below a listed type; a trait whose own clause lists allowed types; a generic trait whose extenders lie below a listed type). Subject: the specification: comprises clauses. Kind: property.
   - C4. The check does not read a clause outside the main component (R-551) or an object expression's `extends` (R-597). Subject: walk: comprises closure check. Kind: defect (R-551, R-597).
   - C5. It does not check that each listed type extends the trait at every instantiation (R-598). Subject: walk: comprises closure check. Kind: defect (R-598).
   - C6. A check that read the library's clauses would refuse programs importing `Reflect` (R-595), and three team tests and two demos (R-596). Subject: the library: comprises violations. Kind: defect (R-595, R-596).
   - C7. Their repairs come first and are the curator's. Kind: plan.
   - C8. Gated by two refused-at-load tests and the `XXX` tests of R-487, R-551, R-597, R-598. Kind: tests.
2. Overlaps: C1-C2: F-7 [points to F-29]; skill interpreter.md "What walk checks" (scout). C3: F-171 [specification's comprises reading, extender must be below a listed type, two exceptions], F-175 [value-level reading, P-60], F-72 [compiled checker's generic subtrait reading]. C4-C6: none found (searched "row 551", "row 595", "row 596", "row 597", "row 598"); R-487 is in F-72, F-76, F-171, F-175.
3. Checks: sound (scout: tests found; R-487, R-551, R-595, R-596, R-597, R-598 NEGATIVE-VERIFIED agree).
4. Shape: several subjects (walk: comprises closure check; the specification's reading; the library's violations). Title: refuses an unlisted extender of the main component's closed trait; the body serves it.
~~~

### F-44
- The map's line: F-44 · rewritten in place: "the checker: instantiation exclusion" (owner) · defects: R-416 (4); R-458 (7) · check: cites a thing that is gone · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-excl "the checker: instantiation exclusion", owner F-44 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 4, ledger row 416.
- Defect: claim 7, ledger row 458.
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O5, "Overloading with static parameters": the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048); with F-27 (not in this chunk, chunk overloading), F-49 (not in this chunk, chunk overloading), F-50 (not in this chunk, chunk overloading), F-75 (not in this chunk, chunk overloading), F-80 (not in this chunk, chunk overloading), F-142 (not in this chunk, chunk overloading), F-174 (not in this chunk, chunk overloading), F-223 (not in this chunk, chunk overloading), F-252 (not in this chunk, chunk overloading), F-257 (not in this chunk, chunk overloading), F-274 (not in this chunk, chunk overloading), F-296 (not in this chunk, chunk overloading), F-361 (not in this chunk, chunk integers), F-376 (not in this chunk, chunk sizes), F-405 (not in this chunk, chunk overloading).
- Group of overlap O10, "Instantiation exclusion: the rule and its kinds": what the rule compares, the Flag example (R-406) and R-414; with F-21 (in this chunk), F-47 (in this chunk), F-48 (in this chunk), F-67 (not in this chunk, chunk sizes), F-129 (not in this chunk, chunk sizes), F-131 (not in this chunk, chunk integers), F-167 (in this chunk), F-184 (in this chunk).
- Group of overlap O11, "Walk's R-416": walk refuses two instantiations of one trait (R-416); with F-48 (in this chunk), F-91 (not in this chunk, chunk arrays), F-129 (not in this chunk, chunk sizes), F-155 (not in this chunk, chunk overloading), F-167 (in this chunk), F-252 (not in this chunk, chunk overloading).
- Group of overlap O44, "Ranges": the range kinds over ZZ32, narrowToRange, strided ranges; with F-82 (not in this chunk, chunk arrays), F-89 (not in this chunk, chunk arrays), F-90 (not in this chunk, chunk arrays), F-91 (not in this chunk, chunk arrays), F-129 (not in this chunk, chunk sizes), F-155 (not in this chunk, chunk overloading), F-252 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role evidence, serves 1, fate stays
  - claim 3: role requirement, serves 1, fate stays
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role requirement, serves 1, fate stays
  - claim 6: role claim, fate stays
  - claim 7: role requirement, serves 6, fate stays
  - claim 8: role evidence, serves 6, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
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
~~~

### F-45
- The map's line: F-45 · stays as it is: "the specification: instantiation exclusion and the examples it refuses" (owner F-167).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: S-excl "the specification: instantiation exclusion and the examples it refuses", owner F-167 (claims 1, 2, 3, 4, 5, 6).
- Group of overlap O13, "Refused examples and the alternatives to the rule": the specification's examples that the rule refuses, the forest rule and route C; with F-46 (in this chunk), F-47 (in this chunk), F-52 (in this chunk), F-136 (not in this chunk, chunk sizes), F-167 (in this chunk), F-168 (not in this chunk, chunk integers).
- Group of overlap O75, "Template dispatchers": an arm called at the dispatcher (R-496); with F-136 (not in this chunk, chunk sizes), F-273 (not in this chunk, chunk inference).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-45 "Without the exclusion rule, every dispatcher would have to call its generic arms"

Claims:
1. Without the exclusion rule, every dispatcher would have to call its generic arms at the call site's static arguments. *the compiled runtime: dispatch at call-site arguments* | property (by reading)
2. No published work resolves a value in two instantiations of one generic under run-time dispatch. *the specification: exclusion rule alternatives* | property (literature)
3. The call at the dispatcher's static arguments is built for template dispatchers, and by reading not for one with an `opr` or `nat` parameter. *the compiled runtime: dispatch at call-site arguments* | pointer (F-136)
4. The 2012 patents' forest rule allows a self-typed generic at several instantiations along a chain. *the specification: exclusion rule alternatives* | property
5. Alone, the forest rule leaves the specialisation hole open; a shadow checker with it gave `IncompatibleClassChangeError`, and the tree's checker refuses such a program. *the specification: exclusion rule alternatives* | property (measured on a shadow)
6. Route C adds a return-type rule that closes the hole. *the specification: exclusion rule alternatives* | pointer (F-46)

Overlap:
- 1, 3: F-136 (generic arm called at the dispatcher's own static parameters; not measured for `nat` or `opr`). Searched "F-136", "call site".
- 2, 4, 5: F-46, F-47 (forest rule, route C). Searched "forest rule", "specialisation hole".

Checks: all sources found; no test, file or row named (S1). No SC finding.

Shape: one subject (the specification: exclusion rule alternatives), a design study. Title: what dropping the rule would need; the body serves it.
~~~

### F-46
- The map's line: F-46 · rewritten in place: "the specification: instantiation exclusion and the examples it refuses" (owner F-167) · defects: no row named (5) · refreshed.
- Shape: mostly history or plan. Disposition: rewritten.
- Subjects of its claims: S-excl "the specification: instantiation exclusion and the examples it refuses", owner F-167 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 5, ledger row .
- Group of overlap O6, "The value-level reading of comprises": R-487, R-489, R-490, R-546, R-547 and R-407: generic subtraits, the tower closure and coverage; with F-29 (in this chunk), F-62 (in this chunk), F-72 (in this chunk), F-76 (not in this chunk, chunk overloading), F-121 (in this chunk), F-145 (not in this chunk, chunk overloading), F-171 (in this chunk), F-175 (in this chunk).
- Group of overlap O13, "Refused examples and the alternatives to the rule": the specification's examples that the rule refuses, the forest rule and route C; with F-45 (in this chunk), F-47 (in this chunk), F-52 (in this chunk), F-136 (not in this chunk, chunk sizes), F-167 (in this chunk), F-168 (not in this chunk, chunk integers).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role requirement, fate stays
  - claim 3: role evidence, fate stays
  - claim 4: role requirement, fate stays
  - claim 5: fate stays
  - claim 6: role requirement, fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-46 "Route C, the patents' forest rule with a return-type rule"

Claims:
1. Route C closes the specialisation hole. *the specification: exclusion rule alternatives* | property (shadow)
2. Going back to a nested tower under route C needs work beyond the checker. *the specification: exclusion rule alternatives* | plan
3. Built as a shadow checker on 2026-09-24, route C refused 25 pairs at 21 of the nested tower's declarations. *the specification: exclusion rule alternatives* | history (detail)
4. Completing the tower needs seven more declarations and the identification of `Integral[\ZZ32\]` with `ZZ32`. *the specification: exclusion rule alternatives* | plan
5. The patents' `comprises T` licenses the identification but overflows the checker's stack in `Formula.scala`. *the checker: comprises T* | defect (no row)
6. Leaving route A needs the tower nested again, the call-site fix in every dispatcher, a method per middle level in the code generator, walk's acceptance without overflow, and a way past the overflow. *the specification: exclusion rule alternatives* | plan

Overlap:
- 1: F-45, F-47. Searched "route C", "Route C".
- 5: F-62 and F-171 (walk overflows on `comprises I`, R-407), F-121. Searched "comprises I", "overflow".

Checks: sources found; no test, file or row named (S1). No SC finding.

Shape: mostly plan (what route C would need), on one subject (the specification: exclusion rule alternatives). Title: route C closes the hole but needs more work; the body serves it.
~~~

### F-47
- The map's line: F-47 · rewritten in place: "the specification: instantiation exclusion and the examples it refuses" (owner F-167) · defects: R-331 (4); R-404 (6).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: S-excl "the specification: instantiation exclusion and the examples it refuses", owner F-167 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 4, ledger row 331.
- Defect: claim 6, ledger row 404.
- Group of overlap O10, "Instantiation exclusion: the rule and its kinds": what the rule compares, the Flag example (R-406) and R-414; with F-21 (in this chunk), F-44 (in this chunk), F-48 (in this chunk), F-67 (not in this chunk, chunk sizes), F-129 (not in this chunk, chunk sizes), F-131 (not in this chunk, chunk integers), F-167 (in this chunk), F-184 (in this chunk).
- Group of overlap O13, "Refused examples and the alternatives to the rule": the specification's examples that the rule refuses, the forest rule and route C; with F-45 (in this chunk), F-46 (in this chunk), F-52 (in this chunk), F-136 (not in this chunk, chunk sizes), F-167 (in this chunk), F-168 (not in this chunk, chunk integers).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-47 "The exclusion rule refuses some of the specification's own examples"

Claims:
1. The exclusion rule refuses the specification's examples E1 to E10, among them three `where`-clause examples, `Nothing`, the nested tower and `RationalQuantity`. *the specification: refused examples* | property
2. The `where`-clause examples stop on both paths earlier, in name resolution. *the specification: refused examples* | property
3. A parametric object with a factory, or a widening function, runs on both paths as a user program. *the specification: refused examples* | property
4. The library's `Nothing[\String\]` does not run on the compiled prelude (R-331). *the compiled runtime: prelude* | defect (R-331)
5. A marker object with a `coerce` in the generic trait runs compiled, and walk applies it (R-389). *walk: coercions of generic traits* | property (R-389 fixed)
6. The 2012 `covariant` keyword passes the checker and dies at run time (R-404). *the checker: covariant* | defect (R-404)
7. The checker refuses a coercion with its own static parameter between two instantiations as a cyclic hierarchy. *the checker: coercions* | property
8. Inferred: route C would rescue only E5 and E7. *the specification: exclusion rule alternatives* | property (inferred)

Overlap:
- 1: F-167 (the specification keeps the refused examples marked "Not allowed"), F-52 (`RationalQuantity`). Searched "RationalQuantity", "where`-clause", "exclusion rule".
- 4: F-167, F-184 (R-331). Searched "R-331".
- 6: none found for R-404; F-166 (covariance on the team's latest word). Searched "R-404", "covariant".
- 7: F-57 ("refused as a cyclic hierarchy", the numeral coercion into `T`). Searched "cyclic hierarchy".
- 3, 5: none found. Searched "R-389", "widen".

Checks: R-331, R-404 NEGATIVE-VERIFIED and 389 FIXED, agree (S1). `AltEmptyCoerce` not searched (S1). No SC finding.

Shape: several subjects (the specification: refused examples; the checker: coercions; walk; the compiled runtime: prelude). Title: the rule refuses spec examples, and alternatives run; claims 4 to 7 are side facts on other subjects.
~~~

### F-48
- The map's line: F-48 · rewritten in place: "the checker: instantiation exclusion" (owner F-44) · defects: R-406 (2); R-414 (3) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-excl "the checker: instantiation exclusion", owner F-44 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 2, ledger row 406.
- Defect: claim 3, ledger row 414.
- Group of overlap O10, "Instantiation exclusion: the rule and its kinds": what the rule compares, the Flag example (R-406) and R-414; with F-21 (in this chunk), F-44 (in this chunk), F-47 (in this chunk), F-67 (not in this chunk, chunk sizes), F-129 (not in this chunk, chunk sizes), F-131 (not in this chunk, chunk integers), F-167 (in this chunk), F-184 (in this chunk).
- Group of overlap O11, "Walk's R-416": walk refuses two instantiations of one trait (R-416); with F-44 (in this chunk), F-91 (not in this chunk, chunk arrays), F-129 (not in this chunk, chunk sizes), F-155 (not in this chunk, chunk overloading), F-167 (in this chunk), F-252 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
  - claim 6: role evidence, fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-48 "The compiled checker's exclusion rule compares type arguments"

Claims:
1. The checker's exclusion rule compares type arguments, and sizes only when both are literals. *the checker: exclusion rule* | property
2. Two boolean arguments count as no exclusion: `Flag[\true\]` and `Flag[\false\]` pass the checker and die in code generation (R-406). *the checker: exclusion rule* | defect (R-406)
3. A static parameter beside another argument counts as no exclusion and dies at load with `ClassFormatError` (R-414). *the checker: exclusion rule* | defect (R-414)
4. Two literal sizes do exclude (R-402, fixed). *the checker: exclusion rule* | property
5. `XXXNatExcludeChecker`, `XXXBoolExtendsTwice`, `XXXNatExtendsTwice`. *the checker: exclusion rule* | tests
6. The code is `TypeAnalyzer.scala:548-555`, "Todo: Handle bool args". *the checker: exclusion rule* | detail

Overlap:
- 2: F-67 (the same `Flag` example, R-406), F-167 (R-406, R-414). Searched "row 406", "Flag[".
- 3: F-129 (R-414), F-167. Searched "row 414".
- 1, 4: F-44 points here. Searched "row 402".

Checks: the three tests found; `TypeAnalyzer.scala:548-555` agrees; R-406, R-414 NEGATIVE-VERIFIED, 402 FIXED, agree (S1). No SC finding.

Shape: one subject (the checker: exclusion rule). Title: what the rule compares; the body serves it.
~~~

### F-52
- The map's line: F-52 · stays as it is: "the specification: instantiation exclusion and the examples it refuses" (owner F-167) · refreshed (was split).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: S-excl "the specification: instantiation exclusion and the examples it refuses", owner F-167 (claims 1, 2, 3, 4).
- Group of overlap O13, "Refused examples and the alternatives to the rule": the specification's examples that the rule refuses, the forest rule and route C; with F-45 (in this chunk), F-46 (in this chunk), F-47 (in this chunk), F-136 (not in this chunk, chunk sizes), F-167 (in this chunk), F-168 (not in this chunk, chunk integers).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role evidence, fate stays
  - claim 3: role condition, fate stays
  - claim 4: role evidence, fate stays
- Its claims, from claims-checker-1.md, word for word:

~~~
## F-52 "Neither path can use `RationalQuantity`"

Claims:
1. Neither path can use `RationalQuantity` as the specification declares it. *the specification: refused examples* | property
2. The checker refuses `conditionalExtension.fss`'s declaration as a cyclic type hierarchy. *the checker: conditional extension* | property
3. Walk runs that test only because nothing instantiates the trait; a probe that does fails. *walk: conditional extension* | property
4. Measured by probes that `84aef6a4f` removed. *the specification: refused examples* | history

Overlap:
- 1: F-47 (`RationalQuantity` among the refused examples), F-168 (its chapter stays under a superseded callout). Searched "RationalQuantity".
- 2: F-255 (conditional extension in the subtype relation). Searched "Cyclic type hierarchy", "conditional extension".
- 3: none found.

Checks: `conditionalExtension.fss` found; the probe files deleted by `84aef6a4f`, agrees (S1). No SC finding.

Shape: one subject (the specification: refused examples). Title: `RationalQuantity` unusable; the body serves it.
~~~

### F-62
- The map's line: F-62 · split: keeps "the checker: comprises clauses and closed traits" (owner F-72) · parts: "walk: comprises clauses" (4) to F-29 · defects: R-595, R-596 (3); R-407 (4) · refreshed (was rewritten).
- Shape: several subjects. Disposition: split.
- Subjects of its claims: C-compr "the checker: comprises clauses and closed traits", owner F-72 (claims 1, 2, 3); W-compr "walk: comprises clauses", owner F-29 (claims 4).
- A part goes to another entry: claim 4, subject "walk: comprises clauses", owner F-29, to F-29 (in this chunk).
- Defect: claim 3, ledger rows 595, 596.
- Defect: claim 4, ledger row 407.
- Group of overlap O6, "The value-level reading of comprises": R-487, R-489, R-490, R-546, R-547 and R-407: generic subtraits, the tower closure and coverage; with F-29 (in this chunk), F-46 (in this chunk), F-72 (in this chunk), F-76 (not in this chunk, chunk overloading), F-121 (in this chunk), F-145 (not in this chunk, chunk overloading), F-171 (in this chunk), F-175 (in this chunk).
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

### F-64
- The map's line: F-64 · rewritten in place: "the checker: comprises clauses and closed traits" (owner F-72) · defects: R-354 (1) · refreshed (was split).
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: C-compr "the checker: comprises clauses and closed traits", owner F-72 (claims 1, 2, 3, 4, 5).
- Defect: claim 1, ledger row 354.
- Group of overlap O7, "The ellipsis comprises": the refusal of a type that extends a trait whose comprises has ... (R-354); with F-63 (not in this chunk, chunk export), F-72 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role condition, fate stays
  - claim 5: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-64 "The compiled checker refuses every type that an api declares ... that extends a trait whose `comprises` clause has `...`"

Claims:
1. The checker refuses every api-declared type that extends a trait whose `comprises` has `...`, listed or not (R-354). *the checker: ellipsis comprises* | defect (R-354)
2. So `comprises { T, ... }` cannot stand in an api that declares `T`. *the checker: ellipsis comprises* | property
3. The refusal runs only when the checker checks an api, so a component's types may extend such a trait. *the checker: ellipsis comprises* | property
4. The specification allows `...` in an api and a listed extender; only a draft note refuses it, and a release build leaves draft notes out. *the specification: ellipsis comprises* | property
5. `XXX3q` and `XXX10p` pin the refusal, so a fix for listed types turns them red. *the checker: ellipsis comprises* | tests

Overlap:
- 1: F-72 ("leaves the ellipsis refusal of F-64 (R-354, open)"), F-63. Searched "R-354", "ellipsis".
- 4: F-171 (the specification's reading of `comprises`). Searched "traits.tex".

Checks: tests found; R-354 NEGATIVE-VERIFIED, agrees; `traits.tex` heading found (S2). No SC finding.

Shape: mostly a defect (the checker: ellipsis comprises, R-354). Title: the refusal; the body serves it.
~~~

### F-70
- The map's line: F-70 · rewritten in place: "the checker: written static arguments against their bounds" (owner) · defects: R-470 (2) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-written "the checker: written static arguments against their bounds", owner F-70 (claims 1, 2, 3, 4).
- Defect: claim 2, ledger row 470.
- Group of overlap O39, "R-470": a static argument checked against its bound, where clauses; with F-244 (in this chunk), F-250 (in this chunk), F-256 (in this chunk), F-291 (not in this chunk, chunk overloading).
- Group of overlap O46, "Where clauses": the three forms the checker builds (R-470, R-748, R-752, R-773, R-774); with F-181 (not in this chunk, chunk classes), F-244 (in this chunk), F-250 (in this chunk), F-251 (in this chunk), F-255 (in this chunk), F-256 (in this chunk), F-281 (not in this chunk, chunk overloading), F-320 (not in this chunk, chunk classes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role evidence, fate stays
  - claim 4: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-70 "The compiled checker checks a static argument written at a dotted method call against its parameter's bound"

Claims:
1. At a dotted method call the checker checks written static arguments against their bounds and refuses a miss, "No such method" (R-651, fixed). *the checker: written static arguments* | property
2. At a top-level call it matches kinds only, so `n[\String\]("d")` passes for a `Number`-bounded parameter (R-470). *the checker: written static arguments* | defect (R-470)
3. `MethodStaticArgsBoundNamesOther*` accept; no test pins the refusal, a probe showed it. *the checker: written static arguments* | tests
4. R-470 can have no gated test, since the harness has no form for a program the specification refuses and the checker accepts. *the harness and the gate: test forms* | property

Overlap:
- 2: F-291, F-244, F-250, F-256 (R-470). Searched "row 470".
- 1: none found. Searched "row 651", "No such method".
- 4: none found. Searched "no form".

Checks: tests found; R-470 NEGATIVE-VERIFIED, 651 FIXED, agree (S2). No SC finding.

Shape: one subject (the checker: written static arguments), with a harness limit beside it. Title: bound checked at dotted, not top-level, calls; the body serves it.
~~~

### F-72
- The map's line: F-72 · rewritten in place: "the checker: comprises clauses and closed traits" (owner) · defects: R-487 (3); R-489 (4); R-490 (5).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-compr "the checker: comprises clauses and closed traits", owner F-72 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 3, ledger row 487.
- Defect: claim 4, ledger row 489.
- Defect: claim 5, ledger row 490.
- Group of overlap O6, "The value-level reading of comprises": R-487, R-489, R-490, R-546, R-547 and R-407: generic subtraits, the tower closure and coverage; with F-29 (in this chunk), F-46 (in this chunk), F-62 (in this chunk), F-76 (not in this chunk, chunk overloading), F-121 (in this chunk), F-145 (not in this chunk, chunk overloading), F-171 (in this chunk), F-175 (in this chunk).
- Group of overlap O7, "The ellipsis comprises": the refusal of a type that extends a trait whose comprises has ... (R-354); with F-63 (not in this chunk, chunk export), F-64 (in this chunk).
- Sent here by the map: claim 7 of F-76 (not in this chunk, chunk overloading), subject "the checker: comprises clauses and closed traits", owner F-72.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-72 "The compiled checker reads a `comprises` clause for a generic subtrait as the team's 2012 texts do"

Claims:
1. The checker lets a generic subtrait extend a closed trait when the trait table knows at least one immediate extender and each is below a listed type (P-44). *the checker: comprises clauses* | property
2. This leaves F-64's ellipsis refusal (R-354) as it was. *the checker: ellipsis comprises* | pointer
3. An extender in another compilation unit escapes the check (R-487). *the checker: comprises clauses* | defect (R-487)
4. The verdict changes when the extender renames its type variable (R-489). *the checker: comprises clauses* | defect (R-489)
5. Extenders are found by the simple text of the trait's name (R-490). *the checker: comprises clauses* | defect (R-490)
6. `ComprisesGenericSubtrait`. *the checker: comprises clauses* | tests

Overlap:
- 1: F-62, F-171 (the specification states the rule). Searched "P-44", "ComprisesGenericSubtrait".
- 3: F-76, F-171, F-175 (R-487). Searched "R-487".
- 4, 5: F-171 (R-489, R-490: "the compiled checker departs in three ways"). Searched "row 489", "row 490".

Checks: test found; R-354, R-487, R-489, R-490 NEGATIVE-VERIFIED, agree (S2). No SC finding.

Shape: one subject (the checker: comprises clauses). Title: the rule for a generic subtrait; the body serves it, and its three defects repeat F-171.
~~~

### F-94
- The map's line: F-94 · merged into F-227: the followups merged it into F-227 · parts: "the checker: speed, memos and memory" (3) to F-65 · cut: history 2 · check: false today · refreshed.
- Shape: mostly history or plan. Disposition: merged. Merged into F-227 (in this chunk): the followups merged it into F-227.
- Subjects of its claims: C-compr "the checker: comprises clauses and closed traits", owner F-72 (claims 1, 2, 4, 5); C-speed "the checker: speed, memos and memory", owner F-65 (claims 3).
- A part goes to another entry: claim 3, subject "the checker: speed, memos and memory", owner F-65, to F-65 (not in this chunk, chunk export).
- Claims to move out of the entry, by kind: history 2.
- Today's checks: false today.
- Group of overlap O47, "Closed traits and the element bound": the normal form's expansion and Number's case (R-686, R-687, R-688, R-689, R-690); with F-90 (not in this chunk, chunk arrays), F-151 (not in this chunk, chunk arrays), F-227 (in this chunk), F-229 (not in this chunk, chunk arrays).
- Group of overlap O53, "Memos and speed": the memos, the 8,000-byte limit, the stage times; with F-43 (not in this chunk, chunk export), F-65 (not in this chunk, chunk export), F-231 (not in this chunk, chunk export), F-235 (not in this chunk, chunk export), F-236 (not in this chunk, chunk export), F-240 (not in this chunk, chunk export).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-227
  - claim 2: role history, fate cut
  - claim 3: role claim, fate move F-65
  - claim 4: role evidence, fate move F-227
  - claim 5: fate move F-227
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-94 "The compiled checker checks the array family under the bound"

1. The compiled checker checks the array family under `T extends { Number, MultiplicativeRing[\T\] }` and calls through such a parameter. — *the checker: closed traits and bounds*; kind: **property**; overlap: F-227 (the same calls through a closed-trait bound, R-686, R-687, R-689, R-690); F-151 and F-90 own the library's bound itself; checks: stale: `Number` has no `comprises` clause now, so no library call meets the closed-trait case (false today; followups-checker-3).
2. Its refusals and crashes there (R-686, R-687, R-689, R-690), `squaredNorm(me)` among them, had one cause, the normal form's expansion of the closed trait. — *the checker: closed traits and bounds*; kind: **history**; checks: rows all FIXED (scout).
3. A memo on the trait table keeps the count stage within its 900-second limit (R-688). — *the checker: speed and memos*; kind: **property**; overlap: F-65 (the trait-table memo of `parents` and `excludesClause`, "900-second limit"), F-235 (the solver's memos); checks: R-688 FIXED (scout).
4. Gated by `OverloadTwoBoundsClosed*` and `compiler_tests/*TwoBoundsClosedTrait`. — kind: **tests**; checks: found, 16 files (scout).
5. Detail in `rung-array-bound` and `rung-checker-bounds` reports. — kind: **pointer**.

- Shape: several subjects (the checker: closed traits and bounds; the checker: speed and memos); mostly history once claim 1 is false.
- Title: claim 1; the body tells how it came about and adds an unrelated memo. The followups merged it into F-227.
~~~

### F-225
- The map's line: F-225 · split: keeps "the checker: self types and intersections" (owner) · parts: "the code generator: casts of self and intersection receivers" (11, 12) to F-377, copying 15 · defects: R-1094 (2); R-1094 (5) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: C-self "the checker: self types and intersections", owner F-225 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 14, 15, 16); G-selfcast "the code generator: casts of self and intersection receivers", owner F-377 (claims 11, 12).
- A part goes to another entry: claims 11, 12, subject "the code generator: casts of self and intersection receivers", owner F-377, to F-377 (in this chunk).
- Defect: claim 2, ledger row 1094.
- Defect: claim 5, ledger row 1094.
- Group of overlap O48, "Self types": C[\X\] & X, casts of self, getters (R-713, R-786); with F-227 (in this chunk), F-258 (not in this chunk, chunk overloading), F-277 (not in this chunk, chunk overloading), F-318 (not in this chunk, chunk overloading), F-377 (in this chunk), F-385 (not in this chunk, chunk sizes), F-394 (not in this chunk, chunk classes), F-406 (not in this chunk, chunk classes), F-408 (not in this chunk, chunk export).
- Sent here by the map: claim 7 of F-406 (not in this chunk, chunk classes), subject "the checker: self types and intersections", owner F-225.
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

### F-227
- The map's line: F-227 · rewritten in place: "the checker: comprises clauses and closed traits" (owner F-72) · cut: history 5 · defects: R-712 (4); R-713 (6) · check: false today · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: C-compr "the checker: comprises clauses and closed traits", owner F-72 (claims 1, 2, 3, 4, 6, 7, 8); C-over "the checker: the overloading rules", owner F-75 (claims 5).
- Claims to move out of the entry, by kind: history 5.
- Defect: claim 4, ledger row 712.
- Defect: claim 6, ledger row 713.
- Today's checks: false today.
- Group of overlap O38, "Intersection types and coverage": the Meet Rule by coverage, the intersection, R-546, R-547; with F-76 (not in this chunk, chunk overloading), F-175 (in this chunk), F-384 (not in this chunk, chunk sizes), F-386 (in this chunk), F-408 (not in this chunk, chunk export).
- Group of overlap O47, "Closed traits and the element bound": the normal form's expansion and Number's case (R-686, R-687, R-688, R-689, R-690); with F-90 (not in this chunk, chunk arrays), F-94 (in this chunk), F-151 (not in this chunk, chunk arrays), F-229 (not in this chunk, chunk arrays).
- Group of overlap O48, "Self types": C[\X\] & X, casts of self, getters (R-713, R-786); with F-225 (in this chunk), F-258 (not in this chunk, chunk overloading), F-277 (not in this chunk, chunk overloading), F-318 (not in this chunk, chunk overloading), F-377 (in this chunk), F-385 (not in this chunk, chunk sizes), F-394 (not in this chunk, chunk classes), F-406 (not in this chunk, chunk classes), F-408 (not in this chunk, chunk export).
- Group of overlap O74, "The flat tower and Number": RR32 a sibling, Number declares nothing (R-528); with F-79 (not in this chunk, chunk numerals), F-131 (not in this chunk, chunk integers), F-139 (not in this chunk, chunk integers), F-151 (not in this chunk, chunk arrays), F-168 (not in this chunk, chunk integers), F-323 (not in this chunk, chunk natives), F-324 (not in this chunk, chunk integers), F-366 (not in this chunk, chunk numerals).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role history, fate cut
  - claim 6: role condition, fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-227 "The compiled checker replaces a closed trait among an intersection's conjuncts"

1. The checker replaces a closed trait in an intersection by its listed types that no other conjunct excludes, only where the excluding conjunct names no type or inference variable. — *the checker: closed traits and bounds*; kind: **property**; overlap: F-94 (the same cause, "the normal form's expansion of the closed trait"); checks: stale: `Number` has no `comprises` clause now, so no library call meets the closed-trait case (false today, as to the library; followups-checker-3).
2. Below a union, an inference variable takes the whole union as one upper bound, and a type variable is tried through its bound and against each member. — *the checker: closed traits and bounds*; kind: **property**; overlap: none found (searched `pSubInner`, `normConjunct`); checks: sound (scout).
3. So a call through a parameter bounded by a closed trait and an excluding bound checks, and such a generic beside a declaration on the closed trait is a valid overloading (R-686, R-687, R-689, R-690, R-711). — *the checker: closed traits and bounds*; kind: **property**; overlap: F-94 (same rows); checks: rows FIXED (scout).
4. A call whose argument only carries the parameter, `Box[\T\]`, under a ground second bound stays refused (R-712). — *the checker: closed traits and bounds*; kind: **defect** (R-712); overlap: none found (searched "R-712"); checks: R-712 NEGATIVE-VERIFIED, agrees (scout).
5. The overloading on a question Appendix I leaves open was accepted, then refused, then accepted again since the exclusion test reads the bounds (F-277). — *the checker: overloading exclusion test*; kind: **history**.
6. Walk refuses that overloading at load (R-713, contested). — *walk: load checks of overloading*; kind: **defect** (R-713); overlap: F-277 ("R-713's pair is accepted and runs, and walk refuses it at load"); checks: R-713 CONTESTED, agrees (scout).
7. Gated by `*TwoBoundsClosedTrait` and `*TwoGroundBounds*ClosedTrait`. — kind: **tests**; checks: found (scout).
8. Detail in `rung-checker-bounds` report. — kind: **pointer**.

- Shape: several subjects (the checker: closed traits and bounds; the checker: overloading exclusion test; walk: load checks of overloading).
- Title: claims 1 and 2; the body serves it except the history and walk's R-713 (claims 5 and 6).
~~~

### F-244
- The map's line: F-244 · merged into F-250: a summary of F-250, F-251, F-255 and F-256 · cut: plan 5 · defects: R-773 (2); R-751, R-752, R-775 (6) · refreshed.
- Shape: one subject. Disposition: merged. Merged into F-250 (in this chunk): a summary of F-250, F-251, F-255 and F-256.
- Subjects of its claims: C-where "the checker: where clauses and conditional extension", owner F-250 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Claims to move out of the entry, by kind: plan 5.
- Defect: claim 2, ledger row 773.
- Defect: claim 6, ledger rows 751, 752, 775.
- Group of overlap O39, "R-470": a static argument checked against its bound, where clauses; with F-70 (in this chunk), F-250 (in this chunk), F-256 (in this chunk), F-291 (not in this chunk, chunk overloading).
- Group of overlap O46, "Where clauses": the three forms the checker builds (R-470, R-748, R-752, R-773, R-774); with F-70 (in this chunk), F-181 (not in this chunk, chunk classes), F-250 (in this chunk), F-251 (in this chunk), F-255 (in this chunk), F-256 (in this chunk), F-281 (not in this chunk, chunk overloading), F-320 (not in this chunk, chunk classes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-250
  - claim 2: fate move F-250
  - claim 3: fate move F-250
  - claim 4: fate move F-250
  - claim 5: role history, fate cut
  - claim 6: fate move F-250
  - claim 7: fate move F-250
  - claim 8: fate move F-250
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-244 "The three `where` forms that the checker builds ... hold where the where-clauses probe tested them"

1. The three `where` forms the checker builds (conditional extension, a function's or method's condition, `AnyList`'s `comprises` clause) hold where the probe tested them. — *the checker: where clauses*; kind: **property**; overlap: F-250, F-251, F-255, F-256 (each owns one form); checks: sound (scout).
2. A member checked under a conditional extension's condition stays callable where it fails (R-773). — *the checker: where clauses*; kind: **defect** (R-773); overlap: F-255 ("a member checked under the condition stays callable where the condition fails (R-773)"); checks: R-773 NEGATIVE-VERIFIED, agrees (scout).
3. A type variable opened from a `comprises` clause passes the escape, two-value and Amin–Tate tests. — *the checker: where clauses*; kind: **property**; overlap: F-251 (same three tests); checks: sound (scout).
4. A method's constraint on its trait's parameter bounds that parameter inside the method and is checked at a dotted call (R-748). — *the checker: where clauses*; kind: **property**; overlap: F-250 (method condition bounds the parameter), F-256 (dotted call); checks: R-748 FIXED (scout).
5. Swift, Rust and Haskell scope such a member to the condition, which P-151 holds as still to build. — *the checker: where clauses*; kind: **plan**.
6. Opening a `comprises` clause has two other open rows, 751 and 752; R-775, a crash, is fixed (F-281). — *the checker: where clauses*; kind: **defect** (R-751, R-752); overlap: F-251 (R-752); checks: 751, 752 NEGATIVE-VERIFIED, 775 FIXED (scout).
7. F-250 (R-470) and F-256 give the constraints not yet read. — kind: **pointer**.
8. Detail in the where-clauses probe B.1 to B.3, B.6. — kind: **pointer**.

- Shape: one subject (the checker: where clauses), mostly a summary of F-250, F-251, F-255 and F-256.
- Title: claim 1 with its one open hole; the body serves it, but every claim but 5 is said in another entry.
~~~

### F-250
- The map's line: F-250 · rewritten in place: "the checker: where clauses and conditional extension" (owner) · cut: history 5 · defects: R-470 (3) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-where "the checker: where clauses and conditional extension", owner F-250 (claims 1, 2, 3, 4, 5, 6, 7).
- Claims to move out of the entry, by kind: history 5.
- Defect: claim 3, ledger row 470.
- Group of overlap O39, "R-470": a static argument checked against its bound, where clauses; with F-70 (in this chunk), F-244 (in this chunk), F-256 (in this chunk), F-291 (not in this chunk, chunk overloading).
- Group of overlap O46, "Where clauses": the three forms the checker builds (R-470, R-748, R-752, R-773, R-774); with F-70 (in this chunk), F-181 (not in this chunk, chunk classes), F-244 (in this chunk), F-251 (in this chunk), F-255 (in this chunk), F-256 (in this chunk), F-281 (not in this chunk, chunk overloading), F-320 (not in this chunk, chunk classes).
- Group of overlap O49, "Fusion and the generic distribute": the fusion pairs, the method condition, the casts at the fallbacks; with F-85 (not in this chunk, chunk inference), F-242 (not in this chunk, chunk inference), F-243 (not in this chunk, chunk inference), F-248 (not in this chunk, chunk inference), F-253 (not in this chunk, chunk overloading).
- Sent here by the map: claim 8 of F-281 (not in this chunk, chunk overloading), subject "the checker: where clauses and conditional extension", owner F-250.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role history, fate cut
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-250 "Inside a declaration, the compiled checker reads a `where` clause's trait constraint `X extends B` as a bound of `X`"

1. Inside a declaration, the checker reads a `where` trait constraint `X extends B` as a bound of `X`. — *the checker: where clauses*; kind: **property**; overlap: F-244 (R-748, method constraint bounds the parameter), F-256; checks: sound (scout).
2. A constraint on the declaration's own static parameter joins that parameter's bound in the arrow, so a call is checked against it. — *the checker: where clauses*; kind: **property**; overlap: F-256 (constraints checked where they apply); checks: sound (scout).
3. A static argument written at a top-level call is not checked against that bound, so `g[\String\]("s")` is accepted (R-470). — *the checker: where clauses*; kind: **defect** (R-470); overlap: F-70 ("not one written at a top-level function call"), F-256 (R-470), F-244, F-291 (names R-470 on another case); checks: R-470 NEGATIVE-VERIFIED, agrees (scout).
4. F-256 holds the other places and limits. — kind: **pointer**.
5. The library edits that landed with this reading are F-242's and F-85's. — kind: **history**.
6. Tests named inline: `WhereBoundMethodChecker`, `XXXWhereBoundFunctionCall`. — kind: **tests**; checks: found (scout).
7. Detail in `rung-library-distribute` report. — kind: **pointer**.

- Shape: one subject (the checker: where clauses).
- Title: claims 1 and 2; the body serves it, with a history of the library edits.
~~~

### F-251
- The map's line: F-251 · rewritten in place: "the checker: where clauses and conditional extension" (owner F-250) · cut: history 7 · defects: R-752 (5) · check: false today · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: C-where "the checker: where clauses and conditional extension", owner F-250 (claims 1, 2, 3, 4, 5, 6, 8, 9); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 7).
- Claims to move out of the entry, by kind: history 7.
- Defect: claim 5, ledger row 752.
- Today's checks: false today.
- Group of overlap O27, "Sizes at a where clause": the opening of where-clause variables and sizes in comprises (R-307); with F-121 (in this chunk), F-129 (not in this chunk, chunk sizes), F-140 (not in this chunk, chunk sizes), F-146 (not in this chunk, chunk sizes), F-176 (not in this chunk, chunk sizes), F-181 (not in this chunk, chunk classes), F-222 (not in this chunk, chunk sizes), F-270 (in this chunk), F-377 (in this chunk).
- Group of overlap O46, "Where clauses": the three forms the checker builds (R-470, R-748, R-752, R-773, R-774); with F-70 (in this chunk), F-181 (not in this chunk, chunk classes), F-244 (in this chunk), F-250 (in this chunk), F-255 (in this chunk), F-256 (in this chunk), F-281 (not in this chunk, chunk overloading), F-320 (not in this chunk, chunk classes).
- Group of overlap O50, "AnyList and List": the comprises ... where clause and conditional LexicographicOrder; with F-243 (not in this chunk, chunk inference), F-255 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role requirement, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: role history, fate cut
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-251 "A type `where`-clause variable of a `comprises` clause is opened at a call"

1. A type `where`-clause variable of a `comprises` clause is opened at a call, as a size is (F-146). — *the checker: where clauses*; kind: **property**; overlap: F-256 ("bounded by its binding and by the clause's constraints on it, where it is opened"), F-270 (opened size), compiler.md:184; checks: sound (scout).
2. `AnyList`'s `comprises { List[\E\] } where [\E\]`, once a comment, is in the library. — *the library: AnyList*; kind: **property**; overlap: F-243 ("a comment of the team's made live"); checks: stale: `addLeft` and `addRight` stay in `AnyList`, departing from P-151 (R-799, contested), not said (false today).
3. The opened type is bounded by the binding's bound and the clause's constraints. — *the checker: where clauses*; kind: **property**; overlap: F-256 (same); checks: sound (scout).
4. The checker refuses the opened type where another is declared, gives two values two types, and refuses Amin and Tate's unsound shape. — *the checker: where clauses*; kind: **property**; overlap: F-244 (same three tests); checks: sound (scout).
5. It does not open such a trait reached as a parent (R-752). — *the checker: where clauses*; kind: **defect** (R-752); overlap: F-244 (R-752); checks: R-752 NEGATIVE-VERIFIED, agrees (scout).
6. Walk binds the variable as a symbolic type at load. — *walk: where clauses*; kind: **property**; overlap: none found (searched "symbolic type"); checks: sound (scout).
7. On the rung's tree the distance went 49 to 45 (R-636's four sites), with `addLeft`, `addRight` and the comprehension's unwrap respelled. — *the harness and the gate: distance and count*; kind: **history**; checks: R-636 FIXED (scout).
8. Tests: four `OpenType*Checker` and two walk tests. — kind: **tests**; checks: found (scout).
9. Detail in `rung-anylist-comprises/REPORT.md`. — kind: **pointer**.

- Shape: several subjects (the checker: where clauses; the library: AnyList; walk: where clauses).
- Title: claims 1 and 2, a checker rule and a library line; the body serves both.
~~~

### F-255
- The map's line: F-255 · rewritten in place: "the checker: where clauses and conditional extension" (owner F-250) · cut: history 9 · defects: R-781 (3); R-773 (5); R-774 (6); no row named (7) · check: unsettled, to investigate · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: C-where "the checker: where clauses and conditional extension", owner F-250 (claims 1, 2, 3, 4, 5, 6, 7, 8, 10, 11); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 9).
- Claims to move out of the entry, by kind: history 9.
- Defect: claim 3, ledger row 781.
- Defect: claim 5, ledger row 773.
- Defect: claim 6, ledger row 774.
- Defect: claim 7, ledger row .
- Today's checks: unsettled, to investigate.
- Group of overlap O46, "Where clauses": the three forms the checker builds (R-470, R-748, R-752, R-773, R-774); with F-70 (in this chunk), F-181 (not in this chunk, chunk classes), F-244 (in this chunk), F-250 (in this chunk), F-251 (in this chunk), F-256 (in this chunk), F-281 (not in this chunk, chunk overloading), F-320 (not in this chunk, chunk classes).
- Group of overlap O50, "AnyList and List": the comprises ... where clause and conditional LexicographicOrder; with F-243 (not in this chunk, chunk inference), F-251 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: fate stays
  - claim 8: role requirement, fate stays
  - claim 9: role history, fate cut
  - claim 10: role evidence, fate stays
  - claim 11: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-255 "The compiled checker reads conditional extension in its subtype relation"

1. A type that extends another under a `where` clause binding no variable and holding trait constraints only is a subtype exactly where the constraints hold. — *the checker: conditional extension*; kind: **property**; overlap: F-244 (one of the three forms), revival-changes.md:76; checks: sound (scout).
2. The `extends` entry, value parameters and members are checked with the constraints holding; static parameters, the own `where`, `excludes`, `comprises` and other entries without. — *the checker: conditional extension*; kind: **property**; overlap: none found (searched "conditional extension"); checks: sound (scout).
3. The disambiguator drops every trait's and object's `throws` clause and contract, so these are not checked (R-781). — *the checker: dropped clauses*; kind: **defect** (R-781); overlap: F-181 (R-781); checks: R-781 NEGATIVE-VERIFIED, agrees (scout).
4. A clause that binds a variable or holds a non-trait constraint is read as a parent at every instance. — *the checker: conditional extension*; kind: **property**; overlap: none found; checks: sound (scout).
5. A member checked under the condition stays callable where it fails (R-773). — *the checker: conditional extension*; kind: **defect** (R-773); overlap: F-244 (R-773); checks: R-773 NEGATIVE-VERIFIED, agrees (scout).
6. Walk and the compiled run time read the extension at every instance (R-774). — *walk: conditional extension*; kind: **defect** (R-774); overlap: F-181 (R-774), revival-changes.md:81; checks: R-774 NEGATIVE-VERIFIED, agrees (scout).
7. Other readers of `extends` in the checker ignore the condition: the ancestors see it at no instance, the inherited `excludes` at every instance; none moved a library result, and no ledger row holds them. — *the checker: conditional extension*; kind: **defect** (no row); overlap: none found (searched `excludesClause`, `ancestors`: F-65 names `excludesClause` for its memo only); checks: stale: no ledger row holds this (unsettled, to investigate).
8. In the library, `List` extends `LexicographicOrder[\List[\E\],E\]` only where `E extends StandardTotalOrder[\E\]`, with `ZeroIndexed[\E\]` and its `=` outside the condition. — *the library: AnyList*; kind: **property**; overlap: F-243 (same sentence); checks: `List.fss:106-107`, `:124-128` match (scout).
9. On the rung's tree this cleared the distance's `a CMP b` site and added none. — *the harness and the gate: distance and count*; kind: **history**.
10. Nine tests, one of them, `CondExtendInheritedMember`, noting that the code generator's analyzer reads the parent at every instance. — kind: **tests**; checks: found (scout).
11. Detail in `rung-checker-conditional-extension` report. — kind: **pointer**.

- Shape: several subjects (the checker: conditional extension; the checker: dropped clauses; walk: conditional extension; the library: AnyList).
- Title: claim 1; the body serves it, but claim 3 (R-781, `throws` and contracts) answers another question.
~~~

### F-256
- The map's line: F-256 · rewritten in place: "the checker: where clauses and conditional extension" (owner F-250) · cut: history 9 · defects: no row named (3); R-470 (6); R-777 (7); R-778 (8) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-where "the checker: where clauses and conditional extension", owner F-250 (claims 1, 2, 3, 4, 5, 6, 7, 8, 10, 11); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 9).
- Claims to move out of the entry, by kind: history 9.
- Defect: claim 3, ledger row .
- Defect: claim 6, ledger row 470.
- Defect: claim 7, ledger row 777.
- Defect: claim 8, ledger row 778.
- Group of overlap O39, "R-470": a static argument checked against its bound, where clauses; with F-70 (in this chunk), F-244 (in this chunk), F-250 (in this chunk), F-291 (not in this chunk, chunk overloading).
- Group of overlap O46, "Where clauses": the three forms the checker builds (R-470, R-748, R-752, R-773, R-774); with F-70 (in this chunk), F-181 (not in this chunk, chunk classes), F-244 (in this chunk), F-250 (in this chunk), F-251 (in this chunk), F-255 (in this chunk), F-281 (not in this chunk, chunk overloading), F-320 (not in this chunk, chunk classes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role condition, fate stays
  - claim 8: fate stays
  - claim 9: role history, fate cut
  - claim 10: role evidence, fate stays
  - claim 11: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-256 "The compiled checker checks a `where` clause's trait constraints where they apply"

1. At a dotted call, a candidate whose `where` clause constrains its owner's static parameter is not applicable where the receiver's argument breaks it. — *the checker: where clauses*; kind: **property**; overlap: F-244 (R-748, "checked at a dotted call"), F-250; checks: sound (scout).
2. A trait constraint in a function's or method's `where` makes its `nat` and `int` variables static parameters of the arrow, inferred at the call, with one more solve for sizes. — *the checker: where clauses*; kind: **property**; overlap: none found (searched "where-clause variable"); checks: sound (scout).
3. Walk and the compiled path both refuse a function's or method's type `where`-clause variable at name binding. — *the checker: where clauses*; kind: **defect** (no row named); overlap: none found (searched "is undefined"); checks: sound (scout).
4. A trait's or object's own constraint is checked where its type is used, also at a constructor call. — *the checker: where clauses*; kind: **property**; overlap: none found; checks: sound (scout).
5. A `comprises` clause's type variable is bounded by its binding and constraints where opened and in an extender's check; in a self-naming bound the opened type stands for it. — *the checker: where clauses*; kind: **property**; overlap: F-251 (same bound); checks: sound (scout).
6. Not read: constraints whose bound names the method's own parameters at a dotted call, those naming a `where` variable at a type's use, and a static argument at a top-level call (R-470). — *the checker: where clauses*; kind: **defect** (R-470); overlap: F-250 and F-70 (R-470), F-244; checks: R-470 NEGATIVE-VERIFIED (scout).
7. Walk runs a dotted call that breaks a method's condition (R-777). — *walk: where clauses*; kind: **defect** (R-777); overlap: revival-changes.md:81, none in FACTS (searched "R-777"); checks: R-777 NEGATIVE-VERIFIED (scout).
8. A `comprises` clause's `where` variable captures a same-named static parameter in another declaration's bound (R-778). — *the checker: where clauses*; kind: **defect** (R-778); overlap: none found (searched "R-778"); checks: R-778 NEGATIVE-VERIFIED (scout).
9. These checks moved no site of the count or distance. — *the harness and the gate: distance and count*; kind: **history**.
10. Eight tests. — kind: **tests**; checks: found (scout).
11. Detail in `rung-checker-where-checks` report and its `SKEPTIC.md`. — kind: **pointer**.

- Shape: one subject (the checker: where clauses), with walk defects.
- Title: the title is general; the body's claims serve it, as a list of places and limits.
~~~

### F-121
- The map's line: F-121 · merged into F-62: one clause, AnyIntegral's comprises, whose present reading F-62 holds · defects: R-831 (4); no row named (5) · refreshed.
- Shape: mostly history or plan. Disposition: merged. Merged into F-62 (in this chunk): one clause, AnyIntegral's comprises, whose present reading F-62 holds.
- Subjects of its claims: C-compr "the checker: comprises clauses and closed traits", owner F-72 (claims 1, 2, 3, 4, 6, 7, 8); C-speed "the checker: speed, memos and memory", owner F-65 (claims 5).
- Defect: claim 4, ledger row 831.
- Defect: claim 5, ledger row .
- Group of overlap O6, "The value-level reading of comprises": R-487, R-489, R-490, R-546, R-547 and R-407: generic subtraits, the tower closure and coverage; with F-29 (in this chunk), F-46 (in this chunk), F-62 (in this chunk), F-72 (in this chunk), F-76 (not in this chunk, chunk overloading), F-145 (not in this chunk, chunk overloading), F-171 (in this chunk), F-175 (in this chunk).
- Group of overlap O27, "Sizes at a where clause": the opening of where-clause variables and sizes in comprises (R-307); with F-129 (not in this chunk, chunk sizes), F-140 (not in this chunk, chunk sizes), F-146 (not in this chunk, chunk sizes), F-176 (not in this chunk, chunk sizes), F-181 (not in this chunk, chunk classes), F-222 (not in this chunk, chunk sizes), F-251 (in this chunk), F-270 (in this chunk), F-377 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-62
  - claim 2: fate move F-62
  - claim 3: fate move F-62
  - claim 4: fate move F-62
  - claim 5: fate move F-62
  - claim 6: role condition, fate move F-62
  - claim 7: role requirement, fate move F-62
  - claim 8: fate move F-62
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-121, "The team's spelling of `AnyIntegral`'s `comprises` clause stays a comment"

- Claims:
  - c1 · property · the library: AnyIntegral comprises clause · The team's `comprises Integral[\I\] where [\I\]` stays a comment, and the live clause lists the five integer types (P-44).
  - c2 · pointer · · The compiled checker accepts the live clause (F-62).
  - c3 · property · the checker: comprises where-clause opening · The compiled checker opens a listed type's `where`-clause variables of `nat`, `int` or a type (F-146, F-251).
  - c4 · defect · the checker: comprises where-clause opening · As the team wrote it, the clause is ill-formed: the checker reports that `I` does not satisfy `Integral[\I\]`'s bound (no row; R-831 is the front end's refusal on a trait with a coercion).
  - c5 · defect · the checker: memory on FortressLibrary · With the bound written in, the apis check clean, but `FortressLibrary`'s overloading checks run out of memory at 4 GB (`TypeAnalyzer.ancestors`) and finish at 11 GB.
  - c6 · history · the library: AnyIntegral comprises clause · Neither variant is reachable on `main`; the probe's fix and clause are at the end of its report.
  - c7 · plan · the library: AnyIntegral comprises clause · Whether the clause becomes live is an open question whose default leaves it a comment; of the commented clauses P-151 builds only `AnyList`'s.
  - c8 · pointer · · Detail in `facts-slice-2.md` and `perf-probes/anyintegral-comprises-where/REPORT.md`.
- Overlap:
  - c1: F-62 (the tower closure checks as written, P-44); F-171 ("Whether the team's commented `comprises Integral[\I\] where [\I\]` is valid is open (F-121)"). Searched `comprises Integral`, `AnyIntegral`.
  - c3: F-146 (sizes), F-251 (type variables), F-270 (sizes, the same opening). Searched `opens`, `fresh`.
  - c4: none found (searched `does not satisfy`, `Ill-formed`).
  - c5: F-255 names `TypeAnalyzer.ancestors` for another subject (conditional parents). Searched `TypeAnalyzer.ancestors`, `11 GB`, `out of memory`: no other entry.
- Checks: no finding. Scout: R-831 NEGATIVE-VERIFIED agrees; `TypeAnalyzer.scala:1032` found inside `ancestors`.
- Shape: mostly history or plan, with two defects (c4, c5) that have no row. Title: the clause stays a comment and no decision says if it is valid; the body serves it, but c5 (the checker's memory) is a separate subject.
~~~

### F-148
- The map's line: F-148 · stays as it is: "walk: where clauses and conditional extension" (owner) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: W-where "walk: where clauses and conditional extension", owner F-148 (claims 1, 2, 3, 4).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: role evidence, fate stays
  - claim 4: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-148, "Under walk, a `where` clause's bound on a static parameter bounds that parameter alone"

- Claims:
  - c1 · property · walk: where-clause bounds · Under walk a `where` clause's bound on a static parameter bounds that parameter alone.
  - c2 · detail · walk: where-clause bounds · The bound goes into the parameter's own extends list, since every unbounded parameter of a load shares the top type's one list.
  - c3 · tests · walk: where-clause bounds · Gated by `WhereBoundOverloadWalk.fss` and `OverrideAfterWhereBoundWalk.fss`.
  - c4 · pointer · · Detail in `rung-walk-override/SKEPTIC.md` section 3.
- Overlap:
  - c1: none found (searched `extends list`, `WhereBound`, `where` clause); F-250, F-256, F-181 hold the checker's and code generator's `WhereBound*` tests, a different rule.
- Checks: no finding. Scout: both tests found.
- Shape: one subject. Title: a `where` bound bounds its parameter alone; the body serves it.
~~~

### F-270
- The map's line: F-270 · split: keeps "the checker: comprises clauses and closed traits" (owner F-72) · parts: "walk: comprises clauses" (4) to F-29, copying 9 · defects: R-1173 (6); R-682 (7) · check: cites a thing that is gone · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: C-compr "the checker: comprises clauses and closed traits", owner F-72 (claims 1, 2, 3, 5, 6, 7, 8, 9, 10); W-compr "walk: comprises clauses", owner F-29 (claims 4).
- A part goes to another entry: claim 4, subject "walk: comprises clauses", owner F-29, to F-29 (in this chunk).
- Defect: claim 6, ledger row 1173.
- Defect: claim 7, ledger row 682.
- Today's checks: cites a thing that is gone or moved.
- Group of overlap O27, "Sizes at a where clause": the opening of where-clause variables and sizes in comprises (R-307); with F-121 (in this chunk), F-129 (not in this chunk, chunk sizes), F-140 (not in this chunk, chunk sizes), F-146 (not in this chunk, chunk sizes), F-176 (not in this chunk, chunk sizes), F-181 (not in this chunk, chunk classes), F-222 (not in this chunk, chunk sizes), F-251 (in this chunk), F-377 (in this chunk).
- Group of overlap O90, "Per-type storage": unboxed per-type storage and decision A; with F-18 (not in this chunk, chunk sizes), F-159 (not in this chunk, chunk arrays), F-317 (not in this chunk, chunk arrays), F-333 (not in this chunk, chunk natives).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role claim, fate move F-29
  - claim 5: role requirement, serves 1, fate stays
  - claim 6: role condition, serves 1, fate stays
  - claim 7: role condition, serves 1, fate stays
  - claim 8: role condition, serves 1, fate stays
  - claim 9: role evidence, serves 1, 4, fate stays, copies F-29
  - claim 10: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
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
~~~

### F-377
- The map's line: F-377 · rewritten in place: "the code generator: casts of self and intersection receivers" (owner) · defects: R-695, R-991, R-1050, R-1051 (3); R-1070 (8); R-1173 (9) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: G-selfcast "the code generator: casts of self and intersection receivers", owner F-377 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14).
- Defect: claim 3, ledger rows 695, 991, 1050, 1051.
- Defect: claim 8, ledger row 1070.
- Defect: claim 9, ledger row 1173.
- Group of overlap O27, "Sizes at a where clause": the opening of where-clause variables and sizes in comprises (R-307); with F-121 (in this chunk), F-129 (not in this chunk, chunk sizes), F-140 (not in this chunk, chunk sizes), F-146 (not in this chunk, chunk sizes), F-176 (not in this chunk, chunk sizes), F-181 (not in this chunk, chunk classes), F-222 (not in this chunk, chunk sizes), F-251 (in this chunk), F-270 (in this chunk).
- Group of overlap O48, "Self types": C[\X\] & X, casts of self, getters (R-713, R-786); with F-225 (in this chunk), F-227 (in this chunk), F-258 (not in this chunk, chunk overloading), F-277 (not in this chunk, chunk overloading), F-318 (not in this chunk, chunk overloading), F-385 (not in this chunk, chunk sizes), F-394 (not in this chunk, chunk classes), F-406 (not in this chunk, chunk classes), F-408 (not in this chunk, chunk export).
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

### F-386
- The map's line: F-386 · rewritten in place: "the code generator: casts of self and intersection receivers" (owner F-377) · defects: R-1072 (7) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: G-selfcast "the code generator: casts of self and intersection receivers", owner F-377 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 7, ledger row 1072.
- Group of overlap O38, "Intersection types and coverage": the Meet Rule by coverage, the intersection, R-546, R-547; with F-76 (not in this chunk, chunk overloading), F-175 (in this chunk), F-227 (in this chunk), F-384 (not in this chunk, chunk sizes), F-408 (not in this chunk, chunk export).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role condition, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
  - claim 7: role condition, fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-386 "A dotted call on a value whose static type is an intersection … compiles as a call on the conjunct"

Claims:
1. A dotted call on a value typed by an intersection in which no conjunct lies below the others compiles as a call on the conjunct that has the declaration the checker chose — the code generator: intersection receivers — property
2. Such a type comes from a call typed by the intersection of its candidates' return types (P-60) and from a `typecase` binder whose arm's type is neither below nor above the selector's — the checker: intersection types — property
3. The code generator casts the receiver to that conjunct, the most specific where several qualify, else the first; the value's own method runs, as under walk — the code generator: intersection receivers — property
4. Where the conjuncts are two instances of one generic trait, as in `app`, the choice changes no answer, by reading (P-43); no test calls such a method — the code generator: intersection receivers — property
5. A getter goes to a conjunct whose method of that name takes no argument; a method overloaded across conjuncts and a generic method compile too — the code generator: intersection receivers — property
6. On the one library this emits `__filter` — the code generator: measure on the one library — detail
7. The checker refuses a method of a type parameter's bound on such a value where a conjunct is the parameter (R-1072) — the checker: intersection types — defect (R-1072)
8. Tests: two compiled tests — the code generator: intersection receivers — tests
9. Detail in `rung-intersection-receiver/REPORT.md` — the code generator: intersection receivers — pointer

Overlap:
- 1, 3, 5: F-384 ("A method call on a name typed by an intersection compiles by F-386's cast"). Searched [intersection], [__filter].
- 2: F-76 ("by the intersection of the return types of its most specific declarations"); F-408 ("P-60's tie is typed by its intersection"); F-175 (the specification's reading, "its type is the intersection of its most specific declarations' return types"); F-227 (a closed trait among an intersection's conjuncts). Searched [intersection].
- 4: F-44 (the exclusion rule, P-43). Searched [two instances of one generic trait].
- 7: none found in FACTS. Searched [R-1072]. Skill: `compiler.md:158`.

Checks: sound as checked; R-1072 NEGATIVE-VERIFIED agrees.

Shape: one subject (the code generator: intersection receivers), with the checker's source of such types and its gap.
Title: a call on an intersection-typed receiver goes to the chosen declaration's conjunct; the body serves it.
~~~

### F-167
- The map's line: F-167 · rewritten in place: "the specification: instantiation exclusion and the examples it refuses" (owner) · defects: R-331 (6); R-406 (8); R-414 (9) · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: S-excl "the specification: instantiation exclusion and the examples it refuses", owner F-167 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Defect: claim 6, ledger row 331.
- Defect: claim 8, ledger row 406.
- Defect: claim 9, ledger row 414.
- Group of overlap O10, "Instantiation exclusion: the rule and its kinds": what the rule compares, the Flag example (R-406) and R-414; with F-21 (in this chunk), F-44 (in this chunk), F-47 (in this chunk), F-48 (in this chunk), F-67 (not in this chunk, chunk sizes), F-129 (not in this chunk, chunk sizes), F-131 (not in this chunk, chunk integers), F-184 (in this chunk).
- Group of overlap O11, "Walk's R-416": walk refuses two instantiations of one trait (R-416); with F-44 (in this chunk), F-48 (in this chunk), F-91 (not in this chunk, chunk arrays), F-129 (not in this chunk, chunk sizes), F-155 (not in this chunk, chunk overloading), F-252 (not in this chunk, chunk overloading).
- Group of overlap O12, "The bare Nothing": the draft's bare Nothing and the forms that exclusion refuses; with F-21 (in this chunk), F-184 (in this chunk).
- Group of overlap O13, "Refused examples and the alternatives to the rule": the specification's examples that the rule refuses, the forest rule and route C; with F-45 (in this chunk), F-46 (in this chunk), F-47 (in this chunk), F-52 (in this chunk), F-136 (not in this chunk, chunk sizes), F-168 (not in this chunk, chunk integers).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: fate stays
  - claim 8: role condition, fate stays
  - claim 9: role condition, fate stays
  - claim 10: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-167 "The specification states instantiation exclusion and keeps each example that the rule refuses"

Claims:
1. The specification states instantiation exclusion and keeps each example that the rule refuses, marked "Not allowed" — the specification: instantiation exclusion — property
2. The calculi of Appendix A carry a callout that they predate the rule — the specification: instantiation exclusion — property
3. It builds P-97 — the specification: instantiation exclusion — pointer
4. It bars a `where`-clause variable from an `extends` clause's static arguments — the specification: instantiation exclusion — property
5. The covariance example, the empty list, the empty optional value and `Object`'s algebraic supertraits each stand beside the library's shape, which runs on both paths — the specification: instantiation exclusion — property
6. Except `Nothing[\String\]` on the compiled prelude (R-331) — the code generator: the prelude's `Nothing` — defect (R-331)
7. A subtrait of every instantiation stays as the counterexample that introduces the rule, and the internal appendix's refused examples get a callout each — the specification: instantiation exclusion — property
8. The checker does not refuse an object that extends two instantiations differing only in a `bool` argument (R-406) — the checker: instantiation exclusion — defect (R-406)
9. Nor one that extends two instantiations of one trait where one argument is the object's own static parameter (R-414) — the checker: instantiation exclusion — defect (R-414)
10. Detail in `rung-spec-route-a/decision-record.md` sections 2, 3 and 4.2 — the specification: instantiation exclusion — pointer

Overlap:
- 1, 5, 7: F-21 ("marks it 'Not allowed' beside the parametric `Nothing[\T\]` … (F-167)"); F-47 ("The exclusion rule refuses some of the specification's own examples"). Searched [Not allowed], [Nothing[], [instantiation exclusion].
- 2, 4: none found. Searched [Appendix A], [predate].
- 6: F-47 ("`Nothing[\String\]` does not yet run on the compiled path's prelude (R-331, F-167)"); F-184 ("compiles only against the compiled prelude's own `Nothing` (R-331, P-90)"). Searched [R-331].
- 8: F-48 ("passes the checker and dies in code generation (R-406, `XXXBoolExtendsTwice`)"); F-67 ("(R-406, open, a part of P-40 still to build)"). Searched [R-406].
- 9: F-48 ("dies at load with `ClassFormatError` (R-414, `XXXNatExtendsTwice`)"); F-129 ("passes the checker and dies at load (R-414)"). Searched [R-414].

Checks: sound as checked; R-331, R-406, R-414 NEGATIVE-VERIFIED agree.

Shape: several subjects (the specification: instantiation exclusion; the checker: instantiation exclusion; the code generator: the prelude's `Nothing`).
Title: the specification states the rule and keeps the refused examples; claims 1 to 7 serve it, and claims 6, 8 and 9 are the implementations' gaps, which F-47 and F-48 also hold.
~~~

### F-171
- The map's line: F-171 · rewritten in place: "the specification: comprises clauses" (owner) · defects: no row named (6); R-407 (7); R-487 (8); R-489 (9); R-490 (10) · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: S-compr "the specification: comprises clauses", owner F-171 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12).
- Defect: claim 6, ledger row .
- Defect: claim 7, ledger row 407.
- Defect: claim 8, ledger row 487.
- Defect: claim 9, ledger row 489.
- Defect: claim 10, ledger row 490.
- Group of overlap O6, "The value-level reading of comprises": R-487, R-489, R-490, R-546, R-547 and R-407: generic subtraits, the tower closure and coverage; with F-29 (in this chunk), F-46 (in this chunk), F-62 (in this chunk), F-72 (in this chunk), F-76 (not in this chunk, chunk overloading), F-121 (in this chunk), F-145 (not in this chunk, chunk overloading), F-175 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role condition, fate stays
  - claim 8: role condition, fate stays
  - claim 9: role condition, fate stays
  - claim 10: role condition, fate stays
  - claim 11: fate stays
  - claim 12: fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-171 "The specification reads a `comprises` clause as the restart's Types chapter does"

Claims:
1. The specification reads a `comprises` clause as the restart's Types chapter does: every value of the trait is a value of a listed type — the specification: comprises clauses — property
2. So a trait or object that extends the closed trait must be below a listed type, with two exceptions — the specification: comprises clauses — property
3. A trait with a `comprises` clause of its own may stay unlisted if each of its listed types is below a listed type of the closed trait — the specification: comprises clauses — property
4. A trait with static parameters may stay unlisted if at least one type extends it and every one is below a listed type — the specification: comprises clauses — property
5. A listed type may be an instantiation at the trait's static parameters or `where`-clause variables — the specification: comprises clauses — property
6. The text does not say whether a bare type variable may be listed — the specification: comprises clauses — defect (no row; an open question of the text)
7. Walk overflows its stack on a bare type variable listed (R-407) — walk: comprises clauses — defect (R-407)
8. The checker checks only the closed trait's immediate subtypes (R-487) — the checker: comprises clauses — defect (R-487)
9. The checker reads the clause in the subtrait's own type-variable names (R-489) — the checker: comprises clauses — defect (R-489)
10. The checker finds extenders by the simple text of a name (R-490) — the checker: comprises clauses — defect (R-490)
11. Whether the team's commented `comprises Integral[\I\] where [\I\]` is valid is open (F-121) — the specification: comprises clauses — pointer
12. Detail in `rung-spec-comprises/decision-record.md` section 2, and `traits.tex:246-269` — the specification: comprises clauses — pointer

Overlap:
- 1 to 5: F-175 ("The specification reads a `comprises` clause at the level of values in every passage"); F-76 ("which reads `comprises` at the level of values"); F-72 (the checker's reading for a generic subtrait). Searched [level of values], [comprises]. Skill: `revival-changes.md:30`.
- 6, 11: F-121 ("stays a comment, and no decision says whether …"). Searched [comprises Integral], [F-121].
- 7: F-62 ("passes the checker and overflows walk's exclusion test (R-407)"). Searched [R-407].
- 8: F-72 ("escapes the check, the hole that P-44 leaves (R-487)"); F-76 ("escapes it (R-487)"); F-175 (R-487). Searched [R-487].
- 9: F-72 ("The verdict changes when the extender renames its type variables"). Searched [R-489].
- 10: F-72 ("found by the simple text of the trait's name (R-490)"). Searched [R-490].

Checks: sound as checked; R-407, R-487, R-489, R-490 NEGATIVE-VERIFIED agree.

Shape: several subjects (the specification: comprises clauses; the checker: comprises clauses; walk: comprises clauses).
Title: the specification's value-level reading of `comprises`, as the restart's; claims 1 to 6 serve it, claims 7 to 10 are the implementations' gaps, held also by F-62, F-72, F-76 and F-175.
~~~

### F-175
- The map's line: F-175 · merged into F-171: the same value-level reading as F-171; Appendix I's three departures go with it as bare verdicts · cut: defect 7 · defects: R-487 (5); R-546 (6) · check: a ledger row's status disagrees · check: see its claims file · refreshed.
- Shape: one subject. Disposition: merged. Merged into F-171 (in this chunk): the same value-level reading as F-171; Appendix I's three departures go with it as bare verdicts.
- Subjects of its claims: S-compr "the specification: comprises clauses", owner F-171 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Claims to move out of the entry, by kind: defect 7.
- Defect: claim 5, ledger row 487.
- Defect: claim 6, ledger row 546.
- Today's checks: a ledger row's status disagrees; c7 is false today: R-547 is FIXED (`ec01be9f5`), as the plan's list of 2026-11-30 found. F-175 is corrected tonight apart from this map; the writer of its chunk reads the corrected entry, and its merge into F-171 stands..
- Group of overlap O6, "The value-level reading of comprises": R-487, R-489, R-490, R-546, R-547 and R-407: generic subtraits, the tower closure and coverage; with F-29 (in this chunk), F-46 (in this chunk), F-62 (in this chunk), F-72 (in this chunk), F-76 (not in this chunk, chunk overloading), F-121 (in this chunk), F-145 (not in this chunk, chunk overloading), F-171 (in this chunk).
- Group of overlap O38, "Intersection types and coverage": the Meet Rule by coverage, the intersection, R-546, R-547; with F-76 (not in this chunk, chunk overloading), F-227 (in this chunk), F-384 (not in this chunk, chunk sizes), F-386 (in this chunk), F-408 (not in this chunk, chunk export).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate move F-171
  - claim 2: role requirement, serves 1, fate move F-171
  - claim 3: role condition, serves 1, fate move F-171
  - claim 4: role condition, serves 3, fate move F-171
  - claim 5: role condition, serves 1, fate move F-171
  - claim 6: role condition, serves 1, fate move F-171
  - claim 7: role condition, serves 1, fate cut
  - claim 8: role evidence, serves 1, fate move F-171
- Its claims, from evidence/claims-spec.md, word for word:

~~~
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
~~~

### F-184
- The map's line: F-184 · rewritten in place: "both paths: generic references without static arguments" (owner) · defects: no row named (1); no row named (3) · refreshed.
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: B-bare "both paths: generic references without static arguments", owner F-184 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 1, ledger row .
- Defect: claim 3, ledger row .
- Group of overlap O10, "Instantiation exclusion: the rule and its kinds": what the rule compares, the Flag example (R-406) and R-414; with F-21 (in this chunk), F-44 (in this chunk), F-47 (in this chunk), F-48 (in this chunk), F-67 (not in this chunk, chunk sizes), F-129 (not in this chunk, chunk sizes), F-131 (not in this chunk, chunk integers), F-167 (in this chunk).
- Group of overlap O12, "The bare Nothing": the draft's bare Nothing and the forms that exclusion refuses; with F-21 (in this chunk), F-167 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role evidence, fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
- Its claims, from claims-arrays.md, word for word:

~~~
## F-184, "A generic object referenced without its static arguments is a static error on the compiled path ..."

- Claims:
  1. [defect] {the checker: bare generic references} A generic object referenced without its static arguments is a static error compiled, and the checker never consults the expected type for it.
  2. [detail] {the checker: bare generic references} `b: Box[\ZZ32\] = Box` fails as an ill-formed type, and a bare `Empty` as an argument or a field's default as `T is not in the kind env`.
  3. [defect] {walk: bare generic references} Walk fails on both.
  4. [property] {the checker: bare generic references} Writing the static argument avoids both.
  5. [property] {the library: Maybe} So a bare `Nothing` compiles only against the prelude's own `Nothing` (R-331, P-90).
  6. [pointer] Detail in `compiler-probes/maybe-inference/inference.md`.
- Overlaps:
  - 1-3: none found [Box[\ZZ32\] = Box]; F-21 is the Working Draft's bare `Nothing`, another question.
  - 5: F-47, F-167 ("`Nothing[\String\]` on the compiled prelude (R-331)") [R-331].
- Checks: R-331 NEGATIVE-VERIFIED, agrees; the report cites no heading (scout 1, 4). No stale finding.
- Shape: mostly a defect.
- Title: states the refusal; the body serves it.
~~~

