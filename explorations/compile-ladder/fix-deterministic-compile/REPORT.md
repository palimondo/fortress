<!-- The determinism fix: where an order taken from identity hashes reached the compiled path's class files (R-1484), the cause, the sites of the pattern, the fix on branch fix-deterministic-compile, and the comparisons before and after. -->
# The compiled path's output and the identity hashes: R-1484's cause and fix (2026-12-16)

Brief: the worker brief of 2026-12-16 (find whether R-1484 is isolated, find its cause, fix it in a worktree, no new test, do not land), as amended by the coordinator's message during the work: no whole-library double compiles; find the cause by reading the dispatch path; verify on the small case; search for the pattern; keep it fast. Worktree `/home/user/fortress-det`, branch `fix-deterministic-compile`, base `3bd0dea8a6` (its code is that of the base build `/home/user/fortress-base42`, `6bd65e9026`: `git diff --stat 6bd65e9026 3bd0dea8a6 -- ProjectFortress Library build.xml bin` prints nothing). The predecessor's worktree was clean at `924b7e5984`; I fast-forwarded its branch to `main` and removed its scratch. A VM restart at 01:05 UTC stopped the work once; the worktree and its scratch survived, and nothing was lost.

## 1. Summary

- **Cause (R-1484):** `OverloadSet.split` keys each subset's dispatch method by its principal member's JVM signature, and where two members share a signature, the subset of the member met last replaces the other. The members came in the identity-hash order of the set that held them. In the four `RangeInternals` classes, FullRange's `narrowToRange(Range[\(ZZ32,ZZ32)\]): FullRange` and FullRange2D's (more specific by self alone) share the signature `narrowToRange(Range)FullRange`: the first's subset has 4 members (the 21-`instanceof` form), the second's 2 (the 19 form).
- **Fix:** commit `110942a17c` on `fix-deterministic-compile` in `/home/user/fortress-det`, not pushed, two files of the code generator: the split makes its subsets in the dispatch order, so the less specific member's subset (which holds the other's) keys the method; an overload set holds its members in one order; and three more sites of the same pattern, each shown varying by a probe, take an order from the program.
- **Isolated?** No. Beside R-1484's four classes, a run showed three more code-generator sites (fixed) and one checker site (not fixed, section 5), and a component's task classes are named by a counter that runs across every component that one JVM compiles (not an identity hash; section 5).
- **After the fix:** RangeInternals, FortressLibrary, CompilerBuiltin, three probes and a sample of 68 compiler tests compile to the same class files under the default identity hashes, `-XX:hashCode=0` and `-XX:hashCode=3`. The one exception is the checker site's program, `XXXOverloadedFnValueCaptured`. Every class the fix changed equals a class that the base code writes under some identity-hash sequence, so no program can behave in a way that it could not before.

## 2. The classes that differ (step 1)

Each compile ran in a JVM of its own, cold for the component compiled: a copy of the tree's caches with the component's own jar and analysed entries removed (`comp.sh`, Commands), so the other components' jars were the stored ones. Hash modes: the default, `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`, and `-XX:hashCode=3`. Comparison by jar entry (`jarcmp.py` of `reviews/compiler-architecture-review-2026-12-14.md`, appendix).

| compiled, base code | classes | differ between hash modes |
|---|---|---|
| `Library/RangeInternals.fss`, one library | 271 | `CompactFullRange2D`, `StridedFullRange2D`, `StridedFullRange3D` (and `CompactFullRange3D` in the frames probe's runs, `perf-probes/frames-probe/REPORT.md`, section 7) |
| `LibraryBuiltin/CompilerBuiltin.fss`, prelude | 241 | none (default against `hashCode=3`) |
| 68 files of `compiler_tests/` (every 25th `.fss`, and those of overrides, bridges and narrowing): 53 jars | 1,109 | `XXXOverloadedFnValueCaptured` and its `$\=fn@12\!9-15\!4` (default against `hashCode=3`) |
| probe `MixedSelf` (section 4, site 2) | 8 | `MixedSelf$V$DefaultTraitMethods` |
| probe `OrphanTwo` (site 3) | 14 | `OrphanTwo` (the component class) |
| probe `TwoOverrides` (site 4) | 19 | `TwoOverrides$O` |

```
$ python3 -I jarcmp.py def h3        # RangeInternals, base code, default against -XX:hashCode=3
DIFFER RangeInternals.jar: 291 entries (271 classes), 3 differ, 0 in one only
   differs: RangeInternals$CompactFullRange2D.class
   differs: RangeInternals$StridedFullRange2D.class
   differs: RangeInternals$StridedFullRange3D.class
```

The `instanceof` count of the four classes (`javap -c -p`), base code: default `21 19 19 21`, `hashCode=0` `21 19 21 21`, `hashCode=3` `19 19 21 19`, the base build's stored jar `19 19 19 21` (order: CompactFullRange2D, CompactFullRange3D, StridedFullRange2D, StridedFullRange3D). Not run, at the coordinator's word: the whole one library and a sample of `one_library_tests` compiled twice cold. F-354's earlier measurement covers the one library's fourteen components across two hash modes (only these four classes differed).

FortressLibrary's own across-mode comparison was run on the fixed code only (below); on the base code F-354's measurement stands.

## 3. The cause (step 2)

At `main` `3bd0dea8a6`:

- A `Functional` (`compiler/index/`) defines no `hashCode`, so it hashes by identity; `TaggedFunctionName.hashCode` adds it (`compiler/OverloadSet.java:142`). An overload set's members reach it in hash sets: `MultiMap`'s values (`useful/MultiMap.java:145`, `:148`), `perhapsOverloaded` (`compiler/codegen/CodeGen.java:1997`, `:2214`), `Useful.applyToAll` (`useful/Useful.java:305-312`), and the set is stored as given (`OverloadSet.java:335`).
- `split` builds its items from that set (`OverloadSet.java:436`) and, in that order, for each member f with members more specific than it, makes the subset of f and the members at or below it and puts it in `overloadSubsets` under `compute_overload_name(f)` (`:491-493`), which is the name and f's JVM signature (`:562`). Two members of one signature: the later put wins.
- In `CompactFullRange2D` (which extends `CompactFullRange[\(ZZ32,ZZ32)\]` and `FullRange2D`), the class's dispatch set for `narrowToRange` holds FullRange's two declarations at the instance and FullRange2D's two, among others (`Library/FortressLibrary.fsi:2441-2442`, `Library/RangeInternals.fss:1230`, `:1243`). FullRange2D's `narrowToRange(Range[\(ZZ32,ZZ32)\])` and FullRange's at the instance have one JVM signature, and the first is more specific than the second by its self type alone. The subset of the second holds 4 members (both OpenRange declarations, both Range ones); that of the first holds 2.

An instrumented copy of `OverloadSet` (scratch, never in the tree) printed each replaced key. On RangeInternals, under the default hashes, the key `narrowToRange(…Range⟦Tuple⟦FZZ32,FZZ32⟧⟧)…FullRange⟦…⟧` "held 4 members (principal RangeInternals..FullRange[\(ZZ32, ZZ32)\].narrowToRange(…)), replaced by 2"; the same key went the other way in other classes and under `hashCode=3`. The same collision occurs for `=` between `StandardPartialOrder[\Range[\…\]\]`'s and `Range[\…\]`'s functional methods (3 members against 2), which wrote no different bytes in these runs (the class's own method of that name and descriptor shadows the bridge, `CodeGenClassWriter.visitEnd`).

The two forms call the same bodies, so no program can tell them apart here (frames probe, section 7; read in `javap`). In general, though, the smaller subset leaves out members at or below the less specific declaration, which a call at that signature can reach.

## 4. Every site of the pattern, and what was done

I searched `compiler/codegen/`, `compiler/OverloadSet.java`, `compiler/NamingCzar.java`, `compiler/phases/CodeGenerationPhase.java`, `compiler/OverloadRewriter*.java` and the `STypesUtil` method gatherers that the code generator calls. The pattern: a loop over a set or relation of `Functional`s, of tuples holding them, or of `TaggedFunctionName`s, whose order, or whose first or last element, reaches emitted bytes. Each site's history was read (`git log -L`): the keying loop of `split` is the team's (2012); the revival changed only its sort (`cf04c3bed4`, `ARM_ORDER`, R-996). The arm order inside a dispatch method (`TopSort.prioritized` with `ARM_ORDER`) does not depend on the input's order and is untouched.

| # | site (at `3bd0dea8a6`) | reaches bytes | shown by | done (commit `110942a17c`) |
|---|---|---|---|---|
| 1 | `OverloadSet.split`, the subsets keyed in the set's order, last wins (`OverloadSet.java:442-498`) | dispatch methods' arms | R-1484, RangeInternals | Subsets made in `specificFirst` order after the topological sort (`OverloadSet.java:473-562` in the fix): where two members share a signature the less specific one's subset keys the method; where neither is below the other, `ARM_ORDER` decides. |
| 1a | the other loops over the same member set: the joins of `getRange` and `overloadedParamType`, `getExceptions` (a `HashSet<Type>` filled in the set's order), `memberWithSignature` (first match), the subsets' own sets | read in code; no run shows it | none | The set is held in `MEMBER_ORDER` (`OverloadSet.java:336`, `:352-370`): the declaration's file name without its folder, line, column, then its printed form, then the api. Reads no type as a `Type`, so it cannot stop at a member that `ARM_ORDER` would stop at (R-1086's `OptionUnwrapException`). |
| 2 | `TraitOrObjectFactory.make` takes `defs.iterator().next()` for the set's name and self position (`OverloadSet.java:2578`) | a trait's dispatch method `*?0(Any)` or `*?1(Any)` | probe `MixedSelf`: `opr *(self, s: ZZ32)` beside `opr *(s: ZZ32, self)` | The first member by `MEMBER_ORDER` (`OverloadSet.java:2631`). |
| 3 | orphaned functional methods: the inherited ones iterated in relation order, the first of a name and domain kept (`CodeGen.java:580`, `:601`, `:610`), and emitted in hash-set order (`CodeGen.java:6090`) | the order of the component class's methods | probe `OrphanTwo`: an object extending two `opr`-parameterized traits | `inWrittenOrder(toConsider)` (`CodeGen.java:583`); emitted by name, line, column, printed form (`CodeGen.java:6106-6121`). |
| 4 | `overriddenNotProvided` maps a declaration to its override, last wins, over a list in hash order (`CodeGen.java:1299`; read at `:2022`) | the forwarder from an inherited declaration to one of two own overrides | probe `TwoOverrides`: `m(x: B)` inherited, own `override m(x: A)` and `override m(x: Any)` | First by place, as `overrideBridges` already takes it; the sort shared as `hiddenByPlace` (`CodeGen.java:1302-1327`, `:1427`). |
| 5 | `dumpOverloadedMethodChaining`, `shadowing_func` and `narrowed_func` last wins over the type's own declarations (`CodeGen.java:2084-2177`) | only where two own declarations have one domain, which the checker refuses as duplicates | none; read in code | Left as is. |
| 6 | `STypeEnv.extractFunctionBindings`: an overloaded name's arrows put into a `java.util.HashSet` in the order of a set of `Functional`s (`scala_src/typechecker/staticenv/STypeEnv.scala:296`, `:322-325`; `scala_src/useful/Sets.scala:22-26`) | the intersection type of an overloaded function value, in descriptors and casts | `XXXOverloadedFnValueCaptured` (table of section 2) | Not fixed: the checker, outside this change's area. Section 5. |

Checked and not a site: `inWrittenOrder`, `byPlace`, `tabledInWrittenOrder` and `byPlaceHidden` sort already; `narrowingBridges`, `laterSupertraitBridges`, `tupleElementsMethods` and `laterSupertraitOverloadNames` read sorted lists; the `IdentityHashMap`s of `CodeGen` are read only by lookup; maps keyed by AST names or types order by the nodes' structural hashes (`nodes/AbstractNode.java:49-50`; `SpanInfo` hashes its class name only, so no path enters them); `STypesUtil.inheritedMethods`, `removeIdenticallyCoveredMethods`, `allMethodsNotReplaced` and `providedAndOverridden` decide membership against all candidates, whatever the order; `ExportChecker.uncoveredAbove` sorts by place; `OverloadRewriteVisitor` keeps its sets in `BATree`s; `ForeignJava` reads a class's methods with ASM in class-file order; the other `iterator().next()` calls of the code generator take sets of one element.

Cost to the compiler (the skeptic's first criterion), read in code, not timed: one sort of each overload set's members (a few members each, compared by file name, line and column, with `Functional.toString` only where two places tie) and an `IdentityHashMap` per split; the split makes the same `fLessSpecThanG` calls as before, and the topological sort is computed once, as before.

## 5. Findings beside the fix

- **The checker site (6).** `XXXOverloadedFnValueCaptured` (R-1421's program) compiles to two forms: the captured `f`'s type is `Intersection⟦Arrow⟦Any,ZZ32⟧,Arrow⟦ZZ32,ZZ32⟧⟧` or the reverse, in the component class's `checkcast` and the closure's constructor descriptor. Read in code, not traced by an instrument: the two arrows go into a `HashSet` whose order is the nodes' structural hashes, and where both fall in one bucket, the insertion order is that of `fnsSet.toList`, a set of `Functional`s. A fix that keeps every non-colliding order as it is: sort `fns` by place before the arrows are made (`STypeEnv.scala:296`). It is a change of the checker, which the skill verifies with the count stage and `ant testQuick`, so it is left to the coordinator.
- **Task classes named by a JVM-wide counter.** `NamingCzar.gensymTaskName` numbers task classes with a static counter (`compiler/NamingCzar.java:995-997`), so a component compiled after others in one JVM names its tasks after theirs. RangeInternals compiled alone against RangeInternals compiled by `OneLibraryComponents.test` in one JVM, both base code: `7 differ, 18 in one only` (the 18: `RangeInternals$task0⟦⟧` … against `$task6⟦⟧` …; the 7: CompactFullRange2D and six closures that name the tasks). Not an identity hash, and two compiles by one procedure agree; a byte comparison must compile both sides the same way. Not fixed.
- **Read in code, no run shows it:** `CodeGenerationPhase` keeps a foreign api's overload sets in a `BASet` ordered by `OverloadSet.compareTo`, the name alone (`compiler/phases/CodeGenerationPhase.java:86`, `compiler/OverloadSet.java:637-639`), so a foreign name overloaded at two numbers of parameters keeps one set.
- **Probe `OrphanTwo` dies on both codes:** an object extending two `opr`-parameterized traits, `Bar CROSS 4` for the second's method gives `AbstractMethodError: Receiver class OrphanTwo$Bar does not define or inherit … BY?0`, under both base draws and after the fix; walk refuses the program ('Failed to find any matching overload'). Found beside; the 21 ledger rows on `opr` parameters were not all read for it.

## 6. Before and after (step 3)

The fixed classes were first compiled from the edited sources into a scratch folder put first on the class path (compiler.md, "Testing an edit here"), then built for real (`ant compileAll`, `BUILD SUCCESSFUL`, 51 s), which gave the same RangeInternals classes.

| compiled | before, across modes | after, across modes | before against after (default) |
|---|---|---|---|
| RangeInternals alone (271) | 3 classes differ | `0 differ` (default, `hashCode=0`, `hashCode=3`) | 2 differ: `CompactFullRange3D`, `StridedFullRange2D`, now the 21 form like the other two |
| FortressLibrary alone (1,575) | not run | `0 differ` (default, `hashCode=3`) | `0 differ` |
| CompilerBuiltin alone (241) | `0 differ` | `0 differ` | `0 differ` |
| compiler_tests sample, 53 jars (1,109) | 1 jar differs (site 6) | the same jar only (site 6) | `jars differing 0` |
| probes MixedSelf, OrphanTwo, TwoOverrides | 1 class each | `0 differ` each (three modes) | each equal to one base draw |
| the one library by `OneLibraryComponents.test`, real build | — | — | RangeInternals against the base build's stored jar: only `CompactFullRange2D`, `CompactFullRange3D`, `StridedFullRange2D` differ; the four classes equal the scratch compile's |

```
$ python3 -I jarcmp.py fdef fh0 ; python3 -I jarcmp.py fdef fh3     # RangeInternals, fixed
TOTAL jars 1, entries 291, classes 271, jars differing 0
TOTAL jars 1, entries 291, classes 271, jars differing 0
$ python3 -I jarcmp.py fl/before fl/after                           # FortressLibrary, default hashes
TOTAL jars 1, entries 2539, classes 1575, jars differing 0
```

Every class that the fix changed equals, by SHA-256, a class that the base code wrote in one of these runs, except `CompactFullRange3D`'s 21 form, which the frames probe counted in the base build's default compiles (21 `instanceof`, section 7 of its report) and these runs did not draw. All four RangeInternals classes are now the 21 form: the 4-member subset, with its two redundant arms. Behaviour: `MixedSelf` prints `1`, `2` and `TwoOverrides` prints `1` on both base draws and after the fix; `OrphanTwo` dies the same way on all three (section 5).

## 7. Suites run

On the built tree (`110942a17c`'s code), after the library order:

- `ant testOnly -DtestPattern=OrderJUTest`: `ClosureTableOrderJUTest` (5), `DispatchInferenceOrderJUTest` (1), `DispatchOrderJUTest` (6), `ForwarderOrderJUTest` (4), `GenericFinderOrderJUTest` (1), `NarrowingBridgeOrderJUTest` (2), `PartialOrderJUTest` (4), each `Failures: 0, Errors: 0`; `BUILD SUCCESSFUL`.
- `ONE_JVM=1 …/merged-tests/junit.sh det ProjectFortress/compiler_tests` over 47 `.test` files of overrides, bridges, narrowing, functional methods at each self position, `XXXOpParam3`, `XXXOpParam4`, `XXXNoDuplicatesRuleSelfPositions*` and `XXXOverloadedFnValueCaptured`: `Tests run: 83, Failures: 1`. The failure was my list's: it named `XXXOverloadedFnValueCaptured.test` without the link test that compiles it ('Could not load XXXOverloadedFnValueCaptured'). With `OverloadedFnValueCapturedLink.test` beside it: `OK (2 tests)`.
- `FORTRESS_LIBRARY=one ONE_JVM=1 …/junit.sh onelib ProjectFortress/one_library_tests OneLibraryComponents.test`: `OK (14 tests)`; then the twelve range tests of `one_library_tests` (`OneLibraryRangeReduction`, the subscripts, `RunRangeAtMost`, `RunRangeEvery`, …): `OK (16 tests)`.

Not run: the tracks (the skill leaves them to the gate after an edit of the code generator); no new test, at the brief's word.

## Defects

- **R-1484**: fixed on the branch, not landed; its close follows the landing.
- **Three sites of the same kind, measured by probes, fixed on the branch:** site 2 (`MixedSelf`), site 3 (`OrphanTwo`), site 4 (`TwoOverrides`); no ledger row (draft below).
- **Site 6, the checker**, measured on `XXXOverloadedFnValueCaptured`; not fixed; no ledger row (draft below).
- **The task-class counter**, measured; not fixed; no ledger row (draft below).
- Read in code, no run shows it: site 1a (`OverloadSet.java`, the member-set loops other than `split`'s, now ordered); site 5 (`CodeGen.java:2084-2177`, left); `CodeGenerationPhase.java:86` (the foreign overload sets kept by name alone).
- `OrphanTwo`'s `AbstractMethodError` (section 5), on base and fixed code alike.

Draft rows (not added; the brief writes no record):

    | ? | two compiles of one program by one build can write an overloaded function value's intersection type with its arrows in either order, by the compile JVM's identity-hash sequence: `XXXOverloadedFnValueCaptured`'s captured `f` is `Intersection⟦Arrow⟦Any,ZZ32⟧,Arrow⟦ZZ32,ZZ32⟧⟧` or the reverse | NEGATIVE-VERIFIED | implementation gap (checker) | silent | none | the determinism fix | siblings: 1484, 1421. At 3bd0dea8a6, `compiler_tests/XXXOverloadedFnValueCaptured.fss` compiled under the default hashes and under -XX:hashCode=3 differs in the component class and `$\=fn@12\!9-15\!4` (checkcast and constructor descriptor). Read in code: `STypeEnv.extractFunctionBindings` puts the arrows into a HashSet in the order of a set of Functionals (`scala_src/typechecker/staticenv/STypeEnv.scala:296`, `:325`). |
    | ? | the code generator names a component's task classes by a counter over every component that the JVM compiles, so one component compiled alone and after others writes different task classes and closures | NEGATIVE-VERIFIED | implementation gap (codegen) | silent | none | the determinism fix | siblings: 1484. `NamingCzar.gensymTaskName` (`compiler/NamingCzar.java:995-997`). At 3bd0dea8a6, RangeInternals compiled alone against the same by `OneLibraryComponents.test`: 18 entries in one only (`$task0⟦⟧` … against `$task6⟦⟧` …) and 6 closures differ. |

## Sentences of the specification made false

None: the change touches the code generator's choice among equivalent outputs only.

## Decisions

- **Which subset keys a shared signature: the less specific member's.** Ways: (a) the dispatch order, as built: the subset that holds the other where one member is below the other, so a call at that signature dispatches over every member at or below either; (b) a place order, the smallest diff (it picked the 2-arm form for R-1484's classes); (c) the union of the two subsets, which would write a form no base compile writes. (a) keeps every output to one that the base code can write and takes the more complete dispatch; it keeps the two redundant arms. No decision of the curator covers it.
- **A member order beside it (site 1a).** Not needed for R-1484's classes, which (a) alone fixes; kept so that every loop over a set's members reads one order. A reviewer may drop it at the cost of the read-only sites of 1a. Its keys read no `Type`, so it cannot stop a compile that `ARM_ORDER` lets through.
- **Site 4 by place**, as `overrideBridges` already chose for the same list; either override behaves alike in the probe, since the wider one's method dispatches among the type's own.
- **Sites 5, 6 and the task counter left**, for the reasons in sections 4 and 5; site 6 is the checker's.
- **No whole-library double compiles**, at the coordinator's word; RangeInternals, FortressLibrary and CompilerBuiltin compiled alone instead.
- **The predecessor's worktree reused**, fast-forwarded to `main`, its scratch removed.

## Points to report

The brief's: the classes that differ (section 2); the cause at file:line (section 3); every site and what was done (section 4); the comparisons before and after (section 6); the suites run (section 7); the branch and commit: `fix-deterministic-compile` at `110942a17c` in `/home/user/fortress-det`, base `3bd0dea8a6`, not pushed; the FACTS hand-over (below).

## For FACTS

1. **The code generator keys a dispatch method shared by two members of one JVM signature by the less specific member's subset, and holds an overload set's members in one order** (on the branch, not landed).
   - Limits: the compiled path; the code generator and `OverloadSet`; sites 2, 3, 4 likewise. Not covered: the checker's site 6 and the task counter, so F-354's "same class files" still has two exceptions after landing: an overloaded function value's intersection where its arrows collide in a hash bucket, and task-class names when two compiles group components differently in a JVM.
   - The choice a later worker would get wrong: taking R-1484's 19-instanceof form as the fixed one (the fix writes the 21 form in all four classes, with two redundant arms); or comparing a component compiled alone with one compiled among others (task names differ).
   - Numbers: RangeInternals 271 classes, FortressLibrary 1,575, CompilerBuiltin 241, 53 sample jars (1,109 classes), equal across three hash modes after the fix, but for site 6's one jar.
   - Defects not fixed: site 6 and the task counter (draft rows above).
   - Evidence: runs at `3bd0dea8a6` and `110942a17c`, JDK 25, sections 2 and 6. The change names no library code and gives every program the same effect.
   - Detail: this report, sections 3, 4, 6.
2. **F-354's exception R-1484 is removed once `110942a17c` lands**; its statement "a loop over a set of Functionals … sort it before it writes bytes" extends to a key collision: a map from a signature to a subset, filled from such a set, keeps the last.

## Commands

- Compile one library component alone, cold for it, in a JVM of its own, against a copy of the tree's caches (`tmp/det/comp.sh LABEL one|prelude SRC [JVM flags]`, scratch): copy `default_repository/caches-one` (or `caches`) to a private folder, delete the component's jar and its `analyzed_cache/<Name>-*.tfs` (and `depends/`), then from `ProjectFortress/` run `java $(grep -v '^#' bin/fortress_jvm_flags) -Xmx4g -Xss64m -Dfortress.caches=$P [-Dfortress.library=one] -cp "[CLASSES:]$(bin/fortress_classpath | tail -1)" com.sun.fortress.Shell compile <SRC>` with `FORTRESS_CACHES=$P` (and `FORTRESS_LIBRARY=one`). RangeInternals takes about 70 s, FortressLibrary about 3 minutes, CompilerBuiltin about 60 s.
- Another identity-hash sequence for one compile: `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0` or `-XX:hashCode=3`; `hashCode=3` drew different forms than `0` here, so two modes beside the default catch more.

## Rules for the skills

- A byte comparison of compiled output must compile each component the same way on both sides: alone, or in the same group in one JVM, since task classes are numbered across the JVM (section 5).
- A probe of identity-hash order compiles under at least two non-default `-XX:hashCode` modes: one mode drew the same form as the default in some classes here.

## Questions for the curator

These are decisions not taken.

1. **Site 6 in the checker:** fix it (sort `fns` by place in `STypeEnv.extractFunctionBindings`, with the count stage and `testQuick`), or exclude `XXXOverloadedFnValueCaptured`-like programs from byte checks. Evidence: section 5.
2. **The task counter:** number task classes per component, or compile both sides of every byte comparison the same way. Evidence: section 5.
3. **A suite test for this fix** (the brief leaves it open): the probes `MixedSelf` and `TwoOverrides` are small and run on the prelude; R-1484's case needs the one library. Evidence: sections 4 and 6.

## Appendix: the probes

`MixedSelf.fss` (site 2): `trait V` with `opr *(self, s: ZZ32): ZZ32 = 1` and `opr *(s: ZZ32, self): ZZ32 = 2`; `object W extends V end`; `run` prints `w * 3` and `3 * w`.

`OrphanTwo.fss` (site 3): `trait Baz[\ opr OP \]` with `opr OP(self, y: ZZ32): ZZ32 = 1`; `trait Qux[\ opr OQ \]` with `opr OQ(self, y: ZZ32): ZZ32 = 2`; `object Bar extends { Baz[\DOT\], Qux[\CROSS\] } end`; `run` prints `Bar DOT 3` and `Bar CROSS 4`.

`TwoOverrides.fss` (site 4): `trait A end`, `trait B extends A end`, `object C extends B end`; `trait T m(x: B): ZZ32 = 0 end`; `object O extends T override m(x: A): ZZ32 = 1; override m(x: Any): ZZ32 = 2 end`; `run` binds `t: T = O` and prints `t.m(C)`.
