<!-- The check of the re-sort pilot's chunk "inference" (FACTS, 33 entries with its receivers, and the writer's F-250 and new entry): each rewritten entry against its old line, plan.md, the assessment, the rows and the cited code, tests and reports, and the cold reader's answers against the source meaning, each failure classed. -->

# Check of the chunk "inference"

Sources read: `plan.md`, `assessment.md`, `proposals.md`, `proposals.apply`, `proposals.rewrite`, `repoint.md`, `concepts.md`, `clean.txt`, `cold-read.md`; each entry's old line and history (`facts-extract.sh`); `remains.md`; the map's section 8 and the checks of 2026-11-24 for each entry; every row that a new line names; the code, tests and report sections named below. Nothing in the tree was changed. Classes: **concept**, **wording**, **uncertain fidelity**, and for the re-sort **coverage** and **rule**.

**The writer's question 6, settled.** `record.py apply` of `proposals.apply` on a scratch copy of the record (`--root` in the scratchpad) applies every line: 7 merges, F-300 removed, the new entry numbered F-422, F-253's pointer to F-248 moved to F-242. `record.py check --root` then reports 0 failures, 341 FACTS entries (348 less 8, plus 1); its only reports are `from:` paths absent from the scratch root and the usual sizes.

## Summary

| Entry | Result |
|---|---|
| F-28 | pass |
| F-51 | pass (merged into F-73 and F-137; every claim placed) |
| F-55 | wording (F-73's "Walk applies the same rules"); rule (sources.md:795 not repointed) |
| F-56 | pass (merged into F-87) |
| F-59 | wording (the lifted type's sentence reads as a tautology); rule (the fallbacks' cast lost its report section) |
| F-60 | wording (meaning for the work dropped; its source gives one) |
| F-73 | wording (from F-55, above) |
| F-78 | pass (concept "rung" is in `concepts.md`) |
| F-85 | concept (fusion); wording (`O0`; how the tests reach the branch); uncertain fidelity settled (claim 1) |
| F-87 | pass |
| F-220 | pass (merged into F-285) |
| F-221 | pass |
| F-242 | wording ("the two errors" lost its antecedent; "still fuse") |
| F-243 | coverage pass; its new entry fails (F-?1 below); rule (F-59's report section) |
| F-285 | pass |
| F-344 | wording ("A number needs no such reading" now visibly excludes `QQ`) |
| F-364 | pass |
| F-365 | wording ("Refused or stopped": which is which) |
| F-114 | wording (fidelity: "So they pass only while walk keeps that rule" is contradicted by the history) |
| F-137 | wording ("by inference and not measured"); rule (a mark in the opening, minor) |
| F-141 | wording (fidelity: "otherwise" now sends a lone parameter with a narrowest candidate to the join) |
| F-143 | pass at its destinations; rule (sources.md:794, :810, :1311 not repointed) |
| F-144 | wording (fidelity: the opening is broader than what was measured) |
| F-228 | concept (coordinator); wording (the coordinator's call points to the wrong decision) |
| F-248 | wording ("stops every fused pair" lost "under walk"); rule (sources.md:728 not repointed) |
| F-367 | concept (the skill's `interpreter.md` contradicts the entry and is the stale one) |
| F-173 | pass |
| F-271 | pass |
| F-273 | pass |
| F-300 | pass (removed) |
| F-408 | wording (the two cases of the coerced tie) |
| F-342 | pass |
| F-65 | pass |
| F-250 (writer's, outside the plan) | pass |
| F-?1 (new, from F-243) | rule (a restated row, R-799; body restates opening); wording (fidelity: "a worker's choice") |

## Each entry

### F-28 · pass
- Fidelity: the cut count "11 of the syntax tree's 18" and "(R-157, fixed)" follow the assessment; "walk cannot evaluate a dimension type at all (R-26)" is R-26's claim cell. `MakeInferenceSpecific` visits the declared return type (`EvaluatorBase.java`, `opt_rt.unwrap().accept(mis)`), so "Its visitor of the declared return type" holds.
- Comprehension: matches.

### F-51 · pass (merged)
- Coverage: claim 1's checker half and example are F-73's sentence "A type parameter that another argument fixes, through a type such as `Box[\T\]` ..."; its walk half and claim 2 are F-137's "As in the checker (F-73), ... take a `ZZ32` scalar with `RR64` elements"; the tests and `row388-container-probe.md` go with each half. The departure from the map (claim 2 to F-137) follows the rule on the other path's subject and is disclosed.

### F-55 · wording; rule (merged)
- Coverage: claim 1 in F-73, claim 2 in F-73's opening, claim 4 as F-137's bare verdict (R-510), claim 5 in F-78. Placed.
- Fidelity, wording: claim 1 was "Static arguments are inferred with coercion on both paths: the compiled checker from the arguments' static types and the expected type, walk from their run-time types." F-73 now says "Walk applies the same rules to the arguments' run-time types (F-137)." That is broader: F-73's rules include the bound "only when it is a trait type other than `Object` or `Any`", the refusals R-507 and R-506, and the numeral default of F-342, while walk's rule (F-137, F-141) takes its bounds without that restriction, falls to the bound or the join, reads a lone numeral as `ZZ32` (P-76), and departs where static types are wider (R-509). The cold reader took it as "Walk does the same from run-time types". Proposed: "Walk also infers static arguments with coercion, from the arguments' run-time types (F-137)."
- Rule: `.claude/skills/fortress-repo/references/sources.md:795` cites F-55 for "Numbers"; F-55 leaves the live record at the merge. The line already names F-73: cut F-55 there (see "Repoints").

### F-56 · pass (merged)
- Coverage: every claim is a sentence of F-87, with `InferCoercionShapes` and `measure-D.md` section 1. The case is `case SJuxt(info, multi, infix, front::rest, true, true)` in `Operators.scala` (fnApp and tight both true); a tight `f(x)` takes the `false, true` case above it, so "Only desugarings reach the `SJuxt` case with `fnApp = true`" holds.

### F-59 · wording; rule
- Fidelity: claims 2 to 4 as one pointer sentence, as the assessment allowed. Taken in: F-144's claims 1 and 4, F-243's claim 4 and the giver F-131's claim 10; the departures are disclosed. `additiveIdentity` is a `typecase __thrower[\T\] of () -> ZZ32 => ... else => cast[\T\](0)` (`Library/FortressLibrary.fss`), as the entry says. "an empty or filtered `SUM` ... ends in `CastError` (R-436)" is R-436's verdict, and its cause is the entry's own fallback, so it is no restated row.
- Comprehension, wording: "So a static argument that names the lifted type, as in `generate[\Maybe[\R\]\](...)`, is `Maybe[\R\]`" reads as a tautology (the cold reader: "Only the next clause ... shows that it is meant as a requirement"). Its source, `rung-reduction-types/REPORT.md` section 8: "A program's own reduction that ... names `AnyMaybe` as an identity-less reduction's lifted type, stops under walk after the edit. This is not a defect but the change's consequence." Proposed: "A static argument that names the lifted type, as in `generate[\Maybe[\R\]\](...)`, must be `Maybe[\R\]`: a program that names `AnyMaybe` there, the non-generic trait that `Maybe` extends, stops under walk."
- Comprehension, wording, minor: the reader could not tell how a `typecase` over a `() -> T` function picks a clause. Naming the selector settles it: "a `typecase` over `__thrower[\T\]`, a function of type `() -> T`, with one clause for each number type".
- Rule: a claim takes its report section with it. F-243's claim 4 (the fallbacks' cast, which the checker accepts) came with `perf-probes/where-clauses/REPORT.md`, whose A.2.3, "R-436: cast the fallback", is its source; F-59 cites it nowhere (the merge note keeps it). Add "for the fallbacks' cast, `perf-probes/where-clauses/REPORT.md` A.2.3" to the detail.

### F-60 · wording
- Fidelity: "into every wider type" narrowed to "into the type that it converts into", from the assessment's scope check (P-74, P-75, R-442). Supported.
- Dropped without a note: "by themselves" and "A coercion keeps the arithmetic". The source, `reviews/max-min-identities-judgement.md` section 1: "A coercion between number types is a conversion that keeps the arithmetic ... From that alone the zero is carried".
- Comprehension: the cold reader could not tell which reading holds, nor "what the coercion fact lets a worker conclude or do". `proposals.md` says "its sources give none other"; section 1 gives one: "An identity leaves a reduction only as the value of an empty fold, say an empty `ZZ32` sum stored in an `RR64` variable, and there the conversion sends 0 to 0.0, the `RR64` zero", and for `MAX` "the converted least element is no longer least, and so no longer an identity".
- Proposed: opening "A coercion between number types keeps the arithmetic, so it carries a sum's zero and a product's one into the type that it converts into, on both paths." Then: "So an empty `SUM` or `PROD` whose value is converted into a wider type, as an empty `ZZ32` sum stored in an `RR64` variable, is the wider type's identity, with no rule for it. A maximum's identity, its type's least element, is not carried: converted, it is no longer least; `ZZ` and `QQ` have none." The rest as written.

### F-73 · wording
- The sentence from F-55 (above). The rest: claim 3 to F-408 and claim 5 to F-342 with their tests and the report pointer; R-506's notes cut. Pass otherwise.
- The reader's other doubts ("untyped function argument", "64 combinations") are the old text's; R-507 and R-506 hold the examples (`fn x => x`; `g4[\A, B, C, D\]`). Optional: "a call with a function expression that declares no parameter types (R-507)".

### F-78 · pass
- Fidelity: the order is the list `attempts` (`Functionals.scala`, `val attempts`), R-541's number cut, D4 marked as a worker's choice; F-55's claim 5 placed. Supported.
- Comprehension: "rung" is a concept the reader lacked; `concepts.md` holds it. Optional, for the reader's open question (which attempts run with no expected type), from `rung-inference-checker/REPORT.md` section 3.2: "With no expected type, it tries subtyping, then coercion."

### F-85 · concept; wording; uncertain fidelity settled
- Fidelity: the cast and its device are stated once, here; "Without the cast, the compiled checker types the branch's body `OR(I0,O0)`" is R-632's verdict as a property. Pass.
- Claim 1 cut against the map (question 1). Settled by reading: `rung-generator-slips/REPORT.md` section 5, "The repairs, each with its precedent and the way not taken", supports it. The cast's precedent is kept ("as `__builtinFactory1`'s `N[\0\]` arm does"); the `cond` arguments' is lost. Its substance stays, with no history, if the `Condition` sentence ends "..., such as `cond[\Maybe[\G\]\]`, as `Maybe`'s `map` and `ivmap` write theirs".
- Concept: "fused", "fused branch", "fusion pair" (F-85, F-242). Not in the skill, not in `concepts.md`. Define in the library area part (`references/library.md`): the library's one-pass run of a nested reduction, `Generator2`'s `generate2`, and the `ReductionPair` that `distribute` answers for it.
- Comprehension, wording: `O0` and `I0` are never introduced: "casts its result to `O0`, its declared result type". The reader suspected a conflict with `library.md` ("no desugaring calls the library's `__bigOperator2`") because the entry says two tests "run the branch fused". There is none: both tests call `__bigOperator2` directly (`tests/GeneratorDeclarations.fss:14`, `NestedReductionFusion.fss:9`), and no clause form reaches it (`rung-walk-elements/REPORT.md` section 10, decision 5). Proposed: "Gated by `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss`, which call `__bigOperator2` directly and run the branch fused".

### F-87 · pass
- Fidelity: the contexts, F-56's call forms, the run-in paragraph (`inference.tex:129`, `\emph{The expected type.}`). Claim 6 cut against the map, disclosed; the rule on lists of other entries supports it.
- Comprehension: matches.

### F-220 · pass (merged)
- Coverage: claim 1 in F-285; claim 2 cut (a copied gate value, map); claim 4 in F-285's detail. F-228 says that walk runs `body(i: I)` at `I`, with a pointer to F-285.

### F-221 · pass
- Only "now" cut and the decisions moved. The reader's reading matches.

### F-242 · wording
- Fidelity: the opening's three claims to one; F-243's claim 2 and F-248's claims 1, 2, 4, 5, 6 placed; R-21's stop as history (R-21 FIXED, its notes: the nested reductions "run (`NestedReductionFusion`)"); "which replaces the team's catch-all `distribute(r: Any)`" is F-248's "the `Any` method gone". The tests named are the assessment's.
- Wording: the old opening said that the generic `distribute` "clears their two return-type errors"; the new text drops that and then says the team's text "would only move the two errors to the generic", with no antecedent (the cold reader: "the entry never says which bounds or which errors"). Proposed: "So the two overloads, which answer a pair over `Maybe[\T\]`, pass the return-type rule (F-75), which they failed beside the catch-all. The team's commented text, which answers `PossibleReductionPair[\R\]`, would only move those two return-type errors to the generic."
- Rule, minor: "`MAX` and `MIN` over `SUM` and `SUM` over `PROD` still fuse": a state word; "fuse".
- F-248's R-744 sentence: below.

### F-243 · coverage pass; rule (merged)
- Coverage: claims 1 and 6 cut (history, map); claim 2 in F-242; claim 3's first half is F-251's ("`AnyList`'s clause ... is in the library", and "its `addLeft`, `addRight` ... were respelled"); its second half is F-?1; claim 4 in F-59; claim 5 is F-255's ("its `ZeroIndexed[\E\]` entry and its own element-wise `opr =` stand outside the condition"); claim 7 in the note. All found.
- Rule: claim 4's report section is missing in F-59 (above). F-?1: below.

### F-285 · pass
- "twelve ... beside `List`'s two imports" made "fourteen", as F-53 says. The site list cut (map); R-1159's cause cut; the fused arm moved to F-85; F-220 taken in. The reader's two doubts (what the subscript would answer unwritten; whether `List[\E\]` for a `PureList` is meant) are the old text's.

### F-344 · wording
- Fidelity: "A number needs no such reading, since seven of the eight number types are objects of their own names (F-379)". F-379: "seven of the eight number types are objects, `QQ` the trait", and `QQ`'s values are `Ratio` objects (`value object Ratio(num: ZZ, den: ZZ) extends { QQ }`). The sentence now names the exception and still claims every number; nothing read says what walk infers from a `QQ` value. The old text had the same breadth with five types. Proposed: "A value of the seven number types that are objects of their own names, all but `QQ` (F-379), needs no such reading: `Cell(3)` is a `Cell[\ZZ32\]`, and `<|1, 2, 3|>` an `ArrayList[\ZZ32\]`."
- Comprehension: "ilk" is a concept the reader lacked; `concepts.md` holds it (walk's area part).

### F-364 · pass
- State words and a line cut, the opening's second claim moved. The reader's reading matches. Minor wording: "guards" (the reader guessed its sense); "and it keeps `InferBigOperatorExpectedType` and `InferBigOperatorUnwritten` passing" would say it.

### F-365 · wording
- Fidelity: `checkCoercion` holds the case (`CoercionOracle.scala`, `case (t:ArrowType, u:ArrowType) if hasStaticParams(t) || hasStaticParams(u) => None`); claim 7 to F-65; "Still" cut. Pass.
- Comprehension, wording: "Refused or stopped, each a row: ... (R-1009), and ... (R-1010)" does not say which is which, and "The applied value of an untyped binding is refused with a message" sits apart from R-1010. R-1009 is refused; R-1010 stops the checker where the binding is never applied and refuses the call where it is applied. Proposed: "A variable bound without a type to a generic function, as `g = count`, is refused with a message where it is applied, and stops the checker where it is never applied (R-1010)." and "Refused: a name with several declarations of which one is generic (R-1009)." Optional: "the model's row lift `rows(rmsn, x)`, which applies `rmsn` to each row of `x`" (`MicroGptFlat.fss`).

### F-114 · wording (fidelity)
- The assessment's correction, that the five examples reach the join and not the open parameter, holds by reading (`OprDecl.Bracketing`'s operator declares no return type, and so on).
- But the new sentence "So they pass only while walk keeps that rule" claims more than the evidence and is contradicted by the history. R-424 was fixed on 2026-10-09 (`369982d85`, "Walk leaves open an F-bounded type parameter ..."); F-114 read "all 130 pass" on 2026-10-13 (`FACTS-history.md`, its rewrite by consolidation chunk F1); F-228's join rule was added on 2026-10-14. So the five passed by the open parameter before the join existed, and F-228's fallback still leaves an F-bounded parameter open. The cold reader concluded "A change to walk's join rule can turn those five red". `proposals.md`'s opening with its main limit carries the same claim.
- Proposed: "Five of the 130 write no static argument on a generic big operator whose bound mentions its static parameter, such as `factorial(n) = PROD[i <- 1:n] i`; each has `ZZ32` elements and no declared type that directs it, so walk instantiates it at the elements' join, `ZZ32`, which meets the bound (F-228); read in the examples, not run." Cut "So they pass only while walk keeps that rule."

### F-137 · wording; rule (minor)
- Fidelity: claim 4 cut to a pointer to F-141; R-509 marked as walk's design (R-509: `deliberate (walk)`, "Walk promotes from run-time types (P-59)"); F-51's walk half taken in; claim 7 kept as it stood (question 3). Pass.
- Comprehension, wording: "Nor does it reach, by inference and not measured, ...": in an entry on type inference, "by inference" reads two ways (the cold reader). Proposed: "Reasoned from the code and not measured: nor does it reach ...".
- Rule, minor: the opening keeps a mark, "(P-46)"; move it to an "It builds" sentence.

### F-141 · wording (fidelity)
- Old: "a lone one with no narrowest candidate takes its bound where every argument is below it ... where some argument is not below its bound, it takes the arguments' join." New: "takes its bound where it has no narrowest candidate and every argument is below the bound; otherwise it takes the arguments' join." "Otherwise" now also covers a lone parameter that has a narrowest candidate, which by F-137 takes that candidate, not the join. The cold reader saw both readings. Proposed: "A lone type parameter, ... (F-137), that has no narrowest candidate takes its bound where every argument is below the bound, and the arguments' join where some argument is not."
- The rest: F-143 placed (open type, R-663 and R-825 as contested limits, the probe, tests, detail); claims 6 and 7 to F-228; claim 14 cut, R-589 keeps the curator's repair. Pass.
- Optional, the reader's doubt on D5 ("a lone one whose bound mentions a static parameter" could be itself): the old text's; `decision-record.md` D5 would settle "another static parameter".

### F-143 · pass at destinations; rule (merged)
- Coverage: claims 1, 4 to 8 in F-141; claim 2 is F-228's rule; claim 3's verdict is F-228's (R-716), its example R-716's notes; `List.fss:179` cut, R-825 keeps its own location (question 4, which needs a run).
- Rule: `sources.md:794`, `:810`, `:1311` cite F-143; repoint to F-141 (794 already names F-141: cut).

### F-144 · wording (fidelity)
- Fidelity: the new opening, "Under walk, the library's reductions without an identity run where their element type is unwritten", is broader than the body: the gated ones are `BIG MINMAX` and the four tuple forms; `BIG SQCUP` and `BIG SQCAP` ran once with no test; `PrefixSet`'s `BIG UNION` was not measured; one with static parameters stops (R-665). And `BIG CONCAT`, a monoid operator with an identity, sits under it (the cold reader: "a monoid has one"). Proposed opening: "Under walk, `BIG MINMAX` and the four tuple forms `BIG MIN_MIN`, `BIG MIN_MAX`, `BIG MAX_MIN` and `BIG MAX_MAX`, reductions without an identity, run where their element type is unwritten." Then `BIG CONCAT` as its own sentence: "A plain-bounded monoid operator with no static argument, which has an identity, is instantiated as F-228 gives, so `List`'s `BIG CONCAT` runs ...".
- Question 5 settled by reading: R-665 is the right row. The refusal at `Any` is the check of an inherited abstract method left without a body (`rung-walk-override/REPORT.md`: `ReductionSimpleJoinAtAnyWalk` keyed "does not define an abstract method declared in type AssociativeReduction"); generic objects skip it ("generic objects are not checked, R-665", `rung-walk-coverage/REPORT.md`); and an unchecked reduction with `simpleJoin` at `Any` stops at its join, "has neither body nor def" (`rung-reduction-types/REPORT.md` section 1). No run of a reduction with static parameters was found: the stop is by reading. The entry could say so; the row needs no change.

### F-228 · concept; wording
- Fidelity: F-141's claims 6 and 7 and F-131's claim 9 taken in; R-718's number and R-717's example cut; "Still wrong" made "Open defects". Pass.
- Wording: "The rule is the coordinator's choice, not the curator's ruling (`compile-ladder/rung-walk-elements/REPORT.md`, decision 6)". Decision 6 is "A hint that does not fit falls back to the instance that no hint gives"; the coordinator's call is in section 1: "This builds P-48 under the coordinator's call, which took the walk probe's way 6 + 7". F-141's old detail gave section 1 for this claim. Proposed: "It builds P-48: the declared type, then the join, then the bound is the coordinator's call among the ways that a walk probe measured, not the curator's ruling (`rung-walk-elements/REPORT.md` section 1)."
- Concept: "coordinator" (the reader: "not defined in the fortress-repo skill"; it could not tell whether a worker may revise the rule). Define in the `fortress-repo` core, beside "curator".

### F-248 · wording; rule (merged)
- Coverage: claims 1, 2, 4, 5, 6 in F-242; claim 3 history (above).
- Wording (fidelity): R-744's sentence lost its path. Old F-248 was under walk throughout; F-242 now says "The team's explicit `r.distribute[\L1\](q)` stops every fused pair (R-744)" after a sentence that begins "Under walk", in an entry whose opening is the compiled checker's. R-744: "under walk ... stops, 'Don't actually resolve overloading of generic methods yet.'"; "Compiled, the explicit call runs the plain overload." The cold reader read "stops" two ways. Proposed: "Under walk, the team's explicit call `r.distribute[\L1\](q)` stops the run at every fused pair (R-744)." (`proposals.md`'s opening line has "under walk"; `clean.txt` does not.)
- Rule: `sources.md:728` cites F-248 for "the `Any` method removed"; repoint to F-242.

### F-367 · concept (a stale skill sentence)
- Fidelity: "Not built:" cut; `OverloadedFunction.type()` holds the rule ("The type of the overloaded function as a value: the types of all its overloads, those with static parameters included ..."). Pass.
- Comprehension: the reader found the entry in conflict with `references/interpreter.md:18`: "An immutable top-level variable of arrow type, an object's field of arrow type and a declared arrow return type keep the generic value ... (ledger R-1019, R-1176, R-1036)". The skill is stale for its first item: R-1019 is FIXED (`7ae58b5ef`), and its test `GenericFunctionTopLevelVariableWalk` is one of the entry's. The fix belongs in the walk area part: cut the top-level variable and R-1019 from that sentence.
- The same reader asked how fields and declared arrow return types behave. R-1176 and R-1036 (both open) hold that they keep the generic value, and no FACTS entry names either. Optional, from those rows: "An object's field of arrow type and a declared arrow return type keep the generic value (R-1176, R-1036)."

### F-173 · pass
- The lines replaced by names: the callouts at old `:285-347` and `:448-512` are `revival-inference` callouts (`inference.tex:285`, `:445`), and `:45-125` lies in "The Static Arguments of a Call" (`:45`). R-442 holds claim 7 (the assessment's settlement). The reader's doubt on the narrowing is the old text's.

### F-271 · pass
- The limit moved out of the opening; the added meaning, "a rule for the library's F-bounded functions ... cannot rest on the paper's proof", is the extract's section 8, "F-bounded functions in the library": `BIG MIN[\T extends StandardMin[\T\]\]` is "outside FGFV on two counts: they are top-level operators, and their type parameter appears in its own upper bound". Faithful.

### F-273 · pass
- `overloading.tex:312-349` lies in "Overloading Resolution" (`:291`) with its `revival-dispatch` callout (`:333`).

### F-300 · pass (removed)
- `Papers/Variance/README.md` holds every claim, the working notes in `research/extracts/` included (its lines 59-60). No live file cites F-300 but the finished review `popl2019-rules-map.md:7`.

### F-408 (receiver) · wording
- Fidelity: only F-73's claim 3 added, with `XXXInferAmbiguousCoercion` and the report pointer. Section 3.2's three cases: "none of the tied candidates has a counted coercion; they all have one parameter type (Σ′ is a set of parameter types ..., so an instance and a declaration with its domain are one element, and the call dispatches among them); no candidate is maximal". Dropping the first as no tie among coerced declarations is sound. The numeral tie is resolved before the refusal in section 3.2 ("Otherwise the tie is a numeral's ... Any other tie is refused"); the entry's order reads the same in sum.
- Comprehension, wording: the reader read "all have one parameter type" two ways and could not tell "maximal" or "the first of the sort". Proposed: "except where the tied declarations all have the same parameter types, as a generic declaration and its instance at those types do, or where none of them is maximal, each having another more specific than it; there the call keeps the head of the ranking's sort."

### F-342 (receiver) · pass
- Only F-73's claim 5 added, with `InferNumeralTie` and the report pointer; "and resolves the call as for an argument of that type" is section 3.2's "the call resolves as an argument of that type would". The reader's doubts (the four numbers) are F-342's own text, not the taken claim.

### F-65 (receiver) · pass
- Only F-365's claim 7 added, with `normalizeArrowTypeMemo` (`TypeAnalyzer.scala`) read in the code and the report pointer.

### F-250 (writer's, outside the plan) · pass
- Only its pointer changed: the fallbacks' casts now point to F-59, which states them; F-85 never did (its old text pointed back to F-250).

### F-?1 (new, from F-243's claim 3) · rule; wording
- Rule: the entry restates R-799. R-799's claim: "`AnyList`'s `addLeft` and `addRight` are declared and defined in `AnyList`, respelled under its live `comprises { List[\E\] } where [\E\]` clause, where P-151 moves them into `List`"; its notes: "`ProjectFortress/tests/AnyListElementTypeWalk.fss` tests the two on an `AnyList`". The entry's opening, body and test are those words. The respelling itself is F-251's ("its `addLeft`, `addRight` ... were respelled"), and P-151 names R-799 for the move. And the body restates the opening: "Neither body moved into `List`".
- Wording (fidelity): "This is a worker's choice, against P-151's text". No source calls it one. R-799's class is `implementation gap (library)`, not `deliberate`; `reviews/batch-17-review.md` finding 6 says "P-151's 'the rest of `AnyList` moves into `List`' was built in another form than the record says ... P-151 should record what was built"; review-queue item 188 holds it for the curator, "no worker makes the move before he answers". The skill says a worker's choice changes no decision of the curator, which is why the cold reader could not tell whether to carry out P-151's move.
- Proposed, for the judge: no new entry. F-251, the entry of `AnyList`'s live clause and its respelled bodies, takes one sentence, written as F-250 was (its line changed only by it): "Its `addLeft` and `addRight` stay in `AnyList`, where P-151 moves them into `List` (R-799)." The three lines of review-queue item 188 then cite F-251 for F-243. If an entry is kept instead, cut it to that verdict and drop "a worker's choice".

## Rows

`proposals.rewrite`, each line against its old line by a word diff: R-510, R-592, R-663, R-716, R-717, R-825, R-1008 and R-1175 lose only their entry numbers; R-589 loses "F-141 holds the repair for the curator" for "the repair is the curator's". Each keeps its claim, status and class. Measured: every row is at most 1,179 bytes and every notes cell at most 677. These nine are every row of the ledger that names an entry of the chunk. No `proposals.add`: F-28's missing dimension cases are R-26's; F-137's claim 7 waits on a run (question 3).

## Repoints

- `repoint.md`'s lines for review-queue item 188 (`:545`, `:547`, `:548`) and `tools/orientation/regression/key.md:141` are right, item 188's target hanging on F-?1 (above).
- Rule: the skill's `references/sources.md` is a skill file, and its lines cite entries as the sources of the skill's present text; after the merges F-55, F-143 and F-248 are no live entries. `repoint.md` keeps them as "dated provenance"; `resort.md` lists a skill among the texts to repoint. Repoint: `:728` F-248 to F-242; `:794` F-143 cut (F-141 is listed); `:795` F-55 cut (F-73 is listed); `:810` F-143 to F-141; `:1311` F-143 to F-141.
- Kept rightly: `INDEX.md:423` and `:619` describe notes as they stood; review-queue `:834`, `:947`, `:1247`, `:1351`, `:1431` are settled items.
- In FACTS and POSITIONS: no POSITIONS entry cites a merged entry; F-253's pointer to F-248 follows the merge to F-242, which holds the claim (the dry run confirms it).

## Concepts for `concepts.md`

Missing from the writer's list, each lacked by the cold reader:
- **fusion; a fused branch; a fusion pair** (F-85, F-242): the library's one-pass run of a nested reduction through `Generator2`'s `generate2`, and the `ReductionPair` that `distribute` answers for it. Define in the library area part.
- **coordinator** (F-228): the session that briefs the workers and keeps the record, below the curator. Define in the `fortress-repo` core, beside "curator".
- **row lift** (F-365, F-367): the model's `rows(f, x)`, which applies `f` to each row of `x`. Define with the model program in the core, or in each entry's words.
