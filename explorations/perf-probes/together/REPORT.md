# The finished branches of the probe session, together

`probe/together` merges the finished branches of the probe session into one tree, to build it and to test them together. It is cut from `main`'s `edd573470`, which each of them holds.

**Where it stands** (25 December, 07:41 UTC): nine branches are merged, built and tested together: the first five, `probe/class-check-gate`, `probe/runtime-alone`, `probe/all-errors` and `probe/place-and-form-build`. The trial holds, after small repairs that name their pieces: two for `probe/tree-check`, two for `probe/one-evaluator`, one for `probe/all-errors`, one for `probe/tree-check` beside `probe/place-and-form-build`. Section 7 has the runs, section 8 the way in beside run 1 of climb batch 45.

## 1. What the branch holds, and how a rung takes it

One merge commit for each branch, in this order. Each holds what it needs to compile by the text of the sources, so a run can take the whole branch or stop after any of them, with `git merge <commit>`.

| | Commit | Branch, at | Files, lines | What the merge needed |
|---|---|---|---|---|
| 1 | `bdd877b4cf` | `probe/entry`, `43e6697f0` | 94, +2983 −2397 | nothing: the tree is that branch's |
| 2 | `460e755909` | `probe/tree-check`, `fc94a6f82` | 24, +2533 −41 | no conflict; three lines of `TreeCheck.java` |
| 3 | `97424a59ac` | `probe/native-node`, `29218222d` | 122, +4863 −972 | three generated visitors |
| 4 | `1f082f0c48` | `probe/class-plan-switch`, `c14f82e23` | 144, +4555 −1547 | 13 places, by that branch's patch |
| 5 | `dd97fa6001` | `probe/one-evaluator`, `f5fce9771` | 48, +1728 −776 | 7 places, by that branch's table, and `forNativeOperation` |
| | `dd103490b7` | an edit of its own | 2 | the tree check asks a native operation for its Java method (section 3) |
| | `d6866dea77`, `9bdb32c7f6` | for `probe/tree-check` | 3, 5 | a typecase's arms are cast; a type is excused by its cause (section 7.1) |
| | `0dddd369ea`, `413f1be708`, `bd06c68971` | for `probe/one-evaluator` | 3, 3, 2 | no cast to a numeral's own type; an expected failure; the distance stage (section 7.1) |
| 6 | `7407208ee1` | `probe/class-check-gate`, `4f967eed5` | 23, +768 −59 | one conflict, `link-check/known.tsv`: both branches' deletions hold |
| 7 | `e7847b1126` | `probe/runtime-alone`, `51fd3f4a5` | 57, +1150 −261 | conflicts in 3 files and two edits that git does not ask for, all by that branch's script |
| 8 | `709d14be27` | `probe/all-errors`, `c1fc248cd` | 76, +2245 −1949 | conflicts in 3 files by that branch's script, 5 by hand; one edit that git does not ask for |
| | `2330f60cc5`, `44db42e7f0` | for `probe/all-errors` | 2, 2 | the checker count empties its folder of classes (section 7.7); a test of the edit (section 3, point 5) |
| 9 | `0ce4ff2eff` | `probe/place-and-form-build`, `cde8a49d9` | 97, +2968 −1146 | conflicts in 5 files, by hand (section 2); three edits that git does not ask for (section 3, points 6 to 8). `git cherry-pick -m 1` takes it on `5eb87d313a` |
| | `7e71643322` | for `probe/tree-check` with `probe/place-and-form-build` | 3 | a tuple around a coerced pair has its elements' types (section 7.8) |

**Why this order.** `probe/entry` is in every conflict, so it goes first, and each later merge resolves its own conflicts with it once. The next two change few class files by their own reports (6 jars of 339, and none), the last two change many on purpose (107 and 143). So a run that stops early has the least to explain. One order is not free: the switch's patch fits a tree that holds `probe/entry` and not yet `probe/one-evaluator`. `probe/place-and-form-build` goes last. It holds `probe/entry` and `probe/one-evaluator`, and it rewrites every method of `CodeGen` that compiles an expression, so what the others change there takes its form once.

**The commands**, from `edd573470`:

    git merge --no-ff origin/probe/entry
    git merge --no-commit --no-ff origin/probe/tree-check           # then the three lines, tree-check/REPORT.md, section 8
    git merge --no-commit --no-ff origin/probe/native-node          # both sides of each conflict; the build writes the three files again
    git merge --no-commit --no-ff -X theirs origin/probe/class-plan-switch
    git apply --index explorations/perf-probes/class-plan/with-entry.patch
    git merge --no-commit --no-ff -Xignore-space-change origin/probe/one-evaluator
    python3 -I explorations/perf-probes/together/evaluator-onto-entry.py .
    git merge --no-commit --no-ff origin/probe/class-check-gate      # known.tsv: both deletions
    git merge --no-commit --no-ff origin/probe/runtime-alone
    python3 -I explorations/perf-probes/runtime-alone/onto-together.py .
    git merge --no-commit --no-ff origin/probe/all-errors
    python3 -I explorations/perf-probes/all-errors/evidence/onto-together.py .      # then by hand, section 2
    git merge --no-commit --no-ff origin/probe/place-and-form-build                 # by hand, section 2

`probe/entry`'s `intersection-erasure.patch` is never applied: `probe/runtime-alone` holds what replaced it.

**The build after it.** `probe/native-node` deletes a Java source, `compiler/BuiltinPrimitiveRewriter.java`, `probe/runtime-alone` moves sources, and `ant compileAll` keeps the class files of a deleted source (R-1680). So it is `ant clean` once, `ant compileAll`, then `explorations/coordinator/tools/library-build.sh` for both libraries.

**A repair goes with its piece.** A run that takes the pieces one by one puts each repair of the table into the commit of the piece that it names. `bd06c68971` is needless once `probe/all-errors` is in, which deletes the patched copy that it mends. A run that stops before `probe/all-errors` needs it. The code of `0dddd369ea` and `d6866dea77` is needless once `probe/place-and-form-build` is in, and merge 9 takes it out. Their tests stay, and a run that stops before that merge needs the code.

## 2. The conflicts

Among the first five, every conflict that git reports has `probe/entry` on one side: `git merge-tree` over the ten pairs of branches reports conflicts for `probe/entry` with `native-node`, with the switch and with `one-evaluator`, and for no other pair.

| Merge | Place | What stands, and why |
|---|---|---|
| 3 | `nodes/ExprDepthFirstVisitor_void.java`, `ExprUpdateVisitor.java`, `TemplateExprDepthFirstVisitor_void.java` | Both sides: each branch adds methods for a field of its own. The order is that of the first use in `Fortress.ast`, in which the generator writes them. The first build confirms it: `git status` must show no generated file changed |
| 4 | `OverloadSet.java`, 8 places; `CodeGen.java`, 5 | `with-entry.patch`: the plan says which declaration answers, the entry says where its code stands. The 13 places are the same with merges 2 and 3 in the tree |
| 5 | `CodeGen`, the imports | both |
| | `callStaticSingleOrOverloaded`, its body | `probe/entry`'s: what the call reaches |
| | the field `paramCount` | gone: no code reads it |
| | the comment on a generic functional method's closure class | `probe/entry`'s, with `callNamed` for `forFunctionalRef` |
| | `pushFnRef`, a name that is no local function's | `probe/entry`'s |
| | `callNamed`, the arrow at which the method is called | `probe/one-evaluator`'s: the domain that its evaluator left |
| | `OverloadSet`, the group on intersections of arrows | `probe/entry`'s deletion |
| | `overloadedValue` | takes the type that receives the value as a parameter; the two fields that it read are gone |
| 7 | `FortressMethodAdapter`, the imports | `runtimeSystem.SignatureParser` stays; `Flatten` goes, since `probe/native-node` reads it no more there |
| | `CodeGen`, the imports | `runtimeSystem.SignatureParser` stays; `MemberOracle` goes, since the switch reads it no more there |
| | `CodeGenClassWriter`, 2 places | `probe/runtime-alone`'s one body of the two visits, with the switch's `access = flags(…)` first in it |
| 8 | `CodeGen.generateTopLevelOverloads` | `probe/all-errors`' `try` around the whole, with `probe/entry`'s call in it |
| | `CodeGen`, the orphaned functional methods | `probe/entry`'s body, after `probe/all-errors`' question whether a declaration was refused |
| | `CodeGen.forComponent` | both: the switch's loop first |
| | `Shell.java` | `probe/all-errors`' text, without the line on `BuiltinPrimitiveRewriter`, a class that `probe/native-node` deletes |
| | `tools/distance/`: `shadow-patch.py`, `add-patch.py` | deleted, as `probe/all-errors` does: `probe/tree-check` and `bd06c68971` had changed copies that this branch makes needless |
| | `tools/distance/run.sh` | `probe/all-errors`', for the same reason |
| | `batch-roles/gate.md`, `batch-roles/repair.md`, `workflow-scenarios.js` | `probe/class-check-gate`'s text on the class check beside `probe/all-errors`' text; the sentences and constants on a stale copy and on `stages-fit.sh` go |
| 9 | `CodeGen`: the fields after `STAYS`, `forTypecase` (2 places), a named function's closure, the block of cast functions | the branch's. Each method of a kind of expression says in which form it left the value, and `Conversion.convert` is the one cast. So `evalFor`, `pushFor`, `castFor`, `castResult`, `castToTypeBelow`, `castTupleElement`, `needsCastTo`, `madeAt`, `makesTupleOf`, `heldAboveDeclared` and `conditionallyCastParameter` go, with the code of `0dddd369ea` and `d6866dea77`, whose `mentionsNumeralType` goes too |
| | `CodeGen`: `generateForwardingFor`, the passes for the bridges, `dumpTraitMethodSigs` | the switch's, which replaced them. The branch had only taken the count of parameters out of the calls of `forwardingMethod`, since the signature gives it: done in the three calls of `writePlanned` |
| | `CodeGen.generateGenericMethodClosureFinder` | both: the switch's `closureTable`, and the branch's `Slots` for the loads |
| | `CodeGen`, `forChainExpr` beside `EachDeclaration` | `forChainExpr` goes, since the one `switch` refuses what it has no line for. `EachDeclaration` stays |
| | `CodeGen`, an object's constructor | both, in another place (section 3, point 7) |
| | `CodeGen.emitNumeralSiteInitializer` | `probe/all-errors`' one place at a time, with the branch's `compile(site.whole, Wanted.ANY)` |
| | `CodeGen`, `forNativeOperation` beside `emitFnApp` | both, the first in the branch's form (section 3, point 6) |
| | `CodeGenClassWriter`, 2 places; the imports of `InstantiatingClassloader` | `probe/runtime-alone`'s (section 4) |
| | `OverloadedFnValueCaptured.fss` | `probe/runtime-alone`'s program, with the branch's two cases of a name with declarations of one and of two parameters, which `runtime-alone/REPORT.md` asks for |
| | `UnionReturnRungSLink.test` | deleted, with `UnionReturnRungS` and `ExtentRangeCompareCompiled`. `UnionReturn`, `UnionTypeValue` and `OneLibraryUnionResult` hold the same; the two cases that they lacked are added |

## 3. What git does not show

Eight times two branches merge without a conflict, or beside the conflicts, and still need an edit.

1. **`tree-check` with `entry`** does not compile, on three lines of `TreeCheck.java`: `probe/entry` gives a field read and a method call one field for the chosen declaration. Section 8 of that branch's report has the three lines. In merge 2.
2. **`native-node` with `one-evaluator`** does not compile, and no report of the two says so: `CodeGen.forNativeOperation` calls `evalArg` and saves `paramCount`, which `probe/one-evaluator` deletes. It asks `evalFor` for each argument now. That is the one rule by which every other argument is cast. `evalArg`'s cases for a varargs domain, for `()` and for a tuple cannot come up there: a helper's argument has the type of a row of `NativeTypes`, and the one row of `()` is a Java method's result. In merge 5.
3. **`tree-check` with `native-node`** compiles, and leaves a hole: the check refuses a call without its chosen declaration, and does not know the new node, which holds a chosen Java method. `TreeCheck.forNativeOperationOnly` asks for the method, and that it takes as many arguments as the operation has. `TreeCheckJUTest.testANativeOperationWithoutItsJavaMethod` is its test. In `dd103490b7`.
4. **`runtime-alone` with the switch** does not compile: `ClassPlanComparison` calls `ManglingClassWriter.classFile`, which lies in `runtimeSystem` now. The method is public, and the class is imported from there. In merge 7, by the script.
5. **`all-errors` with `one-evaluator`** compiles, and refuses too much. `CodeGen.fieldsAlone` generates the other fields of an object after one is refused, and did so with `init.accept(g)`. There an overloaded function's name has no type that receives it, so a right field would be refused beside the wrong one. It asks `evalFor` with the field's type now, as the constructor does. In merge 8. `XXXOverloadedNameBesideRefusedField` (`44db42e7f0`) is its test: with `init.accept(g)` it shows two refusals, now one.
6. **`place-and-form` with `native-node`** compiles, and then compiles no library. `CodeGen.leave` is one `switch` over the kinds of expression, and refuses a kind that has no line, so the first `builtinPrimitive` body stops. `NativeOperation` has its line now, and `forNativeOperation` hands each argument on at the type that the wrapper takes, and says at which type the result stands. The cast that it made by itself for a wider result, `Any` at a type variable or `String` at a `FlatString`, is `convert`'s now: `one_library_tests/NativeHelperElementTypeCompiled` and `NativeHelperFlatStringResultCompiled` have the two cases, and pass. No binding of the two libraries has either. In merge 9.
7. **`place-and-form` with `all-errors`.** Two edits.
   - `fieldsAlone` compiles a field's value for the field's type, `compile(init, Wanted.at(taken))`, as the constructor does.
   - The parameters of an object are bound in `instanceInitForObject` in that branch, not before it. The copy of the visitor that compiles the fields one by one was made before, so it did not know them, and a refused field brought a false second refusal: "XXXRefusedDeclarationsAllReported.fss:12:15-17: OptionUnwrapException", the object's own parameter. The `try` stands in `instanceInitForObject` now, after the parameters. `XXXRefusedDeclarationsAllReported` is its test, and was red.
   In merge 9.
8. **`place-and-form` with the switch.** `CodeGen.finderBridge`, new in the switch, counted its three loads by hand. It takes them from `Slots`, as the method did that it replaced. In merge 9.

**One simplification is open.** `StaticChecker.Check.noneOpen` asks `assertAfterTypeChecking` for an answer and then calls `bug`. Since `probe/tree-check` the function throws by itself, so the call alone is enough. Left as it is.

## 4. Rows that two branches repair

| Row | What stands |
|---|---|
| R-1696, the table of an imported trait's generic method | The switch's. It asks for the declaration as its own trait has it, so it covers a generic trait too (R-1354). `probe/entry`'s lines and its test stay: they change nothing then, and answer right whoever asks (`class-plan/REPORT.md`, "With `probe/entry`") |
| R-1354 | The switch closes it. It was step 3b of `probe/entry`'s design, still open there: a rung for that design must not build it again |
| R-724 | The switch closes it. `probe/entry` lists one more form of it as open, two generic functional methods in one type: it runs and answers right on the merged tree |
| R-1420 | No overlap: `probe/entry` closes the half on different numbers of arguments, `probe/one-evaluator` the half where a declared arrow type receives the name. A generic or a varargs declaration beside another is still refused |
| R-1421, R-365, R-1562 | `probe/runtime-alone`'s, and `probe/place-and-form-build`'s own repair (`5ad1490852`) goes. Both give a union and an intersection the JVM type `Object`. `place-and-form-build` did so at once in every class, in a template too, where the type can name a static parameter. The member's name then keeps the parameter, a caller names its static argument, and a generic function without a declared result whose body is a union dies. `runtime-alone` leaves the type in a template until stamping. `UnionTypeValue` holds that case |
| R-1420, the open draft 4 of `probe/one-evaluator` | `probe/place-and-form-build` closes the draft: an overloaded function's name in a tuple at the end of a block, a branch, a clause or a `try` (`OverloadedFnValueInBranch`) |
| the draft row of `probe/place-and-form-build` on a `typecase` in a `typecase` | closes with `probe/tree-check` beside it, which joins the types of the arms. `TypecaseInTypecaseCoercedCompiled` was the expected failure, and runs now |

Among the first eight, no `.test` file is changed by two branches. The first five add or change 106: 93 in `compiler_tests`, 11 in `one_library_tests`, 2 in `tests`. `probe/runtime-alone` and `probe/place-and-form-build` change four alike: `XXXCoverageReturnInferred`, `XXXTypecaseNameTupleIntersection`, `OverloadedFnValueCaptured` and its link half.

## 5. A run that takes some of the branches

- **A run of the first branches of the table** merges the commit of the last that it wants.
- **Any other choice with `probe/entry`** starts with `probe/entry` and takes the rest in the table's order, each with the command of section 1.
  - `entry` with `native-node`: the three generated files are `git checkout 97424a59ac -- <the files>`, since only these two branches change them.
  - `entry` with the switch: the patch, before `probe/one-evaluator`. After it, the patch does not apply (tried).
  - `entry` with `one-evaluator`: `evaluator-onto-entry.py` with `probe/entry` in the tree, or `one-evaluator/gather-with-entry.py` the other way round. The first takes a tree with or without `probe/native-node`.
- **A choice without `probe/entry`** merges without a conflict. `native-node` with `one-evaluator` then still needs `forNativeOperation` as `dd97fa6001` has it.
- **`tree-check` with `native-node`** takes the edit of `dd103490b7`: `git cherry-pick`.
- **`native-node`** in any choice needs the `ant clean` of section 1.
- **`probe/place-and-form-build`** holds `probe/entry` and `probe/one-evaluator`, so a run that takes it has both. With `probe/tree-check` it needs `7e71643322`.
- Without the switch, R-1354 and R-724 stay open. Without `probe/entry`, the switch closes R-1696 by itself.

## 6. What was compared without a build

- **Merges 2 to 4 in another order**, `entry`, switch, `tree-check`, `native-node`, give the same tree: `git diff --stat` between the two is empty.
- **Merge 5 by another way.** `probe/entry` was merged into `probe/one-evaluator` with that branch's own script, and then merges 2 to 4 into the result: no conflict, and against `dd97fa6001`, spaces aside, only the order of one import and `forNativeOperation` differ, which is break 2 of section 3.
- **`evaluator-onto-entry.py`** on the tree of merge 4 gives the tree of `dd97fa6001`, spaces aside. On `entry` and the switch alone it resolves all, and with merges 2 and 3 on top only `forNativeOperation` differs.
- **Names.** Each method, field and class that a branch deletes from a Java or Scala source (the generated `nodes/` aside) was searched for in the lines that the four others add, and each find looked up in the merged tree. Beside the places of section 2 there is one: `evalArg` and `paramCount` in `forNativeOperation`. This finds a use of a name that is gone. It does not find a signature or a meaning that changed under a name that stays; only the build and the tests can.

## 7. What the runs showed

Every run is on this machine beside other workers' builds; nothing was timed.

### 7.1 Four faults, all repaired

Each was seen red first, through the harness or, for the fourth, in the scenarios.

| Fault | Piece | On the base | Repair | Test |
|---|---|---|---|---|
| A typecase whose arms are functions or pairs of different types, called or taken apart where it stands, compiles and dies: `IncompatibleClassChangeError` | `tree-check`. The join of the arms' types is often the type outside, and then no cast comes | refused by the checker | `d6866dea77`: each arm is cast to the typecase's type, by rung U's rule | `TypecaseArmsLeftAtJoin` |
| **A good program is refused**, "A defect of the compiler, found in the tree that the type check left: Do holds a type that is not in normal form". A typecase clause's name over a conditional, `x: Shape` over `if b then Sq else Ci end`, may be named, yet not passed out of a block, an `atomic` or an `if`, nor bound to another name | `tree-check`. Its list `OPEN` excused two known raw types by the nodes that held them in the count, and any node can hold them | runs | `9bdb32c7f6`: the list names the two kinds of type. A raw union is refused as before | `TypecaseClauseNamePassedOn`, and `TreeCheckJUTest` |
| A function without a declared result whose body is `if k = 1 then (Disc, 1) else (s, 1) end` dies when it returns: `ClassCastException` | `one-evaluator`. It casts to the pair's type, which names the numeral's own type, and no value has that class | runs | `0dddd369ea`: no cast to such a type, as in rung U | `NumeralPairWidened` |
| The distance stage cannot count: its edit of `NodeComparator` is stale | `one-evaluator`, which changed the line | counts | `bd06c68971`: the edit is gone, since the tree does the same now | `workflow-scenarios.js`, "problems: 0"; the stage gives a total of 0 |

The second fault also stopped `probe/one-evaluator`'s own `ThrowInTupleCompiled`, which is how it was found. No test of the tree and none of the pieces had shown it on programs that the base runs. **A run that takes `tree-check` needs both repairs, and the one of section 7.8.**

**Rung V of climb batch 45 makes the fourth fault too:** it changes the same line of `NodeComparator`, and at `62a854d0f7` leaves the distance stage alone.

### 7.2 The runs

**The third merge** (`97424a59ac`: `entry`, `tree-check`, `native-node`), in a worktree of its own:

| What | Result |
|---|---|
| `ant compileAll`, both libraries | built; no generated file changed |
| `compiler_tests`: the tests near the changes, 272 files | `OK (560 tests)` |
| `compiler_tests`: every expected failure with its link half, 659 files | `OK (660 tests)` |
| `one_library_tests`: near tests and every expected failure | `OK (382 tests)` |
| byte oracle against the base | 12 jars of 339 differ, `FLIPS 52, caught 52`, every program passes |
| the same tree with the first repair | builds; every test named after a typecase, with the two new ones: `OK (54 tests)`; `EntryJUTest` 9, `NativeTypesJUTest` 6, `TreeCheckJUTest` 16, all pass |

It has not run with the second repair, `9bdb32c7f6`. The third tree of `probe/together-45b` will show it.

**The whole.** The tests of `compiler_tests`, `one_library_tests` and walk, `TreeCheckJUTest`, and the class check of the libraries ran at the code of `9bdb32c7f6`, the last change of the compiler; the distance stage at `bd06c68971`; the plan of the libraries and of the prelude's suites at both; the rest at `0dddd369ea`. Between the first and the last only `TreeCheck.java` and tests changed, and it writes no class file.

| What | Result |
|---|---|
| `ant clean`, `ant compileAll`, both libraries | built; no generated file changed |
| `compiler_tests`: near tests, 318 files | `OK (643 tests)` |
| `compiler_tests`: every expected failure with its link half, 641 files | `OK (642 tests)`: nothing to promote |
| `one_library_tests`: near tests and every expected failure | `OK (388 tests)` |
| `library_tests` and `other_compiler_tests`: those with a native, an `import java` or a typecase | `OK (29 tests)`, `OK (21 tests)` |
| walk: the programs with natives | `OK (52 tests)` |
| unit tests | `TreeCheckJUTest` 18, `NumeralCoercionFoldJUTest` 10, `EntryJUTest` 9, `NativeTypesJUTest` 6, `NeighbourCompilesJUTest` 14, `ChosenDeclarationJUTest`, `NamingCzarJUTest`, `StackMapJoinJUTest`, `ArmInLineJUTest`, `ComponentStoreJUTest`, `MethodSizeJUTest` and the six of the orders: no failure |
| byte oracle against the base | 149 jars of 339 differ, `FLIPS 52, caught 52`; the 24 atomic programs, the three quick checks and the two Mandelbrot programs pass on both sides |
| `class-plan/compare.sh` | `NEW: 0` for the libraries (395 types), the rows (148) and the suites (2,493) |
| `link-check.sh` | `new: none` in both libraries and in the one library's suite. In the prelude's, one case, the `CONST` of `Compiled7.PatternMatching.d`, which is R-498: the suite does not compile that program, so the gate does not meet it (`class-check-gate/REPORT.md`, section 4) |
| the checker's count, and the distance | total 0 |
| a listed form of R-724, two generic functional methods in one type | runs and answers right |

No whole suite and no gate ran.

### 7.3 The class files, explained

- **The third merge: 12 jars.** Six are `RangeInternals`, `tree-check`'s one change, and six are the three quick checks' vocabularies with the classes stamped in their runs, `entry`'s one change. Both are in the pieces' own reports. `native-node` changes none.
- **The whole, in the two libraries:** `CastDiff.java` compared them with the libraries of `probe/class-plan-switch`'s own build. Of 2,846 classes, 2,268 are the same, 566 differ by casts and stack frames alone, which is `one-evaluator`'s change, and 12 differ otherwise: the 12 classes of `RangeInternals`. So nothing in the libraries comes from the pieces' being together.
- **The whole, in the programs:** the classes stamped in a run are instances of those, and were not compared one by one. That the programs pass is what is known of them.

### 7.4 Found on the way

- **A function expression whose result is a pair with a throw**, `fn (n: ZZ32) => (n, throw Stop)`, dies when it is called: `NoClassDefFoundError: java/lang/Object$RTTIc`. The base stopped the compile (R-1707). Expected failure `XXXThrowInFunctionResultTuple`; a row is due when `one-evaluator` lands.
- **A typecase or an `if` whose arms are pairs with different numerals** cannot be taken apart: `(v, w) = if c then ("s", 1) else (z, 4) end` is refused, "Right-hand side has type OR(…)". The base does the same: R-1713, whose programs have no numerals in this place.
- **A typecase clause's name returned from a function expression** dies as on the base: that is R-559.
- **After a run of `ComponentStoreJUTest` or `NeighbourCompilesJUTest` through `ant testOnly`, the class check of the tree's own caches shows two cases** that are those tests' own classes. Run the class check first, or build the libraries again.

### 7.5 `probe/class-check-gate`

Its tests on the merged tree: `test_class_check.py` "problems: 0", `test_link_check.py` 3 tests `OK`, `test_gate_beside.py` "problems: 0", `workflow-scenarios.js` "problems: 0" after `bd06c68971`. In `known.tsv` stand `an-XXX-test`, `covered`, `R-339`, `R-1507` and `R-1698`, as that branch's report asks. Its report's head of the file is the one taken.

### 7.6 `probe/runtime-alone`, at `e7847b1126`

| What | Result |
|---|---|
| `ant clean`, `ant compileAll`, both libraries | built |
| the class check of both libraries | `new: none` |
| `compiler_tests`: near tests, 323 files | `OK (651 tests)` |
| `compiler_tests`: every expected failure with its link half, 639 files | `OK (640 tests)` |
| `one_library_tests`: near tests and every expected failure | `OK (390 tests)` |
| walk: the programs with natives | `OK (52 tests)` |
| unit tests | `RunTimeAloneJUTest` 3, `StampingJUTest` 6, `EntryJUTest` 9, `NativeTypesJUTest` 6, `TreeCheckJUTest` 18, `ComponentStoreJUTest` 26, `MethodSizeJUTest` 2, `NamingCzarJUTest`, those of the orders, every one of `runtimeSystem` and `codegen`: no failure |

### 7.7 `probe/all-errors`, at `709d14be27`

| What | Result |
|---|---|
| `ant compileAll`, both libraries | built |
| the class check of both libraries | `new: none` |
| `compiler_tests`: near tests, 323 files | `OK (651 tests)` |
| `compiler_tests`: every expected failure with its link half, 645 files, in one JVM | `OK (646 tests)`: nothing to promote |
| `one_library_tests`: near tests and every expected failure | `OK (390 tests)` |
| the test of `44db42e7f0`, run after the others, with `XXXRefusedDeclarationsAllReported` | `OK (2 tests)` |
| walk: the programs with natives | `OK (52 tests)` |
| walk: its refusals and expected failures | 379 tests, one red for a reason of its own (below) |
| unit tests | `TreeCheckJUTest` 18, `DeclarationChoiceJUTest` 4, `ComponentStoreJUTest` 26, `NeighbourCompilesJUTest` 14, `ComponentFactsJUTest` 4, `KeptChoiceJUTest` 7, `EntryJUTest` 9, `NativeTypesJUTest` 6, `RunTimeAloneJUTest` 3, `StampingJUTest` 6, `ConstraintJUTest` 4, `TypeAnalyzerJUTest` 4, `ChosenDeclarationJUTest`, `MethodSizeJUTest`, `TreeReadBackJUTest`, `STypesUtilJUTest`, those of the orders: no failure |
| the tools' own tests | `test_class_check.py`, `test_gate_beside.py`, `workflow-scenarios.js`: "problems: 0"; `test_run.py`, `test_classify.py`, `test_link_check.py`: `OK` |
| the distance | total 0, no crash |
| the checker's count | total 0, no crash, at `2330f60cc5` |
| `class-plan/compare.sh libraries` | `NEW: 0` |
| byte oracle against `ca0e55f5d1`, the first six | 16 jars of 339 differ, `FLIPS 52, caught 52`; the 24 atomic programs pass on both sides |

**The 16 jars are the ones that `runtime-alone/REPORT.md`, section 3, declares**, with the same number of classes in each: `RangeInternals` in 6 folders, 21 classes; `fortress.FortressLibrary` in 6, 2 classes; `FlatArrays` and `FlatArrays2`, 3 each; `ArrayAlgebra` and `MicroGptData`, 1 each. I compared the names and the numbers, and did not read the classes again. `probe/all-errors` changes no class file.

**The fault, repaired in `2330f60cc5`.** The checker count found no total in a scratch folder that the older tool had used. `checker-count/run.sh` keeps the folder from run to run and puts its `classes/` first on the classpath, and there still lay the older tool's patched `StaticChecker`. It empties `classes/` first now, as `distance/run.sh` does, and keeps the caches (P-211). `test_run.py` has the case. A second gate of one batch and a worker's own folder can meet this.

**The red walk test is no fault of the merge.** `NumberOpenTraitPlusBesideArrayWalk` expects a refusal that walk gives only on a run from an empty caches folder (F-269), and my run shared a filled one. Alone, from an empty folder, it passes; a second time in the same folder it fails. Both hold at `709d14be27` and at `ca0e55f5d1`.

### 7.8 `probe/place-and-form-build`, at `7e71643322`

| What | Result |
|---|---|
| `ant compileAll`, both libraries | built |
| the class check of both libraries | `new: none` |
| `compiler_tests`: near tests and every expected failure with its link half, 1,026 files, in one JVM | `OK (1423 tests)`: nothing to promote |
| `one_library_tests`: near tests and every expected failure, 196 files, in one JVM | `OK (454 tests)` |
| `library_tests` and `other_compiler_tests`: those with a native, an `import java` or a typecase | `OK (29 tests)`, `OK (21 tests)` |
| walk: the programs with natives | `OK (52 tests)` |
| unit tests, 57 classes of `compiler`, `codegen`, `runtimeSystem`, `scala_src`, `repository` and `nodes_util`, with `MethodSizeJUTest` | 56 pass, 254 tests, `JvmFlagsJUTest` by `ant testOnly`, which sets its flags. `TopLevelEnvGenJUTest` fails, `FileNotFoundException`: `build.xml` leaves it out as broken |
| `class-plan/compare.sh libraries` | `NEW: 0`, at `0ce4ff2eff` |
| the distance, and the checker's count | total 0, no crash, at `0ce4ff2eff` |
| byte oracle against `5eb87d313a` | at `0ce4ff2eff`: 129 jars of 339 differ, `FLIPS 52, caught 52`; the 24 atomic programs, the three quick checks and the two Mandelbrot programs pass on both sides |
| the libraries at `7e71643322` against `0ce4ff2eff` | 588 and 3,544 class files, none differs |
| the programs of `place-and-form/`, on both libraries | each prints what it prints on that branch, at `0ce4ff2eff`. `PairsThroughConversions` needs `7e71643322`. `TypecaseWhereItStands` needs `probe/tree-check`, so it does not compile there, and prints PASS here |

**The class files, explained.** In the prelude 36 of 588 differ from those of `5eb87d313a`, 76 methods, and 737,883 bytes become 728,783. In the one library 497 of 3,544 differ, 741 methods, and 6,170,433 bytes become 6,030,450. I counted the changed instructions method by method, in the libraries and in all jars of the oracle's runs, 1,488 pairs of classes. No class has a member more or less, or in another order. The kinds are those of `place-and-form/REPORT.md`, sections 5 and 10:

- casts that no verifier needs are gone, and values of `()` made and dropped;
- a `throw` makes its wrapper after the value;
- a statement's value is popped in each arm;
- the pedigree of an `atomic` block or a task is one `long` local;
- dead code after an expression that never returns is gone.

In one tree only: 304 small `Arrow⟦…⟧` interfaces more in the runs, which the verifier loads where a cast is gone; two second copies `…#2` of a function expression, from arms that hold an `atomic` block and have a copy that runs in line now; and `NaturalNumeral`, loaded no more in five runs. I sorted the differences by the instruction that comes or goes, and did not read the 1,488 pairs one by one.

**A fault that only the merged tree shows, repaired in `7e71643322`. `probe/tree-check` refuses a good program**: "A defect of the compiler, found in the tree that the desugaring left: TupleExpr has a type that does not fit its parts". A pair is coerced element by element. Where one element needs a coercion and the other lies below its type as it stands, as `(k, Square(k))` at `(ZZ64, Shape)` for a `ZZ32` `k`, the node had the type coerced to, and not its elements' types.

- The base runs the program, and `5eb87d313a` refuses it. The tests of section 7.7 did not show it; `place-and-form/PairsThroughConversions.fss` found it.
- `20cec825e7`, in merge 9, repairs the pair alone. Its message says that no program sees the fault, which is so only without `probe/tree-check`.
- In a tuple around such a pair, the outer tuple kept the type from before. `CoercionDesugarer` gives it its elements' types too now.
- Test: `PairInPairCoercedCompiled`, refused at `5eb87d313a`, red at `0ce4ff2eff`, and green now.
- **A run that takes `tree-check` without `place-and-form-build` has the fault.** The two repairs alone may not be enough there: they leave a pair below the type that is wanted of it, and it is `compile(e, wanted)` that makes the pair at that type. The other way is a line in the list `OPEN` of `TreeCheck`, `DESUGARED FITS TupleExpr`. I built neither.

**Two tests of other pieces.**

- `XXXRefusedDeclarationsAllReported` was red in the first run of the merge, by the false refusal of section 3, point 7. Green since.
- `ThrowInTupleCompiled` passes. `place-and-form/REPORT.md`, section 8, reports it as refused, "Do holds a type that is not in normal form". The scratch merge of that report held `probe/tree-check` as its branch has it, from before `9bdb32c7f6`, the second repair of section 7.1. There is nothing to repair.

**The dispatch methods' loads can take `Slots` now.** `place-and-form/REPORT.md`, section 7, left them until the switch had rewritten the methods. Three places write the body of a dispatch method, and each has the method's signature in hand:

| Place | Its `Slots` |
|---|---|
| `OverloadSet.writeDispatch(entry)`, a static method | `entry.slots()` |
| `OverloadSet.ForTraitOrObject.generateAnOverloadDefinitionInner` | `Slots.ofInstance` of the signature |
| `OverloadSet.generateGenericMethodBody(cg, name, sig)` | `Slots.ofStatic(sig)` |

`generateBody` and `generateCall` would take the `Slots` in place of `one_if_method_closure`, which only a comment reads, and of `firstArg()`. Not built. It should change no class file, so the byte oracle is its proof.

## 8. With run 1 of climb batch 45

Run 1 stands before run 2 on `main`, so its thirteen rungs were merged with this branch in a scratch worktree, on 24 December, 23:47 to midnight UTC. **Nothing of it is in `probe/together`, and nothing was built or run.** The rungs went onto `main`'s `a67d6e4a2a` in the manifest's order (`explorations/coordinator/CLIMB-BATCH-45.md`), then the result into this branch at `7d71c63aa4`.

**Since then** (25 December): items 1 and 3 of section 8.2 are repaired in this branch, by rung U's own text, so `run1-silent.patch` no longer applies as it stands: its two hunks on the typecase's arms and on `castFor` are in the tree. The rest of the two patches stays right. The real merge makes them again.

**With merge 9, and since run 1 has landed** (25 December). This section was not made again. What `git merge-tree` says of this branch and `main` at `8832543ed7`: conflicts in 24 files at `5eb87d313a`, in 40 with merge 9. The 16 more are `VarCodeGen.java`, `Flatten.java`, `CoercionDesugarer.scala`, `Functionals.scala` and 12 files of tests. Rungs U, V and T and `probe/place-and-form-build` close many of the same rows, each in its own form: R-1055, R-1542, R-1546, R-1706, R-1709, R-1710, R-1711 and R-1715 (`place-and-form/REPORT.md`, section 6). Not tried, and expected:

- In `CodeGen`, where the two sides differ on the cast of a value, a throw or a cell, this branch's side stands, with the tests of both.
- `castFor`'s exception (section 8.2, item 3) is needless: there is no `castFor`.
- The repair of item 2 is needless if this branch's `CoercionDesugarer` stands: it writes a union's coercion as a typecase without an `else` clause, so with no `asif`.

**In short.** Git reports nine files, and all nine are mechanical. Four more places merge without a conflict and are wrong; two of these are hard, and both lie between rung U and `probe/tree-check`. Two patches beside this report hold all of it:

    git merge --no-commit --no-ff origin/main          # once run 1 has landed
    git rm ProjectFortress/compiler_tests/{OverloadedFnValueReturned,ResultAtSubtypeArrowReturned}Link.test
    # in the files with conflicts, the marker lines are cut to "<<<<<<< ours" and ">>>>>>> theirs", as the patch has them
    git apply explorations/perf-probes/together/run1-conflicts.patch
    git apply explorations/perf-probes/together/run1-silent.patch          # a commit of its own

Both were tried again on a fresh merge: the first gives the scratch tree file for file, and both apply on the thirteen as they stood at 23:57 UTC. What the gather adds to run 1 can still move them.

**The commits read.** N `fb06523aca`, B `45ffd5225c`, D `78f4b1e2ac`, O `9141e81c5a`, C `81f0c13d3f`, H `47bb3f6963`, V `62a854d0f7`, U `39d81994d5`, T `a29db1966d`, X `f64ae6cd99`, Q `87c4ead847`, L `046492f5a6`, F `994c12501e`. T and Q moved while this was made (from `344043584b` and `abf3f5864b`); their new commits were read and merged too, and change no line below.

### 8.1 What git reports

Among the rungs themselves there is one conflict, N with O, two imports of `nativeHelpers/stringOps.java`: both stay. No rung conflicts with `probe/tree-check`; D, C, H, T, X, Q and L conflict with no piece.

| Place | Between | What to take, and why |
|---|---|---|
| `OverloadSet.java`, 3 places | N, `entry` | `entry`'s deletion. N only spelled the brackets of names there that `entry` no longer builds |
| `CodeGen.openedSizeCall`, the template's name | N, `entry` | `entry`'s call with N's `CompiledName.TEMPLATE_ARGUMENTS` |
| `CodeGen.initializeInitMethod` | V, `entry` | `entry`'s signature, which takes the descriptor; V's body, which puts the parameters into the method's scope (R-1055) |
| `CodeGen`, `dumpMethodChaining` and `inWrittenOrder` | O, the switch | the switch's deletion. O gave the comparison there its one order of places; the plan reads its declarations through `CodeGen.byPlace`, which has that order |
| `CodeGen`, the bodies of a function, a local function and a function expression | U, `one-evaluator` | `evalFor(body, declared)`. Both repair R-1719 and R-1422 at the same three lines. `evalFor` also takes a body that is an overloaded function's bare name, which U's `castResult` does not |
| `CodeGen`, the task of a forked argument | B, `one-evaluator` | both: B's method `body`, protected, without `setTask`; inside it the evaluator's `pushFor(x, taken)`. It is `generateTaskBody` now, which `one-evaluator/REPORT.md`, section 2.4, calls `generateTaskCompute` |
| `FortressMethodAdapter.java` | F, `native-node` | `native-node`'s `Position`, with F's message, which names the method and its class. Without it F's test `XXXJavaImportOwnClassType` fails |
| `link-check/known.tsv` | `main`, the switch | every deletion of both sides: R-1603, and R-1623, R-1695, R-1696, R-1697, R-1495 |
| `OverloadedFnValueReturned.fss` | U, `one-evaluator` | the evaluator's program, which holds U's case, with U's sentence, which says the rule rightly; its `Link.test` goes |
| `ResultAtSubtypeArrowReturned.fss` | U, `one-evaluator` | U's program and the evaluator's one case that it lacks, a function expression's tuple; its `Link.test` goes |
| `ThrowInTupleCompiled.fss` | V, `one-evaluator` | the cases of both |

**If run 2 takes `entry`, `tree-check` and `native-node` alone** (`97424a59ac`), git reports three files, `OverloadSet.java`, `CodeGen.java` and `FortressMethodAdapter.java`, with the resolutions above.

### 8.2 What git does not show

**1. A typecase's arms are left at their own types (U with `tree-check`). Hard.** A function and a tuple implement the interface of their own type alone, so an arm of another type has to be cast. Rung U casts the arms of `if`, `try` and `label` so (`castResult`), and leaves `forTypecase` alone. It can, because `main` gives a typecase the raw union of its arms' types: that differs from every declared type, so the cast outside always came. `tree-check` gives it the join, which is right, and then the type outside is often equal and no cast comes. The value is still the narrower function or tuple, and a call or a taking apart ends in `IncompatibleClassChangeError`.

- *Taken:* `castResult` for the typecase's arms too, two lines of `forTypecase`.
- *How it shows:* with the three pieces alone, U's own case `byType` of `ResultAtSubtypeArrowReturned` should die. With all five it passes, since `evalFor` casts a function's result in any case, and hides the fault. Two programs show it there: `XXXTypecaseTupleClauseTakenApart`, and an arrow case that no test has yet, a typecase of `f: Any -> ZZ32` and `g: ZZ32 -> ZZ32` that is called where it stands, or is an arm of an `if`.
- *A trap for the gather:* `XXXTypecaseTupleClauseTakenApart` pins a refusal by the checker, which the join ends. It turns red without this repair too, and must not be promoted on the compile alone: its run has to print PASS.

**2. The tree check refuses a union's coercion (U with `tree-check`). Hard, since it stops good programs.** U writes the coercion of a union as a typecase whose `else` reads the value as `u asif C`, C the union's last type. `TreeCheck` asks that the value of an `asif` have a type below the one named, and the union is above it. So every program with such a coercion would stop with a compiler bug, U's test `TypecaseClauseCoercedCompiled` first.

- *Taken:* after the desugaring, `TreeCheck` accepts an `asif` whose value has a union type with the named type among its members. The program's own `asif`s are all asked after the type check, so nothing goes unasked.
- *Not taken:* a line in the check's list `OPEN`. It would let every wrong `asif` through after the desugaring.

**3. One rule for the cast, written twice (U with `one-evaluator`).** `castFor` always casts to an arrow or a tuple type. `castResult` casts where the two types have different classes, and never to a type that names a numeral's own type, since no value has that class (U's skeptic, `dc34c8e0d8`). With `evalFor` taken for the three bodies, U's exception is lost there. The program: a function without a declared result type whose body is `if k = 1 then (Disc, 1) else (s, 1) end`, its result handed to a parameter of type `Any`.

- *Taken:* the exception goes into `castFor`.
- *Left open:* to make the two one. Once item 1 stands, each arm leaves its value at the whole expression's type, so `castFor` could cast by the classes as well, and `makesTupleOf` could go. That changes class files at many places, so it needs a rung of its own with the byte oracle.

**4. Readers of names beside the one reader (N with four pieces).** N makes `CompiledName` the one reader and writer of compiled names (P-204). The pieces, cut before it, spell brackets by hand in `Entry.templateClass`, `OverloadSet.emitPlainElementsInstanceOf`, `CodeGen.objectArrow`, `ArrowRTTI.Intersection.className` and `ClassPlanComparison.closureClass`. All five give the same names as before, so nothing breaks. *Taken:* each asks N's functions, and the comparison's own bracket matcher goes.

### 8.3 Tests and rows that both sides touch

| What | On the merged tree |
|---|---|
| R-1719, R-1422 (U, `one-evaluator`), R-1707 (V, `one-evaluator`: the same line of `NodeComparator`) | each closes once, with the merged tests above |
| rung L's new row NEW-L-8 and `XXXGenericOverloadedValueAtWritten` | the defect of R-1489, which `entry` repairs: its `OverloadedGenericFnValue` calls such a value with one and with two arguments, L's test with none and with one. Should pass: then a plain test, and the row closes with it |
| U's new row NEW-U-1 and `XXXTypecaseTupleClauseTakenApart` | should close by `tree-check` and item 1 |
| `XXXTypecaseNameTupleBranches`, `XXXTypecaseNameTupleIntersection` | `tree-check` changed both and T changed the rule for a clause's name (`Misc.met`): run again |
| `XXXJavaImportBesideOtherPackage` (F) | reads an error of the import, in code that `native-node` changed: run |
| V's tests of a lone `()` or pair parameter | the plan and the evaluator now make those calls: run all, `VoidParameterDispatchCompiled` and `GenericMethodVoidParameterCompiled` first |

### 8.4 Looked at, and found to agree

- **Names.** No name that one side deletes is used by the other after the resolutions. The search was first shown to find a known break, `evalArg` of section 3.
- **Tree nodes.** `entry` changes the fields of `MethodInvocation` and `FieldRef`. No rung adds a pattern or a constructor of either.
- **Class names.** The switch's `$UnexportedMethods` interfaces and `entry`'s template classes have forms that N's `CompiledName` reads as what they are.
- **Switches.** C refuses a switch that its lists do not hold. The pieces add none that is read that way; `fortress.class.plan` is a system property.
- **Refused names.** Q refuses a parameter named twice, a getter's naked name, and a member named as a size parameter of its type. A search of the 127 Fortress files that the pieces add or change finds no such place. It finds names by patterns, so a build decides.
- **H's test** of the integer helpers reads the parser's tree, which `native-node` leaves as the source has it.
- **The build.** With C in the tree, the build removes the classes of a deleted source itself (`useful/BuildSweep.java`), so the `ant clean` of section 1 should no longer be needed. The first build shows it: no `BuiltinPrimitiveRewriter` class may be left.

