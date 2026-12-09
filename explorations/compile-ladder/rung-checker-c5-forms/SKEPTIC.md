<!-- Climb batch 39, rung K (rung-checker-c5-forms): the skeptic's check of the worker's five checker fixes, with four corrections of tests and record and no fix of code; verdict approved. -->

# Rung K: the skeptic's check

Verdict: **approved**. The five fixes do what the section asks, each at the site that the run decides, and the record is honest. Four corrections, all of tests and record, none of code, none contested: a site of R-837's fix that no test gated, an R-1339 test whose assertions no harness check ran, the home of walk's half of item 579 that my programs measured, and a FACTS sentence that the stronger R-1339 test makes false. Head judged: `c48d728156`. One launch of the skeptic role worked this rung.

## 1. The stages and the checker's time

The worker's tables, read: the count `tmp/.../checker-count-postedit.txt` (on `aed4b72afa`, whose code is the head's) has `#total 0`, `#locations 0`, `#crash none`, and `diff` against `explorations/compile-ladder/climb-batch-38c/gate/checker-count.txt` prints nothing; the distance `distance-postedit.txt` has `#total 0`, every `#kind` 0, `#crash none`, and

    explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-38c/gate/distance.txt <worker's distance-postedit.txt>
    DISTANCE SAME   0

Both stages were started (count 23:40:22, call `7SFCtx`; distance 23:43:15, `ZBTAah`) after the last change of code, the build of `ExportChecker.scala` at 23:37 (edit `H18Vn1` at 23:36:58); the later commits add a test and prose.

My own count stage, base build and head in one session, each under `nice -n 19`, `time explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`, the base from `/home/user/fortress-base39` (code of `d503b733f2`) with its scratch in this worktree's `tmp/`; machine: nproc 4, Intel(R) Xeon(R) Processor @ 2.10GHz, 2100.000 MHz, openjdk 25.0.5.1, FORTRESS_THREADS=1, no other agent's JVM running:

| Run | Load at start | real | user |
|---|---|---|---|
| base | 0.43 | 104.7 s | 169.1 s |
| change (head `c48d728156`) | 2.08 | 112.8 s | 168.6 s |

The worker's were 128.5 s and 144.6 s, same order of size. My two tables are equal (`diff` prints nothing), my two `run.txt` files are equal after each run's tree and scratch paths are replaced by one word, and my change table and normalised `run.txt` equal the worker's (`diff` prints nothing for both). The worker made no second pass of code, so its `change` stands for `pass`.

## 2. Test first, read in the transcripts

First launch `agent-a50f5bdc0eef80093`, second `agent-a87db3b5cb4502f5f` (the second ran only the compiled suite and prose). Every test was written and run on the base's build in the worktree before the first build of an edit (first edit 23:13:55, first build 23:14:31):

- 23:12:15, call `63Jc5W`: the four `Expected failure:` lines echoed before the `junit.sh base` command; the log shows 'Must provide type for initializer List(twice)', 'Could not check call to function app ... (Box[\n\]->Box[\n\], Box[\3\])', 'Saw wrong failure. compile', and ExportCoverGenericSameReturn 'OK (1 test)', the guard.
- 23:12:36, call `RS4vtg`: the two `Expected failure:` lines, then 'Could not check method invocation Array[\ZZ32,(ZZ32, ZZ32)\]._[_]:=' with '(ZZ32, (ZZ32, ZZ32))->() is not applicable to an argument of type (ZZ32, ZZ32, ZZ32)', and 'Variable 'ys' not found.'. VarargsReturnFromApi failed partly another way (no 'does not define all declarations': type errors stop the checker before the export check); the worker found the cause and echoed a new line before the scratch run of the lone form, 'Missing declarations: {count(xs:ZZ32...):ZZ32'. That is the order's rule.
- R-837's committed program differs from the one run at 23:12 (its earlier-field read moved to NEW-K-1's test); its committed form was run on the old code through the harness, 'Must provide type for initializer List(diff)'.
- Passing: each row's `junit.sh` run after its row's code (logs `junit-837b`, `-1174`, `-1341`, `-1339`, `-1332`), and on the final code `ant testQuick` ('Tests run: 2002, Failures: 0', 263, 86, 'BUILD SUCCESSFUL') and `ant testOneLibrary` ('Tests run: 89, Failures: 0'), whose logs hold each of the rung's tests passing or 'Saw expected failure'.

One nuance, not a defect: R-1341's pass run (23:25:10) followed a build started at 23:24:01, before R-1339's edits of 23:24:13-18 were saved to a patch and reverted at 23:24:31, and the next build (23:24:42) took the Scala as up to date by its sources' fingerprint; so that run may have held R-1339's code too. The final tracks ran the final code, VarargsReturnFromApi among them.

## 3. The diff, line by line

- R-837 (`Thunker.typedFields`, `Thunker.scala:131-155`; `:86-96`; `impls/Decls.scala:160-181`): typed fields take the fast path unchanged; an untyped field is checked by a try checker that sees the value parameters and the earlier fields; the implicit getter gets the type through `putThunk`, as a function without a return type does. Not editing `FieldGetterMethod.java` is right: it has no checker. The three sites of the row are covered.
- R-1174 (`subscriptAssignmentAtOneIndex`, `checkMethodInvocation`, `impls/Functionals.scala:1902-1962`): the record's site `impls/Operators.scala:502-528` is reached by no compile (`Shell.java:380`, `:393` set the assignment desugaring; `AssignmentAndSubscriptDesugarer.scala:118-121` writes `a._[_]:=((v, b, c))`), so the method invocation is the place. As written first, nested second: fork K2 asks flat for a candidate that takes the subscripts apart and nested for one that takes one index; trying the call as written first meets both, since a flat declaration always wins where it applies. The method invocation's body moved unchanged.
- R-1341 (`ApiTypeExtractor.forParams`, `:138-158`): plain parameters from the api tuple's elements, a varargs parameter kept as written; the methods' case shares `forParams` (`:276`), the trait's and object's value parameters too (`:229`, `:249`).
- R-1339 (`retypedApplication`, `impls/Functionals.scala:1309-1361`): a second attempt only where the first counts none, instantiating by the first types of the retyped calls, not of the generic references. Fork K1's way (a) states no "always"; doing it in the first attempt would add the calls' own first types as constraints there, which the retry exists to replace (P-51's `takesBox64(mk())`), so the fallback is the only form of (a) that keeps every call that the retry keeps today.
- R-1332 (`returnBelowAtInstance`, `ExportChecker.scala:633-664`): the covering declaration's return type at the instance `TypeSchemaAnalyzer.subEDsolution` gives, as `OverloadingOracle.satisfiesReturnTypeRule:83-90` takes it, with the covered declaration's static parameters in scope. The kept old answer, where the instance leaves a parameter open, is reached by no valid api that I can write: such a pair fails the Return Type Rule first (my `SkCoverGen2` shape is refused at the api's overloading check, before and after).

Nothing to trim: each addition is as small as its test needs, and the profile the worker took shows no time in the changed members.

## 4. Programs run old against new

Each under `timeout -k 5 120`, the new code from this worktree's build with private caches (copies of its `default_repository/caches` and of `ProjectFortress/test-caches/fast-onelibrary`), the old code by `/home/user/fortress-base39/explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39 <private caches> compile|run|P.fss` (its one-library caches a copy of the base build's `caches-one`). FORTRESS_THREADS=1 unless said.

| Program | Walk, new / old | Compiled, new | Compiled, old |
|---|---|---|---|
| a generic object's untyped field read by its getter `Box[\ZZ32\](7).y` and a method; an untyped field implementing a trait's abstract field `sz: ZZ32`; a numeral field `k = 3` | PASS / PASS | PASS (also at 4 threads) | 'Must provide type for initializer List(y)' |
| `sz = a + b; twice = sz + sz` | PASS / PASS | compiles; run 'NoClassDefFoundError: CONST' after REACHED (NEW-K-1) | 'Must provide type for initializer List(twice)' |
| `sz = a + "x"` read in a method | the dispatch error / same | 'Could not check call to operator +' and 'Variable 'sz' not found.' | 'Must provide type for initializer List(sz)' |
| a tuple field `(u, w) = (a + 1, b + 1)`, with `p.u` | PASS / PASS | PASS (also at 4 threads) | 'Must provide type for initializer List(u, w)' |
| `sz = f()` with `f() = O().sz + 1`, a cycle | not run | 'O has no getter called sz' | 'Must provide type for initializer List(sz)' |
| a program's own `opr[ij: (ZZ32, ZZ32)] := (v: ZZ32)` beside one with `opr[i: ZZ32, j: ZZ32] :=`, both written `g[p, q] := 7` and read | InterpreterBug, 'The number of parameters (2) does not match with the number of arguments (3).' / same | PASS (also at 4 threads) | 'Could not check method invocation Grid._[_]:=' |
| one library: `a[p,q] := 5`, `a[p,q] += 3`, `(a[0,0], a[2,3]) := (7, 9)` on `array[\ZZ32\](3, 4)`, `c[1,1,1] := 11` on `array[\ZZ32\](2, 2, 2)` | PASS / PASS | compiles; run 'NoClassDefFoundError: n#87$RTTIc' (R-1173) | 'Could not check method invocation Array[\ZZ32,(ZZ32, ZZ32)\]._[_]:=' at each |
| one library: `m[p,q] := 5`, `m[0,1] += 4` on `array2[\ZZ32,2,3\](0)` (the flat declaration) | PASS / PASS | compiles; run 'VerifyError: Bad local variable type' in `Array2`'s default methods | the same |
| one library: `a[p,q] := "s"` | the dispatch error / same | the as-written refusal, '... is not applicable to an argument of type (String, ZZ32, ZZ32)' | the same |
| one library, an api and component: `load[\nat s\](dir: String, names: String...) = \|names\| + s` (C5's form), `two(a: ZZ32, b: ZZ32, rest: ZZ32...)`, and one not in the api | PASS / PASS | PASS | 'Variable 'names' not found.', 'Variable 'rest' not found.' |
| `app(half, same(same(b)))`, `app2(half, half, same(b))`, `app(same, same(b))` | PASS / PASS | PASS (also at 4 threads) | 'Could not check call to function app' |
| `app(half, mk())`, `mk[\nat n\](): Box[\n\]` | unification error / same | 'Could not infer static argument nat n without context.' | the same |
| an api's `h(x: Object): Object` beside `h[\T extends Object\](x: Box[\T\]): T`, the component declaring the first alone | | 'does not define all declarations ... Missing declarations: {h[\T extends Object\](x:SkCoverObj.Box[\T\]):T' | compiles |
| an api's `k(x: ZZ32, y: ZZ32): ZZ32` beside `k[\T\](x: T, y: T): T`, the generic alone | | compiles | compiles |

Read against the text: the refusal of `h` is the export rule's return clause ("each of whose return types is a subtype of the return type of the exported declaration", `source-code.tex`, "Export Statements"): `Object` is not below `T`. The cyclic field's message is misleading but a refusal; the extra 'Variable 'sz' not found.' after a failed initializer is a second message for one error, loud. No loud failure became a quiet value: every change turns a refusal into an acceptance that the text asks, or an acceptance into a refusal that it asks.

The reserved point, a program of the gated tracks that the checker now accepts or refuses: none is reached (the tracks, the stages and the compiled suite's 26 candidates, section 9 of REPORT.md). My one program on both codes is `tests/NumeralTypeStaticArgumentWalk.fss`, one of the two the worker added to the gate's list, compiled under the one library: on the base and on the head, 'RadixPointNumeral cannot be written in a program except as a parameter's type.', 'File NumeralTypeStaticArgumentWalk.fss has 1 error.'. So the two lines added to `explorations/compile-ladder/gate/suite-compiled.tsv` pass on either code, as REPORT.md section 9 read in the code.

## 5. Findings and corrections

1. **A site of R-837's fix had no gated test** (correction, `5915177b73`). The section names three sites (`CLIMB-BATCH-39.md:909`); the third, the field checker extended with each field at its checked type (`impls/Decls.scala:175-182`), was gated by nothing: NEW-K-1's test pair wrote both fields with types. Its earlier field now leaves out its type, so the plain link test asserts that a later initializer reads it.

       echo "Expected failure (old code): FieldInitializerReadsEarlierFieldLink red at its link case, 'Must provide type for initializer List(sz)'; ..."
       old-fortress.sh /home/user/fortress-base39 <private caches> junit <tree>/ProjectFortress/compiler_tests/FieldInitializerReadsEarlierFieldLink.test <tree>/.../XXXFieldInitializerReadsEarlierField.test <tree>/.../GenericReferenceBesideGenericCall.test
       . link .../XXXFieldInitializerReadsEarlierField .../XXXFieldInitializerReadsEarlierField.fss:6:5-14:
           Must provide type for initializer List(sz)
       Tests run: 5,  Failures: 5,  Errors: 0

       ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skcorr ProjectFortress/compiler_tests FieldInitializerReadsEarlierFieldLink.test XXXFieldInitializerReadsEarlierField.test GenericReferenceBesideGenericCall.test
       . link ProjectFortress/compiler_tests/XXXFieldInitializerReadsEarlierField  OK (time = 5709ms)
       Saw expected failure (Exit code != 0)
       OK (5 tests)

2. **R-1339's test asserted values that no harness check ran** (correction, `7e7e41f530`): its `.test` only type checked the program, so `assert(beside.v, 4, ...)` and `assert(besideCall.v, 4, ...)` never ran (`SKILL.md`: "Assert every value that matters inside the test, with the harness's own checks"). The program links and runs on this code; the test now does both. On the old code (the run above): typecheck and link 'Could not check call to function app', the run 'Could not load GenericReferenceBesideGenericCall'; on the head: '. run ProjectFortress/compiler_tests/GenericReferenceBesideGenericCall (715ms) PASS'.
3. **Walk's half of item 579 had no home** (correction, `227259bb9d`): my program measured walk's crash on a subscripted assignment through an operator that takes a pair as its one index, on both codes, where the compiled path on this code runs it. The triage's answer to item 579 with P-156 settles it (`CLIMB-BATCH-39.md:783`), and its repair is rung V's in run 3 (`CLIMB-BATCH-39.md:1139`), so it is the second way of recording a defect (`tests-writing.md`, "How a defect is recorded", 2): `ProjectFortress/tests/XXXSubscriptAssignTupleIndexWalk.fss`, named so that V's promotion gives the plain name its section names. Compiled on this code the same program prints PASS, so its assertions are right.

       echo "Expected (head, an expected failure with no fix): XXXSubscriptAssignTupleIndexWalk green, walk stops at c[i, j] := 7, ..."
       explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/.../h1 ProjectFortress/tests/XXXSubscriptAssignTupleIndexWalk.fss
       com.sun.fortress.exceptions.InterpreterBug: ... XXXSubscriptAssignTupleIndexWalk.fss:15:5-11:
        OK Saw expected exception
       OK (1 test)

   record.md gains finding 10; finding 1 names the link test, finding 4 the run, NEW-K-1's claim the untyped earlier field of its reproducer (its line linted: each new row fails its number rule alone).
4. **A FACTS sentence made false** (correction, `94445f8407`): F-365, "no test compiles the form of the model's row lift ... a generic callee whose sizes its other argument fixes", is false once R-1339's test links and runs `app(half, b)`; record.md quotes it with the words that make it true.

No suite runs for these: they change no code.

## 6. Where I differ from the worker's account

- REPORT.md section 9 says the two NumeralType programs pass on the base "read in the code, no run of the base shows it"; my run of one shows it (section 4 above).
- REPORT.md section 1 says R-1174's compiled run is not shown; for the unsized `Array` it is not (R-1173), but the nested call itself compiles and runs for a program's own pair-index operator (section 4 above).
- Decisions 1 to 8 of REPORT.md stand as argued.

## 7. The rest of the check

- Homes: every defect the report names has one (REPORT.md section 6); the one my programs added has its expected failure (5.3). The `VerifyError` of `Array2`'s default methods and R-1173's `n#87$RTTIc` are the base's, the walls of rungs P and S.
- Ledger: `ledger.py find --open` on the rung's words prints no open row that NEW-K-1 or NEW-K-2 duplicates; no row is filed CONTESTED; the open rows citing the edited files are those REPORT.md section 11 lists (`ledger.py find --open --all --cites` on each file).
- Specification: the sentences REPORT.md section 5 lists are the ones made false; the export rule's revision box (`source-code.tex`, "Export Statements") stays true; no Appendix I entry speaks of a field without a type, a varargs function's api return type or a subscripted assignment.
- Competing declarations: `typedFields`, `subscriptAssignmentAtOneIndex`, `checkMethodInvocation` and `returnBelowAtInstance` are each declared once under `ProjectFortress/src/com/sun/fortress/`; each test name, mine included, is found only in its own files in both corpora.
- Provenance: each cited line opened with `sed -n`; each says what its line claims.
