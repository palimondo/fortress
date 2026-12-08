<!-- The combined post-batch review of climb batch 38c, run 3 and the last of `coordinator/CLIMB-BATCH-38.md`, 17 rows in three rungs (D, a compiled call's dispatch across components and its call of an api declaration that the api's cover drops, with the one library's six typed prints struck; C, the compiled checker's conditional parents, a value trait's extenders and an abbreviated array type; E, walk's evaluator and `where` clauses, and the export rule's text), worked in one launch with no stop, contest, ruling or repair, by a review worker reading only: each landed change against the decisions on record and the library's way; whether each fixed row was a defect by the team's intent, by the team's text of the lines each fix replaced; each decision of a worker, a skeptic, the gather and the review sorted, and for each default the run landed and each item it sent to the curator whether it is a real fork; what the fixes let go in FACTS, the skill, the `XXX` tests and the ledger; the count's table, the distance and step 7; the gate and microGPT; the misses, the briefing's use, re-measuring and the rungs' size; the cost in three spans; the routing, with homes for the rows the run opened; the steps due before climb batch 39 is planned; and a section for the curator that shows each task on small programs. -->
<!-- Base `bec5d583c4d0a4236250dd82b08d029f134efff4`; base build `/home/user/fortress-base38c`; launched by the coordinator's Workflow call at 05:13:01.891 UTC on 2026-12-08, task `wua6odypw`, run `wf_5a58cec1-c1c`, 11 agent launches, all on Opus, one launch each, no resume (journal: one `launched` line, eleven `started`, eleven `result`); the machine up since 02:26:53 (`uptime -s`), so no VM restart; the coordinating session compacted at about 06:45 while the run worked. Landed on `main` as D `aa0f065bd9`, C `fb99b32ee9`, E `d371fc0b91`, the closes `51295ef063`, the gather's record `b5bd7378cf`, the review's corrections `2af3c723fd` and the commit stage's `7a2a4bde82` (09:30:38), pushed at 09:30:57 (origin's reflog) with no hold. Read against the landed tree `7a2a4bde82` and, for PLAN, the queue and the boot note, against `main` at `d0ec271c73`, whose commits after the landing are the coordinator's and its workers' (boot notes, the reviews of items 635 to 638, the queue triage of the day and its application, the numerals audit's rows R-1316 to R-1331, R-770's rewrite). Sources: P-26, P-38, P-45, P-60, P-96, P-151, P-173, P-180, P-181, P-182; the batch record's run-3 sections, its forks X1 to X3, D1, C1 and E1 (`coordinator/CLIMB-BATCH-38.md:691-704`) and its review list (`:653-668`); the batch folder `compile-ladder/climb-batch-38c/` (RECORD.md, gate/); the rungs' REPORT.md and SKEPTIC.md, and E's decision-record.md; the run's result as the Workflow tool returned it (`/tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/tasks/wua6odypw.output`, read by key); the journal and the eleven transcripts; the held list's line of 07:3x UTC (`coordinator/HELD.md`) and the queue triage of the day (`reviews/review-queue-triage-2026-12-08.md`) for what a real fork is. The gate's results are cited as its agent returned them and as `gate/` holds them, and were not run again. The measures are `batch-measures.py` on the run's folder, `spend.py` over the session's `subagents/` folder, its three workflow folders and the project's folder, and scratch scripts in /tmp/claude-0/s/942566632896/scratchpad/rev38c/ (agents.py, calls.py, ef.py, skill.py, spans.py, coord.py, teamlines.py, events.py). Tokens are writes only (input plus cache creation, one count per message id). Each claim carries its kind: (o) observed, a command's output or a transcript; (c) read in the code or a text of the tree; (h) read in the history, git or the record; (i) inferred. Besides reading, this review ran those scripts, facts-extract.sh, `ledger.py count` on copies of the ledger, `uptime`, grep, sed, diff and git. It ran no build, suite, stage, JVM or Fortress program. -->

# Climb batch 38c, run 3: three of three rungs, 15 rows closed of the record's 17, two left as not small, 10 opened, so the first run of batch 38 to lower the open rows (612 to 607); no fix took out behaviour the team stated as its rule; no contest, ruling or repair; 4.03M written in 4 h 18 min against 5.2M and 7 hours; no departure from a decision of his landed, but neither item the run put on his list is a real fork, F-433 still carries a settled rule as his to decide, and none of the run's defaults is a real fork

## What came up in this run

### 1. The landed changes against the decisions, rung by rung and row by row

Lines are those of `main` at `7a2a4bde82`, the landed tree. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`. The gather applied D, C, E, the manifest's order: D and C share only `compile-ladder/gate/suite-compiled.tsv`, D's lowest line first; every hunk applied cleanly (`compile-ladder/climb-batch-38c/RECORD.md`, "The rungs applied, in order", "Conflicts") (h). The prelude, microGPT and the skills are untouched: `git diff --name-only 686063c379 7a2a4bde82 -- .claude explorations/run-c4/src explorations/apl/mg ProjectFortress/LibraryBuiltin` prints nothing (o). Outside `explorations/`, 143 files changed, 1,545 lines in and 109 out: 13 source files, one line set of the library (`Library/FortressLibrary.fsi`), 126 test files (84 under `compiler_tests/`, 17 under `tests/`, 15 under `one_library_tests/`, 10 under `test_library/`) and three of the specification, its PDF among them (o).

**D, a compiled call's dispatch across components and its call of a covered api declaration: six rows, five closed, R-1257 not small (F-444 added; F-390, F-443, F-381, F-408 and F-433 rewritten). Fork D1, with the skeptic's four limits of the set.**
- **The strike, by P-182 word for word.** The six declarations at `Number` and `Boolean` (`Library/FortressLibrary.fsi:2737-2742` at the base) are struck; the api keeps `print`, `println`, `errorPrint` and `errorPrintln` at `String` and `Any`, as the component declares them (`Library/FortressLibrary.fss:4810-4818`) (o). This is the library's way: the api states what its component declares. `OneLibraryRunHalf` ('1/2') and `OneLibraryRunVarargs` ('4 2 2 0') are promoted (h).
- **1098, fixed.** `compiler_tests/CoverWiderCall`. A call of an api declaration that the api's cover drops names the api's uncovered declaration above it at that declaration's descriptor and casts the result back (`compiler/codegen/CodeGen.java:1861-1949`, `coveredApiCallTarget`, `apiDeclarationAbove`), the cover read from the one helper that the export check also calls (`scala_src/typechecker/ExportChecker.scala:613-672`, `uncoveredAbove`); no forwarder is built. P-182's way, as its dispatch-way note designs it (c, h).
- **1266, fixed, a refusal.** `XXXExportCoverWiderReturn`. The cover drops a declaration only where the covering declaration's return type is below its own (`returnBelow`, `ExportChecker.scala:630-639`), by the export sentence's return clause (`Specification/basic/components/source-code.tex:356-361`). P-182 keeps the 2012 cover's rule on parameter types and says nothing of return types; the batch record put this refusal on his review list for sight (`CLIMB-BATCH-38.md:665`) (c, h). The clause is read only where neither declaration has static parameters; the generic case is read in the code, with no run and no home (Part 1, finding 4).
- **1141 and 1143, fixed.** `CrossComponentDispatch`, `CoverWiderArm`, `CrossComponentCoveredTie` and its `Swapped` twin, with the walk twin `tests/CrossComponentDispatchWalk.fss`. The checker's `rewriteApplicand` hands the code generator every visible declaration of the name below the chosen one where the set spans more than one owner (`scala_src/useful/STypesUtil.scala:1230-1261`, `reachedOverloadings`), and the caller's overload method dispatches over it, P-181's "A compiled call dispatches over every visible declaration of the name that its arguments can reach" and the tie-rule review's way 2a (c).
- **1265, fixed.** `CallerOverloadArm`, `CallerOverloadArmCovered`. An arm for another component's member names the member's plain method, the component's dispatch method, not its renamed body (`compiler/OverloadSet.java:2804-2864`) (c).
- **The skeptic's four fixes, each a defect of the change:** `984b73ce80`, a call whose chosen declaration takes static arguments keeps the checker's set ('Unable to read serialized data'); `3d621e5823`, a call with a type assumption keeps it (`Specification/basic/expressions/type-annotation.tex:45-48`); `b3d243863a`, a set with a varargs declaration keeps it ('VerifyError: Operand stack underflow' under the one library); `2b736ecd32`, `CodeGen.forwardToMember` for a parameter count that one member alone has ('NoSuchMethodError') (h, the merged-diff review's check 2).
- **Where P-181's dispatch does not reach yet, each a row with its `XXX` test:** R-1306 (a generic declaration chosen at inferred static arguments), R-1307 (another component's functional method), R-1308 (a varargs declaration chosen), R-1310 (another number of parameters). Each is a part of P-181 still to build, recorded under P-180; none reverses it (h).
- **1257, not small.** No node tells the code generator that a call wrote its static arguments, and `CodeGen.java:4764` names the component's generic dispatch template, which also holds the plain declaration; two `XXX` run pairs record it (h).
- **A choice by place that P-181's letter reads against, and its ground does not.** Of several uncovered declarations above a covered one, the call names the most specific, then the first by place (D's decision 5). P-181 says that "Which declaration a call names or runs ... does not follow the order of declarations or of files". Each such header is the component's dispatch method over the same declarations, so each gives the same run (`reviews/export-rule-616-dispatch-way-2026-12-07.md:130`); the place fixes only the bytes. No program's meaning depends on it (c, i).
- Filed: R-1306 to R-1310 and R-1311 (walk loads two imports that break the Return Type Rule), all the skeptic's. Stages: the count equal to run 2's table and 'DISTANCE SAME 0' on the worker's head; the skeptic's count on the base build and the head, equal, 85.98 s and 80.70 s (h). The gather corrected the Appendix I sentences that D made false (`changes.tex:4095-4097`, `:6675-6676`, and E's Effect at `:4917-4933`) (h).

**C, the checker's conditional parents, a value trait's extenders and an abbreviated array type: five rows, five closed (F-445 added; F-255 and F-268 rewritten). Fork C1, with the skeptic's repair.**
- **1240, fixed.** `ConditionalParentExclusionChecker` (promoted). `TypeAnalyzer.ancestors` adds the conditional parents whose constraints hold (`scala_src/types/TypeAnalyzer.scala:1029-1053`, `heldConditionalParents`, `holds`, `condition`), by `trait-parameters.tex`, "Where Clauses" ("exactly where the constraints hold"), and P-151 (c). A constraint on a variable that the analyzer's kind environment does not bind reads as held, as the subtype relation already reads it, which only an analyzer outside the declaration meets, the code generator's (`:1024-1034`, its comment) (c).
- **1302, fixed, after R-1240 as fork X2 orders it.** `OverloadConditionalExtensionChecker` (promoted). `OverloadingChecker.checkProvider` checks the declarations a provider reaches under each set of conditional constraints together, under an analyzer extended by them (`scala_src/typechecker/OverloadingChecker.scala:527-609`). The skeptic's `7530a7e963` (`:579-582`) repaired an order dependence: with `B` below `A` and two conditional entries, the program compiled with the entries in one order and was refused in the other (`OverloadConditionalExtensionTwoPathsRefused`) (c, h).
- **1252, fixed.** `ConditionalParentExcludesChecker`. `excludesClause` follows the unconditional parents, and the exclusion test unions the clauses of the held ancestors (`TypeAnalyzer.scala:527-538`, `:1084-1103`). `ExclusionOracle.transitivelyExcludes` still reads inherited clauses at every instance, but no code constructs an `ExclusionOracle` (`scala_src/typechecker/ExclusionOracle.scala:48`; its references are two unused imports): C.worker.1, section 3 (c).
- **1259, fixed, a refusal.** `XXXNonValueBelowValueTraitChecker`. `TypeHierarchyChecker.checkDeclComprises` refuses a declared trait or object without `value` below a value trait in walk's words (`scala_src/typechecker/TypeHierarchyChecker.scala:311-314`), by `Specification/basic/traits.tex:957-960`; walk's `tests/NonValueBelowValueTypeWalk.fss` and `tests/NonValueOfValue.fss` now pass compiled and join step 7 (`suite-compiled.tsv:137-138`). An object expression below a value trait is still accepted (R-1312) (c, h).
- **1260, fixed.** `one_library_tests/AbbreviatedArrayExtendsOneLibrary`. Each `extends` entry is read through `TypeNormalizer.normalize` (`TypeHierarchyChecker.scala:288-293`), so `RR64[3]` there is the array trait it abbreviates, by `Specification/basic/expressions/aggregate.tex:129-137`. Under the prelude, which declares no array type, the checker now crashes there where it refused with a wrong message (C.reserved.1, R-1087) (c, h).
- Stages: count and distance unchanged at 0; the count timed 1 min 22.0 s on the base and 1 min 21.0 s on the change by the worker, 1 min 51.4 s and 1 min 54.9 s by the skeptic, tables equal; in a profile the rung's code is under 1 % of the samples (h).

**E, walk's evaluator and `where` clauses, and the export rule's text: six rows, five closed, R-1157 not small (F-446 and F-447 added; F-363, F-369, F-253 and F-265 rewritten). Fork E1.**
- **1163, fixed.** `tests/PostfixAfterSubscriptPower.fss` (promoted). The team's 2008 refusal of a postfix operator after an exponentiation is taken out of `Evaluator.forMathPrimary` (`interpreter/evaluator/Evaluator.java:1235-1262`), by `juxtameaning.tex:150-151` and P-26, as R-1006 was (c).
- **1105, fixed.** `tests/TypedTupleArrayLiteralWalk.fss` (promoted). `Coercions.coerceTuple` builds an array literal inside a tuple at the declared element type (`interpreter/evaluator/values/Coercions.java:320-353`). The skeptic found it reaches every tuple that `Coercions.coerce` converts, a parameter, an assignment and a constructor's argument among them, and the record was corrected; it is P-173's rule that an array literal at a declared array type stands at that type's element type (h, c).
- **1256, fixed, a refusal.** `tests/WhereBoundFunctionCallWalk.test`. The instance factory checks a generic function's own `where` clause, 'Ob must subtype A' (`values/FGenericFunction.java:108-152`), by `trait-parameters.tex:351-352` and P-151; the skeptic found it refuses a generic functional method's broken clause too, and the record was corrected (c, h).
- **1248, fixed.** `tests/GenericWhereOverloadsSameParamNameWalk.fss`. A generic function's instances are keyed by their clause's constraints, and a constructor's symbolic instance reads its object's clause (`values/GenericFunctionOrMethod.java:73-115`, `values/GenericConstructor.java:172-198`) (c).
- **1247, fixed.** `tests/GenericMethodBoundObjectRefusedWalk.test`. `BoundingIntervals.joinPut` refuses an argument outside a written bound before the lattice's meet, 'Cannot unify ZZ32 with Shape, the bound of T' (`interpreter/evaluator/EvaluatorBase.java:144-150`), the type error walk already gave for the same method declared in a trait (`types/FType.java:579-588`). The skeptic read that it fires only where the argument's type and the bound do not nest (`types/FType.java:341-351`), and every valid bounded call it ran printed the same on old and new code. It answers R-471's cases; R-471 stays open until each has a gated test (review-routed.1) (c, h).
- **1157, not small.** Its cure registers an instance's renamed operator method into its name's overload set at run time (`types/FTraitOrObjectOrGeneric.java:161`, `types/FTypeGeneric.java:96-105`) (h).
- **The export text.** `Specification/basic/components/source-code.tex:362-381`, in the revision form of P-96, with its Appendix I entry (`changes.tex:4874-4964`) naming the departures R-448, R-769, R-834 and R-841: the note's cover stated for top-level functions, each satisfying return type below the exported one's; the note's remark that the rule applies to method declarations too is not taken (section 3) (c).
- Filed: R-1313, R-1314 and R-1315, the skeptic's. Walk's suite at `08a1c4ead0`: 946 tests, no failure; with the skeptic's three files, 952 at the gate (h, o).

**The merged tree.** No contest, ruling or repair. The review's commit `2af3c723fd` cited R-1130's notes to a landed file, re-mapped R-844, R-1264 and `PLAN.md:365` past E's 19 new lines, made F-446 say that the checker accepts the pair that walk's Meet Rule refuses (R-871), rewrote R-1315 (the prelude accepts `k((a, a))` too), and took E.worker.1 off his list as settled (h).

**What the two paths still do differently after this run** (h).
- The compiled dispatch still misses another component's more specific declaration where the chosen one is generic, is varargs, is a functional method, or has another number of parameters (R-1306, R-1308, R-1307, R-1310); a compiled call that writes static arguments runs the plain declaration (R-1257).
- Walk runs `f(xs: Object...)` over `f(x: ZZ32)` at a `ZZ32` (R-1309); loads two imports that break the Return Type Rule (R-1311); runs a dotted generic method's call that breaks its own `where` clause (R-1313). The checker refuses or runs each as the rules ask.
- The checker accepts an object expression below a value trait (R-1312), a tuple of numerals at a parameter bounded by `Object` (R-1315), and a `where` pair that walk's Meet Rule now refuses (R-871); walk refuses each.
- Both refuse a valid pair, `f[\T\](x: T) where { T extends A }` beside `f[\U\](x: U)`, whose first declared domain lies inside the second's (R-1314; the checker by R-871's reading): a wrong refusal on both paths.
- Now the same, where the base differed: a compiled call's dispatch across components in the common case; a compiled `println` of a number under the one library; a compiled call of a covered api declaration; a `where` clause at a call; `a[1]^2!`; an array literal in a typed tuple; a conditional parent read where it holds; a reference object below a value trait refused; an abbreviated array type in an `extends` entry under the one library.

### 2. Whether each fixed row was a defect, by the team's intent

**How it was read.** The clone is not shallow (`git rev-parse --is-shallow-repository` prints `false`). For each rung's commit, `teamlines.py` took every line that a hunk removed under `ProjectFortress/src`, `Library` and `Specification`, and asked whether it stands verbatim in the same file at the team's `a874948ac`; a line that does is read as the team's (o). Then the team's own words on those lines.

**The answer: no fix took out behaviour that the team stated as its rule, but for one refusal that the team's later text dropped.**
- **D's strike** removes six team lines of `FortressLibrary.fsi`, which P-182 rests on: the component dropped its typed prints in 2008 and the api kept them (`reviews/print-overloads-archaeology-2026-12-06.md`) (h).
- **D's dispatch** replaced the team's `val overloadings = if (skipOverloads) Nil else pruned.flatMap {` (`a874948ac:.../useful/STypesUtil.scala:1140`), under the team's comment "Get the dynamically applicable overloadings" (`:1135`): for the fix, which widens the set to every dynamically applicable declaration; and three team lines of `OverloadSet.AmongApis` and one of `CodeGen` that built the caller's overload method; the designers' word is that the static stage only optimises a dynamic dispatch (`Papers/Dispatch/body.tick:216-250`) (o, c).
- **D's export check** replaced only revival lines (o).
- **C** replaced five team lines of `TypeAnalyzer.scala` (`ancestors`, the exclusion test's `cEC`), one of `TypeHierarchyChecker.scala` and one of `OverloadingChecker.scala`, with no team word on conditional parents, which the team never built (`Specification/appendices/changes.tex`, "Conditional extension") (o, h).
- **E's R-1248** replaced the team's TODO "This is not quite right, because we risk identifying two functions whose where clauses are interpreted differently in two different environments." in `FGenericFunction.java` and `GenericConstructor.java`: for the fix (o).
- **E's R-1163 replaced a refusal that the team stated as its rule**, 'Syntax Error: an exponentiation should not be immediately followed by a postfix operator.' (`Evaluator.java`, the team's `d115a03b46` of 2008-01-17, whose message lists it as rule 2). The team's later specification refuses only a subscripting or an exponentiation after an exponentiation (`juxtameaning.tex:150-151`, edited from 2009-10), and the compiled path runs the form; by P-26 the later word wins, as for R-1006 (h, c).
- **E's R-1105, R-1256 and R-1247** replaced only revival lines (o).

| Row | Lines the fix replaced, by text against `a874948ac` | The team's word on them |
|---|---|---|
| strike | team: `FortressLibrary.fsi:2737-2742` | none; P-182's archaeology |
| 1141, 1143, 1265, 1098 | team: `STypesUtil.scala:1140`, `OverloadSet.java`'s `AmongApis` lines, one `CodeGen.java` line | for the fix: "Get the dynamically applicable overloadings"; the dispatch paper |
| 1266 | revival: `ExportChecker.scala` | the revival's lines; `source-code.tex:356-361` |
| 1240, 1252, 1302 | team: `TypeAnalyzer.scala` (5), `OverloadingChecker.scala` (1) | none; the team built no conditional extension |
| 1259, 1260 | team: `TypeHierarchyChecker.scala` (1) | none; `traits.tex:957-960`, `aggregate.tex:129-137` |
| 1163 | team: `Evaluator.java`'s refusal, `d115a03b46` | against, in 2008; the 2009 text drops it (P-26) |
| 1248 | team: the TODO in `FGenericFunction.java`, `GenericConstructor.java` | for the fix |
| 1105, 1256, 1247 | revival: `Coercions.java`, `EvaluatorBase.java` | the revival's lines |

### 3. The decisions that landed, each in one line, sorted, and whether each is a real fork

Four kinds, as before: **(A)** it would change a decision of his, or an entry he is to decide; **(B)** a reason in the record that is no longer true; **(C)** a correction of an entry's ground that changes no decision; **(D)** a confirmation, settled by the source named. And today's test for each default and each item sent to him: **fork** where, after the team's text, the library as the team wrote it, his decisions, the design's intent and plain sense, two defensible answers remain; **settled** where one remains, which makes it a fix for the next batch under P-180's standing go, not his question; **the coordinator's** where it concerns the record's or the process's own form (the queue triage's terms, `reviews/review-queue-triage-2026-12-08.md`, header).

**The record's forks.**
- X1, three runs; X2, what the batch takes, R-1302 after R-1240; X3, one row at a time: (D) by the disk, the merge and P-180. The coordinator's, no fork of the language.
- D1: (D) by P-181, P-182, P-60 and `source-code.tex:356-361`. Settled, no fork. Its part "a call that writes static arguments dispatches only over the declarations that they instantiate" rests on F-433, whose entry still says that "its reading as the language's rule is the coordinator's choice, which the curator has not decided": **settled, no fork** (Part 1, finding 2).
- C1: (D) by `trait-parameters.tex`, `traits.tex:957-960` and `aggregate.tex:129-137`. Settled, no fork; its limit to declared types is a defect left as R-1312, not a choice, since the specification requires "all objects extending that trait" to be value objects.
- E1: (D) by `juxtameaning.tex:150-151` with P-26, `trait-parameters.tex:351-352` with P-151, P-182 and P-96. Settled, no fork. Its way not taken, the note's sentence on method declarations: **not yet a fork, a measurement owed** (Part 1, finding 3).

**Rung D's worker** (13 decisions, the result's `decisions`).
- The set built in the checker's `rewriteApplicand`, not recomputed by the code generator; added only where it spans more than one owner; no functional methods and no unfixed generics: (D) by P-181 and the dispatch-way note's limits; the limits are rows (R-1306, R-1307).
- The cover's helper in `ExportChecker`; the arms reach it through `OverloadSet.CallTargets`; R-1265's condition: (D), the code's form.
- Of several uncovered headers, the most specific, then by place: (D) by the dispatch-way note 3.1, the same run each (section 1).
- R-1266's clause by declared return types where neither has static parameters: (D) by `source-code.tex:356-361`; settled, no fork. The generic case is not a choice either but a gap (Part 1, finding 4).
- R-1257 not small, two `XXX` run pairs: (D) by X3.
- The tests' form (asserts, not printed lines, for the prelude's spacing, R-76); `CoverWiderArm` added; the base's count timing in the worktree; step 10's candidates: (D).

**Rung D's skeptic.** `984b73ce80`, `3d621e5823`, `b3d243863a`, `2b736ecd32`: (D), defects of the change, each by its source. `90c4488a60`, `b8a191f965`, `77f69215a5`: (D), tests and record of the unreached cases and walk's two defects.

**Rung C's worker** (10 decisions).
- R-1240's `holds` as a yes or no, a variable the analyzer does not bind read as held: (D) by F-255's subtype relation, its comment's reason.
- R-1302's readings in `checkProvider`; R-1252's `excludesClause` on the unconditional parents and `checkEC` over the held ancestors: (D) by C1.
- `ExclusionOracle.transitivelyExcludes` left unchanged, since nothing constructs it: (D) for the fix's scope; its fate went to him as C.worker.1 (below).
- R-1259 in walk's words, declared types only; R-1260 through the normalizer: (D) by C1.
- A held-clause case added to the promoted test; `run_out_equals=3`; no second profile pass: (D).

**Rung C's skeptic.** `7530a7e963`: (D), a defect of the change (order of entries), by `trait-parameters.tex:389-392`. `94458983e7`: (D), R-1312 filed.

**Rung E's worker** (10 decisions).
- R-1163 by P-26 with R-1006's dates; R-1105 in `coerceTuple`; R-1256 at the instance factory; R-1256 before R-1248; R-1248 keyed structurally; R-1247 in `joinPut`: (D) by E1, each the code's form; the alternatives refused for measured reasons (E's REPORT.md, decisions).
- R-1157 not small: (D) by X3.
- R-1163's second case not written, its form unparsable: (D) by `Expression.rats:315-353`.
- The export text for top-level functions only: (D) by E1's default; the method sentence: not yet a fork (Part 1, finding 3).

**Rung E's skeptic.** `7ac941dd04`, `324367d706`, `1fd6b0c202`, `432995bdcf`: (D), tests, rows and citations.

**The items for him, as the gather and the review sorted them** (RECORD.md, "Items for the curator, and where each is in `PLAN.md`"; `PLAN.md:507-508` at `7a2a4bde82`).
- **D.worker.1 and D.skeptic.1 (R-1130), put on his list, "Close the row with no fixing commit, or rewrite its claim? No default on record": settled, no fork; the coordinator's.** The row's claim is a defect under a stated condition, caches with no analyzed entry of `Executable`; at the base, under that very condition, the program prints 'PASS', and it passes in step 7's runner under both libraries, which now lists it (`suite-compiled.tsv:162`) (h). A row that holds no defect today is closed: P-180, "A ledger row records a defect until its fix lands", and the template's statuses (`FIXED` by the commit that a bisect between `4b0e3abd6a`, where it reproduced, and `bec5d583c4` finds; else the nearest form the template gives, with the step-7 listing as the guard against its return). Rewriting a false claim into some other claim would make another row. Which word the status takes is the ledger's form, not a question of the language. (A)-filed, should have been (D).
- **C.worker.1 and C.skeptic.1 (`ExclusionOracle`), put on his list, "Delete it, or keep it as the team left it? Default: kept, as landed": settled, no fork; the coordinator's.** The class is constructed by no code; its only references are unused imports (`compiler/StaticChecker.java:43`, `scala_src/overloading/OverloadingJUTest.scala:20`, and the count stage's shadow copy of `StaticChecker.java`) (c). Neither answer changes a program's behaviour, so no rule of the language is at stake; the team itself removed dead code as it went (`2550415fe5`, `063e7c434b`, `a04b4c5e3d`, among others), and git keeps the class. Kept, it holds a reader of inherited `excludes` clauses that is wrong at every conditional parent (R-1252's shape), a trap for whoever wires it in. Plain sense deletes it, with its imports, in the next rung that edits the checker. (A)-filed, should have been (D).
- C.worker.2 and C.skeptic.2 (a crash under the prelude in place of a refusal): (D) by P-38, R-1087; settled, correctly not filed.
- E.worker.1 and E.skeptic.1 (R-471): (D) by P-180 and X3, taken off his list by the review; settled, correctly.
- E.worker.2 and E.skeptic.2 (R-1157's rung), E.skeptic.3 (R-1315's test): (D) by P-180, X3, F-103 and P-102; settled, correctly.

**The reserved points, each at its default, as landed.**
- C.reserved.1, a crash in place of a refusal with a wrong message, of a program invalid under the prelude only: (D) by P-38; no fork.
- E.reserved.1, values walk prints change (`V[1]^2!` prints 1036; a typed tuple's literal binds; two `where` overloads print 'A 1, B 2'): (D), each the specification's answer; no fork.
- E.reserved.2, programs walk ran now refused (a `where` pair beside `f(x: B)` fails the Meet Rule; calls that break a `where` clause): (D) by P-151, P-45 and the Meet Rule; the checker's acceptance of the pair is R-871's defect; no fork.
- E.reserved.3, an internal error becomes a type error: (D); no fork.

**The gather and the merged-diff review.**
- The order D, C, E; the corrections of Appendix I that D and C made false, in their commits; F-235 re-mapped: (D).
- R-1130's notes, made false by D's listing of the program: (B), rewritten by the gather; their citation of a file that did not land: (C), by the review.
- F-446, "refuses such a pair of overloads (R-871)", false against the skeptic's run: (B), rewritten by the review.
- R-1315's claim, true only against the one library: (C), rewritten.
- R-844, R-1264 and `PLAN.md:365`, moved by E's 19 lines: (C), re-mapped.
- E.worker.1 off his list: (D) by P-180 and X3.
- The step-7 header left false, "a fix of mine would be overwritten": (D) for this landing, since the gate had already read the list; not for later (Part 1, finding 6).
- The routing of the 19 failing step-7 candidates; three respelled revival test lines checked: (D).

**The commit stage.** F-53 and F-240 brought to the gate's figures; the gather's PDF copied unbuilt, the text unchanged since: (D).

**The coordinator's calls in the run.** None touched the run: the check-ins, a compaction at about 06:45, and edits of POSITIONS, PLAN and the boot note on `main` before the gather's start at 08:09:55 (P-173's completion `ffa439fb41`, P-180's standing go `5fd44d1779`), which the gather took in from `686063c379` (h).

**The count.** 39 sorted lines, some holding several decisions of one kind, a line of two kinds counted in each: (A) none, the two items filed for him as (A) being (D); (B) 2; (C) 3; (D) 35 (o, a count of this section's marks). **Real forks: none.** Settled items carried as open: three (R-1130's close, `ExclusionOracle`, F-433's marker). Not yet a fork, a measurement owed: one (the method sentence).

**Whether the batch raised no question for him.** For the decisions, it held: none reverses a decision of his, and the push was not held. For his list, it did not: the run put two entries there, `PLAN.md:507-508`, each read against POSITIONS, FACTS and its row for an entry that settles it (RECORD.md, "Items for the curator", first paragraph), and neither against the team's practice, the design's intent and plain sense, which settle both. The same test failed on run 2's three entries, all of which my predecessor called "a question that no entry settles" (`reviews/batch-38b-review.md`, section 3): R-1151 is now P-173 (`ffa439fb41`), R-1296 the specification's rule (`7514cd1961`), and R-770 the team's 2012 code, which he reviewed as landed (`reviews/review-queue-triage-2026-12-08.md`, "636 stands").

### 4. What the fixes let go, and the open rows

**FACTS.** The record's list "After run 3" named F-408, F-433, F-390, F-443, F-381, F-255, F-268, F-363, F-369, F-39 and F-253, and P-182 (`CLIMB-BATCH-38.md:1215`); each entry was rewritten in its rung's commit but F-39, whose R-1157 stays open, so its sentence holds (RECORD.md, "Left for the coordinator") (h). Beyond the list: F-265 (E, R-471's cases), F-235 (the gather's re-map), F-446 (the review), F-53 and F-240 (the commit stage). POSITIONS: P-182's sentence "A compiled call that names an api declaration whose component meets it only by a wider one dies today (R-1098)" is false since D (`compiler_tests/CoverWiderCall`), for the record-landing workflow; `ledger.py landing-check` does not read it (h).

**FACTS's size, rung by rung.** 457,139 characters at the base, 466,049 at the landing: **+8,910 (+1.9 %), 338 entries to 342** (o).
- D: +3,310. Added F-444 (3,030); F-408 +264, F-433 +107, F-381 +9; F-390 −2, F-443 −99.
- C: +2,387. Added F-445 (1,393); F-255 +635, F-268 +358.
- E: +3,068. Added F-446 (1,863) and F-447 (1,081); F-369 +41, F-265 +31, F-363 +29, F-253 +22.
- The gather +1 (F-235), the review +144 (F-446), the commit stage −1 (F-240).
- So again every rung added an entry for its fixed behaviour; two of fourteen rewrites shrank (Part 2, process finding 6).

**The skill.** The landing changed nothing under `.claude/skills/` (o). The passages it makes false are in Part 3.

**The `XXX` tests.**
- Promoted: D's `XXXOneLibraryRunHalf`, `XXXOneLibraryRunVarargs`; C's `XXXConditionalParentExclusionChecker`, `XXXOverloadConditionalExtensionChecker`, `XXXConditionalParentExcludesChecker`; E's `XXXPostfixAfterSubscriptPower`, `XXXTypedTupleArrayLiteralWalk`, `XXXWhereBoundFunctionCallWalk`, `XXXGenericWhereOverloadsSameParamNameWalk` (h).
- New expected failures for open rows: `XXXStaticArgsPlainBesideGenericCompiled` and its dotted twin (1257), `XXXCrossComponentDispatchGenericReach` (1306), `XXXCrossComponentDispatchMethod` (1307), `XXXOneLibraryCrossComponentVarargsReach` (1308), `XXXVarargsBesidePlainWalk` (1309), `XXXCrossComponentDispatchTupleParam` (1310), `XXXImportsReturnRuleWalk` (1311), `XXXWhereBoundOwnParamMethodCallWalk` (1313), `XXXGenericWhereBesideUnboundedWalk` (1314); refusal tests of the change kept as `XXX` keys: `XXXExportCoverWiderReturn`, `XXXNonValueBelowValueTraitChecker`, `XXXOverloadConditionalExtensionTwoPathsRefused` (h).
- Rows with reproducer `none`: R-1312 and R-1315, each with its reason (no gated test passes while the checker accepts the program; F-103) (h).
- `ledger.py landing-check bec5d583c4` printed 'bec5d583c..HEAD: no finding' at the gather and at the review (RECORD.md, "Rows closed"; the review's check 3) (h).

**The open rows**, by `ledger.py count` on the ledger at each commit (o).
- At the base `bec5d583c4`: **612** (`NEGATIVE-VERIFIED` 534, `NEGATIVE-BOUNDED` 33, `CONTESTED` 45), beside 130 `POSITIVE-VERIFIED`.
- At the gather's start `686063c379`: 612 (536, 33, 43): the coordinator's `7514cd1961` made R-1151 and R-1296 gaps, `CONTESTED` to `NEGATIVE-VERIFIED`, during the rung stage.
- At the landing `7a2a4bde82`: **607** (531, 33, 43), beside 130.
- Closed 15: 1098, 1105, 1141, 1143, 1163, 1240, 1247, 1248, 1252, 1256, 1259, 1260, 1265, 1266, 1302. Opened 10: 1306 to 1315. Net five fewer, the first run of batch 38 to lower the count.
- By rung: D closed 5, opened 6 (all its skeptic's); C closed 5, opened 1 (1312); E closed 5, opened 3 (1313 to 1315, its skeptic's). Rewritten: 1257, 1130, 1087, 1157, 871, 1315, 844, 1264; noted 115, 1025.
- Against the record, "run 3 up to 17": 15 of its 17 rows closed, none beyond them (h).

### 5. The team's tests, the count's table, the distance and step 7

**Each line of the team's tests that a rung rewrote to keep its checked value: none.** No file of `ProjectFortress/tests`, `compiler_tests`, `one_library_tests` or `test_library` that the batch changed exists at `a874948ac` (o). Of the library, only the six struck lines are the team's (section 2).

The revival's tests respelled, each checked by the merged-diff review (its check 8) and read again here: `compiler_tests/ConditionalParentExclusionChecker.fss:16`, the assert and 'PASS' to a print with `run_out_equals=3`; `tests/WhereBoundFunctionCallWalk.fss:9-11`, the call moved from `run()` into a top-level variable so that walk's refusal comes at load, its key 'Ob must subtype A' kept; `tests/GenericWhereOverloadsSameParamNameWalk.fss:12-13`, a print that checked nothing to two asserts. None masks an error that a rule asks of the earlier form (h, c).

**The count's table and the distance.** No row is new or risen: the landed `checker-count.txt` equals run 2's byte for byte (`diff` prints nothing), every api 0, `#total 0`, `#crash none`, `#shadow matches the tracked StaticChecker`; the summary's line is 'COUNT SAME 0, declared none' (o). The distance's table equals run 2's but for its `#seconds` (122, `FortressLibrary` 78, against 190 and 123) and its `#machine` line, which now reads the JDK's version line (`openjdk version "25.0.5.1" 2026-11-17`), run 2's process finding 6 applied (`b5f60e68dc`), and an Intel Xeon at 2.30 GHz where run 2's distance stage ran at 2.10 GHz before the VM restart (o). 'DISTANCE SAME 0'. So no row needs tying to a rung edit. D and C ran both stages on their heads before their skeptics' fixes, and their skeptics the count on the base and the head; E listed its files `STAGE_BLIND` (h).

**Step 7.** 'LISTED 321 PASS 321 FAIL 0 LEAVES 0 GONE 0' and 'CANDIDATES 10 JOINS 1', the join `tests/XXXVarargsBesidePlainWalk.fss` under the one library, which runs right compiled where walk is wrong (R-1309) (o). The list grew by 13 since run 2's 308: D's ten, C's two and `TypecaseTypeOnlyElementWalk`, back under the one library before the launch (`af20a4f29c`), run 2's finding 4 done (h). The review routed the 19 failing candidate rows to R-871, R-1314, R-1313, R-1311, R-1245 with R-305, R-1087, F-390 and R-1315, and four to no row, a right refusal worded otherwise (h). The renamed walk tests of E were not on the list, so run 2's process finding 4 was not tested (o).

### 6. The gate and microGPT

**The gate, green, in one launch** on `b5bd7378cf` (code of `d371fc0b91`), 08:48:07 to 09:26:01: `compileAll` with both caches kept, 3 s, the library order not run; the distance stage beside `testFast`; `testFast`, `testSystem`, `testSpecData`; the 72 atomic runs; step 7; the count stage alone, 09:24:06 to 09:25:14, about 68 s; the comparisons (o, the gate's result). **0 failures in 3,985 tests in 65 suites**, against run 2's 3,926: `testFast` 2,903 in 60 suites (`CompilerJUTest` 1,949 to 1,994, `OneLibraryJUTest` 78 to 85; `ParserJUTest` 191, `OtherCompilerJUTest` 263, `LibraryJUTest` 86 unchanged), `testSystem` 952 (234, 238, 242, 238; from 945), `testSpecData` 130; 72 of 72 atomic runs; `gate_compare` printed nothing (o, `gate/summary.txt`). `testFast` 9 min 44 s, `testSystem` 3 min 23 s, `testSpecData` 44 s (o).

**microGPT's walk check** at the commit stage: 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' for both programs (39 s and 32 s) (o). **The demos** ran once at the gather, 52 run, 51 to their end; `Generator2Demo` overflowed over its random data, R-986's claim, and reached its end run again alone; **the specification** built once, no warning counted (h, RECORD.md).

### 7. Misses, the briefing, re-measuring, and the rungs' size

**Misses** are listed by kind in Part 2: 8 found inside the batch (1559 to 1566), 7 by this review (1567 to 1573).

**The expected-failure rule, rung by rung** (`ef.py`; call ids are the last six characters) (o).
- D: `k3iwhy` (05:16:55), its `Expected failure:` echoed first, 'Tests run: 18, Failures: 1' with the `NoSuchMethodError` it named (D's REPORT.md, section 2), before the first build (05:30:57).
- E: `9MtCDX` (05:18:16), six lines echoed, 'Tests run: 6, Failures: 6', before the first edit (05:18:34) and build (05:18:44).
- C: `bAwEnA` (05:54:12), three lines echoed, the link refused 'Invalid overloading of f', before the first edit (05:55:35, refused; 05:55:58) and build.
- The skeptics of D and E verified the order in the transcripts. **Three of three held,** the tenth batch running.

**The briefing's use.** **6 of 6 briefed launches read their briefing; none in its first turn**, each of which loaded the skill (o, `calls.py`). When, by call and seconds after the start: skeptic D at 6, 18 s; rung E at 16, 30 s; skeptic E at 17, 33 s; rung D at 17, 39 s (to a file, then read whole); skeptic C at 18, 43 s; rung C at 19, 59 s. **Its cost: about 143K by the tool's own counts (33.9K, 22.6K, 22.6K, 26.6K, 19.7K and 18.0K), 3.6 % of the run's writes,** against run 2's 217K and 2.4 % (o).

**Re-measuring: a build, a suite or a measurement on a code state that another stage ran.**
- **None beyond the rule's exception.** Each worker ran its suites once on its final code; each skeptic that fixed code ran the tracks on its own fixes (D `testQuick` and `testOneLibrary` on `2b736ecd32`, C `testQuick` on `7530a7e963`); the skeptics of D and C ran the count stage on the base build and the head, the allowed exception; the gather built once; the gate built nothing new (3 s) and ran no library order; the commit stage copied the gather's PDF (o, h).
- **By design, not a repeat:** the gather ran each rung's own tests on the merged tree, and the gate the whole tracks on the same code (RECORD.md, "No whole track ran") (h).
- **One build wasted:** rung C sent `ant compileAll` (05:55:38) in the same turn as an `Edit` that the harness refused, 'File has not been read yet', killed it at 05:55:42, read, edited and built again at 05:56:00: about 22 seconds (o).
- **One call refused:** rung D's `rm -rf $Q` of a scratch folder at 05:27:59, by the built-in check on removals; it went on with `mkdir -p` (o).

**The rungs' size, worker with skeptic, per row of the section** (o, `agents.py`).
- D 1,070K and 160.5 agent-minutes, 6 rows: 178K and 26.8 a row (5 closed: 214K).
- C 807K and 85.5, 5 rows: 161K and 17.1 a row.
- E 942K and 77.2, 6 rows and the export text: 157K and 12.9 a row.
- **The three: 2.82M and 323 agent-minutes for 17 rows, 166K and 19.0 agent-minutes a row, against the record's 150K and 18** (`CLIMB-BATCH-38.md:650`); per row closed (15): 188K and 21.5. The rung stage's clock 2 h 57 min (05:13:02 to 08:09:55), a row every 10.4 minutes. D's worker took 74.5 minutes, against the record's "near 4 hours 40 minutes, the run's longest path"; D's skeptic, 86.0, was the longest agent.

### 8. The cost in three spans

Each span is `spend.py` from its start less `spend.py` from its end, over the session's `subagents/` folder, its three workflow folders (`wf_a85d06bd-d57`, `wf_512a26b1-af0`, `wf_5a58cec1-c1c`) and the project's folder, so a transcript counts in the span where it last changed; `spend.py` leaves out the coordinator's own transcript, and this review's transcript, which changes after every bound, counts in each and cancels (o). Printed totals: 12.45M from 02:49:44, 8.63M from 04:53:40, 7.36M from 05:13:01, 0.40M from 09:30:38; per transcript, summed without this review's: 3,814K, 1,279K and 6,960K (`spans.py`) (o). Two other project folders hold headless skill writers that these folders miss, and the coordinator's own writes are counted apart by message time (`coord.py`); both are given beside each span.

- **Span 1, climb batch 38b's landing work, 02:49:44 (`342b01da6d`) to 04:53:40 (`33458594d2`, its revival page): 3.81M** (o). Beside it, the record-landing's two headless skill writers in `-home-user-fortress-landing-38b` (530K) and the /clear rule's writer in `-home-user-fortress-skills-1207` (37K), and the coordinator's 131K over 76 messages: **4.51M in all.**
  - Run 2's commit agent's tail, 137K (last changed 02:50:50).
  - Run 2's post-batch review, 577K (02:51:55 to 03:20:34).
  - The /clear rule's fix: its cold read 52K, its writer 37K (beside).
  - The page of skill drafts, 222K (03:28:00 to 03:37:02).
  - **The record-landing workflow `wf_512a26b1-af0`, 03:21:10 to 04:49:00: 2.72M** in its 14 agents (page 533K, sort 471K, check 357K, judge 339K, admission 292K, cold read 144K, skill cold read 134K, write 79K, fix 78K, land 72K, skill writer 70K, revival page 69K, push 68K, skill fixes 18K), with its headless writers 633K (103K in the project's folder, 530K beside): **3.36M.**
  - So run 2's landing cost 4.37M without its commit agent's tail, against run 1's 5.05M (`reviews/batch-38b-review.md`, section 8).
- **Span 2, the preparation, 04:53:40 to 05:13:01.891: 1.28M** (o), with the coordinator's 54K over 36 messages: 1.33M. The batch tools fixed from run 2's review, 372K; run 3's record read again against run 2's tree, 473K; items 203 and 204 dropped from the page of changes, 434K. All three started at about 04:50 and last changed in this span. Against run 2's span 2, 1.79M.
- **Span 3, the run, 05:13:01.891 to `7a2a4bde82` at 09:30:38: 6.96M** (o), with the skill writer in `-home-user-fortress-skills-1207` (58K) and the coordinator's 463K over 222 messages, its compaction among them: 7.48M.
  - **The batch: 4.03M with its commit agent** (130K, last changed 09:31:30, after the span): 3.90M in the span (`batch-measures.py`) (o).
  - **Other work in the span: 3.06M,** most of it his review of what run 2 left on his list and the triage that review started: item 636's archaeology 561K and probes 330K; items 637 and 638's archaeology 197K; the audit of numerals at every place 575K; the queue triage's three scouts 408K and its judge 396K; the page of skill drafts 233K and two cold reads 131K; POSITIONS' provenance moved, 205K; a headless check, 25K (o). So **about 2.47M of the span went to settling points that the record had carried as his questions** (636 to 638 and the triage); that is the price of the misreading that section 3 and Part 1, finding 1, name (i).

So climb batch 38b's landing cost 3.81M (4.51M with the headless writers and the coordinator), the preparation 1.28M, and the run 6.96M in its span, of which 3.90M is the batch.

**By role, the whole run** (writes, then share; `batch-measures.py`) (o): rung workers (3) 1.49M, 37.0 %; skeptics (3) 1.33M, 32.9 %; gather 450K, 11.2 %; review 439K, 10.9 %; commit 130K, 3.2 %; gate 127K, 3.1 %; disk 66K, 1.6 %. First calls 705K, 17.5 %, 7 cold. No cache refill, no refusal cycle. Every agent ran on Opus.

**Against the record:** "Run 3 ... about 5.2 million tokens written, 6.4 million with the reserve. The range is 4.3 to 7.4 million. About 7 hours, 9 hours 20 minutes with the reserve." (`CLIMB-BATCH-38.md:641`) (h). **4.03M: 22 % under the estimate, 37 % under it with the reserve, 6 % under the range's floor; 4 h 18 min (05:13:01 to the commit stage's last record, 09:31:30), 39 % under 7 hours.** By part (o): the rungs with their skeptics 2.82M against "about 3.9 million" (D 1.07M against 2.1M, C 0.81M against 0.75M, E 0.94M against 1.0M); the fixed roles 1.21M against "about 1.3 million" (gather 450K against 485K, review 439K against 457K, gate 127K against 145K, commit 130K, disk 66K); the reserve, 1.2M, unused. The whole miss is D's price, set "as the least known and the largest" and raised by the amendment, not measured (Part 2, process finding 3) (i).

### 9. Events

**No stop, restart or rebuild.** The machine has been up since 02:26:53, the restart that run 2's review counted; the journal holds one launch and no resume (o). The coordinating session was compacted at about 06:45 (`c6d69a9f90`, "Boot note rewritten whole for his compaction") while D and C worked; the run went on, as the /clear rule rewritten after run 2 now says of a /clear (`e50d5d012d`) (o, h).

**No commit other than the batch's fell between the gather's start and the push.** The gather started at 08:09:55 from `686063c379` (08:05:55); `main`'s reflog from then holds only the batch's seven commits, no amend; `origin/main` moved from `686063c379` to `7a2a4bde82` at 09:30:57; the next commits, the merges of the day's reviews and triage, came at 09:32 (o). The coordinator's commits during the rung stage, P-173's completion and P-180's standing go among them, came before the gather and touched no file a rung wrote (h).

**One tool call was refused** (rung D's removal, section 7). **No agent received text from outside its brief:** no '<agent-message', 'Another Claude session' or 'sent a message while you were working' stands in any of the 11 transcripts but as quoted text in the review's reading of run 2's review (o). No foreground call ran past 250 s (o). Rungs D, E and C used the shared task list; the sweep of step 1 is done (19 tasks, `coordinator/BOOT.md:12`) (h).

## Part 1. Conformance

No departure from a decision of the curator's landed. Every fix builds its fork's default within the decisions it names; where a default could not be built whole (D1's dispatch at generic, varargs, functional-method and other-arity declarations, and at written static arguments; C1 at object expressions; E1's R-1157), the rung reported the row not small or filed the case as a row with its test. **No finding changes a decision of his or an entry he is to decide.** Two entries went to his list; neither is a question for him (finding 1).

### Findings for the record, with no decision of his changed

1. **Neither item on his list is a real fork** (section 3). R-1130's close is the ledger's form: a row whose defect does not reproduce under its own condition records no defect (P-180), and the commit that cured it, or the template's nearest form, closes it. `ExclusionOracle` is dead code with no behaviour either way; the team's practice and plain sense delete it with its two unused imports and the shadow copy's. Both are fixes under P-180's standing go, owed to the next batch and the record-landing, not questions. Owed: the two entries out of `PLAN.md`'s "Climb batch 38c, listed for his review", R-1130 closed in the record-landing or as a step of climb batch 39, and the class's deletion with the next checker rung (B).
2. **F-433 carries a settled rule as his to decide.** It ends: "The rule is the one that the type group's checker states; its reading as the language's rule is the coordinator's choice, which the curator has not decided" (`FACTS.md:308`), and the batch record repeats it for him (`CLIMB-BATCH-38.md:662`, `:683`) (c). After the sources, one answer remains: the overloading chapter assumes that "the static arguments that a call writes ... have been substituted for the static parameters of the declarations that they instantiate" (`Specification/basic/overloading.tex:149-151`), so a declaration without static parameters is no candidate for them; the team's checker filters the overloadings by the written static arguments' number and kind (P-26, the team's later word); walk runs a call so; and a plain declaration has no parameter that a written static argument could fill. The other way, the plain declaration as a candidate, rests on a library call of 2008 that the team commented out. Run 3 built on the rule (D1, R-1257's tests). Owed: the marker dropped from F-433 and from the batch record's lines, by P-180's go. The same marker stands in 17 other FACTS entries (F-75, F-78, F-85, F-92, F-93, F-225, F-237, F-277, F-298, F-372, F-373, F-374, F-391, F-403, F-411, F-417, F-432) and two rows (R-1290, R-1301) (o, a grep for "has not decided"); each wants today's test, as the triage gave the queue (B).
3. **The export rule's method sentence: not yet a fork, and its measurement is owed nowhere.** E stated the note's cover for top-level functions only; "its remark that the rule also applies to method declarations is not taken ... the compiled check matches a trait's members header for header, and no run shows what either path does with a wider method" (`CLIMB-BATCH-38.md:704`) (h). Two readings stand today: the note says methods too, and P-182 says "the specification's text states the note's rule"; the team's 2012 check, the later word that P-182 rests on, matches methods header for header. Whether that limit was chosen, as the team's enforcement of `abstract` was for item 636 (`9f26d81d64`, `aadfc4befe`), or simply left, decides it by P-26; a probe of what each path does with a wider component method, and a look at Guy Steele's 2012 commits on the cover for any word on methods, settle which. Only if both readings survive that is it his. Owed: the probe and the archaeology, beside R-770's revision of note 2 in climb batch 39, the same section and the same 2012 check (C).
4. **The cover's return clause is not read where a declaration has static parameters, and no list holds the gap.** D's REPORT.md lists it under its defects, "read in the code; no run shows it" (`REPORT.md:228`; `ExportChecker.scala:634`), as the skill asks of a gap known only by reading (c). The gather carried it to no list and no row: RECORD.md's "Text mismatches" states the case and concludes "no row" (h). It is R-1266's hole at a generic declaration: a component's generic `f[\T\](x: T): Object` could cover an api's `f(x: ZZ32): ZZ32` (i). Owed: a probe that compiles such a pair, then its row, on the checker's line (C).
5. **Nine of the ten new rows, and R-1257, have no home in `PLAN.md` or the queue.** R-1306, R-1307, R-1308, R-1309, R-1310, R-1311, R-1312, R-1313, R-1314 and R-1257 (o, a grep of each at `d0ec271c73`). The gather homed only R-1315 and R-1157, the two a rung routed. Run 2's review found the same for ten rows (its finding 7). Part 4 gives each a home (C).
6. **Step 7's header is still false.** `suite-compiled.tsv:8-10` says that `tests/OverloadSingleParamUnbounded.fss` "is left out ... (ledger row 1130)"; D listed it at `:162` (o). The gather and the review left it because the gate's commit stage writes `out/list.tsv` over the file; but `judge.py` copies the list's `#` lines forward (`tools/suite-compiled/judge.py:120-124`, `:198-200`), so a fix in the file now survives every later gate (c). It held only for this landing, whose gate had already read the list. Owed: the three lines reworded (C).
7. **R-1314 is a wrong refusal on both paths, left without a home** (finding 5): walk refuses `f[\T\](x: T) where { T extends A }` beside `f[\U\](x: U)` at load, and the checker refuses it too, 'There are multiple declarations of f', though by P-151 and P-45 the first's domain lies strictly inside the second's (R-1314's notes). The curator's case today was a wrong refusal that stayed landed while a review queue carried it as a question; this one is recorded as a defect, but with no batch to fix it. Under P-180's standing go it belongs in climb batch 39 beside R-871, whose reading is the checker's half (C).
8. **D's choice by place among uncovered headers** (section 1) is consistent with P-181's ground, and its letter ("names") reads against it. No program's meaning changes; recorded so that a later reader does not take it for a departure (D).

### Corrections owed in the record

- **POSITIONS:** P-182's sentence on R-1098, "dies today", is false since D (RECORD.md, "Left for the coordinator"); for the record-landing workflow.
- **FACTS:** F-433's marker (finding 2); the other 17 entries' markers judged by the triage's test.
- **The ledger:** R-1130 closed (finding 1); homes for the rows of finding 5; the generic cover's probe and row (finding 4).
- **PLAN:** the two entries of "Climb batch 38c, listed for his review" out (finding 1); the lines that name a closed row, RECORD.md's list less the one the review removed (`PLAN.md:46`, `:50`, `:87`, `:89`, `:508`; `review-queue.md:15`, `:1303`, `:1413`, all at `7a2a4bde82`), which my grep matches.
- **The step-7 list's header** (finding 6).
- **The skills:** Part 3.

## Part 2. Did the practice hold

### The practice's measures, the last five runs

(B37 run 1; B37 run 2; B38 run 1; B38 run 2; B38 run 3.) The figures before B38 run 3 are `reviews/batch-38b-review.md`'s, Part 2 (h); B38 run 3's are this review's (o).
- Written: 3.00M; 3.14M; 6.35M; 9.12M; 4.03M.
- The tier: Opus each; B38 run 1's second ruling on Fable; B38 runs 2 and 3 Opus.
- Launches lost to restarts or the disk: 0; 2 killed by a process stop, relaunched; 2 killed by VM restarts, resumed; 2 killed by the coordinator's stop after a /clear, a container rebuild, 2 killed by a VM restart; 0.
- Per landed rung: 0.75M; 0.79M; 1.59M; 2.28M; 1.34M.
- Rows closed against rows opened: 26 against 6; 26 against 7; 18 against 20; 18 against 19; 15 against 10.
- Written per row closed: 0.12M; 0.12M; 0.35M; 0.51M; 0.27M.
- First calls: 0.72M, 7 cold; 0.85M, 8 cold; 1.25M, 13 cold; 1.62M, 14 cold; 0.71M, 7 cold.
- Cache refills: 0 each time.
- Refusal cycles: 0; 1 rung (N), 91K; 0; 1 rung (T), 215K; 0.
- Rulings and repairs on the merged tree: 0; 0; 1.54M, two rulings, two repairs, two more gates; 0; 0.
- Skeptic fix commits (defects of the change): 10 (2); 6 (2); 14 (5); 23 (5); 13 (5).
- Distance: 0 each time.
- Count stage at the gate: about 105 s, alone; about 110 s, alone; about 109 s, alone; about 75 s, alone, on another JDK; about 68 s, alone.
- Distance stage at the gate: 196 s; 199 s; 169 s; 190 s; 122 s, beside `testFast`, on a 2.30 GHz Xeon.
- Skill's load: about 18 %; about 18 %; about 15 %; about 9.5 %; 1.23M characters read, about 0.51M at the facts-extract tool's ratio of 2.41 characters a token, 12.7 % (`skill.py`; not comparable with run 2's, whose ratio its review does not give); `revival-changes.md` read whole by 8 of 11 launches, all but the gate, the commit stage and the disk check.
- Briefing, estimated: 3.1 %; 4.1 %; 2.7 %; 2.4 %; 3.6 %.
- The statement of the expected failure in the call that first runs a test: 4 of 4; 4 of 4; 4 of 4; 4 of 4; 3 of 3.
- microGPT quick pair: 7 of 7 both, each time.

### Climb batch 38 whole

Three runs, ten rungs, all landed. They wrote 19.50M (6.35M, 9.12M and 4.03M) against estimates of 14.7M (4.2M, 5.3M and 5.2M), the overrun run 1's merged-tree rounds and run 2's events; the landings of runs 1 and 2 wrote 5.05M and 4.37M more (`reviews/batch-38b-review.md`, section 8; section 8 above). They closed 51 rows (18, 18 and 15) and opened 49 (20, 19 and 10); with two more closed outside the runs (`FIXED` 488 to 541), the open rows went from 611 at batch 38's base (`da7e3d7eb`) to 607 (o, `ledger.py count`). The distance and the checker count stayed 0 and microGPT's walk check 7 of 7 at every gate. Each row of the record that did not close was reported not small, with its whole new line, or not reached (h).

### Process findings

Numbered for the coordinator, who improves the batch script and the practice from them between batches.

1. **The test that sends an item to him reads only for an entry that settles it** (Part 1, finding 1). The rungs' `forCurator` lists, the gather's sort ("Each was read against POSITIONS, FACTS, its ledger row, the batch record's forks and the batch workflow's manual", RECORD.md) and the merged-diff review's check 6 all ask whether the record names the answer; none asks whether the team's practice, the design's intent and plain sense give one. Five of five items that reached his list in runs 2 and 3 failed the second test. The held line of 07:3x UTC has his framing: agents read "where the record does not settle" literally, so every gap in the text becomes his question (`coordinator/HELD.md`). Proposed (mine): the worker's, skeptic's, gather's and merged-diff review's briefs ask first "after the team's text, the library as the team wrote it, the decisions, the design's intent and plain sense, do two defensible answers remain?", name the item's kind (fork, settled fix, ask, or the coordinator's own form), and send only a fork or an ask; a settled item goes to the list for the batch after as a fix (P-180), and a question of the record's or the process's form to the coordinator.
2. **FACTS keeps defaults as his "not decided"** (Part 1, finding 2): 20 such markers in 18 entries, two in rows. Each turns a settled reading into his pending question in every brief that cites it. Proposed (mine): the record-landing's sort flags an entry whose wording says that he has not decided, for the triage's test, and the marker is dropped where one answer remains.
3. **The estimate priced D by fear, not by measure.** D was set at 2.1M and near 4 h 40 min, "as the least known and the largest", raised by the amendment; it took 1.07M and 74.5 minutes. The run's estimate missed by 22 %, the first under in batch 38 (o, h). Proposed (mine): price a rung at the measured rate a row, 146K (run 2) to 166K (run 3), plus a stated sum for a named unknown, and say which part is guess.
4. **A new row's home is still the coordinator's search** (Part 1, finding 5). Proposed (mine): the gather gives each new row a line in phase 4's list "Beside the steps" by its area, as it does for a row a rung routed, or names it under "Left for the coordinator".
5. **A gap known only by reading reaches no list** (Part 1, finding 4). Proposed (mine): the gather lists each "no run shows it" item of a rung's defects under "Left for the coordinator", with its probe owed.
6. **Fixed defects still grow FACTS:** +8,910 characters while 15 rows closed, each rung adding an entry, F-444 alone 3,030 characters (run 2's process finding 7; run 1's finding 8; not adopted).
7. **An edit and its build in one turn.** Rung C's build began while the harness refused its edit (section 7); 22 seconds lost here, a wrong build where nobody checks. Proposed: the skill's session part says to start a build only after the edit's result.
8. **Of run 2's process findings:** 1, the /clear rule, rewritten before the launch (`e50d5d012d`, `0f849efd26`), not tested by a /clear, but a compaction of the coordinating session left the run going; 2 held: E's skeptic ran 96 `compiler_tests` programs under walk, old against new, and found one change, the specification's answer (`65e1549c18`); 3 untested, no takeover; 4 untested, no listed program renamed; 5 held, RECORD.md lists what the batch leaves to the coordinator (`627e80fcf6`); 6 held, the JDK line (`b5f60e68dc`); 7 not adopted (finding 6 above); 8 not applicable; and its own "My one proposal", the two numeral asks as one, was a question that should not have been asked at all (finding 1 above).

### Misses, by kind

Numbered on from `batch-38b-review.md`'s 1558.

Found inside the batch:
- **The record's words wrong or short, caught by a rung:** 1559, D1's set, which cannot reach a generic, varargs, functional-method or other-arity declaration yet (R-1306, R-1307, R-1308, R-1310), nor written static arguments (R-1257); E1's R-1157 cure; R-1105's reach, wider than the record said; C1's object expressions (R-1312); R-1163's second case, which cannot be written.
- **Defects of a change, caught before landing:** 1560, `984b73ce80`, `3d621e5823`, `b3d243863a`, `2b736ecd32` (D's skeptic); `7530a7e963` (C's skeptic).
- **A change that no test reached, caught:** 1561, R-471's first case (`7ac941dd04`); R-1256's reach to a generic functional method (record corrected); the cover's arm for a covered declaration (`CoverWiderArm`, the worker's).
- **Defects of the tree found and filed, not the batch's:** 1562, R-1309, R-1311, R-1312, R-1313, R-1314, R-1315.
- **Rows not small:** 1563, R-1257, R-1157.
- **A row that does not reproduce at the base:** 1564, R-1130.
- **The record's text wrong, caught by the review:** 1565, F-446; R-1130's notes; R-1315's claim; R-844, R-1264 and `PLAN.md:365` moved by E's lines.
- **Citations moved by another rung's hunks, re-mapped by the gather:** 1566, F-235; the Appendix I sentences of D and C.

Found by this review:
- 1567, two items on his list that are no real fork (Part 1, finding 1);
- 1568, F-433's marker on a settled rule, with 19 more of its kind (finding 2);
- 1569, the method sentence left with no probe owed (finding 3);
- 1570, the generic cover's return clause routed nowhere (finding 4);
- 1571, nine new rows and R-1257 without a home (finding 5);
- 1572, step 7's header left false on a reason that held for one landing only (finding 6);
- 1573, FACTS grew by 8,910 characters while 15 rows closed (process finding 6).

**Against the earlier notes.** 8 misses were found inside the batch, against run 2's 9. No departure from a decision of his landed; no finding goes to him as an ask.

## Part 3. For the skill writer

The sentences of `fortress-repo` that the landing makes false, read on `main` at `d0ec271c73`; the batch changed no file under `.claude/skills/` (o). The proposed wording is mine; the writer keeps the skill's form. The revival changes are in `compile-ladder/climb-batch-38c/RECORD.md`, "Revival changes, for the skill writer": D's five, C's three, E's four.

**On RECORD.md's list ("Left for the coordinator"), checked at their lines:**
1. `references/compiler.md:59`: "Against the one library, a compiled `println` of a number or a boolean fails with 'NoSuchMethodError', where walk runs it (ledger R-1098). Write no such `println` in a one-library run test. A test of it is an `XXX` test that names the row (`tests-writing.md`)." False since D: it prints through `println(Any)` (`one_library_tests/OneLibraryRunHalf.test`; F-443). The paragraph goes; `references/sources.md:1520` and `:1717` with it.
2. `references/compiler.md:90`, the sentences "An abbreviated type is a short form, such as `RR64[3]` for an array type. With one there, the checker refuses the declaration on either library: `object O extends Holder[\RR64[3]\]` gives 'Type O excludes Holder but it extends Holder.' (ledger R-1260). Write the type in full, as `Array1[\RR64,0,3\]`, and compile against the one library." False since C: against the one library the short form compiles and runs (`AbbreviatedArrayExtendsOneLibrary`); under the prelude the checker crashes, 'Not in the trait table: CompilerLibrary.Array1' (R-1087, F-268). Proposed: "Under the compiler's prelude, which declares no array type, an abbreviated array type there crashes the checker (ledger R-1087); against the one library it compiles." `references/sources.md:1771`, `:1779` with it.

**Sentences that hold, met by the batch:** `references/compiler.md:83`'s refusal of a type assumption at a call of another component's overloaded function, which D's skeptic kept out of the cross-component set (`3d621e5823`); `:193`'s conditional extension, whose readers of a declaration's own clauses C did not change; `revival-changes.md`'s "Three `where` forms are built (P-151)", which E's checks bring walk nearer.

**New traps, which go to the coordinator, not the skill** (RECORD.md lists none beyond the three passages): an `Edit` refused in the same turn as a build leaves the build on old code (process finding 7); a removal with a variable path is refused by the harness's check (section 7).

## Part 4. Routing

The routing check of the manual's "After the landing: the coordinator's routing", step by step (`coordinator/climb-batch-workflow.md:309-324`). Each new row and item was checked against POSITIONS and INDEX first: no POSITIONS entry and no INDEX line names R-1306 to R-1315 (o, a grep of each).

**Step 1, each decision named in one line:** section 3. **Step 1a, the base build of the landed tree:** owed, at `7a2a4bde82` or the tree climb batch 39 is cut from, after `/home/user/fortress-base38c` is removed (`coordinator/BOOT.md:12`); the ladder's run again (step 2, below) wants a built landed tree first.

**Step 2, every open row and item filed.**

*Items for him, `PLAN.md:507-508` at `7a2a4bde82`, "Climb batch 38c, listed for his review".*
- D.worker.1 and D.skeptic.1 (R-1130): out of his list, settled (Part 1, finding 1); R-1130 closed in the record-landing workflow, or a step of climb batch 39 if a bisect is wanted for its commit.
- C.worker.1 and C.skeptic.1 (`ExclusionOracle`): out of his list, settled; its deletion with its imports joins the checker's rung of climb batch 39, beside the triage's checker fixes.
- Run 2's three entries (`PLAN.md:497-502` at `7a2a4bde82`) are answered or reviewed today (`acc43285f3`); this run adds nothing to them.

*Homes for the rows the run opened and left, by area, in phase 4's list "Beside the steps" (`PLAN.md:84-94` at `d0ec271c73`).*
- **The code generator's line:** R-1306, R-1307, R-1308 and R-1310, the cross-component dispatch's four limits, as one mechanism with R-1141's fix (`STypesUtil.reachedOverloadings`, a caller's overload method's arms), R-1308 beside R-1086 and R-1228's varargs; R-1257, the compiled sibling of R-744, beside R-1290.
- **The checker's line:** R-1312, an object expression below a value trait, beside R-1303 and R-375's object expressions; the probe of the generic cover's return clause (Part 1, finding 4), beside R-834's export rows.
- **Walk's line:** R-1309, varargs beside a plain declaration; R-1313, a dotted generic method's own `where` clause, beside R-777 and R-1290; R-1314, the wrong refusal on both paths, with R-871 on the checker's line (Part 1, finding 7).
- **The library's line:** R-1311, two imports that break the Return Type Rule, with R-1147's check of an import that declares a name once, which closes R-1147 and R-1267 (same mechanism, R-1311's notes).
- R-1315 and R-1157 are filed by the gather (`PLAN.md:91`, `:92` at `d0ec271c73`) (o).

*Into climb batch 39 beside its target, by P-180's standing go for obvious errors* (`PLAN.md:86-90` at `d0ec271c73`): R-1130's close, if not done in the landing; `ExclusionOracle`'s deletion; F-433's marker; the step-7 header; R-1314 with R-871; the generic cover's probe; and the export rule's method sentence, as a probe and an archaeology first, beside R-770's revision of note 2, which climb batch 39 already takes.

*Record defaults.* Forks X1 to X3, D1, C1 and E1, none a real fork: F-444 to F-447 and the rewritten entries state what each rung built. C.reserved.1 and E.reserved.1 to E.reserved.3 close as landed.

*Queue and PLAN lines that the landing built or made stale.* RECORD.md's list, which my grep matches line for line at `7a2a4bde82` but for `PLAN.md:509`, which the review already removed: `PLAN.md:46` (the batch's own line, to `PLAN-history.md` in its landed form); `:50` (the ladder's run again: R-1098 closed, the run still due); `:87` (R-834 "with R-1098": R-1098 closed); `:89` (varargs' run test, promoted by D, R-1098 closed); `:508` (C.worker.1, out by finding 1); `review-queue.md:15` (R-1098 among the list's rows), `:1303` (item 616's R-1098: repaired), `:1413` (item 419's home names R-1141 and R-1143: closed). At `d0ec271c73` the same lines stand at `PLAN.md:46`, `:50`, `:91`, `:93`, `:512` and `review-queue.md:15`, `:771`, `:881` (o). PLAN's "Next" (`:12`) names run 3 as to come; phase 4's step 1 is done with it.

**Step 3, FACTS:** F-433's marker; the commit stage has written the landed count, the distance and the stages' seconds (F-53, F-240). **POSITIONS:** P-182's sentence on R-1098.

**Step 4, the skills:** Part 3, items 1 and 2, for the record-landing's skill writer.

**Step 5, climb batch 39 after step 4,** so that its workers read the updated skill.

**Step 6:** this review.

**The manual and the script:** process findings 1, 3, 4 and 5.

## What I did not do

- I built nothing and ran no suite, stage, JVM or Fortress program. I changed no code, test, specification text or entry of the record. I wrote this file and its line of `INDEX.md`.
- I read the run's transcripts through scripts, the journal and the result by key, and printed none whole. For spans 1 and 2 I read the transcripts' labels, times and writes, the commits and the coordinator's messages at the bounds.
- These are by reading, not run: that the generic cover's return clause lets a wider return type through (Part 1, finding 4); that `holds` reads an unbound variable as held only in an analyzer outside the declaration (section 1, from its comment); that each uncovered header gives the same run (from the dispatch-way note); the weighing of R-1163's team refusal; the homes of Part 4.
- I did not check each rung's reported runs against its logs; the skeptics, the gather, the review and the gate did, and I cite them. I read the rungs' reports and skeptics' reports as the result and RECORD.md give them, the diffs of the source files that section 2 names, and the code lines the findings cite.
- The skill's load and the briefing's cost are rough counts by characters read. The split of the spans by purpose is by each transcript's label and times.

## The steps due before climb batch 39 is planned

1. **The landing's own steps** (`coordinator/references/batch.md`, "The landing"): step 1 is done (19 tasks swept); step 2, each decision named in one line, from section 3: forks X1 to X3, D1, C1 and E1, the workers' and skeptics' decisions, the four reserved points at their defaults, and the two items for him read as settled.
2. **The two entries of "Climb batch 38c, listed for his review" taken off his list** as no real fork (Part 1, finding 1), before anything is put to him from this run; nothing from run 3 is his to answer.
3. **The record-landing workflow for run 3** (`tools/record-landing/README.md`, with `batch: '38c'`, `base: 'bec5d583c4d0a4236250dd82b08d029f134efff4'`, `landing: '7a2a4bde825c2e3abf1cf03b3b78e7a7923d3988'`), once this review has pushed (`coordinator/BOOT.md:19`), with: homes for the rows of Part 4; the PLAN and queue lines of Part 4, the batch's line into `PLAN-history.md`; P-182's sentence; F-433's marker; R-1130 closed; the step-7 header; the skill passages of Part 3.
4. **`/home/user/fortress-base38c` removed and a base build of the landed tree made**, for the ladder.
5. **The compiled ladder run again on the landed tree** (`PLAN.md:50`, "before the batch is planned"): `compile-ladder/plan-38/probes/ladder.sh`, to see wall 1 (R-1098) gone and which wall now stops each of the 53 programs first; its result is climb batch 39's target list.
6. **Climb batch 39's list beside its target completed** (`PLAN.md:86-90`): this review's obvious errors (Part 4, "Into climb batch 39"), with the numerals rungs, the transaction rungs, R-770's follow-ups and the triage's 33 fixes already there; the planner takes the ladder's walls as the target and this list as the batch's side work (`coordinator/references/batch.md`, "The go").
7. **The batch tools from process findings 1, 3, 4 and 5**, so that climb batch 39's workers, gather and review send him only forks, price D-like rungs by measure, home every row and carry every read-only gap.
8. **His go for climb batch 39** (`coordinator/BOOT.md:13`), after its record and its Fable read.

## For the curator

Run 3 of climb batch 38 ran from 05:13 to 09:31 UTC on 8 December. In your time that is 06:13 to 10:31. It is pushed. All three tasks landed. No line of the model program changed. You gave the go for it. No decision you have made was reversed, and nothing from this run asks you to change one. This section is your review of the run.

The words that this section uses:
- **Walk** is the interpreter. The **compiled path** checks a program with the **checker**, then writes JVM bytecode with the **code generator**.
- The **one library** is the interpreter's library. The compiled path still has its own small library, the **prelude**, until the switch-over.
- An **api** is a component's interface. A **task** is one change of the run; the record calls it a rung. A **worker** does one task. A **skeptic** examines the worker's change and fixes what it finds.
- A **row** is one known defect in the ledger, the project's list of bugs. An **expected-failure test** is a test known to fail, marked so; to **promote** it is to make it a plain test once the fix lands.
- The **checker count** and the **distance** count the errors the checker finds in the one library; both stayed 0.

**What happened to the run.** Nothing went wrong. It ran in one go, with no stop, no restart and no disagreement between a worker and its skeptic. It cost 4.03M tokens in 4 hours 18 minutes, against the 5.2M and 7 hours the record expected.

**What each task fixed.** Each program is shortened from the tests that landed.

- **D. A compiled call runs the most specific declaration, whichever component declares it: five defects fixed, one left.** The checker and the code generator changed, and six lines of the one library's interface went.

      (in api Pa)  choose(s: S): String
      (in api Pb)  choose(t: T): String
                   choose(v: V): String
      s: S = Vo        (* Vo is a V, and V is both an S and a T *)
      println(choose(s))

  - Before, compiled: it ran `choose(s: S)`, the declaration the static type names, and never looked at the other interface's more specific `choose(v: V)`. Now: it runs `choose(v: V)`, as walk does, as your decision on ties asks.
  - By your decision on the export rule: a compiled `println` of a number now prints through `println(Any)`, where it died; a call of an interface's declaration that the component meets only by a wider one now runs, where it died; and a component whose wider declaration returns a wider type than the interface promises, `f(x: Object): Object` for `f(x: ZZ32): ZZ32`, is refused, since a call typed `ZZ32` could otherwise get a string.
  - Left: the same dispatch where the chosen declaration is generic, takes a variable number of arguments, is a method, or takes another number of parameters; and a call that writes its type arguments, `f[\ZZ32\](n)` beside a plain `f(x: ZZ32)`, which still runs the plain one. Each is a row with its test.

- **C. The checker reads a conditional parent only where it holds: five defects fixed.** Only the checker changed.

      trait P[\E\] extends { G[\ZZ32\] where { E extends Fine } } end
      trait Q[\E\] extends G[\String\] end
      f(x: P[\Yes\]): ZZ32 = 1        (* Yes extends Fine *)
      f(x: Q[\Yes\]): ZZ32 = 2

  - Before, compiled: refused, 'Invalid overloading of f', since the checker never saw that a `P[\Yes\]` is a `G[\ZZ32\]`, which no `G[\String\]` can be. Now: it compiles.
  - The others: an object without `value` below a `value trait` is now refused, as the specification and walk ask; `object O extends Holder[\RR64[3]\]` now compiles against the one library.
  - One default, as landed: under the old prelude only, that last form, which the prelude cannot hold anyway, now crashes the checker where it was refused with a wrong message. The prelude goes at the switch-over.

- **E. Walk's `where` clauses and evaluator: five defects fixed, one left.** Only walk changed, and the specification's export rule.

      f[\T\](x: T): ZZ32 where { T extends A } = 1
      object Ob extends B end
      println(f(Ob))

  - Before, under walk: it printed 1, though `Ob` is no `A`. Now: walk refuses it, as the checker does.
  - The others: `a[1]^2!` now runs, as the specification and the compiled path allow; an array literal inside a typed tuple is built; two generic functions whose `where` clauses differ are told apart; a generic method called outside its bound gives a type error where walk stopped with an internal one.
  - The specification now states, in its text and marked as a revision, the team's note that a component's wider function can meet an interface's narrower one where the interface covers it, as your decision asked. Its remark that this holds for methods too is not stated yet: whether the team's 2012 check left methods out on purpose is to be looked up and probed first.
  - Left: an object whose operator parameter names its own operator method; its fix is larger than one task.

**What the full check found.** No defect. The review corrected the record in five places. 3,985 tests passed. The quick microGPT check passed 7 of 7 for both programs.

**Your list from this run.** The run put two entries on it. Neither is a question for you:
- **R-1130**, a compiled-call defect that depended on the state of the caches, no longer happens at all. The worker asked whether to close the row or rewrite it. A row that records no defect is closed; how it is marked is the record's form. The coordinator closes it.
- **`ExclusionOracle`**, a class of the team's checker that nothing uses, and that reads one rule wrongly. The worker asked whether to delete it or keep it. It changes no program either way; the team deleted its own dead code as it went. The next checker task deletes it.

Neither should have reached you. The batch's sorting asked only whether a recorded decision answers an item, not whether the team's practice and plain sense do. The same test sent you all three of run 2's items, which you settled today. The record also still marks one landed rule as yours to decide, that `f[\ZZ32\](n)` names only a generic declaration's instance, though the specification, the team's checker and walk all give it; that marker, and nineteen like it, are to be checked the same way.

**The decisions that took a default.** Each can be undone.
- Under the prelude only, an abbreviated array type in an `extends` clause crashes the checker where it was refused with a wrong message.
- Walk prints values where it stopped before (`a[1]^2!` prints 1036), refuses programs it ran that break a `where` clause or the Meet Rule, and gives a type error where it stopped with an internal one.

**What the two paths still do differently after this run.**
- The four cases of the compiled dispatch above, and a call that writes its type arguments.
- Walk prefers a variable-argument declaration over a plain one, accepts two imports that break the return type rule, and runs a method call that breaks its own `where` clause; the checker refuses or runs each as the rules ask.
- The checker accepts an object expression below a value trait and a pair of numbers where an `Object` is required; walk refuses both.
- Both refuse one valid pair of generic declarations, one with a `where` clause and one without; this is to be fixed in the next batch.
- Now the same on both paths: the common cross-component call, a printed number, a call of a covered interface declaration, a `where` clause at a call, the conditional parents, a value trait's extenders.

**Climb batch 38 as a whole.** Three runs, ten tasks, all landed. They wrote 19.5M tokens against 14.7M estimated, closed 51 defects and opened 49 newly found ones, and kept the distance at 0 and the microGPT check at 7 of 7 throughout.

**The cost.** The run wrote 4.03M tokens in 4 hours 18 minutes, against the record's 5.2M and 7 hours. Its whole saving is task D, which the record priced at twice what it took. Around it: run 2's landing work cost 3.81M (4.51M with its writers and the coordinator), the preparation 1.28M, and the other work done while the run ran 3.06M, about 2.47M of it on settling the items that had been carried to you as questions.

Sources for this section:
- The tasks and the programs: `explorations/compile-ladder/climb-batch-38c/RECORD.md`; `explorations/coordinator/CLIMB-BATCH-38.md:546-596`; `ProjectFortress/compiler_tests/CrossComponentDispatch.fss`, `ProjectFortress/compiler_tests/ConditionalParentExclusionChecker.fss`, `ProjectFortress/tests/WhereBoundFunctionCallWalk.fss`.
- The gate: `explorations/compile-ladder/climb-batch-38c/gate/summary.txt`.
- Your list: `explorations/coordinator/PLAN.md:507-508` at `7a2a4bde82`; the row R-1130 in `explorations/fortress-gap-ledger.md`; `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExclusionOracle.scala:48`; Part 1, findings 1 and 2, of this review.
- The cost: section 8 of this review; `explorations/coordinator/CLIMB-BATCH-38.md:641`.
