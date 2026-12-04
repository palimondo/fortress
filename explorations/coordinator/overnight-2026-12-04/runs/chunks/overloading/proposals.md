<!-- The writer's proposals for the re-sort's chunk "overloading", 2026-12-04: for each entry, where each claim of its old text stands now, by the claim numbers of plan.md, the claims that came in, the departures from the map, the sentences added, the meaning, and the questions; each entry's whole new line is in proposals.apply and clean.txt. -->

# Proposals for the chunk "overloading"

Nothing was run. Every settlement is a bounded read, or comes from `assessment.md`, which I checked where I relied on it. F-405 is kept as it stands (the assessment's `keep`).

The fix round (from `check.md` and `cold-read.md`) changed F-26, F-269, F-49, F-75, F-76, F-77, F-80, F-277, F-281, F-142, F-252, F-253, F-257, F-258, F-375, F-155, F-223 and the new imports entry; returned F-419 to its line at the base; made F-416's claim a new entry, F-?1; added R-?2; and rewrote R-416 and R-?1. Each change is under its entry below, marked "Fix round".

Files: `proposals.apply` (28 entry lines, one new entry F-?1, two merges: F-245 into F-281, F-292 into F-296); `splits/F-281/` (`kept.md`, `new-1.md`, the new imports entry, and `repoint.md`; no `section.txt`, since the new entry goes in F-281's section, "The checker and the one library"); `proposals.rewrite` (R-416, R-539, R-936, R-499, R-572); `proposals.add` (R-?1, R-?2); `repoint.md`; `concepts.md`; `clean.txt` (the 28 lines, F-?1 and the new imports entry).

F-281 both splits and takes a merge. `proposals.apply` holds F-281's line for `merge F-245 into F-281`, and it is the same text as `splits/F-281/kept.md`. Run the split, then the merge; or drop the line from `proposals.apply` if `record.py merge` can take F-281's current line.

## Parts kept for other chunks

- F-76: "On the compiled path, a generic declaration instantiated at an intersection type dies as it loads (R-559)." Kept for the chunk comprises, which writes it into F-377. "The checker checks a `comprises` clause only at the closed trait's immediate subtypes, so a type in another component below a generic subtrait escapes it (R-487)." Kept for the chunk comprises, which writes it into F-72. Copy `rung-return-type-rule/decision-record.md` section 4 with the first and section 3 with the second. Neither is gated by F-76's tests; their rows hold their reproducers. The assessment notes that F-377's opening would not lead a searcher for R-559 to it; that is the comprises chunk's to settle.
- F-281: "The export check reads every operator too, each under its declared name only (F-287)." Kept for the chunk export, into F-282. "Outside its trait, a self type whose `comprises` clause lists types at a `where`-clause variable is read as the trait type (`TypeAnalyzer.selfComprised`), so `AnyList`'s `||` is checked." Kept for the chunk comprises, into F-250, with `ComprisesWhereFunctionalMethodChecker` and `XXXComprisesWhereFunctionalMethodBounds` copied.

## Givers outside the chunk

- F-403 (chunk integers), claims 7 to 9: to the new imports entry, not to F-26 as the map says. F-26's opening, the choice on declared domains, would not lead a searcher for "an imported api's operator joins the library's overload set" to them; the new entry's opening does. Added from the report: the run was on a filled cache, and on an empty one walk refuses the AplCore program at load (`rung-boolean-equivalence/REPORT.md`, line 117 and decision 3; R-342). F-403's tests, `BooleanEquivalenceWalk` and `OneLibraryBooleanEquivalence`, test `EQV` on booleans, not the import, so I did not copy them; the report section is copied.
- F-379 (chunk integers), claims 7 and 8: to F-375, not to F-252 as the map says. F-375's opening ("a generic declaration beside a plain one over an object type") leads a searcher for them; F-252's does not. F-375 already held R-1044, R-697 and the merger; it now says "so a valid pair at `ZZ64` loads" and gives F-379's example under R-697. Nothing is added to F-252.
- F-416 (chunk classes), claim 7: to a new entry, F-?1, "Under walk, an operator that nothing declares, used in a chain such as `x APPROX y`, is refused at load with the compiled path's message, 'Operator APPROX is not defined.'", with `tests/UndeclaredChainOperatorWalk.fss` and `rung-front-end-build/REPORT.md`, "What changed and why, row by row", in the section "Landed semantics". Fix round: the map sent it to F-419, whose opening could hold it only as a second claim; the two refusals change apart (`FTraitOrObject.visitTrait` against the operator's lookup), so by `resort.md`, "Where a claim goes", the claim gets a new entry. F-419 is unchanged.

## The new imports entry (splits/F-281/new-1.md)

- Opening: "An import adds an api's declarations of a name to the importing unit's overload set for that name, beside the unit's own and the library's, on both paths." No FACTS opening named imports and overload sets.
- From F-281: claims 5 to 7 (on-demand imports once, `except`; R-813; R-814), with `OperatorPrefixInfixImport`, `ImportExceptOverload` and `rung-symbolic-check/REPORT.md` section 3, section 1 copied.
- From F-155: claim 5's first half, "Walk checks as one family the overloads of one name that two imported apis declare", stated with P-181 as the set it asks, so not as a defect; "an import alias does not separate them" as R-1181's verdict (an alias binds nothing on either path). Its source, `apl/mg/NOTES-swap.md` item 6, moves with it.
- From F-403: claims 7 to 9 (above).
- Added: "two imported declarations of one signature load, walk running one of the two bodies by no rule (R-1147)". The decision: a worker who imports two apis with one signature would otherwise expect P-181's refusal. Source: R-1147 (NEGATIVE-VERIFIED), as the assessment found.
- Fix round: R-814's case is "an infix operator", as its claim says. The tests now gate "the compiled claims"; the walk claims are "observed, with no test".
- Departure from the map: the map makes the new entry "the checker: imports". It holds both paths, since P-181 asks one set on both and the walk claims would otherwise have no owner.

## F-26

- Claims: 1 opening, its contrast ("not by the order in which they are written") the body's first sentence. 2, 3, 4 stay. 5 names its row: R-780 (the assessment; the row is this case word for word), in place of F-405. 6: the generic dotted method's rule is stated here, the one home (F-253 now points here), and R-1134 is left to F-405, its one home. 7, 8 stay: dispatch after a conversion has no other owner, and it serves the same call (the assessment allowed keeping it). 9 removed: two generic overloads whose static parameters agree but whose `where` clauses differ share one symbolic instance. The decision looked for: a worker who writes such overloads. No test or library declaration has such a pair, and R-478's notes keep the case with the team's TODO (`FGenericFunction.java`). R-478 is FIXED, so citing it for an open case was wrong. The alternative is a new row for the `where`-clause case. Section 5.5 of the report went with claim 9. 10 stays.
- Came in: F-252's claim 17, which F-26 already stated; F-403's claims went to the new entry.
- Meaning: unchanged, but for claim 9's removal.
- Fix round: claim 6 again states R-1134 as an exception, "which walk reads as one, dropping the trait's (R-1134; F-405, the generic dotted methods)"; the first text stated the defect's behaviour as the rule. Claim 5's "two generic ones" became "two with static parameters of their own, one inside the other, in a generic trait", R-780's case. Claim 9's defect is filed as the new row R-?2 (`resort.md`: a case the code does not handle, which only a FIXED row's notes held); its removal from F-26 stands, since no test or library declaration reaches it.

## F-27

- Claims: 1 to 3 stay. 4: "Equal declared domains are refused (F-274)", a pointer to the refusal's home. 5, 6 stay. 7: "still" cut. 8: the tests named (settled: `ComprisesMeetWalk`, `ComprisesMeetViaExclusion` and `ComprisesCoverReturn` gate the cover, section 6; the rung added `GenericBesidePlainReturnParam`, promoted since R-550's fix, and `XXXGenericBesidePlainReturnRule`, section 4). The scout's "only under `compiler_tests/`" was of an older tree.
- Meaning: unchanged.

## F-269 (investigate)

- Claims: 1 opening, stays. 2 and 4 kept as they stand, now in the past, with R-341's status said: fixed by `c41c3d2b0`, whose closing note ran C4's `MAX` pair and a sized `Vector` `+` pair, rc 0; the probe's refusal was observed before that fix and not since. 3 removed (history: C4's former `MAX` pair). The decision looked for: a worker who writes a program operator beside the library's; C4 no longer has the pair, and R-341's note records that it runs. 5 and 6 cut to R-342, which holds the cache's mechanism and that deleting a program's entries does not help. 7 stays: a test that depends on the check must run from an empty cache; a test writer decides by it.
- Question: under walk, on an empty caches folder at the base, does `explorations/apl/mg/elemwise_nat_probe.fss` load, or is it still refused at its `×[\T extends Number, I\]` beside `MultiplicativeRing.×`? If it loads, claims 2 and 4 go. If it is refused, they need a new row, R-341 being closed.
- Not settled: claim 1, "only when the program declares two or more". By P-181 a single declaration joins the set too. Whether the unchecked single declaration is a defect is a question for the coordinator; I kept the claim. Evidence against it: `tools/orientation/regression/key.md:339` records a program with one declaration of `+` refused through the harness (`NumberOpenTraitPlusBesideArrayWalk`).
- Fix round: claim 6 restored, against my first round's cut: "walk runs this check only when it analyses the library afresh, not when it reads the library back from its cache, ...; deleting the program's own entries does not bring the check back". Without it the cold reader took the cached component for the program's (against R-342 and `interpreter.md`). Claim 5, the route of the entry's own claim, is kept, worded as R-342 gives it (above, "5 and 6 cut to R-342" no longer holds). "Both were observed before `c41c3d2b0`" became "The refusal and the probe's were observed before R-341 was fixed"; the commit is the history's.

## F-291

- Claims: 1 opening; 2 and 3, the defects, the body's first sentence. 4 stays. 5 stays without "its test cost is F-292" (F-292 is merged and its run cut). 6: the property kept, "(R-832, fixed since)" cut. 7, 8 stay. 9: `Shell.java:378` became a pointer to F-296. 10 stays.
- Meaning: unchanged.

## F-49

- Claims: 1 stays. 2 corrected: the checker refused the probe's pair, which wrote `E extends Any`; in a trait as an invalid overloading, and at the top level by `checkBoundAny`, which fires only on the bound as written (read in `OverloadingChecker.checkBoundAny`). The old words read as if an unbounded type parameter fell under the rule, against F-174. 3 stays.
- Evidence: the probes `FillBoxAny` and `FillWalk` left the tree in `84aef6a4f`; the review's section 2 records them. Stated as observed once.
- Meaning: claim 2 narrowed to its support.
- Fix round: "since an arrow is an instance of `E`" cut. The review gives the trait's refusal, 'Invalid overloading of fill in trait Filler', with no reason; its arrow reason is for `array1`'s own parameter. The message is now quoted. "The probe's pair" became "the compiled probe's pair (`FillBoxAny`, `Filler[\E extends Any\]`)", since the reader took it for walk's probe.

## F-50 (investigate)

- Claims: 1 opening, without "(F-174)" and "now"; the specification's statement is the body's first sentence. 2 kept, its example cut: the library's `CAP` on `ScalarRange[\I\]` beside `Range2D[\I,J\]` is false today (the ranges carry no static parameters, `Library/RangeInternals.fsi`; the checker count is 0, F-53). A pointer to F-277 is added for the bounds that the exclusion test reads. 3, 4, 5 stay.
- Question: does the compiled checker at the base accept the review's `DifferMIE` shape, two generic declarations whose domains exclude only through an ancestor and a bound? If it does, the general claim narrows.
- Meaning: the false example cut; otherwise unchanged.

## F-75

- Claims: 1, 2 opening. 3 marked with its record (decision record, section 2). 4: "a worker chose that width, and the curator has not decided it" became "that width is a worker's choice", with its record (decision record, section 1; `rung-return-rule-object/REPORT.md`). The review queue holds the item (`review-queue.md:240`). 5 stays. 6: "(R-542, fixed; F-376)" became "(F-376)". 7, 8, 9 stay.
- Meaning: unchanged.
- Fix round: the opening names the two rules only, "over every instance of two overloads, and a positional rule for two generic declarations in the more-specific relation"; the object-type limit, which was broader than the body's, and the positional rule's definition moved to the body. The width's pointer is now `rung-return-rule-object/REPORT.md`, "Decisions", item 2 (the decision record's section 1 builds the rule, not the width); the note names review-queue item 568 for the width and item 60 for the positional rule.

## F-76

- Claims: 1 opening, with the path into the specification moved to the body. 2 the body. 3 stays, "Open:" cut. 4, 5 stay. 6, 7 kept for other chunks (above). 8 gone at the base (R-547 FIXED), not brought back. 9 stays.
- Meaning: unchanged.
- Fix round: the intersection sentence reordered, the conditions first: "When a call's most specific declarations tie without coercion, and the argument's static type lies below closed traits and above the types that they list, the checker types the call by the intersection of their return types."

## F-77

- Claims: 1 opening. 2 moved to the body. 3 stays. 4: the sentence now stands on R-589 (a generic declaration is not applicable where its arguments have several minimal common supertypes), with the report's measure (decision D1). R-555 is cut from it: it is CONTESTED, and its program has `Apple` extend two instances of `Cmp`, which Fortress forbids (its notes). 5 stays.
- Meaning: unchanged; the row that holds it corrected.
- Fix round: the report's measured stop is cut. It was walk's join, '** bug! Join(Int, FlatString) not a singleton', of decision D1 (R-555), fixed since at `669b77d03`; it is not R-589's, and the entry read it in the present. The sentence now stands on R-589 alone, "walk does not find a generic declaration applicable at dispatch". The opening says who refused the families: the compiled checker.

## F-80

- Claims: 1, 2 stay. 3 is now a pointer to F-223, the one home of the abstract-beside-concrete refusal. 4 stays. 5 cut to the pointer (F-281 holds the operators). 6, 7 stay.
- Meaning: unchanged.
- Fix round: claim 3 keeps its condition "in the same trait". Without it the sentence covered an object that inherits the two, which the checker refuses by the Meet Rule (`XXXFunctionalMethodMeetAbstractSibling`). The memo's key names the context's signatures too, as F-43 gives it.

## F-245, merged into F-281

- Claim 1 removed (history: 5 errors on climb batch 21's first run, 191 on its base). The decision looked for: a worker who reads the distance; F-53 holds its values.
- Claim 2 is F-281's own claim 1.
- Claims 3, 4 removed (history: the full-check stage, R-809, the split of 186 into 54, 124 and 8). The decision looked for: a worker who weighs the library's errors; the stage's edits no longer match the tree, and the distance is 0.
- Claim 5 to F-142, which already states it; the map sends it to F-281, whose opening is the compiled checker's.
- Claim 6 is F-142's measurement, kept there with its source.
- Claim 7: `rung-symbolic-check/REPORT.md` section 5 is in F-281; `perf-probes/symbolic-operators/REPORT.md` section 1.5 is in F-142; the other reports served claims 1, 3 and 4.
- Live citers: F-81, F-276, F-278 (chunk arrays) cite F-245 for the breakdown; `repoint.md` asks the applier to cut each "F-245". Fix round: `tools/orientation/regression/key.md:258` and `:264` cite F-245 beside F-81 and F-281; `repoint.md` now cuts "F-245" from both.

## F-265

- Claims: 1 opening alone. 2, 3 cut to a bare verdict with R-471, which holds the stop, its message and its route (settled: `abm.meetPut` before unification, read in `EvaluatorBase.java`). "(R-471, open)" lost "open". 4, 5, 6 stay without line numbers. 7: the evidence's kind stated, "Read in the tree"; R-471's missing test is the row's. 8 stays.
- For the ledger pass: R-471 has no reproducer and its probe is gone.
- Meaning: unchanged.

## F-277

- Claims: 1, 2 opening. 3 stays. 4: "a batch's default that the curator has not decided" became "a batch's choice at a default (F-225)". 5 stays; `FunctionalMethod.ast` written as "`FunctionalMethod`'s `ast`" (settled: the member `ast()` of `compiler/index/FunctionalMethod.java`, not a file). 6 removed as the map says (history: the full check's 8 pairs, 191 to 183, the count stage 98). The decision looked for: a worker who changes the exclusion test; P-157 holds why the change was made, and the values changed since. 7, 8 stay, each with its row's few words saying that it is contested. 9, 10, 11 stay.
- Meaning: unchanged.
- Fix round: "The second arrow" had no first. It now reads: "For a functional method, the exclusion test reads a second arrow, made from the declaration's own parameters (`FunctionalMethod`'s `ast`), beside the plain one, only where those differ from `parameters()`", from the comment above `exclusionArrows` in `OverloadingChecker.scala`.

## F-281 (split: kept and new-1)

- Claims: 1 opening, without the values. 2 removed as the map says (F-53 holds the values); "The distance and the count stages run this check (F-53, their values)" keeps what a reader needs. 3 stays, its line number cut. 4 kept for F-282, 8 for F-250 (above). 5 to 7 to the new entry. 9 reworded to stand alone: "A program whose self type's `comprises` clause lists a generic type that gives a member's body also compiles (F-384)", R-812's fixed number cut. 10 removed (its referent, F-245's run, is cut). 11: the import tests went with claims 5 to 7; the rest stay. 12: section 3 went with the imports; sections 1 and 5 stay.
- Took F-245 (above).
- Meaning: unchanged.
- Fix round: claim 9 had lost its condition. It now reads: "A program whose trait's `comprises` clause lists types at a `where`-clause variable compiles where a listed generic type gives a member's body (F-384)", from R-812's claim and F-384. The same text is in `splits/F-281/kept.md`.

## F-292, merged into F-296

- Claims 1 to 3 removed (history: one tree's `ant testQuick`, the ten tests, and the 23 `.test` files that import `CompilerSystem`, which is false today: no `.test` file names it, 27 `.fss` do). The decision looked for: a worker who changes the bound; the gate's tracks show the state today.
- Claims 4 to 7 to F-296: the respelled tests, and why two write `T extends Object`. "`XXXImplicitBoundAny` promoted" cut as history; F-296 names `ImplicitBoundAny`.
- Live citer: `key.md:172` → F-296 (`repoint.md`). F-291's pointer is cut in its new line.

## F-296

- Claims: 1 opening. 2 corrected: "the twelve commands of `Shell.java:411-469`" was wrong (their calls run to line 471, and `help` and `expand` call it too); the twelve are now "among them". `Shell.java:378` cut. 3 now points to F-291. 4 stays. 5: "now" and R-759's number cut; the checker's refusal of `g`'s pair, its message and its test are stated here, the one home (F-274 points here). 6 stays, the prelude's lines cut to the file. 7 removed: "R-339 is reached and stays open" is F-291's (its one home), and "R-832 is fixed since" a closed row. 8, 9 stay; the report sections 2 and 9 came with F-292.
- Meaning: unchanged.

## F-142

- Claims: 1 to 4 stay; claim 4 now cites R-611 first. 5: the measurement at `d212b2c1f` is this entry's own, with its source (`perf-probes/symbolic-operators/REPORT.md` section 1.5); "which one declaration clears" became "the library now declares that meet, `EmptyString`'s `opr ||(self, _: EmptyString)`" (R-611's notes). The pointer to F-245 is cut. 6, 7, 8 stay.
- Meaning: unchanged.
- Fix round: the widening was a probe's shadow patch (`perf-probes/symbolic-operators/REPORT.md` section 1.5), not a change to walk; it now reads "A probe that widened the check to them, on the tree of `d212b2c1f`, refused only ...", and "now" is cut. The bare pointer "(F-145)" for the stand-in type became its source, `BuildEnvironments`: F-145 holds no stand-in.

## F-145

- Claims: 1 to 6 stay. 7 cut to a bare verdict with R-725. 8 removed (back-pointers to F-147 and F-142). The decision looked for: none; a reader of walk's coverage check does not need the other checks' owners to act. 9, 10 stay.
- Meaning: unchanged.

## F-147

- Claims: 1 stays. 2: `traits.tex:585-589` became the section "Method Declarations" (the lines now hold the inheritance sentence). 3, 4 stay. 5: R-614 and R-649 cut (FIXED), the test kept. 6 cut to a bare verdict with R-693 and R-1214. 7, 8, 9 stay.
- Meaning: unchanged.

## F-252

- Claims: 1 to 4 stay. 5 worded as the first step of walk's reading, not a defect: the next sentences withdraw the exclusion, and `GenericOverloadInstancesApartWalk` pins the refusal at load. 6 to 11 stay. 12: settled, "observed once" with its one support (`coordinator-work-2026-11-05.md`, item 260, a walk run at `6f93de5d4`); no test writes the `h` pair, and the cited section 5 shows it refused from before the whole-type reading. The mutual pointer with F-155 is cut; F-258 stays. 13 stays. 14 split: the self-naming bound stays with the Meet Rule's search; the size unification is re-attached to walk's inference, `SymbolicNat.unifyStaticArg` finding the instance of one declaration that holds the other's domain, with its source, `rung-walk-overload-if/SKEPTIC.md` section 2. 15, 16 stay. 17 removed: F-26 states it. 18, 19 stay.
- The map's "split" moves only claim 17 within the chunk; no new entry.
- Meaning: claims 5, 12 and 14 corrected to their support.
- Fix round, four sentences reworded for the cold reader, meaning unchanged:
  - "one list of static parameters" became "whose static parameters agree in name, kind and bounds".
  - The three cases in which walk keeps an exclusion are now one sentence with a list.
  - The self-naming bound: "walk makes each position's type parameter afresh under its bounds, evaluated from the declarations, so a bound that names its own parameter, as `T extends Ord[\T\]`, is read, and two such bounds can meet (`GenericFBoundsMeetWalk`)", from `rung-walk-overload-if/REPORT.md`, decision 4.
  - The size unification now says what it is for: two declarations over sizes, one inside the other, load.
- Fix round, repoint: `sources.md:711` and `:721` cite F-252 for claim 17's case, which is now F-26's; `repoint.md` cuts F-252 from both.

## F-253

- Claims: 1 stays. 2, 3: the choice among a receiver's overloads is a pointer to F-26, its home now; R-1134 is F-405's. 4 to 7 stay. 8: the trait's form, walk's type error, is the team's; the object's form is an `InterpreterBug` (the skeptic's capture: `** bug! Meet(Int, Shape) not a singleton: []`), which no row held: new row R-?1. 9 stays, F-248 as at the base. 10, 11 stay.
- Meaning: the object's stop is named for what it is, from the skeptic's capture.
- Fix round: the object's message is quoted as the skeptic captured it, '** bug! Meet(Int, Shape) not a singleton: []' (`SKEPTIC.md:59`), as R-?1 quotes it. The base's `ZZ32` came from a later pass that named no new run.

## F-257

- Claims: 1 stays. 2 cut to pointers to F-252, F-27, F-318 and F-375; `methodPairValid` stays, with F-405. 3 to 9 stay.
- Meaning: unchanged.
- Fix round: the four pointers were a bare list; each now names its case.

## F-258

- Claims: 1, 2 stay. 3, 4: the line citations at commits cut to the methods (`domainsExcludeTogether`, `excludesAtMeet`, `OverloadingOracle.excludes`, `TypeSchemaAnalyzer.emptyED`, `subtypeED`, `meetEmptyWithBounds`, all present). 5 scoped to the rung's measure. 6: R-786 marked as contested. 7 stays. 8 cut to a bare verdict; R-788 holds its example. 9, 10 stay.
- Meaning: unchanged.
- Fix round: the reading at the forced instance reworded from `excludesAtMeet`'s comment and code: "where one is an object type and the other a type that neither the object type nor any type it extends may be, or where two trait types are separated by an `excludes` clause; no `comprises` clause is read". The check's proposed text left out the `excludes` case, which the code holds.

## F-274

- Claims: 1, 2, 3, 4 stay (2 is a condition, not a defect: the ordering is why walk must compare the declared domains). 5: the checker's refusal is now a pointer to F-296. 6, 7 stay; "(R-759 on both paths)" cut from the detail.
- Meaning: unchanged.

## F-275

- The opening's second claim, "and refuses the pair unless that instance stands for every instance that applies", is the body's first sentence. Nothing else changes.

## F-318

- Claims: 1 opening, without the `self` reading, which is in the body. 2, 3, 4 stay. 5 removed as the map says (history: the scratch copy with `Number`'s `comprises` clause removed). The decision looked for: a worker who changes the self reading; the gate runs those four programs on today's library. 6 stays. 7: "now" cut. 8: R-894 marked as contested. 9, 10 stay.
- Meaning: unchanged.

## F-375

- Claims: 1, 2, 3 stay, the fixed rows' numbers cut (R-998, R-1058). 4 stays. 5: "a `comprises` clause is not read", a limit and the coordinator's choice; R-550's fixed number cut, and its pair at `ZZ64` stated with claim 9. 6 stays, with F-379's example. 7 stays, R-997 cut. 8: each choice marked by its actor and the report's "Decisions"; "the curator has decided none of them" cut. 9 stays. 10 removed as the map says (history: walk's suite loads every pair that it loaded before). 11, 12, 13 stay; F-379's report sections added.
- Came in: F-379's claims 7 and 8 (above).
- Meaning: unchanged.
- Fix round: the opening keeps one claim, "Walk's load check reads a generic declaration beside a plain one over an object type by the Return Type Rule"; the check of value types (`FTraitOrObject.enforceValueness`) stays in the body. "The repair of both directions in one step" now names them: "one step that both refuses the invalid pair that loaded and loads the valid pair that was refused" (`CLIMB-BATCH-31.md`, fork V2: R-998 and R-550).

## F-419

- Unchanged; no line in `proposals.apply`. Fix round: F-416's claim 7 went to the new entry F-?1 (above), not here.

## F-155 (investigate)

- Claims: 1 stays (R-416); the opening now states the one claim the entry's sentences share. 2: the `h` pair is F-252's, observed once; F-155 points to it. 3: the `k` pair's support stated (the rung's old-against-new table, no test). 4: kept, put in the past, with R-341's status said and the question of F-269. 5: to the new imports entry; "So two such vocabularies cannot stand in one component" removed. The decision looked for: a worker who imports two vocabularies of one name. It was observed with walk's old parameter-check message, before walk read generic pairs on their declared domains (F-252), and no gated program imports two such vocabularies. 6: item 6 of `NOTES-swap.md` went with claim 5; item 5 and section 5 stay.
- Meaning: claim 4's status corrected; otherwise unchanged.
- Fix round: the opening covered neither R-416's pair nor the `k` pair. It now reads: "Under walk, two declarations of one name over instances of one generic type that differ only in a static argument, such as an array's element type, load only where the declarations are generic." Claim 3 keeps its general words before the `k` pair: "A rank-specialised declaration beside an index-generic one loads where it lies inside it".

## F-174

- Claims: 1 to 4 stay. 5: R-398 cut (FIXED), its property kept. 6 stays. 7: "walk since R-534's fix" became "walk too". 8 stays. 9 to 12: one sentence of bare verdicts, each case's detail being its row's (R-1048, R-537, R-539, R-779 and R-780). 13: the line numbers became the sections "Principles of Overloading" and "Declarations with Static Parameters".
- Meaning: unchanged.

## F-223

- Claims: 1 opening without its detail; its scope (functional methods at any `self` position, abstract ones) is the body. The reason "(P-26)" and "as in the type group's papers" became the papers' rule itself, the ground of the case. 2, 3 stay. 4, 5: walk's refusals are F-274's, with the same tests; a pointer. 6: walk's three tests cut with them. 7 stays.
- Meaning: unchanged.
- Fix round: "(P-26)" returns as "It builds P-26, by which the papers' later rule governs (`rung-popl-examples/REPORT.md` section 4)": the rung restated the specification's rule under P-26, so the entry builds it, not takes it as a reason. "Non-strict" is set against the revival's earlier wording, "not each more specific than the other" over a strict relation, which held for every pair (the report, "Original").

## Rows

- R-416: "Generic pairs load (F-155)." became, in the fix round, "Generic pairs so typed can load, where walk's whole-type reading finds the instances apart", as F-252 and F-155 limit it; "; F-91" cut. To stay within 700 characters of notes: the report path's section title cut to "item 5"; "The refusal is raised in" became "Raised in"; "makes the pair valid" became "makes it valid"; "the compiled checker accepts" became "the compiled path accepts". The notes are now 700 characters.
- R-539: "(F-252)" cut; a source path shortened.
- R-936: "(F-27)" cut.
- R-499: "F-75's positional rule" became "The checker's positional rule".
- R-572: "(F-142)" became "by its Meet Rule check for functional methods".
- R-?1 (new, section 4): under walk, a generic method that an object declares, called outside its written bound, stops with an `InterpreterBug`; sibling R-471. From F-253's claim 8 and the skeptic's capture. The probes are gone, so the reproducer is `none`. The route is inferred from the message's form, not traced. The alternative is to widen R-471, which is over 1,200 characters already. Fix round: its found-by cell names the stream, "climb batch 18 rung W's skeptic".
- R-?2 (new, section 4, fix round): under walk, two generic overloads whose static parameters agree in name, kind and bounds share one symbolic instantiation, though their `where` clauses differ. By reading, with the team's TODO in `FGenericFunction.getSymbolic` and `GenericConstructor.java`; reproducer `none`; sibling R-478, whose notes held it. From F-26's claim 9.

## Questions for the coordinator

1. F-269 and F-155: does `elemwise_nat_probe.fss` load under walk on an empty cache today?
2. F-50: does the checker accept the `DifferMIE` shape at the base?
3. F-269, claim 1: is the unchecked single declaration of a library operator name a defect under P-181? `key.md:339` records a program with one declaration of `+` that is refused, which goes against claim 1's "only when the program declares two or more".
4. Settled in the fix round: R-478's `where`-clause case is the new row R-?2, by `resort.md`'s rule on a case that no open row holds.
5. R-?1 and R-?2 are NEGATIVE-VERIFIED with reproducer `none`: R-?1's probes were not kept, and R-?2 is read in the code only. If a row known only by reading takes another status, the coordinator should change it.
