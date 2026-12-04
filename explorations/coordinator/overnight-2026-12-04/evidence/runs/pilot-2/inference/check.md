<!-- The checker's report on chunk "inference" of the FACTS re-sort, pilot run 2, 2026-12-04: fidelity of each rewritten entry against its sources, the cold reader's answers against the source meaning, the re-sort's coverage and rule classes, and what each entry's text adds. -->

# Check of chunk "inference" (facts, re-sort mode)

Read at `54cd5a759`. Sources: the old entries in `FACTS.md`, `plan.md`, `assessment.md`, `proposals.md`, `proposals.apply`, `splits/F-144/`, `proposals.rewrite`, `repoint.md`, `concepts.md`, `cold-read.md`; the rows that the entries name; the report sections, tests, library and Java/Scala code cited below, in bounded reads. Nothing was run.

## Verdicts

| Entry | Verdict |
|---|---|
| F-28 | pass |
| F-51 | fidelity settled false (evidence) and coverage: its test dropped |
| F-55 | pass (merged into F-73; claim 5 to F-78) |
| F-56 | pass (merged into F-87) |
| F-59 | wording: wrong report sections for the casts; "the model program" broader than the flat program |
| F-60 | fidelity settled false (evidence kind); wording (what the carrying is for) |
| F-73 | concept (`XXX` test of an intended refusal); wording ("three narrow cases" read as including the numeral tie) |
| F-78 | wording: R-559's scope narrowed to one route; concept (a worker's choice) |
| F-85 | rule: opening does not name the fused branch, and the rung's choice is unmarked; wording (`__bigOperator2` reached only by direct call; `OR(I0,O0)`) |
| F-87 | wording: the list of contexts now reads as complete; "So" stretched to method calls and operators |
| F-220 | pass (merged into F-228); minor rule: its section 6 pointer serves the removed claim |
| F-221 | concept (multifix declaration); wording (why the chain sentence matters) |
| F-242 | wording: the catch-all `distribute` and the team's explicit call read as present in the library |
| F-243 | concept (`CONTESTED` row: what a worker does) |
| F-285 | pass |
| F-344 | concept (ilk); wording ("told by its declaring component") |
| F-364 | pass (minor wording note) |
| F-365 | wording: the untyped binding's two outcomes |
| F-114 | wording (minor: "read in the examples, not run") |
| F-137 | concept (lone type parameter, already in `concepts.md`) |
| F-141 | wording (D5's "a static parameter" is another one); concept (status of a worker's choice) |
| F-143 | concept (rung, skeptic; `CONTESTED`) |
| F-144 | pass; its NEW1: wording (tautology; which program stops) |
| F-228 | wording: opening says "else at its bound"; R-717's verdict lost its condition; the `body(i: I)` sentence's point; concept (the coordinator's choice) |
| F-248 | pass (merged into F-242) |
| F-367 | wording: R-1018's case against the row lift; the overload set's type |
| F-173 | wording (minor: "also" dropped from the callouts) |
| F-271 | wording or concept: "the team's restart" |
| F-273 | wording: R-538's verdict lost its word "defect" |
| F-300 | pass (removed) |

The two settled fidelity failures, F-51 and F-60, add an evidence sentence that the sources contradict: each says that its claim was not run or not tested, where a gated test or a recorded measurement holds it. Each class rule failure is owed to the fix round.

## Entry by entry

### F-28: pass

- Fidelity. "A type form that the visitor has no case for stops walk with an internal error, "Missing visitor for"" is read in `MakeInferenceSpecific.defaultCase` (`bug(that, "Missing visitor for " ...)`), and `EvaluatorBase` runs the visitor on the declared return type, so "walk's visitor of the declared return type" holds. "Only the dimension types ... can be written as a return type" is `rung-walk-dispatch/REPORT.md` section 3, the R-157 bullet. "walk cannot evaluate a dimension type until dimensions are built (R-26)" is R-26's claim. The removed count (11 of 18) changes no decision.
- Comprehension. The reader got the meaning. He could not tell whether a dimension return type stops at "Missing visitor for" or earlier, at `EvalType` (R-26). No source settles the order, and no decision turns on it.

### F-51: fidelity settled false; coverage

- Fidelity. The new sentence "Inferred from that rule and the operators' declarations, not run." is false. `tests/InferCoercionRungK.fss` lines 59-67 assert exactly this claim under walk: `a + z`, `z + a`, `a - z`, `z - a`, `a MIN z`, `z MAX a` for an `Array[\RR64,ZZ32\]` `a` and a `ZZ32` `z`, and `m z`, `z m`, `m DOT z` for a `matrix[\RR64,2,2\]` `m`, each answering an `RR64`. The history says so (`FACTS-history.md`, F-51, 2026-10-13: "take a `ZZ32` scalar with an `RR64` container (`ProjectFortress/tests/InferCoercionRungK.fss:59-67`)"; 2026-10-22: "made the operators that InferCoercionRungK calls"). `proposals.md`'s ground ("the probe ran before R-388's fix and shows only the operators' shape") is true of the probe, but the test is the evidence.
- Coverage. Claim 4's test `InferCoercionRungK` serves claim 2 as well as claim 1's walk half. `proposals.md` sends it only to F-137 ("Claim 4: ... `InferCoercionRungK` F-137's"). By "Where a claim goes", a test that serves claims on both sides is copied. The kept line has no gate.
- Comprehension. The reader concluded "should run one before relying on it, since nothing measured it": the false sentence misled him. His two other questions are answered by the test: both orders for `+`, `-` and the juxtaposition, and `m DOT z` is the matrix's `DOT` with a scalar.
- Proposed wording: "- F-51 **Under walk, the library's array-scalar and matrix-scalar operators take a `ZZ32` scalar with `RR64` elements.** This holds for `+` and `-` with the scalar on either side, for `MIN` and `MAX`, and for a matrix's juxtaposition with the scalar on either side and its `DOT` with it. Walk converts the scalar, since the container fixes the type variable of the scalar's parameter (F-137). Gated by `tests/InferCoercionRungK.fss`. Detail: `reviews/numeric-hierarchy-integration-review/row388-container-probe.md`, the probe that first showed the refusal." Re-quote it in `proposals.md` as the words kept for chunk arrays.

### F-55: pass

Claims 1 and 2 stand in F-73 ("Walk also infers with coercion ... (F-137)"; the expected type "(F-78)"; the narrowest type; "It builds P-74 and P-49"). Claim 4 is F-137's verdict with R-510. Claim 5 stands in F-78 with F-296, which holds the bound `Any` for `fortress compile` "as walk does". Claim 3's removal changes no decision. The live citer `sources.md:795` is in `repoint.md`.

### F-56: pass

Its three claims stand in F-87, the `SJuxt` case named in place of `Operators.scala:88-90` (the case stands there today). Citer `regression/key.md:141` is in `repoint.md`.

### F-59: wording

- Fidelity, the report pointer. "Detail: `perf-probes/where-clauses/REPORT.md` A.4, B.0 and B.3 (the casts at the fallbacks)." Of these, B.3 is conditional extension (F-243's claim 5, the list comparisons) and B.0 the table of the narrow `where`-clause forms. The casts are in section A.2.3, "R-436: cast the fallback", which gives the edit, says that it clears both checker errors, and that under walk only runs that reach the fallback change. A.4 is the distance with all three edits. The writer carried F-243's whole detail list with claim 4. Cite A.2.3 (and A.4 if a measure is wanted).
- Fidelity, scope. "The model program's one clause-form sum, `∑[j <- 0#i] matCount(j)` in `matOffset` of `explorations/run-c4/src/MicroGptFlat.fss`, writes none." The old said "C4", the flat program. The skill's core defines the model program as both programs, and the APL program has a clause-form sum too, written: `matOffset(i: ZZ32): ZZ32 = SUM[\ZZ32\][j <- 0#i] matCount(j)` (`explorations/apl/mg/MicroGptApl.fss:59`). So "the model program's one clause-form sum" is broader than the source. Write "The flat program of the model has one clause-form sum, ... ; it writes none".
- The other changes hold: the fallback's text is in `additiveIdentity` and `multiplicativeIdentity`; R-436's claim is word for word "an empty or filtered `SUM` over an additive group that is not a number type ends in `CastError`"; F-131's claim 9 is placed by its own words; the Table 2 citation's removal changes no decision.
- Comprehension. The reader got the meaning. "filtered `SUM`" (why a filter reaches the identity) is R-436's and the library's: a filter joins `empty()` for each element it drops (`max-min-identities-judgement.md`, "The terms, once"). Optional: "which casts a numeral to the type, so that the compiled checker accepts the fallback".

### F-60: fidelity settled false; wording

- Fidelity. The new sentence "The carrying is argued by reading, not tested" says less than the source. `reviews/max-min-identities-judgement.md` section 1 argues it and then measures it on both paths: "Measured on walk (`MaxMinWalk.walk.txt` § 5) ...: `widen(0) + y = y` and `widen(1) y = y` ... On the compiled path ... (`MaxComp.comp.txt`): `s: ZZ64 = SUM[j <- 0#0] j` converts `ZZ32`'s zero into `ZZ64` at the typed binding, and `s + y = y`." No gated test holds it.
- The narrowing "into each type that they convert into" (from "every wider type") is sound: the claim is about what a coercion carries, and P-74 and P-75 limit which coercions exist. `proposals.md` states it as a change of meaning.
- Comprehension. The reader asked where a converted identity arises at all, since a reduction makes its identity at its own type. The judgement's own answer: at a typed binding, as `s: ZZ64 = SUM[j <- 0#0] j`, and its decision is that the coercions need no rule about identities.
- Proposed wording for the evidence and the point: "So the coercions need no rule about identities: where a sum's zero is converted, as at `s: ZZ64 = SUM[j <- 0#0] j`, it is the wider type's zero. ... The carrying follows from the arithmetic that a coercion keeps, and was measured once on each path in the judgement's probes; no gated test holds it."

### F-73: concept; wording

- Fidelity holds. F-51's checker half and F-55's claims 1 and 2 are in; claims 3 and 5 are quoted in `proposals.md` in the line's own words; `XXXInferSigmaTie` and `InferNumeralTie` assert "Ambiguous coercion" and the numeral reading (`XXXInferSigmaTie.test`: `compile_err_contains=Ambiguous coercion in call to function f`).
- Comprehension, "outside three narrow cases". The reader took the numeral tie for one of the three. `rung-inference-checker/REPORT.md` section 3.2, "The ambiguity check", gives three cases where the call keeps its sort's head (no counted coercion, one parameter type, no maximal candidate) and the numeral tie as a further, separate rule. Wording: "... is refused, "Ambiguous coercion", except in three narrow cases where the checker keeps the first candidate of its sort, and the tie of a numeral below". Re-quote claim 3 if it changes.
- Concept: an `XXX` compile test that asserts a refusal which the design asks for. The skill defines an `XXX` test only as a defect's expected failure (`tests-writing.md`, "`XXX` test"), so the reader asked whether "Ambiguous coercion" is a defect. Define, in `tests-writing.md` beside that definition, that in the compiled folders an `XXX` compile test with `compile_err_contains` also gates a refusal that the specification asks for. F-365's `XXXGenericFunctionAsValue*Compiled` and F-273's `XXXGenericInstanceUnfixed` meet the same reading.

### F-78: wording; concept

- Fidelity. "An argument of intersection type fixes a parameter at the whole intersection, not at one conjunct; gated by `compiler_tests/CoverageReturnInferred`. Such an instance dies as it loads (R-559)." The old said "The run time has no class for an intersection type, so such an instance dies as it loads": "such an instance" meant any instance at an intersection type. With the cause cut, it now means only the instance that an intersection argument gives. R-559 names four routes, among them "an unfixed parameter takes the meet of its bound and an unrelated expected trait" (`XXXInferBoundMeetsExpectedTrait.test`), which is this entry's own rule. The reader asked exactly this. Wording: "On the compiled path every instance at an intersection type dies as it loads, this one and the meet of a bound with the expected type among them (R-559)."
- The rest holds: F-55's claim 5 with F-296; the order read in the list `attempts`; R-541's reproducer `CoverageReturnInferred.test` (compile and link) gates the claim, and `XXXCoverageReturnInferred.test` the death.
- Concept: the status of "a worker's choice" (D4). The reader asked whether a worker may change it. See "Concepts" below.

### F-85: rule; wording

- Rule, the opening. F-85 takes F-285's claims 2 and 6, the fused arm's cast, and keeps its own claim 2, the same cast. Its new opening, "the generator, `Condition` and reduction declarations pass the compiled checker through forms that the library already uses", names neither `__bigOperator2`, its fused branch nor `cast`. A reader who searches for the fused arm's cast does not reach it; both old openings named it. Name the branch in the opening, as "... declarations, `__bigOperator2`'s fused branch among them, ...".
- Rule, a worker's choice unmarked. The map gives claim 1 the kind "choice" ("The rung's repairs ... are in forms the library already uses"). `rung-generator-slips/REPORT.md` section 5 gives each repair "with its precedent and the way not taken". The old said "the rung's repairs"; the new states the forms as a property. Mark it: "each form follows a precedent of the library, the generator-slips rung's choice (`compile-ladder/rung-generator-slips/REPORT.md` section 5)".
- Comprehension. (1) The reader found a conflict with `library.md`: "no desugaring calls the library's `__bigOperator2`". Both are true: `tests/GeneratorDeclarations.fss` and `NestedReductionFusion.fss` call `__bigOperator2[\...\](...)` directly with written static arguments. Wording: "which call `__bigOperator2` directly, since no desugaring does, and run its fused branch". (2) `OR(I0,O0)` is the checker's printed union, from its message "Function body has type OR(I0,O0), but declared return type is O0" (`rung-body-arguments/REPORT.md`). Wording: "So the checker does not type the branch's body as the union of `I0` and `O0` (`OR(I0,O0)` in its message)".
- Claim 5's removal holds: R-628 and R-629 are fixed, F-59, F-93 and the new entry hold the subjects, and F-250's pointer is in `repoint.md`.

### F-87: wording

- Fidelity. The old opening began "Besides the contexts that it already had, such as a typed declaration's right-hand side": the list was of added contexts, and "such as" said that others exist. The new opening lists the typed declaration's right-hand side as one context among the rest, so the list reads as complete. The reader asked whether an `if` with `else` gets no expected type. `rung-checker-contexts/REPORT.md` section 1 lists only what the rung added, and its section 10 leaves the `try`, `catch` and `atomic` contexts as a question. Wording: open with "... gives a call its expected type, for inferring its static arguments, in these contexts among others: ..." and keep "The specification lists every context".
- "So the checker keeps the expected type at a call written `f(x)`, ..., and at a method call and an operator." The old F-56 said "It keeps it at a method call and an operator too", with no "so". The new "So" derives the method call and the binary operator from the juxtaposition context, which the source does not. Split: "... at a call written `f(x)`, which the parser builds as a tight juxtaposition ... . It keeps it at a method call and an operator too."
- Minor: "gives its clause the type `()`" is the expected type `()` (the reader's reading).
- Claim 6's removal holds.

### F-220: pass

Claim 1 stands in F-228; claim 2 (the checker accepts the line) is removed, F-53 holding the counts. Minor rule: F-228's detail gains `rung-walk-elements/REPORT.md` section 6, which is the count and the distance, the evidence of the removed claim 2. The `body(i: I)` claim's evidence is section 1 (the problem statement and R-703).

### F-221: concept; wording

- Fidelity holds.
- Concept: a multifix declaration, an operator declared with three or more operands that a chain of that operator applies at once (`Specification/basic/operators/chained-multifix.tex`). F-87's "an operator repeated between three or more operands" leans on it too. Define it in the `fortress-repo` core, "Fortress as a language", in the juxtaposition and operators bullet.
- Comprehension. The reader could not tell why the chain sentence matters. `rung-argument-context/SKEPTIC.md` finding 5: an accepted program now runs another declaration, as the multifix rule asks ("If so, that definition is used"). Wording: "... runs that declaration, as the specification's multifix rule asks (`chained-multifix.tex`), not the binary one."

### F-242: wording

- Fidelity holds: F-248's claims 1, 2, 5 and 6 are in, with the probe's section 5; R-433's reproducer `tests/GeneratorDeclarations.fss` runs `SumReduction[\ZZ32\].distribute(MaxReduction[\ZZ32\])` and a fused `BIG MAX` over `SUM`.
- Comprehension. (1) "with the catch-all `distribute` at `Any` removed": the reader could not tell whether today's library lacks it. It does: `ActualReduction` now declares only `distribute[\K\](r: ActualReduction[\R,K\])`, answering `NoReductionPair[\K\]`; the base's `distribute(r: Any)` was the team's hack (`generic-distribute/REPORT.md`, `:83`). (2) "the team's explicit `r.distribute[\L1\](q)`": it is commented out in `Library/Generator2.fss`'s `distributes`, which calls `r.distribute(q)` (R-744's notes). Wording: "Under walk, the generic `distribute`, which replaced the library's catch-all `distribute(r: Any)`, keeps every fused answer: ...", and "The team's spelling `r.distribute[\L1\](q)`, left commented out in `Library/Generator2.fss`, would stop every fused pair under walk (R-744)."
- Optional, the opening: the generic `distribute` answers that no pair fuses; the two overloads answer the fused pairs. "runs through ... `ActualReduction`'s generic `distribute`" can be read as the generic doing the fusing.

### F-243: concept

- Fidelity holds: the kept line is R-799's claim, read in `Library/List.fsi:57-61` and `List.fss:89-90` (I read both). Claims 1, 2, 5, 6 and 7 are placed as `proposals.md` says; claim 4 is in F-59 (with the pointer fault noted there).
- Concept: a `CONTESTED` row. The reader could not tell what a worker does about the placement. The row template says only "unsettled; the notes say why", and R-799's notes say the curator's question is open (review-queue item 188). Define in `records.md`, beside the seven status words: a worker builds on neither reading of a `CONTESTED` row until the curator settles it. F-143's two contested rows meet the same gap.

### F-285: pass

Claims 2 and 6 go to F-85 (a departure that `proposals.md` states); claim 4's removal holds, and the live citers (`sources.md:1318`, `:1334`; `regression/key.md:120`, `:127`) cite F-285 for the library's written sites, which it keeps. "The fourteen components" is the base's settlement.

### F-344: concept; wording

- Fidelity holds.
- Concept: the ilk, walk's name for a value's own run-time object type, as against the type text it prints. Define it in `interpreter.md`. Listed in `concepts.md`.
- Wording: "Each is told by its declaring component" reads two ways. "Walk recognizes each of the four by the component that declares it (`LanguageTypes.java`) ..."

### F-364: pass

Minor, carried from the old text: "the model's one clause-form sum" and "the model's sum in `.../MicroGptFlat.fss`" mean the flat program's sum; the APL program writes its sum (see F-59). Optional: "the flat program's one clause-form sum".

### F-365: wording

- Fidelity holds; claim 7 is quoted for F-65 with its name `normalizeArrowTypeMemo` (`TypeAnalyzer.scala:653`) and its source, the skeptic's same-name finding, both read.
- Comprehension. The reader could not tell "the applied value of an untyped binding is refused with a message" from "an untyped binding never applied (R-1010)", nor which is refused and which stops. `rung-static-argument-inferred/REPORT.md`: "Applied through an untyped variable it is refused where the call would have no place for the static arguments ... Never applied, it still stops the well-formedness pass (R-1010)"; R-1010: "stops, 'F is not in the kind env'"; R-1009: "refuses". Wording: "A variable bound with no declared type to such a reference keeps its static parameters: where it is applied, the call is refused with a message (`XXXGenericFunctionAsValueUntypedCompiled`), and where it is never applied, the checker stops (R-1010). Refused: a reference to a name with several declarations of which one is generic (R-1009)."

### F-114: wording (minor)

- Fidelity. The correction of claim 4 is settled by reading: the five examples are nonempty clause forms over `ZZ32` (I read `OprDecl.Bracketing.fss`: `vector[\ZZ32, 2\]`), with no declared type that directs them, so F-228's join applies. Question 1 stays.
- Wording: "read in the examples, not run" was read as "the 130 do not run". "This is read in the five examples' source; no run traced their instance."

### F-137: concept

Fidelity holds: F-51's walk half is in; "walk's deliberate departure under P-59 (R-509)" stands on R-509's class `deliberate (walk)` and P-59 ("The curator accepts this as the interpreter's limit"). Concept: "lone type parameter", in `concepts.md`. The reader resolved it correctly.

### F-141: wording; concept

- Fidelity holds: claims 6 and 7 are in F-228 with the coordinator's choice; claim 14 is in R-589's notes in words.
- Wording: "Second, a lone one whose bound mentions a static parameter". The reader could not tell another from itself (itself is F-143's case). The decision record, D5: "for a bound that mentions another static parameter". Write "another static parameter".
- Concept: the status of a worker's choice (D3, D5). See "Concepts".

### F-143: concept

Fidelity holds; the departure from the map's merge is argued by the rule and stated. The site of the cast leaves the entry, and question 3 stays. Concepts: rung and skeptic (in `concepts.md`); `CONTESTED` (see F-243). Note for `repoint.md`: `sources.md:1311` cites F-143 for the call `pick((1, 2))`, which now stands only in R-663; that line names R-663 too, so no repoint is needed.

### F-144 and NEW1: pass; NEW1 wording

- F-144 holds. "since walk's check of an inherited abstract method skips generic objects (R-665)" settles the stale check from R-665's own claim and serves as the pointer's few words.
- NEW1. "A static argument that names the lifted type, as in `generate[\Maybe[\R\]\](...)`, is `Maybe[\R\]`" reads as a tautology, and "the program stops" names no program. `rung-reduction-types/REPORT.md` section 6: `HeapShakedown.fss` stopped at its call `generate` with 'generate param 1 (r:Reduction[\AnyMaybe\]) got arg TestReduction'. Wording: "A program that names the lifted type as a static argument writes `Maybe[\R\]`, as in `generate[\Maybe[\R\]\](...)`; written `AnyMaybe`, the non-generic trait that `Maybe` extends, that call stops under walk."

### F-228: wording; concept

- Wording, the opening. "... by a declared type, else by the join of its elements' run-time types, else at its bound." The body: "an F-bounded one stays open (F-143)". The reader found the entry contradicting itself. The old opening carried the limit; the rule removes the limit from the opening, but the opening must not then state the plain-bounded case as the rule. Cut "else at its bound": the body's fallback sentence holds both cases.
- Fidelity, R-717. "a comprehension that no declared type reaches is built at its elements' join (R-717)". With the example cut, the verdict states F-228's own rule, and the reader saw a defect and a rule at once. R-717's claim is a comprehension "inside another clause form whose instance a declared type fixes", built at its own elements' join, "which the outer's element type refuses". Wording: "a comprehension inside another clause form that a declared type instantiates is built at its own elements' join, which the outer instance can refuse (R-717)".
- Comprehension, `body(i: I): L`. The reader could not tell what the sentence changes. `rung-walk-elements/REPORT.md` section 1: walk refused the typed `body(i: I)` while it kept a plain-bounded parameter at `BottomType` (R-703, fixed). Wording: "The library declares `__bigOperator`'s local function `body(i: I): L` (`Library/FortressLibrary.fss`); walk runs it only because the big operator is so instantiated, not at `BottomType`." Its detail is section 1, not section 6 (see F-220).
- Concept: "the coordinator's choice". See "Concepts".

### F-248: pass

Claim 3 is false today (R-21 `FIXED`; `NestedReductionFusion.fss` asserts 11), and claim 4 is F-253's, which states it with that test. The live citers are in `repoint.md`.

### F-367: wording

- Fidelity. "An overloaded name keeps its whole overload set as a value, with its generic overloads" dropped "its type as a value holds its generic overloads", which is why `pick(twice)` runs the arrow `pick`, and which the cited `OverloadedFunction.type()` gives. Restore "and its type holds its generic overloads".
- Comprehension. The reader could not tell R-1018's case from the row lift that runs. R-1018: `appT[\T\](f: T -> T, x: T)` with `T` fixed by `x`'s run-time type, `__DefaultVector[\RR64,3\]`; the row lift fixes `rows`'s size `c` inside `Matrix[\RR64,r,c\]` (`rung-generic-function-value/REPORT.md`, `:80`). Wording: "Where another argument fixes the callee's type parameter as its whole type, walk fixes it at that value's run-time object type, and the function is refused (R-1018); a size fixed inside the other argument's type, as in the row lift, is not."
- The reader's conflict with `interpreter.md` is the skill's: R-1019 is `FIXED`, gated by `GenericFunctionTopLevelVariableWalk.fss`. `concepts.md` lists it for the skill writer.

### F-173: wording (minor)

The old said the callouts "also give walk's departures". The callout that opens "The compiled type checker instantiates a type parameter" (`inference.tex:445`) gives the compiled checker's rule first, then walk's. The reader asked exactly this. Restore "also".

### F-271: wording or concept

Fidelity holds; the scope of claim 3 is stated as the extract gives it. The reader did not know "the team's restart". F-166: "The restart, `Documentation/Specification/`, was never adopted." Wording: "the team's unfinished restart of the specification, `Documentation/Specification/` (F-166)". Or define it in the short orientation.

### F-273: wording

"The compiled path does so too (R-538, the expected failure `compiler_tests/XXXGenericInstanceUnfixed`)." With the cause cut, nothing says that this is a defect, and the reader asked whether it is an accepted departure like walk's. R-538 is an implementation gap (codegen), and its program dies. Wording: "The compiled path does so too, an open defect (R-538, ...)".

### F-300: pass

The removal passes the test: a worker who must decide whether to quote or redistribute the paper reads `Papers/Variance/README.md`, "Permission and licence", beside the files. No skill, test, tool, PLAN, review-queue or POSITIONS line cites F-300.

## Coverage

Every claim of `plan.md` stands where `proposals.md` says, with these exceptions:

- F-51 claim 4: `InferCoercionRungK` serves claim 2, which F-51 keeps, and is not copied there (see F-51).
- F-243 claim 4: the casts are in F-59, but with the where-clauses probe's sections A.4, B.0 and B.3, of which B.0 and B.3 do not hold them (see F-59).

Each removal, with the decision looked for, checked:

- F-28 claim 3's count, F-51 claim 3, F-55 claim 3, F-87 claim 6, F-220 claim 2, F-242 claim 7, F-243 claims 1, 6 and 7, F-285 claim 4, F-85 claim 5, F-141 claim 14 (now R-589's notes), F-59's Table 2 citation: none changes a decision, and none is cited by a live file that `repoint.md` does not list.
- F-248 claim 3: false today (R-21 `FIXED`). Claim 4: F-253 holds it.
- F-300: see above.
- The F-131 claims 9 and 10 (the giver): in F-59 in their own words; F-131 keeps them until this chunk lands, as `repoint.md` says.

## Rule

- F-85: the opening does not name the moved claim, the fused branch's cast; the rung's choice is stated as a property (see F-85).
- F-228's added detail section 6 serves no claim that F-228 holds (see F-220). Minor.
- The openings otherwise meet "The shape of an entry". F-87's opening is a list of 380 characters, one claim; with "among others" it stays one claim.
- No line number, no state word ("Still", "now", "yet", "Not built" are cut; the three "still" left in F-242, F-344 and F-364 are contrasts, not state), no entry outside the chunk written.
- `proposals.rewrite`: nine rows, each with every `F-N` and `P-N` cut and its claim, status and class kept; the longest is R-589, 1,191 bytes; the longest notes cell, R-589's, 689 bytes. The substance put in words reads right: R-589's "The repair is the curator's"; R-592's "a deliberate departure from the bound rule, the walk-instance rung's default D3"; R-1175's "the decided instance rule as built". R-825's site disagrees with the old F-143; the row keeps its sentence with question 3, as the rules ask.
- The rows of the ledger that name an entry of this chunk are exactly these nine.

## What the text adds

Old and new length in characters (the whole line; the opening in brackets):

| Entry | Old | New |
|---|---|---|
| F-28 | 411 (65) | 619 (65) |
| F-51 | 621 (128) | 511 (109), kept for chunk arrays |
| F-55 | 954 (167) | merged |
| F-56 | 584 (201) | merged |
| F-59 | 1,582 (178) | 1,450 (135) |
| F-60 | 697 (140) | 800 (112) |
| F-73 | 1,448 (272) | 1,902 (76) |
| F-78 | 1,256 (203) | 1,277 (120) |
| F-85 | 1,347 (271) | 996 (154) |
| F-87 | 1,228 (466) | 1,645 (380) |
| F-220 | 493 (162) | merged |
| F-221 | 858 (175) | 903 (175) |
| F-242 | 1,054 (326) | 1,435 (138) |
| F-243 | 1,155 (207) | 306 (174), kept for chunk comprises |
| F-285 | 1,918 (296) | 1,171 (207) |
| F-344 | 850 (163) | 883 (113) |
| F-364 | 2,094 (225) | 2,070 (171) |
| F-365 | 2,413 (152) | 2,592 (152) |
| F-114 | 532 (119) | 588 (119) |
| F-137 | 1,451 (161) | 1,444 (159) |
| F-141 | 2,270 (178) | 1,922 (83) |
| F-143 | 1,845 (103) | 1,196 (119) |
| F-144 | 1,410 (160) | 1,226 (110) |
| NEW1 | — | 552 (158) |
| F-228 | 2,321 (233) | 2,326 (208) |
| F-248 | 741 (218) | merged |
| F-367 | 2,041 (98) | 1,976 (98) |
| F-173 | 1,714 (165) | 1,956 (165) |
| F-271 | 734 (163) | 688 (156) |
| F-273 | 1,320 (165) | 1,267 (165) |
| F-300 | 865 (112) | removed |
| Total | 30 entries, 38,207 (5,672) | 26 lines, 33,701 (3,821) |

Over 600 characters: 26 of 30 old, 22 of 26 new.

The sentences that the new text adds, each with its reason and the test:

- F-28: "A type form that the visitor has no case for stops walk with an internal error, "Missing visitor for"": a worker who meets the message finds the entry. Keeps. "walk cannot evaluate a dimension type until dimensions are built (R-26)": settles the claim with no row. Keeps. "the missing cases read in the code": evidence kind. Keeps.
- F-51: "Inferred from that rule and the operators' declarations, not run": false (see F-51). It changes a decision the wrong way.
- F-59: the fallback's text and "So under walk ... ends in `CastError` (R-436)": claims that came in (F-243's claim 4, F-131's claim 10); a worker who sums a user group takes R-436's workaround. Keeps. F-131's claim 9: came in. Keeps.
- F-60: "so a converted zero is the wider type's zero ...": a reader's question. Keeps. "argued by reading, not tested": false (see F-60).
- F-73: "The call's expected type takes part too (F-78)" and "Walk also infers ... (F-137)": F-55's claim 1. Keep. The `Box` sentence: F-51's checker half. Keeps. `InferNumeralTie`, `XXXInferSigmaTie`: claim 5's and claim 3's evidence. Keep.
- F-78: the bound `Any` (F-55's claim 5) and `CoverageReturnInferred` (R-541's reproducer, now the claim's gate). Keep.
- F-85: the device, as `__builtinFactory1`'s arm uses it: F-285's claim 6. Keeps.
- F-87: F-56's sentences. Keep.
- F-221: the pointer's few words, "follows the rule for a reduction that writes no static argument". Keeps.
- F-242: F-248's sentences and the gates. Keep.
- F-243: "P-151 moves them into `List`, so the placement is contested (R-799)" and "Read in ...": the contested status that the kept claim needs, and the evidence. Keep.
- F-365: the memo's name, test and source: the route and evidence that a receiver needs. Keep.
- F-137: "As in the compiled checker (F-73), ..." (F-51's walk half) and "walk's deliberate departure under P-59": the mark of a choice. Keep.
- F-141: "workers' choices" and "A clause form ... follows its own rule (F-228)": a mark, and a condition without which a reader applies the bound rule to a reduction. Keep.
- F-228: the coordinator's choice and F-220's path. Keep. The detail's section 6: serves no kept claim.
- F-173: "observed by ... report section 5": the evidence for "at `ZZ`". Keeps.
- F-271: "Read in the paper's extract": evidence kind. Keeps.
- NEW1: "Read in `Library/FortressLibrary.fss`": evidence kind. Keeps.

## Concepts the reader lacked

Already in `concepts.md`: clause form, F-bound, lone type parameter, the open type, the distance, fusion, ilk, rung and skeptic, the coordinator. Missing there, and needed by several entries:

- **"It builds P-N"**: the entry's behaviour carries out the curator's decision P-N. Used by most entries of the chunk. Define it in `records.md` (the `fortress-repo` core's record part), with the entry's other marks.
- **A worker's choice, the coordinator's choice, a `deliberate` row**: a choice made at a default by a worker or the coordinator, not the curator's; the reader asked whether he may change one (F-78's D4, F-141's D3 and D5, F-228). Define in `records.md` what a worker does with one: keep it, and report a change as a decision. The coordinator skill holds the rule; the worker's skill does not.
- **A `CONTESTED` row**: see F-243. In `records.md`.
- **An `XXX` compile test of an intended refusal**: see F-73. In `tests-writing.md`.
- **A multifix declaration**: see F-221. In the core, "Fortress as a language".
- **Plain-bounded**: a bound that does not mention the parameter. Define beside F-bound.
- **A site of the distance**: one error location in the distance stage's table. Define beside the distance stage.

Corrections to `concepts.md`: "the distance stage" is already defined in `compiler.md` ("distance stage"), and "the model program" and microGPT's quick checks in the core's glossary. `concepts.md`'s definition of the model program as `MicroGptFlat.fss` alone is narrower than the core's, which names both programs; the entries should say "the flat program" where they mean it (F-59, F-364).
