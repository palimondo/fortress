<!-- The combined post-batch review of climb batch 39b, run 2 of the four runs of `coordinator/CLIMB-BATCH-39.md`, 37 rows in four rungs (S, the compiled path's pair read, whole-vector assignment, closure capture, generic cover, arm cast and size made at run time; N, the checker's numerals at their places; W, walk's numerals at their places; B, the numerals' shared phases and the library's three), worked in one launch with no restart, every rung approved, no contest, a merged-diff review that blocked on one listed program, two rulings, one repair of the records and a second gate of step 7 alone, by a review worker reading only: each landed change against the decisions on record and the library's way; whether each fixed row was a defect by the team's intent; each decision sorted, and whether any item on his list is a real fork; what the fixes let go in FACTS, the skill, the `XXX` tests and the ledger; the team's tests rewritten, the count's table, the distance and step 7; the gate and microGPT, with the delisting of `tests/Array2SliceAtNonzeroBase.fss` judged against P-103, P-125, P-180 and the batch's rule against hiding a test, the judges' claim of an identity-hash order checked in the code and in the compiled jars on disk; the misses, the briefing's use, re-measuring, the rungs' size and `batch-measures.py`; the cost in three spans; events; the routing check; the skill sentences made false; the steps due before run 3's launch, with the curator's word of 15:07:33 UTC on R-996; and a section for the curator. -->
<!-- Base `c065187c33cae16f2c150c4a1bbbe8db4a026d3a` (its original tree run 1's landing `ed7fe1a9a3`); base build `/home/user/fortress-base39b`; launched by the coordinator's Workflow call at about 08:07:10 UTC on 2026-12-09, run `wf_ae83d63a-47c` (journal: one `launched`, 17 `started`, 17 `result`); no VM restart (`uptime -s` prints `2026-12-09 04:37:03`). Landed on `main` as S `c27be39363`, N `ea661910b2`, B `c156002034`, W `0bd4e6a5ba`, the closes `c7ec795d3c`, the gather's record `aa2e278ecd`, the review's corrections `7a13764909`, the review judge `756efacac5`, the gate judge `903198919e`, the repair `66b35e8bc4` and the commit stage's `2f1b01c2d1` (15:02:46), pushed at 15:03:05 (origin's reflog) with no hold. Read against the landed tree `2f1b01c2d1` and, for the boot note, P-30 and the manual, against `main` at `f1a024f7e3`, whose commits after the landing are the coordinator's (`1ce396fec8`, `a45196894e`, `9ae1a6f08b`, `f1a024f7e3`). Sources: P-12, P-30, P-48, P-103, P-125, P-151, P-173, P-180; the batch record's run-2 sections, its forks (section 3), its sections 2, 5 and 6, and the sections of runs 3 and 4; the batch folder `compile-ladder/climb-batch-39b/` (RECORD.md, JUDGE-review.md, JUDGE-gate.md, REPAIR-gate.md, gate/); the rungs' REPORT.md and SKEPTIC.md; the run's result as the Workflow tool returned it (`/tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/tasks/wo78boea4.output`, read by key with jq); the journal and the 17 transcripts; the coordinator's relay of the curator's word of 15:07:33 UTC (the boot note at `f1a024f7e3`); run 1's review (`reviews/batch-39-review.md`) for the form and the measures before; the numerals audit (`reviews/numeral-places-audit-2026-12-08.md`). The gate's results are cited as its agents returned them and as `gate/` holds them, and were not run again. The measures are `batch-measures.py` on the run's folder, `spend.py` over the session's `subagents/` folder, its seven workflow folders, the project's folder and `-home-user-fortress-landing-39`, and scratch scripts in /tmp/claude-0/s/942566632896/scratchpad/batch39b/rev39b/ (agents.py, calls.py, brief39b.py, ef39.py, events.py, skill.py, spans39b.py, coord39b.py, teamlines2.py, cites.py, and cls.py with survey.sh, a reader of the class-file format that lists the calls in a method, run on class files unzipped from the jars on disk). Tokens are writes only (input plus cache creation, one count per message id). Each claim carries its kind: (o) observed, a command's output or a transcript; (c) read in the code or a text of the tree; (h) read in the history, git or the record; (i) inferred. Besides reading, this review ran those scripts, `ledger.py count`, `heads` and `landing-check`, unzip, grep, sed, diff and git. It ran no build, suite, stage, JVM or Fortress program; no `javap`. -->

# Climb batch 39b, run 2: four of four rungs, 35 of the record's 37 rows closed, 15 opened, so the open rows fell from 636 to 616; no fix took out behaviour that the team stated as its rule, except where a decision on record reversed the team's library; the first gate red on one program that rung S had listed on one compile's draw of the code generator's bridge order, delisted by two rulings and a repair of the records, which the review judges right as a record of what the landed tree does and short of P-180 until the ledger holds the defect, and whose return needs the library's repair beside R-996's order, not the order alone; 6.06M written in 6 h 57 min against 6.7M and 8 hours; microGPT 7 of 7 three times; no departure from a decision of his landed, and the run put no item on his list

## What came up in this run

### 1. The landed changes against the decisions, rung by rung and row by row

Lines are those of `main` at `2f1b01c2d1`, the landed tree. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`. The gather applied S, N, B, W: S and B share `compile-ladder/gate/suite-compiled.tsv` (S's lowest edited line 19, B's 29), B and W share `tests/AnyListElementTypeWalk.fss` (B 1, W 27), N shares no file; every hunk applied cleanly (`compile-ladder/climb-batch-39b/RECORD.md`, "The rungs applied, in order", "Conflicts") (h). No model line and no skill text changed: `git diff --name-only c065187c33 2f1b01c2d1 -- explorations/run-c4/src explorations/apl/mg explorations/run-c5 ProjectFortress/LibraryBuiltin .claude` prints nothing (o). Outside `explorations/`, 166 files changed, 3,217 lines in and 338 out: 27 source files, four of the library (`FortressLibrary.fsi` and `.fss`, `List.fsi` and `.fss`), two of the specification and its PDF, and 132 test files (o, `git diff --shortstat`).

**S, the compiled path's walls: seven rows closed (R-1171, R-1363, R-1335 with R-983, R-1333, R-1364, R-1173); R-1366 and R-1367 filed by the worker, R-1368 to R-1371 by the skeptic; F-456 added, eleven entries rewritten. Forks S1, S2, S3, K2.**
- **1171, fixed.** `one_library_tests/OneLibraryRunMatrixRead`, `OneLibraryRunViewBelowMatrix`. A type whose `extends` clause fixes a supertrait's index at a tuple answers each one-parameter method at the tuple's elements too, in its interface and its class (`compiler/codegen/CodeGen.java:1421`, `tupleElementsMethods`, called at `:1130` and `:6644`), S2's default; not probe A's call-site change, which leaves the dispatch method's pair arm dying, and not a library declaration in `Array2` for a code-generator defect (the worker's decisions) (c, h).
- **1363, fixed.** `OneLibraryRunWholeVectorAssign`. `laterSupertraitBridges` writes the plain narrowing bridge as its third kind (`CodeGen.java:1378`, `narrowsReturnType` at `:1394`), only between trait return types of different names, since two instances could give one descriptor twice (ClassFormatError), the reason `narrowingBridges` already leaves such pairs out; S3's first half (c, h).
- **1335 and 983, fixed.** `OneLibraryRunClosureSizedCapture`. `FreeVariables` collects no name from a static parameter, a type variable, a size or a `bool` reference (`compiler/codegen/FreeVariables.java:106-127`), S2's second sentence (c).
- **1333, fixed at a direct call.** `compiler_tests/GenericCoverCall` with its link test. The call names the generic cover at the instance that the covered declaration's parameter types give (`CodeGen.java:2152`, `coveredApiGenericCallTarget`, used at `:2111`), K2's reading under P-182; a dispatch method's arm and `forwardToMember` keep `apiDeclarationAbove`'s plain answer, no run showing that case (h; RECORD.md, "Left for the coordinator", with its probe owed).
- **1364, fixed.** `OneLibraryRunSeqOverStrings`. `armResultIsCastToRange` reads a functional method's trait's static parameters beside its own (`compiler/OverloadSet.java:2109`, `armStaticParameters` at `:2117`), S3's second half. Run 1's review asked for a probe of `bool` and `opr` parameters (its Part 1, finding 5): S ran it, and no path reaches such a cast, the checker refusing the `bool` arm (R-307), crashing on the `opr` one (R-1366) and walk running the plain declaration (R-1367) (h).
- **1173, fixed.** `compiler_tests/NatOpenRun` (promoted), `OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`. A call that opens a value to its size instantiates the callee when the call runs (`CodeGen.java:9279`, `openedSizeCall`, from `emitFnApp`; `rttiOfStaticArg` `:9432`; `supertypeNamingNoOpenedSize` `:9489`), the enclosing generic's static parameters read through a new magic method (`runtimeSystem/MethodInstantiater.java:64`, `RTTI_METHOD`, `:248-251`), S1's default (c). The first commit's limit of six parameters was lifted (`ac5c0f3140`) when the ladder's `V20Heads` met it, with a seven-parameter case shown failing on the base (h). No per-call table caches the instance: each call asks the class loader again, a cost not measured (S.worker.3, a settled fix on `PLAN.md`'s code-generator line) (h).
- **The ladder.** The 29 programs whose first wall was R-1171 (19) or R-1173 (10) on run 1's landing print 'walk=0 compile=0 run=0 same=yes stage=passes' on S's `ac5c0f3140`, `W04Forward` and `V20Heads` among them; the other 46 were not run (S's REPORT.md, "The ladder") (h).
- **Where S does not reach,** each filed or listed: a value that an opening call returns, at a later call (R-1369); `array[\(ZZ32,String)\](m)` at a run-time size (R-1371); a pair's elements on a generic trait that an object instantiates at the pair (R-1368); an opening call as a juxtaposition operand, refused by the checker (R-1370); R-1173's forms inside a type argument, beside a `bool` or `opr` argument, at a size expression or a varargs parameter, and F-377's `where`-clause cast of `self`, by reading (RECORD.md, "Left for the coordinator") (h). S1's clause "no class name that it writes holds an opened size" holds at the call only (R-1369) (h).
- **S.reserved.1: fifteen programs joined step 7's list.** S tried 115 programs of `tests/` on its own tree and listed the fifteen that passed (16 pass lines, `NatOpenWalk` under both libraries), "the rung did not run them on the base's code" (S's REPORT.md:182) (h). One of them, `tests/Array2SliceAtNonzeroBase.fss`, failed at the gate: section 6.

**N, the checker's numerals at their places: ten rows closed (R-1151, R-1295, R-978, R-963, R-1324, R-1325, R-1326, R-1327, R-1328, R-1334) and the checker's halves of R-980 and R-1316; R-1372 filed by the worker, R-1373 and R-1374 by the skeptic; R-340 narrowed; F-457 added, six entries rewritten. Fork N1.**
- A numeral converts at the expected type where it stands (`scala_src/typechecker/impls/Misc.scala:1010`, `numeralAt`), only where the expected type is no numeral type and the numeral's type is no subtype of it, so the default stays at `Any`, `Object`, `Number` and a type variable, by P-173 and F-408 (c, h). Each construct hands its expected type to its results: an `atomic` body, a `try` block and its `catch` clauses, an array literal's elements, a `typecase`'s and a `label`'s results (the team's `Misc.scala` lines, each now passing `expected`, `git diff ea661910b2^ ea661910b2`) (o).
- **N1 built in part.** One meeting function, `numeralMeeting`, with one leaf collector, serves the untyped join, the untyped array literal and a type parameter's arguments (`impls/Functionals.scala:1495`, `numeralMeeting`; `:1586`, `resultLeaves`; `:1616`, `joinInto`; `:1750`, `preDefault`); `joinInto`, `tupleJoin`, `defaultAtUnfixed`, `defaultFits` and `defaultReceiver` stay as its steps and callers, where N1's default says "in place of" them; the meeting's fallback, a union of typed values with defaulted numerals, is not built, and its case is R-1373 (the worker's decisions; RECORD.md, N's points) (h). A default built in part, its rest filed: no departure.
- R-980's refusal is a pass over the checked component beside `numberRefusals` (`impls/Decls.scala:88`), not inside `defaultNumeral`, which trial checks also run (h). R-1316 by the float type's own `/` on exactly converted operands (`STypeChecker.scala:579`, `foldedQuotientAt`) (c).
- **The skeptic's two defects of the change, fixed.** `foldedQuotientAt` bound `a: RR64 = 1/0` as `Infinity`, where the base and walk refuse it: a loud failure turned quiet (`ec72a130e1`); `outOfRangeAt` missed an `atomic` body, so `viaAtomic(): NN32 = atomic 4294967296` compiled and died with a `VerifyError` (`1865a4c1fc`) (h).
- N.reserved.1 to .3: the team's `Compiled7.PatternMatching.c.fss` now accepted; `tests/typecaseTest.fss:45` and `newlineTest.fss:19` refused once fewer; `List.fsi:112`'s `<|[\E\] xs: E... |>` now instantiated at `ZZ64` for `<| k64, 1 |>` (h).

**W, walk's numerals at their places: thirteen rows closed (R-49, R-511, R-1296, R-1025, R-395, R-1249, R-977, R-510, R-1319, R-1320, R-1321, R-1322, R-1211) and walk's halves of R-980 and R-1316; R-1317 narrowed to its cell if.11; R-1376 filed by the gather from W's run; R-12 changed form; F-459 added, six entries rewritten. Fork W1.**
- Walk passes a place's declared type down to its call and its array literal (`interpreter/evaluator/Evaluator.java`, `evalAt`, `expecting`; `EvaluatorBase.java`, `expectResult`, `inferAtExpected`), meets a type parameter's values and an untyped literal's elements by one rule (`values/Numerals.java`, `meet`, `pasteDefault`, `atJoin`, `atDefault`), converts a varargs numeral from its value and a tuple at an overloaded call (`values/Coercions.java`, `TupleCoercion`), and gives a join of numerals alone the narrowest default (`Evaluator.numeralJoin`) (c; W's REPORT.md, section 1).
- The skeptic's fix: a field assigned inside its object got no expected type (`LHSEvaluator.assignedType`, `Evaluator.forAssignment`; `979a061f8c`) (h).
- **The worker's readings.** A call's expected type fixes only what `Specification/basic/inference.tex:75-77` and `:100-104` say, so `b: ZZ64 = id(3)` still runs at `ZZ32`, and `q: QQ = idg(0.5)` stays refused (Part 1, finding 4); reductions keep their declared types (R-1008); varargs and tuple elements with no narrowest type keep their join, not the bound of `inference.tex:86-93`, since the bound turned `IntMapTest`, `ReflectTest` and `ReflectiveQuickCheckTest` red (W.worker.2, on the Q-walk line by P-12); R-980's refusal where a default is bound (`Numerals.atDefault`), not where the brief named it, which would refuse `q: QQ = 0.5` at a place that takes it exactly (h).
- Seven siblings that the mechanism does not reach, each an `XXX` walk test by the skeptic: a call in an `if` branch, a supertype as the expected type, a field's setter from outside, a tuple's and an array literal's element, a folded quotient at an `RR64` parameter, and `if c then 1 else 7/2 end` (`6cf04bd91b`, `269000bce6`) (h).
- **Loud to quiet, recorded:** R-12's `[[\RR64\] 1 2 3]`, which stopped, is now a `ZZ32` array with no error, the written static argument still unread; `[1 "a"]` is now an array at its elements' join (W's SKEPTIC.md, findings). R-12 is open with its new line, and review-routed.4 owes its `XXX` test to climb batch 40 (h).
- W.reserved.1: `(1,2) < (1,2.5)` is `true`, where the base refused it at load (review-queue item 527's answer) (h).

**B, the numerals' shared phases and the library's three: R-1330, R-799 and R-857 closed and item 278 built; R-1318 not small, its compiled half landed; R-1375 filed by the skeptic; R-1274 rewritten; F-458 added, F-448, F-251 and F-307 rewritten, F-426 widened.**
- **1330, fixed.** `one_library_tests/TypecheckFoldsNumerals`. The fold runs in `typecheckPhaseOrder` and `desugarPhaseOrder` (`compiler/phases/PhaseOrder.java:108-125`) (c).
- **1318, its compiled half.** A tuple assignment's element that the fold makes one constant is assigned to its variable directly, so that it converts at the variable's type (`compiler/desugarer/AssignmentAndSubscriptDesugarer.scala:108-155`), B1. The section named `PreDisambiguationDesugaringVisitor`, whose rewrite runs on neither path (`Shell.java:379`, `:392`; `compiler/PreTypeCheckDesugarer.java:111`); B fixed the live desugarer and reported the site (h). The skeptic narrowed "an operator on literals" to a constant that the fold makes (`IntegerLiteralFoldingVisitor.java:151`, `isConstant`; `765edac16b`): an operator that the fold leaves, as `1 DIV 0`, ran after the earlier elements were assigned, against the two phases of a tuple assignment (h). Walk's half stays open with `tests/XXXTupleAssignNumeralsWalk.fss` (h).
- **799, fixed.** `addLeft` and `addRight` leave `AnyList` for `List` (`Library/List.fsi:57-60`, `List.fss:86-89`), P-151's own words (c).
- **Item 278.** `CastError` is unchecked (`Library/FortressLibrary.fsi:1277`, `.fss:2064`), the triage's answer (h).
- **857, fixed.** `char` raises `IntegerOverflow` outside 0 to 1114111 on both paths, surrogates kept (`nativeHelpers/simpleChar.java:70-74`) (c).
- B's compiled tests went to `one_library_tests/`, not `compiler_tests/` as the section named, since the prelude declares no `QQ` and no array type (B's decisions) (h).

**The merged tree.** The review's corrections `7a13764909`: R-1375 and R-1373 rewritten, R-1377 to R-1380 filed from step 7's failing candidates, F-137's dangling "Nor" fixed, a citation and W's `[k r]` claim corrected in RECORD.md, two reserved points the gather missed, review-routed.1 to .7 (h). One blocking finding, two rulings, a repair of the records and a gate of step 7 alone: section 6.

**What the two paths still do differently after this run** (h, i).
- Compiled: R-1368, R-1369, R-1371; the checker's crash at an `opr` parameter (R-1366), its span outside the program (R-1372), its meeting rule's fallback (R-1373), a folded quotient as an argument (R-1374), a folded negative constant at `RR32` (R-1375), an opening call as an operand (R-1370), R-1378 to R-1380; `#` on a rank-2 left or right range, by the draw of the bridge order (section 6).
- Walk: a plain declaration run over a more specific `bool` or `opr` generic (R-1367); a folded infinity with no error (R-1376); a tuple assignment's numerals (R-1318); R-1317's if.11 and the varargs join, until P-12; the seven expected-type siblings; R-12's silent `ZZ32`.
- Not changed by the run, and without a row: the checker accepts `q: QQ = idg(0.5)` and `u: NN32 = idg(5)`, which walk refuses (the audit's cells gen.16 and gen.17; Part 1, finding 4).
- Now the same, where the base differed: the matrices' pair read; `v[:] := w`; an array of a size read at run time and a list that grows; a closure that captures a sized local; a numeral at a typed binding, an array literal, a `typecase` or `label` result, a varargs and a tuple; `(1,2) < (1,2.5)`; a radix-point numeral that rounds to an infinity at its default, refused; `char` out of range; `CastError` caught as unchecked; `addLeft` of a foreign element refused.

### 2. Whether each fixed row was a defect, by the team's intent

**How it was read.** For each rung's commit, `teamlines2.py` took every line that a hunk removed under `ProjectFortress/src`, `Library` and `Specification`, kept those that stand verbatim in the same file at the team's `a874948ac`, and dropped those that the commit adds back anywhere, as an extraction or a moved call does (o). Then the team's own words on those lines, and for the tests, `git cat-file -e a874948ac:<path>` on each test file that the batch changed (o).

**The answer: no fix took out behaviour that the team stated as its rule, except where a decision on record reversed the team's library: `CastError` checked (item 278) and `AnyList`'s `addLeft` at `Any` (P-151).**
- **S** replaced one team line, `mv.visitMethodInsn(INVOKESTATIC,` in `makeTupleOfSpecifiedType`, now `m.visitMethodInsn(INVOKESTATIC,` on a method visitor passed in: the same instruction (o).
- **N** replaced twelve team lines of `Misc.scala`, each by the same call with the expected type passed (`forAtomic(body, ..., expected)`, `checkExpr(body, expected)`, a literal wrapped in `numeralAt(..., expected)`, the selector in `defaultNumeral`) (o): the team's checker already took an expected type in `checkExpr`, and these sites dropped it (i). For the fix.
- **B** replaced the team's `object CastError extends CheckedException` (`a874948ac:Library/FortressLibrary.fsi:1022`, `.fss:1533`). The team's text goes the other way twice: the specification's `cast` throws `CastError` with no `throws` clause (`Specification/basic/expressions/casting.tex:24-34`), and the team's later prelude comments its `CastError` out and declares `object CastException extends UncheckedException` (`a874948ac:Library/CompilerLibrary.fss:220-223`, `.fsi:83`) (o). By P-26, the later word; the triage's item 278 (h). B replaced the team's `addLeft(e:Any): AnyList` and `addRight` of `AnyList` (`a874948ac:Library/List.fsi`), the team's own declarations, moved into `List` by P-151, which makes the team's commented-out `AnyList comprises List[\E\] where [\E\]` live (h). B replaced the team's `charMakeCharacterWithSpecialCompilerHackForCharacterResultType(int x) { return x; }` and the team's comment above `char`, "Note that we don't presently deal gracefully with %Char%s outside the 16-bit plane." (`a874948ac:Library/FortressLibrary.fsi:2403-2405`): a stated limit, for the fix (o). Two team lines of `AssignmentAndSubscriptDesugarer.scala`, the tuple assignment's body, now assign the fold's constants directly, the two phases kept (o, h).
- **W** replaced four team lines of `Evaluator.java`, an assignment's right side and three calls, each now evaluated at the place's declared type, the team's `BuildEnvironments` line `FValue value = (new Evaluator(containing)).eval(rhs);`, and the team's comment in `LHSEvaluator.java`, "Take the (urk!) JOIN of the types of the array elements. Do we require that they all lie on the same chain in the type system?  Not sure." (o). The team doubted the join it wrote: for the fix.

**The team's tests.** Four test files of the batch's diff stand at `a874948ac` (o): `compiler_tests/XXX5r.test`, `XXX6at.test`, `XXXPatternMatchingc.test` and `tests/ArrayListQuick.fss`. The team named three of them `XXX`, its mark for a known failure; the fourth is a team program whose two calls P-151 refuses. Section 5 gives each line. `TupleOrderMixedRefused`, `AnyListElementTypeWalk` and `CharCodePointOutOfRangeWalk`, which the record's review list calls "team tests whose asserts change" (`CLIMB-BATCH-39.md:781`), are the revival's (`9ba86f7da4`, `24db899faa`, `ca14986282`, each by Claude) (o).

| Rows | Lines the fix replaced, by text against `a874948ac` | The team's word on them |
|---|---|---|
| S's seven | revival lines; one team instruction moved into a helper | none |
| N's ten, 980, 1316 | team: `Misc.scala`'s calls, each given the expected type | none; the expected type was dropped there |
| 1330, 1318 | team: the tuple assignment's body, now in two phases with direct constants | none |
| item 278 | team: `CastError extends CheckedException` | its later prelude: `CastException extends UncheckedException`; `casting.tex`: no `throws` |
| 799 | team: `AnyList`'s `addLeft(e:Any)`, `addRight(e:Any)` | P-151 reverses it, on the team's commented-out `comprises` |
| 857 | team: `char`'s identity helper and its comment | "we don't presently deal gracefully": for the fix |
| W's thirteen, 980, 1316 | team: four call sites, a declaration's evaluation, the join's comment | "(urk!) JOIN ... Not sure.": for the fix |

### 3. The decisions that landed, each in one line, sorted, and whether each is a real fork

The four kinds, as in run 1's review: **(A)** it would change a decision of his, or an entry he is to decide; **(B)** a reason in the record that is no longer true; **(C)** a correction of an entry's ground that changes no decision; **(D)** a confirmation, settled by the source named. And the test for each default and each item sent to him: **fork** where, after the team's text, the library, his decisions, the design's intent and plain sense, two defensible answers remain; **settled** where one remains; **the coordinator's** where it concerns the record's or the process's form (`reviews/review-queue-triage-2026-12-08.md`, header).

**The record's forks.** None waits for him in run 2 (`CLIMB-BATCH-39.md`, "The forks that wait for you", whose one fork was run 1's K1) (h).
- X1, X2, X3: (D), the coordinator's. X3 held: R-1318, R-1316's checker half and R-1317's if.11 reported not small, each with its whole new line (h).
- S1, S2, S3: (D) by `Specification/basic/trait-parameters.tex:124-133`, `method-invocation.tex` and `overloading.tex`. S1's "no class name holds an opened size" holds at the call only: **(C)**, R-1369.
- K2 at R-1333: (D) by P-182 and run 1's K2.
- N1: (D) for what it built; **(C)** for its words "in place of" six functions, of which five stay as steps, its fallback R-1373.
- W1: (D) by the audit's mechanism; its departure from `aggregate.tex:132`, "the union type of the types of the element expressions", is listed for run 4's rung A with N1 (RECORD.md, "Text mismatches") (h).
- B1: (D) with the skeptic's narrowing to a constant that the fold makes.

**Rung S's worker** (10 decisions, the result's `decisions`). R-1171 by elements methods in the type, not at the call site or in `Array2`; R-1363 between trait return types of different names; R-1335 and R-983 by `FreeVariables`; R-1333 at a direct call; R-1364 at the trait's parameters, not widened to `bool` or `opr`, the probe showing no path; R-1173 through `RTHelpers.loadClosureClass` and `CONST.RTTI`; the supertype with the most static arguments; the six-parameter limit lifted; R-1364's probe left as two `XXX` tests: (D). No table per call site: (D), a settled fix with its line (h).

**Rung S's skeptic.** `8ef43e4e23`, R-1368 to R-1371 with their `XXX` run tests and link tests, and record.md's claim that no run showed R-1173's remaining forms corrected: (D). Its finding that `tests/NatOpenWalk.fss` changes from fail to pass, which the worker's account of the reserved point did not name: (C). Its note that no stage is owed for `CodeGen.java`, "the checker calls none of them": (D) in effect, since the distance stage's anchors in `CodeGen.java` still applied ('#shadow: every shadow edit matched the tracked sources', `gate/distance.txt`) (o).

**Rung N's worker** (11 decisions). The leaf conversion where the expected type is no numeral type; the negated numeral's prefix minus at `QQ` only; one meeting function, the old ones as steps; a comprehension's instance from the expected type's static arguments; R-980's pass in `Decls.scala:88`; R-1316 by the float type's own `/`; the tests' keys and places; `XXX5r.test` respelled with R-1372 filed; three of R-340's expected failures promoted; `PatternMatchingc.test` to `typecheck`: (D). Its quick loop, which restored the filled caches from a copy stamped as the new build, every cited passing run on caches filled fresh: (D) by its report; a trick that the skill does not teach (i).

**Rung N's skeptic.** `ec72a130e1`, `1865a4c1fc` (defects of the change), `9b3313e1dd` (a trim), `4f2e8f58eb` (R-1373, R-1374 with tests): (D). Its corrections of N's REPORT.md citations and of `typecaseTest.fss`'s count: (B).

**Rung W's worker** (8 decisions). The expected type as `inference.tex` gives it; reductions untouched; the join kept where no type is narrowest; the literal at its elements' meet (W1); a paste kept until a place converts it; R-980 in `atDefault`; a join read once from the tree; the rows' order; no stage, with `LazilyEvaluatedCell.java` outside step 7's list and read by no compiled code: (D). **"No decision answers the open question" (the audit's open question 1): (C):** P-173 gives an unbounded type parameter's numeral the default, and `inference.tex:75-90` lets the expected type fix only a parameter that the return type mentions other than as its whole type, so W's answer, the refusal, is settled, and the checker's acceptance is a defect with no row (Part 1, finding 4) (i).

**Rung W's skeptic.** `979a061f8c` (a defect of the change); `6cf04bd91b`, `269000bce6` (seven siblings as `XXX` tests); `5f17212251`, `ac4c4032ce`, `7f4a8c7fc8`, `b088721443` (trims and counts); `adfdf7ec48` (R-430's and R-1293's new lines, the record's overstated reach): (D) and (B). Its finding of R-12's loud-to-quiet change: (D), recorded and its test routed.

**Rung B's worker** (11 decisions). R-1330 in the two phase orders; the compiled tests in `one_library_tests/`; R-1318 in the live desugarer, the section's site running on neither path; the direct criterion; the tuple test's cases changed; R-799 as a refusal at load; `ArrayListQuick.fss` respelled; `CastError` moved above the checked heading; R-857 in the helper that `char` names; its own compiled test; `XXX6at.test` respelled; R-1295's conditional line: (D). The section's site for R-1318: **(B)**, the record named a dead site (`CLIMB-BATCH-39.md`, section B, against `Shell.java:379`, `:392`).

**Rung B's skeptic.** `765edac16b` (a defect of the change), `9c1c0b0b53`, `37b693df61` (R-1375 and the record's words): (D) and (B).

**The items for him, as the gather and the stages sorted them** (RECORD.md, "Items for the curator"; the result's `forCurator`, 57 entries) (o, h). 27 settled fixes, 5 forms, 7 reserved points, review-routed.1 to .7, and the judges' 11 (judge-review.1 to .3, judge-review-land.1 to .5, judge-gate.1 to .3): none a fork or an ask, none filed under "listed for his review" (`grep -n 'listed for his review' PLAN.md` holds no 39b heading) (o). **The test held for 57 of 57.** The run put no item on his list.

**The reserved points, each at its default, as landed.** S.reserved.1 (fifteen programs listed; one delisted, section 6), N.reserved.1 to .3, W.reserved.1, B.reserved.1 and .2, and the review's two in `AnyListElementTypeWalk.fss`: (D) each. RECORD.md's "None is consequential: no model line changes in any rung, and none touches microGPT": true at the walk check, three programs 7 of 7 (section 6) (o).

**The gather.** The order S, N, B, W; the specification's corrections in the rungs' commits (`changes.tex` for R-1333's Effect and R-1173's limits, N's clause on row 963, W's sentence; `inference.tex:507-516`); R-1376 filed from W's run; R-1295's conditional line dropped since N closed the row; F-458 re-anchored by symbol after W's hunks; every new open row on a line of `PLAN.md`: (D). R-1364's close without the `:4060` that the record asks (`CLIMB-BATCH-39.md:965`, `:1564`; the close's note is "fixed `c27be3936`; full text: history, R-1364") (o): **(B)**, small (Part 1, finding 6).

**The merged-diff review.** Its corrections: (D) and (C). Its blocking finding, "A change that landed after S's makes S's newly listed program fail", with N and B as the candidates by the order of the landings: **(B)**, overruled by both judges on the jars of the base's code (section 6) (h).

**The review judge** (Opus). Land; the program off the list, owner "the landing of climb batch 39b, else climb batch 40's first gate"; the library's repair and R-996's order to climb batch 40: (D) in substance; **(C)** for its owner of the delisting, which the gate's command cannot take from a ruling (judge-gate.3) (h).

**The gate judge** (Fable, the second ruling, `judgeTier`). A repair of the records: the list's line removed, a sentence in step 7's README that makes the script run step 7 again, the batch record's item; no note on R-1280 or R-996, which did not fit: (D) for the delisting as a record of what the tree does; **(C)** for leaving the defect out of the ledger until climb batch 40 (Part 1, finding 1).

**The repair.** As ruled, with `PLAN.md` as a fifth file for judge-gate.1 and .2: (D).

**The commit stage.** The microGPT walk check first, three programs 7 of 7; the gather's PDF taken, since no commit after the gather changed `Specification/`; F-53 and F-240; the four rung worktrees removed: (D) (h).

**The coordinator's calls in the run.** None between the launch and the push: `main`'s reflog holds no commit between `c065187c33` (08:07:04) and the batch's `c27be39363` (12:43:24), and none but the batch's until `2f1b01c2d1`; `origin/main` moved at 15:03:05 (o).

**The count.** About 38 marks: (A) none; (B) 6; (C) 7; (D) about 25 (a count of this section's marks). **Real forks: none.** **One decision that the review finds consequential, though no stage put it to him:** the condition for the delisted program's return under his word of 15:07:33 UTC (section 6; Part 1, finding 2).

### 4. What the fixes let go, and the open rows

**FACTS.** The record's list "After run 2" names 21 entries (`CLIMB-BATCH-39.md`, "For the record-landing workflow"); each was rewritten from its rung's record, and F-426 widened (RECORD.md, "FACTS entries") (h). `ledger.py landing-check c065187c33cae16f2c150c4a1bbbe8db4a026d3a` prints 'c065187c3..HEAD: no finding' on `main` today (o). POSITIONS: unchanged by the batch (`git diff --stat c065187c33 2f1b01c2d1 -- explorations/coordinator/POSITIONS.md` prints nothing); P-30 changed after the landing, at the curator's word (`a45196894e`) (o).

**FACTS's size, rung by rung.** 493,194 characters at the base, 503,248 at the landing: **+10,054 (+2.0 %), 349 entries to 353** (o).
- S: +2,689. Added F-456 (1,979); F-378 +297, F-270 +250, F-129 +190, F-455 +146, F-393 +88, F-181 +28, F-450 +15, F-377 +14; F-451 −163, F-376 −115, F-444 −40.
- N: +1,320. Added F-457 (1,247); F-342 +155, F-368 +110, F-37 +60, F-373 +11; F-443 −207, F-448 −56.
- B: +3,733. Added F-458 (2,446); F-307 +492, F-426 +469, F-251 +164, F-448 +162.
- W: +2,304. Added F-459 (2,035); F-92 +158, F-137 +67, F-342 +34, F-368 +17; F-228 −7.
- The commit stage +4 (F-53, F-240).
- So every rung again added an entry for its fixed behaviour while 35 rows closed, the fourth run in a row (Part 2, process finding 6).

**The skill.** The landing changed nothing under `.claude/skills/` (o). The sentences it makes false are in Part 3.

**The `XXX` tests** (o, `git diff --name-status -M c065187c33 2f1b01c2d1`).
- Promoted: S's `XXXNatOpenRun`; N's `XXXNumeralTypecaseSelector`, `XXXLabelNumeralValueCompiled`, `XXXTryCompareCoerceRungE`, `XXXTypecaseBodyCoerceRungG`, `XXXNumeralArrayLiteralWiderElement`, `XXXNumeralArrayLiteralMixedElement` and the team's `XXXPatternMatchingc.test`; W's `XXXArrayLiteralAssigned`, `XXXArrayLiteralArgRungC`, `XXXInferExpectedTypeRungK`, `XXXExpectedTypeFixRungT`, `XXXInferVarargsRungK`, `XXXCoercionTupleOverloadRungC`, and `TupleOrderMixedRefused` to `TupleOrderMixedWalk` (h).
- New expected failures: `XXXOprArmDispatch` (1366), `tests/XXXGenericArmBoolOprWalk` (1367), `XXXOneLibraryRunTupleElementsThroughGenericTrait` (1368), `XXXOneLibraryRunOpenedSizeResult` (1369), `XXXOneLibraryOpenedSizeAsOperand` (1370), `XXXOneLibraryRunOpenedSizeTupleElement` (1371), `XXXTypecaseSelectorNumeralBesideValue` (1373), `XXXOneLibraryFoldedQuotientBeyondBinding` (1374), `XXXFoldedNegativeConstantAtRR32` (1375), `tests/XXXTupleAssignNumeralsWalk` (1318), W's seven `tests/XXX*Walk`; refusals kept as `XXX` keys: `XXXNestedLabelExitNonLastRefused`, `XXXRadixNumeralInfinityRefused`, `XXXOneLibraryDivisionByZeroAtFloatRefused` (o).

**The open rows**, by `ledger.py count` on the ledger at each commit (o).
- At run 1's landing `ed7fe1a9a3`: 629 (`NEGATIVE-VERIFIED` 565, `NEGATIVE-BOUNDED` 35, `CONTESTED` 29).
- At the base `c065187c33`: **636** (572, 35, 29): the owed rows R-1359 to R-1365 (`179c47b3d8`).
- After the closes `c7ec795d3c`: 612 (549, 34, 29); after the review's corrections and at the landing `2f1b01c2d1`: **616** (553, 34, 29), beside 129 `POSITIVE-VERIFIED`; `FIXED` 561 to 596.
- Closed 35: 49, 395, 510, 511, 799, 857, 963, 977, 978, 980, 983, 1025, 1151, 1171, 1173, 1211, 1249, 1295, 1296, 1316, 1319, 1320, 1321, 1322, 1324, 1325, 1326, 1327, 1328, 1330, 1333, 1334, 1335, 1363, 1364 (o, `ledger.py heads` at both commits). Opened 15: 1366 to 1380. Net 20 fewer.
- By rung: S closed 7, opened 6 (2 its worker's, 4 its skeptic's); N closed 10 with its halves, opened 3; W closed 13 with its halves, opened 1 (the gather's from its run); B closed 3, opened 1; the review opened 4. Rewritten: 12, 307, 340, 430, 1049 (noted), 1274, 1293, 1317, 1318, 1373, 1375.
- Against the record, "run 2 up to 37" (`CLIMB-BATCH-39.md`, "The measures"): 35, R-1318 and R-1317 reported not small.

### 5. The team's tests, the count's table, the distance and step 7

**Each line of the team's tests that a rung rewrote to keep its checked value** (o, `git diff c065187c33 2f1b01c2d1`; the review's `respelled`, nine entries).
- `compiler_tests/XXX5r.test:14,16` (N): the span of each unreachable clause ended at 'Compiler internal generated.:0:0', now at '${FORTRESS_AUTOHOME}/ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:210:16'; both messages and the count of 2 kept. Both spans lie outside the program; the new one is R-1372's, filed. The test now pins a defect's output, and turns red when R-1372 is fixed, as it should (i).
- `compiler_tests/XXX6at.test:29-32` (B): '(String, ZZ32)->() is not applicable to an argument of type (ZZ32, ZZ32).' to '(NaturalNumeral[\1,10,4\], ZZ32)', and ':29:21-27: Could not assign an expression of type ZZ32 to field O.s' to ':29:47: ... NaturalNumeral[\1,10,3\] ...' (B.reserved.1). The direct numerals keep their numeral types into the message; the same program is refused by the same two errors (h).
- `compiler_tests/XXXPatternMatchingc.test` to `PatternMatchingc.test:12-13` (N): `compile` with two unreachable-clause errors pinned, to `typecheck` with empty output. The team's `typecase (3, 4) of (x, y: ZZ32) => ...` (`Compiled7.PatternMatching.c.fss:30`) is reachable by P-173; its compile stops at R-964, so the compile key is review-routed.1's for climb batch 40 (h).
- `tests/ArrayListQuick.fss:167-168` (B): `chkApp(testLens,testLens.addLeft("Hello"))` and `addRight`, on a `List[\ZZ32\]` through `AnyList`'s `addLeft(e:Any)`, to the same two calls on `testO : List[\Object\] = <|[\Object\] x | x <- testLens |>` (B.reserved.2). The earlier form is refused by P-151, asserted by `tests/ListAddLeftForeignElementRefusedWalk.fss`. None masks an error that a rule asks of the earlier form (the review's check 8) (h).

**The count's table and the distance.** No row is new or risen: the landed `checker-count.txt` equals run 1's byte for byte (`diff climb-batch-39/gate/checker-count.txt climb-batch-39b/gate/checker-count.txt` prints nothing), `#total 0`, 'COUNT SAME 0, declared none' (o). The distance's table equals run 1's but for `#seconds`, 149 (`FortressLibrary` 99) against 153, and `#machine`, a 2.30 GHz Xeon against 2.10 GHz (o). 'DISTANCE SAME 0'. So no row needs tying to a rung edit. N and B ran both stages on their heads, their skeptics the count on the base and the head (the rule's exception), tables equal; S and W listed their files (h). The checker's time: N's worker 79.1 s on the base and 90.8 s on the change at a higher load, its skeptic 85.1 s and 90.2 s, 'real 1m25.144s' and 'real 1m30.172s' (RECORD.md, "Points to report") (h): within the noise of two rungs side by side (i).

**Step 7.** The first gate: 'LISTED 346 PASS 345 FAIL 1 LEAVES 0 GONE 0', 'CANDIDATES 27 JOINS 11', 'FAIL one tests/Array2SliceAtNonzeroBase.fss run exit 1: java.lang.AbstractMethodError' (o, the result's `gate.suiteCompiled`). After the repair: 'LISTED 345 PASS 345 FAIL 0', the same 11 joins, `EXIT=0`, the list landing at 356 programs (`grep -vc '^#'` on the landed `suite-compiled.tsv`) (o). Among the joins are six walk `XXX` tests that run right compiled, as the README's rule allows (h). The 39 failing candidate rows of 16 programs were each routed by the review: R-1377 to R-1380 filed, R-1373 widened, the rest to rows that hold them or to the prelude (the review's `candidatesRouted`, 35 entries) (h). Run 1's finding 6, V's promotion of `XXXSubscriptAssignTupleIndexWalk.fss`, is in V's step 6 now (`CLIMB-BATCH-39.md:1158`) (o).

### 6. The gate and microGPT

**The first gate, red at step 7 only,** on `aa2e278ecd` (code of `0bd4e6a5ba`), 13:18:09 to 14:05:32: `compileAll` with both caches kept (4 s); **0 failures in 4,120 tests in 65 suites**, against run 1's 4,047: `testFast` 3,014 in 60 suites (`CompilerJUTest` 2,020 to 2,036, `OneLibraryJUTest` 117 to 154), `testSystem` 976 (249, 241, 248, 238; from 956), `testSpecData` 130; 72 of 72 atomic runs; no `COUNT DOWN` or `SUITE GONE` line; `testFast` 11 min 42 s, `testSystem` 4 min 3 s, `testSpecData` 51 s (o, the result's `gate`; `gate/summary.txt`).

**The demos** ran once at the gather, 52 of 52 to their end, `Generator2Demo` among them; **the specification** built once at the gather, no warning counted, and the commit stage took that PDF, since nothing after it changed `Specification/` (h).

**microGPT's walk check** at the commit stage: 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' for the APL program (53 s), C4 (44 s) and the Fable C5 (42 s) (o, the result's `microgptWalk`). The three ran at once, so the check took about 53 s, under P-30's minute at the landing and its two minutes since `a45196894e` (i). The summary's six `# microgpt-walk` lines still name no program (`gate/summary.txt`), run 1's process finding 6 (o).

**The red item and its chain.** The review (13:17:56 to 14:12:29) blocked on the failure, naming N and B by the order of the landings; the review judge (14:12:29 to 14:25:28, Opus) ruled land, the program off the list, which the gate's command cannot take from a ruling; the gate judge (14:25:28 to 14:34:50, Fable) ruled a repair of the records; the repair (14:34:54 to 14:39:42) removed the line and added a sentence to step 7's README; the second gate ran step 7 alone (14:39:42 to 15:01:17) (o, `agents.py`). The chain cost 818K and 48.8 minutes (section 8).

#### The delisting of `tests/Array2SliceAtNonzeroBase.fss`, judged

**What fails.** The program's line 15, `s = a[(b0, b1 + 1)#(2,1)]`, reaches the library's `opr #[\I\](r: PartialRange[\I\], size:I): Range[\I\] = r.atMost(size)` (`Library/FortressLibrary.fss:4615`), which calls `atMost` at `Range`'s descriptor on a `LeftRange2D` (JUDGE-gate.md, "What is red") (h). `LeftRange2D` (`Library/RangeInternals.fss:749-751`) inherits `BoundedRange`'s `abstract atMost(n: I): FullRange[\I\]` (`Library/FortressLibrary.fsi:2407`) and `Range2D`'s body `atMost(n_i:ZZ32, n_j:ZZ32): Range2D` (`RangeInternals.fss:221`); on the compiled path the two stand at one parameter type, their return types incomparable, and nothing in `BoundedRange2D` (`:646`) or the objects is below both (c). An object must define each abstract method it inherits (`Specification/basic/traits.tex:640-645`); the library defines this one only by a body whose type is no `FullRange` (c). That is R-1280's case one method over (h).

**The judges' claim, checked in the code (c).** `narrowingBridges` (`compiler/codegen/CodeGen.java:1548-1586`) writes, at each inherited declaration's descriptor, a bridge to the narrowest declaration of equal domain; between two candidates neither below the other it keeps the first it meets (`:1574-1577`, `if (narrowest == null || (oa.lteq(mRange, narrowestRange) && !oa.lteq(narrowestRange, mRange)))`). It meets them in the order of the set that `byName.values()` returns: `MultiMap`'s default constructor makes `HashSet`s (`useful/MultiMap.java:34`, `hashSetMaker` at `:142-145`) of `scala.Tuple3<Functional, StaticTypeReplacer, TraitType>`. A `Tuple3`'s hash combines its elements' hashes; no class of `compiler/index/` defines `hashCode` (`grep -n hashCode compiler/index/*.java` prints nothing), nor does `StaticTypeReplacer` or its superclass `nodes/NodeUpdateVisitor.java` (0 matches). So two of the three elements hash by identity, and the order of a name's candidates follows the JVM's identity hashes; the map's keys, syntax-tree names, hash by class name (F-232). The claim holds.

**The claim, observed in the jars on disk (o).** The rung worktrees whose jars the judges read are gone (the commit stage removed them), so this review read every other compile of `RangeInternals.jar` that the disk holds: 12 jars, 10 distinct compiles by checksum. For each, `cls.py` lists the call in `LeftRange2D`'s and `RightRange2D`'s `atMost` at `Range`'s descriptor (`survey.sh`):

| compile, its time | its code | `LeftRange2D` | `RightRange2D` |
|---|---|---|---|
| climb batch 38b's gate step 7, 12-08 02:21 | 38b's | dies | dies |
| climb batch 38c's gate step 7, 12-08 09:08 | 38c's | runs | runs |
| probes A and B, 12-08 12:22 (four jars, two compiles) | probe's | runs | runs |
| probe B's `testFast`, 12-08 23:08 | probe's | runs | runs |
| probe A's caches, 12-09 00:10 | probe's | runs | dies |
| **run 1's gate step 7, 12-09 04:58** | **the base's** | **dies** | **dies** |
| **the owed rows' worker on `fortress-base39b`, 12-09 07:25** | **the base's** | **runs** | **dies** |
| the main tree's `caches-one`, from the gather's runs, 12-09 12:54 | the merged tree's | dies | dies |
| run 2's gate step 7, 12-09 13:41 | the merged tree's | dies | dies |

"Dies" is `invokevirtual LeftRange2D.atMost:(Tuple)FullRange`, the abstract method that the class lacks, which gives the gate's `AbstractMethodError`; "runs" unpacks the pair with `e1` and `e2` and calls `atMost(FZZ32, FZZ32)`, `Range2D`'s body. Two compiles of the base's code, run 1's gate and the owed rows' worker (whose caches the base build at `ed7fe1a9a3` filled, the base's original tree), wrote both forms for `LeftRange2D`; one compile wrote both forms in two sibling classes. So the bridge is a draw of the order, as the judges said, the program would have failed at run 1's gate had it been listed, and no rung of run 2 is its cause.

**The second gate ran on the failing draw.** Step 7 compiles the one library once and reuses it while its pristine copy exists (`explorations/coordinator/tools/suite-compiled/run.sh:85`); the gate's `RangeInternals.jar` is dated 13:41:08, before the repair, and the second run's log ends at 15:00 (o). So the second gate's 345 passes ran on the compile that kills the program, and the landed tree's step 7 still holds that draw (i).

**Against each decision.**
- **P-103, "The suite's verdict is the check."** The list holds a program because its own asserts pass compiled. A program whose pass is a draw of the compiler's hash order has no verdict that the tree gives: listed, it turns a later gate red or green by the draw. The removal keeps P-103: the list claims no verdict the tree does not give, and the walk suite still runs the program. The list "grows as more programs compile"; this one does not compile into a working class on every compile (i).
- **P-125, a test that parallelism makes fail is fixed, never hidden.** Step 7 runs at `FORTRESS_THREADS=1`, and the variation is the compiler's identity-hash order, not Fortress's tasks, so P-125 does not apply by its words (c, `run.sh` header). Its reason does: a test that fails on some runs shows a defect. The delisting hides it only if it stands alone (i).
- **P-180, a defect is fixed, not recorded and worked around; a ledger row records a defect until its fix lands.** At the landing the defect is in no row: R-996 still says "No site traced" and an effect on bytes only (`explorations/fortress-gap-ledger.md:1272`); R-1280 names `every` only (`:969`); `ledger.py find atMost --all` finds neither; the repair wrote no note because it did not fit and left both rewrites to climb batch 40 (REPAIR-gate.md, item 4) (o, h). The defect lives in the two judges' files, the repair's report, step 7's README and two clauses of `PLAN.md:98` and `:100`, which route the fix and the program's return (o). So the record routes the defect but its own tools do not find it. **Short of P-180** (i).
- **The batch's rule that no rung or repair skips or hides a test to get green.** The repair took a failing listed program off the list, and the gate turned green. In substance it undid rung S's own addition, made on one compile's draw (S's REPORT.md:182); the base's list did not hold the program (`git show c065187c33:explorations/compile-ladder/gate/suite-compiled.tsv | grep -c Array2Slice` prints 0). So the gate's coverage after the batch is the base's plus S's other fourteen and the eleven joins: nothing that the base gated was hidden (o, i).

**The review's ruling on the removal.** It hides no defect that the base gated, and it is right as a record of what the landed tree does. It is incomplete under P-180 until the ledger holds the defect: R-996 rewritten with its site and its effect on which method runs, and R-1280 widened to `atMost` or a row of its own, the program named as the case, before run 3's launch (steps due, item 2). With that, the delisting is a deferral with an owner, not a workaround.

**Where R-996's fix goes.** The curator's word, relayed at 15:07:33 UTC: run 3 if possible, else the very next batch (`coordinator/BOOT.md` at `f1a024f7e3`) (h). By files, rung D is the only rung of run 3 that edits `CodeGen.java` (D's "Files": `VarCodeGen.java`, `CodeGen.java`, `FreeVariables.java`, `MethodInstantiater.java`, `InstantiatingClassloader.java`, `FZZ32.java`); O edits the checker, T and V walk (`CLIMB-BATCH-39.md`, sections D, O, T, V) (c). So D takes it. The stable order was already a settled fix, review-queue item 522 (`review-queue.md:349`), waiting on `PLAN.md`'s list since climb batch 34b; this run shows its cost in behaviour, not only in bytes (h). Three cautions (i): its test must fail on the base, where the failure is a draw, so it varies the identity-hash mode as R-996's own reproducer does (`-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`), or reads the order directly; the review judge's probe first, a print of each tie over one compile of the one library, finds the other bridges that the order now decides (JUDGE-review.md, instruction 5); and `CodeGen.java` is a file the distance stage anchors (`STAGE_ANCHORED`, `climb-batch-workflow.js:1442`), so D checks `shadow-patch.py` and `add-patch.py` against its hunks.

**Whether the program goes back on the list with that fix: not with the order alone.** The judges' order is "file then line then column" (JUDGE-review.md, instruction 5). `Library/FortressLibrary.fsi` sorts before `Library/RangeInternals.fss`, so `BoundedRange`'s abstract `atMost` would be met first, and the class's bridge would call it on every compile: the failure becomes steady, not a pass (i; whichever order by place D builds, it fixes one of the two candidates for good, and by file name it is the abstract one). The program passes on every compile only when the library gives `LeftRange2D` and `RightRange2D` one `atMost` below both inherited declarations, as `BoundedScalarRange` does for scalars (`RangeInternals.fss:594-595`; judge-gate.1, JUDGE-review.md instruction 4, with the rank-3 siblings). The boot note's "back on the compiled list once the order is deterministic" (`f1a024f7e3`) would turn run 3's gate red. Two ways keep his word: run 3 also carries the library's repair, which no rung of runs 3 and 4 edits (`RangeInternals.fss` is in no section's files), as a step of D with its `XXX` run pair first and both stages then owed, since `Library/` is a path they read; or the program returns at climb batch 40's library rung, where `PLAN.md:100` puts it now, R-996's order landing in run 3 alone. The review recommends the first: the repair is settled (`traits.tex:640-645`, R-1280's "The repair is the library's"), small, and in a file no rung of runs 3 and 4 touches (i).

### 7. Misses, the briefing, re-measuring, and the rungs' size

**Misses** are listed by kind in Part 2: 8 found inside the batch (1590 to 1597), 9 by this review (1598 to 1606).

**The expected-failure rule, rung by rung** (`ef39.py`; call ids are the last six characters) (o).
- S: `tJZHtF` (08:11:46), 'Expected failure: OneLibraryRunMatrixRead's run red, NoSuchMethodError ...' echoed for each test, before the first edit (08:16:15) and build (08:17:10).
- N: `VLiRnj` (08:13:24), 'Tests run: 13, Failures: 11', before the first edit (08:15:47) and build (08:16:01).
- W: `ydfCFw` (09:46:57), 'Tests run: 17, Failures: 16', before the first edit (09:48:18) and build (09:48:21).
- B: `DuT5BL` (10:08:45), `ListAddLeftForeignElementRefusedWalk` and `CastErrorUncheckedWalk` red, before the first edit (10:13:38) and build (10:13:58).
- **Four of four held,** the twelfth batch running.

**The briefing's use.** **8 of 8 briefed launches read their briefing; none in its first call, the earliest at call 4, after the skill's load** (o, `brief39b.py`): skeptic N at call 4, 15 s; skeptic W at 6, 15 s; skeptic B at 6, 17 s; skeptic S at 13, 29 s; rung W at 16, 36 s; rung N at 19, 38 s; rung S at 22, 46 s; rung B at 20, 46 s. **Its cost: 146K by the tool's own counts (25.0K, 24.1K, 23.2K, 16.5K, 16.3K, 15.1K, 14.6K, 10.8K), 2.4 % of the run's writes,** against run 1's 177K and 3.0 % (o).

**Re-measuring.**
- **One beyond the rule's exception: the second gate's step 7.** It ran the 345 listed programs again on the code and the one library's compile that the first gate's step 7 had run (the pristine jars of 13:41:08), to print the 345 passes it had printed, 21.6 minutes and 125K; the gate judge added a sentence to step 7's README so that the script would run it (JUDGE-gate.md, instruction 2; the result's `repairGateRerun`, "the tools of step 7 ... changed") (o, h). Part 2, process finding 3.
- Otherwise none: each worker ran its tracks once on its final code; the skeptics of N and B ran the count stage on the base and the head (the exception); the skeptics of S and W ran no stage; the gather built once (40 s) and ran the library order once; the first gate built nothing new (4 s, caches kept); the commit stage built no PDF (o, h).
- **Builds per worker** (`batch-measures.py`): S 7, N 1 and one library order, B 3, W 16, each W build after a walk Java edit, which the build needs; skeptics W 1, B 1 and one order, N 2 (o).
- **Five calls refused** (`events.py`) (o): rung S at 09:01:21 and rung W at 10:36:56, a trial `ledger.py note` refused by the auto-mode classifier as 'Destructive or Unwanted Actions', as rung P's in run 1; skeptic S at 11:12:53, an `rm -rf *` refused by the built-in check; rung S at 08:33:11 and skeptic W at 12:13:13, a foreground `sleep` blocked. Each went on another way.

**The rungs' size, worker with skeptic, per row of the section** (o, `agents.py`).
- S 1,120K and 147.3 agent-minutes (its worker 696K, 113.4; its skeptic 424K, 33.9), 7 rows: 160K and 21.0 a row.
- N 943K and 145.0 (421K, 86.2; 522K, 58.8), 10 rows and two halves: 94K a row.
- W 1,064K and 131.3 (624K, 74.0; 440K, 57.3), 13 rows and two halves, R-1317 narrowed: 82K a row.
- B 769K and 107.7 (431K, 65.6; 338K, 42.1), 4 rows and item 278: 192K a row.
- **The four: 3.90M and 531 agent-minutes for 35 rows closed, 111K and 15.2 agent-minutes a row,** against run 1's 225K and 27.8 (o). The workers 2.17M, 62K a row (S 99K, B 108K, N 42K, W 48K); **the skeptics 1.72M, 338K to 522K each, 28.5 % of the run** (o). Run 1's finding 4 held: a skeptic costs about 400K whatever its rung's rows. Its worker rate of about 140K a row overprices a rung whose rows are one mechanism's cells: N and W wrote about 45K a row (Part 2, process finding 9).
- The rung stage's clock: 4 h 30.3 min (08:07:13 to 12:37:30), against the record's "about 6 hours" (0.74 of the table's 8 h 30 at two agents at a time); the rungs ran two lanes, S then B, and N then W (o, h).

### 8. The cost in three spans

Each span is `spend.py` from its start less `spend.py` from its end, over the session's `subagents/` folder, its seven workflow folders, the project's folder and `-home-user-fortress-landing-39`, which holds the record-landing's two headless writer streams; a transcript counts in the span where it last changed. `spend.py` leaves out the coordinator's own transcript, counted apart by message time (`coord39b.py`); this review's transcript changes after every bound and cancels (o). Printed totals: 13.58M from 05:24:02, 8.66M from 07:21:23, 8.52M from 07:23:26, 6.33M from 08:07:10, 0.41M from 15:02:46 (o).

- **Span 1, run 1's landing work, 05:24:02 (`ed7fe1a9a3`) to 07:23:26 (`449d3f42e1`, the revival-page script's fix): 5.06M** (o); to the record-landing workflow's last commit, `65c3e00f9d` (07:21:23), 4.92M, and 0.14M in the two minutes after it, the push and revival-page agents (last changed 07:21:34 and 07:21:44), with `e5722b9b9e` (07:22:15) and `449d3f42e1` after it. With the coordinator's 92K over 60 messages: **5.15M.**
  - **The record-landing workflow `wf_9f56956a-380`, 05:58:40 to 07:21:44: 2.57M** in its 14 agents (sort 482K, page 478K, check 390K, judge 248K, admission 236K, skill cold read 145K, cold read 123K, land 81K, write 79K, fix 79K, revival page 77K, skill writer 70K, push 68K, skill fixes 15K), with its headless writers 599K (two streams in `-home-user-fortress-landing-39`, 291K and 215K; the skill writer's stream in the project's folder, 92K): **3.17M.**
  - Run 1's post-batch review, 1,178K (05:27:17 to 06:11:19).
  - The C5 probe, 319K (05:27 to 05:41), and the ladder after run 1, 257K (05:59 to 06:26), the second a step of run 2's preparation that ended in this span.
  - Run 1's commit agent's tail, 147K (last changed 05:25:12).
  - So run 1's post-batch review and record-landing workflow with its writers cost 4.35M, against 5.12M by the same count for run 3 of climb batch 38 (`reviews/batch-39-review.md`, section 8); the record-landing workflow wrote 1.45M less than 38c's, with 14 agents against 25 (o).
- **Span 2, the preparation, 07:23:26 to 08:07:10, 44 minutes: 2.19M by the rule** (o): the Fable review's resumed session `034fe6cc` 1,603K, the amendment worker 435K (07:30:53 to 07:50:42), the owed rows' worker 145K (07:22:37 to 07:30:31). By message time the Fable session wrote 904K in this span and 699K before 05:24:02, which run 1's review counted in its span 2 (o, `coord39b.py`). So the span wrote about **1.48M**, 1.53M with the coordinator's 44K over 42 messages; with the ladder of span 1, run 2's preparation cost about 1.79M, against run 1's 5.26M (i).
- **Span 3, the run, 08:07:10 to `2f1b01c2d1` at 15:02:46: 5.92M** (o), and the commit agent's 138K, last changed 15:03:48: **the batch 6.06M** (`batch-measures.py`). No other work ended in the span. The coordinator wrote 34K over 36 messages.

So run 1's landing cost 5.06M (5.15M with the coordinator), the preparation about 1.5M in its own span, and the run 5.92M in its span, 6.06M with its commit agent.

**By role, the whole run** (writes, then share; `batch-measures.py`) (o): rung workers (4) 2.17M, 35.9 %; skeptics (4) 1.72M, 28.5 %; review 500K, 8.3 %; gather 496K, 8.2 %; the two judges on the merged tree 469K, 7.7 %; gates (2) 266K, 4.4 %; the repair 224K, 3.7 %; commit 138K, 2.3 %; disk 66K, 1.1 %. First calls 1.09M, 18.0 %, 11 cold. No cache refill, no refusal cycle. Every agent on Opus but the gate judge, on Fable.

**Against the record:** "about 6.7 million tokens written, 7.9 million with the reserve. The range is 5.3 to 9.7 million. About 8 hours, 10.5 with the reserve; 12.5 if the table's minutes hold." (`CLIMB-BATCH-39.md`, "Cost and time") (h). **6.06M: 10 % under the estimate, inside the range; 6 h 56.6 min (08:07:10 to the commit stage's last record, 15:03:48), 13 % under 8 hours.** By part (o): the rungs with their skeptics 3.90M against "about 5.4 million" (S 1.12M against 1.8M, N 0.94M against 1.4M, W 1.06M against 1.2M, B 0.77M against 1.0M); the fixed roles 1.34M against "about 1.3 million" (gather 496K, review 500K, gate 141K, commit 138K, disk 66K); the reserve 0.82M against "about 1.2 million and 2 hours 20 minutes": two rulings, a repair and a gate of step 7, 48.8 minutes, for one finding. Without the red item the run would have cost about 5.24M and ended near 14:15 (i).

### 9. Events

**No VM restart and no stop.** The machine has been up since 04:37:03 (`uptime -s`); the journal holds one `launched` line, 17 `started` and 17 `result` lines; no rung's report names a second launch (RECORD.md, opening) (o, h).

**No commit other than the batch's fell between the gather's start and the push.** The gather started at 12:37:30 from `c065187c33`; `main`'s reflog from then holds the batch's eleven commits, `c27be39363` to `2f1b01c2d1`; `origin/main` moved to `2f1b01c2d1` at 15:03:05 (o). The coordinator's four commits came after the push (o).

**Five tool calls were refused** (section 7). **No agent received text from outside its brief:** no '<agent-message', 'Another Claude session' or 'sent a message while you were working' stands in any of the 17 transcripts (o, `events.py`). No foreground call ran past 250 s (o). **After the landing**, the curator raised P-30's limit to two minutes and sent R-996's fix to run 3 if possible (15:07:33 UTC, relayed in the boot note at `f1a024f7e3`) (h).

## Part 1. Conformance

No departure from a decision of the curator's landed. Every fix builds its fork's default within the decisions it names; where a default could not be built whole (N1's six functions, S1's clause at a later call, B's section site, W's expected type through an `if` or a supertype), the rung reported the row not small, filed the case as a row or an `XXX` test, or left it by its decision. **One finding bears on how his word of 15:07:33 UTC is carried out** (finding 2).

### Findings for the record, with no decision of his changed

1. **The delisted program's defect is in no ledger row** (section 6). R-996 says "No site traced" and an effect on bytes; R-1280 names `every`; the repair wrote no note, the note not fitting, and left the rewrites to climb batch 40 (REPAIR-gate.md, item 4). P-180's "A ledger row records a defect until its fix lands" asks the row now, all the more since run 3 takes R-996's fix: D's briefing reads R-996's row. Owed before run 3's launch, while no gather runs: R-996 rewritten by `ledger.py rewrite` with the site (`CodeGen.java:1574-1577` over `MultiMap.java:142-145`), the effect (which method a bridge calls, `AbstractMethodError` at `Range`'s descriptor), and the two draws of the base's code (section 6's table); R-1280 widened to `atMost` at both descriptors, or a row of its own, naming `tests/Array2SliceAtNonzeroBase.fss:15` and its delisting (C).
2. **The program's return needs the library's repair, not R-996's order alone** (section 6). By the judges' own order, file then line, `FortressLibrary.fsi` sorts before `RangeInternals.fss`, so a deterministic order would write the dying bridge on every compile; the boot note's "back on the compiled list once the order is deterministic" would turn run 3's gate red. His word asks the program back with the fix; two ways keep it: D also takes judge-gate.1's repair of `BoundedRange2D`'s `every` and `atMost`, in a file no rung of runs 3 and 4 edits, with both stages then owed; or the program returns at climb batch 40's library rung. Recommended: the first (i). This is the one decision of the review that bears on his word, and the coordinator's to take at run 3's amendment, unless he wants it put to him.
3. **Step 7 still holds the failing draw.** Step 7 reuses its one compile of the one library (`run.sh:85`), so the second gate's green ran on the compile that kills the program (o). Every gate until R-996 lands can flip a listed program that reaches a tie, as this one flipped between run 1's gate (dying) and S's step 10 (working): a false red for the batch, a real defect for the tree (i). That is a reason for his routing into run 3, and for the probe of ties first (JUDGE-review.md, instruction 5) (C).
4. **The numerals audit's open question 1 has no home, and is settled.** `q: QQ = idg(0.5)` and `u: NN32 = idg(5)` for `idg[\T\](x: T): T`: walk refuses, the checker accepts (the audit's cells gen.16 and gen.17, at its base). The audit put it to him as a question with the default "(a), the text as written, with the checker's acceptance recorded as a departure" (`reviews/numeral-places-audit-2026-12-08.md`, "Questions for the curator", item 1); a grep of `review-queue.md`, `PLAN.md`, POSITIONS and the ledger for `idg`, `gen.16` and the question finds nothing (o). W built walk's answer, saying "No decision answers the open question" (W's decisions). One does: P-173 gives a numeral at "an unbounded type parameter" its default, and `inference.tex:75-90` lets the expected type fix only a type parameter that the return type mentions other than as its whole type, so `T` is `RR64` or `ZZ32`, and the binding is refused; the audit's reading (b) contradicts a decision of his, so it is not defensible without changing P-173 (i). Owed: a row for the checker's acceptance, after its run on the landed build (the rule of `a0cfc66722`), on `PLAN.md`'s checker line, and the audit's question closed as settled. Its second question, a numeral under `typed`, is R-392's (D).
5. **R-12 turned from a stop into a silent wrong value** (section 1, W). `[[\RR64\] 1 2 3]` is a `ZZ32` array with no error. Recorded on R-12 and its test routed (review-routed.4), but the fix has no owner: `Evaluator.forArrayElements` is in `Evaluator.java`, which run 4's rung H edits; P-180 asks it soon (D).
6. **R-1364's close does not carry `:4060`,** as the record asked (`CLIMB-BATCH-39.md:965`, `:1564`); the row's history line still cites `Library/FortressLibrary.fss:4028` for `MappedGenerator`'s `seq(self)`, which stands at `:4060` at both landings (`git show ed7fe1a9a3:Library/FortressLibrary.fss | grep -n 'seq(self): SimpleMappedSeqGenerator'` prints 4060) (o). A closed row takes no note (RECORD.md, "Rows rewritten or noted", R-1323), so the citation stays wrong in history; nothing for run 3 (B).
7. **Run 2 moved citations of run 3's sections outside the files that the record's re-read list names.** The list names `CodeGen.java`, `Evaluator.java`, `impls/Functionals.scala` and `Misc.scala` (`CLIMB-BATCH-39.md:1477`). Moved (o, `cites.py` on lines 1062 to 1174): D's `CodeGen.java:8632` (now `:8815`), `runtimeSystem/MethodInstantiater.java:231` (`:236`) and `changes.tex:2308` (`:2314`); O's `changes.tex:3257` (`:3263`); T's `Evaluator.java:205`, `forTryAtomicExpr` (`:216`); **V's `LHSEvaluator.java:134-140`, the swap of a literal's first two extents, now in `libraryArrayAt` at `:168-174`, which W extracted from `libraryArray`.** V's `OverloadedFunction.java:968-975` and `:1107` hold; R-1359's row cites `OverloadedFunction.java:2747-2832` at `ed7fe1a9a3`, where W added lines at `:2777` inside `bestMatchWithCoercion` (`:2750`) (o). Run 4's sections have eight such citations (E's `CodeGen.java:2657` and `:2078`, H's `Evaluator.java:585` and `MethodClosure.java:93`, A's `changes.tex` and `List.fss:94`), which run 3 will move again (C).
8. **The record's review list misnames the team's tests.** "Team tests whose asserts change (runs 2 to 4): `TupleOrderMixedRefused` (W ...), `AnyListElementTypeWalk` and `CharCodePointOutOfRangeWalk` (B)" (`CLIMB-BATCH-39.md:781`) names three revival tests; the team's that changed are `XXX5r.test`, `XXX6at.test`, `XXXPatternMatchingc.test` and `ArrayListQuick.fss` (section 2) (B).
9. **The review's blocking finding blamed N and B by the order of the landings.** S's report said the fifteen were not run on the base (REPORT.md:182), and run 1's gate's jar of the base's code, on disk under `tmp/gate-batch-39/`, held the dying bridge (section 6). A reading of that class would have shown the cause before two judges (D; Part 2, process finding 4).

### Corrections owed in the record

- **The ledger:** R-996's and R-1280's rewrites (finding 1); a row for the checker's `idg` acceptance after its run (finding 4).
- **The boot note:** "back on the compiled list once the order is deterministic" to "once it passes on every compile, with the library's repair" (finding 2).
- **The batch record, at run 3's amendment:** D gains R-996 and, if taken, the library's repair, its files and stages; V gains R-1359, R-1358 after a trace, and R-713's test; the moved citations (finding 7); the review list's team tests (finding 8), for the record's history.
- **`PLAN.md` and the queue, at the record-landing:** RECORD.md's list of 22 lines that name a closed row ("PLAN.md and review-queue.md lines that name a closed row"); the batch's line out of phase 4 into `PLAN-history.md`; `PLAN.md:12`'s "Next"; judge-gate.2's clause moved from climb batch 40's code-generator line to run 3 at the curator's word; the audit's question 1 closed (finding 4).
- **FACTS:** none owed by this run beyond the record-landing's pass.
- **The skills:** Part 3.

## Part 2. Did the practice hold

### The practice's measures, the last five runs

(B38 run 1; B38 run 2; B38 run 3; B39 run 1; B39 run 2.) The figures before B39 run 2 are `reviews/batch-39-review.md`'s, Part 2 (h); B39 run 2's are this review's (o).
- Written: 6.35M; 9.12M; 4.03M; 5.97M; 6.06M.
- The tier: Opus, the second ruling on Fable; Opus; Opus; Opus; Opus, the second ruling on Fable.
- Launches lost to restarts or the disk: 2 killed by VM restarts, resumed; 2 by the coordinator's stop after a /clear, 2 by a VM restart; 0; 4 by two VM restarts, about 0.94M spent again; 0.
- Per landed rung: 1.59M; 2.28M; 1.34M; 1.49M; 1.52M.
- Rows closed against rows opened: 18 against 20; 18 against 19; 15 against 10; 19 against 10; 35 against 15.
- Written per row closed: 0.35M; 0.51M; 0.27M; 0.31M; 0.17M.
- First calls: 1.25M, 13 cold; 1.62M, 14 cold; 0.71M, 7 cold; 0.96M, 9 cold; 1.09M, 11 cold.
- Cache refills: 0 each time.
- Refusal cycles: 0; 1 rung (T), 215K; 0; 0; 0.
- Rulings and repairs on the merged tree: 1.54M, two rulings, two repairs, two more gates; 0; 0; 0; 0.82M, two rulings on one finding, one repair of the records, one gate of step 7.
- Skeptic fix commits (defects of the change): 14 (5); 23 (5); 13 (5); 9 (0); 16 (4).
- Distance: 0 each time.
- Count stage at the gate: about 109 s; about 75 s; about 68 s; about 72 s; about 79 s.
- Distance stage at the gate: 169 s; 190 s; 122 s; 153 s; 149 s, beside `testFast`, on a 2.30 GHz Xeon.
- Skill's load: about 15 %; about 9.5 %; 12.7 %; 14.4 %; 1.83M characters read, about 0.76M tokens at 2.41 characters a token, 12.6 % (`skill.py`); `revival-changes.md` read whole by 15 of 17 launches, all but the commit stage and the disk check.
- Briefing, by the tool's counts: 2.7 %; 2.4 %; 3.6 %; 3.0 %; 2.4 %.
- The statement of the expected failure in the call that first runs a test: 4 of 4; 4 of 4; 3 of 3; 4 of 4; 4 of 4.
- microGPT's walk check: 7 of 7 both; 7 of 7 both; 7 of 7 both; C4 and the APL program 7 of 7, the Fable C5 stopped after 2 checks; all three 7 of 7.
- Items put on his list that are no real fork: 2 of 2 (B38 run 3); 1 of 1 (B39 run 1); none put on his list here, 57 of 57 items sorted right.

### Process findings

Numbered for the coordinator, who improves the batch script and the practice from them between batches.

1. **A rung lists a program on one compile's draw.** S listed fifteen programs from one run of step 7 on its own tree, none run on the base (S's REPORT.md:182); one passed by the hash order's draw and failed at the gate. The cost: two rulings, a repair and a gate of step 7, 818K and 48.8 minutes (section 8). The cure is R-996's fix, which run 3 takes at his word. Until it lands (mine): a rung's step 10 reads, for each program it would list, whether the gate's last landed compile of the one library (`tmp/gate-batch-<N>/suite-compiled/one/root/pristine/`) holds the same bridges in the classes the program's run reaches, a reading of class files, or lists only after a second compile of the one library, about 220 s.
2. **One finding took two judges.** The review judge's land ruling delisted the program, which the gate's command cannot take from a ruling, and the gate, already run and red, escalated the same finding (judge-gate.3). The cost: the gate judge, 206K and 9.4 minutes. Proposed (the judges'): the script takes a judge's ruled leavers into `expectedMoves`, or a land ruling that delists a program counts as a repair of the list.
3. **A repair that only deletes a failing line from the list reran step 7.** The second gate's step 7 ran the 345 listed programs again on the same code and the same compile of the one library (section 7), 21.6 minutes and 125K, triggered by a README sentence that the judge added for that purpose. Proposed (mine): the script counts a repair whose only change to step 7's inputs is the deletion of the failing lines from the list as answering those lines (`failingAnswered`), runs nothing, and the commit stage lands the gate's `list.tsv` less them.
4. **The review named rungs by the order of the landings.** Its blocking finding named N and B without reading whether the base's code passes the program; S's report had said it was not run there, and the base's compile sat in run 1's gate folder (Part 1, finding 9). Proposed (mine): for a newly listed program that fails, the review reads the last landed gate's verdict or class files for it before it names a rung.
5. **A delisting left the defect out of the ledger.** The repair's note did not fit, and the brief let both rewrites wait for climb batch 40 (Part 1, finding 1). Proposed (mine): a repair that delists a program writes the whole new line of the row that holds its cause, or a new row, in its commit.
6. **Fixed defects still grow FACTS:** +10,054 characters while 35 rows closed, each rung adding an entry, F-458 alone 2,446 characters (run 1's process finding 5; 38c's 6; not adopted).
7. **The gate's walk-check lines name no program** (run 1's process finding 6, not adopted): `gate/summary.txt`'s six `# microgpt-walk` lines (o).
8. **The same two tool refusals, again.** A trial `ledger.py note ... --check` refused by the auto-mode classifier as destructive (S, W; run 1's P), and a foreground `sleep` blocked (S, skeptic W; run 1's G) (section 7). Proposed (mine): the brief says how to test a note's fit without `note`, and that waits use `wait_for`.
9. **The price rule fits skeptics, not mechanism rungs.** Run 1's rule, about 140K a row for a worker plus about 400K a skeptic, held for the skeptics (338K to 522K) and for S's and B's workers (99K and 108K a row), and overpriced N's and W's, whose rows are one mechanism's cells (about 45K a row); the run came in 10 % under (section 8). For run 3 (D 4 to 5 rows, O 4, T 2, V 2 to 6), the rule gives about the record's 4.4M; D's R-996 with its probe and the library's repair add about 0.3 to 0.5M (i).
10. **Of run 1's process findings:** 1 not tested (no rung added a library operator that microGPT calls); 2 held (no record fork reached the queue); 3 not tested (no launch killed); 4 adopted in run 2's price and held for the skeptics (finding 9); 5 not adopted (finding 6); 6 not adopted (finding 7); 7 not adopted, `check39.js` lists no moved citation, and the record's re-read list missed three files (Part 1, finding 7).

### Misses, by kind

Numbered on from `batch-39-review.md`'s 1589.

Found inside the batch:
- **The record's words wrong or short, caught by a rung:** 1590, R-1318's site runs on neither path (B); B's tests named in `compiler_tests/`, where the prelude lacks `QQ`; R-980's site named in `Numerals.radixPoint`, which would refuse a numeral at `QQ` (W); N1's six functions not all replaceable for the rows (N).
- **Defects of a change, caught by the skeptic:** 1591, `foldedQuotientAt`'s `1/0` as `Infinity`, a loud failure turned quiet, and `outOfRangeAt`'s `atomic` body (N); `readsNoVariable`'s operator run after earlier assignments (B); a field assigned inside its object (W).
- **Defects of the tree found and filed by skeptics, not the batch's:** 1592, R-1368 to R-1371, R-1373, R-1374, R-1375, and W's seven siblings as `XXX` tests.
- **Rows not small:** 1593, R-1318; R-1316's checker half; R-1317's if.11.
- **The record's text wrong, caught by a skeptic or the review:** 1594, W's overstated reach in record.md and REPORT.md; B's direct elements; N's citations; R-1375's note; F-137's dangling sentence; RECORD.md's citation off by one; two reserved points the gather missed.
- **Step 7's failing candidates, routed by the review:** 1595, R-1377 to R-1380 filed, R-1373 widened.
- **A listed program's pass was a draw, caught by the gate:** 1596, `tests/Array2SliceAtNonzeroBase.fss`.
- **A cause misnamed by the review, caught by the judges:** 1597, N and B named by the order of the landings.

Found by this review:
- 1598, the delisted program's defect in no ledger row (Part 1, finding 1);
- 1599, the program's return needs the library's repair beside R-996's order (finding 2);
- 1600, step 7's reused compile keeps the failing draw in every later step 7 of the tree (finding 3);
- 1601, the audit's open question 1 without a home, settled by P-173, the checker's acceptance without a row (finding 4);
- 1602, R-12's loud-to-quiet change with no owner for its fix (finding 5);
- 1603, R-1364's close without `:4060` (finding 6);
- 1604, run 3's citations moved outside the re-read list, V's step 5 into `libraryArrayAt` (finding 7);
- 1605, the record's review list misnaming the team's tests (finding 8);
- 1606, FACTS grew by 10,054 characters while 35 rows closed (process finding 6).

**Against the earlier notes.** 8 kinds of miss inside the batch, against run 1's 7. No departure from a decision of his landed; no item goes to him as an ask; one finding bears on how his word is carried out.

## Part 3. For the skill writer

The sentences of `fortress-repo` that the landing makes false, read on `main` at `f1a024f7e3`; the batch changed no file under `.claude/skills/` (o). A grep of both skills for the 35 rows closed, R-340, R-12, R-1317 and R-1318 finds the passages below (o). The proposed wording is mine; the writer keeps the skill's form. The revival changes are in `compile-ladder/climb-batch-39b/RECORD.md`, "Revival changes, for the skill writer": S's, N's, B's and W's.

**On the record's list ("For the skill writer", "After run 2"), checked at their lines:**
1. `references/compiler.md:191`, the `comprises` bullet: "Where the variable is a size, a compiled call that passes a value of such a trait where a listed type is expected fails the JVM's verification (ledger R-1173)." False since S (`c27be39363`): the call instantiates the callee when it runs (`compiler_tests/NatOpenRun`; F-456). Proposed: "Where the variable is a size, a compiled call that passes such a value where a listed type is expected instantiates the callee when the call runs. A later call on the value that such a call returns dies (ledger R-1369), and so does an array of a tuple type at such a size (R-1371)."
2. `references/compiler.md:153`: "A numeral with a radix point at a place that fixes no type, which rounds to an infinity at `RR64`, gives `Infinity`, as under walk (ledger R-980)." False on both paths since N and W: refused (`compiler_tests/RadixNumeralInfinityRefused`, `tests/RadixNumeralInfinityRefusedWalk.fss`). The bullet goes; R-1376 holds the folded constant's case under walk.
3. `references/compiler.md:155`: "As a `typecase`'s selector, a numeral keeps its own type ... (ledger R-963). Bind the selector to a variable first". False since N: the selector takes its default (`compiler_tests/NumeralTypecaseSelector`). The bullet and its workaround go (P-180).
4. `references/compiler.md:156`: "A `label` block that ends in a numeral, where an `exit ... with` gives the block a `ZZ32` value, stops the code generator (ledger R-340). Bind the numeral to a typed variable first". False since N for that case (`compiler_tests/LabelNumeralValueCompiled`); R-340 stands for a tuple clause's spread (`XXXTupleClauseSpreadRungG`). Rewrite to R-340's new line, or go.
5. `references/interpreter.md:14`: "Walk fixes no static argument by an expected type, so `takesBox64(mk())` fails". False in general since W: a binding's, field's, assignment's or return's declared type fixes a type parameter that the return type mentions other than as its whole type (F-459). Proposed: "Walk fixes a static argument by a declared type of a binding, a field, an assignment or a return, as `inference.tex` gives it, but not by a parameter's type at a call, so `takesBox64(mk())` fails, 'got arg BoxT[\Any\]' (ledger R-705)."
6. `references/interpreter.md:43`: R-980's numeral "gives `Infinity`, with no error, on both paths". False: refused on both. Goes.
7. `references/interpreter.md:45`: "Walk does not promote the elements of a tuple or varargs: it takes their join (ledger R-395, R-511, R-1211, R-1249)." False since W: each converts at the narrowest type that holds them; where none is narrowest, walk keeps their join, until P-12. Proposed: "Where no type is narrowest among a varargs' or a tuple's elements, walk keeps their join, where the rules give the type parameter's bound (`inference.tex:86-93`; settled by P-12)."
8. `references/interpreter.md:49`: "an array literal assigned to a variable of an array type ... is not built into an array: 'Type mismatch assigning' (ledger R-1025)." False since W (`tests/ArrayLiteralAssigned.fss`). Goes.
9. `references/library.md:29`: "it refuses numbers of two run-time types at one position, as `(1,2) < (1,2.5)` (ledger R-1211)." False since W: `true` (`tests/TupleOrderMixedWalk.fss`). The clause goes; R-774's half stays.

**Sentences that hold, met by the batch:** `references/revival-changes.md`'s "Numbers" (`:86-99`), which states the rules that N and W now build; `references/interpreter.md:57`, walk's switches, which B's fix of the live desugarer does not change; `SKILL.md`'s phase list, the fold among each path's phases (c).

**Not made false by the landing, but owed:** `references/interpreter.md:47`, walk's 'Ambiguous coercion' among declarations that apply only with coercion, names no row; R-1359 holds it (the boot note's item for the next skill-writer task) (o).

**New traps, which go to the coordinator, not the skill:** the auto-mode classifier refuses a trial `ledger.py note --check` (third time); a foreground `sleep` is blocked (third and fourth time) (Part 2, process finding 8).

## Part 4. Routing

The routing check of the manual's "After the landing: the coordinator's routing", step by step (`coordinator/climb-batch-workflow.md:312-327`). Each row and item below was checked against POSITIONS and INDEX first: no POSITIONS entry and no INDEX line names R-1366 to R-1380, R-1317 or R-1318 (o, a grep of each); R-996 is named by one INDEX line (`reviews/batch-35-review.md`'s) and by review-queue item 522, "Is the order of the code generator's output made stable before the switch-over's work starts (R-996)? Settled or stale. P-180 and the list for the batch after hold it" (`review-queue.md:349`) (o): a settled fix, never built.

**Step 1, each decision named in one line:** section 3. **Step 1a, the base build of the landed tree:** `/home/user/fortress-base39c` at `2f1b01c2d1`, its `tmp/build.log` ending 'EXIT=0'; no commit since touches the original tree (`git log 2f1b01c2d1..HEAD -- . ':!explorations' ':!docs' ':!.claude' ':!research'` prints nothing) (o).

**Step 2, every open row and item filed.**

*The items for him:* none from this run (section 3).

*The rows the run opened and left, each with its `PLAN.md` line* (o, `grep -c "R-<n>\b" PLAN.md` at least 1 for each of R-1366 to R-1380, R-1317 and R-1318). Homes that run 3's files allow, by its sections' "Files" lines (c), for the amendment to weigh under P-180:
- **R-996 (the bridge order) and the delisted program:** run 3's rung D, at the curator's word (section 6); the library's repair with it, or climb batch 40's library rung (Part 1, finding 2). judge-gate.2's clause moves from `PLAN.md:98` to run 3.
- **R-1367**, walk running a plain declaration over a more specific `bool` or `opr` generic: run 3's rung V, whose `values/OverloadedFunction.java` is walk's dispatch, after a trace; else `PLAN.md`'s walk line.
- **R-1368, R-1369, R-1371**, the run time's and the code generator's opened sizes: in D's files (`CodeGen.java`, `MethodInstantiater.java`, `InstantiatingClassloader.java`); D's P-180 list says why each stays if it does; their line is `PLAN.md:98`.
- **R-1366, R-1370, R-1372 to R-1375, R-1378 to R-1380**, the checker's: `PLAN.md:96`; R-1373 is `numeralMeeting`'s fallback in `impls/Functionals.scala`, rung O's file, if O's trace finds it small.
- **R-1376, R-1318's walk half, R-1317's if.11:** `PLAN.md`'s walk and Q-walk lines; no rung of run 3 edits `Numerals.java` or walk's assignment.
- **R-1377:** the line for test edits that the static rules ask.

*Rows and items that no list holds yet, owed before run 3's launch while no gather runs:* R-996's and R-1280's rewrites (Part 1, finding 1); the checker's `idg` acceptance as a row after its run on `/home/user/fortress-base39c` (finding 4); R-12's fix, its home run 4's rung H by `Evaluator.java`, else climb batch 40's walk line (finding 5).

*Record defaults.* X1 to X3, S1 to S3, K2, N1, W1 and B1 landed; the reserved points close as landed (section 3).

*Queue and PLAN lines that the landing built or made stale.* RECORD.md's list of 22 lines, read here at `2f1b01c2d1` ("PLAN.md and review-queue.md lines that name a closed row"); `PLAN.md:12`'s "Next"; the batch's line in phase 4 (`PLAN.md:51`) into `PLAN-history.md` in its landed form.

**Rows and sections of runs 3 and 4 whose text run 2 changed, by name** (o, the ledger's diff and the sections).
- No row of D, O, T, V, E, C, H or A was closed or rewritten by run 2 (`ledger.py heads` at both commits) (o).
- **The files that run 2 edited under later rungs:** `CodeGen.java` and `MethodInstantiater.java` (S; D, E), `impls/Functionals.scala`, `Misc.scala`, `Decls.scala` (N; O, C), `Evaluator.java` (W; T, H), `LHSEvaluator.java` and `OverloadedFunction.java` (W; V), `List.fss` (B; A cites it), `changes.tex` and `inference.tex` (S, the gather; A). The citations that moved are Part 1, finding 7.
- **Rung A's sentences (run 4):** the gather corrected N's and W's sentences in `changes.tex` and `inference.tex:507-516` already; `aggregate.tex:132`, W1's departure, stays for A (RECORD.md, "Left for the coordinator") (h).

**Step 3, FACTS:** nothing owed by the run; the commit stage wrote F-53 and F-240. **POSITIONS:** P-30 changed at his word after the landing (`a45196894e`); nothing owed by the run.

**Step 4, the skills:** Part 3, for the record-landing's skill writer.

**Step 5, run 3 after step 4,** so that its workers read the updated skill.

**Step 6:** this review.

**The manual and the script:** process findings 1 to 5, 7 and 8. The walk check's time and P-30's two minutes are already in the manual and the script (`9ae1a6f08b`) (o).

## What I did not do

- I built nothing and ran no suite, stage, JVM or Fortress program; no `javap`. I read class files with a reader of the class-file format, on jars that runs had left on disk. I changed no code, test, specification text or entry of the record. I wrote this file and its line of `INDEX.md`.
- I read the run's transcripts through scripts, the journal and the result by key, and printed none whole. For spans 1 and 2 I read the transcripts' labels, times and writes, not the coordinator's messages.
- These are by reading, not run: that a deterministic order by place writes the dying bridge (section 6); that the second gate's green ran on the dying draw (from the jar's date and `run.sh:85`); that the checker still accepts `q: QQ = idg(0.5)` at the landing (the audit's run, at its base); the homes of Part 4; the price of run 3's additions.
- I did not check each rung's reported runs against its logs; the skeptics, the gather, the review and the gate did, and I cite them.
- The judges' jars of S's worktree are gone; I confirmed their reading on other compiles of the same code, not on theirs.

## The steps due before run 3's launch

1. **The landing's own steps** (`coordinator/references/batch.md`, "The landing"): step 1, the tasks swept (the boot note at `1ce396fec8` names it first among the landing steps); step 2, each decision named in one line, from section 3; step 3 is this review; step 4, **the record-landing workflow** with `batch: '39b'`, `base: 'c065187c33cae16f2c150c4a1bbbe8db4a026d3a'`, `landing: '2f1b01c2d127ddd42bc43a50f529fd02abd646e7'`, once this review has pushed, with the corrections of Part 1, the batch's line into `PLAN-history.md`, judge-gate.2 moved to run 3, the audit's question 1 closed, and Part 3's nine passages. Run 3 starts after its skill update (the manual's step 5).
2. **The ledger, owed now, while no gather runs:** R-996 rewritten with its traced site, its effect on which method runs and the two draws of the base's code; R-1280 widened to `atMost` at both descriptors, or a row of its own, naming `tests/Array2SliceAtNonzeroBase.fss:15`; the checker's acceptance of `q: QQ = idg(0.5)` and `u: NN32 = idg(5)` as a row, after its run on `/home/user/fortress-base39c` (the rule of `a0cfc66722`) (Part 1, findings 1 and 4).
3. **The ladder run again on the landed build** (`compile-ladder/plan-38/probes/ladder.sh` on `/home/user/fortress-base39c`), its count and walls reported to him: S's 29 programs passed on S's head; the 46 others have not run since run 1's ladder, and rungs 16 and 17 are the milestone's next programs (`CLIMB-BATCH-39.md`, "The measures").
4. **Run 3's sections read again and amended** (the record's "After run 2's landing"):
   - **D takes R-996, at his word of 15:07:33 UTC.** D is the only rung of run 3 whose files include `CodeGen.java`; O, T and V edit the checker and walk. Its steps: the probe of ties over one compile of the one library first (JUDGE-review.md, instruction 5); its test, failing on the base, which must show both draws, by the identity-hash mode of R-996's reproducer or by reading the order; the candidates in their declarations' places; `shadow-patch.py` and `add-patch.py` checked against its hunks.
   - **`tests/Array2SliceAtNonzeroBase.fss` goes back on the compiled list when it passes on every compile, which needs the library's repair beside the order** (Part 1, finding 2): recommended, D also takes judge-gate.1, `BoundedRange2D`'s abstract `every` and `atMost` with bodies in `LeftRange2D`, `RightRange2D` and `FullRange2D` and the rank-3 siblings where they show the case, its `XXX` run pair of `((0,0)#).atMost(2,1)` first, R-1280 closing with it; `RangeInternals.fss` is in no section of runs 3 and 4; D's "Not: the library" and "The stages. None" change, both stages then owed once on its last commit. Then step 10 relists the program on D's tree. Else the program returns at climb batch 40's library rung, and the boot note says so.
   - **V takes R-1359** (walk's coercion tie; `bestMatchWithCoercion` at `values/OverloadedFunction.java:2750`, its row's `:2747-2832` moved by W's hunk at `:2777`), and **R-1358 after a trace** (walk's dotted call that ignores a generic method's bounds; its test `tests/XXXGenericMethodWrittenBoundsWalk.fss` is on step 7's list, so a promotion renames a listed program). **V's step 6 already promotes `tests/XXXSubscriptAssignTupleIndexWalk.fss`, its list line following the rename** (`CLIMB-BATCH-39.md:1158`): done at the amendment for run 2. **V's step 5 cites `LHSEvaluator.java:134-140`, now `libraryArrayAt` at `:168-174`** (W's extraction).
   - **R-713's walk test, which asserts the defect** (`tests/OverloadTwoBoundsClosedTraitExclusionWalk.test`, `load_exception_contains=fails the Meet Rule`), **becomes an `XXX` test in V**, whose `values/OverloadedFunction.java` holds walk's Meet Rule check (`ruleFailure`, `:543`, `:573`, `:577`) and whose section edits walk's load checks (steps 1 and 2); V fixes R-713 where it is small (P-45, P-157), else writes the `XXX` test asserting the rules' answer, the pair loading. The test is not on step 7's list (o).
   - R-1367 to V and R-1368, R-1369, R-1371 to D's P-180 lists, each for a trace (Part 4).
   - The moved citations of Part 1, finding 7: D's `CodeGen.java:8815`, `MethodInstantiater.java:236`, `changes.tex:2314`; O's `changes.tex:3263`; T's `Evaluator.java:216`.
   - The price: about 4.4M by the rule as in the record, plus about 0.3 to 0.5M for D's additions (Part 2, process finding 9).
5. **Run 4, noted now for its preparation, not run 3's:** rung C takes R-1350 (an object expression's untyped field; its site in `impls/Misc.scala`, C's file, its row's `:403-406` and `:416-418` cited at `d503b733f2` and moved by N's edits since); rung E takes R-1349 (a field initializer that reads an earlier field; `CodeGen.forVarRef`, E's file, its row's `:7336-7343` and `:7345-7357` at `d503b733f2` moved by S's and G's); H takes R-12's fix if small (Part 1, finding 5); A's sentences as Part 4 gives them.
6. **R-1364's citation, `FortressLibrary.fss:4028` for `seq`, which is `:4060`:** no home. The row closed in this run without the `:4060` that the record asked of its close, and a closed row takes no note (Part 1, finding 6). Nothing for run 3.
7. **Put R-1359's number into `interpreter.md:47`** at the next skill-writer task (Part 3).
8. **The generator for `--run 3`:** `lists39.py --run 3`, `gen39.py --run 3`, `check39.js --run 3 --write`, the scenario checker, and the Fable check of the amendment, with a go in advance (`references/batch.md`, "The go").
9. **The disk and the check-ins:** 10 GiB free; `git status --porcelain` empty in the main tree; check-ins 45 minutes apart for about 10 hours, the record's bound for run 3, in `<scratchpad>/batch39c/checkins.txt`; the base build `/home/user/fortress-base39c` (built, 'EXIT=0').
10. **The launch from a check-in's turn,** under his standing go for all four runs. This review names no change that must not reach `main`; nothing from run 2 waits for his answer.

## For the curator

Run 2 of climb batch 39 ran from 08:07 to 15:03 UTC on 9 December. In your time that is 09:07 to 16:03. It is pushed. All four tasks landed. No line of the model program changed. No decision you have made was reversed, and nothing from this run needs your answer. One point bears on how your word on the bridge order is carried out; it is below.

The words this section uses:
- **Walk** is the interpreter. The **compiled path** checks a program with the **checker**, then writes JVM bytecode with the **code generator**.
- The **one library** is the interpreter's library, which the compiled path will move onto.
- A **task** is one change of the run; the record calls it a rung. A **worker** does one task. A **skeptic** examines the worker's change and fixes what it finds.
- A **row** is one known defect in the ledger, the project's list of bugs. An **expected-failure test** is a test known to fail, marked so.
- The **compiled list** is the list of the interpreter's own test programs that pass on the compiled path. The final check runs each of them compiled.
- A **bridge** is a small hidden method that the code generator writes into a class, so that a call made through a parent type finds the right method.

**What landed.**

- **S. The compiled path: six walls of the model's path down.**

      n = |documents|
      a = array[\RR64\](n)
      m[i,j]                 (* read a matrix *)
      v[:] := w              (* assign a whole vector *)

  - Before, compiled: an array whose size the program learns at run time died as it loaded; so did a list that grows. A matrix could be written but not read. `v[:] := w` died. Now each runs and prints what walk prints.
  - 29 of the ladder's programs that stopped at these walls now run to their end, the forward step among them.

- **N. The checker: a number written in the program takes the type of its place.**

      a: RR64[3] = [1 2 3]
      q: QQ = -0.5

  - Before, compiled: the first was refused, and the second ran as `1/2`, its sign lost with no error. Now both bind what walk binds.
  - Where no type reaches a number, one rule now picks the narrowest type that holds all the values, in place of six functions that grew one shape at a time.

- **W. Walk: the same rule, on the other path.**

      f(0.5, 1)              (* for f(xs: QQ...) *)
      l: List[\RR64\] = <|1, 2|>
      y = if c then 1 else 2.5 end

  - Before, under walk: the first stopped, the second was refused, and `y` was a whole number when `c` held. Now each converts, as compiled code does. `(1,2) < (1,2.5)` is now `true`, as the review queue's triage settled on 8 December by your rules on numerals.
  - One change runs the other way: `[[\RR64\] 1 2 3]`, a written element type, used to stop with an error. Now walk ignores the written type and builds a whole-number array, with no error. It is recorded, and its test is owed. The review asks that a walk task of run 4 fix it.

- **B. Two shared steps and three library fixes.**
  - `(c, d) := (1, 0.5)` for `var d: QQ` was refused on both paths, where `d := 0.5` converts. Now it converts.
  - Adding a `String` to a list of `ZZ32` is refused, as your rule on `AnyList` asks. A cast's failure can now be caught as an unchecked error, as the specification's `cast` says. `char(-1)` raises an overflow error, where it gave a character that holds -1.

**What the full check found.** 4,120 tests passed, none failed. The checker count and the distance stayed 0. The 52 team demos ran to their end. The model program's check passed 7 of 7 for all three programs, in 53 seconds at the longest, under your new two minutes.

**The one red item, and what was done.** One test program failed in the final check:

      s = a[(b0, b1 + 1)#(2,1)]      (* a slice of a 2-D array *)

Task S had added it to the compiled list after it passed on S's own copy. It failed on the landed tree. Here is why.

A two-dimensional range object in the library inherits two methods named `atMost`. One is abstract and is never written: the library forgot to give this object a body for it. The other has a body. The code generator writes a bridge that must call one of the two. It picks whichever it meets first. The order in which it meets them comes from numbers that Java gives the compiler's own objects as it runs, and those numbers differ from compile to compile. So on some compiles the bridge calls the method with a body, and the program passes. On others it calls the missing one, and the program dies.

I checked this on ten compiles of that library still on the disk. The two forms come and go. Two compiles of the very code this run started from wrote both forms. One compile even wrote both forms, in two sister classes.

The run's checkers took the program off the compiled list. It stays in walk's tests. The review judges that step right: the list may hold only programs that pass on every compile, and the list before this run did not hold it either. So nothing that was checked before is unchecked now. But the defect must go into the ledger before run 3 starts. Today it is written only in the checkers' reports. The review lists that as the first step due.

**Your word on run 3, and the one catch.** You asked that the fix of the order go into run 3 if possible. It can: task D is run 3's only task that edits the code generator. The catch: a fixed order alone does not bring the program back. The fix would make the code generator pick by the place where each method is written. The missing method's file name sorts first, so the bridge would call it on every compile. The program would then fail every time, not some of the time. It passes every time only when the library gives this object its own `atMost`, as it already does for one-dimensional ranges.

1. Task D also takes the library's small repair, in a file no task of runs 3 and 4 touches. The program goes back on the list in run 3. D costs about 0.3 to 0.5M more and runs two more measuring steps.
2. Task D takes the order alone. The program goes back with the library's repair in the next batch, 40.

The review recommends 1. It is the coordinator's step at run 3's preparation, unless you want to choose.

**What the two paths still do differently after this run.**
- Compiled: a value returned at a size learned at run time, at a later call; a tuple array of such a size; the checker's crash on an operator parameter; a few numeral forms the checker still refuses; the range slice above.
- Walk: a plain function chosen over a more specific generic one in two rare forms; a few places where the declared type does not reach a call yet; the written element type above.
- Now the same on both paths: reading a matrix, a whole-vector assignment, a size learned at run time, numbers taking the type of their place, `(1,2) < (1,2.5)`, `char`'s range, a caught cast failure.

**The cost.** The run wrote 6.06M tokens in 6 hours 57 minutes, against the record's 6.7M and 8 hours. The red item cost 0.82M and 49 minutes of it. Around the run: run 1's landing work cost 5.06M, and the 44 minutes of preparation before the launch about 1.5M.

Sources for this section:
- The tasks and the programs: `explorations/compile-ladder/climb-batch-39b/RECORD.md`; `explorations/coordinator/CLIMB-BATCH-39.md`, section 2, "Run 2, rung by rung"; `ProjectFortress/one_library_tests/OneLibraryRunMatrixRead.fss`, `ProjectFortress/compiler_tests/NatOpenRun.fss`, `ProjectFortress/tests/TupleOrderMixedWalk.fss`.
- The gate: `explorations/compile-ladder/climb-batch-39b/gate/summary.txt`.
- The red item: `ProjectFortress/tests/Array2SliceAtNonzeroBase.fss:15`; `explorations/compile-ladder/climb-batch-39b/JUDGE-review.md`, `JUDGE-gate.md`, `REPAIR-gate.md`; section 6 of this review.
- Your word: `explorations/coordinator/BOOT.md` at `f1a024f7e3`, "His word of 15:07:33 UTC".
- The cost: section 8 of this review; `explorations/coordinator/CLIMB-BATCH-39.md`, "Cost and time".
