# C6: a compiled call whose chosen declaration is generic reaches a more specific plain declaration of any owner

Climb batch 42d's rung C6, slug `rung-compiled-generic-call-reaches-plain`, branch `wip/rung-compiled-generic-call-reaches-plain`, base `e95e207f4e`. Two launches worked this rung: the first (its transcript `agent-a585e372809c9ada2`) wrote and committed steps 1 and 2 (`b1e2cd7e85`) and wrote and built step 3, and was stopped by a restart of the machine while it checked step 3 on the one library; the second (`agent-ad8d1b4bda1edbb8b`) read that launch's logs, ran again only the checks whose logs were cut (the one library's build and what followed it), committed step 3 (`3c5b652e6c`) and ran steps 4 to 6 and the rest of the order of work on it.

- problem: the dispatch suite's C6 (`explorations/reviews/dispatch-edge-suite-2026-12-17.md`), its rows' programs on the base in the C6 mechanism probe, `explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md:18-58` (`GenTabMix2` compiled `sq1`, walk `sq101`; R-1306's test `FAIL:  generic =/= ZZ32`); the rows `explorations/fortress-gap-ledger.md:811` (R-1492) and `:781` (R-1306)
- spec: `Specification/basic/overloading.tex:298-315` (a declaration with static parameters applicable at run time, "so the declaration to which a call dispatches may be one that the static call did not select"), `Specification/basic/components/source-code.tex:505-509` (an imported functional overloads with the component's own)
- precedent: the probe's prototype, `explorations/compile-ladder/plan-42/probes/c6-mechanism/c6-prototype.patch` (way A, P-205), for step 2; for step 3, the set's build in `CodeGen.for_RewriteFnOverloadDecl` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:10368-10448` at the base) and the template's naming in `OverloadSet.generateAnOverloadDefinition` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2316-2436` at the base)
- deviation: step 3 also routes a third reading of the template, the opened-size call's (`CodeGen.java:10083-10086` at the base, a copy of `forFunctionalRef`'s), through the one function, which the probe's table did not count (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:10101`); the sets are built by a pass of `forComponent` before the bodies, not on demand (`CodeGen.java:3123-3127`); the function falls back to the reference's own overloading schema where the reference names no set of the component, as the two readings it replaces did (`CodeGen.java:5555-5570`)
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadRewriteVisitor.java`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java` (each in the team's tree at `a874948ac`)

## 1. What changed and why

The goal: a compiled call whose chosen declaration takes inferred static arguments runs the most specific declaration of its name that applies to the arguments' run-time types, whichever component declares it, the caller's own and a third component's included, as walk runs it and as the specification's resolution asks (`Specification/basic/overloading.tex:298-315`; P-181, P-46). On the base the checker kept such a call's applicable set, the generic alone (`STypesUtil.scala:1486` at the base, `!bestSargs.isEmpty` in the guard), so the call named the generic's owner's template and reached no other owner's declaration (the probe's section 3).

Three commits of code and tests, in the section's order:

1. **The tests first** (`b1e2cd7e85`, with step 2): `ProjectFortress/tests/CrossComponentDispatchWalk.fss`, the family of form W7 and the home that step 7 compiles under the one library (`explorations/compile-ladder/gate/suite-compiled.tsv:66`), gains R-1492's case and the probe's other shapes, their declarations in the family's own `test_library/CrossDispWalkA` and `CrossDispWalkB` (no new pair was needed: the names `ident`, `echo`, `pick`, `two` and `CIRCLEDAST` were free there):
   - `ident(vs)` at `vs: Object = Sq(1)`: the home's own `ident(x: Sq)` below `CrossDispWalkA`'s `ident[\X extends Object\]` (R-1492's case); `ident(vc)` at a `Ci`, the generic;
   - `echo`, three owners at two instances: `CrossDispWalkA`'s generic and `echo(x: ZZ32)`, `CrossDispWalkB`'s `echo(x: Tk)`, the home's `echo(x: Sq)`, called at `Object` and at the home's trait `Shape` (`C6Three`);
   - `pick(vn)`: the home's own generic `pick[\X extends Object\]` above `CrossDispWalkA`'s `pick(x: ZZ32)` (`C6Own`); `pick(vr)` at a string, the generic;
   - `"" pick(vn)`: the same call as a loose juxtaposition's operand, which holds the second check (`C6Ctx`);
   - `two(vn, vn)`: two parameters, `CrossDispWalkA`'s generic above the home's `two(x: ZZ32, y: ZZ32)`; `two(vn, vr)`, the generic;
   - `vn CIRCLEDAST vn`: an operator that no library declares, the same shape; `vn CIRCLEDAST vr`, the generic.
   One assert of all twelve results, against walk's answer. R-1306's `compiler_tests/XXXCrossComponentDispatchGenericReach` is promoted by `git mv` to `CrossComponentDispatchGenericReach`, its `.test` a link, run and `PASS` key, its `Link` test's `tests=` line renamed.
2. **Way A** (`b1e2cd7e85`), from the probe's patch: the static-arguments clause leaves `rewriteApplicand`'s guard (site D1, `STypesUtil.scala:1486`), so such a call reaches the plain declarations below its instance through `reachedOverloadings`; a reference that the checker has typed, with static arguments, stands as it is when checked again, a clause of `checkExprFunctionals` of its own (site D3, `Functionals.scala:2434-2438`), between its `SMethodInvocation` clause and its `FunctionalRef` clause; the overload rewrite's two copies of a set's name and type, `forFnRefOnly` and `forOpRefOnly`, made one helper, `nameSet` (`OverloadRewriteVisitor.java:167-186`), whose name, `setName` (`:201-215`), parts the members of a set with one generic member by a middle dot and makes each `.` of a member's name `_`, after `Naming.withoutFolders`, a function of the members alone. Lines: `OverloadRewriteVisitor.java` 98 added, 76 removed; `STypesUtil.scala` 5 and 5; `Functionals.scala` 6 added.
3. **Way A′** (`3c5b652e6c`): the template's identity read in one place.
   - `OverloadSet` decides it from the set's principal member (site N5): `templateSchema()` (`OverloadSet.java:1504-1508`), the principal's schema at which the template is written and named, which the two copies of that descriptor in `generateAnOverloadDefinition` and its inner writer now call (`:603`, `:2412`); and `templateFieldDesc(sargs)` (`:1515-1525`), the closure field's descriptor at the call's static arguments, the principal's arrow with each static parameter replaced, as the class loader instantiates the schema.
   - `CodeGen.genericTemplate` (`CodeGen.java:5549-5571`) is the one reading of the template that a reference with static arguments names: where the reference names a set of the component whose principal is generic (`rewrittenTemplateSet`, `:5579-5594`), it asks the set for both; otherwise it names the declaration's own template at the reference's overloading schema, as before. `forFnRef`'s generic branch (`:5441-5449`, site N3, the branch marked "TODO refactor against else-arm and against forFunctionalRef"), `forFunctionalRef` (`:5649`, site N4) and the opened-size call (`:10101`) call it; their three copies are deleted.
   - The sets of each `_RewriteFnOverloadDecl` are built once (`rewrittenSets`, `:10449-10470`, from `rewrittenMembers`, `:10418-10441`), by a pass of `forComponent` before the bodies (`:3123-3127`), into one map shared with each nested scope's `CodeGen` (`:466`, `:10473`); `for_RewriteFnOverloadDecl` (`:10384-10412`) writes them, its own copy of the build deleted. Built before the bodies, not on demand, because a nested scope's `CodeGen` can carry an extended type analyzer, and the set must be split at the component's.
   - The rewrite's helper names the set and gives the reference no type or schema of its own for the template (`OverloadRewriteVisitor.java:156-186`); its reading of "the one generic member" is now only whether the name takes the class loader's form (`hasOneGenericMember`, `:222-230`).
   Lines: `CodeGen.java` 139 added, 114 removed; `OverloadSet.java` 32 and 4; `OverloadRewriteVisitor.java` 19 and 25.

## 2. The tests: failing on the base, passing after

Each test's expected failure was echoed in the command that first ran it, before its harness command, in the first launch's transcript, and seen through the harness on the base's code before step 2 was built.

**The home, compiled, on the base** (step 7's runner, both libraries):

    echo "Expected failure: step 7's runner judges tests/CrossComponentDispatchWalk.fss red under both libraries on the base: its run prints PASS BothResult, then the assert fails with 'ident sq1 ci; echo sq1 n4 t ci sq2 ci; pick generic generic; juxt generic generic; two generic two generic two; opr generic opr generic opr' =/= the walk answer 'ident sq101 ci; echo sq101 n4 t! ci sq102 ci; pick ZZ32 generic; juxt ZZ32 generic; two own two generic two; opr own opr generic opr': ..."
    explorations/coordinator/tools/suite-compiled/run.sh tmp/.../home-list.tsv - tmp/.../s7base tmp/.../s7base-out

  printed, under the prelude (the one library's build was then killed at the runner's 900 s under the load of eight agents, so the one library ran again with the jars built first):

    LISTED	2	PASS 0	FAIL 2	LEAVES 0	GONE 0
    FAIL	prelude	tests/CrossComponentDispatchWalk.fss	run exit 1: FAIL:  ident sq1 ci; echo sq1 n4 t ci sq2 ci; pick generic generic; juxt generic generic; two generic two generic two; opr generic opr generic opr =/= ident sq101 ci; ...

  and under the one library (`home-list-one.tsv`, the run's raw output `s7base/one/raw/tests/CrossComponentDispatchWalk.fss.run`):

    LISTED	1	PASS 0	FAIL 1	LEAVES 0	GONE 0
    FAIL	one	tests/CrossComponentDispatchWalk.fss	run exit 1: FAIL: BC139/4:
                                J31/0:ident sq1 ci; echo sq1 n4 t ci ... J23/0:generic opr generic opr =/= J132/0:ident sq101 ci; echo sq101 n4 t! ci sq102 ci; pick ZZ32 generic; ...

  Under walk on the base, through the harness (`harness-one.sh tmp/.../h1 ProjectFortress/tests/CrossComponentDispatchWalk.fss`): 'PASS BothResult', 'OK (1 test)'.

**R-1306's promoted test, on the base** (`junit.sh`, the prelude):

    echo "Expected failure: junit.sh reports CrossComponentDispatchGenericReachLink and the link case passing, and the run case of CrossComponentDispatchGenericReach failing: its run prints 'FAIL:  generic =/= ZZ32; q(o: Object = 3)' and no PASS, since the call runs CrossDispGenA's generic q"
    ONE_JVM=1 timeout -k 5 230 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh r1306base ProjectFortress/compiler_tests CrossComponentDispatchGenericReachLink.test CrossComponentDispatchGenericReach.test

    FAIL:  generic =/= ZZ32; q(o: Object = 3)
    Failed to satisfy run_out_contains; expected
    PASS
    Tests run: 3,  Failures: 1,  Errors: 0

**After step 2** (`b1e2cd7e85`): the home 'PASS' under the prelude and the one library (`s7a-out`, `s7a-one-out`), walk 'OK (1 test)', R-1306's pair 'OK (3 tests)'.

**After step 3, the final code** (`3c5b652e6c`, built before the commit, `ProjectFortress/build` at 00:27 after the last source edit at 00:23):

    explorations/coordinator/tools/suite-compiled/run.sh tmp/.../home-list.tsv - tmp/.../s7b tmp/.../s7b-out
    LISTED	2	PASS 2	FAIL 0	LEAVES 0	GONE 0
    tests/CrossComponentDispatchWalk.fss	one	listed	PASS
    tests/CrossComponentDispatchWalk.fss	prelude	listed	PASS

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh r1306b ProjectFortress/compiler_tests CrossComponentDispatchGenericReachLink.test CrossComponentDispatchGenericReach.test
    OK (3 tests)

    explorations/compile-ladder/rung-inference-walk/harness-one.sh tmp/.../h1 ProjectFortress/tests/CrossComponentDispatchWalk.fss
    PASS BothResult
    OK (1 test)

The probe's programs, `run-probes.sh` on the final build, print what walk prints on both libraries (`tmp/.../probes-b-prelude.txt`, `probes-b-one.txt`; R-1306's program now runs under its promoted name in the suites, so the script's copy of the `XXX` name finds no file):

    GenTabMix2 compiled one: sq101|
    C6Own compiled one: pick(o) ZZ32 pick(r) generic|two(a, b) own two two(a, r) generic two|a CIRCLEDAST b own opr a CIRCLEDAST r generic opr|
    C6Three compiled one: Object: sq101 n4 t! ci|Shape: sq102 ci|
    C6Ctx compiled one: bound ZZ32|ZZ32|ZZ32|juxt ZZ32|

## 3. R-537's program (step 4)

`compiler_tests/XXXOverloadTwoGenericBare`, two generic members `name[\T extends Shape\]` and `name[\U extends Round\]`, compiled and run on the final build (`ONE_JVM=1 junit.sh r537b ProjectFortress/compiler_tests OverloadTwoGenericBareLink.test XXXOverloadTwoGenericBare.test`):

    . run ProjectFortress/compiler_tests/XXXOverloadTwoGenericBare (2059ms) REACHED
    java.lang.NoClassDefFoundError
    Caused by: java.lang.NoClassDefFoundError: XXXOverloadTwoGenericBare?$\=name{XXXOverloadTwoGenericBare\,fss\!10\!1-47,XXXOverloadTwoGenericBare\,fss\!11\!1-48}?XXXOverloadTwoGenericBare\%Circle??$\=?Arrow?T,fortress\|CompilerBuiltin\%String
    Saw expected failure (Exit code != 0)
    OK (2 tests)

Beside the probe's (its section 10): on the base the call named the template at its members' intersection schema, 'Unable to read serialized data for XXXOverloadTwoGenericBare?$\=name{...}???$\=?Intersection?Arrow?U,...?,Arrow?T,...??'. After step 3 the call names it at the principal's schema, `Arrow⟦T,String⟧`, as the writer does: the template is found, and the first failure is the next obstacle of the probe's section 3.3, step 2, the set's name, which keeps its commas for a set of two generic members, so the class loader cuts the instance's name at the first comma. The probe's side run, which also gave the set way A's name, reached `name(Circle)` passing and `name(Square)` running `round`; that second step is not reached here, since the name stays (the section's "R-537's and R-1489's sets ... Not"). The key, `run_out_contains=REACHED` with an expected failure, names no message, so it stays as it is. (R-537's sibling tests on this tree: pending at this commit.)

## 4. Where the fix belongs, and the precedent

- `explorations/coordinator/map/modules-and-phases.md`, B.6 and B.7: the choice of a call's set is the checker's (`STypesUtil.rewriteApplicand`), its naming the shared overload rewrite's (`OverloadRewriter`, `OverloadRewriteVisitor`), which walk runs too, and its template the code generator's (`OverloadSet`, `CodeGen`). The probe's section 4 places the decision at four sites that choose the set, D1 to D4, and five that name and type it, N1 to N5; the change is at D1, D3, N1 to N5, and no other.
- The precedent is the probe's patch for step 2, followed line for line (the three files of `c6-prototype.patch`), and, for step 3, `for_RewriteFnOverloadDecl`'s own build of the set, moved into one function that the declaration and each reference read. Counted in its file: the code generator read a template that a reference with static arguments names at three sites (`forFnRef`'s generic branch, `forFunctionalRef`, the opened-size call), now one; `OverloadSet` wrote the template's schema at two sites, now one function. Other sites of `CodeGen.java` that name a generic function's template name other things and stay: a declaration's own template (`:4850-4855`), a covered api declaration's (`:2343`), the varargs factory's (`:9367`), a generic dotted method's (`:8866`).
- Ways, as the probe's section 6 and fork X37 give them: way A′ built (step 2 way A, step 3 the one reading); not taken, way A alone (it leaves N3 and N4 two readings, against P-204), ways B to E (a second or third dispatch beside `OverloadSet`'s, or a change of every call), the name (n2) or (n3) (every caller set renamed, or NC's encoder first), the second check (r2), (r3) or a guard in `Operators.scala` (an AST change, or a declaration of D4's).

## 5. What the specification settles

The specification's resolution chooses among the declarations applicable at run time, a generic one by some instance, "so the declaration to which a call dispatches may be one that the static call did not select" (`Specification/basic/overloading.tex:298-315`); an imported functional overloads with the component's own (`Specification/basic/components/source-code.tex:505-509`); P-181 asks a compiled call to dispatch over every visible declaration that its arguments reach, as walk does; P-46 chooses on the declared parameter types. R-538's reading is kept: where no plain declaration applies, the generic runs at the instance inferred for the call, through the template's generic arm at the template's static arguments (`OverloadSet.invokeArmAtTemplateParams`), each second call of the home's cases.

## 6. Old against new

Every program run on the base is the first launch's or the probe's (its section 2); none ran on the base again in this session. Old: the home (both libraries), R-1306's pair, walk on the home, the base's count stage (timed again, section 8). New: the same, the probe's programs on both libraries, R-537's pair, the byte oracle (which compiles both sides itself), the suites, the stages, the compiled suite's candidates, the demos.

## 7. The byte oracle (step 5)

`explorations/coordinator/tools/byte-oracle/oracle.sh /home/user/fortress-base42d /home/user/fortress-compiled-generic-call-reaches-plain <tree>/tmp/rung-compiled-generic-call-reaches-plain/oracle`, on `3c5b652e6c`, each side cold, exit 0 (`tmp/.../oracle-run.txt`):

    base run-CC64Mandelbrot PASS lines: 1
    head atomic runs PASS without FAIL: 24 of 24
    head VerifyError lines: 0
    TOTAL jars 339, entries 34740, classes 27257, jars differing 0
    FLIPS 52, caught 52

Every step of both sides exited 0 (134 steps), each of the five programs printed its `PASS` on both sides, the 24 atomic programs passed on both, and the negative control caught each of its 52 flipped bits (`oracle/negative-control.txt`). So no class of the compiler's prelude, of the one library's fourteen components, of the two CC64 programs, of microGPT's three quick checks or of the gate's atomic programs changes, nor any class that the loader stamps while they run: neither the wider reach of step 2 nor the one reading of step 3 touches them. The corpus is wider than the probe's run on way A (267 jars, 25,904 classes), since the oracle now compiles the atomic programs too. No class differs, so no reserved point of a differing class is reached.

## 8. The checker's timing and the stages (step 6)

The count stage, `time explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`, once from the base build (`/home/user/fortress-base42d`, in a call set up for it, 02:19 UTC) and once on this tree at `3c5b652e6c` (02:23 UTC), one after the other, under `nice -n 19`, beside the batch's other agent:

| run | real | user | table |
|---|---|---|---|
| base | 3m40.0s | 4m24.9s | `#total 0`, `#locations 0`, `#crash none` |
| change | 4m09.6s | 4m55.1s | `#total 0`, `#locations 0`, `#crash none` |

- The tables: `diff count2/base.txt checker-count-postedit.txt` prints nothing; the change's table is also the last landed gate's, `explorations/compile-ladder/climb-batch-42c/gate/checker-count.txt` (`diff` prints nothing).
- The `run.txt` files, each tree's path and scratch made one word: equal but for one line, the change's first, 'Picked up JAVA_TOOL_OPTIONS: ...': the change's run was started from a shell that lacked the skill's setup lines (it kept `JAVA_TOOL_OPTIONS` and had no `FORTRESS_HOME`, which the stage then takes as its working directory, this tree). The JVM is the same binary, `/usr/bin/java` → `java-25-openjdk-amd64`, and the stage's paths name this tree. The first launch's base run of 2026-12-20, under the load of eight agents, took 7m51.1s real and 4m32.5s user, the same table.
- The second pass: a JFR profile of the change's count stage (a copy of the stage's script with `-XX:StartFlightRecording=...,settings=profile` on its `java` line, `tmp/.../jfr/change.jfr`, 18,017 execution samples). The code that the change adds runs in a fraction of the time: `rewriteApplicand` 43 samples inclusive (0.24 %), `reachedOverloadings` 1 (0.01 %). The top frames are the generated walker and the syntax tree's conversion, as earlier probes found: `Walker.walkCases7$` 8.45 %, `ASTGenHelper$.scalaify` 5.12 %, `Walker.walkCases0` 4.99 %, `walkCases2` 4.80 %, `walkCases4` 4.78 %, `walkCases5` 4.43 %, `walkCases3` 4.28 %, `walkCases1` 3.97 %, `walkCases6` 3.66 %, `walkCases7` 2.81 % (`jfr view hot-methods`). No gain in the change's code to take, so the pass changed nothing; by compiler.md's step 4, no `pass` run, and `change`'s results stand for it. No reuse was added, so step 5's audit does not arise.
- The distance stage on `3c5b652e6c`: `explorations/coordinator/tools/distance/run.sh tmp/.../distance-postedit.txt tmp/.../dist-post` (04:11 to 04:18 UTC), and `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42c/gate/distance.txt tmp/.../distance-postedit.txt` prints 'DISTANCE SAME   0'. Its table: '#total 0', every `#kind` 0, '#crash none', '#seconds 404 FortressLibrary 224', '#shadow every shadow edit matched the tracked sources', so step 3's edit of `CodeGen.java` moved no anchor of the stage's shadow edits. `dist-post/errors.tsv` holds its header alone, as does the per-site list `explorations/compile-ladder/gate/distance-sites.tsv`: no site moved. Both stages ran on `3c5b652e6c`, the final code; no change of code followed either.

## 9. The suites

The change edits the checker's Scala and the shared overload rewrite, so the three commands run once each on the final code, `3c5b652e6c`, one after another:

- `ant testQuick` (03:12 to 03:29 UTC): 'BUILD SUCCESSFUL', 'Total time: 16 minutes 29 seconds'; the compiler track 'Tests run: 1698, Failures: 0, Errors: 0', the othercompiler track 'Tests run: 105, Failures: 0', the library track 'Tests run: 69, Failures: 0'. The last gate's counts are 1697, 105 and 69 (`explorations/compile-ladder/climb-batch-42c/gate/summary.txt:2`, `:74`); the one more is the promotion: R-1306's `XXX` test ran one step, `run`, and the promoted test runs two, `link` and `run`. R-1257's `compiler_tests/XXXStaticArgsPlainBesideGenericCompiled`, a call that writes its static arguments, is among the passing expected failures: the change does not reach it.
- `ant testOneLibrary` (03:29 to 03:58): 'BUILD SUCCESSFUL', 'Total time: 29 minutes 27 seconds'; 'Tests run: 892, Failures: 0, Errors: 0', the gate's 892 (`summary.txt:73`).
- `ant testSystem` (03:58 to 04:11): 'BUILD SUCCESSFUL', 'Total time: 13 minutes 1 second'; its four shards 'Tests run: 284', '270', '280' and '271', each 'Failures: 0', 1105 in all, the gate's (`summary.txt:76-79`). Walk binds each set by its name, which way A's name keeps a function of the members alone: `tests/SumSignAccumulator.fss`, which failed the probe's first form, passes.

The demos, since the overload rewrite is a phase that walk runs too: (pending at this commit: the demo driver runs after the suites.)

The four-thread atomic runs: not run; the change is not near transactions, top-level mutable state or the class loader's first load (compiler.md, "Testing an edit here").

## 10. The interpreter's suite on the compiled path (step 10)

The list, `tmp/.../cand-list.tsv`: the 22 programs of `ProjectFortress/tests/` that `explorations/compile-ladder/gate/suite-compiled.tsv` does not hold, that stopped at a run or a link in the count of 2026-11-24 (`explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv`), and that declare a top-level generic function or operator, each on two lines, under the one library and under the prelude. `explorations/coordinator/tools/suite-compiled/run.sh tmp/.../cand-list.tsv - tmp/.../suite tmp/.../suite-out` on `3c5b652e6c` (04:18 to 04:33 UTC):

    LISTED	44	PASS 2	FAIL 42	LEAVES 0	GONE 0
    tests/Array3SliceAtNonzeroBase.fss	one	listed	PASS
    tests/DispatchConvertedAgain.fss	one	listed	PASS

Both join `explorations/compile-ladder/gate/suite-compiled.tsv` under the one library, in the commit of this report (`suite-compiled.tsv:20`, `:72`). (Their runs on the base: pending at this commit.) The other 42 fail for causes the change does not reach, each by its own verdict: a static error of the checker (`IndexValuePairsDefault`, `RangeTest` and `VectorMatrixCastsWalk` under the prelude), a written static argument (`DispatchWrittenStaticArgWalk`, R-1257's kind), two generic members (`GenericBoundsMeetWalk`, `GenericFBoundsMeetWalk`, 'Unable to read serialized data', R-537's kind), inference (`InferLoneBoundMentionsParamWalk`, `InferTwoCommonParentsWalk`, `XXXInferSeveralBoundsWalk`), a size's overflow (`NatArithPowerWalk`, `NatBigSizeWalk`), the numeral beside a type parameter (`XXXNumeralBesideTypeParameterWalk`, R-1017), the prelude's string juxtaposition (`DispatchConvertedAgain` under the prelude, 'plain64[ ZZ64 , ZZ64 ] =/= plain64[ZZ64,ZZ64]'), and others of their own rows. No listed program was run, and none leaves the list.

## 11. Calls that now get a caller's template

(pending at this commit)

## 12. Sentences of the specification

None made false. `Specification/basic/overloading.tex:298-315` and `:378-387` and `Specification/basic/components/source-code.tex:505-509` state what the change builds. `grep -rn '~1492' Specification --include=*.tex` and `grep -rn '~1306' ...` print nothing. The two sentences that name row 537 stay true: "the compiled code generator fails on two declarations with static parameters whose bounds differ ... (row~537)" (`Specification/appendices/changes.tex:3179-3183`) and "the compiled code generator fails on it (row~537 of the revival's gap ledger)" (`Specification/advanced/overloading.tex:642-643`): it still fails, at the set's name (section 3). The revision note on the instance of a dispatched generic (`Specification/basic/overloading.tex:334-357`) stays true: where the static call selected the generic and no plain declaration applies, it runs at the instance inferred for the call.

## 13. Points to report

Each is reversible and holds nothing (POSITIONS.md, "Reversible stops do not hold a batch."); no step was taken that cannot be undone or that acts against a decision on record.

1. **Each test, failing compiled on the base with its expected failure echoed, and passing after, on each library; walk's output beside each.** Section 2: the home `ProjectFortress/tests/CrossComponentDispatchWalk.fss:1-63` red under the prelude and the one library on the base, green under both at `3c5b652e6c`, walk 'OK (1 test)' on the base and after; `ProjectFortress/compiler_tests/CrossComponentDispatchGenericReach.test:1-5` (the prelude; it is a compiled test of `compiler_tests/`, which the one library's track does not run) 'Tests run: 3, Failures: 1' on the base, 'OK (3 tests)' after; walk prints 'REACHED|PASS|' for R-1306's program (the probe's section 2).
2. **Each site of the probe's two tables, as the change leaves it.** D1 `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1486`, the static-arguments clause gone; D2 `STypesUtil.scala:1421`, unchanged; D3 `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:2434-2438`, a clause of its own, its filter `:2470` unchanged; D4 `CodeGen.java`'s pawn and `generateTopLevelOverloads`, unchanged; N1 and N2 one helper, `ProjectFortress/src/com/sun/fortress/compiler/OverloadRewriteVisitor.java:167-215`, the two copies in `forFnRefOnly` and `forOpRefOnly` deleted; N3 and N4 one function, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:5549-5571`, the copies in `forFnRef`, `forFunctionalRef` and the opened-size call deleted; N5 `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:1504-1525`, its two copies of the template's descriptor (`:604`, `:2384` at the base) now calls of it.
3. **The byte oracle's TOTAL line and its negative control on the final tree** (`oracle.sh /home/user/fortress-base42d <tree> <tree>/tmp/.../oracle` on `3c5b652e6c`): 'TOTAL jars 339, entries 34740, classes 27257, jars differing 0', 'FLIPS 52, caught 52'.
4. **Each compiled call of either library, a team test or a demo that now gets a caller's template, and what it runs against walk** (section 11): (pending at this commit)
5. **R-537's program's output after the change, and its key** (section 3): `compiler_tests/XXXOverloadTwoGenericBare` prints 'REACHED', then 'NoClassDefFoundError: XXXOverloadTwoGenericBare?$\=name{...\,...}?XXXOverloadTwoGenericBare\%Circle??$\=?Arrow?T,...String', 'Saw expected failure'; its key, `ProjectFortress/compiler_tests/XXXOverloadTwoGenericBare.test:1-3`, stays. This is also the section's reserved point "A set of two or more generic members whose failure changes": its failure moved from 'Unable to read serialized data' at the intersection schema to the name's comma at the principal's schema. 
6. **The checker's timing** (section 8): base 3m40.0s real, 4m24.9s user; change 4m09.6s real, 4m55.1s user; `diff` of the tables prints nothing; the `run.txt` files equal but for the change's 'Picked up JAVA_TOOL_OPTIONS' line; the second pass changed nothing (the profile's top frames, section 8).
7. **The drift check's places** (section 17).
8. **Each open row that cites a file edited, beyond the section's, and why it stays** (section 16): 82 rows, each with its reason.

The section's other reserved points are not reached: no class of the oracle's corpus differs (section 7); no declaration of either library is refused by the wider set (the count stage's `#total 0` on both trees, `ant testOneLibrary` 892 of 892, the distance stage, section 8).

## 14. Decisions

1. **Taking over the first launch's head, not redoing it.** Its commit `b1e2cd7e85` (steps 1 and 2) was verified by its own whole logs (the base failures echoed and seen, `s7base-run.txt`, `s7base-one-run.txt`, `junit-r1306-base.txt`; the passes after, `verify-a.txt`, `s7a-one-run.txt`); its step 3 edit was built (`build-b.txt`, 'BUILD SUCCESSFUL', classes newer than every edited source) and its prelude checks whole (`verify-b.txt`, `junit-r537-b.txt`, `probes-b-prelude.txt`). Only the logs that the machine's restart cut were run again: the one library's fourteen jars, the home through step 7's runner under both libraries, the probe's programs on the one library (`verify4-b.txt`). Way not taken: running the whole order of work again, which repeats whole logs.
2. **Step 3 built in full, way A′, not stopped at way A** (fork X37's default). The step stayed within the declarations that the section names (`forFnRef`, `forFunctionalRef`, `for_RewriteFnOverloadDecl` and the new functions beside them in `CodeGen.java`; the template's identity in `OverloadSet.java`; the helper in `OverloadRewriteVisitor.java`), no test of step 1 and no suite changed, and no class of the oracle's corpus differs (section 7). Way not taken: landing way A alone, with N3 and N4 as a settled fix for run 5.
3. **A third reading of the template routed through the one function**: the opened-size call's (`CodeGen.java:10083-10086` at the base), a copy of `forFunctionalRef`'s that the probe's table did not count. Way not taken: leaving it, a copy that the drift check would find.
4. **The sets built by a pass before the bodies, not on demand.** A nested scope's `CodeGen` is a fresh object, some with an extended type analyzer; a set built on demand would be split at whichever scope first named it. The pass (`CodeGen.java:3123-3127`) splits each at the component's analyzer, into one map that every nested `CodeGen` shares (`:466`). Way not taken: a lazy build at the first reference.
5. **The one function's fallback**: where a reference names no set of the component whose principal is generic, it names the declaration's own template at the reference's overloading schema, as the readings it replaces did, so every other generic reference is unchanged (the oracle). Way not taken: asking an `OverloadSet` for every generic reference, which would change the naming of every generic function's template.
6. **The rewrite keeps one reading of the set's shape, for the name's form only** (`hasOneGenericMember`): a set with one generic member takes the middle-dot name. Ways not taken: the middle-dot name for every set ((n2), a rename of every caller set across the corpus, and of walk's names with it), or the loader taught to read commas ((n3), NC's encoder, run 5).
7. **The tests: one case of each shape in the family's home, one assert of the twelve results against walk's answer**, each shape with its second call that runs the generic, the declarations in the family's own `test_library` apis (their names were free, so no new pair). Ways not taken: one assert per call (the same verdict in more lines); a file per case (fork X18 forbids it); a compiled twin of the home (the home is already on step 7's list).
8. **The checker's timing taken again in this session.** The first launch's base run (7m51.1s real, 4m32.5s user) was taken under the load of eight agents in another session; compiler.md's step 2 asks base and change in one session, so the base build ran again, right before the change. The change's run was started from a shell without the setup lines (section 8); its JVM, tree and table are the same, so it was kept, not run again under the heavier load that followed. Way not taken: a third pair of runs.
9. **The second pass changes nothing.** The profile puts the change's code at 0.24 % of the samples; no gain there to take. Way not taken: a speed change outside the rung's declarations, which the section does not ask.
10. **R-537's key not rewritten.** It names no message (`run_out_contains=REACHED` with an expected failure), and the failure stays a failure. Way not taken: pinning the new message, which would make the key the first to name it.
11. **Step 10's list: the 22 programs of `ProjectFortress/tests/` that the compiled suite does not hold, that stopped at a run or a link on 2026-11-24 (`explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv`), and that declare a top-level generic function or operator**, each under both libraries. Way not taken: all 93 programs not on the list that stopped at a run or a link (of the 329 that stopped there), most of which hold no generic declaration for the change to reach.
12. **Calls that now get a caller's template found by their jars**: a caller's set with one generic member, and only such a set, is named with a middle dot, so its template's class names one; the jars of the oracle's corpus, of the suites' compiled tests and of the candidates were scanned for it (section 11). Way not taken: an instrumented checker, which shows the calls but not what is written.

## 15. Defects and their homes

- **R-1492**, a compiled call of an imported generic never runs the caller's own more specific plain declaration: fixed; home 1, the plain gated test `ProjectFortress/tests/CrossComponentDispatchWalk.fss` (its `ident` and `echo` cases), which step 7 compiles under the one library and walk runs. The row closes.
- **R-1306**, a compiled call of a generic never runs another component's more specific plain declaration: fixed; home 1, `ProjectFortress/compiler_tests/CrossComponentDispatchGenericReach.test`, promoted from its `XXX` test, and the home's `echo` and `two` cases. The row closes.
- **R-537**, two generic members: not fixed, its failure moved (section 3); home 2, its existing gated expected failure `compiler_tests/XXXOverloadTwoGenericBare`, which asserts the rule's answer (each call runs the most specific declaration that applies); its row rewritten to state the failure as it stands (record.md).
(A probe of a set whose one generic member is not its principal: pending at this commit.)

## 16. Open rows that cite the files edited (P-180; fork X3)

`ledger.py find --open --all --cites <file>` for each of the five files prints 84 open rows. Two close with this rung: R-1492 (`tests/CrossComponentDispatchWalk.fss`) and R-1306 (`compiler_tests/CrossComponentDispatchGenericReach.test`). Each other stays, for the reason given; none is a case of a generic call's set of one generic member, which is the section's whole reach:

| row | claim, its start | why it stays |
|---|---|---|
| 304 | the code generator compiles a local function as a closure, but refuses a local function with static parameters of its... | stays: another construct of the code generator or the run time |
| 307 | **the compiled checker refuses by name to infer a `bool`, `dim` or `unit` static parameter** | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 320 | an api implemented by a component of another name does not link: a reference to its exported variable or function res... | stays: another construct of the code generator or the run time |
| 352 | the throws-clause static check is performed on neither path: a functional that throws a checked exception its `throws... | stays: another construct of the code generator or the run time |
| 353 | the compiled path cannot compile a `tryatomic` expression: `fortress compile` dies with `CompilerError: Can't compile... | stays: another construct of the code generator or the run time |
| 375 | the compiled path cannot compile an object expression: `o: Shape = object extends Shape end` stops `fortress compile`... | stays: another construct of the code generator or the run time |
| 377 | a component that imports the compiler prelude's `stringOps` natives and applies them to fifteen values dies in the co... | stays: another construct of the code generator or the run time |
| 400 | the compiled checker drops an overload arm whose size, unfixed by the call, occurs in its parameter type, instead of... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 406 | the compiled checker's instantiation exclusion does not compare boolean arguments: `object F extends { Flag[\true\],... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 480 | in the one-library world the compiled checker's `case` without a comparison operator picks `=`, where the specificati... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 482 | an extremum expression, `case most > of … end`, stops the compiled checker with `java.lang.Error: Not yet implemented... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 499 | the compiled checker accepts generic overloads in the more-specific relation that do not agree position by position,... | stays: the instance at which a dispatched generic runs, or its applicability at dispatch; C6 keeps R-538's reading and adds no instance rule |
| 506 | **the compiled checker's coercion attempt tries at most 64 combinations of the types it chooses for a generic's lone... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 507 | **the compiled checker's coercion attempt refuses any call with an untyped function argument**: `appl(bS, fn x => x,... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 509 | where a static type is wider than its value, the compiled run and `walk` run one generic body at different instances:... | stays: the instance at which a dispatched generic runs, or its applicability at dispatch; C6 keeps R-538's reading and adds no instance rule |
| 526 | on the compiled path a `try` expression used as an operand or call argument after another value, `"a" \|\| (try f() c... | stays: another construct of the code generator or the run time |
| 538 | the compiled path instantiates a generic declaration at the value's type where only dispatch reaches it, and at the c... | stays: the instance at which a dispatched generic runs, or its applicability at dispatch; C6 keeps R-538's reading and adds no instance rule |
| 579 | against the one library the compiled checker refuses the floor and ceiling brackets, `truncate` and `even` of a natur... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 594 | compiled, a generic functional method whose `self` parameter is not the first dies at run time with `NoSuchMethodErro... | stays: a method's or a varargs declaration's own overloading or template, not a top-level function's caller set |
| 701 | the code generator refuses a function or method declaration with a contract (`requires`, `ensures`, `invariant`): `fo... | stays: another construct of the code generator or the run time |
| 724 | the code generator stops on an object, or a trait that an object extends, that overloads a functional method with a s... | stays: a method's or a varargs declaration's own overloading or template, not a top-level function's caller set |
| 756 | the compiled checker crashes on a call, outside its trait, of a member whose type names a type `where`-clause variabl... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 764 | the compiled checker stops on a `bool` static argument at a method call, 'ClassCastException: TraitType cannot be cas... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 805 | the compiled checker refuses a tuple expression of indices at a function whose one parameter's type is `Index`: `take... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 851 | the compiled dispatcher matches the domain of an arrow-typed parameter at invariance, not contravariance: `fortress.d... | stays: another construct of the code generator or the run time |
| 853 | the compiled checker's specificity test can hold by a `Bottom` instance: `f(g: Blue -> ZZ32)` beside `f[\T extends Re... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 854 | the compiled checker does not check that a static parameter's bound names only parameters declared before it, the POP... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 964 | the code generator stops with a Java `RuntimeException`, 'typcase match failure!', on a `typecase` clause whose tuple... | stays: another construct of the code generator or the run time |
| 995 | on the compiled path a type that a hand-written class carries, other than an object over a payload class, has two nam... | stays: another construct of the code generator or the run time |
| 1001 | a local variable declared without an initial value stops the code generator, `OptionUnwrapException`, also in a valid... | stays: another construct of the code generator or the run time |
| 1007 | the compiled checker refuses an unwritten clause form of a big operator with two or more static parameters that nothi... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 1008 | under walk, a reduction that writes no static argument is not instantiated by the declared type of a method's return,... | stays: walk's own check or instantiation, which the change does not reach (walk binds the same sets by name) |
| 1009 | the compiled checker refuses a reference, as a value, to a name with several declarations of which one has static par... | stays: an overloaded function as a value, F-473's rule, another decision than a call's set |
| 1012 | the compiled checker accepts a reference to a generic function whose expected type is not an arrow type, as `p(count)... | stays: an overloaded function as a value, F-473's rule, another decision than a call's set |
| 1015 | the compiled checker reports a type error in the body of a reduction that writes no static argument, over a big opera... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 1017 | on both paths a numeral beside a declaration whose parameter is a type parameter without a bound does not go to a mor... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 1055 | on the compiled path an object whose one value parameter has a tuple type dies when it is constructed, `ClassCastExce... | stays: another construct of the code generator or the run time |
| 1067 | a compiled `typecase` clause's name bound at a trait above its selector's object type fails the JVM's verification at... | stays: another construct of the code generator or the run time |
| 1070 | a compiled `typecase` with `self` in one arm and a value of the listed type in the other, at a type that the `compris... | stays: another construct of the code generator or the run time |
| 1085 | a spread argument to a varargs parameter, `f(1, ys...)`, is dropped on both paths: walk and the compiled path call th... | stays: another construct of the code generator or the run time |
| 1086 | the code generator stops with `OptionUnwrapException` on a varargs method of a trait or object beside another of its... | stays: a method's or a varargs declaration's own overloading or template, not a top-level function's caller set |
| 1088 | the code generator stops at a call at an assumption of a generic trait of a method whose parameter has the trait's ty... | stays: a call at a type assumption keeps its set (D1's other clause, unchanged) or is refused by the code generator |
| 1106 | the code generator refuses the modifier `override` in a generic trait or object where the override's parameter types... | stays: a method's or a varargs declaration's own overloading or template, not a top-level function's caller set |
| 1146 | walk's load check refuses a unit whose own two overloads on closed traits an imported declaration covers at their mee... | stays: walk's own check or instantiation, which the change does not reach (walk binds the same sets by name) |
| 1203 | the code generator compiles a local function as a closure, but refuses two local functions of one name in a block, wh... | stays: another construct of the code generator or the run time |
| 1204 | the code generator compiles a local function as a closure, but refuses one with the `atomic` modifier, which the spec... | stays: another construct of the code generator or the run time |
| 1212 | two generic declarations of one name whose type parameters share a name and have different bounds stop code generatio... | stays: two generic declarations whose type parameters share a name stop code generation before any set is named; R-537's family, not C6's |
| 1217 | the code generator refuses a type assumption at the receiver of a call of a generic method: "Can't compile a type ass... | stays: a call at a type assumption keeps its set (D1's other clause, unchanged) or is refused by the code generator |
| 1218 | the code generator refuses a type assumption at a call of an overloaded function of another component, with a message... | stays: a call at a type assumption keeps its set (D1's other clause, unchanged) or is refused by the code generator |
| 1219 | the code generator refuses a type assumption at a call of a functional method whose `self` is not its first parameter... | stays: a call at a type assumption keeps its set (D1's other clause, unchanged) or is refused by the code generator |
| 1228 | the code generator stops with `OptionUnwrapException` on a varargs function with static parameters beside another of... | stays: a method's or a varargs declaration's own overloading or template, not a top-level function's caller set |
| 1230 | the code generator refuses an override of or by a method with static parameters of its own, as `override f[\U\](x: U)... | stays: a method's or a varargs declaration's own overloading or template, not a top-level function's caller set |
| 1245 | the code generator has no case for an array literal, as `[1 2 3]`, so a program with one does not compile, at the top... | stays: another construct of the code generator or the run time |
| 1251 | the code generator refuses a type assumption at a call of an overloaded generic function: "Can't compile a type assum... | stays: a call at a type assumption keeps its set (D1's other clause, unchanged) or is refused by the code generator |
| 1255 | a widening coercion, `coerce(x: ZZ32) widens = e`, passes the front end and the compiled checker, but the code genera... | stays: another construct of the code generator or the run time |
| 1257 | a compiled call that writes static arguments to a name with a plain and a generic declaration runs the plain one, whi... | stays: a call that writes static arguments keeps the declarations that they instantiate (site D3's filter, unchanged at its first check); the new clause stands only at a second check |
| 1286 | beside another error of the type check, the compiled checker reports a call of the tie that a set the overloading che... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 1292 | where the overloading check would refuse an override whose return type is no subtype of the overridden one's, a call... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 1298 | on the compiled path a call of a value of static type `Any`, `(v(3)).asString` for `v: Any`, is reported nowhere: `fo... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 1306 | a compiled call whose chosen declaration is generic, its static arguments inferred, never runs another component's mo... | closes with this rung |
| 1307 | a compiled call never runs another component's more specific functional method: `choose(s)` at `s: S = Vo`, with an a... | stays: a functional method, a varargs declaration chosen, another number of parameters: F-444's other kept-set limits, which the section leaves |
| 1308 | compiled against the one library, a call whose chosen declaration has a varargs parameter never runs another componen... | stays: a functional method, a varargs declaration chosen, another number of parameters: F-444's other kept-set limits, which the section leaves |
| 1310 | a compiled call never runs a more specific declaration of another number of parameters, a lone tuple parameter counte... | stays: a functional method, a varargs declaration chosen, another number of parameters: F-444's other kept-set limits, which the section leaves |
| 1344 | on the compiled path a top-level variable that nothing reads never runs its initialiser: `x: ZZ32 = k()`, `k` printin... | stays: another construct of the code generator or the run time |
| 1345 | on the compiled path a top-level tuple binding whose names are all wildcards never runs its right side: `(_, _) = f()... | stays: another construct of the code generator or the run time |
| 1354 | on the compiled path an object's own method beside a generic method that it inherits dies where a call reaches the in... | stays: a method's or a varargs declaration's own overloading or template, not a top-level function's caller set |
| 1389 | the code generator names a generic dotted method's closure table by its erased header, so an object's two generic met... | stays: a method's or a varargs declaration's own overloading or template, not a top-level function's caller set |
| 1390 | the compiled checker passes over a declaration whose size the call cannot fix, which the argument fits without a conv... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 1420 | compiled, an overloaded function as a value that no call's arrow-typed parameter takes stops the code generator where... | stays: an overloaded function as a value, F-473's rule, another decision than a call's set |
| 1422 | compiled, an overloaded function returned at a declared arrow type dies where its result is called, 'IncompatibleClas... | stays: an overloaded function as a value, F-473's rule, another decision than a call's set |
| 1437 | on the compiled path a generic declaration whose type parameter types two arguments, or a pair's two elements, is not... | stays: the instance at which a dispatched generic runs, or its applicability at dispatch; C6 keeps R-538's reading and adds no instance rule |
| 1444 | the compiled checker meets a `ZZ32` value and a float numeral at `RR64` in an array literal or a join, but at one typ... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 1456 | against the one library the compiled checker refuses `1.0 / 3000000000.0`, which the fold writes as `1.0 / 3000000000... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 1465 | the compiled checker does not check a static argument written at a generic functional method's call against a bound t... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 1475 | compiled, a later arm of a parallel group nested inside another later arm is compiled again, with a new task class, f... | stays: another construct of the code generator or the run time |
| 1479 | the compiled checker's check that no intermediate node is left after the type check dies with `ClassCastException` wh... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 1486 | the code generator stops on an object that inherits one `opr`-parameterised functional method through two traits, `tr... | stays: an `opr`-parameter generic in a set, or a set without a principal: OverloadSet's other arms, the suite's C1 and later rungs |
| 1492 | a compiled call whose chosen declaration is an imported generic one never runs the caller's own more specific plain d... | closes with this rung |
| 1568 | compiled, a call dispatched over a plain declaration and one generic in an `opr` static parameter runs the plain one... | stays: an `opr`-parameter generic in a set, or a set without a principal: OverloadSet's other arms, the suite's C1 and later rungs |
| 1574 | compiled, an overloaded function whose declarations have no principal member, bound to a local variable and called, d... | stays: an `opr`-parameter generic in a set, or a set without a principal: OverloadSet's other arms, the suite's C1 and later rungs |
| 1582 | the compiled checker accepts a functional method call through a type parameter of two unrelated bounds whose declarat... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 1583 | the compiled checker's static choice at a functional method's override names the overridden declaration: `f(B, 17)` f... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 1586 | the compiled checker does not decide a generic function's size condition at a reference whose static arguments are wr... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |
| 1598 | the compiled checker crashes, `OptionUnwrapException` in `STypesUtil.gatherMethods`, on a component that instantiates... | stays: a decision of the checker at another site (inference, sizes, coercion, ties, bounds, a crash) that the change does not reach |

## 17. The drift check's places

Each decision site that the diff adds or widens, of the batch record's five kinds (`explorations/coordinator/CLIMB-BATCH-42.md:1595-1602`), with the search of `ProjectFortress/src` for the thing that it decides:

- **D1, which calls keep their applicable set** (the declaration that a call runs), widened: `STypesUtil.scala:1486`, the static-arguments clause gone, the type-assumption clause kept. Search: `grep -rn 'reachedOverloadings\|bestSargs.isEmpty\|exists(assumesType)'` over the Scala and Java prints `STypesUtil.scala:1421` (the definition), `:1486-1487` (this site) and `:1498` (`case _ if !bestSargs.isEmpty`, the applicand that is no `FunctionalRef`, which has nowhere to put static arguments and decides no set). No other place decides it.
- **D3, a typed reference with static arguments at a second check**, added: `Functionals.scala:2434-2438`, a clause of its own before the `FunctionalRef` clause, whose filter (`rewriteOverloading`, `:2470`) is unchanged and still decides a first check's set at written static arguments. The second checks themselves are `Operators.scala`'s re-checks of operands that it has checked: a loose juxtaposition checks its operands (`:105`), then the juxtaposition's operator application over them (`:183-186`, `:192`), and the probe read two more (its `:390`, `:420`); none decides a reference's set, so none holds a copy.
- **N1 and N2, a set's name** (a mangled name): one helper, `OverloadRewriteVisitor.nameSet` and `setName` (`:167-215`). Search: `grep -rn "append('{')\|'\\u00b7'"` prints only `OverloadRewriteVisitor.java:204` and `:209`; walk binds the set by that name as a string (`OverloadRewriter.java:74-93`, `BuildTopLevelEnvironments.java:128-134`) and decides nothing of its form. The form answers the class loader's reading of a name (`runtimeSystem/Naming.java`'s static-argument separator, `InstantiatingClassloader.closureClassPrefix`'s `.` to `/`): two places that must agree, the loader's decoding and the rewrite's encoding, which NC's one encoder and decoder (run 5) make one; a finding for that rung, not this one's to widen to.
- **N3 and N4, the template that a reference with static arguments names**: one function, `CodeGen.genericTemplate` (`:5549-5571`), asked by `forFnRef` (`:5446`), `forFunctionalRef` (`:5649`) and the opened-size call (`:10101`). Search: `grep -rn 'genericFunctionPkgClass'` under `compiler/` and `runtimeSystem/` prints, beside it, `CodeGen.java:2343` (a covered api declaration's template at the cover's instance), `:4850-4855` (a generic function's own template, its declaration), `:9367` (the varargs factory's template), `OverloadSet.java:588`, `:609`, `:2436`, `:2439` (the set's own writing of its template, through `templateSchema`), `:1546`, `:1558` (a generic arm's owner's template), `:1941` (a functional method's template), `:3095` (a method's); and `getOverloadingSchema` at `CodeGen.java:8866` (a dotted generic method's call). Each names another thing than the template that a reference to a caller's set names; none reads a caller's set.
- **N5, the template's identity from the principal**: `OverloadSet.templateSchema` and `templateFieldDesc` (`:1504-1525`). Search: `grep -rn 'makeArrowDescriptor(ifNone, overloadedDomain(), getRange())'` prints only `OverloadSet.java:1506`, inside `templateSchema`; its two earlier copies (`:604`, `:2384` at the base) call it now.
- **The set's build**: `CodeGen.rewrittenSets` (`:10449-10468`), the one build of a `_RewriteFnOverloadDecl`'s `OverloadSet.AmongApis`, which `for_RewriteFnOverloadDecl` and `genericTemplate` share. Search: `grep -n 'new OverloadSet.AmongApis'` in `CodeGen.java` prints it alone; the other `split(true)` calls (`:8747`, `:10588`) build a component's own sets and a functional method's, not a caller's.

So, after the change, which declarations a compiled call dispatches over is decided at D1 to D4 and no new site, and how a caller's set with one generic member is named, typed and written is decided once: its name by the rewrite's one helper, its template's identity by `OverloadSet` from its principal, read by the code generator's one function. The rewrite keeps one reading of the set's shape, `hasOneGenericMember` (`OverloadRewriteVisitor.java:222-230`), which decides only the name's form, the middle dot, and not the template's identity; where that one generic member is not the principal, the set is written as no template and the name's form does not matter (section 11).
