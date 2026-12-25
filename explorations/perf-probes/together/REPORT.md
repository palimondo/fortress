# The finished branches of the probe session, together

`probe/together` merges the five finished branches into one tree, to build it and to test them together. It is cut from `main`'s `edd573470`, which each of the five holds.

**Where it stands: merged, not built.** No build of the merged tree has been made and no Fortress program has run on it. Section 6 says what was compared by git and by text alone. Section 8 says how it meets run 1 of climb batch 45.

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

## 8. With run 1 of climb batch 45

Run 1 stands before run 2 on `main`, so its thirteen rungs were merged with this branch in a scratch worktree, on 24 December, 23:47 to midnight UTC. **Nothing of it is in `probe/together`, and nothing was built or run.** The rungs went onto `main`'s `a67d6e4a2a` in the manifest's order (`explorations/coordinator/CLIMB-BATCH-45.md`), then the result into this branch at `7d71c63aa4`.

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

