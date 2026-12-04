<!-- The assessor's settlement of the re-sort's round-2 chunk "r2-inference" (11 entries of FACTS, the pilot's holds and F-228 for its rows), 2026-12-04, read at c8f927bd1: re-sort mode (tools/record-clarity/resort.md, "The assessor's part"), with findings.md beside it. -->

# Assessment of the chunk "r2-inference"

Read at `c8f927bd1` (FACTS, POSITIONS and the ledger unchanged since `5bbef4b5d`). Sources: `plan.md` and `findings.md` in this folder; round 1's texts, placements and checks in `runs/pilot-2/inference/` (`proposals.apply`, `proposals.md`, `assessment.md`, `judgement.md`); `tests/pilot-2/gate.md`, "The holds" and gate 5; `judge/R07-pilot-2.md`, sections 1 to 6; `sorting-map-2026-12-02/evidence/remains.md`; the map's section 8; `stale-claims.md`; each entry and row by `facts-extract.sh`; the reports, tests, library and Java or Scala sources named below, in bounded reads. Nothing was run.

"Round 1's text" is the entry's line in `runs/pilot-2/inference/proposals.apply`; the writer starts from it, as `findings.md` says, and changes it only where a settlement below or a finding names. A check that passes has no line.

## The dispositions

| Entry | Disposition | What fails, or the reason it goes to rewrite |
|---|---|---|
| F-51 | reorganize | G1: claim 1 leaves (checker half to F-73, walk half to F-137); the line keeps only claim 2 for F-119 and F-151 (plan head). Round 1's text stands. |
| F-55 | reorganize | G1: merged into F-73; claim 5 to F-78; claim 4 cut to F-137's verdict and R-510. Round 1's placement stands. |
| F-73 | reorganize | G1: takes F-51's checker half and F-55's claims 1 and 2. Round 1's text holds claims 3 and 5, which step 7 already cut: drop them. |
| F-78 | reorganize | G1: takes F-55's claim 5. New: the D4 mark lacks the words that the curator has not decided it (ownership of whose). |
| F-137 | investigate | G1: takes F-51's walk half. Opening fails (two decision numbers, a pointer-only term). Round 1's "(R-1211)" is now R-1249. Claim 7 unsettled (no row, not measured). |
| F-60 | reword | Opening holds a second claim (old line); round 1's added example is false on two of three paths (gate 5 hold). |
| F-85 | reorganize | G4: takes F-285's claims 2 and 6; claim 5 removed. Round 1's choice mark names the wrong owner for the cast (gate 5 hold). F-250's pointer to F-85 for `embiggen` goes wrong when it lands. |
| F-285 | reorganize | G4: gives claims 2 and 6 to F-85. Old line: "twelve components" false, line numbers, opening with a pointer and two claims. Round 1's text stands. |
| F-141 | reorganize | Claims 6 and 7 leave (already in F-228); round 1's text cut the few words that say R-589's repair is the curator's (gate 1 hold). |
| F-228 | reword | Rows only: its line stays word for word (plan head). It goes to the writer so that R-717 and R-1008, which name it, land rewritten with their notes corrected; R-510 lands with G1. |
| F-271 | reword | Opening holds a decision's number (gate 6 hold). Round 1's body stands. |

Counts: keep 0, reword 3 (F-60, F-228, F-271), reorganize 7 (F-51, F-55, F-73, F-78, F-85, F-285, F-141), investigate 1 (F-137). All eleven go to the writer. No entry is keep: none of them meets "plan.md says that it stays as it is and no claim comes to it or leaves it" except F-228, whose rows must land with it (`reports/R2-prep.md`, section 4: "the held rows ... ride with a landed entry that names them: F-228 (R-717, R-1008, R-510)"). `record.py apply` skips an entry line equal to the entry, so F-228's line may be written as it stands.

The mechanical checks of `resort.md`, run on round 1's `proposals.apply` and `proposals.rewrite`: they print the openings of F-137 ("by P-74's promotion ... (P-46)") and F-271 ("gives P-48's instance rule"), and no row line. On `main` they also print F-285's opening ("(F-288)"), which round 1's text cures.

## The groups, as they land

- **G1: F-51, F-55, F-73, F-78, F-137, with R-510 and `sources.md:795`.** Lands as one, as round 1's judge ruled. F-55 merges into F-73; F-51's claim 1 goes to F-73 (checker) and F-137 (walk); F-51 keeps claim 2 as its whole line; F-55's claim 5 goes to F-78. The release is F-137's opening. Two more repairs are owed in the group (F-73's claims 3 and 5 dropped; F-137's tuple row R-1249), and one whose-mark (F-78, below).
- **G4: F-85 and F-285.** Lands as one. F-285's claims 2 and 6 go to F-85. The release is F-85's choice mark. One repoint is owed outside the chunk (F-250, below).
- **F-60, F-141, F-271:** each alone.
- **F-228:** its line stays; R-717 and R-1008 ride with it.

## The entries

### F-51: reorganize (G1)

- **Settled, plan head.** F-119 and F-151 (chunk arrays, landed at `63c3f1451`) do not state claim 2. F-119 holds the eight scalar-extension declarations and their bounds; F-151 holds the four vector and matrix juxtapositions with a scalar `T`. Neither says that under walk a `ZZ32` scalar with `RR64` elements is accepted. So F-51 keeps claim 2 as its whole line, in round 1's words, which the applier cuts once a pass on F-119 and F-151 takes it. Round 1's line is the right text: its opening holds no number, and `tests/InferCoercionRungK.fss` asserts each operator under walk (round 1's judge, read).
- **Settled, claim 1.** R-388 is `FIXED`; its compiled reproducer `compiler_tests/CoercionGenericFnCompiledRungC` is among F-73's gates, so the number is cut and the property stands in F-73 and F-137.
- No live file cites F-51 (`git grep -w F-51` of the skills, PLAN, the review queue, POSITIONS, the orientation tools and the tests).

### F-55: reorganize (merged into F-73, G1)

- **Settled.** Round 1's placement holds at the base: claims 1 and 2 in F-73 (with walk's half as F-73's pointer to F-137), claim 3 removed (a list of pointers), claim 4 as F-137's verdict with R-510 holding the example, claim 5 in F-78 with F-296 ("bounds a type parameter declared without a bound by `Any`, as walk does").
- **Map against the rules (as round 1).** The map sends claim 4 (walk's R-510) and claim 5 (the `Any` bound) to F-73, whose opening (the compiled checker's inference with coercion) would lead a reader to neither: claim 4 goes to F-137's verdict, claim 5 to F-78.
- **Live citer:** `.claude/skills/fortress-repo/references/sources.md:795`, "F-55, F-73, F-366, F-128, ...": cite F-73 once and cut F-55 (`repoint.md`).

### F-73: reorganize (G1)

- **Settled, plan head.** Step 7 of the export landing (`ca0d11e17`) cut claim 3 (F-408 holds "A coerced declaration ranks below one that needs no coercion. A tie among coerced declarations is refused, "Ambiguous coercion", outside three narrow cases"), and step 7 of the numerals landing (`148713438`) cut claim 5 (F-366 holds the tied numeral, with `InferNumeralTie` among its tests). Round 1's text still holds both, with `XXXInferAmbiguousCoercion`, `XXXInferSigmaTie`, `InferNumeralTie` and their report pointers: the writer drops those two sentences and their tests, and F-73 does not take them back.
- **Settled, claim 4.** F-342 still holds "A type parameter that numerals alone fix takes the narrowest default holding them all"; the pointer "(F-342)" stands.
- **Settled, claim 7.** R-506's notes hold "A lone parameter that numerals alone fix takes their default, its one choice", so round 1's bare verdict is right.
- Live citers: `sources.md:795`, `:1190`, `regression/key.md:69`; all keep F-73 (`:795` loses F-55 beside it, G1's repoint).

### F-78: reorganize (G1, takes F-55's claim 5)

- **Settled, the stale check.** `Functionals.scala:962-966` does not hold the order; the list `attempts` in `scala_src/typechecker/impls/Functionals.scala` does, in the claim's order: subtyping without the context, subtyping with it, coercion with it, coercion without it, the first kept when its result converts to the context (`kept`). Round 1's text cites the list; it stands.
- **Ownership fails, whose a choice is:** round 1's text marks the second and fourth attempts "a worker's choice (`compile-ladder/rung-instance-bound/decision-record.md`, D4)", and the old line "an agent's choice, the instance-bound rung's (its decision record, D4)". Neither says that the curator has not decided it. He has not: review-queue item 2, "The checker's third and fourth attempts at a call", stands in "(b) Consequential" with "Whether the fourth, the last fallback, goes too is his to say, since no source says that he saw it" (`review-queue.md:130-134`; item 273, `:1079`, repeats it). `resort.md`, "The shape of an entry": "The few words say whose the choice is, and that the curator has not decided it where he has not". The decision it changes: a worker who would drop or rely on the second or fourth attempt. Fix: "a worker's choice that the curator has not decided (D4 of the decision record)"; item 2 goes in the note line, not the entry.
- **Settled, R-541.** `FIXED`; its reproducer `compiler_tests/CoverageReturnInferred` is named as the claim's gate in round 1's text.
- Live citers: `review-queue.md:130`, `:134`, `:1079`, `regression/key.md:141`, `sources.md:794`; all keep F-78.

### F-137: investigate (claim 7); the rest goes to rewrite (G1)

- **Opening fails:** "Under walk, a generic call's static arguments are inferred with coercion, by P-74's promotion, also for the declaration that an overloaded call chooses (P-46)." Two decision numbers and "promotion", a term that only P-74 defines (`resort.md`, "The shape of an entry"; the mechanical check prints it). Fix, as `findings.md`: "Under walk, a generic call's static arguments are inferred with coercion, also for the declaration that an overloaded call chooses." The body says that it builds P-74 (the declared coercions between integer widths) and P-46 (a conversion never changes which declaration runs when one fits).
- **Settled, since round 1: the tuple row.** Round 1's text has "nor a varargs parameter (R-511) or a tuple parameter (R-1211) over mixed widths". The ledger split R-1211 on 2026-12-04 at 11:10 (`6cf554cb6`, "Repointed to R-1249: F-137 and P-76 ... F-92 keeps R-1211"): R-1249 is the tuple parameter `(T, T)`, `tupS[\T\](p: (T, T))`; R-1211 keeps a lone type parameter over tuple arguments, F-92's. `main` already reads "(R-511, R-1249)". Write R-1249 for the tuple parameter. `plan.md`'s head ("(R-511, R-1211)") predates the split.
- **Comprehension, minor:** the body keeps "Walk promotes from the run-time types". "Promote" is P-74's word; list it in `concepts.md` with "lone type parameter", or say what walk does ("Walk chooses the wider type from the run-time types").
- **Unresolved, claim 7 (no row; `remains.md` section 3):** "Nor does it reach, by inference and not measured, a numeral that fits `ZZ32` passed alone for a parameter whose bound a `ZZ32` neither extends nor coerces into, since walk reads such a numeral as a `ZZ32` (P-76)." Round 1's queue item 7 holds the question, unanswered at the base. The specification asks for the case ("The Static Arguments of a Call"), and `ledger-find` found no row in round 1. **Narrow question:** under walk, does `f[\T extends B\](x: T)` called `f(3)` fail, for a bound `B` that a numeral converts into but that `ZZ32` neither extends nor coerces into? One run settles it: a failure is a new row of class `implementation gap (walk)` that F-137 names; a pass cuts the sentence. Until then the writer keeps it as it stands.
- **Settled, R-509.** Class `deliberate (walk)`; round 1's "walk's deliberate departure under P-59 (R-509)" keeps whose it is.
- Live citers: `review-queue.md:1078` (item 272), `regression/key.md:69`; both keep F-137.

### F-60: reword

- **Opening fails (the old line, which the hold keeps):** "..., but not a maximum's identity". A second claim, which the body states again. Round 1's opening cures it.
- **Scope fails (round 1's added sentence):** "So the coercions need no rule about identities: where a sum's zero is converted, as at `s: ZZ64 = SUM[j <- 0#0] j`, it is the wider type's zero, and a converted one is the wider type's one." **Settled, as `findings.md`:** the example converts only on the compiled path with the compiler's library, whose `opr BIG +(): ReductionZZ32` has no static parameter (`Library/CompilerLibrary.fsi`, read); `reviews/max-min-identities-judgement.md` section 1 measured it there only ("On the compiled path, where the coercion is real (`MaxComp.comp.txt`)"). Under walk the local variable's declared type directs the sum (F-228), and the one library's `SUM` is self-bounded (`opr SUM[\T extends AdditiveGroup[\T\]\]()`, `Library/FortressLibrary.fsi`, read), so the checker writes `ZZ64` from the expected type (F-364): nothing is converted on those two. Drop the example. With it gone, the rest of the clause after the colon restates the opening ("carry a sum's zero and a product's one into each type that they convert into"), so only "So the coercions need no rule about identities" can stay; it is the judgement's own conclusion ("The decision in three sentences") and answers the curator's question whether a coercion must keep an identity. Keep it only as what the claim means for the work.
- **Settled.** P-78 cites F-60 for a maximum's identity ("F-60: a maximum's identity is its type's least value, which a coercion into a wider type does not carry"); round 1's body keeps it. `tests/simpleSum` asserts the empty `BIG MIN`; round 1 states the kind of evidence ("measured once on each path in the judgement's probes; no gated test holds it"), which the judge read at its source.

### F-85: reorganize (G4)

- **Present meaning and evidence fail (round 1's text):** "Each form follows a precedent of the library, the generator-slips rung's choice (`compile-ladder/rung-generator-slips/REPORT.md` section 5)." **Settled, by reading:**
  - The `Condition` and generator repairs are the generator-slips rung's, each with its precedent and the way not taken (`rung-generator-slips/REPORT.md` section 5).
  - The fused branch's `cast[\O0\]` is not: climb batch 22's rung R took it, "`cast[\O0\]` (taken, the coordinator's call on item 46)" (`rung-body-arguments/REPORT.md` section 3, "For the arm"). That item now stands in `review-queue-learning-2026-11-05.md` as item 40, "The fused big operator's declared type (item 46)": "Landed: ... the coordinator's call by the record, 2026-10-23 ... Default: as built", under the learning file's rule that each such item "landed at a default ... one word of his still changes any of them".
  - Widening the arm's pattern to `BigOperator[\I0,O0,I0,L0\]` instead, which changes when the arm fuses, the generator-slips rung left to the curator: "a choice for Pavol" (section 5, `__bigOperator2`), "For Pavol" (section 8, R-632), "R-632's fork" (section 14, item 7). The learning file: "widening the arm's pattern instead can be done at any time."

  So the few words: the repairs the generator-slips rung's choice, each after a precedent of the library (section 5); the cast the coordinator's call, at a default that the curator has not decided (`rung-body-arguments/REPORT.md` section 3); widening the pattern instead the curator's to decide (`rung-generator-slips/REPORT.md` section 5). The decision they change: a worker who edits `__bigOperator2` would otherwise widen the pattern as a free repair, or take the cast for the curator's ruling. Item 46 (item 40 of the learning file) goes in the note line, as `findings.md` says.
- **Where `findings.md` and the rules differ: "(R-632)".** `findings.md` writes "the widened pattern the curator's to decide (R-632)". R-632 is `FIXED` (`bd00ad997`), and its line holds only "fixed `bd00ad997`; full text: history, R-632"; the curator's open way is in the reports and the learning file, not in the row. `resort.md`: "A closed row's number is cut, unless the row is the entry's evidence". Cite `rung-generator-slips/REPORT.md` section 5 (and 14, item 7) as the pointer, and name R-632 in the note line; keep R-632 in the entry only if the writer reads its history as the evidence, and say so in `proposals.md`. Any wording proposed again is checked at its source (`fix.md`, step 2).
- **Settled, claim 5 (removed).** R-628 and R-629 are `FIXED`; F-59 states the casts at the identities' fallbacks; F-422 states the lifted type. No live file cites F-85 (the skills, PLAN, the review queue, POSITIONS, the orientation tools, the tests).
- **Consistency, outside the chunk: F-250's pointer.** F-250 (chunk comprises, landed) reads "... and F-85's (`embiggen` typed `BigReduction[\T,T\]`)". `main`'s F-85 states `embiggen` only as a pointer back to F-250 ("F-250 holds ... the typed `embiggen`"), and round 1's F-85 drops it. `embiggen`'s typing was climb batch 17's rung L (R-631, `FIXED` `2b1cd8e63`), not one of F-85's repairs. When G4 lands, F-250's "F-85's" points at an entry that does not state it. It goes to `repoint.md`, "FACTS and POSITIONS, for the applier": in F-250, cut "F-85's" and keep "`embiggen` typed `BigReduction[\T,T\]`" as F-250's own words (R-631 is closed, so no row number replaces it). Round 1's judge left it so while F-85 was held ("`embiggen` keeps its pointers as they stand").

### F-285: reorganize (G4)

- **Settled, the stale check.** `tools/distance/run.sh` lists fourteen components (its `COMPONENTS`, and its header "fourteen components, the prelude's twelve and the two that List imports"); F-288 says fourteen. Round 1's "the fourteen components that the distance checks" stands.
- **Opening fails (the old line):** "... in the twelve components that the distance checks beside `List`'s two imports (F-288); `__bigOperator2`'s fused arm casts its result to `O0`." A false count, an entry number, a second claim. Round 1's opening cures each.
- **Rule (the old line):** line numbers throughout ("`Library/FortressLibrary.fss:4677`, `:4674`", "`Library/List.fss:151`", "`:1678`", "`:2824`", "`Library/PureList.fss:73`"). Round 1 cut the site list (claim 4, the map's cut; the distance stage gates the claim).
- **A row restated (the old line):** "since `PureList`'s api declares none and the checker types it at `ZeroIndexed`'s (R-1159)". Round 1's bare verdict cures it.
- Round 1's text stands; claims 2 and 6 go to F-85 (G4). Live citers `sources.md:1318`, `:1334`, `regression/key.md:120`, `:127` cite F-285 for the library's written sites and keep it.

### F-141: reorganize

- **Ownership fails, whose a decision is (round 1's text):** "a generic passed over at dispatch when its arguments have several minimal common supertypes (R-589)." The old line ends "(R-589), whose repair changes which declaration runs, the curator's to decide". **Settled, as `findings.md` and R07 section 1, gate 1:** over both pilot runs, 0 of 4 new whole-entry readers and 3 of 4 old readers told the four defects that the rung repairs (R-591, R-612, R-616, R-587) from the one that is the curator's. R-589's notes now say "The repair is the curator's: it changes which declaration runs and what `declaredBelow` answers at load"; the entry says it too: "its repair the curator's to decide (R-589)" or the old line's words. Whose a decision is, is no status (`resort.md`).
- **Settled, claims 6 and 7.** F-228's line on `main` holds both ("the declared type and the join are the coordinator's choice (`compile-ladder/rung-walk-elements/REPORT.md` section 1)"); round 1's "A clause form that writes no static argument follows its own rule (F-228)" is the pointer F-141 needs. Claim 14 is in R-589's notes in words. F-141 takes neither back (`findings.md`).
- **Opening fails (the old line):** "..., and a lone one with no narrowest candidate takes its bound where every argument is below it." A second claim; round 1's opening cures it.
- **Settled, D3 and D5.** Round 1 marks them "workers' choices, defaults of the walk-instance rung's decision record", and D3 "deliberate, R-592" (R-592's class is `deliberate (walk)`; review-queue item 80, `:834`, "P-12 settles it: walk moves once it has the checker's static types"). The marks keep whose they are.
- Live citers: `review-queue.md:834`, `:835`, `regression/key.md:141`, `sources.md:794`; all keep F-141.

### F-228: reword (rows only; its line stays)

- Every check passes on its line as `main` holds it (round 1's text): the opening names the clause form, holds no number; no line number; the defect sentences are bare verdicts with their rows; the coordinator's choice is marked with its report section; its seven gates exist. Its verdicts agree with R-717's claim ("inside another clause form whose instance a declared type fixes") and R-1008's (a method's return, a field, a top-level variable, an assignment do not direct it). The section-8 item on F-114's five examples was settled at round 1 (F-114 applied, "read in the five examples' source").
- It goes to the writer for the rows that name it: R-717 and R-1008 (below), and R-510 with G1. Its line is written as it stands, or not at all; `proposals.md` says which.

### F-271: reword

- **Opening fails (round 1's text and the old line):** "The type group's POPL 2019 paper gives P-48's instance rule: a type parameter that a call's arguments do not fix takes the intersection of its upper bounds." A decision's number (the mechanical check prints it). Fix, as `findings.md`: "The type group's POPL 2019 paper gives the instance rule that a type parameter that a call's arguments do not fix takes the intersection of its upper bounds"; the body names P-48 with its subject (the instance of a type parameter that a call's arguments do not fix).
- **Settled.** Round 1's body stands (the proof's scope as the extract's sections 1, 6 and 8 give it). Live citers `review-queue.md:158`, `:162` (item 325) keep F-271.
- Not this chunk's to change: F-166 (chunk harness, landed) also states "The type group's POPL 2019 paper is later than both (F-271)", and F-271 points back to it. The two agree; the duplicate is F-166's to drop in a later pass.

## The rows that the writer rewrites

A row never names an entry or a decision (`resort.md`, "Defects and ledger rows"). Each lands whole, each sentence that states a behaviour checked against the entry that owns it.

- **R-510** (with G1): cut "(F-55)", "(F-228)" and "(P-12)". The decision's substance in words: "whether before the switch-over, when walk is to take the checker's step, is the curator's" (P-12: after the switch-over walk runs the checker and uses its coercions). Round 1's `proposals.rewrite` line is the text, with that phrase. **Checked, the whole row:** "`i: ZZ64 = idK(3)` answers `3 : ZZ64`, since the binding converts a result that is the type parameter itself" agrees with F-128 (walk converts at a typed binding); "A clause form takes the binding's declared type; a generic call does not" with F-228; "The compiled checker fixes `T = ZZ64`" with F-78 and F-87; `XXXExpectedTypeFixRungT` exists and asserts a field declaration (`:13`, `:29`). No other sentence needs a change.
- **R-717:** cut "(F-228)". **Settled, the sentence at issue:** "A value of the five native number objects or the four string objects is read at its trait (`LanguageTypes.java`), so the integer case holds (`tests/NestedComprehensionDeclaredTypeWalk`)." `LanguageTypes.java`'s table `OBJECTS` holds `FlatString`, `CatString`, `EmptyString` and `SubString` only (read). The number types are objects of their own names: `NATIVE_NUMBER_OBJECTS` in `interpreter/evaluator/BuildEnvironments.java` lists `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` (read), as F-379 and F-344 state. The test binds `zs: List[\ZZ32\] = BIG CONCAT[ys <- <|<|1, 2|>, <|3|>|>] <| 2 y | y <- ys |>` (read): each inner comprehension is built at its elements' join, `ZZ32`, which is the outer's declared element type itself, so `List`'s invariance refuses nothing. The right sentence: the integer case holds because a `ZZ32` value's run-time type is the object `ZZ32`, so the inner join is the declared element type (`tests/NestedComprehensionDeclaredTypeWalk`). The string half is cut: the row's claim and its test need it not, and no bounded read here shows that `__elemsOf`'s join goes through `LanguageTypes.traitOf` (its callers are `EvaluatorBase`'s three inference reads and `FTraitOrObject.toString`). **Checked, the rest:** the outer's instance at `Shape` and the inner's at `Circle` agree with F-228 ("another clause form's body" does not direct it).
- **R-1008:** cut "(F-228)". **Settled, the sentence at issue:** "elsewhere it sums at its elements' join, `ZZ32`, and converts after." At a method's return, the row's own example, walk converts nothing: the interpreter's return check is switched off (R-387: "a return converts nothing"), and F-128 lists "a value other than a numeral at a declared return" as not converted. At an assignment walk does convert a value (F-128: "at a typed binding or assignment"), so the sentence is not wrong everywhere; but in each of the four places the sum is taken at `ZZ32`, where the test's sum overflows before any conversion. The right sentence: elsewhere it sums at its elements' join, `ZZ32`, and a method's return then converts nothing (R-387). **A second sentence, checked against its owner:** "A call's argument is summed in the body's type on both." On the compiled path that holds only where the enclosing call is accepted without an expected type: F-364, "A call's argument has no expected type where the call is accepted without one (P-51), so a reduction there runs at its body's type"; otherwise the checker retries the enclosing call at each declaration's parameter type (F-221, R-705's notes), and the reduction takes that type. Scope it: "where the enclosing call is accepted as written". The rest agrees with F-228 and F-364.

None of the three rows names a second defect that could be closed apart.

## Repoints

- `.claude/skills/fortress-repo/references/sources.md:795`: "F-55, F-73, F-366, F-128, ..." becomes "F-73, F-366, F-128, ..." (F-55 merged into F-73, cited once).
- FACTS, for the applier: F-250's "and F-85's (`embiggen` typed `BigReduction[\T,T\]`)": cut "F-85's" (see F-85).
- `record.py merge` repoints the FACTS and POSITIONS pointers to F-55 (none today: `facts-extract.sh 'F-55+'`, pointed to by 0 entries; R-510 by the rewrite).

## For the chunks that follow

- F-51 keeps claim 2 as its whole line until a pass on F-119 and F-151 (chunk arrays, landed) takes it; then the applier retires F-51 as merged into the entry that holds that claim.
- Nothing else crosses: F-73's claims 3 and 5 stand in F-408 and F-366; F-141's claims 6, 7 and 14 stand in F-228 and R-589.

## Observed outside the chunk, for the coordinator

- R-592's notes end "Open for the curator: whether walk moves once it has one", while review-queue item 80 (`:834`) says "Settled or stale. P-12 settles it: walk moves once it has the checker's static types". R-592 names no entry of this chunk now, so this chunk does not rewrite it; it is for the ledger pass.
