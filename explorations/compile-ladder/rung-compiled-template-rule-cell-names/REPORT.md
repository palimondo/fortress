# Rung K3: one template-parameter rule, the run time's names from the naming table, one answer to whether a transaction runs, and a top-level variable's field at FIELD

- problem: the rung table's K3, the three copies of the eight lines that give a generated class its static parameters and translation data (`explorations/representation-design/00-rungs.md:46`; `explorations/reviews/compiler-architecture-review-2026-12-14.md:267-283`), with run 3's settled fixes K4.worker.2 to .4, K4.skeptic.5 and .6 and K2.skeptic.4 (`explorations/compile-ladder/climb-batch-42c/RECORD.md:246-253`)
- spec: none; no rule of the language changes (the brief's "Specification. None"); the cast's program of section 4 reads `Specification/basic/types-vals-vars.tex:455-465` ("Arrow Types": an arrow type is contravariant in its parameter type)
- precedent: `PCNforClosure`, the code generator's holder of a closure class's name, its template file's name and its translation data, which `CodeGen.nonCollidingClosureName` already fills (`ProjectFortress/src/com/sun/fortress/compiler/codegen/PCNforClosure.java:5-11`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:4816-4851` at the base); the naming table's entries `fortressBaseTask` and `descFortressZZ32 = Naming.internalToDesc(internalFortressZZ32)` (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:167`, `:231` at the base); `FortressArrayStore.transaction()`'s answer, which takes the pool's guard (`ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/FortressArrayStore.java:35-37` at the base); F-561's FIELD role as `CodeGen.forVarRef` reads an imported variable's field (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:8383` at the base)
- deviation: the one answer to whether a transaction runs takes the pool's guard into `BaseTask.getCurrentTransaction`, so off the compiled pool it and `inATransaction` answer no transaction where their cast threw `ClassCastException` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java:361-376`); the dead `CodeGen.printString`, beside the `LocalMutableVar.printString` that the section names, is deleted too (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:2974-2978` at the base); none from the specification's spelling
- historical: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java`, `ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/FortressTaskRunner.java`, `ProjectFortress/src/com/sun/fortress/nativeHelpers/runtime.java` (each of the 2012 tree); `compiler/runtimeValues/FortressArrayStore.java` is the revival's: `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/FortressArrayStore.java:1`

Branch `wip/rung-compiled-template-rule-cell-names`, from the base `e95e207f4e`. Two launches worked the rung. The first made the four code commits, ran step 4's programs, the byte oracle and the count stage, and wrote this report; it was stopped while the distance stage ran, and that run was killed at 01:02 UTC (rc=137, its table without a total). The second took over at that head, verified the commits against the tree and the oracle's log, ran nothing again whose log was whole, ran the distance stage again on the same code, ran step 4's programs on the one library, and filled sections 3 and 4. Four code commits, one a step: step 1 `6b30bd5d1f`, step 2 `66aa6ee5e7`, step 3 `6268724453`, step 5 `9350d22731`; step 4 stopped and changed no code. After them the skeptic's `e2197b24aa` reads `FortressTaskRunnerGroup`'s name from the naming table too (`SKEPTIC.md`); it moves the lines of `NamingCzar.java` after `:172` down by three, so this report's citations of that file past there are `9350d22731`'s. Its goal throughout: the compiler does exactly what it did, each decision in one place (P-204). Every class file stays as it was, which the byte oracle shows (section 2); no Fortress program can observe the goal, so no test comes first (the curator's rulings of 2026-12-16; `explorations/coordinator/CLIMB-BATCH-42.md:1584-1593`).

## 1. What changed and why

### Step 1, the template-parameter rule once (`6b30bd5d1f`, CodeGen.java +35 -37)

The function as made: `private static PCNforClosure templateOverFreeTypes(String stem, BASet<VarType> fvts)`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:4947-4959`. It gives the class that the code generator writes for a function expression, a local function or a task, named `stem`: where its code names free type variables, the template `stem⟦T1,...,Tn⟧` (`PCN`), written to the file `stem⟦⟧` (`PCNOuter`), with translation data of tag `FUNCTION_GENERIC_TAG` that gives each `Ti` as a type parameter (`xldata`); else `stem` itself, with no data. It reuses `PCNforClosure`, the holder of exactly these three that `nonCollidingClosureName` fills for a generic function's closure, so no class is added.

The three sites, before (at the base) and after:

| site | before | after |
|---|---|---|
| `forFnExpr` | `CodeGen.java:4972-4983`, the eight lines and a `TODO`, then `dumpClass(classFileName, xldata)` at `:5011` | `:4986-4989`, `templateOverFreeTypes(gensymArrowClassName(...), fvts)`; `dumpClass(names.PCNOuter, names.xldata)` at `:5017` |
| `forLetFn`, in its `localFunctionClosure` | `:5127-5137`; `dumpClass` at `:5164` | `:5134-5137`; `:5163` |
| `delegate` | `:6917-6926`; `dumpClass` at `:6948` | `:6912-6913`; `:6935` |

The copy in `localFunctionClosure`, which `forLetFn` calls for each local function, is the one that the brief places in `forLetFn`. The three copies are deleted. The two copies of function expressions and local functions tested `fvts.size() > 0` where `delegate` tested `fvts != null && fvts.size() > 0`; the function tests both, which no class shows (the oracle, section 2), since `forFnExpr` and `localFunctionClosure` already passed `fvts` to `getFreeVars` before the test. Lines: 35 added (the function, its comment, the three calls), 37 removed.

### Step 2, the run time's class names from the naming table (`66aa6ee5e7`, +31 -29)

| name | before | after |
|---|---|---|
| `BaseTask`'s internal name | text at `CodeGen.java:632`, `:732`, `:755`, `:764`, `:2969`, `:2989`, `:3006`, `:3009`, `:6868` and `VarCodeGen.java:688`, `:693` | `NamingCzar.fortressBaseTask` (`NamingCzar.java:167`) at `CodeGen.java:632`, `:732`, `:755`, `:764`, `:2969`, `:2982`, `:2999`, `:3002`, `:6863` and `VarCodeGen.java:686`, `:688` |
| `BaseTask`'s descriptor | text at `CodeGen.java:755`, `:6796`, `:6798`, `:6870`, `VarCodeGen.java:695`; `Naming.internalToDesc(NamingCzar.fortressBaseTask)` at `CodeGen.java:2648` | the new `NamingCzar.descFortressBaseTask` (`NamingCzar.java:168`) at `CodeGen.java:755`, `:2648`, `:6795`, `:6797`, `:6865`, `VarCodeGen.java:688` |
| the cell's internal name, `com/sun/fortress/compiler/runtimeValues/MutableFValue` | text at `VarCodeGen.java:229`, `:479`, `:513`, `:516` and `CodeGen.java:8196` | the new `NamingCzar.internalFortressMutableFValue` (`NamingCzar.java:255`) at the same five; `descFortressMutableFValueInternal` is now `Naming.internalToDesc` of it (`:256`), where it was a second text |
| the transaction's internal name and descriptor | text at `VarCodeGen.java:462`, `:467` | the new `NamingCzar.fortressTransaction` and `descFortressTransaction` (`NamingCzar.java:171-172`) |

Two commented-out lines of `generateFnExprInit` that spelled `BaseTask`'s name and descriptor (`CodeGen.java:6826-6828` at the base) are deleted with them. `CodeGen.java:8196` is the cell's construction in `generateVarDeclInnerClass`, the declaration whose field step 5 moves; K4's skeptic listed it beside the four of `VarCodeGen` (`explorations/compile-ladder/rung-compiled-cell-access-emitter/REPORT.md:142`).

### Step 3, whether a transaction runs, one answer (`6268724453`, +13 -30)

| place | before | after |
|---|---|---|
| `BaseTask.getCurrentTransaction` (`runtimeSystem/BaseTask.java:357-363`) | casts the thread to `FortressTaskRunner`, answers its task's transaction or null | the one answer (`:357-372`): the current thread's task's transaction, or null outside an atomic block and off the compiled pool |
| `BaseTask.inATransaction` (`:371-379`) | its own cast and its own two tests | `getCurrentTransaction() != null` (`:374-376`) |
| `FortressTaskRunner.inATransaction` (`runtimeSystem/FortressTaskRunner.java:102-104`) | no caller | deleted, with `FortressTaskRunner.transaction()` (`:98-100`), which only it called |
| `FortressArrayStore.transaction()` (`compiler/runtimeValues/FortressArrayStore.java:35-37`) | the pool's guard, then `getCurrentTransaction` | deleted; its three callers (`get`, `put`, `init`) call `BaseTask.getCurrentTransaction()` (`:40`, `:48`, `:56`), and the import of `FortressTaskRunner` goes |
| `runtime.abort()` (`nativeHelpers/runtime.java:38`) | the pool's guard, then `inATransaction` | `BaseTask.inATransaction()` |

Compiled code calls `inATransaction` and `getCurrentTransaction` by name and descriptor as before (`VarCodeGen.java:452-462`), so no class changes. On the pool both answer as before. Off the pool, where the old cast threw `ClassCastException`, they answer no transaction, as the store's and abort's guards answered; compiled code runs on the pool, and the store's test of a thread of no pool passes (below). `ArrayStoreJUTest`, the test that `compiler.md`, "The runtime", gives for an edit of the store, on step 3's build:

    ant testOnly -DtestPattern=ArrayStoreJUTest
        [junit]   testOutsideATransactionOnAThreadOfNoPool(com.sun.fortress.compiler.runtimeValues.ArrayStoreJUTest) OK
        [junit]   testFourTasksAddIntoOneElementInsideAtomic(com.sun.fortress.compiler.runtimeValues.ArrayStoreJUTest) OK
        [junit] Tests run: 8, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.884 sec

### Step 4, the cast after a cell's read: stopped

A program shows the two casts differ (section 4). By the section, the step stops, changes no code, and the program goes to the batch after, with draft row NEW-K3-1.

### Step 5, the dead `printString` and a top-level variable's field at FIELD (`9350d22731`, +12 -28)

`LocalMutableVar.printString` (`VarCodeGen.java:534-539` at the base), which nothing calls, is deleted, with its twin `CodeGen.printString` (`CodeGen.java:2973-2978` at the base), which nothing calls either (a grep of `ProjectFortress/src`, `Library/`, `ProjectFortress/LibraryBuiltin/` and the test folders prints only the two definitions).

A top-level variable's field: `generateVarDeclInnerClass` took the CLASS role's name and wrote the field's descriptor as `Naming.internalToDesc(tyName)` (`CodeGen.java:8176-8178` at the base), and `addTopLevelVarBinding` read it so (`:8298-8318`), where `forVarRef` reads an imported variable's field at FIELD since R-1556's fix (`:8383`). Now `generateVarDeclInnerClass` takes the variable's type (`CodeGen.java:8149-8166`) and writes the field at `Flatten.Role.FIELD`, computing the CLASS name for its cast inside; `addTopLevelVarBinding` reads an immutable variable's field at FIELD (`:8294-8306`); the tuple binding's hidden holder reads its field at FIELD (`:8256`), and its callers pass the type (`:8213`, `:8260`, `:8270`). The two spellings answer the same for every type: `jvmTypeDesc`'s CLASS and FIELD roles differ only in `withLSemi`, and each arm of `jvmTypeDesc` with `withLSemi` gives `Naming.internalToDesc` of its arm without it, or the entry of `specialFortressDescriptors`, which holds `Naming.internalToDesc` of `specialFortressTypes`' entry (`NamingCzar.java:592-597`, `:1602-1700` at the base); read in the code, and the oracle shows it in the corpus. A mutable variable's `MutableStaticBinding` keeps its CLASS name, a cast target, which section 4 leaves.

## 2. What shows the goal met: the byte oracle

No Fortress program can observe the goal: a consolidation changes no class file and nothing that a program does. What shows it met is the byte oracle, `explorations/coordinator/tools/byte-oracle/oracle.sh` (K1's script, moved there at `2489c1ab0b`), run once on the final tree, the last commit of code `9350d22731`, against the run's base build, each side compiling its own tree cold into empty caches (F-570's rule of work), with the gate's 24 atomic programs among its corpus, which alone emit a cell's transaction route and a task's cell:

    nohup nice -n 19 bash -c '( explorations/coordinator/tools/byte-oracle/oracle.sh /home/user/fortress-base42d /home/user/fortress-compiled-template-rule-cell-names /home/user/fortress-compiled-template-rule-cell-names/tmp/rung-compiled-template-rule-cell-names/oracle ) > tmp/rung-compiled-template-rule-cell-names/oracle-run.txt 2>&1; echo EXIT=$? >> ...' &

Its lines (started 23:02 UTC, ended about 00:43 UTC; each side's one-library step 1136 s and 1224 s, at a load average of 15 to 26 on 4 CPUs):

    base one-library exit=0 1136s
    base atomic runs PASS without FAIL: 24 of 24
    head one-library exit=0 1224s
    head atomic runs PASS without FAIL: 24 of 24
    TOTAL jars 339, entries 34740, classes 27257, jars differing 0
    FLIPS 52, caught 52
    EXIT=0

Every step exited 0 on both sides; the five programs' runs printed their PASS lines on both. The 339 jars are the prelude's, the one library's fourteen components, the CC64 programs' and the three quick checks' own, their native wrappers, the classes that each run stamped (`expanded.jar`), and the 24 atomic programs' jars and stamped classes, for instance:

    same atomic/caches/bytecode_cache/fortress.CompilerBuiltin.jar: 305 entries (241 classes), 0 differ, 0 in one only
    same cc-CC64Mandelbrot/bytecode_cache/fortress.FortressLibrary.jar: 2559 entries (1585 classes), 0 differ, 0 in one only
    same atomic/caches/bytecode_cache/AtomicFieldCompiled.jar: 18 entries (16 classes), 0 differ, 0 in one only
    same exp/AtomicFieldCompiled/expanded.jar: 32 entries (32 classes), 0 differ, 0 in one only

The negative control read one jar of each earlier part of the set and each atomic program's jar and stamped classes with one bit flipped, on the head side in memory: 52 flips, 52 caught (`tmp/.../oracle/negative-control.txt`, its first lines `DIFFER atomic/caches/bytecode_cache/AlsoArmThrowsJoinsCompiled.jar: 13 entries (13 classes), 1 differ, 0 in one only` and `differs: AlsoArmThrowsJoinsCompiled$Boom.class`).

What the corpus emits of each step's sites, from the head side's jars (`unzip -Z1` of every jar under its `bytecode_cache/` folders): 788 closure classes (`$fn@`, function expressions and local functions), 409 of them templates `...⟦⟧.class`, each with its `...⟦⟧.xlation` entry, the translation data that `templateOverFreeTypes` makes; 40 task classes (`$task@`), 8 of them templates, `CovariantCollection$task@0⟦⟧.class` among them. So each branch of the one function is compared, the template and the plain class, for closures and tasks; the corpus's cells and transactions are the atomic programs' (F-570), and the top-level variables' fields are every component's. No class file differs, so no step of the ladder needs a difference explained.

## 3. The stages

Both stages ran once on the final code, `9350d22731`, with no checker timing: the rung edits the code generator and the run time, not the checker (the section's "The stages"). No code changed after either start.

The count, started 00:44 UTC by the first launch on `9350d22731` (`explorations/coordinator/tools/checker-count/run.sh tmp/.../checker-count-postedit.txt tmp/.../cc-post`, EXIT=0), against the last landed gate's table, `explorations/compile-ladder/climb-batch-42c/gate/checker-count.txt`:

    diff explorations/compile-ladder/climb-batch-42c/gate/checker-count.txt tmp/.../checker-count-postedit.txt && echo "count tables equal"
    count tables equal

Its table: each of the fourteen apis 0, `#total 0`, `#locations 0`, `#crash none`, `#shadow matches the tracked StaticChecker`.

The distance, started 06:00 UTC by the second launch on `9350d22731` (`explorations/coordinator/tools/distance/run.sh tmp/.../distance-postedit.txt tmp/.../dist-post`, EXIT=0; the first launch's run, started 00:54, was killed at 01:02 with rc=137 and no total, and is not used):

    #total	0
    #crash	none
    #seconds	410	FortressLibrary 238
    #machine	nproc=4; Intel(R) Xeon(R) Processor @ 2.10GHz; 2100.000 MHz; load at start 6.96 7.92 5.91; openjdk version "25.0.5.1" 2026-11-17; FORTRESS_THREADS=1
    #shadow	every shadow edit matched the tracked sources

Every `#kind` row is 0. Against the last landed gate's table:

    explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42c/gate/distance.txt tmp/.../distance-postedit.txt
    DISTANCE SAME   0

No site moved: `dist-post/errors.tsv` holds its header line alone, as the per-site list `explorations/compile-ladder/gate/distance-sites.tsv` does. The shadow patch's anchors in `CodeGen.java` matched the edited sources (`#shadow every shadow edit matched the tracked sources`), so the gate's distance stage meets no moved anchor.

## 4. The cast after a cell's read: the programs, and the step stopped

The two casts: `MutableStaticBinding.pushValue`, which `MutableFieldVar` inherits, casts by `InstantiatingClassloader.generalizedCastTo` to a name that `CodeGen` computes (`VarCodeGen.java:330-333`); `LocalMutableVar` and `MutableTaskVarCodeGen` cast by `castCellValue` (`VarCodeGen.java:405-410`), which casts a tuple by `generalizedCastTo` and every other type by `CHECKCAST`.

At a union type the two emit the same, nothing: `castCellValue`'s `CHECKCAST` goes through the code generator's method visitor, whose `ManglingMethodVisitor.visitTypeInsn` turns a `CHECKCAST` at a `Union⟦...⟧` into `generalizedCastTo` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/ManglingMethodVisitor.java:122-132`; `CodeGenClassWriter.visitCGMethod` wraps it, `CodeGenClassWriter.java:121-128`), and `generalizedCastTo` erases a union (`InstantiatingClassloader.java:2443-2444`). Read in the code; and no program can declare a cell at a union type, since a mutable variable is declared with its type (`Specification/basic/variables.tex:78-96`) and no type is written as a union. At a type parameter both emit `CHECKCAST T`, which the loader rewrites at each instance.

At an arrow type they differ: `castCellValue` emits `CHECKCAST` to the arrow's interface, `generalizedCastTo` a call of the arrow's `castTo`, which returns the value where it implements the interface and wraps it otherwise (`InstantiatingClassloader.java:1416-1474`, `:2451-2472`). An arrow type is contravariant in its parameter type (`Specification/basic/types-vals-vars.tex:455-465`), so a function of type `Any -> ZZ32` is a value of type `ZZ32 -> ZZ32`, and its closure implements only its own arrow's interface. Four programs, one per kind of cell, each assigning such a function and calling it (the one that shows the failure, `CellArrowLocal.fss`):

    component CellArrowLocal
    export Executable
    (* A local var at an arrow type read after a write of a function of a strict subtype. *)
    run(): () = do
      var f: ZZ32 -> ZZ32 := fn (x: ZZ32): ZZ32 => 1
      f := fn (x: Any): ZZ32 => 8
      println(if f(3) = 8 then "PASS" else "FAIL" end)
    end
    end

`CellArrowCaptured` is the same with the read inside a function expression, `g = fn (): ZZ32 => f(3)`, then `g()`; `CellArrowTop` declares `var f: ZZ32 -> ZZ32 = fn (x: ZZ32): ZZ32 => 1` at the top level; `CellArrowField` an `object Holder(var f: ZZ32 -> ZZ32)` whose method assigns `fn (x: Any): ZZ32 => 8` and whose other method calls `f(3)`.

On the base, through the old code (`OLD=explorations/coordinator/tools/old-fortress.sh`, `$OLD /home/user/fortress-base42d tmp/.../old-caches compile P.fss`, then `run P`), compiled on the compiler's prelude:

    CellArrowTop compile=0 run=0: PASS
    CellArrowField compile=0 run=0: PASS
    CellArrowLocal compile=0 run=1: ClassCastException: class CellArrowLocal$\=fn@6\!8-8\!2 cannot be cast to class \=Arrow?com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32,com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32?
    CellArrowCaptured compile=0 run=1: ClassCastException: class CellArrowCaptured$\=fn@6\!8-9\!2 cannot be cast to class \=Arrow?com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32,com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32?

On the rung's tree at step 3's commit `6268724453`, after the library order, by `bin/fortress compile P.fss` and `bin/fortress run P`: the same four lines, word for word. The captured case dies in the closure's `apply` (`at CellArrowCaptured$\=fn@7\!7-9\!2.apply(CellArrowCaptured.fss:7)`), where `MutableTaskVarCodeGen` reads the cell. Under walk on the base (`$OLD /home/user/fortress-base42d tmp/.../old-caches P.fss`), each of the four prints `PASS`, exit 0.

On the one library, base and tree alike: each side compiled and ran the four programs with `FORTRESS_LIBRARY=one` and a copy of the one-library caches that the byte oracle built for it (`tmp/.../oracle/base/one`, `tmp/.../oracle/head/one`), the base through the old code (`FORTRESS_LIBRARY=one $OLD /home/user/fortress-base42d <copy> compile P.fss`, then `run P`), the tree at its final code `9350d22731` by `bin/fortress` with `FORTRESS_CACHES` the copy, each under `timeout -k 5 120`:

    base one CellArrowTop compile=0 run=0: PASS
    base one CellArrowField compile=0 run=0: PASS
    base one CellArrowLocal compile=0 run=1: ClassCastException
    base one CellArrowCaptured compile=0 run=1: ClassCastException
    head one CellArrowTop compile=0 run=0: PASS
    head one CellArrowField compile=0 run=0: PASS
    head one CellArrowLocal compile=0 run=1: ClassCastException
    head one CellArrowCaptured compile=0 run=1: ClassCastException

The cause lines are the prelude's, word for word, as `Caused by: java.lang.ClassCastException: class CellArrowLocal$\=fn@6\!8-8\!2 cannot be cast to class \=Arrow?com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32,com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32?` at `CellArrowLocal.run(CellArrowLocal.fss:7)`, and the captured case in `CellArrowCaptured$\=fn@7\!7-9\!2.apply(CellArrowCaptured.fss:7)`. The cast is the code generator's, not the library's, so the library changes nothing of it.

So the two readings differ, and by the section the step stops: no cast is made one, `castCellValue` and `generalizedCastTo` both stay, and the program goes to the batch after. What the program must do is settled: the specification makes the assignment valid and walk, the top-level `var` and the `var` field run it; the defect is draft row NEW-K3-1 (section 11). It has two halves: `CodeGen.forAssignment` stores the function uncast, where a declaration casts its first value to the declared arrow type as it stores it (`forExprsSerial`'s `conditionallyCastParameter`, `CodeGen.java:7001`), so `var f: ZZ32 -> ZZ32 := fn (x: Any): ZZ32 => 8` runs (the skeptic's program, `SKEPTIC.md`); and `castCellValue`'s non-tuple arm refuses it at the read. Its fix and the consolidation are one change for the batch after, by one of two ways: `castCellValue` replaced by `generalizedCastTo` of the CAST_TARGET name, every cell then casting the same way, which wraps such a function again at each read; or `forAssignment` casting as a declaration does, which wraps it once, every cell's read then one plain cast but at a tuple. Either changes the class files of every program with a mutable local or captured cell of arrow type, which none of the oracle's corpus holds by the corpus's emitted casts (not counted), and needs its test written first, since a program observes it.

## 5. Where the fix belongs, and the precedent search

The map (`explorations/coordinator/map/modules-and-phases.md`, section B.11, the runtime; the code generator's closures and tasks in `compiler/codegen/`) places each decision where the brief names it: the class names and translation data in `CodeGen`, the run time's class names in the naming table `NamingCzar`, the compile-time front's table that `CodeGen`'s other sites already read, and the answer to whether a transaction runs in the run time's `BaseTask`, the class that compiled code calls.

The precedents: for one function over a closure class's names, `CodeGen.nonCollidingClosureName` (`CodeGen.java:4816-4851` at the base), which fills a `PCNforClosure`; its other caller sites (`:3686`, `:4623`, `:4873`, `:6223` at the base) build a generic function's or method's closure from its own static parameters (`NamingCzar.genericDecoration`), a different rule from the free type variables, and stay. For a naming-table entry and its descriptor, the table's pairs `internalFortressZZ32` and `descFortressZZ32` (`NamingCzar.java:208`, `:231` at the base): 21 descriptors of the table are made by `Naming.internalToDesc` of their internal name, and `descFortressMutableFValueInternal` was the one cell entry written as a second text (`:249-250`). For the one answer with the pool's guard, `FortressArrayStore.transaction()` (`:35-37`). For FIELD, `forVarRef`'s imported variable (`CodeGen.java:8383`), the precedent that R-1556's fix set (`explorations/compile-ladder/rung-compiled-overload-tag-once/SKEPTIC.md:67`).

## 6. What the specification settles

No rule of the language changes. The program of section 4 reads `Specification/basic/types-vals-vars.tex:455-465`, "Arrow Types": "Arrow types are covariant in their return type and exception types and contravariant in their parameter type", so `Any -> ZZ32` is a subtype of `ZZ32 -> ZZ32`, and the assignment is valid (`Specification/basic/expressions/bindings.tex`, "Assignments").

## 7. The old code against the new

- The byte oracle, base build against the final tree (section 2).
- The four programs of section 4: compiled on the base and on the tree, on the compiler's prelude and on the one library, the same results; under walk on the base, each `PASS`.
- `ArrayStoreJUTest` on step 3's build (section 1).

## 8. Sentences made false

Of the specification: none. `grep -rn '~<row>' Specification --include=*.tex` has no row to run: the rung closes none.

Of FACTS (the words that make each true are in `record.md`):

- F-575: "The read's cast stays each class's: `generalizedCastTo` in `MutableStaticBinding`, `castCellValue` in the other two, which differ at a union and an arrow type (read in the code; no run shows a program that they treat differently)." A run shows one now, at an arrow type, and at a union the two emit the same (section 4).
- F-575: "Limits: the run time decides whether a transaction runs in four places of its own (`runtimeSystem/BaseTask.java`, `FortressTaskRunner.java`, `compiler/runtimeValues/FortressArrayStore.java`, `nativeHelpers/runtime.java`)." Now one place, `BaseTask.getCurrentTransaction`.
- F-117: "a mutable variable of arrow type or of tuple type compiles and runs." A mutable local of arrow type, captured or not, dies when read after an assignment of a function of a strict subtype (section 4); the base does the same, so the sentence was false before the rung, and the rung's program shows it.

Of the skill: none. `compiler.md`, "The runtime", says that "the generated code calls `BaseTask.inATransaction()`" before a cell's access and that the store "calls the transaction's methods `TXReadSlot` and `TXWriteSlot`"; both stay true.

## 9. Points to report

Each is a point of the brief's list; none holds the push: every step is reversible, and none acts against a decision on record.

- **The function as made:** `templateOverFreeTypes(String stem, BASet<VarType> fvts)`, `CodeGen.java:4947-4959`; the three sites before and after, each copy deleted, and the lines added and removed: section 1, step 1 (+35 -37).
- **Each name read from the table, each answer made one:** section 1, steps 2 and 3, with their tables by file and member, before and after (+31 -29; +13 -30).
- **The cast's program:** section 4. Its run on the base and on the tree, the same: two cells cast by `generalizedCastTo` run, two cast by `castCellValue` die with `ClassCastException`. The step stopped. This is the section's reserved point, "A program of step 4 that shows the two casts differ"; its draft row is NEW-K3-1.
- **The byte oracle's lines:** section 2.
- **The count's and the distance's tables after the change:** section 3.
- **The drift check's places:** section 13.
- **Each open row that cites an edited file, and why it stays:** section 12.
- **The files edited, and each sentence of FACTS and of the skill made false:** the historical line above; section 8; the words that make each true are in `record.md`, "FACTS.md".
- Beside the list, step 5 deletes the dead `CodeGen.printString` too, a decision (section 10, decision 8), and step 3 changes what the two answers give off the compiled pool (decision 6).

## 10. Decisions

1. **The one function reuses `PCNforClosure`.** The class already holds exactly the triple, the instance's name, the template file's name and the translation data, and `nonCollidingClosureName` fills it for a generic function's closure (`PCNforClosure.java:5-11`; `CodeGen.java:4816-4851` at the base). Ways not taken: a new holder class, a second class for one triple; three out-parameters, which Java lacks.
2. **The function takes the stem, not the gensym.** The two stems are made otherwise: an arrow class's from the component and the span (`NamingCzar.gensymArrowClassName`), a task's from a counter (`NamingCzar.gensymTaskName`), each with its own set of names taken. Way not taken: the function choosing the gensym by a flag, against F-561's rule that a position takes no flag.
3. **The function in `CodeGen`, static, before `forFnExpr`.** The translation data is the code generator's (`CodeGen.xlationData`), and its three callers are there. Ways not taken: `NamingCzar`, the naming front, which makes names but no translation data; `runtimeSystem/Naming`, which the loader runs and which would then reach `BASet<VarType>`, a type of the syntax tree.
4. **The function tests `fvts != null && fvts.size() > 0`, `delegate`'s form.** Way not taken: the other two's `fvts.size() > 0`, under which `delegate`'s null would throw. No class shows the difference (section 2).
5. **The naming table's new entries are text internal names, each descriptor `Naming.internalToDesc` of its name,** as `fortressBaseTask` is text and the table makes 21 of its descriptors so (`NamingCzar.java:208`, `:231` at the base). Ways not taken: `org.objectweb.asm.Type.getInternalName(BaseTask.class)`, which the table uses for two buffered streams, and which would load the run time's classes into the naming front's static initializer; `Naming.internalToDesc(NamingCzar.fortressBaseTask)` at each site, as `:2648` had, a spelling at each site; renaming `descFortressMutableFValueInternal`, which twelve readers name, for its name alone.
6. **The one answer to whether a transaction runs is `BaseTask.getCurrentTransaction`, with the pool's guard in it, and `inATransaction` reads it.** Compiled code calls both by name and descriptor (`VarCodeGen.java:452-462`), so both stay, and one must read the other; the store's answer already took the guard (`FortressArrayStore.java:35-37` at the base). Off the pool the two now answer no transaction where the cast threw `ClassCastException`; no compiled access runs off the pool, and `ArrayStoreJUTest`'s thread of no pool passes. Ways not taken: a third method beside the two, which compiled code does not call; the cast kept, with the guard left in the store and in `abort`, the pool's test written twice beside the one answer.
7. **Step 4 stopped, as the section asks where the program shows the two casts differ.** Way not taken: `generalizedCastTo` made the one cast now. It is the fix of NEW-K3-1, a change of the class files of every mutable local or captured cell of arrow type and of what such a program does, which a program observes and so takes its test first, and which the section leaves to the batch after.
8. **Step 5 deletes `CodeGen.printString` with `LocalMutableVar.printString`.** The two are one dead helper written twice; `CodeGen`'s stands between `forAtomicBlockHelper` and `forAtomicBlock` (`CodeGen.java:2973-2978` at the base), in the region of the run time's names that the section gives the rung (`:2969-3009`), and a grep finds no caller of either. Way not taken: `CodeGen`'s left for the batch after, which leaves the copy that the drift check would find.
9. **`generateVarDeclInnerClass` takes the variable's type and computes both roles inside.** Its three callers then pass the type, and no caller computes a name that only the callee uses. Ways not taken: a field descriptor's parameter beside the CLASS name, each caller computing two roles; FIELD at the writer alone, leaving `addTopLevelVarBinding`'s reader and the tuple holder's reader at `Naming.internalToDesc` of the CLASS name, two spellings again.
10. **A mutable top-level variable's cast name stays at CLASS** (`CodeGen.java:8302`), where `forVarRef`'s imported binding passes CAST_TARGET (`:8373`): the cast is step 4's, which stopped; the two roles give one name. For the batch after, with NEW-K3-1.
11. **NEW-K3-1's home is a draft row that carries its probe, not a gated `XXX` test** (section 11): fork X18. Way not taken: home 2's `XXX` pair in `compiler_tests/`, a second file beside the family's home.
12. **Not moved: `FortressTaskRunnerGroup`'s name** (`CodeGen.java:730`, `:733`, `:743`), the payload classes' names across the compiler, and the unit tests' literal owners (`ArmInLineJUTest.java:89`, `LocalTransactionCheckJUTest.java:75`). The section names three classes; a unit test's literal checks the emitted owner against a text of its own, which reading the table would make check nothing. Reported for the batch after (section 13).
13. **The rows that cite the edited files stay** (section 12), by fork X3: a consolidation's section fixes no row.
14. **The interpreter's suite on the compiled path was not run:** no class file changes, so no program can start to pass (section 14).
15. **The second launch ran the distance stage again and nothing else of the first's.** The first's distance log ended without a total (rc=137, killed at 01:02 UTC), so its step was not done; the count's and the oracle's logs were whole (EXIT=0, their verdict lines present) on the same code, so neither ran again (the skill's session.md, "After an interrupt or a stop of the process"). Way not taken: the oracle and the count run again, a repeat of whole results on unchanged code.
16. **Step 4's programs run on the one library too, each side with a copy of the one-library caches that the oracle built for it.** The report held a place for it, and the row's claim is the compiled path's, which moves onto the one library at the switch-over; the copies need no build. Ways not taken: the row left as the prelude's alone; a fresh one-library build in the worktree, about 20 minutes, for caches that the oracle had made from the same code.
17. **R-1478's and R-1533's moved citations given as whole lines, not notes.** Each note took its row past the ledger's limits by `ledger.py check --rows` (section 12). Way not taken: the citations left stale for a later rewrite.

No decision of the curator is acted against; each choice is within P-204 and the section.

## 11. Defects, and their homes

- **NEW-K3-1**, a compiled mutable local of arrow type, captured or not, dies with `ClassCastException` when read after an assignment of a function of a strict subtype (section 4). Home: a draft row in `record.md`, reproducer `none`, its notes pointing to section 4's programs, commands and output. The specification settles the answer (home 2 of `tests-writing.md`, "How a defect is recorded", would write a gated `XXX` test), but the batch's fork X18 holds for every rung's tests: "A case that a defect still breaks waits for the rung that fixes it, test first, and its row carries its probe" (`explorations/coordinator/CLIMB-BATCH-42.md:1563`), and the brief asks a draft row for this program ("Rows"). Its family home is `compiler_tests/VarFieldAssignedSubtypeRun.fss`, the compiled test of an assignment of a value of a strict subtype, which the fixing rung extends to locals and captured locals at an arrow type.

No other defect was measured. Read in the code, no run shows it: off the compiled pool, the base's `BaseTask.inATransaction()` and `getCurrentTransaction()` threw `ClassCastException` (the cast at `runtimeSystem/BaseTask.java:358`, `:372` at the base); step 3 answers no transaction there (a decision, section 10).

## 12. Open rows that cite a file the rung edits, and why each stays

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` for each edited file:

- `compiler/codegen/CodeGen.java`: R-1255, R-406, R-320, R-375, R-594, R-1212, R-1257, R-1310, R-1389, R-1420, R-1422, R-352, R-353, R-526, R-304, R-377, R-701, R-964, R-995, R-1001, R-1055, R-1067, R-1070, R-1088, R-1106, R-1203, R-1204, R-1217, R-1218, R-1219, R-1230, R-1245, R-1251, R-1344, R-1345, R-1475.
- `compiler/NamingCzar.java`: R-320, R-365, R-339, R-845, R-995, R-1495.
- `runtimeSystem/BaseTask.java`: R-1471 (a draw of `drandom` inside a retried `atomic` block draws again).
- `compiler/runtimeValues/FortressArrayStore.java`: R-1478 (a read of an element never written stops the program with an error that no `catch` takes), R-1533 (a failed block's writes to an object that it allocated are discarded).
- `compiler/codegen/VarCodeGen.java`, `runtimeSystem/FortressTaskRunner.java`, `nativeHelpers/runtime.java`: none.

Each stays. Each is a defect of a construct that the rung's edits do not reach (an object expression, a `tryatomic`, a contract, a typecase's pattern, a generic or overloaded function's value, a draw, an element's read), or of a place that they reach without changing what it does: the rung changes no class file and no answer on the pool, and its section, a consolidation, fixes no row (fork X3, P-180: "Each rung fixes the open ledger rows that cite the files that it edits and need no decision, or says in its report why a row stays"). R-1478 and R-1533 cite lines of `FortressArrayStore.java` that step 3 moved by six (`:45-50` now `:39-44`, `:52-57` now `:46-51`); `record.md` gives each row's whole new line with the citation moved, linted, since a note would pass the ledger's limits. NEW-K3-1, which the rung files, stays: its step stopped.

## 13. The drift check's places

The sites that the diff adds or widens, of the five kinds: a mangled name or a naming-table entry (the template's class and file names in `templateOverFreeTypes`; the five entries of `NamingCzar`); the declaration that a read runs (the one answer, `BaseTask.getCurrentTransaction`); a value's representation at a field (the FIELD role at the top-level variable's writer). For each, the search of `ProjectFortress/src/com/sun/fortress` on the final tree:

- **The template's names and data:** `grep -rn 'addKindAndNameToStaticParams(Naming.XL_TYPE\|LEFT_OXFORD + Naming.RIGHT_OXFORD' ProjectFortress/src/com/sun/fortress`: the function's two lines (`CodeGen.java:4953`, `:4956`); the rest name a generic function's template by its own static parameters, another rule: `OverloadSet.java:1531` (`ownGenericFunctionName`), `:1913` (`generateCall`), `:2412` (`generateAnOverloadDefinitionInner`), `CodeGen.java:10071` (`openedSizeCall`), and the loader's reading of such a name, `RTHelpers.java:197`. `xlationData(` with another tag is an object's, a trait's or an `opr` parameter's template (`CodeGen.java:6161`, `:7206`, `:7425` at the base). No copy of the eight lines is left.
- **The three classes' names:** `grep -rn 'runtimeSystem/BaseTask\|runtimeValues/MutableFValue\|runtimeSystem/Transaction\b'`, outside walk's own `interpreter/`: `NamingCzar.java:167`, `:171`, `:255`, the entries, and `ArmInLineJUTest.java:89`, a unit test's literal owner. The dotted spellings in `Library/`, `ProjectFortress/LibraryBuiltin/` and the tree: none. Walk's `interpreter/evaluator/tasks/BaseTask.java` is walk's own class.
- **Whether a transaction runs:** `grep -rn 'inATransaction\|getCurrentTransaction\|\.transaction() != null\|transaction() == null'`, outside walk: the one answer and its reader (`BaseTask.java:361`, `:374-375`), the emitter's two calls (`VarCodeGen.java:454`, `:461`), the store's three calls (`FortressArrayStore.java:40`, `:48`, `:56`), `runtime.java:38`, and unit tests. Inside `BaseTask`, `startTransaction`, `endTransaction` and `leaveTransaction` read the task's own field to begin, commit or leave its transaction (`BaseTask.java:321`, `:330`, `:411`), which they hold already; none decides whether an access goes through one.
- **The cast after a cell's read:** two, `castCellValue` and `generalizedCastTo` (`VarCodeGen.java:405-410`, `:333`): step 4 stopped (section 4), for the batch after.
- **A top-level variable's field:** `grep -n 'Flatten.Role.FIELD\|internalToDesc(tyName)' CodeGen.java`: the writer (`:8166`), the two readers in the declaring component (`:8256`, `:8305`) and the importer's (`:8368`) take FIELD; no `internalToDesc(tyName)` is left.

Places left, for the batch after (as the skeptic's search and fix leave them; `FortressTaskRunnerGroup`'s name in the component's `main` reads the table since `e2197b24aa`): the run-time classes' names still text in declarations outside the section, in `CodeGen.java` `LabelExit` (`:2849`), `FException` and `FValue` (`:3286-3440`), `BAlongTree` (`:4085`, `:4091`, a second copy of `Naming.CACHE_TABLE_TYPE`), `Naming` (`:8017`) and the payload classes (`:7143`, `:7155`, `:7160`, `:9843-9844`), and the payload classes in `compiler/nativeInterface/FortressMethodAdapter.java` and `compiler/asmbytecodeoptimizer/`; the mutable top-level variable's cast name at CLASS where the importer's is CAST_TARGET (`CodeGen.java:8302`, `:8373`), with the cast.

## 14. The suite on the compiled path, the tests, the names added

- The interpreter's suite on the compiled path: no class file changes (section 2), so no program that step 7's list leaves out can pass by this change; the list of such programs is empty, and `suite-compiled/run.sh` was not run.
- Tests: none added. A consolidation has no wrong behaviour that a test written first could catch (the curator's rulings of 2026-12-16); the oracle shows the goal, and the step-4 program's case waits for its fixing rung (section 11). No whole suite was run: the edit changes no Java or Scala of the checker or of walk, nor a phase that both share; the gate runs the suites and the four-thread atomic runs, and the oracle compiled and ran the atomic programs at one thread (section 2).
- Names added, each grepped in `ProjectFortress/src/com/sun/fortress/`, both test corpora, `Library/` and `ProjectFortress/LibraryBuiltin/` for a competing declaration: `templateOverFreeTypes` (only `CodeGen.java`), `descFortressBaseTask`, `fortressTransaction`, `descFortressTransaction`, `internalFortressMutableFValue` (only `NamingCzar.java`, where declared, and their readers in `CodeGen.java` and `VarCodeGen.java`). None competes.

## 15. The checks, and their three answers

- **The byte oracle** (section 2): it catches a generated class with other static parameters or names, a transaction read otherwise in emitted code, a cast that differs, or a field at another descriptor, each a different class file; nothing else that runs catches a class file that changes while every program still passes; it is the smallest such check, as the section gives it.
- **The program of step 4** (section 4): it catches a cast that the two readings give differently at a union or an arrow type, which no program of the oracle's corpus holds; nothing that runs catches it; four small programs, one per kind of cell, are the smallest that show each reading.
- **The stages** (section 3): they catch an anchor of the distance stage's shadow patch in `CodeGen.java` that the edits move, which the gate's distance stage would show as a crash; nothing earlier runs them on this tree; one count and one distance run.
- **`ArrayStoreJUTest`** (section 1, step 3): it catches the store reading a transaction otherwise, inside one, outside one or off the pool; the gate's unit tests run it too, later; `compiler.md`, "The runtime", gives it for an edit of the store, one class of 8 tests, 22 s.

## 16. Revival change

None: the rung changes no behaviour of the team's Fortress on either path; the defect that its program shows is recorded, not changed.
