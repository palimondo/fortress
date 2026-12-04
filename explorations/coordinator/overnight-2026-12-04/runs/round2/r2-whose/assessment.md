<!-- The assessor's report on the re-sort's round-2 chunk "r2-whose" (F-62, F-225, F-377, F-391, F-372, F-406, F-75, F-277, F-375): each item that plan.md, findings.md, remains.md, the map's section 8 and the checks of 2026-11-24 raise, settled by a bounded read with its source; each check that fails, quoted; where the map or a judge's release wording and the rules differ; one disposition each. -->

# Assessment: chunk "r2-whose"

Read at `c8f927bd1` (no entry of the chunk, and not F-379, changed since the round's launch at `5bbef4b5d`). Read: `plan.md` and `findings.md` beside this file; `tools/record-clarity/resort.md` and `assess.md`; the rubric of `reviews/revival-record-synthesis.md` and `record.md`, "What an entry is"; `remains.md` whole; the map's section 8 and `stale-claims.md` for each entry; round 1's lines of F-372, F-406 (`runs/chunks/classes/proposals.apply`), F-277 and F-375 (`runs/chunks/overloading/proposals.apply`) and its `proposals.md` for F-375; `judge/R07-pilot-2.md` sections 3 to 6; `judge/FJ-classes.md`, `FJ-overloading.md`, `FJ-comprises.md`; `tests/{comprises,classes,overloading}/gate.md`; the history of F-75, F-225 and P-45; P-44, P-45, P-180, F-72, F-408, F-379; rows R-551, R-595, R-596, R-713, R-786, R-831, R-1037, R-1070, R-1094, R-1173; review-queue items 9, 60, 212, 284, 559, 564, 568, 571, 578, 604, 621; `PLAN.md` "Climb batch 15, listed for his review"; `CLIMB-BATCH-31.md` forks K1, V1, V2, V4 and its note on V4; `CLIMB-BATCH-33.md` fork R1; `CLIMB-BATCH-36.md` fork K1; the "Decisions" or the cited sections of the reports of rungs return-rule-object, return-type-rule (decision record, section 2), method-forwarders, api-method-index, walk-value-bound, comprises-cast, self-arm-closure, self-type (section 7), checker-most-specific; the code at `FunctionalMethod.java` (`ast()`), `OverloadingChecker.scala` (`exclusionArrows`), and a grep for each method and test that the entries name (all found). Nothing run but `facts-extract.sh`, `git`, `grep`, `sed` and `awk`.

**Which text is assessed.** For the five entries landed at round 1 (F-62, F-225, F-377, F-391, F-75), the line on `main`, which is round 1's text. For the four held (F-372, F-406, F-277, F-375), round 1's text, which the release takes as its base (`plan.md`, "The entries"), with a line on what `main`'s old line fails beside it.

**The marks.** S scope, M present meaning, E evidence, C comprehension, O ownership, K consistency, and Op the opening by `resort.md`'s rule. Each fail is quoted in its entry's section; a pass needs no line there. The few words that say whose a decision is (R07, section 3, item 1; section 6, rule 5; `resort.md`, "The shape of an entry": "The few words say whose the choice is, and that the curator has not decided it where he has not") are marked under C, since a reader cannot restate what the fact means for the work without them.

| Entry | S | M | E | C | O | K | Op | Disposition |
|---|---|---|---|---|---|---|---|---|
| F-62 | pass | pass | pass | **fail** | pass | pass (P-44 carried) | pass | reword |
| F-225 | pass | pass | pass | **fail** | pass | **fail** | pass | reword |
| F-377 | pass | pass | pass (one open question) | **fail** | pass | pass | pass | reword |
| F-391 | pass | pass | **fail** | **fail** | pass | pass | pass | reword |
| F-372 | **fail** | pass | **fail** | **fail** | pass | pass | pass | reword |
| F-406 | pass | pass | pass | **fail** | pass | pass | pass | reword |
| F-75 | pass | pass | pass | **fail** | pass | pass (P-45 carried) | pass | reword |
| F-277 | pass | pass | pass | **fail** | pass | pass | **fail** | reword |
| F-375 | pass | pass | pass | **fail** | **fail** | pass | pass | reorganize |

No entry is `keep`: each has a sentence that `findings.md` names, and each fails at least one check. No entry is `investigate`: every support question that bears on a sentence to be written is settled below; the one question left open (F-377, the type case at a `where`-clause variable) bears on a sentence that stays as it stands.

## F-62

**Settlements.**
- `findings.md`'s sentence (F-121's claim 7, removed at round 1): the question is open and the curator's. Item 284 is in the queue's open list ("Default: it stays a comment") and its text says "Making the clause live reads P-44 anew, so it is his"; P-44 decides "The clause's text in the library, and walk, stay as they are". So the few words are true and are R07's rule 5 form. One refinement of the reading for the writer: the comment is P-44's decision, not only a default, so "making it live reopens P-44, so it is the curator's to decide" is closer to item 284 than "its default leaving it a comment". The entry names no review-queue item: FJ-comprises, section 1, refused that pointer, and `record.md` keeps queue items out of entries.
- The map's claim 3 rows (R-595, R-596) against round 1's R-551: R-551's claim is "the load check does not check a `comprises` clause declared outside the main component"; R-595 and R-596 are library and test bugs that the gap lets through. Round 1's row is the right one.
- Claim 4 (R-407) is in F-171, a disclosed departure from the map's F-29 (`tests/comprises/gate.md`, gate 2, "Moved"), and remains.md section 1 (what goes with the part) is settled there. The map's section 3 item for F-121's claims 4 and 5 (no row) is settled by `tests/comprises/gate.md`, gate 5: claim 4 is no defect, claim 5 a measurement of a clause that is live nowhere.

**Fails.**
- C: the open question's owner is not stated. "The team's spelling, `comprises Integral[\I\] where [\I\]`, stays a comment beside the live clause (P-44)."
- C, a pointer with no subject: "The checker admits the unlisted `Integral[\I\]` by F-72's rule". F-72's opening is the rule for a generic subtrait of a closed trait whose known extenders are each below a listed type; the few words should name that, e.g. "by the rule for a generic subtrait of a closed trait (F-72)".

**Carried, not the chunk's.** K: P-44 says "by them the clause is right as written" and that walk refuses the library with the clause (R-804, fixed), where F-62 says "As written it is ill-formed, and the checker says so rightly", from the probe's section 5. F-62 holds by its source; P-44's sentence is the one that disagrees (`tests/comprises/gate.md`, gate 5 and "For the applier"; FJ-comprises, section 2).

## F-225

**Settlements.**
- `findings.md`'s sentence: "this reading is the choice of a batch's plan". The reading is fork K1 of climb batch 36 (`CLIMB-BATCH-36.md`, section 3, item 3, "Default: so"), and review-queue item 621 holds it open at its default ("Default: the plain trait type in the signature, as climb batch 36 landed it"). The line before round 1 said "a default of a batch's plan, which the curator has not decided" (the line kept under the history block of 2026-12-04 03:42Z). The right reading is that line's.
- **A second mark of the same fault, not in `findings.md`.** "the coordinator's choice (`compile-ladder/rung-self-type/REPORT.md` section 7)", for the widening to the `Containment` mixins. The report's section 7, point 4, calls it "the coordinator's default"; item 212 holds it open and consequential ("Default: widened, as built"; "Needed by: the switch-over"); `PLAN.md:462` lists it "Default: as built". The line before round 1 said "a default of the coordinator's". By `resort.md`'s shape rule, the few words say it is the coordinator's default that the curator has not decided. The decision that turns on it: a worker or the coordinator who would refuse or edit the mixins by P-146's text (item 212's other ways) holds that for the curator with the words, and may treat it as the coordinator's to change without them.
- Map section 8, claim 14: read. `Library/CompilerAlgebra.fsi:16`, `:24` write `comprises T` on `StandardTotalOrder` and `Equality`; `655e65d53`'s message, item 3: "it may be an intersection of the declaring trait and the comprises clause". The entry's sentence holds. The Papers line was checked by `tests/comprises/gate.md`, gate 5.
- remains.md section 1, for F-406's claim 7, now F-225's sentence "A comprised object's functional method at a narrower return type ... (F-408)": its test `ComprisesFunctionalMethodNarrowedReturn` and report `rung-checker-most-specific/REPORT.md` are F-408's (F-408's tests and detail, read), so the pointer carries them; nothing more travels.
- E, a note: the `comprises` reading's own report, `rung-checker-most-specific/REPORT.md`, "What changed and why", item 1 ("The signature (fork K1)"), is named only through F-408. If the writer gives the mark a source, that section is it.

**Fails.**
- C: "P-146 names the self-typed traits only, and this reading is the choice of a batch's plan." and "as the team's `Containment` mixins do, the coordinator's choice (`compile-ladder/rung-self-type/REPORT.md` section 7)".
- K: F-277's line on `main` reads "a batch's default that the curator has not decided (F-225)", and its pointer lands on a sentence that no longer says so. The fix above restores agreement.

## F-377

**Settlements.**
- `findings.md`'s sentence. The first cast follows fork K1 of climb batch 31 (`CLIMB-BATCH-31.md`, section 3, item 9: "The cast is emitted only where the value's static type is not a subtype of the declared type by the `extends` clauses ... Default: so"), and the report's "Points to report reached", point 8, reports it reached as the reserved point. The second is a worker's reported point ("Reversible", `rung-self-arm-closure/REPORT.md` section 8, point 4). Items 571 and 578 left the lists as not consequential, each saying F-377 states it. So "a planner's default" and "a worker's choice beyond the plan; the curator has decided neither" are true, and F-377 is the record's statement of both (the same standing as F-406's, FJ-classes section 1).
- **Open, kept as it stands.** "a trait that lists a type at a `where`-clause variable gets none, of a size or of a type (R-1173, for the size)". The code excludes every such trait (`rung-comprises-cast/REPORT.md`, "What changed and why", condition 3, `TypeAnalyzer.opensSizes`); `ledger-find` finds no row for the type case, and no run shows whether `self` passed at a generic object type listed at a `where`-clause type variable fails verification without the cast. If it does, the case needs a row beside R-1173; if not, it is a limit. The writer keeps the sentence; the question is for the coordinator.

**Fails.**
- C: "at a declared trait type strictly below self's trait, the planner's choice (`compile-ladder/rung-comprises-cast/REPORT.md`, "Points to report reached", point 8); and at an arm that is `self` ... a worker's choice beyond the plan (...)". The first mark loses "default", and neither says that the curator has decided neither. Naming the fork, "fork K1 of `coordinator/CLIMB-BATCH-31.md`", lets a reader find the default.

## F-391

**Settlements.**
- `findings.md`'s sentence: `rung-api-method-index/REPORT.md`, "Decisions" 4: "The trait table's search stays (fork R1's default)"; `CLIMB-BATCH-33.md`, section 3, item 21: "R1. ... It goes with the prelude. Default: so; the worker reports whether any test still reaches it." The entry cites the report for "a worker's choice", which the report denies.
- **Beyond `findings.md`.** Item 604 left run 2's forks off the lists as not consequential, "which his go ... took at the planner's defaults; F-388 to F-391 state what rungs N, W, G and R built". A go lands a fork at its default without deciding it (item 621: "It reverses no decision of his and can be undone, so it lands with the batch at its default"). So F-391 is the record's statement of fork R1's standing, as F-406 is of fork M2, and `resort.md`'s shape rule asks for "which the curator has not decided" here too. FJ-classes (section 2, gate 5) ruled that no decision turns on whose it is, since the search goes with the prelude under P-37 whatever its standing; that ruling decided a hold, not the form. Recommended: "the batch plan's default (fork R1), which the curator has not decided".
- Map section 8 (`hasBodyInItsTrait` not checked): the claim moved to F-325 at round 1; the method exists (`CodeGen.java`, `hasBodyInItsTrait`). F-352's claim 8 stands here, not in the map's F-372, since F-391's opening names the trait table and F-372's would not lead a reader to it (`plan.md`; FJ-classes section 4): agreed.

**Fails.**
- E: "stays until the prelude goes, a worker's choice (`compile-ladder/rung-api-method-index/REPORT.md`, "Decisions" 4)". The cited source says fork R1's default.
- C: the same passage: whose, and that the curator has not decided it.

## F-372

**Settlements.**
- `findings.md`'s sentence (round 1's "Both readings, the lower type's declaration and the api's body, are a worker's choice (... "Decisions" 1 and 3)"): `CLIMB-BATCH-31.md`, section 3, forks M1 and M2, each "Default: so"; the report's decisions 1 and 3 choose how to build each default; item 559 holds the two-path case open and consequential (fork M1, "Default: as landed"). The right reading stands: "the batch plan's defaults (forks M1 and M2), which the curator has not decided". The source of the mark is the plan, so its pointer should be `coordinator/CLIMB-BATCH-31.md`, section 3, not the report's decisions 1 and 3, and the fork names need the plan named to be found.
- **Against `findings.md` and FJ-classes: R-1037's scope.** Round 1 writes "the checker refuses that form where the traits have static parameters (R-1037)"; `main` writes "where the traits are self-typed and generic". The one refused form tried is self-typed and generic: `rung-method-forwarders/REPORT.md`, the programs table, "`PDiamondG` (the same with self-typed generic traits) | refused: 'There are multiple declarations of m ...'", and R-1037's notes give only that example (`P[\T extends P[\T\]\]`). No generic trait without an F-bound was tried. Round 1's words take R-1037's claim ("a generic trait's method"), which says more than its example. Keep `main`'s "self-typed and generic", the observed case. The row's claim is listed for the coordinator below.
- What else round 1 corrected stands: the closed rows' numbers and "fixed" cut (R-990, R-732, R-571), the two-path sentence, the opening.

**Fails** (round 1's text).
- S: "the checker refuses that form where the traits have static parameters (R-1037)".
- E: "Both readings, the lower type's declaration and the api's body, are a worker's choice (`compile-ladder/rung-method-forwarders/REPORT.md`, "Decisions" 1 and 3)". The sources say plan defaults.
- C: the same passage: whose, and that the curator has not decided them.

`main`'s old line, for the record: M fails on "(R-990, fixed)", "(R-732, fixed)" and "(R-571, fixed)"; its opening holds three claims. Its whose sentence is right.

## F-406

**Settlements.**
- `findings.md`'s sentence: `CLIMB-BATCH-35.md` fork M2, "Default: so"; the report's decision 4 (the forwarder) has no fork; `reviews/batch-35b-review.md` routes run 2's forks to no queue item, "F-403, F-405 and F-406 state what E, L and M built". The release is round 1's text with "; the curator has decided neither" after "a worker's choice", as FJ-classes section 4 words it. `main`'s old line says it.
- Round 1's claim-7 sentence ("The checker accepts a comprised object's functional method at a narrower return type ...") stays out: F-225 states it, and F-408 holds its test and report (F-225's section above).

**Fails** (round 1's text).
- C: "The written method is the batch plan's default (fork M2), and the forwarder a worker's choice; the way not taken was to make each call through the trait".

## F-75

**Settlements.**
- `findings.md`'s sentence: "that width is a worker's choice (`rung-return-rule-object/REPORT.md`, "Decisions", item 2)". The report's decision 2: "No decision on record covers them". Item 568 is settled only for the tuple half (by the specification, R-1048's repair, P-180) and the one-object `comprises` half is moot; no item or position decides the width itself. So "a worker's choice, which the curator has not decided" is true.
- The check of 2026-11-24 ("status words cut ... Kind: false today", `stale-claims.md`; `followups-checker-2.md`, "Made true of the tree": F-67, F-75 and F-90, "the curator has not decided") classed these words as status. `record.md` now says "The few words that say whose decision a choice is ... are not status", and R07's rule 5 keeps them. The finding is superseded by the rule, and the words are true by the source above.
- **A second mark of the same fault, not in `findings.md`.** "The equal-count scope and the comparison of kinds are the rung's choices (`rung-return-type-rule/decision-record.md` section 2)". Item 60, in the open list, holds the positional rule "Default: as built"; F-75's line before the scrape of 2026-10-22 12:37Z said "review-queue item 60 lists the scope for the curator's review", and the scrape cut the clause with the queue reference. P-45's sentence "The compiled checker tests it only where the two declarations have as many static parameters of their own (F-75)" does not decide it: its history (2026-10-22 22:14Z) says the writer added it as "a scope that F-75 calls the rung's and review-queue item 60 holds", applied "without his review of each change". So the rung's choices too take "which the curator has not decided". The decision that turns on it: a worker asked to change the rule's scope (pairs of different counts) or to lift it, as item 60 says phase 5's dispatcher can, asks the curator with the words and may treat it as the rung's to change without them.

**Fails.**
- C: "that width is a worker's choice (`rung-return-rule-object/REPORT.md`, "Decisions", item 2)" and "The equal-count scope and the comparison of kinds are the rung's choices (`rung-return-type-rule/decision-record.md` section 2)".

**Carried, not the chunk's.** K: P-45's sentence reads as the curator's word on the scope, which its own history denies; for the coordinator.

## F-277

**Settlements.**
- `findings.md`'s sentence (round 1's "a batch's choice at a default (F-225)"): the reading is item 621's, open at its default (F-225's section). The release: "a batch's choice at a default, which the curator has not decided (F-225)". FJ-overloading's own release wording adds "review-queue item 621"; the entry names no queue item (`record.md`; FJ-comprises section 1), so the writer leaves it out.
- **Two more marks of the same fault, not in `findings.md`.** Round 1's "(R-786, where which reading is right is open)" and "(R-713, likewise open)" say open but not whose. Item 9 (open list, "Default: both paths as they are") says of R-786 "which path moves is his"; R-713's question is in `PLAN.md`, "Climb batch 15, listed for his review" (C.skeptic.1 and rung X's points, "Two questions: ..."). By R07's rule 5 ("its repair the curator's to decide (R-589)"), each pointer says the choice is the curator's: e.g. "(R-786, which path moves the curator's to decide)" and "(R-713, likewise his)". FJ-overloading, section 4, and the gate's "For the applier" carried this for a later pass (the grader's section 4). The decision that turns on it: a worker who would make one path move on `tint` or on R-713's pair leaves it to the curator with the words.
- The check of 2026-11-24 (`FunctionalMethod.ast` "does not exist"): `ast()` is a method of `compiler/index/FunctionalMethod.java` (`public FnDecl ast()`), and `OverloadingChecker.scala`'s comment above `exclusionArrows` writes it so. The finding misread a method as a file. Round 1's "(`FunctionalMethod`'s `ast`)" is clear and true.
- Round 1's removal of claim 6 (the full check's 8 pairs, 191 to 183, the count stage 98), the map's cut: `git grep` finds the numbers only in finished reports and batch records (`climb-batch-21/RECORD.md`, `rung-self-type-exclusion/REPORT.md`, record-landing folders); `sources.md:820`, `:823`, `:834` cite F-277 for the bounds reading and `tint`, which stay. The removal passes.

**Fails** (round 1's text).
- C: "a batch's choice at a default (F-225)", "(R-786, where which reading is right is open)", "(R-713, likewise open)".
- Op: the opening, kept from `main`, holds a second claim and a limit: "..., and each static parameter at the top of the two domains' meet as its declared bounds; every other rule of overloading keeps the plain signatures." What the two claims share is P-157's subject, what the exclusion test reads (the self type of an F-bounded trait and the static parameters' declared bounds); "every other rule ... keeps the plain signatures" is a limit and goes to the body. F-50's and F-258's pointers cite F-277 for the bounds reading, so the opening keeps "bounds" as a search word. FJ-overloading's gate 6 read only the applied openings; this one was held.

## F-375

**Settlements.**
- `findings.md`'s sentence: item 564 (open, "Default: as landed, loaded unjudged") holds the coordinator's first choice; item 578 makes F-375 the record's statement of the other forks (V4, V1, V2 and the three readings); `CLIMB-BATCH-31.md`, line 417: "The coordinator decided this fork [V4] after the review of this record", so the attribution of V4 to the coordinator is right. The release: round 1's choices sentence ending "; the curator has decided none of them". FJ-overloading's wording adds "(review-queue item 564)"; the writer leaves it out, as for F-277.
- Giver F-379 (plan head): round 1's text states F-379's load-check sentence, and `tests/overloading/apply.sh` gates F-379's cut on F-375 holding, word for word, "so `f(x: Number): ZZ32` beside `f(x: ZZ64): String` loads, against the Subtype Rule (R-697)". The writer keeps that phrase verbatim. F-379's R-1044 case over `ZZ64` is covered by "A declaration that writes no return type is not judged there (R-1044)" with the five types read as objects.
- Round 1's removal of claim 10 (walk's suite loaded every pair it loaded before), the map's cut: no live file cites it (`git grep` of its words finds only record-landing folders). The removal passes.
- **The map and the rules differ: walk's check of value types.** Round 1's fix round took "and its check of value types passes a type parameter" out of the opening, to keep one claim, and left "`FTraitOrObject.enforceValueness` refuses a declared type that is not a value type below a value type, and passes the symbolic type of a type parameter" in the body. The claims file gives it its own subject ("walk: value types"); the map put it under the pair check's subject. No other entry holds it: `git grep` of `enforceValueness`, R-997 and `NonValueBelowValueType` in FACTS finds only F-375, and no opening names a value type (`titles:`). So a reader who searches for walk's check of value types finds no opening that leads to it. `resort.md`, "Where a claim goes": where the owner's opening could cover a claim only by holding a second claim, the claim's subject is not the owner's, and the claim gets a new entry. The new entry it needs: walk's load check of value types (`FTraitOrObject.enforceValueness`) refuses a declared type that is not a value type below a value type and passes a type parameter's symbolic type, with fork V1's mark (the batch planner's default, which the curator has not decided), its tests (by their names `NonValueBelowValueTypeWalk.fss`, `TraitGenericMethodValueBoundWalk.fss`, `OverloadedGenericValueBoundWalk.fss`; the writer confirms each against the report), and `rung-walk-value-bound/REPORT.md`, "What changed and why" and "Decisions" 1. Nothing cites F-375 for it (`sources.md:1368` cites the three departures of the load check; F-252 and F-257 the pair check), so the split repoints nothing. If the coordinator wants this round to release only the phrase, the writer keeps the sentence and says in `proposals.md` why it departs from this rule.

**Fails** (round 1's text).
- C: "Choices, each at a default: the coordinator's, ...; the batch planner's, ...; and a worker's, the three readings (`rung-walk-value-bound/REPORT.md`, "Decisions")." The curator's standing is cut.
- O: "`FTraitOrObject.enforceValueness` refuses a declared type that is not a value type below a value type, and passes the symbolic type of a type parameter." A second subject that the opening no longer names, with no other home.

`main`'s old line, for the record: M fails on "(R-998, fixed)", "(R-1058, fixed)", "(R-550's pair at `ZZ64`, fixed since ...)", "(R-997, fixed)" and on claim 10's history; its opening holds two claims. Its whose clause is right.

## For the writer, across the chunk

- The judges' release wordings for F-372, F-277 and F-375 name review-queue items ("(review-queue item 559)", "(F-225; review-queue item 621)", "(review-queue item 564)"). An entry names no queue item (`record.md`, "What an entry is"; FJ-comprises section 1 on the pointer that would run both ways). `findings.md`'s readings already leave them out; take those.
- A fork's name alone ("fork M2", "forks M1 and M2", "fork R1", "fork K1") is found only with its plan or its report section beside it. Each mark here either has the report section that names the fork, or should name the plan (`coordinator/CLIMB-BATCH-31.md`, `-33.md`, `-35.md`, `-36.md`, section 3).
- Each restored phrase changes a decision named above or in the judge's file for it: F-62 (FJ-comprises section 1, decisions 1 and 4; `tests/comprises/gate.md`, gate 1), F-225 and F-277 (FJ-overloading, F-277), F-377 and F-406 (FJ-classes, F-406), F-372 (FJ-classes, F-372), F-75 (`tests/overloading/gate.md`, gate 1 and gate 5), F-375 (FJ-overloading, F-375). The four added here (F-225's `Containment`, F-75's rung's choices, F-277's R-786 and R-713, F-391's clause) have their decisions in their sections.

## For the coordinator (outside the chunk)

- F-377: whether `self` passed at a generic object type that a trait lists at a `where`-clause type variable fails verification for want of the cast (`TypeAnalyzer.opensSizes` excludes the trait); a row beside R-1173 if it does.
- R-1037's claim, "refuses an object that reaches a generic trait's method along two paths", says more than its one refused example and the report's one tried form, both self-typed generic traits.
- P-45's sentence on the positional rule's equal-count scope reads as his word, which its history (2026-10-22 22:14Z) says it is not; item 60 holds the scope.
- P-44's "by them the clause is right as written" and "walk refuses the library at load with it (R-804)", R-804 fixed, against F-62 and the probe (carried from comprises).
