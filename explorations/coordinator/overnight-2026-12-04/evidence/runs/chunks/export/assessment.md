<!-- The assessment of the re-sort's chunk "export" (29 entries of FACTS), night of 2026-12-04: the settlement of each item that plan.md, remains.md, the map's section 8 and the checks of 2026-11-24 raise, each failing check with its quoted passage, and each claim where the map and resort.md differ; written before any rewrite, for the writer of the clarity workflow's re-sort mode. -->

# Assessment of the chunk "export"

Base: `main` at `832988d7c`. Rubric: `explorations/reviews/revival-record-synthesis.md`, "For Claude: assess all FACTS, rewrite only failing entries"; `.claude/skills/coordinator/references/record.md`, "What an entry is"; and, since the folder holds `plan.md`, `tools/record-clarity/resort.md`, "The assessor's part", which holds where they differ. Every settlement below comes from a bounded read of the record, the ledger, the code, a test, a tool or a report. Nothing was run.

Marks: P pass, F fail, U unresolved, in the order scope, present meaning, evidence, comprehension, ownership, consistency. A check that passes has no line below; each fail has its quoted passage.

## Summary

| Entry | Map | Sc | PM | Ev | Co | Ow | Cn | Disposition |
|---|---|---|---|---|---|---|---|---|
| F-42 | rewritten | P | P | P | P | F | P | reorganize (claims 2, 3 cut; a line number) |
| F-43 | stays | P | P | P | P | P | P | reword (rules: opening with two claims, a line number, a closed row's number) |
| F-53 | rewritten, takes F-54 | P | P | F | P | P | P | reorganize (takes F-54 and F-66's faults) |
| F-54 | merged into F-53 | P | P | F | P | F | P | reorganize (merge) |
| F-63 | rewritten | P | F | F | F | P | P | reword |
| F-65 | rewritten, takes a claim | P | P | F | P | P | P | reorganize (takes F-94's claim 3) |
| F-66 | not about the tree | P | P | F | P | F | P | reorganize (remove, after its citations are repointed) |
| F-231 | rewritten | P | F | P | P | F | P | reorganize (claim 4 cut) |
| F-232 | rewritten | P | P | P | P | P | P | reword (rules: a limit in the opening, line numbers, a closed row's number) |
| F-235 | rewritten | P | P | P | P | F | P | reorganize (takes F-365's claim 7, against the map) |
| F-236 | stays | P | P | P | P | P | P | reword (rules: opening with two claims) |
| F-240 | rewritten | P | F | P | P | F | P | reorganize (history cut) |
| F-254 | merged into F-370 | P | F | P | P | F | P | reorganize (merge) |
| F-266 | rewritten | P | P | P | P | F | F | reorganize (restated rows out, claim 3 cut) |
| F-282 | split | P | F | P | F | F | F | reorganize (split to F-286) |
| F-286 | rewritten, takes parts | P | P | F | P | P | P | reorganize (takes four parts; opening widened) |
| F-287 | split | P | P | P | P | F | P | reorganize (split to F-286) |
| F-288 | split | P | P | P | P | F | P | reorganize (split to F-286; claim 2 cut) |
| F-289 | merged into F-111 | P | P | P | P | F | P | reorganize (merge; claim 3 kept, a tool cites it) |
| F-290 | rewritten | P | P | P | P | P | P | reword (rules: counts and a limit in the opening) |
| F-294 | stays | P | P | P | P | P | P | reword (rules: line numbers; R-844's choice unmarked) |
| F-297 | split | P | P | P | P | F | P | reorganize (split to F-286; claim 6 cut) |
| F-334 | rewritten | P | P | P | P | F | P | reorganize (claim 3 to a pointer; claim 6 kept, against the map) |
| F-370 | rewritten, takes F-254 | P | P | P | P | P | F | reorganize (takes F-254) |
| F-408 | rewritten, takes claims | P | P | P | P | P | P | reorganize (takes F-73's claim 3; opening) |
| F-108 | rewritten | P | P | P | P | F | P | reword (opening restates R-430) |
| F-111 | rewritten, takes F-289 | P | F | F | P | P | P | reorganize (takes F-289; claim 3 false today) |
| F-295 | rewritten | P | P | P | F | P | P | reword |
| F-354 | rewritten | F | P | F | P | F | P | reword |

Counts: keep 0, reword 9, reorganize 20, investigate 0. No entry meets "The assessor's part" for `keep`: the three that the map keeps as they are (F-43, F-236, F-294) each break a rule of the entry's shape (an opening with two claims, or a line number), and every other entry has a claim that comes or leaves, a line number or a restated row. Every flagged item settled by a bounded read; the three points left open (end of this file) are kept as they stand and none blocks a rewrite.

## The entries to rewrite

All 29, in the chunk's order: F-42, F-43, F-53, F-54, F-63, F-65, F-66, F-231, F-232, F-235, F-236, F-240, F-254, F-266, F-282, F-286, F-287, F-288, F-289, F-290, F-294, F-297, F-334, F-370, F-408, F-108, F-111, F-295, F-354.

## Where the map and the rules differ

1. **F-66, removed whole by the map.** Live files cite it: POSITIONS P-39 ("the faults that F-66 names"), `.claude/skills/coordinator/references/sources.md:48` ("F-66's clause"), `review-queue.md:761` and `:763` (item 403), and F-53's claim 6. By `resort.md`, a claim that a live file cites is moved and the citing line repointed, not removed. Its claim 5 (the three red faults) goes into F-53's sentence that now points to it; P-39's pointer goes to `repoint.md`, "FACTS and POSITIONS, for the applier", F-66 to F-53. Its other claims are the gate's procedure, which `coordinator/climb-batch-workflow.md`, "The checker count, and a rung whose test is that stage", holds word for word; they may go.
2. **F-289's claim 3, cut by the map.** `explorations/coordinator/tools/distance/run.sh:33` cites F-289 for it: "setting gave 685 errors on climb batch 22's code, 580 on the bound Object (F-289)". It moves to F-111 with the merge, scoped to climb batch 22's code, and run.sh's line goes to `repoint.md` (F-289 to F-111). It changes a decision: whoever would run the distance under another setting.
3. **F-334's claim 6, cut by the map as F-53's value.** It is claim 1's observed evidence: the sort it replaced crashed in `value object Char` ("Comparison method violates its general contract!", R-929), and the distance now checks `Char` to its end (`rung-checker-partial-order/REPORT.md` sections 1, 8). `PLAN.md:682` and `review-queue.md:759` (item 403) cite F-334 for that closure. Keep it in F-334 as evidence.
4. **F-365's claim 7, sent to F-65 by the map.** F-65's opening names the trait table's `parents` and `excludesClause`; the arrow-type memo is `TypeAnalyzer`'s `normalizeArrowTypeMemo`, per analyzer (switch `fortress.analyzer.normalize.arrow.cache`, `TypeAnalyzer.scala`). F-65's opening could cover it only by holding a second claim. F-235's subject is the analyzer's memos and its claim 2 is the rule that this memo meets ("each memo's key holds every input its answer reads"). Send it to F-235, whose new opening names the arrow-type memo; `proposals.md` says why it departs from the map.
5. **F-94's claim 3, sent to F-65.** It fits F-65 only once F-65's opening states what its claims share: the trait table's memos of answers that depend only on the table. The ground memo (`cacheGround`, `fortress.analyzer.ground.cache`, `TraitTable.scala`) is that: "every analyzer over the table shares it". It is not F-235's exclusion memo (`sharedExclusions`, the lines below it). The claim's "keeps the count stage within its 900-second limit" is a measurement of climb batch 13b (387 s against 900 s, R-688's notes): scope it so. R-688 is FIXED: cut its number, keep the property and the count stage as its test.
6. **F-73's claim 3, sent to F-408.** F-408's opening names no coercion. A reader who searches "Ambiguous coercion" or a coerced declaration's rank is led there only if the new opening names coerced declarations ("chooses among a call's declarations, coerced or not, ..."). The writer words it so, or gives the claim a new entry.
7. **The four parts sent to F-286** (F-282 claims 5 to 8, F-287 claims 2 and 4, F-288 claims 4 and 5, F-297 claim 2). F-286's opening is about `String` alone; none of the four is about `String`. Its new opening must state what all its claims share: the library's apis state their components' members at the components' headers, and the export check finds no difference. `String`'s 14 abstract members become a claim of the body. F-288's part is `CovariantCollection`'s api, so the opening says "the library's apis", not `FortressLibrary.fsi` alone.
8. **F-42's claims 2 and 3, cut.** The rule agrees: claim 3 is F-53's claim 3; claim 2 is held by `climb-batch-workflow.md` ("A fix can raise it, because the checker stops checking an api at its first errors") and P-39. `fortress-repo/references/sources.md:812` cites F-42 for claim 1 only.
9. **F-297's claim 6, cut.** No live file cites it (`sources.md:912` cites F-297 for the getter matched by a field, claim 4). The decision looked for: a worker editing an api member decides by the library's rule (F-286) and the export check, not by the list of the 12 that rung A added or the prelude's 85.
10. **F-240's claims 2 to 5, cut.** Each is a past gate's time or a cause of a past change. `sources.md:1101` cites F-240 for the count stage's range of seconds, which claim 1 and its load rule (claim 7) still serve; the record-landing tools cite F-240 for the gate's figures, which claim 1 holds.

## Ledger rows that name entries of this chunk

A row never points to an entry, so the writer rewrites each: R-430 (F-108, F-232), R-399 (F-53, F-254), R-308 (F-53, F-289, F-290), R-1172 (F-290), R-833 (F-290), R-1113 (F-334). Where the row needs the entry's substance, it says it in words. R-430's notes need "three JVM flags fix the order for a given library" and "`_WrappedFValue` can hash by identity" said in words.

## Each entry

### F-42 · reorganize
- Settled (check: cites a thing that is gone): at the base F-53 says "each unit stops at its first failing checker stage", so the pointer for the early return holds again. The claim holds by reading: `StaticChecker.checkCompilationUnit` returns after `TypeWellFormedChecker`'s errors before `OverloadingChecker` runs, and after its errors before the export check. The distance stage's header says "every stage of every unit run whatever the earlier stages reported" (`tools/distance/run.sh`).
- Ownership F: "So clearing an early error can raise the checker count, which sees only the errors before each unit's early return (F-53). The distance runs every stage of every unit whatever the earlier stages reported, so these errors are not hidden from it." Both are other homes' (item 8 above).
- Rules: a line number, `StaticChecker.java:268-279`: name `StaticChecker.checkCompilationUnit`. "its opening section" names `perf-probes/nat/zero.md`'s first section, which exists.

### F-43 · reword
- Settled (map section 8, F-43's "memo's hidden errors" with no row): gone at the base (R-562 FIXED). Claim 7, "The exclusion test also reads a self-typed trait's own signatures, which the key does not hold", is a limit, not a defect for a new row. `pilot-2/f43-settled.md` section 2 reads it in the code: the exclusion arrows (`exclusionArrows`, added by `64fa505c4e`) are outside the key, and no pair of contexts that reaches it could be built. Neither the specification nor the team's design asks for a memo, so the case is a limit, kept with its evidence. `tools/checker-count/run.sh:47` and `tools/distance/run.sh:42` cite F-43 for this sentence: keep it.
- Rules: the opening holds two claims, "reuses a "valid" verdict only between contexts with the same key, and the gate's checker count and distance run with it off". A line number, `OverloadingChecker.scala:79`: name `cacheOverloadChecks`. "(R-562)" is a closed row; the entry names its reproducer `XXXFunctionalMethodMeetJoinOfClosedTraits` as its test, so cut the number and keep the property.
- For the coordinator, not this chunk: `coordinator/climb-batch-workflow.md:256` says "The overloading checker's memo is off in the stage, since it hides 27 to 35 errors depending on build order", which F-43 and R-562 (FIXED) make false; the count stage's own comment (`checker-count/run.sh:44-47`) gives the present reason.

### F-53 · reorganize (takes F-54, and F-66's claim 5)
- Settled: climb batch 37b's is the last landed gate (the newest `compile-ladder/climb-batch-*/gate/`). Its `checker-count.txt` reads `#total 0`, `#crash none`; its `distance.txt` `#total 0`, every `#kind` 0, `#crash none`; `compile-ladder/gate/distance-sites.tsv` holds only its header. The `coordinator` skill's `references/batch.md` has "The checker count and the distance".
- Evidence F: "and nothing crashes (F-233)". F-233 is about a block's local functions; the support is `checker-count.txt`'s `#crash none` line. Cite that table.
- F-66's removal: "the count stage can still turn the gate red on the faults that F-66 names, such as a crash that no rung listed (P-39)". State the three faults in words from `climb-batch-workflow.md`'s checker-count section: a crash line that no rung declared (`expectedCheckerCrash`), a stale shadow, a table with no total. P-39's pointer to F-66 then moves to F-53.
- Claim 4, "checks `value object Char` to its end, with no crash (F-334)": holds by `distance.txt`'s `#crash none`; keep the pointer to F-334 for what closed the crash (item 3 above).

### F-54 · reorganize (merged into F-53)
- Settled (map section 8: whether its pointer to F-233 is unsupported as F-53's is): yes, the same. "and the `FortressLibrary` component to its end too (F-233)": the support is `distance.txt`'s `#crash none`. Evidence F on that passage.
- Ownership F: "F-53 gives the last gate's total." The entry repeats F-53.
- Claim 1 holds: `classify.py` and `table.py` exist; at 37b `distance.txt` holds no `#class` row. F-53's opening, the distance and the count at the last gate, covers it: F-53 already says that the distance classes the errors by root cause. A line number, `table.py:112`: cut. `review-queue.md:763` cites F-54: `repoint.md`, F-53.

### F-63 · reword
- Settled (its reason for the abstract pair): the report's reason, that the component's `String` defines neither `split` method, is stale. The component's trait now declares both without a body (`FortressLibrary.fss`, `trait String`), and F-286 gives the library's rule: the api writes `abstract` on a member that the component's trait leaves without a body. The form holds; the entry states no reason of its own beyond "the specification's export rules (the report's Decisions)".
- Settled (`QQ`): the tree's api has `comprises { ... }` (`FortressLibrary.fsi`, `trait QQ`), as the entry says. The report's `{ AnyIntegral, ... }` is history.
- Settled (the `Condition.map` error's ground): the report's Decisions gives two reasons for `Condition[\G\]`: it is the component's own type, and the export check compares return types for equality. The error itself ("For map", two errors in base-P) was seen only under rung P's checker relaxation, which stopped and did not land (the report's Summary and its correction). Its probes are gone, so its message is not read again; the entry needs only the reasons.
- Evidence F: "otherwise it is read from the export check's comparison of return types, and no test gates that edit". False in part: the count and distance stages run the export check over `FortressLibrary` to its end and read 0 (F-53). The export check asks the api's own header, return type included (R-834), so another return type would be refused. That is read in the code, not measured.
- Present meaning F and comprehension F: "In their earlier forms, the pair declared twice and `List`'s `zip[\F\](other: List[\F\])`, the checker refused the api (measured). The other repairs tried, the plain pair kept once and a `zip` narrowed to `ZeroIndexed`, read the same count". The referents are the rung's measurement at count 103 on 2026-09-22: the 2 duplicated `String` declarations and the `List.zip` error gone (the report's "The recorded pass"), and "Both choices read 103" (Decisions). Say "rung L's count stage" or cut the second sentence; the choice between the forms was made by the export rule, not by the count.
- Settled (R-355, R-357, map section 8): R-355 is FIXED and about `PureList.fsi`'s `List` header, not `zip`. R-357 is `IntMap`'s clause, R-354's sibling, not `QQ`. F-63 need not name either. Its pointer to F-64 for R-354's refusal holds.
- Consistency P, with a note: claim 1 ("abstract") overlaps F-286's claim 1, whose 14 include `split` and `splitWithOffsets`, and they agree. Once F-286 owns the api's abstract members, F-63 keeps "once" and points to F-286 for "abstract".
- Rules: the opening holds four claims (the pair, `zip`, `Condition.map`, `QQ`); it states what they share instead. Line numbers `FortressLibrary.fsi:1015` (correct at the base) and `:399`: cut.

### F-65 · reorganize (takes F-94's claim 3)
- Evidence F (cites a thing that is gone): "`FORTRESS_ANALYZER_CLAUSES_CACHE=false` turns it off." No source, script or tool holds that name; the code reads the JVM property `fortress.analyzer.clauses.cache` (`TraitTable.scala`, `cacheClauses`). Fix it to `-Dfortress.analyzer.clauses.cache=false`.
- Incoming: item 5 above (widen the opening); F-365's claim 7 goes to F-235 instead (item 4).

### F-66 · reorganize (remove, as the map says, once its citations move)
- Settled: no `#stopped` sentence is left at the base. The title's `gate/checker-count.txt` reads as `compile-ladder/gate/`, which holds `distance-sites.tsv` and `suite-compiled.tsv`. The table lives under `compile-ladder/climb-batch-<N>/gate/` (37b's exists). Evidence F: "The checker-count stage's table, `gate/checker-count.txt`".
- Ownership F: the entry is the gate's procedure, held word for word by `climb-batch-workflow.md`: "`checker_compare` is red only on a crash line no rung declared, a stale shadow ..., or a table with no total".
- The decision that removal would lose: whether a gate is red on the count stage. P-39 rests on it. Item 1 above moves claim 5 to F-53 and lists the four citing lines for `repoint.md`.

### F-231 · reorganize
- Settled: `WalkerJUTest` exists with `HUGE_METHOD_LIMIT = 8000`. The generator splits `Walker.walk` by `WALKER_CASES_PER_METHOD` (`ScalaAstGenerator`, its walker comment), so "eight" is a derived count; the constant is the name to search for.
- Present meaning F: "The split, in order and with identical output, was measured on climb batch 15's code with the repair that lets the checker check a block's local functions (R-680; F-233), the two changes that climb batch 15b then landed, on an idle machine." Keep the measurement as evidence, scoped to climb batch 15's code. The repair chronology goes.
- Ownership F: "about 95 % of the time that remained was the solver reducing formulas again, which its memos now answer (F-235)". This is F-235's subject; the map cuts it.
- Rules: the opening holds a second claim that is history: "as one method it ran interpreted and took most of the checker's time".

### F-232 · reword
- Rules: the opening holds a limit: "except at inference variables, walk's wrapped values and the nodes that hold them". Line numbers `build.xml:698-716`, `NodeFactory.java:1166-1184` and `_WrappedFValue.java:170-177`: cut. "since R-737's repair" names a closed row; the test `OmittedReturnTypeFromApi` is the evidence, so cut the number and keep the property.
- R-430 is the ambiguity message's row; it points to F-232 and goes to rewrite. The pointer to F-254 moves to F-370 with the merge (`record.py merge`).

### F-235 · reorganize (takes F-365's claim 7)
- Settled (check: "the solver's three memos are not all the checker's memos"): at the base the entry is scoped to the three. Its opening names them, and "Each memo" refers to them. The checker has other memos: `TypeAnalyzer`'s subtype, excludes, and normalize trait, var, tuple and arrow switches; `TraitTable`'s clauses (F-65) and ground (F-94's claim); `OverloadingChecker`'s (F-43). Scope passes.
- Ownership F: "A new memo of the checker follows the same rule." This is a rule for later work, not a property of the tree. The skill that every worker loads holds it (`fortress-repo/references/compiler.md:277`, item 5: "If the pass reuses an answer ... as a memo does, audit it on one full run"). Cut it, or make it a pointer to that skill.
- Rules: line numbers (`TypeAnalyzer.scala:601-621`, `:412-443`, `:994-1024`, `TraitTable.scala:150-156`, `:34-68`): name `cacheReduce`, `cacheExclusions` with `sharedExclusions`, and `cacheTypeCons`.

### F-236 · reword
- Settled: `MethodSizeJUTest` holds 12 `listed(` entries, the twelve named. `PLAN.md:499` cites F-236 for the methods that nothing runs: keep that claim.
- Rules: the opening holds two claims: "within HotSpot's 8,000-byte limit but twelve, and a misc-track test fails when that changes".

### F-240 · reorganize
- Settled (map section 8: the times not read against their files): 199 s is `climb-batch-37b/gate/distance.txt`'s `#seconds 199 FortressLibrary 128`, load at start 0.23 (`#machine`). 110 s is `reviews/batch-37b-review.md`'s process note, "about 110 s, alone". Climb batch 37's 196 s (123 s) at 0.58 is its `distance.txt`. Both hold. The distance's seconds are a row of its table, not file times; the source sentence should say so.
- Present meaning F: "From climb batch 22's gate to climb batch 26's it stayed between about 150 s and 180 s." The past gates' times and causes (claims 2 to 5) go.
- Ownership F: the twelve batch reviews in its Detail. Claim 8 keeps the sources of claims 1, 6 and 7 only.

### F-254 · reorganize (merged into F-370)
- Settled (map section 8: what `Library/FortressLibrary.fss:131` should hold): the declaration that leaves out its return type, `opr BIG LEXICO(g: Generator[\TotalComparison\]) =`, is at `:130` at the base; `:131` is its body. R-737's notes give `:130`. The claim is history (claim 5, cut), and the line number goes in any case.
- Present meaning F: "the error at `Library/FortressLibrary.fss:131` (`BIG LEXICO`'s omitted return type), which came and went with that order, is gone from both stages".
- Ownership F: F-370 owns the wider rule. F-370's opening ("takes each type that a component's declaration leaves out from the exported api's declaration of it") leads a reader to claims 1 to 3. Claim 4 restates F-232's claim 6; in F-370 it can be a condition with a pointer to F-232.
- Live citations: ledger R-399 (rewrite); `sources.md:730` and `:797`, for `repoint.md`, F-370.

### F-266 · reorganize
- Settled (check: R-1032's status disagrees): R-1032 is CONTESTED on the repair, not on the behaviour. Its reproducer `XXXObjectParameterWithoutType.test` asserts the exception, and the open question is whether the text asks compiling or refusal (review-queue item 552). So the exception stays as a limit with its row, and the entry says the repair is unsettled.
- Consistency F: "and an object's own untyped value parameter stops the checker with a Java exception (R-1032)", stated as a defect.
- Ownership F: "R-405 holds the case elsewhere: compiled, an untyped parameter of a function or method is refused where no exported api gives its type, ...; under walk, it fails only when its method implements an abstract declaration". This is R-405's claim restated; cut it to a bare verdict. R-405's notes also name the local function's site, so R-405 covers this entry's case too. The entry's own content is that the local case is refused by message, as at top level, not by a crash, gated by its two tests. R-1032's sentence belongs to F-370 (claim 7), which says it already.
- Settled: `Specification/appendices/changes.tex` has the subsection "The type of a parameter that a declaration leaves out". Line numbers `STypeEnv.scala:75` and `:200`: name `extendWithBindingsFromFnList` (local) and `extractNodeBindings` (top level). Claim 3 (R-620, R-621 fixed) is cut: the tests carry the property.

### F-282 · reorganize (split: claims 5 to 8 to F-286)
- Present meaning F and comprehension F: "the 66 members written `abstract`, `String`'s nine among them". 66 is climb batch 22's 57 plus the nine that rung T wrote (F-282's history, 2026-10-24 03:46Z); `String` writes 14 (F-286, and `FortressLibrary.fsi`, `trait String`). A reader takes 66 for the api's total and nine for `String`'s. The decision looked for: none. A worker writes `abstract` by the library's rule, not by a total. Cut both counts: "the members written `abstract`, `String`'s among them".
- Consistency F: "`String`'s api writes `abstract` on the members its component's trait leaves without a body or does not declare". The component's `String` trait now declares all 14 without a body (`FortressLibrary.fss`, `trait String`; F-286 claim 1; rung A's 12 in F-297), so "or does not declare" is false today. Drop it when the claim moves.
- Consistency F: "and an object's value parameters by their names in order, their modifiers other than `var` and their types". The `var` exception is R-844, class `deliberate`, CONTESTED. Mark it as the worker's choice with R-844, as `resort.md` asks; F-294 names R-844, F-282 does not.
- Settled (claim 13): R-26 holds "dimensions and units are not built", not the export check's half. "two `dim` or two `unit` ones never match (R-26)" is already a bare verdict; keep it, with the row's few words.
- Incoming (F-281's claim 4): already held, "it reads every top-level operator under its declared name (F-287)". Keep it.
- Ownership: claim 4 restates F-297's claim 1, and they agree. F-282 keeps the pointer it has.
- Repoints for the split: `fortress-repo/references/sources.md:881` cites F-282 for claim 6 (the contract type, `RR64`'s `truncate`), and `:891` for rung E's three cases (claims 5 and 6): both to F-286. `:859` cites F-282 for both halves: add F-286.

### F-286 · reorganize (takes four parts)
- Settled: the api's `String` writes 14 members `abstract`, and the component's trait declares all 14 without a body (read in both files). `AnyList`'s `excludes { Number, HasRank, String }` is at `List.fsi:57`; `:55` is a doc comment.
- Evidence F: "`AnyList` states its exclusion of `String` itself (`Library/List.fsi:55`)". The line goes in any case.
- Rules: line numbers `FortressLibrary.fsi:2593-2668` and `FortressLibrary.fss:4608-4744`. The opening must widen (item 7 above).

### F-287 · reorganize (split: claims 2 and 4 to F-286)
- Ownership F: "and the 157 top-level operator declarations of the twelve apis match their components". This is F-286's subject.
- Rules: line numbers `ExportChecker.scala:275`, `:597-606`: name `isCheckedName`. R-834 and R-836 are CONTESTED: claims 5 and 6 stay as limits with their rows, bare.

### F-288 · reorganize (split: claims 4 and 5 to F-286; claim 2 cut)
- Ownership F: the opening's "and the compiled checker checks them to their end and finds no error in them" is F-53's value. The map cuts it, and the opening loses it.
- Rules: line numbers `List.fss:13`, `:15`, `:253-254`, `:178-179`, `run.sh:87-90`. `PLAN.md:37` cites F-288 for claim 1, which stays.

### F-289 · reorganize (merged into F-111)
- Ownership F: F-111 owns how the stages run. F-111's present opening ("read only the compiler's phases") does not lead to the stage's setting; its new opening must name it (see F-111).
- Claim 3 stays, moved to F-111 (item 2 above). Line numbers `DistanceMulti.java:79-92`, `Shell.java:378`: name `Shell.useCompilerLibraries`. Live citations: `PLAN.md:37` and `run.sh:33` for `repoint.md`, F-111; ledger R-308 (rewrite). F-296's pointer, in the overloading chunk, moves with `record.py merge`.

### F-290 · reword
- Settled (map section 8: the counts of one tree): the entry says so: "Measured once on climb batch 22's code", and the later readings on `832f7d0d91`. Scope and present meaning pass as bounded observations. `PLAN.md:86` and `:116`, P-12, P-33 and review-queue item 283 cite it: no claim goes.
- Rules: the opening holds the counts and a limit: "On climb batch 22's code, outside the twelve, the compiled checker finds 624 component errors in 30 of the library's 40 other components, at least 92 api errors in 10 apis, and 25 crashes." The writer states what the claims share and puts the counts and their tree in the body. R-830's sentence is a bare verdict with a few more words; keep it. Ledger R-1172, R-308, R-833 name F-290 (rewrite).

### F-294 · reword
- Rules: line numbers `source-code.tex:380-385`, `:381-399`, `apis.tex:252-256`: name their sections ("Export Statements" and the api's abstract members). R-844 is class `deliberate`: "it takes an object's value parameter written `var` in the component (R-844)" is a worker's choice. Mark it as one, as the row's class says, beside its departure from the rule. R-834's behaviour stays as a limit with its row.

### F-297 · reorganize (split: claim 2 to F-286; claim 6 cut)
- Ownership F: "and the `FortressLibrary` component declares them all". This is F-286's subject.
- Rules: line numbers `ExportChecker.scala:846`, `:879-891`, `:883-889`, `traits.tex:722-723`: name `equalListMembers` and `equalAbstractMember`. "the team's 2009 comparison" is evidence of the team's design: keep it. Claim 6's removal: item 9 above.

### F-334 · reorganize
- Ownership F: "a call's candidates come in the order of their declarations' places". This restates F-408's claim 2; make it the pointer.
- Claim 6 kept as evidence (item 3 above). Settled from the report: the crash it closes was "IllegalArgumentException Comparison method violates its general contract!" in `value object Char` at climb batch 27's gate (`rung-checker-partial-order/REPORT.md`, its head and section 8).
- Rules: line numbers `Functionals.scala:972`, `:1101-1121`, `CoercionOracle.scala:363-382`, `Formula.scala:610`: name `PartialOrder`'s `minimal` and `linear` and the three sorts they replaced. Ledger R-1113 names F-334 (rewrite).

### F-370 · reorganize (takes F-254)
- Consistency F (check: R-1032's status disagrees): "an object's value parameter stops the checker with a Java exception (R-1032)". The behaviour is observed; the repair is CONTESTED. Keep it as a limit, with its row and the words that the repair is unsettled (as for F-266).
- Rules: a line number, `ApiTypeExtractor.scala:52-188`: name `ApiTypeExtractor`. "F-254 gives the api declaration that an overloaded name's return type comes from" becomes the entry's own sentence after the merge; cut the pointer.

### F-408 · reorganize (takes F-73's claim 3; F-396's claim 14 already held)
- Rules: the opening holds a mark and a limit: "and refuses a tie that the rules leave, save one among a unit's own declarations (R-1136)". Claim 7 restates R-1136's claim, "Of a tie that no rule decides among the unit's own declarations, in a set that the overloading check accepts, the first by place is kept with no error (R-1136)"; cut it to a bare verdict. Claim 3 is a bare verdict already.
- Incoming: item 6 above. F-396's claim 14 is held by claim 10 ("the one library's calls on `self` in `QQ` take `Ratio`'s declarations"), gated by `ComprisesSelfListedTypeCompiled`: keep it. Its five tests exist.

### F-108 · reword
- Ownership F: the opening restates R-430's claim. Entry: "names its two declarations in an order that is not a property of the program". Row: "names its two declarations in an order that is not a property of the program: it varies from run to run". The entry's own findings are that three JVM flags together fix the order for a given library, that which flag does it is not known, and that the harness reads only the `XXX` failure. Its opening states those; the variation becomes a bare verdict with R-430. R-430's notes cite F-108 (rewrite).
- Settled (pilot: consistency with the skill): the entry is right. `fortress-repo/references/interpreter.md:109` says "On one core, the order is fixed for a given library", where F-108 says the three flags were always set together and which one fixes the order is not known. For `concepts.md`, "For the skill writer". Evidence `rung-wrap-operators/JUDGE.md` exists.

### F-111 · reorganize (takes F-289)
- Present meaning F and evidence F (false today): "The count stage calls `Shell.compilerPhases` with `PhaseOrder.compilerPhaseOrder`." The count stage runs `WorldFlip -stop check` (`tools/checker-count/run.sh`: "The run stops after the type checker (WorldFlip -stop check), since 2026-10-24"). `WorldFlip` then takes `throughChecker(PhaseOrder.compilerPhaseOrder)`, the same phases as the distance stage's.
- Evidence F: "`checker-count/WorldFlip.java:25` and `:42`": the class line and `Shell.setTypeChecking(true)`. Cut all its line numbers, and name `WorldFlip`'s `-stop check`, `DistanceMulti` and `PhaseOrder.compilerPhaseOrder`.
- Settled: claim 1's "cannot move" is read in the code, not measured, and the entry says so. `climb-batch-workflow.md` cites F-111 for `STAGE_BLIND`: keep that claim.
- Incoming: F-289's claims 1, 2, 4, 5 and claim 3 (item 2 above). The new opening names what they share: how the two stages run (the compiler's phases through the type check, on the interpreter's library, under the compile command's setting).

### F-295 · reword
- Settled (remains section 3, claim 4, a defect with no row): it is a limit, not a row. The team did not build the tool; it is the revival's distance stage. Neither the specification nor the team's design asks for the case. `compile-ladder/rung-list-imports/REPORT.md` says "Its `COMPONENT-CRASH` half is not repaired; it is a tool's gap with no ledger row". The miss is not on purpose: the zero audit flagged it (`reviews/phase3-exit/zero-audit.md`, A.3). `table.py`'s header lists the crash lines it reads, and `@@TC COMPONENT-CRASH` (printed by `shadow-patch.py` when `probe.tolerant` catches a component's throw) is not among them. Keep the sentence as a limit.
- Comprehension F: "for an api whose `@@TC API` line gives `errors=` above 0 and that printed no `@@SC` line of its own". `@@TC` and `@@SC` are defined nowhere in the record. They are the tagged lines that the stage's two patched copies of the checker print: `@@SC` per stage from `add-patch.py`, `@@TC` per unit from `shadow-patch.py`. List them in `concepts.md`.
- Rules: line numbers `table.py:54`, `:61-67`, `:94-104`, `shadow-patch.py:111-113`: cut.

### F-354 · reword
- Scope F and evidence F (beyond its support): "Two cold compiles of the prelude by one build give equal classes, 590 of 590, because the default identity hash is the same sequence in each run." Probe Y, section 6: that held for the base build's code; "this tree's CompilerBuiltin, compiled twice: 312 classes, 16 differ". Narrow it to the base's code, and say that other code differed from compile to compile.
- Ownership F: claims 2 to 4 restate R-996, which holds the order, the 18 of 312 and the 590 of 590. Keep a bare verdict with R-996. The entry's own claim is that a jar comparison cannot show that a change left the compiled code as it was, so the tests must.

## Left open, kept as they stand

- F-282's count 66: what it counts at the base is not settled by a read. `FortressLibrary.fsi` has 174 lines that begin `abstract` at both `c8e013faf` and the base. The recommendation above removes it, by the decision test.
- F-63: the message of the `Condition.map` error that rung P's relaxation showed. Its probes are gone, and the entry needs only the choice's reasons.
- F-295: whether a component's crash also prints an `@@SC CRASH` line, which `table.py` does read. The limit stands as written.
