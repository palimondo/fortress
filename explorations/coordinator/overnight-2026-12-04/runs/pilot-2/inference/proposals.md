<!-- The writer's proposals for chunk "inference" of the FACTS re-sort, pilot run 2, 2026-12-04: each entry's clean line, its change of meaning, where each claim of plan.md now stands, the departures from the map, and the questions for the curator. -->

# Proposals for chunk "inference"

Files beside this one: `proposals.apply` (the lines for `record.py apply`), `splits/F-144/` (F-144's split), `proposals.rewrite` (nine ledger rows), `repoint.md`, `clean.txt` and `concepts.md`. No row is added, so there is no `proposals.add`.

Claim numbers are `plan.md`'s. "Removed" names the decision that I looked for and why the reader decides the same without the claim. A claim kept for a receiver's chunk is quoted, so that the applier can cut it by its words.

## The departures from the map, in one place

- **F-143 stays, rewritten in place, and is not merged into F-141.** Its claims 1 and 4 to 8 are on the open type's own behaviour: dispatch over a type that holds it, a method over an open `T`, the `CastError` of a comprehension. They change apart from F-141's rule and carry two `CONTESTED` rows. F-141's opening ("a type parameter that nothing at a call fixes takes its declared bound") would not lead a reader who searches for `OPEN` to them (`resort.md`, "Where a claim goes", second rule).
- **F-220 merges into F-228, not F-285.** F-285's opening is the library's written static arguments; it would not lead a reader to `__bigOperator`'s local `body`. F-228 already states the claim.
- **F-144's claims 1 and 4 go to a new entry, not to F-59.** F-59's opening could hold the lift to `Maybe[\R\]` only as a second claim, so the subject is not F-59's (`resort.md`, "Where a claim goes", second rule).
- **F-51's claim 2 stays in F-51 for chunk arrays, not in F-73.** It is on the library's array-scalar operators, whose owners are F-119 and F-151 (chunk arrays). F-73's opening, the checker's inference, would not lead a reader to it.
- **F-55's claim 4 is cut as F-137's verdict and R-510's description, not moved to F-73.** F-73's opening is the compiled checker; the claim is walk's.
- **F-55's claim 5 goes to F-78, not F-73.** It is the instance of a parameter that nothing fixes, which is F-78's opening.
- **F-243's claim 4 goes to F-59, not F-242.** It is the identity's fallback, F-59's subject; F-242's opening (the fusion) would not lead a reader to it.
- **F-248's claims 3 and 4 do not go to F-242.** Claim 3 is false today (R-21 is fixed); claim 4 is F-253's, which states it with its gate.
- **The giver F-131's claims 9 and 10 go to F-59, not F-228.** Claim 10 (R-436) is the identity's fallback; claim 9 (`SUM <|1, 2, 3|>`) is `SUM e` over a collection, which F-228's clause-form rule does not instantiate, and which F-59 already covers ("`SUM e` over a collection ... need none").
- **F-285's claims 2 and 6 go to F-85.** The map keeps them in F-285, but F-85 states the same cast; one entry holds it. F-81 already cites F-85 for it.

## F-28

- F-28 **Walk instantiates a generic declaration declared to return `Any`.** Walk's visitor of the declared return type, `MakeInferenceSpecific`, treats `Any` as it treats a trait type. A type form that the visitor has no case for stops walk with an internal error, "Missing visitor for". Of those forms, only the dimension types `TaggedDimType` and `TaggedUnitType` can be written as a return type, and walk cannot evaluate a dimension type until dimensions are built (R-26). Gated by `tests/GenericReturningAny.fss`; the missing cases read in the code. Detail: `compile-ladder/rung-walk-dispatch/REPORT.md` section 3.

Meaning: unchanged.

- Claim 1: the opening. Claim 2: sentence 1; R-157's number cut (fixed; its reproducer is the entry's own test). Claim 4: the gate.
- Claim 3 (a defect with no row): kept as a limit with R-26. No team comment makes the gap a rule, but walk cannot reach the missing cases while dimensions are not built, and R-26 holds that. `ledger-find` for `MakeInferenceSpecific` and `Missing visitor` found no other row. The count "11 of the syntax tree's 18 concrete type classes" is removed. Decision looked for: a worker who builds dimensions, or who meets the error, edits `MakeInferenceSpecific`. The message and R-26 lead that worker there; the count changes nothing.
- Added: the message "Missing visitor for" (`MakeInferenceSpecific.defaultCase`), so that a worker who meets it finds the entry. Added: "the missing cases read in the code", the kind of evidence.

## F-51 (kept for chunk arrays, then merged into F-73)

- F-51 **Under walk, the library's array-scalar and matrix-scalar operators take a `ZZ32` scalar with `RR64` elements.** This holds for `+` and `-` with the scalar on either side, for `MIN` and `MAX`, and for a matrix's juxtaposition with the scalar on either side and its `DOT` with it. Walk converts the scalar, since the container fixes the type variable of the scalar's parameter (F-137). Gated by `tests/InferCoercionRungK.fss`. Detail: `reviews/numeric-hierarchy-integration-review/row388-container-probe.md`, the probe that first showed the refusal.

Meaning: unchanged.

- Claim 1: the checker's half is F-73's sentence "A type parameter that another argument fixes, through a type such as `Box[\T\]`, also lets a narrower argument convert ...", with the example; walk's half is F-137's sentence "As in the compiled checker (F-73), a type parameter that another argument fixes ...". R-388's number cut (fixed; its compiled reproducer, `CoercionGenericFnCompiledRungC`, is among F-73's gates).
- Claim 2: kept in F-51 until chunk arrays lands, then F-119 (`+`, `-`, `MIN`, `MAX` between an array and a scalar) and F-151 (the vector and matrix juxtapositions with a scalar). The whole line is the claim, with its gate and probe; the applier cuts it by these words: "Under walk, the library's array-scalar and matrix-scalar operators take a `ZZ32` scalar with `RR64` elements. This holds for `+` and `-` with the scalar on either side, for `MIN` and `MAX`, and for a matrix's juxtaposition with the scalar on either side and its `DOT` with it. Walk converts the scalar, since the container fixes the type variable of the scalar's parameter (F-137). Gated by `tests/InferCoercionRungK.fss`. Detail: `reviews/numeric-hierarchy-integration-review/row388-container-probe.md`, the probe that first showed the refusal."
- Claim 3 ("F-73 and F-137 give each path's rule"): removed. Decision looked for: a worker who needs either path's rule; each entry's opening leads there.
- Claim 4: `InferCoercionShapes` is F-73's gate. `InferCoercionRungK` serves claim 2 and claim 1's walk half, so it is copied: F-51's gate and F-137's. Its lines 59 to 67 assert each operator of claim 2 under walk, both orders where the operator has two.
- The first round's sentence "Inferred from that rule and the operators' declarations, not run" was false, since the test holds the claim; it is gone.

## F-55 (merged into F-73)

No line of its own.

- Claim 1: the checker's half is F-73's opening; walk's half F-73's pointer "Walk also infers with coercion, from the arguments' run-time types (F-137)". The expected type is F-73's "The call's expected type takes part too (F-78)".
- Claim 2: F-73's first sentence (the narrowest type that every argument converts into).
- Claim 3 (pointers to F-73, F-137, F-87): removed. Decision looked for: a worker who needs the rules or contexts; each opening leads there.
- Claim 4: removed as a restatement. F-137 holds the verdict, "a static argument that only the call's result mentions, at a typed binding (R-510)", and R-510 holds the example and the mechanism.
- Claim 5: F-78, "A type parameter declared without a bound is bounded by `Any`, on both paths (F-296), so one that nothing fixes takes `Any`". Its old pointer, F-78, did not hold the bound; F-296 does.
- Live citer: `sources.md:795`, in `repoint.md`.

## F-56 (merged into F-87)

No line of its own.

- Claim 1: F-87's sentence "So the checker keeps the expected type at a call written `f(x)` ...".
- Claim 2: F-87's sentence on the case of `SJuxt` whose `fnApp` flag is true; the line `Operators.scala:88-90` replaced by the case's name (lines 88 to 90 still hold it).
- Claim 3: F-87's gate `InferCoercionShapes`; its detail `measure-D.md` section 1 too.
- Live citer: `regression/key.md:141`, in `repoint.md`.

## F-59

- F-59 **`SUM` and `PROD` take their identity from their static argument, through the library's `additiveIdentity` and `multiplicativeIdentity`.** They build P-78 with a witness `typecase`: a `typecase` over a `() -> T` function, with one clause for each number type. A type that no clause names falls to the fallback, `else => cast[\T\](0)` in `additiveIdentity` and `else => cast[\T\](1)` in `multiplicativeIdentity`, which casts a numeral to the type, so that the compiled checker accepts the fallback. So under walk an empty or filtered `SUM` over an additive group that is not a number type ends in `CastError` (R-436). An unwritten static argument is inferred by the compiled checker (F-364, F-221) and by walk (F-228). The flat program of the model has one clause-form sum, `∑[j <- 0#i] matCount(j)` in `matOffset` of `explorations/run-c4/src/MicroGptFlat.fss`. It writes none, and it is the body of a top-level function declared `ZZ32`, so both paths sum at `ZZ32`. The team's tests write the argument, and so does the interpreter's library at its own sites (F-285). `SUM e` over a collection `e`, and `x DOT y`, need none (P-78): under walk `SUM <|1, 2, 3|>` is 6, its list read at `ZZ32` (F-344). Gated, for the witness and a plain bound, by `compiler_tests/WitnessIdentityRungG` and `InferBigOperatorUnwritten`; for an unwritten reduction whose bound names its parameter, by `compiler_tests/InferBigOperatorSelfBound`. Detail: `perf-probes/where-clauses/REPORT.md` A.2.3 (the casts at the fallbacks) and A.4.

Meaning: unchanged, but for the consistency fix below.

- Claim 1: the opening and sentence 1, with the identity functions named, so that a search for them finds the entry.
- Claims 2 to 4: one sentence of pointers. F-364, F-221 and F-228 state the rules. The old claim 4, "leaves the parameter open only with neither", disagreed with F-228, where a declared type or join that does not fit also leaves an F-bounded parameter open; the pointer no longer restates it.
- Claim 5: kept. "C4" named as the flat program of the model, by its file and function (`MicroGptFlat.fss`, `matOffset`; the sum stands at line 38). The model's APL program writes its sum (`explorations/apl/mg/MicroGptApl.fss`, `SUM[\ZZ32\]`), so "the model program's one sum" would be too broad. F-364 says "the flat program" too.
- Claim 6: kept, with the giver F-131's claim 9 after it.
- Claim 7: the gates.
- The old detail, `reviews/sum-replacement-judgement.md` section 5, Table 2: removed. Decision looked for: a worker who decides whether to write a static argument. The table was measured before P-48 and before the checker inferred an unwritten argument, so it would mislead; the three tests are the evidence today. No skill cites it.
- In: F-243's claim 4, the casts at the fallbacks, with the where-clauses probe's A.2.3, "R-436: cast the fallback", and A.4, the distance with the edits. F-243's B.0 and B.3 are the narrow where-clause forms and conditional extension, and do not go with the casts. Added: "so that the compiled checker accepts the fallback", A.2.3's reason for the cast. In: the giver F-131's claim 10, "an empty `SUM` over an additive group that is not a number dies (R-436)", written from R-436 as the fallback's consequence; and its claim 9, "Under walk `SUM <|1, 2, 3|>`, with no static argument, is 6, its list read at `ZZ32` (F-344)". F-131 keeps both until this chunk lands. The opening that leads a reader to them: "`SUM` and `PROD` take their identity ... `additiveIdentity` and `multiplicativeIdentity`".
- Added: the fallback's mechanism and its consequence under walk. Decision: a worker who writes a `SUM` over a user group writes it in a `seq` loop from the group's `zero` instead (R-436's workaround).

## F-60

- F-60 **The coercions between number types carry a sum's zero and a product's one into each type that they convert into.** A coercion keeps the arithmetic on both paths. So the coercions need no rule about identities: where a sum's zero is converted, as at `s: ZZ64 = SUM[j <- 0#0] j`, it is the wider type's zero, and a converted one is the wider type's one. A maximum's identity is its type's least element, which a coercion does not carry; `ZZ` and `QQ` have none. The library's generic `BIG MAX` and `BIG MIN` have no identity, so an empty one raises `EmptyReduction`. A reduction makes its identity at its own type (P-78). The carrying follows from the arithmetic that a coercion keeps, and was measured once on each path in the judgement's probes; no gated test holds it. `tests/simpleSum` asserts the empty `BIG MIN`, and an empty `BIG MAX` raised under walk when measured (`reviews/flattening-questions-ways.md`, "Question 1", section 2). Detail: `reviews/max-min-identities-judgement.md` sections 1 and 2.

Meaning: changed in one place. "Into every wider type" is now "into each type that they convert into": a `ZZ64` goes into `RR64` only when written out (P-74), and `NN32` does not yet go into `RR64` (P-75). The claim is narrower, not broader.

- Claim 1: the opening; its limit moved to the body. Claims 2, 3, 4 and 5: kept.
- Added: "So the coercions need no rule about identities: where a sum's zero is converted, as at `s: ZZ64 = SUM[j <- 0#0] j`, ...". It says what "keeps the arithmetic" means and where a converted identity arises, the judgement's own example and decision (section 1). Added: the kind of evidence. The judgement argues the carrying and then measures it once on each path (`MaxMinWalk.walk.txt` § 5 under walk; `MaxComp.comp.txt` compiled); no gated test holds it. The first round's "argued by reading, not tested" said less than the source and is gone.

## F-73

- F-73 **The compiled checker infers a generic call's static arguments with coercion.** A type parameter that is the whole type of each parameter it occurs in, as `T` in `pick[\T\](x: T, y: T)`, takes the narrowest type that every one of its arguments converts into and its bound permits. It looks for that type among the arguments' static types, their coercion targets and its bound, the bound only when it is a trait type other than `Object` or `Any`. A type parameter that another argument fixes, through a type such as `Box[\T\]`, also lets a narrower argument convert at a parameter typed `T`: for `scale[\T\](b: Box[\T\], x: T)` and `b: Box[\RR64\]`, `scale(b, 3)` takes `T = RR64` and converts the `3`. The call's expected type takes part too (F-78). Walk also infers with coercion, from the arguments' run-time types (F-137). It builds P-74 and P-49. A type parameter that numerals alone fix, with no expected type, takes the narrowest default that holds them all (F-342). A coerced declaration ranks below one that needs no coercion, and a tie among coerced declarations is refused, "Ambiguous coercion", except in three narrow cases where the checker keeps the first candidate of its sort, and in the tie of a numeral below; gated by `compiler_tests/XXXInferAmbiguousCoercion` and `XXXInferSigmaTie` (the report's section 3.2, "The ambiguity check"). When the tied declarations differ only at positions where the call passes a numeral, the checker reads the numeral as `ZZ32`, or as `ZZ64` or `ZZ` when its value does not fit, which builds P-173's rule for a tied integer numeral; gated by `compiler_tests/InferNumeralTie` (the report's section 3.2, `numeralTie`). Refused: a call with an untyped function argument, in the coercion attempt (R-507), and a call beyond 64 combinations of candidate types (R-506). Gated by `compiler_tests/NatLitArgChecker`, `CoercionGenericFnCompiledRungC` and `InferCoercionShapes`. Detail: `compile-ladder/rung-inference-checker/REPORT.md` section 3.2.

Meaning: unchanged.

- Claim 1: the opening and sentence 1; the example moved out of the opening. Claim 2: sentence 2. Claim 4: the pointer to F-342. Claims 6 and 7: bare verdicts; R-506's description ("where a lone parameter that numerals alone fix counts one choice") left to the row, which holds it. Claim 8: the gates.
- Claim 3: "outside three narrow cases" is said as the report's section 3.2 gives it: three cases where the checker keeps the first candidate of its sort, and the numeral tie as a separate rule, so a reader does not count the numeral tie among the three. Kept in F-73 until chunk export lands, then F-408. Its words: "A coerced declaration ranks below one that needs no coercion, and a tie among coerced declarations is refused, "Ambiguous coercion", except in three narrow cases where the checker keeps the first candidate of its sort, and in the tie of a numeral below; gated by `compiler_tests/XXXInferAmbiguousCoercion` and `XXXInferSigmaTie` (the report's section 3.2, "The ambiguity check")."
- Claim 5: kept in F-73 until chunk numerals lands, then F-342. Its words: "When the tied declarations differ only at positions where the call passes a numeral, the checker reads the numeral as `ZZ32`, or as `ZZ64` or `ZZ` when its value does not fit, which builds P-173's rule for a tied integer numeral; gated by `compiler_tests/InferNumeralTie` (the report's section 3.2, `numeralTie`)." The test was not named before; it gates the claim (`rung-inference-checker/REPORT.md` section 5).
- In: F-51's checker half and F-55's claims 1 and 2 (see those entries). The opening leads a reader to them: they are cases of the checker's inference with coercion.
- Added: "The call's expected type takes part too (F-78)", from F-55's claim 1. Decision: a worker who sees a call instantiate otherwise in a typed context looks at F-78's order of attempts.

## F-78

- F-78 **The compiled checker instantiates a type parameter that nothing at a call fixes at the intersection of its upper bounds.** It never gives `BottomType`. It builds P-48 and P-49. A type parameter declared without a bound is bounded by `Any`, on both paths (F-296), so one that nothing fixes takes `Any`. Where the call has an expected type, the checker tries the call in this order: subtyping without the expected type, kept when its result converts to it; subtyping with the expected type; coercion with it; and coercion without it. The second lets a call whose untyped function argument only the expected type fixes type-check, since the coercion attempt cannot check such an argument (R-507). P-49 decides the first and the third; the second and the fourth are a worker's choice (`compile-ladder/rung-instance-bound/decision-record.md`, D4). An argument of intersection type fixes a parameter at the whole intersection, not at one conjunct; gated by `compiler_tests/CoverageReturnInferred`. On the compiled path every instance at an intersection type dies as it loads, this one and the meet of a bound with the expected type among them (R-559). Gated by `compiler_tests/InferResultOnly*` and `InferContextKeepsFit`; the order read in the list `attempts` of `scala_src/typechecker/impls/Functionals.scala`. Detail: `compile-ladder/rung-instance-bound/REPORT.md` sections 1 and 7.

Meaning: unchanged.

- Claim 1: the opening and sentence 1. Claim 2: the order, its opening half moved to the body. Claim 3: kept. Claim 4: kept, marked as a worker's choice with D4 (review-queue item 2 holds the curator's question on it; not named in the entry). Claim 5: kept; R-541's number (fixed) replaced by its reproducer, which F-78 did not name. Claim 6: the verdict covers every instance at an intersection type, as the old "such an instance" did, with R-559's route through the meet of a bound and the expected type named, since that route is F-78's own rule; the cause, no run-time class for an intersection type, is R-559's. Claim 7: the gates; the order is cited by the list `attempts`, since `Functionals.scala:962-966` no longer holds it.
- In: F-55's claim 5. The opening leads a reader to it: it is the instance of a parameter that nothing fixes.

## F-85

- F-85 **In the interpreter's library, the generator, `Condition` and reduction declarations, `__bigOperator2`'s fused branch among them, pass the compiled checker through forms that the library already uses.** `__bigOperator2`'s fused branch, the `typecase` branch that runs a nested big operator through `generate2`, casts its result to its declared result type `O0` by `cast[\O0\]`. That cast is the library's device for an arm whose type the `typecase` cannot show (F-264), as `__builtinFactory1`'s `N[\0\]` arm uses it. So the checker does not type the branch's body as the union of `I0` and `O0` (`OR(I0,O0)` in its message), and no site of these declarations is on the distance. Each method body of `Condition` that calls `cond` writes the call's result type as its static argument, such as `cond[\Maybe[\G\]\]`. Each form follows a precedent of the library, the generator-slips rung's choice (`compile-ladder/rung-generator-slips/REPORT.md` section 5). Gated by the distance stage, and by `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss`, which call `__bigOperator2` directly, since no desugaring does, and run its fused branch. Detail: `compile-ladder/rung-generator-slips/REPORT.md` sections 5 and 8; `compile-ladder/rung-body-arguments/REPORT.md` section 9.

Meaning: unchanged.

- Claim 1: the opening, which names `__bigOperator2`'s fused branch so that a search for the cast finds it; "the rung's repairs" named by what they repair, and marked as the generator-slips rung's choice, each form with its precedent (`rung-generator-slips/REPORT.md` section 5). Claim 2: sentences 1 to 3; R-632's number cut (fixed, `bd00ad997`) and the line `FortressLibrary.fss:1678` cut. Claim 3: "no site of these declarations is on the distance", now gated by the distance stage. Claim 4: kept. Claim 6: the gates, with the distance stage.
- Claim 5 (the sites that other work cleared): removed as history. Decision looked for: a worker who looks for the cast at the identities' fallbacks, a generator's size and index, or the identity-less reductions. Each has its own entry (F-59, F-93, the new entry from F-144), found by its opening; R-628 and R-629 are fixed. F-250 credited the fallbacks' casts to "F-85's" edits, which F-85 never stated; that pointer is in `repoint.md` for the applier, as F-59.
- In: F-285's claims 2 and 6 (the fused arm's cast, and its device as in `__builtinFactory1`'s `N[\0\]` arm). The opening leads a reader to them: the cast is one of these forms.

## F-87

- F-87 **The compiled checker gives a call its expected type, for inferring its static arguments, in these contexts among others: a typed declaration's right-hand side, a clause of an `if` without `else`, a block's last expression, a `typecase` clause, a juxtaposition, an operator repeated between three or more operands, a `label` body and each value that an `exit` gives the `label`, and another call's argument.** An `if` without `else` gives its clause the expected type `()`, and a block's last expression has the block's expected type also after local declarations. In a juxtaposition or a repeated operator, the expression's own expected type goes to the application that it makes. So the checker keeps the expected type at a call written `f(x)`, which the parser builds as a tight juxtaposition, `f` and `(x)` with no space between. It keeps it at a method call and an operator too. Only desugarings reach the case of `SJuxt` whose `fnApp` flag is true, in `scala_src/typechecker/impls/Operators.scala`, so an edit of that case alone changes nothing for a call written `f(x)`. The `label` contexts build P-50. At another call's argument, the checker retries the enclosing call against each declaration's parameter type, as P-51 decides (F-221). The specification lists every context: `Specification/basic/inference.tex`, section "The Static Arguments of a Call", the paragraph "The expected type". Gated by `compiler_tests/InferResultOnly*`, among them the type-check test `InferResultOnlyLabelBody`, `Infer*Context` and `InferCoercionShapes`. Detail: `compile-ladder/rung-checker-contexts/REPORT.md` section 1; for `f(x)`, `reviews/numerics-plan-coordinator/measure-D.md` section 1.

Meaning: unchanged.

- Claim 1: the opening. "Besides the contexts that it already had, such as a typed declaration's right-hand side" is now one context of the list, as the old text named it, and "among others" keeps the list open, as "such as" did: `rung-checker-contexts/REPORT.md` section 1 lists only what the rung added, and its section 10 leaves the `try`, `catch` and `atomic` contexts open. Claim 2: the paragraph "The expected type", a run-in lead (`\emph{The expected type.}`) of the section, not a heading. Claims 3, 4 and 5: kept. Claim 7: the gates.
- Claim 6 (F-226 on renaming an inherited method's static parameters; F-70 on checking a written static argument against its bound): removed. Decision looked for: a worker who changes static arguments at a call; F-226 and F-70 are found by their own openings, and no claim of F-87 rests on them. No live file cites the sentence.
- In: F-56, all its claims. The opening leads a reader to them: a call written `f(x)` is a juxtaposition.
- Added: "So" links `f(x)` to the juxtaposition context; the method call and the operator stand in a sentence of their own, as F-56 gave them, since they do not follow from the juxtaposition.

## F-114

- F-114 **`ant testSpecData` runs 130 of the specification's 135 extracted examples under walk, as a gate step, and all 130 pass.** `SpecDataJUTest` runs `SpecData/examples/basic`, `preliminaries` and `advanced`, not `library/`'s five, and `testFast` excludes it. It builds P-124. Five of the 130 write no static argument on a generic big operator whose bound names its static parameter. Each is a nonempty clause form over `ZZ32` elements, so walk instantiates it at the elements' join (F-228). This is read in the five examples' source; no run traced their instance. The count and the time: the last landed gate's `summary.txt`.

Meaning: changed in claim 4, which was false today by reading. The old text said that the five "pass only because walk leaves that parameter open (F-143; R-424, fixed)". The five (`Overview.Expression.big`, `Overview.factorial`, `OprDecl.Postfix`, `OprDecl.Bracketing`, `Generators.ReductionClass`, named in the entry's history) are nonempty clause forms over `ZZ32`, with no declared type that directs them. By F-228's rule, walk instantiates them at the join `ZZ32`, which fits the F-bound; the open parameter is reached only with no element, or a join outside the bound.

- Claims 1, 2, 3 and 5: kept. Claim 4: corrected as above; R-424's number cut (fixed).
- The sentence stays: a worker who changes walk's instance for a clause form learns that five gated examples rest on the join.
- Question 1 below.

## F-137

- F-137 **Under walk, a generic call's static arguments are inferred with coercion, by P-74's promotion, also for the declaration that an overloaded call chooses (P-46).** A lone type parameter takes the narrowest of its arguments' run-time types, their coercion targets and its bounds that admits every argument. So `ZZ32` with `ZZ64` gives `ZZ64`. `ZZ64` with `RR64` gives the declared bound, the only candidate that admits both, since a `ZZ64` goes into `RR64` only when written out (P-74). With no narrowest candidate, it takes its bound or the arguments' join, as F-141 says. As in the compiled checker (F-73), a type parameter that another argument fixes, through a type such as `Box[\T\]`, lets a narrower argument convert at a parameter typed `T`. Walk promotes from the run-time types, so where a static type is wider than its value the two paths instantiate differently, walk's deliberate departure under P-59 (R-509). The rule does not reach a static argument that only the call's result mentions, at a typed binding (R-510), nor a varargs parameter (R-511) or a tuple parameter (R-1211) over mixed widths. Nor does it reach, by inference and not measured, a numeral that fits `ZZ32` passed alone for a parameter whose bound a `ZZ32` neither extends nor coerces into, since walk reads such a numeral as a `ZZ32` (P-76). Gated by `tests/InferCoercionRungK.fss`. Detail: `compile-ladder/rung-inference-walk/REPORT.md` sections 2 and 9.

Meaning: unchanged.

- Claim 1: the opening. Claim 2: sentence 1; the definition of a lone type parameter goes to `concepts.md`, since F-141 uses it too. Claim 3: kept. Claim 4: a pointer to F-141, which states it. Claim 5: marked as walk's deliberate departure under P-59; R-509's class is `deliberate (walk)`. Claim 6: bare verdicts, R-511 and R-1211 apart. Claim 7: kept as it stood (the entry is marked investigate; question 2). Claims 8 and 9: kept.
- In: F-51's walk half. The opening leads a reader to it: it is walk's inference with coercion.

## F-141

- F-141 **Under walk, a type parameter that nothing at a call fixes takes its declared bound.** It builds P-48. A lone type parameter with no narrowest candidate (F-137) takes its bound where every argument is below the bound, and the arguments' join where some argument is not. A type parameter that the declared parameter types mention only in function domains, an odd number of arrows deep and never inside a static argument, as `T` in `g: T -> ZZ32`, is bounded by the arguments only from above. Where nothing bounds it from below, it takes the meet of its declared bound and the bounds that the arguments place on it. A type parameter whose bound mentions itself stays open (F-143). A clause form that writes no static argument follows its own rule (F-228). Two more rules are workers' choices, defaults of the walk-instance rung's decision record. First, a parameter that only another fixed parameter's bound mentions takes that parameter's instance, not its own bound: `ap[\T, A extends T\](a: A)` gives `T` the type of `a` (D3; deliberate, R-592). Second, a lone one whose bound mentions another static parameter has the arguments' supertypes among its candidates, and so takes their narrowest common supertype, never its bound (D5). Open defects, each with an expected failure: two bounds that walk cannot meet (R-591); a bound only from above that mentions another static parameter, which keeps walk's `BottomType` (R-612); two upper bounds from two function arguments that walk cannot meet (R-616); a parameter that only the result of a function expression with no declared return type fixes, which takes `BottomType` (R-587); a generic passed over at dispatch when its arguments have several minimal common supertypes (R-589). Gated by `tests/Infer*Walk.fss`. Detail: `compile-ladder/rung-walk-instance/REPORT.md` section 2 and its `decision-record.md` section 2; `compile-ladder/rung-walk-meet/REPORT.md` section 1.

Meaning: unchanged.

- Claim 1: the opening. Claim 2: kept. Claim 3: sentence 2, out of the opening. Claim 4: kept. Claim 5: the pointer to F-143, "F-bounded" said in words. Claims 8 and 9: marked as workers' choices, D3 with its `deliberate` row R-592. Claims 10 to 13: bare verdicts. Claims 15 and 16: kept, without `rung-walk-elements/REPORT.md` section 1, which went with claims 6 and 7.
- Claims 6 and 7: moved to F-228, whose opening states the clause-form rule; claim 7 is marked there as the coordinator's choice, cited at `rung-walk-elements/REPORT.md` section 1. F-141 keeps "A clause form that writes no static argument follows its own rule (F-228)" as a condition: without it a reader applies F-141's bound rule to a reduction.
- Claim 14 (R-589's repair is the curator's to decide): removed from the entry. R-589's new notes say it in words, "The repair is the curator's: it changes which declaration runs and what `declaredBelow` answers at load", and `PLAN.md` holds the plan. Nothing else cites the claim.

## F-143 (rewritten in place, against the map's merge)

- F-143 **Under walk, a type parameter whose bound mentions itself and that nothing at a call fixes is left open, printed `OPEN`.** An example is `T` in `mk[\T extends Cmp[\T\]\]()`, called as `mk()`. The open type is below every type, and every value matches it. A clause form reaches it only where neither its declared type nor its elements' join fixes it (F-228). Where overloads are compared, a tuple, arrow or generic type that holds the open type admits no more than it would at `BottomType` (R-663, contested). In a probe by the rung's skeptic, a method declared over `T` in an object whose `T` stayed open was the most specific one, and so was chosen for every argument; no gated test holds this. A list comprehension written at such an open parameter, and `List`'s range subscript at a stride other than 1 on a list of that open element type, end in `CastError` (R-825, contested). Gated by `tests/InferUnfixedFBoundedWalk.fss`, `OpenTupleDispatchWalk.fss` and `OpenParameterListComprehensionWalk.fss`. Detail: `compile-ladder/rung-walk-open-param/REPORT.md` sections 1 and 11; its `SKEPTIC.md` section 3, finding 3 (the probe); `compile-ladder/rung-body-arguments/SKEPTIC.md` section 3.

Meaning: unchanged.

- Claim 1: the opening and sentences 1 and 2; the glosses of "F-bound" and "skeptic" go to `concepts.md`.
- Claim 2: F-228's rule; F-143 keeps sentence 3 as the condition that limits where the open type is reached.
- Claim 3: F-228's verdict "an empty clause form that no declared type directs takes its bound or stays open (R-716)"; the description ("takes `ZZ32`'s identity whatever its body's type") is R-716's: "`additiveIdentity`'s typecase takes its first clause, `() -> ZZ32`".
- Claim 4: a contested limit; its example (`pick((1, 2))` beside `pick(x: Any)`) is R-663's.
- Claim 5: kept. Claim 6: a contested limit; the site of the cast, `cast[\CovariantCollection[\T\]\](cc)` at `Library/List.fss:179`, leaves the entry (a line number, and the row's cause). R-825 names another cast; question 3. Claims 7 and 8: kept.
- Why it stays: see "The departures from the map". Live citers (`sources.md:794`, `:810`, `:1311`; `regression/key.md:141`) keep F-143.

## F-144 (split; see `splits/F-144/`)

Kept, F-144:

- F-144 **Under walk, the identity-less reductions, those that extend `AssociativeReduction`, run at their element type.** Walk refuses at load a reduction that declares `simpleJoin` at `Any` instead of its element type. One with static parameters escapes that check, since walk's check of an inherited abstract method skips generic objects (R-665), and it stops at its first join. With the element type unwritten, `BIG MINMAX` and the four tuple forms `BIG MIN_MIN`, `BIG MIN_MAX`, `BIG MAX_MIN` and `BIG MAX_MAX` run. A plain-bounded monoid operator with no static argument is instantiated by the clause-form rule (F-228), so `List`'s `BIG CONCAT` runs, also over a list of list comprehensions. `BIG SQCUP` and `BIG SQCAP` ran in one measurement each, with no gated test, and `PrefixSet`'s `BIG UNION` and `PureList`'s `BIG CONCAT` were not measured. Gated by `tests/UnwrittenBigMinMaxWalk`, `UnwrittenTupleMinMaxWalk`, `UnwrittenBigOperatorsWalk`, `UnwrittenComprehensionElementsWalk` (`List`'s `BIG CONCAT`) and `ReductionSimpleJoinAtAnyWalk` (the refusal at `Any`). Detail: `compile-ladder/rung-reduction-types/REPORT.md` sections 1 and 8; `compile-ladder/rung-walk-elements/REPORT.md` section 7 (the operators that ran).

New, NEW1, in "The checker and the one library":

- **The library's identity-less reductions, those that extend `AssociativeReduction[\R\]`, lift to `Maybe[\R\]`, and their `simpleJoin` and every `lift` take `R`.** A program that names the lifted type as a static argument writes `Maybe[\R\]`, as in `generate[\Maybe[\R\]\](...)`; written `AnyMaybe`, the non-generic trait that `Maybe` extends, that call stops under walk. Read in `Library/FortressLibrary.fss`; gated under walk by `tests/UnwrittenBigMinMaxWalk` and `UnwrittenBigOperatorsWalk`. Detail: `compile-ladder/rung-reduction-types/REPORT.md` sections 1 and 8.

Meaning: unchanged.

- Claims 1 and 4: NEW1. The map gave them to F-59; see "The departures from the map". The tests `UnwrittenBigMinMaxWalk` and `UnwrittenBigOperatorsWalk` and the report's sections 1 and 8 serve both sides and are copied. "Read in `Library/FortressLibrary.fss`" is the kind of evidence for the declarations. Claim 4 is said as what a program writes, not as a tautology, and the call that stops is named ("that call"; `HeapShakedown.fss`'s `generate`, `rung-reduction-types/REPORT.md` section 6).
- Claim 2: sentence 1. Claim 3: sentence 2, with R-665's cause named, which settles the stale check (the row is about the check that skips generic objects; the stop at the first join is the consequence, from `rung-reduction-types/REPORT.md`). Claims 5, 6, 7, 8 and 9: kept.
- The kept opening names walk and `AssociativeReduction`, so a search for walk's reductions without an identity finds it.

## F-173

- F-173 **The specification's type-inference chapter states the rule that the compiled checker builds: the declaration is chosen first, then its static arguments are inferred.** It states P-46, P-48 and P-49. A type parameter that a parameter's declared type mentions inside another type, as `List[\T\]` mentions `T`, is fixed by the argument at that position. One that is the whole declared type of one or more parameters, as `T` is of `x: T`, and that nothing else fixes, takes the narrowest type, within its bounds, that every one of those arguments has or converts into: `ZZ64` for a `ZZ32` and an `NN32`. Where there is none, and no numeral settles the tie, it takes its bound, narrowed by what the call's expected type requires of the return type (P-48). So does a type parameter that neither an argument nor the expected type fixes. Inference never gives a type parameter `BottomType`. The compiled path departs from the chapter in these ways, among others. Its prelude lacks the coercion of `NN32` into `ZZ64`, so a `ZZ32` and an `NN32` instantiate a type parameter at `ZZ`, not `ZZ64`; no callout names this (R-442; observed by `compiler_tests/XXXInferPromoteNN32`, `compile-ladder/rung-inference-checker/REPORT.md` section 5). The chapter's `revival-inference` callouts that open "The interpreter has no static types" and "The compiled type checker instantiates a type parameter" also give walk's departures, such as the return type `BottomType` that walk gives a function expression that declares none (R-587). Plain tests gate the rule for a type parameter that is a parameter's whole type, at its bound where no argument type is narrowest, on both paths: `compiler_tests/InferLone*` and `tests/InferLone*Walk.fss`. Detail: `Specification/basic/inference.tex`, section "The Static Arguments of a Call" (the chapter's rule); `compile-ladder/rung-inference-checker/REPORT.md` section 5; `compile-ladder/rung-instance-bound/REPORT.md` (the bound rule).

Meaning: unchanged.

- Claims 1 to 6: kept. Claim 7: kept; "at `ZZ`" cited from the report's section 5, whose table records "ZZ,ZZ =/= ZZ64,ZZ64", since R-442 holds the cause and not the answer. Claim 8: the callouts named by their opening words in place of `:285-347` and `:448-512` (the second callout starts at line 445). Claim 9: kept. Claim 10: the section named in place of `:45-125` (lines 45 to 125 are "The Static Arguments of a Call").

## F-221

- F-221 **The compiled checker retries a call written as another call's argument against each enclosing declaration's parameter type, where the enclosing call is not accepted otherwise.** It builds P-51 under P-49, so a declaration that accepts the call as written is never passed over. A reduction's plain-bounded big operator, an argument of `__bigOperator` once desugared, so takes the reduction's expected type; one whose bound names its parameter follows the rule for a reduction that writes no static argument (F-364). A chain `a OPLUS b OPLUS c` that only the retry makes acceptable to a multifix declaration runs that declaration, as the specification's multifix rule asks (`Specification/basic/operators/chained-multifix.tex`), not the binary one. Walk gives such an argument no expected type (R-705). Gated by `compiler_tests/InferCallArgument*` and `InferBigOperatorExpectedType`. Detail: `compile-ladder/rung-argument-context/REPORT.md` sections 1, 5 and 8, and its `SKEPTIC.md` finding 5.

Meaning: unchanged.

- Claims 1, 2, 5, 6 and 7: kept. Claim 3: kept; F-364's rule is no longer restated beside its pointer. Claim 4: kept; the state word "now" cut.

## F-220 (merged into F-228)

No line of its own.

- Claim 1: F-228's sentence on `__bigOperator`'s local function, with its path, `Library/FortressLibrary.fss` (the line stands, at line 1519 today).
- Claim 2 (the compiled checker accepts the line; the distance and the checker count find no error there): removed. Decision looked for: a worker who edits the local function. The distance stage gates the library, and F-53 holds the counts; the copied value changes nothing.
- Claim 3: a pointer to F-228; removed with the merge.
- Claim 4: `rung-walk-elements/REPORT.md` section 6 is the count and the distance, the evidence of the removed claim 2, and goes with it. Claim 1's evidence is the report's section 1 (R-703), which F-228 already cites.
- Why F-228 and not F-285: see "The departures from the map".

## F-228

- F-228 **Under walk, a clause form that writes no static argument, a reduction or a comprehension, instantiates its big operator by a declared type, else by the join of its elements' run-time types.** It builds P-48; the declared type and the join are the coordinator's choice (`compile-ladder/rung-walk-elements/REPORT.md` section 1). The declared type is a local variable's, or a top-level or local function's declared return type, for either also where the clause form ends a block. A method's return type, a top-level variable, a field, an assignment, a function expression, a branch, a call's argument and another clause form's body do not direct it. Otherwise the clauses run once into the library's collector, `__elemsOf`, which keeps the elements in order, typed at the join of their run-time types; the operator is instantiated at that join, and the reduction runs over the collected elements, so each body runs once. A declared type or a join that does not fit falls back to the instance that no hint gives: a plain-bounded parameter takes its bound, and an F-bounded one stays open (F-143). So a `SUM` of `ZZ32` and `RR64` values, whose join `Number` is outside the bound, runs with each `+` at its operands' types. The same holds with no element and no declared type. The library declares `__bigOperator`'s local function `body(i: I): L` (`Library/FortressLibrary.fss`); walk runs it only because the big operator is so instantiated, not at `BottomType`. A big operator whose declared result is a trait of its own is read through the `BigReduction`, `Comprehension` or `BigOperator` that the trait extends. Open defects: an empty clause form that no declared type directs takes its bound or stays open (R-716); a comprehension inside another clause form that a declared type instantiates is built at its own elements' join, which the outer instance can refuse (R-717); a clause form that is a call's argument gets no declared type (R-510, R-705). Gated by `tests/UnwrittenListMapComprehensionWalk`, `UnwrittenComprehension*Walk`, `ComprehensionTypedBindingWalk`, `UnwrittenSetBigOperatorsWalk`, `UnwrittenEmptyFloatSumWalk`, `IntMapComprehensionTypedWalk` and `UserBigOperatorResultTraitWalk`. Detail: `compile-ladder/rung-walk-elements/REPORT.md` sections 1, 5 (5.3 lists the contexts) and 10, decision 6; `compile-ladder/rung-walk-overload-if/REPORT.md` section 1, "R-718".

Meaning: unchanged, but the scope is stated: "a reduction or a comprehension that writes no static argument" is now "a clause form", since `SUM e` over a collection writes no static argument but is not instantiated this way (its argument's element type fixes `T`).

- Claim 1: the opening, without its fallback: "else at its bound" read as the whole fallback beside the body's F-bounded case, so the body's fallback sentence (sentence 5) holds both cases. Claim 2: kept, with the coordinator's choice. Claims 3, 4 and 5: kept. Claim 6: kept, with F-220's path, and said as what it changes: walk runs the typed `body(i: I)` only because of this instance, not at `BottomType` (`rung-walk-elements/REPORT.md` section 1, R-703). Claim 7: kept; R-718's number cut (fixed; its test `UserBigOperatorResultTraitWalk` is among the gates). Claims 8 and 10: bare verdicts. Claim 9: verdict with R-717's condition, a comprehension inside another clause form that a declared type instantiates, so that it does not read as F-228's own rule; R-717's example (a declared `List[\Shape\]` of `Circle`s) is the row's. Claims 11 and 12: kept; "decision 6" is the report's fallback decision, apt for sentence 5.
- In: F-141's claim 6 (already F-228's rule) and claim 7 (the coordinator's choice). The source is `rung-walk-elements/REPORT.md` section 1: "This builds P-48 under the coordinator's call, which took the walk probe's way 6 + 7". In: F-143's claims 2 and 3 (see F-143). In: F-220.
- Not in: the giver F-131's claims 9 and 10; see "The departures from the map".

## F-242

- F-242 **`SUM`'s fusion with `MAX` and `MIN` runs through `SumReduction`'s two `distribute` overloads, beside `ActualReduction`'s generic `distribute`.** The fusion pairs are `MaxSumReductionPair` and `MinSumReductionPair`, through which the team's `Generator2` computes the maximum or the minimum of sums in one pass. They hold no site of the distance. A `where` condition on each of the two overloads clears their four unmet bounds. The two overloads answer a pair over `Maybe[\T\]` beside `ActualReduction`'s generic `distribute`, which `SumReduction` inherits; with that one answering `PossibleReductionPair[\K\]`, over its own `K`, they pass the return-type rule (F-75), which clears their two return-type errors. The team's commented text, which answers `PossibleReductionPair[\R\]`, would only move the two errors to the generic. Under walk, the generic `distribute`, which replaced the library's catch-all `distribute(r: Any)`, keeps every fused answer: `GeneratorDeclarations` and microGPT's two quick checks keep their answers, and `MAX` and `MIN` over `SUM` and `SUM` over `PROD` still fuse. The team's spelling `r.distribute[\L1\](q)`, left commented out in `Library/Generator2.fss`, would stop every fused pair under walk (R-744). The fusion stays (P-151). Gated by the distance stage and by `tests/GeneratorDeclarations.fss`, which runs the fusion pairs under walk. Detail: `perf-probes/where-clauses/REPORT.md` A.1 and A.2.1; `perf-probes/generic-distribute/REPORT.md` sections 3, 4 and 5.

Meaning: unchanged.

- Claim 1: sentence 2. Claims 2 and 3: sentences 3 and 4, out of the opening. Claim 4: sentence 1. Claim 5: kept (P-151 cites F-242 for it). Claim 6: kept. Claim 8: kept, with the probe's section 5 from F-248.
- Claim 7 ("R-433, fixed; F-250 gives the landing and its test"): removed as history. Decision looked for: a worker who needs the test that gates the fusion. The gates now stand in the entry: the distance stage, and R-433's reproducer `tests/GeneratorDeclarations.fss`.
- The opening: what all the claims share, the fusion through the two overloads and the generic `distribute`, so that a search for walk's fused answers or the distance's fusion sites finds it.
- In: F-248's claims 1, 2, 5 and 6. "The `Any` method" is said as the library's catch-all `distribute(r: Any)`, which the generic replaced (`generic-distribute/REPORT.md`; `ActualReduction` now declares only the generic); "microGPT's quick pair" as "microGPT's two quick checks". R-744's sentence says that the team's spelling is commented out in `Library/Generator2.fss` and would stop the pairs under walk, as R-744's notes give it.
- F-243's claim 2: cut, a restatement of claims 1 to 3.

## F-243 (kept for chunk comprises, then merged into F-242)

- F-243 **`AnyList`'s `addLeft` and `addRight` stay declared and defined in `AnyList`, respelled under its live `comprises { List[\E\] } where [\E\]` clause; neither moved into `List`.** P-151 moves them into `List`, so the placement is contested (R-799). Read in `Library/List.fsi` and `Library/List.fss`.

Meaning: unchanged for the part kept.

- Claim 1 (the 13 errors filed as waiting on `where` clauses, cleared): removed as history. Decision looked for: a worker who reads the distance's value; F-53 holds it, and each cleared site's entry holds its form.
- Claim 2: F-242's, cut.
- Claim 3: its first half (the clause made live, the bodies respelled) is F-251's own. Its second half, "none moved into `List`", is cited by a live file, review-queue item 188 (`review-queue.md:545-548`), so it is kept: in F-243 until chunk comprises lands, then F-251. The whole line is the claim. R-799 holds it as `CONTESTED`, and P-151 says the opposite, so the line keeps "contested".
- Claim 4: F-59, with the probe's A.2.3 and A.4. R-436 was cited for the cast as the row's cause, not as a site of the distance.
- Claim 5: F-255's, cut; R-634 is fixed.
- Claim 6 (library edits without new language would also have cleared 12): removed as history. Decision looked for: whether to keep the `where` clauses or the fusion; both are built and P-151 keeps the fusion, so the counterfactual changes nothing.
- Claim 7: the batch-17 review is history; the probe's sections went with claim 4 to F-59.
- Live citer `review-queue.md:1431` (item 123, the cast): `repoint.md`, to F-59.

## F-248 (merged into F-242)

No line of its own.

- Claims 1, 2, 5 and 6: F-242 (see there).
- Claim 3 (a `SUM` of `SUM`s stops without walk's inference of a generic method's static arguments, R-21): removed as false today. R-21 is `FIXED` (`743eb5286`), and `tests/NestedReductionFusion.fss` asserts 11 for `sumSum(inits l)`. The opening's last clause said the same.
- Claim 4 (the `SUM` of `SUM`s is 11): removed as F-253's, which states it ("This inference lets the team's generic `distribute` over `K` run nested reductions under walk") with `NestedReductionFusion.fss` as its gate. `record.py merge` repoints F-253's "(F-248)" to F-242, which holds the generic `distribute`.
- Live citers: `sources.md:728` and review-queue item 255, in `repoint.md`.

## F-271

- F-271 **The type group's POPL 2019 paper gives P-48's instance rule: a type parameter that a call's arguments do not fix takes the intersection of its upper bounds.** Its soundness proof does not cover the library's F-bounded big operators, such as `SUM` and `BIG MAX`: its calculus lets no method type parameter occur in an upper bound, and it leaves out top-level functions and functional methods, among other limits. The paper is later than both the specification and the team's unfinished restart of it, `Documentation/Specification/` (F-166). `reviews/decisions-review/popl-recheck.md` checks the curator's decisions against the paper. Read in the paper's extract, `research/extracts/ParkPOPL2019-extract.md`, sections 1, 6 and 8.

Meaning: the scope of claim 3 is stated as the extract gives it. The old opening said "F-bounded functions", and the body "F-bounded method parameters, as in `SUM` and `BIG MAX`". `SUM` is a top-level `opr`, so the calculus leaves it out on two counts; the new sentence gives both reasons, and claims no more.

- Claim 1: the opening. Claims 3 and 4: sentence 1. Claim 2: kept, with "the team's restart" said as F-166 says it, the unfinished restart `Documentation/Specification/`, and with F-166, which owns the texts' lineage (see "Decisions not taken"). Claims 5 and 6: kept; section 1 added, where the extract lists what the calculus omits. Added: the kind of evidence.

## F-273

- F-273 **The specification gives the run-time instance of a generic declaration that dispatch reaches, and that the static call did not select, by the POPL 2019 paper's rule.** It builds P-48. A declaration that the static call selected runs at the instance inferred for the call (F-173). Where an argument's value fixes a type parameter, as a value of `Tag[\X\]` fixes `X`, the rule and both paths agree. Where a type parameter is a parameter's whole type, the argument's run-time type only bounds it from below. The rule then gives it its declared bound, narrowed by what the call's static type requires of the return type. The dispatch paragraph's callout says that both paths take the argument's run-time type there instead. Walk always will, since it has no static types (P-48). The compiled path does so too, an open defect (R-538, the expected failure `compiler_tests/XXXGenericInstanceUnfixed`). The callout also says that the compiled path does not run the paragraph's second example, a generic declaration beside a plain one, reached through an argument of static type `Any` (R-496). Detail: `Specification/basic/overloading.tex`, section "Overloading Resolution", its `revival-dispatch` callout; `compile-ladder/rung-spec-overloading/decision-record.md` sections 5 and 6.

Meaning: unchanged.

- Claims 1 to 6: kept. Claim 7: verdict, said to be an open defect (R-538 is an implementation gap, and its program dies), unlike walk's departure; the cause, "its dispatcher is not given the call's static type", is R-538's. Claim 8: "yet" cut. Claim 9: the section and the callout named in place of `:312-349`.

## F-285

- F-285 **The interpreter's library writes the static argument of every clause form whose big operator's bound names its parameter, and of every list comprehension, in the fourteen components that the distance checks.** It follows P-78. The clause forms left unwritten are of plain-bounded big operators (`BIG ||`, `BIG AND`, `BIG OR`), which the checker takes at their bound, or of `BIG LEXICO`, which has no static parameter. So the distance holds no site of an unwritten argument. The checker infers such an argument itself (F-364); the library's sites stay written. Under walk, the written comprehension makes `List`'s strided subscript answer a `List[\E\]`, and `PureList`'s strided subscript writes it too and answers a `List[\E\]`. Compiled under the one library, a pure list's range subscript, strided or not, is refused (R-1159). Tests: the distance stage (`explorations/coordinator/tools/distance/run.sh`, its typecheck kind 0); `tests/WrittenReductionArgumentsWalk`; `tests/NestedReductionFusion`; `tests/PureListStridedSubscriptWalk`, `tests/PureListStridedSubscriptObjectsWalk`. Detail: `compile-ladder/rung-body-arguments/REPORT.md`, sections 3, 5, 7 and 9.

Meaning: unchanged. "The twelve components ... beside `List`'s two imports (F-288)" is the same set as the fourteen of `tools/distance/run.sh`, settled at the base.

- Claim 1: the opening. Claim 3: kept. Claim 5: kept. Claim 7: kept for the unwritten argument; its fused half went to F-85. Claims 8, 9 and 11 and 12: kept. Claim 10: bare verdict; the cause (`PureList`'s api declares none, the checker types it at `ZeroIndexed`'s) is R-1159's.
- Claims 2 and 6: F-85 (see "The departures from the map").
- Claim 4 (the sites with their lines): removed, as the map gives. The lines had drifted (`BIG MIN[\ZZ32\]` at `:4677` and `:4683`, `SUM[\T\]` at `:2813`, `:3201` and `:3206`, `SUM[\ZZ32\]` at `:4861`), and the distance stage gates the claim. Decision looked for: a worker who looks for a written site; a search of the library finds it. Live citers (`sources.md:1318`, `:1334`; `regression/key.md:120`, `:127`) keep F-285.

## F-300 (removed)

No line.

- Claims 1 to 6: removed. The entry says where the type group's paper, its report and the report's sources lie, and their licences: not the tree's behaviour. Decision looked for: a worker who needs the paper or its licence; `Papers/Variance/README.md`, "Permission and licence", holds both, and INDEX and the rules map lead there. No live file cites F-300; the finished review `reviews/popl2019-rules-map.md:7` keeps its citation.

## F-344

- F-344 **Under walk, a value of the four string objects is read at its trait `String` where walk infers a static argument.** The four are `FlatString`, `CatString`, `EmptyString` and `SubString`, and the reading holds also inside tuple types. So `Cell("s")` is a `Cell[\String\]`. Walk's type text prints each of the four by its trait too, but the ilk still names a string object by its own name, `FlatString`. Walk recognizes each of the four by the component that declares it (`interpreter/evaluator/types/LanguageTypes.java`), at `EvaluatorBase`'s three reads and in `FTraitOrObject.toString`. A number needs no such reading: `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` are objects of their own names (F-379), so `Cell(3)` is a `Cell[\ZZ32\]` and `<|1, 2, 3|>` an `ArrayList[\ZZ32\]`. Test: `tests/LanguageTypeInstancesWalk`. Detail: `compile-ladder/rung-walk-language-types/REPORT.md`, "What changed and why".

Meaning: unchanged.

- Claim 1: the opening and sentence 1. Claim 2: sentence 3, out of the opening, with claim 6 beside it. Claim 3: kept, the lines `:13-33` cut. Claims 4, 5, 7 and 8: kept.

## F-364

- F-364 **The compiled checker instantiates a reduction that writes no static argument by its expected type, else by the type of its body, where the call as written is not accepted.** A reduction that the checker accepts as written is unchanged. For `__bigOperator(BIG OP(), clauses)` with no static argument written, `reductionApplication` (`scala_src/typechecker/impls/Functionals.scala`) first checks the call as written, where the big operator typed alone has an instance (a plain bound, or no static parameter). If that is not accepted, or its type does not convert to the expected type, it writes the static argument as the expected type, then as the body's type, each only where the type meets the bounds of the big operator's one static parameter, and takes the first form that is accepted and converts. The elements are converted to the instance. A call's argument has no expected type where the call is accepted without one (P-51), so a reduction there runs at its body's type. So `SUM`, `PROD`, `BIG MIN` and `BIG MAX` need no written static argument for the checker; the library still writes it (F-285), and the flat program's one clause-form sum does not (F-59). The two paths give such a reduction different instances at a method's return type, a field, a top-level variable and an assignment (R-1008), so a program for both paths writes the argument there. A big operator with two or more static parameters is refused (R-1007). Where the bound names its parameter, a type error in an unwritten reduction's body is reported as the big operator's refusal (R-1015). Observed once, in copies with the argument removed: the library's two `BIG MIN` sites, its list comprehension (F-285) and the flat program's sum in `explorations/run-c4/src/MicroGptFlat.fss` gave no error. Tests: `compiler_tests/InferBigOperatorSelfBound`; `InferBigOperatorExpectedType` and `InferBigOperatorUnwritten` keep passing beside it. Detail: `compile-ladder/rung-static-argument-inferred/REPORT.md`, "Step 1, R-731: the reduction", "5. Old against new" and "7. The stages and the checker's time".

Meaning: unchanged.

- Claims 1 to 12: kept. The opening's second clause moved to the body. The state words "still" (R-1007) and "now written so at" cut, and the line `:38`. "Guards" said in words.

## F-365

- F-365 **The compiled checker instantiates a reference to a generic function by the arrow type that receives it, and refuses one that the arrow type leaves open.** A functional reference with one declaration that has static parameters, no written static arguments and an expected arrow type takes the static arguments that make its instance a subtype of that type (`instantiatedReference`, `scala_src/typechecker/impls/Functionals.scala`). As an argument, it is typed again in the retry with each candidate's parameter type (`retypable`). A static parameter that the arrow type's domain does not fix, such as one that only the function's return type mentions, is refused: 'A reference to the generic function pick takes its static arguments from the arrow type that receives it, and ZZ32->ZZ32 does not fix B.' An arrow type that carries its own static parameters is a subtype of no arrow type and coerces to nothing (`scala_src/types/TypeAnalyzer.scala`, `scala_src/typechecker/CoercionOracle.scala`). A variable bound with no declared type to such a reference keeps its static parameters: where it is applied, the call is refused with a message (`XXXGenericFunctionAsValueUntypedCompiled`), and where it is never applied, the checker stops (R-1010). A static parameter of the function's own counts as unbound also where the kind environment holds its name for another declaration's parameter, as inside a generic declaration that calls its static parameter the same (`carriesOwnStaticParams`, `TypeAnalyzer.scala`). The memo of normalized arrow types keys an arrow type by its static parameters too, so that a generic function's type and an instance written alike are not taken for each other (`normalizeArrowTypeMemo`, `TypeAnalyzer.scala`; gated by `compiler_tests/GenericFunctionAsValueSameNameCompiled`; `compile-ladder/rung-static-argument-inferred/SKEPTIC.md`, its finding on the memo). The tests pass a sized generic function to a callee that is not generic; no test compiles the form of the model's row lift, `rows(rmsn, x)`, a generic callee whose sizes its other argument fixes. Refused: a reference to a name with several declarations of which one is generic (R-1009). Accepted, and then dead at run time: a reference whose expected type is not an arrow type, as at a parameter of type `Any` (R-1012), and a functional method of a generic trait passed as a value inside the trait (R-1013). Tests: `compiler_tests/GenericFunctionAsValueCompiled`, `GenericFunctionAsValueSameNameCompiled`, `XXXGenericFunctionAsValueOpenCompiled`, `XXXGenericFunctionAsValueUntypedCompiled`. Detail: `compile-ladder/rung-static-argument-inferred/REPORT.md`, "Step 2, R-758: the reference to a generic function" and "5. Old against new".

Meaning: unchanged.

- Claims 1 to 6, 8 to 12: kept. Claim 5 and claim 9's half on R-1010 now stand in one sentence that tells which outcome is which: applied, the call is refused (`XXXGenericFunctionAsValueUntypedCompiled`); never applied, the checker stops, 'F is not in the kind env' (R-1010; the report's step 2). The line `CoercionOracle.scala:292-293` cut (those lines are now the head of `checkCoercion`), the class kept. The state words "Still" cut.
- Claim 7: kept in F-365 until chunk export lands, then F-65. Its words: "The memo of normalized arrow types keys an arrow type by its static parameters too, so that a generic function's type and an instance written alike are not taken for each other (`normalizeArrowTypeMemo`, `TypeAnalyzer.scala`; gated by `compiler_tests/GenericFunctionAsValueSameNameCompiled`; `compile-ladder/rung-static-argument-inferred/SKEPTIC.md`, its finding on the memo)." Its source is the skeptic's same-name finding, not the report's step 2; its test serves claim 6 too and is copied. Added: the memo's name, `normalizeArrowTypeMemo` (`TypeAnalyzer.scala`), the route that a worker searches for.

## F-367

- F-367 **Under walk a generic function is a value, received at the arrow type of its parameter or variable.** A function with static parameters has a type of its own as a value (`interpreter/evaluator/types/FTypeGenericArrow.java`), below `Any` and below each arrow type it can be received at. A parameter of a function or a constructor, a local variable declared with an arrow type, a top-level variable of arrow type, mutable or not, and a variable of arrow type at an assignment receive the instance that a direct call with arguments of the arrow's domain types runs (`interpreter/evaluator/values/Fcn.java`, `received`; `interpreter/evaluator/EvaluatorBase.java`, `instanceReceivedAt`). A generic callee's static parameters are fixed by its other arguments first, so the row lift `rows(rmsn, x)` runs with a sized `rmsn`. Where the arrow type leaves a static parameter of the function open, and at `Any`, a type parameter or an untyped place, the value stays generic and each application infers its static arguments, as a direct call does. The compiled checker refuses those forms, walk's departure (R-1021), except at `Any`, where it accepts the reference and the compiled run dies (R-1012; F-365). An overloaded name keeps its whole overload set as a value, and its type holds its generic overloads, so `pick(twice)`, for an overloaded `twice` with a generic declaration, runs the `pick` declared over an arrow type and not `pick(x: Any)` (`OverloadedFunction.type()`); no test pins this choice. Where another argument fixes the callee's type parameter as its whole type, walk fixes it at that value's run-time object type, and the function is refused (R-1018); a size fixed inside the other argument's type, as in the row lift, is not. A function declared in a block with static parameters of its own does not run under walk, called or passed (R-1020). Tests: `tests/GenericFunctionAsValueWalk.fss`, `GenericFunctionRowLiftWalk.fss`, `GenericFunctionAssignedWalk.fss`, `GenericFunctionTopLevelVariableWalk.fss`. Detail: `compile-ladder/rung-generic-function-value/REPORT.md`, "The rule as built" and "Runs to report, not tests".

Meaning: unchanged.

- Claims 1 to 6, 8, 9, 11 and 12: kept; "Not built:" and "at all" cut. Claim 6 keeps "its type holds its generic overloads", the reason that `pick(twice)` runs the arrow `pick`. Claim 8 now tells R-1018's case (the callee's type parameter is the other argument's whole type, fixed at its run-time object type) from the row lift, whose size is fixed inside the other argument's type (`rung-generic-function-value/REPORT.md`; R-1018). Claim 7 was gone at the base. Claim 10: the line `OverloadedFunction.java:3067`, which now holds the end of a method and `argsMatchTypes`, replaced by the method `OverloadedFunction.type()` (`rung-generic-function-value/REPORT.md` section 1, item 5).

## The rows (`proposals.rewrite`)

Nine rows name an entry of this chunk; each is rewritten with every `F-N` and `P-N` cut and its claim, status and class kept. The assessment listed eight; R-716, whose notes cite F-143, is the ninth. The longest line is 1,191 characters (`wc -L`).

- R-510: "(F-55)", "(F-228)" and "(P-12)" cut; "whether before the switch-over is the curator's" keeps the decision in words.
- R-592: "A deliberate departure from P-48 (F-141)" is now "A deliberate departure from the bound rule, the walk-instance rung's default D3".
- R-717, R-716, R-1008: one entry number cut each.
- R-825: "(F-59)" cut. Its cast site disagrees with the old F-143 (question 3); the row's sentence is kept.
- R-589: "P-46 makes the generic applicable ...; F-141 holds the repair for the curator, as it also changes what `declaredBelow` answers at load" is now "By the decided rule the generic applies, at `T = Fruit`, and runs. The repair is the curator's: it changes which declaration runs and what `declaredBelow` answers at load". It takes F-141's claim 14 in words.
- R-663: "F-143 records the rule." and "(F-144)" cut.
- R-1175 (`RETIRED`): "(F-228, F-143), P-48's instance as built" is now ": the decided instance rule as built".

## Decisions not taken

- R-665 could take the consequence that F-144 states, "it stops at its first join", from `rung-reduction-types/REPORT.md`. R-665 names no entry of this chunk, and the entry states the consequence with the row as a pointer. Alternatives: add it to R-665's notes now, or leave it to the chunk that holds R-665's section.
- F-271's sentence on the paper's date restates F-166, which owns the texts' lineage. Alternatives: keep it (now), or cut it to "(F-166)" when chunk harness lands.
- F-250's pointer also credits "F-85's" edits with `embiggen` typed `BigReduction[\T,T\]`, which no entry of this chunk states. Left for chunk comprises (`repoint.md`).

## Questions for the curator

1. F-114: the five examples pass by walk's join, by reading. One run of `ant testSpecData` with a trace of the instance would confirm it. No row is needed either way.
2. F-137, claim 7 (no row): under walk, does `f[\T extends B\](x: T)` called as `f(3)` fail, for a bound `B` that `ZZ32` neither extends nor coerces into but that a numeral converts into? One run of one program settles it. A failure means a new row; a pass means the claim goes. The specification asks for the case ("The Static Arguments of a Call": the narrowest type within the bounds that every argument converts into). Until then the claim stays as it stands.
3. R-825: which cast raises for R-825's own program, `upward`'s `cast[\CovariantCollection[\R\]\](s)` (`Library/CovariantCollection.fss:17`), as the row says, or the unwrap's `cast[\CovariantCollection[\T\]\](cc)` (`Library/List.fss:179`), as the old F-143 said and the skeptic's capture shows for `wr(x3)` and `x3[0:2:2]` (`rung-body-arguments/SKEPTIC.md`)? The test asserts only `CastError`. The entry no longer names a site; the row keeps its sentence until a run settles it.
