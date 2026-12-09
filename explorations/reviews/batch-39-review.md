<!-- The combined post-batch review of climb batch 39, run 1 of the four runs of `coordinator/CLIMB-BATCH-39.md`, 17 rows in four rungs (G, the code generator's generic methods and inherited bridges; P, a dispatch method's arm for a pair; L, the library's sized scalar extension and its float reader; K, the checker's forms that C5 met), worked in one launch that two VM restarts stopped and two resumes finished, with no contest, ruling or repair, by a review worker reading only: each landed change against the decisions on record and the library's way; whether each fixed row was a defect by the team's intent, by the team's text of the lines each fix replaced and its own words on them; each decision of a worker, a skeptic, the gather, the review and the commit stage sorted, and whether the one item on his list is a real fork; what the fixes let go in FACTS, the skill, the `XXX` tests and the ledger; the count's table, the distance and step 7; the gate, microGPT and the Fable C5's walk failure with its cause and fix; the misses, the briefing's use, re-measuring and the rungs' size; the cost in three spans and the restarts' share; the routing, with homes for the rows the run opened and the rows of runs 2 to 4 whose text run 1 changed; the steps due before run 2's launch, probes A and B checked against runs 2 to 4; and a section for the curator that shows each task on small programs. -->
<!-- Base `d503b733f29d7f3df06653c40233f484219a9623` (its original tree `690f0eaa69`, climb batch 38c's landing but for one line of `Specification/appendices/changes.tex`); base build `/home/user/fortress-base39`; launched by the coordinator's Workflow call at about 23:04:20 UTC on 2026-12-08, task `whk7qfrur`, run `wf_97c3708e-7ca`; stopped by VM restarts at 00:26:05 and 04:37:03 UTC on 2026-12-09 (no rollback), resumed with `resumeFromRunId` at 00:27 (task `wxlhjthj7`) and 04:38 (task `w88wglm8o`); 17 agent launches, all on Opus, four of them killed by the restarts (journal: one `launched` line, 17 `started`, 13 `result`; the check-in file). Landed on `main` as K `412121e44a`, P `85e55f6722`, L `87057ad27f`, G `6798813cd3`, the closes `0b248f94dd`, the gather's record `a82c2b0aa6`, the review's corrections `aaa9992e9c` and the commit stage's `ed7fe1a9a3` (05:24:02), pushed at 05:24:17 (origin's reflog) with no hold. Read against the landed tree `ed7fe1a9a3` and, for PLAN, the queue, the boot note and the C5 fix, against `main` at `d5aa6ae01d`, whose commits after the landing are the coordinator's (two boot notes) and the C5 probe's (`08dc7fcc78`, merged at `53a5c5566e`). Sources: P-27, P-30, P-45, P-51, P-88, P-157, P-172, P-180, P-182; the batch record's run-1 sections, its forks (section 3), its sections 2 and 6, and the sections of runs 2 to 4; the batch folder `compile-ladder/climb-batch-39/` (RECORD.md, gate/); the rungs' REPORT.md and SKEPTIC.md; the run's result as the Workflow tool returned it (`/tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/tasks/w88wglm8o.output`, read by key); the journal and the 17 transcripts; probe A (`compile-ladder/plan-40/probes/rehearsal/REPORT.md`), probe B (`compile-ladder/plan-40/probes/loaders/REPORT.md`) and the C5 probe (`compile-ladder/plan-39/probes/c5-max/REPORT.md`); the queue triage of 2026-12-08 (`reviews/review-queue-triage-2026-12-08.md`) and climb batch 38c's review for what a real fork is. The gate's results are cited as its agent returned them and as `gate/` holds them, and were not run again. The measures are `batch-measures.py` on the run's folder, `spend.py` over the session's `subagents/` folder, its five workflow folders and the project's folder, and scratch scripts in /tmp/claude-0/s/942566632896/scratchpad/batch39/rev39/ (agents.py, calls.py, ef39.py, brief39.py, skill.py, spans39.py, coord39.py, cum.py, events.py, teamlines.py). Tokens are writes only (input plus cache creation, one count per message id). Each claim carries its kind: (o) observed, a command's output or a transcript; (c) read in the code or a text of the tree; (h) read in the history, git or the record; (i) inferred. Besides reading, this review ran those scripts, `ledger.py count` on copies of the ledger and `ledger.py landing-check`, grep, sed, diff and git. It ran no build, suite, stage, JVM or Fortress program. -->

# Climb batch 39, run 1: four of four rungs, 15 of the record's 17 rows closed and four more, 10 opened, so the open rows fell from 638 to 629; no fix took out behaviour that the team stated as its rule; no contest, ruling or repair; two VM restarts killed four launches, resumed; 5.97M written in 6 h 21 min against 4.3M and 7 hours, about 0.94M of it spent again after the restarts; the Fable C5's walk check failed at rung L's sized `MAX` through an older walk defect, fixed in C5's vocabulary 17 minutes after the push; no departure from a decision of his landed, and the one item that the run put on his list (fork K1, review-queue item 648) is no real fork

## What came up in this run

### 1. The landed changes against the decisions, rung by rung and row by row

Lines are those of `main` at `ed7fe1a9a3`, the landed tree. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`. The gather applied K, P, L, G: G, P and K share only `compile-ladder/gate/suite-compiled.tsv`, ordered by their lowest edited line (K 156, P 177, G 318), L shares no file and keeps its third place; every hunk applied cleanly (`compile-ladder/climb-batch-39/RECORD.md`, "The rungs applied, in order", "Conflicts") (h). No model line and no skill text changed: `git diff --name-only 190640f2dc ed7fe1a9a3 -- .claude explorations/run-c4/src explorations/apl/mg explorations/run-c5 ProjectFortress/LibraryBuiltin` prints nothing (o); the C5 files that `d503b733f2..ed7fe1a9a3` shows changed came in with the Fable worker's merge `c1a88c9842` before the gather (o). Outside `explorations/`, 113 files changed, 1,443 lines in and 211 out: 8 source files, the library's `FortressLibrary.fsi` and `.fss`, three of the specification and its PDF, and 99 test files (o).

**G, the code generator's generic methods and inherited bridges: seven rows, six closed, R-1280 not small; R-1351 (P's) closed on the merged tree by G's forwarding (F-455 added; F-436, F-443 and F-451 rewritten). Fork G1.**
- **1169, fixed.** `compiler_tests/NullaryBigOperatorArgument`, `one_library_tests/OneLibraryRunReductionOverArray`. A nullary operator's one operand `()` goes through `evalArg`, which pushes nothing for it, as a tuple operand already did (`compiler/codegen/CodeGen.java:6246-6267`, `forOpExpr`), G1's "a nullary operator's one operand `()` is no operand, as a function call's is" (c, h).
- **643, fixed.** `compiler_tests/InheritedGenericMethodCalledByName` (promoted). The call names the finder as the declaration names it, found among the receiver's methods, the schema's name kept as the fallback (`CodeGen.java:3375-3397`, `genericMethodFinderName`; `:8016-8017`), G1's first sentence (c).
- **1170, 1234 and 1140, fixed in one pass.** `one_library_tests/OneLibraryRunArrayMapThroughArray`, `compiler_tests/TupleBridgeThroughLaterSupertrait`, `GenericNarrowThroughLaterSupertrait`, `one_library_tests/OneLibraryRunAssertMessage` (promoted). `laterSupertraitBridges` writes, in each class but a payload object's, the generic narrowing finders and the tuple-joining bridges of the supertraits whose classes it does not extend (`CodeGen.java:1331-1379`, with `parameterTypesAtInstance` `:1381-1410` and `genericNarrowingFinder` `:1417-1431`, which the old pass now calls at `:1907`), G1's second sentence. The second worker launch repaired the first's comparison of generic declarations, which ignored their bounds and turned the team's `other_compiler_tests/GenMet5` and `GenMet6` red (`deddc90f83` on the branch), by P-45: declarations whose static parameters differ in bounds overload (c, h).
- **1281, fixed.** `compiler_tests/OverrideBridgeInheritedTarget` (promoted). The override bridge names the override at its own instance (`CodeGen.java:1287-1311`, `overrideBridges`) (c).
- **1280, not small.** Its repair is the library's: `BoundedRange2D` answering its own `every` (`Library/RangeInternals.fss:646`), settled by `Specification/basic/traits.tex:640-643`, `:678-679` (G.worker.1, G.skeptic.1); `XXXOneLibraryRunRangeEvery` holds it (h).
- **Where the forwarding does not reach yet:** a payload object's class, as `FlatString`'s, gets none of its traits' bridges, since both passes skip payload objects (R-1357, `CodeGen.java:1124`, `:5741`) (h). By reading, the pass writes generic narrowing finders, tuple-joining bridges and override bridges, and no plain narrowing bridge of a later supertrait: probe A's draft D2, `v[:] := w` on two vectors dying 'AbstractMethodError ... \=_\{_\}(TrivialOpenRange)' on the base, is neither claimed nor tested by G (i; Part 1, finding 4).
- The two team comments that G's extraction drops, "int arity = 3; // Magic number" (a dead local) and "// TODO This could be bogus, but for now, let's try it." above the receiver class, change no bytecode of the old call site: the extracted `genericNarrowingFinder` writes the same instructions with the receiver class taken from its argument (`git diff 6798813cd3^ 6798813cd3`, the hunk at `:1765`) (o).

**P, a dispatch method's arm for a pair: two rows, both closed, and R-495 and R-496 with them (F-453 added; F-376, F-378, F-136, F-273, F-443, F-449, F-450 and F-451 rewritten). Fork P1.**
- **1054, fixed.** `compiler_tests/OverloadedMethodTupleParameterCompiled` (promoted, its row's own two-member case restored by the skeptic, `1c35da5da7`), `one_library_tests/OneLibraryRunMatrixSizes`, `OneLibraryRunRankThreeArray`. `generateCall` reads the dispatch method's own descriptor; where it takes one value and the member's one parameter is a tuple, the arm tests the whole tuple and passes its elements by the tuple's typed getters (`compiler/OverloadSet.java:1451-1500`, `:1904-1907`, `pushTupleElements` `:1931-1947`); where it takes the elements, the arm reads the dispatch method's argument locals, which turns `TwoPairs`' quiet wrong 0 into 56 (P's REPORT.md, "What changed and why") (c, h). P1's default, and F-378's convention kept. The one library's matrices and rank-3 arrays now load with the verifier on (h).
- **1278, fixed.** `one_library_tests/OneLibraryRunCovariantAppend`. `armResultIsCastToRange` also casts to the dispatcher's range where the arm's return type names the arm's own static parameters (`OverloadSet.java:2102-2128`, `namesStaticParameter`), P1's second sentence. It reads the declaration's own static parameters, not a functional method's trait's, by the worker's decision ("staticParametersOf, which adds a functional method's trait parameters", not taken), and type and size references only (P's SKEPTIC.md, read in the code) (h, c). So probe A's wall 5, `MappedGenerator`'s `seq(self)` under the dispatcher `seq⟦String⟧`, whose return type names its trait's `E` and `F`, stands by reading (i; Part 1, finding 4).
- **495 and 496, fixed by the same cast.** `compiler_tests/DispatchMethodArmRungG`, `GenericBesidePlainStatic` (promoted); R-495's notes' other case, an inherited generic arm beside a plain method, is R-1354, the skeptic's (`315e6bb7d2`) (h). R-699 moved past load ('NoClassDefFoundError: P$RTTIc'); R-538's death gone, its wrong instance kept, `Box[ZZ32]` where the overloading chapter gives `Box[Number]`: a loud failure turned into walk's quiet answer, P-48's known departure, recorded on R-538 (P's SKEPTIC.md, "The failure-mode question") (h).
- Filed: R-1351 (closed by G on the merged tree, its test promoted by the gather), R-1352 (the worker's), R-1353 and R-1354 (the skeptic's) (h).

**L, the library's sized scalar extension and its float reader: three rows, two closed and R-1342 narrowed, and R-1355 filed and closed (F-454 added; F-75 and F-119 rewritten). Fork L1.**
- **1343, fixed.** `tests/StrToFloatWalk.fss`, `one_library_tests/OneLibraryRunStrToFloatExponent`. The string splits at the first `E`, else `e`; the exponent is read by `strToInt`; the mantissa's digits and the power of ten make one exact `QQ` quotient before its one `asRR64` (`Library/FortressLibrary.fss:4905-4922`) (c). P-172's reading, "the decimal's exact value rounded once" (`CLIMB-BATCH-39.md`, section 3), holds only where `QQ`'s `asRR64` rounds once: it rounds twice, `num.asRR64 / den.asRR64`, and 22 of the skeptic's 120 random 17-digit decimals read one ulp off, alike at the base and the head; R-1152, `CONTESTED`, holds it (L's SKEPTIC.md, finding 1) (h).
- **1355, filed and fixed, fork L1.** `compiler_tests/ExclusionSizedVectorScalar`. The exclusion test with bounds read a disjunct that the unifier could not solve as not empty; one whose equalities make a variable equal to a trait type that holds it, `X = T = Vec[\T,s\]`, has no solution and now reads as empty (`scala_src/types/TypeSchemaAnalyzer.scala:516`, `:529-556`, `forcesCycle`), by `traits.tex:390-395` and P-157 (c, h). An overlapping pair, `SizNeg.fss`, is still refused (h).
- **1342, its `Matrix` half landed, its `Vector` half not.** `one_library_tests/SizedScalarExtensionChecked`; `+`, `-`, `MIN` and `MAX` between a `Matrix[\T,n,m\]` and a `T`, both orders, in the api's scalar extension block and after `Matrix`'s scalar `DOT` in the component, each `cast[\Matrix[\T,n,m\]\](me.map[\T\](...))`, the form of `Matrix`'s own `+`, `-` and `scale` (`Library/FortressLibrary.fsi:2883-2890`, `Library/FortressLibrary.fss:3313-3343`), P-27's way (c). The eight at a `Vector[\T,n\]` meet P-45's surviving positional rule against the unsized block's `[\T, I extends Index\]`, so the rung left them out and the row stays `NEGATIVE-BOUNDED` with `XXXSizedScalarExtensionVectorChecked` (L's REPORT.md, section 4) (h). The record's planner's count had stopped at the exclusion refusals and never reached the positional rule (`CLIMB-BATCH-39.md`, section 9, "The probe: the sized scalar extension under the checker") (h).
- **1263, fixed.** `one_library_tests/OneLibraryRunPrintTupleFour`. The api's `String` declares `||` at tuples of four to six, as its component does (`Library/FortressLibrary.fsi:2658-2660`) (c). R-1264's library instance went with it (h).
- **A change of walk's answer that no gated test shows:** walk now chooses the sized declarations at a matrix, so `matrix[\Nm,2,2\](Nm(5)) + Nm(2)` at a program's own number type raises `CastError` at the cast, where the base's unsized block answered a plain `Array2` with the right elements (L.reserved.1, R-1356, `tests/XXXMatrixScalarOwnNumberType.fss`); the scalar `DOT` already raised there, by R-729's cause, so the bodies are the library's way (L's SKEPTIC.md, finding 2) (h). And at the Fable C5's `mr = 0 MAX m0`, the new `MAX` (`:3341-3343`) tied under walk with C5's vocabulary `MAX` (section 6) (o).
- Filed: R-1355 (closed), R-1356 (the skeptic's); R-52 retired by the gather on the skeptic's run (h).

**K, the checker's forms that C5 met: five rows, five closed (F-452 added; F-282, F-365 and F-370 rewritten). Forks K1 and K2.**
- **837, fixed.** `compiler_tests/ObjectFieldWithoutType` (promoted). An object's field without a type takes its initializer's type, by a try checker that sees the object's value parameters and the fields before it (`scala_src/typechecker/Thunker.scala:86-96`, `:131-155`, `typedFields`; `impls/Decls.scala:160-181`), by `Specification/basic/objects.tex`, "Field Declarations" (c). The skeptic's `5915177b73` covered the third site, a later field's check (h).
- **1174, fixed.** `one_library_tests/UnsizedRankTwoSubscriptAssign`. A subscripted assignment that does not check as written is tried with its subscripts nested as one tuple index, `a._[_]:=((v, (p, q)))` (`impls/Functionals.scala:1902-1962`, `subscriptAssignmentAtOneIndex`, `checkMethodInvocation`), the triage's answer to item 579 on P-156, K2's default (c, h). Its compiled run waits for R-1173: the test compiles only (h).
- **1341, fixed.** `one_library_tests/VarargsReturnFromApi`. `ApiTypeExtractor.forParams` keeps a varargs parameter as written and types the plain ones from the api's tuple (`scala_src/typechecker/ApiTypeExtractor.scala:138-158`), F-370's rule (c).
- **1339, fixed at fork K1's default.** `compiler_tests/GenericReferenceBesideGenericCall`, which links and runs since the skeptic's `7e7e41f530`. `retypedApplication` runs its candidates a second time where none counts at first, a generic candidate instantiated also by the first types of the arguments that it typed again that are calls (`impls/Functionals.scala:1309-1361`) (c). P-51 stays true: its "As built, a generic declaration of `f` is first instantiated from the other arguments" still describes the first attempt (`POSITIONS.md:50`) (c).
- **1332, fixed, a refusal.** `compiler_tests/XXXExportCoverGenericWiderReturn`, with `ExportCoverGenericSameReturn` guarding the kept cover. Where a declaration has static parameters, `returnBelow` reads the covering return type at the instance that `TypeSchemaAnalyzer.subEDsolution` gives the covered declaration's parameter types; where none is found the old answer stands (`scala_src/typechecker/ExportChecker.scala:633-664`), K2's reading and the record's, under P-182 (c, h).
- Filed: R-1349 and R-1350 (h). The gather corrected the specification sentences that K made false (`inference.tex:149-157`, `changes.tex:2521-2528`, R-1332's Effect), and the review wrote the missing box sentence, rationale and effect of the R-1339 clause (`inference.tex`, `changes.tex:2623-2633`, `:2661-2663`, `:2685-2689`) (h).

**The merged tree.** No contest, ruling or repair. The review's commit `aaa9992e9c` rewrote R-1171, R-1356 and R-1342 for what P's repair made false, the three handover lines, `PLAN.md:9`'s "No matrix ... has run", F-455's attribution in RECORD.md and `PLAN.md:55`'s R-1280 line, and re-mapped two `inference.tex` citations (the review's `fixed` list) (h). The commit stage reported the Fable C5's walk failure and held nothing, as the manual's step 0 says (h).

**What the two paths still do differently after this run** (h, i).
- Compiled: a payload object's inherited bridges (R-1357), a two-dimensional range's `every` (R-1280), a generic arm at a pair (R-1353), an inherited generic arm beside a plain method (R-1354), a list comprehension's unwrapping (R-1352), a field initializer that reads an earlier field (R-1349); by reading, `v[:] := w` (probe A's D2) and a dispatcher's arm whose return type names its trait's parameters (probe A's wall 5). Walk runs each.
- The checker refuses an object expression's untyped field (R-1350), which walk runs.
- Walk ignores the bounds of a generic method whose static argument a dotted call writes (R-1358), and stops 'Ambiguous coercion' where a generic declaration's instance matches a narrower declaration on the coercion path (the C5 probe's draft row); the compiled checker gets both right.
- Both: a `Matrix` at a program's own number type plus a number raises `CastError` (R-1356).
- Now the same, where the base differed: `SUM a` and `BIG MAX a` over an array; a vector's `+` and `-`; `map` and `ivmap` through `Array`; a matrix's write; every matrix and rank-3 array loading; `APPCOV`; `strToFloat` with an exponent; a matrix and a number keeping the size; a compiled `println` of a four- to six-tuple; an untyped field; `a[p,q] :=` on the unsized `Array` (checked); an exported varargs function without its return type; `app(half, same(v))`.

### 2. Whether each fixed row was a defect, by the team's intent

**How it was read.** The clone is not shallow (`git rev-parse --is-shallow-repository` prints `false`) (o). For each rung's commit, `teamlines.py` took every line that a hunk removed under `ProjectFortress/src`, `Library` and `Specification`, and asked whether it stands verbatim in the same file at the team's `a874948ac`; a second pass dropped the lines that the commit adds back elsewhere, as an extraction does (o). `git blame` stops at `5a68404fdf` (2012-07-19), a commit with no parent, so the older authors came from `git log --follow -S` and the team's own initials in its comments (o, h). Then the team's own words on those lines.

**The answer: no fix took out behaviour that the team stated as its rule.** Where the team said anything about a replaced line, it said the code was unfinished.
- **K's R-837** removed the team's refusal `throw TypeError.make("Must provide type for initializer " + lhs, ...)` (`a874948ac:.../Thunker.scala`), added by Tristan King on 2012-05-01 in `e1ba84e0ee`, "Better error message for missing initializer types", in place of a crash of `c.extend(lhs)` on the untyped field: a clearer message for a limit, not a rule (o, h). The team's specification says the opposite of the limit: "A field declaration in an object declaration is syntactically identical to a top-level variable declaration ... with the same meanings attached to the form of variable declarations" (`a874948ac:Specification/basic/objects.tex:275-277`) (o). For the fix.
- **K's R-1341** replaced `forParams`, under the team's class comment "Varargs types are not yet handled." and its "// Varargs type is not yet handled..." (`a874948ac:.../ApiTypeExtractor.scala:33`, `:148`) (o). For the fix.
- **K's R-1174 and R-1339** moved the team's method-invocation case into `checkMethodInvocation` unchanged; one team line, its `case` head, is not re-added (o). **K's R-1332** replaced only revival lines (o).
- **P's R-1054** replaced the team's `if (parameters.size() == 1 && oa.getDomainType(eff) instanceof TupleType)` arm and its offset line, which stand at `a874948ac:.../OverloadSet.java:1333` and `:1388` under the team's own doubts: "little dubious here, not sure we are getting the right type structures for generic methods. what about 'self'" (`:1337`, beside a "DRC" note, David Chase's initials) and "//KBN-WIP is there a cleaner way to do this?" (`:1388`, Karl Naden's) (o). For the fix. **P's R-1278** widened a revival function (o).
- **L's R-1343** replaced two team lines of `strToFloat`, `intpart = s.upto('.')` and `frac = s.beyond('.')`, now read from the mantissa; the team's function is headed "(*) Quick and dirty implementation" and read no sign and no exponent (`a874948ac:Library/FortressLibrary.fss:4192-4196`) (o). For the fix. L's third "team" line, `elif s[0] = '+' then (1, false)`, is a revival line that matches a team line of `strToInt` in the same file (i). **L's R-1355 and R-1342** replaced revival lines only (o).
- **G's rows** replaced 18 team lines of `CodeGen.java`, of which 12 return in the extracted `genericNarrowingFinder`; the six that do not are the dead `arity` local, the team's "// TODO This could be bogus, but for now, let's try it.", two declarations folded into the call, and the schema name of R-643's call, now the fallback of `genericMethodFinderName` (o; section 1). For the fix: the team marked the receiver class as a guess.

| Row | Lines the fix replaced, by text against `a874948ac` | The team's word on them |
|---|---|---|
| 837 | team: `Thunker.scala`'s refusal, `e1ba84e0ee` (2012-05-01); `Decls.scala`'s field extensions | a better message for a limit; `objects.tex:275-277` for the fix |
| 1341 | team: `ApiTypeExtractor.forParams` | "Varargs types are not yet handled.": for the fix |
| 1174, 1339 | team: the method-invocation case, moved unchanged | none |
| 1332 | revival: `ExportChecker.scala` | the revival's lines |
| 1054 | team: `OverloadSet.java`'s tuple arm and offset | "little dubious here", "is there a cleaner way": for the fix |
| 1278, 495, 496 | revival: `armResultIsCastToRange` | the revival's lines |
| 1343 | team: `strToFloat`'s split at the point | "Quick and dirty implementation": for the fix |
| 1355, 1342 | revival: `TypeSchemaAnalyzer.scala`, the scalar block | the revival's lines |
| 1169, 643, 1170, 1234, 1140, 1281 | team: `CodeGen.java`'s narrowing finder (extracted), the finder's schema name (kept as fallback) | "TODO This could be bogus": for the fix |

### 3. The decisions that landed, each in one line, sorted, and whether each is a real fork

The four kinds, as before: **(A)** it would change a decision of his, or an entry he is to decide; **(B)** a reason in the record that is no longer true; **(C)** a correction of an entry's ground that changes no decision; **(D)** a confirmation, settled by the source named. And the test for each default and each item sent to him: **fork** where, after the team's text, the library as the team wrote it, his decisions, the design's intent and plain sense, two defensible answers remain; **settled** where one remains, which makes it a fix under P-180's standing go, not his question; **the coordinator's** where it concerns the record's or the process's own form (`reviews/review-queue-triage-2026-12-08.md`, header).

**The record's forks.**
- X1, four runs; X2, what the batch takes; X3, one row at a time: (D) by the merge rule and P-180. The coordinator's, no fork of the language. X3 held: R-1280 and R-1342's `Vector` half were reported not small, each with its whole new line (h).
- G1: (D) by `traits.tex`, "Method Declarations", and the team's own forwarding of a later supertrait's declared methods (`dumpMethodChaining`). Settled.
- P1: (D) by F-378 and `overloading.tex`, "Overloading Resolution". Settled; its second sentence built for an arm's own static parameters only (section 1).
- L1: (D) by P-157 and `traits.tex:390-395`; the refusal was small and repaired (R-1355). Settled.
- K2: (D) by `objects.tex`, P-156 with the triage's item 579, F-370, and the record's reading of the cover under P-182. Settled.
- **K1 (R-1339, review-queue item 648), "the consequential fork": (A)-filed, should have been (D). Settled, no fork.** The record calls it a reading of P-51 anew (`CLIMB-BATCH-39.md:775`), the row "the curator's to decide", the gather an ask. After the sources, one answer remains. The team's specification says of an identifier that denotes a polymorphic function: "most identifier references do not include them; the static arguments are statically inferred from the context of the function call" (`Specification/basic/expressions/var-ref.tex:34-39`, the team's text at `a874948ac`), which is the passed `half` of `app(half, same(v))`. The revised inference chapter makes a declaration with static parameters applicable "if some instance of it whose static arguments satisfy their bounds is applicable to the call" (`Specification/basic/inference.tex:54-56`). P-51's own reason is "the type inference rules unified across contexts" (`POSITIONS.md:50`), and `app(half, v)` already checks. Walk runs both calls (`review-queue.md:74`), so by P-180 the refusal was the defect. Way (b), "refused, and the program writes the static argument", contradicts the team's text, P-51's ground and walk; it is not defensible (c, h). Part 1, finding 1.

**Rung G's worker** (10 decisions, the result's `decisions`).
- R-1169 through `evalArg`; R-643's finder by the declaration's name with the schema's as fallback; one pass, `laterSupertraitBridges`, for R-1170, R-1234 and R-1140; R-1140's lowest declaration the type's own: (D) by G1, the ways not taken refused for measured reasons (G's REPORT.md, "Decisions").
- The bounds repair (`deddc90f83`): (D) by P-45 and `traits.tex:583-590`; the team's `GenMet5` and `GenMet6` are the evidence.
- R-1281 at the override's own instance: (D).
- R-1280 not repaired, a library repair: (D) by X2 and X3; settled by `traits.tex:640-643`, `:678-679`, a fix for a later batch.
- R-1357 recorded, not repaired; promotions by `git mv`; the suite candidates: (D).

**Rung G's skeptic.** `38ca7961ed`: R-1280's home 2 and its line, and R-1358 filed with `tests/XXXGenericMethodWrittenBoundsWalk.fss`: (D).

**Rung P's worker** (11 decisions).
- The arm repaired, not the partition; its form read from the dispatch method's descriptor; the whole tuple's type structure; unpacking by `generalizedCastTo`; the elements arm at the dispatch method's locals: (D) by P1 and F-378; the first form's `toops` regression found by `testQuick` and repaired (`44676da5ae`).
- R-1278's cast widened to an arm's own static parameters, not its trait's: (D) for R-1278's `APPCOV`; **(C)** for the reach: probe A's wall 5 shows the trait's form on C5's loader, read in the code here, not run (Part 1, finding 4).
- R-495 and R-496 promoted, R-699 rekeyed: (D) by P-180 and X2.
- The calls at `Any` in the test; `OneLibraryRunCovariantAppend` at `Singleton[\ZZ32\]`; R-1351 and R-1352 as home 2: (D).

**Rung P's skeptic.** `1c35da5da7` (R-1054's own case restored), `315e6bb7d2` (R-1353, R-1354): (D). Its read-only finding, `namesStaticParameter` reading no `bool` or `opr` parameter: **(C)**, a probe owed with no home in `PLAN.md` (Part 4).

**Rung L's worker** (9 decisions).
- `strToFloat` through the exact `QQ` and one `asRR64`, split at the first `E` or `e`, the exponent by `strToInt`: (D) by the section and P-172; the double rounding is R-1152's (`CONTESTED`).
- R-1355 by `forcesCycle`, counting a variable only inside a static argument: (D) by L1.
- R-1342's `Vector` half left out: (D) by P-45; settled as functional methods of trait `Vector` (P-27, `Library/FortressLibrary.fss:2804-2807`), a fix for a later batch, not a fork.
- The `Matrix` half landed; its place in the scalar block; the names `me` and `other`; `SizedScalarExtensionWalk`'s matrix values corrected on its first base run: (D).

**Rung L's skeptic.** `1649403777` (the revival change's account of the team's `strToFloat`, R-1152's whole new line), `1d05fa64e8` (R-1356): (D). Its finding 2, walk's new `CastError` at a program's own number type, landed as L.reserved.1: (D) by `aggregate.tex:154-155`, the library's way. Its check of microGPT's operators grepped for `+` and `-` only, and its `head -30` cut the Fable C5's lines (calls 41 and 55 of its transcript): **(B)** for the record's measure, below.

**Rung K's worker** (11 decisions).
- R-837 through the index's `putThunk`; R-1174 at the method invocation, since the desugaring writes the assignment as a call; tried as written first, then nested; R-1341's varargs kept as written: (D) by K2.
- R-1339's second attempt only where the first counts no candidate: (D) by K1's default, itself settled.
- R-1332 at the instance that `subEDsolution` gives, the old answer where none is found: (D) by the record's reading; the generic case's runs are `XXXExportCoverGenericWiderReturn` and `ExportCoverGenericSameReturn`.
- R-1349 and R-1350 recorded, not repaired; the tests' places; the second launch's takeover; the two `NumeralType` programs added to step 7: (D).
- `SkipListTest` not a row, "the driver's link rule plus PureList's known errors": **(C)**. `PureList.fss`'s 64 errors at 63 lines, which K's fix now lets the checker reach (K.reserved.1), are known to no row: R-1159 and R-1283 hold two subscript forms only (`ledger.py find PureList --all`) (o). Part 1, finding 5.

**Rung K's skeptic.** `5915177b73`, `7e7e41f530`, `227259bb9d` (walk's half of item 579, `tests/XXXSubscriptAssignTupleIndexWalk.fss`, for run 3's rung V), `94445f8407`: (D).

**The items for him, as the gather sorted them** (RECORD.md, "Items for the curator"; `PLAN.md:376-379`). The gather gave 37 items the test of 38c's process finding 1, adopted in `1edad3218a`: 29 settled fixes, each routed to a `PLAN.md` line or done; two forms; seven reserved points at their defaults; one ask, K1 (h). **The test held for 36 of 37.** The one it let through is the record's own consequential fork, whose label the gather kept: (A)-filed, should have been (D), above.

**The reserved points, each at its default, as landed.**
- G.reserved.1 and .2, P.reserved.1 (programs that now pass compiled join step 7; R-1351 closed): (D).
- P.reserved.2 and .3 (a death moved later; `simpleBig` now dies at R-1352): (D), each with its row.
- L.reserved.1 (walk's `CastError` at a program's own number type, R-1356): (D) by the library's way and `aggregate.tex:154-155`; walk went from a right answer of the wrong type to an error, recorded.
- K.reserved.1 (the checker now reads `PureList` whole, 64 errors): (D) for the change; (C) for the errors' missing row.
- None consequential: no model line, and no library line that microGPT's programs call changes its answer at the eight number types (RECORD.md, "The reserved points filed") (h). **That last clause was false for the Fable C5's `0 MAX m0` (section 6): (B).**

**The gather.** The order K, P, L, G; the specification corrections in K's and P's commits; R-1351 promoted and closed on the merged tree, by P's settled item; R-52 retired on its skeptic's run; FACTS step 7 with no entry re-mapped; every new open row given a `PLAN.md` line; the read-only gap of P's skeptic under "Left for the coordinator": (D). 38c's process findings 4 and 5 held (h).

**The merged-diff review.** Its eleven corrections (section 1): (B) for R-1171, R-1356, R-1342, the handover lines and `PLAN.md:9`, each made false by P's repair; (C) for F-455's attribution, the missing box sentence and the re-mapped citations. "Nothing is routed to the next batch, and nothing is filed for the curator": (D) (h).

**The commit stage.** The microGPT walk check's failure reported in `microgpt-walk.1`, holding nothing: (D) by the manual's step 0 (`climb-batch-workflow.md:291`); the PDF built once, since the review's commit changed `inference.tex` and `changes.tex` after the gather's build; F-53 and F-240 by `record.py`; its note that the brief cites P-114, removed on 2026-10-13: (C), for the script's brief (h).

**The coordinator's calls in the run.** Two resumes with `resumeFromRunId`, same args, a minute after each restart; check-ins re-armed; the Fable worker's faster C5 merged before the gather's start (`c1a88c9842`, 00:32:37), by the boot note's rule; no commit on `main` between the gather's start (03:43:57) and the push (`main`'s reflog) (o, h).

**The count.** 45 marks, a line of two kinds counted in each: (A) none, the one item filed for him as (A) being (D); (B) 3; (C) 6; (D) 36 (o, a count of this section's marks). **Real forks: none.** Settled items carried as open: one (item 648).

**Whether the batch raised no question for him.** For the decisions, it held: none reverses a decision of his, and the push was not held. For his list, it nearly held: 36 of the run's 37 items were sorted right by the test that 38c's review proposed, against 0 of 5 in runs 2 and 3 of climb batch 38 (`reviews/batch-38c-review.md`, section 3). The one left is a fork that the planner labelled consequential before the run, and that no stage asked again (Part 2, process finding 2).

### 4. What the fixes let go, and the open rows

**FACTS.** The record's list "After run 1" named F-443, F-451, F-436, F-378, F-449, F-450, F-282 and F-370 (`CLIMB-BATCH-39.md`, section 6, "For the record-landing workflow"); each was rewritten in its rung's commit, and `ledger.py landing-check` finds none that states a row's status otherwise (RECORD.md, "Left for the coordinator") (h). A grep of FACTS at `ed7fe1a9a3` for the 20 rows closed or retired finds each named only as fixed or as a citation (F-449, F-450, F-451, F-453 at R-1054 and R-643; F-376 at R-495 and R-496; F-282 and F-444 at R-1332, a probe's title) (o). POSITIONS: unchanged by the batch, and no entry names a closed row (`git diff --stat d503b733f2 ed7fe1a9a3 -- explorations/coordinator/POSITIONS.md` prints nothing; grep) (o). The record's "P-27, P-41, P-51, P-157, P-180 and P-182 stay true" holds (section 1) (c).

**FACTS's size, rung by rung.** 482,203 characters at the base, 491,218 at the landing: **+9,015 (+1.9 %), 346 entries to 350** (o).
- K: +2,609. Added F-452 (1,599); F-365 +652, F-282 +186, F-370 +172.
- P: +2,080. Added F-453 (1,490); F-376 +516, F-450 +60, F-136 +48, F-449 +46, F-273 +1; F-378 −35, F-451 −39, F-443 −7.
- L: +2,294. Added F-454 (1,193); F-119 +620, F-75 +481.
- G: +2,040. Added F-455 (1,829); F-436 +202, F-451 +61; F-443 −52.
- The commit stage −4 (F-53, F-240).
- So again every rung added an entry for its fixed behaviour while 19 rows closed, the third run in a row (Part 2, process finding 5).

**The skill.** The landing changed nothing under `.claude/skills/` (o). The passage it makes false is in Part 3.

**The `XXX` tests.**
- Promoted: G's `XXXInheritedGenericMethodCalledByName`, `XXXOneLibraryRunAssertMessage`, `XXXOverrideBridgeInheritedTarget`; P's `XXXOverloadedMethodTupleParameterCompiled`, `XXXGenericBesidePlainStatic`, `XXXDispatchMethodArmRungG`; K's `XXXObjectFieldWithoutType`; the gather's `XXXOneLibraryRangeTwoDimensionSubscript` (R-1351) (o, `git diff --name-status -M`).
- New expected failures for open rows: `XXXFieldInitializerReadsEarlierField` (1349), `XXXObjectExpressionFieldWithoutType` (1350), `XXXOneLibraryListComprehension` (1352), `XXXDispatchGenericTupleArm` (1353), `XXXInheritedGenericBesidePlainMethod` (1354), `tests/XXXMatrixScalarOwnNumberType.fss` (1356), `XXXOneLibraryRunStringIndicesThroughIndexed` (1357), `tests/XXXGenericMethodWrittenBoundsWalk.fss` (1358), `XXXOneLibraryRunRangeEvery` (1280), `XXXSizedScalarExtensionVectorChecked` (1342), and `tests/XXXSubscriptAssignTupleIndexWalk.fss` for item 579's walk half (no row, by the triage); a refusal kept as an `XXX` key: `XXXExportCoverGenericWiderReturn` (1332, closed) (o, h).
- `XXXGenericInstanceReturnOnly.test:3` rekeyed, `run_out_does_not_contain=REACHED` to `run_out_contains=REACHED`: the program now loads and dies later (P.reserved.2) (o).
- `ledger.py landing-check d503b733f2` prints 'd503b733f..HEAD: no finding' on `main` today (o), as at the gather and the review (h).

**The open rows**, by `ledger.py count` on the ledger at each commit (o).
- At `690f0eaa69` (climb batch 38c's record-landing): 623 (`NEGATIVE-VERIFIED` 549, `NEGATIVE-BOUNDED` 33, `CONTESTED` 41).
- At the base `d503b733f2`: **638** (572, 37, 29), beside 130 `POSITIVE-VERIFIED`; the day's probes and triage filed R-1332 to R-1348 and moved rows between statuses.
- At the gather's start `190640f2dc`: 638, unchanged.
- At the landing `ed7fe1a9a3`: **629** (565, 35, 29), beside 129 `POSITIVE-VERIFIED`; `FIXED` 542 to 561, `RETIRED` 9 to 10.
- Closed 19: 495, 496, 643, 837, 1054, 1140, 1169, 1170, 1174, 1234, 1263, 1278, 1281, 1332, 1339, 1341, 1343, 1351, 1355; retired R-52, a positive row. Opened 10: 1349 to 1358, of which 1351 and 1355 closed in the run. Net nine fewer.
- By rung: G closed 7 (with R-1351), opened 2 (1357, 1358); P closed 4, opened 4 (1351 to 1354); L closed 3 (with R-1355), opened 2 (1355, 1356); K closed 5, opened 2 (1349, 1350). Rewritten: 538, 699, 1054 (before its close), 1152, 1171, 1264, 1280, 1342, 1356.
- Against the record, "run 1 up to 17, and L's new row where its repair lands": 15 of its 17 rows closed and L's new row, with R-495, R-496 and R-1351 beyond them; R-1280 and R-1342's `Vector` half reported not small (h).

### 5. The team's tests, the count's table, the distance and step 7

**Each line of the team's tests that a rung rewrote to keep its checked value: none.** No test file that the batch changed, renamed or removed exists at `a874948ac` (o, `git cat-file -e` on each of the 22). Of the library, the team's lines replaced are `strToFloat`'s two (section 2).

The revival's tests respelled, each read here: `compiler_tests/ObjectFieldWithoutType.test:3-6`, `compile_err_contains=Must provide type for initializer` to `compile`, `link`, `run`, `run_out_contains=PASS`, and `ObjectFieldWithoutType.fss:13-14`, a total of 6 and `sz` 5 asserted where the base's form asserted 5; `XXXGenericInstanceReturnOnly.test:3` (above); `OverloadedMethodTupleParameterCompiled.fss:5-19`, `Pairs` kept at 12 and 99, `PairsAtAny` and `TwoPairs` added; `tests/StrToFloatWalk.fss`, its comment and five asserts added, its five kept; the promotions, which drop `println("REACHED")` and rename components and keys. None masks an error that a rule asks of the earlier form (RECORD.md, "Points to report"; the review's check 8) (h, c).

**The count's table and the distance.** No row is new or risen: the landed `checker-count.txt` equals climb batch 38c's byte for byte (`diff` prints nothing), every api 0, `#total 0`, `#crash none`, `#shadow matches the tracked StaticChecker`; the summary's line is 'COUNT SAME 0, declared none' (o). The distance's table equals 38c's but for its `#seconds`, 153 (`FortressLibrary` 99) against 122 (78), and its `#machine`, a 2.10 GHz Xeon against 2.30 GHz: the stage ran in the gate's first launch beside `testFast`, before the 04:37 restart moved the VM to a 2.30 GHz host (o). 'DISTANCE SAME 0'. So no row needs tying to a rung edit. L and K ran both stages on their heads and their skeptics the count on the base and the head (the rule's exception), tables equal; G and P listed their files `STAGE_BLIND` (h). The checker's time: K's worker 128.5 s on the base and 144.6 s on the change, its skeptic 104.7 s and 112.8 s; L's worker 1 min 47.9 s and 2 min 1.3 s, its skeptic 1 min 37.4 s and 1 min 39.7 s (RECORD.md, "Points to report") (h): within the noise of a loaded machine, two rungs running beside each other (i).

**Step 7.** 'LISTED 328 PASS 328 FAIL 0 LEAVES 0 GONE 0' and 'CANDIDATES 4 JOINS 2', the joins `tests/XXXGenericMethodWrittenBoundsWalk.fss` and `tests/XXXSubscriptAssignTupleIndexWalk.fss` under the one library, each walk's expected failure that runs right compiled (o, `gate/summary.txt`). The rungs added six programs in their commits (G's three `restTest`s, P's `ReplicaTest`, K's two `NumeralType` programs) (h). The four failing candidate runs are routed by the review to R-1342's cause, R-305 twice and R-1356 (h). Climb batch 38c's finding 6, the list's false header, is fixed: its lines 8 to 10 now say that 38c's rung D listed `OverloadSingleParamUnbounded` (o). One effect for run 3: rung V's promotion of `XXXSubscriptAssignTupleIndexWalk.fss` renames a listed program (Part 4).

### 6. The gate and microGPT

**The gate, green, in two launches** on `a82c2b0aa6` (code of `0b248f94dd`, 04:04:09). The first launch (04:26:15 to 04:36:55) ran `compileAll` with both caches kept (3 s, no library order) and the distance stage, and was killed by the 04:37:03 restart in `testFast`; the second (04:37:42 to 05:17:00) kept the first's logs, ran `testFast` again whole, then `testSystem`, `testSpecData`, the 72 atomic runs, step 7 and the count stage alone, about 72 s (o, the gate's result). **0 failures in 4,047 tests in 65 suites**, against 38c's 3,985: `testFast` 2,961 in 60 suites (`CompilerJUTest` 1,994 to 2,020, `OneLibraryJUTest` 85 to 117; `ParserJUTest` 191, `OtherCompilerJUTest` 263, `LibraryJUTest` 86 unchanged), `testSystem` 956 (241, 232, 248, 235; from 952), `testSpecData` 130; 72 of 72 atomic runs; no `COUNT DOWN` or `SUITE GONE` line (o, `gate/summary.txt`). `testFast` 10 min 23 s, `testSystem` 3 min 48 s, `testSpecData` 47 s (o). The review's corrections touched only `Specification/basic/inference.tex` and `Specification/appendices/changes.tex` after `testSpecData` ran; the commit stage's `# repair-ungated` line records that the tables are of the tree before them (o).

**The demos** ran once at the gather, 52 run, 52 to their end, `Generator2Demo` among them this time; **the specification** built once at the gather and once more at the commit stage, since the review changed its text after the gather's build, no warning counted either time (h).

**microGPT's walk check** at the commit stage, on `aaa9992e9c`: C4 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' (38 s), the APL program the same (45 s), **the Fable C5 'rc=1 secs=27' with no `VERDICT` line**: its loader and corpus checks passed, then 'ProgramError: explorations/run-c5/fable/src/MicroGpt.fss:45:68: Ambiguous coercion, args = (0: ZZ32,__DefaultMatrix[\RR64,16,64\])' at `mr = 0 MAX m0` (o, the result's `microgptWalk`; `gate/summary.txt`, whose three `# microgpt-walk` lines name no program).
- **The change that made it, by `git blame`:** `Library/FortressLibrary.fss:3341-3343`, `opr MAX[\ T extends { Number, MultiplicativeRing[\T\], StandardMax[\T\] }, nat n, nat m \](other : T, me : Matrix[\T,n,m\])`, is rung L's `87057ad27f` (Claude, 2026-12-09 03:53:03) (o). The model line is older: `MicroGpt.fss:45` is `45723f7394` (2026-12-08 20:42), C5's vocabulary `MAX` at `lib/ArrayAlgebra.fss:23` is `e4ecbb8310` (20:30), and both stood at the base `d503b733f2` (o, `git blame`; `git show d503b733f2:...`). So the Fable C5, in the walk check since `fdf26a6c05` (22:34, before the launch), would have failed on rung L's branch as on the merged tree (i).
- **Its cause, by the C5 probe** (`compile-ladder/plan-39/probes/c5-max/REPORT.md`, "In short", sections 3 and 8) (h): at `0 MAX m0` no declaration takes the numeral at its default, so walk tries the declarations applicable by coercion, and there it compares their instances at the call, not the parameter types they declare. The library's new `MAX`, instantiated at `RR64, 16, 64`, has exactly the parameter types of C5's own at `16, 64`, so neither is more specific: 'Ambiguous coercion'. By the declared types, C5's lies strictly inside the library's and should run (`Specification/basic/conversions-coercions.tex:540-543`, P-46). The defect is walk's and older than the batch: the probe's library-free `CoercedTieBox.fss` ties on the base too, and the code is the revival's (`interpreter/evaluator/values/OverloadedFunction.java:2747-2832`, `bestMatchWithCoercion` and `mostSpecificThroughOthers`, `b628871a26` of 2026-09-26 and `b190b8eb25` of 2026-11-16, by `git blame`) (o).
- **The fix, on `main` at `53a5c5566e`** (`08dc7fcc78`, merged 05:41:41, 17 minutes after the push): C5's vocabulary drops its `MAX` between a number and a `Matrix`, which P-88 leaves to the library's scalar-extension block and which the library now holds; two vocabulary lines, no model line; `mg-run.sh` then printed 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' for C4 (60 s), the APL program (68 s) and C5 (58 s), and the compiled checker's count over C5's form stays 0 (the probe's section 7) (h). Walk's defect is the probe's draft row, not filed (section 8 of its report; Part 4).
- **How the batch missed it.** The record's measure for L names "microGPT's `v + c` and `c - v`" and "the quick checks are the cover" (`CLIMB-BATCH-39.md:707`), written before the Fable C5 joined the check at 22:34; L's reserved point checked the `Vector` operators only ('v-max 0.0 0.0 vector true', no `Vector` declaration landed); L's skeptic grepped the three programs for `+` and `-` (calls 41 and 55 of its transcript, `head -30` cutting C5's lines); and the manual has no rung run the check (`climb-batch-workflow.md:47`) and the commit stage's check hold nothing (`:291`) (o, h). The cover worked as designed: it caught the failure, after the landing (i). Part 2, process finding 1.

### 7. Misses, the briefing, re-measuring, and the rungs' size

**Misses** are listed by kind in Part 2: 7 found inside the batch (1574 to 1580), 1 at the commit stage (1581), 8 by this review (1582 to 1589).

**The expected-failure rule, rung by rung** (`ef39.py`; call ids are the last six characters) (o).
- G: `e3SaCs` (23:10:06), its `Expected failure:` echoed for its four tests, before the first edit (23:12:46) and build (23:12:58).
- K: `63Jc5W` (23:12:15), 'ObjectFieldWithoutType red at its compile case', before the first edit (23:13:55) and build (23:14:31).
- L: `TbKEUL` (00:45:18), `StrToFloatWalk` red, 'FAIL: a RR64: 4.760494799422895 =/= a RR64: 4.760494799422893E-5', before the first edit (00:50:11) and build (00:53:25).
- P: `oFHHQH` (01:49:49), `OverloadedMethodTupleParameterCompiled` red with 'VerifyError, Bad local variable type', before the first edit (01:54:15) and build (01:54:32).
- G's and K's second launches took over red runs made by their first (G's REPORT.md, "Two launches"; K's REPORT.md, opening). **Four of four held,** the eleventh batch running.

**The briefing's use.** **10 of 10 briefed launches read their briefing; none in its first turn**, each of which loaded the skill (o, `brief39.py`). When, by call and seconds after the start: skeptic P at 4, 8 s; skeptic L at 15, 29 s; skeptic G at 17, 33 s; rung P at 16, 37 s; skeptic K at 17, 38 s; rung G's first launch at 19, 48 s; rung K's first at 20, 53 s; rung L at 20, 55 s; rung G's second at 36, 112 s and rung K's second at 39, 120 s, each after reading its first launch's work. **Its cost: about 177K by the tool's own counts (29.3K twice, 23.9K, 23.8K, 14.5K, 13.4K twice, 12.1K, 9.5K, 7.9K), 3.0 % of the run's writes,** against 38c's 143K and 3.6 % (o).

**Re-measuring: a build, a suite or a measurement on a code state that another stage ran.**
- **None beyond the rule's exception and the restarts.** Each worker ran its tracks once on its final code; K's second launch confirmed its build current (`ant compileAll`, 'Caches ... kept') and ran only the compiled suite, whose log was empty; G's second ran only the cut half of R-1281's run again, then new work; the skeptics of K and L ran the count stage on the base build and the head, the allowed exception; the skeptics of P and G built nothing; the gather built once (58 s) and ran the library order once; the gate built nothing new (3 s, caches kept); the commit stage built the PDF once, on text that the review had changed after the gather's build (o, h).
- **By design, not a repeat:** the gather ran each rung's own tests on the merged tree, and the gate the whole tracks on the same code (RECORD.md, "No whole track ran") (h).
- **Lost to the restarts:** the gate's first `testFast`, cut after about ten minutes and run again whole; the review's first ten minutes, redone (section 9) (o).
- **Builds per worker** (`batch-measures.py`): P 4; K 5 and 1; G 6 and 1; L 1 and one library order (o).
- **Four calls refused** (`events.py`) (o): rung K at 23:18:15 and rung G at 23:22:13, removals refused by the built-in check; rung P at 02:19:24, `ledger.py note 1234 ...` on G's row, refused by the auto-mode classifier as 'Destructive or Unwanted Actions'; rung G's second launch at 01:00:56, a `sleep 45` blocked. Each went on another way.

**The rungs' size, worker with skeptic, per row of the section** (o, `agents.py`).
- G 1,352K and 183.4 agent-minutes (its worker 81.6 and 79.8, its skeptic 22.0), 7 rows: 193K and 26.2 a row.
- P 954K and 117.2, 2 rows: 477K and 58.6 a row; per row closed (4, with R-495 and R-496): 238K.
- L 840K and 105.9, 3 rows: 280K and 35.3 a row.
- K 1,123K and 120.8 (81.6, 15.1 and 24.1), 5 rows: 225K and 24.2 a row.
- **The four: 4.27M and 527 agent-minutes for 17 rows, 251K and 31.0 agent-minutes a row, against the record's "about 150 thousand a small row and 250 thousand a row that needs a trace"** (`CLIMB-BATCH-39.md:752`); per row closed (19): 225K and 27.8 minutes. Less the two takeovers (G's 258K, K's 228K): 3.78M, 222K a row.
- **The skeptics cost 397K to 425K each, 1.64M, 27.4 % of the run, whatever their rung's rows;** the workers 136K a row (G), 140K (K, both launches), 147K (L) and 269K (P) (o). Part 2, process finding 4.
- The rung stage's clock: 4 h 39.6 min (23:04:23 to 03:43:57), a row every 16.4 minutes, against the record's likely figure, "about 4 hours 30 minutes with the skeptics' share", with at most two agents at a time (o, h).

### 8. The cost in three spans

Each span is `spend.py` from its start less `spend.py` from its end, over the session's `subagents/` folder, its five workflow folders (`wf_a85d06bd-d57`, `wf_512a26b1-af0`, `wf_5a58cec1-c1c`, `wf_303e7767-6a4`, `wf_97c3708e-7ca`) and the project's folder, so a transcript counts in the span where it last changed; `spend.py` leaves out the coordinator's own transcript, and this review's and the C5 probe's transcripts, which change after every bound, count in each and cancel (o). Printed totals: 26.75M from 09:30:38, 21.85M from 12:15:35, 10.01M from 23:04:20, 0.60M from 05:24:02; per transcript, summed without this review's: 4,899K, 11,847K and 9,407K (`spans39.py`) (o). Two other project folders hold headless writers that these folders miss (`-home-user-fortress-landing-38c`, `-home-user-fortress-skills-1207`), and the coordinator's own writes are counted apart by message time (`coord39.py`); both are given beside each span.

- **Span 1, climb batch 38c's landing work, 09:30:38 (`7a2a4bde82`) to 12:15:35 (`48bdd552ed`, its revival page): 4.90M** (o). Beside it, the record-landing's two headless skill writers in `-home-user-fortress-landing-38c` (572K) and the coordinator's 382K over 106 messages: **5.85M in all.**
  - Run 3's commit agent's tail, 130K (last changed 09:31:30).
  - Run 3's post-batch review, 503K (09:32:50 to 09:56:32).
  - The morning triage's and numerals audit's application to the record, 223K (09:39 to 09:50): the day's other work.
  - **The record-landing workflow `wf_303e7767-6a4`, 09:56:42 to 12:13:49: 3.88M** in its 25 agents (sort 497K, check 446K, page 435K, the two judges 292K and 163K, admission 271K, quiz author 179K, preserve 142K, the two quiz readers 137K and 138K, the cold reads 132K and 98K, skill cold read 99K, the quiz graders 68K and 89K, the writes 78K and 76K, the fixes 78K and 77K, land 79K, revival page 78K, push 77K, skill writer 70K, reread 61K, skill fixes 16K), with its headless writers 739K (167K in the project's folder, 572K beside): **4.62M.**
  - So run 3's landing cost 5.12M without its commit agent's tail and the coordinator, against run 2's 4.37M and run 1's 5.05M (`reviews/batch-38c-review.md`, section 8); the stages that run 2's landing workflow did not have (preserve, the quiz author, two quiz readers and graders, reread) wrote 0.81M of it (o, by label).
- **Span 2, the preparation, 12:15:35 to 23:04:20.0, 10 h 49 min: 11.84M** (o), with the writers beside (312K) and the coordinator's 1.62M over 713 messages: 13.78M. The span holds 180 commits, 68 of them to the boot note and 35 under `.claude/skills` (o, `git log`); `git log -p -- explorations/coordinator/BOOT.md` over it reads as a day of the curator's asks, of which climb batch 39 is one thread (h). By transcript label and time (i):
  - **Climb batch 39's plan and its inputs, 4.63M:** the planner 2,425K (19:35 to 21:18, its amendment to four runs included), the Fable review 699K (`034fe6cc`, 20:14 to 21:33, two passes), the base build and the ladder 235K, the owed-rows probe 259K, the static-hyperparameters probe 583K and its merge 156K, the three owed probes 271K.
  - **The batch's process before the launch, 0.63M:** the journal fallback removed 384K (`346449d185`); the Fable C5 put in the walk check 247K (`fdf26a6c05`).
  - **Follow-ups of climb batch 38c's review, 0.84M:** the batch tools from its process findings 255K (`1edad3218a`), the sweep of FACTS's open-choice markers 265K, the record worker that applied it and the probes 319K.
  - **The two C5 drafts, 1.08M here:** the Opus draft 602K (18:31 to 19:47), the Fable C5's page 252K, two scouts on C4's flat layout 230K; the Fable worker's own 2.55M, written in this span by message time, counts in span 3.
  - **The report-file analysis, 0.55M:** the trace 45K, the scout 198K, the Opus analyst 108K, two cold reads 199K.
  - **The skill changes and their pages, 4.02M with the writers beside:** four page updates (506K, 663K, 376K, 405K), the register regression's trace 241K, the lint's register check 229K, the change records compared 175K, the push command's scout 158K, eleven cold reads and rewrites, the skill writer `4ec4cbea` 90K and three more beside.
  - **Side tasks, 0.20M:** R-834's split 101K and C5's draft rows filed 101K; and the coordinator's session after a /clear at 14:45 (`0c5c7bff`), 209K.
  - So about **5.26M of the span is climb batch 39's preparation** (its plan, its inputs and the two process changes), against climb batch 38c's 1.28M; its four-run record and the Fable review's two passes are most of it. The other 8.5M is the day's other work (i).
- **Span 3, the run, 23:04:20 to `ed7fe1a9a3` at 05:24:02: 9.41M** (o), with the coordinator's 87K over 84 messages.
  - **The batch: 5.97M with its commit agent** (147K, last changed 05:25:12): 5.82M in the span (`batch-measures.py`) (o).
  - **Other work that ended in the span, counted apart: 3.59M.** The Fable worker on C5's speed 2,809K (`a9133cc9`, 19:59 to 00:32, its revival at 22:38 included), probe A 496K (22:33 to 00:20), probe B 278K (22:33 to 23:14). By message time, 3.11M of the three was written before the launch (`coord39.py`) (o).
  - **The restarts' share.** The four launches that the restarts killed wrote 1.45M, 24 % of the run: rung G's first 478K, rung K's first 469K, the gate's first 108K, the review's first 398K (o). Most of the rungs' work survived: G's five commits and R-1281's edit, K's six commits, stages and tracks, the gate's build check and distance stage (h). **Spent again: about 0.94M, 16 % of the run:** the review's first launch whole (398K, no commit, its scratch not taken over), rung G's second launch to its first new run (258K over 35 messages, 00:27:00 to 00:29:50, reading the first's transcript and logs), rung K's second launch (228K, whose new work was the compiled suite and the report), and the gate's second to its restart of `testFast` (56K, to 04:40) (o, `cum.py`; i for what counts as new work).

So climb batch 38c's landing cost 4.90M (5.85M with its writers and the coordinator), the preparation 11.84M, of which about 5.26M is the batch's, and the run 9.41M in its span, of which 5.97M is the batch.

**By role, the whole run** (writes, then share; `batch-measures.py`) (o): rung workers (6 launches) 2.63M, 44.1 %; skeptics (4) 1.64M, 27.4 %; review (2) 802K, 13.4 %; gather 490K, 8.2 %; gate (2) 197K, 3.3 %; commit 147K, 2.5 %; disk 66K, 1.1 %. First calls 963K, 16.1 %, 9 cold. No cache refill, no refusal cycle. Every agent ran on Opus.

**Against the record:** "Run 1: about 4.3 million tokens written, 5.5 million with the reserve. The range is 3.4 to 6.5 million. About 7 hours, 9 hours with the reserve; 11 if the table's minutes hold." (`CLIMB-BATCH-39.md:743`) (h). **5.97M: 39 % over the estimate, 9 % over it with the reserve, inside the range; 6 h 21 min (23:04:20 to the commit stage's last record, 05:25:12), 9 % under 7 hours.** Less the restarts' 0.94M, 5.03M, 17 % over. By part (o): the rungs with their skeptics 4.27M against "about 3.0 million" (G 1.35M against 1.1M, P 0.95M against 0.5M, L 0.84M against 0.6M, K 1.12M against 0.8M); the fixed roles 1.70M against "about 1.3 million" (gather 490K against 485K, review 802K against 457K, gate 197K against 145K, commit 147K against 130K, disk 66K against 66K), 1.20M without the killed launches; the reserve for rulings, repairs and gates, 1.2M, unused, the restarts taking its place. The miss is the skeptics' price, set inside a per-row rate though it does not scale with rows (section 7; Part 2, process finding 4) (i).

### 9. Events

**Two VM restarts, neither rolling the disk back** (the check-in file; `uptime -s` prints `2026-12-09 04:37:03`) (o, h).
- **00:26:05.** It killed rungs G and K mid-work (both transcripts last at 00:25:57) and the Fable worker; the coordinator resumed the run with `resumeFromRunId` at 00:27, same args, and the Fable worker by `SendMessage`. G's second launch started at 00:26:59, K's at 00:27:00, each finding its first's commits and logs by the brief's rule and saying so in its report (o, h).
- **04:37:03.** It killed the gate (after `compileAll`, the distance stage and part of `testFast`) and the merged-diff review (no commit, its scratch in `tmp/review39`), after the gather had committed `412121e44a..a82c2b0aa6` locally; resumed at 04:38; the gate's second launch started at 04:37:42 and the review's at 04:37:44 (o, h). The machine came back on a 2.30 GHz Xeon, from 2.10 GHz (`gate/summary.txt`, `gate/distance.txt`) (o).
- The journal holds one `launched` line, 17 `started` and 13 `result` lines: the four killed launches have no result (o).

**No commit other than the batch's fell between the gather's start and the push.** The gather started at 03:43:57 from `190640f2dc` (00:32:59); `main`'s reflog from then holds only the batch's seven commits and one amend of the commit stage's, before its push (`22fb83bb1e` to `ed7fe1a9a3`); `origin/main` moved to `ed7fe1a9a3` at 05:24:17 (o). The coordinator's commits during the rung stage (probes A and B, the Fable worker's merge, boot notes) came before the gather and touched no file a rung wrote (h).

**Four tool calls were refused** (section 7). **No agent received text from outside its brief:** no '<agent-message', 'Another Claude session' or 'sent a message while you were working' stands in any of the 17 transcripts (o, `events.py`). No foreground call ran past 250 s (o). **After the landing**, the C5 probe found and fixed the walk failure (section 6), merged at 05:41:41 (o).

## Part 1. Conformance

No departure from a decision of the curator's landed. Every fix builds its fork's default within the decisions it names; where a default could not be built whole (L1's sixteen declarations, of which P-45's positional rule refuses the eight at a `Vector`; G1's forwarding, which leaves a payload object and the plain narrowing bridges; P1's cast, which reads an arm's own static parameters only; R-1280's library repair), the rung reported the row not small, filed the case as a row, or left it by its decision. **No finding changes a decision of his or an entry he is to decide.** The one item on his list is no question for him (finding 1).

### Findings for the record, with no decision of his changed

1. **Fork K1, review-queue item 648, is no real fork** (section 3). The team's text infers the static arguments of an identifier that denotes a polymorphic function "from the context of the function call" (`Specification/basic/expressions/var-ref.tex:34-39`, as at `a874948ac`), the revised chapter makes a generic declaration applicable where some instance is (`inference.tex:54-56`), P-51 asks for one inference rule across contexts, and walk runs the call, so by P-180 the refusal was the defect. The batch built the one answer. The record's section 2 says "None waits" of his forks (`CLIMB-BATCH-39.md:737`), yet item 648 stands at the queue's head (`review-queue.md:20`, `:74-80`) and in `PLAN.md:376-379` as an ask. Owed: item 648 recorded as landed right and settled, and taken off his list, in the record-landing; R-1339 is closed already (A-filed, should have been D).
2. **The Fable C5's walk check failed on the landed tree, and its cause is walk's** (section 6). Rung L's sized `MAX` met C5's own vocabulary `MAX` at `0 MAX m0`; walk's coercion path compares instances, not declared types, and tied them, against `conversions-coercions.tex:540-543` and P-46. The fix in C5's vocabulary (`53a5c5566e`) follows P-88 and P-27 and changes no model line. Owed: walk's draft row filed (the probe's section 8), its repair routed (Part 4: rung V of run 3), and two warnings carried. First, the probe's own: C5's vocabulary `+` and `-` at a `Vector` will tie the same way when R-1342's `Vector` half lands, until walk is repaired, so that change also drops them (P-88) or follows walk's repair (`c5-max/REPORT.md`, section 16). Second, RECORD.md's "no line of the library that microGPT's three programs call changes its answer at the eight number types" ("The reserved points filed") was false for C5 at the landing (B).
3. **The record's steps for run 2's launch hold two stale figures.** "then steps 6 to 8 with 5.5 GiB free and check-ins for about 8 hours" (`CLIMB-BATCH-39.md:1449`) is run 2's first plan, S alone; the amendment made run 2 four rungs, and the record's own rule is "1.5 GiB a rung plus 4 GiB: 10 GiB for each run" (section 2, "Cost and time"). Its estimate is "About 8 hours, 10 with the reserve; 12 if the table's minutes hold", and this run's rungs came in 42 % over their price (section 8). Owed: 10 GiB free, and check-ins to about 12 hours (B).
4. **Probe A's two widenings did not reach run 1, and both walls stand by reading.** Probe A reported at 00:19 (`299d31c9ab`), while G and K worked; its section 7 asked that "rung G's forwarding must also carry the plain narrowing bridges (draft D2: every whole-array assignment `v[:] := e` dies without it), and rung P's R-1278 cast must cover an arm whose return type names its trait's static parameters (wall 5: every `seq` of an array of strings)". G's pass writes generic narrowing finders, tuple-joining bridges and override bridges (G's REPORT.md, items 3 to 6), and P read the arm's own static parameters by choice (section 1). D2 kills C5's Adam (`MicroGpt.fss:70`, `m[:] := ...`) and wall 5 its loader's `seq(names)` (probe A, walls 5 and 9). Neither has a row: R-1278 is closed and D2 is a draft. Owed: each run on run 2's base build, filed as a row if it reproduces (`a0cfc66722`'s rule: a draft row from a run on another commit is run again on the tree before it is filed), and a home (Part 4) (C).
5. **Three items have no home in `PLAN.md` or the queue:** `Library/PureList.fss`'s 64 errors at 63 lines, which K's fix lets the checker reach (K.reserved.1; K's REPORT.md:32-41), known to no row; P's skeptic's read-only gap, `namesStaticParameter` reading no `bool` or `opr` parameter, its probe owed (RECORD.md, "Left for the coordinator"); and K's form item, the compiled suite's driver linking only programs that import a `test_library` helper (`compile-ladder/repair-r1-atomic-static/run-subset.sh:91-96`). A grep of both files for `PureList`'s errors, `namesStaticParameter`, `SkipListTest` and `run-subset` finds nothing (o) (C).
6. **Run 3's rung V asks for a test that run 1 wrote.** V's step 6 says "The test: `tests/SubscriptAssignTupleIndexWalk.fss`, `Cells[5, 6] := 7` ... refused on the base" (`CLIMB-BATCH-39.md:1139`). K's skeptic wrote it as the expected failure `tests/XXXSubscriptAssignTupleIndexWalk.fss` (`227259bb9d`), and the gate's step 7 listed it under the one library (`suite-compiled.tsv`, JOINS). Owed: V's step 6 promotes it, and its list line follows the rename (B).
7. **Run 1 moved line citations in six later sections; the record's re-read list names S's files only.** Its section 6 names `CodeGen.java` and `OverloadSet.java` for run 2 (`CLIMB-BATCH-39.md:1449`). Moved (o, `git show` at both commits): S's `CodeGen.java:4241-4307` (`forFnExpr`, now `:4397`), `:1920-1936` (`apiDeclarationAbove`, now `:2040`), `OverloadSet.java:1776-1840` (+23), `changes.tex:6688` (+20) and `inference.tex:508` (+7); N's `impls/Functionals.scala:1454-1651` (+9) and `changes.tex:5679` (+20); W's `changes.tex:5629` (+20) and `inference.tex:502` (+7); B's `Library/FortressLibrary.fsi:2728-2729` (now `:2731-2732`); O's `scala_src/types/TypeSchemaAnalyzer.scala:533-538` (`meetEmptyWithBounds`, now `:563-568`) and `changes.tex:3257` (+20); A's `changes.tex:3438-3446`, `:4139` and `:6842` (+18 to +20). The briefing keys name members and words, so they hold (c). Section 4's preamble already asks each run to read its citations again (C).
8. **Rung L made walk worse at a program's own number type, recorded.** Walk answered `matrix[\Nm,2,2\](Nm(5)) + Nm(2)` with the right elements as a plain `Array2`, and now raises `CastError`; the cause is R-729's, the factories building a plain array at such a type, and `aggregate.tex:154-155` settles the repair (L's SKEPTIC.md, finding 2; R-1356) (h). No model or team program reaches it (the 20 matrix tests of `tests/`, 'OK (20 tests)') (h). It is a fix under P-180, not a question (D).
9. **Rung P's cast turned R-538's loud failure into walk's quiet answer.** `XXXGenericInstanceUnfixed` now answers `Box[\ZZ32\]`, the value's instance, where the overloading chapter gives `Box[\Number\]`; walk gives the same, P-48's known departure; R-538 stays open with its line rewritten (P's SKEPTIC.md, "The failure-mode question") (h). Recorded so that a later reader does not take the quiet value for a fix (D).

### Corrections owed in the record

- **The review queue and `PLAN.md`:** item 648 recorded as landed right and settled, and its entry out of "Climb batch 39, listed for his review" (`PLAN.md:376-379`) (finding 1). The lines that name a closed row, RECORD.md's list, which my grep matches line for line on `main` today: `PLAN.md:46`, `:47`, `:55`, `:94`, `:95`, `:96`, `:98`, `:111`, `:132`, `:379`; `review-queue.md:20`, `:74`, `:78`, `:398`, `:497`, `:541` (o). `PLAN.md:9`'s "both programs 7 of 7 at every landing", now three programs, and C5's failure at this landing fixed after it.
- **The ledger:** the C5 probe's draft row; probe A's D2 and wall 5's form, and probe B's draft row, each after its run on the landed tree; a row for `PureList`'s errors; notes for R-1173 (probe A's growing `List`, probe B's `FileGenerator`), R-1279 and R-1300 (probe A, walls 7 and 8) (findings 2, 4, 5; Part 4).
- **The batch record:** run 2's disk and check-in figures (finding 3); V's step 6 (finding 6); the moved citations (finding 7); S's section as Part 4 gives it.
- **FACTS:** none owed by this run; the C5 probe proposes two entries (its section 12), for the record-landing to weigh.
- **The skills:** Part 3.

## Part 2. Did the practice hold

### The practice's measures, the last five runs

(B37 run 2; B38 run 1; B38 run 2; B38 run 3; B39 run 1.) The figures before B39 run 1 are `reviews/batch-38c-review.md`'s, Part 2 (h); B39 run 1's are this review's (o).
- Written: 3.14M; 6.35M; 9.12M; 4.03M; 5.97M.
- The tier: Opus each; B38 run 1's second ruling on Fable; then Opus.
- Launches lost to restarts or the disk: 2 killed by a process stop, relaunched; 2 killed by VM restarts, resumed; 2 killed by the coordinator's stop after a /clear, a container rebuild, 2 killed by a VM restart; 0; 4 killed by two VM restarts, resumed, about 0.94M spent again.
- Per landed rung: 0.79M; 1.59M; 2.28M; 1.34M; 1.49M.
- Rows closed against rows opened: 26 against 7; 18 against 20; 18 against 19; 15 against 10; 19 against 10.
- Written per row closed: 0.12M; 0.35M; 0.51M; 0.27M; 0.31M.
- First calls: 0.85M, 8 cold; 1.25M, 13 cold; 1.62M, 14 cold; 0.71M, 7 cold; 0.96M, 9 cold.
- Cache refills: 0 each time.
- Refusal cycles: 1 rung (N), 91K; 0; 1 rung (T), 215K; 0; 0.
- Rulings and repairs on the merged tree: 0; 1.54M, two rulings, two repairs, two more gates; 0; 0; 0.
- Skeptic fix commits (defects of the change): 6 (2); 14 (5); 23 (5); 13 (5); 9 (0). This run's two defects of a change were caught by the workers' own `testQuick` (G's bounds, P's first arm), not by their skeptics.
- Distance: 0 each time.
- Count stage at the gate: about 110 s, alone; about 109 s; about 75 s, on another JDK; about 68 s; about 72 s, alone.
- Distance stage at the gate: 199 s; 169 s; 190 s; 122 s, beside `testFast`, on a 2.30 GHz Xeon; 153 s, beside `testFast`, on a 2.10 GHz Xeon.
- Skill's load: about 18 %; about 15 %; about 9.5 %; 12.7 %; 2.08M characters read, about 0.86M tokens at 2.41 characters a token, 14.4 % (`skill.py`); `revival-changes.md` read whole by 13 of 17 launches, all but the two gates, the commit stage and the disk check.
- Briefing, estimated: 4.1 %; 2.7 %; 2.4 %; 3.6 %; 3.0 %.
- The statement of the expected failure in the call that first runs a test: 4 of 4; 4 of 4; 4 of 4; 3 of 3; 4 of 4.
- microGPT's walk check: 7 of 7 both, four times; C4 and the APL program 7 of 7, the Fable C5 stopped after 2 checks, 7 of 7 again after its vocabulary fix (`53a5c5566e`).
- Items put on his list that are no real fork: 2 of 2 (B38 run 3); 1 of 1 here, and 36 of 37 items sorted right.

### Process findings

Numbered for the coordinator, who improves the batch script and the practice from them between batches.

1. **A model program's check reaches no rung that changes what the model calls** (section 6; Part 1, finding 2). The record priced L's effect on microGPT by C4's `v + c` (`CLIMB-BATCH-39.md:707`) before the Fable C5 joined the check (22:34); L's skeptic grepped for `+` and `-`; the manual forbids a rung's microGPT check (`climb-batch-workflow.md:47`) and lets the commit stage's check hold nothing (`:291`). The cost this time: a landing with a red model check, the C5 probe (318K written) and its fix, and a false sentence in RECORD.md's reserved points. Proposed (mine): the planner greps each operator that a library rung adds against the three programs and their vocabularies, as the C5 probe's section 14 proposes; and where a rung's section names microGPT among its reserved points, its skeptic runs `mg-run.sh` once on the rung's head, an exception like the count stage's, at P-30's minute and about 20K tokens.
2. **The record's own forks escape the test that sends an item to him** (Part 1, finding 1). 36 of the run's 37 items were sorted right by the test of 38c's finding 1; the one let through is K1, which the planner labelled consequential and the Fable review and the gather kept. Proposed (mine): the planner and the Fable review give each fork they call consequential the triage's test, the team's text first; a fork whose other way contradicts the team's text and walk is settled under P-180 and is no queue item.
3. **A killed review starts from nothing.** The review's first launch wrote 398K and left only scratch, which its second launch did not take; a killed rung, by contrast, left commits that its second launch took over for 258K and 228K (section 8). Three of the last five runs lost launches to restarts. Proposed (mine): the review keeps its findings in a file under `tmp/` as it checks, and the brief's rule for an earlier launch of the same role covers the review and the gate as it covers a rung, so a second launch reads that file before it starts again.
4. **A skeptic costs about 400K whatever its rung's rows.** This run's four cost 397K to 425K; the workers 136K to 147K a row, and P's 269K for the model's first wall (section 7). The record priced rungs with their skeptics at 150K to 250K a row (`CLIMB-BATCH-39.md:752`), which fits five-row rungs and misses two-row ones by half: P cost 954K against 0.5M. Proposed (mine): price a rung as its worker's rows at about 140K each, more for a traced wall, plus a skeptic at about 400K. By that rule run 2's B, four rows, is about 1.0M against the record's 0.4M, and its whole run nearer 7M than 5.5M; W's fourteen rows are one mechanism and need their own estimate (i).
5. **Fixed defects still grow FACTS:** +9,015 characters while 19 rows closed, each rung adding an entry, F-455 alone 1,829 characters (38c's process finding 6; 38b's 7; 38's 8; not adopted).
6. **The gate's summary names no program in its walk-check lines.** The failing C5 shows only as '# microgpt-walk rc=1 secs=27' (`gate/summary.txt`); the program's name is in the result's prose only (o). Proposed: the commit stage writes each line with its program's name.
7. **The re-read of a later run's citations is a search.** Run 1 moved line citations in six later sections, four of them outside the files that the record's section 6 names (Part 1, finding 7). Proposed (mine): `check39.js --run N` lists each `file:line` of the run's sections in a file that an earlier run's commits touched, with the member it names, so the coordinator's re-read starts from a list.
8. **Of 38c's process findings:** 1 adopted (`1edad3218a`) and held for 36 of 37 items (finding 2 above); 3 adopted in form, the record pricing a traced wall at 250K, and missed by the skeptics' share (finding 4); 4 held, every new open row has a `PLAN.md` line (RECORD.md, "Left for the coordinator"); 5 held in RECORD.md, but its item reached no `PLAN.md` line (Part 1, finding 5); 6 not adopted (finding 5 above); 7 not tested, no edit refused in a build's turn.

### Misses, by kind

Numbered on from `batch-38c-review.md`'s 1573.

Found inside the batch:
- **The record's words wrong or short, caught by a rung:** 1574, R-1342's `Vector` half against P-45's positional rule, which the planner's count never reached; R-1280's repair the library's; R-1174's compiled run behind R-1173; R-1278's cast only where a set has a principal member.
- **Defects of a change, caught before landing by the worker's own `testQuick`:** 1575, G's first bounds-blind comparison, which turned `GenMet5` and `GenMet6` red (`deddc90f83`); P's first one-value arm, which turned `toops` red (`44676da5ae`).
- **A change that no test reached, caught by the skeptic:** 1576, R-837's third site (`5915177b73`); R-1054's own two-member case (`1c35da5da7`); R-1339's test compiling only (`7e7e41f530`); walk's new `CastError` at a program's own number type (R-1356, `1d05fa64e8`).
- **Defects of the tree found and filed, not the batch's:** 1577, R-1349, R-1350, R-1352, R-1353, R-1354, R-1357, R-1358; R-1351, closed by G on the merged tree.
- **Rows not small:** 1578, R-1280; R-1342's `Vector` half.
- **The record's text wrong, caught by a skeptic or the review:** 1579, L's revival change on the team's `strToFloat`; F-365's sentence; R-1171, R-1356 and R-1342; the three handover lines; `PLAN.md:9`; F-455's attribution; the R-1339 clause with no box sentence, rationale or effect.
- **Citations moved, re-mapped:** 1580, `PLAN.md:340` and `review-queue.md:775`; G's and P's lines of the step-7 list.

Found at the commit stage, after the landing:
- 1581, the Fable C5's walk check, stopped at rung L's sized `MAX` by walk's older coercion tie; fixed in C5's vocabulary (`53a5c5566e`).

Found by this review:
- 1582, item 648 carried as his question, settled by the team's text (Part 1, finding 1);
- 1583, the record's measure for L read against C4 only, never re-read when the third program joined the check (finding 2; process finding 1);
- 1584, run 2's disk and check-in figures stale since the amendment (finding 3);
- 1585, probe A's D2 and wall 5 not taken by G and P, and without rows (finding 4);
- 1586, three items without a home (finding 5);
- 1587, V's step 6 asking for a test that exists (finding 6);
- 1588, line citations of six later sections moved, the re-read list naming S's files only (finding 7);
- 1589, FACTS grew by 9,015 characters while 19 rows closed (process finding 5).

**Against the earlier notes.** 7 misses were found inside the batch, against run 3 of climb batch 38's 8. No departure from a decision of his landed; no finding goes to him as an ask.

## Part 3. For the skill writer

The sentences of `fortress-repo` that the landing makes false, read on `main` at `d5aa6ae01d`; the batch changed no file under `.claude/skills/` (o). A grep of both skills for the 20 rows closed or retired, R-1280 and R-1342 finds one passage (o). The proposed wording is mine; the writer keeps the skill's form. The revival changes are in `compile-ladder/climb-batch-39/RECORD.md`, "Revival changes, for the skill writer": K's, P's, L's three and G's.

**On the record's list ("For the skill writer", "After run 1"), checked at its lines:**
1. `references/compiler.md:145`: "an object's method overloaded at a pair and at another type fails the JVM's verification (ledger R-1054). Give the two methods two names;" False since P (`85e55f6722`): such a method's dispatch now tests the pair and passes its elements, and the library's matrices and rank-3 arrays load with the verifier on (`compiler_tests/OverloadedMethodTupleParameterCompiled.test`; F-453). The bullet goes. With it, `references/compiler.md:144`'s "These three tuple forms fail:" becomes false: two remain, R-1055 and R-1056. Proposed: "These two tuple forms fail:". `references/sources.md` names no source for the bullet's R-1054 (o).

**Sentences that hold, met by the batch:** `references/compiler.md:187`'s inference bullet, "If the enclosing call fails as written, the checker types a call written as its argument again, against each declaration's parameter type (P-51)", which K's second attempt extends without making false; the export check's members at `references/library.md:46-50`, which K's cover at a generic declaration does not touch; `references/compiler.md:57`'s varargs limits (R-1086, R-1228 open) (c).

**Not made false by the landing, but false before it, found by the C5 probe:** `references/interpreter.md:22`, "To choose among overloads, walk compares their declared domains where one lies strictly inside the other. Otherwise it compares the instances that the call makes." On the coercion path walk compares instances only, so a generic declaration ties with a narrower one that its instance matches (`compile-ladder/plan-39/probes/c5-max/REPORT.md`, sections 3 and 14, its first rule for the skills). The sentence describes a defect as walk's rule; it waits for the draft row's filing, and then names it, as the skill names a defect (Part 4). The probe's second rule, a grep of the model's vocabularies before a library change adds an operator generic over a sized array, is for the coordinator's planner (process finding 1), not the workers' skill.

**New traps, which go to the coordinator, not the skill:** the auto-mode classifier refused a rung's `ledger.py note` on another rung's row as destructive (rung P, 02:19:24); a `sleep 45` in a Bash call is blocked (rung G's second launch, 01:00:56) (o).

## Part 4. Routing

The routing check of the manual's "After the landing: the coordinator's routing", step by step (`coordinator/climb-batch-workflow.md:312-327`). Each row and item below was checked against POSITIONS and INDEX first: no POSITIONS entry and no INDEX line names R-1349 to R-1358, R-1342, R-1280 or R-1264 (o, a grep of each); every row the run opened that stays open has a `PLAN.md` line (`PLAN.md:95`, `:97`, `:98`, `:100`, `:111`) (o).

**Step 1, each decision named in one line:** section 3. **Step 1a, the base build of the landed tree:** `/home/user/fortress-base39b`, built at `ed7fe1a9a3` from 05:27 ('EXIT=0' in its `tmp/build.log`); no commit since touches the original tree (`git log ed7fe1a9a3..HEAD -- . ':!explorations' ':!docs' ':!.claude' ':!research'` prints nothing), so it serves for the ladder and run 2 (o).

**Step 2, every open row and item filed.**

*The item for him, `PLAN.md:379`, item 648 (K1):* out of his list, settled and landed right (Part 1, finding 1).

*The rows the run opened and left, with the home I propose; each already has a `PLAN.md` line by its area, the gather's.*
- **R-1350**, an object expression's field without a type, refused by the checker (`impls/Misc.scala:403-406`, `:416-418`; `Thunker.typedFields` is the way): **run 4's rung C**, whose files are `impls/Misc.scala` and `impls/Decls.scala` and whose subject is the checker's declarations.
- **R-1349**, a field initializer that reads an earlier field, compiled (`CodeGen.java:7336-7357`, read in the code, with its `XXX` test): **run 4's rung E**, the record's last `CodeGen.java` rung, at its preparation; else climb batch 40's code-generator line.
- **R-1358**, walk's dotted call that writes a generic method's static argument and ignores the bounds (P-45): **run 3's rung V**, walk's overloading by declared domains beside R-1314, if its site is in V's files after a trace; else climb batch 40's walk line.
- **R-1353**, a dispatch method's generic arm at a pair (`OverloadSet.java:1862-1864`), and **R-1354**, an inherited generic arm beside a plain method (`InstantiatingClassloader.java:476`): climb batch 40's code generator, R-1354 on phase 5's line as `PLAN.md:111` holds it.
- **R-1357**, a payload object's class without its traits' bridges: climb batch 40's code-generator line, beside the forwarding (finding 4's D2 goes first, below).
- **R-1352**, a compiled list comprehension's unwrapping at `CVSingleton`'s `Any` (`Library/CovariantCollection.fss:152-156`): climb batch 40's library line; no file of runs 2 to 4.
- **R-1356**, `array1` and `array2` at a program's own number type, with R-729: a fix under P-180, since rung L made walk raise where it answered; **run 2's rung B** edits `Library/FortressLibrary.fss` and could take it as a step, else climb batch 40's library line. The coordinator's choice at run 2's preparation.
- **R-1342's `Vector` half**, as functional methods of trait `Vector` (P-27, P-45), and **R-1280**, `BoundedRange2D`'s `every`: climb batch 40's library rung, R-1280 on `PLAN.md:55`. The `Vector` half drops C5's vocabulary `+` and `-` at a `Vector` in the same change (P-88), or lands after walk's coercion tie is repaired (the C5 probe's section 16).
- **R-1264**, the export check's leniency without a library instance: the checker's line, climb batch 40.

*Rows and items that no list holds yet, owed before run 2's launch while no gather runs (a ledger edit on `main` can conflict with a gather's patch):*
- **The C5 probe's draft row**, walk's coercion path comparing instances (`c5-max/REPORT.md`, section 8): filed now; its repair **run 3's rung V**, whose first file is `interpreter/evaluator/values/OverloadedFunction.java`, where `bestMatchWithCoercion` and `mostSpecificThroughOthers` stand, and whose fork V1 reads declared domains (R-1314); its gated `XXX` walk test first. Run 2's rung W also edits that file, but is the run's largest rung; V is the closer subject.
- **Probe A's D2**, `v[:] := w` on two vectors, and **wall 5's form**, a dispatcher's arm whose return type names its trait's static parameters: each run on run 2's base build, then filed as its own row (R-1278 is closed) where it reproduces; their homes are in "The steps due before run 2's launch", step 4: rung S of run 2, else climb batch 40.
- **Probe B's draft row**, walk runs a getter called with `()`: run on the landed tree, filed; climb batch 40's walk line (no rung of runs 2 to 4 edits its site, which is not traced).
- **`PureList.fss`'s 64 errors** under the checker: a row, beside R-1095 and R-1096, on the checker's line "wait for a stage that checks the library's other components" (`PLAN.md:95`).
- **P's skeptic's read-only gap**, `namesStaticParameter` and `bool` or `opr` parameters: its probe goes with wall 5's step (below), since both read that function; else a line beside R-1353.
- **K's form item**, the compiled suite's driver and `test_library`: a line for the coordinator's tools (`tools/suite-compiled/`).
- **Notes:** R-1173 gains probe A's growing `List` (`programs/ListGrow.fss`, 'n#94$RTTIc') and probe B's `FileGenerator` (`FileSupport.fss:163`, `:194`); R-1279 its `seq` over an array of matrices; R-1300 the one library's own `CompactFullRange2D` at `seq(m)`; R-448 its argument beside a generic declaration (probe A, section 8).

*Record defaults.* G1, P1, L1 and K2 are settled and landed; K1 settled (above). The seven reserved points close as landed (section 3).

*Queue and PLAN lines that the landing built or made stale.* RECORD.md's list, which my grep matches at `d5aa6ae01d` (Part 1, "Corrections owed"); the batch's line in phase 4 into `PLAN-history.md` in its landed form; `PLAN.md:9`.

**Rows and sections of runs 2, 3 and 4 whose text run 1 changed, by name** (o, the ledger's diff and the record's sections).
- **R-1171 (run 2's S):** rewritten by the merged-diff review: the library's matrices no longer stop first at R-1054 with the verifier on; five ladder programs stop at R-1171 (P's REPORT.md, "The ladder"). S's step 1 starts from the new line.
- **Item 579's walk half (run 3's V):** its test exists as `tests/XXXSubscriptAssignTupleIndexWalk.fss`, on step 7's list (Part 1, finding 6).
- **R-1174 and R-1332 (closed by K):** S's step 4 (R-1333) builds on K's cover "since run 1's rung K", as written; nothing to change.
- No other row of runs 2 to 4 was closed or rewritten (the ledger's diff names none of S's, N's, W's, B's, D's, O's, T's, V's, E's, C's, H's or A's rows but R-1171) (o).
- **The files that run 1 edited under later rungs:** `CodeGen.java` (G; S, D, E), `OverloadSet.java` (P; S), `impls/Functionals.scala` (K; N, O, C), `impls/Decls.scala` (K; C), `types/TypeSchemaAnalyzer.scala` (L; O), `Library/FortressLibrary.fsi` and `.fss` (L; B), `Specification/appendices/changes.tex` and `basic/inference.tex` (the gather and the review; S, N, W, O, A), `basic/overloading.tex` (the gather; A cites `:316-335`, above the edit). The citations that moved are Part 1, finding 7.

**Step 3, FACTS:** nothing owed by the run; the C5 probe's two proposed entries for the record-landing to weigh; the commit stage wrote F-53 and F-240. **POSITIONS:** nothing; P-30 and P-29 still say "two programs", a change that waits for his answer on P-30's minute (`coordinator/BOOT.md`).

**Step 4, the skills:** Part 3, item 1, for the record-landing's skill writer.

**Step 5, run 2 after step 4,** so that its workers read the updated skill.

**Step 6:** this review.

**The manual and the script:** process findings 1, 3, 4, 6 and 7; and the commit stage's "about 110 s" for the walk check (`climb-batch-workflow.md:291`), now 38 to 45 s a program at the commit stage and 58 to 68 s in the probe's run of all three, which the boot note holds for after the landing.

## What I did not do

- I built nothing and ran no suite, stage, JVM or Fortress program. I changed no code, test, specification text or entry of the record. I wrote this file and its line of `INDEX.md`.
- I read the run's transcripts through scripts, the journal and the result by key, and printed none whole. For spans 1 and 2 I read the transcripts' labels, times and writes, the commits and the boot note's history, not the coordinator's messages one by one.
- These are by reading, not run: that probe A's D2 and wall 5 stand on the landed tree (Part 1, finding 4); that the Fable C5 would have failed on rung L's branch (section 6); the homes of Part 4; which part of a killed launch's writes counts as spent again (section 8).
- I did not check each rung's reported runs against its logs; the skeptics, the gather, the review and the gate did, and I cite them. I read the rungs' and skeptics' reports as the result and RECORD.md give them, the diffs of the source files that section 2 names, and the lines the findings cite.
- I did not diagnose the C5 failure; its cause and fix are the C5 probe's, which I cite.
- The skill's load and the briefing's cost are rough counts by characters read and by the tool's own token counts. The split of the spans by purpose is by each transcript's label and times.

## The steps due before run 2's launch

1. **The landing's own steps** (`coordinator/references/batch.md`, "The landing"): step 1 is done (`coordinator/BOOT.md`, "the tasks swept"); step 2, each decision named in one line, from section 3; step 3 is this review; step 4, **the record-landing workflow** (`tools/record-landing/README.md`, with `batch: '39'`, `base: 'd503b733f29d7f3df06653c40233f484219a9623'`, `landing: 'ed7fe1a9a3acf2e68c0cb416243f4c5ec3738551'`), once this review has pushed, with: item 648 off his list as settled; the `PLAN.md` and queue lines of Part 1, "Corrections owed", and the batch's line into `PLAN-history.md`; `PLAN.md:9`; the skill passage of Part 3. Run 2 starts after its skill update (the manual's step 5).
2. **The rows owed, filed now, while no gather runs,** each after its run on `/home/user/fortress-base39b` (the rule of `a0cfc66722`): the C5 probe's draft row; probe A's D2 (`compile-ladder/plan-40/probes/rehearsal/programs/WholeAssign.fss`); wall 5's form, as a row of its own since R-1278 is closed; probe B's draft row (`compile-ladder/plan-40/probes/loaders/GetterParens.fss`); `PureList.fss`'s errors; and the notes for R-1173, R-1279, R-1300 and R-448 (Part 4).
3. **The ladder run again on the landed build** (`compile-ladder/plan-38/probes/ladder.sh` on `/home/user/fortress-base39b`), as the record's "After the landing" and his go ask, its count and walls reported to him: it shows what now stands behind R-1054 and R-1234, which S's ladder list needs.
4. **Rung S's section read again and amended**, as the record's "Before the launch" asks after run 1's landing (`CLIMB-BATCH-39.md:1449`):
   - R-1171's rewritten line, for step 1.
   - **Probe A's section 6, the two places that step 2 must also cover: needed, in S's step 2.** "the call's arguments at types that name no opened size, and the RTTIs of the enclosing generic's own type parameters in its body"; and, by its wall 4 and section 7, a growing `List` in step 2's test (`programs/ListGrow.fss`), since every compiled list that grows meets R-1173 and C4 meets both places at every array.
   - **Probe A's draft D2 and its advice that G cover the narrowing bridges: in S's step 1, where it reproduces.** G landed without it (Part 1, finding 4). S's fork S2 already extends G's `laterSupertraitBridges` to one more kind of bridge; D2 is the same pass for the plain narrowing bridges, in `CodeGen.java`, S's file; its test `v[:] := w` on two vectors; it stands at C5's Adam. If S's size is judged too much for one rung, it waits for climb batch 40's first code-generator rung.
   - **Probe A's advice that P's R-1278 fix cover a trait's static parameters: in S's section, as a step after R-1173, where wall 5 reproduces.** P landed without it, by choice (section 1). `OverloadSet.java` is S's file in run 2 for R-1173, and no later run of this record edits it; the change is `namesStaticParameter` reading the arm's trait's static parameters too, with P's skeptic's `bool` and `opr` probe beside it; it stands at C5's loader. Else climb batch 40, with R-1353.
   - The moved citations of Part 1, finding 7: `forFnExpr` at `CodeGen.java:4397`, `apiDeclarationAbove` at `:2040`, `OverloadSet.java:1776-1840` +23, `changes.tex:6688` +20, `inference.tex:508` +7.
5. **Rungs N, W and B:** their moved citations (Part 1, finding 7); R-1356 into B as a step, or left for climb batch 40, the coordinator's choice (Part 4). None of probe A's or B's items needs N's, W's or B's brief.
6. **Probe B, beyond its row and note: waits for climb batch 40.** Its fix (R-1172's seven causes in three library files) and its question whether `File` and `FileSupport` join `OneLibraryComponents.test` and the distance's targets go to the next planner; no rung of runs 2 to 4 edits those files.
7. **Probe A, beyond D2 and wall 5: waits for climb batch 40.** D1 (a generic method redeclared under another name for its size) after a reduction, since `programs/GenMethodRename2.fss` runs; walls 7 and 8 (R-1279, R-1300) as one run-time rung; wall 1 (R-448); the loader (probe B).
8. **Runs 3 and 4, noted now for their preparations:** V's step 6 promotes `tests/XXXSubscriptAssignTupleIndexWalk.fss`; V takes the C5 probe's row and, after a trace, R-1358; O's and A's moved citations; C takes R-1350 and E R-1349 (Part 4).
9. **The generator for `--run 2`:** `lists39.py --run 2`, `gen39.py --run 2`, `check39.js --run 2 --write`, and the scenario checker; before the splice, the manual's and script's "about 110 s" for the walk check brought to today's figures (the boot note's own item).
10. **The disk and the check-ins:** 10 GiB free, not the record's 5.5 GiB; `git status --porcelain` empty in the main tree; check-ins 45 minutes apart for about 12 hours, in `<scratchpad>/batch39b/checkins.txt` (Part 1, finding 3).
11. **The launch from a check-in's turn,** under his standing go for all four runs (`coordinator/BOOT.md`, 22:5x UTC on 2026-12-08). This review names no change that must not reach `main`, and nothing from run 1 waits for his answer.

## For the curator

Run 1 of climb batch 39 ran from 23:04 UTC on 8 December to 05:24 UTC on 9 December. In your time that is 00:04 to 06:24. It is pushed. All four tasks landed. No line of the model program changed. Two restarts of the machine stopped the run; each time it was picked up where it stopped. No decision you have made was reversed, and nothing from this run needs your answer. This section is your review of the run.

The words that this section uses:
- **Walk** is the interpreter. The **compiled path** checks a program with the **checker**, then writes JVM bytecode with the **code generator**.
- The **one library** is the interpreter's library, which the compiled path will move onto.
- A **task** is one change of the run; the record calls it a rung. A **worker** does one task. A **skeptic** examines the worker's change and fixes what it finds.
- A **row** is one known defect in the ledger, the project's list of bugs. An **expected-failure test** is a test known to fail, marked so; to **promote** it is to make it a plain test once the fix lands.
- The **ladder** is the record's 53 small microGPT-shaped programs, compiled on the one library; a **wall** is the first failure a program meets there.
- The **checker count** and the **distance** count the errors the checker finds in the one library; both stayed 0.
- The **vocabulary** of a microGPT program is the array operations it declares for itself, outside the library. A vocabulary line is not a model line.

**What happened to the run.** The machine restarted twice, at 00:26 and 04:37 UTC. Each restart killed the work in progress: two tasks the first time, the final test pass and the final review the second time. Nothing on disk was lost. Each time the run was resumed a minute later, and the killed tasks picked up what their first attempts had committed. The run cost 5.97M tokens in 6 hours 21 minutes, against the 4.3M and 7 hours that the record expected. About 0.94M of that was work done again after the restarts.

**What each task fixed.** Each program is shortened from the tests that landed.

- **G. The code generator: four walls of the ladder, six defects fixed, one left.**

      a: Vector[\RR64,4\] = vector[\RR64,4\]()
      s: RR64 = SUM a
      c = a + b

  - Before, compiled: `SUM a` died, and so did `a + b`. Now both print what walk prints.
  - Also now: a vector's `map` called through the general `Array` type, which each of microGPT's elementwise operators does; and a matrix's write, `m[i,j] := x`. These two had one cause: a type passed on to its objects the hidden helper methods of its first parent only, and `Vector` and `Matrix` list the array type second.
  - Left: `every` on a two-dimensional range, which the library must answer itself; and a string read through the general `Indexed` type.

- **P. The code generator's dispatch: the model's first wall, two defects fixed and two more with them.**

      m: Matrix[\RR64,3,4\] = matrix[\RR64,3,4\]()
      (r, c) = m.sizes
      println(r " " c)

  - Before, compiled: the run died before its first line. Every matrix and every rank-3 array of the library failed the JVM's check as its class loaded, and 32 of the ladder's 75 programs stopped there. Now it prints `3 4`.
  - The cause: a method overloaded at a pair, as `get((i, j))` beside `get(s)`, read the pair as two values where it held one.

- **L. The library: three defects fixed, one half left.**

      x = strToFloat("4.760494799422893E-5")

  - Before, on both paths: `x` was `4.760494799422895`, with no error. The reader took `E`, `-` and `5` for digits. Now `x` is the number written.
  - Now `m + 1.0` for a `Matrix` keeps the matrix's size, as the library's `DOT` does. For a `Vector` the same declarations are refused by your rule that two generic declarations must line up their static parameters position by position. The way within your rules is to declare them inside `Vector`, as its own `+` is; that is for a later batch.
  - Now a compiled `println` of a tuple of four to six values prints, where it died.

- **K. The checker: five forms that C5 met, all fixed.**

      object Box(a: ZZ32)
        sz = a + 1
      end

  - Before, compiled: refused, 'Must provide type for initializer'. Walk ran it. Now `sz` takes the type of `a + 1`, as the specification says a field does.
  - Also now: the checker accepts `a[p,q] := v` on the unsized two-dimensional `Array` (its compiled run waits for run 2's size made at run time); an exported function with a variable number of arguments that leaves out its return type; and `rows(sm, x4 lm^T)`, below.
  - Refused now, where it compiled and then crashed its caller: a component whose generic `f[\T\](x: T): Object` stands in for its interface's `f(x: ZZ32): ZZ32`.

**The one item the run put on your list, and why it is no question.**

      half[\nat n\](x: Vector[\RR64,n\]): Vector[\RR64,n\] = ...
      app(half, v)          (* checked before *)
      app(half, same(v))    (* refused before; checks now *)

The checker found `half`'s size from `v`, but not from `same(v)`, a call that returns `v`'s type. The record asked you whether it should. The team's own specification says that a generic function's type arguments "are statically inferred from the context of the function call". Your decision on retrying a call's arguments asks for one inference rule in every context. Walk runs both lines. So one answer remains, and the batch built it. I recommend taking the item off your list.

**What the full check found.** 4,047 tests passed, none failed. The checker count and the distance stayed 0. The 52 team demos ran to their end.

**The model program's check failed once, and is fixed.** C4 and the APL program passed 7 of 7. The Fable C5 stopped after 2 checks, at this line:

      mr = 0 MAX m0         (* m0 is a 16×64 matrix of RR64 *)

Task L added to the library `MAX` between a number and a sized matrix. C5's vocabulary already declared the same operator for itself. Walk had to convert `0` to `RR64` first, and on that path it compares the two declarations as they look at this one call, where they are identical. So it stopped: 'Ambiguous coercion'. By the specification it should have run C5's own, the narrower one. That walk defect is older than this batch. The fix, 17 minutes after the push, removes C5's own `MAX`, since the library now holds it, as your rule on the library's array operators asks. All three checks pass 7 of 7 again. No model line changed. Walk's defect becomes a row, and a walk task of run 3 fixes it.

The batch did not see this coming. The record's check of task L looked at C4's use of `+` and `-` only. It was written before C5 joined the check that evening. The review proposes that a task which adds a library operator the model calls runs the one-minute model check itself.

**Defaults that landed.** Each can be undone.
- Under walk, a matrix of a program's own number type plus a number now raises an error, where it gave the right numbers as a plain array. The library's `DOT` already did so; the fix is in the library's array factories and is recorded.
- A compiled call that used to die now gives walk's known answer, `Box[ZZ32]` where the specification gives `Box[Number]`. It is recorded on its row.

**What the two paths still do differently after this run.**
- Compiled: `v[:] := w` on two vectors, by reading; a dispatcher whose answer names its type's own parameters, as `seq` over strings, by reading; a range's `every`; a list comprehension; a field that reads an earlier field. Walk runs each.
- Walk: a method call that writes its type argument ignores the declarations' bounds; and the `MAX` tie above.
- Now the same on both paths: `SUM` over an array, a vector's arithmetic, matrices loading, written and sized, `strToFloat`, a printed four-tuple, a field without a type.

**The cost.** The run wrote 5.97M tokens in 6 hours 21 minutes, against the record's 4.3M and 7 hours. The restarts cost about 0.94M. The rest of the miss is the skeptics: each costs about 400K, however few rows its task has, and the record priced them by rows. Around the run: run 3 of batch 38's landing cost 4.90M, and the eleven hours before the launch 11.84M, of which about 5.3M prepared this batch and the rest was the C5 drafts, the skill changes and the other work of the day.

Sources for this section:
- The tasks and the programs: `explorations/compile-ladder/climb-batch-39/RECORD.md`; `explorations/coordinator/CLIMB-BATCH-39.md`, section 2; `ProjectFortress/one_library_tests/OneLibraryRunReductionOverArray.fss`, `ProjectFortress/one_library_tests/OneLibraryRunMatrixSizes.fss`, `ProjectFortress/tests/StrToFloatWalk.fss`, `ProjectFortress/compiler_tests/ObjectFieldWithoutType.fss`, `ProjectFortress/compiler_tests/GenericReferenceBesideGenericCall.fss`.
- The gate: `explorations/compile-ladder/climb-batch-39/gate/summary.txt`.
- The model check: `explorations/compile-ladder/plan-39/probes/c5-max/REPORT.md`; `Library/FortressLibrary.fss:3341-3343`; `explorations/run-c5/fable/src/MicroGpt.fss:45`.
- Your list: `explorations/coordinator/review-queue.md`, item 648; `Specification/basic/expressions/var-ref.tex:34-39`; Part 1, finding 1, of this review.
- The cost: section 8 of this review; `explorations/coordinator/CLIMB-BATCH-39.md:743`.
