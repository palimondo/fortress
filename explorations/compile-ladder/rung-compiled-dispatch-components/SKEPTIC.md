# Skeptic of rung D, climb batch 38c: a compiled call's dispatch across components

Head judged: `d4d6a9c28e` (the worker's last commit). One launch of the skeptic worked the rung. The worker's `REPORT.md` and `record.md` were already on the branch (`d4d6a9c28e`), so the journal step wrote nothing.

Verdict: **approved**. The strike, the call's repair, the cover's return clause and the caller's arms are right. Step 4's dispatch was right for the calls the worker tested, and crashed or ran the wrong body at four shapes of call that the worker did not run. I fixed each one, test first. Each fix keeps the base's behaviour for that shape or gives walk's answer, and none is contested. Five cases that the dispatch still leaves unreached have rows (R-1306, R-1307, R-1308 and R-1310 in `record.md`), and so do two walk defects that my programs met (R-1309 and R-1311). Each of the seven has an `XXX` test.

## What I checked

1. **The stages.** The worker's tables equal its files: `diff tmp/count/base.txt tmp/rung-compiled-dispatch-components/checker-count-postedit.txt` prints nothing, and so does the diff against `explorations/compile-ladder/climb-batch-38b/gate/checker-count.txt`. `distance/compare.sh` against the gate's table prints `DISTANCE SAME   0`. The count stage and the distance stage started at 05:58:04Z and 06:01:02Z (calls `XB2cBP`, `1GANBa`), after the worker's last code build at 05:42:41Z (`KXZshE`, `f16a9be8e0`). I ran the count stage myself in one session: on the base build, then on the worker's head.
   - `base` (`/home/user/fortress-base38c`, load 2.58 at start): `real 1m25.982s`.
   - `change` (`d4d6a9c28e`, load 4.28 at start): `real 1m20.698s`.
   - The two tables are equal (`diff` prints nothing) and equal the worker's. The two `run.txt` files are equal once each tree path and scratch path is one word (34 lines).
   - The worker measured 71.1 s and 74.0 s, the same size.
   The report's tables are those of the worker's head. My fixes came after them, and I ran no stage after a fix, as the brief says.
2. **Test first.** I read each case in the worker's transcript.
   - Step 1: the rename was at 05:16:43 (`dUUuUY`). The run with its echoed `Expected failure:` line was at 05:16:55 (`k3iwhy`): 'NoSuchMethodError: ... println(fortress.FortressLibrary$Number)', 'Tests run: 18,  Failures: 1'. The `.fsi` edit came after, at 05:20:00 (`JGXMyb`).
   - Step 2: 05:24:21 (`i3TE97`), 'NoSuchMethodError: ... CoverWiderApi.pick(...FZZ32)', 'Tests run: 4,  Failures: 1'.
   - Steps 3 to 7: 05:26:35 (`db1FXt`), seven failures as echoed.
   - The first build was at 05:30:57 (`eKvWx2`).
   - `CoverWiderArm` was seen failing through `old-fortress.sh junit` at 05:38:55 (`ckAFfX`), '1 =/= 3; pick(b: Object = true)'. Its red run on the changed `XXX` test was at 05:38:13 (`74sWTJ`).
   - The passing runs are `ant testQuick` and `ant testOneLibrary` after the last code edit.
   The worker followed the order.
3. **The diff.**
   - The strike is six lines and nothing else.
   - The cover is one helper, `ExportChecker.uncoveredAbove`, read by both the check and the code generator.
   - With R-1266's clause and the Return Type Rule together, a plain covering declaration answers the covered one's return type. So the direct call's cast and the arm's cast run only where two equal types have different descriptors.
   - R-1265's condition, `callTargets == null`, keeps the renaming for a component's own sets (`Local` and `ForTraitOrObject` leave it null).
   - R-1257's "not small" is right: `CodeGen.java:4764` names the generic dispatch template, which also holds the plain declaration.
   - The defects are all in step 4's set, below.
4. **Precedent.** `forwardToPrincipal` and `castArmResultToRange` are the right precedents, and the worker followed both. My `forwardToMember` follows `forwardToPrincipal` line for line.
5. **The tests.** Each test exercises its row. Each file holds one comment line, and each citation names a file and a section. `fortress compile XXXExportCoverWiderReturn.fss` prints 'Missing declarations: {f(x:ZZ32):ZZ32 ...}', which `basic/components/source-code.tex`, "Export Statements", asks: each satisfying declaration's return type must be a subtype of the exported declaration's.
6. **My programs** (section "Differential programs" below).
7. **The three homes.** They are below, for every defect that I measured.
8. **The ledger.** `ledger.py find --open` on "caller's overload method", "cover", "another component", "varargs", "tuple parameter", "number of parameters" and "Return Type Rule". No open row holds one of my cases. R-1311 shares R-1147's mechanism and follows R-1267's precedent: one row for each rule broken.
9. **The report.** Its cited lines say what it claims; I opened each with `sed -n`. Two corrections:
   - section 11, which I changed: "read in the code; no run shows it" no longer holds, since my runs show the cases.
   - `record.md`'s after-text for Appendix I's sentence on a covered call overstated what the call reaches. I added its limits.
10. **Names.** Each test, api and member name that the rung or I added is declared once in the test folders and in `ProjectFortress/src/com/sun/fortress/`. Several private Scala methods are named `coveredBy`, each in its own object.
11. **The failure mode.**
    - R-1098's and R-1265's `NoSuchMethodError` become walk's values, which is right.
    - My first fix turns step 4's crash at a generic call back into the base's value, 'generic' where walk prints 'ZZ32'. R-1306 records it.
    - My third fix turns a `VerifyError` into 'varargs', which is walk's value too. The specification's answer is 'ZZ32', and R-1308 and R-1309 record it.

## The fixes

Each fix keeps the dispatch where the code generator can build it, and leaves the base's behaviour, or walk's, elsewhere.

1. **`984b73ce80`, a call whose chosen declaration takes static arguments, written or inferred, keeps the checker's set** (`STypesUtil.rewriteApplicand`).
   - The finding: step 4 added another component's plain `q(x: ZZ32)` below a generic `q[\T\](x: T)` chosen at `T = Object`. The caller's overload method then did not load:
     ```
     diff.sh p2 SkGenUse: OLD compiled 'generic' 'generic' 'ZZ32'; NEW compiled 'java.lang.Error: Unable to read serialized data for SkGenUse?$\=q{SkGenA...}'; walk 'ZZ32' 'generic' 'ZZ32'
     ```
   - The test: `compiler_tests/CrossComponentDispatchGeneric`. On the worker's head, `junit.sh sk-head` (07:01:26Z, its `Expected failure:` line echoed first) gives 'Unable to read serialized data for CrossComponentDispatchGeneric?$\=q{...', 'Tests run: 10,  Failures: 2'. After the fix, `junit.sh sk-fix` gives 'run ... CrossComponentDispatchGeneric ... Passed', 'OK (37 tests)'.
   - What settles it: the section keeps "The note's limits ...: a tuple parameter, a generic declaration, varargs and a functional method; report each that you do not reach" (`explorations/coordinator/CLIMB-BATCH-38.md:961`). The case left unreached is reported, as fork X3 asks (`:693`). Both values that the test asserts are walk's (P-181).
2. **`3d621e5823`, a call with a type assumption among its arguments keeps the checker's set** (`STypesUtil.assumesType`).
   - The finding: `choose(v asif S)` ran another component's `choose(v: V)`:
     ```
     diff.sh p5 SkAsIf: OLD compiled 'own body at S' x2; NEW compiled 'imported body at V' x2; walk 'own body at S' x2
     diff.sh p5 SkAsIf2: OLD compiled 'imported body at S' x2; NEW compiled 'imported body at V' x2; walk 'imported body at S' x2
     ```
   - The test: `compiler_tests/CrossComponentDispatchAssumption`. On the head it printed 'FAIL: the body at V ran' (`sk-head`); after the fix, 'PASS LeftOnly', 'Passed'.
   - What settles it: "A type assumption considers both the static and the dynamic type of the value of the expression to be the specified type for the purposes of the immediately enclosing function ... invocation" (`Specification/basic/expressions/type-annotation.tex:45-48`).
3. **`b3d243863a`, where a declaration with a varargs parameter is applicable or would be added, the set stays the checker's** (`STypesUtil.reachedOverloadings`).
   - The finding: under the one library, an api's `f(xs: Object...)` beside another's `f(x: ZZ32)` gave the caller's overload method 'java.lang.VerifyError: Operand stack underflow', and the program did not load (probe `p6/SkVaUse`, run against copied one-library jars).
   - The test: `one_library_tests/OneLibraryCrossComponentVarargs`. It was seen failing before this edit was built, on the code of `3d621e5823`, the worker's head with fixes 1 and 2: `FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh sk-va-before` gives 'VerifyError: Operand stack underflow', 'Tests run: 19,  Failures: 2'.
   - The cause of the second failure, not the way the echoed line expected: `XXXOneLibraryCrossComponentVarargsReach`'s class failed to load before `run()` printed REACHED, so its `run_out_contains=REACHED` was unmet. On the fix it is green: `ant testOneLibrary` gives 'Saw expected failure'. After the fix, `ant testOneLibrary` shows 'run ... OneLibraryCrossComponentVarargs ... Passed'.
   - What settles it: the section's limits as in fix 1, and `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters", for the asserted `f(n)` = 'ZZ32'.
4. **`2b736ecd32`, a caller's overload method whose members differ in their number of parameters writes, for a number that one member alone has, the method at that member's signature, calling it as a direct call does** (`CodeGen.forwardToMember`, `OverloadSet.TaggedFunctionName.getA`).
   - The finding: the overload method's groups by parameter count each held one member, so it was never written, and the call died:
     ```
     diff.sh p8 SkTupUse: OLD 'tuple of Objects' x3; NEW 'NoSuchMethodError: ... SkTupUse.\=f{...}'; walk 'two ZZ32' 'two ZZ32' 'tuple of Objects'
     diff.sh p8 SkTupUse2: OLD 'two Objects'; NEW 'NoSuchMethodError'; walk 'tuple of ZZ32'
     diff.sh p8 SkArUse (api h(x: Any), own h(x: ZZ32, y: ZZ32) and h()): OLD 'Any' 'none'; NEW 'NoSuchMethodError: ... SkArUse.\=h{...}'; walk 'Any' 'none'
     ```
   - The test: `compiler_tests/CrossComponentDispatchArity`. Before this edit, on the build of `b3d243863a`, `junit.sh sk-arity-before` gives 'NoSuchMethodError: ... CrossComponentDispatchArity.\=h{...', 'Tests run: 5,  Failures: 1'. After it, `junit.sh sk-final` gives 'Passed', 'OK (38 tests)'.
   - What settles it: each value that the test asserts is walk's (P-181), and the section's limit "a tuple parameter" (`CLIMB-BATCH-38.md:961`) covers the call left unreached.

The fixes were built twice in one code state, and the last build is `2b736ecd32`'s. On it:
```
ant testQuick:     [junit] Tests run: 1991, Failures: 0, Errors: 0 ... (compiler); 86 (library); 263 (othercompiler); BUILD SUCCESSFUL, Total time: 8 minutes 43 seconds
ant testOneLibrary: [junit] Tests run: 83, Failures: 0, Errors: 0 ...; BUILD SUCCESSFUL
```
The compiler track counts 1976 plus my 15 cases. The onelibrary track counts 78 plus my 5.

On the base's code (`old-fortress.sh junit`), my three plain tests pass, and my four compiled `XXX` run tests are expected failures: 'OK (19 tests)'. So each fix gives the base's run for the shape it covers, and each `XXX` case is a defect on the base too.

## Corrections

- `90c4488a60` adds the `XXX` tests of the cases left unreached (home 2). It holds `compiler_tests/XXXCrossComponentDispatchGenericReach` (R-1306), `XXXCrossComponentDispatchMethod` (R-1307), `XXXCrossComponentDispatchTupleParam` (R-1310), `one_library_tests/XXXOneLibraryCrossComponentVarargsReach` (R-1308), and walk's `tests/XXXVarargsBesidePlainWalk` (R-1309). The first `XXX` that I added, `XXXCrossComponentDispatchMethod`, was red for one run with its expected value set to 'top-level at S' ('Did not see expected failure'), and green as written.
- `b8a191f965` corrects `record.md` and `REPORT.md`:
  - finding 4 and the FACTS draft name my four fixes and their tests;
  - the new rows R-1306, R-1307, R-1308, R-1309 and R-1310 are there, each passing `ledger.py check --rows`;
  - Appendix I's after-text names the forms that a covered call does not reach;
  - `REPORT.md` section 11 is corrected.
- `77f69215a5` adds walk's `tests/XXXImportsReturnRuleWalk` with its apis in `test_library/`, and the row R-1311. In `diff.sh p1 SkRtUse`, the compiled checker refuses the pair on both codes, 'the return type of SkTr.V->String ... should be a subtype of the return type of SkTr.S->ZZ32', and walk prints 'body at V' on both.

## Differential programs

Each line gives the old compiled run, then the new, then walk (old and new are the same, since the rung does not change walk). Each program is under `tmp/rung-compiled-dispatch-components/skeptic/`, and each ran through `diff.sh`, which compiles each component with `old-fortress.sh` and with the rung's `bin/fortress`, each under a 120 s `timeout`.
- `p1/SkOwnUse`, the unit's own `choose(s: S)` with an imported `choose(v: V)`: 'own body at S' x2, then 'imported body at V' 'own body at S', walk the same as the new. `p1/SkOwnUse2`, the reverse: right after the rung.
- `p2/SkFmUse`, a top-level `choose(v: V)` below a functional method at `S`: refused by the checker on both codes (row 894).
- `p3/SkQUse`, a covered declaration whose types come from an api that the caller does not import: 'NoSuchMethodError' on the old code, '7' on the new, '7' under walk.
- `p4/SkFnUse`: 'top-level at S' on both compiled codes, 'method at V' under walk (R-1307). In one component, the compiled call runs the method.
- `p6/SkVaUse` under the prelude: 'Can't compile VarArgs yet' on both codes. Under walk, 'varargs' for every call, also at a `ZZ32` (R-1309). With both declarations in one component under the one library, the compiled run prints 'ZZ32'.
- `p9/SkTwoUse`, `f(x: Object, y: Object)` beside another api's `f(x: ZZ32, y: ZZ32)`: 'two Objects' x2 on the old code, 'two ZZ32' 'two Objects' on the new, which is walk's. The multi-argument dispatch works, and my fixes keep it.
- `p8/SkKwUse`, a closure and nested calls: the new code gives walk's 'ZZ32'.
No program writes mutable state, so none ran at four threads.

## The reserved points

- A model line: none.
- A program of the compiled tracks, `compiler_tests/AsIfApiTraitCompiled`: 'PASS' on the base (`old-fortress.sh junit`) and 'Passed' on the final code (`ant testQuick`). No program of the compiled tracks changes its verdict: both tracks pass on the final code.
- A compile of the one library's fourteen components that stops: none. `FORTRESS_LIBRARY=one old-fortress.sh ... compile /home/user/fortress-base38c/Library/FortressLibrary.fss` gives 'rc=0'. On the final code, `ant testOneLibrary` gives 'compile ... FortressLibrary  OK (time = 95134ms)', and the other thirteen are OK.
- A component that the export check now refuses: none beyond `XXXExportCoverWiderReturn`. `CoverWiderApi` compiles on the base ('compile CoverWiderApi  OK') and on the final code.

## Where I differ from the worker

- Decisions 2 and 3, and section 11, left calls of methods and of unfixed generics out of the dispatch "read in the code". My runs show that the set crashed at four shapes the worker did not run: a generic chosen declaration, a type assumption, a varargs declaration, and declarations of different parameter counts. They also show that the dispatch leaves five cases unreached (R-1306, R-1307, R-1308 and R-1310).
- Decision 12: the worker timed the base's count stage in the worktree. My own run on the base build agrees in size.
- The worker's question for the curator on R-1130 stands as it put it.
