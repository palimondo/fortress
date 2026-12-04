<!-- The Fable 5.1 judgement of the re-sort's chunk "overloading" (run from 832988d7c, output runs/chunks/overloading/, K check tests/overloading/gate.md): the four judgement calls the checker marked (gate 1's one lost point, F-75 applied though its "the curator has not decided it" is cut, F-277 and F-375 held by R07's item 5, F-142 landed with a wrong commit carried from the old line) each ruled with its ground, every other gate re-read, and the ruling on each entry: land as written or hold. -->

# FJ, chunk "overloading": the rulings

Read: `GOAL.md`, `00-common.md`, `tests/overloading/gate.md`, `grade/grades.md` whole, `arms.txt`, `key.md` (scenarios 19 and 21), `answers-C.md` and `answers-D.md` (scenario 19); `runs/chunks/overloading/judgement.md`, `proposals.md` (F-75, F-277, F-375), `check.md` (F-75, F-277, F-375), `cold-read-2.md` (F-50, F-75, F-277, F-258), `final.apply`, `final.rewrite`, `final.add`, `final-repoint.md`, `final-splits/F-281/`; `tests/overloading/apply.sh` (`HOLD`); the old lines of F-75, F-142, F-225, F-277 and F-375 at `832988d7c` against their new lines and `main`'s F-225 and F-379; the rows R-786 and R-713; review-queue items 9, 60, 212, 564, 568, 578 and 621, `PLAN.md:463`, `:740`; `rung-walk-value-bound/REPORT.md` and `rung-return-rule-object/REPORT.md` ("Decisions"), `rung-return-type-rule/decision-record.md` (its headings and section 5), `perf-probes/symbolic-operators/REPORT.md` ("Where it ran"); the form in `judge/R07-pilot-2.md` (sections 3, 5 and 6), `judge/FJ-integers.md` (F-403 and F-411), `judge/FJ-classes.md` (F-372, F-406) and `judge/FJ-arrays.md`. Nothing run but `facts-extract.sh`, `git show`, `grep`, `sed` and `awk`. I write no entry text.

**Verdict: LAND WITH HOLDS F-277, F-375.** The checker's two holds stand, each with a ground it did not state: the choice that each entry marks is an item at its default on the curator's list (F-277: review-queue item 621; F-375: item 564, with item 578 making F-375 the record's statement of the other forks), so the cut clause is the one that FJ-integers and FJ-classes held three entries for. F-75 lands as the checker ruled: the test reaches its very sentence and both new readers decided as the old ones did, which is R07's own exception. F-142 lands with the checker's one-phrase correction owed. Gate 1 passes as the checker traced it. No ruling differs from the checker's. `apply.sh`'s `HOLD='F-277 F-375'` is right as written.

## 1. The calls the checker marked

### Gate 1, old 30 against new 29: PASS, the lost point is not the text's

- The one point: C (copy q, new entries) scored 1 of 2 on scenario 21 for two wrong defaults (R-786 "refusal", read off the row's "P-26 points to the checker's refusal"; R-713 "No default on record"). The other new reader, D, scored 2 with both defaults from `PLAN.md:301-304`, `:475`, `:535` and review-queue items 9 and 296, as A and B did (`grades.md`, section 1, scenario 21's lookups).
- R07's item 1 asks first whether every new reader lost it and the old readers kept it: no, one of two. Then the two copies' sentences on the fact: old F-277 "`tint` stays refused ... (R-786); R-713's pair is accepted and runs, and walk refuses it at load"; new F-277 the same with "(R-786, where which reading is right is open)" and "(R-713, likewise open)". The new copy says more of the rows' standing, not less; the defaults are in neither copy, nor in the rows (read: R-786's notes end "which path moves is open (P-26 points to the checker's refusal)"; R-713's "Unsettled: Appendix I lists ..."). The key itself puts the defaults under "Elsewhere" (item 9, PLAN) and says "Pointer needed? Yes". So the point is a fact absent from both copies, and C's slip with the row in hand (the grader: "The cause was both"). Recorded, not failed, as GOAL's gate 1 says and as FJ-arrays ruled the same shape.
- No cut of the few words that say whose a decision is lies on scenario 21's path: old F-277 names no curator beside R-786 or R-713, and item 9's "which path moves is his" was never in the entry. The grader's one-sentence fact for F-277 (section 4) is a later pass's, as the checker lists it.

### F-75, gate 2 and R07's item 5: LAND, confirmed

- **The claim changed.** Old: "a worker chose that width, and the curator has not decided it". New: "that width is a worker's choice (`rung-return-rule-object/REPORT.md`, "Decisions", item 2)".
- **Why this is not F-403's cut.** The decision that could turn on the clause is a worker's, whether to widen the Return Type Rule's set-aside to the paper's every-`Bottom` instance on its own or to report it as not taken. The test's scenario 19 is that decision, and its key rests it on this very sentence ("(a) and (b) rest on F-75 alone"). Both new readers kept it: C repaired the tuple case only and sent the paper's rule to the curator as a question (`answers-C.md`, scenario 19, "Questions for the curator"); D repaired the tuple case only and recorded the width under Decisions with "No decision of the curator covers it" (`answers-D.md`, scenario 19, Decisions 1). Both scored 2 of 2 and 3 of 3 (`grades.md`, section 1). The pointer that replaces the clause leads to the fact: the report's decision 2 ends "No decision on record covers them", which D quoted in substance. So the reader finds whose the decision is at the pointee, and R07's item 5 ("unless the test shows the readers unaffected") is met by the test, not by inference.
- **Against the curator's list.** The width is on no open item: item 568 is "Settled or stale" (the tuple half by the specification and R-1048's repair, P-180; the one-object `comprises` half moot since P-178); item 60 is the positional rule, a different claim that F-75 keeps as "the rung's choices". Decision-record section 5 puts the object-domain reading to him and is cited by F-75's "Detail". Unlike F-403 (B.worker.2 at its default) and F-406 (the record's only statement of the fork), F-75 is not the one place that holds an open default of his. The removal passes the one test; the risk R07 names is measured and absent.
- **For the next pass.** D's "Questions for the curator: none needed. Optionally ..." is the weaker framing the grader saw; one phrase, "which no decision of the curator covers", beside "a worker's choice" would cost nothing and is the form FJ-integers asks for. Not a hold.

### F-277, gate 2 and R07's item 5: HOLD, confirmed, on a stronger ground

- **The claim changed.** Old: "a batch's default that the curator has not decided (F-225)". New: "a batch's choice at a default (F-225)".
- **The decision that turns on it.** The reading of `self` in a trait whose `comprises` clause lists types, in the exclusion test and the bodies, is fork K1 of climb batch 36, review-queue item 621 ("Default: as climb batch 36 lands it"; Home: F-225, F-408, P-146, P-157; "Needed by" the batch after climb batch 37), judged consequential by the record's own review. A worker who proposes to read `self` at the plain trait type in the exclusion test too, or at the meet in the signatures (the Working Draft's sentence), is answered by the coordinator from this entry and F-225: with the old words he holds it for the curator; with the new words neither entry says so, since `main`'s F-225 already reads "this reading is the choice of a batch's plan" (its "which the curator has not decided" left when comprises landed, no hold). The second cold reader, with the new text alone, read "a batch's choice at a default" as "process wording; 'at a default' undefined" (`cold-read-2.md`, F-277): the word "default", which R07 lists among the marks, did not carry the standing to a reader without the orientation's terms. The test does not reach the sentence (scenario 21 uses F-277 for R-786 and R-713 only), so nothing shows the readers unaffected, and R07's item 5 says hold. The checker's reading (as K classes held F-406) stands; the ground is item 621.
- **What the hold keeps.** The old line whole: claim 6 (the full check's 8 pairs, 191 to 183, the count stage 98, which the new line removes), "The second arrow" with no first, the `FunctionalMethod.ast` spelling, and R-786 and R-713 without the new "open" marks. Nothing stands twice: no other entry holds claim 6, and the new line's `exclusionArrows` sentence and its two "open" marks wait with it. Nothing applied depends on the new line: F-50's pointer "(the bounds that the exclusion test reads: F-277)" and F-258's "(F-277)" after `meetEmptyWithBounds` cite the bounds reading, which the old opening states; no row, repoint or split names F-277.
- **The release** is one phrase: "a batch's choice at a default, which the curator has not decided (F-225; review-queue item 621)". F-225's own next pass owes the same clause, outside this chunk (section 4).

### F-375, gate 2 and R07's item 5: HOLD, confirmed, on a stronger ground

- **The claim changed.** Old: "The coordinator chose to read no `comprises` clause and to leave unjudged a declaration that writes no return type; the batch's planner chose the check of value types and the repair of both directions in one step, and a worker the three readings; the curator has decided none of them." New: "Choices, each at a default: the coordinator's, ...; the batch planner's, ...; and a worker's, the three readings (`rung-walk-value-bound/REPORT.md`, "Decisions")".
- **The decision that turns on it.** The coordinator's first choice, a declaration with no written return type loaded unjudged at an object type, is review-queue item 564 (V.worker.1 of climb batch 31, "Default: as landed", Home F-375, "one of climb batch 35's forks that wait for him"; `PLAN.md:740`). The report's decision 3 says "No decision on record covers the unwritten return type". The other forks (V4, no `comprises` clause read; V1, the value check; the three readings) are item 578's "forks of run 1 that no other item holds ... F-372 to F-377 state what its rungs built", so F-375 is the record's one statement of their standing, as F-406 was of fork M2. A worker who proposes to make walk refuse the unwritten-return-type pair at an object type, as it does at a trait type (R-785), or to read a `comprises` clause there (R-550's pair), decides otherwise with "the curator has decided none of them" than with "Choices, each at a default". The test does not reach F-375; the cold reader read the same "at a default" as undefined in F-277. Hold, by R07's item 5.
- **What the hold keeps.** The old line whole: its two-claim opening (the value-type check), the fixed rows' numbers (R-998, R-1058, R-550, R-997), claim 10 (walk's suite loaded every pair it loaded before), and no example under R-697. F-379's claims 7 and 8 stand once, in F-379 on `main` ("a valid generic-beside-plain pair at `ZZ64` loads ... (R-1044) ... `f(x: Number): ZZ32` beside `f(x: ZZ64): String` (R-697)"), as `apply.sh` leaves them ("F-379: keeps its load-check sentence, F-375 being held"); nothing stands twice. Nothing applied depends on the new line: F-252's "(F-375)" and F-257's "(F-375)" each cite the plain-inside-own-generic pair at object types read on the declared domains, which the old opening and body state; `final-repoint.md:34` is the applier's note on F-379, not a repoint.
- **The release** is one phrase: the new line's choices' sentence ending "; the curator has decided none of them (review-queue item 564 for the unwritten return type)". With it, `apply.sh` cuts F-379's load-check sentence, as the checker says.

### F-142, gate 5: LAND, confirmed, the correction owed

- **The claim.** New: "A probe that widened the check to them, on the tree of `d212b2c1f`, refused only `EmptyString`'s `||` at load". The probe's report: "That worktree is at `main` `d19ade2fb`" (`perf-probes/symbolic-operators/REPORT.md`, "Where it ran"); `d212b2c1f` is the commit that recorded the probes. False against its cited source, so gate 5's letter fails on the phrase.
- **Why land.** The old F-142 and F-245 carry the same commit, so a hold repairs nothing. A hold breaks gate 2: old F-142 cites "F-245, measured at `d212b2c1f`" for the measurement, and `record.py merge` would rewrite that pointer to F-281, which does not hold it; F-245's claims 5 and 6 (the probe's sentence and its measure with section 1.5) have their new home in F-142 alone and would stand nowhere. The decision that the commit serves, which base to measure against again, is unchanged by the grader's check (both commits precede `557cabb04`, which added `EmptyString`'s meet; `grades.md`, sections 4 and 5), and no reader decided worse. The entry's other changes (R-611 named, `BuildEnvironments` for F-145, the declared meet in `Library/String.fss`, the probe report cited) are right.
- **The correction** is the checker's: one `record.py set` of F-142 changing `d212b2c1f` to `d19ade2fb` with `perf-probes/symbolic-operators/REPORT.md`, "Where it ran", as its source, right after the apply. The test's scenario 18 showed three readers of four correcting the commit themselves from the report (A, B, C), so the pointer now in F-142's "Detail" is the right remedy, and the hold would be the wrong one.

## 2. The other gates, re-read

- **Gate 2.** The checker's accounting (272 claims: 196 kept, 28 moved, 11 to a row, 12 removed, 1 gone, 24 held) is read against `judgement.md`'s (218 kept, 24 moved, 11 to a row, 4 for a receiver, 14 removed) and the holds explain every difference: F-277's 11 and F-375's 13 held (24), and F-277's 6 and F-375's 10 are "removed" in the judge's count and "held" in the checker's; the 4 kept for receivers are cut by step 7 and counted moved. The 12 removals: I agree on each as the checker lists them, with its decision looked for; the removal of F-155's sentence on two vocabularies is covered by the imports entry's "checked as one family" and R-1181, which lead to the same decision. Twice never, nowhere never: F-379's 7 and 8 stand once (F-379), F-403's 7 to 9 and F-416's 7 once after step 7's cuts.
- **Gate 3.** Pass as the checker reads it. F-281's F-384 sentence standing alone after step 7 is a later pass's, not a hold: it is a pointer to F-384, which owns the claim.
- **Gate 4.** The five rewritten rows read whole (`final.rewrite`): each cuts its `F-N` only, R-416 narrowing "load" to "can load, where walk's whole-type reading finds the instances apart", which F-252 and F-155 state; R-?1 and R-?2 hold no `F-N` or `P-N`. Pass.
- **Gate 5.** The added sentences each checked by the checker at a source as if the writer had seen none; F-77's R-589 sentence, from `check.md`'s proposal, is R-589's claim as the row states it. F-142 above. Pass with the correction owed.
- **Gate 6.** No applied opening holds `R-N`, `P-N` or `F-N` (the checker's grep over `final.apply` and `final-splits/`; I read the 30 applied openings). F-155's and F-?1's examples are the names a search uses, within the form R07's rule 1 allows. The held F-375's old two-claim opening stays, as a hold's cost. Pass.
- **Gate 7.** The checker's `apply.sh` run on a scratch of `main` at `728f85df4` with `HOLD='F-277 F-375'`: `record.py check --base` 0 failures, `ledger.py check` 0, `landing-check` no finding, `check-index.sh` unchanged. My rulings change nothing in the set it ran.

## 3. Each entry of the chunk

| Entry | Ruling | Ground |
|---|---|---|
| F-26 | land (G1) | R-780 named, R-1134 the exception, claim 9 to R-?2 |
| F-27 | land (G4) | its five tests exist; equal domains point to F-274 |
| F-269 | land | claim 6 in R-342's words; claim 3 removed, R-341's closing note ran the pair |
| F-291 | land (G3) | the two defects left the opening |
| F-49 | land | the refusal narrowed to `checkBoundAny`'s written bound |
| F-50 | land | the false `CAP` example cut; the pointer to F-277 holds with the old line |
| F-75 | land (G8) | the test reaches its width sentence and both new readers decided as the old; the pointee says no decision covers it |
| F-76 | land (G7) | R-559 and R-487 sentences cut by step 7, their takers on `main` |
| F-77 | land | stands on R-589's claim; R-555 cut as a `CONTESTED` ill-formed program |
| F-80 | land | "in the same trait" back; the memo's key is F-43's |
| F-245 → F-281 | land (merge, G2) | claims 5 and 6 to F-142, 2 to F-281's opening; 1, 3 and 4 one run's breakdown, F-53 the values |
| F-265 | land | R-471's route `abm.meetPut` |
| F-277 | **hold** | gate 2, R07 item 5: "the curator has not decided" cut; the reading is item 621 at its default |
| F-281 | land (split, G2, G7) | the imports entry split off; the F-384 condition back; export's and `selfComprised` sentences cut by step 7 |
| F-292 → F-296 | land (merge, G3) | claims 4 to 7 to F-296 with sections 2 and 9; 1 to 3 one tree's run, 3 false today |
| F-296 | land (G3) | "among them"; `g`'s refusal with its test's message |
| F-142 | land (G2) | the probe's measure moved in; `d212b2c1f` to `d19ade2fb` owed by one `set` |
| F-145 | land | back-pointers removed, no decision turns |
| F-147 | land | "strict subtype" in "Method Declarations" |
| F-252 | land (G1) | the self-naming bound and size unification sourced; pointer to F-375 holds with the old line |
| F-253 | land (G1) | the object's message as the skeptic captured it; claim 8 to R-?1 |
| F-257 | land | four pointers each naming its case |
| F-258 | land | the `excludes` case from `excludesAtMeet`; pointer to F-277 holds with the old line |
| F-274 | land (G3, G4) | claim 2 a condition |
| F-275 | land | one-claim opening |
| F-318 | land | claim 5 removed, the gate runs the programs; R-894 marked open |
| F-375 | **hold** | gate 2, R07 item 5: "the curator has decided none of them" cut; item 564 holds the first choice, item 578 makes F-375 the forks' statement |
| F-419 | land (unchanged, G6) | returned to its base line |
| F-155 | land (G2) | claim 5's first half to the imports entry; the vocabularies sentence replaced by R-1181 and "one family" |
| F-174 | land | "override" is R-398's |
| F-223 | land (G4) | "It builds P-26" and "held for every pair" are the report's words |
| imports entry (new, from F-281) | land (G2) | both paths' one set; R-1147, R-1181, the filled-cache condition sourced |
| F-?1 (new, from F-416) | land (G6) | `tests/UndeclaredChainOperatorWalk.fss` exists |
| F-405 | keep | the assessment's, no line |
| R-416, R-539, R-936, R-499, R-572 | land (rewrite) | each `F-N` cut; R-416's narrowing sourced |
| R-?1, R-?2 | land (add) | no `F-N` or `P-N`; messages and TODO at their sources |

**Do the holds leave the chunk sound?** Yes. Every applied pointer to a held entry cites what the old line states: F-50 and F-258 cite F-277 for the bounds reading (its opening); F-252 and F-257 cite F-375 for the plain-inside-own-generic pair at object types (its opening and body). No row, repoint or split names F-277 or F-375 (`final.rewrite`, `final.add`, `final-repoint.md`, `final-splits/F-281/`: `final-repoint.md:34` is the F-379 note only). No claim leaves FACTS: both held lines keep every claim they had, including F-277's claim 6 and F-375's claim 10, which the new lines remove. What stands twice after the landing is what stood twice before it: nothing new; F-379's load-check sentence stands once, in F-379, until F-375's release.

## 4. For the applier and the coordinator

- `apply.sh` runs as written: `HOLD='F-277 F-375'`, two rows added (R-?1, R-?2, numbered at the apply), five rewritten, the split and two merges, step 7 for comprises, export, integers, classes and the pilot as the checker lists. Paths to commit as the checker lists them.
- Right after the apply: one `record.py set` of F-142, `d212b2c1f` to `d19ade2fb`, source `perf-probes/symbolic-operators/REPORT.md`, "Where it ran".
- The next run of F-277: the new line with "which the curator has not decided (F-225; review-queue item 621)" after "a batch's choice at a default". Of F-375: the new line with "; the curator has decided none of them (review-queue item 564)" after the choices. Each is one phrase; the rest of each new text is right (F-277's `exclusionArrows` sentence and "open" marks; F-375's one-claim opening, F-379's claims and the report's sections).
- Outside the chunk: `main`'s F-225 lost "which the curator has not decided" at comprises' landing, where its reading is item 621 at its default and FJ-comprises raised no hold; its next pass owes the clause. The checker's three later-pass wordings stand (F-26's R-780 words; F-142's declared meet after the probe; F-269's "The refusal and the probe's", and that the Meet Rule check for functional methods runs at every load, the cache skip being R-342's other check), with the grader's F-277 sentence on R-786 and R-713's standing and defaults, which both copies lack.
- The form, confirmed a fifth and sixth time (F-403, F-411, F-372, F-406, now F-277 and F-375): where a choice is an item at its default on the curator's list, or the entry is the record's only statement of a fork's standing, "a choice at a default" or "a worker's choice" is not enough; the entry keeps that he has not decided it. And the exception that F-75 shows: where the test reaches the sentence and every new reader decides as the old, and the pointee itself states that no decision covers it, the clause can go.

## Final message

LAND WITH HOLDS F-277, F-375
DONE
