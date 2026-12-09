# Climb batch 39, rung G: the skeptic's check

<!-- The skeptic's check of rung G of climb batch 39 (run 1): the change judged right; two corrections of the record, an expected failure for R-1280 and a walk defect met by the differential (NEW-G-2); no fix of the code, none contested; approved. -->

Head judged: `d76ea17e78`, the worker's last commit on `wip/rung-compiled-generic-bridges`, cut from `d503b733f2`. One launch of this role; no earlier `SKEPTIC.md` on the branch. The old code ran from the batch's base build, `/home/user/fortress-base39`, whose head is `690f0eaa69`, an ancestor of `d503b733f2`: `git diff --quiet d503b733f2 690f0eaa69 -- ProjectFortress Library bin build.xml` prints nothing, so its code is the base's.

## What I checked

1. **The stages.** `git diff --name-only d503b733f2...d76ea17e78` lists one path outside `explorations/`, the test folders, walk's evaluator and glue: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, the code generator, for which the brief gives G no stage. The count and distance stages run the compiled checker, which the diff does not touch; the report says neither ran (REPORT.md, "The stages"), rightly.
2. **Test first, from the worker's transcripts.** The first launch (`agent-ad1ab365696d955f4`) ran every row's test on the base's code before its first build of an edit (`tgbpQ6`, `ant compileAll`, 23:12:58 UTC), each run with its `Expected failure:` line echoed and `git diff --quiet HEAD -- ProjectFortress/src && echo "no code edit"` printing `no code edit`: call `e3SaCs` (23:10:06, the four compiler tests and the promoted `InheritedGenericMethodCalledByName` pair), `NhnEp6` (23:10:41, the three one-library tests and R-1280's candidate), `iQJeqs` (23:11:50, the promoted candidates of R-1281 and R-1140). Their logs end:

        Caused by: java.lang.IncompatibleClassChangeError: Class com.sun.fortress.compiler.runtimeValues.FVoid does not implement the requested interface \=Arrow?Tuple?NullaryBigOperatorArgument\%Red?...
        Caused by: java.lang.AbstractMethodError: Receiver class GenericNarrowThroughLaterSupertrait$O does not define or inherit ...
        Tests run: 9,  Failures: 4,  Errors: 0
        Tests run: 22,  Failures: 4,  Errors: 0

   The passing runs follow the last change of code (the bounds repair, edits `T15AEQ` and `KMmkTX` at 00:54 UTC, built at 01:01 UTC in `sgNMcA`): the second launch's `9E9v7S` (01:02:37 UTC) printed 'OK (9 tests)' for `other_compiler_tests/GenMet567.test`, 'OK (15 tests)' for the compiler tests and 'OK (25 tests)' for the one-library tests, the new expected failure among them; `ant testQuick` (86, 263, 2002, 'BUILD SUCCESSFUL') and `ant testOneLibrary` (94, 'BUILD SUCCESSFUL') ran on the same code. `GenMet567.test`, the team's, was seen red through the harness on `f87befa433` (`ant testQuick`, 'Tests run: 263, Failures: 2', read at 00:52:20) before the bounds repair was edited, and green after: a gated test seen failing before its fix, though that run was the suite that found it and not one with an `Expected failure:` line. The new expected failure `XXXOneLibraryRunStringIndicesThroughIndexed` was shown green as it is and red on a deliberate change (`xxx-red`, 01:07:31 UTC, 'Did not see expected failure').
3. **The diff, line by line**, against fork G1 and `Specification/basic/traits.tex:584-592`. Each edit does what REPORT.md says and no more:
   - forOpExpr: an operator with a void domain and the one operand `()` goes through evalArg, which pushes nothing for `()` (`CodeGen.java:8588-8589`), as a function call's `()` does; the tuple operand's path is unchanged.
   - genericMethodFinderName (`:3375-3397`): the declaration whose own finder name, or whose types at the receiver's instance with its own static parameters at their bounds (`FnNameInfo.normalizedSchema`), give the checker's schema name names the call's finder; else the schema's name stands, so a call that matches nothing fails as before.
   - laterSupertraitBridges, parameterTypesAtInstance and genericNarrowingFinder (`:1313-1431`), called from dumpMethodChaining (`:1124-1129`) for every class but a payload object's. dumpOverloadedMethodChaining runs before dumpMethodChaining in both forObjectDecl (`:5720-5739`) and forTraitDecl (`:6502-6513`), and `CodeGenClassWriter` keeps the first bridge of a name and descriptor (`CodeGenClassWriter.java:40-51`, `:107-112`), so the old pass's bridge wins where both write one, and the new pass's narrowing finder wins over dumpMethodChaining's forwarder to a replaced declaration's body, as the comment at `:1121-1123` says. A bridge is written only to the one lowest declaration at the same parameter types and, for a generic one, the same bounds on its static parameters (P-45), not reached through the first supertrait.
   - overrideBridges (`:1287-1311`): the override is named at its own instance in the type, from allMethods.
   - Not trimmed: genericMethodFinderName's first two checks (`:3377-3379`, a `TraitSelfType` receiver and a receiver that is no `TraitType`) cannot hold, since its one caller casts the receiver to `TraitType` before the call (`:8000`, `TraitType rt_tt = ((TraitType)receiverType)`; `TraitSelfType` extends `SelfType`, not `TraitType`). Taking `rt_tt` would remove three lines, but it would move every citation of REPORT.md and record.md past `:3377` by three lines, a build and a library order for no change of behaviour; left as is.
4. **Where the fix belongs.** The call in forMethodInvocation (`:8016-8017`) is the one site that names a generic method's finder from a schema (`grep -n 'genericMethodName(' compiler/codegen/*.java compiler/*.java`: the others, `:3303`, `:3354`, `:4103`, `:9500`, `OverloadSet.java:2622`, `:2677`, name it from a declaration). evaluateSubExprsAppropriately's other caller, forTupleExpr, keeps `()` as a value. The bridges are written with the old pass's own writers (genericNarrowingFinder, extracted unchanged from dumpOverloadedMethodChaining, and generateForwardingFor's tuple-joining branch). No device of the rung's own where the code generator has one.
5. **The tests.** Each file holds one comment line; the cited sections exist (`reductions.tex:12`, "Summations and Other Reduction Expressions"; `traits.tex:424`, "Method Declarations"); the asserted values are the specification's (`SUM` of 2.5, 3.5, 0.5, 1.5 is 8.0 and their `BIG MAX` 3.5; `a + b`, `a - b` and `-a` at index 3 are 5.0, 1.0 and -3.0). The compiled checker judges each test's declarations in its `link` or `compile` step, which passed in the runs above. The three promotions changed names, keys and the `REACHED` line only.
6. **The differential**, below.
7. **The homes**: R-1169, R-643, R-1170, R-1234, R-1140 and R-1281 home 1; NEW-G-1 home 2. R-1280 was filed under 3, "since no rule decides whether the library or the code generator answers": corrected to 2 (below). NEW-G-2, met by my programs, home 2.
8. **The ledger.** `ledger.py find --open` on bridge, supertrait, AbstractMethodError, finder, nullary, FVoid, payload, first supertrait, and on walk's bounds (`breaks bound`, `walk dotted call generic`, `static argument written`) finds the rung's rows and siblings (R-1263, R-995, R-1313, R-470, R-1271, R-1268), none that holds NEW-G-1 or NEW-G-2. No row is filed CONTESTED. R-1280's whole new line narrows nothing and widens nothing; it said its repair was "open" where the worker's own result names it a settled fix in the library: corrected (below). Each line in record.md passes the template: `ledger.py rewrite 1280` and `ledger.py add` of NEW-G-1 and NEW-G-2 on a copy of the ledger under the worktree's `tmp/` wrote rows 1280, 1349 and 1350 there.
9. **The report.** The five provenance lines opened at their lines (`ladder.md:42`, `:46`, `:48`, `:52`, `:69`; `CodeGen.java:1889-1910`, `:3303`, `:8588-8589`) say what they claim. `grep -rn '~1169\b\|~643\b\|~1170\b\|~1234\b\|~1281\b\|~1140\b\|~1280\b' Specification --include=*.tex` prints nothing: no sentence of the specification is made false. The FACTS sentences quoted in record.md are F-436's, F-443's and F-451's as they stand. The ladder lines in REPORT.md are those of the worker's `ladder.sh` run on `deddc90f83`.
10. **Competing declarations.** `laterSupertraitBridges`, `parameterTypesAtInstance`, `genericNarrowingFinder` and `genericMethodFinderName` are each declared once under `ProjectFortress/src/com/sun/fortress/`; no other test file in either corpus has the name of a test that the rung or I added.
11. **The failure mode.** No edit turns a loud failure into a quiet value: each bridge forwards to the declaration that the type provides, and a call whose finder no declaration names keeps the schema's name and fails as before.

## The differential

Each program under the worktree's `tmp/rung-compiled-generic-bridges/skeptic/`, run there with `bin/fortress P.fss` (walk, whose code the rung does not change), `bin/fortress compile P.fss` and `bin/fortress run P` with the rung's build (`d76ea17e78`), and through `old-fortress.sh /home/user/fortress-base39 <worktree>/tmp/old-caches compile P.fss` and `... run P` for the old code (`tmp/old-caches-one`, a copy of the base build's `caches-one`, with `FORTRESS_LIBRARY=one`). The diff writes no mutable variable, field, `atomic` block or library state, so each ran at one thread only.

| program | what | walk | compiled, new | compiled, old |
|---|---|---|---|---|
| `SkNullaryOpr` | a nullary big operator at a call's second argument, as an operand, in a tuple, bound alone | `red`, `operand 10`, `tuple 7 3`, `bound 7` | the same | 'VerifyError: Bad type on operand stack ... FVoid ... is not assignable to ... FZZ32' |
| `SkInheritedGeneric` | inherited generic methods called by name, overloaded by arity, from a trait at a fixed instance (`IntGen extends Gen[\ZZ32\]`), and on a typed receiver | `again 5`, `once 1`, `twice 2`, `direct 9` | the same | 'NoSuchMethodError: ... Twice⟦FZZ32⟧.\=mp??Arrow?Tuple?Arrow?H,...' |
| `SkLaterBridges` | a generic narrowing two levels below an object through its second supertrait; an object's own second supertrait; a triple's tuple bridge; R-1140's shape (a type between replaces, the trait's own declaration lowest) | `a h`, `b h`, `d 2 3 4`, `e ra` | the same | 'AbstractMethodError: Receiver class SkLaterBridges$O1 does not define or inherit ... \=m??Arrow?...' |
| `SkOverrideBridge` | R-1281's shape with the override's trait parameter named as the overridden's (`W[\T\] extends S[\Box[\T\]\]`), and one trait further down | `wx 2`, `wy 3` | the same | 'NoSuchMethodError: ... SkOverrideBridge$Wx.k(fortress.CompilerBuiltin$Number)' |
| `SkBoundsLater` | GenMet5's overload by bounds reached through an object's second supertrait: `a3.n[\ZZ32\](3)`, `O3.n[\String\]("s")`, `O3.n[\ZZ32\](4)` | `c b b b` | `c a b a` | `c a b a` |
| `SkOneLib` (one library) | `SUM`, `PROD`, `BIG MIN`, `0.5 a`, `ivmap` and `map` through `Array`, `map` on a vector | `sum 6.0 prod 6.0 min 1.0`, `scale 1.5`, `ivmap 5.0`, `map 9.0`, `map through Array 6.0` | the same | 'IncompatibleClassChangeError: Class ...FVoid does not implement the requested interface \=Arrow?Tuple?fortress\|FortressLibrary\%BigOperator?...' |
| `restTest` (one library; the reserved point) | `tests/restTest.fss`, `SUM x` over a varargs parameter, which joins the gate's compiled list | exit 0 | exit 0 | 'IncompatibleClassChangeError: Class ...FVoid does not implement ...' |

Every new-code run agrees with walk except `SkBoundsLater`, where the compiled path, old and new alike, gives P-45's answer and walk does not (NEW-G-2). The bounds comparison of parameterTypesAtInstance keeps that overload apart on the later-supertrait path, as GenMet5 does on the first.

## Findings and corrections

Correction 1 and 2 are in commit `38ca7961ed`; no code changed, so no build and no suite ran.

1. **R-1280's home and its row's line.** The program compiled against the one library fails linkage (AbstractMethodError) where the checker accepts it, and the specification settles its answer, which `tests/RangeBoundedEveryForward.fss` asserts under walk: home 2 (the skill's tests-writing.md, "How a defect is recorded", item 2). Which file the repair edits does not decide the home. Its expected failure, `one_library_tests/XXXOneLibraryRunRangeEvery.test` with `OneLibraryRunRangeEveryLink.test`, asserts `((0,0)#).every(-1,-1)`'s `asDebugString`:

        Expected failure: on the old code under the one library, OneLibraryRunRangeEveryLink.test passes and XXXOneLibraryRunRangeEvery.test reports Saw expected failure: its run prints REACHED, then dies AbstractMethodError, LeftRange2D has no every at BoundedRange's descriptor
        FORTRESS_LIBRARY=one old-fortress.sh /home/user/fortress-base39 <worktree>/tmp/old-caches-one junit .../OneLibraryRunRangeEveryLink.test .../XXXOneLibraryRunRangeEvery.test
        . run .../XXXOneLibraryRunRangeEvery (1925ms) REACHED
        Caused by: java.lang.AbstractMethodError: Receiver class RangeInternals$LeftRange2D does not define or inherit an implementation of the resolved method 'abstract fortress.FortressLibrary$\=BoundedRange?Tuple?...
        Saw expected failure (Exit code != 0)
        OK (2 tests)

   On the head, `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh sk-1280 ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryRunRangeEveryLink.test XXXOneLibraryRunRangeEvery.test` (2026-12-09T02:41:04Z, the same `Expected failure:` line echoed): 'Saw expected failure (Exit code != 0)', 'OK (16 tests)'. With its `every` line removed for one run and restored (`cmp`), `junit.sh sk-1280-red ...`: '. run ... XXXOneLibraryRunRangeEvery (1319ms) REACHED', 'Did not see expected failure', 'Tests run: 2,  Failures: 1'. The row's whole new line in record.md said "Whether the library or a cast bridge answers is open", where the worker's result names the repair a settled fix in the library (`BoundedRange2D`, `Library/RangeInternals.fss:646`, answering its own `every`; `traits.tex:640-643`, `:678-679`): the line now takes that reading, as `library bug (library)`, `NEGATIVE-VERIFIED`, cited at `basic/traits.tex`, "Method Declarations", with the expected failure as its reproducer. REPORT.md's table of homes and its sentence below it are corrected to match; its Decision 7 (not repaired here) stands.
2. **NEW-G-2, a walk defect that my programs met** (not the rung's: walk's code is not in the diff). Under walk, a dotted call that writes a generic method's static argument does not read the declarations' bounds. `bin/fortress SkBoundWalkC.fss`, for `n[\T extends Object\]` in `trait A` and `n[\T extends String\]` in `trait B extends A`:

        first, written: b b; inferred: b a
        second, written: a a; inferred: b a

   (`object O extends B`, then `object O3 extends { Other, B }`; each line `O.n[\String\]("s")`, `O.n[\ZZ32\](4)`, then `O.n("s")`, `O.n(4)`), where the compiled run of the same file prints `b a` for each pair, P-45's answer (`advanced/overloading.tex:536-538`, a declaration ranges over the instances whose static arguments satisfy their bounds); in `SkBoundWalkB.fss`, `Q.n[\ZZ32\](4)` for the one declaration `n[\T extends String\](x: T)` prints `b` under walk, and `bin/fortress typecheck` refuses it, 'No such method Q.n.'. Recorded by `tests/XXXGenericMethodWrittenBoundsWalk.fss`, with its row in record.md:

        Expected failure: under walk on the old code, XXXGenericMethodWrittenBoundsWalk.fss prints FAIL from an assert (...) and exits non-zero, which the harness counts as the XXX test's expected failure
        old-fortress.sh /home/user/fortress-base39 <worktree>/tmp/old-caches XXXGenericMethodWrittenBoundsWalk.fss
        FAIL: J1/0:a =/= J1/0:b; overloading.tex, section "Declarations with Static Parameters": a String takes B's declaration, bounded by String
        exit=1

   On the head, `explorations/compile-ladder/rung-inference-walk/harness-one.sh <worktree>/tmp/.../h1 ProjectFortress/tests/XXXGenericMethodWrittenBoundsWalk.fss` (2026-12-09T02:40:51Z, `Expected failure:` echoed): 'OK Saw expected exception', 'OK (1 test)'. Its compiled run would pass: the gate's step 7 may list it.

## Where I differ from the report

- R-1280's home and the "open" of its line (above). The report's other account of R-1280 (traced, not small, not repaired, fork X2) stands.

## Contested fixes

None.

## Verdict

approved: the rung, with the two corrections of `38ca7961ed`, is right. No fix of the code, no trim, none contested.
