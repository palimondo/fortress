# The finished branches of the probe session, together

`probe/together` merges the finished branches of the probe session into one tree, to build it and to test them together. It is cut from `main`'s `edd573470`, which each of them holds.

**On `main` with run 1 of climb batch 45 the pieces are `probe/together-45b`**, one commit for each: section 8 has the commits, and what a run needs to take them. Sections 1 to 7 are of `probe/together`: what each piece needed beside the others, and what the runs showed there. Its trial holds, after small repairs that name their pieces.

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

**Why this order.** `probe/entry` is in every conflict, so it goes first, and each later merge resolves its own conflicts with it once. The next two change few class files by their own reports (6 jars of 339, and none), the last two change many on purpose (107 and 143). So a run that stops early has the least to explain. One order is not free: the switch's patch fits a tree that holds `probe/entry` and not yet `probe/one-evaluator`.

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

`probe/entry`'s `intersection-erasure.patch` is never applied: `probe/runtime-alone` holds what replaced it.

**The build after it.** `probe/native-node` deletes a Java source, `compiler/BuiltinPrimitiveRewriter.java`, `probe/runtime-alone` moves sources, and `ant compileAll` keeps the class files of a deleted source (R-1680). So it is `ant clean` once, `ant compileAll`, then `explorations/coordinator/tools/library-build.sh` for both libraries.

**A repair goes with its piece.** A run that takes the pieces one by one puts each repair of the table into the commit of the piece that it names. `bd06c68971` is needless once `probe/all-errors` is in, which deletes the patched copy that it mends. A run that stops before `probe/all-errors` needs it.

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

`probe/place-and-form-build` has merged `probe/entry` and `probe/one-evaluator` too (`ca17721b5d` and later). Its two forms of `overloadedValue` agree with those here. Then it goes on: each expression visitor returns what it left. So when it joins, `forNativeOperation` (merge 3), `forTypecase` (merge 2) and the switch's edits of `CodeGen` have to take that form.

## 3. What git does not show

Five pairs merge without a conflict, or beside the conflicts, and still need an edit.

1. **`tree-check` with `entry`** does not compile, on three lines of `TreeCheck.java`: `probe/entry` gives a field read and a method call one field for the chosen declaration. Section 8 of that branch's report has the three lines. In merge 2.
2. **`native-node` with `one-evaluator`** does not compile, and no report of the two says so: `CodeGen.forNativeOperation` calls `evalArg` and saves `paramCount`, which `probe/one-evaluator` deletes. It asks `evalFor` for each argument now. That is the one rule by which every other argument is cast. `evalArg`'s cases for a varargs domain, for `()` and for a tuple cannot come up there: a helper's argument has the type of a row of `NativeTypes`, and the one row of `()` is a Java method's result. In merge 5.
3. **`tree-check` with `native-node`** compiles, and leaves a hole: the check refuses a call without its chosen declaration, and does not know the new node, which holds a chosen Java method. `TreeCheck.forNativeOperationOnly` asks for the method, and that it takes as many arguments as the operation has. `TreeCheckJUTest.testANativeOperationWithoutItsJavaMethod` is its test. In `dd103490b7`.
4. **`runtime-alone` with the switch** does not compile: `ClassPlanComparison` calls `ManglingClassWriter.classFile`, which lies in `runtimeSystem` now. The method is public, and the class is imported from there. In merge 7, by the script.
5. **`all-errors` with `one-evaluator`** compiles, and refuses too much. `CodeGen.fieldsAlone` generates the other fields of an object after one is refused, and did so with `init.accept(g)`. There an overloaded function's name has no type that receives it, so a right field would be refused beside the wrong one. It asks `evalFor` with the field's type now, as the constructor does. In merge 8. `XXXOverloadedNameBesideRefusedField` (`44db42e7f0`) is its test: with `init.accept(g)` it shows two refusals, now one.

**One simplification is open.** `StaticChecker.Check.noneOpen` asks `assertAfterTypeChecking` for an answer and then calls `bug`. Since `probe/tree-check` the function throws by itself, so the call alone is enough. Left as it is.

## 4. Rows that two branches repair

| Row | What stands |
|---|---|
| R-1696, the table of an imported trait's generic method | The switch's. It asks for the declaration as its own trait has it, so it covers a generic trait too (R-1354). `probe/entry`'s lines and its test stay: they change nothing then, and answer right whoever asks (`class-plan/REPORT.md`, "With `probe/entry`") |
| R-1354 | The switch closes it. It was step 3b of `probe/entry`'s design, still open there: a rung for that design must not build it again |
| R-724 | The switch closes it. `probe/entry` lists one more form of it as open, two generic functional methods in one type: it runs and answers right on the merged tree |
| R-1420 | No overlap: `probe/entry` closes the half on different numbers of arguments, `probe/one-evaluator` the half where a declared arrow type receives the name. A generic or a varargs declaration beside another is still refused |

No `.test` file is changed by two branches. Together they add or change 106: 93 in `compiler_tests`, 11 in `one_library_tests`, 2 in `tests`.

## 5. A run that takes some of the branches

- **A run of the first branches of the table** merges the commit of the last that it wants.
- **Any other choice with `probe/entry`** starts with `probe/entry` and takes the rest in the table's order, each with the command of section 1.
  - `entry` with `native-node`: the three generated files are `git checkout 97424a59ac -- <the files>`, since only these two branches change them.
  - `entry` with the switch: the patch, before `probe/one-evaluator`. After it, the patch does not apply (tried).
  - `entry` with `one-evaluator`: `evaluator-onto-entry.py` with `probe/entry` in the tree, or `one-evaluator/gather-with-entry.py` the other way round. The first takes a tree with or without `probe/native-node`.
- **A choice without `probe/entry`** merges without a conflict. `native-node` with `one-evaluator` then still needs `forNativeOperation` as `dd97fa6001` has it.
- **`tree-check` with `native-node`** takes the edit of `dd103490b7`: `git cherry-pick`.
- **`native-node`** in any choice needs the `ant clean` of section 1.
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

The second fault also stopped `probe/one-evaluator`'s own `ThrowInTupleCompiled`, which is how it was found. No test of the tree and none of the pieces had shown it on programs that the base runs. **A run that takes `tree-check` needs both repairs.**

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

It has not run with the second repair, `9bdb32c7f6`. The third tree of `probe/together-45b` has it (section 8.4).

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

**For `probe/place-and-form-build`.** `all-errors/REPORT.md`, section 6, names five conflicts in `CodeGen` with it. `fieldsAlone` must then compile the field's value with that branch's method, for the field's type, which no conflict shows.

## 8. `probe/together-45b`: the pieces on `main`, with run 1 of climb batch 45

`probe/together-45b` is cut from `main`'s `8832543ed7`, where run 1 has landed. Each piece is one commit there: its merge commit of section 1, brought over with `git cherry-pick -m 1`, with every repair that names the piece inside it. Run 2 takes the branch up to the commit of the last piece that it wants. Sections 1 to 7 are of `probe/together`, which stands before run 1.

| | Commit | Piece | Repairs of section 1 inside it | Files, lines |
|---|---|---|---|---|
| 1 | `0ac013841c` | `probe/entry` | | 98, +2980 −2402 |
| 2 | `3995575f95` | `probe/tree-check` | `d6866dea77`, `9bdb32c7f6` | 31, +2703 −45 |
| 3 | `efa1d03e36` | `probe/native-node` | `dd103490b7` | 124, +4884 −973 |
| 4 | `f186e6da3a` | `probe/class-plan-switch` | | 147, +4563 −1520 |
| 5 | `25f4d5a53c` | `probe/one-evaluator` | `0dddd369ea`, `413f1be708` | 40, +1668 −605 |

`bd06c68971` is left out: `main`'s `fada6b320c` makes the same edit of the distance tool. The build needs no `ant clean`: since rung C it removes the classes of a deleted source itself, and no `BuiltinPrimitiveRewriter` class was left.

### 8.1 What git reports

| Piece | Place | What stands, and why |
|---|---|---|
| 1 | `OverloadSet.java`, 3 places | the piece's deletion. Rung N had spelled the brackets of names there that are no longer built |
| | `CodeGen.openedSizeCall` | the piece's call, with N's `CompiledName.TEMPLATE_ARGUMENTS` |
| | `CodeGen.initializeInitMethod` | the piece's signature, which takes the descriptor; rung V's body, which puts the parameters into the method's scope (R-1055) |
| 3 | `FortressMethodAdapter.java` | the piece's `Position`, with rung F's message, which names the method and its class |
| 4 | `CodeGen`, `dumpMethodChaining` and `inWrittenOrder` | the switch's deletion. Rung O gave the comparison there its one order of places; the plan reads its declarations through `CodeGen.byPlace`, which has that order |
| | `link-check/known.tsv` | every deletion of both sides |
| 5 | `CodeGen`, the bodies of a function, a local function and a function expression | `evalFor(body, declared)`. Rung U repaired R-1719 and R-1422 at the same three lines with `castResult`, which does not take a body that is an overloaded function's bare name |
| | `CodeGen`, the task of a forked argument | rung B's method for the body, and in it the evaluator's `pushFor(x, taken)` |
| | `OverloadedFnValueReturned`, `ResultAtSubtypeArrowReturned`, `ThrowInTupleCompiled` | the cases of both sides; the `Link.test` of the first two goes |

### 8.2 What git does not show

1. **A typecase's arms (rung U with piece 2).** U casts the arms of `if`, `try` and `label` to the whole expression's type (`castResult`) and left `forTypecase` alone, since `main` gave a typecase the raw union of its arms' types, and then a cast outside always came. The piece gives it their join, and that cast often no longer comes. So `forTypecase` calls `castResult` too. This is `d6866dea77` in U's words.
2. **The coercion of a union (U with piece 2).** U writes it as a typecase whose `else` reads the value as `u asif C`, C the union's last type. The tree check asks that the value of an `asif` have a type below the one named, and the union is above it. Every program with such a coercion would be refused, U's `TypecaseClauseCoercedCompiled` first. After the desugaring, `TreeCheck` now accepts an `asif` whose value has a union type with the named type among its members. A program's own `asif`s are asked before it, after the type check, so none goes unasked.
3. **A written tuple in a join (rungs U and T, `54de154455`, with piece 2).** `Functionals.joinInto` now types a written tuple among the results of a join at the join's type, which can be above the types of its parts. The tree check asked that the tuple's type fit its parts, and refused two of run 1's good programs, `TupleBranchesWiderBesideNumeral` and `TupleBranchesWiderElement`. The code generator makes the tuple at its own type and casts each part to its element, so `TreeCheck` accepts a tuple type of the same size whose elements are above the parts' types. `TreeCheckJUTest.testATupleAboveOrBelowItsParts` is its test. The trial merge with the rungs did not show this, since the commit came later.
4. **Readers of names beside the one reader (N with pieces 1 and 4).** The pieces spelled brackets by hand in `Entry.templateClass`, `OverloadSet.emitPlainElementsInstanceOf`, `CodeGen.objectArrow`, `ArrowRTTI.Intersection.className` and `ClassPlanComparison.closureClass`. Each asks N's `CompiledName` now (P-204). The names are the same.
5. **A test of run 1 that the switch refuses earlier.** `XXXOneLibraryVarargsMethodBesideGeneric` (R-1792) has an object with a generic method `m[\T\](x: T)` beside `m(xs: ZZ32...)`. Its class failed its verification when it was loaded. The switch refuses the object at compile, by the rule that it has for every such pair, "Can't compile a varargs method beside another of its name with as many parameters yet". The test expects that now, and its `Link.test` goes. The defect stays.

**One simplification is open**, in piece 5: `castFor` and rung U's `castResult` are two rules for one cast. Each arm leaves its value at the whole expression's type now, so `castFor` could decide by the classes as `castResult` does. That changes class files at many places, so it needs a rung of its own with the byte oracle.

### 8.3 Rows, for the record's writer

| Row | What to write |
|---|---|
| R-1782 | closes with piece 1. Rung L's expected failure is the plain test `GenericOverloadedValueAtWritten` now |
| R-1765 | closes with piece 2. Rung U's expected failure is the plain test `TypecaseTupleClauseTakenApart` now |
| R-1792 | stays open with piece 4, with a new claim: refused at compile, with the message above, in place of the `VerifyError` |
| R-1719, R-1422, R-1707 | closed by run 1. The reports of the pieces close them too: once is enough |

### 8.4 The runs of the five

**The third tree, `efa1d03e36`**, holds:

| What | Result |
|---|---|
| `ant compileAll`, both libraries, the class check of both | built; `new: none` |
| `compiler_tests`: near tests, 373 files | `OK (743 tests)` |
| `compiler_tests`: every expected failure with its link half, 667 files, in one JVM | `OK (668 tests)` |
| `one_library_tests`: near tests and every expected failure, 203 files, in one JVM | `OK (453 tests)` |
| `TreeCheckJUTest` | 19, no failure |
| walk: the programs with natives, and those that either side changed | `OK (88 tests)` |
| eleven more classes of unit tests, `NativeTypesJUTest`, `EntryJUTest`, `CompiledNameJUTest` and `ComponentStoreJUTest` among them | no failure |
| the distance and the checker's count | total 0, no crash |

The last three rows ran at the tree without point 3 of section 8.2, and not again. That point changes `TreeCheck.java` and its unit test alone.

**The last tree.** The runs were made at `dd417f55b5`. It differs from `25f4d5a53c` in the two test files of point 5 of section 8.2 alone.

| What | Result |
|---|---|
| `ant compileAll`, both libraries, the class check of both | built; `new: none` |
| `compiler_tests`: near tests, 412 files | `OK (814 tests)` |
| `compiler_tests`: every expected failure with its link half, 656 files, in one JVM | `OK (657 tests)`: nothing to promote |
| `one_library_tests`: near tests and every expected failure, 205 files, in one JVM | 459 tests, one failure: the test of point 5 of section 8.2, as run 1 wrote it. At `25f4d5a53c` it passes, with the two others of its rule: `OK (5 tests)` |
| walk: the programs with natives, and those that either side changed | `OK (89 tests)` |
| unit tests, 18 classes | no failure |
| the distance and the checker's count | total 0, no crash |
| `test_run.py`, `test_classify.py`, `test_link_check.py`, `test_gate_beside.py`, `workflow-scenarios.js` | `OK`, "problems: 0" |
| `class-plan/compare.sh`, the libraries and the rows | `NEW: 0` |
| byte oracle against a build of `8832543ed7` | 149 jars of 339 differ, `FLIPS 52, caught 52`; the 24 atomic programs, the three quick checks and the two Mandelbrot programs pass on both sides |

**The class files.** The 149 jars are the same ones as in section 7.2, by name. In 138 of them the numbers of differing and of added classes are the same too. In the one library's `FortressLibrary` six classes fewer differ, 419 for 425, and in each run's stamped classes one fewer. I take that to be rung U's casts, which `main` has now, but did not read the classes. So run 1 brings no difference of its own to the pieces.

**Not built:** the trees after pieces 1, 2 and 4. No whole suite and no gate ran, and nothing was timed.

### 8.5 The same tree as one merge

`main`'s `8832543ed7` was also merged into `probe/together` at the end of the five (`413f1be708`), in a scratch worktree with the same resolutions. The tree after piece 5 equals it, but for:

- point 3 of section 8.2: `TreeCheck.java`, its unit test, and a sentence of `tree-check/REPORT.md`;
- the tests of R-1782, R-1765 and R-1792;
- this folder.

### 8.6 The three later pieces

On top of the five and of this report, in the same way:

| | Commit | Piece | Repairs of section 1 inside it | Files, lines |
|---|---|---|---|---|
| 6 | `7951b29f66` | `probe/class-check-gate` | | 23, +777 −57 |
| 7 | `1cc16c26d2` | `probe/runtime-alone` | | 59, +1151 −265 |
| 8 | `fc96368f8e` | `probe/all-errors` | `2330f60cc5`, `44db42e7f0` | 78, +2280 −1929 |

**6. `probe/class-check-gate`.** Run 1's rung C changed the gate too, so git reports seven files. Six keep the text or the checks of both sides: `gate.md`, `repair.md`, `climb-batch-workflow.md`, `gate-beside.sh`, `test_gate_beside.py` and `suite-compiled/README.md`. In the seventh, `known.tsv`, R-1507 comes and R-498 goes, as the piece's report has it. Two things git does not show:

- **Step 7 of the gate keeps its programs elsewhere now.** It compiles them all into one caches folder, `<library>/root/ladder-caches`, and the class check looked for one folder for each program under `compiled/files`. The part `step7` would have been red in every gate, with NOT CHECKED. It reads the new folder now, and its test builds that one.
- **A gate can run some of its steps alone after a repair.** The class check has no entry of its own in that list. Each of its parts goes with the step whose classes it reads: `suites` with `testFast`, `models` with `microgpt-compiled`, `step7` with `suite-compiled`. `gate-beside.sh` starts the part `models` whenever `microgpt-compiled` runs, and the texts for the judge and the gate say the rest.

**7. `probe/runtime-alone`.** The conflicts are in five files, all with rung N's reader of names.

| Place | What stands, and why |
|---|---|
| `Naming.java` | N's one method that translates a descriptor, `mangleMethodSignature`. The union was erased there; the intersection is erased beside it, the piece's repair of R-1421 |
| `InstantiatingClassloader.generalizedCastTo` | N's switch over the kinds of name, with the intersection beside the union |
| `InstantiatingClassloader`, the older readers of names | N's deletion |
| `MethodInstantiater` | N's constructor with the piece's `Stamping.ClassFiles`. Whether a class is an interface is read from its file, and the file's name is N's `CompiledName.template()`; the piece's own way to it used a method that N deleted |
| `ManglingClassWriter`, `ClassPlanComparison` | the imports |

`Stamping.ClassFiles.xlationFor` takes a `CompiledName`, as the class loader's method does. `CompiledNameJUTest` names `SignatureParser` at its new place.

One break shows only when the class check runs: `LinkCheck.java` used a constant that rung N had taken away from it, so the tool did not compile and every part of the check would have been red. It asks `Naming` for the brackets now.

**8. `probe/all-errors`.** `distance/add-patch.py` goes, as in section 2. `judge-tree.md`, `repair.md` and `climb-batch-workflow.js` keep `main`'s text on the steps that run again, without its sentences on `stages-fit.sh`, which the piece deletes with the copies that it asked about. `GraphRepository.java` has the imports of both sides. A comment of `workflow-scenarios.js` no longer speaks of a stale copy. The other sources that both change (`Shell`, `ExportChecker`, `VarianceChecker`, `DeclarationChoice`, `Functionals`) merge without a conflict, and hold every line that `main` had changed in them.

### 8.7 The runs of the three

The tree with all eight was built and tested; the trees after 6 and after 7 were not built. The runs were made before the edit of `LinkCheck.java` and before this report. Apart from those two the tree is that of `fc96368f8e`. What uses `LinkCheck.java` ran again after the edit.

| What | Result |
|---|---|
| `ant clean`, `ant compileAll`, both libraries | built |
| `compiler_tests`: near tests, 417 files | `OK (822 tests)` |
| `compiler_tests`: every expected failure with its link half, 659 files, in one JVM | `OK (660 tests)`: nothing to promote |
| `one_library_tests`: near tests and every expected failure, 205 files, in one JVM | `OK (460 tests)` |
| walk: the programs with natives, and those that either side changed | `OK (89 tests)` |
| walk: its refusals and expected failures | `OK (388 tests)` |
| unit tests, 24 classes, `RunTimeAloneJUTest`, `StampingJUTest`, `ComponentStoreJUTest`, `NeighbourCompilesJUTest` and `KeptChoiceJUTest` among them | no failure |
| the distance and the checker's count | total 0, no crash |
| `test_run.py`, `test_classify.py`, `test_link_check.py`, `test_class_check.py`, `test_gate_beside.py`, `suite-compiled/test_library.py`, `workflow-scenarios.js` | `OK`, "problems: 0" |
| `class-plan/compare.sh`, the libraries and the rows | `NEW: 0` |
| byte oracle against the tree of the five | 16 jars of 339 differ, `FLIPS 52, caught 52`; the 24 atomic programs pass on both sides |

**The 16 jars** are those of section 7.7, with the same number of classes in each. They are the ones that `runtime-alone/REPORT.md`, section 3, declares.

**The class check on a real run of step 7.** Five programs of the gate's list, three on the one library and two on the prelude, went through `suite-compiled/run.sh` with `SUITE_KEEP=1` and then through `class-check.py`, part `step7`. It read 2,430 and 545 classes, the libraries' among them, and found nothing new. The parts `suites` and `models` have run only in their own tests, on classes made by hand.

**In the tree's own caches of the prelude the class check then shows two cases,** `CacheParts` and `NbTakenHelper`. They are the unit tests' own classes, as in section 7.4.

**Nothing of the two sides is lost.** `main` was merged into the end of `probe/together` by `git merge-tree`, without resolving anything. That tree differs from `fc96368f8e` in the files with conflicts, and in 25 others. Each of the 25 is an edit of this section or its report.

### 8.8 `probe/facts-fields`, on the eight

| | Commit | Piece | Repairs of another piece inside it | Files, lines |
|---|---|---|---|---|
| 9 | `6bd702aab7` | `probe/facts-fields`, `06747a501c` | | 43, +1895 −352 |

It closes R-1610 and brings two draft rows and changes of FACTS: `../facts-fields/REPORT.md`, section 8.

**What git reports**, five files:

| Place | What stands, and why |
|---|---|
| `ManglingClassWriter.java` | `probe/runtime-alone`'s place, `runtimeSystem/`, and its open methods; the piece's text of the registry. `stampedHeader`, for which rung N had written its reader of names, goes with the other code that opened the jars of components |
| `CodeGen.forTraitDecl` | the switch's `interfaceWriter`, which takes the class's header from its caller now, and the piece's `TypeClasses`, which decides that header |
| `CodeGenerationPhase.java` | the imports of both sides |
| `MainWrapper.java` | `probe/runtime-alone`'s start, without its line on `componentClasses`: the names of the components to initialize come from the check of the parts |
| `GraphRepository.fingerprint` | the tree's text, unchanged. The piece's edit there is not needed: point 1 below |

**What git does not show:**

1. **Which Java classes have a wrapper (with `probe/native-node`).** A caches folder has one wrapper for a Java class, so code that names it is good only while that wrapper is this build's. The piece asked this of every Java class in the fingerprint. `probe/native-node` adds the helpers that a component names in a string, and a comment can hold such a name too. No compile writes a wrapper for a class that only a comment names. Built that way, each compile of such a program made its code again: `ProgramPartsJUTest.testAHelperThatAStringNames`, "the date of its code after a compile of the same expected:<…07:52:55.828…> but was:<…07:52:56.688…>". Now the code itself says it: the list of classes beside it names each wrapper that it calls, also those of helpers that no source names. `ComponentCode.has` asks for these. The same test then finds the code made, and made again where the wrapper's note is another version's. A run refuses a wrapper without a note too.
2. **The interface of a trait's unexported methods (with the switch).** It is one more class that `forTraitDecl` writes, and `TypeClasses` gives its header. It is not published, since no other component names it, and `ComponentFactsJUTest` says that it stands above its own component's class alone.
3. **Readers of names beside the one reader (with rung N).** `TypeClasses` took a class's own component out of a name by a pattern over the brackets. It asks `CompiledName.withStems` now (P-204).
4. **`ClassPlanComparison`** read class files through a method that the piece deletes. It calls `ManglingClassWriter.file`.
5. **A test of run 1 counted on empty caches.** `ComponentStoreJUTest.testACheckWithASwitchTurnedDoesItsWork` counts the trees that a check makes. A build empties no folder now, so on the second run in a tree it found those of the first: "round 0 expected:<1> but was:<4>". It forgets them first, as the other tests of the class do.
6. **The class check reads whatever a folder names (with `probe/class-check-gate`).** A second gate in one tree, after a repair, would have read what the first gate's atomic runs had compiled, with the repaired library beside it, and could have named calls that only old code makes. `library-build.sh` takes the names of another build's code, and its wrappers, out of the tree's two folders once it has made the libraries. `test_library_build.py` has the case.

**What run 1 did to the caches stands beside the piece without a conflict.** The switches in the fingerprint (`ProjectProperties.switchesSet`) make an entry's name finer. `BuildSweep`, which removes the classes of a deleted source, runs where the property `sources.unchanged` is not set, and the target `readStamps` still sets it. `seed-worktree.sh` has run 1's first lines and the piece's text on F-404.

### 8.9 The runs of `probe/facts-fields`

The runs were made at the piece's commit without point 6 of section 8.8. That point changes `library-build.sh` and its test alone, and what uses them ran after it.

| What | Result |
|---|---|
| `ant compileAll`, both libraries | built |
| the class check of both | the one library `new: none`; the prelude the two cases of section 8.7, which are the unit tests' own classes |
| `compiler_tests`: near tests, 418 files | `OK (824 tests)` |
| `compiler_tests`: every expected failure with its link half, 659 files, in one JVM | `OK (660 tests)`: nothing to promote |
| `one_library_tests`: near tests and every expected failure, 205 files, in one JVM | `OK (460 tests)` |
| walk: the programs with natives, and those that either side changed | `OK (89 tests)` |
| unit tests, 21 classes: `ProgramPartsJUTest`, `ComponentFactsJUTest`, `ComponentStoreJUTest`, `NeighbourCompilesJUTest`, `KeptChoiceJUTest`, `TreeReadBackJUTest`, `SiblingFolderJUTest`, `RunTimeAloneJUTest`, `StampingJUTest`, `CompiledNameJUTest`, `NativeTypesJUTest`, `EntryJUTest`, `TreeCheckJUTest` and `MethodSizeJUTest` among them | no failure |
| `ProgramPartsJUTest` on the one library | `OK (6 tests)` |
| the distance and the checker's count | total 0, no crash |
| `test_run.py`, `test_classify.py`, `test_link_check.py`, `test_class_check.py`, `test_gate_beside.py`, `suite-compiled/test_library.py`, `workflow-scenarios.js`; after point 6 `test_library_build.py` | `OK`, "problems: 0" |
| `class-plan/compare.sh`, the libraries and the rows | `NEW: 0` |
| byte oracle against a build of the eight | 5 jars of 339 differ, `FLIPS 52, caught 52`; the 24 atomic programs and the three quick checks pass on both sides |

**The 5 jars** are the stamped classes of `AlsoArmThrowsJoinsCompiled`, `AtomicThrowRevertsCompiled`, `AtomicTopLevelObjectVar`, `atomic0` and `atomic1`, as `facts-fields/REPORT.md`, section 5, declares. No class in them differs. Each has two classes more, where it had one more on the branch: `CompilerAlgebra.Equality` at `CompilerLibrary.GeneratorZZ32`, and now also at `RR32`. The cause is the same: the class of `CompilerLibrary` is initialized before `run`, in programs that name it and do not use it. On this tree a program that uses it, as `atomic2`, has both classes on either side.

**The wrappers.** After the runs, each wrapper that this build's code names in the two caches folders has its note, 21 and 22 of them. No test's output has the message of a refused run.

**Not run:** a whole suite, a gate, and any timing.

### 8.10 `probe/place-and-form`, on the nine

| | Commit | Piece | Repairs of another piece inside it | Files, lines |
|---|---|---|---|---|
| 10 | `58288664f0` | `probe/place-and-form`, `cde8a49d99` | | 69, +2759 −1085 |

It is merge 9 of `probe/together` (`0ce4ff2eff`), brought over with `git cherry-pick -m 1`, with the test of `7e71643322`. That merge's own report is section 7.8 of this file on `probe/together`, at `5c396c3ef5`. The piece's report is `../place-and-form/REPORT.md`.

**What git reports.** Seven sources and the tests of six programs. The piece replaces the methods in which run 1's rungs U, V and T made their repairs, so for each row one repair stays:

| Rows, or place | What stands, and why |
|---|---|
| the casts of a branch, of a `try`'s and a `label`'s value, of a function's result, of a `throw` (rung U: R-1715, R-1719, R-1422, R-1542, R-1707) | this piece's. Each expression says what it left (`Left`), and `Conversion.convert` alone decides the cast to what is wanted. `castResult` and `needsCastTo` are gone |
| the answer of a dispatch method's arm (rung U, `armResultIsCastToRange`) | this piece's `armAnswers`, the same `convert` |
| a parameter of type `()`, an object's one parameter that is a tuple or `()` (rung V: R-1055, R-1706, R-1709, R-1710) | rung V's. It binds the parameters in the scope of the init method, for every kind of parameter list. The piece bound them later, and needed an edit of `probe/all-errors`' refusal of the fields for it. That edit is gone too |
| the coercion of a union's value (rung U: R-1711) | this piece's `typecase`, with a clause for each member and no `asif` |
| the numerals in the tuples of a join (rung T: R-1714, R-1546) | rung T's `meetingByPosition` and `tupleJoin`. The piece only refused such a union, or left out the cast |
| `Flatten.parameters`, `Naming.isNumeralType`, `InstantiatingClassloader.pushParamsNotSelf` | rung N's readers of names, `Naming.descriptorTypes` and `CompiledName`, inside the piece's functions. `pushParamsNotSelf` is deleted, with its last caller |
| the comment of `runArmInLine` | rung B's `BaseTask.compute`, by name |
| `ArrowCoercionThunk`, `GenericMethodVoidParameterCompiled`, `ObjectTupleValueParameterCompiled`, `ObjectVoidValueParameterCompiled`, `VoidParameterReadCompiled` | run 1's, which hold every case of the piece's, and more. The `Link.test` of each goes |
| `XXXNumeralTupleJoinAtTypeParameter` | deleted. Run 1's `NumeralTupleJoinAtTypeParameter` has its two cases |

**What git does not show:**

1. **`TreeCheck`'s exception for the `asif` of a union's coercion goes** (point 2 of section 8.2), since nothing writes that `asif` any more.
2. **`Functionals.heldAt` goes** (`54de154455`). It wrote a type assumption around a tuple's value among the results of a join, so that `castResult` saw a type to cast. The code generator makes or converts a tuple at the type wanted now. The test of that commit, `TupleBranchesWiderBesideNumeral`, passes without it.
3. **The two repairs of the converted pair stay out** (`20cec825e7` and `7e71643322`). They gave a pair whose elements convert one by one its elements' own types, since `TreeCheck` asked for that. It accepts a wider tuple type now (point 3 of section 8.2). With the repairs, the pair's node has the more exact type, but it lies below the type coerced to, a second conversion follows, and three places in the checker and the desugarer compute types for it. Without them, the node says the type coerced to and the pair is made at it once. The tree is simpler without them. The test `PairInPairCoercedCompiled` stays. It passes at `fc96368f8e` too.
4. **The simplification that section 8.2 leaves open is done**: `castFor` and `castResult` are both gone.
5. **One test of run 1 expects another message.** `XXXNumeralJoinAtOverloadedFunction` (R-1769) has a call that takes an `if` of two pairs of numerals. The compile says "Ambiguous coercion in call to function ofPair" in place of "Ambiguous call". The defect is the same one, and stays.

The message changes with a rule of the piece that `main` does not have: **a join of pairs with numerals ranks as a coercion in the choice of a declaration** (`Functionals.numeralJoinInto`). Without the rule, `main` runs another declaration than walk. For `g(p: (ZZ64, ZZ64))` beside `g(x: Any)`, the call `g(if k = 1 then (1, 2) else (3, 4) end)` runs the first at `fc96368f8e`, compiled, and the second under walk and here. A case of `BranchesCoercedAtArgument` asserts it: "a pair of ZZ64s =/= any" at `fc96368f8e`.

**The refusal "Can't convert a value of one of several numerals' own types yet"** (`CoercionDesugarer.desugarUnionCoercion`) is a guard now. Rung T gives every such numeral its default first. Seventeen shapes of a join of numerals or of pairs of them, through type parameters, closures, local functions and undeclared results, print what walk prints on both libraries, and none meets the refusal.

**Beside `probe/facts-fields`** there is no conflict, and no edit was needed. That piece writes the headers of the classes, this one the bodies.

### 8.11 Rows of `probe/place-and-form`, for the record's writer

| Row | What to write |
|---|---|
| R-322 | closes. `AtomicBlockLaterArgument`, "Error trying to close method scope" at `fc96368f8e` |
| R-526 | closes. `TryOperandRungE`, `VerifyError: Inconsistent stackmap frames` at `fc96368f8e` |
| R-365, R-1562, R-1421 | closed by `probe/runtime-alone`. The piece's report closes them too: once is enough |
| R-1055, R-1084, R-1542, R-1546, R-1706, R-1709, R-1710, R-1711, R-1714, R-1715, R-1719, R-1422, R-1707 | closed by run 1. The piece's reports speak of some of them as closed or open: run 1's word stands |
| R-1769 | stays open. Its test expects the new message of point 5 |
| R-559, R-1669, R-1472 | the corrections of `../place-and-form/REPORT.md`, section 6 |

Of the draft rows of that section, these fail at `fc96368f8e`, compiled, and pass here:

| Draft | Its test | At `fc96368f8e` |
|---|---|---|
| a call whose declared result is the empty type, as a function's value | `ClosureNeverReturnsCompiled` | `VerifyError: Bad type on operand stack` |
| an assignment to a variable that an api exports is dropped | `AssignImportedUnreadCompiled` | "1 =/= 10" |
| an overloaded function's name at the end of a branch, a clause or a `try` | `OverloadedFnValueInBranch` | "Unable to read serialized data for Intersection" |
| the wrong declaration for a join of pairs, above | `BranchesCoercedAtArgument` | "a pair of ZZ64s =/= any" |

`DispatchArmNarrowerResultCompiled`, `GenericMethodAtTwoNumerals`, `NumeralPairAtWiderType`, `ThrowTraitValueCompiled` and `TypecaseInTypecaseCoercedCompiled` pass at `fc96368f8e` too, by run 1 and the other pieces. They hold more cases of the same rows, so they stay as tests, and their drafts need no row.

### 8.12 The runs of `probe/place-and-form`

The whole list ran on the eight pieces, at the commit before the move onto `probe/facts-fields`. After the move the tree was built again, and the table says what ran again.

| What | On the eight | On the nine |
|---|---|---|
| `ant compileAll`, both libraries | built | built, by `library-build.sh` over the older build's caches |
| the class check of both | `new: none` | `new: none` |
| `compiler_tests`: near tests and every expected failure with its link half, in one JVM | 1,057 files, 1,464 tests, one failure: the test of point 5 above, as run 1 wrote it. It passes as it is now | 1,058 files, `OK (1466 tests)`: nothing to promote |
| `one_library_tests`: near tests and every expected failure, 198 files, in one JVM | `OK (458 tests)` | `OK (458 tests)` |
| `library_tests` and `other_compiler_tests`: those with a native, an `import java` or a typecase | `OK (29 tests)`, `OK (21 tests)` | the same |
| walk: the programs with natives | `OK (52 tests)` | the same |
| unit tests of `compiler`, `codegen`, `runtimeSystem`, `scala_src`, `repository` and `nodes_util`, with `MethodSizeJUTest` and `JvmFlagsJUTest` | 61 classes, 285 tests | 62 classes, 293 tests |
| the programs of `place-and-form/`, on both libraries | each prints PASS, but `DispatchAndGenerics` on the prelude, which has not all that it uses. At `fc96368f8e` `BlocksBesideTasks`, `EveryKindAtOtherTypes`, `NeverReturns` and, on the one library, `DispatchAndGenerics` die | the same output |
| `class-plan/compare.sh libraries` | `NEW: 0` | not run |
| the distance and the checker's count | total 0, no crash | not run |
| byte oracle against a build of `fc96368f8e` | 129 jars of 339 differ, `FLIPS 52, caught 52`; the 24 atomic programs, the three quick checks and the two Mandelbrot programs pass on both sides | not run: the move had no conflict |

Of the unit tests two classes do not pass in the run of all. `JvmFlagsJUTest` needs the flags that `ant testOnly` sets, and passes there, on the nine. `TopLevelEnvGenJUTest` fails, `FileNotFoundException`: `build.xml` leaves it out as broken.

**The class files**, against `fc96368f8e`. In the prelude 36 of 588 differ, 76 methods, and 738,297 bytes become 728,749. In the one library 493 of 3,544 differ, 737 methods, and 6,171,991 bytes become 6,030,058. In all jars of the oracle's runs 1,484 pairs of classes differ. No class has a member more or less, or in another order. The kinds are those of section 7.8 on `probe/together`: casts gone that no verifier needs, values of `()` no longer made and dropped, a statement's value popped in each arm, the pedigree of an `atomic` block or a task in one `long` local, and dead code gone after an expression that never returns. In this tree only there are 304 small `Arrow⟦…⟧` interfaces, two second copies `…#2` of a function expression, and in five runs `FortressLibrary.IndexOutOfBounds⟦ZZ32⟧`. The verifier loads that last class, since rung U's cast of a thrown value to `FValue` is gone where its static type is an object. I sorted the differences by the instruction that comes or goes, and did not read the pairs one by one.

**Not run:** a whole suite, a gate, and any timing.
