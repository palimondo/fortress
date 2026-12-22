<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that e95e207f4..8d28c2eb3 added, changed or removed (the batch 42d, landed at 386ad8751, and the landing's own steps to 8d28c2eb3), written by evidence.py. -->

# The entries that the range changed

- The batch, e95e207f4..386ad8751: 101 entries: F-53, F-57, F-100, F-113, F-117, F-119, F-131, F-138, F-140, F-151, F-168, F-172, F-229, F-240, F-264, F-269, F-276, F-314, F-324, F-333, F-347, F-349, F-354, F-356, F-373, F-408, F-433, F-435, F-437, F-442, F-444, F-449, F-451, F-456, F-479, F-482, F-483, F-484, F-490, F-492, F-502, F-503, F-510, F-512, F-513, F-519, F-521, F-523, F-547, F-549, F-550, F-556, F-557, F-558, F-561, F-562, F-563, F-564, F-567, F-569, F-570, F-571, F-572, F-573, F-574, F-575, F-577, F-580, F-582, F-583, F-584, F-585, F-586, F-587, F-588, F-589, F-590, F-591, F-592, F-593, F-594, F-595, F-596, F-597, F-598, F-599, F-600, F-601, F-602, F-603, F-604, F-605, F-606, F-607, F-608, F-609, F-610, F-611, F-612, F-613, P-207
- After the landing, 386ad8751..8d28c2eb3: 3 entries: P-46, P-49, P-173
- Now over 600 characters: 103 of 104: F-53, F-57, F-100, F-113, F-117, F-119, F-131, F-138, F-140, F-151, F-168, F-172, F-229, F-240, F-264, F-269, F-276, F-314, F-324, F-333, F-347, F-349, F-354, F-356, F-373, F-408, F-433, F-435, F-437, F-442, F-444, F-449, F-451, F-456, F-479, F-482, F-483, F-484, F-490, F-492, F-502, F-503, F-510, F-512, F-513, F-519, F-521, F-523, F-547, F-549, F-550, F-556, F-557, F-558, F-561, F-562, F-563, F-564, F-567, F-569, F-570, F-571, F-572, F-573, F-574, F-575, F-577, F-580, F-582, F-583, F-584, F-585, F-586, F-587, F-588, F-589, F-590, F-591, F-592, F-593, F-594, F-595, F-596, F-597, F-598, F-599, F-600, F-601, F-602, F-603, F-604, F-605, F-606, F-607, F-608, F-609, F-610, F-611, F-612, F-613, P-46, P-49, P-173

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-53, changed

- Size: at the base 1906 characters; at the landing 1906 characters; now 1906 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 42c's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 42c's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

Now:

- F-53 **At the last landed gate, climb batch 42d's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 42d's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-22 18:55Z · rewritten · by climb batch 42d commit stage: climb batch 42d's gate: compile-ladder/climb-batch-42d/gate/distance.txt '#total 0', '14 components in one JVM', every '#kind' 0, '#crash none'; checker-count.txt '#total 0', '#crash none'

## F-57, changed

- Size: at the base 809 characters; at the landing 1608 characters; now 1608 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-57 **In code generic over a number type `T`, only the getters `x.zero` and `x.one` and the witness `typecase` give a number of type `T` on both paths.** The witness `typecase` is a `typecase` over a function of type `() -> T`, with one clause for each number type (P-78). In code generic over `T extends Integral[\T\]`, `x + 1` fails the checker but runs under walk: no coercion from a numeral into the type parameter `T` itself can be declared, since such a coercion is refused as a cyclic hierarchy (F-47). The opening and the refusal of `x + 1` were measured on an earlier library, before the one library's numeral types (F-79); `x.zero` by reading, not measured. Detail: `perf-probes/prelude/distance-triage.md` section 2.3; `reviews/numerics-plan-coordinator/evidence-B.md` sections 3.1, 4.1 and 6.2.

Now:

- F-57 **In code generic over a number type `T`, the getters `x.zero` and `x.one` and a `typecase` over a function of type `() -> T` give a number of type `T`, where a numeral does not convert into `T`.** This witness `typecase` has one clause for each number type, and gives its value through `cast[\T\]`, as the library's `additiveIdentity` does for `SUM` (P-78, the sums' identity from the static argument). It gives a `T` on both paths. The getters give a `T` under walk, and compiled against the one library at `QQ` and at a program's own value object. Compiled at each other built-in number type tried, the program dies at the getter (R-1602). The compiler's prelude declares neither getter. In code generic over `T extends Integral[\T\]`, `x + 1` fails the checker but runs under walk: no coercion from a numeral into the type parameter `T` itself can be declared, since such a coercion is refused as a cyclic hierarchy (F-47, the examples that the exclusion rule refuses). Observed in runs at `e95e207f4e`'s code: the witness at `ZZ32`, `ZZ64` and `RR64` on both paths; `x.zero` compiled at `RR64`, `ZZ64`, `ZZ`, `NN32`, `ZZ8` and `QQ`, and under walk at `RR64`; `x.one` at `ZZ32` on both paths; `x + 1` at `ZZ32` on both paths. Programs: `NumberGetterInGenericBody`, `IntegerOneInGenericBody`, `WitnessNumberInGenericBody` and `NumeralInGenericBody`, in `reviews/architecture-debt-2026-12-22/programs/`. Detail: `reviews/architecture-debt-2026-12-22/runtime.md`, "T2. The loader substitutes text, and text does not say where it stands"; `reviews/numerics-plan-coordinator/evidence-B.md` section 6.2.

History blocks of the range:

- Written by the record worker of the architecture debt review: 2026-12-22 07:50Z · rewritten · from `explorations/reviews/architecture-debt-2026-12-22/runtime.md`, "7. The standing items" · commit `1ada82311` · by the record worker of the architecture debt review: the clause that x.zero and x.one give a T on both paths, "by reading, not measured", was false: compiled against the one library they die at each built-in number type tried but QQ (R-1602). The witness typecase and x + 1 were run again on the one library, in place of the measurement on an earlier library. (cites [S1])
- Written by no by field: 2026-12-22 07:51Z · rewritten · from `explorations/reviews/architecture-debt-2026-12-22/runtime.md`, "7. The standing items": bounded to the types tried (cites [S1])

Report sections that the entry cites: [S2] `reviews/architecture-debt-2026-12-22/runtime.md`, "T2. The loader substitutes text, and text does not say where it stands".

## F-100, changed

- Size: at the base 2040 characters; at the landing 2114 characters; now 2114 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-100 **`ant compileAll` deletes the caches folders when the sources or the implementation changed since the last successful build, and keeps them otherwise.** The folders are `default_repository/caches`, `local_repository/caches` and `default_repository/caches-one`, with the linker's untracked `global.map` in each that a compiled run has used. At the build's start, `checkCaches` deletes each folder unless the sources and the build directory are as the last successful build left them and the folder's stamp is that build's. At its end, `stampCache` keeps a folder only if its `implementation.stamp` equals the new build's; otherwise it deletes the folder and starts it again, empty, with the new stamp. After a deletion, `fortress run` dies with `NoClassDefFoundError: fortress/CompilerLibrary$GeneratorZZ32` until the library order refills the five library jars, in about two minutes (the `fortress-repo` skill's `build-and-caches.md`). `ant cleanCache` deletes the three folders whatever their stamp, and, when the tree holds a successful build, stamps each again with its stamp, so that the next `compileAll` keeps what fills them. `Shell.resetRepository` empties the calling run's caches folder (`ProjectProperties.CACHES`): `CompilerJUTest`, `LibraryJUTest` and `OneLibraryJUTest` call it unless `fortress.junit.reset` is false, as `testFast` sets it, and `NightlyCompilerJUTest`'s `main` calls it always. No `fortress` command checks the caches against the implementation: a `fortress compile` after a rebuild of the compiler clears nothing (`bin/fortress`, `bin/fortress_classpath` and `bin/run` check nothing). The linker writes a missing `global.map` again, as four zero bytes (`RepoState.initRepoState`). Evidence: read in `build.xml` (its comment "The caches and the implementation", `checkCaches`, `stampCache` and `cleanCache`) and in the code; that a compile after a rebuild leaves the jars was run (`build-efficiency.md` section 2). Detail: `explorations/coordinator/process-engineering/build-efficiency.md` section 2.

Now:

- F-100 **`ant compileAll` deletes the caches folders when the sources or the implementation changed since the last successful build, and keeps them otherwise.** The folders are `default_repository/caches`, `local_repository/caches` and `default_repository/caches-one`, with the linker's untracked `global.map` in each that a compiled run has used. At the build's start, `checkCaches` deletes each folder unless the sources and the build directory are as the last successful build left them and the folder's stamp is that build's. At its end, `stampCache` keeps a folder only if its `implementation.stamp` equals the new build's; otherwise it deletes the folder and starts it again, empty, with the new stamp. After a deletion, `fortress run` dies with `NoClassDefFoundError: fortress/CompilerLibrary$GeneratorZZ32` until the library order refills the five library jars, in about two minutes (the `fortress-repo` skill's `build-and-caches.md`), or a `fortress link` of the program compiles those that it needs (F-449). `ant cleanCache` deletes the three folders whatever their stamp, and, when the tree holds a successful build, stamps each again with its stamp, so that the next `compileAll` keeps what fills them. `Shell.resetRepository` empties the calling run's caches folder (`ProjectProperties.CACHES`): `CompilerJUTest`, `LibraryJUTest` and `OneLibraryJUTest` call it unless `fortress.junit.reset` is false, as `testFast` sets it, and `NightlyCompilerJUTest`'s `main` calls it always. No `fortress` command checks the caches against the implementation: a `fortress compile` after a rebuild of the compiler clears nothing (`bin/fortress`, `bin/fortress_classpath` and `bin/run` check nothing). The linker writes a missing `global.map` again, as four zero bytes (`RepoState.initRepoState`). Evidence: read in `build.xml` (its comment "The caches and the implementation", `checkCaches`, `stampCache` and `cleanCache`) and in the code; that a compile after a rebuild leaves the jars was run (`build-efficiency.md` section 2). Detail: `explorations/coordinator/process-engineering/build-efficiency.md` section 2.

History blocks of the range:

- Written by the disk-cache probe: 2026-12-22 09:32Z · rewritten · from `explorations/reviews/disk-caches-2026-12-22/REPORT.md`, "2.1 Who writes and who reads" · commit `0ded4ecc7` · by the disk-cache probe: fortress link refills the jars too (cites [S3])

## F-113, changed

- Size: at the base 791 characters; at the landing 945 characters; now 945 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-113 **A harness run against another build's classes must set `FORTRESS_CACHES` to the folder that it names with `-Dfortress.caches`.** A `.test` file's `run` step is a separate `bin/fortress run`, whose class path comes from `FORTRESS_CACHES` (`bin/run_classpath`). When the two builds differ only in the checker, the tree's own classes serve the run step, which runs no checker code. Without the variable, the run step looks in another caches folder and cannot find the program's jar; the failure, 'Could not load ... Resource not found', is inferred from that mechanism, as R-757 records it for a jar missing from a run step's class path, and no source saw it in this case. Detail: `compile-ladder/rung-return-type-rule/REPORT.md` section 4; the `fortress-repo` skill's `worktrees.md`.

Now:

- F-113 **A harness run against another build's classes must set `FORTRESS_CACHES` to the folder that it names with `-Dfortress.caches`.** A `.test` file's `run` step is a separate `bin/fortress run`, whose class path comes from `FORTRESS_CACHES` (`bin/run_classpath`). When the two builds differ only in the checker, the tree's own classes serve the run step, which runs no checker code. Without the variable, the run step looks in another caches folder and cannot find the program's jar: 'Could not load ... Resource not found'. A `fortress compile` and a `fortress run` by hand with the property alone, in `JAVA_FLAGS`, stop so (R-1618, Java and the two class path scripts work out the caches folder by different rules; observed at `e95e207f4e`); in a harness run the failure is inferred from that mechanism, and no source saw it. Detail: `compile-ladder/rung-return-type-rule/REPORT.md` section 4; the `fortress-repo` skill's `worktrees.md`.

History blocks of the range:

- Written by the disk-cache probe: 2026-12-22 09:32Z · rewritten · from `explorations/reviews/disk-caches-2026-12-22/REPORT.md`, "3.4 The errors" · commit `0ded4ecc7` · by the disk-cache probe: the failure observed by hand, where the entry inferred it (cites [S4])

## F-117, changed

- Size: at the base 1110 characters; at the landing 1574 characters; now 1574 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-117 **A compiled mutable variable's cell holds the language's top type, and a mutable variable of arrow type or of tuple type compiles and runs.** The cell holds `fortress.AnyType.Any`, not `FValue`, because a compiled closure is not an `FValue`: a worker's choice among three (`compile-ladder/repair-r1-atomic-static/REPORT.md`, "1. The cell's payload type is the language's top type, not `FValue`"). A tuple-typed variable, as `var m: (Wide, ZZ32)`, holds an assigned tuple and reads it back: the cell's value is cast to the boxed tuple class on reading (`VarCodeGen`, `castCellValue`). An arrow-typed variable ran only in probes, not kept, which print `f(1) = 3`; no compiled test declares a mutable variable of arrow type. The cell's gated tests are `compiler_tests/AtomicTopLevel*Var` and `MutableTopLevelVarInLoop`, and the tuple's is `compiler_tests/TupleLocalVarCompiled`. Detail: `compile-ladder/repair-r1-atomic-static/REPORT.md` sections 1 and 4, and "The recorded failure" for the probes; for the tuple, `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why".

Now:

- F-117 **A compiled mutable variable's cell holds the language's top type, and a mutable variable of arrow type or of tuple type compiles and runs, but for a local of arrow type read after an assignment of a function of a strict subtype.** The cell holds `fortress.AnyType.Any`, not `FValue`, because a compiled closure is not an `FValue`: a worker's choice among three (`compile-ladder/repair-r1-atomic-static/REPORT.md`, "1. The cell's payload type is the language's top type, not `FValue`"). A tuple-typed variable, as `var m: (Wide, ZZ32)`, holds an assigned tuple and reads it back: the cell's value is cast to the boxed tuple class on reading (`VarCodeGen`, `castCellValue`). An arrow-typed variable ran only in probes, not kept, which print `f(1) = 3`; no compiled test declares a mutable variable of arrow type. A mutable local of arrow type, captured by a closure or not, dies with `ClassCastException` where it is read after an assignment of a function of a strict subtype, as `fn (x: Any): ZZ32 => 8` at `ZZ32 -> ZZ32`, where a top-level `var` and a `var` field run (R-1637). The cell's gated tests are `compiler_tests/AtomicTopLevel*Var` and `MutableTopLevelVarInLoop`, and the tuple's is `compiler_tests/TupleLocalVarCompiled`. Detail: `compile-ladder/repair-r1-atomic-static/REPORT.md` sections 1 and 4, and "The recorded failure" for the probes; for the tuple, `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why"; for the local of arrow type, `compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md`, section 4.

History blocks of the range:

- Written by the gather: 2026-12-22 16:23Z · rewritten · from `explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md`, "4. The cast after a cell's read: the programs, and the step stopped" · by climb batch 42d gather: climb batch 42d's rung K3, its record's facts: one template-parameter rule for a closure's, a local function's and a task's class, whether a transaction runs answered once, the two casts after a cell's read shown to differ (R-1637) (cites [S5], [S6])

Report sections that the entry cites: [S7] `compile-ladder/repair-r1-atomic-static/REPORT.md`, "1. The cell's payload type is the language's top type, not `FValue`"; [S8] `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why".

## F-119, changed

- Size: at the base 2661 characters; at the landing 2661 characters; now 2661 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-119 **The library declares `+`, `-`, `MIN` and `MAX` between an array and a number as sixteen generic declarations, the scalar extension, and declares `+` and `-` with a number also as two functional methods of trait `Vector`.** The sixteen are the four operators between an `Array[\T,I\]` and a scalar `T`, in both orders, answering the unsized `Array[\T,I\]`, and the same four between a `Matrix[\T,n,m\]` and a `T`, in both orders, answering the sized `Matrix[\T,n,m\]`. At `Array`, `T` is bounded by `Number` and `AdditiveGroup[\T\]` for `+` and `-`, by `Number` and `StandardMin[\T\]` for `MIN`, and by `Number` and `StandardMax[\T\]` for `MAX`; `I` is bounded by `Index`. At `Matrix`, `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, and also by `StandardMin[\T\]` for `MIN` and by `StandardMax[\T\]` for `MAX`. At a `Vector[\T,n\]`, trait `Vector` declares `+` and `-` with the vector first as functional methods answering `Vector[\T,n\]` (`Library/FortressLibrary.fsi:1883-1884`; `one_library_tests/SizedScalarExtensionVectorChecked`). Not declared at a `Vector`: `+` and `-` with the number first, and `MIN` and `MAX` in either order. As top-level sized declarations P-45's positional rule refuses them beside the unsized block (F-75); as functional methods, a trait's number-first `+` breaks the Meet Rule beside the library's number-first `+` of an array unless the trait excludes `HasRank` (`tests/GenericTraitNumberFirstOperatorWalk.fss`; walk's reading of a generic trait's functional methods, F-252), and both paths refuse `MIN` and `MAX` under a method condition on the trait's parameter (R-1342). At a number type that a program declares, the two `Vector` methods run, and the eight declarations between a `Matrix` and a number raise `CastError` (F-264, the operators that cast and those built by `tabulate`). The bounds are read in `Library/FortressLibrary.fsi`. Gated by `tests/ArrayScalarExtension.fss`, `tests/ArrayOperatorsBesideLibrary.fss`, `one_library_tests/SizedScalarExtensionChecked`, `one_library_tests/SizedScalarExtensionVectorChecked` and `tests/SizedScalarExtensionWalk.fss`. The second imports the fixture `test_library/ArrayOperatorVocabulary`, which declares two overloads each of `MINMAX`, `+` and juxtaposition over the library's arrays. Walk checks such overloads against the library's only on a cold cache (F-269). So a pass of that test shows that they coexist with the library only if the run started from an empty cache. Detail: `reviews/library-scalar-extension-review.md`, change 1, the block's origin; the `Matrix` four, `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

Now:

- F-119 **The library declares `+`, `-`, `MIN` and `MAX` between an array and a number as sixteen generic declarations, the scalar extension, and declares `+` and `-` with a number also as two functional methods of trait `Vector`.** The sixteen are the four operators between an `Array[\T,I\]` and a scalar `T`, in both orders, answering the unsized `Array[\T,I\]`, and the same four between a `Matrix[\T,n,m\]` and a `T`, in both orders, answering the sized `Matrix[\T,n,m\]`. At `Array`, `T` is bounded by `Number` and `AdditiveGroup[\T\]` for `+` and `-`, by `Number` and `StandardMin[\T\]` for `MIN`, and by `Number` and `StandardMax[\T\]` for `MAX`; `I` is bounded by `Index`. At `Matrix`, `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, and also by `StandardMin[\T\]` for `MIN` and by `StandardMax[\T\]` for `MAX`. At a `Vector[\T,n\]`, trait `Vector` declares `+` and `-` with the vector first as functional methods answering `Vector[\T,n\]` (`Library/FortressLibrary.fsi:1936-1937`; `one_library_tests/SizedScalarExtensionVectorChecked`). Not declared at a `Vector`: `+` and `-` with the number first, and `MIN` and `MAX` in either order. As top-level sized declarations P-45's positional rule refuses them beside the unsized block (F-75); as functional methods, a trait's number-first `+` breaks the Meet Rule beside the library's number-first `+` of an array unless the trait excludes `HasRank` (`tests/GenericTraitNumberFirstOperatorWalk.fss`; walk's reading of a generic trait's functional methods, F-252), and both paths refuse `MIN` and `MAX` under a method condition on the trait's parameter (R-1342). At a number type that a program declares, the two `Vector` methods run, and the eight declarations between a `Matrix` and a number raise `CastError` (F-264, the operators that cast and those built by `tabulate`). The bounds are read in `Library/FortressLibrary.fsi`. Gated by `tests/ArrayScalarExtension.fss`, `tests/ArrayOperatorsBesideLibrary.fss`, `one_library_tests/SizedScalarExtensionChecked`, `one_library_tests/SizedScalarExtensionVectorChecked` and `tests/SizedScalarExtensionWalk.fss`. The second imports the fixture `test_library/ArrayOperatorVocabulary`, which declares two overloads each of `MINMAX`, `+` and juxtaposition over the library's arrays. Walk checks such overloads against the library's only on a cold cache (F-269). So a pass of that test shows that they coexist with the library only if the run started from an empty cache. Detail: `reviews/library-scalar-extension-review.md`, change 1, the block's origin; the `Matrix` four, `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in FortressLibrary.fsi

Report sections that the entry cites: [S9] `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

## F-131, changed

- Size: at the base 1608 characters; at the landing 1592 characters; now 1592 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-131 **The one library's number tower is flat.** `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR64`, `RR32`, the 8- and 16-bit `ZZ8`, `ZZ16`, `NN8` and `NN16` (F-571) and the numerals' trait `Numeral` are siblings under `Number`. Below `Numeral` lie the numeral types `NaturalNumeral` and `RadixPointNumeral`: each of the twelve converts from `NaturalNumeral`, and `QQ`, `RR64` and `RR32` from `RadixPointNumeral` too (F-79). A numeral takes its type by the compiled checker's rule (F-342) and by walk's (F-341). Each integer type converts from each narrower one whose every value it holds, so `ZZ16` from `NN8` but not `NN16` from `ZZ8` (F-571), and `RR64` from a `ZZ32`; a `ZZ64` goes into `RR64` only when written out (P-74). `QQ` converts from the nine integer types, and `RR64` from `RR32` (F-139). `NN32` goes into `RR64` only when written out, since its coercion would tie `ZZ64` and `RR64` for a `ZZ32` with an `NN32`, and no integer type converts into `RR32` (P-74); the 8- and 16-bit types' edges into `RR64` are missing (R-1565). `Number` declares no `=`; each number type declares one at each number type that it converts from or into (F-324). It builds P-43, the flat tower. Gated by `tests/FlatTowerRungF.fss` for every type but `RR32`, the 8- and 16-bit types and the numeral types: that none is another's subtype, their coercions and `=`. `RR32`'s place is gated with F-139, the four's with F-571, and the numeral types' with F-79. Detail: `compile-ladder/rung-flat-tower/REPORT.md` sections 5 and 17; `compile-ladder/rung-library-small-integer-types/REPORT.md`, "1. What changed and why".

Now:

- F-131 **The one library's number tower is flat.** `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR64`, `RR32`, the 8- and 16-bit `ZZ8`, `ZZ16`, `NN8` and `NN16` (F-571) and the numerals' trait `Numeral` are siblings under `Number`. Below `Numeral` lie the numeral types `NaturalNumeral` and `RadixPointNumeral`: each of the twelve converts from `NaturalNumeral`, and `QQ`, `RR64` and `RR32` from `RadixPointNumeral` too (F-79). A numeral takes its type by the compiled checker's rule (F-342) and by walk's (F-341). Each integer type converts from each narrower one whose every value it holds, so `ZZ16` from `NN8` but not `NN16` from `ZZ8` (F-571), and `RR64` from a `ZZ32` and from each of the 8- and 16-bit types (F-609); a `ZZ64` goes into `RR64` only when written out (P-74). `QQ` converts from the nine integer types, and `RR64` from `RR32` (F-139). `NN32` goes into `RR64` only when written out, since its coercion would tie `ZZ64` and `RR64` for a `ZZ32` with an `NN32`, and no integer type converts into `RR32` (P-74). `Number` declares no `=`; each number type declares one at each number type that it converts from or into (F-324). It builds P-43, the flat tower. Gated by `tests/FlatTowerRungF.fss` for every type but `RR32`, the 8- and 16-bit types and the numeral types: that none is another's subtype, their coercions and `=`. `RR32`'s place is gated with F-139, the four's with F-571, and the numeral types' with F-79. Detail: `compile-ladder/rung-flat-tower/REPORT.md` sections 5 and 17; `compile-ladder/rung-library-small-integer-types/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-22 16:30Z · rewritten · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md`, "2. Defects of the change, fixed" · by climb batch 42d gather: climb batch 42d's rung I2, its record's facts: the 8- and 16-bit types into RR64 (R-1565 fixed), the prelude's checked shift, averages, constants and pairs carried, the four types' vectors and the chapters (cites [S10], [S11])

Report sections that the entry cites: [S12] `compile-ladder/rung-library-small-integer-types/REPORT.md`, "1. What changed and why".

## F-138, changed

- Size: at the base 615 characters; at the landing 1047 characters; now 1047 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-138 **Each integer type declares its own `MIN`, `MAX`, `MINMAX`, `MAXNUM` and `MINNUM`.** So under walk the family answers at the narrowest type that both arguments convert into. Under walk an `NN32` with a numeral answers an `NN32`, the numeral converting into `NN32` (F-341; `tests/NumeralWithNN32.fss`). On the compiled path an `NN32` with a `ZZ32` or `ZZ64` answers `ZZ`, since the prelude lacks the conversion of `NN32` into `ZZ64` (R-442). It builds P-47. Gated by `tests/IntegerMinMaxRungM.fss` and `tests/IntegerMaxNumMinNum.fss`. Detail: `compile-ladder/rung-integer-minmax/REPORT.md` sections 1 and 9.

Now:

- F-138 **Each integer type declares its own `MIN`, `MAX`, `MINMAX`, `MAXNUM`, `MINNUM`, `floorAverage` and `ceilingAverage`.** A body in `Integral` alone would not do, since nothing coerces into its `self`: a call over two integer types, or with a numeral first, would be refused or run at another type. So under walk the family answers at the narrowest type that both arguments convert into. Under walk an `NN32` with a numeral answers an `NN32`, the numeral converting into `NN32` (F-341; `tests/NumeralWithNN32.fss`). On the compiled path an `NN32` with a `ZZ32` or `ZZ64` answers `ZZ`, since the prelude lacks the conversion of `NN32` into `ZZ64` (R-442). It builds P-47. `DIVIDES`, `DIVREM` and `DIVMOD` have a body in `Integral` alone, so they would refuse such a call too (read in the code, no run shows it). Gated by `tests/IntegerMinMaxRungM.fss` and `tests/IntegerMaxNumMinNum.fss`. Detail: `compile-ladder/rung-integer-minmax/REPORT.md` sections 1 and 9; the averages, `compile-ladder/rung-library-small-integers-rr64-ranges/JUDGE.md`.

History blocks of the range:

- Written by the gather: 2026-12-22 16:30Z · rewritten · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md`, "2. Defects of the change, fixed" · by climb batch 42d gather: climb batch 42d's rung I2, its record's facts: the 8- and 16-bit types into RR64 (R-1565 fixed), the prelude's checked shift, averages, constants and pairs carried, the four types' vectors and the chapters (cites [S10], [S11])

## F-140, changed

- Size: at the base 3583 characters; at the landing 3925 characters; now 3925 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-140 **A `nat` or `int` size outside its kind's range is refused by the compiled checker, by walk and by the class loader, each through one function, `Naming.sizeOutOfKind`.** The compiled checker refuses one that is a literal or folded from literals; walk refuses one at run time, where it binds it to a static parameter; the class loader refuses to make a class at a size outside its parameter's kind (`Naming.refusedInstance`; `compiler_tests/NatArithBeyondRun`). The range is 0 to 4294967295 for `nat`, `NN32`'s values, and `ZZ32`'s range for `int`; where both kinds or neither are known, either range. A size not computed, a power at a negative exponent, which `sizeOp` leaves uncomputed, or under walk a value beyond its long, fits neither (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java:1333-1341`). All three give one set of words: 'The static argument N is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.', the int form '... for an int parameter, whose values are those of ZZ32, -2147483648 to 2147483647.', and a form for either kind; the loader puts its instance's name first ('X: the static argument ...'). A size read as a value converts as a numeral does (P-40, P-173): a `ZZ32` where it is a size, refused statically where the checker knows it and it does not fit, and otherwise an `IntegerOverflow` where the value is made. The checker refuses it only as a written static argument of the unit's own generic function (`compiler_tests/XXXSizeAsValueTooLargeRefused.test`); a size that it infers at the call, a size at a callee that is a method, another component's function or an object's, and a size written at a name of several declarations compile and raise `IntegerOverflow` (R-1408). Walk departs at a size of 2^31 or more: it is a `ZZ64` under walk (F-20; R-387, walk's unconverted return); the compiled path raises `IntegerOverflow` there (`compiler_tests/SizeAsValueOverflowCompiled`). The checker types a size read as a value `ZZ32` (F-67). Limits: walk computes a size's operations by `Naming.sizeOp` and holds the result in a long, past which a size is beyond every kind; a size read as a value fits `ZZ32` by `sizeOutOfKind` at the int kind, in the loader's stamp (`runtimeSystem/MethodInstantiater.java:227`) and in `FZZ32.makeSize` (`compiler/runtimeValues/FZZ32.java:39`); and a numeral's fit to a fixed-size type stands in three tables, the 8- and 16-bit types' among them (walk's `Numerals.java:248-255`, `CoercionOracle.scala:678-685`, `CoercionDesugarer.scala:39-46`). The choice a later worker would get wrong: adding a kind's bound or a refusal's words anywhere but `Naming`. It builds P-40, the curator's decision that sizes are checked, which sets this range. Gated by `compiler_tests/XXXNatRangeChecker`, `XXXNatArithRangeChecker`, `IntArithBeyondRun` (the loader's int kind at 2147483648) and `NatRtBigSize`, which compiles and dispatches in-range sizes above 2^31-1, and by `tests/NatPowerOutOfRangeWalk`, `NatBigSizeWalk`, `XXXNatBeyondNN32Walk`, `XXXIntBeyondZZ32Walk`, `XXXIntBelowZZ32Walk`, `XXXNatArithProductWalk` and `XXXNatArithSumWalk`; each `XXX` test passes because its program is refused. Detail: `compile-ladder/rung-size-range/REPORT.md` sections 6 and 12; the one function, its callers and its words, `compile-ladder/rung-runtime-size-decisions-once/REPORT.md`, sections 3, 4 and 10; the comment on a size not computed, its `SKEPTIC.md`, "9. Fixes"; walk's operations through `sizeOp` and the value's fit, `compile-ladder/rung-sizes-decided-once-more/REPORT.md`, section 1.

Now:

- F-140 **A `nat` or `int` size outside its kind's range is refused by the compiled checker, by walk and by the class loader, each through one function, `Naming.sizeOutOfKind`.** The compiled checker refuses one that is a literal or folded from literals; walk refuses one at run time, where it binds it to a static parameter; the class loader refuses to make a class at a numeral size outside its parameter's kind (`Naming.refusedInstance`; `compiler_tests/NatArithBeyondRun`). The range is 0 to 4294967295 for `nat`, `NN32`'s values, and `ZZ32`'s range for `int`; where both kinds or neither are known, either range. A size not computed, a power at a negative exponent, which `sizeOp` leaves uncomputed, or under walk a value beyond its long, fits neither (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java:1380-1388`). All three give one set of words: 'The static argument N is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.', the int form '... for an int parameter, whose values are those of ZZ32, -2147483648 to 2147483647.', and a form for either kind; the loader puts its instance's name first ('X: the static argument ...'). A size read as a value converts as a numeral does (P-40, P-173): a `ZZ32` where it is a size, refused statically where the checker knows it and it does not fit, and otherwise an `IntegerOverflow` where the value is made. The checker refuses it only as a written static argument of the unit's own generic function (`compiler_tests/XXXSizeAsValueTooLargeRefused.test`); a size that it infers at the call, a size at a callee that is a method, another component's function or an object's, and a size written at a name of several declarations compile and raise `IntegerOverflow` (R-1408). Walk departs at a size of 2^31 or more: it is a `ZZ64` under walk (F-20; R-387, walk's unconverted return); the compiled path raises `IntegerOverflow` there (`compiler_tests/SizeAsValueOverflowCompiled`). The checker types a size read as a value `ZZ32` (F-67). Limits: walk computes a size's operations by `Naming.sizeOp` and holds the result in a long, past which a size is beyond every kind; a size read as a value fits `ZZ32` by `sizeOutOfKind` at the int kind, in the loader's stamp (`runtimeSystem/MethodInstantiater.java:222-246`), which refuses one that `sizeOp` leaves uncomputed with a `java.lang.Error` in the words for a size of no kind (`compiler_tests/IntPowerNegativeExponentRun`), and in `FZZ32.makeSize` (`compiler/runtimeValues/FZZ32.java:39`); the loader makes an instance whose own size is uncomputed where nothing reads it as a value (R-1631); and a kind's values are the `NN32` and `ZZ32` rows of the integer types' one table, `Naming.integerRange` (F-602, the integer types' ranges). The choice a later worker would get wrong: adding a kind's bound or a refusal's words anywhere but `Naming`. It builds P-40, the curator's decision that sizes are checked, which sets this range. Gated by `compiler_tests/XXXNatRangeChecker`, `XXXNatArithRangeChecker`, `IntArithBeyondRun` (the loader's int kind at 2147483648) and `NatRtBigSize`, which compiles and dispatches in-range sizes above 2^31-1, and by `tests/NatPowerOutOfRangeWalk`, `NatBigSizeWalk`, `XXXNatBeyondNN32Walk`, `XXXIntBeyondZZ32Walk`, `XXXIntBelowZZ32Walk`, `XXXNatArithProductWalk` and `XXXNatArithSumWalk`; each `XXX` test passes because its program is refused. Detail: `compile-ladder/rung-size-range/REPORT.md` sections 6 and 12; the one function, its callers and its words, `compile-ladder/rung-runtime-size-decisions-once/REPORT.md`, sections 3, 4 and 10; the comment on a size not computed, its `SKEPTIC.md`, "9. Fixes"; walk's operations through `sizeOp` and the value's fit, `compile-ladder/rung-sizes-decided-once-more/REPORT.md`, section 1; the uncomputed size read as a value, `compile-ladder/rung-sizes-coercion-written-loader/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-22 16:19Z · rewritten · from `explorations/compile-ladder/rung-numerals-ranges-one-table/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-numerals-ranges-one-table/SKEPTIC.md`, "The drift check" · by climb batch 42d gather: climb batch 42d's rung N, its record's facts: the nine integer types' ranges are one table in Naming, which the three copies' readers read (cites [S13], [S14])
- Written by the gather: 2026-12-22 16:19Z · rewritten · from `explorations/compile-ladder/rung-sizes-coercion-written-loader/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-sizes-coercion-written-loader/SKEPTIC.md`, "1. Findings, and what I did" · by climb batch 42d gather: climb batch 42d's rung Z4, its record's facts: an object's condition in its coercions, at a constructor call, at a reference (R-1584, R-1585, R-1586 fixed), the loader's refusal of an uncomputed size read as a value (R-1595 fixed) (cites [S15], [S16])

Report sections that the entry cites: [S17] `SKEPTIC.md`, "9. Fixes"; [S15] `compile-ladder/rung-sizes-coercion-written-loader/REPORT.md`, "1. What changed and why".

## F-151, changed

- Size: at the base 1741 characters; at the landing 1705 characters; now 1705 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-151 **In the interpreter's library, `Vector`, `Matrix` and their factories and operators bound their element type by `T extends { Number, MultiplicativeRing[\T\] }`.** `Number` declares no arithmetic, so the compiled checker accepts the bodies' arithmetic only through `MultiplicativeRing[\T\]`. `Number` stays in the bound, though it has no `comprises` clause now (F-324). The four juxtapositions of a vector or a matrix with a scalar `T`, in either order, stand beside the library's juxtapositions with a `String`, and the checker finds no error in them (F-53); no run measures what now keeps a scalar `T` apart from `String`. The vector norm is declared at each number type but `ZZ8`, `ZZ16`, `NN8` and `NN16`, and converts by its element type's own getter `asRR64`, save at `RR64` (F-324). Each number type meets the bound, those four read in the api only: each extends `Integral` at itself, which extends `MultiplicativeRing` (F-571). `Number` itself and the numeral types do not, since none is a ring at its own type. So `Vector[\Number,n\]` is not a well-formed type, and `array1` and `array2` have no branch for `Number`: called at `Number`, they give a plain array at run time, not a vector or a matrix (F-229). The checker accepts a call whose argument's type is built from the caller's own type parameter under the same bound, such as the norm's `squaredNorm(me)` (F-227). The scalar extension has bounds of its own, also with `Number` (F-119). Gated under walk by `tests/ArrayElementAlgebra.fss`. The bound is the default that `reviews/array-fork2-judgement.md` recommended. Detail: that judgement, sections 2.5 (what `Number`'s `comprises` clause gives), 2.9, way 3 (the ring alone, measured) and 4 (the bound and its cost).

Now:

- F-151 **In the interpreter's library, `Vector`, `Matrix` and their factories and operators bound their element type by `T extends { Number, MultiplicativeRing[\T\] }`.** `Number` declares no arithmetic, so the compiled checker accepts the bodies' arithmetic only through `MultiplicativeRing[\T\]`. `Number` stays in the bound, though it has no `comprises` clause now (F-324). The four juxtapositions of a vector or a matrix with a scalar `T`, in either order, stand beside the library's juxtapositions with a `String`, and the checker finds no error in them (F-53); no run measures what now keeps a scalar `T` apart from `String`. The vector norm is declared at each number type, and converts by its element type's own getter `asRR64`, save at `RR64` (F-324). Each number type meets the bound, those four read in the api only: each extends `Integral` at itself, which extends `MultiplicativeRing` (F-571). `Number` itself and the numeral types do not, since none is a ring at its own type. So `Vector[\Number,n\]` is not a well-formed type, and `array1` and `array2` have no branch for `Number`: called at `Number`, they give a plain array at run time, not a vector or a matrix (F-229). The checker accepts a call whose argument's type is built from the caller's own type parameter under the same bound, such as the norm's `squaredNorm(me)` (F-227). The scalar extension has bounds of its own, also with `Number` (F-119). Gated under walk by `tests/ArrayElementAlgebra.fss`. The bound is the default that `reviews/array-fork2-judgement.md` recommended. Detail: that judgement, sections 2.5 (what `Number`'s `comprises` clause gives), 2.9, way 3 (the ring alone, measured) and 4 (the bound and its cost).

History blocks of the range:

- Written by the gather: 2026-12-22 16:30Z · rewritten · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md`, "2. Defects of the change, fixed" · by climb batch 42d gather: climb batch 42d's rung I2, its record's facts: the 8- and 16-bit types into RR64 (R-1565 fixed), the prelude's checked shift, averages, constants and pairs carried, the four types' vectors and the chapters (cites [S10], [S11])

## F-168, changed

- Size: at the base 1339 characters; at the landing 1264 characters; now 1264 characters, over 600.
- Section now: "The specification and the repository's lineage".

At the base:

- F-168 **The specification's number chapters describe the flat library.** Its advanced chapter on rational quantities stays word for word under a callout that marks it superseded. They name eight number types, siblings under `Number`, and not the library's `ZZ8`, `ZZ16`, `NN8` and `NN16` (F-131, the flat tower): read in `Specification/basic-lib/numbers.tex` ("each of the eight number types") and `basic-integers.tex:19-20` ("The five integer types"). They convert by the library's coercions (P-74), and every other conversion is explicit, such as `x.asRR64`. The sign-refined types, such as positive ℚ, are gone; a program tests a value's sign at run time (P-80). ℚ holds +∞, −∞ and 0/0, and claims neither a field nor a total order. `QQ` extends the four algebraic traits that the library declares on it, `StandardPartialOrder`, `StandardMinMax`, `AdditiveGroup` and `MultiplicativeRing`, and their laws hold for the finite rationals. F-172 gives the integer rules. Detail: `compile-ladder/rung-spec-numbers/decision-record.md` section 3; `Specification/basic-lib/numbers.tex`, "Rational Numbers" (ℚ's traits); the callout at the head of `Specification/advanced-lib/numbers-advanced.tex`, "Numbers"; the four types' absence, `compile-ladder/rung-library-small-integer-types/REPORT.md`, "11. Sentences of the specification made false".

Now:

- F-168 **The specification's number chapters describe the flat library.** Its advanced chapter on rational quantities stays word for word under a callout that marks it superseded. They name the library's twelve number types, siblings under `Number` (F-131, the flat tower): `Specification/basic-lib/numbers.tex`, "Rational Numbers", and `basic-integers.tex:19-20` ("The nine integer types are these"). They convert by the library's coercions (P-74), and every other conversion is explicit, such as `x.asRR64`. The sign-refined types, such as positive ℚ, are gone; a program tests a value's sign at run time (P-80). ℚ holds +∞, −∞ and 0/0, and claims neither a field nor a total order. `QQ` extends the four algebraic traits that the library declares on it, `StandardPartialOrder`, `StandardMinMax`, `AdditiveGroup` and `MultiplicativeRing`, and their laws hold for the finite rationals. F-172 gives the integer rules. Detail: `compile-ladder/rung-spec-numbers/decision-record.md` section 3; `Specification/basic-lib/numbers.tex`, "Rational Numbers" (ℚ's traits); the callout at the head of `Specification/advanced-lib/numbers-advanced.tex`, "Numbers"; the 8- and 16-bit types, `compile-ladder/rung-library-small-integers-rr64-ranges/decision-record.md` section 2.

History blocks of the range:

- Written by the gather: 2026-12-22 16:30Z · rewritten · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md`, "2. Defects of the change, fixed" · by climb batch 42d gather: climb batch 42d's rung I2, its record's facts: the 8- and 16-bit types into RR64 (R-1565 fixed), the prelude's checked shift, averages, constants and pairs carried, the four types' vectors and the chapters (cites [S10], [S11])

Report sections that the entry cites: [S18] `Specification/basic-lib/numbers.tex`, "Rational Numbers"; [S18] `Specification/basic-lib/numbers.tex`, "Rational Numbers"; [S19] `Specification/advanced-lib/numbers-advanced.tex`, "Numbers".

## F-172, changed

- Size: at the base 1631 characters; at the landing 1705 characters; now 1705 characters, over 600.
- Section now: "The specification and the repository's lineage".

At the base:

- F-172 **The specification's integer chapter states the library's integer rules for the 32-bit, 64-bit and unbounded integer types.** The getters `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ` keep the value or throw `IntegerOverflow`. `narrow`, `widen`, `signed`, `unsigned` and `big` keep the bits and throw nothing: `narrow` converts a `ZZ64` to `ZZ32`, and an `NN64` to `NN32`, by keeping the low 32 bits, so a value that does not fit wraps. `ZZ` has neither `narrow` nor `widen`. `LSHIFT` and `RSHIFT` work on the five integer types that it names. On `ZZ` they are `shift`, which is exact at any count. On a fixed-size type, `LSHIFT` loses the bits shifted out and throws nothing. `GCD` and `LCM` are nonnegative, and one that a fixed-size type cannot hold throws `IntegerOverflow`. At a negative power, the bases 1 and -1 give their exact power, a base of 0 throws `DivisionByZero`, and any other base throws `IntegerOverflow`. The library follows the same power rule under walk; the compiled path's own library does not (F-263). The chapter does not name `ZZ8`, `ZZ16`, `NN8` or `NN16`, which the library declares (F-571): read in `Specification/basic-lib/basic-integers.tex:19-20`, "The five integer types are these". Detail: `compile-ladder/rung-spec-integer-rules/decision-record.md` section 2; `Specification/basic-lib/basic-integers.tex:39-98` (the conversions and the shifts) and `:562-574` (the power); `Specification/basic/operators/opr-overview.tex:262-268` (`GCD` and `LCM`); the four types' absence, `compile-ladder/rung-library-small-integer-types/REPORT.md`, "11. Sentences of the specification made false".

Now:

- F-172 **The specification's integer chapter states the library's integer rules for the nine integer types.** The getters `asZZ8`, `asZZ16`, `asNN8`, `asNN16`, `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ` keep the value or throw `IntegerOverflow`. `narrow`, `widen`, `signed`, `unsigned` and `big`, on the integer types of 32 and 64 bits and on `ZZ` alone, keep the bits and throw nothing: `narrow` converts a `ZZ64` to `ZZ32`, and an `NN64` to `NN32`, by keeping the low 32 bits, so a value that does not fit wraps. `ZZ` has neither `narrow` nor `widen`. `LSHIFT` and `RSHIFT` work on the nine integer types. On `ZZ` they are `shift`, which is exact at any count. On a fixed-size type, `LSHIFT` loses the bits shifted out and throws nothing, where the checked shift `<<<` throws `IntegerOverflow` (F-610, the prelude's designs carried); the chapter gives beside it `floorAverage`, `ceilingAverage` and the constants `ZZ8_MIN` to `NN64_MAX`. `GCD` and `LCM` are nonnegative, and one that a fixed-size type cannot hold throws `IntegerOverflow`. At a negative power, the bases 1 and -1 give their exact power, a base of 0 throws `DivisionByZero`, and any other base throws `IntegerOverflow`. The library follows the same power rule under walk; the compiled path's own library does not (F-263). Detail: `compile-ladder/rung-spec-integer-rules/decision-record.md` section 2; `Specification/basic-lib/basic-integers.tex` (the conversions, the shifts and the power); `Specification/basic/operators/opr-overview.tex:262-268` (`GCD` and `LCM`); the 8- and 16-bit types, the checked shift, the averages and the constants, `compile-ladder/rung-library-small-integers-rr64-ranges/decision-record.md` section 2.

History blocks of the range:

- Written by the gather: 2026-12-22 16:30Z · rewritten · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md`, "2. Defects of the change, fixed" · by climb batch 42d gather: climb batch 42d's rung I2, its record's facts: the 8- and 16-bit types into RR64 (R-1565 fixed), the prelude's checked shift, averages, constants and pairs carried, the four types' vectors and the chapters (cites [S10], [S11])

## F-229, changed

- Size: at the base 2918 characters; at the landing 2900 characters; now 2900 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-229 **The library's `array1` and `array2` choose a vector or a matrix by a `typecase` over a witness of their result type, at eight number types only.** A witness is `__thrower[\X\]`, a function of type `() -> X` that is never called; a `typecase` on it chooses a branch by the type `X`. The branches are `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR32` and `RR64`; each builds the array at that type and returns it through `cast`, in `additiveIdentity`'s shape. At any other element type, `ZZ8`, `ZZ16`, `NN8` and `NN16` among them (F-571), the factories give a plain array. `Array1` and `Array2` are invariant, so a branch matches only its own number type exactly. `Number` and `AnyIntegral` get a plain array, since `Vector[\Number,n\]` is not well-formed under the element bound `T extends { Number, MultiplicativeRing[\T\] }` of `Vector` and `Matrix`: `Number` is no `MultiplicativeRing` of itself (F-151). The specification's "Array Expressions" makes an array of `Number` elements a vector; the case is contested (R-729). Under walk, a type parameter inferred from a `ZZ32`, `ZZ64` or `RR64` value is that type, so it gets a vector (`tests/ArrayInferredElementVectorWalk`). The witness is of the result type because a witness of the element type failed while walk's `ZZ32` values were of a native object `Int`, now gone (F-379): at `T = Int`, `() -> Int` matched the `ZZ32` branch, and the `cast` of the `ZZ32` vector to an array of `Int` threw `CastError`. Probes outside the library showed the shape on both paths, with their own array trait and two stores, one for `RR64` alone and one generic; a store is the object that holds an array's elements. Their compiled runs used the compiler's prelude, not the one library. Walk ran the uncast `typecase`; the compiled checker refused it, typed as the union of the two stores, and accepted it with the `RR64` branch's result passed through `cast`. Both paths then chose the `RR64` store for `mk[\RR64\](r)` and the generic store for `mk[\ZZ32\](z)`, each with its static argument written. In those probes, a plain `RR64` factory beside the generic one, called from generic code, was accepted by the compiled checker and dispatched to the plain one; walk refused the pair at load. Walk's present load check (F-27, a generic declaration beside a plain one read on their declared domains) was not run on the pair; by reading, it still refuses it by the Return Type Rule. The shape bears on array decision A, how an array of a number type gets its unboxed store (P-84, decision A; P-85, its return after the switch-over). Gated under walk by `tests/ArrayFactoryNumberTypes` and `ArrayFactoryAbstractNumber`; no gated test holds the probes, which are in the history before `84aef6a4f`. Detail: `compile-ladder/rung-library-factories/REPORT.md` sections 1 (the change), 3 and 4 (the ways measured); for the probes, `reviews/array-design-ways.md` sections 0 and 3.

Now:

- F-229 **The library's `array1` and `array2` choose a vector or a matrix by a `typecase` over a witness of their result type, at the twelve number types only.** A witness is `__thrower[\X\]`, a function of type `() -> X` that is never called; a `typecase` on it chooses a branch by the type `X`. The branches are `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR32`, `RR64`, `ZZ8`, `ZZ16`, `NN8` and `NN16`; each builds the array at that type and returns it through `cast`, in `additiveIdentity`'s shape. At any other element type the factories give a plain array. `Array1` and `Array2` are invariant, so a branch matches only its own number type exactly. `Number` and `AnyIntegral` get a plain array, since `Vector[\Number,n\]` is not well-formed under the element bound `T extends { Number, MultiplicativeRing[\T\] }` of `Vector` and `Matrix`: `Number` is no `MultiplicativeRing` of itself (F-151). The specification's "Array Expressions" makes an array of `Number` elements a vector; the case is contested (R-729). Under walk, a type parameter inferred from a `ZZ32`, `ZZ64` or `RR64` value is that type, so it gets a vector (`tests/ArrayInferredElementVectorWalk`). The witness is of the result type because a witness of the element type failed while walk's `ZZ32` values were of a native object `Int`, now gone (F-379): at `T = Int`, `() -> Int` matched the `ZZ32` branch, and the `cast` of the `ZZ32` vector to an array of `Int` threw `CastError`. Probes outside the library showed the shape on both paths, with their own array trait and two stores, one for `RR64` alone and one generic; a store is the object that holds an array's elements. Their compiled runs used the compiler's prelude, not the one library. Walk ran the uncast `typecase`; the compiled checker refused it, typed as the union of the two stores, and accepted it with the `RR64` branch's result passed through `cast`. Both paths then chose the `RR64` store for `mk[\RR64\](r)` and the generic store for `mk[\ZZ32\](z)`, each with its static argument written. In those probes, a plain `RR64` factory beside the generic one, called from generic code, was accepted by the compiled checker and dispatched to the plain one; walk refused the pair at load. Walk's present load check (F-27, a generic declaration beside a plain one read on their declared domains) was not run on the pair; by reading, it still refuses it by the Return Type Rule. The shape bears on array decision A, how an array of a number type gets its unboxed store (P-84, decision A; P-85, its return after the switch-over). Gated under walk by `tests/ArrayFactoryNumberTypes` and `ArrayFactoryAbstractNumber`; no gated test holds the probes, which are in the history before `84aef6a4f`. Detail: `compile-ladder/rung-library-factories/REPORT.md` sections 1 (the change), 3 and 4 (the ways measured); for the probes, `reviews/array-design-ways.md` sections 0 and 3.

History blocks of the range:

- Written by the gather: 2026-12-22 16:30Z · rewritten · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md`, "2. Defects of the change, fixed" · by climb batch 42d gather: climb batch 42d's rung I2, its record's facts: the 8- and 16-bit types into RR64 (R-1565 fixed), the prelude's checked shift, averages, constants and pairs carried, the four types' vectors and the chapters (cites [S10], [S11])

## F-240, changed

- Size: at the base 979 characters; at the landing 979 characters; now 979 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 235 s and its distance stage 400 s at the last landed gate, climb batch 42c's.** The count table records no seconds, so its time is read from the file times of the gate's log. Those are the times of `checker-count/javac.txt` and `checker-count/run.txt`, and nothing ran beside the count stage. The distance table's `#seconds` row gives 400 s for its 14 components, 218 s of them for `FortressLibrary`. The stages ran on a 2.10 GHz Intel Xeon with 4 CPUs, as the table's `#machine` row gives. The distance stage started at a load of 0.29, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load and on a like host. Source: the file times of the gate's log, and `compile-ladder/climb-batch-42c/gate/distance.txt`. Detail, for how load lengthens a stage: `reviews/batch-16-review.md`, section 2.

Now:

- F-240 **The checker's count stage takes about 180 s and its distance stage 362 s at the last landed gate, climb batch 42d's.** The count table records no seconds, so its time is read from the file times of the gate's log. Those are the times of `checker-count/javac.txt` and `checker-count/run.txt`, and nothing ran beside the count stage. The distance table's `#seconds` row gives 362 s for its 14 components, 210 s of them for `FortressLibrary`. The stages ran on a 2.10 GHz Intel Xeon with 4 CPUs, as the table's `#machine` row gives. The distance stage started at a load of 0.31, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load and on a like host. Source: the file times of the gate's log, and `compile-ladder/climb-batch-42d/gate/distance.txt`. Detail, for how load lengthens a stage: `reviews/batch-16-review.md`, section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-22 18:55Z · rewritten · by climb batch 42d commit stage: climb batch 42d's gate: count stage 180 s from the file times of checker-count/javac.txt (18:49:56) and run.txt (18:52:56), step 7's log written before (18:49:38), nothing beside it; distance.txt '#seconds 362 FortressLibrary 210', '#machine ... @ 2.10GHz ... load at start 0.31', '14 components in one JVM'

## F-264, changed

- Size: at the base 2416 characters; at the landing 2433 characters; now 2433 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-264 **In the interpreter's library, eighteen `Vector` and `Matrix` operators and three branches of the array factories get their declared type through the function `cast`, and so does the sub-array that `Array2`'s column and row subscripts pass to `Col` and `Row`.** `cast[\T\](x)` returns `x` if it has type `T`, and raises `CastError` if not (`Library/FortressLibrary.fss`). The operators are `Vector`'s `+`, binary and unary `-`, `scale` and `pmul`, and `Matrix`'s `+`, binary and unary `-`, `scale` and `pmul`, and the scalar extension's eight `+`, `-`, `MIN` and `MAX` between a `Matrix` and a scalar (F-119). Each builds its result with the inherited `map` or `ivmap`, typed `Array1` or `Array2`, and so through `replica`, the method that makes an array of the same layout. The factory branches are those of `__builtinFactory1`, `__immutableFactory1` and `__builtinFactory2` for an array whose lowest indices are 0, each cast to its factory's declared result type. The subscripts are `a[:, j]` and `a[i, :]`. Each builds its sub-array with a range subscript, which answers an unsized `Array`, and the cast gives it the sized `Array2` that the field of `Col` or `Row` takes. Seven bodies build with `fill` or `tabulate` and need no cast, since `Vector` and `Matrix` redeclare those two at their own type (F-158): the factories `vector(v)`, `tabulatedVector` and `matrix(v)`, `Matrix`'s `rmul` and `lmul`, and `Vector`'s `+` and `-` with a number (`Library/FortressLibrary.fss:2958-2959`; `tests/VectorOwnNumberScalarWalk.fss`, and compiled `one_library_tests/OneLibraryVectorOwnNumberScalar`). So the compiled checker accepts all these bodies (the distance stage). Under walk the first ten operators' casts hold at the eight number types at which `array1` and `array2` build a vector (F-229), observed in `tests/VectorMatrixCastsWalk.fss`. A `Vector` whose `replica` answers an array that is not a `Vector`, or a `Matrix` whose `replica` answers one that is not a `Matrix`, raises `CastError` at the first ten operators; this was observed in the rung's review, and no test asserts it. A `Matrix` at a number type that a program declares raises `CastError` at each operator that casts to `Matrix` (R-1356). Detail: `compile-ladder/rung-array-sites/REPORT.md` sections 1 and 5 (each change with its sites; walk's runs); `compile-ladder/rung-array-sites/SKEPTIC.md` section 3, finding 3 (the `CastError` case).

Now:

- F-264 **In the interpreter's library, eighteen `Vector` and `Matrix` operators and three branches of the array factories get their declared type through the function `cast`, and so does the sub-array that `Array2`'s column and row subscripts pass to `Col` and `Row`.** `cast[\T\](x)` returns `x` if it has type `T`, and raises `CastError` if not (`Library/FortressLibrary.fss`). The operators are `Vector`'s `+`, binary and unary `-`, `scale` and `pmul`, and `Matrix`'s `+`, binary and unary `-`, `scale` and `pmul`, and the scalar extension's eight `+`, `-`, `MIN` and `MAX` between a `Matrix` and a scalar (F-119). Each builds its result with the inherited `map` or `ivmap`, typed `Array1` or `Array2`, and so through `replica`, the method that makes an array of the same layout. The factory branches are those of `__builtinFactory1`, `__immutableFactory1` and `__builtinFactory2` for an array whose lowest indices are 0, each cast to its factory's declared result type. The subscripts are `a[:, j]` and `a[i, :]`. Each builds its sub-array with a range subscript, which answers an unsized `Array`, and the cast gives it the sized `Array2` that the field of `Col` or `Row` takes. Seven bodies build with `fill` or `tabulate` and need no cast, since `Vector` and `Matrix` redeclare those two at their own type (F-158): the factories `vector(v)`, `tabulatedVector` and `matrix(v)`, `Matrix`'s `rmul` and `lmul`, and `Vector`'s `+` and `-` with a number (`Library/FortressLibrary.fss:3010-3011`; `tests/VectorOwnNumberScalarWalk.fss`, and compiled `one_library_tests/OneLibraryVectorOwnNumberScalar`). So the compiled checker accepts all these bodies (the distance stage). Under walk the first ten operators' casts hold at the number types at which `array1` and `array2` build a vector (F-229), observed at eight of the twelve in `tests/VectorMatrixCastsWalk.fss`. A `Vector` whose `replica` answers an array that is not a `Vector`, or a `Matrix` whose `replica` answers one that is not a `Matrix`, raises `CastError` at the first ten operators; this was observed in the rung's review, and no test asserts it. A `Matrix` at a number type that a program declares raises `CastError` at each operator that casts to `Matrix` (R-1356). Detail: `compile-ladder/rung-array-sites/REPORT.md` sections 1 and 5 (each change with its sites; walk's runs); `compile-ladder/rung-array-sites/SKEPTIC.md` section 3, finding 3 (the `CastError` case).

History blocks of the range:

- Written by the gather: 2026-12-22 16:30Z · rewritten · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md`, "2. Defects of the change, fixed" · by climb batch 42d gather: climb batch 42d's rung I2, its record's facts: the 8- and 16-bit types into RR64 (R-1565 fixed), the prelude's checked shift, averages, constants and pairs carried, the four types' vectors and the chapters (cites [S10], [S11])
- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in FortressLibrary.fss

## F-269, changed

- Size: at the base 1158 characters; at the landing 1997 characters; now 1997 characters, over 600.
- Section now: "Execution model".

At the base:

- F-269 **Under walk, a program's declarations of a library operator name are checked against the library's only when the program declares two or more of that name, and only on a cold cache.** One such declaration is not checked. Two or more are checked with the library's declarations, and the check could refuse them beside the library's generic declarations, even where they are more specific than the library's: so it refused the `Matrix`-specialised elementwise `×` of `apl/mg/elemwise_nat_probe.fss`. The refusal and the probe's were observed before R-341 was fixed, by admitting a program's generic operator beside a self-typed trait's functional method; the probe was not run since. The cold cache is R-342's: walk runs this check only when it analyses the library afresh, not when it reads the library back from its cache, so a test that depends on this check must run from an empty caches folder; deleting the program's own entries does not bring the check back. Detail: `compile-ladder/rung-library-comments/REPORT.md` section 4, a gated run that met a warm cache; `compile-ladder/rung-walk-generic-pairs/REPORT.md` section 5, the probe's refusal.

Now:

- F-269 **Under walk, a program's declarations of a library operator name are checked against the library's only when the program declares two or more of that name, and only on a cold cache.** One such declaration is not checked. Two or more are checked with the library's declarations, and the check could refuse them beside the library's generic declarations, even where they are more specific than the library's: so it refused the `Matrix`-specialised elementwise `×` of `apl/mg/elemwise_nat_probe.fss`. The refusal and the probe's were observed before R-341 was fixed, by admitting a program's generic operator beside a self-typed trait's functional method; the probe was not run since. At `e95e207f4e` the check still refuses a program that declares `+` twice, in a trait `Money` and in its object, beside `FortressLibrary`'s `+` between a matrix and a number: over an empty caches folder its first run is refused at load and its second runs, and over the base build's filled folder it runs (`reviews/disk-caches-2026-12-22/scripts/e4-walk.sh`). The cold cache is R-342's: the load check takes two operators as excluding each other where the fixity objects of their names are not one object (`OverloadedFunction.OverloadComparisonResult.compare`), and a name read back from walk's cache has an object of its own, so an operator of the library read back is not refused beside the program's, and two operators of one component are refused only on the run that analyses it, where a pair of functions named by identifiers is refused on every run. So a test that depends on this check must run from an empty caches folder; deleting the program's own entries does not bring the check back. Detail: `compile-ladder/rung-library-comments/REPORT.md` section 4, a gated run that met a warm cache; `compile-ladder/rung-walk-generic-pairs/REPORT.md` section 5, the probe's refusal; the fixities, `compile-ladder/rung-operator-parameters-second/SKEPTIC.md`, "4. Walk's refusal of operators and its cache".

History blocks of the range:

- Written by the disk-cache probe: 2026-12-22 09:32Z · rewritten · from `explorations/reviews/disk-caches-2026-12-22/REPORT.md`, "3.2 The verdicts" · commit `0ded4ecc7` · by the disk-cache probe: the cold and the warm load run again on the present tree (cites [S20])
- Written by the gather: 2026-12-22 16:27Z · rewritten · from `explorations/compile-ladder/rung-operator-parameters-second/REPORT.md`, "2. What changed, and why" · from `explorations/compile-ladder/rung-operator-parameters-second/SKEPTIC.md`, "4. Walk's refusal of operators and its cache" · by climb batch 42d gather: climb batch 42d's rung D4, its record's facts: walk's half of the rule for an operator parameter's method and an imported api's opr-parameterised trait on both paths (R-1596 to R-1599 fixed); the cause of R-342, a comparison of fixities by identity (cites [S21], [S22])

Report sections that the entry cites: [S22] `compile-ladder/rung-operator-parameters-second/SKEPTIC.md`, "4. Walk's refusal of operators and its cache".

## F-276, changed

- Size: at the base 859 characters; at the landing 931 characters; now 931 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-276 **In the interpreter's library, `String`'s `||`, `|||`, `//` and `///` are each three top-level operators, at `(Any, String)`, `(String, String)` and `(String, Any)`.** They are declared in `Library/FortressLibrary.fsi`. The `(String, String)` `||` reaches the string objects' own `||` by `typecase` (F-249, that route and its result under walk). Under walk, a program's own trait with a functional `||`, `|||`, `//` or `///` that can meet `String` needs `excludes { String }` or the meet (R-342: walk checks such a pair only when it analyses the library again). Tests: `tests/StringConcatenationFamiliesWalk.fss`; the distance stage, which checks every operator (F-281); `tests/XXXFunctionalMethodMeetOperator.fss` (walk's missing meet check of symbolic operators, R-611). Detail: `compile-ladder/rung-symbolic-library/REPORT.md` sections 1, 3 and 4.

Now:

- F-276 **In the interpreter's library, `String`'s `||`, `|||`, `//` and `///` are each three top-level operators, at `(Any, String)`, `(String, String)` and `(String, Any)`.** They are declared in `Library/FortressLibrary.fsi`. The `(String, String)` `||` reaches the string objects' own `||` by `typecase` (F-249, that route and its result under walk). Under walk, a program's own trait with a functional `||`, `|||`, `//` or `///` that can meet `String` needs `excludes { String }` or the meet (R-342: walk refuses such a pair only on the run that analyses the library, and loads it on each run that reads the library back from its cache). Tests: `tests/StringConcatenationFamiliesWalk.fss`; the distance stage, which checks every operator (F-281); `tests/XXXFunctionalMethodMeetOperator.fss` (walk's missing meet check of symbolic operators, R-611). Detail: `compile-ladder/rung-symbolic-library/REPORT.md` sections 1, 3 and 4.

History blocks of the range:

- Written by the merged-diff review: 2026-12-22 17:19Z · rewritten · from `explorations/compile-ladder/rung-operator-parameters-second/SKEPTIC.md`, "4. Walk's refusal of operators and its cache" · by merged-diff review, climb batch 42d: the mechanism as R-342 now gives it: the load check runs at every load and compares two operators' fixities by identity (cites [S22])

## F-314, changed

- Size: at the base 1778 characters; at the landing 1780 characters; now 1780 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-314 **Under walk, `GCD` and `LCM` on the 32-bit, 64-bit and unbounded integer types, `partitionL` on the four 32- and 64-bit types, `CHOOSE` on `NN64` and `ZZ`, `ZZ`'s `cmp` and `nanoTime` name helpers of `nativeHelpers/`, none of which holds static state.** There are 18 helpers. They keep every value that the glue classes gave, except that of `ZZ`'s `CHOOSE` out of range, which answers as F-316 states for the integer types. The 8- and 16-bit types bind `GCD`, `LCM` and `CHOOSE` to helpers of their own classes over `SmallIntegers.gcd`, `lcm` and `choose`, which call `unsignedLongGcd` and `simpleIntArith.intOverflowingChoose` (F-571). `CHOOSE` on `ZZ32`, `ZZ64` and `NN32` binds a helper outside these 18, as `ZZ32`'s `simpleIntArith.intOverflowingChoose` (`Library/FortressLibrary.fss:985-986`). On the compiled path the same bindings call the same helpers (F-298), tested by `compiler_tests/NativeHelperFamilyDivisorsCompiled`. The bindings build P-58 (every binding names a static helper), P-70 (`GCD` and `LCM` nonnegative) and P-73 (fixed-width overflow under walk, unsigned too). The helpers stand at the ends of `simpleIntArith`, `simpleLongArith`, `simpleUnsignedIntArith`, `simpleUnsignedLongArith` and `simpleArbitraryPrecisionArith`, and the fixed widths' helpers share one unsigned Euclid's algorithm, `simpleUnsignedLongArith.unsignedLongGcd`. `nanoTime` answers `ZZ64` in the one library, while the compiler's prelude declares it at `RR64`, so its type differs between the paths (R-75). Test: `tests/NativeHelperFamilyDivisorsWalk.fss`, `compiler_tests/NativeHelperFamilyDivisorsCompiled`. Detail: `compile-ladder/rung-natives-divisors/REPORT.md`, "1. What changed and why", whose table gives each string's line and its helper, and "5. Old against new".

Now:

- F-314 **Under walk, `GCD` and `LCM` on the 32-bit, 64-bit and unbounded integer types, `partitionL` on the four 32- and 64-bit types, `CHOOSE` on `NN64` and `ZZ`, `ZZ`'s `cmp` and `nanoTime` name helpers of `nativeHelpers/`, none of which holds static state.** There are 18 helpers. They keep every value that the glue classes gave, except that of `ZZ`'s `CHOOSE` out of range, which answers as F-316 states for the integer types. The 8- and 16-bit types bind `GCD`, `LCM` and `CHOOSE` to helpers of their own classes over `SmallIntegers.gcd`, `lcm` and `choose`, which call `unsignedLongGcd` and `simpleIntArith.intOverflowingChoose` (F-571). `CHOOSE` on `ZZ32`, `ZZ64` and `NN32` binds a helper outside these 18, as `ZZ32`'s `simpleIntArith.intOverflowingChoose` (`Library/FortressLibrary.fss:1002-1003`). On the compiled path the same bindings call the same helpers (F-298), tested by `compiler_tests/NativeHelperFamilyDivisorsCompiled`. The bindings build P-58 (every binding names a static helper), P-70 (`GCD` and `LCM` nonnegative) and P-73 (fixed-width overflow under walk, unsigned too). The helpers stand at the ends of `simpleIntArith`, `simpleLongArith`, `simpleUnsignedIntArith`, `simpleUnsignedLongArith` and `simpleArbitraryPrecisionArith`, and the fixed widths' helpers share one unsigned Euclid's algorithm, `simpleUnsignedLongArith.unsignedLongGcd`. `nanoTime` answers `ZZ64` in the one library, while the compiler's prelude declares it at `RR64`, so its type differs between the paths (R-75). Test: `tests/NativeHelperFamilyDivisorsWalk.fss`, `compiler_tests/NativeHelperFamilyDivisorsCompiled`. Detail: `compile-ladder/rung-natives-divisors/REPORT.md`, "1. What changed and why", whose table gives each string's line and its helper, and "5. Old against new".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in FortressLibrary.fss

Report sections that the entry cites: [S23] `compile-ladder/rung-natives-divisors/REPORT.md`, "1. What changed and why".

## F-324, changed

- Size: at the base 1886 characters; at the landing 1884 characters; now 1884 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-324 **The one library's `Number` declares no member: each number type declares its own getter `asRR64`, and an `=` at each number type that it converts from or into.** `Number`'s `comprises` clause, `asFloat`, `=` and `exactValue` are struck (`Library/FortressLibrary.fss` and `.fsi`, trait `Number`). Each number type declares `getter asRR64(): RR64` in its api, abstract in `QQ`, and no type declares `asFloat`. 28 declarations give a pair of `=` for each of the 14 coercions among the number types other than `ZZ8`, `ZZ16`, `NN8` and `NN16`, and for each of the 23 coercions from `ZZ8`, `ZZ16`, `NN8` and `NN16` a pair of `=` is declared, one at each of the two types (F-571), so two numbers of different types compare by value where a coercion joins them. Otherwise they compare by the fallback `a SEQV b`, or by a written `x.asRR64 = y`, and a program's own number type compares by its own `=` or by the fallback. The vector norm is declared at each number type but `ZZ8`, `ZZ16`, `NN8` and `NN16`. The reflective generator's `genType` (`Library/ReflectiveQuickCheck.fss`) makes a `Number` by a fixed choice among `RR64`, `RR32`, `QQ`, `AnyIntegral` and `ZZ32`. It builds P-160's second step, the open `Number`, and P-165, the getter `asRR64`. Gated by `tests/AsRR64GetterWalk`, `one_library_tests/OneLibraryAsRR64Getter`, `tests/NumberOwnTypeNoAsFloatWalk`, `NumberEqualityOwnTypeWalk`, `NumberMixedEqualityWalk`, `VectorNormElementTypesWalk`, `NumberOwnTypeArrayWalk`, `NumberOpenTraitPlusBesideArrayWalk` and the team's `ReflectiveQuickCheckTest`. Detail: `compile-ladder/rung-number-open/REPORT.md`, and for the getter, with the lines of its eight declarations, `compile-ladder/rung-as-rr64-getter/REPORT.md`, "What changed and why"; the 8- and 16-bit types' getter, `=` and coercions, `compile-ladder/rung-library-small-integer-types/REPORT.md`, "1. What changed and why".

Now:

- F-324 **The one library's `Number` declares no member: each number type declares its own getter `asRR64`, and an `=` at each number type that it converts from or into.** `Number`'s `comprises` clause, `asFloat`, `=` and `exactValue` are struck (`Library/FortressLibrary.fss` and `.fsi`, trait `Number`). Each number type declares `getter asRR64(): RR64` in its api, abstract in `QQ`, and no type declares `asFloat`. 28 declarations give a pair of `=` for each of the 14 coercions among the number types other than `ZZ8`, `ZZ16`, `NN8` and `NN16`, and for each of the 27 coercions from `ZZ8`, `ZZ16`, `NN8` and `NN16`, the four into `RR64` among them, a pair of `=` is declared, one at each of the two types (F-571), so two numbers of different types compare by value where a coercion joins them. Otherwise they compare by the fallback `a SEQV b`, or by a written `x.asRR64 = y`, and a program's own number type compares by its own `=` or by the fallback. The vector norm is declared at each number type. The reflective generator's `genType` (`Library/ReflectiveQuickCheck.fss`) makes a `Number` by a fixed choice among `RR64`, `RR32`, `QQ`, `AnyIntegral` and `ZZ32`. It builds P-160's second step, the open `Number`, and P-165, the getter `asRR64`. Gated by `tests/AsRR64GetterWalk`, `one_library_tests/OneLibraryAsRR64Getter`, `tests/NumberOwnTypeNoAsFloatWalk`, `NumberEqualityOwnTypeWalk`, `NumberMixedEqualityWalk`, `VectorNormElementTypesWalk`, `NumberOwnTypeArrayWalk`, `NumberOpenTraitPlusBesideArrayWalk` and the team's `ReflectiveQuickCheckTest`. Detail: `compile-ladder/rung-number-open/REPORT.md`, and for the getter, with the lines of its eight declarations, `compile-ladder/rung-as-rr64-getter/REPORT.md`, "What changed and why"; the 8- and 16-bit types' getter, `=` and coercions, `compile-ladder/rung-library-small-integer-types/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-22 16:30Z · rewritten · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md`, "2. Defects of the change, fixed" · by climb batch 42d gather: climb batch 42d's rung I2, its record's facts: the 8- and 16-bit types into RR64 (R-1565 fixed), the prelude's checked shift, averages, constants and pairs carried, the four types' vectors and the chapters (cites [S10], [S11])

Report sections that the entry cites: [S24] `compile-ladder/rung-as-rr64-getter/REPORT.md`, "What changed and why"; [S12] `compile-ladder/rung-library-small-integer-types/REPORT.md`, "1. What changed and why".

## F-333, changed

- Size: at the base 2808 characters; at the landing 2808 characters; now 2808 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-333 **The one library's arrays hold their elements in a Java-backed store in a field, which walk answers with its own `AtomicArray`.** `NativeArray` is a plain component: `PrimitiveArray` and `PrimImmutableArray` hold a `JavaArrayStore` of `FortressLibrary` in the field `mem` and read through `cast[\T\]`, and `PrimImmutableRR64Array` holds a `JavaRR64ArrayStore`. `PrimImmutableRR64Array` is in the api, and no factory chooses it (P-84, arrays stored unboxed; P-192, array decision A: the loader's layout by the element type's representation). The stores' 7 bindings name `nativeHelpers/arrayOps` over the compiled `FortressArrayStore`, an `Object[]`, and `FortressRR64ArrayStore`, a `double[]`; NamingCzar's walk-world table reads the two classes as the two traits. Every array that the one library's factories make, a `Vector`, `Matrix`, `Array1`, `Array2` or `Array3` at any element type, holds its elements in one `PrimitiveArray`: the `mem` field of `__DefaultVector`, `__DefaultMatrix`, `__DefaultArray2` or `__DefaultArray3`, or `array1`'s last arm bare (`Library/FortressLibrary.fss:2968`, `:3399`, `:3192`, `:3661`, `:3015`). So `PrimitiveArray`'s field chooses the store of every array, below the factories, with no change to the code generator or the class loader: a probe's scratch patch gave every `RR64` array of C4 and C5 a `double[]` store there, with the quick checks' values unchanged (`perf-probes/unboxed-store/REPORT.md`, sections 2 and 3). The class loader can instead give the instance a `double[]` field, and neither way makes microGPT's step faster at one thread while its reads return boxes (F-497, the `double[]` stores' speed). Walk's loader answers each `arrayOps` name with `ArrayOps$<name>` over `FortressBuiltin`'s private `JavaArrayStoreObject`, an `AtomicArray`, and `JavaRR64ArrayStoreObject`, a `double[]`, and refuses a name with no operation at load. A second initialisation of an element is ignored by walk's `AtomicArray` store and by the compiled `FortressArrayStore` (R-466); the two `RR64` stores, walk's `JavaRR64ArrayStoreObject` and the compiled `FortressRR64ArrayStore`, write it and answer `true`, as `PrimImmutableRR64Array`'s glue did. Walk's former glue classes of the three arrays, `interpreter/glue/prim/PrimitiveArray.java`, `PrimImmutableArray.java` and `PrimImmutableRR64Array.java`, stay in the tree, and no file names them, a worker's choice (`rung-array-store/REPORT.md`, "Decisions", item 9); the reader's and the writer's glue classes stay too. Tests: `tests/ArrayStoreWalk`, `ArrayStoreRR64Walk`, `ArrayInitOnceWalk`, `ArrayOpsMisspeltWalk`, `compiler/runtimeValues/ArrayStoreJUTest`. Detail: `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; where the elements live, `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

Now:

- F-333 **The one library's arrays hold their elements in a Java-backed store in a field, which walk answers with its own `AtomicArray`.** `NativeArray` is a plain component: `PrimitiveArray` and `PrimImmutableArray` hold a `JavaArrayStore` of `FortressLibrary` in the field `mem` and read through `cast[\T\]`, and `PrimImmutableRR64Array` holds a `JavaRR64ArrayStore`. `PrimImmutableRR64Array` is in the api, and no factory chooses it (P-84, arrays stored unboxed; P-192, array decision A: the loader's layout by the element type's representation). The stores' 7 bindings name `nativeHelpers/arrayOps` over the compiled `FortressArrayStore`, an `Object[]`, and `FortressRR64ArrayStore`, a `double[]`; NamingCzar's walk-world table reads the two classes as the two traits. Every array that the one library's factories make, a `Vector`, `Matrix`, `Array1`, `Array2` or `Array3` at any element type, holds its elements in one `PrimitiveArray`: the `mem` field of `__DefaultVector`, `__DefaultMatrix`, `__DefaultArray2` or `__DefaultArray3`, or `array1`'s last arm bare (`Library/FortressLibrary.fss:3020`, `:3459`, `:3252`, `:3725`, `:3071`). So `PrimitiveArray`'s field chooses the store of every array, below the factories, with no change to the code generator or the class loader: a probe's scratch patch gave every `RR64` array of C4 and C5 a `double[]` store there, with the quick checks' values unchanged (`perf-probes/unboxed-store/REPORT.md`, sections 2 and 3). The class loader can instead give the instance a `double[]` field, and neither way makes microGPT's step faster at one thread while its reads return boxes (F-497, the `double[]` stores' speed). Walk's loader answers each `arrayOps` name with `ArrayOps$<name>` over `FortressBuiltin`'s private `JavaArrayStoreObject`, an `AtomicArray`, and `JavaRR64ArrayStoreObject`, a `double[]`, and refuses a name with no operation at load. A second initialisation of an element is ignored by walk's `AtomicArray` store and by the compiled `FortressArrayStore` (R-466); the two `RR64` stores, walk's `JavaRR64ArrayStoreObject` and the compiled `FortressRR64ArrayStore`, write it and answer `true`, as `PrimImmutableRR64Array`'s glue did. Walk's former glue classes of the three arrays, `interpreter/glue/prim/PrimitiveArray.java`, `PrimImmutableArray.java` and `PrimImmutableRR64Array.java`, stay in the tree, and no file names them, a worker's choice (`rung-array-store/REPORT.md`, "Decisions", item 9); the reader's and the writer's glue classes stay too. Tests: `tests/ArrayStoreWalk`, `ArrayStoreRR64Walk`, `ArrayInitOnceWalk`, `ArrayOpsMisspeltWalk`, `compiler/runtimeValues/ArrayStoreJUTest`. Detail: `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; where the elements live, `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in FortressLibrary.fss

Report sections that the entry cites: [S25] `rung-array-store/REPORT.md`, "Decisions"; [S26] `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; [S27] `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

## F-347, changed

- Size: at the base 2533 characters; at the landing 3896 characters; now 3896 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-347 **A place of a numeral as written, on the compiled path, is one value, made once.** Where the fold of the place type's own numeral coercion ends in an `int`, `long`, `float` or `double`, the value is a JVM constant; else it is a `static final` field `numeral$coercion$N` of the component's class, written once, in its static initializer alone, with the value that the place's method makes once, by the coercion's method of the four numbers as `ZZ` values, into a private field `numeral$early$N`, where a read before the initializer's turn also finds it (`compiler/codegen/CodeGen.java`, `emitNumeralCoercionSites`), since at class-file version 69 a `static final` field is written only in `<clinit>` (F-521, the class-file version). A place whose type names a type parameter is a static field of the class that its code is in, which the class loader makes for each instance, filled once, at the place's first evaluation, by a synchronized method of that class (`compiler_tests/NumeralGenericPlaceCompiled`). By reading the code, such a place in a JVM interface, as a trait's class, keeps the call at each evaluation (`CodeGen.genericNumeralPlace`), and the runs of the rung that built it met none. The code generator folds the body of the place's type's coercion, the library's or a program's, over a fragment of constants, bound names, natives over the built-in types' representations and calls of functions and methods in the fragment (`compiler/codegen/NumeralCoercionFold.java`); the method, `coerce✎T№natural` or `coerce✎T№point`, is compiled once in the declaring component and called from any component, and a program type's minus on a negative constant runs once with it (`compiler/codegen/CodeGen.java`). A number of the four that the checker typed at a bounded number type converts in the method from the `ZZ` that holds it, and in the fold into the type's representation (F-407). The component's class is initialized in a root task before `run` (F-348). Tests: `compiler/desugarer/NumeralCoercionFoldJUTest`, `library_tests/NumeralFoldIntegers`, `NumeralFoldFloats`, `compiler_tests/NumeralAcrossComponent`, `one_library_tests/NumeralMinusOnceCompiled`, `compiler_tests/NumeralCoercionOnceCompiled`, `NumeralGenericPlaceCompiled`. Detail: `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; the place whose type names a type parameter, `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)".

Now:

- F-347 **A place of a numeral as written, on the compiled path, is one value, made once.** Where the fold of the place type's own numeral coercion ends in an `int`, `long`, `float` or `double`, the value is a JVM constant; else it is a `static final` field `numeral$coercion$N` of the component's class, written once, in its static initializer alone, with the value that the place's method makes once, by the coercion's method of the four numbers as `ZZ` values, into a private field `numeral$early$N`, where a read before the initializer's turn also finds it (`compiler/codegen/CodeGen.java`, `emitNumeralCoercionSites`), since at class-file version 69 a `static final` field is written only in `<clinit>` (F-521, the class-file version). The fold reads the coercion's body in the component being compiled, else in the entry of `analyzed_cache` for the component that declares the coercion, where the entry is no older than its source (`NumeralCoercionFold.cached`, which gives nothing otherwise, with no error). It tells the repository of no such read, so a program keeps its constant when the coercion's body changes and the library component is compiled again: compiled once more, with its own source unchanged, it still ran with the old value, beside a new program of the same text with the new one (R-1611; observed at `e95e207f4e` over an edited copy of the prelude). So a place at a built-in number type is a constant only beside that entry (R-1576, one source with two sets of class files; R-1540, the one library's `FortressBuiltin`, which the cold library order compiles before `FortressLibrary`), and a missing constant does not show a fault in the fold; observed at `e95e207f4e`'s code, by a compile with the one entry removed and one with it dated before its source. A place whose type names a type parameter is a static field of the class that its code is in, which the class loader makes for each instance, filled once, at the place's first evaluation, by a synchronized method of that class (`compiler_tests/NumeralGenericPlaceCompiled`). By reading the code, such a place in a JVM interface, as a trait's class, keeps the call at each evaluation (`CodeGen.genericNumeralPlace`), and the runs of the rung that built it met none. The code generator folds the body of the place's type's coercion, the library's or a program's, over a fragment of constants, bound names, natives over the built-in types' representations and calls of functions and methods in the fragment (`compiler/codegen/NumeralCoercionFold.java`); the method, `coerce✎T№natural` or `coerce✎T№point`, is compiled once in the declaring component and called from any component, and a program type's minus on a negative constant runs once with it (`compiler/codegen/CodeGen.java`). A number of the four that the checker typed at a bounded number type converts in the method from the `ZZ` that holds it, and in the fold into the type's representation (F-407). The component's class is initialized in a root task before `run` (F-348). Tests: `compiler/desugarer/NumeralCoercionFoldJUTest`, `library_tests/NumeralFoldIntegers`, `NumeralFoldFloats`, `compiler_tests/NumeralAcrossComponent`, `one_library_tests/NumeralMinusOnceCompiled`, `compiler_tests/NumeralCoercionOnceCompiled`, `NumeralGenericPlaceCompiled`. Detail: `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; the entry of `analyzed_cache`, `reviews/architecture-debt-2026-12-22/phases.md`, "1. A compiled component publishes nothing beyond its api, so the code generator reads other components' trees out of the cache folder"; the constant that outlives the body, `reviews/disk-caches-2026-12-22/REPORT.md`, "3.1 The class files"; the place whose type names a type parameter, `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)".

History blocks of the range:

- Written by the record worker of the architecture debt review: 2026-12-22 07:59Z · rewritten · from `explorations/reviews/architecture-debt-2026-12-22/phases.md`, "7. The standing report items" · by the record worker of the architecture debt review: the constant's condition added, that the declaring component's analyzed entry is there and not stale; codegen.md's fourth hand-over is the same fact (cites [S28])
- Written by the disk-cache probe: 2026-12-22 09:32Z · rewritten · from `explorations/reviews/disk-caches-2026-12-22/REPORT.md`, "3.1 The class files" · commit `0ded4ecc7` · by the disk-cache probe: a program keeps its constant after an edit of the coercion's body (cites [S29])

Report sections that the entry cites: [S30] `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; [S31] `reviews/architecture-debt-2026-12-22/phases.md`, "1. A compiled component publishes nothing beyond its api, so the code generator reads other components' trees out of the cache folder"; [S29] `reviews/disk-caches-2026-12-22/REPORT.md`, "3.1 The class files"; [S32] `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)".

## F-349, changed

- Size: at the base 1940 characters; at the landing 1940 characters; now 1940 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-349 **Walk chooses among declarations applicable with coercion by specificity read through other applicable declarations, where none wins directly.** It compares the declarations' instances at the call, except that where one of two is an own generic and exactly one declared domain lies inside the other, the inner one is the more specific, as in its choice without coercion (`moreSpecificDeclaration`; `coercedMoreSpecific`). Where no declaration is generic and the relation has no cycle, that is the specification's choice, the declaration than which no other is more specific (`Specification/basic/conversions-coercions.tex`, "Coercion Resolution"). So a call with three declarations in a chain of coercions runs the most specific one, the head of the chain, as the compiled path does, with no 'Ambiguous coercion' (a probe, no test), and a float numeral to the left of an `RR32` operand runs `RR32`'s operator. Walk's rule for a numeral at a call runs before it: the declaration that fits the numeral at its default, or one strictly below it that the numeral's own coercion reaches (F-366). So a declaration whose declared parameter types lie strictly inside a generic one's runs where the generic one's instance at the call has the same parameter types, as the specification (`conversions-coercions.tex:540-543`) and P-46 ask: `pick(i, b)` for `i: ZZ32` and `b: Box[\RR64\]` runs `pick(x: RR64, b: Box[\RR64\])` beside `pick[\T extends Number\](x: T, b: Box[\T\])`. Source: `interpreter/evaluator/values/OverloadedFunction.java`, `bestMatchWithCoercion`, which falls to `mostSpecificThroughOthers` before 'Ambiguous coercion', read in the code. Tests: `tests/NumeralLeftOfRR32Walk`, and for the generic case `CoercedTieGenericInstanceWalk`. Detail: `compile-ladder/rung-numeral-leftovers/REPORT.md`, "1. What changed and why"; the generic case, `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row".

Now:

- F-349 **Walk chooses among declarations applicable with coercion by specificity read through other applicable declarations, where none wins directly.** It compares the declarations' instances at the call, except that where one of two is an own generic and exactly one declared domain lies inside the other, the inner one is the more specific, as in its choice without coercion (`moreSpecificDeclaration`; `coercedMoreSpecific`). Where no declaration is generic and the relation has no cycle, that is the specification's choice, the declaration than which no other is more specific (`Specification/basic/conversions-coercions.tex`, "Coercion Resolution"). So a call with three declarations in a chain of coercions runs the most specific one, the head of the chain, as the compiled path does, with no 'Ambiguous coercion' (a probe, no test), and a float numeral to the left of an `RR32` operand runs `RR32`'s operator. Walk's rule for a numeral at a call runs before it: the declaration that fits the numeral at its default, or one strictly below it that the numeral's own coercion reaches (F-366). So a declaration whose declared parameter types lie strictly inside a generic one's runs where the generic one's instance at the call has the same parameter types, as the specification (`conversions-coercions.tex:552-555`) and P-46 ask: `pick(i, b)` for `i: ZZ32` and `b: Box[\RR64\]` runs `pick(x: RR64, b: Box[\RR64\])` beside `pick[\T extends Number\](x: T, b: Box[\T\])`. Source: `interpreter/evaluator/values/OverloadedFunction.java`, `bestMatchWithCoercion`, which falls to `mostSpecificThroughOthers` before 'Ambiguous coercion', read in the code. Tests: `tests/NumeralLeftOfRR32Walk`, and for the generic case `CoercedTieGenericInstanceWalk`. Detail: `compile-ladder/rung-numeral-leftovers/REPORT.md`, "1. What changed and why"; the generic case, `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in conversions-coercions.tex

Report sections that the entry cites: [S33] `Specification/basic/conversions-coercions.tex`, "Coercion Resolution"; [S34] `compile-ladder/rung-numeral-leftovers/REPORT.md`, "1. What changed and why"; [S35] `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row".

## F-354, changed

- Size: at the base 10997 characters; at the landing 11608 characters; now 11608 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-354 **Two cold compiles of one source by one build of the compiler give the same class files, whatever else their JVMs compiled and wherever the source sits, and two runs of one compiled program stamp the same classes.** The checker's typing of a reference to an overloaded name (`scala_src/typechecker/impls/Functionals.scala`, `declaredBefore`; R-1487) lists the arrows of the reference's type, and of its overloading type and schema, which the code generator names a reference with written static arguments by, in the order of their declarations: the file's name without its folder, line, column, then the printed arrow (observed in runs before and after, under the default hashes, `-XX:hashCode=0` and `=3`; the reference's own overloadings, which calls read, and `STypeEnv`'s binding of the name keep identity order, read in the code, and no run shows bytes that depend on them). The code generator numbers a component's task classes within the component, from 0 in the order in which it meets them (R-1488; `NamingCzar.gensymTaskName(String, int[])`, `CodeGen.taskClasses`; the class's name, F-557), so a component's jar does not depend on what else its JVM compiled: `RangeInternals` compiled alone and inside `OneLibraryComponents.test` gave the same jar, and the fourteen jars of that group equalled the old code's after their task classes were renumbered (observed in runs at `09abfe223b`'s code); no prelude component, compiled test or other group was compared. The desugarer numbers its temporaries (`unit✎N`, `reduction✎N`, `x✎N`, the assignment and pattern temporaries), which a closure keeps as field names (`compiler/codegen/VarCodeGen.java:578`), by a counter of the compilation unit that its first desugaring starts and its later ones continue (`nodes_util/DesugarerUtil.java`, `beginUnit`, `resumeUnit`, `endUnit`; walk's own rewriting keeps one counter over the JVM, whose names reach no class file), so `Library/String.fss` compiled alone gives the jar that `OneLibraryComponents.test` gives, and `TempNames` alone the jar it gives after another component in one JVM. A DSL template's binder that the expansion renames for hygiene (`k-gN`), which a closure that captures it keeps as a field name, is numbered within the unit's expansion (`syntax_abstractions/phases/Transform.java`, `fresh`), so a component that imports a grammar gives alone the jar that it gives after another grammar's user in one JVM (observed in a probe at `a0655dde47`'s code: `k-g1` both ways, where the JVM's counter gave `k-g6` and `k-g15`). No generated name holds a folder: each class's SourceFile attribute is the source's base name, as javac's (`compiler/codegen/ManglingClassWriter.java`, `visitSource`), and a generic function's instance-table field and the method of a reference that admits several overloads are named by places whose files keep their names and lose their folders (`runtimeSystem/Naming.java`, `withoutFolders`, called by `cacheTableName` and `compiler/OverloadRewriteVisitor.java`), so 26 programs compiled as one group from a folder inside the tree and one outside gave the same jars, and no jar of the prelude, the one library or the one-library tests names a folder (a closure's class name would hold the two files of a span that begins in one file and ends in another, `nodes_util/Span.java`, `toStringWithoutFiles`: read in the code, and no jar of these runs or of the APL program names a folder); the fourteen one-library jars and the prelude's five equal the old code's once SourceFile paths, place folders and temporaries' numbers are normalized (observed in runs at `26e87ab7d7`'s code). The choices a later worker would get wrong: a new generated-class counter must be per component, shared by the component's `CodeGen`s as `genericNumeralPlaces` is, never a static; a desugarer's or a template expansion's counter is the unit's, never the JVM's; a name made from a declaration's place goes through `Naming.withoutFolders`. The following also holds under the default identity hashes, `-XX:hashCode=0` and `-XX:hashCode=3`: where two members of an overload set share a JVM signature, the dispatch method dispatches over the less specific member's set of members, which holds the other's, so the four `RangeInternals` classes whose `narrowToRange` dispatch varied (R-1484) all take the 21-`instanceof` form with its two redundant arms; the code generator writes a dispatch method's tests, a trait's forwarders and a component class's closure-table fields in one order (`compiler/codegen/DispatchOrderJUTest`, `ForwarderOrderJUTest`, `ClosureTableOrderJUTest`: by name, then line and column), a type's narrowing bridges within a name and a generic call's finder where two declarations give its schema by place, and a dispatch method's inference of a static parameter by the parameters' order (`NarrowingBridgeOrderJUTest`, `GenericFinderOrderJUTest`, `DispatchInferenceOrderJUTest`). "Wherever the source sits" holds for a program, not for a component of the library compiled from another tree than `FORTRESS_HOME` (F-570, the byte oracle across two builds). "Cold" matters: a compile that reads the prelude's apis from `analyzed_cache` writes a numeral at a built-in number type as a constant where a cold compile writes a numeral coercion place, so a cold and a warm compile of one source differ, 5 of one program's 8 classes, both running alike (R-1576, and R-1540 for the one library's `FortressBuiltin` compiled beside the other components' jars; observed at `47ec9dd496`'s code, `compile-ladder/rung-compiled-cell-access-emitter/REPORT.md`). The choice a later worker would get wrong: a loop over a set of `Functional`s, of triples holding them or of `TypeStructure`s iterates in identity-hash order; sort it before it writes bytes. The place order compares absolute file names (`PLACE_ORDER`, `compiler/codegen/CodeGen.java:1403-1411`), so where a program's declaration ties with the library's, the bridges and finders ordered by place, and the override a hidden declaration's bridge goes to, follow where the program sits on disk: read in the code; no run shows it, and 110 compiled tests that extend a trait, compiled from a folder that sorts before the prelude's two library folders, one between them and one after both, gave the same jars. Two closure-table declarations of one name, line and column keep the order of the sets that hold them; only an orphaned functional method, cloned from another file's trait for an `opr` parameter, could make such a pair: read in the code, and no run shows it. A dispatch method tests two arms that neither is more specific than the other in one order, by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name), so where the checker accepts a pair that breaks the rules of overloading, as R-918's, the method that runs does not vary between builds (read in the code). Evidence: measured once, two cold compiles by the build of `5b42143876`, one under each hash mode, of the prelude's `CompilerBuiltin` (241 classes) and of the one library's fourteen components (2,194 classes), with no class differing. The comparison is by jar entry, never by jar file: `runtimeSystem/ByteCodeWriter.java:33` makes each `JarEntry` that takes the current time when written, so two equal compiles give jar files whose raw bytes differ (`cmp` reports them different); the review's comparator `jarcmp.py` (its appendix) compares each jar's set of entry names and each entry's bytes, and catches one flipped bit in one class. The loader's output is reproducible too: two runs of `CC64MandelbrotStored` at `FORTRESS_THREADS=1` with `-Dfortress.bytecodes.expanded.directory` wrote equal `expanded.jar`s, 894 stamped classes, and at class-file version 50 the JVM's verifier fell back for the same seven number classes in each, those of F-536; the 894 counted seven classes that only the fall-back verifier loaded; at class-file version 69 the landed code stamps 887 classes, with no fall-back list, since a frame that the verifier refuses is a `VerifyError` at load (F-521, the class-file version). Limits of the trial that compared the cold compiles, the native wrappers and the stamped classes together: one trial at `6c7b36080f` on the base build `b8fccfd90d`, one build run twice, JDK 25, a loaded machine; cold were `AnyType`, `CompilerBuiltin` (242 classes), the 16 prelude native wrappers and the program's own jar (64 classes); the one library's fourteen jars were copied, not compiled, so they prove nothing there; the frames probe then compiled the fourteen cold, twice by the base build of `b8fccfd90d`, one run under each hash mode, and outside R-1484's classes no class differed (`perf-probes/frames-probe/REPORT.md`, sections 3.4 and 7); no other program's stamped classes, and no run at more than one thread. After R-1484's fix, by the build of `6445e57a9b`'s code, which `808c6ef236` landed unchanged: `RangeInternals` (271 classes) compiled under the default hashes, `-XX:hashCode=0` and `=3`, `FortressLibrary` (1,575) and `CompilerBuiltin` (241) under the default and `=3`, and 53 jars of `compiler_tests` (1,109 classes) under the default and `=3`, each component alone in its own JVM, gave the same classes in each mode, but for `XXXOverloadedFnValueCaptured`'s, whose order of arrows R-1487's fix made the declarations' order (observed in runs before and after, above). Detail: the desugarer's temporaries and the names without folders, their causes, fixes and comparisons, `compile-ladder/fix-deterministic-compile/NAMES.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md`, "3. Is it correct?"; the template's binders, the place order's folders and the spans, the same SKEPTIC, "4. The three sites read in the code"; the task classes' cause, fix and comparison, `compile-ladder/fix-deterministic-compile/TASKS.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md`, "3. Is it correct?"; R-1484's cause, fix and the comparisons before and after, `compile-ladder/fix-deterministic-compile/REPORT.md`, "6. Before and after (step 3)", and `compile-ladder/fix-deterministic-compile/SKEPTIC.md`, "3. Correctness"; R-1487 and R-1488, the same REPORT, "5. Findings beside the fix"; the checker's exception's cause, fix and comparisons, `compile-ladder/fix-deterministic-compile/CHECKER.md`, "5. Before and after", and `compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md`, "4. Correctness"; `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; the closure-table order and its tie, `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings"; the trial of the cold compiles, the native wrappers and the stamped classes together, `reviews/compiler-architecture-review-2026-12-14.md`, "3.3 The result".

Now:

- F-354 **Two cold compiles of one source by one build of the compiler give the same class files, whatever else their JVMs compiled and wherever the source sits, and two runs of one compiled program stamp the same classes.** The checker's typing of a reference to an overloaded name (`scala_src/typechecker/impls/Functionals.scala`, `declaredBefore`; R-1487) lists the arrows of the reference's type, and of its overloading type and schema, which the code generator names a reference with written static arguments by, in the order of their declarations: the file's name without its folder, line, column, then the printed arrow (observed in runs before and after, under the default hashes, `-XX:hashCode=0` and `=3`; the reference's own overloadings, which calls read, and `STypeEnv`'s binding of the name keep identity order, read in the code, and no run shows bytes that depend on them). The code generator numbers a component's task classes within the component, from 0 in the order in which it meets them (R-1488; `NamingCzar.gensymTaskName(String, int[])`, `CodeGen.taskClasses`; the class's name, F-557), so a component's jar does not depend on what else its JVM compiled: `RangeInternals` compiled alone and inside `OneLibraryComponents.test` gave the same jar, and the fourteen jars of that group equalled the old code's after their task classes were renumbered (observed in runs at `09abfe223b`'s code); no prelude component, compiled test or other group was compared. The desugarer numbers its temporaries (`unit✎N`, `reduction✎N`, `x✎N`, the assignment and pattern temporaries), which a closure keeps as field names (`compiler/codegen/VarCodeGen.java:571`), by a counter of the compilation unit that its first desugaring starts and its later ones continue (`nodes_util/DesugarerUtil.java`, `beginUnit`, `resumeUnit`, `endUnit`; walk's own rewriting keeps one counter over the JVM, whose names reach no class file), so `Library/String.fss` compiled alone gives the jar that `OneLibraryComponents.test` gives, and `TempNames` alone the jar it gives after another component in one JVM. A DSL template's binder that the expansion renames for hygiene (`k-gN`), which a closure that captures it keeps as a field name, is numbered within the unit's expansion (`syntax_abstractions/phases/Transform.java`, `fresh`), so a component that imports a grammar gives alone the jar that it gives after another grammar's user in one JVM (observed in a probe at `a0655dde47`'s code: `k-g1` both ways, where the JVM's counter gave `k-g6` and `k-g15`). No generated name holds a folder: each class's SourceFile attribute is the source's base name, as javac's (`compiler/codegen/ManglingClassWriter.java`, `visitSource`), and a generic function's instance-table field and the method of a reference that admits several overloads are named by places whose files keep their names and lose their folders (`runtimeSystem/Naming.java`, `withoutFolders`, called by `cacheTableName` and `compiler/OverloadRewriteVisitor.java`), so 26 programs compiled as one group from a folder inside the tree and one outside gave the same jars, and no jar of the prelude, the one library or the one-library tests names a folder (a closure's class name would hold the two files of a span that begins in one file and ends in another, `nodes_util/Span.java`, `toStringWithoutFiles`: read in the code, and no jar of these runs or of the APL program names a folder); the fourteen one-library jars and the prelude's five equal the old code's once SourceFile paths, place folders and temporaries' numbers are normalized (observed in runs at `26e87ab7d7`'s code). The choices a later worker would get wrong: a new generated-class counter must be per component, shared by the component's `CodeGen`s as `genericNumeralPlaces` is, never a static; a desugarer's or a template expansion's counter is the unit's, never the JVM's; a name made from a declaration's place goes through `Naming.withoutFolders`. The following also holds under the default identity hashes, `-XX:hashCode=0` and `-XX:hashCode=3`: where two members of an overload set share a JVM signature, the dispatch method dispatches over the less specific member's set of members, which holds the other's, so the four `RangeInternals` classes whose `narrowToRange` dispatch varied (R-1484) all take the 21-`instanceof` form with its two redundant arms; the code generator writes a dispatch method's tests, a trait's forwarders and a component class's closure-table fields in one order (`compiler/codegen/DispatchOrderJUTest`, `ForwarderOrderJUTest`, `ClosureTableOrderJUTest`: by name, then line and column), a type's narrowing bridges within a name and a generic call's finder where two declarations give its schema by place, and a dispatch method's inference of a static parameter by the parameters' order (`NarrowingBridgeOrderJUTest`, `GenericFinderOrderJUTest`, `DispatchInferenceOrderJUTest`). "Wherever the source sits" holds for a program, not for a component of the library compiled from another tree than `FORTRESS_HOME` (F-570, the byte oracle across two builds). "Cold" matters: a numeral at a built-in number type compiles to a constant only where `analyzed_cache` holds the entry of the library component that declares its coercion (F-347, a numeral's place), and a stack-map frame names another component's class only where that component's jar is in `bytecode_cache` (R-1610), so two compiles of one source from caches in different states can differ (R-1576, one source with two sets of class files; R-1540, a library component's class files by the order of the compiles). Of 404 programs of `compiler_tests/`, compiled against the prelude at `e95e207f4e` in one JVM for each state, 290 got other class files without the library components' trees in `analyzed_cache`, 15 without the library's jars, and none with the apis analysed in the same JVM instead of read; `FortressBuiltin` compiled alone without `FortressLibrary`'s entry gives the cold jar. Where both forms were run they ran alike, until the library body that a constant was folded from changes (R-1611). The choice a later worker would get wrong: a loop over a set of `Functional`s, of triples holding them or of `TypeStructure`s iterates in identity-hash order; sort it before it writes bytes. The place order compares absolute file names (`PLACE_ORDER`, `compiler/codegen/CodeGen.java:1404-1412`), so where a program's declaration ties with the library's, the bridges and finders ordered by place, and the override a hidden declaration's bridge goes to, follow where the program sits on disk: read in the code; no run shows it, and 110 compiled tests that extend a trait, compiled from a folder that sorts before the prelude's two library folders, one between them and one after both, gave the same jars. Two closure-table declarations of one name, line and column keep the order of the sets that hold them; only an orphaned functional method, cloned from another file's trait for an `opr` parameter, could make such a pair: read in the code, and no run shows it. A dispatch method tests two arms that neither is more specific than the other in one order, by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name), so where the checker accepts a pair that breaks the rules of overloading, as R-918's, the method that runs does not vary between builds (read in the code). Evidence: measured once, two cold compiles by the build of `5b42143876`, one under each hash mode, of the prelude's `CompilerBuiltin` (241 classes) and of the one library's fourteen components (2,194 classes), with no class differing. The comparison is by jar entry, never by jar file: `runtimeSystem/ByteCodeWriter.java:33` makes each `JarEntry` that takes the current time when written, so two equal compiles give jar files whose raw bytes differ (`cmp` reports them different); the review's comparator `jarcmp.py` (its appendix) compares each jar's set of entry names and each entry's bytes, and catches one flipped bit in one class. The loader's output is reproducible too: two runs of `CC64MandelbrotStored` at `FORTRESS_THREADS=1` with `-Dfortress.bytecodes.expanded.directory` wrote equal `expanded.jar`s, 894 stamped classes, and at class-file version 50 the JVM's verifier fell back for the same seven number classes in each, those of F-536; the 894 counted seven classes that only the fall-back verifier loaded; at class-file version 69 the landed code stamps 887 classes, with no fall-back list, since a frame that the verifier refuses is a `VerifyError` at load (F-521, the class-file version). Limits of the trial that compared the cold compiles, the native wrappers and the stamped classes together: one trial at `6c7b36080f` on the base build `b8fccfd90d`, one build run twice, JDK 25, a loaded machine; cold were `AnyType`, `CompilerBuiltin` (242 classes), the 16 prelude native wrappers and the program's own jar (64 classes); the one library's fourteen jars were copied, not compiled, so they prove nothing there; the frames probe then compiled the fourteen cold, twice by the base build of `b8fccfd90d`, one run under each hash mode, and outside R-1484's classes no class differed (`perf-probes/frames-probe/REPORT.md`, sections 3.4 and 7); no other program's stamped classes, and no run at more than one thread. After R-1484's fix, by the build of `6445e57a9b`'s code, which `808c6ef236` landed unchanged: `RangeInternals` (271 classes) compiled under the default hashes, `-XX:hashCode=0` and `=3`, `FortressLibrary` (1,575) and `CompilerBuiltin` (241) under the default and `=3`, and 53 jars of `compiler_tests` (1,109 classes) under the default and `=3`, each component alone in its own JVM, gave the same classes in each mode, but for `XXXOverloadedFnValueCaptured`'s, whose order of arrows R-1487's fix made the declarations' order (observed in runs before and after, above). Detail: the desugarer's temporaries and the names without folders, their causes, fixes and comparisons, `compile-ladder/fix-deterministic-compile/NAMES.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md`, "3. Is it correct?"; the template's binders, the place order's folders and the spans, the same SKEPTIC, "4. The three sites read in the code"; the task classes' cause, fix and comparison, `compile-ladder/fix-deterministic-compile/TASKS.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md`, "3. Is it correct?"; R-1484's cause, fix and the comparisons before and after, `compile-ladder/fix-deterministic-compile/REPORT.md`, "6. Before and after (step 3)", and `compile-ladder/fix-deterministic-compile/SKEPTIC.md`, "3. Correctness"; R-1487 and R-1488, the same REPORT, "5. Findings beside the fix"; the checker's exception's cause, fix and comparisons, `compile-ladder/fix-deterministic-compile/CHECKER.md`, "5. Before and after", and `compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md`, "4. Correctness"; `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; the closure-table order and its tie, `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings"; the trial of the cold compiles, the native wrappers and the stamped classes together, `reviews/compiler-architecture-review-2026-12-14.md`, "3.3 The result"; the states of the caches, `reviews/disk-caches-2026-12-22/REPORT.md`, "3.1 The class files".

History blocks of the range:

- Written by the record worker of the architecture debt review: 2026-12-22 07:59Z · rewritten · from `explorations/reviews/architecture-debt-2026-12-22/phases.md`, "7. The standing report items" · by the record worker of the architecture debt review: the reason of "cold" corrected: the entry of the library component that declares the coercion decides, not the prelude's apis, whose entries were removed without effect (cites [S28])
- Written by the disk-cache probe: 2026-12-22 09:32Z · rewritten · from `explorations/reviews/disk-caches-2026-12-22/REPORT.md`, "3.1 The class files" · commit `0ded4ecc7` · by the disk-cache probe: the caches' states counted over 404 programs; the frames as a second cause; 'running alike' limited by R-1611 (cites [S29])
- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in CodeGen.java, VarCodeGen.java

Report sections that the entry cites: [S36] `compile-ladder/fix-deterministic-compile/NAMES.md`, "3. Before and after"; [S37] `compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md`, "3. Is it correct?"; [S38] `compile-ladder/fix-deterministic-compile/TASKS.md`, "3. Before and after"; [S39] `compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md`, "3. Is it correct?"; [S40] `compile-ladder/fix-deterministic-compile/REPORT.md`, "6. Before and after (step 3)"; [S41] `compile-ladder/fix-deterministic-compile/SKEPTIC.md`, "3. Correctness"; [S42] `compile-ladder/fix-deterministic-compile/CHECKER.md`, "5. Before and after"; [S43] `compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md`, "4. Correctness"; [S44] `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; [S45] `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; [S46] `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings"; [S47] `reviews/compiler-architecture-review-2026-12-14.md`, "3.3 The result"; [S29] `reviews/disk-caches-2026-12-22/REPORT.md`, "3.1 The class files".

## F-356, changed

- Size: at the base 1679 characters; at the landing 1679 characters; now 1679 characters, over 600.
- Section now: "Execution model".

At the base:

- F-356 **In the fork/join shape that the library and the compiled runtime gave parallel work at the measurement, the range split at 16 elements and the matrix product to single elements, a Java model of microGPT's step with unboxed arrays ran 19 to 80 times slower than plain loops.** With the matrix product stopped at blocks of 16, it runs 1.4 to 4.8 times slower. The library's matrix product stops at blocks of at most the grain knob, 16 where unset, in each dimension (`Library/FortressLibrary.fss:3323`, `:3351`; F-506, the grain knob), and its range at that knob (F-350, the forks), so of the model's cases the one stopped at blocks of 16 is the nearest to the library's shape, by reading. The model is the baseline of F-355 with its vocabulary on a `ForkJoinPool` and plain loops at the leaves, so its times are a floor for compiled Fortress with this structure. At the measurement's grains a step takes 19 to 32 times the plain step on one thread, 55 times on two and 80 on four. Threads gain only from a product of about 128 by 128 with blocks of 64, and a dot product only from about 260,000 elements with a grain of 1,024; the model's products are 16 by 16 to 64 by 16. So at microGPT's sizes the measured shape costs time at any thread count, and the matrix product's split to single elements is the largest part of that cost. The compiled step agrees in direction (F-489, the compiled step's split). Measured once on a shared machine of 4 CPUs; every configuration passes the checks. Commands: `java-baseline/run.sh steps`, `kernels` and `scale`. Detail: `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

Now:

- F-356 **In the fork/join shape that the library and the compiled runtime gave parallel work at the measurement, the range split at 16 elements and the matrix product to single elements, a Java model of microGPT's step with unboxed arrays ran 19 to 80 times slower than plain loops.** With the matrix product stopped at blocks of 16, it runs 1.4 to 4.8 times slower. The library's matrix product stops at blocks of at most the grain knob, 16 where unset, in each dimension (`Library/FortressLibrary.fss:3383`, `:3411`; F-506, the grain knob), and its range at that knob (F-350, the forks), so of the model's cases the one stopped at blocks of 16 is the nearest to the library's shape, by reading. The model is the baseline of F-355 with its vocabulary on a `ForkJoinPool` and plain loops at the leaves, so its times are a floor for compiled Fortress with this structure. At the measurement's grains a step takes 19 to 32 times the plain step on one thread, 55 times on two and 80 on four. Threads gain only from a product of about 128 by 128 with blocks of 64, and a dot product only from about 260,000 elements with a grain of 1,024; the model's products are 16 by 16 to 64 by 16. So at microGPT's sizes the measured shape costs time at any thread count, and the matrix product's split to single elements is the largest part of that cost. The compiled step agrees in direction (F-489, the compiled step's split). Measured once on a shared machine of 4 CPUs; every configuration passes the checks. Commands: `java-baseline/run.sh steps`, `kernels` and `scale`. Detail: `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in FortressLibrary.fss

Report sections that the entry cites: [S48] `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

## F-373, changed

- Size: at the base 2602 characters; at the landing 2602 characters; now 2602 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-373 **The compiled path runs `label` and `exit`: an exit is a thrown `LabelExit` that names one evaluation of its label block, and reaches it from a loop's body and from another task.** `CodeGen.forLabel` makes a new target for each evaluation of the block and takes, in a handler, the exits that name it; `CodeGen.forExit` throws `LabelExit.of(value, target)` (`runtimeSystem/LabelExit.java`). A function expression or a task whose body exits captures the target as it captures any immutable variable. A group of forked arms joins the arms that it forked before the exit passes it: at four threads every forked iteration of a parallel `for` runs to its end or to its own exit, and the label's value is the exit of the first arm in the arms' order; at one thread the iterations after the exit do not run. An exit out of an `atomic` block commits the block's transaction (F-401). So the one library's `Indexed.indexOf` compiles unchanged (copied into the test as `Holder.indexOf`). The specification's reading of an exit, which completes abruptly with its value and runs only the `finally` clauses on its way (`Specification/basic/expressions/label.tex:39-78`), settles three cases, each built on both paths: an exit leaves the evaluation of its label block in which it was made; an exit after its label block has completed throws the libraries' `LabelException` (`Library/FortressLibrary.fss:2156`), which a `catch` may take; and no `catch` clause takes an exit. Walk's exits, with their tests: F-470. Compiled, each evaluation of a label block records that it has completed, normally, by its exit or by a throw, and an exit from a completed evaluation throws `LabelException` as an `FException` (`LabelExit.of`; for the prelude, `compiler/runtimeValues/LibraryNames.java`'s `exceptionClass` names `CompilerLibrary`'s); as an exception, it discards an enclosing `atomic` block's writes (F-401, the late exit). A `finally` clause on the exit's way runs (F-468, the `finally` clause on every way out). Limit: a label block as a call's later argument fails verification (R-322). A label block whose value joins a numeral with a number compiles and runs, the numeral at the label's expected type (P-50; `compiler_tests/LabelNumeralValueCompiled`). Tests: `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without `forLabel` and `forExit`, and `ExitAfterLabelCompletedCompiled`. Detail: `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why" and "Points to report reached"; the late exit, `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why".

Now:

- F-373 **The compiled path runs `label` and `exit`: an exit is a thrown `LabelExit` that names one evaluation of its label block, and reaches it from a loop's body and from another task.** `CodeGen.forLabel` makes a new target for each evaluation of the block and takes, in a handler, the exits that name it; `CodeGen.forExit` throws `LabelExit.of(value, target)` (`runtimeSystem/LabelExit.java`). A function expression or a task whose body exits captures the target as it captures any immutable variable. A group of forked arms joins the arms that it forked before the exit passes it: at four threads every forked iteration of a parallel `for` runs to its end or to its own exit, and the label's value is the exit of the first arm in the arms' order; at one thread the iterations after the exit do not run. An exit out of an `atomic` block commits the block's transaction (F-401). So the one library's `Indexed.indexOf` compiles unchanged (copied into the test as `Holder.indexOf`). The specification's reading of an exit, which completes abruptly with its value and runs only the `finally` clauses on its way (`Specification/basic/expressions/label.tex:39-78`), settles three cases, each built on both paths: an exit leaves the evaluation of its label block in which it was made; an exit after its label block has completed throws the libraries' `LabelException` (`Library/FortressLibrary.fss:2208`), which a `catch` may take; and no `catch` clause takes an exit. Walk's exits, with their tests: F-470. Compiled, each evaluation of a label block records that it has completed, normally, by its exit or by a throw, and an exit from a completed evaluation throws `LabelException` as an `FException` (`LabelExit.of`; for the prelude, `compiler/runtimeValues/LibraryNames.java`'s `exceptionClass` names `CompilerLibrary`'s); as an exception, it discards an enclosing `atomic` block's writes (F-401, the late exit). A `finally` clause on the exit's way runs (F-468, the `finally` clause on every way out). Limit: a label block as a call's later argument fails verification (R-322). A label block whose value joins a numeral with a number compiles and runs, the numeral at the label's expected type (P-50; `compiler_tests/LabelNumeralValueCompiled`). Tests: `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without `forLabel` and `forExit`, and `ExitAfterLabelCompletedCompiled`. Detail: `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why" and "Points to report reached"; the late exit, `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in FortressLibrary.fss

Report sections that the entry cites: [S49] `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why"; [S50] `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why".

## F-408, changed

- Size: at the base 6972 characters; at the landing 6972 characters; now 6972 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-408 **The compiled checker decides a call by the declared signatures of its declarations, coerced or not, and refuses a call that no rule decides, 'Ambiguous call', among a unit's own declarations as among imported ones.** Of a tie's candidates, a declaration met twice counts once. The order of decision: the candidate that the declared signatures put above every other on its declared arrow decides; else, among functions and functional methods, P-60's tie, several most specific declarations under a closed trait, with `self` in the signatures as F-225 gives, or a tie among duplicates, which the overloading check reports, or a tie among arrows without a declaration; each of these three keeps its first candidate by place as the call's head, which the code generator calls, or, where the visible declarations below it span components, dispatches over them (F-444, a compiled call's dispatch across components); else a tie that an override decides, where the declaration that another of the tie overrides gives way (the modifier `override`, a declaring type below, `self` at one position); else 'Ambiguous call'. Dotted candidates, those whose index entry is a `Method`, take none of these three ties: where `decide` leaves several, an `override` decides the call, else it is refused, 'Ambiguous method invocation', 'Ambiguous setter assignment' or 'Ambiguous getter read', on both libraries (`tieType`'s `!top.exists(dotted)`, `scala_src/typechecker/impls/Functionals.scala:1223`; `decideByOverride`, `:1308`). This is exact because the overloading check admits no dotted set by coverage (`scala_src/typechecker/OverloadingChecker.scala`, `coverageRule`'s caller), and the specification's covering case is the Meet Rules' for functions and for functional methods alone (`Specification/advanced/overloading.tex:310-322`, `:505-510`): a change that lets the overloading check accept a dotted set by coverage must let `tieType` admit a covered dotted tie, with the receivers in the coverage test. A tie of dotted candidates of which one needs a numeral's conversion goes first to the numeral's rule (`numeralTie`): `x.s(5)` through `X extends { A, B }` for `s(d: ZZ32)` in `A` and `s(a: RR64)` in `B` runs `A`'s on both paths. The rule names no library code. P-60's tie is typed by the intersection of its return types where the tied declarations, and every declaration more specific than one of them that the call may run, have no static parameters, and no two of the tied declarations' parameter types exclude each other; a tie at excluding parameter types is 'Ambiguous call'. The type that the checker judges against the call's context, where it tries the call with that context, is the decided declaration's. A tie among the unit's own declarations is 'Ambiguous call' where the overloading check refuses nothing; where the check refuses the set, its refusal is reported in place of the call's error, in either order of the declarations. A coerced declaration ranks below one that needs no coercion. A tie among coerced declarations at a call is refused, 'Ambiguous coercion', outside three narrow cases (`compile-ladder/rung-inference-checker/REPORT.md` section 3.2). Of a value's coercions into one type, the most specific is named, or the first by place of a tie that the type's other coercions cover, else 'Ambiguous coercion in coercion to K'. The code generator's call of the chosen declaration on `self` is F-377's (the casts of `self`). Limits: the override clause does not read `Specification/basic/traits.tex`'s condition, "Method Declarations", that the overridden parameter type be strictly narrower, though no accepted program differs; against the one library a natural numeral's floor and ceiling brackets, `truncate` and `even`, which take the numeral at a generic trait's `self`, are refused (R-579); beside another error of the type check, a tie among the unit's own declarations is reported as ambiguous, whatever the overloading check would say of its set, a defect: the set's refusal is due in place of the call's error (R-1286); where P-60's clause types the tie of a set that the overloading check refuses by an intersection with no value, as `String & ZZ32`, a later call of a library declaration on it, as `println(f(B, 17))`, is 'Ambiguous call', and that error stops the checker before the overloading check reports the set, a defect of the same kind (R-1292, `compiler_tests/XXXOverrideReturnTypeTieNoValueCall`); a functional method's call through a type parameter of two unrelated bounds whose declarations differ in parameter type is accepted (R-1582); the static choice at a functional method's override names the overridden declaration (R-1583). How it works: the candidates are in the order of their declarations' places, file then line then column, so a tie kept by place, and a coercion chosen in a covered tie, are the same at every run and follow no identity hash of the JVM; `compiler/StaticChecker.java` holds a call's error among the unit's own declarations until the overloading check has run (F-42, the early returns). That order decides which body a compiled call runs across components only where the dispatch keeps the checker's set (F-444's limits): `compiler_tests/CrossComponentCoveredTie` and `CrossComponentCoveredTieSwapped` run one body in both orders of the apis' file names. It builds P-45, the choice by declared parameter types, P-60's tie, and P-181, a static error where no rule decides a call. Tests: `compiler_tests/GenericTiesDeclaredCompiled`, `ComprisesSelfListedTypeCompiled`, `ComprisesFunctionalMethodNarrowedReturn`, `CoverageReturnGenericFamily`, `OverloadGenericObjectTwoParams`, `XXXGenericTieInUnitAmbiguous`, `XXXTieErrorOrderA`, `XXXTieErrorOrderB`, `XXXTieNoValueAmbiguous`, `XXXOverrideOverStaticParameterCompiled`, `XXXGenericMethodBoundsInheritedNoMeetCompiled`, `XXXGenericMethodBoundsInheritedNoMeetCompiledB`; the coercions, `XXXInferAmbiguousCoercion`, `XXXCoercionTieAmbiguous`, `one_library_tests/CoercionTieCovered`; the dotted tie, `compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.test`, eight refusals. Evidence of the dotted tie: R-1535's audit's runs on `09528d13be`, whose code and tests are `47ec9dd496`'s, and the rung's suites and stages on `850ad7ce2a`. Detail: `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why"; `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why"; the tie at excluding types and the override clause, `compile-ladder/rung-checker-ties-imports/SKEPTIC.md`, "The fixes" and "What I checked"; the held error, `compile-ladder/climb-batch-38/REPAIR-review.md`, "What changed and why"; the refusal hidden by a tie with no value, `reviews/batch-38-review.md`, "Part 1. Conformance"; the dotted tie, `compile-ladder/plan-42/probes/r1535-audit/REPORT.md`, sections 3 and 4, and `compile-ladder/rung-checker-dotted-tie-refused/REPORT.md`, section 5, with the numeral's limit in its `SKEPTIC.md`, section 6.

Now:

- F-408 **The compiled checker decides a call by the declared signatures of its declarations, coerced or not, and refuses a call that no rule decides, 'Ambiguous call', among a unit's own declarations as among imported ones.** Of a tie's candidates, a declaration met twice counts once. The order of decision: the candidate that the declared signatures put above every other on its declared arrow decides; else, among functions and functional methods, P-60's tie, several most specific declarations under a closed trait, with `self` in the signatures as F-225 gives, or a tie among duplicates, which the overloading check reports, or a tie among arrows without a declaration; each of these three keeps its first candidate by place as the call's head, which the code generator calls, or, where the visible declarations below it span components, dispatches over them (F-444, a compiled call's dispatch across components); else a tie that an override decides, where the declaration that another of the tie overrides gives way (the modifier `override`, a declaring type below, `self` at one position); else 'Ambiguous call'. Dotted candidates, those whose index entry is a `Method`, take none of these three ties: where `decide` leaves several, an `override` decides the call, else it is refused, 'Ambiguous method invocation', 'Ambiguous setter assignment' or 'Ambiguous getter read', on both libraries (`tieType`'s `!top.exists(dotted)`, `scala_src/typechecker/impls/Functionals.scala:1246`; `decideByOverride`, `:1331`). This is exact because the overloading check admits no dotted set by coverage (`scala_src/typechecker/OverloadingChecker.scala`, `coverageRule`'s caller), and the specification's covering case is the Meet Rules' for functions and for functional methods alone (`Specification/advanced/overloading.tex:310-322`, `:505-510`): a change that lets the overloading check accept a dotted set by coverage must let `tieType` admit a covered dotted tie, with the receivers in the coverage test. A tie of dotted candidates of which one needs a numeral's conversion goes first to the numeral's rule (`numeralTie`): `x.s(5)` through `X extends { A, B }` for `s(d: ZZ32)` in `A` and `s(a: RR64)` in `B` runs `A`'s on both paths. The rule names no library code. P-60's tie is typed by the intersection of its return types where the tied declarations, and every declaration more specific than one of them that the call may run, have no static parameters, and no two of the tied declarations' parameter types exclude each other; a tie at excluding parameter types is 'Ambiguous call'. The type that the checker judges against the call's context, where it tries the call with that context, is the decided declaration's. A tie among the unit's own declarations is 'Ambiguous call' where the overloading check refuses nothing; where the check refuses the set, its refusal is reported in place of the call's error, in either order of the declarations. A coerced declaration ranks below one that needs no coercion. A tie among coerced declarations at a call is refused, 'Ambiguous coercion', outside three narrow cases (`compile-ladder/rung-inference-checker/REPORT.md` section 3.2). Of a value's coercions into one type, the most specific is named, or the first by place of a tie that the type's other coercions cover, else 'Ambiguous coercion in coercion to K'. The code generator's call of the chosen declaration on `self` is F-377's (the casts of `self`). Limits: the override clause does not read `Specification/basic/traits.tex`'s condition, "Method Declarations", that the overridden parameter type be strictly narrower, though no accepted program differs; against the one library a natural numeral's floor and ceiling brackets, `truncate` and `even`, which take the numeral at a generic trait's `self`, are refused (R-579); beside another error of the type check, a tie among the unit's own declarations is reported as ambiguous, whatever the overloading check would say of its set, a defect: the set's refusal is due in place of the call's error (R-1286); where P-60's clause types the tie of a set that the overloading check refuses by an intersection with no value, as `String & ZZ32`, a later call of a library declaration on it, as `println(f(B, 17))`, is 'Ambiguous call', and that error stops the checker before the overloading check reports the set, a defect of the same kind (R-1292, `compiler_tests/XXXOverrideReturnTypeTieNoValueCall`); a functional method's call through a type parameter of two unrelated bounds whose declarations differ in parameter type is accepted (R-1582); the static choice at a functional method's override names the overridden declaration (R-1583). How it works: the candidates are in the order of their declarations' places, file then line then column, so a tie kept by place, and a coercion chosen in a covered tie, are the same at every run and follow no identity hash of the JVM; `compiler/StaticChecker.java` holds a call's error among the unit's own declarations until the overloading check has run (F-42, the early returns). That order decides which body a compiled call runs across components only where the dispatch keeps the checker's set (F-444's limits): `compiler_tests/CrossComponentCoveredTie` and `CrossComponentCoveredTieSwapped` run one body in both orders of the apis' file names. It builds P-45, the choice by declared parameter types, P-60's tie, and P-181, a static error where no rule decides a call. Tests: `compiler_tests/GenericTiesDeclaredCompiled`, `ComprisesSelfListedTypeCompiled`, `ComprisesFunctionalMethodNarrowedReturn`, `CoverageReturnGenericFamily`, `OverloadGenericObjectTwoParams`, `XXXGenericTieInUnitAmbiguous`, `XXXTieErrorOrderA`, `XXXTieErrorOrderB`, `XXXTieNoValueAmbiguous`, `XXXOverrideOverStaticParameterCompiled`, `XXXGenericMethodBoundsInheritedNoMeetCompiled`, `XXXGenericMethodBoundsInheritedNoMeetCompiledB`; the coercions, `XXXInferAmbiguousCoercion`, `XXXCoercionTieAmbiguous`, `one_library_tests/CoercionTieCovered`; the dotted tie, `compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.test`, eight refusals. Evidence of the dotted tie: R-1535's audit's runs on `09528d13be`, whose code and tests are `47ec9dd496`'s, and the rung's suites and stages on `850ad7ce2a`. Detail: `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why"; `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why"; the tie at excluding types and the override clause, `compile-ladder/rung-checker-ties-imports/SKEPTIC.md`, "The fixes" and "What I checked"; the held error, `compile-ladder/climb-batch-38/REPAIR-review.md`, "What changed and why"; the refusal hidden by a tie with no value, `reviews/batch-38-review.md`, "Part 1. Conformance"; the dotted tie, `compile-ladder/plan-42/probes/r1535-audit/REPORT.md`, sections 3 and 4, and `compile-ladder/rung-checker-dotted-tie-refused/REPORT.md`, section 5, with the numeral's limit in its `SKEPTIC.md`, section 6.

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in Functionals.scala

Report sections that the entry cites: [S51] `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why"; [S52] `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why"; [S53] `compile-ladder/rung-checker-ties-imports/SKEPTIC.md`, "The fixes"; [S54] `compile-ladder/climb-batch-38/REPAIR-review.md`, "What changed and why"; [S55] `reviews/batch-38-review.md`, "Part 1. Conformance".

## F-433, changed

- Size: at the base 3865 characters; at the landing 3865 characters; now 3865 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-433 **A call that writes static arguments reaches only the declarations of its name whose static parameters take those arguments, by their number and kinds, and under walk also by their bounds, at a dotted call and, at a top-level call, between two instances of equal domain.** So a plain declaration of the name is no candidate for it. The compiled checker types such a call so, of a function and of a dotted method (`scala_src/typechecker/impls/Functionals.scala`, its filter of the overloadings at written static arguments), and walk runs a top-level and a dotted call so (`interpreter/evaluator/values/OverloadedFunction.java`, its factory of instances; `DottedMethodApplication.genericOverloadsAt`; `tests/DottedStaticArgsPlainBesideGenericWalk.fss`): beside `f(x: ZZ32): String` and `f[\T\](x: T)`, `f[\ZZ32\](n)` is typed, and under walk run, at the generic instance. Under walk a dotted call leaves out each generic method whose bounds the written arguments break, runs, of two instances equal in domain, the one whose declaration lies strictly inside the other's, and refuses a single generic method whose bound they break, 'a bound is not met' (`DottedMethodApplication.boundsHold`; `tests/GenericMethodWrittenBoundsWalk`, `GenericMethodWrittenBoundBrokenWalk`). The overloading chapter assumes that the static arguments that a call writes have been substituted for the static parameters of the declarations that they instantiate (`Specification/basic/overloading.tex:149-151`), so a declaration without static parameters has no parameter for them to fill. Departures: the compiled run time runs the plain declaration, at a top-level and at a dotted call, where its checker typed the generic instance (R-1257; `compiler_tests/XXXStaticArgsPlainBesideGenericCompiled`, `XXXDottedStaticArgsPlainBesideGenericCompiled`); walk runs the plain functional method at a call of a functional method that writes static arguments (R-1290); walk's dotted call does not read a method's own trait constraint there, only its size conditions (R-1313); and a walk top-level call that writes a static argument reads the declarations' bounds only between instances of equal domain, choosing the instance whose bounds they meet, else the one declared inside the other (`OverloadedFunction.Factory.make`, `boundsHold`, `declaredStrictlyInside`; `tests/GenericWrittenBoundsTopLevelWalk.fss`), and runs a lone declaration's instance outside its bound, as `g[\Boolean\](true)` for `g[\T extends String\](x: T)` (R-1467; the compiled checker refuses it, F-70, the bound check of written static arguments); the library relies on that at a tuple type (`Library/Set.fss:86`, `:110`), and the compiled checker refuses `Set.fss:86`'s `quicksort[\T\](a)` (R-1466): `tests/ReflectTest.fss:175` writes `(String,Type)` for `BIG {}`'s `T extends StandardTotalOrder[\T\]`, a bound that no tuple type meets (`Specification/basic/types-vals-vars.tex:327-340`). Limits: run with one plain and one generic declaration at a type argument only; not with a `nat` argument, with generic declarations of several kinds beside a plain one, or under `FORTRESS_LIBRARY=one`. Evidence, observed in runs at `0920e46a3b`: compiled, `s: String = f[\ZZ32\](n)` beside `f[\T\](x: T): Any` is refused, 'Right-hand side has type Any', as is the same binding of `Ob.m[\ZZ32\](n)`; walk prints 'generic' at the top-level call; compiled, both forms print 'plain'; the specification read; walk's bounds observed in its tests. Detail: `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)" and "4. The programs and their output"; walk's bounds, `compile-ladder/rung-walk-overloading-names/REPORT.md`, "4. R-1358's trace"; at a top-level call, `compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row", and its `SKEPTIC.md`, "Findings and fixes".

Now:

- F-433 **A call that writes static arguments reaches only the declarations of its name whose static parameters take those arguments, by their number and kinds, and under walk also by their bounds, at a dotted call and, at a top-level call, between two instances of equal domain.** So a plain declaration of the name is no candidate for it. The compiled checker types such a call so, of a function and of a dotted method (`scala_src/typechecker/impls/Functionals.scala`, its filter of the overloadings at written static arguments), and walk runs a top-level and a dotted call so (`interpreter/evaluator/values/OverloadedFunction.java`, its factory of instances; `DottedMethodApplication.genericOverloadsAt`; `tests/DottedStaticArgsPlainBesideGenericWalk.fss`): beside `f(x: ZZ32): String` and `f[\T\](x: T)`, `f[\ZZ32\](n)` is typed, and under walk run, at the generic instance. Under walk a dotted call leaves out each generic method whose bounds the written arguments break, runs, of two instances equal in domain, the one whose declaration lies strictly inside the other's, and refuses a single generic method whose bound they break, 'a bound is not met' (`DottedMethodApplication.boundsHold`; `tests/GenericMethodWrittenBoundsWalk`, `GenericMethodWrittenBoundBrokenWalk`). The overloading chapter assumes that the static arguments that a call writes have been substituted for the static parameters of the declarations that they instantiate (`Specification/basic/overloading.tex:157-159`), so a declaration without static parameters has no parameter for them to fill. Departures: the compiled run time runs the plain declaration, at a top-level and at a dotted call, where its checker typed the generic instance (R-1257; `compiler_tests/XXXStaticArgsPlainBesideGenericCompiled`, `XXXDottedStaticArgsPlainBesideGenericCompiled`); walk runs the plain functional method at a call of a functional method that writes static arguments (R-1290); walk's dotted call does not read a method's own trait constraint there, only its size conditions (R-1313); and a walk top-level call that writes a static argument reads the declarations' bounds only between instances of equal domain, choosing the instance whose bounds they meet, else the one declared inside the other (`OverloadedFunction.Factory.make`, `boundsHold`, `declaredStrictlyInside`; `tests/GenericWrittenBoundsTopLevelWalk.fss`), and runs a lone declaration's instance outside its bound, as `g[\Boolean\](true)` for `g[\T extends String\](x: T)` (R-1467; the compiled checker refuses it, F-70, the bound check of written static arguments); the library relies on that at a tuple type (`Library/Set.fss:86`, `:110`), and the compiled checker refuses `Set.fss:86`'s `quicksort[\T\](a)` (R-1466): `tests/ReflectTest.fss:175` writes `(String,Type)` for `BIG {}`'s `T extends StandardTotalOrder[\T\]`, a bound that no tuple type meets (`Specification/basic/types-vals-vars.tex:327-340`). Limits: run with one plain and one generic declaration at a type argument only; not with a `nat` argument, with generic declarations of several kinds beside a plain one, or under `FORTRESS_LIBRARY=one`. Evidence, observed in runs at `0920e46a3b`: compiled, `s: String = f[\ZZ32\](n)` beside `f[\T\](x: T): Any` is refused, 'Right-hand side has type Any', as is the same binding of `Ob.m[\ZZ32\](n)`; walk prints 'generic' at the top-level call; compiled, both forms print 'plain'; the specification read; walk's bounds observed in its tests. Detail: `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)" and "4. The programs and their output"; walk's bounds, `compile-ladder/rung-walk-overloading-names/REPORT.md`, "4. R-1358's trace"; at a top-level call, `compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row", and its `SKEPTIC.md`, "Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in overloading.tex

Report sections that the entry cites: [S56] `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)"; [S57] `compile-ladder/rung-walk-overloading-names/REPORT.md`, "4. R-1358's trace"; [S58] `compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row"; [S59] `SKEPTIC.md`, "Findings and fixes".

## F-435, changed

- Size: at the base 5738 characters; at the landing 6777 characters; now 6777 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-435 **Walk's load check reads the dotted methods of an object, of a trait without static parameters and, over every instance, of a generic object with their receivers, and two of them, both generic or both without static parameters, on their declared domains by the No Duplicates, Return Type and Meet Rules.** Walk, `Constructor` (`interpreter/evaluator/values/Constructor.java:400`, `Overload.MethodOverload.of`) builds each name's check set of `Overload.MethodOverload`s, the receiver first among the parameter types, as the Meet Rule for Dotted Methods reads a dotted method (`Specification/advanced/overloading.tex:417-430`); `OverloadedFunction.methodPairValid` with `genericMeetCovered`, `methodMeetCovered` and `methodOverlapCovered` reads a pair that the position-by-position check does not accept: one inside the other by the No Duplicates and Return Type Rules, neither inside valid where a method whose receiver is below both holds their overlap, else 'fails the Meet Rule'. At a trait without static parameters, each name that it declares a dotted method of and inherits one of is checked as an object's is (`Constructor.checkTraitDottedMethods`, from `BuildEnvironments.forTraitDecl3`), its own methods first typed from the abstract declarations that they implement (`Constructor.typedFromImplemented`), as an object's are, so a method that leaves out a parameter type that it takes from one is not compared at `Any`. On the stand-in that holds for every instance of a generic object (`interpreter/evaluator/BuildEnvironments.java`, `checkGenericDottedMethods`; `Constructor.checkGenericObjectDottedMethods`; `OverloadedFunction.refuseOverInstances`), each pair of its own dotted methods of one name, without static parameters of their own, that mentions a static parameter, and whose parameter types exclude each other at no position for every instance, is read with its receiver by the rules for dotted methods, two of different lengths as a call reads them (`acrossLengths`), and refused with the rule's words. Each method is made alone at the stand-in's symbolic static arguments, without the team's parameter-by-parameter check that building the stand-in's members runs; a name one of whose methods walk cannot make or read there, as a `builtinPrimitive` binding whose self no Java type carries, is not read, and each instance made is checked as before. Two instances of one generic type at a position, as `Box[\T\]` and `Box[\ZZ32\]`, are read as meeting where their static arguments may be equal (`overlapCoveredBy`, `instancesMayCoincide`). The stand-in's check does not type a method from the declarations that it implements, so there a left-out parameter type is read at `Any`: read in the code only, and no run shows it. Walk's inference reads a generic functional method that an object holds with a parameter list without `self` (`GenericMethod.getParams`), and the load check reads a pair of such methods with that list too: for an extending object, the load check reads a nested pair of a generic trait's generic functional methods on their declared domains (walk's choice among them at a call: F-26). An object's generic method that widens an inherited generic method's bound without `override` is refused at load. Limits: a generic dotted method beside a plain one is read position by position, receiver included (R-1289); two of one key (F-405: the name and, for each static parameter, its kind and bounds) and one domain load as one declaration, the second dropped as a redeclaration (R-1268); the rest of a generic object is read at the first instance that a run makes; a generic trait in no object not at all (R-1269); two of one key whose overlap a third covers are refused (R-1270); two inherited declarations of one signature never meet (R-735); two dotted methods of different lengths are read only over a generic object's instances, on its stand-in (R-1577), since read at each object and instance made they refuse the library's `Map` (R-1578); and a trait compares only the names it both declares and inherits, so a name only inherited is compared in an object that extends it (R-1579). Tests: `tests/DottedMethodMeetOwnWiderWalk.fss`, `tests/DottedMethodMeetTraitOwnWiderWalk.fss`, `tests/DottedMethodMeetGenericObjectBoxWalk.fss`, `tests/DottedMethodMeetGenericObjectPairWalk.fss`, `tests/DottedMethodMeetGenericObjectTraitWalk.fss`, `tests/DottedMethodMeetGenericObjectInstancesWalk.fss`, the specification's `SpecData/examples/basic/Trait.Method.e.fss` under `ant testSpecData` (a trait's methods typed from what they implement), `tests/DottedVarargsMethodDispatch.fss`, `tests/GenericMethodObjectWiderBoundNoMeetWalk.fss`, `tests/GenericMethodBoundsInheritedNoMeetWalk.fss`, `tests/GenericMethodBoundsMeetWalk.fss`, `tests/GenericTraitFunctionalMethodsNestedWalk.fss`. Detail: `compile-ladder/rung-walk-load-check-overloads/REPORT.md`, "1. What changed and why" and "2. The tests, failing and passing"; the varargs count with `self`, `compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md`, "Fixes, corrections and rows"; the generic dotted methods, `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why", and its `SKEPTIC.md`, "Defects my programs measured"; the trait and the generic object's stand-in, `compile-ladder/rung-walk-load-check-second/REPORT.md`, "1. What changed and why", where the judge's ruling replaces the sentence on a stand-in whose members walk cannot build (`compile-ladder/rung-walk-load-check-second/JUDGE.md`), and the stand-in's methods made alone and the instances that may coincide, its `SKEPTIC.md`, "The fixes"; the trait's methods typed from what they implement, `compile-ladder/climb-batch-42c/REPAIR-gate.md`, "For FACTS".

Now:

- F-435 **Walk's load check reads the dotted methods of an object, of a trait without static parameters and, over every instance, of a generic object with their receivers, and two of them, both generic or both without static parameters, on their declared domains by the No Duplicates, Return Type and Meet Rules, one parameter beside several among them.** Walk, `Constructor` (`interpreter/evaluator/values/Constructor.java:400`, `Overload.MethodOverload.of`) builds each name's check set of `Overload.MethodOverload`s, the receiver first among the parameter types, as the Meet Rule for Dotted Methods reads a dotted method (`Specification/advanced/overloading.tex:417-430`); `OverloadedFunction.methodPairValid` with `genericMeetCovered`, `methodMeetCovered` and `methodOverlapCovered` reads a pair that the position-by-position check does not accept: one inside the other by the No Duplicates and Return Type Rules, neither inside valid where a method whose receiver is below both holds their overlap, else 'fails the Meet Rule'. Two without static parameters, one of one parameter and one of more, are read as a call reads them, the several as one tuple (`acrossLengths`), at every object and instance made: `m(x: Any): String` beside `m(a: ZZ32, b: ZZ32): ZZ32` in an object is refused, 'fails the Return Type Rule', and an own `m(x: Any)` beside an inherited `m(a: ZZ32, b: ZZ32)`, 'fails the Meet Rule'. At a trait without static parameters, each name that it declares a dotted method of and inherits one of is checked as an object's is (`Constructor.checkTraitDottedMethods`, from `BuildEnvironments.forTraitDecl3`), its own methods first typed from the abstract declarations that they implement (`Constructor.typedFromImplemented`), as an object's are, so a method that leaves out a parameter type that it takes from one is not compared at `Any`. On the stand-in that holds for every instance of a generic object (`interpreter/evaluator/BuildEnvironments.java`, `checkGenericDottedMethods`; `Constructor.checkGenericObjectDottedMethods`; `OverloadedFunction.refuseOverInstances`), each pair of its own dotted methods of one name, without static parameters of their own, that mentions a static parameter, and whose parameter types exclude each other at no position for every instance, is read with its receiver by the rules for dotted methods, two of different lengths as a call reads them (`acrossLengths`), and refused with the rule's words. Each method is made alone at the stand-in's symbolic static arguments, without the team's parameter-by-parameter check that building the stand-in's members runs; a name one of whose methods walk cannot make or read there, as a `builtinPrimitive` binding whose self no Java type carries, is not read, and each instance made is checked as before. Two instances of one generic type at a position, as `Box[\T\]` and `Box[\ZZ32\]`, are read as meeting where their static arguments may be equal (`overlapCoveredBy`, `instancesMayCoincide`). The stand-in's check types its own methods from the abstract declarations that they implement (`typedFromImplemented`), as the trait's check does; where walk cannot read the supertraits there, a left-out parameter type is read at `Any`. Walk's inference reads a generic functional method that an object holds with a parameter list without `self` (`GenericMethod.getParams`), and the load check reads a pair of such methods with that list too: for an extending object, the load check reads a nested pair of a generic trait's generic functional methods on their declared domains (walk's choice among them at a call: F-26). An object's generic method that widens an inherited generic method's bound without `override` is refused at load. Limits: a generic dotted method beside a plain one is read position by position, receiver included (R-1289); two of one key (F-405: the name and, for each static parameter, its kind and bounds) and one domain load as one declaration, the second dropped as a redeclaration (R-1268); the rest of a generic object is read at the first instance that a run makes; a generic trait in no object not at all (R-1269); two of one key whose overlap a third covers are refused (R-1270); two inherited declarations of one signature never meet (R-735); a nullary dotted method beside one of one parameter is not read, since after the desugarer walk cannot tell a field's getter and setter from two methods (R-1647), nor a dotted varargs method of two plain parameters beside one whose lone parameter is `Any` (R-1651), and a varargs method's expansion is no third for the Meet Rule (R-1514); an `override` whose one parameter is `Any` overrides no inherited method of another number of parameters (R-1650); and a trait compares only the names it both declares and inherits, so a name only inherited is compared in an object that extends it (R-1579). Tests: `tests/DottedMethodMeetOwnWiderWalk.fss`, `tests/DottedMethodMeetTraitOwnWiderWalk.fss`, `tests/DottedMethodMeetGenericObjectBoxWalk.fss`, `tests/DottedMethodMeetGenericObjectPairWalk.fss`, `tests/DottedMethodMeetGenericObjectTraitWalk.fss`, `tests/DottedMethodMeetGenericObjectInstancesWalk.fss`, the specification's `SpecData/examples/basic/Trait.Method.e.fss` under `ant testSpecData` (a trait's methods typed from what they implement), `tests/DottedVarargsMethodDispatch.fss`, `tests/GenericMethodObjectWiderBoundNoMeetWalk.fss`, `tests/GenericMethodBoundsInheritedNoMeetWalk.fss`, `tests/GenericMethodBoundsMeetWalk.fss`, `tests/GenericTraitFunctionalMethodsNestedWalk.fss`, `tests/ReturnRuleDottedAnyBesideTwoParamsRefused`, `tests/DottedMethodMeetOwnAnyBesideTwoParamsWalk` (two lengths), `tests/MethodTypesFromImplementedWalk.fss` (the stand-in's methods typed). Detail: `compile-ladder/rung-walk-load-check-overloads/REPORT.md`, "1. What changed and why" and "2. The tests, failing and passing"; the varargs count with `self`, `compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md`, "Fixes, corrections and rows"; the generic dotted methods, `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why", and its `SKEPTIC.md`, "Defects my programs measured"; the trait and the generic object's stand-in, `compile-ladder/rung-walk-load-check-second/REPORT.md`, "1. What changed and why", where the judge's ruling replaces the sentence on a stand-in whose members walk cannot build (`compile-ladder/rung-walk-load-check-second/JUDGE.md`), and the stand-in's methods made alone and the instances that may coincide, its `SKEPTIC.md`, "The fixes"; the trait's methods typed from what they implement, `compile-ladder/climb-batch-42c/REPAIR-gate.md`, "For FACTS"; the two lengths and the stand-in's methods typed, `compile-ladder/rung-walk-map-member-two-lengths/REPORT.md`, section 1.

History blocks of the range:

- Written by the gather: 2026-12-22 16:28Z · rewritten · from `explorations/compile-ladder/rung-walk-map-member-two-lengths/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-walk-map-member-two-lengths/SKEPTIC.md`, "2. My programs, the old code beside the new" · by climb batch 42d gather: climb batch 42d's rung W4, its record's facts: the maps' one member (R-1578 fixed), two dotted methods of different lengths read by the Subtype Rule on both paths (R-1577, R-1567 fixed), the stand-in's own methods typed from what they implement (R-1646 fixed) (cites [S60], [S61])

Report sections that the entry cites: [S62] `compile-ladder/rung-walk-load-check-overloads/REPORT.md`, "1. What changed and why"; [S63] `compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md`, "Fixes, corrections and rows"; [S64] `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why"; [S65] `SKEPTIC.md`, "Defects my programs measured"; [S66] `compile-ladder/rung-walk-load-check-second/REPORT.md`, "1. What changed and why"; [S67] `SKEPTIC.md`, "The fixes"; [S68] `compile-ladder/climb-batch-42c/REPAIR-gate.md`, "For FACTS".

## F-437, changed

- Size: at the base 1670 characters; at the landing 1670 characters; now 1670 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-437 **The front end that both paths share reads a coercion's modifier `widens` and the `where` constraint `T widens or coerces U`.** The compiled checker accepts both. The syntax check gives a coercion `Modifiers.Widens` beside the method modifiers (`ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:301`), and the grammar tries the longer constraint first (`ProjectFortress/src/com/sun/fortress/parser/MayNewlineHeader.rats:162`). The syntax check refuses the constraint in a coercion without the modifier, 'This where clause constraint is allowed only for a coercion declaration with the reserved word widens.' (`SyntaxChecker.java:334-339`), as `Specification/basic/conversions-coercions.tex:278-279` asks. Walk runs a program with the modifier and one with the constraint; it and the checker give the modifier and the constraint no meaning of their own (the checker read in the code: no typechecker file names `WhereCoerces`; no run shows it), as P-74 defers the `widens` declaration, and automatic widening is among the features not yet supported (`Specification/fortress/preamble.tex:77`). The code generator refuses the modifier (R-1255), so a widening coercion is no compiled test's case until it is fixed: assert the front end with a `typecheck` test. Tests: `parser_tests/WideningCoercionModifier`, `parser_tests/WhereWidensOrCoerces`, `parser_tests/XXXWhereWidensOrCoercesWithoutWidens`, `compiler_tests/XXXWideningCoercionCompiled`. Detail: `compile-ladder/rung-library-apis-front-end/REPORT.md`, "1. What changed and why"; the refusal without `widens`, `compile-ladder/rung-library-apis-front-end/SKEPTIC.md`, "5. Findings and fixes".

Now:

- F-437 **The front end that both paths share reads a coercion's modifier `widens` and the `where` constraint `T widens or coerces U`.** The compiled checker accepts both. The syntax check gives a coercion `Modifiers.Widens` beside the method modifiers (`ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:301`), and the grammar tries the longer constraint first (`ProjectFortress/src/com/sun/fortress/parser/MayNewlineHeader.rats:162`). The syntax check refuses the constraint in a coercion without the modifier, 'This where clause constraint is allowed only for a coercion declaration with the reserved word widens.' (`SyntaxChecker.java:334-339`), as `Specification/basic/conversions-coercions.tex:290-291` asks. Walk runs a program with the modifier and one with the constraint; it and the checker give the modifier and the constraint no meaning of their own (the checker read in the code: no typechecker file names `WhereCoerces`; no run shows it), as P-74 defers the `widens` declaration, and automatic widening is among the features not yet supported (`Specification/fortress/preamble.tex:77`). The code generator refuses the modifier (R-1255), so a widening coercion is no compiled test's case until it is fixed: assert the front end with a `typecheck` test. Tests: `parser_tests/WideningCoercionModifier`, `parser_tests/WhereWidensOrCoerces`, `parser_tests/XXXWhereWidensOrCoercesWithoutWidens`, `compiler_tests/XXXWideningCoercionCompiled`. Detail: `compile-ladder/rung-library-apis-front-end/REPORT.md`, "1. What changed and why"; the refusal without `widens`, `compile-ladder/rung-library-apis-front-end/SKEPTIC.md`, "5. Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in conversions-coercions.tex

Report sections that the entry cites: [S69] `compile-ladder/rung-library-apis-front-end/REPORT.md`, "1. What changed and why"; [S70] `compile-ladder/rung-library-apis-front-end/SKEPTIC.md`, "5. Findings and fixes".

## F-442, changed

- Size: at the base 1363 characters; at the landing 1444 characters; now 1444 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-442 **The compiled checker checks each object expression as a provider, as a named object.** Its overloads, the Meet Rule for its functional methods, its `override`s, its redeclared getters' and dotted methods' return types and its setters' parameter types against its getters' return types are checked at the static parameters of the declarations that enclose it, its own receiver read as the object expression's own type (`scala_src/typechecker/OverloadingChecker.scala`, `checkProvider`, `checkSetters` and `objectExpressions`; `STypesUtil.allMethodsOfObjectExpr` over `IndexBuilder.buildObjectExprIndex`). Limits: the code generator stops at 'Can't compile ObjectExpr' (R-375), so no compiled program runs one; it does not check that an object expression defines the abstract methods that it inherits (R-1303). So an object expression in a compiled program or the library is no way around the overloading rules. Tests: `compiler_tests/XXXObjectExpressionOverrideNothing`, `XXXFunctionalMethodMeetObjectExpression`, `XXXObjectExpressionGetterReturnType`, `XXXObjectExpressionDottedReturnType`, `XXXObjectExpressionSetterGetterType`. Detail: `compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why"; the setters' check, the skeptic's fix `168a1c58e`, `compile-ladder/rung-checker-overriding-export/SKEPTIC.md`, "Findings and fixes".

Now:

- F-442 **The compiled checker checks each object expression as a provider, as a named object.** Its overloads, the Meet Rule for its functional methods, its `override`s, its redeclared getters' and dotted methods' return types and its setters' parameter types against its getters' return types are checked at the static parameters of the declarations that enclose it, its own receiver read as the object expression's own type (`scala_src/typechecker/OverloadingChecker.scala`, `checkProvider`, `checkSetters` and `objectExpressions`; `STypesUtil.allMethodsOfObjectExpr` over `IndexBuilder.buildObjectExprIndex`). Limits: the code generator stops at 'Can't compile ObjectExpr' (R-375), so no compiled program runs one; it does not check that an object expression defines the abstract methods that it inherits (R-1303). So an object expression in a compiled program or the library is no way around the overloading rules. Tests: `compiler_tests/XXXObjectExpressionOverrideNothing`, `XXXFunctionalMethodMeetObjectExpression`, `XXXObjectExpressionGetterReturnType`, `XXXObjectExpressionDottedReturnType`, `XXXSetterTypeNotGetterType` (an object expression's, a named object's, a constructor parameter's and a trait's field). Detail: `compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why"; the setters' check, the skeptic's fix `168a1c58e`, `compile-ladder/rung-checker-overriding-export/SKEPTIC.md`, "Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-12-22 16:26Z · rewritten · from `explorations/compile-ladder/rung-names-one-body-accessors/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-names-one-body-accessors/SKEPTIC.md`, "Findings and fixes" · by climb batch 42d gather: climb batch 42d's rung G3, its record's facts: the letter for a dotted and a functional method of one name in one body (R-1516 fixed), one predicate for a field's implicit accessors (R-1589 fixed), an explicit accessor kept by the index (cites [S71], [S72])

Report sections that the entry cites: [S73] `compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why"; [S74] `compile-ladder/rung-checker-overriding-export/SKEPTIC.md`, "Findings and fixes".

## F-444, changed

- Size: at the base 3720 characters; at the landing 4476 characters; now 4476 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-444 **A compiled call dispatches over every visible declaration of its name below the declaration that the checker names, whichever component declares it, and names an api's uncovered declaration in place of one that the api's cover drops.** Compiled path. The checker hands the code generator, beside the call's applicable candidates, each other visible declaration of the name whose domain lies below the chosen one's, where the set then holds declarations of more than one owner, the calling component or an api (`STypesUtil.reachedOverloadings`); the caller's overload method dispatches over it, each arm naming its member's plain method, which for an imported member is the exporting component's dispatch method (`OverloadSet.AmongApis.invokeParticularMethod`), and for a number of parameters that one member alone has, a method at that member's signature that calls it as a direct call does (`CodeGen.forwardToMember`). A set of one owner keeps the direct call. A direct call or an arm that names an api declaration that the api's cover drops names the cover's uncovered declaration above it, from the one helper that the export check reads (`ExportChecker.uncoveredAbove`; F-282, the export check's cover, by which a wider declaration satisfies an api's narrower one), and casts the result back. A direct call at a generic declaration at the cover names it at the instance that the dropped declaration's parameter types give (`coveredApiGenericCallTarget`; `compiler_tests/GenericCoverCall`); it builds P-182, the export check's 2012 cover, by which a component's wider declaration satisfies an api's narrower one. Not handled: a call of a functional or dotted method; a generic declaration whose static parameters the call does not fix; a varargs or tuple-parameter declaration at the cover; a dispatch arm or a forwarder at a generic declaration at the cover, since `CodeGen.apiDeclarationAbove` reads plain declarations only (read in the code, no run shows it); and a call that writes static arguments, which runs the plain declaration (R-1257). A reference to an overloaded function as a value follows its own rule (F-473, the compiled value of an overloaded function). A call whose chosen declaration takes static arguments, written or inferred, or where a declaration with a varargs parameter is applicable, keeps the checker's set, its applicable candidates alone, and so does a call with a type assumption among its arguments, which runs the declaration at the assumed type; another component's more specific functional method or declaration of another number of parameters, and another component's more specific declaration at a generic or varargs declaration chosen, are not reached (R-1306, R-1307, R-1308, R-1310). So a compiled call can run another component's declaration, and an api's covered declaration has no method of its own to call. Tests: `compiler_tests/CrossComponentDispatch`, `GenericCoverCall`, `CoverWiderArm`, `CoverWiderCall`, `CallerOverloadArm`, `one_library_tests/CallerOverloadArmCovered`, `compiler_tests/CrossComponentCoveredTie`, `CrossComponentCoveredTieSwapped`, `CrossComponentDispatchGeneric`, `CrossComponentDispatchAssumption`, `CrossComponentDispatchArity`; `one_library_tests/OneLibraryRunHalf`, `OneLibraryRunVarargs`, `OneLibraryCrossComponentVarargs`. Detail: `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why"; the set kept at a generic, a varargs or an assumed call, and the method at one member's signature, `compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md`, "The fixes"; a generic declaration at the cover, `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333".

Now:

- F-444 **A compiled call dispatches over every visible declaration of its name below the declaration that the checker names, whichever component declares it, and names an api's uncovered declaration in place of one that the api's cover drops.** Compiled path. The checker hands the code generator, beside the call's applicable candidates, each other visible plain declaration of the name whose domain lies below the chosen one's, a generic chosen one's declared domain, and does not exclude the call's argument types, where the set then holds declarations of more than one owner, the calling component or an api (`STypesUtil.reachedOverloadings`); the caller's overload method dispatches over it, each arm naming its member's plain method, which for an imported member is the exporting component's dispatch method (`OverloadSet.AmongApis.invokeParticularMethod`), and for a number of parameters that one member alone has, a method at that member's signature that calls it as a direct call does (`CodeGen.forwardToMember`). A set of one owner keeps the direct call. A direct call or an arm that names an api declaration that the api's cover drops names the cover's uncovered declaration above it, from the one helper that the export check reads (`ExportChecker.uncoveredAbove`; F-282, the export check's cover, by which a wider declaration satisfies an api's narrower one), and casts the result back. A direct call at a generic declaration at the cover names it at the instance that the dropped declaration's parameter types give (`coveredApiGenericCallTarget`; `compiler_tests/GenericCoverCall`), and so does a dispatch arm at a declaration that a generic one covers (`CodeGen.genericCoverAbove`); it builds P-182, the export check's 2012 cover, by which a component's wider declaration satisfies an api's narrower one. Not handled: a call of a functional or dotted method; a generic declaration whose static parameters the call does not fix, so a call whose chosen declaration is plain never runs another component's more specific generic one (R-1635); a varargs or tuple-parameter declaration at the cover; a forwarder at a generic declaration at the cover (read in the code, no run shows it); and a call that writes static arguments, which runs the plain declaration (R-1257). A reference to an overloaded function as a value follows its own rule (F-473, the compiled value of an overloaded function). A call whose chosen declaration takes inferred static arguments dispatches over the generic one and each such plain declaration, through a template in the caller's jar (F-603, a caller's set with a generic member); one that writes static arguments, or where a declaration with a varargs parameter is applicable, keeps the checker's set, its applicable candidates alone, and so does a call with a type assumption among its arguments, which runs the declaration at the assumed type; another component's more specific functional method or declaration of another number of parameters, and another component's more specific declaration at a varargs declaration chosen, are not reached (R-1307, R-1308, R-1310). So a compiled call can run another component's declaration, and an api's covered declaration has no method of its own to call. Tests: `compiler_tests/CrossComponentDispatch`, `GenericCoverCall`, `CoverWiderArm`, `CoverWiderCall`, `CallerOverloadArm`, `one_library_tests/CallerOverloadArmCovered`, `compiler_tests/CrossComponentCoveredTie`, `CrossComponentCoveredTieSwapped`, `CrossComponentDispatchGeneric`, `CrossComponentDispatchGenericReach`, `CrossComponentDispatchAssumption`, `CrossComponentDispatchArity`; `one_library_tests/OneLibraryRunHalf`, `OneLibraryRunVarargs`, `OneLibraryCrossComponentVarargs`; `tests/CrossComponentDispatchWalk.fss`, whose 24 calls at a generic declaration run compiled, under both libraries, as under walk. Detail: `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why"; the set kept at a generic, a varargs or an assumed call, and the method at one member's signature, `compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md`, "The fixes"; a generic declaration at the cover, `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333"; a generic declaration chosen, `compile-ladder/rung-compiled-generic-call-reaches-plain/REPORT.md`, "1. What changed and why", and the declared domain and the arm at a generic cover, its `SKEPTIC.md`, "The fixes".

History blocks of the range:

- Written by the gather: 2026-12-22 16:23Z · rewritten · from `explorations/compile-ladder/rung-compiled-generic-call-reaches-plain/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-compiled-generic-call-reaches-plain/SKEPTIC.md`, "The fixes" · by climb batch 42d gather: climb batch 42d's rung C6, its record's facts and the C6 mechanism probe's three: a compiled call at a generic declaration reaches the more specific plain ones (R-1492, R-1306 fixed), a caller's set with a generic member, a typed reference at its second check (cites [S75], [S76])

Report sections that the entry cites: [S77] `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why"; [S78] `compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md`, "The fixes"; [S79] `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333"; [S75] `compile-ladder/rung-compiled-generic-call-reaches-plain/REPORT.md`, "1. What changed and why"; [S67] `SKEPTIC.md`, "The fixes".

## F-449, changed

- Size: at the base 1600 characters; at the landing 3447 characters; now 3447 characters, over 600.
- Section now: "Execution model".

At the base:

- F-449 **`fortress compile P.fss` compiles `P` alone, so a run of `P` dies at the first generic member of an imported api whose component has no jar, where `fortress link P.fss` compiles that component first.** The message is R-537's, 'Unable to read serialized data for' the member's class, over 'java.io.IOException: Resource not found : ...xlation', so the message alone does not show R-537's defect: the compiled ladder's two generic `^T` of one name from an api, wall 9 of its run at `690f0eaa69`, ran as walk does once their component `LadderT` was compiled, with the JVM's verifier off (with it on too: the ladder's `V16bTransposeOp3Api` runs at `44676da5ae`). `fortress link` compiles each component that implements an api that `P` imports and has no current analysis, then `P` (`Shell.java:421-430`; `repository/GraphRepository.java:883-905`, `getLinkedComponent` and `addRootComponents` with `link` set), read in the code. So with a component's jar deleted and its analysis still cached, `link` exited 0 and wrote no jar, and the run failed, 'Resource not found' for the program's class (R-757). Observed in runs at `690f0eaa69`, against the prelude and the one library, with no test: `compile-ladder/plan-39/probes/owed-rows/TwoGenericPostfixUse.fss`, compiled alone, stops after its first line, and linked, prints all three as walk does. Detail: `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "1. The two generic `^T` from an api: the ladder's procedure, not a gap" and "Commands"; the run with the verifier on, `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "The ladder".

Now:

- F-449 **`fortress compile P.fss` compiles `P` alone, so a run of `P` dies at the first generic member of an imported api whose component has no jar, where `fortress link P.fss` compiles that component first, and the library too where the caches lack it.** The message is R-537's, 'Unable to read serialized data for' the member's class, over 'java.io.IOException: Resource not found : ...xlation', so the message alone does not show R-537's defect: the compiled ladder's two generic `^T` of one name from an api, wall 9 of its run at `690f0eaa69`, ran as walk does once their component `LadderT` was compiled, with the JVM's verifier off (with it on too: the ladder's `V16bTransposeOp3Api` runs at `44676da5ae`). `fortress link` compiles each component that implements an api that `P` imports and has no current analysis, then `P` (`Shell.java:421-430`; `repository/GraphRepository.java:883-905`, `getLinkedComponent` and `addRootComponents` with `link` set). From an empty caches folder, one `fortress link` of a program compiled the prelude's four components, the program's import and the program, and the program ran, so it does what the five commands of the library order do, with two limits: `CompilerSystem` is compiled only where the program imports it, and `CompilerLibrary` gets other class files than in the library order (R-1540, a library component's class files by the order of the compiles). After an edit of the import's body, `compile` of the program exited 0 and the run gave the old result, and `link` compiled the import again and the run gave the new one. Observed at `e95e207f4e`, against the prelude alone (`reviews/disk-caches-2026-12-22/scripts/e12-link-builds-the-library.sh`). Deleting a jar alone does not make either command write it again, and each exits 0 (R-757, `fortress compile` never looks at the jar): with `P`'s jar deleted and its analyzed entry current, `fortress compile P.fss` wrote no jar, and `fortress run P` stopped 'Could not load P', 'Resource not found : P.class'; with a component's jar deleted and its analysis still cached, `link` wrote no jar, and the run failed, 'Resource not found' for the program's class. Limits: the compile's case was run on one program, against the prelude. Neither command's test of whether a component is out of date looks at its jar: the test reads the dates of the component's analyzed entry and of the sources that it depends on, and a foreign change (`GraphRepository.java:282-283`, and `isStale`, `:609-616`, by which `refreshGraph` chooses what to compile again), read in the code. Observed in runs at `690f0eaa69`, against the prelude and the one library, with no test: `compile-ladder/plan-39/probes/owed-rows/TwoGenericPostfixUse.fss`, compiled alone, stops after its first line, and linked, prints all three as walk does; the compile's case at `8d7128af67`, on `compile-ladder/plan-42/probes/c6-mechanism/C6Ctx.fss` through `explorations/coordinator/tools/old-fortress.sh` with a private caches folder. Detail: `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "1. The two generic `^T` from an api: the ladder's procedure, not a gap" and "Commands"; the run with the verifier on, `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "The ladder"; the compile's case, `compile-ladder/plan-42/probes/c6-mechanism/REPORT.md`, "10. For the record"; the link from an empty folder, `reviews/disk-caches-2026-12-22/REPORT.md`, "2.1 Who writes and who reads".

History blocks of the range:

- Written by FACTS pass (Opus worker, coordinator's record task): 2026-12-20 22:44Z · rewritten · from `explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md`, "10. For the record" · by FACTS pass (Opus worker, coordinator's record task): the C6 probe's fourth fact, which climb batch 42's run 4 addendum sends to a FACTS pass with R-757 (CLIMB-BATCH-42.md, section 8; R-757's notes full, the probe's draft row R-1601 its duplicate): fortress compile of a program whose analyzed entry is current and whose jar is missing writes no jar and exits 0, run at 8d7128af67 on C6Ctx.fss against the prelude. F-449 owns it: its subject is what compile and link compile, and it held R-757's link case; F-17 is the library order's unexplained case (R-1242), and no build-and-caches entry speaks of a compile's reuse. The mechanism, which R-757 read at c124c6b65, read again at this code (GraphRepository.java:282-283, isStale :609-616, refreshGraph :479). (cites [S80])
- Written by the disk-cache probe: 2026-12-22 09:32Z · rewritten · from `explorations/reviews/disk-caches-2026-12-22/REPORT.md`, "2.1 Who writes and who reads" · commit `0ded4ecc7` · by the disk-cache probe: fortress link from an empty folder, and after an edit of an import's body, observed; R-757 cited by its new claim (cites [S3])

Report sections that the entry cites: [S81] `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "1. The two generic `^T` from an api: the ladder's procedure, not a gap"; [S82] `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "The ladder"; [S80] `compile-ladder/plan-42/probes/c6-mechanism/REPORT.md`, "10. For the record"; [S3] `reviews/disk-caches-2026-12-22/REPORT.md`, "2.1 Who writes and who reads".

## F-451, changed

- Size: at the base 1883 characters; at the landing 1883 characters; now 1883 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-451 **On the compiled path against the one library, vectors sized by a generic object's `nat` static parameters, or by arithmetic on them, run.** Each such size has its value at run time: in `Gpt[\16, 16, 4, 4, 27\]`, `4 nEmbd` is 64 as the vector's length, as a static argument that a generic function reads back, and in class names such as `Gpt⟦16,16,4,4,27⟧`. The same vectors run with the sizes as static parameters of a generic function, of a generic trait with method bodies that an object extends at numerals, or of witnesses passed as values. So do a loader generic in its size, called at a static argument that the object computes, which checks the count that it reads (`loadN[\2 vocabSize nEmbd + …\](count, f)`), and a program's own views below `Matrix` over one flat vector: objects that extend `Matrix[\RR64,r,c\]` at an offset that is a value or a static parameter, read by `get((i, j))`, also over a vector that a whole-vector update made. The read `a[i, j]` of a matrix runs (`one_library_tests/OneLibraryRunMatrixRead`). Limits: an unsized array moved into a sized vector by a copy, `cast` or `typecase` is not measured; the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:2960`; the ladder's `L14VecArith`, observed at `deddc90f83`), but is not run at a vector sized by a generic object's parameters. Observed in runs at code equal to `690f0eaa69`, the verifier on, with no test: `ShpVec`, `ShpFn`, `ShpTrait`, `ShpWitness`, `ShpDataSized` and `ShpViews` in `compile-ladder/plan-39/probes/static-hyperparameters/` print PASS under its `shp.sh`, which compiles with `FORTRESS_LIBRARY=one`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; `scale`, `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

Now:

- F-451 **On the compiled path against the one library, vectors sized by a generic object's `nat` static parameters, or by arithmetic on them, run.** Each such size has its value at run time: in `Gpt[\16, 16, 4, 4, 27\]`, `4 nEmbd` is 64 as the vector's length, as a static argument that a generic function reads back, and in class names such as `Gpt⟦16,16,4,4,27⟧`. The same vectors run with the sizes as static parameters of a generic function, of a generic trait with method bodies that an object extends at numerals, or of witnesses passed as values. So do a loader generic in its size, called at a static argument that the object computes, which checks the count that it reads (`loadN[\2 vocabSize nEmbd + …\](count, f)`), and a program's own views below `Matrix` over one flat vector: objects that extend `Matrix[\RR64,r,c\]` at an offset that is a value or a static parameter, read by `get((i, j))`, also over a vector that a whole-vector update made. The read `a[i, j]` of a matrix runs (`one_library_tests/OneLibraryRunMatrixRead`). Limits: an unsized array moved into a sized vector by a copy, `cast` or `typecase` is not measured; the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:3012`; the ladder's `L14VecArith`, observed at `deddc90f83`), but is not run at a vector sized by a generic object's parameters. Observed in runs at code equal to `690f0eaa69`, the verifier on, with no test: `ShpVec`, `ShpFn`, `ShpTrait`, `ShpWitness`, `ShpDataSized` and `ShpViews` in `compile-ladder/plan-39/probes/static-hyperparameters/` print PASS under its `shp.sh`, which compiles with `FORTRESS_LIBRARY=one`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; `scale`, `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in FortressLibrary.fss

Report sections that the entry cites: [S83] `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; [S84] `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

## F-456, changed

- Size: at the base 3217 characters; at the landing 3217 characters; now 3217 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-456 **A compiled call that opens a value to its size instantiates the called function when the call runs, at the size read off the value.** Compiled path, both libraries. Where the checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size (F-270) at a call, the code generator loads the callee's template at run time through `RTHelpers.loadClosureClass`, as a dispatch method's generic arm does, with the opened size's descriptor read off the argument that carries it and every other static argument's descriptor pushed, a static parameter of the enclosing generic's through the class loader's `CONST.RTTI` (`CodeGen.openedSizeCall`, `MethodInstantiater.RTTI_METHOD`); at the call no class name holds the opened size, and a type that names it is written at its nearest supertype that names none. So `array[\E\](n)` at a size computed at run time, which passes `reflect(n)` to a generic of rank 1 to 3, runs, and so do a list that grows and the ten programs of the compile ladder that stopped at load at such a size, as `V01Vec` and `V20Heads`, observed once at `ac5c0f3140`; at a tuple element type, `array[\(ZZ32,String)\](m)` runs (F-477, the run time's names of tuples; `one_library_tests/OneLibraryRunOpenedSizeTupleElement`). Limits, shown by runs: a value that the call returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369); the checker refuses such a call as a juxtaposition operand (R-1370). Limits (read in the code): an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter keeps the callee's class named by the opened size, and dies at load. Each call site keeps its instance table in a static field of its class, made at the site's first run (`CodeGen.openedSizeTable`; `compiler/codegen/OpenedSizeTableJUTest`), so a call misses only on an instance that the table lacks; a site in code that the code generator writes into a Java interface makes a fresh table at each call, read in the code (`CodeGen.openedSizeTable`). The share that the fresh table at each call held of microGPT's step at `8f138278c7`: F-489, the compiled step's split. Open defect, read in the code and shown by no run: a later arm that the code generator compiles twice (F-507, the arms run in line) holds two copies of a call site's table, each its own static field (`CodeGen.java:10148`); they hold the same instances, so only the table's cost doubles. The choice a later worker would get wrong: a static argument of the enclosing generic has no RTTI class of its own name (`E$RTTIc` does not exist); push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites. Tests: `compiler_tests/NatOpenRun`, `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`, `compiler/codegen/OpenedSizeTableJUTest`. Detail: `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why", R-1173, and "The ladder"; the table: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row"; the two copies, `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "Defects and their homes", item 5.

Now:

- F-456 **A compiled call that opens a value to its size instantiates the called function when the call runs, at the size read off the value.** Compiled path, both libraries. Where the checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size (F-270) at a call, the code generator loads the callee's template at run time through `RTHelpers.loadClosureClass`, as a dispatch method's generic arm does, with the opened size's descriptor read off the argument that carries it and every other static argument's descriptor pushed, a static parameter of the enclosing generic's through the class loader's `CONST.RTTI` (`CodeGen.openedSizeCall`, `MethodInstantiater.RTTI_METHOD`); at the call no class name holds the opened size, and a type that names it is written at its nearest supertype that names none. So `array[\E\](n)` at a size computed at run time, which passes `reflect(n)` to a generic of rank 1 to 3, runs, and so do a list that grows and the ten programs of the compile ladder that stopped at load at such a size, as `V01Vec` and `V20Heads`, observed once at `ac5c0f3140`; at a tuple element type, `array[\(ZZ32,String)\](m)` runs (F-477, the run time's names of tuples; `one_library_tests/OneLibraryRunOpenedSizeTupleElement`). Limits, shown by runs: a value that the call returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369); the checker refuses such a call as a juxtaposition operand (R-1370). Limits (read in the code): an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter keeps the callee's class named by the opened size, and dies at load. Each call site keeps its instance table in a static field of its class, made at the site's first run (`CodeGen.openedSizeTable`; `compiler/codegen/OpenedSizeTableJUTest`), so a call misses only on an instance that the table lacks; a site in code that the code generator writes into a Java interface makes a fresh table at each call, read in the code (`CodeGen.openedSizeTable`). The share that the fresh table at each call held of microGPT's step at `8f138278c7`: F-489, the compiled step's split. Open defect, read in the code and shown by no run: a later arm that the code generator compiles twice (F-507, the arms run in line) holds two copies of a call site's table, each its own static field (`CodeGen.java:10162`); they hold the same instances, so only the table's cost doubles. The choice a later worker would get wrong: a static argument of the enclosing generic has no RTTI class of its own name (`E$RTTIc` does not exist); push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites. Tests: `compiler_tests/NatOpenRun`, `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`, `compiler/codegen/OpenedSizeTableJUTest`. Detail: `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why", R-1173, and "The ladder"; the table: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row"; the two copies, `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "Defects and their homes", item 5.

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in CodeGen.java

Report sections that the entry cites: [S85] `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why"; [S86] `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row"; [S87] `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "Defects and their homes".

## F-479, changed

- Size: at the base 1838 characters; at the landing 1838 characters; now 1838 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-479 **Beside the library's sized generic `DOT` and number-by-vector or number-by-matrix products, a vocabulary's declaration at arrays without sizes is valid only generic in the element type.** At `RR64` alone, as `opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\])`, it overlaps the library's `opr DOT[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](me: Vector[\T,n\], other: Vector[\T,n\])` (`Library/FortressLibrary.fsi:1920-1935`, `:2048-2058`) at `RR64`, neither more specific, nothing at the meet: the Meet Rule refuses it (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"), and both paths refuse it in one component, though both accept it against the library (R-918); walk refuses the number-by-array case in one component at load (`tests/NumberTimesArrayBesideGenericVectorWalk.fss`). Generic in `T` by the library's bound, the library's sized declarations lie inside it and the pair is valid; the number-by-array products need one declaration per rank (F-75, the checker's positional rule). Neither C4's vocabulary nor `FlatArrays2` declares them now: the models' arrays carry their sizes, and the library's sized `DOT` and number products serve them (decision D, P-87). Evidence: `explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/SkDotCopy.fss`, `SkJuxCopy.fss` refused, `SkDotCopyGen.fss`, `SkJuxCopyGen2.fss` accepted, by `FORTRESS_LIBRARY=one bin/fortress typecheck` and by walk with empty caches (walk refuses `SkJuxCopy`'s shape at load, `tests/NumberTimesArrayBesideGenericVectorWalk.fss`; the probe itself was not run again). Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"; `SKEPTIC.md` beside it, "Findings and fixes"; the ruling, `JUDGE.md`.

Now:

- F-479 **Beside the library's sized generic `DOT` and number-by-vector or number-by-matrix products, a vocabulary's declaration at arrays without sizes is valid only generic in the element type.** At `RR64` alone, as `opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\])`, it overlaps the library's `opr DOT[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](me: Vector[\T,n\], other: Vector[\T,n\])` (`Library/FortressLibrary.fsi:1973-1988`, `:2105-2115`) at `RR64`, neither more specific, nothing at the meet: the Meet Rule refuses it (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"), and both paths refuse it in one component, though both accept it against the library (R-918); walk refuses the number-by-array case in one component at load (`tests/NumberTimesArrayBesideGenericVectorWalk.fss`). Generic in `T` by the library's bound, the library's sized declarations lie inside it and the pair is valid; the number-by-array products need one declaration per rank (F-75, the checker's positional rule). Neither C4's vocabulary nor `FlatArrays2` declares them now: the models' arrays carry their sizes, and the library's sized `DOT` and number products serve them (decision D, P-87). Evidence: `explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/SkDotCopy.fss`, `SkJuxCopy.fss` refused, `SkDotCopyGen.fss`, `SkJuxCopyGen2.fss` accepted, by `FORTRESS_LIBRARY=one bin/fortress typecheck` and by walk with empty caches (walk refuses `SkJuxCopy`'s shape at load, `tests/NumberTimesArrayBesideGenericVectorWalk.fss`; the probe itself was not run again). Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"; `SKEPTIC.md` beside it, "Findings and fixes"; the ruling, `JUDGE.md`.

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in FortressLibrary.fsi

Report sections that the entry cites: [S88] `Specification/advanced/overloading.tex`, "Declarations with Static Parameters"; [S89] `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type".

## F-482, changed

- Size: at the base 885 characters; at the landing 885 characters; now 885 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-482 **A generic method call's string of static arguments is made at load wherever a static argument names a type variable or a size, also inside a tuple or an arrow, so a whole array prints compiled.** Compiled path, both libraries. `CodeGen.isSymbolic` reads the whole static argument, so the call's string, from which the closure's class is named, comes from `Naming.hashMethod` and `RTHelpers.symbolicLdc` at load, as at `ReadableArray1`'s `asString`, which calls `mapReduce[\String\]` on an `Indexed[\(ZZ32,T),ZZ32\]` (`Library/FortressLibrary.fss:2765-2776`). Limits: `AnyList`'s `||` of two lists of different element types dies (R-1430). Evidence: `one_library_tests/OneLibraryRunArrayAsString` (`"" u` for `u = vector[\RR64,3\](1.5)` equals walk's `[0#3][ 1.5 1.5 1.5 ]`). Detail: `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "A whole array printed (R-1434)".

Now:

- F-482 **A generic method call's string of static arguments is made at load wherever a static argument names a type variable or a size, also inside a tuple or an arrow, so a whole array prints compiled.** Compiled path, both libraries. `CodeGen.isSymbolic` reads the whole static argument, so the call's string, from which the closure's class is named, comes from `Naming.hashMethod` and `RTHelpers.symbolicLdc` at load, as at `ReadableArray1`'s `asString`, which calls `mapReduce[\String\]` on an `Indexed[\(ZZ32,T),ZZ32\]` (`Library/FortressLibrary.fss:2817-2828`). Limits: `AnyList`'s `||` of two lists of different element types dies (R-1430). Evidence: `one_library_tests/OneLibraryRunArrayAsString` (`"" u` for `u = vector[\RR64,3\](1.5)` equals walk's `[0#3][ 1.5 1.5 1.5 ]`). Detail: `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "A whole array printed (R-1434)".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in FortressLibrary.fss

Report sections that the entry cites: [S90] `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "A whole array printed (R-1434)".

## F-483, changed

- Size: at the base 3473 characters; at the landing 4048 characters; now 4048 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-483 **A dotted method's signature in the compiled overloading check is its plain receiver and its parameters, a one tuple-typed parameter read as the tuple's elements.** `OverloadingChecker.toMethodArrows` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:211`) puts the receiver in front of the parameters after the type's static arguments are put in, spreads one parameter of a tuple type of two or more elements without varargs or keywords, and reads one parameter of type `()` as the receiver alone (`tupleParamSpread`, `:247-251`), and reads a self-typed trait's receiver at its plain trait type (`plainReceiver`, `:235`), its self type kept for the exclusion test alone (P-157); a trait with a `comprises` clause keeps its self type (R-1438). So `m(x: I)` at `I = (ZZ32, ZZ32)` beside `m(a: ZZ32, b: ZZ32)` is refused by the Meet Rule for dotted methods, 'Invalid overloading of m in object Both', and no valid program reaches a bridge tie of the code generator's place order (F-455). A method whose one parameter has a type variable's type is read beside a method of two or more parameters with the other's parameters as one tuple, and beside a method of no parameters with `()`, for specificity, the Meet Rule, exclusion and coverage (`atOneParameter`, `:1118-1136`, called at `:944`), since a dotted call's argument is one tuple (`Specification/basic/overloading.tex:137-138`) and a declaration with static parameters is read over every instance (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"). So `m(x: T)` in `object Q[\T\]` beside `m()`, `m(a: ZZ32, b: ZZ32)` or `m(p: (ZZ32, ZZ32))` is refused, 'Invalid overloading of m in object Q', where `T`'s bound admits the pair, and accepted where it excludes it; a method's own type parameter there makes the other declaration the more specific. The Return Type Rule reads such a pair as written (`:976-977`): read at the grouped pair, it would refuse the dotted form of R-1048's valid pair, so it loads such a pair that the rule refuses at a tuple instance or at the instance `()`, a gap (R-1544). `withDeclaredReceiver` reads `m(x: ())` with its declaring type as receiver, as `m()` (`:262-268`). Limits: in the grouping, varargs declarations are read at their expansions, and the Meet Rule's third declarations are read as written; outside the grouping, each varargs declaration's expansion at a pair's number is a third (F-572). A lone parameter of type `Any` is not grouped (R-1567). A later worker would otherwise read the count of parameters as excluding a pair whose type parameter can hold the other's arguments. Evidence: the refusals observed in the tests named, and the members read in `OverloadingChecker.scala`. Tests: `tests/NullaryBesideLoneParameterRefused` (step 7's driver), `compiler_tests/NullaryBelowUnitParameterCompiled.test`, `compiler_tests/XXXMeetRuleDottedTupleParamRefused.test`, `XXXSelfTypedDottedReceiverRefused.test`, `XXXTypeParameterBesideTupleDomain.test`. Detail: `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1382" and "R-1391"; the grouping, `compile-ladder/rung-checker-type-parameter-beside-tuple/REPORT.md`, "What changed and why", and the Return Type Rule read as written, its `SKEPTIC.md`, "The Return Type Rule at the grouped pair"; `()` at length zero, `compile-ladder/rung-checker-varargs-lone-parameter-refusals/REPORT.md`, section 1, and the declaring receiver, its `SKEPTIC.md`.

Now:

- F-483 **A dotted method's signature in the compiled overloading check is its plain receiver and its parameters, a one tuple-typed parameter read as the tuple's elements.** `OverloadingChecker.toMethodArrows` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:212`) puts the receiver in front of the parameters after the type's static arguments are put in, spreads one parameter of a tuple type of two or more elements without varargs or keywords, and reads one parameter of type `()` as the receiver alone (`tupleParamSpread`, `:248-252`), and reads a self-typed trait's receiver at its plain trait type (`plainReceiver`, `:236`), its self type kept for the exclusion test alone (P-157); a trait with a `comprises` clause keeps its self type (R-1438). So `m(x: I)` at `I = (ZZ32, ZZ32)` beside `m(a: ZZ32, b: ZZ32)` is refused by the Meet Rule for dotted methods, 'Invalid overloading of m in object Both', and no valid program reaches a bridge tie of the code generator's place order (F-455). A method whose one parameter has a type variable's type is read beside a method of two or more parameters with the other's parameters as one tuple, and beside a method of no parameters with `()`, for specificity, the Meet Rule, exclusion and coverage (`atOneParameter`), since a dotted call's argument is one tuple (`Specification/basic/overloading.tex:145-146`) and a declaration with static parameters is read over every instance (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"). So `m(x: T)` in `object Q[\T\]` beside `m()`, `m(a: ZZ32, b: ZZ32)` or `m(p: (ZZ32, ZZ32))` is refused, 'Invalid overloading of m in object Q', where `T`'s bound admits the pair, and accepted where it excludes it; a method's own type parameter there makes the other declaration the more specific. A lone parameter of type `Any` is grouped so too, and there the Return Type Rule reads the grouped pair, so `m(x: Any): String` beside `m(a: ZZ32, b: ZZ32): ZZ32`, or beside `m(): ZZ32`, is refused. Beside a type parameter's type the rule reads the pair as written: read at the grouped pair, it would refuse the dotted form of R-1048's valid pair, so it loads such a pair that the rule refuses at a tuple instance or at the instance `()`, a gap (R-1544). `withDeclaredReceiver` reads `m(x: ())` with its declaring type as receiver, as `m()` (`:270-276`). Limits: a pair with a varargs declaration is read at its expansions, not in the grouping, and at the plain one's own number of parameters alone, so `m(x: Any)` beside a varargs method of two plain parameters is not read (R-1651); the Meet Rule's thirds are the declarations at the pair's number of parameters, varargs expansions among them (F-572), grouped where the pair is. A later worker would otherwise read the count of parameters as excluding a pair whose type parameter can hold the other's arguments. Evidence: the refusals observed in the tests named, and the members read in `OverloadingChecker.scala`. Tests: `tests/NullaryBesideLoneParameterRefused` and `tests/ReturnRuleDottedAnyBesideTwoParamsRefused` (step 7's driver), `compiler_tests/OverloadedMethodTupleParameterCompiled.test` and `VarargsExpansionMeetThird.test` (the grouped pair's thirds), `compiler_tests/NullaryBelowUnitParameterCompiled.test`, `compiler_tests/XXXMeetRuleDottedTupleParamRefused.test`, `XXXSelfTypedDottedReceiverRefused.test`, `XXXTypeParameterBesideTupleDomain.test`. Detail: `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1382" and "R-1391"; the grouping, `compile-ladder/rung-checker-type-parameter-beside-tuple/REPORT.md`, "What changed and why", and the Return Type Rule read as written, its `SKEPTIC.md`, "The Return Type Rule at the grouped pair"; `()` at length zero, `compile-ladder/rung-checker-varargs-lone-parameter-refusals/REPORT.md`, section 1, and the declaring receiver, its `SKEPTIC.md`; a lone `Any`, `compile-ladder/rung-walk-map-member-two-lengths/REPORT.md`, section 1, and the thirds of a grouped pair, its `SKEPTIC.md`.

History blocks of the range:

- Written by the gather: 2026-12-22 16:28Z · rewritten · from `explorations/compile-ladder/rung-walk-map-member-two-lengths/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-walk-map-member-two-lengths/SKEPTIC.md`, "2. My programs, the old code beside the new" · by climb batch 42d gather: climb batch 42d's rung W4, its record's facts: the maps' one member (R-1578 fixed), two dotted methods of different lengths read by the Subtype Rule on both paths (R-1577, R-1567 fixed), the stand-in's own methods typed from what they implement (R-1646 fixed) (cites [S60], [S61])
- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in OverloadingChecker.scala, overloading.tex

Report sections that the entry cites: [S88] `Specification/advanced/overloading.tex`, "Declarations with Static Parameters"; [S91] `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1382"; [S92] `compile-ladder/rung-checker-type-parameter-beside-tuple/REPORT.md`, "What changed and why"; [S93] `SKEPTIC.md`, "The Return Type Rule at the grouped pair".

## F-484, changed

- Size: at the base 1310 characters; at the landing 1310 characters; now 1310 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-484 **A field's initial-value expression names only the fields declared before it, on both paths.** The disambiguator walks the members of an object declaration or an object expression in order and refuses there the field's own name and a later field's name, shadowing a top-level name or not: 'Variable n is not defined here: a field's initial value names only the fields declared before it.' (`ExprDisambiguator.walkFieldsInOrder`, `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:757`, and the variable reference's case, `:396`). Methods see every field. An object expression's own field in such an initial-value expression shadows the enclosing object's field of its name (`basic/declarations.tex`, "Reach and Scope of Declarations"). So the compiled constructor never reads a field before it is set by this route, and walk refuses such a program at load (`basic/objects.tex`, "Field Declarations"). Evidence: observed in the tests named. Tests: `compiler_tests/XXXFieldInitializerShadowedNameRefused.test`, `tests/FieldInitializerLaterFieldRefusedWalk.fss`, `tests/ObjectExprFieldLaterFieldRefusedWalk.fss`, `tests/ObjectExprFieldNamesWalk.fss`. Detail: `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1404 and R-1405", and its `SKEPTIC.md`, "Fixes".

Now:

- F-484 **A field's initial-value expression names only the fields declared before it, on both paths.** The disambiguator walks the members of an object declaration or an object expression in order and refuses there the field's own name and a later field's name, shadowing a top-level name or not: 'Variable n is not defined here: a field's initial value names only the fields declared before it.' (`ExprDisambiguator.walkFieldsInOrder`, `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:756`, and the variable reference's case, `:395`). Methods see every field. An object expression's own field in such an initial-value expression shadows the enclosing object's field of its name (`basic/declarations.tex`, "Reach and Scope of Declarations"). So the compiled constructor never reads a field before it is set by this route, and walk refuses such a program at load (`basic/objects.tex`, "Field Declarations"). Evidence: observed in the tests named. Tests: `compiler_tests/XXXFieldInitializerShadowedNameRefused.test`, `tests/FieldInitializerLaterFieldRefusedWalk.fss`, `tests/ObjectExprFieldLaterFieldRefusedWalk.fss`, `tests/ObjectExprFieldNamesWalk.fss`. Detail: `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1404 and R-1405", and its `SKEPTIC.md`, "Fixes".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in ExprDisambiguator.scala

Report sections that the entry cites: [S94] `basic/declarations.tex`, "Reach and Scope of Declarations"; [S95] `basic/objects.tex`, "Field Declarations"; [S96] `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1404 and R-1405"; [S97] `SKEPTIC.md`, "Fixes".

## F-490, changed

- Size: at the base 2662 characters; at the landing 2662 characters; now 2662 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-490 **A compiled class dispatches among a method's inherited overloads where a more specific one comes through a supertrait not its first, whether the type is generic or not.** Compiled path, both libraries, functional and dotted methods. A trait's or object's class still extends the class of its first supertrait only, and `dumpOverloadedMethodChaining` writes a dispatch method for each name that the type declares and for each inherited name that `CodeGen.laterSupertraitOverloadNames` finds (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1771`, `:1954-1958`): two declarations whose `self` parameter is at the same position, one whose domain lies strictly below the other's at the type's instance, that do not both come through the first supertrait; a domain that names the type's own static parameters is compared with them in scope. So where a trait's more specific overload, at another parameter type, comes through a later supertrait, the object's class holds the dispatch, and a call that reaches it at the wider declaration's method runs the narrower body, as walk does; the order of an `extends` clause does not decide which overload runs, outside the cases left out below. A narrowing at the same parameter types is bridged (F-455, the bridges of a later supertrait). In the one library, `CompactFullRange2D` and `CompactFullRange3D` list `CompactFullRange` before `FullRange2D` and `FullRange3D` (`Library/RangeInternals.fss:1476-1477`, `:1512-1513`), and they and the other rank-2 and rank-3 range objects hold the dispatch, so `=`, `INTERSECTION` and `FORWARD_CMP` between two rank-2 or rank-3 ranges at `Range`'s type run the ranges' own declarations, and `m[:] := n` between two arrays of one shape assigns. Left out: a declaration with static parameters of its own, a parametric operator, and a domain that names a static parameter other than the type's own. A generic dotted method that a subtrait declares again at a narrower parameter type runs the trait's body where a call reaches the object at the trait's type, whatever the order of the object's `extends` clause, so that case is no matter of the supertrait's place (R-1464, `compiler_tests/XXXGenericMethodNarrowedBySubtrait`). Tests: `compiler_tests/OverloadThroughLaterSupertrait`, `compiler_tests/OverloadThroughLaterSupertraitGeneric`, `one_library_tests/OneLibraryRunMatrixBoundsEquality`, each red on the base. Detail: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row" and "2. The tests"; the cause as traced before the fix: `compile-ladder/plan-41/probes/r1435/REPORT.md`, "3. The cause, traced".

Now:

- F-490 **A compiled class dispatches among a method's inherited overloads where a more specific one comes through a supertrait not its first, whether the type is generic or not.** Compiled path, both libraries, functional and dotted methods. A trait's or object's class still extends the class of its first supertrait only, and `dumpOverloadedMethodChaining` writes a dispatch method for each name that the type declares and for each inherited name that `CodeGen.laterSupertraitOverloadNames` finds (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1772`, `:1955-1959`): two declarations whose `self` parameter is at the same position, one whose domain lies strictly below the other's at the type's instance, that do not both come through the first supertrait; a domain that names the type's own static parameters is compared with them in scope. So where a trait's more specific overload, at another parameter type, comes through a later supertrait, the object's class holds the dispatch, and a call that reaches it at the wider declaration's method runs the narrower body, as walk does; the order of an `extends` clause does not decide which overload runs, outside the cases left out below. A narrowing at the same parameter types is bridged (F-455, the bridges of a later supertrait). In the one library, `CompactFullRange2D` and `CompactFullRange3D` list `CompactFullRange` before `FullRange2D` and `FullRange3D` (`Library/RangeInternals.fss:1476-1477`, `:1512-1513`), and they and the other rank-2 and rank-3 range objects hold the dispatch, so `=`, `INTERSECTION` and `FORWARD_CMP` between two rank-2 or rank-3 ranges at `Range`'s type run the ranges' own declarations, and `m[:] := n` between two arrays of one shape assigns. Left out: a declaration with static parameters of its own, a parametric operator, and a domain that names a static parameter other than the type's own. A generic dotted method that a subtrait declares again at a narrower parameter type runs the trait's body where a call reaches the object at the trait's type, whatever the order of the object's `extends` clause, so that case is no matter of the supertrait's place (R-1464, `compiler_tests/XXXGenericMethodNarrowedBySubtrait`). Tests: `compiler_tests/OverloadThroughLaterSupertrait`, `compiler_tests/OverloadThroughLaterSupertraitGeneric`, `one_library_tests/OneLibraryRunMatrixBoundsEquality`, each red on the base. Detail: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row" and "2. The tests"; the cause as traced before the fix: `compile-ladder/plan-41/probes/r1435/REPORT.md`, "3. The cause, traced".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in CodeGen.java

Report sections that the entry cites: [S86] `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row"; [S98] `compile-ladder/plan-41/probes/r1435/REPORT.md`, "3. The cause, traced".

## F-492, changed

- Size: at the base 1777 characters; at the landing 1777 characters; now 1777 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-492 **Under `FORTRESS_LIBRARY=one`, the compiled checker's walks of an api leave its `grammar` declarations to their expansions.** The three walks that entered them, `TypeWellFormedChecker.walk`, its `parameterTypeSpans` finder, which runs where the api writes a numeral type, and `assertAfterTypeChecking`'s `outFinder`, each leave a `GrammarDecl` as it is (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala:72`, `:482`; `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:2681`), as the disambiguator does (`ExprDisambiguator.scala:327`); a template is checked where it expands. So a program that imports a grammar api with an `Id` gap, as `fn i => b` for `i:Id`, a template that names the program's function, as R-291's `(userDouble(a))`, and a typed function expression in a template, R-1202's, compile, and the APL program links (F-491, microGPT's programs compiled). Limits: the generated Scala `Walker` rebuilds a template gap of a concrete class from its null fields: a `TemplateGapId` has null `apiName` and `text`, and the `Walker` reaches it through its parameter's `SParam` case, matches it as `SId` and rebuilds it as `new Id(info, null, null)`, which throws (`scala_src/nodes/FortressAst.scala:643`), so a walk that enters a grammar declaration crashes; none of the checker's walks enters one. Without the selector, R-288 stops a grammar first. Test: `one_library_tests/GrammarApiTemplatesUse.test`, red on the base with 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null'. Detail: `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why"; the crash as traced before the fix, `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

Now:

- F-492 **Under `FORTRESS_LIBRARY=one`, the compiled checker's walks of an api leave its `grammar` declarations to their expansions.** The three walks that entered them, `TypeWellFormedChecker.walk`, its `parameterTypeSpans` finder, which runs where the api writes a numeral type, and `assertAfterTypeChecking`'s `outFinder`, each leave a `GrammarDecl` as it is (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala:73`, `:490`; `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:2702`), as the disambiguator does (`ExprDisambiguator.scala:326`); a template is checked where it expands. So a program that imports a grammar api with an `Id` gap, as `fn i => b` for `i:Id`, a template that names the program's function, as R-291's `(userDouble(a))`, and a typed function expression in a template, R-1202's, compile, and the APL program links (F-491, microGPT's programs compiled). Limits: the generated Scala `Walker` rebuilds a template gap of a concrete class from its null fields: a `TemplateGapId` has null `apiName` and `text`, and the `Walker` reaches it through its parameter's `SParam` case, matches it as `SId` and rebuilds it as `new Id(info, null, null)`, which throws (`scala_src/nodes/FortressAst.scala:643`), so a walk that enters a grammar declaration crashes; none of the checker's walks enters one. Without the selector, R-288 stops a grammar first. Test: `one_library_tests/GrammarApiTemplatesUse.test`, red on the base with 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null'. Detail: `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why"; the crash as traced before the fix, `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in ExprDisambiguator.scala, STypesUtil.scala, TypeWellFormedChecker.scala

Report sections that the entry cites: [S99] `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why"; [S100] `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

## F-502, changed

- Size: at the base 2649 characters; at the landing 2649 characters; now 2649 characters, over 600.
- Section now: "Execution model".

At the base:

- F-502 **The team's traces of unboxing are a table of representations by type, a comment in the code generator, and a bytecode optimizer that failed on the one class of version 50 that it was run on.** The table, `compiler/optimization/Unbox.java`, lists what to unbox (a primitive, a singleton object, unboxed fields, and a `comprises` clause whose types are unboxable) with a JVM representation for each; it says nothing of generics, of instantiation or of arrays, and no code calls it (F-129). The comment, at the loads of an object factory's parameters, says "when we unbox, this will be type-dependent" (`compiler/codegen/CodeGen.java:6257`). The optimizer, `compiler/asmbytecodeoptimizer/`, reads a compiled jar, inlines native wrappers, removes pairs of boxing and unboxing calls by abstract interpretation (`DefUseChains.java`) and writes `optimizedbytecode_cache` (`bin/BytecodeOptimize`); its tests are switched off (F-185). Run on the expanded leaf of `Matrix.mul` at `RR64` in `ByteCodeOptimizer.optimize`'s order: `Inlining` stops with a `NullPointerException`, since it reads the compiler's prelude jars by a relative path (`Inlining.java:308-310`) and inlines only calls into `CompilerBuiltin` and `CompilerLibrary`; `AbstractInterpretation` throws "pushStack: … causes stack overflow" (`AbstractInterpretationContext.java:153`); `DefUseChains` marks no value boxed, and its removal is commented out (`DefUseChains.java:57`); the class written back fails ASM's `CheckClassAdapter`. The class loader's empty stub, `if (false)`, whose comment promises "all the magic expando-stuff" (`InstantiatingClassloader.getClass`), is in the loader's first commit, before generic instantiation was built; the expansion is in another method (F-18), and nothing read ties the stub to unboxing (inferred). The specification's future-work appendix summarises a note in which a `value` type is an unboxed type, and a field or an element of such a type carries no header (`Specification/appendices/future.tex:29-44`); the note itself is not in the tree. No source read states a design in which the class loader unboxes. So an unboxing pass on compiled bytecode cannot build on the optimizer as it is. Evidence: read in the code and in the git history; the optimizer's failures observed once, on one class written at class-file version 50, before every compiled class rose to 69 (F-521), by a scratch harness (`perf-probes/unboxing-sliceH/TeamOptHarness.java`). Detail: `perf-probes/unboxing-plan/PLAN.md`, "5. The team's design: one design in two layers?"; `perf-probes/unboxing-sliceH/REPORT.md`, "The mechanism: the team's optimizer first, then ASM".

Now:

- F-502 **The team's traces of unboxing are a table of representations by type, a comment in the code generator, and a bytecode optimizer that failed on the one class of version 50 that it was run on.** The table, `compiler/optimization/Unbox.java`, lists what to unbox (a primitive, a singleton object, unboxed fields, and a `comprises` clause whose types are unboxable) with a JVM representation for each; it says nothing of generics, of instantiation or of arrays, and no code calls it (F-129). The comment, at the loads of an object factory's parameters, says "when we unbox, this will be type-dependent" (`compiler/codegen/CodeGen.java:6286`). The optimizer, `compiler/asmbytecodeoptimizer/`, reads a compiled jar, inlines native wrappers, removes pairs of boxing and unboxing calls by abstract interpretation (`DefUseChains.java`) and writes `optimizedbytecode_cache` (`bin/BytecodeOptimize`); its tests are switched off (F-185). Run on the expanded leaf of `Matrix.mul` at `RR64` in `ByteCodeOptimizer.optimize`'s order: `Inlining` stops with a `NullPointerException`, since it reads the compiler's prelude jars by a relative path (`Inlining.java:308-310`) and inlines only calls into `CompilerBuiltin` and `CompilerLibrary`; `AbstractInterpretation` throws "pushStack: … causes stack overflow" (`AbstractInterpretationContext.java:153`); `DefUseChains` marks no value boxed, and its removal is commented out (`DefUseChains.java:57`); the class written back fails ASM's `CheckClassAdapter`. The class loader's empty stub, `if (false)`, whose comment promises "all the magic expando-stuff" (`InstantiatingClassloader.getClass`), is in the loader's first commit, before generic instantiation was built; the expansion is in another method (F-18), and nothing read ties the stub to unboxing (inferred). The specification's future-work appendix summarises a note in which a `value` type is an unboxed type, and a field or an element of such a type carries no header (`Specification/appendices/future.tex:29-44`); the note itself is not in the tree. No source read states a design in which the class loader unboxes. So an unboxing pass on compiled bytecode cannot build on the optimizer as it is. Evidence: read in the code and in the git history; the optimizer's failures observed once, on one class written at class-file version 50, before every compiled class rose to 69 (F-521), by a scratch harness (`perf-probes/unboxing-sliceH/TeamOptHarness.java`). Detail: `perf-probes/unboxing-plan/PLAN.md`, "5. The team's design: one design in two layers?"; `perf-probes/unboxing-sliceH/REPORT.md`, "The mechanism: the team's optimizer first, then ASM".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in CodeGen.java

Report sections that the entry cites: [S101] `perf-probes/unboxing-plan/PLAN.md`, "5. The team's design: one design in two layers?"; [S102] `perf-probes/unboxing-sliceH/REPORT.md`, "The mechanism: the team's optimizer first, then ASM".

## F-503, changed

- Size: at the base 2045 characters; at the landing 2045 characters; now 2045 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-503 **The compiled checker instantiates a generic functional method's own and lifted static parameters in one substitution, and renames the method's own parameters apart from the receiver's inferred static arguments and its type's lifted parameters apart from the static arguments written at its call.** Compiled path. So a call whose own static argument, inferred or written, has the name of one of the type's static parameters (the method's `e` inferred as `r` beside `Bx`'s own `r`, or `glue[\r\](a, b)`) and a call whose receiver's static argument has the name of one of the method's own (the receiver's `p` inferred as `e` beside `glue[\nat e\]`) each compile and run. The checker's check of a written static argument against its bounds is F-70's (the bound check at a call). Open defect, read in the code and shown by no run: `instantiateMethodApart` (`scala_src/useful/STypesUtil.scala:2274`, R-627's renaming apart) builds its renamed static parameters with `NF.makeStaticParam`, which drops their lower bounds, so a call where such a lower bound decides whether the method applies would be judged without it (inferred). The choice a later worker would get wrong: a renaming apart of the own parameters is keyed by the names that the solved receiver's arguments mention, after the solve (`inferStaticParamsHelper`, `renameApart`), not by the call's argument types. Tests: `compiler_tests/GenericObjectFunctionalMethodCompiled` (its `glueAt`, `productAt` and `glueWrittenAt`), `GenericFunctionalMethodReceiverArgOwnName`. Evidence: observed in those tests' runs on `8d32d70a88`, and on `f9234b30f3` for `glueWrittenAt`; C5's quick check, whose step calls such a method, runs compiled (F-491, microGPT's programs compiled). Detail: `compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why"; the renaming apart at a written static argument and the dropped lower bounds, `compile-ladder/rung-checker-static-name-capture/SKEPTIC.md`, "3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)".

Now:

- F-503 **The compiled checker instantiates a generic functional method's own and lifted static parameters in one substitution, and renames the method's own parameters apart from the receiver's inferred static arguments and its type's lifted parameters apart from the static arguments written at its call.** Compiled path. So a call whose own static argument, inferred or written, has the name of one of the type's static parameters (the method's `e` inferred as `r` beside `Bx`'s own `r`, or `glue[\r\](a, b)`) and a call whose receiver's static argument has the name of one of the method's own (the receiver's `p` inferred as `e` beside `glue[\nat e\]`) each compile and run. The checker's check of a written static argument against its bounds is F-70's (the bound check at a call). Open defect, read in the code and shown by no run: `instantiateMethodApart` (`scala_src/useful/STypesUtil.scala:2295`, R-627's renaming apart) builds its renamed static parameters with `NF.makeStaticParam`, which drops their lower bounds, so a call where such a lower bound decides whether the method applies would be judged without it (inferred). The choice a later worker would get wrong: a renaming apart of the own parameters is keyed by the names that the solved receiver's arguments mention, after the solve (`inferStaticParamsHelper`, `renameApart`), not by the call's argument types. Tests: `compiler_tests/GenericObjectFunctionalMethodCompiled` (its `glueAt`, `productAt` and `glueWrittenAt`), `GenericFunctionalMethodReceiverArgOwnName`. Evidence: observed in those tests' runs on `8d32d70a88`, and on `f9234b30f3` for `glueWrittenAt`; C5's quick check, whose step calls such a method, runs compiled (F-491, microGPT's programs compiled). Detail: `compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why"; the renaming apart at a written static argument and the dropped lower bounds, `compile-ladder/rung-checker-static-name-capture/SKEPTIC.md`, "3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in STypesUtil.scala

Report sections that the entry cites: [S103] `compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why"; [S104] `compile-ladder/rung-checker-static-name-capture/SKEPTIC.md`, "3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)".

## F-510, changed

- Size: at the base 1948 characters; at the landing 1939 characters; now 1939 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-510 **The plain array factories `array`, `array1` and `array2` take a program's own value object as element type with no trait declared, and the sized `vector` and `matrix` take it on the compiled path only if it extends `Number` and `MultiplicativeRing[\T\]`.** At such a type `array1` and `array2` give a plain array (F-229, their choice of a vector or a matrix at eight of the number types). At a call of `vector` or `matrix` the compiled checker names only the first conjunct of their bound (F-151) that the type does not meet, `Number` first: 'The static argument CC64 does not satisfy the corresponding bound Number.'; at a written type such as `Vector[\CC64,4\]` it names each. Both extended, the type must declare `getter one()`, `opr TIMES(self, other: T)` and `opr ^(self, other: AnyIntegral)` (`Library/FortressLibrary.fsi:284-288`), and `opr +` (`:272`); `zero` and both `-` have defaults. A missing `^` is refused on both paths: walk 'Object CC64 does not define an abstract method declared in type MultiplicativeRing', compiled 'The inherited abstract method ^(...) from the trait MultiplicativeRing[\CC64\]'. `AnyIntegral` declares no `<=` and no `-` (`:476-478`), so the compiled checker refuses a `^` whose body compares or subtracts on its exponent, 'Could not check call to operator <=', which walk runs; a `typecase` on the exponent passes, as the library's `QQ` `^` does (`Library/FortressLibrary.fss:710-713`). Walk checks neither conjunct at these factories (R-1467, R-53). Once built, a `Vector` and a `Matrix` at such a type are constructed, written and read on both paths, and `Vector`'s `+` raises `CastError` on both (R-1356). Evidence: observed in runs at `13e683a145` of `explorations/cc64-stress/probes/*.fss`: the compile of each type short of the bound exits 255 with the messages quoted, and `VectorNumberRing.fss` compiles, exit 0. Detail: `cc64-stress/REPORT.md`, "2. What CC64 had to extend, per container".

Now:

- F-510 **The plain array factories `array`, `array1` and `array2` take a program's own value object as element type with no trait declared, and the sized `vector` and `matrix` take it on the compiled path only if it extends `Number` and `MultiplicativeRing[\T\]`.** At such a type `array1` and `array2` give a plain array (F-229, their choice of a vector or a matrix at the number types). At a call of `vector` or `matrix` the compiled checker names only the first conjunct of their bound (F-151) that the type does not meet, `Number` first: 'The static argument CC64 does not satisfy the corresponding bound Number.'; at a written type such as `Vector[\CC64,4\]` it names each. Both extended, the type must declare `getter one()`, `opr TIMES(self, other: T)` and `opr ^(self, other: AnyIntegral)` (`Library/FortressLibrary.fsi:286-290`), and `opr +` (`:274`); `zero` and both `-` have defaults. A missing `^` is refused on both paths: walk 'Object CC64 does not define an abstract method declared in type MultiplicativeRing', compiled 'The inherited abstract method ^(...) from the trait MultiplicativeRing[\CC64\]'. `AnyIntegral` declares no `<=` and no `-` (`:490-492`), so the compiled checker refuses a `^` whose body compares or subtracts on its exponent, 'Could not check call to operator <=', which walk runs; a `typecase` on the exponent passes, as the library's `QQ` `^` does (`Library/FortressLibrary.fss:721-724`). Walk checks neither conjunct at these factories (R-1467, R-53). Once built, a `Vector` and a `Matrix` at such a type are constructed, written and read on both paths, and `Vector`'s `+` raises `CastError` on both (R-1356). Evidence: observed in runs at `13e683a145` of `explorations/cc64-stress/probes/*.fss`: the compile of each type short of the bound exits 255 with the messages quoted, and `VectorNumberRing.fss` compiles, exit 0. Detail: `cc64-stress/REPORT.md`, "2. What CC64 had to extend, per container".

History blocks of the range:

- Written by the gather: 2026-12-22 16:30Z · rewritten · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md`, "2. Defects of the change, fixed" · by climb batch 42d gather: climb batch 42d's rung I2, its record's facts: the 8- and 16-bit types into RR64 (R-1565 fixed), the prelude's checked shift, averages, constants and pairs carried, the four types' vectors and the chapters (cites [S10], [S11])
- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in FortressLibrary.fsi, FortressLibrary.fss

Report sections that the entry cites: [S105] `cc64-stress/REPORT.md`, "2. What CC64 had to extend, per container".

## F-512, changed

- Size: at the base 1393 characters; at the landing 1393 characters; now 1393 characters, over 600.
- Section now: "Execution model".

At the base:

- F-512 **In microGPT's compiled step every call of the library's bounds check `offset` comes from a subscript in the programs' vocabularies; the library's matrix product reads by `get` and makes none.** `Matrix.mul`'s leaf and the library's element-wise closures read by the 0-based `get`, which checks nothing (`Library/FortressLibrary.fss:2554`, the team's "0-based non-bounds-checked indexing"), so a read of the product makes one check, the JVM's range check of the store, and a subscript `a[i]` or `m[i,j]`, which runs `get(offset(i))` (`:2542`), makes two. A step makes 114,489 calls in C5, over 99 % at lines of `explorations/run-c5/fable/lib/ArrayAlgebra.fss`, and 39,785 in C4, at lines of `explorations/run-c4/src/FlatArrays.fss`, against the product's 438,384 and 496,752 reads (F-499); about 67,600 of C5's calls and 7,200 of C4's are of the rank-2 `offset`. Under slice 3's Java product (F-500) C5 makes 104,169. Limits: counted on the scratch floor F1 (F-497), one pair of runs a program; the sites from one call in 97, sampled. The counter is a measuring device, not a way to build: a scratch class-loader hook that counts the calls of the library's `offset` and changes no value (`perf-probes/sized-bounds/sized-kernels.patch`, `sites.py`). Evidence: measured, two runs of different step counts differenced. Detail: `perf-probes/sized-bounds/REPORT.md`, "Where `offset` runs".

Now:

- F-512 **In microGPT's compiled step every call of the library's bounds check `offset` comes from a subscript in the programs' vocabularies; the library's matrix product reads by `get` and makes none.** `Matrix.mul`'s leaf and the library's element-wise closures read by the 0-based `get`, which checks nothing (`Library/FortressLibrary.fss:2606`, the team's "0-based non-bounds-checked indexing"), so a read of the product makes one check, the JVM's range check of the store, and a subscript `a[i]` or `m[i,j]`, which runs `get(offset(i))` (`:2594`), makes two. A step makes 114,489 calls in C5, over 99 % at lines of `explorations/run-c5/fable/lib/ArrayAlgebra.fss`, and 39,785 in C4, at lines of `explorations/run-c4/src/FlatArrays.fss`, against the product's 438,384 and 496,752 reads (F-499); about 67,600 of C5's calls and 7,200 of C4's are of the rank-2 `offset`. Under slice 3's Java product (F-500) C5 makes 104,169. Limits: counted on the scratch floor F1 (F-497), one pair of runs a program; the sites from one call in 97, sampled. The counter is a measuring device, not a way to build: a scratch class-loader hook that counts the calls of the library's `offset` and changes no value (`perf-probes/sized-bounds/sized-kernels.patch`, `sites.py`). Evidence: measured, two runs of different step counts differenced. Detail: `perf-probes/sized-bounds/REPORT.md`, "Where `offset` runs".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in FortressLibrary.fss

Report sections that the entry cites: [S106] `perf-probes/sized-bounds/REPORT.md`, "Where `offset` runs".

## F-513, changed

- Size: at the base 2738 characters; at the landing 2738 characters; now 2738 characters, over 600.
- Section now: "Execution model".

At the base:

- F-513 **On the compiled path C2 inlines the library's `offset` at every compiled subscript of microGPT's C5, and the rank-2 check costs by the size and the depth that it brings into the compile, not by its own instructions.** Each comparison of the chain `0 <= c < s` is a call of the library's operator on two `ZZ32` boxes that answers a `Boolean` box, and `ZZ32`'s `<=` is `NOT (b < self)` (`Library/FortressLibrary.fss:929-933`), so one chain is five Boolean-valued calls, each Boolean made by `FBoolean.make` through a method handle (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FBoolean.java:20-22`). Under one inlined rank-2 `offset`, C2 inlines 358 calls with the test and 76 without. At `ArrayAlgebra.fss:61`, C5's block product, whose closure makes 43 % of the step's calls of `offset`, the two checks push the compile past C2's node cutoff, so the store's `get`, the arithmetic, the transaction test and the index tuple stay calls, and the closure is too large to inline into its loop. At every rank-2 site the two `<=` Booleans are made 20 frames down, past the inlining depth (F-302), and escape. So C5 on slice 3's Java product allocates 19.4 MB a step with the test and 14.7 MB without. Removing the test's lines (O) is not an upper bound on the check's cost: without them line 61's closure is inlined into its loop, whose compile then meets the cutoff in turn, and plain `<` tests (F-514) took 0.29 to 0.31 ms more off C5's step than O on that floor, 6 of 7 rounds. O took 0.98 ms (17 %) off C5's step on the Java product in one boot and 0.58 ms (10 %) in another, every round in each, and 1.27 ms (18 %) on slice H's leaf; C4's step moved within the spread. A figure per call, such as about 15 ns, divides the step's difference by the calls; the cost is not spread over them. Limits: the inlining evidence is C5's alone, one run a variant, on the Java product and on slice H's leaf with plain access and `int` counters, JDK 25.0.5; the cutoff (`NodeCountInliningCutoff`, not settable in this product JDK) and its value are HotSpot's source's; the time of the cutoff and of the escaped Booleans is not separated (inferred). Evidence: measured on the scratch floor F1 (F-497): `-XX:+LogCompilation` read by `lcsum.py` and `lctree.py`, JFR's allocation samples by `jfralloc.py`, paired timings in 7 rounds at one thread, on 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), JDK 25.0.5, boots 2026-12-12 02:08:46 (the sized-bounds probe) and 14:25:05 (the offset-cost probe), so the two boots' timings are not set beside each other. Detail: `perf-probes/offset-cost/REPORT.md`, "2. Why the rank-2 check costs: the evidence, by kind" and "4. The numbers"; `perf-probes/sized-bounds/REPORT.md`, "The numbers".

Now:

- F-513 **On the compiled path C2 inlines the library's `offset` at every compiled subscript of microGPT's C5, and the rank-2 check costs by the size and the depth that it brings into the compile, not by its own instructions.** Each comparison of the chain `0 <= c < s` is a call of the library's operator on two `ZZ32` boxes that answers a `Boolean` box, and `ZZ32`'s `<=` is `NOT (b < self)` (`Library/FortressLibrary.fss:944-948`), so one chain is five Boolean-valued calls, each Boolean made by `FBoolean.make` through a method handle (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FBoolean.java:20-22`). Under one inlined rank-2 `offset`, C2 inlines 358 calls with the test and 76 without. At `ArrayAlgebra.fss:61`, C5's block product, whose closure makes 43 % of the step's calls of `offset`, the two checks push the compile past C2's node cutoff, so the store's `get`, the arithmetic, the transaction test and the index tuple stay calls, and the closure is too large to inline into its loop. At every rank-2 site the two `<=` Booleans are made 20 frames down, past the inlining depth (F-302), and escape. So C5 on slice 3's Java product allocates 19.4 MB a step with the test and 14.7 MB without. Removing the test's lines (O) is not an upper bound on the check's cost: without them line 61's closure is inlined into its loop, whose compile then meets the cutoff in turn, and plain `<` tests (F-514) took 0.29 to 0.31 ms more off C5's step than O on that floor, 6 of 7 rounds. O took 0.98 ms (17 %) off C5's step on the Java product in one boot and 0.58 ms (10 %) in another, every round in each, and 1.27 ms (18 %) on slice H's leaf; C4's step moved within the spread. A figure per call, such as about 15 ns, divides the step's difference by the calls; the cost is not spread over them. Limits: the inlining evidence is C5's alone, one run a variant, on the Java product and on slice H's leaf with plain access and `int` counters, JDK 25.0.5; the cutoff (`NodeCountInliningCutoff`, not settable in this product JDK) and its value are HotSpot's source's; the time of the cutoff and of the escaped Booleans is not separated (inferred). Evidence: measured on the scratch floor F1 (F-497): `-XX:+LogCompilation` read by `lcsum.py` and `lctree.py`, JFR's allocation samples by `jfralloc.py`, paired timings in 7 rounds at one thread, on 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), JDK 25.0.5, boots 2026-12-12 02:08:46 (the sized-bounds probe) and 14:25:05 (the offset-cost probe), so the two boots' timings are not set beside each other. Detail: `perf-probes/offset-cost/REPORT.md`, "2. Why the rank-2 check costs: the evidence, by kind" and "4. The numbers"; `perf-probes/sized-bounds/REPORT.md`, "The numbers".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in FortressLibrary.fss

Report sections that the entry cites: [S107] `perf-probes/offset-cost/REPORT.md`, "2. Why the rank-2 check costs: the evidence, by kind"; [S108] `perf-probes/sized-bounds/REPORT.md`, "The numbers".

## F-519, changed

- Size: at the base 3807 characters; at the landing 3492 characters; now 3492 characters, over 600.
- Section now: "Execution model".

At the base:

- F-519 **The built-in types' machine representations are written in eleven places of the compiled path, each a partial copy.** The first five: `compiler/optimization/Unbox.java:19-250`, the team's table by type, which no code calls (F-502, the team's traces of unboxing); `NamingCzar.payloadObjects` (`compiler/NamingCzar.java:638-656`), each payload object's payload class and JVM type; `NamingCzar.specialFortressDescriptors` and `specialFortressTypes` (`compiler/NamingCzar.java:557-626`), each type's box class, for descriptors; `FortressMethodAdapter.initializeTables` (`compiler/nativeInterface/FortressMethodAdapter.java:170-199`), each box class's `getValue` and `make` descriptors, for the native wrappers, under the team's comment "If you change these, you may also need to change items in file NamingCzar.java"; and `NumeralCoercionFold.REPRESENTATION` (`compiler/codegen/NumeralCoercionFold.java:61-71`, with its api-name set `LIBRARY_APIS` at `:57-58`), each built-in type's Java class, for the numeral fold. Six more: the run time's own maps, `specialFortressDescriptors` and `specialFortressTypes` keyed by strings (`runtimeSystem/Naming.java:276-323`), which the loader reads (`Naming.javaDescForTaggedFortressType`, `:369-377`; `InstantiationMap.java:388`; `InstantiatingClassloader.java:2428`, `:2472`, `:2525`), under the comment "This code is duplicated, mostly, in runtime Naming.java" (`NamingCzar.java:589-591`); the numeral emitters `CodeGen.forIntLiteralExpr` (`compiler/codegen/CodeGen.java:5841-5901`) and `forFloatLiteralExpr` (`:3234-3261`), chains on the type's bare name from `numeralTarget` (`:5792-5799`, which reads `getText()` and ignores the api), with their box classes from NamingCzar's constant pairs `internalFortressXX` and `descFortressXX` (`NamingCzar.java:193-227`); `CodeGen.NUMBER_CONVERSIONS` (`:9864-9872`), a type name's `FZZ` getter and payload descriptor, read by `convertNumber` (`:9881-9896`); the literal and condition boxes written inline (`Boolean` at `:5913`, `:5761`, `:8415`; `Char` at `:7092`; `JavaString` at `:7103`; void at `:8392`, `:3501`; a size's `ZZ32` at `:9410`; 33 uses of the box-class constants outside NamingCzar in all); the loader's size box, `FZZ32.make(I)` and `makeSize` by a literal class name (`runtimeSystem/MethodInstantiater.java:236-247`); and the foreign-type tables from a Java type to a Fortress type for native bindings, `specialForeignJavaTranslations` (`NamingCzar.java:416-462`, the prelude) and `oneLibraryForeignJavaTranslations` (`:468-497`), with two descriptor chains (`:330-347`, `:384-388`) that write the six `…WithSpecialCompilerHack…` helper names once for each library (`:367-389`, `:499-510`). None of the ten live places reads another and nothing checks them against each other, so a change of a built-in type's representation must change each of them. Two copies already disagree: the run time's maps have no `CompilerBuiltin$NN32` or `$NN64` row where NamingCzar enters the prelude's `NN32` and `NN64` (`NamingCzar.java:600-606`), and they have `CompilerBuiltin$Vector` (`Naming.java:294-306`), which NamingCzar lacks; no run shows an effect. The numeral emitters read a type by its bare name where `payloadObjects` checks its api (`inSelectedLibrary`, `NamingCzar.java:662-665`). These are the copies that the representation design for P-192, the rule of representations by type, replaces by one table that all of them read; P-193 refuses a new one. Evidence: read in the code at `6c7b36080f`, by a grep of each name, which finds no caller of `Unbox` under `ProjectFortress/src/`; no run shows it. Detail: `representation-design/01-table-and-codegen.md`, section 2.5; the eleven places, `reviews/compiler-architecture-review-2026-12-14.md`, "1.1 A type's JVM representation and its box: 11 places".

Now:

- F-519 **The built-in types' machine representations are written in twelve places of the compiled path, each a partial copy.** The first five: `compiler/optimization/Unbox.java:19-250`, the team's table by type, which no code calls (F-502, the team's traces of unboxing); `NamingCzar.payloadObjects` (`compiler/NamingCzar.java:654-676`), each payload object's payload class and JVM type, twelve of the one library's types with a JVM primitive, `ZZ8`, `ZZ16`, `NN8` and `NN16` at `I` among them; `NamingCzar.specialFortressDescriptors` and `specialFortressTypes` (`:572-642`), each type's box class, for descriptors; `FortressMethodAdapter.initializeTables` (`compiler/nativeInterface/FortressMethodAdapter.java:171-204`), each box class's `getValue` and `make` descriptors, for the native wrappers; and `NumeralCoercionFold.REPRESENTATION` (`compiler/codegen/NumeralCoercionFold.java:61-75`), each built-in type's Java class, for the numeral fold. Seven more: the run time's own maps, keyed by strings (`runtimeSystem/Naming.java:321-376`), which the loader reads (`Naming.javaDescForTaggedFortressType`, `:418`); the numeral emitters `CodeGen.forIntLiteralExpr` (`compiler/codegen/CodeGen.java:5835`) and `forFloatLiteralExpr` (`:3259`), chains on the type's bare name from `numeralTarget` (`:5786`), with their box classes from NamingCzar's constant pairs (`NamingCzar.java:207-245`); `CodeGen.NUMBER_CONVERSIONS` (`:9825-9837`), read by `convertNumber`; the literal and condition boxes written inline (`Boolean` at `:5755`, `:5912`, `:8429`; `Char` at `:7103`; `JavaString` at `:7114`; void at `:3526`, `:8406`; a size's `ZZ32` at `:9362`); the loader's size box, `FZZ32.make(I)` and `makeSize` by a literal class name (`runtimeSystem/MethodInstantiater.java:221-233`); the foreign-type tables from a Java type to a Fortress type for native bindings (`NamingCzar.java:424-463`, the prelude; `:481-504`, the one library) with the readings of the fourteen `…WithSpecialCompilerHack…` transfer helpers, written in two descriptor chains (`:385-407`, `:507-522`) and in the rewriter (`compiler/BuiltinPrimitiveRewriter.java:174-207`); and the checker's `NumeralConversion` (`scala_src/typechecker/CoercionOracle.scala:550-685`), a set of number types by bare name and which of them the code generator writes as a signed JVM constant. None of the eleven live places reads another and nothing checks them against each other, so a change of a built-in type's representation must change each of them. Two copies already disagree: the run time's maps have no `CompilerBuiltin$NN32` or `$NN64` row where NamingCzar enters the prelude's `NN32` and `NN64`, and they have `CompilerBuiltin$Vector`, which NamingCzar lacks; no run shows an effect. The numeral emitters read a type by its bare name where `payloadObjects` checks its api (`inSelectedLibrary`, `NamingCzar.java:682`). Walk has a copy of its own beside them, `StaticNativeApp.javaFor` (`interpreter/glue/StaticNativeApp.java:60`). These are the copies that the representation design for P-192, the rule of representations by type, replaces by one table that all of them read; P-193 refuses a new one. Evidence: read in the code of `8d7128af67`; no run shows it. Detail: `representation-design/01-table-and-codegen.md`, section 2.5; `reviews/representation-design-types-2026-12-22.md`, "5. The corrections made"; the first eleven, `reviews/compiler-architecture-review-2026-12-14.md`, "1.1 A type's JVM representation and its box: 11 places".

History blocks of the range:

- Written by worker: 2026-12-22 11:23Z · rewritten · from `explorations/reviews/representation-design-types-2026-12-22.md`, "4.1 Corrections of the documents" · by worker: twelve places: the checker's list of number types counted, the 8- and 16-bit types and the transfer helpers added, the lines read again at 8d7128af67 (cites [S109])

Report sections that the entry cites: [S110] `reviews/representation-design-types-2026-12-22.md`, "5. The corrections made"; [S111] `reviews/compiler-architecture-review-2026-12-14.md`, "1.1 A type's JVM representation and its box: 11 places".

## F-521, changed

- Size: at the base 3588 characters; at the landing 3842 characters; now 3842 characters, over 600.
- Section now: "Execution model".

At the base:

- F-521 **The compiled path writes every class at class-file version 69, and computes each stack-map frame from a registry of class headers that loads no class; no class falls back to the old verifier.** The version is the one constant `JVM_BYTECODE_VERSION = Opcodes.V25` (`runtimeSystem/InstantiatingClassloader.java:78`), which the code generator's and the class loader's writers read. The one answer to a join is `FortressClassWriter.getCommonSuperClass` (`compiler/codegen/ManglingClassWriter.java:269-288`): ASM's rule over headers read from the class under construction, every class that a Fortress class writer in the same JVM has begun, the class's file (the jar being written, the bytecode cache's jar of its component, the class path), or, for a stamped name, its template's header put through the loader's `Instantiater`; a name that none holds answers `java/lang/Object`. At compile, each class of a jar is held until the jar closes, and its frames are computed again then. From class-file version 53 the JVM refuses a write of a `static final` field outside `<clinit>`, where at 51 and 52 the same classes load; so each numeral place's field is written in `<clinit>` alone (F-347, a numeral place's one value). The native wrappers take the version of the class that they wrap (F-525). A frame that the verifier refuses is a `VerifyError` at load: at 69 there is no fallback, and JDK 25 has no option that turns the fallback off (`java -XX:-FailOverToOldVerifier -version` answers "Unrecognized VM option 'FailOverToOldVerifier'"). A raise past 71 also needs the loader's ASM replaced (R-1483). Limits: a join with an arrow, tuple or union class that the loader makes and that no writer has begun answers `Object` (the probe's fixed rules for them, F-537, are not in the code); `testSystem` and `testSpecData` were not run on it; the CC64 stress programs and the three quick checks were, at `2350a5d511` and at rung K1's `dd28658a3a`, with no "Fail over" line and no `VerifyError`, `CC64MandelbrotStored` stamping 887 classes (`compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "3. The byte oracle"). The choice a later worker would get wrong: a new writer of the compiled path that computes frames must be a `ManglingClassWriter` or a `CodeGenClassWriter`, never a plain ASM `ClassWriter` with `COMPUTE_FRAMES`, whose answer loads both classes; a value that a method other than `<clinit>` fills cannot go in a `static final` field. The change names no library code and gives every program the same effect. Evidence: `StackMapJoinJUTest` (red on the base, green on the patch); on the patch's code, `testFast`'s five tracks with 0 failures, 72 of 72 atomic runs, step 7's 408 of 408, microGPT's 3 compiled quick checks, 0 "Fail over" lines in 1,787 JVMs' verifier logs, and two cold compiles of the one library's fourteen jars (3,321 entries) and of the prelude's five (583) equal; observed at `059a990bb5` plus the patch, whose implementation is `cc98657cc4`'s, on JDK 25.0.5.1; the `static final` boundary observed in the frames probe's runs at `059a990bb5` on JDK 25.0.5.1, on two compiled tests at 51, 52 and 53 and two library tests at 53; the option's refusal by a command run on JDK 25.0.5.1. Detail: `compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why"; `perf-probes/frames-probe/REPORT.md`, "The patch, finished"; the version boundary, `perf-probes/frames-probe/raise-69/REPORT.md`, "4. The version boundary: 51 and 52 pass, 53 fails"; the option, `reviews/verifier-class-version-dossier-2026-12-14.md`, "3.2 The mechanics".

Now:

- F-521 **The compiled path writes every class at class-file version 69, and computes each stack-map frame from a registry of class headers that loads no class; no class falls back to the old verifier.** The version is the one constant `JVM_BYTECODE_VERSION = Opcodes.V25` (`runtimeSystem/InstantiatingClassloader.java:78`), which the code generator's and the class loader's writers read. The one answer to a join is `FortressClassWriter.getCommonSuperClass` (`compiler/codegen/ManglingClassWriter.java:269-288`): ASM's rule over headers read from the class under construction, every class that a Fortress class writer in the same JVM has begun, the class's file (the jar being written, the bytecode cache's jar of its component, the class path), or, for a stamped name, its template's header put through the loader's `Instantiater`; a name that none holds answers `java/lang/Object`. So a component's frames depend on whether the jar of a component that it imports lies in `bytecode_cache` when it compiles, and compiled before its import or after it, one program gets two class files, which run alike (R-1610; observed at `e95e207f4e`). At compile, each class of a jar is held until the jar closes, and its frames are computed again then. From class-file version 53 the JVM refuses a write of a `static final` field outside `<clinit>`, where at 51 and 52 the same classes load; so each numeral place's field is written in `<clinit>` alone (F-347, a numeral place's one value). The native wrappers take the version of the class that they wrap (F-525). A frame that the verifier refuses is a `VerifyError` at load: at 69 there is no fallback, and JDK 25 has no option that turns the fallback off (`java -XX:-FailOverToOldVerifier -version` answers "Unrecognized VM option 'FailOverToOldVerifier'"). A raise past 71 also needs the loader's ASM replaced (R-1483). Limits: a join with an arrow, tuple or union class that the loader makes and that no writer has begun answers `Object` (the probe's fixed rules for them, F-537, are not in the code); `testSystem` and `testSpecData` were not run on it; the CC64 stress programs and the three quick checks were, at `2350a5d511` and at rung K1's `dd28658a3a`, with no "Fail over" line and no `VerifyError`, `CC64MandelbrotStored` stamping 887 classes (`compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "3. The byte oracle"). The choice a later worker would get wrong: a new writer of the compiled path that computes frames must be a `ManglingClassWriter` or a `CodeGenClassWriter`, never a plain ASM `ClassWriter` with `COMPUTE_FRAMES`, whose answer loads both classes; a value that a method other than `<clinit>` fills cannot go in a `static final` field. The change names no library code and gives every program the same effect. Evidence: `StackMapJoinJUTest` (red on the base, green on the patch); on the patch's code, `testFast`'s five tracks with 0 failures, 72 of 72 atomic runs, step 7's 408 of 408, microGPT's 3 compiled quick checks, 0 "Fail over" lines in 1,787 JVMs' verifier logs, and two cold compiles of the one library's fourteen jars (3,321 entries) and of the prelude's five (583) equal; observed at `059a990bb5` plus the patch, whose implementation is `cc98657cc4`'s, on JDK 25.0.5.1; the `static final` boundary observed in the frames probe's runs at `059a990bb5` on JDK 25.0.5.1, on two compiled tests at 51, 52 and 53 and two library tests at 53; the option's refusal by a command run on JDK 25.0.5.1. Detail: `compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why"; `perf-probes/frames-probe/REPORT.md`, "The patch, finished"; the version boundary, `perf-probes/frames-probe/raise-69/REPORT.md`, "4. The version boundary: 51 and 52 pass, 53 fails"; the option, `reviews/verifier-class-version-dossier-2026-12-14.md`, "3.2 The mechanics".

History blocks of the range:

- Written by the disk-cache probe: 2026-12-22 09:32Z · rewritten · from `explorations/reviews/disk-caches-2026-12-22/REPORT.md`, "3.1 The class files" · commit `0ded4ecc7` · by the disk-cache probe: the registry's read of another component's jar makes the frames depend on the caches (cites [S29])

Report sections that the entry cites: [S112] `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "3. The byte oracle"; [S113] `compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why"; [S114] `perf-probes/frames-probe/REPORT.md`, "The patch, finished"; [S115] `perf-probes/frames-probe/raise-69/REPORT.md`, "4. The version boundary: 51 and 52 pass, 53 fails"; [S116] `reviews/verifier-class-version-dossier-2026-12-14.md`, "3.2 The mechanics".

## F-523, changed

- Size: at the base 1882 characters; at the landing 1882 characters; now 1882 characters, over 600.
- Section now: "The specification and the repository's lineage".

At the base:

- F-523 **The specification's "a program must not read values that were never written" has stood unchanged from the 1.0 alpha of 2006-09-19 through the Working Draft of 2011, while its arrays chapter makes the initialisation of an element before its first read the programmer's duty.** The sentence is in the memory model's principles, whose subject is a program that breaks the memory model, and goes on "When a program fails, it must fail gracefully by throwing an exception" (`Specification/basic/memory-model.tex:41-43`). The arrays chapter says "The programmer must also assure that an element is initialized before it is first read", with the footnote "The present implementation signals a fatal error in case of duplicate initialization, or if an uninitialized element is read" (`advanced/parallelism-locality/arrays-distributed.tex:71`): it calls the raise the implementation of its day and requires no check; `init`'s comment in `Library/FortressLibrary.fsi:1654-1658` repeats it. These arrays texts first appear in 1.0 of 2008-03-31. The specification gives no type a default or zero value. Today's raise on both paths is an error that no `catch` takes; whether such a read raises at all is the curator's to decide (R-1478). The choice a later worker would get wrong: dating the sentence by the repository's LaTeX, whose first commit (`0f49d86983`, 2009-11-06) is an import, or reading the specification as requiring a check of every read. Evidence: read, in the `pdftotext -layout` text of `Specification-history/fortress.1.0alpha.pdf` (lines 7017-7019), `fortress.1.0beta.pdf` (7462-7464) and `Specification-1.0-frozen/fortress.1.0.pdf` (4685-4687; the arrays texts at 5337-5344 and 6324-6326), and in `Specification-1.0-frozen/basic/memory-model.tex:42`; the authors of the chapters are not recorded. Detail: `reviews/uninit-read-peers-2026-12-14.md`, sections 3 and 7.

Now:

- F-523 **The specification's "a program must not read values that were never written" has stood unchanged from the 1.0 alpha of 2006-09-19 through the Working Draft of 2011, while its arrays chapter makes the initialisation of an element before its first read the programmer's duty.** The sentence is in the memory model's principles, whose subject is a program that breaks the memory model, and goes on "When a program fails, it must fail gracefully by throwing an exception" (`Specification/basic/memory-model.tex:41-43`). The arrays chapter says "The programmer must also assure that an element is initialized before it is first read", with the footnote "The present implementation signals a fatal error in case of duplicate initialization, or if an uninitialized element is read" (`advanced/parallelism-locality/arrays-distributed.tex:71`): it calls the raise the implementation of its day and requires no check; `init`'s comment in `Library/FortressLibrary.fsi:1707-1711` repeats it. These arrays texts first appear in 1.0 of 2008-03-31. The specification gives no type a default or zero value. Today's raise on both paths is an error that no `catch` takes; whether such a read raises at all is the curator's to decide (R-1478). The choice a later worker would get wrong: dating the sentence by the repository's LaTeX, whose first commit (`0f49d86983`, 2009-11-06) is an import, or reading the specification as requiring a check of every read. Evidence: read, in the `pdftotext -layout` text of `Specification-history/fortress.1.0alpha.pdf` (lines 7017-7019), `fortress.1.0beta.pdf` (7462-7464) and `Specification-1.0-frozen/fortress.1.0.pdf` (4685-4687; the arrays texts at 5337-5344 and 6324-6326), and in `Specification-1.0-frozen/basic/memory-model.tex:42`; the authors of the chapters are not recorded. Detail: `reviews/uninit-read-peers-2026-12-14.md`, sections 3 and 7.

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in FortressLibrary.fsi

## F-547, changed

- Size: at the base 4984 characters; at the landing 6564 characters; now 6564 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-547 **Each size condition and equation of a `where` clause is computed exactly wherever its sizes are numerals, by one evaluator that the compiled checker and walk share (`nodes_util/SizeConditions.java`), and the class loader refuses an instance whose type's condition fails.** The checker decides at a call whose static arguments it infers or that writes them (a constructor's written call as its type's use), at a type's use and at every coercion; a condition open at a call or a coercion is met only where a clause around it states the same condition (a worker's default, the curator's to decide), and at a type's use it is left to the instance. At a written call the checker decides a function's, a functional method's or a dotted method's condition on the instantiated arrow (`STypesUtil.staticInstantiation`, `staticInstantiationForApp`; `Functionals.unmetCondition`), whose `where` clause keeps its comparisons of sizes only where the written call asks it (`STypesUtil.clearStaticParams`, `keepConditions`): `g[\1\]()` for `g[\nat n\](): ZZ32 where { n > 1 }` is refused, 'is not applicable: its where clause requires 1 > 1.'. A written constructor call leaves its object's condition to the use of its type; that an inferred one decides it at the call is the gap R-1585 (below). The default for an open condition holds at a written call too, so `h2[\nat m\]() = g[\m\]()`, `g[\m\]()` under `where { m > 2 }` and `g[\m + 2\]()` are refused, 'm > 1, which nothing here states', where walk runs them. Walk decides at each instance and forms no member whose condition fails there, nor counts it among its name's overloads. The class loader reads a type's conditions from their postfix spelling in the template's translation data by one reader, `Naming.readPostfix` (`runtimeSystem/Naming.java:1431-1453`), whose operators are those that `Naming.sizeOp` computes and whose comparisons those that `Naming.sizeCompare` decides, the functions that the shared evaluator calls; `NamingCzar` writes the spelling into entries that each hold a size's value, its spelling and its shown form (`PostfixSize`, `:1397-1419`), and `foldSize` spells a size and `refusedInstance` decides a condition through the reader; it also refuses an instance whose size is outside its kind (F-140, the range of a size). The loader's refusal is a `java.lang.Error` (a worker's default, its form the curator's to decide). The ASCII `<=` and `>=` parse in a `where` clause, and a size's exponent may be any bracketed size (a worker's default, the curator's to decide). Each such default is built and runs, and the curator's answer may change it. It builds P-151, the `where` forms built. Limits: a constraint on a `bool` parameter is decided by neither path (R-1538); the overloading check reads no condition (whether it waits, the curator's to decide); under walk a call of an inherited functional method that walk did not form at its instance, since its condition fails there, fails as no overload matching; a written reference passed as a value is not decided by the checker (R-1586); the compiled dispatch runs a declaration whose condition is false at the call (R-1587), and walk stops at a written call whose most specific declaration's condition is false though another applies (R-1588); the checker holds an object's condition as stated in its methods, not in its coercions (R-1584), and decides it at an inferred constructor call, not at a written one (R-1585). A condition and a size are shown by one display, `Naming.showSizeCondition` and `Naming.showSizeOp` (`runtimeSystem/Naming.java:1297-1306`), which `SizeConditions.show` and the loader call. The choices a later worker would get wrong: a traversal of a size's postfix spelling anywhere but `Naming`; and keeping the `where` clause in every `clearStaticParams`, which decides a written constructor call's object condition at the call and refuses `compiler_tests/SizeConditionsCompiled`. Tests: `tests/SizeConditionsWalk`, `SizeConditionComparisonsWalk`, `SizeConditionTypeLoadsWalk`, `SizeConditionMemberUnformedWalk`, `SizeConditionFunctionalMethodUnformedWalk` and the walk refusals beside them; `compiler_tests/SizeConditionsCompiled`, `SizeLoaderConditionCompiled`, `NatArithBeyondRun`, the `XXXSizeCondition*RefusedCompiled` files. Detail: the postfix reader, `compile-ladder/rung-runtime-size-decisions-once/REPORT.md`, section 3; `compile-ladder/rung-size-conditions-step-one/REPORT.md`, "1. What changed and why", "9. Programs run, old code against new" and "14. The drift check's places"; `compile-ladder/plan-43/probes/size-conditions/REPORT.md`, "What was built"; the member left out of its overload set and the one comparison function, `compile-ladder/rung-size-conditions-step-one/SKEPTIC.md`, "5. Findings and what the skeptic did"; the written call and the one display, `compile-ladder/rung-sizes-decided-once-more/REPORT.md`, sections 1 and 13, and the valid programs refused at a written call, its `SKEPTIC.md`, section 3.

Now:

- F-547 **Each size condition and equation of a `where` clause is computed exactly wherever its sizes are numerals, by one evaluator that the compiled checker and walk share (`nodes_util/SizeConditions.java`), and the class loader refuses an instance whose type's condition fails.** The checker decides at a call whose static arguments it infers or that writes them (an open condition at a constructor's call, inferred or written, as at its type's use), at a reference, at a type's use and at every coercion; a condition open at a call or a coercion is met only where a clause around it states the same condition (a worker's default, the curator's to decide), and at a type's use it is left to the instance. At a written call the checker decides a function's, a functional method's or a dotted method's condition on the instantiated arrow (`STypesUtil.staticInstantiation`, `staticInstantiationForApp`; `Functionals.unmetCondition`), whose `where` clause keeps its comparisons of sizes only where the written call asks it (`STypesUtil.clearStaticParams`, `keepConditions`): `g[\1\]()` for `g[\nat n\](): ZZ32 where { n > 1 }` is refused, 'is not applicable: its where clause requires 1 > 1.'. A constructor call, inferred or written, of an imported object too, decides its object's condition as a use of its type: a closed one at the call, an open one where the instance is made (`STypesUtil.isConstructor`, which reads the overloading's unambiguous name, since a function may share an object's name; `Functionals.unmetCondition`). A reference decides its declarations' conditions where it is made, its static arguments written or fixed by the arrow type that receives it, also where it is passed as a value (`Functionals.unmetAtReference`): `app(g[\0\])` is refused, and so is `h: Word[\0\] -> ZZ32 = halfWidth` for `halfWidth[\nat k\](x: Word[\k\]): ZZ32 where { k > 1 }`; a constructor's reference is a use of the object's type (`TypeWellFormedChecker`). An object's coercion is checked under the object's `where` clause, as its methods are (`Decls.liftedCoercionOwnerWhere`). The default for an open condition holds at a written call too, so `h2[\nat m\]() = g[\m\]()`, `g[\m\]()` under `where { m > 2 }` and `g[\m + 2\]()` are refused, 'm > 1, which nothing here states', where walk runs them. Walk decides at each instance and forms no member whose condition fails there, nor counts it among its name's overloads. The class loader reads a type's conditions from their postfix spelling in the template's translation data by one reader, `Naming.readPostfix` (`runtimeSystem/Naming.java:1479-1501`), whose operators are those that `Naming.sizeOp` computes and whose comparisons those that `Naming.sizeCompare` decides, the functions that the shared evaluator calls; `NamingCzar` writes the spelling into entries that each hold a size's value, its spelling and its shown form (`PostfixSize`, `:1445-1467`), and `foldSize` spells a size and `refusedInstance` decides a condition through the reader; it also refuses an instance whose size is outside its kind (F-140, the range of a size). The loader's refusal is a `java.lang.Error` (a worker's default, its form the curator's to decide). The ASCII `<=` and `>=` parse in a `where` clause, and a size's exponent may be any bracketed size (a worker's default, the curator's to decide). Each such default is built and runs, and the curator's answer may change it. It builds P-151, the `where` forms built. Limits: a constraint on a `bool` parameter is decided by neither path (R-1538); the overloading check reads no condition (whether it waits, the curator's to decide); under walk a call of an inherited functional method that walk did not form at its instance, since its condition fails there, fails as no overload matching; a written reference to an overloaded name is refused only where no declaration of the name meets its condition, so one that only a failing declaration fits compiles and dies (R-1632); the well-formedness check reads an object's coercion under the coercion's own clause alone, so a trait constraint of the object's clause does not hold there (R-1633); a written reference to a functional method of a generic trait is refused as a value (R-1634); the compiled dispatch runs a declaration whose condition is false at the call (R-1587), and walk stops at a written call whose most specific declaration's condition is false though another applies (R-1588). A condition and a size are shown by one display, `Naming.showSizeCondition` and `Naming.showSizeOp` (`runtimeSystem/Naming.java:1297-1306`), which `SizeConditions.show`, `ErrorMsgMaker` and the loader call; the loader's stamp shows an uncomputed size by its postfix spelling. The choices a later worker would get wrong: a traversal of a size's postfix spelling anywhere but `Naming`; keeping a constructor's `where` clause on the arrow of a written reference (`clearStaticParams`), which decides an open condition of the object where a variable bound to the reference is applied; and telling a constructor by the name that a call writes, which holds no api where the object is imported and which a function may share. Tests: `tests/SizeConditionsWalk`, `SizeConditionComparisonsWalk`, `SizeConditionTypeLoadsWalk`, `SizeConditionMemberUnformedWalk`, `SizeConditionFunctionalMethodUnformedWalk` and the walk refusals beside them; `compiler_tests/SizeConditionsCompiled`, `SizeLoaderConditionCompiled`, `NatArithBeyondRun`, `IntPowerNegativeExponentRun`, the `XXXSizeCondition*RefusedCompiled` files. Detail: the postfix reader, `compile-ladder/rung-runtime-size-decisions-once/REPORT.md`, section 3; `compile-ladder/rung-size-conditions-step-one/REPORT.md`, "1. What changed and why", "9. Programs run, old code against new" and "14. The drift check's places"; `compile-ladder/plan-43/probes/size-conditions/REPORT.md`, "What was built"; the member left out of its overload set and the one comparison function, `compile-ladder/rung-size-conditions-step-one/SKEPTIC.md`, "5. Findings and what the skeptic did"; the written call and the one display, `compile-ladder/rung-sizes-decided-once-more/REPORT.md`, sections 1 and 13, and the valid programs refused at a written call, its `SKEPTIC.md`, section 3; the constructor call, the reference, the object's coercion and the uncomputed size, `compile-ladder/rung-sizes-coercion-written-loader/REPORT.md`, "1. What changed and why", with the constructor told by its overloading, the inferred reference and the constructor's reference as landed, its `SKEPTIC.md`, "1. Findings, and what I did".

History blocks of the range:

- Written by the gather: 2026-12-22 16:19Z · rewritten · from `explorations/compile-ladder/rung-sizes-coercion-written-loader/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-sizes-coercion-written-loader/SKEPTIC.md`, "1. Findings, and what I did" · by climb batch 42d gather: climb batch 42d's rung Z4, its record's facts: an object's condition in its coercions, at a constructor call, at a reference (R-1584, R-1585, R-1586 fixed), the loader's refusal of an uncomputed size read as a value (R-1595 fixed) (cites [S15], [S16])
- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in Naming.java

Report sections that the entry cites: [S117] `compile-ladder/rung-size-conditions-step-one/REPORT.md`, "1. What changed and why"; [S118] `compile-ladder/plan-43/probes/size-conditions/REPORT.md`, "What was built"; [S119] `compile-ladder/rung-size-conditions-step-one/SKEPTIC.md`, "5. Findings and what the skeptic did"; [S15] `compile-ladder/rung-sizes-coercion-written-loader/REPORT.md`, "1. What changed and why"; [S120] `SKEPTIC.md`, "1. Findings, and what I did".

## F-549, changed

- Size: at the base 3516 characters; at the landing 3491 characters; now 3491 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-549 **Type aliases expand once, in the pre-type-checking desugaring that both paths run, so no later phase meets an alias in a component.** `compiler/TypeAliasExpander.java`, run from `PreTypeCheckDesugarer` for an api and for a component, expands each top-level alias, with or without static parameters (type, `nat`, `int`, `opr`), at every use; a component's alias declarations are dropped there and an api's kept as written, which its importers bind and expand, and which the checker's well-formedness check reads through the expander (`TypeAliasExpander.expanded`). It refuses a recursive alias, 'Recursive type alias: R', two overloads that differ only by an alias as one declaration twice, an alias that stands for no trait type where only a trait type may stand (an extends, excludes or comprises clause, a bound, a catch clause), 'Type alias InExtends stands for (ZZ32, ZZ32), which is not a trait type.', and an alias that shares its name with another type declaration of its component or api, 'Type Twice is already declared.'. The disambiguator, which runs before the expansion, reads an alias in an extends clause through the expander's one instantiation, `TypeAliasExpander.instance`, to gather inherited methods (`STypesUtil.uberInheritedMethods`). The checker's trait table, which looks a trait up by name across the unit and every api, skips an api's alias (`TraitTable.findDeclared`, `scala_src/typechecker/TraitTable.scala`; `one_library_tests/ExportTypeAliasSame`). An alias declared in a `where` clause of a trait, object, function or method is bound by the disambiguator (`compiler/disambiguator/LocalTypeAliasEnv.java`; `TypeDisambiguator.extendWhereAliases`) in its whole declaration but for a trait's or object's static parameters, extends and excludes clauses, as a trait's where-clause type variables are, expanded there and dropped from the clause, so `same[\T\](x: U): U where { type U = T }` runs on both paths; named in its own trait's extends clause it is undefined, 'H is undefined.', so that no where-clause variable enters an extends clause through an alias (`Specification/basic/traits.tex:182`); a function's where-clause type variable is not bound at all (R-1238). Limits: a where alias hides a type of its name, as a static parameter does, where the specification refuses the second declaration (R-1592); an alias with a `bool` parameter expands, and the compiled path then stops at the `bool` parameter, as it does without the alias (R-763, R-764). The choice a later worker would get wrong: looking for alias expansion in the checker or the code generator, where none is reached: the checker has no alias arm, its normalisation reading a trait type that named an alias as a trait (`scala_src/types/TypeAnalyzer.scala:713`, `walkTraitTypeInner`; an instrumented copy over the alias programs and the library met none, no test). Tests: `tests/TypeAliasExpansion`, `TypeAliasImported`, `TypeAliasRecursiveRefused`, `TypeAliasOverloadRefused`, `TypeAliasNotTraitRefused`, `TypeAliasDeclaredTwiceRefused`, `TypeAliasApiDeclaredTwiceRefused`. Detail: `compile-ladder/plan-42/probes/type-aliases/REPORT.md`, "The patch, finished"; `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why"; the extends clause, the non-trait alias and the name declared twice, `compile-ladder/rung-front-type-aliases/SKEPTIC.md`, "Findings and fixes"; the where clause's alias and the arm deleted, `compile-ladder/rung-front-alias-text-and-where/REPORT.md`, "What changed and why".

Now:

- F-549 **Type aliases expand once, in the pre-type-checking desugaring that both paths run, so no later phase meets an alias in a component.** `compiler/TypeAliasExpander.java`, run from `PreTypeCheckDesugarer` for an api and for a component, expands each top-level alias, with or without static parameters (type, `nat`, `int`, `opr`), at every use; a component's alias declarations are dropped there and an api's kept as written, which its importers bind and expand, and which the checker's well-formedness check reads through the expander (`TypeAliasExpander.expanded`). It refuses a recursive alias, 'Recursive type alias: R', two overloads that differ only by an alias as one declaration twice, and an alias that stands for no trait type where only a trait type may stand (an extends, excludes or comprises clause, a bound, a catch clause), 'Type alias InExtends stands for (ZZ32, ZZ32), which is not a trait type.'. The disambiguator, which runs before the expansion, refuses an alias that shares its name with another type of its reach (F-611), and reads an alias in an extends clause through the expander's one instantiation, `TypeAliasExpander.instance`, to gather inherited methods (`STypesUtil.uberInheritedMethods`). The checker's trait table, which looks a trait up by name across the unit and every api, skips an api's alias (`TraitTable.findDeclared`, `scala_src/typechecker/TraitTable.scala`; `one_library_tests/ExportTypeAliasSame`). An alias declared in a `where` clause of a trait, object, function or method is bound by the disambiguator (`compiler/disambiguator/LocalTypeAliasEnv.java`; `TypeDisambiguator.extendWhereAliases`) in its whole declaration but for a trait's or object's static parameters, extends and excludes clauses, as a trait's where-clause type variables are, expanded there and dropped from the clause, but for a trait's or object's own `where` clause, which keeps each alias, expanded, for the export check (`TypeAliasExpander.headerWhereClause`), so `same[\T\](x: U): U where { type U = T }` runs on both paths; named in its own trait's extends clause it is undefined, 'H is undefined.', so that no where-clause variable enters an extends clause through an alias (`Specification/basic/traits.tex:182`); a function's where-clause type variable is not bound at all (R-1238). Limits: an alias with a `bool` parameter expands, and the compiled path then stops at the `bool` parameter, as it does without the alias (R-763, R-764). The choice a later worker would get wrong: looking for alias expansion in the checker or the code generator, where none is reached: the checker has no alias arm, its normalisation reading a trait type that named an alias as a trait (`scala_src/types/TypeAnalyzer.scala:713`, `walkTraitTypeInner`; an instrumented copy over the alias programs and the library met none, no test). Tests: `tests/TypeAliasExpansion`, `TypeAliasImported`, `TypeAliasRecursiveRefused`, `TypeAliasOverloadRefused`, `TypeAliasNotTraitRefused`, `TypeAliasDeclaredTwiceRefused`, `TypeAliasApiDeclaredTwiceRefused`. Detail: `compile-ladder/plan-42/probes/type-aliases/REPORT.md`, "The patch, finished"; `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why"; the extends clause, the non-trait alias and the name declared twice, `compile-ladder/rung-front-type-aliases/SKEPTIC.md`, "Findings and fixes"; the where clause's alias and the arm deleted, `compile-ladder/rung-front-alias-text-and-where/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-22 16:31Z · rewritten · from `explorations/compile-ladder/rung-front-alias-export-third/REPORT.md`, "What changed and why" · from `explorations/compile-ladder/rung-front-alias-export-third/SKEPTIC.md`, "Finding 1: the scan stopped before a type on the next line (fb9cfff878)" · by climb batch 42d gather: climb batch 42d's rung A3, its record's facts: an exported alias compared by its scanned text (R-1590, R-1591 fixed), a static parameter or where alias named as a type of its reach refused (R-1592 fixed), an exported header's where clause compared (R-1593 fixed) (cites [S121], [S122])

Report sections that the entry cites: [S123] `compile-ladder/plan-42/probes/type-aliases/REPORT.md`, "The patch, finished"; [S124] `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why"; [S125] `compile-ladder/rung-front-type-aliases/SKEPTIC.md`, "Findings and fixes"; [S126] `compile-ladder/rung-front-alias-text-and-where/REPORT.md`, "What changed and why".

## F-550, changed

- Size: at the base 1652 characters; at the landing 2224 characters; now 2224 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-550 **A component that exports an api declares each of the api's type aliases again, the same, or both paths refuse it, in the desugaring before the checker.** The messages are the export check's: 'does not define all declarations ... Missing declarations: {type Count = ZZ64 at ...}' and 'are not matched ... Unmatched declarations: {(type Idx = ZZ32 at ..., due to a different declaration of the type alias)}' (`ExportChecker.checkTypeAliases`, called from `TypeAliasExpander`). The two declarations are compared as written, by their text, the names as the disambiguator resolved them (`ExportChecker.equalTypeAliases`), so a component's `type A = B` with `type B = ZZ32` does not satisfy an api's `type A = ZZ32` (`tests/ExportTypeAliasDiffers`). Limits: the comparison is of parsed declarations, not of scanned text, so a redundant parenthesis is accepted and one text naming two traits refused (R-1591); an alias of an array type is refused though declared the same (R-1590); the compiled check ignores an exported trait's or object's `where` clause (R-1593); walk checks nothing else of an api (R-841). The choice a later worker would get wrong: the refusal is an error before the checker, so it is in neither the checker's export stage nor the count stage's export column, where a library alias that differs would show as `#stopped`. Tests: `tests/ExportTypeAliasMissing`, `tests/ExportTypeAliasDiffers`, `one_library_tests/ExportTypeAliasSame`. Detail: `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why"; the comparison by the text, `compile-ladder/rung-front-alias-text-and-where/REPORT.md`, "What changed and why".

Now:

- F-550 **A component that exports an api declares each of the api's type aliases again, the same, or both paths refuse it, in the desugaring before the checker.** The messages are the export check's: 'does not define all declarations ... Missing declarations: {type Count = ZZ64 at ...}' and 'are not matched ... Unmatched declarations: {(type Idx = ZZ32 at ..., due to a different declaration of the type alias)}' (`ExportChecker.checkTypeAliases`, called from `TypeAliasExpander`). The two declarations are compared by their scanned text, read from each one's source after ASCII conversion, whitespace and comments free but for whether they break the line, up to the declaration's end (`ExportChecker.equalTypeAliases`, `ScannedText`, an operator's spelling from the parser's `PrecedenceMap`). So `type P = (ZZ32)` is not satisfied by `type P = ZZ32`, one text naming two traits is satisfied whatever each names, an alias of an array type declared the same is satisfied, `ZZ32 -> ZZ32` satisfies `ZZ32 → ZZ32`, and a component's `type A = B` with `type B = ZZ32` does not satisfy an api's `type A = ZZ32` (`tests/ExportTypeAliasDiffers`). Limits: a declaration whose file cannot be read stops the check, 'The text of the type alias X cannot be read for the export check.'; walk checks nothing else of an api (R-841). The choices a later worker would get wrong: comparing the parsed declarations, which have lost the parenthesis and resolved the names; ending the scan at the first line break, since a declaration goes on over a break around `=`, before its static parameters and before its static arguments; and the refusal is an error before the checker, so it is in neither the checker's export stage nor the count stage's export column, where a library alias that differs would show as `#stopped`. Tests: `tests/ExportTypeAliasMissing`, `tests/ExportTypeAliasDiffers`, `one_library_tests/ExportTypeAliasSame`. Detail: `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why"; the comparison by the scanned text, `compile-ladder/rung-front-alias-export-third/REPORT.md`, "What changed and why", and the declaration's end, its `SKEPTIC.md`, "Finding 1: the scan stopped before a type on the next line".

History blocks of the range:

- Written by the gather: 2026-12-22 16:31Z · rewritten · from `explorations/compile-ladder/rung-front-alias-export-third/REPORT.md`, "What changed and why" · from `explorations/compile-ladder/rung-front-alias-export-third/SKEPTIC.md`, "Finding 1: the scan stopped before a type on the next line (fb9cfff878)" · by climb batch 42d gather: climb batch 42d's rung A3, its record's facts: an exported alias compared by its scanned text (R-1590, R-1591 fixed), a static parameter or where alias named as a type of its reach refused (R-1592 fixed), an exported header's where clause compared (R-1593 fixed) (cites [S121], [S122])

Report sections that the entry cites: [S124] `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why"; [S121] `compile-ladder/rung-front-alias-export-third/REPORT.md`, "What changed and why"; [S127] `SKEPTIC.md`, "Finding 1: the scan stopped before a type on the next line".

## F-556, changed

- Size: at the base 2595 characters; at the landing 2595 characters; now 2595 characters, over 600.
- Section now: "Execution model".

At the base:

- F-556 **A coercion that the desugarer lifts is a top-level function named `coerce✎T`, the word `coerce`, the desugarer's mark U+270E and its type's name, which no program can spell.** The prefix is `NamingCzar.LIFTED_COERCION_PREFIX`, `COERCION_NAME + Naming.GENERATED` (`compiler/NamingCzar.java:116`; the mark, `runtimeSystem/Naming.java:215`, which the desugarer's temporaries also carry, `nodes_util/DesugarerUtil.java:131-133`); `NamingCzar.isLiftedCoercionName` is the one test of the prefix (`compiler/NamingCzar.java:1862-1864`); `NodeUtil.isLiftedCoercion`, which takes a function for a lifted coercion by that prefix alone (`nodes_util/NodeUtil.java:1546-1550`), the code generator (`compiler/codegen/CodeGen.java`, `numeralCoercionSiteDesc`, `isNumeralCoercionCall`, `numeralCoercionMethods`), the checker (`scala_src/typechecker/CoercionOracle.scala`, `numberUses`), walk (`interpreter/evaluator/values/Coercions.java`, `coercionTypes`) and the compiled overloading check, which checks only the names that `IdentifierUtil.validId` admits and takes a name with the prefix as a checked name too (`scala_src/typechecker/OverloadingChecker.scala`, `isDeclaredName`), call it; walk spells a lifted coercion's name as the prefix and the type's name in three members of `Coercions.java` outside the predicate, and a type's coercions are checked as an overloading on both paths: `object K` with `coerce(s: S)` and `coerce(t: T)`, `S` and `T` unrelated, is refused, 'Invalid overloading of coerce✎K in component ...'. No identifier holds U+270E (`parser/Identifier.rats:42-44` over `parser/Unicode.rats`; `Specification/basic/lexical-structure.tex`, word characters), so a program's own function named `coerce_X` is a plain function on walk and on both compiled libraries, and converts nothing. The compiled method of a lifted coercion and the fold's method carry the mark too: `coerce✎ZZ(FZZ32)`, `coerce✎ZZ№natural(FZZ, FZZ, FZZ)` in the prelude's jar. Test: `tests/OwnFunctionNamedLikeCoercionWalk` (walk), `tests/OwnFunctionNamedLikeCoercionIsNoCoercionWalk` (a refusal at load), `compiler/desugarer/NumeralCoercionFoldJUTest` (reads the constant), `compiler_tests/XXXCoercionTieUncovered` (the coercions' overloading refused on the compiled path). Detail: `compile-ladder/rung-lifted-coercion-name/REPORT.md`, "1. What changed and why"; the one predicate, `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why", step 2; the overloading check's reader and walk's silent form, `compile-ladder/rung-lifted-coercion-name/SKEPTIC.md`, "Fixes and corrections".

Now:

- F-556 **A coercion that the desugarer lifts is a top-level function named `coerce✎T`, the word `coerce`, the desugarer's mark U+270E and its type's name, which no program can spell.** The prefix is `NamingCzar.LIFTED_COERCION_PREFIX`, `COERCION_NAME + Naming.GENERATED` (`compiler/NamingCzar.java:116`; the mark, `runtimeSystem/Naming.java:215`, which the desugarer's temporaries also carry, `nodes_util/DesugarerUtil.java:131-133`); `NamingCzar.isLiftedCoercionName` is the one test of the prefix (`compiler/NamingCzar.java:1871-1873`); `NodeUtil.isLiftedCoercion`, which takes a function for a lifted coercion by that prefix alone (`nodes_util/NodeUtil.java:1566-1570`), the code generator (`compiler/codegen/CodeGen.java`, `numeralCoercionSiteDesc`, `isNumeralCoercionCall`, `numeralCoercionMethods`), the checker (`scala_src/typechecker/CoercionOracle.scala`, `numberUses`), walk (`interpreter/evaluator/values/Coercions.java`, `coercionTypes`) and the compiled overloading check, which checks only the names that `IdentifierUtil.validId` admits and takes a name with the prefix as a checked name too (`scala_src/typechecker/OverloadingChecker.scala`, `isDeclaredName`), call it; walk spells a lifted coercion's name as the prefix and the type's name in three members of `Coercions.java` outside the predicate, and a type's coercions are checked as an overloading on both paths: `object K` with `coerce(s: S)` and `coerce(t: T)`, `S` and `T` unrelated, is refused, 'Invalid overloading of coerce✎K in component ...'. No identifier holds U+270E (`parser/Identifier.rats:42-44` over `parser/Unicode.rats`; `Specification/basic/lexical-structure.tex`, word characters), so a program's own function named `coerce_X` is a plain function on walk and on both compiled libraries, and converts nothing. The compiled method of a lifted coercion and the fold's method carry the mark too: `coerce✎ZZ(FZZ32)`, `coerce✎ZZ№natural(FZZ, FZZ, FZZ)` in the prelude's jar. Test: `tests/OwnFunctionNamedLikeCoercionWalk` (walk), `tests/OwnFunctionNamedLikeCoercionIsNoCoercionWalk` (a refusal at load), `compiler/desugarer/NumeralCoercionFoldJUTest` (reads the constant), `compiler_tests/XXXCoercionTieUncovered` (the coercions' overloading refused on the compiled path). Detail: `compile-ladder/rung-lifted-coercion-name/REPORT.md`, "1. What changed and why"; the one predicate, `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why", step 2; the overloading check's reader and walk's silent form, `compile-ladder/rung-lifted-coercion-name/SKEPTIC.md`, "Fixes and corrections".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in NamingCzar.java, NodeUtil.java

Report sections that the entry cites: [S128] `compile-ladder/rung-lifted-coercion-name/REPORT.md`, "1. What changed and why"; [S129] `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why"; [S130] `compile-ladder/rung-lifted-coercion-name/SKEPTIC.md`, "Fixes and corrections".

## F-557, changed

- Size: at the base 1172 characters; at the landing 1172 characters; now 1172 characters, over 600.
- Section now: "Execution model".

At the base:

- F-557 **Compiled, a component's task class is named `<component>$task@<N>`, a name that no type of the component can take.** `NamingCzar.gensymTaskName` puts `@`, which no identifier holds, between `$task` and the task's number in the component (`compiler/NamingCzar.java:1053-1055`); a type's class is `<component>$<name>` (`makeInnerClassName`, `:1087-1089`), so an object `task0` and the first task class are `X$task0` and `X$task@0`. A function expression's class carries `@` in the same way (`$fn@`, `:1066`). A compiled task trace and a jar's entries name a task class `…$task@0`, and the class loader finds and expands the task classes, generic ones among them, by rules that `@` does not touch. The choice a later worker would get wrong: a new generated class name of a component holds a character that no identifier holds; a reader of task class names matches `$task@`, as `compiler_tests/RuntimeOwnOperationsCompiled.test` does. Test: `one_library_tests/ObjectNamedLikeTaskClass`. Detail: `compile-ladder/rung-compiled-task-class-names/REPORT.md`, "1. What changed and why", "2. The test, failing and passing" and "3. The readers of task class names, checked".

Now:

- F-557 **Compiled, a component's task class is named `<component>$task@<N>`, a name that no type of the component can take.** `NamingCzar.gensymTaskName` puts `@`, which no identifier holds, between `$task` and the task's number in the component (`compiler/NamingCzar.java:1062-1064`); a type's class is `<component>$<name>` (`makeInnerClassName`, `:1096-1098`), so an object `task0` and the first task class are `X$task0` and `X$task@0`. A function expression's class carries `@` in the same way (`$fn@`, `:1075`). A compiled task trace and a jar's entries name a task class `…$task@0`, and the class loader finds and expands the task classes, generic ones among them, by rules that `@` does not touch. The choice a later worker would get wrong: a new generated class name of a component holds a character that no identifier holds; a reader of task class names matches `$task@`, as `compiler_tests/RuntimeOwnOperationsCompiled.test` does. Test: `one_library_tests/ObjectNamedLikeTaskClass`. Detail: `compile-ladder/rung-compiled-task-class-names/REPORT.md`, "1. What changed and why", "2. The test, failing and passing" and "3. The readers of task class names, checked".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in NamingCzar.java

Report sections that the entry cites: [S131] `compile-ladder/rung-compiled-task-class-names/REPORT.md`, "1. What changed and why".

## F-558, changed

- Size: at the base 1384 characters; at the landing 1384 characters; now 1384 characters, over 600.
- Section now: "Execution model".

At the base:

- F-558 **A compiled program starts at its component class's static `main` of descriptor `()V`, the springboard that the code generator writes, which calls `run`; a program's own top-level `main()` is a plain function.** The springboard is written only into a component that exports `Executable` (`compiler/codegen/CodeGen.java:644-647`, `:708-766`), so `fortress run` of any other component stops with `java.lang.NoSuchMethodException: X.main()V`, also where the component declares its own `main()`. `MainWrapper.main` finds it by the constant pair `NamingCzar.SPRINGBOARD_NAME` and `SPRINGBOARD_DESC`, `main` and `()V`, the name and the method's descriptor, and `static` (`runtimeSystem/MainWrapper.java:57-65`; `compiler/NamingCzar.java:124-125`), and `CodeGen.generateMainMethod` writes it by the same pair, after the program's classes are initialized (F-348). A program's `main()` compiles to `static FVoid main()` beside it; no compiled Fortress function has a `void` result, so the descriptor singles the springboard out, and a lookup by name and parameters alone does not. Test: `one_library_tests/OwnMainBesideRun`. Detail: `compile-ladder/rung-compiled-entry-point/REPORT.md`, "1. What changed and why" and "2. The test, failing on the base and passing after"; the constant pair, `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why", step 2.

Now:

- F-558 **A compiled program starts at its component class's static `main` of descriptor `()V`, the springboard that the code generator writes, which calls `run`; a program's own top-level `main()` is a plain function.** The springboard is written only into a component that exports `Executable` (`compiler/codegen/CodeGen.java:645-648`, `:709-767`), so `fortress run` of any other component stops with `java.lang.NoSuchMethodException: X.main()V`, also where the component declares its own `main()`. `MainWrapper.main` finds it by the constant pair `NamingCzar.SPRINGBOARD_NAME` and `SPRINGBOARD_DESC`, `main` and `()V`, the name and the method's descriptor, and `static` (`runtimeSystem/MainWrapper.java:57-65`; `compiler/NamingCzar.java:124-125`), and `CodeGen.generateMainMethod` writes it by the same pair, after the program's classes are initialized (F-348). A program's `main()` compiles to `static FVoid main()` beside it; no compiled Fortress function has a `void` result, so the descriptor singles the springboard out, and a lookup by name and parameters alone does not. Test: `one_library_tests/OwnMainBesideRun`. Detail: `compile-ladder/rung-compiled-entry-point/REPORT.md`, "1. What changed and why" and "2. The test, failing on the base and passing after"; the constant pair, `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why", step 2.

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in CodeGen.java

Report sections that the entry cites: [S132] `compile-ladder/rung-compiled-entry-point/REPORT.md`, "1. What changed and why"; [S129] `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why".

## F-561, changed

- Size: at the base 3348 characters; at the landing 3636 characters; now 3636 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-561 **Tuple spreading is one run-time function, `runtimeSystem/Flatten`, and every descriptor call of the code generator names its position's role.** The function (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Flatten.java:14`: `tupleElements`, `spread`, `tupleParameter`, `spreadParameter`, `parameterCount`, `isTupleName`) reads internal names and descriptors only and depends on no class of the checker or of `nodes`, so the class loader runs it; `NamingCzar.jvmTypeDesc`'s `forTupleType` and the splice variant of `jvmSignatureFor`, `CodeGen.tupleElementsMethods`, `CodeGen.pushTupleElements`, the factory's count, `OverloadSet.generateCall`'s count and `Instantiater.visitMethod` call it. The roles are `Flatten.Role`'s values, each a form (descriptor or class name, a tuple spread or boxed, a special type as its interface): PARAMETERS spreads a declaration's one tuple parameter; ELEMENT, RESULT, LOCAL and FIELD are descriptors with a tuple boxed; CAST_TARGET and CLASS class names; INTERFACE an interface position; METHOD an arrow's method descriptor, `jvmMethodDesc` folded into it (its answers at a non-arrow, which no caller passes, throw). No call line of `jvmTypeDesc` in `CodeGen`, `OverloadSet`, `VarCodeGen` and `FortressMethodAdapter` passes a flag. The choice a later worker would get wrong: a new position takes a role, never a flag or a second traversal of a tuple's elements; a representation rung extends `Flatten`, and a new site that chooses a value's representation outside the sites that `representation-design/` names is a defect. Limits: one line keeps PARAMETERS at a one-value position, the static `OverloadSet.getSignature` over an intersection (`OverloadSet.java:760`), which no program reaches with a defect; the instance `getSignature` takes RESULT (`:698`), and `CodeGen.forVarRef`'s imported variable FIELD (`CodeGen.java:8383`). The dispatch method's parameters keep PARAMETERS per joined type among several parameters (`OverloadSet.java:968`, `:980`): a trait's dispatch so written, `put(FZZ32, FZZ32, Any)`, reads its local 1 as the whole pair, and no call reaches it (read in the class file). The callee's binding (`CodeGen.addParams`), the call's spread of a tuple-typed argument (`evalArg`) and the dispatch's tuple arm (`OverloadSet.generateCall`) ask the PARAMETERS role through `NamingCzar.spreadsTuple` (`compiler/NamingCzar.java:1597`); the dispatch's element arm (`OverloadSet.java:1586`), which also takes a lone `()` or varargs parameter, and `forOpExpr`'s routing of one operand (`CodeGen.java:7040-7042`) keep their own test of a lone tuple-shaped type, since moving either changes a `()` or varargs parameter's dispatch. Evidence: the byte oracle across the base build of `2350a5d511` and the rung's `dd28658a3a`, 243 jars and wrapper classes, 25,548 classes compared, 0 differing (F-570, the byte oracle across two builds), and `tests/DispatchArgumentShape.fss` (A13, A14, A15, the team's pair `h`) under walk and compiled on the one library. Detail: `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "1. What changed and why" and "3. The byte oracle"; the older sites, its `SKEPTIC.md`, "The drift check"; the sites moved onto the role, `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why", step 4, and the one-value positions, its "6".

Now:

- F-561 **Tuple spreading is one run-time function, `runtimeSystem/Flatten`, and every descriptor call of the code generator names its position's role.** The function (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Flatten.java:14`: `tupleElements`, `spread`, `tupleParameter`, `spreadParameter`, `parameterCount`, `isTupleName`) reads internal names and descriptors only and depends on no class of the checker or of `nodes`, so the class loader runs it; `NamingCzar.jvmTypeDesc`'s `forTupleType` and the splice variant of `jvmSignatureFor`, `CodeGen.tupleElementsMethods`, `CodeGen.pushTupleElements`, the factory's count, `OverloadSet.generateCall`'s count and `Instantiater.visitMethod` call it. The roles are `Flatten.Role`'s values, each a form (descriptor or class name, a tuple spread or boxed, a special type as its interface): PARAMETERS spreads a declaration's one tuple parameter; ELEMENT, RESULT, LOCAL and FIELD are descriptors with a tuple boxed; CAST_TARGET and CLASS class names; INTERFACE an interface position; METHOD an arrow's method descriptor, `jvmMethodDesc` folded into it (its answers at a non-arrow, which no caller passes, throw). No call line of `jvmTypeDesc` in `CodeGen`, `OverloadSet`, `VarCodeGen` and `FortressMethodAdapter` passes a flag. The choice a later worker would get wrong: a new position takes a role, never a flag or a second traversal of a tuple's elements; a representation rung extends `Flatten`, and a new site that chooses a value's representation outside the sites that `representation-design/` names is a defect. Limits: one line keeps PARAMETERS at a one-value position, the static `OverloadSet.getSignature` over an intersection (`OverloadSet.java:759`), which no program reaches with a defect; the instance `getSignature` takes RESULT (`:697`), and a top-level variable's field takes FIELD where it is written (`CodeGen.generateVarDeclInnerClass`), where its component reads it (`addTopLevelVarBinding`) and where an importer does (`CodeGen.forVarRef`); a mutable one's cast name is at CLASS in its component and at CAST_TARGET in an importer (`CodeGen.java:8332`, `:8403`), the two roles giving one name. The dispatch method's parameters keep PARAMETERS per joined type among several parameters (`OverloadSet.java:967`, `:979`): a trait's dispatch so written, `put(FZZ32, FZZ32, Any)`, reads its local 1 as the whole pair, and no call reaches it (read in the class file). The callee's binding (`CodeGen.addParams`), the call's spread of a tuple-typed argument (`evalArg`) and the dispatch's tuple arm (`OverloadSet.generateCall`) ask the PARAMETERS role through `NamingCzar.spreadsTuple` (`compiler/NamingCzar.java:1606`); the dispatch's element arm (`OverloadSet.java:1625`), which also takes a lone `()` or varargs parameter, and `forOpExpr`'s routing of one operand (`CodeGen.java:7057-7059`) keep their own test of a lone tuple-shaped type, since moving either changes a `()` or varargs parameter's dispatch. Evidence: the byte oracle across the base build of `2350a5d511` and the rung's `dd28658a3a`, 243 jars and wrapper classes, 25,548 classes compared, 0 differing (F-570, the byte oracle across two builds), and `tests/DispatchArgumentShape.fss` (A13, A14, A15, the team's pair `h`) under walk and compiled on the one library. Detail: `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "1. What changed and why" and "3. The byte oracle"; the older sites, its `SKEPTIC.md`, "The drift check"; the sites moved onto the role, `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why", step 4, and the one-value positions, its "6".

History blocks of the range:

- Written by the gather: 2026-12-22 16:23Z · rewritten · from `explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md`, "4. The cast after a cell's read: the programs, and the step stopped" · by climb batch 42d gather: climb batch 42d's rung K3, its record's facts: one template-parameter rule for a closure's, a local function's and a task's class, whether a transaction runs answered once, the two casts after a cell's read shown to differ (R-1637) (cites [S5], [S6])
- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in CodeGen.java, NamingCzar.java, OverloadSet.java

Report sections that the entry cites: [S133] `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "1. What changed and why"; [S134] `SKEPTIC.md`, "The drift check"; [S129] `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why".

## F-562, changed

- Size: at the base 2694 characters; at the landing 2694 characters; now 2694 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-562 **The compiled checker refuses a generic call whose overloaded function value argument fits the parameter at more than one instance, unless the call writes its static arguments.** Compiled path, both libraries. Where an argument's type is an intersection of arrow types (an overloaded function's reference), at a parameter whose type mentions a static parameter other than as its whole type, as `f: T -> U`, or as an element of a tuple argument at a tuple parameter of its size, the call's inference infers the static arguments once for each choice of one arrow, by subtyping and with coercion (`Functionals.ambiguousInstances`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:380-443`, asked by both inference paths); more than one distinct instance is the overloading error `AmbiguousInstanceError` (`ProjectFortress/src/com/sun/fortress/exceptions/ApplicationError.scala:190-208`), which refuses the call where the declaration is the call's most specific (`resolved`, `Functionals.scala:1410-1417`), nested domains included (`nn(x: Shape)` beside `nn(x: Circle)`, which `Formula.reduce` alone would give one branch) and also where only the attempt with coercion, as through a numeral's, finds the instances (`Functionals.scala:1337-1346`): '... fits the call's arguments at more than one instance, [\String, ZZ32\] and [\ZZ32, ZZ32\], and no rule chooses one: nothing static fixes its static arguments, and the call must write them.' (`exceptions/ApplicationError.scala:206`, `AmbiguousInstanceError`) Written static arguments, `app2[\String, ZZ32\](hh)`, or an expected type that leaves one instance, compile; at a parameter whose whole type is the static parameter, as `x: T`, the value fixes it whole. The choice a later worker would get wrong: a refusal at a call's inference is asked in both inference paths, by subtyping and with coercion, since the attempt with coercion solves the constraint by the same first branch of an `Or`. Not reached: a program's own generic coercion from an arrow type (`CoercionOracle`'s `inferStaticParams`, `scala_src/typechecker/CoercionOracle.scala:156`, `:243`, `:353`), which no library declares, and past 64 choices of arrows a search one value at a time (`Functionals.scala:433-435`); each read in the code, no run shows it. Walk checks no static types (P-12). It builds P-181, the order of declarations deciding no call. Test: `compiler_tests/XXXOverloadedFnValueGenericArrow.test`, six refusals. Detail: `compile-ladder/rung-checker-function-value-generic-arrow/REPORT.md`, sections 1 to 3; the report of the attempt with coercion, its `SKEPTIC.md`, "3. The diff, against the section and the decisions".

Now:

- F-562 **The compiled checker refuses a generic call whose overloaded function value argument fits the parameter at more than one instance, unless the call writes its static arguments.** Compiled path, both libraries. Where an argument's type is an intersection of arrow types (an overloaded function's reference), at a parameter whose type mentions a static parameter other than as its whole type, as `f: T -> U`, or as an element of a tuple argument at a tuple parameter of its size, the call's inference infers the static arguments once for each choice of one arrow, by subtyping and with coercion (`Functionals.ambiguousInstances`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:401-464`, asked by both inference paths); more than one distinct instance is the overloading error `AmbiguousInstanceError` (`ProjectFortress/src/com/sun/fortress/exceptions/ApplicationError.scala:190-208`), which refuses the call where the declaration is the call's most specific (`resolved`, `Functionals.scala:1433-1440`), nested domains included (`nn(x: Shape)` beside `nn(x: Circle)`, which `Formula.reduce` alone would give one branch) and also where only the attempt with coercion, as through a numeral's, finds the instances (`Functionals.scala:1360-1369`): '... fits the call's arguments at more than one instance, [\String, ZZ32\] and [\ZZ32, ZZ32\], and no rule chooses one: nothing static fixes its static arguments, and the call must write them.' (`exceptions/ApplicationError.scala:206`, `AmbiguousInstanceError`) Written static arguments, `app2[\String, ZZ32\](hh)`, or an expected type that leaves one instance, compile; at a parameter whose whole type is the static parameter, as `x: T`, the value fixes it whole. The choice a later worker would get wrong: a refusal at a call's inference is asked in both inference paths, by subtyping and with coercion, since the attempt with coercion solves the constraint by the same first branch of an `Or`. Not reached: a program's own generic coercion from an arrow type (`CoercionOracle`'s `inferStaticParams`, `scala_src/typechecker/CoercionOracle.scala:157`, `:244`, `:354`), which no library declares, and past 64 choices of arrows a search one value at a time (`Functionals.scala:454-456`); each read in the code, no run shows it. Walk checks no static types (P-12). It builds P-181, the order of declarations deciding no call. Test: `compiler_tests/XXXOverloadedFnValueGenericArrow.test`, six refusals. Detail: `compile-ladder/rung-checker-function-value-generic-arrow/REPORT.md`, sections 1 to 3; the report of the attempt with coercion, its `SKEPTIC.md`, "3. The diff, against the section and the decisions".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in CoercionOracle.scala, Functionals.scala

Report sections that the entry cites: [S135] `SKEPTIC.md`, "3. The diff, against the section and the decisions".

## F-563, changed

- Size: at the base 3501 characters; at the landing 3670 characters; now 3670 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-563 **Both paths refuse a getter, setter or field beside a dotted method of its name among the members that a trait, object or object expression provides, its own and those it inherits.** The disambiguator, which both paths run, gives 'Getter/setter declarations should not be overloaded with method declarations.': `partitionDecls` for one body (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:981`), `checkAccessorsBesideInherited` across the hierarchy (`:1033`, called at `:164`, `:254`, `:345`), an own one beside an inherited one reported at the own declaration's name, and two inherited ones at the declaration's name, over what a type provides (`scala_src/useful/STypesUtil.scala:2382`, `exprProvidedMembers`): each supertrait's own members and what its own supertraits provide, less each that an own declaration of its name keeps from being inherited, its parameter types compared where name binding knows them (written, no varargs or keyword, naming traits, objects and static parameters, at the instance that the extends clause names), else their number (`STypesUtil.keepsOut`, `:2374`) (the definition of "inherits" at `Specification/basic/traits.tex:584-591`). So an own `x()` beside an inherited getter `x`, or a field beside an inherited `x()`, loads and runs the object's declaration for `O.x` and `O.x()`: valid by "inherits", which keeps "Getter names may not overlap ordinary method names" (`traits.tex:555`) from reaching such a redeclaration, the reading that the team's sources settle (`explorations/reviews/items-707-708-2026-12-20.md`, section 2.5), though `O.x` on a receiver of static type `O`, which then provides no getter `x`, is a static error that both paths accept (R-1513); and a settable field beside an inherited one-parameter method of another known type is refused (`tests/SettableFieldBesideInheritedMethodRefused`); a hidden field counts as a getter here, though it declares none (R-1589). A redeclaration in one trait does not hide the member along another line of the extends clause: `object Square extends { Named, Shape }`, `Shape` redeclaring `Object`'s getter `asString` as a method, is refused on both paths (the judge's ruling, `compile-ladder/rung-checker-getter-beside-method/JUDGE.md`). The library redeclares `Object`'s getters as methods 215 times (`Library/FortressAst.fss` 203 of them, from `:23`), which the reading by what a type provides accepts and a reading over every member of every supertrait refuses. What a type provides is read in five places: at name binding by the parameter types that it knows, else their count, here; exactly, by the checker's `STypesUtil.providedAndOverridden` (`STypesUtil.scala:1944`); by the code generator's `allMethodsNotReplaced` (`:2039`); and by walk's `Constructor.checkOverrides` (`interpreter/evaluator/values/Constructor.java`) and `OverloadedFunction.FunctionalMethodMeets.providedBy`; so a change of one reading leaves the others as they are, and one function for all five would change what some answer (`compile-ladder/rung-checker-names-dotted-functional/REPORT.md`, section 5). Tests: `tests/SettableFieldBesideInheritedMethodRefused`, `tests/GetterInheritedBesideMethodPQ`, `GetterInheritedBesideMethodQP`, `GetterInheritedBesideOwnMethod`, each refused at load under walk and by `fortress compile` under either library; `compiler_tests/TypecaseBinderMethodCall.fss`. Detail: `compile-ladder/rung-checker-getter-beside-method/REPORT.md`, sections 1 and 2.

Now:

- F-563 **Both paths refuse a getter, setter or field beside a dotted method of its name among the members that a trait, object or object expression provides, its own and those it inherits.** The disambiguator, which both paths run, gives 'Getter/setter declarations should not be overloaded with method declarations.': `partitionDecls` for one body (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:988`), `checkAccessorsBesideInherited` across the hierarchy (`:1041`, called at `:163`, `:253`, `:344`), an own one beside an inherited one reported at the own declaration's name, and two inherited ones at the declaration's name, over what a type provides (`scala_src/useful/STypesUtil.scala:2403`, `exprProvidedMembers`): each supertrait's own members and what its own supertraits provide, less each that an own declaration of its name keeps from being inherited, its parameter types compared where name binding knows them (written, no varargs or keyword, naming traits, objects and static parameters, at the instance that the extends clause names), else their number (`STypesUtil.keepsOut`, `:2395`) (the definition of "inherits" at `Specification/basic/traits.tex:584-591`). So an own `x()` beside an inherited getter `x`, or a field beside an inherited `x()`, loads and runs the object's declaration for `O.x` and `O.x()`: valid by "inherits", which keeps "Getter names may not overlap ordinary method names" (`traits.tex:555`) from reaching such a redeclaration, the reading that the team's sources settle (`explorations/reviews/items-707-708-2026-12-20.md`, section 2.5), though `O.x` on a receiver of static type `O`, which then provides no getter `x`, is a static error that both paths accept (R-1513); and a settable field beside an inherited one-parameter method of another known type is refused (`tests/SettableFieldBesideInheritedMethodRefused`); a field counts here by the getter and the setter that it declares (F-606), so a hidden field without a setter beside an inherited method of its name loads, and `G(5).x(s)` runs the inherited method (`tests/HiddenFieldBesideFunctionalMethod`). A redeclaration in one trait does not hide the member along another line of the extends clause: `object Square extends { Named, Shape }`, `Shape` redeclaring `Object`'s getter `asString` as a method, is refused on both paths (the judge's ruling, `compile-ladder/rung-checker-getter-beside-method/JUDGE.md`). The library redeclares `Object`'s getters as methods 215 times (`Library/FortressAst.fss` 203 of them, from `:23`), which the reading by what a type provides accepts and a reading over every member of every supertrait refuses. What a type provides is read in five places: at name binding by the parameter types that it knows, else their count, here; exactly, by the checker's `STypesUtil.providedAndOverridden` (`STypesUtil.scala:1965`); by the code generator's `allMethodsNotReplaced` (`:2060`); and by walk's `Constructor.checkOverrides` (`interpreter/evaluator/values/Constructor.java`) and `OverloadedFunction.FunctionalMethodMeets.providedBy`; so a change of one reading leaves the others as they are, and one function for all five would change what some answer (`compile-ladder/rung-checker-names-dotted-functional/REPORT.md`, section 5). Tests: `tests/SettableFieldBesideInheritedMethodRefused`, `tests/GetterInheritedBesideMethodPQ`, `GetterInheritedBesideMethodQP`, `GetterInheritedBesideOwnMethod`, each refused at load under walk and by `fortress compile` under either library; `compiler_tests/TypecaseBinderMethodCall.fss`. Detail: `compile-ladder/rung-checker-getter-beside-method/REPORT.md`, sections 1 and 2.

History blocks of the range:

- Written by the gather: 2026-12-22 16:26Z · rewritten · from `explorations/compile-ladder/rung-names-one-body-accessors/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-names-one-body-accessors/SKEPTIC.md`, "Findings and fixes" · by climb batch 42d gather: climb batch 42d's rung G3, its record's facts: the letter for a dotted and a functional method of one name in one body (R-1516 fixed), one predicate for a field's implicit accessors (R-1589 fixed), an explicit accessor kept by the index (cites [S71], [S72])
- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in ExprDisambiguator.scala, STypesUtil.scala

## F-564, changed

- Size: at the base 3914 characters; at the landing 3888 characters; now 3888 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-564 **Walk's choice at a call reads a varargs declaration at its expansion, one tuple parameter as its elements, and two dotted methods without static parameters by their receivers.** Of the declarations that apply to a call without coercion, walk's `OverloadedFunction.moreSpecificDeclaration` compares the domains that `atCall` reads at the call (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:3744-3800`): a varargs parameter at its expansion to the call's arguments, one tuple parameter as its elements, and two plain dotted methods as their receiver, the type that declares each, beside their parameter type taken as one tuple (`plainDottedMethod`; `Overload.MethodOverload.withReceiver`, `Overload.java:43-52`); of declarations that apply only with coercion, `coercedMoreSpecific` reads two such dotted methods' receivers first (`OverloadedFunction.java:3428-3448`). `atCall` is the one reading of a declaration's domain at a call: `coercedMoreSpecific` and `Coercions.moreSpecific` read it too, so two declarations that apply only by coercion, one with a lone tuple parameter, are compared element by element, and `pick(p: (ZZ64, ZZ64))` beside `pick(a: ZZ64, b: Any)` runs the first, as the compiled path does. `Overload.MethodOverload.receiver` is the one read of a dotted method's receiver, and `Overload.MethodOverload.dotted` the one test that a method is dotted and read with its receiver, for walk's choice and its load check (F-435). A numeral's own coercion reaches a declaration of one pair parameter element by element, as it reaches one of two parameters (`belowByNumerals`, `:3215-3263`), where each element that the pair type does not take as it is is a numeral or such a tuple, so a value beside the numerals does not convert to reach it (`numeralsAlone`, `:3856-3867`). So `f(n)` runs `f(x: ZZ32)` beside `f(xs: Object...)`, `f(1, 2)` runs `f(p: (NN32, NN32))` beside `f(a: Any, b: Any)` but `wideFirst(z, 1)` for `z: ZZ32` runs `(Any, Any)` beside `(ZZ64, NN32)`, and `x.m(n, n)` at `x: U` runs `U`'s `m(xs: ZZ32...)` beside the inherited `T.m(x: ZZ32, y: ZZ32)`, also where the arguments convert, whether walk analyses the program or loads it from its cache. Limits: generic dotted methods are compared without receivers (R-1271); numerals do not reach a varargs expansion at two or more arguments (R-1509); a generic declaration of one parameter beside a varargs one still runs at the varargs' calls (R-1505); two numerals do not reach a pair or two parameters beside one parameter of type `Any` (R-1558); the compiled checker refuses the dotted call `x.m(n, n)` above as ambiguous (R-1553). The choice a later worker would get wrong: a dotted method read as its receiver followed by each parameter cannot be compared with one of another count that takes the call's arguments as one tuple, as `Map.member(x: Key)` at `member(k, 0)` beside `member(x: Key, v: Val)` (`tests/QuickCheckTest.fss`, at `Library/QuickCheck.fss:1082`); read the receiver beside the parameter type as one tuple, as the load check's `methodPairValid` does. It builds P-46's exception for a numeral's own conversion, and P-181, the order of declarations deciding no call. Tests: `tests/VarargsExpansionDispatch.fss` (the promoted `XXXVarargsBesidePlainWalk`), `tests/NumeralMostSpecificWalk.fss` (`onePair`, `wideFirst`), `tests/DottedVarargsMethodChoiceWalk.fss`, `tests/QuickCheckTest.fss`, `tests/CoercionTupleOverload.fss` (the coerced comparison). Detail: `compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md`, "1. What changed and why" and "5. Decisions"; the tuple's other elements, its `SKEPTIC.md`, "Fixes, corrections and their commits"; the one reading of a receiver and of a domain at a call, `compile-ladder/rung-walk-load-check-second/REPORT.md`, "1. What changed and why", steps 3 and 4, and the coerced comparison, its `SKEPTIC.md`, "The fixes".

Now:

- F-564 **Walk's choice at a call reads a varargs declaration at its expansion, one tuple parameter as its elements, and two dotted methods without static parameters by their receivers.** Of the declarations that apply to a call without coercion, walk's `OverloadedFunction.moreSpecificDeclaration` compares the domains that `atCall` reads at the call (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:3745-3801`): a varargs parameter at its expansion to the call's arguments, one tuple parameter as its elements, and two plain dotted methods as their receiver, the type that declares each, beside their parameter type taken as one tuple (`plainDottedMethod`; `Overload.MethodOverload.withReceiver`, `Overload.java:43-52`); of declarations that apply only with coercion, `coercedMoreSpecific` reads two such dotted methods' receivers first (`OverloadedFunction.java:3429-3449`). `atCall` is the one reading of a declaration's domain at a call: `coercedMoreSpecific` and `Coercions.moreSpecific` read it too, so two declarations that apply only by coercion, one with a lone tuple parameter, are compared element by element, and `pick(p: (ZZ64, ZZ64))` beside `pick(a: ZZ64, b: Any)` runs the first, as the compiled path does. `Overload.MethodOverload.receiver` is the one read of a dotted method's receiver, and `Overload.MethodOverload.dotted` the one test that a method is dotted and read with its receiver, for walk's choice and its load check (F-435). A numeral's own coercion reaches a declaration of one pair parameter element by element, as it reaches one of two parameters (`belowByNumerals`, `:3216-3264`), where each element that the pair type does not take as it is is a numeral or such a tuple, so a value beside the numerals does not convert to reach it (`numeralsAlone`, `:3857-3868`). So `f(n)` runs `f(x: ZZ32)` beside `f(xs: Object...)`, `f(1, 2)` runs `f(p: (NN32, NN32))` beside `f(a: Any, b: Any)` but `wideFirst(z, 1)` for `z: ZZ32` runs `(Any, Any)` beside `(ZZ64, NN32)`, and `x.m(n, n)` at `x: U` runs `U`'s `m(xs: ZZ32...)` beside the inherited `T.m(x: ZZ32, y: ZZ32)`, also where the arguments convert, whether walk analyses the program or loads it from its cache. Limits: generic dotted methods are compared without receivers (R-1271); numerals do not reach a varargs expansion at two or more arguments (R-1509); a generic declaration of one parameter beside a varargs one still runs at the varargs' calls (R-1505); two numerals do not reach a pair or two parameters beside one parameter of type `Any` (R-1558); the compiled checker refuses the dotted call `x.m(n, n)` above as ambiguous (R-1553). The choice a later worker would get wrong: a dotted method read as its receiver followed by each parameter cannot be compared with one of another count that takes the call's arguments as one tuple, as `m(x: Any)` at `O.m(n, n)` beside `m(a: ZZ32, b: ZZ32)` (`tests/ReturnRuleDottedAnyBesideTwoParamsRefused`); read the receiver beside the parameter type as one tuple, as the load check's `methodPairValid` does. It builds P-46's exception for a numeral's own conversion, and P-181, the order of declarations deciding no call. Tests: `tests/VarargsExpansionDispatch.fss` (the promoted `XXXVarargsBesidePlainWalk`), `tests/NumeralMostSpecificWalk.fss` (`onePair`, `wideFirst`), `tests/DottedVarargsMethodChoiceWalk.fss`, `tests/QuickCheckTest.fss`, `tests/CoercionTupleOverload.fss` (the coerced comparison). Detail: `compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md`, "1. What changed and why" and "5. Decisions"; the tuple's other elements, its `SKEPTIC.md`, "Fixes, corrections and their commits"; the one reading of a receiver and of a domain at a call, `compile-ladder/rung-walk-load-check-second/REPORT.md`, "1. What changed and why", steps 3 and 4, and the coerced comparison, its `SKEPTIC.md`, "The fixes".

History blocks of the range:

- Written by the gather: 2026-12-22 16:28Z · rewritten · from `explorations/compile-ladder/rung-walk-map-member-two-lengths/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-walk-map-member-two-lengths/SKEPTIC.md`, "2. My programs, the old code beside the new" · by climb batch 42d gather: climb batch 42d's rung W4, its record's facts: the maps' one member (R-1578 fixed), two dotted methods of different lengths read by the Subtype Rule on both paths (R-1577, R-1567 fixed), the stand-in's own methods typed from what they implement (R-1646 fixed) (cites [S60], [S61])
- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in OverloadedFunction.java

Report sections that the entry cites: [S136] `compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md`, "1. What changed and why"; [S137] `SKEPTIC.md`, "Fixes, corrections and their commits"; [S66] `compile-ladder/rung-walk-load-check-second/REPORT.md`, "1. What changed and why"; [S67] `SKEPTIC.md`, "The fixes".

## F-567, changed

- Size: at the base 2412 characters; at the landing 2729 characters; now 2729 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-567 **The one library spells the comparisons' meet `SQCAP`, and the team's `ComparisonTest1` compiles and links on it, its run failing at the comparisons' `asExprString` and `asDebugString`.** On both paths `LessThan SQCAP GreaterThan` is `Unordered` and `LessThan SQCAP EqualTo` is `LessThan` (`Library/FortressLibrary.fss:145-218`, `Library/RangeInternals.fss`), the comparisons' eight declarations joining the `Maybe` types' in one overload set of `SQCAP` (`Library/FortressLibrary.fss:1982-2090`); `SYMMETRIC_PARTIAL` names nothing in the tree outside `explorations/`, so a program that writes it is refused on both paths. `SQCAP` has a precedence where `SYMMETRIC_PARTIAL` had none (`ProjectFortress/src/com/sun/fortress/parser/Literal.rats:286`; `parser_util/precedence_resolver/Operators.java:176`, `:2127`, `:2339`), and every renamed use is fully parenthesized, so each parses as before. The team's `one_library_tests/ComparisonTest1.fss` links under the one library (`one_library_tests/ComparisonTest1OneLibrary.test`) and `library_tests/Comparison.test` runs `ComparisonTest2` alone; its run fails the asserts at `:28`, at `LessThan.asExprString` (R-1559), and at `:33-36`, at `asDebugString`'s form (R-363); its other 56 asserts pass on both paths. Limits: the run's two causes are open: R-1559; and at `:33-36` the asserts expect the compiler prelude's form, where the debug form that the team's sources settle is the one library's article form (`explorations/reviews/items-707-708-2026-12-20.md`, section 3.4; R-363), whose article before `EqualTo` is `a` (R-1600); the lazy meet, `a SQCAP (fn (): Comparison => b)` or `a SQCAP: b`, is refused compiled under the one library, its api declaring no `opr SQCAP(self, other:()->Comparison)` that its component declares (R-1561); compiled against the one library an extent range's `CMP` dies at class load (R-1562), so the extent ranges' meets run only under walk; the compiled values of the 16 `SQCAP` asserts were seen in a probe copy, not in a gated run. It builds P-189, the meet's name `SQCAP`. Evidence: `tests/ComparisonSqcapWalk.fss` (R-1473's promoted expected failure), under walk and compiled on the one library by step 7; `one_library_tests/ComparisonTest1OneLibrary.test`. Detail: `compile-ladder/rung-library-sqcap-rename/REPORT.md`, "What changed and why" and "ComparisonTest1 on the one library: the attempts, the form, the verdict".

Now:

- F-567 **The one library spells the comparisons' meet `SQCAP`, and the team's `ComparisonTest1` compiles, links and runs on it on both paths.** On both paths `LessThan SQCAP GreaterThan` is `Unordered` and `LessThan SQCAP EqualTo` is `LessThan` (`Library/FortressLibrary.fss:146-219`, `Library/RangeInternals.fss`), the comparisons' eight declarations joining the `Maybe` types' in one overload set of `SQCAP` (`Library/FortressLibrary.fss:2034-2142`); `SYMMETRIC_PARTIAL` names nothing in the tree outside `explorations/`, so a program that writes it is refused on both paths. `SQCAP` has a precedence where `SYMMETRIC_PARTIAL` had none (`ProjectFortress/src/com/sun/fortress/parser/Literal.rats:286`; `parser_util/precedence_resolver/Operators.java:176`, `:2127`, `:2339`), and every renamed use is fully parenthesized, so each parses as before. The team's `one_library_tests/ComparisonTest1.fss` links under the one library (`one_library_tests/ComparisonTest1OneLibrary.test`) and `library_tests/Comparison.test` runs `ComparisonTest2` alone; its 64 asserts pass on both paths, the four at `:33-36` respelled to the one library's debug form, which the team's sources settle (`explorations/reviews/items-707-708-2026-12-20.md`, section 3.4). That form is an article, the type's name, `: ` and `asString`: `Object.asDebugString` puts `an` before a type name that opens with a, e, i or o in either case, so `an EqualTo: EqualTo` but `a Unordered: Unordered` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss`), where the compiler's prelude gives the bare name (R-363). A comparison's `asExprString` is its name, and the api's `Comparison` declares the lazy meet, `a SQCAP (fn (): Comparison => b)` or `a SQCAP: b`, beside the eager one. Limits: the gated suites run `ComparisonTest1` compiled only, since the interpreter's suite reads only `tests/` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:902-975`), and its walk run was made once through `harness-one.sh`; compiled against the one library an extent range's `CMP` dies at class load (R-1562), so the extent ranges' meets run only under walk. It builds P-189, the meet's name `SQCAP`. Evidence: `tests/ComparisonSqcapWalk.fss` (R-1473's promoted expected failure, with the lazy meet) and `tests/AnyNativesIntrinsicWalk.fss` (the article), under walk and compiled on the one library by step 7; `one_library_tests/ComparisonTest1OneLibrary.test`, which links and runs the team's test. Detail: `compile-ladder/rung-library-sqcap-rename/REPORT.md`, "What changed and why"; the run, the article, the expression and the lazy meet, `compile-ladder/rung-library-comparison-test-both-paths/REPORT.md`, "1. What changed and why" and "6. Points to report".

History blocks of the range:

- Written by the gather: 2026-12-22 16:18Z · rewritten · from `explorations/compile-ladder/rung-library-comparison-test-both-paths/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-comparison-test-both-paths/SKEPTIC.md`, "Fixes" · by climb batch 42d gather: climb batch 42d's rung V, its record's facts: the team's ComparisonTest1 runs on the one library (R-1600, R-1559, R-1561 fixed), the character names, String's last-occurrence methods and first index (cites [S138], [S139])
- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in FortressLibrary.fss

Report sections that the entry cites: [S140] `compile-ladder/rung-library-sqcap-rename/REPORT.md`, "What changed and why"; [S138] `compile-ladder/rung-library-comparison-test-both-paths/REPORT.md`, "1. What changed and why".

## F-569, changed

- Size: at the base 2476 characters; at the landing 2476 characters; now 2476 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-569 **The specification's saturating operators ⊞, ⊟, ⊡ and ⊠ are declared in the one library, and the compiler's prelude spells the wrapping and saturating operators as the specification does.** On `ZZ32`, `ZZ64`, `NN32` and `NN64` the binary `BOXPLUS`, `BOXMINUS`, `BOXDOT` and `BOXTIMES` and prefix `BOXMINUS` saturate at the type's bounds, each abstract on `Integral` and bound beside its wrapping sibling by `builtinPrimitive` to its type's saturating helper of `nativeHelpers/`, the helper that the prelude binds (`Library/FortressLibrary.fsi:486-499`, `:567-579`, `:653-665`, `:742-754`, `:825-837`; `Library/FortressLibrary.fss:787-800`, `:949-974`, `:1087-1112`, `:1217-1242`, `:1353-1378`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:158-170`, `.fss:310-335`); on `ZZ8`, `ZZ16`, `NN8` and `NN16` they saturate too, each bound to a helper of its own type's class (F-571); on `ZZ` each is the plain operation. F-32 gives the one library's count of bindings that name a helper. The prelude's box spellings saturate and its dot spellings wrap, `BOXTIMES` and `DOTTIMES` in place of `BOXCROSS` and `DOTCROSS`, over helpers it already named (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:586-598`, `:671-683`, `:765-777`, `:831-843`), and the compiled tests of these operators (89 lines in nine programs) are respelled to the meaning that each asserts, so each means the same under either library. The unsigned saturating products' helpers decide saturation as their overflowing siblings decide overflow: `NN64`'s by 0 is 0 (`nativeHelpers/simpleUnsignedLongArith.java:150`) and `NN32`'s saturates wherever the product leaves 32 bits, also where it reaches 2^63 (`simpleUnsignedIntArith.java:138`, read in the code), on walk, compiled on the one library and under the prelude. No unary ⊞ or ∔ (R-429). Under walk, an operator that the one library declares at top level, as `BOXTIMES`, passed for an `opr` parameter, finds no matching overload (R-1519). It builds P-73, the specification's dotted and boxed operators, and P-38, the defect of a piece that moves into the one library fixed in the prelude. Gated by `tests/SaturatingOperatorsWalk.fss` (walk, and step 7 under the one library), `compiler_tests/BoxDotSpellingsRungW` and `library_tests/Integer.test` under the prelude. Detail: `compile-ladder/rung-library-saturating-operators/REPORT.md`, sections 1, 2 and 7; the unsigned products' helpers, its `SKEPTIC.md`, "Fixes", upheld by its `JUDGE.md`.

Now:

- F-569 **The specification's saturating operators ⊞, ⊟, ⊡ and ⊠ are declared in the one library, and the compiler's prelude spells the wrapping and saturating operators as the specification does.** On `ZZ32`, `ZZ64`, `NN32` and `NN64` the binary `BOXPLUS`, `BOXMINUS`, `BOXDOT` and `BOXTIMES` and prefix `BOXMINUS` saturate at the type's bounds, each abstract on `Integral` and bound beside its wrapping sibling by `builtinPrimitive` to its type's saturating helper of `nativeHelpers/`, the helper that the prelude binds (`Library/FortressLibrary.fsi:500-513`, `:588-600`, `:678-690`, `:771-783`, `:858-870`; `Library/FortressLibrary.fss:800-813`, `:966-991`, `:1109-1134`, `:1244-1269`, `:1385-1410`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:164-176`, `.fss:310-335`); on `ZZ8`, `ZZ16`, `NN8` and `NN16` they saturate too, each bound to a helper of its own type's class (F-571); on `ZZ` each is the plain operation. F-32 gives the one library's count of bindings that name a helper. The prelude's box spellings saturate and its dot spellings wrap, `BOXTIMES` and `DOTTIMES` in place of `BOXCROSS` and `DOTCROSS`, over helpers it already named (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:586-598`, `:671-683`, `:765-777`, `:831-843`), and the compiled tests of these operators (89 lines in nine programs) are respelled to the meaning that each asserts, so each means the same under either library. The unsigned saturating products' helpers decide saturation as their overflowing siblings decide overflow: `NN64`'s by 0 is 0 (`nativeHelpers/simpleUnsignedLongArith.java:150`) and `NN32`'s saturates wherever the product leaves 32 bits, also where it reaches 2^63 (`simpleUnsignedIntArith.java:138`, read in the code), on walk, compiled on the one library and under the prelude. No unary ⊞ or ∔ (R-429). Under walk, an operator that the one library declares at top level, as `BOXTIMES`, passed for an `opr` parameter, finds no matching overload (R-1519). It builds P-73, the specification's dotted and boxed operators, and P-38, the defect of a piece that moves into the one library fixed in the prelude. Gated by `tests/SaturatingOperatorsWalk.fss` (walk, and step 7 under the one library), `compiler_tests/BoxDotSpellingsRungW` and `library_tests/Integer.test` under the prelude. Detail: `compile-ladder/rung-library-saturating-operators/REPORT.md`, sections 1, 2 and 7; the unsigned products' helpers, its `SKEPTIC.md`, "Fixes", upheld by its `JUDGE.md`.

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in FortressBuiltin.fsi, FortressLibrary.fsi, FortressLibrary.fss

Report sections that the entry cites: [S97] `SKEPTIC.md`, "Fixes".

## F-570, changed

- Size: at the base 2594 characters; at the landing 3431 characters; now 3431 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-570 **A comparison of the class files of two builds of the compiler, entry by entry, each build compiling cold its own tree, is the byte oracle that a behaviour-preserving change of the compiler changed no class.** The oracle compares the same jar entries before and after, for the cold compiles, the native wrappers and the classes that the class loader stamps at run time, and compares jars by entry, as F-354 gives. Before the code generator's orders were fixed (R-996), the prelude's jars of two builds of different code differed in 32 of 590 classes. Since then, two builds of different code, the base build of `2350a5d511` and rung K1's consolidation at `dd28658a3a`, each compiling cold its own tree's sources, gave the same class files in 243 jars and wrapper classes: the prelude's 476 classes, the one library's 2,196, the CC64 programs' and the three quick checks' own 800, their native wrappers, and the 10,972 classes that the five programs' runs stamped. A consolidation is checked by that comparison. Limits: its five programs emit no access of a local through the transaction route and no cell of a task's class (a count of the emitted cell accesses at `1e434fcd8a`: `inATransaction` and `getCurrentTransaction` 1,239 calls each); the gate's atomic programs emit both, and a change to cells compares their jars too, as rung K4's did (`TOTAL jars 26, entries 261, classes 256, jars differing 0`; `compile-ladder/rung-compiled-cell-access-emitter/REPORT.md`, "What the oracle's corpus emits, and the atomic programs beside it"). A component of the library compiled from another tree than `FORTRESS_HOME` finds its api in `FORTRESS_HOME`'s copy, so the base build's code, compiling the K1 worktree's prelude and one library, byte-identical to its own, gave 31 of 243 jars otherwise than compiling its own; the two classes read, `List$minSize` and `CompilerLibrary$NN32_MAX`, each write a numeral at a built-in number type through a numeral coercion place (`getstatic List."\=numeral\%coercion\%0"` in place of `ldc 44` and `FZZ32.make`); the cause was not looked for, and no user's program compiles the library so. The choice a later worker would get wrong: each side of a byte oracle compiles its own tree's library, `FORTRESS_HOME` and the sources one tree. Evidence: measured once each. Detail: `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "3. The byte oracle", and its `SKEPTIC.md`, "The byte oracle"; the 32 of 590, `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler".

Now:

- F-570 **A comparison of the class files of two builds of the compiler, entry by entry, each build compiling cold its own tree, is the byte oracle that a behaviour-preserving change of the compiler changed no class.** `explorations/coordinator/tools/byte-oracle/oracle.sh` compares, jar entry by jar entry (F-354, one build's reproducibility), the jars, the native wrappers and the classes that the class loader stamps while the programs run, of a fixed set: the compiler's prelude; the one library's fourteen components; `CC64Mandelbrot`, `CC64MandelbrotStored` and microGPT's three quick checks, compiled on the one library; and the gate's 24 atomic programs, compiled on the prelude. Of the set, the atomic programs alone hold an access of a cell through the transaction route and a cell in a task's class: one `NOP` added before the transaction route's `getCurrentTransaction` in `VarCodeGen.emitCellAccess` made 5 of the 339 jars differ, those of `AtomicOwnWriteNestedCompiled`, `AtomicThrowRevertsCompiled`, `AtomicTopLevelObjectVar`, `NestedAtomicAbortCompiled` and `nestedTransactions0`; the task classes of `MutableTopLevelVarInLoop`, `AtomicOwnWriteNestedCompiled` and `AtomicSharedReadsCompiled` hold a `MutableFValue` field; and the libraries' and the five programs' classes hold neither (a count of their cell accesses at `1e434fcd8a`). Its negative control reads four jars of the rest of the set, and each atomic program's jar and stamped classes, 52 in all, on the head side with one bit flipped, nothing on disk changing, and the run fails (exit 2) if the comparison misses a flip. Limits: it covers nothing of walk, no refusal or message of the checker, the run time's own Java classes and no program outside the set; every program runs once at one thread, the atomic programs too, which the gate runs at four. Each side's tree is also its `FORTRESS_HOME`, since a component of the library compiled from another tree than `FORTRESS_HOME` finds its api in `FORTRESS_HOME`'s copy: the base build's code, compiling the K1 worktree's prelude and one library, byte-identical to its own, gave 31 of 243 jars otherwise than compiling its own; the two classes read, `List$minSize` and `CompilerLibrary$NN32_MAX`, each write a numeral at a built-in number type through a numeral coercion place (`getstatic List."\=numeral\%coercion\%0"` in place of `ldc 44` and `FZZ32.make`); the cause was not looked for, and no user's program compiles the library so. Evidence, each run once: across two builds of different code, the base build of `2350a5d511` and rung K1's consolidation at `dd28658a3a`, over the set without the atomic programs, 243 jars, 25,548 classes, 0 differing; over the set as it is, the base build of `8d7128af67` against a scratch worktree at the same code, 'TOTAL jars 339, entries 34740, classes 27257, jars differing 0' and 'FLIPS 52, caught 52', and against a second with the `NOP` above, 'jars differing 5' and 'FLIPS 52, caught 52'; the task classes' fields read with `javap -p` in the jars that the base build of `8d7128af67` writes for the three programs. Detail: commit `502dde27fd`'s message and the tool's header; `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "3. The byte oracle", and its `SKEPTIC.md`, "The byte oracle" (the 31 of 243); the count, `compile-ladder/rung-compiled-cell-access-emitter/REPORT.md`, "What the oracle's corpus emits, and the atomic programs beside it".

History blocks of the range:

- Written by FACTS pass (Opus worker, coordinator's record task): 2026-12-20 22:44Z · rewritten · commit `502dde27f` · by FACTS pass (Opus worker, coordinator's record task): rewritten to the oracle as it is at 502dde27fd: its set takes the gate's 24 atomic programs, compiled and run on each side, their jars and stamped classes compared, and its negative control runs in place (jarcmp.py --flip, exit 2 for a flip not caught). Evidence: the commit's two runs on the base build of 8d7128af67 against scratch trees (339 jars, 0 differing, FLIPS 52 caught 52; with one NOP in emitCellAccess's transaction route, the five atomic programs' jars differing), and the three atomic programs' task classes read with javap -p in the jars that the base build of 8d7128af67 wrote for them in this pass. Cut: the limit that the set lacks the transaction route and a task's cell, which it no longer lacks (K4's hand comparison of the atomic programs' 26 jars stays F-575's evidence); R-996's 32 of 590 before the orders were fixed, the history of a closed row (a worker who reads a DIFFER line acts the same: one build's orders are F-354's); K1's class counts by part, detail of its report's section 3 (question 5); "A consolidation is checked by that comparison" and the choice that each side compiles its own tree's library with its own FORTRESS_HOME, rules of work that fortress-repo's compiler.md, "Testing an edit here", now states (a worker who checks a refactor meets them there, and oracle.sh sets each side's FORTRESS_HOME and caches itself), the fact behind the second kept; the run's 31.5 minutes, a timing, which the tool's header holds.

Report sections that the entry cites: [S112] `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "3. The byte oracle"; [S141] `SKEPTIC.md`, "The byte oracle"; [S142] `compile-ladder/rung-compiled-cell-access-emitter/REPORT.md`, "What the oracle's corpus emits, and the atomic programs beside it".

## F-571, changed

- Size: at the base 2355 characters; at the landing 2536 characters; now 2536 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-571 **The 8- and 16-bit integer types `ZZ8`, `ZZ16`, `NN8` and `NN16` are value objects of `FortressBuiltin`, declared as `NN32` is, on walk and on the compiled path under the one library.** Each extends `AnyIntegral` and `Integral` at itself (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi`, the four objects), and each value is an int within its type's range, sign-extended for `ZZ8` and `ZZ16` and zero-extended for `NN8` and `NN16`, in walk's `FSmallInteger` classes and the compiled payload classes `compiler/runtimeValues/FZZ8.java`, `FZZ16.java`, `FNN8.java` and `FNN16.java`. Each operation is a `builtinPrimitive` binding of a helper of `nativeHelpers/simpleByteArith`, `simpleShortArith`, `simpleUnsignedByteArith` or `simpleUnsignedShortArith` (over `SmallIntegers`), or of `ZZ32`'s `simpleIntArith` for `=`, `<`, `BITAND`, `BITOR` and `BITXOR`; it raises `IntegerOverflow` past the range, beside the wrapping and saturating forms. The checked getters run among the nine integer types, with `bitsAs…` at each width, and a numeral out of a type's range is refused. `ZZ16` coerces from `ZZ8` and `NN8`, `NN16` from `NN8`, `ZZ32` and `ZZ64` from all four, `NN32` and `NN64` from `NN8` and `NN16`, and `ZZ` and `QQ` from all four, 23 coercions, so a call over two of them runs at the narrowest type into which both coerce (`ZZ8 + NN8` at `ZZ16`); no coercion carries them into `RR64`, which `x.asRR64` writes, though P-74 asks one from each (R-1565), and none into `RR32`, by P-74. Limits: no `narrow`, `widen`, `signed`, `unsigned`, `big` or `partitionL` on them, their addition the curator's to decide (P-202, each conversion at every width); `array1` and `array2` give no `Vector` at them, but a plain array, and the vector norm is not declared at them; the compiler's prelude declares none. A numeral left of an integer operator on them, compiled: F-366. Test: `tests/SmallIntegerTypes.fss`, on both paths; the families `IntegerConversionsWalk`, `SaturatingOperatorsWalk`, `WrapOperatorsRungD`, `NumeralDispatchCacheWalk`, `NumberTypeAsValueSmallRefusedWalk`, `NumeralOutOfRangeSmallIntegers` and `NumeralCoercionBodyWalk`. Detail: `compile-ladder/rung-library-small-integer-types/REPORT.md`, "1. What changed and why"; the helpers' trims and `FZZ`'s conversions as landed, `compile-ladder/rung-library-small-integer-types/SKEPTIC.md`.

Now:

- F-571 **The 8- and 16-bit integer types `ZZ8`, `ZZ16`, `NN8` and `NN16` are value objects of `FortressBuiltin`, declared as `NN32` is, on walk and on the compiled path under the one library.** Each extends `AnyIntegral` and `Integral` at itself (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi`, the four objects), and each value is an int within its type's range, sign-extended for `ZZ8` and `ZZ16` and zero-extended for `NN8` and `NN16`, in walk's `FSmallInteger` classes and the compiled payload classes `compiler/runtimeValues/FZZ8.java`, `FZZ16.java`, `FNN8.java` and `FNN16.java`. Each operation is a `builtinPrimitive` binding of a helper of `nativeHelpers/simpleByteArith`, `simpleShortArith`, `simpleUnsignedByteArith` or `simpleUnsignedShortArith` (over `SmallIntegers`), or of `ZZ32`'s `simpleIntArith` for `=`, `<`, `BITAND`, `BITOR` and `BITXOR`; it raises `IntegerOverflow` past the range, beside the wrapping and saturating forms. The checked getters run among the nine integer types, with `bitsAs…` at each width, and a numeral out of a type's range is refused. `ZZ16` coerces from `ZZ8` and `NN8`, `NN16` from `NN8`, `ZZ32` and `ZZ64` from all four, `NN32` and `NN64` from `NN8` and `NN16`, and `ZZ` and `QQ` from all four, 23 coercions, so a call over two of them runs at the narrowest type into which both coerce (`ZZ8 + NN8` at `ZZ16`); each coerces into `RR64` too, and none into `RR32` (F-609, their coercion into `RR64`). `array1` and `array2` give a `Vector` and a `Matrix` at them, and the vector norm is declared at them; it sums the squares in the element type, as at the other integer types, so it raises `IntegerOverflow` where that sum leaves it. Limits: no `narrow`, `widen`, `signed`, `unsigned`, `big` or `partitionL` on them, their addition the curator's to decide (P-202, each conversion at every width); the compiler's prelude declares none. A numeral left of an integer operator on them, compiled: F-366. Test: `tests/SmallIntegerTypes.fss`, on both paths; the families `IntegerConversionsWalk`, `SaturatingOperatorsWalk`, `WrapOperatorsRungD`, `NumeralDispatchCacheWalk`, `NumberTypeAsValueSmallRefusedWalk`, `NumeralOutOfRangeSmallIntegers` and `NumeralCoercionBodyWalk`. Detail: `compile-ladder/rung-library-small-integer-types/REPORT.md`, "1. What changed and why"; the helpers' trims and `FZZ`'s conversions as landed, `compile-ladder/rung-library-small-integer-types/SKEPTIC.md`; the vectors, `compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-22 16:30Z · rewritten · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md`, "2. Defects of the change, fixed" · by climb batch 42d gather: climb batch 42d's rung I2, its record's facts: the 8- and 16-bit types into RR64 (R-1565 fixed), the prelude's checked shift, averages, constants and pairs carried, the four types' vectors and the chapters (cites [S10], [S11])

Report sections that the entry cites: [S12] `compile-ladder/rung-library-small-integer-types/REPORT.md`, "1. What changed and why"; [S10] `compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why".

## F-572, changed

- Size: at the base 1972 characters; at the landing 1972 characters; now 1972 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-572 **The compiled overloading check reads each overload at every number of arguments at which a call can meet it: a varargs declaration at its expansions beside any declaration, and its expansions offered as the Meet Rule's thirds.** In `OverloadingChecker.checkOverloading(containingKindAndName, ...)` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:916`), each pair with a varargs declaration is read, beyond the signatures' reading at one varargs argument, at each number that both take: a plain declaration at its own, two varargs declarations from the larger's plain ones to one past the set's most elements, which stands for every greater number (`readAt`, `varargsArity`, `expandedAt`); `meetRule` and `coverageRule` offer each varargs declaration's expansion at the pair's number as a third (`declarationsAt`). A dotted method's parameter of type `()` is read as no parameter, and a method of no parameters is grouped beside a lone type-parameter method (F-483, a dotted method's signature). So `f(x: ZZ32...)` beside `f(y: String...)` is refused, 'There are multiple declarations of f with the same parameter type: ()', and `f(a: ZZ32, b: Any)` and `f(a: Any, b: ZZ32)` beside `f(x: ZZ32...)` are valid. An expansion equivalent to another is no duplicate where one is declared lower (`lowerByReceiver`). Limits: walk refuses the valid varargs-meet set (R-1514). A later worker would otherwise read a varargs signature's one element as the length at which every call meets it. Tests: `tests/VarargsExpansionsMeetEmptyRefused`, `VarargsExpansionsMeetEmptyNestedRefused`, `VarargsExpansionsMeetFunctionalMethodRefused`, `compiler_tests/XXXVarargsExpansionMeet`, `compiler_tests/VarargsExpansionMeetThird`, `compiler_tests/VarargsMethodLowerTraitAtNoArgument`. Detail: `compile-ladder/rung-checker-varargs-lone-parameter-refusals/REPORT.md`, sections 1 and 4; a lower receiver's precedence at an expansion, its `SKEPTIC.md`.

Now:

- F-572 **The compiled overloading check reads each overload at every number of arguments at which a call can meet it: a varargs declaration at its expansions beside any declaration, and its expansions offered as the Meet Rule's thirds.** In `OverloadingChecker.checkOverloading(containingKindAndName, ...)` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:893`), each pair with a varargs declaration is read, beyond the signatures' reading at one varargs argument, at each number that both take: a plain declaration at its own, two varargs declarations from the larger's plain ones to one past the set's most elements, which stands for every greater number (`readAt`, `varargsArity`, `expandedAt`); `meetRule` and `coverageRule` offer each varargs declaration's expansion at the pair's number as a third (`declarationsAt`). A dotted method's parameter of type `()` is read as no parameter, and a method of no parameters is grouped beside a lone type-parameter method (F-483, a dotted method's signature). So `f(x: ZZ32...)` beside `f(y: String...)` is refused, 'There are multiple declarations of f with the same parameter type: ()', and `f(a: ZZ32, b: Any)` and `f(a: Any, b: ZZ32)` beside `f(x: ZZ32...)` are valid. An expansion equivalent to another is no duplicate where one is declared lower (`lowerByReceiver`). Limits: walk refuses the valid varargs-meet set (R-1514). A later worker would otherwise read a varargs signature's one element as the length at which every call meets it. Tests: `tests/VarargsExpansionsMeetEmptyRefused`, `VarargsExpansionsMeetEmptyNestedRefused`, `VarargsExpansionsMeetFunctionalMethodRefused`, `compiler_tests/XXXVarargsExpansionMeet`, `compiler_tests/VarargsExpansionMeetThird`, `compiler_tests/VarargsMethodLowerTraitAtNoArgument`. Detail: `compile-ladder/rung-checker-varargs-lone-parameter-refusals/REPORT.md`, sections 1 and 4; a lower receiver's precedence at an expansion, its `SKEPTIC.md`.

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in OverloadingChecker.scala

## F-573, changed

- Size: at the base 2667 characters; at the landing 2879 characters; now 2879 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-573 **The compiled checker reads an `opr` static parameter as an operator name and holds operator parameters to the specification's rules: an opr-parameter method beside its unit's operators, and the two restrictions on what an instance passes.** Compiled path, both libraries. It compares an `opr`-generic declaration with others without crashing: `SNodeUtil.alphaRenameTypeSchema` renames an `opr` parameter to a fresh operator name, `TypeSchemaAnalyzer`'s inference-variable sites read only a parameter named by an `Id`, and `boundsSubstitution` keeps an `opr` parameter as it keeps a size, so the Return Type Rule accepts `pick(x: Shape): Shape` beside `pick[\opr ODOT\](x: OpBox[\ODOT\]): OpBox[\ODOT\]`. An operator method named by an `opr` parameter is checked with its unit's own declarations of each operator that an instance in the unit passes, the instance's static arguments in place (`OverloadingChecker.checkOprParameterMethods`); over its type's parameters at every operator of the unit only where no instance fixes the operator: narrower than the specification's letter (`Specification/basic/trait-parameters.tex:278-284`), which refuses the team's `other_compiler_tests/OprPa3.fss`: the relaxation that the team's note "This restriction will be relaxed." (`Specification/basic/overloading.tex:98`) announces, the reading that the team's sources settle (`explorations/reviews/run3-questions-2026-12-20.md`, section 2.4). Each instance (an extends entry or a generic object's constructor with static arguments) is refused where it gives two parameters with methods of one fixity one operator, or gives a parameter the name of another operator method of the same fixity (`checkOprInstances`). Not read: imports and the library's operators; an instantiation written as a type, as a parameter type `Q[\OTIMES, OTIMES\]`, which compiles and stops the run at its class's load (R-1571); the methods a type inherits through an `opr` parameter in its provider check, which keys them by the parameter's name (R-1569). A method whose own `opr` static parameter has the name of an `opr` parameter of its object or trait crashes the checker (R-1570). Past the checker, the compiled dispatch over an `opr`-generic arm is F-376's (a compiled dispatcher's arms), and walk's load check of such an arm F-27's (walk's overload pairs). Tests: `ProjectFortress/tests/OprParamOverloadRefused.fss` (three refusals compiled, walk's first), `ProjectFortress/compiler_tests/OprArmDispatchLink.test`. Detail: `compile-ladder/rung-checker-operator-parameter-refusals/REPORT.md`, sections 1 and 9; the dispatch's cause and the restrictions at a written type, its `SKEPTIC.md`.

Now:

- F-573 **The compiled checker reads an `opr` static parameter as an operator name and holds operator parameters to the specification's rules: an opr-parameter method beside its unit's operators, and the two restrictions on what an instance passes.** Compiled path, both libraries. It compares an `opr`-generic declaration with others without crashing: `SNodeUtil.alphaRenameTypeSchema` renames an `opr` parameter to a fresh operator name, `TypeSchemaAnalyzer`'s inference-variable sites read only a parameter named by an `Id`, and `boundsSubstitution` keeps an `opr` parameter as it keeps a size, so the Return Type Rule accepts `pick(x: Shape): Shape` beside `pick[\opr ODOT\](x: OpBox[\ODOT\]): OpBox[\ODOT\]`. An operator method named by an `opr` parameter is checked with its unit's own declarations of each operator that an instance in the unit passes, the instance's static arguments in place (`OverloadingChecker.checkOprParameterMethods`); over its type's parameters at every operator of the unit only where no instance fixes the operator: narrower than the specification's letter (`Specification/basic/trait-parameters.tex:278-284`), which refuses the team's `other_compiler_tests/OprPa3.fss`: the relaxation that the team's note "This restriction will be relaxed." (`Specification/basic/overloading.tex:98`) announces, the reading that the team's sources settle (`explorations/reviews/run3-questions-2026-12-20.md`, section 2.4). Each instance (an extends entry or a generic object's constructor with static arguments) is refused where it gives two parameters with methods of one fixity one operator, or gives a parameter the name of another operator method of the same fixity (`checkOprInstances`). Walk's half of the rule, and an imported api's trait on both paths, are F-607's. Not read: the library's operators, and an importer's instance of an imported api's trait at the importer's own operators (R-1643), though the restrictions read such an instance; an instantiation written as a type, as a parameter type `Q[\OTIMES, OTIMES\]`, which compiles and stops the run at its class's load (R-1571); the methods a type inherits through an `opr` parameter in its provider check, which keys them by the parameter's name (R-1569). A method whose own `opr` static parameter has the name of an `opr` parameter of its object or trait crashes the checker (R-1570). Past the checker, the compiled dispatch over an `opr`-generic arm is F-376's (a compiled dispatcher's arms), and walk's load check of such an arm F-27's (walk's overload pairs). Tests: `ProjectFortress/tests/OprParamOverloadRefused.fss` (three refusals compiled, walk's first), `ProjectFortress/compiler_tests/OprArmDispatchLink.test`. Detail: `compile-ladder/rung-checker-operator-parameter-refusals/REPORT.md`, sections 1 and 9; the dispatch's cause and the restrictions at a written type, its `SKEPTIC.md`.

History blocks of the range:

- Written by the gather: 2026-12-22 16:27Z · rewritten · from `explorations/compile-ladder/rung-operator-parameters-second/REPORT.md`, "2. What changed, and why" · from `explorations/compile-ladder/rung-operator-parameters-second/SKEPTIC.md`, "4. Walk's refusal of operators and its cache" · by climb batch 42d gather: climb batch 42d's rung D4, its record's facts: walk's half of the rule for an operator parameter's method and an imported api's opr-parameterised trait on both paths (R-1596 to R-1599 fixed); the cause of R-342, a comparison of fixities by identity (cites [S21], [S22])

## F-574, changed

- Size: at the base 1568 characters; at the landing 1568 characters; now 1568 characters, over 600.
- Section now: "Execution model".

At the base:

- F-574 **The pawn, `Naming.NON_OVERLOADED_TAG` on a declaration's own method or class, is decided by one set per scope and one function.** `NamingCzar.OverloadNames.takes` of the scope's one set, keyed by the name at the instance that a dispatch takes (a method's name and JVM descriptor, `OverloadNames.method`; a generic function's class name; a generic method's name), answers whether a declaration's own method or class carries `Naming.NON_OVERLOADED_TAG`, and `NamingCzar.ownName` appends it, the only place that does (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:966-1000`); every overload set of a scope (a component's top level, or one trait, object or object expression) and its subsets share the set (`OverloadSet.takeNamesIn`, `makeSubset`), and `CodeGen.generateTopLevelOverloads` returns it to `CodeGen`, which reads the same. Limits: four definition sites name the own method by construction, not by a lookup (an object's body; a trait's second abstract method; the two forwarders whose caller writes both names). The choice a later worker would get wrong: a new site that names a declaration's own method or a dispatch's arm asks `ownName` with the scope's `takes`, never a set of its own. Evidence: the byte oracle across the base build of `47ec9dd496` and the rung's `bbb522dad1`, 243 jars, 25,608 classes, 0 differing (F-570, the byte oracle across two builds), and again on the skeptic's `f7abe665e4`. Detail: `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why", step 1, and "3. The byte oracle".

Now:

- F-574 **The pawn, `Naming.NON_OVERLOADED_TAG` on a declaration's own method or class, is decided by one set per scope and one function.** `NamingCzar.OverloadNames.takes` of the scope's one set, keyed by the name at the instance that a dispatch takes (a method's name and JVM descriptor, `OverloadNames.method`; a generic function's class name; a generic method's name), answers whether a declaration's own method or class carries `Naming.NON_OVERLOADED_TAG`, and `NamingCzar.ownName` appends it, the only place that does (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:975-1009`); every overload set of a scope (a component's top level, or one trait, object or object expression) and its subsets share the set (`OverloadSet.takeNamesIn`, `makeSubset`), and `CodeGen.generateTopLevelOverloads` returns it to `CodeGen`, which reads the same. Limits: four definition sites name the own method by construction, not by a lookup (an object's body; a trait's second abstract method; the two forwarders whose caller writes both names). The choice a later worker would get wrong: a new site that names a declaration's own method or a dispatch's arm asks `ownName` with the scope's `takes`, never a set of its own. Evidence: the byte oracle across the base build of `47ec9dd496` and the rung's `bbb522dad1`, 243 jars, 25,608 classes, 0 differing (F-570, the byte oracle across two builds), and again on the skeptic's `f7abe665e4`. Detail: `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why", step 1, and "3. The byte oracle".

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in NamingCzar.java

Report sections that the entry cites: [S129] `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why".

## F-575, changed

- Size: at the base 1989 characters; at the landing 2232 characters; now 2232 characters, over 600.
- Section now: "Execution model".

At the base:

- F-575 **The transaction-checked read and write of a compiled mutable cell is one emitter, `VarCodeGen.emitCellAccess`, which takes the access, how the cell is reached and the route.** A top-level `var` (`MutableStaticBinding`), an object's `var` field (`MutableFieldVar`), a mutable local (`LocalMutableVar`) and a variable that a closure, a local function or a task captures (`MutableTaskVarCodeGen`) each call it with its own push of its `MutableFValue` cell (`CellReach`) and a route (`CellRoute`: ask by `BaseTask.inATransaction()`, the transaction without asking, the cell without asking); only `LocalMutableVar.route` chooses other than asking (F-460). No other code of the code generator emits `inATransaction`, `getCurrentTransaction`, `TXRead` or `TXWrite` (a grep of `ProjectFortress/src`), and the emitter names `BaseTask` and the cell's descriptor by the naming table's `NamingCzar.fortressBaseTask` and `descFortressMutableFValueInternal`. The read's cast stays each class's: `generalizedCastTo` in `MutableStaticBinding`, `castCellValue` in the other two, which differ at a union and an arrow type (read in the code; no run shows a program that they treat differently). Limits: the run time decides whether a transaction runs in four places of its own (`runtimeSystem/BaseTask.java`, `FortressTaskRunner.java`, `compiler/runtimeValues/FortressArrayStore.java`, `nativeHelpers/runtime.java`). The choice a later worker would get wrong: a new kind or layout of cell is a new reach or a new access of this emitter, not a copy. Evidence: the byte oracle at `1e434fcd8a` against `47ec9dd496`, `jars differing 0` over 243 jars, and the atomic programs' 26 jars, `jars differing 0`, again on the skeptic's head; measured once each, read in the code for the grep. Detail: `compile-ladder/rung-compiled-cell-access-emitter/REPORT.md`, "1. What changed and why" and "2. Its proof: no class file changed"; the two names read from the naming table, its `SKEPTIC.md`, "The drift check".

Now:

- F-575 **The transaction-checked read and write of a compiled mutable cell is one emitter, `VarCodeGen.emitCellAccess`, which takes the access, how the cell is reached and the route.** A top-level `var` (`MutableStaticBinding`), an object's `var` field (`MutableFieldVar`), a mutable local (`LocalMutableVar`) and a variable that a closure, a local function or a task captures (`MutableTaskVarCodeGen`) each call it with its own push of its `MutableFValue` cell (`CellReach`) and a route (`CellRoute`: ask by `BaseTask.inATransaction()`, the transaction without asking, the cell without asking); only `LocalMutableVar.route` chooses other than asking (F-460). No other code of the code generator emits `inATransaction`, `getCurrentTransaction`, `TXRead` or `TXWrite` (a grep of `ProjectFortress/src`), and the emitter names `BaseTask` and the cell's descriptor by the naming table's `NamingCzar.fortressBaseTask` and `descFortressMutableFValueInternal`. The read's cast stays each class's: `generalizedCastTo` in `MutableStaticBinding`, `castCellValue` in the other two, which differ at an arrow type: `castCellValue`'s `CHECKCAST` refuses a function of a strict subtype, stored by an assignment, that `generalizedCastTo` wraps, so a mutable local of arrow type, captured or not, dies where a top-level `var` and a `var` field run (R-1637); at a union both emit nothing. The run time decides whether a transaction runs in one place, `BaseTask.getCurrentTransaction`, which `inATransaction`, `FortressArrayStore` and `runtime.abort` read (F-605). The choice a later worker would get wrong: a new kind or layout of cell is a new reach or a new access of this emitter, not a copy. Evidence: the byte oracle at `1e434fcd8a` against `47ec9dd496`, `jars differing 0` over 243 jars, and the atomic programs' 26 jars, `jars differing 0`, again on the skeptic's head; measured once each, read in the code for the grep. Detail: `compile-ladder/rung-compiled-cell-access-emitter/REPORT.md`, "1. What changed and why" and "2. Its proof: no class file changed"; the two names read from the naming table, its `SKEPTIC.md`, "The drift check"; the cast's four programs, `compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md`, section 4.

History blocks of the range:

- Written by the gather: 2026-12-22 16:23Z · rewritten · from `explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md`, "4. The cast after a cell's read: the programs, and the step stopped" · by climb batch 42d gather: climb batch 42d's rung K3, its record's facts: one template-parameter rule for a closure's, a local function's and a task's class, whether a transaction runs answered once, the two casts after a cell's read shown to differ (R-1637) (cites [S5], [S6])

Report sections that the entry cites: [S143] `compile-ladder/rung-compiled-cell-access-emitter/REPORT.md`, "1. What changed and why"; [S134] `SKEPTIC.md`, "The drift check".

## F-577, changed

- Size: at the base 1480 characters; at the landing 1480 characters; now 1480 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-577 **The compiled checker compares two dotted declarations by their receivers and their parameter types both, as one tuple, in the order of a call's candidates and in `decide`.** Compiled path. Code: `STypesUtil.moreSpecificCandidate` with `getDomainAndSelfType`; `CoercionOracle.moreSpecificDeclared`, `OverloadingOracle.lteq` and `TypeSchemaAnalyzer.makeDomainWithSelfFromArrow`. The specification states the same relation (`Specification/basic/overloading.tex:365-369`, box `revival-dotted-specificity`), and walk's choice compares so too (`Overload.MethodOverload.withReceiver`; `OverloadedFunction.moreSpecificDeclaration` through `atCall`, and `coercedMoreSpecific` with coercion): `trait T` with `m(x: ZZ32)` and `m(x: Object)` runs `O.m(n)` and `O.m("s")` as 'ZZ32' and 'Object' under walk and compiled. So where a call takes a wrong dotted declaration because neither candidate lies above the other, the fault is in the tie's handling (F-408, the dotted tie), not in this comparison. Evidence: the audit's instrumented run printed 'ms(Dog->(),Animal->())=false' for the two candidates of `x.s(Dog)`, declared in unrelated traits `A` and `B`: `Dog` lies below `Animal`, but the receivers are unrelated, so neither declaration is the more specific (read in an instrumented copy; no gated test asserts the comparison alone). Detail: `compile-ladder/plan-42/probes/r1535-audit/REPORT.md`, section 1; `compile-ladder/rung-checker-dotted-tie-refused/REPORT.md`, section 6.

Now:

- F-577 **The compiled checker compares two dotted declarations by their receivers and their parameter types both, as one tuple, in the order of a call's candidates and in `decide`.** Compiled path. Code: `STypesUtil.moreSpecificCandidate` with `getDomainAndSelfType`; `CoercionOracle.moreSpecificDeclared`, `OverloadingOracle.lteq` and `TypeSchemaAnalyzer.makeDomainWithSelfFromArrow`. The specification states the same relation (`Specification/basic/overloading.tex:373-377`, box `revival-dotted-specificity`), and walk's choice compares so too (`Overload.MethodOverload.withReceiver`; `OverloadedFunction.moreSpecificDeclaration` through `atCall`, and `coercedMoreSpecific` with coercion): `trait T` with `m(x: ZZ32)` and `m(x: Object)` runs `O.m(n)` and `O.m("s")` as 'ZZ32' and 'Object' under walk and compiled. So where a call takes a wrong dotted declaration because neither candidate lies above the other, the fault is in the tie's handling (F-408, the dotted tie), not in this comparison. Evidence: the audit's instrumented run printed 'ms(Dog->(),Animal->())=false' for the two candidates of `x.s(Dog)`, declared in unrelated traits `A` and `B`: `Dog` lies below `Animal`, but the receivers are unrelated, so neither declaration is the more specific (read in an instrumented copy; no gated test asserts the comparison alone). Detail: `compile-ladder/plan-42/probes/r1535-audit/REPORT.md`, section 1; `compile-ladder/rung-checker-dotted-tie-refused/REPORT.md`, section 6.

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in overloading.tex

## F-580, changed

- Size: at the base 1901 characters; at the landing 1588 characters; now 1588 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-580 **Name binding refuses on both paths a type with a functional and a dotted method of one name, one of them inherited, where no one body declares them all.** `ExprDisambiguator.checkDottedBesideFunctional` (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:1096`, called for a trait, an object and an object expression) refuses, with the specification's words (`Specification/advanced/overloading.tex`, "Principles of Overloading"), a type that has both of one name where the members of the name come from two bodies or more, each provided member carrying the trait or object that declares it (`STypesUtil.ProvidedMember`, its `in`), unless the type declares none of them and one supertrait alone provides them; a getter, a setter and a field that declares one count as dotted methods, a field unless it is hidden without a setter. A pair declared in one body loads on both paths, in the type that declares it and in a type that inherits it from that type alone, against the specification's letter, "either directly or by inheritance", the reading that the team's sources settle (`explorations/reviews/run3-questions-2026-12-20.md`, section 4.4; R-1516), so the team's `compiler_tests/XXX9c` pins no error at `Compiled9.c.fss:77:8`; a one-body pair beside an own redeclaration of an inherited member of its name is refused. Walk's load check holds no copy of the rule (`OverloadedFunction.FunctionalMethodMeets` keeps the Meet Rule for Functional Methods alone). In the type's body, its dotted methods shadow every other declaration of their name (F-582). Tests: `tests/DottedAndFunctionalOneNameRefused`, `tests/HiddenFieldBesideFunctionalMethod`, compiled by step 7 under the one library. Detail: `compile-ladder/rung-checker-names-dotted-functional/REPORT.md`, sections 1 and 6; the members by their declaring body, its `SKEPTIC.md`, "Findings and fixes".

Now:

- F-580 **Name binding refuses on both paths a type with a functional and a dotted method of one name, declared in one body or inherited.** `ExprDisambiguator.checkDottedBesideFunctional` (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:1102`, called for a trait, an object and an object expression) refuses, with the specification's words (`Specification/advanced/overloading.tex`, "Principles of Overloading"), a type that has both of one name, declared in its own body or inherited, "either directly or by inheritance", the reading that the team's sources settle (`explorations/reviews/run3-questions-2026-12-20.md`, section 4.4), unless the type declares none of them and one supertrait alone provides them, which is refused itself (`oneSupertrait`); a getter, a setter and a field that declares an accessor (F-606) count as dotted methods. The team's `compiler_tests/XXX9c` pins its two refusals at `Compiled9.c.fss:77:8-19`, 38 errors in all. Walk's load check holds no copy of the rule (`OverloadedFunction.FunctionalMethodMeets` keeps the Meet Rule for Functional Methods alone). In the type's body, its dotted methods shadow every other declaration of their name (F-582). Tests: `tests/DottedAndFunctionalOneNameRefused`, `tests/HiddenFieldBesideFunctionalMethod`, compiled by step 7 under the one library; `compiler_tests/XXX9c`. Detail: `compile-ladder/rung-checker-names-dotted-functional/REPORT.md`, sections 1 and 6; the refusal of a pair in one body, `compile-ladder/rung-names-one-body-accessors/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-22 16:26Z · rewritten · from `explorations/compile-ladder/rung-names-one-body-accessors/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-names-one-body-accessors/SKEPTIC.md`, "Findings and fixes" · by climb batch 42d gather: climb batch 42d's rung G3, its record's facts: the letter for a dotted and a functional method of one name in one body (R-1516 fixed), one predicate for a field's implicit accessors (R-1589 fixed), an explicit accessor kept by the index (cites [S71], [S72])
- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in ExprDisambiguator.scala

Report sections that the entry cites: [S144] `Specification/advanced/overloading.tex`, "Principles of Overloading"; [S71] `compile-ladder/rung-names-one-body-accessors/REPORT.md`, "1. What changed and why".

## F-582, changed

- Size: at the base 1080 characters; at the landing 1080 characters; now 1080 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-582 **In the body of a trait, an object or an object expression, the type's dotted methods shadow every other declaration of their name, on both paths.** Name binding's `extendWithMethods` (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:721`) answers an unqualified name that the body's dotted methods declare with those methods alone (`Specification/basic/declarations.tex`, "Reach and Scope of Declarations"), so the compiled checker refuses a call there that only a top-level function or another type's functional method takes, and runs the dotted method where both take it; walk calls the dotted method alone, so where only the other declaration takes the call, walk stops at the call, 'Unification error'. Not for operator names or qualified references. A functional and a dotted method of one name in one type: F-580. Tests: `tests/DottedMethodShadowsRefused`, `tests/DottedMethodScopeInheritance`, compiled by step 7 under the one library. Detail: `compile-ladder/rung-checker-names-dotted-functional/REPORT.md`, sections 1 and 6.

Now:

- F-582 **In the body of a trait, an object or an object expression, the type's dotted methods shadow every other declaration of their name, on both paths.** Name binding's `extendWithMethods` (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:720`) answers an unqualified name that the body's dotted methods declare with those methods alone (`Specification/basic/declarations.tex`, "Reach and Scope of Declarations"), so the compiled checker refuses a call there that only a top-level function or another type's functional method takes, and runs the dotted method where both take it; walk calls the dotted method alone, so where only the other declaration takes the call, walk stops at the call, 'Unification error'. Not for operator names or qualified references. A functional and a dotted method of one name in one type: F-580. Tests: `tests/DottedMethodShadowsRefused`, `tests/DottedMethodScopeInheritance`, compiled by step 7 under the one library. Detail: `compile-ladder/rung-checker-names-dotted-functional/REPORT.md`, sections 1 and 6.

History blocks of the range:

- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in ExprDisambiguator.scala

Report sections that the entry cites: [S94] `Specification/basic/declarations.tex`, "Reach and Scope of Declarations".

## F-583, added

- Size: at the base none; at the landing 1129 characters; now 1129 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-583 **A compile of a program with a numeral at a built-in number type reads the whole analyzed tree of the library component that declares the type's numeral coercion.** The component is `FortressLibrary` against the one library, and `CompilerBuiltin` against the compiler's prelude, for `ZZ32` and `ZZ64`. The numeral fold takes the coercion's body from that tree (F-347, a numeral's place), and reads it once in each JVM while the entry's date stands. So a large part of a small program's compile time is this read, not the checker. Against the one library, it took 1.8 and 2.0 s of whole compiles of 5.5 and 5.9 s for a program of ten lines; a program with no numeral read no component's tree and took 3.0 and 3.1 s. Against the prelude it took 1.0 of 4.2 s, once. Measured with `-Dfortress.astio.logfile`, which logs each read and write of a cache entry, on `e95e207f4e`'s build: 4 CPUs, Intel Xeon at 2.10 GHz (family 6, model 207), booted 2026-12-22 06:20:50, JDK 25, one thread, load about 4, so the shares hold better than the seconds. Detail: `reviews/architecture-debt-2026-12-22/phases.md`, "1. What was measured".

History blocks of the range:

- Written by the record worker of the architecture debt review: 2026-12-22 07:59Z · added · from `explorations/reviews/architecture-debt-2026-12-22/phases.md`, "7. The standing report items" · by the record worker of the architecture debt review: the second hand-over; the one-library pair of programs measured again for this entry (cites [S28])

Report sections that the entry cites: [S145] `reviews/architecture-debt-2026-12-22/phases.md`, "1. What was measured".

## F-584, added

- Size: at the base none; at the landing 1131 characters; now 1131 characters, over 600.
- Section now: "Execution model".

Now:

- F-584 **About half of the methods in the one library's compiled `FortressLibrary` classes only forward a call.** Such a method loads its parameters, makes one call and returns, with casts allowed: 4,331 of the 8,379 methods that have code, static and instance initializers left out. The code generator and the class loader write them in several places: `InstantiatingClassloader.forwardingMethod`, and in `CodeGen` `tupleElementsBridge`, `tupleElementsMethods`, `genericNarrowingFinder`, `functionalForwardingMethod`, `forwardToMember` and `forwardToPrincipal`. So a second form of each method, as one with unboxed parameters, is mostly a matter of forwarders, and one written only by `forwardingMethod` misses the other writers. The classes that the class loader stamps and the other components are not counted. Measured on one jar, the same on the build of `e95e207f4e` as on the gate of climb batch 42c; the writers read in the code. Detail, with the program that counts: `reviews/architecture-debt-2026-12-22/codegen.md`, "G4. Seven passes decide which methods a class holds" and "Appendix: the program that counted the jar".

History blocks of the range:

- Written by the record worker of the architecture debt review: 2026-12-22 07:59Z · added · from `explorations/reviews/architecture-debt-2026-12-22/codegen.md`, "7. The standing items" · by the record worker of the architecture debt review: the first hand-over; the program run again on the base build's jar, with the same figures (cites [S146])

Report sections that the entry cites: [S147] `reviews/architecture-debt-2026-12-22/codegen.md`, "G4. Seven passes decide which methods a class holds".

## F-585, added

- Size: at the base none; at the landing 1312 characters; now 1312 characters, over 600.
- Section now: "Execution model".

Now:

- F-585 **In the one library's compiled `FortressLibrary` classes, more than a quarter of the dispatch methods with a generic arm are too large for HotSpot to inline when hot.** Of the 115 such methods, 34 are over the limit of 325 bytes (F-302, C2's size limit). Their median is 218 bytes and the largest has 2,872. Of the 135 methods without a generic arm that make two or more type tests, a few of them a `typecase` and not a dispatch, 8 are over; the median is 61 bytes and the largest has 786. A generic arm is large because the dispatch method holds, as bytecode, the inference of the arm's static arguments (`OverloadSet.generateCall`, read in the code). So a test added to a dispatch method with a generic arm is not free: it can take the method over the limit. What the limit costs a program is shown only for microGPT's step (F-501, the boxes that stay in it). A generic arm is counted by its call of `loadClosureClass`. The classes that the class loader stamps and the other components are not counted. Measured on one jar, the same on the build of `e95e207f4e` as on the gate of climb batch 42c. Detail, with the program that counts: `reviews/architecture-debt-2026-12-22/codegen.md`, "G5. Each dispatch method carries its own copy of type inference" and "Appendix: the program that counted the jar".

History blocks of the range:

- Written by the record worker of the architecture debt review: 2026-12-22 07:59Z · added · from `explorations/reviews/architecture-debt-2026-12-22/codegen.md`, "7. The standing items" · by the record worker of the architecture debt review: the second hand-over; the program run again on the base build's jar, with the same figures (cites [S146])

Report sections that the entry cites: [S148] `reviews/architecture-debt-2026-12-22/codegen.md`, "G5. Each dispatch method carries its own copy of type inference".

## F-586, added

- Size: at the base none; at the landing 1445 characters; now 1445 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-586 **At every reference to an overloaded name the compiled checker compares each two of the name's declarations in reach, so a type that adds declarations of `=` or coercions costs the check more than its share of the library.** Counted in syntax-tree nodes walked, which the machine's load does not change, the count stage's work over `FortressLibrary` is 383 million without `ZZ8`, `ZZ16`, `NN8` and `NN16` and 603 million with them (F-571, the 8- and 16-bit types). Three questions that the checker answers again and again make 86 % of the rise: the duplicates among a reference's declarations, 55 %; the arrows of the coercions into a type, 17 %; and the ranking of a call's candidates, 14 %. `=` has 118 declarations in reach with the four types and 68 without, so one reference to it makes 27,612 comparisons against 9,112, and half of them compute a result that nothing reads; at a call nothing reads the other half either (F-595). So a change that adds declarations to a name that has many, `=` first, slows each check that reads the library, and its cost grows with the square of the name's declarations. Limits: one state of the checker; the cost of a generic number type is not counted. Measured on `e95e207f4e`'s checker with counters, over that commit's library with and without the four types; no test checks it. Detail: `perf-probes/checker-library-growth/REPORT.md`, "3. The causes" and "6. What the next number types cost".

History blocks of the range:

- Written by coordinator: 2026-12-22 08:20Z · added · from `explorations/perf-probes/checker-library-growth/REPORT.md`, "3. The causes" · commit `e95e207f4` · by coordinator: the probe of the checker's growth with the library (cites [S149])
- Written by the worker of the checker page: 2026-12-22 11:40Z · rewritten · from `explorations/reviews/checker-explained-2026-12-22.md`, "3. One use of `=`" · by the worker of the checker page: the unread half: at a call, both (cites [S150])

Report sections that the entry cites: [S149] `perf-probes/checker-library-growth/REPORT.md`, "3. The causes".

## F-587, added

- Size: at the base none; at the landing 908 characters; now 908 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-587 **The compiled checker checks an operand again at each level of nesting around it, and the checks add up and do not multiply.** In nested loose juxtapositions of numbers, `a (a (a a))`, the operand at level k is checked k+1 times, and a chain of nine `+` without parentheses checks its innermost sum nine times; a nested `+` in parentheses is checked once, and the function of a nested call `g(g(a))` twice at any depth. Over `FortressLibrary`'s component an expression is checked 1.32 times on average and a reference to a function or an operator 1.76 times, with the 8- and 16-bit integer types in the library and without them. Not tried: a tight juxtaposition of functions, subscripts, reductions and function expressions. Measured on `e95e207f4e`'s checker with counters, one run each; no test checks it. Detail: `perf-probes/checker-library-growth/REPORT.md`, "4. The checks of each expression".

History blocks of the range:

- Written by coordinator: 2026-12-22 08:20Z · added · from `explorations/perf-probes/checker-library-growth/REPORT.md`, "4. The checks of each expression" · commit `e95e207f4` · by coordinator: the same probe; the count that finding 2 of the checker review asked for (cites [S151])

Report sections that the entry cites: [S151] `perf-probes/checker-library-growth/REPORT.md`, "4. The checks of each expression".

## F-588, added

- Size: at the base none; at the landing 1596 characters; now 1596 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-588 **The compiled check of a component reads the apis' entries of the caches alone, no other component's tree and no jar, so its verdict does not depend on which of these the caches hold.** So components that use each other, as the one library's `FortressBuiltin` and `FortressLibrary` do, need no order to be checked in; it is the code generator that reads other components, and its class files that then vary (F-354, F-347, F-521). Observed at `e95e207f4e`, against the compiler's prelude: a traced `fortress typecheck` of a program read only `.tfi` files of `analyzed_cache` and the linker's `global.map`; and 697 programs of `compiler_tests/`, those that export `Executable`, import nothing and are no `XXX` test, got the same verdicts and messages from caches as the library order leaves them, without the library components' trees, without its jars, without both, and with the apis analysed in the same JVM. Limits: the trace is of one program; nothing was run against the one library; and a verdict does vary with the apis' own entries in the cases of R-1604 (a type taken for another instance of its trait), R-1468 (a grammar's template), R-1614 (an entry that an earlier phase left) and R-1615 (a root api's entry). The choice a later worker would get wrong: planning an order of compiles before one component's checked tree can serve another's code generation. No test. Evidence: `reviews/disk-caches-2026-12-22/scripts/e0-trace.sh`, `e2-states.sh` and `e3-freshapis.sh`. Detail: `reviews/disk-caches-2026-12-22/REPORT.md`, "2.1 Who writes and who reads" and "3.1 The class files".

History blocks of the range:

- Written by the disk-cache probe: 2026-12-22 09:32Z · added · from `explorations/reviews/disk-caches-2026-12-22/REPORT.md`, "2.1 Who writes and who reads" · from `explorations/reviews/disk-caches-2026-12-22/REPORT.md`, "3.1 The class files" · commit `0ded4ecc7` · by the disk-cache probe (cites [S3], [S29])

Report sections that the entry cites: [S3] `reviews/disk-caches-2026-12-22/REPORT.md`, "2.1 Who writes and who reads".

## F-589, added

- Size: at the base none; at the landing 1838 characters; now 1838 characters, over 600.
- Section now: "The harness and the gate".

Now:

- F-589 **The repository takes a cache entry as valid where no source that its unit depends on is dated later than the entry's file, and checks nothing else but the types of an imported Java class's methods.** A unit depends on its own source and on those of the apis that it imports, at any depth (`repository/GraphRepository.java:576-640`); the Java class is compared by a hash in `analyzed_cache/depends/` (`repository/ForeignJava.java:644`). So a compile that writes nothing and exits 0 does not show that the component has a jar, or one made from this source (R-757; R-1612, two programs of one name), that its entry passed every phase (R-1614), that its source is the one that it was made from (R-1613, a file with an older date), that the entry is whole (R-1616, a killed writer), that it was made with the library selected now (R-1619, one private folder for both), or that a helper still has the method (R-1617). A root api of the library has no recorded dependency: the line that would record it is a comment (`GraphRepository.java:155`), so its entry stays after an edit of an api that it imports, observed for `CompilerAlgebra.fsi`, which `CompilerBuiltin.fsi` and `CompilerLibrary.fsi` import, and under walk for `Stream.fsi`, which `FortressLibrary.fsi` imports (R-1615). Whether the entries belong to the built implementation is F-100's. The choice a later worker would get wrong: trusting a silent compile after `fortress typecheck`, after `mv` or `cp -p` of a source, or after an edit of an api that a root api imports; `touch` the source, or the root apis. The rule is read in the code, each case observed at `e95e207f4e` by its row's reproducer, with no test. Detail: `reviews/disk-caches-2026-12-22/REPORT.md`, "2.3 How an entry is judged valid, and what that does not promise", "3.2 The verdicts" and "3.3 What runs".

History blocks of the range:

- Written by the disk-cache probe: 2026-12-22 09:32Z · added · from `explorations/reviews/disk-caches-2026-12-22/REPORT.md`, "2.3 How an entry is judged valid, and what that does not promise" · from `explorations/reviews/disk-caches-2026-12-22/REPORT.md`, "3.2 The verdicts" · from `explorations/reviews/disk-caches-2026-12-22/REPORT.md`, "3.3 What runs" · commit `0ded4ecc7` · by the disk-cache probe (cites [S152], [S20], [S153])

Report sections that the entry cites: [S152] `reviews/disk-caches-2026-12-22/REPORT.md`, "2.3 How an entry is judged valid, and what that does not promise".

## F-590, added

- Size: at the base none; at the landing 1095 characters; now 1095 characters, over 600.
- Section now: "The harness and the gate".

Now:

- F-590 **A syntax tree read back from the caches is the tree that was written, field by field, but for the parentheses of a DSL template's gap.** Compared by reflection on the compiled path at `e95e207f4e`: 418 units (the prelude's five components, the apis that they and the programs use, and programs of `compiler_tests/`), each as the compile's last phase left it, 2,825,555 nodes, with no field that differs; the comparison leaves out each node's random number, `uid`, and fields that keep a hash. Limits: the prelude alone; one unit declared a grammar, and none held a template with a gap in parentheses, whose loss is R-1468; walk's entries, which the same `ASTIO` writes, were not compared. The choice a later worker would get wrong: blaming the entries' text form for a difference between a first compile and a later one; look at the entries' state first (F-354, two cold compiles). No test; the program `RoundTrip.java` is one to build on. Evidence: `reviews/disk-caches-2026-12-22/scripts/e9-roundtrip.sh`. Detail: `reviews/disk-caches-2026-12-22/REPORT.md`, "2.2 Names and contents".

History blocks of the range:

- Written by the disk-cache probe: 2026-12-22 09:32Z · added · from `explorations/reviews/disk-caches-2026-12-22/REPORT.md`, "2.2 Names and contents" · commit `0ded4ecc7` · by the disk-cache probe (cites [S154])

Report sections that the entry cites: [S154] `reviews/disk-caches-2026-12-22/REPORT.md`, "2.2 Names and contents".

## F-591, added

- Size: at the base none; at the landing 1219 characters; now 1219 characters, over 600.
- Section now: "The harness and the gate".

Now:

- F-591 **Four folders of the caches serve nothing, `environment_cache`, `presyntax_cache`, `syntax_cache` and `optimizedbytecode_cache`, and the entry `com.sun.fortress.nativeHelpers-*.tfi` of `analyzed_cache` is written and never read.** `environment_cache` was for walk's compiled name tables: the phase that fills it, `ENVGEN`, is in no phase list, and its reader is behind the property `fortress.test.compiled.environments`, off by default (`interpreter/env/CUWrapper.java:41`). Only `ProjectProperties`, which makes them, names `presyntax_cache` and `syntax_cache`. `optimizedbytecode_cache` was for the team's bytecode optimizer (F-502), and the scripts `bin/runOpt`, `bin/debugOpt` and `bin/runOptCollect` name it. The helpers' entry holds what the last command imported: 4,837 bytes in the base build, 731,740 after one `fortress link`. The choice a later worker would get wrong: carrying these through a change of the caches, or looking for what fills them. Read in the code; in the runs at `e95e207f4e` the first three were empty, the fourth was not made, and no traced command opened the entry to read it. Detail: `reviews/disk-caches-2026-12-22/REPORT.md`, "1. What is in the folder, who made it, and why".

History blocks of the range:

- Written by the disk-cache probe: 2026-12-22 09:33Z · added · from `explorations/reviews/disk-caches-2026-12-22/REPORT.md`, "1. What is in the folder, who made it, and why" · commit `0ded4ecc7` · by the disk-cache probe (cites [S155])

Report sections that the entry cites: [S155] `reviews/disk-caches-2026-12-22/REPORT.md`, "1. What is in the folder, who made it, and why".

## F-592, added

- Size: at the base none; at the landing 1504 characters; now 1504 characters, over 600.
- Section now: "Execution model".

Now:

- F-592 **On the compiled path a value of a covariant trait enters a wider instance with no conversion, and each use that asks for the wider instance's class misses it: a dotted call dies, while a `typecase` clause and a dispatch arm take the next case with no error.** Under `trait C[\covariant S\]`, a `CImpl[\Dog\]` can be bound, passed, returned and held in a field as a `C[\Animal\]`, because the JVM's verifier takes any reference where a descriptor names an interface; a call through the interface dies with `IncompatibleClassChangeError`, and `instanceof`, `checkcast` and the descriptors' `runtimeSupertypeOf` answer by the exact stamped class. An object's class gets no such room: a value of another instance at a parameter typed by the object fails verification, `VerifyError` (R-1620). The choice a later worker would get wrong: that a missing conversion between two instances shows as an error at the place where it is missing. A generic arm that dispatch reaches takes its instance from the value, so a well-typed program with a covariant trait dies with `ClassCastException` (R-538). Limits: observed against the compiler's prelude, at one thread; no library trait uses the modifier. Rows: R-404, R-538, R-1620. Evidence: observed at `e95e207f4e` on JDK 25, `perf-probes/variance/run.sh`, parts 1 to 3 (`CovBind`, `CovRead`, `CovNumber`, `CovTypecase`, `CovDispatch`, `CovInstance`, `CovObject`, `JvmShapes`). Detail: `representation-design/05-variance.md`, "2. What each path does today".

History blocks of the range:

- Written by the `covariant` design's worker: 2026-12-22 11:39Z · added · from `explorations/representation-design/05-variance.md`, "2. What each path does today" · by the `covariant` design's worker (cites [S156])

Report sections that the entry cites: [S156] `representation-design/05-variance.md`, "2. What each path does today".

## F-593, added

- Size: at the base none; at the landing 1281 characters; now 1281 characters, over 600.
- Section now: "Execution model".

Now:

- F-593 **On the compiled path a type's run-time descriptor answers the static arguments of each generic trait above the type, but the descriptors' subtype test reads the Java class alone, and the translation data beside a template writes every static parameter's variance as 0.** The descriptor class of `CImpl[\S\]` below `C[\S\]` answers `C`'s first argument, and the descriptors' interfaces, one for each generic without its arguments, extend each other as the traits do. So a test by the generic's name and its arguments needs no new data but the mark: asked of the real descriptors, it takes a `CImpl[\Dog\]` for a `C[\Animal\]` and a `CImpl[\ZZ32\]` for a `C[\Number\]`, where `RTTI.runtimeSupertypeOf` answers false (`compiler/runtimeValues/RTTI.java:25-29`). Tuples and arrows alone have a test by their parts (`TupleRTTI`, `ArrowRTTI`). The translation data's third number for each parameter is the place that the team kept for the variance (`Papers/Implementation/MethodMapping.tex:142`). Evidence: observed at `e95e207f4e`, `perf-probes/variance/RttiProbe.java`; the writers of the number read in the code (`runtimeSystem/Naming.java:149-154`, `compiler/NamingCzar.java:1957-1971`). Detail: `representation-design/05-variance.md`, "2.3 What the run time already holds".

History blocks of the range:

- Written by the `covariant` design's worker: 2026-12-22 11:39Z · added · from `explorations/representation-design/05-variance.md`, "2.3 What the run time already holds" · by the `covariant` design's worker (cites [S157])
- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in NamingCzar.java

Report sections that the entry cites: [S157] `representation-design/05-variance.md`, "2.3 What the run time already holds".

## F-594, added

- Size: at the base none; at the landing 1397 characters; now 1397 characters, over 600.
- Section now: "The specification and the repository's lineage".

Now:

- F-594 **In the team's sources only a trait's static parameter can carry a variance, never an object's; the compiled checker accepts the modifier on an object too.** The 2012 restart gives the `covariant` modifier to "a static parameter of a trait declaration" and says that an object type "has no strict subtype other than `Bottom`" (`Documentation/Specification/Prose/Language/types.tick:322-323`, `:381`); the POPL 2019 paper's objects are "always invariant" (`Papers/Variance/lang.tex:113-115`); a comment in the 2012 dispatch paper says the same (`Papers/Welterweight/dispatch.tick:419`). So a type that the representation table unboxes has no other type below it, and a call on a covariant trait at such an argument meets one stamped instance: the unboxed entries of `representation-design/` hold under variance as they are designed. The restart has no `contravariant` and makes an arrow's parameter type invariant, with a coercion in place of contravariance (`types.tick:490`, `:531`); the paper and the parser have both. Rows: R-1620, the checker's gap; R-1621, a covariant parameter in an invariant place of an `extends` clause; R-850. Evidence: read in the sources; the checker's half observed at `e95e207f4e`, `perf-probes/variance/CovObject.fss`. Detail: `representation-design/05-variance.md`, "1. The words, and the rule in the team's words" and "5.1 Why the table does not change".

History blocks of the range:

- Written by the `covariant` design's worker: 2026-12-22 11:39Z · added · from `explorations/representation-design/05-variance.md`, "1. The words, and the rule in the team's words" · by the `covariant` design's worker (cites [S158])

Report sections that the entry cites: [S158] `representation-design/05-variance.md`, "1. The words, and the rule in the team's words".

## F-595, added

- Size: at the base none; at the landing 1619 characters; now 1619 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-595 **At a call, the compiled checker's comparison of an overloaded name's declarations gives a result that no later step reads, and each further use of the name repeats it whole.** `n = 7` for an `n: ZZ64`, compiled against the one library, has 109 declarations of `=` in reach and makes 23,544 comparisons of two signatures, 5,886 pairs four times; against the compiler's prelude, with 12, it makes 264. A second `=` at the same types asks about no new type and no new pair, and costs the same again: 2.86 million syntax-tree nodes walked for the program with one, 5.64 with two. The result fills the reference's overloading type and schema, and the call writes both anew from the declarations that it can reach (`rewriteApplicand`, `scala_src/useful/STypesUtil.scala:1515`); the code generator reads them for a generic function's reference (`CodeGen.genericTemplate`, `compiler/codegen/CodeGen.java:5590-5604`, but for a name that a caller's overload set answers, F-603). With the four patches of `perf-probes/checker-library-growth/patches/` the two programs walk 0.41 and 0.48 million, and 39 programs of step 7's list, compiled against the one library in one JVM, 19.6 million in place of 106.4, with the same exit codes, and 58 s of CPU in place of 76. Limits: that a call reads neither is read in the code and seen in one program's checked tree, no run without the computation was made; the patches are not in the tree. Measured on `e95e207f4e`'s checker with counters, one run each; no test checks it. Detail: `reviews/checker-explained-2026-12-22.md`, "3. One use of `=`" and "7. What the repair changes".

History blocks of the range:

- Written by the worker of the checker page: 2026-12-22 11:40Z · added · from `explorations/reviews/checker-explained-2026-12-22.md`, "3. One use of `=`" · by the worker of the checker page: counted for the page on what the checker does (cites [S150])
- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in STypesUtil.scala
- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in CodeGen.java and FortressBuiltin.fsi

Report sections that the entry cites: [S150] `reviews/checker-explained-2026-12-22.md`, "3. One use of `=`".

## F-596, added

- Size: at the base none; at the landing 1405 characters; now 1405 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-596 **The compiled checker keeps its small answers for one file's check and its result, the file's checked tree, on disk, so a compile checks its own file alone and a gate checks the one library's `FortressLibrary` four times.** The memos of type questions live in the trait table, which is made anew for each file, and in the analyzer of each scope. A compile of a ten-line program from an empty caches folder walks 53.0 million nodes for the one library's interfaces and 2.86 million for the program, from a filled folder the 2.86 alone; an edit of one line checks its whole file again. The four checks of a gate, each from an empty folder on the same sources, are the count stage, the distance stage, the onelibrary track and step 7. `fortress run` and walk run no checker, so `testSystem` and `testSpecData` do not. The checker's share of a compile's CPU time: 13 % and 17 % for the ten-line program on the prelude and on the one library, 32 % over 39 programs of step 7's list in one JVM, 17 % for `CompilerBuiltin`, 37 % for `FortressBuiltin` against the one library; of the count stage, about 96 %. Limits: one run each beside a running batch, so the shares are rough; the share in a compile of `FortressLibrary` is not measured. Measured on `e95e207f4e`; no test checks it. Detail: `reviews/checker-explained-2026-12-22.md`, "5. What is remembered, and for how long" and "6. Each kind of run".

History blocks of the range:

- Written by the worker of the checker page: 2026-12-22 11:40Z · added · from `explorations/reviews/checker-explained-2026-12-22.md`, "6. Each kind of run" · by the worker of the checker page: counted for the page on what the checker does (cites [S159])

Report sections that the entry cites: [S160] `reviews/checker-explained-2026-12-22.md`, "5. What is remembered, and for how long".

## F-597, added

- Size: at the base none; at the landing 1802 characters; now 1802 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-597 **A program's own integer, a value object below `Integral`, runs on both paths with its operators, order, coercions and written numerals, and lacks what the library or the checker gives by a list of the library's own types.** Declared as `value object ZZ128(hi: ZZ64, lo: NN64) extends { Integral[\ZZ128\] }` in a component of its own, it compiles against the one library and runs. Of 76 things that `ZZ64` does, 45 work on both paths, among them a numeral on either side of an operator, a narrower integer beside it, `typecase`, `BIG MAX`, and generic code with promotion. What it lacks: `SUM`, `PROD` and a vector's dot product (R-436); a vector's `+`, `-` and scaling (R-1356); a constant such as `3 + 4`, refused at a place and unequal to its own value when compiled (R-1624); a count or an exponent (R-1625); its least value as a numeral (P-174); a vector's norm (F-324). `=` with another integer type answers `false` until the type declares it at that type with `self` on each side, as the library does. Its header can name `Integral[\ZZ128\]` but not `AnyIntegral`, which is closed (P-44); the checker accepts it because it does not look below the generic subtrait (R-487). With eleven lines of the library opened, the failing sums, vectors, counts and exponents run under walk; the checker refuses seven of them, since a type test does not narrow a type parameter and no bound says that a type takes a numeral. The choice that a later worker would get wrong: a list of the library's integer types with no `else`, which fails at a program's type with no refusal at compile time. Evidence: observed at `e95e207f4e` in `explorations/perf-probes/user-zz128/`, all by its `run.sh`; no gated test. Detail: `reviews/library-special-cases-2026-12-22.md`, "3. The test: a program's own `ZZ128`".

History blocks of the range:

- Written by Opus worker on library special cases: 2026-12-22 12:50Z · added · from `explorations/reviews/library-special-cases-2026-12-22.md`, "3. The test: a program's own `ZZ128`" · by Opus worker on library special cases: established by the probe perf-probes/user-zz128 (cites [S161])

Report sections that the entry cites: [S161] `reviews/library-special-cases-2026-12-22.md`, "3. The test: a program's own `ZZ128`".

## F-598, added

- Size: at the base none; at the landing 1612 characters; now 1612 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-598 **The checker's and walk's special cases for the library's number types are the revival's: the team's checker, desugarers and walk name no number type by a string but `ZZ32`, in one constant.** Counted as quoted names of number types outside tests and generated code: 37 in the team's last tree `a874948ac`, 36 of them in the tables and classes of machine values and one in `compiler/Types.java`, against 305 at `e95e207f4e`, 51 of them in the checker and its desugarers and 92 in walk. The team's library was open too: `array1` made a vector for any `Number`, `SUM` ran over any `Number`, `AnyIntegral` had no `comprises` clause, and a range took any `AnyIntegral`. A review finds 47 places in the compiler, the run time, walk and the library that name a library type: 20 that the JVM or the language's definition needs, 15 in the flexible core or the library where a rule open to any type could stand, and 12 leftovers or copies. Five of the 15 are the checker's rules for numerals: a computed constant, a negative constant, the ranges, a number inside a numeral coercion, and a rounded quotient. They matter to the table of representations: a table that took the checker's list would keep these rules by name. It bears on P-174, every number type's numerals through its own coercion, and on P-192, a program's value type represented by the built-in types' rule. Evidence: `git grep` over both trees, and the places read in the code; the classes are the reviewer's judgement. Detail: `reviews/library-special-cases-2026-12-22.md`, "2. The inventory" and "4. What to do, in the order of what it blocks".

History blocks of the range:

- Written by Opus worker on library special cases: 2026-12-22 12:50Z · added · from `explorations/reviews/library-special-cases-2026-12-22.md`, "2. The inventory" · by Opus worker on library special cases: the inventory and the count against the team's last tree (cites [S162])
- Written by Opus worker, at the coordinator's brief: 2026-12-22 16:00Z · rewritten · by Opus worker, at the coordinator's brief: repointed: P-208, which the curator does not sign, is removed; its two points that this fact bears on are held by P-174 (numerals) and P-192 (representation)

Report sections that the entry cites: [S162] `reviews/library-special-cases-2026-12-22.md`, "2. The inventory".

## F-599, added

- Size: at the base none; at the landing 2179 characters; now 2179 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-599 **On both paths, `=` is the one operator of the one library that takes a numeral beside a number at another type than the number's, because it is the one that is declared between two number types.** For `n: ZZ64`, `n = 7` runs `ZZ64`'s `=` with a `ZZ32`, whose body converts the `ZZ32` and calls `=` again; `7 = n` runs `ZZ32`'s `=` with a `ZZ64`. So do `ZZ`, `QQ`, `RR64` and the 8- and 16-bit types; `NN32` and `NN64` run their `=` with an `NN8`, the narrowest type that takes the numeral; `RR32` runs its own `=` with `7` and the one with an `RR64` with `2.5`. `+`, `-`, `<`, `<=`, `CMP`, `MAX`, `DIV`, `/`, juxtaposition and `=/=` take the numeral at the number's type wherever that type takes it. The order that gives this: a numeral's conversion into its default type is not counted as a conversion (`NumeralConversion.counts` in `scala_src/typechecker/CoercionOracle.scala`; walk, `OverloadedFunction.bestMatchForNumerals`), so a declaration at the default type fits at once, and a better one is sought only where the numeral stands at a parameter of another type than its default (`numeralAttempt`, `open`); there the coercion chapter's order picks the narrowest type. No tie rule is reached. A program's functions, operators and methods are chosen in the same way: beside `f(a: ZZ64, b: ZZ64)`, a declaration `f(a: ZZ64, b: ZZ32)` takes `f(n, 7)`. So a declaration between two number types, added to any other operator, moves that operator's numerals off the number's type. The library has 82 such `=` of the 117 that its two apis declare; the prelude has none, so a program compiled against it compares `n = 7` at `ZZ64`. Where the other type rounds the numeral, the answer is wrong (R-1628). Limits: twelve number types and sixteen forms, read in the checker's tree against the one library; walk's choice is read by the values and by a program's own functions. Measured on `e95e207f4e`; no test checks it. Evidence: `explorations/perf-probes/numeral-pairs/`, `matrix.py`, `NumeralOwn.fss` and `NumeralValues.fss`. Detail: `reviews/numerals-beside-typed-values-2026-12-22.md`, "3. What happens today" and "4.1 What the code follows today, and the word \"tie\"".

History blocks of the range:

- Written by the review of numerals beside typed values: 2026-12-22 13:51Z · added · from `explorations/reviews/numerals-beside-typed-values-2026-12-22.md`, "3. What happens today" · by the review of numerals beside typed values (cites [S163])
- Written by the gather: 2026-12-22 16:30Z · rewritten · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md`, "2. Defects of the change, fixed" · by climb batch 42d gather: climb batch 42d's rung I2, its record's facts: the 8- and 16-bit types into RR64 (R-1565 fixed), the prelude's checked shift, averages, constants and pairs carried, the four types' vectors and the chapters (cites [S10], [S11])

Report sections that the entry cites: [S163] `reviews/numerals-beside-typed-values-2026-12-22.md`, "3. What happens today".

## F-600, added

- Size: at the base none; at the landing 1558 characters; now 1558 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-600 **The one library names the numbers that a `Char`'s `getType` and `getDirectionality` answer: 57 `ZZ32` constants beside `Char` in `FortressBuiltin`.** They are the code-point and radix bounds `characterMinSupplementaryCodePoint`, `characterMinRadix` and `characterMaxRadix`, the general categories from `characterUnassigned`, 0, to `characterFinalQuotePunctuation`, 30, and the directionalities from `characterDirectionalityUndefined`, -1, to `characterDirectionalityPopDirectionalIsolate`, 22 (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:556-617`). 53 are the compiler prelude's (`Library/CompilerLibrary.fss:652-713`); the four isolate directionalities, 19 to 22, are the revival's addition, which JDK 25's `Character.getDirectionality` answers at U+2066 to U+2069 and the prelude does not name. The values are the JDK's `Character` constants. The names are imported by default into every program, so a local variable or a parameter of one of them is refused on both paths, 'Variable characterControl is already declared.' (R-1235); a component's own top-level variable of the name is accepted and is the one read, on both paths, and its own function of the name runs under walk and dies compiled (R-1629), where the specification makes both static errors. Test: `tests/NativeHelperFamilyCharWalk.fss`, one case for each name against a character of its class, under walk and compiled on the one library by step 7. Detail: `compile-ladder/rung-library-comparison-test-both-paths/REPORT.md`, "1. What changed and why" and "10. Decisions", 4.

History blocks of the range:

- Written by the gather: 2026-12-22 16:18Z · added · from `explorations/compile-ladder/rung-library-comparison-test-both-paths/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-comparison-test-both-paths/SKEPTIC.md`, "Fixes" · by climb batch 42d gather: climb batch 42d's rung V, its record's facts: the team's ComparisonTest1 runs on the one library (R-1600, R-1559, R-1561 fixed), the character names, String's last-occurrence methods and first index (cites [S138], [S139])
- Written by the gather: 2026-12-22 16:39Z · rewritten · by climb batch 42d gather: citations moved by climb batch 42d's hunks in CodeGen.java and FortressBuiltin.fsi

Report sections that the entry cites: [S138] `compile-ladder/rung-library-comparison-test-both-paths/REPORT.md`, "1. What changed and why".

## F-601, added

- Size: at the base none; at the landing 1446 characters; now 1446 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-601 **The one library's `String` finds a character's last occurrence by `backto`, `before` and `lastIndexOf`, beside `upto` and `beyond` for the first, and `indexOf` answers the first index on every string.** `backto(c)` is the text after the last `c`, the whole string if there is none; `before(c)` the text before it, `""` if there is none; `lastIndexOf(c)` its index as a `Maybe[\ZZ32\]` (`Library/FortressLibrary.fss`, `String`). `lastIndexOf`, which `backto` and `before` read, is written over the string's own indices and characters, so the three count as the string does, by units (R-912), and stop with `EmptyReduction` at a character past U+FFFF, as `upto` and `beyond` do (R-914). `String.indexOf` answers its flat form's index, a unit index, also on a rope and at such a character, where the `Indexed` trait's own answers the index that a parallel loop's task finds first. Both paths, compiled on the one library. The choice a later worker would get wrong: a string case that both paths must hold goes into `tests/StringPieces.fss`, which step 7 compiles, not into the team's `tests/StringTests.fss`, which no library compiles (`:68`, 'Missing parameter type for division'). Test: `tests/StringPieces.fss`, `lastOccurrence` and `firstIndex`. Detail: `compile-ladder/rung-library-comparison-test-both-paths/REPORT.md`, "1. What changed and why", and the landed forms of `indexOf` and of the three methods, its `SKEPTIC.md`, "Fixes".

History blocks of the range:

- Written by the gather: 2026-12-22 16:18Z · added · from `explorations/compile-ladder/rung-library-comparison-test-both-paths/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-comparison-test-both-paths/SKEPTIC.md`, "Fixes" · by climb batch 42d gather: climb batch 42d's rung V, its record's facts: the team's ComparisonTest1 runs on the one library (R-1600, R-1559, R-1561 fixed), the character names, String's last-occurrence methods and first index (cites [S138], [S139])

Report sections that the entry cites: [S138] `compile-ladder/rung-library-comparison-test-both-paths/REPORT.md`, "1. What changed and why"; [S97] `SKEPTIC.md`, "Fixes".

## F-602, added

- Size: at the base none; at the landing 2277 characters; now 2277 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-602 **An integer numeral's range at each of the nine integer types is one table, `Naming.integerRange` in `runtimeSystem/Naming`, which walk, the compiled checker and the desugarer read.** Each type's least and greatest value is one row of `INTEGER_RANGES`, a `Naming.IntegerRange` whose `holds(v)` decides a value's fit (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java:1323-1368`); `ZZ`'s row has neither bound. Its readers are walk's `Numerals` (a numeral's default, its range at a place, its dispatch keys), the checker's `NumeralConversion.numeralOutOfRange` and `numberRefusals`, whose refusals print the row's bounds, the desugarer's `CoercionDesugarer.foldsTo`, and `Naming.sizeOutOfKind`, whose `nat` and `int` kinds are the `NN32` and `ZZ32` rows (F-140). The choice a later worker would get wrong: writing a new integer type's range, or a representation's, anywhere but in a row of this table. Limits: the native helpers' `MIN` and `MAX`, which the arithmetic reads, are their own; an integer numeral's default type is decided at five sites (walk's `Numerals.integer` from the table; `CoercionOracle.scala`, `integerDefaultName`; `Functionals.scala`, `numeralReading`; `CodeGen.forIntLiteralExpr`; `NumeralCoercionFold.integer`); the compiled run time tests four types' ranges by bit length (`FZZ.numberAsZZ32` to `numberAsNN64`); walk types a `nat` size read as a value by constants of its own (`FIntLiteral.make`; R-387); and one refusal of the checker writes `ZZ32`'s bounds as text (`TypeWellFormedChecker`, the size that a function reads as a value): each read in the code, and no run shows a wrong answer. No test of its own, the table being a consolidation; the bounds' tests `tests/NumeralOutOfRangeSmallIntegers`, `NumeralOutOfRangeNN32Walk`, `NumeralOutOfRangeWalk`, `compiler_tests/XXXNumeralBeyondZZ32Range`, `XXXNumeralJoinBeyondRange` and `XXXNatRangeChecker` hold the rows of the four small types, `ZZ32`, `NN32` and `NN64`; no gated test refuses a numeral one beyond `ZZ64`'s bounds, which the skeptic's programs checked once on both paths. Detail: `compile-ladder/rung-numerals-ranges-one-table/REPORT.md`, "1. What changed and why" and "8. The drift check's places"; the programs at `ZZ64`'s bounds, its `SKEPTIC.md`, "Programs".

History blocks of the range:

- Written by the gather: 2026-12-22 16:19Z · added · from `explorations/compile-ladder/rung-numerals-ranges-one-table/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-numerals-ranges-one-table/SKEPTIC.md`, "The drift check" · by climb batch 42d gather: climb batch 42d's rung N, its record's facts: the nine integer types' ranges are one table in Naming, which the three copies' readers read (cites [S13], [S14])

Report sections that the entry cites: [S13] `compile-ladder/rung-numerals-ranges-one-table/REPORT.md`, "1. What changed and why"; [S164] `SKEPTIC.md`, "Programs".

## F-603, added

- Size: at the base none; at the landing 1838 characters; now 1838 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-603 **A caller's overload set with a generic member loads on the compiled path where it has one generic member, and not where it has two or more.** A caller's set is the declarations of several components over which a call dispatches in the caller's own jar (F-444). One with a generic member is named by its members parted by a middle dot, each `.` of a member's name a character that no name holds (`OverloadRewriteVisitor.nameSet`, `setName`), so that the members of apis `A.B` and `A_B` stay apart; its template's identity, the schema and the closure field's type, is its principal member's, read in one place, `CodeGen.genericTemplate`, from `OverloadSet.templateSchema` and `templateFieldDesc`. The generic member is the one that the checker chose, and it runs at the template's own static arguments (`OverloadSet.callersPrincipal`), so its static parameters may be of any kind that the checker infers, a size among them, and its one parameter may be a tuple. A set of two or more generic members keeps its members parted by commas, and the class loader cuts its instance's name at the first (R-537). The choice a later worker would get wrong: naming a set's template from anything but its `OverloadSet`. Limits: a generic operator whose name holds a slash kills its caller's class load (R-1636). Tests: `tests/CrossComponentDispatchWalk.fss`, compiled under both libraries by step 7; `compiler_tests/CrossComponentDispatchDottedApi.test` (the two apis' names); `compiler_tests/XXXOverloadTwoGenericBare` (the limit). No program of either library, of the team's tests or of the demos forms such a set (a listing of the compiled suites' 943 jars). Detail: `compile-ladder/rung-compiled-generic-call-reaches-plain/REPORT.md`, "1. What changed and why", and the name and the member's kinds as landed, its `SKEPTIC.md`, "The fixes".

History blocks of the range:

- Written by the gather: 2026-12-22 16:23Z · added · from `explorations/compile-ladder/rung-compiled-generic-call-reaches-plain/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-compiled-generic-call-reaches-plain/SKEPTIC.md`, "The fixes" · by climb batch 42d gather: climb batch 42d's rung C6, its record's facts and the C6 mechanism probe's three: a compiled call at a generic declaration reaches the more specific plain ones (R-1492, R-1306 fixed), a caller's set with a generic member, a typed reference at its second check (cites [S75], [S76])

Report sections that the entry cites: [S75] `compile-ladder/rung-compiled-generic-call-reaches-plain/REPORT.md`, "1. What changed and why"; [S67] `SKEPTIC.md`, "The fixes".

## F-604, added

- Size: at the base none; at the landing 1143 characters; now 1143 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-604 **The compiled checker checks a loose juxtaposition's operands twice, and at the second check a reference that it has typed, with static arguments, stands as it is.** A clause of `Functionals.checkExprFunctionals` returns such a reference unchanged (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala`, the case of a typed `FunctionalRef`), so `"" pick(o)` keeps the set of declarations of its first check, where a second one read the static arguments that the first had inferred as written and kept only the declarations that they instantiate. The same clause covers the other second checks of `Operators.scala`, a tight juxtaposition's and a multifix operator's. The choice a later worker would get wrong: a rule on written static arguments that reads them at a reference which already has a type. Test: `tests/CrossComponentDispatchWalk.fss`, its `juxt` calls; the tight and multifix forms ran once, under the prelude. Detail: `compile-ladder/plan-42/probes/c6-mechanism/REPORT.md`, section 3.3, step 6; `compile-ladder/rung-compiled-generic-call-reaches-plain/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-22 16:23Z · added · from `explorations/compile-ladder/rung-compiled-generic-call-reaches-plain/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-compiled-generic-call-reaches-plain/SKEPTIC.md`, "The fixes" · by climb batch 42d gather: climb batch 42d's rung C6, its record's facts and the C6 mechanism probe's three: a compiled call at a generic declaration reaches the more specific plain ones (R-1492, R-1306 fixed), a caller's set with a generic member, a typed reference at its second check (cites [S75], [S76])

Report sections that the entry cites: [S75] `compile-ladder/rung-compiled-generic-call-reaches-plain/REPORT.md`, "1. What changed and why".

## F-605, added

- Size: at the base none; at the landing 1856 characters; now 1856 characters, over 600.
- Section now: "Execution model".

Now:

- F-605 **A compiled closure's or task's class takes its template parameters from one function, and the compiled run time answers whether a transaction runs in one place.** Compiled path. `CodeGen.templateOverFreeTypes` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:4967`) gives a function expression's, a local function's or a task's class its name over its free type variables, its template file's name and its translation data. `BaseTask.getCurrentTransaction` (`runtimeSystem/BaseTask.java:361`) is the one answer to whether a transaction runs, null outside an `atomic` block and off the compiled pool, which `inATransaction`, the array store and `abort` read. The code generator names `BaseTask`, `FortressTaskRunnerGroup`, `Transaction` and `MutableFValue` only through `NamingCzar` (`compiler/NamingCzar.java:167-175`, `:258-259`). The choice a later worker would get wrong: a new kind of closure class goes through the one function, and a new reader of the current transaction calls `getCurrentTransaction`, not a test of the pool of its own. Limits: a generic function's closure takes its template from its own static parameters (`nonCollidingClosureName`), another rule; the names of other run-time classes, `LabelExit`, `FException`, `BAlongTree` and the payload classes among them, stay text in the code generator; that the two answer nothing off the pool is read in the code, and no run shows a compiled access there. Evidence: the byte oracle (F-570) at `e2197b24aa` against `e95e207f4e`, 'TOTAL jars 339, entries 34740, classes 27257, jars differing 0', 52 flips caught; `ArrayStoreJUTest`, whose case off the pool is among its eight. Detail: `compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md`, "1. What changed and why", "2. What shows the goal met: the byte oracle" and "13. The drift check's places".

History blocks of the range:

- Written by the gather: 2026-12-22 16:23Z · added · from `explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md`, "4. The cast after a cell's read: the programs, and the step stopped" · by climb batch 42d gather: climb batch 42d's rung K3, its record's facts: one template-parameter rule for a closure's, a local function's and a task's class, whether a transaction runs answered once, the two casts after a cell's read shown to differ (R-1637) (cites [S5], [S6])

Report sections that the entry cites: [S5] `compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md`, "1. What changed and why".

## F-606, added

- Size: at the base none; at the landing 1985 characters; now 1985 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-606 **One predicate, `NodeUtil.declaresGetter` and `NodeUtil.declaresSetter`, decides which fields declare an implicit getter or setter, for the desugarer, the index and name binding.** A field declares a getter unless it is `hidden`, and a setter where it is `settable`, `var` or declared by `:=`, the team's later rule, which `Specification/basic/traits.tex`, "Abstract Field Declarations", does not state (R-1638); a varargs parameter declares neither (`ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java`). An explicit getter or setter of the field's name stands in place of the implicit one, in the desugarer and in the index (`IndexBuilder`, `putIfAbsent`), so the compiled checker types `o.x` by an explicit getter. Its readers are `DesugaringVisitor.makeGetterSetters`, `IndexBuilder`'s three field readings, and `ExprDisambiguator.checkAccessorsBesideInherited` and `checkDottedBesideFunctional`. The choice a later worker would get wrong: a test of a field's modifiers of its own. Other places read a field's accessors for questions of their own: `ExportChecker`'s field matches, `VarianceChecker.verifyVarDecl`, which takes a setter from `settable` alone, and `partitionDecls`, which refuses any own field beside an own dotted method of its name. Limits: both paths accept an explicit getter whose return type is no supertype of its field's (R-1639), and a trait's field named without `self` in the trait's body, which dies where it is read (R-1640); the compiled checker accepts an object that leaves an inherited abstract field undefined (R-1641). Tests: `tests/HiddenFieldBesideFunctionalMethod`; `tests/setterTest`, the team's, under walk, which the code generator stops at (R-1001); `compiler_tests/ExplicitGetterOfField`; `compiler_tests/XXXSetterTypeNotGetterType`. Detail: `compile-ladder/rung-names-one-body-accessors/REPORT.md`, "1. What changed and why", 3 and 8, and the explicit accessor kept by the index, its `SKEPTIC.md`, "Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-12-22 16:26Z · added · from `explorations/compile-ladder/rung-names-one-body-accessors/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-names-one-body-accessors/SKEPTIC.md`, "Findings and fixes" · by climb batch 42d gather: climb batch 42d's rung G3, its record's facts: the letter for a dotted and a functional method of one name in one body (R-1516 fixed), one predicate for a field's implicit accessors (R-1589 fixed), an explicit accessor kept by the index (cites [S71], [S72])

Report sections that the entry cites: [S165] `Specification/basic/traits.tex`, "Abstract Field Declarations"; [S71] `compile-ladder/rung-names-one-body-accessors/REPORT.md`, "1. What changed and why"; [S59] `SKEPTIC.md`, "Findings and fixes".

## F-607, added

- Size: at the base none; at the landing 2902 characters; now 2902 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-607 **Walk holds an `opr`-parameter method of a type that its component instantiates nowhere to the overloading rules with the component's operators, and both paths load and check a component that imports an api declaring an `opr`-parameterised trait.** Walk's load check reads each operator method named by an `opr` parameter, abstract or with a body, of a trait or object that its component makes no instance of, beside the component's declarations of each operator that it declares at the method's fixity, by the load check's own pair rules (`BuildEnvironments.checkOprParameterMethodsUninstantiated`; `OverloadedFunction.OverloadComparisonResult.completeOverloadingCheck`), as the compiled checker does by F-573's reading. Both paths read a component's instances, its extends entries and its references with static arguments, from `nodes_util/TypeInstances.java`. Name binding names an imported api's parametric operator with its api (`TopLevelEnv.getParametricOperators`) and leaves it out of the operators that walk's importer reads (`ExprDisambiguator.opRefHelper`), and the compiled checker names an imported trait with its api where it gathers a type's methods (`OverloadingChecker.providedBy`). Limits: walk reads an instantiated type's method at the instance's operator only where a call runs it, so at none where the instance passes an `opr` parameter of a declaration around it (R-1642); walk refuses a pair of operators only on the run that analyses the component (R-342); walk refuses a valid program whose own operator has the name of its `opr` parameter (R-1644); neither path judges an importer's instance with the importer's declarations of the operator that it passes (R-1643); walk from an empty cache also pairs such a method with the library's operators (R-1520); the code generator crashes on a call of the operator that an importer's instance passes (R-1645); the compiled path's other gaps are F-573's. The one library declares no trait or object with an `opr` static parameter. The choice a later worker would get wrong: a check of what an instance passes reads the instances from `TypeInstances`, not from a walker of its own, and walk's checks of such methods call the load check's pair rules, never a copy. Tests: `tests/OprParamNoInstanceOverloadRefused`, `tests/OprParamNoInstanceAbstractRefused`, `tests/OprParamInstanceFixesOperatorWalk.fss`, `tests/OprParamBesideGenericMethodWalk.fss`, `tests/OprParamTraitImportedWalk.fss`; `one_library_tests/OprParamImportedInstance.test`, `OprParamImportedOwnOperator.test`, `XXXOprParamImportedOneOperatorTwice.test`. Detail: `compile-ladder/rung-operator-parameters-second/REPORT.md`, sections 2 to 5, and the abstract methods, the valid programs and the importer's sets as landed, its `SKEPTIC.md`, section 2; the reading, `Specification/appendices/changes.tex`, "The reach of the rule for an operator parameter's method".

History blocks of the range:

- Written by the gather: 2026-12-22 16:27Z · added · from `explorations/compile-ladder/rung-operator-parameters-second/REPORT.md`, "2. What changed, and why" · from `explorations/compile-ladder/rung-operator-parameters-second/SKEPTIC.md`, "4. Walk's refusal of operators and its cache" · by climb batch 42d gather: climb batch 42d's rung D4, its record's facts: walk's half of the rule for an operator parameter's method and an imported api's opr-parameterised trait on both paths (R-1596 to R-1599 fixed); the cause of R-342, a comparison of fixities by identity (cites [S21], [S22])

Report sections that the entry cites: [S166] `Specification/appendices/changes.tex`, "The reach of the rule for an operator parameter's method".

## F-608, added

- Size: at the base none; at the landing 1228 characters; now 1228 characters, over 600.
- Section now: "The library's arrays and algebra".

Now:

- F-608 **The library's maps, `Map`, `IntMap` and `PrefixMap`, declare one `member`, of one key, answering a `Maybe`; a lookup with a default is written `m.member(k).getDefault(v)`.** The team's second `member(x: Key, v: Val): Val` is gone, since it broke the Subtype Rule over every instance whose `Key` holds a pair (`Specification/advanced/overloading.tex`, "Subtype Rule"): a dotted call's argument is one tuple, so there it was the more specific of the two, its return type no subtype of `Maybe[\Val\]`, and walk ran it for a one-argument call at a pair. The callers, the team's demos and `tests/MapTest.fss` among them, spell the default with `getDefault` (`Library/FortressLibrary.fsi`, `Maybe`). Limits: `Map` compares its keys by `CMP` and `<`, though its `Key` is unbounded, so under walk a map's keys must compare with each other, and the compiled checker refuses `Library/Map.fss`, so no compiled program links it (R-1649, its repair the curator's to decide); two copies of the api that no path reads, `ProjectFortress/BirdyLib/Map.fsi` and `CompilerLibrary/Map.fsi`, keep the two. Test: `tests/MapMemberPairKey.fss`, under walk. Detail: `compile-ladder/rung-walk-map-member-two-lengths/REPORT.md`, sections 1 and 8.

History blocks of the range:

- Written by the gather: 2026-12-22 16:28Z · added · from `explorations/compile-ladder/rung-walk-map-member-two-lengths/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-walk-map-member-two-lengths/SKEPTIC.md`, "2. My programs, the old code beside the new" · by climb batch 42d gather: climb batch 42d's rung W4, its record's facts: the maps' one member (R-1578 fixed), two dotted methods of different lengths read by the Subtype Rule on both paths (R-1577, R-1567 fixed), the stand-in's own methods typed from what they implement (R-1646 fixed) (cites [S60], [S61])
- Written by the merged-diff review: 2026-12-22 17:19Z · rewritten · from `explorations/compile-ladder/rung-walk-map-member-two-lengths/SKEPTIC.md`, "3. The fixes" · by merged-diff review, climb batch 42d: the second copy that keeps the pair, CompilerLibrary/Map.fsi:33-35, which rung W4's skeptic found (C3) (cites [S167])

Report sections that the entry cites: [S168] `Specification/advanced/overloading.tex`, "Subtype Rule".

## F-609, added

- Size: at the base none; at the landing 1499 characters; now 1499 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-609 **The 8- and 16-bit integer types coerce into `RR64`, with `=` both ways, and no integer type coerces into `RR32`; `NN32` converts into `RR64` only when written.** Under walk and in the compiled checker against the one library; the compiler's prelude declares none of the four types. `RR64` declares `coerce(x: ZZ8)`, `coerce(x: ZZ16)`, `coerce(x: NN8)` and `coerce(x: NN16)`, each `x.asRR64` (`Library/FortressLibrary.fsi`, `RR64`), and it and each of the four declare `=` at the other. A coercion from `NN32` would leave a `ZZ32` with an `NN32` two narrowest types, `ZZ64` and `RR64`, and one into `RR32` would make `SQRT` of a `ZZ16` single precision; a `ZZ16` with an `NN16` still meets at `ZZ32`. It builds P-74, by which an exact conversion into a float is a coercion into `RR64` where the inference keeps one narrowest type. The choice a later worker would get wrong: writing `x.asRR64` where the coercion applies, or expecting `NN32` to coerce as `NN16` does. Limits: compiled, a generic call over one of the four and a numeral beyond `ZZ32` or with a radix point leaves the value unconverted at a union, as a `ZZ32`'s does (R-1444), and `=/=` between one of the four on the left and an equal `RR64` answers `true` (R-1307). Tests: `tests/SmallIntegerTypes.fss` and `tests/SmallIntegerNotIntoRR32Refused`, on both paths. Detail: `compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why"; the reserved programs, its `SKEPTIC.md`, "4. The programs".

History blocks of the range:

- Written by the gather: 2026-12-22 16:30Z · added · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md`, "2. Defects of the change, fixed" · by climb batch 42d gather: climb batch 42d's rung I2, its record's facts: the 8- and 16-bit types into RR64 (R-1565 fixed), the prelude's checked shift, averages, constants and pairs carried, the four types' vectors and the chapters (cites [S10], [S11])

Report sections that the entry cites: [S10] `compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why"; [S169] `SKEPTIC.md`, "4. The programs".

## F-610, added

- Size: at the base none; at the landing 1771 characters; now 1771 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-610 **The one library carries the prelude's checked shift `<<<` and its `floorAverage` and `ceilingAverage` at the nine integer types, the bounds `ZZ8_MIN` to `NN64_MAX` as constants, and `MINNUMMAX` and `MINMAXNUM` on `RR64` and `RR32`.** Under walk and in the compiled checker against the one library; the prelude declares `<<<` and the averages on five types, the constants on four, and the pairs on `RR64`. `x <<< k` is ⌊x·2^k⌋ at the type of `x`, `IntegerOverflow` where a fixed-size type cannot hold it, with a count of any integer type and a negative one to the right; `<<<` parses as a chaining less-than operator, so a checked shift beside `=` is parenthesized. The averages are ⌊(x+y)/2⌋ and ⌈(x+y)/2⌉ without overflow, at the type into which both arguments coerce (F-138). `a MINNUMMAX b` is `(a MINNUM b, a MAX b)` and `a MINMAXNUM b` is `(a MIN b, a MAXNUM b)`, so at the two signed zeros the pair is ordered, where the prelude's keeps the arguments' order. `<<` and `>>` are not declared in the one library, and whether they are declined is the curator's to decide (review-queue item 663). Limits: four family files of these cases stop in the compiled checker on older lines (R-1293, R-1277, R-1653), so step 7 runs none of them, and copies without those lines passed compiled once; `x.minimum` and `x.maximum` of `ZZ32` and `ZZ64` stand beside their constants. Tests: `tests/NativeHelperShiftPowerWalk.fss` (`checkedShifts`), `tests/IntegerMaxNumMinNum.fss` (`averages`, `floatPairs`), `tests/IntegerConversionsWalk.fss` (the constants). Detail: `compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why"; the pairs' and the averages' landed forms, its `SKEPTIC.md`, "2. Defects of the change, fixed", and `JUDGE.md`.

History blocks of the range:

- Written by the gather: 2026-12-22 16:30Z · added · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md`, "2. Defects of the change, fixed" · by climb batch 42d gather: climb batch 42d's rung I2, its record's facts: the 8- and 16-bit types into RR64 (R-1565 fixed), the prelude's checked shift, averages, constants and pairs carried, the four types' vectors and the chapters (cites [S10], [S11])

Report sections that the entry cites: [S10] `compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md`, "1. What changed and why"; [S170] `SKEPTIC.md`, "2. Defects of the change, fixed".

## F-611, added

- Size: at the base none; at the landing 1967 characters; now 1967 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-611 **Both paths refuse a static parameter, a `where` clause's type variable or a type alias named as a type of its reach, 'Type A is already declared.', where a type that only an on-demand import offers does not count.** The type disambiguator, which both paths run, gathers once what reaches the whole unit, its own type and dimension declarations and the types that its explicit import statements name, each by the name that it has there (`TypeDisambiguator.declareTypes`), and refuses a second one of a name, so an alias beside an explicit import of its name and two explicit imports of one name from two apis too; inside a declaration it adds the static parameters and `where` aliases around (`refuseDeclaredInReach`). It builds the specification's rule on overlapping reaches (`Specification/basic/declarations.tex`, "Reach and Scope of Declarations"), under which an on-demand import brings a name only where the component declares it nowhere (`Specification/basic/components/source-code.tex`, "Import Statements"), so `f[\Maybe\](x: Maybe): Maybe` is valid. The choice a later worker would get wrong: asking `TypeNameEnv.explicitTypeConsNames`, which answers the on-demand imports' names too, against its own comment. Limits: a method's size parameter named as a size variable of its trait's `where` clause is accepted (R-1592), where one named as a type variable of it is refused; two static parameters of one list are not compared with each other (R-852); two traits or objects of one name are refused by `ExprDisambiguator.checkForShadowingType`, a second place; a component's own trait or object is refused beside an on-demand import of its name, the library's too (R-1659). Tests: `tests/TypeAliasDeclaredTwiceRefused`, `tests/TypeAliasImported`, on both paths. Detail: `compile-ladder/rung-front-alias-export-third/REPORT.md`, "What changed and why", and the imports, its `SKEPTIC.md`, "Finding 2: the reach's refusal counted the on-demand imports".

History blocks of the range:

- Written by the gather: 2026-12-22 16:31Z · added · from `explorations/compile-ladder/rung-front-alias-export-third/REPORT.md`, "What changed and why" · from `explorations/compile-ladder/rung-front-alias-export-third/SKEPTIC.md`, "Finding 1: the scan stopped before a type on the next line (fb9cfff878)" · by climb batch 42d gather: climb batch 42d's rung A3, its record's facts: an exported alias compared by its scanned text (R-1590, R-1591 fixed), a static parameter or where alias named as a type of its reach refused (R-1592 fixed), an exported header's where clause compared (R-1593 fixed) (cites [S121], [S122])
- Written by the gather: 2026-12-22 16:42Z · rewritten · by climb batch 42d gather: climb batch 42d's gather, on the merged tree: a method's size parameter named as a size variable of its trait's where clause is still accepted (R-1592's rest; rung Z4's skeptic asked for the run)

Report sections that the entry cites: [S94] `Specification/basic/declarations.tex`, "Reach and Scope of Declarations"; [S171] `Specification/basic/components/source-code.tex`, "Import Statements"; [S121] `compile-ladder/rung-front-alias-export-third/REPORT.md`, "What changed and why"; [S172] `SKEPTIC.md`, "Finding 2: the reach's refusal counted the on-demand imports".

## F-612, added

- Size: at the base none; at the landing 980 characters; now 980 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-612 **The compiled export check compares an exported trait's or object's own `where` clause with the component's.** A component's `trait Lab[\T\]` does not satisfy an api's `trait Lab[\T\] where { type L = T }`: 'due to different where clauses' (`ExportChecker.equalTraitTypeHeaders`, by `equalOptWhereClauses`: the bindings by name, bounds and kind, the constraints in order, an alias by its scanned text, F-550). It builds the specification's rule that a declaration with the same header satisfies an exported one (`Specification/basic/components/source-code.tex`, "Export Statements"). Limits: a method's `where` clause (R-1656) and an extends entry's (R-1657) are not compared; the checker refuses a component's untyped parameter that its api types beside a parameter of an array type (R-1658); walk compares no header (R-841). Test: `compiler_tests/XXXExportTraitWhereClause.test`. Detail: `compile-ladder/rung-front-alias-export-third/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-22 16:31Z · added · from `explorations/compile-ladder/rung-front-alias-export-third/REPORT.md`, "What changed and why" · from `explorations/compile-ladder/rung-front-alias-export-third/SKEPTIC.md`, "Finding 1: the scan stopped before a type on the next line (fb9cfff878)" · by climb batch 42d gather: climb batch 42d's rung A3, its record's facts: an exported alias compared by its scanned text (R-1590, R-1591 fixed), a static parameter or where alias named as a type of its reach refused (R-1592 fixed), an exported header's where clause compared (R-1593 fixed) (cites [S121], [S122])

Report sections that the entry cites: [S173] `Specification/basic/components/source-code.tex`, "Export Statements"; [S121] `compile-ladder/rung-front-alias-export-third/REPORT.md`, "What changed and why".

## F-613, added

- Size: at the base none; at the landing 1833 characters; now 1833 characters, over 600.
- Section now: "Execution model".

Now:

- F-613 **On the compiled task pool, a task that joins a task that another worker took blocks with no thread added while the pool's other workers wait in a synchronizer that fork/join does not know, and a task left in the joiner's queue waits for a worker to come free.** `FortressTaskRunnerGroup` is a plain `ForkJoinPool` of `FORTRESS_THREADS` threads (`ProjectFortress/src/com/sun/fortress/runtimeSystem/FortressTaskRunnerGroup.java:31-34`). On OpenJDK 25.0.5.1, with three workers waiting at a `CyclicBarrier` and a fourth task in the joiner's queue, the join lowered the pool's active count from 4 to 3 and kept its size at 4; a join of a task still in the joiner's own queue runs that task in place. The choice that a later worker would get wrong: a test whose N tasks must run at once on a pool of N threads forks N - 1 and runs one in place, as generated code runs a group's first arm (`CodeGen.genParallelExprs`), never forks all N and joins before they meet. Limits: seen with `CyclicBarrier` only, in a JUnit test; where the tasks waited through `ForkJoinPool.managedBlock`, the pool grew from 4 threads to 6 and all ran. Generated code waits for another task only in its joins, and a transaction's back-off and its wait for the global lock spin (`BaseTask.delayTransaction`, `Transaction.waitForGlobalLock`); a worker can also block on a monitor, as the class loader's class-loading lock (F-25). No run shows a Fortress program meeting it. Test: `compiler/runtimeValues/ArrayStoreJUTest.java`, `testFourTasksAddIntoOneElementInsideAtomic`, in that shape; the behaviour itself was shown by a probe's runs at `e95e207f4e`, on a 2.10 GHz Xeon, family 6, model 207, booted 2026-12-21 01:30:40, and no gated test asserts it. Detail: `compile-ladder/rung-tests-array-store-barrier/REPORT.md`, "The probe", and its `SKEPTIC.md`.

History blocks of the range:

- Written by the gather: 2026-12-22 16:31Z · added · from `explorations/compile-ladder/rung-tests-array-store-barrier/REPORT.md`, "The probe" · by climb batch 42d gather: climb batch 42d's rung J, its record's fact: a join on the compiled task pool blocks with no thread added while the other workers wait in a synchronizer that fork/join does not know (R-1069's cause) (cites [S174])

Report sections that the entry cites: [S174] `compile-ladder/rung-tests-array-store-barrier/REPORT.md`, "The probe".

## P-46, changed

- Size: at the base 2355 characters; at the landing 2355 characters; now 2824 characters, over 600.
- Section now: "The one library and the compiled checker".

At the base:

- P-46 **A conversion only makes a call possible: it never changes which declaration runs when one already fits, except a numeral's own conversion.** The declaration that runs is chosen on the parameter types that each overload declares: first those that apply, then the most specific of them (P-45). A generic declaration applies if some type within its bounds takes the arguments. Only then is the chosen declaration instantiated by promotion: at the narrowest type into which its arguments coerce (P-74). So beside `op(a: Any, b: Any)`, `op[\T extends Number\](a: T, b: T)` applies to a call with a `ZZ32` and a `ZZ64`, at `T = Number`. It is the more specific, so it runs, at `ZZ64`. Why: the curator wants fast generic code that a JVM can specialise. The exception is a numeral at a call. A comparison of a number with a numeral answers by the number's value, and the programmer does not retype the numeral: `u = 0` is `true` for `u: NN32 = 0`, and no way that answers `false` is accepted. Of the ways to `true` that the review of them offers, the curator took its way B, whose rule is in the review's words, not his: a numeral is applicable to a parameter that fixes no type, at its default, and to a parameter whose type declares a coercion from the numeral's type, by that coercion (P-173); among the applicable declarations the most specific runs, and where two are not ordered, the one that the default fits. So `NN32`'s own `=` runs, and not the library's `=` over `(Any, Any)`, which the numeral fits at its default `ZZ32` and which answers `false` by `SEQV` (P-168). A value typed `Any` or `Number` fixes no type for the numeral beside it, which keeps its default. His own broader rule, to apply any conversion that reaches a specific declaration and to fall back to a plain one only when none does, so holds for a numeral's own conversion; for a value's coercion it is not taken. Walk and the compiled checker both infer static arguments with coercion, by the same promotion. The compiled path inserts the conversions statically. P-49 gives the order in which the checker tries a call. R-537: the compiled dispatch between two generic declarations of one name with different bounds. Detail: `reviews/numeral-equality-ways-2026-11-10.md`, "Way B. A numeral goes to the most specific declaration that takes it; the default is the last resort".

Now:

- P-46 **A conversion only makes a call possible: it never changes which declaration runs when one already fits, except a numeral's own conversion.** The declaration that runs is chosen on the parameter types that each overload declares: first those that apply, then the most specific of them (P-45). A generic declaration applies if some type within its bounds takes the arguments. Only then is the chosen declaration instantiated by promotion: at the narrowest type into which its arguments coerce (P-74). So beside `op(a: Any, b: Any)`, `op[\T extends Number\](a: T, b: T)` applies to a call with a `ZZ32` and a `ZZ64`, at `T = Number`. It is the more specific, so it runs, at `ZZ64`. Why: the curator wants fast generic code that a JVM can specialise. The exception is a numeral at a call. Beside a value of a known type it takes the value's type, at every call and not only in a comparison, so that nothing needs a conversion: `n = 7` and `7 = n` for `n: ZZ64` run `ZZ64`'s own `=`, and `f(n, 7)` runs `f(a: ZZ64, b: ZZ64)`, not `f(a: ZZ64, b: ZZ32)`. In the curator's words, "coercion comes into play only if there is a need for it". The numeral's default is for a place where nothing fixes a type (P-173), and chooses no declaration here. So `u = 0` is `true` for `u: NN32 = 0`, the programmer does not retype the numeral, and no way that answers `false` is accepted. Where no such value stands beside it, or no declaration takes it at the value's type but one over a wider type such as `Any`, the numeral goes to the most specific declaration that takes it, by its own conversion if need be, with its default as the last resort: `k(5)` runs `k(x: NN32)`, not `k(x: Any)`; `g(n, 5)` runs `g(a: ZZ64, b: ZZ32)`, not `g(a: Any, b: Any)`; and `h(1.5)` runs `h(x: RR64)`, not `h(x: RR32)`. The curator's own broader rule, to apply any conversion that reaches a specific declaration and to fall back to a plain one only when none does, so holds for a numeral's own conversion; for a value's coercion it is not taken. A value typed `Any` or `Number` fixes no type for the numeral beside it, which keeps its default. Where the only declaration is over `Any`, as at `n SEQV 7`, the numeral's type is the curator's to decide. Both paths depart: `n = 7` runs `ZZ64`'s `=` with a `ZZ32`, and `f = 0.1` is `false` for `f: RR32 = 0.1` (R-1628). Walk and the compiled checker both infer static arguments with coercion, by the same promotion. The compiled path inserts the conversions statically. P-49 gives the order in which the checker tries a call. R-537: the compiled dispatch between two generic declarations of one name with different bounds. Detail: `reviews/numerals-beside-typed-values-2026-12-22.md`, "4. The curator's rule"; its definition of a pair and its order of the declarations are the review's, not the curator's.

History blocks of the range:

- Written by a worker, at the coordinator's brief of 2026-12-22 (after the landing): 2026-12-22 19:15Z · rewritten · from `explorations/reviews/numerals-beside-typed-values-2026-12-22.md`, "2. The history" · by a worker, at the coordinator's brief of 2026-12-22: The numeral's rule in the curator's own words, in place of way B of `reviews/numeral-equality-ways-2026-11-10.md`, a review's rule that agents wrote in here on 2026-11-13. His words of 2026-12-22, 18:51:59 UTC, on this rule: "I think I gave you the good rules before", and "there is something in my position that caused this, that needs to be cleaned up". So it is decided, and no new choice of his. His messages, from the transcripts, dictation slips included. 2026-12-22T11:54:36Z: "when you are comparing a type ZZ64 variable n against the numeral, that the numeral needs to be of the same type in the comparison to avoid the need to convert or coerce it"; "That rule that goes to defaults is only meant for a declaration that is untyped, and you are assigning a numeral to it."; "And I don't want to carve out some kind of rule for comparison. The point is, when numerals are being operated in pairs with known types, they must always take the left side's type to avoid unnecessary work." 12:02:28Z: "do I need to spell a specific rule that when you can stay within the same type, we are fine?" and "So coercion comes into play only if there is a need for it." 2026-11-10T11:29:02Z: "we should not have to retype the 0 as NN32 just because the ZZ is our default we need to infer that the type in this comparison is between equal types if possible". 2026-11-09T16:44:17Z: "Yes. [...] There is no alternative here.", to the coordinator's 16:40:42Z, which held "the checker fixes `0` at `NN32` from the other operand and folds it; no pair". What left: a numeral applicable at its default to a parameter that fixes no type, as one way beside its own coercion; and, of two declarations that are not ordered, "the one that the default fits". What stays by his assent, in the coordinator's words: "A numeral goes to the most specific declaration that can take it, through its own conversion if needed. Its default type is the last resort.", option one of 2026-11-10T08:08:28Z, taken at 11:33:36Z ("So I think one is fine"), with its effects `k(5)` and a value typed `Any` as that message gave them; and `f(1.5)` at `RR64`, "Good. Makes sense." of 2026-11-16T06:57:10Z. `g(n, 5)` follows from option one and from his broader rule of 2026-09-28T13:51:00Z; it takes the place of P-173's `gg(5, w)`. He said "the left side's type"; that `7 = n` goes the same way is read from "between equal types" and "the other operand". `n SEQV 7` is left to him (review-queue item 713). Left out, as the review's and not his: the definition of a pair as two parameters of one declared type, and the tie rule of two declarations that are not ordered (cites [S175])

Report sections that the entry cites: [S176] `reviews/numerals-beside-typed-values-2026-12-22.md`, "4. The curator's rule".

## P-49, changed

- Size: at the base 982 characters; at the landing 982 characters; now 1155 characters, over 600.
- Section now: "The one library and the compiled checker".

At the base:

- P-49 **The compiled checker tries a call first by subtyping, without the expected type, and coerces its arguments only when that attempt is not kept.** The expected type is the type that the call's context requires. The checker's first attempt checks the call by subtyping alone, without the expected type. It keeps that attempt when its result converts to the expected type, by coercion if need be. If it does not keep that attempt, it tries coercion of the arguments, with the expected type. So a declaration that fits the arguments as they are is not passed over for one that coercion reaches. A call with a numeral argument is the exception: where the numeral's own coercion reaches a more specific declaration than the first attempt chose, that declaration runs, so `u = 0` for `u: NN32` is checked at `NN32`'s own `=`, with the numeral an `NN32` (P-46 gives the numeral's rule and its ground). Why: in the curator's words, coercion should be tried when there are no matches.

Now:

- P-49 **The compiled checker tries a call first by subtyping, without the expected type, and coerces its arguments only when that attempt is not kept.** The expected type is the type that the call's context requires. The checker's first attempt checks the call by subtyping alone, without the expected type. It keeps that attempt when its result converts to the expected type, by coercion if need be. If it does not keep that attempt, it tries coercion of the arguments, with the expected type. So a declaration that fits the arguments as they are is not passed over for one that coercion reaches. A numeral beside a value of a known type stands at that type already in the first attempt, so `n = 7` for `n: ZZ64` is checked at `ZZ64`'s own `=`; the checker departs, and reads the numeral at its default there (R-1628). The one exception to the order is a numeral's own conversion: where it reaches a more specific declaration than the first attempt chose, as `k(x: NN32)` beside `k(x: Any)` for `k(5)`, that declaration runs (P-46 gives the numeral's rule and its ground). Why: in the curator's words, coercion should be tried when there are no matches.

History blocks of the range:

- Written by a worker, at the coordinator's brief of 2026-12-22 (after the landing): 2026-12-22 19:15Z · rewritten · from `explorations/reviews/numerals-beside-typed-values-2026-12-22.md`, "2. The history" · by a worker, at the coordinator's brief of 2026-12-22: The sentence on a numeral argument, written in on 2026-11-13 as what a review's way B requires, in the curator's own rule: a numeral beside a value of a known type takes the value's type (P-46's block of this minute gives his messages: 2026-11-09T16:44:17Z, 2026-11-10T11:29:02Z, 2026-12-22T11:54:36Z and 12:02:28Z, and 18:51:59Z, by which it is decided). He did not word the checker's order. The first attempt is the one without a conversion, and his words are that the numeral is of the value's type "to avoid the need to convert or coerce it", so it stands there from the first attempt. The exception that stays, a numeral's own conversion that reaches a more specific declaration, is option one of 2026-11-10T08:08:28Z, taken at 11:33:36Z; its example was `u = 0`, which needs no exception under his rule, and is now `k(5)` (cites [S175])

## P-173, changed

- Size: at the base 3896 characters; at the landing 3896 characters; now 3870 characters, over 600.
- Section now: "Numbers".

At the base:

- P-173 **A numeral converts where it stands: where its place fixes a type, into that type at compile time from its exact value; where nothing fixes one, into the machine default, a `ZZ32`, or a `ZZ64` or `ZZ` when its value does not fit, and with a radix point an `RR64`.** A place fixes a type when its declared type has a coercion from the numeral type, as the number types have and a program's own type may (P-174); `Any`, `Object`, `Number`, an unbounded type parameter and no declared type take the default. So `x = 3` is a `ZZ32`, and `x SEQV z` is `true` for `z: ZZ32 = 3`; `bigN = 3000000000` is a `ZZ64` at its binding (R-946). An array literal at a place whose declared type is an array type stands at that type's element type, so each of its numerals converts into it: `g: RR64[3] = [0 1 3]` holds 0.0, 1.0 and 3.0, and `q: QQ[2] = [0.5 1.5]` holds 1/2 and 3/2. The default applies to a numeral, a literal after the fold, never to an expression of a numeral type, and a `nat` parameter used as a value is a `ZZ32` where it is a size (P-40), and, where it is one of a numeral type's four numbers, converts where it stands, a `ZZ` where nothing fixes a type (P-174). A type parameter that several numerals fix, where no other argument and no expected type fixes it, takes the narrowest default that holds every value, an `RR64` where any has a radix point, each numeral converting into it exactly; a float numeral whose conversions into `QQ` and `RR64` tie reads `RR64`. At a typed place the conversion is exact or rounds once (P-76, P-172), and a numeral outside the type's range is refused statically; walk converts from the exact value at the same places, place by place, before it runs the checker (P-12). An expression of numerals alone folds exactly before the checker into a signed constant, which defaults as an integer numeral, as a `QQ` for a quotient, or as an `RR64` with a radix point: so `x = 7/2` is a `QQ`, `1/2 = 0.5` is `true`, and `-2147483648`, prefix minus on a numeral, folded, is a `ZZ32`. `gg(5, w)`, with `gg` declared at `(ZZ32, T)` and at `(Any, Any)`, runs the `ZZ32` declaration (P-49). The parameter types of the declaration that a call runs are places that fix a type, and a numeral argument goes to the most specific declaration that takes it, by its own conversion if need be, with its default as the last resort: `u = 0` is `true` for `u: NN32 = 0`, the numeral an `NN32` at `NN32`'s own `=` (P-46 gives the rule and its ground; R-1016 holds where walk departs, and R-1017 where both paths do). Why: the design completes the Working Draft's, whose numerals have types of their own so that a library decides by coercions how they meet other types (P-174 gives that ground). It bends P-26 in two places, the numeral types, whose names and static parameters are the Draft's (P-174), and the places that fix no type, where the compiler's prelude, the team's later word, keeps the numeral's own type; the curator takes the bend by his right to finish the specification. He declined exact defaults, `ZZ` and `QQ` (the 2012 restart gives `NN` and `QQ`, `literals.tick:25`), since microGPT's untyped hyperparameters (`MicroGptFlat.fss:18`) would then be rationals and every untyped index would need `asZZ32`. The Draft's text that it contradicts, for Appendix I: numerals "not directly converted" and "polymorphic" (`Specification-1.0-frozen/basic/expressions/literals.tex:132-141`) at places that fix no type, and a `nat` parameter usable wherever an `NN32` variable is (`basic/trait-parameters.tex:84-86`); P-174 names the binary chapter's, which it leaves out. What it keeps and changes in form: the judgement's section 3, but for the numeral types' form, which P-174 holds. Detail: `reviews/literal-design-judgement-2026-11-08.md`, sections 1 to 6 and the 42 test programs of its appendix; the prototype, `compile-ladder/plan-29/probes/literal-default.md`.

Now:

- P-173 **A numeral converts where it stands: where its place fixes a type, into that type at compile time from its exact value; where nothing fixes one, into the machine default, a `ZZ32`, or a `ZZ64` or `ZZ` when its value does not fit, and with a radix point an `RR64`.** A place fixes a type when its declared type has a coercion from the numeral type, as the number types have and a program's own type may (P-174); at a call, a value of a known type beside the numeral fixes its type too (P-46). Elsewhere, at `Any`, `Object`, `Number`, an unbounded type parameter and no declared type, the numeral takes the default. So `x = 3` is a `ZZ32`, and `x SEQV z` is `true` for `z: ZZ32 = 3`; `bigN = 3000000000` is a `ZZ64` at its binding (R-946). An array literal at a place whose declared type is an array type stands at that type's element type, so each of its numerals converts into it: `g: RR64[3] = [0 1 3]` holds 0.0, 1.0 and 3.0, and `q: QQ[2] = [0.5 1.5]` holds 1/2 and 3/2. The default applies to a numeral, a literal after the fold, never to an expression of a numeral type, and a `nat` parameter used as a value is a `ZZ32` where it is a size (P-40), and, where it is one of a numeral type's four numbers, converts where it stands, a `ZZ` where nothing fixes a type (P-174). A type parameter that several numerals fix, where no other argument and no expected type fixes it, takes the narrowest default that holds every value, an `RR64` where any has a radix point, each numeral converting into it exactly; a float numeral whose conversions into `QQ` and `RR64` tie reads `RR64`. At a typed place the conversion is exact or rounds once (P-76, P-172), and a numeral outside the type's range is refused statically; walk converts from the exact value at the same places, place by place, before it runs the checker (P-12). An expression of numerals alone folds exactly before the checker into a signed constant, which defaults as an integer numeral, as a `QQ` for a quotient, or as an `RR64` with a radix point: so `x = 7/2` is a `QQ`, `1/2 = 0.5` is `true`, and `-2147483648`, prefix minus on a numeral, folded, is a `ZZ32`. The parameter types of the declaration that a call runs are places that fix a type, and P-46 says which declaration runs for a numeral argument: `f = 0.1` is `true` for `f: RR32 = 0.1`, the numeral an `RR32` at `RR32`'s own `=`. Both paths depart beside a typed value (R-1628) and at a type parameter without a bound (R-1017), and walk departs beside a value typed `Any` (R-1016). Why: the design completes the Working Draft's, whose numerals have types of their own so that a library decides by coercions how they meet other types (P-174 gives that ground). It bends P-26 in two places, the numeral types, whose names and static parameters are the Draft's (P-174), and the places that fix no type, where the compiler's prelude, the team's later word, keeps the numeral's own type; the curator takes the bend by his right to finish the specification. He declined exact defaults, `ZZ` and `QQ` (the 2012 restart gives `NN` and `QQ`, `literals.tick:25`), since microGPT's untyped hyperparameters (`MicroGptFlat.fss:18`) would then be rationals and every untyped index would need `asZZ32`. The Draft's text that it contradicts, for Appendix I: numerals "not directly converted" and "polymorphic" (`Specification-1.0-frozen/basic/expressions/literals.tex:132-141`) at places that fix no type, and a `nat` parameter usable wherever an `NN32` variable is (`basic/trait-parameters.tex:84-86`); P-174 names the binary chapter's, which it leaves out. What it keeps and changes in form: the judgement's section 3, but for the numeral types' form, which P-174 holds. Detail: `reviews/literal-design-judgement-2026-11-08.md`, sections 1 to 6 and the 42 test programs of its appendix; the prototype, `compile-ladder/plan-29/probes/literal-default.md`.

History blocks of the range:

- Written by a worker, at the coordinator's brief of 2026-12-22 (after the landing): 2026-12-22 19:15Z · rewritten · from `explorations/reviews/numerals-beside-typed-values-2026-12-22.md`, "2. The history" · by a worker, at the coordinator's brief of 2026-12-22: Three places brought to the curator's own rule, that a value of a known type beside a numeral fixes its type, and that the default is, by his 2026-12-22T11:54:36Z, "only meant for a declaration that is untyped" (2026-11-08T22:40:13Z: "We'll go with machine defaults. When the type is not declared."); P-46's block of this minute gives his other messages. One: the places that fix a type gain the value beside the numeral. Two: `gg(5, w)`, with P-49 as its ground, goes. Its result stands, and its ground is that the declaration at `(ZZ32, T)` is the most specific that takes the numeral, not that the default fits it; read as the second, it brought the free default back on 2026-11-09. P-46 gives the same case as `g(n, 5)`; the tests that hold it are `compiler_tests/NumeralMostSpecificCompiled`, `tests/NumeralMostSpecificWalk` and `one_library_tests/InferO2Pos`. Three: which declaration runs for a numeral argument is P-46's alone, so its restatement here, in a review's words, goes; the example is `f = 0.1`, which the tree answers wrongly (R-1628) (cites [S175])

## P-207, added

- Size: at the base none; at the landing 571 characters; now 571 characters.
- Section now: "The standard and the sources".

Now:

- P-207 **A batch's rungs are fixed when it is planned: it is packed with many rungs, and it does not extend itself from run to run.** Whatever the count of rungs is when the planning ends, those rungs are the contents of the batch. To pack a batch to the brim is to plan many rungs into it, never to design an endless run. Why: a run without an end is a bad idea, and planned batches are the revival's proven way of working. It applies to the planning of each batch, and to a batch while it runs: no run, and nothing that a run finds, adds a rung or a further run to it.

History blocks of the range:

- Written by curator: 2026-12-22 07:25Z · added · by curator: his words of 2026-12-22, about 07:1x and 07:2x UTC in chat, cleaned of dictation: "Yes, we should definitely go back to our proven way of working. An endless run is a bad idea. So we should close after run 4 and then decide on what work has which priority if we continue. Like maybe we will squeeze one more climb batch organized around cleanup, but not as an ever-growing self-feeding loop."; "when I say pack it to the brim, it just means we do not design endless run. We design run packed with many rungs, but that number of rungs is fixed and not self-extending into next run and next run and next run. When we do the planning, whatever is the count of rungs, that is the contents of the batch." That climb batch 42 closes when its run 4 lands, and what follows it, is a plan, which PLAN holds. "Nothing that a run finds adds a rung" rests on his "not as an ever-growing self-feeding loop"; that such a find goes to the gap ledger and waits for the next planning is the coordinator's reading, which PLAN holds and marks

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] explorations/reviews/architecture-debt-2026-12-22/runtime.md, "7. The standing items"

`facts-extract.sh 'doc:explorations/reviews/architecture-debt-2026-12-22/runtime.md#7. The standing items'`

explorations/reviews/architecture-debt-2026-12-22/runtime.md:233-257, 2912 bytes, cut at 2500.

~~~~
## 7. The standing items

**Defects.** Two new ones, each run on the base build `e95e207f4e`, compiled against the one library, and right under walk. Neither is in the ledger (`ledger.py find` for `zero`, `subarray`, `NoSuchMethodError` and `AbstractMethodError`). The brief lets me write no row.
1. A dotted method or getter of a built-in number, called in a generic body on a value of the type parameter, dies with `NoSuchMethodError`: `z[\T extends { Number, MultiplicativeRing[\T\] }\](v: T): T = v.zero` at `RR64`; in the library, `matrix[\RR64,2,2\](1.5)`. `asString` alone works. Kin: R-1101.
2. A generic dotted method that a subtrait declares again with a narrower result type has no body at the supertrait's: `part(r: ReadableArray1[\RR64,0,4\]): ReadableArray1[\RR64,0,2\] = r.subarray[\0,2,1\](1)`, called on a vector, dies with `AbstractMethodError`. Kin: R-1464, R-724.

Read in the code, no run shows it: T9's two; a dispatch method of `FlatArrays`' `Diag.mul` tests the class `FlatArrays$Matrix$RTTIi`, which nothing defines.

**Sentences of the specification made false.** None.

**Decisions.**
- I ran small programs (one compile of about 8 s each, and runs) at the lowest priority, though the brief forbids builds, suites and heavy work. The cost of a new array length and the defects could not be read from the code. The size loop ran longer than I expected, 131 s, and I stopped it.
- I compiled the ten changed lines of T1 in a scratch folder ahead of the build on the class path, to measure them. No tree was changed.
- T3 is given as a half of `codegen.md`'s G3, not as a finding of its own, since the two reports met there.

**For FACTS.**
1. *Compiled against the one library, the first `array[\RR64\](k)` at a new length `k` stamps 83 classes and costs about 110 ms, and later ones about 0.06 ms.* 42 of the 83 are the array traits at seven other number types, from `array1`'s `typecase`. Measured once at lengths 1 to 800 on the machine of section 1. The choice that a worker would get wrong: taking an array of a run-time length as cheap in a loop or a test. Section 2, T1.
2. *F-57's clause on `x.zero` is wrong for the compiled path under the one library*: it says that `x.zero` and `x.one` give a number of type `T` on both paths, "by reading, not measured"; `x.zero` dies at `RR64` (defect 1).
3. *A hello program compiled against the one library loads 1,024 classes of the syntax tree at run time*, through `NamingCzar`, which the loader's writer of descriptor class
~~~~

## [S2] explorations/reviews/architecture-debt-2026-12-22/runtime.md, "T2. The loader substitutes text, and text does not say where it stands"

`facts-extract.sh 'doc:explorations/reviews/architecture-debt-2026-12-22/runtime.md#T2. The loader substitutes text, and text does not say where it stands'`

explorations/reviews/architecture-debt-2026-12-22/runtime.md:67-87, 3834 bytes, cut at 2500.

~~~~
### T2. The loader substitutes text, and text does not say where it stands

**What is wrong.** When the loader stamps `T := RR64`, it replaces `T` by `com/sun/fortress/compiler/runtimeValues/FRR64` wherever `T` is written. But a built-in type has several JVM names. `FRR64` is the class that holds the `double`, and it is right in a descriptor. The type's methods are in another class, `fortress/FortressLibrary$RR64`. The code generator knows that when it sees the type (`payloadObjectClass`, `compiler/codegen/CodeGen.java:700-705`). It cannot know it for a type parameter, and the team marked the spot: "BUG HERE. When receiverType is a VarType, we are forced to guess ... I think we have an opportunity to figure this out at template rewriting time" (`:682-689`). The loader corrects the kind of the call, not its owner (`runtimeSystem/MethodInstantiater.java:248-284`).

So a generic body cannot call a method of a built-in number (measured, a new defect):

    z[\T extends { Number, MultiplicativeRing[\T\] }\](v: T): T = v.zero

`z[\RR64\](2.5)` prints 0.0 under walk and dies compiled against the one library: `NoSuchMethodError: ... FRR64.zero()`. The same shape over a program's own value object, with a trait of its own, runs. The library itself does this: `matrix[\RR64,2,2\](1.5)` dies the same way, at `v.zero` (`Library/FortressLibrary.fss:3457`). R-1101 was the same fault at one method, `asString`. It was closed by writing `asString` into the hand-written base class `FValue`, which cures one name.

The same root shows elsewhere. The loader decides what a class is by looking for characters and prefixes in its name (`InstantiatingClassloader.java:300-371`), and code beside it adds a case for each spelling that does not fit: `ConcreteTuple` for `Tuple` (`MethodInstantiater.java:98`), `AbstractArrow` for `Arrow`, a snowman for `()`, digits for a size.

**What it has cost.** Rows whose cause is two spellings of one type, or a type or size with none: R-494, R-1101, R-1279, R-1300, R-1371 and R-1388, closed; R-339 (`()` as a static argument), R-408 (a vector class whose descriptor object has another name), R-559 (an intersection), R-995 and R-1595, open. Two caches of instances returned a wrong instance because their keys were hashes, one of the text and one of serial numbers (R-1490, R-1496).

**The design.**
1. A call on a value of a type parameter names, as its owner, the trait that declares the method, at its instance: `MultiplicativeRing⟦T⟧.zero`. That is an 
~~~~

## [S3] explorations/reviews/disk-caches-2026-12-22/REPORT.md, "2.1 Who writes and who reads"

`facts-extract.sh 'doc:explorations/reviews/disk-caches-2026-12-22/REPORT.md#2.1 Who writes and who reads'`

explorations/reviews/disk-caches-2026-12-22/REPORT.md:78-110, 3302 bytes, cut at 2500.

~~~~
### 2.1 Who writes and who reads

Traced with `strace`, for a program `UseShapes` of 13 lines that imports an api `Shapes` (`scripts/e0-trace.sh`, folded):

| command | reads from the folder | writes to it |
|---|---|---|
| `compile`, first time | 4 library apis; `CompilerBuiltin.tfs`, 8.3 MB, for the numerals | trees of the program, of `Shapes`' api and of `Executable`; `UseShapes.jar` |
| `compile`, again | 6 apis and the program's own tree, 1.0 MB | nothing |
| `typecheck`, first time | apis only | the same tree files as `compile`, no jar |
| `run` | the 6 jars | nothing |
| `link` | all of the above, and the 4 library components' trees, 13.6 MB | the missing components' trees and jars; 18 wrapper classes; one api entry for the Java helpers |
| `walk`, again | 32 parsed trees, 16.8 MB, and 15 rewritten ones, 12.4 MB | nothing |
| `parse`, `api` | nothing | logs only |

**Where in the code:**

- *Trees of `analyzed_cache` and `interpreter_parsed_cache`:* written by `CacheBasedRepository.addApi` and `addComponent` (`repository/CacheBasedRepository.java:104-141`), after all phases of the command have passed; read by `getApi` and `getComponent` (`:65-102`), and by `NumeralCoercionFold.cached`.
- *`interpreter_cache`:* `ComponentWrapper` writes it at `interpreter/env/ComponentWrapper.java:112`, before the environment is built that checks the overloading, and reads it at `:53-57`. It is valid if it is no older than the entry of the other folder.
- *Jars:* opened by the code generator at its start (`CodeGen.java:482`), so a compile that stops there leaves an empty jar in the place of a good one. Read by the run's class loader through the class path, and by `ManglingClassWriter.componentJar`.
- *Wrappers:* written by the phase CODEGEN for each Java class that a compiled unit imports (`compiler/phases/CodeGenerationPhase.java:78-99`), again at each compile that meets it.

**What to note:**

- **Walk reads each component twice**, the parsed tree and the rewritten one: 29 MB for a program that prints three numbers.
- **`compile` compiles one component.** It never builds the components that the program needs. `link` does, the library included. From an empty folder, `fortress link UseShapes.fss` built the four library components, `Shapes` and the program, and the program ran (`scripts/e12-link-builds-the-library.sh`). So the five commands of the library order can be one.
- **`run` checks nothing.** It puts every jar of the folder on the class path (`bin/run_classpat
~~~~

## [S4] explorations/reviews/disk-caches-2026-12-22/REPORT.md, "3.4 The errors"

`facts-extract.sh 'doc:explorations/reviews/disk-caches-2026-12-22/REPORT.md#3.4 The errors'`

explorations/reviews/disk-caches-2026-12-22/REPORT.md:206-210, 821 bytes.

~~~~
### 3.4 The errors

- **A half entry** (`scripts/e8-torn.sh`). Walk was killed while it wrote `FortressLibrary`'s api entry. The next two walks: "bug! Error reading node type FnHeader", exit 1. With `CompilerBuiltin`'s tree cut in half, a compile prints `java.io.EOFException` three times, exits 0 and writes other bytecode.
- **A helper's method renamed** (`scripts/e11-helper.sh`). `compile` exits 0, and `run` dies with `NoSuchMethodError`. From an empty folder the compile refuses: "names no static helper". The hash in `depends/` leaves out the names (`ForeignJava.java:419-436`).
- **The folder is worked out twice**, in Java and in two shell scripts. With `JAVA_FLAGS="-Dfortress.caches=F"`, the example in `default_repository/configuration`, `compile` writes to F and `run` looks elsewhere: "Could not load Step".
~~~~

## [S5] explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md:11-63, 7709 bytes, cut at 2500.

~~~~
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
| `BaseTask`'s descriptor | text at `CodeGen.java:755`, `:6796`, `:6798`, `:6870`, `VarCodeGen.java:6
~~~~

## [S6] explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md, "4. The cast after a cell's read: the programs, and the step stopped"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md#4. The cast after a cell's read: the programs, and the step stopped'`

explorations/compile-ladder/rung-compiled-template-rule-cell-names/REPORT.md:118-160, 6586 bytes, cut at 2500.

~~~~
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

`CellArrowCaptured` is the same with the read inside a function expression, `g = fn (): ZZ32 => f(3)`, then `g()`; `CellArrowTop` declares `var f: ZZ32 -> ZZ32 = fn (x: ZZ32): ZZ32 => 1` at the top level; `CellArrowField` an `object Holder(var f: ZZ32 -> ZZ32)` whose method assigns
~~~~

## [S7] explorations/compile-ladder/repair-r1-atomic-static/REPORT.md, "1. The cell's payload type is the language's top type, not `FValue`"

`facts-extract.sh 'doc:explorations/compile-ladder/repair-r1-atomic-static/REPORT.md#1. The cell's payload type is the language's top type, not `FValue`'`

explorations/compile-ladder/repair-r1-atomic-static/REPORT.md:86-94, 2251 bytes.

~~~~
### 1. The cell's payload type is the language's top type, not `FValue`

The inherited edit stored the value in the cell as a `runtimeValues.FValue`, which is an abstract *class* (`runtimeValues/FValue.java:13`), and that regressed a program that works on the base tree: a top-level mutable variable of arrow type. A compiled closure's class is not a subclass of `FValue`, so the verifier rejected the store -- `VerifyError: Bad type on operand stack ... 'P12Arrow$\=fn@8...' is not assignable to 'com/sun/fortress/compiler/runtimeValues/FValue'` (`probes/probe-types-postedit.txt`, against `probes/probe-types-preedit.txt` where the same program prints `f(1) = 3`).

The same store already existed for *local* mutable variables, so I probed that as the control: `probes/P15LocalArrow.fss` and `P16LocalArrowTask.fss` fail with the same `VerifyError` on the base tree (`probes/failure-before-edit.txt`). The cell's payload type was too narrow to hold a Fortress value, and the top-level case was not special.

The alternatives were: (a) widen the payload to the language's top type; (b) keep `FValue` and fall back to the old bare-`PUTSTATIC` representation for the types that do not fit, keeping two representations and leaving `atomic` silently non-transactional for a variable of arrow type; (c) leave the regression and record it. I took (a). It is the only one of the three that gives `atomic.tex:38-42` for every type of variable, it removes rather than adds a special case, and as a side effect it fixes the pre-existing defect for local mutable variables of arrow type. Its cost is that it changes two runtime signatures, so every compiled class that mentions them must be rebuilt -- which the cache wipe in the recipe already does -- and that the verifier no longer type-checks the payload, since assignability to an interface is not checked at verification time; the probes do that instead.

`fortress.AnyType.Any` rather than `java.lang.Object`: it is the type the language gives every value, `FValue` implements it (`FValue.java:13`), a generated arrow interface extends it (`InstantiatingClassloader.java:979-987`, directly when its parameters are all objects and transitively otherwise), and it says in the signature what the cell holds.
~~~~

## [S8] explorations/compile-ladder/rung-codegen-runtime-small-defects/REPORT.md, "1. What changed, and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-codegen-runtime-small-defects/REPORT.md#1. What changed, and why'`

explorations/compile-ladder/rung-codegen-runtime-small-defects/REPORT.md:13-37, 3976 bytes, cut at 2500.

~~~~
## 1. What changed, and why

Each row has its own commit, test first, in the section's order.

| row | commit | file and member | change |
|---|---|---|---|
| 790 | 2cd6969a38 | `NamingCzar.extendsClauseToInterfaces` (`NamingCzar.java:914-916`) | the array of interface names goes through a `LinkedHashSet`: a repeated name is dropped, the first kept in its place. Both callers (`CodeGen.java:5029`, `:6058`) read only the array and its first element. |
| 396 | b064b44a98 | `LocalMutableVar.pushValue`, `MutableTaskVarCodeGen.pushValue` (`VarCodeGen.java:560`, `:743`), new `castCellValue` (`:455-462`) | a tuple-typed cell value is cast by `generalizedCastTo(mv, jvmBoxedTypeName(type))`, the boxed tuple class, where `CHECKCAST jvmTypeDesc(type, false)` named the element descriptors. The store side needed nothing: the test assigns and reads. |
| 413 | cdf52976b6 | `OverloadSet.generateRTTIfromStaticType`, `isGeneric` (`OverloadSet.java:1912-1922`, `:1941-1942`) | the measured six-line patch, by hand at today's lines: a literal size argument by `MethodInstantiater.sizeReference`; the stem's RTTI factory by `CodeGen.stemFromId` and `Naming.stemClassToRTTIclass` in place of the instance descriptor's; an `IntArg` holding an `IntRef` is generic. |
| 889 | b361ed31c5 | `CodeGen.generateTypeReference` (`CodeGen.java:6755-6756`, `:6784-6785`) and new `generateAnyTypeReference` (`:6693-6699`) | a tuple's or an arrow's `AnyType` element is emitted as the singleton of `Any`'s RTTI class, the plain argument's case, where it was passed back with a null name. |
| 368 | 12b36526f7 | `FortressMethodAdapter.visitMethod` (`FortressMethodAdapter.java:262-264`) | a method whose access has `ACC_PRIVATE` is skipped, as `<init>` and `<clinit>` are. No wrapper can call another class's private method. |
| 366 | c4c80302ad | `MethodInstantiater.rttiReference` (`MethodInstantiater.java:131-136`) | where no static argument is left after the opr ones are moved into the stem's name, the stem's RTTI singleton is read, as the non-generic branch reads it, where `factory()` was called. |
| spec | cc525a4713 | `Specification/appendices/changes.tex:6615-6616` | the clause on R-366 removed; the clause on bool kept. With it the new expected failure `tests/XXXOprParamMethodWalk.fss` (R-1157). |
| list | c6ce27eb19 | `explorations/compile-ladder/gate/suite-compiled.tsv` | five programs moved from the prelude to the one library (section 6). |

The tests, each promoted from its `XXX` test (old name, new 
~~~~

## [S9] explorations/compile-ladder/rung-library-scalar-float/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-scalar-float/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-library-scalar-float/REPORT.md:15-23, 2134 bytes.

~~~~
## 1. What changed and why

**R-1343, `strToFloat`'s exponent** (`Library/FortressLibrary.fss:4905-4922`). The base summed the code points of every character but a sign and the point, so `E`, `-` and the exponent's digits were read as digits, with no error: `strToFloat("4.760494799422893E-5")` was 4.760494799422895. The function now splits the string at the first `E`, else the first `e`, into a mantissa and an exponent read by `strToInt` (which reads `+` and `-` as the sign); it sums the mantissa's digits into an exact `ZZ` as before, and divides by `10^(|frac| - ex)` or multiplies by `10^ex` into one exact `QQ` quotient before its one `.asRR64`. A string without `E` or `e` takes the old path unchanged.

**R-1355, fork L1's refusal** (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:489-527`, `:529-556`). Section 3.

**R-1342, the sized scalar extension** (`Library/FortressLibrary.fsi:2867-2890`, `Library/FortressLibrary.fss:3313-3343`). `+`, `-`, `MIN` and `MAX` between a `Matrix[\T,n,m\]` and a `T`, either way round, eight declarations in the api's scalar extension block, its comment rewritten, and eight bodies in the component after `Matrix`'s scalar `DOT` and juxtaposition, each `cast[\Matrix[\T,n,m\]\](me.map[\T\](fn (e: T): T => e + other))` and alike, the form of `Matrix`'s own `+`, `-` and `scale` (`Library/FortressLibrary.fss:3132-3137`). `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, `Matrix`'s own bound, with `StandardMin[\T\]` or `StandardMax[\T\]` added for `MIN` and `MAX`. The eight at a `Vector[\T,n\]` are left out: section 4. The block's note on `-` (`Library/FortressLibrary.fsi:2875-2877`) now says that `-` is the only operator whose two orders differ, as the block holds sixteen.

**R-1263, `String`'s `||`** (`Library/FortressLibrary.fsi:2658-2660`). The api's trait `String` declares `opr ||(self, b:(Any,Any,Any,Any)):String` and the five- and six-element forms, the component's three (`Library/FortressLibrary.fss:4727-4732`). `FlatString`, compiled against the api, now implements them, and the compiled `println(a: Any)`'s `"" a` finds them.
~~~~

## [S10] explorations/compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-library-small-integers-rr64-ranges/REPORT.md:15-43, 5689 bytes, cut at 2500.

~~~~
## 1. What changed and why

**R-1565: the four types into RR64, = both ways** (d39556f460). P-74 as read anew on 2026-12-20: into a float, an exact conversion is a coercion into RR64 where it leaves one narrowest type, none into RR32. RR64 declares `coerce(x: ZZ8)`, `coerce(x: ZZ16)`, `coerce(x: NN8)` and `coerce(x: NN16)` beside `coerce(x: ZZ32)` (Library/FortressLibrary.fsi:296-301), each `= x.asRR64` as ZZ32's (Library/FortressLibrary.fss:388-392), and `opr =` at each of the four (Library/FortressLibrary.fsi:330-333, `do c: RR64 = b; (self = c) end` as at ZZ32); each of the four declares `opr =(self, b:RR64)` (ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:223, :294, :365, :436; .fss:443, :566, :688, :810; `do c: RR64 = self; (c = b) end`, as ZZ32's at Library/FortressLibrary.fss:941). No coercion into RR32 and none from NN32 into RR64 (section 13). The code generator's `NUMBER_CONVERSIONS` needs no row: the four coercions are library code, `x.asRR64`, not a numeral's conversion (the brief, read at its amendment); CodeGen.java is not edited.

**Item 663's carry: the checked shift `<<<`** (ee653af8f0). `abstract opr <<<(self,b:AnyIntegral):I` in Integral beside LSHIFT and RSHIFT (Library/FortressLibrary.fsi:526; body declaration .fss:833). On each of the nine types two declarations, as LSHIFT's pair: `opr <<<(self,b:ZZ32)` bound by `builtinPrimitive` to the type's checked helper, and `opr <<<(self,b:AnyIntegral) = self <<< count(b)` with the count function that the type's LSHIFT already calls:

| type | api | `ZZ32` count bound to | `AnyIntegral` count through |
|---|---|---|---|
| ZZ32 | FortressLibrary.fsi:698-699 | simpleIntArith.intShift | shiftCount32 |
| ZZ64 | FortressLibrary.fsi:789-790 | simpleLongArith.longShift | shiftCount32 |
| NN64 | FortressLibrary.fsi:610-611 | simpleUnsignedLongArith.unsignedLongShift | shiftCount32 |
| ZZ | FortressLibrary.fsi:875-876 | body `shift(self, b)` | body `shift(self, b)` |
| NN32 | FortressBuiltin.fsi:188-189 | simpleUnsignedIntArith.unsignedIntShift | countNN32 |
| ZZ8 | FortressBuiltin.fsi:262-263 | simpleByteArith.byteShift (new) | countNN32 |
| ZZ16 | FortressBuiltin.fsi:333-334 | simpleShortArith.shortShift (new) | countNN32 |
| NN8 | FortressBuiltin.fsi:404-405 | simpleUnsignedByteArith.unsignedByteShift (new) | countNN32 |
| NN16 | FortressBuiltin.fsi:475-476 | simpleUnsignedShortArith.unsignedShortShift (new) | countNN32 |

19 api lines, as the harvest counted (section 3.7). The four new helpers a
~~~~

## [S11] explorations/compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md, "2. Defects of the change, fixed"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md#2. Defects of the change, fixed'`

explorations/compile-ladder/rung-library-small-integers-rr64-ranges/SKEPTIC.md:15-47, 5009 bytes, cut at 2500.

~~~~
## 2. Defects of the change, fixed

### 2.1 MINNUMMAX and MINMAXNUM at signed zeros (settled), 80eeaba81f

The carried bodies compared with `<=`, so the two zeros kept the arguments' order: `0.0 MINNUMMAX -0.0` answered (0.0, -0.0), where `MINNUM` answers -0.0 and `MAX` 0.0. The pairs' own api comment, and the worker's decision 8 ("which gives the same pair"), say otherwise. Settled by the design's definition, `(a MINNUM b, a MAX b)` and `(a MIN b, a MAXNUM b)` (`explorations/reviews/harvest-items-2026-12-20.md:202-203`), under P-37 (a carried design is made correct), and by the library's own form, `MINMAX` on RR64 and RR32, `(self MIN b, self MAX b)` (`Library/FortressLibrary.fss:461`). Each body is now that form, two lines for four.

    Expected failure: IntegerMaxNumMinNum red, FAIL at 'RR64 0.0 MINNUMMAX -0.0 is MINNUM's -0.0 with MAX's 0.0': …
    explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/…/skeptic/s1 ProjectFortress/tests/IntegerMaxNumMinNum.fss
    FAIL: J32/0:Infinity : RR64 -Infinity : RR64 =/= J32/0:-Infinity : RR64 Infinity : RR64; RR64 0.0 MINNUMMAX -0.0 is MINNUM's -0.0 with MAX's 0.0
    Tests run: 1,  Failures: 1,  Errors: 0          (tree 2e96b6f9b0, 11:36 UTC on 2026-12-22)
    OK (2 tests)                                    (after the edit, 11:37 UTC, with SmallIntegerTypes)

### 2.2 The averages over two integer types, or with a numeral first (contested), 9724318cba

With the two bodies in `Integral` alone, `self` has the trait's type, into which nothing coerces. So a call whose first argument is not of the target type is refused on both paths, or runs at another type; the prelude's own pair answers it:

| call | prelude, compiled | one library at 2e96b6f9b0, walk | the same, compiled checker |
|---|---|---|---|
| `floorAverage(z, w)`, ZZ32 with ZZ64 | ZZ64 7 | refused, as the next row's | refused, '(Integral[\I\], I)->I is not applicable to an argument of type (ZZ32, ZZ64)' |
| `floorAverage(3, w)`, a numeral with ZZ64 | ZZ64 6 | refused, 'Failed to find any matching overload, args = (3: ZZ32,9: ZZ64)' | refused |
| `floorAverage(3, a)`, a numeral with ZZ8 | (no ZZ8) | **ZZ32** 64, another type with no error | refused |
| `floorAverage(w, z)` | not run | ZZ64 7 | accepted |

Twelve of fourteen such calls in one program are refused by the checker (`File SkM.fss has 12 errors.`). It is the defect that R-517 was for `MINNUM` and `MAXNUM`, and the harvest's section 4.5, which reasons that `Integral` "alr
~~~~

## [S12] explorations/compile-ladder/rung-library-small-integer-types/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-small-integer-types/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-library-small-integer-types/REPORT.md:16-76, 5527 bytes, cut at 2500.

~~~~
## 1. What changed and why

The specification names ZZ8, ZZ16, NN8 and NN16 among its integers (types-vals-vars.tex:600-604), and P-196 builds
them now. Each is declared in FortressBuiltin beside NN32, as NN32 is: a `value object` extending `AnyIntegral` and
`Integral[\T\]` (FortressBuiltin.fsi:197, :262, :330, :398; FortressBuiltin.fss:398, :514, :633, :751), with

- its numeral coercion `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) = v`, a numeral out of range
  refused statically by the checker and when its place runs by walk (P-173);
- the checked getters `asZZ8`, `asZZ16`, `asNN8`, `asNN16`, `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ`, which
  keep the value or raise `IntegerOverflow` (P-161); the four new getters on each old integer type (ZZ32, ZZ64,
  NN64, ZZ in FortressLibrary, NN32 in FortressBuiltin); `bitsAsNN8` of ZZ8, `bitsAsZZ8` of NN8, `bitsAsNN16` of
  ZZ16 and `bitsAsZZ16` of NN16; and `asRR64`, the written conversion into RR64 that every number type declares (P-165);
- the comparisons, `MIN`, `MAX`, `MINMAX`, `MINNUM`, `MAXNUM`, `|self|`, and `=` with each type it coerces into and,
  on that type, with it (P-165);
- the arithmetic that `Integral` asks: `+`, `-`, the products, `DIV`, `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE`, `^`,
  the bitwise operators and the shifts, each raising `IntegerOverflow` past the range (P-73), with the wrapping
  (`DOT…`) and saturating (`BOX…`) forms (P-73, run 2's rung B), and `/` into QQ.

Each operation is a `builtinPrimitive` binding of a helper that takes and answers an int within the type's range
(P-58; fork X25): `nativeHelpers/simpleByteArith.java` (ZZ8), `simpleShortArith.java` (ZZ16),
`simpleUnsignedByteArith.java` (NN8) and `simpleUnsignedShortArith.java` (NN16), each a list of one-line methods
over its range, computed by `nativeHelpers/SmallIntegers.java`, and each holding its type's two transfer helpers,
`make<T>FromZZ32WithSpecialCompilerHackFor<T>ResultType` and `makeZZ32From<T>WithSpecialCompilerHackFor<T>ArgumentType`,
as simpleUnsignedIntArith holds NN32's. `=`, `<`, `BITAND`, `BITOR` and `BITXOR` bind ZZ32's own helpers
(simpleIntArith; the step 2 commit message also names "the text" among them, wrongly: each type's `asString` binds
its own class's `…ToString`), since a value's int is canonical: sign-extended for ZZ8 and ZZ16, zero-extended for NN8 and NN16,
so the int's order, equality and bitwise operations are the type's.

Each wider integer type, ZZ and QQ coerces
~~~~

## [S13] explorations/compile-ladder/rung-numerals-ranges-one-table/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-numerals-ranges-one-table/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-numerals-ranges-one-table/REPORT.md:11-37, 3978 bytes, cut at 2500.

~~~~
## 1. What changed and why

The goal: an integer numeral's range at each of the nine integer types is read from one table, in `runtimeSystem/Naming` beside `sizeOutOfKind`, by walk, the compiled checker and the desugarer, and no copy of the ranges is left among them (P-204, "Consolidate before complicating"; fork X32). No program's result changes.

**The table as made** (commit `6217afe73e`, step 1):

- `Naming.IntegerRange` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java:1323-1339`), a final class of two public final fields, `least` and `greatest` (`java.math.BigInteger`, each null where the type has none), and `public boolean holds(java.math.BigInteger v)`, whether `v` lies between them.
- `private static final Map<String, IntegerRange> INTEGER_RANGES` (`:1349-1360`), nine rows by name, each bound written as its decimal numeral: `ZZ8` -128 to 127, `ZZ16` -32768 to 32767, `ZZ32` -2147483648 to 2147483647, `ZZ64` -9223372036854775808 to 9223372036854775807, `NN8` 0 to 255, `NN16` 0 to 65535, `NN32` 0 to 4294967295, `NN64` 0 to 18446744073709551615, and `ZZ` with neither bound.
- The reader, `public static IntegerRange integerRange(String type)` (`:1366-1368`): the row of one of the nine names, null for any other name.
- `sizeOutOfKind` (`:1380-1388`) reads the `NN32` and `ZZ32` rows for its two fits, `fitsNat` and `fitsInt`, and for the bounds that its words print; its answers and its words are as before (its two fits were `v.signum() >= 0 && v.bitLength() <= 32` and `v.bitLength() <= 31`, which are exactly those rows).

**The readers, before and after** (commit `d18ae413c8`, step 2):

| reader | before (at the base) | after |
|---|---|---|
| walk, `Numerals.integer` (a numeral's default) | `INT_MIN`/`INT_MAX`, `LONG_MIN`/`LONG_MAX` (`Numerals.java:283`, `:286`) | `Naming.integerRange("ZZ32").holds(v)`, `("ZZ64")` (`:271`, `:274`) |
| walk, `Numerals.inRange` (a numeral at a place) | eight `if` arms choosing `lo` and `hi` (`:628-641`) | one `Naming.integerRange(n)`, `range.holds(...)` (`:616-620`) |
| walk, `Numerals.rangeKey` (dispatch key) | `NN32_MAX`, `NN64_MAX` (`:1202-1203`) | `integerRange("NN32").holds(d)`, `("NN64")` (`:1181-1182`) |
| walk, `Numerals.smallRangeKey` and `within` | `ZZ8_MIN` ... `NN16_MAX` (`:1225-1234`) | `within(x, "ZZ8")` ... `within(x, "NN16")`, `integerRange(type).holds(x)` (`:1204-1213`) |
| walk, `Numerals.quotient`, `quotientAt` (an `int` holds the denominator) | `den.compareTo(INT_MAX) > 0` (`:345`, `:855`
~~~~

## [S14] explorations/compile-ladder/rung-numerals-ranges-one-table/SKEPTIC.md, "The drift check"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-numerals-ranges-one-table/SKEPTIC.md#The drift check'`

explorations/compile-ladder/rung-numerals-ranges-one-table/SKEPTIC.md:49-60, 1684 bytes.

~~~~
## The drift check

**The site that the diff adds:** one, `Naming.integerRange` with its table (`runtimeSystem/Naming.java:1323-1368`), a naming-table entry by its place, named by fork X32. The diff widens no other.

**The search** of `ProjectFortress/src` for what it decides, by the decimal bounds, `MIN_VALUE` and `MAX_VALUE` in Java and Scala, bit lengths, shifts, hexadecimal bounds and the words 'whose values are' and 'out of range', found the report's places and two that it did not name:

- **walk's `FIntLiteral`** (`interpreter/evaluator/values/FIntLiteral.java:21-27`, `:40-56`): `ZZ32`'s and `ZZ64`'s bounds as four constants, by which `make` types a `nat` parameter read as a value (`BaseEnv.java:641`). It is the code behind walk's `ZZ64` for a size of 2^31 or more, R-387's;
- **the checker's `TypeWellFormedChecker`** (`:233-234`): `ZZ32`'s bounds written as text in the refusal of a size read as a value.

Both stand in declarations outside the section, and rung Z4 edits the second file, so by the drift check's rule they are reported and not moved. The report's finding on walk's `IntLiteral` conversions was narrower than the tree and than the record: the whole class is dead, and PLAN holds its removal (`coordinator/PLAN.md:72`, fork N11 of climb batch 29).

I agree with leaving `NumeralConversion.integerDefaultName` (`CoercionOracle.scala:578-581`), though the section's sentence for the skeptic reaches it: it is the default's decision, made also in `Functionals.scala:666-667`, `CodeGen.java:5885-5895` and `NumeralCoercionFold.java:393-394`, declarations outside the section, and one function for all of them is the repair (P-204), not one site respelled.
~~~~

## [S15] explorations/compile-ladder/rung-sizes-coercion-written-loader/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-sizes-coercion-written-loader/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-sizes-coercion-written-loader/REPORT.md:13-19, 4075 bytes, cut at 2500.

~~~~
## 1. What changed and why

- **R-1584, a coercion's body under its object's where clause** (`scala_src/typechecker/impls/Decls.scala:53-69`, `liftedCoercionOwnerWhere`; `:239-245`). The desugarer lifts a trait's or object's coercion to a top-level function with the type's static parameters and the coercion's own `where` clause alone (`compiler/desugarer/CoercionLifter.scala:142-164`, `makeLiftedCoercion`), so the checker read its body with none of the type's conditions, where a method's body reads them (`Decls.scala:144` at the base). The lifted coercion returns the type's self type, as `compiler/index/Coercion.java:60-72` reads it; the checker finds the type there in the trait table and checks the body under the type's `where` clause too. `g(x)` for `g[\nat n\](v: Vec[\n\]): ZZ32 where { n < 4 }` in a coercion of `object Box[\nat k\](w: ZZ32) where { k < 4 }` is accepted, as in a method of `Box`.
- **R-1585, an inferred constructor call as a use of its type** (`scala_src/typechecker/impls/Functionals.scala:221-222`, `:234-241`, `:257`, `:267-276`, `namesConstructor`; `:2477`). The constructor's arrow carries its object's `where` clause in the type environment (`staticenv/STypeEnv.scala:249-259`), so `unmetCondition` decided an open object condition at an inferred call, 'j < 4, which nothing here states', where a written call leaves it to the type's use. The specification makes a constructor call a use of its type, whose open condition is decided where the instance is made (`Specification/basic/trait-parameters.tex:398`, `:414`), and the Effect of its Appendix I entry names the inferred call's refusal as the departure (`Specification/appendices/changes.tex:7432-7435`). `unmetCondition` now leaves an open condition to the instance where the candidate is an object's constructor, and still decides a closed one ('5 < 4'); one test of a constructor's name, `namesConstructor`, serves the written reference's test (`constructs`) and this one. Both `Pack(b)` and `Pack[\j\](b)` in `packInferred[\nat j\]` and `packWritten[\nat j\]` compile; at an instance where `k < 4` fails the class loader refuses the instance, 'does not meet the where clause of its type: 5 < 4.' (section 5).
- **R-1586, a written reference decides its conditions where it is made** (`Functionals.scala:2520-2538`). A reference whose static arguments are written kept its declarations' size comparisons on its instantiated arrow (`STypesUtil.clearStaticParams`, `keepConditions`), which only an applica
~~~~

## [S16] explorations/compile-ladder/rung-sizes-coercion-written-loader/SKEPTIC.md, "1. Findings, and what I did"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-sizes-coercion-written-loader/SKEPTIC.md#1. Findings, and what I did'`

explorations/compile-ladder/rung-sizes-coercion-written-loader/SKEPTIC.md:7-39, 7264 bytes, cut at 2500.

~~~~
## 1. Findings, and what I did

**F1. An imported object's constructor call still had its open condition refused; fixed, `2f316ee46a`, settled.** `namesConstructor` looked the name that the call writes up in the trait table, `Pack`, where an imported object stands under its api, `SzLibA.Pack` (`Functionals.scala:221-222`, `:267-276` at `3534825660`). So R-1585 was closed for an object of the unit alone. SkImported, `pi[\nat j\](b: Bytes[\j\]): Pack[\j\] = Pack(b)` and `pw`, the same with `Pack[\j\](b)`, of an api's `object Pack[\nat k\](b: Bytes[\k\]) where { k < 4 }`, on the worker's head:

    SkImported.fss:4:41-46: Could not check call to function Pack
    - [\j\]SzLibA.Bytes[\k\]->SzLibA.Pack[\k\] is not applicable: its where clause requires j < 4, which nothing here states.
    SkImported.fss:5:41-47: Could not check reference to function Pack
    - [\j\]SzLibA.Bytes[\j\]->SzLibA.Pack[\j\] is not applicable: its where clause requires j < 4, which nothing here states.

Walk prints 4, 5, 1, 2 and PASS; so does the compiled run after the fix. The checker now tells a constructor by the overloading's unambiguous name (`isConstructor`, in `STypesUtil.scala:492-495` since `60a364e973`), which is the object's, with its api (`compiler/index/Constructor.java:90-92`, `compiler/disambiguator/TopLevelEnv.java:451-475`). Settled by `Specification/basic/trait-parameters.tex:398` and `:414`, which except no imported type. Test: `compiler_tests/SizeConditionsCompiled` (`frameInferred`, `frameWritten`) with the new api and component `SizeConditionsApi`.

**F2. A function or a functional method that shares an object's name lost its own condition, a regression of the rung; fixed in the same commit, settled.** By the same look-up, `Foo(b, 1)` counted as a constructor call where `Foo` also names an object, so the function's open condition was left to an instance that is never made. SkObjNameFn, `Foo[\nat n\](b: Bytes[\n\], c: ZZ32): ZZ32 where { n < 4 } = n` beside `object Foo[\nat k\](c: ZZ32) where { k < 4 }`, `via[\nat j\](b: Bytes[\j\]): ZZ32 = Foo(b, 1)`, called at 5:

| code | result |
|---|---|
| base | refused, '[\j\](Bytes[\n\], ZZ32)->ZZ32 is not applicable: its where clause requires j < 4, which nothing here states.' |
| worker's head | compiles; the run prints REACHED, 5, PASS, the function run where its condition is false |
| walk | 'Failed to find any matching overload' |
| fixed | refused, in the base's words |

SkObjNameInferred, the same with a functional
~~~~

## [S17] SKEPTIC.md, "9. Fixes"

`facts-extract.sh 'doc:SKEPTIC.md#9. Fixes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 313 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#9. Fixes                                    NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#9. Fixes -> no such file: SKEPTIC.md

facts-extract: end of part 1 of 

## [S18] Specification/basic-lib/numbers.tex, "Rational Numbers"

`facts-extract.sh 'doc:Specification/basic-lib/numbers.tex#Rational Numbers'`

Specification/basic-lib/numbers.tex:16-557, 27640 bytes, cut at 2500.

~~~~
\section{Rational Numbers}
\seclabel{basic-rationals}

The trait \EXP{\mathbb{Q}} (\STR{QQ}) encompasses all finite rational numbers,
the results of dividing any integer by any nonzero integer,
and three more elements:
\EXP{+\infty} and \EXP{-\infty} (written \EXP{1/0} and \EXP{-1/0}),
the results of dividing a positive or a negative integer by zero,
and the indefinite rational (written \EXP{0/0}), which is used as the result
of dividing zero by zero or of adding \EXP{-\infty} to \EXP{+\infty}.

The number types of this chapter are
the integer types \EXP{\mathbb{Z}}, \EXP{\mathbb{Z}64}, \EXP{\mathbb{Z}32},
\EXP{\mathbb{Z}16}, \EXP{\mathbb{Z}8}, \EXP{\mathbb{N}64}, \EXP{\mathbb{N}32},
\EXP{\mathbb{N}16}, and \EXP{\mathbb{N}8} (\secref{basic-integers}),
the rational type \EXP{\mathbb{Q}},
and the floating-point types \EXP{\mathbb{R}64} (\STR{RR64}) and \EXP{\mathbb{R}32} (\STR{RR32}).
They are siblings under the trait \TYP{Number}:
each is a subtype of \TYP{Number}, and none is a subtype of another.
Some conversions between them are coercions (\chapref{conversions-coercions}),
each declared by the type converted to;
since coercions do not chain (\secref{coercion}), each pair is declared.
Those among the integer types are given in \secref{basic-integers};
the others are these:

\begin{tabbing}
\EXP{\mathbb{Q}} (\STR{QQ}) coerces from \EXP{\mathbb{Z}}, \EXP{\mathbb{Z}64}, \EXP{\mathbb{Z}32}, \EXP{\mathbb{Z}16}, \EXP{\mathbb{Z}8}, \EXP{\mathbb{N}64}, \EXP{\mathbb{N}32}, \EXP{\mathbb{N}16}, and \EXP{\mathbb{N}8}, and from both numeral types (\secref{literals}).
\\
\EXP{\mathbb{R}64} (\STR{RR64}) coerces from \EXP{\mathbb{R}32}, from \EXP{\mathbb{Z}32}, \EXP{\mathbb{Z}16}, \EXP{\mathbb{Z}8}, \EXP{\mathbb{N}16}, and \EXP{\mathbb{N}8}, and from both numeral types.
\\
\EXP{\mathbb{R}32} (\STR{RR32}) coerces from both numeral types.
\end{tabbing}
Each of the nine integer types coerces from \TYP{NaturalNumeral} too.
A coercion from a numeral type is generic over the numeral's four numbers, the
static arguments of its type, as
\EXP{\KWD{coerce}\llbracket\KWD{nat} n,\KWD{nat} r,\KWD{nat} v\rrbracket(x\COLON \TYP{NaturalNumeral}\llbracket{}n,r,v\rrbracket)},
and computes the type's value from them (\secref{literals}): exactly into the
integer types and \EXP{\mathbb{Q}}, and with one rounding, to the nearest value
of the type, into \EXP{\mathbb{R}64} and \EXP{\mathbb{R}32}.
Since no value of a numeral type exists when a program runs, a numeral type
declares no \EXP{=} wit
~~~~

## [S19] Specification/advanced-lib/numbers-advanced.tex, "Numbers"

`facts-extract.sh 'doc:Specification/advanced-lib/numbers-advanced.tex#Numbers'`

Specification/advanced-lib/numbers-advanced.tex:12-471, 49465 bytes, cut at 2500.

~~~~
\chapter{Numbers}
\chaplabel{lib:numbers-advanced}
\revision{revival-superseded}{This chapter is the original design of the
rational types, kept word for word as a superseded design.
It defines the eighteen rational types of the Working Draft of February 2011
as instantiations of one trait, \TYP{RationalQuantity}, each of which extends
the instantiations with weaker flags.
Instantiation exclusion (\secref{revival-rule}) refuses that trait; the
compiled type checker refuses it as a cyclic type hierarchy, and the
interpreter cannot instantiate it; \library\ never declared these types; and
the team's later Types chapter (Luchangco, 2012) comments out the type aliases
by which this chapter names them and keeps the statement that the numeric
types are mutually exclusive (\secref{types-libraries}).
\secref{basic-rationals} and \secref{basic-integers} describe the number types
the library declares, and \appref{spec-changes} says why.
The way back is the later chapter's declaration-site variance: each flag a
covariant static parameter, a form the compiled type checker already accepts.
It waits for covariance to run on both implementations, which is item~12 of
the revival's worklist and row~404 of its gap ledger.}

\Trait{Fortress.Standard.RationalQuantity}
\seclabel{advanced-rationals}

The standard types for rational numbers such as \EXP{\mathbb{Q}} and \EXP{\mathbb{Q}^*}
and \EXP{\mathbb{Q}^{\#}_{\leq}} are defined in terms of a single trait \TYP{RationalQuantity}
that handles dimensions and units as well as performing a case analysis to distinguish
rather a particular expression is guaranteed not to produce infinities, \EXP{0/0},
or numbers of a particular sign.

The trait \TYP{RationalQuantity} takes seven static parameters; the first is a dimensional unit,
and the others are booleans specifying whether an instance of the trait can possibly
be \EXP{-\infty}, a finite rational less than zero, zero, a finite rational greater than zero,
\EXP{+\infty}, or \EXP{0/0}.  This allows the standard rational types to be represented
as follows:
%type QQ = RationalQuantity[\dimensionless,false,true,true,true,false,false\]
%type QQ_LT = RationalQuantity[\dimensionless,false,true,false,false,false,false\]
%type QQ_LE = RationalQuantity[\dimensionless,false,true,true,false,false,false\]
%type QQ_GE = RationalQuantity[\dimensionless,false,false,true,true,false,false\]
%type QQ_GT = RationalQuantity[\dimensionless,false,false,false,true,false,false\]
%type QQ_NE = RationalQuanti
~~~~

## [S20] explorations/reviews/disk-caches-2026-12-22/REPORT.md, "3.2 The verdicts"

`facts-extract.sh 'doc:explorations/reviews/disk-caches-2026-12-22/REPORT.md#3.2 The verdicts'`

explorations/reviews/disk-caches-2026-12-22/REPORT.md:191-196, 1492 bytes.

~~~~
### 3.2 The verdicts

1. **Walk's overloading check (R-342).** A trait `Money` with its own `+` (`programs/walk/Coins.fss`): over a filled folder it prints 3. Over an empty one it is refused at load. The second run there prints 3.
2. **Entries of an earlier phase.** `disambiguate`, `grammar`, `desugar` and `typecheck` write the same files as `compile`. After `fortress disambiguate UseLengths.fss`, the valid component `Lengths` is refused, "does not define all declarations". After `disambiguate Lengths.fsi`, the checker dies with a `MatchError` (`scripts/e1-names-and-states.sh`, 4).
3. **The library's root apis never go stale.** `CompilerBuiltin.fsi` imports `StandardTotalOrder` from `CompilerAlgebra.fsi`. I renamed it there. From the filled folder the compile passes. From an empty one: "Attempt to import StandardTotalOrder from the API CompilerAlgebra which does not declare StandardTotalOrder", 3 errors (`scripts/e5-roots.sh`). The line that recorded this dependency is commented out (`GraphRepository.java:155`), since `f86b10acf5` of 2009-07-14, a commit of "various refactorings", with no reason given. Under walk, `FortressLibrary`'s api entry stays in the same way after an edit of `Stream.fsi`.
4. **Known:** R-1604 (a type taken for another; which one depends on the apis' entries) and R-1468 (a grammar's second program is refused). R-1131 stays open for this reason: the checker may not look at another component, since what it finds hangs on the order of the compiles.
~~~~

## [S21] explorations/compile-ladder/rung-operator-parameters-second/REPORT.md, "2. What changed, and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-operator-parameters-second/REPORT.md#2. What changed, and why'`

explorations/compile-ladder/rung-operator-parameters-second/REPORT.md:17-30, 5504 bytes, cut at 2500.

~~~~
## 2. What changed, and why

The goal: walk holds an opr-parameter method of a trait or object that its component instantiates nowhere to the overloading rules at every operator that the component declares (R-1596); a component that imports an api declaring a trait with an opr-parameter method loads and runs under walk (R-1597), and is checked, neither crashed on (R-1598) nor refused (R-1599), by the compiled checker; and the specification states the rule's reach as built, in the revision form. Each fix in the order of the section, each its own commit:

1. `ee810213d1`, the tests first (section 3).
2. `e85f07f083`, R-1598. `OverloadingChecker.providedBy` (`scala_src/typechecker/OverloadingChecker.scala:751-759`) named the trait or object by `STypesUtil.declToTraitType(ti.ast)`, its unqualified name, which `gatherMethods` looks up in the importer's own trait table, where an imported api's trait is not, and `toOption(...).get` threw `OptionUnwrapException`. It now names the trait as the unit's trait table finds it: by its own name where the unit declares it, else qualified with the api whose `typeConses` holds that very `TraitIndex`, as an instance written in the importer names it. With it, the restriction case of an imported trait (`OprParamImportedOneOperatorTwice`) is refused by D3's restriction check instead of crashing.
3. `24cb2d4158`, R-1599 (and the cause of R-1597). Name binding, which both paths run, lists the parametric operators in scope (`TopLevelEnv.getParametricOperators`, `compiler/disambiguator/TopLevelEnv.java:488-499`): the unit's own and each imported api's on demand. It listed the imported api's unqualified, so the disambiguator (`scala_src/disambiguator/ExprDisambiguator.scala:939`) bound the api's method name to the importer's own environment: the checker's `checkOperators` then looked it up there, 'Operator not found' (R-1599, and the same refusal for an importer that only writes a library operator, probe `OprB8`), and walk looked it up at the importer's top level, '** bug! Failed to find overload member OP' (R-1597). Each imported api's parametric operator is now qualified with its api, name and unambiguous name, by the `addApi` that `unambiguousFunctionNames` uses for an imported function (`:443-470`). The lambda `second`, left without a caller, is deleted.
4. `78b0fcec69`, R-1596. `BuildEnvironments.checkOprParameterMethodsUninstantiated` (`interpreter/evaluator/BuildEnvironments.java:1193-1260`), beside `checkGenericFunctionalMeth
~~~~

## [S22] explorations/compile-ladder/rung-operator-parameters-second/SKEPTIC.md, "4. Walk's refusal of operators and its cache"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-operator-parameters-second/SKEPTIC.md#4. Walk's refusal of operators and its cache'`

explorations/compile-ladder/rung-operator-parameters-second/SKEPTIC.md:78-86, 1385 bytes.

~~~~
## 4. Walk's refusal of operators and its cache

The worker's REPORT says that walk refuses R-1596's program with an empty cache as with a filled one. That holds for the library's cache; the second run of the same program loads it. The cause is older than the rung and is that of R-342: `OverloadedFunction.OverloadComparisonResult.compare` (`interpreter/evaluator/values/OverloadedFunction.java:516-519`) takes two operators as excluding where their fixity objects are not one object. The parser's names share one (`nodes_util/NodeFactory.java:1865`); `Unprinter.java:573` makes a new one for each name that it reads from the cache. SkAbsPlainB is a plain trait's `opr OTIMES(self, y: ZZ32): ZZ32` beside `opr OTIMES(a: Any, b: ZZ32): String`; SkIdent is the same pair named `h`:

    walkold SkAbsPlainB   (run 1)  ... SkAbsPlainB.fss:6:1-43: and ...    rc=1
    walkold SkAbsPlainB   (run 2)  loaded    rc=0
    walk SkIdent          (runs 1, 2 and 3)  Overloading of h(a:Any,b:ZZ32) ... and h(self:Baz,y:ZZ32) ...    rc=1

With `equals` in place of `!=`, in a scratch copy of the class ahead of the build, the second run refuses SkFixity (SkAbsPlainB renamed) too; the built code on the same caches loads it. The section keeps the pair rules unedited and W4 edits that file, so the repair is for the batch after. It brings R-1520's refusals to a filled cache, so R-1520 goes first.
~~~~

## [S23] explorations/compile-ladder/rung-natives-divisors/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-divisors/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-natives-divisors/REPORT.md:14-31, 2985 bytes, cut at 2500.

~~~~
## 1. What changed and why

P-58 has each binding name a static helper that both paths call; P-70 and P-73 give the values: `GCD` and `LCM` nonnegative, `IntegerOverflow` where a result does not fit its fixed width. Climb batch 25's fork 7 has each new helper compute as its glue class does. The commit `dcc1ee79b` moves the 18 strings and adds the 18 helpers:

| owner | binding | string at | helper |
|---|---|---|---|
| trait `ZZ32` | `GCD`, `LCM`, `partitionL` | `Library/FortressLibrary.fss:785`, `:787`, `:808` | `simpleIntArith.intGcd`, `intLcm`, `intPartition` (`simpleIntArith.java:417-434`) |
| trait `ZZ64` | `GCD`, `LCM`, `partitionL` | `:878`, `:880`, `:899` | `simpleLongArith.longGcd`, `longLcm`, `longPartition` (`simpleLongArith.java:355-378`) |
| trait `NN64` | `GCD`, `LCM`, `CHOOSE`, `partitionL` | `:961`, `:963`, `:965`, `:982` | `simpleUnsignedLongArith.unsignedLongGcd`, `unsignedLongLcm`, `unsignedLongOverflowingChoose`, `unsignedLongPartition` (`simpleUnsignedLongArith.java:233-266`) |
| trait `ZZ` | `cmp`, `GCD`, `LCM`, `CHOOSE` | `:1021`, `:1058`, `:1060`, `:1062` | `simpleArbitraryPrecisionArith.cmp`, `gcd`, `lcm`, `choose` (`simpleArbitraryPrecisionArith.java:132-163`) |
| top level | `nanoTime` | `:4522` | `simpleLongArith.longNanoTime` (`simpleLongArith.java:380-382`) |
| value object `NN32` | `GCD`, `LCM`, `partitionL` | `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:445`, `:447`, `:468` | `simpleUnsignedIntArith.unsignedIntGcd`, `unsignedIntLcm`, `unsignedIntPartition` (`simpleUnsignedIntArith.java:235-251`) |

Each helper's Java types carry the declared types (`int` for `ZZ32` and `NN32`, `long` for `ZZ64` and `NN64`, `BigInteger` for `ZZ`), `self` first; the `NN32` and `NN64` positions reach the helpers through the rewrite's transfers (F-308). Each raises `fortress.CompilerBuiltin$IntegerOverflow` where its glue class raises `IntegerOverflow`, which walk raises as the library's own (F-299). The glue computations they follow: `Int.java:136-150`, `:214-218`, `:308-358`; `Long.java:150-162`, `:226-230`, `:274-279`; `NN32.java:143-156`, `:221-225`; `UnsignedLong.java:144-162`, `:221-225`, `:263-324`; `BigNum.java:170-198`, `:268-272`, `:326-345` (all under `ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/`). No glue class is edited, and none of the 18 is left on one.

No helper keeps state between calls: each works in its locals, and the two `CHOOSE` helpers loop over local accumulators; neither has a scratch array (`simp
~~~~

## [S24] explorations/compile-ladder/rung-as-rr64-getter/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-as-rr64-getter/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-as-rr64-getter/REPORT.md:11-57, 6372 bytes, cut at 2500.

~~~~
## What changed and why

P-165: "`ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR32` and `RR64` each declare the getter `asRR64`, so the written conversion into `RR64` is `x.asRR64` at every concrete type". F-324 records the departure that this rung closes: "It builds P-160's second step and P-165, but for P-165's name: the types declare `asFloat`, not the getter `asRR64` (no row)."

The declarations, as written (commit 70c02a126a):

- `Library/FortressLibrary.fsi`: `getter asRR64(): RR64` in `RR64` (`:321`), `ZZ32` (`:585`), `ZZ64` (`:657`), `NN64` (`:521`), `ZZ` (`:727`), each under its doc comment "The value as a float, the explicit conversion into %RR64%."; `abstract getter asRR64(): RR64` in `trait QQ` (`:412`).
- `Library/FortressLibrary.fss`: `RR64`'s `getter asRR64(): RR64 = self` (`:422`); `QQ`'s abstract `getter asRR64(): RR64` (`:642`); `Ratio`'s `getter asRR64(): RR64 = num.asRR64 / den.asRR64` (`:727`), below the team's note on large numerators; `ZZ32`'s (`:862`), `ZZ64`'s (`:971`), `NN64`'s (`:1085`) and `ZZ`'s (`:1193`) on their natives `intToDouble`, `longToDouble`, `unsignedLongToDouble` and `toDouble`, unchanged.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:65` (`RR32`), `:131` (`NN32`); `.fss:103` and `:280`, on `floatToDouble` and `unsignedIntToDouble`.

`asFloat` goes with no alias (fork F1).

Every use rewritten, by file:

- `Library/FortressLibrary.fss`: `RR64`'s two coercions, `coerce(x: ZZ32) = x.asRR64`, `coerce(x: RR32) = x.asRR64` (`:386-387`, beside rung N's numeral coercions at `:388-389`); `RR64`'s `^` at an `AnyIntegral` exponent, `self^(c.asRR64)` five times (`:514-518`); the vector norm at seven element types, `SQRT squaredNorm(me).asRR64` (`:2893-2899`); `strToFloat`'s quotient, `(...).asRR64` (`:4866`).
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:193`: `RR32`'s `^`, `narrow((self.asRR64)^b)`.
- `Library/QuickCheck.fss:371`: `(genZZ64.generate(c).asRR64) (x / ... + y / ...)`, parenthesised so that the juxtaposition that follows is not read as an argument list of the getter.
- `Library/Random.fss:203`: `|\ 9007199254740992.0 (* 2^53 *) __systemRandom() /|` (the deviation above: 2^53 is an `RR64` exactly, so the value is the same).
- `Library/String.fss:529`: `narrow(ssizeField.asRR64 / numFlatField.asRR64)`.
- `Library/Timing.fss:30-32`: `duration.asRR64` three times.
- 32 test files under `ProjectFortress/tests/` (list below), the 18 demos above and `ProjectFortress/one_library_tests/OneLibraryDot.fss:9`
~~~~

## [S25] rung-array-store/REPORT.md, "Decisions"

`facts-extract.sh 'doc:rung-array-store/REPORT.md#Decisions'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 362 bytes, about 300 tokens.
Asked for, and where it is:
  doc:rung-array-store/REPORT.md#Decisions                   NOT FOUND: no such file: rung-array-store/REPORT.md
Not found (1): doc:rung-array-store/REPORT.md#Decisions -> no such file: rung-array-

## [S26] explorations/compile-ladder/rung-array-store/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-array-store/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-array-store/REPORT.md:11-25, 6080 bytes, cut at 2500.

~~~~
## What changed and why

P-169 has the arrays' 7 bindings name compiled helpers that walk's loader answers with walk's own operations, and Q2's answer gives the compiled store shape (ii), an `Object[]` with a slot API in the compiled transaction.

- **The store traits** (`Library/FortressLibrary.fss:2391-2406`, api `Library/FortressLibrary.fsi:1610-1627`): `trait JavaArrayStore excludes { String, Number, Boolean, Char, JavaBufferedReader, JavaBufferedWriter }` with `get(i: ZZ32): Any`, `put(i: ZZ32, v: Any): ()` and `init(i: ZZ32, v: Any): Boolean`, bound to `arrayOps.get`, `put` and `init`; `trait JavaRR64ArrayStore`, which also excludes `JavaArrayStore`, with `get(i: ZZ32): RR64` and `init(i: ZZ32, v: RR64): Boolean`, bound to `arrayOps.getRR64` and `initRR64`; the factories `makeJavaArrayStore(n: ZZ32)` and `makeJavaRR64ArrayStore(n: ZZ32)`, bound to `arrayOps.make` and `makeRR64`. They sit right before `primitiveArray` and `__parr`.
- **`NativeArray`** (`ProjectFortress/LibraryBuiltin/NativeArray.fss:12-46`) is a plain component. `PrimitiveArray[\T, nat s0\]()` holds `mem: JavaArrayStore = makeJavaArrayStore(s0)`, `get(i) = cast[\T\](mem.get(i))`, `put(i, v) = mem.put(i, v)`, `init00(i, v) = mem.init(i, v)`; `PrimImmutableArray` the same without `put`; `PrimImmutableRR64Array[\nat s0\]()` holds a `JavaRR64ArrayStore` and reads `mem.get(i)`. Their `opr [ ]`, `init0` and the team's comment on a failed transaction stay. The api (`NativeArray.fsi`) before: `PrimitiveArray` and `PrimImmutableArray`, each `object ... end`; after: the same two and `object PrimImmutableRR64Array[\nat s0\]() extends ImmutableArray1[\RR64,0,s0\] end` (`:18`), so a program can make it through its own constructor; no factory chooses it (decision A).
- **Walk's native objects** (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:53-59`, right after `trait Object`'s end): `private object JavaArrayStoreObject extends JavaArrayStore end` and `private object JavaRR64ArrayStoreObject extends JavaRR64ArrayStore end`. Their native constructors (`interpreter/glue/prim/JavaArrayStoreObject.java`, `JavaRR64ArrayStoreObject.java`, new) register themselves as `JavaBufferedWriterObject` does; a store's walk value is an `AtomicArray` made with the constructor, as `PrimitiveArray.java:34-35` made one, and an RR64 store's a `double[]`, as `PrimImmutableRR64Array.java:39-46` held one.
- **Walk's loader** (`ProjectFortress/src/com/sun/fortress/interpreter/glue/NativeApp.java:181-188`, `:220`): afte
~~~~

## [S27] explorations/perf-probes/unboxed-store/REPORT.md, "2. The ways"

`facts-extract.sh 'doc:explorations/perf-probes/unboxed-store/REPORT.md#2. The ways'`

explorations/perf-probes/unboxed-store/REPORT.md:48-77, 8182 bytes, cut at 2500.

~~~~
## 2. The ways

### What every way works with

- **Where the elements live.** `NativeArray`'s `PrimitiveArray[\T, nat s0\]` holds `mem: JavaArrayStore = makeJavaArrayStore(s0)` and reads through `cast[\T\](mem.get(i))` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:15-25`). On the compiled path `JavaArrayStore` is the Java `FortressArrayStore`, an `Object[]` with volatile element access and transactional slots (`compiler/runtimeValues/FortressArrayStore.java`), reached through `nativeHelpers/arrayOps` (F-333). So the elements are in a Java object behind a trait, not in a field of the Fortress object: F-18's renaming, which gives no instance a `double[]` field, is not what keeps them boxed. The choice of the Java store is.
- **The one place.** The four storing objects each hold `mem: PrimitiveArray[\T,n\]` (`Library/FortressLibrary.fss:2819`, `:3043`, `:3217`, `:3479`), and `array1`'s last arm returns a bare `PrimitiveArray` (`:2866`). Every factory that the programs call reaches one of them: `vector` (`:2875`), `matrix` (`:3272-3273`), `array3` (`:3511`), `array1` and `array2` through their witness `typecase` (`:2856-2867`, `:3252`), `array[\E\](n)` through `array1` (`:2499`, `:2512`), the tabulated forms and every `replica`.
- **The device.** The library chooses by element type with a witness `typecase` and returns through `cast` (`array1`, `FortressLibrary.fss:2853-2867`, after `additiveIdentity`, `:3694`). The witness is a function value of type `() -> T` that is never called (`__thrower`, `:2851`).
- **An unboxed double on the compiled path exists only inside a Java helper.** The code generator boxes every number (F-11), so every `RR64` that Fortress code holds, the result of a read included, is a box: `FRR64.make` makes one from a `double` (`compiler/runtimeValues/FRR64.java:31`). A native that does arithmetic on stored elements without boxes must take the store and the index.
- **Walk** answers each `arrayOps` name with `interpreter/glue/prim/ArrayOps$<name>` over its own stores, an `AtomicArray` and a `double[]` (`JavaRR64ArrayStoreObject`), and refuses a name it lacks when it loads the library (F-333). So a new helper name needs a walk operation in every way that adds one.

### Decision A: what gives the RR64 arrays a double[] store

1. **W1, the store object chooses its Java store** (prototyped: `store.patch`). `PrimitiveArray`'s field becomes `typecase __witness[\T\] of () -> RR64 => __makeRR64ElementStore(s0) else => makeJavaArrayStore(s0) end
~~~~

## [S28] explorations/reviews/architecture-debt-2026-12-22/phases.md, "7. The standing report items"

`facts-extract.sh 'doc:explorations/reviews/architecture-debt-2026-12-22/phases.md#7. The standing report items'`

explorations/reviews/architecture-debt-2026-12-22/phases.md:278-287, 1145 bytes.

~~~~
## 7. The standing report items

**Sentences of the specification made false.** None: no source changed.

**For FACTS**, as hand-overs:

1. *Whether a numeral as written compiles to a JVM constant depends on the presence of a file: the entry of the component that declares its type's coercion, in `analyzed_cache`.* The compiled path. This limits F-347, which states the constant without that condition, and F-354's "two cold compiles". Evidence: M1, M2 and M4; `NumeralCoercionFold.cached`. The choice a later worker gets wrong: reading a missing constant as a fault of the fold, or comparing jars built from different cache states.
2. *A compile of any program with a numeral reads the declaring library component's whole tree: 2.2 s of a 7.2 s compile on the one library.* Evidence: M3, one run at load 4; the share is the point, not the seconds. The choice: looking for a small program's compile time in the checker.

**Commands.** `-Dfortress.astio.logfile=F` in `JAVA_FLAGS` logs each read and write of a cache entry: `R` or `W`, the file, the nanoseconds. It answers in one compile which cache entries a command reads, and what they cost.
~~~~

## [S29] explorations/reviews/disk-caches-2026-12-22/REPORT.md, "3.1 The class files"

`facts-extract.sh 'doc:explorations/reviews/disk-caches-2026-12-22/REPORT.md#3.1 The class files'`

explorations/reviews/disk-caches-2026-12-22/REPORT.md:162-189, 2103 bytes.

~~~~
### 3.1 The class files

**1. The numerals (R-1576, R-1540), now counted.** I compiled the 697 single-component programs of `compiler_tests/` in five states of the library's entries (`scripts/e2-states.sh`, `e3-freshapis.sh`). 404 compile. The other 293 are refused, in every state alike; many are tests of a refusal.

| state of the folder | jars that differ, of 404 | classes, of 5,046 | verdicts and messages that differ, of 697 |
|---|---|---|---|
| without the library components' trees | 290 | 689 | 0 |
| without the library's jars | 15 | 16 | 0 |
| without both: only the apis, all that the specification lets a compile see | 292 | 692 | 0 |
| the apis analysed anew instead of read | 0 | 0 | 0 |

The library itself depends on the order too. `link` compiles `CompilerLibrary` before `CompilerBuiltin`, and the library order after it: 67 of its 213 classes differ, by the numerals.

**2. The second road: other components' jars.** The JVM wants to know, where two branches meet, the common class of the two values. The code generator looks the class up in the other component's jar (`compiler/codegen/ManglingClassWriter.java:102-124`), again around the repository. F-537 saw this for a cold build of the library. It holds for any program:

    compile UseShapes, then Shapes:   stack = [ class java/lang/Object ]
    compile Shapes, then UseShapes:   stack = [ class Shapes$Shape$DefaultTraitMethods ]

Both run alike, and so do the 15 programs above, each run with both of its jars.

**3. A used fact is not recorded.** `scripts/e10-coercion-body.sh`, over a copy of the library. `Seven` and `Later` are one text, `x: RR64 = 7`.

    $ fortress run Seven          -> 7.0
    (RR64's coercion edited to divide by the radix; fortress compile CompilerBuiltin.fss)
    $ fortress compile Seven.fss ; fortress run Seven     -> 7.0
    $ fortress compile Later.fss ; fortress run Later     -> 0.7

So the note of R-1576, "both forms run alike", holds only while the library does not change. This is the fault that matters most for the unboxing work: a wrong layout would be a crash or a wrong value.
~~~~

## [S30] explorations/compile-ladder/rung-static-numerals/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-static-numerals/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-static-numerals/REPORT.md:11-66, 13544 bytes, cut at 2500.

~~~~
## 1. What changed and why

The rung's commits, on `wip/rung-static-numerals` from `b5b0f82c13`:

| commit | what |
|---|---|
| 8ec860f0b7 | the probe's patch, as applied (`git apply`, one whitespace warning, 90 paths, unchanged) |
| 9f33376ad4 | the prelude's `NN64` numeral coercion reads `v` as unsigned 64 bits (a file of the patch) |
| c4c9deb6bb | the fold's evaluator, `compiler/codegen/NumeralCoercionFold.java`, and its unit test |
| b35cf99c6c | the code generator's numeral places: the library's types by their own coercion, folded; one method per numeral coercion; the minus with the coercion; the static initializer's fill on demand (a file of the patch) |
| dfe04ba962 | `CoercionDesugarer.foldsTo` for folded constants only; the rung's compiled and library tests |
| 063495022b | `NumeralStaticDesignCompiled`'s `Written` coercion binds its operands first, R-971's workaround (a file of the patch) |
| 1484bf7dc9 | walk converts a folded constant at a library type from its exact value (`Numerals.java`, a file of the patch); two walk guards |
| 9af764850d | fork A8: the compiled path's `IntLiteral` and `FloatLiteral` classes and names deleted |
| 4c1a8de543 | R-957's second case as an `XXX` run pair |
| dde414aba4 | the unit test sets the compiler's library names before it reads the analyzed prelude |

**Step 1, the probe's build.** `git apply explorations/compile-ladder/plan-30/probes/draft-numerals.patch` applied with one warning, `draft-numerals.patch:432: trailing whitespace.` on `CompilerBuiltin.fsi`'s `trait ZZ` line, which the base has; no hunk failed; 90 paths, `git status --short | wc -l` printing 90. Built by `ant compileAll` and the library order: "BUILD SUCCESSFUL / Total time: 46 seconds", the five jars. Later changes to files of the patch: `CompilerBuiltin.fss` (9f33376ad4, the `NN64` coercion), `CodeGen.java` (b35cf99c6c), `NumeralStaticDesignCompiled.fss` (063495022b, R-971), `Numerals.java` (1484bf7dc9, fork A3); each reason is in its commit and below.

**Step 2, a numeral as written at a library type through the type's own coercion, folded from its body (fork A1).** `CoercionDesugarer.foldsTo` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/CoercionDesugarer.scala:44-60`) retypes only a folded constant at its library type; a numeral as written keeps its call of the type's numeral coercion, generic over its four numbers. The code generator's site rule (`CodeGen.java:7224-7237`, `numeralCoercionSiteDesc`) no longer excludes the li
~~~~

## [S31] explorations/reviews/architecture-debt-2026-12-22/phases.md, "1. A compiled component publishes nothing beyond its api, so the code generator reads other components' trees out of the cache folder"

`facts-extract.sh 'doc:explorations/reviews/architecture-debt-2026-12-22/phases.md#1. A compiled component publishes nothing beyond its api, so the code generator reads other components' trees out of the cache folder'`

explorations/reviews/architecture-debt-2026-12-22/phases.md:47-76, 4515 bytes, cut at 2500.

~~~~
### 1. A compiled component publishes nothing beyond its api, so the code generator reads other components' trees out of the cache folder

**What is wrong.** The repository knows one relation between compiled units: a unit depends on apis (`repository/GraphRepository.java:255-262`, `:314-317`). But the code generator already needs more than another component's api. To turn the numeral `5` into a constant at `ZZ32`, it evaluates the body of `ZZ32`'s numeral coercion, which stands in a component. It gets the body like this (`compiler/codegen/NumeralCoercionFold.java:115-131`):

    String entry = NamingCzar.cachedPathNameForCompAst(ProjectProperties.ANALYZED_CACHE_DIR, sourcePath, api);
    File f = new File(entry);
    if (!f.exists() || f.lastModified() < source.lastModified()) return null;

It goes around the repository. A missing or stale file is a silent `null`, and then the code generator emits a static field, a null test and a call in place of the constant. No dependency is recorded, so a program keeps the constant of a coercion body that has changed since.

**What it has cost.**

- One source has two sets of class files, by what happens to lie in a cache folder. M1 and M2 show this, and it is the cause of R-1576, which the row says was not looked for. The row names the wrong files: not "the prelude's apis", which M2 keeps, but the library *component's* entry.
- The one library is compiled worse for the order of its build: 34 numerals of `FortressBuiltin` are not constants (M4). R-1540, a component whose class files depend on when it is compiled, has the same cause, by inference.
- Every compile of a program with a numeral parses the whole library component: 2.2 s of 7.2 s for ten lines (M3). In a suite it is once for each JVM.

**What it will cost.** The unboxing design builds on this side road twice.

- *Bodies.* A caller emits a native helper's call itself where "it can read the callee's body ... in a component whose analysed tree the compile reads, as the numeral fold does" (`representation-design/01-table-and-codegen.md:354`, Q4). The design sees that the caches must record the dependency (`:360`, `:546`). It does not see that today's reader answers by the luck of the cache. An optimization built on it comes and goes with the compile order, and the measurements with it.
- *Layouts.* The design does not name this one. A value object's layout is its parameters' fields and then its body's fields (`:83`). A component that imports the type sees only t
~~~~

## [S32] explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md, "R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md#R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)'`

explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md:58-60, 1179 bytes.

~~~~
### R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)

`for_RewriteFnApp` left such a place to `emitNumeralCoercionCall` at each evaluation. Now `genericNumeralPlace` (`CodeGen.java:9132`) gives the class that the place's code is in a static field `numeral$place$k` and a `public static synchronized` method `numeral$place$init$k` that fills it once with the coercion's call (or a program type's own minus on it, `negatedGenericNumeral`, `:9114`), and the place reads the field, calling the method where it is empty. The class loader makes that class for each instance, its template's names rewritten, so each instance has its field. `CodeGenClassWriter` keeps the name and access of the class that it writes (`className()`, `isInterface()`, `:73-79`); a place in an interface keeps the call at each evaluation (none met). The field is filled at the first evaluation, not in a static initializer, because the classes that hold such places (an object's, a generic function's closure class, a trait's default methods, a generic method's class) write their initializers elsewhere; the synchronized method makes it one value under four threads.
~~~~

## [S33] Specification/basic/conversions-coercions.tex, "Coercion Resolution"

`facts-extract.sh 'doc:Specification/basic/conversions-coercions.tex#Coercion Resolution'`

Specification/basic/conversions-coercions.tex:536-751, 10411 bytes, cut at 2500.

~~~~
\section{Coercion Resolution}
\seclabel{resolving-coercion}
For a given functional call, we first determine whether there exists a
declaration that is applicable without coercion.  If so, the most
specific declaration is selected; if not, then coercions are
explicitly added to the functional call.  If more than one coercion is
possible then the coercion that yields the most specific type is
chosen.  \secref{restrictions-coercion} and
\chapref{overloaded-declarations} describe overloading rules for the
declarations of coercions and overloaded functionals that guarantee
there exists always a most specific coercion when two or more are possible.
A numeral's own coercion is the one exception to this order: a declaration that
it makes applicable, every other argument being applicable without coercion,
and that is more specific, on the parameter types declared, than the most
specific declaration applicable without coercion, is selected in its place
(\secref{coercion}).
A declaration with static parameters is applicable, without or with coercion,
when some instance of it whose static arguments satisfy their bounds is, and
declarations are compared on the parameter types they declare
(\secref{functional-applicability}, \secref{resolving-overloading}); the
declaration selected is then instantiated as \secref{static-arg-inference}
describes, with the rule for a numeral whose conversions tie
(\secref{numeral-default}).
\revision{revival-overloading}{The Working Draft of February 2011 did not say
here when a declaration with static parameters is applicable.
The revival decided on 28~September 2026 that a coercion makes a call possible
and never changes which declaration runs when one is applicable without it:
declarations are chosen in the order this section gives, on the parameter types
they declare, and the declaration chosen is then instantiated.
It decided on 10~November 2026 that a numeral's own coercion is the one
exception (\secref{revival-numerals}).}

We first define a notion of more specific types in the presence of coercion.
Recall from \secref{type-relations} that Fortress defines an
\emph{exclusion} relation between types which is denoted by $\excludes$.

For types $T$ and $U$, we say that $T$ \emph{rejects} $U$,
and write $T \rejects U$, if for all coercions to $T$, the type coerced
from excludes $U$:
\[
T \rejects U \iff \forall A: A \coercedefto T \implies A \excludes U.
\]
Note that $T \rejects U$ implies $U \not\coercesto T$.

We say that $T$ is \emp
~~~~

## [S34] explorations/compile-ladder/rung-numeral-leftovers/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-numeral-leftovers/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-numeral-leftovers/REPORT.md:12-34, 6153 bytes, cut at 2500.

~~~~
## 1. What changed and why

All eight steps of the section are built. R-971, R-979, R-958, R-967 and R-974 close; R-442 loses its numeral half; R-960 has its new reproducer.

1. **An integer numeral at the prelude's RR64 and RR32** (R-442's numeral half; P-37's exception, P-174). `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:894` and `:956`, with their headers at `CompilerBuiltin.fsi:402` and `:445`:

       coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) = jNumeralToDouble(v, jBigToZZ64(r).asZZ32, 0)
       coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) = jNumeralToFloat(v, jBigToZZ64(r).asZZ32, 0)

   Each is its type's radix-point coercion at no digits after the point, so the value is the exact value rounded once (P-173). The fold needed no change: `NumeralCoercionFold` evaluates the body, the literal `0` included, and the class file holds the constants: `javap -p -c -constants NumeralNaturalAtFloatCompiled.class` prints `ldc2_w #85 // double 3.0d`, `ldc #104 // float 1.6777216E7f`, `ldc2_w #123 // double 1.2345678901234568E29d`, `ldc #140 // float 1.2345679E29f` and `ldc2_w #144 // double -3.0d`.
2. **A numeral coercion that starts a task** (R-971 and R-979; P-176; fork N1).
   - `MainWrapper.main` (`runtimeSystem/MainWrapper.java:92-95`) sets the program's arguments, then calls `initializeInRootTask` (`:30-46`), which reaches `FortressExecutable.initializeInRootTask` (`runtimeSystem/FortressExecutable.java:113-141`) by reflection through `icl`, the class loader's copy of the run time's classes.
   - That method makes a `FortressTaskRunnerGroup` of one thread, invokes on it a root `BaseTask` whose `compute` sets itself as the thread's task and calls `Class.forName(name, true, loader)` for each name, and shuts the pool down; `main` waits in `invoke`. What a load or an initialization throws is carried back and thrown unchanged on the main thread.
   - The names are the program's component class, then the class of each component that it imports, at any depth: `InstantiatingClassloader.componentClasses` (`runtimeSystem/InstantiatingClassloader.java:185-248`) reads the class names in the constant pools of the classes of the component's jar, and takes each top-level class whose class file is in a jar of its own name, as `NumeralCoercionSpawnImportedApi.jar!/NumeralCoercionSpawnImportedApi.class` or `fortress.CompilerBuiltin.jar!/fortress/CompilerBuiltin.class`. This is R-979's repair by the same way: every component's class is 
~~~~

## [S35] explorations/compile-ladder/rung-walk-overloading-names/REPORT.md, "1. What changed, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-overloading-names/REPORT.md#1. What changed, row by row'`

explorations/compile-ladder/rung-walk-overloading-names/REPORT.md:11-41, 6892 bytes, cut at 2500.

~~~~
## 1. What changed, row by row

| row or item | fix, by file and member | commit | test |
|---|---|---|---|
| R-894 | `OverloadedFunction.traitMethodPairValid`, new `topLevelInsideMethod`, `DomainReading.TOP_LEVEL_INSIDE_METHOD` and its `ruleFailure` message (`OverloadedFunction.java:966-1010`, `:1081-1083`) | acbf0480f7 | `tests/GenericInsideTraitMethodRefusedWalk.fss` + `.test` (was `GenericInsideTraitMethodWalk.fss`) |
| R-1314 | `OverloadedFunction.instanceHolding` returns only an instance at which `withinWhere` holds (`:3173-3229`) | ce192a0c22 | `tests/GenericWhereBesideUnboundedWalk.fss` (was `XXXGenericWhereBesideUnboundedWalk.fss`) |
| item 466 | `ObjectPrims.ilk` reads an object through `LanguageTypes.traitName` (`interpreter/glue/prim/ObjectPrims.java:49-67`) | 6ee9b8b1ad | `tests/StringIlkWalk.fss` |
| item 469 | `LanguageTypes.OBJECTS` adds `Ratio` of `FortressLibrary` at `QQ` (`interpreter/evaluator/types/LanguageTypes.java:13-48`) | d93f1b21bf | `tests/RatioReadAtQQWalk.fss` |
| item 579 | `LHSEvaluator.forSubscriptExpr` and new `takesOneIndex` (`interpreter/evaluator/LHSEvaluator.java:43-89`) | f2af80cdfb | `tests/SubscriptAssignTupleIndexWalk.fss` (was `XXXSubscriptAssignTupleIndexWalk.fss`) |
| item 539 | not made: not small (section 5) | 7ccacb5a6a | `tests/XXXRankThreeLiteralOrderWalk.fss`, new |
| R-1359 | `OverloadedFunction.bestMatchWithCoercion`, `mostSpecificThroughOthers` (now three: by candidates, by instances, by a matrix), new `coercedMoreSpecific` (`:2819-2955`) | f4d17ad3ef | `tests/CoercedTieGenericInstanceWalk.fss` |
| R-713 | `OverloadedFunction.excludesAtMeet`, new `boundsMeetNoValue` (`:1359-1440`) | e23ab09e5e | `tests/OverloadTwoBoundsClosedTraitExclusionWalk.fss`, its `.test` deleted |
| R-1358 | `DottedMethodApplication.typeApply` and `genericOverloadsAt`, new `sameDomain` and `boundsHold` (`values/DottedMethodApplication.java:153-266`); new `OverloadedFunction.declaredStrictlyBelow` (`:3065-3071`) | d0991fccc6 | `tests/GenericMethodWrittenBoundsWalk.fss` (was `XXXGenericMethodWrittenBoundsWalk.fss`), `tests/GenericMethodWrittenBoundBrokenWalk.fss` + `.test` |
| R-1367 | not made: not small (section 5) | none | `tests/XXXGenericArmBoolOprWalk.fss` stays |
| R-323 | the row's whole new line (`record.md`) | none | none |

Commit `acbf0480f7`'s message calls `GenericInsideTraitMethodWalk` "a team-era test"; it is the revival's (`c41c3d2b06`, 2026-11-05), and the commit edits the original tree in `OverloadedFunction.java
~~~~

## [S36] explorations/compile-ladder/fix-deterministic-compile/NAMES.md, "3. Before and after"

`facts-extract.sh 'doc:explorations/compile-ladder/fix-deterministic-compile/NAMES.md#3. Before and after'`

explorations/compile-ladder/fix-deterministic-compile/NAMES.md:27-113, 6325 bytes, cut at 2500.

~~~~
## 3. Before and after

Machine: 4 CPUs, Intel(R) Xeon(R) Processor @ 2.10GHz (cpu family 6, model 207, cpu MHz 2100.000), JDK 25, `FORTRESS_THREADS=1`. The work ran on two boots: 2026-12-16 23:04:01, and 2026-12-17 00:42:10 after a restart of the VM. No timings are claimed. `jarcmp.py` is the comparator in `explorations/reviews/compiler-architecture-review-2026-12-14.md`, "Appendix: the trial script and the comparator, verbatim". It compares entry names and each entry's bytes. My scripts are in the Appendix.

### 3.1 A component alone against in its group (the desugarer's counter)

The review's prelude probe: `TempNames` compiled alone in one JVM, and after `OtherReduction` in one JVM (`fortress junit OtherReduction.test TempNames.test`), each against a fresh copy of the tree's prelude caches (`temps.sh`).

```
before (base code):
alone temporaries: unit✎2
group temporaries: unit✎4
DIFFER TempNames.jar: 4 entries (4 classes), 1 differ, 0 in one only
   differs: TempNames$\=fn@6\!17-23.class
after (26e87ab7d7's code):
alone temporaries: unit✎2
group temporaries: unit✎2
same TempNames.jar: 4 entries (4 classes), 0 differ, 0 in one only
```

The one library: `Library/String.fss` compiled alone with `FORTRESS_LIBRARY=one`, in a JVM of its own, against a copy of the group's caches without String's jar and analysed entry (`alone.sh`). It is compared with the jar that `OneLibraryComponents.test`'s group compiled. Before the fix, the group is the base build's `caches-one`, as seeded. After it, the group is `ProjectFortress/test-caches/fast-onelibrary`, as `ant testOneLibrary` filled it on the fixed build.

```
before:
DIFFER String.jar: 73 entries (68 classes), 8 differ, 0 in one only
   A only: unit✎2 ... unit✎14, reduction✎13        B only: unit✎30 ... unit✎42, reduction✎41
after:
same String.jar: 73 entries (68 classes), 0 differ, 0 in one only
```

String compiled alone by the old code and by the new code differs only in the SourceFile of 64 classes (`/home/user/fortress-wdet/Library/String.fss` against `String.fss`). So a component compiled alone keeps the temporaries' numbers that the old code gave it alone. In the fixed group, each library jar's temporaries start at 2:
- `fortress.FortressLibrary`: `unit✎2` to `unit✎26`, `reduction✎17`, `reduction✎19`. These are unchanged, since it is the first component with temporaries.
- `String`: `unit✎2` to `unit✎14`, `reduction✎13`. They were `unit✎30` to `unit✎42`.
- `List`: `un
~~~~

## [S37] explorations/compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md, "3. Is it correct?"

`facts-extract.sh 'doc:explorations/compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md#3. Is it correct?'`

explorations/compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md:29-37, 3150 bytes, cut at 2500.

~~~~
## 3. Is it correct?

Yes. The evidence, beyond the worker's (`NAMES.md`, sections 3 and 4):

- **The merge.** `main` moved by R-1485's checker fix (`f3777331a8`: `scala_src/typechecker/OverloadingChecker.scala` and compiler tests) and records. No file is shared with the branch; `git merge main` made `2e4fc64f27` with no conflict, and the suites of section 5 ran on the merged code.
- **No program behaves differently.** Every changed name is written and read by the same code: the instance table by `CodeGen.java:3181` and `OverloadSet.java:1039`, both through `cacheTableName`; the overloading name by `OverloadRewriteVisitor` alone, for its reference and for its declaration (`OverloadRewriter.java:74-75`), on both paths. SourceFile is read by nothing in the tree: the users of `StackTraceElement` print frames or match a class and a method name (`FileTests.java:886`), and none maps a frame to its file. The suites pass (section 5), and the programs print what they printed (`NAMES.md`, 3.2).
- **Temporaries stay distinct where they must.** Within a unit, one counter runs through its three desugarings (`PreDisambiguationDesugarer` begins it; `Disambiguator`'s pattern desugarer and `PreTypeCheckDesugarer` resume it), and every caller of `gensym`, `gensymId` and `genSerNo` runs inside one of these windows: the two pre-desugaring visitors and `PatternMatchingDesugarer` are constructed only there (a grep of their constructors). Outside the windows only walk's `DesugarerVisitor` names temporaries, with the prefixes `t1`, `t2` and `outcome`, which no unit counter uses, so the JVM's counter and a unit's cannot give one name twice. Across units, two units' temporaries could already share a number before the fix, since components compiled or cached in different JVMs each started near 1; and an api carries none: the 28 api entries (`.tfi`) of the one-library group's analysed cache hold no `✎` name, where `FortressLibrary`'s component entry holds 54 occurrences. No phase runs units concurrently (no executor or thread in `compiler/phases/`, `repository/` or `Shell.java`), so the swapped static is safe.
- **Places stay distinct where they must.** `withoutFolders` keeps the file's base name with its extension, the line and the columns, and in an overloading name the api that qualifies each member. A component class's instance tables are its own top-level declarations, all in the component's file, whose base name is the component's; two apis or components of one name cannot me
~~~~

## [S38] explorations/compile-ladder/fix-deterministic-compile/TASKS.md, "3. Before and after"

`facts-extract.sh 'doc:explorations/compile-ladder/fix-deterministic-compile/TASKS.md#3. Before and after'`

explorations/compile-ladder/fix-deterministic-compile/TASKS.md:20-57, 4192 bytes, cut at 2500.

~~~~
## 3. Before and after

All compiles ran in the one worktree, so that the source paths written into the classes are the same on both sides. "Group" is `OneLibraryComponents.test`, the fourteen components compiled in one JVM in their dependence order. "Alone" is `RangeInternals` compiled in a JVM of its own, cold for it, against a copy of the group's caches with its jar and its `analyzed_cache` entry removed (`tmp/det/comp-alone.sh`, Commands). The comparator `jarcmp.py` is the one in `explorations/reviews/compiler-architecture-review-2026-12-14.md`, "Appendix: the trial script and the comparator, verbatim": it compares jars entry by entry, by name and bytes. `normcmp.py` (Appendix) compares them after it renumbers each side's task classes from 0 in their own order, in entry names and in each class file's constant pool.

Before: the old code is the seeded build of `8b74a844c4`. The group's jars are the base build's `caches-one`, filled by `OneLibraryComponents.test`, as the seeding copied them with their paths rewritten to the worktree. Their `RangeInternals` tasks run from `$task6`.

```
$ python3 -I jarcmp.py before-alone/jar bg-ri          # RangeInternals, old code: alone against group
DIFFER RangeInternals.jar: 291 entries (271 classes), 6 differ, 18 in one only
   differs: RangeInternals$\=fn@1386\!13-1396\!18⟦⟧.class          ... and five more closures
   in one only: RangeInternals$task0⟦⟧.class                      ... $task0 to $task5 against $task6 to $task11
$ python3 -I normcmp.py before-alone/jar bg-ri          # the same pair, tasks renumbered
RangeInternals.jar: 291 entries, 6 task classes; raw: 24 entries differ or in one only; renumbered: 0 differ, 0 in one only; least task number A {'RangeInternals': 0} B {'RangeInternals': 6}
```

So R-1488 reproduces at the base, and its only difference is the numbering. The 6 closures differ because they name task classes (`\=RangeInternals\%task1`, `LRangeInternals$task1;` in their constant pools).

After: `ant compileAll` (`BUILD SUCCESSFUL`, 58 s), then `ant testOneLibrary`, whose first test is `OneLibraryComponents.test`, into `ProjectFortress/test-caches/fast-onelibrary`; then `RangeInternals` alone against a copy of those caches.

```
$ python3 -I jarcmp.py after-alone/jar ag-ri            # RangeInternals, fixed: alone against group
same RangeInternals.jar: 291 entries (271 classes), 0 differ, 0 in one only
TOTAL jars 1, entries 291, classes 271, jars differing 0
$ python3 -I jarcmp.py a
~~~~

## [S39] explorations/compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md, "3. Is it correct?"

`facts-extract.sh 'doc:explorations/compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md#3. Is it correct?'`

explorations/compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md:14-22, 3208 bytes, cut at 2500.

~~~~
## 3. Is it correct?

- **Every task gets a counter.** `CodeGen` has three constructors: the top-level one, which `CodeGenerationPhase` calls once per component (`compiler/phases/CodeGenerationPhase.java:195`, inside the loop over `previous.componentIterator()`, components only), and two copy constructors, which every nested `new CodeGen(this ...)` in `CodeGen.java` goes through. The top-level one makes `taskClasses = new int[1]`; the copy shares it. So `delegate`, the only caller of `gensymTaskName`, never sees a null counter, and all tasks of one component draw from one counter: names stay distinct within the component.
- **Names stay distinct across components in one class loader.** The prefix is `packageAndClassName`, which is assigned only in the top-level constructor (`NamingCzar.javaPackageClassForApi(c.getName())`) and copied by the copy constructor (`grep -n 'packageAndClassName\s*=' compiler/codegen/*.java`: `CodeGen.java:427` and `:477`, and `VarCodeGen`'s own unrelated field). So a task's name starts with its own component's class name, as a closure's (`<C>$fn@<span>`) does. Two components could share a task name only if they shared a class name, and then their component classes would collide already. The old counter gave no extra protection across jars either: the library and a program are compiled by different `fortress compile` JVMs, each starting at 0. Checked on the fixed group's fourteen jars (`tmp/det/after-group` in the worktree, a script over the entry names): no class entry is in two jars, and the task classes are `CovariantCollection$task0..2`, `RangeInternals$task0..5` and `fortress/FortressLibrary$task0..5`. Generic task templates (`<C>$taskN⟦⟧`) keep the same prefix, so their instantiations stay apart too.
- **Nothing reads a task's number.** `grep -rn '\$task' ProjectFortress/src` outside `CodeGen.java` finds only the comment in `runtimeSystem/BaseTask.java:32`, `ArmInLineJUTest` (matches `$task` with no number) and the generator itself. A task's trace name is its caller's class name (`generateTaskTraceName` calls `BaseTask.callerClassName`), not its own. No `src-one` file names tasks. So no program behaves differently.
- **Tasks and closures resolve.** The worker's `ant testOneLibrary` on the fixed build passed 243 of 243 (`TASKS.md` section 4); its run tests link the renamed `RangeInternals` and `CovariantCollection` task classes and the closures that name them.
- **A component's classes no longer depend on what its JVM com
~~~~

## [S40] explorations/compile-ladder/fix-deterministic-compile/REPORT.md, "6. Before and after (step 3)"

`facts-extract.sh 'doc:explorations/compile-ladder/fix-deterministic-compile/REPORT.md#6. Before and after (step 3)'`

explorations/compile-ladder/fix-deterministic-compile/REPORT.md:75-96, 2183 bytes.

~~~~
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
~~~~

## [S41] explorations/compile-ladder/fix-deterministic-compile/SKEPTIC.md, "3. Correctness"

`facts-extract.sh 'doc:explorations/compile-ladder/fix-deterministic-compile/SKEPTIC.md#3. Correctness'`

explorations/compile-ladder/fix-deterministic-compile/SKEPTIC.md:69-92, 3722 bytes, cut at 2500.

~~~~
## 3. Correctness

**Dispatch order.** A dispatch method tests its arms in `specificDispatchOrder` (`OverloadSet.java:619`), taken from `specificFirst`. `specificFirst` is computed as at the base: the same edges, from each more specific member to the less (`:454-458`), the same `TopSort.prioritized(..., ARM_ORDER)` call (`:468`), now before the subset loop instead of after it. That loop reads no edge and no predecessor count. So every dispatch method tests from the most specific declaration to the least, in the base's order. Run: `ant testOnly -DtestPattern=OrderJUTest` (ClosureTableOrder 5, DispatchInferenceOrder 1, DispatchOrder 6, ForwarderOrder 4, GenericFinderOrder 1, NarrowingBridgeOrder 2, PartialOrder 4): every class `Failures: 0, Errors: 0`, `BUILD SUCCESSFUL`.

**The subset at a shared signature.** `prioritized` emits a more specific member g before a less specific f, so f's subset is put last and stays (`:527`); it holds every member at or below f, g's among them (`:518`). A call at that signature dispatches over the larger set, most specific first. In R-1484's classes both forms call the same two bodies; in CompactFullRange3D, the class whose 21-arm form no base run of mine drew, the dispatch `narrowToRange(Range)FullRange` reads, `javap -c -p`:

```
fix:   instanceof OpenRange -> #388; instanceof OpenRange -> #388; instanceof Range -> #394; else #394
base:  instanceof OpenRange -> #388; else #394          (default hashes)
```

**No program behaves differently.** Each class that the fix changes equals a class that the base build writes in some hash mode (the probes: `MixedSelf` equals the base's `=0` and `=3`, `OrphanTwo` the base's `=3`, `TwoOverrides` the base's default and `=0`), or calls the same bodies (RangeInternals, above). Runs: `MixedSelf` prints `1`, `2`, `TwoOverrides` `1`, on the fix and on two base draws each; `OrphanTwo` prints `1` and then dies with `AbstractMethodError` on all three (REPORT, section 5). The one library compiled by `OneLibraryComponents.test` at `6445e57a9b`'s code against the base build's stored jars (`/home/user/fortress-base42`, the tree path normalised in each class's Utf8 constants): 14 jars, every entry the same but `RangeInternals$CompactFullRange2D`, `$CompactFullRange3D`, `$StridedFullRange2D`, the three whose stored form was 19 `instanceof` (stored `19 19 19 21`, the fix `21 21 21 21`).

**The output no longer varies at the sites fixed**, `6445e57a9b`'s classes (scratch copy, then the real build), each
~~~~

## [S42] explorations/compile-ladder/fix-deterministic-compile/CHECKER.md, "5. Before and after"

`facts-extract.sh 'doc:explorations/compile-ladder/fix-deterministic-compile/CHECKER.md#5. Before and after'`

explorations/compile-ladder/fix-deterministic-compile/CHECKER.md:86-122, 3848 bytes, cut at 2500.

~~~~
## 5. Before and after

Each run compiles in a JVM of its own, with a fresh copy of the tree's `default_repository/caches` as `FORTRESS_CACHES` and `-Dfortress.caches`, `FORTRESS_THREADS=4` for the junit route and 1 for the direct compile. Two routes:

- **link test route:** from `ProjectFortress/`, `java $(grep -v '^#' ../bin/fortress_jvm_flags) -Xmx4g -Xss64m [hash flags] -Dfile.encoding=UTF-8 -Dfortress.caches=$P -cp "$(../bin/fortress_classpath | tail -1)" com.sun.fortress.Shell junit compiler_tests/OverloadedFnValueCapturedLink.test compiler_tests/XXXOverloadedFnValueCaptured.test`;
- **direct compile:** `bin/fortress compile compiler_tests/XXXOverloadedFnValueCaptured.fss`, with the hash flags in `JAVA_FLAGS`.

Hash flags: none (default), `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`, the same with `=3`. Jars compared entry by entry (names and bytes, a small `zipfile` script in scratch, as `jarcmp.py` does).

| | default | `hashCode=0` | `hashCode=3` |
|---|---|---|---|
| link test route, base code | `⟦ZZ32,ZZ32⟧` first; `OK (2 tests)` | `⟦Any,ZZ32⟧` first; `OK (2 tests)`; against default `2 differ` | as default; `0 differ` |
| direct compile, base code | `⟦ZZ32,ZZ32⟧` first | as default, `0 differ` | as default, `0 differ` |
| link test route, fixed (`fcbdd908b8`'s build) | `⟦ZZ32,ZZ32⟧` first; `OK (2 tests)` | `0 differ`; `OK (2 tests)` | `0 differ`; `OK (2 tests)` |
| direct compile, fixed | `⟦ZZ32,ZZ32⟧` first | `0 differ` | `0 differ` |

```
bj-def vs bj-h0: entries 2/2, classes 2, 2 differ, 0 in one only      # base, link test route
   differs: XXXOverloadedFnValueCaptured$\=fn@12\!9-15\!4.class
   differs: XXXOverloadedFnValueCaptured.class
aj-def vs aj-h0: entries 2/2, classes 2, 0 differ, 0 in one only      # fixed
aj-def vs aj-h3: entries 2/2, classes 2, 0 differ, 0 in one only
bj-def vs aj-def: entries 2/2, classes 2, 0 differ, 0 in one only     # fixed = the base's default draw
```

In `javap -v`, the two base forms differ only where they name the intersection: in the component class, the constant pool, the `checkcast`, the closure's constructor call and the local variable table's type of `f`; in the closure, the type of its field `f` and its constructor's descriptor. Each mode drew the same form in a second run. The `OK (2 tests)` is the link test's pass and the XXX test's expected failure (R-1421: the run dies on the intersection whatever its order).

An instrument of the fixed site, by the link test route under 
~~~~

## [S43] explorations/compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md, "4. Correctness"

`facts-extract.sh 'doc:explorations/compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md#4. Correctness'`

explorations/compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md:34-118, 8620 bytes, cut at 2500.

~~~~
## 4. Correctness

### 4.1 The order no longer varies

Each run compiles in a JVM of its own, with a fresh copy of `/home/user/fortress-fnorder/default_repository/caches`. "old" puts the base build's 32 `Functionals*.class` files ahead of the tree's build on the class path, "fix1" the 32 of `fcbdd908b8`'s build, "new" none (the amended build), so all compile in one tree and their jars compare entry by entry (names and bytes). Hash modes: none (def), `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0` (h0), the same with `=3` (h3).

- **The link test route** (`fortress junit compiler_tests/OverloadedFnValueCapturedLink.test compiler_tests/XXXOverloadedFnValueCaptured.test` from `ProjectFortress/`, `FORTRESS_THREADS=4`), the worker's route of `CHECKER.md` section 5:

```
o-def vs o-h0: entries 2/2, classes 2, 2 differ    XXXOverloadedFnValueCaptured$\=fn@12\!9-15\!4.class, XXXOverloadedFnValueCaptured.class
o-def vs o-h3: 0 differ
n-def vs n-h0: 0 differ        (fix1)
n-def vs n-h3: 0 differ        (fix1)
n2-def vs n2-h0: 0 differ      (new)
n2-def vs n2-h3: 0 differ      (new)
o-def vs n2-def: 0 differ      (fix1's n-def too)
```

  Every run: `OK (2 tests)`. In `javap -v`, old under h0 names `Intersection⟦Arrow⟦Any,ZZ32⟧,Arrow⟦ZZ32,ZZ32⟧⟧`, every other run `Intersection⟦Arrow⟦ZZ32,ZZ32⟧,Arrow⟦Any,ZZ32⟧⟧`. This reproduces the worker's table.

- **Above four declarations**, where the disambiguator's order is no hash draw but a hash set's order of the names, which hold the source's path (`CHECKER.md` section 2, step 3). `SkFive`, compiled with `bin/fortress compile` and run with `bin/fortress run`:

```
component SkFive
export Executable
object O end
hh(x: ZZ32): ZZ32 = 1
hh(x: String): ZZ32 = 2
hh(x: Boolean): ZZ32 = 3
hh(x: RR64): ZZ32 = 4
hh(x: Any): ZZ32 = 5
run(): () = do
    z: ZZ32 = 5
    r: RR64 = 1.5
    f = hh
    assert(f(z), 1, "ZZ32")
    assert(f("s"), 2, "String")
    assert(f(true), 3, "Boolean")
    assert(f(r), 4, "RR64")
    assert(f(O), 5, "Any")
    println("PASS")
  end
end
```

  Old, fix1 and new each compile (exit 0) and print `PASS`, under def and h0. Old def against old h0: 0 differ; fix1 def against fix1 h0, new def against new h0, fix1 against new: 0 differ. Old against fix1: `SkFive.class` differs, and `javap -c -l -p` shows one line apart, the local variable table's type of `f`: old `Intersection⟦Arrow⟦FRR64,FZZ32⟧,Arrow⟦FZZ32,FZZ32⟧,Arrow⟦String,FZZ32⟧,Arrow⟦Any,FZZ32⟧,Arrow⟦FBoolean,F
~~~~

## [S44] explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md, "4. R-996's measure, before and after"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md#4. R-996's measure, before and after'`

explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md:139-149, 2180 bytes.

~~~~
## 4. R-996's measure, before and after

Two cold compiles, one under the default identity hashes and one under `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`, of the prelude's `LibraryBuiltin/CompilerBuiltin.fss` (into a copy of the build's caches without its entries) and of the one library's fourteen components (`OneLibraryComponents.test`'s list and order, `FORTRESS_LIBRARY=one`, into an empty caches folder), by the tree's `bin/fortress`; the classes compared by bytes, then by `javap -c -p` with constant-pool indices blanked, then the members as a multiset ("order only"). The script and the comparer are scratch (`tmp/`), as run 4's E ran them.

| code | prelude `CompilerBuiltin` (241 classes) | the one library's 14 components (2,194 classes) |
|---|---|---|
| base `0f595ad34f` (run 1's landing) | 3 differ: 1 order only (`CompilerBuiltin$Boolean$DefaultTraitMethods`), 2 code (the `NoneObject` and `SequentialGenerator` `nest` closures) | 33 differ: 17 order only, 16 code |
| `bfa95e82fc` (the two traced orders) | 0 | 1: `RangeInternals$\=fn@1345\!13-1355\!18⟦⟧`, code (the finder's name) |
| final, the build of `5b42143876` (the code of `564085f8a0`, the rung's last code) | 0 | 0 |

The base's 33 of the one library: `List.class`, `List⚙$||…`, `RangeInternals$BoundedRange2D$DefaultTraitMethods`, `…BoundedRange3D$DefaultTraitMethods`, `…BoundedScalarRange$DefaultTraitMethods`, `…ExtentScalarRange`, `…FullRange2D$DefaultTraitMethods`, `…FullRange3D$DefaultTraitMethods`, `…LeftScalarRange`, `…OpenScalarRange`, `FortressLibrary$Condition⟦⟧$DefaultTraitMethods`, `…FilterGenerator2⟦⟧$DefaultTraitMethods`, `…FullRange⟦⟧$DefaultTraitMethods`, `…ImmutableArray⟦⟧$DefaultTraitMethods`, `…ReadableArray⟦⟧$DefaultTraitMethods`, `…SimpleMappedIndexed⟦⟧`, `…SimpleMappedSeqGenerator⟦⟧`, `…SimpleNestedSeqGenerator⟦⟧`, `…ZeroIndexed⟦⟧$DefaultTraitMethods`, `FortressLibrary.class`, and the generic function classes `+`, `-`, `=`, `CAP`, `CMP`, `FORWARD_CMP` (three), `SQCAP` (three), `SQCUP`, `ProdReduction.distribute`, `SumReduction.distribute`. No closure-table field differed in any run.
~~~~

## [S45] explorations/reviews/batch-39c-review.md, "R-996 at the curator's word, judged"

`facts-extract.sh 'doc:explorations/reviews/batch-39c-review.md#R-996 at the curator's word, judged'`

explorations/reviews/batch-39c-review.md:156-170, 6297 bytes, cut at 2500.

~~~~
#### R-996 at the curator's word, judged

**His word.** At 15:07:33 UTC: "If like you said that the fix for R996 goes into later batch, so let's make it the next one, run 3, if possible. And if not, then the very next one." (o, the coordinating session's transcript at `2026-12-09T15:07:33Z`). The "you said" is the coordinator's message of 14:58:11: "a row filed earlier (R-996) records that the code generator chooses between two equal bridge methods in an order that varies from build to build ... R-996's fix goes into a later batch" (o). At that moment R-996's row read "the order in which the code generator writes a class's methods and a dispatch method's tests follows the JVM's identity hashes, so two compiles of one source can differ in bytes" (o, `git show 2f1b01c2d1:explorations/fortress-gap-ledger.md`, its line 1272); the ledger worker rewrote it to the bridge tie before run 3 (`08dfd400fe`) (h). So his word covered both: the bridge's choice, which he was told of, and the byte order, which the row held (i).

**What D built.** The bridge passes take a name's candidates by place (section 1). Its test, `compiler_tests/BridgeTieByPlaceCompiled`, has twelve objects, each its own draw; on the base 'pairs wide wide pairs pairs pairs wide wide pairs wide wide wide' by default and 'pairs wide pairs pairs wide pairs pairs pairs pairs pairs wide pairs' under `-XX:hashCode=0`, and twelve 'wide' under both on D's code (D's REPORT.md, R-996) (h). The behaviour that took the slice off the list, a bridge that calls an abstract method on one compile and a body on another, is gone, and the test showed both draws on the base as the record asked (D2) (h, i).

**What remains, and its site.** R-996's landed line: two cold compiles of `LibraryBuiltin/CompilerBuiltin.fss` on `d06e4710e5`, one under `-XX:hashCode=0`, differ in 17 of its 241 classes, 16 in a dispatch method's order of tests between excluding arms (`GreaterThan` before or after `Unordered`; `FZZ32`, `FZZ64`, `FNN64`), 1 in the order of its methods; no method that a call reaches changes (o, `facts-extract.sh 'R-996'`). Two limits of that line (i):
- It measures the compiler's prelude, which the switch-over deletes, not the fourteen components of the one library that the compiled path moves onto; no run compared those under two hash modes (h: D's REPORT.md, R-996, names only `CompilerBuiltin`).
- It names no site. Read in the code, no run shows it: `OverloadSet.split` fills `pofuns` in the iteration order of `less
~~~~

## [S46] explorations/compile-ladder/rung-compiled-generic-functional/SKEPTIC.md, "Findings"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-generic-functional/SKEPTIC.md#Findings'`

explorations/compile-ladder/rung-compiled-generic-functional/SKEPTIC.md:21-32, 4229 bytes, cut at 2500.

~~~~
## Findings

1. **A forked argument that is an overloaded function as a value died (defect of the change; fixed).** `three(work(3), hh, work(4))`, `three(a: ZZ32, g: ZZ32 -> ZZ32, b: ZZ32)`, `work` a loop, so the arguments fork; walk prints 10. On the worker's head (`run4.sh SiteFork`): `java.lang.Error: Unable to read serialized data for Intersection??, recommend you delete the Fortress bytecode cache and relink`. `genParallelExprs` names the task's `result` field by the argument's type, the intersection, which no class names; `receiveAt` had carried the receiving arrow into the task, as REPORT.md's decision 4 says, but the task class could not load. Decision 4's "no run reaches a forked function value, so only reading shows it" is where I differ: this run reaches it.
2. **An overloaded function as a value that no call's parameter receives dies at run time in three places (incomplete repair of R-448; recorded).** Each crashed the code generator on the base (R-448's 'IndexOutOfBoundsException'); walk runs each:
   - captured by a function expression (`f = hh`, `c = fn (y: ZZ32): ZZ32 => f(y)`), and a top-level `ff = hh`: 'Unable to read serialized data for Intersection??' (`run4.sh SiteCaptured`, `SiteTopVar`); R-1421, `compiler_tests/XXXOverloadedFnValueCaptured`;
   - returned at a declared arrow type (`getH(): ZZ32 -> ZZ32 = hh`, `getH()(z)`): 'IncompatibleClassChangeError: Class ...$\=hh{...}?$\=Arrow?fortress\|AnyType\%Any,...FZZ32? does not implement the requested interface \=Arrow?...FZZ32,...FZZ32?' (`run4.sh SiteReturn`); R-1422, `compiler_tests/XXXOverloadedFnValueReturned`.
   A field (`W(hh)`), two arguments (`pair(hh, hh)`), a dotted call's argument, an `if` at a typed binding, a variable passed on (`app(f, z)`), a functional method's name (`apS(area, s)`), each runs, 1/21/1/1/1, 2, 1/3, 4, as walk (`SiteField`, `SitePair`, `SiteDotted`, `SiteIf`, `SiteVarArg`, `FmValue`). Neither failure is small: the first is R-559's mechanism, a run-time class for an intersection type, at a variable's field; the second asks a cast at every return site. Fork X3: reported, its rows drafted.
3. **The refusal reaches more than R-1420 said, and Appendix I's new sentence said more than holds (correction).** `p: String -> () = println` (one library) and `g: RR64 -> RR64 = sgn` beside `sgn[\nat n\](v: Vector[\RR64,n\])`: 'Can't compile an overloaded function as a value that no arrow type receives yet, where a declaration has static parameters or varargs, or the dec
~~~~

## [S47] explorations/reviews/compiler-architecture-review-2026-12-14.md, "3.3 The result"

`facts-extract.sh 'doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#3.3 The result'`

explorations/reviews/compiler-architecture-review-2026-12-14.md:361-404, 2575 bytes, cut at 2500.

~~~~
### 3.3 The result

```
$ nice -n 19 trial.sh /home/user/fortress-base41 <scratch>        # the appendix's script
== compiled jars, cold prelude
same fortress.CompilerBuiltin.jar: 305 entries (241 classes), 0 differ, 0 in one only
TOTAL jars 2, entries 306, classes 242, jars differing 0
== compiled jars, one library (program cold, library copied)
same CC64MandelbrotStored.jar: 72 entries (64 classes), 0 differ, 0 in one only
TOTAL jars 15, entries 3393, classes 2260, jars differing 0
== stamped classes
same expanded.jar: 894 entries (894 classes), 0 differ, 0 in one only
$ python3 -I jarcmp.py cold-A/nativewrapper_cache cold-B/nativewrapper_cache | tail -1
TOTAL jars 16, entries 16, classes 16, jars differing 0
```

**What was really compared.** The cold comparisons are AnyType, CompilerBuiltin and the 16 prelude native wrappers: 322 entries in all. Add the program's 72 entries and the 894 stamped classes, and that makes 1,288 entries compared. The library's jars in the "one library" line were copied into both folders, so their equality proves nothing.

**The comparator.** The raw files differ, and a one-bit change is caught:

```
$ cmp -s cold-A/.../fortress.CompilerBuiltin.jar cold-B/.../fortress.CompilerBuiltin.jar || echo differ
raw jar files differ (zip metadata)
$ python3 -I jarcmp.py neg/a neg/b          # one bit flipped in one class of a copy of the program's jar
DIFFER CC64MandelbrotStored.jar: 72 entries (64 classes), 1 differ, 0 in one only
   differs: CC64MandelbrotStored$maxIter.class
```

**The program and the verifier.**

- The run printed `totals 19046 19046 19046; sum of z.re -470.30029335429936` and `PASS`.
- With `-Xlog:verification=info`, the fall-back list is F-521's seven: `FortressBuiltin$NN32`, `$RR32`, and `FortressLibrary$NN64`, `$RR64`, `$ZZ`, `$ZZ32`, `$ZZ64`.
- All 894 stamped classes are version 50.
- The 17 native wrappers of the one library's folder are version 69. 9 were verified "with new format", and none fell back.

The trial took about 2 minutes from start to end, and the base build was left clean (`git -C /home/user/fortress-base41 status --porcelain` prints nothing).

**What it proves.** The harness has no noise of its own on one build:

- two cold compiles give equal classes, as F-354 has it;
- the stamped classes of two runs at one thread are equal, which F-354 does not cover;
- the comparator catches a change.

It does not prove that two **builds** of equal code give equal classes. F-354 says no run has compared t
~~~~

## [S48] explorations/java-baseline/REPORT.md, "6. Fork/join: the baseline in the shape of the library and the compiled runtime"

`facts-extract.sh 'doc:explorations/java-baseline/REPORT.md#6. Fork/join: the baseline in the shape of the library and the compiled runtime'`

explorations/java-baseline/REPORT.md:195-286, 10751 bytes, cut at 2500.

~~~~
## 6. Fork/join: the baseline in the shape of the library and the compiled runtime

`variants/forkjoin/FlatArrays.java` gives the vocabulary's loops and sums the shape that the Fortress library and its compiled runtime give parallel work, on a `java.util.concurrent.ForkJoinPool`. What a piece computes once it is no longer split is the baseline's plain loop, so its time is a floor for what compiled Fortress could reach with this structure and unboxed arrays.

| Shape | In the tree | In the variant |
|---|---|---|
| a parallel range | `Library/RangeInternals.fss:1310-1345`: a range of more than `grainSize` = 16 elements (`:20`) splits at the highest power-of-two boundary inside it; the two parts are the arms of a `do ... also do` | `forRange`, used by the model's row loops (`rows(rmsn)`, `rows(sm)`, ...), by `adam`'s loop over the 4,192 elements, by the loop over the planes and by the elementwise passes |
| a reduction | the same split, the two results joined; at most 16 elements fold left to right (`:1365-1373`) | `dot`, `sum`, `max`: no shared accumulator |
| the matrix product | `Library/FortressLibrary.fss:3044-3102`: the largest of the three dimensions is halved by `partition` (the largest power of two below it); the halves of the rows and of the columns are forked, the halves of the summed dimension run in sequence; it stops at one element | `mma`, under `mul`, `mulT`, `addMulT`, `tMul` and on each plane under the three `heads*` |
| the arms | `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1717-1770` and `runtimeSystem/BaseTask.java`: every arm but the first becomes a task object; `forkIfProfitable` forks it if the pool has more than one thread and the worker's surplus of queued tasks is at most the spawn threshold (5, `FortressExecutable.java:26`); the first arm runs in place; `joinOrRun` joins the task or runs it in place | `Arm`: the same two methods; the program's body runs as a task of the pool |

Not given the shape: `gatherAdd`, `onehotTMul`, `addInto` and the elementwise loops written in `step` itself stay plain loops, and `onehotTMul` stays a scatter where the Fortress multiplies by a 0/1 matrix.

**Grains.** `baseline.grain` is the range's grain and `baseline.mmgrain` the product's: a product whose three dimensions are all at most that is one plain block. The library's own are 16 for the range and 1 for the product, which has no grain: it forks down to single elements. Timed: the library's (16, 1); (16, 16), the product g
~~~~

## [S49] explorations/compile-ladder/rung-label-exit/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-label-exit/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-label-exit/REPORT.md:12-20, 2029 bytes.

~~~~
## What changed and why

`CodeGen.java` gets two members directly above `defaultCase` (`compiler/codegen/CodeGen.java:1800-1881`), and the runtime one class, `runtimeSystem/LabelExit.java`.

- `forLabel` (`CodeGen.java:1817`) makes a new `LabelExit.Target` for each evaluation of the block and keeps it in an immutable local under the label's name. The body is compiled in a nested scope that holds that local. An exception-table entry for `LabelExit`, written after the body's code so that the entries of a label, a `try` or an `atomic` block nested in the body come first, leads to a handler that calls `LabelExit.valueAt(target)`: it answers the exit's value where the exit names this evaluation and throws every other exit on. The value is cast to the label's type.
- `forExit` (`CodeGen.java:1862`) evaluates the `with` value, or pushes `()`, loads the target's local, and throws `LabelExit.of(value, target)`.
- `LabelExit` (`runtimeSystem/LabelExit.java:14`) is a Java `Error` that is no `FException`, without a stack trace. `LabelExit.Target` (`:19`) is an `FValue`, so that a closure holds it as it holds any immutable variable.

How an exit reaches its label from a loop's body. The body of a `for` is a function expression, and an arm of a parallel group a task; each takes the variables of the enclosing block that its body names from `FreeVariables`, in which every identifier counts (`compiler/codegen/FreeVariables.java:98`), the target of an exit among them. So the closure's class gets a field for the label's local with no change to `forFnExpr`, `delegate` or `forLetFn`. The checker lets no variable in scope share a label's name ('Cannot use an existing identifier … for a 'label' expression', `scala_src/typechecker/impls/Misc.scala:704`), so the name is free in the code generator's environment of locals. The exit thrown in the closure passes the library's code, and a group of forked arms joins the arms that it forked before it throws the exit on (`CodeGen.joinForkedArms`, `CodeGen.java:1681`; P-175).
~~~~

## [S50] explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md:11-31, 7592 bytes, cut at 2500.

~~~~
## What changed and why

| step | row | commit | file and member | test |
|---|---|---|---|---|
| 1 | R-890, R-891 | `a135d47f86` | `CodeGen.forTry` (`CodeGen.java:3048`) | `compiler_tests/FinallyOnEscape` (promoted from `XXXFinallyOnEscape`), `TryFinallyNoCatch` (promoted from `XXXTryFinallyNoCatch`) |
| 2 | R-1041 | `0d37c02012` | `CodeGen.forLabel` (`:2576`), `forExit` (`:2624`); `LabelExit.of`, `completed`, `leave` (`runtimeSystem/LabelExit.java:45-64`); `LibraryNames.exceptionClass` (`compiler/runtimeValues/LibraryNames.java:39`) | `compiler_tests/ExitAfterLabelCompletedCompiled`, rewritten |
| 2 | R-1403 | `08b29740aa` | none (walk's half, measured) | `tests/XXXLateExitDiscardsAtomicWalk.fss` |
| 3 | item 501 | `90f4dff953` | `CodeGen.joinForkedArms` (`:2435`); `BaseTask.unforkIfNotStarted` (`BaseTask.java:137`) | `compiler_tests/GroupJoinsOnJvmErrorCompiled` |
| 4 | R-876 | `729d4a2527` | `BaseTask.joinOrRun` (`:175-196`) | `compiler_tests/DrandomScheduleFreeCompiled` |
| 5 | R-987 | `e5c65dcc46` | `ParallelismAnalyzer.forComponentDoFirst`, `for_RewriteFnAppOnly` (`compiler/codegen/ParallelismAnalyzer.java:202`, `:218`) | `compiler/codegen/ForkByWorkJUTest` |
| 6 | R-1349 | `8267b60524` | `CodeGen.forObjectDecl`'s field loop, step 4 (`:6061`) | `compiler_tests/FieldInitializerReadsEarlierField` (promoted from `XXXFieldInitializerReadsEarlierField`) |
| 7 | R-996 | `60eda9af65` | `OverloadSet.split`, `ARM_ORDER` (`compiler/OverloadSet.java:394`, `:502`) | `compiler/codegen/DispatchOrderJUTest` |
| 7 | R-996 | `85e5eb1568` | `CodeGen.dumpMethodChaining`, `inWrittenOrder` (`CodeGen.java:1107`, `:1193`) | `compiler/codegen/ForwarderOrderJUTest` |

1. **R-890.** `forTry` emitted the `finally` block once, after the label that the block's normal completion and a taken `catch` reach; the rethrow and `throwForbiddenException` threw before it, an exit (a `LabelExit`, no `FException`) passed it, and a `catch` body that threw skipped it. Now one copy of the `finally` block runs after the normal ways, and a handler of every `Throwable` (type `null`) over the block and its clauses, written after the clauses' code so that nested entries come first, keeps the escaping throwable in a compiler local, runs the same copy, and throws it on. A `try` with only a `finally` clause no longer installs the `FException` handler that fell into the `finally` block with the exception on the stack, which was R-891's `VerifyError`. One copy, not one per way out as javac writes, sinc
~~~~

## [S51] explorations/compile-ladder/rung-checker-most-specific/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-most-specific/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-most-specific/REPORT.md:14-28, 4479 bytes, cut at 2500.

~~~~
## What changed and why

1. **The signature (fork K1).** `FunctionalMethod.parameters()` (`FunctionalMethod.java:153-168`) reads a functional method's `self` parameter at its plain trait type wherever its declared type is a `TraitSelfType` that lists types: a trait whose `comprises` clause lists types, the prelude's `comprises T` spelling, and the self type from the F-bound as before. It copies the parameter list only where it changes a parameter. The bodies keep the meet: they are checked from the declaration's own AST (`ast()`), and the overloading check's exclusion test reads the own parameters through `selfTyped` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:556-577`), which now finds them different from `parameters()` in a `comprises` trait too. So `Ratio`'s `denominator(self)` is strictly more specific than `QQ`'s, and the instance comparison of the partial order decides the self ties with no special case: in the logged census below no self tie reaches the tie at all.
2. **The order (fork K4).** `candidatesOf` (`Functionals.scala:931-946`) takes each attempt's candidates in the order of their declarations' places, file then line then column. A candidate's place is its index entry's span, or, for a function's overloading, which has none, the span of the overloading's unambiguous name, which the declaration's span makes (`NodeFactory.java:468-472`). `PartialOrder` keeps the input order where neither candidate precedes, so the sort's head, the head of P-60's tie and the call the code generator writes from it are the program's in every run.
3. **The tie (forks K2, K3, K5).** In `resolved` (`Functionals.scala:1153-1206`), where `top` holds two or more:
   - one declaration met twice, by its span, counts once (`sameDeclaration`, `distinct`): `Library/List.fss:96-97`, whose candidates are `List.fss:130` or `:131` twice;
   - the one that `moreSpecificDeclared` puts strictly above every other on its declared arrow decides (`above`, `decided`). The declared arrow (`declaredOf`, `:958-976`) is the overloading's schema, with no static argument inferred; for a dotted method, its original method's arrow with the trait's static parameters lifted, since the schema leaves them free and the comparison crashed, 'T is not in the kind env', on `TraitOwnMethodBesideInheritedCompiled` in the first cut; and `self` at its trait wherever a `TraitSelfType` lists types (`atTrait`), as a dotted method's receiver has it in the index. This 
~~~~

## [S52] explorations/compile-ladder/rung-checker-ties-imports/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-ties-imports/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-ties-imports/REPORT.md:11-25, 4692 bytes, cut at 2500.

~~~~
## What changed and why

**R-1136, a tie among the unit's own declarations.** The head of a call's resolution kept the first candidate by place for a tie whose candidates were all the unit's own (`top.forall(ofThisUnit)`), leaving the tie to the overloading check, which accepts two generic declarations at excluding bounds. The clause and `ofThisUnit` go (f525b98dc); the clauses for P-60's tie (`tieType`), for a candidate without a declaration and for duplicates stay. Such a tie now reaches 'Ambiguous call', as through an api. `GenericTieInUnitFirstByPlace` became the refusal's test: `compiler_tests/GenericTieInUnitAmbiguous.fss` with two of its pairs and their `g`s, driven by `XXXGenericTieInUnitAmbiguous.test` (`compile_err_contains=Ambiguous call to function f1`), renamed with `git mv`.

The branch had also kept a tie that an override decides. ant testQuick on 2036c734d failed one test of 1902, `compiler_tests/XXXOverrideOverStaticParameterCompiled`: `g(B[\ZZ32\], 17)`, where the generic object `B[\T\]` overrides `A[\T\]`'s `g(self, other: T)` with `override g(self, other: Any)`, was refused 'Ambiguous call to function g ... (A[\T\], T)->String; (B[\T\], Any)->String.' instead of reaching its code-generator wall. The object does not inherit the overridden declaration (traits.tex, "Method Declarations"), so a rule decides the call. d8df33331 adds the clause: of a tie that the other clauses leave, a declaration that another of the tie overrides (the modifier `override`, a declaring type below, `self` at the same position, read from the candidate's index entry, or for a call of a functional method from the trait that its arrow's `self` names, by the declaration's span) gives way, and the one left decides (`Functionals.scala:1037-1092`, `:1279` at d8df33331). It applies only after every other clause, so no call that resolved before resolves otherwise.

**R-1145, the error reported.** `callType`, which judges an attempt's type against the call's context, took the first most specific candidate by place. With `f[\T\](x: T): T` written first, the attempt without the context kept `f[\T\]`'s `Box[\ZZ32\]`, the resolution then took the decided `f[\U\]`, and the binding failed, 'Right-hand side has type ZZ32', so the checker never reached the overloading check. `callType` now takes the decided declaration, by the same `decide` that the resolution reads (`Functionals.scala:1017-1034`, `:1094-1103` at d8df33331; 3de78a011): the attempt with the context keeps `f[\T\]`,
~~~~

## [S53] explorations/compile-ladder/rung-checker-ties-imports/SKEPTIC.md, "The fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-ties-imports/SKEPTIC.md#The fixes'`

explorations/compile-ladder/rung-checker-ties-imports/SKEPTIC.md:40-78, 5466 bytes, cut at 2500.

~~~~
## The fixes

**Correction fe0654f24: a test of the Meet Rule over two on-demand imports.** The rung's loop judges an on-demand-only set by every rule, but only No Duplicates had a test. `compiler_tests/XXXOnDemandImportsMeet.test`, `compile_err_contains=Invalid overloading of pick`. On the base (`old-fortress.sh ... junit .../XXXOnDemandImportsMeet.test`, 05:05:54 UTC, echoed 'Expected failure: XXXOnDemandImportsMeet red on the base's code, 'Saw wrong failure': the program compiles'):

    . compile .../ProjectFortress/compiler_tests/OnDemandImportsMeet
     Saw failure, but did not satisfy compile_err_contains; expected
    Invalid overloading of pick
    1) .../OnDemandImportsMeet(...)junit.framework.AssertionFailedError: Saw wrong failure. compile

On the worker's head (`junit.sh head ... XXXOnDemandImportsMeet.test`, 05:05:45): 'Invalid overloading of pick in component OnDemandImportsMeet', ' Saw expected failure'.

**Fix c397e67ba: a tie without static parameters at excluding types is an ambiguous call.** The finding: program 2 above. `tieType` read every tie among declarations without static parameters as P-60's, typed by the intersection of the return types, so a tie at a type that holds no value was typed `BottomType` and the code generator stopped, on the base and on the rung. Settled by P-181, "A call with no statically most applicable declaration is a static error, 'Ambiguous call', also at a type that holds no value ... The one exception is P-60's tie that a comprises clause covers." (`explorations/coordinator/POSITIONS.md:79`), and fork K1, "A tie among a unit's own declarations that the overloading check accepts is 'Ambiguous call', as through an api" (`explorations/coordinator/CLIMB-BATCH-38.md:673`). The ways: narrow `tieType` to ties whose declarations' parameter types do not exclude, so the head's last clause refuses the rest (taken); a clause before `tieType` in the head, which would leave `callType` typing such a tie by its intersection. The test, `compiler_tests/XXXTieNoValueAmbiguous.test`, `compile_err_contains=Ambiguous call to function f`, on the worker's head before my edit (05:05:45, echoed 'Expected failure: XXXTieNoValueAmbiguous red on the worker's head d8df33331, 'Saw wrong failure': ... 'subtypeCompareTo(...) is not implemented!''):

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh head ProjectFortress/compiler_tests XXXTieNoValueAmbiguous.test XXXOnDemandImportsMeet.test
    . compile ProjectFo
~~~~

## [S54] explorations/compile-ladder/climb-batch-38/REPAIR-review.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/climb-batch-38/REPAIR-review.md#What changed and why'`

explorations/compile-ladder/climb-batch-38/REPAIR-review.md:7-17, 3233 bytes, cut at 2500.

~~~~
## What changed and why

The ruling's steps 1 to 5, in order:

1. The three revival tests get back the tied call that rung K's decision 2 removed, word for word as at `da7e3d7eb` (`git diff da7e3d7eb -- ProjectFortress/compiler_tests/DottedMethodMeetBothBodies.fss ProjectFortress/compiler_tests/GenericBoundsNoMeet.fss ProjectFortress/compiler_tests/XXXGenericPairFreeArgument.fss` prints nothing): `DottedMethodMeetBothBodies.fss:15` `println(C.m(0))`, `GenericBoundsNoMeet.fss:16` `println(sort(ListI[\C\]))`, `XXXGenericPairFreeArgument.fss:15` `println(o(Mixed, Box[\ZZ32\]))`. Each `.test` keeps its key.
2. `ProjectFortress/compiler_tests/GenericMethodBoundsInheritedNoMeetCompiled.fss` is the program of `ProjectFortress/tests/GenericMethodBoundsInheritedNoMeetWalk.fss:6-21`; `GenericMethodBoundsInheritedNoMeetCompiledB.fss` declares `trait Tb` before `trait Ta` and `object Both extends { Tb, Ta }`. Their `.test` files, `XXXGenericMethodBoundsInheritedNoMeetCompiled.test` and `XXXGenericMethodBoundsInheritedNoMeetCompiledB.test`, key `compile_err_contains=Invalid overloading of tb in object Both`.
3. `ErrorLog` (`ProjectFortress/src/com/sun/fortress/scala_src/useful/ErrorLog.scala:18-45`) gains the list `held` and `hold(error)`, which calls `signal` and marks the error held only where this log stored it (`:38-41`). `TryErrorLog` and `DummyErrorLog` are unchanged: their `signal` throws or stores nothing, so `hold` is their `signal`, and a try checker still fails on the error. `STypeChecker.hold(hasAt, msg)` sits beside the `signal` helpers (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/STypeChecker.scala:285-286`).
4. In `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala`, the base's `unitFile` and `ofThisUnit` are back beside `duplicates` (`:1255-1257`). The head's last clause passes `top.forall(ofThisUnit)` to `signalAmbiguity` (`:1291`), whose new parameter `held` signals through `hold` (`:1398-1423`). `return None`, the `quiet` test, the order of the clauses, the coercion tie's clause (`:1270-1277`) and a tie with an imported declaration are as they were. The comment at `:1285-1289` says that such a tie's error waits for the overloading check, whose refusal of the set is reported in its place (fork K1).
5. In `ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java`: where the type check's errors are all held errors of its log and no stage before found any, they are kept aside in `heldErrors`, before
~~~~

## [S55] explorations/reviews/batch-38-review.md, "Part 1. Conformance"

`facts-extract.sh 'doc:explorations/reviews/batch-38-review.md#Part 1. Conformance'`

explorations/reviews/batch-38-review.md:295-322, 7302 bytes, cut at 2500.

~~~~
## Part 1. Conformance

No departure from a decision of the curator's landed. P-181's rule holds on the compiled path: every tie that no rule decides among a unit's own declarations is a static error. One departure from a record default, fork K1's "the error reported ... that rule's refusal", landed in the merged tree, was caught by the review and repaired in its main shape; a second shape of it stays, unrecorded (finding 1). **One finding bears on an entry he is to decide, judge-review.1; none changes a decision he has made.**

**Finding 1, the one that bears on judge-review.1: a fourth revival test was fitted to the code, and the masking it hides has no row.** Rung K's skeptic's fix `c397e67ba` made a tie at excluding types 'Ambiguous call', by P-181. In `compiler_tests/XXXOverrideReturnTypeNotSubtype.fss`, object `B`'s `override f(self, other: Number): ZZ32` beside trait `A`'s `f(self, other: ZZ32): String` is a set that the overloading check refuses, 'the return type of the overriding declaration ... should be a subtype of the' (`OverloadingChecker.scala:806`). Its call `f(B, 17)` is a tie that P-60's clause types by the intersection `String & ZZ32`, a type with no value; `println` of it is then 'Ambiguous call to function println ... BottomType', a type-check error that stops the checker before the overloading check, so the set's refusal is not reported (K's SKEPTIC.md, "The fixes": 'Tests run: 1904, Failures: 1' on `1832b87e2`) (h). The skeptic respelled the line to `r: String = f(B, 17)` and `println(r)` (`4e874efb3`), the move that the judge ruled wrong for rung K's decision 2, "fitted the tests to the code" (`JUDGE-review.md`, "Rung K was wrong"). The review passed it as a part of the fix; the judge's ruling and the repair named only decision 2's three tests (h). The repair holds only a tie among the unit's own declarations (`Functionals.scala:1291`), and `println`'s declarations are the library's, so `StaticChecker` still adds that error and returns before the overloading check (`StaticChecker.java:257-261`, `:282-287`) (c). So, read in the code and from the skeptic's run, not run here: the program as first written still reports `println`'s ambiguity in place of the override's refusal. R-1286 does not hold it: its other error is unrelated to the tie, and the repair's report reads of it "so the tie's error masks nothing there" (`REPAIR-review.md`, "The points that hold the push"); here the other error comes from the tie's own type (h, i). It is th
~~~~

## [S56] explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md, "2. L.worker.1 (R-744)"

`facts-extract.sh 'doc:explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md#2. L.worker.1 (R-744)'`

explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md:23-89, 12146 bytes, cut at 2500.

~~~~
## 2. L.worker.1 (R-744)

### What it claims

Rung L's decision 3 (`explorations/compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md:218`): "A call writing static arguments to a set with a plain method among the generic ones still stops (R-744 stays). Way not taken: instantiating the generic ones and leaving the plain one out, which would run `distribute[\K\]` where the compiled path runs the plain overload (R-744's notes). No decision of the curator covers which is right." `PLAN.md:798` asks him: "should a dotted call that writes static arguments to a name its receiver overloads by a plain and a generic method run the generic instance, or the plain overload, as the compiled path does?"

The review's reading (`batch-35b-review.md:63`): "`overloading.tex:149-151` substitutes written static arguments only 'for the static parameters of the declarations that they instantiate', which a plain declaration has none of, so the text takes the generic instance and the compiled path departs."

### The passage

`Specification/basic/overloading.tex:149-151`: "We assume throughout this chapter that the static arguments that a call writes (\secref{idn-ref}, \secref{dotted-method-calls}) have been substituted for the static parameters of the declarations that they instantiate." The revival wrote this sentence (`576b4c287`, 2026-09-30). The Working Draft had "We assume throughout this chapter that all static variables in functional calls have been instantiated or inferred" (`Specification-1.0-frozen/basic/overloading.tex:137-138`). Its decision record gives the revision's purpose: written static arguments are substituted, and unwritten ones are inferred after the selection (`explorations/compile-ladder/rung-spec-overloading/decision-record.md:15`, `:157`). It did not consider a plain declaration beside a generic one at a call that writes static arguments.

### What the passage leaves open

The sentence says where written static arguments go. It does not say that a declaration they do not instantiate drops out of the call's candidates. The rest of the chapter, read alone, keeps a plain declaration in:

- A call is characterised for applicability "by the name of the functional and its argument type" (`:135-136`). Its static arguments are not part of that characterisation.
- "A declaration $\f(\Ps)$ is \emph{applicable} to a call $\f(\Cs)$ if the call is in the scope of the declaration and $\Cs \Ovrsubtype \Ps$" (`:191-192`). The dotted form is the same, with the rec
~~~~

## [S57] explorations/compile-ladder/rung-walk-overloading-names/REPORT.md, "4. R-1358's trace"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-overloading-names/REPORT.md#4. R-1358's trace'`

explorations/compile-ladder/rung-walk-overloading-names/REPORT.md:128-142, 2411 bytes.

~~~~
## 4. R-1358's trace

Program (the rung's `tmp/`, not committed): `trait A` with `n[\T extends Object\](x: T): String = "a"`, `trait B extends A` with `n[\T extends String\](x: T): String = "b"`, `object O extends B`, `object O3 extends { Other, B }`, and `trait Q1` with only `n[\T extends String\](x: T): String = "q"`, `object Q extends Q1`. Run on the rung's build before the fix (`bin/fortress WrittenBoundsTrace.fss`, private caches):

    O.n[String](s)   a
    O.n[ZZ32](4)     a
    O3.n[ZZ32](4)    a
    O3.n[String](s)  a
    O.n(s) inferred  b
    O.n(4) inferred  a
    Q.n[ZZ32](4)     q

The member: `DottedMethodApplication.typeApply` (`DottedMethodApplication.java:149-169` at 229ff3c188) sends a call with written static arguments on an overloaded method to `genericOverloadsAt` (`:183-205`), which admits every generic method whose static parameters take the arguments in number and kind (`OverloadedFunction.compatible`, `OverloadedFunction.java:3238-3251`), reads no bound, and blesses an `OverloadedMethod` of the instances; at `[\String\]` both instances have the domain `(String)`, so the dispatch's comparison of the instances (`moreSpecificDeclaration`, neither an own generic) finds no order and the first in the overload order runs, A's here. On a single method (`_cl instanceof MethodInstance`, `:157-165`), `GenericMethod.typeApply` makes the instance at any arguments: `Q.n[\ZZ32\](4)` runs. The fix was small: `boundsHold` reads each type parameter's bounds in an environment binding the written arguments, as the instance factory binds them; `genericOverloadsAt` leaves out a method whose bound fails, and of two instances equal in domain keeps the one whose declaration lies strictly inside the other's (`declaredStrictlyBelow`, through `methodDeclaredBelow`); the single branch refuses, 'No matches for instantiation of method … a bound is not met'. After it, `GenericMethodWrittenBoundsWalk` passes all four calls.

The same at a top-level call (the instance factory `OverloadedFunction.Factory.make`, `OverloadedFunction.java:3187-3228` at 229ff3c188) is a refusal, not a choice: `g[\String\]("s")` beside `g[\T extends Object\](x: T)` and `g[\T extends String\](x: T)` stops, '… fails because their parameter lists have the same types' (probe `WrittenBoundsTopLevel.fss`). It is outside R-1358's row and member: R-1386, `tests/XXXGenericWrittenBoundsTopLevelWalk.fss`.
~~~~

## [S58] explorations/compile-ladder/rung-walk-overloading-getters/REPORT.md, "What changed and why, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-overloading-getters/REPORT.md#What changed and why, row by row'`

explorations/compile-ladder/rung-walk-overloading-getters/REPORT.md:11-26, 8882 bytes, cut at 2500.

~~~~
## What changed and why, row by row

Commits on `wip/rung-walk-overloading-getters`, oldest first: 72281c1aca (R-1385), a5d5256a5b (R-1386), d2bcd4a3de (R-1367's `bool` half), a840981315 (R-1423), 4971b81302 (R-1424), e4ad3a05d0 (R-1429), bf73edbb4a (R-1392), b45ff13166 (expected failures for R-1393, R-1394, R-1395, R-1360), 88feb07c20 (two corrections that the whole suite asked for, R-1385 and R-1386).

1. **R-1385, fixed.** `OverloadedFunction.OverloadComparisonResult.completeOverloadingCheck` now refuses a pair of a top-level function, plain or generic, and a functional method whose declared domain holds the function's (`topLevelInsideFunctionalMethod`, `topLevelFunction`, called through `refuseTopLevelInsideMethod`), with the message the existing generic-trait case gave, 'the top-level function is more specific than the functional method'. It runs after every other reading of the pair, so a pair that another rule refuses keeps that rule's message (`tests/GenericInsideTraitMethodReturnRuleWalk`, 'fails the Return Type Rule'). The parameter-by-parameter check had passed the plain pair because it reads the object `Pl` as excluding the trait `Plain` (R-697's reading), and the generic pair because `T extends SubPlain` is ordered below `Plain`. Tests promoted: `XXXPlainInsideTraitMethodRefusedWalk` to `PlainInsideTraitMethodRefusedWalk`, `XXXGenericInsidePlainTraitMethodRefusedWalk` to `GenericInsidePlainTraitMethodRefusedWalk`.
2. **R-1386, fixed.** `OverloadedFunction.Factory.make` (a top-level call's written static arguments) instantiates each generic declaration whose static parameters take the arguments, as before, and of two instances whose domains are equal keeps one whose header bounds and own `where` clause the arguments meet (`boundsHold`) beside one whose bounds they do not, and otherwise the one whose declared domain lies strictly inside the other's (`declaredStrictlyInside`), as `DottedMethodApplication.genericOverloadsAt` does for a dotted call. Test promoted: `XXXGenericWrittenBoundsTopLevelWalk` to `GenericWrittenBoundsTopLevelWalk`.
3. **R-1367, its `bool` half fixed, its `opr` half reported.** `FTraitOrObject.unifyNonVarGeneric` passes a `bool` static argument to `unifyStaticArg`, and `Bool.unifyStaticArg` binds the `bool` static parameter the declared type writes, as `IntNat` binds a size. The `opr` half is not small: inference skips an instance's `opr` arguments (`getTypeParams()` leaves them out, `FTraitOrObject.java:300`), `FTypeOpr.uni
~~~~

## [S59] SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:SKEPTIC.md#Findings and fixes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 323 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Findings and fixes                          NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Findings and fixes -> no such file: SKEPTIC.md

facts-extract: end of 

## [S60] explorations/compile-ladder/rung-walk-map-member-two-lengths/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-map-member-two-lengths/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-map-member-two-lengths/REPORT.md:11-19, 5566 bytes, cut at 2500.

~~~~
## 1. What changed and why

**Step 2, R-1578 (`f49718016f`).** The library's trait `Map` declared `member(x: Key): Maybe[\Val\]` beside `member(x: Key, v: Val): Val` (`Library/Map.fsi:32-35`, `Library/Map.fss:63`, `:68-74` at e95e207f4e). A dotted call's argument is one tuple (`basic/overloading.tex`, "Applicability to Dotted Method Calls"), so at an instance whose `Key` holds a pair, as `Map[\Any, ZZ32\]`, which the library itself makes (`Library/QuickCheck.fss:1069`), a one-argument call of a pair fits both, the second is the more specific, and the Subtype Rule asks `Val` below `Maybe[\Val\]`, which fails. Walk ran the second for such a call; the checker refused the api, 'Invalid overloading of member in trait Map'. The research of 2026-12-20 settled the repair (`explorations/reviews/run3-questions-2026-12-20.md`, section 3.4): the two-argument `member` goes, and its callers take `m.member(k).getDefault(v)`. It went from `Map`, and from `IntMap` and `PrefixMap`, whose pairs were valid (their keys hold no tuple) but which follow `Map` by the library's consistency across its maps (the coordinator's ruling on the point the Fable read left open), with its bodies and doc comments (`Library/IntMap.fss:43-45`, `:154-156`, `:280-283`, `:463-465`, `Library/PrefixMap.fss:93-98` at e95e207f4e). The callers, respelled (lines at `73a542793e`): `Library/Relation.fss:34`, `:171`, `:176`, `:183`; `Library/QuickCheck.fss:1082`; the team test `ProjectFortress/tests/MapTest.fss:63` (its value, 77 for an absent key, kept) and the commented line `tests/WordCountSmall.fss:25`; the demos `ProjectFortress/demos/wordcount.fss:24`, `wordcount2.fss:23`, `BirdCount1m.fss:324`, `1n:297`, `1o:285`, `1p:289`, `1q:174`, `1r:167`, `1s:161`, `1t:161`, `1u:156`, `1v:138`, `1w:117`, `1y:77`, `1z:77`, `2a:77`, `2b:79`, `2c:91`, `2d:90`. A grep of the tree for a call of `member` with two arguments finds only `ProjectFortress/BirdyLib/` (section 8).

**Step 3, judge-gate.3 (`3c070f402f`).** Walk's check of a generic object's own dotted methods over every instance, `Constructor.checkGenericObjectDottedMethods`, made each method from its declaration, so a method that leaves out a parameter type was read at the `Any` that walk binds it to, where `traits.tex:695-706` gives it the type of the abstract declaration that it implements. A program showed it (section 2): `Holder[\T extends Writable\]`'s `tag(x): ZZ32`, implementing `Tagged`'s `tag(x: Readable): ZZ32`, beside its own `tag(y: T): String`,
~~~~

## [S61] explorations/compile-ladder/rung-walk-map-member-two-lengths/SKEPTIC.md, "2. My programs, the old code beside the new"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-map-member-two-lengths/SKEPTIC.md#2. My programs, the old code beside the new'`

explorations/compile-ladder/rung-walk-map-member-two-lengths/SKEPTIC.md:18-42, 3972 bytes, cut at 2500.

~~~~
## 2. My programs, the old code beside the new

Under walk and `fortress typecheck` (compiled and run where a line says so), the old code by `old-fortress.sh` on the base build. No mutable state is in the diff; `RunDiamond` ran at one and at four threads.

| program | base | worker's head | after my fix |
|---|---|---|---|
| `Diamond`: `O extends { C, B }`, `C` below `B`, `B.m(ZZ32, ZZ32)`, `C.m(Any)`, `C.m(ZZ32, ZZ32)` | both paths accept; walk `C.m(ZZ32, ZZ32)`, `C.m(Any)` | walk the same; **checker 'Invalid overloading of m in object O'** | both accept |
| `DiamondNone` (`m()` for the pair), `DiamondTwo` (`A.m(Any)`, `B`'s pair, `C` below both with the pair) | accept | walk accepts; **checker refuses** | accept |
| `VarargsAny`: `A.m(Any)`, `B.m(ZZ32, ZZ32)`, `C extends { A, B }` with `m(xs: ZZ32...)` | accept; walk `C.m(ZZ32...)`, `A.m(Any)` | walk 'fails the Meet Rule'; **checker refuses** | checker accepts; walk refuses (R-1514) |
| `RunDiamond`, compiled and run | `C.m(ZZ32, ZZ32)`, `C.m(Any)`, `C.k()`, `C.k(Any)`, `D.m(ZZ32, ZZ32)`, `A.m(Any)` | does not compile | as on the base, and as walk |
| `OwnAnyInheritedTwo`: `O.m(Any)` over `B.m(ZZ32, ZZ32)` | walk runs `O.m(Any)` for a pair; the checker calls `O.m(1, 2)` ambiguous | both refuse by the Meet Rule, as they should | the same |
| `OwnAnyInheritedNone`: `O.m(Any)` over `B.m()` | walk runs `B.m()` or `O.m(Any)` for `O.m()`, from run to run; the checker calls it ambiguous | walk the same (R-1647); the checker refuses | the same |
| `CoverComprises`: `T.m(Sh, Sh)`, `O.m(Any)`, `O.m(C1, Sh)`, `O.m(C2, Sh)`, `Sh comprises { C1, C2 }` | both accept | both refuse | the same |
| `CoverComprisesOne`, the same at one parameter | both refuse | both refuse | the same |
| `GenericTwoBesideAny`, `GenericOneBesideAny`, `GenericTraitAny`, `OverridePair`, `LeftOutImplements`, `OmittedReturn` | accept | accept, the same values | accept |
| `GenericTwoBesideAnyBad` (`m[\T\](a: T, b: T): T` beside `m(x: Any): String`), `BadGenericTrait` | the checker accepts | the checker refuses, 'the return type of [\T\](O, (T, T))->T ... should be a subtype' | the same |
| `StandInGeneric`: `tag(x)` implementing `Tagged[\Readable\]`'s and `Tagged[\R\]`'s `tag(x: R)` | walk refuses `H1` | `1`, `written`, `2`, `written` | the same |
| `StandInBad`: the implemented type is `String` beside `tag(y: T)`, `T` unbounded | refused at `Any->ZZ32` | refused at `String->ZZ32`, as it should be | the same |
| `TraitLevel`, `ObjExpr` (a trait
~~~~

## [S62] explorations/compile-ladder/rung-walk-load-check-overloads/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-load-check-overloads/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-load-check-overloads/REPORT.md:9-28, 6020 bytes, cut at 2500.

~~~~
## 1. What changed and why

Walk loaded four overload sets that the specification refuses and refused one that it accepts. Each was a reading that walk's load check did not make:

1. **K4, R-444.** An object's dotted methods were compared without their receivers: one `OverloadedMethod` per name of the object's provided methods (`Constructor.java:396` at the base) held plain `Overload`s, so `O.m(x: Any)` beside the inherited `T.m(x: ZZ32)` read as `(Any)` beside `(ZZ32)`, the Subtype Rule. Now `Constructor.java:399-403` builds the set of `Overload.MethodOverload`s, whose parameter types begin with the receiver, the type that declares the method, as the dotted rules read `(P0, P)`. The parameter-by-parameter check (`OverloadComparisonResult.compare`) reads the receiver as one more position; a pair that it does not accept goes to `validOnDeclaredDomains`, which reads two `MethodOverload`s by `methodPairValid` (`OverloadedFunction.java:918-922`). `methodPairValid` (`:1347-1383`) now reads two dotted methods without static parameters as it read two generic ones: inside where the receiver and the parameter types are below the other's (`methodHolding`, `:1389`); neither inside, valid where methods of the object whose receivers lie below both cover the overlap (`methodOverlapCovered`, `:1403`, through `overlapCoveredBy`), else 'fails the Meet Rule'. The generic readers read a method's parameter types without the receiver (`genericMeetCovered`, `:1795-1797`; `methodMeetCovered`). A functional method in the set stays a plain `Overload`, and two generic methods' symbolic instances, functional ones among them, are read by `methodPairValid` as before (`:919`).
2. **R-1525.** The same receiver read makes a subtrait's `m(xs: ZZ32...)` more specific than an inherited `m(x: ZZ32, y: ZZ32)` at their common expansion: `(U, ZZ32, ZZ32)` below `(T, ZZ32, ZZ32)`. The pair loads.
3. **V7, R-1518.** Two varargs declarations were compared at one count only, `l1`, where the one with more parameters takes one varargs argument. `completeOverloadingCheck` (`:383-393`) now compares them first at `l1 - 1`, the fewest arguments that both reach, where that one takes none, then as before; `l1 + k` for larger `k` reads the same pairs of types. At no arguments, `f(x: ZZ32...)` and `f(y: String...)` are both `f()`: 'fails because their parameter lists have the same types at their expansions to 0 arguments' (`atExpansion`, `:655`, after each of the team's messages at that count).
4. **A9, R-15
~~~~

## [S63] explorations/compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md, "Fixes, corrections and rows"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md#Fixes, corrections and rows'`

explorations/compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md:45-57, 3079 bytes, cut at 2500.

~~~~
## Fixes, corrections and rows

- **Fix, 28c0b1834d** (defect, settled). A trait's functional varargs pair was refused 'at their expansions to 0 arguments': `atExpansion` counted a method's functional form without `self`, which a call passes, and wrote '1 arguments' at one. Settled by `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters": the expansion is "a declaration for each number of arguments that can be passed to it", and `m(O)` passes one. Test `tests/VarargsExpansionsMeetFunctionalMethodRefused`, run on the worker's head with its line echoed first:

        Expected failure: on the worker's head (e21c252f43, its build of ed663e994f's code) walk refuses the pair with 'fails because their parameter lists have the same types at their expansions to 0 arguments', counting no self, so the key's '1 argument' is not met and the harness reports VarargsExpansionsMeetFunctionalMethodRefused red, the refusal's words not matching; FAILURES!!! with 1 failure of 1
        $ explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/.../hF tests/VarargsExpansionsMeetFunctionalMethodRefused.fss tests/VarargsExpansionsMeetFunctionalMethodRefused.test
        1) .../VarargsExpansionsMeetFunctionalMethodRefused(...)junit.framework.AssertionFailedError: Refused at load, but did not satisfy load_exception_matches; expected
        FAILURES!!!
        Tests run: 1,  Failures: 1,  Errors: 0

  After the edit and `ant compileAll` ('BUILD SUCCESSFUL'), the same harness over it and the rung's eight tests: 'OK (9 tests)'. Then `ant testSystem` on 28c0b1834d: shards of 264, 262, 264 and 265 tests, 'Failures: 0' each, 'BUILD SUCCESSFUL', 1055 tests (1054 and mine).
- **Corrections, 8fbf89c4c9.** record.md finding 4 and the landing's sentence 3: a field's getter is read as a dotted method (the record said it is not). Finding 2: the count names a functional method's `self`. R-1550: a probe as its reproducer, the order that decides it (a run that analyses the component against one from walk's cache), and the converse. F-435's rewrite: a trait is compared only through an object (R-1552). R-1516's rewrite: the field case. REPORT.md: the deviation line's field getters, and `OverloadedFunction.java`'s line numbers past my fix (+6).
- **Rows, from my probes** (committed in `explorations/compile-ladder/rung-walk-load-check-overloads/probes/`, drafts in record.md, each linted, the number cell the only rule it fails): R-1551, walk loa
~~~~

## [S64] explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md:25-37, 5718 bytes, cut at 2500.

~~~~
## 1. What changed and why

**R-780 (fb556b23c).** An object holds a trait's two generic functional methods `which[\T extends Shape\](self, x: T)` and `which[\U extends Round\](self, x: U)` as two symbolic instances in one overloaded method (`Constructor.java:388`). The load check reads such a pair in `methodPairValid`, which asks walk's inference whether an instance of one holds the other's declared domain (`methodInstanceHolding`). A method's declared domain, and the arguments that a call of it passes, hold no `self` (`MethodClosure.adjustParameterList`); the generic method's parameters, as the inference reads them, held it (`GenericMethod.getParams`). The inference matched the untyped `self` against the first type and threw: a run with a debug print in `methodInstanceHolding` showed `ts=[T@...:15:1-37] ex=...GenericTraitFunctionalMethodsNestedWalk.fss:11:7-10` for both. By reading, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java:1053-1056` raises 'Parameter needs type for generic resolution' there. So the pair was not read, and the parameter check refused it. `GenericMethod.getParams` (`GenericMethod.java:213-222`) now leaves out a functional method's `self`, as its instances' parameters do. The same inference serves a call: `FunctionalMethod.getApplicableClosure` asks the object's overloaded method, which infers each symbolic instance from the call's arguments, `self` removed (`OverloadedFunction.bestMatchInternal`, `genericOf`). So the fix makes the load check read the pair and the call choose among the two. It also fixes R-1123, whose call failed there (section 6).

**R-1139 (8fa7cfed3).** `object Both extends { Ta, Tb }` inherits `tb[\U extends Number\](y: U)` from `Ta` and `tb[\U extends ZZ32\](y: U)` from `Tb`. `methodPairValid` compared the two without their receivers, found `Tb`'s inside `Ta`'s, and read the pair as valid by the Return Type Rule. The Meet Rule for Dotted Methods reads a dotted method with the trait that provides it (`Specification/advanced/overloading.tex:417-430`): neither `(Ta, U extends Number)` nor `(Tb, U extends ZZ32)` is below the other. `methodPairValid` (`OverloadedFunction.java:1132-1157`) now reads each symbolic instance with its receiver, the type that declares it (`MethodClosure.getDefiner`): one declared domain lies inside the other only where its receiver is below the other's. A pair neither inside the other is refused in the name of the Meet Rule. Walk's message: 'Overloading of tb[
~~~~

## [S65] SKEPTIC.md, "Defects my programs measured"

`facts-extract.sh 'doc:SKEPTIC.md#Defects my programs measured'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 333 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Defects my programs measured                NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Defects my programs measured -> no such file: SKEPTIC.md

facts-extrac

## [S66] explorations/compile-ladder/rung-walk-load-check-second/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-load-check-second/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-load-check-second/REPORT.md:11-23, 6163 bytes, cut at 2500.

~~~~
## 1. What changed and why

Walk's load check now reads the four overload sets as the specification reads them, and two decisions that it and walk's choice each made in their own terms are made in one place each.

- **R-1545, a generic object's dotted methods over its type parameter.** At the load of an object with static parameters, `BuildEnvironments.forObjectDecl3` (`BuildEnvironments.java:674-679`) calls `checkGenericDottedMethods` (`:1005`), which makes the type that stands for every instance (`symbolicInstance`) and calls `Constructor.checkGenericObjectDottedMethods` (`Constructor.java:812`): the object's own dotted methods of one name, without static parameters of their own, are read pair by pair by `OverloadedFunction.refuseOverInstances` (`OverloadedFunction.java:1454`). A pair that mentions a static parameter and that excludes at no position at every instance (`excludesAtSomePosition`, `:1485`: two types without static parameters that exclude, or a static parameter whose bound excludes the other type) is read by the rules for dotted methods with its receiver, `methodPairValid` at one length and `acrossLengths` (`:1401`) at two, and refused with `ruleFailure`'s words, 'fails the Meet Rule' or 'fails the Return Type Rule'. `acrossLengths` reads a call as the choice does (`atCall`): one parameter takes the arguments as one tuple, so `m(x: T)` beside `m(a: T, b: T)` meet where `T` may hold a pair (`mayHoldTuples`, `:1429`: `Any`, or a static parameter bounded by `Any` alone). Where walk cannot build the stand-in's members, as the team's check refusing them at the symbolic arguments (the library's `PureList.D1`, `Library/PureList.fss:470-473`), nothing is checked: each instance made is checked, as before. The overlap search reads one type at a position as itself, a static parameter too, and an overlap empty at any position as empty whether or not the search settles at the others (`overlapPieces`, `:2681`; `overlapCoveredBy`, `:2443`), so that `addLeft1(e: E, l0: D4[\E\])` beside `addLeft1(e: E, l0: D03[\E\])` in the library's `Deep[\E\]` (`Library/PureList.fss:856-858`) loads.
- **R-1549, a cover by a generic bounded by both.** `overlapCoveredBy` takes as a cover of two declarations without static parameters an own generic, without a where clause, whose declared domain it reads exactly (`boundedDomain`, `:2525`: a type parameter at one position as the intersection of its bounds), which covers a part where some type of the part is below each bound and 
~~~~

## [S67] SKEPTIC.md, "The fixes"

`facts-extract.sh 'doc:SKEPTIC.md#The fixes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 314 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The fixes                                   NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The fixes -> no such file: SKEPTIC.md

facts-extract: end of part 1 of

## [S68] explorations/compile-ladder/climb-batch-42c/REPAIR-gate.md, "For FACTS"

`facts-extract.sh 'doc:explorations/compile-ladder/climb-batch-42c/REPAIR-gate.md#For FACTS'`

explorations/compile-ladder/climb-batch-42c/REPAIR-gate.md:55-57, 857 bytes.

~~~~
## For FACTS

- F-576's sentence on the trait ("At a trait without static parameters, each name that it declares a dotted method of and inherits one of is checked as an object's is (`Constructor.checkTraitDottedMethods`, from `BuildEnvironments.forTraitDecl3`)") holds, and gains a limit: the trait's own methods are first typed from the abstract declarations that they implement (`typedFromImplemented`, `Constructor.java:774-779`), as an object's are (`:268-275`), so a method that leaves out a parameter type that it takes from one is not compared at `Any`. Evidence: `SpecData/examples/basic/Trait.Method.e.fss` loads (step 4), and `testSpecData` at the gate. The stand-in check of a generic object's own methods (`checkGenericObjectDottedMethods`, `:825-849`) does not type them so, read in the code only, no run (judge-gate.3, on PLAN.md's walk line).
~~~~

## [S69] explorations/compile-ladder/rung-library-apis-front-end/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-apis-front-end/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-library-apis-front-end/REPORT.md:21-29, 3470 bytes, cut at 2500.

~~~~
## 1. What changed and why

1. **R-1159.** `Library/PureList.fsi:69-70`, trait `List`: `abstract opr [n:ZZ32]: E` and `opr [n:Range[\ZZ32\]]: List[\E\]`, the component's headers (`Library/PureList.fss:67-68`); the first is `abstract` because the component gives it no body (the library's api rule; `Library/List.fsi:98`). A pure list's range subscript, strided or not, now checks as a `List[\E\]` under the one library. Its open-range subscript `l[#]` does not (section 7, R-1159's new line).
2. **R-1167.** `Library/FortressLibrary.fsi:1028`, trait `Condition`: `getDefault(e:E): E`, the component's header (`Library/FortressLibrary.fss:1741`), without `abstract`, since the component gives it a body.
3. **R-1168.** `Library/QuickCheck.fsi:112` and `Library/QuickCheck.fss:134`, trait `GenGenerator[\E,T extends Generator[\E\]\]`: `generate(c:TestContext): T`, the type of the inherited `Gen[\T\]`'s `abstract generate(c:TestContext): T` (`QuickCheck.fsi:91`); the body already answers `fromGenerator ...`, a `T`. The five Return Type Rule errors at `QuickCheck.fsi:112` go; a program that imports QuickCheck still stops at Random's api's ten errors, R-1233's.
4. **R-1255.** `SyntaxChecker.forFnDeclOnly` (`ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:258`, `:301-303`): `isCoercion` is computed first, and in a trait or object a coercion's modifiers are checked against `Modifiers.MethodMod.combine(Modifiers.Widens)`; every other method's against `MethodMod` as before. The compile then stops at the code generator (section 7, R-1255's new line).
5. **R-1254.** `WhereConstraint` (`ProjectFortress/src/com/sun/fortress/parser/MayNewlineHeader.rats:162-165`): the alternative `a1:Type w widens w or w coerces w a2:Type` moved before `a1:Type w widens w a2:Type`, and the grammar comment above it (`:140-150`) in the same order. `ant compileAll` remade `parser/Fortress.java` and `parser/templateparser/TemplateParser.java` (93 lines changed each), committed with it. The template parser's `MayNewlineHeader.rats` `modify`s the parser's module, so it holds no copy of the rule.
6. **R-1160.** `FileTests.InterpreterTest.thrownAtLoad` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:882-885`): also counts a `FortressException` that holds static errors. The parse throws its errors, the syntax check's among them, as one `ProgramError(result.errors())` (`ProjectFortress/src/com/sun/fortress/repository/GraphRepository.java:832`), the only use of that 
~~~~

## [S70] explorations/compile-ladder/rung-library-apis-front-end/SKEPTIC.md, "5. Findings and fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-apis-front-end/SKEPTIC.md#5. Findings and fixes'`

explorations/compile-ladder/rung-library-apis-front-end/SKEPTIC.md:61-95, 6217 bytes, cut at 2500.

~~~~
## 5. Findings and fixes

1. **Defect of the change: the constraint `T widens or coerces U` became valid in a coercion without `widens`.** `0ab3e17da` made the alternative reachable, and on its head both paths accepted `SkWhereNoWidens` (table above), where the specification says "The third may be used only in a coercion with the 'widens' reserved word" (`Specification/basic/conversions-coercions.tex:278-279`). Before the rung both refused it, for the wrong reason. The team's front end refuses the constraint outside a coercion (`NodeUtil.checkWhereClauses`, `ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java:1604-1617`) and has no check for a coercion without `widens`. Fix `a6d3751f6`: `SyntaxChecker.forFnDeclOnly` (`ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:334-339`), beside its other coercion check, logs 'This where clause constraint is allowed only for a coercion declaration with the reserved word widens.' Ways: there (taken; the rung's file and function, where the team checks a coercion's body); the grammar's `Coercion` action with `NodeUtil.checkCoercionClauses` (`Method.rats:103`), the team's other place, a file no rung of the batch names and a regenerated parser. Settled by that sentence of the specification. Test `parser_tests/XXXWhereWidensOrCoercesWithoutWidens` (a refusal, so `XXX`-named, as `parser_tests/XXXMultipleModifiers.fss`):

       Expected failure: junit.sh reports FAILURES!!! for XXXWhereWidensOrCoercesWithoutWidens: its compile succeeds, so the syntax check's refusal 'This where clause constraint is allowed only for a coercion declaration with the reserved word widens.' is missing
       ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skwcbase ProjectFortress/parser_tests XXXWhereWidensOrCoercesWithoutWidens.test     # on d30f71b9e, 05:41:31
        Saw failure, but did not satisfy compile_err_contains; expected
       1) ...XXXWhereWidensOrCoercesWithoutWidens(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
       FAILURES!!!
       ... junit.sh skwcfix ... XXXWhereWidensOrCoercesWithoutWidens.test WhereWidensOrCoerces.test WideningCoercionModifier.test     # after the build, 05:42:58
       ProjectFortress/parser_tests/XXXWhereWidensOrCoercesWithoutWidens.fss:6:27-49:
           This where clause constraint is allowed only for a coercion declaration with the reserved word widens.
        Saw expected failure
       OK (3 tests)

   Walk r
~~~~

## [S71] explorations/compile-ladder/rung-names-one-body-accessors/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-names-one-body-accessors/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-names-one-body-accessors/REPORT.md:9-15, 2462 bytes.

~~~~
## 1. What changed and why

Three commits on the base `e95e207f4e`, in the section's order; the tests came first (section 2) and each rides with its fix.

1. `66eb8c807e`, **one predicate for which fields declare a getter or a setter** (step 2). `NodeUtil.declaresGetter(Binding)` and `NodeUtil.declaresSetter(Binding)` (`nodes_util/NodeUtil.java:702-719`): a field declares a getter unless it is hidden, and a setter where it is settable or mutable (its `var` or `settable` modifier, or an `LValue` declared by `:=`), and a varargs parameter declares neither. Readers before: the desugarer's `makeGetterSetters` (both forms) through its own `hidden`, `settable` and `mutable` (`DesugaringVisitor.java:81-93` at the base) and its own `isVarargsParam` guard; the index's three readings (`IndexBuilder.scala:360-363`, `:398-401`, `:416-419` at the base). Readers after: the same places, each calling the predicate (`DesugaringVisitor.java:286-291`, `:299-306`, `:323-330`; `IndexBuilder.scala:359-362`, `:396-399`, `:413-416`); the desugarer's three helpers are deleted, having no other caller (a grep of `ProjectFortress/src`). 35 lines added, 35 removed.
2. `e930d6e011`, **R-1589** (step 3). `checkAccessorsBesideInherited` (`ExprDisambiguator.scala:1033-1082`) counted every field as a getter (its `field` made a getter member for each); it now makes a field's getter and setter members by the predicate (`:1040-1050`). A hidden field without a setter is then no accessor, and an object whose hidden field `x` stands beside an inherited method `x(s: String)` loads on both paths.
3. `2cee421129`, **R-1516** (step 4). `checkDottedBesideFunctional` (`ExprDisambiguator.scala:1094-1125`) refused a name only where `bodies(n).size > 1`, the members from two bodies or more; the test is gone and `bodies` with it (no other caller), so a pair declared in one body, and a field with an accessor beside a functional method of its name, are refused by the letter. The clause that leaves a type unrefused where it declares none of the members and one supertrait alone provides them (`oneSupertrait`, `:1118-1120`) stays, so a type below a refused trait is not refused again. Its own fields are read by the predicate (`:1103-1108`), whose only difference from the base's own reading is a varargs parameter, which the base counted. The unused import `JOption` went with the last reader. The team's `compiler_tests/XXX9c.test` pins the two new errors and 'has 38 errors.'.
~~~~

## [S72] explorations/compile-ladder/rung-names-one-body-accessors/SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-names-one-body-accessors/SKEPTIC.md#Findings and fixes'`

explorations/compile-ladder/rung-names-one-body-accessors/SKEPTIC.md:9-60, 5198 bytes, cut at 2500.

~~~~
## Findings and fixes

1. **Defect of the change, fixed in `ea3f608116`, settled: the index wrote a field's implicit getter and setter over an explicit one of its name.** The desugarer makes none beside an explicit one (`hasExplicitGetter`, `hasExplicitSetter`); the index did not ask (`IndexBuilder.scala:359-362`, `:395-398`, `:412-416` at the worker's head). On the base that hid nothing for a `:=` field, which had no setter there. With the predicate it does:

       object O
         x: ZZ32 := 0
         setter x(v: String): () = do x := 7 end
       end

       $ old typecheck SkSetterMismatch.fss (one)
       SkSetterMismatch.fss:5:3-10:
           The parameter type of a setter must be the same as
           the return type of a getter with the same name, if any.
       $ new compile, then run, at 72bce0ac0a (one)
       rc=0
       ran

   The same three readings hid an explicit accessor beside a `var`, a `settable`, a parameter's or a trait's field, and an explicit getter beside any field, on the base too: `O.x` for `x: ZZ32 = 5` beside `getter x(): Any` was typed `ZZ32` and died, `NoSuchMethodError: 'FZZ32 SkExplicitGetterNoTrait$O.x()'`, where walk runs it. The fix is `putIfAbsent` for `put` at the six lines; the explicit accessors are added first, as the team's comment says ("FnDecls should be handled before VarDecls").
   Settled by `Specification/basic/traits.tex:751-754` and `:768-772`: a field has an implicit getter "unless there is an explicit getter declared in the enclosing trait", and so for a setter.
   Ways not taken: the setter of a `:=` field alone, which leaves the same line wrong for `var` and `settable`; the setters without the getters, which leaves the sibling line of the same reading; the question moved into the predicate, which reads one field and not its type's declarations.

   Tests, each with its `Expected failure:` line echoed first, failing on the worker's head:

       $ ONE_JVM=1 .../merged-tests/junit.sh workerhead ProjectFortress/compiler_tests XXXSetterTypeNotGetterType.test ExplicitGetterOfField.test
       File SetterTypeNotGetterType.fss has 1 error.
        Saw failure, but did not satisfy typecheck_err_matches; expected
       $ ONE_JVM=1 .../merged-tests/junit.sh workerhead3 ProjectFortress/compiler_tests ExplicitGetterOfField.test
       the return type of Q->Any @ .../ExplicitGetterOfField.fss:19:3-21 should be a subtype of the
           return type of T->ZZ32 @ .../ExplicitGetterOfField.fss:15:3-9
       Tes
~~~~

## [S73] explorations/compile-ladder/rung-checker-overriding-export/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overriding-export/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-overriding-export/REPORT.md:11-19, 2642 bytes, cut at 2500.

~~~~
## What changed and why

Commits on `wip/rung-checker-overriding-export`, in order:

1. `e7f8a7c74`, R-1094 (first launch). `checkOverridingReturnType` read a dotted method's receiver from the index's self type, the meet `T & X` of a self-typed or comprising trait, so at equal parameter types it refused an object's narrower return type. It now reads each receiver as the type that declares it, as `getterArrow` reads a getter's: `declaredReceiverArrow`, `OverloadingChecker.scala:241-250`, called at `:871`. The exclusion test keeps the meet (P-157). Appendix I's two sentences that stated the departure are out.
2. `23ee127db`, R-1107. `STypesUtil.providedAndOverridden` (`STypesUtil.scala:1701-1781`) compared an `override` with a declaration that the type inherits through a conditional `extends` entry without the entry's `where` clause, so `override f(x: ZZ32)` in `trait G[\T\] extends A[\T\] where { T extends ZZ32 }` overrode nothing of `A`'s `f(x: T)`. It now reads what an entry brings under the entry's conditions on the type's static parameters (`heldFor`, `:1743-1751`, from `TypeAnalyzer.conditionalParents`), and keeps a declaration out only where an own declaration excludes it under each entry that brings it (`:1762-1772`). Appendix I's clause that stated the refusal is out.
3. `38fa5fb24`, R-1108 and R-570, one mechanism. The per-provider loop visited only `compilation_unit.typeConses`. It now also visits each object expression of a component (`OverloadingChecker.scala:484-499`), found with the static parameters of the declarations that enclose it (`objectExpressions`, `:548-567`, as `TypeHierarchyChecker`'s finders read them), its methods gathered from its index (`IndexBuilder.buildObjectExprIndex`) as `allMethods` gathers a named type's (the new overload `STypesUtil.allMethodsOfObjectExpr(oi, analyzer)`, `STypesUtil.scala:1947-1958`). The loop's checks moved, unchanged, into one method, `checkProvider` (`OverloadingChecker.scala:527-543`), which both visits call. `providedAndOverridden` takes the index of a type that the trait table does not know (`self`, `indexOf`, `STypesUtil.scala:1713-1714`). The receiver of an object expression's own declaration is the object expression's type, its methods' self type (`receiverOf`, `OverloadingChecker.scala:254-263`): without it the Return Type check, which now reads declaring types, crashed on the first object expression that redeclares an inherited getter or dotted method, 'Not in the trait table: <object express
~~~~

## [S74] explorations/compile-ladder/rung-checker-overriding-export/SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overriding-export/SKEPTIC.md#Findings and fixes'`

explorations/compile-ladder/rung-checker-overriding-export/SKEPTIC.md:144-171, 3647 bytes, cut at 2500.

~~~~
### Findings and fixes

1. **Defect, fixed: an object expression's setter was not checked against its getter.** The per-provider loop checks, for a named trait or object, that a setter's parameter type is its getter's return type (the team's `compiler_tests/XXX6h.test` pins the message). The rung's visit of an object expression ran only `checkProvider`, so `SkOeSetter` passed `fortress typecheck` on the rung's code (rc 0) where `SkObjSetter` is refused. Settled by the rung's section, step 3, "visit each object expression of the unit as a provider too" (`explorations/coordinator/CLIMB-BATCH-38.md:833`), and fork O1, "each object expression is checked as a provider, as a named object is" (`:689`). Ways: the loop's setter check moved, unchanged, into `checkSetters`, which both visits call (taken); a copy of it in the object-expression visit (not taken: two copies of one check); the check inside `checkProvider`, which takes no index for a named type (not taken: a parameter more for the one check). The test, `compiler_tests/ObjectExpressionSetterGetterType.fss` with `XXXObjectExpressionSetterGetterType.test` (typecheck, `typecheck_err_contains=The parameter type of a setter must be`), seen failing on the worker's head before my edit, the call echoing 'Expected failure: XXXObjectExpressionSetterGetterType red on the worker's head cf5f6d4db, 'Saw wrong failure. typecheck'...':

       ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh head ProjectFortress/compiler_tests XXXObjectExpressionSetterGetterType.test
        Saw failure, but did not satisfy typecheck_err_contains; expected
       1) ProjectFortress/compiler_tests/ObjectExpressionSetterGetterType(...)AssertionFailedError: Saw wrong failure. typecheck
       Tests run: 1,  Failures: 1,  Errors: 0

   and passing after the build (`ant compileAll`, 'BUILD SUCCESSFUL', then the library order), with the rung's tests and the team's `XXX6h`:

       ONE_JVM=1 .../junit.sh fix ProjectFortress/compiler_tests XXXObjectExpressionSetterGetterType.test ... XXX6h.test
       . typecheck ProjectFortress/compiler_tests/ObjectExpressionSetterGetterType ...ObjectExpressionSetterGetterType.fss:10:3-22:
           The parameter type of a setter must be the same as
        Saw expected failure
       OK (14 tests)

   Commit `168a1c58e`. The whole suite the fix reaches, `ant testQuick`, once, after my last change of code (the code of `168a1c58e`, which the head keeps; 19:55-20:15), with my test and the
~~~~

## [S75] explorations/compile-ladder/rung-compiled-generic-call-reaches-plain/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-generic-call-reaches-plain/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-generic-call-reaches-plain/REPORT.md:11-31, 5576 bytes, cut at 2500.

~~~~
## 1. What changed and why

The goal: a compiled call whose chosen declaration takes inferred static arguments runs the most specific declaration of its name that applies to the arguments' run-time types, whichever component declares it, the caller's own and a third component's included, as walk runs it and as the specification's resolution asks (`Specification/basic/overloading.tex:298-315`; P-181, P-46). On the base the checker kept such a call's applicable set, the generic alone (`STypesUtil.scala:1486` at the base, `!bestSargs.isEmpty` in the guard), so the call named the generic's owner's template and reached no other owner's declaration (the probe's section 3).

Three commits of code and tests, in the section's order:

1. **The tests first** (`b1e2cd7e85`, with step 2): `ProjectFortress/tests/CrossComponentDispatchWalk.fss`, the family of form W7 and the home that step 7 compiles under the one library (`explorations/compile-ladder/gate/suite-compiled.tsv:67`, line 66 at the base), gains R-1492's case and the probe's other shapes, their declarations in the family's own `test_library/CrossDispWalkA` and `CrossDispWalkB` (no new pair was needed: the names `ident`, `echo`, `pick`, `two` and `CIRCLEDAST` were free there):
   - `ident(vs)` at `vs: Object = Sq(1)`: the home's own `ident(x: Sq)` below `CrossDispWalkA`'s `ident[\X extends Object\]` (R-1492's case); `ident(vc)` at a `Ci`, the generic;
   - `echo`, three owners at two instances: `CrossDispWalkA`'s generic and `echo(x: ZZ32)`, `CrossDispWalkB`'s `echo(x: Tk)`, the home's `echo(x: Sq)`, called at `Object` and at the home's trait `Shape` (`C6Three`);
   - `pick(vn)`: the home's own generic `pick[\X extends Object\]` above `CrossDispWalkA`'s `pick(x: ZZ32)` (`C6Own`); `pick(vr)` at a string, the generic;
   - `"" pick(vn)`: the same call as a loose juxtaposition's operand, which holds the second check (`C6Ctx`);
   - `two(vn, vn)`: two parameters, `CrossDispWalkA`'s generic above the home's `two(x: ZZ32, y: ZZ32)`; `two(vn, vr)`, the generic;
   - `vn CIRCLEDAST vn`: an operator that no library declares, the same shape; `vn CIRCLEDAST vr`, the generic.
   One assert of all twelve results, against walk's answer. R-1306's `compiler_tests/XXXCrossComponentDispatchGenericReach` is promoted by `git mv` to `CrossComponentDispatchGenericReach`, its `.test` a link, run and `PASS` key, its `Link` test's `tests=` line renamed.
2. **Way A** (`b1e2cd7e85`), from the probe's patch: the static-arguments clause l
~~~~

## [S76] explorations/compile-ladder/rung-compiled-generic-call-reaches-plain/SKEPTIC.md, "The fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-generic-call-reaches-plain/SKEPTIC.md#The fixes'`

explorations/compile-ladder/rung-compiled-generic-call-reaches-plain/SKEPTIC.md:33-50, 6155 bytes, cut at 2500.

~~~~
## The fixes

The failing runs of each before its edit, on the worker's head's build, each 'Expected failure:' line echoed in the command that ran it: step 7's runner on the home with its new cases, 11:47 UTC, 'LISTED 2 PASS 0 FAIL 2', 'FAIL one tests/CrossComponentDispatchWalk.fss run exit 1: Exception in thread "main" java.lang.NoClassDefFoundError: X' and the same under the prelude; the program does not load, so its other shapes failed in the programs of the table above, one each. `junit.sh dot1 ... CrossComponentDispatchDottedApi.test`, 12:24 UTC: 'FAIL:  generic below Aa =/= plain at Ob; nm(b: Bb = Ob)', 'Tests run: 2,  Failures: 1'. The passing runs on the fixes: the runner, 12:53 UTC, 'LISTED 2 PASS 2 FAIL 0' (one and prelude); `junit.sh dot2 ... CrossComponentDispatchDottedApi.test CrossComponentDispatchGenericReachLink.test CrossComponentDispatchGenericReach.test CrossComponentDispatchGeneric.test`, 'OK (8 tests)'; walk on the home, `harness-one.sh`, 'OK (1 test)'.

**Fix 1, `bde65945e8`: four shapes at which a caller's template died, or the program did not load, where the base ran the generic.** Settled by the section's mission ("What runs is the more specific plain declaration, as walk runs it") and by R-538's reading that it keeps, "the selected generic runs at the instance inferred for the call"; the fourth by P-182 (POSITIONS.md:87, "names the api's wider declaration"). Test: the home's `sized`, `lone`, `duo` and `covered`.
- *A size parameter.* `OverloadSet.atTemplateParams` read a member's static parameters as the template's only where every one is a type (`OverloadSet.java:1527-1538` at the worker's head), so the generic arm inferred them from the value and took its instances from a table that the api's place names and the component does not hold. The principal member of a caller's set is the declaration that the checker chose, so it runs at the template's own static arguments, whatever their kinds (`callersPrincipal`). A component's own set keeps its arms, so no class of the corpus moves.
- *One tuple parameter.* `CodeGen.rewrittenTemplateSet` (`:5579-5594`) looked for the set at the number of the domain's elements; the reference now looks there, then at one parameter.
- *A number of parameters that no other member has.* `for_RewriteFnOverloadDecl` wrote a forwarder for a generic member at its own type parameter, a class `X` that the component's load looks for. A generic member gets no forwarder, and the call names the member's own templa
~~~~

## [S77] explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md:24-40, 7990 bytes, cut at 2500.

~~~~
## 1. What changed and why

**Step 1, the strike (P-182).** `Library/FortressLibrary.fsi` loses `print`, `println` and `errorPrintln` at `Number` and at `Boolean`, six lines (base `:2737-2742`); nothing else of the library changes. A compiled print of a number or a boolean now names `println(Any)`, which the component implements (`Library/FortressLibrary.fss:4816`). `one_library_tests/XXXOneLibraryRunHalf.test` is promoted to `OneLibraryRunHalf.test`, its key `run_out_contains=1/2`, what walk prints for `println(q)` at `q: QQ = 1/2`; `XXXOneLibraryRunVarargs.test`, run once after the strike, passed ('Did not see expected failure', printing 4, 2, 2 and 0, as walk does) and is promoted to `OneLibraryRunVarargs.test`, its key `run_out_contains=REACHED\n4\n2\n2\n0`.

**Step 2, R-1098: a call of an api declaration that the cover drops.** The cover moves out of `uncoveredDeclarations` into helpers of the object `ExportChecker` (`ExportChecker.scala:613-672`): `coveredBy` (`:625`), `uncoveredIn` (`:642`) and the public `uncoveredAbove(ta, fns, d)` (`:656`), which answers, where the cover drops the declared function `d` of an api's functions of one name, the uncovered declared function that covers `d`, the most specific and first by place among several, else null. The export check reads `uncoveredIn` through `uncoveredDeclarations`; the code generator reads `uncoveredAbove`, so the two cannot drift. In the code generator (`CodeGen.java:1861-1949`): `callStaticSingleOrOverloaded` asks `coveredApiCallTarget(x)` (`:1894`), which, for a call without static arguments that names one api declaration, asks `apiDeclarationAbove(api, d)` (`:1920`, memoised per declaration); where it answers `w`, the call is `INVOKESTATIC` at `w`'s descriptor (`NamingCzar.jvmSignatureFor(w, api)`) and its result is cast to the call's range where the two return descriptors differ, as `forwardToPrincipal` casts. The checker's choice and the call's type stay `d`'s. The arms of a caller's overload method name through the same helper: `OverloadSet.CallTargets` (`OverloadSet.java:2800`), set on the caller's `AmongApis` by `for_RewriteFnOverloadDecl` (`CodeGen.java:9021`) and shared by its subsets (`OverloadSet.java:2900`); `AmongApis.invokeParticularMethod` (`:2820-2860`) calls `w`'s method at `w`'s descriptor and casts back to the arm's return type (`NamingCzar.jvmBoxedTypeName`). No forwarder method is built. Not reached (`plainForCover`, `CodeGen.java:1938`): a functional method, a generic decl
~~~~

## [S78] explorations/compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md, "The fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md#The fixes'`

explorations/compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md:44-85, 5648 bytes, cut at 2500.

~~~~
## The fixes

Each fix keeps the dispatch where the code generator can build it, and leaves the base's behaviour, or walk's, elsewhere.

1. **`984b73ce80`, a call whose chosen declaration takes static arguments, written or inferred, keeps the checker's set** (`STypesUtil.rewriteApplicand`).
   - The finding: step 4 added another component's plain `q(x: ZZ32)` below a generic `q[\T\](x: T)` chosen at `T = Object`. The caller's overload method then did not load:
     ```
     diff.sh p2 SkGenUse: OLD compiled 'generic' 'generic' 'ZZ32'; NEW compiled 'java.lang.Error: Unable to read serialized data for SkGenUse?$\=q{SkGenA...}'; walk 'ZZ32' 'generic' 'ZZ32'
     ```
   - The test: `compiler_tests/CrossComponentDispatchGeneric`. On the worker's head, `junit.sh sk-head` (07:01:26Z, its `Expected failure:` line echoed first) gives 'Unable to read serialized data for CrossComponentDispatchGeneric?$\=q{...', 'Tests run: 10,  Failures: 2'. After the fix, `junit.sh sk-fix` gives 'run ... CrossComponentDispatchGeneric ... Passed', 'OK (37 tests)'.
   - What settles it: the section keeps "The note's limits ...: a tuple parameter, a generic declaration, varargs and a functional method; report each that you do not reach" (`explorations/coordinator/CLIMB-BATCH-38.md:961`). The case left unreached is reported, as fork X3 asks (`:693`). Both values that the test asserts are walk's (P-181).
2. **`3d621e5823`, a call with a type assumption among its arguments keeps the checker's set** (`STypesUtil.assumesType`).
   - The finding: `choose(v asif S)` ran another component's `choose(v: V)`:
     ```
     diff.sh p5 SkAsIf: OLD compiled 'own body at S' x2; NEW compiled 'imported body at V' x2; walk 'own body at S' x2
     diff.sh p5 SkAsIf2: OLD compiled 'imported body at S' x2; NEW compiled 'imported body at V' x2; walk 'imported body at S' x2
     ```
   - The test: `compiler_tests/CrossComponentDispatchAssumption`. On the head it printed 'FAIL: the body at V ran' (`sk-head`); after the fix, 'PASS LeftOnly', 'Passed'.
   - What settles it: "A type assumption considers both the static and the dynamic type of the value of the expression to be the specified type for the purposes of the immediately enclosing function ... invocation" (`Specification/basic/expressions/type-annotation.tex:45-48`).
3. **`b3d243863a`, where a declaration with a varargs parameter is applicable or would be added, the set stays the checker's** (`STypesUtil.reachedOverloadings`).
   - The finding: under th
~~~~

## [S79] explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md, "3. C151, the generic cover: R-1332 and R-1333"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md#3. C151, the generic cover: R-1332 and R-1333'`

explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md:65-85, 2164 bytes.

~~~~
## 3. C151, the generic cover: R-1332 and R-1333

**Why the check misses it.** `ExportChecker.returnBelow` answers true wherever either declaration has static parameters (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:634-635`). So at a generic declaration the cover reads only the Return Type Rule's clause, not the return clause.

**R-1332, C151's reproducer.** The api `ExportCoverGenericWiderReturn.fsi` declares `f(x: ZZ32): ZZ32` and `f[\T\](x: T): Object`. Its component declares only `f[\T\](x: T): Object = "str"`.

    prelude: compile ExportCoverGenericWiderReturn.fss  ->  exit 0, no error
    prelude: compile XXXExportCoverWiderReturn.fss (R-1266's plain pair, copied)
                                                        ->  'does not define all declarations in ... Missing declarations: {f(x:ZZ32):ZZ32 ...}', exit 255
    prelude and one: link ExportCoverGenericWiderReturnUse.fss; run
                                                        ->  REACHED, then 'NoSuchMethodError: 'FZZ32 ExportCoverGenericWiderReturn.f(FZZ32)'', exit 1
    walk ExportCoverGenericWiderReturnUse.fss           ->  REACHED, then 'RHS expression type String is not assignable to LHS type ZZ32', exit 1

The check accepts the generic version but refuses the plain one. `Object` is below `ZZ32` at no instance, so any reading of `source-code.tex:356-361` refuses this program.

**R-1333, the second gap.** The `NoSuchMethodError` shows even without a wider return type. `GenericCoverCallApi.fsi` declares `f(x: ZZ32): ZZ32` and `f[\T\](x: T): T`; its component declares only `f[\T\](x: T): T = x`.

    prelude and one: link GenericCoverCall.fss; run  ->  REACHED, then 'NoSuchMethodError: 'FZZ32 GenericCoverCallApi.f(FZZ32)'', exit 1
    walk GenericCoverCall.fss                        ->  REACHED / 4, exit 0

The export check's cover drops the api's `f(x: ZZ32)`. But `CodeGen.apiDeclarationAbove` answers null wherever either declaration is not plain (`plainForCover`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1920-1944`). So the call names the dropped declaration, which the component does not have.
~~~~

## [S80] explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md, "10. For the record"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md#10. For the record'`

explorations/compile-ladder/plan-42/probes/c6-mechanism/REPORT.md:231-277, 9205 bytes, cut at 2500.

~~~~
## 10. For the record

**Defects.**

- R-1492 and R-1306: one mechanism, read and reproduced on both libraries at `8d7128af67` (sections 2, 3). R-1492's row asked whether it runs through R-1306's mechanism; a rewritten line for it, checked by `ledger.py check --rows` ('1 rows, 0 fail the template'), replaces the last sentence of its notes:
  ```
  It runs through R-1306's mechanism: at inferred static arguments the checker keeps the applicable set, the generic alone (`STypesUtil.scala:1484-1487` at 8d7128af67), so the call names the generic's owner's template (`compile-ladder/plan-42/probes/c6-mechanism/REPORT.md`, section 3).
  ```
  A note for R-1306, which fits (`ledger.py note 1306 ... --check`: 5 characters of the notes left): "The guard's cause (c6-mechanism probe, section 3.3): a caller's set with a generic member is named by the call at its members' intersection schema and written at its generic member's; its name's comma and dot break the class loader; a loose juxtaposition's second check reads inferred static arguments as written."
- R-537: its first failure, on the base too, is the same naming: `old-fortress.sh` on `/home/user/fortress-base42d`, `compile` and `run` of `compiler_tests/XXXOverloadTwoGenericBare.fss` print 'Unable to read serialized data for XXXOverloadTwoGenericBare?$\=name{XXXOverloadTwoGenericBare\,fss\!10\!1-47,XXXOverloadTwoGenericBare\,fss\!11\!1-48}???$\=?Intersection?Arrow?U,fortress\|CompilerBuiltin\%String?,Arrow?T,fortress\|CompilerBuiltin\%String??'. A side probe on the prototype's first form, which gave that set way A's name, named it at its principal's schema, `Arrow⟦T,String⟧`: the run passed `name(Circle)` and failed 'FAIL:  round =/= shape; a Square gets the declaration bounded by Shape', the arm of `name[\U extends Round\]` taken for a `Square`; the template's generic arms are instantiated at the template's parameters (`OverloadSet.atTemplateParams`, `:1498-1510`), and why that arm's test passes a `Square` is not read. Named at the checker's chosen member's schema, `Arrow⟦U,String⟧`, it still found no template. R-537's row has 64 characters left; its notes want rewriting with this, by the record's writer.
- New, a draft row (`ledger.py check --rows`: only its `?` number fails), for section "12. The compiled path: constructs, crashes and the switch-over":
  ```
  | ? | `fortress compile` of a source whose analyzed entry is up to date writes no jar where the program's jar is missing, and exits 0; the next `f
~~~~

## [S81] explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md, "1. The two generic `^T` from an api: the ladder's procedure, not a gap"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md#1. The two generic `^T` from an api: the ladder's procedure, not a gap'`

explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md:12-40, 2480 bytes.

~~~~
## 1. The two generic `^T` from an api: the ladder's procedure, not a gap

**What the ladder saw.** Wall 9 of the ladder (`plan-39/probes/ladder.md`, section 3) is rung 33b, `V16bTransposeOp3Api`. With the verifier off it died with 'Unable to read serialized data for LadderT⚙$postfix ^T⟦⟧✉$\=✚Arrow⟦...Array3⟦FRR64,0,a,0,b,0,c⟧,...⟧'.

**The cause.** The error underneath is 'java.io.IOException: Resource not found : LadderT⚙$postfix ^T...xlation'.
- `plan-38/probes/ladder.sh` runs `fortress compile` on each program that exports `Executable`, and never compiles or links `LadderT`.
- The base build's `caches-one/bytecode_cache/` has no `LadderT.jar`.

**The ladder's own program, against the one library:**

    compile V16bTransposeOp3Api.fss; run (verifier off)  ->  'Unable to read serialized data for LadderT⚙$postfix ^T...'
    compile LadderT.fss                                   ->  exit 0, LadderT.jar written
    run V16bTransposeOp3Api (verifier off)                ->  (t^T)[1,3,2] = 123.0, exit 0   (walk prints the same)
    run V16bTransposeOp3Api (verifier on)                 ->  java.lang.VerifyError ... Bad local variable type  (R-1054)

Rung 32b, `V15bTransposeOpApi`, imports the same api. With the verifier off it stops earlier, in `mat23` at its line 12 (R-1234), before it reaches `^T`.

**The smallest program, without arrays.** `TwoGenericPostfixApi.fsi` declares two generic postfix `^T`, one with two size parameters and one with three, as `explorations/run-c4/src/FlatArrays.fsi:31-32` does. `TwoGenericPostfixUse.fss` applies each one.

    bin/fortress TwoGenericPostfixUse.fss            ->  REACHED / 3 / 4, exit 0
    prelude: compile TwoGenericPostfixUse.fss; run   ->  REACHED, then 'Unable to read serialized data for TwoGenericPostfixApi⚙$M2...', exit 1
    prelude: link TwoGenericPostfixUse.fss; run      ->  TwoGenericPostfixApi.jar written; REACHED / 3 / 4, exit 0
    one: compile; run  /  link; run                  ->  the same two results

**Controls**, each with its component compiled first, both run as walk does on the prelude:
- `pick[\T\](b: Box[\T\])` beside `pick[\T, U\](p: Pair[\T,U\])`, declared in an api.
- `flip` over `S2[\a,b\]` and `S3[\a,b,c\]`, with `nat` parameters.

**Also met.** With both jars deleted while their analysis stayed cached, `link` exited 0 and wrote no jar, and the run said 'Resource not found : V16bTransposeOp3Api.class'. This is R-757's form; its row is unchanged.
~~~~

## [S82] explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md, "The ladder"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md#The ladder'`

explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md:141-188, 5144 bytes, cut at 2500.

~~~~
## The ladder

`explorations/compile-ladder/plan-38/probes/ladder.sh . <the 32 programs>` in this worktree, after the skill's setup lines, with the one library's fourteen jars in `default_repository/caches-one`, on the final code `44676da5ae` (from 02:52 UTC, `real 14m11s`, beside `ant testQuick`), its verifier on, and off where a class fails to load. The same run on the code of `d227cd852b` (`real 9m44s`) gave the same 32 verdicts and the same first exceptions. The programs are the 32 whose first wall was R-1054 (`plan-39/probes/ladder.md`, section 3, wall 1). Before: the ladder note's column "now" (its section 2).

| rung | program | before: the ladder note, at `690f0eaa69` | after: `ladder.sh`, at `44676da5ae` |
|---|---|---|---|
| 7 | `L07Mat2` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 13 | `L13Sizes` | load, R-1054; off, runs | runs |
| 15 | `L15MatVec` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 16 | `L16MatMul` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 17 | `L17MatT` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 30 | `V13Transpose` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 31 | `V14Transpose3` | load, R-1054; off, runs | runs |
| 32 | `V15TransposeOp` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 33 | `V16TransposeOp3` | load, R-1054; off, runs | runs |
| 35 | `V18Row` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 36 | `V19Row3` | load, R-1054; off, runs | runs |
| 37 | `V20Heads` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 38 | `V21Unheads` | load, R-1054; off, R-1173 | load, R-1173: `n#1$RTTIc`; off, the same |
| 39 | `V22Plane` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 41 | `V24PlusPlanes` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 46 | `V29Gather` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 48 | `V31Pick` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 53 | `W04Forward` | load, R-1054; off, R-1171 | run, R-1171: `\=_\{_\}(FZZ32, FZZ32)`, NoSuchMethodError |
| 21b | `V04bMatSized` | load, R-1054; off, R-1171 | run, R-1171: `\=_\{_\}(FZZ32, F
~~~~

## [S83] explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md, "2. The mechanism, in small programs"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md#2. The mechanism, in small programs'`

explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md:21-44, 4851 bytes, cut at 2500.

~~~~
## 2. The mechanism, in small programs
The programs are in this folder, each asserting its values inside and printing PASS. `shp.sh` runs each one on walk, then compiles it with `FORTRESS_LIBRARY=one`, then runs it, with the verifier off after a load failure.

- **ShpVec:** vectors at `nEmbd`, `4 nEmbd`, `vocabSize`, `nHead headDim`; a size read back by a generic function (64); `1.0 headDim`; a sum over `0#nEmbd`; a loop over `0#(4 nEmbd)`. Walk PASS; checker accepts; compiled PASS.
- **ShpFn, ShpTrait, ShpWitness:** ShpVec's checks in forms 2, 3 and 4. Walk PASS; checker accepts; compiled PASS.
- **ShpMat:** `x3: Matrix[\RR64,blockSize,nEmbd\]`, `f1: Matrix[\RR64,4 nEmbd,nEmbd\]`, `m0 = x3 f1^T`, every entry checked against its sum. Walk PASS; checker accepts; compiled R-1054 at load; verifier off, R-1171 on `Matrix⟦FRR64,16,64⟧`.
- **ShpMatGet:** ShpMat read by `get((i,j))`. Walk PASS; checker accepts; compiled R-1054; verifier off, PASS.
- **ShpMatBad:** `x3 f1`, inner sizes `nEmbd` against `4 nEmbd`. Walk refuses at run time; the checker refuses it, "Could not check call to operator juxtaposition".
- **ShpData:** 4192 numbers made unsized by `array[\RR64\](n)`, moved into `Vector[\RR64,2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd\]` by copy, by `cast` and by `typecase`; sized matrices leave as one unsized flat vector. Walk PASS; checker accepts; compiled R-1173, `NoClassDefFoundError: n#86$RTTIc`.
- **ShpDataSized:** data entering through a loader generic in its size, `loadN[\2 vocabSize nEmbd + …\](count, f)`, which checks the count it reads. Walk PASS; checker accepts; compiled PASS.
- **ShpViews:** the nine weight views over one sized flat vector, at value and at static offsets, updated whole and viewed again. Walk PASS; checker accepts; compiled PASS.
- **ShpCaptureV / W / NoNum:** a local `v: Vector[\RR64,b\]` beside a loop over `0#a` that holds a numeral; the same named `w`; the same with no numeral. Walk PASS; checker accepts; compiled R-1335 / PASS / PASS.
- **ShpMethodSize / Own:** a generic method returning `Vector[\ZZ32,m k\]`; the same returning `Vector[\ZZ32,m\]`. Walk R-1337 / PASS; checker accepts; compiled PASS.

Every computed size has its value at run time on all paths: `4 nEmbd` is 64 as `|f|`, as a static argument read back, and in class names such as `Matrix⟦FRR64,16,64⟧` and `Gpt⟦16,16,4,4,27⟧`. The checker compares shapes by their written form (P-55). A copy of ShpDataSized with one expected value changed fa
~~~~

## [S84] explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md, "Programs run old against new"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md#Programs run old against new'`

explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md:118-138, 2006 bytes.

~~~~
## Programs run old against new

The ladder's programs of this rung's rows, by `explorations/compile-ladder/plan-38/probes/ladder.sh . L10SumArr L11MaxArr L14VecArith V05Times V06DivArr V07DivScalar V08Greater V09Sqrt V10Exp V11Log L07Mat2` on `f87befa433`'s code and again on the final code (`deddc90f83`), with the same verdicts, the verifier on and, after a load failure, off. Before: the ladder note's verdicts on the base build (`explorations/compile-ladder/plan-38/probes/ladder.md`).

| program | before (ladder note) | after (`deddc90f83`) |
|---|---|---|
| L10SumArr | run, IncompatibleClassChangeError, R-1169 (`:46`) | passes, its output equal to walk's |
| L11MaxArr | run, R-1169 (`:48`) | passes |
| L14VecArith | run, NoSuchMethodError on Vector's ivmap, R-643 (`:52`) | passes, `(a+b)[3] = 5.0, (a-b)[3] = 1.0, (0.5 a)[3] = 1.5` |
| V05Times to V11Log | run, at the rank-1 line, AbstractMethodError, `ivmap` or `map` at Array's schema, R-1170 (`:69`) | classload, 'VerifyError: Bad local variable type ... Array2⟦FRR64,0,2,0,3⟧$DefaultTraitMethods.\=_\{_\}(Any) @41: aload_2' (R-1054, rung P's row), at the matrix line; with the verifier off each passes, its output equal to walk's |
| L07Mat2 | classload, R-1054; verifier off, the write died, 'AbstractMethodError ... offset(Tuple⟦FZZ32,FZZ32⟧)' (`:42`; R-1234) | classload, R-1054; verifier off, the write runs and the read `m[1,2]` at line 7 dies, 'NoSuchMethodError: ... Array2⟦FRR64,0,3,0,4⟧.\=_\{_\}(FZZ32, FZZ32)', R-1171, as the brief expected |

Quoted from the output of the command above:

    L10SumArr walk=0 compile=0 run=0 same=yes stage=passes
    L11MaxArr walk=0 compile=0 run=0 same=yes stage=passes
    L14VecArith walk=0 compile=0 run=0 same=yes stage=passes
    V05Times walk=0 compile=0 run=1 same=no stage=classload verifier-off=passes
    L07Mat2 walk=0 compile=0 run=1 same=no stage=classload verifier-off=fails

(V06DivArr, V07DivScalar, V08Greater, V09Sqrt, V10Exp and V11Log print V05Times's line.)
~~~~

## [S85] explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md:27-39, 6902 bytes, cut at 2500.

~~~~
## What changed and why

**R-1171, the read at the pair's elements.** The read `m[i,j]` names `_{_}(FZZ32, FZZ32)` on the receiver's class, the compiled convention for a parameter of a declared tuple type (F-378). `Array2` fixes `ReadableArray`'s index at `(ZZ32,ZZ32)` by its `extends` clause, so `ReadableArray`'s `opr[i:I]` is the boxed `_{_}(Tuple⟦FZZ32,FZZ32⟧)` there, and the class loader writes the method at the elements only in a class that it instantiates at a tuple, never in an interface (`Instantiater.visitMethod`, `runtimeSystem/Instantiater.java:119-165`). The base's interface `Array2⟦T,b0,s0,b1,s1⟧` holds no `_{_}(FZZ32, FZZ32)` (javap of the base's `fortress.FortressLibrary.jar`), and its dispatch method `_{_}(Any)` calls one in its pair arm. `tupleElementsMethods` (`CodeGen.java:1421`) gives, for each dotted method without static parameters of its own, of one parameter whose declared type is no tuple type and whose instance in the trait or object is a tuple, where no declaration of the name that the type has takes the tuple's elements (so `Array2`'s own `offset(t1:(ZZ32,ZZ32))` keeps its own method), a method at the elements that makes the tuple (`makeTupleOfSpecifiedType`) and calls the boxed method on `self`: abstract in the trait's interface (`forTraitDecl`, `:6644`), with a body in each class that does not reach the declaration through its first supertrait (`dumpMethodChaining`, `:1130`), so `Matrix`'s class, which extends `AnyMatrix`'s, writes it, and `__DefaultMatrix` and a program's `PView` inherit it. Every method is a bridge of `CodeGenClassWriter` (a class's own method of the name and descriptor wins).

**R-1363, the plain narrowing bridge.** `ReadableArray1` extends `{ Indexed1, Rank1, ReadableArray }`, so `Array1`'s class extends `Indexed1`'s and reaches neither `ReadableArray`'s class, which holds `Indexed _{_}(TrivialOpenRange)`, nor `Array`'s, which holds `ReadableArray _{_}(TrivialOpenRange)`; `Array`'s `opr[r:Range[\I\]]:=` reads `a[#]` through `Indexed` (`Library/FortressLibrary.fss:2466-2470`). `laterSupertraitBridges` (`CodeGen.java:1335`) now writes a third kind beside the generic narrowing finder and the tuple-joining bridge: where the lowest declaration below `d` at `d`'s parameter types is not reached through the first supertrait and narrows `d`'s return type, a trait type of another name strictly below `d`'s (`narrowsReturnType`, `:1394`), the forwarder from `d`'s descriptor to it. With it, the test's run passe
~~~~

## [S86] explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md, "1. What changed and why, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md#1. What changed and why, row by row'`

explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md:13-21, 3492 bytes, cut at 2500.

~~~~
## 1. What changed and why, row by row

Each row has its own commit, its test first. All code is in `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`.

1. **R-1435 and R-1457's plain half** (`d0787a8688`). A compiled trait's or object's class extends its first supertrait's class only, and `dumpOverloadedMethodChaining` wrote a dispatch among a method's overloads only for a name that its type declares (`nameToFSets`). So an object reaching a more specific overload through a later supertrait ran the wider body at the wider declaration's descriptor; walk runs the more specific one, as "Overloading Resolution" asks. The fix is the probe's `fix.patch`, unchanged: `laterSupertraitOverloadNames` (`CodeGen.java:1760`) names each inherited name with two declarations, one strictly more specific, that do not both come through the first supertrait, and five lines in `dumpOverloadedMethodChaining` (`CodeGen.java:1943-1947`) enter each such name with no declaration of its own, so the method's own loop writes the dispatch in the type's class.
2. **R-1457's generic half** (`5ee23fb9ab` the expected-failure test, `f6ff1bdc93` the fix and the promotion). The plain half left out every name whose domain names a static parameter, so a generic object still ran the wider body. Now it leaves out only a domain that names a static parameter other than the type's own (`mentionsTypeVariableOtherThan`, `CodeGen.java:9649`), and compares the domains with the type's own static parameters inserted (`STypesUtil.insertStaticParams`), as `dumpOverloadedMethodChaining` compares a generic type's own declarations with `better_super_params`. 16 lines. Declarations with static parameters of their own, and parametric operators, stay left out.
3. **R-1460** (`acff324061`). `openedSizeCall` made a new `BAlongTree` at each call, so every call took `RTHelpers.loadClosureClass`'s miss path. The fix is the naive-costs probe's `a-opened-size-table.patch`, unchanged: `openedSizeTable()` (`CodeGen.java:10007`) pushes one table per call site, a public static field of the class that holds the call, made at its first run by a synchronized static method beside it, numbered by `openedSizeTables` (`CodeGen.java:310`); a site in an interface keeps the fresh table.
4. **R-1455** (`0820a3710a`). The RTTI writer's static arguments (`generateTypeReference`) emitted a size only as the type's own size parameter or a literal, and stopped on `Sized[\p r\]` or `Sized[\p + 2\]`: 'CompilerError: Only emi
~~~~

## [S87] explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md, "Defects and their homes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md#Defects and their homes'`

explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md:211-219, 1916 bytes.

~~~~
## Defects and their homes

1. **R-1461, a task made for every later arm where nothing forks**: home 1, repaired; `ArmInLineJUTest`. The gather closes it.
2. **A program's own numeral coercion in an arm compiled twice runs twice** (the probe's open point; measured on the probe's patch alone): home 1, repaired before landing; `ArmInLineNumeralOnceCompiled`. Not a defect of the base.
3. **The trace of an arm in line named the stand-in, then a generic arm's template**: home 1, repaired before landing; measured by direct runs at one thread (`RuntimeOwnOperationsCompiled`, `GenericArmTrace`). No gated test can show it: the suites run at four threads, where the top group forks. Not a defect of the base.
4. **R-640 does not reproduce at `76ef521a45`**: 12 of 12 pass before and after. Home 3's row exists; a note with the counts (`record.md`).
5. **No run shows it: rung K's per-call table at an opened size, in a later arm compiled twice, will be made twice** once K's `openedSizeTable` (the probe's `a-opened-size-table.patch:56-92`) and this change are merged: each copy keeps its own static field. A table holds the same instances, so only its cost doubles. Not on this branch; for the batch after (`forCurator`).
6. **No run shows it: a numeral place whose type names a type variable, in code held by an interface, has no place** (`genericNumeralPlace` answers false where `cw.isInterface()`, `CodeGen.java:9601`), so its coercion runs at each evaluation; read in the code, unchanged by this rung.
7. **(The skeptic's.) A later arm nested inside another later arm is compiled again, with a new task class, for each copy of the enclosing arm**, so that at one thread its task trace names the copy's class, `$task2` where the base prints `$task1`: home 3, row R-1475 (`record.md`); no gated test can show the trace, since the suites run at four threads, and the class count is a cost (`SKEPTIC.md`, finding 1).
~~~~

## [S88] Specification/advanced/overloading.tex, "Declarations with Static Parameters"

`facts-extract.sh 'doc:Specification/advanced/overloading.tex#Declarations with Static Parameters'`

Specification/advanced/overloading.tex:531-674, 8203 bytes, cut at 2500.

~~~~
\section{Declarations with Static Parameters}
\seclabel{overloading-static-params}

The rules above compare the parameter types and the return types of
declarations without static parameters.
A declaration with static parameters is read as one declaration whose parameter
type ranges over every instance of it whose static arguments satisfy their
bounds (\secref{overloading-terms}).
A declaration $d_1$ is more specific than a declaration $d_2$ when $d_2$ is
applicable to every call to which $d_1$ is applicable, and not the other way
round (\secref{resolving-overloading}); where neither has static parameters,
this is the relation $\Ps \strictsubtype \Qs$ of the rules above.
A set of overloaded declarations, some or all of which have static parameters,
is a valid overloading when every pair $d_1$, $d_2$ of them satisfies the
following three rules:
\begin{itemize}
\item
The \emph{No Duplicates Rule}: $d_1$ and $d_2$ are not each applicable to every
call to which the other is applicable.
\item
The \emph{Meet Rule}: $d_1$ and $d_2$ exclude each other, or one of them is more
specific than the other, or some declaration of the set is more specific than
both and applicable to every call to which both are applicable.
\item
The \emph{Return Type Rule}: if $d_1$ is more specific than $d_2$, then for
every argument type other than \TYP{BottomType} to which $d_1$ is applicable,
and for every instance of $d_2$ that is applicable to it, some instance of $d_1$
is applicable to it whose return type is a subtype of the return type of that
instance of $d_2$.
\end{itemize}
\revision{revival-overloading}{The revival's text of 30~September 2026 stated
the No Duplicates Rule as ``$d_1$ and $d_2$ are not each more specific than the
other'', which the strict sense of more specific above made refuse no pair.
It is stated on the relation without ``and not the other way round'', as the
type group's papers of 2011 and 2019 state it, and so it refuses
\EXP{\VAR{dup}\llbracket{}T\rrbracket(x\COLON \TYP{Box}\llbracket{}T\rrbracket)}
beside \EXP{\VAR{dup}\llbracket{}U\rrbracket(x\COLON
\TYP{Box}\llbracket{}U\rrbracket)}, each applicable to every call to which the
other is.}
The Subtype Rule, the Incompatibility Rule and the Meet Rule above are these
rules for declarations without static parameters, with the conditions that
coercion adds; the Return Type Rule is the Subtype Rule's condition on return
types, checked over every instance of the less specific declaration and not
over one instanc
~~~~

## [S89] explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md#The skeptic's fix: `DOT` and the number-by-array products generic in the element type'`

explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md:445-529, 9911 bytes, cut at 2500.

~~~~
## The skeptic's fix: `DOT` and the number-by-array products generic in the element type

The `DOT` and the two juxtapositions above, at `RR64` alone, overlap the library's sized generic `DOT` and number-by-vector and number-by-matrix products (`Library/FortressLibrary.fsi:1825-1840`, `:1953-1963`) at `RR64`: the library's take every element type, so neither declaration is more specific than the other, they do not exclude, and no declaration of the set covers their meet, which the Meet Rule for declarations with static parameters asks for (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"). Both paths accept them against the library (R-918; walk's check across the library, R-1427's kind), and refuse each shape in one component, with copies of the library's declarations under another name (`explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/`, run from that folder with `FORTRESS_LIBRARY=one`):

    bin/fortress typecheck SkDotCopy.fss
        Invalid overloading of ODOT in component SkDotCopy:
         (Array[\RR64,ZZ32\], Array[\RR64,ZZ32\])->RR64 @ .../SkDotCopy.fss:6:1-67
     and [\T extends Number MultiplicativeRing[\T\], nat n\](Vector[\T,n\], Vector[\T,n\])->T @ .../SkDotCopy.fss:5:1-113
    bin/fortress SkDotCopy.fss                  (walk, empty caches)
        Overloading of ODOT(a:Array[\FortressLibrary.RR64,FortressLibrary.ZZ32\],b:Array[...]):FortressLibrary.RR64 ...
    bin/fortress typecheck SkJuxCopy.fss
        Invalid overloading of OJUX in component SkJuxCopy:
         [\I extends Index\](RR64, Array[\RR64,I\])->Array[\RR64,I\] @ .../SkJuxCopy.fss:6:1-117
     and [\T extends Number MultiplicativeRing[\T\], nat n\](T, Vector[\T,n\])->Vector[\T,n\] @ .../SkJuxCopy.fss:5:1-126

(walk loads `SkJuxCopy`, a gap of walk's.) Declared generic in the element type by the library's own bound, as fork M2 gives `gather`, each lies outside the library's, whose sized declarations are then more specific: `SkDotCopyGen` and `SkJuxCopyGen2`, the second with all four of the library's sized number-by-array forms, typecheck with rc=0 and print `PASS` under walk with empty caches. The number-by-array products are declared once per rank: an index-generic one, `[\T extends { Number, MultiplicativeRing[\T\] }, I extends Index\]`, beside the library's `[\T, nat n\]` meets the checker's positional rule, 'the static parameters of [\T extends Number MultiplicativeRing[\T\], nat n\](T, Vector[\T,n\])->Vector[\T,n\] ..
~~~~

## [S90] explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md, "A whole array printed (R-1434)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md#A whole array printed (R-1434)'`

explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md:69-78, 1986 bytes.

~~~~
### A whole array printed (R-1434)

Traced: the class that failed, `\=AbstractArrow⟦Tuple⟦Indexed⟦Tuple⟦FZZ32,T⟧,FZZ32⟧,Arrow⟦Tuple⟦FZZ32,FRR64⟧,String⟧,…⟧,String⟧`, is the closure of `mapReduce[\String\]` loaded by `RTHelpers.findGenericMethodClosure`, whose class name joins the call site's string of static arguments, its first the receiver's type. In `ReadableArray1[\T,b0,s0\]`'s `asString` (`Library/FortressLibrary.fss:2616-2627`) the receiver, `self.indexValuePairs`, is an `Indexed[\(ZZ32,T),ZZ32\]`, and `javap -c -p` of `FortressLibrary$ReadableArray1⟦⟧$DefaultTraitMethods` (the one library's jar at `1deea73452`) shows the string written as a constant that names `T`:

    112: ldc2_w        #87                 // long -8365542841512620608l
    115: ldc           #90                 // String ⟦fortress/FortressLibrary$Indexed⟦Tuple⟦com/sun/fortress/compiler/runtimeValues/FZZ32,T⟧,...FZZ32⟧,fortress/FortressLibrary$String⟧

where `b0` and `s0` in the same method go through `CONST."\=Nat\,⟦b0⟧"`, the string that the class loader makes when it instantiates the template. `isSymbolic` (`CodeGen.java:8158` at the base) found a type variable only at the top of a static argument or in a trait type's arguments, not in a tuple. Fix: it reads the whole static argument, a type variable or a size's name anywhere (`5fbd97a3cc`). The cause is the code generator's; the library's text is unchanged (the brief's reserved point not reached).

R-1430's program, run once after this fix compiled on the one library (the list concatenation of `tests/AnyListElementTypeWalk.fss:11`, in a scratch program with a `typecase` in place of `|c|`, which the checker refuses on an `AnyList`), still dies: 'REACHED', then 'java.lang.NoClassDefFoundError: E#160$RTTIc'. Its class names a `where`-clause variable of `AnyList`'s `comprises` clause, which no static argument's string carries: one cause does not hold both, and R-1430 stays as it is.
~~~~

## [S91] explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md, "R-1382"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md#R-1382'`

explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md:25-29, 1623 bytes.

~~~~
### R-1382

`toMethodArrows` built a dotted arrow's domain as `(self, p1, ..., pn)` before the trait's static arguments were put in, so `Wide[\I\]`'s `m(x: I)` at `I = (ZZ32, ZZ32)` read `(Wide[\(ZZ32, ZZ32)\], (ZZ32, ZZ32))`, a pair, beside `Pairs`'s `m(a: ZZ32, b: ZZ32)` at `(Pairs, ZZ32, ZZ32)`, a triple; the two excluded each other by their lengths, and the Meet Rule was never read. A dotted call passes its arguments as one tuple, so the two take one parameter type, as `paramsWithoutSelf` already reads them for inheritance. Spread after the replacer, they meet at no declaration of the object and are refused; an object that declares `m(a: ZZ32, b: ZZ32)` at the meet is accepted.

`compiler_tests/BridgeTieByPlaceCompiled` became this refusal's test (fork C1): its twelve objects `Both1()` to `Both12()` all held the refused pair (`BridgeTieByPlaceCompiled.fss:26-37` at the base), so none could stay. The new program keeps `Wide`, `Pairs` and their marks, one object `Both` that the rule refuses, and one object `Met` that declares the meet and is accepted. The place order of a bridge's candidates (`CodeGen.PLACE_ORDER`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1359`) has no JUnit test: `grep -rln PLACE_ORDER ProjectFortress/src` prints `CodeGen.java` alone and no `*JUTest.java`; the section's "keeps its JUnit test, run 3's" names a test that run 3 set aside (`reviews/batch-39c-review.md`, "`compiler_tests/BridgeTieByPlaceCompiled`, judged against P-102, P-103 and P-180"). `CodeGen.java` is rung D's file in this run, so the test is not written here (For the curator, below).
~~~~

## [S92] explorations/compile-ladder/rung-checker-type-parameter-beside-tuple/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-type-parameter-beside-tuple/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-type-parameter-beside-tuple/REPORT.md:9-24, 3282 bytes, cut at 2500.

~~~~
## What changed and why

The overloading check builds a dotted method's signature as its receiver followed by its parameters, a one tuple-typed parameter spread into its elements (`toMethodArrows`, `tupleParamSpread`, `OverloadingChecker.scala:209-249`). So in `object Q[\T\]`, `m(x: T)` is `(Q[\T\], T)` and `m(a: ZZ32, b: ZZ32)` or `m(p: (ZZ32, ZZ32))` is `(Q[\T\], ZZ32, ZZ32)`. The exclusion test of `validOverloadingInner` (`:985`) then finds the two excluded, since tuple types of different lengths exclude (`types-vals-vars.tex:352-353`; `TypeAnalyzer.scala`, `pExcInner`'s tuple cases). But a dotted call passes its arguments as one tuple (`basic/overloading.tex:137-138`), `T` is bounded by `Any`, which holds tuples (`types-vals-vars.tex:153`), and a declaration with static parameters is read over every instance that its bounds admit (`advanced/overloading.tex:536-538`): at `T = (ZZ32, ZZ32)` each `m` applies to every call that the other does. Neither is more specific, they do not exclude, and no declaration lies at their meet, so the specification refuses the set, as the checker already refuses `m(x: T)` beside `m(x: String)`.

The fix, one new member and two changed lines of `OverloadingChecker.scala`:

- `atOneParameter` (`:877-915`): for a pair of dotted methods, neither with varargs, one of whose signatures is its receiver and one parameter of a type variable's type, the other's parameters, two or more, are grouped into one tuple: `(Q[\T\], ZZ32, ZZ32)` is read as `(Q[\T\], (ZZ32, ZZ32))`. The grouped signature's exclusion arrow, the self-typed receiver's form (P-157), is grouped too and kept beside it, as the varargs loop keeps an expanded arrow's (`:798`).
- `checkOverloading(containingKindAndName, ...)`'s pair loop (`:748-749`, `:781-782`) judges the grouped pair by every rule, specificity, the Meet Rule, exclusion and coverage (`validOverloading`), and by the Return Type Rule (`returnTypeCheck`). The refusal's message keeps the declarations as written (`invalidOverloadingError(..., first._1, second._1)`, `:776`).

What follows:

- the object's own type parameter `T`, unbounded or bounded by `Index` (which a tuple of indices extends), beside a method of the tuple's elements: refused, 'Invalid overloading of m in object Q', as beside `String`;
- a type parameter whose bound excludes the tuple, as `T extends Object` or `I extends Number`: the exclusion test still finds the two excluded, today's answer;
- a method's own type parameter beside a method 
~~~~

## [S93] SKEPTIC.md, "The Return Type Rule at the grouped pair"

`facts-extract.sh 'doc:SKEPTIC.md#The Return Type Rule at the grouped pair'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 345 bytes, about 300 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The Return Type Rule at the grouped pair    NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The Return Type Rule at the grouped pair -> no such file: SKEPTIC.md



## [S94] Specification/basic/declarations.tex, "Reach and Scope of Declarations"

`facts-extract.sh 'doc:Specification/basic/declarations.tex#Reach and Scope of Declarations'`

Specification/basic/declarations.tex:408-610, 7392 bytes, cut at 2500.

~~~~
\section{Reach and Scope of Declarations}
\seclabel{scope}
\seclabel{shadowing}

In this section,
we define the \emph{reach} and \emph{scope} of a declaration,
which determine where a declared name may be used to refer to the entity
declared by the declaration.  
It is a static error 
for a reference to a name to occur at any point in a program
at which the name is not \emph{in scope} in the appropriate namespace
(as defined below),
except immediately after the `.'
of a dotted field access or dotted method invocation
when the name is the name of the field or dotted method
provided by the static type of the receiver expression
(see Sections~\ref{sec:field-access}
and~\ref{sec:dotted-method-calls}).
It is also a static error 
for multiple declarations with overlapping reaches 
to declare the same name in the same namespace 
unless the declarations are \emph{overloaded} 
or one declaration \emph{shadows} the other, 
as defined below.

We first define a declaration's \emph{reach}.
The reach of a labeled block is the block itself.
The reach of a functional method declaration
is the component containing that declaration.
A dotted method declaration not in an object expression
(described in \secref{object-expr}) or declaration
must be in the declaration of some trait $T$,
and its reach is the declaration of $T$
and any trait or object declarations
or object expressions
that extend $T$;
that is,
if the declaration of trait $T$
contains a method declaration,
and trait $S$ extends trait $T$,
then the reach of that method declaration
includes the declaration of trait $S$.
The reach of any other (explicit) declaration
is the smallest block strictly containing that declaration
(i.e., not just the declaration itself).
For example,
the reach of any top-level declaration
(including any imported declaration)
is the component containing (or importing) that declaration;
the reach of a field declaration
is the enclosing object declaration or expression;
the reach of a parameter declaration
is the constructor declaration, functional declaration,
or function expression in whose parameter list it occurs;
and the reach of a local variable declaration
is the smallest block in which that declaration occurs
(recall from \chapref{programs}
that a local variable declaration always starts a new block).
The reach of an implicit declaration of \KWD{self}
by a dotted method declaration
is the method declaration
(the same as the explicit parameters of the method),
and the reach of an impli
~~~~

## [S95] Specification/basic/objects.tex, "Field Declarations"

`facts-extract.sh 'doc:Specification/basic/objects.tex#Field Declarations'`

Specification/basic/objects.tex:266-373, 4044 bytes, cut at 2500.

~~~~
\section{Field Declarations}
\seclabel{fields}

\begin{Grammar}
\emph{FldDecl}
&::=& \option{\emph{FldMods}} \emph{FldWTypes} \emph{InitVal} \\
&$|$& \emph{BindIdOrBindIdTuple} \EXP{=} \emph{Expr}\\
&$|$& \option{\emph{FldMods}} \emph{BindIdOrBindIdTuple} \EXP{\mathrel{\mathtt{:}}} \emph{Type}\EXP{...}
\emph{InitVal} \\
&$|$& \option{\emph{FldMods}} \emph{BindIdOrBindIdTuple} \EXP{\mathrel{\mathtt{:}}} \emph{TupleType}
\emph{InitVal} \\

\emph{FldMods} &::=& \emph{FldMod}$^+$\\

\emph{FldMod} &::=& \KWD{var} $|$ \emph{AbsFldMod}\\

\emph{AbsFldMod} &::=& \emph{ApiFldMod} $|$ \KWD{wrapped} $|$ \KWD{private}\\

\emph{ApiFldMod} &::=& \KWD{hidden} $|$ \KWD{settable} $|$ \KWD{test}\\

\emph{FldWTypes} &::=& \emph{FldWType} \\
&$|$& \texttt{(} \emph{FldWType}(\EXP{,} \emph{FldWType})$^+$ \texttt{)}\\

\emph{FldWType} &::=& \emph{BindId} \emph{IsType}\\

\end{Grammar}


\note{I think this should be phrased differently.
When I originally read that, I took it to mean
that fields were always ``private.'' -- Scott}
Fields are variables local to an object.
They must not be referred to outside their enclosing object declarations.
Each field is either a non-transient value parameter of a constructor
declaration, or it is explicitly defined by a field declaration within the body of a constructor
declaration, a singleton declaration, or an object expression
(described in \secref{object-expr}).
A field declaration in an object declaration is syntactically identical to
a top-level variable declaration (described in \secref{top-var-decls}),
with the same meanings attached to the form of variable declarations.
Additional modifiers apply to fields, as described in \secref{abstract-fields}.  Unlike with an abstract field in a trait declaration, an object declaration may declare a \KWD{hidden} field which is not \KWD{settable}.

Each field declaration includes an \emph{initial-value} expression,
which specifies the initial value of that field.
Field initialization occurs in textual program order:
evaluation of each initial-value expression
must complete before evaluation of the next initial-value expression,
and all previous field names
(and the parameters of the constructor,
in a constructor declaration)
are in scope when evaluating an initial-value expression
(see~\secref{scope}).
All fields of an object are initialized
before that object is made available for subsequent computation;
thus,
it is illegal to invoke methods on
an object being initialized:
\KWD{self} is \emph{not
~~~~

## [S96] explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md, "R-1404 and R-1405"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md#R-1404 and R-1405'`

explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md:39-41, 1248 bytes.

~~~~
### R-1404 and R-1405

The disambiguator, which both paths run, put every field of an object in scope of the whole body (`extendWithFields(joinFields(params, vars))`), so `m: ZZ32 = n + 1` before a field `n` resolved to that field: the compiled constructor read `this.n` before it was set, and walk read the later field's value (3 for `early: ZZ32 = later + 1` before `later: ZZ32 = a`, `a = 2`). Only the previous fields are in scope of an initial-value expression (`Specification/basic/objects.tex:310-316`), and a later field shadows the top-level `n` in all of the object (`basic/declarations.tex`, "Reach and Scope of Declarations"), so neither declaration is in scope there. The object declaration's members are now walked in order: while a field's initial-value expression is walked, the fields declared after it are in `laterFields`, and a variable reference without an api name that names one of them is refused, "Variable n is not defined here: a field's initial value names only the fields declared before it." Methods, and every other member, walk with the set empty. The shadowed name gets no other meaning: removing the later fields from the environment would have resolved `n` to the top-level variable, which the reach rule forbids.
~~~~

## [S97] SKEPTIC.md, "Fixes"

`facts-extract.sh 'doc:SKEPTIC.md#Fixes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 310 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Fixes                                       NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Fixes -> no such file: SKEPTIC.md

facts-extract: end of part 1 of 1, 

## [S98] explorations/compile-ladder/plan-41/probes/r1435/REPORT.md, "3. The cause, traced"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/r1435/REPORT.md#3. The cause, traced'`

explorations/compile-ladder/plan-41/probes/r1435/REPORT.md:47-74, 3468 bytes, cut at 2500.

~~~~
## 3. The cause, traced

**The classes.** `javap -p -c` on `RangeInternals.jar` (the tree's `caches-one`, before the fix) shows these classes:

- `RangeInternals$CompactFullRange2D` extends `FortressLibrary$\=CompactFullRange⟦Tuple⟦FZZ32,FZZ32⟧⟧$DefaultTraitMethods`. Its first supertrait's class holds no `=` method at `Range`'s descriptor except `Range`'s own.
- `RangeInternals$Range2D$DefaultTraitMethods` holds a method `=☞0(Range⟦Tuple⟦FZZ32,FZZ32⟧⟧)`. It tests `instanceof Range2D`, and then calls `=☞0(Range2D)`, else `=☞0♙`, the wider body. The object does not inherit this method, because the class of `FullRange2D`, its second supertrait, is not its superclass.
- No class in the jar that extends `CompactFullRange`'s class has the method. `FullScalarRange$DefaultTraitMethods` has the scalar one, and `CompactFullScalarRange`'s class extends it.

**The general form.** `probes/ExpOrdA.fs?` declares `trait R[\I\]` with `opr =(self, b: R[\I\]) = false`, `trait Q[\I\] extends R[\I\]`, and the callers `eqz` (at `R[\ZZ32\]`) and `eqq[\I\]`. `probes/ExpOrdB.fs?` declares `trait R2 extends R[\ZZ32\]` with `opr =(self, other: R2)`, `object First extends { R2, Q[\ZZ32\] }` and `object Second extends { Q[\ZZ32\], R2 }`. `probes/ExpOrdMain.fss` calls them. The commands were `bin/fortress ExpOrdMain.fss` (walk), then `FORTRESS_LIBRARY=one … bin/fortress link ExpOrdMain.fss` and `run ExpOrdMain`:

    walk:     first: direct true, at R true, generic true
              second: direct true, at R true, generic true
    compiled: first: direct true, at R true, generic true
              second: direct true, at R false, generic false

Two things decide it: the supertrait's place, and the caller's component. `probes/ExpTraitOrder.fss` puts the same declarations in one component, and its compiled run prints `true` for all six. There, the component's own dispatch method of `=` holds `R2`'s functional method, so the call never relies on the object's class. The javap of its `Second` class shows no `=` method at `R⟦ZZ32⟧`'s descriptor all the same.

**Dotted methods.** The new test's print variant (`probes/OverloadLaterPrint.fss`) shows the same gap for a dotted method. It ran under walk, then compiled against the prelude with `bin/fortress link`, then `run`:

    walk:            functional method, Narrow a later supertrait: narrow
                     dotted method, Narrow a later supertrait: narrow
    compiled (base): functional method, Narrow a l
~~~~

## [S99] explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md:13-32, 4162 bytes, cut at 2500.

~~~~
## 1. What changed and why

Four commits, one row each, each with its test:

| commit | row | file and member | change |
|---|---|---|---|
| `cf3469634a` | R-1063 (with R-1202's case) | `TypeWellFormedChecker.scala`: `walk` (`:477`) and its `parameterTypeSpans` finder (`:69`); `STypesUtil.scala`: `assertAfterTypeChecking`'s `outFinder` (`:2379`) | each leaves a `GrammarDecl` as it is, as the disambiguator does; a template is checked where it expands |
| `e321abaa76` | R-1441 (with R-291's case) | `ExprFactory.java`: `makeInParentheses`' `forTemplateGapExpr` (`:1978-1981`); `Transform.java`: `forTemplateGapOnly` (`:556-559`) | the gap that a template writes in parentheses is marked so at the template's parse, and its value is given in parentheses at the expansion |
| `e76f670ea5` | R-290 | `ExprFactory.java`: `makeInParentheses`' `for_SyntaxTransformationExpr` (`:1983-1987`); `Transform.java`: `defaultTransformationNodeCase` (`:660-663`) | a template's use written in parentheses is marked so at the parse, and its expansion is given in parentheses |
| `23a8cdb106` | R-1177 | `Transform.java`: `forVarRef` (`:122-128`) | an `Id` gap inside a `VarRef` is substituted by its value, the use site's name, which the template's own binders do not rename |

**R-1063.** Under the one library, three of the compiled checker's walks of an api went into its `grammar` declarations, where the generated `Walker` rebuilt an `Id` gap (`TemplateGapId`, null `apiName`) as a plain `Id` and crashed (F-492). Each now leaves the declaration as it is. With it, R-1202's typed function expression in a template compiles and runs (the api is no longer checked with the template's unbound `ZZ32`), and R-291's crash in `outFinder` is gone.

**R-291 needs R-1441's fix too.** R-291's template `<[ (userDouble(a)) ]>` writes its gap in parentheses as a call's argument. With R-1063's fix alone the checker refuses it, 'Argument to function must be parenthesized.' (section 2, the run `step1`), since the gap's parentheses are lost: the probe ran its tests on a tree built with both fixes (its REPORT, section 1, "The loop"). So R-291's case went into `GrammarApiTemplatesUse` with R-1441's commit, and R-1063's commit holds the binder, R-1202's case and the numeral coercion.

**R-1441.** As the probe traced (F-493): `ExprFactory.makeInParentheses` gave a `TemplateGapExpr` an `ExprInfo` without the parenthesized flag, and `Transform.forTemplateGapOnly` returned the gap's value as it was, so `(fn x => (b))
~~~~

## [S100] explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md, "2. Wall 1: R-1063"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md#2. Wall 1: R-1063'`

explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md:22-63, 5721 bytes, cut at 2500.

~~~~
## 2. Wall 1: R-1063

**Reproduced** from the row's program (api `Over` with `over i:Id <- e:Expr do b:Expr end => <[ ((e).loop(fn i => b)) ]>`, a program `run(): () = println("PASS")`), with `FORTRESS_LIBRARY=one bin/fortress compile -debug stacktrace OverUse.fss`, rc=1:

    java.lang.IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null
        at com.sun.fortress.nodes.Id.<init>(Id.java:30)
        at com.sun.fortress.scala_src.nodes.SId$.apply(FortressAst.scala:643)
        at com.sun.fortress.scala_src.nodes.Walker.walkCases6(FortressAst.scala:2002)      (the SParam case)
        ... TypeWellFormedChecker.walk(TypeWellFormedChecker.scala:475) ... SApi → SGrammarDecl ...
        at com.sun.fortress.compiler.StaticChecker.checkCompilationUnit(StaticChecker.java:219) ← checkApis(:125)

**The cause, read in the code and the stacks.** `TemplateGapId extends Id` (generated from `astgen/TemplateGapNodeCreator.java`) has only `gapId` and `templateParams`. The `Id` fields that it inherits, `apiName` and `text`, are null. The generated `Walker` (`FortressAst.scala:1590`) has no case for a gap. It reaches a `TemplateGapId` through the parameter's `SParam` case and matches it as `SId`, so it rebuilds `new Id(info, null, null)`. A gap of an abstract class, such as the `Expr` gap `e`, matches no case and passes through. So only a template with a gap of a concrete class, as an `Id` gap, crashes, which is why `<[ e + e ]>` compiled. The checker's walks of an api, at `f3a61e53ab`:

| walk | where | reaches a grammar |
|---|---|---|
| `TypeWellFormedChecker.walk` | `TypeWellFormedChecker.scala:475`, run at `StaticChecker.java:219` and `:281` | always: the row's crash |
| its `parameterTypeSpans` finder | `TypeWellFormedChecker.scala:61`, forced by `numeralTypeWritten` | where the api writes a numeral type, as `NaturalNumeral[\n, r, v\]` in a coercion |
| `assertAfterTypeChecking`'s `outFinder` | `STypesUtil.scala:2374`, run at `StaticChecker.java:277` | always |

Each was met in turn. With the first skipped, the row's program crashes the same way in `STypesUtil$outFinder$1$.walkCases2(STypesUtil.scala:2374)` ← `StaticChecker.checkCompilationUnit(StaticChecker.java:277)`. With the first and the third skipped, `probes/finder/GrammarNumUse.fss` crashes in `TypeWellFormedChecker$finder$1$.walkCases2(TypeWellFormedChecker.scala:61)`; it is a grammar api with an `Id` gap beside `object Wide(z: ZZ)` with a numeral coercion. Wit
~~~~

## [S101] explorations/perf-probes/unboxing-plan/PLAN.md, "5. The team's design: one design in two layers?"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-plan/PLAN.md#5. The team's design: one design in two layers?'`

explorations/perf-probes/unboxing-plan/PLAN.md:172-188, 5258 bytes, cut at 2500.

~~~~
## 5. The team's design: one design in two layers?

**The traces, and what each says.**

- **`compiler/optimization/Unbox.java`** (read). Written by David Chase: created 2009-03-07 (`bce8b45ae9`, 189 lines) and extended 2009-03-11 (`ecd4c41e05`, "Some work on unboxing optimizations"); the later commits that touch it are mechanical (a `StringBuilder` sweep, the copyright notice), and no code calls it (F-129). It is a table of representations by type, not a pass: "Cases for unboxing: 1) primitive. ZZ{8,16,32,64}, RR{32,64}, Boolean 2) singleton (non-generic) object. 3) unboxed fields 4) comprises unboxed", with a bit width and a JVM representation for each (`D` for `RR64`, `V` for a singleton), a tagged encoding for a `comprises` type and a concatenation for "structs". So it covers values and the layout of fields together. It says nothing of generics, of instantiation or of arrays.
- **The loader's stub** (read): `if (false) { // Here will go all the magic expando-stuff. }` in `getClass`. It is in the loader's first commit, 2009-07-29 (`4179cee844`, Chase), before any generic was instantiated ("Generic function instantiation working", 2009-10-15, `68272a9402`). The team's word for instantiating a template is "expand": `readAndExpandGenericThing`, `SAVE_EXPANDED_JAR`, "created by expanding a template" (`Papers/Implementation/MethodMapping.tex:107`), "classloader template expansion" (`Papers/Implementation/TypeMapping.tex:125`). The expansion was then built in `loadClassHoldingLock`, and the stub was left. **Inferred:** the stub is the place first kept for generic instantiation, which is built; nothing read ties it to unboxing or to an instance's layout.
- **The code generator's comment** (read): "when we unbox, this will be type-dependent", at the loads of an object factory's parameters (`CodeGen.java:6045`). The generator's author expected to unbox there, in the generator, at an object's fields.
- **A third trace, which the brief does not name: the bytecode optimizer**, `compiler/asmbytecodeoptimizer/` (read), by Christine Flood, 2010-02 to 2011: about 40 files, 4,450 lines. Its second commit says "First step to multiple optimizations (coercion removal, inlining, unboxing)" (`b54ba0abbd`, 2010-03-12). It reads a compiled jar, inlines the native wrappers, removes pairs of boxing and unboxing calls by abstract interpretation (`DefUseChains.java`, `MethodInsn.isUnBoxingMethod`), and writes the jar into `optimizedbytecode_cache` (`bin/BytecodeOptimize`). `Genera
~~~~

## [S102] explorations/perf-probes/unboxing-sliceH/REPORT.md, "The mechanism: the team's optimizer first, then ASM"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-sliceH/REPORT.md#The mechanism: the team's optimizer first, then ASM'`

explorations/perf-probes/unboxing-sliceH/REPORT.md:88-101, 2054 bytes.

~~~~
### The mechanism: the team's optimizer first, then ASM

The plan's step 3 asks to try the team's `compiler/asmbytecodeoptimizer/` on one class's bytes first. `TeamOptHarness.java` (beside this report, compiled into a scratch folder against the tree's build) runs its steps in the order of `ByteCodeOptimizer.optimize` on the expanded leaf at `RR64` (`FortressLibrary$=fn@3152…⟦FRR64,b0,b1,16,16,16⟧`, from slice 3's `expanded.jar`):

    step AddString: ran
    step CalculateLabels: ran
    ClassFormatError:java.io.FileNotFoundException: default_repository/caches/bytecode_cache/fortress.CompilerBuiltin.jar (No such file or directory)
    step Inlining: java.lang.NullPointerException: Cannot read the array length because "<local4>" is null
    step AbstractInterpretation: java.lang.RuntimeException: pushStack: i = VarInsn:ALOAD opcode = 25 index = 95 newIndex = 0 variable = 9 causes stack overflow
    step DefUseChains: ran
    method apply(…): insns 369 -> 369; values 103, boxed 0, boxed not needed 0; removeUnusedBoxedValues false
    toAsm: java.lang.IllegalArgumentException: Error at instruction 318: Expected an object reference, but found . apply(…)

`Inlining` reads the compiler's prelude jars by a relative path (`Inlining.java:308`, `:310`) and inlines only `fortress/CompilerBuiltin` and `fortress/CompilerLibrary` calls (`Inlining.java:39-45`), none of which the one library's code makes; the abstract interpretation's stack model overflows on the leaf (`AbstractInterpretationContext.java:153`); `DefUseChains.optimize` only marks values, its removal being commented out (`DefUseChains.java:57`, `// changed = removeUnusedBoxedValues(bcmv);`), and called by reflection it removes nothing, since no value was marked boxed; writing the class back through ASM's `CheckClassAdapter` fails. So it does not run on today's class files, after about 20 minutes rather than the half day the plan allows, and **U is written with ASM's tree and analysis jars** (`asm-tree-9.10.1.jar`, `asm-analysis-9.10.1.jar`, on the class path).
~~~~

## [S103] explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md:13-28, 5689 bytes, cut at 2500.

~~~~
## 1. What changed and why

Three rows, each with its test first and its own commit, then a fourth commit for R-470's message.

**R-1436, one substitution (`9c88d1a970`).** `isDynamicallyApplicable` (`scala_src/useful/STypesUtil.scala:1341`) instantiated an overloading's own static parameters at the call's own static arguments and then its type's lifted parameters at the receiver's, by name, in two passes, so an own argument named like a lifted parameter (`e := r` beside `Bx`'s `r`) was replaced again, the instantiated domain no longer lay above the call's, the call kept no overloading, and the code generator named a template of the calling component that no jar holds. It now makes one call, `staticInstantiationLiftedAndUnlifted` (`:730`), which pairs each list with its own parameters as `staticInstantiation` does and replaces both in one pass; the replacement is factored out of `staticInstantiation` as `replaceStaticParams` (`:747`). This is the probe's patch, applied unchanged (fork C1). Test: `compiler_tests/GenericObjectFunctionalMethodCompiled` gains `glueAt` and `productAt`, each call's static argument `e` named `r`, asserting 3 and 13; I dropped the probe's second comment line, so that the file keeps one comment line.

**R-1458, the method's own parameters renamed apart (`ef349c1fe0`).** `inferLiftedStaticParams` (`:1259`) solves the receiver's static arguments and `inferStaticParamsHelper` (`:1126`) puts them, in its step 7, into the method's arrow, which still binds the method's own static parameters; a receiver's argument named like one of them (`p := e` for `glue[\nat e\]` called in `glueAt[\nat e, nat m\]`) was captured, and the checker refused the call, '[\nat e\](Bx[\p,r\], Bx[\r,e\])->Bx[\p,e\] is not applicable to an argument of type (Bx[\e,m\], Bx[\m,4\])'. `inferStaticParamsHelper` now takes `renameApart` (default false); where it is set, a parameter left uninferred whose name a solved argument mentions is renamed to a fresh name first, at its binder and at each occurrence (`renameStaticParamsApart`, `:1216`, as `instantiateMethodApart` renames a dotted method's own parameters, `:2227`). `inferLiftedStaticParams` sets it (`:1283`). Test: `compiler_tests/GenericFunctionalMethodReceiverArgOwnName` (compile, link, run), the probe's `XXX` program under a plain name; walk runs it, 'PASS', rc 0.

**R-470, a written static argument against its bounds (`f4be6a26b6`, `8d32d70a88`).** The `FunctionalRef` case of the checker (`scala_src/typechecker/
~~~~

## [S104] explorations/compile-ladder/rung-checker-static-name-capture/SKEPTIC.md, "3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-static-name-capture/SKEPTIC.md#3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)'`

explorations/compile-ladder/rung-checker-static-name-capture/SKEPTIC.md:50-89, 5822 bytes, cut at 2500.

~~~~
## 3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)

`SkOwnWrittenR` is R-1436's capture at its written form: the `FunctionalRef` case put the written argument `r` into the method's arrow, which still binds `Bx`'s lifted `r`, and the receiver's inference then replaced both:

    $ cd .../skeptic/progs && bin/fortress compile SkOwnWrittenR.fss          (the worker's head, and the old code alike)
        Could not check call to function glue
        - [\r\](Bx[\p,r\], Bx[\r,r\])->Bx[\p,r\] is not applicable to an argument of type (Bx[\k,m\], Bx[\m,r\]).

Walk prints `r 3`. R-1436's claim, "a call whose own static argument names one of the type's static parameters" (`explorations/fortress-gap-ledger.md:1438`), holds the written argument, so the row could not close on the worker's head.

Ways: (a) at the `FunctionalRef` case, rename the type's lifted parameters apart from the written arguments before the instantiation, with the rung's `renameStaticParamsApart`, as R-1458 renames the own ones; (b) the same inside `staticInstantiation` for every caller, which reaches nine callers that put in no written argument; (c) keep the written arguments and instantiate them with the lifted ones in one substitution after the receiver's inference, as `isDynamicallyApplicable` now does, which restructures the call's check; (d) (a) renaming every parameter, the own ones too, which renames at every generic call that writes a caller's parameter of the same name, as `n[\T\](s)` in `n[\T ...\]`. Taken: (a), `Functionals.scala:2268-2272`, with `renameStaticParamsApart` given an argument that selects the parameters it renames (`STypesUtil.scala:1216-1217`, `:1231`).

The first build of (a) stayed red, 'Must satisfy FAIL or fail should not appear in output link', with the arrow '[\r\](Bx[\p,r\], Bx[\r,e\])->Bx[\p,e\]': `NF.makeStaticParam(sp, name, extendsClause)` makes a parameter that is not lifted and has no lower bounds (`ProjectFortress/src/com/sun/fortress/nodes_util/NodeFactory.java:2004-2009`; `lifted` defaults to false, `ProjectFortress/astgen/Fortress.ast:1545-1552`), so the renamed `r$1` was paired with the written argument as an own parameter. The renamed binder is now a copy of the parameter with its new name (`STypesUtil.scala:1248-1249`), which keeps its lifted flag and its lower bounds. Keeping a renamed own parameter's lower bounds, which R-1458's renaming dropped, is read in the code: no program of mine has a clashing own parameter with a low
~~~~

## [S105] explorations/cc64-stress/REPORT.md, "2. What CC64 had to extend, per container"

`facts-extract.sh 'doc:explorations/cc64-stress/REPORT.md#2. What CC64 had to extend, per container'`

explorations/cc64-stress/REPORT.md:37-101, 5908 bytes, cut at 2500.

~~~~
## 2. What CC64 had to extend, per container

Setup of every run: the lines of the skill's build-and-caches part (JDK 25, `FORTRESS_THREADS=1`, `TMPDIR` and `-Djava.io.tmpdir` at `tmp/`), run from this folder; compiled runs with `FORTRESS_LIBRARY=one`, whose `default_repository/caches-one` held the fourteen components' jars of the current build (stamps equal).

| container | walk | compiled, one library |
|---|---|---|
| `array[\CC64\](h, w)` (plain `Array[\E,(ZZ32,ZZ32)\]`) | nothing | nothing |
| `array1[\CC64,n\]()` (`Array1`) | nothing | nothing |
| `array2[\CC64,m,n\]()` (`Array2`) | nothing | nothing |
| `vector[\CC64,n\]()` (`Vector`) | nothing checked (see below) | `Number` and `MultiplicativeRing[\CC64\]` |
| `matrix[\CC64,m,n\]()` (`Matrix`) | nothing checked | `Number` and `MultiplicativeRing[\CC64\]` |

So the plain arrays ask nothing: the stored form's CC64 is the same bare `value object` as the arithmetic form's, with no `extends`. `array1` and `array2` at CC64 give plain arrays (their `typecase` builds a vector or matrix only at the eight number types, F-229), which is what lets them take a CC64 that is no ring.

For `Vector` and `Matrix`, the compiled checker's refusals, verbatim (`FORTRESS_LIBRARY=one ../../../bin/fortress compile P.fss`, exit 255):

CC64 extending nothing (`probes/VectorBare.fss`):

    VectorBare.fss:10:7-21:
        Ill-formed call of vector:
        The static argument CC64 does not satisfy the corresponding bound Number.
    VectorBare.fss:14:7-21:
        Ill-formed type: Vector[\CC64,4\]
        The static argument CC64 does not satisfy the corresponding bound MultiplicativeRing[\CC64\].
    VectorBare.fss:14:7-21:
        Ill-formed type: Vector[\CC64,4\]
        The static argument CC64 does not satisfy the corresponding bound Number.
    File VectorBare.fss has 3 errors.

`extends Number` (`probes/VectorNumber.fss`):

    VectorNumber.fss:10:7-21:
        Ill-formed call of vector:
        The static argument CC64 does not satisfy the corresponding bound MultiplicativeRing[\CC64\].
    ...
    File VectorNumber.fss has 2 errors.

`extends MultiplicativeRing[\CC64\]` (`probes/VectorRing.fss`):

    VectorRing.fss:23:7-21:
        Ill-formed call of vector:
        The static argument CC64 does not satisfy the corresponding bound Number.
    ...
    File VectorRing.fss has 2 errors.

`matrix` alone, CC64 extending nothing (`probes/MatrixBare.fss`):

    MatrixBare.fss:8:7-24:
        Ill-formed call of matrix:
    
~~~~

## [S106] explorations/perf-probes/sized-bounds/REPORT.md, "Where `offset` runs"

`facts-extract.sh 'doc:explorations/perf-probes/sized-bounds/REPORT.md#Where `offset` runs'`

explorations/perf-probes/sized-bounds/REPORT.md:43-54, 1107 bytes.

~~~~
### Where `offset` runs

`run.sh … <variant>cnt` counts each call at the entry of every trait's `offset` (the springboards' static `offset`, through the hook after the expansion) and samples the callers' frames one call in 97; `sites.py` gives the calls a step, the long run less the short one (`offset-sites-c5.txt`, `offset-sites-c4.txt`):

    c5: offset: 114489 calls a step            c4: offset: 39785 calls a step
       49140  42.9 %  ArrayAlgebra:61  read  rank 2      12174  30.6 %  FlatArrays:25   read  rank 1
       17843  15.6 %  ArrayAlgebra:16  read  rank 1       8381  21.1 %  FlatArrays:24   read  rank 1
       11441  10.0 %  ArrayAlgebra:41  read  rank 1       4195  10.5 %  FlatArrays:30   read  rank 1
        8390   7.3 %  ArrayAlgebra:20  read  rank 1       4190  10.5 %  FlatArrays:173  write rank 1
        5786   5.1 %  ArrayAlgebra:87  read  rank 2       4190  10.5 %  FlatArrays:173  read  rank 2

Over 99 % of the calls are at lines of the two vocabularies; no site is a line of the library or a model line. Under N, C5 makes 104,169 calls a step (`offset-sites-c5-LvN.txt`).
~~~~

## [S107] explorations/perf-probes/offset-cost/REPORT.md, "2. Why the rank-2 check costs: the evidence, by kind"

`facts-extract.sh 'doc:explorations/perf-probes/offset-cost/REPORT.md#2. Why the rank-2 check costs: the evidence, by kind'`

explorations/perf-probes/offset-cost/REPORT.md:22-72, 6466 bytes, cut at 2500.

~~~~
## 2. Why the rank-2 check costs: the evidence, by kind

### 2.1 The bytecode (read; `bytecode.txt`)

`javap -c -p` of the floor's one library (`fortress.FortressLibrary.jar`, the templates' `DefaultTraitMethods`) and of C5's `ArrayAlgebra.jar`:

- **Rank 2** (`Array2`'s `offset`, `FortressLibrary.fss:2946-2953`): 198 bytes in the template, 214 in an instance (the JIT log). It makes a tuple of its two parameters (a tuple parameter is one JVM parameter an element, F-378) and takes it apart (`e1`, `e2`), subtracts through the dispatching `-` (`intOverflowingSub` and a box), makes the literal `0` twice (`FZZ32.make(0)`), and for each index calls `"\^="` (`<=`), `"\^"` (`<`), `AND`, `"prefix NOT"`, each on boxes answering `FBoolean`, then `getValue`, `ifeq`; it ends with a new tuple. Rank 1 (`:2633-2637`): 78 bytes in the template, 86 in an instance, one chain.
- **The comparisons are library calls on boxes**: `ZZ32`'s `<` is the helper `intLT`, its `<=` is `NOT (b < self)` (`:880-884`); `NOT` and `AND` are Fortress functions on `Boolean` (`:5011`, `:5014`). Every Boolean result is made by `FBoolean.make`, which calls the library's `Boolean` class's `make` through a `MethodHandle` (`FBoolean.java:20-22`); `FZZ32.make` does the same for `ZZ32`.
- **The site** (`ArrayAlgebra.fss:61`, `fn@61`'s `apply`, the body of `for l ← seq(0#c)` in the block product): two `invokeinterface Matrix."\=_{_}"(FZZ32,FZZ32)`, `DIV`, `juxtaposition`, `+` on boxes, and the transaction test of the cell `s` before its read and write. From there the rank-2 subscript runs through `Matrix."\=_{_}"` (makes the index tuple), `ReadableArray`'s `opr[i:I]:E = get(offset(i))` (`:2393`), `Matrix`'s `offset` (takes the tuple apart) and `Array2`'s `offset` (makes it again): six calls before the check's own.

### 2.2 C2's decisions (`-XX:+LogCompilation`, one run of 100 steps a variant, C5; `jit/`)

`lcsum.py` gives one line a C2 compile; on N:

    $ lcsum.py lc-c5-LvN.log '^ArrayAlgebra'      (jit/c5-LvN-sites.txt)
    ArrayAlgebra$=fn@61!30-43⟦16,4,4,16⟧ apply [compile 3748, nmethod 4568 B]: inlined 919, offset 6, makes {'ConcreteTuple': 8, 'FZZ32': 24, 'FBoolean': 26}; not inlined: 13: 4x <init> (inlining too deep); 2x FBoolean::make (NodeCountInliningCutoff); 2x castTo (NodeCountInliningCutoff); 1x ConcreteTuple::make (NodeCountInliningCutoff); 1x get (...); 1x juxtaposition (...); 1x + (...); 1x inATransaction (...)
    $ lcsum.py lc-c5-LvNO.log '^ArrayAlgebra'     (jit/c5-LvNO-sites.tx
~~~~

## [S108] explorations/perf-probes/sized-bounds/REPORT.md, "The numbers"

`facts-extract.sh 'doc:explorations/perf-probes/sized-bounds/REPORT.md#The numbers'`

explorations/perf-probes/sized-bounds/REPORT.md:79-91, 1996 bytes.

~~~~
### The numbers

| pair | C4, 1 thread | C4, 4 threads | C5, 1 thread | C5, 4 threads |
|---|---|---|---|---|
| on the floor, the upper bound: (F1, O) − F1 | +0.31 (+2.2 %) [3; +0.25 to +1.05; all +] | −1.18 (−5.9 %) [3; all −] | −0.06 (−0.4 %) [3; −2.22 to +0.21; mixed] | +1.52 (+10.0 %) [3; mixed] |
| on the floor, the proven sites: (F1, G) − F1 | +1.04 (+7.5 %) [3; +0.12 to +1.90; all +] | −1.35 (−6.8 %) [3; all −] | −0.44 (−3.2 %) [3; −0.92 to −0.19; all −] | +0.16 (+1.0 %) [3; mixed] |
| **on N, the upper bound: (N, O) − N** | −0.10 (−2.1 %) [7; −0.41 to +0.10; mixed] | −0.42 (−7.2 %) [7; mixed] | **−0.98 (−16.9 %)** [7; −1.78 to −0.20; all −] | −0.64 (−9.0 %) [7; mixed] |
| **on N, the proven sites: (N, G) − N** | −0.12 (−2.7 %) [7; −0.55 to +0.05; mixed] | −0.55 (−9.5 %) [7; mixed] | **−1.12 (−19.4 %)** [7; −1.64 to −0.46; all −] | −1.05 (−14.9 %) [7; mixed] |
| on N with the stamped kernels: (N, k, G) − (N, k) | +0.00 [7; mixed] | −0.18 (−3.5 %) [7; mixed] | −0.90 (−16.0 %) [7; −1.54 to +1.33; mixed] | −0.65 (−9.3 %) [7; all −] |

- **The gain is in the step, not in Adam.** By the step alone, C5 on N: −0.90 ms (O) and −1.03 ms (G), every round, 24 and 28 % of a 3.7 ms step; by Adam alone −0.02 and +0.10 ms, mixed (`times-summary.txt`). Adam's sites are rank 1 (`:16`, `:20`, 26,000 calls a step, all of class B, all gone under G), and they cost nothing measurable.
- So the cost is the rank-2 `offset`: about 67,600 calls a step in C5 and about 7,200 in C4, which is why C4 shows nothing. One millisecond over 67,600 calls is about 15 ns a call. O and G gain alike though G removes only half of the rank-2 calls; the cause was not looked for (no inlining log taken): section 8.
- On the floor the same millisecond is 7 % of the step and inside the rounds' spread; C4's +1.04 ms under G (three rounds, one sign) has no explanation here and is not repeated on N.
~~~~

## [S109] explorations/reviews/representation-design-types-2026-12-22.md, "4.1 Corrections of the documents"

`facts-extract.sh 'doc:explorations/reviews/representation-design-types-2026-12-22.md#4.1 Corrections of the documents'`

explorations/reviews/representation-design-types-2026-12-22.md:55-69, 5080 bytes, cut at 2500.

~~~~
### 4.1 Corrections of the documents

Each is made in place. What the record gives is cited; where the choice is mine, section 7 lists it.

1. **The four small integer types get rows, and their value travels as an `int`.** D1:76 parked them. P-196 and the landed types end that. The tree already settles how they travel: the payload classes, the helpers and the numeral constants all take the `int` of the value (F-571; `runtimeValues/FNN8.java`; `CodeGen.java:5839-5848`). A form that travelled as a JVM `byte`, which the inventory left open, would have found no helper at its descriptor, so each of their operations would have stayed boxed by D1's own rule (D1:358).
2. **The sign rule belongs to the kind of a slot, not to the type's row.** The inventory put the mask `& 0xFF` in `NN8`'s row. But a value object's layout is a list of kinds, and so are its record, its fields and its array. `Byte(b: NN8)` and a type over `ZZ8` would both have been "one `byte`". So there are four new kinds: signed and unsigned `byte`, `short`, and `char` for `NN16`, whose load needs no mask (F-544). A kind says how a slot travels and how it is stored.
3. **The shape of a row.** A row is now a list of kinds and may read a size or a boolean. That fits the words and the 128-bit integers without a rebuild. C1 writes the shape and builds none of them. The type chooses its box, so a quantity can keep its unit and stay apart from another unit under `SEQV` (P-168). A type wider than 255 words has no layout, since no JVM method could take it as a parameter.
4. **When the loader's pass runs.** D2:36 ran it only where a *type* argument has a layout. A class such as `f⟦6⟧`, made from `f[\nat b\](w: Word[\b\])`, has a size alone, and its size completes the layout of `Word[\6\]`. The same holds for the typed index `At[\nat n\](i: ZZ32)` of rung F8i-a, so the fault was not only the words'. The pass now runs where a static argument, a size among them, completes a layout.
5. **An array whose element has several slots.** D2:178 let Java's overloading pick a hand-written helper "with a carrier where `E` has several". The carrier's class is made at run time, and the layout can be a program's, so no hand-written method can take it. By the same paragraph such a call "keeps the boxed path", against P-192. The loader now writes one accessor class for each such layout, beside its carrier. It is part of the store's helpers, so the seam of P-193 stays one place.
6. **A value type from another component.** D
~~~~

## [S110] explorations/reviews/representation-design-types-2026-12-22.md, "5. The corrections made"

`facts-extract.sh 'doc:explorations/reviews/representation-design-types-2026-12-22.md#5. The corrections made'`

explorations/reviews/representation-design-types-2026-12-22.md:105-113, 1204 bytes.

~~~~
## 5. The corrections made

| document | what changed |
|---|---|
| D1, the table | sections 2.1 (twelve rows, nine kinds, the shape of a row), 2.2, 2.3 (`BinaryWord`, `LinearSequence`, the cap), 2.5 (twelve places, one compile, another component's types), 4.1 (names), 4.6 and 4.7 (stored and travelling forms), 4.9 and 4.11 (default bodies; inherited bodies), 5 (transfer helpers, another component's operations), the rungs, the risks. The list of open questions in section 11 repeated the table of section 1, so it is now a pointer |
| D2, the loader's pass | sections 2.1, 2.2 and 2.5 (when the pass runs), 3.4 (entries that the template already has), 4.1 and 4.3 (four stores, the accessor class), 4.4 (`HeapSequence`), 5 (frames at version 69), 6 (test values above 127 and 32,767) |
| D3, the stores | sections 0, 2.1 and 2.3 (kinds and four store classes), 3.2 and 3.5 (bits and cells), 4.1 and 4.4, 5.3 (the packed `long`), 1, 9 and 10 (what waits) |
| D4, the memory rules | M3, A2 and the head of section 4 |
| the rung table | the four landed rungs marked; C1, S1, C2a, K5, L1, NC, C8, L4a and L4b; the rows that await A1 say so again; a new later row, W1; the totals, which had left out NC |
~~~~

## [S111] explorations/reviews/compiler-architecture-review-2026-12-14.md, "1.1 A type's JVM representation and its box: 11 places"

`facts-extract.sh 'doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#1.1 A type's JVM representation and its box: 11 places'`

explorations/reviews/compiler-architecture-review-2026-12-14.md:30-69, 3853 bytes, cut at 2500.

~~~~
### 1.1 A type's JVM representation and its box: 11 places

These are F-519's five places:

1. `compiler/optimization/Unbox.java:19-250`. This code is dead.
2. `NamingCzar.payloadObjects` (`compiler/NamingCzar.java:638-656`).
3. `NamingCzar.specialFortressDescriptors` and `specialFortressTypes` (`:557-626`).
4. `FortressMethodAdapter.initializeTables` (`compiler/nativeInterface/FortressMethodAdapter.java:170-199`).
5. `NumeralCoercionFold.REPRESENTATION` (`compiler/codegen/NumeralCoercionFold.java:61-71`), with its api-name set `LIBRARY_APIS` at `:57-58`.

These six places are not among F-519's five:

6. **The run time's own copy:** `runtimeSystem/Naming.java:276-323`, `specialFortressDescriptors` and `specialFortressTypes` keyed by strings. They are read by the loader: `Naming.javaDescForTaggedFortressType` (`:369-377`), `InstantiationMap.java:388` and `InstantiatingClassloader.java:2428`, `:2472`, `:2525`. NamingCzar's comment says so: "This code is duplicated, mostly, in runtime Naming.java" (`NamingCzar.java:589-591`). **The two copies already differ in content:**
   - NamingCzar enters the prelude's `NN32`, `NN64`, `ZZ32Vector` and `StringVector` (`:600-606`). The run-time copy has no `CompilerBuiltin$NN32` or `$NN64` row.
   - The run-time copy has `CompilerBuiltin$Vector`, which NamingCzar lacks (`Naming.java:294-306`).
   - No run shows an effect.
7. **The numeral emitters.** These are chains on the type's bare name:
   - `CodeGen.forIntLiteralExpr` (`compiler/codegen/CodeGen.java:5841-5901`) and `forFloatLiteralExpr` (`:3234-3261`) compare `"ZZ32"`, `"NN32"` and the others.
   - The name comes from `numeralTarget` (`:5792-5799`), which reads `getText()` and ignores the api.
   - The box classes come from NamingCzar's constant pairs `internalFortressXX` and `descFortressXX` (`NamingCzar.java:193-227`, 13 types × 2).
8. **`CodeGen.NUMBER_CONVERSIONS`** (`:9864-9872`): from a type name to the `FZZ` getter and the payload descriptor, used by `convertNumber` (`:9881-9896`).
9. **The literal and condition boxes**, written inline:
   - `Boolean` `make` (`forBooleanLiteralExpr`, `:5913`) and `getValue()Z` (`forIf` `:5761`, `forWhile` `:8415`);
   - `Char` (`forCharLiteralExpr`, `:7092`);
   - `JavaString` (`:7103`);
   - void (`pushVoid` `:8392`, `forTypecase` `:3501`);
   - a size's `ZZ32` (`emitVarargsArray`, `:9410`).
   In all, 33 uses of the box-class constants outside NamingCzar.
10. **The loader's size box:** `MethodInstantiater.visitMethodInsn` (
~~~~

## [S112] explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md, "3. The byte oracle"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md#3. The byte oracle'`

explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md:115-148, 2738 bytes, cut at 2500.

~~~~
## 3. The byte oracle

The oracle of the architecture review, section 3.1, run by `oracle/oracle.sh <side> <tree> <work-dir>`
beside this report, with the review's `jarcmp.py` and the negative control's `negctl.py` there
(committed by the skeptic); `<tree>` is the base build on the base side and this worktree on the
head side, so that each side compiles its own tree's library (SKEPTIC.md, "The byte oracle"):
for each side every cache in a folder of its own that starts empty, so both compile cold; the
base side runs the batch's base build through `old-fortress.sh`, the head side this worktree's
`bin/fortress` at dd28658a3a. Each side: the library order's five prelude components;
`FORTRESS_LIBRARY=one ... junit ProjectFortress/one_library_tests/OneLibraryComponents.test`;
`CC64Mandelbrot` and `CC64MandelbrotStored` compiled cold against a copy of that folder; the three
quick checks laid out as `mg-compiled.sh` lays them out (fixed folder names). The two stress
programs and the three quick checks ran at `FORTRESS_THREADS=1` with
`-Dfortress.bytecodes.expanded.directory=<dir>` and `-Xlog:verification=info:file=<file>`.

- Paths: no compared file holds a tree's path (a check of every jar's class bytes and every
  wrapper class for `/home/user`: "base: 243 jars and class files, 0 hold /home/user", the same
  for head), since each class's SourceFile is the source's base name (F-354). No replacement
  was needed, so neither of the brief's two ways was used.
- Each side printed `OK (14 tests)` for the one library, a PASS line for each stress program
  and an `-- ALL PASS` line for each quick check; `Fail over lines: 0`, `VerifyError lines: 0`.
- `python3 -I jarcmp.py base head` (the review's appendix, verbatim):
  `TOTAL jars 243, entries 32835, classes 25548, jars differing 0`, exit 0. By part: the
  prelude's five jars, 583 entries, 476 classes; the one library's fourteen, 3,321 entries,
  2,196 classes; 17 to 19 native wrappers per folder; the stamped `expanded.jar`s 314
  (CC64Mandelbrot), 887 (CC64MandelbrotStored), 3,380, 3,628 and 2,763 classes (the three quick
  checks), each `same`. RangeInternals' 271 classes are among the compared (`same RangeInternals.jar: 291 entries (271 classes)`).
- The Fail over lists: both empty (`cat <side>/verif/*.verif | grep -c 'Fail over'`: 0 and 0).
- Negative control: `negctl.py` copied the head's CC64MandelbrotStored `expanded.jar` with one
  bit flipped in its first class; `jarcmp.py neg/a neg/b` printed
  `DIFFER expande
~~~~

## [S113] explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md:11-19, 2449 bytes.

~~~~
## What changed and why

The rung applies `explorations/perf-probes/frames-probe/rung-f.patch` whole, in one commit (`005e9577aa`), and changes nothing in it. Its three steps (the finish-up's "What it holds", `explorations/perf-probes/frames-probe/REPORT.md:317-336`):

1. **The frames fix** (R-1477; P-199's precondition). `ManglingClassWriter.visit` hands the class under construction to its writer (`noteThis`, `compiler/codegen/ManglingClassWriter.java:230-234`, called at `:358`), and the join reads that class's header from there.
2. **The no-load registry** (P-200). `FortressClassWriter.getCommonSuperClass` (`ManglingClassWriter.java:269-288`) answers every join by ASM's rule over headers and loads no class: the class under construction; `WRITTEN`, every class that a writer of the JVM has begun; the class's file from the jar being written (`PENDING`), the bytecode cache's jar of its component, or the class path (`header`, `:148-161`; `classFile`, `:127-145`); and for a stamped name, the template's header put through the loader's `Instantiater` with the code skipped (`stampedHeader`, `:169-196`). ASM's loading answer and its fall-back to `java/lang/Object` are deleted. At compile, `CodeGenClassWriter` holds a jar's classes and translation files until the root writer closes the jar, then writes each class with its frames computed again (`compiler/codegen/CodeGenClassWriter.java:56-76`, `:169`, `:173-187`, `:199`; `recomputeFrames`, `ManglingClassWriter.java:199-205`).
3. **The raise** (P-199; R-1531; P-176). `JVM_BYTECODE_VERSION = Opcodes.V25`, 69 (`runtimeSystem/InstantiatingClassloader.java:78`), the one constant that the code generator and the loader write; each numeral place keeps its `static final` field, written in `<clinit>` alone (`compiler/codegen/CodeGen.java:9814-9822`), its value made into a private field `numeral$early$k` by the place's method (`:9828-9855`, the field named at `:9642` and declared at `:9834`), so that a place is still one value, made once. `topLevelName` and `genericTemplateName(String, char, char, ArrayList)` are made `public static` for the registry (`InstantiatingClassloader.java:223`, `:574`).

Why: P-199 raises every class to 69 once the frames fix has removed the fall-backs; P-200 puts the registry in place of ASM's loading right after the frames fix; P-176's one value per place holds under way (ii), which the batch's fork X5 takes over way (i), the field made not final.
~~~~

## [S114] explorations/perf-probes/frames-probe/REPORT.md, "The patch, finished"

`facts-extract.sh 'doc:explorations/perf-probes/frames-probe/REPORT.md#The patch, finished'`

explorations/perf-probes/frames-probe/REPORT.md:313-450, 22697 bytes, cut at 2500.

~~~~
## The patch, finished

Climb batch 42's rung F (its section "F. Stack-map frames without the fall-back", `explorations/coordinator/CLIMB-BATCH-42.md`) applies `rung-f.patch`, beside this report, to the batch's base `059a990bb5` and lands it. This section is what the patch holds, its tests, what ran on its last code state, and what it leaves to the rung. It was finished in the scratch worktree `/home/user/fortress-rungf`, seeded detached from the base build `/home/user/fortress-base42` at `059a990bb5` (`seed-worktree.sh ... - 059a990bb5`, 5 s), and removed after. Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. The machine: 4 CPUs, Intel(R) Xeon(R) Processor @ 2.10GHz, family 6 model 207, boot 2026-12-18T10:00Z, JDK 25.0.5.1; another agent's builds and runs (`/home/user/fortress-wordprobe`) shared it from 12:45 UTC, so no time below is a timing.

### What it holds

`git apply --check rung-f.patch` on `059a990bb5` passes; `git diff --numstat 059a990bb5` of the finished tree:

| file | added | removed | what |
|---|---|---|---|
| `compiler/codegen/ManglingClassWriter.java` | 248 | 17 | the frames fix and the registry; ASM's loading removed (code +186 −5, comments +43 −11, blank +19 −1) |
| `compiler/codegen/CodeGenClassWriter.java` | 32 | 2 | a jar's files held until it closes, each class's frames computed again then |
| `compiler/codegen/CodeGen.java` | 18 | 9 | way (ii) of the numeral places, `raise-69/raise-69-ii.patch`'s `CodeGen.java` hunks unchanged (code +8 −4) |
| `runtimeSystem/InstantiatingClassloader.java` | 3 | 3 | `JVM_BYTECODE_VERSION` to `Opcodes.V25` (69); `topLevelName` and `genericTemplateName(String, char, char, ArrayList)` made `public static` for the registry |
| `compiler/codegen/StackMapJoinJUTest.java` (new) | 161 | 0 | the two tests |
| total | 462 | 31 | |

The three steps of the section, in the code:

1. **The frames fix** (R-1477; F-536). `ManglingClassWriter.visit` hands the class under construction, its mangled name, access, superclass and interfaces, to its `FortressClassWriter` (`noteThis`), and `getCommonSuperClass` reads that class from there: it is the registry's first source.
2. **The no-load registry** (P-200; F-537). `FortressClassWriter.getCommonSuperClass` answers every join by ASM's rule over class headers and loads no class; ASM's own answer, `super.getCommonSuperClass`, which loaded both classes, and its fall-back to `java/lang/Object` on a failed load, are gone. A header comes 
~~~~

## [S115] explorations/perf-probes/frames-probe/raise-69/REPORT.md, "4. The version boundary: 51 and 52 pass, 53 fails"

`facts-extract.sh 'doc:explorations/perf-probes/frames-probe/raise-69/REPORT.md#4. The version boundary: 51 and 52 pass, 53 fails'`

explorations/perf-probes/frames-probe/raise-69/REPORT.md:88-102, 1978 bytes.

~~~~
## 4. The version boundary: 51 and 52 pass, 53 fails

Round 1's tree, the numeral fields final as the base writes them, the constant set in turn; each version a build, the library order, and two tests of round 1's failures (each a compile and a run step):

    $ ONE_JVM=1 .../climb-batch-N/merged-tests/junit.sh <V>-comp ProjectFortress/compiler_tests \
          RadixPointLeadingZerosCompiled.test NumeralCoercionGenericTypeCompiled.test
    V1_7 (51):  CompilerBuiltin.jar {(51, 0): 241}   OK (4 tests)                     IllegalAccessError lines: 0
    V1_8 (52):  CompilerBuiltin.jar {(52, 0): 241}   OK (4 tests)                     IllegalAccessError lines: 0
    V9   (53):  CompilerBuiltin.jar {(53, 0): 241}   Tests run: 4, Failures: 2        IllegalAccessError lines: 2
    $ ONE_JVM=1 .../junit.sh V9-lib ProjectFortress/library_tests NumeralFoldFloats.test Pattern.test      # at 53
                                                     Tests run: 11, Failures: 4       4 x fortress.CompilerBuiltin.\=numeral\%coercion\%0

At 53 the two compiler tests die on their own places' fields, which their `<clinit>` fills first; the library tests at 53 die on `CompilerBuiltin`'s. At 51 and 52 both programs ran to their end, which initializes `CompilerBuiltin` and writes its place (inferred: round 1's 751 deaths show that every prelude program runs that write). The frames probe's own runs at 51, on the code of `b8fccfd90d`, agree: the one-library track and `testQuick` passed there (F-536; `frames-probe/REPORT.md`, section 3.5). So this failure is a rule of version 53, the JVM's of JDK 9, and not of the frames.

The other rules above 51 that the dossier names showed nothing: no class failed at 52 or 69 for its interface methods (`verifier-class-version-dossier-2026-12-14.md`, section 5.4; inferred: the code generator writes no interface method with a body, which version 50 allows none of), and the code generator writes no `jsr` or `ret` (the dossier's grep).
~~~~

## [S116] explorations/reviews/verifier-class-version-dossier-2026-12-14.md, "3.2 The mechanics"

`facts-extract.sh 'doc:explorations/reviews/verifier-class-version-dossier-2026-12-14.md#3.2 The mechanics'`

explorations/reviews/verifier-class-version-dossier-2026-12-14.md:118-125, 2599 bytes, cut at 2500.

~~~~
### 3.2 The mechanics (`reviews/valhalla-state-2026-12-14.md` §5)

- Every class measured is 50.0 and carries `StackMapTable` attributes: 894 stamped (232 with tables), 1,575 of `FortressLibrary`'s jar (456), 64 of the program's (5) (§5.1).
- The verifier's log: 1,078 classes verified; 559 stamped, none failed over; "Fail over class verification to old verifier for:" `fortress.FortressLibrary$ZZ`, `$ZZ32`, `$RR64`, `$ZZ64`, `$NN64`, `fortress.FortressBuiltin$NN32`, `$RR32` (§5.2).
- At 51, in a scratch copy of the caches: `VerifyError: Bad return type` at `FortressLibrary$ZZ32.|_|☞0♙()…FZZ32; @22: areturn`, "Type 'java/lang/Object' (current frame, stack[0]) is not assignable to 'com/sun/fortress/compiler/runtimeValues/FZZ32'". The absolute value's two branches push `this` (`ZZ32`) and `prefix -`'s `FZZ32`; their join is `FZZ32`; the frame says `Object` (§5.2).
- **The cause** (read in source): ASM computes frames and asks the writer for the common superclass of two types. ASM's default loads both classes (`asm-9.10.1-sources.jar`, `ClassWriter.java:1056-1084`) and throws for one it cannot load. `FortressClassWriter` catches that and answers `Naming.javaObject` (`compiler/codegen/ManglingClassWriter.java:38-57`), with the team's comment: "This returns java.lang.Object as the CommonSuperClass of anything involving an interface type. Since all Fortress traits correspond to interface types, we ought to be able to do the same. That said, it still feels wrong."
- **Why ZZ32 cannot be loaded there** (inferred from the class names): the class under construction is `fortress/FortressLibrary$ZZ32` itself, which `javap` shows "extends com.sun.fortress.compiler.runtimeValues.FZZ32" (the cached `default_repository/caches-one/bytecode_cache/fortress.FortressLibrary.jar`). ASM's own documentation names this case: the method can be overridden "to take into account the class that is currently being generated by this ClassWriter, which can of course not be loaded since it is under construction" (`ClassWriter.java:1043-1049`).
- **The rule at version 50** (JVMS SE 25 §4.10.1, read on docs.oracle.com today): "If, and only if, a class file's version number equals 50.0, then if the type checking fails, a Java Virtual Machine implementation may choose to attempt to perform verification by type inference". JDK 25 has no switch to turn the fallback off: `java -XX:-FailOverToOldVerifier -version` answers "Unrecognized VM option 'FailOverToOldVerifier'" (run here, JDK 25.
~~~~

## [S117] explorations/compile-ladder/rung-size-conditions-step-one/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-size-conditions-step-one/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-size-conditions-step-one/REPORT.md:13-28, 2056 bytes.

~~~~
## 1. What changed and why

Each step is its own commit, in the section's order:

| commit | step |
|---|---|
| `95828a0eba` | 1. The patch, whole: 63 paths, +1104/-89 (`git diff --stat cc98657cc4 95828a0eba`) |
| `ed287d8ef6` | 2. The guard's test alone, `ProjectFortress/tests/SizeConditionFunctionalMethodUnformedWalk.fss` (`git apply --include`) |
| `e6e2d7ab2c` | 3. The two parsers generated again by `ant compileAll` from the patch's `.rats` files, +109/-3 each, which the toolchain's rule commits (generated sources are committed) |
| `6d49b3be00` | 4. The guard: `MethodClosure.adjustParameterList` leaves an empty parameter list alone (`interpreter/evaluator/values/MethodClosure.java:58`) |
| `6ca846a0ac`, `51868e6a2c` | 5. The specification's text in the revision form |
| `d50e349681` | The gate's step 7 list: five walk programs that pass compiled |

What the patch does is the probe's report, "What was built" (`explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md:13-58`): one evaluator, `nodes_util/SizeConditions.java`, that the checker and walk call; the checker decides a condition at a call, at a type's use and at every coercion, an open condition at a call or coercion met only where a clause around states it alike; walk decides at each instance and leaves a member unformed where its condition fails; the code generator tags a `nat` parameter `nat` and writes a trait's or object's comparisons into the template's translation data, from which the class loader refuses an instance whose size is outside its kind or whose condition fails; the parser takes `<=`, `>=` and a bracketed exponent.

The guard: the patch's `FunctionClosure.finishInitializing` gives an unformed member an empty parameter list (`setParamsAndReturnType(emptyList, Bottom)`), `NonPrimitive.setParams` calls `adjustParameterList`, and for a functional method `MethodClosure.adjustParameterList` removed `self`'s index from the empty list: walk stopped at load where an object inherits a functional method whose condition fails at its instance.
~~~~

## [S118] explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md, "What was built"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md#What was built'`

explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md:13-58, 8848 bytes, cut at 2500.

~~~~
## What was built

Every place is in `ProjectFortress/src/com/sun/fortress/`. The patch, `size-conditions.patch`, applies to `059a990bb5`; it leaves out the two generated parsers (`parser/Fortress.java`, `parser/templateparser/TemplateParser.java`, +109/-3 each), which `ant compileAll` makes again from the `.rats` files.

**(a) One evaluator, `nodes_util/SizeConditions.java`.** `decide(constraint, bindings)` answers TRUE, FALSE, or null where a name is not bound or `sizeOp` does not compute an operation (an exponent above 4096). `firstFalse(clause, bindings)` gives the first false condition; `show` prints a condition at its bindings ('0 > 0'); `bindings(params, args)` reads the sizes that static arguments give nat and int parameters; `substitute` and `alike` compare an open condition with a hypothesis, written alike once numerals are computed (P-55's identity, applied to conditions). The arithmetic is exact: `2^(2^4)` is 65536 whatever `ZZ32` holds.

**(b) The checker decides a condition wherever its sizes are numerals.**

1. *A numeral coercion's clause, with its type's sizes:* `CoercionOracle.whereHolds` binds the coercion's lifted parameters, its type's, to the target's static arguments beside its own. `z: Word[\3\] = 256` is refused: 'The numeral 256 does not meet the where clause of the coercion to Word.'
2. *A function's or method's condition at a call:* the arrow of each declared function, method and functional method carries its declaration's size conditions in its where clause (`STypesUtil.makeArrowFromFunctional`, `conditionsOf`). `Functionals.checkApplicable` decides them at the candidate's static arguments, lifted ones too (`unmetCondition`), and a candidate that fails is not applicable, with a new `UnmetConditionError` (`exceptions/ApplicationError.scala`). A method comes instantiated at its receiver (`DeclaredMethod`'s copy substitutes its whole declaration), so `b > 0` on `Word[\0\]` reads `0 > 0` there with no code of its own: 'Could not check method invocation Word[\0\].lowHalf / - ()->Word[\0-1\] is not applicable: its where clause requires 0 > 0.'
3. *A type's own condition where the type is used:* `TypeWellFormedChecker`, beside its trait constraints and the kind range. It runs before the type check on the written types and after it on the typed tree, so it reaches a declared type, a constructor call and a type that a call computes: 'Ill-formed type: Word[\9\] / Word[\9\] does not meet the where clause of Word: 9 <= 4.' A constructor's 
~~~~

## [S119] explorations/compile-ladder/rung-size-conditions-step-one/SKEPTIC.md, "5. Findings and what the skeptic did"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-size-conditions-step-one/SKEPTIC.md#5. Findings and what the skeptic did'`

explorations/compile-ladder/rung-size-conditions-step-one/SKEPTIC.md:44-78, 7795 bytes, cut at 2500.

~~~~
## 5. Findings and what the skeptic did

**Finding 1, a defect of the change, fixed: walk refused an object whose unformed member overloads another.** The patch gives a member whose condition fails at its instance an empty parameter list and keeps it in its overload set, so walk's load check compares it with the other overloads of its name. `SkOverUnformed`, `object W[\nat b\](x: ZZ32)` with `m(y: ZZ32): ZZ32 where { b > 0 } = 1` beside `m(): ZZ32 = 2`, making `W[\0\](5)`:

    $ bin/fortress SkOverUnformed.fss                     # worker's head, walk
    Overloading of m():FortressLibrary.ZZ32 ()->ZZ32 .../SkOverUnformed.fss:6:3-15 and m(y:FortressLibrary.ZZ32):FortressLibrary.ZZ32 ()->BOTTOM ...
    rc=1
    $ old-fortress.sh ... SkOverUnformed.fss              # base, walk
    at 0, m() 2
    rc=0
    $ bin/fortress compile SkOverUnformed.fss && bin/fortress run SkOverUnformed   # worker's head, compiled (and the same on the base)
    at 0, m()  2
    rc=0

Two unformed overloads of one name (`SkTwoUnformed`, `m(y: ZZ32)` and `m(y: String)` each under `where { b > 0 }`, at `b = 0`) and the same pair inherited from a trait (`SkInheritedOver`) fail the same way on the worker's head, and run on the base and compiled. The program is valid: the overloads differ in their count of parameters or exclude each other, the checker accepts it, and the rung's own paragraph says that such a member "does not exist at that instance" (`Specification/basic/trait-parameters.tex`, "Where Clauses"); with P-180, walk must run it as the compiled path does. The ways: (a) drop an unformed member from its overload set where walk finishes the set's closures (`OverloadedFunction.finishInitializingFirstPart`); (b) give it its declared count of parameters at `Bottom`, in `FunctionClosure.finishInitializing`, which leaves two unformed overloads of one count still refused as equal; (c) not bind it at all in `BuildTraitEnvironment`, which decides before the instance's sizes are read there and loses the condition's words at a call of a single member (`SizeConditionMethodRefusedWalk`); (d) the pair check in `finishInitializingSecondPart`, rung W1's declaration. Taken: (a), two lines (`OverloadedFunction.java:186-187`), a declaration that W1 does not edit; W1's 29 hunks of the file apply on the fixed file at an offset of 2 (`patch --dry-run`). The guard stays needed: the closure is finished, and `adjustParameterList` reached, before the set drops it.

Test first, in the family's home, `Pr
~~~~

## [S120] SKEPTIC.md, "1. Findings, and what I did"

`facts-extract.sh 'doc:SKEPTIC.md#1. Findings, and what I did'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 332 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#1. Findings, and what I did                 NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#1. Findings, and what I did -> no such file: SKEPTIC.md

facts-extract

## [S121] explorations/compile-ladder/rung-front-alias-export-third/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-front-alias-export-third/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-front-alias-export-third/REPORT.md:17-29, 6941 bytes, cut at 2500.

~~~~
## What changed and why

Five commits on `wip/rung-front-alias-export-third`, each a step of the section, in its order:

1. **497d860f10, the tests first.** `tests/ExportTypeAliasDiffers.fss`, its `.test` and its api `test_library/ExportTypeAliasDiffers.fsi` gain R-1590's array and matrix aliases declared the same, `type Vec3 = RR64[3]` and `type Mat23 = RR64[2, 3]`, and R-1591's two pairs: `type Paren = (ZZ32)` in the api against `type Paren = ZZ32`, and one text `type OneText = T` whose `T` is `FirstAPI.T` in the api and the component's own `trait T`. The two static parameters named `T` of the family's aliases (`Holder`, `Same`) are renamed `X` and `E`, since R-1592's refusal refuses a static parameter named as the imported trait. The key, now one `load_exception_matches` with lookaheads, asks the refusal to list `Idx`, `Holder`, `Spelled` and `Paren` and none of the others. `tests/TypeAliasDeclaredTwiceRefused.fss` gains R-1592's two declarations: `shaded[\Shade\]` beside `trait Shade`, and `painted(x: Tint): String where { type Hue = ZZ32 }` beside `trait Hue` and `type Tint = Hue`. New, `compiler_tests/ExportTraitWhereClause.fsi` and `.fss` with `XXXExportTraitWhereClause.test`: an api's `trait Lab[\T\] where { type L = T }` and `object Tag[\T\](x: K) where { type K = T }`, the component's without the clauses (R-1593); the `XXX` prefix is the family's refusal form (`compiler_tests/XXXExportValueParameterNames.test`), which asks the compile to fail with the named errors.
2. **6c3e9deed7, R-1590.** `ExportChecker.equalTypes` (`scala_src/typechecker/ExportChecker.scala:739`) compares two array types by their element types and their extents, and two matrix types likewise, through `equalListExtentRanges`, `equalExtentRanges` and `equalOptStaticArgs` (`:748-773`); its comment no longer calls the two removed after type checking, which the alias check precedes.
3. **bccc1d3ec8, R-1591.** `equalTypeAliases` (`:517`) compares the two declarations' scanned text, `ScannedText.of` (`:532-678`): the declaration's source, read from its span's first column (`source`, `:562`), scanned into input elements after ASCII conversion (`declaration`, `:596`): words pasted across line terminators by ampersands, an operator's ASCII name or shorthand converted as the parser converts it (`PrecedenceMap.canon`), the special tokens' shorthand converted as the parser takes either (`[\`, `\]`, `->`, `=>` and the rest of `Symbol.rats`'s pairs), a numeral's apostrophes made digit-group
~~~~

## [S122] explorations/compile-ladder/rung-front-alias-export-third/SKEPTIC.md, "Finding 1: the scan stopped before a type on the next line (fb9cfff878)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-front-alias-export-third/SKEPTIC.md#Finding 1: the scan stopped before a type on the next line (fb9cfff878)'`

explorations/compile-ladder/rung-front-alias-export-third/SKEPTIC.md:14-39, 3622 bytes, cut at 2500.

~~~~
## Finding 1: the scan stopped before a type on the next line (fb9cfff878)

`TypeAlias ::= type w Id (w StaticParams)? w = w NoNewlineType` (`parser/OtherDecl.rats:104`) allows a line break around `=` and before the static parameters, and `TypeRef` (`parser/Type.rats`, `a1:Id w a2:StaticArgs`) one before the static arguments. The scan ended the declaration at the first line break outside its brackets (`ExportChecker.scala:611` at 2da8aa925c), so it compared `type BreakDiff =` alone. `ScanEnds.fss`, walk: the api's `type BreakDiff =` over `ZZ32` against the component's over `ZZ64`:

    base:  (type BreakDiff = ZZ32 at ScanEnds.fsi:3:1-4:8,     due to a different declaration of the type alias)
    head:  not listed; nor BreakArgs (List over [\ZZ32\] against [\ZZ64\]) nor BreakParams

So the rung had turned a refusal of the base into a silent acceptance. In the same scan:

- a semicolon ends a declaration (`Spacing.rats`, `br`) and the unit's `end` may stand on its last declaration's line (`Compilation.rats`, `w end`), and the scan read past both: `type Semi = ZZ32; type SemiNext = ZZ64` and `type LastOne = String end` were refused beside the same declarations on lines of their own, which the base accepted;
- `(*)` within another comment is no comment of its own (`Spacing.rats`, `CommentContent`), and the scan nested it, which swallowed the type: `(* a (*) b *) ZZ32` satisfied `(* a (*) b *) ZZ64`;
- a tab, which a comment may hold, counts in a span's column to the next multiple of eight (xtc's `ParserBase.column`), and the scan counted one: `ScanTab.fss`, base 'ScanTab accepted', head 'due to a different declaration of the type alias';
- the digit-group separator that a numeral's apostrophe becomes (`lexical-structure.tex`, "ASCII Conversion", the third step) was read as a space where the source writes it itself.

The fix: outside its brackets the declaration ends before a semicolon, a comma, a closing bracket, `end`, or a line break that stands beside no token over which it goes on: an operator, `=` among them, `type`, `io`, `throws` or `in` before the break, or an operator, `[\` or `in` after it. No operator of `PrecedenceMap` is spelled as an identifier may be (its 1076 words are all `NodeUtil.validOp`), so no next declaration begins with one. Settled by the footnote of `Specification/basic/components/source-code.tex:324-329`, "The declarations are compared after ASCII conversion and scanning", and the section's step 3.

Test first, `tests/ExportTypeAlia
~~~~

## [S123] explorations/compile-ladder/plan-42/probes/type-aliases/REPORT.md, "The patch, finished"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-42/probes/type-aliases/REPORT.md#The patch, finished'`

explorations/compile-ladder/plan-42/probes/type-aliases/REPORT.md:158-332, 29608 bytes, cut at 2500.

~~~~
## The patch, finished

The coordinator's follow-up of 2026-12-18 asked to finish this patch, so that climb batch 42's rung A only applies it to the base and lands it through the gate (`coordinator/CLIMB-BATCH-42.md`, "A. Type aliases"). Built in the scratch worktree `/home/user/fortress-aliasfin`, seeded from `/home/user/fortress-base42` (`059a990bb5`), detached, removed at the end. Machine: nproc 4, Intel(R) Xeon(R) Processor @ 2.10GHz, cpu family 6, model 207, 2100 MHz, booted 2026-12-18 10:00:25, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1` for direct runs (the harness and the suites force 4). Another session's processes ran on the machine beside these runs (a `git log -S` on one core at 10:36 and 10:42, and a probe worker's builds earlier), so no timing here is final.

**Status: done.** `patch.diff` holds the code, the library lines and the tests, against `059a990bb5`: 26 files, 510 lines added and 9 removed; the code and the library are 8 files, 239 and 9. `git apply --check` passes on the base build. Rung A applies it, runs `ant compileAll` and the library order, and lands it through the gate. What the rung still owes is under "Left for the rung".

### What changed from the probe's patch

- **The export check of an api's aliases** (fork X21; `Specification/basic/components/source-code.tex`, "Export Statements": "Type aliases and dimension, unit, test and property declarations are satisfied only by declarations that are the same"). `ExportChecker.checkTypeAliases` (new, `scala_src/typechecker/ExportChecker.scala`) compares, for each api that a component exports, each of the api's aliases with the component's alias of that name: a missing one gives the export check's "does not define all declarations ... Missing declarations: {type Count = ZZ64 at ...}", and one whose static parameters or type differ gives its "are not matched ... Unmatched declarations: {(type Idx = ZZ32 at ..., due to a different declaration of the type alias)}". `TypeAliasExpander.expand(Component)` calls it, after it has expanded the component and before it drops the component's alias declarations; each api alias is expanded in its own api first (`expandedIn`). The header of `ExportChecker` no longer lists type aliases among the declarations it does not check. See decision 1 for why the check runs in the expander's phase and not in `StaticChecker`'s export stage.
- **The trait table's crash**, as a fix with its own test (below): `TraitTable.findDeclared` skips a type constructor that is
~~~~

## [S124] explorations/compile-ladder/rung-front-type-aliases/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-front-type-aliases/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-front-type-aliases/REPORT.md:11-19, 2646 bytes, cut at 2500.

~~~~
## What changed and why

The rung applies the type-alias probe's finished patch whole (fork X22) and takes the three steps that its report's section "The patch, finished" leaves. One launch of this role worked the rung; the worktree did not exist at the start.

- **The patch** (commit d6e0c7ad15). `compiler/TypeAliasExpander.java` (new) expands every use of an alias in `PreTypeCheckDesugarer`, which walk and the compiled path both run after name binding and before the checker, so no later phase meets an alias ("All uses of type aliases are expanded before type checking", `types-vals-vars.tex`, "Type Aliases"). `IndexBuilder` enters an alias in the index in place of its `bug` (`IndexBuilder.scala:188`). `TypeDisambiguator.forTypeAlias` puts an alias's static parameters in scope (`TypeDisambiguator.java:152-159`). `ExportChecker.checkTypeAliases` refuses a component that leaves out or changes an alias of an api it exports (`ExportChecker.scala:443-472`; fork X21), called from the expander (`TypeAliasExpander.java:98-106`). `TraitTable.findDeclared` skips a type constructor that is no trait or object (`TraitTable.scala:65-70`), which an api's alias now is. The one library declares `ℤ32`, `ℤ64`, `ℤ`, `ℕ32`, `ℕ64`, `ℚ`, `ℝ32` and `ℝ64` as aliases of its number types (`Library/FortressLibrary.fsi:784-792`, `Library/FortressLibrary.fss:1289-1297`; P-197). Eight test programs come with it (below).
- **Step 3 (a), the `where`-clause alias: not built here; rung A2's** (decision 1). Row W stays the finish-up's draft, which the gather adds.
- **Step 3 (b), the `int` and `opr` aliases** (commit 54fc522589): one case each in the family's home, `ProjectFortress/tests/TypeAliasExpansion.fss`: `type Shifted[\int j\] = Shift[\j\]` at `Shifted[\(0 - 2)\]` (`:23`, `:36`, `:56`) and `type Combiner[\opr OP\] = Folder[\OP\]` at `Combiner[\+\]` (`:24`, `:37`, `:57`), with their objects `Shift` and `Folder` (`:9-15`). No test first: both pass on every path today (fork X18).
- **Step 3 (c), the export comparison's program** (commit c1532b6ee8): `explorations/compile-ladder/plan-42/probes/type-aliases/AliasExportText.fss` with its api `AliasExportTextApi.fsi`. The api declares `type A = ZZ32`; the component `type B = ZZ32` and `type A = B`. Both paths accept it where the specification's text refuses it; the row's draft is R-1536 in `record.md`, for rung A2. The comparison is not changed here.
- **The compiled suite list** (commit 53327695f6): the patch's seven progra
~~~~

## [S125] explorations/compile-ladder/rung-front-type-aliases/SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-front-type-aliases/SKEPTIC.md#Findings and fixes'`

explorations/compile-ladder/rung-front-type-aliases/SKEPTIC.md:28-133, 13116 bytes, cut at 2500.

~~~~
## Findings and fixes

Each program below is mine, under `tmp/rung-front-type-aliases/skeptic/p/`, run under walk and compiled (`FORTRESS_LIBRARY=one`, compile then run, or link for an imported helper) with the rung's build, each command under `timeout -k 5 120`.

### 1. An alias of a trait in an extends clause crashed the disambiguator, on both paths (fixed, `ed2be8f09d`)

The disambiguator gathers an object's or trait's inherited methods through its extends clause before the expansion runs, and `STypesUtil.uberInheritedMethods` had no case for an alias's index:

    walk, worker's build: SkAliasExtendsTrait.fss (type Base = Shape; object Sq(s: ZZ32) extends Base)
    Exception in thread "main" scala.MatchError: Some(com.sun.fortress.compiler.index.TypeAliasIndex@1ea9f009) (of class scala.Some)
    	at com.sun.fortress.scala_src.useful.STypesUtil$.uberInheritedMethods(STypesUtil.scala:2173)
    	at com.sun.fortress.scala_src.disambiguator.ExprDisambiguator.inheritedMethods(ExprDisambiguator.scala:1018)
    FORTRESS_LIBRARY=one fortress compile SkAlExtObj.fss: the same 'scala.MatchError: Some(com.sun.fortress.compiler.index.TypeAliasIndex@461ad730)'; an object expression's extends clause, SkAlObjExpr.fss, the same

The program is valid: "All uses of type aliases are expanded before type checking" (`types-vals-vars.tex`, "Type Aliases"), and an extends clause lists trait types (`traits.tex`, "Trait Declarations"). Settled by those sentences. Ways: (a) the gathering takes the type the alias stands for, through the expander's own instantiation, one place that both call; (b) expand the extends clauses in the disambiguator's trait, object and object-expression cases, which are inside `ExprDisambiguator.walk`, a declaration that rung C edits in this run (its `prototype.patch`, `ExprDisambiguator.scala:466`); (c) move the whole expansion before the expression disambiguation, which redoes the patch's placement. Taken: (a). `TypeAliasExpander.instance` (`compiler/TypeAliasExpander.java:92`) is the one instantiation of an alias at a use's arguments, now called by the expansion and by a new case of `uberInheritedMethods` (`scala_src/useful/STypesUtil.scala:2179-2183`), which gathers through the alias once (`HierarchyHistory`), and none where it stands for no trait type (finding 2 refuses that). `STypesUtil.scala` is outside the section's files (a point to report, below).

Test: two cases in the family's home, `tests/TypeAliasExpansion.fss`: `object Ruler(n: ZZ32) ext
~~~~

## [S126] explorations/compile-ladder/rung-front-alias-text-and-where/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-front-alias-text-and-where/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-front-alias-text-and-where/REPORT.md:13-22, 3763 bytes, cut at 2500.

~~~~
## What changed and why

Four commits on `wip/rung-front-alias-text-and-where`, each a step of the section, in its order:

1. **559f07055a, the tests first.** `ProjectFortress/tests/ExportTypeAliasDiffers.fss`, its `.test` and its api `ProjectFortress/test_library/ExportTypeAliasDiffers.fsi` gain R-1536's case: the api declares `type Spelled = ZZ32`, the component `type Inner = ZZ32` and `type Spelled = Inner`, one type and two texts; the key now asks the refusal to list `type Spelled = ZZ32` after `Idx` and `Holder`. `ProjectFortress/tests/TypeAliasExpansion.fss` gains R-1537's cases: an alias of a function's where clause at its parameter, its return and a local (`same`), of an object's where clause at a value parameter and of its method's naming the object's (`Keeper`, `get`), and of a trait's where clause at an abstract method's return (`Labelled`, with `Named` below it). Both programs are on the gate's step 7 list under the one library, so each case holds on both paths.
2. **69aafc4efa, R-1536.** `TypeAliasExpander.forTypeAlias` (`compiler/TypeAliasExpander.java:112`) keeps an alias declaration as written: it still expands the aliases that the declaration names, for the errors that the expansion finds (a recursive alias), and drops the result. So an api's alias declarations stay as written in its index, and `expand(Component)` (`:287`) passes the component's and the api's declarations, as written, to `ExportChecker.checkTypeAliases`, whose one comparison, `equalTypeAliases` (`scala_src/typechecker/ExportChecker.scala:512`), compares the name, the static parameters and the type, as written. The probe's `expandedIn` is deleted. An api's alias as written can name another alias, and the checker's well-formedness check met that name as 'Unbound type: TypeAliasApi.Figure' (below, "The reach of TypeWellFormedChecker"); its alias case now checks the declaration that `TypeAliasExpander.expanded` (`:126`) gives, the same visitor's expansion (`scala_src/typechecker/TypeWellFormedChecker.scala:276`). The comments of `checkTypeAliases` and `equalTypeAliases` now say that the comparison is by the text.
3. **cb15a734f2, R-1537.** The disambiguator binds each alias of a declaration's where clause in that declaration through a new environment, `compiler/disambiguator/LocalTypeAliasEnv.java`, in which an unqualified name of the alias names it as a type constructor, as a top-level alias is one in its unit (`TypeDisambiguator.extendWhereAliases`, `TypeDisambiguator.java:8
~~~~

## [S127] SKEPTIC.md, "Finding 1: the scan stopped before a type on the next line"

`facts-extract.sh 'doc:SKEPTIC.md#Finding 1: the scan stopped before a type on the next line'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 378 bytes, about 300 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Finding 1: the scan stopped before a type on the next line NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Finding 1: the scan stopped before a type on the next l

## [S128] explorations/compile-ladder/rung-lifted-coercion-name/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-lifted-coercion-name/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-lifted-coercion-name/REPORT.md:11-22, 2416 bytes.

~~~~
## 1. What changed and why

The desugarer lifts each coercion of a trait or object `T` to a top-level function named by `NamingCzar.makeLiftedCoercionName` (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:1923-1925`), the prefix `LIFTED_COERCION_PREFIX` and `T`'s name. `NodeUtil.isLiftedCoercion` (`ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java:1546-1550`) takes every function whose name starts with the prefix for such a function, and the index builder makes it a `Coercion` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/IndexBuilder.scala:449-451`), whose constructor casts the return type to a trait type (`ProjectFortress/src/com/sun/fortress/compiler/index/Coercion.java:62-67`). With the prefix `"coerce_"`, a program's own `coerce_Celsius(x: ZZ32): Celsius` stopped both paths before the checker.

The prefix is now `COERCION_NAME + Naming.GENERATED`, `"coerce"` and U+270E, the desugarer's mark for a generated name (`NamingCzar.java:111`). No identifier holds U+270E: the specification's word characters are letters, digits, connecting punctuation, prime characters and apostrophe (`Specification/basic/lexical-structure.tex:349-352`), U+270E is a symbol (category So), and the parser's identifier characters do not hold it (`ProjectFortress/src/com/sun/fortress/parser/Identifier.rats:42-44`, over `parser/Unicode.rats:19` and `:29`, whose ranges skip from `\u2184` to `\u2c00` and from `\u20ef` to `\u302a`). So every lifted name, and no program's name, starts with the prefix, and `isLiftedCoercion` stays as it is. A lifted coercion of `ZZ` is now `coerce✎ZZ`, and the numeral fold's method `coerce✎ZZ№natural` (javap of the rebuilt `default_repository/caches/bytecode_cache/fortress.CompilerBuiltin.jar`):

    $ javap -J-Dstdout.encoding=UTF-8 -p -cp default_repository/caches/bytecode_cache/fortress.CompilerBuiltin.jar fortress.CompilerBuiltin | grep coerce
      public static FZZ coerce✎ZZ(FZZ32);
      public static FZZ coerce✎ZZ№natural(FZZ, FZZ, FZZ);
    (16 such methods, none named coerce_; the package of FZZ cut here)

`NumeralCoercionFoldJUTest` spelled the old prefix twice; it reads the constant now (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/NumeralCoercionFoldJUTest.java:57`, `:67`, and its import at `:10`). Two commits: `9e013ca7c4` (the test) and `42c543e49a` (the prefix and the JUnit test's two lines).
~~~~

## [S129] explorations/compile-ladder/rung-compiled-overload-tag-once/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-overload-tag-once/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-overload-tag-once/REPORT.md:25-98, 15567 bytes, cut at 2500.

~~~~
## 1. What changed and why

### Step 1: the pawn, once (7627d2430e)

A declaration's own method carries the pawn, `Naming.NON_OVERLOADED_TAG` (U+2659), where a dispatch method or class takes its plain name at the same instance. At the base the answer was kept in four sets and asked at 16 calls of `NamingCzar.mangleAwayFromOverload`, each site testing its own set by its own key: `CodeGen.topLevelOverloadedNamesAndSigs` and `CodeGen.typeLevelOverloadedNamesAndSigs` (copies, made in `generateTopLevelOverloads` after each overload set was written, of the next two), `OverloadSet.overloadSubsets`'s keys and `OverloadSet.otherOverloadKeys`.

Now:

- **The one set**, `NamingCzar.OverloadNames` (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:950-971`): the names that one scope's dispatch methods and classes take, a component's top level or one trait, object or object expression. `take(String)`, `takes(String)`, and `method(String name, String desc)`, the one spelling of a method's name at its instance. Every overload set of a scope, and each of its subsets, shares one (`OverloadSet.takeNamesIn`, `OverloadSet.java:306`; `makeSubset`, `:2679`, `:3091`), adding each subset's key as it splits (`:539`, `:560`) and its template class names (`addExtraKeys`, `:540`, `:561`; a generic method's name, `:2817`). `CodeGen.generateTopLevelOverloads` makes the scope's set, hands it to each set before it splits (`CodeGen.java:10547`) and returns it; `CodeGen`'s two fields hold the top level's and the current type's (`CodeGen.java:265`, `:271`), assigned at the same moments as before.
- **The one function**, `NamingCzar.ownName(String name, boolean pawn)` (`NamingCzar.java:982-984`): the only place that appends the tag. `mangleAwayFromOverload` is deleted.
- **The four sets made one**: `otherOverloadKeys` and `getOtherKeys` are deleted; the subset map stays only as the map of subsets that the dispatch methods are written from, and no pawn test reads it; `CodeGen`'s two fields are the scope's one set, not copies, and the copy loop of `generateTopLevelOverloads` is deleted. `FortressMethodAdapter`'s field of the returned set changes type (`FortressMethodAdapter.java:138`, `:254`).

The 16 sites, by file and member, before and after (line numbers after, at 42c515b9a7):

| # | member | before | after |
|---|---|---|---|
| 1 | `CodeGen.generateForwardingFor`, generic branch (:915) | `forward_to_non_overload ? mangle(mname) : mname` | `ownName(mname, forward_to_non_overlo
~~~~

## [S130] explorations/compile-ladder/rung-lifted-coercion-name/SKEPTIC.md, "Fixes and corrections"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-lifted-coercion-name/SKEPTIC.md#Fixes and corrections'`

explorations/compile-ladder/rung-lifted-coercion-name/SKEPTIC.md:42-64, 6839 bytes, cut at 2500.

~~~~
## Fixes and corrections

1. **`f99f4460f5`, correction (test): the silent form under walk.** On the base, walk took `coerce_Box(s: String): Box[\ZZ32\]`, whose return type is a generic instance and so passes `Coercion`'s cast, for a coercion into `Box`, and `b: Box[\ZZ32\] = "hello"` loaded and printed 5, where the compiled checker refused it (the table). The rung repairs it; nothing held it. `tests/OwnFunctionNamedLikeCoercionIsNoCoercionWalk.fss` and `.test`, `load_exception_matches=(?s).*(Type mismatch binding "hello" .type String. to b|Right-hand side has type String, but declared type is Box).*`, walk's words and the checker's, which step 7's judge reads too. Settled by `conversions-coercions.tex`, "Coercion Declarations" (`:247-249`): "To declare that trait U allows a coercion from type T, the declaration of trait U must provide a coercion declaration whose parameter type is T." On the base, through the old code's walk:

       Expected failure: on the base's code, walk loads tests/OwnFunctionNamedLikeCoercionIsNoCoercionWalk.fss and runs it clean, printing 5 and exiting 0, so no exception at load meets its load_exception_matches key and the harness would report the refusal test red
       $ (cd ProjectFortress/tests && old-fortress.sh /home/user/fortress-base42 .../skeptic/old-caches-t OwnFunctionNamedLikeCoercionIsNoCoercionWalk.fss)
       old-walk-rc=0
       5

   On the head: `harness-one.sh ... OwnFunctionNamedLikeCoercionIsNoCoercionWalk.fss OwnFunctionNamedLikeCoercionIsNoCoercionWalk.test OwnFunctionNamedLikeCoercionWalk.fss` prints ` OK Saw expected refusal at load` and `OK (2 tests)` (18:15:04 on `49f3cf4b82`'s code, and again at 18:40:58 on `2547906347`). A first run that named no `.test` reported it red, `UNEXPECTED exception`, since the harness copies only the files named; the next call echoed that cause. Compiled, the key meets both libraries' compile output, 'Right-hand side has type String, but declared type is Box[\ZZ32\].' (`judge.unmet` of `suite-compiled/judge.py` returns `None` for each), so the gate's step 7 can add it.
2. **`c4388636df`, correction (record):** record.md's FACTS entry, R-1500's close and the handover line name the second test and the silent form.
3. **`371086f0d4`, fix of the change (defect): the compiled overloading check reads a lifted coercion's name again.** On the worker's head an invalid overloading of a type's coercions compiled with no error, where the base and walk refuse it (the table, `SkTieOverloa
~~~~

## [S131] explorations/compile-ladder/rung-compiled-task-class-names/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-task-class-names/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-task-class-names/REPORT.md:11-20, 1397 bytes.

~~~~
## 1. What changed and why

`NamingCzar.gensymTaskName` named a component's task class `<component>$task<N>` and `makeInnerClassName` a type of the component `<component>$<name>` (`NamingCzar.java:1043-1045`); neither checked the other, so an object or trait `task<N>`, `N` below the component's count of task classes, took a task class's name and the compile died writing the jar (R-1499). The task class's name now holds `@`, which no identifier holds, in its generated part: `<component>$task@<N>` (`NamingCzar.java:995-1006`). R-1488's numbering per component (the shared `int[]` count, `CodeGen.java:314-315`, `:457`, `:476`) and the text `$task` that `ArmInLineJUTest` finds (`compiler/codegen/ArmInLineJUTest.java:85`) stay. `CodeGen.delegate` takes the name where it took it (`CodeGen.java:6938`) and adds the Oxford brackets of a generic task after it (`:6940-6943`), unchanged.

One reader of task class names broke: `compiler_tests/RuntimeOwnOperationsCompiled.test:4` matches a task trace line by `task[0-9]+`. It is the revival's test (`70c26e3fd5`), not the team's. Respelled, its value kept:

    before: run_out_matches=(?s).*Task: [^\n]*task[0-9]+\nTask: RuntimeOwnOperationsCompiled\n.*PASS.*
    after:  run_out_matches=(?s).*Task: [^\n]*task@[0-9]+\nTask: RuntimeOwnOperationsCompiled\n.*PASS.*

Commits: `8789db274b` (the test), `3b9bd727e7` (the name and the respelled line).
~~~~

## [S132] explorations/compile-ladder/rung-compiled-entry-point/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-entry-point/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-entry-point/REPORT.md:11-22, 1509 bytes.

~~~~
## 1. What changed and why

The code generator writes into each executable component's class a `public static void main()`, descriptor `()V`, the springboard that makes the task pool and runs the component's `compute`, which calls `run` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:643-646`, `:707-765`). A program's own top-level `main(): ()` compiles to a second static method of that name and no parameters, `public static FVoid main()`. `MainWrapper.main` found the start by name and parameters alone, `cl.getDeclaredMethod("main")` (`MainWrapper.java:96` at the base), which may return either: on the base, the program's `main` ran in place of `run`, under the one library outside any task, where its `println` died.

Now `MainWrapper.main` takes the class's static `main` with no parameters and a `void` result, the springboard's descriptor `()V`, through a new private method `springboard` (`MainWrapper.java:48-63`, called at `:113`). A compiled Fortress function always returns an object (`FVoid` for `()`), so no program's function has that descriptor. The springboard keeps its name, `CodeGen.generateMainMethod` is untouched, and no class file changes. Commit `f66e759b36`.

`javap -p -cp default_repository/caches-one/bytecode_cache/MainName.jar MainName`, on this code:

    public static void main();
    public void compute();
    public static com.sun.fortress.compiler.runtimeValues.FVoid main();
    public static com.sun.fortress.compiler.runtimeValues.FVoid run();
~~~~

## [S133] explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md:15-96, 8391 bytes, cut at 2500.

~~~~
## 1. What changed and why

The goal: tuple spreading (F-378), a declaration's one parameter of a tuple type passed as its
elements, one JVM parameter each, is decided by one string-level function that both layers call,
and each call line that chose a descriptor's form by flags names the role of its position; no
class file changes. No Fortress program can observe the goal (no behaviour changes), so no test
comes first (P-102 and the curator's rulings of 2026-12-16 for a consolidation); the proof is the
byte oracle across two builds (section 3) and the guard (section 2).

**The new function.** `runtimeSystem/Flatten.java` (125 lines), a run-time class that imports
only `java.util` and its own package (`Naming`, `InstantiationMap`): no class of the checker, none
of `nodes`, so the class loader loads it (document 1, section 2.5, the run-time core's rule).
Its members:

- `Flatten.Role`, one enumerated value per position, each with three properties (descriptor
  form or internal name; a tuple spread or boxed; a special type as its trait's interface):
  `PARAMETERS` (a declaration's parameters: one tuple parameter is its elements), `ELEMENT` (one
  parameter among several, an argument, a tuple's element), `RESULT`, `LOCAL`, `FIELD`,
  `CAST_TARGET` (a class that a cast or an instance test names), `CLASS` (an owner, a type's
  class, a type in a key), `INTERFACE` (an interface position), `METHOD` (an arrow as a
  method's descriptor). Flatten.java:22-58.
- `isTupleName(String)`, `tupleElements(String)`, `spread(String)`: the elements of a boxed
  tuple `Tuple⟦E1,...,En⟧`, and their descriptors concatenated, the spread form.
- `tupleParameter(String desc)`, `spreadParameter(String desc)`: the boxed tuple that is a method
  descriptor's one parameter, and the descriptor with it spread.
- `parameterCount(String desc)`: a descriptor's JVM parameters, oxford brackets skipped.

**The six places and the factory's spread, before and after** (each place one commit, in the
mission's order; base line numbers at 2350a5d511, head at dd28658a3a):

| place | before | after |
|---|---|---|
| 1 NamingCzar (61514bfcc5) | `jvmTypeDesc`'s `forTupleType` spread by `jvmTypeDescs`, its own walk over the elements (NamingCzar.java:1641, :1567-1576); the splice variant boxed each element by its own loop (:1160-1191); `jvmSignatureFor`'s domain through the 2-arg default and each other parameter through `jvmBoxedTypeDesc` (:1068, :1115, :1140); `jvmMethodDesc`, a second visitor (:1723-
~~~~

## [S134] SKEPTIC.md, "The drift check"

`facts-extract.sh 'doc:SKEPTIC.md#The drift check'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 320 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The drift check                             NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The drift check -> no such file: SKEPTIC.md

facts-extract: end of par

## [S135] SKEPTIC.md, "3. The diff, against the section and the decisions"

`facts-extract.sh 'doc:SKEPTIC.md#3. The diff, against the section and the decisions'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 362 bytes, about 300 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#3. The diff, against the section and the decisions NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#3. The diff, against the section and the decisions -> no such f

## [S136] explorations/compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md:12-31, 4547 bytes, cut at 2500.

~~~~
## 1. What changed and why

Walk chose among the declarations that apply to a call by `FTypeTuple.moreSpecificThan` on their domains as declared (the team's line, `OverloadedFunction.java:837` at `a874948ac`; `moreSpecificDeclaration`, `OverloadedFunction.java:3511` at the base). Three readings were missing:

- A varargs declaration's domain is `[T...]`, a rest type that is a subtype of no tuple and of no plain type but `Any`, so beside `f(x: ZZ32)` neither declaration was more specific at `f(n)`, and the overloads' order ran `f(xs: Object...)` (R-1309).
- A dotted method's domain was read without its receiver, so at `x.m(n, n)` for `x: U` the subtrait's `m(xs: ZZ32...)` and the inherited `T.m(x: ZZ32, y: ZZ32)` were equal at the expansion, and the order of the object's methods ran either, an order that follows whether the run analysed the component or loaded it from walk's cache (R-1550). Where the arguments convert, as `w(xs: ZZ64...)` beside `w(x: ZZ64, y: ZZ64)` at two `ZZ32` values, the coerced comparison found the two equal and stopped, 'Ambiguous coercion'.
- A numeral's own coercion reached only a declaration with as many parameters as the one that fits the numerals at their default (`belowByNumerals`, its `domain.size() != asIsDomain.size()` guard), so `f(1, 2)` ran `f(a: Any, b: Any)` beside `f(p: (NN32, NN32))`, which the numerals reach element by element (R-1508).

The edit, in walk's choice at a call only (`OverloadedFunction.java`, between `addOverload` and `make`), and the receiver's one reading in `Overload.java`:

- `Overload.MethodOverload.withReceiver(mc, params)` (`Overload.java:43-52`): the parameter types with the receiver, the type that declares the method, first. MethodOverload's constructor, the load check's reading, calls it, and so does the choice.
- `atCall(f, inf, n, receiver)` (`OverloadedFunction.java:3535-3556`): a declaration's parameter types as a call of `n` arguments compares them: one tuple parameter as its elements (`getNormalizedDomain`), a varargs parameter at its expansion to the call's arguments; for two dotted methods, the receiver first and the parameter type, the tuple of those, second.
- `plainDottedMethod(f)` (`OverloadedFunction.java:3558-3566`): a dotted method without static parameters of its own, the methods whose receivers the choice reads.
- `moreSpecificDeclaration` (`:3517-3533`) compares `atCall` domains, with receivers where both declarations are plain dotted methods; `preferredDeclaration` (`:3311`)
~~~~

## [S137] SKEPTIC.md, "Fixes, corrections and their commits"

`facts-extract.sh 'doc:SKEPTIC.md#Fixes, corrections and their commits'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 341 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Fixes, corrections and their commits        NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Fixes, corrections and their commits -> no such file: SKEPTIC.md

fact

## [S138] explorations/compile-ladder/rung-library-comparison-test-both-paths/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-comparison-test-both-paths/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-library-comparison-test-both-paths/REPORT.md:13-27, 2893 bytes, cut at 2500.

~~~~
## 1. What changed and why

Seven commits on `wip/rung-library-comparison-test-both-paths`, in the section's order, each its own step:

| commit | step | change |
|---|---|---|
| `7feba9caf9` | 2, R-1600 | `Object.asDebugString` tests `toLowerCase(ilk[0])` against `a`, `e`, `i`, `o` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:43`), so `Owl` and `EqualTo` take `an`; `Unordered` keeps `a`, the rule listing no `u`. Case: `ProjectFortress/tests/AnyNativesIntrinsicWalk.fss:28`. |
| `1dc20b92e2` | 3, R-1559 | `Comparison` declares `getter asExprString(): String = self.asString` in the component (`Library/FortressLibrary.fss:137`) and `getter asExprString(): String` in the api (`Library/FortressLibrary.fsi:105`), the api's form for a getter with a body, as `Object`'s (`FortressBuiltin.fsi:36`). |
| `5c48cd0d9b` | 4, item 708 | The four asserts respelled once (table in section 6), and `run` and `run_out_WIcontains=PASS` in `ProjectFortress/one_library_tests/ComparisonTest1OneLibrary.test:4-5`. |
| `b30ab78626` | 5, R-1561 | `opr SQCAP(self, other:()->Comparison): Comparison` in the api's `Comparison` (`Library/FortressLibrary.fsi:110`), beside the eager meet and below the lazy `LEXICO`, as the component orders them (`Library/FortressLibrary.fss:146-147`). Cases: `ProjectFortress/tests/ComparisonSqcapWalk.fss:5`, `:12-14`. |
| `ab306b01a0` | 6, item 668 | 57 `ZZ32` constants beside `Char` in the one library's `FortressBuiltin`: api `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:528-589`, component `FortressBuiltin.fss:1020-1082`. The prelude's 53 carried with their values; the four isolate directionalities, `characterDirectionalityLeftToRightIsolate` 19, `...RightToLeftIsolate` 20, `...FirstStrongIsolate` 21, `...PopDirectionalIsolate` 22, the revival's addition (the harvest's Fable read, F6): JDK 25's `Character.getDirectionality` answers them (receipt J1; my own run of the same constants below). Cases: `ProjectFortress/tests/NativeHelperFamilyCharWalk.fss:50-74`, `:78-113`. |
| `99d8107fc3` | 6, item 669 | `backto`, `before` and `lastIndexOf` in `String`'s api (`Library/FortressLibrary.fsi:2748-2750`) and component (`Library/FortressLibrary.fss:4930-4945`), each as `upto` and `beyond` are written, with `BIG MAX` where they have `BIG MIN`. Cases: `ProjectFortress/tests/StringTests.fss`, `testLastOccurrence`. |
| `15e89cbc55` | 6, beyond item 669 | `String`'s `indexOf(c: Char): Maybe[\ZZ32\]` by `BIG MIN` over the string's own indices (`Library/Fortre
~~~~

## [S139] explorations/compile-ladder/rung-library-comparison-test-both-paths/SKEPTIC.md, "Fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-comparison-test-both-paths/SKEPTIC.md#Fixes'`

explorations/compile-ladder/rung-library-comparison-test-both-paths/SKEPTIC.md:7-43, 6465 bytes, cut at 2500.

~~~~
## Fixes

1. **`String.indexOf` raised on a rope where it should answer an index. A defect, settled.** `be03293baf`.
   - Found: the worker's body tested `c IN self`, then took `BIG MIN` over the units equal to `c` (`Library/FortressLibrary.fss:4948-4952` at `15e89cbc55`). At a character past U+FFFF the first finds the code point and no unit equals it, so a call that answered on the base now stopped the program. My `SuppIdx`, `rope = ("ab"^40) || "a" || char(128512) || "b"`, on both paths:

         base:             flat indexOf Just(1)    rope indexOf Nothing
         worker's head:    flat indexOf Just(1)    rope indexOf raises EmptyReduction: no identity, no elements
         after the fix:    flat indexOf Just(1)    rope indexOf Just(81)

     The worker's report filed the stop under R-914 as deferred and did not say that the base answered.
   - Fix: `indexOf(c: Char): Maybe[\ZZ32\] = self.asFlatString.indexOf(c)`, the form of `String`'s own `CASE_INSENSITIVE_CMP`. `FlatString`'s `indexOf` then alone decides the first index, where the worker's body decided it a second time.
   - Settled by: `reviews/harvest-items-2026-12-20.md`, section 9.4: "the carry also gives `String`'s `indexOf` the first index on every string, as `FlatString`'s already does and as the prelude's did", which the rung's section carries. The research names `BIG MIN` as the body (section 9.5); the answer it asks for is what `BIG MIN` misses here. The worker argues for the form, and calls the stop a defect.
   - Ways not taken: `BIG MIN` kept and the stop left to R-912's rung, which lands a new crash; a body in `CatString` and in `SubString`, two more places with index arithmetic of their own.
   - Test: `tests/StringPieces.fss`, `firstIndex`, its last assert. `harness-one.sh` on `StringPieces.fss` before the edit, after `Expected failure: StringPieces red in firstIndex, String.indexOf raising 'EmptyReduction' on the rope that ends in U+1F600 ...`:

         FortressException: EmptyReduction
         Tests run: 1,  Failures: 1,  Errors: 0

     After it: `OK (10 tests)`, the rung's five files, `StringPieces`, three more string programs and the expected failure below.

2. **The three string methods had no gated test on the compiled path. A correction of the tests, settled.** `248b2dd2c2`.
   - Found: the cases stood in the team's `StringTests.fss`, which compiles under neither library (`:68:43-49`), so nothing gated would see the api lose `backto`, `before` or `lastIndexOf`, the kind o
~~~~

## [S140] explorations/compile-ladder/rung-library-sqcap-rename/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-sqcap-rename/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-library-sqcap-rename/REPORT.md:9-20, 2569 bytes, cut at 2500.

~~~~
## What changed and why

The curator's P-189: the operator that combines two comparisons axis by axis, spelled `SYMMETRIC_PARTIAL` in the interpreter's library (2007) and `SQCAP` in the compiler's prelude (2011, its rule stated at `CompilerBuiltin.fss:1438-1440`), is `SQCAP` everywhere. Commits on `wip/rung-library-sqcap-rename`, base 2350a5d511:

1. **348130e17c, the rename, with R-1473's expected failure promoted.** `git grep -nw SYMMETRIC_PARTIAL -- . ':!explorations'` printed 42 lines in six files on the base; each is renamed, 45 occurrences on 41 lines of five files plus the promoted test's comment, and the same command now prints nothing. Every value is kept: each line computes what it computed (`git diff --word-diff=porcelain` shows only `-SYMMETRIC_PARTIAL`/`+SQCAP` pairs and the test's two lines). `tests/XXXComparisonSqcapWalk.fss` (no `.test`) became `tests/ComparisonSqcapWalk.fss`, component renamed, its comment stating the rule without the old spelling. The doc comment of the meet in `Library/FortressLibrary.fss:141-144` names no spelling and stays.
2. **ed799fcf8e, the team's test named in place** (`tests=../library_tests/ComparisonTest1`, `link`): the section's form, without its `run` (below). Superseded by step 4.
3. **c57fa04b8e, step 7's list:** `tests/ComparisonSqcapWalk.fss` joins `explorations/compile-ladder/gate/suite-compiled.tsv` under the one library.
4. **bd55efb79b, fork X6's fall-back:** the team's `library_tests/ComparisonTest1.fss` moves unchanged into `one_library_tests/`, `library_tests/Comparison.test` keeps `ComparisonTest2`, and `one_library_tests/ComparisonTest1OneLibrary.test` links it (`tests=ComparisonTest1`, `link`) under the one library.

No Java, Scala or grammar changed; the library's only change is the rename.

**The goal, and what shows it met.** The change makes true: the one library spells the comparisons' meet `SQCAP`, so that `LessThan SQCAP GreaterThan` is `Unordered` on both paths under the one library, and no file outside `explorations/` spells it `SYMMETRIC_PARTIAL`. A program observes the first half: `tests/ComparisonSqcapWalk.fss`, R-1473's expected failure, promoted and seen red on the base and green after, under walk and compiled on the one library; and the team's `ComparisonTest1`, whose 16 `SQCAP` asserts now check and link on the one library. No program observes the second half, a name's absence: `git grep -nw SYMMETRIC_PARTIAL -- . ':!explorations'` printing nothing shows it. As the section says, 
~~~~

## [S141] SKEPTIC.md, "The byte oracle"

`facts-extract.sh 'doc:SKEPTIC.md#The byte oracle'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 320 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The byte oracle                             NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The byte oracle -> no such file: SKEPTIC.md

facts-extract: end of par

## [S142] explorations/compile-ladder/rung-compiled-cell-access-emitter/REPORT.md, "What the oracle's corpus emits, and the atomic programs beside it"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-cell-access-emitter/REPORT.md#What the oracle's corpus emits, and the atomic programs beside it'`

explorations/compile-ladder/rung-compiled-cell-access-emitter/REPORT.md:76-101, 2842 bytes, cut at 2500.

~~~~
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

So every path of the emitter (the two accesses, by the four reaches at the asked route and by t
~~~~

## [S143] explorations/compile-ladder/rung-compiled-cell-access-emitter/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-cell-access-emitter/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-cell-access-emitter/REPORT.md:11-44, 3521 bytes, cut at 2500.

~~~~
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

Sizes (lines of each class, closing brace included; `git show 
~~~~

## [S144] Specification/advanced/overloading.tex, "Principles of Overloading"

`facts-extract.sh 'doc:Specification/advanced/overloading.tex#Principles of Overloading'`

Specification/advanced/overloading.tex:34-180, 7789 bytes, cut at 2500.

~~~~
\section{Principles of Overloading}
\seclabel{principles-overloading}

Fortress allows multiple functional declarations of the same name to
be declared in a single scope.  However, recall from \chapref{names}
the following shadowing rules:
\begin{itemize}
\item
dotted method declarations shadow top-level function declarations with
the same name, and
\item
dotted method declarations provided by a trait or object declaration
or object expression
shadow functional method declarations with the same name that are
provided by a different trait or object declaration
or object expression.
\end{itemize}
Also, note that a trait or object declaration
or object expression must not have a
functional method declaration and a dotted method declaration with the
same name, either directly or by inheritance.
Therefore, top-level functions can overload
with other top-level functions and functional methods, dotted methods with
other dotted methods, and functional methods with other functional methods
and top-level functions.

Overloading functional declarations allows the benefits of polymorphic
declarations.  However, with these benefits comes the potential for
ambiguous calls at run time.  Fortress provides overloading rules for the
\emph{declarations} of functionals to eliminate the \emph{possibility}
of ambiguous calls at run time, whether or not these calls actually
appear in the program.

For each functional application expression, it should be a static error
if there does not exist a statically most applicable declaration for
that expression.
Furthermore, these rules are checked statically.
In fact, the overloading rules
in Fortress allow the compiler to identify the
statically most specific declaration for a particular call.  Therefore
an implementation strategy may be used in which the statically most
specific declaration is identified statically, and the runtime
dispatch mechanism need only consider dispatching among that
declaration plus declarations that are more specific than that
declaration (proof of this is given in \secref{proof-overloading-resolution}).
One case is an exception.
Where the static type of a call's argument stands between a trait with a
\KWD{comprises} clause and its listed types, several declarations applicable to
the static call may each have no other applicable declaration more specific
than them (\secref{more-specific-rule}).
Such a call is not a static error: it dispatches to a declaration no less
specific than each of them, and where they
~~~~

## [S145] explorations/reviews/architecture-debt-2026-12-22/phases.md, "1. What was measured"

`facts-extract.sh 'doc:explorations/reviews/architecture-debt-2026-12-22/phases.md#1. What was measured'`

explorations/reviews/architecture-debt-2026-12-22/phases.md:22-43, 2545 bytes, cut at 2500.

~~~~
## 1. What was measured

Everything else in this report is read in the code, or is my judgement where it says so.

**Machine.** 4 CPUs; Intel(R) Xeon(R) Processor @ 2.10GHz, family 6, model 207, 2100.000 MHz; booted 2026-12-22 06:20:50; JDK 25; `FORTRESS_THREADS=1`; load 3.6 to 4.1 from other workers; my runs at `nice 19`. So the seconds are rough, and M2's clock time says little: its processor time is 4.9 s against M1's 6.6 s. The bytes are exact.

**The program**, ten lines: a top-level `var total: ZZ32 := 0`, a local `k: ZZ64 = 7`, `total := total + 5` and two `println`s. It was compiled by the base build at `e95e207f4e`, through `old-fortress.sh`, into private copies of the caches, with `-Dfortress.astio.logfile=F`. That property logs each read and write of a cache entry with its nanoseconds (`nodes_util/ASTIO.java:46-88`).

| run | whole compile | reading apis | reading the library component's tree |
|---|---|---|---|
| M1, prelude, the caches as built | 4.2 s | 0.44 s | 0.96 s (`CompilerBuiltin.tfs`, 8.3 MB) |
| M2, prelude, less two files: `CompilerBuiltin-*.tfs` and `CompilerLibrary-*.tfs` in `analyzed_cache` | 4.6 s | 0.69 s | none |
| M3, one library, the caches as built | 7.2 s | 1.16 s | 2.23 s (`FortressLibrary.tfs`, 30.6 MB) |

**M1 against M2: the same source and the same build give different class files.** Both classes of the program differ (`jarcmp.py`). `NumPlace$total.<clinit>` holds, in M1 and then in M2:

    iconst_0 ; invokestatic FZZ32.make:(I)LFZZ32;
    getstatic NumPlace."\=numeral\%coercion\%0" ; dup ; ifnonnull ; pop ; invokestatic NumPlace."\=numeral\%init\%0"

**M4, the library itself.** I counted the numeral places kept as static fields in the fourteen jars that `OneLibraryComponents.test` writes, in a base-side folder of the byte oracle. `FortressBuiltin`, which is compiled before `FortressLibrary`, has 34 of them at `ZZ32` (27), `ZZ64` (5) and `RR64` (2), types whose numerals are JVM constants elsewhere. No component compiled after `FortressLibrary` has one. `FortressLibrary` itself has 41 at `ZZ` and one at `QQ`, which no JVM constant can hold.

**M5, where the check's time goes.** An existing JFR recording of the count stage, made in climb batch 42's run 4: 13,348 samples. `IndexBuilder` is on the stack in 9 of them, all of name binding in 272, the parser in 117 and the cache's reader and writer in 75. Most stacks are cut at the recording's depth, deep in the checker's recursion, so these counts cover the shallow phases 
~~~~

## [S146] explorations/reviews/architecture-debt-2026-12-22/codegen.md, "7. The standing items"

`facts-extract.sh 'doc:explorations/reviews/architecture-debt-2026-12-22/codegen.md#7. The standing items'`

explorations/reviews/architecture-debt-2026-12-22/codegen.md:238-267, 3841 bytes, cut at 2500.

~~~~
## 7. The standing items

**Defects read in the code; no run shows them.**
- R-1576's cause, as G7 gives it (`NumeralCoercionFold.java:91-125`).
- An overloaded function's name as an operator's operand is not told its receiving arrow type (`CodeGen.java:7068-7091` has no `receiveAt`, where `evalArg` has one).
- `CodeGen`'s copy constructor does not share `coverAnswers`, so each nested scope starts that memo again. It costs time only.

**Sentences of the specification made false.** None: no source changed.

**Decisions.**
1. N1 is reported again, as G4, though the brief leaves out what the earlier review named, because its evidence and its place changed.
2. Each row is counted under one root. R-1170 and R-1171 fit G1 and G4 and are under G4, and the tuple rows that G1 cites are not in its count. The alternative, counting a row twice, would raise G1.
3. I ran small Java programs, two to four seconds each at the lowest priority: counts over one existing jar, and one model of `getStackTrace`. I ran no compile, so G10's share of a compile is an estimate.

**For FACTS** (hand-overs; none is in the record).
1. **Of the methods with code in the one library's `FortressLibrary` jar, initializers left out, 4,331 of 8,379 only load their parameters, make one call and return.** Compiled path. Limits: one jar, climb batch 42c's gate, 2026-12-20; casts allowed. The wrong choice without it: an unboxed twin of a forwarder thought rare. Evidence: the appendix's program, one run. Detail: G4.
2. **The dispatch methods of that jar with a generic arm have a median of 218 bytes and a largest of 2,872, 34 of 115 over HotSpot's 325-byte limit for inlining a hot method; 8 of 135 without one are over.** Limits: as 1; the second group counts any method with two type tests. The wrong choice: a new test in a dispatch method taken as free. Detail: G5.
3. **The code generator builds a Java stack trace as text for each instruction that it writes, constant loads apart, with debugging off.** `CodeGenMethodVisitor`'s `visit…Insn` methods. Read in the code and its bytecode; its cost in a compile is not measured. The wrong choice: a slow compile sought elsewhere. Detail: G10.
4. **A numeral at a built-in type is folded only where `analyzed_cache` holds an entry of the library's component no older than its source.** Read; it explains R-1576's four observations; no run checks it. The wrong choice: two timings or two jars compared from caches in different states. Detail: G7.

**Commands.** The 
~~~~

## [S147] explorations/reviews/architecture-debt-2026-12-22/codegen.md, "G4. Seven passes decide which methods a class holds"

`facts-extract.sh 'doc:explorations/reviews/architecture-debt-2026-12-22/codegen.md#G4. Seven passes decide which methods a class holds'`

explorations/reviews/architecture-debt-2026-12-22/codegen.md:113-128, 3007 bytes, cut at 2500.

~~~~
### G4. Seven passes decide which methods a class holds

**What is wrong.** Which method answers at which signature in a class is decided by `dumpMethodChaining`, `dumpOverloadedMethodChaining`, `overrideBridges`, `laterSupertraitBridges`, `tupleElementsMethods`, `narrowingBridges` and the dispatch methods (`CodeGen.java:859-2255`). Each asks the checker for all inherited methods and filters them by its own rule. They meet only in the class writer, which drops a bridge whose name and signature are taken (`CodeGenClassWriter`). The architecture review named this as N1 and put it in the clean-up pile, since the forwarders "go through one funnel". I report it again because two facts change its place:

- **There is no one funnel.** Seven writers emit forwarders today: `InstantiatingClassloader.forwardingMethod`, `tupleElementsBridge` (`:1046`), the body in `tupleElementsMethods` (`:1561`), `genericNarrowingFinder` (`:1659`), `functionalForwardingMethod` (`:4751`), `forwardToMember` (`:10457`) and `forwardToPrincipal` (`:10493`). An unboxed twin added where that review says, in `generateForwardingFor` and `tupleElementsBridge`, reaches the first two.
- **Forwarders are half of the code.** 4,331 of the 8,379 methods in the library's jar, initializers left out, load their parameters, make one call and return (measured). Each one with a flat type in its signature gets a twin.

**What it has cost.** 27 rows, 5 open: R-565, R-571, R-724, R-732, R-733, R-790, R-990, R-992, R-1091, R-1099, R-1106, R-1138, R-1140, R-1149, R-1170, R-1171, R-1230, R-1234, R-1244, R-1281, R-1351, R-1357, R-1363, R-1368, R-1435, R-1457, R-1464. Twelve of the 60 commits change these passes, as many as change G1's searches. The history shows the pattern: a program found a missing bridge, the fix added a pass for that shape, and the next program found the next shape. `laterSupertraitBridges` now needs a comment of 19 lines to say which cases the other passes leave to it (`:1454`).

**The design.** One plan for each class: a table from name and signature to what stands there, which is a body, a dispatch over a set, a forward to an entry (G1), or abstract. One function computes it from one list of inherited declarations at the type's instance. One writer writes it. A gap in the plan is an error when the class is written, not when it runs.

**Steps.** 1: compute the plan beside today's passes, and compare it with what they wrote, over both libraries and the tests. 2: write from the plan and dele
~~~~

## [S148] explorations/reviews/architecture-debt-2026-12-22/codegen.md, "G5. Each dispatch method carries its own copy of type inference"

`facts-extract.sh 'doc:explorations/reviews/architecture-debt-2026-12-22/codegen.md#G5. Each dispatch method carries its own copy of type inference'`

explorations/reviews/architecture-debt-2026-12-22/codegen.md:130-140, 1923 bytes.

~~~~
### G5. Each dispatch method carries its own copy of type inference

**What is wrong.** `OverloadSet.generateCall` is one method of 502 lines (`OverloadSet.java:1534`). For a generic arm it writes, as bytecode in the dispatch method, the whole inference of the arm's static arguments: the lower bounds, the comparisons, the joins, the upper bounds, the array of descriptors (`:1670-2000`). It is a third inference beside the checker's and walk's, it can be tested only through whole programs, and one case throws "not implemented".

**What it has cost.** 16 rows, 7 open: R-411, R-413, R-493, R-495, R-496, R-538, R-699, R-1212, R-1278, R-1300, R-1353, R-1354, R-1364, R-1437, R-1568, R-1587. `generateCall` was changed by 11 commits, more than any other method of the two files (by the method that git names above each change). In size (measured): the 115 dispatch methods with a generic arm have a median of 218 bytes and a largest of 2,872, and 34 of them are over 325 bytes, where HotSpot's optimizing compiler stops inlining a hot method. Of the 135 without one, 8 are over. (The second group counts every method with two type tests, so a few `typecase`s are in it.) F-302 and F-501 show what that limit costs microGPT.

**The design.** The arms as data beside the dispatch method, which rung C3 plans anyway for the loader. The method keeps its type tests for plain arms. For a generic arm it calls one run-time function with the arm's data and the arguments, and that function infers, checks the bounds and returns the instance. It is ordinary Java with unit tests, and R-1587's size condition gets a place to be tested.

**Size and risk.** 1.5 rungs, in or right after C3. Medium risk: the generic arms are on hot paths until the loader chooses statically, so it must be timed before it lands. That the shorter methods help the inliner is my inference.

**For unboxing.** It gains from it, and does not wait for it.
~~~~

## [S149] explorations/perf-probes/checker-library-growth/REPORT.md, "3. The causes"

`facts-extract.sh 'doc:explorations/perf-probes/checker-library-growth/REPORT.md#3. The causes'`

explorations/perf-probes/checker-library-growth/REPORT.md:61-137, 5817 bytes, cut at 2500.

~~~~
## 3. The causes

| cause | none | four | rise | share | CPU s, none, four | patched: none, four |
|---|---|---|---|---|---|---|
| 1 the type of a reference | 172.8 | 294.4 | +121.5 | 55.3 % | 29.1, 46.1 | 4.4, 4.5 |
| 2 the coercions of a type | 19.3 | 57.7 | +38.3 | 17.4 % | 3.7, 10.1 | 0.0, 0.0 |
| 3 the ranking of candidates | 14.2 | 44.3 | +30.2 | 13.7 % | 5.9, 15.2 | 0.8, 1.2 |
| 4 duplicates beside the implicit library | 4.0 | 13.2 | +9.2 | 4.2 % | 3.5, 7.9 | 2.0, 5.0 |
| 5 the coercion of an argument | 6.7 | 15.3 | +8.6 | 3.9 % | 3.7, 6.5 | 3.0, 4.0 |
| 6 the return types of a pair | 88.2 | 92.1 | +3.9 | 1.8 % | 38.9, 42.5 | 49.6, 50.7 |
| 7 the duplicates of an overload set | 17.5 | 20.8 | +3.3 | 1.5 % | 10.0, 11.4 | 7.2, 7.8 |
| 8 the overloading rules of a pair | 18.6 | 19.9 | +1.3 | 0.6 % | 8.6, 9.5 | 13.1, 13.8 |
| everything else | 41.6 | 45.0 | +3.4 | 1.6 % | 35.5, 38.7 | 40.4, 43.4 |
| all | 383.0 | 602.7 | +219.7 | | 138.9, 187.9 | 120.5, 130.4 |

(Millions of nodes. `tools/compare-counts.py` prints this table and the events below from the runs' outputs.) By CPU time, causes 1 to 3 are 67 % of
the rise, 4 and 5 another 15 %, and 6 to 8 12 %.

The amounts behind them:

| event | none | four | eight |
|---|---|---|---|
| calls and operators checked in the component | 3,314 | 3,422 | 3,502 |
| their candidate declarations | 27,932 | 39,422 | 52,964 |
| declarations of `=` that a reference in the component reaches | 68 | 118 | 168 |
| pairs of types compared for the references' types | 1,714,516 | 4,662,620 | 9,896,212 |
| rankings of two candidates | 33,703 | 60,390 | 98,925 |
| questions for a type's coercions | 46,048 | 95,827 | 167,879 |
| arrows built to answer them | 132,981 | 449,613 | 1,059,336 |
| different types asked about | 148 | 167 | 189 |
| arguments offered to a coercion | 19,285 | 31,321 | 45,625 |

The number of calls barely moves. Each call costs more, because it meets more declarations and more coercions.

### 3.1 The type of a reference

A reference to a function or an operator gets the intersection of its declarations' types as its own type (`typechecker/impls/Functionals.scala:2519`,
`useful/SExprUtil.scala:124-151`). `TypeSchemaAnalyzer.removeDuplicates` (`types/TypeSchemaAnalyzer.scala:330`) first drops the types that are written alike.
It compares each type with each one before it. Where either has static parameters, a comparison instantiates one of the two, which copies its tree twice
(`:287-323`).

- **It grows with
~~~~

## [S150] explorations/reviews/checker-explained-2026-12-22.md, "3. One use of `=`"

`facts-extract.sh 'doc:explorations/reviews/checker-explained-2026-12-22.md#3. One use of `=`'`

explorations/reviews/checker-explained-2026-12-22.md:34-66, 4722 bytes, cut at 2500.

~~~~
## 3. One use of `=`

### 3.1 Which declaration, and the rule

- **In reach: 109 declarations** against the one library, 12 against the prelude (`addOverloadings of = with 109 declarations`). By `grep -cE '^\s*(abstract |override )*opr =\s*\('` over the two interfaces `Library/FortressLibrary.fsi` and `LibraryBuiltin/FortressBuiltin.fsi`: 67 and 40.
- **Chosen: `opr =(self, b:ZZ32):Boolean` in `ZZ64`**, `Library/FortressLibrary.fsi:725`. Read in the checked tree (`-Dclg.dump`): the operator's `_exprType` names that line, and the `7` is a `TraitCoercionInvocation` at `ZZ32`. 7's default type is `ZZ32`.
- **Why declarations must be compared.** The specification asks for the most specific declaration that fits: "the most specific applicable declaration is chosen, if any" (`Specification/basic/overloading.tex`, the chapter's opening), with "more specific" defined on two declarations at a time (section "Overloading Resolution"). Where only conversions make declarations fit, "more specific" needs three questions on two types: exclusion, conversion, and "rejects", over all conversions into a type (`basic/conversions-coercions.tex`, "Coercion Resolution"). And a set of declarations must be free of ambiguity "whether or not these calls actually appear in the program", decided "by comparing declarations pairwise" (`Specification/advanced/overloading.tex`, "Principles of Overloading"). That last comparison is owed once for a set, where it is declared, not at each use.
- **The type of a function value** is "an arrow type (or possibly an intersection of arrow types)" (`basic/types-vals-vars.tex:414-416`). No rule asks that the intersection be free of duplicates.

### 3.2 The questions at the use, and their number

Counted by the probe's counters, `count-compile.sh`, `counts.txt`:

| | prelude, one use | one library, one use | one library, two uses | one use, patched | two uses, patched |
|---|---|---|---|---|---|
| declarations of `=` | 12 | 109 | 109 | 109 | 109 |
| comparisons for the type of a reference, all names | 312 | 23,568 | 47,136 | 628 | 1,256 |
| of them for `=`: 4 × n(n-1)/2 | 264 | 23,544 | 47,088 | | |
| rankings of two candidates asked | 6 | 677 | 1,354 | 677 | 1,354 |
| questions for the conversions into a type (different ones) | 24 (13) | 1,088 (50) | 2,175 (50) | 1,051 (50) | 1,114 (50) |
| conversion signatures built | 51 | 5,516 | 11,025 | 52 | 52 |
| million steps, the program | 0.05 | 2.86 | 5.64 | 0.41 | 0.48 |

- **The type of the reference** 
~~~~

## [S151] explorations/perf-probes/checker-library-growth/REPORT.md, "4. The checks of each expression"

`facts-extract.sh 'doc:explorations/perf-probes/checker-library-growth/REPORT.md#4. The checks of each expression'`

explorations/perf-probes/checker-library-growth/REPORT.md:139-160, 1849 bytes.

~~~~
## 4. The checks of each expression

The coordinator asked for this count, for finding 2 of `explorations/reviews/architecture-debt-2026-12-22/checker.md`: that operands are checked two or three times at each
nesting level. Counted over FortressLibrary's component, an expression being one place in the source with one node class:

| | none | four |
|---|---|---|
| expressions | 14,278 | 14,728 |
| checks | 18,794 | 19,420 |
| checks for each expression | 1.32 | 1.32 |
| checked once | 10,675 | 11,037 |
| checked twice | 3,246 | 3,294 |
| checked three times or more | 357 | 397 |

- **It explains none of the rise.** The checks grew by 3.3 %, as the expressions did, by 3.2 %.
- **It is a constant factor on the causes.** References are checked 1.76 times each, in both libraries, so it multiplied cause 1 by that much.
- **The repeats are real.** In the library the most is 13 checks of one expression, a reference at `Library/FortressLibrary.fss:3553`. `programs/NestedChecks.fss` nests one form in itself. In a loose
  juxtaposition of numbers, `a (a (a a))`, the operand at level k is checked k+1 times: 3, 5 and 7 times at the bottom of 2, 4 and 6 levels. A chain of nine `+` written without parentheses checks its innermost sum 9 times.
  A nested `+` with its parentheses is checked once, and a nested call `g(g(a))` has its function checked twice at any depth.
- **So the claim holds that operands are checked again at each level, but the checks add up and do not multiply**, in the forms that I tried: the work under n levels grows with the square of n. I did not try the tight juxtaposition of
  functions, subscripts, reductions or function expressions.
- In the library, only 584 of the checks are of a node that already holds a type. The rest of the repeats start again from the operands as written, or from a new node around them.
~~~~

## [S152] explorations/reviews/disk-caches-2026-12-22/REPORT.md, "2.3 How an entry is judged valid, and what that does not promise"

`facts-extract.sh 'doc:explorations/reviews/disk-caches-2026-12-22/REPORT.md#2.3 How an entry is judged valid, and what that does not promise'`

explorations/reviews/disk-caches-2026-12-22/REPORT.md:121-146, 1991 bytes.

~~~~
### 2.3 How an entry is judged valid, and what that does not promise

A tree is valid if no source that it depends on has a **later date** than the entry's file. It depends on its own source and on the sources of the apis that it imports, at any depth (`GraphRepository.java:576-640`). For Java classes, the hash in `depends/` is compared (`ForeignJava.java:644`).

So a valid entry does **not** promise that:

- a jar exists, or that the jar there was made from this source;
- the entry went through all phases;
- the source is the one that it was made from: an older file goes unseen;
- the compiler that made it is today's: `ant` compares the stamp for the two default folders, `harness-one.sh` for its own, and no `fortress` command does;
- it was made with the library that is selected now;
- the facts that its class files took from other components still hold;
- the file is complete;
- an api that a root api of the library imports is unchanged (3.2, item 3).

**What happens then:**

| the entry is | what the reader does |
|---|---|
| missing or stale, asked for through the repository | the unit is analysed again. Right |
| missing or stale, read by the numeral fold or by the frames | the code generator does without it. Silent |
| missing, a jar | `compile` says nothing and exits 0. `run` stops: "Could not load" |
| half written | taken as valid. Each later run stops with "bug! Error reading node type ...", until the file is deleted by hand |
| written by two processes at once | not run, since one JVM at a time was allowed. By reading, a reader can meet a half-written file, and two writers mix their bytes. The project's rule, one folder for one agent, avoids it |

**The question "is this fresh?" is answered in eight places**, each in its own way: `GraphRepository.java:244`, `:283` and `:614`; `DerivedFiles.java:35`; `NumeralCoercionFold.java:114`; `ManglingClassWriter.java:107`; `ForeignJava.java:644`; and the macros of `build.xml`. P-204 is about such decisions.
~~~~

## [S153] explorations/reviews/disk-caches-2026-12-22/REPORT.md, "3.3 What runs"

`facts-extract.sh 'doc:explorations/reviews/disk-caches-2026-12-22/REPORT.md#3.3 What runs'`

explorations/reviews/disk-caches-2026-12-22/REPORT.md:198-204, 940 bytes.

~~~~
### 3.3 What runs

1. **Edit, `typecheck`, `compile`, `run`: the old program.** R-757 knew the case with no jar, which stops. With an older jar in place, it runs, in silence.
2. **Two programs of one name.** `a/Twin`, `b/Twin`, `a/Twin` compiled again: `run` prints "the program of folder b". The third compile wrote nothing.
3. **An older file.** After `cp -p` of an older `Step.fss`, `compile` writes nothing and `run` prints the replaced text.
4. **A component edited, its user compiled.** `compile` of the user exits 0, and the old body runs. `link` builds the edited component (`e12`: 42, then 1042). By the specification, `compile` compiles one component, so this is a rule to know, not a defect.
5. **One private folder, two libraries.** `Greeting` compiled with the prelude, with the one library, and with the prelude again: the folder keeps the one library's jar, and the last compile says nothing (`scripts/e7-both-libraries.sh`).
~~~~

## [S154] explorations/reviews/disk-caches-2026-12-22/REPORT.md, "2.2 Names and contents"

`facts-extract.sh 'doc:explorations/reviews/disk-caches-2026-12-22/REPORT.md#2.2 Names and contents'`

explorations/reviews/disk-caches-2026-12-22/REPORT.md:112-119, 1194 bytes.

~~~~
### 2.2 Names and contents

- A tree's name is the unit's name and 31 bits of a hash of its source's **absolute path** (`compiler/NamingCzar.java:263-265`). The tree also holds that path in its positions. So an entry is good for one checkout at one place on the disk.
- A jar's name is the component's name **alone** (`compiler/codegen/CodeGen.java:482`).
- A tree is a text dump made by reflection. It is written in place, with no temporary file (`nodes_util/ASTIO.java:115-120`), as are jars, wrappers and `global.map`.
- An entry holds nothing about itself: not its phase, not the library, not the compiler, not the date or content of its source.

**Is a tree that is read back the tree that was written?** Yes, but for one known fault. I wrote and read back 418 units, the prelude and the test programs, and compared 2.8 million nodes, every field by reflection. Only each node's random number differs (`scripts/RoundTrip.java`). And 404 programs compiled against apis analysed in the same JVM gave the jars that they give against apis read from the folder (`scripts/e3-freshapis.sh`). The known fault is the parentheses of a DSL grammar's template (R-1468). My units held no such template.
~~~~

## [S155] explorations/reviews/disk-caches-2026-12-22/REPORT.md, "1. What is in the folder, who made it, and why"

`facts-extract.sh 'doc:explorations/reviews/disk-caches-2026-12-22/REPORT.md#1. What is in the folder, who made it, and why'`

explorations/reviews/disk-caches-2026-12-22/REPORT.md:43-74, 6792 bytes, cut at 2500.

~~~~
## 1. What is in the folder, who made it, and why

The folder is `CACHES`, worked out at `repository/ProjectProperties.java:299-302`. With `FORTRESS_LIBRARY=one` it is `default_repository/caches-one/`, a second set of the same folders. The sizes are those of the base build: the prelude's five components compiled, one program walked.

| folder or file | what it holds | files, bytes | made by, when | the reason then | does it hold? |
|---|---|---|---|---|---|
| `analyzed_cache/` | the compiled path's tree of each api (`.tfi`) and component (`.tfs`) after its phases | 11; 13,499,255 | Eric Allen's file repository, 2007-10 (`1575965224`); the name, David Chase, 2008-01 (`965782acbe`) | "for use with the static front end" | yes for apis. A component's tree is read back only by the numeral fold and as a sign that the component is up to date |
| `analyzed_cache/depends/` | for a unit with an `import java`: the Java classes, each with a hash of its public methods' types | 3; 1,464 | David Chase, 2009-01 (`6491c6b529`) | "more dependence checking on foreign imports": a Java class has no usable date | yes. It is the one place that records what was read, by content |
| `interpreter_cache/` | walk's tree of a component after its last rewriting | 14; 12,459,424 | David Chase, 2008-01 (`2b4d10a2de`), for the rewritten tree 2008-10 (`e69f7deda1`) | "Intepreter now runs from caching fortress repository"; "added caching of rewritten AST" | yes |
| `interpreter_parsed_cache/` | walk's tree of each api and component before that rewriting | 30; 16,828,851 | David Chase, 2009-05 (`fd9420c578`), "Split repositories in two" | the two paths have two libraries that share names. Three months earlier, Sukyoung Ryu: "We seem to have an inconsistent cache during ant testing: the compiler tests use ProjectFortress/CompilerBuiltin.String and the other tests use Library/FortressLibrary.String." (`72a4bd3ee1`) | until the switch-over. After it, one library is left |
| `bytecode_cache/` | one jar for each compiled component. Walk also writes a loose class there for a program's own `import java` (`interpreter/env/ClosureMaker.java:47-48`, read) | 5; 430,882 | the name, Michael Spiegel, 2008-06, for walk's name tables; for Fortress code alone since 2009-02 (`022ddcbbce`, Sukyoung Ryu) | the output of the compile | yes, and it is no cache |
| `nativewrapper_cache/` | generated classes between Fortress values and the Java helpers | 19; 64,300 | Christine Flood, 2009-01 (`e5321f202d`), apart si
~~~~

## [S156] explorations/representation-design/05-variance.md, "2. What each path does today"

`facts-extract.sh 'doc:explorations/representation-design/05-variance.md#2. What each path does today'`

explorations/representation-design/05-variance.md:46-107, 6254 bytes, cut at 2500.

~~~~
## 2. What each path does today

Observed on the base build of `e95e207f4e`, against the compiler's prelude, at one thread. `perf-probes/variance/run.sh` prints all of it. Class names are shortened here: `C⟦Dog⟧` stands for `CovRead$C⟦CovRead$Dog⟧`.

### 2.1 The upcast at run time

All the programs share `trait C[\covariant S\] getter item(): S end` and `object CImpl[\S\](item: S) extends C[\S\]`. A `CImpl[\Dog\]` is used as a `C[\Animal\]`.

| the use | program | compiled |
|---|---|---|
| bound, passed, returned, held in a field | `CovBind` | runs: "bound, passed and held" |
| a dotted call, `a.item` | `CovRead` | dies: `IncompatibleClassChangeError`, "Class CImpl⟦Dog⟧ does not implement the requested interface C⟦Animal⟧" |
| the same at two representations, a `C[\ZZ32\]` read as a `C[\Number\]` | `CovNumber` | dies alike |
| in a generic function stamped at `T := Animal` | `CovGeneric` | passes as a `T`; dies at the call on a `C[\T\]` |
| a `typecase` clause at `C[\Animal\]` | `CovTypecase` | **silent**: "no C of Animal" |
| dispatch from a call typed at `Object`, with an arm at `C[\Animal\]` | `CovDispatch` | **silent**: "the arm at Object" |
| a `C[\C[\Dog\]\]` read as a `C[\C[\Animal\]\]` | `CovNested` | dies at the first call |
| the contravariant twin, a `D[\Number\]` called as a `D[\ZZ32\]` | `ContraNumber` | dies alike |

Walk refuses the binding itself: "RHS expression type CImpl[\Dog\] is not assignable to LHS type C[\Animal\]". Its `typecase` answers as the compiled one does.

**Why passing works and calling does not.** The JVM's verifier takes any reference where a descriptor names an interface. Only four things look at the interface: a call through it, `instanceof`, `checkcast`, and the descriptors' subtype test, which asks `Class.isAssignableFrom` (`compiler/runtimeValues/RTTI.java:25-29`). `JvmShapes.java` shows each on hand-made classes. So the upcast itself needs no code, and the names of static types in descriptors can stay as they are.

**A class is checked everywhere.** `value object Tag[\covariant S\](x: RR64)` passes the checker, and the program that hands a `Tag[\Dog\]` to `read(t: Tag[\Animal\])` fails verification at load, `VerifyError`: the type `Tag⟦Dog⟧` "is not assignable to" `Tag⟦Animal⟧` (`CovObject`). So the JVM gives an object's class no variance at all.

### 2.2 What the checker takes

- **It refuses rightly** a method of a covariant trait that takes the parameter (`CovDirect`), and two overloads 
~~~~

## [S157] explorations/representation-design/05-variance.md, "2.3 What the run time already holds"

`facts-extract.sh 'doc:explorations/representation-design/05-variance.md#2.3 What the run time already holds'`

explorations/representation-design/05-variance.md:78-86, 1060 bytes.

~~~~
### 2.3 What the run time already holds

- **The descriptors answer the static arguments.** The descriptor class of `CImpl` answers `C`'s first argument, and the descriptors of the stems extend each other as the traits do. `RttiProbe` asks the real descriptors of `CovRead` a structural question: is the stem `C`, and is the value's argument below the wanted one? Its answers beside today's test:

      CImpl of Dog under C of Animal: the arguments nest true; today's test on C of them false; the structural test true
      CImpl of Animal under C of Dog: the arguments nest false; today's test on C of them false; the structural test false
      CImpl of ZZ32 under C of Number: the arguments nest true; today's test on C of them false; the structural test true

- **The translation data has the place for the mark, and holds 0:** `(trait,[(type,S, 0)])` for `C[\covariant S\]`. The loader already reads this data for the owner of a call that stamping renames, to choose `invokeinterface` or `invokevirtual` (`runtimeSystem/MethodInstantiater.java:244-256`).
~~~~

## [S158] explorations/representation-design/05-variance.md, "1. The words, and the rule in the team's words"

`facts-extract.sh 'doc:explorations/representation-design/05-variance.md#1. The words, and the rule in the team's words'`

explorations/representation-design/05-variance.md:16-44, 4542 bytes, cut at 2500.

~~~~
## 1. The words, and the rule in the team's words

- **stem**: a generic trait without its arguments, `C` of `C[\Dog\]`.
- **instance**: the class or interface that the loader stamps from a template at given arguments. `C⟦Dog⟧` is the interface of `C[\Dog\]`.
- **a type fixes its instance** where every value of the type implements the type's own stamped interface. Without variance, every type does. With it, `C[\Animal\]` does not: a value of it can be a `CImpl⟦Dog⟧`, which implements `C⟦Dog⟧` alone.
- **exact entry**: a method of an instance, at the instance's own types, as `item()LDog;`, with its unboxed twin where document 1 gives one.
- **general entry**: a method that every instance of a stem answers, whose varying positions hold boxes, as `item()LAny;`.
- The words of documents 1 and 2 hold here: slot, layout, flat, box, leaf type, stamping, the pass, boxed and unboxed entry.

**The rule.** The team's 2012 restart of the specification gives it (`Documentation/Specification/Prose/Language/types.tick:322-339`): "A static parameter of a trait declaration may be declared with the `covariant` modifier." One instantiation is a subtype of another "if the argument instantiating each covariant parameter in the first instantiation is a subtype of the corresponding argument in the second instantiation, and the argument instantiating each non-covariant parameter is the same in both". P-25 cites this chapter as the designers' later word.

What the sources say beside it:

| point | the restart, 2012 | the POPL 2019 paper | the parser and the checker |
|---|---|---|---|
| which parameters vary | a trait's (`types.tick:322-323`) | a trait's; those of objects "are always invariant" (`Papers/Variance/lang.tex:113-115`) | any: the modifier on an object passes (section 2.2) |
| `contravariant` | not there; an arrow's parameter type is invariant, and a coercion "replaces what in some languages is handled by contravariance" (`:490`, `:531`) | there, with arrows contravariant in their domain | there |
| two instances above one type | exclude each other only where covariant arguments do (`:355-360`); a type below two needs one instance below both (the note, `:361-376`) | the same, as the Ancestor Meet Rule (`lang.tex:371-397`) | every pair of different arguments excludes (R-850) |
| run time | nothing | dispatch needs "the static types of method invocations" (`motiv.tex:320-321`) | nothing |

- An object type "has no strict subtype other than `Bottom`" (`types.ti
~~~~

## [S159] explorations/reviews/checker-explained-2026-12-22.md, "6. Each kind of run"

`facts-extract.sh 'doc:explorations/reviews/checker-explained-2026-12-22.md#6. Each kind of run'`

explorations/reviews/checker-explained-2026-12-22.md:105-124, 3203 bytes, cut at 2500.

~~~~
## 6. Each kind of run

CPU shares are the checker's thread against the whole JVM, compile threads of the JVM included, one run each, with the load at 12 to 20; read them as orders of size.

| run | what is checked | what of it repeats an earlier run | the checker's share |
|---|---|---|---|
| `fortress run`, walk | nothing: `run` compiles nothing, and `walk` sets no type checking (`Shell.java:432-436`) | | 0 |
| one program compiled | its own file; the interfaces come from disk | not the file, if it was edited. But the comparisons among the library's own 109 declarations are the same in every program | ten lines: 0.87 of 6.5 s CPU, 13 %, on the prelude; 1.5 of 9.0 s, 17 %, on the one library. Of 39 programs of step 7's list in one JVM: 24.2 of 76.4 s, 32 %. Counted here |
| a library component compiled after an edit | the whole file, whatever the edit; after an edit of an interface, that one and all that import it, at any depth | all but what the edit reaches: `FortressLibrary` alone has 14,728 expressions | `CompilerBuiltin`, 7.2 of 42.2 s, 17 %; `FortressBuiltin` against the one library, 28.3 of 75.5 s, 37 %. Counted here. `FortressLibrary` not measured |
| the count stage | from an empty folder, 14 interfaces and the `FortressLibrary` component: 602.7 million steps | all but what changed in the checker or the library since | 96 %: of 13,348 samples of a recording, 473 are in the parser, name binding, the index and the cache (`architecture-debt-2026-12-22/phases.md`, M5). About 236 s at the last gate (F-240) |
| the distance stage | from an empty folder, the fourteen components and their interfaces | the count stage's whole work, 218 of its 400 s, in the same gate; the rest as above | as the count stage's, by reading: the same phases (F-111) |
| `testFast` | each program of the compiled test folders once, the library's interfaces from the JVM's own folder; before them the prelude three times and the one library's fourteen components once, from empty folders | the library's builds: the same sources as the tree's own caches | 58 programs of `compiler_tests/` in one JVM: 9.5 of 55.7 s, 17 %, counted here. The builds: not measured |
| `testSystem`, `testSpecData` | nothing, they walk | | 0 |
| step 7 | 464 programs against the one library and 3 against the prelude; before them the fourteen components once more | the fourteen: the third time after an earlier stage of the same gate | the 32 % above |

**In one gate the `FortressLibrary` component and its inte
~~~~

## [S160] explorations/reviews/checker-explained-2026-12-22.md, "5. What is remembered, and for how long"

`facts-extract.sh 'doc:explorations/reviews/checker-explained-2026-12-22.md#5. What is remembered, and for how long'`

explorations/reviews/checker-explained-2026-12-22.md:93-103, 1664 bytes.

~~~~
## 5. What is remembered, and for how long

**In memory, for one scope of the source** (a new `TypeAnalyzer` for each scope with type parameters of its own): normal forms of types, and the subtype and exclusion answers that read the scope (`types/TypeAnalyzer.scala:97`, `:430`, `:475`, `:639`, `:653-660`). The first memos are the team's.

**In memory, for the check of one file** (`typechecker/TraitTable.scala:38-39`, `:122-123`, `:143`, and the shared exclusions): a type by its name, a type's parents and exclusions, the subtype and exclusion answers that read no scope. All the revival's. The table is made anew for each file (`StaticChecker.java`, `new TraitTable(index, env)`), and the overloading check makes its own. So `FortressLibrary`'s interface and its component share none.

**Never:** the list of a name's signatures without duplicates, the conversions into a type, which of two candidates is more specific, whether a type converts to another. The patches keep the last three for one file's check, and make the first cheap.

**On disk, from run to run** (`analyzed_cache`): the checked tree of a whole file, valid while no source that it depends on is newer (F-589). It holds no small answer. Its faults, R-1610 to R-1619, are other faults: an entry that does not say what it was made from. No wrong verdict of the checker comes from the answers of this section.

**What the disk saves, counted:** `Seven` against the one library from an empty folder: 53.0 million steps for the interfaces that it reads, 2.86 for the program. From a filled one: 2.86. On the prelude: 3.44 and 0.05. A third compile with nothing changed ran no step of the checker.
~~~~

## [S161] explorations/reviews/library-special-cases-2026-12-22.md, "3. The test: a program's own `ZZ128`"

`facts-extract.sh 'doc:explorations/reviews/library-special-cases-2026-12-22.md#3. The test: a program's own `ZZ128`'`

explorations/reviews/library-special-cases-2026-12-22.md:132-178, 4764 bytes, cut at 2500.

~~~~
## 3. The test: a program's own `ZZ128`

`UserZZ128.fss` is a component of its own, with an api. Its `ZZ128` is `value object ZZ128(hi: ZZ64, lo: NN64) extends { Integral[\ZZ128\] }`. It has the operators and getters that `Integral` asks for, the order, eight coercions from the narrower integers, and a numeral coercion with `where { v < 2^127 }`: 87 lines.

`Checks128.fss` states 76 things, one in each function. Its twin is the same text at `ZZ64`. I compared the four runs.

### What works, on both paths

Written numerals, and the refusal of one out of range before the program runs. Every operator, checked, wrapping and saturating. A numeral on either side of `+`, `<`, `=`, `MAX`. A narrower integer on either side of an operator. `case` and `typecase`. `BIG MAX`. Generic code over `Integral`, and the promotion of a `ZZ64` beside a `ZZ128`. Lists, and their order. Compound assignment. `/` into a `QQ`. The matrix product, which at `ZZ64` dies when compiled (R-1602): there the library's type has less than the program's.

### What does not

| what `ZZ64` has | what `ZZ128` gets | stopped by | what opens it |
|---|---|---|---|
| **`SUM`, `PROD`**, and so the dot product | `CastError` on both paths, also with terms to add | library, 29 | an identity by the type |
| **a vector's `+`, `-`, scaling** | `CastError` on both paths | library, 30 | build with `vector()`, not with the factory |
| an array literal is a vector | under walk a plain array, so `a + a` finds no `+` | library, 30 | the same, and a factory open to any number |
| **`= 3 + 4`**, `2^40` as a place's value | compiled: refused at a place, and `false` beside an equal value. Walk: right up to 63 bits; `2^100` refused | checker, 21 | a constant is a numeral |
| `= 14/2` is `true` | `false` on both paths | checker and walk, 21 | the same |
| **as an exponent or a shift count** | `MatchFailure` on both paths | library, 32 | `asZZ` on `AnyIntegral` |
| the least value as a numeral | refused | checker, 22 | question 2 |
| `extends { AnyIntegral, ... }` in its header | the checker refuses `AnyIntegral` and accepts `Integral[\ZZ128\]` alone, only since it does not look below it (R-487) | library, 31 | question 1 |
| a vector's norm | refused | library, 33 | one norm |
| a value of `ZZ` or `QQ` made from it without a word | refused; `y.asZZ` works | the language: only the target type declares a coercion | nothing; it is so for any two types whose authors differ |
| `n = y` with another integer type | `false`, 
~~~~

## [S162] explorations/reviews/library-special-cases-2026-12-22.md, "2. The inventory"

`facts-extract.sh 'doc:explorations/reviews/library-special-cases-2026-12-22.md#2. The inventory'`

explorations/reviews/library-special-cases-2026-12-22.md:51-130, 11679 bytes, cut at 2500.

~~~~
## 2. The inventory

"Team" means that the team's last tree has it. A date is that of the revival's first commit of it.

### (a) Necessary: 20

**Front end and desugarers**

1. **The core library is imported without being named.** `WellKnownNames.java:47-160`, `disambiguator/TopLevelEnv.java:967-982`, `OverloadingChecker.scala:361`. Team. The specification says so of every component.
2. **`Any` and `Object` are the roots**, and a trait without an `extends` clause gets `Object`. `PreDisambiguationDesugaringVisitor.java:58-141`, `Types.java:45-53`. Team.
3. **A literal's type**: `String`, `Char`, `Boolean`, and the two numeral types. `Types.java:62-68`, `Misc.scala:490-513`. Team; the numeral types 2026-11-09. A literal must have some type. A program's number type takes a numeral by its own coercion.
4. **A loop, a comprehension, a big operator, `if x <- e`** become calls of named library functions and methods. `DesugarerUtil.java:31-89`, `Functionals.scala:840`, walk's `Evaluator.java:792` and `EvaluatorBase.java:359-400`, `ParallelismAnalyzer.java:251-259`. Team; the last three the revival's. The language defines these forms so, and any type may extend `Generator`, `Condition` or `BigOperator`.
5. **`case` asks `=`, or `IN` where the clause is a `Contains`.** `Types.java:177-185`, `Functionals.scala:2712-2718`, walk's `Evaluator.java:447`. Team. `Contains` is open.
6. **The exceptions that the language raises**, `MatchFailure`, `IntegerOverflow` and six more. `WellKnownNames.java:82-89`, `CaseExprDesugarer.java:73`, `CodeGen.java:3415-3440`, `Utility.java:26-100`. Team.
7. **The array forms**: `T[n]`, `T^(m BY n)`, an array literal, a varargs parameter. `TypeNormalizer.java:62-152`, `Misc.scala:897-1049`, `CodeGen.java:9338`, walk's `LHSEvaluator.java:185-214`. Team. Their element type is open.
8. **A tuple of `Index` types is an `Index`** (P-156). `TypeAnalyzer.scala:876-888`, `FTypeTuple.java:66-78`. 2026-10-23. No declaration can say it of tuples. A program's type may extend `Index`.
9. **The operators that fold over numerals alone** (P-173). `IntegerLiteralFoldingVisitor.java:82-87`. Team, widened 2026-11-09. What happens to the result is place 21.
10. **No type may declare `===`** (P-168). `SyntaxChecker.java:263`. Team.
11. **`List` and `Maybe` as the types of a grammar's pattern variables**, which are Java lists and options. `FortressTypeToJavaType.java:47-57`. Team.

**Checker**

12. **`Boolean`, `Exception`, `Region`, `Thread`** as the types of a 
~~~~

## [S163] explorations/reviews/numerals-beside-typed-values-2026-12-22.md, "3. What happens today"

`facts-extract.sh 'doc:explorations/reviews/numerals-beside-typed-values-2026-12-22.md#3. What happens today'`

explorations/reviews/numerals-beside-typed-values-2026-12-22.md:86-145, 4551 bytes, cut at 2500.

~~~~
## 3. What happens today

The programs are in `explorations/perf-probes/numeral-pairs/`; `run.sh` runs them. "Compiled" is compiled against the one library.

### 3.1 The library's operators

Read in the checked tree of a program with one function for each cell (`matrix.py`), 192 cells. The first type is the first parameter's, the second the second's; the numeral stands at its own parameter's type.

| the value `v` | `v = 7` | `7 = v` | `v < 7`, `v + 7`, `7 + v`, `v MAX 7`, `v 7`, and the others way round | `v^2` | `v = 2.5` | `v < 2.5`, `v + 2.5`, `v MAX 2.5` |
|---|---|---|---|---|---|---|
| `ZZ32` | `ZZ32`, `ZZ32` | the same | at `ZZ32` | `ZZ32`, `ZZ32` | `ZZ32`, `RR64` | at `RR64` |
| `ZZ64` | `ZZ64`, **`ZZ32`** | **`ZZ32`**, `ZZ64` | at `ZZ64` | `ZZ64`, `ZZ32` | `ZZ64`, `QQ` | at `QQ` |
| `ZZ` | `ZZ`, **`ZZ32`** | **`ZZ32`**, `ZZ` | at `ZZ` | `ZZ`, `ZZ32` | `ZZ`, `QQ` | at `QQ` |
| `NN32` | `NN32`, **`NN8`** | **`NN8`**, `NN32` | at `NN32` | `NN32`, `ZZ32` | `NN32`, `QQ` | at `QQ` |
| `NN64` | `NN64`, **`NN8`** | **`NN8`**, `NN64` | at `NN64` | `NN64`, `ZZ32` | `NN64`, `QQ` | at `QQ` |
| `ZZ8`, `ZZ16`, `NN8`, `NN16` | itself, **`ZZ32`** | **`ZZ32`**, itself | at itself | itself, `ZZ32` | itself, `QQ` | at `QQ` |
| `QQ` | `QQ`, **`ZZ32`** | **`ZZ32`**, `QQ` | at `QQ` | `QQ`, `AnyIntegral` | `QQ`, `QQ` | at `QQ` |
| `RR64` | `RR64`, **`ZZ32`** | **`ZZ32`**, `RR64` | at `RR64` | `RR64`, `AnyIntegral` | `RR64`, `RR64` | at `RR64` |
| `RR32` | `RR32`, `RR32` | the same | at `RR32` | `RR32`, `AnyIntegral` | `RR32`, **`RR64`** | at `RR32` |

- **`=` is the only operator of the library that departs.** It is the only one with mixed declarations. The operators whose second parameter has another type on purpose are the powers and the shifts.
- `=/=`, `<=`, `CMP`, `DIV`, `/` and `-` take the value's type, tried at `ZZ64` and in part at `NN32` (`edges.txt`).
- At `NN32` and `NN64` the default does not even play: the checker takes the **narrowest** type that holds the numeral. `u = 7` runs with an `NN8`, `u = 300` with an `NN16`, `u = 70000` with an `NN32`.

### 3.2 Wrong answers

`NumeralValues.fss`, the same on walk and compiled:

    f: RR32 = 0.1;            f = 0.1  false    f =/= 0.1  false    f <= 0.1  true    f >= 0.1  true
    case f of 0.1 => "taken"  not taken
    bigx: RR64 = 3000000001;  bigx = 3000000001  false
    near: RR64 = 3000000000;  near = 3000000001  true

- `f = 0.1` runs the `=` with an `RR64`: the numeral becomes the double nearest 0.1, `f`
~~~~

## [S164] SKEPTIC.md, "Programs"

`facts-extract.sh 'doc:SKEPTIC.md#Programs'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 313 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Programs                                    NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Programs -> no such file: SKEPTIC.md

facts-extract: end of part 1 of 

## [S165] Specification/basic/traits.tex, "Abstract Field Declarations"

`facts-extract.sh 'doc:Specification/basic/traits.tex#Abstract Field Declarations'`

Specification/basic/traits.tex:722-892, 5798 bytes, cut at 2500.

~~~~
\section{Abstract Field Declarations}
\seclabel{abstract-fields}

\begin{Grammar}
\emph{AbsFldDecl}
&::=& \option{\emph{AbsFldMods}} \emph{AbsFldWTypes}\\
&$|$& \option{\emph{AbsFldMods}} \emph{BindIdOrBindIdTuple} \EXP{\mathrel{\mathtt{:}}} \emph{Type}\EXP{...}\\
&$|$& \option{\emph{AbsFldMods}} \emph{BindIdOrBindIdTuple} \EXP{\mathrel{\mathtt{:}}} \emph{TupleType}\\

\emph{AbsFldWTypes} &::=& \emph{AbsFldWType} \\
&$|$& \texttt{(} \emph{AbsFldWType}(\EXP{,} \emph{AbsFldWType})$^+$ \texttt{)}\\

\emph{AbsFldWType} &::=& \emph{BindId} \emph{IsType}\\

\emph{AbsFldMods} &::=& \emph{AbsFldMod}$^+$\\

\emph{AbsFldMod} &::=& \emph{ApiFldMod} $|$ \KWD{wrapped} $|$ \KWD{private}\\

\emph{ApiFldMod} &::=& \KWD{hidden} $|$ \KWD{settable} $|$ \KWD{test}\\

\end{Grammar}


Traits may also include abstract field declarations that are implicit
declarations of abstract getter methods.
Syntactically, an abstract field declaration consists of an optional
sequence of modifiers followed by the field name, followed by the token
`\EXP{\COLONOP}', and the type of the field.


By default, a field declaration implicitly
declares a getter method for the field unless there is an explicit
getter declared in the enclosing trait.
An implicit getter method takes no arguments, has the same name as the
field, and has a return type equal to the field type.  When called, the
implicit getter returns the value of the field when called.




Abstract field declarations can include the following special modifiers:
\paragraph{\KWD{hidden}:}
A field declaration with the
modifier \KWD{hidden} has no implicit getter method.


\paragraph{\KWD{settable}:}
A field declaration with the modifier \KWD{settable} has an implicit
setter method unless there is an explicit setter declared in the enclosing
trait.  An implicit setter method takes a parameter
(with no default expression) whose type is the type of the field, and
returns \EXP{()}. When called, the implicit setter rebinds the
corresponding field to its argument.
If a field declaration includes the modifier  \KWD{settable} and
\KWD{hidden}, only an abstract setter is declared.
%
If a field declaration includes the modifier \KWD{hidden} without
\KWD{settable}, it is a static error.
If an abstract field declaration includes the modifier \KWD{settable},
it is mutable.
Because the \KWD{settable} modifier implies \KWD{var}, and
the \KWD{var} modifier without \KWD{settable} only affects implementations,
abstract field declarations do not include the \KW
~~~~

## [S166] Specification/appendices/changes.tex, "The reach of the rule for an operator parameter's method"

`facts-extract.sh 'doc:Specification/appendices/changes.tex#The reach of the rule for an operator parameter's method'`

Specification/appendices/changes.tex:7696-7792, 6127 bytes, cut at 2500.

~~~~
\subsection{The reach of the rule for an operator parameter's method}
\seclabel{revival-opr-parameter-reach}

\begin{description}
\item[Affected sections] \secref{opr-ident}; \secref{overloading-terms}.
\item[Change] No sentence changes; each passage gets a box.
The rule that an operator method whose name is an operator parameter of its
trait or object ``must satisfy the overloading rules with every operator
declaration in the same component'' is read as relaxed: such a method is
checked at each instance of its trait or object that the component makes, at
the operator that the instance passes for the parameter, the instance's static
arguments in place; and over the type's static parameters at every operator
that the component declares only where no instance fixes the operator, because
the component makes no instance of the type, or an instance passes an operator
parameter of a declaration around it.
An API makes no instance, so it is held to the rule as written at every
operator that it declares.
The declarations that the method's own trait or object declares or inherits
are judged by the two restrictions of \secref{opr-ident}.
The rule reaches the operators of the method's own component; an instance that
a component makes of a trait that it imports is judged with that component's
declarations by the rule of \secref{components}, ``Import Statements''.
The rule's restatement in \secref{principles-overloading} is read the same
way; it has no box.
The box at \secref{opr-ident} says that the worked example's last sentence,
with the instance \TYP{MyIdentity} in view, states the rule unrelaxed, and that
the example is valid under either reading.
\item[Rationale] The team marked the rule as unfinished: the note ``This
restriction will be relaxed.'' follows it in the Working Draft of February
2011, is absent from the 1.0 release of March 2008, and is kept, with the rule,
in the team's 2012 restart of the specification.
The team's later word wins over its earlier text, and the implementers' later
word also outweighs unfinished text.
The only implementer's word on the point is the team's compiled test
\nolinkurl{ProjectFortress/other_compiler_tests/OprPa3.fss} of February 2012,
which the letter refuses and the reading here accepts.
Of the readings considered, this is the smallest relaxation that keeps the
paragraph's own purpose, that an operator parameter ``may be instantiated with
any operator in the same component'': every instance that the component makes
is che
~~~~

## [S167] explorations/compile-ladder/rung-walk-map-member-two-lengths/SKEPTIC.md, "3. The fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-map-member-two-lengths/SKEPTIC.md#3. The fixes'`

explorations/compile-ladder/rung-walk-map-member-two-lengths/SKEPTIC.md:44-63, 4254 bytes, cut at 2500.

~~~~
## 3. The fixes

**F1, a defect, `2a2caa7d9d`, settled.** Step 5 handed `validOverloading` the grouped pair and the set's declarations ungrouped (`OverloadingChecker.scala:944-945` at `73a542793e`), so `meetRule` compared a pair at one parameter with thirds at two and found none: the checker refused valid sets that the base accepts and walk runs. Settled by `Specification/advanced/overloading.tex:417-429`, the Meet Rule for Dotted Methods: two dotted declarations of which neither is a subtype of the other are a valid overloading where the type provides a declaration at the meet of their parameter types whose receiver lies below both receivers; `C.m(ZZ32, ZZ32)` is it. For a varargs third, `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters", as R-1504's repair reads it, which the rung lost beside `Any`. The ways: (a) offer the thirds at the other's number of parameters, grouped as the pair is, where the pair is grouped (taken: `atOneParameter` keeps the grouping, `declarationsAt` the expansions); (b) offer grouped forms at every pair, a cost for every set; (c) no Meet Rule beside a lone `Any`, which loses the refusal of `OwnAnyInheritedTwo`.

Tests, cases in their families' homes, `echo "Expected failure: on the worker's head (8ce165ab35's build) OverloadedMethodTupleParameterCompiled's link reports 'Invalid overloading of count in object BothProvided' twice, ...; VarargsExpansionMeetThird's typecheck reports 'Invalid overloading of m in trait AtEachCount', ..."`, then `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh s-head ProjectFortress/compiler_tests OverloadedMethodTupleParameterCompiledLink.test OverloadedMethodTupleParameterCompiled.test VarargsExpansionMeetThird.test` (11:32:22Z, 8ce165ab35):

        Invalid overloading of count in object BothProvided:
         (AnyBesideTwoOrNone, Any)->ZZ32 ... and (TwoOrNone, ZZ32, ZZ32)->ZZ32 ...
        Invalid overloading of m in trait AtEachCount:
    Tests run: 4,  Failures: 4,  Errors: 0

After the fix, the same command with `NullaryBelowUnitParameterCompiled`, `XXXMeetRuleDottedTupleParamRefused` and `XXXTypeParameterBesideTupleDomain` (11:52:01Z): 'OK (8 tests)'.

**T1, a trim, `85e625dc40`.** `Constructor.checkGenericObjectDottedMethods` counted the names in one map and grouped the same methods again in another. The base's grouping stands again, and the supertraits are read at the first name with two methods, so the worker's sixth decisi
~~~~

## [S168] Specification/advanced/overloading.tex, "Subtype Rule"

`facts-extract.sh 'doc:Specification/advanced/overloading.tex#Subtype Rule'`

Specification/advanced/overloading.tex:184-208, 1140 bytes.

~~~~
\section{Subtype Rule}
\seclabel{subtype-rule}

If the parameter type of one declaration is a subtype of the parameter
type of another (and they are not the same) then there is no
ambiguity between these two declarations: for every call to which both
are applicable, the first is more specific.  This is the basis of the
Subtype Rule.

The Subtype Rule also requires a relationship between the return types
of the two declarations.  Without such a requirement, a program may
violate type safety.

\paragraph{The Subtype Rule for Functions and Functional Methods:}
Suppose that $\f(\Ps) : \Us$ and $\f(\Qs) : \Vs$ are two distinct
function or functional method declarations in a single scope.
If $\Ps \strictsubtype \Qs$ and $\Us \Ovrsubtype \Vs$ then $\f(\Ps)$ and
$\f(\Qs)$ are a valid overloading.

\paragraph{The Subtype Rule for Dotted Methods:}
Suppose that $\Ps_0.\f(\Ps) : \Us$ and $\Qs_0.\f(\Qs) : \Vs$ are two
distinct dotted method declarations provided by a trait or object $C$.
If $\Ps_0 \strictsubtype \Qs_0$, $\Ps \strictsubtype \Qs$,
and $\Us \Ovrsubtype
\Vs$ then $\Ps_0.\f(\Ps)$ and $\Qs_0.\f(\Qs)$ are a valid overloading.
~~~~

## [S169] SKEPTIC.md, "4. The programs"

`facts-extract.sh 'doc:SKEPTIC.md#4. The programs'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 320 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#4. The programs                             NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#4. The programs -> no such file: SKEPTIC.md

facts-extract: end of par

## [S170] SKEPTIC.md, "2. Defects of the change, fixed"

`facts-extract.sh 'doc:SKEPTIC.md#2. Defects of the change, fixed'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 336 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#2. Defects of the change, fixed             NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#2. Defects of the change, fixed -> no such file: SKEPTIC.md

facts-ext

## [S171] Specification/basic/components/source-code.tex, "Import Statements"

`facts-extract.sh 'doc:Specification/basic/components/source-code.tex#Import Statements'`

Specification/basic/components/source-code.tex:139-286, 6368 bytes, cut at 2500.

~~~~
\subsection{Import Statements}
An import statement imports declarations from one or more APIs.
There are two forms of import statements.
The first form imports all top-level and functional method declarations
(i.e., declarations whose reach is the entire API)
from the listed APIs,
and allows the names declared by these declarations
to be used \emph{qualified} by the name of the API
from which it is imported.
%import apiName, anotherApiName
\begin{Fortress}
\(\KWD{import} \VAR{apiName}, \VAR{anotherApiName}\)
\end{Fortress}
This form may also provide an \emph{alias}
for one or more of the APIs.
%import apiName as alias, anotherApiName
\begin{Fortress}
\(\KWD{import} \VAR{apiName} \KWD{as} \VAR{alias}, \VAR{anotherApiName}\)
\end{Fortress}
A name imported from an API with an alias
must be qualified by the alias
rather than the name of the API.
It is a static error for any alias
to be the name of any imported API.
Multiple APIs may be given the same alias,
but it is a static error
if declarations imported from two APIs with the same alias
declare the same name
unless the set of imported declarations with that name
from APIs with that alias
form a valid set of overloaded declarations.

There are two forms of import statements: \emph{explicit import statements} and
\emph{on-demand import statements}.

An explicit import statement specifies a single API and a set of names;
it imports the top-level and functional method declarations in the specified API.
It allows the specified names to be used \emph{unqualified}
in the importing component or API:
% import APIName.{ name (, name)^+ }
\begin{Fortress}
\( \KWD{import}\:\TYP{APIName}.\{\,\VAR{name} (, \VAR{name})^+\,\}\)
\end{Fortress}
We call an import statement of this form
an \emph{import-unqualified} statement.
We say an import statement of this form is an ``explicit import'' statement.
It is a static error if
a name specified by an import-unqualified
statement
is also declared by a top-level or functional method declaration
in the importing component or API,
or if it is also specified by another import-unqualified
statement,
unless all top-level or functional declarations for that name
in the importing component or any of APIs
imported by an import-unqualified
statement that specifies that name
form a valid set of overloaded declarations.
It is also a static error if any specified name
is not declared by a declaration imported from the API.


An ``ordinary'' operator (i.e., operators other than
 enclosing or ve
~~~~

## [S172] SKEPTIC.md, "Finding 2: the reach's refusal counted the on-demand imports"

`facts-extract.sh 'doc:SKEPTIC.md#Finding 2: the reach's refusal counted the on-demand imports'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 382 bytes, about 300 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Finding 2: the reach's refusal counted the on-demand imports NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Finding 2: the reach's refusal counted the on-demand 

## [S173] Specification/basic/components/source-code.tex, "Export Statements"

`facts-extract.sh 'doc:Specification/basic/components/source-code.tex#Export Statements'`

Specification/basic/components/source-code.tex:288-492, 9723 bytes, cut at 2500.

~~~~
\subsection{Export Statements}
\seclabel{export-statements}
\note{
Victor's email on March 7, 2009 1:28:48 AM EST
titled "Re: Exposing a partial type hierarchy in an API"

Because the extends clause of a trait declaration in a component must be
the same as in an API exported by the component, the type hierarchy
above any trait can be determined simply by looking at the API declaring
that trait, and those APIs it imports. Fortress does not allow
components to contain private supertypes for traits in an exported API.
}

Export statements specify the APIs that a component exports.
One important restriction on components is that no \apiN\ may be both
imported and exported by the same component. This restriction helps to
avoid some (but not all) accidental cyclic dependencies.

Every component implicitly imports the Fortress core APIs;
every fortress has at least one component implementing all of these \apisN.
A \emph{preferred} component exporting these \apisN\ (configurable by the user)
is implicitly linked to
every component installed in the fortress.


A component must provide a declaration, or a set of declarations,
that \emph{satisfies} every top-level declaration in any API
that it exports, as described below.
A component may include declarations
that do not participate in satisfying any exported declaration
(i.e., a declaration of any exported API), and in particular,
no declaration modified by \KWD{private}
participates in satisfying any exported declaration.
Such declarations are not visible from outside the component.

Type aliases and dimension, unit, test and property declarations
are satisfied only by declarations that are the same.\footnote{The
declarations are compared after ASCII conversion and scanning,
and differences in the characters within whitespace elements
is permitted
provided they do not change whether the whitespace element
is line-breaking.
}
\note{Victor: what about trait/object/etc declarations with test modifier?}

A top-level variable declaration declaring a single variable
is satisfied by any top-level variable declaration
that declares the name with the same type
(in the component,
the type may be inferred).
A top-level variable declaration declaring multiple variables
is satisfied by a set of declarations (possibly just one)
that declare all the names with their respective types
(which again, may be inferred).
In either case,
the modifiers including the mutability of a variable must be the same in
the exported and satisfying 
~~~~

## [S174] explorations/compile-ladder/rung-tests-array-store-barrier/REPORT.md, "The probe"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-tests-array-store-barrier/REPORT.md#The probe'`

explorations/compile-ladder/rung-tests-array-store-barrier/REPORT.md:25-65, 4846 bytes, cut at 2500.

~~~~
## The probe

The probe runs the case from a copy of the test's file with two changes made by text, `sed` over the case's lines only: its barrier's limit is 5 s in place of 60, and after its fork line the forking task goes on only once a given number of tasks wait at the barrier (`ProbeSchedule.afterForks`, which also prints the pool's state then, and, 2 s later, the forking thread's state and stack if tasks still wait). The class is compiled with `javac` ahead of the tree's build on the class path and the case runs alone through JUnit's text runner. Its three files are given whole at the end of this report; they lived under the worktree's `tmp/`, and nothing of them is committed.

The forced schedule, the row's: hold the forking task until 3 tasks wait at the barrier, then let it go on.

On the base's case, the base's file from `git show e95e207f4e:ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrayStoreJUTest.java`, before the edit was first built, the call echoed:

    Expected failure: on the base's case, with the forking task held until 3 tasks wait at the barrier (t0..t2 stolen, t3 still in its own queue) and then joining t0, the case errors after the 5 s limit: JUnit 'FAILURES!!!' 'Tests run: 1,  Failures: 0,  Errors: 1', java.lang.AssertionError 'the four tasks did not run at once: java.util.concurrent.TimeoutException', the pool still at size 4 with the forking thread WAITING in its join; probe: exit=1

and `bash probe.sh base-ArrayStoreJUTest.java run-base-w3 5 3` printed:

    probe: the forking task goes on with 3 tasks waiting at the barrier and 1 still in its own queue; com.sun.fortress.runtimeSystem.FortressTaskRunnerGroup@13d2005d[Running, parallelism = 4, size = 4, active = 4, running = 0, steals = 4, tasks = 1, submissions = 0]
    probe: 2 s later, 3 tasks wait at the barrier; com.sun.fortress.runtimeSystem.FortressTaskRunnerGroup@13d2005d[Running, parallelism = 4, size = 4, active = 3, running = 0, steals = 4, tasks = 1, submissions = 0]
    probe: the forking thread is WAITING in Unsafe.park < LockSupport.park < ForkJoinTask.awaitDone < ForkJoinTask.awaitDone < ForkJoinTask.join < ArrayStoreJUTest$7.run
    Caused by: java.lang.AssertionError: the four tasks did not run at once: java.util.concurrent.TimeoutException
    Tests run: 1,  Failures: 0,  Errors: 1

The join lowered the pool's active count from 4 to 3 and added no thread ('size = 4'); one task stayed queued ('tasks = 1'). Five more runs in the next call, under a
~~~~

## [S175] explorations/reviews/numerals-beside-typed-values-2026-12-22.md, "2. The history"

`facts-extract.sh 'doc:explorations/reviews/numerals-beside-typed-values-2026-12-22.md#2. The history'`

explorations/reviews/numerals-beside-typed-values-2026-12-22.md:27-84, 8632 bytes, cut at 2500.

~~~~
## 2. The history

### 2.1 The team

| when | what | what `n = 7` does, `n: ZZ64` |
|---|---|---|
| 2007, the interpreter's library | a catch-all `=` (`72ae6881b1`); `ZZ32` is below `ZZ64`; a numeral is a `ZZ32` | `ZZ64`'s own `=` takes the `7` as it is, by subtyping |
| 2009 to 2011, the Working Draft | a numeral has a type of its own, and every number type takes it by a coercion (`Specification-1.0-frozen/basic/expressions/literals.tex:132-148`); no default, no catch-all `=`, no mixed `=` (`basic-lib/basic-integers.tex:144`, `basic-lib/numbers.tex:133`) | `ZZ64`'s own `=`, the `7` a `ZZ64` |
| 2009 to 2012, the compiler's prelude | the same shape: number types side by side, each with `=` for itself alone (`CompilerBuiltin.fsi:122`, `:166`, `:220` at `a874948ac`) | the same |
| 2012, the restart | "The type of a numeric literal is `QQ` if it contains a `.` character, and otherwise is `NN`" (`literals.tick:25`); no default to a machine type | silent on calls |

So none of the team's libraries met the question: no library had a mixed `=`. The Draft has no rule for a mixed `=` beside a numeral. If one were declared, the Draft's order would pick it: its "more specific" puts `ZZ32` before `ZZ64`, because `ZZ32` converts into `ZZ64` (`basic/conversions-coercions.tex`, "Coercion Resolution"). That order is made for values. A numeral converts into each of them equally well.

### 2.2 The revival, step by step

| when | step | proposed by | what the curator said or was told |
|---|---|---|---|
| 09-26 11:43 | Each wider integer type takes a coercion from each narrower one; a mixed generic call runs at the narrowest common type | coordinator (answer 8) | "Option 1, agreed." (12:01) |
| 09-27 05:27 | `d846e3644c`: the number types become siblings. `Number` keeps one `=` over any two numbers | climb batch 6 | – |
| 09-28 01:18 | "Q1": a numeral whose candidate types are not ordered is read as `ZZ32` | planner of climb batch N | not asked; "listed for your review" |
| 09-28 13:51 | The curator's own rule | **the curator** | "if there is a conversion to a specific type, it should be applied. And only if, if all combinations are exhausted and we haven't reached a specific im implementation, then we go to a uh, plain implementation." |
| 09-28 14:52 | The judgement: a conversion never changes which declaration runs. It rejects the rule above, and keeps Q1 | a Fable worker | told of the first, not of Q1; "C-O. Both recommendations for batch N accepted." (19:06) |
| 11-06
~~~~

## [S176] explorations/reviews/numerals-beside-typed-values-2026-12-22.md, "4. The curator's rule"

`facts-extract.sh 'doc:explorations/reviews/numerals-beside-typed-values-2026-12-22.md#4. The curator's rule'`

explorations/reviews/numerals-beside-typed-values-2026-12-22.md:147-186, 5895 bytes, cut at 2500.

~~~~
## 4. The curator's rule

In the curator's words of 22 December: "when numerals are being operated in pairs with known types, they must always take the left side's type to avoid unnecessary work" (11:54), "I don't want to carve out some kind of rule for comparison" (11:54), and "So coercion comes into play only if there is a need for it" (12:02).

### 4.1 What the code follows today, and the word "tie"

The coordinator called `n = 7` a tie that the default wins. The code has no tie there. Its order, at a call with a numeral (`scala_src/typechecker/impls/Functionals.scala`, `typedApplicationOfChecked`; walk, `OverloadedFunction.bestMatchForNumerals`, the same):

1. Take the declarations that fit without a counted conversion. The numeral's conversion into its default is not counted (`CoercionOracle.scala:597`, `counts`, with `isDefault`). For `n = 7` these are `(ZZ64, ZZ32)` and `(Any, Any)`. The first is the more specific, so it is chosen. `(ZZ64, ZZ64)` is not among them.
2. Look for a better one only where the numeral stands at a parameter that is not of its default type (`numeralAttempt`, `open`). Here it stands at its default. **The search ends.**
3. If it does look, take only a declaration that lies strictly below by subtyping. If several do, the coercion chapter's order picks the narrowest: the `NN8`.
4. A tie rule exists (`numeralTie`). `n = 7` never reaches it.

The word comes from the record: read by P-46's words, `(ZZ64, ZZ64)` and `(ZZ64, ZZ32)` both take the numeral by a coercion, neither is more specific, and "the one that the default fits" runs. The words and the code reach one result by two reasons. Neither is the curator's.

### 4.2 The rule stated

> **A numeral paired with a value stands at the value's type. Two arguments are a pair in a declaration that gives both parameters one type. Such a declaration takes the numeral with no conversion.** Among the declarations that take a call, the most specific runs; where two are not ordered, one that pairs the numeral. Only where none pairs it does the numeral's own conversion reach a declaration, and its default is the last resort.

- It names no operator and no library type. It covers `=`, `same[\T\](a: T, b: T)`, a program's `f2` and a method alike, and a program's own `ZZ128` as it covers `ZZ64`.
- "One type" is what makes a pair. The exponent of a power, the count of a shift and an index are no pair with the value, because no declaration gives them the value's type.
- The value is the nearest
~~~~
