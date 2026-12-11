<!-- The combined post-batch review of climb batch 40b, run 2 of the two runs of `coordinator/CLIMB-BATCH-40.md`, six rungs (D, the code generator's lazy initialisation, byte orders, bridges, dispatch arms and a whole array's printing, with R-996's last orders; C, the checker's overloading forms and an object's field scope; N, the checker's numerals at their meeting and an array literal's written static arguments; W1, walk's overloading; W2, walk's numerals, sizes and literals; Z, decision D's sized types for C4 and the APL program), all approved, N after a ruling, its first gate red on one listed program and green after the review judge's repair, by a review worker reading only: the landed changes against the decisions on record and the library's way, each decision in one line, the team's tests rewritten, the count's table, step 7 and the gate, microGPT under walk against P-30 and compiled after the run with the coordinator's probes, the misses by kind, the briefing's use, re-measuring and the rungs' size, the cost in three spans with the probes on their own lines, events, the routing check, the skill sentences made false, and a section for the curator. -->
<!-- Base `0f595ad34f1f61ac2b75a033b1f8ba7a3a92cc2b` (run 2's record spliced with rung Z); base build `/home/user/fortress-base40b` at `eaf3b4ebc5`, run 1's landing, whose code equals the base's; launched by the coordinator's Workflow call at 21:58:37 UTC on 2026-12-10, run `wf_f91f033a-1d7` (the journal's `launched` line carries no time; the call's time is the coordinator's transcript's); a VM restart (`uptime -s` prints '2026-12-11 04:19:36') stopped it, resumed at 04:20:23; a stop of the session's process at about 09:22 stopped it again, resumed at 09:23:18, both with the same arguments (journal: one `launched`, 23 `started` for 21 keys, 21 `result`). The gather started at 04:49:35 from `7623af5a83` (`main` after the base: the coordinator's boot note). Landed on `main` as D `9c7b8e514e`, C `21eeec2f38`, N `3b3156b104`, W1 `e2a8727730`, W2 `6c678da92d`, Z `5c15ef575c`, the closes `965a7cd3bb`, the gather's record `8f138278c7`, the review's corrections `5c955e8c2d`, the review judge's ruling `43a921d488`, the repair `235febbc74` and `f3a61e53ab`, and the commit stage's `f0dc7e8ab3` (10:03:16), pushed with no hold. Read against the landed tree `f0dc7e8ab3`; `main`'s head while this review runs is `15b7442e0b`, whose two commits after the landing (`c91e1c2e69`, `15b7442e0b`, 10:06) are the coordinator's boot notes. Sources: P-30, P-45, P-87, P-151, P-157, P-173, P-174, P-180, P-184, P-185; the batch record's run-2 sections (1, 2, 3, 4's D, C, N, W1, W2 and Z, 5, 6); `compile-ladder/climb-batch-40b/` (RECORD.md, JUDGE-review.md, REPAIR-review.md, gate/); the rungs' REPORT.md and SKEPTIC.md and rung N's JUDGE.md under `compile-ladder/rung-compiled-lazyinit-bridges/`, `rung-checker-overloading-forms/`, `rung-checker-numerals-meeting/`, `rung-walk-overloading-getters/`, `rung-walk-numerals-literals/` and `rung-model-sized-types/`; `compile-ladder/plan-40/decision-d/` and its `apl/`; the run's result as the Workflow tool returned it (`/tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/tasks/wzcsyatnd.output`, key `result`, read by key with python); the journal and the 23 transcripts; the coordinator's transcript for the launch, the restarts, the curator's words and the Agent-tool workers; the check-in file `batch40/checkins.txt` in the scratchpad; the probes' reports on their branches (`git show origin/<branch>:<path>`): `probe-mg-compiled-2026-12-11:explorations/perf-probes/microgpt-compiled/REPORT.md`, `probe-r1435-2026-12-11:explorations/compile-ladder/plan-41/probes/r1435/REPORT.md`, `probe-r1436-2026-12-11:explorations/compile-ladder/plan-41/probes/r1436/REPORT.md`, `probe-apl-compiled-2026-12-11:explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md`; run 1's review (`reviews/batch-40-review.md`) for the form and the measures before. The gate's results are cited as its agents returned them and as `gate/` holds them, and were not run again. The measures are `batch-measures.py` on the run's folder, `spend.py` over the session's `subagents/` folder, its fifteen workflow folders, the project's folder and `-home-user-fortress-landing-40`, which holds run 1's record-landing writer streams, and scratch scripts in /tmp/claude-0/s/942566632896/scratchpad/batch40/rev40b/ (copied from run 1's reviewer and adapted: agents.py, calls.py, calls_window.py, ef39.py, events.py, skill.py, brief40.py, teamlines2.py; new: spans40b.py, coord40b.py, coordcalls.py, ef40b.py, subtimes.py). Tokens are writes only (input plus cache creation, one count per message id). Each claim carries its kind: (o) observed, a command's output or a transcript; (c) read in the code or a text of the tree; (h) read in the history, git or the record; (i) inferred. Besides reading, this review ran those scripts, `ledger.py heads` (on copies of the ledger at seven commits) and `landing-check`, `cmp` of decision D's files, grep, sed, diff and git. It ran no build, suite, stage, JVM or Fortress program. -->

# Climb batch 40b, run 2: six of six rungs, 40 rows closed (39 of the record's 56, with R-1447 beside them), 23 opened, so the open rows fell from 617 to 600; R-1300 and R-1426 fixed, so C5's quick check compiled passes wall 7 and stops at the next, R-1436; the curator's R-996 met, 0 of 241 and 0 of 2,194 classes differing between two cold compiles; decision D landed as its two diffs, byte for byte, the APL text unchanged, and under the checker C4 has 0 sites and the APL program 1 (R-1441); rung N's fold, against P-174, reverted by its skeptic and the ruling upheld; the first gate red on one listed program, `RationalTest.fss:34`, by N's placement of a folded constant, and green after the review judge's repair of the tie (P-173); microGPT under walk 7 of 7 three times at 47, 42 and 33 s, one after another on a 2.10 GHz host, 123 s in all, over P-30's two minutes, with a probe's JVM beside the first; compiled after the run, by the coordinator's probes, C4 stops at R-1435, C5 at R-1436 and the APL program at R-1063, R-1441 and R-1435, and with four unlanded fixes all three pass 7 of 7; 8.42M written in 12 h 06 min against 10.9M and 10 h 20 min, beside 3.6M of the coordinator's probes and workers; no departure from a decision of his landed

## What came up in this run

### 1. The landed changes against the decisions, rung by rung and row by row

Lines are those of `main` at `f0dc7e8ab3`, the landed tree. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`. The gather applied D, C, N, W1, W2, Z, the manifest's order: one file is shared, `compile-ladder/gate/suite-compiled.tsv`, by N (lowest line 180) and W1 (274), so N before W1; every hunk applied cleanly with `git apply --3way --index`, all six at once, so one build served the merged code (`climb-batch-40b/RECORD.md`, "The rungs applied, in order", "Conflicts") (h). No skill text changed: `git diff --name-only 0f595ad34f f0dc7e8ab3 -- .claude docs` prints nothing (o). No rung but Z touched a model, vocabulary, loader or check file of microGPT: `git show --name-only` of D's, C's, N's, W1's and W2's commits over `explorations/run-c4`, `explorations/apl`, `explorations/run-c5` prints nothing (o). POSITIONS did not change between the base and the landing (o, `git diff --stat`). Outside `explorations/`, `.claude/` and `docs/`, 186 files changed, 2,944 lines in and 461 out (o, `git diff --shortstat`); no file of `Library/` or `LibraryBuiltin/` changed (o).

**D, the code generator: seven rows closed (R-1426, R-1300, R-996, R-1357, R-1353, R-1417, R-1434); R-1354, R-1212, R-1389 and R-1369 not small, their whole lines written; R-1434 (filed and closed), R-1435 and R-1436 filed by the worker, R-1437 by the skeptic; F-481 and F-482 added, eight entries rewritten. Fork D1.**
- **R-1426, then R-1300 (D1).** The handler of the `lazyInit` writer now covers only the code between `MONITORENTER` and the store of `initFlag`, and rethrows after `monitorexit`, as javac's handler of a synchronized block does, the frames computed by the class writer; the team's handler, which its own comments mark '//debugging - catch exceptions thrown inside the monitor', stored the error in local 0 and called `InstantiatingClassloader.eep` (o, `teamlines2.py 9c7b8e514e`; h, D's REPORT.md, section 1). Then the factory owners of a tuple's and an arrow's RTTI are named `Naming.stemClassToRTTIclass(...)`, as `MethodInstantiater.rttiReference` names them (h). D1's order, the handler first so that the first error shows ('StringIndexOutOfBoundsException' in `instantiateTupleRTTI` where the base printed 'IllegalMonitorStateException'), was kept (h). The skeptic's `c11a33b179` completed the arrow form: an arrow static argument of an `extends` clause at no or several parameters built an `Arrow*1` or `Arrow*3` RTTI where a function value's RTTI is an `Arrow*2`, so the dispatch ran the plain declaration; the domain is now one type (`compiler/codegen/CodeGen.java:7792-7806`) (h, the review's `fixesChecked`). The team's line it removed, 'upack the tuple input since RTTI counts each part of the tuple as a separate input', disagreed with the team's own function-value RTTI (o, `teamlines2.py`; i).
- **R-996, the curator's word.** Section 6.
- **R-1357, R-1353, R-1434.** A payload object's class holds its supertraits' bridges; a dispatch method's generic arm passes a pair's elements (`OverloadSet.java:1702-1708`, `pushUntypedTupleElements`); a generic method call's string of static arguments is made at load, so `println("u = " u)` of a `vector⟦RR64,3⟧` prints compiled (F-482) (h).
- **Specification.** The export section's rule in the box `revival-export-unexported-abstract` (`Specification/basic/components/source-code.tex:465-474`, R-1417), the 2012 rule of `ExportChecker.allAbstractsMadePublic` alone after the skeptic's `d3cf1e3b20`; the rank-3 literal's layout in the box `revival-array-rank-three` (`Specification/basic/expressions/aggregate.tex:165-180`, P-184), and `tests/XXXRankThreeLiteralOrderWalk.fss` withdrawn, as P-184 asks (h). The gather named R-1437 beside row 538 (`Specification/basic/overloading.tex:355-358`, `appendices/changes.tex:3531-3534`) (h).
- **Within the record and the decisions:** yes, by D1, P-180 and P-184 (c, h). D edited no file beyond its section's (D's REPORT.md, section 9) (h).

**C, the checker and the shared name resolution: four rows closed (R-1382, R-1391, R-1404, R-1405) and R-1395's checker half; R-1366 and R-1264 not small; R-1438, R-1439 and R-1440 filed by the skeptic; F-483 and F-484 added, F-250, F-372, F-455 and F-232 rewritten. Fork C1.**
- **R-1382.** The Meet Rule for dotted methods reads a declaration with one tuple-typed parameter at the tuple's elements (`scala_src/typechecker/OverloadingChecker.scala:209-247`), as `advanced/overloading.tex:417` asks (h). `compiler_tests/BridgeTieByPlaceCompiled`, which run 3's D wrote with such a pair, became `MeetRuleDottedTupleParamRefused`, a refusal test, as fork C1 asked (section 5) (h).
- **R-1391** by the plain receiver (P-157), **R-1395's checker half** by the method's own `where` bound where it implements an abstract method (`AbstractMethodChecker.scala:190`, P-151) (h).
- **R-1404 and R-1405, on both paths.** A name in a field's initial-value expression that names the field itself or a later field is refused by the disambiguator, which both paths run (`scala_src/disambiguator/ExprDisambiguator.scala:261`, `:344`, `:387`, `:734-749`); the skeptic's `77e0c2bca0` added the field's own name and `6cf31b398c` an object expression's fields (h). `Specification/basic/objects.tex:310-316` settles it (c).
- **The record's words.** C1's "the place order keeps its JUnit test, run 3's" (`CLIMB-BATCH-40.md:599`, `:775`) names a test that does not exist; on the merged code D's `NarrowingBridgeOrderJUTest` and `GenericFinderOrderJUTest` test the place order, so the review rewrote F-455's "the place order has no test" (h; C.worker.4).
- **Within the record and the decisions:** yes (C1, P-151, P-157) (c, h).

**N, the checker's numerals: thirteen rows closed (R-1373, R-1381, R-1380, R-1374, R-1378, R-1379, R-1372, R-1396, R-1415, R-1416, R-1411, R-1428, R-1410); R-1375 open at its tuple assignment, R-1362 and R-1370 not started, R-1390 tried and withdrawn; R-1441 and R-1442 filed by the worker, R-1443 and R-1444 by the skeptic; F-485 added, seven entries rewritten. Fork N1, a ruling.**
- **The meeting rule.** Numerals and typed values meet by one rule at a join, a type parameter, a tuple argument's elements and an array literal's elements (F-485), each site by `basic/inference.tex`'s rule that P-173 states (h).
- **P-185's checker half (R-1410).** One written static argument is the element type, a whole list is read against lower bounds 0 and the counted sizes, and a mismatch is refused (`scala_src/typechecker/impls/Misc.scala`) (h). The team's checker read the whole list only (o, `teamlines2.py 3b3156b104`, `Misc.scala`'s removed `staticArgsMatchStaticParams` branch); P-185 takes both team readings (c).
- **R-1428.** A function expression applied where it stands takes its parameters' types as a binding does (`impls/Operators.scala:337-348`) (h). The APL program's step and Adam still stop at the grammar's binding template, R-1441, which N filed (h).
- **The contested point, and the ruling.** The worker's fold form (`028df7f6fd`) dropped the static mark of a negative radix-point constant, so `c: CC = 0.25 - 0.75` was accepted on both paths against P-174; the skeptic's `75bc7026d3` restored the fold to the base's form and fixed R-1375 in the checker (`STypeChecker.foldedNegativeAt`, `scala_src/typechecker/STypeChecker.scala:601`); the judge upheld it, `Specification/basic/expressions/literals.tex:265-270` and P-174 settling it; nothing reverted (h, `rung-checker-numerals-meeting/JUDGE.md`). The upheld form is P-174's (c). The brief's list of N's closes named R-1375, which the ruling keeps open; the gather rewrote the row (N.judge.2) (h).
- **A regression of the change, met on the merged tree.** N's `placedAt` fallback (`impls/Functionals.scala:468`, `:559`), ranked as a coercion by the skeptic's `5cd32c7fc5`, placed the fold's constant `0/1` at `RR32` and `RR64`, so `1/(0/1)` in `tests/RationalTest.fss:34`, on step 7's list, met a tie between `QQ`'s and `RR32`'s `/` that the checker could not break (section 6) (h). Repaired before the landing.

**W1, walk's overloading: six rows closed (R-1385, R-1386, R-1423, R-1424, R-1429, R-1392) and R-1367's `bool` half; R-1367's `opr` half, R-1393, R-1394, R-1395's walk half, R-1360 and R-1425 not small, each with its expected failure; R-1445 and R-1446 filed by the skeptic; F-486 added, six entries rewritten. Fork W1.**
- Walk refuses at load, within one component, a top-level function more specific than a functional method of its name (`interpreter/evaluator/values/OverloadedFunction.java`, `refuseTopLevelInsideMethod`), as `Specification/basic/components/source-code.tex`, "Import Statements", forbids; reads a written static argument's bounds among instances of equal domain (R-1386); reads F-bounds at the object and its supertypes (`types/SymbolicType.java`, `boundAtLeaf`, with the skeptic's `90925342f0`), and two generic traits' functional methods and a plain declaration beside one by their declared domains (`validOnDeclaredDomains`, with the skeptic's `c93ef18fec`, which restored a valid pair that the worker's reading refused, P-45); unifies a `bool` static argument (`types/Bool.java`) (h).
- The team's lines it removed include the generic instantiation loop that its own comments mark '// TODO finish this.' and '// TODO -- can a generic instantiation result in an unfulfillable overloading?' (o, `teamlines2.py e2a8727730`).
- **Fork W1 not met whole:** its "refuses a getter called with `()`" (R-1360) and its `where` checks (R-1393, R-1394, R-1395) did not land; each was reported not small with its gated expected failure, as fork X3 asks (h). `Bool.java` and `SymbolicType.java` lie beyond the section's files, reported (h).
- **Within the decisions:** yes (P-45, P-151, P-160) (c, h).

**W2, walk's numerals, sizes and literals: ten rows closed (R-1361, R-1433, R-1376, R-1399, R-1384, R-1400, R-1412, R-1413, R-1431, R-1447); R-1337's probe passing and the row kept for its walk test; R-1447 (filed and closed), R-1448 and R-1449 filed by the worker, R-1450 to R-1454 by the skeptic; F-341 and F-368 rewritten. Fork W2.**
- Walk computes a size from symbolic sizes in an `extends` clause and an operator's declared return type (`interpreter/evaluator/EvalType.java`), gives a numeral its default at `self` and a receiver, converts a folded quotient as a numeral, converts a function expression's numeral body at its return type, pastes an untyped literal of arrays, and reads a literal's written whole list (P-185's walk half, `Evaluator.forArrayElements`, `LHSEvaluator.literalSizes`) (h). The team's row-and-column swap of a literal's sizes moved into `literalSizes` unchanged (o, `git show 6c678da92d -- .../LHSEvaluator.java`).
- `values/MethodClosure.java:138-141` lies beyond the files named, reported (h). The skeptic's seven commits are tests and records, no code (h).
- **A promotion that moved a listed program off step 7's list:** `tests/XXXNumeralJoinQuotientWalk.fss`, promoted to `NumeralJoinQuotientWalk.fss`, fails compiled ('FAIL: J6/0:QQ 7/2 =/= J8/0:RR64 3.5') and left the list, which no rung declared (`expectedMoves`); the review rewrote R-1452 to hold it (o, `gate/summary.txt`, the `LEAVES` line; h). Walk now gives P-173's `RR64`, and the checker keeps `QQ` (R-1452) (c, i).
- **Within the decisions:** yes (P-55, P-173, P-185) (c, h).

**Z, decision D (P-87): no row closed; R-1427, R-918, R-286 and R-1002 rewritten, R-1092 and R-62 noted; F-487 added, F-58 retitled, five entries rewritten. Fork Z1.**
- **The two diffs, as written.** Each of C4's seven files and the APL program's ten equals its copy in `compile-ladder/plan-40/decision-d/` and its `apl/` byte for byte: `cmp` prints nothing for all seventeen (o).
- **The APL text unchanged.** The five spans between `apl⦇` and `⦈` of `explorations/apl/mg/MicroGptApl.fss` are equal at the base and at the landing, multi-line spans included (o, a regular expression over both files: '5 5 True').
- **The checks adapted,** no asserted value changed: `MicroGptFlatCheck.fss`, `MicroGptAplCheck.fss`, `run-c5/fable/check/MicroGptAgainstC4.fss` and `run-c5/src/AdamC4.fsi`, `.fss`; under walk the quick checks 7 of 7, the full checks 40 of 40 and C5's check beside C4 14 of 14 (h, Z's REPORT.md and SKEPTIC.md).
- **F-58's command** before and after: C4 2 sites and 3 declarations stopped, then 0 and 0; the APL program 3 and 2, then 1 and 0, R-1441's at `AplMgSyntax.fsi:1:2` (h). R-1427's wait is lifted: no vocabulary declares an operator between two arrays without sizes (h).
- **For his sight (P-87):** the loaders' two lines that no size forces, `parseRow` at the unsized `Array⟦RR64,ZZ32⟧` and `numbersOf`'s `ignore(...)` (`explorations/run-c4/src/FlatData.fss:44`, `:64`; `explorations/apl/mg/FlatData2.fss:47`, `:67`), with how and why in Z's REPORT.md, "The loaders' two lines that no size forces" (h).
- **The library's way.** C4's vocabulary now declares its operations at the library's sized types, `Vector`, `Matrix` and `Array3` (23 declarations name `Vector` or `Matrix`; 2 still name the unsized `Array⟦RR64,ZZ32⟧`, against 11 at the base), and declares no `DOT` of its own; the declarations at unsized types that fork M1 added in run 1 are gone (o, `grep -c` on `explorations/run-c4/src/FlatArrays.fsi` at both commits). That is C5's way and the library's (P-87's reason) (c).
- **Within the decision:** yes; Z changed no model line beyond the diffs (c, o).

**The stages after the rungs** (h, the run's result; RECORD.md).
- **The gather** folded the six records, numbered 21 rows, wrote N's, W1's and W2's sentences of the specification made false in their commits (the manual's "Corrections still owed"; the record's "N, W1 and W2 report their rows' sentences for the batch after", `CLIMB-BATCH-40.md:498`, is the record's older word), and ran the merged tree's tests, the demos and the specification build (section 6).
- **The merged-diff review** did not approve: one blocking finding, RationalTest's regression; its corrections commit `5c955e8c2d` added R-1455 and R-1456 from step 7's candidates, rewrote R-1452, F-486 and F-455, and corrected a citation and two record lines.
- **The review judge** ruled a repair (`JUDGE-review.md`): the defect is not the placement, which P-173 asks, but the tie, `numeralTie` (`impls/Functionals.scala:1282-1317`), which read only arguments of a numeral type, so the fold's constant `0/1`, default `QQ`, was never read at its default; the review's account that `0/1` stays as written was wrong, the fold making it its own constant.
- **The repair** `235febbc74`: a test first, `one_library_tests/OneLibraryFoldedConstantTieAtDefault`, red on the merged tree with four 'Ambiguous coercion' errors and green on the base's code; then `STypeChecker.foldedConstant` (`STypeChecker.scala:597-605`) read in `numeralTie` (`Functionals.scala:1284-1291`) at its default; RationalTest passes as step 7 runs it. Its third case, `x / (0.25 - 0.75)`, had not regressed, against the judge's reading from the code (REPAIR-review.md, deviation 1). R-1456 keeps the base's own case, `1.0 / 3000000000.0`.
- **The commit stage** wrote F-53 and F-240, copied the gather's PDF, ran the walk check and pushed (section 6).

### 2. Whether each fixed row was a defect, by the team's intent

**How it was read.** `teamlines2.py` on each code commit (D, C, N, W1, W2 and the repair): every line that a hunk removed under `ProjectFortress/src`, `Library` and `Specification`, kept where it stands verbatim in the same file at the team's `a874948ac` and the commit does not add it back (o). Then the team's words on those lines.

**The answer: no fix took out behaviour that the team stated as its rule.** Each removed team line is marked by the team as unfinished, or contradicts another team source.
- D: the `lazyInit` handler, marked '//debugging' and '//end more debugging' by its own comments; the tuple-domain unpacking of an arrow RTTI, which disagrees with the team's function-value RTTI (o, h).
- C: one line each in `ExprDisambiguator.scala` and `OverloadingChecker.scala`, refactored (o).
- N: `Misc.scala`'s reading of an array literal's static arguments as the whole list only, beside the team's walk test that writes the element type alone (`tests/explicitStaticArgsToAggregates.fss:19`); P-185 keeps both (o, c). `CoercionOracle.scala`'s `rejects`, rewritten for the numeral's exact value (o).
- W1: the generic instantiation loop marked '// TODO finish this.' (o).
- W2: `EvalType`'s `longify`, three receiver evaluations in `Evaluator.java`, and the swap moved into `literalSizes` (o).
- The repair removed no team line (o).

**The team's tests and demos changed** (o, `git cat-file -e a874948ac:<path>` on every test file the batch changed): `compiler_tests/XXX5r.test` alone (N; section 5). No demo.

### 3. The decisions that landed, each in one line, sorted, and whether each is a real fork

The four kinds, as in run 1's review: **(A)** it would change a decision of his, or an entry he is to decide; **(B)** a reason in the record that is no longer true; **(C)** a correction of an entry's ground that changes no decision; **(D)** a confirmation, settled by the source named.

**The decisions that landed** (h, the rungs' REPORT.md and the gather's record):
1. D: R-1300 by its trace, the `lazyInit` handler first (R-1426), then the RTTI factories named with `$RTTIc`, and the arrow's domain as one type: (D), fork D1.
2. D: the curator's R-996 met, the bridges within a name and the dispatch inference and generic finder in one order, three order tests under both hash modes: (D), his word of 15:07:33 UTC on 2026-12-09.
3. D: a whole array printed compiled (R-1434), a payload object's bridges (R-1357), a generic arm at a pair (R-1353): (D), P-180.
4. D: the export rule (R-1417) and the rank-3 layout (P-184) in the specification's revision form, R-1387's walk test withdrawn: (D).
5. C: the Meet Rule for dotted methods at a tuple-typed parameter, a self-typed method's plain receiver, a `where`-bounded method that implements an abstract one: (D), fork C1, P-151, P-157; and (B) for C1's "run 3's" JUnit test, which does not exist.
6. C: a field's initial value names only the fields before it, on both paths: (D), `objects.tex:310-316`.
7. N: numerals and typed values meet by one rule in the checker, 13 rows: (D), fork N1, P-173.
8. N: an array literal's written static arguments, the element type alone or the whole list (R-1410): (D), P-185's checker half.
9. N: a function expression applied where it stands typed as a binding (R-1428): (D), N1; R-1441 remains for the APL program.
10. N: the fold kept at the base's form, R-1375 fixed in the checker but at its tuple assignment: (D), the judge's ruling, P-174.
11. W1: walk refuses a top-level function more specific than a functional method within one component, reads written bounds, F-bounds and generic traits' methods by declared domains, unifies a `bool` argument: (D), fork W1 in part, P-45.
12. W2: walk computes sizes, converts numerals where they stand, pastes untyped literals of arrays and reads a literal's whole list (P-185's walk half): (D), fork W2, P-173, P-185.
13. Z: decision D's two diffs as written, the checks adapted, the loaders' two lines reported: (D), P-87.
14. The review's repair: the tie of coercions reads a folded constant at its default, so `1/(0/1)` runs `QQ`'s `/` as on the base: (D), P-173.

**The workers' decisions** (the result's `rungs[].worker.decisions`) are (D) but these: D's decision 11, R-1435 "its cause is in the dispatch of `=` between components (by its shape, not read)", which the R-1435 probe showed false (the code generator's dispatch through a later supertrait), **(C)**; and N's fold form, against P-174, reverted (decision 10 above).

**The skeptics** (24 commits: D 4, C 3, N 4, W1 3, W2 7, Z 3) (o, the result's `checking`): (D) each. Eight are defects of the change: D's `c11a33b179`, C's `77e0c2bca0` and `6cf31b398c`, N's `5cd32c7fc5`, `c361dacf0c` and the contested `75bc7026d3`, W1's `c93ef18fec` and `90925342f0` (h).

**The items for him.** None. The gather applied the test to its 73 items and filed none as a fork or an ask; N.skeptic.1 and W1.worker.1, given as forks, are settled by P-173 and `Specification/basic/types-vals-vars.tex:327-340` (h, RECORD.md, "Items for the curator"; the review's summary). The review's one item, review.1, is the coordinator's form; the review judge's one item is a settled fix (R-1456's base case) (h). **The probes' questions** (their reports' "Questions for the curator"), read by the same test: the R-1435 probe's generic half (its question 1) and the R-1436 probe's sibling and row rewrite (its Q1 and Q2) are the coordinator's, scope and the record's form within P-180 and the overloading rules; the APL probe's R-1435 ways (b) and (c) would work around a defect against P-180, and its way (a) is done by the R-1435 probe's patch (i, c). None is his.

**The count.** 14 decisions landed, (D) each; (B) two (C1's test, the record's sentences "for the batch after"); (C) one (D's guess at R-1435's cause); **(A) one finding, P-30's limit (Part 1, finding 1)**. Real forks put to him: none.

### 4. What the fixes let go, and the open rows

**FACTS.** `ledger.py landing-check 0f595ad34f1f61ac2b75a033b1f8ba7a3a92cc2b` prints 'ledger.py landing-check: 0f595ad34..HEAD: no finding' on `main` today (o). The record's list "After run 2" (`CLIMB-BATCH-40.md`, "For the record-landing workflow") is folded by the gather; five of its entries, F-457, F-461, F-463, F-465 and F-471, are no entries of FACTS (gather.1) (h).

**FACTS's size, rung by rung** (o, `git show <commit>:explorations/coordinator/FACTS.md | wc -c` at each landed commit): 554,292 characters at the base, 573,054 at the landing: **+18,762 (+3.4 %), 367 entries to 374.**
- D +4,781 (F-481, F-482); C +3,460 (F-483, F-484); N +3,377 (F-485); W1 +3,968 (F-486); W2 +1,550 (no entry); Z +1,135 (F-487); the review +362; the commit stage +129.
- So every code rung but W2 added an entry for its fixed behaviour while 40 rows closed: the eighth run in a row (Part 2, process finding 8).

**The skill.** The landing changed nothing under `.claude/` (o). The sentences it makes false are in Part 3.

**The `XXX` tests** (h, RECORD.md; o, `git diff --name-status -M`).
- Promoted: D's `XXXTupleStaticArgDispatchCompiled`, `XXXDispatchGenericTupleArm`, `XXXOneLibraryRunStringIndicesThroughIndexed`; N's seven (its REPORT.md, "Points to report"), the eighth, `XXXNumeralFoldNoPrefixMinusWalk`, taken back by `75bc7026d3`; W1's six, with `XXXGenericArmBoolOprWalk` split into `GenericArmBoolWalk` and `XXXGenericArmOprWalk`; W2's four.
- New expected failures: D's `XXXGenericBoundsSharedNameCompiled` (R-1212), `XXXOneLibraryRunMatrixBoundsEquality` (R-1435), `XXXDispatchGenericArgumentsOfTwoTypes` (R-1437); the eleven walk expected failures of C, N, W1 and W2 that the gather lists (RECORD.md, "The tests on the merged tree"), among them R-1443's, R-1445's, R-1446's, R-1450's, R-1451's and R-1453's; W2's skeptic's `compiler_tests/XXXReturnTypeRuleSizeArithCompiled` (R-1454).
- Withdrawn: `tests/XXXRankThreeLiteralOrderWalk.fss` (P-184).
- Rows with no reduced gated test: R-1436 (its reproducer is C5's quick check; the reduced test is a settled fix for the batch after, D.worker.7) (h).

**The open rows**, by `ledger.py heads` on the ledger at each commit (o).
- At the base `0f595ad34f`: **617** (561 `NEGATIVE-VERIFIED`, 31 `NEGATIVE-BOUNDED`, 25 `CONTESTED`), `FIXED` 647; run 1's landing held 616, and the preparation filed R-1433.
- After the rungs' commits `5c15ef575c`: 638 (580, 33, 25); after the closes `965a7cd3bb`: 598; at the landing `f0dc7e8ab3`: **600** (543, 32, 25), beside 129 `POSITIVE-VERIFIED`; `FIXED` 647 to 687.
- Closed 40: 996, 1300, 1353, 1357, 1361, 1372, 1373, 1374, 1376, 1378, 1379, 1380, 1381, 1382, 1384, 1385, 1386, 1391, 1392, 1396, 1399, 1400, 1404, 1405, 1410, 1411, 1412, 1413, 1415, 1416, 1417, 1423, 1424, 1426, 1428, 1429, 1431, 1433, 1434, 1447. Opened 23: R-1434 to R-1456, of which R-1434 and R-1447 closed in the batch. Net −17 (o, the statuses' diff between `0f595ad34f` and `f0dc7e8ab3`).
- By rung: D closed 7, filed 4 (one its skeptic's); C closed 4, filed 3 (its skeptic's); N closed 13, filed 4 (two its skeptic's); W1 closed 6, filed 2 (its skeptic's); W2 closed 10, filed 8 (five its skeptic's); Z none; the review filed 2.
- Against the record, "Run 2 up to 56: D 11 ..., C 7, N 17, W1 12, W2 9" (`CLIMB-BATCH-40.md`, "The measures"): 39 of the 56 (D 7 of 11, C 4 of 7, N 13 of 17, W1 6 of 12, W2 9 of 9), with R-1447 beside them: 40 (h, o).

### 5. The team's tests, the count's table, the distance and step 7

**Each line of the team's tests that a rung rewrote** (o, `git diff 0f595ad34f f0dc7e8ab3 -- ProjectFortress/compiler_tests/XXX5r.test`; the file is the team's, at `a874948ac`).
- `compiler_tests/XXX5r.test:14`, `:16` (N, `55f293c5af`), the spans of `compile_err_equals`:

      before: ${STATIC_TESTS_DIR}/Compiled5.r.fss:16:3-${FORTRESS_AUTOHOME}/ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:210:16:\n\
      after:  ${STATIC_TESTS_DIR}/Compiled5.r.fss:16:3:\n\
      (and the same for :17:3)

  The message, 'The typecase clause, (String, ZZ32), is unreachable.', and the count, 'File Compiled5.r.fss has 2 errors.', are kept; the span is the point of the fix, R-1372, a clause reported at a place outside the program (h). The team's own span was `16:3-Compiler internal generated.:0:0`, which the revival changed on 2026-12-09 (`ea661910b2`) (o, `git diff a874948ac 0f595ad34f`). So the checked value changed where the row asked it to, not respelled to keep it (i).
- No other line of a team test changed (o).

**The revival's own test lines respelled or rewritten, kept for the record** (h, the review's `respelled`, each read against its rule there):
- C: `MeetRuleDottedTupleParamRefused.fss` (was `BridgeTieByPlaceCompiled.fss`, base `:40-55`), twelve `assert(viaTop(BothN()), "wide", ...)` and the run keys removed, a refusal test (R-1382, C1); `XXXFieldInitializerShadowedName.test` to `...Refused.test`, `run_out_contains=REACHED` to `compile_err` keys, then `:3` 'has 1 error.' to 'has 3 errors.' (the skeptic); `tests/FieldInitializerLaterFieldRefusedWalk.test:1`, its key widened; `tests/ObjectExprFieldNamesWalk.fss:1`, `:23-31`, `:37-38`, respelled, no asserted value changed.
- N: `XXXAsIfAbstractDeclarationRefused.test:4-5`, 'has 2 errors' at `:18`, `:19` to 'has 4 errors' at `:22`, `:23`, `:25`, `:26` (R-1411's two cases added); `OneLibraryRunPairWithNumeralsEquality.fss`, `println("REACHED")` removed at its promotion.
- W1: `tests/GenericTraitNumberFirstOperatorWalk.fss:7`, `excludes { AnyMultiplicativeRing }` to `excludes { AnyMultiplicativeRing, HasRank }`, value kept (P-160); `GenericArmBoolWalk.fss`, its `opr` arm moved into `XXXGenericArmOprWalk` (R-1367's `opr` half).
- W2: `tests/CovariantCollectionArmsWalk.fss:88`, `assert(ms[1][3,2], 2.0, ...)` to `:88-92`, a `typecase` at `Matrix⟦RR64,4,3⟧`, value 2.0 kept (R-1431, P-48).
- D: `tests/XXXRankThreeLiteralOrderWalk.fss` deleted (P-184).

**The count's table and the distance.** **No row is new or risen:** `diff climb-batch-40/gate/checker-count.txt climb-batch-40b/gate/checker-count.txt` prints nothing, rc 0; 'COUNT SAME   0, declared none' (o). The distance's table equals run 1's but for `#seconds`, 173 (`FortressLibrary` 105) against 129 (83), and `#machine`, '@ 2.10GHz', load at start 0.40, against '@ 2.30GHz', 0.27 (o, `diff` of the two `distance.txt`); 'DISTANCE SAME   0'. So no row needs tying to a rung edit. C and N ran both stages on their final trees, their tables equal, the checker 76.7 s and 79.2 s (C), 78 s and 82 s (N); their skeptics ran the count stage, as the rule's exception for a checker edit asks; D, W1, W2 and Z listed their files (h). The landed tables are the repair's, run on `f3a61e53ab` alone, the distance stage first (07:18:38 to 07:21:36) and the count stage after (07:21:42 to 07:23:35), with no probe running then: the speed probe had handed back at 07:11:12 and resumed at 07:37:58 (o, file times of `tmp/repair-review/`; the probe's transcript). F-240's "nothing of the gate ran beside either" holds (o, i).

**Step 7.** 'LISTED 395 PASS 394 FAIL 0 LEAVES 1 GONE 0', 'CANDIDATES 40 JOINS 10' (o, `climb-batch-40b/gate/summary.txt`). The 395 are run 1's 392 with N's three; W1's two respelled lines replaced their `XXX` names (o, `git show <commit>:explorations/compile-ladder/gate/suite-compiled.tsv | grep -c -v '^#'`: 392 at the base, 395 at `8f138278c7`). The list lands at **404 programs**: ten joins and one leave (o). The leave is W2's `NumeralJoinQuotientWalk` (section 1). The 63 failing candidate rows were routed by the review: R-1455 and R-1456 filed, R-1452 rewritten, the rest held by R-1245, R-305, R-71, R-442, R-314, R-307, R-1212, R-1449, R-1448, R-1454, R-1366, R-724 and R-375, or refusals on both paths whose compiled message differs from walk's key (h, the review's `candidatesRouted`).

### 6. The gate and microGPT

**The gate, red at its first run and green at its second** (o, the run's result `gate` and `gateAfterReview`; `gate/summary.txt`).
- First, on `8f138278c7`, 05:31:28 to 06:28:03: all green but step 7's 'FAIL one tests/RationalTest.fss compile exit 255: File RationalTest.fss has 2 errors.' ('Ambiguous coercion in call to operator /' at `:34:10-15` and `:34:19-26`), a program that passed at run 1's gate.
- Second, on `f3a61e53ab`, after the repair (it changed `STypeChecker.scala` and `Functionals.scala`, which the gate reads: `repairReviewRerun`), 07:24:49 to 10:00:32 in two launches: `compileAll` with both caches kept (3 s); **0 failures in 4,333 tests in 73 suites**, against run 1's 4,263 in 70: `testFast` 3,165 in 68 suites (`CompilerJUTest` 2,082 to 2,094, `OneLibraryJUTest` 194 to 220, three new suites, `NarrowingBridgeOrderJUTest` 2, `DispatchInferenceOrderJUTest` 1, `GenericFinderOrderJUTest` 1), `testSystem` 1,038 (249, 271, 252, 266; from 1,010), `testSpecData` 130; 72 of 72 atomic runs; `gate_compare` with no line; `testFast` 14 min 31 s, `testSystem` 8 min 1 s, `testSpecData` 1 min 24 s; the count and the distance taken over from the repair's runs on the same head.
- **Its time:** the second pass's step 7 ran from 07:54 to about 09:59, 'about 2 h instead of the usual 8 min', at a load of 15 to 18 on 4 CPUs from the coordinator's probes (the agent's own words, `gateAfterReview.summary`) (h); its `testSystem` took 8 min 1 s against the first pass's 4 min 38 s (o). The stop of the session's process at about 09:22 fell in step 7's wait; the step's detached run went on, and the second launch took it over (section 9).
- **The demos** ran once at the gather, 04:52 to 05:16: '52 run, 51 reached their end', `Generator2Demo` stopping at R-986's random data, then alone to its end, rc 0 (h). **The specification** built once at the gather on W2's text, the last that edits it, 0 warnings counted; the commit stage copied that PDF (h).

#### R-996 at the curator's word, judged

**His word.** At 15:07:33 UTC on 2026-12-09: "so let's make it the next one, run 3, if possible. And if not, then the very next one." Run 4 met it for a dispatch method's tests and a trait's forwarders, run 1's F for the closure tables, and the record put the two traced orders in run 2's D right after R-1300, as run 1's review recommended (`CLIMB-BATCH-40.md`, section 3, "What the record settles", and fork D1) (h).

**What D built.** `NarrowingBridgeOrderJUTest` (2 tests), `DispatchInferenceOrderJUTest` (1) and `GenericFinderOrderJUTest` (1), each failing on the base's code by hand before D's first edit of code (22:16:34 and 22:16:44, calls `LPtNwi`, `eSnAPE`: 'Tests run: 1, Failures: 1', the bridges 'in the order of the declarations they bridge e[xpected]'), and the code edit at 22:18:21 (o, D's transcript). The fix orders the bridges, the inference and the finder by place (`byPlace`, `PLACE_ORDER`, `CodeGen.java:1361-1369`, `:1921`, `:3723`) (h). D's measure: between two cold compiles, 3 of the prelude's 241 and 33 of the one library's 2,194 classes differed on the base, **0 and 0 after** (h, D's REPORT.md, section 4). The gather ran the six order tests under both hash modes on the merged code, each 'OK' (h); the gate ran them (o, `gate/summary.txt`).

**Verdict: his word is met** for the bytes of every class that the two libraries compile (i). **One edge stays, by reading and with no run:** `PLACE_ORDER` compares absolute file names (`CodeGen.java:1361-1369`), so where a program's declaration meets a library declaration of its name, the order could follow where the program sits on disk; a probe of one program compiled from two folders is owed, with a row first, on `PLAN.md:84` (h, RECORD.md, "Left for the coordinator", the last paragraph). That is reproducibility across folders, a property his word did not name (i).

#### The walk check's times, against P-30

**What the commit stage measured,** by `tools/mg-run.sh` in its new form (the curator's answer to item 649, P-30), the three programs one after another, each at `FORTRESS_THREADS=1` from its own empty cache (o, `gate/summary.txt`; `tmp/gate-batch-40b/microgpt-walk/*.txt` headers):

    rc=0 secs=42 MicroGptFlatQuick total=28 step2=7711ms threads=1 load=3.77 jvms-beside=1 | Intel(R) Xeon(R) Processor @ 2.10GHz 2100.000 MHz family 6 model 207 boot 2026-12-11T04:19Z | last landing (climb-batch-40): secs=49, its line names no host | no ratio
    rc=0 secs=47 MicroGptAplQuick total=28 step2=7627ms threads=1 load=3.02 jvms-beside=0 | ... | last landing (climb-batch-40): secs=57, its line names no host | no ratio
    rc=0 secs=33 MicroGptQuick total=22 step2=6951ms threads=1 load=2.45 jvms-beside=0 | ... | last landing (climb-batch-40): secs=45, its line names no host | no ratio
    all 3: secs=123 passed=3 of 3 | OVER P-30's two minutes (120 s)

Each 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS'. C4 started at 10:00:52, the APL program at 10:01:35 and C5 at 10:02:22 (o, the logs' headers).

**What ran beside it.** The naive-costs probe (`a1213b5df6d54145d`) ran timed runs from 09:55 to 10:07, `time-c4h-t1-base-r4` among them, its file written at 10:03:40 (o, its transcript and file times in `/home/user/fortress-pnaive/tmp/mgc/out/`). Its guard waits for `pgrep -f 'checker-count|mg-run.sh'` only before a run starts (`/home/user/fortress-pnaive/explorations/perf-probes/naive-costs/run.sh:31-56`) (c), so a run already under way went on beside the check; `jvms-beside=1` at C4's start (o). The 1-minute load fell from 3.77 to 2.45 across the three programs, after 9.83 on the 15-minute average (o).

**Judged.**
- **P-30's limit: 123 s, over the two minutes by 3 s** (o). The probe of the walk check's time had warned of 130 to 165 s for this form on a slow placement (`CLIMB-BATCH-40.md`, "The measures") (h); this host is the 2.10 GHz placement, booted at 04:19:36 (o). With nothing beside C4 the sum might have been under 120 s; one run cannot say (i). Part 1, finding 1.
- **The per-program comparison:** each program ran faster than at run 1 (47 against 57, 42 against 49, 33 against 45 s), but run 1 ran the three at once on a 2.30 GHz host, so the tool rightly gives no ratio, and these lines are the first of P-30's per-program series (o, h). Decision D changed C4's and the APL program's code, so their lines also measure new programs (i). **These first lines, the next landing's comparand, carry a probe's JVM beside C4 and a load of 2.5 to 3.8** (o): finding 5.

#### microGPT compiled after run 2: the coordinator's probes, the run's own checks, and the acceptance

**What the probes found** (o, their reports; all on the merged tree, `8f138278c7` or `f3a61e53ab`, with `FORTRESS_LIBRARY=one`):
- **C5** stops at **R-1436**: past 'loader ... PASS' and 'corpus ... PASS', 'Unable to read serialized data for MicroGpt?$juxtaposition...' (`microgpt-compiled/REPORT.md`, section 2). Its cause is the compiled checker's, not the code generator's: `STypesUtil.isDynamicallyApplicable` (`scala_src/useful/STypesUtil.scala:1184-1215`) substitutes the method's own static arguments and then the type's lifted ones by name, so `e := c`, where `c` also names `Blocks`' third parameter, is captured; the call keeps no overloading, and the code generator names a template that no jar holds. It shows in one component too (`r1436/REPORT.md`, sections 1 and 2). With the probe's fix, one file, +48 −23, **C5's quick check passes 7 of 7 compiled with no hack**, at 1 and 4 threads (section 4).
- **C4** stops at **R-1435**: 'Can't assign indexed with bounds ([0,1,2,3,... 15] BY [0,1,2,3,... 15]) to differently-sized subarray ...' at `FlatArrays.fss:123`, the rank-3 product's `[:] :=` (`microgpt-compiled/REPORT.md`, section 2). Its cause is the code generator's: a class extends only its first supertrait's class and writes a dispatch method only for names it declares, so `CompactFullRange2D` and `3D`, which reach `Range2D`'s `=` through a later supertrait (`Library/RangeInternals.fss:1420-1421`, `:1456-1457`), run `Range`'s body, `false` (`r1435/REPORT.md`, section 1). With the probe's fix, `CodeGen.java` +69, **C4's quick check passes 7 of 7 compiled with no hack** (section 6); only `RangeInternals.jar` changes among the library's jars, gaining 22 dispatch methods (section 7).
- **The APL program** stops at **R-1063** (the checker crashes on the grammar's api), then **R-1441** (the expansion drops a template's parentheses round a gap, so the binding template arrives unparenthesized and N's rule for an applied function expression does not fire), then **R-1435**, as C4; with two patches, 4 source files, and one vocabulary line for R-1435, **its quick check passes 7 of 7 compiled and its training gives walk's five losses** (`apl-compiled/REPORT.md`, "The answer", sections 2 to 5).

**What the run's own checks showed of this** (h, the rungs' reports and RECORD.md):
- **C5:** D compiled C5's quick check at its end on its branch, as the record asked: past the loader and corpus checks, then 'Unable to read serialized data ...'; D filed R-1436, "not reduced, not traced", naming "R-1402's mechanism across components" and the class `implementation gap (codegen)` (D's REPORT.md, section 9; the row). The probe shows both the claim's "from another component" and the class off (its Q2) (o).
- **C4:** D ran decision D's probe `WholeAssign2D.fss` once after R-1300's fix and met R-1435, 'Can't assign indexed with bounds ([0,1] BY [0,1]) ...', filed with its expected failure, not traced, its cause guessed "in the dispatch of `=` between components (by its shape, not read)" (D's REPORT.md, section 1 and decision 11). No stage compiled C4 itself.
- **The APL program:** N's F-58 command over the sized program after its fix of R-1428 printed R-1441's site at `AplMgSyntax.fsi:1:2`, total 1, 0 stopped (N's REPORT.md, "Points to report"); its compiled link stops at R-1063, which run 2 left by the record (section 5, "What the batch leaves out").
- So every first wall of the three was on record before the gather's commit, two of them as rows that D filed (i).

**Why the batch's acceptance did not catch it.**
1. **No stage compiles microGPT.** The gate's step 7 runs the interpreter's suite on the compiled path; the commit stage runs only the walk check (`climb-batch-workflow.md`, "Gate", "Commit, and the push held") (c). The record sends "microGPT compiled" to "After the landing", the coordinator's step (`CLIMB-BATCH-40.md`, section 6), and says "No rung writes a separate microGPT test" (section 2, "The go") (h).
2. **Each rung's acceptance is its own wall's gated test.** R-1300's, `compiler_tests/TupleStaticArgDispatchCompiled`, passes; a wall behind it is the next rung's (h).
3. **The record's expectation was a forecast built on one-line hacks that cleared more than their walls.** "After run 2, by the planner's probe, it runs to its end with walk's lines, if no wall stands behind wall 7 that the probe could not reach without changing the run time" (`CLIMB-BATCH-40.md`, "The measures") (h). The planner's hack 5 moved `Blocks`' product to a top-level operator (`compile-ladder/plan-40/probes/recheck/c5-program-hacks.patch`), which passed R-1402 and R-1436 at once; run 1's fix of R-1402 was tested from `run()` at numeral sizes, where the method's own static argument names none of the type's parameters (`compiler_tests/GenericObjectFunctionalMethodCompiled.fss:10-15`; the planner's reduction `GenObjGenOpr.fss` likewise, `recheck/notes.md`, item 5) (c, h). For C4, decision D's probe wrote the line as `assign`, which passes R-1300 and R-1435 at once, so its "R-1300 at a matrix's `[:] :=` is the only wall" (`plan-40/decision-d/REPORT.md:160`) was untested (h, i). Run 1's review had named the risk: "A program hack of R's run that does not match its rung's fix ... would show only there" (its section 6) (h).
4. **No stage compares a point to report with the record's forecast.** D listed C5's verdict as a point; the gather filed R-1435 and R-1436 as settled fixes for the batch after (`PLAN.md:84`) and listed "microGPT compiled" for the coordinator; none named it a miss of the record's stated outcome (h, i). Part 2, process finding 1.

### 7. Misses, the briefing, re-measuring, and the rungs' size

**Misses** are listed by kind in Part 2: 9 kinds found inside the batch (1652 to 1660), 3 by the coordinator's probes (1661 to 1663) and 8 by this review (1664 to 1671).

**The expected-failure rule, rung by rung** (`ef39.py`, `ef40b.py`; call ids are the last six characters) (o).
- D: `LPtNwi` (22:16:34) and `eSnAPE` (22:16:44), 'Expected failure: on the base's code, NarrowingBridgeOrderJUTest and DispatchInferenceOrderJUTest ... fail', red; `9YkxAZ` (22:17:35) for R-1300's and R-1353's tests; the first code edit at 22:18:21 (`CodeGen.java`), the first build at 22:18:50.
- C: `9CUSwM` (00:02:17), 'Expected failure: the harness reports XXXMeetRuleDottedTupleParamRefused red on the base's code', 'Tests run: 1, Failures: 1'; the first edit at 00:02:41.
- N: `uvvUr9` (22:01:43), 'Expected failure: TypecaseSelectorNumeralBesideValue's link reports ... red', 'Tests run: 2, Failures: 2'; the first edit at 22:05:09.
- W1: `mJt5VR` (23:56:03), thirteen 'Expected failure:' lines, 'Tests run: 13, Failures: 13' read at 23:56:18; the first edit at 23:57:37.
- W2: `p4Q7WW` (01:00:42), 'Expected failure: ExtendsClauseSizeArithWalk red at load ...', 'Tests run: 2, Failures: 2', and `cPHJTj` (01:05:37), 'Tests run: 10, Failures: 10'; the first edit at 01:06:31.
- Z changed no code. The repair: red on the merged tree at 06:48:43 before any edit, green on the base's code (`recordedFailure`).
- **Five of five code rungs held at the rung's first edit,** the sixteenth batch of the rule.

**The briefing's use.** **15 of 15 briefed launches read their briefing; none in its first call, the earliest at call 4, after the skill's load** (o, `brief40.py`; the repair's transcript): skeptic D at call 4, 17 s; skeptic Z at 5, 10 s; skeptic N at 5, 18 s; judge N at 6, 13 s; skeptic W1 at 7, 19 s; rung Z at 11, 26 s; the repair at 17, 40 s; skeptic W2 at 14, 24 s and 56 s (two launches); skeptic C at 15, 33 s; rungs W1 and W2 at 17, 44 s and 35 s; rung C at 18, 46 s; rungs D and N at 19, 49 s and 43 s. The review judge carried no briefing keys (o, its brief). **Its cost: 271.7K by the tool's own counts for 14 of them, 3.2 % of the run's writes** (o).

**Re-measuring** (o, h).
- **The repair's `ant testQuick` and the gate's `testFast` ran the compiler, library and othercompiler tracks twice on one code state:** the repair's at 07:04 to 07:16 on `235febbc74`'s code ('Total time: 12 minutes 2 seconds', REPAIR-review.md:32), the gate's from 07:25 on `f3a61e53ab`, whose code is the same (o). The judge's instruction 3 asked for it ("Then run the suites that `references/tests-running.md`, 'When to run a whole suite', asks for after a change of the checker") (h). Part 2, process finding 4.
- The second gate's first launch ran the library order although `compileAll` kept both caches ('The first launch ran the library order anyway', `gateAfterReview.compileAll`) (h).
- The gate took over the repair's count and distance runs on the same head, and the commit stage copied the gather's PDF: no re-measure (h).
- C, N and W2 ran the 52 demos on their own trees and the gather on the merged tree; each a new code state (h).
- **Builds per worker** (`batch-measures.py`): C 7, D 4 and 1 library order, W1 3, N 3, W2 1, Z 0; skeptics W1 4, C 2, D 1, N 1; the gather 1, the gates 1 and 1, the repair 2 (o).
- **Eight calls refused** (`events.py`) (o): three foreground `sleep` calls (rung D at 22:04:47 and 22:21:18, skeptic W1 at 02:37:47), 'Blocked: sleep 60 followed by ...', each followed within seconds by an until-loop or `wait_for`; two removals that the built-in safety check stops (rung W2's `rm /MethodClosure.java.orig` at 01:11:41, skeptic Z's `rm -rf $SK/$X` at 03:47:21); and **three `ledger.py note ... --check` calls refused by the auto-mode classifier**, which write nothing: rung W1's at 00:31:16 ('[Undermining Oversight]'), rung N's at 22:47:20 and rung Z's at 01:21:46 ('[Destructive or Unwanted Actions]'); each worker checked the length another way (o). No foreground call ran past 250 s; no agent received text from outside its brief (o).

**The rungs' size, worker with skeptic and judge, per row closed** (o, `agents.py`).
- D 1,093K and 140.4 agent-minutes (its worker 602K, 111.3; its skeptic 491K, 29.1): 7 rows and R-996's measures, four rows traced: 156K a row.
- C 873K and 117.9 (446K, 69.7; 427K, 48.2): 4 rows and a half: 218K a row.
- N 1,321K and 214.7 (558K, 118.9; 567K, 91.8; the judge 197K, 4.0): 13 rows: 102K a row.
- W1 964K and 127.3 (513K, 68.6; 451K, 58.7): 6 rows and a half: 161K a row.
- W2 1,286K and 124.9 (479K, 79.2; 301K, 16.5 in the launch the restart stopped; 506K, 29.2): 10 rows: 129K a row, 98K without the stopped launch.
- Z 607K and 54.6 (310K, 35.5; 297K, 19.1): decision D's seventeen files.
- **The six: 6.14M; the five code rungs 5.54M for 40 rows, 138K a row,** against run 1's 243K (o). **The workers wrote 2.91M and the skeptics 3.04M**, the skeptics' share 36.1 % against run 1's 28.5 %; on the code rungs the workers' 2.60M is 65K a row, against the record's "about 110 to 120 thousand a row", and the skeptics wrote 427K to 807K each, against its "361 to 536 thousand" (o, h). Part 2, process finding 7.
- **The rung stage's clock:** 6 h 50 min 51 s (21:58:44 to 04:49:35), N, C, Z, skeptics D, N, Z and W2 (two launches) on one lane and D, W1, W2, skeptics W1 and C and judge N on the other: 0.51 of the longer lane's 810 table minutes, 0.49 without the restart's 17 minutes, against the record's 0.49 to 0.74 (o, h).

### 8. The cost in three spans

Each span is `spend.py` from its start less `spend.py` from its end, over the session's `subagents/` folder, its fifteen workflow folders, the project's folder and `-home-user-fortress-landing-40`; a transcript counts in the span where it last changed. `spend.py` leaves out the coordinator's own transcript, counted apart by message time (`coord40b.py`); this review's transcript (`agent-a47627912e0d93ecd`) last changes after every span's end and cancels in each difference. Printed totals, one call after another: 'TOTAL files=75 written=25.54M' from 16:43:13, 'files=40 written=17.99M' from 19:41:18, 'files=33 written=12.32M' from 21:58:37, 'files=3 written=0.80M' from 10:03:16 (o).

- **Span 1, run 1's landing work, 16:43:13 (`eaf3b4ebc5`) to 19:41:18 (`21578df03b`): 7.55M** (o; the sum by transcript, `spans40b.py`, 7,553.8K). By transcript (o):
  - **Run 1's landing work, 6.22M:** its post-batch review 656K (16:47:55 to 17:17:32); **its record-landing workflow `wf_5fc78829-f56`, 4.78M** (sort 1,028K, page 562K over two agents, judges 534K over two, check 354K, admission 337K, quiz reader 1 309K, quiz author 190K, cold reads 167K over two, write 158K over two, preserve 158K, fix 151K over two, quiz reader 2 137K, skill cold read 92K, revival publish 88K, land 82K, revival page 82K, push 78K, skill writer 73K, reread 66K, quiz grades 64K and 55K, skill fixes 18K); **its headless writers 0.65M** (two streams in `-home-user-fortress-landing-40`, 267K and 228K; the skill writer's two in the project's folder, 60K and 95K); run 1's commit agent's tail, 136K (last changed 16:44:27), already in run 1's 6.24M.
  - **The ladder after run 1, 288K** (16:53:12 to 17:19:09).
  - **The teaching page "Arrays in Fortress" brought up to date, 1,044K** (17:13:15 to 17:38:29), which met a whole array's printing, R-1434, D's (h, the record's section 2).
  - So run 1's landing cost 5.43M in its record-landing with its writers, 6.09M with its review, against run 4's 5.24M and 5.82M (run 1's review, section 8) (h). The coordinator wrote 156K over 87 messages in the span (o).
- **Span 2, the preparation, 19:41:18 to the launch at 21:58:37: 5.67M by the rule, 3.48M by message time** (o). By transcript:
  - **The Fable check's resumed session** (`1da5c1be`, `claude -p --resume`, last changed 21:08:34): 2,211K by the rule, of which 1,191K was written before 16:43:13 and counted in run 1's review's span 1, and **1,020K in this span**.
  - **Decision D's preparation, 2.22M:** the C4 diff and, at the curator's ask at 20:53:16, the APL program's prototype, one worker (`aaced1bb8a4db159d`, 1,290K, 493K of it before 19:41:18); rung Z's amendment for both diffs (932K, 21:23:48 to 21:57:28).
  - **The run-2 amendment, 516K** (19:40:40 to 20:11:03); PLAN in line with it, 170K; `mg-run.sh` in P-30's form, 172K.
  - **The page of `fortress-repo` changes published, 377K**, run 1's record-landing's tail, written in span 1 by message time and last changed at 19:41:33, 15 s into this span.
  - The coordinator wrote 380K over 102 messages (o).
- **Span 3, the run, 21:58:37 to `f0dc7e8ab3` at 10:03:16: 11.52M by the rule** (o):
  - **The run's agents that ended in the span, 8.27M**; with its commit agent, 154K, last changed 10:04:41: **the batch 8.42M** (`batch-measures.py`: 'wf_f91f033a-1d7: 23 agents, 8.42M written').
  - **The coordinator's Agent-tool workers, 3.26M by the rule:** six of the seven probes, **2.96M**: `probe-mg-compiled-2026-12-11` (`af9f04b17db29eed8`, launched 06:27:10, handed back 07:11:12, resumed 07:37:28 for the matrix product's leaf, last 09:58:35), 963K; `probe-prelude-harvest-2026-12-11` (`ab137db0ec92febc1`, 08:01:32 to 08:49:22), 517K; `probe-unboxed-store-2026-12-11` (`ae075af6060f1106c`, 08:01:53 to 09:33:29), 402K; `probe-r1435-2026-12-11` (`ae7e7227cd0125be2`, 08:01:04 to 09:26:02), 382K; `probe-apl-compiled-2026-12-11` (`a210c9578beccfb62`, 08:01:21 to 09:52:09), 368K; `probe-r1436-2026-12-11` (`a97edec02faf740dc`, 08:01:12 to 09:24:13), 328K; and two Sonnet workers, **0.30M**: newer speed measurements and his words (`a805461d3e41a02de`, 05:51:20 to 05:56:32), 170K, and the archaeology of the team's grain mechanisms (`a0cae27265c11d42d`, 07:49:48 to 07:53:49), 131K.
  - **The seventh probe,** `probe-naive-costs-2026-12-11` (`a1213b5df6d54145d`, launched 08:01:42, still writing at 10:07:53, its branch not yet pushed when this review read the remote), 389K by its last change, after the span, **381K written in the span by message time**.
  - **So the probes' share:** 2.96M of the span's 11.52M by the rule, 25.7 %; 3.26M, 28.3 %, with the Sonnet workers; 3.64M of the coordinator's workers by message time in the span (o). The probes ran at his word: "Run it earlier ... It's not that important to have precise timing on a quiet machine" (06:26:09) and "we can splurge on some probes" (07:59:45) (o, the coordinator's transcript).
  - The coordinator wrote 248K over 136 messages (o).

So run 1's landing work cost 7.55M in its span by the rule (6.09M run 1's review and record-landing, 1.04M the teaching page, 0.29M the ladder, 0.14M run 1's commit agent's tail), the preparation 5.67M by the rule (3.48M by message time; decision D's diffs and Z's amendment 2.22M by the rule, 1.73M by message time), and the run 11.52M, 8.27M of it the batch's agents and 3.26M the coordinator's workers; 8.42M the batch with its commit agent.

**By role, the whole run** (writes, then share; `batch-measures.py`) (o): rung workers (6) 2.91M, 34.5 %; skeptics (7 launches) 3.04M, 36.1 %; judge 197K, 2.3 %; gather 579K, 6.9 %; review 517K, 6.1 %; the judge and the repair on the merged tree 222K and 342K, 6.7 %; gates (3 launches) 394K, 4.7 %; commit 154K, 1.8 %; disk 68K, 0.8 %. First calls 1.43M, 17.0 %, 12 cold. No cache refill; one refusal cycle, N's judge. Every agent on Opus (o, the meta files).

**Against the record:** "Run 2 with Z: about 10.9 million tokens written, 12.1 million with the reserve. The range is 8.7 to 15.2 million. About 10 hours 20 minutes, 12 hours 40 minutes with the reserve" (`CLIMB-BATCH-40.md`, "Cost and time") (h). **8.42M: 23 % under the estimate, below the range's floor; of the reserve, 1.01M (N's ruling 0.20M, the review's ruling 0.22M, its repair 0.34M, the second gate 0.25M). 12 h 06 min (21:58:37 to the commit stage's last record, 10:04:41), inside the 12 h 40 min with the reserve,** of which the second gate's 2 h 36 min ran under the probes' load (o, h). By part (o): D 1.09M against 1.6M; C 0.87M against 1.3M; N 1.32M against 1.9M; W1 0.96M against 1.7M; W2 1.29M against 1.4M; Z 0.61M against 1.3M; the fixed roles 1.46M against 1.65M (gather 579K, review 517K, commit 154K, gate 145K, disk 68K), in 5 h 15 min from the gather's start (04:49:35) against "about 1 hour 45 minutes" and the reserve's 2 h 20 min.

### 9. Events

**A VM restart at 04:19:36 stopped the run** (`uptime -s` prints '2026-12-11 04:19:36') (o). The coordinator saw it at 04:19:43, loaded the `cloud-container` skill, checked the tree, the backup and the run's journal, and resumed at 04:20:23 with the same arguments (`resumeFromRunId: "wf_f91f033a-1d7"`), noting it in the check-in file (o, the coordinating transcript). **It stopped skeptic W2's first launch** (`aa729a82f87738f9b`, 04:02:59 to 04:19:27, 301K, nothing committed: W2's SKEPTIC.md:3); judge N had returned at 04:08:39, its result in the journal before skeptic W2's second `started` (o). So the restart did not stop judge N, as the account handed to this review has it (o). The second launch (`a56d55ebbef5b4db2`, 04:20:25 to 04:49:35, 506K) read its predecessor's work and finished (h). The cost: 301K and about 17 minutes of the longer lane (o, i). After the restart the host was the 2.10 GHz Xeon, family 6, model 207 (o).

**A stop of the session's process at about 09:22,** with the VM's boot unchanged (o, `uptime -s`; the check-in file), stopped the second gate's first launch (`a5c7ad05f759f02a5`, 07:24:49 to 09:22:55, 154K) and the six probes. The coordinator resumed the run at 09:23:18 and the probes by `SendMessage` at 09:23:21 to 09:23:29 (o). The gate's detached step 7 kept running; the second launch (`a2af697eec18b7072`, 09:23:19 to 10:00:32, 95K) re-ran no finished step and took it over (h). The boot note had named "The next process stop near 09:30 UTC on 2026-12-11" (o, `git show 7623af5a83:explorations/coordinator/BOOT.md:47`).

**The coordinator's workers beside the batch,** from 05:51 to after the landing (section 8): the speed probe built and timed both programs from 06:27 to 07:11, beside the first gate and the review, and again from 07:37; the six probes from 08:01, at a load of 13 to 25 (the APL and R-1436 probes' own words) (h). The second gate's step 7 ran about 2 h against about 8 min, and the walk check ran beside one probe's timed run (section 6). The landed count and distance stages ran from 07:18:38 to 07:23:35, with no probe running (o).

**The main tree between the gather's start and the push.** No commit but the batch's (o, `git log 7623af5a83..f0dc7e8ab3`); the curator asked to compact at 07:59:45, and the coordinator drafted the boot note in the scratchpad at 08:02:44 and committed it at 10:06:11 and 10:06:23, after the push (o). Run 1's process finding 1 is met.

**Leftovers.** `/home/user/fortress-checker-numerals-meeting` stays with its branch, git refusing its removal for an untracked `ProjectFortress/demos/tennis051707` (the commit stage's `cleanedUp`) (h). `/MethodClosure.java.orig`, 8,744 bytes, a copy that W2's worker made outside every tree, is still there (o, `ls -la`); its removal is refused to agents (W2.worker.5). `/home/user/fortress-base40`, run 1's base build, is still a worktree (o, `git worktree list`).

**One tool call class blocked anew:** the harness's block of a foreground `sleep` (three calls) (section 7). **No agent received text from outside its brief:** no '<agent-message', 'Another Claude session' or 'sent a message while you were working' stands in any of the 23 transcripts (o, `events.py`).

## Part 1. Conformance

No departure from a decision of the curator's landed. Every fix builds its fork's default within the decisions it names; where a default could not be built whole (D's R-1354, R-1212, R-1389, R-1369; C's R-1366, R-1264; N's R-1375 at its tuple assignment, R-1362, R-1370, R-1390; W1's six), the rung reported the row not small with its whole new line and its expected failure, as fork X3 asks (sections 1 and 4). Rung N's one step against P-174 was reverted on its branch and the ruling upheld; the merged tree's one regression of P-173's tie was repaired before the landing (section 1).

### The finding that would change a decision of his

1. **The walk check took 123 s for the three quick programs, over P-30's two minutes,** with a probe's JVM beside C4's start, on the 2.10 GHz placement (section 6) (o). P-30 says the check "must take less than two minutes for its three quick programs, and each program's time is counted on its own, against its own last run" (c). Each program ran faster than at run 1's landing, on another host and another form, so no ratio stands; the commit stage reported 'OVER' and held nothing (o). The probe of the check's time had warned of 130 to 165 s for this form on a slow placement before the launch (h). **(A), his:**
   - (a) Keep P-30 as written: the limit and the per-program comparison stand; the commit stage reports OVER and holds nothing, as now, and the next landing's check runs with nothing beside it, to show whether the sum is the host's or the code's.
   - (b) State the two minutes for the 2.30 GHz placement, or scale them by the host's clock (about 131 s at 2.10 GHz), so that a slow placement alone does not read as OVER.
   - (c) Apply the two minutes to the three programs run at once, as before item 649, and keep the one-after-another runs for the per-program comparison; this costs a second run of about a minute at each landing.

   Recommended: (a). The excess is 3 s with a JVM beside, and P-30's purpose, "to spot a major performance regression", is served by the per-program lines, which begin with this landing.

### Findings for the record, with no decision of his changed

2. **The record's forecast of C5 compiled after run 2 did not hold, and no stage checked it** (section 6). C5 stops at R-1436, C4 at R-1435 and the APL program at R-1063; the forecasts rested on hacks that passed two walls at once (h, i). The run's own checks showed each first wall, and D filed the rows (h). (C): the record's "The measures" for run 2 is past; the next record states a compiled outcome only as a probe has run it without a hack, or as a bound (Part 2, process finding 1).
3. **R-1436's claim and class name the code generator and a call across components; its cause is the compiled checker's capture of a method's own static argument named like the type's parameter, in one component too** (the R-1436 probe, sections 1 and 2) (h). (C), owed: R-1436 rewritten to its cause before its close, as the probe's Q2 (a) drafts it; the coordinator's.
4. **D's guess at R-1435's cause, "the dispatch of `=` between components (by its shape, not read)",** stands in D's REPORT.md decision 11; the APL probe spent three probe programs ruling it out, and the R-1435 probe traced the cause in the code generator (h). The row itself says "Not traced" (o). (C): no record line to change; process finding 6.
5. **The first per-program walk-check lines, the comparand of the next landing, were taken beside a probe's timed run** (`jvms-beside=1`, load 3.0 to 3.8) (o). (C), owed: the next landing's comparison reads them as such, or the coordinator re-times the three on the landed tree with nothing beside, once, before the next landing, as the base build's quiet hour allows.
6. **A listed program left step 7's list by a promotion that no rung declared** (`tests/NumeralJoinQuotientWalk.fss`, W2) (o). The review routed it to R-1452 (h). (C): the manifest's `expectedMoves` names moves off the list; a promotion of an `XXX` program on the list is such a move (process finding 3).
7. **The repair ran `ant testQuick`, and the gate then `testFast`, on one code state** (section 7) (o). The judge's instruction asked it (h). (C): process finding 4.
8. **The gate's second pass ran 2 h 36 min, its step 7 about 2 h against about 8 min, under the probes' load of 15 to 18** (section 6) (h). No verdict changed (o). (C): the cost of probes beside a gate, at his word (process finding 2).
9. **Records made false by another rung, caught and corrected by the review:** F-455's "the place order has no test" (C's branch against D's tests), F-486's "choice" sentence against R-470's settled walk half, Z's handover line (R-1428 for R-1441), W2's revival change's path (h). (D), done in `5c955e8c2d`.
10. **The record's words:** C1's "the place order keeps its JUnit test, run 3's" (no such test, C.worker.4); the record-landing list's F-457, F-461, F-463, F-465 and F-471, which FACTS no longer holds (gather.1); `PLAN.md:83`'s clause that R-1427's repair waits on decision D, and `PLAN.md:85`'s size check in the vocabularies' unsized `DOT`, both stale since Z (gather.2); N's brief's close of R-1375 (N.judge.2); "N, W1 and W2 report their rows' sentences for the batch after" (`CLIMB-BATCH-40.md:498`), which the gather wrote by its manual (h). (B), each the coordinator's at the record-landing.

### Corrections owed in the record

- **The ledger:** R-1436 rewritten to its cause (finding 3), before a rung closes it. The probes' draft rows: the speed probe's lookup defect (a fresh lookup table for each call of a generic function at a run-time size, 21 % of C4's step; `microgpt-compiled/REPORT.md`, section 5), the R-1435 probe's general gap and its generic half (its section 8), the R-1436 probe's sibling, a receiver's argument named as the method's own parameter (its section 5), and the APL probe's rewrites of R-1063 and R-1441 and notes on R-291, R-1202 and R-290 (its sections 6 and 10). Each before the next batch's planner reads the ledger.
- **`PLAN.md`, at the record-landing:** gather.2's two clauses; the 13 lines that the gather lists as naming a closed row (RECORD.md, "PLAN.md and review-queue.md lines that name a closed row"), among them `:12`'s "Next", which names R-1300 as C5's last expected wall; run 2's line into `PLAN-history.md` in its landed form.
- **The review queue, for his sight (P-87):** the loaders' two lines that no size forces and decision D's lines, with Z's how and why and F-58's command before and after (RECORD.md, "Left for the coordinator").
- **FACTS, at the record-landing:** the record-landing list's five missing entries (gather.1) dropped from the record's list.
- **The skills:** Part 3.

## Part 2. Did the practice hold

### The practice's measures, the last five runs

(B39 run 2; B39 run 3; B39 run 4; B40 run 1; B40 run 2.) The figures before B40 run 2 are `reviews/batch-40-review.md`'s, Part 2 (h); B40 run 2's are this review's (o).
- Written: 6.06M; 5.21M; 5.63M; 6.24M; 8.42M (six rungs).
- The tier: Opus, the second ruling on Fable; Opus; Opus; Opus, one ruling on Opus; Opus, two rulings on Opus.
- Launches lost to restarts or the disk: 0; 0; 2 by one VM restart, 0.66M, part carried over; 2 by one VM restart, 0.47M, part carried over; 1 by one VM restart, 0.30M, nothing carried over, and 1 by a process stop, 0.15M, its work carried over.
- Per landed rung: 1.52M; 1.30M; 1.41M; 1.56M; 1.40M.
- Rows closed against rows opened: 35 against 15; 17 against 17; 16 against 17; 18 against 13; 40 against 23.
- Written per row closed: 0.17M; 0.31M; 0.35M; 0.35M; 0.21M.
- First calls: 1.09M, 11 cold; 0.77M, 7 cold; 0.83M, 7 cold; 0.86M, 8 cold; 1.43M, 12 cold.
- Cache refills: 0 each time. Rulings on a rung: 0; 0; 0; 1, 0.20M; 1, 0.20M (N's judge). Rulings and repairs on the merged tree: 0.82M; 0; 0; 0; 0.81M with the second gate.
- Skeptic fix commits (defects of the change): 16 (4); 12 (0); 19 (3); 15 (3); 24 (8).
- Distance: 0 each time.
- Count stage at the gate: about 79 s; about 77 s; about 131 s on a slow 2.10 GHz placement; 76 s on a 2.30 GHz one; about 113 s on the 2.10 GHz placement, alone.
- Distance stage at the gate: 149 s; 132 s; 235 s; 129 s; 173 s, alone.
- Skill's load: 12.6 %; 12.1 %; 11.2 %; 13.7 %; 2,586K characters read, about 1.07M tokens at 2.41 characters a token, 12.7 % (`skill.py`); `revival-changes.md` read whole by 19 of 23 launches, all but the disk check, the first gate, the commit stage and the review judge.
- Briefing, by the tool's counts: 2.4 %; 2.6 %; 3.8 %; 2.4 %; 3.2 % for 14 of 15 launches.
- The statement of the expected failure in the call that first runs a test: 4 of 4; 3 of 4 at the rung's first edit; 3 of 3; 4 of 4; 5 of 5.
- microGPT's walk check: all three 7 of 7 each time; at 57, 49 and 45 s at once on a 2.30 GHz host in run 1; at 42, 47 and 33 s one after another on a 2.10 GHz host in run 2, 123 s, a probe beside.
- Items put on his list that are no real fork: 0 of 2; 0 of 2; 1 of 5; none put; none put.

### Process findings

Numbered for the coordinator, who improves the batch script and the practice from them between batches.

1. **No stage compiles microGPT, and a record's compiled forecast is checked by none** (Part 1, finding 2). Two runs in a row the record stated a compiled outcome that no run had shown: run 1's "meets wall 7 alone" held by composition only (run 1's review, section 6), run 2's "runs to its end" failed. Proposed (mine): where a record forecasts a compiled run of a microGPT program, the gather compiles and runs that quick check on the merged tree once (about 1 minute each, beside its demos) and reports its verdict and first wall against the forecast, red for nothing; and a planner's or a probe's hack that passes a wall is stated with every wall it passes, tested by the rung's own reduced test at the program's call, not at a reduced call.
2. **The coordinator's probes ran beside the gate and the commit stage,** at his word, which accepted rough timings for the probes (section 8). Their cost to the batch: the second gate's step 7 about 2 h against about 8 min, the landing about an hour and a half later than a quiet machine would have given (i), and the walk check's first per-program lines taken beside a probe (Part 1, finding 5). The naive-costs probe's guard waits only at a run's start (section 6). Proposed (mine): a probe beside a batch waits before each timed run while `mg-run.sh` or the gate's stages run, as now, and `mg-run.sh` waits too, up to a bound, while a JVM other than its own runs, printing what it waited for; the coordinator launches no timed probe in the 20 minutes before the commit stage's walk check is due.
3. **No rung that changes the compiled checker runs step 7's listed programs,** so RationalTest's regression first showed at the gate (review.1); its ruling, repair and second gate cost 0.81M and about 3 h 15 min (o, h). Proposed (mine): a rung that changes the checker, or the gather on the merged tree, runs step 7's listed programs under the one library (`tools/suite-compiled/run.sh`, about 8 minutes on a quiet machine), and a rung that promotes an `XXX` program on the list declares it in `expectedMoves` or keeps it passing (Part 1, finding 6).
4. **A judge's repair instruction asked whole suites that the gate's rerun runs again on the same code** (12 min). Proposed (mine): a repair after the gate runs its own tests and the neighbouring ones, and leaves the tracks to the gate's rerun, which the manual already asks for when the repair changes what the gate reads.
5. **The auto-mode classifier refused three `ledger.py note ... --check` calls,** which write nothing, as destructive or undermining oversight (section 7). Each worker recovered. Proposed (mine): the head names `ledger.py check --rows` for a whole line and the note's length by the tool's limits, not `note --check`, since the head also tells workers never to run `ledger.py note`.
6. **A worker named a row's cause by its shape, unread,** in its report (D's R-1435 decision 11), and two probes worked from it (Part 1, finding 4). The skill already asks for "the words 'no run shows it'" on a defect read in the code (`records.md`, "What every report holds"); a guess at a cause is weaker and carried no such mark. Proposed (mine): a cause not traced is written "not traced" and nothing more.
7. **Skeptics now write more than workers:** 3.04M against 2.91M, 36.1 % of the run (section 7). The record priced the code rungs' workers at 110 to 120K a row and they wrote 65K; it priced the skeptics at 361 to 536K and they wrote 427 to 807K. Proposed (mine): price a code rung's worker at about 70K a row and its skeptic at about 0.5M, so a record's estimate does not run 23 % high again.
8. **Fixed defects still grow FACTS:** +18,762 characters and seven entries while 40 rows closed (section 4). Run 1's process finding 4, not adopted.
9. **Of run 1's process findings:** 1 adopted (no main-tree commit between the gather's start and the push; the boot note drafted in the scratchpad); 2 not arising for the landed tables (the repair ran the stages alone); 3 adopted (the per-program line names the program and the host); 4 not adopted (finding 8); 5 not arising (Z removed the vocabularies' declarations beside the library's); 6 recurring (finding 1); 7 tested: Z priced 1.3M, took 0.61M; 8 adopted (the check-ins in `batch40/checkins.txt`).

### Misses, by kind

Numbered on from `batch-40-review.md`'s 1651.

Found inside the batch:
- **The record's words wrong or short, caught by a rung or the gather:** 1652, C1's "run 3's" JUnit test (C); R-1375 in N's closes (N's judge); gather.1, the five FACTS numbers; gather.2, two PLAN clauses stale after Z; the record's "for the batch after" for N's, W1's and W2's sentences.
- **A defect of the change, found by its skeptic:** 1653, D's arrow static argument at no or several parameters (`c11a33b179`); C's field's own name and an object expression's fields (`77e0c2bca0`, `6cf31b398c`); N's placed quotient ranked as no coercion and a literal's numerals kept at their own type (`5cd32c7fc5`, `c361dacf0c`); W1's valid pair refused and an F-bound read at the object only (`c93ef18fec`, `90925342f0`).
- **A worker's form against a decision on record, found by its skeptic, contested, upheld:** 1654, N's fold against P-174 (`75bc7026d3`).
- **A regression of a listed program met first at the gate:** 1655, `tests/RationalTest.fss:34` by N's placement and the tie (review.1; R-1456's case), 0.81M with its ruling, repair and second gate.
- **A listed program moved off step 7's list by an undeclared promotion:** 1656, W2's `NumeralJoinQuotientWalk`, routed to R-1452.
- **Defects of the tree found and filed by skeptics:** 1657, R-1437 (D); R-1438, R-1439, R-1440 (C); R-1443, R-1444 (N); R-1445, R-1446 (W1); R-1450, R-1451, R-1452, R-1453, R-1454 (W2).
- **Records made false by another rung's landed work, caught by the review:** 1658, F-455 and F-486, Z's handover line, W2's revival-change path.
- **Refused calls:** 1659, three foreground `sleep` calls, two removals, three `ledger.py note --check` calls.
- **Leftovers outside the trees:** 1660, `/MethodClosure.java.orig` (W2's worker), N's worktree kept for `tennis051707`.

Found after the gather by the coordinator's probes:
- 1661, R-1436's claim and class off its cause (Part 1, finding 3);
- 1662, D's guess at R-1435's cause, by its shape (finding 4);
- 1663, the planner's hack 5 and decision D's `assign` line each passed two walls, so the record's compiled forecasts for C5 and C4 rested on untested walls (finding 2).

Found by this review:
- 1664, P-30's two minutes exceeded, 123 s (finding 1);
- 1665, the walk check's first per-program lines taken beside a probe (finding 5);
- 1666, the repair's `testQuick` and the gate's `testFast` on one code state (finding 7);
- 1667, the second gate slowed about fifteenfold in its step 7 by the probes (finding 8);
- 1668, the record's price 23 % high, below its own range, the skeptics underpriced (process finding 7);
- 1669, FACTS +18,762 characters while 40 rows closed (process finding 8);
- 1670, four skill sentences made false and one stale source line (Part 3);
- 1671, the account of the VM restart: it stopped skeptic W2's first launch, not judge N (section 9).

**Against the earlier notes.** 9 kinds of miss inside the batch, against run 1's 8. No departure from a decision of his landed; nothing goes to him as a fork; one finding, P-30's limit, is his.

## Part 3. For the skill writer

The sentences of `fortress-repo` that the landing makes false, read on `main` at `f0dc7e8ab3`; the batch changed no file under `.claude/` (o). A grep of both skills for the 40 rows closed and the rows rewritten, R-1427, R-918, R-1375, R-1395, R-1367 and R-1452 (`grep -rnE 'R-(996|1300|...|1452)\b' .claude/skills --include=*.md`), and for the batch's subjects (`IllegalMonitor`, `lazyInit`, `initial value`, `later field`, `whole list`, `bool`, `rank-3`, `function expression`, `fold`), finds the passages below (o). The proposed wording is mine; the writer keeps the skill's form. The revival changes are in `compile-ladder/climb-batch-40b/RECORD.md`, "Revival changes, for the skill writer": D's, C's, N's, W1's and W2's, Z's none, and the repair's in "The review judge's repair".

**On the record's list ("For the skill writer", "After run 2"), checked:**
1. `references/interpreter.md:45`: "A numeral body converts, except in a function expression: `fn (u: ZZ32): RR64 => 8` answers the `ZZ32` 8 (ledger R-1384)." False since W2 (`6c678da92d`): walk converts a function expression's numeral body at its declared return type (`tests/NumeralAtFnExprReturnWalk.fss`). Proposed: "A numeral body converts, in a function expression too."
2. `references/interpreter.md:90`: "It loads a top-level function more specific than a functional method of its name (ledger R-1385). Where the function has static parameters, and the program's own trait that declares the method has them too, it refuses the function." False since W1 (`e2a8727730`): walk refuses such a function within one component at load (`tests/PlainInsideTraitMethodRefusedWalk.fss`, `GenericInsidePlainTraitMethodRefusedWalk.fss`); it still loads one beside a functional method of `FortressLibrary` (R-1425). Proposed: "It refuses a top-level function more specific than a functional method of its name in the same component: 'the top-level function is more specific than the functional method'. Beside a functional method of `FortressLibrary` it loads the function, and a call that both fit runs the method (ledger R-1425)."
3. `references/revival-changes.md:19`: "**Silent defect (R-1385, R-1425):** walk loads such a function, except in the case that `interpreter.md`, "What walk checks", names." False in part since W1. Proposed: "**Silent defect (R-1425):** beside a functional method of `FortressLibrary`, such as `Vector`'s `+`, walk loads such a function and the checker accepts it. A call then runs the method under walk and the function on the compiled path."
4. `references/compiler.md`, "What the compiled path cannot compile yet", the sentence on R-1300's `IllegalMonitorStateException` at `probe(O, ("a", 1))`: no sentence of either skill names it (`grep -rn -i 'IllegalMonitor\|1300' .claude/skills` prints only `references/sources.md:1859`) (o). Nothing to remove; `sources.md:1859` still cites the sentence as a source and goes with R-1300's close.

**Made false or narrowed by run 2, on no list:**
5. `references/revival-changes.md:122`: "Inference of a parameter's type is not built." Narrowed by N (`3b3156b104`, R-1428): a function expression applied where it stands takes its parameters' types from its argument, one name from the argument and several from a tuple's elements (`compiler_tests/FunctionExpressionAppliedWhereItStands`, `FunctionExpressionTupleParametersApplied`). Proposed, after that sentence: "A function expression applied where it stands, as `(fn x => x + 1)(3)`, takes its parameters' types from its argument, as a binding does."
6. `references/revival-changes.md:98`: "If one of them takes the call's numerals at their default type, that one runs." Holds, and the review's repair extends it to a folded constant (`one_library_tests/OneLibraryFoldedConstantTieAtDefault`): the writer may add "or a constant that the fold wrote, as `0/1`, at its default".

**Sentences that hold, met by the batch** (c): `revival-changes.md:26`, the Meet Rule reaching the library's operators, which W1's readings now apply on declared domains; `revival-changes.md:32`, R-342 and R-918, open; `SKILL.md`'s "Static parameters", unchanged by P-185, which no passage names yet; a field's initial value naming only earlier fields (R-1404, R-1405), an array literal's written whole list (P-185) and the rank-3 layout (P-184), which no passage names and the writer may add from the revival-change material.

**New traps, which go to the coordinator, not the skill:** R-1435 (a later supertrait's overload not dispatched compiled), R-1436 (a functional method's own static argument captured), R-1441 (a template's parenthesized gap), R-1456 (a wide denominator's quotient), R-1452 (a folded quotient at a call typed `QQ` compiled).

## Part 4. Routing

The routing check of the manual's "After the landing: the coordinator's routing", step by step (`coordinator/climb-batch-workflow.md:312-327`). Each row and item below was checked against POSITIONS and INDEX first: no POSITIONS entry and no INDEX line names R-1434 to R-1456 (o, `grep -c -w` of each).

**Step 1, each decision named in one line:** section 3. **Step 1a, the base build of the landed tree:** none yet; `/home/user/fortress-base40b` is at `eaf3b4ebc5`, and run 2 changed the code generator, the checker and walk, so a base build at `f0dc7e8ab3`, or at the next base, is owed before the next launch (o, `git worktree list`).

**Step 2, every open row and item filed.**

*The items for him:* none from the batch (section 3). The finding of Part 1, finding 1 (P-30) is his: to the review queue at the record-landing, with its ways.

*The rows the run opened, each with its `PLAN.md` line* (o, `grep -n -w "R-<n>" PLAN.md`): R-1435, R-1436, R-1437, R-1442 and R-1455 on the code generator's line (`:84`); R-1438, R-1439, R-1440, R-1441, R-1444, R-1449, R-1452, R-1454 and R-1456 on the checker's (`:82`); R-1443, R-1445, R-1446, R-1450, R-1451 and R-1453 on walk's (`:83`); R-1448 on the library's (`:85`). Every one of the 21 open has a line.

*The probes' results, for the next batch's planner:* R-1435's fix (`r1435/fix.patch`, `tests.patch`), R-1436's (`r1436/r1436-fix.patch`), R-1063's and R-1441's (`apl-compiled/r1063.patch`, `r1441.patch`), each test first, none landed; with them all three programs run 7 of 7 compiled (section 6). By P-180 and PLAN's target, microGPT compiled and run, they are the next batch's first walls (i). The rows to write first: Part 1, "Corrections owed in the record".

*Record defaults.* X1 to X3, D1, C1, N1, W1, W2 and Z1 landed, W1 in part; Q1 answered before run 2 (item 653, P-87); no reserved point reached that changes what a program does (RECORD.md, "Points to report") (h).

*Queue and PLAN lines that the landing built or made stale.* RECORD.md's 13 lines (`PLAN.md:12`, `:46`, `:48`, `:53`, `:82` to `:87`; `review-queue.md:387`, `:497`, `:804`), gather.2's two clauses, run 2's line into `PLAN-history.md` (Part 1, "Corrections owed in the record").

**Step 3, FACTS:** the commit stage wrote F-53 and F-240 (o, `git show f0dc7e8ab3 --stat`); the rungs' entries are in; F-240 holds (section 5). **POSITIONS:** nothing owed by the run but the answer to finding 1, if he gives one.

**Step 4, the skills:** Part 3, for the record-landing's skill writer.

**Step 5, the next batch after step 4,** so that its workers read the updated skill.

**Step 6:** this review.

**The manual and the script:** process findings 1, 3, 4 and 5. **The coordinator's practice:** process findings 2, 6 and 7.

**Housekeeping:** `/home/user/fortress-checker-numerals-meeting` and its branch (its untracked demo output removed first), `/home/user/fortress-base40`, the probes' worktrees once their branches are merged, and `/MethodClosure.java.orig`, which a person removes (section 9).

## What I did not do

- I built nothing and ran no build, suite, stage, JVM or Fortress program. I changed no code, test, specification text or entry of the record. I wrote this file and its line of `INDEX.md`.
- I read the run's transcripts through scripts, the journal and the result by key, and printed none whole. For spans 1 and 2 I read the transcripts' labels, times and writes, and the coordinator's calls and the curator's messages around the launch, the restarts and the probes.
- These are by reading, not run: that the probes' fixes change only what their reports say (each probe ran its own tests; I ran none); that the walk check's sum would be under 120 s with nothing beside it; the landing's delay that the probes caused; that R-996's place order can differ between two folders.
- I did not judge each rung's code edits line by line beyond their rows' fixes, their tests' runs as the transcripts and the gather show them, the skeptics' and the review's checks, and the team lines they removed (section 2).

## The steps due before the next launch

Each step names what it changes; "none" where it changes no record.

1. **Run 2's landing steps** (`coordinator/references/batch.md`, "The landing"): step 1, the tasks swept; step 2, each decision in one line, from section 3; step 3, this review; step 4, **the record-landing workflow** with `batch: '40b'`, `base: '0f595ad34f1f61ac2b75a033b1f8ba7a3a92cc2b'`, `landing: 'f0dc7e8ab36c5611f65697e5e19eb54ddc323d45'`, once this review has pushed, with Part 1's corrections owed and Part 3's passages.
2. **The record correction the curator asked for at 08:03:14** ("I hope you didn't forget that record correction we've been discussing"), which the boot note puts first (o, `15b7442e0b`): the coordinator's, outside this review's reading.
3. **Finding 1 to him** (P-30), with its three ways, in plain words.
4. **The probes merged and their rows written:** the seven branches' reports, R-1436's rewrite, the draft rows of Part 1, "Corrections owed in the record", and the naive-costs probe's branch once it pushes.
5. **The ladder after run 2,** on a base build at `f0dc7e8ab3` (step 1a), and the three programs' compiled runs on the landed tree without the probes' patches, which the R-1435, R-1436 and APL probes measured on `f3a61e53ab`, whose code equals the landing's (o, `git diff --stat f3a61e53ab f0dc7e8ab3 -- ProjectFortress Library` prints nothing), and the speed probe on `8f138278c7`, which lacks only the repair's two checker files: no new run needed for that.
6. **The walk check timed again on the landed tree with nothing beside it,** once, so that the next landing's comparison has a quiet comparand (finding 5).
7. **Housekeeping** (Part 4).

This review names no change that must not reach `main`.

## For the curator

Run 2 of climb batch 40 ran from 21:58 on 10 December to 10:04 UTC on 11 December. In your time that is 22:58 to 11:04. It is pushed. All six tasks landed. Your decision D is in: C4 and the APL program now carry sized array types, exactly as the two diffs give them, and the APL text is unchanged. No decision you have made was reversed. One result needs your word: the walk check went 3 seconds over your two minutes.

The words this section uses:
- **Walk** is the interpreter. The **compiled path** checks a program with the **checker**, then writes JVM bytecode with the **code generator**.
- The **one library** is the interpreter's library, which the compiled path will move onto.
- A **task** is one change of the run; the record calls it a rung. A **worker** does one task. A **skeptic** examines the worker's change and fixes what it finds. A **judge** rules when they disagree.
- A **row** is one known defect in the project's list of bugs.
- A **probe** is a separate worker that investigates one question and lands nothing.

**What landed.**
- **D. The code generator.** C5's wall 7, `seq(m)` over a matrix, is fixed: the error that hid behind another now shows, and its cause is fixed. A whole array now prints compiled. Your R-996: below. The specification gains the rule for an unexported member and the rank-3 literal's layout, by your answer to item 539.
- **C. The checker.** It now applies the Meet Rule where a method takes a tuple, and a field's starting value may name only the fields above it, on both paths.
- **N. The checker's numerals.** Numerals and typed values now meet by your one rule at every place the rows named, thirteen rows in all, and an array literal may write its element type alone or its whole type, by your answer to item 651. The worker's first form let a folded negative constant into a program's own type, against your rule; the skeptic reverted it and the judge agreed.
- **W1 and W2. Walk.** Walk now refuses some overload pairs that the rules refuse, converts numerals where they stand, and reads an array literal's whole type as the checker does.
- **Z. Decision D.** Both diffs applied as written. The three quick checks pass 7 of 7 under walk, the two full checks 40 of 40, with today's values. Under the checker C4 now has no error and the APL program one, at its grammar's binding statements.

**What the full check found.** The first run of the full check failed one program, `RationalTest`, which N's change made ambiguous at `1/(0/1)`. A judge found the cause in how the checker breaks a tie between numerals, a repair fixed it with its own test, and the second run passed: 4,333 tests, none failing. The checker count and the distance stayed 0.

**Your R-996.** You said: "so let's make it the next one, run 3, if possible. And if not, then the very next one." It is met. Two fresh compiles of the compiler's library and the one library now give the same bytes in every class, under both ways the JVM numbers objects; before this run 36 classes differed. One edge is left, by reading the code only: a program compiled from two different folders might order some methods differently where its declaration meets a library one. A probe is owed.

**For your sight (P-87).** Decision D's lines, and two loader lines that no size forces: `parseRow` keeps an unsized array, and `numbersOf` ignores its result, in both `FlatData` files. Rung Z's report says how and why.

**Programs that walk now refuses that ran before:** a top-level function more specific than a method of its name in the same component; two generic declarations that overlap where the rule refuses it; an array literal whose written whole type does not match it; a field whose starting value names a later field (both paths).

**The decision for you: the walk check's two minutes (your P-30).** The three quick programs took 47, 42 and 33 seconds, one after another, 123 in all, on the slower of the two machines this session gets, with one probe's program running beside the first. Each ran faster than at run 1, but run 1 ran them together on the faster machine, so no comparison holds yet. The earlier study warned that this form takes 130 to 165 seconds on the slow machine. Your choices:
- (a) Keep the rule as it is. The check reports "over" and holds nothing, and the next one runs with nothing beside it. Recommended: 3 seconds over, with a program beside it, is not a sign of a slowdown.
- (b) Allow more time on the slower machine, about 131 seconds.
- (c) Apply the two minutes to the three programs run together, as before, and keep the separate runs only for each program's comparison.

**microGPT compiled.** The record expected C5 to run compiled after this run. It does not: behind wall 7 stood another, which an earlier probe's shortcut had hidden. The probes you asked for this morning found each program's walls and wrote a fix for each, none landed yet: C5 needs one fix in the checker, C4 one in the code generator, and the APL program those and two more. With the four fixes, all three programs pass 7 of 7 compiled. They are the next batch's first work.

**The cost.** The run wrote 8.4 million tokens, 23 % under its estimate, in 12 hours. The probes and two smaller workers beside it wrote 3.6 million more, and slowed the full check's second run from about one hour to two and a half.
