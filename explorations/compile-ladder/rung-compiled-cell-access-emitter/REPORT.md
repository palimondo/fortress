# Rung K4: one emitter for the transaction-checked read and write of a mutable cell

- problem: the rung table's K4 (`explorations/representation-design/00-rungs.md:47`) and the architecture review's count of six `"inATransaction"` emitters in three classes (`explorations/reviews/compiler-architecture-review-2026-12-14.md:267-275`); at the base, the six methods `ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java:331-391`, `:522-605`, `:708-789`
- spec: `Specification/basic/expressions/atomic.tex:12`, "Atomic Expressions": what an access of a cell inside a transaction must do; this rung changes no rule, so no passage governs the change itself
- precedent: rung K1's consolidation, one function whose roles are enumerated values (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Flatten.java:22`, F-561), and the static helper that the cell-holding classes already share, `castCellValue` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java:405-410`)
- deviation: the emitter is a static method of `VarCodeGen` beside `castCellValue`, not a class of `runtimeSystem/` as `Flatten` is, since only the code generator emits a cell access and the class loader never does: `ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java:442-484`; none from the specification's spelling
- historical: `ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java:1` (the team's file; its four `inATransaction` emitters in `LocalMutableVar` and `MutableTaskVarCodeGen` are the team's, the two of `MutableStaticBinding` the revival's `42d51c474f`)

Worker's launch: one. The worktree was seeded at 04:2x UTC on 2026-12-20 by `seed-worktree.sh` (exit 0, no warning that the build was the base's); nothing of an earlier launch was there.

## 1. What changed and why

The code generator emitted the read and the write of a mutable cell (a `MutableFValue`), checked against the current transaction, in six methods of three classes, one class for each way a cell is reached:

- `MutableStaticBinding` (a top-level `var`, through `GETSTATIC`; its subclass `MutableFieldVar`, an object's `var` field, through `ALOAD 0; GETFIELD`): `pushValue` and `assignValue`, base `:331-391`;
- `LocalMutableVar` (a mutable local, through `ALOAD n`), with its three routes, ask, transaction or cell (F-460): base `:522-605`;
- `MutableTaskVarCodeGen` (a mutable variable captured by a closure, a local function or a task, through `ALOAD this; GETFIELD`): base `:708-789`.

Each copy wrote the same sequence: `BaseTask.inATransaction()`, `IFEQ`, `BaseTask.getCurrentTransaction()`, the cell, `Transaction.TXRead` or `TXWrite`, `GOTO`, the cell, `MutableFValue.getValue` or `setValue`; a write with its two `SWAP`s.

Now one emitter writes it, by how the cell is reached:

    static void emitCellAccess(CodeGenMethodVisitor mv, CellAccess access, CellReach cell, CellRoute route)

at `VarCodeGen.java:442-484`, with its three small types at `:412-440`:

- `interface CellReach { void pushCell(CodeGenMethodVisitor mv); }`: how the variable's code pushes its cell; each class passes its own push as a method reference (`this::pushCell` in `MutableStaticBinding`, which `MutableFieldVar` overrides; `this::pushHandle` in the other two, whose handle is the cell);
- `enum CellRoute { ASK, TRANSACTION, CELL }`: `LocalMutableVar`'s three routes, which were the `int` constants `ASK = 0, TRANSACTION = 1, CELL = 2` (base `:506`); `LocalMutableVar.access` is now `route` (`:527-532`) and returns one; the static binding and the captured variable always pass `ASK`;
- `enum CellAccess { READ, WRITE }`: each access's method of the transaction and of the cell, with their descriptors, and whether the value to store is on the stack.

The six methods are now one line each, a call of the emitter; the read keeps its class's own cast after it (`generalizedCastTo` in `MutableStaticBinding`, `castCellValue` in the other two, as before). Nothing else changed, and nothing is left without a caller: `pushCell` and `pushHandle` were already called (by `pushHandle`, `assignHandle` and the capture of tasks), `castCellValue` keeps its two callers, and the `int` route constants are gone with their one reader.

Sizes (lines of each class, closing brace included; `git show <rev>:<file>` and a brace count):

| class | base `47ec9dd496` | `1e434fcd8a` |
|---|---|---|
| `MutableStaticBinding` | `:315-411`, 97 lines | `:315-358`, 44 lines |
| `LocalMutableVar` | `:465-614`, 150 lines | `:486-565`, 80 lines |
| `MutableTaskVarCodeGen` | `:666-799`, 134 lines | `:617-683`, 67 lines |
| the emitter and its types | none | `:412-484`, 73 lines |

`git diff --numstat 47ec9dd496 1e434fcd8a`: `85	201	ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java` (85 lines added, 201 removed); the file went from 815 to 699 lines. The emitter is the commit `1e434fcd8a`, one commit, which edits the original tree.

Why: the representation program's rung C7a puts cells of every layout through one emitter (`00-rungs.md:62`, "through K4's one emitter"); with three copies, each new layout would be written three times. It is the curator's order to consolidate before complicating (section 3 of the batch record, "The rulings on tests written first, and the principles held for his review").

## 2. Its proof: no class file changed

No Fortress program can observe the goal: a consolidation that keeps every class file the same has no behaviour that a test written first could catch (the curator's rulings of 2026-12-16, in P-102's history). So no test was written, and what shows the goal met is the byte oracle, run once after the last edit of code, on `1e434fcd8a`.

### The byte oracle

`explorations/coordinator/tools/byte-oracle/oracle.sh /home/user/fortress-base42c /home/user/fortress-compiled-cell-access-emitter <tree>/tmp/rung-compiled-cell-access-emitter/oracle`, under `nice -n 19`, started 04:28 UTC, ended 04:47 UTC. This is K1's oracle as the brief names it: its README (`explorations/compile-ladder/rung-compiled-flatten-one-function/oracle/README.md`) says the scripts are now under `explorations/coordinator/tools/byte-oracle/`, where `oracle.sh` takes the base build, the tree and the work folder. Its base side is the run's base build at `47ec9dd496`, through `old-fortress.sh`, compiling its own tree; the head side this worktree at `1e434fcd8a`, compiling its own tree (F-570's rule of work). Each side is cold: the script deletes the side's folder and makes every caches folder under it new and empty (`oracle.sh:103`, `:109`, `:114`), and the programs' caches are copies of that side's own one-library folder (`:92`, `:120`).

The steps, every one `exit=0` on both sides (base and head): the prelude's five components; `OK (14 tests)` for the one library; `CC64Mandelbrot` and `CC64MandelbrotStored` compiled and run, 1 PASS line each; the three quick checks linked and run, 1 `ALL PASS` line each; and on each side

    base verif Fail over lines: 0
    base VerifyError lines: 0
    head verif Fail over lines: 0
    head VerifyError lines: 0

The comparison (`jarcmp.py base head`, its last lines and the exit):

    same qc-MicroGptQuick/caches/nativewrapper_cache/native/com/sun/fortress/nativeHelpers/stringOps.class: 1 entries (1 classes), 0 differ, 0 in one only
    TOTAL jars 243, entries 32955, classes 25608, jars differing 0
    EXIT=0

243 `same` lines, no `DIFFER`, no `ONLY-IN`: every class of the prelude, the one library, the five programs' own jars, their native wrappers and the classes that the class loader stamped while the five ran is the same, byte for byte.

The negative control: `negctl.py` copied the head's `exp/CC64MandelbrotStored/expanded.jar` with one bit flipped, and `jarcmp.py neg/a neg/b` printed

    flipped one bit in fortress/FortressLibrary$\=StandardTotalOrder⟦fortress\|FortressLibrary\%String⟧.class
    DIFFER expanded.jar: 887 entries (887 classes), 1 differ, 0 in one only
    TOTAL jars 1, entries 887, classes 887, jars differing 1
    jarcmp-rc=1

### What the oracle's corpus emits, and the atomic programs beside it

The brief's check answers that the oracle's programs read and write cells of each kind. I counted what they emit, since a path of the emitter that no compared class holds would be compared nowhere. A scanner of class files (section 12, "Commands worked out") reads every class under a folder, and classifies each call of `TXRead`, `TXWrite`, `getValue` and `setValue` on a cell by the access, the path (transaction or cell), how the cell is reached (the instruction that pushes it: `GETSTATIC`; `GETFIELD` of an object's class, of a closure's class `…fn@…` or of a task's class `…task@…`; `ALOAD`) and the route (asked, when `inATransaction; IFEQ` precedes the transaction's call; the transaction without asking; the cell without asking). On the oracle's head side:

    classes 25608, inATransaction calls 1239, getCurrentTransaction calls 1239, unclassified cell calls 0
    177	read tx field-of-closure ask
    274	read tx field-of-other ask
    279	read tx local ask
    82	read tx static-field ask

with the writes and the cell branches alike, and `read cell local cell` 1,655, `write cell local cell` 1,044. So the oracle compares the static field (`MutableStaticBinding`), the object's field (`MutableFieldVar`), the closure's field (`MutableTaskVarCodeGen` in a function expression's class), and a local by the asked route and by the cell route; it holds **no access through the transaction route** (`getCurrentTransaction` 1,239 = `inATransaction` 1,239) and **no cell in a task's class**. The two are paths that the emitter now takes for every program, so I compared them too, by the smallest thing that does: the gate's 24 atomic programs (`gate.md`, "The atomic runs"), `compiler_tests/LocalRevertsInAtomicCompiled` and a probe of each kind of cell, compiled once by the base build and once by this tree, each side into one caches folder that starts empty, from one copy of the sources (section 12):

    same nestedTransactions2.jar: 3 entries (3 classes), 0 differ, 0 in one only
    TOTAL jars 26, entries 261, classes 256, jars differing 0
    EXIT=0

and their head side holds every combination that the emitter can write, the transaction route and a task's field among them:

    9	read tx local transaction
    17	write tx local transaction
    1	read tx field-of-task ask
    1	write tx field-of-task ask

So every path of the emitter (the two accesses, by the four reaches at the asked route and by the local's three routes) is in a compared class, and no compared class differs. The probe holds `LocalTransactionCheckJUTest`'s three functions with its source's text, so that test, which counts `inATransaction` calls in them, reads the same bytes.

The reserved point of the section, a class file that differs in the oracle, was not reached.

## 3. Where it belongs, and the precedent search

The place is the section's: `VarCodeGen.java`, where the three classes are (`explorations/coordinator/map/modules-and-phases.md:65` lists `VarCodeGen` in `codegen/`). The search for every emitter of the check: `grep -rn 'inATransaction\|getCurrentTransaction\|TXRead\|TXWrite' ProjectFortress/src` found, outside the run time's own definitions and the unit tests, only the six methods of `VarCodeGen.java` at the base, and only the emitter at `1e434fcd8a` (`VarCodeGen.java:426`, `:428`, `:454`, `:461`). The precedent for a consolidation is K1's `Flatten`: one function, the choices named as enumerated values (`Flatten.java:22`, `Role`), the copies deleted, the byte oracle as proof (F-570). Its precedent for the place does not carry over: `Flatten` is in `runtimeSystem/` because the class loader also spreads tuples; nothing but the code generator emits a cell access.

Ways the code offered for "how the cell is reached" (decision 1): a functional interface passed as a method reference (taken); the variable itself, read by its `pushHandle` (each of the three classes' `pushHandle` pushes the cell, but `VarCodeGen.pushHandle` defaults to `pushValue`, so a variable of another kind would recurse); a common superclass with an abstract `pushCell` (the three classes extend `NeedsType` or `VarCodeGen`, so the hierarchy would change); a subclass of the emitter per reach.

## 4. What the specification settles

Nothing changes in the language: the emitted bytes are the same. The specification's `atomic` chapter (`Specification/basic/expressions/atomic.tex:12`, "Atomic Expressions") is what the emitted code serves, and the emitter's comment cites it as `LocalMutableVar`'s already did.

## 5. Programs run old against new

- The probe `CellRoutesProbe` (a top-level `var`, an object's `var` field, `LocalTransactionCheckJUTest`'s three functions, a local captured by two forked calls' tasks), compiled cold by each side and run at four threads with this tree: `PASS`, and the same jar as the base's (`TOTAL jars 1, entries 8, classes 8, jars differing 0`, inside the 26 above).
- The 25 atomic programs: compiled by both, the same 26 jars (section 2). Not run: their bytes are the base's, the run time is unchanged, and the last landed gate ran them.
- Compiling the probe with the old code into a copy of the base build's caches and into an empty folder gave two different jars; that is a defect of the base, not of this change (section 8, NEW-K4-1).

## 6. The stages, the suites and step 7

- The stages: none, as the section says (STAGE_BLIND: `VarCodeGen.java`): the change is in the code generator's emission of cells, which neither the count stage (the checker) nor the distance stage reads. Neither was run.
- The whole suites: none. The edit is the code generator's, not the checker's, walk's or a shared phase's (`tests-running.md`, "When to run a whole suite"); the gate runs the tracks.
- The four-thread atomic runs, which `compiler.md` asks for near transactions: their programs' class files were compared instead (section 2), which is the stronger check here, since every byte that they would run is the base's.
- Step 10, the interpreter's suite on the compiled path: a change that keeps every class file can make no program pass, so the list of programs it could make pass is empty, and the script was not run.
- The specification: nothing to change, and no row closes, so no `~<row>` grep.

## 7. Points to report

1. **The emitter as made.** `VarCodeGen.emitCellAccess(CodeGenMethodVisitor mv, CellAccess access, CellReach cell, CellRoute route)`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java:442-484`, with `CellReach` (`:415-417`), `CellRoute` (`:421`) and `CellAccess` (`:425-440`). Before and after: `MutableStaticBinding` `:315-411` (97 lines) to `:315-358` (44), its `pushValue` and `assignValue` one call each (`:331-338`); `LocalMutableVar` `:465-614` (150) to `:486-565` (80), its `route` `:527-532` and its two accesses `:541-543`, `:553-556`; `MutableTaskVarCodeGen` `:666-799` (134) to `:617-683` (67), `:659-661`, `:670-673`. Lines: 85 added, 201 removed (section 1).
2. **The byte oracle.** Base build `/home/user/fortress-base42c` at `47ec9dd496` against this tree at `1e434fcd8a`, each side cold: `TOTAL jars 243, entries 32955, classes 25608, jars differing 0`, exit 0; the negative control `DIFFER expanded.jar: 887 entries (887 classes), 1 differ`, exit 1; beside it the 26 atomic programs' jars, `jars differing 0` (section 2).
3. **The drift check's places** (section 3 of the batch record): section 8 below.
4. **Each open row that cites a file I edited.** `python3 explorations/coordinator/tools/ledger.py find --open --all --cites ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java` prints `no row holds every word and cites ...`: none. The nearest open row, R-948 (an `atomic` block not atomic against a plain write outside it), is the run time's (`Transaction.java`, `MutableFValue.setValue`), stays, since no emitted byte changed, and is not this rung's (P-180; fork X3).
5. **The files edited, for STAGE_BLIND:** `ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java`, only.

## 8. The drift check: each place that decides what the emitter decides

The emitter decides how a cell's access reaches the transaction: whether to ask (`inATransaction`), the transaction's call (`getCurrentTransaction`, `TXRead`, `TXWrite`) and the cell's (`getValue`, `setValue`). The search of `ProjectFortress/src` for each of these names (`grep -rn '"inATransaction"\|"getCurrentTransaction"\|"TXRead"\|"TXWrite"\|"getValue"\|"setValue"' ProjectFortress/src`) prints, in the code generator, only the emitter (`VarCodeGen.java:426-429`, `:454`, `:461`); its other `getValue` lines are `FException`'s and the natives' boxes (`CodeGen.java:3352-3373`, `:5785`, `:8454`; `FortressMethodAdapter.java:85-198`), not a cell's. So no emitted check is left outside the emitter. Places that decide a neighbouring thing, none of them this rung's to move:

1. **Whether the current thread is in a transaction, at run time:** `BaseTask.inATransaction` (`runtimeSystem/BaseTask.java:371-379`, which the emitted code calls), `FortressTaskRunner.inATransaction` (`runtimeSystem/FortressTaskRunner.java:102-104`, the same predicate a second time, with no caller in `ProjectFortress/src`, the library or the tests: a grep), `FortressArrayStore.transaction()` for an array element (`compiler/runtimeValues/FortressArrayStore.java:35-37`), and `runtime.abort()` (`nativeHelpers/runtime.java:38`). They are the run time's, which the section excludes ("Not: ... the run time's Transaction"); for the batch after.
2. **The cast of a cell's value after a read**, decided twice: `MutableStaticBinding` casts by `generalizedCastTo` to a type name that `CodeGen` computes at four sites (`CodeGen.java:8338`, by `Flatten.Role.CLASS`; `:8413`, `:6420` and `:6475`, by `CAST_TARGET`), while `LocalMutableVar` and `MutableTaskVarCodeGen` cast by `castCellValue` (`VarCodeGen.java:405-410`), which casts a tuple by `generalizedCastTo` and every other type, a union or an arrow among them, by `CHECKCAST`, where `generalizedCastTo` casts a union to nothing and an arrow otherwise (`InstantiatingClassloader.java:2442-2454`). One place would take `CodeGen.java`, K2's file in this run; for the batch after. No run shows a program that the two casts treat differently.
3. **The cell's class, named by its text:** `"com/sun/fortress/compiler/runtimeValues/MutableFValue"` at the emitter (`VarCodeGen.java:479`), at the local's construction (`:513`, `:516`), at `MutableFieldVar.firstWrite` (`:229`) and at the top-level `var`'s construction (`CodeGen.java:8221`); its descriptor written out at `MutableTaskVarCodeGen`'s field and its push (`VarCodeGen.java:628`, `:638`, `:648`, `:656`, `:667`) beside `NamingCzar.descFortressMutableFValueInternal` (`NamingCzar.java:235`), which the rest reads. A naming-table entry for the internal name would take `NamingCzar.java`, which this rung does not edit; the construction of a cell is not the transaction's check. For the batch after.

Untouched dead code beside the change: `LocalMutableVar.printString` ("For Debugging", `VarCodeGen.java:535-539`) has no caller, before and after.

The skeptic's search for the names that the emitter writes (`SKEPTIC.md`, "The drift check") found two more sites of this kind inside the section, both moved since: the emitter wrote `BaseTask`'s internal name as text where the naming table holds `NamingCzar.fortressBaseTask` (`NamingCzar.java:157`), fixed by `3a8e29b541`; and `MutableTaskVarCodeGen`, whose `pushHandle` is the emitter's reach of a task's or a closure's cell, wrote the cell's descriptor as text at the five lines of place 3, fixed by `8ad221f684`, so place 3's descriptor half no longer holds. `BaseTask`'s name stays written as text at `CodeGen.java:632`, `:732`, `:755`, `:764`, `:2969`, `:2989`, `:3006`, `:3009`, `:6893` and in `VarCodeGen.BaseTaskVar` (`:688`, `:693`), for the batch after.

## 9. Decisions

1. **The reach as a functional interface passed by method reference.** Ways not taken: the variable passed and read by `pushHandle`, which recurses for a variable without a cell, since `VarCodeGen.pushHandle` defaults to `pushValue` (`VarCodeGen.java:109-111`); a common superclass with an abstract `pushCell`, which changes the three classes' hierarchy (`MutableStaticBinding extends NeedsType`); a class of the emitter for each reach, three classes where one method serves. Evidence: each class's push already exists and pushes the cell (`MutableStaticBinding.pushCell`, `:327-329`; `LocalMutableVar.pushHandle`, `:549-551`; `MutableTaskVarCodeGen.pushHandle`, `:663-667`).
2. **One emitter for the read and the write, the access an enum.** Ways not taken: two emitters, `read` and `write`, each with the ask-and-branch skeleton, which is a copy again; a boolean `write` parameter, where `compiler.md` asks for a role and not a boolean ("What the code generator does", the `Flatten.Role` sentence); the enum carries each access's methods and descriptors, so a layout's own cell (rung C7a) adds its methods there.
3. **The local's routes made an enum, `CellRoute`, and the method `route`.** Ways not taken: the `int` constants kept and moved beside the emitter (an `int` parameter that any number passes); the routes left in `LocalMutableVar` and the emitter given a boolean pair. The decision which route an access takes stays where it was made, in `LocalMutableVar.route` (F-460), not in the emitter.
4. **The cast left in each class.** The cast is not the transaction's check, and making it one needs `CodeGen.java` (section 8, place 2).
5. **The emitter in `VarCodeGen.java`, as a static method beside `castCellValue`.** Ways not taken: a class of its own in `codegen/`, a second file for one method and three small types; `runtimeSystem/`, where `Flatten` is, which the class loader would reach for nothing.
6. **The oracle as K1's, plus the atomic programs' jars compared.** The corpus count showed two paths of the emitter that the oracle's five programs do not emit (section 2); the gate's atomic programs emit them, and comparing their jars took about five minutes (04:41 to 04:46 UTC) where running them proves less. Ways not taken: the oracle alone, which leaves two paths uncompared; the gate's four-thread atomic runs, which run bytes already shown to be the base's.
7. **No whole suite, no stage, no step 10.** As section 6 gives, by `tests-running.md`, "When to run a whole suite", and the section's STAGE_BLIND.
8. **The warm-and-cold difference of NEW-K4-1 filed as a row, not followed.** It is not this rung's, and its cause would take an investigation of the numeral's code generation; it is recorded with its conditions.

## 10. Defects

- **NEW-K4-1** (home 3: a ledger row, with no test, since no Fortress program can observe a class file's form and both forms run alike; no rule of `revival-changes.md` or the specification settles which form a compile writes): at the base `47ec9dd496`, the old code compiling one source writes a numeral at a built-in number type as a constant (`iconst_0; invokestatic FZZ32.make`) when the compile reads the prelude's apis from `analyzed_cache`, and through a numeral coercion place (`getstatic C."\=numeral\%coercion\%0"`, with `\=numeral\%init\%0`) when it analyzes them in its own JVM. Measured with `old-fortress.sh` and the probe in four caches folders: a copy of the base build's caches gives the constant; an empty folder, or the copy less `analyzed_cache/*`, gives the place; the copy less its jars gives the constant. 5 of the probe's 8 classes differ; both forms run `PASS`. Two cold compiles agree (F-354), so a byte oracle must compile both sides alike, as `oracle.sh` does. The cause was not looked for. It bears on F-570's limit, where another tree's `FORTRESS_HOME` gave the same place in two library classes.
- No defect of this change was measured.

## 11. Sentences made false

None. The specification is not touched, and no sentence of it, of Appendix I or of a note on either path describes the code generator's methods. The sentences of FACTS and the skill that name the three classes stay true (record.md, "For the landing").

## 12. Commands worked out

The scanner of cell accesses, `CellSites` (compiled with `javac -cp asm-9.10.1.jar:asm-tree-9.10.1.jar`, run as `java -cp .:asm-9.10.1.jar:asm-tree-9.10.1.jar CellSites DIR...`, the jars in `ProjectFortress/third_party/asm/`). For every class in every jar and loose class file under each folder, it walks each method's instructions (labels, line numbers and frames skipped), and for each `INVOKEVIRTUAL` of `Transaction.TXRead`/`TXWrite` or `MutableFValue.getValue`/`setValue` it reads back: past a write's `SWAP`, the cell's push (`GETSTATIC`; `ALOAD` and `GETFIELD`, by the field's owner, `task@`, `fn@` or another class; `ALOAD` alone, a local); then, on the transaction's path, past a write's second `SWAP`, `getCurrentTransaction`, and before it `IFEQ` after `inATransaction` for the asked route; on the cell's path, a `GOTO` before the push for the asked route's second branch. It prints the counts of each (access, path, reach, route), and the totals of `inATransaction` and `getCurrentTransaction` calls. Its cell-path route is read from the instruction before the push, so a cell-route read after a loop's back edge counts as asked (the oracle's `read cell local ask` 301 against `read tx local ask` 279); the transaction-path counts are exact.

The comparison of the atomic programs: copy the 24 programs of `gate.md`, "The atomic runs", `LocalRevertsInAtomicCompiled.fss` and the probe into one folder outside the base build; `cd` there; for the base, `mkdir` an empty folder and run `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base42c <that folder> compile P.fss` for each program in order (an existing folder is not seeded from the base build's caches: `old-fortress.sh`, its `[ ! -d "$PRIV" ]`); for the head, `FORTRESS_HOME=<tree> FORTRESS_CACHES=<another empty folder> <tree>/bin/fortress compile P.fss` in the same order; then `jarcmp.py` over the two `bytecode_cache` folders' program jars.
