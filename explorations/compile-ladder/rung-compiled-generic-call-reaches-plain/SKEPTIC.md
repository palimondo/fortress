# Skeptic's check of rung C6, `rung-compiled-generic-call-reaches-plain`

Climb batch 42d. The head judged: `706647a5a4` (code `3c5b652e6c`). The head after the fixes and the corrections: `b4c62b3186` (code `128e2c920b`). Every program named below ran in this worktree, the old code's through `old-fortress.sh` on `/home/user/fortress-base42d`, beside three to four other agents' suites (load 6 to 36).

**Verdict: approved.** The rung's mechanism is right and its record honest about what its programs showed; six cases that its programs did not hold were wrong: four a crash, or a program that did not load, where the base ran the generic declaration, one a call that still ran the generic one, and one a call that ran another call's set. Each is fixed here with its test, none contested.

## What I checked, and holds

- **The tests first.** The first launch's transcript (`agent-a585e372809c9ada2`) echoes 'Expected failure: step 7's runner judges tests/CrossComponentDispatchWalk.fss red under both libraries on the base ...' at 22:40:32 (call `n5hEMJ`), the one library's run again at 23:11:14 (`FELXTX`), and 'Expected failure: junit.sh reports ... CrossComponentDispatchGenericReach failing ...' at 23:16:09 (`c7ZzTK`); the first build of an edit starts at 23:24:49 (`XQQk9s`), after the last of those runs ended. Each failed as its line says, and passes on the worker's head.
- **The worker's runs belong to its head.** The last edit of code was built at 00:26 to 00:27 UTC on 2026-12-21 and committed as `3c5b652e6c`; the count stage (02:19 to 02:27), the three suites (03:12 to 04:11), the distance stage and the demos follow it. Its logs hold the verdicts that REPORT.md quotes: 'Tests run: 1698', '105', '69', '892', and 284 + 270 + 280 + 271, no failure; 'TOTAL jars 339, entries 34740, classes 27257, jars differing 0', 'FLIPS 52, caught 52'; 'DISTANCE SAME   0'; 'demos: 52 run, 52 reached their end'.
- **The checker's results and time, on the worker's head**, one after the other from 11:37 to 11:46 UTC on 2026-12-22: base 4m33.4s real, 3m47.9s user; head 3m57.3s real, 3m42.8s user. The two tables are equal (`#total 0`, `#crash none`) and equal the worker's, and the two `run.txt` files are equal once each tree's paths are one word. The worker's 30 s between its two runs were the machine's.
- **The diff of steps 1 to 3** does what the section says, at D1, D3, N1 to N5 and the set's build; the third reading that the worker routed through the one function (the opened-size call's) was a copy the drift check would have found.
- **The provenance lines** of REPORT.md, opened: each line says what the report claims.

## The differential

My programs, beside the worker's: a caller's set at each shape of the generic declaration that I could write (a size parameter, alone and beside a type parameter; one tuple parameter; seven type parameters; an arrow parameter; a `where` clause on a size; `()` returned; a trait's functional method; an enclosing operator), at each place of a call (a method of an object and of a trait, a top-level variable's initialiser, a loop's body, a function expression, a local function, a tuple's element, a chained comparison, inside a generic function and a generic object, inside an imported component), and at an api whose component meets a plain declaration by its generic one. Walk's output is the first column.

| program and its calls | walk | base, compiled | worker's head | after the fixes |
|---|---|---|---|---|
| `cov(b)`, `cov(c)`, `cov(a)`: the api declares `cov[\X extends Object\](x: X)` and `cov(x: ZZ32)`, its component the generic alone; the caller's own `cov(x: Sq)` | own, gen, gen | gen, gen, gen | own, gen, **'NoSuchMethodError: ... SkA.cov(...FZZ32)'** | own, gen, gen |
| `size(b)`, `size(a)`: `size[\nat n\](x: Sized[\n\])` beside the caller's own `size(x: S3)` | gen3, own | gen3, gen3 | **'NoSuchFieldError: Class SkA does not have member field ... table'** | gen3, own |
| `gp(a, b)`, `gp(a, a)`: `gp[\X extends Object\](p: (X, X))` beside the caller's own `gp(p: (ZZ32, ZZ32))` | gen, own | gen, gen | **'Unable to read serialized data for P1Tup?$\=gp{...}???$\=?Intersection?...'** | gen, own |
| `gp(a, s)`: the same generic beside the caller's own `gp(x: ZZ32, y: ZZ32)` | gen | gen | **the program does not load, 'NoClassDefFoundError: X'** | gen |
| `pk(h)` at `h: Shape = Sq`, `Sq extends {Shape, Round}`: `pk[\X extends Object\](x: X)` beside the caller's own `pk(x: Round)` | own | gen | gen | own |
| `inner(a)`, `Holder[\Object\](a).go()`: `pickA(x)` inside a generic function and a generic object, at their type parameter | own, own | gen, gen | gen, gen | own, own |
| `nm(b)`, `nm(d)`: two calls whose members' apis are `Pa.Qa`, `Ra.Sa` and `Pa_Qa`, `Ra_Sa` | Ra_Sa, Pa_Qa | Pa_Qa, Pa_Qa | **Pa.Qa, Pa.Qa** | Ra_Sa, Pa_Qa |

The `where` clause on a size, beside a type parameter, died on the worker's head as `size` did, and runs now. The other shapes and places print what walk prints on the worker's head under the prelude, and after the fixes under the one library; so, after the fixes, do two programs against the one library's own size-parameterised declarations, the caller's `squaredNorm(v: Vector[\ZZ32, 3\])` and `opr DOT` at `Vector[\ZZ32, 3\]` called directly and inside a function of `\nat n\`: '1000, 8, 1000, 8' on both paths.

Two things that my programs met are the base's and no part of this rung: a call at a plain declaration that never runs another component's more specific generic one (`GenBelowPlain`, 'plain plain' where walk prints 'generic plain'), and a generic operator whose name holds a slash, whose caller does not load ('ClassFormatError: Illegal class name'); each has a row below. A tuple expression passed to `println` on the one library stops the code generator on the base as here, R-1080.

## The fixes

The failing runs of each before its edit, on the worker's head's build, each 'Expected failure:' line echoed in the command that ran it: step 7's runner on the home with its new cases, 11:47 UTC, 'LISTED 2 PASS 0 FAIL 2', 'FAIL one tests/CrossComponentDispatchWalk.fss run exit 1: Exception in thread "main" java.lang.NoClassDefFoundError: X' and the same under the prelude; the program does not load, so its other shapes failed in the programs of the table above, one each. `junit.sh dot1 ... CrossComponentDispatchDottedApi.test`, 12:24 UTC: 'FAIL:  generic below Aa =/= plain at Ob; nm(b: Bb = Ob)', 'Tests run: 2,  Failures: 1'. The passing runs on the fixes: the runner, 12:53 UTC, 'LISTED 2 PASS 2 FAIL 0' (one and prelude); `junit.sh dot2 ... CrossComponentDispatchDottedApi.test CrossComponentDispatchGenericReachLink.test CrossComponentDispatchGenericReach.test CrossComponentDispatchGeneric.test`, 'OK (8 tests)'; walk on the home, `harness-one.sh`, 'OK (1 test)'.

**Fix 1, `bde65945e8`: four shapes at which a caller's template died, or the program did not load, where the base ran the generic.** Settled by the section's mission ("What runs is the more specific plain declaration, as walk runs it") and by R-538's reading that it keeps, "the selected generic runs at the instance inferred for the call"; the fourth by P-182 (POSITIONS.md:87, "names the api's wider declaration"). Test: the home's `sized`, `lone`, `duo` and `covered`.
- *A size parameter.* `OverloadSet.atTemplateParams` read a member's static parameters as the template's only where every one is a type (`OverloadSet.java:1527-1538` at the worker's head), so the generic arm inferred them from the value and took its instances from a table that the api's place names and the component does not hold. The principal member of a caller's set is the declaration that the checker chose, so it runs at the template's own static arguments, whatever their kinds (`callersPrincipal`). A component's own set keeps its arms, so no class of the corpus moves.
- *One tuple parameter.* `CodeGen.rewrittenTemplateSet` (`:5579-5594`) looked for the set at the number of the domain's elements; the reference now looks there, then at one parameter.
- *A number of parameters that no other member has.* `for_RewriteFnOverloadDecl` wrote a forwarder for a generic member at its own type parameter, a class `X` that the component's load looks for. A generic member gets no forwarder, and the call names the member's own template. The plain declaration of the other number is still not reached, R-1310.
- *An api's plain declaration that a generic one covers.* The arm called the plain declaration's method, which the export check does not ask of the component. It now calls the generic one at the instance that the plain one's parameter types give, by the code that a direct call already used, taken out of it (`genericCoverAbove`, `callGenericCover`). FACTS F-444 named this limit "read in the code, no run shows it"; the wider set made it reachable from calls that ran on the base.
- With it, `rewrittenTemplateSet`'s search of every declaration of the component at each reference with static arguments is a look-up by name in the map that the pass before the bodies fills, and the two functions that built the set and its members are one (`rewrittenSet`, `RewrittenSet`).

**Fix 2, `70ff1543d0`: the plain declarations below the generic's declared domain, not below the call's instance alone.** Settled by `Specification/basic/overloading.tex:298-315` ("A declaration with static parameters is applicable to a call at run time ... when some instance of it whose static arguments satisfy their bounds is applicable to the call"; "no other applicable declaration is more specific") and `:380-385` ("Where declarations have static parameters, they are compared on the parameter types they declare, each taken over all its instances"), P-46 ("chosen on the parameter types that each overload declares") and P-181 ("dispatches over every visible declaration of the name that its arguments can reach, whichever component declares it, as walk does"). `STypesUtil.reachedOverloadings` (site D2) compared a declaration's domain with the chosen arrow's, which for a generic is the call's instance: a value of the static type `Shape` that is also a `Round`, and every argument at an enclosing function's type parameter, missed the plain declaration, where one component's own dispatch and walk run it. The rung's section asks for "the plain declarations below its instance" and its table leaves D2 as it is, so this goes past the section's words to its mission; it is one site of the four, and it adds none. The comparison is the overloading check's own (`OverloadingOracle.lteq`), and a declaration that excludes the call's argument types is left out. Test: the home's `rim` and `within`, 'gen' on the worker's head (`Q1Round`, `P1Gen`). The one library's fourteen jars and the prelude's five are byte for byte the worker's head's (`jarcmp.py`, 'TOTAL jars 14, ... jars differing 0', 'TOTAL jars 5, ... jars differing 0').

**Fix 3, `0f4f7d1ce9`: a dot of a member's name is a character that no name holds, not a low line.** Settled by P-181's title, "The order of declarations never decides a call: a rule of the language decides it", and fork X14's rule for generated names, "with a character that no identifier holds". The low line gave the sets of two calls one name where their members' apis differ by a dot and a low line alone, and the second call ran the first's set with no error, a call that the base ran right among them. The section words the name with `_`; way A chose it for the class loader, which reads the new character as well, and NC's encoder (run 5) decodes the name either way. Test: `compiler_tests/CrossComponentDispatchDottedApi`.

**A trim, `128e2c920b`**: `reachedOverloadings`' comment set out, an import without a use removed.

**Corrections** in `record.md`: the FACTS lines, the handover and the Revival change say what the fixes make true; two rows, NEW-C6-1 and NEW-C6-2, for defects that my programs measured on the base and on the head, neither this rung's.

## The suites, the oracle and the jars, on the fixes

On `128e2c920b`, my last change of code, one after another, under `nice -n 19`:

- `ant testQuick` (13:09 to 13:45 UTC): 'BUILD SUCCESSFUL'; the compiler track 'Tests run: 1700, Failures: 0, Errors: 0' (the worker's 1698, and the link and the run of `CrossComponentDispatchDottedApi`), othercompiler 105, library 69.
- `ant testOneLibrary` (to 14:23): 'BUILD SUCCESSFUL', 'Tests run: 892, Failures: 0, Errors: 0'.
- `ant testSystem` (to 14:40), since fix 3 edits the overload rewrite, a phase that walk runs too: 'BUILD SUCCESSFUL', 284, 270, 280 and 271, no failure, the worker's 1105.
- The byte oracle: `oracle.sh /home/user/fortress-base42d <tree> <tree>/tmp/.../skeptic/oracle`, 14:46 to 15:34 UTC, exit 0: 'head atomic runs PASS without FAIL: 24 of 24', 'head VerifyError lines: 0', 'TOTAL jars 339, entries 34740, classes 27257, jars differing 0', 'FLIPS 52, caught 52'. So the final tree's classes are the base's, over the corpus that the worker's run compared.
- The jars of the compiled tests, `unzip -Z1` of each after the two compiled suites, entries that hold a middle dot: 943 jars, 5 entries, of three tests, `CrossComponentDispatchGeneric`, `CrossComponentDispatchGenericReach` and `CrossComponentDispatchDottedApi`. So the wider reach of fix 2 gives no compiled call of either library and none of a team test a caller's template either.
- `compiler_tests/XXXOverloadTwoGenericBare` (R-537) fails as REPORT.md, section 3, says: 'REACHED', then 'NoClassDefFoundError: XXXOverloadTwoGenericBare?$\=name{...\,...}?XXXOverloadTwoGenericBare\%Circle??...', 'Saw expected failure'. `git diff 706647a5a4 HEAD` touches nothing that a set of two generic members reads but the member's name, which keeps the comma form.
- No count or distance stage after the fixes: REPORT.md's tables, and mine above, are those of the worker's head, and the gate's tables on the merged tree are the record. Fix 2 asks the overloading check's comparison only of a plain top-level function that overloads a generic one that the call chose, once for each such pair and call.

The demos were not run again: fix 3 changes a set's name and nothing that walk reads of it, and `ant testSystem` binds each set by that name.

## The drift check

Each site that the rung's diff, my fixes included, adds or widens, with the search of `ProjectFortress/src` for what it decides:

- **D1, D2: the declarations that a compiled call dispatches over.** `STypesUtil.rewriteApplicand`'s guard and `reachedOverloadings`. `grep -rn 'reachedOverloadings\|isDynamicallyApplicable'` prints `STypesUtil.scala` alone. Which of two declarations is more specific is asked of `OverloadingOracle.lteq`, the one that `CoercionOracle.moreSpecificDeclared` and the overloading check ask. No other place decides a call's set.
- **D3: a typed reference at a second check.** `Functionals.scala:2434-2438`, one clause. My program ran the two other second checks, a tight juxtaposition's and a multifix operator's.
- **N1, N2: a caller's set's name.** `OverloadRewriteVisitor.nameSet`, `setName`. `grep -rln 'u2726\|u00b7'` over the Java and Scala outside the parsers prints `OverloadRewriteVisitor.java` and the operator table (`parser_util/precedence_resolver/Operators.java`, the operator `DOT`). The class loader's reading of a name is the other half, NC's (run 5), as the worker says.
- **N3, N4: the template that a reference names.** `CodeGen.genericTemplate`, three callers. Its case of a generic member without a set names that member's own template from `NamingCzar` as a direct call's does.
- **N5: the template's schema.** `OverloadSet.templateSchema`; the two copies are calls.
- **The set's build.** `CodeGen.rewrittenSet`; `grep -n 'new OverloadSet.AmongApis'` in `CodeGen.java` prints it alone.
- **The declaration that an arm runs at the api's cover.** `ExportChecker.uncoveredAbove` decides it; `apiDeclarationAbove` reads the plain answer and `genericCoverAbove` the generic one, and the direct call and the arm share both. A forwarder (`forwardToMember`) reads the plain answer alone, as before; no run shows one at a generic cover.
- **The instance at which a caller's generic arm runs.** `OverloadSet.callersPrincipal`, beside the rule for a component's own set, which reads the template's parameters where all are types and infers them from the value elsewhere: R-538's and R-1437's difference between the two, kept.

No copy of either decision is left in the rewrite, the code generator or the checker.

## The other checks

- **Precedent.** The template with a generic principal and its arms are `OverloadSet`'s own; the direct call's generic cover was in the tree (`coveredApiGenericCallTarget`, GenericCoverCall), and the arms now use it. No device of the library's was reinvented.
- **The tests' assertions against the specification**, not walk alone: each case's answer follows from `overloading.tex:298-315` and the overloading rules; the checker accepts each set at the compile, on both libraries.
- **Specification.** I read `basic/overloading.tex:298-357`, `:378-387`, `basic/components/source-code.tex:505-509`, `appendices/changes.tex:3179-3183` and `advanced/overloading.tex:642-643` against the change: none is made false.
- **Names.** No other file of the test folders or of `ProjectFortress/src/com/sun/fortress/` declares the components that the rung and I add.
- **The failure-mode question.** The rung turns no loud failure into a quiet value. Fix 3 turns a quiet wrong value of the worker's head into the right one.
- **Rows.** R-1492's and R-1306's lines pass `ledger.py check --rows`; NEW-C6-1 and NEW-C6-2 do but for their number. The first has its probe and no expected failure beside the family's home (fork X18); the second its gated expected failure, shown red once with its operator respelled.
- **Where I differ from the report.** Section 15's "no defect" read a program with both declarations in one component, where no caller's set is formed; the sentence is corrected, and the case across components is NEW-C6-1. Section 14's decision 2, that no test or suite changed, holds and says less than it seems: no gated program had a set of these shapes.

## The curator's three criteria

1. **Speed.** The compiler: a reference's look-up of its set was a walk over every declaration of the component, now one look-up; the sets are built once each; the checker's time is the base's within the noise. The run time: a call that dispatches over a caller's set costs an `instanceof` for each plain member before the generic body, a cost that the right answer needs, and only calls with such a set pay it, none in either library, the CC64 programs or microGPT's quick checks.
2. **Size.** Step 3 is the consolidation that fork X37 asks; my fixes add 34 lines net to the two code generator files, 10 to the checker and 2 to the rewrite, comments among them (`git diff --numstat 706647a5a4 HEAD -- ProjectFortress/src`).
3. **Correctness.** With the fixes, yes, at every shape that I could write; what is left is R-537, R-1307, R-1308, R-1310, R-1257 and NEW-C6-1, each with its row.

## For the curator, none to decide

Every point is reversible. Reached beyond the worker's list: fix 2 widens site D2, which the section leaves as it is; fix 3 departs from the section's `_`; and tests at paths outside the section's list (`ProjectFortress/compiler_tests/CrossComponentDispatchDottedApi` with its ten helper files, `XXXGenericOperatorSlash` with its link test).
