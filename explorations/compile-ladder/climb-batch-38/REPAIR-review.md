<!-- Climb batch 38's repair after the merged-diff review: the judge's ruling on R-1285 carried out on main, a tie's error among a unit's own declarations held until the overloading check has judged the set, the three revival tests' tied calls restored, and the record updated. -->

# Climb batch 38: the repair after the merged-diff review

Tree: `main` at `2e75625e5` (the judge's ruling, `explorations/compile-ladder/climb-batch-38/JUDGE-review.md`), base `da7e3d7eb`. Two launches of this role worked the repair: the first wrote the tests, saw them red, made the code edits, built, ran the library order, the five tests, the keyed tests and the one library's two keyed tests, probed a held tie beside another type error, and was stopped with the session's process while `ant testQuick` ran; the second read the first's transcript and logs, ran nothing again whose log was whole, ran the six compiled tests again together with the one test the first added last, ran `ant testQuick` again whole, ran two probes, and wrote the record and the commit.

## What changed and why

The ruling's steps 1 to 5, in order:

1. The three revival tests get back the tied call that rung K's decision 2 removed, word for word as at `da7e3d7eb` (`git diff da7e3d7eb -- ProjectFortress/compiler_tests/DottedMethodMeetBothBodies.fss ProjectFortress/compiler_tests/GenericBoundsNoMeet.fss ProjectFortress/compiler_tests/XXXGenericPairFreeArgument.fss` prints nothing): `DottedMethodMeetBothBodies.fss:15` `println(C.m(0))`, `GenericBoundsNoMeet.fss:16` `println(sort(ListI[\C\]))`, `XXXGenericPairFreeArgument.fss:15` `println(o(Mixed, Box[\ZZ32\]))`. Each `.test` keeps its key.
2. `ProjectFortress/compiler_tests/GenericMethodBoundsInheritedNoMeetCompiled.fss` is the program of `ProjectFortress/tests/GenericMethodBoundsInheritedNoMeetWalk.fss:6-21`; `GenericMethodBoundsInheritedNoMeetCompiledB.fss` declares `trait Tb` before `trait Ta` and `object Both extends { Tb, Ta }`. Their `.test` files, `XXXGenericMethodBoundsInheritedNoMeetCompiled.test` and `XXXGenericMethodBoundsInheritedNoMeetCompiledB.test`, key `compile_err_contains=Invalid overloading of tb in object Both`.
3. `ErrorLog` (`ProjectFortress/src/com/sun/fortress/scala_src/useful/ErrorLog.scala:18-45`) gains the list `held` and `hold(error)`, which calls `signal` and marks the error held only where this log stored it (`:38-41`). `TryErrorLog` and `DummyErrorLog` are unchanged: their `signal` throws or stores nothing, so `hold` is their `signal`, and a try checker still fails on the error. `STypeChecker.hold(hasAt, msg)` sits beside the `signal` helpers (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/STypeChecker.scala:285-286`).
4. In `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala`, the base's `unitFile` and `ofThisUnit` are back beside `duplicates` (`:1255-1257`). The head's last clause passes `top.forall(ofThisUnit)` to `signalAmbiguity` (`:1291`), whose new parameter `held` signals through `hold` (`:1398-1423`). `return None`, the `quiet` test, the order of the clauses, the coercion tie's clause (`:1270-1277`) and a tie with an imported declaration are as they were. The comment at `:1285-1289` says that such a tie's error waits for the overloading check, whose refusal of the set is reported in its place (fork K1).
5. In `ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java`: where the type check's errors are all held errors of its log and no stage before found any, they are kept aside in `heldErrors`, before the `TypeCheckerResult` is made (`:253-262`); the assertion that no inference variable is left is skipped while any are kept (`:275-280`, R-291's assertion); an error of the well-formedness check is reported with them (`:282-287`); after the overloading check, its refusal is reported in their place, and where it refuses nothing they are reported (`:290-298`).

So a tie among a unit's own declarations is 'Ambiguous call' (or 'Ambiguous method invocation') where the overloading check refuses nothing, and the check's refusal where it refuses a set, in either order of the declarations. The repair changes the error reported, not the verdict: no program that the merged tree refuses compiles, and none that it compiles is refused.

## Tests

The five tests of steps 1 and 2, on the merged tree's code before the edit, `ONE_JVM=1 timeout -k 5 600 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh red ProjectFortress/compiler_tests XXXDottedMethodMeetBothBodies.test XXXGenericBoundsNoMeet.test XXXGenericPairFreeArgument.test XXXGenericMethodBoundsInheritedNoMeetCompiled.test XXXGenericMethodBoundsInheritedNoMeetCompiledB.test`, 2026-12-07T07:59:23Z:

    Expected failure: on the merged tree (before the repair's code), each of the five XXX compile tests is red: the three restored ones and the two R-1285 ones report the call's 'Ambiguous ...' in place of the key 'Invalid overloading of ...', so the harness prints 'Saw wrong failure' for each.
        Ambiguous method invocation C.m: of the declarations applicable to an argument of type NaturalNumeral[\1,10,0\], none is more specific than every other: Number->ZZ32; Number->ZZ32.
        Ambiguous call to function sort: of the declarations applicable to an argument of type ListI[\C\], none is more specific than every other: ListI[\P\]->SortedListI[\P\]; ListI[\P\]->SortedListI[\P\].
        Ambiguous call to function o: of the declarations applicable to an argument of type (Mixed, Box[\ZZ32\]), none is more specific than every other: (P[\T\], Box[\T\])->String; (Q[\U\], Box[\T\])->String.
        Ambiguous method invocation Both.tb: of the declarations applicable to an argument of type ZZ32, none is more specific than every other: U->ZZ32; U->ZZ32.
    Tests run: 5,  Failures: 5,  Errors: 0

The three messages are those that rung K's `REPORT.md:119-121` quotes; both orders of R-1285's program print the fourth.

After the edit (`ant compileAll`, which started the caches again, then the library order, five jars), the five and the test of the next section, the six `.test` files that the repair adds or changes, in one JVM, `ONE_JVM=1 timeout -k 5 600 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh repair ProjectFortress/compiler_tests XXXDottedMethodMeetBothBodies.test XXXGenericBoundsNoMeet.test XXXGenericPairFreeArgument.test XXXGenericMethodBoundsInheritedNoMeetCompiled.test XXXGenericMethodBoundsInheritedNoMeetCompiledB.test XXXGenericMethodNoMeetTieBesideTypeError.test`, 2026-12-07T08:18:26Z:

        Invalid overloading of m in object C:
        Invalid overloading of sort in component GenericBoundsNoMeet:
        Invalid overloading of o in component XXXGenericPairFreeArgument:
        Invalid overloading of tb in object Both:
        Invalid overloading of tb in object Both:
        Right-hand side has type ZZ32, but declared type is String.
        Ambiguous method invocation Both.tb: of the declarations applicable to an argument of type ZZ32, none is more specific than every other: U->ZZ32; U->ZZ32.
    OK (6 tests)

each with 'Saw expected failure'.

F-434's tests and every compiled `.test` that keys 'Invalid overloading', 'Ambiguous', 'multiple declarations', 'should be a subtype of the' or 'Overload violation' (74 files of `compiler_tests`, with `CoercionTieCovered.test`, 76 files), in one JVM, `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh keyed ProjectFortress/compiler_tests <the 76>`, 2026-12-07T08:02:30Z: 'OK (78 tests)', no 'Saw wrong failure'. Of F-434's tests, each `compile` 'Saw expected failure' and `CoercionTieCovered`'s run 'Passed'; the two whose sets the check accepts still read 'Ambiguous call':

        Ambiguous call to function f1: of the declarations applicable to an argument of type X, none is more specific than every other: T->ZZ32; T->String.
        Ambiguous call to function f: of the declarations applicable to an argument of type X, none is more specific than every other: A->ZZ32; B->String.

The one library's two keyed tests, `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onekeyed ProjectFortress/one_library_tests XXXOneLibraryIntegralNumeral.test XXXOneLibraryRoundNumeral.test`: 'OK (2 tests)'. No key changed, and none was respelled.

The whole suites for a checker edit, `ant testQuick`, from 2026-12-07T08:18:43Z, on the code above, `ant testQuick` in the background:

        [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 100.086 sec
        [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 143.14 sec
        [junit] Tests run: 1917, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 504.442 sec
    BUILD SUCCESSFUL
    Total time: 8 minutes 47 seconds

Its lines for the six tests each read 'Saw expected failure', as `compile /home/user/fortress/ProjectFortress/compiler_tests/GenericMethodBoundsInheritedNoMeetCompiledB  Saw expected failure`.

`ProjectFortress/tests/GenericMethodBoundsInheritedNoMeetWalk.fss`, compiled as the gate's step 7 compiles it (a copy, `timeout -k 5 120 bin/fortress compile GenericMethodBoundsInheritedNoMeetWalk.fss`, then the same with `FORTRESS_LIBRARY=one`), is refused under each library as the set's refusal, which does not meet its walk key 'fails the Meet Rule':

        Invalid overloading of tb in object Both:
         [\U extends Number\](Ta, U)->ZZ32 @ .../GenericMethodBoundsInheritedNoMeetWalk.fss:7:5-42
     and [\U extends ZZ32\](Tb, U)->ZZ32 @ .../GenericMethodBoundsInheritedNoMeetWalk.fss:11:5-40
    File GenericMethodBoundsInheritedNoMeetWalk.fss has 1 error.

So it gets no row, as `GenericMethodObjectWiderBoundNoMeetWalk` (`RECORD.md`, the candidates of the gate's step 7).

## Defects

- R-1285: repaired, its test `compiler_tests/XXXGenericMethodBoundsInheritedNoMeetCompiled.test` and its other order `XXXGenericMethodBoundsInheritedNoMeetCompiledB.test`. Its reproducer is rewritten to the first; its close follows this commit (below).
- R-1286, recorded by a test that pins today's message and a row: beside another error of the type check, a call of the tie that a set the overloading check refuses leaves is still reported as ambiguous. The program of `compiler_tests/GenericMethodNoMeetTieBesideTypeError.fss` adds `s: String = n` to R-1285's: 'Right-hand side has type ZZ32, but declared type is String.' and 'Ambiguous method invocation Both.tb' (the run above). Step 5 sets the held errors aside only where they are all of the type check's errors, so beside another they are reported as before the repair, and the checker stops before the overloading check. Without the tied call, the set's refusal is not reported either, since the checker stops at the type check: a copy of the program with `println("ran")` in its place, `timeout -k 5 120 bin/fortress compile NoCallBesideTypeError.fss` on the repaired tree, prints 'Right-hand side has type ZZ32, but declared type is String.' and 'File NoCallBesideTypeError.fss has 1 error.' The test keys today's message: a compile test cannot key the set's refusal while another refusal shows. Read in the code, no run: the same beside an error of the well-formedness check (`StaticChecker.java:282-287`).

## Deviations from the ruling

1. Step 7(a) asks to close R-1285 with the fix's commit. `ledger.py close` takes a commit already in `HEAD` (`explorations/coordinator/tools/ledger.py:1006`, `commit_in_head`), and this stage makes one commit, so R-1285 is rewritten here and closes after it: `python3 explorations/coordinator/tools/ledger.py close 1285 --commit <this commit> --test XXXGenericMethodBoundsInheritedNoMeetCompiled`, as climb batch 35's gate repair left R-1100's close (`explorations/compile-ladder/climb-batch-35/REPAIR-gate.md`, "Deviations from the ruling", 5).
2. Beyond the ruling, one more test and one more row, for the defect above, which the first launch's probe measured on the repaired code.

## The points that hold the push

hold.1, from rung K: settled. In every compile in which the overloading check runs, a set that it refuses is reported by its refusal, in both orders of the declarations, and the three revival tests check it with their tied calls back; a set that it accepts still gets 'Ambiguous call'. The run of the six tests above:

        Invalid overloading of m in object C:
        Invalid overloading of tb in object Both:
        Invalid overloading of tb in object Both:
    OK (6 tests)

and the keyed run's 'Ambiguous call to function f1' and 'OK (78 tests)'. Where another error stops the checker before the overloading check, the set's refusal is not reported with or without the tied call, so the tie's error masks nothing there; that the tie is reported as ambiguous there is R-1286, and the item for the curator below.

## Points to report

- Files of the 2012 tree edited: `StaticChecker.java`, `ErrorLog.scala`, `STypeChecker.scala` and `Functionals.scala`, at the lines above.
- Lines of revival tests restored: the three tied calls of step 1, which rung K's decision 2 had removed.
- No model line, no line of the library and no team test changes.

## Open rows that cite the files edited, and stay

- `StaticChecker.java`: R-69 (`fortress typecheck` checks against the compiler's prelude), R-833 (walk runs without the checker), R-371 (walk's `excludes` against `extends`), R-1063 (a grammar api's template under the one library): none of them reads the stage order. R-291 (the post-typecheck assertion on a template): the assertion is skipped only while held errors are kept aside, and R-291's crash comes with none, so it stays as it is.
- `STypeChecker.scala`: R-392 (a type ascription coerces), not touched.
- `Functionals.scala`: R-470, R-506, R-507, R-705, R-756, R-764, R-805, R-1007, R-1012, R-1015, R-400, R-446, R-1009, R-1143, R-1257, R-579, R-1017, R-1008, R-480, R-482, R-1085, each as rung K's `REPORT.md`, "Points to report", gives it (fork X3); R-1285 closes after this commit.
- `ErrorLog.scala`: no row cites it.

## Sentences of the specification made false

None. `grep -rn '~1136\|~1145\|~1144\|~1142\|~1150\|~579\b\|~1285' Specification --include=*.tex` prints nothing; `grep -n -i 'first by place\|order of their places\|identity hash' Specification/appendices/changes.tex` prints `:4575`, a past state that stays true. No file under `Specification/` changed, so the specification was not built.

## Decisions

1. The ruling's mechanism, as it gives it, way (a) of its item for the curator. Not taken: (b) and (c), for the reasons the ruling gives.
2. The held tie beside another error: reported, as step 5 gives it ("Otherwise add them as now"; "report the kept errors with them"), and recorded as R-1286. Not taken: dropping the held errors beside another error, which would defer an accepted set's 'Ambiguous call' and hide the root of any error that follows from the unresolved call; no decision on record says which, so it goes to the curator with judge-review.1.
3. `ErrorLog.hold` marks an error held only where `signal` stored it (`errors.headOption.exists(_ eq error)`), so `TryErrorLog` and `DummyErrorLog`, unchanged, hold nothing. Not taken: overriding `hold` in the two logs, which the ruling asks to keep as they are.

## For FACTS

F-434 rewritten (`record.py set`): its R-1285 limit goes; a tie among the unit's own declarations is 'Ambiguous call' where the overloading check refuses nothing, else the check's refusal; R-1286 added to its limits; the two new tests added.

## For the curator

judge-review.1, the repair's mechanism, in `explorations/coordinator/PLAN.md`, "Off the path, parked", "Climb batch 38, listed for his review" (`:811`), with the measured cost of R-1286.
