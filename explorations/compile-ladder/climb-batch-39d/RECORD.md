<!-- The gather's record of climb batch 39d, run 4 of explorations/coordinator/CLIMB-BATCH-39.md: the order of the rungs, their commits on main, the rows and entries written, the merged tree's tests, demos and specification build, the points to report, the items for the curator and where each is, and each rung's revival change for the skill writer. -->

# Climb batch 39d: the gather's record

Run 4 of `explorations/coordinator/CLIMB-BATCH-39.md`, rungs E, C, H and A, each cut from `4fda056c14` on `main`. The gather started from `b307688b51` (`main` after the base: climb batch 40's plan and its rows R-1401 and R-1402); nothing is merged and each branch stays as it is. One launch of the gather worked the batch. Of the rungs' other roles, two launches of rung E's skeptic and two of rung H's skeptic worked their rungs, the first of each stopped by the container's restart at about 05:15 UTC (each `SKEPTIC.md`, its opening lines); one launch of every other role.

## The landed commits

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| E | `rung-compiled-exits-tasks` | `1107df10d0` | `cf04c3bed4` |
| C | `rung-checker-declarations-triage` | `358d06a32f` | `4068ffc2ad` |
| H | `rung-walk-rules-triage` | `fdc6b286c5` | `7e658f5aff` |
| A | `rung-spec-triage-export` | `0b7af7d9a2` | `4fb4cbd293` |

Then `055b881ef3`, "Close the rows climb batch 39d fixed"; `358f9dbc87`, the repair on the merged tree of the team demo `tennisRanking`, which rung H's walk refuses as written (below, "The demos and the specification"); and this record's commit.

## The rungs applied, in order

E, C, H, A, the manifest's order. No rung lands only with another (`landsOnlyWith` is empty in this batch). Read from `git diff 4fda056c14...<branch>` per branch before anything was applied, no file of the code, the library or the tests is shared; one file is shared, by two rungs, and the lowest line each edits there decides:

| File | E | C | H | A |
|---|---|---|---|---|
| `explorations/compile-ladder/gate/suite-compiled.tsv` | 80 (after 79) | 85 (after 84) | | |

So E goes before C, as in the manifest; H and A share no file with any rung and keep the manifest's places. No pair is ordered both ways and no cycle arises.

## Conflicts

None. Every hunk of the four patches applied cleanly with `git apply --3way --index`, and each rung's files on `main` after its apply equal its branch head's (`git diff --cached <branch> -- <its files>` empty), but `suite-compiled.tsv` (C's line beside E's two) and `Specification/appendices/changes.tex` (A's text beside the gather's correction for rung C, below, at another place).

## The lines that another rung's hunks moved

- `explorations/compile-ladder/gate/suite-compiled.tsv`: E's `tests/FinallyOnEscapeWalk.fss` stays at `:80`, E's `tests/TryFinallyNoCatchWalk.fss` is at `:225` (`:224` on E's branch), and C's `tests/FunctionalMethodMeetObjectExpressionWalk.fss` at `:86` (`:85` on C's branch).
- `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala`: rung H's record and its ask cite the checker's reading of an array literal's static arguments at `:880-897` and `:962-990` of H's branch (the base's file); after C's hunks (`@@ -668,0 +672,8 @@` and three above) they are at `:891-908` and `:973-1001`, which the gather's entry in `PLAN.md` cites.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildEnvironments.java`: C's R-1406 cites `checkNumeralTypesWritten` at the base (`:1214`); after H's hunks it is at `:1268`, and the gather's clause in `PLAN.md` names it by its symbol.
- `ProjectFortress/compiler_tests/SizeAsValueOverflowCompiled.fss`: C's record and items cite `:14` for the call `sz64(Box[\2147483648\](0))`, which is at `:12` (no hunk moved it); the gather's clause in `PLAN.md` cites `:12`.
- `Specification/basic/traits.tex`: F-432's `:957-960` is `:980-983` after A's hunk at `:695` (step 7, below).
- The rungs' REPORT.md and SKEPTIC.md files keep the lines of their branches, as written; this record, the rows the gather wrote and the gather's entries in `PLAN.md` cite the merged tree, but where a row names its commit.

## The tests on the merged tree

The build of the merged tree (`ant compileAll` on the code of `7e658f5aff`, rung A adding no code: 'BUILD SUCCESSFUL', 'Total time: 59 seconds'; both caches folders 'started again, empty') and the library order (five compiles, `rc=0` each, the five jars in `default_repository/caches/bytecode_cache`) came first. Then each landed rung's tests, as the rung last ran them:

- Walk, one call: `explorations/compile-ladder/rung-inference-walk/harness-one.sh /home/user/fortress/tmp/gather/b39d/h39d` on 20 programs, each `.test` file named beside its program: E's `XXXFieldInitializerReadsLaterFieldWalk` (with `.test`) and the promoted `LateExitDiscardsAtomicWalk`; C's `TypecaseTupleArmMixedBinderWalk`, `TypecaseTupleArmUndefinedNameRefusedWalk` (with `.test`) and `XXXNumeralTypeParameterWalk` (with `.test`); H's `ArrayLiteralStaticArgsWalk`, `AsIfAbstractDeclarationRefusedWalk`, `AsIfAbstractDottedRefusedWalk`, `AsIfAbstractGetterRefusedWalk` (each with `.test`), `ExitThroughCatchWalk`, `IfMaybeClauseRefusedWalk` (with `.test`), `LabelEvaluationIdentityWalk`, `MethodTypesFromImplementedWalk`, `NumberTypeAsValueBuiltinRefusedWalk` and `NumberTypeAsValueRefusedWalk` (each with `.test`), `XXXArrayPasteUntypedWalk`, `XXXBooleanTypeAsValueWalk` (with `.test`), `XXXTraitMethodTypesFromImplementedWalk`, and the team's respelled `maybeTest` and `naturalsTest`:

      # harness-one 2026-12-10T06:21:28Z; tree 4fb4cbd293; nproc=4; load 3.00 1.46 0.83; ...; FORTRESS_THREADS=4; cache empty
      . interpret tmp/gather/b39d/h39d/tests/LateExitDiscardsAtomicWalk
       OK (time = 1328ms)
       Saw expected failure: loaded and ran, not refused at load
      OK (20 tests)

- `compiler_tests`, one call, each run test after the link test of its component: `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh c39d ProjectFortress/compiler_tests` on E's eleven (`FinallyOnEscapeLink`, `FinallyOnEscape`, `TryFinallyNoCatchLink`, `TryFinallyNoCatch`, `FieldInitializerReadsEarlierFieldLink`, `FieldInitializerReadsEarlierField`, `FieldInitializerShadowedNameLink`, `XXXFieldInitializerShadowedName`, `DrandomScheduleFreeCompiled`, `ExitAfterLabelCompletedCompiled`, `GroupJoinsOnJvmErrorCompiled`), C's eleven (`MethodTypesFromImplementedCompiled`, `ObjectExpressionFieldWithoutType`, `XXXAsIfAbstractDeclarationRefused`, `XXXCondExtendDottedMemberCall`, `XXXCondExtendValueParamsCompiled`, `XXXLiteralTypeUnwritable`, `XXXNumberTypeAsValueCompiled`, `XXXNumeralTypeParameterRefused`, `XXXObjectExpressionMethodTypesFromImplemented`, `XXXSizeAsValueTooLargeRefused`, `XXXTypecaseTupleArmUndefinedNameRefusedCompiled`), A's `XXXApiFunctionalMethodOfComprisedObject`, and `AfterTypeChecking`, which drives C's respelled `Compiled7.PatternMatching.a`:

      . run ProjectFortress/compiler_tests/FieldInitializerReadsEarlierField (583ms) PASS
      . run ProjectFortress/compiler_tests/DrandomScheduleFreeCompiled (666ms) PASS
      . run ProjectFortress/compiler_tests/ExitAfterLabelCompletedCompiled (1054ms) PASS
      . run ProjectFortress/compiler_tests/GroupJoinsOnJvmErrorCompiled (2353ms) at the group's end: started 1, flag 1
      OK (127 tests)

- `one_library_tests`, one call, `FORTRESS_LIBRARY=one ONE_JVM=1 ... junit.sh o39d ProjectFortress/one_library_tests OneLibraryComponents.test XXXArrayLiteralElementTypeArgChecker.test` (H's checker expected failure, R-1410):

      File ArrayLiteralElementTypeArgChecker.fss has 1 error.
       Saw expected failure
      OK (15 tests)

- Rung E's unit-test classes, the misc track's: `ant testOnly -DtestPattern=OrderJUTest` (`DispatchOrderJUTest` 'Tests run: 6, Failures: 0, Errors: 0', `ForwarderOrderJUTest` 'Tests run: 4, Failures: 0, Errors: 0', and the unrelated `PartialOrderJUTest` that the pattern also takes, 'Tests run: 4, Failures: 0') and `ant testOnly -DtestPattern=ForkByWorkJUTest` ('Tests run: 5, Failures: 0, Errors: 0, Skipped: 0'), each 'BUILD SUCCESSFUL', the tree's caches 'kept'.
- Rung A's reserved example on the merged tree: `bin/fortress typecheck` of a copy of `SpecData/examples/basic/Trait.Method.e.fss` reports no error, rc 0 (the base: 'Missing parameter type for reaction', A's `REPORT.md`, section 7).

Every expected failure of the batch stays an expected failure on the merged tree, and no rung's change reaches another's but where the rungs said it would: rung E's walk expected failure `XXXLateExitDiscardsAtomicWalk`, which rung H's late exit repairs, is promoted to `tests/LateExitDiscardsAtomicWalk.fss` in H's commit and passes. No whole track ran: the gate's `testFast` and `testSystem` run them on this code. The checker count and the distance were rung C's (count `#total 0`, distance 'DISTANCE SAME   0', C's `REPORT.md`, section 6); the gather runs neither.

## The demos and the specification

- The 52 team demos under walk, after the last edit of code (rung H edits walk, rung C the disambiguator, a phase both paths run): the demo driver of `explorations/compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", run as `bash tmp/run-demos.sh tmp/gather/b39d/demos` from the tree's root, from about 06:20 to 07:02 UTC on `4fb4cbd293`'s code, while the merged tree's tests and the specification's build ran beside its start:

      demos: 52 run, 51 reached their end
      EXIT=0

  The one that stopped, `tennisRanking`, 'If clause did not return boolean, but Just[\Player\]' at `ProjectFortress/demos/tennisRanking.fss:469`: the demo tests `database.member(...)`, a `Maybe`, as an `if` clause without a binding, which rung H's fix of R-746 refuses (the triage's item 631; `Specification/basic/expressions/if.tex:54`). The gather repaired the demo on the merged tree in `358f9dbc87`, as the skill asks of a change that breaks a demo it knows how to repair: the six such clauses, at `:382-383` and `:469-472`, test `.holds`, the file's own idiom (`:141`, `:151`), and keep what they test. Run again by the driver's own command on that code (`timeout -k 15 600 ../../bin/fortress tennisRanking.fss` with its three files, from `ProjectFortress/demos`): rc 0, no 'fail' in its output, its output file written as on the base. So all 52 reach their end on the landed tree; `Generator2Demo` reached its end on this run, 'max sum of subs of x filtered by flat4 and ascending = 7' (R-986 stops it on some of its random data). A team demo that walk now refuses is rung H's reserved kind: H.reserved.2, below. The run of `tennisRanking` writes `ProjectFortress/demos/tennis051707`, its output file, which the gather removed.

The specification, built once on `main`'s text after its last edit, rung A's commit `4fb4cbd293` (`cd Specification/fortress && ./ant genSource && ./ant tex`): 'BUILD SUCCESSFUL' twice ('Total time: 48 seconds', 'Total time: 1 minute 0 seconds'), and `grep -c 'LaTeX Warning: Reference\|LaTeX Warning: Label .* multiply defined\|LaTeX Warning: There were multiply-defined labels\|^! Undefined control sequence' Specification/fortress/fortress.log` printed 0. The PDF is copied for the commit stage as `tmp/gather/fortress-batch-39d.pdf`; the build's files were removed (`git clean -fXq -- Specification`). No commit after `4fb4cbd293` edits `Specification/`.

## Rows opened

| Row | Rung | Section | Claim |
|---|---|---|---|
| 1403 | E | 11 | under walk an `exit` that runs after its `label` block has completed, inside an `atomic` block, throws `LabelException`, which a `catch` takes, but the block commits its write; compiled, the write is discarded (filed and closed by this batch: rung H's late exit repairs it) |
| 1404 | E (skeptic) | 12 | compiled, an object's field initializer that names a top-level variable which a later field of the object shadows passes the checker and dies when the object is built, 'NullPointerException' (`compiler_tests/XXXFieldInitializerShadowedName.test`) |
| 1405 | E (skeptic) | 3 | under walk an object's field initializer that names a field declared after it loads, runs and reads that field (`tests/XXXFieldInitializerReadsLaterFieldWalk.fss`) |
| 1406 | C | 7 | walk loads a function whose parameter type is a numeral type, and fails only at a call (`tests/XXXNumeralTypeParameterWalk.test`) |
| 1407 | C | 2 | the compiled checker refuses as ambiguous a dotted call of an object's method that implements a conditionally inherited abstract method, where the condition holds (`compiler_tests/XXXCondExtendDottedMemberCall.test`) |
| 1408 | C | 2 | the compiled checker accepts a size of 2^31 or more that a callee reads as a value where it infers it at the call, or the callee is overloaded, a method or another component's (`compiler_tests/SizeAsValueOverflowCompiled.test`, today's `IntegerOverflow`) |
| 1409 | H | 12 | under walk the names `Boolean` and `Char` used as values answer their native objects' defaults (`tests/XXXBooleanTypeAsValueWalk.fss`) |
| 1410 | H | 1 | the compiled checker refuses an array literal that writes its element type alone, `[[\RR64\] 1 2 3]`, reading the static arguments as the array type's whole list (`one_library_tests/XXXArrayLiteralElementTypeArgChecker.test`) |
| 1411 | H (skeptic) | 12 | on the compiled path a dotted call on a receiver assumed at a trait whose method is abstract, with an argument that is no assumption, and a getter read on such a receiver, run the object's body, where walk refuses both (reproducer `none`) |
| 1412 | H (skeptic) | 9 | under walk an untyped array literal whose elements are arrays stops, 'Can't infer element type for array construction' (`tests/XXXArrayPasteUntypedWalk.fss`) |
| 1413 | A | 9 | under walk an untyped array literal of a typed value beside a numeral that does not convert into the value's type is built at their join, `[k 2.5]` at `Number` (probe `ProbeArrayLiteralElementType.fss`) |
| 1414 | A | 9 | under walk an untyped array literal of values none of whose types is narrowest is built at their join, where the text gives their union (probe `ProbeArrayLiteralNoNarrowest.fss`; design limit) |
| 1415 | A | 9 | the compiled checker types an untyped array literal of typed values alone at the union of their types, converting none (probe `ProbeArrayLiteralElementType.fss`) |
| 1416 | A | 9 | at a place whose declared type is an array type the compiled checker converts a literal's numerals but types the literal at the union of its other elements' types (probe `ProbeArrayLiteralTypedPlace.fss`) |
| 1417 | A | 5 | the export section lets a component's trait declare a method that its api does not export, where the compiled export check refuses one that has no body and is not private, by the team's 2012 rule (probe `ProbeAbstractMethodNotExported.fss`) |
| 1418 | A (skeptic) | 12 | the compiled checker accepts a `typecase` tuple clause that writes a name that names no type beside an element with an identifier, as `x` in `(x, k: ZZ32) =>` (probe `ProbeTypecaseBareUndefinedName.fss`) |

Each was added with `ledger.py add` from its rung's `record.md`, in the section its record named (for A's NEW-A-1 to NEW-A-4, the array literal's section; for NEW-A-6, which the record placed nowhere, R-964's), its placeholder (`NEW-E-1` to `NEW-E-3`, `NEW-C-1` to `NEW-C-3`, `NEW-H-1` to `NEW-H-4`, `NEW-A-1` to `NEW-A-6`, in that order) replaced by its number in the rows that cite each other, the rung's REPORT.md, SKEPTIC.md and decision-record.md, and A's Appendix I Effects (`row~1413` to `row~1416`, `row~1418`), before the rung's commit; no test or code file cited a placeholder. Each new row that stays open has its clause on phase 4's list "Beside the steps" in `PLAN.md` (its "The checker:", "Walk:" or "The code generator:" line, or the new "The specification" line) but R-1410, whose repair waits for the curator's answer to the ask filed beside it, and R-1414, a design limit of walk until it takes the checker's types: both are under "Left for the coordinator", below.

## Rows rewritten

- R-996 (E): its whole new line, the orders that still follow the identity hashes (closure-table fields, bridges within a name, a generic function class's locals), 3 of the prelude's 241 classes and 37 of the one library's 2,189 between the two hash modes; a dispatch method's tests and a trait's forwarders take one order.
- R-773 (C): its whole new line, the dotted call where the condition fails still accepted after item 177's fix, R-1407 its sibling.
- R-405 (C, then H): rung C's line in C's commit; in H's commit one line from the two rungs, as rung C's skeptic's `leftForGather` asks: H's walk clause (a trait's method kept at `Any`, an object below it refused at load) with C's object-expression clause and C's reproducer `compiler_tests/XXXObjectExpressionMethodTypesFromImplemented.test`, the walk test named in its notes; rung A's withdrawn third line not written.
- R-104 (H): its notes cut to what holds, with H's skeptic's measure (a literal that writes its element type now binds at a runtime-sized type).
- R-1399 (H): noted, a folded quotient at an array's `init` parameter, also since R-12's fix.
- R-538 (A): its whole new line, the claim widened to the selected declaration, which runs at the checker's instance.
- R-987, after its close: its reproducer cell names its unit-test class, `ProjectFortress/src/com/sun/fortress/compiler/codegen/ForkByWorkJUTest.java`, since `ledger.py close` takes no such class as `--test` (as for R-641 in climb batch 39c; gather.2, below).

## Rows closed

Each by its rung's commit on `main` and its test, which passed on the merged tree above (`055b881ef3`):

- E, `cf04c3bed4`: R-890, `compiler_tests/FinallyOnEscape.test`; R-891, `TryFinallyNoCatch.test` (by R-890's fix); R-1041, `ExitAfterLabelCompletedCompiled.test`; R-876 (`CONTESTED`, settled by the triage's item 511), `DrandomScheduleFreeCompiled.test`; R-987 (`CONTESTED`, settled by item 501), `compiler/codegen/ForkByWorkJUTest` (closed `--test none`, the class in its note and reproducer); R-1349, `FieldInitializerReadsEarlierField.test`.
- H, `7e658f5aff`: R-1403, `tests/LateExitDiscardsAtomicWalk.fss`, promoted from E's `XXXLateExitDiscardsAtomicWalk` (E.worker.2, H.worker.2, the skeptics' `leftForGather`).
- C, `4068ffc2ad`, each with H's walk half in `7e658f5aff`: R-1082, `compiler_tests/XXXNumberTypeAsValueCompiled.test` (walk: `tests/NumberTypeAsValueRefusedWalk.fss`); R-941, `compiler_tests/XXXAsIfAbstractDeclarationRefused.test` (walk: `tests/AsIfAbstractDeclarationRefusedWalk.fss`), for the calls whose receiver and every argument are assumptions, R-1411 holding the rest, as H's skeptic's `leftForGather` asks. C alone: R-1064 (`CONTESTED`, settled by item 592), `tests/TypecaseTupleArmUndefinedNameRefusedWalk.fss`; R-1350, `compiler_tests/ObjectExpressionFieldWithoutType.test`.
- H, `7e658f5aff`: R-746, `tests/IfMaybeClauseRefusedWalk.fss`; R-1040, `ExitThroughCatchWalk.fss`; R-1042, `LabelEvaluationIdentityWalk.fss`; R-12, `ArrayLiteralStaticArgsWalk.fss`.
- A, `4fb4cbd293`: R-770, `compiler_tests/XXXApiFunctionalMethodOfComprisedObject.test`, a program rightly refused, its name and keys kept.

Not closed: R-996 (its byte orders), R-773 (its call) and R-405 (a function's parameter, and the two method cases). `ledger.py landing-check 4fda056c14200b292d2baf5ea57f763a5a074f02` printed 'no finding' before the closes and after them.

## FACTS entries

- E (`cf04c3bed4`): F-468 added ("A compiled `try`'s `finally` clause runs on every way out ..."), E's hand-over, its walk limit pointed to F-401; F-315, F-373, F-401, F-350, F-354 and F-232 rewritten in E's record's words, F-350's count by work with the `for` loop and the reduction of its skeptic's fix, its detail naming E's `SKEPTIC.md`, "The fix and the corrections".
- C (`4068ffc2ad`): F-469 added ("The compiled checker takes a method's parameter type ... from the one abstract declaration ..."), C's hand-over with its skeptic's limits (a method with static parameters of its own, an object expression's method), its detail naming C's `SKEPTIC.md`, "Findings and fixes"; F-255, F-388, F-395, F-370, F-266, F-371, F-382 and F-417 rewritten in C's record's words.
- H (`7e658f5aff`): F-470 added ("Under walk an exit leaves the evaluation of its label block in which it was made ..."), H's hand-over with its skeptic's `forbid` case; F-469 retitled and given walk's half, as H's record asks; F-239, F-373, F-401, F-368 and F-395 rewritten (F-395 takes walk's refusal of a number type's name, the place H's record offers beside F-388).
- A (`4fb4cbd293`): F-471 added ("The specification's export rule refuses a component's method without a body ..."), A's hand-over; A's second hand-over folded into F-273, as A's record asks; F-368, F-294, F-372, F-266, F-227 and F-371 rewritten, F-227 without the "BottomType" that A's skeptic struck from the text (`25bd1085d7`).
- Step 7: F-432 re-mapped, `Specification/basic/traits.tex:957-960` to `:980-983`, after A's hunk `@@ -694,0 +695,23 @@`; no other FACTS entry cites by its line a file that `git diff --name-only 4fda056c14 HEAD` prints (each of the 169 files' paths and last parts searched in FACTS.md as `NAME:N`; the seven other citations, of `source-code.tex`, `typecase.tex`, `overloading.tex` and `traits.tex`, lie above every hunk of their files).

The record-landing workflow's list "After run 4" (`explorations/coordinator/CLIMB-BATCH-39.md`, "For the record-landing workflow") names F-315, F-373, F-401, F-350, F-354, F-232, F-255, F-388, F-395, F-266, F-370, F-371, F-382, F-417, F-239, F-459 and F-372: each was rewritten above from its rung's record but F-459, which names no row of this batch: R-12's entry is F-368, as rung H's record says (gather.1).

## Each rung: the skeptic's fixes and rulings, and the gather's corrections

### Rung E, `rung-compiled-exits-tasks` (`cf04c3bed4`)

- `d405ec5394`, a defect: R-987's pre-pass counted a function as working only for `While` or `For` nodes or calls of working functions; a `for` loop reaches the analyzer as its generator's `loop` call and a reduction as `__bigOperator`, so two calls of a function that loops by `for` or `SUM` no longer forked; fixed in `ParallelismAnalyzer.forComponentDoFirst`'s visitor, with two cases added to `ForkByWorkJUTest`.
- `994335669d`, a correction: two assertion messages attributed to `label.tex` the `LabelException`, the library's object (`Library/FortressLibrary.fss:2007`).
- `6508d32feb`, a correction: the field initializer's scope defects measured by the skeptic's programs filed as R-1404 and R-1405 with their expected failures, and record.md's R-987 words and counts.
- No contested ruling. The gather's corrections: none owed to the specification (E's REPORT.md, "Sentences of the specification made false": none); the skeptic's `leftForGather` item, the promotion of `XXXLateExitDiscardsAtomicWalk`, done in H's commit, where its repair lands.

### Rung C, `rung-checker-declarations-triage` (`4068ffc2ad`)

- `08aed05154`, a correction: R-405's line and the FACTS draft said that the method half was built for every method; an object expression's method is still refused (`XXXObjectExpressionMethodTypesFromImplemented`, home 2).
- `c4192d25ef`, a correction: R-1408 (NEW-C-3) named also a written size at a name of several declarations.
- `71942623af`, a correction of three citations in REPORT.md.
- `fd497b8a2c`, a correction: the FACTS draft did not say that a method with static parameters of its own is not read.
- No contested ruling. The gather's corrections (step 3): the sentences that item 177's fix makes false, which no rung edited, stated as the code and the triage's answer have it: `Specification/basic/trait-parameters.tex:393-397`, an object's value parameters moved from the checked-with-the-constraints list to the rest; Appendix I's "Conditional extension", its Change (`Specification/appendices/changes.tex:166-170`) and Effect (`:222-224`) alike, and a sentence in its Rationale (`:186-191`) giving the decision of 8 December 2026 it follows (the review queue's triage, item 177, `explorations/reviews/review-queue-triage-2026-12-08.md:31`). The decisions on record settle the text side, so the gather fixed it, as the brief's rule for a text mismatch has it; the box `revival-conditional` ("This paragraph and its example are new") stays true. C's other sentences: `type-inference.tex:47-51` and Appendix I's `revival-paramtype` are rewritten by rung A (`4fb4cbd293`); `basic/expressions/literals.tex:291` and `changes.tex:5429`, `:5475` (as numbered at the base) record what the revival decided on 8 November 2026 and stay true (C's REPORT.md, section 8: "Not false").

### Rung H, `rung-walk-rules-triage` (`7e658f5aff`)

- `71b6734477`, a correction: `ExitThroughCatchWalk` asserts that a `forbid` clause does not take an exit (the base raised `ForbiddenException`).
- `d880ae5a6f` and `25b5ce0e33`, corrections: `tests/AsIfAbstractDottedRefusedWalk` and `AsIfAbstractGetterRefusedWalk`, a dotted call and a getter on an assumed receiver, where the base stopped with the `InterpreterBug` at `values/MethodClosure.java:94`.
- `ffc82c79b7`, a correction: a trait's method that leaves out a supertrait's abstract method's types keeps `Any` under walk (`tests/XXXTraitMethodTypesFromImplementedWalk.fss`); R-405 keeps the case.
- `04aa71fae0`, a correction: R-1411 (NEW-H-3) filed, the compiled path's object body at `(O asif S).tag("d")` and `(O asif S).nm`; R-941 closes with C's half for the all-assumption calls only; R-1399's note.
- `02bebc6ee6` and `f223a45250`, corrections: R-1412 (NEW-H-4), walk's untyped literal of arrays, which R-12's fix also reaches, and its citation of the text.
- No contested ruling. The gather's corrections: the promotion of E's expected failure (above); H's sentence (`changes.tex:4185-4187` at the base) is rewritten by rung A.

### Rung A, `rung-spec-triage-export` (`4fb4cbd293`)

- `eb3ee8d153`, a defect: item 551's rule named only "the enclosing trait or object", and the Effects named neither the compiled refusal of an object expression's method nor walk's typing of one.
- `25bd1085d7`, a defect: "Passages not yet revised" said that the static arguments a bound rules out include `BottomType`, which every bound admits; `future.tex:293-295` followed.
- `3307725524`, a correction: record.md's third line for R-405 withdrawn; F-227's sentence quoted; two citations of REPORT.md.
- `2c293ac083`, a correction: the dispatch paragraph's box and Appendix I said neither path runs the rule where the value does not fix the parameter; the compiled path does for the selected declaration where the call's static type fixes it.
- `0b06a3ab26`, a correction: the Effect of "The names inside a typecase clause" said "None"; a bare undefined name beside an identifier element is accepted by the checker (R-1418, NEW-A-6).
- No contested ruling, no `leftForGather` item.

### Text mismatches

None that the decisions on record leave open. Rung A's text and the other rungs' code meet at four places, each with its departure named by row in A's Appendix I entries: an implemented method's left-out types (R-405, C's object expression and H's trait), the typecase clause's names (R-1418 with R-964, beside C's refusal of an undefined name in a tuple arm of types alone, which agrees), the dispatch instance (R-538) and the array expression's element type (R-1413 to R-1416, R-1373, R-1245). One sentence of the earlier text, item 177's, disagreed with C's code; the triage's answer settles it, and the gather fixed the text (above).

## Files written from the journal

None: every rung's `REPORT.md`, `record.md` and `SKEPTIC.md` is on its branch, and A's `decision-record.md`.

## Not landed

None: every rung of this batch was approved and landed. No file of `filesMissing`.

## Handover lines

- Rung E: Rung E (climb batch 39d), landed as `cf04c3bed4`: a compiled `finally` runs on every way out (R-890, R-891), a late exit throws `LabelException` (R-1041; walk's atomic half R-1403, repaired by rung H), a group joins its started arms on a JVM error (item 501), `drandom` is schedule-free (R-876), the analyzer counts calls by work (R-987), a field initializer reads earlier fields (R-1349), and dispatch tests and trait forwarders take one order (R-996 in part: closure tables, bridges and generic locals remain).
- Rung C: Climb batch 39d, rung C, landed as `4068ffc2ad`: the checker builds the triage's items 177, 463, 599 (R-1082), 422 (R-941, also at a dotted call), 551 (R-405's method half), 34 and 461 (written sizes) and 592 (R-1064, on both paths), and R-1350; R-1082, R-941, R-1064 and R-1350 close, R-773 and R-405 stay open with new lines, R-1406 (walk's numeral parameter type), R-1407 (a conditional member's dotted call ambiguous) and R-1408 (an inferred size not refused) are filed; count and distance 0, the three tracks green.
- Rung H: Climb batch 39d, rung H, landed as `7e658f5aff`: walk builds the triage's items 631 (R-746), 562 (R-1040, R-1042, and walk's late exit as `LabelException`, which repairs rung E's R-1403), 422 (R-941's walk half), 551 (R-405's method half) and 599 (R-1082's walk half), and reads an array literal's written element type (R-12); R-746, R-1040, R-1042 and R-12 close, R-941 and R-1082 with rung C's halves, R-405 stays open for a function's parameter and, under walk, a trait's method; R-1409 (`Boolean` and `Char` as values), R-1410 (the checker's whole-list reading of a literal's static arguments, an ask), R-1411 (the compiled path's object body at an assumed receiver with an argument that is no assumption, and at a getter) and R-1412 (walk's untyped literal of arrays, which R-12's fix also reaches) are filed; `ant testSystem` green, 995 tests; no stage runs.
- Rung A: Climb batch 39d, rung A, landed as `4fb4cbd293`: the specification states R-770's 2012 rule for a bodiless method (note 2's item out, its test's comments rewritten), the POPL 2019 instance for the statically selected declaration (item 3), a typecase clause's typed names (item 593), an implemented method's left-out parameter types (item 551), an array expression's element type by the meeting rule, and the bound question settled; fork A1's question (a method's wider cover) goes to the curator; R-770 closes, R-538 and R-405 get new lines, R-1413 to R-1418 filed; no code, no stage.

## Points to report

Every point below is reversible and lands; none holds the push, and no step of the batch cannot be undone or acts against a decision on record.

### Rung E

- Each row's fix as made, by file and member: E's `REPORT.md`, "What changed and why", its table; with the skeptic's fix of R-987 in `ParallelismAnalyzer.forComponentDoFirst`'s visitor (`forMethodInvocationOnly`, `for_RewriteFnAppOnly`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/ParallelismAnalyzer.java:249-262`).
- Each expected failure promoted: `XXXFinallyOnEscape` to `FinallyOnEscape`, `XXXTryFinallyNoCatch` to `TryFinallyNoCatch`, `XXXFieldInitializerReadsEarlierField` to `FieldInitializerReadsEarlierField` (`ProjectFortress/compiler_tests/FinallyOnEscape.test:1-4`, `TryFinallyNoCatch.test:1-4`, `FieldInitializerReadsEarlierField.test:1-4`).
- A row closed beyond the section's: R-891, by R-890's fix (`TryFinallyNoCatch.test`).
- A row that turned out not to be small: R-996, closure-table fields, bridges within a name and generic locals remain, its whole new line written (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:2909-2913`).
- Lines of a test whose asserted value or pinned message changed: `ExitAfterLabelCompletedCompiled.test:1-4` and its program (`ExitAfterLabelCompletedCompiled.fss:34-56`) rewritten; the promoted tests' run keys; a catch-throws case and a typed-field case added (`FinallyOnEscape.fss:20-28`, `FieldInitializerReadsEarlierField.fss:10-18`); two assertion messages respelled by the skeptic (`ExitAfterLabelCompletedCompiled.fss:36`; the promoted `tests/LateExitDiscardsAtomicWalk.fss:23`).
- R-987's forks in the bytecode before and after (E's `REPORT.md`, "R-987's forks in the bytecode"; its `SKEPTIC.md`, "The fix and the corrections", item 1: `ForkWorkKinds` forks in `forPair`, `bigPair` and `run` on the base and after the fix).
- R-996's test on the base under each hash mode, and the two cold compiles before and after: the prelude 14 to 3 of 241 classes, the one library 161 of 2,211 to 37 of 2,189 (E's `REPORT.md`, "R-996: the two compiles under the two hash modes").
- Reserved point, a class whose bytes still differ between the two hash modes: 3 of the prelude's and 37 of the one library's; it changes no method that runs (by reading), so it is held by R-996's new line, not filed as a change of what a program does.
- Reserved point, filed as E.reserved.1 (below): two programs of walk's suite whose compiled verdict changes and that join the gate's compiled list.
- Open rows that cite edited files beyond the section's, and why each stays (P-180; fork X3), R-1389 among them (E's `REPORT.md`, "Open rows of the edited files, by P-180"; `CodeGen.java:3604`).
- Files edited beyond those named: `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/LibraryNames.java:39`, and tests in `ProjectFortress/tests/` (the late-exit expected failure, promoted here, and the skeptic's `XXXFieldInitializerReadsLaterFieldWalk.fss`, `.test`).
- New rows R-1403 (filed and closed), R-1404 and R-1405 (above).

### Rung C

- Each row's fix as made, by file and member: C's `REPORT.md`, section 1, its table (`TypeWellFormedChecker.scala`, `impls/Misc.scala`, `impls/Functionals.scala`, `ApiTypeExtractor.scala`, `TypeDisambiguator.java`).
- Each expected failure promoted: the component `XXXNumberTypeAsValueCompiled` renamed `NumberTypeAsValueCompiled`, its `.test` name kept and its key now the checker's message (`ProjectFortress/compiler_tests/XXXNumberTypeAsValueCompiled.test:2-4`); `XXXObjectExpressionFieldWithoutType` renamed `ObjectExpressionFieldWithoutType`, run by `typecheck`, its asserted total 5 to 15 with a later field (`ObjectExpressionFieldWithoutType.fss:16`); `tests/TypecaseTupleArmUndefinedNameBindsWalk` renamed `TypecaseTupleArmUndefinedNameRefusedWalk`, three assertions of the binding replaced by a refusal at load.
- Lines of tests whose pinned message changed, and the team's line respelled: `XXXLiteralTypeUnwritable.test:4`, line 6 now pinned refused; the team's `ProjectFortress/compiler_tests/Compiled7.PatternMatching.a.fss:30`, `(x, y) => println x` to `(x: ZZ32, y: ZZ32) => println x`; `tests/TypecaseTupleArmMixedBinderWalk.fss:7`, `:13`, R-1065's reproducer, typed binders.
- R-1350's promoted test and its keys; a compile of its program stops at 'Can't compile ObjectExpr at .../ObjectExpressionFieldWithoutType.fss:9.31' (R-375).
- The two stages on C's final tree: count `#total 0`, equal to `climb-batch-39c/gate/checker-count.txt`; distance 'DISTANCE SAME   0'; the checker's time, base 90.2 s and change 80.5 s by the worker, base 85.1 s and head 84.0 s by the skeptic, results equal (C's `REPORT.md`, section 6; its `SKEPTIC.md`, item 1).
- Sentences of the specification made false: corrected by the gather and by rung A (above).
- Open rows that cite a file edited, beyond the section's, and why each stays (C's `REPORT.md`, section 9).
- Files edited beyond those named: `LiteralTypeUnwritable.fss:1` and `XXXLiteralTypeUnwritable.test:4`, `Compiled7.PatternMatching.a.fss:30`, `tests/TypecaseTupleArmMixedBinderWalk.fss:1`, `:7`, `:13`, `explorations/compile-ladder/gate/suite-compiled.tsv:86` (`tests/FunctionalMethodMeetObjectExpressionWalk.fss`, which compiles under the one library to the refusal its `.test` names, on the base too, and joins the list), and the skeptic's `XXXObjectExpressionMethodTypesFromImplemented.fss` and `.test`.
- Reserved points, filed as C.reserved.1 to C.reserved.3 (below): three gated programs that the checker or the disambiguator now refuses, each respelled or pinned.

### Rung H

- Each row's fix as made, by file and member: `Evaluator.java` (`LabelEvaluation`, `ExitTo`, `labelKey`, `forExit`, `ifValue`, `labelValue`, `forArrayElements`, `tryValue`, `forVarRef`), `values/MethodClosure.java`, `values/Constructor.java` (`typedFromImplemented`), `BuildEnvironments.java`, `BuildNativeEnvironment.java` (H's `REPORT.md`, section 1).
- Each test failing on the base and passing after: 'Tests run: 8,  Failures: 8' on the base (harness-one 2026-12-10T04:08:09Z); `tests/XXXExitThroughCatchWalk.fss` promoted to `ExitThroughCatchWalk.fss`; the skeptics' tests `AsIfAbstractDottedRefusedWalk`, `AsIfAbstractGetterRefusedWalk`, the `forbid` assertion, `XXXTraitMethodTypesFromImplementedWalk`, `XXXArrayPasteUntypedWalk`.
- The team's lines respelled: `ProjectFortress/tests/maybeTest.fss:21-22` and `naturalsTest.fss:21-22`, `if a then fail(...)` to `if r <- a then fail(...)`, `if b then () else fail(...)` to `if r <- b then () else fail(...)`; filed as H.reserved.1.
- R-12's test on the base, 'FAIL: J4/0:ZZ32 =/= J4/0:RR64; the first element is an RR64', and after, ' OK'; small, in `forArrayElements`.
- A sentence of the specification made false (`changes.tex:4185-4187` at the base): rewritten by rung A.
- Open rows that cite a file edited, beyond the section's (H's `REPORT.md`, section 8: R-754, R-755, R-551, R-597, R-598, R-665, R-1023 and R-1214 in `BuildEnvironments.java`; R-1395 still refused at load).
- Files edited beyond those named: `BuildEnvironments.java`, `BuildNativeEnvironment.java` (R-1082's site), `one_library_tests/ArrayLiteralElementTypeArgChecker.fss` and `XXXArrayLiteralElementTypeArgChecker.test`.
- A walk test of an array literal whose verdict changes: none (the twelve `*ArrayLiteral*` tests and `explicitStaticArgsToAggregates` stay green); a program of the system suite that walk now refuses: the team's two above, respelled; `ant testSystem`, 995 tests, no failure. A team demo that walk now refuses: `tennisRanking`, found by the gather's run of the demos and repaired on the merged tree (H.reserved.2).
- A cross-rung expected failure repaired: rung E's walk test, promoted here (`tests/LateExitDiscardsAtomicWalk.fss`, ' OK (time = 1328ms)' on the merged tree).

### Rung A

- Each sentence of the specification changed, before and after, with its Appendix I entry: A's `REPORT.md`, sections 1 and 6, and `decision-record.md`; the skeptic's, its `SKEPTIC.md`, "Findings and fixes" 1 to 4 (`Specification/basic/traits.tex:698-699`; `Specification/appendices/changes.tex`, the Effects of `revival-implemented-types`, `revival-paramtype`, `revival-dispatch`, `revival-typecase-names` and "Passages not yet revised"; `future.tex:293-295`; `overloading.tex:344-351`; `inference.tex:300-301`).
- R-770's test's two comment lines, before and after, its name and keys kept (`ProjectFortress/compiler_tests/XXXApiFunctionalMethodOfComprisedObject.test:1`, `.fss:1`).
- The probe of a method at a wider type than its api's, each path's verdict, the team's 2012 commits and both readings (A's `REPORT.md`, section 3): filed as fork A1 (below).
- Each sentence that a rung of runs 2 and 3 reported and that A left: none left.
- Reserved point, filed as A.reserved.1 (below): an example of the specification whose verdict changes on the compiled path.
- Reserved point, a sentence of the specification that names a rule that no path builds: the dispatch instance for the selected declaration (`Specification/basic/overloading.tex:316-323`; R-538), a bare undefined name in a tuple clause read as a type (`typecase.tex:66-74`; R-1418, R-964), an implemented method's left-out types built in part (`traits.tex:695-716`; R-405), and an array expression's element type built in part (`aggregate.tex:135-155`; R-1413 to R-1416, R-1373). None changes what a program does; each is held by its row.
- Open rows that cite a file edited, beyond the section's (A's `REPORT.md`, section 9, 183 rows); R-964 stays open, its claim and expected failure to be respelled to the refusal with R-1418's repair.
- Files edited beyond those named: `inference.tex`, `future.tex`, `concrete-syntax.tex`, `type-inference.tex`, `objects.tex`, and the skeptic's probe `probes/ProbeTypecaseBareUndefinedName.fss`.

### The reserved points filed

Each changes what a program does or accepts and lands with its default, as landed, by the coordinator's rule for a reversible reserved point. None is consequential: no model line changes in any rung, and none touches microGPT or its helper files.

- E.reserved.1: `tests/FinallyOnEscapeWalk.fss` and `tests/TryFinallyNoCatchWalk.fss`, compiled under the one library, failed on the base (a `finally` clause skipped on an escape, R-890) and pass on E's code; they join the gate's compiled list (`explorations/compile-ladder/gate/suite-compiled.tsv:80`, `:225`). Default: as landed.
- C.reserved.1: the team's `ProjectFortress/compiler_tests/Compiled7.PatternMatching.a.fss:30`, `(x, y) => println x`, is refused by the disambiguator on both paths, `x` naming no type (R-1064, item 592); respelled `(x: ZZ32, y: ZZ32) => println x`, its printed `x` kept. Default: as landed.
- C.reserved.2: `ProjectFortress/tests/TypecaseTupleArmMixedBinderWalk.fss:7`, `:13` (R-1065's reproducer), `(first, ZZ32) => first` and `(first, second) => (second, first)`, refused for the same reason; respelled with typed binders, `(first: Any, ZZ32)` and `(first: Any, second: Any)`, both assertions kept. Default: as landed.
- C.reserved.3: `ProjectFortress/compiler_tests/LiteralTypeUnwritable.fss:6`, `echo(x: RadixPointNumeral[\2, 1, 10, 5\])`, a numeral type as a function's parameter type, now refused, 'RadixPointNumeral can be written as a parameter's type only of a coercion or an operator.' (item 463), pinned in `XXXLiteralTypeUnwritable.test:4`, where the base pinned it accepted. Default: as landed.
- H.reserved.1: the team's `ProjectFortress/tests/maybeTest.fss:21-22` and `naturalsTest.fss:21-22`, `if` on a `Maybe` without a binding, now refused by walk, 'If clause did not return boolean' (R-746, item 631); respelled `if r <- a` and `if r <- b`, the values they check kept. Default: as landed.
- H.reserved.2: the team demo `ProjectFortress/demos/tennisRanking.fss`, `if database.member(...)` on a `Maybe` without a binding at `:382-383` and `:469-472`, stopped by walk on the merged tree, 'If clause did not return boolean, but Just[\Player\]' (R-746, item 631); respelled by the gather `if database.member(...).holds`, in `358f9dbc87`, and reaching its end again. Default: as landed.
- A.reserved.1: `SpecData/examples/basic/Trait.Method.e.fss`, refused on the compiled path on the base, 'Missing parameter type for reaction', is accepted on the merged tree (`bin/fortress typecheck`, no error, rc 0), by rung C's rule, which A's text states (`Specification/basic/traits.tex:695-716`); under walk it runs on both. Default: as landed.

## Items for the curator, and where each is in `PLAN.md`

Of the 38 items, two are a fork and an ask, filed under "Off the path, parked", in "Climb batch 39d, listed for his review" (`PLAN.md:358`). The others are settled fixes. Each was read against its ledger row, POSITIONS, FACTS and the text before it was routed. Each settled fix that owes work has a clause on phase 4's list "Beside the steps" (the list for the batch after, as "Where we stand", "Next", names it, climb batch 40 taking from it), on its area's line: "The checker:" (`PLAN.md:91`), "Walk:" (`:92`), "The code generator:" (`:93`), or the new "The specification" line (`:96`), each clause opening "Climb batch 39d's gather adds" or "From its rung X (same record)".

| Id | Kind | Settled by, or section | Where |
|---|---|---|---|
| E.worker.1, E.skeptic.1 | settled fix | his word of 15:07:33 UTC on 2026-12-09 for R-996, and R-996's new line | "The code generator:" line, "from its rung E ...: R-996's remaining orders" |
| E.worker.2 | settled fix, done | `Specification/basic/expressions/atomic.tex`, "Atomic Expressions", and the triage's item 562 | done in `7e658f5aff` (rung H's late exit, the promotion of `tests/LateExitDiscardsAtomicWalk.fss`), R-1403 closed in `055b881ef3` |
| E.worker.3, E.skeptic.2 | settled fix | P-151 and P-45, as for R-1389 | already on "The code generator:" line, climb batch 39c's clause "R-1389, an object's two generic dotted methods"; the gather adds "with R-1389's clause above, R-1212's naming of a generic method by its bound-bearing header" |
| E.skeptic.3 | settled fix | `Specification/basic/declarations.tex`, "Reach and Scope of Declarations" | "The checker:" line, "from its rung E: R-1404" |
| E.skeptic.4 | settled fix | `Specification/basic/objects.tex`, "Field Declarations" | "Walk:" line, "from its rung E: R-1405" |
| E.skeptic.5 | settled fix | P-175, a call counted by its function's work (`explorations/coordinator/CLIMB-BATCH-39.md:1265`) | "The code generator:" line, "R-987's count of a call of another component's function" |
| C.worker.1, C.skeptic.2 | settled fix | the triage's answer to items 34 and 461 (`explorations/reviews/review-queue-triage-2026-12-08.md:43`) | "The checker:" line, "From its rung C ...: R-1408" |
| C.worker.2, C.skeptic.3 | settled fix | P-174 | "Walk:" line, "From its rung C ...: R-1406" |
| C.worker.3, C.skeptic.4 | settled fix | P-151 | "The checker:" line, "R-1407, a dotted call of a conditionally inherited member's implementation" |
| C.worker.4, C.skeptic.6 | settled fix, done | the triage's answer to item 177 (`review-queue-triage-2026-12-08.md:31`) and rung A's rule for item 551 | done in `4068ffc2ad` (the gather's step 3: `Specification/basic/trait-parameters.tex:393-397`, `Specification/appendices/changes.tex:166-170`, `:186-191`, `:222-224`) and `4fb4cbd293` (rung A: `type-inference.tex`'s box and `revival-paramtype`); `literals.tex:291` and the two Rationale sentences of `changes.tex` record the decision of 8 November 2026 and stay true |
| C.skeptic.1 | settled fix | the triage's answer to item 551 (`review-queue-triage-2026-12-08.md:39`) | "The checker:" line, "R-405's object-expression case" |
| C.skeptic.5 | settled fix | P-151 | "The checker:" line, "R-773, a member's dotted call accepted where the condition fails" |
| H.worker.1, H.skeptic.1 | ask | reads the batch's fork H1 anew: the team's later checker (P-26) against its older walk test and the grammar | "Off the path, parked", "Climb batch 39d, listed for his review", "H.worker.1 and H.skeptic.1 of climb batch 39d's rung H, asked: an array literal's static arguments" (`PLAN.md:361`) |
| H.worker.2, H.skeptic.2 | settled fix, done | `fortress-repo` skill, `tests-writing.md`, "Promoting an XXX test" | done in `7e658f5aff` |
| H.worker.3, H.skeptic.3 | settled fix | `Specification/basic/objects.tex`, "Object Declarations", as item 599 is | "Walk:" line, "From its rung H ...: R-1409" |
| H.skeptic.4 | settled fix | `Specification/basic/expressions/type-annotation.tex`, "Type Assumption", and the triage's item 422 | "The checker:" line, "From its rung H ...: R-1411" |
| A.worker.1, A.skeptic.1 | fork | none on record: P-182 builds the cover for top-level functions; the team's 2012 check matches methods header for header | "Off the path, parked", "Climb batch 39d, listed for his review", "A.worker.1 and A.skeptic.1 of climb batch 39d's rung A, fork A1" (`PLAN.md:362`) |
| A.worker.2, A.skeptic.3 | settled fix | P-26 and the team's 2012 rule (`aadfc4befe`) | "The specification" line, "R-1417, the export section's sentence" |
| A.worker.3, A.skeptic.4 | settled fix | `Specification/basic/expressions/aggregate.tex`, "Array Expressions" | "Walk:" line, "From its rung A ...: R-1413"; "The checker:" line, "From its rung A ...: R-1415 ... and R-1416" |
| A.worker.4 | settled fix | `Specification/basic/traits.tex`, "Method Declarations" | "Walk:" line, "R-405's trait case under walk" |
| A.skeptic.5 | settled fix | `Specification/basic/traits.tex`, "Method Declarations", and the triage's item 551 | "Walk:" line, "R-405's trait case under walk", and "The checker:" line, "R-405's object-expression case" |
| A.worker.5, A.skeptic.6 | settled fix | the array expression's meeting rule (`aggregate.tex`, "Array Expressions") and the numerals audit's mechanism (`explorations/reviews/numeral-places-audit-2026-12-08.md:493-514`) | "The specification" line, "the list expression's element type" |
| A.worker.6, A.skeptic.7 | settled fix | the record's rows, left by fork X3 | "The specification" line, "R-1241 ... and R-1190" |
| A.skeptic.2 | settled fix | the triage's item 592 and `typecase.tex`, "Typecase Expressions" | "The checker:" line, "R-1418 with R-964" |
| E.reserved.1, C.reserved.1, C.reserved.2, C.reserved.3, H.reserved.1, H.reserved.2, A.reserved.1 | reserved points, not consequential | landed with their defaults | done in `cf04c3bed4`, `4068ffc2ad`, `7e658f5aff`, `358f9dbc87`; listed above, "The reserved points filed", for the landing's one line |
| gather.1, gather.2, gather.3 | form | left for the coordinator | below |

### The gather's own points

- gather.1, form: `explorations/coordinator/CLIMB-BATCH-39.md:1614`, "For the record-landing workflow", "After run 4", names F-459 for R-12 ("F-459 (H, R-12, among its limits)"), and the rung's section (`:1338`) and the brief do too; F-459 is "a place's declared type under walk" (`CLIMB-BATCH-39.md:563`) and names no row of this batch; R-12's entry is F-368 (`explorations/coordinator/FACTS.md`, F-368), which the gather rewrote, as rung H's record says.
- gather.2, form: `ledger.py close` still refuses a unit-test class under `ProjectFortress/src` as its `--test` (`explorations/coordinator/tools/ledger.py:542`); R-987 was closed with `--test none` and its reproducer cell then rewritten to `ProjectFortress/src/com/sun/fortress/compiler/codegen/ForkByWorkJUTest.java`, as R-641 was. `PLAN.md:192`, "Climb batch 39c's gather.1, for `coordinator/tools/ledger.py`", already holds the tool's repair; not written again.
- gather.3, form: `explorations/coordinator/PLAN.md:218` ("R-773 ... waits on his answer to review-queue item 177, where an object's value parameters fall under the condition (ask 8)") and `:228` ("R-773, with where an object's value parameters fall (review-queue item 177)") state item 177 open; the triage answered it (`explorations/reviews/review-queue-triage-2026-12-08.md:31`) and rung C built the answer (`4068ffc2ad`), so R-773 is now only the dotted call where the condition fails.

No text mismatch is left open (above), and no item of the gather's met the test of "Points to report" as a fork or an ask.

### Not put into `PLAN.md`

None unrouted. E.worker.3 and E.skeptic.2 were not written as a new entry, since climb batch 39c's clause on R-1389 holds the work (a pointer added); gather.1 to gather.3 are the coordinator's (below).

## Left for the coordinator

- The steps that `explorations/coordinator/CLIMB-BATCH-39.md`, "After the landing" (`:1600-1605`), leaves after this run: the ladder run again on the landed build (`explorations/compile-ladder/plan-38/probes/ladder.sh`), its count and walls reported to the curator; `PLAN.md`'s phase 4 line for run 4 (`PLAN.md:48`, "Climb batch 39d") and "Next" (`PLAN.md:12`); the review queue, consequential forks only, and after run 4 rung A's fork A1, which remained with both readings (filed here in `PLAN.md:362`, for the queue's entry); the post-batch review of run 4.
- The skill's sentences that the batch makes false, for the skill writer, which the batch does not edit (`.claude/` is not the gather's): the list "After run 4 (E, C, H)" of `CLIMB-BATCH-39.md:1626` (`references/compiler.md`, the bullets on R-890's `finally`, R-1041's `LabelExit`, R-1082's number type as a value, R-773's conditional extension and R-1064's tuple arm; `references/interpreter.md`, R-746's `Maybe` as an `if` condition; `references/revival-changes.md`, "Write every parameter type" and the `typecase` arm's undefined name), with rung H's record's words for two: `references/interpreter.md`, "How walk evaluates a program": "Walk takes a `Maybe` as an `if` condition, `Just` as true and `Nothing` as false. The checker takes only a `Boolean`, so write a `Boolean` condition (ledger R-746)." Walk now refuses a `Maybe` there, as the checker does. `references/revival-changes.md`, "Implementation limits": "Walk runs it, except in a method that implements an abstract one." Walk now runs such a method that an object declares, at the implemented declaration's types; one that a trait declares keeps `Any`, and an object that inherits it is still refused at load (R-405). And from rung C, the same section's "The compiled checker refuses a parameter without a type ... unless the exported api's declaration gives it": also unless the one abstract declaration that a trait's or object's method implements gives it (F-469); and "In a tuple arm, walk binds an undefined name to any element, with no message, so `(NoSuchType, ZZ32) =>` takes `("s", 3)` (R-1064). Check that each name in a tuple arm names a type.": both paths now refuse it, 'NoSuchType is undefined.'.
- gather.1, gather.2 and gather.3, forms (above).
- R-1410, an array literal's static arguments read by the checker as the whole list, a new row that stays open with no clause on the list for the batch after: its repair waits for the curator's answer to the ask filed under "Climb batch 39d, listed for his review" (`PLAN.md:361`); its expected failure `ProjectFortress/one_library_tests/XXXArrayLiteralElementTypeArgChecker.test` holds today's refusal.
- R-1414, walk's untyped literal of values none of whose types is narrowest, built at their join, a design limit of walk with no clause on the list for the batch after: walk instantiates a library array at a named type, and takes the checker's types only after the switch-over, so its home is phase 4's Q-walk line ("After the switch-over", `PLAN.md:83`), the coordinator's to add.
- Defects that a landed rung's REPORT.md or SKEPTIC.md gives as read in the code with no run that shows it: `grep -n "no run shows it"` prints nothing in the four rungs' files. Read in the same way, in other words:
  - E (its `SKEPTIC.md`, "Where the skeptic differs from the worker's account", last item): a compiled `finally` clause that throws while an exception escapes now runs, and the text chains the earlier exception to the new one (`Specification/basic/expressions/try.tex`, "Try Expressions"; `exceptions.tex`, "Chained Exceptions"), but neither library declares an exception's `chain` field (only `ForbiddenException(chain)`, `Library/CompilerLibrary.fss:211`), so no path chains it; "read, not measured". Probe owed: a compiled and a walk program whose `finally` clause throws while an exception escapes, catching the second and reading what it chains.
  - H (its `REPORT.md:117`): R-1384's cause, a function expression's numeral body not converted because `values/FunctionClosure.java:212` reads a declared return type only for an `FnDecl`, "read in the code, no run shows the cause"; the defect itself is shown by `tests/XXXNumeralAtFnExprReturnWalk.fss`. Probe owed: the same program with the function expression's body made a call of a typed function, which the reading predicts converts.

## PLAN.md and review-queue.md lines that name a closed row

Printed after `055b881ef3` by the brief's command (`N=12|746|770|876|890|891|941|987|1040|1041|1042|1064|1082|1349|1350|1403`); none is changed here, for the coordinator's pass at the landing:

- `explorations/coordinator/PLAN.md:89` (R-770): "Into climb batch 39, beside its target", "R-770 (item 636, reviewed): its expected-failure test becomes a test of the refusal, and note 2 of the export section is revised", stated as owed; rung A did it, and the export rule's sentence on methods is fork A1.
- `PLAN.md:91` (R-1350): the "The checker:" line, climb batch 39's gather's clause "R-1350, an object expression's field declared without a type, refused, 'Cannot handle (LValue ...'", stated as open.
- `PLAN.md:92` (R-12): the "Walk:" line, "R-12, an array literal's written static arguments, `[[\RR64\] 1 2 3]`, unread", with its test owed, stated as open.
- `PLAN.md:93` (R-890, R-891, R-1349, R-987): the "The code generator:" line, "R-890, R-891 and R-892, from climb batch 25's rung C" and climb batch 39's gather's clause "R-1349, an object's field initializer that reads a field declared before it dies when the object is built", stated as open; and this gather's clause "R-987's count of a call of another component's function", which names the closed row for the work its fix leaves.
- `PLAN.md:128` (R-770): phase 5, the code generator's gaps, "its checker sibling, R-770, is a gap of the specification's note 2", stated as open.
- `PLAN.md:142` (R-987): phase 6, "the analyzer's judgement of which calls are worth a task, with its two defects (R-987; review-queue item 501)", stated as open.
- `PLAN.md:222` (R-746, R-770): the other candidates of item 18, "open among them, ... R-746, ... R-770", stated as open.
- `PLAN.md:264` (R-746): a parked item, "Walk's `if` takes a `Maybe` clause as true or false ... Default: as built (F-239; R-746 for walk's departure)", which the triage answered (item 631) and rung H built the other way.
- `explorations/coordinator/review-queue.md:98` and `:99` (R-770): an item's cost and home (climb batch 36's fork K1), "R-770 stays open, since the export check still refuses its api", stated as open.
- `review-queue.md:481` (R-941): item 422, settled, "Fix for climb batch 39: R-941".
- `review-queue.md:497` (R-987): item 501, settled, "R-987 for the analyzer's two defects".
- `review-queue.md:503` (R-876): item 511, settled, "Fix for climb batch 39: R-876".
- `review-queue.md:510` (R-1040, R-1041, R-1042, R-890): item 562, settled, "Fix for climb batch 39: R-1040, R-1041, R-1042, R-890".
- `review-queue.md:514` (R-1064): item 592, settled, "Fix for climb batch 39: R-1064".
- `review-queue.md:517` (R-1082): item 599, settled, "Fix for climb batch 39: R-1082".
- `review-queue.md:523` (R-746): item 631, settled, "Fix for climb batch 39: R-746".
- `review-queue.md:606` (R-890): item 350, "R-890 holds the defect, with `XXXFinallyOnEscape.test`", stated as open, its test since promoted to `FinallyOnEscape.test`.
- `review-queue.md:909` (R-770): item 636, reviewed, R-770's refusal.

## Revival changes, for the skill writer

### Rung E, `rung-compiled-exits-tasks`: the code generator's exits, finally clauses and tasks, a field read in a later field and a dispatch method's order

**The change.**

- The team's code generator ran a `try`'s `finally` clause only after a normal completion or a taken `catch` (`CodeGen.forTry`, 2012 tree); the specification runs it after the `try` block and any `catch` or `forbid` clause, on an exit too (`Specification/basic/expressions/try.tex`, "Try Expressions"; `label.tex`, "Label and Exit"). The tree now runs it on every way out (`compiler_tests/FinallyOnEscape`, `TryFinallyNoCatch`). Reason: a measured failure, the log empty after an escape ('FAIL:   =/= finally').
- The team's walk offers every exit to a `try`'s `catch` clauses as the library's `LabelException` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:1318-1322` at a874948ac), so a `catch` of it takes an exit after its label block has completed; the commit of an enclosing `atomic` block on such an exit is the revival's (`interpreter/evaluator/tasks/FortressTaskRunner.java:133`, `e8b20935d5`), and rung H's late exit, a Fortress exception, discards the block's writes under walk too (R-1403). The team's code generator compiled no `label` or `exit` (F-373); the compiled path now throws `LabelException` after the label block has completed and discards the block's writes (`compiler_tests/ExitAfterLabelCompletedCompiled`). Reason: `atomic.tex`, "Atomic Expressions", retains writes only on an exit to an enclosing label.
- The team's run time left a task that ran inline as the worker's current task (`runtimeSystem/BaseTask.joinOrRun`, 2012 tree), so `drandom`'s values depended on the schedule; the tree restores it (`compiler_tests/DrandomScheduleFreeCompiled`). Reason: the team's pedigree comment (`runtimeSystem/BaseTask.java:57-61`) and the name `DeterministicRandom`; three base runs gave sums other than the schedule-free one.
- The team's parallelism analyzer counted a call by whether its function's declaration came before it (`ParallelismAnalyzer`, 2012 tree, its `forFnDeclOnly` removing a node, not a name); the tree counts it by the function's work, wherever declared (`compiler/codegen/ForkByWorkJUTest`). Reason: the analyzer's own intent, a function kept costly only where its body is (`forFnDeclOnly`), and the base's bytecode, which forked two calls of `x + 1` and not two calls of a loop.
- The team's code generator wrote a dispatch method's tests between excluding arms and a trait's forwarders in an order that followed the identity hashes (`OverloadSet.split`, `CodeGen.dumpMethodChaining`, 2012 tree); the tree writes one order (`DispatchOrderJUTest`, `ForwarderOrderJUTest`). Reason: two cold compiles of one source differed in bytes (14 of 241 prelude classes, 161 of 2,211 one-library classes on the base).

**Provenance.** The review queue's triage of 2026-12-08, items 562 (the specification's reading on exits, way 2a), 501 (P-175's joins; R-987 by P-180) and 511 (`drandom` a defect); R-1349 from climb batch 39 rung K, routed by run 2's review; R-996 at the curator's word of 15:07:33 UTC on 2026-12-09, "the very next one", read as run 4 by run 3's review; climb batch 39d, rung E.

### Rung C, `rung-checker-declarations-triage`: the checker's declarations that the triage settled, and an object expression's untyped field

**The change.**

- The team's compiled checker took an untyped method parameter as missing, 'Missing parameter type for xs', where the team's specification prints methods that leave out the types of the declaration they implement (`Specification-1.0-frozen/basic/objects.tex:224-231`, `Cons`'s `append(xs)`; `Specification-1.0-frozen/basic/traits.tex:536-544`). The tree now types such a parameter from the one abstract declaration of the method's name that it implements, at the instance its `extends` clause gives (`compiler_tests/MethodTypesFromImplementedCompiled`). Reason: the printed examples, and the checker's own copying of left-out types from the exported api (`ApiTypeExtractor`).
- The team's disambiguator rewrote a `typecase` arm with a name that names no type into a pattern binding that name over `Any` (`a874948ac:ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TypeDisambiguator.java:225-250, 365-380`), and the team's `compiler_tests/Compiled7.PatternMatching.a.fss:30` wrote `(x, y) => println x`. The tree reads every element of a tuple arm as a type and refuses one that names no type, 'NoSuchTypeHere is undefined.' (`tests/TypecaseTupleArmUndefinedNameRefusedWalk`, `compiler_tests/XXXTypecaseTupleArmUndefinedNameRefusedCompiled.test`); a binding is written with a typed binder, as `(x: ZZ32, y: ZZ32) =>`. Reason: the grammar's `TypecaseTypes` is a list of types (`Specification/basic/expressions/typecase.tex:66-71`), and an undefined name is a static error elsewhere; under the binding form `(NoSuchType, ZZ32) =>` took `("s", 3)`.
- The team's compiled path ran an object's body for a call whose type assumptions select an abstract declaration (`tag(O asif S, "d" asif String)` printed `d`), and the team's walk stopped with an internal error. The tree refuses such a call statically (`compiler_tests/XXXAsIfAbstractDeclarationRefused.test`). Reason: an assumption makes the assumed type the call's static and dynamic type (`Specification/basic/expressions/type-annotation.tex:45-53`), so the selected declaration's body is the one to run, and it has none.
- The team's compiler accepted a numeral type, then `IntLiteral`, as any parameter's type (the team's library tests declared `choose(b, lo: IntLiteral, hi: IntLiteral)`, deleted at a26e74f5c8). The tree's checker refuses a numeral type at a parameter of anything but a coercion or an operator (`compiler_tests/XXXNumeralTypeParameterRefused.test`). Reason: no numeral value exists at run time; a numeral type serves only a coercion's or an operator's parameter.
- The tree's checker refuses a size written as a static argument that the function reads as a value and that does not fit `ZZ32` (`compiler_tests/XXXSizeAsValueTooLargeRefused.test`), where the team's code generator compiled it and its run failed with a Java `Error`. Reason: a size used as a value converts as a numeral does, into `ZZ32`.
- An object's value parameters are checked without a conditional `extends` entry's condition, and an object expression's field without a type takes its initializer's type; both concern constructs that the team's checker did not build (conditional extension) or refused ('Cannot handle (LValue ...').

**Provenance.** The review queue's triage of 2026-12-08, its answers to items 177, 463, 599, 422, 551, 592, 34 and 461 (`explorations/reviews/review-queue-triage-2026-12-08.md:29-43`), and R-1350; P-151, P-174, P-40 with P-173; climb batch 39d, rung C.

### Rung H, `rung-walk-rules-triage`: walk's rules that the triage settled, and an array literal's written element type

**The change.**

- The team's walk took an `if` clause without a binding whose value is an object named `Just` as true and any other non-`Boolean` object as false (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:594-596` at a874948ac). The tree now refuses every non-`Boolean` clause, 'If clause did not return boolean' (`tests/IfMaybeClauseRefusedWalk`); a `Maybe` is tested by a binding, `if r <- b`. Reason: "Otherwise, the generator clause must be an expression of type Boolean" (`Specification/basic/expressions/if.tex:54`), and the 2012 restart's "it is a static error if the type of the expression does not conform to Boolean" (`Documentation/Specification/Prose/Language/Expressions/if.tick:43`).
- The team's walk offered an exit to a `try`'s catch clauses as the library's `LabelException` (`Evaluator.java:1318-1322` at a874948ac) and took at a label any exit of its name (`:623-630`). The tree passes an exit through every `catch`, running only `finally` clauses, takes it at the evaluation of its label block in which it was made, and throws `LabelException`, as an exception that a `catch` may take and that discards an atomic block's writes, only for an exit whose label block has completed (`tests/ExitThroughCatchWalk`, `tests/LabelEvaluationIdentityWalk`). Reason: an exit "completes abruptly", the label "completes normally" with its value, and the `finally` clauses "are run in order" on its way (`Specification/basic/expressions/label.tex:39-78`); the library names `LabelException` for "Exiting without an enclosing label block" (`Library/FortressLibrary.fss:2007`).
- The team's walk stopped with an internal error where a type assumption selected an abstract declaration (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/MethodClosure.java:88` at a874948ac). The tree raises a program error at the call that names the declaration (`tests/AsIfAbstractDeclarationRefusedWalk`). Reason: a type assumption gives the call both the static and the dynamic type assumed (`Specification/basic/expressions/type-annotation.tex:45-53`), so the abstract declaration has no body to run.
- The team's walk refused an object whose method leaves out the types of the abstract method that it implements, 'does not define an abstract method declared in type' (`values/Constructor.java:408` at a874948ac), typing the left-out parameter `Any` (`EvalType.java:169` at a874948ac). The tree takes the types from the one abstract declaration that the method implements, for a method that an object or an object expression declares (`tests/MethodTypesFromImplementedWalk`); a method that a trait declares, the shape of the Working Draft's `Enzyme`, still keeps `Any` (`tests/XXXTraitMethodTypesFromImplementedWalk`, R-405). Reason: the team's Working Draft prints this shape twice, `catalyze(reaction)` in `Enzyme` and `append(xs)` in `Cons` (`Specification-1.0-frozen/basic/traits.tex:536-544`, `objects.tex:224-231`), and its checker copies left-out types from the exported api in the same way.
- The team's walk answered a number type's zero for its name used as a value, as `x: Object = ZZ32` (`ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/ZZ32.java:33-35` at a874948ac). The tree refuses the reference, 'ZZ32 is a type of many values, not a value.' (`tests/NumberTypeAsValueRefusedWalk`). Reason: a singleton declaration declares a sole object (`Specification/basic/objects.tex:212-217`), which a type of many values is not.
- The team's walk ignored an array literal's static arguments (`Evaluator.java:725` at a874948ac). The tree builds the literal at its one written type argument (`tests/ArrayLiteralStaticArgsWalk`). Reason: the grammar gives an array expression static arguments (`Specification/basic/expressions/aggregate.tex:27`), the team's walk test writes the element type there (`ProjectFortress/tests/explicitStaticArgsToAggregates.fss:19`); the team's checker reads them as the array type's whole list (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala:829`, `:917` at a874948ac), and refuses the one-argument form.

**Provenance.** The review queue's triage of 2026-12-08: item 631 (the if clause), item 562, way 2a (exits), item 422 (type assumption), item 551 (left-out method types), item 599 (number types as values); for the array literal, the batch's fork H1 on R-12, from run 2's review; climb batch 39d, rung H.

### Rung A, `rung-spec-triage-export`: the specification

**The change.**

- The team's export section held a draft note (`Specification-1.0-frozen/basic/components/source-code.tex:429`) that a trait with a `comprises` clause has a concrete method where all its immediate subtraits do, so that its api need not declare the method abstract. The tree's specification now says that a method declaration without a body does not satisfy an exported method declaration that is not abstract (`Specification/basic/components/source-code.tex`, "Export Statements"), and the compiled export check refuses such a component (`compiler_tests/XXXApiFunctionalMethodOfComprisedObject.test`). Reason: the team's compiled export check enforced `abstract` from 2012 (`9f26d81d64`, "Bug fix: enforcement of abstract"), and the team then wrote `abstract` on the api wherever a component's method had no body (`aadfc4befe`); the note was a hidden draft that no code built.
- The team's dispatch text (and the revival's earlier one) ran the declaration that the static call selected at the instance inferred for the call. The specification now runs every dispatched declaration, that one included, at the intersection of the upper bounds that the dynamic argument types and the call's static type place on each type parameter (`Specification/basic/overloading.tex`, "Overloading Resolution"); neither path does yet where the value does not fix the parameter (`explorations/compile-ladder/rung-spec-triage-export/probes/ProbeDispatchInstanceStatic.fss`). Reason: the type group's POPL 2019 paper solves every call so (Park, Hong, Steele and Ryu, sections 5.2 and 5.4).
- The team's `typecase` grammar gave a clause types only (`Specification-1.0-frozen/basic/expressions/typecase.tex:66-71`); the team's parser, both paths and the library bind `x: T =>` and `(a: S, b: T) =>`. The specification now states the names (`typecase.tex`, "Typecase Expressions"; `explorations/compile-ladder/rung-spec-triage-export/probes/ProbeTypecaseClauseNames.fss`). Reason: the text and the implementation disagreed.
- The team's examples left out the types of the abstract methods that `Enzyme`'s `catalyze` and `Cons`'s methods implement (`Specification-1.0-frozen/basic/traits.tex:536-544`, `objects.tex:224-231`) and stated no rule. The specification now says that such a method takes its parameter types from the declaration it implements (`traits.tex`, "Method Declarations"). Reason: the team printed the shape; its checker already copied left-out types from an exported api (`ApiTypeExtractor`, 2009).
- The team's array expression had the union of its elements' types as its element type (`Specification-1.0-frozen/basic/expressions/aggregate.tex:132`). The specification now gives the declared element type at a typed place, the narrowest type the elements convert into elsewhere, and the union only where none is narrowest (`aggregate.tex`, "Array Expressions"; `explorations/compile-ladder/rung-spec-triage-export/probes/ProbeArrayLiteralElementType.fss`). Reason: a numeral's own type is no element type, and the elements meet as a type parameter's arguments do.

**Provenance.** The review queue's triage of 2026-12-08: "636 stands" (R-770), items 3, 593 and 551, and item 9 (the bound question); forks W1, N1 and A1 of `explorations/coordinator/CLIMB-BATCH-39.md`; P-26, P-48, P-95, P-173, P-182; climb batch 39d, rung A.
