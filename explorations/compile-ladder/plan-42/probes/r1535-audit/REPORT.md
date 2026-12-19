<!-- R-1535's audit: a probe on run 2's landed tree (09528d13be), in a worktree seeded from /home/user/fortress-base42c. It finds why the compiled checker accepts a dotted call through two unrelated bounds, makes the change, and measures which dotted calls of the one library, its suites and microGPT's three programs the change moves. Nothing here is landed; fix.patch is the change and the test, audit.patch the instrumentation. -->

# R-1535's audit: a tie of dotted declarations, read by its parameter types alone

## The answer

- **The cause is not the comparison.** The checker already compares two dotted declarations by their receivers and their parameter types both, as `Specification/basic/overloading.tex:364-367` asks. The call `x.s(Dog)` passes because of the tie path `tieType` (`scala_src/typechecker/impls/Functionals.scala:1211-1229` at 09528d13be). Its tests read a tie by its parameter types alone. They take two incomparable dotted declarations whose parameter types differ, and do not exclude each other, as the comprises tie of P-60. The call is then typed by the meet of the return types and keeps the first declaration by place (`:1500-1502`). Ledger R-1535's notes point to the comparison, `moreSpecificDeclared`, which is not the cause. They also say that the fix "changes every dotted call's choice", which it does not.
- **The change** (`fix.patch`): `tieType` takes no tie among dotted methods. The overloading check accepts a set of dotted methods by specificity, the Meet Rule or exclusion, and never by coverage (`OverloadingChecker.scala:1058`, `if (fsp != gsp || (isMethod && fsp.isEmpty)) false`). So no tie of dotted declarations is the comprises tie. Such a tie now goes on to the override's decision (`decideByOverride`, `:1302-1305`), else to 'Ambiguous method invocation', 'Ambiguous setter assignment' or 'Ambiguous getter read'. The change is one condition in `tieType`, and nothing else changes.
- **What it moves.** The checker resolves 10,513 dotted call sites in the one library's components, its suites and microGPT's three programs. 3,129 of them have two or more applicable declarations. The change moves 8 of them, all in tests:
  - 7 choose another declaration. Each is a call that an `override` decides: the base names the overridden declaration, and the change names the overriding one.
  - 1 becomes ambiguous, in a program whose overload set the checker already refuses. The program's verdict does not change.
  - None of the 2,195 sites in the library moves, and none of the 393 sites in microGPT's three programs and their vocabulary.
  - No call's type changes.
- **Measured with the change:**
  - `ant testQuick`: 1,688, 105 and 69 tests, no failure. The extended `compiler_tests/XXXTwoBoundsMemberAmbiguousChecker` is green.
  - `ant testOneLibrary`: 892 tests, no failure.
  - The count stage: total 0.
  - The moved programs on the compiled path: the same verdicts as on the base.
  - microGPT compiled: 3 of 3 pass.
- **A sibling stays open.** The functional-method form of R-1535, `s(x, Dog)` for `s(self, d: Dog)` in `A` and `s(self, a: Animal)` in `B`, is accepted on the base and with the change (`FmTwoBounds.fss`; draft row below). Its fix needs a coverage test, not an exclusion, since sets of functional methods are accepted by coverage.

## 1. The cause

The order of a call's candidates compares dotted declarations with their receivers:

- **`minimal` and the sort.** They read `moreSpecificCandidate` (`scala_src/useful/STypesUtil.scala:1316-1356`). For two dotted methods, it puts the receiver before the parameters as the first element of the domain (`getDomainAndSelfType`, `:2484-2489`).
- **`above`.** `decide` reads `above` (`Functionals.scala:1243`), which calls `CoercionOracle.moreSpecificDeclared` (`CoercionOracle.scala:87-90`). That method calls `OverloadingOracle.lteq` (`OverloadingOracle.scala:68-72`), which compares `makeDomainWithSelfFromArrow` domains (`types/TypeSchemaAnalyzer.scala:55-59`). There too the receiver of a dotted method (self position -1) comes first.

An instrumented copy of the base's `Functionals.scala` printed both relations for the two candidates of `x.s(Dog)` in the getter probe's `GmCallTwoBounds.fss`. It compiled against the prelude, with the copy compiled into a scratch folder ahead of the build on the class path. Each line shows Dog->() not more specific than Animal->(), although `Dog` extends `Animal`, because the receivers `A` and `B` are unrelated:

    ms(Dog->(),Animal->())=false above=false
    ms(Animal->(),Dog->())=false above=false
    decide=None tieType=Some(()) span=...

So `top` holds both declarations, and `decide` finds no head. `tieType(top)` is `Some(())`, so the chain at `:1500` takes `sorted.headOption`, `A`'s declaration, the first by place. `tieType`'s tests read `paramTypes` (`:1175`), the parameter types of the candidates without the receiver:

- `sameTypes` refuses the tie only where the parameter types are the same. So getters (`()` and `()`) and `x.m()` were already refused: R-1113's cases, lines 22 to 25 of `GmCallTwoBounds.fss`.
- The exclusion test refuses it only where two parameter types exclude each other.

`Dog` and `Animal` neither are the same nor exclude, so the tie stands. Reading the receivers in those two tests would not help: `(A)` and `(B)` differ, so it would accept `x.m()` too. The tie is wrong because nothing covers it. The comprises tie of P-60 stands only where declarations below the tied ones cover their overlap. The overloading check verifies this for functions and functional methods, and never for dotted methods (`OverloadingChecker.scala:1051-1068`, and the receiver dropped for dotted methods at `:731`).

The same position of `tieType`, ahead of `decideByOverride` in the chain at `:1500-1508` and in `callType` (`:1310-1316`), is why a dotted call that an `override` decides names the overridden declaration on the base (section 4).

## 2. The change

`fix.patch` applies to 09528d13be (`git apply --cached --check` on an index read from it: "fix.patch applies to 09528d13be"). It holds:

- `Functionals.scala`: `def dotted(c: Ranked) = c._1.fnl.exists(_.isInstanceOf[Method])`, and `!top.exists(dotted)` among `tieType`'s conditions, with the reason in its comment. `Method` is the index class of dotted methods, getters and setters (`compiler/index/Method.java:33`). A functional method's index class is `FunctionalMethod`, a `Function` (`FunctionalMethod.java:35`), so functional methods keep the tie.
- `compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.fss` and `.test`. The program gains a setter `w` and a method `s` in `A` (at `Dog`) and in `B` (at `Animal`), and four calls: `x.w := Dog` and `x.s(Dog)` through `X extends { A, B }` and `{ B, A }`. The members are reordered, getters and setters before methods, which the checker asks for ('Field/getter/setter declarations should come before method declarations.'). The keys become `has 8 errors.` and one `compile_err_matches` that finds the getter's message, two 'Ambiguous setter assignment X.w: ' and two 'Ambiguous method invocation X.s: '. This is the test that asserts cases of this kind, so the cases go into it.

The test, on the base's code, before the build of the change:

    Expected failure: on the base, the compile reports 4 errors (none for the assignments and the calls of s), so the harness reports the XXX compile test red, its key 'has 8 errors.' unmet
    $ explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base42c <tree>/tmp/old-caches junit <tree>/ProjectFortress/compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.test
    File XXXTwoBoundsMemberAmbiguousChecker.fss has 4 errors.
     Saw failure, but did not satisfy compile_err_contains; expected
    File XXXTwoBoundsMemberAmbiguousChecker.fss has 8 errors.
    Tests run: 1,  Failures: 1,  Errors: 0

With the change, in `ant testQuick`: `compile .../compiler_tests/XXXTwoBoundsMemberAmbiguousChecker  Saw expected failure`, which is green. The reproducer, `GmCallTwoBounds.fss`, compiled against the prelude with the change: 'File GmCallTwoBounds.fss has 8 errors.', at lines 22 to 25 as before and now at 34 to 37: 'Ambiguous setter assignment T.v: ... Dog->(); Animal->().' and 'Ambiguous method invocation T.s: ...'.

## 3. The audit: how it was measured

`audit.patch` applies to 09528d13be. It holds the change under a switch, plus the instrumentation (`object R1535Audit`; `auditDotted` in `Functionals.scala`):

- With `R1535_AUDIT=<folder>` set, the checker keeps the base's behaviour: a dotted tie stays the comprises tie.
- At each entry to `typedApplicationOfChecked` with a dotted method among the candidates, it resolves the call twice more in try checkers (`STypeCheckerFactory.makeTryChecker`), as the base and with the change. It compares the head declaration (its trait, arrow and span) and the call's type.
- It writes one line for each distinct call to `<folder>/audit-<pid>.tsv`. The kinds are `CALL` (one applicable declaration, the same result), `CONTESTED` (two or more applicable, the same result), `MOVED` (another head), `TYPE` (the same head, another type), `REFUSED` (an error with the change), `ACCEPTED`, `ERRORBOTH` and `ERRORDIFF`.

Every dotted call reaches that entry: method calls and getter and setter accesses through `checkDottedCall` (`Functionals.scala:2331`), and subscripts and subscripted assignments through `typedApplication`. `tieType` is local to that method, so the audit sees every call that the change can move directly.

The audit build ran, each line with the variable set:

| What | Command (from the tree's root, the setup lines of the skill) | Result |
|---|---|---|
| the one library's fourteen components and `one_library_tests/` | `R1535_AUDIT=... ant testOneLibrary` | BUILD SUCCESSFUL, Tests run: 892, Failures: 0 |
| `compiler_tests/`, `parser_tests/`, `other_compiler_tests/`, `library_tests/` (the prelude) | `R1535_AUDIT=... ant testQuick` | 105 and 69 tests, no failure; 1,688 tests, 1 failure: the extended test, red as on the base |
| the 1,088 programs of `tests/`, typechecked under the one library | `R1535_AUDIT=... FORTRESS_LIBRARY=one FORTRESS_CACHES=<private> ../bin/fortress junit <half of 1,088 generated .test files>`, two JVMs | Tests run: 544 twice. 618 typecheck clean; the rest stop at errors of walk-only programs, and the audit sees the calls that the checker reached |
| microGPT's three quick programs and their vocabulary, the one library | `R1535_AUDIT=... MG_TREE=<tree> explorations/coordinator/tools/mg-compiled.sh <work>/run audit` | all 3: passed=3 of 3 |

Under the audit, every suite gave the base's verdicts, so the instrumentation did not change what the checker decides. Its one failure is the extended test, which expects the change.

The tally, by `python3 -I tally.py <tree> <the four log folders>`, counts each call site once, under the most telling kind among its lines:

| Group | Sites | MOVED | REFUSED | CONTESTED | ERRORBOTH | CALL |
|---|---|---|---|---|---|---|
| library (`Library/`, `LibraryBuiltin/`) | 2,195 | 0 | 0 | 1,050 | 0 | 1,145 |
| microGPT C4 (`MicroGptFlatQuick` and imports) | 142 | 0 | 0 | 69 | 0 | 73 |
| microGPT APL (`MicroGptAplQuick` and imports) | 155 | 0 | 0 | 83 | 0 | 72 |
| microGPT C5 (`MicroGptQuick` and imports) | 96 | 0 | 0 | 46 | 0 | 50 |
| `one_library_tests/` | 725 | 1 | 0 | 320 | 0 | 404 |
| `tests/` | 5,490 | 4 | 1 | 1,428 | 35 | 4,022 |
| `compiler_tests/`, `parser_tests/` | 1,456 | 2 | 0 | 101 | 18 | 1,335 |
| `other_compiler_tests/` | 73 | 0 | 0 | 19 | 0 | 54 |
| `library_tests/` | 181 | 0 | 0 | 13 | 0 | 168 |
| all | 10,513 | 7 | 1 | 3,129 | 53 | 7,323 |

The table leaves out the four sites that the extended test adds (lines 26 to 29), each `REFUSED`. The library's sites are the fourteen components', and those of `File.fss`, `FileSupport.fss` and `System.fss` that the suites and microGPT compiled. Its 1,050 contested sites are mostly subscripts and getters with a declaration at each of a type and its supertrait, and every one keeps its head. No line is `TYPE`, `ACCEPTED` or `ERRORDIFF`. The microGPT sites cover the three programs' files and their vocabulary (`FlatArrays`, `FlatData`, `FlatArrays2`, `FlatData2`, `AplMg`, `ArrayAlgebra`, `MicroGptData`).

Limits of the audit:

- **Second-order moves.** It compares each call with its arguments typed as on the base. A moved call whose type changed could move the call around it. No moved call's type changed, so none can. The change's own suites (section 5) confirm it.
- **Calls not reached.** It sees only calls that the checker reaches. A program of `tests/` that stops before a call, for instance at a 'Missing parameter type', hides that call from both runs.
- **Components not compiled.** The library's other components, outside the fourteen and the three above, were not compiled. No suite compiles them.

## 4. The calls whose choice moves

All seven moves are one kind. An object or trait declares a dotted method with the modifier `override`, which widens an inherited one's parameter from `ZZ32` to `Number`. A call at a `ZZ32` argument has both as candidates (`findMethodsInTraitHierarchy` lists the overridden one too). Neither is more specific, since the receivers rise as the parameter types fall. On the base, `tieType` takes them as the comprises tie and keeps the overridden declaration, the first by place. With the change, `decideByOverride` names the override. The overriding declaration is the one that `Specification/basic/traits.tex`, "Method Declarations", says the type has: the type does not inherit the overridden one. The return types are equal in each case, so no type changes.

| Call | Base names | The change names |
|---|---|---|
| `compiler_tests/OverrideModifierCodeGeneration.fss:17`, `B.g(17)` | `A.g(other: ZZ32)` | `B.g(other: Number)`, the override |
| `compiler_tests/OverrideFunctionalMethodWiden.fss:17`, `B.g(17)` | `A.g(ZZ32)` | `B.g(Number)` |
| `one_library_tests/OverrideAbstractMethodWiden.fss:20`, `C.g(17)` | `A.g(ZZ32)`, abstract | `C.g(Number)` |
| `tests/disp0.fss:28`, `B.g(17)` | `A.g(ZZ32)` | `B.g(Number)` |
| `tests/OverrideInTraitWalk.fss:18`, `Wo.dot(3)` | `S.dot(x: ZZ32)` | `W.dot(x: Number)` |
| `tests/OverrideKeepsOtherOverloadsWalk.fss:44`, `B.g(n)` | `A.g(ZZ32)` | `B.g(Number)` |
| `tests/OverrideKeepsOtherOverloadsWalk.fss:47`, `C.h(n)` | `G2.h(x: ZZ32)` | `C.h(x: Number)` |

One call becomes ambiguous: `tests/DottedMethodMeetOwnWiderWalk.fss:16`, `O.m(n)`, for `O`'s own `m(x: Any)` beside `T`'s `m(x: ZZ32)`. The program is written to be refused, since the set has no declaration at its meet. On the base, the call takes `T.m` through the tie. With the change, its 'Ambiguous method invocation O.m' is held for the overloading check, whose refusal takes its place. The verdict is the same on both: 'Invalid overloading of m in object O', 'has 1 error.' (the base's typecheck in the audit's run, and the change's typecheck under the one library).

On the compiled path, each moved call now calls the override's method directly. In `OverrideAbstractMethodWiden`'s jar, the base calls `C.g:(FZZ32)` and the change `C.g:(Number)` (`javap -c`). Each runs the override's body, as before.

## 5. Measured with the change

On the change's build (`fix.patch` applied, `ant compileAll`):

- `ant testQuick`: BUILD SUCCESSFUL, Tests run: 105, 69 and 1688, Failures: 0 each. `OverrideModifierCodeGeneration`'s run passed (`run_out_equals=f PASS\ng PASS\n`). `OverrideFunctionalMethodWiden` typechecks.
- `ant testOneLibrary`: BUILD SUCCESSFUL, Tests run: 892, Failures: 0. `OverrideAbstractMethodWiden` typechecks.
- The count stage, `explorations/coordinator/tools/checker-count/run.sh`: `#total 0`, `#locations 0`, `#crash none`, every api 0, in 1m48s. This is a smoke run: no base was timed beside it.
- The moved programs of `tests/` on the compiled path, through `explorations/coordinator/tools/suite-compiled/run.sh` on a list of four under the one library: `disp0`, `OverrideInTraitWalk` and `DottedMethodMeetOwnWiderWalk` (refused as its `.test` names) PASS. `OverrideKeepsOtherOverloadsWalk` stops at the code generator's wall 'Can't compile an override of or by a method with static parameters of its own yet. node = k', on the base too (`old-fortress.sh` with `FORTRESS_LIBRARY=one`). It is not in the gate's list.
- `OverrideAbstractMethodWiden` compiled and run under the one library: 'f PASS', 'g PASS', on the base's code and with the change.
- microGPT, `mg-compiled.sh` on the change's build: rc=0 for `MicroGptFlatQuick`, `MicroGptAplQuick` and `MicroGptQuick`, 'all 3: secs=235 passed=3 of 3'.
- The functional-method sibling `FmTwoBounds.fss`, against the prelude: compile rc 0 with no error, on the base and with the change.

Not run: `ant testSystem`, the gate's step 7 whole, the demos and the distance stage. The change touches only the checker, which walk does not run, and the count stage covers the library's check.

## 6. The rung: what a planner can brief from

**Goal.** The compiled checker refuses a dotted call, a getter read or a setter assignment whose applicable declarations tie, unless an `override` decides it. The comprises tie is never a tie of dotted methods. This closes R-1535 (P-181; `basic/overloading.tex`, "Overloading Resolution").

**The change.** `fix.patch`, applied to the base, gives one condition in `tieType` with its comment (`Functionals.scala`) and the extended test. No library or test program changes besides the one test.

**The tests that observe it:**

- `compiler_tests/XXXTwoBoundsMemberAmbiguousChecker` (in the patch): red on the base, green with the change (section 2). It asserts the four R-1535 cases, both orders of the bounds, for a setter assignment and a method call.
- Guards that pass on the base and with the change, and turn red if the change reached too far:
  - the moved calls' programs: `compiler_tests/OverrideModifierCodeGeneration` (a run with `run_out_equals`), `compiler_tests/OverrideFunctionalMethodWiden`, `one_library_tests/OverrideAbstractMethodWiden`, `tests/disp0`, `tests/OverrideInTraitWalk` (the gate's step 7 runs these two compiled), `tests/OverrideKeepsOtherOverloadsWalk` (walk) and `tests/DottedMethodMeetOwnWiderWalk` (its refusal, under walk and in step 7);
  - the comprises tie's tests, which keep the tie for functions and functional methods: `compiler_tests/ComprisesBetweenTwoClosed`, the `Comprises*` and `CallerParamTwoBoundsClosedTrait` tests, all green in testQuick with the change.
- No test of the override's static choice. No program observes it: the types and the runs are the same.

**The calls whose choice moves.**

- 7 call sites name another declaration, the override (section 4).
- 1 call site's error is held and replaced by the same refusal as before.
- 0 of the library's 2,195 sites move, and 0 of microGPT's 393.
- The four new sites of the test become ambiguous.

**What it runs.** It is a checker change, so the skill's `compiler.md`, "If you change the checker", applies whole: `ant testQuick`, then `ant testOneLibrary` (both measured green here), the count stage before and after (0 here), and the timing of the checker against the base. This probe did not time it. `MethodSizeJUTest` was not run: the change adds one local `def` and one condition, and no method of `Walker`.

**Boundaries.**

- The change keeps functional methods in `tieType`. Their form of the defect (`FmTwoBounds.fss`; draft row A) needs a coverage test of the tied declarations, as `OverloadingOracle.coversOverlap` makes for the overloading check (`OverloadingOracle.scala:228-279`). An exclusion would refuse the comprises ties that `ComprisesMeet*` and `ComprisesBetweenTwoClosed` assert. That fix changes calls of functions and functional methods, so it needs its own audit. This audit's instrumentation, switched from `Method` to a check on the candidates' arrows, is the way to run one.
- If a later change lets the overloading check accept a set of dotted methods by coverage, `tieType` must then admit a covered dotted tie, with the receivers in the coverage test.

## Defects

- **R-1535.** Its cause is measured (section 1), and `fix.patch` repairs it with the test in the patch, how a defect is recorded, way 1. The patch is not landed, so the row stays open. Its notes are wrong on the cause and on the reach of the fix. A replacement for the notes cell, 508 characters, which the reader writes with `ledger.py rewrite`:

      siblings: R-1113. A dotted declaration is more specific only where its receiver and its parameter types both lie below (`basic/overloading.tex:364-367`), and the checker compares them so (`CoercionOracle.moreSpecificDeclared`, `OverloadingOracle.lteq`). The call passes through `tieType` (`Functionals.scala:1217`, at 09528d13be), which reads the tie by its parameter types alone and takes it as the comprises tie, the first by place. Audit and patch: explorations/compile-ladder/plan-42/probes/r1535-audit/.

- **Draft row A, the functional-method form of R-1535** (measured: base compile rc 0, no output). It goes in "Overloading on the compiled path: checker and dispatch":

      | ? | the compiled checker accepts a functional method call through a type parameter of two unrelated bounds whose declarations differ in parameter type: `s(x, Dog)` for `s(self, d: Dog)` in `A`, `s(self, a: Animal)` in `B`, `T extends { A, B }`; neither is more specific, so the call is a static error | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/overloading.tex`, "Overloading Resolution" | explorations/compile-ladder/plan-42/probes/r1535-audit/FmTwoBounds.fss | the probe of R-1535's audit | siblings: R-1535. Compiled at 09528d13be against the prelude: rc 0, no error. `tieType` (`Functionals.scala:1217`) takes the two declarations as the comprises tie. A functional method's set is accepted by coverage (`OverloadingChecker.scala:1051-1068`), so the fix tests coverage of the tied declarations; it does not exclude them as R-1535's does. |

- **Draft row B, the static choice at a functional method's override** (measured by an instrumented run; no program observes it). `f(B, 17)` in `compiler_tests/OverrideModifierCodeGeneration.fss`, for `A`'s `f(self, other: ZZ32)` and `B`'s `override f(self, other: Number)`, names `A`'s declaration on the base and with the change. The base's `Functionals.scala`, with a print added at `:1420`, compiled into a scratch folder ahead of the build, against the prelude, printed:

      ms((A, ZZ32)->String,(B, Number)->String)=false above=false
      decide=None tieType=Some(String) override=Some((B, Number)->String) sortedHead=Some((A, ZZ32)->String) at=.../OverrideModifierCodeGeneration.fss:16:13-19

  The run prints 'f PASS', so the override's body runs. The cause is the same position of `tieType`, ahead of `decideByOverride`. A row's reproducer would be `none`, with this command and output in its notes. Draft row A's fix decides it too, since an override's pair has no covered overlap.
- **Measured, not a defect of this change, cause not traced: two builds with identical classes compile a numeral differently.** For one program, `NumF.fss`, which is `OverrideAbstractMethodWiden` without its `C.g(17)` line, the compile under the one library gives different code:
  - the base build, through `old-fortress.sh`: `invokestatic "\=numeral\%init\%0"` for `f(C, 17)`'s numeral;
  - this tree's build: `invokestatic FZZ32.make:(I)`, with the base's own `Functionals` classes put ahead of the build (`tmp/dbg/classes`) too.

  Every class of the two builds is identical but `Functionals` (`diff -rq` of `ProjectFortress/build` and `build-one`). The caches were copies of one folder. So the difference comes from the tree that runs, not from the checker. A comparison of two trees' jars, as `jarcmp_norm.py` makes, would show it. No ledger search was made for it.

## Sentences of the specification made false

None. The change makes the checker follow `basic/overloading.tex:364-367` and P-181's rule that an ambiguous call is a static error.

## Decisions

- **The form of the change: dotted ties excluded from `tieType`, not tested for coverage.** The alternative is `OverloadingOracle.coversOverlap` on the tied declarations with their receivers, which would also serve functional methods. Exclusion is exact for dotted methods, since the overloading check never accepts their sets by coverage (`OverloadingChecker.scala:1058`). It reads no new computation and reaches no call of a function or functional method. No decision of the curator covers the form. The reading acted on is P-60's: the tie stands only where coverage justifies it.
- **The scope: dotted calls, as the brief asks.** The functional-method sibling is left to a row and its own audit (draft row A).
- **The test: the cases added to `XXXTwoBoundsMemberAmbiguousChecker`, not a new file.** The skill's rule is that a case goes into the test that asserts cases of its kind. The alternative was a new compiler test.
- **The audit's method: both resolutions in one run, with the base's choice kept.** The alternative was to compare two builds' outputs. One run sees every dotted call's choice, not only its errors. The change's own suites then catch any second-order effect.

## Points to report

The brief names none.

## For FACTS

- **The compiled checker compares two dotted declarations by their receivers and their parameter types both, in the order of a call's candidates and in `decide`.**
  - Code: `STypesUtil.moreSpecificCandidate` with `getDomainAndSelfType`, and `CoercionOracle.moreSpecificDeclared`, `OverloadingOracle.lteq` and `makeDomainWithSelfFromArrow`.
  - Limits: `tieType`'s tests read the parameter types alone (`Functionals.scala:1175`, `:1217-1229`).
  - What a later worker would get wrong without it: a fix of R-1535 or of a dotted choice made in `moreSpecificDeclared`.
  - Evidence: the instrumented run of section 1, a print added to the base's code: 'ms(Dog->(),Animal->())=false'.
  - Detail: section 1.
- **On the base, a tie of two or more dotted declarations that `decide` leaves, whose parameter types differ and do not exclude each other, is taken as the comprises tie. The checker types the call by the meet of the return types and names the first declaration by place, also where an `override` decides the tie.**
  - Limits: getters and calls of equal parameter types are refused, by `sameTypes`.
  - Defects: R-1535; the functional-method forms, draft rows A and B.
  - The number: on the one library's components, its suites and microGPT's programs, taking dotted ties out of it moves 8 of 10,513 dotted call sites. 7 are an `override`'s calls, and 1 is in a program whose set is refused. None is in the library or microGPT. A tie that it resolves as the override would has the same head and type with the change, so the audit does not count such a call.
  - Evidence: the audit's runs on 09528d13be (section 3), Intel Xeon @ 2.30GHz, family 6, model 167, booted 2026-12-19 06:20.
  - Detail: sections 3 and 4.
  - The evidence is the audit's instrumented build. It names no library code, and the change it measures gives every program the same effect.

## Commands

- **The audit's instrumentation.** `git apply audit.patch` on the base, then `ant compileAll`, then any compile, suite or junit run with `R1535_AUDIT=<folder>` exported. Ant's test JVMs inherit the shell's environment: `build.xml` sets only `FORTRESS_CACHES`, `FORTRESS_LIBRARY`, `FORTRESS_THREADS` and `JAVA_FLAGS` on them, at `:1265-1268`. So the variable reaches every compile of a suite.
- **Every program of `tests/` through the checker under the one library, in one JVM per half.**
  - Write one `.test` file per program, from the tree's root: `for f in ProjectFortress/tests/*.fss; do b=$(basename $f .fss); printf 'tests=../../ProjectFortress/tests/%s\ntypecheck\n' "$b" > tmp/tcj/TC_$b.test; done`.
  - Split the sorted list into two halves of alternate lines.
  - From `ProjectFortress/`, run for each half: `FORTRESS_LIBRARY=one FORTRESS_CACHES=<private folder> ../bin/fortress junit $(cat <half's list>)`.
  - It took 349 s and 401 s for the two halves of 544, run at once beside `ant testOneLibrary`, against about 4 to 7 s per program with a JVM each.
- **The base's one library programs through `old-fortress.sh`.** With `FORTRESS_LIBRARY=one` exported, first fill the private folder: `old-fortress.sh <base build> <private folder> junit <tree>/ProjectFortress/one_library_tests/OneLibraryComponents.test` ('OK (14 tests)'). Then `old-fortress.sh <base build> <private folder> compile P.fss` and `run P`.
- **The tally.** `python3 -I tally.py <tree> <log folder>...` prints one row per group with the kinds' counts, one call site counted once.
- **A check that a patch applies to a commit, without a worktree:** `GIT_INDEX_FILE=<file> git read-tree <commit> && GIT_INDEX_FILE=<file> git apply --cached --check <patch>`.

## Rules for the skills

- **An environment variable is the way to switch an instrumented checker on inside the suites,** since ant's test JVMs inherit the shell's environment (Commands, above). Evidence: the audit's lines came from every track's JVM.
- **To check every program of `tests/` under the one library, use one `fortress junit` per half over generated `typecheck` files, not a JVM per program.** Each program then costs about 0.5 to 2.5 s after the first, which analyses the library in about 30 s. Evidence: section 3, and a first loop with one JVM per program, stopped after 34 programs in about 3 minutes.
- **A Scala source removed from a build leaves its class files in `ProjectFortress/build`.** The change's build kept the audit's `R1535Audit` classes, unused: `diff -rq` of the two builds listed them. Before you compare two builds' class folders, or a build after an instrumented one, delete the stale classes or name them.

## Questions for the curator

None.
