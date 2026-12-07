<!-- The combined post-batch review of climb batch 38, run 1 of `coordinator/CLIMB-BATCH-38.md`, 22 rows in four rungs (K, the compiled checker under P-181: ties, imports and a numeral's brackets; W, walk's load check of generic methods; G, the compiled one library's walls; L, the one library's apis and the front end), by a review worker reading only: each row fixed or left with its test against the decisions on record and the library's way; whether each fixed row was a defect by the team's intent, by `git blame` of the lines each fix replaced and the team's own words on them; each decision of a worker, a skeptic, a judge or a repair sorted; what the fixes let go in FACTS, the skill, the `XXX` tests and the ledger, with FACTS's characters before and after; the team's tests, the revival tests respelled, the count's table and step 7; the gate, its two repairs and microGPT; the misses, the briefing's use, re-measuring and the rungs' size; the cost in three spans, the two VM restarts' among them; the routing, with the rows that runs 2 and 3 must now take; and a section for the curator that shows each task on small programs. -->
<!-- Base `da7e3d7ebc2ea9bbc61b40fc52f37b5383803e53`; base build `/home/user/fortress-base38`; launched 02:22:33.705 UTC on 2026-12-07 (the coordinator's Workflow call), from a check-in's turn; run `wf_69fd75ae-f60`, 21 agent launches (14 in the folder of session `a0569475` to the first VM restart, 7 in the folder of session `fe616d40` after it); two VM restarts, at 08:11:30 (the review's repair killed, resumed 08:14:14) and 09:00:38 (the gate after the review killed, resumed 09:02:23), the disk not rolled back; all four rungs approved by their skeptics, no rung judge; the merged-diff review blocked on R-1285, its judge (Opus) ruled a repair, landed as `1a997bf88`; the gate after it red at the count stage only, its judge (Fable, the second ruling) ruled a repair of two tools, `2d3e3c6d0`; the second gate green; landed on `main` as K `9dac09d54e`, W `b4361557df`, G `d6d3485bea`, L `c199610c6d`, the closes `fea7f843a9`, the gather's record `da2698c58`, the review's corrections `085845e62`, the two judges' rulings `2e75625e5` and `3ad3504be`, the two repairs and the gate's tables `31a63ffb3` (10:41:12), pushed by the commit stage at 10:41:41 (origin's reflog) with no hold. Read against `main` at `bf9a822df`, whose one commit after the landing is the boot note. Sources: P-181, P-180, P-45, P-46, P-26, P-37, P-96; the batch record's sections 1 to 6 and its forks X1 to X3, K1, W1, G1 and L1 (`coordinator/CLIMB-BATCH-38.md:670-676`); the batch folder `compile-ladder/climb-batch-38/` (RECORD.md, JUDGE-review.md, REPAIR-review.md, JUDGE-gate.md, REPAIR-gate.md, gate/); the rungs' REPORT.md and SKEPTIC.md; the run's result as the Workflow tool returned it (`/tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/tasks/wn45gqd7w.output`, read by key); the run's journals and transcripts. The gate's results are cited as its agents returned them and as `gate/` holds them, and were not run again. The measures are `batch-measures.py`'s on the run's two directories, `spend.py` over the brief's folders, and scratch scripts in /tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/scratchpad/batch38/rev38/ (copied from climb batch 37b's review: calls_mod.py, agents.py, brief2.py, brief3.py, ef36.py, runs3.py, skill.py, longcalls.py, blamehunks.py; new: spans38.py, coordw38.py, runspend.sh). Tokens are writes only (input plus cache creation, one count per message id). Each claim carries its kind: (o) observed, a command's output or a transcript; (c) read in the code or a text of the tree; (h) read in the history, git or the record; (i) inferred. Besides reading, this review ran only those scripts, facts-extract.sh, `ledger.py count`, `heads` and `landing-check` (the ledgers copied to the scratch folder for the counts), `uptime`, `df`, grep, sed, diff, git and the journal reads, which write nothing in the tree. It ran no build, suite, stage, JVM or Fortress program. -->

# Climb batch 38, run 1: four of four rungs, 18 rows closed, three left as halves and R-1285 repaired but not closed, 20 rows opened; no fix took out behaviour the team stated as its rule; the review caught rung K's tie error masking a refused set (R-1285), its repair holds the error, and a fourth revival test, respelled by K's skeptic and not restored, still hides that masking through a tie's empty type; a red gate from a stale tool copy, repaired, then a second gate that measured the same code again; a run of 6.35M in 8 h 20 min, 27 % over the estimate with its reserve; the two VM restarts killed 0.41M; no departure from a decision of his landed, and one finding bears on an entry he is to decide (judge-review.1)

## What came up in this run

### 1. The landed changes against the decisions, rung by rung and row by row

Lines are `main`'s at `31a63ffb3`, the landed tree. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`. The gather applied K, W, G, L, the manifest's order; one file is shared, `Specification/appendices/changes.tex`, by W and L, and every hunk applied cleanly (`compile-ladder/climb-batch-38/RECORD.md`, "The rungs applied, in order", "Conflicts") (h). The prelude, microGPT and the skill are untouched: `git diff --name-only da7e3d7eb 31a63ffb3 -- .claude explorations/run-c4/src explorations/apl/mg ProjectFortress/LibraryBuiltin 'Library/Compiler*'` prints nothing (o). Outside `explorations/`, 131 files changed, 1,454 lines in and 335 out: 4 library files, 15 source files (the two generated parsers among them), 109 test files and 3 of the specification (o). No team test changed: none of the test files that the batch added, renamed, deleted or edited exists at `a874948ac` (o; section 5).

**K, the compiled checker under P-181: six rows, five closed, R-579 left not small (F-434 added; F-408 and F-429 rewritten). Fork K1, with one clause beyond its words and one departure from them, the second repaired after the review.**
- **1136, fixed.** `compiler_tests/XXXGenericTieInUnitAmbiguous.test`, whose program is the team-shaped run test `GenericTieInUnitFirstByPlace` renamed and keyed 'Ambiguous call to function f1'. The head of the call's resolution no longer keeps the first by place for a tie among the unit's own declarations (`scala_src/typechecker/impls/Functionals.scala:1255-1295`) (c). K1 gives 'Ambiguous call' only to "a tie among a unit's own declarations that the overloading check accepts" (`coordinator/CLIMB-BATCH-38.md:673`); the rung took out the clause for every such tie, so a tie of a set that the check refuses reported the call's error and stopped the checker before the set's refusal. The review recorded it as R-1285 and blocked; the judge ruled a repair; `1a997bf88` holds the tie's error in the error log and has `compiler/StaticChecker.java` report the overloading check's refusal in its place where the check refuses a set (`StaticChecker.java:223-226`, `:253-262`, `:275-298`; `scala_src/useful/ErrorLog.scala:18-45`; `Functionals.scala:1255-1257`, `:1285-1291`, `:1398-1423`) (c). Its tests `XXXGenericMethodBoundsInheritedNoMeetCompiled.test` and its `B` twin, in both orders of the declarations (h).
- **The override clause, beyond K1's words.** A tie that the other clauses leave is decided by a declaration that another of the tie overrides with `override` from a type below (`Functionals.scala:1041-1096`); without it, `compiler_tests/XXXOverrideOverStaticParameterCompiled` was refused 'Ambiguous call' (K's REPORT.md, "What changed and why"). Settled by P-181, "a rule of the language decides it", with `basic/traits.tex`, "Method Declarations"; F-434 states it, and that it reads `override` without that section's condition that the overridden parameter type be strictly narrower, though no accepted program differs (K's SKEPTIC.md, program 3) (h).
- **1145, fixed.** `XXXTieErrorOrderA.test` (and `B`): `callType` takes the declaration that `decide` decides, so the Return Type Rule's refusal shows in both orders (`Functionals.scala:1027-1040`, `:1101-1107`) (c).
- **1144, fixed, closed with `--test none` and the `javap` note** (15 compiles: the base named `T` 8 times and `S` 7; the new code `S` 15 times). `CoercionOracle.checkCoercionTrait` takes the coercions by place, names the first of a covered tie and refuses any other tie, 'Ambiguous coercion in coercion to K' (`scala_src/typechecker/CoercionOracle.scala:339-409`; `XXXCoercionTieAmbiguous`, `CoercionTieCovered`) (c, h).
- **1142, fixed.** `XXXOnDemandImportsDuplicate.test`; a name that two or more apis bring on demand alone is checked as one set by every rule (`scala_src/typechecker/OverloadingChecker.scala:403-427`); the skeptic's `XXXOnDemandImportsMeet` gates the Meet Rule's face (`fe0654f24`) (c, h).
- **1150, fixed.** `XXXOwnOperatorAtLibraryTypes.test`; each of the unit's own declarations is judged against the implicitly imported library's by the No Duplicates Rule only (`OverloadingChecker.scala:278-302`, `:320`). The Meet and Return Type Rules against the library stay R-918's, rewritten with a note (h).
- **579, not small.** Its cure lies in `checkApplicable`'s lifted inference at `self` (`Functionals.scala:157-160`), outside `numeralTie`; its new line written; `one_library_tests/XXXOneLibraryIntegralNumeral` stays (h).
- **The skeptic's fix `c397e67ba`:** `tieType` no longer types a tie at excluding parameter types by the intersection of its return types; it is 'Ambiguous call' (`XXXTieNoValueAmbiguous`), by P-181's "also at a type that holds no value". Its reach turned `compiler_tests/XXXOverrideReturnTypeNotSubtype` red, and `4e874efb3` respelled that revival test's line (section 5; Part 1, finding 1) (h).
- The specification: no sentence made false (K's grep, REPORT.md, "Sentences of the specification made false"). The count and the distance on K's final code equal climb batch 37b's; the count stage timed 87.7 s on the base and 96.1 s on `d8df33331`, the skeptic's 86.0 s and 93.0 s (h).

**W, walk's load check of generic methods: four rows and R-1123 closed (F-435 added; F-405, F-26, F-257, F-174 and P-45 rewritten). Fork W1 with two of its steps not built, each recorded as a row (fork X3).**
- **780, fixed, and R-1123 with it.** `tests/GenericTraitFunctionalMethodsNestedWalk.fss` and `GenericFunctionalMethodsExcludingWalk.fss`, both promoted. `GenericMethod.getParams` leaves out a functional method's `self` (`interpreter/evaluator/values/GenericMethod.java:213-222`), so the load check's inference reads the pair and a call chooses between them (c). R-1123 was rung V's row in run 2 (`CLIMB-BATCH-38.md:879`); R-780's fix fixed it, and walk's suite turned its expected failure red, so the rung promoted it (W.reserved.1, at its default) (h).
- **W1's "when the trait or object is loaded, not at an instance":** not built. The pair is read where the object's `Constructor` is made, at a generic object's first instance, never where no object is made (decision D2; R-1269 with `XXXGenericTraitMethodsReturnRuleAtLoadWalk`) (h).
- **1139, fixed.** `tests/GenericMethodBoundsInheritedNoMeetWalk.fss` with its `.test`, now keyed by walk's words, `load_exception_matches=(?s).*Overloading of tb.*fails the Meet Rule.*`. `methodPairValid` reads each symbolic instance with its receiver (`OverloadedFunction.java:1132-1157`) (c).
- **1133, fixed.** `tests/GenericMethodBoundsMeetWalk.fss`. `genericMeetCovered`, `methodMeetCovered`, `whereOf`, `typeEnvOf`, `meetParams` read two generic dotted methods' symbolic instances (`OverloadedFunction.java:1470-1561`, `:1574`) (c).
- **1134, fixed, one step of two.** `tests/GenericMethodBoundSameNameWalk.fss`. `Constructor.BoundWriter.forAPIName` writes a bound's api (`Constructor.java:954-956`). W1's second step, each key's symbolic instance made in the environment that declares the bound, was not taken: the test passes without it (decision D4; R-1272 with `XXXGenericMethodBoundUnimportedApiWalk`, beside R-762) (h).
- **The five routed test files**, each keeping the value it checks (section 5). Two new tests beyond the section (`GenericMethodObjectWiderBoundNoMeetWalk`, `GenericMethodBoundRedeclaredThroughApiWalk`) (h).
- The specification: W took the clauses of rows 780, 1133 and 1134 out of Appendix I's entry "Overloading with static parameters" (`1e977f748`); the gather took out row 1123's clause and rewrote the No Duplicates sentence, which was false for R-1268's case on the base too (`changes.tex:3161-3169`, `:3196-3201`) (h). `STAGE_BLIND`: walk's three Java files and `test_library/`; the skeptic checked the list against the diff (h).

**G, the compiled one library's walls: three rows closed, R-643 unchanged, R-1140 traced (F-436 added; F-34 and F-396 rewritten). Fork G1, its first way, and one sibling site that the skeptic fixed.**
- **1138, fixed.** `compiler_tests/NarrowingBridgeTargetParameterName.test` (promoted). `generateForwardingFor` takes the target's instance apart, `null` for the type's own declaration (`compiler/codegen/CodeGen.java:815-881`, `:1756`) (c). The skeptic's `9734b39b9` gives the override bridge and the tuple-joining bridge the same repair (`:1557`, `:1722`; `OwnDeclarationBridgeParameterName`), which the worker had left with "no test shows a defect there" (h).
- **1137, fixed.** `GenericMethodClosureSelfThroughTrait.test` (promoted) and `one_library_tests/OneLibraryRunConditionalReduction.test`. A generic method's body holds `self` at its declaring type (`CodeGen.java:2918-2955`, `:3053`), as `addSelf` types it in a method without static parameters (c).
- **1149, fixed.** `OneLibraryRunOpenRangeSubscript.test` (promoted). `narrowingBridges`, a pass of its own for each object, writes a bridge at each inherited descriptor whose return type a declaration narrows (`CodeGen.java:1261-1314`, `:5447`); it leaves out generic methods, functional methods, payload number objects and pairs whose types name a static parameter (F-436's limits). The skeptic's `NarrowingBridgeInheritedNotFirst` gates it on the prelude (c, h).
- **643:** run once after R-1138's fix, unchanged (fork X2). **1140:** its test `one_library_tests/XXXOneLibraryRunAssertMessage` with its link test; traced to the varargs array's missing `map` finder, which the skeptic tied to R-1170 (h).
- **The traced programs of step 7:** `ArrayListQuick` (R-1273, R-1274), `FlatTowerRungF` (R-1275, R-1276, R-1277), `NumberOwnTypeArrayWalk` (R-1173), `simpleBig` (R-1278); two more met, R-1279 and R-1280; the skeptic's R-1281, an override inherited through a supertrait other than the first (h).
- `STAGE_BLIND`: `CodeGen.java`, its tests and `compile-ladder/gate/suite-compiled.tsv`, where three programs joined under the one library by hand (G.reserved.1, at its default) (h).

**L, the one library's apis and the front end: seven rows, five closed and two halves (F-437 added; F-285 and F-383 rewritten). Fork L1, with three fixes of the skeptic's beyond its rows' words, each a sibling or a sentence of the specification.**
- **1159, half.** `one_library_tests/OneLibraryPureListRangeSubscript` (promoted): `Library/PureList.fsi:69-70` states the component's two subscripts. A pure list's open-range subscript `l[#]` is still typed at `Indexed`'s; the row is rewritten to that half (fork X3). The skeptic's `d944dbb42` states `map` and `ivmap` (`PureList.fsi:83-84`; `OneLibraryPureListMap`) (h, c).
- **1167, fixed.** `OneLibraryMaybeGetDefault`: `Condition`'s api states `getDefault` (`Library/FortressLibrary.fsi:1028`); the skeptic's `0dba8f6ab` states `reverse` (`:1024`; `OneLibraryConditionReverse`) (c).
- **1168, fixed.** `XXXOneLibraryQuickCheckImport` with `compile_err_does_not_contain=For generate`: `GenGenerator.generate` answers `T` in the api and the component (`Library/QuickCheck.fsi:112`, `QuickCheck.fss:134`). The compile still stops at Random's ten errors, R-1233's, rewritten to take the test as its reproducer (c, h).
- **1254, fixed.** `parser_tests/WhereWidensOrCoerces` (promoted, a `typecheck` test): the grammar tries `widens or coerces` before `widens` (`parser/MayNewlineHeader.rats:162-165`). The skeptic's `a6d3751f6` refuses the constraint in a coercion without `widens` (`parser_util/SyntaxChecker.java:334-339`; `XXXWhereWidensOrCoercesWithoutWidens`), as `basic/conversions-coercions.tex:278-279` asks (c).
- **1255, half.** `parser_tests/WideningCoercionModifier` (promoted, `typecheck`): the syntax check lets a coercion take `widens` (`SyntaxChecker.java:258`, `:301-303`); the code generator still refuses it (`CodeGen.java:3558-3561`; `compiler_tests/XXXWideningCoercionCompiled`), the row rewritten to that half (c, h).
- **1160, fixed.** `tests/SyntaxCheckRefusalAtLoad.fss` with its `.test`: the harness counts an exception that holds static errors, the parse's among them, as a refusal at load (`tests/unit_tests/FileTests.java:882-885`) (c).
- **1120, fixed.** `tests/NotEquivShorthandWalk.fss`: the overview's three ASCII names become `NSUBSET`, `NSUBSETEQ` and `NEQV`, in the revision form, with a box and Appendix I's entry "The ASCII shorthands of three operators, in the overview" (`Specification/preliminaries/overview.tex:401-405`, `:422-427`; `changes.tex:6699-6766`) (c).
- Met on the way: R-1282, the checker's crash on a `where` clause that binds a `bool` parameter (`tests/whereTest.fss`) (h).

**The repairs on the merged tree.** The review's repair is K's, above. The gate's repair edits three tool files and no file of the original tree: the count stage's instrumented copy of `StaticChecker.java` refreshed and its checksum (`explorations/coordinator/tools/checker-count/run.sh:70`), and four anchors of the distance stage (`explorations/coordinator/tools/distance/add-patch.py:122-194`) (h).

**The rows that turned out not to be small.** Three: R-579 (K), R-1159's open-range half and R-1255's code-generator half (L). And two steps of fork W1 that rung W did not build, each now a row (R-1269, R-1272) (h).

**What the two paths still do differently after this run.**
- A unit's two on-demand imports that break the Meet Rule: the checker refuses them; walk loads them and runs one body (R-1267) (h).
- Walk's generic methods: two of one key and one domain load, the second dropped (R-1268); a generic trait's invalid pair is checked only in an object's instance (R-1269); a set whose overlap a third covers is refused when the three share one key (R-1270); at equal declared parameter types a call runs the inherited method (R-1271, where the compiled run answers the object's own); a bound by an api the component does not import stops where the object is made (R-1272). The checker refuses or answers each by the rules (h).
- A coercion with `widens`: both front ends read it; the code generator refuses it (R-1255) (h).
- Against the one library: a pure list's `l[#]` is typed at `Indexed` (R-1159), a list's at `Indexed` too (R-1273) and its `l[1#2]` at `ZeroIndexed` (R-1283); QuickCheck stops at Random's api (R-1233); walk runs each (h).
- Now the same, where the base differed: a tie among a unit's own declarations is 'Ambiguous call' on the compiled path in both orders, where walk refuses or chooses at run time as before; walk's generic dotted methods are read with their receivers, as the checker reads them; the nested pair of R-780 runs on both; a narrowing bridge, a generic method's closure over `self` and a range's narrower `left` run compiled under the one library (h).

### 2. Whether each fixed row was a defect, by the team's intent

**How it was read.** For each rung's commit on `main` and for the review's repair, `blamehunks.py` blamed on the commit's parent every line that a hunk replaced, limited to `ProjectFortress/src`, `Library` and the specification, the generated parsers left out; a line whose commit is an ancestor of `a874948ac` is the team's (each blames to `^5a68404fdf`, the conversion's cut of 2012-07-19), any other the revival's (o). Then the team's comments and api text on those lines, and their siblings.

**The answer: no fix took out behaviour that the team stated as its rule.** Where a team line was replaced, the team's own comment, sibling or text points to the fix, or the team left no word; where the replaced line was the revival's, the team's 2012 code shows the check unfinished.
- **K's R-1136 replaced only the revival's lines** (`da5f707779`, climb batch 36's rung K, which kept the first by place; `a3eba5067f`; `b7b5b0c02b`) (o). The team's 2012 head sorted the candidates and checked nothing beneath its own comment: "// Sort the arrows and instantiations to find the statically most applicable ... // ensure that head is actually more specific." (`a874948ac:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:450-454`) (h). So the team meant a check it did not write; P-181 states it.
- **K's R-1144 replaced a team line,** the oracle's head over `getCoercionsTo(u)`'s set (`da7e3d7eb:...CoercionOracle.scala:349`), with no team word on the choice; and the team's construction of the oracle (`STypeChecker.scala:159`), which now passes the error log (o, c).
- **K's R-1142 and R-1150 replaced no line** (pure additions in `checkOverloading`); the team's text asks for them: "The set of all declarations that are declared or imported (either explicitly or on demand) by a component must satisfy the overloading rules" (`Specification/basic/components/source-code.tex:257-259`) and "Every component implicitly imports the Fortress core APIs" (`:306`) (c).
- **W's R-780 replaced the team's `GenericMethod.getParams`,** which returned `self` among a functional method's parameters (`da7e3d7eb:...GenericMethod.java:213`). The team's sibling filters it out for the same use: "Method values have this filtering applied to them. This is necessary to create proper fm$whatever methods to be called by the functional method wrapper." (`interpreter/evaluator/values/MethodClosure.java:51-57`, team lines) (o, c). Against the old line.
- **W's R-1139, R-1133 and R-1134 replaced only the revival's lines** (`df5948e7b8`, `9879d43860`), the revival's own load check (o).
- **G replaced three team lines, and the team's comments beside two of them point to the fix:** "// Think inst is unnecessary for self-forwarding" above the instance that R-1138's target took (`da7e3d7eb:...CodeGen.java:860-866`), and "// Bug here, not getting the type name right." above the generic method's body maker that R-1137 changed (`:2961-2966`); the narrowing bridge's call (`:1686`) carries no word (o, c). The other replaced lines are the revival's (`06cd094706`, `d56eb8a882`) (o).
- **L replaced team lines in four places.** QuickCheck's `generate(c:TestContext): Generator[\E\]` in `GenGenerator` (`da7e3d7eb:Library/QuickCheck.fsi:112`) against the team's own doc of the inherited `generate`, "Generates an instance of `T` in the context of `c`" (`:89-91`), and of `fromGenerator`, "Transforms a resulting `Generator[\E\]` back to a desired type, `T`" (`:109-110`): against the old line. The grammar's alternatives (`MayNewlineHeader.rats:149`, `:181-184`), whose own comment lists `Type w widens w or w coerces w Type` last, where a PEG never reaches it after `widens`; the specification gives the constraint (`conversions-coercions.tex:243`, `:270-273`): no team word for the order. The syntax check's method modifiers (`SyntaxChecker.java:300-301`, `:331`), which refused `widens` on `coerce` though the grammar of a coercion gives it (`conversions-coercions.tex:228`): no team word. The overview's three names (`overview.tex:401-405`), against the team's 2012 restart (`Documentation/Specification/Prose/Language/lexical-structure.tick:585-589`) and its operator data (`parser_util/precedence_resolver/operators.txt:210`, `:352`, `:354`), the team's later word by P-26 (o, c; the citations are L's REPORT.md's and its decision record's).
- **The review's repair replaced team lines of `StaticChecker.java`'s stage order** (`da7e3d7eb:...StaticChecker.java:249`, `:263-264`), where a type error returns before the overloading check runs (`:268-272`); the team wrote no word on why. The repair keeps that order but for a held tie (o, c). It changes a team design to give K1's reported error, not a defect of the team's: the judge named it as way (a)'s cost (`JUDGE-review.md`, "For the curator") (h).

| Row | Lines the fix replaced, by `git blame` on its parent | The team's word on them |
|---|---|---|
| 1136 | revival: `Functionals.scala` (`da5f707779`, `a3eba5067f`, `b7b5b0c02b`) | for the fix: "ensure that head is actually more specific." with no check (2012) |
| 1145 | revival: the same file | the same |
| 1144 | team: `CoercionOracle.scala:41`, `:349`; `STypeChecker.scala:159`; revival `:381-382` | none |
| 1142, 1150 | none (additions) | for the fix: `source-code.tex:257-259`, `:306` |
| 780, 1123 | team: `GenericMethod.java:213` | against: the sibling `MethodClosure.adjustParameterList`'s comment |
| 1139, 1133 | revival: `OverloadedFunction.java` (`df5948e7b8`, `9879d43860`) | the revival's check; the Meet Rule for Dotted Methods (`advanced/overloading.tex:417-430`) |
| 1134 | revival: `Constructor.java:954-956` (`df5948e7b8`) | the revival's key |
| 1138 | team: `CodeGen.java:863`, `:1686`; revival `:865`, `:1487`, `:1652` | against: "Think inst is unnecessary for self-forwarding" |
| 1137 | team: `CodeGen.java:2965` | against: "Bug here, not getting the type name right." |
| 1149 | none (additions) | none |
| 1159, 1167 | none (additions) | the library's api rule: the component declares them |
| 1168 | team: `QuickCheck.fsi:112`, `QuickCheck.fss:134` | against: the team's doc, "Generates an instance of `T`" |
| 1254 | team: `MayNewlineHeader.rats:149`, `:181-184` | none; the specification gives the constraint |
| 1255 | team: `SyntaxChecker.java:300-301`, `:331` | none; the coercion's grammar gives `widens` |
| 1160 | none (additions in `FileTests.java`) | none |
| 1120 | team: `overview.tex:401`, `:403`, `:405` | against: the team's 2012 restart and operator data, its later word |
| 1285 (repair) | team: `StaticChecker.java:249`, `:263-264`; revival `Functionals.scala` | none on the stage order |

**Against the post-mortem of R-932's faults** (`coordinator/postmortem-2026-11-30-row-932/REPORT.md`, section 7). K's revival change names the team's 2012 comment as what it finishes (RECORD.md, "Revival changes", rung K), so the intent check held where it mattered most this run (h).

### 3. The decisions that landed, each in one line, sorted

Four kinds, by what each needs: **(A)** it would change a decision of his, or an entry he is to decide (named, with options in Part 1); **(B)** a reason in the record that is no longer true; **(C)** a correction of an entry's ground that changes no decision; **(D)** a confirmation, settled by the source named. The result's `forCurator` (32 entries) and `holdsSettled` (one) lists were inputs (o).

**The record's forks.**
- X1, three runs of one record; X2, what the batch takes; X3, one row at a time: (D) by his go for run 1 (boot note `e2183efe2`, 02:18) and P-180; held, three rows left as halves by X3.
- K1: (D) by P-181 and the tie-rule review's cases A, C, D and E; F-434, F-408, F-429. Its clause "that the overloading check accepts" was broken and repaired (R-1285).
- W1: (D) by P-45 and the specification's rules; F-435, F-405, F-26, F-257, F-174, P-45. Two of its steps not built, by X3 (R-1269, R-1272).
- G1: (D) by its first way, the code generator's own `addSelf`; F-436, F-34, F-396.
- L1: (D) by the library's api rule, the specification and P-96; F-437, F-285, F-383.

**Rung K's worker** (`rung-checker-ties-imports/REPORT.md`, "Decisions").
- 1, the clause `top.forall(ofThisUnit)` taken out: (B) its ground "fork K1, P-181's way 1a" missed K1's "that the overloading check accepts"; the judge repaired it.
- 2, three tests lose their tied calls to keep their keys: (B) overturned by the judge, "fitted the tests to the code"; the repair gave the calls back.
- 3, the override clause: (D) by P-181 and `traits.tex`; F-434 states its width.
- 4, `callType` reads `decide`: (D) by K1.
- 5, the coercions' cover by `coversOverlap`, the refusal through the error log: (D) by K1's case C; F-434.
- 6, R-1144 closed with `--test none`: (D) by the section.
- 7, only names that two or more apis bring on demand alone: (D) a worker's choice within K1; F-434 states it.
- 8, the library judged by No Duplicates only: (D) by K1's sentence, the Meet half staying R-918's (K.worker.1 and K.skeptic.1, on the list for the batch after).
- 9, the implicit apis read as `TopLevelEnv` reads them: (D) a worker's choice of the code's form.
- 10, R-579 not small: (D) by X3 (K.worker.2 and K.skeptic.2, on the list).
- 11 and 12, the base build's one timed count; no second pass: (D) by the section and `compiler.md`, "The checker's time".

**Rung K's skeptic.** `fe0654f24`, the Meet face's test: (D) by `source-code.tex:257-259`. `c397e67ba`, `tieType` at excluding types: (D) by P-181. `4e874efb3`, `XXXOverrideReturnTypeNotSubtype.fss:13` respelled to keep its pinned message: (A) the same move the judge ruled wrong for decision 2, not restored, and it hides a masking that no row holds (Part 1, finding 1). `1832b87e2`, `6f3beefed`: (D). R-1267 filed: (D) by `tests-writing.md`'s homes. K.skeptic.3's question on the override clause: (D) by P-181, not filed, as the gather says.

**Rung W's worker** (`rung-walk-generic-method-load/REPORT.md`, section 10).
- D1, `self` left out of a generic method's parameters: (D) by W1.
- D2, the pair read at the `Constructor`, not at the trait's load: (D) by X3, R-1269 filed (W.worker.2 and W.skeptic.2, on the list).
- D3, `domainsExcludeTogether` not extended: (D) a worker's choice; no program shows the need.
- D4, R-1134's second step not taken: (D) by X3, R-1272 filed beside R-762 (W.worker.3 and W.skeptic.3, on the list).
- D5, R-1139's key in walk's words: (D) by `tests-writing.md`.
- D6, the receiver read for two generic methods only: (D) a worker's choice within W1, R-444's plain pair left.
- D7, R-1123 promoted here: (D) by P-180; W.reserved.1 at its default; (B) run 2's rung V's step 2 and its Appendix I clause (`CLIMB-BATCH-38.md:879`, `:890`) now name a closed row.
- D8, two tests beyond the section: (D) a worker's choice.
- D9, the routed tests respelled: (D) by W1, each keeping its value.

**Rung W's skeptic.** `27cf5701d`, R-1270, R-1271, R-1272 with their tests: (D) by `tests-writing.md`. `e3b37a112`: (D). W.skeptic.4 with W.worker.4, the skill's `worktrees.md:66-68` against the brief, and the refused harness run: (D) by the brief's rule, as his list's default says; only an allow rule would be his (Part 4). W.skeptic.5, P-45's "line up" sentence against the revision box of `advanced/overloading.tex:644-652`: his, and (C) its entry says "No default on record", but P-45's own "Walk and the checker must accept the same pairs" gives one: both paths accept `SkSameDomainKeys` now, where walk refused it before, and F-75 marks the equal-count scope as a rung's choice he has not decided (`POSITIONS.md:44`; `FACTS.md`, F-75).

**Rung G's worker** (`rung-compiled-one-library-walls/REPORT.md`, "Decisions").
- 1, R-1138's target instance apart, at the narrowing bridge only: (D) by G1; its "not at the override and shadowed bridges" reversed by the skeptic's `9734b39b9`, (D) by G1's own words.
- 2, `self` at its declaring type: (D) by G1's first way.
- 3, `narrowingBridges` with its exclusions: (D) a worker's choice; F-436's limits.
- 4, R-643 left, R-1140 traced: (D) by X2 and the section.
- 5 and 6, step 7's list and the traced rows: (D) by the section; G.reserved.1 at its default.
- 7, the footer: (D) by `committing.md`.

**Rung G's skeptic.** `9734b39b9`: (D) by G1. `8bc13cb46`, R-1281 with its tests and R-1140 to R-1170: (D) by `tests-writing.md` and the row's own cause. `4b518c710`: (D).

**Rung L's worker** (`rung-library-apis-front-end/REPORT.md`, section 11).
- 1, `typecheck` tests for R-1254 and R-1255: (D) by F-437's reason, the code generator's refusal.
- 2, R-1255 kept open, rewritten: (D) by X3's "its row stays open, with its whole new line" (L.worker.1 and L.skeptic.1 asked which form; X3 answers).
- 3, R-1168 closed, R-1233 takes the test: (D) by `records.md`.
- 4, R-1159 left open for `l[#]`: (D) by X3 and P-180 (L.worker.2 and L.skeptic.2, on the list).
- 5, `abstract` on one member: (D) by `library.md`'s api rule.
- 6, the harness's predicate: (D) a worker's choice; F-383.
- 7, Appendix I's entry and P-26's date: (D) by P-96.
- 8, no line for step 7's list: (D) the gate tries a new program itself.

**Rung L's skeptic.** `a6d3751f6`: (D) by `conversions-coercions.tex:278-279`. `0dba8f6ab`, `d944dbb42`: (D) by the api rule, sibling members of its own files. `7316c5feb`: (D). L.skeptic.4, a design-limit row for widening: (D) the coordinator's record call, default no row; the preamble names the feature (`Specification/fortress/preamble.tex:77`).

**The gather and the merged-diff review.**
- The gather's corrections of Appendix I and the rows' re-anchoring: (D) by RECORD.md's scan.
- gather.1, answer 70 and item 374 (R-918) settled by P-180 and `source-code.tex:257-259`, `:306`: (D); the review took it off his list.
- The review's R-1273 rewrite, R-1283, R-1284, R-1285, F-436 and F-434: (D) by its probes.
- The review's step 7 routing of twelve candidates: (D), each to a row or to none with its reason.
- The review's fix checks: it passed `4e874efb3` as "a part of `c397e67ba`" without asking what the respelled line hid: (A) Part 1, finding 1.

**The judges and the repairs.**
- judge-review.1, the repair holds the call's error (way a): his to review; (A) its costs, as on his list, name R-1286 alone; the fourth test's masking is a second, unrecorded residue (Part 1, finding 1).
- The review repair's deviation, R-1285 "to close after this commit": (B) the close never ran; R-1285 stands `NEGATIVE-VERIFIED` while F-434 says it is fixed (Part 1, finding 2).
- R-1286 with its test pinning today's message: (D) by `tests-writing.md`.
- judge-gate.1, the count stage's copy (way a): (C) a tool's mechanism, the coordinator's between batches (`coordinator/references/batch.md`, "The workflow": "Between batches, improve the script and the manual"), not his; way (c) alone edits a team file.
- judge-gate.2, a repair that edits what the stages read runs them: (C) the coordinator's manual, by the same sentence.
- judge-gate.3, the step 9 comparand: (B) its line "it changed nothing at this gate, whose first distance run made no table" is false: the first gate and the second both compared against climb batch 10's table, and the landed `gate/summary.txt` says "DISTANCE DOWN 253 -> 0" (Part 1, finding 3).
- The gate repair's two decisions (hunks by exact edits; the tracked comment kept): (D).

**The reserved points.** W.reserved.1 (R-1123's test now passes) and G.reserved.1 (three programs join step 7), each reversible, no model line: landed at their defaults (D).

**Whether the batch raised no question for him.** For the decisions, it held: none reverses a decision of his, and the push was not held. For his list, it did not, for the seventh batch running: seven entries went under "Climb batch 38, listed for his review" (`PLAN.md:805-814`). By my sort two need him: judge-review.1, with finding 1 added, and W.skeptic.5, which reads P-45 anew; W.worker.4 needs him only for an allow rule; L.skeptic.4 and judge-gate.1 to 3 are the coordinator's.

### 4. What the fixes let go, and the open rows

**FACTS.** The record's list "After run 1" (`CLIMB-BATCH-38.md:1181`) named F-408, F-429, F-405, F-26, F-257, F-174, P-45, F-396, F-34, F-285 and F-383; each was rewritten in its rung's commit or by the gather (`record.py set P-45`), and at the landing no FACTS or POSITIONS entry names a closed row as open (a scan for each closed row's `R-N`; only F-436 names R-1138 and R-1149, as fixed defects) (o). P-45 lost its clause "and stops at an extending object's first instance on such a pair in a generic trait (R-779 and R-780)", now "(R-779)" (`git diff --word-diff da7e3d7eb 31a63ffb3 -- explorations/coordinator/POSITIONS.md`) (o): a POSITIONS change he is to be told of. Owed by the record-landing: R-1285's close, so that F-434's "where the check refuses a set, its refusal is reported" agrees with the ledger (Part 1, finding 2); nothing else in FACTS.

**FACTS's size, rung by rung.** 434,541 characters at the base, 444,673 at the landing: **+10,132 (+2.3 %), 331 entries to 335** (o).
- K: +3,770. Added F-434 (2,869, as the repair left it); F-408 +320, F-429 +581.
- W: +2,559. Added F-435 (2,005); F-405 +389, F-174 +368; F-26 −140, F-257 −63.
- G: +1,834. Added F-436 (1,781); F-396 +64; F-34 −11.
- L: +1,968. Added F-437 (1,622); F-383 +223, F-285 +123.
- The commit stage: F-53 −2, F-240 −1.
- So, again, the fixed defects grew FACTS: each rung added an entry that states its fixed behaviour and its limits, and three of eleven rewrites shrank (Part 2, process finding 8).

**The skill.** The landing changed nothing under `.claude/skills/` (o). Two passages describe a fixed defect or a rule the landing changed, both on the record's list: `references/interpreter.md:82` (R-780) and `references/tests-writing.md:45` (R-1160) (Part 3).

**The `XXX` tests.**
- Twelve expected failures promoted, each to a plain name: G's `compiler_tests/XXXNarrowingBridgeTargetParameterName`, `XXXGenericMethodClosureSelfThroughTrait`, `one_library_tests/XXXOneLibraryRunConditionalReduction.test`, `XXXOneLibraryRunOpenRangeSubscript.test`; L's `XXXOneLibraryPureListRangeSubscript`, `parser_tests/XXXWideningCoercionModifier`, `XXXWhereWidensOrCoerces`; W's `tests/XXXGenericTraitFunctionalMethodsNestedWalk`, `XXXGenericMethodBoundsInheritedNoMeetWalk`, `XXXGenericMethodBoundsMeetWalk`, `XXXGenericMethodBoundSameNameWalk`, `XXXGenericFunctionalMethodsExcludingWalk` (o).
- One plain run test that pinned a defect became the refusal's `XXX` test: K's `GenericTieInUnitFirstByPlace` to `GenericTieInUnitAmbiguous` with `XXXGenericTieInUnitAmbiguous.test`, its `assert(f1(Ao) + f12(Ao), 13, ...)` dropped since the program no longer compiles (h).
- New expected failures for open rows: W's `XXXGenericMethodSameBoundsDuplicateWalk` (1268), `XXXGenericTraitMethodsReturnRuleAtLoadWalk` (1269); W's skeptic's `XXXGenericMethodSharedKeyMeetWalk` (1270), `XXXGenericMethodReceiverEqualDomainWalk` (1271), `XXXGenericMethodBoundUnimportedApiWalk` (1272); G's `XXXOneLibraryRunAssertMessage` (1140); G's skeptic's `XXXOverrideBridgeInheritedTarget` (1281); L's `XXXOneLibraryQuickCheckImport` (1233), `compiler_tests/XXXWideningCoercionCompiled` (1255); the repair's `XXXGenericMethodNoMeetTieBesideTypeError` (1286) (h).
- `ledger.py landing-check da7e3d7eb...` prints 'da7e3d7eb..HEAD: no finding' at `bf9a822df` (o); it misses R-1285 (Part 1, finding 2).

**The open rows**, by `ledger.py count` and `heads` on the ledger at each commit (o).
- At the base `da7e3d7eb`: **611** (`NEGATIVE-VERIFIED` 538, `NEGATIVE-BOUNDED` 31, `CONTESTED` 42), beside 130 `POSITIVE-VERIFIED`.
- At the landing `31a63ffb3`: **613** (538, 33, 42), beside 130.
- Closed 18: 780, 1120, 1123, 1133, 1134, 1136, 1137, 1138, 1139, 1142, 1144, 1145, 1149, 1150, 1160, 1167, 1168, 1254. Opened 20: 1267 to 1286, of which 1279 and 1280 `NEGATIVE-BOUNDED`. Net two more. R-1285 is repaired but open; with its close, 612.
- By rung: K closed 5, opened 1 (1267, its skeptic); W closed 5, opened 5 (1268 and 1269 by the worker, 1270 to 1272 by the skeptic); G closed 3, opened 9 (1273 to 1280, and 1281 by the skeptic); L closed 5, opened 1 (1282); the review opened 3 (1283, 1284, 1285); the repair 1 (1286). Rewritten: 579, 918, 444, 779, 1140, 643, 1159, 1255, 1233, 1273, and the re-anchored 1275, 1276, 1280 (RECORD.md, "Rows rewritten"; "The review's corrections") (h).
- The open rows' text: 603,759 characters to 606,717 (+2,958); the whole ledger 968,779 to 979,212 (o).
- Against the record's plan, "run 1 up to 22": 17 of its 22 rows closed, and R-1123 of run 2's; R-579, R-1159 and R-1255 left as halves; R-643 and R-1140 left "where their tests pass", as planned (`CLIMB-BATCH-38.md:1165`) (h).

### 5. The team's tests, the count's table, the distance and step 7

**Each line of the team's tests that a rung rewrote to keep its checked value: none.** No test file that the batch changed exists at `a874948ac` (o). The revival's tests that a rung or a repair respelled, each with its before and after:
- `compiler_tests/DottedMethodMeetBothBodies.fss:15`, `GenericBoundsNoMeet.fss:16`, `XXXGenericPairFreeArgument.fss:15` (rung K's decision 2). Before: `println(C.m(0))`, `println(sort(ListI[\C\]))` beside `println("ran")`, `println(o(Mixed, Box[\ZZ32\]))`. K's after: `println("ran")`, the second line removed, `println("ran")`. The review's repair gave each its line back word for word: `git diff da7e3d7eb 31a63ffb3` on the three prints nothing, and each is keyed 'Invalid overloading of ...' and passes (`REPAIR-review.md`, "Tests") (o, h).
- **`compiler_tests/XXXOverrideReturnTypeNotSubtype.fss:13`** (K's skeptic, `4e874efb3`). Before: `run(): () = println(f(B, 17))`. After: `run(): () = do` / `r: String = f(B, 17)` / `println(r)` / `end`. Its `.test` keys 'the return type of the overriding declaration', which the overloading check reports (`OverloadingChecker.scala:806`) (o, c). Not restored by the repair; finding 1.
- `compiler_tests/GenericTieInUnitFirstByPlace` to `GenericTieInUnitAmbiguous` (K): the run test's assertion dropped with its run (above) (h).
- W's five routed files, each keeping the value it checks (W's REPORT.md, section 9): `tests/NativeHelperFamilyUnsignedWalk.fss:7` and `NativeHelperFamilyZZ32Walk.fss:7`, `f()` to `ignore(f())`; `FlatTowerRungF.fss:6`, `shown(v: Any)` to `shown(v: Object)`; `ExclusionRemainderRungH.fss:102`, the assertion read through a `typecase` at `FilterGenerator` (`:102-106`); `NativeHelperFloatMixedWalk.fss:54`, `:55`, `:57` (base), `flatConcat` at `asFlat(s)` (`:59-62`); and `test_library/BoundSameNameTrait.fsi:9`, `.fss:10`, `fooHere(): Any` to `fooHere(): Foo`; `GenericMethodBoundsInheritedNoMeetWalk.test:1`, the key to walk's words (h).
- L's `tests/NotEquivShorthandWalk.fss:1`, its comment respelled by the gather; the refusal it checks unchanged (h).

**The count's table and the distance.** No row of the count's table is new or risen: the landed `checker-count.txt` equals climb batch 37b's byte for byte (`diff` prints nothing), every api 0, `#total 0`, `#crash none`, `#shadow matches the tracked StaticChecker` (o). The distance's table equals 37b's but for its seconds and load line: `#total 0`, every kind 0, `#crash none`, `#seconds 169` (`FortressLibrary` 107) (o). So no row needs tying to a rung edit. Rung K and rung L each ran both stages once on their final code, equal to the comparand; K's skeptic ran the count stage on the base and the head (the allowed exception); the gate's repair ran both on the repaired tree, 0 and 0 (h). The landed `gate/summary.txt` compares the distance against climb batch 10's table, 'SETTING CHANGED ... DISTANCE DOWN 253 -> 0'; against 37b's, 'DISTANCE SAME 0' (`tmp/gate-batch-38/distance-compare-37b.txt`, as the commit stage reported) (o, h; finding 3).

**Step 7.** 'LISTED 298 PASS 298 FAIL 0 LEAVES 0 GONE 0' and 'CANDIDATES 19 JOINS 7' at the second gate, as at the first (o). The list grew from 295 to 305: G's three by hand (`StrToFloatWalk`, `RangeTupleShiftWalk`, `StridedRange3DShiftWalk`) and the seven joins, all under the one library (`NativeHelperFamilyUnsignedWalk`, `NativeHelperFamilyZZ32Walk`, `NativeHelperFloatMixedWalk`, `NotEquivShorthandWalk`, `SyntaxCheckRefusalAtLoad`, `XXXGenericMethodReceiverEqualDomainWalk`, `XXXGenericMethodSharedKeyMeetWalk`) (o). The filter of 37b's process finding 1 held: `run.sh` reads `--diff-filter=AMR` (`193be9b97`), and W's renamed walk tests were candidates (h). The twelve failing candidates were each routed by the review (RECORD.md, "The review's corrections"): R-1151, R-71, R-1275 to R-1277, R-724 (two), R-1284 (three), R-1212, R-442, R-348, R-1268, R-1269, and none for the two walk refusal tests that the checker refuses in its own words; `GenericMethodBoundsInheritedNoMeetWalk` went from R-1285 to that none after the repair (h). Owed from the record: after run 2, one run on `TypecaseTypeOnlyElementWalk.fss` (R-1258) (`CLIMB-BATCH-38.md:1175`); before run 2, R-1284's fix, since run 2's rung V writes walk tests with helpers in `test_library/` (Part 4) (i).

### 6. The gate, its two repairs, and microGPT

**The first gate, green,** on `da2698c58`'s code (06:53:23 to 07:42:23): `testFast` 2,813 tests in 60 suites, `testSystem` 936, `testSpecData` 130, no failure; 72 of 72 atomic runs; step 7 as above; the count 0 with the shadow matching; the distance 0 (o, the gate's result). The review beside it blocked (section 1).

**The review's repair and the gate after it.** `1a997bf88` (08:29:30) edited `StaticChecker.java`, the first edit of that file since the team's (`git log -- ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java` lists it and `5a68404fd`) (h). Its brief listed tests and `ant testQuick`, not the two stages (`JUDGE-review.md`, step 6). The gate after it, on `1a997bf88` (08:30:51; killed 09:00:38; relaunched 09:02:23 to 09:28:29): every test green (`testFast` 2,816, `testSystem` 936, `testSpecData` 130; 72 of 72; step 7 298 of 298), red only at the count stage, 'SHADOW STALE', since the count runs an instrumented copy of the base's `StaticChecker` ahead of the build (`checker-count/run.sh:31-40`, its checksum at `:68` then); the distance stage stopped at a stale anchor (`add-patch.py:119`) with no table (o, the gate's result; c). So that gate's count of 0 was the base checker's over the repaired Scala (h, `JUDGE-gate.md`, "The cause").

**The gate's judge and repair.** The judge, the run's second ruling and so on Fable (`judgeTier`), ruled a repair of the two tools, no revert (09:28:29 to 09:35:46). The repair (09:35:48 to 09:45:45) refreshed the copy and its checksum, re-anchored four anchors, ran `test_run.py` ('Ran 5 tests ... OK') and both stages on the merged tree: 'DISTANCE SAME   0' in 152 s at a start load of 0.02, and 'COUNT SAME   0, declared none', rc 0, in 99 s, the table byte-equal to 37b's (`REPAIR-gate.md`, "Step 4") (h).

**The second gate, green,** on `2d3e3c6d0` (09:45:45 to 10:39:31): 0 failures in 3,882 tests in 65 suites, against climb batch 37b's 3,834 (o, `gate/summary.txt`). `CompilerJUTest` 1,890 to 1,917, `ParserJUTest` 188 to 191, `OneLibraryJUTest` 68 to 75, the system shards 925 to 936 (227, 237, 229, 243); `OtherCompilerJUTest` 263, `LibraryJUTest` 86, `SpecDataJUTest` 130 unchanged (o). `gate_compare` printed nothing. `testFast` 13 min 27 s, `testSystem` 6 min 36 s, `testSpecData` 1 min 0 s (o). The count stage about 109 s alone, 10:36:15 to 10:38:04 (the commit stage's reading, F-240); the distance stage 169 s at a start load of 0.70 (o). It ran every step afresh on code that the gate before it had run, its only new input the two stages' tools (Part 2, process finding 3).

**microGPT's walk check** at the commit stage: 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' for both programs (59 s and 51 s) (o). **The demos** ran once at the gather, 52 of 52 to their end; **the specification** built once, 731 pages, no warning counted (h, RECORD.md).

### 7. Misses, the briefing, re-measuring, and rungs of four to seven rows

**Misses** are listed by kind in Part 2: 10 found inside the batch (1523 to 1532), 9 by this review (1533 to 1541).

**The expected-failure rule, rung by rung** (`ef36.py`; call ids are the last six characters) (o).
- K: `SEteT1` (02:28:48), eight `Expected failure:` lines before `junit.sh base`, 'Tests run: 10,  Failures: 5'; first edit 02:30:40, first build 02:31:05.
- W: `EjqA64` (03:32:14) and the three after it, each echoed before its harness run, 'FAILURES!!!', before the rung's first edit.
- G: `Jx2foQ` (02:25:03), 'Tests run: 6,  Failures: 2', and `bweh8P` (02:25:25), each echoed before.
- L: `VsgQ3T` (03:47:45), echoed before; first edit 03:48:16.
- The review's repair echoed its five tests' failure on the merged tree before its edit (07:59:23, 'Tests run: 5,  Failures: 5'); the skeptics of K and G echoed before their own tests. **Four of four held,** the eighth batch running.

**The briefing's use.**
- **10 of 10 briefed launches read their briefing; none in its first turn** (each first turn loaded the skill) (o, `brief2.py`, `brief3.py`). The briefed launches are the four workers, the four skeptics and the two launches of the review's repair. The gate's repair had a briefing only for rungs its ruling named, and its ruling named none (`REPAIR-gate.md`, "The record's slices"): not due. The disk check, the gather, the review, the gates, the judges and the commit stage have none by design.
- When, by call and seconds after the start: skeptic L at call 10, 21 s; repair (first) at 13, 34 s; skeptic W at 14, 31 s; skeptic K at 15, 38 s; rung W at 16, 28 s; rung K at 16, 39 s; rung G at 17, 38 s; rung L at 20, 47 s; skeptic G at 11, 58 s; repair (second) at 22, 84 s (o).
- **Its cost: about 173K, 2.7 % of the run's writes,** against climb batch 37b's 129K, 4.1 % (o, estimated by characters read).

**Re-measuring: a build, a suite or a measurement on a code state that another stage ran.** Three, by `runs3.py` and the transcripts (o).
- **The second gate ran the whole gate again on `1a997bf88`'s code,** which the gate before it had run green but for the two stages: `git diff --name-only 1a997bf88 2d3e3c6d0` lists only the two judges' and repair's records, `PLAN.md` and the three tool files (o). It moved the earlier logs aside and "ran every step fresh" (its result): `compileAll`, `testFast`, `testSystem`, `testSpecData`, the 72 atomic runs and step 7 again, 54 minutes and 142K; and both stages again, which the repair had run on the same code with the same tools. Only the two stages were owed (process finding 3).
- The review's repair, first launch, ran `ant compileAll` (07:58:48) on the merged code, which the gate had built at 06:53 with its caches kept, before its first edit (o): a build of a built state.
- Allowed by the brief: the relaunched repair ran `ant testQuick` again whole, since the killed run's log was not whole; the relaunched gate reused steps 1 to 6 and ran step 7 again, killed partway (o).
- None else: each rung ran each suite once on each code state; the gather built once; K's skeptic's count runs are the exception the manual allows (o).

**Did rungs of four to seven medium rows work? Yes, at about the record's price a row; the batch's overrun came after the rungs.** Worker with skeptic, per row of the rung's section (o, `agents.py`):
- K 939K and 137.0 agent-minutes, 6 rows: 157K and 22.8 a row.
- W 866K and 84.4, 4 rows (and R-1123): 217K and 21.1 a row.
- G 915K and 97.3, 5 rows (and four programs traced): 183K and 19.5 a row.
- L 800K and 101.5, 7 rows: 114K and 14.5 a row.
- **The four: 3.52M and 420 agent-minutes for 22 rows, 160K and 19.1 agent-minutes a row, against the record's 150K and 18** (`CLIMB-BATCH-38.md:630`); a row every 10.1 minutes of the rung stage's clock (02:22:33 to 06:04:28, 3 h 42 min, against its 3 h 10 min). Per row closed (18): 196K and 23.3 agent-minutes.
- The whole run: 353K a row closed, against 37b's 121K; the merged-tree rounds and the restarts are 1.54M of it (section 8).

### 8. The cost in three spans

Each span is `spend.py` from its start less `spend.py` from its end, over the same 105 folders the brief names: the coordinating session's subagent folder under `fe616d40` and its 101 workflow folders, the subagent folder under `a0569475` and its one workflow folder, and the project folder for headless sessions (`dirs.txt` in the scratch folder) (o). `spend.py` was run with `CLAUDE_CODE_SESSION_ID` set to `a0569475`, the coordinator's session id during the run, so that it leaves out the coordinator's own transcripts under both ids, as its header says; three other ids the coordinator held after a `/clear` in span 1 (`0271871b`, `a9188bda`, `f570dc96`) sit in the project folder and so count among its headless sessions, 0.72M. The coordinator's own writes are counted apart, by its messages' times across its five transcripts (`coordw38.py`). A transcript counts in the span where it last changed; this review's transcript changed after every bound and cancels. `spend.py` printed, from each bound in order: 109.04M (575 files), 13.74M (51), 6.68M (22), 0.47M (2) (o).

- **Span 1, climb batch 37b's landing work and the days after it, 2026-11-30 08:22:17 to 2026-12-05 22:44:20: 95.30M over 524 transcripts; the coordinator's own 8.24M over 1,879 messages.** It holds, by the transcripts' times and labels, the commits and the boot note's history (`git log -- explorations/coordinator/BOOT.md` over the span) (o, h):
  - **37b's landing proper: 2.19M.** Its commit agent's tail, 0.11M (last changed 08:23:16); its post-batch review, 0.53M; its record-landing's record part (`wf_d067de19`, 09:36 to 09:51), 0.73M, whose skill update dropped out ('Held list and boot note: how the landing workflow lost its skill update', 09:30); and its late skill-and-page part on 2026-12-05 (`wf_37e67b9a`, 22:25 to 22:43), 0.83M. Outside the brief's folders, its two headless writers in `-home-user-fortress-landing-37b`, 0.37M.
  - **The late landings of 36b and 37 (`wf_a7355a8a`, `wf_a738eee8`, 2026-12-05 19:47 to 22:24): 5.12M,** run at his word that the record catch up first (boot note, 15:41).
  - **The consolidation of the record, the night of 2026-12-04 and its round 2 that day: 73.25M** (assess, check, cold-read, reader and grader workflows by area; 'Night of 2026-12-04: the first launches', 00:00; 'Round 2 launched at the curator's go', 13:43), with 1.58M more outside the brief's folders.
  - **2026-11-30 after the review: 8.99M:** his experiment with Fable without the skills and the comparisons with a clean design (boot notes 10:51 to 11:26; 'Compare present system to clean design' 1.93M), R-932's removal, scouts and archaeology.
  - **2026-12-01 and 02: 0.96M** in the brief's folders; the night's row-citation rewrite (`7fb5e256d`) and the PLAN and queue splits ran under another `/clear` id, whose folders hold 13.23M outside the brief's.
  - **2026-12-05's day: 3.23M,** climb batch 38's planning (0.97M) and its Fable check (0.38M, headless), the pages and the boot change; and its evening, 0.84M (the export rule's probe, a headless writer).
  - The coordinator's three `/clear` transcripts, 0.72M (above).
  - So the landing of 37b itself is 2.2M of the 95.3M; 73M is the consolidation. Against 37b's span 1, climb batch 37's landing, 2.17M.
- **Span 2, the preparation, 2026-12-05 22:44:20 to the launch at 2026-12-07 02:22:33.705: 7.06M over 29 transcripts; the coordinator's own 1.98M over 330 messages.** Climb batch 38's own preparation: the record's second check (0.44M), item 616's evidence, archaeology, Fable review, probes and dispatch way, which set P-182 and rung D of run 3 (1.47M), and the amendment of rung D (0.49M): 2.40M. Beside it, the record's and the skill's upkeep: the orientation's consolidation (`wf_538b6118`, 2.32M) with its install's cold read, the changes page at version 7 and a headless writer (0.96M); the skills' residue of the FACTS consolidation (0.91M); the held list's audit (0.29M); and the late landing's revival page tail (0.18M). Outside the brief's folders, two headless skill writers, 0.27M. Against 37b's span 2, 0.17M.
- **Span 3, the run, 02:22:33.705 to `31a63ffb3` at 10:41:12: 6.21M over 20 transcripts; the coordinator's own 85K over 70 messages** (55K to the first restart, 30K after) (o).
  - The batch alone: every transcript of the span is the run's; its commit agent, 130K, last changed at 10:43:03 and counts after the span. With it the run wrote **6.35M** (`batch-measures.py`: 5.18M in `a0569475`'s folder, 1.17M in `fe616d40`'s).
  - **What the two VM restarts cost: 0.41M killed,** 6.5 % of the run: the review's repair's first launch, 274K (07:56:40 to 08:11:30), and the gate after the review's first launch, 141K (08:30:51 to 09:00:38). **The resumes spent 0.36M** (270K and 92K) to verify what was left and finish; the work done again was the repair's `testQuick` (8 min 47 s) and part of step 7 (about 21 minutes), and the clock lost 4.5 minutes between kill and relaunch (o).

So climb batch 37b's landing cost 2.2M, inside a span of 95.3M that the consolidation filled; the preparation 7.06M, of which 2.40M for this batch; and the run 6.21M in the span, 6.35M with its commit agent.

**By role, the whole run** (writes, then share; `batch-measures.py`) (o): rung workers (4) 2.00M, 31.5 %, K 562K, W 501K, G 489K, L 449K; skeptics (4) 1.52M, 23.9 %, G 426K, K 377K, W 365K, L 351K; repairs on the merged tree (3 launches) 0.76M, 11.9 %; gates (4 launches) 0.52M, 8.2 %; gather 485K, 7.6 %; review 457K, 7.2 %; judges (2) 410K, 6.5 %; commit 130K, 2.0 %; disk 66K, 1.0 %. Every agent ran on Opus but the gate's judge, on Fable.

**Against the record:** "Run 1: about 4.2 million tokens written, 5.0 million with the reserve. The range is 3.3 to 5.6 million. About 5 hours 15 minutes, 6 hours with the reserve." (`CLIMB-BATCH-38.md:624`) (h). **6.35M: 51 % over the estimate, 27 % over it with the reserve, 13 % over the range's top; 8 h 20 min (02:22:33 to the commit stage's last record, 10:43:03), 39 % over 6 hours,** where the record's own doubt said a run "is as likely 7 hours as 5" (`:630`). By part (o): the four rungs with their skeptics 3.52M against "about 3.2 million" (+10 %); the fixed roles 1.28M against "about 1.0 million" (+28 %: gather 485K and review 457K, against 37b's 366K and 277K); the reserve's work 1.54M against "0.8 million and 45 minutes: one ruling on a rung with its repair, and a second gate" (+93 %): two rulings, two repairs, two more gates and the restarts' 0.41M, from 07:46:08 to 10:39:31, 2 h 53 min. Without the restarts the run is 5.93M, 19 % over the estimate with its reserve; had the review's repair run the two stages (judge-gate.2), the gate's judge, repair and second gate, 0.53M and 71 minutes, would not have run (i).

### 9. Events

**Two VM restarts killed one agent each; the disk was not rolled back.** The first, at 08:11:30, ended both the coordinator's transcript under `a0569475` and the review's repair's first launch at 08:11:30 (their last records) (o); the journal in `fe616d40`'s folder holds 'restoring' and 'restored', and the repair's key started again at 08:14:14, which read its predecessor's transcript and logs and ran nothing again whose log was whole (`REPAIR-review.md`, head) (o, h). The second, at 09:00:38 (`uptime -s`: 2026-12-07 09:00:46), killed the gate after the review in step 7; its key started again at 09:02:23 and reused steps 1 to 6 (o). The run's log holds one resume line, 'Resume: 14 of the journal's 14 saved results served from cache', the second's (o). Commits before each restart stayed (`2e75625e5` at 07:56:07, `1a997bf88` at 08:29:30) (o).

**No commit other than the batch's fell between the gather's start and the batch's push.** The gather started at 06:04:28 from `3d80a92bb` (02:18:52), its first commit `9dac09d54` at 06:10:28; `main`'s reflog from then to the push holds only the batch's twelve commits, no amend; `origin/main` moved from `3d80a92bb` to `31a63ffb3` by the commit stage's push at 10:41:41, with the two other refs; the next commit, the boot note `bf9a822df`, came at 10:44:59 (o).

**The permission check refused five calls, all 'Destructive or Unwanted Actions'** (o): W's worker's harness run on the base build (03:45:53), W.worker.4's; and four reads: W's worker's `sed -n 96,209p REPORT.md` of its own report (04:20:06), W's skeptic's `tail` of that report (04:53:44) and its `jq` of the worker's transcript (04:56:13), and the gather's `sed` of four lines of it with a `grep` of the manual (06:12:52). The four reads were refusals of plain reads of one file that quotes the refused command (i); each agent went on and finished.

**No agent received text from outside its brief:** no '<agent-message', 'Another Claude session' or 'sent a message while you were working' stands in any of the 21 transcripts (o). No foreground call ran past 250 s (`longcalls.py`) (o). Rung L used the shared task list (`TaskCreate`, `TaskUpdate`), so the sweep of step 1 is due (o).

## Part 1. Conformance

No departure from a decision of the curator's landed. P-181's rule holds on the compiled path: every tie that no rule decides among a unit's own declarations is a static error. One departure from a record default, fork K1's "the error reported ... that rule's refusal", landed in the merged tree, was caught by the review and repaired in its main shape; a second shape of it stays, unrecorded (finding 1). **One finding bears on an entry he is to decide, judge-review.1; none changes a decision he has made.**

**Finding 1, the one that bears on judge-review.1: a fourth revival test was fitted to the code, and the masking it hides has no row.** Rung K's skeptic's fix `c397e67ba` made a tie at excluding types 'Ambiguous call', by P-181. In `compiler_tests/XXXOverrideReturnTypeNotSubtype.fss`, object `B`'s `override f(self, other: Number): ZZ32` beside trait `A`'s `f(self, other: ZZ32): String` is a set that the overloading check refuses, 'the return type of the overriding declaration ... should be a subtype of the' (`OverloadingChecker.scala:806`). Its call `f(B, 17)` is a tie that P-60's clause types by the intersection `String & ZZ32`, a type with no value; `println` of it is then 'Ambiguous call to function println ... BottomType', a type-check error that stops the checker before the overloading check, so the set's refusal is not reported (K's SKEPTIC.md, "The fixes": 'Tests run: 1904, Failures: 1' on `1832b87e2`) (h). The skeptic respelled the line to `r: String = f(B, 17)` and `println(r)` (`4e874efb3`), the move that the judge ruled wrong for rung K's decision 2, "fitted the tests to the code" (`JUDGE-review.md`, "Rung K was wrong"). The review passed it as a part of the fix; the judge's ruling and the repair named only decision 2's three tests (h). The repair holds only a tie among the unit's own declarations (`Functionals.scala:1291`), and `println`'s declarations are the library's, so `StaticChecker` still adds that error and returns before the overloading check (`StaticChecker.java:257-261`, `:282-287`) (c). So, read in the code and from the skeptic's run, not run here: the program as first written still reports `println`'s ambiguity in place of the override's refusal. R-1286 does not hold it: its other error is unrelated to the tie, and the repair's report reads of it "so the tie's error masks nothing there" (`REPAIR-review.md`, "The points that hold the push"); here the other error comes from the tie's own type (h, i). It is the masking that R-1285 recorded, reached one call further.

Options, for this finding only:
1. **Keep way (a) as landed, and record this shape.** A row (or R-1286 widened) for a refused set whose tie's empty intersection type makes a later call ambiguous and so hides the refusal; the test's first line back as an `XXX` test that pins today's message, as R-1286's does; added to judge-review.1's costs on his list. Cheapest and reversible; K1's "that rule's refusal" stays unmet in this shape and in R-1286's.
2. **Way (c) for both residues:** run the overloading check also after the type check's errors and report both. It meets "that rule's refusal" in every shape, but reports 'Ambiguous call' beside a refused set, against K1's letter, and changes the team's stage order further than (a) did.
3. **Widen the hold:** hold also an error at a call whose argument type is the empty intersection that a refused set's tie produced. Narrow, but the hold then reads across calls, which is the judge's reason against a predicate (way b).
Default: 1, now; and his choice between (a) and (c) on judge-review.1 made with both residues in view.

### Findings for the record, with no decision of his changed

2. **R-1285 was repaired and not closed.** The repair rewrote it to its compiled reproducer "to close after this commit" (`REPAIR-review.md`, "Deviations", 1); no stage closed it, and it stands `NEGATIVE-VERIFIED` at the landing (`explorations/fortress-gap-ledger.md:663`), while F-434 says the check's refusal is reported where it refuses a set (o). `ledger.py landing-check` printed 'no finding': the repair's commit message names no fix in the check's form (o). Owed: `ledger.py close 1285 --commit 1a997bf88 --test XXXGenericMethodBoundsInheritedNoMeetCompiled`.
3. **The landed summary compares the distance against climb batch 10's table.** Both green gates' step 9 picked `compile-ladder/climb-batch-10/gate/distance.txt` (`#total 253`, "setting any"), since `7fb5e256d` touched every landed table and `git log` lists that commit's files alphabetically; so `gate/summary.txt` reads 'distance SETTING CHANGED ... DISTANCE DOWN 253 -> 0' (o). Against 37b's table it is 'DISTANCE SAME 0' (the commit stage's report; `tmp/gate-batch-38/distance-compare-37b.txt`) (h). judge-gate.3's "it changed nothing at this gate" (`PLAN.md:814`) is false. The count stage's command picks the right table (`REPAIR-gate.md`, "For the curator") (h). Owed: the workflow's step 9 command (`coordinator/climb-batch-workflow.js:1315`) reads added files only, as `last_landed_summary` does since `72bb0f818`; and a line in RECORD.md that the summary's distance lines compare against batch 10's table.
4. **The gather missed two PLAN lines that name a closed row.** It listed `PLAN.md:61`, `:62`, `:63`, `:9`, `:77`, `:13`, `:60`, `:795` and answer 70 at `:149`; `:301` and `:305` name R-780 among open rows too (o). Part 4 routes them.
5. **W.skeptic.5's entry says "No default on record"; the record gives one.** P-45: "Walk and the checker must accept the same pairs" (`POSITIONS.md:44`); the checker accepts `Om`'s `m[\T extends Number, V\](x: T)` beside `Tm`'s `m[\T extends Number\](x: T)`, and walk, which refused it before, now loads it (W's SKEPTIC.md, table and "The failure-mode question"). F-75 marks the equal-count scope of the positional rule as a rung's choice he has not decided, and the revision box of `advanced/overloading.tex:644-652` (the revival's, `576b4c287c`, 2026-09-30) calls it "one restriction that is not a rule of the language" (o, h). Default: as landed, both paths accept; R-1271 holds the call's different answers. The question stays his, since it reads P-45's "survives" anew.
6. **Run 1 fixed run 2's R-1123,** so rung V's step 2 and its Appendix I clause (`CLIMB-BATCH-38.md:879`, `:890`) name a closed row (h; Part 4).
7. **The skeptics' work was right:** five defects of the change fixed before landing (K's `tieType`; G's two sibling bridges; L's constraint without `widens`, `Condition`'s `reverse`, `PureList`'s `map` and `ivmap`); two changes no test reached given tests (K's Meet face, G's pass on the prelude); seven rows filed with their programs (1267, 1270 to 1272, 1281, and the worker-filed others checked); one cause corrected (R-1140 to R-1170). One step was wrong: K's skeptic's respelled line (finding 1) (h).

### Corrections owed in the record

- **POSITIONS:** P-45's changed clause, told to him as a POSITIONS change.
- **FACTS:** none false; F-434 agrees once R-1285 closes.
- **The ledger:** R-1285 closed (finding 2); a row for finding 1, or R-1286 widened, with its test.
- **The batch folder:** RECORD.md, a line on the summary's distance comparand (finding 3).
- **PLAN and the queue:** findings 4 to 6 and Part 4; his list rewritten by my sort (section 3).

## Part 2. Did the practice hold

### The practice's measures, the last five runs

(B36 run 1; B36 run 2; B37 run 1; B37 run 2; B38 run 1.) The figures before B38 are `reviews/batch-37b-review.md`'s, Part 2 (h); B38's are this review's (o).
- Written: 5.35M; 2.62M; 3.00M; 3.14M; 6.35M.
- The tier: Opus each; B38 Opus, its second ruling on Fable.
- Launches lost to restarts or the disk: 0; 0; 0; 2 killed by a process stop, relaunched; 2 killed by VM restarts, resumed.
- Per landed rung: 1.34M; 0.66M; 0.75M; 0.79M; 1.59M.
- Rows closed against rows opened: 14 against 8; 6 against 3; 26 against 6; 26 against 7; 18 against 20.
- Written per row closed: 0.38M; 0.44M; 0.12M; 0.12M; 0.35M.
- First calls: 0.87M, 9 cold; 0.68M, 7 cold; 0.72M, 7 cold; 0.85M, 8 cold; 1.25M, 13 cold.
- Cache refills: 0; 1, 144K; 0; 0; 0.
- Refusal cycles: 0; 0; 0; 1 rung (N), 91K; 0.
- Rulings and repairs on the merged tree: 0.36M, no second gate; 0; 0; 0; 1.54M, two rulings, two repairs, two more gates.
- Skeptic fix commits (defects of the change): 15 (1); 7 (1); 10 (2); 6 (2); 14 (5).
- Distance: 0 each time.
- Count stage at the gate: about 66 s; about 140 s, beside step 7; about 105 s, alone; about 110 s, alone; about 109 s, alone.
- Distance stage at the gate: 117 s; 188 s; 196 s; 199 s; 169 s.
- Skill's load: about 15 %; about 18 %; about 18 %; about 18 %; about 15 % (`skill.py`, about 926K; `revival-changes.md` read by 16 of 21 launches).
- Briefing, estimated: 2.2 %; 2.1 %; 3.1 %; 4.1 %; 2.7 %.
- The statement of the expected failure in the call that first runs a test: 4 of 4 each time.
- microGPT quick pair: 7 of 7 both, each time.

### Process findings

Numbered for the coordinator, who improves the batch script and the practice from them between batches.

1. **A respelled test line is checked as a fix, not as a possible mask.** The review checked `4e874efb3` as "a part of `c397e67ba`" and the judge's ruling restored only decision 2's three tests (finding 1). Proposed (mine): wherever a rung, a skeptic or a repair removes a call from a test or changes a test's pinned message to keep its key, the review asks what the removed form reports now and whether a rule of the record asks for another error; the judge's repair lists every such line of the batch, not only the worker's.
2. **A repair on the merged tree that edited what the two stages read did not run them** (judge-gate.2): one more ruling, repair and gate, 0.53M and 71 minutes. Proposed (the judge's, which I support): a judge's instructions for a repair of the checker's Java or Scala name the two stages and the count stage's copy of `StaticChecker.java`; the script can check a repair's changed paths against the count stage's copied files (`checker-count/shadow-src/`) and the distance stage's anchored ones.
3. **The second gate measured unchanged code again.** The gate's repair changed only the two stages' tools and ran both stages; the script's rerun test, 'gate line(s) no passing run of the repair answers', read the red line as unanswered and ran the whole gate, 54 minutes and 142K (o, `repairGateRerun`). Proposed (mine): when a gate's repair changes no path under `ProjectFortress/`, `Library/` or `build.xml`, the gate reruns only the stages whose tools it changed, or takes the repair's own runs of them, as `batch.md` asks ("No stage runs a build, a suite or a measurement again on a code state that another stage ran").
4. **The step 9 comparand picks climb batch 10's distance table** (finding 3), in two gates of this run. Proposed: as finding 3, before run 2's launch.
5. **A row that a repair fixed was left open,** since `ledger.py close` takes a commit already in `HEAD` and the repair makes one commit (finding 2), as climb batch 35's gate repair left R-1100's. Proposed (mine): the commit stage runs each close that a repair's report lists under "Deviations" as owed after its commit, or the landing check reads "to close after this commit" in a repair's record.
6. **His list took entries that the record settles, for the seventh batch running:** judge-gate.1 to 3 and L.skeptic.4 are the coordinator's (`coordinator/references/batch.md`, "The workflow"), and W.worker.4's default is the brief's rule. Proposed (mine, as before): an item that a decision or the coordinator's own skill settles is not filed under "listed for his review"; its line names what settles it.
7. **The gather's PLAN scan was narrower than the batch's reach,** again (37b's process finding 3; finding 4 here). Proposed (as before): the gather greps `PLAN.md` and `review-queue.md` for each closed row's number and lists every hit.
8. **Fixed defects still grow FACTS:** +10,132 characters while 18 rows closed, each rung adding an entry (37b's process finding 4, not adopted).
9. **The permission check refused plain reads of one report** (section 9). No proposal for the check; a report that quotes a refused command can name it by its description instead of its text (i).
10. **The estimate's reserve priced one ruling and one gate;** this run needed two of each, and two VM restarts cost 0.41M. Proposed (mine): price a run's reserve at the last five runs' merged-tree rounds, and the restarts apart.
11. **Of climb batch 37b's process findings:** 1 held (`--diff-filter=AMR`, `193be9b97`); 2 held in part (K's revival change names the team's 2012 comment; no rung's REPORT.md has a blame step); 3 did not (finding 4); 4 did not (finding 8 above); 5 did not (6 above); 6 held (both of the repair's launches read their briefing).

### Misses, by kind

Numbered on from `batch-37b-review.md`'s 1522.

Found inside the batch:
- **The record's words wrong or short, caught by a rung:** 1523, fork W1's "when the trait or object is loaded" and "each key's symbolic instance reads the bound in the environment that declares it", neither built within the section (R-1269, R-1272); fork K1's "take that clause out", which needed the override clause; R-1140's stated cause (to R-1170's); R-1273's cause (corrected by the review).
- **Defects of a change, caught before landing:** 1524, K's `tieType` at excluding types (`c397e67ba`), G's two sibling bridges (`9734b39b9`), L's constraint without `widens` (`a6d3751f6`) and two sibling api members (`0dba8f6ab`, `d944dbb42`); and K's masking of a refused set (R-1285, the review).
- **A change that no test reached, caught:** 1525, K's Meet face of the on-demand check (`fe0654f24`); G's object pass on the prelude (`4b518c710`).
- **Defects of the tree found and filed, not the batch's:** 1526, R-1267, R-1268 to R-1272, R-1273 to R-1281, R-1282, R-1283, R-1284, R-1286.
- **Rows not small:** 1527, R-579, R-1159's `l[#]`, R-1255's code generator.
- **A later run's row fixed by this run:** 1528, R-1123 (W.reserved.1).
- **Tests fitted to the code:** 1529, rung K's decision 2 (the review; the judge reversed it).
- **A repair that left out the stages:** 1530 (the gate; judge-gate.2).
- **A tool's stale copy of a team file:** 1531, the count stage's `StaticChecker` (the gate).
- **An entry on his list that the record settles:** 1532, gather.1 (the review took it out).

Found by this review:
- 1533, a fourth revival test fitted to the code, not restored, and its masking unrecorded (finding 1);
- 1534, R-1285 repaired and left open, against F-434 (finding 2);
- 1535, the landed summary's distance comparand, and judge-gate.3's "changed nothing" (finding 3);
- 1536, the second gate's re-measuring of unchanged code (process finding 3);
- 1537, two PLAN lines naming R-780 unlisted (finding 4);
- 1538, W.skeptic.5's entry without the default that P-45 gives (finding 5);
- 1539, R-1267 routed after run 3, though run 2's rung V builds walk's imported overload set (Part 4);
- 1540, five entries on his list that the record settles (process finding 6);
- 1541, FACTS grew by 10,132 characters while 18 rows closed (process finding 8).

**Against the earlier notes.** 10 misses were found inside the batch, against 37b's 10. No departure from a decision of his landed; one finding goes to him as an addition to judge-review.1.

## Part 3. For the skill writer

The sentences of `fortress-repo` that the landing makes false or needless, read on `main` at `bf9a822df`; the batch changed no file under `.claude/skills/` (o). The proposed wording is mine; the writer keeps the skill's form. The revival changes are in `compile-ladder/climb-batch-38/RECORD.md`, "Revival changes, for the skill writer": K's three, L's three, W's and G's "none".

**On the record's list (`CLIMB-BATCH-38.md:1191`), checked at their lines:**
1. `references/interpreter.md:82`: "At load, it does not check two functional methods of a generic trait or object on their declared domains. It compares them at each call, on the instance that the call makes. So where the two declared domains lie one inside the other, a valid pair stops the run when the program first makes the extending object at its static arguments, as `H[\ZZ32\]()` for `object H[\S\]() extends Holds[\S\]`: 'at least one pair of parameters must have excluding types' (ledger R-780)." False: the pair is read on its declared domains where the object's constructor is made, and the valid pair runs (F-435, F-405). Rewritten to the departure that stays: a generic trait's pair is checked only where an extending object is made, at a generic object's first instance, and never where none is (R-1269); with F-435's limits (R-1268, R-1270, R-1271) if the list of departures names them.
2. `references/tests-writing.md:45`: "A failure while the top-level variables are initialised, or a static error of a phase after the parse and before the run, such as the disambiguator's, counts as a refusal." False since R-1160: the parse's refusal, its syntax check's among it, counts too (F-383). Rewritten: "or a static error of the parse or of a later phase before the run".

**On no list:**
3. `references/worktrees.md:66-68`, "To run interpreter tests on the old code, run the base build's `harness-one.sh` with `FORTRESS_HOME` set to the base build": contradicted by the batch's brief ("Nobody builds, compiles or runs anything else in it") and refused by the permission check (W.worker.4). No FACTS change makes it false, so it is the coordinator's skill writer's, not the record-landing's: the old code's tests run through `old-fortress.sh`, as K's skeptic ran `old-fortress.sh ... junit` (h).
4. `references/sources.md:1660` and `:1670` describe R-1136 as "a tie kept by place, for which the skill gives no rule": stale with R-1136 closed; for the writer's upkeep only.

**New traps and rules, which by the rule since `403a0e60cb` go to the coordinator, not the skill:** a component's own `opr`, function or `assert` at a library declaration's exact parameter types no longer compiles, 'There are multiple declarations of' (F-434); two on-demand imports of one signature are refused (F-434), which K's REPORT.md proposes for `compiler.md:186`'s "Imports" bullet; a widening coercion's front-end test is a `typecheck` test (F-437); the walk rows R-1267 to R-1272; the compiled rows R-1273 to R-1286; `checker_compare` lives only in the gate's prompt (`REPAIR-gate.md`, "Rules for the skills").

**Sentences that hold, met by the batch:** `references/tests-writing.md`'s order (section 7) and its rule for a compiled refusal's `XXX`-named `.test` (F-383), which every rung kept; `revival-changes.md:30`, R-918's silent defect, still true, since the checker judges the library by No Duplicates only.

## Part 4. Routing

The routing check of the manual's "After the landing: the coordinator's routing", step by step (`coordinator/climb-batch-workflow.md:298-313`). Each new row and item was checked against POSITIONS and INDEX first: no POSITIONS entry and no INDEX line names R-1267 to R-1286 (o, a grep of each).

**Step 1, each decision named in one line:** section 3. **Step 1a, the base build of the landed tree:** owed before run 2, at run 1's landing commit, after `/home/user/fortress-base38` is removed; 10.25 GiB are free (`df -P /home/user`, 10,751,216 blocks available), so four rungs' 10 GiB need that removal (o, i).

**Step 2, every open row and item filed.**

*Items for him, `PLAN.md:805-814`, "Climb batch 38, listed for his review".*
- judge-review.1: stays, with finding 1 added to its costs and its options (Part 1).
- W.skeptic.5: stays, a question that reads P-45 anew, with the default that P-45 gives (finding 5).
- W.worker.4 and W.skeptic.4: settled by the brief's rule, as its default says; stays only as the ask for an allow rule, his alone; `worktrees.md:66-68` to the coordinator's skill writer (Part 3).
- L.skeptic.4: settled, the coordinator's record call, no row; leaves his list.
- judge-gate.1 and judge-gate.2: the coordinator's tools and manual; leave his list, each with what settles it; way (a) stands, and judge-gate.2's rule goes into the judge's brief.
- judge-gate.3: the coordinator's tool, its line corrected (finding 3); the fix is a step before run 2.

*Rows and items that run 2 or run 3 must now take, or whose text run 1 changed.* The record's paragraph "For run 2" names O's `OverloadingChecker.scala`, T's `Functionals.scala`, V's `OverloadedFunction.java` and `Constructor.java`, M's `CodeGen.java` and Appendix I's lines (`CLIMB-BATCH-38.md:1141`) (h). Run 1 also edited, beyond that list: `Functionals.scala` again and `STypeChecker.scala`, `ErrorLog.scala` and `compiler/StaticChecker.java` (the review's repair), which T's and O's checker work runs through; `GenericMethod.java` (W), which V's step 3 names (`GenericMethod.finishInitializing`); `Library/FortressLibrary.fsi` (L, two lines in `Condition`, moving later lines by two), which run 3's D names; and the count stage's copy of `StaticChecker.java`, which any rung that edits that file must refresh (o).
- **Rung V (run 2):** R-1123 is closed and its test promoted, so V's step 2 and its clause at `:890` go, and its briefing key `ledger:1123` (`:240`) and F-405's reason (`:249`) change (h). **R-1267 belongs with V:** walk loads two on-demand imports that break the Meet Rule, the sibling of V's R-1147 (two imports of one signature) in the code V's fork V1 changes, "a unit's overload set at load holds its imported declarations of the name"; so V runs R-1267's test once after R-1147's fix, as fork X2 does for its sibling pairs, with review-routed.1's walk test (`tests/XXXOnDemandImportsMeetWalk.fss`), in place of "the walk rung of the first batch after the three runs" (`PLAN.md:64`) (i).
- **Rung T (run 2):** `Functionals.scala`'s resolution head, `tieType`, `decide`, `callType` and the held tie (K and the repair) and `STypeChecker.scala`'s `hold` are new under T's section's citations of `0920e46a3b`; T's refusal tests key type errors, which R-1286 and finding 1 make interact with an overloading refusal in the same program (i). Finding 1's row, if filed as option 1, sits in T's file.
- **Rung O (run 2):** `OverloadingChecker.scala` gained `implicitLibrary`, `checkDuplicatesBesideLibrary` and the on-demand loop (`:278-302`, `:403-427`); R-918 is rewritten with a note there (h).
- **Rung M (run 2):** `CodeGen.java`'s bridges (`generateForwardingFor`'s target instance, `narrowingBridges`, the generic method's body) are G's; R-1281, the override bridge through a supertrait other than the first (`CodeGen.java:1243-1258`), is in M's area of an object's methods; and step 7's two candidates that fail for R-724, `GenericFunctionalMethodsExcludingWalk` and `GenericTraitFunctionalMethodsNestedWalk` (RECORD.md, "The review's corrections"), become M's test of R-724 on the compiled path (i).
- **Rung D (run 3):** `Library/FortressLibrary.fsi` and `CodeGen.java` as above; F-434's limit names D's R-1143 (h).
- **Rung E (run 3):** Appendix I's entry "Overloading with static parameters" now names rows 1268 to 1271 (`changes.tex:3161-3169`, `:3196-3201`); E's R-1248 reads a generic function's key, beside W's `Constructor.genericKey` change and R-1268's cause there (h, i).
- **R-1285:** closed before run 2 (finding 2).
- **R-1284:** the coordinator's tool, `explorations/coordinator/tools/suite-compiled/run.sh` with its `run-subset.sh`, before run 2, since V writes walk tests whose apis are in `test_library/` (`CLIMB-BATCH-38.md`, V's steps 4 and 5) and step 7 would fail them as it failed W's three (i).

*Open rows with a home that a list must give, for the batch after the three runs.* The gather filed R-918, R-579, R-1269, R-1272 with R-762, R-1275, R-1255's half and R-1159's half on climb batch 37b's line, and the review R-1267 and R-1283 (`PLAN.md:64`) (h). Without a home: R-1268, R-1270 and R-1271, walk's generic methods, with R-1269 and R-1272 as one walk rung; R-1273, List's `l[#]`, with R-1159's half and R-1283 as one library rung; R-1274 and R-1276, test edits that the static rules ask, with R-1275; R-1277, a numeral at `AnyIntegral`, with the checker's numerals (R-579, R-1131, R-1132); R-1278, R-1279 and R-1280, the compiled one library's next walls (with R-1161); R-1281, with the bridges' rows of the record's section 8 (R-1106, R-1230); R-1282, the checker's `bool` binding, with the checker's small rows; R-1233, Random's api, with the library rung; R-1286 and finding 1's row, after his word on judge-review.1 (i).

*Record defaults.* Forks X1 to X3, K1, W1, G1 and L1, none consequential: F-434 to F-437 and the rewritten entries state what each rung built. W.reserved.1 and G.reserved.1 close as landed.

*Queue items that the landing built or made stale.*
- Item 374 (R-918, answer 70): settled by `source-code.tex:257-259`, `:306` and P-180, as gather.1 says; closes, its PLAN answer at `:149` goes.
- The queue's head line, "The batch after climb batch 37 ... R-1136 first" (`review-queue.md:15`): R-1136 is closed; it points to the batch after the three runs.
- Item 419 (`review-queue.md:1374`), decided: its home's row list stays as history.

*PLAN lines that the batch built or made stale, each into `PLAN-history.md` word for word or rewritten where it holds an open part:* `:9` ("Runs ... through climb batch 37b"; R-1137 and R-1138 in its compiled sentence); `:13` ("Next": "Climb batch 38 is being planned"); `:60` (R-1123 and R-1120 in climb batch 35b's list); `:61` (climb batch 36's list: R-1136, R-780, R-1139, R-1133, R-1134, R-1137, R-1138, R-1149, R-1150, R-1144, R-1142, R-1145 and R-1123 out; R-643 and R-1140 stay); `:62` (R-1149, R-1150, and 36b's two routed items, done); `:63` (R-1159's range half, R-1160, R-1167, R-1168 and the routed test edits, done); `:77` (R-1137 and R-1138); `:149` (answer 70); `:301` and `:305` (R-780 among open rows; finding 4); `:795` (R-1120's default, built). Phase 4 gains climb batch 38's line, with `31a63ffb3` and this review; "Next" and "Where we stand" name run 1 as the last landing and run 2 as the next.

**Step 3, FACTS:** none owed but the agreement that R-1285's close brings; the commit stage has written the landed count, the distance and the stages' seconds (F-53, F-240). POSITIONS: P-45's changed clause, told to him.

**Step 4, the skills:** Part 3, items 1 and 2, for the record-landing's skill writer; item 3 for the coordinator's.

**Step 5, run 2 after step 4,** so that its workers read the updated skill.

**Step 6:** this review.

**The manual and the script:** process findings 1 to 5 and 10.

## What I did not do

- I built nothing and ran no Fortress program, suite, stage or JVM. I changed no code, test, specification text or entry of the record. I wrote this file and its line of `INDEX.md`.
- I read the run's transcripts through scripts and the journal's results, and printed none whole. For spans 1 and 2 I read only the transcripts' labels, times, models and writes, and the commits and the boot note's history.
- A workflow's journal holds no times. The run's times are the agents' first and last records, the commits' times and the reflogs.
- These are by reading, not run: that `println(f(B, 17))` in `XXXOverrideReturnTypeNotSubtype` still reports `println`'s ambiguity after the repair (finding 1; the skeptic's run was before it); that R-1267 falls to V's fix of R-1147; that run 2's rungs meet the files run 1 changed as section 4 says.
- I did not check each rung's reported runs against its logs; the skeptics, the gather, the review and the gates did, and I cite them. I read the rungs' reports and skeptics' reports, the diffs of the source files that section 2 names, and of the tests those that the findings name.
- The skill's load and the briefing's cost are rough counts by characters read. The split of the spans by purpose is by each transcript's label and times.

## The steps due before run 2's launch

1. **The landing's own steps** (`coordinator/references/batch.md`, "The landing"): the batch's to-dos swept (`sweep-tasks.py --delete`; rung L used the task list); each decision named in one line: forks X1 to X3, K1, W1, G1, L1, the decisions of section 3, the two rulings and two repairs, and the two reserved points.
2. **R-1285 closed:** `python3 explorations/coordinator/tools/ledger.py close 1285 --commit 1a997bf88 --test XXXGenericMethodBoundsInheritedNoMeetCompiled` (finding 2).
3. **The record-landing workflow for run 1** (`tools/record-landing/README.md`, with `batch: '38'`, `base: 'da7e3d7ebc2ea9bbc61b40fc52f37b5383803e53'`, `landing: '31a63ffb37541197aeb6a98bb7a394b6d9f8e874'`), with: P-45's change told to him; his list rewritten by section 3's sort, finding 1 added to judge-review.1 and finding 5's default to W.skeptic.5; finding 1's row (option 1, unless he says otherwise); the queue's item 374 closed and its head line rewritten; the PLAN lines of Part 4 moved or rewritten, with phase 4's line for climb batch 38; homes for the rows of Part 4; RECORD.md's line on the summary's distance comparand; the skill passages of Part 3, items 1 and 2.
4. **The tools, before the next gate:** the step 9 comparand (`climb-batch-workflow.js:1315`) reading added files only (finding 3); R-1284's fix in step 7's runner, so that a program with a `test_library/` helper is linked, not only compiled; `checker_compare` into `gate-functions.sh`, or the instructions citing the workflow; judge-gate.2's rule in the judge's brief; the gate's rerun after a tools-only repair limited to the changed stages (process findings 2 and 3); a repair's owed close run by the commit stage (process finding 5).
5. **Run 2's record read again against the landed tree** (`CLIMB-BATCH-38.md:1141`), with: V's step 2 and its clause dropped for R-1123, R-1267 and review-routed.1 added to V after R-1147; T's and O's citations of `Functionals.scala`, `OverloadingChecker.scala` and the repair's `StaticChecker.java`; V's of `GenericMethod.java`; M's of `CodeGen.java`, with R-1281 listed among the rows its file holds and R-724's two step-7 programs; Appendix I's moved lines; the gate's comparand, run 1's gate (`compile-ladder/climb-batch-38/gate/`).
6. **The generator for `--run 2`:** `lists38.py --run 2`, `gen38.py --run 2`, `check38.js --run 2` in a scratch copy, then `--write`.
7. **The base build** at run 1's landing, after `/home/user/fortress-base38` is removed, and its trial seed; 10 GiB free for four rungs; `git status --porcelain` empty in the main tree.
8. **The skills' update before the launch** (the manual's step 5), so that run 2's workers read the corrected passages.
9. **The launch from a check-in's turn, and check-ins for about 7 hours,** since run 1 took 8 h 20 min against its 5 h 15 min.

## For the curator

Run 1 of climb batch 38 ran from 02:22 UTC to 10:43 UTC on 7 December. In your time that is 03:22 to 11:43. It is pushed. All four tasks landed. No line of the model program changed. You gave the go for it. No decision you have made was reversed. One finding adds to a choice already on your list. This section is your review of the run.

The words that this section uses:
- **Walk** is the interpreter. The **compiled path** checks a program with the **checker**, then writes JVM bytecode with the **code generator**.
- The **one library** is the interpreter's library. The compiled path still has its own small library, the **prelude**, until the switch-over.
- A **task** is one change of the run; the record calls it a rung. A **worker** does one task. A **skeptic** is a second agent that examines the worker's change and fixes what it finds. A **judge** rules when a later check refuses something. A **repair** carries out the judge's ruling.
- A **row** is one known defect in the ledger, the project's list of bugs. An **expected-failure test** is a test that is known to fail and is marked so; to **promote** it is to make it a plain test once the fix lands.
- An **overload set** is all the declarations of one name. A **tie** is a call where two or more fit and none is more specific than the others. Your rule on ties says: a rule of the language decides the call, or it is a static error, never the order of the declarations.
- The **gate** is the full check before a run lands. The **checker count** and the **distance** count the errors the checker finds in the one library. Both must be 0 before the switch-over. Both stayed 0.

**What each task fixed.** Each program is shortened from the tests that landed.

- **K. The checker and ties: five defects fixed, one left.** Only the checker changed.

      trait A excludes B end
      trait B end
      f[\T extends A\](x: T): ZZ32 = 1
      f[\T extends B\](x: T): String = "b"
      g[\X extends { A, B }\](x: X): ZZ32 = do r = f(x); r end

  - `g`'s argument is both an `A` and a `B`, so both `f`s fit, and neither is more specific.
  - Before: with A's `f` written first, it compiled; with B's first, it was refused with another error. The order decided.
  - Now: refused in both orders, 'Ambiguous call', as your rule asks.
  - The others: which error the checker reports no longer depends on the order; which conversion it names no longer depends on Java's object hashes; two imported declarations of one signature, and a program's own operator at a library operator's exact types, are now refused, where they crashed the code generator.
  - Left: the floor and ceiling brackets of a bare number literal, as `|\7/|`, against the one library. Its cure is elsewhere in the checker.

- **W. Walk's check, when it loads a program, of generic methods: four defects fixed, and one of the next run's.** Only walk changed.

      trait Holds[\S\]
        which[\T extends Shape\](self, x: T): String = "shape"
        which[\U extends Round\](self, x: U): String = "round"
      end
      object H[\S\]() extends Holds[\S\] end
      println(which(H[\ZZ32\](), Circle))

  - `Round` extends `Shape`, and `Circle` is a `Round`.
  - Before: the run stopped when it first made `H[\ZZ32\]()`, though the pair is valid.
  - Now: it prints `round`, the more specific one.
  - The others: an object that inherits two such methods with nothing where they meet is refused at load, as the checker refuses it; three methods whose overlap a third covers load; two bounds with one simple name in two components are read as two.
  - Left: walk still checks such a pair only when an object is made, and never in a trait that no object extends. That is a new row.

- **G. The compiled path against the one library: three defects fixed.** Only the code generator changed.

      xs = <|1, 2, 3|>
      ys = <|1, 2, 3|>
      println(BIG AND [(a, b) <- xs.zip[\ZZ32\](ys)] a = b)

  - Before, compiled against the one library: the JVM refused a class, 'VerifyError'.
  - Now: it prints `true`, as walk does.
  - The others: a `Vector`'s `copy`, and a string's `s[2:]`, now run compiled. Six programs of the compiled pass that failed for no known reason were traced, each to a new row.

- **L. The one library's interfaces, the parser and the test harness: five defects fixed, two halves left.**

      n: Maybe[\ZZ32\] = Nothing[\ZZ32\]
      println(n.getDefault(7))

  - Before, compiled against the one library: refused, since the interface did not declare `getDefault`. Now: `7`.
  - The others: a pure list's subscripts and QuickCheck's generator are declared as their code defines them; `where { T widens or coerces U }` and `coerce(...) widens` now parse; the test harness counts a parser refusal as a refusal at load; and the specification's overview now gives `NEQV`, `NSUBSET` and `NSUBSETEQ`, the names its own operators appendix gives, in place of `NOTEQUIV` and its siblings.
  - Left: a pure list's `l[#]`, and the code generator's refusal of `widens`.

**What the full check caught, and how it was repaired.**
- After the four tasks were merged, the review found that task K's change hid an error. Here is the shape:

      trait Ta
        tb[\U extends Number\](y: U): ZZ32 = 1
      end
      trait Tb
        tb[\U extends ZZ32\](y: U): ZZ32 = 2
      end
      object Both extends { Ta, Tb } end
      println(Both.tb(3))

- `Both` inherits two `tb`s with nothing where they meet. The checker should say 'Invalid overloading of tb in object Both'. After task K, it said 'Ambiguous method invocation Both.tb' instead, and stopped. The record's default for this task asks for the first message.
- Task K had also removed the call from three tests, so that they kept their old message. The judge called that fitting the tests to the code.
- The repair: the checker now holds the call's error until it has checked the overload set. If the set is invalid, it reports that. If not, it reports the call's error. The three tests have their calls back.
- The next full check then failed for a tool, not a test: a tool that counts the checker's errors keeps its own copy of the file the repair changed. A second judge and repair refreshed the copy. The third full check passed: 3,882 tests, no failure. The quick microGPT check passed 7 of 7 for both programs.

**One finding of this review, for a choice on your list.** The repair's way is on your list as "judge-review.1". The review found one more test that was changed the same way, by task K's skeptic. Its program:

      trait A
        f(self, other: ZZ32): String = "A"
      end
      object B extends A
        override f(self, other: Number): ZZ32 = 1
      end
      run() = println(f(B, 17))

- The override is invalid: it returns a number where the original returns a string. Before this run, the checker said so.
- Now: `f(B, 17)` gets a type that holds no value, so `println` of it becomes an ambiguous call, and that error stops the checker before it reports the invalid override.
- The skeptic changed the test to `r: String = f(B, 17)` and `println(r)`, to keep the old message. The repair did not cover this case, and no row records it.
- The options:
  1. Keep the repair as it is, and record this case as a row, with a test that pins today's message. Cheapest; the invalid override stays unreported in this shape.
  2. Report both errors in every case, by letting the overloading check run after the type errors too. It always shows the real error, but also reports an ambiguous call where the record's default asks for one error only, and it changes the team's checker more.
  3. Widen the hold to this case. Narrow, but the check then reasons across two calls, which the judge advised against.
- My recommendation: 1 now, and choose between keeping the repair and reporting both errors when you review "judge-review.1", with both cases in front of you.

**The other entries on your list from this run.**
- Whether one rule of your decision on overloads with static parameters, "their static parameters must line up position by position", is a rule of the language. The specification's revision calls it a restriction of the compiled implementation only. It decides whether an object's `m[\T extends Number, V\](x: T)` beside its trait's `m[\T extends Number\](x: T)` is valid. Both paths accept it today. The default the record gives: as today. This one needs your word.
- A permission rule for running old tests in the base build: needed only if you want it. The old code runs another way.
- Whether widening coercions, specified and not built, get a row of their own: the default is no row, as the specification's list of unbuilt features already names them. This is the coordinator's to settle.
- Three entries about the count tool: the coordinator's tools, which it improves between runs. They leave your list.

**The decisions that took a default.** Each can be undone.
- Run 2's task V had a defect that task W's fix also fixed. W promoted its test. V's task loses that step.
- Three programs of the compiled pass now run under the one library and joined the list.
- The repair changed two files of the team's checker, which decide the order in which errors are reported. It changes which error you see, not whether a program is accepted.

**What the two paths still do differently after this run.**
- Two imported interfaces whose declarations of one name have nothing where they meet: the checker refuses; walk runs one of them.
- Walk's generic methods: five smaller cases, each now a row with a test.
- A coercion with `widens`: both parse it; the code generator refuses it.
- Against the one library: a list's `l[#]` and `l[1#2]`, and the QuickCheck library; walk runs each, the checker refuses.
- Now the same on both paths: a tie that no rule decides; the nested generic pair of task W; the three walls of task G.

**The cost.** The run wrote 6.35M tokens in 8 hours 20 minutes. The record estimated 5.0M and 6 hours, with a reserve for one extra ruling. It needed two rulings, two repairs and two more full checks, and two machine restarts cost 0.41M. The four tasks themselves cost what the record priced, about 160K tokens a defect.

Sources for this section:
- The tasks and the programs: `explorations/compile-ladder/climb-batch-38/RECORD.md`; `explorations/coordinator/CLIMB-BATCH-38.md:422-478`; `ProjectFortress/compiler_tests/XXXGenericTieInUnitAmbiguous.test`, `ProjectFortress/tests/GenericTraitFunctionalMethodsNestedWalk.fss`, `ProjectFortress/one_library_tests/OneLibraryRunConditionalReduction.test`, `ProjectFortress/one_library_tests/OneLibraryMaybeGetDefault.test`.
- The review's catch and the repair: `explorations/compile-ladder/climb-batch-38/JUDGE-review.md`, `REPAIR-review.md`; `ProjectFortress/compiler_tests/GenericMethodBoundsInheritedNoMeetCompiled.fss`; `ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java:253-298`.
- The finding: `ProjectFortress/compiler_tests/XXXOverrideReturnTypeNotSubtype.fss` and commit `4e874efb3`; `explorations/compile-ladder/rung-checker-ties-imports/SKEPTIC.md`, "The fixes"; `explorations/coordinator/PLAN.md:811`.
- The gate: `explorations/compile-ladder/climb-batch-38/gate/summary.txt`, `JUDGE-gate.md`, `REPAIR-gate.md`.
- Your list: `explorations/coordinator/PLAN.md:805-814`; `explorations/coordinator/POSITIONS.md:44`; `Specification/advanced/overloading.tex:644-652`.
- The cost: section 8 of this review; `explorations/coordinator/CLIMB-BATCH-38.md:624`.
