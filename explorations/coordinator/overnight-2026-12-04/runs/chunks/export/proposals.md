<!-- The writer's proposals for the re-sort's chunk "export", 2026-12-04: for each entry, where each claim of its old text stands now, by the claim numbers of plan.md, the claims that come in, the departures from the map, the sentences added with the decision that each changes, and the questions; each entry's whole new line is in clean.txt and in proposals.apply. -->

# Proposals for the chunk "export"

Files: `proposals.apply` (25 entry lines, 3 merges, 1 removal), `proposals.rewrite` (6 rows), `repoint.md`, `concepts.md`, `clean.txt`. No `proposals.add`: no new row is needed. No `splits/`: the four entries that give claims (F-282, F-287, F-288, F-297) give them to F-286, an existing entry of the chunk. Nothing was run; every settlement is a bounded read of the code, a test, a row or a report, most of them the assessment's, checked again where named below.

Lengths: the 29 old lines hold about 34,300 characters; the 25 new lines hold 31,590. `record.py check` gives each entry's length. Entries that grew: F-53 (takes F-54 and F-66's faults), F-65 (takes F-94's memo), F-235 (takes F-365's memo), F-286 (takes four parts), F-370 (takes F-254), F-408 (takes F-73's coerced tie), F-111 (takes F-289).

Givers outside the chunk: F-73 (claim 3, to F-408), F-94 (claim 3, to F-65) and F-365 (claim 7, to F-235, against the map's F-65) keep their claims until this chunk lands; the applier then cuts each by the giver's words quoted in its section below. F-281's claim 4 and F-396's claim 14 were already held (F-282, F-408). No entry of the chunk gives a claim to an entry outside it.

Meaning is unchanged in every entry, except where a claim found false or beyond its support is fixed from its source: F-63 (claim 7), F-65 (claim 2), F-111 (claim 3), F-354 (claim 3), F-53 (claim 5's evidence), F-282 (claim 7's "or does not declare"), named in each section.

## F-42

- Claim 1 stays: the opening, and the mechanism by `StaticChecker.checkCompilationUnit` in place of `StaticChecker.java:268-279`.
- Claim 2 stays (fix round): "So clearing an early error can raise the checker count, which sees only the errors before each unit's early return." The skill's `sources.md:812` cites F-42 for `compiler.md`'s count-stage passage, which restates the claim, so by `resort.md` it is not removed.
- Claim 3 removed: F-53 states that the distance runs every stage of every unit.
- Added: "and it returns before a component's export check when `OverloadingChecker` found errors" (read in `StaticChecker.checkCompilationUnit` at the base: the return after `checkOverloading`'s errors). It changes a decision: a worker who clears an overloading error can then meet export errors. Added: "A compilation unit is an api or a component", the old opening's parenthesis moved into the body.
- The pointer for the early return: settled; F-53 keeps "each unit stops at its first failing checker stage" and now points to F-42.

## F-43

- Claims 1 to 3 gone at the base (map). Claims 4 to 11 stay. The opening keeps claim 5 alone; claim 4 (the property and the gate's stages) is a sentence of the body.
- "(R-562)" cut: the row is FIXED and its reproducer `XXXFunctionalMethodMeetJoinOfClosedTraits` is the entry's test. "At the fix" made "When the key was fixed".
- Claim 7 settled as a limit, not a defect for a new row: `pilot-2/f43-settled.md` section 2 reads it in the code, and neither the specification nor the team's design asks for a memo. `tools/checker-count/run.sh:47` and `tools/distance/run.sh:42` cite it.

## F-53 (takes F-54 and F-66's claim 5)

- Claims 1 to 7 stay. Claim 3's "(F-54)" is replaced by F-54's claim 1 itself. Claim 4 now names both `Char` and `FortressLibrary`, from F-54's claim 3, with the pointer to F-334 for the crash that closed. Claim 5's "nothing crashes (F-233)" is replaced by its support, the count table's `#crash none` line (read at `climb-batch-37b/gate/checker-count.txt`). Claim 6's "the faults that F-66 names" is replaced by F-66's claim 5, the three faults.
- Added: "(F-42)" after "each unit stops at its first failing checker stage", since F-42 owns that rule. Added: "Evidence: the two tables of climb batch 37b's gate", the kind of the entry's evidence.
- Read at the base: climb batch 37b's gate is the newest landed gate; its `distance.txt` and `checker-count.txt` read `#total 0` and `#crash none`.

## F-54, merged into F-53

- Claim 1: F-53, "It classes the errors by root cause in the `#class` rows ...". `table.py:112` cut.
- Claim 2: removed, a pointer to F-53 itself.
- Claim 3: F-53, "At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none`". Its pointer to F-233 was beyond its support, as F-53's was; the table's line replaces it. `reviews/batch-28-review.md`, section 1, removed: it is a past gate's reading, and the decision (which values a rung starts from) rests on the last gate's tables.
- `review-queue.md:759` and `:763` cite F-54: `repoint.md`.

## F-63

- Claims 1 to 4 stay. Claim 1 now points to F-286 for "abstract", the library's rule, since F-286 owns the api's abstract members; the stale reason (the component's `String` defined neither method) is not in the entry.
- Claim 5 stays, its referent named: the refusal was measured by the count stage of the report's rung ("The recorded pass": the 2 duplicated `String` declarations and the `List.zip` error gone at count 103).
- Claim 6 stays, joined to claim 5's second half: "so the export rules chose (the report's "Decisions")", from the report's "Both choices read 103".
- Claim 7 fixed: "no test gates that edit" was false in part. Now: the export check would refuse another return type, and the count and distance stages run it over the api to its end; read in the code (R-834: the check asks the api's own header, return type included), not run.
- Claim 8 stays, with F-64's refusal named in words.
- The opening states what the four declarations share. "`Condition` is the sequential generator trait" stays, without its line number.
- Settled: R-355 (`PureList.fsi`'s `List` header) and R-357 (`IntMap`'s clause) do not bear on this entry, so it names neither.
- Question for the curator: none. The message of the `Condition.map` error that the relaxation showed is not read again (its probes are gone); the entry needs only the reasons.

## F-65 (takes F-94's claim 3)

- Claims 1, 3 to 6 stay. Claim 2 fixed: `FORTRESS_ANALYZER_CLAUSES_CACHE` is in no file; `TraitTable.cacheClauses` reads `fortress.analyzer.clauses.cache`.
- Incoming, F-94's claim 3, from its words "A memo on the trait table keeps the count stage within its 900-second limit (R-688)": the sentence "The memo of answers that read no context, `cacheGround` [...] at climb batch 13b's gate." The memo is named from R-688's notes and `TraitTable.scala` (`cacheGround`, "every analyzer over the table shares it"); the limit is scoped to its measurement, 387 s at climb batch 13b's gate, from R-688's notes. R-688's number is cut (FIXED). Its test, the count stage, and `XXXBoundCheckSameNameTwoScopes`, which R-688's notes name for the memo's exactness, come with it, and `perf-probes/checker-speed/REPORT.md` sections 6 ("The fix") and 7 ("Measurements"). The opening, as it stands now, names "the subtype and exclusion answers that read no context", which leads a reader who searches for the trait table's memo there. F-94's tests (`OverloadTwoBoundsClosed*`) gate the bound, not the memo, and stay in F-94.
- Departure from the map: F-365's claim 7 (the arrow-type memo) goes to F-235, not here. The memo is `TypeAnalyzer`'s `normalizeArrowTypeMemo`, per analyzer, not the trait table's; F-65's opening could lead to it only by holding a second claim. F-235's opening names the analyzer's memos.
- Added: "The exclusion memo keyed by renamed inference variables is F-235's." It changes a decision: `sharedExclusions` is also on the trait table, and a reader who audits the trait table's memos would otherwise look for it here.
- The opening widened: it states what the entry's memos share. "and the memo changes no answer" moved to the body, since it is shown for the clauses memo only.

## F-66, removed

- Claim 1 (the table lands with every batch beside `summary.txt`), claim 3 (step 8 compares it with the newest landed table) and claim 4 (the total never red, P-39): removed. Decision looked for: a coordinator or a rung worker who runs the gate. `coordinator/climb-batch-workflow.md`, "The checker count, and a rung whose test is that stage", holds each word for word, and F-53 keeps "turns no gate red on its own (P-39)".
- Claim 2 (its total is F-53's count): removed, a pointer to F-53.
- Claim 5 (the three faults that turn the gate red): moved to F-53, against the map, which removes the whole entry. P-39, `coordinator/references/sources.md:48` and review-queue item 403 cite F-66 for it, so it is moved, not removed (`resort.md`, "What stays, and what is removed").
- Settled: no `#stopped` sentence is left at the base; the table lives under `compile-ladder/climb-batch-<N>/gate/`.

## F-231

- Claim 1 stays, without "eight" (`ScalaAstGenerator` splits by `WALKER_CASES_PER_METHOD`; the count follows from the constant, which is the name to search for).
- Claim 2 stays (the opening's history clause moved into the body).
- Claim 3 stays, scoped to climb batch 15's code on an idle machine; the repair chronology (R-680, F-233, climb batch 15b) removed. Decision looked for: a worker who compares a stage's time with this one; the code and the machine are the conditions that matter, and the batch that landed the two changes changes nothing.
- Claim 4 removed, as the map says: the solver's share of the remaining time is history that F-235's memos answer.
- Claims 5 to 7 stay. `HUGE_METHOD_LIMIT` named, read in `WalkerJUTest`.

## F-232

- Claims 1 to 8 stay. The opening's limit ("except at inference variables, walk's wrapped values and the nodes that hold them") moved to the body: "Two kinds of value still hash through identity hashes, and so do the nodes that hold them."
- Claim 5's defect stays a bare verdict with R-430 and a few words on the row.
- Claim 6's "since R-737's repair" cut (FIXED); the test `OmittedReturnTypeFromApi` stays as its evidence. Its pointer to F-254 is now F-370, which takes F-254.
- Line numbers cut: `build.xml:698-716`, `NodeFactory.java:1166-1184`, `_WrappedFValue.java:170-177`.

## F-235 (takes F-365's claim 7)

- Claims 1 to 4, 6, 7 stay. Claim 5, "A new memo of the checker follows the same rule", removed. Decision looked for: a worker who adds a memo. The `fortress-repo` skill's `compiler.md`, item 5, which every worker loads, tells the audit that a new memo needs, so the reader decides the same without it. No live file cites F-235 for it.
- For the applier, F-365's words at the base, by which it cuts the claim from F-365: "the memo of normalized arrow types keys an arrow type by its static parameters too, so that a generic function's type and an instance written alike are not taken for each other".
- Incoming, F-365's claim 7, from its words: the sentence "An arrow type's normalization is memoized on the analyzer (`normalizeArrowTypeMemo`) and keyed by its static parameters too, so that a generic function's type and an instance written alike are not taken for each other", with its switch `fortress.analyzer.normalize.arrow.cache` and "the arrow memo's key is read in `scala_src/types/TypeAnalyzer.scala`, and no test gates it" (read in the file; F-365's report holds no sentence on the memo, and none of its tests is named for it). The opening names "the normalization of arrow types".
- Settled, scope: the opening names the memos that the entry holds; "The trait table's other memos are F-65's, and the overloading checker's is F-43's" bounds it. Added for that reason: a reader who audits the checker's memos would otherwise take these for all of them.
- Line numbers replaced by `cacheReduce`, `cacheExclusions`, `sharedExclusions`, `cacheTypeCons`.

## F-236

- Claims 1 to 5 stay. The opening's second claim (a test fails when that changes) moved to the body. "a misc-track test" made "a test of the misc track". `PLAN.md:499` cites the methods that nothing runs: kept.

## F-240

- Claims 1, 6, 7 stay. Claim 6 now says which source gives which time: the count's from the file times of the gate's log, the distance's from its table's `#seconds` row (read at the base: 199 s, `FortressLibrary` 128, load 0.23 at start).
- Claims 2 to 5 removed, as the map says. Decision looked for: a coordinator who judges whether a stage's time moved. Claim 7's rule (compare only under like load) and claim 1's present values decide it; the past gates' times and their causes change nothing. `fortress-repo/references/sources.md:1101` cites F-240 for `compiler.md`'s range "about 80 to 180 seconds", which rested on the removed claims. The range is listed for the skill writer in `concepts.md`, against the present measure (about 66 s to 140 s over the last five gates), and `sources.md:1101` is in `repoint.md`. The record-landing tools cite F-240 for claim 1.
- Claim 8 kept for claims 1, 6 and 7 only: the gate's log, `reviews/batch-37b-review.md`'s measures ("about 110 s, alone"), `climb-batch-37b/gate/distance.txt`, and `reviews/batch-16-review.md` section 2 for the load rule. The other eleven reviews removed with claims 2 to 5.

## F-254, merged into F-370

- Claims 1 to 3: F-370, "A function or method that leaves out its return type takes it from the one api declaration of its name [...] left as written."
- Claim 4: F-370, "So the choice does not depend on the JVM's identity-hash order [...] (F-232)", a condition with its pointer.
- Claim 5: removed, as the map says. Decision looked for: a worker who meets an error at `BIG LEXICO`. The error is gone from both stages, and the distance's tables show the present. Settled: the declaration is at `Library/FortressLibrary.fss:130` at the base, `:131` its body; the line goes in any case.
- Claim 6: `ApiTypeExtractor.scala` named in F-370's evidence; the line numbers cut.
- Claims 7, 8: F-370, with `OmittedMethodReturnTypeFromApi` and `rung-checker-four-rows/REPORT.md` sections 1 and 5.
- `fortress-repo/references/sources.md:730` and `:797`, and R-399's notes, cite F-254: `repoint.md` and `proposals.rewrite`.

## F-266

- Claims 1, 2, 6 stay. Claim 7 stays as the methods' names, `extendWithBindingsFromFnList` and `extractNodeBindings`, in place of `STypeEnv.scala:75` and `:200`.
- Claim 3 removed, as the map says: the crash before the fix (R-620, R-621, FIXED). Decision looked for: a worker who changes `STypeEnv`; the two tests gate the property.
- Claim 4 cut to a bare verdict: F-370 states the case, and R-405 holds it, also under walk.
- Claim 5 cut to a bare verdict: F-370 states it, with R-1032, whose repair is unsettled (CONTESTED on the repair, not on the behaviour; its reproducer asserts the exception).
- Map's note: "F-370 says claims 4 and 5 too". F-266 keeps one pointer to F-370 with the two rows and a few words.

## F-282 (gives claims 5 to 8 to F-286)

- Claims 1 to 4, 9, 12, 13 stay. Claim 2's `var` exception is marked as a worker's choice with R-844 (class `deliberate`). Claim 13 keeps R-26 with a few words.
- Claims 5 to 8 moved to F-286, the sentences "`FortressLibrary.fsi` writes `abstract` [...]", "The api leaves out the subscripts [...]", "Where the api's type is the contract [...]", and "So the export check finds no difference [...]". Claim 5's counts "66" and "`String`'s nine" removed: 66 is a past count (climb batch 22's 57 and rung T's nine), and `String` writes 14 today (F-286). Decision looked for: a worker who writes an api member; the library's rule decides, not the total. Claim 7's "or does not declare" removed as false today: the component's `String` trait declares all 14.
- Claim 10 stays; `ExportAlignedMembersWalk.fss` moved to F-286, not copied, since it gates walk's values of the moved members only.
- Departure from the map: the map copies claim 10's tests to F-286. F-286 takes only the per-site list, `ExportVarObjectParameter` and `ExportAlignedMembersWalk.fss`. The other tests of the export check test it on small programs of their own, not the library's apis, so they serve F-282's claims and not F-286's. Claim 11 stays, and its first two reports, which list the restated members, are copied to F-286.
- F-281's claim 4 is held by "It reads every top-level operator under its declared name (F-287)".
- `fortress-repo/references/sources.md:859`, `:881`, `:891` cite F-282 for moved claims: `repoint.md`.

## F-286 (takes four parts)

- Claims 1 to 4, 6, 7 stay; claim 5 gone at the base (R-607). Claim 3's `List.fsi:55` cut (a comment; the clause is at `:57`).
- Incoming, from F-282: claims 5 to 8 (above), with its tests' per-site list, `ExportAlignedMembersWalk.fss` and the reports `rung-export-align` and `rung-export-last`.
- Incoming, from F-287: claims 2 and 4, "The twelve apis' 157 top-level operator declarations match their components. The 9 that differed [...]", with `ExportOperatorMatch`, `XXXExportOperatorHeader` and `rung-export-operators/REPORT.md`.
- Incoming, from F-288: claims 4 and 5, "`CovariantCollection`'s api states [...] as F-282 gives", with `ExportVarObjectParameter`, `CovariantCollectionArmsWalk.fss` and `rung-list-imports/REPORT.md` sections 1 to 3. `reviews/batch-28-review.md` section 1 is not copied: it serves F-288's claim 1.
- Incoming, from F-297: claim 2, "The component declares every member that the api writes `abstract`", with the per-site list.
- The opening widened from `String` alone to the library's apis (the assessment, item 7): each incoming claim is about the library's apis against their components, and none about `String`. Claim 1 is now a sentence of the body.
- Claim 4 now reads as the whole api's evidence, with F-53's zero.

## F-287 (gives claims 2 and 4 to F-286)

- Claims 1, 3, 5 to 8 stay. Claims 5 and 6 are bare verdicts with R-834, R-835, R-836 (R-834 and R-836 CONTESTED: kept as limits with their rows). `ExportChecker.scala:275`, `:597-606` cut.
- Claims 2 and 4 moved to F-286. Claims 7 and 8 copied there.

## F-288 (gives claims 4 and 5 to F-286)

- Claims 1, 3, 6, 8 stay. Claim 2 removed, as the map says: the zero over the fourteen is F-53's value. Decision looked for: a rung's starting values, which F-53 gives.
- Claims 4 and 5 moved to F-286. Claim 7: the distance stage stays; `ExportVarObjectParameter` and `CovariantCollectionArmsWalk.fss` moved to F-286, not copied, since they gate only the moved part. This departs from the map's "copies", for that reason.
- Line numbers cut. `PLAN.md:37` and `climb-batch-workflow.md:264` cite F-288 for claim 1: kept.

## F-289, merged into F-111

- Claim 1: F-111's opening ("the distance stage under the compile command's own setting") and its sentence "The distance stage's default setting [...] the implicit bound is `Any`".
- Claim 2: the same sentence, by `Shell.useCompilerLibraries()`'s first line; `DistanceMulti.java:79-92` and `Shell.java:378` cut.
- Claim 3: kept in F-111, against the map, which cuts it: "With the switch on, on climb batch 22's code, the twelve gave 685 errors, 580 of them on the bound `Object`." `tools/distance/run.sh:33` cites F-289 for it, and it changes a decision: whoever would run the distance under another setting.
- Claim 4: F-111's evidence, "the setting is observed in the stage's own run [...]".
- Claim 5: F-111's Detail.
- `PLAN.md:37`, `climb-batch-workflow.md:264`, `run.sh:33` and R-308's notes cite F-289: `repoint.md` and `proposals.rewrite`. F-296's pointer is repointed by `record.py merge`.

## F-290

- Claims 1 to 8 stay. The opening states the subject; the counts moved to the body with their tree ("Measured once on climb batch 22's code").
- Question for the curator: F-290 calls `File`'s one error on `832f7d0d91` "an export error". R-1172's notes take it to be the `characters` return-type error between `File`'s `FileReadStream` and `FileSupport`'s `ReadStream` (found at `f9aca7fa2d`), which is a check of a method against the one it overrides, not the export check. No bounded read settles whether the two are one error, so both texts stay as they were.

## F-294

- Claims 1 to 4, 7, 8 stay; claims 5 and 6 gone at the base. Line numbers replaced by the sections "Export Statements" (both copies) and `apis.tex`, "Component and API Identity" (read: the passage on a matching definition). The pointer to P-158 carries a few words.
- Claim 4 marked as a worker's choice, as R-844's class `deliberate` says. Claim 7 stays a limit with R-834.

## F-297 (gives claim 2 to F-286)

- Claims 1, 3 to 5, 7 to 9 stay. Line numbers replaced by `equalListMembers`, `equalAbstractMember` and `traits.tex`, "Abstract Field Declarations".
- Claim 2 moved to F-286; claim 8's per-site list copied.
- Claim 6 removed, as the map says. Decision looked for: a worker who edits an api member decides by the library's rule (F-286) and the export check, not by the list of the 12 that a rung added or by the prelude's 85. No live file cites it (`sources.md:912` cites claim 4).

## F-334

- Claims 1, 2, 4, 5, 7, 8 stay. The opening keeps the order; "so no call stops it at 32 candidates or more" is the body's first sentence. Claim 2's line numbers cut; the files are named.
- Claim 3 made a pointer to F-408, which owns the order by place.
- Claim 6 kept as evidence, against the map: it is claim 1's observed evidence (the sort that it replaced crashed in `value object Char`, R-929), and `PLAN.md:682` and review-queue item 403 cite F-334 for that closure. R-929's number stays, as the entry's evidence, though the row is closed.

## F-370 (takes F-254)

- Claims 1 to 4, 6 to 10 stay. Claim 5 (the pointer to F-254) is replaced by F-254's claims 1 to 4.
- Claim 7 kept as a limit with R-1032 and "whose repair is unsettled" (CONTESTED).
- Claim 8's line numbers cut. Claim 9 now names both return-type tests.

## F-408 (takes F-73's claim 3)

- Claims 1 to 12 stay. The opening's limit and row (the kept tie, R-1136) moved to the body; claim 7 cut to a bare verdict with R-1136.
- Incoming, F-73's claim 3, from its words: "A coerced declaration ranks below one that needs no coercion. A tie among coerced declarations is refused, "Ambiguous coercion", outside three narrow cases", with `XXXInferAmbiguousCoercion` and `rung-inference-checker/REPORT.md` section 3.2, copied from F-73, which keeps both for its own claims. The opening names coerced declarations ("coerced or not"), so a reader who searches for "Ambiguous coercion" or a coerced declaration's rank is led here.
- F-396's claim 14 is held by claim 10, gated by `ComprisesSelfListedTypeCompiled`.
- P-181 now carries a few words on what it holds.
- F-73 keeps its claim 3 until this chunk lands; the applier then cuts it from F-73 by its words above.

## F-108

- Claims 1 to 4 stay. The opening no longer restates R-430's claim: it states the entry's own finding, the order fixed by the three flags. Claim 1 is a bare verdict with R-430.
- The skill's `interpreter.md:109` disagrees ("On one core"): `concepts.md`, "For the skill writer".

## F-111 (takes F-289)

- Claims 1, 2, 4, 5, 6 stay. Claim 1's "cannot move" is read in the code, not measured, and the evidence says so. `climb-batch-workflow.md` and the coordinator skill cite F-111 for `STAGE_BLIND`: kept.
- Claim 3 fixed: since 2026-10-24 the count stage runs `WorldFlip -stop check`, `PhaseOrder.compilerPhaseOrder` cut after the type check (`tools/checker-count/run.sh`'s header; `WorldFlip.throughChecker`). Both stages call `Shell.compilerPhases`.
- Claim 6's line numbers cut; the classes named.
- Incoming: F-289, above. The opening names the distance stage's setting, so a reader who searches for the bound `Any` or the stage's setting is led here.

## F-295

- Claims 1 to 3, 5 stay. `@@SC` and `@@TC` defined in the entry: no other entry uses them. Fix round: the definitions now follow the scripts. `add-patch.py` prints `@@SC STAGE`, `ERR`, `CRASH` and `CRASHAT`; `shadow-patch.py` prints `@@TC API`, `COMPONENT`, their errors, and the crash lines of a unit or a declaration. The opening's "so" clause moved into the body.
- Claim 4 settled as a limit, not a row (`remains.md`, section 3): the tool is the revival's distance stage, not the team's; neither the specification nor the team's design asks for the case; `rung-list-imports/REPORT.md` calls it a tool's gap with no row. The miss is not on purpose (the zero audit, A.3, flagged it).
- Line numbers cut.
- Question settled by the check: `add-patch.py` catches a crash only inside the stages that it wraps. A throw outside them (`TypeNormalizer`, the index, the trait table, the analyzer's construction) prints only `@@TC COMPONENT-CRASH`. So the limit keeps its weight, and the entry now names that condition.

## F-354

- Claims 1, 2, 5, 6 stay. Claim 2 is a bare verdict with R-996.
- Claim 3 narrowed to its support (probe Y, section 6): two cold compiles gave equal classes for `832f7d0d91`'s code; with probe Y's patch applied to that code, 16 of 312 classes of `CompilerBuiltin` differed. "This tree" in the probe is its scratch tree, not the record's.
- Fix round: the opening is now the entry's own claim, that a comparison of jars cannot show the compiled code unchanged. R-996's claim, that different builds need not give the same bytes, moved into the body. The count "590 of 590" left to R-996, which holds it.
- Claim 4 (18 of 312 under another hash mode) left to R-996, which holds it. Decision looked for: none beyond claim 1's; the row carries the measurement.

## Ledger rows (`proposals.rewrite`)

- R-430: "F-108's three JVM flags fix it per library" made "three JVM flags set together fix it per library"; "(F-232)" cut. The first path keeps its full form, `interpreter/evaluator/values/Constructor.java`, so the others have their base. Row: 1,045 bytes; notes about 695.
- R-399: "(`091ec54df`, F-254)" made "(`091ec54df`)"; "(F-53)" cut. Row: 956.
- R-308: "(F-53; ...)" made "(...)"; "(R-412, F-289)" made "(R-412)"; "the library's other components F-290" said in words. Row: 786.
- R-1113: "(F-334)" cut. Row: 1,095.
- R-1172: "F-290 counts it as `File`'s one error" made "The record counts it as `File`'s one error by the distance stage's driver" (see F-290's question). Row: 1,022.
- R-833: "as P-12's step after the switch-over needs" made "as the curator's step for walk after the switch-over needs"; "(F-290)" cut; "(P-59's limit)" made "the curator accepts this limit until the switch-over", since P-59 is the curator's acceptance and not a worker's choice; one path shortened; "`grep -rl CoercionInvocation` over `interpreter/` finds no file" made "No file of `interpreter/` names `CoercionInvocation`" to keep the row under 1,200. Row: 1,195 bytes.

## The fix round, from `check.md`

Each point of `check.md` is fixed, with the wording that it proposes unless this list says otherwise.

- F-42: claim 2 kept (coverage); "the overloading check, with its return-type checks".
- F-43: "run with it off"; "When the key was repaired".
- F-53: "(F-334: the checker's new order, which closed the crash in `Char`)".
- F-63: the opening names the export rule and the compiled export check, and "apis"; `Condition.map`'s reason is the compiled check's equal return types (R-834); claim 7 says that the export check compares the `FortressLibrary` component with its api.
- F-65: "The ground memo's test"; the ground memo is on by default (`TraitTable.scala`).
- F-231: the measurement's code includes the repair that lets the checker check a block's local functions.
- F-232: the opening says that node hashes start from class names; the "one order" sentence keeps its condition.
- F-235: the opening lists the four memos only; the "every input" rule and the timing and audits are stated for the first three, since the sources do not cover the arrow memo there; the analyzer's other memos are named as outside the entry.
- F-240: the claims stay removed; the skill's range goes to the skill writer (above).
- F-266: the opening's example cut: "with 'Missing parameter type for' the parameter".
- F-282: the departure from the map on claim 10's tests is stated (above). Three skill lines listed for the skill writer.
- F-286: the opening is "The apis of the fourteen components that the distance checks state the same members at the same headers as their components"; "by the library's rule" restored to F-287's claim 4.
- F-290: the pointers F-321 and F-332 carry their words.
- F-334: the sentence on the replaced sort no longer reads as a contradiction.
- F-370: the compiled checker refuses the parameter; R-405 gives the case on both paths.
- F-408: the R-1136 sentence keeps "in a set that the overloading check accepts"; P-60's tie has its words.
- F-111: `climb-batch-workflow.md:260` quotes the old opening and is in `repoint.md` (the check named `:262`; the line is `:260` at the base).
- F-295 and F-354: above.
- Rows: R-833 and R-430 (above).
- `concepts.md`: added context, the checker's terms, the compiled `XXX` refusal test, a rung's manifest, a worker's choice, and a distance target; for the skill writer, `library.md:45`, `:46`, `compiler.md:168` and `:238`.
- Not taken: F-288's optional wording on "the distance measures the checker". The check found no source that says more, so the base's words stay.

## Questions for the curator

- F-290: whether `File`'s one export error on `832f7d0d91` is R-1172's `characters` return-type error, a check of an override and not the export check. No bounded read settles it; a run of the distance stage's driver over `File` would.

## For the coordinator

- `coordinator/climb-batch-workflow.md:256` says the overloading memo "hides 27 to 35 errors depending on build order", which F-43 makes false (`concepts.md`, "For the coordinator").
- R-688 (FIXED) is the evidence of the shared memo's time in F-65; its number is cut from the entry, and nothing in the ledger changes.
