<!-- The gather's record of climb batch 39b, run 2 of explorations/coordinator/CLIMB-BATCH-39.md: the order of the rungs, their commits on main, the rows and entries written, the merged tree's tests, demos and specification build, the points to report, the items for the curator and where each is, and each rung's revival change for the skill writer. -->

# Climb batch 39b: the gather's record

Run 2 of `explorations/coordinator/CLIMB-BATCH-39.md`, rungs S, N, W and B, each cut from `c065187c33` on `main`. The gather started from `c065187c33`; nothing is merged and each branch stays as it is. One launch of the gather worked the batch, and one launch of each worker role worked its rung (no rung's `REPORT.md` or `SKEPTIC.md` names a second launch).

## The landed commits

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| S | `rung-compiled-pair-read-run-size` | `71e661cb4e` | `c27be39363` |
| N | `rung-checker-numeral-places` | `f0000cee83` | `ea661910b2` |
| B | `rung-shared-numerals-library` | `bcfdcb5f6a` | `c156002034` |
| W | `rung-walk-numeral-places` | `1fcc0dd5e8` | `0bd4e6a5ba` |

Then `c7ec795d3c`, "Close the rows climb batch 39b fixed", and this record's commit, which also holds step 7's re-anchored FACTS citation.

## The rungs applied, in order

S, N, B, W. No rung lands only with another (`landsOnlyWith` is empty in this batch). Read from `git diff c065187c33...<branch>` per branch before anything was applied, no file of the code or the library is shared; two files are shared, each by two rungs, and the lowest line each edits there decides:

| File | S | B | W |
|---|---|---|---|
| `explorations/compile-ladder/gate/suite-compiled.tsv` | 19 (after 18) | 29 (after 28) | |
| `ProjectFortress/tests/AnyListElementTypeWalk.fss` | | 1 | 27 |

So S goes before B, and B before W, against the manifest's order S, N, W, B for B and W. N shares no file with any rung and keeps its place after S in the manifest's order. No pair is ordered both ways and no cycle arises. The gather's corrections of the specification went into the commit of the rung that owed each: S's two in `changes.tex` (R-1333's Effect, R-1173's limits), N's one in `changes.tex`, W's in `changes.tex` and `basic/inference.tex`.

## Conflicts

None. Every hunk of the four patches applied cleanly with `git apply --3way --index`: B's four lines of `AnyListElementTypeWalk.fss` (the comment line, `:14-17`, `:22-23`) above W's hunk at `:27`, and S's fifteen lines of `suite-compiled.tsv` beside B's one, each at its own text.

## The lines that another rung's hunks moved

- `explorations/compile-ladder/gate/suite-compiled.tsv`: B's `tests/CastErrorUncheckedWalk.fss` is at `:33` on the merged tree (`:29` on B's branch), below S's four lines at `:19-21` and `:28`; S's lines after `:28` move one down (`:84-85`, `:130`, `:151`, `:186`, `:261`, `:268`, `:273`, `:299`, `:315`, `:324` under `one`).
- `Library/List.fsi`: B's hunk at `:55-60` takes two lines out, so N's citation of `opr <|[\E\] xs: E... |>` at `List.fsi:114` (N's SKEPTIC.md and its point on the library) is `:112` on the merged tree.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java`: B's citation of `forAssignment` at `:121-181`, at the base, is `:130-193` after W's hunks; R-1318's new line names the base's commit beside it, and F-458's citation was re-anchored by symbol (step 7, below).
- `Specification/appendices/changes.tex`: S's sentence at `:1738-1741` and the gather's limits after it, `:1742-1746`; R-1333's Effect, the gather's correction, `:4950-4961`; W's sentence `:5658-5661` (`:5646-5649` at the base); N's clause on row 963 removed at `:5709` (`:5696-5699` at the base). The rungs' REPORT.md and SKEPTIC.md files keep the lines of their branches, as written; this record, the rows that the gather wrote, the FACTS entries and the gather's entries in `PLAN.md` cite the merged tree.

## The tests on the merged tree

The build of the merged tree (`ant compileAll` on the code of `0bd4e6a5ba`: 'BUILD SUCCESSFUL', 'Total time: 40 seconds'; both caches folders 'started again, empty') and the library order (five compiles, `rc=0` each, the five jars in `default_repository/caches/bytecode_cache`) came first. Then each landed rung's tests, as the rung last ran them:

- Walk, one call: `explorations/compile-ladder/rung-inference-walk/harness-one.sh /home/user/fortress/tmp/gather/h39b` on W's 24 programs (`ArrayLiteralArgument`, `ArrayLiteralAssigned`, `ArrayLiteralReturnDeclaredWalk`, `ArrayLiteralUntypedWalk`, `CoercionTupleOverload`, `ExpectedTypeFixMethodField`, `FoldedQuotientAtRR64Walk`, `InferExpectedTypeCall`, `InferTupleMixedWidthsWalk`, `InferVarargs`, `NumeralJoinNarrowestWalk`, `NumeralListDisplayDeclaredWalk`, `NumeralMeetingRuleWalk`, `NumeralVarargsConvertsWalk`, `RadixNumeralInfinityRefusedWalk` with its `.test`, `TupleOrderMixedWalk`, `TypedTupleArrayLiteralWalk`, and the seven `XXXExpectedType*Walk`, `XXXFoldedQuotientAtParameterWalk` and `XXXNumeralJoinQuotientWalk`), B's six (`AnyListElementTypeWalk`, `ArrayListQuick`, `CastErrorUncheckedWalk`, `CharCodePointOutOfRangeWalk`, `ListAddLeftForeignElementRefusedWalk` with its `.test`, `XXXTupleAssignNumeralsWalk`) and S's `XXXGenericArmBoolOprWalk`:

      # harness-one 2026-12-09T12:50:27Z; tree 0bd4e6a5ba; nproc=4; load 2.66 0.93 2.22; ...; FORTRESS_THREADS=4; cache empty
      . interpret tmp/gather/h39b/tests/XXXTupleAssignNumeralsWalk
       OK Saw expected exception
      OK (31 tests)

  `XXXTupleAssignNumeralsWalk` is still an expected failure with W's evaluator in the tree: W converts a single assignment only, so R-1318's walk half stays open (B.worker.2, B.skeptic.3).

- `compiler_tests`, one call, each run test after the link test of its component: `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh gather39bc ProjectFortress/compiler_tests` on S's five (`GenericCoverCallLink`, `GenericCoverCall`, `NatOpenRunLink`, `NatOpenRun`, `XXXOprArmDispatch`), N's ten (`LabelNumeralValueCompiled`, `NumeralTypecaseSelector`, `PatternMatchingc`, `TryCompareCoerceRungE`, `TypecaseBodyCoerceRungG`, `XXX5r`, `XXXNestedLabelExitNonLastRefused`, `XXXNumeralJoinBeyondRange`, `XXXRadixNumeralInfinityRefused`, `XXXTypecaseSelectorNumeralBesideValue`) and B's three (`CharCodePointOutOfRangeCompiled`, `TupleAssignRightSideFirstCompiled`, `XXX6at`):

      . run ProjectFortress/compiler_tests/GenericCoverCall (941ms) PASS
      . run ProjectFortress/compiler_tests/NatOpenRun (1188ms) PASS
      . typecheck ProjectFortress/compiler_tests/Compiled7.PatternMatching.c.fss  OK (time = 449ms)
      OK (26 tests)

- `one_library_tests`, one call, `FORTRESS_LIBRARY=one ONE_JVM=1 ... junit.sh gather39bone ProjectFortress/one_library_tests` with `OneLibraryComponents.test` first, then S's fourteen (the seven `OneLibraryRun*` of its rows, and each of its four expected failures after its link test), N's ten and B's three:

      . run ProjectFortress/one_library_tests/OneLibraryRunMatrixRead (1721ms) PASS
      . run ProjectFortress/one_library_tests/OneLibraryRunArrayRunTimeSize (2130ms) PASS
      . compile ProjectFortress/one_library_tests/XXXFoldedNegativeConstantAtRR32 ...XXXFoldedNegativeConstantAtRR32.fss:6:13-15:
          Right-hand side has type RR64, but declared type is RR32.
       Saw expected failure
      OK (53 tests)

  `XXXFoldedNegativeConstantAtRR32` is still an expected failure with N's checker commits in the tree, so R-1375 stays open (B.skeptic.4).

No whole track ran: the gate's `testFast` and `testSystem` run them on this code.

## The demos and the specification

- The 52 team demos under walk, after the last edit of code (rung W edits walk, rung B the interpreter's library, a phase that both paths run and a class under `nativeHelpers/`): the demo driver of `explorations/compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", run as `bash tmp/run-demos.sh tmp/gather/demos39b` from the tree's root, from 12:48 to 13:16 UTC on `0bd4e6a5ba`'s code, while the merged tree's tests and the specification's build ran beside it:

      demos: 52 run, 52 reached their end
      EXIT=0

  `Generator2Demo` reached its end on this run, 'max sum of subs of x filtered by flat4 and ascending = 3' (R-986 stops it on some of its random data). So no demo stops by the batch's change. The run of `tennisRanking` writes `ProjectFortress/demos/tennis051707`, its output file, which the gather removed.

The specification, built once on `main`'s text after its last edit, W's commit `0bd4e6a5ba` (`cd Specification/fortress && ./ant genSource && ./ant tex`): 'BUILD SUCCESSFUL' twice, and `grep -c 'LaTeX Warning: Reference\|LaTeX Warning: Label .* multiply defined\|LaTeX Warning: There were multiply-defined labels\|^! Undefined control sequence' Specification/fortress/fortress.log` printed 0. The PDF is copied to `tmp/gather/fortress-batch-39b.pdf` for the commit stage; the build's files were removed. No commit after W's changes `Specification/`.

## Rows opened

| Row | Rung | Section | Claim |
|---|---|---|---|
| 1366 | S | 5 | the compiled checker crashes, 'ClassCastException: NamedOp cannot be cast to Id' (`SNodeUtil.alphaRenameTypeSchema`), comparing a declaration whose type has an `opr` static parameter (`compiler_tests/XXXOprArmDispatch.test`) |
| 1367 | S | 4 | under walk, a call dispatched over a plain declaration and one generic in a `bool` or `opr` static parameter runs the plain one where the generic one is more specific (`tests/XXXGenericArmBoolOprWalk.fss`) |
| 1368 | S (skeptic) | 9 | compiled, a dotted call at a pair's elements on a generic trait that an object instantiates at the pair dies on the instantiated interface, where the trait also declares the method at two parameters (`one_library_tests/XXXOneLibraryRunTupleElementsThroughGenericTrait.test`) |
| 1369 | S (skeptic) | 9 | compiled, a value that a call returns at a size the call opens dies at a later dotted or functional call on it (`one_library_tests/XXXOneLibraryRunOpenedSizeResult.test`) |
| 1370 | S (skeptic) | 2 | the compiled checker refuses a call that opens a value to its size as a juxtaposition operand (`one_library_tests/XXXOneLibraryOpenedSizeAsOperand.test`) |
| 1371 | S (skeptic) | 9 | compiled against the one library, `array[\(ZZ32,String)\](m)` at a size computed at run time dies, its instance named at `ConcreteTuple⟦…⟧` (`one_library_tests/XXXOneLibraryRunOpenedSizeTupleElement.test`) |
| 1372 | N | 7 | the compiled checker reports an unreachable `typecase` tuple clause at a span that ends outside the program, at the selector's type (`compiler_tests/XXX5r.test`) |
| 1373 | N (skeptic) | 7 | the compiled checker keeps a numeral's own type in an untyped join beside a value of an unrelated type, so as a `typecase` selector its `ZZ32` clause is refused as unreachable (`compiler_tests/XXXTypecaseSelectorNumeralBesideValue.test`) |
| 1374 | N (skeptic) | 7 | against the one library the compiled checker refuses a folded quotient at a float type as a call's argument, or with an operand wider than its precision (`one_library_tests/XXXOneLibraryFoldedQuotientBeyondBinding.test`) |
| 1375 | B (skeptic) | 7 | against the one library the compiled checker refuses at `RR32` a constant that the fold makes negative with a radix point, `r: RR32 = 0.25 - 0.75` (`one_library_tests/XXXFoldedNegativeConstantAtRR32.test`) |
| 1376 | W (the gather, from W's run) | 7 | under walk a constant that the numeral fold makes and that rounds to an infinity at `RR64` is that infinity, with no error: `(1.5 TIMES 10^400) + d` and `e: RR64 = -1.5 TIMES 10^400` (reproducer `none`) |

Each of R-1366 to R-1375 was added with `ledger.py add` from its rung's `record.md`, in the section its record named (R-1370 beside R-751, in section 2), its placeholder (`NEW-S-1` to `NEW-S-6`, `NEW-N-1` to `NEW-N-3`, `NEW-B-1`, in that order) replaced by its number in the rung's REPORT.md and SKEPTIC.md before the rung's commit; no test or code file cited a placeholder. R-1376 is the gather's: R-980's notes held these two cases, which W's runs show unchanged under walk on the base and on W's code (W's REPORT.md, section 7: 'operand: Infinity', 'typed: -Infinity'), and W's record kept them in a new line of R-980; since N's and W's halves both land, R-980 closes, and the two cases, a gap of their own, got their own row. Each new row that stays open has its clause on phase 4's list "Beside the steps" in `PLAN.md` (below).

## Rows rewritten or noted

- R-307 (S): its whole new line from S's record; its notes' "a call that opens one is R-1173" no longer holds, and the `bool` dispatch case is added, the same refusal.
- R-1049 (S's skeptic, left for the gather): noted, its cause holds at a trait type too, `h(x: String): String` beside `h[\T extends Object\](x: T): T` ('h hh' under walk, refused by the checker).
- R-340 (N): its whole new line; three of its shapes compile and run, its reproducer the shape still failing, `compiler_tests/XXXTupleClauseSpreadRungG.test`.
- R-1318 (B): not small; its whole new line, the walk half, `tests/XXXTupleAssignNumeralsWalk.fss`, its compiled half landed.
- R-1274 (B): its whole new line; `tests/ArrayListQuick.fss:163-166`, the program's lines 167-169 respelled onto a `List[\Object\]` copy.
- R-1295 (B's conditional rewrite): not written. N's commit closes R-1295 by `one_library_tests/NumeralArrayLiteralMixedElement`, so B's line falls away, as B's record and its skeptic (B.skeptic.5) say.
- R-1317 (W): narrowed to its cell if.11, which waits for P-12.
- R-12 (W): its new form, the untyped literal now built at its elements' meet, the static arguments still unread.
- R-430 and R-1293 (W's skeptic, left for the gather): their whole new lines from W's record, which name the promoted tests in place of `XXXCoercionTupleOverloadRungC`, `XXXInferExpectedTypeRungK` and `XXXInferVarargsRungK`, so that `ledger.py landing-check` finds no `xxx-gone`.
- R-1316: noted with both halves before its close. R-980's rewrite in W's record was not written, its notes at their limit and the row closing; its close's note names both halves and R-1376.
- R-1323 is `FIXED`, and a closed row takes no note: W's record's note, that `tests/TypedTupleArrayLiteralWalk` gates its `RR64[2]` cell, is in F-368's rewrite instead.

## Rows closed

Each by its rung's commit on `main` and its test, which passed on the merged tree above (`c7ec795d3c`):

- S, `c27be39363`: R-1171, `one_library_tests/OneLibraryRunMatrixRead.test` (also `OneLibraryRunViewBelowMatrix`); R-1363, `OneLibraryRunWholeVectorAssign.test`; R-1335 and R-983, `OneLibraryRunClosureSizedCapture.test`; R-1333, `compiler_tests/GenericCoverCall.test`; R-1364, `one_library_tests/OneLibraryRunSeqOverStrings.test`; R-1173, `compiler_tests/NatOpenRun.test`, promoted from `XXXNatOpenRun` (also `OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`).
- N, `ea661910b2`: R-1151, `one_library_tests/NumeralArrayLiteralWiderElement.test`; R-1334, `OneLibraryNumeralArrayInTuple.test`; R-1328, `OneLibraryNegatedNumeralAtQQ.test`; R-963, `compiler_tests/NumeralTypecaseSelector.test`; R-1326, `one_library_tests/OneLibraryNumeralComprehension.test` (its compiled run dies at R-1352 for any element type); R-1295 and R-1327, `NumeralArrayLiteralMixedElement.test`; R-1324, `OneLibraryNumeralTypecaseLabel.test`; R-978 and R-1325, `OneLibraryNumeralMeetingRule.test`.
- B, `c156002034`: R-1330, `one_library_tests/TypecheckFoldsNumerals.test`; R-799, `tests/ListAddLeftForeignElementRefusedWalk.fss`; R-857, `tests/CharCodePointOutOfRangeWalk.fss` (also `compiler_tests/CharCodePointOutOfRangeCompiled`).
- W, `0bd4e6a5ba`: R-1025, `tests/ArrayLiteralAssigned.fss`; R-1322, `ArrayLiteralReturnDeclaredWalk.fss`; R-1320, `NumeralVarargsConvertsWalk.fss`; R-1319 and R-977, `NumeralMeetingRuleWalk.fss`; R-511, `InferVarargs.fss`; R-1249, `InferTupleMixedWidthsWalk.fss`; R-395, `CoercionTupleOverload.fss`; R-1211, `TupleOrderMixedWalk.fss` (its claim's `firstR` form gave the `ZZ64` pair on the base already); R-510, `InferExpectedTypeCall.fss`; R-1321, `NumeralListDisplayDeclaredWalk.fss`; R-49, `ArrayLiteralArgument.fss`; R-1296, `NumeralJoinNarrowestWalk.fss`.
- R-980 and R-1316, each by W's commit `0bd4e6a5ba`, the later of its two halves: R-980 by `tests/RadixNumeralInfinityRefusedWalk.fss`, with N's `compiler_tests/RadixNumeralInfinityRefused` in its note; R-1316 by `tests/FoldedQuotientAtRR64Walk.fss`, with N's `one_library_tests/OneLibraryFoldedQuotientAtRR64.test` in its note.

Not closed: R-1318 (its walk half), R-1317 (if.11), and R-1375, whose expected failures stay green on the merged tree. `ledger.py landing-check c065187c33cae16f2c150c4a1bbbe8db4a026d3a` printed 'c065187c3..HEAD: no finding'.

## FACTS entries

- S (`c27be39363`): F-456 added ("A compiled call that opens a value to its size instantiates the called function when the call runs ..."), S's hand-over with its skeptic's limits numbered; F-129, F-181, F-270, F-377, F-378, F-393, F-444, F-450, F-451, F-455 and F-376 rewritten, each sentence that S's record quoted as false, in its words. Where a sentence of the record's words stated a fix inside a limits list (F-444's generic cover, F-451's matrix read, F-376's trait parameters), the fix stands as a sentence of its own before the limits, and the limit that stays (a dispatch arm or a forwarder at a generic cover; an arm's own `bool` or `opr` parameter, R-307, R-1366, R-1367) stays in the list; F-376's title gains "or its trait's".
- N (`ea661910b2`): F-457 added ("The compiled checker converts a numeral at the expected type where it stands, and where none reaches meets ..."), N's hand-over with R-1373 and R-1374 as its limits; F-448 (its title now the expected type and the meeting rule), F-342, F-443, F-368, F-37 and F-373 rewritten in N's record's words.
- B (`c156002034`): F-458 added ("The compiled path desugars a tuple assignment before the checker in `AssignmentAndSubscriptDesugarer` ..."), B's hand-over with its skeptic's fix; F-448 (the negated numeral under `fortress typecheck`), F-251 (`addLeft` and `addRight` in `List`) and F-307 (`char`'s range) rewritten in B's record's words; F-426 widened to `CastError` beside `MatchFailure`, as B's record offered ("the gather may widen F-426's subject to the two, or leave it"), since no entry named `CastError`'s kind.
- W (`0bd4e6a5ba`): F-459 added ("Under walk a place's declared type reaches the expression that it types, and the values at one type parameter or in one untyped aggregate meet by one rule."), W's hand-over with its skeptic's limits; F-137, F-228, F-128, F-92, F-342 and F-368 rewritten in W's record's words.
- Step 7 (this record's commit): F-458 re-anchored, `interpreter/evaluator/Evaluator.java:121-181` (`forAssignment` at the base, which B's hand-over cites) to `:130-193`, after W's hunks `@@ -41,0 +42 @@`, `@@ -47,0 +49,8 @@` and `@@ -126 +135,3 @@`. Every other FACTS citation of a file that `git diff --name-only c065187c33 HEAD` prints was read against `git diff -U0 c065187c33 HEAD` on that file: the batch's new and rewritten entries cite the merged tree (F-251's `List.fsi:57-60` and `:88-89`, F-307's `simpleChar.java:70-74`, F-426's `FortressLibrary.fsi:1277`, F-448's `PhaseOrder.java:108-125`, F-458's `IntegerLiteralFoldingVisitor.java:151` and `AssignmentAndSubscriptDesugarer.scala:108-133`, `:151`, each read at its line); the others are above every hunk of their file or not changed by one (F-85's `FortressLibrary.fss:1153`, F-373's `:2007`, F-451's `:2809`; F-92's and F-403's citations at the team's commit `a874948ac`).

The record-landing workflow's list "After run 2" (`explorations/coordinator/CLIMB-BATCH-39.md`, "For the record-landing workflow") names F-129, F-181, F-270, F-377, F-450, F-378, F-451, F-393, F-444, F-455, F-376, F-443, F-448, F-342, F-368, F-137, F-228, F-128, F-92, F-251 and F-307: each was rewritten above from its rung's record.

## Each rung: the skeptic's fixes and rulings, and the gather's corrections

### Rung S, `rung-compiled-pair-read-run-size` (`c27be39363`)

- Skeptic's correction, no fix of the code: `8ef43e4e23`, four defects that no row held, measured on the base and on the head, each with its `XXX` run test and link test: R-1368, R-1369, R-1370 and R-1371; record.md's claim that R-1173's remaining forms were shown by no run, and its proposed FACTS words, corrected to name them.
- No contested ruling.
- The gather's corrections: `Specification/appendices/changes.tex:4950-4961`, R-1333's Effect, made false by R-1333's fix: a direct call of a plain declaration whose declaration above is generic names that one at the instance that the covered declaration's parameter types give it, each clause read against `coveredApiGenericCallTarget` and `plainForCover` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:2152-2183`, `:2232-2237`): the covered declaration plain, the one above generic without a varargs parameter; a dispatch method's arm, a covered generic declaration, a varargs or tuple parameter and a functional method still do not, "though no run shows one", as before. `changes.tex:1742-1746`, R-1173's limits after S's own sentence, numbered in the revision form as S's skeptic asked: R-1369, R-1371 and R-1370. R-1049's note (above).

### Rung N, `rung-checker-numeral-places` (`ea661910b2`)

- Skeptic's fixes: `ec72a130e1`, a division by a zero numeral at a declared float type bound an infinity (`foldedQuotientAt`; `one_library_tests/OneLibraryDivisionByZeroAtFloatRefused`); `1865a4c1fc`, a numeral out of range in an `atomic` or `tryatomic` expression at a typed place was not refused (`outOfRangeAt`; `compiler_tests/NumeralJoinBeyondRange`'s `viaAtomic`). Corrections: `9b3313e1dd` (a doc comment moved back); `4f2e8f58eb` (R-1373 and R-1374 with their tests, the reports' citations moved to their members' lines, `tests/typecaseTest.fss` losing one refusal, not two, and F-37's and F-373's sentences in the FACTS hand-over).
- No contested ruling.
- The gather's correction: `changes.tex:5707-5709`, the clause on row 963 dropped, as N's REPORT.md proposed: a numeral at a `typecase`'s selector takes its default (`compiler_tests/NumeralTypecaseSelector`).
- Left for the gather and not done: the three sentences of `.claude/skills/fortress-repo/references/compiler.md` that N makes false, a skill text, for the skill writer ("Left for the coordinator", below).

### Rung B, `rung-shared-numerals-library` (`c156002034`)

- Skeptic's fix: `765edac16b`, `readsNoVariable` took any operator on literals, so an operator that the fold leaves ran in the assignment phase after earlier elements were assigned; it now takes an operator only where the fold makes it one constant (`IntegerLiteralFoldingVisitor.isConstant`, `ProjectFortress/src/com/sun/fortress/compiler/desugarer/IntegerLiteralFoldingVisitor.java:151`), its test `compiler_tests/TupleAssignRightSideFirstCompiled`. Corrections: `9c1c0b0b53` (`CastErrorUncheckedWalk.fss:1` cites its sections); `37b693df61` (the record's words on the direct elements, and R-1375 with its test).
- No contested ruling. No `leftForGather` item.
- The gather: R-1295's conditional rewrite not written (N closes the row).

### Rung W, `rung-walk-numeral-places` (`0bd4e6a5ba`)

- Skeptic's fix: `979a061f8c`, a field assigned inside its object got no expected type (`LHSEvaluator.assignedType`, `Evaluator.forAssignment`). Corrections: `6cf04bd91b` and `269000bce6`, seven expected failures for the siblings of the expected type and the folded quotient that the rung's mechanism does not reach; `ac4c4032ce` (a comment's dead name); `5f17212251` (`InferTupleMixedWidthsWalk.fss:9`'s ill-typed helper respelled); `adfdf7ec48` (the record's overstatements, R-430's and R-1293's new lines, REPORT.md's words for `inference.tex`); `7f4a8c7fc8` (the tuple's and the array literal's element in the record's limits); `b088721443` (a count in REPORT.md).
- No contested ruling.
- The gather's corrections: `changes.tex:5658-5661`, a numeral passed through a tuple or a varargs parameter now converts, element by element (`Coercions.TupleCoercion`; `NonPrimitive.buildEnvFromParams`), in W's REPORT.md's words; `Specification/basic/inference.tex:507-516`, the static parameter that only the expected type would fix, in W's REPORT.md's words as its skeptic corrected them, with the tuple's and the array literal's element added to the places where it takes its bound, which the skeptic's later correction (`269000bce6`, `7f4a8c7fc8`) measured and REPORT.md's words did not yet name (`tests/XXXExpectedTypeTupleElementWalk.fss`, `XXXExpectedTypeArrayElementWalk.fss`). `inference.tex:497-500` stays true, as W says, though it cites row 510 beside rows 20 and 717.
- Left for the gather and done: R-430's and R-1293's rewrites. Not done: the six skill sentences that W makes false ("Left for the coordinator", below).

### Text mismatches

None. S edits Appendix I at its own lines and the gather's corrections state what the landed code does; no rung's code disagrees with another rung's text. `Specification/basic/expressions/aggregate.tex:132`, "the union type of the types of the element expressions", which W's fork W1 departs from, names no implementation; W's REPORT.md, section 6, lists it for run 4's rung A with the checker's fork N1 ("Left for the coordinator", below).

## Files written from the journal

None. Each branch carried its REPORT.md, record.md and SKEPTIC.md, and no rung had a repair round or a judge, so no file was composed. No rung has a decision record. Each `record.md` was folded and not landed.

`filesMissing`: none.

## Not landed

None: every rung of this batch was approved and landed.

## Handover lines

- Rung S: Rung S of climb batch 39b landed R-1171, R-1363, R-1335 with R-983, R-1333, R-1364 and R-1173 on the compiled path: the matrices' pair read, the whole-vector assignment, a closure's sized capture, an api declaration a generic one covers, a dispatch arm at its trait's static parameters, and a size made at run time all run; the ladder's 29 programs of these walls now run to their end with walk's output (S's REPORT.md, "The ladder"), and fifteen programs of the interpreter's suite join the gate's compiled list; filed R-1366 (the checker's crash on an `opr` static parameter) and R-1367 (walk's dispatch passing over a `bool` or `opr` generic arm). Rung S's skeptic filed R-1368 to R-1371, each with its `XXX` test in `one_library_tests/`.
- Rung N: Rung N landed the checker's numerals at their places on `wip/rung-checker-numeral-places`: a numeral converts at the expected type where it stands, every construct hands its expected type to its results, and one meeting rule serves joins, untyped array literals and a type parameter's arguments; ten rows close, R-980's and R-1316's checker halves are done, three of R-340's shapes compile and run; the count and the distance stay at 0.
- Rung B: Climb batch 39b, rung B (the numerals' shared phases and the library's three) on `wip/rung-shared-numerals-library`: R-1330 fixed (the fold in `typecheck` and `desugar`, `one_library_tests/TypecheckFoldsNumerals`), R-1318's compiled half fixed in `AssignmentAndSubscriptDesugarer` (the live desugarer; `PreDisambiguationDesugaringVisitor`'s runs on neither path) with its walk half left in R-1318's rewritten row and `tests/XXXTupleAssignNumeralsWalk`, R-799 (`AnyList` keeps only `||`; the team's `ArrayListQuick.fss:167-168` respelled), `CastError` unchecked (item 278), R-857 (`char` raises `IntegerOverflow` outside 0 to 1114111 on both paths); the count 0 and the distance 0 on the final tree, equal to climb batch 39's gate; `ant testQuick` red only on the team's `XXX6at.test`, whose two pinned messages the direct numerals changed and the rung respelled; rows 1330, 799 and 857 to close, 1318 and 1274 rewritten (1295 closed by rung N instead); `tests/CastErrorUncheckedWalk.fss` joins the compiled suite list.
- Rung W: Rung W of climb batch 39b landed walk's numerals at their places on wip/rung-walk-numeral-places (18 commits of code and tests, c065187c33 to 513eb1c80e): the declared type passed down the evaluator to calls and array literals, one meeting rule for a type parameter's values and an untyped literal's elements, a varargs numeral converted from its value, a tuple converted at an overloaded call, a join of numerals alone at their narrowest default, and walk's halves of R-980 and R-1316; R-1317 narrows to if.11, which waits for P-12; `ant testSystem` passed, 965 tests. The skeptic's fix (979a061f8c) gives a field assigned inside its object the same expected type, and seven expected failures (6cf04bd91b, 269000bce6) hold the siblings left: a branch of an `if`, a tuple's and an array literal's element, a supertype, a field's setter, a folded quotient at a parameter and a join of a numeral with a folded quotient; `ant testSystem` passed at ac4c4032ce, 970 tests.

## Points to report

Every point below is reversible and holds no push (`holdsPush` false, `cannotBeUndone` false for each, by its rung's list). Lines are on the merged tree unless a commit is named.

### Rung S

- Each row's fix as made: R-1171, `CodeGen.tupleElementsMethods` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1421`, called at `:1130` and `:6644`); R-1363, `narrowsReturnType` (`:1394`, used at `:1378`); R-1335 and R-983, `ProjectFortress/src/com/sun/fortress/compiler/codegen/FreeVariables.java:106-127`; R-1333, `coveredApiGenericCallTarget` (`CodeGen.java:2152`, used at `:2111`); R-1364, `armStaticParameters` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2117`, used at `:2109`); R-1173, `openedSizeCall` (`CodeGen.java:9279`, from `emitFnApp` at `:9548`), `rttiOfStaticArg` (`:9432`), `supertypeNamingNoOpenedSize` (`:9489`), and `MethodInstantiater.RTTI_METHOD` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java:64`, `:248-251`).
- Each test failing on the base and passing after: S's REPORT.md, "The tests: failing on the base, passing after"; promoted `compiler_tests/XXXNatOpenRun` to `NatOpenRun` (`NatOpenRunLink.test` retargeted).
- The ladder: the 29 programs whose first wall was R-1171 (19) or R-1173 (10) on run 1's landing each print 'walk=0 compile=0 run=0 same=yes stage=passes' on S's `ac5c0f3140` (S's REPORT.md, "The ladder"; before, `explorations/compile-ladder/plan-39/probes/ladder-after-run-1.md`, section 2).
- R-1364's probe at a `bool` and an `opr` static parameter: the checker refuses the `bool` arm (R-307), crashes on the `opr` one (R-1366, `ProjectFortress/compiler_tests/XXXOprArmDispatch.test`), and walk runs the plain declaration (R-1367, `ProjectFortress/tests/XXXGenericArmBoolOprWalk.fss`); S's REPORT.md, "R-1364's probe at a `bool` and an `opr` static parameter".
- Sentences of the specification made false: `Specification/appendices/changes.tex:1738-1741`, S's own (`4fc625221f` on the branch), and `:4950-4961`, corrected by the gather (above).
- Open rows that cite a file edited stay (P-180; fork X3): S's REPORT.md, "Open rows of the files edited (P-180, fork X3)" (`CodeGen.java`, 45 rows; `OverloadSet.java`, R-1353 and the planner's list; `MethodInstantiater.java`, R-962, R-408, R-446).
- Files edited (STAGE_BLIND): `CodeGen.java`, `FreeVariables.java`, `OverloadSet.java`, `MethodInstantiater.java`, `Specification/appendices/changes.tex`; tests in `compiler_tests/`, `one_library_tests/` and `tests/`; `explorations/compile-ladder/gate/suite-compiled.tsv` by the worker brief's item 10. None beyond the section's list.
- S.reserved.1 (below).

### Rung N

- Each row's fix as made: N's REPORT.md, "What changed and why" and "Points to report": `numeralAt` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala:1010`), `numeralMeeting`, `resultLeaves`, `joinInto` and `preDefault` (`impls/Functionals.scala:1495`, `:1586`, `:1616`, `:1750`), `NumeralConversion.signedConstant`, `exactFloat`, `outOfRangeAt` and `infiniteDefaults` (`scala_src/typechecker/CoercionOracle.scala:621`, `:631`, `:698-707`, `:754`), `foldedQuotientAt` (`scala_src/typechecker/STypeChecker.scala:579`), and one call at `impls/Decls.scala:88`; the skeptic's fixes in `foldedQuotientAt` and `outOfRangeAt`.
- Each expected failure promoted: `one_library_tests/XXXNumeralArrayLiteralWiderElement` to `NumeralArrayLiteralWiderElement`, `XXXNumeralArrayLiteralMixedElement` to `NumeralArrayLiteralMixedElement`; `compiler_tests/XXXNumeralTypecaseSelector` to `NumeralTypecaseSelector`, `XXXTypecaseBodyCoerceRungG`, `XXXTryCompareCoerceRungE` and `XXXLabelNumeralValueCompiled` to their plain names; the team's `XXXPatternMatchingc.test` to `PatternMatchingc.test`.
- Lines of a test whose pinned message changed: the team's `ProjectFortress/compiler_tests/XXX5r.test:14,16`, the span's end from 'Compiler internal generated.:0:0' to '…/LibraryBuiltin/CompilerBuiltin.fsi:210:16' (R-1372); `PatternMatchingc.test:12-13`, the team's `compile_err_equals` of two unreachable messages to `typecheck` with `typecheck_out_equals=` (N.reserved.1); `compiler_tests/XXXNumeralJoinBeyondRange.test:3` gains lines 29, 33 and 36.
- The two stages: count `#total 0`, equal to `climb-batch-39/gate/checker-count.txt`, distance 'DISTANCE SAME   0' on `59d9b7f1e2`; the count stage 79.1 s on the base and 90.8 s on the change at a higher load (worker), 'real 1m25.144s' and 'real 1m30.172s' (skeptic), tables equal; the gate's tables are the record of the skeptic's later code.
- Sentence of the specification made false: `changes.tex:5696-5699` at the base, corrected by the gather (above).
- Rows not small: R-1316's checker half converts only at a checked binding (R-1374); the meeting rule's fallback (R-1373).
- Open rows that cite a file edited stay (P-180; fork X3): N's REPORT.md, "Points to report", its last item; R-340 narrowed.
- A file edited beyond those named: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Decls.scala:88`.
- N.reserved.1 to N.reserved.3 (below).

### Rung B

- Each row's fix as made: `PhaseOrder.typecheckPhaseOrder` and `desugarPhaseOrder` (`ProjectFortress/src/com/sun/fortress/compiler/phases/PhaseOrder.java:108-125`, R-1330); `AssignmentAndSubscriptDesugarer.desugarAssignment` and `readsNoVariable` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/AssignmentAndSubscriptDesugarer.scala:108-155`), with the skeptic's `IntegerLiteralFoldingVisitor.isConstant` (`IntegerLiteralFoldingVisitor.java:151`), R-1318's compiled half; `AnyList` (`Library/List.fsi:57-60`, `Library/List.fss:86-89`, R-799); `CastError` (`Library/FortressLibrary.fsi:1277`, `Library/FortressLibrary.fss:2064`, item 278); `char` (`ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleChar.java:70-74`, R-857).
- Each test failing on the base and passing after: B's REPORT.md, sections 1 to 5, and SKEPTIC.md; no `XXX` test promoted; `XXXTupleAssignNumeralsWalk` and `XXXFoldedNegativeConstantAtRR32` added.
- A row not small: R-1318; its section's site, `PreDisambiguationDesugaringVisitor`, runs on neither path (`ProjectFortress/src/com/sun/fortress/Shell.java:379`, `:392`; `compiler/PreTypeCheckDesugarer.java:111`); its walk half stays (R-1318's new line).
- Lines of tests whose asserted value or pinned message changed, and team lines respelled: `ProjectFortress/tests/AnyListElementTypeWalk.fss:14-23` (the `d`, `e` and `q` cases); `CharCodePointOutOfRangeWalk.fss` (whole); the team's `ProjectFortress/compiler_tests/XXX6at.test:29-32` (B.reserved.1); the team's `ProjectFortress/tests/ArrayListQuick.fss:167-169` (B.reserved.2); `CastErrorUncheckedWalk.fss:1` (a comment).
- The two stages on B's final code (`9536fce37f`): count 0 with an empty diff against climb batch 39's gate, distance 'DISTANCE SAME   0'; the skeptic's fix is a later code state, whose tables the gate gives.
- Sentences of the specification made false: none (`grep -rn '~1318\b\|~1330\b\|~799\b\|~857\b' Specification --include=*.tex` prints nothing; the `CastError` sentences of `Specification/appendices/changes.tex:845-861` and `:894` describe the Draft).
- Open rows that cite a file edited stay: B's REPORT.md, section 10, item 7, and SKEPTIC.md, check 8 (R-956 for `IntegerLiteralFoldingVisitor.java`).
- Files edited beyond those named: `AssignmentAndSubscriptDesugarer.scala` in place of `PreDisambiguationDesugaringVisitor.java`; the skeptic's `IntegerLiteralFoldingVisitor.java`; the team's `ArrayListQuick.fss` and `XXX6at.test`; `explorations/compile-ladder/gate/suite-compiled.tsv:33`.
- B.reserved.1 and B.reserved.2 (below).

### Rung W

- Each row's fix as made: W's REPORT.md, section 1's table (`interpreter/evaluator/Evaluator.java`, `evalAt`, `expecting`, `numeralJoin`; `EvaluatorBase.java`, `expectResult`, `inferAtExpected`, `addLone`; `values/Numerals.java`, `meet`, `forInference`, `pasteDefault`, `atJoin`, `atDefault`, `quotientAt`; `values/Coercions.java`, `coerce`, `TupleCoercion`; `LazilyEvaluatedCell`, `BuildEnvironments`, `BuildLetEnvironments`, `FunctionClosure`, `MethodClosure`, `NonPrimitive`, `OverloadedFunction`, `DottedMethodApplication`, `GenericFunctionOrConstructor`), and the skeptic's fix in `Evaluator.forAssignment` and `LHSEvaluator.assignedType`.
- Each expected failure promoted: `tests/XXXArrayLiteralAssigned` to `ArrayLiteralAssigned`, `XXXArrayLiteralArgRungC` to `ArrayLiteralArgument`, `XXXInferExpectedTypeRungK` to `InferExpectedTypeCall`, `XXXExpectedTypeFixRungT` to `ExpectedTypeFixMethodField`, `XXXInferVarargsRungK` to `InferVarargs`, `XXXCoercionTupleOverloadRungC` to `CoercionTupleOverload`, and `TupleOrderMixedRefused` to `TupleOrderMixedWalk` (W.reserved.1).
- Rows not small: R-510's mechanism reaches no call through an `if` branch, a supertype, a field's setter, or a tuple's or array literal's element, and R-1316's walk half no parameter: seven expected failures (`ProjectFortress/tests/XXXExpectedTypeThroughIfWalk.fss`, `XXXExpectedTypeSupertypeWalk.fss`, `XXXExpectedTypeFieldSetterWalk.fss`, `XXXExpectedTypeTupleElementWalk.fss`, `XXXExpectedTypeArrayElementWalk.fss`, `XXXFoldedQuotientAtParameterWalk.fss`, `XXXNumeralJoinQuotientWalk.fss`).
- Lines of tests whose asserted value changed: `ProjectFortress/tests/TupleOrderMixedWalk.fss:6-7` (W.reserved.1); `AnyListElementTypeWalk.fss:27-31`, respelled over typed values with the same asserted value; the skeptic's `InferTupleMixedWidthsWalk.fss:9` (no assertion reaches it) and `ExpectedTypeFixMethodField.fss` (its comment widened, one assertion added).
- R-1317's cells: case.2, tc.2, lbl.3, if.7 and lst.9 give the rule's answers; if.11 waits for P-12 (W's REPORT.md, section 5; R-1317's new line).
- Sentences of the specification made false: `changes.tex:5646-5649` at the base and `basic/inference.tex:507-509`, corrected by the gather (above); `aggregate.tex:132`, departed from by fork W1, left for run 4's rung A.
- Open rows that cite a file edited stay (P-180; fork X3): W's REPORT.md, section 12; R-12 changed form, R-430 and R-1293 repointed.
- Files edited beyond those named: `interpreter/env/LazilyEvaluatedCell.java` (outside the stage-blind path list; walk's only), `BuildEnvironments.java`, `BuildLetEnvironments.java`, `values/DottedMethodApplication.java`, `values/GenericFunctionOrConstructor.java`, and `tests/AnyListElementTypeWalk.fss`.
- A deviation: varargs and tuple elements with no narrowest type keep their join, not the bound of `Specification/basic/inference.tex:86-93` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java:770`), settled by P-12 (W.worker.2, below).

### The reserved points filed

Each changes what a program does or accepts and lands with its default, as landed, by the coordinator's rule for a reversible reserved point. None is consequential: no model line changes in any rung, and none touches microGPT or its helper files.

- S.reserved.1: fifteen programs of the interpreter's suite that died compiled under the one library on the base now run, and join the gate's compiled list (`explorations/compile-ladder/gate/suite-compiled.tsv:19-21`, `:28`, `:84-85`, `:130`, `:151`, `:186`, `:261`, `:268`, `:273`, `:299`, `:315`, `:324`); `tests/NatOpenWalk.fss`, compiled on the base, 'NumberFormatException: For input string: "n#4"', exit 1, and on the rung, exit 0 (S's SKEPTIC.md, "My programs and what they printed"). Default: as landed.
- N.reserved.1: the compiled checker now accepts the team's `compiler_tests/Compiled7.PatternMatching.c.fss`, whose two clauses it refused as unreachable ('The typecase clause, Pattern at ...:30.10, is unreachable.'); its test `ProjectFortress/compiler_tests/PatternMatchingc.test:12-13`. Default: as landed.
- N.reserved.2: of the interpreter's suite, the checker no longer refuses `ProjectFortress/tests/typecaseTest.fss:45`'s clause of `typecase 5 of` (8 errors to 7) and `ProjectFortress/tests/newlineTest.fss:19`'s first (2 to 1), the numeral selectors now at their default. Default: as landed.
- N.reserved.3: a declaration of the library that a numeral now reaches at another type: `Library/List.fsi:112`, `opr <|[\E\] xs: E... |>`, which for `<| k64, 1 |>` with `k64: ZZ64` the checker now instantiates at `ZZ64`, where the base gave `OR(ZZ64,NaturalNumeral[\1,10,1\])` (N's skeptic's `SkMeetT`). Default: as landed.
- W.reserved.1: `ProjectFortress/tests/TupleOrderMixedWalk.fss:6`, `(1,2) < (1,2.5)` is `true` under walk, where the base refused it at load, 'Failed to find any matching overload' (the team-era expectation of `TupleOrderMixedRefused`, review-queue item 527's answer). Default: as landed.
- B.reserved.1: the team's `ProjectFortress/compiler_tests/XXX6at.test:29-32`: the checker's messages at the tuple assignment's direct numerals now name their numeral types, so the test was red under `testQuick` until its two pinned lines were respelled ('Saw expected failure' on the merged tree). Default: as landed.
- B.reserved.2: the team's `ProjectFortress/tests/ArrayListQuick.fss:167-169`: `testLens.addLeft("Hello")` added a `String` to a `List[\ZZ32\]` through `AnyList`'s `addLeft(e:Any)`, which walk now refuses; respelled onto a `List[\Object\]` copy. No other such call in the library or the demos, by reading (`Library/Generator2.fss:500` calls `List`'s own). Default: as landed.
- Added by the review: rung B's `ProjectFortress/tests/AnyListElementTypeWalk.fss:14-17` and `:22`, the `d`, `e` and `q` cases, called `addLeft` and `addRight` on an `AnyList` with a foreign element (`a.addLeft("y")`, `a.addRight(2.5)`), the second kind of B's reserved points; respelled to add an element of the list's type, the refusal of the earlier form asserted by `tests/ListAddLeftForeignElementRefusedWalk.fss`. Default: as landed.
- Added by the review: rung W's `ProjectFortress/tests/AnyListElementTypeWalk.fss:27-29`, a program of the system suite whose asserted value changes: `<| (if x = 0 then 1 else 2.5 end) | x <- 0#2 |>` is now a list of `RR64`, the join of numerals alone at their narrowest default (`Evaluator.forIf`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:600-601`), where the test asserted a list of `Number`; respelled over a `ZZ32` and an `RR64` variable, the same value asserted. Default: as landed.

## Items for the curator, and where each is in `PLAN.md`

Every one of the 32 items is a settled fix or a question of form: none is a fork or an ask, so none is filed under "Pavol's answers, in the order they are needed" or "Off the path, parked". Each was read against its ledger row, POSITIONS and the text before it was routed. Each settled fix that owes work has a clause on phase 4's list "Beside the steps" (the list for the batch after, as "Where we stand", "Next" names it), on the line of its area, or, for the two that wait for P-12, on the Q-walk line of "After the switch-over".

| Id | Kind | Settled by, or section | Where |
|---|---|---|---|
| S.worker.1, S.skeptic.5 | settled fix | `Specification/basic/overloading.tex`, "Overloading Resolution" (the overloading is valid; walk loads it) | "The checker:" line, "R-1366, the compiled checker's crash" |
| S.worker.2, S.skeptic.6 | settled fix | `Specification/basic/overloading.tex`, "Overloading Resolution" | "Walk:" line, "R-1367, walk running the plain declaration" |
| S.worker.3, S.skeptic.7 | settled fix | plain sense: each call asks the class loader again, and `OverloadSet`'s generic arm keeps a static table (`OverloadSet.java:1823-1859`); a cost to measure first | "The code generator:" line, "a table for the run-time instance of each call that opens a size" |
| S.skeptic.1 | settled fix | `Specification/basic/trait-parameters.tex:124-133` and fork S1 (`coordinator/CLIMB-BATCH-39.md:808-833`) | "The code generator:" line, "R-1369, a value that a call opening a size returns" |
| S.skeptic.2 | settled fix | `trait-parameters.tex:124-133` | "The code generator:" line, "R-1371, `array[\(ZZ32,String)\](m)`" |
| S.skeptic.3 | settled fix | `Specification/basic/expressions/method-invocation.tex`, "Dotted Method Invocations" | "The code generator:" line, "R-1368, a call at a pair's elements" |
| S.skeptic.4 | settled fix | `trait-parameters.tex:124-133` (the same call bound first compiles) | "The checker:" line, "R-1370, a call that opens a value to its size refused as a juxtaposition operand" |
| N.skeptic.1 | settled fix | P-173 | "The checker:" line, "R-1373, the meeting rule that leaves a numeral's own type" |
| N.skeptic.2 | settled fix | `Specification/basic/expressions/literals.tex:219-221`, `:334-335` | "The checker:" line, "R-1374, a folded quotient at a float type refused" |
| N.skeptic.3 | settled fix | plain sense: a span lies inside the program it reports on | "The checker:" line, "R-1372, an unreachable `typecase` clause reported at a span" |
| W.worker.1, W.skeptic.1 | settled fix | P-12 | Q-walk line, "R-1317's if.11" |
| W.worker.2, W.skeptic.2 | settled fix | P-12 | Q-walk line, "varargs and tuple-element values with no narrowest type" |
| W.worker.3, W.skeptic.3 | settled fix | `Specification-1.0-frozen/basic/expressions/aggregate.tex:27` | "Walk:" line, "R-12, an array literal's written static arguments" |
| W.worker.4 | settled fix | `Specification/basic/inference.tex:130-160` | already in `PLAN.md`: phase 5's line "The compiled dispatcher receives the call's static return type" (`PLAN.md:131`), which names R-706, the row that holds it (W's REPORT.md, section 10; `tests/XXXGenericInstanceReturnOnlyWalk.fss`); not written again |
| W.worker.5, W.skeptic.6 | settled fix | `Specification/basic/expressions/literals.tex`, "Literals" | "Walk:" line, "R-1376, a constant that the numeral fold makes" |
| W.skeptic.4 | settled fix | `Specification/basic/inference.tex:130-133`, `:183-189`, `Specification/basic/objects.tex:289` and P-173 | "Walk:" line, "walk's expected type, which reaches a call at the tail" |
| W.skeptic.5 | settled fix | P-173 and `Specification/basic/inference.tex:368-378` | "Walk:" line, "a folded quotient at a parameter of `RR64`" |
| B.worker.1, B.skeptic.1 | settled fix | P-173 | "Walk:" line, "R-1318's walk half" |
| B.skeptic.2 | settled fix | P-173 | "The checker:" line, "R-1375, a constant that the numeral fold makes negative" |
| B.worker.2, B.skeptic.3 | form | left for the coordinator | below: `XXXTupleAssignNumeralsWalk` stays an expected failure on the merged tree, so it is not promoted and R-1318 stays open |
| B.worker.3, B.skeptic.5 | form | left for the coordinator | below: R-1295 closed by N; B's conditional rewrite of it not written |
| B.skeptic.4 | form | left for the coordinator | below: `XXXFoldedNegativeConstantAtRR32` stays an expected failure on the merged tree, so R-1375 stays open |

### The gather's own points

None. No text mismatch arose (above), and no item of the gather's met the test of "Points to report" as a fork or an ask. R-1376, which the gather filed from W's run, is a settled fix and has its clause on the walk line.

### Not put into `PLAN.md`

None unrouted. W.worker.4 is not written again, since `PLAN.md:131` holds R-706.

## Left for the coordinator

- The steps that `explorations/coordinator/CLIMB-BATCH-39.md`, "After the landing", leaves after this run: the ladder run again on the landed build (`explorations/compile-ladder/plan-38/probes/ladder.sh`), its count and walls reported to the curator, S's 29 programs having passed on S's `ac5c0f3140` (S's REPORT.md, "The ladder") and the 46 others of the note not run; `PLAN.md`'s phase 4 line for run 2 and "Next" (`PLAN.md:12`, `:46-48`, `:51`), and step 2's walls cut to what the batch leaves; the review queue, consequential forks only; the post-batch review of run 2.
- The form items: B.worker.2 and B.skeptic.3 (`tests/XXXTupleAssignNumeralsWalk.fss` would turn red if W's evaluator converted a tuple assignment: it does not, 'OK Saw expected exception' on the merged tree, so R-1318 stays open with its walk half on the walk line); B.worker.3 and B.skeptic.5 (R-1295 closed by N's commit, so B's record's conditional line for it was not written); B.skeptic.4 (`one_library_tests/XXXFoldedNegativeConstantAtRR32` would turn red if N's checker converted the folded negative constant: it does not, 'Saw expected failure', so R-1375 stays open on the checker line).
- The probe owed by climb batch 39's review on the code generator's line of "Beside the steps" (`PLAN.md:98`, "a probe of `namesStaticParameter` ... a compiled dispatcher with a plain principal member beside a generic arm whose return type names the arm's own `bool` or `opr` static parameter"): rung S ran it (S's REPORT.md, "R-1364's probe at a `bool` and an `opr` static parameter"), and no run reaches such an arm on either path (R-307, R-1366, R-1367); the clause can go at the landing's pass.
- The skill's sentences that the batch makes false, for the skill writer, which the batch does not edit (`.claude/` is not the gather's): from N's skeptic, `.claude/skills/fortress-repo/references/compiler.md`, "Traps of the compiled path": a numeral as a `typecase`'s selector keeps its own type (R-963; now its default, `compiler_tests/NumeralTypecaseSelector`), a `label` block that ends in a numeral where an exit gives it a `ZZ32` stops the code generator (R-340; now `compiler_tests/LabelNumeralValueCompiled`), and a radix-point numeral at a place that fixes no type that rounds to an infinity gives `Infinity` on the compiled path (R-980; now refused, `compiler_tests/RadixNumeralInfinityRefused`); from W's skeptic, `references/interpreter.md:14` ("Walk fixes no static argument by an expected type", now true only at an argument, R-705), `interpreter.md:43` (R-980's numeral now refused under walk), `interpreter.md:45` ("Walk does not promote the elements of a tuple or varargs: it takes their join", now only where no type is narrowest), `interpreter.md:49` (R-1025: an assigned literal is now built), `compiler.md:153` ("as under walk (ledger R-980)", false for walk) and `library.md:29` ("it refuses numbers of two run-time types at one position, as (1,2) < (1,2.5)", false for numerals). `coordinator/CLIMB-BATCH-39.md`, "For the skill writer", names the same passages for run 2, and S's R-1173 bullet of `compiler.md`, "The checker's gaps".
- `Specification/basic/expressions/aggregate.tex:132`, "where \VAR{T} is the union type of the types of the element expressions", which W's fork W1 departs from under walk (`ProjectFortress/tests/ArrayLiteralUntypedWalk.fss`): W's REPORT.md, section 6, lists it for run 4's rung A, to read with the checker's fork N1.
- Defects that a landed rung's REPORT.md or SKEPTIC.md gives as read in the code with no run that shows it, each with the probe owed:
  - S: R-1173's forms not taken, an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, and at a varargs parameter, which keep the old naming and by reading die at load (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:9279`, `openedSizeCall`, and its `sizesAndTypesOnly`, `namesOpenedSize`). Probe owed: against the one library, a generic function called at `reflect(n)` whose parameter type writes the opened size inside a type argument, one beside a `bool` static argument, one at a size expression `k+1`, and one at a varargs parameter, each compiled and run with the verifier on.
  - S: R-1333's dispatch method's arm or forwarder at a generic cover, which still reads `apiDeclarationAbove`'s plain answer (`CodeGen.java:2214`, used at `:9638` and `:9672`). Probe owed: a component that exports `f(x: ZZ32)` and `f(x: String)` and declares `f[\T\](x: T)` covering the first, called through an overloaded call that dispatches to the covered arm, compiled and run.
  - S: a trait that lists a type at a `where`-clause variable gets no cast of `self` (`CodeGen.castToTypeBelow`'s early return at `opensSizes`), F-377's limit "(read in the code; no run shows one)". Probe owed: a program whose trait at `comprises { N[\n\] } where [\nat n\]` passes `self` where a listed type is expected, compiled and run.
- No new row of the batch lacks a home: R-1366 to R-1376, each on a line of "Beside the steps".
- judge-gate.3 of the gate judge (`JUDGE-gate.md`, "Left open"), form: a judge's ruling that a program leaves the compiled list has no path into the gate's command, whose declared leavers come from the rungs' manifests alone (`explorations/coordinator/climb-batch-workflow.js:2343`, `:1274-1275`); the review judge's land ruling named the landing as the delisting's owner (`JUDGE-review.md`, instruction 1 and "Left open"), and the gate, already run at `aa2e278ecd` and red, escalated the same finding, so one finding took two judges. The script could take a judge's ruled leavers into `expectedMoves`, or a land ruling that delists a program could count as a repair of the list; until then the list's edit in the repair's commit carries it (`explorations/coordinator/tools/suite-compiled/README.md:14`).

## PLAN.md and review-queue.md lines that name a closed row

The command of step 7, after `c7ec795d3c`, printed 22 lines. None is changed here; each is for the coordinator's pass at the landing.

- `explorations/coordinator/PLAN.md:12` (R-1171, R-1173): "Where we stand", "Next": climb batch 39b as the next run, "rung S, the target's last rung with R-1171 and R-1173", and the steps due before its launch.
- `explorations/coordinator/PLAN.md:46` (R-1171): step 2's wall "Ranks 2 and 3: R-1171, the read `w[i,j]` on an object below `Matrix`, where the library's matrices, which now load, die; run 2's rung S takes it."
- `explorations/coordinator/PLAN.md:47` (R-1173): step 2's wall "R-1173, a size that `reflect` makes at run time, which dies at load, as in the one library's `array[\E\](n)`".
- `explorations/coordinator/PLAN.md:48` (R-1173): probe A's two walls, D2 (now R-1363) and wall 5 (now R-1364), "Each becomes a row once it reproduces on the landed build. ... wall 5 in `OverloadSet.java` after R-1173"; all three rows are closed.
- `explorations/coordinator/PLAN.md:58` (R-1173): step 3, "R-1173, a size made at run time by `reflect`, moved into step 2 at his go".
- `explorations/coordinator/PLAN.md:80` (R-395, R-511, R-1211, R-1249): Q-walk, "the devices for R-395, R-511, R-1211 and R-1249 and `asif`, unless a walk rung takes them sooner"; W's rung took the four; the line also holds the gather's clause for R-1317's if.11 and the varargs join.
- `explorations/coordinator/PLAN.md:86` (R-49, R-511, R-978, R-1151, R-1295, R-1296): "Into climb batch 39, beside its target", "Numerals at their places, three rungs", with the checker's (R-1151, R-1295, R-978) and walk's (R-49, R-511, R-1296) rows that N, W and B landed.
- `explorations/coordinator/PLAN.md:87` (R-1151, R-1334): "R-1334, beside R-1151, its kin: against the one library the checker refuses an array literal of numerals inside a tuple ...".
- `explorations/coordinator/PLAN.md:88` (R-980): "R-980, beside the numerals' lines: ... gives `Infinity` with no error on both paths; its repair refuses it, as at a typed place."
- `explorations/coordinator/PLAN.md:96` (R-1151, R-1295): the checker's line of "Beside the steps", "The checker's small rows: R-1295, a numerals' array literal with a value or a negated numeral, beside R-1151 and R-1245"; the line also holds the gather's clauses of this batch.
- `explorations/coordinator/PLAN.md:99` (R-1333): "R-1333, a compiled call of an api declaration that the export check's cover drops below a generic declaration: the call names the dropped declaration and dies, ..., so `CodeGen.apiDeclarationAbove` is to name the generic declaration".
- `explorations/coordinator/PLAN.md:210` (R-983): "Off the path, parked": "R-983: on the compiled path a task captures every variable in scope that is named as a static parameter ... No rung is named for it".
- `explorations/coordinator/PLAN.md:214` (R-1025): "Rows that climb batch 32 opened under walk": "R-1025, an array literal in a block at a declared array type".
- `explorations/coordinator/review-queue.md:319` (R-963): item 462, "Settled or stale. P-173 settles the numeral's type, its default, so R-963 is a repair, which climb batch 35's planner orders behind item 592's answer".
- `explorations/coordinator/review-queue.md:437` (R-799): item 188, "Fix for climb batch 39: R-799."
- `explorations/coordinator/review-queue.md:453` (R-857): item 339, "Settled 2026-12-08 by the triage: `char` raises `IntegerOverflow` there".
- `explorations/coordinator/review-queue.md:475` (R-980): item 502, "(R-980, CONTESTED)? Settled 2026-12-08 by the triage: refused, as at a typed place".
- `explorations/coordinator/review-queue.md:483` (R-1211): item 527, "Settled 2026-12-08 by the triage: `true`".
- `explorations/coordinator/review-queue.md:767` (R-1151): item 637, "R-1151 is the checker's gap; its fix, with the numerals audit's (`reviews/numeral-places-audit-2026-12-08.md`), goes to climb batch 39."
- `explorations/coordinator/review-queue.md:768` (R-1296): item 638, "The compiled join, `4.0`, is right; walk's `4` is its gap, R-1296".
- `explorations/coordinator/review-queue.md:866` (R-963): item 449, "R-963 and R-957 are for climb batch 30b's rung C".
- `explorations/coordinator/review-queue.md:967` (R-510): "Walk carrying the expected type into a generic call (R-510, R-21, R-364)", his word that walk is not touched until the switch-over gives it types; W's rung closed R-510.

## Revival changes, for the skill writer

### Rung S, `rung-compiled-pair-read-run-size`: the pair subscript and a whole-array assignment, a size made at run time, a closure's capture, a generic cover and an arm's cast

Revival change: none. Each fix makes the compiled path do what the specification already says and walk already does (the pair read, the whole-array assignment, a function expression's captures, the export rule's cover, overloading resolution's choice, and a `nat` parameter instantiated at the size of the value passed, `Specification/basic/trait-parameters.tex:124-133`); no rule of the language, no library declaration and no walk behaviour changes. The one sentence of Appendix I edited (`Specification/appendices/changes.tex:1738-1741`) is the revival's own text on the compiled path, not the team's.

### Rung N, `rung-checker-numeral-places`: the checker's numerals at their places

Revival change: none. The change builds on the compiled path the rule that the revised specification already states, a numeral converting where it stands (`Specification/basic/expressions/literals.tex`, "Literals"; P-173), which the checker had built for a list of shapes; where it departs from a team source, the Working Draft's numerals "not directly converted", that departure is P-173's own, already recorded for Appendix I.

### Rung B, `rung-shared-numerals-library`: the numerals' shared phases and the library's three

#### The change

- `CastError`. The team's library declared `object CastError extends CheckedException` (`Library/FortressLibrary.fsi:1022`, `.fss` beside it, at `a874948ac`), though the specification's `cast` throws it with no `throws` clause (`Specification/basic/expressions/casting.tex:20-36`) and a `throws` clause lists the checked exceptions (`Specification/basic/exceptions.tex:78-87`), and the team's later prelude declared its cast exception unchecked, `object CastException extends UncheckedException` (`Library/CompilerLibrary.fsi:103`). The tree now declares `object CastError extends UncheckedException` (`Library/FortressLibrary.fsi:1277`, `.fss:2064`), so `catch e UncheckedException` takes it (`tests/CastErrorUncheckedWalk.fss`, which also passes compiled under the one library).
- `char`. The team's walk answered a `Char` for any `ZZ32`, through the glue class `Char$Chr` (`Library/FortressLibrary.fss:4126` at `a874948ac`), and the team's api conceded "we don't presently deal gracefully with %Char%s outside the 16-bit plane" (`Library/FortressLibrary.fsi:2403-2405` at `a874948ac`); the team's later prelude raised `IntegerOverflow` outside `characterMinCodePoint` to `characterMaxCodePoint` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1018-1022`). The tree's `char` raises `IntegerOverflow` for a code point outside 0 to 1114111 on both paths (`nativeHelpers/simpleChar.java:70-74`; `tests/CharCodePointOutOfRangeWalk.fss`, `compiler_tests/CharCodePointOutOfRangeCompiled`). The reason: a number that is no code point is no character, and the prelude's check is the team's later word.
- `AnyList`. The team's `AnyList` declared `addLeft(e:Any): AnyList` and `addRight(e:Any): AnyList` (`Library/List.fsi:55-60` at `a874948ac`), so adding a foreign element to a list joined the element types. The tree's `AnyList` declares only `||` (`Library/List.fsi:57-60`), and a list adds only an element of its element type, by `List`'s `addLeft(e:E)` and `addRight(e:E)`: a `String` added to a `List[\ZZ32\]` is refused under walk, 'addLeft param 1 (e:ZZ32) got arg' (`tests/ListAddLeftForeignElementRefusedWalk`). The reason: the team's `comprises { List[\E\] } where [\E\]`, once a comment, is live, and `AnyList`'s other operations belong where the element type is known.
- A compiled tuple assignment. The team's compiler desugared `(c, d) := (1, 0.5)` into an untyped tuple binding of temporaries, so each numeral took its default (`compiler/desugarer/AssignmentAndSubscriptDesugarer.scala`, `desugarAssignment`, at `a874948ac`). The tree assigns a literal element, or an operator on literals that the numeral fold makes one constant, to its variable directly, so it converts at the variable's type, as a single assignment does, and evaluates every other element before any assignment (`AssignmentAndSubscriptDesugarer.scala:108-133`; `one_library_tests/TupleAssignNumeralsCompiled`, `compiler_tests/TupleAssignRightSideFirstCompiled`); the checker's messages at such an element name its numeral type (`compiler_tests/XXX6at.test`). Walk does not yet (`tests/XXXTupleAssignNumeralsWalk.fss`). The reason: a numeral converts where it stands, also in a tuple assignment.
- `fortress typecheck` and `fortress desugar`. The team's `typecheckPhaseOrder` and `desugarPhaseOrder` ran no numeral fold (`compiler/phases/PhaseOrder.java:108-123` at `a874948ac`), so the commands and the `typecheck` key of a `.test` file refused what `fortress compile` accepts. The tree runs the fold before the checker in both (`PhaseOrder.java:108-125`; `one_library_tests/TypecheckFoldsNumerals`).

#### Provenance

- `CastError`, `char` and `AnyList`: the review queue's triage of 2026-12-08, items 278, 339 and 188 (`explorations/reviews/review-queue-triage-2026-12-08.md`, "The library"), with P-151 for `AnyList` and P-161 for the exception's name; climb batch 39b, rung B.
- The tuple assignment and the fold: the numerals audit of 2026-12-08 (`explorations/reviews/numeral-places-audit-2026-12-08.md`, "What it touches and costs"), with P-173; fork B1 of `explorations/coordinator/CLIMB-BATCH-39.md`, "Forks the batch takes", whose desugaring the rung built in the compiled path's live desugarer; climb batch 39b, rung B.

### Rung W, `rung-walk-numeral-places`: walk's numerals at their places

**The change.** The specification's array expressions give an array literal the type `Arrayk[\T, 0, n0, ...\]` "where T is the union type of the types of the element expressions" (`Specification/basic/expressions/aggregate.tex:129-132`), and the team's walk refused a literal bound without a type, its join left as a comment: "Take the (urk!) JOIN of the types of the array elements. Do we require that they all lie on the same chain in the type system? Not sure." (`a874948ac:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java:136-140`, `forLValue`). Walk now builds a literal that no type fixes at the narrowest type that holds its elements, by the rule by which the arguments of one type parameter meet: numerals alone at their narrowest default, beside typed values at the narrowest of those types into which each numeral converts from its exact value, and typed values alone at the narrowest type each is or coerces into, at their join where none is narrowest. So `[1 2.5]` is an `RR64` array, `[k 2 3]` for `k: ZZ32` a `ZZ32` array, and `[k r]` for `k: ZZ32` and `r: RR64` an `RR64` array holding `k` converted (`ProjectFortress/tests/ArrayLiteralUntypedWalk.fss` asserts the first two; the third is read in `Numerals.meet`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Numerals.java:813`, and no test asserts it, review-routed.3 of `explorations/coordinator/PLAN.md`). The reason: a numeral's type is its own numeral type, which no array's element type can be, so the literal needs one type that its numerals convert into; the meeting rule is the one `basic/inference.tex`, "The Static Arguments of a Call", gives a type parameter that is the whole type of its arguments, and a literal's elements stand to its element type as those arguments to that parameter.

**Provenance.** Climb batch 39's fork W1, "Walk's numerals, and a join of numerals alone" (`explorations/coordinator/CLIMB-BATCH-39.md`, "Forks the batch takes"), whose default builds the numerals audit's mechanism (`explorations/reviews/numeral-places-audit-2026-12-08.md`, "One mechanism in each path, against the row-by-row fixes": "Apply one meeting rule to the values that are present: the elements of an untyped array literal, and the arguments at one type parameter"), with fork N1 the checker's; climb batch 39b, rung W.

## The merged-diff review's corrections

The review's commit, "Fold the review's corrections", after the gate's step 7:

- Rows from step 7's failing candidates: R-1377 (`tests/AnyListElementTypeWalk.fss:13` ill-typed under the static rules), R-1378 (a numerals' array literal refused as an argument at a wider element type, `tests/ArrayLiteralArgument.fss:18`), R-1379 (a tuple parameter `(T, T)` whose `ZZ32` element runs unconverted against the one library, `tests/InferTupleMixedWidthsWalk.fss:22`) and R-1380 (the pair order refused on numerals of two defaults, `tests/TupleOrderMixedWalk.fss:6-7`); R-1373 widened to a type parameter's arguments, `tests/NumeralMeetingRuleWalk.fss:33`, its cause. The other failing candidates are held by R-1245, R-1273, R-1274, R-1293, R-307, R-1374, or are the compiler's prelude's (P-38), or refusals on both paths that a walk `.test` key cannot name.
- R-1375 said that rung N's commits might turn its test red; they do not.
- F-137: a sentence that the batch's rewrite left opening "Nor".
- This record: `Library/CompilerLibrary.fsi:103`, not `:102`; the `[k r]` literal of rung W's revival change, read in the code and asserted by no test; two reserved points of `tests/AnyListElementTypeWalk.fss`.
- `PLAN.md`, phase 4's list "Beside the steps": review-routed.1 to review-routed.7, each a test owed.
- Not a record matter, and the review's blocking finding: step 7's one listed failure, `tests/Array2SliceAtNonzeroBase.fss` under the one library ('run exit 1: java.lang.AbstractMethodError', `RangeInternals$LeftRange2D` without `FullRange`'s `atMost` at a pair), which rung S listed as passing on its own tree (`explorations/compile-ladder/gate/suite-compiled.tsv:19`; S's `REPORT.md`, "The interpreter's suite on the compiled path").
- The gate judge's repair (`JUDGE-gate.md`, `REPAIR-gate.md`): `tests/Array2SliceAtNonzeroBase.fss` left the compiled list by `JUDGE-gate.md`, its line removed from `explorations/compile-ladder/gate/suite-compiled.tsv` (it stood at `:19`); the program file changes no line and stays in the walk suite. The cause is R-1280's kind in the library, `LeftRange2D` (`Library/RangeInternals.fss:749-751`) inheriting through `BoundedRange2D` (`:646`) `BoundedRange`'s abstract `atMost` at the pair (`Library/FortressLibrary.fsi:2407`) and defining it only by `Range2D`'s `atMost(n_i:ZZ32, n_j:ZZ32): Range2D` (`RangeInternals.fss:221`), and R-996's order in the bridge pass, whose tie between incomparable candidates keeps the first that a `HashSet` gives (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1574-1577`): the base's own build wrote both the failing bridge and the working one, in two runs of one code (`JUDGE-gate.md`, "The cause"). S, N and B are not at fault, and no rung drops. The program rejoins the list with climb batch 40's library repair (`JUDGE-review.md`, instructions 2 to 4, the test of instruction 3 first). The ruling's three items: judge-gate.1, settled fix (`Specification/basic/traits.tex:640-645` and R-1280's notes), a clause on the library's line of `PLAN.md`'s phase 4 list "Beside the steps"; judge-gate.2, settled fix (plain sense, a compile's output following its source, and F-408's place order), a clause on that list's code generator's line; judge-gate.3, form, left for the coordinator (above).
