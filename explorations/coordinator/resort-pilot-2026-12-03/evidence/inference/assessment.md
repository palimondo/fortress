<!-- The assessment of the re-sort pilot's chunk "inference" (30 entries of FACTS): the six checks of each entry, its disposition, and the answer to each item that plan.md, remains.md, the map's section 8 and the checks of 2026-11-24 raise for it; written before any rewrite, for the writer of the clarity workflow's re-sort mode. -->

# Assessment of the chunk "inference"

Base: `main` at the run's launch (`5efc43139`). Rubric: `explorations/reviews/revival-record-synthesis.md`, "For Claude: assess all FACTS, rewrite only failing entries"; `.claude/skills/coordinator/references/record.md`, "What an entry is"; and, since the folder holds `plan.md`, `tools/record-clarity/resort.md`, "The assessor's part". Every answer below comes from a bounded read of the record, the ledger, the code, a test or a report. Nothing was run.

Marks: P pass, F fail, U unresolved. Scope, present meaning, evidence, comprehension, ownership, consistency, in that order.

## Summary

| Entry | Map | Sc | PM | Ev | Co | Ow | Cn | Disposition |
|---|---|---|---|---|---|---|---|---|
| F-28 | rewritten | P | P | P | P | P | P | reword (rules: a closed row's number, a defect with no row) |
| F-51 | merged into F-73 | P | P | P | P | F | P | reorganize |
| F-55 | merged into F-73 | P | P | P | P | F | P | reorganize |
| F-56 | merged into F-87 | P | P | P | P | F | P | reorganize |
| F-59 | rewritten | F | P | P | P | F | P | reorganize |
| F-60 | stays | F | P | P | P | P | P | reword (opening) |
| F-73 | split | P | P | F | F | F | P | reorganize |
| F-78 | rewritten | P | P | F | P | P | P | reword |
| F-85 | rewritten | P | F | P | F | F | P | reorganize |
| F-87 | rewritten | P | F | P | P | F | P | reorganize |
| F-220 | merged into F-285 | P | P | P | P | F | P | reorganize |
| F-221 | rewritten | P | F | P | P | P | P | reword |
| F-242 | rewritten | F | P | P | P | F | P | reorganize |
| F-243 | merged into F-242 | P | F | P | F | F | P | reorganize |
| F-285 | rewritten | P | P | P | F | F | P | reorganize |
| F-344 | stays | P | P | P | P | P | P | reword (rules: a line number, two claims in the opening) |
| F-364 | rewritten | P | F | P | P | P | P | reword |
| F-365 | split | P | F | F | P | F | P | reorganize |
| F-114 | rewritten | P | P | P | P | P | F | reword |
| F-137 | rewritten | P | P | U | P | P | P | investigate |
| F-141 | split | P | F | P | P | F | P | reorganize |
| F-143 | merged into F-141 | P | P | P | P | F | F | reorganize |
| F-144 | split | P | P | P | P | F | P | reorganize |
| F-228 | rewritten | P | F | P | P | F | P | reorganize |
| F-248 | merged into F-242 | P | F | P | F | F | F | reorganize |
| F-367 | rewritten | P | F | P | P | P | P | reword |
| F-173 | rewritten | P | P | P | P | P | P | reword (rules: line numbers) |
| F-271 | stays | F | P | P | P | P | P | reword (opening) |
| F-273 | rewritten | P | P | P | P | P | P | reword (rules: a line number) |
| F-300 | not about the tree | P | P | P | P | F | P | reorganize (remove) |

Counts: keep 0, reword 11, reorganize 18, investigate 1. No entry of the chunk meets "The assessor's part" for `keep`: the three that the map keeps as they are (F-60, F-271, F-344) each break a rule of the entry's shape (an opening with a limit or a second claim, or a line number).

## The entries to rewrite

All 30, in the chunk's order: F-28, F-51, F-55, F-56, F-59, F-60, F-73, F-78, F-85, F-87, F-220, F-221, F-242, F-243, F-285, F-344, F-364, F-365, F-114, F-137, F-141, F-143, F-144, F-228, F-248, F-367, F-173, F-271, F-273, F-300. Then the receivers: F-408, F-342, F-65.

## Each entry

### F-28 · reword
- Scope P: the opening and the body agree on walk and on the return type `Any`.
- Present meaning P: the current property is plain.
- Evidence P: `tests/GenericReturningAny.fss` exists; `interpreter/evaluator/MakeInferenceSpecific.java` has seven visitor cases (`TraitType`, `AnyType`, `VarType`, `ArrayType`, `ArrowType`, `MatrixType`, `TupleType`), the rest falling to "Missing visitor for".
- Comprehension P.
- Ownership P.
- Consistency P.
- Rules: a closed row's number stays: "(R-157, fixed)". The row's reproducer is the entry's own test, so the number is not needed as evidence; cut it, keep the property.
- Settled (remains, section 3, claim 3, "no row named"): the cases without a visitor matter only for the dimension forms, and dimensions and units are not built: R-26, "walk cannot evaluate a dimension type". The specification asks for dimensions, so this is a defect, and R-26 already holds it. No new row. The writer cuts claim 3, or keeps it as a pointer to R-26 in a few words; the count "11 of the syntax tree's 18" changes nothing for a worker.

### F-51 · reorganize (merged into F-73, as the map says)
- Scope P: "on both paths" holds; R-388 is FIXED for both halves (its notes name each commit).
- Present meaning P. Evidence P: `tests/InferCoercionRungK.fss` (walk) and `compiler_tests/InferCoercionShapes` exist. Comprehension P. Consistency P.
- Ownership F: one case of the rule that F-73 and F-137 state: "F-73 and F-137 give each path's rule."
- Rules: "(R-388, fixed)": cut the number, keep the property.
- For the writer: the map sends every claim to F-73, the checker's entry. Claim 1 holds walk's half, and claim 2 is walk's alone ("So under walk the library's array-scalar `+`, ..."). By the rule "A sentence that is a claim on the other path's own subject moves", walk's half belongs to walk's static-argument inference (F-137, or F-141 its owner). Either keep claim 1 as a both-paths sentence in F-73 with a pointer to F-137 for walk, or put walk's half and claim 2 in F-137; say which in `proposals.md`. The library's scalar extension itself is F-119's subject, not F-151's as the map gives.

### F-55 · reorganize (merged into F-73)
- Scope P. Present meaning P. Evidence P (both tests exist). Comprehension P. Consistency P: claim 5, "a parameter that nothing fixes takes `Any`", agrees with P-48 ("`Any` if it has none"), F-78 and F-141.
- Ownership F: it repeats F-73, F-137 and F-87: "F-73 gives the checker's rule and F-137 walk's; F-87 lists where the checker has an expected type."
- Rules: claim 4 restates R-510's example and message: "`a: BoxK[\ZZ64\] = wrapK(3)` infers `T` from `3` as `ZZ32` and is refused, since no coercion converts a `BoxK[\ZZ32\]` (R-510)".
- For the writer: the map moves claim 4 to F-73, but it is walk's subject, and F-137 already holds its verdict ("a static argument that only the call's result mentions, at a typed binding (R-510)"). Cut it as a repeat; the history keeps it. R-510's notes name F-55 and F-228: cut both numbers from the row (below, "Rows that name an entry of the chunk").

### F-56 · reorganize (merged into F-87)
- Scope P. Present meaning P. Comprehension P. Consistency P.
- Evidence P: the tight-juxtaposition rewrite is in `scala_src/typechecker/impls/Operators.scala`, `case SJuxt(info, multi, infix, front::rest, true, true)`; it sits at lines 89-91 today, not 88-90.
- Ownership F: one context of F-87's list.
- Rules: a line number: "`scala_src/typechecker/impls/Operators.scala:88-90`". Name the file and the `SJuxt` case.

### F-59 · reorganize (rewritten, receives F-144 claims 1 and 4)
- Scope F: the opening holds a second claim on another subject: "and the compiled checker takes an unwritten one from the reduction's expected type, else from the type of its body." The checker's inference is F-364's rule (and F-87's subject).
- Present meaning P: the detail pointer's "measured before P-48 and before the checker inferred an unwritten argument (F-364)" bounds the report's table to its day.
- Evidence P: the three tests exist; C4's one clause-form sum is `matOffset(i: ZZ32): ZZ32 = ∑[j <- 0#i] matCount(j)` (`explorations/run-c4/src/MicroGptFlat.fss`), a top-level function declared `ZZ32`, as claim 5 says.
- Comprehension P.
- Ownership F: claims 2 to 4 restate F-364, F-221 and F-228: "the compiled checker then writes it as the reduction's expected type, else as the type of its body (F-364). A plain-bounded big operator takes its bound ... (F-221). Walk instantiates the big operator at its value's declared type, ... (F-228, F-143)". Keep them, if at all, as one sentence of pointers that F-59's own claim (the identity comes from the static argument, so it matters which static argument each path takes) needs.
- Consistency P: claims 2 to 4 agree with F-364, F-221 and F-228.
- Settled (the check of 2026-11-24, "Table 2 cites a thing that is gone"): "Table 2. Option A on the checker" is a bold line inside section 5 of `reviews/sum-replacement-judgement.md` (its line 291), not a heading. The cited text exists; cite "section 5" and name the table in words.
- From F-144: claims 1 and 4 come here (below, F-144).
- For the writer: the cast at the identity functions' fallbacks (`additiveIdentity`'s `else => cast[\T\](0)` and `multiplicativeIdentity`'s `else => cast[\T\](1)`, in `Library/FortressLibrary.fss`) is on F-59's subject. F-243's claim 4 states it, and F-250 points to F-85 for it, while F-85 points back to F-250. No entry states it as its own claim. The map moves F-243's claim 4 to F-242 (the fusion pairs); F-59 is its subject's owner. The giver F-131's claim 10 (an empty `SUM` over a group that is not a number dies, R-436) is the same fallback's consequence under walk; the map sends it to F-228.

### F-60 · reword (the map keeps it as it is)
- Scope F: "carry a sum's zero and a product's one into every wider type by themselves". A coercion carries the identity only where it exists: no coercion takes a `ZZ64` into `RR64` (written out, P-74), `NN32` does not yet convert into `RR64` (P-75), and the compiler's prelude has no `NN32` into `ZZ64` (R-442). Say "into each type that it converts into".
- Present meaning P: "an empty `BIG MAX` raised under walk when measured" is bounded to its measurement.
- Evidence P: `tests/simpleSum.fss` asserts `EmptyReduction` for an empty `BIG MIN` (its lines 57-59); `reviews/flattening-questions-ways.md`, "Question 1", section 2, and `reviews/max-min-identities-judgement.md` sections 1 and 2 exist.
- Comprehension P. Ownership P. Consistency P: P-78 cites F-60 for exactly the maximum's half.
- Rules: the opening holds a limit: "but not a maximum's identity". P-78 rests on that half, so it must stay as the body's first limit.

### F-73 · reorganize (split: claim 3 to F-408, claim 5 to F-342)
- Scope P. Present meaning P. Consistency P (agrees with F-342, F-78, F-408).
- Evidence F: claim 5, the numeral tie, names no test. `compiler_tests/InferNumeralTie` gates it (`rung-inference-checker/REPORT.md`, section 10.1, item 2.3). Claim 3's refusal is gated by `XXXInferAmbiguousCoercion`, as the entry says.
- Comprehension F: "outside three narrow cases (the report's section 3.2)": the reader cannot tell the cases. They are, by section 3.2: none of the tied candidates has a counted coercion; they all have one parameter type; no candidate is maximal. This text goes with claim 3 to F-408.
- Ownership F: claims 3 and 5 are on other subjects (the plan's receivers).
- Rules: claim 7 restates R-506's notes: "where a lone parameter that numerals alone fix counts one choice". Cut to the verdict.
- Settled (remains, section 1, what goes with each part): claim 3 takes `XXXInferAmbiguousCoercion` and a copy of the report pointer (section 3.2). Claim 5 takes `compiler_tests/InferNumeralTie` and a copy of section 3.2. F-73 keeps `NatLitArgChecker`, `CoercionGenericFnCompiledRungC` and `InferCoercionShapes`.

### F-78 · reword
- Scope P. Present meaning P. Comprehension P. Ownership P: R-559 is the run time's defect, kept as the condition on the claim of claim 5 (the map's role "condition"). Consistency P: agrees with P-48, P-49 and F-173.
- Evidence F: "`scala_src/typechecker/impls/Functionals.scala:962-966`" no longer holds the order. Settled (the check of 2026-11-24): the order is the list `attempts` in `Functionals.scala` (without the context: by subtyping, then with it by subtyping, with it by coercion, without it by coercion); `rung-instance-bound/decision-record.md`, D4, gives it with its reason. Cite `attempts`, no line.
- Rules: "(R-541)" is FIXED; cut its number, keep the property. The worker's choice is marked as one ("an agent's choice, the instance-bound rung's ... D4"); no ledger row holds it as `deliberate`.

### F-85 · reorganize (rewritten; claim 5 cut)
- Scope P.
- Present meaning F: "the rung's repairs" and "The sites that the rung left were cleared by other work" ask the reader to rebuild a batch.
- Evidence P: both tests exist; the fused arm's `cast[\O0\]` is at `Library/FortressLibrary.fss:1678` today.
- Comprehension F: "the rung's repairs of the generator, condition, reduction and nested-generator declarations that the compiled checker refused are in forms that the library already uses": which repairs, and what that means for a worker, is not said. It is a worker's choice (precedent forms), to be marked as one if kept.
- Ownership F: claim 5 is history ("The sites that the rung left were cleared by other work: F-250 holds ..., F-93 ..., and F-144 ..."), and claim 2 is also F-285's claim 2 ("`__bigOperator2`'s fused arm casts its result to `O0`"), on the same subject.
- Consistency P: F-85 and F-285 agree on the cast.
- Rules: the opening holds two sentences, two claims. "(R-632)" is FIXED: cut the number, keep the cast. A line number: "`Library/FortressLibrary.fss:1678`".
- For the writer: state the fused arm's cast once, in F-85 or in F-285, with a pointer from the other only if its claim needs it.

### F-87 · reorganize (rewritten, receives F-56)
- Scope P. Evidence P. Comprehension P. Consistency P (agrees with F-221, P-50, P-51).
- Present meaning F: "Besides the contexts that it already had, such as a typed declaration's right-hand side": the list is relative to an earlier state. With F-56's call forms, the entry can list every context.
- Ownership F: claim 6 points to entries that its claim does not need: "F-226 gives how it renames an inherited method's static parameters at a call, and F-70 where it checks a written static argument against its bound." Cut.
- Settled (the check of 2026-11-24, "The expected type" is no heading): in `Specification/basic/inference.tex`, "The expected type." is a run-in paragraph (`\emph{The expected type.}`) of the section "The Static Arguments of a Call", and it lists the contexts. The cited text exists; cite the section and name the paragraph.

### F-220 · reorganize (merged into F-285; claim 2 cut)
- Scope P. Present meaning P. Evidence P: `body(i: I): L = r.lift((o.body)(i))` is in `__bigOperator` (`Library/FortressLibrary.fss`, line 1519 today). Comprehension P. Consistency P.
- Ownership F: a copied gate value ("The distance stage and the checker count find no error at the line (F-53)") and pointers; claim 1 is also F-228's claim 6 ("the library types `__bigOperator`'s local function `body(i: I)` at the element type `I`"). Keep the line's claim once.

### F-221 · reword
- Scope P. Evidence P: `InferCallArgument*` (seven files) and `InferBigOperatorExpectedType` exist. Comprehension P. Ownership P: claim 3 is the retry's consequence for a reduction, its role evidence-like; claim 5 (R-705) limits the claim to the checker. Consistency P (agrees with P-51, F-87, F-364).
- Present meaning F: a state word: "A chain `a OPLUS b OPLUS c` that only the retry makes acceptable to a multifix declaration now runs it".
- R-705 is a bare verdict.

### F-242 · reorganize (rewritten, receives F-243 and F-248)
- Scope F: the opening holds three claims: no site of the distance, the `where` conditions clear four bounds, the generic `distribute` clears two errors.
- Present meaning P. Comprehension P. Consistency P: P-151 cites F-242 for "as the team wrote it, it only moves them"; claim 5 must stay.
- Evidence P: the distance stage gates "no site" (the distance is 0 at the last gate, F-53); `tests/GeneratorDeclarations.fss` (R-433's reproducer) and `tests/NestedReductionFusion.fss` run the fusion. The entry names reports only; name the tests.
- Ownership F: history: "R-433, fixed; F-250 gives the landing and its test."

### F-243 · reorganize (merged into F-242; claims 1 and 6 cut)
- Scope P. Evidence P (R-436's cause is the fallback's cast, so the citation is apt; R-634 is FIXED).
- Present meaning F: "13 of the distance's 49 at the gates of climb batches 15b and 16, are all cleared".
- Comprehension F: the entry is a breakdown of a past count; the reader must know the batches to read it.
- Ownership F: history and a counterfactual ("By the probe, library edits with no new language would also have cleared 12").
- Consistency P: "none moved into `List`" disagrees with P-151's text, and that is known: R-799 (CONTESTED) and review-queue item 188 hold it.
- Settled (remains, section 5, "the library: AnyList and List", claims 3 and 5): claim 5 is F-255's (conditional extension, with `ZeroIndexed[\E\]` and the element-wise `=` outside the condition); cut it here as a repeat. Claim 3's first half (the live `comprises ... where [\E\]` clause clears `AnyList`'s sites) is F-251's. Its second half, "with its bodies respelled within `AnyList` and none moved into `List`", is a worker's choice against P-151's text that review-queue item 188 names by "FACTS F-243"; R-799 holds it as a row. No entry outside F-243 states the choice. Either a new entry on "the library: AnyList and List" takes it, marked as a worker's choice with R-799, or the writer proposes F-251 for it (outside the chunk, not a plan receiver). The queue item's "Home: ... FACTS F-243" is repointed to whichever takes it.
- For the writer: claim 4, the fallbacks' cast, is F-59's subject (above).

### F-285 · reorganize (rewritten, receives F-220; claim 4 cut)
- Scope P. Present meaning P. Evidence P: the tests exist; R-1159 holds claim 10's compiled half.
- Comprehension F: the site list buries the claim: "`BIG MIN[\ZZ32\]` in `String`'s `upto` and `beyond` (`Library/FortressLibrary.fss:4677`, `:4674`), ... `SUM[\T\]` at `Library/FortressLibrary.fss:2813`, `:3192`, `:3197`, `SUM[\ZZ32\]` at `:4852`, `:4869`". The cited lines have drifted (`upto` and `beyond` are at 4677 and 4683 today).
- Ownership F: the site list (map: cut); the fused arm's cast is also F-85's claim.
- Consistency P. Settled (the check of 2026-11-24, "twelve components" false): "the twelve components that the distance checks beside `List`'s two imports" are the fourteen of `tools/distance/run.sh`, as F-53 and F-288 say. It holds at the base.
- Rules: line numbers throughout; claim 10 restates R-1159's cause ("since `PureList`'s api declares none and the checker types it at `ZeroIndexed`'s"): cut to the verdict.

### F-344 · reword (the map keeps it as it is)
- Scope P: "A number needs no such reading" holds; its list of five objects is F-379's, and F-379 adds that `NN32` and `RR32` were objects already. Say "the seven number types that are objects", or keep F-379's five with that pointer.
- Present meaning P. Evidence P (the scout found every name). Comprehension P. Ownership P. Consistency P.
- Rules: a line number: "`interpreter/evaluator/types/LanguageTypes.java:13-33`"; the opening holds two claims joined by "and": the reading at the trait where walk infers, and the type text.

### F-364 · reword
- Scope P. Evidence P: `reductionApplication` is in `Functionals.scala`; the three tests exist; the model's sum is written without the argument (F-59 above). Comprehension P. Ownership P. Consistency P (agrees with F-228 and R-1008).
- Present meaning F: state words: "A big operator with two or more static parameters is still refused (R-1007)"; "now written so".
- Rules: a line number: "`explorations/run-c4/src/MicroGptFlat.fss:38`".
- Settled (map, section 8, rows no other entry names): R-1008, R-1007 and R-1015 each hold the entry's description in their claim cell, so the bare verdicts cost nothing. Keep R-1008's meaning, "so a program for both paths writes the argument there".

### F-365 · reorganize (split: claim 7 to F-65)
- Scope P. Comprehension P. Consistency P (agrees with F-367 on `Any`, R-1012).
- Present meaning F: state words: "Still refused or stopped:", "Still accepted, and then dead at run time:".
- Evidence F: "`scala_src/typechecker/CoercionOracle.scala:292-293`" no longer holds the rule; the case is `case (t:ArrowType, u:ArrowType) if hasStaticParams(t) || hasStaticParams(u) => None` in `checkCoercion` (line 304 today). Cite `checkCoercion`, no line.
- Ownership F: claim 7, the memo's key, is F-65's subject.
- Settled (map, section 8, `instantiatedReference` not grepped): `private def instantiatedReference(fn: FunctionalRef, ...` is in `Functionals.scala`; `retypable` and `carriesOwnStaticParams` exist too. Rows R-1009, R-1010, R-1012 and R-1013 hold the descriptions.
- Settled (remains, section 1): claim 7 goes with its evidence, read in the code: `normalizeArrowTypeMemo` in `scala_src/types/TypeAnalyzer.scala`, whose key holds `List[StaticParam]`, with the comment "An arrow type's key holds its static parameters: a generic function's type and the arrow type of one of its instances can be written alike." No test gates it. The report pointer (`rung-static-argument-inferred/REPORT.md`, "Step 2, R-758") is copied.

### F-114 · reword
- Scope P. Present meaning P. Evidence P (the count's home is the gate's `summary.txt`). Comprehension P. Ownership P.
- Consistency F: "they pass only because walk leaves that parameter open (F-143; R-424, fixed)". Settled (the checks of 2026-11-24 and the map's section 8: open parameter or F-228's join), by reading, not by a run: the five examples, by the history's names, are `Overview.Expression.big` (`factorial(n) = PROD[i <- 1:n] i`), `Overview.factorial` and `OprDecl.Postfix` (`opr (n: ZZ32)! = PROD[i <- 1:n]i`), `OprDecl.Bracketing` (`SUM[i <- x.indices()]x[i] DOT y[i]` over `Vector[\ZZ32,2\]`) and `Generators.ReductionClass` (`y = SUM [x <- 1#100] 3 x + 2`). Each has elements, all `ZZ32`, and no declared type that directs it, so by F-228's gated rule walk instantiates it at the join, `ZZ32`, which meets the F-bound; the open parameter is reached only where neither a declared type nor a join fits (F-143, F-228). Write that the five depend on F-228's instantiation by the join, or cut the sentence; R-424 is FIXED, so cut its number.
- Open, not the entry's support (map, section 8): P-124 says "every one must pass" and defers to F-114 for "which 130 it runs"; the five `library/` examples run in no suite. Whether they should join the gate is the coordinator's or the curator's question; the entry states the limit ("not `library/`'s five") as it does.

### F-137 · investigate
- Scope P. Present meaning P. Comprehension P. Ownership P (one subject; its overlap with F-141 on the lone parameter is stated by pointer). Consistency P (agrees with F-73, F-141, F-173, P-74).
- Evidence U: claim 7, "Nor does it reach, by inference and not measured, a numeral that fits `ZZ32` passed alone for a parameter whose bound a `ZZ32` neither extends nor coerces into, since walk reads such a numeral as a `ZZ32` (P-76)". The entry states its uncertainty honestly; no row holds the case (`ledger-find` on numeral, type parameter and bound finds R-1017, R-687, R-1124, R-1135, none of them this case), and no read settles whether P-173 makes such a parameter a place that fixes a type.
- Narrow question: under walk, does a lone type parameter bounded by a number type that `ZZ32` neither extends nor coerces into (say `f[\T extends RR32\](x: T)`), called with a lone integer numeral (`f(3)`), refuse the call where the checker converts the numeral; and does P-173's "a place fixes a type when its declared type has a coercion from the numeral type" count a bound? One walk run and one compiled run settle it; then a row, or the claim's cut.
- For the writer: keep claim 7 as it stands (resort, "The assessor's part"). R-509 is of class `deliberate (walk)`: the sentence "So where a static type is wider than its value, the two paths instantiate differently (R-509)" states walk's design, not a defect; say so.

### F-141 · reorganize (split: claims 6 and 7 to F-228; claim 14 cut)
- Scope P. Evidence P (tests `tests/Infer*Walk.fss` exist; D3 and D5 are in `rung-walk-instance/decision-record.md`). Comprehension P. Consistency P (agrees with P-48, F-137, F-228).
- Present meaning F: a plan: "whose repair changes which declaration runs, the curator's to decide."
- Ownership F: claims 6 and 7 are walk's reduction instantiation (F-228); claim 3 repeats F-137's claim 4 (the lone parameter with no narrowest candidate).
- Choices: D3 is a worker's choice that the ledger holds as R-592, class `deliberate (walk)`: the entry names it, as the rule asks. D5 has no row; keep it marked as a worker's choice. Claim 7, "That rule is the coordinator's call", qualifies claim 6 and goes with it to F-228.
- Settled (remains, section 1): claims 6 and 7 carry no test of their own in F-141 (F-228's list gates them); the pointer `rung-walk-elements/REPORT.md` section 1 serves them and F-228 cites it already.
- R-589's notes, "F-141 holds the repair for the curator", lean on claim 14; when the writer cuts F-141 from R-589, the row keeps that the repair is the curator's.

### F-143 · reorganize (merged into F-141; claims 2 and 3 to F-228)
- Scope P. Present meaning P. Evidence P (the three tests exist). Comprehension P.
- Ownership F: claims 2 and 3 restate F-228's rule ("A reduction or a comprehension that writes no static argument is first instantiated by its declared type or by its elements' join (F-228)").
- Consistency F: where R-825's `CastError` arises. F-143: "at its unwrap's cast, `cast[\CovariantCollection[\T\]\](cc)` (`Library/List.fss:179`)". R-825's claim: "at `upward`'s cast (`Library/CovariantCollection.fss:17`)". Both casts exist (`covariantCompr`'s unwrap in `List.fss`, `upward` in `CovariantCollection.fss`); no read says which one the test's run stops at. The rule settles the entry's side: the verdict "ends in `CastError` (R-825, contested)" stays and the location leaves the entry; the row keeps its own. If the writer touches R-825 (it must cut "(F-59)"), say in `proposals.md` that the row's location is unchecked against F-143's.
- Rules: line number "`Library/List.fss:179`"; R-663 and R-825 are CONTESTED, so their behaviour stays as a limit with the row. Claim 3 restates R-716's example ("which takes `ZZ32`'s identity whatever its body's type"); F-228 holds the verdict.
- Settled (remains, section 1): claim 3 takes no test from F-143's list (R-716's reproducer is `tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`); claim 2 is F-228's claim 1 and carries nothing.

### F-144 · reorganize (split: claims 1 and 4 to F-59)
- Scope P. Present meaning P. Comprehension P. Consistency P.
- Evidence P: `AssociativeReduction[\R\] extends ActualReduction[\R,Maybe[\R\]\]` with `join` over `Maybe[\R\]` (`Library/FortressLibrary.fss`); the five tests exist; claim 7 states honestly what was measured once and not gated.
- Ownership F: claims 1 and 4 are the library's typing (F-59's subject).
- Settled (the check of 2026-11-24, "a ledger row's status disagrees", and the map's section 8, "R-665 holds another claim"): R-665's notes give the cause, "The check runs only where the object's type is no instance of a generic: `declared = !(selfType instanceof GenericTypeInstance)`". A reduction with static parameters is a generic object, so it escapes the same load check, of an inherited abstract method left without a body, and its `simpleJoin(a: Any, b: Any)` stops at the first join, 'has neither body nor def' (`rung-reduction-types/REPORT.md`, section 1). R-665 is the right row and is open; its text names no reduction. Write the verdict as "escapes the check, as a generic object does (R-665)". R-665's notes cell is full (700 characters), so adding the reduction case means cutting its notes.
- Settled (remains, section 1): claims 1 and 4 take a copy of `rung-reduction-types/REPORT.md` sections 1 and 8. Claim 1 is read in the library; claim 4's stop with `AnyMaybe` has no test (the report, section 8, records it as the change's consequence, not a defect). `ReductionSimpleJoinAtAnyWalk` stays with claim 2.

### F-228 · reorganize (rewritten; takes F-141's claims 6 and 7, F-143's claims 2 and 3, and the giver F-131's claims 9 and 10)
- Scope P. Evidence P (the seven tests exist). Comprehension P. Consistency P: R-716's claim ("instantiated at its big operator's bound") and its notes ("`SUM`'s F-bounded `T` stays open") agree with F-228's "takes its bound or stays open".
- Present meaning F: state words: "Still wrong, each a ledger row:".
- Ownership F: claim 6, the library's `body(i: I)`, is also F-220's claim, which merges into F-285. Keep it once.
- Rules: "(R-718, fixed)": cut the number; its reproducer `UserBigOperatorResultTraitWalk` stays in the test list. Claim 9 restates R-717's example ("which a declared `List[\Shape\]` refuses where its elements are all `Circle`s").
- For the writer, from the giver F-131: claim 9, "`SUM <|1, 2, 3|>` ... is 6, its list read at `ZZ32` (F-344)", is a sum without generators over a list literal, which P-78 says needs no static argument; it is walk's reading of `<|1, 2, 3|>` (F-344) more than a clause form's instantiation. Claim 10, the empty `SUM` over a group that is not a number (R-436), is the identity fallback's cast (F-59's subject; P-78 names R-436). The plan sends both here; say in `proposals.md` if you place them otherwise.

### F-248 · reorganize (merged into F-242)
- Scope P. Evidence P: `NestedReductionFusion.fss` asserts `sumSum(inits l)` is 11 (its line 38).
- Present meaning F: "on the tree that holds both" and "stops ... only where walk infers no static argument of a generic method".
- Comprehension F: the opening states a condition that no longer occurs.
- Ownership F: claims 3 and 4 are walk's generic-method inference (F-253's subject); F-253 already says that its inference "lets the team's generic `distribute` over `K` run nested reductions under walk".
- Consistency F: "A `SUM` of `SUM`s over a generator of generators stops without walk's inference of a generic method's static arguments (R-21)". Settled (the map's section 8, whether R-21 still stops it): R-21 is FIXED, and its notes say "the nested reductions of `Generator2.fss:73` run (`NestedReductionFusion`)". The present property: the `SUM` of `SUM`s runs under walk, 11, gated by `NestedReductionFusion`; the stop is history. R-744 (open) is a bare verdict and stays.

### F-367 · reword
- Scope P. Evidence P (the four tests exist; R-1018, R-1020, R-1021 and R-1012 hold the descriptions). Comprehension P. Ownership P. Consistency P (agrees with F-365).
- Present meaning F: a state word: "Not built: a callee's type parameter fixed only by a value's run-time type refuses the function (R-1018)".
- Rules: a line number: "`interpreter/evaluator/values/OverloadedFunction.java:3067`".

### F-173 · reword
- Scope P. Present meaning P. Evidence P (`InferLone*` in both suites exist). Comprehension P. Ownership P: claims 7 and 8 are each path's departure, kept as conditions (the map's roles). Consistency P (agrees with F-73, F-78, F-141, P-48).
- Settled (the map's section 8, R-442 "does not hold the claim", raised for F-138): for F-173 it does. R-442's claim lists "`NN32` into `ZZ64`" among the prelude's lacks, and its reproducer `XXXInferPromoteNN32.test` asserts `ZZ64,ZZ64` where the run gives `ZZ,ZZ` (`rung-inference-checker/REPORT.md`, section 5's table).
- Rules: line numbers in the specification's citations: "`Specification/basic/inference.tex:285-347` and `:448-512`", "`:45-125`". Name them: the section "The Static Arguments of a Call" (its "Instantiation." paragraph), the callout of its "Dispatch." paragraph, and the section "A Numeral Whose Conversions Tie".

### F-271 · reword (the map keeps it as it is)
- Scope F: the opening holds a limit as a second claim: "and its soundness proof does not cover the library's F-bounded functions, such as `SUM` and `BIG MAX`."
- Present meaning P. Comprehension P ("the team's restart" is explained by F-166).
- Evidence P: `research/extracts/ParkPOPL2019-extract.md`, section 6, "Method type parameters may not appear in upper bounds, so F-bounded method parameters are outside the calculus (p. 11:11)", and the leaving out of top-level functions and functional methods; section 8 holds the bearing on the decisions. State the kind: read in the paper, through the extract.
- Ownership P. Consistency P (agrees with P-48, F-78, F-166).
- For the writer: the entry states no meaning for the work; its sources give one (walk's open F-bounded parameter and `SUM`'s inference have no ground in the paper's proof). If the writer adds none, say so in `proposals.md`.

### F-273 · reword
- Scope P. Present meaning P. Evidence P (R-538 and R-496 hold the descriptions; `XXXGenericInstanceUnfixed` exists). Comprehension P. Ownership P: claims 6 to 8 are each path's departure, kept as conditions. Consistency P (agrees with P-48 and F-173).
- Rules: a line number: "`Specification/basic/overloading.tex:312-349`". The text is in the section "Overloading Resolution".

### F-300 · reorganize (remove: not about the tree, by the map and the curator's rule of 2026-12-03)
- Scope P. Present meaning P. Evidence P (every file named is in `Papers/Variance/`). Comprehension P. Consistency P.
- Ownership F: it records where files and licences are, which `Papers/Variance/README.md` holds; no worker or coordinator acts on it.
- Pointers: only `explorations/reviews/popl2019-rules-map.md:7` cites it outside the histories and the logs, a finished review that keeps its citation. No skill, test, tool, PLAN item, review-queue item or POSITIONS entry cites it.

## The receivers

- F-408 takes F-73's claim 3 with the three cases of the tie (`rung-inference-checker/REPORT.md`, section 3.2), the test `compiler_tests/XXXInferAmbiguousCoercion` and a copy of the report pointer. Judged by nothing else.
- F-342 takes F-73's claim 5 with the test `compiler_tests/InferNumeralTie` (F-73 named none for it) and a copy of the report pointer (section 3.2). Judged by nothing else.
- F-65 takes F-365's claim 7 with its evidence, read in the code (`normalizeArrowTypeMemo` in `scala_src/types/TypeAnalyzer.scala`; no test), and a copy of `rung-static-argument-inferred/REPORT.md`, "Step 2, R-758". Judged by nothing else.

## Rows that name an entry of the chunk

By the resort's rule, cut the entry's number from each (with `proposals.rewrite`):

- R-510: "(F-55)" and "(F-228)".
- R-592: "A deliberate departure from P-48 (F-141)".
- R-589: "F-141 holds the repair for the curator"; keep that the repair is the curator's.
- R-663: "F-143 records the rule" and "(F-144)".
- R-716: "(F-143)".
- R-717: "(F-228)".
- R-825: "(F-59)".
- R-1008: "(F-228)".

## Closed rows that the chunk cites

Cut each number where it is not the entry's evidence, and keep the property: R-21, R-157, R-388, R-424, R-433, R-541, R-628, R-629, R-632, R-634, R-718. R-731 and R-758 appear only inside the titles of the report sections that F-364 and F-365 cite ("Step 1, R-731: the reduction", "Step 2, R-758: ..."), which stay as titles; R-1019 is gone from F-367's text.

## Questions left open

1. F-137, claim 7: under walk, does a lone integer numeral at a type parameter bounded by a number type that `ZZ32` neither extends nor coerces into (as `f[\T extends RR32\](x: T)` called `f(3)`) fail where the checker converts it, and does P-173 count the bound as a place that fixes a type? One run on each path settles it.
2. F-143 and R-825: at which cast does the open-parameter list comprehension stop, the unwrap's `cast[\CovariantCollection[\T\]\](cc)` in `List.fss` or `upward`'s in `CovariantCollection.fss`? The entry no longer needs the answer once it cites the row's verdict; the row's text does.
3. F-114 and P-124, not the entry's support: should the five `library/` examples join `ant testSpecData`?
