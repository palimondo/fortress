<!-- The writer's proposals for round 2's chunk "r2-inference" of the FACTS re-sort, 2026-12-04: each entry's clean line, its change of meaning, where each claim of plan.md now stands, the corrections that findings.md asks for, and the questions for the curator. -->

# Proposals for chunk "r2-inference"

Files beside this one: `proposals.apply` (the lines for `record.py apply`), `proposals.rewrite` (the rows R-510, R-717 and R-1008), `repoint.md`, `clean.txt` and `concepts.md`. No row is added and no entry is split, so there is no `proposals.add` and no `splits/`.

Each entry starts from round 1's text (`runs/pilot-2/inference/proposals.apply`), whose placement of each claim passed round 1's judge. This file gives that placement again in short, and says in full only what changed since round 1: the corrections that `findings.md` and `assessment.md` ask for. Claim numbers are `plan.md`'s.

The mechanical checks of `resort.md` print nothing on `proposals.apply` and `proposals.rewrite`.

## The departures from the map, in one place

These are round 1's, kept.

- **F-51's claim 2 stays in F-51, not in F-73.** It is on the library's array-scalar operators, whose owners are F-119 and F-151 (chunk arrays). F-73's opening, the checker's inference, would not lead a reader to it. F-119 and F-151 landed without it, so F-51 keeps it as its whole line.
- **F-55's claim 4 is cut as F-137's verdict and R-510's description, not moved to F-73.** F-73's opening is the compiled checker's; the claim is walk's.
- **F-55's claim 5 goes to F-78, not F-73.** It is the instance of a parameter that nothing fixes, which is F-78's opening.
- **F-285's claims 2 and 6 go to F-85.** F-85 states the same cast; one entry holds it.
- **F-73 does not take back its claims 3 and 5.** The map moves them to F-408 and F-342. Step 7 of chunks export and numerals cut them from F-73; F-408 and F-366 hold them now.

## F-51 (kept for a pass on F-119 and F-151)

- F-51 **Under walk, the library's array-scalar and matrix-scalar operators take a `ZZ32` scalar with `RR64` elements.** This holds for `+` and `-` with the scalar on either side, for `MIN` and `MAX`, and for a matrix's juxtaposition with the scalar on either side and its `DOT` with it. Walk converts the scalar, since the container fixes the type variable of the scalar's parameter (F-137). Gated by `tests/InferCoercionRungK.fss`. Detail: `reviews/numeric-hierarchy-integration-review/row388-container-probe.md`, the probe in which both paths refused this conversion before its repair.

Meaning: unchanged. Round 1's text, unchanged.

- Claim 1: the checker's half is F-73's sentence "A type parameter that another argument fixes, through a type such as `Box[\T\]`, also lets a narrower argument convert ..."; walk's half is F-137's sentence "As in the compiled checker (F-73), a type parameter that another argument fixes ...". R-388's number cut (fixed; its compiled reproducer `CoercionGenericFnCompiledRungC` is among F-73's gates).
- Claim 2: the whole line, with its gate and probe. It waits for a pass on F-119 and F-151; then the applier cuts these words and retires F-51 as merged into the entry that holds the claim. The words are the whole line above.
- Claim 3 ("F-73 and F-137 give each path's rule"): removed. Decision looked for: a worker who needs either path's rule. Each entry's opening leads there.
- Claim 4: `InferCoercionShapes` is F-73's gate; `InferCoercionRungK` serves claim 2 and claim 1's walk half, so it is F-51's gate and F-137's.

## F-55 (merged into F-73)

No line of its own. Round 1's placement, unchanged.

- Claim 1: the checker's half is F-73's opening; walk's half is F-73's pointer "Walk also infers with coercion, from the arguments' run-time types (F-137)". The expected type is F-73's "The call's expected type takes part too (F-78)".
- Claim 2: F-73's first sentence.
- Claim 3 (pointers to F-73, F-137, F-87): removed. Decision looked for: a worker who needs the rules or contexts. Each opening leads there.
- Claim 4: removed as a restatement. F-137 holds the verdict, "a static argument that only the call's result mentions, at a typed binding (R-510)", and R-510 holds the example and the mechanism.
- Claim 5: F-78, "A type parameter declared without a bound is bounded by `Any`, on both paths (F-296), so one that nothing fixes takes `Any`".
- Live citer: `sources.md:795`, in `repoint.md`. Fix round (`check.md`, F-55, coverage): it cites F-55 for promotion on both paths, so it becomes "F-73, F-137, F-366, ...", not F-73 alone.

## F-73

- F-73 **The compiled checker infers a generic call's static arguments with coercion.** A type parameter that is the whole type of each parameter it occurs in, as `T` in `pick[\T\](x: T, y: T)`, takes the narrowest type that every one of its arguments converts into and its bound permits. It looks for that type among the arguments' static types, their coercion targets and its bound, the bound only when it is a trait type other than `Object` or `Any`. A type parameter that another argument fixes, through a type such as `Box[\T\]`, also lets a narrower argument convert at a parameter typed `T`: for `scale[\T\](b: Box[\T\], x: T)` and `b: Box[\RR64\]`, `scale(b, 3)` takes `T = RR64` and converts the `3`. The call's expected type takes part too (F-78). Walk also infers with coercion, from the arguments' run-time types (F-137). It builds P-74, by which a generic call over mixed integer widths takes the narrowest type into which its arguments coerce, and P-49, by which the checker tries a call by subtyping first and coerces its arguments only when that attempt is not kept. A type parameter that numerals alone fix, with no expected type, takes the narrowest default that holds them all (F-342). The coercion attempt refuses a call with a function argument whose parameter type is not written, as `fn x => x` (R-507), and a call beyond 64 combinations of candidate types (R-506). Gated by `compiler_tests/NatLitArgChecker`, `CoercionGenericFnCompiledRungC` and `InferCoercionShapes`. Detail: `compile-ladder/rung-inference-checker/REPORT.md` section 3.2.

Meaning: unchanged against the line on `main`.

- Changed since round 1: round 1's two sentences on claims 3 and 5 are dropped, with their tests (`XXXInferAmbiguousCoercion`, `XXXInferSigmaTie`, `InferNumeralTie`) and their report pointers. Step 7 of chunk export (`ca0d11e17`) moved claim 3 to F-408, and step 7 of chunk numerals (`148713438`) moved claim 5 to F-366. Both already hold them.
- Claim 1: the opening and sentence 1; the example moved out of the opening. Claim 2: sentence 2. Claim 4: the pointer to F-342, which still holds the rule. Claims 6 and 7: bare verdicts; R-506's description is the row's. Claim 8: the gates.
- In: F-51's checker half and F-55's claims 1 and 2. The opening leads a reader to them: they are cases of the checker's inference with coercion.
- Added (round 1): "The call's expected type takes part too (F-78)". Decision: a worker who sees a call instantiate otherwise in a typed context looks at F-78's order of attempts.

## F-78

- F-78 **The compiled checker instantiates a type parameter that nothing at a call fixes at the intersection of its upper bounds.** It never gives `BottomType`. It builds P-48, by which a type parameter that a call's arguments do not fix takes its bound, and P-49, by which the checker tries a call by subtyping first and coerces its arguments only when that attempt is not kept. A type parameter declared without a bound is bounded by `Any`, on both paths (F-296), so one that nothing fixes takes `Any`. Where the call has an expected type, the checker tries the call in this order: subtyping without the expected type, kept when its result converts to it; subtyping with the expected type; coercion with it; and coercion without it. The second lets a call type-check where a function argument is written without a parameter type, as `fn x => x`, and only the expected type fixes that type, since the coercion attempt cannot check such an argument (R-507). P-49 decides the first and the third; the second and the fourth are a worker's choice that the curator has not decided (`compile-ladder/rung-instance-bound/decision-record.md`, D4). An argument of intersection type fixes a parameter at the whole intersection, not at one conjunct; gated by `compiler_tests/CoverageReturnInferred`. On the compiled path every instance at an intersection type dies as it loads (R-559), among them the one that an intersection argument fixes and the meet of an unfixed parameter's bound with an unrelated expected type. Gated by `compiler_tests/InferResultOnly*` and `InferContextKeepsFit`; the order read in the list `attempts` of `scala_src/typechecker/impls/Functionals.scala`. Detail: `compile-ladder/rung-instance-bound/REPORT.md` sections 1 and 7.

Meaning: unchanged.

- Changed since round 1: "a worker's choice" is now "a worker's choice that the curator has not decided". Ground: `assessment.md`, F-78; review-queue item 2 (`review-queue.md:130-134`) and item 273 hold the curator's open question on the fourth attempt. The items go in the note line. Decision that the words change: a worker who would drop or rely on the second or fourth attempt would otherwise read it as settled.
- Claims 1 to 7: as round 1. The order is cited by the list `attempts`, since `Functionals.scala:962-966` no longer holds it. R-541's number (fixed) is replaced by its reproducer. R-559's cause is the row's.
- In: F-55's claim 5.

## F-137

- F-137 **Under walk, a generic call's static arguments are inferred with coercion, also for the declaration that an overloaded call chooses.** It builds P-74, by which a generic call over mixed integer widths takes the narrowest type into which its arguments coerce, and P-46, by which an overloaded call chooses its declaration first and only then instantiates it, so that a conversion other than a numeral's own never changes which declaration runs when one already fits. A lone type parameter takes the narrowest of its arguments' run-time types, their coercion targets and its bounds that admits every argument. So `ZZ32` with `ZZ64` gives `ZZ64`. `ZZ64` with `RR64` gives the declared bound, the only candidate that admits both, since a `ZZ64` goes into `RR64` only when written out (P-74). With no narrowest candidate, it takes its bound or the arguments' join, as F-141 says. As in the compiled checker (F-73), a type parameter that another argument fixes, through a type such as `Box[\T\]`, lets a narrower argument convert at a parameter typed `T`. Walk chooses the type from the run-time types, so where a static type is wider than its value the two paths instantiate differently, walk's deliberate departure under P-59 (R-509). The rule does not reach a static argument that only the call's result mentions, at a typed binding (R-510), nor a varargs parameter (R-511) or a tuple parameter (R-1249) over mixed widths. Nor does it reach, by inference and not measured, a numeral that fits `ZZ32` passed alone for a parameter whose bound a `ZZ32` neither extends nor coerces into, since walk reads such a numeral as a `ZZ32` (P-76). Gated by `tests/InferCoercionRungK.fss`. Detail: `compile-ladder/rung-inference-walk/REPORT.md` sections 2 and 9.

Meaning: unchanged.

- Changed since round 1, the opening (`findings.md`, F-137): "by P-74's promotion" and "(P-46)" left it. The opening now holds no decision number and no term that only a pointer defines. The body's new sentence 1 names both decisions with their subjects, from their POSITIONS texts. Fix round (`check.md`, F-137, fidelity 1 and 2, and the wording point with them): P-74's gloss is its own sentence on generic calls, "A call of a generic function with arguments of mixed widths infers, on both paths, the narrowest type into which its arguments coerce", with "integer" from its title; my first "number widths" said more than P-74. P-46's gloss now keeps its exception ("except a numeral's own conversion", its title) and says the order that settles the cold reader's two readings of "also for the declaration that an overloaded call chooses": P-46, "Only then is the chosen declaration instantiated by promotion"; `rung-inference-walk/REPORT.md` section 2, "the chosen generic declaration is instantiated again by the rule before it is applied".
- Changed since round 1: "Walk promotes from the run-time types" is now "Walk chooses the type from the run-time types". "Promote" is P-74's word, and the reader of this entry lacks it.
- Changed since round 1: the tuple parameter is R-1249, not R-1211. The ledger split R-1211 (`6cf554cb6`): R-1249 is the tuple parameter `(T, T)`; R-1211 keeps F-92's case. `main` already reads R-1249.
- Claim 1: the opening and sentence 1. Claim 2: sentence 2; the definition of a lone type parameter is in `concepts.md`. Claim 3: kept. Claim 4: a pointer to F-141. Claim 5: marked as walk's deliberate departure under P-59; R-509's class is `deliberate (walk)`. Claim 6: bare verdicts. Claim 7: kept as it stood (question 1). Claims 8 and 9: kept.
- In: F-51's walk half.

## F-60

- F-60 **The coercions between number types carry a sum's zero and a product's one into each type that they convert into.** A coercion keeps the arithmetic on both paths. A maximum's identity is its type's least element, which a coercion does not carry; `ZZ` and `QQ` have none. The library's generic `BIG MAX` and `BIG MIN` have no identity, so an empty one raises `EmptyReduction`. A reduction makes its identity at its own type (P-78), so the coercions need no rule about identities. The carrying follows from the arithmetic that a coercion keeps, and was measured once on each path, in the probes of the judgement that "Detail" names; no gated test holds it. `tests/simpleSum` asserts that an empty `BIG MIN` raises `EmptyReduction`, and an empty `BIG MAX` raised under walk when measured (`reviews/flattening-questions-ways.md`, "Question 1", section 2). Detail: `reviews/max-min-identities-judgement.md` sections 1 and 2.

Meaning: changed in one place, as round 1. "Into every wider type" is now "into each type that they convert into": a `ZZ64` goes into `RR64` only when written out (P-74), and `NN32` does not yet go into `RR64` (P-75). The claim is narrower, not broader.

- Changed since round 1 (`findings.md`, F-60): the example `s: ZZ64 = SUM[j <- 0#0] j` and the clause around it are cut. The example converts only on the compiled path with the compiler's library, whose `opr BIG +(): ReductionZZ32` has no static parameter. Under walk the local variable's type directs the sum (F-228), and with the one library the checker writes `ZZ64` from the expected type (F-364), so nothing converts there. Without the example, the rest of that clause restated the opening, so it is cut too.
- Fix round (`check.md`, F-60, wordings 1 to 3): "so the coercions need no rule about identities" now follows "A reduction makes its identity at its own type (P-78)", the judgement's reason that covers the maximum too ("answer 7 never carries an identity across types anyway, since it makes the identity at the fold's own type"); "the judgement's probes" now points to "Detail"; `tests/simpleSum` "asserts that an empty `BIG MIN` raises `EmptyReduction`" (read: it catches `EmptyReduction` from `BIG MIN[x<-(0#10),x<0] ...`).
- Kept from round 1's added sentence: "so the coercions need no rule about identities". It is the judgement's conclusion (`max-min-identities-judgement.md` section 1: the zero and the one "are carried into every wider type by the arithmetic the coercion already preserves"). Decision: a worker who adds or changes a coercion between number types would otherwise add a rule that keeps an identity.
- Kept: "measured once on each path". I read the judgement's section 1: walk measured `widen(0) + y = y` and `widen(1) y = y` (`MaxMinWalk.walk.txt` § 5), and the compiled path measured the converted zero (`MaxComp.comp.txt`). The finding concerns only the example.
- Claim 1: the opening; its limit moved to the body. Claims 2, 3, 4 and 5: kept.

## F-85

- F-85 **In the interpreter's library, the generator, `Condition` and reduction declarations, `__bigOperator2`'s fused branch among them, pass the compiled checker through forms that the library already uses.** `__bigOperator2`'s fused branch, the `typecase` branch that runs a nested big operator through `generate2`, casts its result to its declared result type `O0` by `cast[\O0\]`. That cast is the library's device for an arm whose type the `typecase` cannot show (F-264), as `__builtinFactory1`'s `N[\0\]` arm uses it. So the checker does not type the branch's body as the union of `I0` and `O0` (`OR(I0,O0)` in its message), and the distance stage counts no error at these declarations. Each method body of `Condition` that calls `cond` writes the call's result type as its static argument, such as `cond[\Maybe[\G\]\]`. The repairs of the generator, `Condition` and reduction declarations are the generator-slips rung's choice, each after a precedent of the library (`compile-ladder/rung-generator-slips/REPORT.md` section 5). The fused branch's cast is the coordinator's call, at a default that the curator has not decided (`compile-ladder/rung-body-arguments/REPORT.md` section 3). The other way, to widen the branch's `typecase` pattern to `BigOperator[\I0,O0,I0,L0\]`, changes when the branch fuses, and is the curator's to decide (`rung-generator-slips/REPORT.md` section 5). Gated by the distance stage, and by `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss`, which call `__bigOperator2` directly, since no desugaring does, and run its fused branch. Detail: `compile-ladder/rung-generator-slips/REPORT.md` sections 5 and 8; `compile-ladder/rung-body-arguments/REPORT.md` sections 3 and 9.

Meaning: changed in one place, the owner of the cast (`findings.md`, F-85). Round 1 said that each form was the generator-slips rung's choice. The cast is not: climb batch 22's rung R took it, the coordinator's call.

- Changed since round 1: round 1's sentence "Each form follows a precedent of the library, the generator-slips rung's choice (... section 5)" is now three sentences, one for each owner. Each is read at its source:
  - the repairs: `rung-generator-slips/REPORT.md` section 5, "The repairs, each with its precedent and the way not taken";
  - the cast: `rung-body-arguments/REPORT.md` section 3, "`cast[\O0\]` (taken, the coordinator's call on item 46)". The learning file holds item 46 as its item 40, landed at a default that one word of the curator's still changes. So the words are "at a default that the curator has not decided";
  - the widened pattern: `rung-generator-slips/REPORT.md` section 5, "Not taken: widening the typecase to `BigOperator[\I0,O0,I0,L0\]`, which types the arm and changes when fusion applies, a choice for Pavol". The same report's section 8 and section 14, item 7, say it again.
- Decision that the three sentences change: a worker who edits `__bigOperator2` would otherwise take the widened pattern as a free repair, or take the cast for the curator's ruling.
- Where `findings.md` and the rules differ: `findings.md` writes "the widened pattern the curator's to decide (R-632)". R-632 is fixed (`bd00ad997`), and its line holds only "fixed `bd00ad997`; full text: history, R-632". `resort.md` cuts a closed row's number unless the row is the entry's evidence. The report section is the evidence here, so the entry cites `rung-generator-slips/REPORT.md` section 5, and R-632 goes in the note line.
- Detail: `rung-body-arguments/REPORT.md` section 3 added, the cast's source.
- Claim 1: the opening. Claim 2: sentences 1 to 3; R-632's number and the line `FortressLibrary.fss:1678` cut. Claim 3: "no site of these declarations is on the distance". Claim 4: kept. Claim 6: the gates.
- Claim 5 (the sites that other work cleared): removed as history, as round 1. Decision looked for: a worker who looks for the cast at the identities' fallbacks, a generator's size and index, or the identity-less reductions. Each has its own entry (F-59, F-93, F-422), found by its opening; R-628 and R-629 are fixed. No live file cites F-85.
- In: F-285's claims 2 and 6.
- Outside the chunk: F-250's pointer "F-85's (`embiggen` typed ...)" goes wrong when this lands; it is in `repoint.md`.

## F-285

- F-285 **The interpreter's library writes the static argument of every clause form whose big operator's bound names its parameter, and of every list comprehension, in the fourteen components that the distance checks.** It follows P-78, by which a reduction written with generators writes its static argument where nothing at the call fixes the element type. The clause forms left unwritten are of plain-bounded big operators (`BIG ||`, `BIG AND`, `BIG OR`), which the checker takes at their bound, or of `BIG LEXICO`, which has no static parameter. So the distance holds no site of an unwritten argument. The checker infers such an argument itself (F-364); the library's sites stay written. Under walk, the written comprehension makes `List`'s strided subscript answer a `List[\E\]`, and `PureList`'s strided subscript writes it too and answers a `List[\E\]`. Compiled under the one library, the checker refuses a pure list's range subscript, strided or not (R-1159). Tests: the distance stage (`explorations/coordinator/tools/distance/run.sh`, its typecheck kind 0); `tests/WrittenReductionArgumentsWalk`; `tests/NestedReductionFusion`; `tests/PureListStridedSubscriptWalk`, `tests/PureListStridedSubscriptObjectsWalk`. Detail: `compile-ladder/rung-body-arguments/REPORT.md`, sections 3, 5, 7 and 9.

Meaning: unchanged. Round 1's text, unchanged. "The twelve components ... beside `List`'s two imports (F-288)" is the same set as the fourteen of `tools/distance/run.sh`.

- Claim 1: the opening. Claims 3, 5, 8, 9, 11 and 12: kept. Claim 7: kept for the unwritten argument; its fused half went to F-85. Claim 10: bare verdict; the cause is R-1159's.
- Claims 2 and 6: F-85.
- Claim 4 (the sites with their lines): removed, as the map gives. Decision looked for: a worker who looks for a written site; a search of the library finds it, and the distance stage gates the claim. Live citers (`sources.md:1318`, `:1334`; `regression/key.md:120`, `:127`) keep F-285.

## F-141

- F-141 **Under walk, a type parameter that nothing at a call fixes takes its declared bound.** It builds P-48, by which a type parameter that a call's arguments do not fix takes its bound. A lone type parameter with no narrowest candidate (F-137) takes its bound where every argument is below the bound, and the arguments' join where some argument is not. A type parameter that the declared parameter types mention only in function domains, an odd number of arrows deep and never inside a static argument, as `T` in `g: T -> ZZ32`, is bounded by the arguments only from above. Where nothing bounds it from below, it takes the meet of its declared bound and the bounds that the arguments place on it. A type parameter whose bound mentions itself stays open (F-143). A clause form that writes no static argument follows its own rule (F-228). Two more rules are workers' choices, defaults of the walk-instance rung's decision record. First, a parameter that only another fixed parameter's bound mentions takes that parameter's instance, not its own bound: `ap[\T, A extends T\](a: A)` gives `T` the type of `a` (D3; deliberate, R-592). Second, a lone one whose bound mentions another static parameter has the arguments' supertypes among its candidates, and so takes their narrowest common supertype, never its bound (D5). Open defects, each with an expected failure: two bounds that walk cannot meet (R-591); a bound only from above that mentions another static parameter, which keeps walk's `BottomType` (R-612); two upper bounds from two function arguments that walk cannot meet (R-616); a parameter that only the result of a function expression with no declared return type fixes, which takes `BottomType` (R-587); and a generic passed over at dispatch when its arguments have several minimal common supertypes, whose repair changes which declaration runs and is the curator's to decide (R-589). Gated by `tests/Infer*Walk.fss`. Detail: `compile-ladder/rung-walk-instance/REPORT.md` section 2 and its `decision-record.md` section 2; `compile-ladder/rung-walk-meet/REPORT.md` section 1.

Meaning: unchanged against the line on `main`.

- Changed since round 1 (`findings.md`, F-141): R-589's verdict keeps the few words that say whose its repair is, as the old line has them: "whose repair changes which declaration runs and is the curator's to decide". With them a reader tells the four defects that the rung repairs (R-591, R-612, R-616, R-587) from the one that is the curator's. So claim 14 is no longer removed: it is these words. R-589's notes say it too, which is no reason to cut them (`resort.md`, "The shape of an entry").
- Claim 1: the opening. Claim 2: kept. Claim 3: sentence 2, out of the opening. Claim 4: kept. Claim 5: the pointer to F-143. Claims 8 and 9: marked as workers' choices, D3 with its `deliberate` row R-592. Claims 10 to 13: bare verdicts. Claims 15 and 16: kept.
- Claims 6 and 7: F-228 holds both ("the declared type and the join are the coordinator's choice"). F-141 keeps "A clause form that writes no static argument follows its own rule (F-228)" as a condition: without it a reader applies F-141's bound rule to a reduction.

## F-228 (not written; its line stays)

No line in `proposals.apply`. Its line on `main` is round 1's text, and every check passes on it (`assessment.md`, F-228). I do not write it, since `record.py apply` would skip a line equal to the entry, and a note line with no change would say nothing. It is in this chunk for its rows: R-717 and R-1008 land rewritten in `proposals.rewrite`, without "(F-228)" and with their sentences corrected (below). Its verdicts agree with both rows.

## F-271

- F-271 **The type group's POPL 2019 paper gives the instance rule that a type parameter that a call's arguments do not fix takes the intersection of its upper bounds.** That is the rule of P-48, the decision on the instance of such a type parameter. Its soundness proof does not cover the library's F-bounded big operators, such as `SUM` and `BIG MAX`: its calculus lets no method type parameter occur in an upper bound, and it leaves out top-level functions, functional methods, closed types (`comprises`), nominal exclusion (`excludes`) and modularity. The paper is later than both the specification and the team's unfinished restart of it, `Documentation/Specification/` (F-166). `reviews/decisions-review/popl-recheck.md` checks the curator's decisions against the paper. Read in the paper's extract, `research/extracts/ParkPOPL2019-extract.md`, sections 1, 6 and 8.

Meaning: as round 1. The scope of claim 3 is stated as the extract gives it: `SUM` is a top-level `opr`, so the calculus leaves it out on two counts.

- Changed since round 1 (`findings.md`, F-271): "P-48's" left the opening. The body's new sentence 1 names P-48 with its subject, from its POSITIONS title, "A type parameter that a call's arguments do not fix takes its bound". The pointer stays because a reader who meets the paper's rule needs to know that the revival took it.
- Claim 1: the opening. Claims 3 and 4: sentence 2. Claim 2: kept, with F-166. Claims 5 and 6: kept.

## The rows (`proposals.rewrite`)

Each row is checked whole: each sentence that states a behaviour against the entry that owns it. The longest line is 1,198 characters (`wc -L`), after the fix round. Every notes cell is under 700 characters.

- **R-510** (with group G1): "(F-55)", "(F-228)" and "(P-12)" cut, as round 1. The decision is in words: "whether before the switch-over, after which walk takes the checker's static types, is the curator's". Fix round (`check.md`, R-510, fidelity): my first "when walk takes" made the switch-over the moment of walk's step; P-12 says "After the switch-over, walk runs the compiled type checker", and review-queue item 80 puts walk's step at Q-walk, not at the switch-over. To keep the row under 1,200 characters, "a field declaration" is now "a field", and "into the call's inference" is "to the call's inference". The rest is checked in `assessment.md` and agrees with F-128, F-228, F-78 and F-87.
- **R-717**: "(F-228)" cut. Its sentence "A value of the five native number objects or the four string objects is read at its trait (`LanguageTypes.java`), so the integer case holds" was false (`findings.md`). I read it again in the code and the test:
  - `LanguageTypes.java`'s table `OBJECTS` holds the four string objects only;
  - `BuildEnvironments.java`'s `NATIVE_NUMBER_OBJECTS` lists `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` as objects of their own names;
  - the test binds `zs: List[\ZZ32\] = BIG CONCAT[ys <- <|<|1, 2|>, <|3|>|>] <| 2 y | y <- ys |>`.

  The new sentence: "The integer case holds because a `ZZ32` value's run-time type is the object `ZZ32`, so the inner join is the outer's declared element type itself (`tests/NestedComprehensionDeclaredTypeWalk`)." This is inferred from that read, not traced in a run. The string half is cut: the row's claim and its test do not need it.
- **R-1008**: "(F-228)" cut. Two sentences corrected:
  - "elsewhere it sums at its elements' join, `ZZ32`, and converts after" is now "elsewhere it sums at its elements' join, `ZZ32`, and overflows; a method's return converts nothing (R-387)". At a method's return, the row's own example, walk converts nothing (R-387; F-128, "Not converted, as measured"). At an assignment walk does convert (F-128), but only after the `ZZ32` sum has overflowed, so "overflows" holds in every place.
  - "A call's argument is summed in the body's type on both" is now "... on both paths, compiled only where the enclosing call is accepted as written". F-364 limits the compiled half so; otherwise the checker retries the enclosing call at each declaration's parameter type (F-221).
  - To keep the row under 1,200 characters: the checker's file is cited as `Functionals.scala:634` at its commit, without its directory; "gives the reduction its expected type in each of these places" is now "gives the reduction its expected type there" (fix round, `check.md`: "it" had read as the return); "Workaround: write" is now "Workaround:".

None of the three rows names a second defect that could be closed apart.

## The fix round, from `check.md` and `cold-read.md`

Each sentence below was checked at its source before I wrote it. The "Meaning" line of each entry stays true: no change makes a claim broader, and the F-73 and F-137 changes take back a broadening.

- **F-51** (wording): "the probe that first showed the refusal" is now "the probe in which both paths refused this conversion before its repair" (`row388-container-probe.md`, "Results", row 3).
- **F-73** (fidelity): "Refused: ..., in the coercion attempt (R-507), and ... (R-506)" scoped only R-507. Now "The coercion attempt refuses ... (R-507), and a call beyond 64 combinations ... (R-506)", as the old line and R-506's claim ("the compiled checker's coercion attempt tries at most 64 combinations") have it.
- **F-73** (rule): "It builds P-74 and P-49" now names each subject, from P-74's sentence on generic calls and P-49's title.
- **F-73, F-78** (wording): "untyped function argument" is now "a function argument whose parameter type is not written, as `fn x => x`", from R-507's example and workaround.
- **F-78** (rule): P-48 and P-49 now carry their subjects, from their titles.
- **F-78** (wording): the R-559 sentence now names its two routes, from R-559: an intersection argument fixes a bare type parameter; an unfixed parameter takes the meet of its bound and an unrelated expected type.
- **F-137** (fidelity 1 and 2, wording): see F-137 above.
- **F-60** (wordings 1 to 3): see F-60 above.
- **F-85** (wording): "no site of these declarations is on the distance" is now "the distance stage counts no error at these declarations".
- **F-285** (rule): P-78 now carries its subject, P-78's own sentence: "A reduction written with generators writes its static argument where nothing at the call fixes the element type".
- **F-285** (wording): "is refused (R-1159)" now names who refuses: "the checker refuses a pure list's range subscript" (R-1159: the compiled checker types it at `ZeroIndexed`'s).
- **F-141** (rule): P-48 now carries its subject.
- **F-271** (optional wording, taken): "among other limits" now names them, from the extract's section 6: "Functional methods and top-level functions, closed types (`comprises`), nominal exclusion (`excludes`) and modularity are out". Decision: a worker who would cite the proof for a `comprises` or `excludes` case.
- **R-510** (fidelity) and **R-1008** (wording): see the rows below.
- **`repoint.md`** (coverage): `sources.md:795` becomes "F-73, F-137, F-366, ...".
- **`concepts.md`**: the switch-over line dropped (the core defines it, and my definition was false); the `deliberate` row defined as a departure kept on purpose by the curator's decision (R-509, P-59) or at a worker's default (R-592, D3); added the numeral default, a coercion target, a coercion is exact, fusion, strided and range subscript, and "the coordinator".
- Not changed: "the library's sites stay written" (F-285), which `check.md` passes as a true state; F-51's sides of `MIN`, `MAX` and `DOT` (optional, and the old line names no side either).

## Decisions not taken

- F-60's "so the coercions need no rule about identities" could be cut too. It is a conclusion, not a measurement. I kept it, since it answers the question whether a coercion must keep an identity, and the judgement states it. Alternatives: keep it (now), or cut it and let "A coercion keeps the arithmetic on both paths" stand alone.
- F-271's sentence on the paper's date restates F-166, which owns the texts' lineage. Alternatives: keep it (now), or cut it to a pointer in a later pass on F-166.
- R-592's notes end "Open for the curator: whether walk moves once it has one", while review-queue item 80 calls it settled by P-12. R-592 names no entry of this chunk, so I leave it to the ledger pass (`assessment.md`, "Observed outside the chunk").

## Questions for the curator

1. F-137, claim 7 (no row): under walk, does `f[\T extends B\](x: T)` called as `f(3)` fail, for a bound `B` that a numeral converts into but that `ZZ32` neither extends nor coerces into? One run of one program settles it. A failure means a new row of class `implementation gap (walk)` that F-137 names. A pass means the sentence goes. The specification asks for the case ("The Static Arguments of a Call"). Until then the sentence stays as it stands.
