# Skeptic of rung K4 (`rung-compiled-cell-access-emitter`), climb batch 42c

The head judged is the worker's `d5dbbca3cf` (code `1e434fcd8a`), on the base `47ec9dd496`. One launch of this role worked the rung: the transcripts beside this launch's hold no earlier skeptic's, and the branch held no commit of one. The worker's head carried `REPORT.md` and `record.md`.

Verdict: **approved**. The emitter is right and keeps every class file; three fixes of mine, none contested: two drift findings inside the section, moved onto the naming table's existing entries with no class file of the compiled path changing, and one correction of the record.

## What I checked

1. **The stages.** The report says neither ran. `git diff --name-only 47ec9dd496...HEAD` lists `ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java` beside the rung's own notes; that path is outside the brief's list of stage-blind folders, but the section names it STAGE_BLIND ("The stages. None: your change reaches neither the checker nor the text of CodeGen.java that the distance stage anchors"), and the diff touches no Scala, no checker class and no generated source, so no count stage of mine was owed. The report's tables are none; the gate's tables on the merged tree are the record.
2. **The goal and its test.** No Fortress program can observe the goal: a consolidation that leaves every class file the same has no behaviour that differs, the curator's rulings of 2026-12-16 (CLIMB-BATCH-42.md, "The rulings on tests written first, and the principles held for his review"). No test is owed, and none was added. What shows the goal met is the byte oracle, run by the worker (`REPORT.md`, section 2) and by me (below), with the atomic programs' jars and my own program's beside it.
3. **The diff,** line by line against the base. The emitter writes, for each route, the sequence that each deleted copy wrote: `ASK` writes `inATransaction`, `IFEQ`, `getCurrentTransaction`, the cell, `TXRead` or `TXWrite` (with the write's two `SWAP`s), `GOTO`, the label, the cell, `getValue` or `setValue` (with the write's `SWAP`), the label, as `MutableStaticBinding`'s and `MutableTaskVarCodeGen`'s copies did; `TRANSACTION` and `CELL` write the halves that `LocalMutableVar`'s `if (how ...)` copies wrote. Each reach is the push that the copy inlined: `MutableStaticBinding.pushCell` (overridden by `MutableFieldVar.pushCell`, which a method reference `this::pushCell` dispatches to), `LocalMutableVar.pushHandle` (`ALOAD offset`), `MutableTaskVarCodeGen.pushHandle` (`ALOAD this; GETFIELD`). No class extends `LocalMutableVar` or `MutableTaskVarCodeGen`, and no anonymous subclass of the three overrides a push (`grep` of `new VarCodeGen.` and `extends` over `ProjectFortress/src`: the constructions at `CodeGen.java:6002`, `:6419`, `:6474`, `:6795`, `:6799`, `:6803`, `:8341`, `:8411`, none with a body). The route decision stays in `LocalMutableVar.route` (`VarCodeGen.java:527-532`), its one place (`atomicDepth` is read only there and at `:512`). Nothing is left without a caller: `castCellValue`, `pushCell`, `pushHandle` and the `Label` import keep their readers.
4. **Where it belongs.** The section places the emitter in `VarCodeGen.java`; K1's `Flatten` (`runtimeSystem/Flatten.java:22`) is the precedent for the form (enumerated choices, the copies deleted, the oracle as proof), and the worker's reason for not following its place, that the class loader never emits a cell access, holds: the run time reaches no class of `codegen/` but `ManglingClassWriter`, `ManglingMethodVisitor` and `CodeGenMethodVisitor` (`grep` of `runtimeSystem/`; `TransactionRecord.java:14` imports `VarCodeGen` and uses it nowhere).
5. **Tests.** None written, none owed (2).
6. **My differential** (below): one program of every kind of cell and route, under walk and compiled, old code and new, at one and four threads, and each side's cold jars compared.
7. **The homes.** NEW-K4-1 is home 3 (a ledger row, reproducer `none`): no program observes a class file's form, and both forms run alike; the worker's transcript shows the measurement (call `WMjnaG`, 04:31 UTC: the warm jar's `CellRoutesProbe$total.<clinit>` holds `iconst_0` and `FZZ32.make`, the cold one `getstatic CellRoutesProbe."\=numeral\%coercion\%0"`). `ledger.py find --all` on 'numeral coercion place', 'minSize', 'class files', 'cold', 'reproducib*', 'FORTRESS_HOME' and 'byte oracle' prints no row that holds its case. My programs measured no new defect: under walk at four threads `swapPr` printed 24 where one thread printed 45 on both the old and the new code, which is my program's race (its two calls are the operands of one `+`, which walk forks, and neither is atomic); the compiled path's two spaces after each label are R-76.
8. **The ledger and the siblings.** `ledger.py find --open --all --cites ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java` prints 'no row holds every word and cites ...'. `facts-extract.sh 'ledger-find:transaction'` prints ten rows; the open ones (R-466, R-948, R-953, R-984, R-1471, R-1532, R-1533) are the run time's or the library's, none the emitter's. No row is filed CONTESTED and no row widened.
9. **The report.** Its five provenance lines open at what they claim (`00-rungs.md:47`, the K4 row; `compiler-architecture-review-2026-12-14.md:267-275`, "emitted three times, with 6 `"inATransaction"` emitters"; `atomic.tex:12`, the section "Atomic Expressions"; `Flatten.java:22`, `public enum Role`; `VarCodeGen.java:405-410`, `castCellValue`; `:443-484`, the emitter; the authorship: `git show a874948ac:...VarCodeGen.java | grep -c inATransaction` prints 4, and `42d51c474f` "A top-level mutable variable is read and written inside the transaction on the compiled path" adds the two of `MutableStaticBinding`). No sentence of the specification is made false. No whole suite is owed by a code-generator edit (`tests-running.md`, "When to run a whole suite"). The points to report are reached as listed, with the line counts now 90 added and 206 removed after my fixes (`git diff --numstat 47ec9dd496 HEAD`: `90	206	...VarCodeGen.java`; the worker's commit alone, 85 and 201). The FACTS sentences that `record.md` quotes stay true; one citation that the rung moves was missing, now added (fix 3).
10. **Competing declarations.** `grep -rnw 'CellReach\|CellRoute\|CellAccess\|emitCellAccess'` over `ProjectFortress/src`, the test folders and `Library` finds them in `VarCodeGen.java` only.
11. **Failure modes.** The rung turns no loud failure into a value: every route is an enumerated value that the emitter handles, and the code that it writes is the base's.
12. **The curator's three criteria.** *Speed:* the emitter runs once for each access that the code generator writes, in constant time, and allocates one method reference per access at compile time; the compiled program's bytes are the base's, so the run time is unchanged. *Smallest:* one static method, one functional interface, two enumerations of two and three values, the copies deleted, 116 lines fewer; nothing is built that no caller uses. *Correct:* the oracle and the comparisons below.

## The byte oracle

Run once by me, on the worker's head, as K1's was, base side the run's base build:

    nohup bash -c '( nice -n 19 explorations/coordinator/tools/byte-oracle/oracle.sh /home/user/fortress-base42c /home/user/fortress-compiled-cell-access-emitter /home/user/fortress-compiled-cell-access-emitter/tmp/rung-compiled-cell-access-emitter/skeptic/oracle ) > .../skeptic/oracle-run.txt 2>&1; echo EXIT=$? >> ...'

09:35 to 09:57 UTC, on the build of `1e434fcd8a` (the worker built at 04:26:48 after its last edit at 04:26:40, call `GWzYsB`; the classes' mtime 04:27:32), the base build clean at `47ec9dd496`. Each side cold: the script empties each side's folder and makes every caches folder under it new. Every step `exit=0` on both sides, `OK (14 tests)` twice, each program's PASS line, and:

    base verif Fail over lines: 0
    base VerifyError lines: 0
    head VerifyError lines: 0
    TOTAL jars 243, entries 32955, classes 25608, jars differing 0
    EXIT=0

243 `same` lines, none `DIFFER` or `ONLY-IN`. The negative control on another jar than the worker's, the head's stamped `exp/CC64Mandelbrot/expanded.jar` (`negctl.py` into `neg/b`, then `jarcmp.py neg/a neg/b`):

    flipped one bit in fortress/FortressLibrary$\=StandardTotalOrder⟦fortress\|FortressLibrary\%String⟧.class
    DIFFER expanded.jar: 314 entries (314 classes), 1 differ, 0 in one only
    TOTAL jars 1, entries 314, classes 314, jars differing 1
    jarcmp-rc=1

The worker's finding that the oracle's five programs never write a local through the transaction route nor a cell in a task's class (its scan: `inATransaction calls 1239, getCurrentTransaction calls 1239`) holds, and its comparison of the 26 atomic programs' cold jars covers both; my program below covers them too.

## My differential

`tmp/.../skeptic/progs/K4CellKinds.fss`, written for this check: a top-level `var` of a tuple type and one of a trait type, an object's `var` field captured by a closure in its method under a parallel `for` with `atomic`, an object's `var` field of a tuple type, a generic object's `var` field (`Box[\ZZ32\]`), a local of a tuple type not captured (the cell route), one captured by a closure, a local of an arrow type and one of `String` captured by closures, a top-level `var` captured by a closure under a parallel `for`, a local declared inside an `atomic` block and written in a nested block (the transaction route), three `also` arms writing one local in `atomic` blocks (a task's field), a local function, a closure inside a closure. The worker's class-file scanner (`REPORT.md`, section 12) on its cold jar: `1 read tx local transaction`, `2 write tx local transaction`, `2 read tx field-of-task ask`, `2 write tx field-of-task ask`, with static fields, objects' and closures' fields and locals by the asked and cell routes.

`tmp/.../skeptic/diff.sh K4CellKinds`: each line through `old-fortress.sh /home/user/fortress-base42c <tree>/tmp/old-caches` for the old code and `FORTRESS_HOME=<tree> FORTRESS_CACHES=<a copy of the oracle's head prelude caches> bin/fortress` for the new, each under `timeout -k 5 120`, walk at `FORTRESS_THREADS=1` and `=4`, `compile`, `run` at 1 and 4. Every one of the eight runs printed the specification's answers, `addAll 4950`, `box 53`, `shape 12`, `tupleLocal 55`, `tupleCaptured 55`, `arrowCaptured 4`, `stringCaptured abc`, `topCaptured 5050`, `topTuple 213`, `blockLocal 111`, `alsoArms 7`, `localFn 55`, `nestedClosure 20`, and `swapPr 45`, except walk at four threads on both codes, `swapPr 24` (the program's race, check 7). Then each side compiled it cold into an empty folder:

    same K4CellKinds.jar: 40 entries (38 classes), 0 differ, 0 in one only
    TOTAL jars 1, entries 40, classes 38, jars differing 0
    jarcmp-rc=0

The reserved point, a class file that differs in the oracle, is not reached: on the base's code and the rung's, the oracle's 25,608 classes and this program's 38 are the same.

## The drift check

The site that the diff adds is the emitter, `VarCodeGen.emitCellAccess` (`VarCodeGen.java:443-484`) with its access enumeration (`:425-440`): of the five kinds, it writes naming-table entries (the internal names of `BaseTask`, `Transaction` and `MutableFValue`, and their methods' descriptors) and the access of a value's cell. It widens the role of each class's push of its cell, now the emitter's reach (`MutableStaticBinding.pushCell`, `MutableFieldVar.pushCell`, `LocalMutableVar.pushHandle`, `MutableTaskVarCodeGen.pushHandle`). For each thing that they decide, the search of `ProjectFortress/src`:

- **The transaction check emitted:** `grep -rn 'inATransaction\|getCurrentTransaction\|TXRead\|TXWrite' ProjectFortress/src`: in the code generator, only `VarCodeGen.java:426`, `:428`, `:454`, `:461`; the rest are the run time's definitions (`runtimeSystem/BaseTask.java:357`, `:371`; `runtimeSystem/FortressTaskRunner.java:102`; walk's own `interpreter/evaluator/tasks/`), the store's (`compiler/runtimeValues/FortressArrayStore.java:36`), `nativeHelpers/runtime.java:38` and unit tests. No call emitted elsewhere.
- **The cell's methods:** `grep -rn '"getValue"\|"setValue"'`: the emitter's two (`:427`, `:429`); the others are the natives' boxes (`FortressMethodAdapter.java:85-198`, `CodeGen.java:3352-3373`, `:5785`, `:8454`).
- **`BaseTask`'s internal name:** the naming table holds it, `NamingCzar.fortressBaseTask` (`NamingCzar.java:157`), which `CodeGen.java` reads at nine sites (`:2648` to `:6968`). The emitter wrote it again as text at its two calls: **a finding, fixed** (fix 1). Still written as text at `CodeGen.java:632`, `:732`, `:755`, `:764`, `:2969`, `:2989`, `:3006`, `:3009`, `:6893` (K2's file in this run) and in `VarCodeGen.BaseTaskVar` (`:688`, `:693`), a class that the section does not name: for the batch after.
- **The cell's descriptor:** `grep -rn 'Lcom/sun/fortress/compiler/runtimeValues/MutableFValue;'`: the naming table's `NamingCzar.descFortressMutableFValueInternal` (`NamingCzar.java:235-236`), which the emitter's `TXRead` and `TXWrite` descriptors and the other cells read, and five writings out in `MutableTaskVarCodeGen` (`VarCodeGen.java:628`, `:638`, `:648`, `:656`, `:667`), one of them the reach that the emitter now calls: **a finding, fixed** (fix 2). The worker had listed them for the batch after as taking `NamingCzar.java`; the entry already exists, and the class is one that the section names. After the fix the descriptor is written in `NamingCzar.java` only.
- **The cell's internal name** (`com/sun/fortress/compiler/runtimeValues/MutableFValue`): `VarCodeGen.java:229`, `:479`, `:513`, `:516` and `CodeGen.java:8221`; the naming table holds only the descriptor, and no function of `Naming` turns a descriptor into an internal name (`Naming.internalToDesc`, `Naming.java:1194`, goes the other way), so one place takes a new entry in `NamingCzar.java`, which no section of this run gives: for the batch after, as the worker reports.
- **`Transaction`'s internal name and `getCurrentTransaction`'s descriptor:** the emitter only (`:462`, `:467`).
- **The route:** `LocalMutableVar.route` only (`atomicDepth` read at `VarCodeGen.java:512`, `:529`, and raised by `CodeGen.java:2992-2994`).
- **The run time's predicate whether a transaction runs** (`BaseTask.inATransaction`, `BaseTask.java:371-379`; `FortressTaskRunner.inATransaction`, `FortressTaskRunner.java:102-104`, no caller; `FortressArrayStore.transaction()`, `:35-37`; `runtime.abort()`, `runtime.java:38`) and **the read's cast decided twice** (`generalizedCastTo`, which erases a union and normalizes an arrow, `InstantiatingClassloader.java:2442-2456`, against `castCellValue`'s `CHECKCAST`, `VarCodeGen.java:405-410`): verified as the worker reports them, outside the section's files or in `CodeGen.java`: for the batch after.

## The fixes

1. **`3a8e29b541`, "Skeptic's fix: the cell emitter names BaseTask by the naming table"** (defect: a drift site, `VarCodeGen.java:453`, `:460` on the worker's head). Settled by the batch record's drift check, "A site that decides again what code elsewhere already decides is a finding that the rung fixes, by moving the decision into the place that makes it" (`explorations/coordinator/CLIMB-BATCH-42.md:1202`).
2. **`8ad221f684`, "Skeptic's fix: a task's cell field takes its descriptor from the naming table"** (defect: drift sites, `VarCodeGen.java:628`, `:638`, `:648`, `:656`, `:667`). Settled by the same sentence; the class is the section's (`MutableTaskVarCodeGen`, "Files. compiler/codegen/VarCodeGen.java").

   No program can observe either fix's goal: both constants are compile-time constants, so the code generator loads the same strings. What shows them right, on the one build of both (`ant compileAll`, `BUILD SUCCESSFUL`, 09:58 to 09:59 UTC, at `8ad221f684`): of the 17 `VarCodeGen*.class` files, 16 are byte-identical to the worker's build (`cmp` against copies taken before the build); `VarCodeGen$MutableTaskVarCodeGen.class` grew by 42 bytes, the constant-pool entries of `Class com/sun/fortress/compiler/NamingCzar` that javac records for an inlined constant of another class (`javap -v`: `#28 = Class #29 // com/sun/fortress/compiler/NamingCzar`), and its instructions are the same (`javap -c -p` of both with the constant-pool indices removed: `diff` prints nothing, 158 lines; `javap -v` less the pool, indices removed: identical). Then, with that build, the 26 programs that the worker compiled cold with the base build (the gate's 24 atomic programs, `LocalRevertsInAtomicCompiled`, `CellRoutesProbe`) and my `K4CellKinds`, compiled cold in the same order (`tmp/.../skeptic/cold-after-fix.sh`), against the base's jars:

       TOTAL jars 27, entries 301, classes 294, jars differing 0
       EXIT=0

   No whole suite: the edit is the code generator's (`tests-running.md`, "When to run a whole suite"), and the four-thread atomic runs would run bytes shown to be the base's, on an unchanged run time.
3. **`3e72466948`, "Skeptic's fix: K4's drift list and the landing's F-354 citation corrected"** (correction). `REPORT.md` section 8 and `record.md` finding 5 now say what fixes 1 and 2 moved and name `BaseTask`'s remaining places; `record.md`, "For the landing", adds F-354, whose citation `compiler/codegen/VarCodeGen.java:627` (`TaskVarCodeGen`'s `cw.visitField(..., v.name, ...)` at the base) the rung moves to `:578`. The FACTS edit itself is the landing's.

No fix is contested: each is settled by the sentence cited, changes no behaviour, and stays in the section's file and classes.

## Where I differ from the worker

- Its fourth item for the curator put the cell's descriptor with the cell's internal name, for the batch after, as taking `NamingCzar.java`; the descriptor needed only the existing entry and is moved (fix 2). The internal name's half stands as it wrote it.
- The four-thread atomic runs, which `compiler.md` asks near transactions: I agree with its substitution of the atomic programs' cold jars, compared and the same, since the run time is unchanged and nothing of `codegen/`'s cell classes runs at run time.

## For the landing

- F-354's citation, `VarCodeGen.java:627` to `:578` (`record.md`, "For the landing").
- NEW-K4-1, in `record.md`'s row template, to be filed by the gather.
- Revival change: none, as `record.md` says.
