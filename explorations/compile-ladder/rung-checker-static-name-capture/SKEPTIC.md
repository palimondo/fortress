# Climb batch 41, rung C: the skeptic's check

The rung as the worker left it: `0a5fe3f800` on `wip/rung-checker-static-name-capture` (code `8d32d70a88`). One launch of this role: no earlier `SKEPTIC.md` or "Skeptic's" commit was on the branch. Two commits of mine: `f9234b30f3` (a defect, settled) and `5e800ca45e` (corrections). Verdict: **approved**.

## 1. What I checked, and what held

- **Report and record on the branch.** Both at `0a5fe3f800`.
- **The stages.** The worker's tables are those of `8d32d70a88`: its count call (06:05:39) and distance call (06:07:22) ran after its last code change (the message commit, 06:05:33, built before its 06:04:23 run). `diff explorations/compile-ladder/climb-batch-40b/gate/checker-count.txt <its table>` prints nothing; `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-40b/gate/distance.txt <its table>` prints 'DISTANCE SAME   0'. I ran the count stage myself, the base build then the worker's head, one after the other, `time explorations/coordinator/tools/checker-count/run.sh <out> <scratch>` with `FORTRESS_HOME` the tree (nproc 4, Intel(R) Xeon(R) Processor @ 2.30GHz, cpu family 6, model 173, cpu MHz 2300.000, booted 2026-12-12 02:08:46, openjdk 25.0.5.1, `FORTRESS_THREADS=1`):

      base: 734c73269f load 0.01 0.34 0.93      real 1m25.526s
      head: 0a5fe3f800 load 2.35 1.12 1.16      real 1m30.522s

  The base build stands at `734c73269f`, whose code is the base's (`git diff --name-only 734c73269f 76ef521a45` lists only `explorations/`). My two tables are equal, equal to the worker's `base` and to its table on the change, and the two `run.txt` files are equal once each tree's path is `TREE` (0 lines differ), as is the worker's `run.txt` of the change. The times are the worker's in order of size (its 98.955 s, 77.538 s and 95.545 s). No stage after my fix: the gate's tables on the merged tree are the record, and `REPORT.md`'s tables are those of the worker's head.
- **Test first** (transcript `agent-a9fedd9aef963bc2b`). Call `mrcbf8`, 05:34:50, echoes 'Expected failure: junit.sh on the base's code reports FAILURES!!! with 6 failures of 7 tests ...' before `junit.sh base`, on the seeded tree, before any build of an edit (the builds: 05:37:02, 05:39:58, 05:42:17). Its run printed the lines `recordedFailure` quotes and 'Tests run: 7,  Failures: 6,  Errors: 0'. Its last run, `final`, 06:04:57, after the last code change, 'OK (39 tests)'. R-470's two tests were changed after their base run (05:43:24 added 'has 1 error', 06:04 the message keys); the base's failure does not depend on a key, since the base compiles both programs clean, and I ran the committed files on the base's code: `old-fortress.sh /home/user/fortress-base41 <tree>/tmp/old-caches junit <tree>/ProjectFortress/compiler_tests/XXXStaticArgBoundTopLevelCall.test <tree>/.../XXXStaticArgWhereTopLevelCall.test`, after echoing 'Expected failure: ... red, 'Saw wrong failure. compile' ...':

      1) .../StaticArgBoundTopLevelCall(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure
      2) .../StaticArgWhereTopLevelCall(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure
      Tests run: 2,  Failures: 2,  Errors: 0

- **The diff, against the section.** R-1436 is the probe's patch, as fork C1 states it; `staticInstantiationLiftedAndUnlifted` pairs, checks and clears as the two old calls did, and differs only where an own argument names a lifted parameter. R-1458's renaming follows `instantiateMethodApart` and fires only on a clash, so every other inference is unchanged (the count's `run.txt` is identical). R-470's `checkBounds` is set at the one site that takes written arguments (`Functionals.scala:2271`), the bound check follows `staticArgsMatchStaticParamsForApp` with the unwritten parameters' bounds left to NEW-C-1, and a function's own `where` constraint is a bound in its arrow (`STypesUtil.scala:226-234`). The refusal's text follows `TypeWellFormedChecker.scala:372`. No trim: the change is in the forms of the code around it.
- **The tests.** Each file has one comment line and is named by its topic; no message cites a line. Plain compile tests with `compile_err_contains` are red whatever the checker says (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:420`), so the worker's `XXX`-named refusal tests over plain components are the harness's form, as `XXXBoundCheckSameNameTwoScopes.test` is; the batch record's plain form (`explorations/coordinator/CLIMB-BATCH-41.md:443`) is the form item below. The refusals are the specification's: a declaration "is applicable to a call when some such instance is", an instance "whose static arguments satisfy their bounds" (`Specification/basic/overloading.tex:101-106`, "Principles of Overloading"), besides rule T-Invk that the row cites. The values asserted (3 and 13) are each body's sums, as walk prints them.
- **Competing declarations.** None of the names the rung or I add (`glueWrittenAt` among them) is declared elsewhere in the test corpora or `ProjectFortress/src/com/sun/fortress/`.
- **Open rows citing the edited files** (`ledger.py find --open --all --cites`): the worker's list of section 10, exactly.
- **Specification.** No sentence names the rows or says what the checker does with a written static argument (`grep` of `Specification/` for written or explicit static arguments: `var-ref.tex:36-46` says only that a reference may write them); none is made false.
- **Failure modes.** R-1436 turns a run-time death and R-1458 and my fix a refusal into the value walk prints; R-470 turns quiet acceptance, and at `pair[\ZZ32, String\]("s")` a `VerifyError` at run time, into a refusal. No loud failure becomes a wrong value.

## 2. My programs, old code against new

Each under `tmp/rung-checker-static-name-capture/skeptic/progs/`, run by walk (the rung's build; walk's code is unchanged), compiled on the worker's head, and compiled on the old code (`old-fortress.sh /home/user/fortress-base41 <tree>/tmp/old-caches compile P.fss` and `run P`), at `FORTRESS_THREADS=1`; the rung writes no state, so no four-thread column.

| program | walk | old compiled | new compiled |
|---|---|---|---|
| `SkOwnWrittenQ`: `glue[\q\](a, b)`, no clash | `q 3` | `q  3` | `q  3` |
| `SkOwnWrittenR`: `glue[\r\](a, b)` in `glueR[\nat k, nat m, nat r\]` | `r 3` | refused | refused (head); `r  3` on `f9234b30f3` |
| `SkWrittenMix`: the same at a receiver `Bx[\e,e\]`, and at type parameters `tglue[\U\](a, b)` | `mix 3`, `tmix 3` | refused | `mix  3`, `tmix  3` on `f9234b30f3` |
| `SkRecvOwnType`: R-1458 at type parameters, `Tx[\V,W\]` beside the method's own `V` | `type 3` | refused | `type  3` |
| `SkBothWays`: both names at once, `glue` and juxtaposition | 3, 13 | 3, 13 | 3, 13 |
| `SkDottedInf`, `SkDottedWritten`: the dotted method, inferred and written | 3, 3; 3 | 3, 3; 3 | 3, 3; 3 |
| `SkBoundAccept`: written arguments within bounds, through the caller's bound, its `where` clause, an F-bound and a bound naming another argument | 5, 6, 7, ok | the same | the same |
| `SkBoundWhereVar`: a `where`-bounded callee called through the caller's bound and its `where` | `S`, `S` | `S`, `S` | `S`, `S` |
| `SkBoundVar`: `idn[\T\](x)` for `idn[\U extends Number\]`, `T` unbounded | `var 5` | `var  5` | refused, 'Ill-formed call of idn: The static argument T does not satisfy the corresponding bound Number.' |
| `SkBoundPair`: `pair[\ZZ32, String\]("s")` for `pair[\A, B extends A\]` | 'RHS expression type String is not assignable to LHS type ZZ32' | `java.lang.VerifyError` at run | refused, '... String does not satisfy the corresponding bound ZZ32.' |
| `SkBoundTuple`, `SkBoundArrow`: the row's `k[\(ZZ32, ZZ32)\]((1, 2))` and `id[\ZZ32->ZZ32\](inc)` at `T extends Object` | `tuple k`; `arrow 4` | the same | refused, '... (ZZ32, ZZ32) does not satisfy the corresponding bound Object.' and '... ZZ32->ZZ32 ...' |
| `SkBoundOverload2`: `k[\T extends A\](x: T)` beside `k[\U extends B\](x: U)`, `A excludes { B }`, called `k[\Oa\](Oa)` and `k[\Ob\](Ob)` | `oa A`, `ob B` | refused, 'Ambiguous call to function k: ... T->String; U->String.' | `oa  A`, `ob  B` |
| `SkBoundOverload`: the same with both parameters named `T` | `oa A`, `ob B` | refused, 'Ambiguous call' | the code generator stops, 'duplicate entry: SkBoundOverload?$k???$\=?Arrow?T,...', R-1212 |
| `LocalFunctionGenericContextCompiled` (a program of the compiled tracks, for the reserved point) | `PASS` | `PASS` | `PASS` |

(The doubled space is the compiler prelude's string juxtaposition, the same old and new.) So the rung newly accepts, rightly by P-45 and `overloading.tex:101-106`, a pair of overloads that differ in their bounds called at a written static argument (`SkBoundOverload2`), and where the two parameters share a name that program reaches R-1212's code-generator wall, an open row. The reserved point of the one library: my two count runs above, base and head, show no refusal; the worker's `Set.fss` run (NEW-C-2) is the one refusal outside the stages' components.

## 3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)

`SkOwnWrittenR` is R-1436's capture at its written form: the `FunctionalRef` case put the written argument `r` into the method's arrow, which still binds `Bx`'s lifted `r`, and the receiver's inference then replaced both:

    $ cd .../skeptic/progs && bin/fortress compile SkOwnWrittenR.fss          (the worker's head, and the old code alike)
        Could not check call to function glue
        - [\r\](Bx[\p,r\], Bx[\r,r\])->Bx[\p,r\] is not applicable to an argument of type (Bx[\k,m\], Bx[\m,r\]).

Walk prints `r 3`. R-1436's claim, "a call whose own static argument names one of the type's static parameters" (`explorations/fortress-gap-ledger.md:1438`), holds the written argument, so the row could not close on the worker's head.

Ways: (a) at the `FunctionalRef` case, rename the type's lifted parameters apart from the written arguments before the instantiation, with the rung's `renameStaticParamsApart`, as R-1458 renames the own ones; (b) the same inside `staticInstantiation` for every caller, which reaches nine callers that put in no written argument; (c) keep the written arguments and instantiate them with the lifted ones in one substitution after the receiver's inference, as `isDynamicallyApplicable` now does, which restructures the call's check; (d) (a) renaming every parameter, the own ones too, which renames at every generic call that writes a caller's parameter of the same name, as `n[\T\](s)` in `n[\T ...\]`. Taken: (a), `Functionals.scala:2268-2272`, with `renameStaticParamsApart` given an argument that selects the parameters it renames (`STypesUtil.scala:1216-1217`, `:1231`).

The first build of (a) stayed red, 'Must satisfy FAIL or fail should not appear in output link', with the arrow '[\r\](Bx[\p,r\], Bx[\r,e\])->Bx[\p,e\]': `NF.makeStaticParam(sp, name, extendsClause)` makes a parameter that is not lifted and has no lower bounds (`ProjectFortress/src/com/sun/fortress/nodes_util/NodeFactory.java:2004-2009`; `lifted` defaults to false, `ProjectFortress/astgen/Fortress.ast:1545-1552`), so the renamed `r$1` was paired with the written argument as an own parameter. The renamed binder is now a copy of the parameter with its new name (`STypesUtil.scala:1248-1249`), which keeps its lifted flag and its lower bounds. Keeping a renamed own parameter's lower bounds, which R-1458's renaming dropped, is read in the code: no program of mine has a clashing own parameter with a lower bound. `instantiateMethodApart` (`STypesUtil.scala:2227`, R-627's) builds its renamed parameters the same way and drops their lower bounds too; no run shows it, and it is outside the section.

The test, the case `glueWrittenAt` added to `compiler_tests/GenericObjectFunctionalMethodCompiled.fss`, asserting 3, the test that holds the case's kind. On the worker's head, its build:

    $ echo "Expected failure: on the worker's head (0a5fe3f800, its build), junit.sh reports GenericObjectFunctionalMethodCompiled red, FAILURES!!!, 2 failures of 2: its link refused at glueWrittenAt's glue[\r\](a, b), ..."
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skwhead ProjectFortress/compiler_tests GenericObjectFunctionalMethodCompiled.test
        - [\r\](Bx[\p,r\], Bx[\r,r\])->Bx[\p,r\] is not applicable to an argument of type (Bx[\k,m\], Bx[\m,r\]).
    1) ProjectFortress/compiler_tests/GenericObjectFunctionalMethodCompiled(...CommandTest)junit.framework.AssertionFailedError: Must satisfy FAIL or fail should not appear in output link
    Tests run: 2,  Failures: 2,  Errors: 0

On the fix, with the rung's other three tests, the five tests of a broken bound at a call and the probe's fourteen neighbours:

    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skwfix2 ProjectFortress/compiler_tests GenericObjectFunctionalMethodCompiled.test ... InheritedMethodStaticParamSameName.test
    . link ProjectFortress/compiler_tests/GenericObjectFunctionalMethodCompiled  OK (time = 3855ms)
    . run ProjectFortress/compiler_tests/GenericObjectFunctionalMethodCompiled (427ms) PASS
    OK (39 tests)

The whole suite the fix reaches, once, after it, on `f9234b30f3`:

    $ ant testQuick
        [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 125.826 sec
        [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 182.636 sec
        [junit] Tests run: 2099, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 608.768 sec
    BUILD SUCCESSFUL

And the compiled quick checks on `f9234b30f3`, after `FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh skone ProjectFortress/one_library_tests OneLibraryComponents.test` ('OK (14 tests)'), `run3.sh <tree> skc` at one thread: C5 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS', rc=0; C4 'FAIL: Can't assign indexed with bounds ...' (R-1435, rung K's) and the APL program rc=1 at its link (R-1063, rung A's), as on the worker's head.

Settled, not contested: the section's mission says the defect, "Where an own argument is a name of one of the type's parameters, the second substitution replaces it too" (`explorations/coordinator/CLIMB-BATCH-41.md:436`), and a written own argument is one; R-1436's claim holds it (`explorations/fortress-gap-ledger.md:1438`); a functional method is a top-level function of its own and its type's static parameters (`Specification/basic/traits.tex:616`), so the caller's `r` is not the type's; and walk runs the call, so the paths differed (P-180, "The work cleans up defects as it goes"). The worker's report argues for no behaviour that the fix changes; it did not consider the written form. The fix is in the members the section names (`Functionals.scala`'s top-level call's static instantiation; `STypesUtil.scala`'s renaming that the rung added).

## 4. Corrections (`5e800ca45e`)

- `REPORT.md` cited `isDynamicallyApplicable` at `STypesUtil.scala:1319`, `inferLiftedStaticParams` at `:1237`, `inferStaticParamsHelper` at `:1109`, `renameStaticParamsApart` at `:1196`, `instantiateMethodApart` at `:2205` and the helper's call in `inferStaticParams` at `:1005`: at `8d32d70a88` those lines hold '// is more specific.', 'val renamedOccurrences = ...', a doc comment, 'val extendedAnalyzer = ...', a blank line and a doc comment. Each now names the member's line at `f9234b30f3` (`:1341`, `:1259`, `:1126`, `:1216`, `:2227`, `:1099`), as do the lines my fix moved (`Functionals.scala:2271`, `:2286-2301`; `STypesUtil.scala:1283`).
- `record.md`: the new FACTS entry, F-474's sentence, R-1436's close, the handover line and F-491's sentence now hold the written argument (`glueWrittenAt`, `f9234b30f3`) and C5's quick check on `f9234b30f3`.

## 5. Where I differ from the report

- Section 10's first point lists each row's fix by member; R-1436's now also has the `FunctionalRef` case (`Functionals.scala:2268-2272`) and `renameStaticParamsApart`'s selection and copy (section 3 above).
- Section 4 cites rule T-Invk of the Working Draft for R-470; the revised specification settles it too, at `Specification/basic/overloading.tex:101-106`.
- Section 5's "No other program was run on both": my programs of section 2 are.

## 6. Verdict

Approved: the rung is right with my fix, which is settled. Its open items are the worker's NEW-C-1, NEW-C-2 and NEW-C-3, each a settled fix for a later batch, and the form item on R-470's test (`CLIMB-BATCH-41.md:443`, `:778`).
