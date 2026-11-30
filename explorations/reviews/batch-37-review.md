<!-- The combined post-batch review of climb batch 37, run 1 of `coordinator/CLIMB-BATCH-37.md`, 27 small defects of the gap ledger in four rungs (K, the checker; G, the code generator and the run time; A, the library's arrays, lists and strings; P, the front end and the build), by a review worker reading only: each row fixed or left with its test against the decisions on record and the library's way, each decision of a worker or a skeptic sorted, what the fixes let go in FACTS, the skill and the `XXX` tests, the open rows, the team's tests and the count's table, the misses, the briefing's use, re-measuring, the cost in three spans and by row against the last batches' rungs, the routing, what this landing moved in run 2's record, and a section for the curator that shows each task on small programs. -->
<!-- Base `44f8a2e307789f27f4b82be850d6521a29d548be`; base build `/home/user/fortress-base37` at that commit; launched 23:15:26.5 UTC on 2026-11-29 (the coordinator's Workflow call); run `wf_0d87741a-754`, 13 agents, no ruling and no repair; landed on `main` as K `bdee2a4c65`, G `e0b8983dbc` (amended once by the gather, before any push), A `b465ba04ab`, P `e3623bfec0`, the closes `ee5ef67b05`, the gather's record `85bb399e6a`, the review's corrections `f75fd462af` and the gate's tables `5e0ff14a7a` (2026-11-30 03:32:40), pushed by the commit stage in one atomic push at 03:32:57 (origin's reflog) with no hold. Read against `main` at `118932e7cc`, whose one commit after the landing is the boot note. Sources for the decisions: P-180, P-173, P-148, P-37, P-38, P-27; F-383, F-403, F-412 to F-416, F-203, F-240, F-53; the batch record's sections 1 to 6 and its forks X1 to X3, K1, K2, G1, A1, P1; its check before the launch (`coordinator/climb-batch-37-review.md`); `PLAN.md:813-823`; the run's journal and transcripts. The gate's results are cited as its agent returned them and as `compile-ladder/climb-batch-37/gate/` holds them, and were not run again. The measures are `batch-measures.py`'s on the run's directory, `spend.py` over the live folders, and scratch scripts in /tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/scratchpad/batch37/rev37/ (copied from climb batch 36b's review: calls_mod.py, agents.py, brief2.py, brief3.py, ef36.py, runs3.py, skill.py, usertext.py, taskrem.py, coordw.py; new: spans37.py, longcalls.py). Tokens are writes only (input plus cache creation, one count per message id). Besides reading, this review ran only those scripts, facts-extract.sh, `ledger.py count`, `heads` and `show` (the two ledgers copied to the scratch folder), `uptime`, `df`, `date`, grep, sed, diff, git and the journal reads, which write nothing in the tree. It ran no build, suite, stage, JVM or Fortress program. -->

# Climb batch 37, run 1: four of four rungs, 26 rows closed and row 368's private half, six rows opened; a green first gate, the count and the distance 0, step 7 286 of 286 with one joining; a run of 3.00M in 4 h 19 min, 56 % under its estimate, about 75K and 12 agent-minutes a row; no decision is consequential and none needs his answer, though eight entries reached his list, each settled by the record or routing; F-383 now overstates walk's harness

## What came up in this run

### 1. The landed changes against the decisions, rung by rung and row by row

Lines are `main`'s at `5e0ff14a7a`. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`. The gather applied K, G, A, P, the manifest's order; the one file two rungs share is `Specification/appendices/changes.tex`, K's lowest edited line 4856 and G's 6616, and every hunk applied cleanly (`compile-ladder/climb-batch-37/RECORD.md`, "The rungs applied, in order", "Conflicts"). The prelude, microGPT and the skill are untouched: `git diff --stat 44f8a2e307 5e0ff14a7a -- ProjectFortress/LibraryBuiltin/CompilerBuiltin.fs? Library/CompilerLibrary.fs? Library/CompilerAlgebra.fs? explorations/run-c4/src explorations/apl/mg .claude` prints nothing. No changed test file exists at `a874948ac`, so no rung touched a test of the team's (section 5).

**K, the checker: seven rows, seven closed (F-412 and F-413 added; F-282, F-288, F-294, F-297, F-374, F-380 rewritten). Forks K1 and K2 as the plan says, with the members named below beyond the section's.**
- **842, fixed.** `compiler_tests/ExportFieldByGetter` (promoted from `XXXExportFieldByGetter`), `ExportFieldByGetterRead` (a client's `mk().x` runs the component's getter, 7), `ExportSettableFieldByAccessors`, and the refusal `XXXExportSettableFieldGetterOnly`. The helpers `fieldByAccessors`, `standsForField`, `isGetterFor` and `isSetterFor` (`scala_src/typechecker/ExportChecker.scala:893-955`), called from `handleOne` (`:851-853`) and `allAbstractsMadePublic` (`:811`). A `hidden` field keeps its old match. Ground: `Specification/basic/components/source-code.tex`, "Export Statements", "A field declaration is satisfied by a (possibly implicit) getter and/or setter declaration".
- **768, fixed.** `ExportBoolStaticArg` (promoted), `ExportOprStaticArg` (new; refused on the base, 'does not define all declarations', so the `opr` case was built as the section's condition asks), the refusal `XXXExportBoolStaticArgDiffers`. `equalStaticArgs` gains `SBoolArg` and `SOpArg` cases and `equalBoolExprs` (`:677-691`); `dim` and `unit` stay unequal (row 26).
- **839, fixed.** `XXXExportValueParameterNames` and `XXXExportValueParameterNamesSwapped`, compiled refusal tests over plain components, `XXX`-named by the harness's rule that F-383 states. `equalOptListParams` compares the names in order (`:722-734`); functions keep `equalListParams`. The distance stayed 0, so no object of the library differs (fork K1's condition).
- **1074, fixed whole.** `NumeralEndsUntypedTryCompiled` (promoted) and `NumeralTryAfterDeclarationCompiled`, the second form, which the section expected to stay: the `STry` case of `joinNumerals` (`impls/Functionals.scala:1480-1481`) cured it too, 'Error trying to close method scope.' on the base and 'OK (4 tests)' after (K's decision 7).
- **1075, fixed.** `NumeralTupleBranchesUntypedCompiled` (promoted, with the skeptic's atomic cases); `tupleJoin`'s `SCaseExpr` and `STry` cases (`:1422-1436`), built as its `SIf` case.
- **1043, fixed whole.** `AtomicExprNumeralArms` and `AtomicExprNumeralBody` (both promoted: `atomic 1` now verifies, as the section allowed), and `TryAtomicExprNumeralArms`, a typecheck test, since the code generator compiles no `tryatomic` (row 353). The atomic cases in `numeralResult`, `joinNumerals` and `joinInto` (`:1453-1454`, `:1474-1475`, `:1499-1502`) and the skeptic's in `tupleJoin` (`:1407-1410`, `170010fb1b`).
- **1129, fixed.** `XXXArrayLiteralElementFailsCompiled` over `ArrayLiteralElementFailsCompiled.fss`, which asserts the element's own message; the early return at `impls/Misc.scala:907-908`.
- The specification: three passages of Appendix I's effects out, rows 839 and 842 in the export entry (now around `changes.tex:4853`) and rows 1074 and 1075's clause (`:5594-5598`); `grep` of the seven rows in `Specification/` prints nothing on the landed tree.
- Beyond the named members: the header comment (`ExportChecker.scala:73-74`, `IntArg`, `BoolArg` and `OpArg` no longer listed as ignored), `allAbstractsMadePublic`, and `handleOne` beyond its message. A file or member beyond the section lands (the `coordinator` skill's `references/batch.md`, "The roles").
- P-148: the skeptic's count runs, base 1 min 57.7 s and head 2 min 0.7 s in one session, tables equal; the worker's 1 min 55.6 s and 2 min 11.2 s, then a profile that put the rung's members in 12 of 7,928 samples, so nothing to make faster.

**G, the code generator and the run time: six rows, five closed and row 368's private half (F-414 added; F-39, F-129, F-268, F-315, F-106 rewritten). Fork G1 as the plan says.**
- **790, fixed.** `DuplicateExtendsEntry` with its link test (promoted). A `LinkedHashSet` in `NamingCzar.extendsClauseToInterfaces` (`compiler/NamingCzar.java:914-916`) keeps the first entry in its place. Ground: `traits.tex`, "Trait Declarations", the clause a set of trait references.
- **396, fixed.** `TupleLocalVarCompiled` with its link (promoted from `XXXTupleLocalVarCompiledRungC`; a read in a forked argument added, so that the task's cell runs). `VarCodeGen.castCellValue` (`compiler/codegen/VarCodeGen.java:455-462`), used at `:560` and `:743`, casts a tuple to its boxed class and every other type as before.
- **413, fixed.** `NatBoundDisp`, and `TypeBoundDisp` with its link (both promoted). The measured six-line patch, as it was (`compiler/OverloadSet.java:1912-1922`, `:1941-1942`).
- **889, fixed.** `ExtendsGenericAtTupleOfAny` (promoted, with an arrow form). One helper, `CodeGen.generateAnyTypeReference` (`compiler/codegen/CodeGen.java:6693-6700`), in the tuple, arrow and plain branches (`:6755-6756`, `:6784-6785`, `:6809`). A tuple or arrow element that is itself a tuple or an arrow still crashes: row 1158, by the skeptic, with `XXXExtendsGenericAtNestedTuple`.
- **368, half fixed, as planned.** `NativeHelperPrivateUnmappedCompiled` with a new helper class, `nativeHelpers/privateHelperOps.java`; `FortressMethodAdapter.visitMethod` skips a private method (`compiler/nativeInterface/FortressMethodAdapter.java:262-264`). The row is rewritten for its public half and its message that names no method.
- **366, fixed.** `OprParamOnlyObjectCompiled` with its link (promoted from `XXXOprParamRungS`), asserting `Op[\+\]` and `Opv[\+\](3) + Opv[\+\](4)` = 3; the RTTI class's singleton where no static parameter is left (`runtimeSystem/MethodInstantiater.java:131-136`), F-39's three lines. Walk dies on the `Opv` form: row 1157, `tests/XXXOprParamMethodWalk.fss`, which step 7 then joined, since it passes compiled.
- The specification: row 366's clause out of the effect of "The features not yet supported"; the gather named row 1157 there (`changes.tex:6600-6603`) and reworded the preamble's item to walk's gap (`Specification/fortress/preamble.tex:101-103`). The preamble's list is the revival's own text (`e2f87bd5eb`, 2026-11-16), so no revision form.
- Beyond the named files: `tests/XXXOprParamMethodWalk.fss`; five programs of step 7's list moved from the prelude to the one library (`compile-ladder/gate/suite-compiled.tsv`), which the skeptic ran on the base under the one library, each 'PASS', so no verdict moved because of the rung; the skeptic's `XXXExtendsGenericAtNestedTuple`.
- `STAGE_BLIND`: the skeptic checked the list against the diff, and that no helper class that a binding names holds a private method of an unmapped type.

**A, the library's arrays, lists and strings: eight rows, eight closed (F-415 added; F-279, F-83, F-286, F-82, F-152, F-264, F-285, F-225 rewritten). Fork A1 as the plan says; row 932's test in another form than the section's.**
- **808, fixed.** `tests/Array2ShiftedSlice.fss` (promoted), with F-279's shifts of a slice, a column, a row and a shifted array. `SubArray2.subarray` subtracts its own `b0` and `b1` (`Library/FortressLibrary.fss:3083`), as `__SimpleSubArray1.subarray` subtracts its own base.
- **607, fixed.** `tests/StringPieces.fss:74-77`: the two asserts that pinned `false` now assert `true`, and a `CatString` case is added. `FlatString.rangeContains` is `BIG ∨ [i ← self.bounds[r]] (self.get(i) = c)` (`Library/FlatString.fss:115`), the contract of `Generator`'s `IN`, in the file's own spelling.
- **603, fixed.** `tests/RangeDeclarations.fss:58-61`: the pinned `'SimpleReversedIndexed(mapped(seq(0,2,4,6)))'` is now `'mapped(6,4,2,0)'`, and three cases are added. `SimpleMappedSeqIndexed`'s `getter reverse()` (`.fss:4584`, `.fsi:2571`) answers its parallel twin's form.
- **109, fixed.** `tests/VectorMatrixCastsWalk.fss:89-92` and `:143-145`, `pmul` at the eight number types on a 2 by 2 and a 2 by 3 matrix. `Matrix.pmul` (`.fss:3129-3130`, `.fsi:1900`), dotted as `Vector`'s (P-27).
- **824, fixed.** `tests/PureListStridedSubscriptObjectsWalk.fss` (promoted). `<|[\E\] self[i] | i <- r |>` (`Library/PureList.fss:73`), as `List.fss:151` writes it.
- **355, fixed.** `one_library_tests/OneLibraryPureListImport.test`. The api's header takes the component's (`Library/PureList.fsi:41-42`), and the api's `zip`, which no component declares, goes. Behind it the checker met two more: row 1159 (the api declares no subscript; `XXXOneLibraryPureListRangeSubscript`) and row 837's untyped field at `PureList.fss:499` (a note).
- **674, fixed, no test** (a comment): the advice is `self.bounds.narrowToRange(r)` (`.fsi:1446`, `.fss:2253`).
- **932, fixed, with a test of another form.** `tests/NativeArraySubscriptBoundsWalk.fss` with `.test`, `load_exception_contains=FailCalled`: four top-level initializers each catch one subscript's `FailCalled`, and a fifth throws one when all four were caught. The three native arrays subscript through `offset` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:17`, `:19`, `:29`, `:39`). The section's form, `try` blocks in a plain run, cannot be green: `fail` prints `FAIL:` before it throws (`Library/FortressLibrary.fss:54-57`), and the harness fails a plain walk test whose output holds `FAIL` (`tests/unit_tests/FileTests.java:383-386`). The skeptic saw the test green in 8 of 8 runs.
- The specification: none. The values that walk prints changed are the rows' own: `rangeContains` and `IN` past the first occurrence, the mapped reverse's text, and a native subscript out of bounds, now 'FAIL: Index of dimension 1 out of bounds; got 5 which is not in 0#2' and `FailCalled`.

**P, the front end and the build: six rows, six closed (F-416 added; F-403 rewritten). Fork P1 as the plan says, with two restores beyond its words.**
- **27, fixed.** `tests/DimWithoutDefaultWalk.fss`. An absent `default` clause gives the `dim` no default unit (`parser/OtherDecl.rats:74-90`), with the regenerated, tracked `parser/Fortress.java` and `parser/templateparser/TemplateParser.java`.
- **128, fixed.** `tests/ObjectExprGetterInBlockWalk.fss`. `SyntaxChecker.forObjectExpr` saves, clears and restores `inBlock`, `inObject` and `inTrait` (`parser_util/SyntaxChecker.java:170-181`), and `forBlock` restores `inBlock` (`:347-352`). The worker's `inObject` restore repairs an object's method after an object expression (`compiler_tests/XXXObjectMethodAfterObjectExpr`); the skeptic's `inTrait` restore (`589c756fb6`) repairs a `var` field of an object expression in a trait's method (`tests/ObjectExprVarFieldInTraitWalk.fss`); the `forBlock` restore had no test until the skeptic's `compiler_tests/XXXLocalFnModifierAfterNestedBlock` (`c7ae20e5f7`), which shows the reserved point P.reserved.1.
- **127, fixed.** `tests/ObjectExprFieldNamesWalk.fss`. `ExprDisambiguator`'s `SObjectExpr` case sets `inTraitOrObject` while it walks the members, as `SObjectDecl` does (`scala_src/disambiguator/ExprDisambiguator.scala:342-345`).
- **1118, fixed.** `tests/UndeclaredChainOperatorWalk.fss` with `.test` (promoted). An `SLink` case reports 'Operator X is not defined.' as `SOpExpr` does (`:509-516`).
- **702, fixed.** `syntax_abstractions/rats/RatsTempDirJUTest.java`, a child-JVM test on `NodeHashJUTest`'s model and a new suite of the misc track; the row is closed with the test `none` by the tool's rule, its note naming the test. A shutdown hook deletes the folder (`syntax_abstractions/rats/RatsUtil.java:138-147`). A JVM killed without its hooks still leaves one (F-416; Part 1, finding 3).
- **1116, fixed, no test** (a build file): `<exclude name="**/OneLibraryJUTest.class"/>` in `testUntil` and `testCruiseControl` (`build.xml:1343`, `:1422`), as the misc track has it.
- The specification: none. P-148: the skeptic's count runs, base 118.6 s and head 115.5 s, tables equal; the worker's 104.5 s and 113.5 s, then a profile, 49 of 7,098 samples in `ExprDisambiguator`.

**The rows that turned out not to be small.** None, beside row 368's public half, which the plan kept for its row (fork G1). Three went wider than the section's words, each by its own fix, measured: row 1074's second form and row 1043's `atomic 1`, which the section expected to stay, and row 128, with its two extra restores. Row 932 went another way: its fix is the section's, its test is not (section 2).

**What the two paths still do differently after this run.**
- An object whose `opr` static parameter names its own operator method: compiled, it runs; walk dies with a `NullPointerException` (row 1157).
- A `try` with a `finally` clause at a declared type: walk runs it; the checker refuses it, 'Right-hand side has type OR((),ZZ32)' (row 1156).
- A shifted `Array2`'s column, `s[:, 2]`: walk runs it; the checker under the one library refuses it (row 1161). A pure list's `l[0:4:2]`: walk runs it; the checker under the one library types it at `ZeroIndexed`'s (row 1159).
- A `dim` declaration: walk now loads one without its default; the checker throws 'Not yet implemented: class ... DimDecl' on any `dim` (row 26).
- An object expression: walk runs it, its members now its own; the code generator compiles none (row 375).
- A nested tuple or arrow static argument in an `extends` clause: the code generator crashes (row 1158).
- Now the same, where the base differed: the numerals that end a `try`, a `case` or `try` of tuples or an atomic expression take their default or their place's type on both paths (rows 1074, 1075, 1043); an object that lists a trait twice, a tuple-typed local `var`, a dispatched arm with a generic bound and `Any` in a tuple of an `extends` clause run compiled as under walk (rows 790, 396, 413, 889); `Op[\+\]()` prints `Op[\+\]` compiled (row 366); an undeclared operator in a chain is refused on both, walk at load and the checker statically (row 1118).

### 2. The decisions that landed, each in one line, sorted

Three kinds, as the brief asks: **settled** by a decision or a text on record (named); a **worker's choice** that FACTS must state (the entry named, or "none" where the choice is of a test's or a record's form); or **consequential** by the `coordinator` skill's rule (`SKILL.md`, "The curator's role and decisions"), which would need a review-queue item. None is consequential, so no queue item is needed.

**The record's forks.**
- X1, one record in two runs: settled (the disk floor and the shared library files; built as planned).
- X2, the 54 small rows less those left out: settled (the go of 29 November; P-180).
- X3, one row at a time, its test first, a row not small reported: settled; held but for row 932's test (below).
- K1, the export check's three: settled by `source-code.tex`, "Export Statements"; FACTS: F-412.
- K2, the numeral joins and the array literal: settled by P-173; FACTS: F-413.
- G1, the code generator's six: settled by each row's measured way; FACTS: F-414.
- A1, the library's eight: settled by `Generator`'s `IN`, `ReadableArray`'s checked subscript and P-27; FACTS: F-415.
- P1, the front end and the build: settled by `object.tex`, "Object Expressions", and `declarations.tex`, "Reach and Scope of Declarations"; FACTS: F-416.

**Rung K's worker** (`rung-checker-small-defects/REPORT.md`, "Decisions").
- The field matched through new helpers in `handleOne` and `allAbstractsMadePublic`, not in `equalMember`: a worker's choice within K1, since one pair cannot hold a settable field's two accessors; FACTS: F-412.
- A setter's return type absent or `()`: a worker's choice (the team's `Compiled6.bh.fss:15` and `Compiled6.ar.fss:17` write both); FACTS: none.
- The `opr` case built: settled by the section's condition (refused on the base).
- Refusal tests named `XXX` over plain components: settled by the harness's rule (F-383).
- Row 839's test as two components: a worker's choice of test; FACTS: none.
- The `tryatomic` case tested by a typecheck: settled by the test-first rule, row 353 stopping its compile.
- Row 1074's second form tested and the row closed whole: settled by X3 (the section's fix cured it, measured); FACTS: F-413.
- Row 1043's `atomic 1` promoted and the row closed whole: settled by the section's own condition.
- The 64 programs tried for step 7 (0 passed of 128 runs): a worker's choice; FACTS: none.
- `ExportFieldByGetter`'s api given `mk()` for a client: a worker's choice of test.
- No change made faster: settled by P-148 and the profile.

**Rung K's skeptic.** The `tupleJoin` atomic cases (`170010fb1b`): settled by K2 ("as they take `SDo`") and P-173. Row 1156 with `XXXTryFinallyValueCompiled`: settled by `try.tex`, "Try Expressions" (home 2).

**Rung G's worker** (`rung-codegen-runtime-small-defects/REPORT.md`, "Decisions").
- 790 by a `LinkedHashSet`, the first kept: settled by G1.
- 396's cast for a tuple type only: settled by G1's words.
- 396's test with a forked read; 889's with an arrow form; 366's with `Opv`: a worker's choice of test each; FACTS: F-414.
- 413's patch as measured: settled by G1.
- 889's one helper for three branches: a worker's choice of the code's form; FACTS: F-268 (its citation re-mapped by the review).
- 368's private methods skipped: settled by G1.
- 368's helper as a new class `privateHelperOps`: a worker's choice of test; FACTS: none.
- 366's singleton read: settled by G1 and F-39.
- Walk's crash on `Opv` filed as row 1157 with an `XXX` test, not fixed: settled by X3 and `tests-writing.md`, "How a defect is recorded", 2.
- The five programs of step 7's list moved to the one library: settled by the list's rule that a program passing under both runs under one (`tools/suite-compiled/README.md`).
- Appendix I's clause only, the preamble left to the gather: settled by the section's files.

**Rung G's skeptic.** Row 1158 with its `XXX` test, and three corrections of record text: settled by `tests-writing.md`'s home 2 and the brief.

**Rung A's worker** (`rung-library-arrays-strings/REPORT.md`, "Decisions").
- **Row 932 closed with a stop-at-load test:** a worker's choice against the letter of fork X3, which keeps open a row whose test "cannot be written as the section gives it"; within its purpose, since the fix is the section's and the test asserts all four subscripts, in the skill's form of a refusal at load and the precedent `tests/TrivialOpenRangeAtMostStop.test`; FACTS: F-415; not consequential (a test's form, undone by an edit). His list's entry A.worker.1 closes as landed (Part 4).
- New cases of 109 and 603 into the tests that hold their kind: settled by `tests-writing.md`, "Assert each case in one test only".
- `pmul` at eight types and two shapes; 808's F-279 cases; 607's `CatString` case: a worker's choice of test each.
- 607 spelled `BIG ∨ [i ← ...]`: settled by the library's way (the file's Unicode spelling, `Library/String.fss:429`).
- `PrimImmutableRR64Array` changed too: settled by A1.
- 355's header from the component, `zip` gone: settled by the section.
- Row 1159 filed, not fixed: settled by X3.
- Row 837's note, the library's field left untyped: settled by P-180 (Part 1, finding 2).

**Rung A's skeptic.** One correction of the report's citations: settled by the brief.

**Rung P's worker** (`rung-front-end-build/REPORT.md`, "Decisions").
- 27 by `Option.none`: settled by P1.
- The generated parser files in a second commit: settled by the precedents `a10f1cd591` and `5c8055dee4`.
- 128's `inObject` restore beyond the section's words: settled by P1 ("an object expression's members are checked and named as an object's"), with its own test; FACTS: F-416.
- 127's flag, 1118's `SLink` case, 702's hook and child-JVM test, 1116's two lines: settled by P1 each.
- The defect met in passing tested compiled, not under walk: a worker's choice forced by row 1160; FACTS: F-416.
- No change made faster: settled by P-148.

**Rung P's skeptic.** The `inTrait` restore (`589c756fb6`): settled by P1 and `concrete-syntax.tex`'s `FldMod`; the `forBlock` test (`c7ae20e5f7`); F-403's words corrected: settled by row 1118's own text.

**The gather and the merged-diff review.**
- The preamble's item reworded to walk's gap and row 1157 named in Appendix I: settled by the rule that the revival's text says what the tree does (`fortress-repo`'s `specification.md`); his entry for G.worker.1 asks what was already done (Part 4).
- The review's 18 FACTS citations re-mapped, row 1161 added, review-routed.1: settled by `record.py`, the step 7 rule of 36's process finding 1, and the routing rule of 36b's process finding 5.

**The reserved point.** P.reserved.1: a `private` local function after a nested block is now refused, as before any nested block ('private cannot modify a local function, f'), where the base ran it. Settled by the grammar, `LocalFnMod ::= atomic | io` (`Specification/appendices/grammars/concrete-syntax.tex:631`). No gated test, line of the library or line of microGPT holds the form.

**Whether the batch raised no question for the curator.** For the decisions, it held: no decision is consequential, none needs his answer, and the push was not held. For his list, it did not: the gather filed seven entries of fourteen items under "Climb batch 37, listed for his review" (`PLAN.md:816-822`) and the review an eighth (`:823`), three of them "No default on record". By my sort (Part 4) each is settled by the record, done already, or routing, so the group empties at the routing. Part 1, finding 2.

### 3. What the fixes let go, and the open rows

**FACTS.** The landing did this part itself. In the rungs' commits the gather rewrote 20 of the 21 entries that the record listed (`CLIMB-BATCH-37.md`, "For the record-landing workflow", "After run 1"), all but F-203, and added F-412 to F-416 (RECORD.md, "FACTS entries"); the review then re-mapped the line citations of 18 entries that the batch's own edits had moved, six of them among those rewritten (`f75fd462af`). No entry but F-412 to F-416 names a closed row now (a grep of FACTS for each row's number). Owed by the record-landing:
- F-383, "Walk's harness counts a static error that a phase raises before the run": false for the parser's syntax check, whose refusal the harness reports 'Failed after load' (row 1160), as F-416's last sentence says. Narrow it (Part 1, finding 1).
- F-203 stays true while `explorations/experiment/env.sh:13-21` keeps its sweep, which should stay (Part 1, finding 3).

**The skill.** The landing changed nothing under `.claude/` (the commit stage's check, and `git log` of the skill: its last change is `1959157fb4`, 2026-11-24). So every passage is owed: compiler.md:84, :129, :145, :150, :168; library.md:45; build-and-caches.md:12-13, :31, :37-39; gate.md:32 (Part 3). They wait beside climb batch 36b's eight for the record-landing's second run, which his word of 2026-11-24 holds (the boot note).

**The `XXX` tests.**
- Fifteen expected failures promoted, each to a plain name: K's `XXXExportFieldByGetter`, `XXXExportBoolStaticArg`, `XXXNumeralEndsUntypedTryCompiled`, `XXXNumeralTupleBranchesUntypedCompiled`, `XXXAtomicExprNumeralArms`, `XXXAtomicExprNumeralBody`; G's `XXXDuplicateExtendsEntry`, `XXXTupleLocalVarCompiledRungC`, `XXXNatBoundDisp`, `XXXTypeBoundDisp`, `XXXExtendsGenericAtTupleOfAny`, `XXXOprParamRungS`; A's `XXXArray2ShiftedSlice`, `XXXPureListStridedSubscriptObjectsWalk`; P's `XXXUndeclaredChainOperatorWalk`. Each closed row's reproducer cell now names its plain test, or `none` for rows 674, 702 and 1116.
- Two plain tests that pinned a defect's answer rewritten to the right one: `StringPieces.fss:74-75` (row 607) and `RangeDeclarations.fss:58` (row 603).
- No other `XXX` test turned red: the gate is green, so each `XXX` test that it runs still fails as its file says.
- New: four expected failures for new rows (`XXXTryFinallyValueCompiled`, `XXXOprParamMethodWalk`, `XXXExtendsGenericAtNestedTuple`, `XXXOneLibraryPureListRangeSubscript`), and seven `XXX`-named compiled refusal tests that assert a right refusal and stay green for good (`XXXExportValueParameterNames`, `XXXExportValueParameterNamesSwapped`, `XXXExportSettableFieldGetterOnly`, `XXXExportBoolStaticArgDiffers`, `XXXArrayLiteralElementFailsCompiled`, `XXXLocalFnModifierAfterNestedBlock`, `XXXObjectMethodAfterObjectExpr`). Rows 839 and 1129 are closed on two of them.
- No test named `XXX` worked around a closed defect by another form: each closed row's base reproducer was promoted or rewritten, and `ledger.py landing-check` printed 'no finding' at the gather and the review.

**The open rows.** By `ledger.py count` on the ledger at each commit:
- At the base `44f8a2e307`: 566 open defect rows (`NEGATIVE-VERIFIED` 495, `NEGATIVE-BOUNDED` 30, `CONTESTED` 41), beside 117 `POSITIVE-VERIFIED`.
- At the landing `5e0ff14a7a`: 546 (475, 30, 41), beside 117.
- Closed 26 (25 `NEGATIVE-VERIFIED`, and 1129, `NEGATIVE-BOUNDED`); opened 6 (1156 to 1160 `NEGATIVE-VERIFIED`, 1161 `NEGATIVE-BOUNDED`); net 20 fewer. Rewritten: 368 and 837. No row of run 2 changed (a diff of the 27 rows' lines).

### 4. The expected-failure rule, rung by rung

The form: `tests-writing.md`, "The order", step 2. Read by call from the transcripts (`ef36.py`; the call ids are the last six characters of each tool call's id). **Every worker echoed its `Expected failure:` lines in the call that first ran its tests through the harness, before any build or edit of its fix.**
- K: `6S3U5n` (23:20:19), 'Tests run: 16, Failures: 16'; first build 23:24:31. Its second run (`QZKzR1`, 23:22:05) named its two other-way failures before it ran.
- G: `QTaJ5K` (00:13:58), seven lines, 'Tests run: 19, Failures: 11', each failure as stated. Only the test's helper class was built before it; the three cases added after their fixes were each seen red on the old code with a line echoed.
- A: `Wx3aBB` (00:20:11), six lines, and `K5UudY` (00:20:35) for row 355's compile; first library edit 00:25:06.
- P: `TQaC2t` (23:17:12), 'Tests run: 4, Failures: 4', `Wo6LNz` (23:17:32), and row 702's unit test at 23:18:51, before any build of an edit.
- The skeptics: each `SKEPTIC.md` check of the order matches the transcript; K's and P's skeptics echoed their lines before their fixes' tests and saw them red on the worker's head. **Against climb batch 36b,** where four of four held: the form holds in its sixth batch.

### 5. The team's tests, the count's table and the distance

**Each line of the team's tests that a rung rewrote to keep its checked value: none.** No test file that the batch changed, renamed or removed exists at `a874948ac` (a `git cat-file -e` of each old path); the demos are untouched. Every rewritten line is the revival's: `StringPieces.fss:74-75` and `RangeDeclarations.fss:58` (A), the promoted `.test` keys of K, G, A and P, and the skeptics' added cases.

**The count's table and the distance.** No row of the count's table is new or risen: the gate's `checker-count.txt` equals climb batch 36b's byte for byte (`diff` prints nothing), every component 0, `#total 0`, `#crash none`, 'COUNT SAME   0, declared none'. The distance's table equals 36b's but for its seconds and load lines, 'DISTANCE SAME   0'. K, A and P each ran both stages once on their final trees, each table equal to the comparand; G is stage-blind, checked by its skeptic.

### 6. The gate, step 7 and microGPT

**The gate, green at its first run,** on `85bb399e6a`'s code (02:39:47 to 03:26:43): 0 failures in 3,808 tests in 65 suites, against climb batch 36b's 3,770 in 64. `CompilerJUTest` 1,849 to 1,878 (K's, G's and P's compiled tests), `OneLibraryJUTest` 62 to 64 (A's two), the system shards 909 to 915 (231, 228, 228, 228; A's one, P's four and G's `XXXOprParamMethodWalk`), a new misc suite `RatsTempDirJUTest` 1 (P), `OtherCompilerJUTest` 263, `LibraryJUTest` 86, `ParserJUTest` 188, `SpecDataJUTest` 130. 24 atomic programs, 72 of 72 `PASS`. `gate_compare` printed nothing.

**Step 7.** 'LISTED 286 PASS 286 FAIL 0 LEAVES 0 GONE 0' and 'CANDIDATES 10 JOINS 1': `tests/XXXOprParamMethodWalk.fss` joins under the one library, a walk expected failure that passes compiled. The review read each of the nine failing candidates and routed it: rows 26, 305, 375, 514, 643 and 661, the new row 1161, walk-only tests that the checker rightly refuses, and one test that the specification makes ill-typed (review-routed.1). Climb batch 36's process finding 1 held. The step ran about 24 minutes.

**The stages' seconds.** The count stage about 105 s (107 s by the log's file times), alone after step 7 (step 7's log at 03:23:53, the stage from 03:24:07); the distance stage 196 s (`FortressLibrary` 123 s) at a start load of 0.58, beside the first minutes of `testFast`. Against climb batch 36b's 140 s, beside step 7, and 188 s. F-240 holds them. Climb batch 36b's process finding 1 held.

**microGPT's walk check** at the commit stage: 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' for both programs (70 s and 57 s).

**The gate's minutes.** 47: `testFast` 13 min 10 s, `testSystem` 4 min 53 s, `testSpecData` 1 min 2 s, step 7 about 24.

### 7. The cost: by role, against the record, by row, and in three spans

**The run wrote 3.00M over 13 transcripts, in 4 h 19 min** (23:15:26 to the commit stage's last record, 03:34:15; `batch-measures.py`). Every agent ran on Opus.

By role (writes, then share):
- Rung workers (4): 1.19M, 39.5 %. K 367K, A 315K, G 286K, P 219K.
- Skeptics (4): 842K, 28.0 %. K 236K, P 234K, G 207K, A 165K.
- Review 362K, 12.0 %. Gather 322K, 10.7 %. Gate 115K, 3.8 %. Commit 110K, 3.7 %. Disk 66K, 2.2 %.

**Against the record:** "Run 1: about 6.8 million tokens written, 7.6 million with the reserve. The range is 5.8 to 8.8 million. About 8 hours 10 minutes, 9 hours with the reserve." (`CLIMB-BATCH-37.md`, section 2, "Cost and time"). **3.00M: 56 % under the estimate, below its range; 4 h 19 min, 47 % under its time.** By rung, worker with skeptic:
- **K: 0.60M against 1.4 (−57 %).**
- **G: 0.49M against 1.3 (−62 %).**
- **A: 0.48M against 1.3 (−63 %).**
- **P: 0.45M against 1.3 (−65 %).**
- **The four rungs: 2.03M against 5.4 (−62 %).**
- **The fixed roles: 0.97M against 1.4 (−30 %):** gather 322K, review 362K, gate 115K, commit 110K, disk 66K, against climb batch 36b's 284K, 279K, 116K, 106K and 66K.
- **The reserve: none of 0.8M.** No ruling, no repair, no second gate.
- **The minutes.** The rung stage 2 h 40 min (23:15:38 to 01:55:49), two agents at a time: workers K 60, P 55, G 54, A 50 minutes, against the record's 130 to 160; skeptics K 39, P 36, G 15, A 9, against its 40. The gather 44; the review 51 beside the gate's 47; the commit stage 3.

**Where the estimate and the run differ.** The record priced a small row at about 0.2M and 20 minutes of a worker, from climb batch 36's rungs of three to five rows that were not small ("Cost and time"). A small row cost about 75K and 6 to 9 worker-minutes. Process finding 1.

**Did rungs of six to eight rows work? Yes, by time and tokens a row.** Worker with skeptic, per row of the rung:
- K 86K and 14.1 agent-minutes (7 rows); G 82K and 11.5 (6, row 368 counted whole); A 60K and 7.4 (8); P 76K and 15.2 (6). **The four: 75K and 11.8 agent-minutes a row, a row closed every 5.9 minutes of the rung stage's clock.**
- Climb batch 36's run 1 (rungs of three to five rows, not small): 3.75M for 14 rows closed, 268K and 28.8 agent-minutes a row, a row every 15.3 minutes of clock.
- Climb batch 36b's run 2: 1.77M for 6 rows, 295K and 38.3 agent-minutes a row, a row every 20.3 minutes.
- The fixed roles spread wider: 36K a row here, against 89K and 142K. The whole run: 115K a row closed, against 382K and 437K.
- What it kept: each row had its own commit and its test first; the skeptics still found two defects of the change and two new rows; no row needed a ruling. The rows were small by triage; the fall is in the rows' size as much as in the rung's.

**The cost in three spans, each on the same folders,** as `spend.py` from a span's start less `spend.py` from its end; a transcript counts in the span where it last changed. The folders: the session's Agent-tool workers, every workflow folder of the session, the project's folder of headless runs, `-home-user-fortress-landing-36`, `-home-user-fortress-landing-36b`, `-home-user-fortress-pilot` and the scratchpad's project folders, 46 folders; `spend.py` leaves out the coordinating session's own transcript, counted apart by its messages' times (`coordw.py`). The record-landing's last commit `c09dcf8ad8` is taken at its commit time, 22:50:12 (its author time 22:49:55).
- **Span 1, climb batch 36b's landing work,** from `c1e4e30855` (21:44:57) to `c09dcf8ad8` (22:50:12). `spend.py` printed 6.33M from 1795988697 and 4.24M from 1795992612: **2.09M over 11 transcripts (2.083M unrounded), and the coordinating session's own 42K over 23 messages.**
  - 36b's commit agent, 106K, last changed at 21:46:02.
  - The landing workflow's agreed changes, one worker, 273K.
  - 36b's post-batch review, 587K.
  - The record-landing workflow `wf_3c1fc4f7-262`, 719K (sort 212K, write 71K and fix 78K on Sonnet, cold read 58K, check 192K, judge 108K), with its two headless writers in the 36b landing folder, 400K. Its land agent, 72K, last changed at 22:50:54, after the commit, and counts in span 2.
  - Against climb batch 36's landing span, 7.61M (`reviews/batch-36b-review.md`, section 6): 73 % less, with no study beside it and no skill update.
- **Span 2, the preparation,** from 22:50:12 to the launch, 23:15:26.464. `spend.py` printed 4.24M and 3.39M from 1795994126.464: **0.85M over 4 transcripts, and the coordinating session's own 30K over 13 messages.** The record-landing's land agent 72K; the corrections of the record and the ledger 241K; run 1's preparation (the record read again, the manifest) 500K; the base build 37K. The record's own planning and its Fable check fell in climb batch 36b's run span (that review, section 6, span 3).
- **Span 3, the run,** 23:15:26.464 to `5e0ff14a7a` (03:32:40). `spend.py` printed 3.39M and 0.50M from 1796009560: **2.89M over 12 transcripts, and the coordinating session's own 20K over 21 messages.** All of it is the run's 12 agents to the review; the commit agent, 110K, last changed at 03:34:15 and counts after the span, with this review.

So climb batch 36b's landing work cost 2.09M, this run's preparation 0.85M, and the run 2.89M, its commit agent's 0.11M after it.

**The briefing's use.**
- **8 of 8 briefed launches read their briefing, 100 %. None read it in its first turn** (each first turn loaded the skill). The briefed launches are the four workers and the four skeptics; the disk check, the gather, the review, the gate and the commit stage have none by design.
- When, by call and seconds after the start: skeptic A at call 5, 18 s; skeptic P at 5, 19 s; skeptic K at 5, 20 s; skeptic G at 7, 25 s; rung A at 14, 43 s; rung P at 11, 47 s; rung G at 14, 53 s; rung K at 14, 59 s (`brief2.py`, `brief3.py`). The workers read it in its two parts, the skeptics in one or two.
- Its results came to about 92K tokens, 3.1 % of writes.

**Other measures** (`batch-measures.py`, and by reading where it differs).
- First calls: 724K (24.1 %), 7 cold. Cache refills: 0. Refusal cycles: 0. Rulings and repairs on the merged tree: 0.
- No foreground call ran past 241 s: every long call is a `wait_for` capped at 240 s (`longcalls.py`). Climb batch 36b's process finding 2 held.
- Builds: rung K 7 and rung P 6, one for each row's edit, each on a new code state; rung G 2; rung A none (library edits, read by walk at run time); skeptic K 1, skeptic P 2 (the first compiled nothing, in 4 s); the gather 1; the gate 1, which kept both caches folders (2 s).
- The skill's load, by a rough count (`skill.py`): about 542K, 18 %. `revival-changes.md` was read by 10 of the 13 launches, all but the disk check, the gate and the commit stage.
- Error results: 42.
- Per agent, in order of start (ids are the transcripts' `agent-<id>.jsonl`): disk `ab756da7`, 66K, 0.1 min; rung K `ac25bf2a`, 367K, 60.1; rung P `a4c529da`, 219K, 54.8; rung G `a8fe3e4d`, 286K, 53.9; rung A `a2325a71`, 315K, 49.9; skeptic P `a9d9c5f5`, 234K, 36.2; skeptic K `a9157a0b`, 236K, 38.6; skeptic G `a4e6cd86`, 207K, 15.2; skeptic A `a129c141`, 165K, 9.0; gather `acc86e98`, 322K, 44.0; gate `a17209c8`, 115K, 46.9; review `a91b3420`, 362K, 51.1; commit `a9663d1b`, 110K, 3.3.

### 8. Re-measuring: a build, a suite or a measurement on a code state that another stage ran

By each agent's commands (`runs3.py`):
- **No suite ran twice on one code state.** K ran `testQuick` and `testOneLibrary` on its last code, its skeptic both on its fix `170010fb1b`; P ran `testSystem` and `testQuick` on `731c90a2bb`, its skeptic both on its fix `589c756fb6`; G ran `testQuick` and `testOneLibrary` on `cc525a4713`; A ran `testSystem` and `testOneLibrary` on its last library; G's and A's skeptics ran none, their commits changing no code; the gate ran each track once on the merged code.
- **The stages:** K, A and P once each on their final trees, K and P with the before-and-after timing that P-148 asks and a profile pass; the skeptics of K and P ran the count stage on the base build and the worker's head, the manual's one exception; the gate once each.
- **The gather's tests** ran once each on the merged code, in three calls: 12 walk tests, 46 compiled, 16 one-library with `OneLibraryComponents.test` named first and each run test after its compile test (36b's process finding 7 held); row 702's unit test once.
- **The specification was built once,** by the gather; the commit stage copied its PDF. **The demos ran once,** at the gather, 52 of 52 to their end; **the microGPT quick pair once,** at the commit stage.

### 9. Three events

**No agent ran twice.** The journal holds one `launched` line, 13 `started` lines and 13 `result` lines, each label once. No process stop, container restart, VM restart or usage limit fell in the run: the machine's last start is 16:18:28 UTC on 2026-11-29 (`uptime -s`), 6 h 57 min before the launch.

**No commit other than the batch's fell between the gather's start and the batch's push.** The gather's first record is at 01:55:49 and its first commit, K's `bdee2a4c65`, at 01:58:38; its preconditions held, `git status --porcelain` empty and the base an ancestor of `HEAD`, then `2ca2b48be2` (RECORD.md:7), whose one commit after the base is the boot note. `main`'s reflog from 01:58 to the push holds only the batch's eight commits and one amend of G's commit by the gather (`d411df9994` to `e0b8983dbc`, 02:00:49), before any push. `origin/main` moved from `2ca2b48be2` to `5e0ff14a7a` by the commit stage's one atomic push at 03:32:57; the coordinator's next commit is the boot note `118932e7cc` at 03:35:07.

**No agent received text from outside its brief.**
- The first record of each transcript is the harness's '[Workflow harness — computed task]' message, the brief. Each agent but the disk check received one more text message as the user: the skill's text after its own load of the skill (`usertext.py`).
- No marker '<agent-message', 'Another Claude session' or 'sent a message while you were working' stands in any of the 13 transcripts.
- The shared task list's reminders reached every agent but the disk check, each empty (`taskrem.py`).

## Part 1. Conformance

No departure from a decision of the curator's landed. **No finding of this review would change a decision of his.** The near ones, and why each is not one:
- Row 932 closed with a test of another form than fork X3's letter allows: a record's default, not his decision, kept in its purpose (section 2).
- P.reserved.1, a program the base ran now refused: the grammar settles it (section 2).
- A.worker.2 and P.worker.1, filed "No default on record": P-180 and F-383 settle them (finding 2).

### Findings for the record, with no decision of his changed

1. **F-383 overstates walk's harness, and F-416 now says the opposite for one phase.** F-383's title: "Walk's harness counts a static error that a phase raises before the run, such as the disambiguator's, as a refusal at load". Row 1160 measured that the harness reports a refusal of the parser's syntax check, as 'Object method n lacks a body.', as 'Failed after load', since `FileTests.InterpreterTest.thrownAtLoad` (`tests/unit_tests/FileTests.java:875-885`) counts only a `StaticError` in the cause chain or a frame of `Driver.evalComponent`, and the syntax check's error arrives as a `ProgramError` of the parse (the row's notes; the worker's transcript, call `o23DFU`). F-416 ends: "The walk harness counts no refusal of the parser's syntax check as a refusal at load (row 1160)". The skill's `tests-writing.md:45` says the same as F-383. Owed: F-383 narrowed, "a static error of a phase after the parse, such as the disambiguator's; the parser's syntax check's refusal is reported 'Failed after load' (row 1160)". The sentence of the skill is a trap of row 1160, which by the rule since `403a0e60cb` goes to the coordinator, not the skill (Part 3).
2. **Three of the eight entries on his list are filed "No default on record" where the record settles two and the third is the manual's.**
   - A.worker.2 (`PLAN.md:819`), row 837: "Write the field's type in the library, as `Library/CovariantCollection.fss:135` does, or wait for the checker's fix of row 837?" P-180 settles it: "a defect is fixed, not only recorded in the gap ledger or taught in a skill as a workaround". The defect is the checker's (row 837: `scala_src/typechecker/Thunker.scala:91` refuses an object's field without a type, which the grammar's `FldDecl` allows), classed medium (`compile-ladder/plan-37/triage/slice-6.md:37`). `CovariantCollection.fss:135`'s `sz: ZZ32` is itself the revival's workaround of the same refusal (`96fcd051f0`, 2026-10-30, "List's two imports enter the distance stage and pass the checker"), which row 837's fix lets go. Default: the library stays as written; row 837 with the checker's mediums for a later batch.
   - P.worker.1 (`:821`), row 1160: F-383 and `tests-writing.md:45` state the rule that a static error of a phase before the run counts; the harness departs from it. Default: the harness's fix, `thrownAtLoad` counting the parse's `ProgramError`, as a small row of the next small-defect batch.
   - review.1 (`:823`), the FACTS citations that the batch's own edits moved: a step of the batch, for the manual, not a question (process finding 3).
   - G.worker.1 (`:816`) asks whether the gather should drop or reword the preamble's item, which the gather had already reworded; the entry says so.
   - The 36b review's process finding 5 asked that only an item that no entry or word of his settles go under that heading. The manual took its routed half (`20b6332e9b`, finding 5: routed work on the list for the batch after, which held: review-routed.1 is on climb batch 36's line in phase 4) and not the other.
3. **The record plans to remove two guards that row 702's fix does not make needless.** `CLIMB-BATCH-37.md:874`: "after run 1, `explorations/experiment/env.sh`'s removal of old parser folders (`:13-21`) and `rung-inference-walk/harness-one.sh:37`'s private `java.io.tmpdir`, which row 702's fix makes needless." The fix is a shutdown hook (`RatsUtil.java:141`), and a JVM killed without its hooks still leaves its folder (F-416). The project's runners stop a JVM that overruns by `timeout -k`, whose kill skips the hooks: `tools/suite-compiled/run.sh:68`, `tools/mg-run.sh:30`, and the brief's rule that every probe runs as `timeout -k 5 120 bin/fortress P.fss` (`20b6332e9b`). `env.sh`'s sweep deletes only a folder idle for an hour that no live `java` can own (`:13-21`), and `harness-one.sh`'s private folder keeps a killed run's folder in its tree's `tmp/`. Owed: both stay; F-203 stays as it is; the skill's passages are rewritten to "a run deletes its folder at exit; one killed without its hooks leaves it", not dropped (Part 3).
4. **review-routed.1's owner, by its words, is run 2's rung N, whose section does not hold it.** The step: "by the next rung that edits the interpreter's library or its tests: write `_ = f()` there" (`PLAN.md:61`). Rung N of run 2 edits `Library/FortressLibrary.fsi`, `.fss` and `Library/QuickCheck.fss`. N's section lists its files and keeps to them ("Files"), and `tests/NativeArraySubscriptBoundsWalk.fss` is not among them. Owed, at run 2's read on this landed tree: the step added to N's section with its file, or its words given a home that a section names (Part 5).
5. **The test form that the record wrote for row 932 could not pass after the fix, and neither the planner nor the check before the launch read it so.** The check ran the program on the base ("row 932, 'java.lang.ArrayIndexOutOfBoundsException ...' after `REACHED`, past a `catch`", `climb-batch-37-review.md:93`), the failure the test needed, not the pass. F-415 now states why. A miss of the record, caught by the worker (process finding 4).
6. **The skeptics' work was right:** two defects of the change fixed (K's `tupleJoin` atomic cases, P's `inTrait`), one change that no test reached given a test (P's `forBlock`), three rows filed with their programs (1156, 1158 and, by the worker with the skeptic's confirmation, 1157), five programs' verdicts checked on the base (G), and five corrections of record text.

### Corrections owed in the record

- **FACTS, false and on no list:** F-383 (finding 1).
- **FACTS, on the record's list and left:** F-203, rightly (finding 3).
- **The ledger:** rows 1156 to 1161 filed; 368 and 837 rewritten; 26 rows closed; `ledger.py landing-check` printed 'no finding' at the gather and at the review. Nothing owed.
- **The batch record, for run 2:** `CLIMB-BATCH-37.md:874`'s plan for `env.sh` and `harness-one.sh` (finding 3); review-routed.1's home (finding 4); the lines of Part 5.

## Part 2. Did the practice hold

### The practice's measures, the last five runs

(B35 run 1; B35 run 2; B36 run 1; B36 run 2; B37 run 1.) The figures before B37 run 1 are `reviews/batch-36b-review.md`'s, Part 2.
- Written: 5.69M; 3.94M; 5.35M; 2.62M; 3.00M.
- The tier: Opus each; B35 run 1's second judge on the merged tree on Fable.
- Launches lost to restarts or the disk: 0 each time.
- Per landed rung: 1.14M; 1.31M; 1.34M; 0.66M; 0.75M.
- Rows closed against rows opened: 8 against 8; 7 against 10; 14 against 8; 6 against 3; 26 against 6.
- Written per row closed: 0.71M; 0.56M; 0.38M; 0.44M; 0.12M.
- First calls: 1.18M, 13 cold; 0.63M, 7 cold; 0.87M, 9 cold; 0.68M, 7 cold; 0.72M, 7 cold.
- Cache refills: 0; 1, 398K; 0; 1, 144K; 0.
- Refusal cycles: 1 rung, 175K; 0; 0; 0; 0.
- Rulings and repairs on the merged tree: 0.99M and a second gate; 0; 0.36M, no second gate; 0; 0.
- Skeptic fix commits (defects of the change): 8 (1), one a trim; 12 (2); 15 (1), one a trim; 7 (1); 10 (2), no trim.
- Distance: 0 each time.
- Count stage at the gate: about 73 s; about 69 s; about 66 s; about 140 s, beside step 7; about 105 s, alone.
- Distance stage at the gate: 127 s; 130 s; 117 s; 188 s; 196 s.
- Skill's load: about 19 %; about 15 %; about 15 %; about 18 %; about 18 %.
- Briefing, estimated: 2.9 %; 1.4 %; 2.2 %; 2.1 %; 3.1 %.
- The statement of the expected failure in the call that first runs a test: 5 of 5; 3 of 3; 4 of 4; 4 of 4; 4 of 4.
- microGPT quick pair: 7 of 7 both, each time.

### Process findings

Numbered for the coordinator, who improves the batch script and the practice from them between batches.

1. **The record priced a small row at 2.7 times what it cost.** It priced each row at about 0.2M beside 0.15M a rung, and a worker at about 20 minutes a row, from climb batch 36's rungs of three to five rows that were not small (`CLIMB-BATCH-37.md`, "Cost and time"); the rows cost 60K to 86K and 7 to 15 agent-minutes, worker with skeptic. Run 2's record gives "about 6.1 million, 6.9 million with the reserve ... About 7 hours 45 minutes" for 27 rows of the same triage. Proposed (mine): price a small row at about 80K and 12 agent-minutes, a rung at about 0.5M, the fixed roles at about 1.0M; run 2 at about 3.2M, a range of 2.6 to 4.2M, and about 4 h 30 min; check-ins for about 5 hours, as the boot note already plans.
2. **Items that the record settles still reach his list,** for the fifth batch running (Part 1, finding 2). The manual built 36b's finding 5 for routed work only. Proposed (mine, as before): the gather and the review file under "listed for his review" only an item that no entry or word of his settles, naming the entry for each other; an item that asks for work already done is not filed; `ROW_RULES`'s form of a test before a filing serves as the model.
3. **The batch's own edits moved the line citations of 18 FACTS entries, six of them entries the batch rewrote,** and no stage re-read them before the review did (review.1). Proposed (mine): after its last rung, the gather runs one check of each FACTS citation `FILE:LINE` whose file the batch's diff touches, by `git diff -U0` of that file, and re-maps each through `record.py set` in its record commit; the review checks the result.
4. **A section's test form was checked only on the base** (Part 1, finding 5). Proposed (mine): where a section's test catches a library failure or asserts output, the planner reads the harness's green rule (`tests-writing.md:42`, and `fail`'s `FAIL:` at `Library/FortressLibrary.fss:54-57`) against what the fixed code prints, and the check before the launch runs the test's form on the base and says by reading whether it can pass after the fix. The same reading would have said that row 1074's second form might go with the fix.
5. **A routed step owned by "the next rung that edits X" fell on a rung whose section does not hold it** (Part 1, finding 4). Proposed (mine): the review names the batch or the record that owns a routed step, and the next record's read on the landed tree folds each such step into a section or names its later home.
6. **Of climb batch 36b's process findings:** 1 held (the count stage alone after step 7); 2 held (no foreground call past 241 s, no refill); 3 did not arise (no row filed `CONTESTED`); 4 held (row 368's rewrite narrowed it; row 837 took a note); 5 held for routed work and not for settled items (finding 2 above); 6 held (F-413 and F-416 point to `SKEPTIC.md`); 7 held (section 8); 9 did not arise (the check before this launch came before that finding). Climb batch 36's process finding 1 held too (step 7's candidates read and routed).

### Misses, by kind

Numbered on from `batch-36b-review.md`'s 1488.

Found before the launch or inside the batch:
- **The record's text wrong or short, caught before the launch:** 1489, the Fable check's 18 changes (row 125 taken out, row 938's test and `ready()`, row 372's generic forms, row 128's test form, row 932's ground, row 842's `settable`, a test first for row 768's `opr` case, among them; `climb-batch-37-review.md`, section 2), and the read on 36b's landed tree (K's and G's lines of Appendix I by 22, W's by 3, N's grep and `strToFloat`'s line).
- **The plan's words narrower than what landed:** 1490, rows 1074's second form and 1043's `atomic 1` fixed where the section expected one to stay; K's two call sites beyond `equalMember`; P's `inObject` restore; G's five moved programs and its helper class; the preamble outside G's section.
- **A test form that could not pass after the fix, caught by the worker:** 1491, row 932's (Part 1, finding 5).
- **Defects of a change, caught before landing:** 1492, K's `tupleJoin` without atomic cases (`170010fb1b`); P's `inTrait` left set (`589c756fb6`).
- **A change that no test reached, caught:** 1493, P's `forBlock` restore (`c7ae20e5f7`), which showed P.reserved.1.
- **Defects of the tree found and filed, not the batch's:** 1494, rows 1156 (K's skeptic), 1157 (G), 1158 (G's skeptic), 1159 (A), 1160 (P), 1161 (the review).
- **Record text corrected by the skeptics:** 1495, F-403's words (P), F-268's (G), the five programs' attribution (G), the triage citations of two reports (G, A).
- **FACTS citations moved by the batch's own edits:** 1496, 18 entries, re-mapped by the review (process finding 3).
- **A revival change that named the revival's object the team's:** 1497, `SimpleMappedSeqIndexed` in RECORD.md, and PureList's old line (the review).
- **A landed test that the specification makes ill-typed:** 1498, `NativeArraySubscriptBoundsWalk.fss:8`, a block's non-last `f()` of type `Any` (`blocks.tex:48-52`), found by step 7 and routed by the review.
- **Step 7's failing candidates, read and routed:** 1499, all nine (the review).

Found by this review:
- 1500, F-383 overstating walk's harness against row 1160 and F-416 (Part 1, finding 1);
- 1501, three entries on his list filed "No default on record", two settled by P-180 and F-383, and one asking for done work (finding 2);
- 1502, the record's plan to remove two guards that a killed JVM still needs (finding 3);
- 1503, review-routed.1 owned by run 2's rung N by its words, and in no section (finding 4);
- 1504, the record's estimate 2.3 times the run (process finding 1);
- 1505, the skill's update held while run 2's rungs meet 36b's false passages (Part 4, step 5).

**Against the earlier notes.** 11 misses were found before the launch or inside the batch (1489 to 1499), against climb batch 36b's 11. No departure from a decision of his landed, and no finding goes to him as an ask.

## Part 3. For the skill writer

The sentences of `fortress-repo` that the landing makes false or needless, read on `main` at `118932e7cc`; the batch changed no file under `.claude/`, and the skill last changed at `1959157fb4`. Climb batch 36b's list (its review, Part 3) still waits beside this one. The proposed wording is mine; the writer keeps the skill's form. The revival changes are in `compile-ladder/climb-batch-37/RECORD.md`, "Revival changes, for the skill writer": K's, G's, A's and P's.

**Needless or false, on the record's list, checked at their lines:**
1. `references/compiler.md:145`: "At a binding without a declared type, the checker refuses a `try` whose block and `catch` clause end in numerals ... (ledger row 1074). It also refuses a tuple binding to a `case` or a `try` whose branches are numeral tuples ... (ledger row 1075). Declare the types". Goes whole: both forms of row 1074 and row 1075 bind (F-413). A `try` with a `finally` clause at a declared type is still refused (row 1156), a new trap for the coordinator.
2. `references/compiler.md:150`: "the checker refuses an atomic expression whose value is a numeral ... and `atomic 1` fails the JVM's verification (ledger row 1043). Write `atomic do ... end`." Goes whole: `atomic 1` verifies (`AtomicExprNumeralBody`).
3. `references/compiler.md:168`: "The export check compares no value parameter's name ... (ledger row 839). Give each value parameter the api's name." Goes: the check refuses another name or order.
4. `references/library.md:45`: "A component's getter does not match it, so declare a field in the component too (ledger row 842)." Rewritten: a getter of its name and type meets a field that is not `hidden`, with a setter where the field is `settable` or `var`; a `hidden` field only by a field (F-412).
5. `references/compiler.md:84`: "With a tuple that holds `Any` there, the code generator crashes (ledger row 889)." Rewritten: it crashes only where an element of the tuple or arrow is itself a tuple or an arrow (row 1158).
6. `references/build-and-caches.md:12-13` (the term: "never deletes it"), `:31`, `:37-39` (`rm -rf <tree>/tmp/fortress*rats`) and `references/gate.md:32` (deleting `/tmp/fortress*rats`). Rewritten, not dropped: a run deletes its parser folder at exit; one killed without its shutdown hooks leaves it, so the removal stays for those (Part 1, finding 3).

**On no list:**
7. `references/compiler.md:129`: "The wrapper generator wraps every method of a class that it is given, the private methods too ... So give every method of a helper class a signature that maps to Fortress, also a private method." Rewritten: it wraps the public, protected and package methods, and skips a private one (F-106, row 368).

**New traps and rules, which by the rule since `403a0e60cb` go to the coordinator, not the skill:** rows 1156 to 1161; row 1160's departure from `tests-writing.md:45`; F-415's form of a walk test of a library `fail` (a plain test that catches one is red, since `fail` prints `FAIL:`); and F-383's convention that a compiled test of a right refusal is `XXX`-named and stays green, which `tests-writing.md`'s definition of an `XXX` test ("fails today") and its search for tests to promote (`:122`) do not foresee: seven such files landed.

**Sentences that hold, met by the batch:** `references/tests-writing.md`'s order (section 4) and its "a failure while the top-level variables are initialised ... counts as a refusal" (row 932's test).

## Part 4. Routing

The routing check of the manual's "After the landing: the coordinator's routing", step by step.

**Step 1, each decision named in one line:** section 2. **Step 1a, the base build of the landed tree:** not made yet. `/home/user/fortress-base37` stands at `44f8a2e307`, and 10.51 GiB are free (`df -P /home/user`, 11,023,828 blocks available); the boot note removes it and builds `/home/user/fortress-base37b` at run 2's base.

**Step 2, every open row and item filed.** Each item carries its kind in one line.

*Items for him: `PLAN.md:813-823`, "Climb batch 37, listed for his review". By my sort, none is a question, so the group holds nothing after the routing, and no review-queue item opens.*
- G.worker.1, G.skeptic.1, G.worker.2 and G.skeptic.3 (`:816`), the preamble's item and row 1157 in Appendix I: done by the gather, settled by the rule that the revival's text says what the tree does; a default that informs him; the landing's one line.
- G.worker.3 and G.skeptic.2 (`:817`), the skill's passages: Part 3, items 5 and 7; for the skill writer, not him.
- A.worker.1 and A.skeptic.1 (`:818`), row 932's test form: closes as landed (section 2); the landing's one line.
- A.worker.2 (`:819`), row 837: P-180 settles it (Part 1, finding 2); row 837 with the checker's mediums.
- A.worker.3 (`:820`), row 1159: routing; a small row of the next small-defect batch, two api lines (`Library/PureList.fsi`).
- P.worker.1 and P.skeptic.1 (`:821`), row 1160: F-383's rule settles it; a small row of the next small-defect batch.
- P.worker.2 and P.skeptic.2 (`:822`), row 702's passages: Part 3, item 6; for the skill writer.
- review.1 (`:823`), the FACTS citations: the manual's (process finding 3).

*Open rows.*
- The rows that this run opened, each with a home that a list must give: 1156 (the checker's `try` with `finally`, `impls/Misc.scala:822-826`) and 1158 (the code generator's nested element, `CodeGen.java:6758`, `:6787`), each a few lines beside a fix of this run, for the next small-defect batch; 1157 (walk's `FTypeGeneric.java:101`), with walk's generic objects (`CLIMB-BATCH-37.md`, section 8, "Walk's generic methods"); 1159 and 1160, small, as above; 1161 (`NEGATIVE-BOUNDED`, a design limit of `Array2`'s `shift`), with the compiled one library's walls on climb batch 36's line in phase 4.
- Rewritten and staying: 368's public half, with the code generator's next small rows; 837, medium, with the checker's mediums (section 8's list).
- The record's section 8 lists the medium rows for a next batch; this run's rows join it.

*Record defaults.* Forks X1 to X3, K1, K2, G1, A1 and P1, none consequential, need no queue item: F-412 to F-416 state what each rung built, and the batch record keeps the forks.

*Queue items that the landing built or made stale.* None of run 1's; item 110 (rows 456 and 457) waits for run 2's rung N.

*PLAN lines that the batch built or made stale.* "Next" (`PLAN.md:13`) still names climb batch 36b as the last landing. Phase 4 has no line for climb batch 37, its twenty-first batch. The "Runs" line (`:9`) can say 7 of 7 through climb batch 37.

**Step 3, FACTS:** F-383 (Part 1); the commit stage has written the landed count, the distance and the stages' seconds (F-53, F-240). **Step 4, the skills:** Part 3, held with 36b's list for the record-landing's second run, at his word of 2026-11-24. **Step 5, the next batch after step 4:** the step does not hold this time. Run 2 launches before the skill's update, by the boot note's plan, so its workers read a skill that holds 36b's false passages on `asFloat` (`revival-changes.md:93`, `:112`, `:116`; `library.md:23`; `compiler.md:144`), which rung N's tests of numbers meet first: no library declares `asFloat` now, so a test that writes `asFloat(x)` from the skill is refused (by reading); and this run's passages, which its rungs meet less. Default (mine): run 2's "What every agent reads first" names, in one line, that the skill's `asFloat` passages are stale and the conversion is `x.asRR64` (P-165); the coordinator's call. **Step 6:** this review.

**The manual and the script:** process findings 1 to 5.

## Part 5. For the batch after

The batch after is run 2, climb batch 37b, rungs W, L, U and N of the same record, on this landed tree. Its sections cite lines of `c1e4e30855`, read again on it (`CLIMB-BATCH-37.md:7`), and this run's base differs from that tree only in records. So this landing's hunks are all that moved its citations. Checked by the landing's hunks (`git diff -U0 44f8a2e307 5e0ff14a7a`) and by comparing each cited range's text on both commits (`diff` of `sed -n` of the range).

**What this landing moved in run 2's sections.**
- **W: nothing.** Run 1 edited none of `interpreter/evaluator/Evaluator.java`, `LHSEvaluator.java`, `BuildLetEnvironments.java`, `BuildEnvironments.java` or `interpreter/rewrite/DesugarerVisitor.java`, nor any test that W names.
- **L's code: nothing.** Run 1 edited none of `FTraitOrObject.java`, `nodes_util/NodeComparator.java`, `BuildEnvironments.java`, `values/Coercions.java` or `tasks/SpawnTask.java`, nor `inference.tex` or `parallelism.tex`.
- **L's lines of `Specification/appendices/changes.tex`:** `:2419-2422` and `:2723-2727` stand; `:5547-5550` (row 1135) is now `:5535-5538`; `:6615-6616` (rows 307 and 761) is `:6600-6601`, in a sentence that now runs to `:6603` and ends with the gather's clause on row 1157, which L keeps whole; `:6677` is `:6663`. `Specification/fortress/preamble.tex:110` (deferred exceptions) is `:111`, after the gather's three-line item at `:101-103`.
- **U's code: nothing.** Run 1 edited none of `parser/Literal.rats`, `nodes_util/ExprFactory.java`, the four helpers or `FChar.java`. Rung P regenerated and committed the tracked `parser/Fortress.java` and `parser/templateparser/TemplateParser.java`; U's edit of `Literal.rats` regenerates both again, to be committed as P did (its decision 2).
- **U's line of `changes.tex`:** `:5167-5171` (row 924) is now `:5155-5159`, its text the same.
- **N's library lines:** `Library/FortressLibrary.fss:160-182`, `:187-189`, `:199-200`, `:207-216`, `:752-795`, `:1256-1257` and `:1822-1832`, `.fsi:471-500`, `:766` and `:1071-1080`, and `Library/QuickCheck.fss:322` stand. `strToFloat`'s `:4861-4867` is now `:4864-4870`, its `.asRR64` at `:4869`, after rung A's three lines at `:3129-3130` and `:4584`.
- **N's citations of Appendix I (row 905):** its grep prints 24 lines, as before. The lines that its section names, `:1312` to `:3949`, stand; two that it does not name moved, `:5019` and `:5225` of the base, now `:5007` and `:5213`. Rung A moved no line of the library that a citation names: A's edits of `FortressLibrary.fsi` are at `:1446`, `:1900` and `:2571`, below every `.fsi` line cited.
- **"The rule the rungs keep"** (`CLIMB-BATCH-37.md:755`): L at `:2419-2422`, `:2723-2727`, `:5535-5538`, `:6600-6601` and `:6663`; U at `:5155-5159`.
- **The gate's comparand:** this run's gate, `compile-ladder/climb-batch-37/gate/`: 3,808 tests in 65 suites, `CompilerJUTest` 1,878, `OneLibraryJUTest` 64, `OtherCompilerJUTest` 263, `LibraryJUTest` 86, `ParserJUTest` 188, the system shards 915, `RatsTempDirJUTest` 1, `SpecDataJUTest` 130, 24 atomic programs in 72 runs, step 7's list of 287 programs (with `XXXOprParamMethodWalk`), the count 0 and the distance 0 with `#crash none`, microGPT's pair 7 of 7 each.

**What in run 1's result bears on a row of run 2.** No row of run 2 changed (a diff of its 27 rows' lines on both commits). Five points bear on its work:
- **review-routed.1 falls to rung N by its words** (Part 1, finding 4): add the step to N's section with its file, `tests/NativeArraySubscriptBoundsWalk.fss:8`, or give it another home.
- **Row 1161 cites `Library/FortressLibrary.fsi` and `.fss`, N's files.** By P-180 and fork X3, N's report says why it stays: no triage class, and its fix changes the declared type of `Array2`'s `shift`, which is no small row.
- **Row 1160 and rung A's test of row 932:** the harness counts a stop as a refusal at load only when a `StaticError` is in its cause chain or `Driver.evalComponent` is on the stack (`FileTests.java:875-885`, row 1160's notes). So a refusal of the parser's syntax check cannot be asserted by a `load_` key, and a stop raised in a parallel task can read 'Failed after load', as rung A's first form of its test did in 6 of 8 runs (A's decision on row 932). L's and W's refusals at load (a cyclic hierarchy, a numeral type, a block's literal of another size) are walk's load checks; by reading, the harness counts them; each rung sees its own test pass through the harness.
- **F-415:** a plain walk test that catches a library `fail` is red. L's row 938 test catches `DivisionByZero`, which the library throws without `fail` (`Library/FortressLibrary.fss:706`, `:711`; `nativeHelpers/simpleArbitraryPrecisionArith.java:48`), so it is not touched.
- **The skill:** run 2's workers read 36b's stale `asFloat` passages, rung N's numbers first (Part 4, step 5).

**The list for the later batch** (climb batch 36's line in phase 4, `PLAN.md:61`) stands, with this run's rows: 1156, 1158, 1159 and 1160 as small rows for the next small-defect batch; 1157 with walk's generic objects; 1161 beside the compiled one library's walls; 368's public half and 837 with the mediums.

## What I did not do

- I built nothing and ran no Fortress program, suite, stage or JVM. I changed no code, test, specification text or entry of the record. I wrote this file and its line of `INDEX.md`.
- I read the run's transcripts through scripts and the journal's results. For climb batch 36b's landing work and the preparation, I read only the transcripts' labels, times, models and writes, and two first messages.
- A workflow's journal holds no times. The run's times are the agents' first and last records, the commits' times and the reflogs.
- These are by reading, not run:
  - that a JVM killed with `timeout -k` leaves its parser folder (finding 3), by Java's rule that shutdown hooks do not run on a kill;
  - that `FileTests.thrownAtLoad` counts no `ProgramError` of the parse (finding 1), from row 1160's notes;
  - that `SimpleMappedSeqIndexed`'s new `reverse` answers a generator that is no longer sequential, as the library's sequential filter's `reverse` already does (`FilterGenerator`'s, `Library/FortressLibrary.fss:4078`); no row holds whether a `reverse` keeps `seq`, and no gated test can tell at four elements, which walk runs in order.
- I did not check each rung's reported runs against its logs; the skeptics and the merged-diff review did, and I cite them. I read the source diffs of the four rungs whole, and of the tests the programs that the decisions and findings name.
- The skill's load is a rough count, not `skill-load.py`'s. The split of the spans by purpose is by each transcript's label and times.

## The steps due before the batch after

1. **The landing's own steps** (`references/batch.md`, "The landing"): the batch's to-dos swept (done, by the boot note); each decision named in one line: forks X1 to X3, K1, K2, G1, A1, P1, the workers' and skeptics' decisions of section 2, row 932's test against X3's letter, the preamble's rewording, and P.reserved.1.
2. **The record-landing workflow for run 1** (`tools/record-landing/README.md`, with `batch: '37'`, `base: '44f8a2e307789f27f4b82be850d6521a29d548be'`, `landing: '5e0ff14a7a5089b5708c9e8327371f599d54a515'`), with: F-383 narrowed (finding 1); F-203 left; the group "Climb batch 37, listed for his review" emptied, each item with what settles it, into `PLAN-history.md` (Part 4); homes for rows 1156 to 1161, 368 and 837; "Next", phase 4's line for climb batch 37 and the "Runs" line; no review-queue item.
3. **Run 2's record read again on this landed tree** (Part 5): L's and U's lines of `changes.tex` and the preamble's line, N's `strToFloat` lines, "The rule the rungs keep", the gate's comparand; review-routed.1 placed; the record's plan for `env.sh` and `harness-one.sh` corrected (finding 3); its estimate repriced (process finding 1); one line on the stale `asFloat` passages in "What every agent reads first", if the coordinator so chooses (Part 4, step 5). Then the generator's block for `--run 2`, its checks and the splice.
4. **The base build of the landed tree for run 2** (the manual's routing, step 1a, and the record's "Before the launch"): `/home/user/fortress-base37` removed, `/home/user/fortress-base37b` built at run 2's base and proven; 10 GiB free for four rungs (10.51 GiB now, with base37 on the disk).
5. **The skill passages** (Part 3), with 36b's, for the record-landing's second run when his word allows it.
6. **The script and the manual** (process findings 2 to 5), before the next launch: his list for questions only; the FACTS citations re-mapped at the gather; a section's test form read for its pass; a routed step given a section.

## For the curator

Run 1 of climb batch 37 ran from 23:15 UTC on 29 November to 03:34 UTC on 30 November. In your time that is 00:15 to 04:34. It is pushed. All four tasks landed. No line of the model program changed. You gave the go on 29 November: "we concentrate on fixing low-hanging fruit ... house cleaning, all the small chores, fixes". Every decision took the planner's default. None needs your answer. This section is your review of them.

The words that this section uses:
- **Walk** is the interpreter. The **compiled path** checks a program with the **checker** and then writes JVM bytecode with the **code generator**. The **run time** is the Java code that a compiled program runs on. The **front end** is the part both paths share: the parser, which reads the text, and the phases that bind each name.
- The **one library** is the library of the interpreter. The compiled path also has its own small library, the **prelude**, which goes at the switch-over.
- A **task** is one change of the run. The record names it a rung. A **worker** is an agent that does one task. A **skeptic** is a second agent that examines the worker's change and fixes what it finds.
- A **row** is one known defect in the ledger, the project's list of bugs. An **expected-failure test** is a test that is known to fail and is marked so; to **promote** it is to make it a plain test once the fix lands.
- An **api** is a component's interface. The **export check** compares a component with the api it exports.
- A **numeral** is a number written in the program, as `4`. Its **default type** is the type it takes where nothing fixes one, a 32-bit integer for `4`.
- A **getter** is a method called without parentheses, as `x.data`. An **object expression** makes one object in place, without a declaration of its own.
- A **fork** is a design question with more than one way. A **default** is the way that the record chose before the run. The **gate** is the full check before a run lands.

**What each task fixed.** Each program is shortened from the tests that landed.

- **K. The checker: seven defects, all fixed.** The checker changed.

      x = try
          4
        catch e
          Exception => 5
        end
      y: ZZ32 = x

  - Before, compiled: refused, 'NaturalNumeral cannot be written in a program except as a parameter's type.'
  - Now: `x` is 4, a 32-bit integer, as under walk.

      api:        object Np(a: ZZ32) end
      component:  object Np(z: ZZ32) end

  - Before: the checker took this pair, and a client's read of `Np(3).a` died when it ran.
  - Now: the checker refuses the pair, 'different parameters for object constructors'. The two names must agree, since they name the object's field.
  - The others, in a few words: an api's field may be given by a getter of the same name and type; two declarations over a `bool` or an `opr` static argument now match; a `case` or a `try` of number pairs, and an `atomic` expression that ends in numbers, take their default type; an array literal whose elements all fail now reports each element's error, where the checker crashed.

- **G. The code generator and the run time: five defects fixed, and half of a sixth.** The code generator and the run time changed.

      trait Tr end
      object Twice extends { Tr, Tr } end

  - Before, compiled: it compiled, then died when its class loaded, 'Duplicate interface name'.
  - Now: it runs; `Twice` is a `Tr`, as under walk.

      object Op[\opr ODOT\]() end
      o = Op[\+\]()
      assert(o.asString, "Op[\\+\\]")

  - Before, compiled: it died, 'NoSuchMethodError'. Now it prints `Op[\+\]`, as under walk.
  - Walk still dies on one form: an object whose operator parameter names its own operator method. That is a new row, 1157.
  - The others: a local variable of a tuple type; an overloaded function whose type parameter is bounded by a generic type; `Any` inside a tuple in an `extends` clause; a Java helper class with a private method of a type that Fortress cannot name. A public such method still stops the import: that half of row 368 stays.

- **A. The library's arrays, lists and strings: eight defects, all fixed.** The one library changed.

      assert("abca".rangeContains(3#1, 'a'), true)

  - `3#1` is the range of one index that starts at 3, the last `a`. Before: `false`, since the search found only the first `a`. Now: `true`.

      a[i, j] := 10 (i + 1) + (j + 1)      (a 2 by 3 array)
      s = a.shift((1,1))
      t = s[(1,2)#(2,2)]
      assert(t[0,0], 12)

  - Before, under walk: 23, the wrong element, from a four-character slip. Now: 12.
  - A subscript out of the bounds of a native array, as `array[\String\](2)[5]`, now raises the library's error, which a `catch` sees, where it killed the run with a raw Java exception. microGPT's one such array, the names list of its loader, gains the test at load; no value changes.
  - The others: `Matrix` gains the elementwise product `pmul` that `Vector` has; a mapped range's `reverse`; a pure list's strided subscript; the pure list's interface header; a wrong comment in the array interface.

- **P. The front end and the build: six defects, all fixed.** The parser, the name binding that both paths run, and the build changed.

      one(): Hd = object extends Hd
          data: ZZ32 = 1
          getter num(): ZZ32 = data
        end
      two(): Hd = object extends Hd
          data: ZZ32 = 2
          getter num(): ZZ32 = data
        end

  - Before: refused, 'Top-level variable data is already declared.' Now: two objects, each with its own field.

      dim Length

  - Before: refused, 'null is not a valid unit name.' Now: a dimension with no default unit. The compiled path still builds no dimensions.
  - The others: a getter of an object expression at the end of a `do` block; an operator that nothing declares, in a chain such as `x APPROX y`, which walk now refuses when it loads the program, as the compiled path does; each run that imports a grammar now deletes its 5.8 MB folder when it ends; two of the team's test targets now leave out the one library's suite.

**The full check.** The first full check passed: 3,808 tests, no failure. The interpreter's suite ran on the compiled path: 286 programs passed by their own checks, and one more joined. The two measures of the checker on the one library stay at 0. The quick microGPT check passed 7 of 7 for both programs. 26 rows closed and 6 opened, so the ledger holds 546 open rows, 20 fewer.

**The decisions that took the planner's default.** Each one can be undone.
- **X1 to X3.** One record in two runs; the small rows of the triage; one row at a time, its test first. No other way was taken.
- **K1, K2, G1, A1, P1.** Each defect fixed the way its row gave. No other way was proposed.
- **Row 932's test.** The record asked for a test that catches each failing subscript in a plain run. Such a test cannot pass, because the library prints `FAIL:` before it raises the error, and the test runner fails any output with `FAIL`. The worker wrote the check as a stop when the program loads, in a form the tests already use. The record said a row whose test cannot be written as given stays open; the worker closed it, since the fix is the given one. The skeptic agreed.
- **The preamble's list of what is not built** said "opr static parameters in compiled code". The compiled path now runs them, so the item now names walk's gap instead.
- **One program the base ran is now refused:** a `private` local function after a nested block, as before any nested block. The grammar allows only `atomic` and `io` there.

**The items on your list.** None is a question for you. The record settles each, and the coordinator takes them off your list:
- Whether the library should write a field's type, to pass a checker defect: your rule P-180 says a defect is fixed, not worked around, so the checker gets the fix.
- Whether the test runner should count a refusal of the parser as a refusal at load: the record already states that rule, so the runner gets the fix.
- Whether row 932 may close with its test: as landed, above.
- The preamble's wording, the passages of the worker skill, a small row for a later batch, and a note on the record's line numbers: each is done or routed.

**What the two paths still do differently.**
- An object whose operator parameter names its own operator method runs compiled and dies under walk.
- A `try` with a `finally` clause at a declared type runs under walk and is refused compiled.
- A column of a shifted two-dimensional array, and a pure list's strided subscript, run under walk and are refused compiled with the one library.
- A dimension, and an object expression, run only under walk.

**Three events.**
- **No agent ran twice.** No restart fell in the run.
- **Nothing else was committed while the run merged its tasks.**
- **No message of yours reached an agent.** You sent none during the run.

**The cost.** The run wrote 3.00M tokens in 4 hours 19 minutes. The estimate was 6.8M and 8 hours 10 minutes. A small row cost about 75K tokens and 12 minutes of agent time, about a quarter of a row in the batches before. The landing work of the batch before wrote 2.09M, and the preparation of this one 0.85M.
