# Skeptic's check of rung K3, `rung-compiled-template-rule-cell-names`

approved

Head judged `274bf66d71`, the worker's last commit; its last commit of code `9350d22731`. My commits: `e2197b24aa` (one fix of the code), `b2303c3df4` and `9cf22e99ce` (corrections of `REPORT.md` and `record.md`), and this file. The report's count and distance tables are those of the worker's head; I ran no stage after my fix. The distance stage's shadow patch has one anchor in `CodeGen.java`, the line `NamingCzar.OverloadNames overloaded_names_and_sigs = ...` (`explorations/coordinator/tools/distance/shadow-patch.py:201`), which neither the rung nor my fix touches.

The rung is right: every step that it took leaves every class file as it was, by the worker's byte oracle and by mine on the final code, and by 14 jars of my own programs. Step 4 stops as its section asks. None of my fixes is contested.

## The findings and the fixes

1. **`FortressTaskRunnerGroup`'s name was still text in a declaration that the rung edits** (`compiler/codegen/CodeGen.java:730`, `:733`, `:743` at `274bf66d71`, in `generateMainMethod`, three times between two `BaseTask` names that step 2 moved). The worker reported it for the batch after (its decision 12: the section names three classes). The section's "For the skeptic" settles it: "a run-time class's name written as text, ... left anywhere in the tree, is a finding", the drift check has the rung fix a finding whose place its section holds, and the section's "Overlaps by file" gives K3 "the run time's names (:632, :732-764, ...". Fixed in `e2197b24aa`: `NamingCzar.fortressTaskRunnerGroup` (`compiler/NamingCzar.java:175`), read at the three places. No program can observe it; the byte oracle on `e2197b24aa` shows it right (below). Settled, not contested: no argument of the worker's is for a behaviour, and none changes.
2. **The comment of `BaseTask.getCurrentTransaction` said that `abort` reads it there**, where `nativeHelpers/runtime.java:38` reads `inATransaction`. Corrected in the same commit (`runtimeSystem/BaseTask.java:357-360`).
3. **NEW-K3-1's mechanism held one half of the defect, and the report took the one way that follows from it.** A local declared `var f: ZZ32 -> ZZ32 := fn (x: Any): ZZ32 => 8` runs (my `SkCellInit`): a declaration casts its first value to the arrow type as it stores it (`forExprsSerial`'s `conditionallyCastParameter`, `CodeGen.java:7001`; `javap` of `SkCellInit.class` shows `AbstractArrow?...?.castTo` before `MutableFValue.setValue`, then `checkcast` at the read), and `CodeGen.forAssignment` (`:2929`) stores uncast. So the fixing rung has two places, the read, which wraps the function again at each read, or the store, which wraps it once; the report named the read alone. Corrected in `b2303c3df4` in `REPORT.md` (section 4) and `record.md` (finding 4, the draft row, linted: only the number rule fails, as for every draft row; the FACTS sentence for F-575).
4. **The places left for the batch after were incomplete.** My search found, outside the section's declarations, the names of other run-time classes written as text; `b2303c3df4` lists them in `REPORT.md`, section 13, and `record.md`, finding 2.

## The byte oracle on the final code

The section has the oracle run once by the worker and once by me. Mine ran on `e2197b24aa` against the base build, each side cold, started 14:08 UTC on 2026-12-22:

    explorations/coordinator/tools/byte-oracle/oracle.sh /home/user/fortress-base42d /home/user/fortress-compiled-template-rule-cell-names <tree>/tmp/rung-compiled-template-rule-cell-names/skeptic/oracle
    base atomic runs PASS without FAIL: 24 of 24
    head atomic runs PASS without FAIL: 24 of 24
    TOTAL jars 339, entries 34740, classes 27257, jars differing 0
    FLIPS 52, caught 52
    EXIT=0

Every step exited 0 on both sides, and the 24 atomic programs' jars and stamped classes are among the 339.

## The programs, and the reserved points

My programs, each compiled by the base build (`old-fortress.sh`) and by the rung's build at `e2197b24aa`, on the compiler's prelude; `SkOneStore` on the one library, in copies of the caches that the worker's oracle built for each side:

| program | what it holds | base | rung | walk |
|---|---|---|---|---|
| `SkTemplates` | function expressions, local functions and tasks over one and two type parameters, and with none; a captured cell at `T` | PASS at 1 and 4 threads | the same | PASS |
| `SkVars` with `SkVarsLib` | top-level variables of tuple, nested tuple, arrow, generic object and number types, immutable and `var`, tuple bindings with a wildcard and with `var`, declared and imported, imported ones assigned | PASS at 1 and 4 | the same | PASS |
| `SkAtomic` | a top-level `var`, a `var` field, a captured local in nested and parallel `atomic` blocks, and in the arms of a tuple | PASS at 1 and 4 | the same | PASS |
| `SkInitCell` | a numeral coercion with cells and an `atomic` block, which runs in the component's static initializer | PASS | the same | PASS |
| `SkOneStore` | array elements and a cell in and out of `atomic`, `abort()` in each place | PASS at 1 and 4 | the same | not run |
| `SkCellInit` | a local's first value a function of a strict subtype | PASS | the same | PASS |
| `SkCellNamed` | the assignment of a named function of a strict subtype | `ClassCastException` | the same | PASS |
| `SkCellTuple` | a local of a tuple type whose element is such a function, assigned | PASS | the same | PASS |
| `SkCellParam` | a local and a `var` field at a type parameter whose instance is an arrow type | PASS | the same | PASS |
| `SkCellUnion`, `SkCellUnionT` | a mutable local whose type is left to be inferred from two branches | refused, 'The type of u is required.' | not run | not run |

The jars of the fourteen compiled components, the worker's four cast programs among them, compared by the oracle's own `jarcmp.py`: 'TOTAL jars 14, entries 108, classes 93, jars differing 0'.

The section has two reserved points.

- **A program that shows the two casts differ.** The worker's four programs, run by me on the base and on the rung at 1 and 4 threads: `CellArrowTop` and `CellArrowField` PASS, `CellArrowLocal` and `CellArrowCaptured` `java.lang.ClassCastException`, the same on both. The step stops rightly. The two `SkCellUnion` programs show the worker's claim that no program declares a cell at a union type: both forms of a mutable variable need its type written.
- **A class file that differs in the oracle.** None.

## The drift check

Each site that the diff adds or widens, and my own search of `ProjectFortress/src` for what it decides:

- **A generated class's template and translation data** (a mangled name): `CodeGen.templateOverFreeTypes` (`:4947-4959`), its callers `:4986`, `:5134`, `:6912`. A grep for `FUNCTION_GENERIC_TAG`, `addKindAndNameToStaticParams`, `LEFT_OXFORD + ... RIGHT_OXFORD` and `new PCNforClosure` finds no fourth copy of the eight lines: `nonCollidingClosureName` (`:4808-4841`) and `OverloadSet.java:575`, `:601`, `:2379` build a generic function's data from its declared static parameters by `NamingCzar.genericDecoration`, another rule.
- **The run time's class names** (naming-table entries): `BaseTask`, `Transaction`, `MutableFValue` and now `FortressTaskRunnerGroup` each written once, in `NamingCzar.java:167-175`, `:258`; the only other text is `ArmInLineJUTest.java:89`, a unit test's own literal. Left, each in a declaration outside the section, for the batch after: in `CodeGen.java` `LabelExit` (`:2849`, one constant), `FException` and `FValue` (on 16 lines, `:3286-3440`), `BAlongTree` (`:4085`, `:4091`, a second copy of `Naming.CACHE_TABLE_TYPE`, `runtimeSystem/Naming.java:283`), `Naming` (`:8017`), and the payload classes (`:7143`, `:7155`, `:7160`, `:9843-9844`); the payload classes in `compiler/nativeInterface/FortressMethodAdapter.java` and `compiler/asmbytecodeoptimizer/`.
- **Whether a transaction runs** (the declaration that a read runs): `BaseTask.getCurrentTransaction` (`:361-366`), read by `inATransaction` (`:374-376`), the store (`FortressArrayStore.java:40`, `:48`, `:56`) and `abort` (`runtime.java:38`). `startTransaction`, `endTransaction` and `leaveTransaction` act on the current task's own transaction. Every other `instanceof FortressTaskRunner` in `runtimeSystem/` and `nativeHelpers/` asks for the current task, not for a transaction. No second test is left.
- **A top-level variable's field** (a value's representation): the writer (`CodeGen.java:8166`), its readers (`:8256`, `:8305`) and the importer's (`:8368`) at FIELD. The CLASS and CAST_TARGET roles have one form (`runtimeSystem/Flatten.java`, `Role`), so the mutable binding's cast name at CLASS (`:8302`) and the importer's at CAST_TARGET (`:8373`) agree; they go with the cast.
- **A cell's cast**: still two, `castCellValue` (`VarCodeGen.java:405-410`) and `generalizedCastTo` (`:333`); step 4 stopped by the section.

## What else I checked

- **The goal and its test.** No Fortress program can observe that a class file stays as it is, so no test was owed; the oracle shows the goal. No `recordedFailure` is claimed.
- **The worker's runs against its last change of code.** Step 5's build ended by 23:02:11 (`BUILD SUCCESSFUL`), its commit is of 23:02:17; the oracle started at 23:02:29, the count at 00:44, the distance (the run that counts) at 06:00, all on `9350d22731`. The count's table equals `climb-batch-42c/gate/checker-count.txt`; `distance/compare.sh` prints 'DISTANCE SAME   0'; I read both files and ran the compare again.
- **The report's figures:** the four commits' lines added and removed; 788 closure classes, 409 of them templates, 40 task classes, 8 templates, counted again from the worker's oracle jars; the cited lines opened. The two rows' whole lines in `record.md` change only the moved citation (`:45-50` to `:39-44`, `:52-57` to `:46-51`), which is right on the head.
- **The diff line by line.** The two copies that tested `fvts.size() > 0` and the one that also tested null have one test now, the wider; `delegate`'s caller passes what `freeVarTypes` gives. The function takes the stem, so no flag chooses a gensym. `PCNforClosure` is the code generator's own holder of the three.
- **A loud failure made quiet.** Off the compiled pool, `BaseTask.inATransaction()` and `getCurrentTransaction()` threw `ClassCastException` and now answer that no transaction runs. A transaction belongs to a pool thread's current task, so the answer is right, and it is what the store and `abort` already answered there. I looked for compiled code that runs off the pool: a component's static initializer runs in a root task on a pool of one thread (`MainWrapper.java:31-37`, `FortressExecutable.java:95-118`; `SkInitCell` runs a cell and an `atomic` block there), and `main` only starts the pool. No run shows compiled code off the pool. One thing is lost: the class loader has its own copies of the run time's classes (`MainWrapper.java:27-30`), and a reader that met a thread of the other copy failed loudly at the cast, where it would now read outside its transaction without a word. No reader does today, since the cast held on every run of the base, and the gate's atomic programs would show a lost transaction by their sums.
- **The home of NEW-K3-1.** No open row of the ledger holds it (`ledger.py find` on its words). Fork X18 gives a case that a defect still breaks to the rung that fixes it, its row carrying the probe; the row's `none` with the programs in `REPORT.md`, section 4, is that form.
- **Names added:** `templateOverFreeTypes`, `descFortressBaseTask`, `fortressTransaction`, `descFortressTransaction`, `internalFortressMutableFValue`, and my `fortressTaskRunnerGroup`: no competing declaration in the Java, the Scala, the libraries or the tests.

## The curator's three criteria

- **Speed.** Nothing slower. `inATransaction`, which compiled code calls before a tracked cell's access, did a cast and two reads of the thread's volatile `task`; it now does a type test and one read. The compiler makes one small holder object for each closure or task class.
- **The smallest change.** The rung's code with my fix is 97 lines added and 127 removed in seven files. One function, five table entries, no new class, no flag. I found nothing to trim.
- **Correct.** By the two oracles and the programs above.

## Where I differ from the worker

- Its decision 12 left `FortressTaskRunnerGroup` as text; the section's own words make it a finding, and it stood in a method that step 2 edits (finding 1).
- Its section 4 took the read's cast as the one cast of the fix; the store's is as good a place, and the fixing rung chooses (finding 3).

## Verdict

approved: right with my fixes, none contested.
