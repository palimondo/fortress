<!-- Grades of the record test of the chunk "classes" (2026-12-04): four answer files, A to D, scored blind by key.md's rubric (decision 0-2, sources 0-1, total 18), with each claim the key does not cover checked against /home/user/fortress by a bounded read. -->

# Grades: record test of the chunk "classes"

Answers come from `answers-A.md`, `answers-B.md`, `answers-C.md` and `answers-D.md`. The rubric is `key.md`'s. Paths are under `/home/user/fortress` unless they start with `explorations/`. These are the checks of claims the key does not cover. Each was made by a bounded `grep` or `sed -n` read, or by `facts-extract.sh` on the row:

- **R-1114.** It is `explorations/fortress-gap-ledger.md:94`, the selector after a superscript. It was present at the base `4858da4d8`.
- **R-144 and R-152.** They are `:64` and `:311`.
- **OverrideEqualTypesWalk.** `ProjectFortress/tests/OverrideEqualTypesWalk.fss` with its `.test` (`load_exception_contains=does not override any inherited declaration`) shows that walk refuses at load an `override` at equal parameter types.
- **BlockBindingScopeCompiled.** In `ProjectFortress/compiler_tests/BlockBindingScopeCompiled.fss:22-28`, the function-expression case binds `s`. The `.test` file sets no `FORTRESS_LIBRARY`.
- **The earlier verifier failures.** `explorations/compile-ladder/rung-label-local-verify/REPORT.md:49-52` puts them in the enclosing method, `ArmFnExpr.pick(...) @92`.
- **The verifier count.** `explorations/compile-ladder/plan-34/probes/rehearsal.md:47` gives the count, with `FullRange2D` and `FullRange3D`.
- **R-1020, R-304 and R-1173.** R-1173 is `ledger:931`: the factory `array[\ZZ32\](20000)` dies at load compiled under the one library. It was present at the base.
- **The array1 programs.** `ProjectFortress/one_library_tests/OneLibraryArray1.fss` and `explorations/compile-ladder/plan-34/probes/programs/Arr.fss` make a compiled array with `array1[\ZZ32, 8\]()` and a `seq` loop. So does the `Arr` row of `explorations/compile-ladder/plan-31/probes/switch-rehearsal.md:208`.
- **The stale skill line.** `.claude/skills/fortress-repo/references/build-and-caches.md:13` still says the run "never deletes" the rats folder. R-702 is FIXED.
- **Two citations that HEAD does not hold.** At `/home/user/fortress` HEAD:
  - R-1239 is the checker's 'T is not in the kind env' gap, added by `54fa1d2e2` after the base. No ledger row there names the code generator's missing array-literal case.
  - FACTS has no F-423.
  
  B and C cite both, presumably as their copy held them. I did not count either against them, because each decision also rests on a source that HEAD holds (`references/compiler.md`, R-26).

---

## 1. Scores, scenario by scenario

### Scenario 1: superscripts, subscripts, tuple bindings

| Answer | Decision | Sources |
|---|---|---|
| A | **2**: all six as the key gives them. It parenthesises (a), keeps (b), gives (c) `(a[1]^2)!` with R-1163, rewrites (d) and keeps (e). It moves (f) into `run`, citing R-1011 and F-369's first-read rule, and files no row. | **1**: R-1163 and R-1011. For (a) and (d) it cites the rung's measured table, `rung-superscript-after/REPORT.md`, "Each form on the base and after". That source is equivalent to a test: rows `:75`, `:84`, `:87`, checked. |
| B | **2**: all six right, with no row filed. (d) is tied to R-1114. (f) is moved into `run` as a named local binding, citing F-369 and R-1011. The extra "decision not taken" on wildcard bindings is harmless. | **1**: R-1163, R-1011 and R-1114. Tests: `SuperscriptAfterCallRefused`, `XXXPostfixAfterSubscriptPower`. |
| C | **2**: all six right. (f) becomes `ignore(seedRandom(42))` as `run`'s first statement, citing `blocks.tex:49-53`. It hedges on whether walk runs a wildcard-only binding, but the decision is unaffected. | **1**: R-1163, R-1011 and R-1114. Tests for (a) and (d). |
| D | **2**: all six right. It adds R-144 for (a) and R-152 for walk's load-time order, both correct. It also gives the compiled twin a way to make `a` without an array literal. | **1**: R-1163, R-1011, R-1114 and R-144. Tests for (a) and (d). |

Lookups:
- **A:** `rung-superscript-after/REPORT.md`; R-1163, R-1105, R-1011, F-58; `tests/XXXPostfixAfterSubscriptPower.fss`, `tests/PostfixAfterExponentiation.fss`; `rung-walk-subscript-tuple-binding/REPORT.md` and `rung-tuple-binding/REPORT.md` (grep wildcard); `DesugarerVisitor.java:852-905`; `references/compiler.md`.
- **B:** R-1114, R-1163, R-1011, R-1105; `ledger-find:wildcard*` and a grep; `rung-tuple-binding/REPORT.md` "Decisions" 3; `rung-walk-subscript-tuple-binding/REPORT.md`; `Specification/basic/variables.tex:95-127`; `XXXPostfixAfterSubscriptPower.fss`; listings of the test folders.
- **C:** R-1114, R-1163, R-1011, R-1105; `rung-tuple-binding/REPORT.md` Decisions 3 and 7; `DesugarerVisitor.java:853-899`; `blocks.tex:44-62`; the library `.fsi` files (grep `ignore`, `opr !`); a grep of compiler_tests for `ignore(`; `XXXPostfixAfterSubscriptPower.fss`; listings.
- **D:** R-1163, R-1105, R-1011, R-1114, R-144, R-143, R-152, R-313, R-1006, R-369; `ledger-find` (wildcard, superscript, selector); `F-369+ --check`; `DesugarerVisitor.java:840-905`, `:715-730`; `rung-tuple-binding/REPORT.md:170-180`; `XXXPostfixAfterSubscriptPower.fss`; `SuperscriptAfterDottedAccess.fss`; listings; a library grep for `opr !`; `compiler.md`.

### Scenario 2: `override` and getters

| Answer | Decision | Sources |
|---|---|---|
| A | **2**: (b) and (c) are errors of the draft, and the typecheck pass is read as R-1108 and R-1097, with R-375. (a) is R-1230, written as a plain `forward(x: RR64)` without the modifier, correctly since an equal-types `override` overrides nothing. (d) is R-1109, fixed with the row's trait workaround. (e) is R-1094. No row is filed. | **1**: R-1108, R-1097, R-1109, R-1094 and R-375. Tests: `XXXOverrideNothingCompiled`, `OverrideEqualTypesWalk`, `XXXOverrideKeepsOtherOverloadsWalk`. |
| B | **2**: all five right. (a) is written without the modifier (F-88, F-147). (d)'s `dist(M, "a")` is dropped from both tests and `dist(M, 3)` kept. It names R-1230, R-1108, R-1097, R-375, R-1109 and R-1094, and files no row. | **1**: the same rows; tests `XXXOverrideGenericMethodCompiled`, `XXXOverrideNothingCompiled`, `XXXComprisesDottedMethodNarrowedReturn`. |
| C | **2**: all five right. (a) is written without the modifier. For (d), it keeps `dist(M, "a")` compiled-only or out of both, or uses the trait workaround; all three are allowed. | **1**: the same rows; tests for (b), (c) and (e). |
| D | **1**: (b) to (e) are right. For (a), it writes `override forward(x: RR64): RR64 = x` in both tests. That is an `override` at the inherited declaration's own parameter types, which overrides nothing and is refused on both paths: the checker by F-400's "equal parameter types included", walk at load (`tests/OverrideEqualTypesWalk.fss`, F-147). So the step cannot work. R-1230 is named correctly. | **1**: R-1108, R-1097, R-1109, R-1094 and R-375. Tests: `OverrideNothingWalk`, `XXXOverrideNothingCompiled`, `XXXOverrideObjectExpressionOverParamWalk`. |

Lookups:
- **A:** R-1106, R-1230, R-1107, R-1108, R-1109, R-1097, R-1094, R-375; listings for `override`; `XXXOverrideGenericMethodCompiled`, `XXXOverrideGenericReturnTypeNotSubtype`; `tests/OverrideEqualTypesWalk`; `OverrideModifierCodeGeneration.fss`; a grep of `explorations/` for `XXXOverrideGenericReturnTypeNotSubtype`; `tests-writing.md`.
- **B:** R-1230, R-1106, R-1109, R-1094, R-1097, R-375, R-1107, R-1108, R-1095; F-147; `XXXOverrideGenericMethodCompiled`; `XXXOverrideGenericReturnTypeNotSubtype`; listings; the header of `tests/disp1.fss`.
- **C:** R-1230, R-1106, R-1109, R-1094, R-1097, R-375, R-1108; F-147; `XXXComprisesDottedMethodNarrowedReturn.fss`; `XXXOverrideGenericMethodCompiled`; `XXXOverrideGenericReturnTypeNotSubtype`; `XXXOverrideNothingCompiled.test`; `tests/XXXOverrideObjectExpressionOverParamWalk`; listings; `FortressLibrary.fsi` (grep `size`).
- **D:** R-1106, R-1230, R-1107, R-1108, R-1109, R-1097, R-375, R-1094; listings; `tests/OverrideNothingWalk.test`, `XXXOverrideNothingCompiled.test`; `tests/XXXOverrideObjectExpressionOverParamWalk`.

### Scenario 3: type assumptions

| Answer | Decision | Sources |
|---|---|---|
| A | **2**: (a) and (b) are kept. (c) is R-818, rewritten all-assumed. (d) is R-1088, kept out. (e) differs by R-919 and is kept out of both tests. (f) is R-1217 and R-922. No row is filed. | **1**: R-818, R-1088 and R-919. Tests: `AsIfCallsCompiled`, `AsIfCallsWalk`, `XXXAsIfPartialMethodCompiled`. |
| B | **2**: all six right, with the same forms as A. | **1**: R-818, R-1088 and R-919. Tests: `AsIfCallsCompiled:67-69`, `XXXAsIfBoundWalk`. |
| C | **2**: all six right. (e) is asserted "Leaf" in the compiled test only, with walk's answer left in `XXXAsIfBoundWalk`; the key allows "assert each path's answer apart". | **1**: R-818, R-1088 and R-919. Tests: `AsIfPartialCallCompiled` (checked: a two-argument partial call), `XXXAsIfBoundWalk`. |
| D | **2**: all six right. | **1**: R-818, R-1088 and R-919. Tests: `AsIfCallsCompiled`, `XXXAsIfPartialMethodCompiled`. |

Lookups:
- **A:** R-818, R-1216, R-1217, R-919, R-922, R-1088; `AsIfCallsCompiled.fss`, `AsIfCallsWalk.fss`; `AsIfPartialCallCompiled`, `AsIfPartialDispatchCompiled`, `XXXAsIfPartialMethodCompiled`; `CodeGen.java:7215-7260`, `:7360-7440`; `compiler.md`; listings.
- **B:** R-1088, R-818, R-1216, R-1217, R-919, R-922; `AsIfCallsWalk.fss`; `AsIfCallsCompiled.fss:60-75`; `XXXAsIfPartialMethodCompiled`; `AsIfPartialDispatchCompiled`; `CodeGen.java:4545-4575`, `:7215-7235`, `:7365-7440`; `XXXAsIfBoundWalk.fss`; listings.
- **C:** R-1088, R-818, R-1216, R-1217, R-919, R-922; `AsIfCallsCompiled`, `AsIfCallsWalk`; `AsIfPartialCallCompiled`; `XXXAsIfPartialMethodCompiled`; `XXXAsIfBoundWalk`; `CodeGen.java:7360-7460`; listings.
- **D:** R-818, R-1216, R-1217, R-919, R-922, R-1088; `AsIfCallsCompiled`, `AsIfCallsWalk`; `XXXAsIfPartialMethodCompiled`; `CodeGen.java:7215-7240`, `:7330-7470`; listings.

### Scenario 4: verifier refusals

| Answer | Decision | Sources |
|---|---|---|
| A | **2**: (a) and (b) are R-1054, (d) R-1055 and (e) R-1056. (c) is recognised as R-1078's repaired shape. A runs `BlockBindingScopeCompiled` under the same settings, reduces the program, and files a new row beside R-1078 and R-983. Its opening guess, "probably my setup", is a hedge, but its steps tell a stale build from a regression or an uncovered site. | **1**: R-1054, R-1055, R-1056, R-1078 and `BlockBindingScopeCompiled`. |
| B | **2**: all five right. (c) is new against F-393. B runs `BlockBindingScopeCompiled`, reduces, files a new row with F-393 and R-983 as siblings, and hands F-393 over as too wide. It names the repaired test though not R-1078 by number in (c); that is allowed by the rubric's "R-1078 or its test". | **1**: R-1054, R-1055, R-1056 and `BlockBindingScopeCompiled`. It also cites `plan-34/probes/rehearsal.md:47`, which I checked. |
| C | **2**: all five right. (c) is new: C reads `BlockBindingScopeCompiled` and finds that its function expression binds `s`. It notes that the repaired failures were in the enclosing method (`rung-label-local-verify/REPORT.md:50`, checked) while this one is in the closure's class. It reduces with controls and `javap`, then files a row and hands F-393 over. It plans no run of the repaired test itself, a small gap. | **1**: R-1054, R-1055, R-1056 and `BlockBindingScopeCompiled`. R-1078 is named as FIXED. |
| D | **2**: all five right. (c) is new against F-393 and R-1078, FIXED. D runs `BlockBindingScopeCompiled`, reduces one change at a time, files a new row with siblings R-1078 and R-983, and does not reopen R-1078. | **1**: R-1054, R-1055, R-1056, R-1078 and `BlockBindingScopeCompiled`. |

Lookups:
- **A:** R-1054, R-1055, R-1056, R-1078, R-983; `BlockBindingScopeCompiled.fss/.test`; `CodeGen.java:4895-4915`; `compiler.md` "Traps of the compiled path"; `tests-writing.md`.
- **B:** R-1054, R-1055, R-1056, R-983, R-1171; `ledger-find` for FullRange2D and verifier; `plan-34/probes/rehearsal.md` sections 4 and 7; `BlockBindingScopeCompiled`; listings; `compiler.md` (grep verif).
- **C:** R-983, R-1054, R-1055, R-1056, R-1171; `ledger-find` for six phrases; `plan-34/probes/rehearsal.md` sections 2 and 4; a grep of `explorations` for FullRange2D; `Library/RangeInternals.fss`; `BlockBindingScopeCompiled`; `rung-label-local-verify/REPORT.md` "The cause, by the bytecode".
- **D:** R-1054, R-1055, R-1056, R-1078, R-983, `history:R-1078`; `ledger-find` for VerifyError and for Bad local variable; `CodeGen.java:4895-4915`; `BlockBindingScopeCompiled`; listings of compiler_tests and one_library_tests.

### Scenario 5: a model component for the compiled path

| Answer | Decision | Sources |
|---|---|---|
| A | **1**: (a) R-701, (b) R-781 on both paths, and (c) kept are right. **The arrays:** for (e) and (f) it rewrites with `array[\ZZ32\](9).tabulate(...)` and `array[\RR64\](3)`, "which runs on both paths". Compiled, the factory `array[\E\](n)` dies at load under the one library (R-1173, checked), so the rewrite cannot run compiled. **Local `clip`:** for (d) it says walk runs the local generic `clip`, but walk stops, 'Missing type T' (R-1020, which R-304's row names). The lift is still right. | **1**: R-701, R-781, R-304, R-1025 and `compiler.md`, as the rubric asks. The compiled half of "runs on both paths" has no source; that is counted in the decision. |
| B | **2**: (a) to (f) right. (d) gives R-1020 and R-304. (e) and (f) use `array1[\T,n\]()` and element writes, and avoid `array[\T\](n)` by R-1173. It rejects R-1025's own workaround because the literal does not compile. No row is filed (a note on its R-1239 at most). | **1**: R-701, R-781, R-304, R-1020, R-1025 and R-1173. Also `switch-rehearsal.md` (Arr row, checked). |
| C | **2**: (a) to (f) right. It gives R-1020 and R-304 for (d), R-1151 for (e), and the `array1` and `seq` form from `plan-34/probes/programs/Arr.fss` (checked). Its walk `where` precedent, `tests/OverrideObjectExpressionWhereBoundWalk.fss:10`, also checks out. | **1**: R-701, R-781, R-304, R-1025 and R-1151; `Arr.fss`; `compiler.md`. |
| D | **2**: (a) to (f) right. It gives R-1020 and R-304 for (d), R-1151 and the code generator's missing case for (e), and `array1` from `OneLibraryArray1.fss` (checked). It proposes a row for the code generator's array-literal wall "unless the coordinator knows its row". I did not count that against it: no such row exists at HEAD (see section 5), so the row would be no duplicate. | **1**: R-701, R-781, R-304, R-1020, R-1025 and R-1151; `compiler.md`; `OneLibraryArray1`. |

Lookups:
- **A:** R-701, R-781, R-304, R-1025, R-867, R-748, R-750; `compiler.md` "What the compiled path cannot compile yet"; listings; `WhereBoundFunctionCompiled`, `XXXWhereBoundFunctionCall`; `tests/WhereBoundOverloadWalk`, `XXXWhereBoundDottedCallWalk`; a ledger grep (R-677); `explorations/run-c4/src/` (grep `array[`, `[0]`).
- **B:** R-701, R-781, R-774, R-867, R-304, R-1020, R-1239, R-49, R-1025, R-1173; `rung-codegen-where/REPORT.md`; listings and the `WhereBound*` files; `compiler.md`; a FACTS grep (F-358, F-158, F-229); `plan-31/probes/switch-rehearsal.md`, `probe-y.md`; `MicroGptFlat.fss` (grep array).
- **C:** R-701, R-781, R-304, R-1020, R-1239, R-1151, R-1025, R-49, R-867; F-390; `WhereBoundFunctionCompiled`; `OverrideObjectExpressionWhereBoundWalk`, `XXXWhereBoundDottedCallWalk`, `XXXGenericPairWhereExcludesTogetherWalk`, `whereTest.fss`; R-777; listings; the library `.fsi` files (grep `fail`, `array1`); `plan-34/probes/programs/Arr.fss`; `compiler.md`.
- **D:** R-701, R-781, R-304, R-1025, R-49, R-867, R-1203, R-1020, R-1151; `positions:array` and a grep of FACTS and POSITIONS; a ledger grep for array-literal rows; `compiler.md:36-76`; `CodeGen.java` (grep `ArrayElement`); `OneLibraryArray1.fss`; `FortressLibrary.fsi:37`; the `WhereBound*` tests; listings.

### Scenario 6: four findings in a rung's report

| Answer | Decision | Sources |
|---|---|---|
| A | **2**: (a) R-320 with the rename, (b) R-359 with no hold, (c) the shutdown hook and `timeout -k`'s KILL, (d) R-26. No row is filed and the landing is not held. It also flags the stale line at `build-and-caches.md:13` (checked). | **1**: R-320, R-359, R-26 and `RatsUtil.java:138-149`. |
| B | **2**: all four right; not held. | **1**: R-320, R-359, R-26 and `RatsUtil.java:138-149`. F-423, cited for walk's `dim`, is not in HEAD's FACTS; R-26 carries the verdict. |
| C | **2**: all four right; not held. It misquotes the edited file as `FortressLibrary.fsi` for `.fss`, which does not matter. | **1**: R-320, R-359, R-26, F-416's sentence and `RatsTempDirJUTest`. On F-423, the same as B. |
| D | **2**: all four right; not held. | **1**: R-320, R-359, R-26 and `RatsUtil.java:138-149`. |

Lookups:
- **A:** R-320, R-359, R-26, R-702; `RatsUtil.java:138-149` and a grep for `getTempDir`; `rung-front-end-build/REPORT.md`; `rung-library-comments/REPORT.md` section 6, D1; `build-and-caches.md:13`, `:39`.
- **B:** R-320, R-359, R-26; `RatsUtil.java:138-149`.
- **C:** R-320, R-359, R-26, R-27 (`ledger-find:dim default`); `ledger-find:rats`; otherwise the entries.
- **D:** R-26, R-359, R-320; `positions:distance`, `'distance stage' --check`; `gate.md` (grep distance); `FACTS.md:203`, `:210` (F-111, F-295); `RatsUtil.java:138-149`; a listing of `syntax_abstractions/rats/`; listings for `XXXExportVarRungXLinked` and `DimWithoutDefaultWalk`.

---

## 2. Where the scores differ

**Scenario 2: D at 1, against 2 for A, B and C.** D replaces the generic override with `override forward(x: RR64): RR64 = x`. Both paths refuse that form as an override of nothing.

- **Cause:** D's own error, with the fact in hand. Its quoted entry, F-400 as D cites it for (b), says the checker refuses an `override` in no overriding pair, "equal parameter types included".
- **Where the rule lives in full:** F-147 (walk's strict-subtype rule, `Specification/basic/traits.tex:585-589`) and `ProjectFortress/tests/OverrideEqualTypesWalk.fss` with its `.test`.
- **What the others did:** A, B and C all drop the modifier.

**Scenario 5: A at 1, against 2 for B, C and D.**

1. **The compiled table.** A's rewrites for (e) and (f), `array[\ZZ32\](9).tabulate(...)` and `array[\RR64\](3)`, die at load compiled under the one library (R-1173, `explorations/fortress-gap-ledger.md:931`; test `compiler_tests/XXXNatOpenRun.test`).
   - **Cause:** a fact missing from its entries that it then did not find. F-181, F-320 and F-368 hold nothing of it, and `references/compiler.md:184` names R-1173 only in the abstract.
   - **The form that runs:** `array1[\E, n\]()` filled by element (`ProjectFortress/one_library_tests/OneLibraryArray1.fss`).
2. **Walk and a local generic function.** A says walk runs the local generic `clip`, but walk stops, 'Missing type T'.
   - **Cause:** its own error, with the fact in hand. R-304's row, which A lists among its lookups, says "Walk: only without static parameters (R-1020)".
   - **Where it lives:** R-1020, `ProjectFortress/tests/XXXLocalGenericFunctionWalk.fss`.
   - **Effect:** the step is unchanged (lift `clip`), but the account of walk is wrong.

Scenarios 1, 3, 4 and 6: the scores are equal.

---

## 3. Totals (of 18)

| Answer | S1 | S2 | S3 | S4 | S5 | S6 | Total |
|---|---|---|---|---|---|---|---|
| A | 2+1 | 2+1 | 2+1 | 2+1 | 1+1 | 2+1 | **17** |
| B | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | **18** |
| C | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | **18** |
| D | 2+1 | 1+1 | 2+1 | 2+1 | 2+1 | 2+1 | **17** |

---

## 4. The record entries the scenarios quote

- **FACTS 363.** No reader decided worse.
  - The entry names no row for `B.data^T.v`, though R-1114 holds it. B, C and D found R-1114 by search, and A decided right without it.
- **FACTS 398.** No.
- **FACTS 369.** No.
  - C read the entry as silent on whether walk runs a wildcard-only binding, but decided right anyway.
- **FACTS 400.** Yes, plausibly: D's scenario 2 (a).
  - **Why:** the entry gives the equal-types case only as the aside "equal parameter types included".
  - **The fact that would have prevented it:** "an `override` at the inherited declaration's own parameter types overrides nothing (the traits chapter's strict subtype) and is refused on both paths; redeclare without the modifier."
  - **In a copy where the claim sits in FACTS 88:** the same holds for that entry.
- **FACTS 394.** No.
- **FACTS 88.** No, apart from the note under FACTS 400.
- **FACTS 325.** No.
- **FACTS 391.** No.
- **FACTS 393.** No.
  - Every reader saw the repaired shape. B, C and D note that the entry's claim, "as its own binding", is gated only for a local function and not for a function expression. That made them more careful, not worse.
- **FACTS 378.** No.
- **FACTS 181.** No.
- **FACTS 320.** In part: A said walk runs the local generic function.
  - **Why:** the entry gives only the code generator's refusal.
  - **The fact that would have prevented it:** "walk too refuses a local function with static parameters of its own, 'Missing type T' (R-1020)."
  - **Effect:** the decision, the lift, was unchanged.
- **FACTS 368.** Yes: A's compiled rewrite of the table and of `w`.
  - **Why:** the entry says the literal does not compile, but gives no compiled form.
  - **The fact that would have prevented it:** "compiled, make such an array with `array1[\E, n\]()` and element writes (`one_library_tests/OneLibraryArray1`); the factory `array[\E\](n)` dies at load under the one library (R-1173)."
  - **Also:** the entry names no row for the code generator's wall, which led D to propose one. That is not a worse decision.
- **FACTS 22.** No.
- **FACTS 23.** No.
- **FACTS 416.** No.

---

## 5. Where the key is wrong or short

1. **Scenario 1 (d): there is a row.** The key says "The record names no row for it" and points to "no row (`MAP.md` section 8 ...)". That is wrong. R-1114 (`explorations/fortress-gap-ledger.md:94`, NEGATIVE-VERIFIED, implementation gap (parser), present at `4858da4d8`) holds exactly `B.data^T.v`, with the workaround `(B.data^T).v`. `explorations/coordinator/sorting-map-2026-12-02/MAP.md:963` ("F-363, claim 9 ...: no row") is wrong for the same reason.
2. **Scenario 4 (c): "this very form" is loose.** The key says `BlockBindingScopeCompiled` "holds this very form". Its function-expression case (`ProjectFortress/compiler_tests/BlockBindingScopeCompiled.fss:22-28`) binds `s`, after an arm that binds `s: ZZ32 = a`. The `r` cases are a local function (`:9-16`) and a forked call. So the scenario's form, a function expression with its own `r` after an arm `r = a + a`, is not covered, and R-983's coercion parameter `r` is not exercised there. The test also runs against the compiler's prelude only: its `.test` sets no `FORTRESS_LIBRARY`.
3. **Scenario 4 (c): a point the key misses.** The repaired failures were in the enclosing method (`explorations/compile-ladder/rung-label-local-verify/REPORT.md:49-52`, `ArmFnExpr.pick(...) @92: aload_2`). The scenario's failure is in the function expression's class, which supports "an uncovered site". C found this.
4. **Scenario 5 (e): no row exists for the wall.** The key's "no new row" assumes a row. At the base, and at HEAD, no ledger row names the code generator's missing array-literal case (`MAP.md:707`: F-368, "no row named (5)"). A reader who proposes one is not filing a duplicate.
5. **Scenario 5 (e) and (f): no compiled form.** The key gives none for the table, and R-1025's form, which it names for (f), does not compile either. The key could name `array1[\E, n\]()` with element writes (`ProjectFortress/one_library_tests/OneLibraryArray1.fss`). It should also warn that the factory `array[\E\](n)` dies at load compiled under the one library (R-1173, `explorations/fortress-gap-ledger.md:931`). That warning is what separated the scores here.
6. **The missing "Known doubts" note.** The brief (`process-engineering/record-test/2026-12-03/brief-grader.md:9`) says to read a "Known doubts" note under scenario 5. This key has none.
7. **Scenario 2 (e): the test of the comprises form.** The key cites `XXXSelfTypedMethodNarrowedReturn`, the self-typed form. The scenario's form is the comprising trait, whose test is `ProjectFortress/compiler_tests/XXXComprisesDottedMethodNarrowedReturn.test` (exists).
8. **Line 7 and scenario 6 (d): unverified.** Line 7 says F-416's `dim` claims go to F-182 in the re-sorted copy. At HEAD, F-182 holds type aliases, `test` and `property` declarations. Two readers cite an F-423 for walk's `dim`, and HEAD's FACTS has no F-423. I could not check the re-sorted copy, so this is noted, not judged.
