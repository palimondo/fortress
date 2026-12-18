<!-- The prototype of the getter probe's rung C, one dotted-member path in the compiled checker: what was built, the programs before and after, the new refusals in the one library, the checker's time, and the finished patch with the rung's tests and the whole tracks; at base 059a990bb5 (code equal to main's at the probe's start). -->
# Prototype of rung C: one dotted-member path in the checker

## Short answer

**Finished (2026-12-18).** `prototype.patch` now holds the rung's tests, seen failing on the base, and passes `ant testFast` and `ant testSystem` whole. Rung C only applies it. See "The finish", at the end.

Parts 1 and 2 of the draft work as drafted. They needed one fix that the draft did not name, a one-line change in the call path's comparison of declared arrows. The patch is `prototype.patch` beside this file: about 100 lines in four Scala files, plus 4 lines of the library.

**The programs.** All five of the report's programs give the specification's verdict:
- a getter read through two bounds is refused as ambiguous in either order;
- the setter assignment that only one setter can take compiles in either order;
- inherited getters and setters with no declaration at their meet are refused, as methods are;
- the binder read that the code generator answered by its own pick is now refused by the checker, so it never reaches the code generator.

**The one library.** It meets new refusals of two shapes, both real breaks of the Meet Rule, refused the same way when written as methods:
- `holds`, inherited by `Maybe` and `UniqueItem` from two unrelated traits. Four lines declaring it abstract at the meet remove the whole group: the distance falls from 82 to 41.
- `isEmpty`, inherited by the range types from `Indexed` and `Range`, or from a partial range and `Range2D`/`Range3D`. 41 errors are left, all of this group. The rung declares `isEmpty` at each meet, with the body that runs today. Not built here.

**The checker's time.** No change that a smoke test can see. The distance stage, which runs every stage whatever the errors, took 198 s and 193 s on the base and 202 s on the prototype, on one boot. The prototype's run, after the `holds` fix, met no crash. The shortcut for a read with one candidate gives exactly the full path's results on the library, and saves no measurable time, so the rung can drop it.

**DR-2 does not fall out of this machinery.** It is in the comparison that every dotted call makes, not in the getter path.

Part 3, recording the checker's choice for the code generator, was not built. Its cost is an AST field, eight Scala patterns, the desugarer and the code generator. After parts 1 and 2, none of the programs reaches the code generator's own pick.

## What was built, and where it departs from the draft

Built in the scratch worktree `/home/user/fortress-gmproto`. It was seeded from the batch's base build `/home/user/fortress-base42` (`059a990bb5`), whose code equals main's at `1d31b8481a`, and it is now removed. The edits, by part:

**Part 1, one candidate function, `impls/Functionals.scala`, `impls/Misc.scala`, `impls/Operators.scala`.**
- `getCandidatesForMethod` takes a `kind` argument: a dotted method, a getter or a setter. The old `noGetterSetter` filter becomes the kind filter.
- The field read (`SFieldRef` in `Misc.scala`) gathers the getters and judges them with `typedApplicationOfArg`, with the argument `()`. The field assignment (`Operators.scala`) gathers the setters and judges them with the right-hand side as the argument. The chosen setter's domain types the field, and the right-hand side is then checked against it with the old words.
- `signalAmbiguity` names the read: 'Ambiguous getter read T.v'. It names an assignment 'setter assignment T.v'.
- `Operators`' self type gains `Functionals`.

**Part 2, the overloading check, `OverloadingChecker.scala`.**
- `toMethodArrows` also takes a getter, and a setter whose return type is known.
- `checkProvider` checks getters, setters and the other dotted methods of a name, each kind as its own set.

**The fix the draft did not name.** In the call path's comparison of the declared arrows of tied candidates, `declaredOf` (`Functionals.scala:1066-1072`) reads a `DeclaredMethod`'s declaration with its trait's static parameters lifted. It read every other candidate at its unlifted schema. A getter of a self-typed generic trait, such as `MultiplicativeRing[\T\]`'s `one`, then reached the comparison with its `T` free. The checker crashed with 'T is not in the kind env' at ten declarations of the one library: `Integral`, and nine range types. The fix matches any `Method`, as the dotted call already does for its own methods. `GmSelfTypedZero.fss` (beside this file) is the shape. The run with this fix met no crash.

**Departures, each for the rung to finish:**
- `getGetterType`, `getSetterType` and `smaller` stay, but only the prototype's audit (below) calls them. `abstractGetter` stays for the read's type-assumption check. `getterArrow` is not folded into `declaredReceiverArrow`.
- For a read or assignment with one candidate, the prototype keeps a shortcut that takes that candidate's arrow without the machinery. It gives the full path's results exactly (below). It saves no measurable time, so the rung can drop it.
- Three prototype switches, read from the environment, must not land: `GM_FULL_PATH` (no shortcut), `GM_AUDIT` (print each read's and assignment's old and new answers) and `GM_MEET_QUIET` (run part 2's check of getters and setters and drop its refusals, so that the count stage reaches the component).
- The library: `abstract getter holds(): Boolean` in `Maybe` and in `UniqueItem`, in `Library/FortressLibrary.fsi` and `.fss`. The `isEmpty` declarations are not made.

## The programs, before and after

Each was compiled with `bin/fortress compile P.fss` on the compiler's prelude, in the worktree after `ant compileAll` and the library order. "Before" is the report's run at `1d31b8481a`.

| Program | Before | After |
|---|---|---|
| `GmCallTwoBounds` | 4 errors: the getter read typed by the bounds' order (`{B,A}` refused at line 23, `{A,B}` accepted); `x.m()` ambiguous in both orders; `x.v := an` refused for `{A,B}` (line 28) | 4 errors: 'Ambiguous getter read T.v: ... ()->Dog; ()->Animal.' at lines 22 and 23; 'Ambiguous method invocation T.m' at 24 and 25; `x.v := an` accepted in both orders, as `x.s(an)` is |
| `GmCallSubBound` | compiles | compiles |
| `GmMeetInherited` | 2 errors, `m` and `s` in `BothM` | 4 errors: 'Invalid overloading of v in trait BothG' twice (getter `A->Dog` and `B->Animal`; setter `(A, Dog)->()` and `(B, Animal)->()`), and `m`, `s` in `BothM` |
| `GmComprisesSelf` | 2 errors (getter and method on `self`, R-1071) | the same 2 errors |
| `GmBinderGetterRun` | compiles; runs 'binder 7', walk 'binder shape side' | 'Invalid overloading of side in object BothShape: Marked->ZZ32 ... and Shape->String' |
| `GmSelfTypedZero` (new) | compiles | before the fix in `declaredOf`, the checker crashed: 'T is not in the kind env'; after it, compiles |
| `GmMeetComprises` (new) | `m` refused, 'Invalid overloading of m in trait Both' | `g` refused beside `m`, the same shape |

`GmMeetComprises` is the library's `holds` shape: a comprising trait that inherits a body and an abstract declaration from two unrelated traits, and whose listed objects each declare their own. Written as methods, the checker already refuses it. So the library's refusals below are real.

**Compiled tests.** The 70 tests of `ProjectFortress/compiler_tests/` whose programs declare or use a getter or setter (179 steps) ran in one JVM with `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh gm ProjectFortress/compiler_tests <list>`.
- One changed result: `XXXGetterBoundOrderChecker`, now 'has 2 errors', both orders refused, where its key expects 1.
- Three run tests reported 'Could not load' because their link tests were not in the list. With them (`InferContextKeepsFitLink`, `InferResultOnlyCoercedLink`, `InheritedGenericBesidePlainMethodLink` and the three run tests), `OK (6 tests)`.

The whole tracks were not run.

**Walk.** `ProjectFortress/tests/ExclusionRemainderRungH.fss`, which reads `holds`, runs on the edited library: 'comparisons, Maybe and relational conditions as before'.

## New refusals in the one library

**The distance stage** (`explorations/coordinator/tools/distance/run.sh`). The last landed gate's distance is 0 (F-53).

| Tree | Total | Meet Rule | Type check | Crashes |
|---|---|---|---|---|
| part 1 and 2, before the fix in `declaredOf` | 64 | 40 | 24 | 10 declarations, 'T is not in the kind env' |
| with the fix | 82 | 40 | 42 | none |
| with the fix and `holds` declared in `Maybe` and `UniqueItem` | 41 | 34 (all `isEmpty`) | 7 (all `isEmpty`) | none |

The causes:

1. **`holds`** (6 Meet Rule, 14 ambiguous reads, 22 type errors that follow from them; gone with 4 lines).
   - `Maybe[\T\]` extends `{ AnyMaybe, Condition[\T\], UniqueItem[\T\] }`. `UniqueItem[\T\]` extends `{ AnyUniqueItem, Condition[\T\] }`. `Condition` gives `getter holds()` with a body (`FortressLibrary.fsi:1018`), and `AnyMaybe`/`AnyUniqueItem` give it abstract (`:1066`, `:1140`).
   - Neither trait declares `holds`. Its listed objects do, so walk runs.
   - The library must declare `abstract getter holds(): Boolean` in both traits. That is the prototype's library edit.
2. **`isEmpty`** (34 Meet Rule; 4 ambiguous reads and 3 type errors that follow). Two families:
   - `Indexed[\I,I\]`'s `isEmpty` (body, `FortressLibrary.fsi:1413`) beside `Range[\I\]`'s (abstract, `:2344`) in `FullRange`, `CompactFullRange`, `StridedFullRange`, `RangeInternals`' `FullScalarRange`, `FullRange2D` and `FullRange3D`, and their objects;
   - a partial range's `isEmpty` (`OpenRange`, `ExtentRange`, `LeftRange`, `RightRange`, `FortressLibrary.fsi:2374-2435`) beside `Range2D`'s or `Range3D`'s (`RangeInternals.fsi:104`, and the component's `:241`, `:305`) in the 2D and 3D objects of those ranges.

   The library must declare `isEmpty` at each meet: in `FullRange`, which covers its subtypes on `Indexed`'s and `Range`'s line, in `FullRange2D` and `FullRange3D`, and in each 2D and 3D partial range object. Each takes the body that runs today, which walk's choice shows. By reading, about 12 to 14 declarations across `FortressLibrary` and `RangeInternals`, api and component. Not built.

**The count stage** (`checker-count/run.sh`). The base is 0.
- Parts 1 and 2 stop at the apis: 20 errors at 10 places, all Meet Rule refusals of `holds` and `isEmpty` in `FortressLibrary.fsi` and `RangeInternals.fsi`.
- With part 2's refusals dropped (`GM_MEET_QUIET`), it reaches the component and stops at its type check: 12 errors at 6 places, the ambiguous `holds` and `isEmpty` reads and what follows from them.

These are the same causes as the distance stage's.

**The audit.** One count-stage run with `GM_MEET_QUIET` and `GM_AUDIT`, over `FortressLibrary`'s component:
- 389 getter reads were checked. 381 have the same type as the old path's `min`: 240 with one candidate, 126 with two, 15 with three.
- 8 are refused as ties where the old path typed `Boolean`: the `holds` and `isEmpty` reads above.
- No read changed type.
- No setter assignment on a receiver reached the check (0 audit lines), so the setter half rests on the probes alone.

**The shortcut.** It gives exactly the full path's results. The count-stage runs with and without `GM_FULL_PATH` have equal tables, and equal `run.txt` files once the tree's path is replaced by one word.

## The checker's time

Machine: 4 CPUs; Intel(R) Xeon(R) Processor @ 2.30GHz, cpu family 6, model 173, cpu MHz 2300.000; booted 2026-12-17 14:12:04; openjdk 25.0.5.1; `FORTRESS_THREADS=1`; load 1.3 to 1.9 over the runs. Each run was alone on the machine, from the scripts in the worktree's `tmp/`.

| Run | Seconds | `FortressLibrary` alone |
|---|---|---|
| distance, base | 198 | 116 |
| distance, prototype | 202 | 120 |
| distance, base again | 193 | 115 |
| count, base | 96, then 87 | |
| count, prototype, `GM_MEET_QUIET` | 66, then 68 | stops at the component's type check, so not comparable with the base |
| count, prototype, `GM_MEET_QUIET`, `GM_FULL_PATH` | 67 | the same stopping point as the line above, so comparable with it |

The distance stage is the comparable pair: it runs every stage of every unit whatever the errors. It shows no slowdown that a smoke test can see. A count-stage pair against the base must wait until the library's `isEmpty` declarations bring the count back to 0. The rung takes it then, with the second pass (P-148).

## DR-2

DR-2 does not fall out of this machinery. A getter has no parameters, so two getters at unrelated receivers always tie, and the machinery refuses the tie. DR-2's call, `x.s(Dog)` for `s(d: Dog)` in `A` and `s(a: Animal)` in `B`, is accepted by the comparison that every dotted call makes between two candidates: `above`, through `moreSpecificDeclared` (`Functionals.scala:1115`). It is accepted before and after. The cause in that comparison is not traced. A fix there changes every dotted call's choice in the library, so it needs its own audit, as this one did for reads. After this rung, the setter assignment `x.v := Dog` follows that comparison too, so one fix of DR-2 serves both.

The prototype does not take DR-2 into rung C. It can be a second part of the rung, or a rung of its own, with its own audit.

## What changes the rung's size, risks and overlaps

- **Size:**
  - the checker's change, about 100 lines, with the prototype's switches and the audit to remove;
  - one line in `declaredOf`, which the draft did not name;
  - the library: 4 lines for `holds` (done) and about 12 to 14 `isEmpty` declarations with their bodies (not done).

  The library part is the larger, and walk's current choice must be read before each body is chosen.
- **Risks:**
  - each `isEmpty` body must keep what runs today;
  - the crash shape (a declaration read unlifted) may have other sites for setters or generic getters that the library does not reach. `GmSelfTypedZero` guards the one found.

  The time risk did not show.
- **Overlaps with batch 42:**
  - D: `OverloadingChecker.scala`, `checkProvider`'s dotted set and `toMethodArrows`. D works on the exclusion test elsewhere in the file.
  - G: its refusal of a getter beside a method across supertraits makes the kind split exact. Without it, the split is still safe, as it keeps today's separation.
  - Q: `Misc.scala` and `Operators.scala` are the same sites as Q's getter half, which rung C replaces. `declaredOf` is in `typedApplicationOfChecked` in `Functionals.scala`, near Q's R-1491 inference sites but not in the same function.

## The tests the rung writes first

Each is a compiled test that fails on the base:
1. `XXXGetterBoundOrderChecker` renamed `XXXTwoBoundsMemberAmbiguousChecker`, as rung Q planned: reads and method calls in both orders. 'has 4 errors' and 'Ambiguous getter read'; the base has 3.
2. A test from `GmCallTwoBounds` lines 27-31: `x.v := an` through `{A,B}` and `{B,A}`, beside `x.s(an)`. It compiles and runs to `PASS`; the base refuses it, 'Could not assign an expression of type Animal to field T.v of type Dog.'
3. From `GmMeetInherited`: 'Invalid overloading of v in trait BothG', 'has 4 errors'; the base has 2.
4. From `GmBinderGetterRun`: 'Invalid overloading of side in object BothShape'. The base compiles it, and it runs 'binder 7'.
5. Guards that pass on both, against a regression: `GmCallSubBound` (related bounds) and `GmSelfTypedZero` (the self-typed redeclared getter that crashed the first prototype).

## The library part, built: the distance and the count at 0

The coordinator asked for this second pass: finish the library part, so that rung C starts from a patch at 0 errors. `prototype.patch` now holds it. It was built in a new scratch worktree seeded from `fortress-base42` (`059a990bb5`) with the earlier patch applied, and the worktree is removed.

**The declarations.** There are 13, each in the api and the component, in four files: `Library/FortressLibrary.fsi`, `Library/FortressLibrary.fss`, `Library/RangeInternals.fsi` and `Library/RangeInternals.fss` (31 added lines). Each is a declaration on the meet in the providing type, as F-82's range meets are. Each keeps the body that walk runs today, and the component's line names the meet in a comment.

- `abstract getter holds(): Boolean` in `Maybe` and in `UniqueItem`. Abstract, because every listed object declares its own.
- `getter isEmpty(): Boolean = |self| = 0` in `FullRange[\I\]`, the meet of `Indexed`'s and `Range`'s. It takes `Indexed`'s body; `Range`'s is abstract. It covers `CompactFullRange`, `StridedFullRange` and `FullScalarRange` below it.
- `isEmpty` in `FullRange2D` and `FullRange3D`, the meet of `FullRange`'s and `Range2D`'s or `Range3D`'s. It takes `Range2D`'s or `Range3D`'s body, `self.range1.isEmpty OR self.range2.isEmpty` (and `OR self.range3.isEmpty`), as F-82 gives these two types `Range2D`'s `IN`. It covers `CompactFullRange2D/3D` and `StridedFullRange2D/3D`.
- `isEmpty` in the eight objects `OpenRange2D`, `OpenRange3D`, `ExtentRange2D`, `ExtentRange3D`, `LeftRange2D`, `LeftRange3D`, `RightRange2D` and `RightRange3D`, the meet of the partial range's and `Range2D`'s or `Range3D`'s. Each takes `Range2D`'s or `Range3D`'s body.

My first draft gave these eight objects the partial ranges' own body, `false`. Walk answers `true` today for `#(0,2)` and `#(2,0,2)`, which is `Range2D`'s and `Range3D`'s body. So the bodies follow walk's run, not the partial ranges' declarations. `ExtentRange`'s own `false` (`Library/FortressLibrary.fss:4438`) stays as it is. It is not what walk runs for these two objects.

**The stages:**

- **Distance stage** (`explorations/coordinator/tools/distance/run.sh`): `#total 0`, `#crash none`, 153 s. One misplaced api line first left 15 errors: `FullRange`'s `isEmpty` had gone into `CompactFullRange`'s api, and one export error with it. Moving it to `FullRange` cleared all 15.
- **Count stage** (`explorations/coordinator/tools/checker-count/run.sh`): `#total 0`, `#locations 0`, `#crash none`. Its table equals the base's. Its `run.txt` equals the base's once each tree's path is replaced by one word: `diff` prints nothing.

**The checker's time (P-148).** The count stage, now comparable, ran base and change in turn, alone on the machine. Machine: 4 CPUs; Intel(R) Xeon(R) Processor @ 2.30GHz, cpu family 6, model 167, cpu MHz 2300.000; booted 2026-12-17 17:23:56, a different boot and CPU model from the earlier section's; openjdk 25.0.5.1; `FORTRESS_THREADS=1`; load 1.3 to 1.5.

| Run | Seconds |
|---|---|
| base | 96.5 |
| change | 92.7 |
| base again | 95.5 |
| change again | 96.2 |

No difference beyond the noise. The prototype still carries the one-candidate shortcut. The earlier section showed that it gives the full path's results exactly and saves no measurable time, so the rung can drop it.

**Walk keeps today's answers:**

- `GmRangeIsEmptyWalk.fss` (beside this file) reads `isEmpty` on 24 ranges, covering every type that gets a declaration: full ranges of one, two and three dimensions, empty and not, strided, and the 2D and 3D left, right, extent and open ranges. Its output under the base's walk (`old-fortress.sh` on `fortress-base42`) and under the edited library is the same: `diff` prints nothing.
- The walk tests that exercise ranges all run to their end with exit 0 on the edited library: `RangeDeclarations` (F-82's gate), `RangeBodiesWalk`, `RangePrototype`, `RangeTest`, `RangeEmptyHashRungO`, `RangeSizeRungO`, `RangeKindBodies`, `RangeNarrowKinds`, `RangeBoundedEveryForward`, `StridedRange3DShiftWalk`, `RangeTupleShiftWalk`, `rangeOperators` and `OpenRangeCase`. Run directly, not through the harness.
- The earlier section's `ExclusionRemainderRungH`, which reads `holds`, ran on the `holds` edit.

**The 70 compiled getter and setter tests:** the same results as before. In one JVM with the three link tests the run tests need: 182 steps, one failure, `XXXGetterBoundOrderChecker`, now 'has 2 errors' where its key expects 1. That is the change the rung makes to it.

**For the rung:**
- The library part is 13 declarations in four files, all built and proven here.
- The checker's part is about 100 lines plus the `declaredOf` line, less the prototype's switches and audit.
- The stages are at 0, and the count stage shows no time cost.
- Still for the rung: drop the shortcut and the switches, fold `getterArrow`, write the tests listed above, and run the whole tracks, which this probe did not run.

## The consolidated shape: one place, the copies deleted

The coordinator's third follow-up asked for the prototype's final shape, by the curator's rule: a consolidation ends with one place, and every copy it replaces, and every piece it leaves without a caller, is deleted. `prototype.patch` is now that shape. It was built in a new scratch worktree seeded from `fortress-base42` (`059a990bb5`), which is removed.

### What changed from the previous round

**The checker** (`scala_src/typechecker/`):
- **Deleted:** `Common.scala`'s `smaller`, `getGetterType` and `getSetterType`; `Misc.scala`'s `abstractGetter`; `OverloadingChecker.scala`'s `getterArrow`, whose two callers now take `declaredReceiverArrow` and `toMethodArrows`, which read a getter as they read a method.
- **One entry, `checkDottedCall`** (`impls/Functionals.scala`). It checks the receiver, gathers the candidates of the kind asked (methods, getters or setters), judges them with the argument through `typedApplicationOfArg`, refuses a tie, and checks a type assumption at the receiver. Three callers use it:
  - `checkMethodInvocation`, which keeps only its schema;
  - the field read in `Misc.scala`, 6 lines, with the argument `()`;
  - the field assignment in `Operators.scala`, 7 lines, with the right-hand side as the argument.

  `isAbstractMethod` now reads a getter's or setter's declaration too, so the assumption check is one check.
- **Removed from the prototype:** the switches `GM_FULL_PATH`, `GM_AUDIT` and `GM_MEET_QUIET`, the audit, and the one-candidate shortcut. Every read and assignment takes the full path.
- **Changed message:** `exceptions/ApplicationError.scala` names a getter read and an assignment to a field in its 'Could not check ...' words. Without this, a refused assignment crashed the error's printing (`scala.MatchError` on `Compiled6.at.fss`).

**Part 3, built.** The checker records its choice, and the code generator reads it:
- `FieldRef` gains `Option<Type> overloadingType` (`astgen/Fortress.ast`), as `MethodInvocation` has. The checker fills it with the chosen getter's arrow on a read, and the chosen setter's on an assignment.
- `DesugaringVisitor` copies the arrow into the `MethodInvocation` that it makes of a read or an assignment. It does so through a new `ExprFactory.makeMethodInvocation` that takes the arrow.
- **Deleted from `compiler/codegen/CodeGen.java`:** `setterParamType` and its call; `intersectionMethodOwner`'s branch for a call without an arrow; `takesArgumentOf`, which only that branch called; the `domain` parameter of `intersectionMethodOwner` and `typeVariableMethodOwner`. An owner among an intersection's conjuncts is now always the trait that the checker's arrow names.
- **One call still has no arrow:** the read inside a compound assignment to a field, `x.f += e`. Its field access holds the setter's arrow. On a receiver of trait type this changes nothing. On a receiver of intersection type, the code generator would now stop with 'Can't find the owner'. No test reaches this. The rung can record the read's arrow beside the compound assignment's operator, in `CompoundAssignmentInfo`.

### Lines added and removed

From `git diff --numstat` against the base, hand-written code by area:

| Area | Added | Removed | Net |
|---|---|---|---|
| The checker, `scala_src/typechecker/` | 100 | 132 | -32 |
| The code generator, `compiler/codegen/CodeGen.java` | 10 | 77 | -67 |
| The AST, desugarer, factory and printer (`astgen/Fortress.ast`, `DesugaringVisitor.java`, the two `Assignment*Desugarer.scala`, `ExprDisambiguator.scala`, `ExprFactory.java`, `FortressAstToConcrete.java`) | 36 | 12 | +24 |
| The error's words, `exceptions/ApplicationError.scala` | 6 | 0 | +6 |
| **The compiler's hand-written code** | **152** | **221** | **-69** |
| The library, `Library/` (four files) | 31 | 0 | +31 |
| The generated node classes, 20 files under `nodes/` and `scala_src/nodes/FortressAst.scala`, which the build writes from `Fortress.ast` | 189 | 88 | +101 |

The checker's files one by one:

| File | Net | Added | Removed |
|---|---|---|---|
| `Common.scala` | -30 | 0 | 30 |
| `Misc.scala` | -26 | 7 | 33 |
| `Operators.scala` | -8 | 9 | 17 |
| `OverloadingChecker.scala` | -5 | 19 | 24 |
| `Functionals.scala` | +37 | 65 | 28 |

`Functionals.scala` grows by the shared entry and the `DottedKind` kinds; `checkMethodInvocation` shrank.

### The runs

All of these ran on the consolidated tree, after `ant compileAll` and the library order.

**The programs** (`bin/fortress compile`, as before):

| Program | Result |
|---|---|
| `GmCallTwoBounds` | 4 errors: 'Ambiguous getter read T.v' at lines 22 and 23, 'Ambiguous method invocation T.m' at 24 and 25. `x.v := an` is accepted in both orders. |
| `GmCallSubBound` | compiles; runs 'GmCallSubBound ran' |
| `GmMeetInherited` | 4 errors, getter and setter `v` in `BothG`, `m` and `s` in `BothM` |
| `GmComprisesSelf` | the same 2 errors as on the base |
| `GmBinderGetterRun` | 'Invalid overloading of side in object BothShape' |
| `GmSelfTypedZero` | compiles; runs 'GmSelfTypedZero ran' |

These are the previous round's results.

**The stages:**
- Distance stage: `#total 0`, `#crash none`.
- Count stage: `#total 0`, `#locations 0`, `#crash none`. Its table equals the base's, and its `run.txt` equals the base's once each tree's path is replaced by one word.

**The 70 compiled getter and setter tests**, with the three link tests, in one JVM: 182 steps, one failure, `XXXGetterBoundOrderChecker` ('has 2 errors'), as in the previous rounds.

**The six tests that pin the words 'has no getter called', 'has no setter called' or 'Could not assign ... to field'.** Five pass with their words unchanged.

`XXX6at` (the team's program `Compiled6.at.fss`) fails on one of its six pinned errors. The assignment of a numeral to a `String` field at line 29 now reads:

    Could not check assignment to field O.s
    - String->() is not applicable to an argument of type NaturalNumeral[\1,10,3\].

It used to read 'Could not assign an expression of type NaturalNumeral[\1,10,3\] to field O.s of type String.' at 29:47, and it now spans 29:5-49. The other five errors are unchanged. The rung rewrites that line of `XXX6at.test`, a point to report.

**The checker's time**, count stage, alone on the machine. Machine: 4 CPUs; Intel(R) Xeon(R) Processor @ 2.30GHz, cpu family 6, model 167, cpu MHz 2300.000; booted 2026-12-17 18:51:14; openjdk 25.0.5.1; `FORTRESS_THREADS=1`; load 1.4 to 1.6.

| Run | Seconds |
|---|---|
| base | 83.7 |
| change | 84.6 |
| base again | 81.9 |
| change again | 82.5 |

No difference beyond the noise.

### Left for the rung

- The compound-assignment read's arrow (above).
- The tests listed in "The tests the rung writes first".
- `XXX6at.test`'s one line.
- The whole tracks, which this probe did not run.
- `MethodSizeJUTest`, since `Fortress.ast` grew by one field and the generated `Walker` with it; not run here.

## The finish: the rung's tests, the open cases, the whole tracks

The coordinator's fourth follow-up asked to finish the patch, so that rung C only applies it. Built in the scratch worktree `/home/user/fortress-gmfinish`, seeded from `fortress-base42` (`059a990bb5`), on a local branch. `prototype.patch` now holds the code of the previous round unchanged, the tests below, and `XXX6at.test`'s respelled line: 54 files, 361 lines of them tests.

**Status: done.** Rung C applies `prototype.patch` to the base, builds, runs the library order, and lands it through the gate. Nothing of the patch is left to write. What the rung still owes is under "Left", below.

### The tests

Each was written before the patch was applied, and run through the harness on the base's code (`ONE_JVM=1 .../junit.sh`, `harness-one.sh`) in a run that ended before the first build of the patch.

| Test | Case | On the base | On the patch |
|---|---|---|---|
| `compiler_tests/XXXTwoBoundsMemberAmbiguousChecker` (renamed from `XXXGetterBoundOrderChecker`, as rung Q planned) | a getter read and a method call through `{ A, B }` and `{ B, A }`; keys 'has 4 errors' and 'Ambiguous getter read X.fld' | red: 'has 3 errors', 'Function body has type String' for `{ B, A }` only | green, 'Saw expected failure' |
| `compiler_tests/SetterTwoBoundsOneApplies` (link, run) | a setter assignment of a `Cat` and of a `Dog` through `{ A, B }` and `{ B, A }`, beside the dotted `s`; a setter assignment on an object receiver and on a trait receiver; each asserts which body ran | red at link: 'Could not assign an expression of type Animal to field T.v of type Dog.' (30:60) and 'Could not assign an expression of type Cat to field Both.v of type Dog.' (52:10-11); run 'Could not load' | green: link OK, run `PASS` |
| `compiler_tests/XXXGetterSetterMeetRuleInherited` | a trait inheriting two getters and two setters of `v` (`BothG`), and an object inheriting two getter bodies of `side` (`BothShape`); keys 'has 3 errors' and 'Invalid overloading of side in object BothShape' | red: it compiles, 'Saw wrong failure' | green, 'Saw expected failure' |
| `compiler_tests/GetterReadMostSpecific` (link, run), guard | a read through `{ A, Sub }` and `{ Sub, A }` where `Sub` redeclares the getter; a self-typed trait's redeclared getters read on `self` (`GmSelfTypedZero`'s shape) | green | green |
| `compiler_tests/CompoundAssignFieldIntersection` (link, run), guard | `x.n += 1` through `{ Named, Counter }`, and `c'.n += 10` on a `typecase` binder of `Named` and `Counter` | green | green |
| `compiler_tests/XXX6at.test`, the team's | line 29's assignment of a numeral to a `String` field, respelled (below) | red with the respelled key: 'Saw wrong failure' (on the old code, through `old-fortress.sh ... junit`) | green |
| `tests/SetterTwoBoundsOneAppliesWalk`, `CompoundAssignFieldIntersectionWalk`, `GetterReadMostSpecificWalk` | the three run programs under walk, so that both paths assert the same bodies | green (`harness-one.sh`, OK (3 tests)) | green |

The walk copies pass on the base: walk checks no static types, and it already runs the bodies that the compiled tests assert. They guard the agreement of the paths (P-180). The refusals have no walk test: walk loads `BothG`, `BothShape` and the methods' `BothM` alike (run on the base: 'GmMeetInherited ran', 'binder shape side'). That is walk's Meet Rule over inherited dotted members, R-1073's note 'Walk runs it too', not rung C's.

`XXX6at.test`, line 29, before:

    Compiled6.at.fss:29:47:  Could not assign an expression of type NaturalNumeral[\1,10,3\] to field O.s of type String.

after, placed before the line's other error, which has the same span:

    Compiled6.at.fss:29:5-49:  Could not check assignment to field O.s
                               - String->() is not applicable to an argument of type NaturalNumeral[\1,10,3\].

The value it checks, a refused assignment at line 29, is kept; the error count stays 6.

### The two cases that no test reached

- **A compound assignment to a field on a receiver of intersection type.** The previous round expected the code generator to stop, 'Can't find the owner', because `DesugaringVisitor`'s compound branch builds the read without an arrow. It does not stop: `CompoundAssignFieldIntersection` passes on the patch. The cause is read in the code: `AssignmentAndSubscriptDesugarer` rewrites every compound assignment, `x.f += e` into `tx = x; t = tx.f + e; tx.f := t`, before the checker (`compiler/PreTypeCheckDesugarer.java:111-115`; `Shell.java`, `setAssignmentDesugaring(true)` for both libraries). So the read is a plain field read, checked with its getter's arrow, and the write a plain assignment with its setter's. `DesugaringVisitor`'s compound branch for a field, and the checker's compound case (`Operators.scala`, `lhs :: Nil, Some(op)`), are not reached by any program; they predate the patch. `CompoundAssignmentInfo` needs no new field.
- **A setter assignment on a receiver.** `SetterTwoBoundsOneApplies` assigns through a type parameter, on an object receiver (`o.v := Cat`) and on a trait receiver (`setOnB`), and asserts at run time which body ran. The object-receiver line shows a further defect of the base, fixed by the patch: the base refuses `o.v := Cat`, 'Could not assign an expression of type Cat to field Both.v of type Dog.', because `getSetterType` takes the object's own setter over the inherited one that applies. No row holds it; R-1113's setter half is the same cause through two bounds.

### The whole tracks, on the patch

Run once, in the worktree, after the last edit of code (the comments of three tests were corrected afterwards, and the six compiled tests run again: OK (9 tests)).

- `ant testFast`: 'BUILD SUCCESSFUL', 'Total time: 23 minutes 56 seconds'. Compiler track 2126 tests, library 86, othercompiler 263, onelibrary 243, misc 67 classes, each 'Failures: 0, Errors: 0'. `MethodSizeJUTest` 'Tests run: 2, Failures: 0', so the generated `Walker` stays under the limit with `FieldRef`'s new field.
- `ant testSystem`: 'BUILD SUCCESSFUL', 'Total time: 9 minutes 12 seconds'. Shards 267, 262, 257 and 265 tests, 1051 in all, each 'Failures: 0, Errors: 0'.

The checker's code did not change in this round, so the count and distance stages and the timing of the previous round stand.

### Left for the rung

- The demo driver (`tests-running.md`, "Outside the gate"): the patch edits the interpreter's library and the desugarer, a shared phase. Not run here.
- The gather: R-1113 (both halves) and R-1073 close with `XXXTwoBoundsMemberAmbiguousChecker`, `SetterTwoBoundsOneApplies` and `XXXGetterSetterMeetRuleInherited`; DR-1 as a row closed by the last; the object-receiver setter refusal above as a row closed by `SetterTwoBoundsOneApplies`, or a note on R-1113. DR-2 stays open.
- The skill's sentences that the patch makes false, for the rung's `record.md`.

### How to resume

Seed a worktree from a base build at `059a990bb5` (`fortress-base42`), `git apply prototype.patch`, then `ant compileAll` and the library order. The six compiled tests run with `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh <label> ProjectFortress/compiler_tests XXXTwoBoundsMemberAmbiguousChecker.test SetterTwoBoundsOneApplies.test XXXGetterSetterMeetRuleInherited.test GetterReadMostSpecific.test CompoundAssignFieldIntersection.test XXX6at.test`.
