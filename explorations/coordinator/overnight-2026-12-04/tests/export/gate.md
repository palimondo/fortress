PASS WITH HOLDS F-235, R-308
FABLE yes

<!-- The K check of the night of 2026-12-04 on the re-sort's chunk "export" (its run from 832988d7c, output runs/chunks/export/): each gate of GOAL.md with its verdict and evidence, with R07's corrections for the chunks already running, the holds, the apply tried on a scratch worktree of main after the pilot landed, and the measures. -->

# The chunk "export": the gates

Checked against `overnight-2026-12-04/GOAL.md` by `briefs/K-chunk-gate.md`, with the seven checks of `judge/R07-pilot-2.md`, section 5, which the coordinator sent while the check ran. The old entries are FACTS at `832988d7c`, the run's start. None of the chunk's 29 entries, none of its rows (R-430, R-399, R-1113, R-308, R-833, R-1172) and not P-39 changed on `main` since, through the landings of integers (`218489d2a`), comprises (`54fa1d2e2`) and the pilot (`efa97ac60`): a diff of each line. The new texts are the judge's `final.apply`, `final.rewrite` and `final-repoint.md`; `final.apply` equals the writer's `proposals.apply` but for its header. Nothing was run but the record's tools on the scratch copy, `grep`, `sed` and `git`.

## Gate 1, decisions: PASS

The grades came at 04:07 UTC (`grade/grades.md`, graded blind). Unblinded by `/home/user/fortress/tmp/overnight-12-04/arms/export.txt`, copied here as `arms.txt`: A and C read copy q, the new entries; B and D copy p, the old.

| | 4 | E1 | E2 | E3 | E4 | E5 | Total |
|---|---|---|---|---|---|---|---|
| New, A | 3 | 3 | 3 | 3 | 3 | 3 | 18 |
| New, C | 3 | 3 | 3 | 3 | 3 | 3 | 18 |
| Old, B | 3 | 3 | 3 | 3 | 3 | 3 | 18 |
| Old, D | 3 | 3 | 3 | 3 | 3 | 3 | 18 |

New 36 of 36, old 36: the bar of `process-engineering/record-test/2026-12-03/README.md` holds, and no point was lost. With E3's key corrected as the grader's section 5 asks (the onelibrary track), A 17, C 18, B 17, D 17: new 35, old 34; the fact is in neither copy's entries (grades, section 4).

R07's trace, both copies' readers compared on each fact the new text changed, where a loss could hide behind a full score:

- E5, F-235's removed claim 5 ("A new memo of the checker follows the same rule"), on which the key's (a) and (b) rest: both new readers gave the new memo its own switch, default on, from "Each memo has a switch, default on" and the code (A: "Every memo of the checker has a switch, default on (F-235's four ...)"; C the same); D quoted claim 5 from the old copy. No loss.
- E2, F-370's R-1032 sentence, which the new text puts apart from "Where no api gives the type" (the second cold reader's doubt): both new readers took (a)'s `object Counter(start)` from the api and only (f)'s private `Pair` to R-1032, as both old readers did. No loss.
- E1, F-287's and F-297's claims moved to F-286, and E3, F-111's corrected phase list: every reader of both copies decided alike.
- No few words that say whose a decision is were cut: a grep of the 29 old lines for "curator", "deliberate", "default", "decided", "choice" finds none dropped; the new lines add "a worker's choice" twice (below, gate 5).

The grader's notes on the key (E5's existing `pSubMemo`, E3's onelibrary track, E1 (c)) change no copy's score.

## Gate 2, no claim lost: PASS

Each claim of the 29 entries (210 in `plan.md`'s claims blocks, from the map's claims files; 6 gone at the base: F-43's 1 to 3, F-286's 5, F-294's 5 and 6) was found by reading each old line against the new texts, and a sentence diff of each old line against all new lines listed every sentence whose words are not there; each is a cut line number, a removal below, or a move.

- **Kept in their entry** (162 with F-235 held, some reworded or made a bare verdict): F-42 1, 2; F-43 4 to 11; F-53 1 to 7; F-63 1 to 8; F-65 1 to 6; F-231 1 to 3, 5 to 7; F-232 1 to 8; F-235 1 to 7 (held: its old line stands); F-236 1 to 5; F-240 1, 6, 7, 8 (for those three); F-266 1, 2, 6, 7; F-282 1 to 4, 9 to 13; F-286 1 to 4, 6, 7; F-287 1, 3, 5 to 8; F-288 1, 3, 6, 7 (the stage), 8; F-290 1 to 8; F-294 1 to 4, 7, 8; F-297 1, 3 to 5, 7 to 9; F-334 1 to 8 (3 a pointer to F-408, which owns the order by place; 6 kept as evidence, against the map, since `PLAN.md:682` and review-queue item 403 cite it); F-370 1 to 10; F-408 1 to 12; F-108 1 to 4; F-111 1 to 6 (3 corrected); F-295 1 to 4; F-354 1 to 3, 5, 6 (3 narrowed).
- **Moved** (24), each found at its destination with its conditions, tests and report: F-54 1, 3 and F-66 5 to F-53; F-254 1 to 4, 6 to 8 to F-370 (with `OmittedMethodReturnTypeFromApi` and `rung-checker-four-rows/REPORT.md` sections 1 and 5); F-282 5 to 8, F-287 2 and 4, F-288 4 and 5, F-297 2 to F-286 (with the per-site list, `ExportOperatorMatch`, `XXXExportOperatorHeader`, `ExportVarObjectParameter`, `ExportAlignedMembersWalk.fss`, `CovariantCollectionArmsWalk.fss` and the five reports); F-289 1 to 5 to F-111 (claim 3 kept against the map's cut, since `tools/distance/run.sh:33` cites it).
- **Sent to a row** (3): F-266 4 and 5, bare verdicts with R-405 (which holds walk's half, read) and R-1032, F-370 stating both; F-354 4, its 18 of 312, to R-996, which holds it with the 590 of 590 (read).
- **Removed** (15 with F-235 held), each with the decision looked for:
  - F-42 3 (the distance runs every stage, so it sees these errors): F-53 says it, "It runs every checker stage of each component whatever the earlier stages reported".
  - F-54 2, F-66 2 (pointers to F-53): the merge and F-53 itself.
  - F-66 1, 3, 4 (the table lands with each batch; step 8 compares it; never red on its own): a coordinator running the gate decides by `climb-batch-workflow.md`'s commit stage and "The checker count, and a rung whose test is that stage" (`:256`, read: "The total is reported and never red (P-39). A fix can raise it ..."), and F-53 keeps "turns no gate red on its own (P-39)", F-42 the rise.
  - F-231 4 (the solver's share of the time left at climb batch 15): a worker who profiles the checker measures the present (`compiler.md`, "Start with a profile"); and "eight" and the batch chronology, history of a measurement whose conditions the new text keeps.
  - F-240 2 to 5 (15b's times, the rise at 21b, the operators' 15 to 25 %, 22 to 26, the halving at 27): a coordinator judging a stage's time decides by the present value and the like-load rule, which stay; the 37b values checked (below). `fortress-repo`'s `compiler.md:238` range "about 80 to 180 seconds", which `sources.md:1101` sources from F-240, rested on them; the last five gates read about 69, 66, 140, 105 and 110 s (`reviews/batch-37b-review.md`, "The practice's measures, the last five runs", read), so the range is already stale, and `concepts.md` gives it to the skill writer. A worker who uses it decides to run the stage in the background either way.
  - F-254 5 (`BIG LEXICO`'s error at `FortressLibrary.fss:131`, gone): a worker who meets an error there reads the distance's present tables.
  - F-266 3 (the crash before R-620's and R-621's repair): the two tests gate the property.
  - F-288 2 (the zero over the fourteen): F-53's value.
  - F-297 6 (the 12 members a rung added; the prelude's 85): a worker editing an api member decides by F-286's rule and the export check; no live file cites it (`sources.md:912` cites claim 4).
  - Partial: F-282 5's counts "66" and "`String`'s nine" (a past count; F-286 gives `String`'s 14), F-282 7's "or does not declare" (false: the component's `String` declares all 14, F-286), F-288's `reviews/batch-28-review.md` kept, F-54's `batch-28-review.md` section 1 (a past gate's reading).
  Live citations of the merged and removed numbers (`git grep -w` of F-54, F-66, F-254, F-289 and F-94 in the skills, PLAN, the review queue, the workflow, the tools, the tests, FACTS, POSITIONS and the ledger): every one is in `final-repoint.md`, in a rewritten row, or repointed by `record.py merge` (F-296's "(F-289)"); P-39 is set before `remove F-66`.
- **From givers outside the chunk** (5): F-73 3 in F-408, with `XXXInferAmbiguousCoercion` and section 3.2; F-94 3 in F-65, scoped to R-688's measurement (387 s at climb batch 13b's gate, R-688's notes, read); F-281 4 already F-282's ("It reads every top-level operator under its declared name (F-287)"); F-396 14 already F-408's. F-365 7 is not taken while F-235 is held, and stays in F-365, whose pilot line on `main` holds it with its test.
- **Kept for a receiver's chunk**: none; no claim leaves the chunk.

## Gate 3, one subject per entry: PASS

Each new entry answers one question: F-53 the gate's values with what turns the gate red (P-39 cites it for the faults); F-65 the trait table's memos; F-111 how the two stages run, the distance's setting among it (F-289 merged, as the map gives); F-286 the library's apis against their components (the four moved parts); F-370 the types taken from the api (F-254 merged); F-408 the checker's choice among declarations, coerced ones among them. F-235's old line, held, stays as today.

## Gate 4, pointers, not restatements: PASS

R07's mechanical check: no applied opening holds `R-N`, `P-N` or `F-N` (`grep` of the 25 openings of `final.apply`), and `final.rewrite` holds no `F-N` or `P-N`. The three applied rows (R-430, R-399, R-1113) differ from their old lines only by the entry numbers cut and R-430's "F-108's three JVM flags" made "three JVM flags set together" (word diff). After the apply, the rows that name an entry are R-308 (held, below), R-833 and R-1172 (the judge's holds), each as today. Entries name open rows by a bare verdict and a few words (F-266's R-405 and R-1032, F-287's R-834 to R-836, F-294's R-844 and R-834, F-232's R-430, F-108's R-430, F-370's R-841, R-405 and R-1032). Points for the second reader, read here as the few words of the pointer: F-334 quotes R-929's message, 'Comparison method violates its general contract!', for a closed row kept as the evidence of the crash the entry's order closed; F-354's route sentence is R-996's claim, as the route of its own claim. Carried from the old line, not this chunk's to cut: F-53's Detail names the `coordinator` skill's `references/batch.md` (R07, section 6, rule 6: no FACTS entry names a skill), as FJ-integers ruled for F-126.

## Gate 5, true: PASS WITH HOLDS F-235, R-308

Each claim that the map's section 8 or `stale-claims.md` flags is settled in the new text: F-42's pointer for the early return (now F-53 points to F-42; `StaticChecker.checkCompilationUnit` read: returns after `TypeWellFormedChecker`'s and `OverloadingChecker`'s errors, the export check after); F-43's unheld signatures, a limit ("no run has shown a hit"); F-53's "nothing crashes (F-233)" made the count table's `#crash none` (`climb-batch-37b/gate/checker-count.txt`, read); F-63's stale reason (now F-286's rule), "no test gates that edit" (now "read in the code, not run"), its referents ("the count stage measured", the report's "Decisions": "the export check compares return types for equality", read), `QQ`'s `comprises { ... }`; F-65's property (`TraitTable.cacheClauses` reads `fortress.analyzer.clauses.cache`, read); F-66 removed; F-240's times (`#seconds 199 FortressLibrary 128`, load 0.23; 37's 196 and 123 at 0.58; the review's "about 110 s, alone"; read); F-254's line gone; F-266's and F-370's R-1032 kept as a limit with its row; F-286's line number cut; F-290 "Measured once on climb batch 22's code"; F-295's unread `COMPONENT-CRASH` a limit of the revival's own tool; F-111's phase list corrected (`WorldFlip`'s `-stop check` is `throughChecker(compilerPhaseOrder)`, `DistanceMulti`'s `-order check` the same six phases, read); F-354 narrowed to probe Y's section 6 ("this tree's CompilerBuiltin, compiled twice: 312 classes, 16 differ", read).

Added sentences, checked at their source (R07 item 4, from `check.md` and the second cold read): F-42's export-check return; F-53's three faults (`climb-batch-workflow.md`, "`checker_compare` is red only on a crash line no rung declared, a stale shadow ..., or a table with no total"); F-63's R-834 reason; F-65's ground memo (R-688's notes; `cacheGround` default true); F-231's `WALKER_CASES_PER_METHOD` and `HUGE_METHOD_LIMIT`; F-266's `extendWithBindingsFromFnList` and `extractNodeBindings`; F-282's and F-294's "a worker's choice (R-844)" (R-844's class `deliberate`; the `var` drop came with the revival's `96fcd051f`, a rung's choice); F-290's few words on F-321 and F-332; F-294's sections ("Export Statements"; `apis.tex`, "Component and API Identity", read); F-297's `traits.tex`, "Abstract Field Declarations"; F-408's few words on P-181 and P-60; F-108's on P-103. All hold.

Rows read whole (R07 item 3), each sentence that states a behaviour against the entry that owns it: R-430 against F-108 and F-232, R-399 against F-370 and F-53, R-1113 against F-334 (`grep fromLessThan` over `scala_src/` still prints only `Common.scala:69` and `:82`): they hold.

- **F-235, held.** Its new line adds, with F-365's claim 7, "the arrow memo's key is read in `scala_src/types/TypeAnalyzer.scala`, and no test gates it". Its only ground is that F-365's report section names no test (`plan.md`, givers). `compile-ladder/rung-static-argument-inferred/SKEPTIC.md` (its finding on the memo, read) names the memo's old key as one of the two causes that `compiler_tests/GenericFunctionAsValueSameNameCompiled` exposed ("the plain arrow type `Box[\F\] -> ZZ32` ... normalized to the generic function's type, written alike, which then made the instantiation's own constraint false"; "Taken: (b), with the memo's key"), and the pilot's F-365, on `main` since `efa97ac60`, says "gated by `compiler_tests/GenericFunctionAsValueSameNameCompiled`". The clause says more than its evidence, and the record would contradict itself; a worker who changes the arrow memo decides what guards it by that clause. The new text also places "one that opened a size is not kept" after the arrow memo, whose code checks no opened size (`walkArrowType` keeps every answer; the judge's own note). The old line can stay: nothing applied points to F-235's new text (F-65's "The exclusion memo keyed by renamed inference variables is F-235's" holds of the old line), and F-365 keeps its claim. The repair is a few words: "gated by `GenericFunctionAsValueSameNameCompiled` (the skeptic's finding on the memo)" and "The first three mark ..., and keep none that opened a size."
- **R-308, held.** Its rewrite cuts the entry numbers and keeps "Under the compile command's bound `Object` they give 685 (R-412)". F-111 and F-296, which own the compile command's setting, say that `Shell.useCompilerLibraries()` turns the extends-`Object` switch off, so the compile command's implicit bound is `Any`, and the 685 are "with the switch on" (R-412 is FIXED). Rewritten, the row lands a sentence false today whole, with the pointer to F-289 that told it apart cut: the case R07 held R-717 and R-1008 for. Held, the row keeps its old line, and its "(R-412, F-289)" becomes "(R-412, F-111)", since F-289 merges into F-111 (the brief: every pointer to a retired number repointed). The repair: "Under the bound `Object`, the extends-`Object` switch on, they gave 685 on climb batch 22's code (R-412, fixed)", with no entry number.
- Kept, not held: F-370's "An object's untyped value parameter stops the checker with a Java exception (R-1032, whose repair is unsettled)" stands apart from "Where no api gives the type", and R-1032's claim holds that condition; the second cold reader read it two ways, but both new readers of E2 applied it only to the undeclared object, as the old readers did, and the entry's scope sentence covers an object's value parameters. A later pass writes "where no api types it" (the judge's line).

## Gate 6, the opening: PASS

By the form of `judge/R07-pilot-2.md`, section 6, rule 1, the latest Fable judgement of the pilot (with `R03-reader.md` and `R03-upkeep.md`, section 2): one sentence, the main claim or what all claims share, in the subject's own words; no example, limit, defect, second claim, mark or number. The `grep` of gate 4 finds no `R-N`, `P-N` or `F-N` in the 25 openings. The openings that held a second claim, a limit or a row (F-43, F-63, F-65, F-232, F-235, F-236, F-266, F-282, F-286, F-287, F-288, F-290, F-295, F-334, F-354, F-408, F-108, F-111) hold one now. F-53's and F-240's carry the gate's values with their gate, the one entry each that states them. F-111's joins the stages' phases and the distance's setting as how the two stages run, the subject the map merges F-289 into; F-108's "With three JVM flags set together" is the claim's own condition; F-266's message is the name a search uses.

## Gate 7, the checks: PASS

On a scratch worktree of `main` at `76dc3dead` (integers, comprises and the pilot applied), `/home/user/fortress-k-export`, removed after; first tried without holds at `f59dbae34`, the same checks passing.

- `check-index.sh` before: exit 1, 413 lines (notes without a line, as on `main`).
- `tests/export/apply.sh /home/user/fortress-k-export`: the guard, "28 entries, 3 rows and R-308, P-39 and 13 repoints as at 832988d7c; 22 pointers resolve"; `ledger-clarity/apply.py` on `final.rewrite` without R-308: R-430, R-399, R-1113 (1,045, 956, 1,095 characters); R-308's old line with "(R-412, F-111)" (757); `record.py set P-39` ("the faults that F-53 names"); `record.py apply` without F-235: 24 lines, each equal to its `final.apply` line, F-54 into F-53, F-66 removed, F-254 into F-370, F-289 into F-111, "F-289: pointers rewritten in F-296"; 13 repoints in 6 files; `ledger.py check`: 1,240 rows, 0 fail the template; step 7: `merge F-94 into F-227` (F-227 unchanged), F-73's claim 3 and its test cut (the pilot landed), F-235 and F-365 unchanged.
- `record.py check --base HEAD`: "FACTS.md 334 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, size 2", as on `main` (339 entries, the same report).
- `ledger.py landing-check HEAD`: "76dc3dead..HEAD: no finding".
- `check-index.sh` after: the same 413 lines.
- Run again on the applied tree, the guard stops before writing and names every entry, row, P-39 and repoint.

`apply.sh` writes the README's steps 0 to 7: the holds in `HOLD_ENTRIES` and `HOLD_ROWS`; the 13 repoints of `final-repoint.md` by their words (its line for `sources.md:1101` changes nothing now); step 7 for the landed chunks. Paths to commit: FACTS.md and FACTS-history.md, POSITIONS.md and POSITIONS-history.md, the ledger and its history, `PLAN.md`, `review-queue.md`, `climb-batch-workflow.md`, `tools/distance/run.sh`, both skills' `references/sources.md`, the chunk folder (without the logs and `*.done`) and this folder.

## The holds

- **F-235** (gate 5): its old line stays. Duplicated: nothing; F-365's claim 7 stays in F-365 alone, which states it with its test. Kept from the old line: its line numbers, "A new memo of the checker follows the same rule", and its three-claim opening, as today.
- **R-308** (gate 5): its old line stays, its F-289 made F-111. Kept: its "F-53", "F-111" and "F-290" (a row naming entries, as today) and the stale sentence, as today.
- The judge's holds stand: R-833 (the template refuses its rewrite, 301 characters of claim) and R-1172 (its "F-290 counts it as `File`'s one error" contradicts F-290's source), each keeping its "F-290", as today.

## Decisions

- F-235 is held for one clause rather than passed with a note, as the judge did: the pilot's F-365 landed with the opposite claim and its source, so applying would put a contradiction into the record; the hold costs this chunk F-235's clearer scope and the arrow memo's move. A second reader should rule on it.
- R-308 is held by R07's item 3, and its pointer to F-289 is repointed inside the held line, by the brief's rule for retired numbers; the alternative, the rewrite applied, lands the stale sentence with no pointer to tell it apart. A second reader should rule on it.
- Step 7 for the pilot: F-73's claim 3 is cut with "and the refusal of a tie by `XXXInferAmbiguousCoercion`", as the pilot's judgement line says ("with `XXXInferAmbiguousCoercion`, F-408's now"), against this chunk's judgement, which has F-73 keep the test: the test gates only the claim that leaves, and F-408 names it.
- E5's removal of F-235's claim 5 is moot under the hold; gate 1 shows no loss from it.

## For the applier and the coordinator

- The pilot's step-7 line for F-365 ("cut from F-365 its sentence 'The memo of normalized arrow types ...' ... and repoint each line that cites F-365 for it to F-65") does not apply: F-235 is held and F-65 never took it. `apply.sh` leaves F-365 as it is.
- Comprises' line is done in `apply.sh`: F-94 retires into F-227.
- Waiting: F-281's claim 4 (chunk overloading; F-282 holds it) and F-396's claim 14 (chunk runtime; F-408 holds it), each cut from its giver when its chunk lands.
- For the skill writer, beside `concepts.md`: `fortress-repo`'s `references/sources.md:164` and `:189` cite F-108 by its old title ("... in an order that is not a property of the program"), and `:194` F-111's ("read only the compiler's phases ..."); the title queries find them through the history. `compiler.md:238`'s range waits for `concepts.md`'s line.
- For the coordinator: `climb-batch-workflow.md:256`'s "it hides 27 to 35 errors depending on build order" is false by F-43 (the judge's line). The grader's section 4 proposes two facts no entry holds: the onelibrary track's compile of `FortressLibrary` (beside F-53's "turns no gate red on its own") and `TypeAnalyzer`'s `pSubMemo` with `fortress.analyzer.subtype.cache` (beside F-235).

## The measures

From the scratch copy, against `main` at `76dc3dead`:

- FACTS: 434,204 characters to 431,670 (−2,534); 434,351 bytes to 431,817; 339 entries to 334.
- Openings, `facts-extract.sh 'titles:'`: 59,405 bytes to 57,927 (−1,478); bold titles 56,769 characters to 55,322 (−1,447). The chunk's openings: 4,564 characters in 29 to 3,220 in 25.
- The chunk's lines: 34,291 characters in 29 to 32,187 in 25 (−6.1 %; F-235's old 1,157 kept). Outside the chunk: F-73 1,448 to 1,207 (step 7), F-94's 184 retired.
- Claims: 210 in `plan.md`, 6 gone at the base; 162 kept, 24 moved, 3 sent to a row, 0 kept for a receiver's chunk, 15 removed (16 as written; F-235's claim 5 kept by its hold). From givers: 4 placed (2 written, 2 already held), F-365's claim 7 not taken (held).
- Rows: 3 rewritten (R-430, R-399, R-1113); R-308 held with one pointer repointed; R-833 and R-1172 held; 0 added.
- Entries over 600 characters: 307 to 302 in FACTS; in the chunk, 29 of 29 to 24 of 25 (F-288's 597 the one under).
- Tokens that the writer stream wrote: 311,060 (`judgement.md`).
