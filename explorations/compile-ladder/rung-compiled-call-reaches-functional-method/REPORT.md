<!-- The report of climb batch 43's rung D: the probe's patch as applied, by which a compiled call runs the most specific declaration of any component also where it is a functional method (R-1307) or generic (R-1635), with three small faults of the same dispatch (R-1662 to R-1664); its tests on the base's code and on the patched build, the count stage's tables and seconds, and the sentences it makes false. -->

# D: a compiled call reaches another component's functional method and its generic declaration

Climb batch 43, run 1, rung D, slug `rung-compiled-call-reaches-functional-method`, branch `wip/rung-compiled-call-reaches-functional-method`, base `a45ec22ded`. The worktree was seeded from `/home/user/fortress-base43`. The patch was committed first, unbuilt (`3469c237d3`), then the tests (`8f0dd59274`, `5cd88a61d4`), each seen failing on the base's code before the patch was built.

- problem: `explorations/fortress-gap-ledger.md:808` (R-1307), `:1632` (R-1635), `:878` (R-1662), `:879` (R-1663), `:880` (R-1664), `:710` (R-537); the probe's table of base and walk lines, `explorations/perf-probes/dispatch-functional-methods/REPORT.md:43-65`
- spec: `Specification/basic/overloading.tex:298-315` ("we choose an arbitrary declaration among the declarations such that no other applicable declaration is more specific than them"), `Specification/basic/components/source-code.tex:494-509` (an imported functional, "either a top-level function or a functional method", overloads with the component's own)
- precedent: climb batch 42d's rung C6, the same function for a plain declaration below a generic one, `explorations/compile-ladder/rung-compiled-generic-call-reaches-plain/REPORT.md`, "1. What changed and why"; the patch on file, `explorations/perf-probes/dispatch-functional-methods/prototype.patch`
- deviation: at the worker's head, `5664b1adff`, none: `git diff a45ec22ded 5664b1adff -- ProjectFortress/src` is byte for byte the patch file. The skeptic's two fixes follow it, `5c60b3517b` and `79a1693d06`, in `OverloadSet.java` and `CodeGen.java` (`SKEPTIC.md`)
- historical: `ProjectFortress/src/com/sun/fortress/compiler/OverloadRewriteVisitor.java`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala` (each in the team's tree at `a874948ac`)

## 1. What changed and why

The goal: a compiled call runs the most specific declaration of its name that applies to the values, also where that declaration is another component's functional method or its generic declaration, as walk runs it and P-181 asks.

One function decides a call's set, `STypesUtil.reachedOverloadings` (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1439-1508`), and stays the only one. On the base it left out every functional method (R-1307) and every declaration whose static parameters the call does not fix (R-1635). It now takes both, for a chosen declaration of either kind, and leaves out only what another member's own method already runs. So a call that reaches nothing new keeps its set, its direct call and its class file. The design, and the ways not taken for it, are the probe's (`explorations/perf-probes/dispatch-functional-methods/REPORT.md`, sections 1 and 2); this rung changed nothing of them.

The other four files, under `ProjectFortress/src/com/sun/fortress/`:

- `scala_src/overloading/OverloadingOracle.scala:55-66`: two functional methods are compared with their declaring traits appended only where `self` stands at one place in both (R-1662).
- `compiler/OverloadSet.java:1527-1554`: a generic arm of a component's own dispatch runs at the template's static parameters only where they meet the arm's bounds (`boundsHold`; R-1663); `:3067-3103`: in a caller's set only the principal member runs at the call's static arguments, and an api's generic declaration keeps its instances in a table of the caller's class. By the skeptic's fixes, `callersTables` (`:3097-3103`) also names the table of the caller's own generic declaration, which the component writes otherwise only for a name that it overloads itself, and `staticParametersOf` (`:2307-2316`) bounds each static parameter also by its `where` clause, so that an arm tests that bound.
- `compiler/codegen/CodeGen.java:3198-3209`: writes those tables beside the component's own; `:10488-10514`, `forwardToMember`: the method at the one member's signature calls the generic declaration that covers it (R-1664).
- `compiler/OverloadRewriteVisitor.java:173`, `:223-230`: a set with any generic member takes the name that the class loader can read, where only a set with exactly one did (R-537's first half).

`git apply` reported no offset and no fuzz, and `git diff | diff - prototype.patch` printed nothing. 157 lines added, 52 removed, as `git diff --stat` counts them.

## 2. The tests

On the base's code, through `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base43 <private caches> junit <the .test files>`, in a run that ended before `ant compileAll` first ran on the patch. On the patch, through `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh`.

| test, in `ProjectFortress/compiler_tests/` | row | on the base | on the patch |
|---|---|---|---|
| `CrossComponentDispatchMethod`, was `XXXCrossComponentDispatchMethod`, `CrossComponentDispatchMethodLink.test` folded in | R-1307 | links; run red, 'FAIL:  top-level at S =/= method at V' | PASS |
| `OverloadTwoGenericBare`, was `XXXOverloadTwoGenericBare` | R-537 | links; run red, 'NoClassDefFoundError' | PASS |
| `OverloadExistentialMeet`, was `XXXOverloadExistentialMeet` | R-537 | links; run red, 'NoClassDefFoundError' | PASS |
| `CrossComponentDispatchGenericBelow`, with `CrossDispGenBelow`; the probe's `GenBelowPlain`, `GenBelowA` | R-1635 | links; run red, 'FAIL:  plain =/= generic' | PASS |
| `FunctionalMethodOverloadSelfPlaces`; the probe's `DfmMethOne` | R-1662 | links; run red, 'FAIL:  pair P =/= pair R' | PASS |
| `OverloadGenericArmBoundUnmet`; the probe's `DfmTwoOwn` | R-1663 | links; run red, 'FAIL:  round =/= shape' | PASS |
| `CrossComponentDispatchGenericCover`, with `CrossDispCoverA` and `CrossDispCoverT`; the probe's `DfmFwRun`, `DfmFw`, `DfmFwT` | R-1664 | links; run red, 'NoSuchMethodError' | PASS |
| `one_library_tests/EqualityNegationTwoNumberTypes`, against the one library | R-1307 | compiles; run red, 'FAIL: a = r and a =/= r are not both true' | PASS |

The skeptic added `CrossComponentDispatchOwnGenericBelow`, and cases of a `where` clause's bound to `CrossComponentDispatchGenericBelow` and `OverloadGenericArmBoundUnmet`, each red on the worker's head; their runs, and the runs of this section's tests on the final code, are in `SKEPTIC.md`.

The lines echoed before the base's runs:

```
Expected failure: CrossComponentDispatchMethod: link passes, run red: 'FAIL: top-level at S =/= method at V: choose(s: S = Vo)', no PASS.
Expected failure: OverloadTwoGenericBare and OverloadExistentialMeet: link passes, run red: a NoClassDefFoundError at the call's overload class, no PASS.
Expected failure: CrossComponentDispatchGenericBelow: link passes, run red: 'FAIL: plain =/= generic: gb(s: Any = "s")'.
Expected failure: CrossComponentDispatchGenericCover: link passes, run red: NoSuchMethodError on CrossDispCoverA.cv(S, S).
Expected failure: FunctionalMethodOverloadSelfPlaces: link passes, run red: 'FAIL: pair P =/= pair R: pair(p: P = Po, o: Object = Ro)'.
Expected failure: OverloadGenericArmBoundUnmet: link passes, run red: 'FAIL: round =/= shape: a Square held as a Shape ...'.
Expected failure: EqualityNegationTwoNumberTypes: the compile passes, its run is red: 'FAIL: a = r and a =/= r are not both true', no PASS.
```

Every one failed that way. From the first run, `junit` over the nine `.test` files of the first seven rows:

```
FAIL:  top-level at S =/= method at V; choose(s: S = Vo)
Caused by: java.lang.NoSuchMethodError: 'fortress.CompilerBuiltin$String CrossDispCoverA.cv(CrossDispFnTraits$S, CrossDispFnTraits$S)'
FAIL:  round =/= shape; a Square held as a Shape gets the declaration bounded by Shape
FAILURES!!!
Tests run: 16,  Failures: 7,  Errors: 0
```

From the run of `EqualityNegationTwoNumberTypes.test` with `FORTRESS_LIBRARY=one`:

```
. compile .../one_library_tests/EqualityNegationTwoNumberTypes  OK (time = 5827ms)
FAIL: a = r and a =/= r are not both true
Tests run: 2,  Failures: 1,  Errors: 0
```

Two earlier runs of this one test gave no verdict on it. In the first it had a `link` key, and `OneLibraryComponents.test` was named by the worktree's path, so the library's entries carried the worktree's paths and `link` began to compile the library again from the base build's; I stopped it, which left the jar of `FortressLibrary` empty. In the second, started before I saw that, the run could not load the library. I then compiled that one component again with the base's code, and the run above followed.

On the patch, the tests above that run on the prelude, the tests of `compiler_tests/` named for a cross-component dispatch and R-537's `XXXGenericBoundsMeet` with its link test, 22 `.test` files in one JVM:

```
########## [rungD] fortress junit, one JVM: CrossComponentDispatchMethod.test OverloadTwoGenericBareLink.test ...
OK (43 tests)
```

`XXXGenericBoundsMeet` and `XXXCrossComponentDispatchTupleParam` report 'Saw expected failure'; no other verdict of the family moved. `XXXGenericBoundsMeet` still dies with 'Unable to read serialized data for XXXGenericBoundsMeet...$\=sort{...}...Intersection...Arrow...', the call's template named at the members' intersection schema.

The one-library test on the patch, with the library's fourteen components compiled in the same JVM, `FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh rungDone ProjectFortress/one_library_tests OneLibraryComponents.test EqualityNegationTwoNumberTypes.test`:

```
. run ProjectFortress/one_library_tests/EqualityNegationTwoNumberTypes (1853ms) PASS
OK (16 tests)
```

Walk's answers were not run again: the section takes them from the probe's table (`explorations/perf-probes/dispatch-functional-methods/REPORT.md:43-65`), and each asserted value is that table's.

## 3. The checker's count and time

The count stage, `explorations/coordinator/tools/checker-count/run.sh`, once on the base build (`a45ec22ded`) and once on this tree's build (`5cd88a61d4`, whose code is `3469c237d3`'s and is the final one), one after the other in one session, beside the batch's other rungs:

```
base   seconds 256   load at start 13.93, at end 11.07   #total 0
tree   seconds 294   load at start 11.07, at end 12.36   #total 0
```

`diff` of the two tables prints nothing, and so does `diff` of the two `run.txt` files with each tree's path replaced by one word. The seconds are one run each on a loaded machine: 4 CPUs, Intel(R) Xeon(R) Processor @ 2.10GHz, family 6 model 207, 2100 MHz, booted 2026-12-23 03:30 UTC, `openjdk` 25, `FORTRESS_THREADS=1`. They show no slowdown of several times. The rung makes no second pass for the checker's speed, by the brief: the batch's rung Q is that pass.

The distance stage was not run: the section asks for the count alone, and the gate runs both on the merged tree.

## 4. The interpreter's suite on the compiled path

The change is on the compiled path, so 47 programs of `ProjectFortress/tests/` were run compiled with this tree's build, under each library, after the last edit: 40 that `explorations/compile-ladder/gate/suite-compiled.tsv` does not hold and whose overloads the change could reach, and seven that it holds, six of them `XXX` programs of a dispatch and `CrossComponentDispatchWalk`. `explorations/coordinator/tools/suite-compiled/run.sh <list> - <work> <out>`, one library after the other:

- Two programs that the list does not hold pass, and are added to it under the one library: `tests/XXXOverloadExistentialMeetWalk.fss`, walk's sibling of `OverloadExistentialMeet`, which walk refuses at load (R-539) and which now prints PASS compiled, under both libraries; and `tests/TraitGenericMethodInference.fss`, which passes under the one library. The second calls one trait's dotted methods, which this change does not touch, and no run of it on the base was made, so no cause is claimed.
- The seven listed ones pass under both libraries.
- The other 38 fail under the one library. Those that end in a message of the code generator, the class loader or the run, by row: 'duplicate entry' (R-1212); for a set with no principal member, 'Unable to read serialized data' (R-537: `GenericBoundsMeetWalk`, `GenericFBoundsMeetWalk`, and the value `f[\A, B\]` of `XXXGenericOverload2`); 'FunctionalMethod cannot be cast to class [...] Method' in `OverloadSet$ForTraitOrObject.getFunctionToCall` (R-724, five programs), a code path that the patch does not touch; and 'Index 1 out of bounds for length 1' in the class loader (the message of R-1354: `LibraryOverloadFamilies`, `MethodStaticArgOverloadedReceiver`). `LibraryOverloadFamilies` run on the base's code against the base's one library ends in the same message, so that failure is not the patch's. The others are refused by the checker, or stop at gaps of other mechanisms that this change does not meet.

No program leaves the list. After the skeptic's fix of the `where` clause's bound, `tests/GenericWhereBesideUnboundedWalk.fss` passes compiled under the one library and joins it.

## 5. The specification's sentences

`Specification/basic/overloading.tex:298-315` and `Specification/basic/components/source-code.tex:494-509` already say what the compiled path now does; the rung edits no text of the specification. For the rows it closes, `grep -rn '~<row>' Specification --include=*.tex` prints nothing for 1307, 1635, 1662, 1663 and 1664. For 537 it printed two lines, and each sentence that held them was false in part. The skeptic corrected both (`cf90b393c1`), not the gather:

- `Specification/advanced/overloading.tex:639-643`, the revision box of "Declarations with Static Parameters": "The interpreter runs the pair allowed above, reading two declarations with static parameters on their declared domains, [...]; the compiled code generator fails on it (row~537 of the revival's gap ledger)." The pair allowed above, `ident[\T extends Shape\](x: T): T` beside `ident[\T extends Round\](x: T): T`, names both static parameters `T`, so the code generator still stops on it, 'duplicate entry' (R-1212, `compiler_tests/XXXGenericBoundsSharedNameCompiled`); with the second named `U` it runs. The row named is no longer the pair's: the sentence now names R-1212, and R-537 for a set with no least specific declaration.
- `Specification/appendices/changes.tex:3331-3337`, an Appendix I Effect: "the compiled code generator fails on two declarations with static parameters whose bounds differ, the pair the Return Type Rule allows in \secref{overloading-static-params} among them, and on the example of the type group's paper of 2019 that overloads a method over an array list and a list (row~537)". False for the example of 2019 (`OverloadExistentialMeet`), and for the pair the row was the wrong one: it stops by R-1212, as above. What stays true besides is that the code generator fails where no declaration of the set is less specific than every other, as three `sort` over `ListI` bounded by `A`, by `B` and by both (`XXXGenericBoundsMeet`, R-537).

No other sentence of the specification on the compiled dispatch changes: `Specification/basic/overloading.tex:357-367` (the instance at which a dispatched declaration runs, rows 538 and 1437) stays true, since a generic arm still runs at the values' types.

## 6. Decisions

1. *The patch as it is on file.* The section settles it; nothing of it was re-weighed. The ways not taken are the probe's, `explorations/perf-probes/dispatch-functional-methods/REPORT.md`, section 2.
2. *The two promoted pairs of R-537 keep their link test, and `CrossComponentDispatchMethod`'s is folded in.* The section folds only the last. The other way, folding all three, was not taken: the skill's form of a promoted run-time pair keeps its three files (`compiler_tests/NatRtTask`, `fd5cb48648`). Each program's `println("REACHED")` is gone, since no key reads it now.
3. *`EqualityNegationTwoNumberTypes.test` has the keys `compile` and `run`, as `OneLibraryRunHello.test` does.* The other way, `link`, compiles each component without a current entry, the library's too; a program of no import needs none. Seen in this rung's first run of it (section 2).
4. *Each probe program is a test of its own, and `OverloadGenericArmBoundUnmet` keeps a case that `OverloadTwoGenericBare` also asserts*, a `Circle` held as a `Shape`. The section names the program with an assert for each value printed. The other way, one more assert in `OverloadTwoGenericBare`, was not taken: on the base that program dies before it can show R-1663's wrong body.
5. *The names.* The two cross-component programs take the family's names, `CrossComponentDispatch...` with helpers `CrossDisp...`; the two of one component, those of the overload tests beside them. `git ls-files` found no file of these names. The declarations inside are each program's own, but for `gb` and `cv`, which no library and no other test declares.

## 7. Points to report

- The patch as applied: the file, byte for byte (section 1).
- Each test's verdict on the base and on this tree: section 2. No test of the compiled suites changed its verdict beyond the three promoted, among those run here; the probe's run of 235 compiled tests found the same three (`explorations/perf-probes/dispatch-functional-methods/REPORT.md:74`).
- The count stage's seconds: 256 on the base, 294 on this tree (section 3).

No step was taken that cannot be undone or that acts against a decision on record.

## 8. Defects and their homes

- R-1307, R-1635, R-1662, R-1663, R-1664: home 1, repaired, each with its plain test of section 2.
- R-537: home 1 for a set whose principal member is generic, `OverloadTwoGenericBare` and `OverloadExistentialMeet`; home 2 for a set with no principal member, `XXXGenericBoundsMeet`, which stays. `record.md` holds the row's new line.
- The walk defects that the probe found, R-1665 and R-1666, are not this rung's.
- The runs of sections 2 and 4 measured no defect that the ledger lacks. The skeptic's programs measured one, a method that a generic trait declares at its own static parameter: home 2, `compiler_tests/XXXMethodNarrowedAtTraitParameter`, a new row in `record.md`.

## 9. For the gather

`InGeneric.fss` of `explorations/perf-probes/generic-equals/programs/` runs on the merged tree, where rung N's generic `=` is the chosen declaration and `Plain`'s own `=` should run below it, as under walk. If it does not, the gather writes the row; it holds nothing.

**Commands.** `old-fortress.sh` with `FORTRESS_LIBRARY=one` needs a private caches folder that exists and is empty before its first use, else it copies the prelude's caches into it. Its library is filled by `compile <base build>/Library/FortressLibrary.fss` and the other components, named by the base build's paths; named by a worktree's, the entries carry the worktree's paths and a later `link` compiles the library again.

**Rules for the skills.** None beyond that.

**Questions for the curator.** None.
