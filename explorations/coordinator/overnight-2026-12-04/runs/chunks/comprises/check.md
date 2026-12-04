<!-- The checker's report on the re-sort's chunk "comprises" (27 entries of FACTS), night of 2026-12-04, at main 54cd5a759 (FACTS and the ledger unchanged since the writer's base 832988d7c): fidelity, comprehension, coverage, rule and what the text adds, for each entry, each with its class and its proposed fix. Nothing run but reads and greps. -->

# Check of the chunk "comprises"

Sources read: `proposals.md`, `proposals.apply` (its lines equal `clean.txt`), `proposals.rewrite`, `proposals.add`, `repoint.md`, `concepts.md`, `assessment.md`, `plan.md` and `cold-read.md` in this folder; each entry at the base (`explorations/coordinator/FACTS.md`); the rows that the entries name; the report sections, code and tests named below. Rules: `tools/record-clarity/check.md` and `resort.md`, "The checker's part".

## Verdicts

| Entry | Verdict |
|---|---|
| F-21 | wording; a question for the coordinator (P-90 against P-97) |
| F-29 | wording (2) |
| F-44 | concept lacked (2) |
| F-45 | wording; concept lacked |
| F-46 | coverage; wording (fidelity of the R-803 clause); wording (handles) |
| F-47 | uncertain fidelity (settled: wording); concept lacked |
| F-48 | concept lacked |
| F-62 | wording (2) |
| F-64 | wording; concept lacked |
| F-70 | pass |
| F-72 | wording |
| F-94 | pass |
| F-225 | coverage; wording (2); uncertain fidelity (unsettled); concept lacked |
| F-227 | wording |
| F-244 | pass (merged into F-250) |
| F-250 | wording |
| F-251 | wording (4) |
| F-255 | wording |
| F-256 | coverage; rule |
| F-121 | pass (merged into F-62) |
| F-270 | wording (3) |
| F-377 | rule; concept lacked |
| F-386 | pass |
| F-167 | wording |
| F-171 | wording (2) |
| F-175 | pass (merged into F-171) |
| F-184 | uncertain fidelity (settled: wording) |
| Rows | R-1173: rule. R-406, R-407, R-470, R-682 and R-?1 to R-?5: pass. |

Failures of class rule, owed to the fix round: F-256 ("still"), F-377 (two choices without their pointers), R-1173 (a cut that no room needed).

## Points across the chunk (the cold reader's recurring points)

- **`R-?1` to `R-?5`.** Labels of new rows, which the coordinator numbers when he applies `proposals.add` (`resort.md`, "The writer's files"). The cold reader got `clean.txt` with the labels in place. Not a failure of the entries.
- **`XXX` compile tests that gate a right refusal** (F-48 `XXXNatExcludeChecker`, F-64 `XXX3q` and `XXX10p`, F-250, F-251, F-255, F-256). Concept lacked, the skill's own: `tests-writing.md` defines an `XXX` test as "Gated expected failure. It asserts the answer that the specification gives, and fails today" (line 12-13), yet tells a worker to gate "a refusal at compile time" with "one `XXX` compile test" (line 107). Define it in `tests-writing.md`'s definition: an `XXX` compile test with `compile_err_contains` also gates a refusal that is right, the compile "failing" as named. The cold reader read these tests right only by the harness rule (line 77).
- **Whose choices bind** (F-225 "the coordinator's choice", "the choice of a batch's plan"; F-377 "the planner's choice", "a worker's choice beyond the plan"). Concept lacked: what a later worker does with a choice that the record marks as a worker's, the coordinator's or a plan's, beside the curator's decisions. Define it for every worker in the `fortress-repo` core or `records.md`, beside `exploring.md`, "The choices that are yours". `resort.md` asks for the mark ("A worker's choice is marked by a few words and its pointer"), so the mark is right; the reader lacks its meaning.
- **"It builds P-N"** (F-62, F-72, F-167, F-171, F-225). Concept lacked: `resort.md`'s form for "carries out the curator's decision P-N". Define it in `records.md`, where the record's forms are read.
- **Record paths without a root** (`reviews/...`, `compile-ladder/...`, `perf-probes/...`). Concept lacked: a record path is under `explorations/`. Define it in `records.md`. The cold reader resolved it by the skill's `doc:` queries.

## Coverage

Every claim of `plan.md` was found where `proposals.md` says, except these.

- **F-225, claim 6, removed** ("That reading of a dotted method departs from P-146 and P-157, which keep the plain signatures for the Return Type Rule (R-1094)"). `proposals.md` says "R-1094's claim and notes hold the departure from P-146 and P-157". They do not: the row (`explorations/fortress-gap-ledger.md`, row 1094) names neither P-146 nor P-157 and says nothing of a departure. The decision that the claim changes: whether a worker who meets the refusal of a narrower dotted return keeps it as the rule or treats it as a defect against the curator's decisions. The cold reader shows the loss: "Consequence: ... Expect narrower dotted-method returns below a self-typed trait to be refused", read as the rule, and "I cannot see why ... So that check refuses". The orientation's regression key, case 38 (`tools/orientation/regression/key.md:605-612`), is about this very trap. Fix: keep the bare verdict with its few words: "... in the Return Type check of a dotted method redeclared below the trait, a departure from P-146 and P-157 (R-1094). That check refuses an object's dotted method ...", with "So" cut.
- **F-46, claim 1's pointer to F-45, lost.** `proposals.apply`'s note says "the opening's second claim and its pointer to F-45 moved to the body"; the new line names F-136 alone (checked by grep). The opening keeps "the specialisation hole", which only F-45 defines (`concepts.md`: "Defined in F-45; F-46 uses it"), so the opening holds "a term that only a pointer defines" with the pointer gone (`resort.md`, "The shape of an entry"). Fix: add to the body "The hole is F-45's: a specialisation that runs for a value at a narrower level of the chain and returns a type that its caller does not expect."
- **F-256, claim 8 (R-778), removed.** The map keeps it. `proposals.md` removes it to its row, since it is walk's subject and F-148 is not this run's to write. But it is a condition of the same kind as claim 7 (R-777), which the writer keeps as "the condition that limits claim 1 to the compiled path": R-778 limits claim 5 (a `comprises` clause's type `where`-clause variable bounded where it is opened) to the compiled path, since under walk that variable captures a same-named static parameter in another declaration's bound (row 778, `tests/XXXWhereVariableScopeWalk.fss`). No other entry and no skill file names R-778 now (`git grep R-778 .claude`: only `sources.md`, a provenance list). The decision: a worker who writes a walk test of such a clause, or who reads F-256 to learn where walk departs. By `resort.md`, "Entries outside the chunk", a claim whose home is an entry that this run does not write stays in its giver with its home named. Fix: keep "Under walk, a `comprises` clause's `where`-clause variable captures a same-named static parameter in another declaration's bound (R-778)" beside the sentence on R-777, and name F-148 in `proposals.md` as its home for a later pass.

Removals checked by the test, each passed: F-29 claim 7 (see F-29: a wording fix gives the rows their few words); F-44's gloss (`concepts.md`); F-46's date; F-64 claim 2 (row 354's claim holds it); F-70 claim 4 (now in R-470's notes); F-94 claims 1 and 2; F-121 claims 3 and 7 (review-queue item 284 holds the question, "Default: it stays a comment"); F-225 claim 13 (gone at the base); F-227 claim 5; F-244 claims 1, 5 and 7; F-251 claim 7's history; F-255 claim 9; F-256 claim 9; F-270's handles "fork 3" and "Q13.3". Live citations: `PLAN.md:510`, `review-queue.md:318`, `:321` (F-121) and `sources.md:793` (F-175) are in `repoint.md`, each right. No live file cites F-94 or F-244. The orientation key's lines that cite F-225 for the returned `self` (`key.md:478`, `:492`) cite F-377 too, so they need no repoint.

## Rule

- **Openings.** Each new opening is one claim, with no example, limit, defect or mark, except F-94's "(R-688)", which `plan.md`, "Receivers", asks to keep as the giver's words until the chunk export lands. F-46's opening term: see Coverage.
- **F-256, a state word.** "Walk still runs a dotted call that breaks a method's condition (R-777)." Fix: "Walk runs a dotted call ...". The writer cut "still" and "yet" elsewhere (F-21, F-47, F-167).
- **F-377, two choices without their pointers.** "the planner's choice" and "a worker's choice beyond the plan" carry no pointer (`resort.md`: "marked by a few words and its pointer"). Found: the first is `compile-ladder/rung-comprises-cast/REPORT.md`, "Points to report reached", point 8 ("The reserved point, a cast at a place that verifies today: reached, at a declared trait type"); the second is `compile-ladder/rung-self-arm-closure/REPORT.md`, section 8, point 4 ("the arm gains a `checkcast` also where the conditional stands at the trait's type and the verifier needs none"). Fix: "..., the planner's choice (`rung-comprises-cast/REPORT.md`, "Points to report reached", point 8); ..., a worker's choice beyond the plan (`rung-self-arm-closure/REPORT.md` section 8, point 4)."
- **R-1173, a cut that no room needed.** `proposals.md`: "R-1173's notes were over 700 characters, so 'rank 2 and a `ZZ32` size alike' is cut from them." Measured with `wc -c` on the base's line: the notes cell is 656 bytes and the row 1,191. Cutting "F-270" alone gives about 649, under 700. Fix: keep "(one library; rank 2 and a `ZZ32` size alike)"; the row is then about 1,187 bytes and its notes about 652.
- **The other rewritten rows.** R-406, R-407, R-470, R-682: each cut only its `F-N` (R-407 its sentence said in words; R-470 its reason from F-70's claim 4 and a path prefix), each under 1,200 bytes with notes under 700 (R-406 1,176/628; R-407 1,022/694; R-470 1,189/683; R-682 1,159/674; R-1173 1,152/617 as proposed). No `F-N` or `P-N` remains in `proposals.rewrite` or `proposals.add`.
- **The new rows**, each read against its source:
  - R-?1: `TypeHierarchyChecker.checkAcyclicity` adds a coercion's parameter by `STraitType`'s name alone (read in the code); the review's "Two further candidate ledger rows" and its item "A generic coercion between instantiations" (`reviews/spec-refused-examples.md`, under "Idea 2"). Its walk pointer is R-513, where the review wrote R-389: right today, since R-389's notes say "one with its own static parameter is R-513", and `coerce[\S extends T\]` has its own. `proposals.md` should say so, as `resort.md` asks of a corrected sentence. The cited place "A generic coercion between instantiations" is a numbered item, not a heading.
  - R-?2: matches the report's section 10, both groups of readers. R-?3: matches `SKEPTIC.md:165` and `Library/SkipList.fss:103-106`; class "implementation gap (checker)" has R-831's precedent for a refusal of both paths' front end. R-?4: the sentence is `changes.tex:3785-3787`, in "The Meet Rule for traits with comprises clauses" (the assessor named the wrong subsection; the row is right); R-547 is fixed. R-?5: matches `compiler-probes/maybe-inference/inference.md` (rows 2 and 2b, the span at lines 31-33) and the TODO at `Misc.scala:659`.
  - Sizes: 1,017, 721, 998, 949 and 961 bytes; notes 605, 323, 581, 573 and 575. The writer's question on `NEGATIVE-VERIFIED` for a row known by reading (R-?2, R-?4) stands for the coordinator.
- **Moves against the map**, each checked against the owner's opening: F-421's claim 4 kept in F-421 (F-21's opening does not lead to `isNothing`; F-421's own opening names it); F-62's claim 4 to F-171's sentence on a bare type variable; F-225's claim 12 to a pointer to F-385; F-76's claim 6 (R-559) to F-386 (a condition of "a generic method compile[s] too": R-559's first route is a type argument fixed at an intersection); F-281's claim 8 to F-251; F-250's claim 5 kept (F-85 and F-242 cite it). Each passes.

## What the text adds

Lengths in characters (Python `len`), old at the base and new as proposed: 39,162 over 27 entries become 35,150 over 24 lines.

| Entry | Old | New | Opening old | Opening new |
|---|---|---|---|---|
| F-21 | 1,047 | 952 | 189 | 104 |
| F-29 | 1,544 | 1,381 | 168 | 168 |
| F-44 | 1,788 | 1,762 | 125 | 139 |
| F-45 | 1,591 | 1,539 | 226 | 117 |
| F-46 | 1,445 | 1,619 | 205 | 157 |
| F-47 | 1,542 | 1,641 | 182 | 68 |
| F-48 | 959 | 620 | 101 | 101 |
| F-62 | 556 | 1,729 | 147 | 147 |
| F-64 | 846 | 735 | 185 | 143 |
| F-70 | 896 | 630 | 158 | 108 |
| F-72 | 786 | 809 | 318 | 193 |
| F-94 | 683 | 184 | 151 | 103 |
| F-225 | 2,958 | 2,707 | 487 | 153 |
| F-227 | 1,537 | 1,378 | 413 | 221 |
| F-244 | 1,202 | merged | 354 | |
| F-250 | 1,291 | 1,252 | 291 | 117 |
| F-251 | 1,463 | 1,684 | 187 | 112 |
| F-255 | 2,513 | 2,089 | 252 | 73 |
| F-256 | 2,402 | 2,136 | 82 | 82 |
| F-121 | 1,868 | merged | 165 | |
| F-270 | 1,735 | 1,466 | 201 | 201 |
| F-377 | 3,117 | 3,235 | 105 | 105 |
| F-386 | 1,429 | 1,498 | 183 | 183 |
| F-167 | 1,144 | 1,043 | 186 | 116 |
| F-171 | 1,178 | 2,153 | 135 | 135 |
| F-175 | 1,109 | merged | 85 | |
| F-184 | 533 | 908 | 153 | 77 |

Sentences that the new text adds, each with its reason and the decision it changes:

- F-29: walk's reading of a `where`-clause size (claim in, from F-270). F-46: "Going back ..." (the opening's second claim); the R-803 clause (a row for a defect that named none; see F-46 for its wording). F-47: R-389's evidence corrected (a check's finding). F-62: F-121's sentences (merge). F-72: "This is the reading of the team's 2012 texts" (out of the opening); the mechanism of R-487 (claim in, from F-76; see F-72). F-225: F-406's claim 7 (claim in); the pointers to F-377 and F-385 (claims 11 and 12 left). F-251: `selfComprised` (claim in, from F-281); R-799's departure (a false-today fix: a worker on `List` would look for `addLeft` there by P-151). F-270: R-751 (claim in, from F-244); "Walk's own reading of such a size is F-29's" (a condition: R-682's sentence turns on walk's reading). F-377: the returned `self` at an object type (claim in, from F-225). F-386: R-559 (claim in, from F-76). F-171: F-175's sentences (merge). F-184: "Measured by probes" (the shape's evidence kind).
- F-227: "No library call meets this case today, since `Number` has no `comprises` clause (F-151)." Decision: a worker who changes `normConjunct` would look for a library caller. It stays, narrowed (see F-227).
- F-184: "No passage of the specification infers a generic singleton's static arguments ...". Decision: whether a worker files the refusal as a defect. It stays, with a better source (see F-184).

Each added sentence passes the test. None is class rule.

## The entries

### F-21: wording; a question for the coordinator

- Fidelity. Claim 3, "a `where` clause on an object binds no type variable of its `extends` clause, as R-17 holds for a trait", becomes "the specification bars a `where`-clause variable from an `extends` clause's static arguments (F-167)". Supported: R-17's notes, "the revised specification forbids a where-clause variable as a static argument in an extends clause ... both paths refuse it, T is undefined, as the text now requires", and F-167. The cited section "Convenience Types" holds the declaration (`Specification-1.0-frozen/basic-lib/convenience.tex:31`, `:40`, `:49`). "not tried before then" is cut beside P-90, which holds it ("it is not tried before then"); the pointer carries it.
- Comprehension. The cold reader could not tell what the future work would be, since the entry now says that the specification bars such clauses and that instantiation exclusion refuses the form anyway, beside "P-90 leaves the bare `Nothing` to future work that waits for such `where` clauses". The old line read the refusal as what neither path implements, which agrees with P-90 ("it needs a `where` clause that binds a type variable in an `extends` clause, which neither path implements"); the new line reads it as the text's rule, which agrees with P-97 and F-167. The two decisions disagree in the record, and the rewrite puts them side by side.
- Class: wording, and a question. Wording: "Without that clause, both report `T is undefined` at the `T` of the `extends` clause: neither path binds such a variable there, and the specification now bars one from an `extends` clause's static arguments (F-167)." Question for the coordinator, not this entry's to settle: P-90's "future work that waits for such `where` clauses" against P-97's rule as F-167 states it.

### F-29: wording (2)

- Fidelity passes. Claim 3 is a pointer to F-171, whose two exceptions equal the old three cases. Claim 4 of F-270 and its walk tests came in (`rung-size-expressions/REPORT.md` section 1, line 30: "the same one at each of its places"). Claim 7 cut by the map.
- Comprehension, two failures.
  - "R-487 (an extender in another component)" contradicts, for the cold reader, "reads every trait and object of every component ... as a possible extender". The test is `tests/XXXComprisesGenericChildAcrossComponents.fss`: the program's `MyIntegral` extends the library's `Integral`, a generic subtrait of the library's closed `AnyIntegral`; walk loads it because the closed trait is outside the main component (row 487's notes: "The test is walk's half (R-551)"). The old words, "a type of another component below a generic subtrait of a closed trait", were closer; the new ones drop the subtrait. Wording: "the `XXX` tests of R-487 (a program's type below the library's generic subtrait `Integral` of the closed `AnyIntegral`, R-551's case under walk), R-551, R-597 and R-598".
  - The cold reader concluded "The library's clauses are deliberately not read". Row 551 is an implementation gap; the cut claim 7 ("Their repairs come before that check and are the curator's") told the reader why R-551 is not simply fixed. Rows 595 and 596 hold it in their notes, but the entry cites them bare. Wording, the few words of the pointers: "... directly (R-596); each row's repair, the curator's, comes before such a check."
- Minor, inherited: "the same at each of its places" read two ways; the report means one unknown size wherever the variable occurs.

### F-44: concept lacked (2)

- Fidelity passes. `OverloadingOracle.satisfiesReturnTypeRule` is at `:77`; "Instantiated (invariant) generic types" is the subsection that holds the old `:125` (`Papers/Implementation/TypeMapping.tex:114`); `reviews/multiple-instantiation-exclusion.md` section 2 holds the measurement. The opening's second half, the library meeting the rule, stands in the body.
- Comprehension. "relational predicate", `ANDCOND`, `andRelCond`: concept lacked; F-93 uses the term too, so it is not this entry's alone. Define it in the library part, as `concepts.md` says. "The distance": concept lacked; define it in the gate part, as `concepts.md` says. "So under walk": the compiled path runs its own library until the switch-over; inherited, no fix needed.

### F-45: wording; concept lacked

- Fidelity passes; the opening's second claim moved to the body with its source.
- Comprehension. The hole's sentence, "a specialised declaration ... runs for a value at a narrower level of the chain ... and returns a type that a caller typed at that narrower level does not expect", could not be placed. The source (`reviews/mie-probes/patents-forest-rule.md`, "In Naden's terms"): the specialisation `f(x: Eq[\Mid\]): Mid` runs for a `Narrow`, and "A caller the checker types at `X = Narrow` is promised a `Narrow` and gets `M`". Wording, inherited: "a specialised declaration at one level of the chain, more specific than the generic one, also runs for a value at a narrower level, and returns its own level's type where a caller that the checker types at the narrower level expects that narrower type." Route A and route C: concept lacked, for the short orientation (`concepts.md`).

### F-46: coverage; wording (2)

- Coverage: the pointer to F-45 (above).
- Fidelity. "in the mutual recursion of `Formula.tImplies` and `primImp` through `TypeAnalyzer.excludes`, which the tree shares and which R-803 reaches in the tree's checker by another route". Row 803 reaches it under a shadow, "`shadow.py bounds keepvar`, typecheck of the probe's `VecPairsLeft`", and says "No plain-checker program is known to reach it" (status `NEGATIVE-BOUNDED`). The new clause lets a reader conclude that the tree's checker overflows on a known program. Class wording: "..., which the tree's code shares: R-803 holds the same recursion, met under another probe's shadow; no program is known to reach it on the tree's checker."
- Comprehension, inherited handles: "the zero probe's stack" and "a library copy without the reduction markers". Wording, this entry's alone: "run through a probe's patched checker on a library copy without the `DistributesOver` markers of `SumReduction` and `ProdReduction`" (`route-c-experiment.md`, "The library copies"). "by another route" beside route C reads two ways; the fix above drops it.

### F-47: uncertain fidelity, settled as wording; concept lacked

- Fidelity. Claim 5's evidence: "walk applies such a coercion since the fix of R-389, by that fix's test `tests/CoercionGenericTraitRungC.fss`, not measured on the probe". The probe's coercion is a marker's, `coerce(_: SEmptyMark)` in `SList[\T\]` (`reviews/spec-refused-examples.md`, Idea 1, item 2); the test coerces from `NarrowG[\T\]`, a generic argument. Row 389's fix covers "a coercion whose static parameters are the trait's own", which takes in both shapes, so the claim holds by the fix's scope and is inferred for the marker. No walk test of a marker's coercion in a generic trait was found (grep of `tests/*.fss`). Wording: "walk applies such a coercion since the fix of R-389, inferred from that fix's scope; its test `tests/CoercionGenericTraitRungC.fss` coerces from a generic `NarrowG[\T\]`, and the probe ran before the fix."
- Claim 7 to R-?1: right (see Rule).
- Comprehension. "the 2012 `covariant` keyword": concept lacked. The core says generics are invariant, with no `+T` or `-T`; add there that the team's 2012 `covariant` modifier passes the compiled checker and dies at run time (R-404; P-97 names it). `AltEmptyCoerce` and `SList[\T\]` are the note's probe programs; minor wording, inherited.

### F-48: concept lacked

- Fidelity passes. `TypeAnalyzer.checkP`'s `cP`, with its TODO, is the code. R-406 and R-414 are bare verdicts; R-402 cut, its property gated by `compiler_tests/XXXNatExcludeChecker` (`compile_err_contains=Types Vec[\\3\\] and Vec[\\4\\] exclude each other.`).
- Comprehension: the `XXX` test of a right refusal (the points across the chunk).

### F-62: wording (2)

- Fidelity. F-121's claims stand in F-62 (claims 1, 2, 4, 5, 6 and 8); claim 3 to F-251 and F-146; claim 7 to review-queue item 284. Claim 3 of F-62 now cites R-551, its row. "the checker says so rightly" rests on the probe's "Finding: the team's literal spelling is ill-formed" (`perf-probes/anyintegral-comprises-where/REPORT.md` section 5) and on the specification's `where` clause, which gives `I` no bound; it holds. Claim 5 (memory) keeps F-65's subject, as the map gives and `proposals.md` says.
- Comprehension, two failures.
  - "A probe measured both": the reader could not tell both of what. Wording: "A probe measured the message and the memory; no test checks either, since neither clause is live on `main`".
  - "the probe's fix of the lifter": "lifter" is undefined. Wording: "the probe's fix past R-831's refusal, in `CoercionLifter`, and its clause are at the end of its report" (the report's D1 names `CoercionLifter.makeLiftedCoercion`).

### F-64: wording; concept lacked

- Fidelity. Claim 2 cut: row 354's claim holds it.
- Comprehension. The new body puts R-354 on the sentence "The refusal runs only when the checker checks an api, so a component's types may extend such a trait (R-354)", and the cold reader attached the row to the component case. The row is the refusal of a listed type in an api. Wording: "The refusal of a listed type is a defect (R-354). The refusal runs only when the checker checks an api, so a component's types may extend such a trait." What `...` means in a `comprises` clause: concept lacked, a language concept; define it in the core's "Traits and objects" bullet (an api's clause may end with `...`, and the component may add further listed types).

### F-70: pass

Claim 4 moved to R-470's notes, which now give its reason. The cold reader's answers match the source.

### F-72: wording

- Fidelity. "The check reads the closed trait's immediate subtypes only, so a type in another compilation unit below a generic subtrait escapes it" is F-76's claim 7 and row 487's claim.
- Comprehension. The reader set "reads the closed trait's immediate subtypes only" against the opening's "types that immediately extend the subtrait", two levels down, and could not tell how a deeper chain is judged. Row 487's notes give the mechanism that agrees with the opening: "`everyKnownSubtypeListed` ... sees only the extenders known at the closed trait's unit". Wording: "The check sees only the extenders known in the closed trait's own compilation unit, so a type in another unit below a generic subtrait escapes it, the hole that P-44 leaves (R-487)."

### F-94: pass

The line keeps claim 3 alone, in the giver's words, as `plan.md`, "Receivers", asks; claims 4 and 5 are in F-227; claim 1 removed (false today: `trait Number extends { AnyAdditiveGroup, AnyMultiplicativeRing }`, `Library/FortressLibrary.fsi:291`), claim 2 cut. The cold reader's questions (whose 900-second limit; what the memo memoises; no test) are F-65's to answer when the chunk export takes the claim.

### F-225: coverage; wording (2); uncertain fidelity; concept lacked

- Coverage: claim 6 (above).
- Fidelity. Claim 14: the section "Exception for selfless types" is right (`justificationOfRTR.tex:568` opens it; the hedge "suggests" is at `:627`); the assessor's "Covariant multiple instantiation exclusion" was wrong. F-406's claim 7 came in, with F-408's pointer; F-408's test list holds `ComprisesFunctionalMethodNarrowedReturn`, whose name fits the claim, if the fix round wants a test beside it.
- Uncertain fidelity, unsettled: claim 8's mark "the choice of a batch's plan" has no pointer, as `proposals.md` asks. Searched: F-225's history, `CLIMB-BATCH-7.md`, `CLIMB-BATCH-36.md:805` (the signatures, not the bodies' union), `rung-self-type*/REPORT.md`. The source that would settle it: the batch plan whose item first set the bodies' reading in a listing `comprises` trait, by `git log -S 'met with the union' -- explorations/coordinator/FACTS.md`.
- Comprehension, two wording failures besides claim 6's.
  - "It also takes a parameter bounded by a self-typed trait that the trait extends at that parameter": "takes" and "the trait" read two ways. Wording: "It also accepts, as an extender of a self-typed trait, a trait whose own parameter is bounded by that trait and which extends it at that parameter, as the team's `Containment` mixins do, the coordinator's choice (...)".
  - "So that check refuses ...": the causal "So" has no visible cause once claim 6 is gone; the Coverage fix removes it.
- Concept lacked: whose choices bind (the points across the chunk).

### F-227: wording

- Fidelity. Claims 5 and 6 are one sentence with F-277 and R-713 as a limit, as the assessor's settlement asks; F-94's tests and report came in. The added sentence "No library call meets this case today, since `Number` has no `comprises` clause (F-151)" says more than its evidence: the assessor searched the library's static-parameter bounds for a closed trait beside another conjunct and found none, but an intersection also arises at a typecase binder or a call typed by an intersection (F-386). Wording, narrowed to the search: "No bound in the library pairs a closed trait with another conjunct now that `Number` has no `comprises` clause (F-151), so the array family no longer meets this case (read)."
- Comprehension, inherited: "Below a union" (read: where the supertype is a union) and the shape of R-712's program; the row holds the program, so "(R-712 gives the program)" would serve.

### F-244: pass (merged into F-250)

Each claim placed: 1 removed (a summary; the decision named), 2 in F-255, 3 in F-251, 4 in F-250 and F-256, 5 cut (P-151 names the gap), 6 R-752 in F-251 and R-751 in F-270 (R-775 fixed), 7 cut, 8 to F-251. See F-251 for which of the probe's sections it should cite.

### F-250: wording

- Fidelity passes. Claim 5 kept against the map, as F-85 and F-242 cite it; its pointer to F-85 for the `cast` fallbacks is wrong at the base (F-243 states them), and `plan.md`, "From the pilot's first run", keeps it for the applier.
- Comprehension. "A constraint on the declaration's own static parameter joins that parameter's bound": the skill uses "join" for the least common supertype (`SKILL.md`, "Static parameters"), the opposite reading, and the cold reader flagged it. The base said "adds a constraint ... to that parameter's bound". Wording: "is added to that parameter's bound in the declaration's arrow".

### F-251: wording (4)

- Fidelity. R-799 (`CONTESTED`) added as the false-today fix; `selfComprised` from F-281 with its test, whose header states the claim. The evidence pointer "the probe that tested the opened type, `perf-probes/where-clauses/REPORT.md` B.1 to B.3 and B.6" describes B.2 ("A `where` constraint read as a bound") and B.3 ("Conditional extension") wrongly: they are F-250's and F-255's forms. Wording: "B.1 and B.6".
- Comprehension.
  - "Its `addLeft` and `addRight` stay in `AnyList`, where P-151 moves them into `List` (R-799)": "where" reads as a place. Wording: "..., whereas P-151 moves them into `List` (R-799, contested)".
  - "Outside its trait, a self type whose `comprises` clause lists types ...": the reader could not place a self type outside its trait. The test's header: "A functional method of a trait whose comprises clause lists a type at a type where-clause variable is read outside the trait ... as a method of the trait itself". Wording: "Outside its trait, a functional method of such a trait is read as a method of the trait type (`TypeAnalyzer.selfComprised`), so `AnyList`'s `||` is checked."
  - "its element types did not change": "its" reads as the variable's. Wording: "and under walk `AnyList`'s element types did not change with the clause (`tests/AnyListElementTypeWalk`)".

### F-255: wording

- Fidelity. Claim 7 is a bare verdict with R-?2, which holds the mechanism (the report's section 10).
- Comprehension. The reader found the two examples contradictory: `ancestors` sees the parent at no instance, `excludesClause` at every instance, and both "ignore the condition". The base explained it by the two kinds of reader, which the rewrite dropped. Wording: "The checker's other readers of the `extends` clause ignore the condition, though none moved a result on the library (R-?2): those that go through the type's parents, as `TypeAnalyzer.ancestors`, see a conditional parent at no instance; those that read the clause itself, as the inherited `excludes` clauses (`TypeAnalyzer.excludesClause`), see it at every instance."

### F-256: coverage; rule

- Coverage: claim 8 (above). Rule: "still" (above).
- Fidelity otherwise passes: claim 3 to R-?3, its source `SKEPTIC.md:165` ("Both paths refuse a function's or a method's type `where`-clause variable at name binding ... 'E is undefined.'"). The cold reader's answers match.

### F-121: pass (merged into F-62)

See F-62 and Coverage. The merge note in `proposals.apply` names where each claim went.

### F-270: wording (3)

- Fidelity. "An opened size is not known to differ from any size. So the checker reads such a size as fixed for that call, not as unknown": the new "So" makes the fixed reading follow from "not known to differ", which the source does not say; it follows from the fresh name for each call (`rung-size-expressions/REPORT.md` section 1: `openWhereSizes` "replaces each variable by a fresh name"; decision 5 is the "not known to differ"). Wording: "The checker so reads such a size as fixed for that call, not as unknown: the array design's way "4a" ..." placed after the opening's fresh name, or "This is the array design's way "4a" ...".
- R-751 came in as "The checker also opens such a trait as a function type's result, once for all results (R-751)". The row is a defect (it "accepts `apply2(g)` ... for a `g(i: ZZ32): NatParamT` of two sizes"); the sentence reads as a property, and the cold reader asked "one fresh size for every call, or one per result?". Wording, a bare verdict: "The checker also opens such a trait as a function type's result, one size for all the function's results, so it accepts a function whose results have two sizes (R-751)."
- Comprehension. "P-85 leaves the array design's three questions open with no default; the third stands on this ground": the reader could not tell what the third question is. P-85 names it. Wording: "P-85 leaves open, with no default, the array design's third question, whether a factory for a size known only at run time returns the unsized `Array[\E,I\]`; way 4a is the one way built on this opening."

### F-377: rule; concept lacked

- Rule: the two choices' pointers (above).
- Fidelity. Claim 9 scoped to the size case: `TypeAnalyzer.whereSizes` keeps `nat`, `int` and type bindings and `opensSizes` reads it (`scala_src/types/TypeAnalyzer.scala:910-940`), so no cast at either kind, and row 1173 holds the size case only; right. F-225's claim 11 came in. The fixed rows R-991, R-695, R-1050 and R-1051 cut; their tests are among the ten.
- Comprehension. "as `QQ`'s calls on `self` that take `Ratio`'s" is elliptical (inherited; F-408 says "take `Ratio`'s declarations"). Whose choices bind: concept lacked.

### F-386: pass

The pointer to F-408 replaces "its candidates' return types (P-60)", which read wider than F-408's rule. R-559 came in from F-76 as a condition. The cold reader's one question, "On the one library this emits `__filter`", is inherited.

### F-167: wording

- Fidelity passes.
- Comprehension, inherited: "A subtrait of every instantiation stays as the counterexample that introduces the rule". The decision record names it: `trait C extends D[\T\] where {T extends Object}` (`compile-ladder/rung-spec-route-a/decision-record.md`, item 2, E2). Wording: "The Working Draft's `trait C extends D[\T\] where {T extends Object}`, a trait below every instantiation of `D`, stays as the counterexample that introduces the rule".

### F-171: wording (2)

- Fidelity. F-175's claims stand in F-171; its narrower condition is a pointer to F-408; its claim 7 is R-?4. "is ill-formed as written (F-62)" replaces "is valid is open (F-121)"; F-62's source settles it.
- Comprehension.
  - "Appendix I names R-487 and R-546, and also a third departure whose row is fixed (R-?4)": "fixed" reads as "determined", and R-?4 reads as the departure's own row. Wording: "Appendix I names R-487 and R-546, and still names a third departure, R-547's, though R-547 is fixed; that stale sentence is R-?4."
  - "stands between two closed traits": Appendix I's own gloss settles it (`changes.tex:3778-3780`, "as an instantiation of a trait with static parameters that extends both unlisted does"). Wording: "a call whose argument's static type stands between two closed traits, below both and above their listed types, as an instantiation of a generic trait that extends both unlisted, runs ...".

### F-175: pass (merged into F-171)

See F-171. The live citation `sources.md:793` is in `repoint.md`.

### F-184: uncertain fidelity, settled as wording

- Fidelity. The added "No passage of the specification infers a generic singleton's static arguments (`basic/inference.tex`, "The Static Arguments of a Call"; `basic/expressions/var-ref.tex`, "Identifier References")" is a universal from two sections. A grep of the specification found the passage that states it: `basic/inference.tex:415`, `:431-432`, the chapter's list of what it does not yet describe, "the static arguments of an object with static parameters that is named without a call, which a program writes"; and `basic/trait-parameters.tex:559-561`, "it needs the element type written at each use until the static arguments of a generic object can be inferred". So the sentence holds, and the limit is the text's on purpose. Wording: "The specification leaves the static arguments of a generic object named without a call to the program (`basic/inference.tex`, its closing list of what the chapter does not yet describe)."
- R-?5: right (see Rule). The cold reader's answers match the source.

## Concepts the cold reader lacked, and where each belongs

- `XXX` compile test that gates a right refusal: `tests-writing.md`, the definition (above).
- Whose choices bind (a worker's, the coordinator's, a plan's): the `fortress-repo` core or `records.md`.
- "It builds P-N" and record paths under `explorations/`: `records.md`.
- `...` in a `comprises` clause: the core's "Traits and objects".
- The 2012 `covariant` modifier (R-404): the core's "Static parameters", beside "Generics are invariant".
- Relational predicate and `ANDCOND` (library part), the distance (gate part), route A and route C (the short orientation): as `concepts.md` already lists.
