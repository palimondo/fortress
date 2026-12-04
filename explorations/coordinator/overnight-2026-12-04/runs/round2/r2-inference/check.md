<!-- The checker's report on round 2's chunk "r2-inference" of the FACTS re-sort, 2026-12-04: each rewritten entry and row against the record at c8f927bd1 and its sources, the cold reader's answers against the source meaning, coverage of every claim of plan.md, the rule checks of resort.md, and what each entry's text adds. -->

# Check of chunk "r2-inference" (facts, re-sort)

Read at `c8f927bd1`. Sources: each entry and row by `facts-extract.sh`; `plan.md`, `findings.md`, `assessment.md`, `proposals.md`, `proposals.apply`, `proposals.rewrite`, `clean.txt`, `concepts.md`, `repoint.md` and `cold-read.md` in this folder; round 1's texts and judgement in `runs/pilot-2/inference/`; POSITIONS P-12, P-46, P-48, P-49, P-59, P-74, P-76, P-78; review-queue items 2, 80, 272, 273 and the learning file's item 40; PLAN's Q-walk line and PLAN-history item 46; the reports `rung-generator-slips` sections 5, 8 and 14, `rung-body-arguments` section 3, `rung-inference-walk` section 2, `rung-walk-instance/decision-record.md` D3 and D5, `reviews/max-min-identities-judgement.md` "The decision in three sentences" and section 1, `research/extracts/ParkPOPL2019-extract.md` section 6, `row388-container-probe.md`; the code `Functionals.scala` (`attempts`), `LanguageTypes.java` (`OBJECTS`), `BuildEnvironments.java` (`NATIVE_NUMBER_OBJECTS`); the tests `InferCoercionRungK.fss`, `simpleSum.fss`, `NestedComprehensionDeclaredTypeWalk.fss`, `GeneratorDeclarations.fss`, `NestedReductionFusion.fss`, and every test that an entry or row names (each exists). Nothing was run.

Only the sentences that changed since round 1 (`proposals.md` lists them; a sentence diff confirms the list) carry a finding of `findings.md`. I checked those at their grounds, and the rest of each line at its sources too, since the line lands whole.

## The mechanical checks

Both commands of `resort.md`, "The mechanical checks", print nothing: no opening holds `R-N`, `P-N` or `F-N`, and no row line holds `F-N` or `P-N`. There is no `splits/` and no `proposals.add`. `clean.txt` equals the entry lines of `proposals.apply`.

## Verdicts

| Entry | Verdict |
|---|---|
| F-51 | wording (1) |
| F-55 (merged into F-73) | coverage (1: the repoint of `sources.md:795`) |
| F-73 | fidelity (1), rule (1), wording (1), concept (2) |
| F-78 | rule (1), wording (2), concept (1, listed) |
| F-137 | fidelity (2), wording (1), concept (2; one listed wrongly) |
| F-60 | wording (3), concept (1) |
| F-85 | wording (1), concept (3) |
| F-285 | rule (1), wording (1), concept (2) |
| F-141 | rule (1), concept (listed) |
| F-228 (not written; rows) | entry pass; R-510 fidelity (1); R-717 pass; R-1008 wording (1) |
| F-271 | pass; one optional wording |
| `concepts.md` | two definitions false (the switch-over; `deliberate`) |

## The entries

### F-51 (kept for a pass on F-119 and F-151)

- **Fidelity: pass.** Unchanged from round 1. "This holds for `+` and `-` with the scalar on either side, for `MIN` and `MAX`, and for a matrix's juxtaposition with the scalar on either side and its `DOT` with it" is what `tests/InferCoercionRungK.fss` asserts (`a + z`, `z + a`, `a - z`, `z - a`, `a MIN z`, `z MAX a`, `m z`, `z m`, `m DOT z`; `a: Array[\RR64,ZZ32\]`). "Walk converts the scalar, since the container fixes the type variable of the scalar's parameter (F-137)" is the test's own message ("the container fixes T at RR64 and the ZZ32 scalar converts at binding").
- **Comprehension.** The reader read the claim right. Four doubts:
  - "the probe that first showed the refusal": **wording.** The entry states a behaviour that works, so "the refusal" has no antecedent. The probe (`row388-container-probe.md`, "Results", row 3) shows `acceptBox(b, n)` refused on walk and by the checker before R-388's repair. Proposed: "Detail: `reviews/numeric-hierarchy-integration-review/row388-container-probe.md`, the probe in which both paths refused this conversion before its repair."
  - The sides of `MIN`, `MAX` and `DOT`, and the array's rank: the test holds them (above). Optional wording, if the line is touched again: "for `MIN` with the scalar on the right and `MAX` with it on the left, and for a matrix's juxtaposition with the scalar on either side and `m DOT z`". Not a failure: the old line names no side either.
- **Coverage.** Claim 1: checker half is F-73's `Box[\T\]` sentence, walk half F-137's "As in the compiled checker (F-73) ..."; R-388 (`FIXED`) cut, its compiled reproducer `CoercionGenericFnCompiledRungC` among F-73's gates. Claim 2: the whole line, kept for the receiver. Claim 3: removed; F-51's own line keeps "(F-137)" and each opening leads to its path's rule. Claim 4: `InferCoercionRungK` in F-51 and F-137, `InferCoercionShapes` in F-73. No live file cites F-51 (`git grep -w F-51` of `.claude`, PLAN, the review queue, POSITIONS, the ledger, the orientation tools, the tests).

### F-55 (merged into F-73)

- **Coverage.** Claims 1, 2 and 5 stand where `proposals.md` says (F-73's opening, its first sentence and its pointers to F-78 and F-137; F-78's `Any` sentence with F-296). Claim 4 stands as F-137's verdict "(R-510)", and R-510 holds the example, the refusal and "the binding converts a result that is the type parameter itself". Claim 3's removal holds: F-87's opening leads to the contexts of the expected type.
- **Coverage failure, the repoint of `.claude/skills/fortress-repo/references/sources.md:795`.** The line is the source list of `revival-changes.md`, "Numbers", whose paragraph "Arguments convert by declared coercions, and a generic call promotes" states promotion on both paths ("So `f[\T\](a: T, b: T)` on a `ZZ32` and a `ZZ64` runs at `ZZ64`"). F-55 was cited for it as "inferred with coercion on both paths". `repoint.md` turns "F-55, F-73, F-366, ..." into "F-73, F-366, ...", which keeps only the checker's half; walk's half is F-137, and `sources.md` cites F-137 nowhere (`grep -nw F-137 sources.md`: none). Proposed: "F-73, F-137, F-366, F-128, ...". The finding (line 27 of `findings.md`) names round 1's repoint, but its ground is round 1's file, not a reading of the cited paragraph.

### F-73

- **Fidelity failure, a dropped condition (carried from round 1; no finding names it).** New: "Refused: a call with an untyped function argument, in the coercion attempt (R-507), and a call beyond 64 combinations of candidate types (R-506)." "In the coercion attempt" now scopes only R-507. The old line scopes both: "The coercion attempt refuses a call with an untyped function argument (R-507), and a call beyond 64 combinations of candidate types ...". R-506's claim is "the compiled checker's coercion attempt tries at most 64 combinations ... and refuses a call beyond them". As written, a reader concludes that any call beyond 64 combinations is refused, also one that the attempt by subtyping keeps (P-49 runs the coercion attempt only when that one is not kept). The cold reader read both refusals two ways. Proposed, the old words without the cut description: "The coercion attempt refuses a call with an untyped function argument (R-507), and a call beyond 64 combinations of candidate types (R-506)."
- **Rule failure.** "It builds P-74 and P-49." `resort.md`, "The shape of an entry": "the decision that the entry builds, "It builds P-N", with its subject"; and each pointer carries "the subject that it points to". The cold reader: "P-49 is not glossed here; I cannot tell what the curator decided in it". Proposed, from the POSITIONS texts: "It builds P-74, by which a generic call over mixed integer widths takes the narrowest type into which its arguments coerce, and P-49, by which the checker tries a call by subtyping first and coerces its arguments only when that attempt is not kept." The landed F-228 has the same bare form ("It builds P-48"), and round 1's judge applied such lines; if the judge rules the bare form compliant, this stays a wording failure of comprehension only.
- **Wording.** "untyped function argument" (also F-78): the reader took two readings, a function expression without parameter types or one without a declared return type (F-141's R-587 uses the latter). R-507's example is `fn x => x` against `fn (x: ZZ32): ZZ32 => x`, and its workaround "type the function's parameter". Proposed: "a function argument whose parameter type is not written, as `fn x => x`".
- **Concepts the reader lacked** (neither belongs to F-73 alone): the numeral default ("the narrowest default that holds them all": `ZZ32`, else `ZZ64` or `ZZ` by value, `RR64` with a radix point), in the `fortress-repo` core's bullet "Numbers are siblings", since the revival part is being rewritten; a coercion target (a type that declares a `coerce` from the argument's type, one step: walk's `Coercions.admits` is "by subtyping or one coercion", `rung-inference-walk/REPORT.md` section 2), in the area part that will define "lone type parameter". Neither is in `concepts.md`.
- **Coverage.** Claims 1, 2, 4, 6, 7, 8 stand; claims 3 and 5 are on `main` already in F-408 ("A coerced declaration ranks below one that needs no coercion. A tie ... outside three narrow cases") and F-366 (`numeralTie`, `InferNumeralTie`), read. R-506's description ("a lone parameter that numerals alone fix counts one choice") is in R-506's notes.
- The rest passes: `NatLitArgChecker`, `CoercionGenericFnCompiledRungC` and `InferCoercionShapes` exist in `compiler_tests/`.

### F-78

- **Fidelity: pass.** The one change since round 1, "a worker's choice that the curator has not decided", holds at its ground: review-queue item 2 (`review-queue.md:130-134`) stands in "(b) Consequential", and item 273 says "Whether the two extra attempts stay is item 2". The order is the list `attempts` in `Functionals.scala` (read): without the context, with it, coercion with it, coercion without it, each kept only when its result converts to the context (`kept`). R-559's routes 1 and 2 are "this one" and "the meet of a bound with the expected type".
- **Rule failure.** "It builds P-48 and P-49" without subjects (as F-73); "P-49 decides the first and the third" names what P-49 decides here but not its subject. Proposed: "It builds P-48, by which a type parameter that a call's arguments do not fix takes its bound, and P-49, by which the checker tries a call by subtyping first and coerces its arguments only when that attempt is not kept." This also answers the reader's question on the order without an expected type (`attempts`: subtyping, then coercion).
- **Wording.**
  - "On the compiled path every instance at an intersection type dies as it loads, this one and the meet of a bound with the expected type among them (R-559)." The reader could not tell what "this one" names, and the entry never states the meet. R-559: route 1, "an intersection argument fixes a bare type parameter"; route 2, "an unfixed parameter takes the meet of its bound and an unrelated expected trait"; P-48: "At checking, that is narrowed by what the call's expected type ... requires". Proposed: "On the compiled path every instance at an intersection type dies as it loads (R-559), among them the one that an intersection argument fixes and the meet of an unfixed parameter's bound with an unrelated expected type."
  - "untyped function argument": as F-73.
- **Concept, listed.** What a worker does with "a worker's choice that the curator has not decided": `concepts.md` gives it to `records.md`.
- **Coverage.** Claims 1 to 7 stand; R-541 (`FIXED`) cut and its reproducer `CoverageReturnInferred` named; R-559's cause ("No run-time class for an intersection type") is in R-559's notes; F-55's claim 5 is in.

### F-137

- **Fidelity failure 1, a pointer's subject broadened.** New: "It builds P-74, the declared coercions between number widths". P-74's subject is integer widths: "Mixed integer widths convert by declared coercions: each wider integer type declares a `coerce` from each narrower integer type". Its body covers integers into `RR64` but no other float coercion, so "number widths" sends a reader who asks about, say, `RR32` into `RR64` to a decision that does not hold it. `proposals.md` says the widening is deliberate ("since the entry's own example is `ZZ64` into `RR64`"); the assessment proposed "integer widths". Proposed, from P-74's own sentence on generic calls: "It builds P-74, by which a generic call over mixed integer widths takes the narrowest type into which its arguments coerce".
- **Fidelity failure 2, a dropped exception.** New: "P-46, by which a conversion never changes which declaration runs when one already fits". P-46's title: "... it never changes which declaration runs when one already fits, except a numeral's own conversion." The skill core states the exception too. "Never" without it says more than P-46.
- **Wording, with failure 2.** "also for the declaration that an overloaded call chooses": the reader took two readings, (a) the inference also instantiates the declaration that dispatch chose, (b) the inference takes part in the choice. (a) is the source: `rung-inference-walk/REPORT.md` section 2, "With `reinstantiate`, the chosen generic declaration is instantiated again by the rule before it is applied"; P-46, "Only then is the chosen declaration instantiated by promotion"; the test's `opK` message, "the generic declaration chosen, then instantiated by answer 8's promotion". One sentence settles both: "It builds P-74, by which a generic call over mixed integer widths takes the narrowest type into which its arguments coerce, and P-46, by which an overloaded call chooses its declaration first and only then instantiates it, so that a conversion other than a numeral's own never changes which declaration runs when one already fits."
- The other changes hold: the opening (finding); "Walk chooses the type from the run-time types" for "promotes"; R-1249 for the tuple parameter (R-1249's claim is `tupS[\T\](p: (T, T))`; R-1211 keeps tuple arguments). Claim 7 is kept as it stood, with its question.
- **Concepts.** "lone type parameter": listed in `concepts.md` for the area part; the definition left F-137 and F-141 by `resort.md`'s rule, and the term is used by a dozen rows too (R-506, R-512, R-515, R-516, R-535, R-555, R-593, R-613, R-1211), so it belongs to no one entry. "deliberate" (R-509 under P-59): the reader asked whether a deliberate row is to be repaired. `concepts.md` lists it, but wrongly (see `concepts.md` below).
- **Coverage.** Claims 1 to 9 stand. Claim 4's condition ("where every argument is below the bound") is F-141's sentence, which the pointer "as F-141 says" names. F-51's walk half is in.
- Note on the question for the curator (claim 7): it is a measurement ("One run of one program settles it"), so it could go to a worker's probe rather than to the curator.

### F-60

- **Fidelity: pass on the changes.** The example `s: ZZ64 = SUM[j <- 0#0] j` is gone, as the finding asks. "Into each type that they convert into" is narrower than "every wider type" (P-74: `ZZ64` into `RR64` written out; P-75). "The coercions need no rule about identities" is the judgement's first sentence ("The decision in three sentences"). "Measured once on each path in the judgement's probes" is section 1 (`MaxMinWalk.walk.txt` § 5; `MaxComp.comp.txt`).
- **Wording 1, the reason attached to the conclusion.** "A coercion keeps the arithmetic on both paths, so the coercions need no rule about identities." The next sentence says that a maximum's identity is not carried, so "so" makes the arithmetic the reason for a conclusion that it supports only for sum and product. The judgement gives two reasons: the arithmetic carries zero and one, "and answer 7 never carries an identity across types anyway, since it makes the identity at the fold's own type"; the second is the one that covers the maximum. Proposed: keep "A coercion keeps the arithmetic on both paths." and move the conclusion onto the P-78 sentence: "A reduction makes its identity at its own type (P-78), so the coercions need no rule about identities."
- **Wording 2.** "in the judgement's probes": "the judgement" has no antecedent until "Detail". Proposed: "... was measured once on each path, in the probes of the judgement that "Detail" names; no gated test holds it."
- **Wording 3.** "`tests/simpleSum` asserts the empty `BIG MIN`": the reader could not tell what it asserts. The test catches `EmptyReduction` from `BIG MIN[x<-(0#10),x<0] ...` (read). Proposed: "`tests/simpleSum` asserts that an empty `BIG MIN` raises it".
- **Concept the reader lacked.** "A coercion keeps the arithmetic": the reader doubted it for a rounding conversion. P-74 settles it: "A conversion that is exact is implicit, and a conversion that can lose precision is written out", so every coercion between number types is exact. Define in the `fortress-repo` core, bullet "Numbers are siblings": a coercion is exact; a conversion that can lose precision is written out.
- **Coverage.** Claims 1 to 5 stand; the reader's "two subjects" is the map's one subject (reductions' identities).

### F-85

- **Fidelity: pass.** The three sentences on whose each part is hold at their sources:
  - "The repairs of the generator, `Condition` and reduction declarations are the generator-slips rung's choice, each after a precedent of the library": `rung-generator-slips/REPORT.md` section 5, "The repairs, each with its precedent and the way not taken", which includes the repair of `__bigOperator2`'s call.
  - "The fused branch's cast is the coordinator's call, at a default that the curator has not decided": `rung-body-arguments/REPORT.md` section 3, "`cast[\O0\]` (taken, the coordinator's call on item 46)"; the learning file's item 40, "the coordinator's call by the record, 2026-10-23 ... Default: as built", under its rule "One word of his still changes any of them".
  - "The other way, to widen ... changes when the branch fuses, and is the curator's to decide": section 5, "a choice for Pavol"; section 14, item 7; PLAN-history item 46, "The worker, both skeptics and the judge leave it to him".
  - R-632 (`FIXED`) cut from the entry against the finding's "(R-632)": `resort.md` cuts a closed row's number unless it is the entry's evidence, and the report section is the evidence here. The departure is stated in `proposals.md`. Pass.
  - Both tests call `__bigOperator2` directly (read).
- **Wording.** "no site of these declarations is on the distance": the reader read it as intended but flagged the wording; the old line's pointer "(F-53)" left. Proposed: "and the distance stage counts no error at these declarations".
- **Concepts the reader lacked.** Fusion and `__bigOperator2`'s fused branch (a reduction over a nested big operator run in one pass through `generate2`), which F-242 and its group use too: `references/library.md`, beside "no desugaring calls `__bigOperator2`". "The coordinator": not in the `fortress-repo` core; the short orientation, with "rung" (listed). `Condition`, `cond`, `I0`, `O0`, `L0` and `__builtinFactory1` are the library's own names, read in its source; no definition owed.
- **Coverage.** Claims 1, 2, 3, 4 and 6 stand; claim 5 removed as history, and its decision holds: F-59, F-93 and F-422 hold the casts at the fallbacks, the generator's size and index, and the identity-less reductions; R-628, R-629 and R-631 are `FIXED`. No live file cites F-85. F-285's claims 2 and 6 are in. F-250's pointer "F-85's (`embiggen` typed ...)" is in `repoint.md`, for the applier, correctly.

### F-285

- **Fidelity: pass.** Unchanged from round 1; the fourteen components are `tools/distance/run.sh`'s, and F-53 says the same.
- **Rule failure.** "It follows P-78." without its subject. The reader: "P-78 not glossed", and in F-60 took it for a decision about writing static arguments, whereas P-78's title is about `SUM`'s and `PROD`'s identity. Proposed, P-78's own sentence: "It follows P-78, by which a reduction written with generators writes its static argument where nothing at the call fixes the element type."
- **Wording.** "is refused (R-1159)": the reader could not tell by what. R-1159: the compiled checker types it at `ZeroIndexed`'s and refuses the binding. Proposed: "Compiled under the one library, the checker refuses a pure list's range subscript, strided or not (R-1159)."
- **Concepts.** "clause form": listed (core). Strided and range subscript (`l[a:b:c]`, `l[a:b]`): `references/library.md`. "The library's sites stay written" reads as a state, which it is; `library.md` holds the instruction (`sources.md:1334`). No failure.
- **Coverage.** Claims 1, 3, 5, 7 (its unwritten half), 8 to 12 stand; claims 2, 6 and claim 7's fused half are F-85's; claim 4 removed with the map, and its live citers (`sources.md:1318`, `:1334`; `regression/key.md:120`, `:127`) cite F-285 for the library's written sites, which the opening keeps.

### F-141

- **Fidelity: pass.** The change since round 1, "whose repair changes which declaration runs and is the curator's to decide (R-589)", is the old line's words and R-589's notes ("The repair is the curator's: it changes which declaration runs"). The release holds in the cold read: the reader wrote "do not repair R-589 without the curator. D3 and D5 are defaults, not curator decisions."
- **Rule failure.** "It builds P-48." without its subject, as F-73 and F-78. Proposed: "It builds P-48, by which a type parameter that a call's arguments do not fix takes its bound." (The reader resolved P-48 here, so the failure is the rule's, not comprehension's.)
- **Concepts, listed.** "lone type parameter", "rung", "decision record", "clause form", "deliberate". The reader's doubt how an argument can be "not below the bound" is D5's own case (`decision-record.md` D5: "its bound where every argument's type is a subtype of it"); an argument that converts into the bound without being below it is the other case. No failure.
- **Coverage.** Claims 1 to 5, 8 to 13, 15, 16 stand; claims 6 and 7 are F-228's on `main` ("the declared type and the join are the coordinator's choice"), with F-141's pointer as the condition a reader needs; claim 14 is the few words beside R-589.

### F-228 (not written) and its rows

- F-228's line stays as `main` holds it; `record.py apply` would skip an equal line. Its verdicts agree with R-717 ("inside another clause form that a declared type instantiates") and R-1008 (a method's return, a top-level variable, a field and an assignment do not direct it).
- **R-510, fidelity failure.** "whether before the switch-over, when walk takes the checker's static types, is the curator's." The appositive makes the switch-over the moment at which walk takes the checker's static types. It is not: the skill core defines the switch-over as the compiled path's move onto the interpreter's library, P-12 says "After the switch-over, walk runs the compiled type checker on its programs", and PLAN's Q-walk line puts walk's step "after the switch-over ... or the one after". Review-queue item 80, which `proposals.md` cites, says "walk moves once it has the checker's static types, at Q-walk", not at the switch-over. Proposed: "whether before the switch-over, after which walk takes the checker's static types, is the curator's" (7 more characters: the line becomes 1,200, the limit; trim elsewhere if `wc -c` counts the newline against it).
- **R-510, the rest: pass.** "(F-55)", "(F-228)", "(P-12)" cut; "a field" for "a field declaration" keeps the meaning (`XXXExpectedTypeFixRungT` asserts a field declaration). One defect.
- **R-717: pass.** The new sentence holds at its sources: `LanguageTypes.java`'s `OBJECTS` holds `FlatString`, `CatString`, `EmptyString`, `SubString` only; `BuildEnvironments.java`'s `NATIVE_NUMBER_OBJECTS` holds `ZZ32`, `ZZ64`, `ZZ`, `NN64`, `RR64`; the test binds `zs: List[\ZZ32\] = BIG CONCAT[ys <- <|<|1, 2|>, <|3|>|>] <| 2 y | y <- ys |>`, so the inner join is `ZZ32`, the declared element type. The string half's cut is what the finding allows ("or the clause is cut"). One defect.
- **R-1008: the two corrections pass.** "and overflows; a method's return converts nothing (R-387)": R-387, "a return converts nothing". "on both paths, compiled only where the enclosing call is accepted as written": F-364, "A call's argument has no expected type where the call is accepted without one (P-51)"; F-221, the retry where the enclosing call "is not accepted otherwise". `Functionals.scala` is one file in the tree, so the short path names it.
- **R-1008, wording.** The cut "gives the reduction its expected type in each of these places" to "gives it its expected type in each place" leaves "it" after "a method's return converts nothing (R-387)", whose nearest noun is the return. Proposed: "The checker gives the reduction its expected type there and sums in `RR64`" (3 characters more than now: 1,192).
- Lengths, Python `len` of each line: R-510 1,193 (notes 629), R-717 1,160 (650), R-1008 1,189 (658). None names `F-N` or `P-N`; none holds two defects.

### F-271

- **Fidelity: pass.** "That is the rule of P-48, the decision on the instance of such a type parameter" is P-48's subject; the body's scope is the extract's section 6 ("Functional methods and top-level functions ... are out"; "Method type parameters may not appear in upper bounds"). `Documentation/Specification/` is F-166's restart.
- **Optional wording.** "among other limits": the reader could not tell which. The extract names them: closed types (`comprises`), nominal exclusion (`excludes`) and modularity (section 6). A worker who would cite the proof for a `comprises` or `excludes` case decides otherwise with them: "and it leaves out top-level functions, functional methods, `comprises`, `excludes` and modularity". Not a failure: the old line has the same words.

## `concepts.md` and `repoint.md`

- **False: "the switch-over: the point at which walk runs the compiled checker and takes its static types ... Define it in the `fortress-repo` core".** The core already defines it ("How a program runs": the compiled path moves onto the interpreter's library, and the compiler's prelude is deleted), and P-12 puts walk's checker after it. Drop the line; R-510's wording above needs no new term.
- **False in part: "a worker's choice, the coordinator's call, a `deliberate` row: a choice made at a default by a worker or by the coordinator, not by the curator. Used by ... F-137 (R-509)".** R-509 is deliberate under P-59, which is the curator's ("The curator accepts this as the interpreter's limit"). A `deliberate` row is a departure kept on purpose, either by a decision of the curator (R-509) or at a worker's default (R-592, D3); the entry or row names whose. Define it so in `records.md`.
- **Missing** (each above): the numeral default (core); a coercion target (area part, with "lone type parameter"); a coercion is exact (core, "Numbers are siblings"); fusion and the fused branch (`library.md`); strided and range subscript (`library.md`); "the coordinator" (short orientation).
- `repoint.md`: F-250's line is right; `sources.md:795` should read "F-73, F-137, F-366, ..." (F-55, above).

## What the text adds

Python `len` of each line, old at `main` (`c8f927bd1`).

| Entry | Old | New | Opening old | Opening new |
|---|---|---|---|---|
| F-51 | 621 | 556 | 128 | 109 |
| F-55 | 954 | merged | 167 | |
| F-73 | 970 | 1,301 | 272 | 76 |
| F-78 | 1,256 | 1,421 | 203 | 120 |
| F-137 | 1,451 | 1,578 | 161 | 131 |
| F-60 | 697 | 873 | 140 | 112 |
| F-85 | 1,347 | 1,718 | 271 | 199 |
| F-285 | 1,918 | 1,171 | 296 | 207 |
| F-141 | 2,270 | 2,008 | 178 | 83 |
| F-228 | 2,388 | unchanged | 189 | 189 |
| F-271 | 734 | 819 | 163 | 157 |
| All 11 | 14,606 | 13,833 | | |

Each sentence that the new text adds against `main`, its origin, and the test of "What stays, and what is removed":

- F-51, "Walk converts the scalar, since the container fixes the type variable of the scalar's parameter (F-137)": claim 1's walk half, the mechanism; the test's message. Stays: a worker who meets the operators refused looks at F-137's rule.
- F-73, the `Box[\T\]` sentence: F-51's claim 1, in. "The call's expected type takes part too (F-78)" and "Walk also infers with coercion, from the arguments' run-time types (F-137)": F-55's claim 1, in. Each stays: F-55 merges here and its both-paths claim has no other home.
- F-78, the `Any` sentence: F-55's claim 5, in. "that the curator has not decided": whose (item 2). "gated by `compiler_tests/CoverageReturnInferred`": R-541's reproducer for its cut number. "the order read in the list `attempts`": the evidence and its kind. Each stays.
- F-137, "It builds P-74 ..., and P-46 ...": the finding; stays, with the two fidelity fixes above. The `Box[\T\]` sentence: F-51's walk half. "walk's deliberate departure under P-59": whose. Each stays.
- F-60, ", so the coercions need no rule about identities": the judgement's conclusion; stays for a worker who adds or changes a coercion, with its reason moved (wording 1). "The carrying follows from the arithmetic ..., and was measured once on each path ...; no gated test holds it": the evidence and its kind, required by the shape; stays. Its first clause half repeats the sentence before; it could read "The carrying was measured once on each path ...".
- F-85, the three whose sentences: the finding; each stays (a worker who edits `__bigOperator2` decides otherwise without them). The cast and its device: F-285's claims 2 and 6, in. "which call `__bigOperator2` directly, since no desugaring does": the gates' reach; stays (no program exercises the branch otherwise).
- F-141, "whose repair ... is the curator's to decide": the finding; stays. "workers' choices", "deliberate": whose; stay.
- F-271, "That is the rule of P-48, ...": the finding; stays. "Read in the paper's extract": the evidence's kind; stays.
- F-285: no sentence added.

No added sentence says more than its source, apart from the two pointer glosses of F-137 (fidelity, above) and R-510's appositive (fidelity, above).

## The claims found false, fixed

- F-60's example: cut, as `findings.md`; the judgement measured it only on the compiled path with the compiler's library. Holds.
- F-78's `Functionals.scala:962-966`: replaced by the list `attempts`, which holds the order (read). Holds.
- F-137's R-1211: now R-1249 (read both rows). Holds.
- F-285's "twelve components ... beside `List`'s two imports": the fourteen of `run.sh`. Holds.
- R-717's `LanguageTypes.java` sentence and R-1008's "converts after": fixed from their sources (above). Hold.
