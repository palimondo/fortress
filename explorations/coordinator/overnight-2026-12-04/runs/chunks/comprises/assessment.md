<!-- The assessment of the re-sort's chunk "comprises" (29 entries of FACTS) on the night of 2026-12-04: for each entry, the settlement of each point that plan.md, remains.md, the map's section 8 and the checks of 2026-11-24 raise, made by a bounded read, each check that fails with its quoted passage, each claim where the map and resort.md differ, and the disposition. Written by the chunk's assessor at main as of 2026-12-04; nothing run, no transcript searched. -->

# The chunk "comprises": assessment

Rules: `tools/record-clarity/resort.md`, "The assessor's part", over the six checks of `revival-record-synthesis.md`, "Per-entry assessment rubric". A check that passes has no line. "Settled" names the source read. "Map vs rule" is a place where the map's fate or move goes against `resort.md`.

## Summary

| Entry | Disposition | Checks that fail | Map vs rule |
|---|---|---|---|
| F-21 | reword | scope (opening), present meaning | incoming F-421 claim 4 against the rule |
| F-29 | reorganize | ownership, comprehension | incoming F-62 claim 4 (R-407) against the rule |
| F-44 | reword | evidence, present meaning | none |
| F-45 | reword | scope (opening) | none |
| F-46 | reword | scope (opening), present meaning | claim 5: a row, not "no row" |
| F-47 | reword | scope (opening), evidence, ownership | claim 7: a defect, not a property |
| F-48 | reword | present meaning, ownership | none |
| F-52 | keep | none | none |
| F-62 | reorganize | consistency, ownership | claim 4's move to F-29 |
| F-64 | reword | scope (opening), ownership | none |
| F-70 | reword | scope (opening), ownership | none |
| F-72 | reword | scope (opening), present meaning | none (incoming claim adds nothing) |
| F-94 | reorganize | scope, present meaning (claim 1 false today) | claim 1 should not land in F-227 as a library fact |
| F-225 | reorganize | scope (opening), ownership, present meaning | claim 12's move to F-377 (F-385 holds it); incoming F-406 claim 7's test |
| F-227 | reorganize | scope (opening), ownership | claim 5's cut leaves claim 6 without referent |
| F-244 | reorganize | ownership | claim 1's move to F-250; R-751 has no other home |
| F-250 | reorganize | scope (opening), consistency | claim 5's cut (cited by F-85, F-242); incoming F-281 claim 8 against the rule |
| F-251 | reword | scope (opening), consistency (claim 2 false today) | claim 7's cut must keep two present facts |
| F-255 | reword | present meaning, evidence (claim 7 no row) | claim 7: a new row |
| F-256 | reword | ownership, present meaning | claim 3: a new row; claim 8: walk's subject |
| F-121 | reorganize | present meaning, ownership | claims 4 and 5: no row, not defects |
| F-148 | keep | none | none |
| F-270 | reorganize | comprehension, ownership | none |
| F-377 | reorganize | present meaning, scope (claim 9), ownership | incoming F-76 claim 6 and F-225 claim 12 against the rule |
| F-386 | reword | consistency | may take F-76 claim 6 (R-559) instead of F-377 |
| F-167 | reword | scope (opening), present meaning | none |
| F-171 | reorganize | present meaning (line number), consistency | none |
| F-175 | reorganize | present meaning, consistency | claim 7: a new row of the specification, not a cut alone |
| F-184 | reword | scope (opening), evidence of rows | claims 1 and 3: limits; claim 2: a new row |

Counts: keep 2, reword 15, reorganize 12, investigate 0. Rewrite: every entry but F-52 and F-148 (27).

## Rows that this chunk must rewrite or add

- Rewrite, since each names an entry of the chunk (`resort.md`, "Defects and ledger rows"): R-406 ("(F-48)"), R-407 ("unsaid (F-171)"), R-470 ("F-70", "(F-250)", "No gated test can hold it (F-70)"), R-682 ("(F-270)"), R-1173 ("`Formula.openedSizeName`, F-270").
- New rows, one each, found below: the checker's acyclicity check reads a coercion between two instantiations as a cycle (F-47, claim 7); the checker's other readers of `extends` ignore a conditional parent (F-255, claim 7); a function's or method's type `where`-clause variable refused at name binding on both paths (F-256, claim 3); Appendix I still states R-547's departure (F-175's corrected sentence); a bare generic singleton as an argument or a field's default stops the checker with an internal error, 'T is not in the kind env' (F-184, claim 2). F-46's claim 5 may take R-803 instead of a new row (its question below).

## Outside the chunk, for the coordinator

- P-44 says walk refuses the library at load with the team's clause (R-804); R-804 is FIXED (`c41c3d2b0`), as review-queue item 284 itself says. P-44 is not this chunk's; the sentence looks false today.
- F-85 ("F-250 holds the identity functions' `cast` and the typed `embiggen`") and F-242 ("F-250 gives the landing and its test") cite F-250's claim 5, which the map cuts; F-250 in turn says these are F-85's. No entry holds the typed `embiggen`. Their repoint is for the applier (see F-250).
- Live files that cite a merged entry: `explorations/coordinator/PLAN.md:510` and `review-queue.md:318`, `:321` (item 284) cite F-121; `.claude/skills/fortress-repo/references/sources.md:793` cites F-175. No live file cites F-94 or F-244.

## The entries

### F-21: reword

- Settled: the cited `Specification-1.0-frozen/basic-lib/convenience.tex:40` is a TeX comment, `%object Nothing extends Maybe[\T\] excludes Just[\T\] where {T extends Object}`, the source text of the typeset example a few lines below it; the citation holds the declaration. The line number goes; the file and its "Optional Values" listing stay.
- Settled: R-17 is FIXED; its notes say "the revised specification forbids a where-clause variable as a static argument in an extends clause ... both paths refuse it, T is undefined, as the text now requires". So "as R-17 holds for a trait" points to a closed row for what F-167's claim 4 now states as the specification's rule; the pointer goes to F-167.
- Scope (opening) fails: three claims in one opening, "is accepted on neither path: the grammar refuses its `excludes` clause, and without that clause `T` is undefined."
- Present meaning fails: "P-90 still calls the bare `Nothing` future work ..., not tried before then" restates P-90 with a state word ("still").
- Map vs rule, incoming claim: F-421's claim 4, "`Maybe` has the getter `isNothing`" (the one library's `isNothing` follows the specification). F-21's opening, about the Working Draft's bare `Nothing`, would not lead a reader who looks for `isNothing` there, and could cover it only by holding a second claim. By `resort.md`, "Where a claim goes", the claim needs a new entry, or is removed by the test of "What stays, and what is removed" (the getter is `Library/FortressLibrary.fss`'s `getter isNothing(): Boolean = NOT self.holds`, declared by the specification at `Specification/basic-lib/convenience.tex`, "Convenience Types", gated by `tests/MaybeIsNothingWalk.fss`). Its home lies outside this chunk's entries: F-421 keeps it as a giver, and `proposals.md` names it for the chunk natives. F-21 then takes no claim.

### F-29: reorganize

- Takes F-270's claim 4 (walk's `comprises` check reads an opened size as any size; at a call walk binds the argument's own size) with F-270's claim 9's walk tests, `tests/NatOpenWalk` and `NatOpenUnlistedExtender` (both found). F-29's opening, walk's load check of closed traits, leads a reader to the first half; the second half (the call) is the same claim's condition.
- Map vs rule, incoming F-62 claim 4: "The compiler library's `comprises I` idiom passes the checker and overflows walk's exclusion test (R-407)". R-407's notes put the overflow in walk's exclusion test (`FType.excludesOther`, `SymbolicType.excludesOtherInner`), not in the load check that F-29's opening names; F-171 already holds the walk half ("walk overflows its stack on one (R-407)"). Its checker half ("passes the checker") is F-62's or F-225's subject (F-225's claim 14 names the same `comprises T` of `Library/CompilerAlgebra.fsi`). The writer either rewords F-29's opening to name walk's reading of `comprises` clauses in general, or leaves the walk half to F-171's existing sentence and says so in `proposals.md`.
- Settled, claim 7 ("Their repairs come before that check and are the curator's"): R-595's notes hold "Its repair, before the check reads the library, is the curator's" and R-596's "The repair, a team-test edit, is the curator's". The map's cut costs nothing.
- Ownership fails: the rows' descriptions are restated: "every program that imports the library's `Reflect` (R-595), and three team tests and two demos whose objects extend `Exception` directly (R-596)" and "R-487 (a type of another component below a generic subtrait of a closed trait)". Each goes to a bare verdict with a few words.
- Comprehension: "551, 597 and 598" written without `R-`. The three allowed cases restate F-171's claims 2 to 4; they may be a pointer to F-171.
- Evidence passes: the two tests and the four `XXX` tests exist; `tests-writing.md` line 45 agrees that a walk `XXX` refusal test is green while walk loads the program.

### F-44: reword

- Settled, "cites a thing that is gone": the probe `ProbeMIEPick` is not in the tree (removed by a cleaning commit; `git log --all -- '*ProbeMIEPick*'` lists `9269f7bd2`, `ab067d9b6`, `84aef6a4f`). Its measurement stands in `reviews/multiple-instantiation-exclusion.md`, section 2: "Relaxing `checkP` alone lets `ProbeMIEPick` link, and it then dies with `IncompatibleClassChangeError`". The entry cites that section, says the probe is gone, and names the kind: measured.
- Settled: `OverloadingOracle.scala:81-105` is `satisfiesReturnTypeRule`; `Papers/Implementation/TypeMapping.tex:125` holds "cannot mention the same generic stem with different parameters more than once ... the type relationships carry over". The library's three changes hold today (`FortressLibrary.fsi`'s `TotalComparison extends { Comparison, StandardMinMax[\TotalComparison\] }`, `AnyMaybe extends { AnyUniqueItem } excludes Number`; `andCondCombine`'s `typecase`).
- Present meaning fails: line numbers, "`OverloadingOracle.scala:81-105`", "`TypeMapping.tex:125`"; the method name and the section name take their places.
- Evidence fails as written: "(`OverloadingOracle.scala:81-105`; the probe `ProbeMIEPick`)" cites a probe that is gone.
- Comprehension: "the review's section 3" has no referent until the last sentence names the review.
- R-416 and R-458 are bare enough; "conditions built from a relation over a generator, which `filter` fuses" glosses a term (a `concepts.md` item, not the entry's).

### F-45: reword

- Settled: every cited source exists: `reviews/mie-probes/scope-call-site-dispatch.md` section 3, `patents-forest-rule.md` sections 1 and 3, `literature.md`, "What the field settled and what it did not", `compile-ladder/rung-generic-runtime/REPORT.md` section 9.
- Scope (opening) fails: two claims, "every dispatcher would have to call its generic arms at the call site's static arguments, and no published work resolves a value ...".
- Comprehension: "Detail: `scope-call-site-dispatch.md` section 3" lacks its folder.
- The map keeps it as it stands; only the opening and that path change. Review-queue item 219 cites F-45 and F-46 as "the price" of route A; the claims stay.

### F-46: reword

- Settled, claim 5 ("overflows the checker's stack in `Formula.scala`", no row): `route-c-experiment.md` section 2b gives the recursion as "`Formula.tImplies` and `primImp` calling each other ... under an exclusion question (`TypeAnalyzer.excludes`)", measured on the zero probe's copy over a library copy, and says "Whether the tracked checker overflows too cannot be measured on the library without that stack". R-803 (NEGATIVE-BOUNDED) holds the same recursion in the tracked checker, "`Formula.tImplies` and `primImp` call each other through `TypeAnalyzer.excludes`", reached on an intersection that holds an inference variable beside its F-bound. Not a team choice: an overflow, whose symptom the team met too at its commented-out `comprises` rule in `TypeAnalyzer` ("Gets a stack overflow error"), a different place (the same section 2b). Question for the writer: cite R-803 as the row of that recursion, in words that keep F-46's case (the patents' `comprises T` on the nested tower, on a probe's copy), or write a new row if a read of R-803's notes shows another trigger only.
- Consistency passes, with scopes to keep: F-62 says "The compiler library's `comprises I` idiom passes the checker"; F-46's overflow is the nested tower's library copy with `comprises T` on seven traits and `comprises I` on `Integral`, on the zero probe's checker. The new text keeps "measured on the zero probe's copy" so the two do not read as a conflict.
- Scope (opening) fails: a number, "closes the specialisation hole (F-45)".
- Present meaning: "Built as a shadow checker on 2026-09-24" is a dated measurement; it may stay as the measurement's bound, the date to the history.

### F-47: reword

- Settled, claim 7 ("The compiled checker refuses a coercion with its own static parameter between two instantiations ... as a cyclic hierarchy"): it is a defect, not a property. `reviews/spec-refused-examples.md` (near its end, "Two further candidate ledger rows") says "the compiled checker's acyclicity check drops a coercion's static arguments, so a coercion between two instantiations of one generic reads as a cycle ... By that code it refuses the coercion chapter's own example." `TypeHierarchyChecker.checkAcyclicity` adds a coercion's parameter type by trait name only; no team comment states the rule (its one TODO is "Extend to handle non-empty where clauses"). No row holds it (searched "cyclic", "acyclic", "coerc ... cycl": only R-393, a cycle of two coercions accepted). A new row; the entry keeps the bare verdict.
- Evidence fails in part: "walk applies such a coercion (R-389)" rests on R-389's fix (FIXED, for a coercion whose static parameters are the trait's own), while the note measured walk refusing `AltEmptyCoerce` before the fix ("Walk: refused, even with rung C [measured, `AltEmptyCoerce`]"). The entry says which: by R-389's fix and its test, not measured on the probe. R-389 is closed: its number stays only as that evidence.
- Scope (opening) fails: two claims joined by ";".
- Ownership: claims 4 to 7 are side facts (prelude, walk, `covariant`, coercions); the map keeps them as alternatives' outcomes, and each is a bare verdict with its row after the rewrite.
- "does not yet run" carries a state word.

### F-48: reword

- Settled: the code is `TypeAnalyzer.checkP`, its local `cP`, with "//Todo: Handle bool args"; it compares `STypeArg`s and two `IntBase` sizes and answers `pFalse()` otherwise, so the opening holds.
- Present meaning fails: "The code is `TypeAnalyzer.scala:548-555`" (a line number; the method names replace it).
- Ownership fails: restated rows: "`object F extends { Flag[\true\], Flag[\false\] }` passes the checker and dies in code generation" is R-406's claim and example; "the row also places its cause in `TypeHierarchyChecker`'s check of `extends` clauses" is R-414's notes. "(R-402, fixed)": a closed row; `XXXNatExcludeChecker` gates the property.
- R-406's notes name F-48: the row is rewritten without it.

### F-52: keep

- Settled, consistency with F-255 (conditional extension landed after F-52's probes): `ProjectFortress/tests/conditionalExtension.fss` declares `RationalQuantity`'s first `extends` entry under `where [\bool ninf', ...\] { ninf IMPLIES ninf', ... }`, a clause that binds variables and holds non-trait constraints. F-255 reads such a clause "as before: as a parent at every instance", so the cycle stands. Consistent.
- Settled: `reviews/flattening-questions-ways.md`, "Question 3. RationalQuantity and the sign-refined types", exists with its section 2; the probes are in the parent of `84aef6a4f`, as the entry says.
- Every check passes; the map keeps it as it is; its opening names the type and its chapter's path; no line number, no row, no claim in or out.

### F-62: reorganize

- Takes F-121 (merged; see F-121). Gives claim 4 (see F-29).
- Consistency fails: "Walk does not read the library's `comprises` clauses (R-595, R-596)." R-551 is the row of that verdict ("the load check does not check a `comprises` clause declared outside the main component"); R-595 and R-596 are the library's own breaches that such a check would refuse (F-29 cites them so). The verdict cites R-551; R-595 and R-596 stay F-29's.
- Settled: the live clause is `trait AnyIntegral extends { Number } comprises { ZZ, ZZ64, ZZ32, NN64, NN32 }` with its `coerce` and the comment "not yet: `comprises Integral[\I\] where [\I\]`" (`Library/FortressLibrary.fsi`); the report section exists ("4. What the specification settles").

### F-64: reword

- Settled: the specification allows `...` in an api ("In an API (but not a component), a comprises clause may include ..."), and the refusal of the api's own extender is a `\note` (`Specification/basic/traits.tex`, "Trait Declarations"); `compiler_tests/XXX3q.test` and `XXX10p.test` exist.
- Scope (opening) fails: a number and a state word, "(R-354, open)".
- Ownership fails: the opening and claim 2 are R-354's own claim ("refuses, in an api, every declared type that extends a trait whose `comprises` clause has `...`, listed or not, so the grammar's listed-plus-ellipsis form cannot be written in an api that declares the listed type"); claim 5 is in R-354's notes ("`compiler_tests/XXX3q.test` and `XXX10p.test` pin the refusal"). What the row does not hold stays: the refusal only in an api's check, and the specification's text against the draft note.

### F-70: reword

- Settled, claim 4 ("R-470 can have no gated test, since the harness has no form for a program that the specification refuses and the checker accepts"): consistent with `fortress-repo`'s `tests-writing.md` ("An `XXX` compile test with a `compile_err_contains` key, whose program compiles, reports 'Saw wrong failure', which is red") and R-751's notes ("a compiled refusal test is red while the program is accepted"); R-470's notes hold "No gated test can hold it". Its subject is the harness, which the skill owns: a pointer, or R-470's words once the row drops "(F-70)".
- Scope (opening) fails: the opening holds the defect, "but not one written at a top-level function call".
- Ownership: R-470's example `n[\String\]("d")` for `n[\T extends Number\](s: String): T` is the row's; "(R-651, fixed)" and "(R-470, open)" carry a closed row and a state word.
- R-470's notes name F-70 and F-250: the row is rewritten without them.

### F-72: reword

- Incoming F-76 claim 7 (R-487, "only at the closed trait's immediate subtypes, so a type in another component below a generic subtrait escapes it"): F-72 already holds "an extender in another compilation unit escapes the check ... (R-487)", which agrees with R-487's claim. The claim adds the mechanism "immediate subtypes", which is R-487's own text. Nothing new is written; `proposals.md` records the claim's place as that sentence.
- Scope (opening) fails: a number in the opening, "(Luchangco's Types chapter and Welterweight; P-44)".
- Present meaning: "Open:" and "(R-354, open)" are state words.
- Evidence passes: `compiler_tests/ComprisesGenericSubtrait` exists; the report's section 6, "The edit", exists.

### F-94: reorganize

- Settled, "false today": `Number` has no `comprises` clause (`Library/FortressLibrary.fsi`, `trait Number extends { AnyAdditiveGroup, AnyMultiplicativeRing } end`; R-596's notes, "`Number` has no `comprises` clause"; F-151). The array family's bound `T extends { Number, MultiplicativeRing[\T\] }` stands (`Vector`, `vector`, `pmul`, `DOT` and others in `FortressLibrary.fsi`), but it no longer meets the closed-trait case. A search of `Library/*.fsi` and `*.fss` for a static parameter's bound that pairs a closed trait (a trait with a `comprises` clause) with another conjunct finds none. So no library call meets the closed-trait case today; F-227's checker property stands on its tests alone.
- Scope and present meaning fail: claim 1, "checks the array family under the bound ... and calls through a parameter so bounded", read with claim 2, states the library's array family as a case of the closed-trait expansion. F-151 holds the bound and says `Number` has no `comprises` clause. Map vs rule: claim 1 does not move into F-227 as a library fact; it is removed (F-151 holds the bound, F-227 the property), with the decision named in `proposals.md`. Claims 4 (tests: `OverloadTwoBoundsClosedFamily`, `OverloadTwoBoundsClosedTrait`, `OverloadTwoBoundsClosedTraitExclusion`, all found) and 5 (the two reports) go to F-227. Claim 3 stays for the receiver (plan.md's head). Claim 2's cut is the map's.

### F-225: reorganize

- Settled, claim 14 (the map's section 8): `Library/CompilerAlgebra.fsi` declares `trait StandardTotalOrder[\T\] extends {Equality[\T\], AllStandardTotalOrders} comprises T` and `trait Equality[\T\] comprises T`; `Papers/Types/journal/justificationOfRTR.tex` (Karl Naden), section "Covariant multiple instantiation exclusion", says the self-type idiom "should be ... a separate construct which cannot be used as a first class type, but instead only in bounds"; Steele's message on `655e65d53`, item (3): "Using just the self type does not do the job, because it may be an intersection of the declaring trait and the comprises clause." The claim holds. The line number (`:626-630`) goes; the section name replaces it. "puts ... in bounds only" should keep the text's own hedge ("suggests").
- Map vs rule, claim 12 ("A default body that calls a method on a value of the self-type parameter runs, also where the object lists the trait first; F-385 gives how"): F-385 holds this ("So an object that lists a self-typed trait first ... runs a default body that calls a method on a value of the self-type parameter"), and F-377's opening, casts of `self`, would not lead a reader to it. It does not move to F-377: it is F-385's (chunk sizes), so F-225 keeps the pointer only where its claim needs it, or it is cut as F-385's restatement.
- Claim 11 ("A compiled default body that returns `self` at the self-type parameter runs, also at an object type") fits F-377's opening, and F-377 already holds most of it (`twin(self): S = self`, `SelfTypeReturnSelfRun`, `SelfTypeReturnSelfAtTraitRun`).
- Incoming F-406 claim 7 ("A comprised object's functional method at a narrower return type than its trait's type checks, since the signatures read `self` at the trait"): it fits F-225's subject (signatures keep `self` at the plain type), beside R-1094's dotted case. Settled, its test: `compiler_tests/FunctionalMethodComprisedObject` does not check it (both `num` declarations return `ZZ32`); `ComprisesSelfListedTypeCompiled`'s header names "the object's declaration ... with its narrower return type"; the writer cites it only after reading that its program checks the claim.
- Incoming F-281 claim 8 (see F-250): F-225 is one fitting home.
- Scope (opening) fails: two numbers and three claims, "save in the overloading check's exclusion test (F-277) and in the Return Type check of a dotted method redeclared below the trait (R-1094), and the checker refuses an extender at another type".
- Present meaning fails: "a default of a batch's plan, which the curator has not decided" (a word on the curator's review); the choice is marked by a few words and its report section.
- Ownership: claim 13 (R-355) is gone at the base.

### F-227: reorganize

- Settled, "false today": F-227's text at the base makes no claim on the library; the finding came from F-94's sentence. Its claim 1 is the checker's, gated by tests. See F-94 for the library.
- Map vs rule, claim 5 (history, cut): it holds a present fact, that the checker accepts the pair on a question Appendix I leaves open since its exclusion test reads the static parameters' bounds (`compiler_tests/OverloadTwoBoundsClosedTraitExclusion`), and claim 6 (walk refuses it at load, R-713, contested) refers to "that overloading". F-277 holds both ("R-713's pair is accepted and runs, and walk refuses it at load"). Cut claim 5's history and turn claims 5 and 6 into one pointer to F-277 with R-713 as a contested limit; do not keep claim 6 alone.
- Scope (opening) fails: two claims and an example, "so `K ∩ R[\T\]` stays as written; below a union, ...".
- Takes F-94's claims 4 and 5.

### F-244: reorganize

- Merged into F-250 by the map. Each of its claims is held where its form is owned: claim 2 (R-773) by F-255; claim 3 by F-251; claim 4 (R-748, fixed) by F-256's claim 1; claim 6's R-752 by F-251; claim 7 is a pointer.
- Map vs rule, claim 1 ("The three `where` forms ... hold where the where-clauses probe tested them"): F-250's opening, a `where` constraint read as a bound, would not lead a reader to it. It is a summary of four entries; the writer either rewrites F-250's opening to cover the checker's `where` forms in general or removes the summary by the test, keeping the probe's sections (`perf-probes/where-clauses/REPORT.md` B.1 to B.3 and B.6, found) as evidence where each form's entry needs it.
- Settled: R-751 (NEGATIVE-VERIFIED, the checker opens such a trait also as a function type's result) is named by no other entry (F-244 writes it "751"). Its verdict needs a home on the merge: F-251 (a type variable) or F-270 (a size; R-751's example is `NatParamT`).
- Claim 5 (plan, cut): P-151 itself names the gap ("R-773: the members scoped to the condition, since a member checked under it stays callable where the condition fails"), and F-255 holds R-773; the peers' practice is the probe's (B.3). The cut costs nothing; "still to build" is a state word.

### F-250: reorganize

- Takes F-244's claims per the map (see F-244).
- Map vs rule, claim 5 (history, cut): F-85 cites F-250 for "the identity functions' `cast` and the typed `embiggen`", and F-242 cites it for "the landing and its test". F-250 says they are F-85's and F-242's: the pointers are circular, and no entry holds `embiggen` typed `BigReduction[\T,T\]` (F-243 holds the fallbacks' `cast`, R-436). A cut that F-85 and F-242 cite is not a removal: the writer keeps the part they rely on (or moves it to F-243 and F-242) and lists F-85's and F-242's pointers under "FACTS and POSITIONS, for the applier" in `repoint.md`. plan.md's point on F-85 (keep the pointer) applies if the sentence stays.
- Map vs rule, incoming F-281 claim 8 ("Outside its trait, a self type whose `comprises` clause lists types at a `where`-clause variable is read as the trait type (`TypeAnalyzer.selfComprised`), so `AnyList`'s `||` is checked"): F-250's opening would not lead a reader to it. Its subject is the reading of a `comprises` trait's self type, F-225's (whose claim 8 reads `self` in such a trait), or of a `comprises` clause's `where`-clause variable, F-251's (whose opening names it and `AnyList`). Settled, its test: `compiler_tests/ComprisesWhereFunctionalMethodChecker` checks "A functional method of a trait whose comprises clause lists a type at a type where-clause variable is read outside the trait ... as a method of the trait itself": it serves the claim.
- Scope (opening) fails: two claims and a gloss, "and it adds a constraint on the declaration's own static parameter to that parameter's bound in the declaration's arrow (its function type), so a call is checked against it".
- R-470's notes name F-250: rewritten (see F-70).

### F-251: reword

- Settled, claim 2 "false today": R-799 (CONTESTED) holds that `addLeft` and `addRight` stay declared and defined in `AnyList`, respelled under the live clause, where P-151 moves them into `List`; P-151's text: "its other operations, `addLeft` and `addRight`, move into `List` (R-799)". The entry adds the bare verdict, contested, with R-799 (the pilot's first run wrote the same).
- Map vs rule, claim 7 (history, cut): two present facts in it stay: `AnyList`'s `||` is accepted through the opened type, and walk's element types did not change (gated by `tests/AnyListElementTypeWalk`). The distance values and R-636 go.
- Scope (opening) fails: two claims, a checker rule and a library line.
- Evidence passes: the six tests exist.

### F-255: reword

- Settled, claim 7 (the readers of `extends` that ignore the condition; no row): no team choice, since conditional extension is the revival's (`Specification/basic/trait-parameters.tex`, "Where Clauses", `\revision{revival-conditional}`). That paragraph says the type "extends the entry's type exactly where the constraints hold: an instance whose static arguments satisfy them is of that type, and an instance whose static arguments do not satisfy them is not". So the ancestors that see the parent at no instance and the inherited `excludes` read at every instance depart from the text. The report's section 10 lists them "not changed, as the brief asks". No row holds them (searched "conditional parent", "TypeAnalyzer.ancestors", "excludesClause": only R-752's notes, on opening through such a parent, and R-370, a fixed memo row). A new row; the entry keeps the bare verdict.
- Present meaning fails: line numbers, "`Library/List.fss:106-107`, `:124-128`"; history, "against climb batch 17's gate, this cleared the distance's site" (the map's cut; F-243 holds the site cleared).
- Claim 3 (R-781) is a condition of claim 2 (the specification's paragraph names `throws` and the contract among the parts checked without the constraints); it stays as a bare verdict.

### F-256: reword

- Settled, claim 3 ("Walk and the compiled path both refuse a function's or method's type `where`-clause variable at name binding"; no row): `rung-checker-where-checks/SKEPTIC.md` (the paragraph on `SkTypeVar749`, `SkTypeVarMethod`) found it on the base and added no row, since "P-151 builds only the forms the team wrote". The specification's "Where Clauses" asks for the case: "All static variables in a trait, object, or functional declaration must occur either as a static parameter or as a where-clause variable." No row holds it (searched "is undefined"). By `resort.md` it is a defect for a new row, whose notes say in words that the curator's decision builds only the team's written forms; the entry keeps the bare verdict.
- Map vs rule, claim 8 (R-778, under walk a `comprises` clause's `where`-clause variable captures a same-named static parameter): it is a claim on walk's own subject, not a condition of the checker's checks (unlike claim 7, R-777, which limits claim 1 to the compiled path). By "Where a claim goes" it leaves F-256: to the row alone (R-778 holds it), or to F-148, walk's `where` entry, if F-148's opening would lead there.
- Present meaning: claim 9 (history) is the map's cut.
- Ownership: the "Not read" list restates F-250's and F-70's R-470.

### F-121: reorganize

- Merged into F-62 by the map; all its claims go there.
- Settled, claim 4 (no row): not a defect of the tree. `perf-probes/anyintegral-comprises-where/REPORT.md` section 5 lists it as a finding, not a defect: "the team's literal spelling is ill-formed". `where [\I\]` binds `I` with no bound, and `Integral[\I\]` asks `I extends Integral[\I\]`; the specification's "Where Clauses" gives a `where`-clause variable no bound beyond its constraints. So the checker's report is right and the clause is a comment; R-831 is another refusal, of the front end. The claim stays as a property of the team's spelling.
- Settled, claim 5 (memory; no row): the probe's D2 says "It cannot be reached on `main`, since the clause is not live. I suggest a note on F-121 rather than a row." A limit of the variant, measured once by a probe. It goes to F-62 as the map gives; plan.md names that its subject is F-65's.
- Present meaning fails: claim 7, "Whether it becomes live now that the checker opens such variables is an open question, whose default leaves it": that is review-queue item 284 ("Shall the team's `AnyIntegral comprises Integral[\I\] where [\I\]` be made live?"). It leaves the entry; P-44 holds that the comment stays.
- Present meaning: a line number, "`TypeAnalyzer.scala:1032`".
- Live files cite F-121 (PLAN.md:510; review-queue item 284): `repoint.md` gives them F-62.

### F-148: keep

- Settled, the point "whether the checker reads an `extends` list as walk does": F-148 is scoped to walk ("Under walk") and claims nothing on the checker; the checker's reading of a `where` bound is F-250's. No check of F-148 turns on it.
- Settled: `tests/WhereBoundOverloadWalk.fss` and `OverrideAfterWhereBoundWalk.fss` (with its `.test`) exist; `rung-walk-override/SKEPTIC.md` section 3, "My fixes", gives the fix (`SymbolicType.addExtend` and `addExtends` copy the shared list) and both tests.
- Every check passes; the map keeps it as it is; no line number, no row, no claim in or out (unless the writer sends F-256's claim 8 here).

### F-270: reorganize

- Settled, "cites a thing that is gone or moved": "Fork 3, way 4a, under Q13.3" is a bold lead inside section 1 of `rung-size-expressions/REPORT.md`, not a heading; the citation is section 1.
- Comprehension fails: "This is way 4a of fork 3 of the array design" and "Q13.3" are handles of a design document. The meaning stays ("a size known only at run time: the checker reads such a size as fixed for that call"); PLAN.md:216 and review-queue items 415 and 455 use "4a" and cite F-270, so the writer keeps the term only beside its meaning.
- Ownership: R-682's program and R-1173's mechanism and reproducers are their rows' (R-1173's notes give `Formula.openedSizeName`, the written size name and the three messages).
- Gives claim 4 to F-29, copying claim 9's walk tests.
- R-682's and R-1173's notes name F-270: both rows are rewritten without it.

### F-377: reorganize

- Settled, claim 9 ("a trait that lists a type at a `where`-clause variable gets none (R-1173)"): the code's condition is `TypeAnalyzer.opensSizes` (`rung-comprises-cast/REPORT.md`, condition 3), whose `whereSizes` keeps `nat`, `int` and type bindings. So the cast is skipped at both kinds of variable, as the entry says. R-1173 covers only the size case ("the missing cast at an opened where-clause size is row 1173", F-377's history, 2026-11-30). Scope: the row's number serves the size case alone; the writer says so in a few words.
- Map vs rule, incoming F-76 claim 6 ("a generic declaration instantiated at an intersection type dies as it loads (R-559)"): F-377's opening, casts of `self`, would not lead a reader to it. Its subject is the compiled path's intersection types; F-386, whose opening names a value of an intersection type on the compiled path, is the home in this chunk, or F-76 keeps it as a condition of its own intersection typing (R-559's route 1 is a call typed by that intersection).
- Map vs rule, incoming F-225 claim 12: F-385's (see F-225).
- Present meaning fails: claim 3's "(R-991, R-695, R-1050 and R-1051, fixed)" (closed rows; their tests are among the ten); claim 12's "The curator has decided neither" (a word on the curator's review; the choice is marked by a few words and its report).
- Evidence passes: the ten tests exist; the reports' sections exist.

### F-386: reword

- Consistency fails: "Such a type comes from a call typed by the intersection of its candidates' return types (P-60)". F-408 and F-76 give the rule as the intersection of the return types of the tied, most specific declarations, where they and every more specific declaration that the call may run have no static parameters; "candidates'" reads wider. A pointer to F-408 replaces the restatement.
- Settled (the map's "sound as checked" only): `compiler_tests/CoverageReturnMethodCall.test` and `TypecaseBinderMethodCall.test` exist; the code is `CodeGen.intersectionMethodOwner`; the report's sections 1 and 5 exist.
- May take F-76's claim 6 (R-559) as a condition (see F-377).

### F-167: reword

- Settled (the map's "never read against the tree"): "Not allowed" marks stand in `basic/trait-parameters.tex`, `basic/traits.tex`, `basic-lib/convenience.tex`, `basic-lib/objects.tex`, `appendices/internal-document.tex` and others; Appendix I says "The calculi of \appref{calculi} predate the rule and are not yet revised". The decision record's sections 2, 3 and 4.2 exist.
- Scope (opening) fails: two claims joined by ";".
- Present meaning: "The checker does not yet refuse two cases" carries a state word; R-406 and R-414 are bare verdicts that F-48 also holds.

### F-171: reorganize

- Takes F-175 (merged).
- Settled (the map's "never read against the tree"): `Specification/basic/traits.tex`, "Trait Declarations", holds claims 1 to 5 as written, and says nothing of a bare type variable listed.
- Settled, claim 6 (no row): a limit of the text, not a defect: the specification is silent, so by `resort.md`, "Defects and ledger rows", it is kept in the entry; R-407 gives walk's overflow on it.
- Present meaning fails: a line number, "`Specification/basic/traits.tex:246-269`".
- Consistency: claim 11 points to F-121, which merges into F-62 (repointed by `record.py merge`).
- R-407's notes name F-171: the row is rewritten without it.

### F-175: reorganize

- Merged into F-171 by the map.
- Settled, the corrected sentence on R-547: `Specification/appendices/changes.tex`, "Traits with comprises clauses read at the level of values", still says "its verdict on a trait between the two that provides both declarations of a functional method can depend on the components it compiled before (row~547)"; R-547 is FIXED (`ec01be9f5`). Appendix I is the revival's own text, and the ledger files its false sentences as rows of class "implementation gap (specification)" (R-905, R-1190). Map vs rule: the map's cut of claim 7 leaves the false sentence of the specification without a home. It is a defect for a new row; F-171 keeps a bare verdict with it, since a reader of Appendix I's departures would otherwise take R-547 as standing. The specification itself is not edited tonight (GOAL.md).
- Settled: "two places ... that hold in the tree" agrees: R-487 (NEGATIVE-VERIFIED) and R-546 (NEGATIVE-VERIFIED); the checks' "states R-547 as a departure without saying it is CONTESTED" is moot, R-547 being FIXED.
- Present meaning fails: line numbers, "`changes.tex:3518-3714`, with the rows at `:1679` and `:3785-3787`"; the subsection's name replaces them.
- Consistency: "Where its declarations have no static parameters" is narrower than the text, which also asks that every more specific declaration the call may run have none (`changes.tex`, the same subsection; F-408).
- A live file cites F-175 (`.claude/skills/fortress-repo/references/sources.md:793`): `repoint.md` gives it F-171.

### F-184: reword

- Settled, rows: F-184 names no row for claims 1 to 3, and none holds them (searched "kind env", "without its static arguments", "bare generic"); the map's section 8 line ("name rows that no other entry names") is wrong for F-184.
- Settled, claims 1 and 3 (a generic object referenced without its static arguments is a static error on both paths): a limit, not a defect. `Specification/basic/inference.tex`, "The Static Arguments of a Call", names calls and constructor calls whose static arguments are inferred; `basic/expressions/var-ref.tex`, "Identifier References", names references to polymorphic functions; neither names a reference to a generic singleton object. P-90 parks gating R-331 on such inference.
- Settled, claim 2's 'T is not in the kind env' for a bare `Empty` as an argument or a field's default: an internal error where a static error is due, a defect of the checker's message; no row holds it (R-1010 is a sibling: a reference to a generic function never applied). A new row; the entry keeps the bare verdict.
- Scope (opening): two claims, the refusal and its cause ("and the checker never consults the expected type for it").
- Evidence passes: `compiler-probes/maybe-inference/inference.md` exists (no heading cited).
