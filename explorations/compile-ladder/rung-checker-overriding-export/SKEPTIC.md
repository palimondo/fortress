# Rung O of climb batch 38b: the skeptic's verdict

Head judged: `f2d2085e4` (the worker's third launch). Head after: the commit of this file. Two launches of the skeptic's role worked the rung. The first judged `cf5f6d4db`, fixed the object expression's setter check (`168a1c58e`) and approved (`2dcf8005d`); its account stands whole below, under "The first launch's review". The container was then rebuilt, the worker's third launch corrected `REPORT.md` and `record.md` (`f2d2085e4`, prose only), and this second launch judged that head. The branch carried `REPORT.md` and `record.md`, so the journal step wrote nothing. The first run's transcripts, which the rebuild took from `~/.claude`, survive in the transcript backup (`/home/user/fortress-transcripts-blinded`, branch `transcripts-blinded`, `projects/-home-user-fortress/925d7fbd-f14c-4f3f-96c6-199d3c5d929f/subagents/workflows/wf_cee35a67-7b3/`): the worker's first launch `agent-a9fe6a66faf9dc12b` (to 17:38:29 in the `fe616d40-a9c6-56d7-9da1-7168a172765d` session's folder of the same run, from 17:38:56 in this one), its second `agent-a3369d0fb2e35d21a`, and the first skeptic `agent-aceb491bae474d9dd`. I read them there.

## The second launch: what I checked

1. **The count stage and the checker's time**, the base build and the head one after the other in one session (`time explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`, the base from `/home/user/fortress-base38b`, the head from the rung's worktree, scratch in the worktree; 4 CPUs, Intel Xeon @ 2.10GHz, 2100 MHz, OpenJDK 25.0.4.1, `FORTRESS_THREADS=1`, under `nice -n 19`):

       base  dc5a8bd2c  load at start 0.03  real 1m34.982s
       head  f2d2085e4  load at start 1.14  real 1m41.931s

   Both tables read `#total 0`, `#locations 0`, `#crash none`; `diff` of the two prints nothing, and each equals the comparand `explorations/compile-ladder/climb-batch-38/gate/checker-count.txt`; the two `run.txt` files (34 lines each) are equal once each tree's and scratch's path is one word. This is the first count of the head's code, `168a1c58e`'s: the worker's stages and the first skeptic's count ran on `307d8a238`'s code. The worker's tables, read in its second launch's transcript: the count, '#total 0', '#locations 0', '#crash none', 'real 2m7.440s' (call `kZj2Vy`, 18:05:20); the distance, 'DISTANCE SAME   0', '#total 0', '#crash none' (`zgYr8j`, 18:23:55); both started (18:03:07, `s3jH6e`; 18:05:56, `dVQegj`) after its last edit of code (17:57:20, `BzAJEA`). `REPORT.md` names them as `307d8a238`'s, as the third launch corrected it. The times are the worker's and the first skeptic's in order of size (133.8 s and 127.4 s; 129.8 s and 151.8 s); no slowdown.

2. **Test first**, read in the backup. The worker's first launch echoed its seven `Expected failure:` lines and started `junit.sh base` over the seven tests at 17:38:15 (`ac6KJA`), which ended 'Tests run: 15,  Failures: 15,  Errors: 0' (`qXXZns`, 17:38:27), each failure the way its line named ('the return type of (Tn[\On\] & {On})->Number ... should be a subtype of the', 'Invalid overloading of f in trait G:', 'Saw failure, but did not satisfy typecheck_err_contains', 'emitDesc of type AND(A,B) failed', 'due to different method num'); its first build began at 17:39:51 (`Kxwsmf`). R-1107's typecheck form failed on the old code at 17:50:54 (`jwhsgB`). The last runs after the worker's last edit: `ant testQuick`, 'Tests run: 1925, Failures: 0', 'BUILD SUCCESSFUL' (`or4T18`, 18:23:31); `ant testOneLibrary`, 'Tests run: 75, Failures: 0' (`hgNBmt`). The first skeptic's test failed on the worker's head with its `Expected failure:` line (`J6dcmE`, 19:53:00: 'Saw wrong failure. typecheck', 'Tests run: 1,  Failures: 1') before its first edit (19:53:20, `xxGLqy`), and its `ant testQuick` after the fix read 'Tests run: 1926, Failures: 0, Errors: 0', 'BUILD SUCCESSFUL' (`M33bvS`, 20:15:02). The worker's third launch (`agent-a37716f755687f453`) built the head and ran the library order, and no test. Test first holds for every test of the rung.

3. **The diff**, line by line, against the section, `traits.tex`, "Method Declarations", P-146, P-157 and fork O1: as the first launch found (its item 3). `f2d2085e4` changes `REPORT.md` and `record.md` only. One reading of my own: an object expression's own receiver (`receiverOf`) is its `ObjectExprType`, which messages print as the trait it extends ('the return type of (T, ZZ32)->Number ... should be a subtype of the return type of (T, ZZ32)->ZZ32'), though the analyzer holds it below that trait only (`TypeAnalyzer.scala:318`, `removeSelf`); so a narrowing redeclaration is checked one way only, as `Sk2OeNarrow` shows. The message reads as two equal domains; no finding.

4. **Where the fixes belong**: as the first launch found (its item 4).

5. **The tests.** Each has one comment line in each file and is named by its topic. R-1097's row names the getter and "its dotted form, `g(): Number` beside `g(): ZZ32`" (`explorations/fortress-gap-ledger.md:645`), and the section closes it by the getter's test; the rung repairs the dotted form too (`declaredReceiverArrow` with `receiverOf`), but no gated test held it: correction 1.

6. **My programs**, under `timeout -k 5 120`: `bin/fortress typecheck P.fss` through `old-fortress.sh` on the base build and on the head, and walk on the head (the rung edits no walk code, so walk is the base's). None has mutable state; the rung's `objectExprChecked` and its finder's `scope` are the checker's own fields, not a program's, so no program ran at two thread counts.

   | program | old code | head | walk |
   |---|---|---|---|
   | `Sk2CompParamNarrow`: generic `Q[\T\] comprises { R[\T\] }`, `g(x: T): Q[\T\]` narrowed to `R[\T\]` in the object | 'the return type of ((Q[\T\] & {R[\T\]}), T)->Q[\T\] ... should be a subtype of the', rc 255 | rc 0 | `5`, `PASS` |
   | `Sk2SelfOwnStatic`: self-typed `h[\U\](x: U): Number` narrowed to `ZZ32` | 'the return type of [\U\]((Tg[\Og\] & {Og}), U)->Number ... should be a subtype of the' | rc 0 | `7`, `PASS` |
   | `Sk2SelfOwnStaticWiden`: the same widened | refused, '... [\U\]((Tg[\Og\] & {Og}), U)->ZZ32' | refused, 'the return type of [\U\](Og, U)->Number ... should be a subtype of the ... [\U\](Tg[\Og\], U)->ZZ32' | `7` |
   | `Sk2CondFunctional`: R-1107 with a functional method, `override f(self, x: ZZ32)` | 'Invalid overloading of f in trait G', 'Invalid override of f in trait G' | rc 0 | `G` |
   | `Sk2CondNumberBound`: `where { T extends Number }`, `override f(x: Number)` | the same two refusals | rc 0 | `G` |
   | `Sk2OeGenericOverrideWide`: an object expression in `mk[\T\]()`, `override f(x: Any)` over `f(x: T)` | rc 0 | rc 0 | `E` |
   | `Sk2OeGenericOverrideNothing`: the same with `override f(x: ZZ32)` | rc 0 | 'Invalid overloading of f in object expression', 'Invalid override of f in object expression' | `E` (R-693) |
   | `Sk2OeFunctionalOverrideNothing`: `override pick(self, x: String)` over `pick(self, x: ZZ32)` | rc 0 | 'Invalid override of pick in object expression' | 'Invalid override of rm$0$pick in *objectexpr_ObjectExpr' |
   | `Sk2OeFunctionalMeet` against `Sk2ObjFunctionalMeet`: `pick(self, x: Number)` beside the inherited `pick(self, x: ZZ32)` | rc 0 against 'Invalid overloading of pick in object Ob' | 'Invalid overloading of pick in object expression', as the named object | 'Invalid overloading of pick' for both |
   | `Sk2OeDuplicate`: two `m(x: ZZ32)` in one object expression | rc 0 | 'There are multiple declarations of m with the same parameter type: (ZZ32)' | refused at load, 'Overloading of m' |
   | `Sk2OeNarrow`, `Sk2OeNarrowTwoTraits`: a getter and a dotted method narrowed in an object expression | rc 0 | rc 0 | `4` |
   | `Sk2OeWidenDotted`: a dotted method widened in an object expression | rc 0 | 'For m, the return type of (T, ZZ32)->Number ... should be a subtype of the' | `4` |

   For the reserved points, each one program on both codes. The library: the count stage above, equal on both. A team test the checker now refuses or accepts: `fortress typecheck` from `ProjectFortress/` of the team's `tests/ObjectExprWithFunctionalMethod`, `objectCC_staticParams`, `objectTest8`, `LabelTest` and `exitType`, each whole output equal once the tree path is one word: 'SAME ObjectExprWithFunctionalMethod rc=0', 'SAME objectCC_staticParams rc=1', 'SAME objectTest8 rc=255'; none newly refused or accepted. A team test's pinned message: `XXX6h` (its whole setter message pinned by `compile_err_equals`, the check `168a1c58e` moved) and `XXXGetterReturnTypeNotSubtype` (`getterArrow`'s receiver, now `receiverOf`) print the same message at the same span on the old code ('Compiled6.h.fss:17:3-25: The parameter type of a setter must be the same as'; 'the return type of Oz->Number ... should be a subtype of the ... Tz[\Oz\]->Oz') and on the head, where both are 'Saw expected failure' (`XXX6h` is red on the old code only because its pinned path names the base build). A model line: none changes.

7. **Homes.** `Sk2OeWidenDotted` measures R-1097's dotted form, repaired by the rung: home 1, my test (correction 1). `Sk2OeGenericOverrideNothing` is run by walk and refused by the checker, which the text settles ("It is a static error if a declaration with the modifier override does not override any inherited declaration", `traits.tex`, "Method Declarations"; `T` is unbounded): R-693 holds it, with `tests/XXXOverrideObjectExpressionOverParamWalk.fss`. Every other program is judged alike on the two paths, or the old code's acceptance is the rung's repaired row.

8. **The ledger.** `ledger.py find --open` on "object expression override", "object expression getter", "object expression checker", "redeclares return type", "narrower return type", "where clause inherited" and "self-typed dotted" prints the rung's rows, R-693, R-1214, R-665, R-375, R-597, R-1266, R-834, R-1252 and R-1073, none of which holds a case of my programs beyond R-693's. R-770's whole new line kept `NEGATIVE-VERIFIED`, though its own case turns on the export section's note 2 against `apis.tex`'s "matching definition", as `REPORT.md` says ("accepted by the note and the section's text and refused by apis.tex's 'definition'") and the worker asks the curator: correction 2.

9. **The report.** Its five provenance lines open on what they claim (`traits.tex:673-684` the `override` paragraph; `fortress-gap-ledger.md:644`, `:646`, `:647`, `:587`, `:645`, `:620` the six rows; `OverloadingChecker.scala:225-235` `getterArrow`; `OverrideConditionalExtensionChecker.test:1-3` the typecheck; `AbstractDesugarer.java:42-45` the added `abstract`). Two ranges overran their member, `STypesUtil.scala:1701-1790` (`providedAndOverridden` ends at `:1781`) and `:1947-1960` (`allMethodsOfObjectExpr` ends at `:1958`), and "Whole tracks on the final code" named `307d8a238`'s runs: corrections 2 and 3. The three Appendix I passages are listed before and after, and the grep of the six rows prints nothing on the head. `record.md` names the four FACTS entries that name the rows (F-80, F-88, F-225, F-394; `grep` of FACTS finds no fifth) and the two sentences of the skill's `compiler.md`.

10. **Competing declarations.** `ObjectExpressionDottedReturnType` is declared nowhere else in the test folders or under `ProjectFortress/src/com/sun/fortress/`.

11. **Failure mode**: as the first launch found (its item 11).

## The second launch's corrections

1. **A test of R-1097's dotted form** (commit `95088e824`): `compiler_tests/ObjectExpressionDottedReturnType.fss` with `XXXObjectExpressionDottedReturnType.test` (`typecheck`, `typecheck_err_contains=should be a subtype of the`). Seen failing on the old code, the call echoing 'Expected failure: XXXObjectExpressionDottedReturnType red on the old code, 'Saw wrong failure. typecheck' ...':

       old-fortress.sh /home/user/fortress-base38b <tree>/tmp/old-caches junit <tree>/ProjectFortress/compiler_tests/XXXObjectExpressionDottedReturnType.test <tree>/.../XXX6h.test <tree>/.../XXXGetterReturnTypeNotSubtype.test
       . typecheck .../ObjectExpressionDottedReturnType
        Saw failure, but did not satisfy typecheck_err_contains; expected
       1) ProjectFortress/compiler_tests/ObjectExpressionDottedReturnType(...)AssertionFailedError: Saw wrong failure. typecheck
       Tests run: 3,  Failures: 2,  Errors: 0

   and passing on the head:

       ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh head ProjectFortress/compiler_tests XXXObjectExpressionDottedReturnType.test XXX6h.test XXXGetterReturnTypeNotSubtype.test XXXObjectExpressionGetterReturnType.test
       the return type of (T, ZZ32)->Number @ ProjectFortress/compiler_tests/ObjectExpressionDottedReturnType.fss:10:3-24 should be a subtype of the
        Saw expected failure
       OK (4 tests)

   Settled by R-1097's claim and notes, which name the dotted form (`explorations/fortress-gap-ledger.md:645`), and the record's rule for a repaired defect, an assertion in a gated test. `record.md` names it beside the getter's test.
2. **R-770's whole new line filed `CONTESTED`** (commit `5011159a5`). The template: "`NEGATIVE-VERIFIED`: the specification settles it" and "`CONTESTED`: unsettled; the notes say why" (`explorations/fortress-gap-ledger.md:15`, `:17`); the line's own case, a `comprises` trait whose listed types define the method, is accepted by `source-code.tex`'s note 2 and the section's text and refused by `apis.tex`'s "matching definition" (`REPORT.md:90`). Its notes now name that reading and the rules read against it, "Import Statements" among them; `ledger.py check --rows` passes the line (1,176 characters, notes 659). The same commit corrects the two code ranges.
3. **`REPORT.md`'s whole-suite run** (commit `73390d05e`): the head's code is `168a1c58e`'s, whose `ant testQuick` passed; `ant testOneLibrary` ran on `307d8a238` only.

No code changed, so nothing was built and no suite ran.

## Where I differ from the worker, and agree

- R-770's status, above. The worker's cause and its decision 6, the row reported not small, stand.
- R-1107 closed by a typecheck where the section asks a compile and a run (`explorations/coordinator/CLIMB-BATCH-38.md:832`): I agree with the worker and the first launch, the compile stopping at R-1106's wall; the question stays the curator's.
- Everything else as the first launch found.

## Points to report reached

The worker's and the first launch's, with: the count stage on the head's code equal to the comparand; my test `compiler_tests/ObjectExpressionDottedReturnType.fss` and `XXXObjectExpressionDottedReturnType.test`, in the section's test folder; R-770's new line `CONTESTED`; no team test or library line newly refused or accepted, and no team test's pinned message changed (item 6); no model line.

## Verdict

Approved. The rung is right with the first launch's fix and my corrections, each settled; nothing is contested.

---

## The first launch's review, as it committed it (head judged `cf5f6d4db`)

Head judged: `cf5f6d4db` (the worker's). Head after: the commit of this file. One launch of the skeptic's role worked the rung. The branch already carried the worker's `REPORT.md` and `record.md` (commit `cf5f6d4db`), so the journal step wrote nothing.

### What I checked

1. **The count stage and the checker's time**, run myself, the base build and the worker's head one after the other in one session (`time explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`, scratch in the rung's worktree, the base from `/home/user/fortress-base38b`, the head from the rung's worktree; 4 CPUs, Intel Xeon @ 2.10GHz, 2100 MHz, OpenJDK 25.0.4.1, `FORTRESS_THREADS=1`):

       base   dc5a8bd2c  load at start 2.36   real 2m9.786s
       change cf5f6d4db  load at start 7.40   real 2m31.829s   (another rung's build and library order ran beside it)

   Both tables read `#total 0`, `#locations 0`, `#crash none`; `diff` of the two tables prints nothing, and the two `run.txt` files (33 lines each) are equal once each tree's path and scratch path are replaced by one word. My two tables equal the worker's two, its base run of the first launch and its count stage on `307d8a238`, and the comparand `explorations/compile-ladder/climb-batch-38/gate/checker-count.txt`. The times are the worker's in order of size (its 133.8 s and 127.4 s); the change's 22 s more is load, not a finding. The worker's stages ran on the final code: its last edit of code is 17:57:20 (call `BzAJEA`), its build of it ended 17:58:52 (its log: 'BUILD SUCCESSFUL', 'Total time: 32 seconds'), the count stage started 18:03:07 (`s3jH6e`) and the distance stage 18:05:56 (`dVQegj`). The report's tables are those of the worker's head; my fix below came after them, and no stage ran on it.

2. **Test first**, in the two worker transcripts. The first launch echoed seven `Expected failure:` lines and ran `junit.sh base` over the seven tests at 17:38:15 (call `ac6KJA`, transcript `agent-a9fe6a66faf9dc12b`), on the seeded tree at `dc5a8bd2c` with the tests renamed; the run ended by 17:38:27 with 'Tests run: 15,  Failures: 15,  Errors: 0', each failure the way its line named (the meet's 'should be a subtype of the' for the two narrowing tests, 'Invalid overloading of f in trait G', 'Saw wrong failure. typecheck' for the two object-expression typecheck tests, 'emitDesc of type AND(A,B) failed' against the new key, the export check's 'due to different method num'). Its edit was first built at 17:39:51 (`Kxwsmf`). R-1107's test, rewritten to a typecheck, was seen failing on the old code with its own `Expected failure:` line at 17:50:54 (`jwhsgB`, 'Tests run: 1,  Failures: 1') and passing at 17:51:02 (`g11fXL`, 'OK (1 test)'). Every test's last run after the last change of code is `ant testQuick` 18:05:56-18:23:30, whose lines the report quotes; I read them in its log (`SelfTypedMethodNarrowedReturn` and `ComprisesDottedMethodNarrowedReturn` 'Passed', `OverrideConditionalExtensionChecker` 'OK', the five XXX tests, `XXXSelfTypedMethodWidenedReturn`, `XXXObjectExpressionOverrideNothing`, `XXXFunctionalMethodMeetObjectExpression`, `XXXObjectExpressionGetterReturnType` and `XXXOverloadConditionalExtensionChecker`, 'Saw expected failure'). The test files at the base run are those committed (`qjDEZU`, `bKg3dy`). Test first holds.

3. **The diff against the section, the specification and the decisions.** R-1094: `declaredReceiverArrow` reads a dotted method's receiver as the type that declares it, as `getterArrow` reads a getter's (F-394), only in `checkOverridingReturnType`; `toMethodArrows`, which the exclusion test reads, keeps the self type's meet, as P-146 and P-157 ask ("Only the overloading check's exclusion test reads `self` in a signature as `C[\X\] & X`"). R-1107: `providedAndOverridden` reads what a conditional `extends` entry brings under the entry's constraints on the checked type's static parameters, per entry, as fork O1 asks ("the overloading table reads an inherited declaration under its conditional extension's bound", `explorations/coordinator/CLIMB-BATCH-38.md:689`); an unconditional entry reads as before. R-1108, R-570, R-1097: each object expression of a component is visited with its index and the static parameters that enclose it. The three Appendix I passages come out whole and each paragraph reads on from the sentence before the cut (`Specification/appendices/changes.tex:4497`, `:4593`, `:6594` at the head). One gap: the visit ran only the part of the per-provider loop that the worker moved into `checkProvider`; the loop's setter check stayed with the named traits and objects (finding 1, fixed).

4. **Where the fixes belong.** Each is in the member the section names. `getterArrow` is the precedent for R-1094, and the one other reader of a dotted receiver, `toMethodArrows`, stays for the exclusion test (P-157). The object-expression finder follows `TypeHierarchyChecker.checkObjectExprComprises` (`TypeHierarchyChecker.scala:73-102`), and the index `IndexBuilder.buildObjectExprIndex`, which `impls/Misc.scala:375` already uses. The new overload `allMethodsOfObjectExpr(oi, analyzer)` repeats the loop of `gatherMethods` (`STypesUtil.scala:1655-1674`), which looks a type up in the trait table by name; sharing it would edit `gatherMethods`, which the section's list for `STypesUtil.scala` leaves out. `objectExprChecked` is a field set before a visit and reset after, the form of `typeAnalyzer` and `staticParamsInScope` around it. I made no trim.

5. **The tests.** Each exercises its row, has one comment line in each file, and is named by its topic. `OverrideConditionalExtensionChecker.fss` cited traits.tex, "sections 'Traits' and 'Method Declarations'"; "Traits" is the chapter, and the conditional extension's paragraph is `trait-parameters.tex`, section "Where Clauses" (`Specification/basic/trait-parameters.tex:390`): corrected (finding 2). I ran the rung's tests through `junit.sh` on the rung's build with my fix (below); each refusal reads against the text: an `override` over nothing (`traits.tex`, "Method Declarations", 'It is a static error if a declaration with the modifier override does not override any inherited declaration'), a pair with nothing at its meet (`overloading.tex`, "Meet Rule"), a widened getter (the Return Type Rule, `overloading.tex`, "Declarations with Static Parameters"), and NEW-O-1's refusal, which the XXX test pins as the defect: where `T extends ZZ32` holds, `f(x: T)` and `f(x: String)` exclude, and where it does not, `G` does not extend `A` (`trait-parameters.tex`, "Where Clauses"; walk prints `G`).

6. **My programs**, scratch of this role, each run by a script of mine: `bin/fortress typecheck P.fss` (or `compile` and `run`) on the rung's build and through `old-fortress.sh` on the base build, under `timeout -k 5 120`; walk on the rung's tree, whose walk the rung does not change. No program has mutable state, so none ran at two thread counts.

   | program | old code | rung's code (`cf5f6d4db`) | walk |
   |---|---|---|---|
   | `SkSelfParamNarrow`: self-typed `h(x: ZZ32): Number`, object narrows to `ZZ32`, compiled and run | 'the return type of ((Tp[\Op\] & {Op}), ZZ32)->Number ... should be a subtype of the' | `PASS`, rc 0 | |
   | `SkSelfSubtraitNarrow`: a self-typed subtrait narrows, the object narrows | refused, 'should be a subtype of the' | `PASS` | |
   | `SkSelfReturnsSelf`: `nxt(): Tq[\I\]` narrowed to `nxt(): Oq` | refused | `PASS` | |
   | `SkSelfParamWiden`, `SkComprisesUnrelated`: wider or unrelated return types | refused | refused, 'the return type of (Ow, ZZ32)->Number ... should be a subtype of the' | |
   | `SkCondOverWider`: `override f(x: Number)` under `where { T extends ZZ32 }` | 'Invalid override of f in trait G' | rc 0 | `G` |
   | `SkCondOverReturnWiden`: the override widens the return type | 'does not override any inherited declaration' | 'the return type of the overriding declaration (G[\T\], ZZ32)->Number ... should be a subtype of the' | |
   | `SkCondOverTwoLevels`: `H[\U\] extends G[\U\]`, `G` under the condition, `H` overrides | 'Invalid override of f in trait H' | the same | the same refusal at load |
   | `SkCondOverDiamond`: `G` reaches `A` through the conditional entry and through `C` | 'Invalid override of f in trait G' | the same | `G` |
   | `SkOeGenericOverNothing`: an object expression in a generic function overrides nothing | rc 0 | 'Invalid override of f in object expression' | |
   | `SkOeNested`, `SkOeTopVar`: an object expression in another's method, and at a top-level variable | rc 0 | 'Invalid override of f in object expression' | |
   | `SkOeInTraitMethodBad`: an object expression in a generic trait's method widens a dotted method | rc 0 | 'the return type of (A[\T\], T)->Number ... should be a subtype of the' | `compiled` |
   | `SkOeValidOverride`, `SkOeInTraitMethod`, `SkOeFunctionalCovered`: valid | rc 0 | rc 0 | |
   | `SkOeSiblingDotted` against `SkObjSiblingDotted`: sibling dotted methods `m(): String`, `m(): ZZ32` | rc 0 against 'Invalid overloading of m in object Z' | 'Invalid overloading of m in object expression', as the named object | `compiled` (the object expression) |
   | `SkOeSetter` against `SkObjSetter`: a setter whose parameter type is not its getter's return type | rc 0 against 'The parameter type of a setter must be the same as' | rc 0 against the same refusal | `1` for both |
   | `SkOeAbstractUndefined` against `SkObjAbstractUndefined`: an inherited abstract method left without a body | rc 0 against 'has no concrete implementation in the object Ob' | the same | 'does not define an abstract method declared in type A' for both |
   | `SkApiNoObj`, `SkApiComprises`, `SkApiAbstract` (R-770) | 'due to different method numa', the same for `numb`, rc 0 | the same | |

   Of the team's tests of `ProjectFortress/tests/` with an object expression (17 files: `grep -l 'object extends\|= object\b' tests/*.fss`, of them those with the team's copyright), `fortress typecheck` from `ProjectFortress/` prints the same on the base (through `old-fortress.sh`) and on the head after my fix, each file's whole output equal once the tree paths are replaced: 'SAME LabelTest rc=255', 'SAME objectCC_staticParams rc=1', 'SAME objectTest7 rc=0', 17 lines 'SAME'.

7. **Homes.** The rows fixed have their tests (home 1). R-1106's note, NEW-O-1 and R-770 are as the report gives them. My programs measured three things the record lacks: the setter check (fixed, home 1, finding 1); an object expression that leaves an inherited abstract method without a body, which the checker passes on both codes and walk refuses (NEW-O-2, home 3, row only: no compiled test is green while the checker accepts it, and a compile stops first at R-375's wall); and walk's acceptance of a setter whose parameter type is not its getter's return type, which the checker refuses (NEW-O-3, CONTESTED, row only). `SkCondOverDiamond` differs between the paths on both codes: the checker's refusal follows the worker's per-entry reading (decision 2), under which `G` still inherits `A`'s `f(x: T)` through `C`, and walk's acceptance is R-1214's mechanism (walk counts an inherited declaration whose parameter types name a static parameter as possibly overridden, `values/Constructor.java`, `boundsUnread`); no new row. `SkCondOverTwoLevels` is refused by both paths on both codes.

8. **The ledger.** `ledger.py find --open` on "conditional extension", "conditional overloading", "object expression", "export abstract", "comprises export", "setter": R-1240 and R-1252 read conditional parents elsewhere and do not hold NEW-O-1's pair; R-769 is the export check of a function, not a method, so no open row holds R-770's widened claim; no row holds the setter check or the object expression's abstract method. The worker's three lines pass `ledger.py check --rows` but for NEW-O-1's number, and so do my two. R-770's new line widens its claim to a method left without a body in any component trait; `find --open` on its new words prints no row that holds that case.

9. **The report.** The five provenance lines open on what they claim (`OverloadingChecker.scala:225-235` is `getterArrow`, `TypeHierarchyChecker.scala:73-102` the object-expression finder, `STypesUtil.scala:1655-1674` `gatherMethods`, `AbstractDesugarer.java:42-45` the added `abstract`, `OverrideConditionalExtensionChecker.test:1-3` the typecheck). The three Appendix I passages are listed before and after. The FACTS sentences quoted in `record.md` (F-225, F-394, F-88, F-80) are the ones that name the rows, and the skill's two sentences of `compiler.md`, "The checker's gaps", are named. My fix moved the lines of `OverloadingChecker.scala` past `:471`; the report's and the record's citations of them now name the head's lines.

10. **Competing declarations.** None of the test components' names, nor `declaredReceiverArrow`, `objectExprChecked`, `receiverOf`, `checkProvider`, `objectExpressions`, `heldFor` or my `checkSetters`, is declared elsewhere in the two test corpora or under `ProjectFortress/src/com/sun/fortress/`; `allMethodsOfObjectExpr` gains an overload beside the one `AbstractMethodChecker` calls, on another parameter type.

11. **Failure mode.** `receiverOf` turns the crash 'Not in the trait table: <object expression>' (the worker's 17:56 run) into a reading of the object expression's own receiver as its methods' self type, which `IndexBuilder.buildObjectExprIndex` takes from the expression (`obj.getSelfType`, `IndexBuilder.scala:216`), and which my programs show judged as a named object's type is; `heldFor` leaves a condition on a type that is not a static parameter of the checked type unread, as `TypeAnalyzer.condition` does for the code generator's analyzer. Neither hides an error that the base reported.

### Findings and fixes

1. **Defect, fixed: an object expression's setter was not checked against its getter.** The per-provider loop checks, for a named trait or object, that a setter's parameter type is its getter's return type (the team's `compiler_tests/XXX6h.test` pins the message). The rung's visit of an object expression ran only `checkProvider`, so `SkOeSetter` passed `fortress typecheck` on the rung's code (rc 0) where `SkObjSetter` is refused. Settled by the rung's section, step 3, "visit each object expression of the unit as a provider too" (`explorations/coordinator/CLIMB-BATCH-38.md:833`), and fork O1, "each object expression is checked as a provider, as a named object is" (`:689`). Ways: the loop's setter check moved, unchanged, into `checkSetters`, which both visits call (taken); a copy of it in the object-expression visit (not taken: two copies of one check); the check inside `checkProvider`, which takes no index for a named type (not taken: a parameter more for the one check). The test, `compiler_tests/ObjectExpressionSetterGetterType.fss` with `XXXObjectExpressionSetterGetterType.test` (typecheck, `typecheck_err_contains=The parameter type of a setter must be`), seen failing on the worker's head before my edit, the call echoing 'Expected failure: XXXObjectExpressionSetterGetterType red on the worker's head cf5f6d4db, 'Saw wrong failure. typecheck'...':

       ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh head ProjectFortress/compiler_tests XXXObjectExpressionSetterGetterType.test
        Saw failure, but did not satisfy typecheck_err_contains; expected
       1) ProjectFortress/compiler_tests/ObjectExpressionSetterGetterType(...)AssertionFailedError: Saw wrong failure. typecheck
       Tests run: 1,  Failures: 1,  Errors: 0

   and passing after the build (`ant compileAll`, 'BUILD SUCCESSFUL', then the library order), with the rung's tests and the team's `XXX6h`:

       ONE_JVM=1 .../junit.sh fix ProjectFortress/compiler_tests XXXObjectExpressionSetterGetterType.test ... XXX6h.test
       . typecheck ProjectFortress/compiler_tests/ObjectExpressionSetterGetterType ...ObjectExpressionSetterGetterType.fss:10:3-22:
           The parameter type of a setter must be the same as
        Saw expected failure
       OK (14 tests)

   Commit `168a1c58e`. The whole suite the fix reaches, `ant testQuick`, once, after my last change of code (the code of `168a1c58e`, which the head keeps; 19:55-20:15), with my test and the team's among them ('typecheck .../ObjectExpressionSetterGetterType  Saw expected failure', 'compile .../Compiled6.h  Saw expected failure'):

       ant testQuick     (in the background, its log in the worktree's scratch)
       [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0
       [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0
       [junit] Tests run: 1926, Failures: 0, Errors: 0, Skipped: 0
       BUILD SUCCESSFUL

   No count or distance stage ran after the fix (the brief); the gate's tables on the merged tree are the record.
2. **Correction: a test's citation.** `OverrideConditionalExtensionChecker.fss` now cites `trait-parameters.tex`, section "Where Clauses", beside traits.tex's "Method Declarations" (commit `cefbe38fa`).
3. **Correction: the record.** `record.md`'s finding 3, its FACTS hand-over and its Revival change section name the setter check and its test; NEW-O-2 and NEW-O-3 join its rows for the gather; the citations of `OverloadingChecker.scala` that my fix moved name the head's lines in `REPORT.md` and `record.md` (commit `ca96a6564`); its handover names my fix and rows (commit `5b19a30c2`).

### Where I differ from the worker, and agree

- R-1107's test is a typecheck, not the section's "compile that passes, with a run where it links" (`CLIMB-BATCH-38.md:832`). Fork X3 reports a row "not small" where "its test cannot be written as the section gives it" (`:684`). The worker closes R-1107 anyway, since the compile's stop is R-1106's wall and the typecheck asserts the row's claim whole (decision 1; precedent `compiler_tests/ComprisesWhereOverrideChecker.test`). I agree, and put the reading to the curator; I changed nothing.
- R-770 not small: my programs confirm the worker's cause. `SkApiNoObj` (a trait method left without a body, no object, no `comprises` clause) is refused on both codes with the row's message, and `SkApiAbstract` (the api's declaration `abstract`) passes on both. The repair turns on `source-code.tex`'s note 2 against `apis.tex`'s "matching definition", as the worker says.
- The per-entry reading of R-1107 (decision 2) leaves `SkCondOverDiamond` refused as on the base, where walk runs it. No decision on record says whether a conditional entry's bound holds for a declaration that an unconditional entry also brings; walk's acceptance there is R-1214's mechanism.
- No other finding against the change: the R-1094 and R-1107 programs that the specification accepts type check (and compile and run, where the code generator can: R-1106 stops the conditional ones), those it refuses stay refused, and every object expression form I wrote is judged as its named object is, but for the abstract-method check, which is outside the section's files (NEW-O-2).

### Points to report reached

The worker's seven, with: my fix's member, `OverloadingChecker.checkSetters` (`OverloadingChecker.scala:503-522`), a file the section names; a test of mine, `compiler_tests/ObjectExpressionSetterGetterType.fss` and `XXXObjectExpressionSetterGetterType.test`; no team test or library line newly refused or accepted (the 17 team object-expression tests print the same on both codes, the count stage's tables are equal, `ant testQuick` passes); no team test's pinned message changed (the team's `XXX6h` stays green on the head, with its `compile_err_equals`); no model line.

### Verdict

Approved. The rung is right with my fix, which its section and fork O1 settle; nothing is contested.
