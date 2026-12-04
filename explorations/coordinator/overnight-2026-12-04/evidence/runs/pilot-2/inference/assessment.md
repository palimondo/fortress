<!-- The assessor's settlement of chunk "inference" (30 entries) of the FACTS re-sort, pilot run 2, 2026-12-04, at a8e937ab8: re-sort mode (tools/record-clarity/resort.md, "The assessor's part"). -->

# Assessment of the chunk "inference", second run

Read at `a8e937ab8`. Sources: `plan.md` in this folder; `sorting-map-2026-12-02/evidence/remains.md`; the map's section 8; `postmortem-2026-11-24-record-regrowth/evidence/stale-claims.md`; every entry with `facts-extract.sh`; every row that the entries name; the cited reports, tests and code, in bounded reads. Nothing was run. A check that passes has no line below.

## The dispositions

| Entry | Disposition | Checks that fail, or the reason |
|---|---|---|
| F-28 | reword | comprehension; a closed row cited; a defect with no row (settled: a limit under R-26) |
| F-51 | reorganize | merged into F-73; ownership; claim 2's home is outside the chunk |
| F-55 | reorganize | merged into F-73; ownership; evidence (wrong pointer); claims 4 and 5 depart from the map |
| F-56 | reorganize | merged into F-87; a line number |
| F-59 | reorganize | opening; ownership; consistency with F-228; comprehension; evidence (the Table 2 cite); takes claims |
| F-60 | reword | opening; comprehension; evidence kind |
| F-73 | reorganize | split; opening; ownership; evidence (claim 5's test); a row restated |
| F-78 | reorganize | opening; evidence (a moved citation); a closed row; takes F-55's claim 5 |
| F-85 | reorganize | opening; comprehension; present meaning; a line number; consistency with F-285 |
| F-87 | reorganize | takes F-56; present meaning; evidence (a citation that is gone); ownership |
| F-114 | reword | scope and consistency: claim 4 false today, by reading |
| F-137 | investigate | evidence for claim 7 unresolved; ownership (restates F-141) |
| F-141 | reorganize | split; opening; ownership; a plan |
| F-143 | reorganize | merge (a departure proposed); rows restated; a line number; consistency with R-825 open |
| F-144 | reorganize | split; opening; ownership; the R-665 finding settled |
| F-173 | reword | line numbers; evidence for "at `ZZ`" is a report, not the row |
| F-220 | reorganize | retired; ownership; opening; the map's taker does not fit |
| F-221 | reword | present meaning (one state word); the plan says rewritten, so not keep |
| F-228 | reorganize | takes claims; opening (a limit); scope; a row restated |
| F-242 | reorganize | takes claims; opening; evidence (no test); history |
| F-243 | reorganize | retired; present meaning; ownership; three claims depart from the map |
| F-248 | reorganize | retired; scope and present meaning (false today); evidence |
| F-271 | reword | opening; scope; ownership with F-166; evidence kind |
| F-273 | reword | a line number; present meaning; a row's cause restated |
| F-285 | reorganize | opening (false-today count, a pointer, two claims); line numbers; consistency with F-85; a row restated |
| F-300 | reorganize | removed: not about the tree, as the map gives |
| F-344 | reword | opening; a line number |
| F-364 | reword | present meaning (state words); a line number |
| F-365 | reorganize | split; present meaning; evidence (a moved citation) |
| F-367 | reword | evidence (a moved citation); present meaning |

Counts: keep 0, reword 10, reorganize 19, investigate 1. No entry is keep. The three that `plan.md` gives as staying as they are, F-60, F-271 and F-344, each fail the opening rule, and F-344 holds a line number. F-221 has one state word, but `plan.md` gives it as rewritten, so the rules do not let it be keep. Its rewrite is minimal. All 30 go to the writer, F-137 among them. F-137's claim 7 is kept as it stands until its question is settled.

## Rows that the writer rewrites because they name an entry of the chunk

A row never points to an entry (`resort.md`, "Defects and ledger rows"):

- R-510: "(F-55)" and "(F-228)" in its notes.
- R-825: "(F-59)".
- R-589: "F-141 holds the repair for the curator". It takes F-141's claim 14 in words (see F-141).
- R-592: "(F-141)".
- R-663: "F-143 records the rule", "(F-144)".
- R-716: "(F-143)".
- R-717: "(F-228)".
- R-1008: "(F-228)".
- R-1175 (`RETIRED`): "(F-228, F-143)".

## The entries

### F-28: reword

- **Settled, claim 3 (no row: remains §3, map §8).** The 11 classes with no case are listed in `compile-ladder/rung-walk-dispatch/REPORT.md`, section 3, the R-157 bullet. Of them only `TaggedDimType` and `TaggedUnitType` can be written as a return type, "and walk has no dimensions". `MakeInferenceSpecific.defaultCase` calls `bug("Missing visitor ...")`. No team comment makes the gap a rule, and the class comment calls the visitor "a feeble approximation". Walk cannot evaluate a dimension type at all: R-26 says `EvalType` throws on `TaggedDimType`. So the missing cases cannot be reached until R-26 is repaired, and no new row is needed. The sentence stays as a limit with a pointer: dimensions are not built (R-26). Searches: `ledger-find:MakeInferenceSpecific` found nothing, `Missing visitor` found only R-157, and `TaggedDimType` found R-26.
- **Settled, claim 2.** R-157 is `FIXED`, and its reproducer is the entry's own gate, `tests/GenericReturningAny.fss`. So the row number goes and the mechanism stays: `forAnyType` is a no-op, like `forTraitType`.
- **Comprehension fails:** "Its visitor has no case for 11 of the syntax tree's 18 concrete type classes, and of those only the dimension forms can be written as a return type." The reader cannot tell what this means for the work: the cases are unreachable while R-26 stands.
- **Rule:** a closed row is cited: "(R-157, fixed)".

### F-51: reorganize (merged into F-73)

- **Settled, claim 1.** R-388 is `FIXED`. Its compiled reproducer, `CoercionGenericFnCompiledRungC`, is among F-73's tests. `tests/InferCoercionRungK.fss` (a `.fss` with no `.test`) and `compiler_tests/InferCoercionShapes` exist. The row number is cut.
- **Map against the rules, claim 1.** The claim is "on both paths". F-73's opening covers only the checker's half. Walk's half has the subject "walk: static-argument inference". It is a convertible argument at a parameter typed by a type variable that another argument fixes, and F-137 does not state that case. It goes to F-137 (or F-141, the subject's owner), with `tests/InferCoercionRungK`.
- **Map against the rules, claim 2.** The map's subject list gives "the library: the array element bound and algebra" (owner F-151), but its fate is "move F-73". F-73's opening, the checker's inference, would not lead a reader to an under-walk claim about library operators. By "Where a claim goes", the claim's home is the owner of the array-scalar operators: F-119 for `+`, `-`, `MIN` and `MAX` between an array and a scalar, and F-151 for the vector and matrix juxtapositions with a scalar. Both are in chunk arrays. The claim is kept in F-51's giver line until that chunk lands, with its evidence, `reviews/numeric-hierarchy-integration-review/row388-container-probe.md`.
- **Ownership fails:** two subjects. "So under walk the library's array-scalar `+`, `-`, `MIN` and `MAX`, and the matrix-scalar juxtaposition and `DOT`, take a `ZZ32` scalar with `RR64` elements."
- **Rule:** a closed row: "(R-388, fixed)". Claim 3, "F-73 and F-137 give each path's rule", is a list of pointers and is cut.

### F-55: reorganize (merged into F-73)

- **Settled, claim 4 (R-510).** F-137 already holds the verdict: "a static argument that only the call's result mentions, at a typed binding (R-510)". R-510 holds the example and the mechanism: "`a: BoxK[\ZZ64\] = wrapK(3)` is refused" and "since the binding converts a result that is the type parameter itself, and no coercion converts a `BoxK[\ZZ32\]`". Claim 4 is cut as a restatement. **Map against the rules:** the map's subject list gives the claim to walk (owner F-141), but its fate is F-73, whose opening (the compiled checker) would not lead a reader to a walk defect.
- **Settled, claim 5.** The claim, "A parameter with no written bound is bounded by `Any` on both paths, so a parameter that nothing fixes takes `Any`", is true. The `revival-inference` callout of `Specification/basic/inference.tex` that opens "The compiled type checker instantiates a type parameter" says "on the compiled path, as in the interpreter, a type parameter declared without an extends clause is bounded by Any". F-296 holds it for `fortress compile`, and P-48 has "(`Any` if it has none)". But its pointer "(F-78)" names an entry that does not state the bound `Any`. **Map against the rules:** the claim is about the instance of a parameter that nothing fixes, so it goes to F-78, whose opening leads a reader to it, with a pointer to F-296 for the bound. F-73's opening is about inference with coercion and would not lead a reader to it.
- Claims 1 and 2 are held by F-73 (the checker) and F-137 (walk). Claim 3 is a list of pointers and is cut.
- Live citer: `.claude/skills/fortress-repo/references/sources.md:795` lists F-55. It goes to `repoint.md` as F-73.
- **Ownership fails, and a row is restated:** "Under walk, a typed binding converts a call's result after the call and does not fix the call's static arguments: `a: BoxK[\ZZ64\] = wrapK(3)` infers `T` from `3` as `ZZ32` and is refused, since no coercion converts a `BoxK[\ZZ32\]` (R-510)."
- **Evidence fails:** "so a parameter that nothing fixes takes `Any` (F-78)". The pointer does not hold the claim.

### F-56: reorganize (merged into F-87)

- **Settled, claim 2.** `scala_src/typechecker/impls/Operators.scala` lines 88 to 90 still hold the case `SJuxt(info, multi, infix, front::rest, true, true)`, under the comment "If this juxt is actually a fn app". The claim holds. The line number is cut, and the case is named: the `SJuxt` case whose `fnApp` flag is true. `compiler_tests/InferCoercionShapes` exists.
- Live citer: `explorations/coordinator/tools/orientation/regression/key.md:141` cites F-56 among its evidence. It goes to `repoint.md` as F-87.
- **Rule:** a line number: "`scala_src/typechecker/impls/Operators.scala:88-90`".

### F-59: reorganize

- **Settled, the stale check ("cites a thing that is gone").** "Table 2" is the bold caption "**Table 2. Option A on the checker**" inside section 5 of `reviews/sum-replacement-judgement.md`, not a heading. Cite it as "section 5, its Table 2". The entry itself says the table was measured before P-48 and before F-364, so it is history. The claim's evidence today is its three tests.
- **Settled, claim 5.** `explorations/run-c4/src/MicroGptFlat.fss:38` reads `matOffset(i: ZZ32): ZZ32 = ∑[j <- 0#i] matCount(j)`. It writes no static argument, and it is the body of a top-level function declared `ZZ32`. The claim holds, and review-queue item 549 agrees.
- **Incoming claims:**
  - F-144's claims 1 and 4 (the map).
  - F-131's claim 10, from a giver outside the chunk. R-436's cause is the identity's fallback, `additiveIdentity`'s `else => cast[\T\](0)`, as its notes say, and P-78 states the same failure. Its home is F-59, which owns the identity's fallback, not F-228 as the map gives.
  - F-243's claim 4, the casts at `additiveIdentity`'s and `multiplicativeIdentity`'s fallbacks. Its home is F-59, not F-242 as the map gives (see F-243).
  - F-131's claim 9, proposed here (see F-228).

  F-59's opening, as it will stand, must name what a reader looks for when searching for these claims: the identity-less reductions (`AssociativeReduction` and `Maybe`) and the identity's fallback. Otherwise F-144's claims 1 and 4 need an entry of their own.
- **For the skill writer:** `.claude/skills/fortress-repo/references/sources.md` lines 796, 802, 1309, 1318 and 1334 cite F-59 for the checker's reductions rule, which is F-364's, P-78's and F-285's (the stale check of 2026-11-24).
- **Opening and ownership fail:** two claims on two subjects. "`SUM` and `PROD` take their identity from the static argument, and the compiled checker takes an unwritten one from the reduction's expected type, else from the type of its body." Claims 2 to 4 restate F-364, F-221 and F-228. The map's subject list gives them to F-87 and F-228, but its fate is "stays". By the rules each is a pointer with a few words, and the restated rule goes.
- **Consistency fails:** "Walk instantiates the big operator at its value's declared type, else at its elements' join, and leaves the parameter open only with neither (F-228, F-143)". F-228 says that a declared type or a join that does not fit falls back, and an F-bounded parameter then stays open. That happens, for example, for a `SUM` of `ZZ32` and `RR64`.
- **Comprehension fails:** "C4 leaves the static argument out of its one clause-form sum". "C4" is undefined; it is the model program in `explorations/run-c4/`. List it in `concepts.md`.
- **Evidence fails:** "Detail: `reviews/sum-replacement-judgement.md` section 5, Table 2, measured before P-48 and before the checker inferred an unwritten argument (F-364)". The cite is a caption, and the measurement predates the rule that it is cited for.

### F-60: reword

- **Settled.** `tests/simpleSum.fss` asserts `EmptyReduction` for an empty `BIG MIN` (`catch x EmptyReduction`). The cited sections exist. P-78 cites F-60 for a maximum's identity, so claim 2 stays.
- **Opening fails:** it holds a second claim, which the body restates. Opening: "but not a maximum's identity". Body: "A maximum's identity is its type's least element, which a coercion does not carry".
- **Comprehension fails:** "A coercion keeps the arithmetic, on both paths." The judgement means that a coercion preserves the arithmetic, so it carries zero and one. The sentence does not say that.
- **Evidence fails:** the main claim's kind of evidence is not stated. `reviews/max-min-identities-judgement.md`, "The decision in three sentences" and section 1, argues it by reading, and no test holds it.

### F-73: reorganize (split; F-51 and F-55 merged in)

- **Settled, remains §1 (what goes with each part):**
  - Claim 3, for F-408 (chunk export), goes with `compiler_tests/XXXInferAmbiguousCoercion` and `XXXInferSigmaTie`, which both refuse a tie with "Ambiguous coercion" (`rung-inference-checker/REPORT.md` section 5, the tests' table), and with section 3.2, "The ambiguity check".
  - Claim 5, for F-342 (chunk numerals), goes with `compiler_tests/InferNumeralTie`, which F-73 does not name. In that test `pickn(3)` takes `pickn(ZZ32)` and `pickb(3000000000)` takes `pickb(ZZ64)`. It also goes with section 3.2 (`numeralTie`).

  Both claims are kept in F-73, as sentences of their own, until those chunks land.
- **Settled, claim 7.** R-506's notes hold "where a lone parameter that numerals alone fix counts one choice" ("takes their default, its one choice"), so the claim becomes a bare verdict. Claim 6 (R-507) is already one. Both rows are `NEGATIVE-VERIFIED`.
- Live citers: `review-queue.md:1351` (item 209, P-173) cites F-73 for the numeral tie, and `sources.md:795`, `:810` and `:1190` cite it too. Each goes to F-342 once the numerals chunk lands.
- **Opening fails:** it holds an example: "as `T` in `pick[\T\](x: T, y: T)`".
- **Ownership fails:** claims 3 and 5 are on other subjects. "A coerced declaration ranks below one that needs no coercion. A tie among coerced declarations is refused, \"Ambiguous coercion\", ..."; "When the tied declarations differ only at positions where the call passes a numeral, the checker reads the numeral as `ZZ32` ...".
- **Evidence fails:** no gate is named for claim 5, which is `InferNumeralTie`.
- **Rule:** a row's description is restated: "where a lone parameter that numerals alone fix counts one choice (R-506)".

### F-78: reorganize (takes F-55's claim 5)

- **Settled, the stale check.** `Functionals.scala:962-966` no longer holds the order of the attempts. The list `attempts` in `scala_src/typechecker/impls/Functionals.scala` holds it, in the order the claim gives: subtyping without the context, subtyping with it, coercion with it, coercion without it. Cite the list and cut the lines.
- **Settled, claim 4.** It is a worker's choice and stays, marked with D4 of `rung-instance-bound/decision-record.md`. Review-queue item 2 (`review-queue.md:130-134`) holds the curator's question on the second and fourth attempts, and item 273 says that the sentences left P-49 for F-78.
- **Settled, claim 5.** R-541 is `FIXED`, and its reproducer, `compiler_tests/CoverageReturnInferred.test`, is not among F-78's gates. If the number is cut, name that test in its place, so that the claim keeps its evidence.
- **Settled, claim 6.** R-559 holds the cause ("No run-time class for an intersection type"), so the claim becomes a bare verdict.
- Live citers: `review-queue.md:130`, `:134` and `:1079`, `tools/orientation/regression/key.md:141` and `sources.md:794`. All stay.
- **Opening fails:** two claims: "..., never `BottomType`, and tries a call by subtyping without the expected type first."
- **Evidence fails:** the entry cites a thing that has moved: "`scala_src/typechecker/impls/Functionals.scala:962-966`".
- **Rule:** a closed row: "(R-541)".

### F-85: reorganize

- **Settled, claim 2 (R-632).** The map says "description to R-632", but R-632 is `FIXED` (`bd00ad997`). By the rule, a closed row's number is cut and the property stays. The distance stage, not the row, is the evidence. The cast stands today: `cast[\O0\]((outer'.unwrap)(gg'.generate2...))` in `__bigOperator2`'s fused branch. Name the branch and cut `:1678`.
- **Settled, claim 4.** `Condition`'s bodies write `cond[\Boolean\]` and `cond[\E\]` (`holds` and `get` in `FortressLibrary.fss`). The claim holds.
- **Settled, claim 5 (cut).** It says that F-250 holds the identities' casts. F-250 states them in a parenthesis, but credits them to "F-85's" edits, which F-85 never states. The casts belong in F-59, with F-243's claim 4. F-250's pointer goes to `repoint.md`'s part for the applier, as F-59. R-628 and R-629 are `FIXED`, so the cut costs nothing.
- **Consistency and ownership fail:** F-285's claims 2 and 6 repeat claim 2 ("`__bigOperator2`'s fused arm casts its result to `O0`", "uses the library's cast device ... (F-264)"). Two entries on one subject state the same claim. One holds it and the other points to it.
- **Opening fails:** two sentences and two claims: "... are in forms that the library already uses. `__bigOperator2`'s fused branch passes its result through `cast[\O0\]`."
- **Comprehension fails:** "the rung's repairs". The reader cannot tell which rung (`rung-generator-slips`).
- **Present meaning fails:** "The sites that the rung left were cleared by other work".
- **Rule:** a line number: "(`Library/FortressLibrary.fss:1678`)".

### F-87: reorganize (takes F-56)

- **Settled, the stale check.** "The expected type" is not a heading. It is the run-in lead `\emph{The expected type.}` of a paragraph in section "The Static Arguments of a Call" of `Specification/basic/inference.tex`. That paragraph lists the contexts. Cite it as that paragraph.
- **Settled, claim 6.** "F-226 gives ...; F-70 ..." points to other subjects. No claim of F-87 needs it, and a worker finds F-226 and F-70 by their own openings. It is a candidate for removal, and no live file cites it.
- **Present meaning fails:** "Besides the contexts that it already had, such as a typed declaration's right-hand side". The reader must reconstruct which contexts the checker had before.
- **Evidence fails:** the entry cites a thing that is gone: "(`Specification/basic/inference.tex`, \"The Static Arguments of a Call\", \"The expected type\")".
- **Ownership fails:** "F-226 gives how it renames an inherited method's static parameters at a call, and F-70 where it checks a written static argument against its bound."

### F-114: reword

- **Settled, the counts.** The counts 135 and five were settled at the base.
- **Settled, claim 4 (open since 2026-11-24): false today, by reading, not run.** The entry's history (`FACTS-history.md:1789`) names the five examples: `Overview.Expression.big`, `Overview.factorial`, `OprDecl.Postfix`, `OprDecl.Bracketing` and `Generators.ReductionClass`. They write:
  - `factorial(n) = PROD[i <- 1:n] i`;
  - `opr (n: ZZ32)! = PROD[i <- 1:n]i`, twice;
  - `SUM[i <- x.indices()]x[i] DOT y[i]`, in an operator with no declared return type;
  - `y = SUM [x <- 1#100] 3 x + 2`.

  Each is a nonempty clause form over `ZZ32` elements, with no declared type that directs it. By F-228's rule (climb batch 15 rung B, after the sentence of 2026-10-13), walk instantiates such a form at its elements' join, `ZZ32`, which fits the F-bound. The open parameter is reached only with no element, or with a join outside the bound. So the five pass by the join, not because the parameter stays open. A run of `ant testSpecData` would confirm this; it is not needed to rewrite the claim.
- **Settled, P-124 against `library/`'s five.** `SpecDataJUTest` names only the three folders, a choice of the team's (unchanged since `5a68404fd`). P-124 defers to F-114 ("F-114 says which 130 it runs"), and F-114 states the scope. The entry has no conflict here.
- R-424 is `FIXED`, so its number is cut.
- **Scope and consistency fail:** "Five examples write no static argument on a generic big operator whose bound mentions its static parameter, and they pass only because walk leaves that parameter open (F-143; R-424, fixed)." This disagrees with F-228.

### F-137: investigate (claim 7); the rest goes to rewrite

- **Settled, claim 5 (R-509).** The row's class is `deliberate (walk)`, under P-59: walk chooses a coercion by the run-time value until the switch-over, and the curator accepts this. The map counts the claim as a defect. The entry says it as a property, and should mark it as building P-59, with R-509 as its deliberate row.
- **Settled, claim 6.** R-510, R-511 and R-1211 are `NEGATIVE-VERIFIED`, and the sentences are bare verdicts.
- **Unresolved, claim 7 (no row: remains §3).** P-76 says today that walk "converts an integer numeral from its exact value at each place that fixes a type, and elsewhere evaluates it at its default". A type parameter's bound fixes no type, so the inference in the claim still stands. The specification asks for the case: "The Static Arguments of a Call" gives the narrowest type within the bounds that every argument converts into (F-173's claim 4). No row holds it: `ledger-find` for "numeral bound walk ZZ32 coerces" and for "P-76" found nothing. **Narrow question:** under walk, does `f[\T extends B\](x: T)` called as `f(3)` fail, for a bound `B` that `ZZ32` neither extends nor coerces into but that a numeral converts into? One run of one program settles it. A failure means a new row; a pass means the claim goes. Until then the claim is kept as it stands.
- **Ownership fails:** "With no narrowest candidate, the parameter takes its bound where every argument is below the bound (F-141), and otherwise the arguments' join." F-141's claim 3 says the same, and both entries define "lone type parameter". F-141 owns the subject, by the map. One entry holds the claim and the other points to it. Put "lone type parameter" in `concepts.md`.
- **Evidence unresolved:** "Nor does it reach, by inference and not measured, a numeral that fits `ZZ32` passed alone ...".
- Live citer: `review-queue.md:1078` (item 272: P-46's sentence on walk's promotion moved to F-137). The claim stays.

### F-141: reorganize (split; F-143 merged in by the map)

- **Settled, claims 6 and 7, for F-228 (remains §1).** The source of claim 7 is `rung-walk-elements/REPORT.md`, section 1: "This builds P-48 under the coordinator's call, which took the walk probe's way 6 + 7 (`perf-probes/walk-plain-bound/REPORT.md` sections 1, 3 and 7)". F-228's "decision 6" is a different decision (the fallback when a hint does not fit). So the moved choice is marked "the coordinator's choice (`rung-walk-elements/REPORT.md` section 1)". F-141's tests do not serve the two claims, and F-228's tests do. The report pointer is already F-228's.
- **Settled, claim 14 (plan, cut).** R-589's notes hold it ("F-141 holds the repair for the curator, as it also changes what `declaredBelow` answers at load"), and `PLAN.md:377` holds the plan. R-589's rewrite says it in words, for example: the repair is the curator's, since it changes which declaration runs and what `declaredBelow` answers at load. Nothing else cites the claim.
- **Settled, claims 8 to 13.** D3 (with R-592, class `deliberate`) and D5 are workers' choices, marked by their decision record, and they stay. R-591, R-612, R-616, R-587 and R-589 are `NEGATIVE-VERIFIED`, and the sentences are close to bare verdicts.
- Live citers: `review-queue.md:834` and `:835`, `regression/key.md:141-142` and `sources.md:794`. All stay.
- **Opening fails:** it holds a second claim, F-137's: "and a lone one with no narrowest candidate takes its bound where every argument is below it".
- **Ownership fails:** "A reduction or comprehension that writes no static argument fixes its big operator's parameter by the declared type of its value, else by its elements' join (F-228). That rule is the coordinator's call."
- **Present meaning fails:** a plan: "whose repair changes which declaration runs, the curator's to decide".

### F-143: reorganize (a departure from the map's merge proposed)

- **Settled, claims 2 and 3, for F-228.** Claim 2 restates F-228's rule and becomes a pointer. The verdict of claim 3 is F-228's claim 8 (R-716). Its description ("takes `ZZ32`'s identity whatever its body's type") is R-716's: "`additiveIdentity`'s typecase takes its first clause, `() -> ZZ32`".
- **Settled, claims 4 and 6.** R-663 and R-825 are `CONTESTED`, so their behaviour stays as limits, marked contested.
- **Unresolved for R-825's rewrite, not for the entry: the site of the `CastError`.** The two sources name different casts:
  - F-143: `cast[\CovariantCollection[\T\]\](cc)` at `Library/List.fss:179`. That is the unwrap of `BIG <|[\T\]|>`, which stands there today. The skeptic's capture supports it: "CastError, at Library/FortressLibrary.fss:36:13-27, from Library/List.fss:179:65-98", for `wr(x3)` and `x3[0:2:2]` (`rung-body-arguments/SKEPTIC.md`).
  - R-825: `upward`'s `cast[\CovariantCollection[\R\]\](s)` at `Library/CovariantCollection.fss:17`, for another program (`emptyOf().addRight(Leaf)`).

  Both come from climb batch 22 rung R, and the test asserts only `CastError`. The site leaves the entry anyway (it is a line number and the row's cause). **Narrow question for the row:** which cast raises for R-825's own program?
- **Settled, claim 5.** The skeptic's probe has no gated test, and the entry says so. It stays.
- **Map against the rules.** The map merges F-143 into F-141 as the exception to F-141's rule. F-141's opening ("an unfixed type parameter takes its declared bound") leads a reader to claim 1 only if it names the open case. Claims 4, 5 and 6 are on the open type's own behaviour:
  - what a tuple or generic type that holds `OPEN` admits at dispatch;
  - a method over an open `T`;
  - the `CastError` of a comprehension at it.

  These change apart from F-141's rule (they carry two `CONTESTED` rows), and a reader who searches for `OPEN` would not find them under F-141's opening. By "Where a claim goes", they need an entry whose opening names them: F-143 itself, rewritten in place as the owner of walk's open type. Claim 1 may also stand in F-141 as one sentence with a pointer. The writer states the departure.
- Live citers: `sources.md:794`, `:810` and `:1311` and `regression/key.md:141`. If the merge is applied, these go to `repoint.md`.
- **A row is restated:** "an empty `SUM` or `PROD` that no declared type directs, which takes `ZZ32`'s identity whatever its body's type (R-716)"; "beside `pick(x: Any)`, `pick(x: (T,T))` does not take `(1, 2)`, though a lone `one(x: (T,T))` does (R-663, contested)".
- **Ownership fails:** claims 2 and 3 are on reduction instantiation, which is F-228's subject.
- **Rule:** a line number: "(`Library/List.fss:179`)".

### F-144: reorganize (split)

- **Settled, the stale check ("a ledger row's status disagrees"; map §8).** The citation is apt. `ReductionSimpleJoinAtAnyWalk.test` expects "does not define an abstract method declared in type AssociativeReduction". So walk's refusal at load is the check of an inherited abstract method left without a body. R-665 says that this check skips generic objects (`declared = !(selfType instanceof GenericTypeInstance)`, `Constructor.java`). A reduction with static parameters therefore escapes the check by R-665's cause. R-665 does not hold the consequence, "stops at its first join". The row's rewrite may add it, from `rung-reduction-types/REPORT.md`.
- **Settled, claims 1 and 4, for F-59 (remains §1).** They take with them `rung-reduction-types/REPORT.md` sections 1 and 8. Copy the tests that serve both sides: `UnwrittenBigMinMaxWalk` and `UnwrittenBigOperatorsWalk` (R-628's reproducer). Claim 4 names no test. The move holds only if F-59's opening names the identity-less reductions (see F-59).
- **Settled, claim 7.** It is an evidence limit (one measurement each; two operators not measured) and stays.
- **Ownership fails:** the library's subject (claims 1 and 4) stands beside walk's (claims 2, 3, 5 and 6).
- **Opening fails:** the opening is claim 1, which leaves the entry, with its mechanism after a colon: "The identity-less reductions are typed at their element type: `AssociativeReduction[\R\]` lifts to `Maybe[\R\]`, and its `simpleJoin` and every `lift` take `R`."

### F-173: reword

- **Settled, R-442 (map §8, with F-138's claim 5).** R-442 holds the cause: `NN32` into `ZZ64` is among the prelude's missing conversions, and `ZZ64` coerces from `NaturalNumeral` and `ZZ32` only. Its reproducer, `XXXInferPromoteNN32`, asserts `ZZ64,ZZ64`. The answer `ZZ` is recorded in `rung-inference-checker/REPORT.md` section 5, in the tests' table: "run REACHED, then \"ZZ,ZZ =/= ZZ64,ZZ64\", Saw expected failure". So "at `ZZ`" stands on that report section. Either the row's rewrite takes the observed answer, or the entry cites the report.
- **Settled, the specification's claims (map §8: not read against the tree).** Section "The Static Arguments of a Call" of `inference.tex` holds the rule. It gives `ZZ64` for a `ZZ32` and an `NN32`, and never `BottomType`. Two `revival-inference` callouts are cited. One opens "The interpreter has no static types". The other opens "The compiled type checker instantiates a type parameter", at line 445, not 448, and it gives walk's `BottomType` for a function expression. Name the callouts and cut the lines. `compiler_tests/InferLone*` and `tests/InferLone*Walk.fss` exist.
- **Evidence fails:** "(R-442, `compiler_tests/XXXInferPromoteNN32`)". The row does not hold "instantiate a type parameter at `ZZ`"; the report section does.
- **Rule:** line numbers: "`Specification/basic/inference.tex:285-347` and `:448-512`" and "`Specification/basic/inference.tex:45-125`".

### F-220: reorganize (retired; a different taker proposed)

- **Settled, claim 1.** `body(i: I): L = r.lift((o.body)(i))` stands in `Library/FortressLibrary.fss`, at line 1519 now. F-228's claim 6 states the same declaration: "the library types `__bigOperator`'s local function `body(i: I)` at the element type `I`".
- **Settled, claim 2.** It is a copied gate value (F-53 holds the counts) and is cut.
- **Map against the rules.** The map merges F-220 into F-285. F-285's opening ("the library writes the static argument of every clause form ...") would not lead a reader to `__bigOperator`'s local `body`, and F-228 already holds the claim. Merge F-220 into F-228, adding `rung-walk-elements/REPORT.md` section 6 to F-228's report pointer.
- **Ownership fails:** "The distance stage and the checker count find no error at the line (F-53)." This is a copied value, and claim 1 duplicates F-228's claim 6.
- **Opening fails:** two claims: "declares its parameter's type, `body(i: I): L` ..., and the compiled checker accepts the line".

### F-221: reword (minimal)

- **Settled.** R-705 is `NEGATIVE-VERIFIED`, and the sentence is a bare verdict. The tests exist. `SKEPTIC.md` finding 5 exists ("a chosen declaration changed, and no test showed it"). No claim comes to the entry or leaves it. `plan.md` gives it as "rewritten in place", so it cannot be keep.
- **Present meaning fails (a state word):** "A chain `a OPLUS b OPLUS c` that only the retry makes acceptable to a multifix declaration now runs it, not the binary one."
- Minor: "one whose bound names its parameter takes that type, else its body's (F-364)" restates F-364's rule beside its own pointer.

### F-228: reorganize (takes claims)

- **Settled, the incoming claims:**
  - F-141's claims 6 and 7. Claim 7 is marked as the coordinator's choice, `rung-walk-elements/REPORT.md` section 1.
  - F-143's claims 2 and 3: the first is a pointer, and the second's description goes to R-716.
  - F-220, by the departure proposed under F-220.
- **Map against the rules, F-131's claim 9** ("`SUM <|1, 2, 3|>`, with no static argument, is 6, its list read at `ZZ32`"). `SUM <|1,2,3|>` is `SUM e` over a collection, declared `opr SUM[\T extends AdditiveGroup[\T\]\](g: Generator[\T\]): T` in `FortressLibrary.fss`, and the argument's element type fixes its `T`. F-228's rule is the one for clause forms ("the clauses run once into the library's collector, `__elemsOf`"). Placed here, the claim would tell a reader that a declared type directs `SUM e`. Its home is F-59, beside F-59's claim 6 ("`SUM e` over a collection `e` ... need none (P-78)"), with F-344 for the list read at `ZZ32`. Name the home in "For the chunks that follow".
- **Map against the rules, F-131's claim 10:** its home is F-59, not F-228 (see F-59).
- **Settled, claim 7.** R-718 is `FIXED`, and its test, `UserBigOperatorResultTraitWalk`, is among the entry's gates. The number is cut and the property stays.
- **Settled, claims 8 to 10.** They are bare verdicts on R-716, R-717, R-510 and R-705.
- **Opening fails:** it holds a limit: "where an F-bounded parameter stays open".
- **Scope fails:** "a reduction or a comprehension that writes no static argument". The body's rule is the clause forms' ("Otherwise the clauses run once into the library's collector"). A `SUM e` over a collection writes no static argument but is not instantiated this way. Say "clause form" in the opening.
- **A row is restated:** "which a declared `List[\Shape\]` refuses where its elements are all `Circle`s (R-717)". That is R-717's example.

### F-242: reorganize (takes F-243 and F-248)

- **Settled, claim 7 (cut).** R-433 is `FIXED` (`2b1cd8e63`), and "F-250 gives the landing and its test" is history. With it cut, F-242 names no test. Name the gates of claim 1: the distance stage (no site) and R-433's reproducer, `tests/GeneratorDeclarations.fss`, which runs the fusion pairs under walk.
- **Settled, claim 5.** It stays. P-151 cites F-242 for it ("as the team wrote it, it only moves them"), and review-queue item 275 says that the measurement is in F-242.
- **Incoming claims.** F-248's claims 1, 2, 5 and 6 come in. R-744 is `NEGATIVE-VERIFIED` and its sentence is bare. F-243's claim 2 restates claims 1 to 3 and is cut. F-243's claims 3, 4 and 5 and F-248's claims 3 and 4 go elsewhere (see those entries). The new opening must name what all the claims share, the fusion pairs and the generic `distribute`, so that a reader who searches for walk's fused answers finds the entry.
- **Opening fails:** it holds the two clearing mechanisms: "a `where` condition on each of `SumReduction`'s two `distribute` overloads clears their four unmet bounds, and `ActualReduction`'s generic `distribute`, ..., clears their two return-type errors".
- **Evidence fails:** no test is named: "R-433, fixed; F-250 gives the landing and its test."
- **Present meaning fails:** the same sentence is history.

### F-243: reorganize (retired)

- **Settled, claim 3 (remains §5: a new entry?).** No new entry. F-251's opening names `AnyList`'s clause `comprises { List[\E\] } where [\E\]`, and F-251 already says that `addLeft`, `addRight` and the unwrap were respelled. One part, that none moved into `List`, is cited by a live file: `review-queue.md:545-548` (P-151's sentence against R-799, which is `CONTESTED`; "Home: ... FACTS F-243"). So it is not removed. It is kept in F-243's giver line until chunk comprises lands, with F-251 as its home, and the queue line is repointed. P-151 says the opposite ("move into `List` (R-799)"), so the claim keeps "contested" with it. The plan of chunk comprises already raises R-799 for F-251.
- **Settled, claim 5.** F-255 holds it: "`List` extends `LexicographicOrder` ... only where ...; its `ZeroIndexed[\E\]` entry and its own element-wise `opr =` stand outside the condition". R-634 is `FIXED`. The claim is cut as a restatement, and no new entry is made.
- **Settled, claim 4.** The casts stand: `else => cast[\T\](0)` in `additiveIdentity`. The citation of R-436 is apt but unexplained: the cast is R-436's cause, as its notes say, not a site of the distance. **Map against the rules:** the claim's home is F-59 (the identity's fallback), not F-242, whose opening (the fusion pairs) would not lead a reader to it. Take the where-clauses probe's A.4, B.0 and B.3 with it. Live citer: `review-queue.md:1431` (item 123) cites F-243 and F-250 for the cast; repoint it to F-59. F-250's "F-85's (...)" goes to `repoint.md`'s part for the applier, as F-59.
- **Settled, claims 1, 2, 6 and 7.** Claims 1 and 6 are history and are cut (the map). Claim 2 restates F-242 and is cut. Of claim 7, `reviews/batch-17-review.md` section 2 is history.
- **Present meaning fails:** "The 13 errors that were filed as waiting on `where` clauses, 13 of the distance's 49 at the gates of climb batches 15b and 16, are all cleared".
- **Ownership fails:** four subjects (the fusion pairs, `AnyList`, the identities' fallbacks, the list comparisons).
- **Evidence fails:** no test is named.

### F-248: reorganize (retired into F-242)

- **Settled, map §8 (whether R-21 still stops a `SUM` of `SUM`s, given F-253).** It does not. R-21 is `FIXED` (`743eb5286`, climb batch 17 rung W). Its notes say that "the nested reductions of `Generator2.fss:73` run (`NestedReductionFusion`)", and `tests/NestedReductionFusion.fss` asserts 11 for `sumSum(inits l)`. So the opening's last clause and claim 3 are false today. Claim 4 is the present property, and F-253 states it ("This inference lets the team's generic `distribute` over `K` run nested reductions under walk (F-248)"), gated by `NestedReductionFusion.fss`.
- **Map against the rules, claims 3 and 4.** The map's subject list gives F-26 (chunk overloading) and its fate gives F-242. F-253 (chunk overloading) owns them and holds claim 4 already. Claim 3 is cut (false today), and claim 4 is cut as F-253's. `record.py merge` repoints F-253's pointer to F-242.
- **Scope and present meaning fail (false today):** "and stops a nested reduction with no fused pair only where walk infers no static argument of a generic method"; "A `SUM` of `SUM`s over a generator of generators stops without walk's inference of a generic method's static arguments (R-21)"; "on the tree that holds both".
- **Evidence fails:** no gate is named for claim 1, "keeps every fused answer". `GeneratorDeclarations` and `NestedReductionFusion` are named as programs, not as gates.

### F-271: reword

- **Settled.** `research/extracts/ParkPOPL2019-extract.md` has section 6 ("What it proves and what it leaves open") and section 8 ("Bearing on the decisions on record"). Its section 1 gives what FGFV omits: functional methods, and top-level functions. `reviews/decisions-review/popl-recheck.md` exists. The claims are about the paper and need no read of the tree. `review-queue.md:160` and `:162` cite F-271, and those citations stay.
- **Opening fails:** it holds a number, an example and two claims: "gives P-48's instance rule, and its soundness proof does not cover the library's F-bounded functions, such as `SUM` and `BIG MAX`".
- **Scope fails:** the opening says "F-bounded functions", and the body says "F-bounded method parameters are outside it". `SUM` is a top-level `opr`, which the calculus leaves out altogether (claim 4).
- **Ownership and consistency fail:** "The paper is later than both the specification and the team's restart (F-166)." F-166 says the same and points back to F-271. F-166, which owns the lineage of the texts, should hold it.
- **Evidence fails:** the kind is not stated (read in the paper's extract).

### F-273: reword

- **Settled.** R-538 and R-496 are `NEGATIVE-VERIFIED`. The paragraph cited as `overloading.tex:312-349` lies in section "Overloading Resolution", with the `revival-dispatch` callout. Cite the section and the callout, not "the chapter \"Overloading and Multiple Dispatch\"" and line numbers. P-48 holds "Under walk, which has no static types, dispatch takes the value's type", so the pointer "(P-48)" is apt. `rung-spec-overloading/decision-record.md` exists.
- **Rule:** a line number: "`Specification/basic/overloading.tex:312-349`".
- **Present meaning fails:** a state word: "does not yet run".
- **A row's cause is restated:** "because its dispatcher is not given the call's static type (R-538 ...)".

### F-285: reorganize

- **Settled, the false-today count.** "the twelve components that the distance checks beside `List`'s two imports" are the fourteen in `tools/distance/run.sh` (F-288 says fourteen). The base settled this. Write "the fourteen components that the distance checks".
- **Settled, claim 4 (cut, the map).** Its line numbers have drifted:
  - `BIG MIN[\ZZ32\]` is at `:4677` and `:4683`; the entry says `:4677` and `:4674`.
  - `SUM[\T\]` is at `:2813`, `:3201` and `:3206`; the entry says `:2813`, `:3192` and `:3197`.
  - `SUM[\ZZ32\]` is at `:4861`; the entry says `:4852` and `:4869`.

  The drift confirms the cut: the distance stage (claim 7) gates the claim.
- **Settled, claim 10 (R-1159, `NEGATIVE-VERIFIED`).** The row holds the cause, so the claim becomes a bare verdict.
- **Map against the rules.** F-220 does not fit F-285's opening (see F-220).
- Live citers: `sources.md:1318` and `:1334` and `regression/key.md:120` and `:127` cite F-285 for the library's written sites. They stay.
- **Opening fails:** two claims, a pointer, and the false-today count: "... in the twelve components that the distance checks beside `List`'s two imports (F-288); `__bigOperator2`'s fused arm casts its result to `O0`."
- **Consistency and ownership fail:** the fused arm's cast is F-85's claim 2 too (see F-85).
- **A row is restated:** "since `PureList`'s api declares none and the checker types it at `ZeroIndexed`'s (R-1159)".
- **Rule:** line numbers throughout: "(`Library/FortressLibrary.fss:4677`, `:4674`)", "(`Library/List.fss:151`)", "(`Library/FortressLibrary.fss:1678`)", "(`:2824`)", "`Library/PureList.fss:73`".

### F-300: reorganize (`remove F-300`)

- **Settled.** Every named file is in `Papers/Variance/`: both PDFs, `acmart.cls`, `ACM-Reference-Format.bst` and `paper.tex` with the files it reads. The README has the section "Permission and licence". No live file cites F-300; a finished review (`reviews/popl2019-rules-map.md:7`) keeps its citation. A worker who needs the paper reads `Papers/Variance/README.md`, which the rules map and INDEX lead to. No decision changes, so the entry is removed, as the map gives (where a paper's files lie, and their licences).
- **Ownership fails:** the entry is about where files lie and their licences, not about the tree's behaviour: "The type group's POPL 2019 paper, its technical report and the report's LaTeX sources are in `Papers/Variance/`."

### F-344: reword

- **Settled.** The claims hold (map: all found). Live citers are `regression/key.md`, in several places, and `PLAN.md:298`. They stay.
- **Opening fails:** two claims: "is read at its trait where walk infers a static argument, and walk's type text prints each of the four by its trait".
- **Rule:** a line number: "(`interpreter/evaluator/types/LanguageTypes.java:13-33`)". `plan.md` gives the entry as staying as it is, but these two failures rule out keep.

### F-364: reword

- **Settled.** `MicroGptFlat.fss:38` holds the unwritten sum (see F-59). R-1007 and R-1008 are `NEGATIVE-VERIFIED`, and R-1015 is `NEGATIVE-BOUNDED` (map §8: rows that no other entry names). They stay as verdicts. The consequence "so a program for both paths writes the argument there" changes a decision and stays.
- **Present meaning fails (state words):** "is still refused (R-1007)" and "now written so at".
- **Rule:** a line number: "`explorations/run-c4/src/MicroGptFlat.fss:38`".

### F-365: reorganize (split)

- **Settled, map §8.** `instantiatedReference` exists (`private def instantiatedReference` in `Functionals.scala`), and its refusal message ("... that receives it, and %s does not fix %s.") is there. `carriesOwnStaticParams` is in `TypeAnalyzer.scala`.
- **Settled, a moved citation.** `scala_src/typechecker/CoercionOracle.scala:292-293` no longer holds an arrow type's refusal: those lines are the head of `checkCoercion`. Cite the class and cut the lines.
- **Settled, claim 7, for F-65 (remains §1).** Its source is `rung-static-argument-inferred/SKEPTIC.md`, the same-name finding ("the memo of normalized arrow types was keyed by domain, range, effect and `io` without the static parameters (`normalizeArrowTypeMemo`)"). It is not the REPORT's "Step 2". Its test is `compiler_tests/GenericFunctionAsValueSameNameCompiled`, which serves claim 6 too, so the test is copied. The claim is kept in F-365 until export lands.
- **Settled, claim 8.** It is an evidence limit (no test compiles `rows(rmsn, x)`) and stays.
- **Ownership fails:** claim 7, the memo, is on another subject.
- **Present meaning fails (state words):** "Still refused or stopped:" and "Still accepted, and then dead at run time:".
- **Evidence fails:** the entry cites a moved thing: "`scala_src/typechecker/CoercionOracle.scala:292-293`".

### F-367: reword

- **Settled.** `interpreter/evaluator/values/OverloadedFunction.java:3067` no longer holds the overload set's type: the lines there are the end of a method and `argsMatchTypes`. The member is `OverloadedFunction.type()`, at the class's end (`rung-generic-function-value/REPORT.md` section 1, item 5). Cite the method. `Fcn.received`, `EvaluatorBase.instanceReceivedAt` and `FTypeGenericArrow.java` exist. R-1019 left at the base. R-1012, R-1018, R-1020 and R-1021 are `NEGATIVE-VERIFIED`; R-1021's class is design limit (walk), and the entry says it is walk's departure.
- **Evidence fails:** the entry cites a moved thing: "(`interpreter/evaluator/values/OverloadedFunction.java:3067`)".
- **Present meaning fails:** a state word: "Not built:".

## For the writer: terms a reader lacks (`concepts.md`)

lone type parameter (F-137, F-141); the open type, `OPEN` (F-143); clause form (F-228, F-285, F-364); F-bound (F-143, F-228, F-271); the distance and the distance stage (F-85, F-242, F-285); C4, the model program (F-59); witness `typecase` (F-59 defines it); ilk (F-344); the rung's skeptic (F-143 defines it).

## For the skill writer

- `.claude/skills/fortress-repo/references/sources.md:796`, `:802`, `:1309`, `:1318` and `:1334` cite F-59 for the checker's rule on an unwritten reduction argument, which is F-364's (with P-78 and F-285). This is the stale check of 2026-11-24.
