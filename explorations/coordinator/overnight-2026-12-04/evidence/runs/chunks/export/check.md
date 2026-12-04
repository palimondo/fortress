<!-- The checker's report on the re-sort's chunk "export" (29 FACTS entries, kind facts), night of 2026-12-04: each rewritten entry against the record at the base and its sources, the cold reader's answers against the source meaning, the re-sort's coverage and rule checks, and what each entry's text adds, by tools/record-clarity/check.md and resort.md, "The checker's part". -->

# Check of the chunk "export"

Base: `main` at `54cd5a759`; FACTS, POSITIONS and the ledger are unchanged since the assessment's `832988d7c` (`git diff --stat` printed nothing). Read: `proposals.md`, `clean.txt` (equal to the entry lines of `proposals.apply`), `proposals.rewrite`, `repoint.md`, `concepts.md`, `cold-read.md`, `assessment.md`, `plan.md`; each entry at the base and its givers (F-73, F-94, F-365); the report sections, rows, code and tests named below. Nothing was run but reads and greps.

Classes: **fidelity** (the text says more or less than its source; each with its wording fix), **wording**, **concept** (a concept the reader lacked), **uncertain** (fidelity that a source must settle), **coverage** and **rule** (resort.md). Each failure of class rule or coverage is owed to the fix round.

## Summary

| Entry | Verdict |
|---|---|
| F-42 | coverage (claim 2 removed, a skill restates it); wording |
| F-43 | wording (2); concept |
| F-53 | wording; concept |
| F-54 (merged) | pass |
| F-63 | fidelity (opening broader than its source); wording |
| F-65 | wording; concept |
| F-66 (removed) | pass |
| F-231 | fidelity (a condition of the measurement dropped) |
| F-232 | fidelity (a condition dropped); wording |
| F-235 | fidelity (the arrow memo under claims its source does not make); wording; concept |
| F-236 | pass |
| F-240 | coverage (a skill's range rests on removed claims) |
| F-254 (merged) | pass |
| F-266 | rule (an example in the opening) |
| F-282 | rule (a departure from the map not stated); concept (the skill contradicts it) |
| F-286 | fidelity (opening broader than its evidence) |
| F-287 | pass |
| F-288 | pass |
| F-289 (merged) | pass |
| F-290 | wording (two pointers without words); uncertain (kept as the writer's question) |
| F-294 | pass |
| F-297 | pass |
| F-334 | wording (reads as a contradiction) |
| F-370 | fidelity (refusal claimed on both paths) |
| F-408 | fidelity (a condition dropped); wording |
| F-108 | pass |
| F-111 | rule (a live file's quote of the old opening not repointed); concept |
| F-295 | fidelity (the added definitions of `@@SC`, `@@TC`); rule (opening holds two claims) |
| F-354 | fidelity (a scratch tree's result given as the tree's); rule (opening holds two claims, the first R-996's) |
| rows | R-833 wording; R-430 wording; R-399, R-1113, R-1172, R-308 pass |

## The entries

### F-42

- **Coverage.** Claim 2, "So clearing an early error can raise the checker count", is removed with "No live file cites F-42 for it" (`proposals.md`). A live file does: `.claude/skills/fortress-repo/references/sources.md:812` cites "FACTS F-42 (C1)" for `compiler.md`'s count-stage passage, and C1's fix was to "state ... whether a fix can raise the count by uncovering later errors" (`consolidation-2026-10-22/evidence/coldread-skills.md`, C1). `compiler.md:246` restates it: "So the count misses the errors of the later stages, and a fix of an early error can raise it." By `resort.md`, a claim that a live file cites or restates is not removed. Fix: keep "So clearing an early error can raise the checker count, which sees only the errors before each unit's early return." in F-42.
- **Fidelity.** Otherwise passes. The added sentence ("it returns before a component's export check when `OverloadingChecker` found errors") holds in `StaticChecker.checkCompilationUnit` (the return after `checkOverloading`'s errors, before `ExportChecker.checkExports`) and changes a decision, as the writer says. Claim 3 is held by F-53 ("runs every checker stage of each component") and, for the apis, by F-295.
- **Comprehension.** The reader asked whether "return-type checks" are a stage of their own. They are `OverloadingChecker`'s (`checkOverridingReturnType`, and the getter and setter types), as `compiler.md:243` says. Wording: "... skips a compilation unit's overloading check, with its return-type checks, when an earlier stage ...".
- **Adds.** 633 to 515. The export check's early return (a decision, above); "Evidence: read in the code." (the shape).

### F-43

- **Fidelity.** Passes. "(R-562)" cut: the row is FIXED and its reproducer is the entry's test.
- **Comprehension.** (1) The opening's "and the gate's checker count and distance run with it off" became "the gate's count and distance stages set it", and the reader could not tell whether they set it off. Wording: "The JVM property `-Dfortress.analyzer.overload.cache=false` turns it off, and the gate's count and distance stages run with it off." (Both `run.sh` files pass `=false`.) (2) "When the key was fixed" reads as "held constant". Wording: "When the key was repaired". (3) "context", "oracle": concepts below. (4) How an `XXX` test gates the memo: concept below (`XXX` refusal test).
- **Adds.** 1,194 to 1,176; nothing added.

### F-53 (takes F-54 and F-66's claim 5)

- **Fidelity.** Passes. `climb-batch-37b/gate/checker-count.txt` reads `#total 0`, `#crash none`; its `distance.txt` `#total 0`, `#crash none`; `compile-ladder/gate/distance-sites.tsv` holds its header only. The three faults are `climb-batch-workflow.md:256`'s ("`checker_compare` is red only on a crash line no rung declared, a stale shadow ..., or a table with no total"). OT's gloss "one-off library slips and checker limits" (F-54) is dropped; it was an example, and `classify.py`'s `NAMES["OT"]` keeps it.
- **Comprehension.** "(the crash in `Char` that this closed: F-334)": the reader could not tell what "this" is. Wording: "(F-334: the checker's new order, which closed the crash in `Char`)". "rung", "manifest", "the twelve": concepts below.
- **Coverage.** F-54's claims 1 and 3 and F-66's claim 5 are in the entry, as `proposals.md` says.
- **Adds.** 1,377 to 2,048. F-54's `#class` sentence and its `FortressLibrary` half of claim 3 (moved claims); F-66's three faults (a moved claim that P-39, `coordinator/references/sources.md:48` and review-queue item 403 cite); "(F-42)" (the owner of the early return); "Evidence: the two tables of climb batch 37b's gate." (the shape; it replaces the unsupported "(F-233)"). Each passes the test.

### F-54, merged into F-53

- Pass. Claim 1 and claim 3 are F-53's sentences; claim 2 is a pointer to F-53 itself. `review-queue.md:759` and `:763` are in `repoint.md`; F-240's and F-288's pointers leave with their own removed claims.

### F-63

- **Fidelity.** The opening says the four declarations are "in the forms that the specification's export rules ask". The source says so of the choice between forms that read the same count (old claim 6, "the forms kept follow the specification's export rules (the report's Decisions)"). For `Condition.map` the report's reason is the compiled check, not the specification: "the export check compares return types for equality (ExportChecker.scala:598-610)" (`rung-library-defects/REPORT.md`, "Decisions"), and the entry's own body cites R-834, whose claim is that the check asks the api's header "where the text accepts a declaration whose return type is a subtype". The cold reader caught the contradiction. Wording: "**The one library's apis declare `String`'s `split` pair, `List`'s `zip`, `Condition.map` and `QQ`'s `comprises` clause in the forms that the export rule and the compiled export check ask.**", and in the body "has `map` return `Condition[\G\]`, the component's own type, since the compiled export check asks the same return type on both sides, where the specification would take a narrower one in the component (R-834)".
- **Comprehension.** "the export check, which the count and distance stages run over the api to its end" reads wrongly: the export check runs in the component's check and compares it with its api. Wording: "The count and distance stages run the export check, which compares the `FortressLibrary` component with its api, so another return type there would be refused: read in the code, not run." "The one library's api" names two apis (`FortressLibrary.fsi`, `List.fsi`): "apis".
- **Coverage.** Claims 1 to 8 placed; the fix of claim 7 holds (the count stage reaches the component's export check: its run ends clean, F-53).
- **Adds.** 1,265 to 1,478. The corrected claim 7 (a decision: a worker who changes the api's `Condition.map`); words on the pointer to F-64. Both pass.

### F-65 (takes F-94's claim 3)

- **Fidelity.** Passes. `TraitTable.scala` reads `fortress.analyzer.clauses.cache` and `fortress.analyzer.ground.cache` (both default true); its comment on `cacheGround`: "every analyzer over the table shares it". R-688's notes give 387 s against 900 s at `climb-batch-13b/gate/` and `XXXBoundCheckSameNameTwoScopes` for the memo's exactness. F-94's present tense ("keeps ... within") is scoped to its measurement, as `writer.md` step 9 asks.
- **Comprehension.** "Its test is the count stage": wording "The ground memo's test is the count stage". The ground memo's default is not stated: "(`-Dfortress.analyzer.ground.cache`, default on)". "context": concept below. The reader concluded that turning the clauses memo off makes the count stage time out today; the entry says that time has not been measured since, so this is the reader's, not the entry's.
- **Adds.** 786 to 1,393. F-94's claim with its test and report (a moved claim); "The exclusion memo keyed by renamed inference variables is F-235's." (a decision: where an auditor of the trait table's memos looks). Both pass.

### F-66, removed

- Pass. Claims 1, 3 and 4 are held by `climb-batch-workflow.md:247`, `:256` and `:279` (the table copied into `climb-batch-<N>/gate/`, compared with the last landed one, never red); claim 2 is a pointer to F-53; claim 5 is F-53's. Every live citation (`coordinator/references/sources.md:48`, P-39, `review-queue.md:761`, `:763`) is in `repoint.md`; no FACTS entry outside the chunk cites F-66.

### F-231

- **Fidelity.** A condition of the measurement is dropped. The source: "measured on climb batch 15's code with the repair that lets the checker check a block's local functions (R-680; F-233), ... on an idle machine. ... every run had the repair." The new text: "On climb batch 15's code, on an idle machine, the split took the count stage from 911 s to about 340 s ...". A reader who sets 911 s against climb batch 15's own gate compares runs of different code. `proposals.md` gives "the code and the machine are the conditions that matter", and the repair is part of that code. Wording: "On climb batch 15's code with the repair that lets the checker check a block's local functions, on an idle machine, ...". (The row and F-233 stay out, as the writer chose.)
- **Adds.** 1,124 to 803. `WALKER_CASES_PER_METHOD` named for "eight" (`ScalaAstGenerator.java`); `HUGE_METHOD_LIMIT` (`WalkerJUTest.java`). Both pass.

### F-232

- **Fidelity.** A condition is dropped. Source: "So hash maps and sets of nodes that hold neither exception iterate in one order whatever code asked for an identity hash before". New: "So hash maps and sets of nodes iterate in one order ...", with the exceptions only in the sentence after. Wording: "So hash maps and sets of nodes that hold neither kind of value below iterate in one order ...".
- **Comprehension.** The reader took the opening ("node hashes do not depend on the JVM's identity hashes") to overstate the body. `resort.md` lets an opening carry no limit, but the opening can state the claim without overstating it. Wording: "**The syntax tree's node hashes start from their class names, not from the JVM's identity hashes.**" "Two kinds of value", then a third item that is not a node: readable.
- **Adds.** 1,459 to 1,298. Nothing new; the opening's limit moved into the body.

### F-235 (takes F-365's claim 7)

- **Fidelity.** The new opening puts the arrow memo under "each by a key that holds every input that its answer reads", and the timing and audit sentence ("The count stage went from 437 s to 97 s ... audits that computed every reused answer again found 0 differences") now reads over four memos. The cold reader read it so ("Keep them on; the count stage went from 437 s to 97 s ..."). The sources do not cover the arrow memo there. F-365 says only "keys an arrow type by its static parameters too", and `rung-solver-speed/REPORT.md` lists the normalize memos as present "at the base" of that rung ("seven memos at the base (`pSubMemo`, `pExcMemo` and five normalize memos), nine after"). So its timings and audits are of the new reduction and exclusion memos, with the type lookup. (Settled by that read. By code the arrow memo is per analyzer and marks its context reads, `markNorm`, but no source states the "every input" rule for it.) Wording: "**The compiled checker memoizes formula reduction, exclusion questions, type lookup by name and the normalization of arrow types.**"; "The first three memos' keys hold every input that their answers read: ..."; "With the first three, the count stage went from 437 s to 97 s ..."; the arrow sentence as written.
- **Wording.** The added "The trait table's other memos are F-65's, and the overloading checker's is F-43's" is meant to bound the scope. It leaves out the analyzer's own other memos (subtype, excludes, and the trait, var, tuple and other normalizations: `TypeAnalyzer.scala`'s switches). So a reader who audits the checker's memos would take these three entries for all of them. Fix: name them as outside the entry ("The analyzer's memos of subtype and exclusion answers and of the other normalizations are not stated here"), or cut the sentence.
- **Comprehension.** "opened a size", "cycle history", "context", "formula reduction": concepts below.
- **Coverage.** Claim 5 removed: `compiler.md`, item 5 (audit every reused answer), holds the decision; no live file cites F-235. Pass.
- **Adds.** 1,157 to 1,528. The arrow memo and its switch (a moved claim); "no test gates it" (evidence); the bounding sentence (above).

### F-236

- Pass. The opening's second claim moved into the body; the reader read it right. "The three parsers" stays unnamed, as at the base.
- **Adds.** 786 to 775; nothing.

### F-240

- **Coverage.** Claims 2 to 5 are removed with "`fortress-repo/references/sources.md:1101` cites F-240 for the stage's range of seconds, which claims 1 and 7 still serve". It does not: `sources.md:1101` cites F-240 for `compiler.md`'s "the count stage about 80 to 180 seconds", and that range rests on the removed history (about 90 s at 21b, 150 s to 180 s from 22 to 26). Claims 1 and 7 give 110 s and the load rule, not a range. Fix, either: list `compiler.md:238`'s range in `concepts.md`, "For the skill writer", against F-240's present value (`reviews/batch-37b-review.md`'s last five runs read about 66 s to 140 s), and `sources.md:1101` in `repoint.md`; or keep one sentence of the range as a past measurement.
- **Fidelity.** Otherwise passes: 199 s and 128 s are `distance.txt`'s `#seconds` row, load 0.23 its `#machine` row, and 110 s the review's "about 110 s, alone".
- **Adds.** 2,205 to 988. The source of each time named (the reader's question); it passes.

### F-254, merged into F-370

- Pass. Claims 1 to 4, 6 to 8 are F-370's sentences; claim 5 (the `BIG LEXICO` error, gone) is removed by its decision. `sources.md:730`, `:797` and R-399 are repointed. F-370's refusal sentence is a fault of F-370's own text (below), not of the merge.

### F-266

- **Rule.** The opening holds an example, the message for a parameter named `i`: "'Missing parameter type for i'". `resort.md`: no example. Wording: "'Missing parameter type for' the parameter". (The base wrote the same.)
- **Fidelity.** Passes: `STypeEnv.extendWithBindingsFromFnList` and `extractNodeBindings` throw it; R-405's and R-1032's claims are bare verdicts behind F-370.
- **Adds.** 928 to 729. "F-370 gives the other untyped parameters: ..." (a pointer with its words); it passes.

### F-282 (gives claims 5 to 8 to F-286)

- **Fidelity.** Passes. The `var` exception is R-844's, class `deliberate`. "or does not declare" is false today (the component's `String` trait declares all 14 without a body). "66" counts 57 plus rung T's nine and is no total today.
- **Rule.** The map copies claim 10's tests to F-286 ("stays; copied to F-286"). F-286 takes the per-site list and `ExportVarObjectParameter` but not the twenty tests of the check. `proposals.md` gives why for `ExportAlignedMembersWalk.fss` only. The departure may be right, since the twenty test the check on small programs, not the library. `resort.md` asks `proposals.md` to say each place where the writer did not follow the map, and why.
- **Comprehension, concept.** The reader found the skill against this entry: `fortress-repo/references/library.md:45` ("A component's getter does not match it, so declare a field in the component too (ledger R-842)"), `:46` ("An object's value parameter: by its type and its modifiers other than `var`, but not by its name") and `compiler.md:168` ("The export check compares no value parameter's name ... (ledger R-839)"). R-839 and R-842 are FIXED; the entry is right and the skill is false today. `concepts.md`, "For the skill writer", lists none of the three: add them, with F-282.
- **Adds.** 3,300 to 2,490. The worker's-choice mark on R-844 (a part that `resort.md` asks); it passes.

### F-286 (takes four parts)

- **Fidelity.** The opening, "**The library's apis state their components' members at the components' own headers.**", is broader than its evidence on two counts. Scope: the evidence covers `FortressLibrary.fsi`, the twelve apis' operators and `CovariantCollection`'s api, with "the distance holds no export error" over the fourteen. F-290 records an export error in `File`'s check outside them, and the cold reader asked which apis are meant. Direction: some of the body's claims put the component at the api's header, not the api at the component's: "Where the api's type is the contract, the component takes it", and "the component's `#` and `:` at the api's `CompactFullRange` types". So the opening is not what all its claims share. Wording: "**The apis of the fourteen components that the distance checks state the same members at the same headers as their components.**"
- Settled, the abstract rule: "`FortressLibrary.fsi` writes `abstract` on each member that its component leaves without a body" generalizes old F-286's `String` rule to the whole api. Its sources hold it: `rung-export-align/REPORT.md` section 4 ("4h writes it on the 57 others", after the api's own such members), and `rung-string-members/REPORT.md` ("String's was the only one where an api member lacked `abstract` while its component gives no body"; "the library's rule for a member that the component leaves without a body"). It passes.
- F-287's claim 4 loses "by the library's rule": a small loss; restore it if room allows.
- **Comprehension.** "each define all 14 under walk", `upward`: the base's words, readable with the tests named.
- **Adds.** 1,049 to 2,341: four incoming parts, each a moved claim with its tests and report; the opening widened.

### F-287

- Pass. Claims 2 and 4 moved; R-834 and R-836 (CONTESTED) stay as limits with their rows; `isCheckedName` is `OverloadingChecker`'s, called in `ExportChecker.scala`, as the entry says. "which the text accepts" was read rightly as the specification. Length 1,198 to 813; nothing added.

### F-288

- Pass. Claim 2 removed (F-53's value). `ExportVarObjectParameter` and `CovariantCollectionArmsWalk.fss` moved with the part they gate, a departure that `proposals.md` states. The reader found "the distance measures the checker, not the code generator" unclear in its role. It is the base's parenthesis, and neither `rung-list-imports/REPORT.md` section 1 nor `reviews/batch-28-review.md` section 1 says more. Optional wording: "(the code generator's need of both is read in `List.fss`; the distance runs the checker alone)", if a source holds it; otherwise leave it as it is. Length 1,120 to 597.

### F-289, merged into F-111

- Pass. Every claim is in F-111, claim 3 against the map, since `tools/distance/run.sh:33` cites it. `PLAN.md:37`, `climb-batch-workflow.md:264`, `run.sh:33` and R-308 are repointed, and F-296 is repointed by the merge.

### F-290

- **Fidelity.** Passes; the counts are scoped to their trees.
- **Uncertain.** The writer's question stands: whether `File`'s "export error" on `832f7d0d91` is R-1172's `characters` return-type error, a check of an override and not the export check. `reviews/batch-28-review.md`, section 6, and `rung-system-natives/REPORT.md` do not settle it. A run of the distance stage's driver over `File` on the base would (the coordinator's, or a probe's).
- **Wording.** Two pointers carry no words on what they hold (`resort.md`): "`File`, a plain component since F-332" (the reader asked what it was before) becomes "`File`, a plain component over Java-backed readers since F-332"; "(F-321)" becomes "(F-321, the checker reads a binding's whole helper class)".
- **Comprehension.** The reader wanted what this means for the work; the sources give no such sentence, so the entry rightly writes none.
- **Adds.** 1,311 to 1,320; nothing.

### F-294

- Pass. The sections exist ("Export Statements" in both copies; `apis.tex`, "Component and API Identity", whose passage on a matching definition asks no body of an abstract member). R-844 is marked as a worker's choice. Length 870 to 984: the sections' names in place of line numbers, and P-158's words.

### F-297

- Pass. `equalListMembers`, `equalAbstractMember` and `traits.tex`, "Abstract Field Declarations", exist. Claim 6 is removed by its decision, and no live file cites it (`sources.md:912` cites the getter by a field, claim 4). Length 1,669 to 1,190.

### F-334

- **Comprehension.** "On the one library the checker's results are those of the sort it replaced. That sort crashed the checker in `value object Char` ..." reads as a contradiction (the reader). The source: the count's table equals climb batch 27's, and the distance compares "DISTANCE SAME 0", with only the two crash rows gone (`rung-checker-partial-order/REPORT.md` section 8). Wording: "On the one library the checker's errors are those of the sort it replaced; that sort's crash in `value object Char`, "Comparison method violates its general contract!" (R-929), is gone: the distance checks `Char` to its end, `#crash none`."
- **Coverage.** Claim 6, kept against the map, is cited by `PLAN.md:682` and `review-queue.md:759`. It passes.
- **Adds.** 926 to 1,001. The crash it closed (evidence that a live file cites); it passes.

### F-370 (takes F-254)

- **Fidelity.** "Where no api gives the type, a function's or method's parameter is refused, as a local function's is (F-266) and on both paths (R-405, the untyped parameter)." The base: "is refused (F-266, on a local function's; R-405, on the untyped parameter on both paths)". There "on both paths" was R-405's subject; now it is a refusal on both paths. R-405: "refused on the compiled path ..., and under walk fails when its method implements an abstract declaration". The reader could not reconcile it with walk. Wording: "Where no api gives the type, the compiled checker refuses a function's or method's parameter, as it refuses a local function's (F-266); R-405 gives the case on both paths."
- **Comprehension.** "With no match or several, it takes none, and the declaration is left as written": what follows is not in the sources (`rung-checker-four-rows/REPORT.md` sections 1 and 9 stop there). Leave it.
- **Adds.** 1,308 to 1,867: F-254's claims, each placed; R-1032's "whose repair is unsettled" (CONTESTED); passes.

### F-408 (takes F-73's claim 3)

- **Fidelity.** A condition is dropped. The source: "Of a tie that no rule decides among the unit's own declarations, in a set that the overloading check accepts, the first by place is kept with no error (R-1136)." New: "A tie that no rule decides among the unit's own declarations is kept by place with no error (R-1136)." Without "in a set that the overloading check accepts", this sentence contradicts the one before ("save a tie that the overloading check reports instead: among the declarations of the unit ..."), as the reader found. A bare verdict keeps the entry's own conditions. Wording: "A tie that no rule decides among the unit's own declarations, in a set that the overloading check accepts, is kept by place with no error (R-1136)."
- **Wording.** "P-60's tie" carries no words on what P-60 holds (`resort.md`; the reader could not resolve it). Wording: "P-60's tie, several most specific declarations under a closed trait, ...".
- Settled, the opening's "coerced or not, by their signatures as declared": `rung-inference-checker/REPORT.md` section 3.2 says that "a generic candidate here carries its declared arrow" in the coercion attempt, so the opening holds for the coerced choice too.
- **Adds.** 1,688 to 1,895: F-73's claim with its test, a moved claim whose giver keeps it until the chunk lands; it passes.

### F-108

- Pass. The opening states the entry's own finding; R-430 is the bare verdict. `interpreter.md:109` is in `concepts.md`, "For the skill writer". Length 710 to 686.

### F-111 (takes F-289)

- **Fidelity.** Passes. `WorldFlip -stop check` takes `throughChecker(PhaseOrder.compilerPhaseOrder)`, the first six phases, which `DistanceMulti -order check` writes out; both call `Shell.compilerPhases`; `run.sh` defaults to `compile`; `Shell.useCompilerLibraries()` opens with `setExtendsObjectPreDesugaring(false)`.
- **Rule.** `explorations/coordinator/climb-batch-workflow.md:262` quotes the old opening: "(F-111, "The checker-count and distance stages read only the compiler's phases ..."; `STAGE_BLIND`)". The claim stays, but the quoted words no longer open the entry. Add the line to `repoint.md` with the new opening's words.
- **Comprehension.** "the twelve": concept below. The opening's "the compile command's own setting" is explained by the body.
- **Adds.** 1,364 to 1,903: F-289's claims (moved); the corrected count-stage call. It passes.

### F-295

- **Fidelity.** The definitions that the writer added do not match the code. "`@@SC` lines, one per stage, from `add-patch.py`'s patch": `add-patch.py` prints `@@SC STAGE` per stage, `@@SC ERR` per error and `@@SC CRASH` per caught crash. "`@@TC` lines, one per unit, from `shadow-patch.py`'s": it prints `@@TC API` and `@@TC COMPONENT` per unit, and also `APIERR`, `COMPERR`, `DECL-OK`, `DECL-CRASH` and the crash lines. Wording: "`add-patch.py`'s copy of `StaticChecker` prints `@@SC` lines, each checker stage's errors and count for a unit and each crash it catches; `shadow-patch.py`'s copies print `@@TC` lines, each unit's error count and each crash of a unit or a declaration."
- **Rule.** The opening holds two claims: "counts each api's own errors and crashes, so an error in an api that only a later target checks cannot hide". The writer moved the same kind of "so" clause out of F-334's opening. Move "so ... cannot hide" into the body.
- Settled, the writer's open question (`proposals.md`, F-295): `add-patch.py` wraps each named stage in a catch that prints `@@SC CRASH` under `probe.all`, which the stage sets, and `table.py` reads those. A throw outside the wrapped stages (`TypeNormalizer`, the index, the trait table, the analyzer's construction) is caught only by `shadow-patch.py`'s per-component catch, which prints `@@TC COMPONENT-CRASH` alone. So the limit keeps its weight, and the sentence stays. Optional wording: "... that `shadow-patch.py` prints when a component's check throws outside the stages that `add-patch.py` catches".
- **Comprehension.** "a later target", and what `none:` means for the gate: concept below (the distance's targets); F-53 already says that a table with no total is red.
- **Adds.** 706 to 861: the definitions (a reader's question; fix above).

### F-354

- **Fidelity.** "For the tree's own `CompilerBuiltin`, two compiles differed in 16 of 312 classes" names the wrong tree. Probe Y, section 6: "this tree's CompilerBuiltin, compiled twice: 312 classes, 16 differ", where "this tree" is probe Y's scratch tree, `832f7d0d91` with the rehearsal's patch (the note's header), not the record's tree. "Measured once, on `832f7d0d91`'s code" then covers a result that is not of that code, and the reader saw a contradiction with the sentence before. Wording: "Two cold compiles by one build gave equal classes for `832f7d0d91`'s code, since the default identity hash is the same sequence in each run. With probe Y's patch applied to that code, two compiles of `CompilerBuiltin` by one build differed in 16 of 312 classes." and "Measured once, on `832f7d0d91`'s code and probe Y's patch of it."
- **Rule.** The opening holds two claims, and the first ("need not give the same bytes") is R-996's: the order follows identity hashes, so the bytes differ. The entry's own claim is the second (the assessment: "a jar comparison cannot show that a change left the compiled code as it was"). Opening: "**A comparison of jars cannot show that a change of the compiler left the compiled code as it was.**"; body: "Two compiles of one source by different builds need not give the same bytes: the order ... (R-996)."
- **Adds.** 924 to 911; the narrowed claim 3 (a fix; above).

## Coverage, over the claims of `plan.md`

Each claim number of the 29 entries is where `proposals.md` says, except: F-42's claim 2 (removed, but a skill cites and restates it) and F-240's claims 2 to 5 (removed, but a skill's range rests on them). Both are above. The givers' claims (F-73's 3, F-94's 3, F-365's 7) are in F-408, F-65 and F-235. For F-73 and F-94, `proposals.md` quotes the giver's words for the applier. For F-365 it quotes the new sentence instead. The applier cuts by the giver's words, which are in `plan.md`'s head ("the memo of normalized arrow types keys an arrow type by its static parameters too, ..."): quote them in `proposals.md`, F-235. The departure from the map (to F-235, not F-65) is for the judge's "For the chunks that follow".

## Rows (`proposals.rewrite`)

No row holds an `F-N` or `P-N`; each keeps its claim, status and class; each is within 1,200 characters and its notes cell within 700 (R-430 680, R-399 499, R-1113 670, R-1172 579, R-308 435, R-833 662, by a cell split that skips escaped and quoted pipes).

- **R-833, wording.** "(P-59's limit)" became "walk's choice until the switch-over". P-59: "The curator accepts this as the interpreter's limit, and walk is not changed for it before the switch-over." "walk's choice" loses that the curator accepted it, and can read as a worker's choice. Wording: "the limit that the curator accepts for walk until the switch-over" (the cell has room: 662).
- **R-430, wording.** `interpreter/evaluator/values/Constructor.java` became `values/Constructor.java`, so the row's paths (`values/...`, `types/FType.java`) lose the base that the first one gave. Keep the full first path, and write "fix it per library" as the base did, in place of "for a given library": the notes then hold about 694 characters.
- R-399, R-1113, R-1172, R-308: pass. R-1172's "The record counts it as `File`'s one error by the distance stage's driver" keeps the claim that F-290's question is about.

## `repoint.md`

Complete for the merges, the removal and the moved claims, except:
- `.claude/skills/fortress-repo/references/sources.md:812` and `:1101`: the coverage findings of F-42 and F-240 (repoint or keep, as fixed there).
- `explorations/coordinator/climb-batch-workflow.md:262`: F-111's old opening quoted (above).

## Concepts the reader lacked (additions to `concepts.md`)

- **context (of an analyzer's answer)**: the analyzer's kind environment and its cycle history. An answer that read neither depends on the trait table and the question alone (`TraitTable.scala`, the comment on `cacheGround`). Used by F-43, F-65, F-235. Define in: the area part on the checker (`compiler.md`).
- **oracle (the exclusion oracle); cycle history; formula reduction; a size opened**: the checker's terms that F-43 and F-235 use. Define in: the area part on the checker, beside the memos (`rung-solver-speed/REPORT.md` sections 1 and 4 hold them).
- **an `XXX` compile test that asserts a refusal**: in a compiled test folder, an `XXX` test with `compile_err_contains` is green while the checker refuses the program with that message (`tests-writing.md:107`). So such a test can gate a right behaviour, as `XXXFunctionalMethodMeetJoinOfClosedTraits` gates F-43's memo and `XXXBoundCheckSameNameTwoScopes` F-65's. The core definition ("asserts the answer that the specification gives, and fails today ... red when the defect is fixed") misleads here. Define in: the `fortress-repo` core's `XXX` test.
- **a rung's manifest; `expectedCheckerCrash`**: the keys by which a rung declares a crash line, and so keeps the gate green (`climb-batch-workflow.md:23`). Used by F-53. Define in: the area part on the gate, beside "rung".
- **a worker's choice; class `deliberate`**: a choice a worker made at a default and the ledger holds as a row of class `deliberate`, not a decision of the curator. Used by F-282, F-294. Define in: the `fortress-repo` core (`records.md`).
- **a distance target; a later target**: the components that the distance stage checks in one JVM, in its list's order (`tools/distance/run.sh`), each checking the apis it imports. Used by F-295. Define in: the area part on the gate.
- `concepts.md`, "For the skill writer", also lacks: `fortress-repo/references/library.md:45` and `:46` and `compiler.md:168` (false today; R-839 and R-842 fixed; F-282), and `compiler.md:238`'s range of seconds (F-240).

## What the text adds: lengths

Characters of each entry's line, old (at the base) and new; merged and removed entries have no new line.

| Entry | Old | New |
|---|---|---|
| F-42 | 633 | 515 |
| F-43 | 1,194 | 1,176 |
| F-53 | 1,377 | 2,048 |
| F-54 | 740 | merged |
| F-63 | 1,265 | 1,478 |
| F-65 | 786 | 1,393 |
| F-66 | 794 | removed |
| F-231 | 1,124 | 803 |
| F-232 | 1,459 | 1,298 |
| F-235 | 1,157 | 1,528 |
| F-236 | 786 | 775 |
| F-240 | 2,205 | 988 |
| F-254 | 1,099 | merged |
| F-266 | 928 | 729 |
| F-282 | 3,300 | 2,490 |
| F-286 | 1,049 | 2,341 |
| F-287 | 1,198 | 813 |
| F-288 | 1,120 | 597 |
| F-289 | 601 | merged |
| F-290 | 1,311 | 1,320 |
| F-294 | 870 | 984 |
| F-297 | 1,669 | 1,190 |
| F-334 | 926 | 1,001 |
| F-370 | 1,308 | 1,867 |
| F-408 | 1,688 | 1,895 |
| F-108 | 710 | 686 |
| F-111 | 1,364 | 1,903 |
| F-295 | 706 | 861 |
| F-354 | 924 | 911 |
| **Total** | 34,291 (29 lines) | 31,590 (25 lines) |

Openings: 4,564 characters old, 3,258 new. Entries over 600 characters: 29 old, 23 new. Each added sentence is named in its entry's section above, with its reason; none fails the test of "What stays, and what is removed". F-235's bounding sentence passes the test but misleads, which is a wording finding.
