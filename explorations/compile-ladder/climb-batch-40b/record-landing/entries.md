<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that 0f595ad34..9f5ddbc47 added, changed or removed (the batch 40b, landed at f0dc7e8ab, and the landing's own steps to 9f5ddbc47), written by evidence.py. -->

# The entries that the range changed

- The batch, 0f595ad34..f0dc7e8ab: 39 entries: F-53, F-58, F-59, F-73, F-92, F-119, F-232, F-240, F-250, F-268, F-294, F-318, F-325, F-339, F-341, F-354, F-364, F-368, F-372, F-376, F-380, F-433, F-436, F-443, F-448, F-450, F-453, F-455, F-474, F-477, F-478, F-479, F-481, F-482, F-483, F-484, F-485, F-486, F-487
- After the landing, f0dc7e8ab..9f5ddbc47: 22 entries: F-11, F-12, F-18, F-22, F-333, F-350, F-356, F-358, F-443, F-455, F-456, F-474, F-488, F-489, F-490, F-491, F-492, F-493, F-494, F-495, F-496, P-17
- Now over 600 characters: 58 of 58: F-11, F-12, F-18, F-22, F-53, F-58, F-59, F-73, F-92, F-119, F-232, F-240, F-250, F-268, F-294, F-318, F-325, F-333, F-339, F-341, F-350, F-354, F-356, F-358, F-364, F-368, F-372, F-376, F-380, F-433, F-436, F-443, F-448, F-450, F-453, F-455, F-456, F-474, F-477, F-478, F-479, F-481, F-482, F-483, F-484, F-485, F-486, F-487, F-488, F-489, F-490, F-491, F-492, F-493, F-494, F-495, F-496, P-17

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-11, changed

- Size: at the base 1680 characters; at the landing 1680 characters; now 3066 characters, over 600.
- Section now: "Execution model".

At the base:

- F-11 **The code generator boxes every number, and boxing is the main representational cost of microGPT-shaped array code.** So a compiled `RR64` loop holds no `dadd` or `dmul` (the `fortress-repo` skill, "The compiled runtime"). In Java models of microGPT's three kernels, boxed elements cost 6.3× (dot product), 6.5× (matrix product) and 2.6× (row lift, `rmsn` over each row of a 16×16 matrix) over `double[]`. In a hot compiled loop, escape analysis removes every temporary box, a helper's result passed into another helper among them, as long as C2's inline depth reaches each box's constructor chain (F-302, the inline limit). One box stays per assignment to a mutable variable per iteration: 16 bytes for a `ZZ32`, 24 for an `RR64`. A helper called through the one library's `builtinPrimitive` binding and through the prelude's `import java` alias allocates the same, since both compile to the same bytes. Against the compiler's prelude, no such kernel compiles, since the prelude has no array type (R-305). Against the one library, `one_library_tests/OneLibraryDot.test` compiles and runs the dot product in the program's own loop (a loop of its shape, timed in a scratch tree: F-358), and no test compiles the other two kernels. The boxes were observed once, while the prelude declared the number types as traits, and not since they are value objects, on one small program, `perf-probes/helper-calls/HelperCalls.fss`, by `javap`, C2's inlining log and the bytes that JFR counted, with no timing, on a machine shared at a load of 20 to 25; no test checks them. Detail: `perf-probes/kernels/REPORT.md` sections 2 and 4; `perf-probes/helper-calls/REPORT.md` sections 2 to 5.

Now:

- F-11 **The code generator boxes every number; in microGPT's compiled step the boxes take 10 to 15 % of the sampled time and about half of the bytes allocated.** So a compiled `RR64` loop holds no `dadd` or `dmul`. In microGPT's compiled step at one thread, box construction (`ZZ32.make`, `RR64.make`, `FValue.<init>`) took 10 % (C4) and 15 % (C5) of the execution samples, number boxes were 53 % and 61 % of the sampled bytes allocated, about 52 and 39 MB a step, and GC pauses took about 1 % of the run; a second probe's recordings of the same programs gave 9 % and 15 %, and 52 % and 61 % of the bytes. The step's own shape costs more: its matrix product takes about two thirds of the time (F-489, the compiled step's split). The whole cost of boxing, with the allocation inlined into its callers, is larger than the constructors' share, and sampling cannot separate it (inferred). Most of the step's boxes escape: the matrix product passes six boxed indices into each call of its recursive closures, and a task object holds them (inferred from the sampled frames and classes; no inlining log read). In Java models of microGPT's three kernels, boxed elements cost 6.3× (dot product), 6.5× (matrix product) and 2.6× (row lift, `rmsn` over each row of a 16×16 matrix) over `double[]`; these are models in Java, not compiled Fortress. In a hot compiled loop of one small program, escape analysis removes every temporary box, a helper's result passed into another helper among them, as long as C2's inline depth reaches each box's constructor chain (F-302, the inline limit). One box stays per assignment to a mutable variable per iteration: 16 bytes for a `ZZ32`, 24 for an `RR64`. A helper called through the one library's `builtinPrimitive` binding and through the prelude's `import java` alias allocates the same, since both compile to the same bytes. Against the compiler's prelude, no such kernel compiles, since the prelude has no array type (R-305). Against the one library, `one_library_tests/OneLibraryDot.test` compiles and runs the dot product in the program's own loop (a loop of its shape, timed in a scratch tree: F-358), and no test compiles the other two kernels. Evidence: the step's shares observed in one JFR recording per program in each of two probes, on the programs with one vocabulary line each past their walls (F-491, the programs' compiled walls), in scratch trees at `8f138278c7` and `f3a61e53ab`, on a machine shared at a load of 3.6 to 23; the loop's boxes observed once, while the prelude declared the number types as traits, and not since they are value objects, on one small program, `perf-probes/helper-calls/HelperCalls.fss`, by `javap`, C2's inlining log and the bytes that JFR counted, with no timing, on a machine shared at a load of 20 to 25; the models timed in Java; no test checks them. Detail: `perf-probes/microgpt-compiled/REPORT.md`, "4. The breakdown"; `perf-probes/unboxed-store/REPORT.md`, "4. The measurements"; `perf-probes/kernels/REPORT.md` sections 2 and 4; `perf-probes/helper-calls/REPORT.md` sections 2 to 5.

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · rewritten · from `explorations/perf-probes/microgpt-compiled/REPORT.md`, "4. The breakdown" · from `explorations/perf-probes/microgpt-compiled/REPORT.md`, "7. Against the record" · commit `18b1306da` · by record correction of 2026-12-11: the title said boxing is the main representational cost of microGPT-shaped array code, which only the Java models measured; the compiled step measures the boxes at 10 to 15 % of its samples and about half its bytes, below the matrix product, so the title and the models are scoped; the citation of a skill for the mechanism cut (cites [S1], [S2])

Report sections that the entry cites: [S1] `perf-probes/microgpt-compiled/REPORT.md`, "4. The breakdown"; [S3] `perf-probes/unboxed-store/REPORT.md`, "4. The measurements".

## F-12, changed

- Size: at the base 1282 characters; at the landing 1282 characters; now 1502 characters, over 600.
- Section now: "Execution model".

At the base:

- F-12 **On the compiled path, the scalar `RR64` loop `bench1t` ran in 0.74 s in one session's measurement.** `bench1t` is `for i <- seq(1#20000000) do acc := acc 0.9999999 + 0.0000001 end` on a `var acc: RR64`, with both literals written in the loop. The time is the median of three loop-only runs at one thread. Times taken in different sessions differ on this machine, so compare only times from one session. The loop pays for its generator, for boxing and for a transaction check at each use of its accumulator, as read in its bytecode: the `seq` loop becomes the compiler prelude's `countedseqloop`, which runs the iterations in order by a recursive split over boxed indices, with a closure call per element; each value is boxed (F-11); and the accumulator, a mutable local in a volatile cell, pays the transaction check at each read and write, which a local that the loop's closure captures keeps (F-460, the compiled local's check). Within the boxing and the cell, the report counts four allocations per iteration, an interface call to the native wrapper and the casts, the part that unboxed doubles and `double[]` would attack. No share of the 0.74 s is measured. Detail: `compile-ladder/rung0/REPORT.md`, "The four timings"; `perf-probes/boxing/REPORT.md` sections 4 and 5.

Now:

- F-12 **On the compiled path, the scalar `RR64` loop `bench1t` ran in 0.74 s in one session's measurement.** `bench1t` is `for i <- seq(1#20000000) do acc := acc 0.9999999 + 0.0000001 end` on a `var acc: RR64`, with both literals written in the loop. The time is the median of three loop-only runs at one thread. Times taken in different sessions differ on this machine, so compare only times from one session. The loop pays for its generator, for boxing and for a transaction check at each use of its accumulator, as read in its bytecode: the `seq` loop becomes the compiler prelude's `countedseqloop`, which runs the iterations in order by a recursive split over boxed indices, with a closure call per element; each value is boxed (F-11); and the accumulator, a mutable local in a volatile cell, pays the transaction check at each read and write, which a local that the loop's closure captures keeps (F-460, the compiled local's check). Within the boxing and the cell, the report counts four allocations per iteration, an interface call to the native wrapper and the casts, the part that unboxed doubles and `double[]` would attack. In a probe of the same loop, timed in pairs with the checks removed by a class-path shadow, the two transaction checks an iteration took 9 to 15 % of its time; no other share is measured (`perf-probes/transactions/REPORT.md`, "1. The answer", `TxScalar`). Detail: `compile-ladder/rung0/REPORT.md`, "The four timings"; `perf-probes/boxing/REPORT.md` sections 4 and 5.

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · rewritten · from `explorations/perf-probes/transactions/REPORT.md`, "1. The answer" · commit `a02c7396a` · by record correction of 2026-12-11: "no share is measured" was stale against the transaction probe, whose TxScalar is this loop (cites [S4])

Report sections that the entry cites: [S4] `perf-probes/transactions/REPORT.md`, "1. The answer"; [S5] `compile-ladder/rung0/REPORT.md`, "The four timings".

## F-18, changed

- Size: at the base 1596 characters; at the landing 1596 characters; now 1804 characters, over 600.
- Section now: "Execution model".

At the base:

- F-18 **On the compiled path, the class loader `InstantiatingClassloader` makes the class of a generic instantiation at its first use, by rewriting the template's bytecode with ASM.** The `fortress-repo` skill's "The compiled runtime" gives the mechanism. The rewriting only renames, so it gives no instance a `double[]` field: a field of the template's type `T`, `LT;`, becomes `LFRR64;` in `Box⟦FRR64⟧`, and `[D` is no class name, so instantiation alone keeps every number boxed (F-11, the cost of boxing). A size is part of the made class's name, as in `pNatMeth$Box⟦3⟧`, the object `Box` at size 3 in the probe component `pNatMeth`; inside the class, the size's descriptor is `RTTIsize.of("<n>")` (F-129). A class loader that would give an instance class a `double[]` field for `RR64` elements, way A4 of array decision A, which P-85 leaves open, does not exist and is unmeasured. The team left two separate traces of unboxing: the plan in `compiler/optimization/Unbox.java` lists what to unbox (a primitive, a singleton object, unboxed fields, and a `comprises` clause whose types are unboxable) and says nothing of the loader or of instantiations; and `InstantiatingClassloader` has an empty stub, `if (false)`, whose comment promises "all the magic expando-stuff". Walk instantiates generics in its own evaluator, not by classes. Observed in probe 1's class files with `javap` (`coordinator/array-design.md` section 9); the two traces read in the code. Detail: `perf-probes/nat/java.md` section 1; `coordinator/array-design.md` section 2; `reviews/array-design-ways.md` section 3, way A4.

Now:

- F-18 **On the compiled path, the class loader `InstantiatingClassloader` makes the class of a generic instantiation at its first use, by rewriting the template's bytecode with ASM.** The `fortress-repo` skill's "The compiled runtime" gives the mechanism. The rewriting only renames, so it gives no instance a `double[]` field: a field of the template's type `T`, `LT;`, becomes `LFRR64;` in `Box⟦FRR64⟧`, and `[D` is no class name, so instantiation alone keeps every number boxed (F-11, the cost of boxing). An array's elements are not in a field of the instance but in the Java store that `PrimitiveArray` holds behind a trait, so their store is chosen apart from the loader (F-333, the one library's array store). A size is part of the made class's name, as in `pNatMeth$Box⟦3⟧`, the object `Box` at size 3 in the probe component `pNatMeth`; inside the class, the size's descriptor is `RTTIsize.of("<n>")` (F-129). A class loader that would give an instance class a `double[]` field for `RR64` elements, way A4 of array decision A, which P-85 leaves open, does not exist and is unmeasured. The team left two separate traces of unboxing: the plan in `compiler/optimization/Unbox.java` lists what to unbox (a primitive, a singleton object, unboxed fields, and a `comprises` clause whose types are unboxable) and says nothing of the loader or of instantiations; and `InstantiatingClassloader` has an empty stub, `if (false)`, whose comment promises "all the magic expando-stuff". Walk instantiates generics in its own evaluator, not by classes. Observed in probe 1's class files with `javap` (`coordinator/array-design.md` section 9); the two traces read in the code. Detail: `perf-probes/nat/java.md` section 1; `coordinator/array-design.md` section 2; `reviews/array-design-ways.md` section 3, way A4.

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · rewritten · from `explorations/perf-probes/unboxed-store/REPORT.md`, "8. Against the record" · commit `765b82061` · by record correction of 2026-12-11: the unboxed-store probe found that for arrays the loader is not what keeps the elements boxed (cites [S6])

## F-22, changed

- Size: at the base 1146 characters; at the landing 1146 characters; now 1372 characters, over 600.
- Section now: "Execution model".

At the base:

- F-22 **When a component's name differs from the api that it exports, neither path finds the component, for an exported function or variable alike.** The specification resolves an imported api to any component that exports it (`Specification/basic/components/overview.tex`). The tree looks for the component only under the api's name, in `Linker.whoIsImplementingMyAPI`, unless a user maps the api to its component by hand with the `alink` or `clink` command of `linker/LinkShell.java`. So `fortress link` and walk refuse the program at link or at load. The code generator names a reference to an exported declaration after the api, and the declaring class after the component. The link step rewrites such a reference to the component only when the repository names it, so files compiled one by one, without `fortress link`, fail when they run (R-320, the messages and the workaround). The missing step is the component repository's: finding the component that exports the api. Gated by the expected failure `compiler_tests/XXXExportVarRungXLinked.test`. Detail: `compile-ladder/rung-export-var/REPORT.md`, "The measurement that separates them".

Now:

- F-22 **When a component's name differs from the api that it exports, neither path finds the component, for an exported function or variable alike.** The specification resolves an imported api to any component that exports it (`Specification/basic/components/overview.tex`). The tree looks for the component only under the api's name, in `Linker.whoIsImplementingMyAPI`, unless a user maps the api to its component by hand with the `alink` or `clink` command of `linker/LinkShell.java`. So `fortress link` and walk refuse the program at link or at load. The code generator names a reference to an exported declaration after the api, and the declaring class after the component. The link step rewrites such a reference to the component only when the repository names it, so files compiled one by one, without `fortress link`, fail when they run (R-320, the messages and the workaround). The missing step is the component repository's: finding the component that exports the api. No api of the one library is implemented by a component of another name: every `Library/*.fsi` and `ProjectFortress/LibraryBuiltin/*.fsi` has a `.fss` of its name, but `Executable`, which a program exports (read in the tree). Gated by the expected failure `compiler_tests/XXXExportVarRungXLinked.test`. Detail: `compile-ladder/rung-export-var/REPORT.md`, "The measurement that separates them".

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · rewritten · from `explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "For FACTS" · commit `d0293735c` · by record correction of 2026-12-11: the harvest read that the one library meets no such case, so the switch-over's run does not stand on R-320 (cites [S7])

Report sections that the entry cites: [S8] `compile-ladder/rung-export-var/REPORT.md`, "The measurement that separates them".

## F-53, changed

- Size: at the base 1904 characters; at the landing 1906 characters; now 1906 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 40's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 40's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

Now:

- F-53 **At the last landed gate, climb batch 40b's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 40b's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-11 10:02Z · rewritten · by climb batch 40b commit stage: from compile-ladder/climb-batch-40b/gate/distance.txt line 2 (#total 0), line 12 (#crash none), line 1 (14 components), and compile-ladder/climb-batch-40b/gate/checker-count.txt line 16 (#total 0), line 18 (#crash none); compile-ladder/gate/distance-sites.tsv holds its header alone; the batch number in the title and the evidence

## F-58, changed

- Size: at the base 2824 characters; at the landing 2789 characters; now 2789 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-58 **Under the compiled checker against the one library, microGPT's Fable C5 has no error site, and C4 (the flat program) and the APL program stop at their models' `+`, `-` and `×` between arrays without sizes.** Their vocabularies have no site of their own, and C5's four components give no crash. A stop is not a site: at such an operator the checker ends the declaration with an internal error (R-1346), and the count shows the declaration as stopped. C4 has 2 distinct sites of its own: `FlatArrays` 0, `FlatData` 2 (the loaders' `parseRow`), `MicroGptFlat` 0 with three declarations, `rmsn_b`, `step` and `adam`, stopped at a refused `+` or `-` between arrays without sizes, `MicroGptFlatQuick` 0 and none stopped. The APL program has 3: `FlatArrays2` 0, `AplMg` 0, `FlatData2` 2 (`parseRow`), and one site at `AplMgSyntax.fsi:1:2`, reported in `step` and in `adam`, where the program's grammar writes each binding statement as a function expression applied where it stands (R-1428); `MicroGptApl` 0, with `rmsn_b` and `sm_b` stopped at a refused `-` and `×`. The vocabularies write the index bound `I extends Index` at each generic declaration over an index (P-156) and the library's ring bound where an element type reaches `Vector` or `Matrix`, and declare `DOT`, `view`, `gather`, a number times an array and `outerLt` at the models' unsized types (F-479), which clears those sites of the models. No declaration can clear `+`, `-` or `×` between two arrays without sizes, which the Meet Rule refuses (F-478), so those lines need their arrays' sizes in their types (P-87: the model's text stays, and decision D, its sized array types, is the curator's to decide): `explorations/run-c4/src/MicroGptFlat.fss:27`, `:52`, `:72` and `explorations/apl/mg/MicroGptApl.fss:46`, `:48`, and every `+`, `-` and product of `step` and `adam` behind them. Each count is a floor: the checker reads no more of a declaration after its first refusal, and the driver prints R-1346's internal error as `DECL-CRASH`, which `sites.py` counts as no site. A copy of C4 whose arrays are all sized from the `nat` static parameters of one generic object has none (F-450, C4 with static hyperparameters). No site: the numeral powers; `1.0 s` in `MicroGptFlat` and `MicroGptFlatQuick`, a float numeral beside a `ZZ32` value, which checks at `RR64`'s product (F-366); `matShape`'s `if` of pairs; and the sum in `matOffset`, with or without its static argument (F-364). Counted once each on `2bf480581b` (C5 on `d78f3e4b8f`), the same on the vocabularies' later fix `c6e938ed7d`; no test checks it. Command: `compile-ladder/plan-31/probes/model-closure/run.sh check`, counted by `compile-ladder/plan-39/probes/static-hyperparameters/sites.py`. Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "F-58's command, step by step".

Now:

- F-58 **Under the compiled checker against the one library, microGPT's Fable C5 and C4 (the flat program) have no error site, and the APL program has one, at its grammar's binding statements, with no declaration stopped.** Their vocabularies have no site of their own, and C5's four components give no crash. A stop is not a site: at a refused operator the checker ends the declaration with an internal error (R-1346), and the count shows the declaration as stopped. C4 has no site: `FlatArrays`, `FlatData`, `MicroGptFlat` and `MicroGptFlatQuick` 0 each, and no declaration stopped. The APL program has 1: `FlatArrays2`, `AplMg`, `FlatData2` and `MicroGptApl` 0, and one site at `AplMgSyntax.fsi:1:2`, reported in the object `Gpt` (its step) and in `adam`, where the program's grammar writes each binding statement as a function expression applied where it stands, a form that the checker accepts written in a program since R-1428's fix but refuses as the grammar expands it (R-1441); none stopped. Arrays sized at run time stay unsized: the loaders' `parseRow` takes the unsized `Array[\RR64,ZZ32\]` and `numbersOf` discards its count with `ignore` (`explorations/run-c4/src/FlatData.fss:44`, `:64`; `explorations/apl/mg/FlatData2.fss:47`, `:67`; P-87, a loader's line). The vocabularies write the index bound `I extends Index` at each generic declaration over an index (P-156) and the library's ring bound where an element type reaches `Vector` or `Matrix`, and declare every operation at sized types, the models' arrays sized from the `nat` static parameters of one `object Gpt` (decision D, P-87); no declaration at unsized types remains (F-478). Each count is a floor: the checker reads no more of a declaration after its first refusal, and the driver prints R-1346's internal error as `DECL-CRASH`, which `sites.py` counts as no site; behind R-1441 nothing of the APL program's step and Adam is read. C4 itself, its arrays all sized, has none, as the probe's sized copy of C4 had (F-450, C4 with static hyperparameters). No site: the numeral powers; `1.0 s` in `MicroGptFlat` and `MicroGptFlatQuick`, a float numeral beside a `ZZ32` value, which checks at `RR64`'s product (F-366). Counted on `cbcf11f28c`, decision D's sized programs (C5 on `d78f3e4b8f`), and the APL program's one site again on rung N's code over decision D's prototype; no test checks it. Command: `compile-ladder/plan-31/probes/model-closure/run.sh check`, counted by `compile-ladder/plan-39/probes/static-hyperparameters/sites.py`, as `compile-ladder/rung-model-vocabularies-checker/probes/f58.sh` runs them. Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "F-58's command, step by step"; the sized programs, `compile-ladder/rung-model-sized-types/REPORT.md`, "The runs, before and after".

History blocks of the range:

- Written by the gather: 2026-12-11 05:09Z · rewritten · from `explorations/compile-ladder/rung-model-sized-types/REPORT.md`, "The runs, before and after" · by climb batch 40b gather: climb batch 40b rung Z's record: decision D's sized programs, C4 0 sites, the APL program 1 (R-1441 since rung N's fix of R-1428) (cites [S9])

Report sections that the entry cites: [S10] `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "F-58's command, step by step"; [S9] `compile-ladder/rung-model-sized-types/REPORT.md`, "The runs, before and after".

## F-59, changed

- Size: at the base 1519 characters; at the landing 1455 characters; now 1455 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-59 **`SUM` and `PROD` take their identity from their static argument, through the library's `additiveIdentity` and `multiplicativeIdentity`.** They build P-78 with a witness `typecase`: a `typecase` over a `() -> T` function, with one clause for each number type. A type that no clause names falls to the fallback, `else => cast[\T\](0)` in `additiveIdentity` and `else => cast[\T\](1)` in `multiplicativeIdentity`, which casts a numeral to the type, so that the compiled checker accepts the fallback. So under walk an empty or filtered `SUM` over an additive group that is not a number type ends in `CastError` (R-436). An unwritten static argument is inferred by the compiled checker (F-364, F-221) and by walk (F-228). The flat program of the model has one clause-form sum, `∑[j <- 0#i] matCount(j)` in `matOffset` of `explorations/run-c4/src/MicroGptFlat.fss`. It writes none, and it is the body of a top-level function declared `ZZ32`, so both paths sum at `ZZ32`. The team's tests write the argument, and so does the interpreter's library at its own sites (F-285). `SUM e` over a collection `e`, and `x DOT y`, need none (P-78): under walk `SUM <|1, 2, 3|>` is 6, its list read at `ZZ32` (F-344). Gated, for the witness and a plain bound, by `compiler_tests/WitnessIdentityRungG` and `InferBigOperatorUnwritten`; for an unwritten reduction whose bound names its parameter, by `compiler_tests/InferBigOperatorSelfBound`. Detail: `perf-probes/where-clauses/REPORT.md` A.2.3 (the casts at the fallbacks) and A.4.

Now:

- F-59 **`SUM` and `PROD` take their identity from their static argument, through the library's `additiveIdentity` and `multiplicativeIdentity`.** They build P-78 with a witness `typecase`: a `typecase` over a `() -> T` function, with one clause for each number type. A type that no clause names falls to the fallback, `else => cast[\T\](0)` in `additiveIdentity` and `else => cast[\T\](1)` in `multiplicativeIdentity`, which casts a numeral to the type, so that the compiled checker accepts the fallback. So under walk an empty or filtered `SUM` over an additive group that is not a number type ends in `CastError` (R-436). An unwritten static argument is inferred by the compiled checker (F-364, F-221) and by walk (F-228). The flat program of the model has no clause-form sum: its two sums, `∑ e` in `sm` and `∑ vm` in `Gpt`'s `step`, are over arrays (`explorations/run-c4/src/MicroGptFlat.fss:25`, `:44`). The team's tests write the argument, and so does the interpreter's library at its own sites (F-285). `SUM e` over a collection `e`, and `x DOT y`, need none (P-78): under walk `SUM <|1, 2, 3|>` is 6, its list read at `ZZ32` (F-344). Gated, for the witness and a plain bound, by `compiler_tests/WitnessIdentityRungG` and `InferBigOperatorUnwritten`; for an unwritten reduction whose bound names its parameter, by `compiler_tests/InferBigOperatorSelfBound`. Detail: `perf-probes/where-clauses/REPORT.md` A.2.3 (the casts at the fallbacks) and A.4.

History blocks of the range:

- Written by the gather: 2026-12-11 05:09Z · rewritten · from `explorations/compile-ladder/rung-model-sized-types/SKEPTIC.md`, "Findings and fixes" · by climb batch 40b gather: climb batch 40b rung Z's record, its skeptic's a024d3d6e0: matOffset went with decision D's diff (cites [S11])

## F-73, changed

- Size: at the base 2280 characters; at the landing 2970 characters; now 2970 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-73 **The compiled checker infers a generic call's static arguments with coercion.** A type parameter that is the whole type of each parameter it occurs in, as `T` in `pick[\T\](x: T, y: T)`, takes the narrowest type that every one of its arguments converts into and its bound permits. It looks for that type among the arguments' static types, their coercion targets and its bound, the bound only when it is a trait type other than `Object` or `Any`. A type parameter that another argument fixes, through a type such as `Box[\T\]`, also lets a narrower argument convert at a parameter typed `T`: for `scale[\T\](b: Box[\T\], x: T)` and `b: Box[\RR64\]`, `scale(b, 3)` takes `T = RR64` and converts the `3`. The call's expected type takes part too (F-78). Walk also infers with coercion, from the arguments' run-time types (F-137). It builds P-74, by which a generic call over mixed integer widths takes the narrowest type into which its arguments coerce, and P-49, by which the checker tries a call by subtyping first and coerces its arguments only when that attempt is not kept. With no expected type, a type parameter whose arguments hold numerals meets them by the rule of a join (F-380, the meeting rule), so `pickb(z, 1)` for `pickb[\T\](a: T, b: T): T` and `z: ZZ64` is a `ZZ64` (`impls/Functionals.scala`, `preDefault`, `numeralMeeting`; `one_library_tests/OneLibraryNumeralMeetingRule`). Where the rule finds no type, the numeral keeps its numeral type beside the typed value, and the call runs with the numeral at its default: `pickb(u, -1)` for `u: NN32` runs at the `ZZ32` -1 (R-1373). The rule does not reach numerals that stand as elements of a tuple argument, so the order on pairs whose elements at one position are numerals of two defaults, as `(1,2) < (1,2.5)`, is refused under both libraries (R-1380). The coercion attempt refuses a call with a function argument whose parameter type is not written, as `fn x => x` (R-507), and a call beyond 64 combinations of candidate types (R-506). Gated by `compiler_tests/NatLitArgChecker`, `CoercionGenericFnCompiledRungC` and `InferCoercionShapes`. Detail: `compile-ladder/rung-inference-checker/REPORT.md` section 3.2; the meeting rule, `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why".

Now:

- F-73 **The compiled checker infers a generic call's static arguments with coercion.** A type parameter that is the whole type of each parameter it occurs in, as `T` in `pick[\T\](x: T, y: T)`, takes the narrowest type that every one of its arguments converts into and its bound permits. It looks for that type among the arguments' static types, their coercion targets and its bound, the bound only when it is a trait type other than `Object` or `Any`. A type parameter that another argument fixes, through a type such as `Box[\T\]`, also lets a narrower argument convert at a parameter typed `T`: for `scale[\T\](b: Box[\T\], x: T)` and `b: Box[\RR64\]`, `scale(b, 3)` takes `T = RR64` and converts the `3`. The call's expected type takes part too (F-78). Walk also infers with coercion, from the arguments' run-time types (F-137). It builds P-74, by which a generic call over mixed integer widths takes the narrowest type into which its arguments coerce, and P-49, by which the checker tries a call by subtyping first and coerces its arguments only when that attempt is not kept. With no expected type, a type parameter whose arguments hold numerals meets them by the rule of a join (F-380, the meeting rule), so `pickb(z, 1)` for `pickb[\T\](a: T, b: T): T` and `z: ZZ64` is a `ZZ64` (`impls/Functionals.scala`, `preDefault`, `numeralMeeting`; `one_library_tests/OneLibraryNumeralMeetingRule`). Where the rule finds no type, each numeral takes its default beside the typed value. The rule reaches the elements of a tuple argument at a tuple parameter type, so against the one library the order on pairs whose elements at one position are numerals of two defaults, as `(1,2) < (1,2.5)`, is accepted and answers `true` (`one_library_tests/PairOrderNumeralsOfTwoDefaults`; the prelude was not run), and `pickb(u, -1)` for `u: NN32` meets at `ZZ64` (`tests/NumeralMeetingRuleWalk.fss:33`, which passes compiled under the one library). Typed values alone of different number types meet as a type parameter's arguments do, so `firstR(z, w)` and `tupS((z, w))` for a `ZZ32` and a `ZZ64` instantiate at `ZZ64` (`one_library_tests/InferTupleMixedWidthsOneLibrary`). At a type parameter that a typed value and a float numeral fix, where the candidates tie, the union instance stands and the value stays unconverted, as `firstA(k, 2.5)` for `k: ZZ32` at `OR(ZZ32,RR64)` (R-1444). The coercion attempt refuses a call with a function argument whose parameter type is not written, as `fn x => x` (R-507), and a call beyond 64 combinations of candidate types (R-506). Gated by `compiler_tests/NatLitArgChecker`, `CoercionGenericFnCompiledRungC` and `InferCoercionShapes`. Detail: `compile-ladder/rung-inference-checker/REPORT.md` section 3.2; the meeting at a tuple argument and of typed values alone, `compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "What changed and why"; the meeting rule, `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-11 05:02Z · rewritten · from `explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "What changed and why" · by climb batch 40b gather: climb batch 40b rung N's record: a numeral beside a value takes its default where the rule finds no type (R-1373), the rule reaches a tuple argument's elements (R-1380), typed values alone promote (R-1379); its skeptic's R-1444 (cites [S12])

Report sections that the entry cites: [S12] `compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "What changed and why"; [S13] `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why".

## F-92, changed

- Size: at the base 1878 characters; at the landing 1979 characters; now 1979 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-92 **The one library declares the order on pairs and triples by `<` and `CMP`, and the comparison values' `CMP` and `LEXICO`.** The order operators on pairs and triples bound each element by `StandardPartialOrder`. The bound follows the team's bodies, which compare the elements by `CMP`, which `StandardPartialOrder` declares, and `LEXICO` (`a874948ac:Library/FortressLibrary.fss:4290-4294`), and it builds P-154, by which a pair of floats stays ordered (way 1b of `reviews/tuple-comparisons-judgement.md`; `compile-ladder/rung-tuple-orders/REPORT.md` section 1). Walk refuses at the call a tuple with an element whose type is not a partial order, as `()`, also where earlier elements decide, as `(1,()) < (2,())`. Under walk, numerals of two defaults at one position meet at the narrowest default, and typed numbers at the narrowest type that holds them, as `(1,2) < (1,2.5)` is `true` (observed in `tests/TupleOrderMixedWalk.fss`); walk refuses numbers of types that meet at no narrowest type, as a `ZZ64` and an `RR64`. The compiled checker refuses `(1,2) < (1,2.5)` under both libraries (R-1380). Operands whose declared type fixes their element types, as `p: (ZZ32,RR64) = (1,2)`, convert and compare. `CMP` agrees with `<`. Unordered deciding elements give `false`, or `Unordered` for `CMP`. With `Unordered` on the right, `LEXICO` follows the specification's table: `LessThan` and `GreaterThan` give themselves, and `EqualTo` gives `Unordered` (`Specification/advanced-lib/comparison.tex`, "Top-level Total Comparison Values"; source `Library/FortressLibrary.fss`, the comparison values' `LEXICO` and `CMP`). Gated by `tests/TupleOrder*` and `tests/LexicoUnorderedWalk.fss`. Detail: `compile-ladder/rung-tuple-orders/REPORT.md` sections 1 and 6; for `CMP` and `LEXICO`, `compile-ladder/rung-library-numbers-comparisons/REPORT.md`, "What changed and why, row by row".

Now:

- F-92 **The one library declares the order on pairs and triples by `<` and `CMP`, and the comparison values' `CMP` and `LEXICO`.** The order operators on pairs and triples bound each element by `StandardPartialOrder`. The bound follows the team's bodies, which compare the elements by `CMP`, which `StandardPartialOrder` declares, and `LEXICO` (`a874948ac:Library/FortressLibrary.fss:4290-4294`), and it builds P-154, by which a pair of floats stays ordered (way 1b of `reviews/tuple-comparisons-judgement.md`; `compile-ladder/rung-tuple-orders/REPORT.md` section 1). Walk refuses at the call a tuple with an element whose type is not a partial order, as `()`, also where earlier elements decide, as `(1,()) < (2,())`. Under walk, numerals of two defaults at one position meet at the narrowest default, and typed numbers at the narrowest type that holds them, as `(1,2) < (1,2.5)` is `true` (observed in `tests/TupleOrderMixedWalk.fss`); walk refuses numbers of types that meet at no narrowest type, as a `ZZ64` and an `RR64`. Against the one library the compiled checker accepts `(1,2) < (1,2.5)` and the order answers `true` (`one_library_tests/PairOrderNumeralsOfTwoDefaults`); the prelude was not run. Operands whose declared type fixes their element types, as `p: (ZZ32,RR64) = (1,2)`, convert and compare. `CMP` agrees with `<`. Unordered deciding elements give `false`, or `Unordered` for `CMP`. With `Unordered` on the right, `LEXICO` follows the specification's table: `LessThan` and `GreaterThan` give themselves, and `EqualTo` gives `Unordered` (`Specification/advanced-lib/comparison.tex`, "Top-level Total Comparison Values"; source `Library/FortressLibrary.fss`, the comparison values' `LEXICO` and `CMP`). Gated by `tests/TupleOrder*` and `tests/LexicoUnorderedWalk.fss`. Detail: `compile-ladder/rung-tuple-orders/REPORT.md` sections 1 and 6; for `CMP` and `LEXICO`, `compile-ladder/rung-library-numbers-comparisons/REPORT.md`, "What changed and why, row by row".

History blocks of the range:

- Written by the gather: 2026-12-11 05:02Z · rewritten · from `explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "What changed and why" · by climb batch 40b gather: climb batch 40b rung N's record: R-1380 fixed against the one library (cites [S12])

Report sections that the entry cites: [S14] `Specification/advanced-lib/comparison.tex`, "Top-level Total Comparison Values"; [S15] `compile-ladder/rung-library-numbers-comparisons/REPORT.md`, "What changed and why, row by row".

## F-119, changed

- Size: at the base 2485 characters; at the landing 2775 characters; now 2775 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-119 **The library declares `+`, `-`, `MIN` and `MAX` between an array and a number as sixteen generic declarations, the scalar extension, and declares `+` and `-` with a number also as two functional methods of trait `Vector`.** The sixteen are the four operators between an `Array[\T,I\]` and a scalar `T`, in both orders, answering the unsized `Array[\T,I\]`, and the same four between a `Matrix[\T,n,m\]` and a `T`, in both orders, answering the sized `Matrix[\T,n,m\]`. At `Array`, `T` is bounded by `Number` and `AdditiveGroup[\T\]` for `+` and `-`, by `Number` and `StandardMin[\T\]` for `MIN`, and by `Number` and `StandardMax[\T\]` for `MAX`; `I` is bounded by `Index`. At `Matrix`, `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, and also by `StandardMin[\T\]` for `MIN` and by `StandardMax[\T\]` for `MAX`. At a `Vector[\T,n\]`, trait `Vector` declares `+` and `-` with the vector first as functional methods answering `Vector[\T,n\]` (`Library/FortressLibrary.fsi:1790-1791`; `one_library_tests/SizedScalarExtensionVectorChecked`). Not declared at a `Vector`: `+` and `-` with the number first, and `MIN` and `MAX` in either order. As top-level sized declarations P-45's positional rule refuses them beside the unsized block (F-75); as functional methods walk refuses the number-first two beside `AdditiveGroup`'s `+` (R-1424), and both paths refuse `MIN` and `MAX` under a method condition on the trait's parameter (R-1342). At a number type that a program declares, the two `Vector` methods run, and the eight declarations between a `Matrix` and a number raise `CastError` (F-264, the operators that cast and those built by `tabulate`). The bounds are read in `Library/FortressLibrary.fsi`. Gated by `tests/ArrayScalarExtension.fss`, `tests/ArrayOperatorsBesideLibrary.fss`, `one_library_tests/SizedScalarExtensionChecked`, `one_library_tests/SizedScalarExtensionVectorChecked` and `tests/SizedScalarExtensionWalk.fss`. The second imports the fixture `test_library/ArrayOperatorVocabulary`, which declares two overloads each of `MINMAX`, `+` and juxtaposition over the library's arrays. Walk checks such overloads against the library's only on a cold cache (F-269). So a pass of that test shows that they coexist with the library only if the run started from an empty cache. Detail: `reviews/library-scalar-extension-review.md`, change 1, the block's origin; the `Matrix` four, `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

Now:

- F-119 **The library declares `+`, `-`, `MIN` and `MAX` between an array and a number as sixteen generic declarations, the scalar extension, and declares `+` and `-` with a number also as two functional methods of trait `Vector`.** The sixteen are the four operators between an `Array[\T,I\]` and a scalar `T`, in both orders, answering the unsized `Array[\T,I\]`, and the same four between a `Matrix[\T,n,m\]` and a `T`, in both orders, answering the sized `Matrix[\T,n,m\]`. At `Array`, `T` is bounded by `Number` and `AdditiveGroup[\T\]` for `+` and `-`, by `Number` and `StandardMin[\T\]` for `MIN`, and by `Number` and `StandardMax[\T\]` for `MAX`; `I` is bounded by `Index`. At `Matrix`, `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, and also by `StandardMin[\T\]` for `MIN` and by `StandardMax[\T\]` for `MAX`. At a `Vector[\T,n\]`, trait `Vector` declares `+` and `-` with the vector first as functional methods answering `Vector[\T,n\]` (`Library/FortressLibrary.fsi:1790-1791`; `one_library_tests/SizedScalarExtensionVectorChecked`). Not declared at a `Vector`: `+` and `-` with the number first, and `MIN` and `MAX` in either order. As top-level sized declarations P-45's positional rule refuses them beside the unsized block (F-75); as functional methods of a trait that is not an array, walk reads the number-first two beside `AdditiveGroup`'s `+` on their declared domains (`tests/GenericTraitNumberFirstMethodWalk.fss`), and such a trait's number-first `+` breaks the Meet Rule beside the library's number-first `+` of an array unless the trait excludes `HasRank` (`tests/GenericTraitNumberFirstOperatorWalk.fss`), and both paths refuse `MIN` and `MAX` under a method condition on the trait's parameter (R-1342). At a number type that a program declares, the two `Vector` methods run, and the eight declarations between a `Matrix` and a number raise `CastError` (F-264, the operators that cast and those built by `tabulate`). The bounds are read in `Library/FortressLibrary.fsi`. Gated by `tests/ArrayScalarExtension.fss`, `tests/ArrayOperatorsBesideLibrary.fss`, `one_library_tests/SizedScalarExtensionChecked`, `one_library_tests/SizedScalarExtensionVectorChecked` and `tests/SizedScalarExtensionWalk.fss`. The second imports the fixture `test_library/ArrayOperatorVocabulary`, which declares two overloads each of `MINMAX`, `+` and juxtaposition over the library's arrays. Walk checks such overloads against the library's only on a cold cache (F-269). So a pass of that test shows that they coexist with the library only if the run started from an empty cache. Detail: `reviews/library-scalar-extension-review.md`, change 1, the block's origin; the `Matrix` four, `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-11 05:04Z · rewritten · from `explorations/compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row" · by climb batch 40b gather: climb batch 40b rung W1's record: R-1424 fixed (cites [S16])

Report sections that the entry cites: [S17] `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

## F-232, changed

- Size: at the base 1639 characters; at the landing 1690 characters; now 1690 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-232 **The syntax tree's node hashes start from their class names, not from the JVM's identity hashes.** Every generated node's hash starts from the hash of its class's name: makeAST's post-processing of ASTGen's output writes that start, and so do the in-repo generators (`build.xml`). A field whose type holds an `Option` is hashed by `NodeHash.of` (`nodes_util/NodeHash.java`), since the PLT `Option` classes hash by identity. So hash maps and sets of nodes that hold neither of the two kinds of value named next iterate in one order whatever code asked for an identity hash before, and so do the apis that `StaticChecker.checkApis` takes in turn. Two kinds of value that nodes hold still hash through identity hashes, and so do the nodes that hold them. An inference variable's id is a bare `Object` (`NodeFactory`), but no output of the count stage moves through its hash. Walk's `_WrappedFValue` hashes its `FValue` by walk's own hash, which can be an identity hash (R-430, walk's ambiguity message order). `DeclaredFunction`s, entries of the checker's index and not nodes, also hash by identity, but no choice of `ApiTypeExtractor` depends on their order (F-370), and no choice among a call's declarations does (F-408), nor the code generator's choice among a bridge's candidates, which takes them by place (`compiler_tests/BridgeTieByPlaceCompiled`); some orders in which the code generator writes a class still follow them (F-354, the code generator's byte orders). Gated by `NodeHashJUTest`, and `ApiTypeExtractor`'s choice by `OmittedReturnTypeFromApi`. Detail: `compile-ladder/rung-ast-hashes/REPORT.md` sections 4.2 to 4.4.

Now:

- F-232 **The syntax tree's node hashes start from their class names, not from the JVM's identity hashes.** Every generated node's hash starts from the hash of its class's name: makeAST's post-processing of ASTGen's output writes that start, and so do the in-repo generators (`build.xml`). A field whose type holds an `Option` is hashed by `NodeHash.of` (`nodes_util/NodeHash.java`), since the PLT `Option` classes hash by identity. So hash maps and sets of nodes that hold neither of the two kinds of value named next iterate in one order whatever code asked for an identity hash before, and so do the apis that `StaticChecker.checkApis` takes in turn. Two kinds of value that nodes hold still hash through identity hashes, and so do the nodes that hold them. An inference variable's id is a bare `Object` (`NodeFactory`), but no output of the count stage moves through its hash. Walk's `_WrappedFValue` hashes its `FValue` by walk's own hash, which can be an identity hash (R-430, walk's ambiguity message order). `DeclaredFunction`s, entries of the checker's index and not nodes, also hash by identity, but no choice of `ApiTypeExtractor` depends on their order (F-370), and no choice among a call's declarations does (F-408), nor the code generator's choice among a bridge's candidates, which takes them by place (`CodeGen.PLACE_ORDER`; no test, its program test refused by the Meet Rule); and two cold compiles under two hash modes give the code generator's classes the same bytes (F-354, the code generator's byte orders). Gated by `NodeHashJUTest`, and `ApiTypeExtractor`'s choice by `OmittedReturnTypeFromApi`. Detail: `compile-ladder/rung-ast-hashes/REPORT.md` sections 4.2 to 4.4.

History blocks of the range:

- Written by the gather: 2026-12-11 05:00Z · rewritten · from `explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1382" · by climb batch 40b gather: climb batch 40b rung C's record (the bridge's test gone) and rung D's (R-996's last orders fixed) (cites [S18])

## F-240, changed

- Size: at the base 973 characters; at the landing 1100 characters; now 1100 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 75 s and its distance stage 129 s at the last landed gate, climb batch 40's.** The count table records no seconds, so its time is read from the file times of the gate's log. Those are the times of `checker-count/javac.txt` and `checker-count/run.txt`, and nothing ran beside the count stage. The distance table's `#seconds` row gives 129 s for its 14 components, 83 s of them for `FortressLibrary`. The gate ran on a 2.30 GHz Intel Xeon with 4 CPUs, as the table's `#machine` row gives. The distance stage started at a load of 0.27, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load and on a like host. Source: the file times of the gate's log, and `compile-ladder/climb-batch-40/gate/distance.txt`. Detail, for how load lengthens a stage: `reviews/batch-16-review.md`, section 2.

Now:

- F-240 **The checker's count stage takes about 115 s and its distance stage 173 s at the last landed gate, climb batch 40b's.** The count table records no seconds, so its time is read from the file times of the gate's log. Those are the times of `checker-count/javac.txt` and `checker-count/run.txt`. The gate took over both stages from the review's repair, which ran them on `f3a61e53ab`, the landed code, one after the other, the distance stage first; the gate copied them into its paths with their file times, so nothing of the gate ran beside either. The distance table's `#seconds` row gives 173 s for its 14 components, 105 s of them for `FortressLibrary`. The stages ran on a 2.10 GHz Intel Xeon with 4 CPUs, as the table's `#machine` row gives. The distance stage started at a load of 0.40. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load and on a like host. Source: the file times of the gate's log, and `compile-ladder/climb-batch-40b/gate/distance.txt`. Detail, for how load lengthens a stage: `reviews/batch-16-review.md`, section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-11 10:02Z · rewritten · by climb batch 40b commit stage: both stages taken over from the review's repair's runs on f3a61e53ab (tmp/repair-review/ copied into the gate's paths), read as runs with nothing of the gate beside them: the count stage's seconds from the file times of the gate's log, checker-count/javac.txt 07:21:42 to checker-count/run.txt 07:23:35, 113 s, written about 115 s, without step 7's test; the distance stage's from compile-ladder/climb-batch-40b/gate/distance.txt, line 1 (14 components), line 13 (#seconds 173, FortressLibrary 105), line 14 (#machine 2.10GHz, load at start 0.40), without the words that it ran beside the first minutes of testFast; where each run came from said in the entry; the batch number in the title and the path

## F-250, changed

- Size: at the base 2654 characters; at the landing 3208 characters; now 3208 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-250 **Inside a declaration, the compiled checker reads a `where` clause's trait constraint `X extends B` as a bound of `X`.** A constraint on the declaration's own static parameter is added to that parameter's bound in the declaration's arrow, its function type, so a call is checked against it. So a method's condition on its trait's or object's static parameter bounds that parameter in the method's body (`compiler_tests/WhereBoundMethodChecker`), and a call that breaks a function's own constraint is refused (`compiler_tests/XXXWhereBoundFunctionCall`, which refuses `g("s")`). The overloading check reads such a constraint as a bound too, on the own static parameters of a function, a functional method or a method, but not on a trait's parameter or on a `where` clause's own variable (`OverloadingChecker.boundedStaticParameters`). So two overloads that differ only in their clauses over excluding traits are valid (`compiler_tests/WhereBoundOverloadCompiled`, and for an object's methods `WhereBoundMethodOverloadCompiledLink`); a declaration with the clause beside the same one without it is valid (`WhereBoundBesideUnboundedCompiled`); and `f[\T\](x: T): ZZ32 where { T extends A }` beside `f(x: B): ZZ32`, for unrelated `A` and `B`, is refused, 'Invalid overloading of f', as walk refuses it (F-27). Past the checker, such a pair stops the code generator where the two share a static parameter's name (R-1212), a compiled run of such a pair can die, as one of two generic declarations whose bounds differ does (R-537), and an object's two such methods fail to load (R-1389); so a test of such a pair asserts the checker's answer, not a run. A static argument written at a top-level call is not checked against that bound, so `g[\String\]("s")` is accepted (R-470). F-256 holds where the checker reads the constraints at a dotted call, at a type's use and at a `comprises` clause, with its other limits. The library edits that landed with this reading are F-242's (the generic `distribute`, and the `where` conditions on `SumReduction`'s `distribute` overloads for `MAX` and `MIN`) and F-59's (`additiveIdentity`'s and `multiplicativeIdentity`'s fallbacks written `cast[\T\](0)` and `cast[\T\](1)`) and `embiggen` typed `BigReduction[\T,T\]`. Evidence: observed in the tests named, the pair beside a plain declaration in a run of the rung that built the overloading check. Detail: `compile-ladder/rung-library-distribute/REPORT.md` section 1; the overloading check, `compile-ladder/rung-checker-overloading-triage/REPORT.md`, "1. What changed and why", and the pair beside a plain declaration, its section "5. Programs run old against new".

Now:

- F-250 **Inside a declaration, the compiled checker reads a `where` clause's trait constraint `X extends B` as a bound of `X`.** A constraint on the declaration's own static parameter is added to that parameter's bound in the declaration's arrow, its function type, so a call is checked against it. So a method's condition on its trait's or object's static parameter bounds that parameter in the method's body (`compiler_tests/WhereBoundMethodChecker`), and a call that breaks a function's own constraint is refused (`compiler_tests/XXXWhereBoundFunctionCall`, which refuses `g("s")`). The overloading check reads such a constraint as a bound too, on the own static parameters of a function, a functional method or a method, but not on a trait's parameter or on a `where` clause's own variable (`OverloadingChecker.boundedStaticParameters`). So two overloads that differ only in their clauses over excluding traits are valid (`compiler_tests/WhereBoundOverloadCompiled`, and for an object's methods `WhereBoundMethodOverloadCompiledLink`); a declaration with the clause beside the same one without it is valid (`WhereBoundBesideUnboundedCompiled`); and `f[\T\](x: T): ZZ32 where { T extends A }` beside `f(x: B): ZZ32`, for unrelated `A` and `B`, is refused, 'Invalid overloading of f', as walk refuses it (F-27). Past the checker, such a pair stops the code generator where the two share a static parameter's name (R-1212), a compiled run of such a pair can die, as one of two generic declarations whose bounds differ does (R-537), and an object's two such methods fail to load (R-1389); so a test of such a pair asserts the checker's answer, not a run. The abstract-method check reads such a constraint on a method's own static parameter as a bound too (`AbstractMethodChecker.domainApart`, through `OverloadingChecker.boundedStaticParameters` in the companion object), so a method under a `where` bound implements an abstract method with the bound in its header and runs through the trait compiled (`compiler_tests/WhereBoundImplementsAbstract`); walk refuses that object at load (R-1395). A static argument written at a top-level call is not checked against that bound, so `g[\String\]("s")` is accepted (R-470). F-256 holds where the checker reads the constraints at a dotted call, at a type's use and at a `comprises` clause, with its other limits. The library edits that landed with this reading are F-242's (the generic `distribute`, and the `where` conditions on `SumReduction`'s `distribute` overloads for `MAX` and `MIN`) and F-59's (`additiveIdentity`'s and `multiplicativeIdentity`'s fallbacks written `cast[\T\](0)` and `cast[\T\](1)`) and `embiggen` typed `BigReduction[\T,T\]`. Evidence: observed in the tests named, the pair beside a plain declaration in a run of the rung that built the overloading check. Detail: `compile-ladder/rung-library-distribute/REPORT.md` section 1; the abstract-method check, `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1395, the checker's half"; the overloading check, `compile-ladder/rung-checker-overloading-triage/REPORT.md`, "1. What changed and why", and the pair beside a plain declaration, its section "5. Programs run old against new".

History blocks of the range:

- Written by the gather: 2026-12-11 05:00Z · rewritten · from `explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1395, the checker's half" · by climb batch 40b gather: climb batch 40b rung C's record: the abstract-method check reads a method's own where constraint (R-1395's checker half) (cites [S19])

Report sections that the entry cites: [S19] `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1395, the checker's half"; [S20] `compile-ladder/rung-checker-overloading-triage/REPORT.md`, "1. What changed and why".

## F-268, changed

- Size: at the base 2410 characters; at the landing 3091 characters; now 3091 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-268 **The code generator emits an `extends` clause's static argument that is `Any`, a tuple type, an arrow type or an array type, and tuple and arrow types nested in each other.** It emits `Any` as a `GETSTATIC` of the `ONLY` field of `Any`'s RTTI class (`CodeGen.generateAnyTypeReference`, read in the code). A tuple or arrow element that is itself a tuple or an arrow is built as the top-level one is, so an object that extends `Holder[\((String, ZZ32), ZZ32)\]` has that instance's type. `Holder[\(Any, ZZ32)\]` and `Holder[\Any -> ZZ32\]` compile and run. A method call and a `typecase` at the instance run, since they read the class's interfaces (`runtimeSystem/InstantiatingClassloader.java`, read in the code). A generic dispatch that reads the instance's RTTI at a tuple or arrow static argument dies, as a call of `probe[\T\](h: Holder[\T\], x: T)` beside `probe(h: Any, x: Any)` (R-1300). Limits: `Bottom`, `Self`, or a type with a dimension or a unit, as such a static argument is refused, read in `CodeGen.generateTypeReference` and not run. The specification lets no program write `Bottom` and has no `Self` type, and dimensions and units are not built (R-26). An array type written as its trait there, as `Array1[\RR64,0,3\]` or `Vector[\RR64,3\]`, compiles and runs with `FORTRESS_LIBRARY=one`; written abbreviated, as `RR64[3]`, it compiles and runs with `FORTRESS_LIBRARY=one` too, the check of the entry reading it as the trait it stands for (`one_library_tests/AbbreviatedArrayExtendsOneLibrary`); against the compiler's prelude, which declares no array type, the checker crashes on it, 'Not in the trait table: CompilerLibrary.Array1' (R-1087). The array types were observed in runs of an object that extends such a trait; no trait that extends one was run. Tests: `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `ExtendsGenericAtTupleOfAny.test` (a tuple and an arrow), `ExtendsGenericAtNestedTuple.test`; the dispatch, `XXXTupleStaticArgDispatchCompiled`. Detail: `compile-ladder/rung-codegen-walls/REPORT.md`, "1. What changed, and why"; `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why"; `compile-ladder/rung-codegen-fields-verification/REPORT.md`, "What changed and why", and its `SKEPTIC.md`, "The first launch", for the dispatch; the abbreviated type, `compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why".

Now:

- F-268 **The code generator emits an `extends` clause's static argument that is `Any`, a tuple type, an arrow type or an array type, and tuple and arrow types nested in each other.** It emits `Any` as a `GETSTATIC` of the `ONLY` field of `Any`'s RTTI class (`CodeGen.generateAnyTypeReference`, read in the code). A tuple or arrow element that is itself a tuple or an arrow is built as the top-level one is, so an object that extends `Holder[\((String, ZZ32), ZZ32)\]` has that instance's type. `Holder[\(Any, ZZ32)\]` and `Holder[\Any -> ZZ32\]` compile and run. A method call and a `typecase` at the instance run, since they read the class's interfaces (`runtimeSystem/InstantiatingClassloader.java`, read in the code). A generic dispatch that reads the instance's RTTI at a tuple or arrow static argument runs, as a call of `probe[\T\](h: Holder[\T\], x: T)` beside `probe(h: Any, x: Any)`: the code generator calls a tuple's or an arrow's RTTI factory on its `$RTTIc` class (`Naming.stemClassToRTTIclass`, in `CodeGen.generateTupleTypeReference` and `generateArrowTypeReference`), as `MethodInstantiater.rttiReference` does, and builds an arrow's domain as one type, as the arrow's name writes it, so an arrow of no parameters or of several is an `Arrow*2` as a function value's RTTI is; so `seq(m)` over a matrix's elements runs too (`one_library_tests/OneLibraryRunMatrixElements`). Limits: `Bottom`, `Self`, or a type with a dimension or a unit, as such a static argument is refused, read in `CodeGen.generateTypeReference` and not run. The specification lets no program write `Bottom` and has no `Self` type, and dimensions and units are not built (R-26). An array type written as its trait there, as `Array1[\RR64,0,3\]` or `Vector[\RR64,3\]`, compiles and runs with `FORTRESS_LIBRARY=one`; written abbreviated, as `RR64[3]`, it compiles and runs with `FORTRESS_LIBRARY=one` too, the check of the entry reading it as the trait it stands for (`one_library_tests/AbbreviatedArrayExtendsOneLibrary`); against the compiler's prelude, which declares no array type, the checker crashes on it, 'Not in the trait table: CompilerLibrary.Array1' (R-1087). The array types were observed in runs of an object that extends such a trait; no trait that extends one was run. Tests: `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `ExtendsGenericAtTupleOfAny.test` (a tuple and an arrow), `ExtendsGenericAtNestedTuple.test`; the dispatch, `TupleStaticArgDispatchCompiled`. Detail: `compile-ladder/rung-codegen-walls/REPORT.md`, "1. What changed, and why"; `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why"; `compile-ladder/rung-codegen-fields-verification/REPORT.md`, "What changed and why", and its `SKEPTIC.md`, "The first launch", for the dispatch, with `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "R-1426, then R-1300 (fork D1)", and its `SKEPTIC.md`, "2. The fix: R-1300's arrow form at no and several parameters (`c11a33b179`)"; the abbreviated type, `compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-11 04:58Z · rewritten · from `explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "R-1426, then R-1300 (fork D1)" · by climb batch 40b gather: climb batch 40b rung D's record: a dispatch at a tuple or arrow static argument runs (R-1300 fixed), the arrow form by its skeptic's c11a33b179 (cites [S21])

Report sections that the entry cites: [S22] `compile-ladder/rung-codegen-walls/REPORT.md`, "1. What changed, and why"; [S23] `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why"; [S24] `compile-ladder/rung-codegen-fields-verification/REPORT.md`, "What changed and why"; [S25] `SKEPTIC.md`, "The first launch"; [S21] `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "R-1426, then R-1300 (fork D1)"; [S26] `SKEPTIC.md`, "2. The fix: R-1300's arrow form at no and several parameters (`c11a33b179`)"; [S27] `compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why".

## F-294, changed

- Size: at the base 2784 characters; at the landing 2985 characters; now 2985 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-294 **The specification's export rule asks a component to declare each field and method of an api's trait or object, and to give a body to each method that the api does not declare `abstract`.** An abstract method is declared at its header, with a body or without one. A method that is not abstract needs a body also in a trait whose `comprises` clause lists only types that define it: the box `revival-export-bodiless` takes out item 2 of the Working Draft's hidden draft note on the export rule, which allowed a method without a body there, and keeps the note's items 3 and 4. The Working Draft asked no declaration of an abstract method (`Specification-1.0-frozen/basic/components/source-code.tex`, "Export Statements"). The revision follows P-158, an abstract api member declared in the component (`Specification/basic/components/source-code.tex`, "Export Statements"; Appendix I, "An abstract method of an exported trait"). `apis.tex`, "Component and API Identity", asks no body of an abstract member, and stays. The compiled export check refuses a method without a body for an api's method that is not abstract, 'due to different method', the team's rule of 2012 (`9f26d81d64`, `aadfc4befe`); walk compares no component with its api (R-841). The compiled check departs from the rule in three ways, and the Appendix I entry's Effect names the first two. It takes an object's value parameter written `var` in the component, which the team's library writes (`Library/OneShotFlag.fss:15`) and the team's parser refuses in an api (R-838), so the text is to state that exception to the rule's "same header" (R-844). For a method that is not abstract it asks the same header, return type included, where the rule takes a narrower return type (R-1348). It refuses a component's trait member without a body that the api does not declare and that is not private, where the export section allows members that the api does not export (R-1417, its repair a sentence of the text). The note beside the rule lets a declaration at a wider parameter type satisfy the api's, where the api declares one of that name whose parameter type covers it; the text states this for top-level functions only, though the note says that it applies to methods too. The compiled check matches a method's header exactly, and whether the text states the note's rule for methods is the curator's to decide (fork A1 of `coordinator/CLIMB-BATCH-39.md`; R-1348 and R-834 hold the same question for the return type). Read in the source; the method's refusal also seen in a probe's run (`compile-ladder/plan-39/probes/owed-three/REPORT.md`, section 3); `compiler_tests/XXXApiFunctionalMethodOfComprisedObject` is a program rightly refused. Detail: `compile-ladder/rung-spec-triage-export/REPORT.md`, sections 1 to 3.

Now:

- F-294 **The specification's export rule asks a component to declare each field and method of an api's trait or object, and to give a body to each method that the api does not declare `abstract`.** An abstract method is declared at its header, with a body or without one. A method that is not abstract needs a body also in a trait whose `comprises` clause lists only types that define it: the box `revival-export-bodiless` takes out item 2 of the Working Draft's hidden draft note on the export rule, which allowed a method without a body there, and keeps the note's items 3 and 4. The Working Draft asked no declaration of an abstract method (`Specification-1.0-frozen/basic/components/source-code.tex`, "Export Statements"). The revision follows P-158, an abstract api member declared in the component (`Specification/basic/components/source-code.tex`, "Export Statements"; Appendix I, "An abstract method of an exported trait"). `apis.tex`, "Component and API Identity", asks no body of an abstract member, and stays. The compiled export check refuses a method without a body for an api's method that is not abstract, 'due to different method', the team's rule of 2012 (`9f26d81d64`, `aadfc4befe`); walk compares no component with its api (R-841). The compiled check departs from the rule in two ways, which the Appendix I entry's Effect names. It takes an object's value parameter written `var` in the component, which the team's library writes (`Library/OneShotFlag.fss:15`) and the team's parser refuses in an api (R-838), so the text is to state that exception to the rule's "same header" (R-844). For a method that is not abstract it asks the same header, return type included, where the rule takes a narrower return type (R-1348). It also refuses a component's trait member without a body that the api does not declare and that is not private, as the export section states beside its sentence on members that the api does not export (`Specification/basic/components/source-code.tex`, box `revival-export-unexported-abstract`). The note beside the rule lets a declaration at a wider parameter type satisfy the api's, where the api declares one of that name whose parameter type covers it; the text states this for top-level functions only, though the note says that it applies to methods too. The compiled check matches a method's header exactly, and whether the text states the note's rule for methods is the curator's to decide (fork A1 of `coordinator/CLIMB-BATCH-39.md`; R-1348 and R-834 hold the same question for the return type). Read in the source; the method's refusal also seen in a probe's run (`compile-ladder/plan-39/probes/owed-three/REPORT.md`, section 3); `compiler_tests/XXXApiFunctionalMethodOfComprisedObject` is a program rightly refused. Detail: `compile-ladder/rung-spec-triage-export/REPORT.md`, sections 1 to 3; the 2012 rule's sentence, `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "5. What the specification settles, and its sentences".

History blocks of the range:

- Written by the gather: 2026-12-11 04:58Z · rewritten · from `explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "5. What the specification settles, and its sentences" · by climb batch 40b gather: climb batch 40b rung D's record: the export section states the 2012 rule (R-1417 fixed) (cites [S28])

Report sections that the entry cites: [S29] `Specification-1.0-frozen/basic/components/source-code.tex`, "Export Statements"; [S30] `Specification/basic/components/source-code.tex`, "Export Statements"; [S31] `apis.tex`, "Component and API Identity"; [S28] `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "5. What the specification settles, and its sentences".

## F-318, changed

- Size: at the base 2495 characters; at the landing 2904 characters; now 2904 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-318 **Under walk, the load check reads an own generic beside a functional method of a generic trait on their declared domains, as two own generics.** It builds P-157 and P-152. Where the parameter-by-parameter check refuses an own generic function beside a functional method of a generic trait that declares no static parameters of its own, walk reads the pair as two own generics (`genericPairValid`), the trait's static parameters standing for the method's own. In `domainsExcludeTogether`'s meet, the self parameter of a trait self-typed directly (its parameter `X` bounded by the trait at `X`, no `comprises` clause or one that lists only `...`) is read as `C[\X\] & X`: it excludes a type where the trait's instance or `X` does (`interpreter/evaluator/values/OverloadedFunction.java`, `validOnDeclaredDomains`, `traitMethodPairValid`, `selfTypeParameter`). So a program's generic operators between an array of a number type and a number, beside a self-typed additive group's own, load and run as on the compiled path. A trait self-typed through another self-typed trait, and a method with static parameters of its own, are not read so and keep the refusal (R-999, R-1221). Walk applies no extender rule of P-146, so an object that extends a self-typed trait at a type it is not a subtype of loads and runs one of two fitting declarations (R-893). Where the pair is valid and the top-level generic function's declared domain lies strictly inside the method's, walk refuses it at load, 'the top-level function is more specific than the functional method', as the checker does, since a top-level function more specific than a functional method is a static error (`Specification/basic/overloading.tex:80-84`; `basic/components/source-code.tex:264-265`; `OverloadedFunction.traitMethodPairValid`). A plain top-level function beside a functional method, and a generic one beside a method of a trait without static parameters, still load where they are more specific than the method (R-1385). Gated by `tests/ExclusionVectorScalarWalk`, `ExclusionArrayScalarLibraryShapeWalk`, and `GenericBesideTraitMethodInsideWalk` (load and dispatch), and the refusals `ExclusionVectorScalarOverlapWalk`, `GenericInsideTraitMethodReturnRuleWalk` and `GenericInsideTraitMethodRefusedWalk`. Detail: `compile-ladder/rung-walk-vector-scalar/REPORT.md` sections 1, 2 and 4; the refusal of a more specific top-level function, `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row".

Now:

- F-318 **Under walk, the load check reads an own generic beside a functional method of a generic trait on their declared domains, as two own generics.** It builds P-157 and P-152. Where the parameter-by-parameter check refuses an own generic function beside a functional method of a generic trait that declares no static parameters of its own, walk reads the pair as two own generics (`genericPairValid`), the trait's static parameters standing for the method's own. In `domainsExcludeTogether`'s meet, the self parameter of a trait self-typed directly (its parameter `X` bounded by the trait at `X`, no `comprises` clause or one that lists only `...`) is read as `C[\X\] & X`: it excludes a type where the trait's instance or `X` does (`interpreter/evaluator/values/OverloadedFunction.java`, `validOnDeclaredDomains`, `traitMethodPairValid`, `selfTypeParameter`). So a program's generic operators between an array of a number type and a number, beside a self-typed additive group's own, load and run as on the compiled path. A trait self-typed through another self-typed trait, and a method with static parameters of its own, are not read so and keep the refusal (R-999, R-1221). Walk applies no extender rule of P-146, so an object that extends a self-typed trait at a type it is not a subtype of loads and runs one of two fitting declarations (R-893). Where the pair is valid and the top-level generic function's declared domain lies strictly inside the method's, walk refuses it at load, 'the top-level function is more specific than the functional method', as the checker does, since a top-level function more specific than a functional method is a static error (`Specification/basic/overloading.tex:80-84`; `basic/components/source-code.tex:264-265`; `OverloadedFunction.traitMethodPairValid`). A top-level function, plain or generic, more specific than a functional method of a trait with or without static parameters is refused at load within one component, once no other rule refuses the pair, 'the top-level function is more specific than the functional method' (`OverloadedFunction.refuseTopLevelInsideMethod`; `tests/PlainInsideTraitMethodRefusedWalk.fss`, `tests/GenericInsidePlainTraitMethodRefusedWalk.fss`); beside a library trait's method it loads (R-1425). Gated by `tests/ExclusionVectorScalarWalk`, `ExclusionArrayScalarLibraryShapeWalk`, and `GenericBesideTraitMethodInsideWalk` (load and dispatch), and the refusals `ExclusionVectorScalarOverlapWalk`, `GenericInsideTraitMethodReturnRuleWalk` and `GenericInsideTraitMethodRefusedWalk`. Detail: `compile-ladder/rung-walk-vector-scalar/REPORT.md` sections 1, 2 and 4; the refusal within one component, `compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row"; the refusal of a more specific top-level function, `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row".

History blocks of the range:

- Written by the gather: 2026-12-11 05:04Z · rewritten · from `explorations/compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row" · by climb batch 40b gather: climb batch 40b rung W1's record: R-1385 fixed within one component (cites [S16])

Report sections that the entry cites: [S16] `compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row"; [S32] `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row".

## F-325, changed

- Size: at the base 3202 characters; at the landing 3302 characters; now 3302 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-325 **The code generator compiles a type assumption, `e asif T`, at a method call's receiver, at a call's dispatched arguments, and as a value.** At a receiver, `(e asif T).m(args)` calls the body that `T` gives `m` as a static method of its trait's `DefaultTraitMethods` class, `self` first. A call at an assumption of a trait runs the trait's body, also where an object below overrides it (`CodeGen.hasBodyInItsTrait`), except the method of a generic trait whose parameter has the trait's type parameter, where the code generator stops (R-1088). Where every dispatched argument of a call is an assumption, the call runs the declaration that the checker resolves, without dispatch; where that declaration is abstract, both paths refuse the call (`compiler_tests/XXXAsIfAbstractDeclarationRefused.test`, `tests/AsIfAbstractDeclarationRefusedWalk`), since the text makes the assumed type the call's static and dynamic type (`Specification/basic/expressions/type-annotation.tex`, "Type Assumption"). Where only some are, a call of an overloaded function or operator declared in the call's own component reaches the declarations at or below the resolved one whose parameter at each assumed argument accepts the assumed type and that the other arguments' static types do not exclude. It dispatches among them on the other arguments' run-time types, as walk does: one declaration reached gets a direct call; else the call takes the resolved declaration's dispatch method where that holds the same declarations, or a dispatch method of their own, in a class `<component>$asif@<span>`. Elsewhere the assumption is the value at `T`. The code generator refuses the other partial calls, 'Can't compile ...', among them: of a functional or dotted method, of an overloaded method whose receiver is assumed too, or with a functional method in their own dispatch (R-818); where a declaration at or below the resolved one is generic (R-1216); at a generic method's assumed receiver (R-1217); and at an overloaded generic function (R-1251). At a receiver assumed at a trait whose method is abstract, walk refuses a dotted call with an argument that is no assumption and a getter (`tests/AsIfAbstractDottedRefusedWalk`, `AsIfAbstractGetterRefusedWalk`), where compiled both run the object's body (R-1411). Under walk an assumption stays on a bound value (R-919), and a generic method on an assumed receiver stops (R-922); a binding takes a tuple under an assumption apart into its plain elements (`tests/AsIfTupleWalk.fss`), and an overloaded method on an assumed receiver runs (`tests/AsIfOverloadedMethodWalk`). Source: `compiler/codegen/CodeGen.java`, `forAsIfExpr`, `assumedReceiverCall`, `assumedArgumentsCall`, `partiallyAssumedCall`; `compiler/OverloadSet.java`, `membersUnderAssumptions`, `generateDispatchAmong`. Tests: `compiler_tests/AsIfCallsCompiled`, `AsIfPartialCallCompiled`, `AsIfPartialDispatchCompiled`, `AsIfApiTraitCompiled.test`, `AsIfApiTraitOverrideCompiled.test`, `tests/AsIfCallsWalk`. Detail: `compile-ladder/rung-partial-assumption/REPORT.md`, "What changed and why"; `compile-ladder/rung-codegen-asif/REPORT.md`; `compile-ladder/rung-api-method-index/REPORT.md`, "What changed and why".

Now:

- F-325 **The code generator compiles a type assumption, `e asif T`, at a method call's receiver, at a call's dispatched arguments, and as a value.** At a receiver, `(e asif T).m(args)` calls the body that `T` gives `m` as a static method of its trait's `DefaultTraitMethods` class, `self` first. A call at an assumption of a trait runs the trait's body, also where an object below overrides it (`CodeGen.hasBodyInItsTrait`), except the method of a generic trait whose parameter has the trait's type parameter, where the code generator stops (R-1088). Where every dispatched argument of a call is an assumption, the call runs the declaration that the checker resolves, without dispatch; where that declaration is abstract, both paths refuse the call (`compiler_tests/XXXAsIfAbstractDeclarationRefused.test`, `tests/AsIfAbstractDeclarationRefusedWalk`), since the text makes the assumed type the call's static and dynamic type (`Specification/basic/expressions/type-annotation.tex`, "Type Assumption"). Where only some are, a call of an overloaded function or operator declared in the call's own component reaches the declarations at or below the resolved one whose parameter at each assumed argument accepts the assumed type and that the other arguments' static types do not exclude. It dispatches among them on the other arguments' run-time types, as walk does: one declaration reached gets a direct call; else the call takes the resolved declaration's dispatch method where that holds the same declarations, or a dispatch method of their own, in a class `<component>$asif@<span>`. Elsewhere the assumption is the value at `T`. The code generator refuses the other partial calls, 'Can't compile ...', among them: of a functional or dotted method, of an overloaded method whose receiver is assumed too, or with a functional method in their own dispatch (R-818); where a declaration at or below the resolved one is generic (R-1216); at a generic method's assumed receiver (R-1217); and at an overloaded generic function (R-1251). At a receiver assumed at a trait whose method is abstract, walk refuses a dotted call with an argument that is no assumption and a getter (`tests/AsIfAbstractDottedRefusedWalk`, `AsIfAbstractGetterRefusedWalk`), and the compiled checker refuses both too, whatever the dotted call's arguments (`compiler_tests/XXXAsIfAbstractDeclarationRefused.test`, four errors). Under walk an assumption stays on a bound value (R-919), and a generic method on an assumed receiver stops (R-922); a binding takes a tuple under an assumption apart into its plain elements (`tests/AsIfTupleWalk.fss`), and an overloaded method on an assumed receiver runs (`tests/AsIfOverloadedMethodWalk`). Source: `compiler/codegen/CodeGen.java`, `forAsIfExpr`, `assumedReceiverCall`, `assumedArgumentsCall`, `partiallyAssumedCall`; `compiler/OverloadSet.java`, `membersUnderAssumptions`, `generateDispatchAmong`. Tests: `compiler_tests/AsIfCallsCompiled`, `AsIfPartialCallCompiled`, `AsIfPartialDispatchCompiled`, `AsIfApiTraitCompiled.test`, `AsIfApiTraitOverrideCompiled.test`, `tests/AsIfCallsWalk`. Detail: `compile-ladder/rung-partial-assumption/REPORT.md`, "What changed and why"; `compile-ladder/rung-codegen-asif/REPORT.md`; `compile-ladder/rung-api-method-index/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-11 05:02Z · rewritten · from `explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "What changed and why" · by climb batch 40b gather: climb batch 40b rung N's record: R-1411 fixed (cites [S12])

Report sections that the entry cites: [S33] `Specification/basic/expressions/type-annotation.tex`, "Type Assumption"; [S34] `compile-ladder/rung-partial-assumption/REPORT.md`, "What changed and why"; [S35] `compile-ladder/rung-api-method-index/REPORT.md`, "What changed and why".

## F-333, changed

- Size: at the base 1707 characters; at the landing 1707 characters; now 2522 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-333 **The one library's arrays hold their elements in a Java-backed store in a field, which walk answers with its own `AtomicArray`.** `NativeArray` is a plain component: `PrimitiveArray` and `PrimImmutableArray` hold a `JavaArrayStore` of `FortressLibrary` in the field `mem` and read through `cast[\T\]`, and `PrimImmutableRR64Array` holds a `JavaRR64ArrayStore`. `PrimImmutableRR64Array` is in the api, and no factory chooses it (P-84, arrays stored unboxed; P-85, the array design's open questions). The stores' 7 bindings name `nativeHelpers/arrayOps` over the compiled `FortressArrayStore`, an `Object[]`, and `FortressRR64ArrayStore`, a `double[]`; NamingCzar's walk-world table reads the two classes as the two traits. Walk's loader answers each `arrayOps` name with `ArrayOps$<name>` over `FortressBuiltin`'s private `JavaArrayStoreObject`, an `AtomicArray`, and `JavaRR64ArrayStoreObject`, a `double[]`, and refuses a name with no operation at load. A second initialisation of an element is ignored in both arrays, by walk's store and by `FortressArrayStore` (R-466); the two RR64 stores write it and answer `true`, as `PrimImmutableRR64Array`'s glue did. Walk's former glue classes of the three arrays, `interpreter/glue/prim/PrimitiveArray.java`, `PrimImmutableArray.java` and `PrimImmutableRR64Array.java`, stay in the tree, and no file names them, a worker's choice (`rung-array-store/REPORT.md`, "Decisions", item 9); the reader's and the writer's glue classes stay too. Tests: `tests/ArrayStoreWalk`, `ArrayStoreRR64Walk`, `ArrayInitOnceWalk`, `ArrayOpsMisspeltWalk`, `compiler/runtimeValues/ArrayStoreJUTest`. Detail: `compile-ladder/rung-array-store/REPORT.md`, "What changed and why".

Now:

- F-333 **The one library's arrays hold their elements in a Java-backed store in a field, which walk answers with its own `AtomicArray`.** `NativeArray` is a plain component: `PrimitiveArray` and `PrimImmutableArray` hold a `JavaArrayStore` of `FortressLibrary` in the field `mem` and read through `cast[\T\]`, and `PrimImmutableRR64Array` holds a `JavaRR64ArrayStore`. `PrimImmutableRR64Array` is in the api, and no factory chooses it (P-84, arrays stored unboxed; P-85, the array design's open questions). The stores' 7 bindings name `nativeHelpers/arrayOps` over the compiled `FortressArrayStore`, an `Object[]`, and `FortressRR64ArrayStore`, a `double[]`; NamingCzar's walk-world table reads the two classes as the two traits. Every array that the one library's factories make, a `Vector`, `Matrix`, `Array1`, `Array2` or `Array3` at any element type, holds its elements in one `PrimitiveArray`: the `mem` field of `__DefaultVector`, `__DefaultMatrix`, `__DefaultArray2` or `__DefaultArray3`, or `array1`'s last arm bare (`Library/FortressLibrary.fss:2819`, `:3043`, `:3217`, `:3479`, `:2866`). So `PrimitiveArray`'s field chooses the store of every array, below the factories, with no change to the code generator or the class loader: a probe's scratch patch gave every `RR64` array of C4 and C5 a `double[]` store there, with the quick checks' values unchanged (`perf-probes/unboxed-store/REPORT.md`, sections 2 and 3, and the step's times with it, section 4). Walk's loader answers each `arrayOps` name with `ArrayOps$<name>` over `FortressBuiltin`'s private `JavaArrayStoreObject`, an `AtomicArray`, and `JavaRR64ArrayStoreObject`, a `double[]`, and refuses a name with no operation at load. A second initialisation of an element is ignored in both arrays, by walk's store and by `FortressArrayStore` (R-466); the two RR64 stores write it and answer `true`, as `PrimImmutableRR64Array`'s glue did. Walk's former glue classes of the three arrays, `interpreter/glue/prim/PrimitiveArray.java`, `PrimImmutableArray.java` and `PrimImmutableRR64Array.java`, stay in the tree, and no file names them, a worker's choice (`rung-array-store/REPORT.md`, "Decisions", item 9); the reader's and the writer's glue classes stay too. Tests: `tests/ArrayStoreWalk`, `ArrayStoreRR64Walk`, `ArrayInitOnceWalk`, `ArrayOpsMisspeltWalk`, `compiler/runtimeValues/ArrayStoreJUTest`. Detail: `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; where the elements live, `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · rewritten · from `explorations/perf-probes/unboxed-store/REPORT.md`, "For FACTS" · from `explorations/perf-probes/unboxed-store/REPORT.md`, "2. The ways" · commit `765b82061` · by record correction of 2026-12-11: where every array's elements live, read in the code; the scratch store's timings left to the report, since no such store is landed (cites [S36], [S37])

Report sections that the entry cites: [S38] `rung-array-store/REPORT.md`, "Decisions"; [S39] `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; [S37] `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

## F-339, changed

- Size: at the base 2420 characters; at the landing 3485 characters; now 3485 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-339 **Both paths fold an expression of numerals alone exactly into a numeral before the checker.** The fold phase is in walk's phase order too (`ProjectFortress/src/com/sun/fortress/compiler/phases/PhaseOrder.java`, INTEGERLITERALFOLDING after PRETYPECHECKDESUGAR), and in the orders of `fortress typecheck`, of a test's `typecheck` key and of `fortress desugar`, so every order that runs the checker folds before it (`PhaseOrder.typecheckPhaseOrder`, `desugarPhaseOrder`; `one_library_tests/TypecheckFoldsNumerals`). It folds `+`, `-`, `DOT`, `TIMES`, a juxtaposition of numerals, `/` by a nonzero numeral, `^` by an integer numeral, prefix `-`, `|x|`, `MIN`, `MAX` and the comparisons exactly, and `DIV`, `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE` and `MINMAX` over integers; it leaves the wrapping, saturating and bitwise operators, the shifts, a division by zero and a possible `-0.0`. A power folds only where its exponent is at most 4096 in magnitude and the exponent times the base's bits is at most 65536, `CHOOSE` only where `min(k, n - k)` is at most 4096 and `n` has at most 64 bits, and `p.0 / d` only where both are exact doubles (`IntegerLiteralFoldingVisitor`; `rung-literal-fold/REPORT.md`, "Decisions" 4); an integer base at a negative exponent is left (F-262). A result is an integer numeral, a decimal or prefix minus on one, `n / d`, `p.0 / d` or a boolean, so under walk `2147483647 + 1` is 2147483648 and `0.1 + 0.2` is `0.3`; a test that means fixed-width arithmetic writes typed operands. Against the one library, where `/` on two integers gives a `QQ`, the compiled checker converts a folded quotient `n / d` at a declared `RR64` or `RR32` by the type's own `/` on the two numerals converted exactly, so the quotient rounds once (`STypeChecker.foldedQuotientAt`; `one_library_tests/OneLibraryFoldedQuotientAtRR64`); a folded quotient at a parameter, or one whose operand is wider than the type's precision, 53 or 24 bits, stays a `QQ` and is refused there (R-1374). Tests: `ProjectFortress/tests/NumeralFoldWalk.fss`, `ProjectFortress/compiler_tests/LiteralFoldCompiled.test`, `NumeralFoldJUTest`. Detail: `compile-ladder/rung-literal-fold/REPORT.md`, "What changed and why"; the orders, `compile-ladder/rung-shared-numerals-library/REPORT.md`, "1. R-1330: the fold in `typecheck` and `desugar`"; the folded quotient, `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why".

Now:

- F-339 **Both paths fold an expression of numerals alone exactly into a numeral before the checker.** The fold phase is in walk's phase order too (`ProjectFortress/src/com/sun/fortress/compiler/phases/PhaseOrder.java`, INTEGERLITERALFOLDING after PRETYPECHECKDESUGAR), and in the orders of `fortress typecheck`, of a test's `typecheck` key and of `fortress desugar`, so every order that runs the checker folds before it (`PhaseOrder.typecheckPhaseOrder`, `desugarPhaseOrder`; `one_library_tests/TypecheckFoldsNumerals`). It folds `+`, `-`, `DOT`, `TIMES`, a juxtaposition of numerals, `/` by a nonzero numeral, `^` by an integer numeral, prefix `-`, `|x|`, `MIN`, `MAX` and the comparisons exactly, and `DIV`, `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE` and `MINMAX` over integers; it leaves the wrapping, saturating and bitwise operators, the shifts, a division by zero and a possible `-0.0`. A power folds only where its exponent is at most 4096 in magnitude and the exponent times the base's bits is at most 65536, `CHOOSE` only where `min(k, n - k)` is at most 4096 and `n` has at most 64 bits, and `p.0 / d` only where both are exact doubles (`IntegerLiteralFoldingVisitor`; `rung-literal-fold/REPORT.md`, "Decisions" 4); an integer base at a negative exponent is left (F-262). A result is an integer numeral, a decimal or prefix minus on one, `n / d`, `p.0 / d` or a boolean, so under walk `2147483647 + 1` is 2147483648 and `0.1 + 0.2` is `0.3`; a test that means fixed-width arithmetic writes typed operands. Against the one library, where `/` on two integers gives a `QQ`, the compiled checker converts a folded quotient `n / d` at a declared `RR64` or `RR32` by the type's own `/` on the two numerals converted exactly, so the quotient rounds once (`STypeChecker.foldedQuotientAt`; `one_library_tests/OneLibraryFoldedQuotientAtRR64`); a folded quotient at a parameter is placed at its type as at a typed binding, and one whose operand is wider than the type's precision, 53 or 24 bits, is rounded once at compile time (`STypeChecker.placedAt`; `one_library_tests/OneLibraryFoldedQuotientBeyondBinding`), the placed argument ranking as a coercion, so `ovq(7/2)` runs `ovq(x: QQ)` beside `ovq(x: RR64)`. A constant that the fold makes negative with a radix point, written as prefix minus on its folded numeral, `-(0.5)` for `0.25 - 0.75`, is converted as the numeral `-0.5` at a binding, an assignment, an argument and a return type of a library number type (`STypeChecker.foldedNegativeAt`; `one_library_tests/FoldedNegativeConstantAtRR32`), but not in a tuple assignment (R-1375), and walk refuses it at `RR32` (R-1443); at a program's own type it reaches the type only through a coercion from `RR64` (`compiler_tests/XXXNumeralFoldedNegativeOwnTypeRefused`, `tests/NumeralFoldedNegativeOwnTypeRefusedWalk.fss`). Tests: `ProjectFortress/tests/NumeralFoldWalk.fss`, `ProjectFortress/compiler_tests/LiteralFoldCompiled.test`, `NumeralFoldJUTest`. Detail: `compile-ladder/rung-literal-fold/REPORT.md`, "What changed and why"; the orders, `compile-ladder/rung-shared-numerals-library/REPORT.md`, "1. R-1330: the fold in `typecheck` and `desugar`"; the folded quotient, `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why"; at a parameter and the negative constant, `compile-ladder/rung-checker-numerals-meeting/SKEPTIC.md`, "2. A placed argument ranked as no coercion (settled fix `5cd32c7fc5`)", and its `JUDGE.md`, "The contested fix: `75bc7026d3`, upheld".

History blocks of the range:

- Written by the gather: 2026-12-11 05:02Z · rewritten · from `explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "What changed and why" · by climb batch 40b gather: climb batch 40b rung N's record, its skeptic's 5cd32c7fc5 and 75bc7026d3 as upheld: R-1374 fixed, R-1375 narrowed to its tuple assignment, R-1443 (cites [S12])

Report sections that the entry cites: [S40] `rung-literal-fold/REPORT.md`, "Decisions"; [S41] `compile-ladder/rung-literal-fold/REPORT.md`, "What changed and why"; [S42] `compile-ladder/rung-shared-numerals-library/REPORT.md`, "1. R-1330: the fold in `typecheck` and `desugar`"; [S13] `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why"; [S43] `compile-ladder/rung-checker-numerals-meeting/SKEPTIC.md`, "2. A placed argument ranked as no coercion (settled fix `5cd32c7fc5`)"; [S44] `JUDGE.md`, "The contested fix: `75bc7026d3`, upheld".

## F-341, changed

- Size: at the base 4392 characters; at the landing 5069 characters; now 5069 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-341 **Walk's numeral is its default, carrying the numeral's four numbers, and converts from them where its place fixes a type.** An integer numeral is a `ZZ32`, `ZZ64` or `ZZ` by its value, a radix-point numeral the `RR64` nearest its value, one value per site (`interpreter/evaluator/values/Numerals.java`). At a typed binding, an assignment, a field, a parameter, a function's declared return type and a coercion it converts through the place type's coercion from `NaturalNumeral` or `RadixPointNumeral`, run with the four numbers bound as numbers that convert where they stand, a `ZZ` where nothing fixes a type (F-407), one result per site and type; a folded constant at a library number type converts from its exact value, outside the coercion, a folded quotient of integer numerals only at a typed binding, an assignment and a declared return type (`tests/FoldedQuotientAtRR64Walk.fss`); a numeral out of the type's range, one that rounds to an infinity at `RR32` or `RR64`, one at a type with no coercion from it, or one outside its coercion's `where` clause is refused there when it runs; a numeral that is stored, as by `y = 0.1`, keeps its default value alone, so a later typed place sees a plain `RR64`. Where walk takes a radix-point numeral's default, at an untyped binding, or at a parameter or a varargs element whose type fixes none, it refuses one that rounds to an infinity at `RR64` (`Numerals.atDefault`; `tests/RadixNumeralInfinityRefusedWalk`). A join whose results are numerals alone, as the branches of an `if`, a `case`, a `typecase`, a `label` or a `try`, gives the taken numeral at the narrowest default of them all, read from the tree (`Evaluator.numeralJoin`, `Numerals.atJoin`; `tests/NumeralJoinNarrowestWalk.fss`). Dispatch fits it at its default, unless its own coercion reaches a declaration strictly below, which then runs (F-366); where no declaration fits, it goes by the coercions from the numeral's own type only, and a tie among those reads the numeral at its default; a type parameter that several numerals fix takes the narrowest default holding them all, and one that a numeral argument fixes takes its default (F-344). So `q: QQ = 0.1` is 1/10 and `y: RR64 = 0.5` is `SEQV` a computed 0.5, and `h = 0.5` is `true` for `h: QQ = 1/2`, by `QQ`'s `=`, which the numeral reaches by its own coercion, not the library's `=` over `Any` (F-366; `tests/NumeralEqualsNumberWalk`). At load walk refuses a numeral type written as a type that a trait or an object extends, as a type that a trait's `comprises` clause lists, as a static argument, or in a return type, a variable's, a field's or an object's value parameter's type, or as a static parameter's bound or a `typecase` arm's type (`tests/NumeralTypeBoundWalk.fss`, `NumeralTypeTypecaseWalk.fss`). Limits: a function expression's declared return type converts no numeral, so `fn (u: ZZ32): RR64 => 8` answers the `ZZ32` 8 (R-1384); a constant that the numeral fold makes and that rounds to an infinity at `RR64` is that infinity, with no error, as `(1.5 TIMES 10^400) + d` for `d: RR64` (R-1376); a folded quotient at a parameter is not converted (`tests/XXXFoldedQuotientAtParameterWalk.fss`); where a join's result is typed, the taken numeral keeps its own default (R-1317), and so does an integer numeral joined with a folded quotient (`tests/XXXNumeralJoinQuotientWalk.fss`). It builds P-173 under walk. Tests: `tests/NumeralTypesWalk.fss`, `NumeralOwnTypeWalk.fss`, `NumeralNoCoercionRefusedWalk.fss`, `NumeralAtReturnWalk.fss`, `NumeralWhereRefusedWalk.fss`, `NumeralFoldedConstantLibraryWalk.fss`, `NumeralRoundsToInfinityWalk.fss`, `NumeralPointRoundsToInfinityWalk.fss`, `NumeralPointRoundsToInfinityAtParameterWalk.fss`, `NumeralFoldedRoundsToInfinityWalk.fss`, and the load check's `NumeralType*Walk.fss`. Detail: `compile-ladder/rung-numeral-types/REPORT.md`, "What changed and why"; the default's refusal, the folded quotient and the join, `compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-numeral-leftovers/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md`, "R-981: a numeral type in a comprises clause (fork L3)"; `compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md`, "1. What changed and why".

Now:

- F-341 **Walk's numeral is its default, carrying the numeral's four numbers, and converts from them where its place fixes a type.** An integer numeral is a `ZZ32`, `ZZ64` or `ZZ` by its value, a radix-point numeral the `RR64` nearest its value, one value per site (`interpreter/evaluator/values/Numerals.java`). At a typed binding, an assignment, a field, a parameter, a function's declared return type and a coercion it converts through the place type's coercion from `NaturalNumeral` or `RadixPointNumeral`, run with the four numbers bound as numbers that convert where they stand, a `ZZ` where nothing fixes a type (F-407), one result per site and type; a folded constant at a library number type converts from its exact value, outside the coercion, a folded quotient of integer numerals, which walk carries as a numeral whose default is `QQ`, at each of these places, a parameter and an array's `init` parameter among them (`Numerals.quotient`; `tests/FoldedQuotientAtRR64Walk.fss`, `FoldedQuotientAtParameterWalk.fss`); a numeral out of the type's range, one that rounds to an infinity at `RR32` or `RR64`, one at a type with no coercion from it, or one outside its coercion's `where` clause is refused there when it runs; a numeral that is stored, as by `y = 0.1`, keeps its default value alone, so a later typed place sees a plain `RR64`. Where walk takes a radix-point numeral's default, at an untyped binding, at a parameter or a varargs element whose type fixes none, at a functional method's `self` or at a dotted call's receiver, it refuses one, written or folded, that rounds to an infinity at `RR64` (`Numerals.atDefault`; `tests/RadixNumeralInfinityRefusedWalk`, `NumeralFoldedInfinityAtOperandWalk`, `NumeralFoldedInfinityAtReceiverWalk`), for a numeral bound alone, not one inside a tuple (R-1453). A join whose results are numerals alone, as the branches of an `if`, a `case`, a `typecase`, a `label` or a `try`, gives the taken numeral at the narrowest default of them all, read from the tree, a folded quotient among them at `QQ`, between `ZZ` and `RR64` (`Evaluator.numeralJoin`, `Numerals.atJoin`; `tests/NumeralJoinNarrowestWalk.fss`, `NumeralJoinQuotientWalk.fss`). Dispatch fits it at its default, unless its own coercion reaches a declaration strictly below, which then runs (F-366); where no declaration fits, it goes by the coercions from the numeral's own type only, and a tie among those reads the numeral at its default; a type parameter that several numerals fix takes the narrowest default holding them all, and one that a numeral argument fixes takes its default (F-344). So `q: QQ = 0.1` is 1/10 and `y: RR64 = 0.5` is `SEQV` a computed 0.5, and `h = 0.5` is `true` for `h: QQ = 1/2`, by `QQ`'s `=`, which the numeral reaches by its own coercion, not the library's `=` over `Any` (F-366; `tests/NumeralEqualsNumberWalk`). At load walk refuses a numeral type written as a type that a trait or an object extends, as a type that a trait's `comprises` clause lists, as a static argument, or in a return type, a variable's, a field's or an object's value parameter's type, or as a static parameter's bound or a `typecase` arm's type (`tests/NumeralTypeBoundWalk.fss`, `NumeralTypeTypecaseWalk.fss`). A function expression's body converts at its declared return type, so `fn (u: ZZ32): RR64 => 8` answers the `RR64` 8.0 (`FunctionClosure.applyInnerPossiblyGeneric`; `tests/NumeralAtFnExprReturnWalk.fss`). Limits: where a join's result is typed, the taken numeral keeps its own default (R-1317); a radix-point numeral that rounds to an infinity at `RR64` binds that infinity with no error at a local binding of type `Any` or `Number` and in a tuple bound without a type (R-1453); a folded quotient whose denominator is beyond `ZZ32`'s range is not converted at a float type (R-1451). It builds P-173 under walk. Tests: `tests/NumeralTypesWalk.fss`, `NumeralOwnTypeWalk.fss`, `NumeralNoCoercionRefusedWalk.fss`, `NumeralAtReturnWalk.fss`, `NumeralWhereRefusedWalk.fss`, `NumeralFoldedConstantLibraryWalk.fss`, `NumeralRoundsToInfinityWalk.fss`, `NumeralPointRoundsToInfinityWalk.fss`, `NumeralPointRoundsToInfinityAtParameterWalk.fss`, `NumeralFoldedRoundsToInfinityWalk.fss`, and the load check's `NumeralType*Walk.fss`. Detail: `compile-ladder/rung-numeral-types/REPORT.md`, "What changed and why"; the default's refusal, the folded quotient and the join, `compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-numeral-leftovers/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md`, "R-981: a numeral type in a comprises clause (fork L3)"; `compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md`, "1. What changed and why"; the folded quotient at a parameter, the default at `self` and a receiver, and a function expression's return type, `compile-ladder/rung-walk-numerals-literals/REPORT.md`, "1. What changed and why", and its `SKEPTIC.md`, "12. My fixes".

History blocks of the range:

- Written by the gather: 2026-12-11 05:06Z · rewritten · from `explorations/compile-ladder/rung-walk-numerals-literals/REPORT.md`, "1. What changed and why" · by climb batch 40b gather: climb batch 40b rung W2's record, its skeptic's true forms (116800b242): R-1399, R-1376, R-1400 and R-1384 fixed; R-1451 and R-1453 (cites [S45])

Report sections that the entry cites: [S46] `compile-ladder/rung-numeral-types/REPORT.md`, "What changed and why"; [S47] `compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why"; [S48] `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; [S49] `compile-ladder/rung-numeral-leftovers/REPORT.md`, "1. What changed and why"; [S50] `compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md`, "R-981: a numeral type in a comprises clause (fork L3)"; [S51] `compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md`, "1. What changed and why"; [S45] `compile-ladder/rung-walk-numerals-literals/REPORT.md`, "1. What changed and why"; [S52] `SKEPTIC.md`, "12. My fixes".

## F-350, changed

- Size: at the base 3724 characters; at the landing 3724 characters; now 4339 characters, over 600.
- Section now: "Execution model".

At the base:

- F-350 **Each path forks parallel work by a rule of its own: the arms of a parallel `do`, the elements of a tuple, the operands of an operator, the arguments of a call and the blocks of a split range.** Walk starts a task for a tuple's elements, an operator's operands and a call's arguments only where `TupleTask.worthSpawning` judges it worth it, and makes every block of a `do … also do … end` a task, with no such check (`Evaluator.forDo`, by `TupleTask.invokeAll`). Compiled, a tuple's elements, an operator's operands and a call's arguments fork only where `ParallelismAnalyzer` marks them (for a function call and a dotted method call, the argument tuple: `CodeGen.evalArg`), and every group, a `do`'s arms among them, goes through one method, `CodeGen.genParallelExprs`, which offers each arm after the first to `BaseTask.forkIfProfitable` and joins every arm that it forked before an exception leaves the group. The exception that leaves is that of the first arm, in the arms' order, that threw; when an exception leaves, an arm not yet forked is not run, and where a `VirtualMachineError` leaves, the arms that this thread forked and that have not started are taken back and not run, and the rest are joined (`BaseTask.unforkIfNotStarted`; `compiler_tests/GroupJoinsOnJvmErrorCompiled`). The analyzer marks no call written in the prelude's files, so the prelude's reductions run in sequence (R-982); it marks a tuple, an operator's operands or an argument tuple where two or more elements are calls that it counts, and it counts a call where its function does work: runs a `while` or `for` loop, a reduction or a comprehension, or calls a function of the component that does, recursion included, wherever it is declared (`compiler/codegen/ForkByWorkJUTest`). A function whose only work is a call of another component's function does not count, since the analyzer reads only its own component's functions: read in the code (`ParallelismAnalyzer`), and no test runs such a call. A `for` loop over a range without `seq` runs by splitting the range into `do … also do … end` blocks. The one library, which walk runs, splits a parallel `ZZ32` range only where it holds more than `grainSize`, 16, elements, and splits a range with a stride down to single elements (`Library/RangeInternals.fss`). Compiled, the first block runs in place, and each other block forks only where `BaseTask.forkIfProfitable` judges it worth it; the compiler prelude's `parloop` splits down to `FORTRESS_LOOP_CHUNK` elements, 1 by default. So compiled against the one library, a reduction over more than 16 elements splits into two halves, passed as a call's two arguments, which can fork, and an exception leaves no arm running. It builds P-175: a call's arguments fork, and the range stops its split at a grain. `FORTRESS_THREADS` sizes the pool of worker threads. By reading, not run: microGPT's vectors are 16, 16, 4 and 4 wide (`explorations/run-c4/src/MicroGptFlat.fss`), so a reduction over one of these vectors forks nothing on either path (the matrix product splits further: F-356). Walk's forks are read in the code (`interpreter/evaluator/Evaluator.java`, `forDo`). Tests: `compiler_tests/AlsoArmThrowsJoinsCompiled`, `CallArgumentsForkCompiled`, `tests/ParRangeGrainWalk`. Detail: `compile-ladder/rung-forked-arguments/REPORT.md`, "What changed and why" and "Points to report reached"; the joins on a JVM error and the count by work, `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why", and the count of a `for` loop and a reduction, its `SKEPTIC.md`, "The fix and the corrections", item 1; the model's widths against the grain: `reviews/batch-30-review.md`, "2. The three forks that landed at a default".

Now:

- F-350 **Each path forks parallel work by a rule of its own: the arms of a parallel `do`, the elements of a tuple, the operands of an operator, the arguments of a call and the blocks of a split range.** Walk starts a task for a tuple's elements, an operator's operands and a call's arguments only where `TupleTask.worthSpawning` judges it worth it, and makes every block of a `do … also do … end` a task, with no such check (`Evaluator.forDo`, by `TupleTask.invokeAll`). Compiled, a tuple's elements, an operator's operands and a call's arguments fork only where `ParallelismAnalyzer` marks them (for a function call and a dotted method call, the argument tuple: `CodeGen.evalArg`), and every group, a `do`'s arms among them, goes through one method, `CodeGen.genParallelExprs`, which offers each arm after the first to `BaseTask.forkIfProfitable` and joins every arm that it forked before an exception leaves the group. The exception that leaves is that of the first arm, in the arms' order, that threw; when an exception leaves, an arm not yet forked is not run, and where a `VirtualMachineError` leaves, the arms that this thread forked and that have not started are taken back and not run, and the rest are joined (`BaseTask.unforkIfNotStarted`; `compiler_tests/GroupJoinsOnJvmErrorCompiled`). The analyzer marks no call written in the prelude's files, so the prelude's reductions run in sequence (R-982); it marks a tuple, an operator's operands or an argument tuple where two or more elements are calls that it counts, and it counts a call where its function does work: runs a `while` or `for` loop, a reduction or a comprehension, or calls a function of the component that does, recursion included, wherever it is declared (`compiler/codegen/ForkByWorkJUTest`). A function whose only work is a call of another component's function does not count, since the analyzer reads only its own component's functions: read in the code (`ParallelismAnalyzer`), and no test runs such a call. A `for` loop over a range without `seq` runs by splitting the range into `do … also do … end` blocks. The one library, which walk runs, splits a parallel `ZZ32` range only where it holds more than `grainSize`, 16, elements, and splits a range with a stride down to single elements (`Library/RangeInternals.fss`). Compiled, the first block runs in place, and each other block forks only where `BaseTask.forkIfProfitable` judges it worth it; the compiler prelude's `parloop` splits a range until a block holds at most `FORTRESS_LOOP_CHUNK` + 1 elements, a value read at run time, 1 by default, and the prelude's reductions and comprehensions split it to single elements whatever that value (`Library/CompilerLibrary.fss:357-396`, `runtimeSystem/FortressExecutable.java:53-57`; read in the code, no run shows it). So compiled against the one library, a reduction over more than 16 elements splits into two halves, passed as a call's two arguments, which can fork, and an exception leaves no arm running. It builds P-175: a call's arguments fork, and the range stops its split at a grain. `FORTRESS_THREADS` sizes the pool of worker threads. By reading, not run: microGPT's vectors are 16, 16, 4 and 4 wide (`explorations/run-c4/src/MicroGptFlat.fss`), so a reduction over one of these vectors forks nothing on either path (the matrix product splits further: F-356). In microGPT's compiled step, the matrix product's splits make a task object for each arm also at one thread, where none forks, and the step is slower at four threads than at one (F-489, the compiled step's split). Walk's forks are read in the code (`interpreter/evaluator/Evaluator.java`, `forDo`). Tests: `compiler_tests/AlsoArmThrowsJoinsCompiled`, `CallArgumentsForkCompiled`, `tests/ParRangeGrainWalk`. Detail: `compile-ladder/rung-forked-arguments/REPORT.md`, "What changed and why" and "Points to report reached"; the joins on a JVM error and the count by work, `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why", and the count of a `for` loop and a reduction, its `SKEPTIC.md`, "The fix and the corrections", item 1; the model's widths against the grain: `reviews/batch-30-review.md`, "2. The three forks that landed at a default"; the prelude's chunk, `compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "1.1 On microGPT's path, in order of need".

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · rewritten · from `explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "For FACTS" · from `explorations/perf-probes/microgpt-compiled/REPORT.md`, "7. Against the record" · commit `d0293735c` · by record correction of 2026-12-11: the speed probe at 18b1306da0 and the harvest; the prelude splits to chunk + 1 elements, and its reductions ignore the chunk; the speed probe's task objects where nothing forks (cites [S7], [S2])

Report sections that the entry cites: [S53] `compile-ladder/rung-forked-arguments/REPORT.md`, "What changed and why"; [S54] `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why"; [S55] `SKEPTIC.md`, "The fix and the corrections"; [S56] `reviews/batch-30-review.md`, "2. The three forks that landed at a default"; [S57] `compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "1.1 On microGPT's path, in order of need".

## F-354, changed

- Size: at the base 2622 characters; at the landing 3542 characters; now 3542 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-354 **A comparison of jars cannot show that a change of the compiler left the compiled code as it was.** Two compiles of one source by different builds need not give the same bytes: the order in which the code generator writes some classes' bridge methods and a generic function class's locals follows the JVM's identity hashes (R-996). A dispatch method's tests, a trait's forwarders and a component class's closure-table fields take one order (`compiler/codegen/DispatchOrderJUTest`, `ForwarderOrderJUTest`, `ClosureTableOrderJUTest`: by name, then line and column). Two closure-table declarations of one name, line and column keep the order of the sets that hold them; only an orphaned functional method, cloned from another file's trait for an `opr` parameter, could make such a pair: read in the code, and no run shows it (R-996). Two cold compiles by one build gave equal classes for `832f7d0d91`'s code, since the default identity hash is the same sequence in each run. With probe Y's patch applied to that code, two compiles of `CompilerBuiltin` by one build differed in 16 of 312 classes. At `85e5eb1568`, with the dispatch method's and the forwarders' one order and before the closure-table fields took one, two cold compiles by one build, one under `-XX:hashCode=0`, differed in 3 of `CompilerBuiltin`'s 241 classes, and two such compiles of the one library's fourteen components in 37 of 2,189 classes. By reading the code, the orders that still follow the hashes change the bytes and no method that runs. A dispatch method tests two arms that neither is more specific than the other in one order, by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name), so where the checker accepts a pair that breaks the rules of overloading, as R-918's, the method that runs no longer varies between builds (read in the code). So the tests, not the bytes, show that a change of the compiler left the prelude undisturbed, and a result that depends on the order can come and go between builds. Measured on `832f7d0d91`'s code and probe Y's patch of it, and at `85e5eb1568` (`compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "R-996: the two compiles under the two hash modes"). Detail: `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; the closure-table order and its tie, `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings".

Now:

- F-354 **A comparison of jars cannot show that a change of the compiler left the compiled code as it was.** Two cold compiles of one source by one build give the same bytes, under the default identity hashes and under `-XX:hashCode=0`: the code generator writes a dispatch method's tests, a trait's forwarders and a component class's closure-table fields in one order (`compiler/codegen/DispatchOrderJUTest`, `ForwarderOrderJUTest`, `ClosureTableOrderJUTest`: by name, then line and column), a type's narrowing bridges within a name and a generic call's finder where two declarations give its schema by place, and a dispatch method's inference of a static parameter by the parameters' order (`NarrowingBridgeOrderJUTest`, `GenericFinderOrderJUTest`, `DispatchInferenceOrderJUTest`). Two such compiles of the base `0f595ad34f` differed in 3 of `CompilerBuiltin`'s 241 classes and 33 of the one library's 2,194; on climb batch 40b rung D's final code, in none. The choice a later worker would get wrong: a loop over a set of `Functional`s, of triples holding them or of `TypeStructure`s iterates in identity-hash order; sort it before it writes bytes. Whether compiles of one source by different builds give the same bytes, no run has asked. The place order compares absolute file names (`PLACE_ORDER`, `compiler/codegen/CodeGen.java:1361-1369`), so where a program's declaration meets the library's, the bridges and finders ordered by place follow where the program sits on disk: read in the code, and no run shows it. Two closure-table declarations of one name, line and column keep the order of the sets that hold them; only an orphaned functional method, cloned from another file's trait for an `opr` parameter, could make such a pair: read in the code, and no run shows it. Two cold compiles by one build gave equal classes for `832f7d0d91`'s code, since the default identity hash is the same sequence in each run. With probe Y's patch applied to that code, two compiles of `CompilerBuiltin` by one build differed in 16 of 312 classes. At `85e5eb1568`, with the dispatch method's and the forwarders' one order and before the closure-table fields took one, two cold compiles by one build, one under `-XX:hashCode=0`, differed in 3 of `CompilerBuiltin`'s 241 classes, and two such compiles of the one library's fourteen components in 37 of 2,189 classes. A dispatch method tests two arms that neither is more specific than the other in one order, by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name), so where the checker accepts a pair that breaks the rules of overloading, as R-918's, the method that runs no longer varies between builds (read in the code). So the tests, not the bytes, show that a change of the compiler left the prelude undisturbed. Measured on `832f7d0d91`'s code and probe Y's patch of it, and at `85e5eb1568` (`compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "R-996: the two compiles under the two hash modes"). The three later orders and the measure on rung D's code, `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after". Detail: `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; the closure-table order and its tie, `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings".

History blocks of the range:

- Written by the gather: 2026-12-11 04:58Z · rewritten · from `explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after" · by climb batch 40b gather: climb batch 40b rung D's record: R-996's last orders fixed (its fact on one order on every compile folded here, F-354's subject, in place of a new entry); PLACE_ORDER's absolute names, its skeptic's D.skeptic.1 (cites [S58])

Report sections that the entry cites: [S59] `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "R-996: the two compiles under the two hash modes"; [S58] `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; [S60] `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; [S61] `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; [S62] `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings".

## F-356, changed

- Size: at the base 1412 characters; at the landing 1412 characters; now 1523 characters, over 600.
- Section now: "Execution model".

At the base:

- F-356 **In the fork/join shape that the library and the compiled runtime give parallel work, a Java model of microGPT's step with unboxed arrays runs 19 to 80 times slower than plain loops at the library's grains.** With the matrix product stopped at blocks of 16, it runs 1.4 to 4.8 times slower. The library's range stops its split at 16 elements (the grain, by the curator's decision P-175: F-350), and its matrix product splits down to single elements (`Library/FortressLibrary.fss`, the matrix's `mul`). The model is the baseline of F-355 with its vocabulary on a `ForkJoinPool` and plain loops at the leaves, so its times are a floor for compiled Fortress with this structure. At the library's grains a step takes 19 to 32 times the plain step on one thread, 55 times on two and 80 on four. Threads gain only from a product of about 128 by 128 with blocks of 64, and a dot product only from about 260,000 elements with a grain of 1,024; the model's products are 16 by 16 to 64 by 16. So at microGPT's sizes the library's parallel shape costs time at any thread count, and the matrix product's missing grain is the largest part of the cost. Measured once on a shared machine of 4 CPUs; every configuration passes the checks. Commands: `java-baseline/run.sh steps`, `kernels` and `scale`. Detail: `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

Now:

- F-356 **In the fork/join shape that the library and the compiled runtime give parallel work, a Java model of microGPT's step with unboxed arrays runs 19 to 80 times slower than plain loops at the library's grains.** With the matrix product stopped at blocks of 16, it runs 1.4 to 4.8 times slower. The library's range stops its split at 16 elements (the grain, by the curator's decision P-175: F-350), and its matrix product splits down to single elements (`Library/FortressLibrary.fss`, the matrix's `mul`). The model is the baseline of F-355 with its vocabulary on a `ForkJoinPool` and plain loops at the leaves, so its times are a floor for compiled Fortress with this structure. At the library's grains a step takes 19 to 32 times the plain step on one thread, 55 times on two and 80 on four. Threads gain only from a product of about 128 by 128 with blocks of 64, and a dot product only from about 260,000 elements with a grain of 1,024; the model's products are 16 by 16 to 64 by 16. So at microGPT's sizes the library's parallel shape costs time at any thread count, and the matrix product's missing grain is the largest part of the cost. In microGPT's compiled step the product takes about two thirds of the time (F-489, the compiled step's split). Measured once on a shared machine of 4 CPUs; every configuration passes the checks. Commands: `java-baseline/run.sh steps`, `kernels` and `scale`. Detail: `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · rewritten · from `explorations/perf-probes/microgpt-compiled/REPORT.md`, "7. Against the record" · commit `18b1306da` · by record correction of 2026-12-11: the compiled step agrees with the model in direction (cites [S2])

Report sections that the entry cites: [S63] `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

## F-358, changed

- Size: at the base 1675 characters; at the landing 1675 characters; now 2432 characters, over 600.
- Section now: "Execution model".

At the base:

- F-358 **A compiled loop over two `Array1` of 1,000 `RR64` against the one library, in a scratch tree, ran about 45 times faster than under walk and of the order of 100 times slower than the same loop in Java.** Boxing explains 6 to 7 of that factor: Java models of the boxes put boxing at 6 to 7 times on a dot or matrix product (F-11). The scratch tree switched the compiled path onto the one library by hand, before `main` had its selector. The loop is `s += a[i] b[i]`, 5 million iterations in the program's own `seq` loop: 1.4 s compiled as a process and 39.8 s under walk, about 0.8 s and 36 s without a one-line program's time. The Java loop over `double[]` takes 7.5 ms in a cold JVM and 4.4 ms warm. Each is one run; the Fortress and the Java ran in different sessions at different loads, the JIT's warm-up is inside the compiled 0.8 s, and the verifier was off. It is an order of magnitude and no more. The rest has no measured share: the read through the store's wrapper with its checks and its `cast`, the range's closure for each iteration, and the transaction check on the accumulator, which the loop's closure captures (F-460, the compiled local's check), and the box on it (F-12, the same costs in a scalar loop). It says nothing about microGPT's kernels: no matrix, no library reduction and no parallel loop ran. A loop of this shape, over 1,000 elements, runs on `main`, untimed (`one_library_tests/OneLibraryDot.test`). Detail: `compile-ladder/plan-31/probes/switch-rehearsal.md`, "5. One timing"; `reviews/plan-review-2026-11-10.md`, "7.3 What the first compiled timing says, and what it cannot say"; `java-baseline/REPORT.md`, "7. The rehearsal's loop".

Now:

- F-358 **A compiled loop over two `Array1` of 1,000 `RR64` against the one library, in a scratch tree, ran about 45 times faster than under walk and of the order of 100 times slower than the same loop in Java.** The scratch tree switched the compiled path onto the one library by hand, before `main` had its selector. The loop is `s += a[i] b[i]`, 5 million iterations in the program's own `seq` loop: 1.4 s compiled as a process and 39.8 s under walk, about 0.8 s and 36 s without a one-line program's time. The Java loop over `double[]` takes 7.5 ms in a cold JVM and 4.4 ms warm. Each is one run, made by hand; the Fortress and the Java ran in different sessions at different loads, the JIT's warm-up is inside the compiled 0.8 s, and the verifier was off. It is an order of magnitude and no more. Boxing does not explain that distance: Java models put boxed elements at 6 to 7 times `double[]` on a dot or matrix product (F-11), which leaves a factor of 15 or more to the rest (inferred). No share of this loop was measured. Its other costs, read in its bytecode, are the read through the store's wrapper with its checks and its `cast`, the range's closure for each iteration, and the transaction check and the box on the accumulator, which the loop's closure captures (F-460, the compiled local's check; F-12, the same costs in a scalar loop). The transaction check was measured in other compiled loops: in a probe's loop over a `ZZ32Vector` with seven checks an element, `TxArray`, the checks took 64 % of the time, 14.8 of 23.2 ns an element, measured in pairs with the checks removed by a class-path shadow; P-183, which drops the check at a local that nothing captures, as F-460 builds it, took that loop from 20.75 to 8.03 ns an element in one smoke-test timing. In microGPT's compiled step, the checks that remain, at captured locals and at each array element's access, take about 3 % (F-489, the compiled step's split). It says nothing about microGPT's kernels: no matrix, no library reduction and no parallel loop ran. A loop of this shape, over 1,000 elements, runs on `main`, untimed (`one_library_tests/OneLibraryDot.test`). Detail: `compile-ladder/plan-31/probes/switch-rehearsal.md`, "5. One timing"; `reviews/plan-review-2026-11-10.md`, "7.3 What the first compiled timing says, and what it cannot say"; `java-baseline/REPORT.md`, "7. The rehearsal's loop"; `perf-probes/transactions/REPORT.md`, "1. The answer".

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · rewritten · from `explorations/reviews/plan-review-2026-11-10.md`, "7.3 What the first compiled timing says, and what it cannot say" · from `explorations/perf-probes/transactions/REPORT.md`, "1. The answer" · from `explorations/perf-probes/microgpt-compiled/REPORT.md`, "7. Against the record" · commit `18b1306da` · by record correction of 2026-12-11: "Boxing explains 6 to 7 of that factor" and "The rest has no measured share" cut: the entry's own source, plan review section 7.3, says boxing does not explain the distance, and the transaction probe had measured the check at 64 % of an array loop; the curator's words of 2026-12-07 21:27 UTC, "Cost is STM, why do I have to remind you of this fact over and over again?", and of 2026-12-11 08:03 UTC, "without my intervention you were not climbing the next best hill" (cites [S64], [S4], [S2])

Report sections that the entry cites: [S65] `compile-ladder/plan-31/probes/switch-rehearsal.md`, "5. One timing"; [S64] `reviews/plan-review-2026-11-10.md`, "7.3 What the first compiled timing says, and what it cannot say"; [S66] `java-baseline/REPORT.md`, "7. The rehearsal's loop"; [S4] `perf-probes/transactions/REPORT.md`, "1. The answer".

## F-364, changed

- Size: at the base 2084 characters; at the landing 2123 characters; now 2123 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-364 **The compiled checker instantiates a reduction that writes no static argument by its expected type, else by the type of its body, where the call as written is not accepted.** A reduction that the checker accepts as written is unchanged. For `__bigOperator(BIG OP(), clauses)` with no static argument written, `reductionApplication` (`scala_src/typechecker/impls/Functionals.scala`) first checks the call as written, where the big operator typed alone has an instance (a plain bound, or no static parameter). If that is not accepted, or its type does not convert to the expected type, it writes the static argument as the expected type, then as the body's type, each only where the type meets the bounds of the big operator's one static parameter, and takes the first form that is accepted and converts. The elements are converted to the instance. A call's argument has no expected type where the call is accepted without one (P-51), so a reduction there runs at its body's type. So `SUM`, `PROD`, `BIG MIN` and `BIG MAX` need no written static argument for the checker; the library still writes it (F-285), and the flat program's one clause-form sum does not (F-59). The two paths give such a reduction different instances at a method's return type, a field, a top-level variable and an assignment (R-1008), so a program for both paths writes the argument there. A big operator with two or more static parameters is refused (R-1007). Where the bound names its parameter, a type error in an unwritten reduction's body is reported as the big operator's refusal (R-1015). Observed once, in copies with the argument removed: the library's two `BIG MIN` sites, its list comprehension (F-285) and the flat program's sum in `explorations/run-c4/src/MicroGptFlat.fss` gave no error. Tests: `compiler_tests/InferBigOperatorSelfBound`; `InferBigOperatorExpectedType` and `InferBigOperatorUnwritten` keep passing beside it. Detail: `compile-ladder/rung-static-argument-inferred/REPORT.md`, "Step 1, R-731: the reduction", "5. Old against new" and "7. The stages and the checker's time".

Now:

- F-364 **The compiled checker instantiates a reduction that writes no static argument by its expected type, else by the type of its body, where the call as written is not accepted.** A reduction that the checker accepts as written is unchanged. For `__bigOperator(BIG OP(), clauses)` with no static argument written, `reductionApplication` (`scala_src/typechecker/impls/Functionals.scala`) first checks the call as written, where the big operator typed alone has an instance (a plain bound, or no static parameter). If that is not accepted, or its type does not convert to the expected type, it writes the static argument as the expected type, then as the body's type, each only where the type meets the bounds of the big operator's one static parameter, and takes the first form that is accepted and converts. The elements are converted to the instance. A call's argument has no expected type where the call is accepted without one (P-51), so a reduction there runs at its body's type. So `SUM`, `PROD`, `BIG MIN` and `BIG MAX` need no written static argument for the checker; the library still writes it (F-285), and the flat program has no clause-form sum (F-59). The two paths give such a reduction different instances at a method's return type, a field, a top-level variable and an assignment (R-1008), so a program for both paths writes the argument there. A big operator with two or more static parameters is refused (R-1007). Where the bound names its parameter, a type error in an unwritten reduction's body is reported as the big operator's refusal (R-1015). Observed once, in copies with the argument removed: the library's two `BIG MIN` sites, its list comprehension (F-285) and the flat program's sum in `matOffset`, in the form of `explorations/run-c4/src/MicroGptFlat.fss` before decision D, gave no error. Tests: `compiler_tests/InferBigOperatorSelfBound`; `InferBigOperatorExpectedType` and `InferBigOperatorUnwritten` keep passing beside it. Detail: `compile-ladder/rung-static-argument-inferred/REPORT.md`, "Step 1, R-731: the reduction", "5. Old against new" and "7. The stages and the checker's time".

History blocks of the range:

- Written by the gather: 2026-12-11 05:09Z · rewritten · from `explorations/compile-ladder/rung-model-sized-types/SKEPTIC.md`, "Findings and fixes" · by climb batch 40b gather: climb batch 40b rung Z's record, its skeptic's a024d3d6e0: matOffset went with decision D's diff (cites [S11])

Report sections that the entry cites: [S67] `compile-ladder/rung-static-argument-inferred/REPORT.md`, "Step 1, R-731: the reduction".

## F-368, changed

- Size: at the base 3814 characters; at the landing 4687 characters; now 4687 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-368 **Under walk an array literal is built into a library array, at the element type that its place declares, else at the narrowest type that holds its elements.** A place declares the element type where its declared type is an array type: a typed binding, a top-level variable, an object's field, a parameter, an assignment to a variable and a declared return type, and a tuple's element where the tuple's declared type names that array type (`Coercions.coerce`). Inside a tuple bound at a tuple type, also over an `if`, `Coercions.coerceTuple` builds the literal at its element's array type, also where its numerals are not their default, as `t: (RR64[2], ZZ32) = ([1 2], 3)`. As a call's argument the literal is built where the parameter's type converts it, so `sumA([1 2 3])` for `sumA(a: RR64[3])` builds it at `RR64`; an overloaded call builds it at its elements' default before it chooses a declaration. An untyped literal's elements, numerals and typed values alike, meet at the narrowest type that holds them, else at their join (`Numerals.pasteDefault`). A `var` bound in a block to a literal is mutable (`tests/ArrayLiteralLocalVar.fss`). At the top level the literal is built in the variable's cell: `LazilyEvaluatedCell.getValueNull` builds an immutable variable's literal when the cell is first forced, so a reader above the declaration, an importer and `forVarDecl4`'s type check all see the array; `BuildEnvironments.forVarDecl4` builds a `var` variable's. Both call `LHSEvaluator.topLevelArray`, which runs `libraryArray`, the code that builds a literal in a block and in a tuple. The declared size is checked at the top level by `forVarDecl4` and in a block by `LHSEvaluator.forLValue`, with one message (`tests/BlockArrayLiteralSize.fss`). So under walk a table of the model can be a top-level literal with a declared type, as `shp: ZZ32[9] = [...]`; such a line does not compile, since the code generator has no case for an array literal (R-1245). A literal's one written static argument is its element type, so `[[\RR64\] 1 2 3]` is an `RR64` array (`Evaluator.forArrayElements`; `tests/ArrayLiteralStaticArgsWalk.fss`), and other static arguments are refused, whereas P-185, the curator's rule on a literal's static arguments, also accepts the array type's whole list that matches the literal. A rank-3 literal puts a row's elements on index 1 and its planes on index 2, as the team's library prints an `Array3`; it builds P-184, the team's layout at rank 3. The specification types an untyped literal at the narrowest type that each element is or converts into, as a type parameter's arguments meet, and at the union of their types where none is narrowest (`Specification/basic/expressions/aggregate.tex`, "Array Expressions"); walk departs at a typed value beside a numeral that does not convert into its type, `[k 2.5]` at `Number` (R-1413), takes the join where none is narrowest (R-1414), and stops at an untyped literal whose elements are arrays, which the text pastes (R-1412). Tests: `tests/ObjectFieldArrayLiteral.fss`, `tests/TopLevelArrayLiteral.fss`, `TopLevelArrayLiteralSize.fss`, `TopLevelArrayLiteralElement.fss`, `TypedTupleArrayLiteralWalk.fss`, `ArrayLiteralAssigned.fss`, `ArrayLiteralReturnDeclaredWalk.fss`, `ArrayLiteralArgument.fss`, `ArrayLiteralUntypedWalk.fss`. Detail: `compile-ladder/rung-toplevel-array-literal/REPORT.md`, "What changed and why"; the array literal in a tuple, `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why", and the runs at `RR64[2]`, its `SKEPTIC.md`, "4. My programs, old code against new", and `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "2. R-1323: closed"; the places that declare the type and the untyped literal, `compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why".

Now:

- F-368 **Under walk an array literal is built into a library array, at the element type that its place declares, else at the narrowest type that holds its elements.** A place declares the element type where its declared type is an array type: a typed binding, a top-level variable, an object's field, a parameter, an assignment to a variable and a declared return type, and a tuple's element where the tuple's declared type names that array type (`Coercions.coerce`). Inside a tuple bound at a tuple type, also over an `if`, `Coercions.coerceTuple` builds the literal at its element's array type, also where its numerals are not their default, as `t: (RR64[2], ZZ32) = ([1 2], 3)`. As a call's argument the literal is built where the parameter's type converts it, so `sumA([1 2 3])` for `sumA(a: RR64[3])` builds it at `RR64`; an overloaded call builds it at its elements' default before it chooses a declaration. An untyped literal's elements, numerals and typed values alike, meet at the narrowest type that holds them, at the numerals' default where the narrowest types tie and it is one of them, as `[k 2.5]` for `k: ZZ32` at `RR64`, else at their join, and an element that is an array is pasted, as `[u v]` for `u = [1 2]`, `v = [3 4]` (`Numerals.pasteDefault`, `Numerals.meet`; `tests/ArrayLiteralUntypedWalk.fss`, `ArrayPasteUntypedWalk.fss`). A `var` bound in a block to a literal is mutable (`tests/ArrayLiteralLocalVar.fss`). At the top level the literal is built in the variable's cell: `LazilyEvaluatedCell.getValueNull` builds an immutable variable's literal when the cell is first forced, so a reader above the declaration, an importer and `forVarDecl4`'s type check all see the array; `BuildEnvironments.forVarDecl4` builds a `var` variable's. Both call `LHSEvaluator.topLevelArray`, which runs `libraryArray`, the code that builds a literal in a block and in a tuple. The declared size is checked at the top level by `forVarDecl4` and in a block by `LHSEvaluator.forLValue`, with one message (`tests/BlockArrayLiteralSize.fss`). So under walk a table of the model can be a top-level literal with a declared type, as `shp: ZZ32[9] = [...]`; such a line does not compile, since the code generator has no case for an array literal (R-1245). A literal's one written static argument is its element type, so `[[\RR64\] 1 2 3]` is an `RR64` array, and the array type's whole list, `1 + 2 rank` arguments, the element type and each axis's lower bound and size, rows first, is accepted where each lower bound is 0 and each size the literal's counted size, and refused by axis otherwise, any other count refused, as P-185, the curator's rule on a literal's static arguments, gives it (`Evaluator.forArrayElements`, `LHSEvaluator.literalSizes`; `tests/ArrayLiteralStaticArgsWalk.fss`, `ArrayLiteralWholeStaticArgsWalk.fss`, `ArrayLiteralWholeStaticArgsSizeWalk.fss`, `ArrayLiteralWholeStaticArgsLowerWalk.fss`, `ArrayLiteralWholeStaticArgsCountWalk.fss`); the checker's half is F-448's. A rank-3 literal puts a row's elements on index 1 and its planes on index 2, as the team's library prints an `Array3`; it builds P-184, the team's layout at rank 3. The specification types an untyped literal at the narrowest type that each element is or converts into, as a type parameter's arguments meet, and at the union of their types where none is narrowest (`Specification/basic/expressions/aggregate.tex`, "Array Expressions"); walk takes the join where none is narrowest (R-1414), and builds a literal whose rows are one-dimensional arrays, `[u; v]`, or a literal of one column, `[1; 2; 3]`, as one vector, with or without a declared type, where the text gives rows (R-1450). Tests: `tests/ObjectFieldArrayLiteral.fss`, `tests/TopLevelArrayLiteral.fss`, `TopLevelArrayLiteralSize.fss`, `TopLevelArrayLiteralElement.fss`, `TypedTupleArrayLiteralWalk.fss`, `ArrayLiteralAssigned.fss`, `ArrayLiteralReturnDeclaredWalk.fss`, `ArrayLiteralArgument.fss`, `ArrayLiteralUntypedWalk.fss`. Detail: `compile-ladder/rung-toplevel-array-literal/REPORT.md`, "What changed and why"; the array literal in a tuple, `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why", and the runs at `RR64[2]`, its `SKEPTIC.md`, "4. My programs, old code against new", and `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "2. R-1323: closed"; the places that declare the type and the untyped literal, `compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why"; the written static arguments, the tie at the numerals' default and the pasted arrays, `compile-ladder/rung-walk-numerals-literals/REPORT.md`, "1. What changed and why", and its `SKEPTIC.md`, "12. My fixes".

History blocks of the range:

- Written by the gather: 2026-12-11 05:06Z · rewritten · from `explorations/compile-ladder/rung-walk-numerals-literals/REPORT.md`, "1. What changed and why" · by climb batch 40b gather: climb batch 40b rung W2's record, its fact on a literal's written static arguments folded here, F-368's subject, in place of a new entry; R-1413, R-1412 and its walk half of P-185 fixed; its skeptic's R-1450 (cites [S45])

Report sections that the entry cites: [S68] `Specification/basic/expressions/aggregate.tex`, "Array Expressions"; [S69] `compile-ladder/rung-toplevel-array-literal/REPORT.md`, "What changed and why"; [S70] `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why"; [S71] `SKEPTIC.md`, "4. My programs, old code against new"; [S72] `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "2. R-1323: closed"; [S47] `compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why"; [S45] `compile-ladder/rung-walk-numerals-literals/REPORT.md`, "1. What changed and why"; [S52] `SKEPTIC.md`, "12. My fixes".

## F-372, changed

- Size: at the base 2483 characters; at the landing 2778 characters; now 2778 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-372 **The code generator writes each inherited method once into a trait's or an object's class, from the lowest type that declares it, with a forwarder to a body that an imported api's trait holds.** For the class of a trait or an object, the code generator leaves out each declaration whose method a type strictly below the declaring type declares again at the same parameter types, self apart. A dispatch method's gathering still compares declarations as schemas over each trait's own bounds, not at the instance. So the choice is a relation between two declarations, not the order of the gathered methods, and the library's shape of P-47, `MAX` in `StandardMinMax`, `StandardTotalOrder` and a type below, loads. A method that an imported api's trait declares without `abstract` counts as a body in that trait's class, so a trait that is not first in an extends clause gives its body, plain, generic and functional methods alike. The api's body follows the export rule, which refuses a component whose method lacks a body where the api's method is not `abstract` (`Specification/basic/components/source-code.tex`, "Export Statements"; the export rule, F-294), so such an api method always has its body (forks M1 and M2 of `coordinator/CLIMB-BATCH-31.md`, section 3; the report's decisions 1 and 3 say how each reading is built, `compile-ladder/rung-method-forwarders/REPORT.md`, "Decisions"). By the traits chapter's text (`Specification/basic/traits.tex:584-590`), an object that reaches one method along two paths, one through a trait that declares it again, inherits both declarations, and the lower one runs, being strictly more specific by its receiver; the code generator writes it, and the checker accepts it, also where the traits are self-typed and generic, the lower declaration being more specific by its plain receiver (`OverloadingChecker.lowerByReceiver`); elsewhere the checker orders a self-typed trait's dotted method by its self type (R-1391). A functional method with self not first is written once, not again beside the dispatch method of the same name, so such a class loads, and its dispatch method reads each argument at its own local (F-399). Tests: `compiler_tests/TraitOwnMethodBesideInheritedCompiled`, `ApiTraitMethodNotFirstCompiled`, `TraitMethodDiamondRedeclaredCompiled`, `TraitMethodDiamondRedeclaredGenericCompiled`, `FunctionalMethodMeetNarrowedSelfNotFirst`. Detail: `compile-ladder/rung-method-forwarders/REPORT.md`, "What changed and why".

Now:

- F-372 **The code generator writes each inherited method once into a trait's or an object's class, from the lowest type that declares it, with a forwarder to a body that an imported api's trait holds.** For the class of a trait or an object, the code generator leaves out each declaration whose method a type strictly below the declaring type declares again at the same parameter types, self apart. A dispatch method's gathering still compares declarations as schemas over each trait's own bounds, not at the instance. So the choice is a relation between two declarations, not the order of the gathered methods, and the library's shape of P-47, `MAX` in `StandardMinMax`, `StandardTotalOrder` and a type below, loads. A method that an imported api's trait declares without `abstract` counts as a body in that trait's class, so a trait that is not first in an extends clause gives its body, plain, generic and functional methods alike. The api's body follows the export rule, which refuses a component whose method lacks a body where the api's method is not `abstract` (`Specification/basic/components/source-code.tex`, "Export Statements"; the export rule, F-294), so such an api method always has its body (forks M1 and M2 of `coordinator/CLIMB-BATCH-31.md`, section 3; the report's decisions 1 and 3 say how each reading is built, `compile-ladder/rung-method-forwarders/REPORT.md`, "Decisions"). By the traits chapter's text (`Specification/basic/traits.tex:584-590`), an object that reaches one method along two paths, one through a trait that declares it again, inherits both declarations, and the lower one runs, being strictly more specific by its receiver; the code generator writes it, and the checker accepts it, also where the traits are self-typed and generic, the lower declaration being more specific by its plain receiver (`OverloadingChecker.lowerByReceiver`); elsewhere too the checker orders a self-typed trait's dotted method by its plain receiver, its self type read by the exclusion test alone (`OverloadingChecker.plainReceiver`; `compiler_tests/XXXSelfTypedDottedReceiverRefused`), the plain receivers of a self-typed trait coming from `toMethodArrows` itself; a comprising trait's dotted method is still ordered by its self type (R-1438). A functional method with self not first is written once, not again beside the dispatch method of the same name, so such a class loads, and its dispatch method reads each argument at its own local (F-399). Tests: `compiler_tests/TraitOwnMethodBesideInheritedCompiled`, `ApiTraitMethodNotFirstCompiled`, `TraitMethodDiamondRedeclaredCompiled`, `TraitMethodDiamondRedeclaredGenericCompiled`, `FunctionalMethodMeetNarrowedSelfNotFirst`. Detail: `compile-ladder/rung-method-forwarders/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-11 05:00Z · rewritten · from `explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1391" · by climb batch 40b gather: climb batch 40b rung C's record: a self-typed trait's dotted method ordered by its plain receiver (R-1391 fixed); its skeptic's R-1438 (cites [S73])

Report sections that the entry cites: [S30] `Specification/basic/components/source-code.tex`, "Export Statements"; [S74] `compile-ladder/rung-method-forwarders/REPORT.md`, "Decisions"; [S75] `compile-ladder/rung-method-forwarders/REPORT.md`, "What changed and why".

## F-376, changed

- Size: at the base 2362 characters; at the landing 2442 characters; now 2442 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-376 **A compiled dispatcher casts an arm's result to its range where the range is one of its static parameters, or where the arm's declared return type names the arm's own static parameters or its trait's.** The dispatcher that `OverloadSet` writes (`generateCall`, `castArmResultToRange`) casts the result of each arm whose declared return type differs from the dispatcher's range, its declared return type, to that range where the range is a static parameter, which the class loader instantiates; and it casts the result of an arm whose return type names the arm's own static parameters, or its trait's (`armStaticParameters`), to the range, not to the arm's return type, a class named at a static parameter that the dispatcher's class does not have (`armResultIsCastToRange`, `namesStaticParameter`). So a generic declaration beside a declaration on an object type verifies at every instance, and `CovariantCollection`'s `APPCOV` and the generic arms of F-136 (renamed arms of dotted methods, a generic declaration beside a plain one) run. Limits: a dispatcher without a principal member casts no arm's result to its range; the arm of R-699, whose parameter no argument fixes, dies at the call; at R-538's call the instance stays the one that the value's run-time type gives. One more limit is read in the code: `namesStaticParameter` reads type and size references only, so an arm's own `bool` or `opr` parameter in its return type is not read (`compile-ladder/rung-compiled-pair-dispatch/SKEPTIC.md`, "What I checked"); no run reaches such an arm on either path (the checker refuses a `bool` arm's inference, R-307; the compile of an `opr` arm crashes, R-1366; walk runs the plain declaration, R-1367). Tests: the `run` step of `compiler_tests/OverloadReturnObjectDomain`; `one_library_tests/OneLibraryRunCovariantAppend`, `compiler_tests/GenericBesidePlainStatic`, `compiler_tests/DispatchMethodArmRungG`, `one_library_tests/OneLibraryRunSeqOverStrings`. `OverloadReturnObjectDomain`'s call at `Box[\Square\]` fits `keep[\T\]` and `Box`'s `keep(self)`; by F-408's rules, read and not observed in a run, the checker takes `keep(self)`, the more specific by its declared parameter type. Detail: `compile-ladder/rung-return-rule-object/REPORT.md`, "What changed and why", and `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why".

Now:

- F-376 **A compiled dispatcher casts an arm's result to its range where the range is one of its static parameters, or where the arm's declared return type names the arm's own static parameters or its trait's.** The dispatcher that `OverloadSet` writes (`generateCall`, `castArmResultToRange`) casts the result of each arm whose declared return type differs from the dispatcher's range, its declared return type, to that range where the range is a static parameter, which the class loader instantiates; and it casts the result of an arm whose return type names the arm's own static parameters, or its trait's (`armStaticParameters`), to the range, not to the arm's return type, a class named at a static parameter that the dispatcher's class does not have (`armResultIsCastToRange`, `namesStaticParameter`). So a generic declaration beside a declaration on an object type verifies at every instance, and `CovariantCollection`'s `APPCOV` and the generic arms of F-136 (renamed arms of dotted methods, a generic declaration beside a plain one) run. Limits: a dispatcher without a principal member casts no arm's result to its range; the arm of R-699, whose parameter no argument fixes, dies at the call; at R-538's call the instance stays the one that the value's run-time type gives. One more limit is read in the code: `namesStaticParameter` reads type and size references only, so an arm's own `bool` or `opr` parameter in its return type is not read (`compile-ladder/rung-compiled-pair-dispatch/SKEPTIC.md`, "What I checked"); no run reaches such an arm on either path (the checker refuses a `bool` arm's inference, R-307; the compile of an `opr` arm crashes, R-1366; walk runs the generic `bool` arm, `tests/GenericArmBoolWalk.fss`, and the plain declaration beside an `opr` one, R-1367). Tests: the `run` step of `compiler_tests/OverloadReturnObjectDomain`; `one_library_tests/OneLibraryRunCovariantAppend`, `compiler_tests/GenericBesidePlainStatic`, `compiler_tests/DispatchMethodArmRungG`, `one_library_tests/OneLibraryRunSeqOverStrings`. `OverloadReturnObjectDomain`'s call at `Box[\Square\]` fits `keep[\T\]` and `Box`'s `keep(self)`; by F-408's rules, read and not observed in a run, the checker takes `keep(self)`, the more specific by its declared parameter type. Detail: `compile-ladder/rung-return-rule-object/REPORT.md`, "What changed and why", and `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-11 05:04Z · rewritten · from `explorations/compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row" · by climb batch 40b gather: climb batch 40b rung W1's record: R-1367's bool half fixed (cites [S16])

Report sections that the entry cites: [S76] `compile-ladder/rung-compiled-pair-dispatch/SKEPTIC.md`, "What I checked"; [S77] `compile-ladder/rung-return-rule-object/REPORT.md`, "What changed and why"; [S78] `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why".

## F-380, changed

- Size: at the base 3387 characters; at the landing 3451 characters; now 3451 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-380 **On the compiled path a numeral converts where it stands: at the expected type where one reaches it, else at the type at which the results of its join, or the elements of its array literal, meet.** At an expected type that declares a coercion from the numeral type (a return type, a typed binding, a parameter, or the static type of an `if`'s other, typed branch), the compiled checker converts the numeral by that type's coercion applied to the numeral itself, not to its default value, so the code generator folds it into a constant; outside the type's range the numeral is refused statically. This holds in every result position: the end of a block, also after a local declaration, a `case`, a `typecase`, a `label` and its exits, a `try`, and an `atomic` or `tryatomic` expression, inside the transaction; and for each numeral element of a tuple or of an array literal (F-448, the checker's array literal). So a `typecase` that is a whole function body, whose clause values are numerals, compiles and runs (`compiler_tests/TypecaseBodyCoerceRungG`). Where no type reaches, the results of a join meet by one rule: numerals alone at their narrowest default; else the typed results' join, where each numeral converts into it; else the numerals' default, where each typed result's type is a subtype of it, not only one that converts into it. So, where no type reaches, a numeral that ends a block after a local declaration or a local function takes its default, and so do the numerals that end a `try`, with a `finally` clause or without one (F-440, the `try`'s type), and each element of a `case`'s, a `try`'s or an atomic expression's numeral tuples at an untyped tuple binding. A `typecase`'s selector is a place that fixes no type (F-342). A type parameter's numerals meet by the same rule (F-73). The code generator stops at `tryatomic` (R-353), so its case is checked only. Limit: a join that neither the typed results' join nor the numerals' default holds keeps a union with a numeral type, as `k: ZZ32` beside `2.5`, so as a `typecase` selector a clause of the numeral's default is refused as unreachable (R-1373). Source, read in the code: `scala_src/typechecker/impls/Misc.scala`, `numeralAt`; `impls/Functionals.scala`, `numeralMeeting`, `resultLeaves`. Tests: `compiler_tests/NumeralEndsBlockAfterDeclarationCompiled`, `BlockEndsInTupleOfNumeralCompiled`, `TupleBindingIfBranchesCompiled`, `NumeralJoinBeyondRange.fss` with `XXXNumeralJoinBeyondRange.test`; `NumeralEndsUntypedBlockCompiled`, `NumeralEndsUntypedTryCompiled`, `NumeralTryAfterDeclarationCompiled`, `NumeralTupleBranchesUntypedCompiled`; `AtomicExprNumeralArms`, `AtomicExprNumeralBody`, `TryAtomicExprNumeralArms`; `TypecaseBodyCoerceRungG`, `TryCompareCoerceRungE`, `LabelNumeralValueCompiled`; `one_library_tests/OneLibraryNumeralTypecaseLabel`, `OneLibraryNumeralMeetingRule`, `OneLibraryNumeralComprehension`, `OneLibraryNegatedNumeralAtQQ`. Detail: `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why"; `compile-ladder/rung-numeral-block-end/REPORT.md`, "What changed and why", which names the checker's members; `compile-ladder/rung-numeral-block-end/SKEPTIC.md`, "Findings and fixes"; `compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why", and its `SKEPTIC.md`, "Findings and fixes", for the earlier numeral joins of `impls/Functionals.scala`.

Now:

- F-380 **On the compiled path a numeral converts where it stands: at the expected type where one reaches it, else at the type at which the results of its join, or the elements of its array literal, meet.** At an expected type that declares a coercion from the numeral type (a return type, a typed binding, a parameter, or the static type of an `if`'s other, typed branch), the compiled checker converts the numeral by that type's coercion applied to the numeral itself, not to its default value, so the code generator folds it into a constant; outside the type's range the numeral is refused statically. This holds in every result position: the end of a block, also after a local declaration, a `case`, a `typecase`, a `label` and its exits, a `try`, and an `atomic` or `tryatomic` expression, inside the transaction; and for each numeral element of a tuple or of an array literal (F-448, the checker's array literal). So a `typecase` that is a whole function body, whose clause values are numerals, compiles and runs (`compiler_tests/TypecaseBodyCoerceRungG`). Where no type reaches, the results of a join meet by one rule: numerals alone at their narrowest default; else the typed results' join, where each numeral converts into it; else the numerals' default, where each typed result's type is a subtype of it, not only one that converts into it. So, where no type reaches, a numeral that ends a block after a local declaration or a local function takes its default, and so do the numerals that end a `try`, with a `finally` clause or without one (F-440, the `try`'s type), and each element of a `case`'s, a `try`'s or an atomic expression's numeral tuples at an untyped tuple binding. A `typecase`'s selector is a place that fixes no type (F-342). A type parameter's numerals meet by the same rule (F-73). The code generator stops at `tryatomic` (R-353), so its case is checked only. Where neither the typed results' join nor the numerals' default holds them, each numeral takes its default beside the typed results, also in an array literal, so as a `typecase` selector `k: ZZ32` beside `2.5` reaches a clause of the numeral's default (`compiler_tests/TypecaseSelectorNumeralBesideValue`). Source, read in the code: `scala_src/typechecker/impls/Misc.scala`, `numeralAt`; `impls/Functionals.scala`, `numeralMeeting`, `resultLeaves`. Tests: `compiler_tests/NumeralEndsBlockAfterDeclarationCompiled`, `BlockEndsInTupleOfNumeralCompiled`, `TupleBindingIfBranchesCompiled`, `NumeralJoinBeyondRange.fss` with `XXXNumeralJoinBeyondRange.test`; `NumeralEndsUntypedBlockCompiled`, `NumeralEndsUntypedTryCompiled`, `NumeralTryAfterDeclarationCompiled`, `NumeralTupleBranchesUntypedCompiled`; `AtomicExprNumeralArms`, `AtomicExprNumeralBody`, `TryAtomicExprNumeralArms`; `TypecaseBodyCoerceRungG`, `TryCompareCoerceRungE`, `LabelNumeralValueCompiled`; `one_library_tests/OneLibraryNumeralTypecaseLabel`, `OneLibraryNumeralMeetingRule`, `OneLibraryNumeralComprehension`, `OneLibraryNegatedNumeralAtQQ`. Detail: `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why"; `compile-ladder/rung-numeral-block-end/REPORT.md`, "What changed and why", which names the checker's members; `compile-ladder/rung-numeral-block-end/SKEPTIC.md`, "Findings and fixes"; `compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why", and its `SKEPTIC.md`, "Findings and fixes", for the earlier numeral joins of `impls/Functionals.scala`.

History blocks of the range:

- Written by the gather: 2026-12-11 05:02Z · rewritten · from `explorations/compile-ladder/rung-checker-numerals-meeting/SKEPTIC.md`, "3. An array literal still kept a numeral's own type (settled fix `c361dacf0c`)" · by climb batch 40b gather: climb batch 40b rung N's record and its skeptic's c361dacf0c: R-1373 fixed (cites [S79])

Report sections that the entry cites: [S13] `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why"; [S80] `compile-ladder/rung-numeral-block-end/REPORT.md`, "What changed and why"; [S81] `compile-ladder/rung-numeral-block-end/SKEPTIC.md`, "Findings and fixes"; [S82] `compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why"; [S83] `SKEPTIC.md`, "Findings and fixes".

## F-433, changed

- Size: at the base 2930 characters; at the landing 3536 characters; now 3536 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-433 **A call that writes static arguments reaches only the declarations of its name whose static parameters take those arguments, by their number and kinds, and at a dotted call under walk by their bounds too.** So a plain declaration of the name is no candidate for it. The compiled checker types such a call so, of a function and of a dotted method (`scala_src/typechecker/impls/Functionals.scala`, its filter of the overloadings at written static arguments), and walk runs a top-level and a dotted call so (`interpreter/evaluator/values/OverloadedFunction.java`, its factory of instances; `DottedMethodApplication.genericOverloadsAt`; `tests/DottedStaticArgsPlainBesideGenericWalk.fss`): beside `f(x: ZZ32): String` and `f[\T\](x: T)`, `f[\ZZ32\](n)` is typed, and under walk run, at the generic instance. Under walk a dotted call leaves out each generic method whose bounds the written arguments break, runs, of two instances equal in domain, the one whose declaration lies strictly inside the other's, and refuses a single generic method whose bound they break, 'a bound is not met' (`DottedMethodApplication.boundsHold`; `tests/GenericMethodWrittenBoundsWalk`, `GenericMethodWrittenBoundBrokenWalk`). The overloading chapter assumes that the static arguments that a call writes have been substituted for the static parameters of the declarations that they instantiate (`Specification/basic/overloading.tex:149-151`), so a declaration without static parameters has no parameter for them to fill. Departures: the compiled run time runs the plain declaration, at a top-level and at a dotted call, where its checker typed the generic instance (R-1257; `compiler_tests/XXXStaticArgsPlainBesideGenericCompiled`, `XXXDottedStaticArgsPlainBesideGenericCompiled`); walk runs the plain functional method at a call of a functional method that writes static arguments (R-1290); walk's dotted call does not read a method's own `where` clause there (R-1313); and a walk top-level call that writes a static argument does not read the declarations' bounds, so two generic declarations that differ only in their bounds are refused at the call as duplicates (R-1386). Limits: run with one plain and one generic declaration at a type argument only; not with a `nat` argument, with generic declarations of several kinds beside a plain one, or under `FORTRESS_LIBRARY=one`. Evidence, observed in runs at `0920e46a3b`: compiled, `s: String = f[\ZZ32\](n)` beside `f[\T\](x: T): Any` is refused, 'Right-hand side has type Any', as is the same binding of `Ob.m[\ZZ32\](n)`; walk prints 'generic' at the top-level call; compiled, both forms print 'plain'; the specification read; walk's bounds observed in its tests. Detail: `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)" and "4. The programs and their output"; walk's bounds, `compile-ladder/rung-walk-overloading-names/REPORT.md`, "4. R-1358's trace".

Now:

- F-433 **A call that writes static arguments reaches only the declarations of its name whose static parameters take those arguments, by their number and kinds, and under walk by their bounds, at a dotted call, and at a top-level call where two instances have equal domains.** So a plain declaration of the name is no candidate for it. The compiled checker types such a call so, of a function and of a dotted method (`scala_src/typechecker/impls/Functionals.scala`, its filter of the overloadings at written static arguments), and walk runs a top-level and a dotted call so (`interpreter/evaluator/values/OverloadedFunction.java`, its factory of instances; `DottedMethodApplication.genericOverloadsAt`; `tests/DottedStaticArgsPlainBesideGenericWalk.fss`): beside `f(x: ZZ32): String` and `f[\T\](x: T)`, `f[\ZZ32\](n)` is typed, and under walk run, at the generic instance. Under walk a dotted call leaves out each generic method whose bounds the written arguments break, runs, of two instances equal in domain, the one whose declaration lies strictly inside the other's, and refuses a single generic method whose bound they break, 'a bound is not met' (`DottedMethodApplication.boundsHold`; `tests/GenericMethodWrittenBoundsWalk`, `GenericMethodWrittenBoundBrokenWalk`). The overloading chapter assumes that the static arguments that a call writes have been substituted for the static parameters of the declarations that they instantiate (`Specification/basic/overloading.tex:149-151`), so a declaration without static parameters has no parameter for them to fill. Departures: the compiled run time runs the plain declaration, at a top-level and at a dotted call, where its checker typed the generic instance (R-1257; `compiler_tests/XXXStaticArgsPlainBesideGenericCompiled`, `XXXDottedStaticArgsPlainBesideGenericCompiled`); walk runs the plain functional method at a call of a functional method that writes static arguments (R-1290); walk's dotted call does not read a method's own `where` clause there (R-1313); and a walk top-level call that writes a static argument reads the declarations' bounds only between instances of equal domain, choosing the instance whose bounds they meet, else the one declared inside the other (`OverloadedFunction.Factory.make`, `boundsHold`, `declaredStrictlyInside`; `tests/GenericWrittenBoundsTopLevelWalk.fss`), and runs a lone declaration's instance outside its bound, as `g[\Boolean\](true)` for `g[\T extends String\](x: T)` (R-470); the library relies on that at a tuple type (`Library/Set.fss:86`, `:110`; `tests/ReflectTest.fss:175`), which no tuple type meets. Limits: run with one plain and one generic declaration at a type argument only; not with a `nat` argument, with generic declarations of several kinds beside a plain one, or under `FORTRESS_LIBRARY=one`. Evidence, observed in runs at `0920e46a3b`: compiled, `s: String = f[\ZZ32\](n)` beside `f[\T\](x: T): Any` is refused, 'Right-hand side has type Any', as is the same binding of `Ob.m[\ZZ32\](n)`; walk prints 'generic' at the top-level call; compiled, both forms print 'plain'; the specification read; walk's bounds observed in its tests. Detail: `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)" and "4. The programs and their output"; walk's bounds, `compile-ladder/rung-walk-overloading-names/REPORT.md`, "4. R-1358's trace"; at a top-level call, `compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row", and its `SKEPTIC.md`, "Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-12-11 05:04Z · rewritten · from `explorations/compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row" · by climb batch 40b gather: climb batch 40b rung W1's record, its skeptic's correction 1bbaa9a13d: R-1386 fixed, R-470's lone declaration (cites [S16])

Report sections that the entry cites: [S84] `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)"; [S85] `compile-ladder/rung-walk-overloading-names/REPORT.md`, "4. R-1358's trace"; [S16] `compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row"; [S83] `SKEPTIC.md`, "Findings and fixes".

## F-436, changed

- Size: at the base 1384 characters; at the landing 1297 characters; now 1297 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-436 **The code generator's bridges at a narrower return type: a narrowing, override or tuple-joining bridge to a declaration of the type's own forwards to it at the type's own static parameters, and an object's class answers at each inherited dotted method's or getter's descriptor whose return type a declaration of the same name and parameter types narrows.** Compiled path, either library (`compiler/codegen/CodeGen.java`: `generateForwardingFor`, `narrowingBridges`). Limits: the object pass (`narrowingBridges`) leaves out generic methods, whose finders every class but a payload object's gets from `laterSupertraitBridges` for each supertrait whose class it does not extend (F-455), functional methods, payload objects (the number objects, and `FlatString`, R-1357) and pairs whose types name a static parameter. Tests: `compiler_tests/NarrowingBridgeTargetParameterName.test`, `OwnDeclarationBridgeParameterName.test`, `NarrowingBridgeInheritedNotFirst.test`, `one_library_tests/OneLibraryRunOpenRangeSubscript.test`. Detail: `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why"; the later supertraits' bridges, `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why"; the override and tuple-joining bridges, `compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md`, "Findings", item 1, and "Fixes and corrections".

Now:

- F-436 **The code generator's bridges at a narrower return type: a narrowing, override or tuple-joining bridge to a declaration of the type's own forwards to it at the type's own static parameters, and an object's class answers at each inherited dotted method's or getter's descriptor whose return type a declaration of the same name and parameter types narrows.** Compiled path, either library (`compiler/codegen/CodeGen.java`: `generateForwardingFor`, `narrowingBridges`). Limits: the object pass (`narrowingBridges`) leaves out generic methods, whose finders every class gets from `laterSupertraitBridges` for each supertrait whose class it does not extend (F-455), functional methods and pairs whose types name a static parameter. Tests: `compiler_tests/NarrowingBridgeTargetParameterName.test`, `OwnDeclarationBridgeParameterName.test`, `NarrowingBridgeInheritedNotFirst.test`, `one_library_tests/OneLibraryRunOpenRangeSubscript.test`. Detail: `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why"; the later supertraits' bridges, `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why"; the override and tuple-joining bridges, `compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md`, "Findings", item 1, and "Fixes and corrections".

History blocks of the range:

- Written by the gather: 2026-12-11 04:58Z · rewritten · from `explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "R-1357, a payload object's bridges" · by climb batch 40b gather: climb batch 40b rung D's record: a payload object's class writes its supertraits' bridges (R-1357 fixed) (cites [S86])

Report sections that the entry cites: [S87] `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why"; [S88] `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why"; [S89] `compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md`, "Findings".

## F-443, changed

- Size: at the base 3277 characters; at the landing 3032 characters; now 3091 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-443 **Against the one library, a program on the compiled path can die at run time, give another value, or be refused by the checker, where walk runs it.** A run dies at: a `String` read through `Indexed[\Char,ZZ32\]`, at `indices` (R-1357); `tests/StrictEquivalenceRuleWalk.fss`, at a pair of numerals' `=` (R-1380); and `AnyList`'s `||` of two lists of different element types, where walk answers one list of both lists' elements (R-1430). A generic call at a tuple parameter `(T, T)` with a `ZZ32` and a `ZZ64` element, as `tupS((z, w))` for `tupS[\T\](p: (T, T))`, runs with the `ZZ32` element unconverted, where walk gives `ZZ64` for both (R-1379). A call that opens a value to its size has limits of its own (F-456, the compiled call at an opened size). The checker refuses: a `List`'s or a `PureList`'s open-range subscript `l[#]`, typed at `Indexed`'s (R-1273, R-1159), where a string's `s[2:]` runs, and a `List`'s range subscript `l[1#2]` (R-1283); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); a numeral at a parameter whose trait type the numeral's default extends, as `AnyIntegral`, beside a declaration that a coercion reaches (R-1277; F-366, a numeral at a call); `truncate(-2.5)`, an ambiguous call between `RR64`'s and `QQ`'s, where walk answers -2 (R-1396); a numerals' array literal as a call's argument at a parameter of a wider element type, as `sumA([1 2 3])` for `sumA(a: RR64[3])` (R-1378); a call that leaves unfixed a type parameter whose bound names itself, as `emptyOf()`, which walk leaves open and runs, and which reading holds is the curator's to decide (R-1432); and, under both libraries, the order on pairs whose elements at one position are numerals of two defaults, as `(1,2) < (1,2.5)` (R-1380). A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time; no program shows it (R-995). Before `main` had its `FORTRESS_LIBRARY=one` selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it; so a fix of one wall can expose another behind it. Evidence: observed in runs, at each row's reproducer where it has one, R-1378 to R-1380 at step 7 of climb batch 39b's gate, R-1396 at step 7 of climb batch 39c's gate, and R-1430 and R-1432 at step 7 of climb batch 40's gate; R-1283 has none, and no program shows R-995; the rehearsal observed in its scratch tree. Detail: `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list", for the walls that the gate's step 7 met; R-1378 to R-1380, `compile-ladder/climb-batch-39b/RECORD.md`, "The merged-diff review's corrections"; R-1396, `compile-ladder/climb-batch-39c/RECORD.md`, "The merged-diff review's corrections"; R-1430 and R-1432, `compile-ladder/climb-batch-40/RECORD.md`, "The merged-diff review's corrections"; the rehearsal's walls, `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

Now:

- F-443 **Against the one library, a program on the compiled path can die at run time, give another value, or be refused by the checker, where walk runs it.** A run dies at: `tests/ExportAlignedMembersWalk.fss`, with `java.lang.IndexOutOfBoundsException`, not traced (R-1442); `AnyList`'s `||` of two lists of different element types, where walk answers one list of both lists' elements (R-1430); and `m[:] := n` on two matrices of one shape, whose bounds compare unequal compiled, 'Can't assign indexed with bounds ([0,1] BY [0,1]) to differently-sized subarray ([0,1] BY [0,1])' (R-1435; its cause, F-490, the dispatch through a later supertrait). A call that opens a value to its size has limits of its own (F-456, the compiled call at an opened size). The checker refuses: a `List`'s or a `PureList`'s open-range subscript `l[#]`, typed at `Indexed`'s (R-1273, R-1159), where a string's `s[2:]` runs, and a `List`'s range subscript `l[1#2]` (R-1283); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); a numeral at a parameter whose trait type the numeral's default extends, as `AnyIntegral`, beside a declaration that a coercion reaches (R-1277; F-366, a numeral at a call); a call that leaves unfixed a type parameter whose bound names itself, as `emptyOf()`, which walk leaves open and runs, and which reading holds is the curator's to decide (R-1432). The checker accepts a numerals' array literal as a call's argument at a parameter of a wider element type, as `sumA([1 2 3])` for `sumA(a: RR64[3])`, and the code generator stops at the literal (R-1245). A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time; no program shows it (R-995). Before `main` had its `FORTRESS_LIBRARY=one` selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it; so a fix of one wall can expose another behind it. Evidence: observed in runs, at each row's reproducer where it has one, R-1430 and R-1432 at step 7 of climb batch 40's gate, R-1435 at decision D's probe `compile-ladder/plan-40/decision-d/probes/WholeAssign2D.fss` once R-1300 was fixed, and R-1442 in the compiled suite's run of climb batch 40b's rung N; R-1283 has none, and no program shows R-995; the rehearsal observed in its scratch tree. Detail: `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list", for the walls that the gate's step 7 met; R-1442, `compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "Suites, demos and the compiled suite"; R-1430 and R-1432, `compile-ladder/climb-batch-40/RECORD.md`, "The merged-diff review's corrections"; the rehearsal's walls, `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

History blocks of the range:

- Written by the gather: 2026-12-11 04:58Z · rewritten · from `explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "R-1426, then R-1300 (fork D1)" · by climb batch 40b gather: climb batch 40b rung D's record: a String through Indexed runs (R-1357 fixed); the matrices' bounds unequal, the next wall of m[:] := n (R-1435) (cites [S21])
- Written by the gather: 2026-12-11 05:02Z · rewritten · from `explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "What changed and why" · by climb batch 40b gather: climb batch 40b rung N's record: R-1380, R-1379, R-1378 and R-1396 fixed against the one library; R-1442 added (cites [S12])
- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · rewritten · from `explorations/compile-ladder/plan-41/probes/r1435/REPORT.md`, "For FACTS" · commit `9bdc321f7` · by record correction of 2026-12-11: R-1435 traced (cites [S90])

Report sections that the entry cites: [S91] `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list"; [S92] `compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "Suites, demos and the compiled suite"; [S93] `compile-ladder/climb-batch-40/RECORD.md`, "The merged-diff review's corrections"; [S94] `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met".

## F-448, changed

- Size: at the base 2409 characters; at the landing 2993 characters; now 2993 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-448 **Against the one library, the compiled checker types an array literal of numerals, alone or beside typed elements, at its expected array type's element type where one reaches it, else at the type at which its elements meet.** So `[k 2 3]` for `k: ZZ32` is a `ZZ32` literal with or without a declared type, and `g: RR64[3] = [0 1 3]` and `q: QQ[2] = [0.5 1.5]` are accepted, as walk binds them. Where no type reaches, its numerals and typed elements meet by the rule of a join (F-380, a numeral converted where it stands). As a tuple's element at a tuple type that names an array type, as `t: (RR64[2], ZZ32) = ([1 2], 3)`, the literal is accepted too (`one_library_tests/OneLibraryNumeralArrayInTuple`, a test that runs the checker only). One with a negated numeral, as `[-1 2 3]`, passes the checker of `fortress compile`, and of `fortress typecheck` too (F-339, the fold before the checker). Limits: a numerals' literal as a call's argument at a parameter of a wider element type is refused, as `sumA([1 2 3])` for `sumA(a: RR64[3])`, which walk builds at `RR64` (R-1378); and the checker reads a literal's written static arguments as the array type's whole list, so it refuses a literal that writes its element type alone, as `[[\RR64\] 1 2 3]`, which P-185, the curator's rule on a literal's static arguments, accepts (R-1410). The code generator has no case for an array literal, so these literals are typechecked only (R-1245). Source, read in the code: `scala_src/typechecker/impls/Misc.scala`, `numeralAt` and the array literal's cases; `impls/Functionals.scala`, `numeralMeeting`. Evidence: observed in tests, and the negated numeral in the numerals audit's runs. Tests, each of the checker only: `one_library_tests/OneLibraryNumeralArrayLiteral`, `NumeralArrayLiteralWiderElement`, `NumeralArrayLiteralMixedElement`, `OneLibraryNumeralArrayInTuple`, and the expected failure `XXXArrayLiteralElementTypeArgChecker`, which holds the refusal of the element type alone. Detail: `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why", item 2; the expected type and the meeting rule, `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why"; the negated numeral, `reviews/numeral-places-audit-2026-12-08.md`, "Departures by row"; the written static arguments, `compile-ladder/rung-walk-rules-triage/REPORT.md`, "9. Defects measured, each with its home".

Now:

- F-448 **Against the one library, the compiled checker types an array literal of numerals, alone or beside typed elements, at its expected array type's element type where one reaches it, else at the type at which its elements meet.** So `[k 2 3]` for `k: ZZ32` is a `ZZ32` literal with or without a declared type, and `g: RR64[3] = [0 1 3]` and `q: QQ[2] = [0.5 1.5]` are accepted, as walk binds them. Where no type reaches, its numerals and typed elements meet by the rule of a join (F-380, a numeral converted where it stands). As a tuple's element at a tuple type that names an array type, as `t: (RR64[2], ZZ32) = ([1 2], 3)`, the literal is accepted too (`one_library_tests/OneLibraryNumeralArrayInTuple`, a test that runs the checker only). One with a negated numeral, as `[-1 2 3]`, passes the checker of `fortress compile`, and of `fortress typecheck` too (F-339, the fold before the checker). A numerals' literal as a call's argument at a parameter of a wider element type is placed at its element type, as `sumA([1 2 3])` for `sumA(a: RR64[3])` (`one_library_tests/ArrayLiteralArgumentWiderElement`). At a place whose declared type is an array type, each element converts into the element type and the literal has the place's type, as `m: RR64[2] = [k 2.5]` (`ArrayLiteralTypedPlaceElements`). The checker reads a literal's written static arguments as P-185, the curator's rule on a literal's static arguments, gives them: one argument as the element type, `[[\RR64\] 1 2 3]`, or the array type's whole list matched against lower bounds 0 and the counted sizes, refusing a list that does not match, 'The static arguments of an array literal give axis 0 the size 4, where the literal has 3 elements there.' (`ArrayLiteralElementTypeArgChecker`, `ArrayLiteralWholeStaticArgList`, `XXXArrayLiteralWholeStaticArgListRefused`). The code generator has no case for an array literal, so these literals are typechecked only (R-1245). Source, read in the code: `scala_src/typechecker/impls/Misc.scala`, `numeralAt` and the array literal's cases; `impls/Functionals.scala`, `numeralMeeting`. Evidence: observed in tests, and the negated numeral in the numerals audit's runs. Tests, each of the checker only: `one_library_tests/OneLibraryNumeralArrayLiteral`, `NumeralArrayLiteralWiderElement`, `NumeralArrayLiteralMixedElement`, `OneLibraryNumeralArrayInTuple`, `ArrayLiteralElementTypeArgChecker`, `ArrayLiteralWholeStaticArgList`, `XXXArrayLiteralWholeStaticArgListRefused`, `ArrayLiteralArgumentWiderElement`, `ArrayLiteralTypedPlaceElements`. Detail: `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why", item 2; the expected type and the meeting rule, `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why"; the negated numeral, `reviews/numeral-places-audit-2026-12-08.md`, "Departures by row"; the argument, the typed place and the written static arguments, `compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-11 05:02Z · rewritten · from `explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "What changed and why" · by climb batch 40b gather: climb batch 40b rung N's record: R-1378, R-1416 and R-1410 fixed (P-185's checker half) (cites [S12])

Report sections that the entry cites: [S95] `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why"; [S13] `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why"; [S96] `reviews/numeral-places-audit-2026-12-08.md`, "Departures by row"; [S12] `compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "What changed and why".

## F-450, changed

- Size: at the base 3022 characters; at the landing 2958 characters; now 2958 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-450 **C4's step and Adam, written with every array sized from the `nat` static parameters of one generic object instantiated at C4's numerals, run under walk with C4's values and check without error under the compiled checker against the one library.** The copy is a probe's, in `compile-ladder/plan-39/probes/static-hyperparameters/c4s/`, and the model's files are unchanged: it changes model lines, which by P-87 go to the curator as diffs (`c4s/*.diff`) before any is built. It declares `object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]`, made once as `Gpt[\16, 16, 4, 4, 27\]()`, with the step and Adam as its methods. Each size is one of its parameters, arithmetic on them such as `4 nEmbd` or `2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd`, a method's own size inferred from an argument (`step[\nat nb, nat np\]`), or a witness made at those sizes, such as `N[\nb nHead\]`. Under walk the loss, the gradient and the Adam state equal C4's on the same inputs to a difference of 0.0, with the weights read through a view whose shape each call writes (`MicroGptStatic`) or as nine named, typed views at static offsets (`MicroGptViews`). The checker reports no error site in the copy's vocabulary, loaders and model, where C4 has 2 sites, its loaders' `parseRow`, and stops at its model's `+`, `-` and `×` between arrays without sizes (F-58, C4's sites), and it reports errors planted at the end of `step`, `adam` and the training loop, so it reads each body to its end. Limits: the vocabulary is decision D's sized one (P-87, decision D's diff), and four more edits of the copy's vocabulary and loaders, not about sizes, are needed to reach no site; under walk a generic method's declared type that writes arithmetic on the method's own size stops where its object is made (R-1337), so the corpus keys take their size as a static argument at the call; relations between sizes, such as `nEmbd = nHead headDim`, are checked at run time, since no solver of sizes is built (R-767); a view's shape is written at its call, since a static type cannot depend on `matShape`'s run-time index. On the compiled path the vocabulary and the model compile; the loaders' import of `File` compiles (F-475), and whether anything stops a run before the step is not measured; a compiled call at a size known only at run time runs (F-456, the compiled call at an opened size). A copy whose loaders read no file reached the mask, the first matrix that the object builds; whether a run passes the mask is not measured; a matrix that the library builds loads (F-453, the library's matrices with the verifier on). Observed in runs at code equal to `690f0eaa69`, with no test: `c4s/walk.sh` on `MicroGptStaticQuick` and `MicroGptViewsQuick`, 17 of 17 checks each against C4, and F-58's count command with the folder's `sites.py`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "3. C4's step in this route" and "4. The curator's addition: the nine weights as named, typed views".

Now:

- F-450 **C4's step and Adam, written with every array sized from the `nat` static parameters of one generic object instantiated at C4's numerals, run under walk with C4's values and check without error under the compiled checker against the one library.** The copy is a probe's, in `compile-ladder/plan-39/probes/static-hyperparameters/c4s/`; C4 itself carries decision D's sized form (F-58), whose views are a chain (`view`, `next`), its Adam a top-level function and its training loop `Gpt`'s method `train`. It declares `object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]`, made once as `Gpt[\16, 16, 4, 4, 27\]()`, with the step and Adam as its methods. Each size is one of its parameters, arithmetic on them such as `4 nEmbd` or `2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd`, a method's own size inferred from an argument (`step[\nat nb, nat np\]`), or a witness made at those sizes, such as `N[\nb nHead\]`. Under walk the loss, the gradient and the Adam state equal C4's on the same inputs to a difference of 0.0, with the weights read through a view whose shape each call writes (`MicroGptStatic`) or as nine named, typed views at static offsets (`MicroGptViews`). The checker reports no error site in the copy's vocabulary, loaders and model, as C4 in decision D's form has none (F-58), and it reports errors planted at the end of `step`, `adam` and the training loop, so it reads each body to its end. Limits: the vocabulary is decision D's sized one (P-87, decision D's diff), and four more edits of the copy's vocabulary and loaders, not about sizes, are needed to reach no site; under walk a generic method's declared type that writes arithmetic on the method's own size stops where its object is made (R-1337), so the corpus keys take their size as a static argument at the call; relations between sizes, such as `nEmbd = nHead headDim`, are checked at run time, since no solver of sizes is built (R-767); a view's shape is written at its call, since a static type cannot depend on `matShape`'s run-time index. On the compiled path the vocabulary and the model compile; the loaders' import of `File` compiles (F-475), and whether anything stops a run before the step is not measured; a compiled call at a size known only at run time runs (F-456, the compiled call at an opened size). A copy whose loaders read no file reached the mask, the first matrix that the object builds; whether a run passes the mask is not measured; a matrix that the library builds loads (F-453, the library's matrices with the verifier on). Observed in runs at code equal to `690f0eaa69`, with no test: `c4s/walk.sh` on `MicroGptStaticQuick` and `MicroGptViewsQuick`, 17 of 17 checks each against C4, and F-58's count command with the folder's `sites.py`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "3. C4's step in this route" and "4. The curator's addition: the nine weights as named, typed views".

History blocks of the range:

- Written by the gather: 2026-12-11 05:09Z · rewritten · from `explorations/compile-ladder/rung-model-sized-types/REPORT.md`, "The runs, before and after" · by climb batch 40b gather: climb batch 40b rung Z's record: C4 carries decision D's sized form (cites [S9])

Report sections that the entry cites: [S97] `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "3. C4's step in this route".

## F-453, changed

- Size: at the base 1496 characters; at the landing 1964 characters; now 1964 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-453 **A compiled dispatch method's arm for a member whose one parameter is a tuple tests and passes the tuple as the dispatch method takes it.** `OverloadSet.generateCall` reads the number of the dispatch method's JVM parameters from its descriptor. Where it is one, the arm tests the argument against the whole tuple type and casts it, then passes the tuple's elements, one JVM parameter each, to the member's method, as a compiled method takes a parameter of a declared tuple type (F-378); where the dispatch method takes the elements, because a member at a tuple type is the principal, the arm tests each at the dispatch method's argument locals (`OverloadSet.pushTupleElements`). The arm calls the member at its elements' descriptor, for which the one library's matrices define a method (F-378, a method at a tuple's elements; `one_library_tests/OneLibraryRunMatrixRead`). Limits: members of one parameter and a tuple of two elements or more; a generic member's arm dies at the call, in either form (R-1353). A choice it settles: an object's method overloaded at a pair beside another type, and the library's matrices and rank-3 arrays, load with the verifier on; R-1054's workaround of two names is not needed. Tests: `compiler_tests/OverloadedMethodTupleParameterCompiled`, `one_library_tests/OneLibraryRunMatrixSizes`, `one_library_tests/OneLibraryRunRankThreeArray`, `other_compiler_tests/toops`. Detail: `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why".

Now:

- F-453 **A compiled dispatch method's arm for a member whose one parameter is a tuple tests and passes the tuple as the dispatch method takes it.** `OverloadSet.generateCall` reads the number of the dispatch method's JVM parameters from its descriptor. Where it is one, the arm tests the argument against the whole tuple type and casts it, then passes the tuple's elements, one JVM parameter each, to the member's method, as a compiled method takes a parameter of a declared tuple type (F-378); where the dispatch method takes the elements, because a member at a tuple type is the principal, the arm tests each at the dispatch method's argument locals (`OverloadSet.pushTupleElements`). The arm calls the member at its elements' descriptor, for which the one library's matrices define a method (F-378, a method at a tuple's elements; `one_library_tests/OneLibraryRunMatrixRead`). Limits: members of one parameter and a tuple of two elements or more. A generic member's arm casts the member's closure to the arrow of the tuple's arity and passes the elements, read through `AnyTuple⟦n⟧`'s untyped getters where the dispatch method takes the tuple as one value (`OverloadSet.pushUntypedTupleElements`; `compiler_tests/DispatchGenericTupleArm`); where a type parameter types both elements, it applies only to elements of one run-time type (R-1437). A choice it settles: an object's method overloaded at a pair beside another type, and the library's matrices and rank-3 arrays, load with the verifier on; R-1054's workaround of two names is not needed. Tests: `compiler_tests/OverloadedMethodTupleParameterCompiled`, `DispatchGenericTupleArm`, `one_library_tests/OneLibraryRunMatrixSizes`, `one_library_tests/OneLibraryRunRankThreeArray`, `other_compiler_tests/toops`. Detail: `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why"; the generic arm, `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "R-1353, a generic arm at a pair".

History blocks of the range:

- Written by the gather: 2026-12-11 04:58Z · rewritten · from `explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "R-1353, a generic arm at a pair" · by climb batch 40b gather: climb batch 40b rung D's record: a generic member's arm passes the pair's elements (R-1353 fixed); its skeptic's R-1437 (cites [S98])

Report sections that the entry cites: [S78] `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why"; [S98] `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "R-1353, a generic arm at a pair".

## F-455, changed

- Size: at the base 2881 characters; at the landing 3447 characters; now 3669 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-455 **A compiled class holds the bridges of each of its supertraits, the first or a later one, and a dotted call of an inherited generic method calls the finder by the declaration's own name.** A trait's or object's class extends its first supertrait's class and, for every other supertrait, forwards the declared methods (`dumpMethodChaining`) and writes the generic narrowing finders, the tuple-joining bridges and the plain narrowing bridges (`narrowsReturnType`; `one_library_tests/OneLibraryRunWholeVectorAssign`) that the supertrait's class holds (`laterSupertraitBridges`, `compiler/codegen/CodeGen.java`), to the lowest declaration below with the same parameter types and, for a generic one, the same bounds on its static parameters at the type's instance (P-45: declarations whose bounds differ overload each other), so a call through any supertrait finds the declaration that the type provides (`Specification/basic/traits.tex:583-592`). A call of an inherited generic method names its finder as the declaration does (`genericMethodFinderName`), and an override reached through a later supertrait is bridged at its own instance (`overrideBridges`). Where two candidates tie, neither return type below the other, the bridge goes to the first by its declaration's place, file then line then column, as the checker takes a tie's candidates (F-408). By reading the code, a type that the Meet Rule for dotted methods accepts has no such tie, since it provides a declaration at the meet whose return type lies below both; so the one library's ranges of rank 2 and 3 keep none (F-89, their own `every` and `atMost`). Limits: a payload object's class (the number objects, and under the one library `Boolean`, `Char` and `FlatString`) gets none of these bridges (R-1357); a declaration whose return type is not below the inherited one's is not bridged to where it is the only candidate. The test of the tie, `compiler_tests/BridgeTieByPlaceCompiled`, runs a program that breaks the Meet Rule for dotted methods and passes only while the checker accepts it (R-1382). Tests: `compiler_tests/GenericNarrowThroughLaterSupertrait.test`, `TupleBridgeThroughLaterSupertrait.test`, `InheritedGenericMethodCalledByName.test`, `OverrideBridgeInheritedTarget.test`, `other_compiler_tests/GenMet567.test` (the bounds), `one_library_tests/OneLibraryRunArrayMapThroughArray.test`, `OneLibraryRunAssertMessage.test`, `OneLibraryRunVectorSum.test`, `OneLibraryRunWholeVectorAssign.test`, `compiler_tests/BridgeTieByPlaceCompiled.test`. Detail: `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why"; the tie's order, `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-996: a bridge's candidates in their declarations' places"; the test, `reviews/batch-39c-review.md`, "`compiler_tests/BridgeTieByPlaceCompiled`, judged against P-102, P-103 and P-180".

Now:

- F-455 **A compiled class holds the bridges of each of its supertraits, the first or a later one, and a dotted call of an inherited generic method calls the finder by the declaration's own name.** A trait's or object's class extends its first supertrait's class and, for every other supertrait, forwards the declared methods (`dumpMethodChaining`) and writes the generic narrowing finders, the tuple-joining bridges and the plain narrowing bridges (`narrowsReturnType`; `one_library_tests/OneLibraryRunWholeVectorAssign`) that the supertrait's class holds (`laterSupertraitBridges`, `compiler/codegen/CodeGen.java`), to the lowest declaration below with the same parameter types and, for a generic one, the same bounds on its static parameters at the type's instance (P-45: declarations whose bounds differ overload each other), so a call through any supertrait finds the declaration that the type provides (`Specification/basic/traits.tex:583-592`). That holds at a declaration's own parameter types: among overloads at different parameter types, the class writes no dispatch for one that comes through a later supertrait (F-490, the dispatch through a later supertrait). A call of an inherited generic method names its finder as the declaration does (`genericMethodFinderName`), and an override reached through a later supertrait is bridged at its own instance (`overrideBridges`). Where two candidates tie, neither return type below the other, the bridge goes to the first by its declaration's place, file then line then column, as the checker takes a tie's candidates (F-408). By reading the code, a type that the Meet Rule for dotted methods accepts has no such tie, also at a dotted method whose one parameter has a tuple type, since it provides a declaration at the meet whose return type lies below both; so the one library's ranges of rank 2 and 3 keep none (F-89, their own `every` and `atMost`). A payload object's class (the number objects, `FlatString`, and under the one library `Boolean` and `Char`), whose class extends its payload class and so inherits no supertrait's bridges, writes them for every supertrait: the object pass writes `laterSupertraitBridges` and `tupleElementsMethods` with no first supertrait, and `narrowingBridges` (`one_library_tests/OneLibraryRunStringIndicesThroughIndexed`). Limits: a declaration whose return type is not below the inherited one's is not bridged to where it is the only candidate. The checker refuses such a program (`compiler_tests/XXXMeetRuleDottedTupleParamRefused`), so no valid program reaches a tie, and the tie's choice has no test; the place order itself is tested where it orders a type's narrowing bridges and a call's finder (`NarrowingBridgeOrderJUTest`, `GenericFinderOrderJUTest`; F-354). Tests: `compiler_tests/GenericNarrowThroughLaterSupertrait.test`, `TupleBridgeThroughLaterSupertrait.test`, `InheritedGenericMethodCalledByName.test`, `OverrideBridgeInheritedTarget.test`, `other_compiler_tests/GenMet567.test` (the bounds), `one_library_tests/OneLibraryRunArrayMapThroughArray.test`, `OneLibraryRunAssertMessage.test`, `OneLibraryRunVectorSum.test`, `OneLibraryRunWholeVectorAssign.test`, `OneLibraryRunStringIndicesThroughIndexed.test`. Detail: `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why"; the payload object's bridges, `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "R-1357, a payload object's bridges"; the tie's order, `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-996: a bridge's candidates in their declarations' places"; the tie's test refused, `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1382".

History blocks of the range:

- Written by the gather: 2026-12-11 04:58Z · rewritten · from `explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "R-1357, a payload object's bridges" · by climb batch 40b gather: climb batch 40b rung D's record: its fact on a payload object's bridges folded here, F-455's subject, in place of a new entry (R-1357 fixed) (cites [S86])
- Written by the gather: 2026-12-11 05:00Z · rewritten · from `explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1382" · by climb batch 40b gather: climb batch 40b rung C's record: the Meet Rule for dotted methods refuses the tie's program (R-1382 fixed), its test gone (cites [S18])
- Written by climb batch 40b's review: 2026-12-11 06:31Z · rewritten · by climb batch 40b's review: rung D's NarrowingBridgeOrderJUTest and GenericFinderOrderJUTest test the place order on the merged code; only the tie's choice, which no valid program reaches, has no test
- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · rewritten · from `explorations/compile-ladder/plan-41/probes/r1435/REPORT.md`, "For FACTS" · commit `9bdc321f7` · by record correction of 2026-12-11: the R-1435 probe names the reader of this entry who would expect overloads dispatched too (cites [S90])

Report sections that the entry cites: [S88] `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why"; [S86] `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "R-1357, a payload object's bridges"; [S99] `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-996: a bridge's candidates in their declarations' places"; [S18] `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1382".

## F-456, changed

- Size: at the base 2230 characters; at the landing 2230 characters; now 3227 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-456 **A compiled call that opens a value to its size instantiates the called function when the call runs, at the size read off the value.** Compiled path, both libraries. Where the checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size (F-270) at a call, the code generator loads the callee's template at run time through `RTHelpers.loadClosureClass`, as a dispatch method's generic arm does, with the opened size's descriptor read off the argument that carries it and every other static argument's descriptor pushed, a static parameter of the enclosing generic's through the class loader's `CONST.RTTI` (`CodeGen.openedSizeCall`, `MethodInstantiater.RTTI_METHOD`); at the call no class name holds the opened size, and a type that names it is written at its nearest supertype that names none. So `array[\E\](n)` at a size computed at run time, which passes `reflect(n)` to a generic of rank 1 to 3, runs, and so do a list that grows and the ten programs of the compile ladder that stopped at load at such a size, as `V01Vec` and `V20Heads`, observed once at `ac5c0f3140`; at a tuple element type, `array[\(ZZ32,String)\](m)` runs (F-477, the run time's names of tuples; `one_library_tests/OneLibraryRunOpenedSizeTupleElement`). Limits, shown by runs: a value that the call returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369); the checker refuses such a call as a juxtaposition operand (R-1370). Limits (read in the code): an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter keeps the callee's class named by the opened size, and dies at load; no table caches the instance between calls (cost not measured). The choice a later worker would get wrong: a static argument of the enclosing generic has no RTTI class of its own name (`E$RTTIc` does not exist); push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites. Tests: `compiler_tests/NatOpenRun`, `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`. Detail: `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why", R-1173, and "The ladder".

Now:

- F-456 **A compiled call that opens a value to its size instantiates the called function when the call runs, at the size read off the value.** Compiled path, both libraries. Where the checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size (F-270) at a call, the code generator loads the callee's template at run time through `RTHelpers.loadClosureClass`, as a dispatch method's generic arm does, with the opened size's descriptor read off the argument that carries it and every other static argument's descriptor pushed, a static parameter of the enclosing generic's through the class loader's `CONST.RTTI` (`CodeGen.openedSizeCall`, `MethodInstantiater.RTTI_METHOD`); at the call no class name holds the opened size, and a type that names it is written at its nearest supertype that names none. So `array[\E\](n)` at a size computed at run time, which passes `reflect(n)` to a generic of rank 1 to 3, runs, and so do a list that grows and the ten programs of the compile ladder that stopped at load at such a size, as `V01Vec` and `V20Heads`, observed once at `ac5c0f3140`; at a tuple element type, `array[\(ZZ32,String)\](m)` runs (F-477, the run time's names of tuples; `one_library_tests/OneLibraryRunOpenedSizeTupleElement`). Limits, shown by runs: a value that the call returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369); the checker refuses such a call as a juxtaposition operand (R-1370). Limits (read in the code): an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter keeps the callee's class named by the opened size, and dies at load. The call makes its instance table, a `BAlongTree`, afresh at the call itself (`CodeGen.openedSizeCall`, `CodeGen.java:9795-9797`), where the code generator's two other sites of such a table keep it in a static field, so every call misses and instantiates its callee through `RTHelpers.loadClosureClass`'s slow path: a class name mangled by regular expressions, then the class loader's lock and a linear search of the names that it has loaded (`InstantiatingClassloader.java:110`, `:261`). In microGPT's compiled step, C4's row views' `[:] :=` make about 240 such calls a step, through `Array1`'s `opr[r: Range[\ZZ32\]]` (`Library/FortressLibrary.fss:2712-2717`), and a class-path shadow that kept a table between calls took 21 % off C4's step at one thread and 14 % at four, and nothing off C5's, which makes about 3; one session of three pairs on a scratch tree under load (F-489, the compiled step's split). The table made at each call is the code generator's gap (R-1460). The choice a later worker would get wrong: a static argument of the enclosing generic has no RTTI class of its own name (`E$RTTIc` does not exist); push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites. Tests: `compiler_tests/NatOpenRun`, `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`. Detail: `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why", R-1173, and "The ladder"; the table's cost, `perf-probes/microgpt-compiled/REPORT.md`, "5. The lookup defect".

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · rewritten · from `explorations/perf-probes/microgpt-compiled/REPORT.md`, "5. The lookup defect" · from `explorations/perf-probes/microgpt-compiled/REPORT.md`, "For FACTS" · commit `18b1306da` · by record correction of 2026-12-11: "no table caches the instance between calls (cost not measured)" now measured: a fresh table at each call, 21 % of C4's compiled step (cites [S100], [S101])

Report sections that the entry cites: [S102] `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why"; [S100] `perf-probes/microgpt-compiled/REPORT.md`, "5. The lookup defect".

## F-474, changed

- Size: at the base 1325 characters; at the landing 1531 characters; now 2854 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-474 **A generic functional method of a generic trait or object compiles as a template over the type's static parameters followed by its own, and a call names it at the receiver's instance of the type's.** Compiled path. The method's top-level wrapper class (`CodeGen.functionalMethodWrapper`) is generic in the type's static parameters and then the method's, as the method's schema lists them; `forFunctionalRef` and `forFnRef` prepend the receiver's static arguments where the call gives fewer than the schema's (`receiverOfTemplate`, `templateStaticArgs`), and keep a call's arguments that are already the schema's every one. So an object's own method (`glue[\nat e\](self, b: Bx[\r,e\])` in `object Bx[\nat p, nat r\]`), a generic trait's method inherited by an object and an override of one in a generic subtrait each run. Not reached: a generic functional method with self not first in a plain trait (R-594); one overloaded beside a plain one (R-724). Under walk, such a call that writes the method's own static argument, `glue[\4\](a, b)`, stops (R-1423). Tests: `compiler_tests/GenericObjectFunctionalMethodCompiled`, `GenericTraitGenericFunctionalMethod` (and its `Link` test), `GenericTraitFunctionalMethodOverride`. Detail: `compile-ladder/rung-compiled-generic-functional/REPORT.md`, "1. What changed and why".

Now:

- F-474 **A generic functional method of a generic trait or object compiles as a template over the type's static parameters followed by its own, and a call names it at the receiver's instance of the type's.** Compiled path. The method's top-level wrapper class (`CodeGen.functionalMethodWrapper`) is generic in the type's static parameters and then the method's, as the method's schema lists them; `forFunctionalRef` and `forFnRef` prepend the receiver's static arguments where the call gives fewer than the schema's (`receiverOfTemplate`, `templateStaticArgs`), and keep a call's arguments that are already the schema's every one. So an object's own method (`glue[\nat e\](self, b: Bx[\r,e\])` in `object Bx[\nat p, nat r\]`), a generic trait's method inherited by an object and an override of one in a generic subtrait each run. Not reached: a generic functional method with self not first in a plain trait (R-594); one overloaded beside a plain one (R-724). Where a call's own static argument names one of the type's static parameters, as C5's `a v` in `Gpt.step`, `Blocks`' `juxtaposition[\nat e\]` at `e := c` beside `Blocks`' own `c`, the compiled checker drops the call's one overloading: `STypesUtil.isDynamicallyApplicable` substitutes the method's own static arguments and then the type's, by name, so the second substitution replaces the first's argument (`scala_src/useful/STypesUtil.scala:1193-1204`). The call then names a template of the calling component at its own argument only, and dies 'Unable to read serialized data for' it, within one component as across components, on both libraries (R-1436). In the other direction, where a receiver's static argument names one of the method's own static parameters, the checker refuses the call, '… is not applicable to an argument of type …', where walk runs it (R-1458; the probe's `XXX` test, `compile-ladder/plan-41/probes/r1436/REPORT.md`, "5. The sibling: a receiver's argument named as the method's own parameter"). Under walk, such a call that writes the method's own static argument runs where the method is the only declaration of its name, `glue[\4\](a, b)` giving 3 (`OverloadedFunction.ownArgsInstance`; `tests/GenericObjectFunctionalMethodStaticArgWalk.fss`), and stops beside a top-level function of its name (R-1445). Tests: `compiler_tests/GenericObjectFunctionalMethodCompiled`, `GenericTraitGenericFunctionalMethod` (and its `Link` test), `GenericTraitFunctionalMethodOverride`. The two captures observed in runs of `compile-ladder/plan-41/probes/r1436/BxSameCap.fss` and `XXXGenericFunctionalMethodReceiverArgOwnName.fss` on `f3a61e53ab`, walk printing the values; the substitution read in the code. Detail: `compile-ladder/rung-compiled-generic-functional/REPORT.md`, "1. What changed and why"; the captures, `compile-ladder/plan-41/probes/r1436/REPORT.md`, "2. The cause".

History blocks of the range:

- Written by the gather: 2026-12-11 05:04Z · rewritten · from `explorations/compile-ladder/rung-walk-overloading-getters/SKEPTIC.md`, "Findings and fixes" · by climb batch 40b gather: climb batch 40b rung W1's record: R-1423 fixed; its skeptic's R-1445 (cites [S103])
- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · rewritten · from `explorations/compile-ladder/plan-41/probes/r1436/REPORT.md`, "For FACTS" · commit `6d88d3426` · by record correction of 2026-12-11: R-1436 traced to the checker's substitution, a limit of this entry; the sibling refusal beside it (cites [S104])

Report sections that the entry cites: [S105] `compile-ladder/plan-41/probes/r1436/REPORT.md`, "5. The sibling: a receiver's argument named as the method's own parameter"; [S106] `compile-ladder/rung-compiled-generic-functional/REPORT.md`, "1. What changed and why"; [S107] `compile-ladder/plan-41/probes/r1436/REPORT.md`, "2. The cause".

## F-477, changed

- Size: at the base 1467 characters; at the landing 1282 characters; now 1282 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-477 **The compiled run time names a static argument that it forms from a run-time descriptor as the code generator names the type: a tuple `Tuple⟦…⟧`, an arrow `Arrow⟦D,R⟧`.** Compiled path, both libraries. `RTHelpers` forms a generic RTTI's class and a dispatcher's or an opened call's instance from each descriptor's `className()`, its only reader; `TupleRTTI.className()` writes `Tuple⟦…⟧`, `ArrowRTTI.className()` `Arrow⟦D,R⟧` with the domain one type, the snowman for none and a tuple for several (`NamingCzar.makeAnArrowDescriptor`), and a payload object's RTTI its payload class; `ConcreteTuple` and `AbstractArrow` stay the stems of the classes of tuple and function values (`Naming.rttiClassToBaseClass`). So `|ms|` and `seq(ms)` over a varargs array of matrices or of functions, `|_|` of a list of pairs and `array[\(ZZ32,String)\](m)` at a size computed at run time run. Limits: a dispatch that reads an RTTI at a tuple or arrow static argument dies (R-1300), and an exception in an RTTI's initialisation reaches the program as another exception (R-1426). `className()` is a static argument's name, not a class's stem: a new kind of descriptor writes the code generator's name for its type there. Evidence: observed in tests: `one_library_tests/OneLibraryRunTupleIndexedArrays`, `OneLibraryRunArrowIndexedArrays`, `OneLibraryRunOpenedSizeTupleElement`. Detail: `compile-ladder/rung-runtime-tuple-names/REPORT.md`, "1. What changed and why, row by row".

Now:

- F-477 **The compiled run time names a static argument that it forms from a run-time descriptor as the code generator names the type: a tuple `Tuple⟦…⟧`, an arrow `Arrow⟦D,R⟧`.** Compiled path, both libraries. `RTHelpers` forms a generic RTTI's class and a dispatcher's or an opened call's instance from each descriptor's `className()`, its only reader; `TupleRTTI.className()` writes `Tuple⟦…⟧`, `ArrowRTTI.className()` `Arrow⟦D,R⟧` with the domain one type, the snowman for none and a tuple for several (`NamingCzar.makeAnArrowDescriptor`), and a payload object's RTTI its payload class; `ConcreteTuple` and `AbstractArrow` stay the stems of the classes of tuple and function values (`Naming.rttiClassToBaseClass`). So `|ms|` and `seq(ms)` over a varargs array of matrices or of functions, `|_|` of a list of pairs and `array[\(ZZ32,String)\](m)` at a size computed at run time run. `className()` is a static argument's name, not a class's stem: a new kind of descriptor writes the code generator's name for its type there. Evidence: observed in tests: `one_library_tests/OneLibraryRunTupleIndexedArrays`, `OneLibraryRunArrowIndexedArrays`, `OneLibraryRunOpenedSizeTupleElement`. Detail: `compile-ladder/rung-runtime-tuple-names/REPORT.md`, "1. What changed and why, row by row".

History blocks of the range:

- Written by the gather: 2026-12-11 04:58Z · rewritten · from `explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "R-1426, then R-1300 (fork D1)" · by climb batch 40b gather: climb batch 40b rung D's record: both limits gone, R-1300 and R-1426 fixed (cites [S21])

Report sections that the entry cites: [S108] `compile-ladder/rung-runtime-tuple-names/REPORT.md`, "1. What changed and why, row by row".

## F-478, changed

- Size: at the base 1954 characters; at the landing 1966 characters; now 1966 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-478 **An operator over two arrays whose types carry no size breaks the Meet Rule beside `AdditiveGroup`'s or `MultiplicativeRing`'s functional operator of its name.** Holds for `+` and `-` (`AdditiveGroup[\X\]`) and for `×` (`TIMES`) and juxtaposition (`MultiplicativeRing[\X\]`), at `Array[\E,I\]` for any element type and index: an array type without sizes excludes neither trait, so a type can extend both and no declaration covers the meet (`Specification/advanced/overloading.tex`, "Meet Rule"; a function beside a functional method is judged by the rule for functions). Not so for an array and a number (the number pins the trait's parameter, P-157's reading), nor at `Vector`, `Matrix` and `Array3`, which exclude `AnyMultiplicativeRing`, or for `Vector`'s and `Matrix`'s own `+`. Across the library neither path refuses such a pair: not the compiled checker (R-918; F-429, the check against the implicit library), nor walk, which does not check a program's one declaration of a library operator name (F-269; R-1427). So a vocabulary that declares such an operator to clear the checker's sites passes both paths against the library on an invalid overloading; the models' arrays need their sizes in their types instead (decision D, P-87). C4's own `×` over two arrays without sizes (`explorations/run-c4/src/FlatArrays.fss:25`) is such a pair, so a repair of R-1427 or of R-918 against the library refuses C4 until C4's arrays carry their sizes in their types. Evidence: inside one component the checker refuses the shape, 'Invalid overloading of OTIMES', and walk with empty caches, 'fails the Meet Rule'; across the library both run it (`explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/`); test `ProjectFortress/tests/XXXTopLevelArrayPlusBesideAdditiveGroupWalk.fss`. Measured on `2bf480581b`. Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The declarations at unsized types, and those not made".

Now:

- F-478 **An operator over two arrays whose types carry no size breaks the Meet Rule beside `AdditiveGroup`'s or `MultiplicativeRing`'s functional operator of its name.** Holds for `+` and `-` (`AdditiveGroup[\X\]`) and for `×` (`TIMES`) and juxtaposition (`MultiplicativeRing[\X\]`), at `Array[\E,I\]` for any element type and index: an array type without sizes excludes neither trait, so a type can extend both and no declaration covers the meet (`Specification/advanced/overloading.tex`, "Meet Rule"; a function beside a functional method is judged by the rule for functions). Not so for an array and a number (the number pins the trait's parameter, P-157's reading), nor at `Vector`, `Matrix` and `Array3`, which exclude `AnyMultiplicativeRing`, or for `Vector`'s and `Matrix`'s own `+`. Across the library neither path refuses such a pair: not the compiled checker (R-918; F-429, the check against the implicit library), nor walk, which does not check a program's one declaration of a library operator name (F-269; R-1427). So a vocabulary that declares such an operator to clear the checker's sites passes both paths against the library on an invalid overloading; the models' arrays carry their sizes in their types instead (decision D, P-87). Neither C4's vocabulary nor `FlatArrays2` declares such a pair: their operators between two arrays are at `Vector`, `Matrix` and `Array3` (`explorations/run-c4/src/FlatArrays.fsi:15-21`, `explorations/apl/mg/FlatArrays2.fsi:19-25`). Evidence: inside one component the checker refuses the shape, 'Invalid overloading of OTIMES', and walk with empty caches, 'fails the Meet Rule'; across the library both run it (`explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/`); test `ProjectFortress/tests/XXXTopLevelArrayPlusBesideAdditiveGroupWalk.fss`. Measured on `2bf480581b`. Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The declarations at unsized types, and those not made".

History blocks of the range:

- Written by the gather: 2026-12-11 05:09Z · rewritten · from `explorations/compile-ladder/rung-model-sized-types/REPORT.md`, "R-1427's wait" · by climb batch 40b gather: climb batch 40b rung Z's record: decision D removed C4's and FlatArrays2's operators between unsized arrays (cites [S109])

Report sections that the entry cites: [S110] `Specification/advanced/overloading.tex`, "Meet Rule"; [S111] `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The declarations at unsized types, and those not made".

## F-479, changed

- Size: at the base 1899 characters; at the landing 1838 characters; now 1838 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-479 **Beside the library's sized generic `DOT` and number-by-vector or number-by-matrix products, a vocabulary's declaration at arrays without sizes is valid only generic in the element type.** At `RR64` alone, as `opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\])`, it overlaps the library's `opr DOT[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](me: Vector[\T,n\], other: Vector[\T,n\])` (`Library/FortressLibrary.fsi:1827-1842`, `:1955-1965`) at `RR64`, neither more specific, nothing at the meet: the Meet Rule refuses it (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"), and both paths refuse it in one component, though both accept it against the library (R-918); walk also loads the number-by-array case in one component (R-1429). Generic in `T` by the library's bound, the library's sized declarations lie inside it and the pair is valid; the number-by-array products need one declaration per rank (F-75, the checker's positional rule). C4's and the APL program's vocabularies declare them so (`explorations/run-c4/src/FlatArrays.fsi`, `explorations/apl/mg/FlatArrays2.fsi`). Their `DOT` between arrays of different run-time sizes answers the dot of the longer one's prefix, or dies with Java's `ArrayIndexOutOfBoundsException` in the other order. Evidence: `explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/SkDotCopy.fss`, `SkJuxCopy.fss` refused, `SkDotCopyGen.fss`, `SkJuxCopyGen2.fss` accepted, by `FORTRESS_LIBRARY=one bin/fortress typecheck` and by walk with empty caches (walk loads `SkJuxCopy`, R-1429); the different sizes, `probes/skeptic/SkDotMismatch.fss`, `SkDotMismatch2.fss`. Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"; `SKEPTIC.md` beside it, "Findings and fixes"; the ruling, `JUDGE.md`.

Now:

- F-479 **Beside the library's sized generic `DOT` and number-by-vector or number-by-matrix products, a vocabulary's declaration at arrays without sizes is valid only generic in the element type.** At `RR64` alone, as `opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\])`, it overlaps the library's `opr DOT[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](me: Vector[\T,n\], other: Vector[\T,n\])` (`Library/FortressLibrary.fsi:1827-1842`, `:1955-1965`) at `RR64`, neither more specific, nothing at the meet: the Meet Rule refuses it (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"), and both paths refuse it in one component, though both accept it against the library (R-918); walk refuses the number-by-array case in one component at load (`tests/NumberTimesArrayBesideGenericVectorWalk.fss`). Generic in `T` by the library's bound, the library's sized declarations lie inside it and the pair is valid; the number-by-array products need one declaration per rank (F-75, the checker's positional rule). Neither C4's vocabulary nor `FlatArrays2` declares them now: the models' arrays carry their sizes, and the library's sized `DOT` and number products serve them (decision D, P-87). Evidence: `explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/SkDotCopy.fss`, `SkJuxCopy.fss` refused, `SkDotCopyGen.fss`, `SkJuxCopyGen2.fss` accepted, by `FORTRESS_LIBRARY=one bin/fortress typecheck` and by walk with empty caches (walk refuses `SkJuxCopy`'s shape at load, `tests/NumberTimesArrayBesideGenericVectorWalk.fss`; the probe itself was not run again). Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"; `SKEPTIC.md` beside it, "Findings and fixes"; the ruling, `JUDGE.md`.

History blocks of the range:

- Written by the gather: 2026-12-11 05:04Z · rewritten · from `explorations/compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row" · by climb batch 40b gather: climb batch 40b rung W1's record, its skeptic's correction 1bbaa9a13d: R-1429 fixed (cites [S16])
- Written by the gather: 2026-12-11 05:09Z · rewritten · from `explorations/compile-ladder/rung-model-sized-types/REPORT.md`, "R-1427's wait" · by climb batch 40b gather: climb batch 40b rung Z's record: the vocabularies' unsized DOT and products gone; the sentence on the removed DOT and its probes dropped (cites [S109])

Report sections that the entry cites: [S112] `Specification/advanced/overloading.tex`, "Declarations with Static Parameters"; [S113] `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type".

## F-481, added

- Size: at the base none; at the landing 1074 characters; now 1074 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-481 **A compiled RTTI's lazy initialisation passes its first error to the program with its class and message.** Compiled path, both libraries. The handler that `CodeGen`'s RTTI class writer emits for `lazyInit` (`compiler/codegen/CodeGen.java`, the lazy_init method) covers only the code inside the monitor and exits the monitor before it throws the error again (`aload 0; monitorexit; athrow`); it no longer stores the error over `this` and calls `InstantiatingClassloader.eep`, which threw 'Second classloader detected!!' with the monitor held, so the program saw 'IllegalMonitorStateException'. Evidence: R-1300's program with this change alone printed 'java.lang.StringIndexOutOfBoundsException: Range [0, -1) out of bounds for length 7', at `InstantiatingClassloader.instantiateTupleRTTI`, where the base printed 'java.lang.IllegalMonitorStateException'; test `compiler_tests/TupleStaticArgDispatchCompiled`, which passes once R-1300's factory is fixed too (F-268). Detail: `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "R-1426, then R-1300 (fork D1)".

History blocks of the range:

- Written by the gather: 2026-12-11 04:58Z · added · from `explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "R-1426, then R-1300 (fork D1)" · by climb batch 40b gather: climb batch 40b rung D's record, its first fact narrowed to the handler; the factory's half is F-268's (cites [S21])

Report sections that the entry cites: [S21] `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "R-1426, then R-1300 (fork D1)".

## F-482, added

- Size: at the base none; at the landing 1026 characters; now 1026 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-482 **A generic method call's string of static arguments is made at load wherever a static argument names a type variable or a size, also inside a tuple or an arrow, so a whole array prints compiled.** Compiled path, both libraries. `CodeGen.isSymbolic` reads the whole static argument, so the call's string, from which the closure's class is named, comes from `Naming.hashMethod` and `RTHelpers.symbolicLdc` at load; it was a constant naming the parameter where the parameter stood in a tuple, as `ReadableArray1`'s `asString` calling `mapReduce[\String\]` on an `Indexed[\(ZZ32,T),ZZ32\]` (`Library/FortressLibrary.fss:2616-2627`), 'NoClassDefFoundError: T$RTTIc'. The library's text is unchanged. Limits: `AnyList`'s `||` of two lists of different element types still dies (R-1430). Evidence: `one_library_tests/OneLibraryRunArrayAsString` (`"" u` for `u = vector[\RR64,3\](1.5)` equals walk's `[0#3][ 1.5 1.5 1.5 ]`). Detail: `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "A whole array printed (R-1434)".

History blocks of the range:

- Written by the gather: 2026-12-11 04:58Z · added · from `explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "A whole array printed (R-1434)" · by climb batch 40b gather: climb batch 40b rung D's record, its third fact (cites [S114])

Report sections that the entry cites: [S114] `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "A whole array printed (R-1434)".

## F-483, added

- Size: at the base none; at the landing 1319 characters; now 1319 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-483 **A dotted method's signature in the compiled overloading check is its plain receiver and its parameters, a one tuple-typed parameter read as the tuple's elements.** `OverloadingChecker.toMethodArrows` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:209`) puts the receiver in front of the parameters after the type's static arguments are put in, spreads one parameter of a tuple type of two or more elements without varargs or keywords (`tupleParamSpread`, `:242`), and reads a self-typed trait's receiver at its plain trait type (`plainReceiver`, `:232`), its self type kept for the exclusion test alone (P-157); a trait with a `comprises` clause keeps its self type (R-1438). So `m(x: I)` at `I = (ZZ32, ZZ32)` beside `m(a: ZZ32, b: ZZ32)` meets the Meet Rule for dotted methods, 'Invalid overloading of m in object Both', and no valid program reaches a bridge tie of the code generator's place order (F-455). Limits: a parameter of type `()` is not spread (R-1439), and a generic trait's two methods that meet only where its type parameter is a pair are accepted (R-1440). Tests: `compiler_tests/XXXMeetRuleDottedTupleParamRefused.test`, `XXXSelfTypedDottedReceiverRefused.test`. Detail: `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1382" and "R-1391".

History blocks of the range:

- Written by the gather: 2026-12-11 05:00Z · added · from `explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1382" · by climb batch 40b gather: climb batch 40b rung C's record, its first fact, with its skeptic's rows R-1438 to R-1440 (cites [S18])

Report sections that the entry cites: [S18] `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1382".

## F-484, added

- Size: at the base none; at the landing 1278 characters; now 1278 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-484 **A field's initial-value expression names only the fields declared before it, on both paths.** The disambiguator walks the members of an object declaration or an object expression in order and refuses there the field's own name and a later field's name, shadowing a top-level name or not: 'Variable n is not defined here: a field's initial value names only the fields declared before it.' (`ExprDisambiguator.walkFieldsInOrder`, `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:734`, and the variable reference's case, `:387`). Methods see every field. An object expression's own field in such an initial-value expression shadows the enclosing object's field of its name (`basic/declarations.tex`, "Reach and Scope of Declarations"). So the compiled constructor never reads a field before it is set by this route, and walk no longer reads a later field's value (`basic/objects.tex`, "Field Declarations"). Tests: `compiler_tests/XXXFieldInitializerShadowedNameRefused.test`, `tests/FieldInitializerLaterFieldRefusedWalk.fss`, `tests/ObjectExprFieldLaterFieldRefusedWalk.fss`, `tests/ObjectExprFieldNamesWalk.fss`. Detail: `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1404 and R-1405", and its `SKEPTIC.md`, "Fixes".

History blocks of the range:

- Written by the gather: 2026-12-11 05:00Z · added · from `explorations/compile-ladder/rung-checker-overloading-forms/SKEPTIC.md`, "Fixes" · by climb batch 40b gather: climb batch 40b rung C's record, its second fact, as the skeptic's fixes 77e0c2bca0 and 6cf31b398c left it (cites [S115])

Report sections that the entry cites: [S116] `basic/declarations.tex`, "Reach and Scope of Declarations"; [S117] `basic/objects.tex`, "Field Declarations"; [S118] `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1404 and R-1405"; [S119] `SKEPTIC.md`, "Fixes".

## F-485, added

- Size: at the base none; at the landing 1253 characters; now 1253 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-485 **The compiled checker meets numerals and typed values by one rule at a join, a type parameter, a tuple argument's elements and an array literal's elements.** The narrowest of the typed values' types, the numerals' default and their coercion targets that each typed value is substitutable for and each numeral converts into; a tie of a float numeral's conversions read as `RR64`, except at a type parameter that a typed value fixes beside the numeral, where the union instance stands (R-1444); where none, each numeral at its default, also in an array literal. Typed values alone meet so in an array literal and at a type parameter (`ZZ64` for a `ZZ32` and a `ZZ64`), since a numeral type's domain excludes every other type in the promotion (`CoercionOracle.rejects`). Holds against both libraries for joins, against the one library for the tuple and array cases. Tests: `compiler_tests/TypecaseSelectorNumeralBesideValue`, `one_library_tests/PairOrderNumeralsOfTwoDefaults`, `InferTupleMixedWidthsOneLibrary`, `ArrayLiteralTypedElementsMeet`. Source: `numeralMeeting`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala`. Detail: `compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-11 05:02Z · added · from `explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "What changed and why" · by climb batch 40b gather: climb batch 40b rung N's record, its fact, with its skeptic's c361dacf0c and R-1444 (cites [S12])

Report sections that the entry cites: [S12] `compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "What changed and why".

## F-486, added

- Size: at the base none; at the landing 2425 characters; now 2425 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-486 **Under walk, the load check refuses a top-level function more specific than a functional method, reads two generic traits' functional methods, a generic trait's functional method beside a plain declaration and F-bounds by their declared domains, and a written static argument chooses among equal domains by bounds.** The refusal holds within one component, plain or generic, once no other rule refuses the pair (`OverloadedFunction.topLevelInsideFunctionalMethod`, `refuseTopLevelInsideMethod`); beside a library trait's method it loads (R-1425), and walk checks a program's operator against the library's only on an empty cache (R-342). A bound that names its parameter, as `T extends { Number, MultiplicativeRing[\T\] }`, is read at an object in the parameter's place and at each of its supertypes (`SymbolicType.boundAtLeaf`), so `RR64` no longer excludes it and such overlapping pairs meet the Meet Rule, 'fails the Meet Rule'. A declaration without static parameters beside a generic trait's functional method is read on declared domains, the self type of a self-typed trait's method on either side (`OverloadedFunction.validOnDeclaredDomains`, `domainsExcludeTogether`), so a pair that the self type separates loads. A `bool` static parameter is unified at a call (`Bool.unifyStaticArg`). A written static argument outside a lone declaration's bound still runs, `g[\Boolean\](true)` for `g[\T extends String\](x: T)` printing `str` (R-470's walk half), and `tests/ReflectTest.fss:175` relies on it, writing `(String,Type)` for `BIG {}`'s `T extends StandardTotalOrder[\T\]` (`Library/Set.fss:110`), a bound that no tuple type meets (`Specification/basic/types-vals-vars.tex:327-340`). Limits: R-1367's `opr` half, R-1393, R-1394, R-1395, R-1360, R-1445 and R-1446, each with its expected failure. Tests: `tests/PlainInsideTraitMethodRefusedWalk.fss`, `GenericInsidePlainTraitMethodRefusedWalk.fss`, `GenericWrittenBoundsTopLevelWalk.fss`, `GenericObjectFunctionalMethodStaticArgWalk.fss`, `GenericTraitNumberFirstMethodWalk.fss`, `NumberTimesArrayBesideGenericVectorWalk.fss`, `FBoundedPairOverlapRefusedWalk.fss`, `FBoundedSupertypeLeafOverlapRefusedWalk.fss`, `ExclusionSelfTypeScalarRightWalk.fss`, `GenericArmBoolWalk.fss`. Detail: `compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row" and "Decisions"; the skeptic's two fixes, its `SKEPTIC.md`, "Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-12-11 05:04Z · added · from `explorations/compile-ladder/rung-walk-overloading-getters/SKEPTIC.md`, "Findings and fixes" · by climb batch 40b gather: climb batch 40b rung W1's record, its fact, with its skeptic's fixes c93ef18fec and 90925342f0 (cites [S103])
- Written by climb batch 40b's review: 2026-12-11 06:31Z · rewritten · from `explorations/compile-ladder/rung-walk-overloading-getters/SKEPTIC.md`, "Findings and fixes" · by climb batch 40b's review: the choice sentence stood against the settled fix of R-470's walk half (W1.skeptic.1, PLAN.md's walk line): a tuple type meets no StandardTotalOrder bound (cites [S103])

Report sections that the entry cites: [S16] `compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row"; [S83] `SKEPTIC.md`, "Findings and fixes".

## F-487, added

- Size: at the base none; at the landing 1459 characters; now 1459 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-487 **C4 and the APL program carry decision D's sized array types: under walk their quick and full checks pass with today's values, and under the compiled checker against the one library C4 has no error site and the APL program one, with no declaration stopped.** The sizes are the `nat` static parameters of one `object Gpt` in each program (`explorations/run-c4/src/MicroGptFlat.fss:37`, `explorations/apl/mg/MicroGptApl.fss:49`), written once in `run`; the APL program's APL text is unchanged, its grammar's templates, glue, vocabulary and loader carrying the sizes. Walk: each quick check 7 of 7, each full check 40 of 40, C5's check beside C4 14 of 14 at a difference of 0.0. The checker (F-58's command): C4 0 sites, 0 stopped; the APL program 1 site at `AplMgSyntax.fsi:1:2`, in `Gpt` and `adam` (R-1441), 0 stopped. Limits: behind R-1441 nothing of the APL program's step and Adam is checked; arrays sized at run time stay unsized (the loaders' `parseRow` and `numbersOf`, the corpus matrix); no compiled run was measured. The choice a later worker would get wrong: the vocabularies' declarations at unsized types are gone and not needed. Evidence: `explorations/coordinator/tools/mg-run.sh`, its full form, `explorations/run-c5/fable/walk.sh ... MicroGptAgainstC4` and `compile-ladder/rung-model-vocabularies-checker/probes/f58.sh` on `cbcf11f28c`; no test. Detail: `compile-ladder/rung-model-sized-types/REPORT.md`, "The runs, before and after".

History blocks of the range:

- Written by the gather: 2026-12-11 05:09Z · added · from `explorations/compile-ladder/rung-model-sized-types/REPORT.md`, "The runs, before and after" · by climb batch 40b gather: climb batch 40b rung Z's record, its fact; R-1441 for the site, rung N's row since its fix of R-1428 (cites [S9])

Report sections that the entry cites: [S9] `compile-ladder/rung-model-sized-types/REPORT.md`, "The runs, before and after".

## F-488, added

- Size: at the base none; at the landing none; now 1138 characters, over 600.
- Section now: "Execution model".

Now:

- F-488 **Compiled against the one library, a microGPT training step takes about 150 to 200 times the pure-Java step, and longer at four threads than at one.** A step at batch 1, forward, backward and Adam, took 27.7 ms in C4 and 20.7 ms in C5 at `FORTRESS_THREADS=1`, and 34.5 and 24.4 ms at 4, against 0.135 ms for the pure-Java microGPT in the same session (F-355, the baseline). The first step takes 2.2 to 3.6 s and the next two 60 to 409 ms, the JIT's warm-up, and the step settles by about step 60 at one thread, so a quick check's two step times are not the steady cost. Where the time goes: F-489. Limits: each program carried one vocabulary line past its wall, C4 past R-1435 and C5 past R-1436 (F-491, the programs' compiled walls); medians over steps 100 to 300 of a 300-step run, then of three rounds; one session on a scratch tree at `8f138278c7`, at a load of 0.3 to 5 on 4 CPUs, higher in the four-thread runs, so the figures are rough. Evidence: measured, `perf-probes/microgpt-compiled/run.sh <tree> session 3 300` and `java 5 10`. Detail: `perf-probes/microgpt-compiled/REPORT.md`, "1. The answer" and "3. The timings".

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · added · from `explorations/perf-probes/microgpt-compiled/REPORT.md`, "For FACTS" · commit `18b1306da` · by record correction of 2026-12-11: the speed probe's hand-over 1 (cites [S101])

Report sections that the entry cites: [S120] `perf-probes/microgpt-compiled/REPORT.md`, "1. The answer".

## F-489, added

- Size: at the base none; at the landing none; now 2846 characters, over 600.
- Section now: "Execution model".

Now:

- F-489 **In microGPT's compiled step, the library's matrix product, which recurses down to single elements, takes about two thirds of the time.** `Matrix.mul` with its local functions `mm` and `mma` (`Library/FortressLibrary.fss:3141-3193`) held 63 % (C4) and 65 % (C5) of the execution samples at one thread, with every cost below it; its own recursion code, the two closures, held 30 and 33 %, each call taking six boxed `ZZ32` indices and each `do … also do` split making a task object. By the innermost frame at one thread, the other parts are: the lookup of generic instances at a size opened at run time, 16 % of C4's samples and 21 % of its step by difference, and 1.7 % and nothing in C5 (F-456, the opened size's call); the array store (the `arrayOps` wrapper, `FortressArrayStore`'s volatile element access, `NativeArray`), 13 and 16 %, and the library's array objects' `get` and `put`, mainly `TransposedMatrix.get`, 6 and 7 %; box construction, 10 and 15 % (F-11, the boxes); the fork/join task code, 12 %, though nothing forks at one thread (F-350, the forks); the other library closures and range loops, 5 to 8 %; run-time type tests, 2.4 %, a floor, since a test inlined into generated code counts for the method that holds it; the transaction checks, `BaseTask.inATransaction()` at captured mutable locals and the store's `getCurrentTransaction()` at each element access, 1.5 to 1.9 % sampled and 2.7 % of the step by difference (F-460, the compiled local's check); the program's own code, 1 to 1.6 %. Of the bytes allocated, about 40 to 50 MB a step, number boxes are 53 to 61 %, task objects 25 to 27 % and tuples 6 to 10 %; GC pauses take about 1 % of the run. At four threads the fork/join code takes 28 to 30 % and the step is 18 to 25 % slower than at one. So the product's shape, and in C4 the lookup, cost more than the boxes, and the transaction checks are small. A scratch leaf for `mul`, which runs small blocks as sequential loops in the recursion's order of additions, gains on both paths and changes no value (the report's section 8). Limits: JFR samples name the innermost method, so code with no frame of its own (type tests, the allocation fast path, interface dispatch) counts for the method that holds it; one recording per program and thread count; the programs carried F-488's vocabulary lines; the four-thread recordings ran at a load of 3.6 to 6.5 and are rough. Evidence: measured on a scratch tree at `8f138278c7` by `perf-probes/microgpt-compiled/run.sh <tree> jfr` and `jfr-breakdown.py`, and the shares by difference by class-path shadows in pairs (`shadow-notx.patch`, `shadow-closure-table.patch`) in one session of three rounds. Detail: `perf-probes/microgpt-compiled/REPORT.md`, "1. The answer" and "4. The breakdown"; the leaf, "8. Follow-up: a leaf for the matrix product, on walk and compiled".

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · added · from `explorations/perf-probes/microgpt-compiled/REPORT.md`, "For FACTS" · from `explorations/perf-probes/microgpt-compiled/REPORT.md`, "4. The breakdown" · commit `18b1306da` · by record correction of 2026-12-11: the speed probe's hand-overs 2 and 3; the leaf of hand-over 6 left to the report, since no leaf is landed (cites [S101], [S1])

Report sections that the entry cites: [S120] `perf-probes/microgpt-compiled/REPORT.md`, "1. The answer".

## F-490, added

- Size: at the base none; at the landing none; now 2322 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-490 **A compiled class dispatches among a method's inherited overloads only for a name that its type declares itself or whose overloads all come through its first supertrait.** Compiled path, both libraries, functional and dotted methods. A trait's or object's class extends the class of its first supertrait only (`CodeGen.java:5970` for an object, `:7017` for a trait), and `dumpOverloadedMethodChaining` writes a dispatch method only for the names that the type declares (`nameToFSets`, `:1850-1867`). So where a trait's more specific overload, at another parameter type, comes through a later supertrait, a call that reaches the object at the wider declaration's method runs the wider body, where walk runs the narrower: a dotted call through the wider trait, or a functional call from a component whose own dispatch method lacks the narrower declaration. Within the component that declares both, the caller's dispatch method holds the narrower one, and a functional call is right. A narrowing at the same parameter types is bridged (F-455, the bridges of a later supertrait). So the order of an `extends` clause decides which overload runs. In the one library, `CompactFullRange2D` and `CompactFullRange3D` list `CompactFullRange` before `FullRange2D` and `FullRange3D` (`Library/RangeInternals.fss:1420-1421`, `:1456-1457`), and the other rank-2 and rank-3 range objects lack the dispatch too, so `=` between two such ranges at `Range`'s type runs `Range`'s body and answers `false`, even for a range and itself, and the subarray assignment's `a0.bounds = s0.bounds` (`Library/FortressLibrary.fss:2471`) refuses `m[:] := n` between two arrays of one shape (R-1435); `INTERSECTION` and `FORWARD_CMP` of these ranges take the same path. Scalar ranges list `FullScalarRange` first (`RangeInternals.fss:1300`) and compare right. The general gap is R-1457, and R-1435 is its case in the ranges. Evidence: observed in runs of the probe's `ExpOrdMain.fss`, `OverloadLaterPrint.fss` and `ExpRangeEq.fss` on `f3a61e53ab`, against walk's answers, and in `one_library_tests/XXXOneLibraryRunMatrixBoundsEquality`; the classes read by `javap`. Detail, with the probe's fix and C4's quick check run with it: `compile-ladder/plan-41/probes/r1435/REPORT.md`, "1. The answer", "3. The cause, traced" and "8. What the fix leaves".

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · added · from `explorations/compile-ladder/plan-41/probes/r1435/REPORT.md`, "For FACTS" · from `explorations/compile-ladder/plan-41/probes/r1435/REPORT.md`, "3. The cause, traced" · commit `9bdc321f7` · by record correction of 2026-12-11: the R-1435 probe's hand-overs 1 and 2; its hand-over 3, the fix's run, left to the report, since the fix is not landed (cites [S90], [S121])

Report sections that the entry cites: [S122] `compile-ladder/plan-41/probes/r1435/REPORT.md`, "1. The answer".

## F-491, added

- Size: at the base none; at the landing none; now 1734 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-491 **Compiled against the one library, none of microGPT's three programs runs its quick check as written: each stops at a wall in its step, past its loader and corpus checks.** C4 stops in its first step at `FlatArrays.fss:123`, the `[:] :=` of the rank-3 product `qh kh^T`, 'Can't assign indexed with bounds …' (R-1435; its cause, F-490, the dispatch through a later supertrait). C5 stops at `Blocks`' generic functional `juxtaposition` called in `Gpt.step`, 'Unable to read serialized data for MicroGpt⚙$juxtaposition…' (R-1436; its cause, F-474, the generic functional method's call). The APL program stops earlier: `fortress link` crashes the compiled checker on its grammar's api (R-1063; F-492, the checker's walks of a grammar); behind that, the checker refuses its binding template in `step` and `adam` (R-1441; F-493, the template gap's parentheses); and behind both, it stops at R-1435, at `FlatArrays2.fss:128`. No other wall stands in the three quick checks: past these, by a probe's patch or one vocabulary line each, each passes 7 of 7 compiled at one thread, C5 also at four, and the APL program's training gives walk's five losses. Limits: the full checks, C4's and C5's five-step training and C5's comparison with C4 were not run compiled. Evidence: observed in runs on `8f138278c7` (C4, C5) and on `f3a61e53ab` (all three), each once, on a machine under load. Detail: `perf-probes/microgpt-compiled/REPORT.md`, "2. The walls met on `8f138278c7`"; `compile-ladder/plan-41/probes/r1435/REPORT.md`, "6. C4's quick check, compiled, no vocabulary hack"; `compile-ladder/plan-41/probes/r1436/REPORT.md`, "4. C5 compiled, with the fix and no hack"; `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "The answer".

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · added · from `explorations/perf-probes/microgpt-compiled/REPORT.md`, "For FACTS" · from `explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "9. For FACTS" · from `explorations/compile-ladder/plan-41/probes/r1436/REPORT.md`, "For FACTS" · commit `f25633a1c` · by record correction of 2026-12-11: the speed probe at 18b1306da0, its hand-over 5 and the APL probe's hand-over 1; the patches' runs left to their reports, since none is landed (cites [S101], [S123], [S104])

Report sections that the entry cites: [S124] `perf-probes/microgpt-compiled/REPORT.md`, "2. The walls met on `8f138278c7`"; [S125] `compile-ladder/plan-41/probes/r1435/REPORT.md`, "6. C4's quick check, compiled, no vocabulary hack"; [S126] `compile-ladder/plan-41/probes/r1436/REPORT.md`, "4. C5 compiled, with the fix and no hack"; [S127] `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "The answer".

## F-492, added

- Size: at the base none; at the landing none; now 1677 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-492 **Under `FORTRESS_LIBRARY=one`, three of the compiled checker's walks of an api enter its `grammar` declarations, and the generated Scala `Walker` rebuilds a template gap of a concrete class from its null fields.** The walks are `TypeWellFormedChecker.walk` (`scala_src/typechecker/TypeWellFormedChecker.scala:475`), its `parameterTypeSpans` finder (`:61`), reached where the api writes a numeral type, and `assertAfterTypeChecking`'s `outFinder` (`scala_src/useful/STypesUtil.scala:2374`); the disambiguator stops at a grammar declaration (`ExprDisambiguator.scala:321`). A `TemplateGapId` has null `apiName` and `text`; the `Walker` reaches it through its parameter's `SParam` case, matches it as `SId` and rebuilds it as `new Id(info, null, null)`, which throws (`scala_src/nodes/FortressAst.scala:643`); a gap of an abstract class, as an `Expr` gap, matches no case and passes. So `fortress compile` of a program that imports a grammar api with an `Id` gap, as `fn i => b` for `i:Id`, crashes, 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null' (R-1063), and so does the APL program's link (F-491, the programs' compiled walls). The same walks give R-291's crash, where `outFinder` answers `()` for a template's node, and R-1202's 'Unbound type' on the api. Without the selector, R-288 stops a grammar first. Evidence: the stacks of R-1063's program and of `probes/finder/GrammarNumUse.fss`, observed on `f3a61e53ab`; the probe's `one_library_tests/GrammarApiTemplatesUse.test` fails on the tree; the `Walker`'s cases read in the code. Detail, with the probe's patch: `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · added · from `explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "9. For FACTS" · from `explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063" · commit `f25633a1c` · by record correction of 2026-12-11: the APL probe's hand-over 2 (cites [S123], [S128])

Report sections that the entry cites: [S128] `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

## F-493, added

- Size: at the base none; at the landing none; now 1344 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-493 **A template's gap written in parentheses loses them in the expansion, on both paths.** At the template's parse, `ExprFactory.makeInParentheses` gives a `TemplateGapExpr` an `ExprInfo` without the parenthesized flag (`ExprFactory.java:1978-1981`), and at the expansion `Transform.forTemplateGapOnly` returns the gap's value as it is (`Transform.java:541-555`). So the APL grammar's binding template `(fn n => (r))((e))` arrives as `(fn n => (r)) e`, and the compiled checker's rule for an applied function expression, which needs a parenthesized argument (`scala_src/typechecker/impls/Operators.scala:341-348`), does not fire: the function expression is checked alone and refused, 'Could not determine all parameter types of function expression.' (R-1441), where the same form written in a program checks. Walk runs the APL program's quick check 7 of 7 with and without the probe's patch. This is R-290's mechanism for a gap written in parentheses; R-290's whole-template cases, as `<[ (a) ]>` and `<[ 42 ]>` passed as an argument, have another site, not located. Evidence: the probe's `one_library_tests/GrammarParenGapUse.test` fails through the harness on the tree with R-1063's patch alone; the two places read in the code. Detail, with the probe's patch: `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "3. Wall 2: R-1441".

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · added · from `explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "9. For FACTS" · from `explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "3. Wall 2: R-1441" · commit `f25633a1c` · by record correction of 2026-12-11: the APL probe's hand-over 3 (cites [S123], [S129])

Report sections that the entry cites: [S129] `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "3. Wall 2: R-1441".

## F-494, added

- Size: at the base none; at the landing none; now 833 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-494 **Compiled against the one library, a generic function whose body is `cast[\T\](())` fails the JVM's verification when its closure's class loads, 'Operand stack underflow'.** The compiled call pushes no argument for `()`. The form seen is a witness of a `typecase`: `w[\T\](): T = cast[\T\](())` used as `typecase w[\ZZ32\] of () -> ZZ32 => …` compiles, and the run dies with a `VerifyError` at the closure's `invokeinterface`. The library's own witness, whose body is `throw ForbiddenException(CallerViolation)` (`Library/FortressLibrary.fss:2851`), loads. Limits: one form; walk was not run on it. Its gap is R-1459. Evidence: observed once, `perf-probes/unboxed-store/UnitCastWitness.fss` by `run.sh <tree> unitcast`, on a scratch tree at `f3a61e53ab`. Detail: `perf-probes/unboxed-store/REPORT.md`, "6. Found on the way".

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · added · from `explorations/perf-probes/unboxed-store/REPORT.md`, "For FACTS" · from `explorations/perf-probes/unboxed-store/REPORT.md`, "6. Found on the way" · commit `765b82061` · by record correction of 2026-12-11: the unboxed-store probe's hand-over 5; its hand-overs 1 to 4 measure a scratch store, not landed: F-333 holds where the elements live and points to them (cites [S36], [S130])

Report sections that the entry cites: [S130] `perf-probes/unboxed-store/REPORT.md`, "6. Found on the way".

## F-495, added

- Size: at the base none; at the landing none; now 1070 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-495 **Compiled, `RR64`'s `^` at a `ZZ32` exponent answers different last bits against the compiler's prelude and against the one library.** The prelude's body squares repeatedly (`Library/CompilerLibrary.fss`), and the one library's bare binding calls `Math.pow` (`nativeHelpers/simpleDoubleArith.doublePowInt`; F-323, P-162): `0.85^5` is `0.4437053124999999` against the prelude and `0.44370531249999995` against the one library, and `0.99^3` is `0.9702989999999999` against `0.970299`. microGPT's Adam step takes such powers of its betas, so the model's values compiled against the two libraries need not agree to the last bit (inferred). Limits: two values run compiled; a Java transcription of the prelude's body differs from `Math.pow` at 1,990 of 2,000 powers of the two betas at exponents 1 to 1,000. Evidence: observed once, `compile-ladder/plan-41/probes/prelude-harvest/PowProbe.fss` by `run-powprobe.sh`, on `eaf3b4ebc5`. Detail: `compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "3.1 `RR64`'s power at a `ZZ32` exponent, on both libraries (H2)".

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · added · from `explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "For FACTS" · commit `d0293735c` · by record correction of 2026-12-11: the harvest's hand-over 2 (cites [S7])

Report sections that the entry cites: [S131] `compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "3.1 `RR64`'s power at a `ZZ32` exponent, on both libraries (H2)".

## F-496, added

- Size: at the base none; at the landing none; now 1301 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-496 **Most compiled tests that run against the compiler's prelude pass under the one library as written: 38 of 40 drawn at random from `compiler_tests/`.** Each ran with `FORTRESS_LIBRARY=one`, judged by its own `.test` verdict, drawn from the 633 tests not marked `XXX` whose first program does not import `CompilerSystem`; two of the 38 pass only after their compiling sibling has run, as in the suite. The two that fail: `Compiled90`, whose third program imports `CompilerSystem` (F-293), and `ExportVarRungX`, refused at name binding, 'Variable 'shared' not found.', since the one library declares a function `shared` (`Library/FortressLibrary.fsi:45`) beside the program's exported variable: R-343's collision, which walk meets too. So a count of the names that only the prelude declares does not find every test that the one library breaks. Limits: a sample of 40, a 95 % interval of about 83 to 99 % passing; on `eaf3b4ebc5`, before climb batch 40b; the `XXX` tests, `other_compiler_tests/` and `library_tests/` were not run. Evidence: observed once, `compile-ladder/plan-41/probes/prelude-harvest/run-sample.sh`, with three controls that fail under the selection. Detail: `compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "3.2 40 compiled tests under the one library, as written".

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:43Z · added · from `explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "For FACTS" · from `explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "Defects" · commit `d0293735c` · by record correction of 2026-12-11: the harvest's hand-over 4, with its R-343 defect; its hand-over 1 went into F-350 and 3 into F-22 (cites [S7], [S132])

Report sections that the entry cites: [S133] `compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "3.2 40 compiled tests under the one library, as written".

## P-17, changed

- Size: at the base 495 characters; at the landing 495 characters; now 659 characters, over 600.
- Section now: "History he knows (do not re-explain)".

At the base:

- P-17 **Unboxed doubles and arrays of unboxed doubles are required: without them the revival misses its point.** Why: a language meant for high performance cannot box its numbers. Today the code generator boxes every number: an `RR64` value is an object of the class `FRR64`. In Java models of microGPT's three array kernels, the dot product, the matrix product and the row lift, boxing is the main cost (F-11 holds the measurement). How arrays store doubles, as `double[]`, is P-84's decision.

Now:

- P-17 **Unboxed doubles and arrays of unboxed doubles are required: without them the revival misses its point.** Why: a language meant for high performance cannot box its numbers. Today the code generator boxes every number: an `RR64` value is an object of the class `FRR64`. In Java models of microGPT's three array kernels, the dot product, the matrix product and the row lift, boxed elements cost 2.6 to 6.5 times `double[]`, and in microGPT's compiled step box construction takes 10 to 15 % of the sampled time and the boxes are about half of the bytes allocated (F-11 holds the measurements). How arrays store doubles, as `double[]`, is P-84's decision.

History blocks of the range:

- Written by record correction of 2026-12-11 (after the landing): 2026-12-11 10:40Z · rewritten · from `explorations/perf-probes/microgpt-compiled/REPORT.md`, "7. Against the record" · commit `18b1306da` · by record correction of 2026-12-11: the reason reworded to claim no more than the measurements show: "boxing is the main cost" held only in the Java models, and the compiled step measures the boxes below the matrix product; the decision and its why unchanged; the curator told by the coordinator (cites [S2])

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] explorations/perf-probes/microgpt-compiled/REPORT.md, "4. The breakdown"

`facts-extract.sh 'doc:explorations/perf-probes/microgpt-compiled/REPORT.md#4. The breakdown'`

explorations/perf-probes/microgpt-compiled/REPORT.md:128-218, 6855 bytes, cut at 2500.

~~~~
## 4. The breakdown

### How it was taken

`run.sh <tree> jfr <prog> <threads> 600 10s` ran the driver for 600 steps with `-XX:StartFlightRecording:...,settings=profile,delay=10s,jdk.ExecutionSample#period=2ms,jdk.ObjectAllocationSample#throttle=2000/s`. The recording starts past step 100. These are `bin/run`'s `JAVA_FLAGS` with the recording added (decision 7).

`jfr-breakdown.py` reads `jfr print --stack-depth 64` and puts each execution sample of the Fortress worker threads into one part. A sample counts for `lookup` if its stack holds `RTHelpers.loadClosureClass`. Otherwise its leaf frame decides: the innermost method, inlined or not, that HotSpot's debug information names. Its header gives the rules. The four summaries beside this file (`jfr-<prog>-t<n>.txt`) hold the tables, the top leaf frames of each part, and jfr's own `hot-methods`, `allocation-by-class`, `gc-pauses` and `gc-cpu-time` views.

### Time by part (execution samples)

| part | C4h, 1 thread | C5h, 1 thread | C4h, 4 threads | C5h, 4 threads |
|---|---|---|---|---|
| lookup (`RTHelpers.loadClosureClass` on the stack) | 16.3 % | 1.7 % | 16.7 % | 1.5 % |
| stm (`getCurrentTransaction`, `getCurrentTask`, `inATransaction`, `Transaction`) | 1.9 % | 1.5 % | 2.0 % | 0.7 % |
| store (`arrayOps` and its wrapper, `FortressArrayStore`, `VarHandle`, `NativeArray`) | 13.3 % | 15.8 % | 8.1 % | 9.5 % |
| box (`F*.<init>`, the library's `RR64`/`ZZ32`/`Boolean` `make`) | 10.0 % | 15.2 % | 7.2 % | 14.5 % |
| types (`RTTI`, `$RTTIc`, `AbstractArrow.castTo`/`isA`) | 2.4 % | 2.4 % | 1.9 % | 2.8 % |
| forkjoin (`java.util.concurrent`, `BaseTask`, the `$taskN` classes) | 12.4 % | 12.1 % | 28.3 % | 30.4 % |
| numbers (the arithmetic natives, `Math`) | 0.6 % | 0.3 % | 0.5 % | 1.6 % |
| mulrec (the own code of `mul`'s `mma` and `mm` closures) | 29.8 % | 32.9 % | 26.1 % | 25.0 % |
| libclos (other library closures, `RangeInternals`) | 5.3 % | 7.8 % | 3.9 % | 5.9 % |
| libobj (the library's objects: array views, matrices) | 6.3 % | 7.3 % | 3.8 % | 5.1 % |
| program (the model and its vocabulary) | 1.0 % | 1.6 % | 0.8 % | 1.4 % |
| jdk, other | 0.7 % | 1.4 % | 0.8 % | 1.5 % |

Inclusive shares, where a sample counts for each operation on its stack:

| operation | C4h, 1 | C5h, 1 | C4h, 4 | C5h, 4 |
|---|---|---|---|---|
| the library matrix product (`Matrix.mul`) | 62.7 % | 64.8 % | 59.2 % | 60.8 % |
| the row lift (`rows`) | 22.2 % | 3.9 % | 22.0 % | 3.7 % |
| a subarray assignment (`[:] :=`) | 19.1 % | 4.6 % | 19
~~~~

## [S2] explorations/perf-probes/microgpt-compiled/REPORT.md, "7. Against the record"

`facts-extract.sh 'doc:explorations/perf-probes/microgpt-compiled/REPORT.md#7. Against the record'`

explorations/perf-probes/microgpt-compiled/REPORT.md:291-311, 3221 bytes, cut at 2500.

~~~~
## 7. Against the record

- **F-358.** Its sentence "Boxing explains 6 to 7 of that factor … The rest has no measured share" is stale, as the brief says. The transaction probe (`perf-probes/transactions/REPORT.md`, section 1) had already measured the STM check at 64 % of an array loop (`TxArray`), before R-641's fix of F-460. This probe now measures the shares at microGPT's step:
  - the store 13 to 16 % sampled;
  - the STM checks 2.7 % by difference;
  - the range loops 1 to 2 % sampled, other library closures 4 to 6 %;
  - box construction 10 to 15 % sampled, with 53 to 61 % of the bytes.

  The largest single part is none of those: it is the library matrix product's shape, at 63 to 65 % inclusive.
- **F-11** says boxing is "the main representational cost" and that escape analysis removes every temporary box in a hot loop within C2's inline depth. In microGPT's compiled step most boxes stay: 53 to 61 % of the allocated bytes are number boxes, about 20 to 30 MB a step. They are passed into recursive closures and stored in task objects, so they escape (inferred, no inlining log read). By time, their construction is 10 to 15 % (sampled), less than the matrix product's recursion code (30 to 33 %) and, in C4, less than the lookup defect (21 %). F-11's Java models put boxed kernels at 2.6 to 6.5 times `double[]`. The compiled step is about 150 to 200 times Java's, so boxing alone cannot explain the factor.
- **F-302** (the inline depth limit) is not what keeps these boxes. A recursive local function cannot be inlined to any depth (inferred, not measured here).
- **F-350**: the compiled `do … also do` offers each arm after the first to `forkIfProfitable`. Here the matrix product's recursion makes a task object for each split, also at one thread, where none is forked. Those objects are 25 to 27 % of the allocated bytes, and their code 12 % of the samples. At four threads the fork/join part rises to 28 to 30 % (`ForkJoinPool.deactivate`, `helpJoin`, `WorkQueue.push`), and the step is slower than at one thread.
- **F-356** (a Java model in the library's fork/join shape: 19 to 32× plain at one thread, worse with threads, the matrix product's missing grain the largest part) agrees in direction with this probe:
  - the matrix product is 60 to 65 % of the compiled step;
  - four threads cost +18 to +25 %.

  The compiled step is 150 to 200× plain Java, against the model's floor of 19 to 32×. The rest is the compiled path's own costs above: boxes, the store, cl
~~~~

## [S3] explorations/perf-probes/unboxed-store/REPORT.md, "4. The measurements"

`facts-extract.sh 'doc:explorations/perf-probes/unboxed-store/REPORT.md#4. The measurements'`

explorations/perf-probes/unboxed-store/REPORT.md:85-145, 4806 bytes, cut at 2500.

~~~~
## 4. The measurements

### Time (`run.sh <tree> session 3 300 base S B`, `session.py tmp/ub/out`)

    ## c4h at FORTRESS_THREADS=1: median ms of step + Adam over steps >= 100
    base    61.53   53.07   55.72   median   55.72
    S       71.18   63.09   50.57   median   63.09
    B       48.81   53.44   48.45   median   48.81
    base - S per round:  -9.65 -10.02   5.15   median  -9.65 ms (-17.3% of base)
    S - B per round:  22.37   9.65   2.12   median   9.65 ms ( 15.3% of S)
    base - B per round:  12.72  -0.37   7.27   median   7.27 ms ( 13.1% of base)
    ## c5h at FORTRESS_THREADS=1: median ms of step + Adam over steps >= 100
    base    42.16   44.00   41.63   median   42.16
    S       49.74   52.96   51.39   median   51.39
    B       38.95   41.35   42.58   median   41.35
    base - S per round:  -7.58  -8.95  -9.75   median  -8.95 ms (-21.2% of base)
    S - B per round:  10.79  11.60   8.80   median  10.79 ms ( 21.0% of S)
    base - B per round:   3.21   2.65  -0.95   median   2.65 ms (  6.3% of base)

    ## c4h at FORTRESS_THREADS=1: fastest ms of step + Adam over steps >= 100
    base    39.05   27.31   27.47   median   27.47
    S       37.83   40.15   29.20   median   37.83
    B       25.61   29.85   25.14   median   25.61
    base - S per round:   1.22 -12.84  -1.73   median  -1.73 ms ( -6.3% of base)
    S - B per round:  12.22  10.30   4.06   median  10.30 ms ( 27.2% of S)
    base - B per round:  13.44  -2.54   2.34   median   2.34 ms (  8.5% of base)
    ## c5h at FORTRESS_THREADS=1: fastest ms of step + Adam over steps >= 100
    base    21.82   21.41   20.93   median   21.41
    S       24.24   24.51   28.67   median   24.51
    B       19.42   20.18   20.66   median   20.18
    base - S per round:  -2.42  -3.10  -7.74   median  -3.10 ms (-14.5% of base)
    S - B per round:   4.82   4.32   8.01   median   4.82 ms ( 19.7% of S)
    base - B per round:   2.40   1.22   0.27   median   1.22 ms (  5.7% of base)

- C5h's three rounds agree in sign for every pair but one (base − B, round 3). C4h's round 3 reverses base − S and its round 2 base − B: under this load a single round of C4h says little; the medians of three do.
- The 18 runs started and ended at a 1-minute load of 15.8 to 19.4, all at `nice -n 19`, beside other agents' builds and a gate. Each run's quartiles span about 30 % of its median (`steps.py`: C4h base, round 1, q1 52.5, median 61.5, q3 78.8 ms).

### Allocation and the time's parts (`run.sh <tree> jfr <prog
~~~~

## [S4] explorations/perf-probes/transactions/REPORT.md, "1. The answer"

`facts-extract.sh 'doc:explorations/perf-probes/transactions/REPORT.md#1. The answer'`

explorations/perf-probes/transactions/REPORT.md:7-59, 3822 bytes, cut at 2500.

~~~~
## 1. The answer

Each loop was timed in fresh JVMs, as a pair:
- "with checks" is the tree as it is;
- "without" has the checks removed by a shadow (§ 2).

How to read the table:
- Times are nanoseconds per loop iteration, or per element for TxArray.
- Each time is the median of 15 runs per variant, with the range (min-max) in brackets.
- "Pairs" is the difference inside each pair of runs, taken one after the other.
- All figures are for the third timed loop in each JVM, after the JIT's warm-up.

| program | with checks | without | difference | pairs | share | checks per iteration |
| --- | --- | --- | --- | --- | --- | --- |
| TxScalar, the scalar loop | 20.42 (19.28-22.21) | 18.67 (16.42-19.99) | 1.75 | 1.96 (0.11-3.99) | 9 % | 2 |
| TxArray, the array loop | 23.17 (22.07-25.38) | 8.39 (8.17-9.05) | 14.79 | 14.60 (13.75-16.81) | 64 % | 7 |
| TxCell, the bare cell | 17.42 (16.30-19.04) | 14.56 (13.73-19.20) | 2.86 | 2.67 (-2.23-4.63) | 16 % | 2 |

- In the array loop, the checks take about two thirds of the time. Without them the loop runs 2.8 times as fast. The difference is far above the noise: every pair differs by 13.75 ns or more.
- In the scalar loop, the checks take about a tenth of the time. That difference is about as large as the spread between runs.
- One check costs about 2 ns in the array loop (14.79 / 7), and about 1 to 1.5 ns in the two scalar loops.
- The second timed loop shows the same:
  - TxScalar: 22.54 against 20.80 (1.74 ns, 8 %).
  - TxArray: 23.26 against 9.49 (13.77 ns, 59 %).
  - TxCell: 18.55 against 16.48 (2.07 ns, 11 %).
- The first timed loop includes the JIT's warm-up, as the earlier readings' single loops did:
  - TxScalar: 38.40 against 36.02 (2.39 ns, 6 %).
  - TxArray: 26.13 against 12.78 (13.35 ns, 51 %).
  - TxCell: 34.30 against 31.23 (3.07 ns, 9 %).
- Two earlier sessions of the same script, on the same day, agree (third loop; the first session had 7 runs per variant, the second 15):
  - TxScalar: 2.42 ns (11 %) and 3.08 ns (15 %).
  - TxArray: 14.15 ns (63 %) and 14.37 ns (63 %).
  - TxCell: 2.86 ns (16 %) and 3.17 ns (18 %).
- So the scalar loop's share lies between about 9 % and 15 %.

The programs, all in this directory:
- `TxScalar.fss` is the loop of `perf-probes/boxing/bench1t.fss`, which was removed in `fc89ee7a5`.
  - It runs 20 M iterations of `acc := acc 0.9999999 + 0.0000001` over `RR64`, through `for i <- seq(1#20000000)`.
  - The accumulator is a mutable local. The loop's body, a closure, reads and w
~~~~

## [S5] explorations/compile-ladder/rung0/REPORT.md, "The four timings"

`facts-extract.sh 'doc:explorations/compile-ladder/rung0/REPORT.md#The four timings'`

explorations/compile-ladder/rung0/REPORT.md:68-81, 2293 bytes.

~~~~
## The four timings

`bench1t` (`perf-probes/boxing/`) writes both float literals inside the loop; `bench1h` (`perf-probes/kernels/`) hoists them into variables bound once, so the transaction check is the only one of the two defects its loop still meets. Both are 20 M iterations of `acc := acc a + b` over `RR64`, timed inside the program with `nanoTime`, three runs each in a fresh JVM, JDK 25, `FORTRESS_THREADS=1`, `-Xmx4g -Xss64m`. Medians of three, loop only.

| benchmark | before | after | factor |
| --- | --- | --- | --- |
| `bench1t` | **13.0566 s** | **0.7384 s** | 17.7× |
| `bench1h` | **8.8159 s** | **0.7287 s** | 12.1× |

Runs behind the medians: before `bench1t` 12.6236 / 13.0821 / 13.0566, before `bench1h` 8.9238 / 8.8159 / 8.3855; after `bench1t` 0.7384 / 0.7261 / 0.7423, after `bench1h` 0.7287 / 0.7128 / 0.7343. Both programs print the same accumulator, `0.8646647302294265`, before and after. Raw outputs: `before.out`, `after.out`; the harness is `time-both.sh` beside them.

The difference between the two benchmarks is the literals' own cost, and it is what the `FFloatLiteral` edit removes: `bench1t` minus `bench1h` was 4.2407 s before and is 0.0097 s after. The transaction check is what `bench1h`'s own 8.0872 s drop measures.

Two cautions on the numbers. First, this host is slower today than the one that produced the baselines on record (`bench1t` 9.3441 s, `bench1h` 6.0732 s on 2026-09-15): an untouched tree measured 12.9446 s and 8.8345 s here before anything was edited, so only a before/after pair taken in one session compares. Second, the before figures above are not that first pair but a control run: `ant compileAll` forces the next `fortress compile` to clear the bytecode cache, so the library jars had to be rebuilt between the two measurements, and the rebuild was a confound. The control removes it — the two source files were put back to their committed text, `ant compileAll` and the library-order recompile were run again, and the benchmarks were re-timed on exactly the library jars the after-run then used. The control reproduced the slow numbers (13.0566 / 8.8159), the fixed sources were restored, and the after-run was taken again (0.7384 / 0.7287, reproducing an earlier 0.7515 / 0.7125). The drop is the edit, not the rebuild.
~~~~

## [S6] explorations/perf-probes/unboxed-store/REPORT.md, "8. Against the record"

`facts-extract.sh 'doc:explorations/perf-probes/unboxed-store/REPORT.md#8. Against the record'`

explorations/perf-probes/unboxed-store/REPORT.md:209-215, 1248 bytes.

~~~~
## 8. Against the record

- **F-18** stays true: instantiation gives no instance a `double[]` field. For arrays it is not the obstacle: F-333 put the elements in a Java store behind a trait, so a library line chooses a `double[]` store without the class loader (W1, measured).
- **F-11** says escape analysis removes every temporary box in a hot loop within C2's inline depth. In microGPT's compiled step it leaves most of the boxes that a read from a `double[]` makes: 16.6 MB (C4h) and 18.1 MB (C5h) more `RR64` boxes a step under S.
- **`reviews/array-design-ways.md`, section 3**: "What an unboxed store buys alone ... nothing", from Java models (8.9× primitive through a boxing accessor against 6.4× for boxed storage). The compiled step agrees in direction: the store alone is 6 to 21 % slower.
- **P-85** lists how the array factory chooses the store of each element type among the open questions. W1 chooses below the factories, in the store object, which every factory reaches; it answers none of P-85's questions.
- **The speed probe** (`4db74d73cc`, section 1) measured box construction at 10 to 15 % of the step and number boxes at 53 to 61 % of the bytes. Here base gives 9.4 % and 14.6 % sampled, and 52.1 % and 61.0 % of the bytes.
~~~~

## [S7] explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md, "For FACTS"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md#For FACTS'`

explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md:594-625, 2714 bytes, cut at 2500.

~~~~
### For FACTS

A hand-over: this probe may not write FACTS.

1. **The prelude's chunk.**
   - **The fact.** On the compiled path, against the compiler's prelude, a parallel `for` over a `ZZ32` range splits until a block holds at most `FORTRESS_LOOP_CHUNK` + 1 elements, a value read at run time with the default 1. A reduction or comprehension over the same range splits to single elements, whatever the variable.
   - **Limits.** The prelude only. Nothing in the one library reads the variable.
   - **The choice it guards.** A worker who takes the prelude's knob for a grain of both loops and reductions.
   - **Evidence.** Read in the code, and no run shows it: `Library/CompilerLibrary.fss:357-396`, `nativeHelpers/runtime.java:26`, `runtimeSystem/FortressExecutable.java:53-57`.
   - **Detail.** Section 1.1, H1.
2. **The two powers.**
   - **The fact.** Compiled, `RR64`'s `^` at a `ZZ32` exponent answers different last bits on the two libraries: repeated squaring on the prelude, `Math.pow` on the one library. `0.85^5` is `0.4437053124999999` against `0.44370531249999995`, and `0.99^3` is `0.9702989999999999` against `0.970299`.
   - **Limits.** Two values were run compiled. The 1,990 of 2,000 come from a Java transcription of the body, not a compiled run.
   - **The choice it guards.** Comparing the model's losses across the two libraries bit for bit.
   - **What decides it.** P-162 decides the binding.
   - **Evidence.** `explorations/compile-ladder/plan-41/probes/prelude-harvest/PowProbe.fss` and `run-powprobe.sh`, on `eaf3b4ebc5`, base40b, a shared machine of 4 CPUs.
   - **Detail.** Section 3.1.
3. **No api under another name.**
   - **The fact.** No api of the one library is implemented by a component of another name, `Executable` aside. So R-320 does not stand on the switch-over's run.
   - **Evidence.** Read: every `Library/*.fsi` and `ProjectFortress/LibraryBuiltin/*.fsi` has a `.fss` of its name.
   - **Detail.** Section 2(g).
4. **The sample.**
   - **The fact.** On `eaf3b4ebc5`, 38 of 40 non-`XXX` compiled tests drawn at random from `compiler_tests/` pass unchanged when compiled and run under the one library (`FORTRESS_LIBRARY=one`), judged by their own `.test` verdicts.
   - **The two that fail.**
     - `Compiled90`, whose third program imports `CompilerSystem`;
     - `ExportVarRungX`: 'Variable 'shared' not found.' (R-343).
   - **Limits.**
     - A sample of 40, about a 95% interval of 83% to 99%.
     - `compiler_tests/` only; the `XXX` tests an
~~~~

## [S8] explorations/compile-ladder/rung-export-var/REPORT.md, "The measurement that separates them"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-export-var/REPORT.md#The measurement that separates them'`

explorations/compile-ladder/rung-export-var/REPORT.md:63-119, 4248 bytes, cut at 2500.

~~~~
## The measurement that separates them

The batch record states that exported *functions* "do link across differing api
and component names" and that the variable's class-name failure is therefore
variable-specific. That is not what the tree does. Three probes settle it
(`probes/probes-preedit.txt`, `probes/link-and-walk-preedit.txt`):

| probe | shape | base tree |
|---|---|---|
| `probes/FnApi.fsi` + `FnLib.fss` + `FnMain.fss` | an exported **function**, api and component named differently | `NoClassDefFoundError: FnApi` (`probes-preedit.txt:29`) |
| `probes/P8*` | an exported **mutable variable**, named differently | `NoClassDefFoundError: P8Api$shared` (`:96`) |
| `probes/P9*` | an exported **immutable variable**, named differently | `NoClassDefFoundError: P9Api$shared` (`:163`) |
| `probes/SameVarApi.fsi` + `SameVarApi.fss` + `SameVarMain.fss` | both, api and component **same name** | immutable `fixed = 11` prints; mutable dies `NoSuchFieldError: Class SameVarApi$shared does not have member field 'FZZ32 ONLY'` (`:218-231`) |
| `probes/ObjVarApi.*` + `ObjVarMain.fss` | an exported **immutable variable of an object type**, same name | `data.size = 5`, exit 0 (`link-and-walk-preedit.txt:42-44`) |

A function fails exactly as a variable does, with the same exception and the same
cause: `packageAndClassName` is the *component's* name (`CodeGen.java:390`) and
both `functionalRefToPackageClassAndMethod` (`:3761-3818`, via
`idToPackageClassAndName`) and `jvmClassForToplevelDecl`
(`NamingCzar.java:1653-1656`, via `repairedApiName:1673-1679`) resolve a
reference to the *api's* name. Naming a variable's class after the implementing
component would therefore make variables link where functions, types and
singleton objects still do not, and would leave the compiled path incoherent.

Two further probes show the divergence is not even reachable through the real
entry points. `fortress link P8Main` refuses before codegen -- "Could not find an
implementation for API P8Api on path" (`link-and-walk-preedit.txt:4-9`) -- and so
does the **interpreter**: `walk FnMain.fss`, `walk P8Main.fss` and
`walk P9Main.fss` all print the same message (`:45-60`). So the
`NoClassDefFoundError` of ledger R-320 is reachable only by hand-compiling each
file with `fortress compile`, which is what R1's probe did; through `link` and
through `walk` the failure is one clean diagnostic from the repository, on both
paths. The name coincidence is the *repository's* assumption, not codegen's:
`Link
~~~~

## [S9] explorations/compile-ladder/rung-model-sized-types/REPORT.md, "The runs, before and after"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-model-sized-types/REPORT.md#The runs, before and after'`

explorations/compile-ladder/rung-model-sized-types/REPORT.md:89-142, 4975 bytes, cut at 2500.

~~~~
## The runs, before and after

The before of every check is what the record gives for the base's code (POSITIONS.md, "No re-measuring what the record holds."), each report's "In short" and section 4 and this rung's brief: the quick checks 7 of 7 with today's values, the full checks 40 of 40, C5's check 14 of 14. Only F-58's command ran on the base, as the brief's step 1 asks. Machine for every run: 4 CPUs, `Intel(R) Xeon(R) Processor @ 2.30GHz`, 2300.000 MHz, family 6, model 173, boot 2026-12-10T20:52Z, OpenJDK 25, `FORTRESS_THREADS=1`, each run under `nice -n 19` beside another rung's agent.

**The three quick checks under walk**, on `cbcf11f28c` (`explorations/coordinator/tools/mg-run.sh /home/user/fortress-model-sized-types/tmp/mg z`):

    rc=0 secs=36 MicroGptFlatQuick total=19 step2=4934ms threads=1 load=1.53 jvms-beside=2 | Intel(R) Xeon(R) Processor @ 2.30GHz ...
    rc=0 secs=45 MicroGptAplQuick total=21 step2=4960ms threads=1 load=3.54 jvms-beside=1 | ...
    rc=0 secs=22 MicroGptQuick total=14 step2=4306ms threads=1 load=4.11 jvms-beside=0 | ...
    all 3: secs=103 passed=3 of 3 | under P-30's two minutes

Each `VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS`, with today's values: step 1's loss 3.365966947584851, diff 0.0; the gradient 1.1102230246251565E-16; after Adam 2.7755575615628914E-16 (C5's 1.942890293094024E-16); step 2's loss 3.4242727838717717, diff 4.440892098500626E-16.

**The full checks under walk**, on `cbcf11f28c` (`explorations/coordinator/tools/mg-run.sh /home/user/fortress-model-sized-types/tmp/mg-full z full`):

    rc=0 secs=613 MicroGptFlatCheck total=599 step2=5904ms threads=1 load=1.77 jvms-beside=2 | ...
    VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS
    rc=0 secs=623 MicroGptAplCheck total=603 step2=5591ms threads=1 load=1.82 jvms-beside=0 | ...
    VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS
    rc=0 secs=30 MicroGptQuick total=16 step2=4609ms threads=1 load=7.85 jvms-beside=4 | ...
    all 3: secs=1267 passed=3 of 3

(The full mode runs C5's quick check third, as C5 has no fuller check: 7 of 7 again.)

The five training losses of batch 1, the same in both full checks: 3.365966947584851, 3.4242727838717717, 3.177802125458052, 3.0663556842241975, 3.2208830897506235; batch 4's loss 3.28664155669517, diff 0.0; the worst finite difference 4.1643561038764987E-10 (document 0) and 6.09268295537202E-10 (batch 4), under 1e-8, in both.

**C5's check beside C4 under walk**, on `cbcf11f28c` (`bash explorations/run-c5/fable/walk.sh /home
~~~~

## [S10] explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md, "F-58's command, step by step"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md#F-58's command, step by step'`

explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md:385-413, 4154 bytes, cut at 2500.

~~~~
## F-58's command, step by step

`explorations/compile-ladder/rung-model-vocabularies-checker/probes/f58.sh`, F-58's command (`explorations/compile-ladder/plan-31/probes/model-closure/run.sh check <out> <dir> <tree>/Library/FortressLibrary.fss <targets>`, counted by `plan-39/probes/static-hyperparameters/sites.py`), laid out as the planner's probe ran it (its note, section 1); C5 laid out as `explorations/run-c5/fable/walk.sh` lays it out. Distinct sites per file; "crash" is the driver's `DECL-CRASH`, which `sites.py` does not count.

| program, file | planner (5591d372a1) | R-1401 `d78f3e4b8f` | step 2 `86ef9bc8c1` | step 3 `c55b562091` | step 4 `2bf480581b` |
|---|---|---|---|---|---|
| C4 `FlatArrays` | 31 | 31 | 7 | 0 | 0 |
| C4 `FlatData` | 2 | 2 | 2 | 2 | 2 |
| C4 `MicroGptFlat` | 8 | 8 | 8 | 8 | 0, and 3 crashes |
| C4 `MicroGptFlatQuick` | 0 | 0 | 0 | 0 | 0 |
| APL `FlatArrays2` | 41 | 41 | 19 | 0 | 0 |
| APL `FlatData2` | 2 | 2 | 2 | 2 | 2 |
| APL `AplMg` | 4 | 4 | 0 | 0 | 0 |
| APL `AplMgSyntax.fsi` | 2 | 2 | 2 | 2 | 1 (two declarations) |
| APL `MicroGptApl` | 3 | 3 | 3 | 3 | 0, and 2 crashes |
| APL `MicroGptAplQuick` | 0 | 0 | 0 | 0 | 0 |
| C5, four components | 0, and 1 crash | 0 | | | (0: `d78f3e4b8f` stands) |

Every count is a floor: the checker reports nothing in a declaration after its first refused call (F-58).

### The sites left on the final tree, by file, line and cause

- `explorations/run-c4/src/FlatData.fss:63:11`, `:97:70`; `explorations/apl/mg/FlatData2.fss:66:11`, `:100:70`: 'Could not check call to function parseRow - [\nat s\](String, Vector[\RR64,s\], ZZ32)->ZZ32 is not applicable to an argument of type (String, Array[\RR64,ZZ32\], ZZ32).' The loaders' `parseRow`, question Q1's default: a model line shown as a diff (`plan-40/model-diff.md`, section 1), not changed.
- `explorations/run-c4/src/MicroGptFlat.fss:25-28` (`rmsn_b`), `:46-67` (`step`), `:70-76` (`adam`): '@@TC DECL-CRASH FnDecl ... CompilerBug ... Library/FortressLibrary.fsi:1622:7-10: I is not in the kind env [][][]' (`adam`: at `:294:14-16`). Each is a refused call reported by R-1346's internal error: `rmsn_b`'s `dy - y ((y DOT dy) / |y|)` (`:27`), `step`'s `gather(wte, ids) + gather(wpe, pos)` (`:52`), `adam`'s `beta1 m + (1 - beta1) g` (`:72`): `-` and `+` between two arrays without sizes. Reserved points, below.
- Three probes in a folder beside copies of the vocabularies name the refused call behind each internal error (`FORTRESS_LIBRARY=one bin/fortress type
~~~~

## [S11] explorations/compile-ladder/rung-model-sized-types/SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-model-sized-types/SKEPTIC.md#Findings and fixes'`

explorations/compile-ladder/rung-model-sized-types/SKEPTIC.md:54-62, 2361 bytes.

~~~~
## Findings and fixes

All three are corrections of the record, settled by the brief ("For the landing": "Quote in record.md each sentence of theirs that your change makes false"; item 9 of the skeptic's checks; the skill's `records.md`: "If your work changes what a row says, write the row's whole new line"). None is contested.

1. **`a024d3d6e0`: record.md quotes the sentences of F-59 and F-364 that decision D makes false.** F-59 says: "The flat program of the model has one clause-form sum, `∑[j <- 0#i] matCount(j)` in `matOffset` of `explorations/run-c4/src/MicroGptFlat.fss`." F-364 says: "the flat program's one clause-form sum does not (F-59)". The diff removes `matOffset` with the layout table. `grep -n '∑\|SUM' explorations/run-c4/src/MicroGptFlat.fss` now prints only `:25` (`∑ e`) and `:44` (`∑ vm`), two sums over arrays. Each false sentence is quoted with the words that make it true.
2. **`52c0579120`: record.md gives R-286 and R-1002 whole new lines.** The diffs move the lines that these two rows cite, and record.md listed both as unchanged. R-286 cites the `*` rule at `explorations/apl/mg/AplMgSyntax.fsi:234`, now at `:238`. It also cites `pow` at `AplMg.fss:37`: `pow` was at `:38` on the base and is at `:40` now. R-1002 cites lines 50 and 51 of `explorations/run-c4/src/FlatArrays.fss`, the two postfix `^T` declarations, which are now at `:47` and `:48`. R-286's notes have no room for a note: with one, they would hold 809 characters, over the limit of 700. So each row gets a whole line with its citations moved, linted: `ledger.py check: .../rows2.txt, 2 rows, 0 fail the template`.
3. **`0d84dde35a`: two sentences of REPORT.md.** The precedent line cited the base's `explorations/run-c5/src/AdamC4.fss:5`, the shim's import. The shim's renaming of C4's members is at `:6-7`. The report also said that a `diff` of the two full checks past their headers shows three lines only. It shows the component's name, three imports, the title line, the path and the name in the `fail` line, as it does on the base.

The worker's account of its decisions is left as written. I differ from it in one place. REPORT.md and its FACTS entry say "no compiled run measured here", which is true of the worker's own runs. My compiled run above is in this file only, because rung D's work on R-1300 can change that stop on the merged tree.
~~~~

## [S12] explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md:9-27, 4469 bytes, cut at 2500.

~~~~
## What changed and why

Fourteen of the section's seventeen rows are fixed, each test first, failing on the base and passing on the final tree; R-1362 and R-1370 were not started, and R-1390's fix was tried and withdrawn (below). One launch worked the rung.

| row | commit | member | test |
|---|---|---|---|
| R-1373 | 67429db1da | `numeralMeeting`'s fallback: the narrowest of the typed values' types, the default and their coercion targets that each typed value is substitutable for and each numeral converts into; else `numeralsAtDefault`, each numeral at its default and the join's type the join of the typed types and that default; `joinInto` coerces a typed result into the meeting type | `compiler_tests/TypecaseSelectorNumeralBesideValue` (promoted) |
| R-1381 | 8618e2aadd | `checkApplicableWithCoercion`: a type parameter that numerals alone fix takes their default also under an expected type, unless the declared return type mentions it other than as its whole type; that attempt is made without the expected type | `one_library_tests/XXXIdentityNumeralAtDeclaredTypeRefused` (refusal) |
| R-1380 | a8c7f28ed9, b82590b0f2 | `preDefault`: a tuple argument at a tuple parameter type stands element by element; `numeralMeeting` takes the element types of a typed tuple argument | `one_library_tests/PairOrderNumeralsOfTwoDefaults`; `PairOfNumeralsEqualsPair` and `OneLibraryRunPairWithNumeralsEquality` (promoted) |
| R-1375 | 028df7f6fd | `IntegerLiteralFoldingVisitor.written`: a negative radix-point constant written as one numeral under its minus, as a written `-0.5` is | `one_library_tests/FoldedNegativeConstantAtRR32` (promoted) |
| R-1374, R-1378 | 599ce9f8a0 | `STypeChecker.placedAt`: `foldedQuotientAt` reads the operands through their conversions, `roundedQuotientAt` rounds a quotient whose operands are not exact once into `RR64` or `RR32`, `arrayLiteralAt` checks a literal again at an array parameter type; the argument admission of `checkApplicableWithCoercion` and `checkApplicableWithoutInference` tries it last | `one_library_tests/OneLibraryFoldedQuotientBeyondBinding` (promoted), `ArrayLiteralArgumentWiderElement` |
| R-1379 | 1e1d09600b | `CoercionOracle.rejects`: a numeral coercion's domain excludes every type but a numeral type, so `ZZ64` is no less specific than `QQ` and the promotion of a `ZZ32` and a `ZZ64` finds `ZZ64`; `checkApplicableWithCoercion` reads a tuple argument at a tuple parameter element by element | `one_library_tests/InferTupleMixedWid
~~~~

## [S13] explorations/compile-ladder/rung-checker-numeral-places/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-numeral-places/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-numeral-places/REPORT.md:13-22, 4193 bytes, cut at 2500.

~~~~
## What changed and why

Six code commits on `wip/rung-checker-numeral-places`, each with its tests:

1. `73e7e6dc5b`, the leaf (R-1151, R-1334, R-1328). The numeral cases convert at an expected type that declares a coercion from the numeral type (`numeralAt`, `Misc.scala:1010`, called at `:492`, `:497`), by `buildCoercion` with its range check; out of range, the numeral stays and its place refuses it as before. `SArrayElement` and `SArrayElements` pass the expected array type's element type to their elements and rows (`:870`, `:906`, `arrayElementType` `:1017`). A negated numeral at a library type whose constant the code generator does not sign, `QQ`, takes the type's prefix minus on the coercion of the numeral as written (`CoercionOracle.scala:219`, `NumeralConversion.signedConstant` `:621`); the integer and float types keep the code generator's signed constant, so `-2147483648` at `ZZ32` is not a minus on an out-of-range 2147483648.
2. `75062cf8af`, every result position (R-963, R-1326). `STry` checks its block and catch clauses at the try's expected type (`Misc.scala:823`); `forAtomic` takes the expected type of an atomic block and an atomic or tryatomic expression (`:152`); a typecase's selector is a place that fixes no type (`:692`). A comprehension whose expected type is not itself its big operator's instance tries each of its static arguments (`Functionals.scala:686`), so `List[\RR64\]` gives `BIG <||>[\RR64\]`.
3. `5a25387c25`, one meeting rule (R-1295, R-1327, R-978, R-1325, R-1324). `numeralMeeting` (`Functionals.scala:1495`): every result a numeral, their narrowest default; else the typed results' join where each numeral converts into it; else the default where it holds each typed result; else none. `resultLeaves` (`:1586`) is the one collector of a join's results, in place of `joinNumerals` and the shape list of `numeralResult`, and adds `typecase` and `label` with its exits; `joinInto` rebuilds those two (`:1657`, `:1663`); `defaultNumeral` (`:1471`), the untyped array literal (`Misc.scala:1032`) and `preDefault`'s groups at a bare type parameter (`Functionals.scala:1777`, `:1791`) all meet by it; `mayDefault` reaches every join (`:1701`).
4. `e58a22eaf2`, R-980's and R-1316's checker halves. `NumeralConversion.infiniteDefaults` (`CoercionOracle.scala:754`), called once a component is checked beside `numberRefusals` (`impls/Decls.scala:88`), refuses each radix-point numeral still at its own type that rounds to an infinity at `RR64`. `foldedQu
~~~~

## [S14] Specification/advanced-lib/comparison.tex, "Top-level Total Comparison Values"

`facts-extract.sh 'doc:Specification/advanced-lib/comparison.tex#Top-level Total Comparison Values'`

Specification/advanced-lib/comparison.tex:101-202, 4823 bytes, cut at 2500.

~~~~
\section{Top-level Total Comparison Values}

%% LessThan: TotalComparison
%% EqualTo: TotalComparison
%% GreaterThan: TotalComparison
\Variable{\EXP{\TYP{LessThan}\COLON \TYP{TotalComparison}}}
\Variable*{\EXP{\TYP{EqualTo}\COLON \TYP{TotalComparison}}}
\Variable*{\EXP{\TYP{GreaterThan}\COLON \TYP{TotalComparison}}}

The immutable variables \TYP{LessThan}, \TYP{EqualTo}, and \TYP{GreaterThan}
have as their values the three total comparison values
that respectively signify whether a left-hand comparand is less than,
equal to, or greater than a right-hand comparand.
They are top-level variables declared in \library.



\Trait{Fortress.Standard.Comparison}

When the comparison operator \OPR{CMP} is applied to values belonging
to a partial order, rather than a total order, it typically returns a value
of type \TYP{Comparison}, which includes the three values
\TYP{LessThan}, \TYP{EqualTo}, and \TYP{GreaterThan} of type
\TYP{TotalComparison} and also a fourth value, \TYP{Unordered}.

This trait, like trait \TYP{TotalComparison}, supports an associative operator \OPR{LEXICO} that
is useful for supporting lexicographic comparison of ordered sequences;
the trick is to compare the sequences elementwise and then to use the
\OPR{LEXICO} operator to reduce the sequence of comparison results.
Note that \TYP{EqualTo} is the identity for \OPR{LEXICO},
and all other comparison values are left zeroes for \OPR{LEXICO}.


%% value trait Comparison
%%     extends { IdentityEquality[\Comparison\],
%%               Associative[\Comparison,LEXICO\],
%%               HasIdentity[\Comparison,LEXICO\],
%%               HasLeftZeroes[\Comparison,LEXICO\] }
%%     comprises { TotalComparison, Unordered }
%%   opr LEXICO(self, other: Comparison): Comparison
%%   isLeftZero(_: Operator[\LEXICO\]): Boolean
%%   opr ===(self, other: Comparison): Boolean
%%   getter hashCode(): ZZ64
%%   toString(): String
%% end
%%
%% Unordered: Comparison
\begin{Fortress}
\(\KWD{value}\;\;\KWD{trait}\:\TYP{Comparison}\)\\
{\tt~ ~ ~ ~}\pushtabs\=\+\(    \KWD{extends} \{\, \null\)\pushtabs\=\+\(\TYP{IdentityEquality}\llbracket\TYP{Comparison}\rrbracket,\)\\
\(              \TYP{Associative}\llbracket\TYP{Comparison},\OPR{LEXICO}\rrbracket,\)\\
\(              \TYP{HasIdentity}\llbracket\TYP{Comparison},\OPR{LEXICO}\rrbracket,\)\\
\(              \TYP{HasLeftZeroes}\llbracket\TYP{Comparison},\OPR{LEXICO}\rrbracket\,\}\)\-\\\poptabs
\(    \KWD{comprises} \{\,\TYP{TotalComparison}, \TYP{Unordered}\,\}\)\-\\\popt
~~~~

## [S15] explorations/compile-ladder/rung-library-numbers-comparisons/REPORT.md, "What changed and why, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-numbers-comparisons/REPORT.md#What changed and why, row by row'`

explorations/compile-ladder/rung-library-numbers-comparisons/REPORT.md:13-22, 3064 bytes, cut at 2500.

~~~~
## What changed and why, row by row

1. R-881 (698942eece). `opr DIVREM(self,b:I):(I,I) = (self DIV b, self REM b)` and `opr DIVMOD(self,b:I):(I,I) = ((self - (self MOD b)) DIV b, self MOD b)` on `Integral[\I\]`, Library/FortressLibrary.fss:786-787, with their api lines at Library/FortressLibrary.fsi:493-494 (fork N1). The bodies are the operators chapter's definitions: `(m - m MOD n) DIV n` is the floor quotient, since `m - m MOD n` is a multiple of n. Test: tests/XXXDivRemDivModWalk.fss promoted to tests/DivRemDivModWalk.fss (git mv), with basic-integers.tex:519-522's four rows of each.
2. R-579 (57e8c84d25). The api's Integral states `opr |\self/|: I`, `opr |/self\|: I` and `round(self): I` (Library/FortressLibrary.fsi:509-511), which its component declares (Library/FortressLibrary.fss, trait Integral). Test: one_library_tests/OneLibraryIntegralBrackets (a ZZ32 variable's two brackets and round). The numeral's brackets are not fixed by it: see "A row that is not small".
3. R-456 (3e32d7dd7c). LessThan's `opr CMP(self, other:TotalComparison)` answers LessThan (Library/FortressLibrary.fss:189), GreaterThan's GreaterThan (:201), as their own `<` (:191, :202), EqualTo's CMP and the prelude (CompilerBuiltin.fss:1511, :1531) give. Test: tests/ExclusionRemainderRungH.fss:24, :25, :29, :30 and :55 rewritten to the answers that agree with `<`.
4. R-457 (2c0cfc63cb). `opr LEXICO(self, other:Unordered): Comparison = self` in TotalComparison (Library/FortressLibrary.fss:179) and `= other` in EqualTo (:215), with api lines at Library/FortressLibrary.fsi:137 and :170. Test: tests/XXXLexicoUnorderedRungH.fss promoted to tests/LexicoUnorderedWalk.fss, with EqualTo LEXICO Unordered added.
5. R-140 (d3b2e9f5a1). strToFloat (Library/FortressLibrary.fss:4869-4877) strips and remembers a leading `-`, sums the digits under `SUM[\ZZ\]` with `ten: ZZ = 10` and `big` of each digit, and negates the quotient before `.asRR64`. Test: tests/StrToFloatWalk.fss ("-1.5", a 17-digit whole mantissa, a 17-digit mantissa with a fraction, "3.25"). tests/FlatTowerRungF.fss:128 stays and passes.
6. R-332 (b3a35d4f64). `getter isNothing(): Boolean = NOT self.holds` in value trait Maybe (Library/FortressLibrary.fss:1829), and `getter isNothing(): Boolean` in its api (Library/FortressLibrary.fsi:1081). Test: tests/MaybeIsNothingWalk.fss.
7. R-431 (0e1b6430ce). genZZ's perturb recurses on `obj RSHIFT 32` (Library/QuickCheck.fss:322), ZZ's `RSHIFT(self, b: ZZ32): ZZ` (Library/FortressLibrary.fsi:7
~~~~

## [S16] explorations/compile-ladder/rung-walk-overloading-getters/REPORT.md, "What changed and why, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-overloading-getters/REPORT.md#What changed and why, row by row'`

explorations/compile-ladder/rung-walk-overloading-getters/REPORT.md:11-26, 8882 bytes, cut at 2500.

~~~~
## What changed and why, row by row

Commits on `wip/rung-walk-overloading-getters`, oldest first: 72281c1aca (R-1385), a5d5256a5b (R-1386), d2bcd4a3de (R-1367's `bool` half), a840981315 (R-1423), 4971b81302 (R-1424), e4ad3a05d0 (R-1429), bf73edbb4a (R-1392), b45ff13166 (expected failures for R-1393, R-1394, R-1395, R-1360), 88feb07c20 (two corrections that the whole suite asked for, R-1385 and R-1386).

1. **R-1385, fixed.** `OverloadedFunction.OverloadComparisonResult.completeOverloadingCheck` now refuses a pair of a top-level function, plain or generic, and a functional method whose declared domain holds the function's (`topLevelInsideFunctionalMethod`, `topLevelFunction`, called through `refuseTopLevelInsideMethod`), with the message the existing generic-trait case gave, 'the top-level function is more specific than the functional method'. It runs after every other reading of the pair, so a pair that another rule refuses keeps that rule's message (`tests/GenericInsideTraitMethodReturnRuleWalk`, 'fails the Return Type Rule'). The parameter-by-parameter check had passed the plain pair because it reads the object `Pl` as excluding the trait `Plain` (R-697's reading), and the generic pair because `T extends SubPlain` is ordered below `Plain`. Tests promoted: `XXXPlainInsideTraitMethodRefusedWalk` to `PlainInsideTraitMethodRefusedWalk`, `XXXGenericInsidePlainTraitMethodRefusedWalk` to `GenericInsidePlainTraitMethodRefusedWalk`.
2. **R-1386, fixed.** `OverloadedFunction.Factory.make` (a top-level call's written static arguments) instantiates each generic declaration whose static parameters take the arguments, as before, and of two instances whose domains are equal keeps one whose header bounds and own `where` clause the arguments meet (`boundsHold`) beside one whose bounds they do not, and otherwise the one whose declared domain lies strictly inside the other's (`declaredStrictlyInside`), as `DottedMethodApplication.genericOverloadsAt` does for a dotted call. Test promoted: `XXXGenericWrittenBoundsTopLevelWalk` to `GenericWrittenBoundsTopLevelWalk`.
3. **R-1367, its `bool` half fixed, its `opr` half reported.** `FTraitOrObject.unifyNonVarGeneric` passes a `bool` static argument to `unifyStaticArg`, and `Bool.unifyStaticArg` binds the `bool` static parameter the declared type writes, as `IntNat` binds a size. The `opr` half is not small: inference skips an instance's `opr` arguments (`getTypeParams()` leaves them out, `FTraitOrObject.java:300`), `FTypeOpr.uni
~~~~

## [S17] explorations/compile-ladder/rung-library-scalar-float/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-scalar-float/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-library-scalar-float/REPORT.md:15-23, 2134 bytes.

~~~~
## 1. What changed and why

**R-1343, `strToFloat`'s exponent** (`Library/FortressLibrary.fss:4905-4922`). The base summed the code points of every character but a sign and the point, so `E`, `-` and the exponent's digits were read as digits, with no error: `strToFloat("4.760494799422893E-5")` was 4.760494799422895. The function now splits the string at the first `E`, else the first `e`, into a mantissa and an exponent read by `strToInt` (which reads `+` and `-` as the sign); it sums the mantissa's digits into an exact `ZZ` as before, and divides by `10^(|frac| - ex)` or multiplies by `10^ex` into one exact `QQ` quotient before its one `.asRR64`. A string without `E` or `e` takes the old path unchanged.

**R-1355, fork L1's refusal** (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:489-527`, `:529-556`). Section 3.

**R-1342, the sized scalar extension** (`Library/FortressLibrary.fsi:2867-2890`, `Library/FortressLibrary.fss:3313-3343`). `+`, `-`, `MIN` and `MAX` between a `Matrix[\T,n,m\]` and a `T`, either way round, eight declarations in the api's scalar extension block, its comment rewritten, and eight bodies in the component after `Matrix`'s scalar `DOT` and juxtaposition, each `cast[\Matrix[\T,n,m\]\](me.map[\T\](fn (e: T): T => e + other))` and alike, the form of `Matrix`'s own `+`, `-` and `scale` (`Library/FortressLibrary.fss:3132-3137`). `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, `Matrix`'s own bound, with `StandardMin[\T\]` or `StandardMax[\T\]` added for `MIN` and `MAX`. The eight at a `Vector[\T,n\]` are left out: section 4. The block's note on `-` (`Library/FortressLibrary.fsi:2875-2877`) now says that `-` is the only operator whose two orders differ, as the block holds sixteen.

**R-1263, `String`'s `||`** (`Library/FortressLibrary.fsi:2658-2660`). The api's trait `String` declares `opr ||(self, b:(Any,Any,Any,Any)):String` and the five- and six-element forms, the component's three (`Library/FortressLibrary.fss:4727-4732`). `FlatString`, compiled against the api, now implements them, and the compiled `println(a: Any)`'s `"" a` finds them.
~~~~

## [S18] explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md, "R-1382"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md#R-1382'`

explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md:25-29, 1623 bytes.

~~~~
### R-1382

`toMethodArrows` built a dotted arrow's domain as `(self, p1, ..., pn)` before the trait's static arguments were put in, so `Wide[\I\]`'s `m(x: I)` at `I = (ZZ32, ZZ32)` read `(Wide[\(ZZ32, ZZ32)\], (ZZ32, ZZ32))`, a pair, beside `Pairs`'s `m(a: ZZ32, b: ZZ32)` at `(Pairs, ZZ32, ZZ32)`, a triple; the two excluded each other by their lengths, and the Meet Rule was never read. A dotted call passes its arguments as one tuple, so the two take one parameter type, as `paramsWithoutSelf` already reads them for inheritance. Spread after the replacer, they meet at no declaration of the object and are refused; an object that declares `m(a: ZZ32, b: ZZ32)` at the meet is accepted.

`compiler_tests/BridgeTieByPlaceCompiled` became this refusal's test (fork C1): its twelve objects `Both1()` to `Both12()` all held the refused pair (`BridgeTieByPlaceCompiled.fss:26-37` at the base), so none could stay. The new program keeps `Wide`, `Pairs` and their marks, one object `Both` that the rule refuses, and one object `Met` that declares the meet and is accepted. The place order of a bridge's candidates (`CodeGen.PLACE_ORDER`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1359`) has no JUnit test: `grep -rln PLACE_ORDER ProjectFortress/src` prints `CodeGen.java` alone and no `*JUTest.java`; the section's "keeps its JUnit test, run 3's" names a test that run 3 set aside (`reviews/batch-39c-review.md`, "`compiler_tests/BridgeTieByPlaceCompiled`, judged against P-102, P-103 and P-180"). `CodeGen.java` is rung D's file in this run, so the test is not written here (For the curator, below).
~~~~

## [S19] explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md, "R-1395, the checker's half"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md#R-1395, the checker's half'`

explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md:35-37, 481 bytes.

~~~~
### R-1395, the checker's half

`domainApart` read a method's own static parameters by `getStaticParameters(f, false)`, so `O`'s `m[\U\](u: U) where { U extends A }` had the domain `[\U\]U` and did not lie below `T`'s `[\U extends A\]U`: 'The inherited abstract method m[\U extends A\](u:U):String from the trait T has no concrete implementation in the object O'. It now reads them as the overloading check does (F-250), and the program compiles and runs. Walk's half is rung W1's.
~~~~

## [S20] explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md:22-34, 4561 bytes, cut at 2500.

~~~~
## 1. What changed and why

**R-786, bounds that exclude.** The exclusion test's bounds reading (`TypeSchemaAnalyzer.emptyWithBounds`, called by `meetEmptyWithBounds` from `OverloadingOracle.excludes`, `ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala:367`) unifies the meet of `[\T extends Red\]Box[\T\]` and `[\U extends Blue\]Box[\U\]` into one parameter bounded by both, and then asked only whether the body is below Bottom; `Box[\T'\]` is not, so the pair stayed refused, 'Invalid overloading of tint'. Now each disjunct is also empty where a parameter of the bounds substitution has bounds whose meet is Bottom (`noInstance`, `TypeSchemaAnalyzer.scala:529-536`): no static argument is Bottom (P-48; `Papers/Variance/rules.tex:159`, the E-Sub premise `γ ≠ Bottom`), so the existential has no instance. `XXXExclusionBoundsMeetAtObject`, whose bounds `A` and `B` meet at an object `C`, stays refused.

**R-1037, a method redeclared on a second path.** `checkProvider` read each dotted method's arrow with its self type as receiver (`toMethodArrows`); in a self-typed trait that is `P[\O\] & O`, so `Top[\Second\].m` and `Again[\Second\].m` had equivalent arrows, and the No Duplicates test in `checkOverloading` refused them, 'There are multiple declarations of m with the same parameter type: (Second)'. Each dotted arrow now keeps beside it, by identity, its arrow with the plain declaring type as receiver (`toMethodArrowsWithReceivers`, `withDeclaredReceiver`, refactored out of `declaredReceiverArrow`); two equivalent arrows whose plain receivers are strictly ordered are no duplicates, and their return types are checked on the plain receivers, one way (`lowerByReceiver`, `OverloadingChecker.scala:257-273`, `:724-725`, `:784-786`). The plain diamond already passed so, the receivers `Top` and `Again` being ordered. The brief cites `OverloadingChecker.scala:329`; that line is `checkDuplicatesBesideLibrary`'s message, against the library; the refusal of the diamond is `checkOverloading`'s, at `:682` on the base, found by its words.

**R-871, a where-bounded static parameter.** The overloading check built a functional's arrow from its header's static parameters alone (`getStaticParameters`), so `h[\U\](u: U) where { U extends A }` beside the same with `B`, `A excludes { B }`, read as two declarations at `U`, 'There are multiple declarations of h'; R-1314's pair `f[\T\](x: T) where { T extends A }` beside `f[\U\](x: U)` likewise. `boundedStat
~~~~

## [S21] explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md, "R-1426, then R-1300 (fork D1)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md#R-1426, then R-1300 (fork D1)'`

explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md:30-48, 3014 bytes, cut at 2500.

~~~~
### R-1426, then R-1300 (fork D1)

The handler that the `lazyInit` writer emitted stored the caught error in local 0, `this`, and called `InstantiatingClassloader.eep`, whose class the instantiating class loader loads a second time ('Second classloader detected!!'), so the error left `lazyInit` with the monitor held and the program saw 'IllegalMonitorStateException' (R-1426). The handler now covers only the code between `MONITORENTER` and the store of `initFlag`, and is `aload 0; monitorexit; athrow`, the exception on the stack, as javac's handler for a synchronized block is; the class writer computes the frames (`ClassWriter.COMPUTE_FRAMES`, `CodeGen.java:482`), and the class passes the JVM's verifier (on by default for every class that the instantiating loader defines; every run below ran with it). The way that rung R named beside it, the loader leaving `InstantiatingClassloader` to the system loader, was not needed. With the handler alone, R-1300's program died with its first error:

    $ echo "Expected failure: with the handler's change alone, ... run red with StringIndexOutOfBoundsException ..."; ONE_JVM=1 .../junit.sh h1426 ProjectFortress/compiler_tests TupleStaticArgDispatchCompiledLink.test TupleStaticArgDispatchCompiled.test   (22:20:21Z)
    . run ProjectFortress/compiler_tests/TupleStaticArgDispatchCompiled (403ms) REACHED
    java.lang.StringIndexOutOfBoundsException
    Caused by: java.lang.StringIndexOutOfBoundsException: Range [0, -1) out of bounds for length 7

and by hand (`bin/fortress run TupleStaticArgDispatchCompiled`, rc=1): `at com.sun.fortress.runtimeSystem.InstantiatingClassloader.instantiateTupleRTTI(InstantiatingClassloader.java:1905)` from `at TupleStaticArgDispatchCompiled$PairHolder$RTTIc.lazyInit(...)`, where the base printed 'java.lang.IllegalMonitorStateException' (section 2). Then R-1300: the two factory owners, `Tuple*N` and `Arrow*N`, are named `Naming.stemClassToRTTIclass(...)`, the RTTI class `Tuple*N$RTTIc`, as `MethodInstantiater.rttiReference` names them (`MethodInstantiater.java:135`).

Decision D's probe `WholeAssign2D.fss` (`m[:] := n`), run once compiled on the one library after R-1300 (`FORTRESS_LIBRARY=one bin/fortress link WholeAssign2D.fss; bin/fortress run WholeAssign2D`, rc=1), passes R-1300's wall and dies at the next:

    FAIL: Can't assign indexed with bounds ([0,1] BY [0,1])
     to differently-sized subarray ([0,1] BY [0,1])
    FortressException: class fortress.FortressLibrary$FailCalled with stri
~~~~

## [S22] explorations/compile-ladder/rung-codegen-walls/REPORT.md, "1. What changed, and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-codegen-walls/REPORT.md#1. What changed, and why'`

explorations/compile-ladder/rung-codegen-walls/REPORT.md:9-18, 3509 bytes, cut at 2500.

~~~~
## 1. What changed, and why

Three changes in `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, and one helper that the second needs, nothing else of the original tree:

- `generateTypeReference`, its `AnyType` branch (base `:5795-5796`, now `:5845-5851`): it was empty and fell through to the throw 'Only handling some static args of generic types in extends clause' (base `:5802`). It now calls `generateTypeReference` with Any's own name, `NodeFactory.makeId(span, WellKnownNames.anyTypeLibrary(), WellKnownNames.anyTypeName)`, and no static arguments, and continues, as the `TraitType` branch does for a trait (`:5835-5837`). For a name without static arguments the method emits `GETSTATIC <its RTTI class>.ONLY` (`:5759-5767`), here `fortress/AnyType$Any$RTTIc.ONLY`, the field that the bootstrap class declares (`ProjectFortress/src/fortress/AnyType.java`, `RTTIc.ONLY`). The `BottomType`, `SelfType` and `AbbreviatedType` branches stay empty, each still ending in the throw (`:5833-5834`, `:5843-5844`, `:5852-5853`, throw `:5857`).
- `forTry` (base `:2019-2073`, now `:2019-2087`): the throw 'NYI: Forbid clauses are not yet implemented' (base `:2029-2030`) is gone. After the catch clauses, which are unchanged, each type of the forbid clause is tested in turn, as a catch clause tests its type (`DUP`, `FException.getValue`, `InstantiatingClassloader.generalizedInstanceOf`, `IFEQ`); on a match the exception's value is passed to `throwForbiddenException`. The rethrow (`ATHROW`) and the label `done` move out of the `if (catchClauses.isSome())` block (`:2041`, `:2078-2081`) and are emitted when the try has a catch clause or a forbid clause, so a try with neither emits what it emitted before.
- `throwForbiddenException` (new, `:2089-2122`): with the exception's value on the stack, it finds `ForbiddenException`'s constructor in the api index of `WellKnownNames.fortressLibrary()` (the component's own index when it is that library), takes its parameter type and its result, casts the value to the parameter's class, calls the constructor's static method through `idToPackageClassAndName` and `NamingCzar.jvmMethodDesc`, as a source call of `ForbiddenException(e)` is emitted, wraps the result in an `FException` as `forThrow` does (`NEW`, `DUP_X1`, `SWAP`, `INVOKESPECIAL`) and throws it. The api's own types are named unqualified in its index, so the descriptor is made with the library's api as the default: with the program's api the first run asked for `ForbidC
~~~~

## [S23] explorations/compile-ladder/rung-codegen-runtime-small-defects/REPORT.md, "1. What changed, and why"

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

## [S24] explorations/compile-ladder/rung-codegen-fields-verification/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-codegen-fields-verification/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-codegen-fields-verification/REPORT.md:9-79, 10923 bytes, cut at 2500.

~~~~
## What changed and why

Three of the six rows are fixed, each with its test first and its own commit; three are reported not small (fork X3) and stay open, each with its whole new line in `record.md`.

- **R-1104** (af4710c9e). `forObjectDeclPrePass` put each field of a tuple binding into the object's instance fields with the whole right side as its initializer, unless the right side was a tuple expression of as many elements. A call there was run once per field, and the whole tuple stored into a field of an element type failed verification. A binding whose right side is no such tuple expression is now one entry, `TupleBindingFields`, a `VarCodeGen` whose `assignValue` takes the tuple on the stack, gives each field its element through the tuple's typed getters, then pops it (`CodeGen.java:349-379`); `forObjectDeclPrePass` makes it after its loop over the binding's names (`:5437-5486`). The constructor's code, `instanceInitForObject`, is unchanged: the entry's type is the right side's tuple type, so `forExprsSerial` and `genParallelExprs` evaluate it once and call its `assignValue`, as for any field. A `var` field goes through its cell's `firstWrite`, as before.
- **R-1158** (5ebe827b8). `generateTypeReference` built a tuple or arrow static argument from its elements, but an element that was neither a trait type, a type variable nor `Any` went back to `generateTypeReference` with a null name. The two cases are now `generateTupleTypeReference` and `generateArrowTypeReference`, and each element goes through `generateElementTypeReference`, which handles a trait type, a type variable, `Any`, a tuple and an arrow, and refuses any other with the method's own `CompilerError` ("Only handling some static args of generic types in extends clause") (`CodeGen.java:6899-6904`, `:6983-7034`).
- **R-1258** (fc4c20d5c). `bindElementsAndGenerateClauseBody` bound each top-level name of a clause's tuple pattern to its element and skipped the nested pattern of an element, so a name inside it was compiled as a reference to a top-level variable, a class that does not exist. `bindElements` binds the nested pattern's names to the elements of the element, recursively, keeping the element itself for the element's own name; `namesTupleElements` (with `namesNestedElements`) counts a nested name, so a clause whose element is named `_` binds its nested names too (`CodeGen.java:2788-2844`).
- **R-724** (not small; `Specification/appendices/changes.tex:3150-3153`, 50dc03071). See "R-724" 
~~~~

## [S25] SKEPTIC.md, "The first launch"

`facts-extract.sh 'doc:SKEPTIC.md#The first launch'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 321 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The first launch                            NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The first launch -> no such file: SKEPTIC.md

facts-extract: end of pa

## [S26] SKEPTIC.md, "2. The fix: R-1300's arrow form at no and several parameters (`c11a33b179`)"

`facts-extract.sh 'doc:SKEPTIC.md#2. The fix: R-1300's arrow form at no and several parameters (`c11a33b179`)'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 412 bytes, about 300 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#2. The fix: R-1300's arrow form at no and several parameters (`c11a33b179`) NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#2. The fix: R-1300's arrow form at no 

## [S27] explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md:11-22, 4627 bytes, cut at 2500.

~~~~
## What changed and why

Commits, in order, each a row with its test:

1. `84c0217f7d`, R-1240. `TypeAnalyzer.ancestors` (`TypeAnalyzer.scala:1049-1053`) went through `parents`, which drops every conditional entry (`:981-986`), so a conditional parent was an ancestor at no instance. It now adds `heldConditionalParents(t)` (`:1044-1045`): each conditional parent whose constraints hold at the instance, each constraint read by `holds` (`:1039-1040`) through the subtype relation's own `condition` (`:1029-1035`, its bound parameter widened from `BaseType` to `Type`), a constraint on a type variable that the analyzer does not bind held, as there. Instantiation exclusion's `checkP` (`:553-565`) and the overloading checker's `above` (`OverloadingChecker.scala:146-152`) read it, unchanged. Test: `compiler_tests/XXXConditionalParentExclusionChecker` promoted to `ConditionalParentExclusionChecker` (`.fss` renamed, `.test` rewritten): a link and a run that prints `3`, `run_out_equals=3\n`.
2. `da09461552`, R-1302. Run once after commit 1, the expected-failure test still showed the refusal (below), so the fix is in `checkProvider` (`OverloadingChecker.scala:527-608`). It checked every declaration a provider provides with one oracle at the provider's static parameters. It now walks the provider's hierarchy once (`reach`, `:544-569`), noting for each declarer the sets of conditional entries' constraints under which the provider reaches it; the readings are the closure of those sets under union (`:576`); for each name, the declarations provided in each reading are checked together, with the reading's constraints holding (an analyzer extended by them as a where clause, `:570-573`, `:586-589`, as `heldFor` builds it), a reading that adds no declaration skipped, and a pair refused in an earlier reading reported once (`:598-601`). `typeAnalyzer` and `staticParamsInScope` are swapped for the reading and restored, so `toFunctionalMethodArrows` and the overload memo's key read them. Test: `compiler_tests/XXXOverloadConditionalExtensionChecker` promoted to `OverloadConditionalExtensionChecker`, a typecheck that passes.
3. `98de856308`, R-1252. `TypeAnalyzer.excludesClause` (`:1088-1103`) gathered the `excludes` clauses of every `extends` entry, so a type inherited a conditional parent's clause at every instance. It now follows `parents` only (`:1097`), so its memo (`TraitTable.memoExcludesClause`) stays a function of the type, and the exclusion test's `checkEC` (`:531-538`) reads
~~~~

## [S28] explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md, "5. What the specification settles, and its sentences"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md#5. What the specification settles, and its sentences'`

explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md:151-157, 2896 bytes, cut at 2500.

~~~~
## 5. What the specification settles, and its sentences

- R-1417: `Specification/basic/components/source-code.tex:459-468` now holds, after the sentence that lets a satisfying declaration contain undeclared members, "Each method declaration of a satisfying trait or object declaration that has no body, which is an abstract method declaration (\secref{methods}), and does not include the modifier \KWD{private} must be declared by the exported trait or object declaration.", in the box `revival-export-unexported-abstract` and its entry (`Specification/appendices/changes.tex`, "A method without a body that the API does not export"). The rule is `ExportChecker.allAbstractsMadePublic` (`scala_src/typechecker/ExportChecker.scala:881-893`; Tristan King's `aadfc4befe`, 2012-05-03): checked on R-1417's probe, `FORTRESS_LIBRARY=one bin/fortress typecheck ProbeAbstractMethodNotExported.fss`: 'due to Asbtract method k @ .../ProbeAbstractMethodNotExported.fss:7:3-8:1 is not declared in the API'. The label `revival-export-abstract` was taken (the 2026-10-25 entry on an abstract method of an exported trait, `changes.tex:4869`), so the new one has its own.
- P-184: `Specification/basic/expressions/aggregate.tex:164-180`. Before: "The horizontal dimension of an array is the last dimension mentioned in the array index." After: "The horizontal dimension of a two-dimensional array is the last dimension mentioned in the array index. ... A three-dimensional array expression keeps the indices of its two-dimensional parts and adds the plane as the last index: index 0 is the row, index 1 the position along the row, and index 2 the plane, the dimension that the repeated semicolons separate. Thus [1 2; 3 4;; 5 6; 7 8] holds 2 at index [0,1,0] and 5 at index [0,0,1].", in the box `revival-array-rank-three` and its entry ("The indices of a three-dimensional array expression"). Walk builds it: a scratch program printed 'cube[0,1,0] = 2, cube[0,0,1] = 5, cube[1,0,0] = 3'.
- The reasoning of both changes is here and in the entries; the brief asks for no decision record.
- Sentences made false: none. `grep -rn '~<row>' Specification --include=*.tex` for the rows closed here (1300, 1426, 996, 1357, 1353, 1417) prints nothing; for the rows that stay, `changes.tex:1753` (R-1369) and `:3294` (R-1212) stay true. No passage of the specification speaks of `lazyInit`, a payload object's bridges or the byte orders (`grep -rni "IllegalMonitor\|lazyInit\|payload object" Specification --include=*.tex`)
~~~~

## [S29] Specification-1.0-frozen/basic/components/source-code.tex, "Export Statements"

`facts-extract.sh 'doc:Specification-1.0-frozen/basic/components/source-code.tex#Export Statements'`

Specification-1.0-frozen/basic/components/source-code.tex:288-434, 6638 bytes, cut at 2500.

~~~~
\subsection{Export Statements}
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
the exported and satisfying declarations.
A top-level var
~~~~

## [S30] Specification/basic/components/source-code.tex, "Export Statements"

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

## [S31] apis.tex, "Component and API Identity"

`facts-extract.sh 'doc:apis.tex#Component and API Identity'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 331 bytes, about 200 tokens.
Asked for, and where it is:
  doc:apis.tex#Component and API Identity                    NOT FOUND: no such file: apis.tex.md
Not found (1): doc:apis.tex#Component and API Identity -> no such file: apis.tex.md

facts-extract:

## [S32] explorations/compile-ladder/rung-walk-overloading-names/REPORT.md, "1. What changed, row by row"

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

## [S33] Specification/basic/expressions/type-annotation.tex, "Type Assumption"

`facts-extract.sh 'doc:Specification/basic/expressions/type-annotation.tex#Type Assumption'`

Specification/basic/expressions/type-annotation.tex:32-53, 1036 bytes.

~~~~
\section{Type Assumption}
\seclabel{type-assumption}

\begin{Grammar}
\emph{Expr} &::=& \emph{Expr} \KWD{asif} \emph{Type}
\end{Grammar}

An expression consisting of a single subexpression, followed by
\KWD{asif}, followed by a type, is a
\emph{type assumption}.
The value of the expression is the value of the subexpression.
The static type of the expression is the given type.
The type of the subexpression must be a subtype of the given type.
A type assumption considers both the static and the dynamic type of the value
of the expression to be the specified type for the purposes of the
immediately enclosing function, method, or operator invocation or
field access.  This is in contrast to type ascription, which only
gives a \emph{static} type to an expression.  Type assumption is used
to access a method provided by a supertrait when multiple supertraits
provide different methods with the same name.  Fortress thus provides
a richer version of type assumption operations such as \texttt{super}
in the Java Programming Language.
~~~~

## [S34] explorations/compile-ladder/rung-partial-assumption/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-partial-assumption/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-partial-assumption/REPORT.md:11-32, 4220 bytes, cut at 2500.

~~~~
## What changed and why

A type assumption `e asif T` gives the call around it the static and the dynamic type `T` at `e` (`type-annotation.tex:45-48`). Walk does so by wrapping only the assumed value (`Evaluator.java:109-116`), so the other arguments dispatch on their own run-time types. The code generator compiled an assumption at a receiver and at a call whose every dispatched argument is one; at some arguments and not all it threw `ASSUMPTION_PARTIAL_CALL` (base `CodeGen.java:7290`), and the one library's `String` has that form twice (`Library/String.fss:67`, `:69`).

Now, for a call of an overloaded function or operator of the component whose resolved declaration has a dispatch method (`CodeGen.java:7300-7303`, in `assumedArgumentsCall`), `partiallyAssumedCall` (`CodeGen.java:7313-7366`) does fork P1:

1. It rebuilds the component's overload set of the name at the call's number of arguments and splits it as the component's start does (`topLevelOverloadSet`, `CodeGen.java:7368-7379`), and finds the member whose JVM signature is the resolved one's (`OverloadSet.memberWithSignature`, `OverloadSet.java:2284-2289`).
2. The declarations the call can reach (`OverloadSet.membersUnderAssumptions`, `OverloadSet.java:2300-2333`): the members at or below the resolved declaration (`membersAtOrBelow`, `:2291-2298`) whose parameter at each assumed position takes the assumed type (`TypeAnalyzer.lteq`), and whose parameter at each other position the argument's static type does not exclude (`TypeAnalyzer.definitelyExcludes`), the resolved one always among them. The resolved declaration is applicable at every run of the call, so the most specific applicable declaration of a run is at or below it (`overloading.tex:309-311`, with the overloading rules' guarantee of a most specific one): no member outside this part can be chosen.
3. What is emitted (`CodeGen.java:7345-7365`): one reached, the static call of its body, `NamingCzar.mangleAwayFromOverload(name)` at the resolved signature, as the call whose every argument is an assumption does; every member of the resolved declaration's dispatch method reached, a call of that dispatch method; else a dispatch method among the reached members alone, which `OverloadSet.generateDispatchAmong` (`OverloadSet.java:2333-2351`) writes with the set's own machinery (`makeSubset`, `splitInternal`, `generateAnOverloadDefinitionInner`), into a class of its own named `<component>$asif@<span>` with an ordinal on a repeat, as a function express
~~~~

## [S35] explorations/compile-ladder/rung-api-method-index/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-api-method-index/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-api-method-index/REPORT.md:14-34, 4246 bytes, cut at 2500.

~~~~
## What changed and why

The code generator asks the trait table, made over the component it compiles, for every trait that an entry of a trait's methods names. A trait of an imported api is in that table only under its api's name (`TraitTable.scala:68-110`). Two places of `STypesUtil` made entries that name such a trait without its api:

1. **`STypesUtil.gatherMethods(tt_name, ...)`** (private), which `allMethods`, `allMethodsNotIdenticallyCovered` and `properlyInheritedMethods` share: it gave the trait's own declarations the type `declaredMethods(ti.ast.getHeader.getName, ...)`, the name of the declaration's header, which in an api's declaration has no api (`STypesUtil.scala:1652` at the base). It now gives them `tt_name`, the name by which the trait table found the trait (`:1666`). `removeIdenticallyCoveredMethods` compares the traits of two methods of one name, `analyzer.lteq(tt2, tt)` (`:1602`), and stopped on the bare name: R-940 and R-1061, and the intersection's owner search that rung I added (`CodeGen.intersectionMethodOwner`, `:7617`).
2. **`STypesUtil.makeSpecialArrowFromFunctionalMethod`**: the special arrow of a functional method, which `OverloadingOracle.lteq` compares (`OverloadingOracle.scala:58-59`), named `f.declaringTrait`, which the index of an api's trait gives without the api, while the declaration's self type names the trait with it. A debug run of the first launch printed, for R-942's program: `DBG special arrow tag declaringTrait api=() text=B selfType=self(ApiTraitOverloadApi.B) ...`. The arrow now names the trait by `nameBySelfType`, the header's name with the api of the self type where the self type names a trait of that text in an api (`STypesUtil.scala:148`, `:150-163`): R-942, whose stack is `OverloadSet.fLessSpecThanG` ← `split` ← `CodeGen.generateTopLevelOverloads` ← `forObjectDeclPrePass`.

Each change alone, in a scratch class folder ahead of the build (`tmp/`, the base's `STypesUtil.scala` with one change put in), linking the three compiled tests and compiling R-1061's under the selection:

    gather ApiTraitOverloadCompiled link: Exception in thread "main" java.lang.RuntimeException: Not in the trait table: B
    gather AsIfApiTraitCompiled link: Exception in thread "main" java.lang.RuntimeException: Not in the trait table: S
    gather IntersectionApiTraitCompiled link: clean
    gather OneLibraryArray1 compile (one): clean
    arrow ApiTraitOverloadCompiled link: clean
    arrow AsIfApiTraitCompiled link: Excep
~~~~

## [S36] explorations/perf-probes/unboxed-store/REPORT.md, "For FACTS"

`facts-extract.sh 'doc:explorations/perf-probes/unboxed-store/REPORT.md#For FACTS'`

explorations/perf-probes/unboxed-store/REPORT.md:231-237, 2636 bytes, cut at 2500.

~~~~
## For FACTS

- **One witness `typecase` in `PrimitiveArray`'s field gives every `RR64` array of microGPT's compiled programs a `double[]` store, with no change to the code generator or the class loader.** On the compiled path against the one library, `Vector`, `Matrix`, `Array1`, `Array2` and `Array3` at `RR64` all keep their elements in a `PrimitiveArray` (the four storing objects and `array1`'s last arm), whose Java store sits behind the trait `JavaArrayStore`. Limits: the probe's store gives up transactions, the once-only initialisation and the error at an unwritten element; walk kept its boxed store; measured on C4h and C5h only. A later worker would otherwise put the choice in each factory or in the class loader. Evidence: `store.patch`; the quick checks 7 of 7 and `StoreCheck.fss` under S; C5h's `Object[]` allocation falls from 0.8 % to 0.1 % of the bytes with `double[]` at 1.0 %; `f3a61e53ab`, the machine of section 7. Detail: sections 2 and 3.
- **On the compiled path, an `RR64` store over `double[]` that boxes at its reads makes microGPT's step slower: by 17 % (C4h) and 21 % (C5h), by medians of three rounds at one thread.** It moves the `RR64` boxes from writes to reads: 12.7 → 29.3 MB a step (C4h), 12.9 → 31.0 MB (C5h); all allocation 61.8 → 80.8 MB and 52.5 → 72.0 MB. Limits: a machine at a load of 16 to 19 and `nice -n 19`; by fastest steps the loss is 6 % and 15 %; the hacked forms C4h and C5h; one thread. The choice it guards: landing the store without decision B. Evidence: `run.sh session`, `jfr`, `perstep.py`, at `f3a61e53ab`. Detail: section 4.
- **The JIT does not remove the boxes that reads from a `double[]` store make in microGPT's compiled step** (16.6 and 18.1 MB more `RR64` boxes a step under S): this measures F-11's escape-analysis claim on the step. Evidence as above. Detail: sections 4 and 8.
- **Doing the library matrix product's leaf arithmetic in the result's `double[]` store, with the operands still read as boxes, makes the step 13 % (C4h) and 6 % (C5h) faster than base, and 15 % and 21 % faster than the store alone** (medians; by fastest steps 8.5 % and 5.7 %, 27 % and 20 %); `RR64` boxes fall to 16.4 and 18.6 MB a step. Limits: as above; the leaves of the library's `Matrix.mul` only. Evidence: `arith.patch`, the same runs. Detail: sections 2 to 4.
- **Compiled against the one library, a generic function whose body is `cast[\T\](())` fails the JVM's verification when its closure loads: 'Operand stack underflow'.** L
~~~~

## [S37] explorations/perf-probes/unboxed-store/REPORT.md, "2. The ways"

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

## [S38] rung-array-store/REPORT.md, "Decisions"

`facts-extract.sh 'doc:rung-array-store/REPORT.md#Decisions'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 362 bytes, about 300 tokens.
Asked for, and where it is:
  doc:rung-array-store/REPORT.md#Decisions                   NOT FOUND: no such file: rung-array-store/REPORT.md
Not found (1): doc:rung-array-store/REPORT.md#Decisions -> no such file: rung-array-

## [S39] explorations/compile-ladder/rung-array-store/REPORT.md, "What changed and why"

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

## [S40] rung-literal-fold/REPORT.md, "Decisions"

`facts-extract.sh 'doc:rung-literal-fold/REPORT.md#Decisions'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 365 bytes, about 300 tokens.
Asked for, and where it is:
  doc:rung-literal-fold/REPORT.md#Decisions                  NOT FOUND: no such file: rung-literal-fold/REPORT.md
Not found (1): doc:rung-literal-fold/REPORT.md#Decisions -> no such file: rung-lite

## [S41] explorations/compile-ladder/rung-literal-fold/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-literal-fold/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-literal-fold/REPORT.md:14-80, 11346 bytes, cut at 2500.

~~~~
## What changed and why

Commits on `wip/rung-literal-fold`: `8e4ca7b070` (the fold, the phase order, the typed constants, the once-per-site call, the harness key, the tests), `f58c027526` (five tests respelled with typed operands), `1bf56ffa92` (`XXXNumeralFoldNoPrefixMinusWalk`). The code is `8e4ca7b070`'s; the two later commits change tests only.

**The phase order** (`PhaseOrder.java:125-136`). Walk's order was PREDISAMBIGUATEDESUGAR, DISAMBIGUATE, GRAMMAR, PRETYPECHECKDESUGAR, TYPECHECK (switched off under walk), DESUGAR, OVERLOADREWRITE_FOR_INTERPRETER. It now has INTEGERLITERALFOLDING after PRETYPECHECKDESUGAR, as the compiler's order has had it: PREDISAMBIGUATEDESUGAR, DISAMBIGUATE, GRAMMAR, PRETYPECHECKDESUGAR, INTEGERLITERALFOLDING, TYPECHECK, DESUGAR, OVERLOADREWRITE, CODEGEN (unchanged). The count and distance stages run the compiler's order up to TYPECHECK (`explorations/coordinator/tools/checker-count/run.sh`, header), so they read the folded library.

**The fold** (`IntegerLiteralFoldingVisitor.java`, rewritten). An expression of numerals alone, or of the forms the fold writes, folds exactly into a `Constant` (numerator, positive denominator in lowest terms, and a kind: integer, quotient, radix point). The kind sets the default P-173 gives: a radix point among the operands makes the result a radix-point constant, else a `/` makes it a quotient, else it is an integer.

The operators folded, each over integer and radix-point operands unless said, by canonical name through `PrecedenceMap.canon` (`:80-87`):
- `+`, `-`; multiplication `DOT`, `TIMES` (canonical `BY`, as `×`), and a juxtaposition of numerals alone (`:416-434`): exact rational arithmetic.
- `/` by a nonzero numeral: a quotient, or a radix-point constant where an operand has a radix point.
- `^` by an integer numeral of magnitude at most 4096; an integer base takes no negative exponent (P-153: such a power raises at run time); a radix-point or quotient base takes one, so `10.0^(-5)` is `0.00001`.
- prefix `-` and `|_|`.
- `DIV`, `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE`, `MINMAX`: integers only, with the answers of `simpleIntArith` and `simpleArbitraryPrecisionArith` (`DIV` truncates, `REM` has the dividend's sign, `MOD` the divisor's, `GCD` is nonnegative, `LCM` of a zero is 0); `CHOOSE` folds where 0 ≤ k ≤ n and gives 0 otherwise, as walk's `ZZ32` answers (`ProjectFortress/tests/ChooseZZ32Walk.fss:36-37` at b430f9f428).
- `MIN`, `MAX` and the comparisons `<`, `<=`, `>`, `>=`, `=`, 
~~~~

## [S42] explorations/compile-ladder/rung-shared-numerals-library/REPORT.md, "1. R-1330: the fold in `typecheck` and `desugar`"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-shared-numerals-library/REPORT.md#1. R-1330: the fold in `typecheck` and `desugar`'`

explorations/compile-ladder/rung-shared-numerals-library/REPORT.md:25-49, 3613 bytes, cut at 2500.

~~~~
## 1. R-1330: the fold in `typecheck` and `desugar`

What changed: `PhaseOrder.typecheckPhaseOrder` and `desugarPhaseOrder` hold `INTEGERLITERALFOLDING` between `PRETYPECHECKDESUGAR` and `TYPECHECK` (`compiler/phases/PhaseOrder.java:108-125`), where `compilerPhaseOrder` (`:140-150`) and `interpreterPhaseOrder` (`:127-138`) have it. `Shell` uses `typecheckPhaseOrder` for `typecheck`, `test-coercion` and `typecheck-old`, and `desugarPhaseOrder` for `desugar` (`Shell.java:452-482`); the count and distance stages run `compilerPhaseOrder` (`explorations/coordinator/tools/checker-count/run.sh:24-27`), so neither stage reads the edited orders. Of the six orders, the four that run `TYPECHECK` now all fold before it; `disambiguatePhaseOrder` and `grammarPhaseOrder` run no checker. The file has CRLF line ends, kept.

The test, `one_library_tests/TypecheckFoldsNumerals` (`typecheck` key): `q: QQ = -0.5` and `a: ZZ32[3] = [-1 2 3]`. It is in `one_library_tests/`, not `compiler_tests/` as the section names it: the compiler_tests track checks against the compiler's prelude, which declares no `QQ` and no array type (`compiler.md`'s list of the prelude's gaps; `build.xml:1180`, the onelibrary track alone runs `library="one"`).

The failing run, on the base's code, before the edit was built:

    Expected failure: TypecheckFoldsNumerals red: typecheck reports 'Right-hand side has type RR64, but declared type is QQ.' for q: QQ = -0.5, since typecheck checks without the numeral fold
    $ FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh baseone ProjectFortress/one_library_tests OneLibraryComponents.test TypecheckFoldsNumerals.test TupleAssignNumeralsCompiled.test
    . typecheck ProjectFortress/one_library_tests/TypecheckFoldsNumerals ProjectFortress/one_library_tests/TypecheckFoldsNumerals.fss:6:12-13:
        Right-hand side has type RR64, but declared type is QQ.
    ProjectFortress/one_library_tests/TypecheckFoldsNumerals.fss:7:18-22:
        Right-hand side has type Array1[\OR(ZZ32,NaturalNumeral[\1,10,2\],NaturalNumeral[\1,10,3\]),0,3\], but declared type is Array1[\ZZ32,0,3\].
    File TypecheckFoldsNumerals.fss has 2 errors.

The passing run, after the build of `2c0762bbe0`, with every `.test` file of the gated compiled folders that holds a bare `typecheck` key (66 in `compiler_tests/`, 2 in `parser_tests/`, 4 in `one_library_tests/` with the new one):

    $ FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh tc1one ProjectFortr
~~~~

## [S43] explorations/compile-ladder/rung-checker-numerals-meeting/SKEPTIC.md, "2. A placed argument ranked as no coercion (settled fix `5cd32c7fc5`)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-numerals-meeting/SKEPTIC.md#2. A placed argument ranked as no coercion (settled fix `5cd32c7fc5`)'`

explorations/compile-ladder/rung-checker-numerals-meeting/SKEPTIC.md:62-70, 1274 bytes.

~~~~
### 2. A placed argument ranked as no coercion (settled fix `5cd32c7fc5`)

`placedAt`, which the rung added for R-1374 and R-1378, admitted a folded quotient or an array literal at its parameter type in a form that the ranking reads as needing no coercion. `SkQuot2`, with `ovq(x: QQ)` and `ovq(x: RR64)`:

    old-fortress.sh ... compile/run (base):   Any QQ QQ RR64 QQ QQ QQ QQ      (walk the same)
    bin/fortress compile (head):              Ambiguous call to function ovq: of the declarations applicable to an argument of type QQ, none is more specific than every other: QQ->String; RR64->String.
    bin/fortress compile/run (after):         Any QQ QQ RR64 QQ QQ QQ QQ

and `ovb([1 2 3])` at `ZZ32[3]` and `RR64[3]` became ambiguous too (`SkQuotArr`). Settled by inference.tex, "The Static Arguments of a Call": a coercion "never changes which declaration is chosen when one is applicable to the call without it". The placed argument now counts as a coercion (`NumeralConversion.countsAsCoercion`, the rung's own device for R-1396). Test: `OneLibraryFoldedQuotientBeyondBinding` asserts `ovq(7/2)` is "QQ"; head: 'Ambiguous call to function ovq', `Tests run: 5,  Failures: 2` with the next test; base red ('Could not check call to function f'); after `OK (22 tests)`.
~~~~

## [S44] JUDGE.md, "The contested fix: `75bc7026d3`, upheld"

`facts-extract.sh 'doc:JUDGE.md#The contested fix: `75bc7026d3`, upheld'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 338 bytes, about 200 tokens.
Asked for, and where it is:
  doc:JUDGE.md#The contested fix: `75bc7026d3`, upheld       NOT FOUND: no such file: JUDGE.md
Not found (1): doc:JUDGE.md#The contested fix: `75bc7026d3`, upheld -> no such file: JUDGE.md

facts-e

## [S45] explorations/compile-ladder/rung-walk-numerals-literals/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-numerals-literals/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-numerals-literals/REPORT.md:14-39, 7121 bytes, cut at 2500.

~~~~
## 1. What changed and why

One row at a time, each with its test first and its own commit:

| Row | Commit | Fix, by file and member | Test |
|---|---|---|---|
| R-1361, R-1433 | 8ef1a94401 | `EvalType.forIntArg`'s `forIntBinaryOp` (`EvalType.java:467-474`): where an operand is a stand-in's symbolic size, it returns `EvalType.symbolicSize` (`:518`), one `SymbolicNat` for each operator and operands, in place of refusing it at `longify` | `ExtendsClauseSizeArithWalk`, `OprReturnSizeArithWalk` (new) |
| R-1376 | dc5cadeca6 | `MethodClosure.applyInnerPossiblyGeneric` (`MethodClosure.java:141`) binds a functional method's `self` through `Numerals.atDefault`, as `NonPrimitive.buildEnvFromParams` binds another parameter; `Evaluator.receiver` (`Evaluator.java:608`) does the same for a dotted call's receiver, at its four sites (`:586`, `:621`, `:1543`, `:1555`) | `NumeralFoldedInfinityAtOperandWalk`, `NumeralFoldedInfinityNegatedWalk`, `NumeralFoldedInfinityAtReceiverWalk`, `NumeralPointInfinityAtOperandWalk` (new, each with a `.test`) |
| R-1399 | 8f9f54517e | `Evaluator.forOpExpr` (`Evaluator.java:1188`) gives a quotient of two integer numerals that the fold left (`quotientNumbers`, `:980`) the value `Numerals.quotient` makes (`Numerals.java:330`): a `QuotientNumeral` (`:223`), the `Ratio` at its default with its exact value as a static numeral's site (`Site(BigInteger, int)`, `:130`), which the existing coercion converts at a float parameter, an array's `init` parameter among them; `defaultRank` gives `QQ` a rank between `ZZ` and `RR64` (`:883`), and `meet` types numerals alone at a quotient's default at the trait `QQ` (`defaultType`, `:893`) | `FoldedQuotientAtParameterWalk` (promoted from `XXXFoldedQuotientAtParameterWalk`, with the row's two `init` cases) |
| R-1384 | 7c2576c12c | `FunctionClosure.applyInnerPossiblyGeneric` (`FunctionClosure.java:212-214`) reads a function expression's declared return type as it reads a function's: the body is evaluated at it and a numeral converts there | `NumeralAtFnExprReturnWalk` (promoted from `XXXNumeralAtFnExprReturnWalk`, with a program type's numeral coercion) |
| R-1400 | 130a789461 | `Evaluator.numeralResults` (`Evaluator.java:831`) takes a folded quotient as a numeral result, and `Numerals.atJoin` (`Numerals.java:457`) ranks it at its default, `QQ`; `atDefaultOf` (`:476`) makes a `QuotientNumeral` for an integer numeral read at `QQ` | `NumeralJoinQuotientWalk` (promoted from `XXXNumeralJoinQuotientWalk`, with a r
~~~~

## [S46] explorations/compile-ladder/rung-numeral-types/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-numeral-types/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-numeral-types/REPORT.md:11-39, 7574 bytes, cut at 2500.

~~~~
## What changed and why

**The library.** `Library/FortressLibrary.fsi:454-494` and `.fss:668-721` declare, beside `Ratio`, `trait Numeral extends Number comprises { NaturalNumeral, RadixPointNumeral }` with the four getters abstract (`digits`, `fractionDigits` and `radix` at `ZZ32`, `digitValue` at `ZZ`), and the value objects `NaturalNumeral(digits: ZZ32, radix: ZZ32, digitValue: ZZ)`, whose `fractionDigits` is 0, and `RadixPointNumeral(digits: ZZ32, fractionDigits: ZZ32, radix: ZZ32, digitValue: ZZ)`. Each has `asString`, the numeral as the Working Draft writes one (its digits in its radix, at least `digits` of them, upper case, the radix point after `digits - fractionDigits` of them, `_r` where the radix is not ten), `asFloat(self): RR64` by one rounding, and its reversed `=` pairs: `NaturalNumeral` at the eight number types, `RadixPointNumeral` at `RR64`, `QQ` and `RR32`, each `do c: T = self; (c = b) end` as the library writes its pairs (`.fss:418` at the base). The number types' coercions, renamed or new, each with its pair:

| type | coercions from the numeral types, and their bodies | pair |
|---|---|---|
| `RR64` | `coerce(x: NaturalNumeral) = asFloat(x)`, `coerce(x: RadixPointNumeral) = asFloat(x)` (`.fss:389-390`) | both (`.fss:419-420`) |
| `QQ` | `Ratio(x.digitValue, 1)`; `x.digitValue / r^(x.fractionDigits)` for `r: ZZ = big(x.radix)`, reduced by `ZZ`'s `/` (`.fss:565-569`) | both (`.fss:588-589`) |
| `AnyIntegral` | `ZZ32`, `ZZ64` or `ZZ` by the value, which is never negative (`.fss:723-728`) | none, as at the base |
| `ZZ32`, `ZZ64`, `NN64`, `ZZ` | `x.digitValue.asZZ32`, `.asZZ64`, `.asNN64`, `x.digitValue` (`.fss:829`, `:935`, `:1045`, `:1155`) | `NaturalNumeral` (`:845`, `:956`, `:1064`, `:1175`) |
| `NN32` | `x.digitValue.asNN32` (`FortressBuiltin.fss:430`) | `NaturalNumeral` (`:453`) |
| `RR32` | `numeralRR32(x.digitValue, x.radix, 0)` and `numeralRR32(x.digitValue, x.radix, x.fractionDigits)` (`FortressBuiltin.fss:214-215`) | both, new (`:258-259`) |

`RR64` comprises `{ Float }` (`.fsi:294`); `Float`'s `asFloat(self): RR64` (`FortressBuiltin.fss:82`); the `^` over the numeral in `ZZ32`, `ZZ64`, `NN64`, `ZZ` and `NN32` renamed, its body `self^(b.digitValue.asZZ32)`; `pi` and `e` at `RR64` (`Library/Constants.fsi:16-17`, `.fss:15-16`); `ReflectiveQuickCheck.fss:40` chooses `theType[\ZZ32\]()` where it chose `IntLiteral`, and the arm `theType[\IntLiteral\]() => Just[\AnyGen\](genZZ32)` (`:157` at the base), which repeated the `ZZ32` arm
~~~~

## [S47] explorations/compile-ladder/rung-walk-numeral-places/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-numeral-places/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-numeral-places/REPORT.md:15-40, 5027 bytes, cut at 2500.

~~~~
## 1. What changed and why

The audit's walk mechanism, built in its two halves (fork W1), then the join of numerals alone. Row by row, each with its commit on `wip/rung-walk-numeral-places`:

| Row | Commit | Fix, by file and member | Test |
|---|---|---|---|
| R-1025 | 00be6b4ecf | `Coercions.coerce` builds an array literal's paste at a place's array type (`arrayAt`) | `ArrayLiteralAssigned` (promoted from `XXXArrayLiteralAssigned`) |
| R-1322 | e8a0abd6dc | `Numerals.hasNumeral` counts a paste, so `Numerals.atReturn` (from `FunctionClosure`, `MethodClosure`) builds it at the return type | `ArrayLiteralReturnDeclaredWalk` |
| R-1323 | 8ce9da153e | none: the `RR64[2]` cell gated | `TypedTupleArrayLiteralWalk` (a cell added) |
| R-1320 | a9be999f48 | `NonPrimitive.buildEnvFromParams`: a varargs argument converts at the element type through `Coercions.coerce` before the put, its numeral's mark kept until then | `NumeralVarargsConvertsWalk` |
| R-1319, R-977 | 2303fd7008 | `Numerals.meet`, the one meeting rule; `Numerals.forInference` groups whole-type, varargs and tuple-element positions and reads each numeral as a stand-in (`DummyValue`) of the met type | `NumeralMeetingRuleWalk` |
| R-511 | 4f9283a95d | `EvaluatorBase.inferWithCoercionOrFail`: a varargs `T...` is a whole type (`addLone`) | `InferVarargs` (promoted from `XXXInferVarargsRungK`) |
| R-1249 | 37b3139414 | `EvaluatorBase.inferWithCoercionOrFail`: a tuple parameter's elements, each at its element type (`wholeTuple`) | `InferTupleMixedWidthsWalk` |
| R-395 | 923585580b | `Coercions.coercionFor` gives a `TupleCoercion`, `Coercions.apply` runs `coerceTuple`; `OverloadedFunction.bestMatchWithCoercion` keeps no choice that converts a tuple holding a numeral | `CoercionTupleOverload` (promoted from `XXXCoercionTupleOverloadRungC`) |
| R-1211 | 89567ccbb9 | none beyond R-395's and the meeting rule | `TupleOrderMixedWalk` (from `TupleOrderMixedRefused`, rewritten) |
| R-510 | e023d2a9f5 | `Evaluator.evalAt` applies a call under its expected type (`expectedCall`, `expecting`, `finishFunctionInvocation`, `invokeMethodAt`, `forOpExpr`, `applyRewriteFnApp`); `EvaluatorBase.expectResult`, `takeExpectedResult`, `inferAtExpected` and the expected type in `inferWithCoercionOrFail`; taken by `GenericFunctionOrConstructor.applyInnerPossiblyGeneric` and `DottedMethodApplication.instanceFor`, dropped by `NonPrimitive.buildEnvFromParams` and `OverloadedFunction.applyInnerPossiblyGeneric`; sources: `BuildLetEnvironm
~~~~

## [S48] explorations/compile-ladder/rung-static-numerals/REPORT.md, "1. What changed and why"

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

## [S49] explorations/compile-ladder/rung-numeral-leftovers/REPORT.md, "1. What changed and why"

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

## [S50] explorations/compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md, "R-981: a numeral type in a comprises clause (fork L3)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md#R-981: a numeral type in a comprises clause (fork L3)'`

explorations/compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md:31-33, 542 bytes.

~~~~
### R-981: a numeral type in a comprises clause (fork L3)

`evaluator/BuildEnvironments.java`, `checkNumeralTypesWritten` (`:1203-1237`): the visitor's new `forTraitDecl` (`:1228-1234`) refuses each type of a trait's `comprises` clause that names `NaturalNumeral` or `RadixPointNumeral`, by the same `refuseNumeralType` and so with the message of an `extends` clause, 'NaturalNumeral cannot be written in a program except as a parameter's type.' The three other forms (a variable's, a field's, a return type) stay as they are (fork L3; P-12).
~~~~

## [S51] explorations/compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md:12-20, 4367 bytes, cut at 2500.

~~~~
## 1. What changed and why

**R-1125 (fork G1).** An object instantiates each generic method of a name at symbolic static arguments, one instantiation per key (`Constructor.java:203-216`). The key held the name and the static parameters' kinds, so `tk[\U extends Number\](y: U)` and `tk[\U extends ZZ32\](y: U)` shared one instantiation, their instances one signature, and `putIfAbsent` kept the first met. `genericKey` (`Constructor.java:906-926`) now writes, for each static parameter, its kind and its bounds: each bound through `BoundWriter` (`:933-962`) as the classes and names of its nodes, nested, with every reference to one of the method's own static parameters written as its position, names without their apis, a bound of `Any` dropped, the bounds sorted. So `Generator`'s `map[\G\]` and `Indexed`'s `map[\R\]` still share a key, and an object's redeclaration at the same bound under another name still hides the trait's; two methods that differ in their bounds get instances of their own.

With two instances, walk's load check met a pair that its parameter-by-parameter check refuses: the first build of the key alone refused the test's `Nested` at load, 'tk[\U extends FortressLibrary.ZZ32\](y:U) ... and tk[\U extends FortressLibrary.Number\](y:U) ... have parameters with generic type, at least one pair of parameters must have excluding types' (section 2, the run after the first build). P-45 has walk judge two generic declarations by the checker's rules on their declared domains. So `validOnDeclaredDomains` (`OverloadedFunction.java:795-801`) reads a pair of two generic dotted methods' symbolic instances through the new `methodPairValid` (`:1126-1149`): the No Duplicates Rule where each declared domain lies inside the other, the Return Type Rule where one does, through `returnRuleAtEveryInstance`; a pair neither of whose domains lies inside the other is not read there and keeps the parameter-by-parameter check, as before. `methodInstanceHolding` (`:1156-1169`) finds the instance of a symbolic instance's generic method that holds a domain as `methodDeclaredBelow` does at a call (`:2864-2890`, the same inference from values that carry only types), and `symbolicStatics` (`:1176-1181`) gives `returnRuleAtEveryInstance` the static arguments of either kind of declaration. A call then chooses as rung L built it (`preferredDeclaration`, F-405): `Nested.tk(n)` for a `ZZ32` answers 3.

**R-1122 (fork G2).** `returnRuleAtEveryInstance` (`OverloadedFunction.java:1364-1378
~~~~

## [S52] SKEPTIC.md, "12. My fixes"

`facts-extract.sh 'doc:SKEPTIC.md#12. My fixes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 317 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#12. My fixes                                NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#12. My fixes -> no such file: SKEPTIC.md

facts-extract: end of part 1

## [S53] explorations/compile-ladder/rung-forked-arguments/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-forked-arguments/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-forked-arguments/REPORT.md:14-20, 2385 bytes.

~~~~
## What changed and why

1. **Every forked arm joined** (R-947, fork P1). `CodeGen.genParallelExprs` (`compiler/codegen/CodeGen.java:1692-1774`) marks the start of the group's code, arm 0 and the joins, and ends by calling the new `joinForkedArms` (`:1645-1690`, directly above it). That method writes the handler: it stores the exception, calls `joinIfForked` on every task of the group in the arms' order, and throws the exception on. `BaseTask.joinIfForked` (`runtimeSystem/BaseTask.java:113-131`, directly above `unsafeWorthSpawning`) returns at once for a task that was never forked, and otherwise joins quietly, with the worker's current task saved and restored as `joinOrRun` does. The task locals are now disposed after the handler, not inside the join loop, so that the handler's frame still holds them.
2. **A task arm's own slot and an empty stack** (R-497 and R-322's arm case, fork P4). `CodeGen.generateTaskCompute` (`:5234-5264`) calls `mv.reserveSlot0()`, as `forFnExpr`'s `apply` does (`:3693`), and loads `this` after the arm's body, with a `SWAP`, for the result's `PUTFIELD`; before, `this` lay under the body's value across the whole body.
3. **A call's arguments forked** (R-951, forks P2 and P3). `CodeGen.evalArg` (`:7123-7196`) hands a tuple argument's elements to `forExprsParallel` where `pa.worthParallelizing` holds for the tuple (`:7135-7139`). `ParallelismAnalyzer` is not changed: it already marks an argument tuple with two compute-intensive elements, of a function call and of a method call alike (`forTupleExprOnly`, `compiler/codegen/ParallelismAnalyzer.java:186-192`).
4. **The grain** (fork G, way (a)). `Library/RangeInternals.fss:18-20` declares `private grainSize: ZZ32 = 16`; in `CompactFullParScalarRange`, `generate` (`:1320-1321`) and `loop` (`:1337-1338`) run a range of at most that many elements by `CompactFullSeqScalarRange(lo,hi).generate[\T\](red,body)` and `.loop(body)`.
5. **A correction of 1, found by a probe of R-640.** With the joins made for every `Throwable`, a stack overflow inside a join left an arm that nothing would run, and the handler waited for it without end (thread dump: one worker in `ForkJoinPool.helpJoin` under `BaseTask.joinIfForked`, 314 s of CPU; three parked). The handler now throws a `VirtualMachineError` on without the joins (`CodeGen.java:1669-1674`), which is what the base did for every exception.
~~~~

## [S54] explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md, "What changed and why"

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

## [S55] SKEPTIC.md, "The fix and the corrections"

`facts-extract.sh 'doc:SKEPTIC.md#The fix and the corrections'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 332 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The fix and the corrections                 NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The fix and the corrections -> no such file: SKEPTIC.md

facts-extract

## [S56] explorations/reviews/batch-30-review.md, "2. The three forks that landed at a default"

`facts-extract.sh 'doc:explorations/reviews/batch-30-review.md#2. The three forks that landed at a default'`

explorations/reviews/batch-30-review.md:62-87, 4522 bytes, cut at 2500.

~~~~
### 2. The three forks that landed at a default

**Fork G, the grain size: landed as the plan's way (a).**
- `Library/RangeInternals.fss:20`: `private grainSize: ZZ32 = 16`, a private top-level constant beside `printLimit` (`:16`).
- In `object CompactFullParScalarRange`, `generate`'s `loop'` (`:1320-1321`) and `loop`'s `lop` (`:1337-1338`) run a range for which `0 <= (hi DOTMINUS lo) < grainSize` holds, at most 16 elements, by `CompactFullSeqScalarRange(lo,hi).generate[\T\](red,body)` and `.loop(body)`. The split above a chunk is unchanged.
- Against the plan: the same. The planner's trial wrote `hi - lo < 16`; the landed test uses the file's own wrapping operator, so a range of more than 2^31 elements does not raise (P's decision 9).
- Not changed, by plan: `StridedFullParScalarRange` still splits to single elements (`:1498-1585`).
- The count and the distance on P's tree and at the gate: 0 and 0.

**What it does to microGPT's two quick checks, from the record's measurements.**
- Both stay 7 of 7 in every run on record: the planner's probe at one thread (`compile-ladder/plan-30/PROBES.md`, probe 2), rung P at one thread and at four ('VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' four times), rung N and its skeptic, and the commit stage on the merged tree (`climb-batch-30/gate/summary.txt`, `# microgpt-walk`).
- The losses' last bits move. In the probe the first loss equals its golden where it differed by 4.4e-16, the second differs by 4.4e-16 where it was equal, and the parameters after Adam differ by 2.8e-16 where they differed by 8.3e-17. The tolerance is 1e-12.
- No time is a measurement: walk's time decides nothing (P-29), and each pair ran under a different load (the probe 38 s and 42 s before, 33 s and 39 s after; P 40 s and 34 s at one thread, 61 s and 49 s at four under a load of 8.9; the commit stage 33 s and 39 s).
- **By reading, not run: at 16 the model's own vectors no longer split.** The flat program's sizes are `nEmbd` 16, `blockSize` 16, `nHead` 4, `headDim` 4 and `vocabSize` 27 (`explorations/run-c4/src/MicroGptFlat.fss:17`). A range of sixteen elements or fewer now runs in sequence, so a `SUM`, a `DOT` or a `BIG MAX` over a vector of the model's width forks nothing, and a range of 27 splits once, into 16 and 11. P-175's ground is that "the model's parallelism is its reductions". Finding 1.

**Fork N1, R-971 and R-979: landed by the plan's mechanism, and wider in reach than the plan's words.**
- The mechanism is the plan's default: a pool of
~~~~

## [S57] explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md, "1.1 On microGPT's path, in order of need"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md#1.1 On microGPT's path, in order of need'`

explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md:89-198, 10951 bytes, cut at 2500.

~~~~
### 1.1 On microGPT's path, in order of need

**H1. The loop's chunk, read from the run time (`FORTRESS_LOOP_CHUNK`).**

- **What it does.**
  - `parloop` (`Library/CompilerLibrary.fss:357-369`) halves a `ZZ32` range at its midpoint into `do … also do … end`. The brief cites `:326-339`, but `:326` is the debugging `__loop`, which prints "BLAP!".
  - It runs a block in sequence (`countedseqloop`, `:371-379`) once `jLoopChunk() >= hi-lo` (`:358-359`), that is, a block of at most chunk + 1 elements.
  - `jLoopChunk` is `nativeHelpers/runtime.java:26`, `FortressExecutable.loopChunk`. That is the environment variable `FORTRESS_LOOP_CHUNK`, default 1 (`runtimeSystem/FortressExecutable.java:28`, `:53-57`). So by default the split stops at blocks of two.
  - Only `loop`, the `for` loop, reads the chunk. A reduction or a comprehension goes through `gen` (`:381-396`), which splits to single elements and joins as `r.join(gen(…), gen(…))`. Those halves never fork, since the parallelism analyzer skips every call written in the prelude (R-982).
- **Who and when.**
  - The halving `parloop`: Maessen, `e4e630756d`, 2009-08-18.
  - `countedseqloop`: Maessen, `78afd97692`, 2009-10-07.
  - The chunk: Christine Flood, `7caf58ad9d`, 2011-11-10, "Added parameter for loop chunking". Flood owned the run time's fork/join work (`research/authorship.md:46`).
- **The one library.**
  - A constant `grainSize` of 16 (`Library/RangeInternals.fss:18-20`), the revival's (`76b21f4981`, 2026-11-10; P-175). It is read by both `loop` and `generate` of the parallel scalar range (`:1341-1380`), which split at a power-of-two boundary (Maessen, 2008, `ec62365b16`).
  - A strided range splits to single elements (F-350).
  - The matrix product `mul` recurses to single elements (`Library/FortressLibrary.fss:3142-3199`).
  - Nothing reads `FORTRESS_LOOP_CHUNK`.
- **The specification.** Its `BlockedRange(lo, hi, b)` runs a block of at most `b` elements in sequence and halves a larger one, with `b` a value of each generator (`Specification/advanced/parallelism-locality/defining-generators.tex:70-85`; `SpecData/examples/advanced/Generators.GeneratorDefn.fss`, copyright 2008–2009).
- **The team's word after the repository.** In his Google Tech Talk of 2015 (`research/extracts/SteeleGoogleTechTalk2015-extract.md:237-245`), Steele asks for:
  - "parallel near the root, sequential at or near the leaves";
  - "arrays at the leaves";
  - a "dynamic choice between sequential processing and recursive 
~~~~

## [S58] explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md, "4. R-996's measure, before and after"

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

## [S59] explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md, "R-996: the two compiles under the two hash modes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md#R-996: the two compiles under the two hash modes'`

explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md:155-165, 2266 bytes.

~~~~
## R-996: the two compiles under the two hash modes

Cold compiles of `LibraryBuiltin/CompilerBuiltin.fss` (into a copy of the build's caches without its entries) and of the one library's fourteen components (`OneLibraryComponents.test`'s list and order, `FORTRESS_LIBRARY=one`, into an empty caches folder), once under the default identity hashes and once under `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`, by `old-fortress.sh` for the base and by the tree's `bin/fortress`, each run's classes compared by bytes and then by `javap -c -p` with the constant-pool indices blanked (members compared as a multiset for "order only"):

| code | prelude `CompilerBuiltin` | the one library's 14 components |
|---|---|---|
| base | 14 of 241 differ (1 order only) | 161 of 2,211 differ |
| `60eda9af65` (dispatch order) | 7 of 241 (4 order only) | 64 of 2,189 |
| `85e5eb1568` (and forwarders) | 3 of 241 | 37 of 2,189 |

The one library's classes fall from 2,211 to 2,189 with R-987's change: fewer task classes. The classes that still differ at `85e5eb1568`: in the prelude, `fortress/CompilerBuiltin.class` (its closure-table fields and static initializer) and two generic function classes, `CompilerBuiltin⚙$...Condition☝nest...` and `...Some☝nest...`; in the one library, `CovariantCollection.class`, `List.class`, `RangeInternals` (14: bridges in `LeftScalarRange`, `OpenScalarRange`, `ExtentScalarRange`, `RightRange2D`, `RightRange3D`, `StridedFullSeqScalarRange` and the range traits' `DefaultTraitMethods`, and `BoundedRange2D`'s, `BoundedRange3D`'s and a function expression's code), `fortress/FortressBuiltin.class`, `fortress/FortressLibrary.class`, 3 `DefaultTraitMethods` or object classes in order only (`Condition`, `ImmutableArray`, `SimpleMappedIndexed`), and 11 generic function classes (`+`, `-`, `=` twice, `CAP`, `FORWARD_CMP`, `SQCAP` four times, `SQCUP`, `ProdReduction.distribute`, `SumReduction.distribute`, counting the `List` one). Where a "code" class's instructions are the same, its offsets moved with its constant pool (an `ldc` against an `ldc_w`), which follows its members' order. On the base, the one library's 161 included 117 of `FortressLibrary`'s, most of them dispatch orders. By reading, none changes which method runs.
~~~~

## [S60] explorations/compile-ladder/plan-31/probes/probe-y.md, "6. A finding beside the question: the prelude's jars change with any change of the compiler"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-31/probes/probe-y.md#6. A finding beside the question: the prelude's jars change with any change of the compiler'`

explorations/compile-ladder/plan-31/probes/probe-y.md:125-137, 1804 bytes.

~~~~
## 6. A finding beside the question: the prelude's jars change with any change of the compiler

To see whether the second set disturbed the first, the five prelude jars of this tree were compared with the base build's, class by class, after the tree's path was rewritten in each class's constants.

    base build's jars against the base build's code, compiled again cold:        590 classes, 590 equal
    base build's jars against the base build's code over this tree's sources:    590 equal
    base build's jars against this tree's jars:                                  558 equal, 32 differ
    this tree's CompilerBuiltin, compiled twice:                                 312 classes, 16 differ
    the base build's code with -XX:hashCode=0, and with =1:                      312 classes, 18 differ each

The classes that differ hold the same methods in another order, and their dispatch methods test the same types in another order (`javap` of `CompilerBuiltin$EqualTo` and `CompilerBuiltin`). So the order in which the code generator writes methods and dispatch tests follows the JVM's identity hashes. The base's code gives the same bytes on each compile only because the default identity hash is the same sequence in each run; a changed hash mode moves the order, and this tree's code gives a different order on each compile. Which of the tree's edits unsettles it was not traced. The rehearsal saw the same for the one library ("Which copy comes first is not stable from one compile to the next", its W6).

For probe Y it means that a comparison of bytes cannot show that the prelude is undisturbed; the tests have to. For the work it means that a compiled test can pass or fail with the order (the rehearsal's W6 was such a case), and that no two builds of different code give comparable jars.
~~~~

## [S61] explorations/reviews/batch-39c-review.md, "R-996 at the curator's word, judged"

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

## [S62] explorations/compile-ladder/rung-compiled-generic-functional/SKEPTIC.md, "Findings"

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

## [S63] explorations/java-baseline/REPORT.md, "6. Fork/join: the baseline in the shape of the library and the compiled runtime"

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

## [S64] explorations/reviews/plan-review-2026-11-10.md, "7.3 What the first compiled timing says, and what it cannot say"

`facts-extract.sh 'doc:explorations/reviews/plan-review-2026-11-10.md#7.3 What the first compiled timing says, and what it cannot say'`

explorations/reviews/plan-review-2026-11-10.md:311-331, 3091 bytes, cut at 2500.

~~~~
### 7.3 What the first compiled timing says, and what it cannot say

The timing (the rehearsal's section 5): the loop `s += a[i] b[i]` over two arrays of 1,000 `RR64`, run 5,000 times, 5 million iterations. Compiled against the one library, 1.4 s with the JVM's start; a one-line program takes 0.6 s, so about 0.8 s for the loop. Under walk, 39.8 s, about 36 s for the loop.

For the Java side, this review ran the same loop in plain Java on this machine (not in the rehearsal's run, at a load of 1.7 to 2.4): 7.2 ms for the first pass in a cold JVM, 2.5 to 6.1 ms for the next four.

**What it says.**

- Compiled code on the one library is about 45 times faster than walk on this loop.
- It is of the order of a hundred times slower than Java: 0.8 s against 7 ms cold, which is about 110 times, and more against a warm pass. Per iteration, about 160 ns against about 1 ns.
- Boxing does not explain that distance. The Java models of the compiled run time's boxes behind a generic array put boxing at about 7 times on a dot product (F-11). So a factor of 15 or more stands in what the one library and the generated code put between the loop and the array: the read through the store's native wrapper, with a check of the thread and the transaction on every access and a `cast` on every read (F-333; `reviews/parallelism-foundations-2026-11-08.md`, section 6), the sequential range's closure for each iteration, and the transaction check and the box on the accumulator (R-641). None of these has a measured share. The nearest numbers on file, from other sessions and on the prelude, are 37 ns an iteration for a scalar loop (F-12) and 31 ns an element for a loop over the prelude's vector (F-40).
- For scale: one training step of the pure-Java microGPT is 0.113 ms, about 200K multiply-adds (`java-baseline/python-comparison.md`, section 1). At 160 ns for each, the same arithmetic written as plain loops over rank-1 arrays would take about 32 ms a step, some 280 times the baseline. That is arithmetic on one timing, not a forecast: the model is not written as plain loops, and section 5.2's factor for the library's matrix product comes on top.

**What it cannot say.**

- Nothing about steady state. The compiled loop ran for 0.8 s in all, with the JIT's warm-up inside it.
- Nothing certain as a ratio. It is one run, not a pair, on a machine at a load of 3.7 to 4.8 on four CPUs.
- Nothing about unboxed numbers. Every number in it is a box; decisions A and B are not built. The verifier was of
~~~~

## [S65] explorations/compile-ladder/plan-31/probes/switch-rehearsal.md, "5. One timing"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-31/probes/switch-rehearsal.md#5. One timing'`

explorations/compile-ladder/plan-31/probes/switch-rehearsal.md:228-235, 877 bytes.

~~~~
## 5. One timing

One timing, on a shared machine with other sessions running (load average 3.7 to 4.8 during it), the verifier off for the compiled run, `FORTRESS_THREADS=1`, OpenJDK 25, nproc 4, Intel Xeon @ 2.30GHz. The program, `DotU`: `Dot`'s two arrays of 1,000 `RR64`, and the loop `s += a[i] b[i]` over them run 5,000 times, 5 million iterations; both runs print `total = 2.4975E9`.

    compiled against the one library   real 1.4 s    (fortress run, JVM start included)
    walk, base build                   real 39.8 s   (JVM start and walk's load of the library included)

`Hello` alone takes 0.6 s compiled and 3.8 s under walk, so about 0.8 s against 36 s for the loop, some 45 times. It is one pair of runs, not taken together, and no claim about microGPT: the loop reads rank-1 arrays through `get` with boxed numbers and uses none of the library's reductions.
~~~~

## [S66] explorations/java-baseline/REPORT.md, "7. The rehearsal's loop"

`facts-extract.sh 'doc:explorations/java-baseline/REPORT.md#7. The rehearsal's loop'`

explorations/java-baseline/REPORT.md:288-300, 1605 bytes.

~~~~
## 7. The rehearsal's loop

`compile-ladder/plan-31/probes/switch-rehearsal.md`, section 5, gives the first compiled Fortress program with an array that ran against the interpreter's library: `DotU`, two arrays of 1,000 `RR64` and the loop `s += a[i] b[i]` over them run 5,000 times, 5 million iterations. `DotU.java` is that loop in plain Java with `double[]`, the same sizes and count; the rehearsal's source is not in the tree, so the fill (`a[i] = i`, `b[i] = 1.0`) is the one that gives its printed values, and it prints the same `total = 2.4975E9`. `./run.sh dot`, load 2.0 before and 1.9 after:

| What | Time |
|---|---|
| Fortress under walk, whole process (the rehearsal's one timing) | 39.8 s |
| Fortress compiled against the one library, whole process, the verifier off (the rehearsal's one timing) | 1.4 s |
| Java, whole process, 30 runs | median 44.3 ms (quartiles 42.5 to 46.6, min 40.0, max 53.5) |
| Java, the loops' own time in a cold JVM, 30 runs | median 7.47 ms (7.04 to 8.76) |
| Java, in process after 2 s of warm-up, 5 forks of 30 samples | fork medians 4.37 to 4.50 ms (min 4.23), 0.87 ns per iteration |

The two Fortress numbers are another worker's single timing, in another session, at another load (3.7 to 4.8), not taken with the Java's. That report puts a one-line program at 0.6 s compiled and 3.8 s under walk, so about 0.8 s and 36 s for the loop. Against the Java's cold loop of 7.5 ms that is of the order of 100 times for compiled Fortress and of 5,000 times for walk; as whole processes, of the order of 30 and 900 times. These are orders of magnitude and no more.
~~~~

## [S67] explorations/compile-ladder/rung-static-argument-inferred/REPORT.md, "Step 1, R-731: the reduction"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-static-argument-inferred/REPORT.md#Step 1, R-731: the reduction'`

explorations/compile-ladder/rung-static-argument-inferred/REPORT.md:15-28, 3205 bytes, cut at 2500.

~~~~
### Step 1, R-731: the reduction

`SUM[j <- 0#i] f(j)` is desugared, before the checker, to `__bigOperator(BIG +(), fn (r, u) => __generate(0#i, r, fn j => u(f(j))))` (`ProjectFortress/src/com/sun/fortress/nodes_util/DesugarerUtil.java:138-197`). The checker types each argument alone first; `BIG +()` has no argument to fix `T extends AdditiveGroup[\T\]`, the bound gives no instance, the argument has no type, and the call was refused before any attempt.

`typedApplicationOfArg` (`Functionals.scala:790`) now asks `reductionApplication` (`:634`) first. It answers only for a call of `__bigOperator` whose argument is the pair of a big operator's call with no argument and no written static argument, and the clauses' function expression. The rule as built, in order:

1. Where the big operator typed alone has an instance (a plain bound, or no static parameter), the call is checked as it is written, in a try checker. If it is accepted and its type converts to the expected type, that result is the answer: nothing changes for a reduction that was accepted before. This includes the retry that gives a plain-bounded big operator the reduction's expected type (`compiler_tests/InferBigOperatorExpectedType`).
2. Else the static argument is written as the reduction's expected type, if the type meets the bounds of the big operator's one static parameter, and the call so written is checked. It is the answer if it is accepted and its type converts to the expected type. The elements are then converted to the expected type where they are passed to the unit function.
3. Else it is written as the type of the reduction's body, under the same two conditions. The body's type is read by `reductionBodyType` (`:700`): the clauses are checked at a `__bigOperator` candidate's parameter type with each of its static parameters at `Any`, and the type is that of the argument of the unit function, a numeral at its default.
4. Else nothing is accepted. Where the big operator has no instance alone, the call is then checked, for its refusal, with the body's type written, or else the expected type, where that type meets the bounds; otherwise as before.

A static argument is written only for a big operator whose declaration without arguments has exactly one static parameter, a type, and only a type that meets its bounds (`:656-679`). Both checks are the rule's own because the checker does not check a written static argument against its bound (R-470), and because a written list shorter than the para
~~~~

## [S68] Specification/basic/expressions/aggregate.tex, "Array Expressions"

`facts-extract.sh 'doc:Specification/basic/expressions/aggregate.tex#Array Expressions'`

Specification/basic/expressions/aggregate.tex:117-229, 5271 bytes, cut at 2500.

~~~~
\subsection{Array Expressions}
\seclabel{array-expr}

Array element expressions are enclosed in brackets. Element expressions
along a row are separated only by whitespace.
Two dimensional array expressions are written by separating rows with
newlines or semicolons.  If a semicolon appears, whitespace before
and after the semicolon is ignored.
The parts of higher-dimensional array expressions are separated
by repeated-semicolons, where the dimensionality
of the result is equal to one plus the number
of repeated semicolons.
The type of a $k$-dimensional array expression is
\EXP{\TYP{Array}k\llbracket{}T, 0, n_{\mathrm{0}}, \cdots,
         0, n_{k-1}\rrbracket},
where $n_0, ..., n_{k-1}$
are the sizes of the array in each dimension\footnote{
As of March 2008, the Fortress library provides \EXP{\TYP{Array}k} types for
$1 \le k \le 3$.}, and where \VAR{T}, for an expression that writes no
static argument, is as follows.
Where the expression stands at a place whose declared type is an array type,
\VAR{T} is that type's element type, and each element expression is of that
type or converts into it, as a value does at a place of that type, a numeral
from its exact value.
Elsewhere \VAR{T} is the narrowest type that each element expression is or
converts into, chosen as for the arguments of a type parameter that is the
whole type of the parameters at which they are passed
(\secref{static-arg-inference}), numerals alone at the narrowest default that
holds every one of them; where there is no such narrowest type, \VAR{T} is the
union type of the types of the element expressions, each numeral at its
default.
\revision{revival-array-element-type}{The Working Draft of February 2011 gave
\VAR{T} as the union type of the types of the element expressions.
A numeral's own type is no element type, and the type of an argument that a
type parameter meets is chosen among the types into which the arguments
convert; the revival decided on 8~December 2026 that the elements of an array
expression meet by that rule.}
This type can be abbreviated as
\EXP{T [n_{\mathrm{0}}, \cdots, n_{k-1}]}.




A $k$-dimensional array \VAR{A} is indexed by placing a sequence of
$k$ indices enclosed in brackets, and separated by commas, after an expression
evaluating to \VAR{A}.
Thus, the index is rendered as a subscript.
By default, arrays are indexed from 0.  The
horizontal dimension of a two-dimensional array is the last dimension
mentioned in the array index.  For example:
\input{\home/basic/exam
~~~~

## [S69] explorations/compile-ladder/rung-toplevel-array-literal/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-toplevel-array-literal/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-toplevel-array-literal/REPORT.md:9-22, 2779 bytes, cut at 2500.

~~~~
## What changed and why

Commit 06b90ba6cf, on `wip/rung-toplevel-array-literal`, cut from db352c1776. Three files of walk, four tests.

Walk evaluates an array literal to a paste, an `IUOTuple` (`Evaluator.forArrayElements`). In a block, `LHSEvaluator.forLValue` builds a paste into a library array when the variable has a declared type that is the array trait of the paste's rank. At the top level nothing built it: an immutable variable's cell (`LazilyEvaluatedCell`) kept the paste, and `BuildEnvironments.forVarDecl4` then compared the paste with the declared type and stopped.

1. `LHSEvaluator.libraryArray(paste, declared, at)` (`LHSEvaluator.java:120-152`) is the block's building code, moved out of `forLValue` unchanged: the element type from the declared type, the factory `arrayK[\T, sizes\]()` at the paste's extents, the copy. It returns null where the declared type is not the array trait of the paste's rank. `forLValue` calls it (`:204-206`) and keeps its other arms as they were.
2. `LHSEvaluator.topLevelArray` (`:154-168`) calls it for a top-level variable: it returns the paste itself where nothing is built, so that `forVarDecl4`'s 'Type mismatch binding' stays the report, and it reports an element that the array refuses as 'Unification error: ...' at the literal, as `Evaluator.invokeMethod` and `Fcn.functionInvocation` do for a call (`Evaluator.java:1047-1053`). Without the wrap the run printed `null`: no call encloses a top-level binding, and the `UnificationError` lost its message on its way out of the task pool.
3. `LazilyEvaluatedCell.getValueNull` (`LazilyEvaluatedCell.java:71-74`) builds the literal of an immutable variable declared with a type when the cell is first forced, before the coercion to the declared type that the cell already made. So every reader sees the array: an initializer above the declaration, a function, an importer, and `forVarDecl4`'s check, which now passes, or refuses an array of another size.
4. `BuildEnvironments.forVarDecl4`, mutable arm (`BuildEnvironments.java:764-767`), builds a `var` variable's literal before its type check. `forVarDecl3` (`:718-723`) gives the cell that a `var` holds before its initialization the declared type, so that an initializer above it that subscripts the variable sees the array and not the paste.

A field declaration takes the same passes (`BuildObjectEnvironment` extends `BuildEnvironments`), so a field of a singleton or of a constructed object that is declared with an array type and boun
~~~~

## [S70] explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md:12-27, 3724 bytes, cut at 2500.

~~~~
## 1. What changed and why

Commits on `wip/rung-walk-evaluator-where`, each pushed:

| commit | row | file and member |
|---|---|---|
| `b1d4abb81e` | R-1163 | `interpreter/evaluator/Evaluator.java`, `forMathPrimary(MathPrimary, boolean)` (`:1235-1262`): the refusal 'an exponentiation should not be immediately followed by a postfix operator' (base `:1255-1259`) goes; the loop's refusal of a subscripting or an exponentiation after an exponentiation (`:1248-1251`) stays; the comment above it says the rule as it now holds. |
| `db390ed9e8` | R-1105 | `interpreter/evaluator/values/Coercions.java`, `coerceTuple` (`:320-339`) and a new `arrayAt` (`:340-353`): a tuple element that is an array literal, at an element type that is the library's array of its rank, is built at that type by `LHSEvaluator.libraryArray`; where it is not, or an element does not fit, the element converts by coercion as before, or the tuple does not convert, and the binding's own check refuses it. |
| `22412b08b1` | R-1256 | `interpreter/evaluator/values/FGenericFunction.java`, the instance factory `Factory.make` (`:108-115`) calls a new `checkWhere` (`:119-152`): at an instance whose static arguments are not symbolic, each constraint `T extends S` of the function's own where clause on one of its type parameters must hold, else 'Ob must subtype A'; a where clause that introduces variables of its own is not checked. A call of an overload set catches the refusal as any instantiation failure and skips the declaration (`OverloadedFunction.java:2691-2695`), so the other declaration runs. |
| `be824e3ded` | R-1248 | `interpreter/evaluator/values/GenericFunctionOrMethod.java`, `GenericComparer.compare` (`:73`) ends with a new `compareWhere` (`:82-94`), over the `T extends S` constraints that the symbolic instance reads (`SingleFcn.createSymbolicInstantiation`), by `extendsOf` and `whereOf` (`:96-115`); `FGenericFunction.getSymbolic` (`:49-51`) and `GenericConstructor.getSymbolic` (`:172-181`) lose the team's TODO, and the constructor reads its object's where clause where its symbolic instance is made, through a new `GenericConstructor.getWhere` (`:196-198`). |
| `08a1c4ead0` | R-1247 | `interpreter/evaluator/EvaluatorBase.java`, `BoundingIntervals.joinPut` (`:144-150`): a type joined into a type parameter's interval that shares no subtype with its upper end is a unification error, 'Cannot unify ZZ32 with Shape, the bound of T', where the lattice's meet stopped with '** bug! Meet(ZZ32, Shape) not 
~~~~

## [S71] SKEPTIC.md, "4. My programs, old code against new"

`facts-extract.sh 'doc:SKEPTIC.md#4. My programs, old code against new'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 341 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#4. My programs, old code against new        NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#4. My programs, old code against new -> no such file: SKEPTIC.md

fact

## [S72] explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md, "2. R-1323: closed"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md#2. R-1323: closed'`

explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md:42-63, 1640 bytes.

~~~~
## 2. R-1323: closed

**History.**
- R-1323 was measured at `0c906b96d7`.
- `d371fc0b91` (rung E of climb batch 38c) made `Coercions.coerceTuple` build an array literal inside a typed tuple. Its test is `tests/TypedTupleArrayLiteralWalk.fss`, which asserts the `ZZ32[2]` case.
- No other commit since then touches `Coercions.java` or `LHSEvaluator.java`: `git log 0c906b96d7..690f0eaa69` on those files lists only `d371fc0b91`.
- Rung E's skeptic ran `(RR64[2], ZZ32) = ([1 2], 3)` on the old and new code: 'Type mismatch binding' or 'not assignable' before, `3.0` after (`compile-ladder/rung-walk-evaluator-where/SKEPTIC.md`, section 4).

**At `690f0eaa69`, under walk:**

    bin/fortress explorations/reviews/numeral-places-audit/walk/NpArr1.fss  ->  ... arr.14 t: (RR64[2], ZZ32) = ([1 2], 3) [0][0]: RR64 1.0, exit 0
    bin/fortress TupleRR64ArrayLiteral.fss                                 ->  PASS, exit 0

`TupleRR64ArrayLiteral.fss` asserts the element's type and values in four places: a block, the top level, and a tuple binding in each.

**The compiled path** (one) refuses the same program at the checker:

    :8:24-32   Right-hand side has type (Array1[\ZZ32,0,2\], NaturalNumeral[\1,10,3\]), but declared type is (Array1[\RR64,0,2\], ZZ32).
    :9:31-33   Right-hand side has type Array1[\ZZ32,0,2\], but declared type is Array1[\RR64,0,2\].   (R-1151's own message)
    (the same at lines 11 and 16; 4 errors, exit 255)

The tuple-type form at lines 8 and 11 is filed as **R-1334**. For contrast, `t: (ZZ32[2], ZZ32) = ([1 2], 3)` passes the checker and stops at the code generator: 'Can't compile ArrayElements' (R-1245).
~~~~

## [S73] explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md, "R-1391"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md#R-1391'`

explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md:31-33, 996 bytes.

~~~~
### R-1391

`toMethodArrows` read a dotted method's receiver as its self type, `Again[\O\] & O` for `Again[\T extends Again[\T\]\]` at `O`, below `Other`; so `Again`'s `m(o: T)` was more specific than `Other`'s `m(o: O)`, the compiled path ran `Other`'s and walk `Again`'s (R-1391's notes). P-157 reads the self type in the exclusion test alone. Now the receiver is the plain trait type where the self type lists its self-type parameter, the one form that the disambiguator writes for an F-bound (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/SelfParamDisambiguator.scala:78-81`, read the same way at `:259-269`), and the self-typed arrow goes to `exclusionArrows`, which `validOverloadingInner`'s exclusion test reads, as for a functional method. The pair is unordered and meets at `O`, which declares no `m`: refused. Two self-typed traits on one line, as `TraitMethodDiamondRedeclaredGenericCompiled`, stay ordered by their plain receivers, which `lowerByReceiver` read before.
~~~~

## [S74] explorations/compile-ladder/rung-method-forwarders/REPORT.md, "Decisions"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-method-forwarders/REPORT.md#Decisions'`

explorations/compile-ladder/rung-method-forwarders/REPORT.md:152-161, 2769 bytes, cut at 2500.

~~~~
## Decisions

1. **The lower type's declaration replaces, not the path-wise `providedMethods`.** Ways: (a) the checker's `providedMethods`, the specification's inheritance path by path; (b) the team's rule, a declaration of a strict subtype replaces, with the comparison repaired; (c) keep `allMethodsNotIdenticallyCovered` and drop a second method of one name and descriptor as it is written. I built (a) first: it passed the two tests and then wrote `m` twice into `object O extends { X, A, B }` of the plain diamond (`ClassFormatError: Duplicate method name "m" ... in class file PDiamond$O`), a program that prints B on the base and under walk. (b) keeps that program and repairs R-990. (c) is the rehearsal's hack, whose choice depended on the order. Chosen: (b).
2. **A new function, not a repair of `removeIdenticallyCoveredMethods`.** Ways: repair the shared helper, which also feeds the dispatch methods' gathering (CodeGen.java:499, :1147 on the base) and `methodsNamed`; or a new function for the forwarders only. Chosen: the new function. The shared helper's other callers decide which declarations a dispatch method holds, a reserved point, and no test of this rung fails through them.
3. **The api's body by the checker's reading.** Ways: forward to every body-less declaration of an api's trait; forward to those without the modifier `abstract`; read the exporting component's index for a body. Chosen: the second, the checker's `isAbstractFnDecl`, with a field's getter and setter left out, since a trait's field never has a body. The third is exact but needs the component's index, which a compile against an api does not hold.
4. **The looked-up signature removes parameter 0 only where not narrowing.** Ways: remove parameter 0 in every case; or leave the narrowing call as it is. Chosen: the second. The narrowing call's signature has no leading self and its own TODO ('Buggy if narrowing self and not-self', CodeGen.java:861); no test of mine fails through it.
5. **Step 1's test shaped round R-695,** as the section above says. Way not taken: keep the object below `Tord` and wait for rung K, which would leave the test red in this rung.
6. **R-573's kin as an expected failure with a rewrite of R-573, not a new row.** The defect is R-573's by its message and its site; the new program is its self-second case, which R-571's note named.
7. **The diamond as a plain test and a new row (home 3).** The plain diamond's answer is the base's and walk's; the test guards the rule of 
~~~~

## [S75] explorations/compile-ladder/rung-method-forwarders/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-method-forwarders/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-method-forwarders/REPORT.md:11-17, 2509 bytes, cut at 2500.

~~~~
## What changed and why

Three edits of the code generator, in the members that the rung's section names.

1. **One method once (R-990; fork M1).** `CodeGen.dumpMethodChaining` gathered its candidates with `STypesUtil.allMethodsNotIdenticallyCovered`, which drops a declaration that a declaration of a strict subtype covers with an equivalent domain. It compared the two domains as schemas over each declaring trait's own static parameters, bounds included (`fullyReplacedMethodDomain`, STypesUtil.scala:1599). For `mx(self, other: T): T` in `Mmx[\T extends Mmx[\T\]\]` and in `Tord[\T extends Tord[\T\]\]` the two schemas differ in the bound, so neither covered the other, both stayed, and each got a forwarder under one name and descriptor. The gathering now calls the new `STypesUtil.allMethodsNotReplaced` (STypesUtil.scala:1748; CodeGen.java:980): a declaration is left out when another of the same name and kind, with self at the same position, is declared by a type strictly below its own and has the same parameter types without self, compared at the instance that the extends clauses give (`paramsWithoutSelfApart`, STypesUtil.scala:1780, the comparison of `providedAndOverridden`). The rule is a property of pairs of declarations, so the result does not depend on the order in which the methods are gathered.
2. **A body in an api's trait (R-732; fork M2).** The loop skipped every declaration without a body. A declaration read from an imported api never has one. `hasBodyInItsTrait` (CodeGen.java:1051) now keeps a body-less declaration whose declaring trait is named with an api and which has no `abstract` modifier, the reading of the checker's `isAbstractFnDecl`; a field's getter or setter stays skipped. The forwarder that `generateForwardingFor` then writes calls the static body, or for a generic method the closure finder, in the api trait's class of default methods, which the exporting component's jar holds.
3. **Self not first (R-571).** `generateForwardingFor` looks a forwarder up among the names and signatures of the object's dispatch methods, so as not to write it beside one. It built the signature to look up by removing parameter `selfIndex` from the static body's signature, whose self is always first; with self second it removed the first argument instead and found nothing, and the forwarder was written beside the dispatch method of the same name and descriptor. Where it is not narrowing it now removes parameter 0 (CodeGen.java:870-873). The narrowing call is u
~~~~

## [S76] explorations/compile-ladder/rung-compiled-pair-dispatch/SKEPTIC.md, "What I checked"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-pair-dispatch/SKEPTIC.md#What I checked'`

explorations/compile-ladder/rung-compiled-pair-dispatch/SKEPTIC.md:7-28, 7190 bytes, cut at 2500.

~~~~
## What I checked

1. **Stages.** `git diff --name-only d503b733f2...cf768bd1df` lists one path outside `explorations/` and the test folders, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`, the code generator, which neither the count stage nor the distance stage runs. REPORT.md says no stage ran, as the record's section asks ("The stages. None"). No checker, Scala or generated code changes, so I ran no count stage.
2. **Test first**, read in the worker's transcript (`rung:P`), by time and call id:
   - `OverloadedMethodTupleParameterCompiled`: `git mv` of the `XXX` files at 01:49:22 (`hCG5ZA`); 'Expected failure: …' echoed in the command that started the harness at 01:49:49 (`oFHHQH`), on the seeded base code; red, 'Caused by: java.lang.VerifyError: Bad local variable type', '…Pairs.get(Lfortress/AnyType$Any;)…FZZ32; @19: aload_2', 'Tests run: 3,  Failures: 1' (`dMiBZ5`); the first edit of `OverloadSet.java` at 01:54:15 (`3FHTEk`), its build at 01:54:32. The test's later forms were run red on the old code (02:02, `MmQ7hc`; 02:50:52, `RtVwJy`, '@35: aload_2'), and its `TwoPairs` case red at 02:44:49 (`i7w7ZB`, 'FAIL:  0 =/= 56') before the elements arm's edit at 02:45:11 (`F7uGNo`).
   - `OneLibraryRunMatrixSizes`, `OneLibraryRunRankThreeArray`: red at 01:50:07 (`CnqYup`), before the first edit, '…Array2?…$DefaultTraitMethods.\=_\{_\}(…) @37: aload_2', 'Tests run: 4,  Failures: 2'.
   - `OneLibraryRunCovariantAppend`: red on the old code at 02:05:15 (`fbDeLh`), 'ClassCastException: class CovariantCollection$\=Append?… cannot be cast to class CovariantCollection$CovariantCollection?T?', 'Tests run: 2,  Failures: 1', ended 02:05:29, before R-1278's edit at 02:06:26 (`beiKbx`).
   - The promoted siblings: red on the old code at 02:16 (`cpd6Ur`), each line echoed first.
   - Passing: the worker's last run after its last change of code (build ended 02:50, the run at 02:50:52, `RtVwJy`/`UYUWbD`): 'OK (11 tests)', 'OK (2 tests)' (`toops`), 'OK (8 tests)'. Then `ant testQuick` (library 86, othercompiler 263, compiler 1997, 'BUILD SUCCESSFUL') and `ant testOneLibrary` (93, 'BUILD SUCCESSFUL') on `44676da5ae`, read in the worker's logs.
   No test is shown failing another way than its line stated.
3. **The diff**, line by line, against the section, fork P1 (`explorations/coordinator/CLIMB-BATCH-39.md`, "Forks the batch takes", item 5) and F-378:
   - R-1054: where the dispatch method's descriptor takes one value (`dispatchArgCount`, `O
~~~~

## [S77] explorations/compile-ladder/rung-return-rule-object/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-return-rule-object/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-return-rule-object/REPORT.md:12-18, 3252 bytes, cut at 2500.

~~~~
## What changed and why

**The rule as built** (`OverloadingOracle.scala:114-122`, `:136-167`). `satisfiesReturnTypeRule(f, g)` builds, for `f` more specific than `g`, the special arrow `ra` over `f`'s static parameters and the static parameters of `g` that the domains do not force (the "kept" ones), with the domain `d1 ∩ d2` and `g`'s return type, and asks whether `f`'s arrow is a subtype of `ra`. Before this rung every instance of a kept parameter was compared. Now `meetingInstances(d1, d2, kept)` reads `g`'s domain `d2` and return type first: where a kept type parameter `T` of `g` is a whole parameter type of `d2` (the whole domain, or one element of its tuple) and `f`'s domain `d1` has an object type `C` at that position, `T` is replaced by `T ∪ C` in `d2` and in `g`'s return type. An object type is a `TraitType` whose index is an `ObjectTraitIndex`, with or without static arguments, or the self type of one. Where `T` stands at several positions, the union takes each object type found there. Nothing else is changed: a kept parameter inside a static argument, as `T` in `List[\T\]`, a size, a parameter whose position in `d1` is a trait, a tuple or an arrow type, and a domain with varargs or keywords are read as before.

**Where the paper's condition is read.** The paper counts the instances `U -> V` of the special arrow with `U` not `Bottom` (`Papers/Types/overloading-check.tick:180`). At a position where `f` has the object type `C` and `g` has `T`, the instance's domain holds `C ∩ T`. Below an object type there is only the object (`Specification/basic/types-vals-vars.tex:288`), so `C ∩ T` is not `Bottom` exactly where `C` is a subtype of `T`. The instances with `C <: T` are exactly the types `T ∪ C` for `T` within its bound (each such instance `T'` equals `T' ∪ C`; `f` more specific than `g` puts `C` within the bound). So the substitution keeps every instance whose domain can meet, and drops only instances whose domain is `Bottom`: the rule accepts no pair that the paper's rule refuses. It is one sufficient reading of "not `Bottom`", at object types only; the instances it still compares without need are those that only a `comprises` clause, a tuple type or a function type shows empty.

**The dispatcher's return** (`OverloadSet.java:1800`, `:1830`, `:1947`, `:1958-1971`). With the checker's repair alone the pair compiled and the run died as the class of the generic declaration's instance loaded: the dispatcher of `ident[\Square\]` holds the a
~~~~

## [S78] explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md:13-41, 5676 bytes, cut at 2500.

~~~~
## What changed and why

**R-1054.** A dispatch method of an overload set whose members take one parameter is written by `OverloadSet.generateCall` (`OverloadSet.java:1436`). For a member whose one parameter is a tuple, the arm made its type tests from the tuple's elements, and its call loaded each element from a local of its own, `argumentLocal(j, firstArgIndex)`. A compiled method takes such a parameter as the elements, one JVM parameter each (F-378), so the arm is right where the dispatch method takes the elements too, which it does where its descriptor is a tuple member's (a tuple member is the principal, as `other_compiler_tests/toops`'s `f` at `(Any, Any)`), and wrong where the dispatch method takes the tuple as one value, which it does where its members' parameter types join to another type: an object's `get(t: (ZZ32, ZZ32))` beside `get(s: String)`, and the one library's `Array2` and `Array3` subscripts at the pair index, at `Range[\(ZZ32,ZZ32)\]` and at the open range. There the arm tested locals 0 and 1, `self` and the boxed pair, and loaded locals 1 and 2, of which 2 does not exist, and the JVM refused the class, 'Bad local variable type'.

Now `generateCall` reads the number of the dispatch method's JVM parameters from its own descriptor (`dispatchArgCount`, `OverloadSet.java:1457-1458`, by `getSignature(selfIndex())`, the descriptor that the definition writes, counted by `NamingCzar.parseArgs` as `CodeGen.forwardToPrincipal` counts one, `CodeGen.java:9093-9095`). Where it is one and the member's one parameter is a tuple of two elements or more, the arm's one type structure is the whole tuple's (`OverloadSet.java:1476-1486`), tested at the argument's local by the tuple's `isA`, and the call casts the argument to the tuple and pushes its elements by the tuple's typed getters (`pushTupleElements`, `OverloadSet.java:1931-1947`, called at `:1904-1907`) before the call at the member's descriptor. Where the dispatch method takes the elements, the arm stays elementwise, and its tests now read the dispatch method's argument locals (`element_arms`, `OverloadSet.java:1452`, `:1489-1492`, `:1550`): they read from local 0, which in an object's dispatch method is `this`, so the arm at `(ZZ32, ZZ32)` beside `(Any, Any)` never ran (the test's `TwoPairs` case, 'FAIL: 0 =/= 56' before). The partition is unchanged (`partitionByMethodArgCount`, `CodeGen.java:1797`, rung G's file), as the record asks.

`javap -p -c` of `Array2`'s `\=_\{_\}(Any)` in `caches-one/byt
~~~~

## [S79] explorations/compile-ladder/rung-checker-numerals-meeting/SKEPTIC.md, "3. An array literal still kept a numeral's own type (settled fix `c361dacf0c`)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-numerals-meeting/SKEPTIC.md#3. An array literal still kept a numeral's own type (settled fix `c361dacf0c`)'`

explorations/compile-ladder/rung-checker-numerals-meeting/SKEPTIC.md:72-79, 972 bytes.

~~~~
### 3. An array literal still kept a numeral's own type (settled fix `c361dacf0c`)

R-1373's fallback, each numeral at its default where no type holds a join, was added at a join only (`Functionals.numeralsAtDefault`). `SkArrJoin`, `apart = ["s" 1]` and a `typecase` on its element:

    bin/fortress typecheck (head):   SkArrJoin.fss:7:7: The typecase clause, ZZ32, is unreachable.
    bin/fortress typecheck (after):  (that error gone; the program's one other error, [k l 2.5] at QQ where it asks RR64[3], stays, as walk's __DefaultVector[\QQ,3\])

Settled by aggregate.tex, "Array Expressions": "where there is no such narrowest type, T is the union type of the types of the element expressions, each numeral at its default". `Misc.numeralsAtDefault` now converts each numeral of such a literal into its default (`defaultNumeral`). Test: `ArrayLiteralTypedElementsMeet` adds `["s" 1]`; head 'The typecase clause, ZZ32, is unreachable.'; base red; after `OK (22 tests)`.
~~~~

## [S80] explorations/compile-ladder/rung-numeral-block-end/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-numeral-block-end/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-numeral-block-end/REPORT.md:9-28, 4304 bytes, cut at 2500.

~~~~
## What changed and why

The base is 647163a9c4. The rung's commits on `wip/rung-numeral-block-end`: `7fb38bbe30` (the checker's edit and the tests), `20fe9f78c5` (Appendix I's sentence), `19e7e678e8` (the refusal test widened to `RR64`, and its new name in that sentence). One launch worked the rung.

**The cause as found.** A function's body is checked by `checkExpr(body, rt, ...)` (`scala_src/typechecker/impls/Decls.scala:230`). The block passes the expected type to its last element without converting it (`impls/Misc.scala:435`), and after a local declaration that last element is a `LocalVarDecl` (or a `LetFn`) whose own body is the rest of the block. So the block's type is the numeral's own type, `NaturalNumeral[\1,10,4\]`, and `STypeChecker.checkExpr` falls to its conversion (`scala_src/typechecker/STypeChecker.scala:538-539`): first `numeralJoinInto`, the join that converts each numeral of a result position where it stands, then `coercions.buildCoercion` of the whole expression. The join's test of whether a result position is a numeral, `numeralResult`, and its rewrite, `joinInto` (`impls/Functionals.scala:1304-1313`, `:1334-1385`), had cases for a block, `do`, `if`, `case` and `try`, and none for a `LocalVarDecl`, a `LetFn` or a tuple. So `buildCoercion` wrapped the whole `do` block in a `TraitCoercionInvocation` (the type-checked tree of `four()`, dumped by `fortress typecheck -out`, shows `(FnDecl ... _body=(Some _value=(TraitCoercionInvocation ... _arg=(Do ...`), and for a block that ends in `(1, k)` a `TupleCoercionInvocation` around the whole block. The coercion desugarer writes `_RewriteFnApp(coerce_ZZ32[\1,10,4\], block)` (`compiler/desugarer/CoercionDesugarer.scala:97-100`), or binds the tuple to fresh variables and calls the coercion on a variable (`:112-145`). The code generator folds a numeral's coercion only where its argument is the numeral itself (`numeralCoercionSiteDesc` and `isNumeralCoercionCall`, `compiler/codegen/CodeGen.java:7745-7768`); on a block or a variable it takes `emitFnApp`, whose call of a reference with static arguments is a closure call (`useClosure`, `CodeGen.java:8002-8013`), and `forFnRef` writes the reference as a function value: a `GETSTATIC` of the closure of the generic coercion at its uninstantiated arrow type, `NaturalNumeral[\n,r,v\] -> ZZ32` (`CodeGen.java:4252`). The run then loads that closure, whose body reads the static parameter `v` as a class, `fortress/CompilerBuiltin$v`. A typed binding does not tak
~~~~

## [S81] explorations/compile-ladder/rung-numeral-block-end/SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-numeral-block-end/SKEPTIC.md#Findings and fixes'`

explorations/compile-ladder/rung-numeral-block-end/SKEPTIC.md:33-65, 5394 bytes, cut at 2500.

~~~~
## Findings and fixes

**1. A numeral out of range that ends a block after a local declaration compiles and dies at run time** (defect of the change: a sibling site its own repair owes). `NumeralConversion.outOfRangeAt` (`CoercionOracle.scala:591-603` at `301d40b54e`, the object beside the oracle in its file) walks the join's result positions and had no case for a `LetExpr`, which the rung added to `numeralResult` and `joinInto`. So for `nn(): NN32 = do k: ZZ32 = 3; 5000000000 end` the join declined the numeral, `buildCoercion`'s range test (`CoercionOracle.scala:186-187`) found nothing, and the oracle wrapped the whole block in the generic coercion: R-1014's crash, which the rung repairs for every numeral in range. `literals.tex`, section "Literals": "It is a static error if the numeral's value lies outside the range of that type, or rounds to an infinity there" (`Specification/basic/expressions/literals.tex:209-210`); P-173: "a numeral outside the type's range is refused statically". The ways: `outOfRangeAt` reads a `LetExpr` by its body, as the join now does (taken: one line, the pairing of the two walkers that `a26e74f5c8` made); the join returning the refusal itself (it returns an `Option` of the tree, with no message, and the error path already reads `outOfRangeAt`, `STypeChecker.scala:540-543`); a ledger row and an expected-failure test (it would leave a crash at the very place the rung repairs). Test: two cases added to `compiler_tests/NumeralJoinBeyondRange.fss` (`viaDecl` at `:20-23`, `viaDeclTuple` at `:24-27`, after `run()` so that the lines that `XXXNumeralJoinBeyondRange.test` pins do not move), and two lookaheads in its `.test`.

       ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skeptic-head ProjectFortress/compiler_tests XXXNumeralJoinBeyondRange.test ...    (08:55:04Z, the worker's head, before my edit)
        Saw failure, but did not satisfy compile_err_WImatches; expected
       1) ProjectFortress/compiler_tests/NumeralJoinBeyondRange(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
       Tests run: 7,  Failures: 1,  Errors: 0
       old-fortress.sh /home/user/fortress-base36 .../tmp/old-caches junit .../XXXNumeralJoinBeyondRange.test ...    (08:55:23Z, the base's code)
       3) .../NumeralJoinBeyondRange(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
       ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skeptic-fi
~~~~

## [S82] explorations/compile-ladder/rung-checker-small-defects/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-small-defects/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-small-defects/REPORT.md:11-22, 4465 bytes, cut at 2500.

~~~~
## What changed and why

Each row has its own commit, test first; the test and the fix share it.

1. **R-842, commit f7638f1582.** `ExportChecker.scala:893-955` adds `fieldByAccessors`, `standsForField`, `needsSetter`, `isGetterFor` and `isSetterFor`. `handleOne` (`:851-853`) takes an api field that is not `hidden` as met when the component has a getter of each name, with no static or value parameters and the field's type, and, where the field is `settable` or `var`, a setter of that name with one value parameter of the field's type and no return type or `()`; `allAbstractsMadePublic` (`:811`) takes such a getter or setter as declared by the api's field. A `hidden` field keeps today's match, by a field. The base refused the pair twice: 'due to different field x' and 'Asbtract method x @ ... is not declared in the API'. Tests: `ExportFieldByGetter` (promoted from `XXXExportFieldByGetter`; its api and component gain `mk(): T` and `object O`, for the client), `ExportFieldByGetterRead` (a client of the api reads `mk().x` through the getter, compiled and run: 7, PASS), `ExportSettableFieldByAccessors`, `XXXExportSettableFieldGetterOnly` (a settable field with a getter alone stays refused).
2. **R-768, commit b5b545755f.** `equalStaticArgs` (`ExportChecker.scala:671-682`) gains an `SBoolArg` case, through the new `equalBoolExprs` (`:685-691`: two `BoolBase`s by value, two `BoolRef`s by name), and an `SOpArg` case by `equalIdOrOps`, each with `lifted`; dimension and unit arguments stay unequal, R-26. The header's list of ignored static arguments (`:73-74`) now names only `DimArg` and `UnitArg`. The `opr` case was tested first: `ExportOprStaticArg` was refused on the base ('does not define all declarations in ExportOprStaticArg'), so the case was built. Tests: `ExportBoolStaticArg` (promoted), `ExportOprStaticArg`, `XXXExportBoolStaticArgDiffers`.
3. **R-839, commit 3ed03028ca.** `equalOptListParams` (`ExportChecker.scala:722-734`), used only for an object's header (`:372`, `:753`), compares the two lists' parameter names in order by `equalNames`; functions keep `equalListParams`. Tests: `XXXExportValueParameterNames`, `XXXExportValueParameterNamesSwapped`; `ExportVarObjectParameter` stays green.
4. **R-1074, commit f6cc06a073.** `joinNumerals` (`Functionals.scala:1476-1477`) gains `case STry(_, body, catchC, _, None) => all(body :: <the catch clauses' bodies>)`. Tests: `NumeralEndsUntypedTryCompiled` (promoted, now `link` and `run`), and `NumeralTryAfterDeclarati
~~~~

## [S83] SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:SKEPTIC.md#Findings and fixes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 323 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Findings and fixes                          NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Findings and fixes -> no such file: SKEPTIC.md

facts-extract: end of 

## [S84] explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md, "2. L.worker.1 (R-744)"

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

## [S85] explorations/compile-ladder/rung-walk-overloading-names/REPORT.md, "4. R-1358's trace"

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

## [S86] explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md, "R-1357, a payload object's bridges"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md#R-1357, a payload object's bridges'`

explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md:61-63, 808 bytes.

~~~~
### R-1357, a payload object's bridges

A payload object's class (`FlatString` over `FJavaString`, the number objects over their `F...` classes) extends its payload class, the class of no supertrait, so it lacked every bridge that its supertraits' classes hold, as `String`'s `Generator⟦ZZ32⟧ indices()` at `Indexed`'s descriptor ('AbstractMethodError'). The object pass skipped three passes for it (`payloadObjectSuper == null` and `payload == null` guards). Now a payload object's class writes `laterSupertraitBridges` and `tupleElementsMethods` with an empty first-supertrait set (its `alreadyIncluded` is empty, `CodeGen.java:1147`), and `narrowingBridges`. The prelude's number objects take the same passes: the library order compiled `CompilerBuiltin` and every compiled test of the rung ran on it.
~~~~

## [S87] explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md:11-20, 5597 bytes, cut at 2500.

~~~~
## What changed and why

The rows, one at a time, each with its test first and its own commit:

1. **R-1138, a narrowing bridge's target (4bf04e027).** `generateForwardingFor` computed both the source's and the target's descriptor through `inst`, the instance of the inherited declaration's trait. For the narrowing bridge the target is the type's own declaration, whose types name the type's own static parameters; where the parent names a static parameter as the type names one of its own, `inst` replaced the type's own: `Vc[\T\] extends Ar[\T\]`, `Ar[\T\] extends Par[\Ar[\T\], T\]`, so `Par`'s `T ↦ Ar[\T\]` turned `Vc`'s `tab(f: ZZ32 -> T): Vc[\T\]` into `tab(Arrow⟦ZZ32,Ar⟦ZZ32⟧⟧): Vc⟦Ar⟦ZZ32⟧⟧`. `generateForwardingFor` now takes the target's instance as a parameter of its own (`CodeGen.java:815-829`, `:873-881`); the seven-argument form passes `inst` for both, as before, and the narrowing bridge passes `null` (`:1756`).
2. **R-1137, a closure's `self` through a trait (02f54d94a).** A generic method compiles to a generic function whose first parameter, `self`, has the static parameter `☝`, the type of `self` at the call; its class's `apply` casts that argument to the declaring trait's or object's class and the body's method takes it so (`generateGenericFunctionClass`, `forceCastParam0InApply`). The body's variable for `self` kept the type `☝`, so a closure that captured `self` took `☝` as a static parameter and a field at `☝`: called through `p: Gen[\ZZ32\]`, the field held a `Gen⟦ZZ32⟧`, and the closure's `invokevirtual Holder.g` failed verification. `GenericMethodBodyMakerFnDecl` now takes the declaring type and gives it to `self`'s parameter in the body (`CodeGen.java:2918-2955`), from `generateGenericMethod` with `STypesUtil.declToTraitType(currentTraitObjectDecl)` (`:3053`), the type `addSelf` gives `self` in a method without static parameters. The closure then holds `self` at the object's class, the method body's own type for it (javap of the probe `GenSelfDirect`: `the_function(GenSelfDirect$Holder, ...)` after `apply`'s `checkcast GenSelfDirect$Holder`).
3. **R-1149, a getter's narrower answer (3df9704c1).** `dumpOverloadedMethodChaining` classifies each declaration of `toConsider` against the type's own and writes a narrowing bridge where the own narrows it. `toConsider` (`STypesUtil.properlyInheritedMethodsNotIdenticallyCovered`) drops a declaration that another inherited one covers at the same parameter types, and the
~~~~

## [S88] explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md:15-27, 5890 bytes, cut at 2500.

~~~~
## What changed and why

All in `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, by fork G1 (`explorations/coordinator/CLIMB-BATCH-39.md`, "Forks the batch takes", item 4).

1. **R-1169** (`fca32b6036`), forOpExpr (`:6246-6267`). `BIG OPLUS[\T\]()` is an `OpExpr` whose one argument is `()`. forOpExpr evaluated its operands through evaluateSubExprsAppropriately, which visits the `VoidLiteralExpr` and pushes `FVoid`; the callee takes no parameter, so the `FVoid` stayed under the result, and the enclosing call's `invokeinterface apply` found it as its receiver: 'IncompatibleClassChangeError ... FVoid does not implement ... Arrow'. Such an operand (one argument `()` at a void domain) now goes through evalArg, which pushes nothing for `()` (`:8588-8589`), as the tuple-operand case already did. The library's `SUM a` and `BIG MAX a` (`Library/FortressLibrary.fss:3724-3725`, `:3756-3757`) are this shape.
2. **R-643** (`326dbf9240`), the generic branch of forMethodInvocation (`:8016-8017`) and the new genericMethodFinderName (`:3375-3397`). The call named the finder from the checker's overloading schema, which writes the declaration's types at the receiver's instance of the declaring trait where the receiver is a trait's `self`: `H` for `E` where `Twice[\H\] extends Gen[\H\]` calls `Gen[\E\]`'s `mp[\G\]`, and `T` and `0` for `T` and `b0` where `Vector[\T,s0\]` calls `Array1[\T,b0,s0\]`'s `ivmap`. generateGenericMethod names the finder from the declaration with its trait's own static parameters (`:3303`), so the names differed: 'NoSuchMethodError'. The call now finds, among the receiver type's methods of the name and static-parameter count, the declaration whose own finder name equals the schema's name, or whose types at the receiver's instance (allMethods' replacer), its own static parameters at their bounds, give the schema's name, and calls the finder by the declaration's name. Where none matches, the schema's name stands, as before.
3. **R-1170** (`ff29de42bc`), dumpMethodChaining (`:1121-1129`), the new laterSupertraitBridges (`:1331-1379`), parameterTypesAtInstance (`:1381-1410`) and genericNarrowingFinder (`:1417-1431`, extracted from dumpOverloadedMethodChaining, which now calls it at `:1907`). A trait's or object's class extends the class of its first supertrait only (forTraitDecl) and forwards the declared methods of the others (dumpMethodChaining), but not their bridges: `Vector`'s class, which extends `AnyVector`'s, lacked the finder
~~~~

## [S89] explorations/compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md, "Findings"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md#Findings'`

explorations/compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md:43-50, 2612 bytes, cut at 2500.

~~~~
## Findings

1. **R-1138's repair stopped short of two bridges with the same defect (a defect of the change; fixed).** The override bridge (`CodeGen.java:1557`) and the tuple-joining shadowed bridge (`:1722`) forward, with `narrowing` true, to a declaration in `funcs`, the type's own, and read its types through `super_inst`, the parent's instance, exactly as the narrowing bridge did before 4bf04e027. SkOverrideBridgeName and SkShadowTupleName die on the base and at the worker's head where walk prints PASS; renaming the trait's parameter (SkOverrideBridgeNameU) makes it run. The section's own sentence, "generateForwardingFor ..., with narrowing true, computes the target's descriptor where a parent's binding of a static parameter of the same name replaces the trait's own ...; substitute the trait's own static parameters" (`explorations/coordinator/CLIMB-BATCH-38.md:760`), and fork G1, "a narrowing bridge's target descriptor reads the trait's own static parameters" (`:675`), cover every such call; P-180, "The work cleans up defects as it goes", asks the difference between the paths fixed.
2. **An override inherited through a supertrait other than the first is bridged at the overridden declaration's instance (R-1281; recorded, not fixed).** `overrideBridges` (`CodeGen.java:1243-1258`) passes `t._2()`, the overridden declaration's instance, for the override's types as well, so its return type's own parameter stays unbound, 'W⟦U⟧', with or without a shared name. Its target needs the override's own instance in the object, which `STypesUtil.overriddenNotProvided`'s tuples do not carry: not this rung's repair. Home 2: the XXX pair below, and R-1281 in record.md.
3. **R-1140's new line took a cause that R-1170 holds (correction).** Above, item 8.
4. **A citation of "Function Expressions" for `self` (correction).** Above, item 9.
5. **record.md and REPORT.md said "no run shows" the defect of finding 1 (correction).** record.md's finding 1, its FACTS hand-over, its handover and REPORT.md's "Defects and their homes" now say what 9734b39b9 changed, and record.md has finding 8 and the row R-1281. The worker's own account of its decisions is unchanged: its "Ways not taken ... the same change at the override and shadowed bridges (no test shows a defect there; fork X3)" is where I differ, since a test now shows it.
6. **No gated test of `narrowingBridges` without the one library (correction).** The rung's test of R-1149 reaches the pass only through `RangeInternals`' sh
~~~~

## [S90] explorations/compile-ladder/plan-41/probes/r1435/REPORT.md, "For FACTS"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/r1435/REPORT.md#For FACTS'`

explorations/compile-ladder/plan-41/probes/r1435/REPORT.md:203-227, 3289 bytes, cut at 2500.

~~~~
## For FACTS

1. **A compiled trait's or object's class dispatches among the overloads of a method that it inherits only where the type declares the name itself or reaches every overload through its first supertrait.** Compiled path, f3a61e53ab. The class extends its first supertrait's class only (`CodeGen.java:5970`, `:7017`). `dumpOverloadedMethodChaining` writes a dispatch only for the type's own names (`:1850-1867`).
   - **So:** where a more specific overload comes through a later supertrait, a call that reaches the object at the wider declaration's descriptor runs the wider body; walk runs the narrower. Such calls are a dotted call through the wider trait, or a functional call from a component whose own dispatch lacks the narrower declaration.
   - **Limits:** a functional call within the component that declares both is dispatched by the caller's own dispatch method and is right. A same-parameter-type narrowing through a later supertrait is bridged (F-455); this fact is about different parameter types.
   - **The choice it guards:** a worker who reads F-455 ("a call through any supertrait finds the declaration that the type provides") would expect overloads to be dispatched too, and that the order of an `extends` clause plays no part. They are not, and it does, until `fix.patch` lands.
   - **Defects:** the draft new row (section 10), and R-1435 as its instance in the one library.
   - **Evidence:** `probes/ExpOrdMain.fss` and `probes/OverloadLaterPrint.fss`, run with their outputs in section 3; the javap of `CompactFullRange2D` and `Range2D$DefaultTraitMethods`, also section 3.
   - **Detail:** sections 3 and 4.
2. **Compiled against the one library, `=` between two rank-2 or two rank-3 ranges at `Range`'s type answers `Range`'s body, `false`, even for a range and itself, while rank-1 ranges compare correctly.** f3a61e53ab.
   - **Cause:** `CompactFullRange2D` and `CompactFullRange3D` list `CompactFullRange` first; the other 2-D and 3-D range objects lacked the dispatch too (section 7). `CompactFullScalarRange` lists `FullScalarRange` first (`RangeInternals.fss:1300`).
   - **So:** C4's quick check stops at `FlatArrays.fss:123` ('Can't assign indexed with bounds …'), and so does every `m[:] := n` between such arrays.
   - **Defect:** R-1435.
   - **Evidence:** `probes/ExpRangeEq.fss` (section 2), `one_library_tests/XXXOneLibraryRunMatrixBoundsEquality`.
   - **Detail:** sections 2 and 3.
3. **With `fix.patch` on f3a61e53ab, C4's quick check passes
~~~~

## [S91] explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md, "Step 7 on the rung's list"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md#Step 7 on the rung's list'`

explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md:106-115, 1110 bytes.

~~~~
## Step 7 on the rung's list

    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-compiled-one-library-walls/step10-list.tsv - tmp/rung-compiled-one-library-walls/suite tmp/rung-compiled-one-library-walls/suite-out
    LISTED	18	PASS 3	FAIL 15	LEAVES 0	GONE 0
    FAIL	one	tests/StrictEquivalenceRuleWalk.fss	run exit 1: java.lang.ClassCastException
    FAIL	one	tests/VectorMatrixCastsWalk.fss	run exit 1: java.lang.NoSuchMethodError
    FAIL	one	tests/simpleBig.fss	run exit 1: java.lang.ClassCastException
    EXIT=1

On the tree at 9262c7c41 (code of 3df9704c1). `verdicts.tsv`: `tests/StrToFloatWalk.fss`, `tests/RangeTupleShiftWalk.fss`, `tests/StridedRange3DShiftWalk.fss` PASS under `one`; added to `explorations/compile-ladder/gate/suite-compiled.tsv` under `one` (8c4271f52). Each of the seven fails under the prelude (compile errors of the prelude's gaps; `NumeralCoercionNumberAtCallWalk` its assert, R-1132). The rest under `one`: R-643, R-1140, R-1273 to R-1280, R-1173 (record.md, finding 7). The exit 1 is the listed failures of the rung's own list, no program of the gate's list.
~~~~

## [S92] explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md, "Suites, demos and the compiled suite"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md#Suites, demos and the compiled suite'`

explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md:141-163, 2268 bytes.

~~~~
## Suites, demos and the compiled suite

    $ ant testQuick          (first, on 783df467bc)
    BUILD FAILED; CompilerJUTest Tests run: 2086, Failures: 4: compiler_tests/XXX6bm, XXX6bn, XXX5s, XXX5q, 'Saw wrong failure. compile'
    $ ant testQuick          (on 1e0356d39f, after R-1372's narrowing)
    BUILD SUCCESSFUL
    Total time: 13 minutes 47 seconds
    $ ant testSystem         (on 1e0356d39f)
    BUILD FAILED
    system-3: Tests run: 249, Failures: 1 (ProjectFortress/tests/XXXNumeralFoldNoPrefixMinusWalk); system-0, -1, -2: 250, 260, 251, Failures: 0

The one failure is R-1375's fold passing R-956's example; the test is promoted (c6e33d30a4) and passes through `harness-one.sh` (`OK (1 test)`); no code changed after the suite. The one-library tests again on 1e0356d39f after a fresh fill: `OK (22 tests)`. The count again on 1e0356d39f, from a fresh scratch folder: its table equals the landed gate's (`diff` prints nothing), `#total 0`.

The demo driver on 1e0356d39f (`bash tmp/run-demos.sh tmp/demos`, its summary counted by hand, the driver's last line lost to text copied after the script): 52 run, 51 reached their end. `Generator2Demo` stops with `IntegerOverflow` at `RangeInternals.fss:1354` on its random data (`Generator2Demo.fss:62-64` draw from `random(10)`), which R-986 records; the old code's run of it gives other values on other data (`old-fortress.sh ... Generator2Demo.fss`, stopped at 120 s).

The interpreter's suite on the compiled path: candidates written in `tmp/` under both libraries and run with `explorations/coordinator/tools/suite-compiled/run.sh <list> - <work> <out>`:

    tests/TupleOrderMixedWalk.fss	one	listed	PASS
    tests/NumeralMeetingRuleWalk.fss	one	listed	PASS
    tests/ExportAlignedMembersWalk.fss	one	listed	FAIL	run exit 1: java.lang.IndexOutOfBoundsException
    tests/StrictEquivalenceRuleWalk.fss	one	listed	PASS

and each under the prelude FAIL at its compile. The three that pass are added to `explorations/compile-ladder/gate/suite-compiled.tsv` under `one`. `NumeralMeetingRuleWalk` passing compiled includes `pickb(u, -1)` at `ZZ64` (`tests/NumeralMeetingRuleWalk.fss:33`). `ExportAlignedMembersWalk`, which the checker accepts since R-1396's fix, dies at run time: R-1442, home 3, not traced.
~~~~

## [S93] explorations/compile-ladder/climb-batch-40/RECORD.md, "The merged-diff review's corrections"

`facts-extract.sh 'doc:explorations/compile-ladder/climb-batch-40/RECORD.md#The merged-diff review's corrections'`

explorations/compile-ladder/climb-batch-40/RECORD.md:299-310, 4521 bytes, cut at 2500.

~~~~
## The merged-diff review's corrections

The review's commit, "Fold the review's corrections", after the gate's step 7 (`explorations/coordinator/tools/suite-compiled/run.sh` on the merged tree, its lines 'LISTED 388 PASS 388 FAIL 0 LEAVES 0 GONE 0', 'CANDIDATES 14 JOINS 4', 'EXIT=0'):

- R-747: a note, `tests/naturalsTest.fss:36`, the same loop over a `Nothing` as `maybeTest.fss:36`, which rung Y's `REPORT.md` gives beside it (section 6, its table; section 14) and the row's new line left out.
- `PLAN.md`: rung M's vocabulary items, M.worker.6 and M.skeptic.8 (the APL vocabulary's comments) and M.skeptic.2 (a size check in the vocabularies' `DOT` and C4's `×` and `/`), are settled work, not questions of form; the gather had left them under "Left for the coordinator" for want of a line that holds a vocabulary's work. They are now one clause on phase 4's library line (`PLAN.md:89`), for the batch after climb batch 40b, and this record's table of items names it.
- Rows from step 7's failing candidates, each read against the specification:
  - R-1430: `tests/AnyListElementTypeWalk.fss`, which the checker accepts since rung Y's respelling, compiles under the one library and its run dies at `:11`, 'NoClassDefFoundError: E#160$RTTIc', in the arrow class of the `app` instance that `AnyList`'s `||` calls (`Library/List.fss:86-91`), named at the `where`-clause variables of `AnyList`'s `comprises` clause; walk runs the program. With it review-routed.1, its gated compiled `XXX` test, on the code-generator line (`PLAN.md:88`).
  - R-1431: `tests/CovariantCollectionArmsWalk.fss:88`, added by rung Y for R-96's case, reads `ms[1][3,2]` on a list comprehension that writes no static argument and has no declared type, which the checker types `List[\Any\]` by the rule for a type parameter that no argument fixes (`Specification/basic/inference.tex:103-108`; `opr BIG <|[\T\]|>`, `Library/List.fsi:114`), 'No such method Any._[_]'. A probe of the review, `FORTRESS_LIBRARY=one bin/fortress typecheck` on `ms = <| m23 | i <- 0#2 |>` and `println(ms[1][1,2])` for `m23 = matrix[\RR64,2,3\]().fill(1.0)`, with `import List.{...}`, prints the same refusal; written as `<|[\Array[\RR64,(ZZ32,ZZ32)\]\] m23, m43 |>`, or as a display of two values of one declared type, the subscript checks. With it review-routed.2, its respelling through a `typecase`, on the test-edits line (`PLAN.md:90`).
  - R-1432 (`CONTESTED`): `tests/OpenParameterListComprehensionWalk.fss:14`, `emptyOf()` for `emptyOf[\
~~~~

## [S94] explorations/compile-ladder/plan-31/probes/switch-rehearsal.md, "2. The walls, in the order met"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-31/probes/switch-rehearsal.md#2. The walls, in the order met'`

explorations/compile-ladder/plan-31/probes/switch-rehearsal.md:22-161, 20737 bytes, cut at 2500.

~~~~
## 2. The walls, in the order met

Each wall has: what fails, its kind and count, the ledger row that holds it or "no row", the hack, and what a real repair needs.

### W1. No jar of the library exists (the run)

`fortress run Hello`:

    Exception in thread "main" java.lang.NoClassDefFoundError: fortress/FortressLibrary$String
    Caused by: java.io.IOException: Resource not found : fortress/FortressLibrary$String.class

Nothing compiles the library's components for a program: each must be compiled by name, as the library order does for the prelude today. Not a defect; the switch-over's library order is fourteen compiles (section 4) in place of five. No row; the plan's names line does not state the new library order.

### W2. The wrappers of the helper classes (R-874)

`fortress compile LibraryBuiltin/FortressBuiltin.fss`:

    java.lang.RuntimeException: Can't generate header for method floatToString with jvm desc =Ljava/lang/String; stripped = FortressLibrary$String

R-874 holds it, as PLAN's N5 says. It is not one table but the question of which run-time class carries each of the one library's built-in types on the compiled path. The record does not hold that design; PLAN names only `FlatString`'s carrier as unmeasured. What the hack had to decide (all of it `SWITCH HACK`):

- `NamingCzar`'s table of types that a hand-written class carries, and `Naming`'s copy of it for the run: `FortressLibrary`'s `ZZ32`, `ZZ64`, `RR64`, `NN64`, `ZZ`, `JavaBufferedReader`, `JavaBufferedWriter` to `FZZ32`, `FZZ64`, `FRR64`, `FNN64`, `FZZ`, `FJavaBufferedReader`, `FJavaBufferedWriter`; `FortressBuiltin`'s `Boolean`, `RR32`, `NN32`, `Char` to `FBoolean`, `FRR32`, `FNN32`, `FCharacter`; `FlatString`'s `FlatString` to `FJavaString`.
- The wrapper generator's converters (`FortressMethodAdapter`): a helper's Java `String` is read as the trait `String`, which no class carries (a `CatString` is a `String` too), so the wrapper takes the trait's interface and casts to `FJavaString`; a new converter. A helper's Java `Object` at `Any` had no converter either ('stripped = AnyType$Any', met at `arrayOps.get`); a second new converter.
- The array stores (met as its own failure, 'Can't generate header for method make with jvm desc =Lcom/sun/fortress/compiler/runtimeValues/FortressArrayStore; stripped = FortressLibrary$JavaArrayStore'): `FortressArrayStore` and `FortressRR64ArrayStore` are plain Java classes outside the Fortress hierarchy, so `JavaArrayStore` and `JavaRR64ArrayStore` 
~~~~

## [S95] explorations/compile-ladder/rung-checker-expressions/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-expressions/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-expressions/REPORT.md:15-25, 8347 bytes, cut at 2500.

~~~~
## What changed and why

Each row in its own commit, its test with it, on the branch `wip/rung-checker-expressions` from dc5a8bd2c.

1. **R-1156, a `try` with a `finally` clause** (65aebf9ce). The `STry` case of `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala` (`:799-850`) joined the finally block's type into the `try`'s, as its team comment said ('the resulting type is the join of try, catches, and finally', `:786` at dc5a8bd2c; `:755` at the team's a874948ac). It now checks the finally block at `()`, `checkExpr(b, Types.VOID, errorString("A finally clause"))` (`:844`), and types the `try` as the join of its block's and its `catch` clauses' types, as `Specification/basic/expressions/try.tex:87` ("The type of this expression block must be ()") and `:103` (the `try`'s type "is the union of the type of the try block and the types of all the right-hand sides of the catch clauses") give. The four numeral joins of `impls/Functionals.scala`, `tupleJoin` (`:1508`), `numeralResult` (`:1538`), `joinNumerals` (`:1561`) and `joinInto` (`:1594`), matched a `try` only without a `finally` clause (`STry(..., None)`); they now take one with a `finally` clause by its block and `catch` clauses and keep the clause, so `y = try 4 catch e Exception => 5 finally println("fin") end` binds the `ZZ32` 4. The team's `compiler_tests/Compiled9.af.fss`, `z := try ... finally 4 end`, is now refused at its finally clause; its `XXX9af.test` keeps the three errors and respells the third. Test: `compiler_tests/TryFinallyValueCompiled`, promoted from `XXXTryFinallyValueCompiled`, a link and a run with the block's value and the numeral case.
2. **R-1151, a numerals' array literal at a declared number array type, in part** (2e5c9aa0f). The `SArrayElements` case (`Misc.scala:887-`) typed the literal at the join of its elements' types, for numerals the union of their numeral types. A new member, `numeralsAtDefault` (`:994-1015`), converts each element of an outermost literal without static arguments whose every element is a numeral, through nested rows, into the narrowest default that holds them all, `Functionals.numeralDefault`, by the numeral's own coercion where its type is not already a subtype, as `Functionals.numeralInto` does; the case's own code then types the literal from the converted elements. To reach `numeralDefault`, `Misc`'s self type names `Functionals` (`:59`). Test: `one_library_tests/OneLibraryNumeralArrayLiteral`, a typecheck, with `g: RR64[3] = 
~~~~

## [S96] explorations/reviews/numeral-places-audit-2026-12-08.md, "Departures by row"

`facts-extract.sh 'doc:explorations/reviews/numeral-places-audit-2026-12-08.md#Departures by row'`

explorations/reviews/numeral-places-audit-2026-12-08.md:376-393, 2910 bytes, cut at 2500.

~~~~
## Departures by row

- **R-49** (walk, an array literal not built where no declaration types it): unt.1 to unt.7, mat.5, mat.6, arr.11. Its claim covers them. The two-dimensional and the one-element literals are new instances.
- **R-1025** (walk, an array literal assigned): arr.15.
- **R-1151** (checker, a numerals' array literal at a declared element type): 19 cells. The claim names a typed binding at `RR64` and `QQ`. The cells add `NN32`, `ZZ64`, one element, two dimensions, a top-level binding, a field, a return type, an argument, an assignment, an `if` around the literal, a tuple around it, and a negated numeral at `RR64` and `QQ`. They are one gap: the literal is typed without its expected type.
- **R-1295** (checker, a literal beside a typed value): mix.1 to mix.4, mat.7, mat.9. The claim names `ZZ32`; `RR64` and `NN32` beside a value of their own type show the same refusal. **Its negated half does not hold after the fold.** `[-1 2 3]` at `ZZ32[3]` (neg.1) and `[-1 2; 3 4]` at `ZZ32[2,2]` (mat.10) compile. It is refused only by `typecheck`, which its `XXX` test uses (`one_library_tests/XXXNumeralArrayLiteralMixedElement.test`, key `typecheck`): R-1330.
- **R-1296** (walk, an untyped `if` or `try` of two numerals): if.3, try.2. Its words "where the numerals take the narrowest default that holds them all" cover if.4, two integer numerals of different defaults.
- **R-395** (walk, an overloaded function's tuple parameter): tup.5. It is the same gap with numerals in the tuple.
- **R-1249** (walk, a tuple parameter `(T, T)`): tup.6.
- **R-511** (walk, a varargs `T...` not promoted): va.3, va.5, va.6, and the list displays lst.3, lst.4, lst.10, red.4. A display is the library's varargs operator. The claim names a `ZZ32` and a `ZZ64` value. Numerals of two defaults are the same gap.
- **R-977** (walk, a radix-point numeral beside a `QQ`): gen.9.
- **R-510** (walk, no static argument fixed by a declared type): fld.8 (a generic object's constructor), gen.12.
- **R-1017** (both paths, `g(5)` beside `g(x: NN32)`): gen.14, both paths.
- **R-978** (checker, a generic call at the union of a value's type and a numeral's): gen.6 (`ZZ64`), gen.10 (`NN32`), va.6, lst.10. The claim names `NN32` and reads no run. **The compiled runs give the numeral's default:** `pickb(z, 1)` and `pickb(u, 1)` answer the `ZZ32` 1. Through a varargs array and a list display, the run raises `CastError`.
- **R-963** (checker, a numeral as a `typecase` selector): tc.6.
- **R-837** (checker,
~~~~

## [S97] explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md, "3. C4's step in this route"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md#3. C4's step in this route'`

explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md:46-66, 3025 bytes, cut at 2500.

~~~~
## 3. C4's step in this route
**The copy (`c4s/`).** It has `FlatArraysS` (decision D's sized signatures with no `reflect`), `FlatDataS` (adds `loadParamsN[\nat s\]` and corpus keys at a static size), `MicroGptStatic` and its api, and `MicroGptStaticQuick`. Every size comes from `Gpt`'s parameters, from a method's own size inferred from an argument (`step[\nat nb, nat np\]`), or from a witness made at those sizes, such as `N[\nb nHead\]`.

**Walk.** `c4s/walk.sh <tree> MicroGptStaticQuick` runs C4 and the copy in one walk run on the same inputs (committed weights, documents 0 and 1, one Adam step) and compares them:

    copy: batch 1 step 1 loss 3.365966947584851 vs C4's 3.365966947584851: diff 0.0 PASS
    copy: step 0 batch 1: max |gradient - C4's| over 4192: diff 0.0 PASS
    copy: step 0 batch 1: max |P after Adam - C4's| over 4192: diff 0.0 PASS
    copy: batch 1 step 2 loss 3.4242727838717717 vs C4's 3.4242727838717717: diff 0.0 PASS
    VERDICT: 17 PASS, 0 FAIL of 17 -- ALL PASS

The 17 also cover the loader, the corpus, the 464 zero gradient entries, `m` and `v` after Adam, and the step-2 gradient, all 0.0 against C4. Against the goldens they show the same differences as C4's own quick check: 1.11e-16, 2.78e-16 and 4.44e-16.

**Compiled checker,** by F-58's command `plan-31/probes/model-closure/run.sh check`, sites counted by `sites.py` (vocabulary, loaders, model):
- C4: 31, 3, 8 (quick 0): F-58's 42, unchanged on this code.
- The copy, as first written: 4, 3, 0.
- The copy, after four repairs: 0, 0, 0 (both forms and both quick checks 0).

C4's 42 by cause: 23 are the index bound (P-156); 15 are arrays without sizes; the other 4 are `Diag`'s body, `gather`'s bound, `flat`'s `sizes` and the corpus's two-index write. The copy's first 7 were not about the route: `gather`'s bound against `Matrix`'s (3 sites), `flat`'s `sizes` on an unsized array, `parseRow` twice on unsized arrays, and the `tokm[d, 1+j] :=` write. The four repairs: `gather`'s bound written as `Matrix`'s, `flat` reads `a.bounds.upper`, `parseRow` takes an unsized array, and the corpus is written with `put`. Both walk checks ran again after the repairs: 17 of 17. In a planted copy, the checker reports `Matrix[\RR64,blockSize,nEmbd\]` for `gWPE`, `Vector[\RR64,np\]` for `p'` and `Vector[\RR64,2 vocabSize nEmbd+…\]` for `g`. Decision D's tuple-binding defect is gone (R-474 is FIXED).

**Compiled path.** `FlatArraysS`, `MicroGptStatic` and `MicroGptViews` compile to jars. `FlatDataS` i
~~~~

## [S98] explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md, "R-1353, a generic arm at a pair"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md#R-1353, a generic arm at a pair'`

explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md:65-67, 774 bytes.

~~~~
### R-1353, a generic arm at a pair

The generic arm cast the member's closure to the arrow of `f.getParameters().size()` parameters, one, and passed the pair as one value, where the closure's `apply` takes the pair's elements (F-378). Now, where the dispatch method takes the pair as one value (`tuple_arms[i]`), the arm casts to the arrow of the tuple's arity and passes the elements, read as `Any` through the pair's `AnyTuple⟦2⟧` interface (`o1`, `o2`; the closure's `apply` takes `Object`s), and where the dispatch method takes the elements (`element_arms[i]`), it casts to the arrow of their number and passes them as loaded. The plain arm's `pushTupleElements` reads the typed getters of the tuple's interface, which a generic arm cannot name at its unfilled `T`.
~~~~

## [S99] explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md, "R-996: a bridge's candidates in their declarations' places"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md#R-996: a bridge's candidates in their declarations' places'`

explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md:112-135, 3362 bytes, cut at 2500.

~~~~
### R-996: a bridge's candidates in their declarations' places (`d06e4710e5`)

`narrowingBridges` (`CodeGen.java:1590`) takes the candidates of each name in the order `byPlace` gives (`:1288`): file, then line, then column of the declaration, then the providing type's name, as the checker takes a tie's candidates (`CoercionOracle.scala:353-359`; F-408). Of two candidates neither below the other it keeps the first so met. The passes beside it that choose among the same candidates take the same order: `laterSupertraitBridges` (`:1375`, the first lowest declaration), `tupleElementsMethods` (`:1462`, the first method written at a descriptor) and `overrideBridges` (`:1318-1330`, the instance of each declaration and the first override of a declaration). `dumpOverloadedMethodChaining` chooses among the type's own declarations, which cannot tie at one parameter type, and keeps its order. `useful/MultiMap.java` is unchanged.

The test's program is a tie of its own: twelve objects `BothN() extends { Wide[\(ZZ32, ZZ32)\], Pairs }`, where `Wide[\I\]` declares `m(x: I): Wide[\I\]` with a body and `Pairs` declares `m(a: ZZ32, b: ZZ32): Pairs` with a body, both below `Top[\I\]`'s `m(x: I): Top[\I\]`; `viaTop(t: Top[\(ZZ32, ZZ32)\]) = t.m(1, 2).name()`. Each object's class is a separate draw on the base. A probe that prints the twelve, compiled on the base build under each identity-hash mode:

    default: pairs  wide  wide  pairs  pairs  pairs  wide  wide  pairs  wide  wide  wide  PASS
    hash0:   pairs  wide  pairs  pairs  wide  pairs  pairs  pairs  pairs  pairs  wide  pairs  PASS

and on this code (`d06e4710e5`'s build):

    hash0:   wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  PASS
    default: wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  PASS

The program breaks the Meet Rule for dotted methods, as `LeftRange2D` did, and the checker accepts it (R-1382): by the reading of section 2 of this report's R-1280, no program that the rules accept has a tie at a bridge, so the test can only be such a program. When R-1382 is fixed, its program becomes a refusal, and the test a test of that refusal.

Two cold compiles of `LibraryBuiltin/CompilerBuiltin.fss` by `d06e4710e5`'s build, into private copies of the caches without its entries, one under `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`: 17 of 241 classes differ; after the constant pool's indices are blanked and each class's methods sorted, 1 differs in the order of
~~~~

## [S100] explorations/perf-probes/microgpt-compiled/REPORT.md, "5. The lookup defect"

`facts-extract.sh 'doc:explorations/perf-probes/microgpt-compiled/REPORT.md#5. The lookup defect'`

explorations/perf-probes/microgpt-compiled/REPORT.md:220-232, 2510 bytes, cut at 2500.

~~~~
## 5. The lookup defect

Here is what the counting shadow (`shadow-count-lookups.patch`, `run.sh <tree> steps c4h 1 40 count-c4h cn`) printed at exit for 40 steps of C4h:

    DIAG loadClosureClass(RTTI[]) calls 603852 misses 9628 distinct miss keys 24 distinct trees 9623
    DIAG 8960 fortress/FortressLibrary?$__subarray???$?Arrow?Tuple?fortres | 3:FortressLibrary$RR64/... 67:0/...RTTIsize 48:16/...RTTIsize 67:0/... 48:16/...
    DIAG 640 fortress/FortressLibrary?$__subarray???$?Arrow?Tuple?fortres | 3:FortressLibrary$RR64/... 67:0/...RTTIsize 50:27/...RTTIsize ...

- **What misses, and why.** The calls miss 9,628 times in 40 steps, about 240 a step. Nearly every miss is in a table of its own (9,623 tables), for only 24 distinct keys. The keys are stable: the descriptors' serial numbers repeat, because `RTTIsize.of` interns them. The table is made afresh at each call. `CodeGen.openedSizeCall` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:9728`) emits `NEW` `BAlongTree`, `DUP` and `<init>` at the call itself (`:9795-9797`). The other two sites that make such a table store it in a static field, in the class initializer (`:2966-2979`, `:3806-3816`).
- **What a miss costs.** `RTHelpers.loadClosureClass` (`runtimeSystem/RTHelpers.java:160-182`) builds the class name with `Naming.mangleFortressIdentifier`, which runs regular expressions. It then calls the class loader. `InstantiatingClassloader.loadClassHoldingLock` checks `history.contains(name)` (`InstantiatingClassloader.java:261`), a linear search of a `Vector<String>` of every class that it has loaded (`:110`).
- **Where the calls come from.** Each call is `Array1`'s `opr[r: Range[\ZZ32\]]` (`Library/FortressLibrary.fss:2712-2717`, `__subarray(self,N[\0\],s,l,m)` at the `reflect`ed sizes). The row views' `[:] :=` reach it through `Array`'s `opr[r:Range[\I\]]:=` (`:2468-2479`, `s0 = self[r]` at `:2470`). In C4 those are the row lift's lines, `FlatArrays.fss:136`, `:141`, `:146` and `:151`. That gives 16 and 27 elements a row, 224 and 16 calls a step.
- **C5h.** It misses 157 times in 40 steps, about 3 a step, at the 4192-element vectors of Adam's `θ[:] :=`, `m[:] :=` and `v[:] :=` (`src/MicroGpt.fss:70-71`).
- **No ledger row holds it.** `facts-extract.sh 'ledger-find:loadClosureClass'` and `'ledger-find:BAlongTree'` print `NOT FOUND`. `'ledger-find:opened size'` lists R-307, R-683, R-752, R-756, R-1369 and R-1370, none about this. The code is from `c27be39363` ("… a size made at r
~~~~

## [S101] explorations/perf-probes/microgpt-compiled/REPORT.md, "For FACTS"

`facts-extract.sh 'doc:explorations/perf-probes/microgpt-compiled/REPORT.md#For FACTS'`

explorations/perf-probes/microgpt-compiled/REPORT.md:465-503, 6288 bytes, cut at 2500.

~~~~
## For FACTS

1. **Time per step.**
   - Fact: compiled against the one library on `8f138278c7`, a microGPT training step at batch 1 (forward, backward and Adam) takes about 27.7 ms in C4 and 20.7 ms in C5 at `FORTRESS_THREADS=1`, and 34.5 ms and 24.4 ms at 4. The pure-Java microGPT takes about 0.135 ms in the same session. So the compiled step is about 150 to 200 times Java's, and threads make it slower.
   - Limits: each program carries one vocabulary hack past its wall (R-1435 for C4, R-1436 for C5; section 2). One session, at a load of 0.3 to 5 during the timings (higher during the four-thread runs). Medians over steps 100 to 300, three rounds.
   - A later worker would otherwise take the quick check's step times, which are mostly the JIT's warm-up (2.2 s for step 1), for the steady cost.
   - Evidence: measured; `run.sh <tree> session 3 300` and `run.sh <tree> java 5 10`, on the machine of section 6. Detail: this report, sections 1 and 3.
2. **Where the step's time goes.**
   - Fact: in the compiled step of both programs, the library's matrix product (`Matrix.mul`, recursing to single elements through its local functions `mm` and `mma`) holds 60 to 65 % of the execution samples, inclusive.
   - By the leaf frame at one thread: the product's recursion code 30 to 33 %; the array store 13 to 16 %; box construction 10 to 15 %; fork/join task code 12 %; the library's array objects 6 to 7 %; other library closures and range loops 5 to 8 %; run-time type tests 2.4 %; the STM checks 1.5 to 1.9 % (2.7 % by difference); the program's own code 1 to 1.6 %.
   - Of the allocated bytes, about 40 to 50 MB a step: number boxes 53 to 61 %, task objects 25 to 27 %, tuples 6 to 10 %. GC pauses are about 1 % of the run.
   - Limits: JFR leaf-frame sampling, so code without a frame of its own (type tests, allocation fast paths, interface dispatch) counts for its holder. One recording each. The hacked forms. Four threads measured only roughly.
   - A later worker would otherwise attack boxing alone (F-11), or the STM checks (F-358's open shares), first. The product's shape (F-356's missing grain) and, in C4, the lookup defect are larger.
   - Evidence: `run.sh <tree> jfr <prog> <n> 600 10s` and `jfr-breakdown.py`, summaries `jfr-c4h-t1.txt`, `jfr-c5h-t1.txt` and the two `-t4` files beside this report. Detail: section 4.
3. **The STM checks at microGPT's step.**
   - Fact: compiled, the STM checks that remain in microGPT's step cost about 2.7 % of it at one thread, in both 
~~~~

## [S102] explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md:27-39, 6902 bytes, cut at 2500.

~~~~
## What changed and why

**R-1171, the read at the pair's elements.** The read `m[i,j]` names `_{_}(FZZ32, FZZ32)` on the receiver's class, the compiled convention for a parameter of a declared tuple type (F-378). `Array2` fixes `ReadableArray`'s index at `(ZZ32,ZZ32)` by its `extends` clause, so `ReadableArray`'s `opr[i:I]` is the boxed `_{_}(Tuple⟦FZZ32,FZZ32⟧)` there, and the class loader writes the method at the elements only in a class that it instantiates at a tuple, never in an interface (`Instantiater.visitMethod`, `runtimeSystem/Instantiater.java:119-165`). The base's interface `Array2⟦T,b0,s0,b1,s1⟧` holds no `_{_}(FZZ32, FZZ32)` (javap of the base's `fortress.FortressLibrary.jar`), and its dispatch method `_{_}(Any)` calls one in its pair arm. `tupleElementsMethods` (`CodeGen.java:1421`) gives, for each dotted method without static parameters of its own, of one parameter whose declared type is no tuple type and whose instance in the trait or object is a tuple, where no declaration of the name that the type has takes the tuple's elements (so `Array2`'s own `offset(t1:(ZZ32,ZZ32))` keeps its own method), a method at the elements that makes the tuple (`makeTupleOfSpecifiedType`) and calls the boxed method on `self`: abstract in the trait's interface (`forTraitDecl`, `:6644`), with a body in each class that does not reach the declaration through its first supertrait (`dumpMethodChaining`, `:1130`), so `Matrix`'s class, which extends `AnyMatrix`'s, writes it, and `__DefaultMatrix` and a program's `PView` inherit it. Every method is a bridge of `CodeGenClassWriter` (a class's own method of the name and descriptor wins).

**R-1363, the plain narrowing bridge.** `ReadableArray1` extends `{ Indexed1, Rank1, ReadableArray }`, so `Array1`'s class extends `Indexed1`'s and reaches neither `ReadableArray`'s class, which holds `Indexed _{_}(TrivialOpenRange)`, nor `Array`'s, which holds `ReadableArray _{_}(TrivialOpenRange)`; `Array`'s `opr[r:Range[\I\]]:=` reads `a[#]` through `Indexed` (`Library/FortressLibrary.fss:2466-2470`). `laterSupertraitBridges` (`CodeGen.java:1335`) now writes a third kind beside the generic narrowing finder and the tuple-joining bridge: where the lowest declaration below `d` at `d`'s parameter types is not reached through the first supertrait and narrows `d`'s return type, a trait type of another name strictly below `d`'s (`narrowsReturnType`, `:1394`), the forwarder from `d`'s descriptor to it. With it, the test's run passe
~~~~

## [S103] explorations/compile-ladder/rung-walk-overloading-getters/SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-overloading-getters/SKEPTIC.md#Findings and fixes'`

explorations/compile-ladder/rung-walk-overloading-getters/SKEPTIC.md:17-25, 5443 bytes, cut at 2500.

~~~~
## Findings and fixes

1. **A valid program refused: fixed, c93ef18fec.** The differential's line `DIFF old_rc=0 new_rc=1 ExclusionSelfTypeScalarRight`: the base loads `compiler_tests/ExclusionSelfTypeScalarRight.fss` and the rung's head refuses it, 'with generic type, at least one pair of parameters must have excluding types' (`opr PLUS(x: Arry[\Rr\], y: Rr)` beside the self-typed `AddG[\T\]`'s `opr PLUS(self, other: T)`); the checker accepts it (`typecheck rc=0` on the skeptic's copy `SkPlainArrayScalarBesideGroup.fss`). R-1429's `boundAtLeaf` rightly took away the exclusion `Rr` vs `T`, by which the base had loaded the pair, and `validOnDeclaredDomains` did not read a plain declaration beside a generic trait's functional method. The fix reads such a pair as an own generic beside a plain declaration, and `domainsExcludeTogether` reads the self type of a self-typed trait's method on either side (P-146). Settled by P-45 ("Walk and the checker must accept the same pairs") and `advanced/overloading.tex`, "Incompatibility Rule". Test `tests/ExclusionSelfTypeScalarRightWalk.fss`, red on the worker's head (call of 02:45:19, `Tests run: 3,  Failures: 3`, its line 'with generic type, at least one pair of parameters must have excluding types'), green after (`OK (7 tests)`, 02:48:25).
2. **An F-bound read at the object alone: fixed, 90925342f0.** `SkFBoundSubtypeLeaf.fss`, `g[\T extends Cmp[\T\]\](x: T, y: String)` beside `g(x: Dog, y: Any)` for `object Dog extends Animal`, `trait Animal extends Cmp[\Animal\]`: the base and the rung's head both load it and print `cmp`; the checker refuses it, 'Invalid overloading of g in component SkFBoundSubtypeLeaf'. `boundAtLeaf`'s comment said the object can be the parameter "only there", at itself; a `Dog` is a `T` at `T = Animal`. The fix reads the bound at each supertype of the object. Settled by `advanced/overloading.tex`, "Meet Rule", and P-45. Test `tests/FBoundedSupertypeLeafOverlapRefusedWalk.fss` with its `.test`, red on the worker's head ('Missing expected refusal at load', after printing `cmp`), green after ('OK Saw expected refusal at load', 02:50:34).
3. **R-1423's case beside an overload: recorded, 1bbaa9a13d.** `SkOwnArgBesideTopLevel.fss`: with a top-level `glue[\nat e\](x: ZZ32, y: ZZ32)` beside the object's own generic functional method, `glue[\4\](a, b)` still stops on the rung's head, 'Failed to find any matching overload, args = (Bx[\2,3\],Bx[\3,4\])', its instance's domain `(Bx[\p,r\], Bx[\r,4\])` symbolic
~~~~

## [S104] explorations/compile-ladder/plan-41/probes/r1436/REPORT.md, "For FACTS"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/r1436/REPORT.md#For FACTS'`

explorations/compile-ladder/plan-41/probes/r1436/REPORT.md:188-209, 3400 bytes, cut at 2500.

~~~~
### For FACTS

1. **The compiled checker keeps a call of a generic functional method of a generic trait or object in its dispatch set only where `STypesUtil.isDynamicallyApplicable` instantiates the method's own and its type's static parameters without capture. At f3a61e53ab it substitutes them one after the other, so an own static argument that names one of the type's static parameters is replaced. The call then keeps no overloading, and compiled it dies 'Unable to read serialized data for' a template named in the calling component at the own arguments only.**
   - Path: the compiled path, both libraries.
   - Limits: only calls of functional methods whose type and method both have static parameters, and whose own argument, written or inferred, is or holds a name of the type's parameters. In practice that is a call inside a generic function or method whose own static parameter has that name. Other calls of such methods run (F-474). A dotted method is not affected: R-627 repaired its form. The case where a lifted argument names an own parameter is the sibling (fact 3).
   - The choice that a later worker gets wrong: reading the message as a defect of the code generator or of a call across components, as R-1436's claim does, or passing it by a program hack (the speed probe moved `Blocks`' product to top level). The cause is the checker's substitution.
   - Defect: R-1436. The probe's patch repairs it; nothing has landed.
   - Evidence: `BxSameCap.fss` beside this note, compiled against the prelude and the one library at f3a61e53ab. Once the patch lands, `compiler_tests/GenericObjectFunctionalMethodCompiled` (its `glueAt` and `productAt` case) fails if the fact stops holding. Walk prints 3 and 13.
   - Detail: section 2.
2. **With the probe's patch on f3a61e53ab, C5's quick check, `explorations/run-c5/fable/check/MicroGptQuick.fss`, runs 7 of 7 compiled against the one library with no program hack, at `FORTRESS_THREADS=1` and 4.**
   - Limits: the quick check only, two steps. `MicroGptAgainstC4.fss` and the five-step training were not run, and no timing was taken. C5 laid out as `walk.sh` lays it out, compiled with `c5-compiled.sh`.
   - The choice that a later worker gets wrong: applying `c5-r1436-hack.patch` for a compiled C5 once the fix has landed. It is then not needed, and it changes the vocabulary that the timings measure.
   - Defects: none left on this path. R-1436 is repaired by the patch, unlanded.
   - Evidence: the run of section 4, on the probe
~~~~

## [S105] explorations/compile-ladder/plan-41/probes/r1436/REPORT.md, "5. The sibling: a receiver's argument named as the method's own parameter"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/r1436/REPORT.md#5. The sibling: a receiver's argument named as the method's own parameter'`

explorations/compile-ladder/plan-41/probes/r1436/REPORT.md:133-144, 1484 bytes.

~~~~
## 5. The sibling: a receiver's argument named as the method's own parameter

`XXXGenericFunctionalMethodReceiverArgOwnName.fss` (in the patch, and beside this note) calls the same methods in `glueAt[\nat e, nat m\](a: Bx[\e,m\], b: Bx[\m,4\])`: the receiver's `p := e`, where `e` is the methods' own parameter. On the fix, and on the base's code (`BxSameCap2.fss`, both libraries), the checker refuses both calls:

    XXXGenericFunctionalMethodReceiverArgOwnName.fss:11:65-73:
        Could not check call to function glue
        - [\nat e\](Bx[\p,r\], Bx[\r,e\])->Bx[\p,e\] is not applicable to an argument of type (Bx[\e,m\], Bx[\m,4\]).
     Saw expected failure

Walk runs it: `bin/fortress compiler_tests/XXXGenericFunctionalMethodReceiverArgOwnName.fss` prints 'PASS', rc=0. Changed for one run, with the callers' `e` renamed `k`, the program compiles and the test is red: 'Saw wrong failure. compile', 'FAILURES!!!', 'Tests run: 1, Failures: 1'. It was then restored, which `git diff --no-index` confirmed.

The place, read in the code and not traced: `inferLiftedStaticParams` (`STypesUtil.scala:1103` at f3a61e53ab) solves the lifted parameters. `inferStaticParamsHelper`'s step 7 (`:1059-1130`) puts the solution, `p := e`, into an arrow that still binds the method's own `e`, which captures it. The repair is a renaming of the own parameters apart, as `instantiateMethodApart` does for R-627's dotted form (`STypesUtil.scala:2076`). It is not in this patch (decision 3).
~~~~

## [S106] explorations/compile-ladder/rung-compiled-generic-functional/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-generic-functional/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-generic-functional/REPORT.md:13-28, 4960 bytes, cut at 2500.

~~~~
## 1. What changed and why

Three rows of the code generator, each in `compiler/codegen/CodeGen.java`, each its own commit, test first.

**R-448, an overloaded function as a value** (`0204aa5198`). `forFnRef` chose an overloaded name's signature by `paramCount`, which only an application sets; a value has -1, so `OverloadSet.getRange` skipped every arrow and `join` read an empty list (base stack: `OverloadSet.join(OverloadSet.java:692)` < `getRange(:824)` < `getSignature(:724)` < `CodeGen.resolveMethodAndSignature(:2334)` < `forFnRef(:5097)` < `evalArg`). Inside a call of one argument the count was 1, the compile passed, and the closure's class was named at the intersection type: 'Unable to read serialized data for AbstractIntersection??'. Now (fork F1):
- where an arrow type receives the reference, `forFnRef` takes the most specific declaration without static parameters whose domain holds the receiving domain (`declarationReceivedAt`, `CodeGen.java:5109`), finds that member in the overload declaration that the rewriter wrote with each member's api (`declarationAt`, `:5149`), and names its closure by the member's own class and name, as a direct call names it; where the api's cover drops the member, the uncovered declaration above it, at its own arrow type (`DeclaredValue`, `:5130`). The plain method at a member's signature is the member, or the dispatch among it and the declarations below it, so a value received at `Any -> ZZ32` still runs `hh(x: ZZ32)` on a `ZZ32`;
- the receiving type is recorded as each argument is compiled (`receiveAt`, `:5076`, called in `forExprsSerial`, `evalArg`, the tuple argument loop and both halves of `genParallelExprs`, a forked argument carrying it into its task through the copy constructor, `:453`; the task's result, typed at the argument's intersection type, which no class names, died 'Unable to read serialized data for Intersection??' until the skeptic's fix `ed0427786b` typed it at the parameter's arrow);
- where none receives it (`f = hh`, or a parameter of type `Any`), the value is the overloaded function at the number of arguments that all its declarations take, its arrow the joined one (`OverloadSet.getArrow`, `OverloadSet.java:737`), and a call through a variable that holds it casts it to the arrow that the call chose (`CodeGen.java:9998`); declarations of several numbers, a generic one or a varargs one, are refused, 'Can't compile an overloaded function as a value that no arrow type receives yet' (`overloadedValueAr
~~~~

## [S107] explorations/compile-ladder/plan-41/probes/r1436/REPORT.md, "2. The cause"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/r1436/REPORT.md#2. The cause'`

explorations/compile-ladder/plan-41/probes/r1436/REPORT.md:12-51, 5441 bytes, cut at 2500.

~~~~
## 2. The cause

### C5 on the base's code

Laid out as `explorations/run-c5/fable/walk.sh` lays it out (C5's `lib/`, `src/`, `check/`, C4's files and `AdamC4`, with `../../apl` and `../../run-c`), in the probe tree's `tmp/c5c/w/src`, after the one library's fourteen jars were compiled there (`OneLibraryComponents.test`, 'OK (14 tests)'). `c5-compiled.sh` beside this note does the rest with `FORTRESS_LIBRARY=one`: it compiles `ArrayAlgebra`, `MicroGptData` and `MicroGpt`, links `MicroGptQuick.fss` and runs `MicroGptQuick`. All exited 0 to the run, which printed:

    loader: max |θ - P0| over 4192: diff 0.0 PASS
    corpus: rows of documents 0..15 that differ from the golden: diff 0.0 PASS
    java.lang.Error: java.lang.Error: Unable to read serialized data for MicroGpt?$juxtaposition???$\=?Arrow?Tuple?ArrayAlgebra\%Blocks?B?H? ,n,n?,ArrayAlgebra\%Blocks?B?H? ,n,c??,ArrayAlgebra\%Blocks?B?H? ,n,c??, recommend you delete the Fortress bytecode cache and relink
    	at MicroGpt?$\=Gpt?step?MicroGpt\%Gpt?16,16,4,4,27?,1,4192,16,16,4,4,27??$\=?Arrow?…the_function(Unknown Source)
    rc=1

`cpool.py` beside this note lists the constant strings of a jar's classes that hold given words, since the names are not ASCII. On `MicroGpt.jar`, the template of `Gpt.step` names the two Blocks products of the step thus (`python3 cpool.py MicroGpt.jar juxtaposition Blocks`):

    ArrayAlgebra⚙$juxtaposition⟦B⎆H⎆ ,n,c,n⟧✉$\=✚Arrow⟦Tuple⟦ArrayAlgebra\%Blocks⟦p,r,c⟧,ArrayAlgebra\%Blocks⟦p,c,e⟧⟧,ArrayAlgebra\%Blocks⟦p,r,e⟧⟧
    MicroGpt⚙$juxtaposition⟦c⟧✉$\=✚Arrow⟦Tuple⟦ArrayAlgebra\%Blocks⟦B⎆H⎆ ,n,n⟧,ArrayAlgebra\%Blocks⟦B⎆H⎆ ,n,c⟧⟧,ArrayAlgebra\%Blocks⟦B⎆H⎆ ,n,c⟧⟧

The first is `q k^T` (`MicroGpt.fss:44`), at `e := n`, named as F-474 says: in `ArrayAlgebra`, at the receiver's `B H, n, c` and then `n`, with the method's schema. The second is `a v` (`:44`), at `e := c`. It is named in `MicroGpt`, at `c` alone, with the call's instance arrow. `n` names none of `Blocks`' parameters `p`, `r`, `c`, and `c` does: that is the whole difference between the two calls. `dS k`, `dS^T q` and `a^T dh` are at `e := c` too.

### The reduction

Under `FORTRESS_LIBRARY=one` on the base's code, calls of `Bx[\nat p, nat r\]`'s `glue[\nat e\](self, b: Bx[\r,e\])` and `juxtaposition[\nat e\]` from another component (`BxAlg.fsi`, `BxAlg.fss` beside this note) all ran as walk does where the own argument named none of `Bx`'s 
~~~~

## [S108] explorations/compile-ladder/rung-runtime-tuple-names/REPORT.md, "1. What changed and why, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-runtime-tuple-names/REPORT.md#1. What changed and why, row by row'`

explorations/compile-ladder/rung-runtime-tuple-names/REPORT.md:13-84, 11265 bytes, cut at 2500.

~~~~
## 1. What changed and why, row by row

Commits on `wip/rung-runtime-tuple-names`, in order: `c408437021` (R-1279, R-1371), `5fd592a938` (R-1388), `6acc561fad` (R-1368), `79dc0a5472` (the arrow name). The last code state is `79dc0a5472`.

### R-1279: a tuple named from its run-time type (closes), and R-1371 run once after (closes)

`TupleRTTI.className()` (`compiler/runtimeValues/TupleRTTI.java:43-53`) gave `ConcreteTuple⟦…⟧`, the stem of the class of a tuple value. That name is read in one place only: where the run time forms a static argument's name from a run-time descriptor, in `RTHelpers.getRTTIclass` (`runtimeSystem/RTHelpers.java:35`, `:41`), which names a generic RTTI's class from its factory's arguments, and in `RTHelpers.loadClosureClass` (`:174-175`), which names a dispatcher's or an opened call's instance; and in `TupleRTTI` and `ArrowRTTI` for their elements (`grep -rn 'className()' ProjectFortress/src/com/sun/fortress/compiler ProjectFortress/src/com/sun/fortress/runtimeSystem ProjectFortress/src-one`). The code generator names the same type `Tuple⟦…⟧` (`NamingCzar.makeTupleDescriptor`, `compiler/NamingCzar.java:1276-1285`), so an instance made from run-time types and one the code names were two classes, and a cast between them failed: `|ms|` of a varargs array of matrices (`ReadableArray1⟦Array⟦FRR64,ConcreteTuple⟦…⟧⟧,0,2⟧`), `seq(ms)` (`MappedGenerator⟦…ConcreteTuple…⟧`), `|_|` of a list of pairs, and `array[\(ZZ32,String)\](m)` at a size computed at run time (R-1371, `PrimitiveArray⟦ConcreteTuple⟦…⟧,3⟧` cast to `Array⟦Tuple⟦…⟧,…⟧`). The method now writes `Tuple`. No class's stem comes from this name: each reader puts it inside the brackets of a name whose stem comes from elsewhere, the RTTI's own class from `Naming.rttiClassToBaseClass` (`runtimeSystem/Naming.java:1132-1141`, `ConcreteTuple` for a tuple's), a closure's from the code generator; so `ConcreteTuple` stays the stem of the class that the loader makes for a tuple value (`InstantiatingClassloader.java:342-343`), as fork R1 asks. A nested tuple's descriptor's own class is now `ConcreteTuple⟦Tuple⟦A,B⟧,C⟧`, the class the code generator gives the value (`CodeGen.makeTupleOfSpecifiedType`, `CodeGen.java:4690-4699`, "Concrete" before the type's name), where it was `ConcreteTuple⟦ConcreteTuple⟦A,B⟧,C⟧`, a class no value has.

R-1371's pair, run once after the fix, passed ('Did not see expected failure'), so it was p
~~~~

## [S109] explorations/compile-ladder/rung-model-sized-types/REPORT.md, "R-1427's wait"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-model-sized-types/REPORT.md#R-1427's wait'`

explorations/compile-ladder/rung-model-sized-types/REPORT.md:144-146, 1460 bytes.

~~~~
## R-1427's wait

By grep of every `opr` declaration of the vocabularies and the glue after the diffs (`explorations/run-c4/src/FlatArrays.fsi`, `.fss`, `explorations/apl/mg/FlatArrays2.fsi`, `.fss`, `AplMg.fsi`, `.fss`): none takes a parameter of an array type without sizes. The operators between two arrays are at `Vector`, `Matrix` and `Array3` (`FlatArrays.fsi:15-21`, `:43-44`; `FlatArrays2.fsi:19-25`, `:49-50`), which exclude `AnyMultiplicativeRing` (F-478); the glue's are between two witnesses `N[\a\]`, `N[\b\]` (`AplMg.fsi:16`) and a number plus a `Vector` (`:47`). So neither C4's vocabulary nor `FlatArrays2` declares an operator between two arrays without sizes beside the library's, and a repair of R-1427 or of R-918 no longer meets C4's `×`. The diffs removed these declarations between two arrays without sizes, at `0f595ad34f`: C4's `opr ×[\I extends Index\](a: Array[\RR64,I\], b: Array[\RR64,I\])` (`explorations/run-c4/src/FlatArrays.fss:25`, R-1427's own case beside `TIMES`), `opr /` at the same types (`:26`) and `opr DOT[\T ...\](a: Array[\T,ZZ32\], b: Array[\T,ZZ32\])` (`:210`); and `FlatArrays2`'s `opr DOT` at the same types (`explorations/apl/mg/FlatArrays2.fss:214`). With them went rung M's number-by-array juxtapositions (six in each vocabulary), the glue's `opr +[\I extends Index\](s: ZZ32, a: Array[\ZZ32,I\])` and its unsized `iota` and `outerLt`. No row is fixed here; R-1427 and R-918 get their new lines (record.md).
~~~~

## [S110] Specification/advanced/overloading.tex, "Meet Rule"

`facts-extract.sh 'doc:Specification/advanced/overloading.tex#Meet Rule'`

Specification/advanced/overloading.tex:259-529, 11885 bytes, cut at 2500.

~~~~
\section{Meet Rule}
\seclabel{more-specific-rule}

If neither the Subtype Rule nor the Incompatibility Rule holds 
for a pair of overloaded declarations 
then the declarations introduce the possibility of ambiguity.  
To avoid this ambiguity, 
we require a \emph{disambiguating declaration}:
for any possible arguments to which both declarations are applicable, 
there must be another more specific declaration that is also applicable.  
Thus, 
if the functional is called with such arguments, 
neither of the pair of declarations is executed 
because the disambiguating declaration is also applicable, 
and it is more specific than both.

\note{What is "an intersection of two declarations"?
-- Sukyoung

For function declarations we require that the disambiguating
declaration be the intersection of the pair of overloaded
declarations.}

\paragraph{The Meet Rule for Functions:}
Suppose that $\f(\Ps)$ and $\f(\Qs)$ are two function
declarations in a single scope
such that neither $\Ps$ nor $\Qs$ is a subtype of the other and $\Ps$ and
$\Qs$ are not incompatible with one another.
Let $\mathpzc{S}$ be the set of types that $\Ps$ defines coercions from
and $\mathpzc{T}$ be the set of types that $\Qs$ defines coercions from.
$\f(\Ps)$ and $\f(\Qs)$ are a valid overloading if
there is a declaration $\f(\Ps \inter \Qs)$ in the scope.

all of the following hold:
\begin{itemize}
\item
either $\Ps \excludes \Qs$ or there is a declaration $\f(\Ps \inter
\Qs)$ in the scope,
and
\item
either $\Ps \morespecific \Qs$ or $\Qs \morespecific \Ps$ or for all
$\Ps' \in \mathpzc{S}$ and $\Qs' \in \mathpzc{T}$ one of the two
conditions holds:
\begin{itemize}
\item
$\Ps' \excludes \Qs'$, or
\item
there is a declaration $\f(\Ps' \inter \Qs')$ in the scope.
\end{itemize}
\end{itemize}

Where the Meet Rule for functions asks for a declaration $\f(\Ps \inter \Qs)$ in
the scope, it is also satisfied by declarations in the scope whose parameter
types are each a subtype of both $\Ps$ and $\Qs$ and together cover
$\Ps \inter \Qs$ (\secref{internal-types}): every value of both $\Ps$ and $\Qs$
is a value of the parameter type of one of them, for every value a program can
make, not only for the values a program does make.
Each such declaration is more specific than both $\f(\Ps)$ and $\f(\Qs)$, and
at run time it is applicable to every argument whose value its parameter type
holds.
Every pair of the covering declarations must satisfy the overloading rules in
turn, as every pair of the set must.
Thi
~~~~

## [S111] explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md, "The declarations at unsized types, and those not made"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md#The declarations at unsized types, and those not made'`

explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md:415-443, 4536 bytes, cut at 2500.

~~~~
## The declarations at unsized types, and those not made

Made (step 4), each forwarding to the sized declaration through a view at the argument's size (`VectorView`, `MatrixView`), or, for an elementwise scalar form, written as the vocabulary's other elementwise operators are, by `map`:

- C4 and the APL program: `opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\]): RR64`; `opr juxtaposition[\I extends Index\](s: RR64, a: Array[\RR64,I\])` and `(a: Array[\RR64,I\], s: RR64)`.
- C4: `view(p: Array[\RR64,ZZ32\], off, nr, nc)`; `gather[\T extends { Number, MultiplicativeRing[\T\] }\](m: Array[\T,(ZZ32,ZZ32)\], ks: Array[\ZZ32,ZZ32\])`.
- AplMg: `outerLt(l: Array[\ZZ32,ZZ32\], r: Array[\ZZ32,ZZ32\])`.

The skeptic's fix, below, makes the `DOT` and the number-by-array products generic in the element type.

Each beside the library's by the rules: the sized declaration (the library's `DOT` and scalar products at `Vector` and `Matrix`, the vocabulary's sized `view`, `gather`, `outerLt`) lies inside the new one and covers the meet, with a return type below it; the number-and-array juxtapositions exclude `MultiplicativeRing`'s own juxtaposition (its `self` and other argument are one type `X`, and `RR64` pins `X` to `RR64`, which excludes every array: P-157's reading), and the string juxtapositions (an array type and `String` extend two instances of `DelegatedIndexed`). The test of each, outside the gated folders (`explorations/compile-ladder/rung-model-vocabularies-checker/probes/vocab-c4/OvVocabFlat.fss` and `explorations/compile-ladder/rung-model-vocabularies-checker/probes/vocab-apl/OvVocabApl.fss`, each run in a folder that holds copies of its vocabulary's files), runs each declaration on a value whose run-time type is sized (the sized one runs) and on a subarray, whose run-time type is `__SimpleSubArray1` or `SubArray2`, neither a `Vector` nor a `Matrix` (the forwarding body runs), and asserts the values:

    cd tmp/rung-model-vocabularies-checker/ovt && FORTRESS_CACHES=... bin/fortress OvVocabFlat.fss    # PASS, rc=0
    cd .../ovt/apl && FORTRESS_CACHES=... bin/fortress OvVocabApl.fss                                 # PASS, rc=0
    FORTRESS_LIBRARY=one bin/fortress typecheck OvVocabFlat.fss                                         # rc=0
    FORTRESS_LIBRARY=one bin/fortress typecheck OvVocabApl.fss                                          # rc=0

Not made: `+`, `-` and `×` between two arrays without sizes, and the products of two matrices or two rank-3 
~~~~

## [S112] Specification/advanced/overloading.tex, "Declarations with Static Parameters"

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

## [S113] explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"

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

## [S114] explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md, "A whole array printed (R-1434)"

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

## [S115] explorations/compile-ladder/rung-checker-overloading-forms/SKEPTIC.md, "Fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overloading-forms/SKEPTIC.md#Fixes'`

explorations/compile-ladder/rung-checker-overloading-forms/SKEPTIC.md:53-78, 5970 bytes, cut at 2500.

~~~~
## Fixes

1. **`77e0c2bca0`, "Skeptic's fix: a field's initial value does not name the field itself"** (Finding 3), a defect. `ExprDisambiguator.walkFieldsInOrder`: `names.drop(i)` in place of `names.drop(i + 1)`, and the comments. Test: `compiler_tests/FieldInitializerShadowedNameRefused.fss` gains `object Q()` with `n: ZZ32 = n + 1`, and `object R()`, an object expression in a field's initializer whose getter names `R`'s later `n` (a guard that the refusal stays inside an object expression); its `.test` asks `File FieldInitializerShadowedNameRefused.fss has 3 errors.` where it asked `1 error.`.
   - Failing on the worker's head, before my edit: `echo "Expected failure: on the worker's head the harness reports XXXFieldInitializerShadowedNameRefused red, the compile reporting 2 errors (P's and R's) where the test asks 3, ..."; ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh sk-own-head ProjectFortress/compiler_tests XXXFieldInitializerShadowedNameRefused.test`:

         File FieldInitializerShadowedNameRefused.fss has 2 errors.
          Saw failure, but did not satisfy compile_err_contains; expected
         File FieldInitializerShadowedNameRefused.fss has 3 errors.
         Tests run: 1,  Failures: 1,  Errors: 0

   - Passing after the build: `junit.sh sk-own-fix ... XXXFieldInitializerShadowedNameRefused.test FieldInitializerReadsEarlierFieldLink.test FieldInitializerReadsEarlierField.test`: "FieldInitializerShadowedNameRefused.fss:17:13: Variable n is not defined here: ...", "File FieldInitializerShadowedNameRefused.fss has 3 errors.", " Saw expected failure", ". run ... FieldInitializerReadsEarlierField (532ms) PASS", `OK (4 tests)`. Under walk, by hand, the same program gives the same three refusals.
   - Settled by `Specification/basic/objects.tex:313-316`, "all previous field names ... are in scope when evaluating an initial-value expression", and `basic/declarations.tex:551-552`, a field's scope leaves out "any point in the declaration"; the section's step 6 ("resolves a name in a field's initial-value expression against the earlier fields only").
2. **`6cf31b398c`, "Skeptic's fix: an object expression's fields are walked in order, as an object's"** (Findings 1 and 2), a defect. `ExprDisambiguator`'s object expression case calls `walkFieldsInOrder(decls)`; `walkFieldsInOrder` keeps `outer -- names` (the enclosing field's refused names less this body's field names) for every member, beside the field's own and later names 
~~~~

## [S116] Specification/basic/declarations.tex, "Reach and Scope of Declarations"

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

## [S117] Specification/basic/objects.tex, "Field Declarations"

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

## [S118] explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md, "R-1404 and R-1405"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md#R-1404 and R-1405'`

explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md:39-41, 1248 bytes.

~~~~
### R-1404 and R-1405

The disambiguator, which both paths run, put every field of an object in scope of the whole body (`extendWithFields(joinFields(params, vars))`), so `m: ZZ32 = n + 1` before a field `n` resolved to that field: the compiled constructor read `this.n` before it was set, and walk read the later field's value (3 for `early: ZZ32 = later + 1` before `later: ZZ32 = a`, `a = 2`). Only the previous fields are in scope of an initial-value expression (`Specification/basic/objects.tex:310-316`), and a later field shadows the top-level `n` in all of the object (`basic/declarations.tex`, "Reach and Scope of Declarations"), so neither declaration is in scope there. The object declaration's members are now walked in order: while a field's initial-value expression is walked, the fields declared after it are in `laterFields`, and a variable reference without an api name that names one of them is refused, "Variable n is not defined here: a field's initial value names only the fields declared before it." Methods, and every other member, walk with the set empty. The shadowed name gets no other meaning: removing the later fields from the environment would have resolved `n` to the top-level variable, which the reach rule forbids.
~~~~

## [S119] SKEPTIC.md, "Fixes"

`facts-extract.sh 'doc:SKEPTIC.md#Fixes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 310 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Fixes                                       NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Fixes -> no such file: SKEPTIC.md

facts-extract: end of part 1 of 1, 

## [S120] explorations/perf-probes/microgpt-compiled/REPORT.md, "1. The answer"

`facts-extract.sh 'doc:explorations/perf-probes/microgpt-compiled/REPORT.md#1. The answer'`

explorations/perf-probes/microgpt-compiled/REPORT.md:7-40, 4986 bytes, cut at 2500.

~~~~
## 1. The answer

**Neither program runs unmodified on this tree** (section 2). C4 stops at R-1435, C5 at R-1436. Each was measured with one vocabulary hack that passes its wall (`c4-r1435-hack.patch`, `c5-r1436-hack.patch`; no model line changed). With it, each quick check passes 7 of 7 compiled at one thread. These hacked forms are called C4h and C5h below.

**Time per training step** (forward, backward and Adam, batch 1). Each figure is the median over steps 100 to 300 of a 300-step run, and then the median of three rounds. The Java figure comes from the same session.

| program | `FORTRESS_THREADS=1` | `FORTRESS_THREADS=4` | Java, same session | ×Java at 1 thread |
|---|---|---|---|---|
| C4h (flat, sized) | 27.7 ms (step 25.8 + Adam 1.8) | 34.5 ms | 0.135 ms | about 205× |
| C5h (Fable) | 20.7 ms (step 18.0 + Adam 2.6) | 24.4 ms | 0.135 ms | about 153× |

- The Java figure is `java-baseline/run.sh bench`: `train5` (five steps with Adam) has fork medians of 668 to 699 µs, so about 135 µs a step. `step1` (no Adam) has fork medians of 118 to 129 µs.
- Four threads are slower than one for both programs, by 6.8 ms (C4h) and 3.8 ms (C5h).
- The machine was shared with the gate: 4 CPUs at a 1-minute load of 0.3 to 5 during the timings, higher in the four-thread runs (section 6). The figures are rough, as the brief allows.

**The breakdown**, C4h / C5h at one thread. A share is a share of the step. Its kind is given in brackets: sampled (JFR execution samples, leaf frame), by difference (a pair of runs with and without a class-path shadow), or inferred.

- **The library's matrix product** (`Matrix.mul` and its local functions `mm` and `mma`, `Library/FortressLibrary.fss:3141-3193`), all its costs together: **63 % / 65 %** (sampled, inclusive). The kinds below cut across it. Its own recursion code, the `mm` and `mma` closures, is **30 % / 33 %** (sampled). It recurses down to single elements, with six boxed `ZZ32` indices per call and a task object per `do … also do` split.
- **Lookup of generic instances at run time** (`RTHelpers.loadClosureClass`):
  - C4h: **21 %** (by difference; 16 % sampled). This is a defect (section 5). Each call of a generic function at a size known only at run time makes a fresh lookup table, so every such call goes through the class loader's slow path. C4's row views' `[:] :=` make about 240 such calls a step.
  - C5h: **0 %** (by difference; 1.7 % sampled).
- **The array store** (`arrayOps`, `FortressArrayStore` with its vo
~~~~

## [S121] explorations/compile-ladder/plan-41/probes/r1435/REPORT.md, "3. The cause, traced"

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

## [S122] explorations/compile-ladder/plan-41/probes/r1435/REPORT.md, "1. The answer"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/r1435/REPORT.md#1. The answer'`

explorations/compile-ladder/plan-41/probes/r1435/REPORT.md:7-22, 3569 bytes, cut at 2500.

~~~~
## 1. The answer

- **The cause is in the code generator, not the library.** A compiled trait's or object's class extends the class of its **first** supertrait only (`CodeGen.java:5970` for an object, `:7017` for a trait's class, at f3a61e53ab). Where a trait overloads an inherited method more specifically, its own class holds the dispatch method between the two (`dumpOverloadedMethodChaining`, `:1772`). But a type writes such a dispatch method only for a name that it declares itself: `nameToFSets` is filled from the type's own declarations (`:1850-1867`). So an object that reaches the narrower overload through a **later** supertrait inherits no dispatch at all. A call that arrives at the wider declaration's JVM method runs the wider body.
- **In the library**, `CompactFullRange2D` and `CompactFullRange3D` extend `{ CompactFullRange[\…\], FullRange2D }` and `{ …, FullRange3D }` (`Library/RangeInternals.fss:1420-1421`, `:1456-1457`). `Range2D`'s `opr =(self, other: Range2D)` (`:248`) therefore comes through the later supertrait. The subarray assignment's `a0.bounds = s0.bounds` (`Library/FortressLibrary.fss:2471`) is a call in `FortressLibrary`, whose own dispatch method holds only `FortressLibrary`'s `=` declarations. It reaches the range through `Range[\I\]`'s functional method and runs `Range`'s body, `false` (`:4344`). Walk dispatches on the run-time types over every declaration and runs `Range2D`'s. The scalar ranges are unaffected, because `CompactFullScalarRange` lists `FullScalarRange` first (`:1300`).
- **The gap is general**, not specific to ranges. It holds for functional and dotted methods, on either library (section 3). Within one component it is hidden for a functional method, because there the caller's own dispatch method holds the narrower declaration. R-1307 is a different gap, on the call's side.
- **The fix**: one file, `CodeGen.java`, +69 −0 lines (49 of code). For a name that the type does not declare, it writes the dispatch method anyway, by `dumpOverloadedMethodChaining`'s own loop with no declaration of the type's own. It does so where the type inherits two declarations of the name, one strictly more specific, that do not both come through its first supertrait. It leaves out declarations with static parameters of their own, parametric operators, and domains that name a static parameter, as `narrowingBridges` does.
- **Test first, through the harness** (section 5). Two tests failed on f3a61e53ab and pass with the fix:
  - `compi
~~~~

## [S123] explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md, "9. For FACTS"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md#9. For FACTS'`

explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md:161-165, 2409 bytes.

~~~~
## 9. For FACTS

1. **Under `FORTRESS_LIBRARY=one`, the APL program's quick check (decision D's sized form) compiles, links and runs 7 of 7 with walk's differences, and its training gives walk's five losses, once R-1063 and R-1441 are fixed and the batched product's `[:] :=` is written as `assign`.** Limits: the patches are not landed, and the `assign` line is a hack past R-1435. One run each, `FORTRESS_THREADS=1`. The full check `MicroGptAplCheck` was not run compiled. The choice a later worker would get wrong: with both patches, R-1435 is the only wall, as for C4, so the two programs share their last wall. Defects: R-1435 open; R-1063 and R-1441 open until a rung lands their patches. Evidence: `run.sh <tree> hack` on `f3a61e53ab` with `r1063.patch` and `r1441.patch`, built, on the machine of section 1; `run.sh <tree>` without `hack` stops at R-1435. Detail: sections 4 and 5.
2. **The compiled checker's walks of an api go into its `grammar` declarations: `TypeWellFormedChecker.walk` (`TypeWellFormedChecker.scala:475`), its `parameterTypeSpans` finder (`:61`) and `assertAfterTypeChecking`'s `outFinder` (`STypesUtil.scala:2374`). The generated `Walker` rebuilds a template gap of a concrete class, as `TemplateGapId`, from its null fields.** Limits: read in the code and shown by the stacks of section 2. It holds under the one library, since without it R-288 stops first. The choice a later worker would get wrong: a fix of R-291 or R-1202 is the same skip as R-1063's. Defects: R-1063, R-291, R-1202. Evidence: the stacks quoted in section 2, and the `GrammarApiTemplatesUse` test in `r1063.patch`, which fails on the base and passes with the patch. Detail: section 2.
3. **A template's gap written in parentheses loses them, on both paths: at the template's parse (`ExprFactory.java:1978-1981`) and at the expansion (`Transform.java:541-555`). So under the compiled checker a template `(fn x => (b))((e))` reads as `(fn x => (b)) e`.** Limits: the whole-template cases of R-290 are another site, not located. Walk evaluates the same either way, since walk ran the APL program 7 of 7 with and without the patch. The choice a later worker would get wrong: R-1441 is not the checker's typing of an applied function expression, which rung N built, but the expansion's parentheses. Defects: R-1441, R-290. Evidence: the `GrammarParenGapUse` test in `r1441.patch` (section 3). Detail: section 3.
~~~~

## [S124] explorations/perf-probes/microgpt-compiled/REPORT.md, "2. The walls met on `8f138278c7`"

`facts-extract.sh 'doc:explorations/perf-probes/microgpt-compiled/REPORT.md#2. The walls met on `8f138278c7`'`

explorations/perf-probes/microgpt-compiled/REPORT.md:42-70, 2906 bytes, cut at 2500.

~~~~
## 2. The walls met on `8f138278c7`

The commands are those of the decision-D folders (`compile-ladder/plan-40/decision-d/run.sh`, `compiled`) and of the planner's recheck (`compile-ladder/plan-40/probes/recheck/notes.md`, section 1): `FORTRESS_LIBRARY=one bin/fortress link`, then `bin/fortress run`, with a private copy of the tree's `caches-one`. Here they are `run.sh <tree> build c4` and `build c5`.

- **C4** (`explorations/run-c4/src` as rung Z left it) links (`rc=0`). Its quick check passes the loader and corpus checks, then stops in the first step (`rc=1`):

      FAIL: Can't assign indexed with bounds ([0,1,2,3,... 15] BY [0,1,2,3,... 15])
       to differently-sized subarray ([0,1,2,3,... 15] BY [0,1,2,3,... 15])

  The stop is at `FlatArrays.fss:123`, `(plane(out, p))[:] := (plane(x, p)) (plane(y, p))`, in the rank-3 product `FlatArrays⚙$juxtaposition⟦4,16,4,16⟧`. That is the step's `qh kh^T` (`MicroGptFlat.fss:52`). This is R-1435, the wall that `climb-batch-40b/RECORD.md:255` names behind R-1300.
- **C5** (`explorations/run-c5/fable`: `lib/`, `src/`, `check/MicroGptQuick.fss`) links (`rc=0`). Its quick check passes the loader and corpus checks, then stops in the first step (`rc=1`):

      Unable to read serialized data for MicroGpt?$juxtaposition???$\=?Arrow?Tuple?ArrayAlgebra\%Blocks?B?H? ,n,n?,ArrayAlgebra\%Blocks?B?H? ,n,c??,...
      Caused by: java.io.IOException: Resource not found : MicroGpt?$juxtaposition???...xlation

  This is R-1436: `Blocks`' generic functional method `opr juxtaposition⟦nat e⟧` called from `MicroGpt`. In the output file the JVM wrote `?` for the non-ASCII characters.

The brief expected both programs to run. Neither does, so there was no "other" to measure alone (decision 1).

- **The hacks.**
  - `c4-r1435-hack.patch` replaces `FlatArrays.fss:123`'s `[:] :=` with the library's own loop of that assignment, `for (ij, v) <- z.indexValuePairs do o.put(ij, v) end` (`Library/FortressLibrary.fss:2472-2474`), without its comparison of the bounds.
  - `c5-r1436-hack.patch` moves `Blocks`' product to a top-level `opr juxtaposition⟦nat p, nat r, nat c, nat e⟧`, with the same body. This is the planner's hack 5 (`recheck/c5-program-hacks.patch`).
  - Both are vocabulary lines. No model line changed.
- **With the hacks**, both quick checks pass 7 of 7 compiled at `FORTRESS_THREADS=1` (`run.sh <tree> build c4h`, `build c5h`):

      C4h: batch 1 step 1 loss 3.365966947584851 vs 3.365966947584851 (2205 ms): diff 0.0 P
~~~~

## [S125] explorations/compile-ladder/plan-41/probes/r1435/REPORT.md, "6. C4's quick check, compiled, no vocabulary hack"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/r1435/REPORT.md#6. C4's quick check, compiled, no vocabulary hack'`

explorations/compile-ladder/plan-41/probes/r1435/REPORT.md:140-150, 1098 bytes.

~~~~
## 6. C4's quick check, compiled, no vocabulary hack

`run-c4-quick.sh <tree> <label>` is decision D's `compiled` mode (`plan-40/decision-d/run.sh`) for the quick check only. It lays out `explorations/run-c4/src`, the same seven files as decision D's folder (compared byte for byte). It copies `caches-one` privately, then runs `FORTRESS_LIBRARY=one bin/fortress link MicroGptFlatQuick.fss` and `bin/fortress run MicroGptFlatQuick` at `FORTRESS_THREADS=1`. With the fix, run as `run-c4-quick.sh /home/user/fortress-p1435 after`:

    batch 1 step 1 loss 3.365966947584851 vs 3.365966947584851 (12113 ms): diff 0.0 PASS
    step 0 batch 1: max |P after Adam - golden| over 4192: diff 2.7755575615628914E-16 PASS
    batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (675 ms): diff 4.440892098500626E-16 PASS
    total 29 s
    VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS

No next wall shows in the quick check. The five-step program `MicroGptFlat` was not run, since the brief asks for the quick check. The step times are from a machine at a load of about 20 on 4 CPUs and are no measurement.
~~~~

## [S126] explorations/compile-ladder/plan-41/probes/r1436/REPORT.md, "4. C5 compiled, with the fix and no hack"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/r1436/REPORT.md#4. C5 compiled, with the fix and no hack'`

explorations/compile-ladder/plan-41/probes/r1436/REPORT.md:112-131, 1869 bytes.

~~~~
## 4. C5 compiled, with the fix and no hack

After `OneLibraryComponents.test` on the fix ('OK (14 tests)'), `c5-compiled.sh` on the same layout, unhacked C5 files:

    == compile ArrayAlgebra / MicroGptData / MicroGpt, link MicroGptQuick: rc=0 each
    == run MicroGptQuick
    MicroGpt quick checks (the Fable form of C5, two steps) | threads 1 | tolerances: loss 1.0E-12 grad 1.0E-12
    loader: max |θ - P0| over 4192: diff 0.0 PASS
    corpus: rows of documents 0..15 that differ from the golden: diff 0.0 PASS
    batch 1 step 1 loss 3.365966947584851 vs 3.365966947584851 (11688 ms): diff 0.0 PASS
    step 0 batch 1: max |gradient - golden| over 4192: diff 1.1102230246251565E-16 PASS
    step 0 batch 1: zero gradient entries - 464: diff 0.0 PASS
    step 0 batch 1: max |θ after Adam - golden| over 4192: diff 1.942890293094024E-16 PASS
    batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (438 ms): diff 4.440892098500626E-16 PASS
    VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS
    rc=0

Run again from the same folder with `FORTRESS_THREADS=4 FORTRESS_LIBRARY=one bin/fortress run MicroGptQuick`: the same seven lines but the times, '| threads 4 |', 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS', rc=0. The losses are those of the speed probe's hacked C5h and of walk (the planner's recheck, section 2). `MicroGpt.jar` now names both products in `ArrayAlgebra`: `ArrayAlgebra⚙$juxtaposition⟦B⎆H⎆ ,n,c,n⟧✉$…` and `ArrayAlgebra⚙$juxtaposition⟦B⎆H⎆ ,n,n,c⟧✉$…`, each at `Blocks`' schema.

Not run: `MicroGptAgainstC4.fss` and the five-step `MicroGpt` training. The times in the output are no measurement. The machine is 4 CPUs, 'Intel(R) Xeon(R) Processor @ 2.10GHz', cpu family 6, model 207, 2100.000 MHz, booted 2026-12-11 04:19:36, OpenJDK 25.0.5.1. Its load stood at 16 to 25 throughout, from other probes and the gate.
~~~~

## [S127] explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md, "The answer"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md#The answer'`

explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md:5-13, 2703 bytes, cut at 2500.

~~~~
## The answer

- **The APL program's compiled quick check runs 7 of 7**, with walk's differences (1.11e-16, 2.78e-16, 4.44e-16), and its compiled training gives walk's five losses, behind three walls: two passed by fixes (two patches, 4 source files, 9 lines added and 2 changed, each with a one-library test) and the third by one vocabulary line.
- **R-1063's cause:** three of the compiled checker's walks over an api go into its `grammar` declarations, where the disambiguator stops (`ExprDisambiguator.scala:321`, `case _:GrammarDecl => node`). The generated Scala `Walker` has no case for a template gap, so a `TemplateGapId` (an `Id` gap, as `i` in `fn i => b`) matches the `SId` case and is rebuilt as a plain `Id` from the gap's null `apiName` (`scala_src/nodes/FortressAst.scala:643`): the crash. The three walks are `TypeWellFormedChecker.walk` (`TypeWellFormedChecker.scala:475`), its `parameterTypeSpans` finder (`:61`), and the post-typecheck assertion's `outFinder` (`STypesUtil.scala:2374`). **Fix: each skips a `GrammarDecl`**, 2 Scala files, 6 lines (`r1063.patch`), with the test `one_library_tests/GrammarApiTemplatesUse.test`. The same fix compiles and runs R-291's template (a call of the program's function) and R-1202's (a typed function expression) under the one library.
- **The walls in order:**
  1. **R-1063**, the checker crashes on the grammar's api. Fixed by `r1063.patch` (section 2).
  2. **R-1441**, rung N's row for what R-1428's fix left: 'Could not determine all parameter types of function expression.' at `AplMgSyntax.fsi:1:2-66`, in `step` and `adam`. So rung N's fix did not reach the APL program's step and Adam. Cause: the expansion drops the parentheses that a template writes round a gap. So the binding template `(fn n => (r))((e))` arrives as `(fn n => (r)) e`, and rung N's rule for an applied function expression (`impls/Operators.scala:341-348`), which needs a parenthesized argument, does not fire. Fixed by `r1441.patch`: 2 Java files, 5 lines, in the expansion, a phase that both paths run (section 3).
  3. **R-1435**, `m[:] := n` of two matrices: compiled, the bounds compare unequal, 'Can't assign indexed with bounds ([0,…,15] BY [0,…,15]) to differently-sized subarray …', at the batched product `FlatArrays2.fss:128`. This is C4's wall too. Its cause is not traced: three probes show that it is not compiled dispatch of a subtrait's `=` across components, nor from a generic trait extended at a tuple. Passed by one vocabulary line wri
~~~~

## [S128] explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md, "2. Wall 1: R-1063"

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

## [S129] explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md, "3. Wall 2: R-1441"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md#3. Wall 2: R-1441'`

explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md:65-97, 4475 bytes, cut at 2500.

~~~~
## 3. Wall 2: R-1441

**Met.** With R-1063 fixed, `fortress link MicroGptAplQuick.fss`:

    /…/x/mg/AplMgSyntax.fsi:1:2-66:
        Could not determine all parameter types of function expression.
    File MicroGptAplQuick.fss has 1 error.

This is R-1441's site, and one site, as rung N's skeptic and rung Z counted it. So R-1428's fix (`3b3156b104`) did not reach the APL program's step and Adam, and R-1441 stands. An instrumented copy of `impls/Functionals.scala` printed each refused function expression (scratch only). There are two, the first binding of each APL block: `params=List(B)` (step's `B←≢b`) and `params=List(Mn)` (adam's `Mn←…`), each with `expected=None`. Each is checked at `Operators.scala:350` (`val newFront = checkExpr(front)`), in the tight-juxtaposition case, not at rung N's rule just above it.

**The cause.** Rung N's rule (`impls/Operators.scala:341-348`) rewrites `(fn x => b)(e)` as an application only where the argument is a parenthesized item, `isParenedExprItem(second)`. The grammar writes `<[ (fn n => (r))((e)) ]>`, but the parentheses round the gap `e` do not survive. Two places drop them, at `f3a61e53ab`:

- At the template's parse, `ExprFactory.makeInParentheses` gives a `TemplateGapExpr` a new `ExprInfo` without the parenthesized flag (`ExprFactory.java:1978-1981`, `NodeFactory.makeExprInfo(span)`).
- At the expansion, `Transform.forTemplateGapOnly` returns the gap's value as it is (`Transform.java:541-555`). So the gap's own flag would be lost there too.

So the argument arrives as `(B1×M)+…`, unparenthesized. The function expression is checked alone with no expected type, and refused. A program that writes `(fn x => x)((e))` keeps the flag, which is why R-1441's written form checks. This is R-290's mechanism ("where the expansion loses `isParenthesized` is not located"), located for a gap written in parentheses.

**Reduced** (`one_library_tests/GrammarParenGapUse.fss`): `bindv x:Id gets e:Expr inv b:Expr endv => <[ (fn x => (b))((e)) ]>` and `twice(k: ZZ32): ZZ32 = bindv n gets k + 1 inv n + n endv`. With R-1063's fix only, through the harness:

    $ echo "Expected failure: with R-1063's fix only (the tree's classes with the two Scala files' fix first, Transform.java and ExprFactory.java as at f3a61e53ab), GrammarParenGapUse.test's compile case fails with 'Could not determine all parameter types of function expression.' at GrammarParenGap.fsi:1:2-66, link and run behind it: FAILURES!!!"
    $ cd ProjectFortress &
~~~~

## [S130] explorations/perf-probes/unboxed-store/REPORT.md, "6. Found on the way"

`facts-extract.sh 'doc:explorations/perf-probes/unboxed-store/REPORT.md#6. Found on the way'`

explorations/perf-probes/unboxed-store/REPORT.md:158-168, 1530 bytes.

~~~~
## 6. Found on the way

- **A generic function whose body casts `()` to its static parameter fails the JVM's verification when its closure's class loads**, compiled against the one library: `w[\T\](): T = cast[\T\](())`, used as `typecase w[\ZZ32\] of () -> ZZ32 => ...`, compiles (rc=0) and dies at the run (`UnitCastWitness.fss`, `run.sh <tree> unitcast`):

      Caused by: java.lang.VerifyError: Operand stack underflow
        Location: UnitCastWitness?$\=w?...FZZ32??$?Arrow??,T?.the_function()L...FZZ32; @3: invokeinterface
        Reason: Attempt to pop empty stack.
        Bytecode: 0000000: b200 14b9 0019 0200 b0

  The call pushes no argument for `()`. The first draft of `store.patch` used this witness, and both quick checks died with it; the library's own body, `throw ForbiddenException(CallerViolation)`, loads. No ledger row holds it (`ledger-find:Operand stack underflow` finds none); R-1080 is the nearest, a tuple argument at a parameter of type `Any` stopping the code generator. Walk was not run on it.
- **A compile that ends in a checker crash with an empty message exits 0 and writes no jar.** The first draft of `StoreCheck.fss` (a `check(what: String, got: Any, want: Any)` that bound `ok = (got = want)` and printed an `if` expression) printed nothing and exited 0 under `fortress compile`; with `-debug stacktrace` it printed "File StoreCheck.fss has 1 error." with an `ApplicationError` from `Functionals.scala:1247` and exited 255. Not reduced; the draft is not kept, so no run here reproduces it.
~~~~

## [S131] explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md, "3.1 `RR64`'s power at a `ZZ32` exponent, on both libraries (H2)"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md#3.1 `RR64`'s power at a `ZZ32` exponent, on both libraries (H2)'`

explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md:475-490, 892 bytes.

~~~~
### 3.1 `RR64`'s power at a `ZZ32` exponent, on both libraries (H2)

`PowProbe.fss`, beside this report, binds `b: RR64 = 0.85`, `c: RR64 = 0.99`, `t5: ZZ32 = 5` and `t3: ZZ32 = 3`, so that no fold applies, and prints `b^t5` and `c^t3`. It was compiled and run against the prelude, then with `FORTRESS_LIBRARY=one` (`run-powprobe.sh`):

    == prelude
    0.85^5 = 0.4437053124999999
    0.99^3 = 0.9702989999999999
    == one library
    0.85^5 = 0.44370531249999995
    0.99^3 = 0.970299

`PowCmp.java`, beside this report, is a Java transcription of the prelude's body, run beside `Math.pow`. It gives the same four values. At the two betas, 1,990 of the 2,000 powers for t from 1 to 1,000 differ:

    0.85^5  pow=0.44370531249999995  squaring=0.4437053124999999  DIFFER
    0.99^3  pow=0.970299  squaring=0.9702989999999999  DIFFER
    t=1..1000, bases 0.85 and 0.99: 1990 of 2000 differ
~~~~

## [S132] explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md, "Defects"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md#Defects'`

explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md:546-559, 1001 bytes.

~~~~
### Defects

**Measured: R-343 reaches the compiled path under the one library.**

- **What fails.** `compiler_tests/ExportVarRungX` exports a variable named `shared` through its api. Under `FORTRESS_LIBRARY=one` it stops at name binding, 'Variable 'shared' not found.', at `ExportVarRungX.fss:9`, `:10` and `:11` (section 3.2). The one library declares `shared[\T extends Any\](x:T): T` (`Library/FortressLibrary.fsi:45`).
- **What the row says.** R-343 records walk only: "The compiled prelude has no `shared`". Under the prelude the test passes, being landed.
- **For the ledger.** A note to R-343 is owed, that the compiled path under the one library shows it too, with `compiler_tests/ExportVarRungX` as its run. This probe may not write the ledger.

**Read in the code, with no run showing it:**

- the prelude's `parloop` stops at blocks of chunk + 1 elements, so the default chunk of 1 leaves pairs (`Library/CompilerLibrary.fss:359`);
- its `gen` ignores the chunk.

Both go with the prelude.
~~~~

## [S133] explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md, "3.2 40 compiled tests under the one library, as written"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md#3.2 40 compiled tests under the one library, as written'`

explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md:492-542, 4181 bytes, cut at 2500.

~~~~
### 3.2 40 compiled tests under the one library, as written

**The sample.** 40 `.test` files (`sample.txt`), drawn with `shuf -n 40 --random-source=<(yes 41)` from the 633 non-`XXX` `.test` files of `eaf3b4ebc5`'s `compiler_tests/` whose first program does not import `CompilerSystem`.

**How each ran.** Each `.test` was a `junit` run in a JVM of its own, judged by the harness's own verdict, with the base build's `caches-one` copied into the private folder (`run-sample.sh`).

**The controls.** Three known cases ran first. Each failed under the selection, which shows that the one library was read:

- `DefaultRenderRungS`: `StringVector`;
- `CallArgumentsForkCompiled`: `t0: RR64 = nanoTime()`, refused at `nanoTime() - t0`, a `ZZ64` against an `RR64`;
- `Compiled2`: `CompilerSystem`.

**The result: 38 of 40 pass as written.**

- **36 passed at the first run.**
- **Two more pass once their compiling sibling has run.** `InferLoneBoundThree` and `InferResultOnlyCoerced` are `run`-only halves. They failed alone with 'Could not load', and passed once their siblings `InferLoneBoundThreeLink` and `InferResultOnlyCoercedLink` had run first, as in the suite.
- **Two fail.**
  - **`Compiled90`.** It runs `Compiled90`, `Compiled100` and `Compiled260`. Only `Compiled260` fails, at 'StringVector is undefined.', because it imports `CompilerSystem.args`. That is part 2(d)'s case, inside a `.test` whose first program does not import it.
  - **`ExportVarRungX`.** It stops at name binding, three times: 'Variable 'shared' not found.' (`ExportVarRungX.fss:9`, `:10`, `:11`). Its api's other variable `fixed` resolves. The one library declares a function `shared[\T extends Any\](x:T): T` (`Library/FortressLibrary.fsi:45`). That is R-343's case, which the row records under walk only: "The compiled prelude has no `shared`". So R-343 reaches the compiled path at the switch-over. This is the one failure of the sample that no prelude-only name predicts.

The table, the harness's verdict per `.test` (the runs' seconds are under load and are no timing):

| `.test` | verdict | | `.test` | verdict |
|---|---|---|---|---|
| AbstractMethodCoveredPairs | OK (3) | | GenericTraitFunctionalMethodOverride | OK (2) |
| AtomicOwnWriteNestedCompiled | OK (2) | | InferCallArgumentContext | OK (3) |
| CoercionTieCovered | OK (3) | | InferCallArgumentOverloaded | OK (3) |
| Compiled11 | OK (9) | | InferLoneBoundThree | OK after its Link |
| Compiled12.invariantInference | OK (6) | | InferO2Pos | OK (3) 
~~~~
