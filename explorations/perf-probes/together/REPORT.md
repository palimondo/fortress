# The finished branches of the probe session, together

`probe/together` merges the five finished branches into one tree, to build it and to test them together. It is cut from `main`'s `edd573470`, which each of the five holds.

**Where it stands: merged, not built.** No build of the merged tree has been made and no Fortress program has run on it. Section 6 says what was compared by git and by text alone.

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

**Why this order.** `probe/entry` is in every conflict, so it goes first, and each later merge resolves its own conflicts with it once. The next two change few class files by their own reports (6 jars of 339, and none), the last two change many on purpose (107 and 143). So a run that stops early has the least to explain. One order is not free: the switch's patch fits a tree that holds `probe/entry` and not yet `probe/one-evaluator`.

**The commands**, from `edd573470`:

    git merge --no-ff origin/probe/entry
    git merge --no-commit --no-ff origin/probe/tree-check           # then the three lines, tree-check/REPORT.md, section 8
    git merge --no-commit --no-ff origin/probe/native-node          # both sides of each conflict; the build writes the three files again
    git merge --no-commit --no-ff -X theirs origin/probe/class-plan-switch
    git apply --index explorations/perf-probes/class-plan/with-entry.patch
    git merge --no-commit --no-ff -Xignore-space-change origin/probe/one-evaluator
    python3 -I explorations/perf-probes/together/evaluator-onto-entry.py .

**The build after it.** `probe/native-node` deletes a Java source, `compiler/BuiltinPrimitiveRewriter.java`, and `ant compileAll` keeps the class files of a deleted source (R-1680). So it is `ant clean` once, `ant compileAll`, then `explorations/coordinator/tools/library-build.sh` for both libraries.

## 2. The conflicts

Every conflict that git reports has `probe/entry` on one side: `git merge-tree` over the ten pairs of branches reports conflicts for `probe/entry` with `native-node`, with the switch and with `one-evaluator`, and for no other pair.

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

`probe/place-and-form-build` has merged `probe/entry` and `probe/one-evaluator` too (`ca17721b5d` and later). Its two forms of `overloadedValue` agree with those here. Then it goes on: each expression visitor returns what it left. So when it joins, `forNativeOperation` (merge 3), `forTypecase` (merge 2) and the switch's edits of `CodeGen` have to take that form.

## 3. What git does not show

Three pairs merge without a conflict, or beside the conflicts, and still need an edit.

1. **`tree-check` with `entry`** does not compile, on three lines of `TreeCheck.java`: `probe/entry` gives a field read and a method call one field for the chosen declaration. Section 8 of that branch's report has the three lines. In merge 2.
2. **`native-node` with `one-evaluator`** does not compile, and no report of the two says so: `CodeGen.forNativeOperation` calls `evalArg` and saves `paramCount`, which `probe/one-evaluator` deletes. It asks `evalFor` for each argument now. That is the one rule by which every other argument is cast. `evalArg`'s cases for a varargs domain, for `()` and for a tuple cannot come up there: a helper's argument has the type of a row of `NativeTypes`, and the one row of `()` is a Java method's result. In merge 5.
3. **`tree-check` with `native-node`** compiles, and leaves a hole: the check refuses a call without its chosen declaration, and does not know the new node, which holds a chosen Java method. `TreeCheck.forNativeOperationOnly` asks for the method, and that it takes as many arguments as the operation has. `TreeCheckJUTest.testANativeOperationWithoutItsJavaMethod` is its test. In `dd103490b7`.

## 4. Rows that two branches repair

| Row | What stands |
|---|---|
| R-1696, the table of an imported trait's generic method | The switch's. It asks for the declaration as its own trait has it, so it covers a generic trait too (R-1354). `probe/entry`'s lines and its test stay: they change nothing then, and answer right whoever asks (`class-plan/REPORT.md`, "With `probe/entry`") |
| R-1354 | The switch closes it. It was step 3b of `probe/entry`'s design, still open there: a rung for that design must not build it again |
| R-724 | The switch closes it. `probe/entry` lists one more form of it as open, two generic functional methods in one type: **to be run on the merged tree** |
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

## 7. What a build has to show

Not done; each is waiting for a build of the merged tree:

- The build after each merge commit, and that the generator changes no generated file.
- The tests of section 4 and those near each change, on both libraries; the unit tests `EntryJUTest`, `ChosenDeclarationJUTest`, `NativeTypesJUTest` and `TreeCheckJUTest`.
- Every expected failure of the two folders, for promotions that only the merged tree allows.
- The byte oracle against `edd573470`'s build, each difference given to a branch's declared change; `class-plan/compare.sh` with `NEW: 0`; `link-check.sh` with `new: none`.

**The switch's last code** (`196cf56a8`; no source of the compiler or the library changed after it) was run widely once already, with `probe/entry` at `de8742fc4` beside it: `class-plan/REPORT.md`, "With `probe/entry`", has `NEW: 0` over the libraries, the rows and the suites, and no jar of 339 that differs between the switch and that merge. What no run has shown yet is that code against the base build, and beside the other three branches.
