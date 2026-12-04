<!-- The writer's proposals for the re-sort pilot's chunk "inference", 2026-12-04: for each entry, where each claim of its old text stands now, by the claim numbers of plan.md, the departures from the map, the opening with its main limit, the meaning, and the questions; each entry's whole new line is in clean.txt (its line given) and in proposals.apply. -->

# Proposals for the chunk "inference"

Each entry's whole line is in `clean.txt`, at the line given, and in `proposals.apply` with its note. Nothing was run: every settlement is a bounded read of the code, a test, a row or a report.

Second round, from `check.md` and `cold-read.md`: every point marked wording, rule or concept is fixed as the check proposed, unless a section below says otherwise. The new entry of the first round is gone: F-251 takes its claim as one sentence.

Files: `proposals.apply` (22 chunk entries, 7 merges, 1 removal, the receivers F-408, F-342, F-65, F-250 for one pointer and F-251 for one claim), `proposals.rewrite` (9 rows, each only an entry's number cut, and R-589's sentence that leaned on F-141), `repoint.md`, `concepts.md`, `clean.txt`. No `proposals.add`: no new row is needed (see F-28 and F-137). No `splits/`: no entry of the chunk gives claims to a new entry while it stays.

## F-28 (clean.txt line 1)

- Claims: 1 stays (opening). 2 stays (mechanism); "(R-157, fixed)" cut, since the row's reproducer is the entry's own test. 3 stays as a limit with R-26, which holds dimensions as not built; the count "11 of 18 concrete type classes" cut, since it changes nothing for a worker. 4 stays.
- Opening with its main limit: Walk instantiates a generic declaration declared to return `Any`; a dimension type as a return type has no case, and walk has no dimensions (R-26).
- Meaning: unchanged. Round 2: the reader asked what a missing case does; the entry now says it stops walk with "Missing visitor for" (`MakeInferenceSpecific.java`, `bug(that, "Missing visitor for " ...)`).

## F-51, merged into F-73

- Claim 1: the checker's half and its example are a sentence of F-73; walk's half is a sentence of F-137 ("As in the checker (F-73), ..."). R-388's number cut (fixed).
- Claim 2: F-137, sentence "So the library's array-scalar ...".
- Departure from the map, which sends claim 2 to F-73: claim 2 is a claim on walk's subject, so it goes to walk's entry, as the assessment proposed. The library's scalar extension itself is F-119's.
- Claim 3: cut (a pointer to the entries that now take its claims).
- Claim 4: `InferCoercionShapes` in F-73; `InferCoercionRungK` in F-137. The detail `row388-container-probe.md` is copied to both.

## F-55, merged into F-73

- Claim 1: F-73, "Walk applies the same rules to the arguments' run-time types (F-137)"; the expected type is F-78's and F-87's.
- Claim 2: F-73's opening (the narrowest type), as it was already.
- Claim 3: cut (pointers).
- Claim 4: cut as a repeat. F-137 holds the verdict "a static argument that only the call's result mentions, at a typed binding (R-510)"; R-510 holds the example and the message. The history keeps the old line.
- Claim 5: F-78, "A type parameter with no written bound is bounded by `Any` on both paths ...".
- Departure from the map, which sends claim 5 to F-73: its subject is the instance of a parameter that nothing fixes, which F-78 states.

## F-56, merged into F-87

- Claim 1: F-87, "The call may be written `f(x)` ... or be a method call or an operator."
- Claim 2: F-87, "Only desugarings reach the `SJuxt` case with `fnApp = true` ...". The line `Operators.scala:88-90` replaced by the case's name (it sits at 89-91 today).
- Claim 3: `InferCoercionShapes` in F-87's tests; its detail `measure-D.md` section 1 in F-87's detail.

## F-59 (clean.txt line 3)

- Claim 1: opening, and the witness `typecase` sentence. 2, 3, 4: one sentence of pointers, "the checker infers it (F-364, F-221), and walk instantiates it (F-228)", which F-59's claim needs: the identity comes from the static argument. 5: stays, with `matOffset` named for the model's sum. 6: stays. 7: stays.
- Taken in: F-144's claims 1 and 4 (the lifted type `Maybe[\R\]`, and the stop with `AnyMaybe`), with a copy of `rung-reduction-types/REPORT.md` sections 1 and 8. F-243's claim 4 (the casts at the fallbacks), as a property: the fallback casts a numeral, which the checker accepts. The giver F-131's claim 10 (an empty `SUM` over an additive group that is not a number dies, R-436).
- Departures from the map: the map sends F-243's claim 4 to F-242 and F-131's claim 10 to F-228. Both are the identity fallback's subject, which F-59 owns: R-436's cause is the fallback's cast of the numeral `0`. F-131 keeps its claim until its own chunk runs.
- The check of 2026-11-24, "Table 2 cites a thing that is gone": the table is a bold line inside section 5; the entry names the section and the table by its words.
- Opening with its main limit: `SUM` and `PROD` take their identity from their static argument; a type that no clause of the witness names falls to a cast of a numeral, so under walk an empty `SUM` over a group that is not a number type ends in `CastError` (R-436).
- Meaning: the opening loses its second claim (the checker's inference of an unwritten argument), which F-364 states; unchanged otherwise.
- Round 2: the lifted type's sentence says "must be" (`rung-reduction-types/REPORT.md` section 8); the witness's selector, `__thrower[\T\]`, is named; the fallbacks' cast takes its report section, `perf-probes/where-clauses/REPORT.md` A.2.3.

## F-60 (clean.txt line 4)

- Claims: 1 opening, 2 the body's first sentence, 3, 4, 5 stay.
- Change of meaning, from the assessment's check (scope): "into every wider type by themselves" is now "into the type that it converts into". No coercion takes a `ZZ64` into `RR64` unless written out (P-74), and `NN32` does not yet go into `RR64` (P-75), so the old words were broader than the facts.
- Opening with its main limit: A coercion keeps the arithmetic, so it carries a sum's zero and a product's one into the type that it converts into; it does not carry a maximum's identity, so an empty generic `BIG MAX` or `BIG MIN` raises `EmptyReduction`.
- Round 2: "keeps the arithmetic" restored, and the meaning for the work added from `reviews/max-min-identities-judgement.md` section 1: an empty `ZZ32` sum stored in an `RR64` variable is the `RR64` zero with no rule for it, and a converted least element is no longer least. The first round's "its sources give none other" was wrong.

## F-73 (clean.txt line 2)

- Claims: 1 opening. 2 stays. 3 moved to F-408. 4 stays (pointer to F-342). 5 moved to F-342. 6 stays (R-507). 7 stays as a bare verdict; R-506's notes (a lone parameter that numerals alone fix counts one choice) cut, since the row holds them. 8: the three tests stay; `XXXInferAmbiguousCoercion` moved to F-408 with claim 3; the report pointer copied to F-408 and F-342.
- Taken in: F-51 and F-55, above.
- Opening with its main limit: the checker takes the narrowest type that every argument converts into and the bound permits; it refuses a call with an untyped function argument (R-507), or beyond 64 combinations of candidate types (R-506).
- Meaning: unchanged. Round 2: F-55's sentence is now "Walk also infers static arguments with coercion, from the arguments' run-time types (F-137)", since "the same rules" was broader than walk's rule. R-507 and R-506 are worded from their rows' examples.

## F-78 (clean.txt line 5)

- Claims: 1 opening. 2 stays, cited by the list `attempts` in `Functionals.scala`, since `:962-966` no longer holds it (the check of 2026-11-24). 3 stays. 4 stays, marked as a worker's choice; no ledger row holds it as `deliberate`. 5 stays; R-541's number cut (fixed). 6 stays (R-559, a condition). 7 stays.
- The old opening's second claim ("and tries a call by subtyping without the expected type first") is the body's attempt order.
- Taken in: F-55's claim 5.
- Opening with its main limit: an unfixed type parameter takes the intersection of its upper bounds; the run time has no class for an intersection, so such an instance dies as it loads (R-559).
- Round 2: added "With no expected type, it tries subtyping, then coercion" (`rung-inference-checker/REPORT.md` section 3.2), for the reader's question.

## F-85 (clean.txt line 6)

- Claim 1 (the rung's repairs are in forms the library already uses): kept, as the map asks, in round 2, as each form's precedent with no history: the cast's (`__builtinFactory1`'s `N[\0\]` arm) and the `cond` arguments' ("as `Maybe`'s `map` and `ivmap` write theirs"). The check settled it by reading `rung-generator-slips/REPORT.md` section 5.
- Round 2: `O0` is introduced as the declared result type; "fused" is glossed as a one-pass run; the tests are said to call `__bigOperator2` directly, since no clause form reaches it.
- Claim 2: opening, with the mechanism; R-632's number cut (fixed); the line `:1678` cut. Claim 3: stays ("So no site ... is on the distance (F-53)"). Claim 4: stays. Claim 5: cut, history, as the map says. Claim 6: stays.
- Taken in: F-285's claims 2 and 6 (the fused arm's cast, as `__builtinFactory1`'s `N[\0\]` arm uses it), and the fused half of claim 7. The cast was stated in both entries; it is stated once, here.
- Opening with its main limit: `__bigOperator2`'s fused branch casts its result to `O0`; without the cast the checker types the branch's body `OR(I0,O0)`.

## F-87 (clean.txt line 7)

- Claims: 1 the body's list, now introduced as "The contexts include", since the old opening listed contexts relative to an earlier state. 2 stays, cited by the section and the run-in paragraph's words (the check of 2026-11-24). 3, 4, 5, 7 stay. 6 cut: the pointers to F-226 and F-70 serve no claim here.
- Taken in: F-56.
- Opening with its main limit: the checker gives a call the expected type of its context; an edit of the `SJuxt` case with `fnApp = true` alone changes nothing for a call written `f(x)`.
- Meaning: unchanged. The new opening states what the list shares; it claims no context beyond the old list's "such as".

## F-114 (clean.txt line 21)

- Claims: 1, 2, 3, 5 stay. 4 corrected.
- Change of meaning, from the assessment's settlement of the checks of 2026-11-24 and of the map's section 8, by reading and not by a run: the five examples pass by F-228's instantiation at the elements' join, `ZZ32`, not because walk leaves the parameter open. Each has `ZZ32` elements and no declared type that directs it, and the open parameter is reached only where neither a declared type nor a join fits. R-424's number cut (fixed).
- Opening with its main limit: `ant testSpecData` runs 130 of the 135 examples under walk, and all pass; `library/`'s five examples run in no suite.
- Round 2: cut "So they pass only while walk keeps that rule". The history contradicts it: the five passed by the open parameter before the join rule existed, and the fallback still leaves an F-bounded parameter open. The Meaning line above stays true: the five pass by the join today.
- Question 2 below (not the entry's support).

## F-137 (clean.txt line 14)

- Claims: 1 opening. 2, 3 stay. 4 cut to a pointer to F-141, which states the same rule ("With no narrowest candidate, it takes its bound or the join, as F-141 gives"). 5 stays, marked as walk's design: R-509's class is `deliberate (walk)`. 6 stays (bare verdicts). 7 stays as it stood: unsettled (question 3). 8, 9 stay.
- Taken in: F-51's walk half and claim 2.
- Claim 7 names no row. Before filing one, the case must be settled by a run; the assessment found no row that holds it.
- Opening with its main limit: walk infers static arguments with coercion from the run-time types, so where a static type is wider than its value the two paths instantiate differently (R-509).
- Round 2: "by inference and not measured" is now "Reasoned from the code and not measured"; the mark "(P-46)" left the opening for an "It builds" sentence.

## F-141 (clean.txt line 13)

- Claims: 1 opening. 2 (P-48) stays. 3 stays, moved out of the opening. 4 stays. 5 replaced by F-143's own text, merged here. 6 and 7 moved to F-228 ("The rule is the coordinator's choice, not the curator's ruling"), with the detail `rung-walk-elements/REPORT.md` section 1, which F-228 cites already. 8 stays (D3, with R-592, class `deliberate (walk)`). 9 stays (D5, no row; a worker's choice). 10 to 13 stay as bare verdicts. 14 cut, a plan; R-589's notes keep that the repair is the curator's. 15, 16 stay.
- Taken in: F-143.
- Opening with its main limit: under walk an unfixed type parameter takes its declared bound; an F-bounded one stays open, and the open type has two contested limits (R-663, R-825).
- Round 2, a fidelity fix: the lone parameter's rule now applies the bound and the join only to a lone parameter with no narrowest candidate, as the old text did; the first round's "otherwise" also sent one with a narrowest candidate to the join.
- Not changed: the reader's doubt on D5, "whose bound mentions a static parameter". The decision record says "a static parameter, itself or another", and leaves the F-bounded case to the open parameter; the entry keeps the old words.

## F-143, merged into F-141

- Claim 1: F-141 ("A type parameter whose bound mentions itself ... stays open ..."; "The open type, printed `OPEN`, ...").
- Claim 2: F-228's own rule; F-141 keeps the consequence for the open type in one sentence with a pointer to F-228.
- Claim 3: F-228 holds R-716's verdict. "which takes `ZZ32`'s identity whatever its body's type" restated R-716's example and is cut.
- Claim 4: F-141, as a contested limit (R-663).
- Claim 5: F-141 ("In a probe by a rung's skeptic ...").
- Claim 6: F-141, as a contested limit (R-825), without the place of the stop. F-143 put it at `List.fss:179`, the unwrap's cast; R-825 puts it at `upward`'s cast, `CovariantCollection.fss:17`. The entry now cites the row's verdict only; the row's location is unchecked against the old entry's (question 4).
- Claims 7, 8: F-141's tests and detail.

## F-144 (clean.txt line 15)

- Claims: 1 and 4 moved to F-59. 2 stays. 3 stays, worded as the assessment settled it: R-665 is the right row (a reduction with static parameters is a generic object, and R-665's notes give the cause), though its text names no reduction (question 5). 5, 6, 7, 8, 9 stay.
- New opening: the old opening was claim 1, which moved. Round 2 narrowed it to the gated operators, `BIG MINMAX` and the four tuple forms, since the first round's "the library's reductions without an identity" was broader than what was measured. `BIG CONCAT` is its own sentence, as a monoid operator that has an identity.
- Round 2: the stop of a reduction with static parameters is marked as read in the code, not run (the check's settlement of question 5; R-665 needs no change).
- Opening with its main limit: under walk `BIG MINMAX` and the four tuple forms run with their element type unwritten; a reduction with static parameters escapes the load check of `simpleJoin` at `Any` and stops at its first join (R-665).

## F-220, merged into F-285

- Claim 1: F-285 ("`__bigOperator`'s local function `body` declares its parameter's type ..."). F-228 keeps walk's use of it, with a pointer to F-285.
- Claim 2: cut, a copied gate value (F-53 owns it).
- Claim 3: cut, a pointer that F-285 does not need.
- Claim 4: F-285's detail.

## F-221 (clean.txt line 8)

- Claims: all stay; the state word "now" cut; claim 2 (the decisions) moved after the claims.
- Opening with its main limit: the checker retries an argument call against each enclosing declaration; walk gives such an argument no expected type (R-705).
- Meaning: unchanged.

## F-228 (clean.txt line 16)

- Claims: 1 to 6 stay (claim 6 now says that walk runs the library's `body(i: I)`, with a pointer to F-285, which states the declaration). 7 stays; R-718's number cut, its test kept. 8 stays. 9 stays without R-717's example. 10, 11, 12 stay. "Still wrong, each a ledger row" became "Open defects".
- Taken in: F-141's claims 6 and 7; the giver F-131's claim 9 (`SUM <|1, 2, 3|>` is 6), with a copy of F-131's detail. F-143's claims 2 and 3 were here already.
- Departure from the plan: F-131's claim 10 went to F-59 (see F-59).
- Round 2: the coordinator's call is cited at `rung-walk-elements/REPORT.md` section 1 ("This builds P-48 under the coordinator's call, which took the walk probe's way 6 + 7"), not decision 6, which is the fallback rule.
- Opening with its main limit: under walk an unwritten reduction is instantiated by a declared type, the join, or the bound; only a local variable's or a function's declared return type directs it, not a method's return type, a field or an assignment (R-1008 holds the difference).

## F-242 (clean.txt line 9)

- Claims: 1 the second sentence ("So they hold no site of the distance"). 2, 3, 4 stay. 5 stays. 6 stays (P-151 rests on it). 7 cut, history. 8 stays.
- Taken in: F-243's claim 2 (its own), and F-248's claims 1, 2, 4, 5, 6. F-248's claim 3 (the stop without walk's inference of a generic method, R-21) is history: R-21 is fixed, and `NestedReductionFusion` asserts the 11.
- The opening's three claims became one; the two repairs are in the body. The tests are now named.
- Opening with its main limit: the checker accepts the fusion pairs; under walk the team's explicit `r.distribute[\L1\](q)` stops the run at every fused pair (R-744).
- Round 2: "the two errors" has its antecedent again (the overloads failed the return-type rule beside the catch-all); "still" cut; R-744's sentence says "under walk" and "stops the run", since compiled the explicit call runs the plain overload.

## F-243, merged into F-242

- Claim 1: cut, history (a past count at climb batches 15b and 16).
- Claim 2: F-242's own claim.
- Claim 3: the clause made live is F-251's. Its second half, the bodies kept in `AnyList` against P-151's text, is now one sentence of F-251, as R-799's verdict: "Its `addLeft` and `addRight` stay in `AnyList`, where P-151 moves them into `List` (R-799)." Round 2 dropped the first round's new entry: it restated R-799, and it called the respelling "a worker's choice", which no source says (R-799's class is `implementation gap (library)`, and review-queue item 188 holds the move for the curator).
- Claim 4: F-59.
- Claim 5: F-255's (conditional extension, `ZeroIndexed[\E\]` and the element-wise `=` outside the condition); cut here as a repeat. R-634 is fixed.
- Claim 6: cut, history (the probe's counterfactual).
- Claim 7: detail of the cut history; kept in the merge note.
- Departure from the map, which sends claims 3 and 5 to F-242: they are not on the fusion's subject. `remains.md` section 5 leaves the choice of a new entry to the writer.

## F-248, merged into F-242

- Claims 1, 2: F-242. Claim 3: cut as history (above). Claim 4: F-242, as the present property, with a pointer to F-253 for the inference it needs. Claim 5: F-242 (R-744). Claim 6: F-242's detail.
- F-253's pointer to F-248 follows the merge to F-242.

## F-271 (clean.txt line 19)

- Claims: all stay. The opening's limit moved to the body.
- Added a sentence of meaning for the work, from the extract's section 8, "F-bounded functions in the library": a rule for the library's F-bounded functions cannot rest on the paper's proof. This adds no claim beyond the extract.
- Evidence kind stated: read in the paper, through its extract.
- Opening with its main limit: the POPL 2019 paper gives P-48's instance rule; its proof leaves out F-bounded method parameters and top-level functions, so the library's `SUM` and `BIG MAX` are outside it.

## F-273 (clean.txt line 20)

- Claims: all stay; the line `overloading.tex:312-349` replaced by the section's title and the callout's name.
- Opening with its main limit: the specification gives a dispatched generic's run-time instance by the paper's rule; the compiled path takes the argument's run-time type instead (R-538).

## F-285 (clean.txt line 10)

- Claims: 1 opening, "twelve ... beside `List`'s two imports" now "fourteen" (the check of 2026-11-24 settled them as the same set). 2 and 6 moved to F-85. 3 stays. 4 cut, as the map says. 5 stays. 7 stays for the unwritten argument; its fused half went to F-85. 8, 9 stay. 10 stays as a bare verdict (R-1159). 11, 12 stay; the distance stage's "typecheck kind 0" cut.
- Taken in: F-220.
- Opening with its main limit: the library writes those static arguments; compiled under the one library, a pure list's range subscript is refused (R-1159).

## F-300, removed

- Not about the tree, by the map and the rule of 2026-12-03: it records where the paper's files and their licences are, which `Papers/Variance/README.md` holds. No skill, test, tool, PLAN item, review-queue item or POSITIONS entry cites it.

## F-344 (clean.txt line 11)

- Claims: 1 opening. 2 moved into the body. 3 stays, without the line `:13-33`. 4 stays. 5 stays, widened from F-379's five objects to its seven, since `NN32` and `RR32` were objects already. 6, 7, 8 stay.
- Opening with its main limit: under walk a string object is read at `String` where walk infers a static argument; the ilk still names the object by its own name.
- Round 2: the number sentence now names its scope, "the seven number types that are objects of their own names, all but `QQ` (F-379)"; nothing read says what walk infers from a `QQ` value.

## F-364 (clean.txt line 12)

- Claims: all stay. "still" and "now written so" cut; the line `MicroGptFlat.fss:38` cut. The opening's second claim moved to the body.
- Opening with its main limit: the checker instantiates an unwritten reduction by the expected type, else the body's type; the two paths differ at a method's return type, a field, a top-level variable and an assignment (R-1008).
- Round 2: "guards" is now "the change keeps ... passing".

## F-365 (clean.txt line 26)

- Claims: 1 to 6 stay; the line `CoercionOracle.scala:292-293` replaced by `checkCoercion`. 7 moved to F-65, with its evidence and a copy of the report pointer. 8 stays. 9, 10 stay without "Still". 11, 12 stay. The opening's second claim (the refusal of an open reference) moved to the body.
- Opening with its main limit: the checker instantiates a reference to a generic function by the receiving arrow type; at a non-arrow expected type it accepts the reference, and the run dies (R-1012).
- Round 2: the untyped binding is one sentence with its row: refused where it is applied, and stopping the checker where it is never applied (R-1010); R-1009 is "Refused". The row lift is said in words.

## F-367 (clean.txt line 17)

- Claims: all stay; "Not built:" cut; the line `OverloadedFunction.java:3067` replaced by the method `type()`, whose comment states the rule. Claim 7 was gone at the base.
- Opening with its main limit: under walk a generic function is a value received at an arrow type; the compiled checker refuses the forms where it stays generic (R-1021).
- Round 2: added from R-1176 and R-1036 (both open), which no entry named: "An object's field of arrow type and a declared arrow return type keep the generic value." The row lift is said in words.
- For the skill writer, not this entry: the walk area part, `references/interpreter.md:18`, still says that an immutable top-level variable of arrow type keeps the generic value (R-1019). R-1019 is fixed, and its test `GenericFunctionTopLevelVariableWalk` is one of this entry's. Cut the top-level variable and R-1019 from that sentence.

## F-173 (clean.txt line 18)

- Claims: all stay. The lines of `inference.tex` replaced by the callouts' name and the section's title. R-442 holds the claim (the assessment's reading of its reproducer).
- Opening with its main limit: the chapter states the checker's rule; the compiled prelude lacks `NN32` into `ZZ64`, so a `ZZ32` and an `NN32` instantiate at `ZZ` (R-442).

## Receivers

- F-408 (clean.txt line 22): takes F-73's claim 3. The three cases of section 3.2 in which a tie keeps the sort's head are written as two: the first, "none of the tied candidates has a counted coercion", is not a tie among coerced declarations, so it does not limit the refusal of one. A sentence points to F-342 for the tie at numerals, which section 3.2 resolves before it refuses. The test `XXXInferAmbiguousCoercion` and a copy of the report pointer go with the claim. Round 2: the two cases are spelled out from section 3.2 (the same parameter types, as a generic and its instance; none maximal, each having another more specific than it), and "the first of the sort" is "the head of the ranking's sort".
- F-342 (clean.txt line 23): takes F-73's claim 5, with `compiler_tests/InferNumeralTie` and a copy of the report pointer.
- F-65 (clean.txt line 24): takes F-365's claim 7, read in the code (`normalizeArrowTypeMemo`), with no test, and a copy of the report pointer.
- F-250 (clean.txt line 25), outside the chunk and not a plan receiver: its pointer "F-85's" for the casts at the identity fallbacks now names F-59, which states them; F-85 never did. Its `embiggen` clause is F-250's own and stays.

- F-251 (clean.txt line 27), outside the chunk and not a plan receiver: takes F-243's claim 3, its second half, as one sentence with R-799's verdict. Nothing else in its line changed. Review-queue item 188 now cites it (`repoint.md`).

## Rows

- `proposals.rewrite` cuts the entry numbers from R-510, R-592, R-589, R-663, R-716, R-717, R-825, R-1008 and the retired R-1175. R-589's sentence "F-141 holds the repair for the curator" is now "the repair is the curator's". Each line is shorter than the row it replaces, so each fits the limits of 1,200 characters and 700 in its notes.
- R-665 is not rewritten: the entry keeps the verdict and a few words, so nothing leaves the entry.

## Questions for the curator or the coordinator

1. Settled in round 2: F-85's claim 1 is kept as each form's precedent.
2. F-114 and P-124: should the five `library/` examples join `ant testSpecData`? This does not bear on the entry's text.
3. F-137, claim 7: under walk, does a lone integer numeral at a type parameter bounded by a number type that `ZZ32` neither extends nor coerces into, as `f[\T extends RR32\](x: T)` called `f(3)`, fail where the checker converts it? Does P-173 count a bound as a place that fixes a type? One run on each path settles it; then a row, or the claim's cut. The claim stays as it stood.
4. R-825: at which cast does the open-parameter list comprehension stop, the unwrap's `cast[\CovariantCollection[\T\]\](cc)` in `List.fss` or `upward`'s in `CovariantCollection.fss`? F-141 no longer names the place; the row still does.
5. Settled in round 2 by the check's reading: R-665 is the right row and needs no change; F-144 marks the stop as read in the code, not run.
6. Settled by the check: `record.py apply` and `record.py check` ran clean on a scratch copy of the first round's file. The second round's file has not been run again; it replaces F-?1 by an F-251 line and changes no line's form.
