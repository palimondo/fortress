# Rung V of climb batch 38b: walk's overrides and imports

problem: the gap ledger's rows R-1109, R-1126, R-760, R-1146, R-1147, R-1267 and R-744, measured by their reproducers on the base (`explorations/fortress-gap-ledger.md:519`, `:525`, `:492`, `:529`, `:530`, `:542`, `:491`)
spec: `Specification/basic/traits.tex:673-683` (override); `Specification/basic/components/source-code.tex:257-259` (one overload set of the declarations declared and imported); with P-26, for written static arguments, `Specification/basic/overloading.tex:149-151`
precedent: `Constructor.providedByTrait`, an override in a trait leaving out per declaration what it overrides (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:618`); `GenericMethod`'s instance factory binding the static parameters (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/GenericMethod.java:75`); walk's factory of a top-level name's instances at written static arguments (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:3182-3220`)
deviation: R-1147's check of an import that declares a name once was made and withdrawn, since it refuses the library, so R-1147 and R-1267 stay open (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildTopLevelEnvironments.java:179`)
deviation: an inherited generic method is now gathered beside an object's override of its name unless the override overrides it on its readable declared domain, where the team's walk hid it by name (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:266-271`)
historical: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java`, `GenericMethod.java`, `DottedMethodApplication.java`, `OverloadedFunction.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildTopLevelEnvironments.java`, `Specification/appendices/changes.tex`, `Specification/basic/inference.tex`, and the team's tests `ProjectFortress/tests/XXXgenericMethod1.fss`, `XXXgenericMethod2.fss` and `XXXgenericMethod3.fss`, renamed to `GenericMethodBesideAbstract1.fss`, `2.fss` and `3.fss`, only their component line changed (`ProjectFortress/tests/GenericMethodBesideAbstract1.fss:12`)

Two launches worked the rung. The first, in climb batch 38b's first Workflow run (`wf_cee35a67-7b3`; its transcript `agent-a2c044437ab4d5201.jsonl` is kept in the transcript backup, `/home/user/fortress-transcripts-blinded/projects/-home-user-fortress/925d7fbd-f14c-4f3f-96c6-199d3c5d929f/subagents/workflows/wf_cee35a67-7b3/`), seeded the worktree and made every commit up to `0e5652d1b`; its skeptic then fixed one defect of the change and corrected the record (`eaa3114b7` to `47861caa0`, `SKEPTIC.md`). The container was rebuilt after that, which took the worktree and its `tmp/` logs. The second launch, in the batch's relaunch, seeded the worktree again from the pushed branch (`seed-worktree.sh`, exit 0; HEAD `47861caa0`, no uncommitted file) and took over that head. It changed no code and ran no build, test or suite again: the head's code is `eaa3114b7`'s (`git diff --stat eaa3114b7 HEAD -- ProjectFortress/src` prints nothing), whose runs sections 2 and 6 quote. It verified the commits by reading: the diff against the section; each file:line this report cites, on the head; the test-first order in the first launch's transcript (each `Expected failure:` echo with its harness run at 18:48:41-18:50:00 UTC, the first `ant compileAll` at 18:51:22); the specification's grep (section 7); and record.md's seven rows, by `ledger.py check --rows` (only the number rule of the four `NEW-` rows fails). It brought this report up to the skeptic's fix and runs (sections 1, 2, 6, 8, 9, 11 and 15).

## 1. What changed and why

Each row was taken in the section's order, its test first, seen failing through the harness on the base's code before any build of the rung (all six failing runs ran at 18:48-18:50 UTC, before the first `ant compileAll` at about 18:51), then fixed, each in its own commit.

1. **R-1109, an override that hides other overloads** (`47238563d`). `Constructor.finishInitializing` recorded each name that one of the object's own declarations overrides and gathered no declaration of that name from its traits (`accumulateEnvMethods`'s `alreadyOverridden` filter; the team's text at `a874948ac`, `Constructor.java:450`). It now leaves out, per declaration, each declaration that the object's immediate supertraits provide and that an override of the object overrides (`overriddenBy`, the reader that `providedByTrait` already uses for an override declared in a trait), by adding it to `notInherited` (`Constructor.java:266-271`); the name filter and its two parameters are gone (`accumulateEnvMethods`, `:810-870`), and the generic branch reads `notInherited` too. Test: `tests/XXXOverrideKeepsOtherOverloadsWalk.fss` promoted to `OverrideKeepsOtherOverloadsWalk.fss`.
2. **R-1126 and R-760, a generic method's parameter types** (`cf02f87f6`). `GenericMethod.finishInitializing` read the parameter types and the return type in an environment without the method's own static parameters (the team's TODO, "Inject type parameters into environment as symbolics", `a874948ac`, `GenericMethod.java:133`), so finishing an overloaded name that holds a generic method stopped, 'Missing type U'. It now reads them in the declaration's type environment (`getTypeEnv`), extended with each static parameter as a symbolic type with its bounds (`SingleFcn.createSymbolicInstantiation`), as the instance factory binds them (`GenericMethod.java:139-159`). A first form read them in `getEnv()` extended: it fixed the object form and R-1126, but the trait form of R-760 still stopped, 'This should have been an environment with a Top Level', at the bound `Shape` (a probe, section 4); `getTypeEnv` is the environment the method's instances read types in. Tests: `XXXAsIfGenericMethodOverloadsWalk.fss` promoted to `AsIfGenericMethodOverloadsWalk.fss`; R-760's `XXXDispatchGenericMethodBesidePlain.fss`, run once after the fix, turned red ('Expected failure or exception, saw none') and is promoted to `DispatchGenericMethodBesidePlain.fss`, its pointer "(ledger R-760)" dropped, with the trait form of R-760's notes added (two assertions).
3. **R-1146, an imported cover** (`91069defd`). Walk finished a unit's own declarations of a name as a set of their own (`BuildEnvironments.forFnDecl3`), so an imported declaration at their meet did not count: `choose(s: S)` and `choose(t: T)` beside an imported `choose(v: V)` were refused. The set that joins the unit's declarations of a name with its imported ones (the rewrite's `_RewriteFnOverloadDecl`, `BuildTopLevelEnvironments.for_RewriteFnOverloadDecl`) already re-checks the unit's own pairs with every declaration of the set as a cover. So in that node's pass 2 the unit's own set is marked `checkedWithImports` (`BuildTopLevelEnvironments.java:137-147`), and its own finishing checks no pair (`OverloadedFunction.java:66-70`, `:128-138`, `:275`). Test: `tests/ImportedCoverMeetRuleWalk.fss`, with `test_library/ImportedCoverMeetRuleTraits` and `ImportedCoverMeetRuleChoose`. The joined set is the overload rewrite's, built only at a reference to the name (`ProjectFortress/src/com/sun/fortress/compiler/OverloadRewriteVisitor.java:112`), so a unit that declares and imports the name and never refers to it is still checked alone and refused: R-1146 stays open for it, `tests/XXXImportedCoverExportedWalk.fss` with `test_library/ImportedCoverExportedChoose` (the skeptic's finding 2).
4. **R-1147, two imports of one signature: not small, withdrawn.** The set adds an import that declares the name once as checked already (`of.addOverload((SingleFcn) oapi_val, true)`, `BuildTopLevelEnvironments.java:179`), so it is compared with nothing, while an imported overloaded name's overloads are compared (`addOverloads`). `dae037f67` dropped the `true`; the test passed ('OK Saw expected refusal at load'). Walk's suite on that code then stopped seven programs of the library and the team's tests (section 6): the fix reaches the library, outside this rung's files, so `ad7490902` restores the line and turns the test into an expected failure, `tests/XXXImportsDuplicateSignatureWalk.fss` and `.test` (fork X3). R-1147 stays open with its whole new line (record.md); the two places it waits for are rows NEW-V-1 and NEW-V-2.
5. **R-1267, two on-demand imports with nothing at their meet, run once after R-1147's fix.** With `dae037f67`'s check walk refused the set in the Meet Rule's words, the XXX test turned red, and `99e56576a` promoted it to `OnDemandImportsMeetWalk`. With R-1147's check withdrawn, `ad7490902` turns it back into `tests/XXXOnDemandImportsMeetWalk.fss` and `.test`; R-1267 stays open, its reproducer that test.
6. **R-744, a dotted call's written static arguments** (`9dd37a250`). `DottedMethodApplication.genericOverloadsAt` returned null where an overload is no generic method's instance, and `typeApply` stopped with the team's stub (`a874948ac`, `DottedMethodApplication.java:130`). It now leaves such an overload out and instantiates the generic methods whose static parameters take the written arguments (`DottedMethodApplication.java:171-205`), as walk's factory does for a top-level name (`OverloadedFunction.java:3182-3220`) and as the checker types the call (F-433); the unreachable stub goes. Test: `tests/DottedStaticArgsPlainBesideGenericWalk.fss`. R-744's own form prints the generic instance (section 4). The skeptic's fix (`eaa3114b7`) completes it on a receiver assumed at a trait, whose overloads are the trait's generic methods themselves (`asMethodOverloads`): a `GenericMethod` overload now stands for its own generator (`DottedMethodApplication.java:189-191`), so `(Inherits asif Tk).tk[\ZZ32\](1, 2, 3)` runs, where on `9dd37a250` it stopped, 'No matches for instantiation of overloaded method tk with [FortressLibrary.ZZ32]'. Test: `tests/AsIfDottedStaticArgsWalk.fss`.
7. **Four expected failures that fix 2 turns red** (`ce21edadb`), each 'Missing type T' on the old code: the team's `XXXgenericMethod1.fss`, `XXXgenericMethod2.fss`, `XXXgenericMethod3.fss` (a trait's generic dotted methods beside an abstract plain one) promoted to `GenericMethodBesideAbstract1.fss`, `2` and `3` (`genericMethod1.fss` is another test's name), and `XXXGenericFunctionalMethodBesidePlainWalk.fss` (R-723) promoted to `GenericFunctionalMethodBesidePlainWalk.fss`. Only the component lines change.
8. **The specification** (`99cb77a8d`): the clauses of R-760, R-744 and R-1126 out of Appendix I and the revision note of `basic/inference.tex` (section 7).

## 2. The failing runs and the passing runs

Each failing run: `explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/h1 <test>` on the base's code (tree dc5a8bd2c, nothing built), after an echoed `Expected failure:` line:

- R-1109: "Expected failure: the harness reports OverrideKeepsOtherOverloadsWalk red (FAILURES!!!), its run stopping at f(B, "s") with 'Unification error: ... got arg "s" of type String' ..."

      Unification error: Closure/Constructor for f param 1 (other:Number) got arg "s" of type String
      FAILURES!!!
      Tests run: 1,  Failures: 1,  Errors: 0

- R-1126: "Expected failure: the harness reports AsIfGenericMethodOverloadsWalk red (FAILURES!!!), its run stopping at (Inherits asif Tk).tk(1, 2) with 'Missing type U'"

      tmp/h1/tests/AsIfGenericMethodOverloadsWalk.fss:6:26:
      Missing type U
      Tests run: 1,  Failures: 1,  Errors: 0

- R-1146: "Expected failure: the harness reports ImportedCoverMeetRuleWalk red (FAILURES!!!), walk refusing the unit at load: 'first parameters t:[T] and s:[S] are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present'"

      first parameters t:[T] and s:[S] are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present
      FAILURES!!!
      Tests run: 1,  Failures: 1,  Errors: 0

- R-1147 (with its `.test`): "Expected failure: the harness reports ImportsDuplicateSignatureWalk red (FAILURES!!!): walk loads the program, with no load exception, and prints 'body of ImportsDuplicateSignatureZ' (or A's body)"

      body of ImportsDuplicateSignatureZ
       Missing expected refusal at load
      Tests run: 1,  Failures: 1,  Errors: 0

- R-1267 (with its `.test`): "Expected failure: the harness reports XXXOnDemandImportsMeetWalk green (OK (1 test)) as an expected failure: walk loads the program and prints 'body of OnDemandImportsMeetWalkZ', missing the Meet Rule's refusal"

      body of OnDemandImportsMeetWalkA
       Saw expected failure: loaded and ran, not refused at load
      OK (1 test)

  Its deliberate red run, the first XXX test the rung adds, with an own pair `q(x: S)` and `q(x: T)` added for one run and then restored (`cmp` against the saved copy: restored):

      first parameters x:[T] and x:[S] are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present
      ... AssertionFailedError: Refused at load as its keys name, in an XXX test.
      FAILURES!!!

- R-744: "Expected failure: the harness reports DottedStaticArgsPlainBesideGenericWalk red (FAILURES!!!), its run stopping at Ob.m[\ZZ32\](n) with an InterpreterBug 'Don't actually resolve overloading of generic methods yet.'"

      com.sun.fortress.exceptions.InterpreterBug: ... DottedStaticArgsPlainBesideGenericWalk.fss:15:12-25:
      Don't actually resolve overloading of generic methods yet.
      Tests run: 1,  Failures: 1,  Errors: 0

- R-760, whose test the brief has run after R-1126's fix: on the old code, `old-fortress.sh /home/user/fortress-base38b <tree>/tmp/old-caches tests/DispatchGenericMethodBesidePlain.fss` from `ProjectFortress`, after "Expected failure: on the old code, walk refuses DispatchGenericMethodBesidePlain at load, 'Missing type T', exit 1": rc=1, first with the object form only ('Missing type T' at 11:38), then with the trait form added ('** bug! This should have been an environment with a Top Level' at 18:42-46).
- The four promoted XXX tests, on the old code by the same tool: each 'Missing type T' (`XXXgenericMethod1.fss:21:15`, `XXXgenericMethod2.fss:22:15`, `XXXgenericMethod3.fss:20:15`, `XXXGenericFunctionalMethodBesidePlainWalk.fss:10:32`).

The last run of the rung's tests after its last change of code (the withdrawal, built, before `ad7490902` was committed), the same harness, 18 files with the `.test` files and the seven suite programs of section 6:

    # harness-one 2026-12-07T19:19:14Z; tree 9dd37a250; ... cache empty
    body of ImportsDuplicateSignatureZ
     Saw expected failure: loaded and ran, not refused at load
    OK (18 tests)

The first skeptic's fix (`eaa3114b7`) was the last change of code when the relaunch's worker reported; the second skeptic's fix (`35b3eb4fc`) came after it (below). On `eaa3114b7`'s code, quoted from `SKEPTIC.md`: the harness on the rung's dotted and assumed-receiver tests, `OK (8 tests)`; `ant testSystem` (section 6), no failure, with `OverrideKeepsOtherOverloadsWalk.fss` in its form before `8cab3b87e`; and that test as `8cab3b87e` extended it, run alone through the harness after an echoed "Expected: on the head with the skeptic's fix built, the harness reports OverrideKeepsOtherOverloadsWalk OK (1 test)":

    # harness-one 2026-12-07T21:03:49Z; tree b2e0d77bf; nproc=4; load 1.16 4.94 5.07; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=4; cache filled
    . interpret tmp/rung-walk-overrides-imports/skeptic/h/tests/OverrideKeepsOtherOverloadsWalk
     OK (time = 3899ms)
    OK (1 test)

The last change of code is the second skeptic's fix (`35b3eb4fc`, `SKEPTIC.md`, "The second launch"): an override with static parameters of its own overrides the inherited declarations inside its declared domain. On its code `OverrideKeepsOtherOverloadsWalk`, with three assertions added, passes beside `XXXTraitGenericOverrideWalk`'s expected failure, `OK (2 tests)`.

## 3. Where the fix belongs, and the precedent

`explorations/coordinator/map/modules-and-phases.md` puts walk's overload sets and object construction under `interpreter/evaluator/values/`. Each fix stays in the member its row names: `Constructor.finishInitializing`/`accumulateEnvMethods`, `GenericMethod.finishInitializing`, `DottedMethodApplication.genericOverloadsAt`, and for the imports the rewrite node's builder `BuildTopLevelEnvironments.for_RewriteFnOverloadDecl` with one flag of `OverloadedFunction`. Precedents followed: for R-1109, `providedByTrait`'s per-declaration `overriddenBy` (`Constructor.java:618`), the one other site in the file that leaves out an overridden declaration; for R-1126 and R-760, the instance factory's binding of the static parameters (`GenericMethod.java:75`), the one site of `GenericMethod` that binds them, and the team's TODO at the edited lines; for R-744, the top-level factory (`OverloadedFunction.java:3182-3220`), which keeps only `GenericFunctionOrMethod` overloads whose static parameters are `compatible`; for R-1146, the combined set's existing check of the unit's own `Overload`s, which come in with `guaranteedOK` false through `addOverloads`.

## 4. Programs run old against new

- R-760's trait form, `tmp` probe `TraitGenericBesidePlain.fss` (a trait `Describes` with `genericFirst[\T extends Shape\](x: T)` beside `genericFirst(x: Circle)`, an object extending it, dotted and `asif` calls), `timeout -k 5 120 bin/fortress`: old code, 'InterpreterBug ... ** bug! This should have been an environment with a Top Level' at 7:42-46; new code (final form), 'circle', 'generic', 'circle', 'generic'.
- R-744's own form, `RtGenKWh.fss` (`MethodStaticArgOverloadedReceiver.fss`'s declarations with `println(kind(Sm[\ZZ32\].distribute[\Lifted[\ZZ32\]\](Mx[\ZZ32\])))`), run once on the new code: `NoPair[Lifted[ZZ32]]`, rc=0: the generic `distribute[\K\]` at `K = Lifted[ZZ32]`; on the base it stops, 'Don't actually resolve overloading of generic methods yet.' (R-744's claim, `explorations/perf-probes/generic-distribute/REPORT.md`, section 8).
- The tie-rule probe `CovSplitA.fss` (copied under tmp): old code, 'first parameters t:[T] and s:[S] are unrelated ...'; new code, 'PASS: the body at V ran'. Its variant with an import `choose(w: W)` that covers no meet is still refused on the new code, 'first parameters t:[T] and s:[S] are unrelated ...'.
- `OnDemandImportsMeetWalk.fss` with its apis copied into one folder, old code: 'body of OnDemandImportsMeetWalkA', rc=0.

## 5. The checker, typecheck

The change is walk's only. Each plain test the rung adds or promotes, `FORTRESS_LIBRARY=one ../bin/fortress typecheck tests/<T>.fss` from `ProjectFortress` with the rung's build: OverrideKeepsOtherOverloadsWalk, AsIfGenericMethodOverloadsWalk, DispatchGenericMethodBesidePlain, ImportedCoverMeetRuleWalk, DottedStaticArgsPlainBesideGenericWalk, GenericMethodBesideAbstract1, 2 and 3, GenericFunctionalMethodBesidePlainWalk: each rc=0 and no message. No refusal to read against the specification.

## 6. Walk's suite

`ant testSystem`, once per code state:

- On `9dd37a250`'s code (R-1147's check in place): BUILD FAILED, 11 failures of 940 tests (232+236+236+236). Seven programs stopped at load by R-1147's check: `QuickCheckTest`, `ReflectiveQuickCheckTest`, `ReflectiveNumberTypes`, `AnyGenPerturbOtherType`, `GenZZPerturbWalk` at `Library/QuickCheck.fss:478`, 'Overloading of singleton[\E\](e:E):List.List[\E\] ... and singleton[\E\](x:E):Set.Set[\E\] ... fails because their parameter lists have the same types' (NEW-V-1); `parametricListCompr` and `explicitStaticArgsToAggregates` at their `{B}`, 'Overloading of {_}[\E extends StandardTotalOrder[\E\]\](es:E...):Set.Set[\E\] ... and {_}[\Key,Val\]():Map.Map[\Key,Val\] ... fails because of ambiguity in overlapping rest' (NEW-V-2). Four XXX tests reported 'Missing expected failure', fix 2's effect: `XXXgenericMethod1`, `2`, `3` and `XXXGenericFunctionalMethodBesidePlainWalk` (promoted, item 7).
- On the final code (`ad7490902`'s code; HEAD `ce21edadb` at the start, whose later commits change no code), `ant testSystem`:

      [junit] Tests run: 241, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 349.643 sec
      BUILD FAILED
      .../build.xml:1535: Tests expected to pass are failing!

  940 tests (233+234+241+232), one failure: `XXXAtomicNestedReadsKeptWalk`, 'Expected failure or exception, saw none', the race of R-1004, whose expected failure depends on it; the test reads atomic blocks and no overload set of this rung. Every other program kept its verdict.
- On the final code, after the skeptic's fix (`eaa3114b7`'s code, which the head keeps), the skeptic's `ant testSystem`, quoted from `SKEPTIC.md`:

      [junit] Tests run: 230, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 243.93 sec
      [junit] Tests run: 242, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 269.65 sec
      BUILD SUCCESSFUL

  944 tests (230+239+242+233), the 940 above and the skeptic's four, no failure; R-1004's race did not show. The second launch ran no suite, the code state being the same.
- On the second skeptic's fix (`35b3eb4fc`'s code), the second skeptic's `ant testSystem`, quoted from `SKEPTIC.md`: 945 tests (229+240+241+235), the 944 above and `XXXTraitGenericOverrideWalk`, no failure, `BUILD SUCCESSFUL`.

## 7. The specification

`grep -rn '~1109\|~1126\|~760\b\|~1146\|~1147\|~1267\|~744\b' Specification --include=*.tex` on the base printed `Specification/appendices/changes.tex:2424`, `:2429`, `:2433` and `Specification/basic/inference.tex:341`, `:348`; `~723\b` prints nothing. Sentences that the change made false, edited in `99cb77a8d`:

- `Specification/appendices/changes.tex:2423-2433`, before: "It still stops at load on an object or trait that declares a generic dotted method beside a plain one of the same name (row~760); it stops on an object that extends a generic trait whose dotted method has a static parameter of its own bounded by the trait's, at load or at a generic object's first instance (row~762); and a dotted call that writes static arguments to a method name that its receiver overloads by a plain and a generic method still stops (row~744). A call on a receiver assumed at a trait, of a name that the trait overloads by two generic dotted methods, stops, since it reads their parameter types without their static parameters (row~1126)." After (`:2423-2425`): "It still stops on an object that extends a generic trait whose dotted method has a static parameter of its own bounded by the trait's, at load or at a generic object's first instance (row~762)."
- `Specification/basic/inference.tex:340-348`, before: "It stops at load on an object or trait that declares a generic dotted method beside a plain one of the same name (row~760 of the revival's gap ledger), and it stops on an object that extends a generic trait whose dotted method has a static parameter of its own bounded by the trait's, at load or at a generic object's first instance (row~762). A call on a receiver assumed at a trait, of a name that the trait overloads by two generic dotted methods, stops, since it reads their parameter types without their static parameters (row~1126)." After (`:340-342`): "It stops on an object that extends a generic trait whose dotted method has a static parameter of its own bounded by the trait's, at load or at a generic object's first instance (row~762)."

No sentence of the specification names R-1109, R-1146 or R-723, and none states walk's behaviour on them (grep for 'Missing type', 'beside a plain one of the same name', 'static parameter of its own beside'). The specification was not built (the gather builds it once).

## 8. Points to report

- Each row's fix by file and member: R-1109 `Constructor.finishInitializing` and `accumulateEnvMethods` (`47238563d`); R-1126 and R-760 `GenericMethod.finishInitializing` (`cf02f87f6`); R-1146 `BuildTopLevelEnvironments.for_RewriteFnOverloadDecl` pass 2 and `OverloadedFunction.checkedWithImports` with its check in `finishInitializingSecondPart` (`91069defd`); R-744 `DottedMethodApplication.genericOverloadsAt` and `typeApply` (`9dd37a250`).
- Expected failures promoted, old name to new: `XXXOverrideKeepsOtherOverloadsWalk` to `OverrideKeepsOtherOverloadsWalk`; `XXXAsIfGenericMethodOverloadsWalk` to `AsIfGenericMethodOverloadsWalk`; `XXXDispatchGenericMethodBesidePlain` to `DispatchGenericMethodBesidePlain`; `XXXgenericMethod1`, `2`, `3` to `GenericMethodBesideAbstract1`, `2`, `3`; `XXXGenericFunctionalMethodBesidePlainWalk` to `GenericFunctionalMethodBesidePlainWalk`. Tests written plain and turned into expected failures: `ImportsDuplicateSignatureWalk` to `XXXImportsDuplicateSignatureWalk`, `OnDemandImportsMeetWalk` (promoted in `99e56576a`) back to `XXXOnDemandImportsMeetWalk`.
- A row not small: R-1147, and R-1267 with it (item 4 of section 1; whole new lines in record.md). R-1146 in part: its fix reaches only a unit that refers to the name (the skeptic's finding; whole new line in record.md).
- Lines of a test that changed: each promoted test's `component` line, `XXXName` to `Name`. `DispatchGenericMethodBesidePlain.fss`'s comment line, before "A generic dotted method beside a plain one of one name is chosen by their declared domains, in either order of writing; walk refuses the object at load (ledger R-760).", after "A generic dotted method beside a plain one of one name, declared by an object or by a trait that it extends, is chosen by their declared domains, in either order of writing."; added a trait `Describes`, an object `Inheritor` and two assertions, `Inheritor.genericFirst(Circle)` is "circle" and `Inheritor.genericFirst(Square)` is "generic"; its four assertions keep their values. The team's inline comments of `GenericMethodBesideAbstract1`-`3`, '(* Cannot combine generic method ... *)', were left as written.
- Walk's suite on the final code: `XXXAtomicNestedReadsKeptWalk`, R-1004's race (section 6).
- Sentences of the specification made false: section 7.
- Open rows that cite an edited file, beyond the section's, each staying because fork X3 has a rung fix no row beyond its section's and each is its own mechanism, untouched by the edit (no XXX test of theirs turned red): `Constructor.java`: R-774, R-665, R-693, R-728, R-762, R-870, R-1214, R-430, R-444, R-735, and R-1268, R-1269, R-1270, R-1272, which run 1's review gives one walk rung after the three runs; `OverloadedFunction.java`: R-395, R-416, R-97, R-384, R-539, R-589, R-697, R-779, R-785, R-787, R-788, R-806, R-893, R-999, R-1044, R-1187, R-1221, R-1270, R-1271, R-615, R-713, R-786, R-1257, R-1016, R-458, R-611; `GenericMethod.java` and `DottedMethodApplication.java`: none besides the rung's and R-723; `BuildTopLevelEnvironments.java`: none.
- A row closed beyond the section's: R-723, by fix 2, its XXX test turned red and promoted (`ce21edadb`).
- The files edited (STAGE_BLIND), section 9; beyond those the section names: the team's tests `XXXgenericMethod1`-`3` and R-723's test, renamed because fix 2 turned them red.
- Reserved points reached: programs of walk's suite that change verdict besides the rung's own tests, the four promoted XXX tests; values walk prints that change: the R-744 call and R-760's calls now print where walk stopped.
- The skeptic's fix and corrections, part of the rung's head (`SKEPTIC.md`, "Findings and what I did"): the fix of `DottedMethodApplication.genericOverloadsAt` (`eaa3114b7`), its test `tests/AsIfDottedStaticArgsWalk.fss` failing on `0e5652d1b`'s code ('No matches for instantiation of overloaded method tk with [FortressLibrary.ZZ32]', `FAILURES!!!`) and passing after (`OK (8 tests)`); the tests `XXXImportedCoverExportedWalk` (R-1146's rest), `XXXGenericMethodBesidePlainAtTraitWalk` (NEW-V-3) and `FunctionalMethodStaticArgsWalk` (NEW-V-4) (`b2e0d77bf`); `OverrideKeepsOtherOverloadsWalk.fss` (`8cab3b87e`), its comment line before "... so the object still provides its trait's declarations of the name over String, and the calls with a String run them (traits.tex, section "Method Declarations")." and after "... so the object still provides its traits' other declarations of the name, plain or generic, and the calls that only they fit run them (traits.tex, section "Method Declarations").", its four assertions kept, two added (`C.h(n)` is "C", `C.h(Circle)` is "G1 generic"); `Specification/basic/inference.tex:342`, "(row~762)" to "(row~762 of the revival's gap ledger)", the words that the removed row 760 carried (`05a27725b`).
- `explorations/compile-ladder/gate/suite-compiled.tsv` lists `tests/XXXDispatchGenericMethodBesidePlain.fss`, `XXXOverrideKeepsOtherOverloadsWalk.fss` (prelude) and `XXXgenericMethod1`-`3` (one), whose files are renamed; the change is not on the compiled path, so the list is left to the gate, which drops a gone file and adds a changed one that passes.

## 9. The stages

None, as the section gives (STAGE_BLIND). The files the rung edits: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildTopLevelEnvironments.java` and `.../interpreter/evaluator/values/{Constructor,DottedMethodApplication,GenericMethod,OverloadedFunction}.java`; `ProjectFortress/tests/` (the tests of section 8); `ProjectFortress/test_library/ImportedCoverMeetRuleTraits`, `ImportedCoverMeetRuleChoose`, `ImportedCoverExportedChoose` (the skeptic's), `ImportsDuplicateSignatureA`, `ImportsDuplicateSignatureZ`, `OnDemandImportsMeetWalkA`, `OnDemandImportsMeetWalkZ` (`.fsi` and `.fss`), apis that only the rung's walk tests import; `Specification/appendices/changes.tex`, `Specification/basic/inference.tex`. No library file, no checker or code generator file, no line of microGPT. No team demo and no microGPT check was run, as the brief gives.

## 10. Decisions

1. R-1109: leave out per declaration each declaration of the immediate supertraits that the object's override overrides, read by `overriddenBy`, through `notInherited`. Ways not taken: keeping the name filter and adding back the declarations it should keep (two readers of one rule); matching by signature equality, which misses an override's strictly narrower declarations. With it, an inherited generic method of the name stays gathered unless its readable declared domain lies below the override's, where the team's walk hid it by name (a deviation, in the provenance lines); no test exercises that case.
2. R-1126 and R-760: read the generic method's types with its own static parameters as symbolic types, in `getTypeEnv()`, fork V1's way, which also fixes R-760's trait form. Ways not taken: making `asMethodOverloads` build symbolic instances as `Constructor` does, which fixes R-1126 only; extending `getEnv()`, the first form, which left the trait form stopping (section 4).
3. R-1146: defer the unit's own set's pair check to the set that joins its imports, which already checks the own pairs with every declaration as a cover. Way not taken: handing the own set the imported declarations as extra covers for its own check, a second list through the Meet Rule's readers for the same answer.
4. R-1147: withdraw the check and report the row not small (fork X3). Ways not taken: keeping the check and repairing `Library/QuickCheck.fss` and the two team tests, outside the rung's files ("Not: ... the library"); checking only pairs without static parameters, a line that no rule draws, leaving generic duplicates to run by no rule; keeping the check with seven programs of walk's suite red.
5. R-1267: with R-1147's check withdrawn, its test stays `XXX` and the row open, its reproducer the test, as the section gives where walk does not refuse.
6. R-744: leave out an overload that is no generic method's instance, as the top-level factory does and F-433 states. Ways not taken: running the plain overload, as the compiled run time does (R-1257); keeping the stop. F-433's reading is the coordinator's and not decided by the curator (forCurator).
7. The four XXX tests that fix 2 turned red are promoted rather than left red; `genericMethod1.fss` being taken, the team's three take the topic name `GenericMethodBesideAbstract1`-`3`.
8. R-760's trait form, in its row's notes and fixed by the same edit, joins its promoted test rather than a test of its own (one test per case of a kind).
9. The specification loses only the false clauses; no sentence is added for the fixes, as the section asks.
10. `suite-compiled.tsv` is left to the gate (section 8).
11. The second launch took over the pushed head `47861caa0` and verified it by reading, running nothing again. Ways not taken: rebuilding the seeded tree and running the rung's tests and `ant testSystem` again, which would repeat results that the record quotes for the same code state (`eaa3114b7`'s; the skill's rule to reuse a result and run it again only after the code changes); redoing the rows from the base, which the brief rules out ("its commits yours to verify, not to redo"). Its edits are this report's alone; record.md, which the skeptic already brought up to its fix, stays as it is.

## 11. Defects and their homes

- R-1109, R-1126, R-760, R-744: home 1, repaired, each by its plain test.
- R-1146: home 1 for a unit that refers to the name (`ImportedCoverMeetRuleWalk`); home 2 for a unit that does not, which walk still refuses (`XXXImportedCoverExportedWalk`, the skeptic's; its row rewritten in record.md).
- R-723: home 1, repaired by fix 2, `GenericFunctionalMethodBesidePlainWalk`.
- R-1147: home 2, deferred, the rule settles it (No Duplicates Rule, P-181): `XXXImportsDuplicateSignatureWalk`; its row rewritten.
- R-1267: home 2, the Meet Rule settles it: `XXXOnDemandImportsMeetWalk`; its row rewritten.
- NEW-V-1, `Library/QuickCheck.fss`'s overload set holding `List`'s and `Set`'s `singleton[\E\](e: E)`: home 3, a row only, since no program observes it while walk compares no import that declares a name once; its notes give the command and output.
- NEW-V-2, `Set`'s and `Map`'s `{_}` together in a unit that imports both on demand: home 3, a row only, for the same reason.
- NEW-V-3, the skeptic's, walk's refusal of a generic dotted method `g[\U\](x: U)` beside a plain one at a trait type inside its declared domain: home 2, the rule settles it (P-45; the checker accepts the pair), `XXXGenericMethodBesidePlainAtTraitWalk`; its site is the declared-domain readers of run 1's rung W, outside the rung's members (fork X3).
- NEW-V-4, the skeptic's, a functional method's call that writes static arguments running the plain functional method: home 3, since F-433's reading is undecided, `FunctionalMethodStaticArgsWalk` pins today's answer, 'plain', and the row.
- The second skeptic's: an object's override with static parameters of its own overrode nothing on `47238563d`'s code: home 1, repaired by `35b3eb4fc`, `OverrideKeepsOtherOverloadsWalk`; NEW-V-5, its trait form under a bound that names a type: home 2, the rule settles it (`traits.tex`, "Method Declarations", on the declared domain, P-45), `XXXTraitGenericOverrideWalk`.

## 12. For FACTS

**Walk checks a unit's own overloads of a name that it also imports and refers to in one set with the imported declarations, but compares an import that declares the name once with none of them.** The set built for a name that a unit declares, imports and refers to (`BuildTopLevelEnvironments.for_RewriteFnOverloadDecl`) checks the unit's own pairs with every declaration of the set as a cover (`tests/ImportedCoverMeetRuleWalk.fss`), and an imported overloaded name's declarations against the others; an import that declares the name once comes in as checked already (`BuildTopLevelEnvironments.java:179`), so two such imports of one signature, or at two types with nothing at their meet, load and run one body (R-1147, R-1267). The choice a later worker gets wrong: making that import checked refuses `Library/QuickCheck.fss` and two team tests (NEW-V-1, NEW-V-2) until they are repaired. Evidence: `ant testSystem` on `9dd37a250`'s code, section 6.

## 13. Commands worked out

- The old code cannot run a walk test whose apis are new in `test_library/`: `old-fortress.sh` searches the base build's `test_library`, 'Could not find an implementation for API OnDemandImportsMeetWalkA'. Copy the program and its apis into one folder under `tmp/` and run from there: `cd tmp/<dir> && old-fortress.sh <base-build> <tree>/tmp/old-caches P.fss`.

## 14. Rules for the skills

- The rule above, for `worktrees.md`, "Running the old code".

## 15. Questions for the curator

- R-744's fix follows F-433's reading, the checker's rule read as the language's by P-26, which the curator has not decided (`explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, section 2). Way back: the plain overload at such a call, as the compiled run time does; the stop is not a way. The same reading decides NEW-V-4, a call of a functional method that writes static arguments, which walk still runs at the plain method (`tests/FunctionalMethodStaticArgsWalk.fss`).
- R-1147 and R-1267 wait for a repair of the library that the rung may not make: `Library/QuickCheck.fss:8-9` imports `List` and `Set` on demand, whose `singleton[\E\](e: E)` (`Library/List.fss:497`, `Library/Set.fss:71`) are duplicates in its set (NEW-V-1; QuickCheck's call at `:478` names `Map`'s), and `Library/Set.fss:106` and `Library/Map.fss:189` declare `opr {}` both taking no element (NEW-V-2). The rows give a workaround, `except` on one import each; which rung repairs them, and which of the two `{}` a unit that imports both keeps, is not decided on record.
