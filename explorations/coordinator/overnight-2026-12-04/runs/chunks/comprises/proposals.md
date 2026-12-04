<!-- The writer's proposals for the re-sort's chunk "comprises" (27 entries of FACTS given to the writer; F-52 and F-148 keep), night of 2026-12-04, at base 832988d7c: for each entry where each claim of plan.md stands now, the departures from the map, the sentences added and the questions for the curator. -->

# Proposals for the chunk "comprises"

The clean lines are in `proposals.apply` and `clean.txt`. The 27 entries (39,197 characters) become 24 lines (35,180 characters), F-94 among them until the chunk export lands. Three entries merge now: F-121 into F-62, F-175 into F-171 and F-244 into F-250. F-94 merges into F-227 later. No entry is split, and no entry is removed whole. Rows: five rewritten (`proposals.rewrite`: R-406, R-407, R-470, R-682, R-1173) and five added (`proposals.add`: R-?1 to R-?5). Meaning is unchanged in every entry, except where a section below says otherwise. Nothing was run. The rows' sizes were measured with `wc -L` and `cut`: the longest row has 1,189 characters, the longest claim cell 267 and the longest notes cell 696.

## Rows

- R-406, R-682, R-1173: each named a FACTS entry; the `F-N` is cut, and nothing else changes.
- R-407: "(F-171)" is cut, and the sentence is said in words: "The specification is silent on a bare type variable listed."
- R-470: "F-70" and "F-250" are cut. The sentence "No gated test can hold it" now gives its reason, which F-70's claim 4 held: the harness has no form for a program that the specification refuses and the checker accepts. The path `ProjectFortress/src/com/sun/fortress/` is cut from one citation, to keep the notes under 700 characters.
- R-?1 (section 2): the acyclicity check reads a coercion between two instantiations as a cycle (F-47). Its walk pointer is R-513 where the review wrote R-389: R-389's notes give a coercion with its own static parameter to R-513, and `coerce[\S extends T\]` has its own.
- R-?2 (section 3): the checker's other readers of `extends` ignore a conditional parent (F-255).
- R-?3 (section 2): both paths refuse a function's or method's type `where`-clause variable (F-256). The notes say in words that the curator's decision builds only the team's written forms.
- R-?4 (section 5): Appendix I still states R-547's departure, which is fixed (F-171, from F-175).
- R-?5 (section 2): a bare generic singleton stops the checker with an internal error (F-184).
- Status of the new rows: each is `NEGATIVE-VERIFIED` with reproducer `none`. R-?1, R-?3 and R-?5 were measured by probes that are gone; R-?2 and R-?4 are known by reading. Question for the curator: is `NEGATIVE-VERIFIED` right for a row that is known by reading only, as R-1115 and R-501 already are?
- No row is `POSITIVE-VERIFIED` to close.

## The entries

### F-21

- C1: the opening. C2: kept. C3: kept, with "as R-17 holds" replaced by the specification's rule (F-167); R-17 is fixed. C4: kept. C5: kept as a pointer, "P-90 leaves ...", without "still" and "not tried before then".
- From F-421 (chunk natives), claim 4, "`Maybe` has the getter `isNothing`": not taken in. F-21's opening is about the Working Draft's bare `Nothing`, and it would not lead a reader to `isNothing`. Its home is outside this chunk's entries: kept in F-421 for the chunk natives (`repoint.md`).

### F-29

- C1, C2: kept. C3: a pointer to F-171, which states the three allowed cases. C4, C5: kept. C6: bare verdicts with few words. C7: cut, as the map says; R-595's and R-596's notes hold "the repair is the curator's". C8: kept, with the rows written `R-N` and R-487 given its few words.
- From F-270, claim 4 and its walk tests (claim 9's copy): "It reads a listed type's `where`-clause size as any size ...". F-29's opening, walk's load check of closed traits, leads a reader to it.
- From F-62, claim 4 (R-407): not taken in. R-407 is walk's exclusion test, not the load check that F-29's opening names. F-171 already holds walk's overflow on a bare type variable listed, and that sentence now names the `comprises I` idiom, which the checker accepts.

### F-44

- c1: the opening, with the rule's definition. c2: kept, with the method `OverloadingOracle.satisfiesReturnTypeRule`. The probe `ProbeMIEPick` is gone, so the evidence is the review's section 2 (measured). c3: kept, with the section "Instantiated (invariant) generic types" in place of `:125`. c4: a bare verdict; "the review's section 3" is cut, since R-416 holds it. c5 to c8: kept. The gloss "conditions built from a relation over a generator, which `filter` fuses" goes to `concepts.md`.

### F-45

- Claim 1: the opening. Claim 2: the body, with its source. Claims 3 to 6: kept. The detail's short path is given its folder.

### F-46

- Claim 1: the opening. Claim 2: the body's first sentence. Claim 3: kept, the date to the history. Claim 4: kept. Claim 5: kept, tied to R-803. R-803 is the row of the same mutual recursion of `Formula.tImplies` and `primImp` through `TypeAnalyzer.excludes`, reached in the tree's checker by another route. F-46's own case stays: the patents' `comprises T`, measured on the zero probe's copy of the checker. No new row: the tree's checker cannot be measured on that library without the probe's stack (`route-c-experiment.md` section 2b). Claim 6: kept.
- Question for the curator: should R-803's notes name the route-C case as a second route to the same recursion?

### F-47

- Claims 1 to 4: kept; "does not yet run" becomes "does not run". Claim 5: kept, with its evidence corrected. The probe measured walk refusing `AltEmptyCoerce` before R-389's fix, so the entry says that walk applies such a coercion since that fix, by the fix's test, and not as measured on the probe. Claim 6: kept. Claim 7: a bare verdict with the new row R-?1. It is a defect, not a property: no team comment states the rule, and by that code the checker refuses the specification's own example. Claim 8: kept.

### F-48

- Claim 1: the opening. Claims 2 and 3: bare verdicts; the examples, messages and tests are the rows'. Claim 4: kept, with R-402 (fixed) cut. Claim 5: `XXXNatExcludeChecker` kept; the two other tests are their rows' reproducers. Claim 6: the method `TypeAnalyzer.checkP` and its local `cP` replace the line numbers.

### F-62 (takes F-121)

- Claim 1: kept, with the live clause's list from F-121's claim 1. Claim 2: kept. Claim 3: corrected to R-551, the row of the verdict. R-595 and R-596 are the library's breaches, F-29's. Claim 4: see F-29 and F-171.
- From F-121: c1 is the team's spelling, a comment by P-44. c2 is this entry. c3 is removed: F-251 and F-146 hold the opening of `where`-clause variables, and a worker who reads the team's spelling here decides the same without it. c4 is kept as a property of the team's spelling, not a defect: the checker's report is right (`perf-probes/anyintegral-comprises-where/REPORT.md` section 5). c5 is kept, measured by the probe. Its subject is F-65's (the checker's speed and memory); it is placed here as the map gives. c6 is kept: no test, not reachable on `main`, and where the probe's fix lies. c7 is removed: review-queue item 284 holds the question and P-44 the comment's place; "of the commented clauses P-151 builds only `AnyList`'s" stays. c8 keeps the probe's report; `facts-slice-2.md` is provenance and goes to the history.

### F-64

- Claim 1: the opening, with "(R-354, open)" moved to the body as a bare verdict. Claim 2: removed; R-354's claim holds it word for word. Claims 3 to 5: kept.

### F-70

- Claim 1: the opening and body; R-651 (fixed) is cut. Claim 2: a bare verdict; the example is R-470's. Claim 3: kept. Claim 4: moved to R-470's notes, whose subject it is. The harness's lack of a form is the skill's (`tests-writing.md`), and the row now states its reason.

### F-72

- Claim 1: the opening, with the texts and P-44 moved to the body. Claim 2: kept as a pointer to F-64. Claims 3 to 6: kept.
- From F-76, claim 7: the sentence on R-487 now names the mechanism, "reads the closed trait's immediate subtypes only". It adds nothing else.

### F-94 (merged into F-227 once the chunk export lands)

- Claim 1: removed, with the assessor's settlement. `Number` has no `comprises` clause, so the library's array family no longer meets the closed-trait case, and no library bound pairs a closed trait with another conjunct. The decision looked for: a worker who changes the closed-trait expansion would expect a library caller; F-227 now says that none exists. F-151 holds the bound.
- Claim 2: cut, as the map says (the fixed rows' history).
- Claim 3: kept, alone, for the chunk export: "A memo on the trait table keeps the compiled checker's count stage within its 900-second limit (R-688)." Place: kept in F-94 for the chunk export, which writes it into F-65.
- Claims 4 and 5: moved to F-227 (the tests `compiler_tests/OverloadTwoBoundsClosed*`, the report `rung-array-bound/REPORT.md`).

### F-225

- c1: the opening; the condition on the `comprises` clause and `C[\X\] & X` move to the body. c2, c3, c4: kept. c5: kept, short. c6: kept as the few words of R-1094's pointer, "a departure from P-146 and P-157" (second round: the row does not name the decisions). c7: kept, marked "the coordinator's choice" with `rung-self-type/REPORT.md` section 7. c8: kept, marked "the choice of a batch's plan"; "which the curator has not decided" is cut. c9, c10: kept. c11: moved to F-377. c12: a pointer to F-385, which holds it (chunk sizes). c13: gone at the base. c14: kept and checked: `justificationOfRTR.tex`, "Exception for selfless types", lines 627-628, which say "suggests"; `CompilerAlgebra.fsi`; and the message of `655e65d53`, item 3. c15, c16: kept.
- From F-406 (chunk classes), claim 7: "A comprised object's functional method at a narrower return type ... (F-408)". The test is not copied. `FunctionalMethodComprisedObject` does not check it: both of its `num` declarations return `ZZ32`.
- Question for the curator: I did not find the report section that records the choice of reading `self` in a listing `comprises` trait as the meet with the union. The entry marks it as a batch plan's choice, with no section named (see "Second round").

### F-227 (takes F-94's tests and report)

- Claims 1, 2: the opening and the body; the example `K ∩ R[\T\]` moves to the body. Claim 3: kept, with the fixed rows cut. Claim 4: kept. Claims 5 and 6: one sentence with a pointer to F-277 and R-713 as a limit, which the assessor's settlement asked for; claim 5's history is cut. Claims 7, 8: kept.
- Added: "No library call meets this case today, since `Number` has no `comprises` clause (F-151)." It changes a decision: a worker who changes `normConjunct` would otherwise look for a library caller to test.

### F-244 (merged into F-250)

- Claim 1: removed. It is a summary of four entries, and each entry holds its form; the probe's sections go to F-251 as evidence. A worker reads the form's own entry and decides the same.
- Claim 2: F-255. Claim 3: F-251. Claim 4: F-250 and F-256. Claim 5: cut, as the map says; P-151 names the gap. Claim 6: R-752 is in F-251; R-751 goes to F-270, since its example is a size; R-775 (fixed) is cut. Claims 7 and 8: pointers, cut and moved to F-251.

### F-250 (takes F-244)

- Claims 1 to 4: kept; the opening holds claim 1 alone. Claim 5: kept, against the map's cut. F-85 and F-242 cite F-250 for the library edits, and no entry holds `embiggen` typed `BigReduction[\T,T\]`. Moving it is for the chunk inference's judge, with F-85's and F-242's pointers. The pointer to F-85 stays as it stands, as plan.md asks. Claims 6, 7: kept.
- From F-281 (chunk overloading), claim 8: not taken in here, against the map. F-250's opening would not lead a reader to it; it goes to F-251.

### F-251

- Claim 1: the opening. Claim 2: the body, with R-799's departure, which the entry did not say. Claims 3 to 6: kept. Claim 7: its history is cut; its two present facts stay (`||` accepted through the opened type; walk's element types unchanged). Claims 8, 9: kept.
- From F-281, claim 8, with its test `ComprisesWhereFunctionalMethodChecker`, whose header states the claim. From F-244: the probe's sections.

### F-255

- Claim 1: the opening and the body's first sentence. Claims 2 to 6: kept. Claim 7: a bare verdict with the new row R-?2; the rows' mechanism (the overloading checker's `above`) is the row's. Claim 8: kept, with the trait in place of the line numbers. Claim 9: cut, as the map says. Claims 10, 11: kept.

### F-256

- Claims 1, 2: kept. Claim 3: a bare verdict with the new row R-?3. Claims 4, 5: kept. Claim 6: kept. Claim 7: kept, as the condition that limits claim 1 to the compiled path. Claim 8 (R-778): kept beside R-777, as the condition that limits claim 5 to the compiled path (second round). Its home is F-148, walk's `where` entry, which is not one of this run's entries: kept in F-256 until a later pass moves it there. Claim 9: cut, as the map says. Claims 10, 11: kept.

### F-121 (merged into F-62)

See F-62. Live citations: `PLAN.md:510` and `review-queue.md:318`, `:321` (`repoint.md`).

### F-270

- c1, c2, c3: kept. c4: moved to F-29 with its walk tests; a pointer "Walk's own reading of such a size is F-29's" stays, since a worker on the opening needs walk's half. c5: kept, with "4a" beside its meaning. PLAN.md:216 and review-queue items 415 and 455 use the name. "Fork 3" and "Q13.3" are cut. c6, c7: bare verdicts. c8: kept. c9: `NatOpenChecker` stays; the walk tests go to F-29. c10: kept, as sections 1 and 12. "Fork 3, way 4a, under Q13.3" is a lead inside section 1, not a heading.
- From F-244: R-751, "The checker also opens such a trait as a function type's result, once for all results (R-751)." R-751 is named by no other entry.

### F-377 (takes F-225's claim 11)

- c1, c2: kept. c3: kept, with the fixed rows cut. c4 to c8: kept. c9: kept, with R-1173 scoped to the size case ("of a size or of a type (R-1173, for the size)"), from `TypeAnalyzer.opensSizes` and the report's condition 3. c10, c11: kept. c12: kept; "The curator has decided neither" is cut, and the two casts are marked as the planner's and a worker's choice. c13, c14: kept.
- From F-225: claim 11, "A default body that returns `self` at the self-type parameter runs also where the parameter is an object type ...". F-377's opening, casts of `self`, leads a reader to it. Claim 12 goes to F-385, against the map.
- From F-76, claim 6 (R-559): placed in F-386, against the map. F-377's opening would not lead a reader to it; F-386's opening names a value of an intersection type compiled.

### F-386

- Claims 1, 3 to 9: kept. Claim 2: "(P-60)" and "its candidates' return types" read wider than the rule, so they become a pointer to F-408.
- From F-76, claim 6: "A generic declaration instantiated at an intersection type dies as it loads (R-559)."

### F-167

- Claims 1 to 7: kept; claim 2 moves from the opening to the body. Claims 8, 9: bare verdicts; "does not yet refuse" becomes "does not refuse". Claim 10: kept.

### F-171 (takes F-175)

- Claims 1 to 5: kept. Claim 6: kept as a limit of the text, not a row; the specification is silent. Claim 7: kept, and it now names the `comprises I` idiom from F-62's claim 4. Claims 8 to 10: kept. Claim 11: now "ill-formed as written (F-62)", since F-121 merges and F-62 holds the settled reading. Claim 12: kept, with the section in place of the line numbers.
- From F-175: c1, c2 in the sentence "The specification reads a `comprises` clause at the level of values ...". c3, c4: one sentence; c4's condition is a pointer to F-408, since "where its declarations have no static parameters" was narrower than the text. c5: the list of departures (R-487). c6: the list (R-546). c7: against the map's cut, a bare verdict with the new row R-?4. The sentence of Appendix I is still in the tree, and a reader of the departures would otherwise take R-547 as standing. c8: the detail, with the subsections' names.
- Live citation of F-175: `sources.md:793` (`repoint.md`).

### F-184

- Claim 1: the opening (both paths) and its second half, the expected type, in the body with its route (`Misc.scala`, the `SVarRef` case). It is kept as a limit, not a row: the specification names no such inference, and the team's TODO marks the case unbuilt. Claim 2: a bare verdict with the new row R-?5 for the internal error; the ill-formed type stays. Claim 3: kept, as part of the limit. Claims 4 to 6: kept.
- Added: "No passage of the specification infers a generic singleton's static arguments ...". It changes a decision: whether a worker files the refusal as a defect.

## Second round, from `check.md` and `cold-read.md`

Each point of `check.md` is fixed as it proposes, except where this list says otherwise. The 24 lines now hold 36,762 characters.

- F-21: "neither path binds such a variable there, and the specification now bars one".
- F-29: R-487's test described as it is (a program's type below the library's `Integral`); the rows' repairs said to be the curator's.
- F-45: the hole's sentence follows its source (`patents-forest-rule.md`, "In Naden's terms").
- F-46: the pointer to F-45 for the hole is back (coverage). The R-803 clause no longer says that the tree's checker overflows on a known program. "The zero probe's stack" and "the reduction markers" are spelled out.
- F-47: walk's coercion is inferred from R-389's scope, with what its test covers.
- F-62: "both" named (the message and the memory); "the lifter" named (`CoercionLifter`, past R-831's refusal).
- F-64: R-354 moved to the listed type's refusal.
- F-72: R-487's mechanism given as the row gives it (the extenders known in the closed trait's unit).
- F-225: claim 6 kept (coverage), "So" cut; the `Containment` sentence reworded.
- F-227: the added sentence narrowed to what the search found (no bound in the library).
- F-250: "joins" replaced by "is added to", since the skill uses "join" for the least common supertype.
- F-251: the probe's sections narrowed to B.1 and B.6; `selfComprised` reworded from its test; "whereas"; "under walk `AnyList`'s element types". The check proposed "(R-799, contested)"; I kept "(R-799)", since `resort.md` asks a pointer to carry its subject, not its status.
- F-255: the two kinds of reader of `extends` named.
- F-256: "still" cut (rule); R-778 kept (coverage).
- F-270: "So" cut; P-85's third question named; R-751 written as the defect that it is.
- F-377: the two choices given their pointers (rule); "`Ratio`'s declarations".
- F-167: the counterexample named.
- F-171: "stands between two closed traits" glossed from Appendix I; R-547's stale sentence said plainly.
- F-184: the specification's limit cited from the passage that states it (`basic/inference.tex`, its closing list).
- R-1173: the cut "rank 2 and a `ZZ32` size alike" is restored; the notes are within 700 characters without the cut.
- R-?1: its source cited as Idea 2, item 4.
- `concepts.md`: six terms added.
- Not changed: F-70, F-94, F-386 and the merged entries passed.

Questions that remain:

- F-21: P-90 calls the bare `Nothing` future work that waits for `where` clauses which bind a type variable in an `extends` clause, but P-97, as F-167 states it, bars such clauses. The two decisions disagree in the record; the entry states both.
- F-225: claim 8's mark, "the choice of a batch's plan", still has no pointer. `git log -S 'met with the union'` on FACTS goes back to the clarity pass of 2026-10-22 (`0ae072be7`), past which a bounded search did not reach.

## Notes for the coordinator

- P-44 says that walk refuses the library at load with the team's clause (R-804). R-804 is fixed (`c41c3d2b0`), as review-queue item 284 says. The sentence looks false today. P-44 is not this chunk's to write.
- F-85 and F-242 cite F-250 for the identity fallbacks' `cast` and the typed `embiggen`. F-250 keeps that sentence; the chunk inference's judge may move it.
