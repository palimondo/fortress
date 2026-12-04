<!-- The assessment of the re-sort's chunk "overloading" (32 entries of FACTS) for the night of 2026-12-04: the settlement of each item that plan.md, remains.md, the map's section 8 and the checks of 2026-11-24 raise for an entry, each check that fails with its quoted passage, each claim where the map and the re-sort's rules differ, and a disposition per entry; written before any rewrite, for the writer of the clarity workflow's re-sort mode. -->

# Assessment of the chunk "overloading"

Base: `main` at `a8e937ab8`. Frame: `tools/record-clarity/assess.md`; `explorations/reviews/revival-record-synthesis.md`, "For Claude: assess all FACTS, rewrite only failing entries"; `.claude/skills/coordinator/references/record.md`, "What an entry is"; and, since the folder holds `plan.md`, `tools/record-clarity/resort.md`, "The assessor's part", which rules where it and the others differ. Every settlement below comes from a bounded read of the record, the ledger, the code, a test, the specification or a report. Nothing was run and no transcript was searched.

Marks: P pass, F fail, U unresolved; scope, present meaning, evidence, comprehension, ownership, consistency, in that order. A check that passes has no line below; a fail has its quoted passage. "Rules" lists what the re-sort's shape rules find beyond the six checks (an opening, a line number, a restated row, a closed row's number, a status word).

## Summary

| Entry | Map | Sc | PM | Ev | Co | Ow | Cn | Disposition |
|---|---|---|---|---|---|---|---|---|
| F-26 | rewritten; takes F-252 c17, F-403 c7-9 | P | P | F | P | F | P | reorganize |
| F-27 | rewritten | P | F | P | P | P | P | reword |
| F-269 | rewritten | P | F | U | P | F | U | investigate |
| F-291 | rewritten | P | F | P | P | P | F | reword |
| F-49 | rewritten | P | P | F | F | P | F | reword |
| F-50 | stays | P | F | U | P | P | U | investigate |
| F-75 | rewritten | P | F | P | P | P | P | reword |
| F-76 | split | P | F | P | P | F | P | reorganize |
| F-77 | rewritten | P | P | F | P | P | P | reword |
| F-80 | rewritten | P | P | P | P | P | P | reword (light) |
| F-245 | merged into F-281 | P | F | P | P | F | P | reorganize |
| F-265 | rewritten | F | P | P | P | F | P | reword |
| F-277 | rewritten | P | F | P | P | F | P | reword |
| F-281 | split | P | P | P | F | F | P | reorganize |
| F-292 | merged into F-296 | P | F | F | P | F | P | reorganize |
| F-296 | rewritten; takes F-292 | P | F | F | P | P | P | reorganize |
| F-142 | rewritten | P | F | P | P | P | P | reword |
| F-145 | rewritten | P | P | P | P | P | P | reword |
| F-147 | rewritten | P | P | F | P | P | P | reword |
| F-252 | split; takes F-379 c7-8 | P | P | F | F | F | P | reorganize |
| F-253 | rewritten | P | P | P | P | F | P | reword |
| F-257 | rewritten | P | P | P | P | F | P | reword |
| F-258 | rewritten | P | P | P | F | P | P | reword |
| F-274 | rewritten | P | P | P | P | F | P | reword |
| F-275 | stays | P | P | P | P | P | P | reword (opening) |
| F-318 | rewritten | P | F | P | P | P | P | reword |
| F-375 | rewritten | P | F | P | P | P | P | reword |
| F-405 | stays | P | P | P | P | P | P | keep |
| F-419 | stays; takes F-416 c7 | P | P | P | P | P | P | reorganize |
| F-155 | rewritten | F | P | U | P | F | F | investigate |
| F-174 | rewritten | P | P | F | P | F | P | reword |
| F-223 | stays | F | P | P | P | F | P | reword |

Counts: keep 1, reword 20, reorganize 8, investigate 3.

## The entries to rewrite

All but F-405, in the chunk's order: F-26, F-27, F-269, F-291, F-49, F-50, F-75, F-76, F-77, F-80, F-245, F-265, F-277, F-281, F-292, F-296, F-142, F-145, F-147, F-252, F-253, F-257, F-258, F-274, F-275, F-318, F-375, F-419, F-155, F-174, F-223. The three marked investigate go to rewrite with their unsettled claims kept as they stand. No receiver outside the chunk (F-377, F-72, F-282, F-250) goes to rewrite.

## The plan's open items, settled

- **F-27's `GenericBesidePlain*.fss`** (MAP section 8; stale check "cites a thing that is gone"): settled, not gone. `ProjectFortress/tests/` holds eleven `GenericBesidePlain*.fss` and two `XXXGenericBesidePlain*.fss` today (`git ls-files`); the scout's "only under `compiler_tests/`" was true of an older tree. The rung that F-27 cites added `XXXGenericBesidePlainReturnRule.fss` and `XXXGenericBesidePlainReturnParam.fss` (`rung-walk-dispatch/REPORT.md` section 4, "Five more files came during the work"); the second is now `tests/GenericBesidePlainReturnParam.fss`, promoted when R-550 was fixed (the row's reproducer cell). The cover is gated by `ComprisesMeetWalk`, `ComprisesMeetViaExclusion` and `ComprisesCoverReturn` (section 6, "The passing run").
- **F-43 against F-80**: settled at the base (F-80 points to F-43 for the memo).
- **F-75's status words** (MAP section 8; stale "false today"): the scrape of 2026-10-22 cut them; the batch-31 review put one back on 2026-11-17 (`facts-extract.sh 'history:F-75'`). Today's text holds "a worker chose that width, and the curator has not decided it", a status phrase that `record.md` forbids. The review queue holds the item (`review-queue.md:240`, the positional rule).
- **F-76's claim 8 (R-547)**: gone at the base, R-547 FIXED. Not brought back.
- **F-77's words about R-555** (MAP section 8; the scout and the 11-24 writer disagree): settled from the rows and the report. R-555 is CONTESTED: its program has `Apple` extend two instances of `Cmp`, "which Fortress forbids ... a legal form of the claim is not written" (the row's notes). R-589, NEGATIVE-VERIFIED, holds what the sentence needs: a generic declaration is not applicable where its arguments have several minimal common supertypes. The report's decision D1 (`rung-overload-families/REPORT.md` section 4, D1) measured the marker copy stopping walk on `same[\T\](a: T, b: T)` at a `ZZ32` and a `String`. So the sentence stands on R-589; R-555 is cited as contested, or not at all.
- **F-265's walk stop** (MAP section 8; stale "unsettled"): settled as far as a read goes. The route that R-471 records is in the code as the row gives it: walk installs a written bound with `abm.meetPut` before it unifies (`interpreter/evaluator/EvaluatorBase.java`, the two `meetPut` calls). The message was not run; R-471 has no reproducer. The entry need not carry the message: cut to the bare verdict with R-471, the question of a fresh run is the row's (for the ledger pass: give R-471 a reproducer).
- **F-292's counts 86, 263, 1,318** (MAP section 8): one tree's run (`ant testQuick` on rung B's tree); the map cuts them as history with the merge. No re-measure needed.
- **F-252, claims 12 and 14** (MAP section 8; stale "beyond its support", twice):
  - Claim 12, the `h` pair "loads and runs (F-155, F-258)": no test writes it (`grep` of `tests/` and `compiler_tests/` for the two `Array` instances finds none). Its one support is a walk run at `6f93de5d4` that printed `loaded 1 2` (`coordinator/coordinator-work-2026-11-05.md`, item 260). The cited `rung-walk-generic-pairs/REPORT.md` section 5 shows the pair refused, from before the whole-type reading. Keep the claim with that evidence in words: observed once, not gated; F-155 and F-252 stop citing each other for it.
  - Claim 14, "unifies a symbolic size with a size parameter": supported, by a source the entry does not cite: `rung-walk-overload-if/SKEPTIC.md` section 2, commit `aa4b46d6e`, gated by `tests/GenericSizePairNestedWalk.fss`. The unification is `SymbolicNat.unifyStaticArg`, which walk's inference uses to find the instance of one declaration that holds the other's domain (`instanceHolding`); it serves the reading of one declaration inside the other, not the Meet Rule's search for a third declaration that the sentence ties it to ("This search ... unifies a symbolic size"). Re-attach it, with the skeptic's section as its pointer.
- **F-155, claim 5** (one family across two imported apis; MAP sends it to a new row): settled, no new row. Two halves:
  - Every visible declaration of a name in one overload set is what P-181 asks ("A compiled call dispatches over every visible declaration of the name ..., as walk does"), so walk's one family across two imported apis is no defect. R-1147 holds the case where two imported declarations have one signature (walk runs one body by no rule).
  - "An import alias does not separate them": an alias binds nothing on either path, R-1181 (NEGATIVE-VERIFIED, `import SkVarApi.{counter => ctr}`, 'Variable ctr is not defined.'), sibling R-13. The specification makes the alias the name in scope (`basic/components/source-code.tex`, the import-unqualified alias: "the alias ... must be used instead of the name declared"). The verdict points to R-1181.
  - "So two such vocabularies cannot stand in one component" was observed with walk's old parameter-check message ("at least one pair of parameters must have excluding types", `apl/mg/NOTES-swap.md` item 6), before walk read generic pairs on their declared domains (F-252). Whether it holds today is not settled by a read; it changes no decision of the coming work (no gated program imports two such vocabularies), so the writer may cut it, saying so.
- **Defects that name no row** (`remains.md` section 3):
  - F-26 claim 5 (two generic functional methods one inside the other stop "when an extending object's first instance is made"): the row is R-780 (NEGATIVE-VERIFIED, word for word the case). Name it.
  - F-252 claim 5 (`o[\T\](x: P[\T\])` beside `o[\T\](x: Q[\T\])` excludes at one shared `T`): not a defect. It is the first step of walk's reading, which the next sentence corrects: the exclusion is read again over the instances and withdrawn, and `tests/GenericOverloadInstancesApartWalk.fss` pins the refusal at load. Word it as a step, not a verdict.
  - F-253 claim 8 (a trait's generic method called outside its bound): the trait's form, 'Unification error ... Cannot unify', is walk's form of a type error, built by the team ("as the team's code did"). The object's form is not, though the entry does not say so: the skeptic's capture is `** bug! Meet(Int, Shape) not a singleton: []` (`rung-walk-trait-method-bounds/SKEPTIC.md`, `SkFail*`), an `InterpreterBug` where a type error is due, as R-471 records for the `Object` bound. No row holds it (`ledger-find:not a singleton`: R-96, R-471, R-1133, R-1134, R-1011, R-1082, none this case). A defect by R-471's own precedent: file it as a new row in section 4 of the ledger, or widen R-471 to an argument outside any written bound if the writer's read of the route (`abm.meetPut`) shows it is one; the entry keeps the verdict and the row.
  - F-274 claim 2 (the parameter check reads a type parameter as strictly below its bound): not a defect. Walk then compares the declared domains and refuses the pair by the No Duplicates Rule, the claim's own subject; the ordering is the condition that makes that second reading necessary. Keep it as a condition.
  - F-155 claim 5: above.
- **What goes with each part that moves** (`remains.md` section 1):
  - F-76 claim 6 (R-559) and claim 7 (R-487): neither is gated by F-76's tests (`*Comprises*`, `*CoverageReturn*` gate the coverage and the intersection typing); their rows hold their reproducers. Copy `rung-return-type-rule/decision-record.md` section 3 with claim 7 and section 4 with claim 6.
  - F-281 claim 4 (export check): no test of the list; its pointer F-287 goes with it. Claims 5 to 7 (imports): `compiler_tests/OperatorPrefixInfixImport` and `ImportExceptOverload` gate them (`rung-symbolic-check/REPORT.md`, the test table, tests (3) and (5)); move both, and copy the report's sections 1 and 3. Claim 8 (`selfComprised`): `ComprisesWhereFunctionalMethodChecker` and `XXXComprisesWhereFunctionalMethodBounds` serve it and claim 9 alike; copy them.
  - F-252 claim 17: nothing moves with it; F-26 already states it (below).
- **The checks of 2026-11-24 not read again** (`remains.md` section 6), each settled under its entry below: F-27, F-49, F-75, F-76, F-77, F-155, F-245, F-252, F-265, F-277, F-292, F-296.

## Where the map and the rules differ

- **F-403 claims 7 to 9 (giver, chunk integers) to F-26**: F-26's opening, the choice on declared domains, would not lead a searcher for "an imported api's operator joins the library's overload set" to it. Nor does F-155's or F-269's. The subject has a near home that does not yet exist: the overload set across imports. See the next item; this chunk's writer adds the claims there, not to F-26, and says so in `proposals.md`. The claims need one condition from their own report section that the giver's words leave out: the run that printed the values was on a filled cache; on an empty one, walk refuses the AplCore program at load, AplCore's `<` beside `StandardPartialOrder`'s, 'fails the Meet Rule' (`rung-boolean-equivalence/REPORT.md`, "R-184's own program, and the other programs"; R-342).
- **F-281 claims 5 to 7, "the checker: imports" (MAP: "a new entry")**: no FACTS opening names imports and overload sets (a search of the openings for "import" and "on-demand"). A new entry is needed. It can hold both paths in one subject, which overload set a unit's imports make, since P-181 asks the same set on both: F-281 claims 5 to 7 (on-demand imports once, `except`; R-813; R-814, both paths), F-155 claim 5's verdicts (P-181's one set; R-1181 for aliases; R-1147 for two imported declarations of one signature), and F-403 claims 7 to 9 (AplCore's `≡` and `≢` in one set with the library's, under walk). An opening of the kind "On both paths, a name's overload set holds every declaration of the name that a unit sees, its own, the library's and each imported api's" names what a searcher looks for. If the writer keeps the compiled claims alone in the new entry, F-403's claims still go there rather than to F-26.
- **F-379 claims 7 and 8 (giver, chunk integers) to F-252**: F-252's opening is about two declarations with static parameters of their own; a searcher for "a generic beside a plain pair at `ZZ64`" or "the number types as objects in the load check" is led by F-375's opening ("a generic declaration beside a plain one over an object type"). F-375 already holds every part of the claims: R-1044 (claim 4), the `ZZ64` pair (claim 5) and R-697 (claim 6), and the merger of the five number types (claim 9). The claims' home is F-375, where they stand; at most add that the two plain lists of R-697 include lists over the five number types, with F-379's example. Nothing is added to F-252.
- **F-416 claim 7 (giver, chunk classes) to F-419**: F-419's opening, a cyclic type hierarchy, would not lead a searcher for an undeclared operator in a chain. An opening naming both ("walk refuses at load a cyclic hierarchy and an undeclared operator") holds a second claim; the two change apart (`FTraitOrObject.visitTrait` against the chain operator's lookup). By the rule this is a new entry: "Under walk, an operator that nothing declares, used in a chain such as `x APPROX y`, is refused at load, with the compiled path's message", with `tests/UndeclaredChainOperatorWalk.fss` and `rung-front-end-build/REPORT.md`, "What changed and why, row by row". F-419 then stays as it is, and the plan's "F-419 to rewrite" holds only if the writer judges a shared opening acceptable; the writer says which in `proposals.md`.
- **F-245 claim 5 (walk's meet check skips symbolic operators, R-611) to F-281**: F-281's opening is the compiled checker's; a searcher for walk's skip is led by F-142's, which already holds it ("Symbolic operators, such as `+` or `||`, are skipped ..."). Its home is F-142; nothing moves to F-281.
- **F-252 claim 17 to F-26**: F-26 already holds it ("So a functional method of a generic trait or object is compared on its instance"). The move is a cut from F-252.
- **Receivers outside the chunk, for their chunks' writers** (not written here; noted for the judge's lines): F-72's opening covers F-76 claim 7 (a `comprises` clause for a generic subtrait). F-282's opening covers F-281 claim 4. F-377's opening ("casts `self` where the checker reads it as a listed type or as the self-type parameter") would not lead a searcher for "a generic declaration instantiated at an intersection type dies as it loads (R-559)"; nor does F-386's (a dotted call on an intersection). F-250's opening ("a `where` clause's trait constraint ... as a bound") covers F-281 claim 8 only in part: the claim is read outside the trait through `TypeAnalyzer.selfComprised`.
- **Fates "stays" that the rules turn to pointers**, each a sentence that another entry of the chunk holds: F-27 "Equal declared domains are refused" (F-274's claim); F-223's walk refusals, gated by the same `GenericBesidePlainSameDomain` and `GenericBesideGenericSameDomain` (F-274); F-80's and F-223's abstract-beside-concrete refusal (one home, F-223); F-174's claims 9 to 12, which restate the rows that F-75 (R-1048), F-50 (R-537), F-27 and F-252 (R-539) and F-257 and F-405 (R-779, R-780) hold; R-1134 stated in F-26, F-253 and F-405 (one home, F-405, the generic dotted methods); R-339 in F-291 and F-296 (one home); R-759's pair in F-274 and F-296 (one home).

## Each entry

### F-26 · reorganize
- Evidence F: "Two generic overloads whose static parameters agree in name, kind and bounds share one symbolic instance, even if their `where` clauses differ; no test or library declaration has such a pair (R-478)". R-478 is FIXED (`8f7e183d4`); its notes keep the `where`-clause case as unreached, "the team's TODO, `FGenericFunction.java:49-51`". So the entry cites a closed row for an open case. Settled: the team's comment marks it wrong ("TODO This is not quite right"), so by `resort.md` it is a defect with no row; the writer files a new row (section 4) or, since no test or library declaration reaches it, judges that it changes no decision and removes it, saying which. Either way R-478's number is cut.
- Ownership F: two subjects. "If the chosen declaration is generic and its instance takes an argument only by a conversion, walk converts the argument and dispatches the converted arguments again" and the next sentence answer a second question, dispatch after a conversion (the claims file's shape, C7 and C8). They change apart from the declared-domain choice. The map keeps them; no other entry owns them (F-55 is near). The writer keeps them, or splits them to a new entry; not a move to an existing owner.
- Settled: claim 5's row is R-780 (above).
- Comes in: F-252 claim 17 (already stated here, nothing added); F-403 claims 7 to 9 (their home is the imports entry, above). F-253 claims 2 and 3 are on this entry's subject; F-26 now points to F-253 for them and F-253 back to F-26 (the claims file's followup). One home for the dotted-method choice, F-26 or F-253, with one pointer.
- Rules: the opening carries a contrast and a limit ("where exactly one lies inside the other, not by the order in which they are written"); the main claim is the choice on declared domains. `Coercions.coercionFor` is a method name, kept.

### F-27 · reword
- Present meaning F: "Walk still refuses the valid example of the POPL 2019 paper" — "still" is a status word.
- Settled: the tests (above). Name them in place of "`GenericBesidePlain*.fss`, among others".
- Rules: "Equal declared domains are refused" is F-274's claim; a pointer. The opening, 289 characters, lists the two kinds of pair, which is what all claims share; it may stay so.

### F-269 · investigate
- Present meaning F: "It refused C4's former pair of `MAX` between an `RR64` and an `Array[\RR64,I\]`, in both orders, which C4 dropped when F-119's scalar extension took its place (R-341)" — history (the map's cut).
- Evidence U: "the check can refuse them beside the library's generic declarations, even where they are more specific than the library's" and "It refuses the `Matrix`-specialised elementwise `×` of `apl/mg/elemwise_nat_probe.fss` (F-155)". R-341, which held both, is FIXED by `c41c3d2b0` (climb batch 26, "Walk's load check reads a program's generic operators between an array and a number beside a self-typed group's own on their declared domains"); its closing note ran C4's `MAX` pair and a sized `Vector` `+` pair cold and warm, "all ran, rc 0". The probe's refusal was measured at climb batch 17 (`rung-walk-generic-pairs/REPORT.md` section 5, "its own pair passes; refused at its `×[\T extends Number, I\]` beside the library's `MultiplicativeRing.×`"), before that fix, and not since.
- The narrow question: under walk, on an empty caches folder at the base, does `explorations/apl/mg/elemwise_nat_probe.fss` load, or is it still refused at its `×[\T extends Number, I\]` beside `MultiplicativeRing.×`? If it loads, claims 2 and 4 go (R-341 holds them, closed); if it is refused, they stay with a new row, R-341 being closed. Until then the writer keeps both as they stand, with R-341's status said.
- Ownership F: claims 5 to 7 restate R-342 ("Walk writes a component to its cache before it runs this check, and skips the check on a component that it reads back" is the row's claim; "deleting the program's own cache entries does not bring it back" and "a test that depends on this check must run from an empty cache" its notes and workaround). Cut to the bare verdict, "a refusal appears only on a cold cache (R-342)".
- Consistency U: the same question as F-155's claim 4.
- Claim 1 ("only when the program declares two or more of that name") is consistent with F-403's AplCore run (AplCore declares seven `≡`, `explorations/apl/base/AplCore.fss`), and R-341's earlier notes ("one user declaration is not merged with the library's, two are"); with R-341 closed it has no open row. By P-181 a single declaration should join the set too; the writer checks whether that half is a defect with no row (`resort.md`, "A defect that names no row").
- Rules: "Detail: R-341 and R-342" — a closed row's number as a pointer.

### F-291 · reword
- Present meaning F: "A generic dotted method with one tuple-typed parameter runs (R-832, fixed since)" — a closed row's number with "since"; keep the property.
- Consistency F: "its test cost is F-292". F-292 merges into F-296, and its claim 1, the test run, is cut as history; after the merge the pointer reaches F-296, which will not hold a test cost. Cut the pointer, or point to the respelled tests in F-296.
- Rules: the opening holds two defects with their rows ("`()` fails whatever the bound (R-339), and so does a generic operator ... (R-1056)"); "(`Shell.java:378`)" is a line number — name `Shell.useCompilerLibraries()` and the pre-desugaring switch (F-296 owns them). Evidence passes: measured once, no gated test, both said; the report's sections exist.

### F-49 · reword
- Evidence F: "(the probe `FillBoxAny`)". The probe and its capture left the tree with `explorations/reviews/fill-overloads-ways/` (commit `84aef6a4f`, "Cleaning by kind"); the review's text keeps the result (`reviews/fill-overloads-ways.md`, "2. What each path does today, measured"). Walk's half was observed once by the probe `FillWalk`, gone the same way. State the evidence as "observed once by probes since removed; the review's section 2 records them".
- Comprehension F and consistency F: "The compiled checker refuses such a pair under the bound `Any`: a functional whose one parameter has a parametric type bounded by `Any` cannot be overloaded". Read with F-296's implicit bound `Any`, it says that an unbounded type parameter falls under that rule; F-174 says the opposite ("A type parameter with no `extends` clause, whose bound is also `Any`, is exempt"). Settled from the code: `OverloadingChecker.checkBoundAny` fires only where the static parameter's `extends` clause holds `Any` as written. The probe wrote `Filler[\E extends Any\]`; the trait's pair was refused "Invalid overloading of fill in trait Filler", by the overloading rules since an arrow is an instance of `E`, and the top-level pair by `checkBoundAny` (the review, section 2). Reword the claim to the written bound, or to the ambiguity refusal, and drop the general rule's words.

### F-50 · investigate
- Present meaning F: "as the model of the OOPSLA 2011 paper does, which the specification now states (F-174)" — "now", and a number in the opening.
- Evidence U and consistency U: "nor one whose domains exclude only through the exclusion rule and a bound, as the library's `CAP` on `ScalarRange[\I\]` beside `Range2D[\I,J\]` does". The example is false today: the library's ranges carry no static parameters (`Library/RangeInternals.fsi`, `ScalarRange`'s and `Range2D`'s `CAP`; no `ScalarRange[\` in `Library/`), and the checker count and the distance are 0 (F-53). The general claim meets F-277: the exclusion test now reads "each static parameter at the top of the two domains' meet as its declared bounds" (`TypeSchemaAnalyzer.meetEmptyWithBounds`, a third way in `OverloadingOracle.excludes`). The decision record of the specification rung found the checker taking the bound step for a named forced argument (`SkExclBound3`) and not through ancestors (`DifferMIE`), before that change (`rung-spec-overloading/decision-record.md`).
- The narrow question: does the compiled checker at the base accept the review's `DifferMIE` shape, two generic declarations whose domains exclude only through instantiation exclusion through an ancestor and a bound? Until it is answered, the writer keeps the general claim, cuts the library example as false, and says why.
- Rules: the plan says it stays, but its opening holds "(F-174)" and "now", so it is not kept.

### F-75 · reword
- Present meaning F: "a worker chose that width, and the curator has not decided it" — a status phrase. Mark the choice by a few words and its pointer (`rung-return-type-rule/decision-record.md` section 1, and `rung-return-rule-object/REPORT.md` for the object-domain width); the review queue names the item. "The equal-count scope and the comparison of kinds are the rung's choices" likewise takes its pointer (decision record, section 2).
- Settled: the stale item (above). R-542 FIXED: "(R-542, fixed; F-376)" — a closed row's number; keep the property and F-376.
- Claim 8 (the library: the two rules refuse no pair, F-53): the map keeps it; it is a pointer to F-53's value, which the rules allow.

### F-76 · reorganize
- Present meaning F: "Open: coverage refuses a pair when a declaration that it compares has static parameters (R-546)" — "Open:" is a status word; the bare verdict is enough.
- Ownership F: "a generic declaration instantiated at an intersection type dies as it loads (R-559)" (the compiled run time) and "The checker checks a `comprises` clause only at the closed trait's immediate subtypes, so a type in another component below a generic subtrait escapes it (R-487)" (the checker's `comprises` clauses) are on other subjects. Both stay in F-76's line, as sentences of their own, until the chunk comprises lands (receivers F-377 and F-72); see above on F-377's opening.
- Settled: claim 8 gone (R-547 FIXED). R-546, R-559 and R-487 are NEGATIVE-VERIFIED, agreeing with the entry.
- Rules: the opening holds two claims (the coverage check and the intersection typing) and a path into the specification.

### F-77 · reword
- Evidence F: "which walk mishandles (R-555, R-589)". Settled above: R-589 supports it; R-555 is CONTESTED.
- Rules: the opening holds a pointer and a second claim ("and the checker accepts its `seq` pairs by the rule for functional methods (F-80)"). The library's devices hold today (`Library/FortressLibrary.fsi`: `StandardMin`, `StandardMax`, `SequentialGenerator` and `FilterGenerator` exclude `HasRank`; `String` excludes `AnyMultiplicativeRing`; `TotalComparison` extends `StandardMinMax[\TotalComparison\]`).

### F-80 · reword (light)
- Every check passes. The plan has it rewritten only for R-570, whose sentence is already a bare verdict ("Unchecked: a pair that only an object expression provides (R-570)"), and the memo question is settled at the base. One rule finding: "It checks every operator, a symbol such as `+`, `<`, `||` or a subscript as well as a name of capitals such as `CAP` or a word such as `juxtaposition` (F-281)" restates F-281's claim with examples; the pointer alone serves. The abstract-beside-concrete refusal is also F-223's; one home. The writer may otherwise leave the line as it stands.

### F-245 · reorganize (merged into F-281)
- Present meaning F: "on climb batch 21's first run's code, the distance's 5, where that batch's base gave 191" and "Of the base's 186 errors beyond the 5, the library's known fixes clear 54 (F-276), the index bound 124 (F-278, P-156) and the exclusion test 8" — one run's breakdown, bounded to its batch since 2026-11-24 (the stale finding is met).
- Ownership F: the counts are F-53's subject and the run's; the lasting claim, every operator checked, is F-281's own claim 1.
- The map's moves, by the opening rule: claim 2 is F-281's already; claim 5 goes to F-142, not F-281 (above); claim 7, the five reports, serves claim 1 and goes with it; claims 1, 3, 4 and 6 are the map's cuts.
- Citers: F-142 (in the chunk: keeps its own measurement, below); F-81, F-276 and F-278 (chunk arrays) cite F-245 for the 191-run's breakdown, which the merge cuts. `record.py merge` will repoint them to F-281, which will not hold the breakdown: list them under "FACTS and POSITIONS, for the applier", each to cut its "F-245" (F-278 and F-276 state their own counts). No ledger row and no live file cites F-245 (the batch records `CLIMB-BATCH-19.md`, `CLIMB-BATCH-21.md` and `climb-batch-21/RECORD.md` are finished records and keep their citations).

### F-265 · reword
- Scope F: the opening carries R-471's claim with a status word: "under walk, an argument whose type is a tuple, `()` or an arrow, at a parameter whose type is a type variable bounded by `Object`, stops the program with an `InterpreterBug`, not a type error (R-471, open)". The entry's own claim is the library's bounds; the stop is the row's.
- Ownership F: the stop's route ("walk installs a written bound before it unifies the arguments") is R-471's notes.
- Settled: the library's claim reproduces (`git grep -nE '\[\\[^\\]*extends +Object' -- Library ProjectFortress/LibraryBuiltin` prints nothing; the six `extends Any` functions are in `Library/FortressLibrary.fss`; `SpecData/examples/basic/Fun.Decl.fss` and `ProjectFortress/other_compiler_tests/Go1a.fss` exist). The walk stop: above. Evidence kind to state: the library half read in the tree; the stop observed once by a probe that is gone, its route read in the code.
- Rules: line numbers (`Library/FortressLibrary.fss:33-72`, `Fun.Decl.fss:19`, `Go1a.fss:15`).

### F-277 · reword
- Present meaning F: "a batch's default that the curator has not decided (F-225)" — a status phrase; mark it as the batch's choice with its pointer. "With the full check on, the 8 pairs ... clear (191 to 183, no library line), and the count stage under it is 98" — the map's cut (history); P-157 holds why.
- Ownership F: the same run's counts.
- Settled (stale "cites a thing that is gone"): not gone. `FunctionalMethod.ast` is the member `ast()` of `compiler/index/FunctionalMethod.java`, and the checker's own comment writes it so (`OverloadingChecker.scala`, above `exclusionArrows`); the scout read it as a file. The writer may write "`FunctionalMethod`'s `ast`" to avoid the misreading.
- Rules: R-786 and R-713 are CONTESTED; their behaviour stays as a limit, marked contested.

### F-281 · reorganize (split; takes F-245)
- Comprehension F: "So the distance stage is the full check of F-245" — its referent is a run that the merge cuts.
- Ownership F: four subjects: the operators checked (its own), the export check (claim 4, to F-282, kept until export lands), imports (claims 5 to 7, the new entry above), and `selfComprised` (claim 8, to F-250, kept until comprises lands). Claim 9 ("such a program also compiles ...") stays and leans on claim 8: word it to stand alone, as the plan says.
- Rules: "(`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:828-831`)" is a line number; name `isCheckedName`. Claims 2 and 10 are the map's cuts (F-53's values; the referent above). R-812 FIXED: "(R-812, fixed; F-384)" — a closed row's number; keep F-384.

### F-292 · reorganize (merged into F-296)
- Present meaning F: "`ant testQuick` on rung B's tree, without the batch's other rungs' tests: library 86, othercompiler 263, compiler 1318, no failure" — one landing's run.
- Evidence F: "the 23 `.test` files that import `CompilerSystem` pass" — no `.test` file of `compiler_tests/` names `CompilerSystem`, 27 `.fss` do (`grep -l`); and "`XXXImplicitBoundAny` promoted to `ImplicitBoundAny`" names a file that is gone by design. Both are in claims 1 to 4's history, which the map cuts.
- Ownership F: one landing's tests under F-296's bound.
- Settled: the respelled tests exist (`XXX6bu.test`, `XXX6bv.test`, `XXXInferCallArgumentControls`, `ImplicitBoundAny`; `XXXOverrideGenericReturnTypeNotSubtype.fss` and `CoercionGenericFnCompiledRungC.fss` write `T extends Object`; six compiled tests write `where [\E\]` today, the entry's "four `comprises` tests" among them).
- A live file cites it: `explorations/coordinator/tools/orientation/regression/key.md:172` ("Evidence. F-145, F-147, F-400, F-292; ...") cites it for claim 5 (an `override` that overrides nothing under `Any`). That claim moves to F-296: `repoint.md`, to F-296. F-291 cites it in FACTS (above). The batch records `CLIMB-BATCH-22c.md` and `CLIMB-BATCH-35.md` are finished and keep their citations.

### F-296 · reorganize (takes F-292's claims 4 to 7)
- Present meaning F: "The No Duplicates Rule now refuses `g[\T\](a: T)` beside `g(a: Any)` on the compile command too (R-759)" and "R-339 is reached and stays open; R-832 is fixed since" — status words and a closed row.
- Evidence F: "the twelve commands of `Shell.java:411-469` that call it". The twelve named commands do call `useCompilerLibraries()`, but their calls run from line 415 to 471, and `help` and `expand` call it too (`Shell.java`, the command dispatch). Cut the line range; say "every named command of `Shell` but `walk`, `junit`, `test` and `typecheck-old`" (the dispatch's eighteen names), or keep the twelve as "among them".
- Rules: line numbers (`Shell.java:378`, `CompilerBuiltin.fsi:37`, `:55`, `:61`; the three prelude declarations hold as cited). R-759's pair is also F-274's; R-339 also F-291's: one home each.

### F-142 · reword
- Present meaning F: "Checked, they would refuse only `EmptyString`'s `||` at load, which one declaration clears (R-611; F-245, measured at `d212b2c1f`)". The one declaration is in the library now (`Library/String.fss`, `EmptyString`'s `opr || (self, _:EmptyString)`; R-611's notes; F-276's known fixes). Say so: measured at `d212b2c1f`, and the meet it named is since declared. The pointer to F-245 goes (the merge cuts that claim); the measurement stays here as this entry's own evidence, with its source, `perf-probes/symbolic-operators/REPORT.md` section 1.5, "Walk's check" (which F-245 cited).
- Takes F-245 claim 5's home (already stated here).

### F-145 · reword
- Every check passes. Rules: "The compiled checker covers the same way, within the same bounds, except that where the abstract method or a body below it has static parameters of its own, it does not split the parameter types, so it refuses an object whose cover needs a split (R-725)" restates R-725's claim; the bare verdict serves. "Walk's `override` check at load is F-147's, and its check of the Meet Rule for Functional Methods is F-142's" are sibling back-pointers that no claim of the entry needs. The search limits hold in the code (`OverloadedFunction.OVERLAP_STEPS` 10,000, `OVERLAP_PARTS` 4,096).

### F-147 · reword
- Evidence F: "This is the traits chapter's "strict subtype" (`Specification/basic/traits.tex:585-589`)". Those lines now hold the inheritance sentence; the strict-subtype rule is in the section "Method Declarations" (now `:673-677`). Name the section.
- Rules: "(R-614, R-649; `AbstractOverrideUndefinedWalk`, ...)" — two FIXED rows; the test is the evidence, so the numbers go. "There it accepts an `override` over an inherited declaration whose parameter types mention a static parameter and differ from the `override`'s (R-693, R-1214)" restates the two rows; a bare verdict serves.

### F-252 · reorganize (split)
- Evidence F: claims 12 and 14, settled above (observed once; the skeptic's section).
- Comprehension F: "So `o[\T\](x: P[\T\])` beside `o[\T\](x: Q[\T\])`, with `trait P[\T\] excludes { Q[\T\] }`, excludes at one `T`, though a type that extends `P[\ZZ32\]` and `Q[\String\]` has both" reads as a defect; it is the step that the next sentence withdraws (above).
- Ownership F: claim 17 is F-26's (already there); the exclusion and withdrawal rules (claims 4 to 7, 12, 15) share F-258's subject, exclusion over the whole parameter type. The map keeps them here; the writer keeps one statement of each rule and a pointer in the other.
- Comes in: F-379 claims 7 and 8, whose home is F-375 (above).
- Rules: R-787 and R-539 sentences are near bare. The report pointer "section 1, "R-373", and section 9" names a heading as it stands.

### F-253 · reword
- Ownership F: "Among the receiver's overloads, where one of two is a generic dotted method and exactly one of their declared domains lies inside the other, walk chooses the inner one, except for two generic dotted methods whose bounds differ only in the api of a type of one simple name, of which the object's is kept (R-1134, F-405)" is dispatch on declared domains, F-26's subject, and R-1134 is stated in three entries. The map keeps it; one home with pointers (above).
- Settled: claim 8 (above). Its message for the object omits the `** bug!` that the skeptic's capture shows.
- The pointer to F-248 stays as at the base; `record.py merge` repoints it when the chunk inference lands (the plan's head).

### F-257 · reword
- Ownership F: "The load check reads a pair on its declared domains where its parameter-by-parameter check refuses the pair and both declarations have static parameters of their own, or one has them and the other is a plain declaration or a generic trait's functional method that declares none of its own (F-252, F-27, F-318), and where that check finds a plain declaration inside an own generic's declared domain excluding at object types alone (F-375)" restates the scopes of four entries. The messages are this entry's subject; the scope is a pointer.
- Rules: R-539 and R-779 are named for the words "not found", a few words each; they stay.

### F-258 · reword
- Comprehension F: "(`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:935` at `a93fb3bfd`)" and four more line citations at commits make the mechanism hard to read; the methods (`domainsExcludeTogether`, `excludesAtMeet`, `mayBeEqual`, `meetParams`, `OverloadingOracle.excludes`, `TypeSchemaAnalyzer.emptyED`, `subtypeED`, `meetEmptyWithBounds`) all exist and carry it.
- Rules: line numbers; R-786 is CONTESTED (mark it); R-787's and R-788's sentences restate their rows' examples ("as `g[\T\](x: Box[\T\], y: ZZ32)` beside `g(x: Box[\ZZ32\], y: Any)`"). "`subtypeED` shows all 691 meets the count stage tests empty" is a count from one measurement: say on which tree, or cut it if it changes no decision.

### F-274 · reword
- Ownership F: "and so does the compiled checker, 'There are multiple declarations of g with the same parameter type: T' (R-759; ...)" — the checker's refusal of the same pair is also F-296's and is F-223's subject. One home.
- Settled: claim 2 is a condition, not a defect (above).
- Rules: R-759 is FIXED; its test is the evidence (`compiler_tests/XXXNoDuplicatesRuleUnboundedBesideAny.test`), so the number goes.

### F-275 · reword (opening)
- Every check passes, and the plan has it stay. Its opening fails the rule: "and refuses the pair unless that instance stands for every instance that applies" is the entry's second claim, the limit that the body states. An opening of the kind "Under walk, the load check reads the Return Type Rule for two nested declarations with static parameters of their own at one instance of the outer one" carries the names. The body needs nothing else.

### F-318 · reword
- Present meaning F: "and with `Number`'s `comprises` clause removed, in a scratch copy before F-324 removed it from the library, walk loads and runs `BooleanOps`, `ArrayScalarExtension`, `ArrayOperatorsBesideLibrary` and `extendNumber`" — the map's history cut (the gate runs those programs on today's library). "now loads and runs one of two fitting declarations (R-893)" — "now".
- Rules: the opening holds a second claim ("`self` of a self-typed trait read as `C[\X\] & X` in the exclusion test"). R-894 is CONTESTED: mark it. R-999 and R-1221 (NEGATIVE-BOUNDED) are bare.

### F-375 · reword
- Present meaning F: "the curator has decided none of them" — a status phrase. Mark each choice by its actor and a pointer (`rung-walk-value-bound/REPORT.md`, its decisions); no row of class `deliberate` holds them (a search of the ledger's class cell); the review queue holds the worker's (`review-queue.md:277`). "Walk's suite loads every pair that it loaded before, and none of its expected-failure tests moves ..." is the map's history cut.
- Settled: "a `comprises` clause is not read (R-550's pair at `ZZ64`, fixed ...)" is the coordinator's choice, stated in the same entry, a limit and not a defect; R-550 is FIXED, so its number goes unless as evidence. R-998, R-1058 and R-997 are FIXED: their numbers go, the properties stay.
- Takes F-379 claims 7 and 8 (above): already here.

### F-405 · keep
- Every check passes. The plan has it stay; its opening is one claim in the subject's names, with no number; it holds no line number (`Constructor.java`, `genericKey` are a file and a method); its defects are verdicts with their rows in a few words (R-1139's sentence is the row's case without its example); no claim comes to it or leaves it. It is the home for R-1134 that F-26 and F-253 should point to.

### F-419 · reorganize
- Every check passes on its own text (`FTraitOrObject.visitTrait` holds the message; the three tests exist).
- Comes in: F-416 claim 7 (giver, chunk classes). Its home by the opening rule is a new entry (above). If the writer makes the new entry, F-419 stays as it is.

### F-155 · investigate
- Scope F: the opening holds three claims ("are refused at load, and two generic ones load; a rank-specialised declaration beside an index-generic one loads where it lies inside it").
- Evidence U: "The rank-specialised `×` of `apl/mg/elemwise_nat_probe.fss` passes its own pair, then is refused beside the library's `MultiplicativeRing.×` (R-341)" — the question of F-269. The `h` pair: settled above (observed once). The `k` pair ("loads and dispatches") has the same kind of support: the old-against-new table of `rung-walk-generic-pairs/REPORT.md` section 5, no test; say so.
- Ownership F: claim 5, two imported apis, goes to the imports entry with its verdicts (above).
- Consistency F: "(R-341)" without its status: R-341 is FIXED (the stale finding).

### F-174 · reword
- Evidence F: "Detail: `Specification/advanced/overloading.tex:134-150` and `:531-674`". The lines hold the text today, but they are line numbers; name the sections, "Principles of Overloading" and "Declarations with Static Parameters".
- Ownership F: claims 9 to 12 restate the rows that other entries hold, e.g. "In R-779 and R-780, walk fails on two generic functional methods one of whose declared domains lies inside the other's: in a trait or object without static parameters it refuses them at load, and in a trait with static parameters it stops with an error when an extending object's first instance is made." Appendix I's entry names the sets; the entry gives each as a bare verdict with its row.
- Rules: R-398 and R-534 are FIXED: "(R-398, fixed)", "walk since R-534's fix" — the numbers go, the properties stay. The `checkBoundAny` sentence agrees with the code (the written `extends Any` only).

### F-223 · reword
- Scope F: the opening holds two claims and a detail: "is the papers' non-strict rule, and the compiled checker applies it, to functional methods wherever their `self` parameters stand, abstract ones included".
- Ownership F: "Walk refuses at load such a pair of two generic declarations ... it refuses too a generic declaration beside one whose parameter types are its bounds", gated by `tests/GenericBesidePlainSameDomain` and `GenericBesideGenericSameDomain`, is F-274's claim with F-274's tests; a pointer.
- Rules: "as in the type group's papers of 2011 and 2019 (P-26)" gives the team's later word as the reason, which `record.md` forbids; the ground is the papers' rule itself.

## For the writer, beside the entries

- `repoint.md`: `explorations/coordinator/tools/orientation/regression/key.md:172` cites F-292 for the `override` under `Any`; it should cite F-296.
- `repoint.md`, "FACTS and POSITIONS, for the applier": F-81, F-276 and F-278 (chunk arrays) cite F-245 for the 191-run's breakdown, which the merge cuts; each cuts its "F-245".
- The ledger: a new row for F-253's object form (or R-471 widened); a new row or a removal for F-26's `where`-clause case (R-478 closed). For the ledger pass, not this chunk: R-471 has no reproducer and its probe is gone.
- For the skill writer: none found false. The claims file's followup on `revival-changes.md` ("Walk chooses by declared parameter types ... It compares declared domains where one lies strictly inside the other") is broader than F-26 but not false: for two plain declarations the declared domain is the instance.
