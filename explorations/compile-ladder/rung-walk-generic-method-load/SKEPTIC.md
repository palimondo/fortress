# Climb batch 38, rung W: the skeptic's verdict

Verdict: **approved**. The rung's four fixes (R-780, R-1139, R-1133, R-1134) do what the section asks, each test was seen failing through the harness on da7e3d7eb before the first build and passing after the last change of code, and the report and record are true as written. I fixed no defect of the change and made no trim. I added three expected failures with their rows (NEW-W-3, NEW-W-4, NEW-W-5), for defects that my programs measured, each alike on da7e3d7eb, and made NEW-W-4's notes precise. Head judged: 7bad38c66. One launch of this role worked the rung.

## What I checked

1. **Stages.** `git diff --name-only da7e3d7eb...HEAD` lists, outside the brief's stage-blind folders, only `ProjectFortress/test_library/BoundSameNameTrait.fsi` and `.fss` (the worker's) and, after my commit, `ProjectFortress/test_library/BoundUnimportedApiInner.fs[is]` and `BoundUnimportedApiOuter.fs[is]`. No stage reads `test_library/`: the count stage's target is `Library/FortressLibrary.fss` (`explorations/coordinator/tools/checker-count/run.sh:75`), and neither `run.sh` nor `explorations/coordinator/tools/distance/DistanceMulti.java` names `test_library`. The section runs no stage; the report says so (section 11).
2. **Test first.** In the worker's transcript, calls EjqA64, 2K6fWs, rdbiXN and 9ucYmi (03:32:14 to 03:33:25 UTC) each echo an `Expected failure:` line before `harness-one.sh`, on tree da7e3d7eb, and each reports `FAILURES!!!` as the line says; the first build, call V9mSLe, starts at 03:34:36. The passing run is `tmp/.../final-own.txt` at 04:12:04 on 1e977f748, `OK (13 tests)`, after the last change of code (a1f557042, 03:59). The four tests added or changed after the fix (`GenericFunctionalMethodsExcludingWalk`, `GenericMethodObjectWiderBoundNoMeetWalk`, R-1139's respelled key, R-1134's helper) were run on the old code directly through `old-fortress.sh`, each with its `Expected failure:` line (calls nvF68w, jSvJTN): the base harness was refused by the permission check (call ndUXBD, 03:46:00), and this brief also says that nobody runs anything but `old-fortress.sh` in the base build. I ran two of them again on the old code: `GenericMethodObjectWiderBoundNoMeetWalk.fss` prints `1`, rc=0, and `GenericMethodBoundsInheritedNoMeetWalk.fss` prints `3`, rc=0, so each `.test` key that asks for a refusal at load fails there.
3. **The diff.** `GenericMethod.getParams` leaves out a functional method's `self`, as `MethodClosure.adjustParameterList` does (`MethodClosure.java:56`); `GenericFunctionalMethod` extends `FGenericFunction`, not `GenericMethod`, so the top-level functional method keeps its `self` (`GenericFunctionalMethod.java:29`). `methodPairValid` reads each symbolic instance with its definer, as the Meet Rule for Dotted Methods reads `(P0, P)` against `(Q0, Q)` (`Specification/advanced/overloading.tex:417-430`). `genericMeetCovered` and `meetParams` take generic methods; `methodMeetCovered` asks for a third method whose receiver is below both. `BoundWriter.forAPIName` writes the api. No mutable state, field or atomic block is touched, so I ran no thread pair beyond what follows. I found nothing to trim.
4. **Precedent.** The worker followed `genericPairValid` and its readers for functions, and `adjustParameterList` for `self`; I found no device of the library that the rung bypassed.
5. **The tests.** Each promoted test asserts the specification's answer; `fortress typecheck` under the one library refuses the two refused programs and accepts the others (worker's calls 2cAtkc, 7tJY29, jSvJTN and `tmp/.../tc/tc.txt`). R-1139's key names the method and the rule, as the section asks. Every test carries one comment line.
6. **Differential** (below).
7. **Homes.** The worker's homes hold. My three defects have home 2 (below).
8. **Ledger.** `ledger.py find --open --all` with `walk receiver`, `declared domain`, `same parameter types`, `by the order`, `symbolic instantiation`, `one key`, `covers`, `inherited generic` and `Missing api name` prints no open row that holds NEW-W-3, NEW-W-4 or NEW-W-5; R-1248 is top-level functions with `where` clauses, R-762 a bound that names the trait's static parameter, R-735 two sibling traits' methods of one signature.
9. **Report.** Its provenance lines open where they say (`batch-36-review.md:410`, `traits.tex:424`, `overloading.tex:531` and `:417-430`, `OverloadedFunction.java:1089`, `:1470`, `:1211`, `:798-800`, `:1132`, `MethodClosure.java:56`, `Constructor.java:388`, `:216`, `:956`, `GenericMethod.java:219`, `changes.tex:3157`). The grep of the section printed on the base `changes.tex:3162`, `:3165`, `:3167` and `:6590`, as section 8 says. Walk's suite (`tmp/.../testSystem.txt`): `BUILD FAILED`, shards 238/1, 226/0, 235/0, 231/0, its one failure `XXXGenericFunctionalMethodsExcludingWalk`, 'Expected failure or exception, saw none.' (`ProjectFortress/TEST-RESULTS/system-0/...SystemJUTest.txt:433`), run on the code of a1f557042. Every sentence of FACTS and POSITIONS that record.md quotes is in the file word for word.
10. **Competing names.** `asFlat` is declared nowhere in `Library/`, `LibraryBuiltin/` or `test_library/`; each test name the rung or I add occurs once in `git ls-files`; `methodMeetCovered`, `whereOf` and `typeEnvOf` occur only in `OverloadedFunction.java`.
11. **Failure mode** (below).

## Programs run old against new

Walk on the rung's code: `FORTRESS_HOME=<tree> FORTRESS_CACHES=<tree>/tmp/rung-walk-generic-method-load/skeptic/new-caches timeout -k 5 120 bin/fortress P.fss`; walk on the old code: `timeout -k 5 120 old-fortress.sh /home/user/fortress-base38 <tree>/tmp/old-caches P.fss`; the compiled path, unchanged by the rung, on the old code: `old-fortress.sh ... compile P.fss` then `run P`. Each at `FORTRESS_THREADS=1`.

| program | walk, da7e3d7eb | walk, the rung | compiled |
|---|---|---|---|
| `SkChainGen`: `m[\T extends Number\]` in `A[\S\]`, `m[\T extends ZZ32\]` in `B[\S\] extends A[\S\]`, an object and a generic object below `B` | 2 1 2 1 | 2 1 2 1 | 2 1 2 1 |
| `SkChainGenFn`: the same as functional methods | 'at least one pair of parameters must have excluding types' | 2 1 | 'duplicate entry' (R-565) |
| `SkMeetInherited`: R-1133's three, the third in the object below `Ta` and `Tb` | 'at least one pair ...' | 1 2 3 | 1 2 3 |
| `SkMeetInTrait`: R-1139's two, the meet in a trait `Tc extends { Ta, Tb }` | 4 2 | 4 2 | |
| `SkOverrideWide`: an `override` that widens a trait's generic method's bound | 2 2 | 2 2 | 'Can't compile an override of or by a method with static parameters' |
| `SkGenObjOwn`: a generic object's own `m[\T extends ZZ32\]` beside its trait's `m[\T extends Number\]`, a parameter at the trait's `S` | 2 1 | 2 1 | 2 1 |
| `SkSelfSecond`: two generic functional methods with `self` second | 1 2 | 1 2 | |
| `SkTraitDottedBad`: an invalid pair of generic dotted methods in a generic trait, no object made | loaded | loaded (NEW-W-2, dotted too) | |
| `SkSharedKeyMeet`: three generic dotted methods of one key, the third covering the overlap | 'at least one pair ...' | 'fails the Meet Rule' (NEW-W-3) | 1 2 3 |
| `SkSharedKeyMeetFn`: the same three top-level functions | | 1 2 3 | |
| `SkSameDomainKeys3`: `Om`'s `m[\T extends Number\](x: Number)` beside `Tm`'s `m[\T extends Number\](x: T)` | 1 | 1 (NEW-W-4) | 2 |
| `SkSameDomainKeys`: `Om`'s `m[\T extends Number, V\](x: T)` beside `Tm`'s `m[\T extends Number\](x: T)` | refused, 'fails because their parameter lists have the same types' | 1 | 2 |
| `SkSameDomainKeys2`: `Om`'s `m[\T extends Number, V extends String\](x: T)` beside `Tm`'s `m[\T extends Number, V\](x: T)` | refused, the same | 2 | 2 |
| `chain/SkChainP`: an object whose component imports `Wx` only, `Wx` extending another api's `Vy` with `m[\U extends Goo\]` | 'Missing api name SkChainY' | the same (NEW-W-5) | |
| `chain/SkChainP2`: the same with that api's `Goo` imported | | 1 | |

`SkSameDomainKeys3` gave `1 1` at `FORTRESS_THREADS=1` and `=4`, three times each. The reserved points: `GenericFunctionalMethodsExcludingWalk.fss` (the program of walk's suite whose verdict changes) prints 'Failed to find any matching overload, args = (4: ZZ32,"a")', rc=1, on the old code and nothing, rc=0, on the rung's; the demo `ProjectFortress/demos/FeatherweightJava.fss` exits 0 with the same output on both (`Generator2Demo.fss` reached neither end within 120 s on either code, and draws random input).

## Defects my programs measured

Each is alike on da7e3d7eb, so none is the change's; each has home 2, an expected failure that asserts the specification's answer, and its row in record.md. `FORTRESS_LIBRARY=one bin/fortress typecheck` with the rung's build finds no error in any of the three programs (rc=0), and the compiled runs answer as the specification does.

- **NEW-W-3**, `tests/XXXGenericMethodSharedKeyMeetWalk.fss`: three generic dotted methods of one key, `m[\T extends Number\](x: T, y: ZZ32)`, `(x: ZZ32, y: T)` and `(x: ZZ32, y: ZZ32)`, are refused at load, though the third covers the overlap. They share one symbolic instantiation, and `genericMeetCovered` reads no two symbolic instances that share a static argument (`OverloadedFunction.java:1485`), where `Apart.of` makes fresh ones for functions only (`:1707`). The section's R-1133 asked for "a third declaration that holds the overlap makes the pair valid, as for the same three top-level functions"; its row's claim is of declarations that differ only in their bounds, which the rung fixed, so I recorded this case and did not widen R-1133's fix (fork X3).
- **NEW-W-4**, `tests/XXXGenericMethodReceiverEqualDomainWalk.fss`: a call on `Om` runs `Tm`'s `m[\T extends Number\](x: T)` before `Om`'s `m[\T extends Number\](x: Number)`, though `Om`'s is the more specific by its receiver. `methodDeclaredBelow` reads no receiver (`OverloadedFunction.java:2922`); each declared domain lies inside the other, so the instances decide (`moreSpecificDeclaration`), and `Tm`'s, at `ZZ32`, wins whatever the order.
- **NEW-W-5**, `tests/XXXGenericMethodBoundUnimportedApiWalk.fss` with `test_library/BoundUnimportedApiInner` and `BoundUnimportedApiOuter`: an object whose component imports `BoundUnimportedApiOuter.{Wx, callM}` stops where it is made, 'Missing api name' at `BoundUnimportedApiInner.fss:7:18-19`, the bound `Goo` of the inherited `m`. The key's symbolic instantiation evaluates the bound in the object's environment (`Constructor.java:216`). This is the step of the section's R-1134 that decision D4 did not take ("make each key's symbolic instantiation read the bound in the environment that declares it"; `explorations/coordinator/CLIMB-BATCH-38.md:731`, and fork W1, `:674`); the worker's reason, that R-1134's own test passes without it, holds, and this program shows a case that the step would reach.

The runs, on the head through the harness, each call echoing its `Expected failure:` line first:

    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/.../skeptic/hx1 XXXGenericMethodSharedKeyMeetWalk.fss XXXGenericMethodReceiverEqualDomainWalk.fss   (05:08:42Z, tree 7bad38c66)
    FAIL: a ZZ32: 1 =/= a ZZ32: 2; the object's declaration, more specific by its receiver, runs
     OK Saw expected exception
     OK Saw expected exception
    OK (2 tests)
    $ ... hx2, the methods made top-level functions and the expected value set to 1, for that run only   (05:09:14Z)
    junit.framework.AssertionFailedError: Expected failure or exception, ...
    FAILURES!!!
    Tests run: 2,  Failures: 2,  Errors: 0
    $ ... hx3 XXXGenericMethodBoundUnimportedApiWalk.fss   (05:18:15Z)
    com.sun.fortress.exceptions.ProgramError: ... ProjectFortress/test_library/BoundUnimportedApiInner.fss:7:18-19:
     OK Saw expected exception
    OK (1 test)
    $ ... hx4, with import BoundUnimportedApiInner.{Goo} added for that run only   (05:18:29Z)
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

Each file was restored from its copy (`cmp` silent). On the old code, run directly from a folder that holds the files: `XXXGenericMethodSharedKeyMeetWalk.fss` 'with generic type, at least one pair of parameters must have excluding types', rc=1; `XXXGenericMethodReceiverEqualDomainWalk.fss` 'FAIL: a ZZ32: 1 =/= a ZZ32: 2', rc=1; `XXXGenericMethodBoundUnimportedApiWalk.fss` 'Missing api name BoundUnimportedApiInner', rc=1. All twelve tests of the rung and mine in one harness call on e3b37a112 (05:21:37Z): `OK (12 tests)`.

## The failure-mode question

The rung turns three loud failures into values: R-780's and R-1123's stops and R-1134's 'Meet(Foo, Foo) not a singleton' each become the answer that the specification and the compiled run give. One turn goes to a wrong value: `SkSameDomainKeys`, refused at load on da7e3d7eb, now loads, since the receivers order the pair at load, and gives 1 where the compiled run gives 2 (NEW-W-4's cause). Whether that program is valid at all turns on P-45's sentence that the static parameters of a more specific generic declaration must line up position by position, which `overloading.tex`'s revision box calls a restriction of the compiled implementation and not a rule of the language; with lined-up static parameters (`SkSameDomainKeys2`) the rung answers 2.

## Where I differ from the report

- D4: as above, the step not taken leaves NEW-W-5, beside R-762.
- Section 1, R-1133: "Two symbolic instances that share a static argument are not read" is a departure with no home in the report; NEW-W-3 is its home now.
- `Specification/appendices/changes.tex:3190-3194` on the branch, `:3197-3201` on the base ("The interpreter refuses at load two declarations with static parameters whose parameter types, each read over its own instances, are each a subtype of the other, as dup's are") is false for two generic dotted methods of one object with one key, NEW-W-1's case; it was false on da7e3d7eb too, so it is no sentence that this change makes false, and it lies outside W's lines: for the gather.

## Commits

- 27cf5701d: the three expected failures, the four test-library files and the rows NEW-W-3, NEW-W-4 and NEW-W-5 in record.md, with F-405's added sentences and the "For FACTS" limits.
- e3b37a112: NEW-W-4's notes name what decides the call.

No code changed, so no build and no suite ran for my commits; the count and distance tables are none, as the section says, and walk's suite on the rung's code is the worker's run above.
