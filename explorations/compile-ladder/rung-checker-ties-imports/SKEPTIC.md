# Skeptic's review of rung K of climb batch 38 (rung-checker-ties-imports)

The worker's head: f4c854abb (its last code, d8df33331). One launch of the skeptic worked the rung. The branch carried REPORT.md and record.md already (f4c854abb), so the journal step wrote nothing. My commits: fe0654f24 (a correction: a test), c397e67ba (a fix), 1832b87e2 (a trim), 4e874efb3 (the fix's respelled test line), 6f3beefed (corrections of REPORT.md and record.md), and this file.

## What I checked

**The stages and the checker's time.** The worker's tables, read from its files: the count stage on d8df33331 equals the base's and `explorations/compile-ladder/climb-batch-37b/gate/checker-count.txt` (`#total 0`, `#locations 0`, `#crash none`), its `run.txt` equal after each tree's path became `TREE`; the distance stage's table differs from `climb-batch-37b/gate/distance.txt` only in `#seconds` and `#machine`, and `explorations/coordinator/tools/distance/compare.sh climb-batch-37b/gate/distance.txt <worker's table>` prints `DISTANCE SAME   0`. Both stages were started at 03:20:03 and 03:21:46 UTC, after the worker's last edit of code (03:17:56) and its commit d8df33331 (03:19:53). I ran the count stage myself, the base build and the worker's head in one session, one after the other, FORTRESS_THREADS=1, 4 CPUs, Intel Xeon @ 2.10GHz, OpenJDK 25.0.4.1, load 1.52 and 2.06 at the starts:

    time explorations/coordinator/tools/checker-count/run.sh $W/base.txt $W/base       (from /home/user/fortress-base38)
    real	1m26.022s
    time explorations/coordinator/tools/checker-count/run.sh $W/change.txt $W/change   (from the worktree at f4c854abb)
    real	1m32.965s

The worker's were 87.7 s and 96.1 s: the same order of size. My two tables are equal (`diff` prints nothing), equal to the worker's `final` table, and my two `run.txt` files are equal after the path became `TREE`, and equal to the worker's. No second pass changed code, so the worker's `change` is its final. The tables in REPORT.md are those of d8df33331: my fix c397e67ba changes the checker after them, and the gate's tables on the merged tree are the record of it.

**Test first.** In the worker's transcript, call SEteT1 at 02:28:48 UTC echoed one `Expected failure:` line for each test before `junit.sh base ... XXXGenericTieInUnitAmbiguous.test ... XXXGenericTieImportedAmbiguous.test`, on the base's code, before the first edit (02:30:40) and its first build (02:31:05). Its lines are those that recordedFailure quotes ('Saw wrong failure. compile', 'Right-hand side has type ZZ32, but declared type is Box[\ZZ32\].', 'malformed overload set not rejected', 'Tests run: 10,  Failures: 5,  Errors: 0'). One test failed another way than its line: `XXXCoercionTieAmbiguous`, expected to compile, was refused by the overloading check, 'Invalid overloading of coerce_K'; the cause is in REPORT.md, the next run (02:38:25, junit-r1144) echoed its new expectation, and the section allows the row to close with `--test none`. The last run of every test after the last change of code is ant testQuick on d8df33331, started 03:21:46: `Tests run: 1902, Failures: 0`, `BUILD SUCCESSFUL`, and ant testOneLibrary on d8df33331: `Tests run: 69, Failures: 0`.

**The diff, against the section and P-181.** R-1136: the clause `top.forall(ofThisUnit)` is gone and the clauses for P-60's tie, a candidate without a declaration and duplicates stay, as fork K1 asks. R-1145: `callType` takes the decided declaration, then P-60's tie, then an override, then the first by place. R-1144: `checkCoercionTrait` sorts by place, names the first of a covered tie and signals 'Ambiguous coercion' otherwise, through the checker's error log handed to the oracle (`STypeChecker.scala:159`). R-1142: a loop over names that two or more apis bring on demand alone, judged by `checkFunctionOverloading`, the by-name loop's sibling. R-1150: each of the unit's own declarations against the implicitly imported library's, by the No Duplicates Rule, the implicit apis read as `TopLevelEnv.java:946-982` reads them. R-579 is reported not small, as the section allows when the cure lies outside `numeralTie`; its new line adds a cause that no open row holds (`ledger.py find --open lifted`, `numeral self`, `checkApplicable`, `inferLiftedStaticParams`).

**The override clause, beyond the section.** It reads `override` without the condition of `Specification/basic/traits.tex`, "Method Declarations", that the overridden declaration's parameter type is a strict subtype of the overriding one's, which its own precedent reads (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1716`, `tsa.subtypeED(pd, od)`). No accepted program shows it: where an `override` decides a tie with a declaration that it does not override, the overriding type provides both at unrelated parameter types with nothing at their meet, and the overloading check refuses it on both codes (program 3 below). Its `inherits` walks the extends clauses by hand where the library has `STypesUtil.allSupertraits` (`STypesUtil.scala:1268-1274`); I did not trim it, since that helper reads the header's extends clauses with their static arguments, and I did not check that the two agree on every type.

**My programs.** Scratch, not committed, each run by one driver: the new code with the worktree's build and a private copy of its caches, the old code by `old-fortress.sh /home/user/fortress-base38 <private caches>`, compiled on the prelude and under walk, each under `timeout -k 5 120`, FORTRESS_THREADS=1 (the diff writes no mutable state, field or atomic block, so no run at four threads). The results:

1. `SkTieGenericEmpty`, the generic tie at excluding bounds with B's declaration first: new 'Ambiguous call to function f: ... T->String; T->ZZ32.'; old compiles and prints PASS.
2. `SkTieNonGenericEmpty`, `f(x: A): ZZ32` beside `f(x: B): String`, `trait A excludes B`, called at `X extends { A, B }`: new and old alike, the code generator stops: 'subtypeCompareTo(class com.sun.fortress.nodes.BottomType class com.sun.fortress.nodes.BottomType) is not implemented!' (`CodeGen.conditionallyCastParameter`). A finding; fixed, below.
3. `SkOverrideNotStrict`, an `override g(self, x: R)` that does not override the tied `g(self, x: S)`: new and old, 'Invalid overloading of g in object B: (A, S)->String ... and (B, R)->String'; walk on both refuses at load, 'Invalid overloading of g in B'.
4. `SkOverrideTieA`, `SkOverrideTieB`, a non-generic override tie in both orders: compiled old and new, and walk, print 'B.g'.
5. `SkOverrideGenericTie`, the shape of `XXXOverrideOverStaticParameterCompiled`: compiled old and new stop at the code generator's 'Can't compile an override in a trait or object with static parameters'; walk prints 'B.g'.
6. `SkCoercionEmptyTie` and `SkCoercionEmptyTieRev`, coercions from excluding `S` and `T` at `X extends { S, T }`: both codes compile and print PASS; the generic body passes `X` to `show(k: K)` with no coercion (`javap -c` of its class), since the bound is `BottomType`: no coercion tie is met.
7. `SkCoercionEmptyMST`, `SkCoercionEmptyMTS`, the same at a trait `M extends { S, T }`: new adds 'Ambiguous coercion in coercion to K: ... S->K; T->K.' (and 'T->K; S->K.' in the other order) to the four extends errors that old gives alone.
8. `SkDemDistinct`, two on-demand apis with `pick` at `ZZ32` and at `String`: all four runs print 'A.pick(ZZ32) B.pick(String)'.
9. `SkDemMeet`, two on-demand apis with `pick(x: S)` and `pick(x: T)`, nothing at the meet: new 'Invalid overloading of pick in component SkDemMeet'; old compiles and prints 'A.pick(S)'; walk on both prints 'B.pick(T)'. The rung's Meet face had no test (correction fe0654f24); walk's load is a defect of its own (NEW-K-1 in record.md).
10. `SkXorApi`, `SkXorUse`, an api declaring `opr XOR(a: Boolean, b: Boolean)`, imported on demand: new refuses at the api, 'There are multiple declarations of XOR ... (Boolean, Boolean)'; old stops in the code generator, 'malformed overload set not rejected'; walk prints 'false' (R-237's family).
11. `SkOwnXorOne`, the rung's XOR test under the one library (`fortress typecheck`): new 'There are multiple declarations of XOR'; old rc 0. `SkXorNamed`, the same with `import FortressLibrary.{ println }`, where the library is not imported implicitly: rc 0 on both.
12. `SkErrValidA`, `SkErrValidB`, a valid pair of the R-1145 shape in both orders: compiled old and new print 'got  3', walk 'got 3' (R-76's spacing).
13. The gate's step-7 list, `explorations/compile-ladder/gate/suite-compiled.tsv`, 295 programs, each `fortress typecheck`ed under its library on 1832b87e2's build, one at a time: 284 rc 0; the other 11 (`AsRR64GetterWalk`, the three `Cyclic*TraitHierarchyWalk`, `NumeralFoldWalk`, `NumeralMinusOnceWalk` and five `NumeralType*Walk`) print the same output on the old code, path for path, old against new ('SAME' eleven times), since `typecheck` is not the gate's compile. No listed program meets a new refusal of the checker. Of the list, only `tests/TestCompiledNestedImports.fss` imports two apis on demand, and they share no name.

**The record.** REPORT.md's five provenance lines, opened with `sed -n`: each says what its lines say, but `Functionals.scala` lines in the deviation line and the body were given without their commit, or beside 3de78a011, where they do not hold; corrected to d8df33331 (6f3beefed). record.md's F-408 sentences are false as it says; its R-579 line passes the template; its R-918 note fits. The specification: `grep -rn '~1136\|~1145\|~1144\|~1142\|~1150\|~579\b' Specification --include=*.tex` prints nothing; the Appendix I grep prints `:4575`, a past state that stays true; neither the worker's change nor mine makes a sentence false (`advanced/overloading.tex:79-92` gives P-60's exception only where the argument stands between a trait with a `comprises` clause and its listed types). Competing names: `TieNoValueAmbiguous` and `OnDemandImportsMeet` (with `OnDemandImportsMeetA`, `OnDemandImportsMeetZ`) occur nowhere else in the test folders or `ProjectFortress/src/com/sun/fortress/`.

## The fixes

**Correction fe0654f24: a test of the Meet Rule over two on-demand imports.** The rung's loop judges an on-demand-only set by every rule, but only No Duplicates had a test. `compiler_tests/XXXOnDemandImportsMeet.test`, `compile_err_contains=Invalid overloading of pick`. On the base (`old-fortress.sh ... junit .../XXXOnDemandImportsMeet.test`, 05:05:54 UTC, echoed 'Expected failure: XXXOnDemandImportsMeet red on the base's code, 'Saw wrong failure': the program compiles'):

    . compile .../ProjectFortress/compiler_tests/OnDemandImportsMeet
     Saw failure, but did not satisfy compile_err_contains; expected
    Invalid overloading of pick
    1) .../OnDemandImportsMeet(...)junit.framework.AssertionFailedError: Saw wrong failure. compile

On the worker's head (`junit.sh head ... XXXOnDemandImportsMeet.test`, 05:05:45): 'Invalid overloading of pick in component OnDemandImportsMeet', ' Saw expected failure'.

**Fix c397e67ba: a tie without static parameters at excluding types is an ambiguous call.** The finding: program 2 above. `tieType` read every tie among declarations without static parameters as P-60's, typed by the intersection of the return types, so a tie at a type that holds no value was typed `BottomType` and the code generator stopped, on the base and on the rung. Settled by P-181, "A call with no statically most applicable declaration is a static error, 'Ambiguous call', also at a type that holds no value ... The one exception is P-60's tie that a comprises clause covers." (`explorations/coordinator/POSITIONS.md:79`), and fork K1, "A tie among a unit's own declarations that the overloading check accepts is 'Ambiguous call', as through an api" (`explorations/coordinator/CLIMB-BATCH-38.md:673`). The ways: narrow `tieType` to ties whose declarations' parameter types do not exclude, so the head's last clause refuses the rest (taken); a clause before `tieType` in the head, which would leave `callType` typing such a tie by its intersection. The test, `compiler_tests/XXXTieNoValueAmbiguous.test`, `compile_err_contains=Ambiguous call to function f`, on the worker's head before my edit (05:05:45, echoed 'Expected failure: XXXTieNoValueAmbiguous red on the worker's head d8df33331, 'Saw wrong failure': ... 'subtypeCompareTo(...) is not implemented!''):

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh head ProjectFortress/compiler_tests XXXTieNoValueAmbiguous.test XXXOnDemandImportsMeet.test
    . compile ProjectFortress/compiler_tests/TieNoValueAmbiguous Compiler internal generated.:0:0:
    subtypeCompareTo(class com.sun.fortress.nodes.BottomType class com.sun.fortress.nodes.BottomType) is not implemented!
     Saw failure, but did not satisfy compile_err_contains; expected
    1) ProjectFortress/compiler_tests/TieNoValueAmbiguous(...)junit.framework.AssertionFailedError: Saw wrong failure. compile

It fails the same way on the base (05:05:54). After the fix and the trim, built (ant compileAll, the library order), `junit.sh trim` over it, my other test and every test of the rung:

    ProjectFortress/compiler_tests/TieNoValueAmbiguous.fss:11:48-50:
        Ambiguous call to function f: of the declarations applicable to an argument of type X, none is more specific than every other: A->ZZ32; B->String.
     Saw expected failure
    OK (13 tests)

Its reach, which ant testQuick on 1832b87e2 measured: an overloaded call whose argument is statically `BottomType` and whose tied declarations' parameter types exclude is refused too, P-181's "also at a type that holds no value". `compiler_tests/XXXOverrideReturnTypeNotSubtype` (a revival test, 2d22d3a35), whose `f(B, 17)` is a tie typed `String & ZZ32`, then reported 'Ambiguous call to function println: of the declarations applicable to an argument of type BottomType, none is more specific than every other: Object->(); (Any, Any)->(); ...' before its pinned override error:

    ant testQuick (1832b87e2)
    [junit] Tests run: 86, Failures: 0, Errors: 0
    [junit] Tests run: 263, Failures: 0, Errors: 0
    [junit] Tests run: 1904, Failures: 1, Errors: 0
    BUILD FAILED

4e874efb3 respells its line 13, `run(): () = println(f(B, 17))`, as `r: String = f(B, 17)` and `println(r)`, keeping the call, as the worker's decision 2 kept its three tests' sets: on the head and on the base, `junit.sh respell ... XXXOverrideReturnTypeNotSubtype.test` and `old-fortress.sh ... junit`, each ' Saw expected failure', 'the return type of the overriding declaration (B, Number)->ZZ32 ... should be a subtype of the', 'OK (1 test)'. ant testOneLibrary on 1832b87e2: `Tests run: 69, Failures: 0, Errors: 0`, `BUILD SUCCESSFUL`. The code state is 1832b87e2's; 4e874efb3 changes only the test's program, so testQuick was not run again on the same code: its other 1903 tests passed there.

**Trim 1832b87e2.** The head of a call's resolution computed `decideByOverride` twice, as a test and as the value; it now ends `decideByOverride(distinct).orElse { signal; return None }`, the form of the numeral clause above it. Built with the fix as one code state, its tests and the suites above after it.

**Corrections 6f3beefed.** REPORT.md's citations of `Functionals.scala` name d8df33331; record.md gains "The skeptic's additions": the fix and its reach, the F-408 sentence that the fix makes false ("P-60's tie is typed by its intersection where the tied declarations ... have no static parameters"), and the walk row NEW-K-1.

## Where I differ from the worker's account

- Decision 5 says that trusting the overloading check "leaves an empty-type tie unrefused" among coercions; among calls it was so: `tieType` left the non-generic empty-type tie to the code generator's crash (program 2), now refused (c397e67ba).
- The override clause is broader than `traits.tex`'s `override` (above); no accepted program differs, so I left it.
- REPORT.md, "Grep for competing declarations ... A component's own declaration": the name scan's typecheck ran on the eight demos only, by its own run list; its matches for the tests are a text match. Every program of the step-7 list typechecks on 1832b87e2 as on the base (program 13).

## Verdict

Approved: the rung, with my fix, its respelled test line, my test and my trim, is right; none of my fixes is contested.
