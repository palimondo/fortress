<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that 76ef521a4..aab44a09c added, changed or removed (the batch 41, landed at b8fccfd90, and the landing's own steps to aab44a09c), written by evidence.py. -->

# The entries that the range changed

- The batch, 76ef521a4..b8fccfd90: 43 entries: F-11, F-18, F-53, F-58, F-70, F-83, F-99, F-133, F-135, F-240, F-250, F-256, F-291, F-302, F-333, F-350, F-354, F-356, F-358, F-433, F-443, F-456, F-474, F-487, F-489, F-490, F-491, F-492, F-493, F-497, F-498, F-499, F-500, F-501, F-502, F-503, F-504, F-505, F-506, F-507, P-84, P-188, P-189
- After the landing, b8fccfd90..aab44a09c: 0 entries
- Now over 600 characters: 43 of 43: F-11, F-18, F-53, F-58, F-70, F-83, F-99, F-133, F-135, F-240, F-250, F-256, F-291, F-302, F-333, F-350, F-354, F-356, F-358, F-433, F-443, F-456, F-474, F-487, F-489, F-490, F-491, F-492, F-493, F-497, F-498, F-499, F-500, F-501, F-502, F-503, F-504, F-505, F-506, F-507, P-84, P-188, P-189

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-11, changed

- Size: at the base 1897 characters; at the landing 1992 characters; now 1992 characters, over 600.
- Section now: "Execution model".

At the base:

- F-11 **The code generator boxes every number.** So a compiled `RR64` loop holds no `dadd` or `dmul`. In Java models of microGPT's three kernels, boxed elements cost 6.3× (dot product), 6.5× (matrix product) and 2.6× (row lift, `rmsn` over each row of a 16×16 matrix) over `double[]`; these are models in Java, not compiled Fortress. In a hot compiled loop of one small program, observed while the prelude declared the number types as traits, escape analysis removed every temporary box, a helper's result passed into another helper among them, as long as C2's inline depth reached each box's constructor chain (F-302, the inline limit). One box stayed per assignment to a mutable variable per iteration: 16 bytes for a `ZZ32`, 24 for an `RR64`. In microGPT's compiled step most boxes escape (inferred; F-489, the compiled step's split, which gives their share of the time and of the bytes). A helper called through the one library's `builtinPrimitive` binding and through the prelude's `import java` alias allocates the same, since both compile to the same bytes. Against the compiler's prelude, no such kernel compiles, since the prelude has no array type (R-305). Against the one library, `one_library_tests/OneLibraryDot.test` compiles and runs the dot product in the program's own loop (a loop of its shape, timed in a scratch tree: F-358), and no test compiles the other two kernels. Evidence: the loop's boxes observed once, while the prelude declared the number types as traits, and not since they are value objects, on one small program, `perf-probes/helper-calls/HelperCalls.fss`, by `javap`, C2's inlining log and the bytes that JFR counted, with no timing, on a machine shared at a load of 20 to 25; the models timed in Java; no test checks the loop's boxes or the models. Detail: `perf-probes/kernels/REPORT.md` sections 2 and 4; `perf-probes/helper-calls/REPORT.md` sections 2 to 5.

Now:

- F-11 **The code generator boxes every number.** So a compiled `RR64` loop holds no `dadd` or `dmul`. In Java models of microGPT's three kernels, boxed elements cost 6.3× (dot product), 6.5× (matrix product) and 2.6× (row lift, `rmsn` over each row of a 16×16 matrix) over `double[]`; these are models in Java, not compiled Fortress. In a hot compiled loop of one small program, observed while the prelude declared the number types as traits, escape analysis removed every temporary box, a helper's result passed into another helper among them, as long as C2's inline depth reached each box's constructor chain (F-302, the inline limits). One box stayed per assignment to a mutable variable per iteration: 16 bytes for a `ZZ32`, 24 for an `RR64`. In microGPT's compiled step most boxes escape (inferred; F-489, the compiled step's split, which gives their share of the time and of the bytes), and which boxes C2 removes there, and which it leaves, is measured on scratch floors (F-501). A helper called through the one library's `builtinPrimitive` binding and through the prelude's `import java` alias allocates the same, since both compile to the same bytes. Against the compiler's prelude, no such kernel compiles, since the prelude has no array type (R-305). Against the one library, `one_library_tests/OneLibraryDot.test` compiles and runs the dot product in the program's own loop (a loop of its shape, timed in a scratch tree: F-358), and no test compiles the other two kernels. Evidence: the loop's boxes observed once, while the prelude declared the number types as traits, and not since they are value objects, on one small program, `perf-probes/helper-calls/HelperCalls.fss`, by `javap`, C2's inlining log and the bytes that JFR counted, with no timing, on a machine shared at a load of 20 to 25; the models timed in Java; no test checks the loop's boxes or the models. Detail: `perf-probes/kernels/REPORT.md` sections 2 and 4; `perf-probes/helper-calls/REPORT.md` sections 2 to 5.

History blocks of the range:

- Written by record pass over the unboxing probes (Opus): 2026-12-12 05:57Z · rewritten · from `explorations/perf-probes/unboxing-sliceH/REPORT.md`, "For FACTS" · from `explorations/perf-probes/unboxed-store/REPORT.md`, "8. Against the record" · commit `f4b461109` · by record pass over the unboxing probes (Opus): the escape-analysis claim keeps its scope, one small program; a pointer to the step's measurement, which differs (cites [S1], [S2])

## F-18, changed

- Size: at the base 1732 characters; at the landing 1864 characters; now 1864 characters, over 600.
- Section now: "Execution model".

At the base:

- F-18 **On the compiled path, the class loader `InstantiatingClassloader` makes the class of a generic instantiation at its first use, by rewriting the template's bytecode with ASM.** The rewriting only renames, so it gives no instance a `double[]` field: a field of the template's type `T`, `LT;`, becomes `LFRR64;` in `Box⟦FRR64⟧`, and `[D` is no class name, so instantiation alone keeps every number boxed (F-11, the cost of boxing). An array's elements are not in a field of the instance but in the Java store that `PrimitiveArray` holds behind a trait, so their store is chosen apart from the loader (F-333, the one library's array store). A size is part of the made class's name, as in `pNatMeth$Box⟦3⟧`, the object `Box` at size 3 in the probe component `pNatMeth`; inside the class, the size's descriptor is `RTTIsize.of("<n>")` (F-129). A class loader that would give an instance class a `double[]` field for `RR64` elements, way A4 of array decision A, which P-85 leaves open, does not exist and is unmeasured. The team left two separate traces of unboxing: the plan in `compiler/optimization/Unbox.java` lists what to unbox (a primitive, a singleton object, unboxed fields, and a `comprises` clause whose types are unboxable) and says nothing of the loader or of instantiations; and `InstantiatingClassloader` has an empty stub, `if (false)`, whose comment promises "all the magic expando-stuff". Walk instantiates generics in its own evaluator, not by classes. Observed in probe 1's class files with `javap` (`coordinator/array-design.md` section 9); the two traces read in the code. Detail: `perf-probes/nat/java.md` section 1; `coordinator/array-design.md` section 2; `reviews/array-design-ways.md` section 3, way A4.

Now:

- F-18 **On the compiled path, the class loader `InstantiatingClassloader` makes the class of a generic instantiation at its first use, by rewriting the template's bytecode with ASM.** The rewriting only renames, so it gives no instance a `double[]` field: a field of the template's type `T`, `LT;`, becomes `LFRR64;` in `Box⟦FRR64⟧`, and `[D` is no class name, so instantiation alone keeps every number boxed (F-11, the cost of boxing). An array's elements are not in a field of the instance but in the Java store that `PrimitiveArray` holds behind a trait, so their store is chosen apart from the loader (F-333, the one library's array store). A size is part of the made class's name, as in `pNatMeth$Box⟦3⟧`, the object `Box` at size 3 in the probe component `pNatMeth`; inside the class, the size's descriptor is `RTTIsize.of("<n>")` (F-129). Every generic class and generic function's closure is expanded from its template in one method, `readAndExpandGenericThing`, which sees the instance's static arguments; the empty stub in `getClass` does not (F-502, the team's traces of unboxing). No loader of the tree gives an instance a `double[]` field; a scratch rewrite in `readAndExpandGenericThing` that gives `PrimitiveArray⟦RR64,n⟧` one, way A4 of array decision A, which P-85 leaves open, runs and is measured (F-497, the `double[]` stores' speed). Walk instantiates generics in its own evaluator, not by classes. Observed in probe 1's class files with `javap` (`coordinator/array-design.md` section 9); the expansion's method read in the code (`InstantiatingClassloader.java:471-495` at `21e272587a`). Detail: `perf-probes/nat/java.md` section 1; `coordinator/array-design.md` section 2; `reviews/array-design-ways.md` section 3, way A4; the expansion's method, `perf-probes/unboxing-slice3/REPORT.md`, "The hook (`loader-layout.patch`, kept for slice H)".

History blocks of the range:

- Written by record pass over the unboxing probes (Opus): 2026-12-12 05:57Z · rewritten · from `explorations/perf-probes/unboxing-slice3/REPORT.md`, "For FACTS" · from `explorations/perf-probes/unboxing-slice3/REPORT.md`, "Decisions" · commit `f77900173` · by record pass over the unboxing probes (Opus): way A4 prototyped and measured, so "does not exist and is unmeasured" replaced by a pointer to F-497; the team's traces moved to F-502, which adds the optimizer and the plan's reading of the stub; the method that every expansion goes through, where a hook must sit, added (cites [S3], [S4])

Report sections that the entry cites: [S5] `perf-probes/unboxing-slice3/REPORT.md`, "The hook (`loader-layout.patch`, kept for slice H)".

## F-53, changed

- Size: at the base 1906 characters; at the landing 1904 characters; now 1904 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 40b's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 40b's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

Now:

- F-53 **At the last landed gate, climb batch 41's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 41's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-12 10:43Z · rewritten · by climb batch 41 commit stage: from compile-ladder/climb-batch-41/gate/distance.txt line 2 (#total 0) and line 12 (#crash none), and checker-count.txt (#total 0, #crash none): the figures unchanged at 0, the batch number in the title and in the evidence sentence

## F-58, changed

- Size: at the base 2789 characters; at the landing 3015 characters; now 3015 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-58 **Under the compiled checker against the one library, microGPT's Fable C5 and C4 (the flat program) have no error site, and the APL program has one, at its grammar's binding statements, with no declaration stopped.** Their vocabularies have no site of their own, and C5's four components give no crash. A stop is not a site: at a refused operator the checker ends the declaration with an internal error (R-1346), and the count shows the declaration as stopped. C4 has no site: `FlatArrays`, `FlatData`, `MicroGptFlat` and `MicroGptFlatQuick` 0 each, and no declaration stopped. The APL program has 1: `FlatArrays2`, `AplMg`, `FlatData2` and `MicroGptApl` 0, and one site at `AplMgSyntax.fsi:1:2`, reported in the object `Gpt` (its step) and in `adam`, where the program's grammar writes each binding statement as a function expression applied where it stands, a form that the checker accepts written in a program since R-1428's fix but refuses as the grammar expands it (R-1441); none stopped. Arrays sized at run time stay unsized: the loaders' `parseRow` takes the unsized `Array[\RR64,ZZ32\]` and `numbersOf` discards its count with `ignore` (`explorations/run-c4/src/FlatData.fss:44`, `:64`; `explorations/apl/mg/FlatData2.fss:47`, `:67`; P-87, a loader's line). The vocabularies write the index bound `I extends Index` at each generic declaration over an index (P-156) and the library's ring bound where an element type reaches `Vector` or `Matrix`, and declare every operation at sized types, the models' arrays sized from the `nat` static parameters of one `object Gpt` (decision D, P-87); no declaration at unsized types remains (F-478). Each count is a floor: the checker reads no more of a declaration after its first refusal, and the driver prints R-1346's internal error as `DECL-CRASH`, which `sites.py` counts as no site; behind R-1441 nothing of the APL program's step and Adam is read. C4 itself, its arrays all sized, has none, as the probe's sized copy of C4 had (F-450, C4 with static hyperparameters). No site: the numeral powers; `1.0 s` in `MicroGptFlat` and `MicroGptFlatQuick`, a float numeral beside a `ZZ32` value, which checks at `RR64`'s product (F-366). Counted on `cbcf11f28c`, decision D's sized programs (C5 on `d78f3e4b8f`), and the APL program's one site again on rung N's code over decision D's prototype; no test checks it. Command: `compile-ladder/plan-31/probes/model-closure/run.sh check`, counted by `compile-ladder/plan-39/probes/static-hyperparameters/sites.py`, as `compile-ladder/rung-model-vocabularies-checker/probes/f58.sh` runs them. Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "F-58's command, step by step"; the sized programs, `compile-ladder/rung-model-sized-types/REPORT.md`, "The runs, before and after".

Now:

- F-58 **Under the compiled checker against the one library, microGPT's three programs, the Fable C5, C4 (the flat program) and the APL program, have no error site.** Their vocabularies have no site of their own, and C5's four components give no crash. A stop is not a site: at a refused operator the checker ends the declaration with an internal error (R-1346), and the count shows the declaration as stopped. C4 has no site: `FlatArrays`, `FlatData`, `MicroGptFlat` and `MicroGptFlatQuick` 0 each, and no declaration stopped. The APL program had 1, at `AplMgSyntax.fsi:1:2`, in the object `Gpt` (its step) and in `adam`, where the program's grammar writes each binding statement as a function expression applied where it stands, a form that the checker refused as the grammar expanded it (R-1441); the checker now accepts the whole APL program and that form as the grammar expands it (F-493, the template gap's parentheses): `fortress link MicroGptAplQuick.fss` gives rc=0 on a fresh caches folder, its link checking `MicroGptApl`, which `MicroGptAplQuick.fss:15` imports; F-58's own command was not run since. Arrays sized at run time stay unsized: the loaders' `parseRow` takes the unsized `Array[\RR64,ZZ32\]` and `numbersOf` discards its count with `ignore` (`explorations/run-c4/src/FlatData.fss:44`, `:64`; `explorations/apl/mg/FlatData2.fss:47`, `:67`; P-87, a loader's line). The vocabularies write the index bound `I extends Index` at each generic declaration over an index (P-156) and the library's ring bound where an element type reaches `Vector` or `Matrix`, and declare every operation at sized types, the models' arrays sized from the `nat` static parameters of one `object Gpt` (decision D, P-87); no declaration at unsized types remains (F-478). Each count is a floor: the checker reads no more of a declaration after its first refusal, and the driver prints R-1346's internal error as `DECL-CRASH`, which `sites.py` counts as no site; the APL program's step and Adam, which R-1441 hid, are now read. C4 itself, its arrays all sized, has none, as the probe's sized copy of C4 had (F-450, C4 with static hyperparameters). No site: the numeral powers; `1.0 s` in `MicroGptFlat` and `MicroGptFlatQuick`, a float numeral beside a `ZZ32` value, which checks at `RR64`'s product (F-366). Counted on `cbcf11f28c`, decision D's sized programs (C5 on `d78f3e4b8f`), and the APL program's one site again on rung N's code over decision D's prototype; no test checks it. Command: `compile-ladder/plan-31/probes/model-closure/run.sh check`, counted by `compile-ladder/plan-39/probes/static-hyperparameters/sites.py`, as `compile-ladder/rung-model-vocabularies-checker/probes/f58.sh` runs them. Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "F-58's command, step by step"; the APL program's link, `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "3. The APL program compiled"; the sized programs, `compile-ladder/rung-model-sized-types/REPORT.md`, "The runs, before and after".

History blocks of the range:

- Written by the gather: 2026-12-12 08:58Z · rewritten · from `explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung A's record.md: R-1063, R-1441, R-291, R-1202, R-290 and R-1177 fixed; R-1468 filed (cites [S6])

Report sections that the entry cites: [S7] `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "F-58's command, step by step"; [S8] `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "3. The APL program compiled"; [S9] `compile-ladder/rung-model-sized-types/REPORT.md`, "The runs, before and after".

## F-70, changed

- Size: at the base 630 characters; at the landing 889 characters; now 889 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-70 **The compiled checker checks a static argument written at a dotted method call against its parameter's bound.** It puts the written arguments into each bound and refuses a call whose argument misses one, "No such method". At a top-level function call it matches kinds only (R-470). Gated by `compiler_tests/MethodStaticArgsBoundNamesOther*`, which accept a dotted call whose written arguments meet their bounds. No test pins the refusal of an argument that misses its bound; a probe showed it (`compile-ladder/rung-checker-contexts/REPORT.md` section 6). Detail: `compile-ladder/rung-checker-contexts/REPORT.md` section 1.

Now:

- F-70 **The compiled checker checks a static argument written at a dotted method call against its parameter's bound.** It puts the written arguments into each bound and refuses a call whose argument misses one, "No such method". At a top-level function call it checks them too, and refuses 'Ill-formed call of n: The static argument String does not satisfy the corresponding bound Number.' (`compiler_tests/XXXStaticArgBoundTopLevelCall`), except a bound that names a static parameter that the call does not write (R-1465; F-503). Gated by `compiler_tests/MethodStaticArgsBoundNamesOther*`, which accept a dotted call whose written arguments meet their bounds. No test pins the refusal of an argument that misses its bound at a dotted call; a probe showed it (`compile-ladder/rung-checker-contexts/REPORT.md` section 6). Detail: `compile-ladder/rung-checker-contexts/REPORT.md` section 1.

History blocks of the range:

- Written by the gather: 2026-12-12 08:56Z · rewritten · from `explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung C's record.md: R-1436, R-1458 and R-470 fixed; R-1465 to R-1467 filed (cites [S10])

## F-83, changed

- Size: at the base 1568 characters; at the landing 1629 characters; now 1629 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-83 **The interpreter's library declares the trait `String` in `FortressLibrary`, and the string objects and their traits in `String.fss` and `FlatString.fss`.** `String.fss` holds `CatString` and `SubString` among others. String's api matches its component (F-286, the api's `abstract` members). `FlatString`'s api declares its component's header, `extends { String, DelegatedIndexed[\Char, ZZ32\] }`, and no `opr ||(a:FlatString, self)` (F-259, the `extends Any` rule and `String`'s `||` over `Any`). `String`'s `left` and `right` answer `Just(c)`: it builds P-53 (their result type `Maybe[\Char\]`). `FlatString.rangeContains` finds the character at any index of the range, and `CatString`'s `rangeContains` and `SubString`'s `IN` answer through it. A string's implicit strided subscript `[:b:c]`, as an array's or a list's, is completed by counting back from `b` in steps of `c`, not from the axis's left end (R-609, a library bug, with its example and repair); the expected failure `tests/XXXSubscriptImplicitStridedRange.fss` holds the specification's answer. Gated by `tests/StringPieces.fss`, which asserts `left` and `right`, and that `rangeContains` or `IN` answers `true` where the range holds a later occurrence of the character but not its first, in a `FlatString`, a `CatString` and a `SubString`. Detail: `compile-ladder/rung-string-slips/REPORT.md` sections 4 and 8; for `rangeContains`, `compile-ladder/rung-library-arrays-strings/REPORT.md` section 1, item 2; for `left` and `right`, `compile-ladder/rung-library-slips/REPORT.md` sections 1 and 6.

Now:

- F-83 **The interpreter's library declares the trait `String` in `FortressLibrary`, and the string objects and their traits in `String.fss` and `FlatString.fss`.** `String.fss` holds `CatString` and `SubString` among others. String's api matches its component (F-286, the api's `abstract` members). `FlatString`'s api declares its component's header, `extends { String, DelegatedIndexed[\Char, ZZ32\] }`, and no `opr ||(a:FlatString, self)` (F-259, the `extends Any` rule and `String`'s `||` over `Any`). `String`'s `left` and `right` answer `Just(c)`: it builds P-53 (their result type `Maybe[\Char\]`). `FlatString.rangeContains` finds the character at any index of the range, and `CatString`'s `rangeContains` and `SubString`'s `IN` answer through it. A string's implicit strided subscript `[:b:c]`, as an array's of rank 1 to 3 or a list's, is completed as `l:b:c` from the axis's left end, as the specification gives (`Library/RangeInternals.fss`, `leftCompleted`; `tests/SubscriptImplicitStridedRange.fss`). Gated by `tests/StringPieces.fss`, which asserts `left` and `right`, and that `rangeContains` or `IN` answers `true` where the range holds a later occurrence of the character but not its first, in a `FlatString`, a `CatString` and a `SubString`. Detail: `compile-ladder/rung-string-slips/REPORT.md` sections 4 and 8; for the implicit strided subscript, `compile-ladder/rung-library-grain-knob/REPORT.md`, "1. What changed and why"; for `rangeContains`, `compile-ladder/rung-library-arrays-strings/REPORT.md` section 1, item 2; for `left` and `right`, `compile-ladder/rung-library-slips/REPORT.md` sections 1 and 6.

History blocks of the range:

- Written by the gather: 2026-12-12 09:01Z · rewritten · from `explorations/compile-ladder/rung-library-grain-knob/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung G's record.md: the grain knob; R-609 and R-522 fixed; R-1474 filed (cites [S11])

Report sections that the entry cites: [S11] `compile-ladder/rung-library-grain-knob/REPORT.md`, "1. What changed and why".

## F-99, changed

- Size: at the base 771 characters; at the landing 980 characters; now 980 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-99 **The gate's thread count is pinned in the build file for the two suites, not in the calling shell.** `build.xml`'s `fastTrack` macro, which runs `testFast`, and its `systemShard` macro, which runs `testSystem`, set `FORTRESS_THREADS=4` (P-125). Without the pin, the suites would take the caller's count: half the CPUs if it is unset, or 1 under `env.sh` (F-203). `fastTrack` also pins `JAVA_FLAGS` to `-Xmx4g -Xss64m`, because a compiled test's run step takes its heap and stacks from it. With `JAVA_FLAGS` unset, a compiled test's run step (`bin/run`) gives its threads the JVM's default 1 MB stacks, too small at four threads for a deep recursion whose operands fork (R-640). Detail: `explorations/coordinator/process-engineering/build-efficiency.md` section 6.

Now:

- F-99 **The gate's thread count is pinned in the build file for the two suites, not in the calling shell.** `build.xml`'s `fastTrack` macro, which runs `testFast`, and its `systemShard` macro, which runs `testSystem`, set `FORTRESS_THREADS=4` (P-125). Without the pin, the suites would take the caller's count: half the CPUs if it is unset, or 1 under `env.sh` (F-203). `fastTrack` also pins `JAVA_FLAGS` to `-Xmx4g -Xss64m`, because a compiled test's run step takes its heap and stacks from it. With `JAVA_FLAGS` unset, a compiled test's run step (`bin/run`) gives its threads the JVM's default 1 MB stacks, which R-640's 1,000-deep forked recursion overflowed at four threads in 8 of 12 runs once, and at `76ef521a45` does not (12 of 12 pass, before and after the arm-in-line change). Detail: `explorations/coordinator/process-engineering/build-efficiency.md` section 6; R-640 at the base, `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "R-640, run once after the fix".

History blocks of the range:

- Written by the gather: 2026-12-12 09:03Z · rewritten · from `explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "R-640, run once after the fix" · by climb batch 41 gather: rung T's record.md: R-640 does not reproduce at the base (cites [S12])

Report sections that the entry cites: [S12] `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "R-640, run once after the fix".

## F-133, changed

- Size: at the base 1934 characters; at the landing 2266 characters; now 2266 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-133 **The one library's scalar ranges are over `ZZ32` alone, plain and strided, and a mapped range is indexed by `ZZ32`.** It builds P-77 (scalar ranges over `ZZ32` only). In the interpreter's library, a range that reaches `ZZ32`'s minimum or maximum has the right size and elements, with no overflow, unless it is strided and a difference of its bounds leaves `ZZ32`: under walk such a range raises `IntegerOverflow` at construction, though its elements fit (R-522). A strided range `a:b:c` is declared `Range[\ZZ32\]`, which is no generator, so the compiled checker refuses `seq(a:b:c)` (R-661, with its workaround); for that reason `SUFFIX_SUM` on a `ZZ32` array loops over `seq((0 # (|x| - 1)).reverse)`. Under walk, the full sequential ranges' `map` answers a `SimpleMappedSeqIndexed`, whose elements may be of any type, whose own `reverse` is a `SimpleMappedIndexed` over the range's reverse: `seq(0:6:2).map(fn x => x + 1).reverse.asString` prints `mapped(7,5,3,1)`. On the compiled path, the compiler library has no strided range (R-514), and its range `IN` and `=` are always `false` (R-479, R-481). When the compiled checker reads the one library, a `case` with no comparison operator, whose clauses' values are typed by a type variable bounded by a `Contains` type or by a union of them, never matches (R-480, the comparison by `=` where the specification gives ∈); over the compiler library the checker picks ∈. Gated by `tests/RangeZZ32RungJ.fss`, `tests/RangeBoundsRungO.fss`, `tests/SeqRangeTopRungO.fss` and `tests/RangeEmptyHashRungO.fss`; the mapped reverse by `tests/RangeDeclarations.fss`; `SUFFIX_SUM`'s values under walk by `tests/IntegerOrderNumerals.fss`. Detail: `compile-ladder/rung-ranges-zz32/REPORT.md` sections 4 and 10; for the mapped reverse, `compile-ladder/rung-library-arrays-strings/REPORT.md` section 1, item 3; for `SUFFIX_SUM`, `compile-ladder/rung-library-slips/REPORT.md` sections 1 and 6.

Now:

- F-133 **The one library's scalar ranges are over `ZZ32` alone, plain and strided, and a mapped range is indexed by `ZZ32`.** It builds P-77 (scalar ranges over `ZZ32` only). In the interpreter's library, a range that reaches `ZZ32`'s minimum or maximum has the right size and elements, with no overflow, strided ones included, where a difference of its bounds leaves `ZZ32` (`tests/StridedSpanWalk.fss`); such a strided range still raises `IntegerOverflow` under walk in `IN`, `indexOf`, `opr[]` and `indices` where an element's distance from the left end leaves `ZZ32`, and in a parallel reduction or loop at stride `MIN` (R-1474). A strided range `a:b:c` is declared `Range[\ZZ32\]`, which is no generator, so the compiled checker refuses `seq(a:b:c)` (R-661, with its workaround); for that reason `SUFFIX_SUM` on a `ZZ32` array loops over `seq((0 # (|x| - 1)).reverse)`. Under walk, the full sequential ranges' `map` answers a `SimpleMappedSeqIndexed`, whose elements may be of any type, whose own `reverse` is a `SimpleMappedIndexed` over the range's reverse: `seq(0:6:2).map(fn x => x + 1).reverse.asString` prints `mapped(7,5,3,1)`. On the compiled path, the compiler library has no strided range (R-514), and its range `IN` and `=` are always `false` (R-479, R-481). When the compiled checker reads the one library, a `case` with no comparison operator, whose clauses' values are typed by a type variable bounded by a `Contains` type or by a union of them, never matches (R-480, the comparison by `=` where the specification gives ∈); over the compiler library the checker picks ∈. Gated by `tests/RangeZZ32RungJ.fss`, `tests/RangeBoundsRungO.fss`, `tests/SeqRangeTopRungO.fss` and `tests/RangeEmptyHashRungO.fss`; the mapped reverse by `tests/RangeDeclarations.fss`; `SUFFIX_SUM`'s values under walk by `tests/IntegerOrderNumerals.fss`. Detail: `compile-ladder/rung-ranges-zz32/REPORT.md` sections 4 and 10; for the strided range's construction and R-1474, `compile-ladder/rung-library-grain-knob/REPORT.md`, "1. What changed and why", and `SKEPTIC.md` beside it, "The fixes"; for the mapped reverse, `compile-ladder/rung-library-arrays-strings/REPORT.md` section 1, item 3; for `SUFFIX_SUM`, `compile-ladder/rung-library-slips/REPORT.md` sections 1 and 6.

History blocks of the range:

- Written by the gather: 2026-12-12 09:01Z · rewritten · from `explorations/compile-ladder/rung-library-grain-knob/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung G's record.md: the grain knob; R-609 and R-522 fixed; R-1474 filed (cites [S11])

Report sections that the entry cites: [S11] `compile-ladder/rung-library-grain-knob/REPORT.md`, "1. What changed and why".

## F-135, changed

- Size: at the base 693 characters; at the landing 1702 characters; now 1702 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-135 **On the compiled path, a parallel task in a generic declaration is generic over its free static parameters.** These are the enclosing declaration's static parameters that the task uses. The code generator makes the task class generic over them, a template like a closure's class, which the class loader instantiates at the enclosing call's static arguments. So, in a generic method, the operands of an operator that the compiled path runs as parallel tasks, such as those of the concatenation `||`, run in such generic task classes. Walk makes no task classes. Gated by `compiler_tests/NatRtTask` and `NatRtMethBoth`. Detail: `compile-ladder/rung-generic-runtime/REPORT.md` section 1.

Now:

- F-135 **On the compiled path, a parallel task in a generic declaration is generic over its free static parameters.** These are the enclosing declaration's static parameters that the task uses. The code generator makes the task class generic over them, a template like a closure's class, which the class loader instantiates at the enclosing call's static arguments. So, in a generic method, the operands of an operator that the compiled path runs as parallel tasks, such as those of the concatenation `||`, run in such generic task classes. A task that uses none of them is a plain class, which the loader does not expand, so a template's class name written into its code keeps the template's static parameters. In a scratch tree, a scratch rule of the code generator wrote a cast to a closure's class into a forked arm of `Matrix.mul`'s closures, the plain task `FortressLibrary$task8`; the cast named the template `…fn@3324…⟦T,b0,b1,s0,s1,s2⟧` and failed at four threads with `ClassCastException` against the instance `…⟦…FRR64,b0,b1,16,16,16⟧`. Today's code reaches the closure from such an arm only through its arrow interface, which no instantiation renames, so nothing in the tree meets this; code that an arm calls must be named by a non-generic interface or sit in an expanded class. Seen in that rule's run; that such a task is a plain class is inferred from its name, not read in the code generator's source. Walk makes no task classes. Gated by `compiler_tests/NatRtTask` and `NatRtMethBoth`. Detail: `compile-ladder/rung-generic-runtime/REPORT.md` section 1; the plain task, `perf-probes/unboxing-slice2/REPORT.md`, "2. Where the plan met the code differently, and the step taken", item 4.

History blocks of the range:

- Written by record pass over the unboxing probes (Opus): 2026-12-12 05:57Z · rewritten · from `explorations/perf-probes/unboxing-slice2/REPORT.md`, "For FACTS" · commit `343fb1cc6` · by record pass over the unboxing probes (Opus): slice 2's hand-over 5, a limit of this entry's rule: a task that uses no static parameter is not expanded (cites [S13])

Report sections that the entry cites: [S14] `perf-probes/unboxing-slice2/REPORT.md`, "2. Where the plan met the code differently, and the step taken".

## F-240, changed

- Size: at the base 1100 characters; at the landing 976 characters; now 976 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 115 s and its distance stage 173 s at the last landed gate, climb batch 40b's.** The count table records no seconds, so its time is read from the file times of the gate's log. Those are the times of `checker-count/javac.txt` and `checker-count/run.txt`. The gate took over both stages from the review's repair, which ran them on `f3a61e53ab`, the landed code, one after the other, the distance stage first; the gate copied them into its paths with their file times, so nothing of the gate ran beside either. The distance table's `#seconds` row gives 173 s for its 14 components, 105 s of them for `FortressLibrary`. The stages ran on a 2.10 GHz Intel Xeon with 4 CPUs, as the table's `#machine` row gives. The distance stage started at a load of 0.40. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load and on a like host. Source: the file times of the gate's log, and `compile-ladder/climb-batch-40b/gate/distance.txt`. Detail, for how load lengthens a stage: `reviews/batch-16-review.md`, section 2.

Now:

- F-240 **The checker's count stage takes about 80 s and its distance stage 165 s at the last landed gate, climb batch 41's.** The count table records no seconds, so its time is read from the file times of the gate's log. Those are the times of `checker-count/javac.txt` and `checker-count/run.txt`, and nothing ran beside the count stage. The distance table's `#seconds` row gives 165 s for its 14 components, 102 s of them for `FortressLibrary`. The stages ran on a 2.30 GHz Intel Xeon with 4 CPUs, as the table's `#machine` row gives. The distance stage started at a load of 0.09, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load and on a like host. Source: the file times of the gate's log, and `compile-ladder/climb-batch-41/gate/distance.txt`. Detail, for how load lengthens a stage: `reviews/batch-16-review.md`, section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-12 10:43Z · rewritten · by climb batch 41 commit stage: the count stage's seconds from the file times of the gate's log, checker-count/javac.txt 10:34:48 to checker-count/run.txt 10:36:08, 80 s, written about 80 s (step 7's log written at 10:34:32, before the stage's start); the distance stage's from compile-ladder/climb-batch-41/gate/distance.txt, line 1 (14 components), line 13 (#seconds 165, FortressLibrary 102), line 14 (#machine 2.30GHz, load at start 0.09), the stage beside the first minutes of testFast, in place of climb batch 40b's sentence on stages taken over from a repair; the batch number in the title and the path

## F-250, changed

- Size: at the base 2869 characters; at the landing 2905 characters; now 2905 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-250 **Inside a declaration, the compiled checker reads a `where` clause's trait constraint `X extends B` as a bound of `X`.** A constraint on the declaration's own static parameter is added to that parameter's bound in the declaration's arrow, its function type, so a call is checked against it. So a method's condition on its trait's or object's static parameter bounds that parameter in the method's body (`compiler_tests/WhereBoundMethodChecker`), and a call that breaks a function's own constraint is refused (`compiler_tests/XXXWhereBoundFunctionCall`, which refuses `g("s")`). The overloading check reads such a constraint as a bound too, on the own static parameters of a function, a functional method or a method, but not on a trait's parameter or on a `where` clause's own variable (`OverloadingChecker.boundedStaticParameters`). So two overloads that differ only in their clauses over excluding traits are valid (`compiler_tests/WhereBoundOverloadCompiled`, and for an object's methods `WhereBoundMethodOverloadCompiledLink`); a declaration with the clause beside the same one without it is valid (`WhereBoundBesideUnboundedCompiled`); and `f[\T\](x: T): ZZ32 where { T extends A }` beside `f(x: B): ZZ32`, for unrelated `A` and `B`, is refused, 'Invalid overloading of f', as walk refuses it (F-27). Past the checker, such a pair stops the code generator where the two share a static parameter's name (R-1212), a compiled run of such a pair can die, as one of two generic declarations whose bounds differ does (R-537), and an object's two such methods fail to load (R-1389); so a test of such a pair asserts the checker's answer, not a run. The abstract-method check reads such a constraint on a method's own static parameter as a bound too (`AbstractMethodChecker.domainApart`, through `OverloadingChecker.boundedStaticParameters` in the companion object), so a method under a `where` bound implements an abstract method with the bound in its header and runs through the trait compiled (`compiler_tests/WhereBoundImplementsAbstract`); walk refuses that object at load (R-1395). A static argument written at a top-level call is not checked against that bound, so `g[\String\]("s")` is accepted (R-470). F-256 holds where the checker reads the constraints at a dotted call, at a type's use and at a `comprises` clause, with its other limits. Evidence: observed in the tests named, the pair beside a plain declaration in a run of the rung that built the overloading check. Detail: `compile-ladder/rung-library-distribute/REPORT.md` section 1; the abstract-method check, `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1395, the checker's half"; the overloading check, `compile-ladder/rung-checker-overloading-triage/REPORT.md`, "1. What changed and why", and the pair beside a plain declaration, its section "5. Programs run old against new".

Now:

- F-250 **Inside a declaration, the compiled checker reads a `where` clause's trait constraint `X extends B` as a bound of `X`.** A constraint on the declaration's own static parameter is added to that parameter's bound in the declaration's arrow, its function type, so a call is checked against it. So a method's condition on its trait's or object's static parameter bounds that parameter in the method's body (`compiler_tests/WhereBoundMethodChecker`), and a call that breaks a function's own constraint is refused (`compiler_tests/XXXWhereBoundFunctionCall`, which refuses `g("s")`). The overloading check reads such a constraint as a bound too, on the own static parameters of a function, a functional method or a method, but not on a trait's parameter or on a `where` clause's own variable (`OverloadingChecker.boundedStaticParameters`). So two overloads that differ only in their clauses over excluding traits are valid (`compiler_tests/WhereBoundOverloadCompiled`, and for an object's methods `WhereBoundMethodOverloadCompiledLink`); a declaration with the clause beside the same one without it is valid (`WhereBoundBesideUnboundedCompiled`); and `f[\T\](x: T): ZZ32 where { T extends A }` beside `f(x: B): ZZ32`, for unrelated `A` and `B`, is refused, 'Invalid overloading of f', as walk refuses it (F-27). Past the checker, such a pair stops the code generator where the two share a static parameter's name (R-1212), a compiled run of such a pair can die, as one of two generic declarations whose bounds differ does (R-537), and an object's two such methods fail to load (R-1389); so a test of such a pair asserts the checker's answer, not a run. The abstract-method check reads such a constraint on a method's own static parameter as a bound too (`AbstractMethodChecker.domainApart`, through `OverloadingChecker.boundedStaticParameters` in the companion object), so a method under a `where` bound implements an abstract method with the bound in its header and runs through the trait compiled (`compiler_tests/WhereBoundImplementsAbstract`); walk refuses that object at load (R-1395). A static argument written at a top-level call is checked against that bound, so `g[\String\]("s")` is refused (`compiler_tests/XXXStaticArgWhereTopLevelCall`). F-256 holds where the checker reads the constraints at a dotted call, at a type's use and at a `comprises` clause, with its other limits. Evidence: observed in the tests named, the pair beside a plain declaration in a run of the rung that built the overloading check. Detail: `compile-ladder/rung-library-distribute/REPORT.md` section 1; the abstract-method check, `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1395, the checker's half"; the overloading check, `compile-ladder/rung-checker-overloading-triage/REPORT.md`, "1. What changed and why", and the pair beside a plain declaration, its section "5. Programs run old against new".

History blocks of the range:

- Written by the gather: 2026-12-12 08:56Z · rewritten · from `explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung C's record.md: R-1436, R-1458 and R-470 fixed; R-1465 to R-1467 filed (cites [S10])

Report sections that the entry cites: [S15] `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1395, the checker's half"; [S16] `compile-ladder/rung-checker-overloading-triage/REPORT.md`, "1. What changed and why".

## F-256, changed

- Size: at the base 2273 characters; at the landing 2218 characters; now 2218 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-256 **The compiled checker checks a `where` clause's trait constraints where they apply.** At a dotted call, a candidate whose `where` clause constrains its trait's or object's static parameter is not applicable where the receiver's static argument breaks the constraint ('Method Holder[\String\].showIt is not applicable: its where clause requires String to extend Shows.'). If a function's or method's `where` clause has a trait constraint, the clause's `nat` and `int` variables become static parameters of its arrow, inferred at the call. So a constraint whose bound names such a variable is met where some value of it meets every constraint. When the type variables' solutions leave only size constraints, the solver tries once more to solve them. Both paths refuse a function's or method's type `where`-clause variable at name binding (R-1238), so this inference never reaches one. A trait's or object's own constraint is checked where its type is used, with the bound's message, also at a constructor call through the call's type. A type `where`-clause variable of a `comprises` clause is bounded by its binding and by the clause's constraints on it, where it is opened and in the check of an extender. In a bound that names the variable itself, as `E extends StandardTotalOrder[\E\]` does, the opened type stands for the variable. Not read: at a dotted call, a constraint on the trait's or object's static parameter whose bound names the method's own static parameters or `where`-clause variables; at a type's use, a constraint whose bound names a `where`-clause variable; and a static argument written at a top-level call (R-470). Walk runs a dotted call that breaks a method's condition (R-777), and under walk a `comprises` clause's `where`-clause variable captures a same-named static parameter in another declaration's bound (R-778). Tests: `compiler_tests/XXXWhereBoundDottedCallChecker`, `WhereVariableBoundCallChecker`, `XXXWhereConstraintTypeUseChecker`, `XXXWhereConstraintExtendsChecker`, `XXXComprisesWhereBoundExtenderChecker`, `OpenTypeWhereConstraintChecker`, `XXXComprisesWhereConstraintExtenderChecker`, `OpenTypeWhereSelfBoundChecker`. Detail: `compile-ladder/rung-checker-where-checks/REPORT.md`, sections 1 and 6, and `SKEPTIC.md` beside it.

Now:

- F-256 **The compiled checker checks a `where` clause's trait constraints where they apply.** At a dotted call, a candidate whose `where` clause constrains its trait's or object's static parameter is not applicable where the receiver's static argument breaks the constraint ('Method Holder[\String\].showIt is not applicable: its where clause requires String to extend Shows.'). If a function's or method's `where` clause has a trait constraint, the clause's `nat` and `int` variables become static parameters of its arrow, inferred at the call. So a constraint whose bound names such a variable is met where some value of it meets every constraint. When the type variables' solutions leave only size constraints, the solver tries once more to solve them. Both paths refuse a function's or method's type `where`-clause variable at name binding (R-1238), so this inference never reaches one. A trait's or object's own constraint is checked where its type is used, with the bound's message, also at a constructor call through the call's type. A type `where`-clause variable of a `comprises` clause is bounded by its binding and by the clause's constraints on it, where it is opened and in the check of an extender. In a bound that names the variable itself, as `E extends StandardTotalOrder[\E\]` does, the opened type stands for the variable. Not read: at a dotted call, a constraint on the trait's or object's static parameter whose bound names the method's own static parameters or `where`-clause variables; and at a type's use, a constraint whose bound names a `where`-clause variable. Walk runs a dotted call that breaks a method's condition (R-777), and under walk a `comprises` clause's `where`-clause variable captures a same-named static parameter in another declaration's bound (R-778). Tests: `compiler_tests/XXXWhereBoundDottedCallChecker`, `WhereVariableBoundCallChecker`, `XXXWhereConstraintTypeUseChecker`, `XXXWhereConstraintExtendsChecker`, `XXXComprisesWhereBoundExtenderChecker`, `OpenTypeWhereConstraintChecker`, `XXXComprisesWhereConstraintExtenderChecker`, `OpenTypeWhereSelfBoundChecker`. Detail: `compile-ladder/rung-checker-where-checks/REPORT.md`, sections 1 and 6, and `SKEPTIC.md` beside it.

History blocks of the range:

- Written by the gather: 2026-12-12 08:56Z · rewritten · from `explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung C's record.md: R-1436, R-1458 and R-470 fixed; R-1465 to R-1467 filed (cites [S10])

## F-291, changed

- Size: at the base 1258 characters; at the landing 1430 characters; now 1430 characters, over 600.
- Section now: "Execution model".

At the base:

- F-291 **With the bound `Any`, the compiled path compiles, loads and runs generics at tuple and arrow static arguments as it does with `extends Any` written.** `()` fails whatever the bound (R-339), and so does a generic operator whose one parameter has the type parameter's type, applied to a tuple (R-1056). Measured once: generic functions, objects and traits, dispatch to a generic arm and `typecase`, at a pair or an arrow, with the static argument written or inferred. The class loader made the same classes by name, and the program jars read the same under `javap`, as the same programs with `extends Any` written under the compile command's bound `Object`. So the switch to the bound `Any` costs the run time no work for these shapes. A generic dotted method with one tuple-typed parameter runs. Not run: the one library's own instantiations at tuples, tuples of three or more and nested ones, generic functional methods at a tuple, a native that receives a tuple. With `extends Object` written, they are refused, or pass unchecked where the static argument is written (R-470); the compile command's bound is `Any` (F-296). No gated test. Detail: `perf-probes/bound-any-compiled/REPORT.md`, "The shapes by setting" and "What the class loader makes".

Now:

- F-291 **With the bound `Any`, the compiled path compiles, loads and runs generics at tuple and arrow static arguments as it does with `extends Any` written.** `()` fails whatever the bound (R-339), and so does a generic operator whose one parameter has the type parameter's type, applied to a tuple (R-1056). Measured once: generic functions, objects and traits, dispatch to a generic arm and `typecase`, at a pair or an arrow, with the static argument written or inferred. The class loader made the same classes by name, and the program jars read the same under `javap`, as the same programs with `extends Any` written under the compile command's bound `Object`. So the switch to the bound `Any` costs the run time no work for these shapes. A generic dotted method with one tuple-typed parameter runs. Not run: the one library's own instantiations at tuples, tuples of three or more and nested ones, generic functional methods at a tuple, a native that receives a tuple. With `extends Object` written, they are refused, also where the static argument is written at a top-level or a dotted call; a bound that names a static parameter that the call does not write, as a generic functional method's bound naming its type's parameter, is not checked (R-1465); the compile command's bound is `Any` (F-296). No gated test. Detail: `perf-probes/bound-any-compiled/REPORT.md`, "The shapes by setting" and "What the class loader makes".

History blocks of the range:

- Written by the gather: 2026-12-12 08:56Z · rewritten · from `explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung C's record.md: R-1436, R-1458 and R-470 fixed; R-1465 to R-1467 filed (cites [S10])

Report sections that the entry cites: [S17] `perf-probes/bound-any-compiled/REPORT.md`, "The shapes by setting".

## F-302, changed

- Size: at the base 1288 characters; at the landing 2029 characters; now 2029 characters, over 600.
- Section now: "Execution model".

At the base:

- F-302 **C2 inlines a compiled loop's calls only down to a depth limit, and a temporary box whose constructor chain passes the limit is not removed.** At JDK 25's default `MaxInlineLevel=15` a frame at depth d inlines when d is at most 16. With the limit lowered to 8, a loop of two nested helper calls rose from 33 to 96 bytes per iteration, since its temporaries' chains no longer inlined. When the prelude declared its number types as traits, their `+` in F-11's hot loops reached `Object.<init>` under its result's box at depth 12, a top-level binding at 10, so an operator called from more than 4 further inlined frames kept its temporary boxes. Those chains passed through springboards: the box extended its trait's springboard, and a springboard extends the springboard of its trait's first `extends` entry (`CodeGen.forTraitDecl`). The prelude's box is now the class of its value object, over the payload class `FZZ32`, which extends `FValue` and no springboard (`compiler/runtimeValues/FZZ32.java`; F-388), so its constructor chain no longer follows the type's `extends` entries. The depth of the value-object form is not measured. Observed once, on the probe and under the conditions that F-11 gives for the boxes. Detail: `perf-probes/helper-calls/REPORT.md` sections 3 and 4.

Now:

- F-302 **C2 inlines a compiled loop's calls only within a depth limit and a size limit, and a temporary box made beyond either is not removed.** At JDK 25's default `MaxInlineLevel=15` a frame at depth d inlines when d is at most 16. With the limit lowered to 8, a loop of two nested helper calls rose from 33 to 96 bytes per iteration, since its temporaries' chains no longer inlined. When the prelude declared its number types as traits, their `+` in F-11's hot loops reached `Object.<init>` under its result's box at depth 12, a top-level binding at 10, so an operator called from more than 4 further inlined frames kept its temporary boxes. Those chains passed through springboards: the box extended its trait's springboard, and a springboard extends the springboard of its trait's first `extends` entry (`CodeGen.forTraitDecl`). The prelude's box is now the class of its value object, over the payload class `FZZ32`, which extends `FValue` and no springboard (`compiler/runtimeValues/FZZ32.java`; F-388), so its constructor chain no longer follows the type's `extends` entries. The depth of the value-object form is not measured. A hot callee inlines only if its bytecode is at most `FreqInlineSize`, 325 bytes on JDK 25: at `T := RR64` the library's generic `+` and juxtaposition compile to dispatching functions, an `instanceof` chain over the number types and the array traits that ends in `RR64`'s own operator, of 783 and 374 bytes, which C2 refuses ("failed to inline: callee is too large"), so each of their results is a box (F-501, the boxes C2 leaves in microGPT's step). The depth limit observed once, on the probe and under the conditions that F-11 gives for the boxes; the size limit observed in `-XX:+PrintInlining` of one run of C4's compiled step on a scratch tree, with `javap` of the expanded classes and `-XX:+PrintFlagsFinal`. Detail: `perf-probes/helper-calls/REPORT.md` sections 3 and 4; the size limit, `perf-probes/unboxing-sliceH/REPORT.md`, "7. The time's parts, and why the arithmetic rule gains".

History blocks of the range:

- Written by record pass over the unboxing probes (Opus): 2026-12-12 05:57Z · rewritten · from `explorations/perf-probes/unboxing-sliceH/REPORT.md`, "For FACTS" · commit `f4b461109` · by record pass over the unboxing probes (Opus): slice H's hand-over 2, its mechanism: a second limit of C2's inlining that leaves boxes, so the title names both limits (cites [S1])

Report sections that the entry cites: [S18] `perf-probes/unboxing-sliceH/REPORT.md`, "7. The time's parts, and why the arithmetic rule gains".

## F-333, changed

- Size: at the base 2522 characters; at the landing 2661 characters; now 2661 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-333 **The one library's arrays hold their elements in a Java-backed store in a field, which walk answers with its own `AtomicArray`.** `NativeArray` is a plain component: `PrimitiveArray` and `PrimImmutableArray` hold a `JavaArrayStore` of `FortressLibrary` in the field `mem` and read through `cast[\T\]`, and `PrimImmutableRR64Array` holds a `JavaRR64ArrayStore`. `PrimImmutableRR64Array` is in the api, and no factory chooses it (P-84, arrays stored unboxed; P-85, the array design's open questions). The stores' 7 bindings name `nativeHelpers/arrayOps` over the compiled `FortressArrayStore`, an `Object[]`, and `FortressRR64ArrayStore`, a `double[]`; NamingCzar's walk-world table reads the two classes as the two traits. Every array that the one library's factories make, a `Vector`, `Matrix`, `Array1`, `Array2` or `Array3` at any element type, holds its elements in one `PrimitiveArray`: the `mem` field of `__DefaultVector`, `__DefaultMatrix`, `__DefaultArray2` or `__DefaultArray3`, or `array1`'s last arm bare (`Library/FortressLibrary.fss:2819`, `:3043`, `:3217`, `:3479`, `:2866`). So `PrimitiveArray`'s field chooses the store of every array, below the factories, with no change to the code generator or the class loader: a probe's scratch patch gave every `RR64` array of C4 and C5 a `double[]` store there, with the quick checks' values unchanged (`perf-probes/unboxed-store/REPORT.md`, sections 2 and 3, and the step's times with it, section 4). Walk's loader answers each `arrayOps` name with `ArrayOps$<name>` over `FortressBuiltin`'s private `JavaArrayStoreObject`, an `AtomicArray`, and `JavaRR64ArrayStoreObject`, a `double[]`, and refuses a name with no operation at load. A second initialisation of an element is ignored in both arrays, by walk's store and by `FortressArrayStore` (R-466); the two RR64 stores write it and answer `true`, as `PrimImmutableRR64Array`'s glue did. Walk's former glue classes of the three arrays, `interpreter/glue/prim/PrimitiveArray.java`, `PrimImmutableArray.java` and `PrimImmutableRR64Array.java`, stay in the tree, and no file names them, a worker's choice (`rung-array-store/REPORT.md`, "Decisions", item 9); the reader's and the writer's glue classes stay too. Tests: `tests/ArrayStoreWalk`, `ArrayStoreRR64Walk`, `ArrayInitOnceWalk`, `ArrayOpsMisspeltWalk`, `compiler/runtimeValues/ArrayStoreJUTest`. Detail: `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; where the elements live, `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

Now:

- F-333 **The one library's arrays hold their elements in a Java-backed store in a field, which walk answers with its own `AtomicArray`.** `NativeArray` is a plain component: `PrimitiveArray` and `PrimImmutableArray` hold a `JavaArrayStore` of `FortressLibrary` in the field `mem` and read through `cast[\T\]`, and `PrimImmutableRR64Array` holds a `JavaRR64ArrayStore`. `PrimImmutableRR64Array` is in the api, and no factory chooses it (P-84, arrays stored unboxed; P-85, the array design's open questions). The stores' 7 bindings name `nativeHelpers/arrayOps` over the compiled `FortressArrayStore`, an `Object[]`, and `FortressRR64ArrayStore`, a `double[]`; NamingCzar's walk-world table reads the two classes as the two traits. Every array that the one library's factories make, a `Vector`, `Matrix`, `Array1`, `Array2` or `Array3` at any element type, holds its elements in one `PrimitiveArray`: the `mem` field of `__DefaultVector`, `__DefaultMatrix`, `__DefaultArray2` or `__DefaultArray3`, or `array1`'s last arm bare (`Library/FortressLibrary.fss:2819`, `:3043`, `:3250`, `:3512`, `:2866`). So `PrimitiveArray`'s field chooses the store of every array, below the factories, with no change to the code generator or the class loader: a probe's scratch patch gave every `RR64` array of C4 and C5 a `double[]` store there, with the quick checks' values unchanged (`perf-probes/unboxed-store/REPORT.md`, sections 2 and 3). The class loader can instead give the instance a `double[]` field, and neither way makes microGPT's step faster while its reads return boxes (F-497, the `double[]` stores' speed). Walk's loader answers each `arrayOps` name with `ArrayOps$<name>` over `FortressBuiltin`'s private `JavaArrayStoreObject`, an `AtomicArray`, and `JavaRR64ArrayStoreObject`, a `double[]`, and refuses a name with no operation at load. A second initialisation of an element is ignored in both arrays, by walk's store and by `FortressArrayStore` (R-466); the two RR64 stores write it and answer `true`, as `PrimImmutableRR64Array`'s glue did. Walk's former glue classes of the three arrays, `interpreter/glue/prim/PrimitiveArray.java`, `PrimImmutableArray.java` and `PrimImmutableRR64Array.java`, stay in the tree, and no file names them, a worker's choice (`rung-array-store/REPORT.md`, "Decisions", item 9); the reader's and the writer's glue classes stay too. Tests: `tests/ArrayStoreWalk`, `ArrayStoreRR64Walk`, `ArrayInitOnceWalk`, `ArrayOpsMisspeltWalk`, `compiler/runtimeValues/ArrayStoreJUTest`. Detail: `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; where the elements live, `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

History blocks of the range:

- Written by record pass over the unboxing probes (Opus): 2026-12-12 05:57Z · rewritten · from `explorations/perf-probes/unboxing-slice3/REPORT.md`, "For FACTS" · commit `f77900173` · by record pass over the unboxing probes (Opus): the second way to a `double[]` store, the loader's, and the speed of both, by a pointer in place of the store report's section 4 (cites [S3])
- Written by the gather: 2026-12-12 09:13Z · rewritten · by climb batch 41 gather: citations :3217 and :3479 re-mapped: rung G's hunks above them in Library/FortressLibrary.fss (:3122 +8, :3143 +21, :3145 and :3171 +2 each), read in git diff -U0 76ef521a45 HEAD

Report sections that the entry cites: [S19] `rung-array-store/REPORT.md`, "Decisions"; [S20] `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; [S21] `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

## F-350, changed

- Size: at the base 4334 characters; at the landing 5208 characters; now 5208 characters, over 600.
- Section now: "Execution model".

At the base:

- F-350 **Each path forks parallel work by a rule of its own: the arms of a parallel `do`, the elements of a tuple, the operands of an operator, the arguments of a call and the blocks of a split range.** Walk starts a task for a tuple's elements, an operator's operands and a call's arguments only where `TupleTask.worthSpawning` judges it worth it, and makes every block of a `do … also do … end` a task, with no such check (`Evaluator.forDo`, by `TupleTask.invokeAll`). Compiled, a tuple's elements, an operator's operands and a call's arguments fork only where `ParallelismAnalyzer` marks them (for a function call and a dotted method call, the argument tuple: `CodeGen.evalArg`), and every group, a `do`'s arms among them, goes through one method, `CodeGen.genParallelExprs`, which offers each arm after the first to `BaseTask.forkIfProfitable` and joins every arm that it forked before an exception leaves the group. The exception that leaves is that of the first arm, in the arms' order, that threw; when an exception leaves, an arm not yet forked is not run, and where a `VirtualMachineError` leaves, the arms that this thread forked and that have not started are taken back and not run, and the rest are joined (`BaseTask.unforkIfNotStarted`; `compiler_tests/GroupJoinsOnJvmErrorCompiled`). The analyzer marks no call written in the prelude's files, so the prelude's reductions run in sequence (R-982); it marks a tuple, an operator's operands or an argument tuple where two or more elements are calls that it counts, and it counts a call where its function does work: runs a `while` or `for` loop, a reduction or a comprehension, or calls a function of the component that does, recursion included, wherever in the component it is declared (`compiler/codegen/ForkByWorkJUTest`). A function whose only work is a call of another component's function does not count, since the analyzer reads only its own component's functions: read in the code (`ParallelismAnalyzer`), and no test runs such a call. A `for` loop over a range without `seq` runs by splitting the range into `do … also do … end` blocks. The one library, which walk runs, splits a parallel `ZZ32` range only where it holds more than `grainSize`, 16, elements, and splits a range with a stride down to single elements (`Library/RangeInternals.fss`). Compiled, the first block runs in place, and each other block forks only where `BaseTask.forkIfProfitable` judges it worth it; the compiler prelude's `parloop` splits a range until a block holds at most `FORTRESS_LOOP_CHUNK` + 1 elements, a value read at run time, 1 by default, and the prelude's reductions and comprehensions split it to single elements whatever that value (`Library/CompilerLibrary.fss:357-396`, `runtimeSystem/FortressExecutable.java:53-57`; read in the code, no run shows it). So compiled against the one library, a reduction over more than 16 elements splits into two halves, passed as a call's two arguments, which can fork, and an exception leaves no arm running. It builds P-175: a call's arguments fork, and the range stops its split at a grain. `FORTRESS_THREADS` sizes the pool of worker threads. By reading, not run: microGPT's vectors are 16, 16, 4 and 4 wide (`explorations/run-c4/src/MicroGptFlat.fss`), so a reduction over one of these vectors forks nothing on either path (the matrix product splits further: F-356). Compiled, a group makes a task object for each arm after the first, forked or not, so a split makes them also at one thread (their share of microGPT's step: F-489, the compiled step's split). Walk's forks are read in the code (`interpreter/evaluator/Evaluator.java`, `forDo`). Tests: `compiler_tests/AlsoArmThrowsJoinsCompiled`, `CallArgumentsForkCompiled`, `tests/ParRangeGrainWalk`. Detail: `compile-ladder/rung-forked-arguments/REPORT.md`, "What changed and why" and "Points to report reached"; the joins on a JVM error and the count by work, `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why", and the count of a `for` loop and a reduction, its `SKEPTIC.md`, "The fix and the corrections", item 1; the model's widths against the grain: `reviews/batch-30-review.md`, "2. The three forks that landed at a default"; the prelude's chunk, `compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "1.1 On microGPT's path, in order of need".

Now:

- F-350 **Each path forks parallel work by a rule of its own: the arms of a parallel `do`, the elements of a tuple, the operands of an operator, the arguments of a call and the blocks of a split range.** Walk starts a task for a tuple's elements, an operator's operands and a call's arguments only where `TupleTask.worthSpawning` judges it worth it, and makes every block of a `do … also do … end` a task, with no such check (`Evaluator.forDo`, by `TupleTask.invokeAll`). Compiled, a tuple's elements, an operator's operands and a call's arguments fork only where `ParallelismAnalyzer` marks them (for a function call and a dotted method call, the argument tuple: `CodeGen.evalArg`), and every group, a `do`'s arms among them, goes through one method, `CodeGen.genParallelExprs`, which asks `BaseTask.armInLine()` for each arm after the first that holds no `try`, `label` or `atomic`, offers to `BaseTask.forkIfProfitable` the task of an arm that may fork, runs any other in line at its join, and joins every arm that it forked before an exception leaves the group (F-507, the arms run in line). The exception that leaves is that of the first arm, in the arms' order, that threw; when an exception leaves, an arm not yet forked is not run, and where a `VirtualMachineError` leaves, the arms that this thread forked and that have not started are taken back and not run, and the rest are joined (`BaseTask.unforkIfNotStarted`; `compiler_tests/GroupJoinsOnJvmErrorCompiled`). The analyzer marks no call written in the prelude's files, so the prelude's reductions run in sequence (R-982); it marks a tuple, an operator's operands or an argument tuple where two or more elements are calls that it counts, and it counts a call where its function does work: runs a `while` or `for` loop, a reduction or a comprehension, or calls a function of the component that does, recursion included, wherever in the component it is declared (`compiler/codegen/ForkByWorkJUTest`). A function whose only work is a call of another component's function does not count, since the analyzer reads only its own component's functions: read in the code (`ParallelismAnalyzer`), and no test runs such a call. A `for` loop over a range without `seq` runs by splitting the range into `do … also do … end` blocks. The one library, which walk runs, splits a parallel `ZZ32` range, strided or not, only where it holds more than `grainSize` elements, the run time's knob `FORTRESS_LOOP_CHUNK`, 16 where unset (`Library/RangeInternals.fss:21`; F-506, the grain knob). Compiled, the first block runs in place, and each other block forks only where `BaseTask.forkIfProfitable` judges it worth it; the compiler prelude's `parloop` splits a range until a block holds at most `FORTRESS_LOOP_CHUNK` + 1 elements, a value read at run time, 16 by default (`runtimeSystem/LoopChunk.java`), and the prelude's reductions and comprehensions split it to single elements whatever that value (`Library/CompilerLibrary.fss:357-396`, read in the code, no run shows it). So compiled against the one library, a reduction over more than the knob's elements splits into two halves, passed as a call's two arguments, which can fork, and an exception leaves no arm running. It builds P-175: a call's arguments fork, and the range stops its split at a grain. `FORTRESS_THREADS` sizes the pool of worker threads. By reading, not run: microGPT's vectors are 16, 16, 4 and 4 wide (`explorations/run-c4/src/MicroGptFlat.fss`), so a reduction over one of these vectors forks nothing on either path (the matrix product stops at blocks of at most the knob in each dimension: F-506). Compiled, a group makes a task object only for an arm after the first that may fork or that holds a `try`, `label` or `atomic`, so at one thread a split makes none for its arms (their share of microGPT's step before this: F-489, the compiled step's split). Walk's forks are read in the code (`interpreter/evaluator/Evaluator.java`, `forDo`). Each place where walk forks, or judges a task not worth it and runs two or more elements in sequence, numbers a child in the tasks' pedigree (`interpreter/evaluator/tasks/BaseTask.java:77`, `Evaluator.java:357-371`; `tests/DrandomScheduleFreeWalk`), so the two paths' trees of tasks, and their draws, differ (F-505, walk's pedigree). Tests: `compiler_tests/AlsoArmThrowsJoinsCompiled`, `CallArgumentsForkCompiled`, `tests/ParRangeGrainWalk`, `tests/DrandomScheduleFreeWalk`. Detail: `compile-ladder/rung-forked-arguments/REPORT.md`, "What changed and why" and "Points to report reached"; the joins on a JVM error and the count by work, `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why", and the count of a `for` loop and a reduction, its `SKEPTIC.md`, "The fix and the corrections", item 1; the model's widths against the grain: `reviews/batch-30-review.md`, "2. The three forks that landed at a default"; the prelude's chunk, `compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "1.1 On microGPT's path, in order of need"; walk's pedigree, `compile-ladder/rung-library-prelude-designs/REPORT.md`, "What changed and why"; the arms in line, `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-12 09:00Z · rewritten · from `explorations/compile-ladder/rung-library-prelude-designs/REPORT.md`, "What changed and why" · by climb batch 41 gather: rung P's record.md: walk numbers a child in the pedigree at each fork or sequential run of two or more (cites [S22])
- Written by the gather: 2026-12-12 09:01Z · rewritten · from `explorations/compile-ladder/rung-library-grain-knob/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung G's record.md: the grain knob; R-609 and R-522 fixed; R-1474 filed (cites [S11])
- Written by the gather: 2026-12-12 09:03Z · rewritten · from `explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "What changed and why" · by climb batch 41 gather: rung T's record.md: a later arm runs in line where it would not fork (cites [S23])

Report sections that the entry cites: [S24] `compile-ladder/rung-forked-arguments/REPORT.md`, "What changed and why"; [S25] `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why"; [S26] `SKEPTIC.md`, "The fix and the corrections"; [S27] `reviews/batch-30-review.md`, "2. The three forks that landed at a default"; [S28] `compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "1.1 On microGPT's path, in order of need"; [S22] `compile-ladder/rung-library-prelude-designs/REPORT.md`, "What changed and why"; [S23] `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "What changed and why".

## F-354, changed

- Size: at the base 2846 characters; at the landing 2846 characters; now 2846 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-354 **Two cold compiles of one source by one build of the compiler give the same class files.** This holds under the default identity hashes and under `-XX:hashCode=0`: the code generator writes a dispatch method's tests, a trait's forwarders and a component class's closure-table fields in one order (`compiler/codegen/DispatchOrderJUTest`, `ForwarderOrderJUTest`, `ClosureTableOrderJUTest`: by name, then line and column), a type's narrowing bridges within a name and a generic call's finder where two declarations give its schema by place, and a dispatch method's inference of a static parameter by the parameters' order (`NarrowingBridgeOrderJUTest`, `GenericFinderOrderJUTest`, `DispatchInferenceOrderJUTest`). Before these orders were fixed (R-996), the prelude's jars of two builds of different code differed in 32 of 590 classes (probe Y); since the fix, no run has compared two builds, so the tests, not a comparison of jars, are the check that a change of the compiler left the compiled code as it was. The choice a later worker would get wrong: a loop over a set of `Functional`s, of triples holding them or of `TypeStructure`s iterates in identity-hash order; sort it before it writes bytes. The place order compares absolute file names (`PLACE_ORDER`, `compiler/codegen/CodeGen.java:1361-1369`), so where a program's declaration meets the library's, the bridges and finders ordered by place follow where the program sits on disk: read in the code, and no run shows it. Two closure-table declarations of one name, line and column keep the order of the sets that hold them; only an orphaned functional method, cloned from another file's trait for an `opr` parameter, could make such a pair: read in the code, and no run shows it. A dispatch method tests two arms that neither is more specific than the other in one order, by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name), so where the checker accepts a pair that breaks the rules of overloading, as R-918's, the method that runs does not vary between builds (read in the code). Evidence: measured once, two cold compiles by the build of `5b42143876`, one under each hash mode, of the prelude's `CompilerBuiltin` (241 classes) and of the one library's fourteen components (2,194 classes), with no class differing. Detail: `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; the two builds' jars, `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; the closure-table order and its tie, `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings".

Now:

- F-354 **Two cold compiles of one source by one build of the compiler give the same class files.** This holds under the default identity hashes and under `-XX:hashCode=0`: the code generator writes a dispatch method's tests, a trait's forwarders and a component class's closure-table fields in one order (`compiler/codegen/DispatchOrderJUTest`, `ForwarderOrderJUTest`, `ClosureTableOrderJUTest`: by name, then line and column), a type's narrowing bridges within a name and a generic call's finder where two declarations give its schema by place, and a dispatch method's inference of a static parameter by the parameters' order (`NarrowingBridgeOrderJUTest`, `GenericFinderOrderJUTest`, `DispatchInferenceOrderJUTest`). Before these orders were fixed (R-996), the prelude's jars of two builds of different code differed in 32 of 590 classes (probe Y); since the fix, no run has compared two builds, so the tests, not a comparison of jars, are the check that a change of the compiler left the compiled code as it was. The choice a later worker would get wrong: a loop over a set of `Functional`s, of triples holding them or of `TypeStructure`s iterates in identity-hash order; sort it before it writes bytes. The place order compares absolute file names (`PLACE_ORDER`, `compiler/codegen/CodeGen.java:1369-1377`), so where a program's declaration meets the library's, the bridges and finders ordered by place follow where the program sits on disk: read in the code, and no run shows it. Two closure-table declarations of one name, line and column keep the order of the sets that hold them; only an orphaned functional method, cloned from another file's trait for an `opr` parameter, could make such a pair: read in the code, and no run shows it. A dispatch method tests two arms that neither is more specific than the other in one order, by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name), so where the checker accepts a pair that breaks the rules of overloading, as R-918's, the method that runs does not vary between builds (read in the code). Evidence: measured once, two cold compiles by the build of `5b42143876`, one under each hash mode, of the prelude's `CompilerBuiltin` (241 classes) and of the one library's fourteen components (2,194 classes), with no class differing. Detail: `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; the two builds' jars, `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; the closure-table order and its tie, `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings".

History blocks of the range:

- Written by the gather: 2026-12-12 09:13Z · rewritten · by climb batch 41 gather: citation re-mapped: rungs K's and T's hunks above it in CodeGen.java (+8), read in git diff -U0 76ef521a45 HEAD

Report sections that the entry cites: [S29] `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; [S30] `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; [S31] `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; [S32] `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings".

## F-356, changed

- Size: at the base 1486 characters; at the landing 1603 characters; now 1603 characters, over 600.
- Section now: "Execution model".

At the base:

- F-356 **In the fork/join shape that the library and the compiled runtime give parallel work, a Java model of microGPT's step with unboxed arrays runs 19 to 80 times slower than plain loops at the library's grains.** With the matrix product stopped at blocks of 16, it runs 1.4 to 4.8 times slower. The library's range stops its split at 16 elements (the grain, by the curator's decision P-175: F-350), and its matrix product splits down to single elements (`Library/FortressLibrary.fss`, the matrix's `mul`). The model is the baseline of F-355 with its vocabulary on a `ForkJoinPool` and plain loops at the leaves, so its times are a floor for compiled Fortress with this structure. At the library's grains a step takes 19 to 32 times the plain step on one thread, 55 times on two and 80 on four. Threads gain only from a product of about 128 by 128 with blocks of 64, and a dot product only from about 260,000 elements with a grain of 1,024; the model's products are 16 by 16 to 64 by 16. So at microGPT's sizes the library's parallel shape costs time at any thread count, and the matrix product's missing grain is the largest part of the cost. The compiled step agrees in direction (F-489, the compiled step's split). Measured once on a shared machine of 4 CPUs; every configuration passes the checks. Commands: `java-baseline/run.sh steps`, `kernels` and `scale`. Detail: `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

Now:

- F-356 **In the fork/join shape that the library and the compiled runtime give parallel work, a Java model of microGPT's step with unboxed arrays runs 19 to 80 times slower than plain loops at the library's grains.** With the matrix product stopped at blocks of 16, it runs 1.4 to 4.8 times slower. The library's range stops its split at 16 elements (the grain, by the curator's decision P-175: F-350), and its matrix product, at the time of the measurement, split down to single elements; it now stops at blocks of at most the grain knob in each dimension (`Library/FortressLibrary.fss:3174`, `:3202`; F-506, the grain knob). The model is the baseline of F-355 with its vocabulary on a `ForkJoinPool` and plain loops at the leaves, so its times are a floor for compiled Fortress with this structure. At the library's grains a step takes 19 to 32 times the plain step on one thread, 55 times on two and 80 on four. Threads gain only from a product of about 128 by 128 with blocks of 64, and a dot product only from about 260,000 elements with a grain of 1,024; the model's products are 16 by 16 to 64 by 16. So at microGPT's sizes the library's parallel shape costs time at any thread count, and the matrix product's missing grain is the largest part of the cost. The compiled step agrees in direction (F-489, the compiled step's split). Measured once on a shared machine of 4 CPUs; every configuration passes the checks. Commands: `java-baseline/run.sh steps`, `kernels` and `scale`. Detail: `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

History blocks of the range:

- Written by the gather: 2026-12-12 09:01Z · rewritten · from `explorations/compile-ladder/rung-library-grain-knob/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung G's record.md: the grain knob; R-609 and R-522 fixed; R-1474 filed (cites [S11])

Report sections that the entry cites: [S33] `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

## F-358, changed

- Size: at the base 1955 characters; at the landing 2039 characters; now 2039 characters, over 600.
- Section now: "Execution model".

At the base:

- F-358 **A compiled loop over two `Array1` of 1,000 `RR64` against the one library, in a scratch tree, ran about 45 times faster than under walk and of the order of 100 times slower than the same loop in Java.** The scratch tree switched the compiled path onto the one library by hand, before `main` had its selector. The loop is `s += a[i] b[i]`, 5 million iterations in the program's own `seq` loop: 1.4 s compiled as a process and 39.8 s under walk, about 0.8 s and 36 s without a one-line program's time. The Java loop over `double[]` takes 7.5 ms in a cold JVM and 4.4 ms warm. Each is one run, made by hand; the Fortress and the Java ran in different sessions at different loads, the JIT's warm-up is inside the compiled 0.8 s, and the verifier was off. It is an order of magnitude and no more. Boxing does not explain that distance: Java models put boxed elements at 6 to 7 times `double[]` on a dot or matrix product (F-11), which leaves a factor of 15 or more to the rest (inferred). No share of this loop was measured. Its other costs, read in its bytecode, are the read through the store's wrapper with its checks and its `cast`, the range's closure for each iteration, and the transaction check and the box on the accumulator, which the loop's closure captures (F-460, the compiled local's check; F-12, the same costs in a scalar loop). The transaction check's cost was measured in other compiled loops (F-460, the compiled local's check) and in microGPT's step (F-489, the compiled step's split). It says nothing about microGPT's kernels: no matrix, no library reduction and no parallel loop ran. A loop of this shape, over 1,000 elements, runs on `main`, untimed (`one_library_tests/OneLibraryDot.test`). Detail: `compile-ladder/plan-31/probes/switch-rehearsal.md`, "5. One timing"; `reviews/plan-review-2026-11-10.md`, "7.3 What the first compiled timing says, and what it cannot say"; `java-baseline/REPORT.md`, "7. The rehearsal's loop".

Now:

- F-358 **A compiled loop over two `Array1` of 1,000 `RR64` against the one library, in a scratch tree, ran about 45 times faster than under walk and of the order of 100 times slower than the same loop in Java.** The scratch tree switched the compiled path onto the one library by hand, before `main` had its selector. The loop is `s += a[i] b[i]`, 5 million iterations in the program's own `seq` loop: 1.4 s compiled as a process and 39.8 s under walk, about 0.8 s and 36 s without a one-line program's time. The Java loop over `double[]` takes 7.5 ms in a cold JVM and 4.4 ms warm. Each is one run, made by hand; the Fortress and the Java ran in different sessions at different loads, the JIT's warm-up is inside the compiled 0.8 s, and the verifier was off. It is an order of magnitude and no more. Boxing does not explain that distance: Java models put boxed elements at 6 to 7 times `double[]` on a dot or matrix product (F-11), which leaves a factor of 15 or more to the rest (inferred). No share of this loop was measured. Its other costs, read in its bytecode, are the read through the store's wrapper with its checks and its `cast`, the range's closure for each iteration, and the transaction check and the box on the accumulator, which the loop's closure captures (F-460, the compiled local's check; F-12, the same costs in a scalar loop). The transaction check's cost was measured in other compiled loops (F-460, the compiled local's check) and in microGPT's step (F-489, the compiled step's split), and with the store's volatile access in microGPT's step on a scratch floor (F-498). It says nothing about microGPT's kernels: no matrix, no library reduction and no parallel loop ran. A loop of this shape, over 1,000 elements, runs on `main`, untimed (`one_library_tests/OneLibraryDot.test`). Detail: `compile-ladder/plan-31/probes/switch-rehearsal.md`, "5. One timing"; `reviews/plan-review-2026-11-10.md`, "7.3 What the first compiled timing says, and what it cannot say"; `java-baseline/REPORT.md`, "7. The rehearsal's loop".

History blocks of the range:

- Written by record pass over the unboxing probes (Opus): 2026-12-12 05:57Z · rewritten · from `explorations/perf-probes/unboxing-slice3/REPORT.md`, "For FACTS" · commit `f77900173` · by record pass over the unboxing probes (Opus): a pointer to the measured cost of the store's checks, which this loop also pays (cites [S3])

Report sections that the entry cites: [S34] `compile-ladder/plan-31/probes/switch-rehearsal.md`, "5. One timing"; [S35] `reviews/plan-review-2026-11-10.md`, "7.3 What the first compiled timing says, and what it cannot say"; [S36] `java-baseline/REPORT.md`, "7. The rehearsal's loop".

## F-433, changed

- Size: at the base 3669 characters; at the landing 3792 characters; now 3792 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-433 **A call that writes static arguments reaches only the declarations of its name whose static parameters take those arguments, by their number and kinds, and under walk by their bounds, at a dotted call, and at a top-level call where two instances have equal domains.** So a plain declaration of the name is no candidate for it. The compiled checker types such a call so, of a function and of a dotted method (`scala_src/typechecker/impls/Functionals.scala`, its filter of the overloadings at written static arguments), and walk runs a top-level and a dotted call so (`interpreter/evaluator/values/OverloadedFunction.java`, its factory of instances; `DottedMethodApplication.genericOverloadsAt`; `tests/DottedStaticArgsPlainBesideGenericWalk.fss`): beside `f(x: ZZ32): String` and `f[\T\](x: T)`, `f[\ZZ32\](n)` is typed, and under walk run, at the generic instance. Under walk a dotted call leaves out each generic method whose bounds the written arguments break, runs, of two instances equal in domain, the one whose declaration lies strictly inside the other's, and refuses a single generic method whose bound they break, 'a bound is not met' (`DottedMethodApplication.boundsHold`; `tests/GenericMethodWrittenBoundsWalk`, `GenericMethodWrittenBoundBrokenWalk`). The overloading chapter assumes that the static arguments that a call writes have been substituted for the static parameters of the declarations that they instantiate (`Specification/basic/overloading.tex:149-151`), so a declaration without static parameters has no parameter for them to fill. Departures: the compiled run time runs the plain declaration, at a top-level and at a dotted call, where its checker typed the generic instance (R-1257; `compiler_tests/XXXStaticArgsPlainBesideGenericCompiled`, `XXXDottedStaticArgsPlainBesideGenericCompiled`); walk runs the plain functional method at a call of a functional method that writes static arguments (R-1290); walk's dotted call does not read a method's own `where` clause there (R-1313); and a walk top-level call that writes a static argument reads the declarations' bounds only between instances of equal domain, choosing the instance whose bounds they meet, else the one declared inside the other (`OverloadedFunction.Factory.make`, `boundsHold`, `declaredStrictlyInside`; `tests/GenericWrittenBoundsTopLevelWalk.fss`), and runs a lone declaration's instance outside its bound, as `g[\Boolean\](true)` for `g[\T extends String\](x: T)` (R-470); the library relies on that at a tuple type (`Library/Set.fss:86`, `:110`): `tests/ReflectTest.fss:175` writes `(String,Type)` for `BIG {}`'s `T extends StandardTotalOrder[\T\]`, a bound that no tuple type meets (`Specification/basic/types-vals-vars.tex:327-340`). Limits: run with one plain and one generic declaration at a type argument only; not with a `nat` argument, with generic declarations of several kinds beside a plain one, or under `FORTRESS_LIBRARY=one`. Evidence, observed in runs at `0920e46a3b`: compiled, `s: String = f[\ZZ32\](n)` beside `f[\T\](x: T): Any` is refused, 'Right-hand side has type Any', as is the same binding of `Ob.m[\ZZ32\](n)`; walk prints 'generic' at the top-level call; compiled, both forms print 'plain'; the specification read; walk's bounds observed in its tests. Detail: `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)" and "4. The programs and their output"; walk's bounds, `compile-ladder/rung-walk-overloading-names/REPORT.md`, "4. R-1358's trace"; at a top-level call, `compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row", and its `SKEPTIC.md`, "Findings and fixes".

Now:

- F-433 **A call that writes static arguments reaches only the declarations of its name whose static parameters take those arguments, by their number and kinds, and under walk by their bounds, at a dotted call, and at a top-level call where two instances have equal domains.** So a plain declaration of the name is no candidate for it. The compiled checker types such a call so, of a function and of a dotted method (`scala_src/typechecker/impls/Functionals.scala`, its filter of the overloadings at written static arguments), and walk runs a top-level and a dotted call so (`interpreter/evaluator/values/OverloadedFunction.java`, its factory of instances; `DottedMethodApplication.genericOverloadsAt`; `tests/DottedStaticArgsPlainBesideGenericWalk.fss`): beside `f(x: ZZ32): String` and `f[\T\](x: T)`, `f[\ZZ32\](n)` is typed, and under walk run, at the generic instance. Under walk a dotted call leaves out each generic method whose bounds the written arguments break, runs, of two instances equal in domain, the one whose declaration lies strictly inside the other's, and refuses a single generic method whose bound they break, 'a bound is not met' (`DottedMethodApplication.boundsHold`; `tests/GenericMethodWrittenBoundsWalk`, `GenericMethodWrittenBoundBrokenWalk`). The overloading chapter assumes that the static arguments that a call writes have been substituted for the static parameters of the declarations that they instantiate (`Specification/basic/overloading.tex:149-151`), so a declaration without static parameters has no parameter for them to fill. Departures: the compiled run time runs the plain declaration, at a top-level and at a dotted call, where its checker typed the generic instance (R-1257; `compiler_tests/XXXStaticArgsPlainBesideGenericCompiled`, `XXXDottedStaticArgsPlainBesideGenericCompiled`); walk runs the plain functional method at a call of a functional method that writes static arguments (R-1290); walk's dotted call does not read a method's own `where` clause there (R-1313); and a walk top-level call that writes a static argument reads the declarations' bounds only between instances of equal domain, choosing the instance whose bounds they meet, else the one declared inside the other (`OverloadedFunction.Factory.make`, `boundsHold`, `declaredStrictlyInside`; `tests/GenericWrittenBoundsTopLevelWalk.fss`), and runs a lone declaration's instance outside its bound, as `g[\Boolean\](true)` for `g[\T extends String\](x: T)` (R-1467; the compiled checker refuses it, F-503); the library relies on that at a tuple type (`Library/Set.fss:86`, `:110`), and the compiled checker now refuses `Set.fss:86`'s `quicksort[\T\](a)` (R-1466): `tests/ReflectTest.fss:175` writes `(String,Type)` for `BIG {}`'s `T extends StandardTotalOrder[\T\]`, a bound that no tuple type meets (`Specification/basic/types-vals-vars.tex:327-340`). Limits: run with one plain and one generic declaration at a type argument only; not with a `nat` argument, with generic declarations of several kinds beside a plain one, or under `FORTRESS_LIBRARY=one`. Evidence, observed in runs at `0920e46a3b`: compiled, `s: String = f[\ZZ32\](n)` beside `f[\T\](x: T): Any` is refused, 'Right-hand side has type Any', as is the same binding of `Ob.m[\ZZ32\](n)`; walk prints 'generic' at the top-level call; compiled, both forms print 'plain'; the specification read; walk's bounds observed in its tests. Detail: `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)" and "4. The programs and their output"; walk's bounds, `compile-ladder/rung-walk-overloading-names/REPORT.md`, "4. R-1358's trace"; at a top-level call, `compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row", and its `SKEPTIC.md`, "Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-12-12 08:56Z · rewritten · from `explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung C's record.md: R-1436, R-1458 and R-470 fixed; R-1465 to R-1467 filed (cites [S10])

Report sections that the entry cites: [S37] `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)"; [S38] `compile-ladder/rung-walk-overloading-names/REPORT.md`, "4. R-1358's trace"; [S39] `compile-ladder/rung-walk-overloading-getters/REPORT.md`, "What changed and why, row by row"; [S40] `SKEPTIC.md`, "Findings and fixes".

## F-443, changed

- Size: at the base 4150 characters; at the landing 3403 characters; now 3403 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-443 **Against the one library, a program on the compiled path can die at run time, give another value, or be refused by the checker, where walk runs it.** A run dies at: `tests/ExportAlignedMembersWalk.fss`, with `java.lang.IndexOutOfBoundsException`, not traced (R-1442); `AnyList`'s `||` of two lists of different element types, where walk answers one list of both lists' elements (R-1430); `m[:] := n` on two matrices of one shape, whose bounds compare unequal compiled, 'Can't assign indexed with bounds ([0,1] BY [0,1]) to differently-sized subarray ([0,1] BY [0,1])' (R-1435; its cause, F-490, the dispatch through a later supertrait); a call of a generic type's generic functional method whose own static argument names one of the type's static parameters (R-1436; F-474, the generic functional method's call); and a generic function whose body is `cast[\T\](())`, whose class fails the JVM's verification as it loads (R-1459). Where an object reaches a trait's more specific overload through a supertrait not its first, a call that reaches the object at the wider declaration's method, a dotted call through the wider trait or a functional call from another component, runs the wider body and gives another value (R-1457; F-490). MicroGPT's three programs stop at such walls (F-491, the programs' compiled walls). A call that opens a value to its size has limits of its own (F-456, the compiled call at an opened size). The checker refuses: a `List`'s or a `PureList`'s open-range subscript `l[#]`, typed at `Indexed`'s (R-1273, R-1159), where a string's `s[2:]` runs, and a `List`'s range subscript `l[1#2]` (R-1283); a call of a generic type's generic functional method whose receiver's static argument names one of the method's own static parameters (R-1458; F-474); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); a numeral at a parameter whose trait type the numeral's default extends, as `AnyIntegral`, beside a declaration that a coercion reaches (R-1277; F-366, a numeral at a call); a call that leaves unfixed a type parameter whose bound names itself, as `emptyOf()`, which walk leaves open and runs, and which reading holds is the curator's to decide (R-1432). The checker accepts a numerals' array literal as a call's argument at a parameter of a wider element type, as `sumA([1 2 3])` for `sumA(a: RR64[3])`, and the code generator stops at the literal (R-1245). A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time; no program shows it (R-995). Before `main` had its `FORTRESS_LIBRARY=one` selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it; so a fix of one wall can expose another behind it. Evidence: observed in runs, at each row's reproducer where it has one, R-1430 and R-1432 at step 7 of climb batch 40's gate, R-1435 at decision D's probe `compile-ladder/plan-40/decision-d/probes/WholeAssign2D.fss` once R-1300 was fixed, and R-1442 in the compiled suite's run of climb batch 40b's rung N; R-1283 has none, and no program shows R-995; the rehearsal observed in its scratch tree. Detail: `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list", for the walls that the gate's step 7 met; R-1442, `compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "Suites, demos and the compiled suite"; R-1430 and R-1432, `compile-ladder/climb-batch-40/RECORD.md`, "The merged-diff review's corrections"; R-1457, `compile-ladder/plan-41/probes/r1435/REPORT.md`, "3. The cause, traced"; R-1436 and R-1458, `compile-ladder/plan-41/probes/r1436/REPORT.md`, "For FACTS"; R-1459, `perf-probes/unboxed-store/REPORT.md`, "6. Found on the way"; the rehearsal's walls, `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

Now:

- F-443 **Against the one library, a program on the compiled path can die at run time, give another value, or be refused by the checker, where walk runs it.** A run dies at: `tests/ExportAlignedMembersWalk.fss`, with `java.lang.IndexOutOfBoundsException`, not traced (R-1442); `AnyList`'s `||` of two lists of different element types, where walk answers one list of both lists' elements (R-1430); and a generic function whose body is `cast[\T\](())`, whose class fails the JVM's verification as it loads (R-1459). Where a subtrait declares a trait's generic dotted method again at a narrower parameter type, a call that reaches an object of the subtrait at the trait's type runs the trait's body and gives another value, whatever the order of the object's `extends` clause (R-1464; F-490, the dispatch through a later supertrait). The APL program stops at such walls (F-491, the programs' compiled walls). A call that opens a value to its size has limits of its own (F-456, the compiled call at an opened size). The checker refuses: a `List`'s or a `PureList`'s open-range subscript `l[#]`, typed at `Indexed`'s (R-1273, R-1159), where a string's `s[2:]` runs, and a `List`'s range subscript `l[1#2]` (R-1283); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); a numeral at a parameter whose trait type the numeral's default extends, as `AnyIntegral`, beside a declaration that a coercion reaches (R-1277; F-366, a numeral at a call); a call that leaves unfixed a type parameter whose bound names itself, as `emptyOf()`, which walk leaves open and runs, and which reading holds is the curator's to decide (R-1432). The checker accepts a numerals' array literal as a call's argument at a parameter of a wider element type, as `sumA([1 2 3])` for `sumA(a: RR64[3])`, and the code generator stops at the literal (R-1245). A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time; no program shows it (R-995). Before `main` had its `FORTRESS_LIBRARY=one` selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it; so a fix of one wall can expose another behind it. Evidence: observed in runs, at each row's reproducer where it has one, R-1430 and R-1432 at step 7 of climb batch 40's gate, and R-1442 in the compiled suite's run of climb batch 40b's rung N; R-1283 has none, and no program shows R-995; the rehearsal observed in its scratch tree. Detail: `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list", for the walls that the gate's step 7 met; R-1442, `compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "Suites, demos and the compiled suite"; R-1430 and R-1432, `compile-ladder/climb-batch-40/RECORD.md`, "The merged-diff review's corrections"; R-1464, `compile-ladder/rung-compiled-later-supertrait-dispatch/SKEPTIC.md`, "Findings and fixes"; R-1459, `perf-probes/unboxed-store/REPORT.md`, "6. Found on the way"; the rehearsal's walls, `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

History blocks of the range:

- Written by the gather: 2026-12-12 08:54Z · rewritten · from `explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/SKEPTIC.md`, "Findings and fixes" · by climb batch 41 gather: rung K: R-1435 and R-1457 fixed; R-1464 the case that stays (cites [S41])
- Written by the gather: 2026-12-12 08:56Z · rewritten · from `explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung C's record.md: R-1436, R-1458 and R-470 fixed; R-1465 to R-1467 filed (cites [S10])

Report sections that the entry cites: [S42] `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list"; [S43] `compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "Suites, demos and the compiled suite"; [S44] `compile-ladder/climb-batch-40/RECORD.md`, "The merged-diff review's corrections"; [S41] `compile-ladder/rung-compiled-later-supertrait-dispatch/SKEPTIC.md`, "Findings and fixes"; [S45] `perf-probes/unboxed-store/REPORT.md`, "6. Found on the way"; [S46] `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met".

## F-456, changed

- Size: at the base 2316 characters; at the landing 2729 characters; now 2729 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-456 **A compiled call that opens a value to its size instantiates the called function when the call runs, at the size read off the value.** Compiled path, both libraries. Where the checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size (F-270) at a call, the code generator loads the callee's template at run time through `RTHelpers.loadClosureClass`, as a dispatch method's generic arm does, with the opened size's descriptor read off the argument that carries it and every other static argument's descriptor pushed, a static parameter of the enclosing generic's through the class loader's `CONST.RTTI` (`CodeGen.openedSizeCall`, `MethodInstantiater.RTTI_METHOD`); at the call no class name holds the opened size, and a type that names it is written at its nearest supertype that names none. So `array[\E\](n)` at a size computed at run time, which passes `reflect(n)` to a generic of rank 1 to 3, runs, and so do a list that grows and the ten programs of the compile ladder that stopped at load at such a size, as `V01Vec` and `V20Heads`, observed once at `ac5c0f3140`; at a tuple element type, `array[\(ZZ32,String)\](m)` runs (F-477, the run time's names of tuples; `one_library_tests/OneLibraryRunOpenedSizeTupleElement`). Limits, shown by runs: a value that the call returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369); the checker refuses such a call as a juxtaposition operand (R-1370). Limits (read in the code): an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter keeps the callee's class named by the opened size, and dies at load. The call makes its instance table afresh at each call, so every call misses (R-1460); its share of microGPT's step: F-489, the compiled step's split. The choice a later worker would get wrong: a static argument of the enclosing generic has no RTTI class of its own name (`E$RTTIc` does not exist); push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites. Tests: `compiler_tests/NatOpenRun`, `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`. Detail: `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why", R-1173, and "The ladder".

Now:

- F-456 **A compiled call that opens a value to its size instantiates the called function when the call runs, at the size read off the value.** Compiled path, both libraries. Where the checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size (F-270) at a call, the code generator loads the callee's template at run time through `RTHelpers.loadClosureClass`, as a dispatch method's generic arm does, with the opened size's descriptor read off the argument that carries it and every other static argument's descriptor pushed, a static parameter of the enclosing generic's through the class loader's `CONST.RTTI` (`CodeGen.openedSizeCall`, `MethodInstantiater.RTTI_METHOD`); at the call no class name holds the opened size, and a type that names it is written at its nearest supertype that names none. So `array[\E\](n)` at a size computed at run time, which passes `reflect(n)` to a generic of rank 1 to 3, runs, and so do a list that grows and the ten programs of the compile ladder that stopped at load at such a size, as `V01Vec` and `V20Heads`, observed once at `ac5c0f3140`; at a tuple element type, `array[\(ZZ32,String)\](m)` runs (F-477, the run time's names of tuples; `one_library_tests/OneLibraryRunOpenedSizeTupleElement`). Limits, shown by runs: a value that the call returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369); the checker refuses such a call as a juxtaposition operand (R-1370). Limits (read in the code): an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter keeps the callee's class named by the opened size, and dies at load. Each call site keeps its instance table in a static field of its class, made at the site's first run (`CodeGen.openedSizeTable`; `compiler/codegen/OpenedSizeTableJUTest`), so a call misses only on an instance that the table lacks; a site in an interface makes a fresh table at each call. The share that the fresh table at each call held of microGPT's step before this: F-489, the compiled step's split. The choice a later worker would get wrong: a static argument of the enclosing generic has no RTTI class of its own name (`E$RTTIc` does not exist); push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites. Tests: `compiler_tests/NatOpenRun`, `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`, `compiler/codegen/OpenedSizeTableJUTest`. Detail: `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why", R-1173, and "The ladder"; the table: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row".

History blocks of the range:

- Written by the gather: 2026-12-12 08:54Z · rewritten · from `explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row" · by climb batch 41 gather: rung K's record.md: R-1460 fixed, a static table per call site (cites [S47])

Report sections that the entry cites: [S48] `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why"; [S47] `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row".

## F-474, changed

- Size: at the base 2331 characters; at the landing 2178 characters; now 2178 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-474 **A generic functional method of a generic trait or object compiles as a template over the type's static parameters followed by its own, and a call names it at the receiver's instance of the type's.** Compiled path. The method's top-level wrapper class (`CodeGen.functionalMethodWrapper`) is generic in the type's static parameters and then the method's, as the method's schema lists them; `forFunctionalRef` and `forFnRef` prepend the receiver's static arguments where the call gives fewer than the schema's (`receiverOfTemplate`, `templateStaticArgs`), and leave a call as it is where it gives all of the schema's static arguments. So an object's own method (`glue[\nat e\](self, b: Bx[\r,e\])` in `object Bx[\nat p, nat r\]`), a generic trait's method inherited by an object and an override of one in a generic subtrait each run. Not reached: a generic functional method with self not first in a plain trait (R-594); one overloaded beside a plain one (R-724). Where a call's own static argument has the name of one of the type's static parameters, as C5's `a v` in `Gpt.step`, which calls `Blocks`' `juxtaposition[\nat e\]` at `e := c`, where `c` is also the name of `Blocks`' own static parameter, the call dies at run time, within one component as across components, on both libraries (R-1436). In the other direction, where a receiver's static argument has the name of one of the method's own static parameters, the checker refuses the call, where walk runs it (R-1458). Under walk, a call of such a method that writes the method's own static argument runs where the method is the only declaration of its name, `glue[\4\](a, b)` giving 3 (`OverloadedFunction.ownArgsInstance`; `tests/GenericObjectFunctionalMethodStaticArgWalk.fss`), and stops beside a top-level function of its name (R-1445). Tests: `compiler_tests/GenericObjectFunctionalMethodCompiled`, `GenericTraitGenericFunctionalMethod` (and its `Link` test), `GenericTraitFunctionalMethodOverride`. The two calls observed in runs of `compile-ladder/plan-41/probes/r1436/BxSameCap.fss` and `XXXGenericFunctionalMethodReceiverArgOwnName.fss` on `f3a61e53ab`, walk printing the values. Detail: `compile-ladder/rung-compiled-generic-functional/REPORT.md`, "1. What changed and why"; the two calls, `compile-ladder/plan-41/probes/r1436/REPORT.md`, "2. The cause".

Now:

- F-474 **A generic functional method of a generic trait or object compiles as a template over the type's static parameters followed by its own, and a call names it at the receiver's instance of the type's.** Compiled path. The method's top-level wrapper class (`CodeGen.functionalMethodWrapper`) is generic in the type's static parameters and then the method's, as the method's schema lists them; `forFunctionalRef` and `forFnRef` prepend the receiver's static arguments where the call gives fewer than the schema's (`receiverOfTemplate`, `templateStaticArgs`), and leave a call as it is where it gives all of the schema's static arguments. So an object's own method (`glue[\nat e\](self, b: Bx[\r,e\])` in `object Bx[\nat p, nat r\]`), a generic trait's method inherited by an object and an override of one in a generic subtrait each run. Not reached: a generic functional method with self not first in a plain trait (R-594); one overloaded beside a plain one (R-724). A call whose own static argument, inferred or written, has the name of one of the type's static parameters runs, as C5's `a v` in `Gpt.step` does at `e := c` (`compiler_tests/GenericObjectFunctionalMethodCompiled`, its `glueAt`, `productAt` and `glueWrittenAt`); so does a call whose receiver's static argument has the name of one of the method's own static parameters (`compiler_tests/GenericFunctionalMethodReceiverArgOwnName`); how the checker keeps the names apart: F-503. Under walk, a call of such a method that writes the method's own static argument runs where the method is the only declaration of its name, `glue[\4\](a, b)` giving 3 (`OverloadedFunction.ownArgsInstance`; `tests/GenericObjectFunctionalMethodStaticArgWalk.fss`), and stops beside a top-level function of its name (R-1445). Tests: `compiler_tests/GenericObjectFunctionalMethodCompiled`, `GenericTraitGenericFunctionalMethod` (and its `Link` test), `GenericTraitFunctionalMethodOverride`, `GenericFunctionalMethodReceiverArgOwnName`. Detail: `compile-ladder/rung-compiled-generic-functional/REPORT.md`, "1. What changed and why"; the two calls, `compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-12 08:56Z · rewritten · from `explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung C's record.md: R-1436, R-1458 and R-470 fixed; R-1465 to R-1467 filed (cites [S10])

Report sections that the entry cites: [S49] `compile-ladder/rung-compiled-generic-functional/REPORT.md`, "1. What changed and why"; [S10] `compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why".

## F-487, changed

- Size: at the base 1537 characters; at the landing 1510 characters; now 1510 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-487 **C4 and the APL program carry decision D's sized array types: under walk their quick and full checks pass with today's values, and under the compiled checker against the one library C4 has no error site and the APL program one, with no declaration stopped.** The sizes are the `nat` static parameters of one `object Gpt` in each program (`explorations/run-c4/src/MicroGptFlat.fss:37`, `explorations/apl/mg/MicroGptApl.fss:49`), written once in `run`; the APL program's APL text is unchanged, its grammar's templates, glue, vocabulary and loader carrying the sizes. Walk: each quick check 7 of 7, each full check 40 of 40, C5's check beside C4 14 of 14 at a difference of 0.0. The checker (F-58's command): C4 0 sites, 0 stopped; the APL program 1 site at `AplMgSyntax.fsi:1:2`, in `Gpt` and `adam` (R-1441), 0 stopped. Limits: behind R-1441 nothing of the APL program's step and Adam is checked; arrays sized at run time stay unsized (the loaders' `parseRow` and `numbersOf`, the corpus matrix); compiled, C4 stops in its first step and the APL program at its link (F-491, the programs' compiled walls). The choice a later worker would get wrong: the vocabularies' declarations at unsized types are gone and not needed. Evidence: `explorations/coordinator/tools/mg-run.sh`, its full form, `explorations/run-c5/fable/walk.sh ... MicroGptAgainstC4` and `compile-ladder/rung-model-vocabularies-checker/probes/f58.sh` on `cbcf11f28c`; no test. Detail: `compile-ladder/rung-model-sized-types/REPORT.md`, "The runs, before and after".

Now:

- F-487 **C4 and the APL program carry decision D's sized array types: under walk their quick and full checks pass with today's values, and under the compiled checker against the one library neither has an error site.** The sizes are the `nat` static parameters of one `object Gpt` in each program (`explorations/run-c4/src/MicroGptFlat.fss:37`, `explorations/apl/mg/MicroGptApl.fss:49`), written once in `run`; the APL program's APL text is unchanged, its grammar's templates, glue, vocabulary and loader carrying the sizes. Walk: each quick check 7 of 7, each full check 40 of 40, C5's check beside C4 14 of 14 at a difference of 0.0. The checker (F-58's command): C4 0 sites, 0 stopped; the APL program, counted then, 1 site at `AplMgSyntax.fsi:1:2`, in `Gpt` and `adam` (R-1441), 0 stopped, which its link now passes (F-58). Limits: arrays sized at run time stay unsized (the loaders' `parseRow` and `numbersOf`, the corpus matrix); compiled, C4 runs its quick and full checks, and the APL program links and stops at R-1435 on its rung's tree (F-491, the programs' compiled walls). The choice a later worker would get wrong: the vocabularies' declarations at unsized types are gone and not needed. Evidence: `explorations/coordinator/tools/mg-run.sh`, its full form, `explorations/run-c5/fable/walk.sh ... MicroGptAgainstC4` and `compile-ladder/rung-model-vocabularies-checker/probes/f58.sh` on `cbcf11f28c`; no test. Detail: `compile-ladder/rung-model-sized-types/REPORT.md`, "The runs, before and after".

History blocks of the range:

- Written by the gather: 2026-12-12 08:58Z · rewritten · from `explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung A's record.md: R-1063, R-1441, R-291, R-1202, R-290 and R-1177 fixed; R-1468 filed (cites [S6])

Report sections that the entry cites: [S9] `compile-ladder/rung-model-sized-types/REPORT.md`, "The runs, before and after".

## F-489, changed

- Size: at the base 3479 characters; at the landing 3954 characters; now 3954 characters, over 600.
- Section now: "Execution model".

At the base:

- F-489 **In microGPT's compiled step, the library's matrix product, which recurses down to single elements, takes about two thirds of the time.** `Matrix.mul` with its local functions `mm` and `mma` (`Library/FortressLibrary.fss:3141-3193`) held 63 % (C4) and 65 % (C5) of the execution samples at one thread, with every cost below it; its own recursion code, the two closures, held 30 and 33 %, each call taking six boxed `ZZ32` indices and each `do … also do` split making a task object. By the innermost frame at one thread, the other parts are: the lookup of generic instances at a size opened at run time, 16 % of C4's samples and 21 % of its step by difference, and in C5 1.7 % of the samples and nothing of the step by difference (F-456, the opened size's call); the array store (the `arrayOps` wrapper, `FortressArrayStore`'s volatile element access, `NativeArray`), 13 and 16 %, and the library's array objects' `get` and `put`, mainly `TransposedMatrix.get`, 6 and 7 %; box construction, 10 and 15 % (F-11, the boxes); the fork/join task code, 12 %, though nothing forks at one thread (F-350, the forks); the other library closures and range loops, 5 to 8 %; run-time type tests, 2.4 %, a floor, since a test inlined into generated code counts for the method that holds it; the transaction checks, `BaseTask.inATransaction()` at captured mutable locals and the store's `getCurrentTransaction()` at each element access, 1.5 to 1.9 % sampled and 2.7 % of the step by difference (F-460, the compiled local's check); the program's own code, 1 to 1.6 %. Of the bytes allocated, about 52 MB a step in C4 and 39 MB in C5, number boxes are 53 and 61 %, about 20 to 30 MB a step, task objects 25 to 27 % and tuples 6 to 10 %; GC pauses take about 1 % of the run. A second probe's recordings of the same programs gave box construction 9 and 15 % of the samples and number boxes 52 and 61 % of the bytes. Most boxes escape: the product passes six boxed `ZZ32` indices into each call of its two closures, and each split's task object holds them (inferred from the sampled frames and classes; no inlining log read). The whole cost of boxing, with the allocation inlined into its callers, is larger than the construction's share, and sampling cannot separate it (inferred). At four threads the fork/join code takes 28 to 30 % and the step is 18 to 25 % slower than at one. So the product's shape, and in C4 the lookup, cost more than the boxes, and the transaction checks are small. Limits: JFR samples name the innermost method, so code with no frame of its own (type tests, the allocation fast path, interface dispatch) counts for the method that holds it; one recording per program and thread count; each program ran with a one-line change to its vocabulary that took it past its compiled wall (F-488, F-491); the four-thread recordings ran at a load of 3.6 to 6.5 and are rough. Evidence: measured on a scratch tree at `8f138278c7` by `perf-probes/microgpt-compiled/run.sh <tree> jfr` and `jfr-breakdown.py`, and the shares by difference by class-path shadows in pairs (`shadow-notx.patch`, `shadow-closure-table.patch`) in one session of three rounds; the second probe's recordings by `perf-probes/unboxed-store/run.sh <tree> jfr`, on a scratch tree at `f3a61e53ab`, at a load of 18.7 to 23.3. Detail: `perf-probes/microgpt-compiled/REPORT.md`, "1. The answer" and "4. The breakdown"; the second probe's recordings, `perf-probes/unboxed-store/REPORT.md`, "4. The measurements".

Now:

- F-489 **In microGPT's compiled step, the library's matrix product, which at the measured commit `8f138278c7` recursed down to single elements, took about two thirds of the time.** `Matrix.mul` with its local functions `mm` and `mma` (`Library/FortressLibrary.fss:3150-3232`) held 63 % (C4) and 65 % (C5) of the execution samples at one thread, with every cost below it; its own recursion code, the two closures, held 30 and 33 %, each call taking six boxed `ZZ32` indices and each `do … also do` split making a task object, at that commit (since the arm-in-line change, a split at one thread makes none: F-507); the product's leaf now stops at the grain knob in each dimension (F-506), so its splits are made only above the leaf. By the innermost frame at one thread, the other parts are: the lookup of generic instances at a size opened at run time, 16 % of C4's samples and 21 % of its step by difference, and in C5 1.7 % of the samples and nothing of the step by difference (F-456, the opened size's call); the array store (the `arrayOps` wrapper, `FortressArrayStore`'s volatile element access, `NativeArray`), 13 and 16 %, and the library's array objects' `get` and `put`, mainly `TransposedMatrix.get`, 6 and 7 %; box construction, 10 and 15 % (F-11, the boxes); the fork/join task code, 12 %, though nothing forks at one thread (F-350, the forks); the other library closures and range loops, 5 to 8 %; run-time type tests, 2.4 %, a floor, since a test inlined into generated code counts for the method that holds it; the transaction checks, `BaseTask.inATransaction()` at captured mutable locals and the store's `getCurrentTransaction()` at each element access, 1.5 to 1.9 % sampled and 2.7 % of the step by difference (F-460, the compiled local's check), where on a scratch floor the store's volatile access and transaction check together take 11 to 14 % of a step about half as long (F-498); the program's own code, 1 to 1.6 %. Of the bytes allocated, about 52 MB a step in C4 and 39 MB in C5, number boxes are 53 and 61 %, about 20 to 30 MB a step, task objects 25 to 27 % and tuples 6 to 10 %; GC pauses take about 1 % of the run. A second probe's recordings of the same programs gave box construction 9 and 15 % of the samples and number boxes 52 and 61 % of the bytes. Most boxes escape: the product passes six boxed `ZZ32` indices into each call of its two closures, and each split's task object holds them (inferred from the sampled frames and classes; no inlining log read). Which boxes C2 removes in the step, and which it leaves, is measured on scratch floors (F-501). The whole cost of boxing, with the allocation inlined into its callers, is larger than the construction's share, and sampling cannot separate it (inferred). At four threads the fork/join code takes 28 to 30 % and the step is 18 to 25 % slower than at one. So the product's shape, and in C4 the lookup, cost more than the boxes, and the transaction checks are small. Limits: JFR samples name the innermost method, so code with no frame of its own (type tests, the allocation fast path, interface dispatch) counts for the method that holds it; one recording per program and thread count; each program ran with a one-line change to its vocabulary that took it past its compiled wall (F-488, F-491); the four-thread recordings ran at a load of 3.6 to 6.5 and are rough. Evidence: measured on a scratch tree at `8f138278c7` by `perf-probes/microgpt-compiled/run.sh <tree> jfr` and `jfr-breakdown.py`, and the shares by difference by class-path shadows in pairs (`shadow-notx.patch`, `shadow-closure-table.patch`) in one session of three rounds; the second probe's recordings by `perf-probes/unboxed-store/run.sh <tree> jfr`, on a scratch tree at `f3a61e53ab`, at a load of 18.7 to 23.3. Detail: `perf-probes/microgpt-compiled/REPORT.md`, "1. The answer" and "4. The breakdown"; the second probe's recordings, `perf-probes/unboxed-store/REPORT.md`, "4. The measurements".

History blocks of the range:

- Written by record pass over the unboxing probes (Opus): 2026-12-12 05:57Z · rewritten · from `explorations/perf-probes/unboxing-slice3/REPORT.md`, "For FACTS" · from `explorations/perf-probes/unboxing-sliceH/REPORT.md`, "For FACTS" · commit `f4b461109` · by record pass over the unboxing probes (Opus): two pointers, each saying how a later measurement on another floor differs: the store's access costs, and the boxes C2 leaves (cites [S3], [S1])
- Written by the gather: 2026-12-12 09:01Z · rewritten · from `explorations/compile-ladder/rung-library-grain-knob/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung G's record.md: the grain knob; R-609 and R-522 fixed; R-1474 filed (cites [S11])
- Written by the gather: 2026-12-12 09:03Z · rewritten · from `explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "What changed and why" · by climb batch 41 gather: rung T's record.md: the split's task objects narrowed to the measured commit (cites [S23])
- Written by the gather: 2026-12-12 09:13Z · rewritten · by climb batch 41 gather: citation re-anchored: Matrix.mul with mm and mma, found again by its words after rung G's hunks at Library/FortressLibrary.fss:3122, :3143, :3145 and :3171 (git diff -U0 76ef521a45 HEAD)

Report sections that the entry cites: [S50] `perf-probes/microgpt-compiled/REPORT.md`, "1. The answer"; [S51] `perf-probes/unboxed-store/REPORT.md`, "4. The measurements".

## F-490, changed

- Size: at the base 2322 characters; at the landing 2726 characters; now 2726 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-490 **A compiled class dispatches among a method's inherited overloads only for a name that its type declares itself or whose overloads all come through its first supertrait.** Compiled path, both libraries, functional and dotted methods. A trait's or object's class extends the class of its first supertrait only (`CodeGen.java:5970` for an object, `:7017` for a trait), and `dumpOverloadedMethodChaining` writes a dispatch method only for the names that the type declares (`nameToFSets`, `:1850-1867`). So where a trait's more specific overload, at another parameter type, comes through a later supertrait, a call that reaches the object at the wider declaration's method runs the wider body, where walk runs the narrower: a dotted call through the wider trait, or a functional call from a component whose own dispatch method lacks the narrower declaration. Within the component that declares both, the caller's dispatch method holds the narrower one, and a functional call is right. A narrowing at the same parameter types is bridged (F-455, the bridges of a later supertrait). So the order of an `extends` clause decides which overload runs. In the one library, `CompactFullRange2D` and `CompactFullRange3D` list `CompactFullRange` before `FullRange2D` and `FullRange3D` (`Library/RangeInternals.fss:1420-1421`, `:1456-1457`), and the other rank-2 and rank-3 range objects lack the dispatch too, so `=` between two such ranges at `Range`'s type runs `Range`'s body and answers `false`, even for a range and itself, and the subarray assignment's `a0.bounds = s0.bounds` (`Library/FortressLibrary.fss:2471`) refuses `m[:] := n` between two arrays of one shape (R-1435); `INTERSECTION` and `FORWARD_CMP` of these ranges take the same path. Scalar ranges list `FullScalarRange` first (`RangeInternals.fss:1300`) and compare right. The general gap is R-1457, and R-1435 is its case in the ranges. Evidence: observed in runs of the probe's `ExpOrdMain.fss`, `OverloadLaterPrint.fss` and `ExpRangeEq.fss` on `f3a61e53ab`, against walk's answers, and in `one_library_tests/XXXOneLibraryRunMatrixBoundsEquality`; the classes read by `javap`. Detail, with the probe's fix and C4's quick check run with it: `compile-ladder/plan-41/probes/r1435/REPORT.md`, "1. The answer", "3. The cause, traced" and "8. What the fix leaves".

Now:

- F-490 **A compiled class dispatches among a method's inherited overloads where a more specific one comes through a supertrait not its first, generic or not.** Compiled path, both libraries, functional and dotted methods. A trait's or object's class still extends the class of its first supertrait only, and `dumpOverloadedMethodChaining` writes a dispatch method for each name that the type declares and for each inherited name that `CodeGen.laterSupertraitOverloadNames` finds (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1763`, `:1946-1950`): two declarations of one `self` position, one whose domain lies strictly below the other's at the type's instance, that do not both come through the first supertrait; a domain that names the type's own static parameters is compared with them in scope. So where a trait's more specific overload, at another parameter type, comes through a later supertrait, the object's class holds the dispatch, and a call that reaches it at the wider declaration's method runs the narrower body, as walk does; the order of an `extends` clause no longer decides which overload runs, outside the cases left out below. A narrowing at the same parameter types is bridged (F-455, the bridges of a later supertrait). In the one library, `CompactFullRange2D` and `CompactFullRange3D` list `CompactFullRange` before `FullRange2D` and `FullRange3D` (`Library/RangeInternals.fss:1461-1462`, `:1497-1498`), and they and the other rank-2 and rank-3 range objects now hold the dispatch (`RangeInternals.jar` gains 22 dispatch methods by `jar-methods.py`, and no other jar changes for it), so `=`, `INTERSECTION` and `FORWARD_CMP` between two rank-2 or rank-3 ranges at `Range`'s type run the ranges' own declarations, and `m[:] := n` between two arrays of one shape assigns. Left out: a declaration with static parameters of its own, a parametric operator, and a domain that names a static parameter other than the type's own. A generic dotted method that a subtrait declares again at a narrower parameter type runs the trait's body where a call reaches the object at the trait's type, whatever the order of the object's `extends` clause, so that case is no matter of the supertrait's place (R-1464, `compiler_tests/XXXGenericMethodNarrowedBySubtrait`). Tests: `compiler_tests/OverloadThroughLaterSupertrait`, `compiler_tests/OverloadThroughLaterSupertraitGeneric`, `one_library_tests/OneLibraryRunMatrixBoundsEquality`, each red on the base. Detail: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row" and "2. The tests"; the cause as traced before the fix: `compile-ladder/plan-41/probes/r1435/REPORT.md`, "3. The cause, traced".

History blocks of the range:

- Written by the gather: 2026-12-12 08:54Z · rewritten · from `explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row" · by climb batch 41 gather: rung K's record.md, For FACTS: R-1435 and R-1457 fixed, R-1464 the generic dotted method narrowed by a subtrait (cites [S47])
- Written by the gather: 2026-12-12 09:13Z · rewritten · by climb batch 41 gather: citations re-mapped: rung G's hunks above them in Library/RangeInternals.fss (+41 at :1420), and rung T's hunks above CodeGen.java:1760 (+3), read in git diff -U0 76ef521a45 HEAD

Report sections that the entry cites: [S47] `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row"; [S52] `compile-ladder/plan-41/probes/r1435/REPORT.md`, "3. The cause, traced".

## F-491, changed

- Size: at the base 1632 characters; at the landing 3097 characters; now 3097 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-491 **Compiled against the one library, none of microGPT's three programs runs its quick check as written: each stops at a wall in its step, past its loader and corpus checks.** C4 stops in its first step at `FlatArrays.fss:123`, the `[:] :=` of the rank-3 product `qh kh^T` (R-1435; its cause, F-490, the dispatch through a later supertrait). C5 dies at `Blocks`' generic functional `juxtaposition` called in `Gpt.step` (R-1436; its cause, F-474, the generic functional method's call). The APL program stops earlier: `fortress link` crashes the compiled checker on its grammar's api (R-1063; F-492, the checker's walks of a grammar); behind that, the checker refuses its binding template in `step` and `adam` (R-1441; F-493, the template gap's parentheses); and behind both, it stops at R-1435, at `FlatArrays2.fss:128`. No other wall stands in the three quick checks: past these, by a probe's patch or one vocabulary line each, each passes 7 of 7 compiled at one thread, C5 also at four, and the APL program's training gives walk's five losses. Limits: the full checks, C4's and C5's five-step training and C5's comparison with C4 were not run compiled. Evidence: observed in runs on `8f138278c7` (C4, C5) and on `f3a61e53ab` (all three), each once, on a machine under load. Detail: `perf-probes/microgpt-compiled/REPORT.md`, "2. The walls met on `8f138278c7`"; `compile-ladder/plan-41/probes/r1435/REPORT.md`, "6. C4's quick check, compiled, no vocabulary hack"; `compile-ladder/plan-41/probes/r1436/REPORT.md`, "4. C5 compiled, with the fix and no hack"; `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "The answer".

Now:

- F-491 **Compiled against the one library, C4 runs its quick check as written, 7 of 7, and its full check, 40 of 40, and C5 its quick check, 7 of 7; the APL program links and stopped at C4's wall, R-1435, on its rung's tree.** C4 runs its quick check 7 of 7 and its full check 40 of 40 compiled, with no workaround: the `[:] :=` of the rank-3 product `qh kh^T` at `FlatArrays.fss:123`, where it stopped (R-1435), now assigns (F-490, the dispatch through a later supertrait). C5 runs its quick check 7 of 7 compiled at one thread and at four, with no change to its programs, past `Blocks`' generic functional `juxtaposition` called in `Gpt.step`, where it died (R-1436; F-474, the generic functional method's call); its comparison with C4, `MicroGptAgainstC4`, compiles. The APL program links, its grammar's api no longer crashing the compiled checker (R-1063; F-492, the checker's walks of a grammar) and its binding template in `step` and `adam` checked as written (R-1441; F-493, the template gap's parentheses), and on rung A's tree it runs its loader and corpus checks and stops in its first step at R-1435, at `FlatArrays2.fss:128`, a `[:] :=` between two arrays of one shape, which assigns compiled on rung K's tree (`one_library_tests/OneLibraryRunMatrixBoundsEquality`); no tree before the landing held the fixes of all three walls. No other wall stands in the three quick checks: past these, by a probe's patch or one vocabulary line each, each passes 7 of 7 compiled at one thread, C5 also at four, and the APL program's training gives walk's five losses. Limits: C4's full check runs 40 of 40 compiled; the APL program's stopped at R-1063 on rung K's tree and has not run with the fixes of rungs K and A together; C5's comparison with C4, which stopped at R-1436 there and at C4's R-1435 on rung C's tree, has not run with both fixes. Evidence: observed in runs on `8f138278c7` (C4, C5) and on `f3a61e53ab` (all three), each once, on a machine under load; C4's on rung K's tree by `explorations/compile-ladder/plan-41/probes/composition/run3.sh`, 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' and, with `FULL=1`, 'VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS'; C5's on rung C's tree by `run3.sh <tree> c`, 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS', at one thread and at four; the APL program's on rung A's tree by `run3.sh <tree> final`, link rc=0, loader and corpus PASS, then 'FAIL: Can't assign indexed with bounds ([0,1,2,3,... 15] BY [0,1,2,3,... 15])'. Detail: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "5. Programs run old against new"; `compile-ladder/rung-checker-static-name-capture/REPORT.md`, "7. microGPT compiled"; `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "3. The APL program compiled"; `perf-probes/microgpt-compiled/REPORT.md`, "2. The walls met on `8f138278c7`"; `compile-ladder/plan-41/probes/r1435/REPORT.md`, "6. C4's quick check, compiled, no vocabulary hack"; `compile-ladder/plan-41/probes/r1436/REPORT.md`, "4. C5 compiled, with the fix and no hack"; `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "The answer".

History blocks of the range:

- Written by the gather: 2026-12-12 08:54Z · rewritten · from `explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "5. Programs run old against new" · by climb batch 41 gather: rung K's record.md: C4's quick and full checks compiled (cites [S53])
- Written by the gather: 2026-12-12 08:56Z · rewritten · from `explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung C's record.md: R-1436, R-1458 and R-470 fixed; R-1465 to R-1467 filed (cites [S10])
- Written by the gather: 2026-12-12 08:58Z · rewritten · from `explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung A's record.md: R-1063, R-1441, R-291, R-1202, R-290 and R-1177 fixed; R-1468 filed (cites [S6])

Report sections that the entry cites: [S53] `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "5. Programs run old against new"; [S54] `compile-ladder/rung-checker-static-name-capture/REPORT.md`, "7. microGPT compiled"; [S8] `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "3. The APL program compiled"; [S55] `perf-probes/microgpt-compiled/REPORT.md`, "2. The walls met on `8f138278c7`"; [S56] `compile-ladder/plan-41/probes/r1435/REPORT.md`, "6. C4's quick check, compiled, no vocabulary hack"; [S57] `compile-ladder/plan-41/probes/r1436/REPORT.md`, "4. C5 compiled, with the fix and no hack"; [S58] `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "The answer".

## F-492, changed

- Size: at the base 1614 characters; at the landing 1771 characters; now 1771 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-492 **Under `FORTRESS_LIBRARY=one`, three of the compiled checker's walks of an api enter its `grammar` declarations, and the generated Scala `Walker` rebuilds a template gap of a concrete class from its null fields.** The walks are `TypeWellFormedChecker.walk` (`scala_src/typechecker/TypeWellFormedChecker.scala:475`), its `parameterTypeSpans` finder (`:61`), reached where the api writes a numeral type, and `assertAfterTypeChecking`'s `outFinder` (`scala_src/useful/STypesUtil.scala:2374`); the disambiguator does not walk into a grammar declaration (`ExprDisambiguator.scala:321`). A `TemplateGapId` has null `apiName` and `text`; the `Walker` reaches it through its parameter's `SParam` case, matches it as `SId` and rebuilds it as `new Id(info, null, null)`, which throws (`scala_src/nodes/FortressAst.scala:643`); a gap of an abstract class, as an `Expr` gap, matches no case and passes. So `fortress compile` of a program that imports a grammar api with an `Id` gap, as `fn i => b` for `i:Id`, crashes (R-1063), and so does the APL program's link (F-491, the programs' compiled walls). The same walks give R-291's crash, where `outFinder` answers `()` for a template's node, and R-1202's 'Unbound type' on the api. Without the selector, R-288 stops a grammar first. Evidence: the stacks of R-1063's program and of `probes/finder/GrammarNumUse.fss`, observed on `f3a61e53ab`; the probe's `one_library_tests/GrammarApiTemplatesUse.test` fails on the tree; the `Walker`'s cases read in the code. Detail, with the probe's patch: `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

Now:

- F-492 **Under `FORTRESS_LIBRARY=one`, the compiled checker's walks of an api leave its `grammar` declarations to their expansions, though the generated Scala `Walker` still rebuilds a template gap of a concrete class from its null fields.** The three walks that entered them, `TypeWellFormedChecker.walk`, its `parameterTypeSpans` finder, reached where the api writes a numeral type, and `assertAfterTypeChecking`'s `outFinder`, each leave a `GrammarDecl` as it is (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala:69`, `:477`; `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:2530`), as the disambiguator does (`ExprDisambiguator.scala:321`); a template is checked where it expands. A `TemplateGapId` has null `apiName` and `text`, and the `Walker` reaches it through its parameter's `SParam` case, matches it as `SId` and rebuilds it as `new Id(info, null, null)`, which throws (`scala_src/nodes/FortressAst.scala:643`), so a walk that enters a grammar declaration crashes; none of the checker's does now. So a program that imports a grammar api with an `Id` gap, as `fn i => b` for `i:Id`, a template that names the program's function, as R-291's `(userDouble(a))`, and a typed function expression in a template, R-1202's, compile, and the APL program links (F-491, the programs' compiled walls). Without the selector, R-288 stops a grammar first. Test: `one_library_tests/GrammarApiTemplatesUse.test`, red on the base with 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null'. Detail: `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why"; the crash as traced before the fix, `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

History blocks of the range:

- Written by the gather: 2026-12-12 08:58Z · rewritten · from `explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung A's record.md: R-1063, R-1441, R-291, R-1202, R-290 and R-1177 fixed; R-1468 filed (cites [S6])

Report sections that the entry cites: [S6] `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why"; [S59] `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

## F-493, changed

- Size: at the base 1277 characters; at the landing 2067 characters; now 2067 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-493 **A template's gap written in parentheses loses them in the expansion, on both paths.** At the template's parse, `ExprFactory.makeInParentheses` gives a `TemplateGapExpr` an `ExprInfo` without the parenthesized flag (`ExprFactory.java:1978-1981`), and at the expansion `Transform.forTemplateGapOnly` returns the gap's value as it is (`Transform.java:541-555`). So the APL grammar's binding template `(fn n => (r))((e))` arrives as `(fn n => (r)) e`, and the compiled checker's rule for an applied function expression, which needs a parenthesized argument (`scala_src/typechecker/impls/Operators.scala:341-348`), does not fire: the function expression is checked alone and refused (R-1441), where the same form written in a program checks. Walk runs the APL program's quick check 7 of 7 with and without the probe's patch. This is R-290's mechanism for a gap written in parentheses; R-290's whole-template cases, as `<[ (a) ]>` and `<[ 42 ]>` passed as an argument, have another site, not located. Evidence: the probe's `one_library_tests/GrammarParenGapUse.test` fails through the harness on the tree with R-1063's patch alone; the two places read in the code. Detail, with the probe's patch: `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "3. Wall 2: R-1441".

Now:

- F-493 **A template's gap or use written in parentheses keeps them through the expansion, on both paths, but a gap read back from an api's entry in the analyzed cache loses them.** At the template's parse, `ExprFactory.makeInParentheses` marks a `TemplateGapExpr` parenthesized and gives a macro use (`_SyntaxTransformationExpr`) a parenthesized copy (`ProjectFortress/src/com/sun/fortress/nodes_util/ExprFactory.java:1979`, `:1984`); at the expansion `Transform.forTemplateGapOnly` gives a parenthesized gap's value in parentheses, and `Transform.defaultTransformationNodeCase` a parenthesized use's expansion (`ProjectFortress/src/com/sun/fortress/syntax_abstractions/phases/Transform.java:556-559`, `:660-663`). So the APL grammar's binding template `(fn n => (r))((e))` arrives as written, and the compiled checker's rule for an applied function expression, which needs a parenthesized argument (`scala_src/typechecker/impls/Operators.scala:341-348`), fires as it does for the form written in a program; `<[ (a) ]>` and `<[ 42 ]>` passed as an argument compile. Where the api's entry is read back from the analyzed cache in a later JVM, the gap's parentheses are lost, since the cache's printer gives a `TemplateGap` only its declared fields (R-1468; `nodes_util/NodeReflection.java:224-238`); a use's parentheses are the using component's and carry over. The choice a later worker would get wrong: a second compile of a grammar program in one caches folder can refuse what the first accepted, by the cache, not by the program. Walk runs the APL program's quick check 7 of 7 and the team's seventeen grammar programs print the same, old code and new. Tests: `one_library_tests/GrammarParenGapUse.test`, `GrammarWholeTemplateUse.test`; R-1468 by the commands in its row. Detail: `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why", "4. R-290, traced" and "5. The analyzed cache drops a template gap's info (R-1468)"; the use read back from the cache, `compile-ladder/rung-grammar-templates-compiled/SKEPTIC.md`, "What I checked".

History blocks of the range:

- Written by the gather: 2026-12-12 08:58Z · rewritten · from `explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung A's record.md: R-1063, R-1441, R-291, R-1202, R-290 and R-1177 fixed; R-1468 filed (cites [S6])
- Written by the gather: 2026-12-12 08:58Z · rewritten · from `explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung A's record.md: the cache's choice a later worker would get wrong (cites [S6])

Report sections that the entry cites: [S6] `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why"; [S60] `compile-ladder/rung-grammar-templates-compiled/SKEPTIC.md`, "What I checked".

## F-497, added

- Size: at the base none; at the landing 2985 characters; now 2985 characters, over 600.
- Section now: "Execution model".

Now:

- F-497 **On the compiled path, a `double[]` store for `RR64` arrays, whether chosen in `PrimitiveArray`'s field or given to the instance by the class loader (way A4 of array decision A), does not make microGPT's step faster at one thread while its reads return boxes.** The class loader's way runs as a scratch prototype: in `InstantiatingClassloader.readAndExpandGenericThing`, after the renaming and before `defineClass`, ASM's tree API gives the expanded `PrimitiveArray⟦RR64,n⟧` a `double[]` field in place of the store in `mem`, and moves the bodies of `get`, `put` and `init` onto it. The class keeps its name, supertypes, `RTTI` field and methods, so every type test and dispatch arm sees the same type, and it verifies. It keeps `T`'s boxed descriptors, so each read still makes a box, and both ways make as many `RR64` boxes: in one session's recordings about 25 MB a step in C4 and in C5, against about 10 MB on the boxed store (F-501, the boxes C2 leaves). In two sessions of paired rounds the two ways differ by less than the rounds' spread in six of eight timings (C4 and C5 at one and four threads); in the other two the loader's field is 3 and 8 % faster. At one thread each way is within the spread of the boxed store in three sessions, or 9 % slower (the store in the field, C4, one session, every round); at four threads the loader's field is 11 % faster for C5 in one session, and within the spread elsewhere. On the hacked programs at main's floor, under a load of 16 to 19, the store in the field made the step 17 and 21 % slower. So decision A's two ways do not differ by speed, and a `double[]` store gains only with unboxed arithmetic on its elements (F-500, decision B's prototypes). Limits: scratch patches, not in the tree (`perf-probes/unboxed-store/store.patch`, `perf-probes/unboxing-slice3/loader-layout.patch`); `RR64` only; both drop three semantics of the boxed store: an element access inside a transaction is refused, a second initialisation writes, an unwritten element reads 0.0; measured on C4 and C5 on the scratch floor F1 (main's code at `21e272587a` with seven patches, among them the wall fixes that let C4 and C5 run unhacked and the product's leaf at grain 16: `perf-probes/unboxing-plan/PLAN.md`, section 2). Evidence: measured: under each way, the quick checks 7 of 7 at one and four threads, their lines the floor's byte for byte, and `unboxed-store/StoreCheck.fss` passing; the timings, the fastest steady step's median paired difference, in the sessions of the three slices on 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), JDK 25.0.5, every run at `nice -n 19` beside other agents' work, at loads of 2.3 to 14.6. Detail: `perf-probes/unboxing-slice3/REPORT.md`, "2. What was built", "1. The numbers" and "5. The allocation a step"; `perf-probes/unboxing-sliceH/REPORT.md`, "1. The numbers"; `perf-probes/unboxing-slice2/REPORT.md`, "1. The numbers"; the hacked programs, `perf-probes/unboxed-store/REPORT.md`, "4. The measurements".

History blocks of the range:

- Written by record pass over the unboxing probes (Opus): 2026-12-12 05:57Z · added · from `explorations/perf-probes/unboxing-slice3/REPORT.md`, "For FACTS" · from `explorations/perf-probes/unboxing-sliceH/REPORT.md`, "1. The numbers" · from `explorations/perf-probes/unboxing-slice2/REPORT.md`, "1. The numbers" · commit `f4b461109` · by record pass over the unboxing probes (Opus): slice 3's hand-overs 1 and 2 and the store probe's hand-over 2: way A4 prototyped and measured, so F-18's "does not exist and is unmeasured" is out of date; the store's figure against the boxed store from the three sessions that timed it on one floor (cites [S3], [S61], [S62])

Report sections that the entry cites: [S63] `perf-probes/unboxing-slice3/REPORT.md`, "2. What was built"; [S61] `perf-probes/unboxing-sliceH/REPORT.md`, "1. The numbers"; [S62] `perf-probes/unboxing-slice2/REPORT.md`, "1. The numbers"; [S51] `perf-probes/unboxed-store/REPORT.md`, "4. The measurements".

## F-498, added

- Size: at the base none; at the landing 1776 characters; now 1776 characters, over 600.
- Section now: "Execution model".

Now:

- F-498 **Plain access to a `double[]` array store, against the boxed store's volatile access with the transaction asked at each element access, takes 11 to 14 % off microGPT's compiled step at one thread.** It was measured on the class loader's `double[]` field (F-497) in two forms, with the same boxes: one reads and writes through a `VarHandle`'s volatile access and asks for the current transaction at each access, as `FortressArrayStore` does; the other uses plain `daload` and `dastore`. The plain form takes 1.97 ms off C4's step and 1.45 ms off C5's, each of the ten paired rounds of one sign; at four threads 7.7 % off C4's (four rounds of five), and within the spread for C5. How it differs from F-489: there the transaction checks alone, measured by difference with the boxed store on main's floor, took 2.7 % of a step about twice as long. It prices the boxed store's semantics on the hot path, a choice the curator's to decide (`perf-probes/unboxed-store/REPORT.md`, "Questions for the curator", 3). Limits: in neither form does the store take part in a transaction, and the programs open none; a scratch patch (`perf-probes/unboxing-slice3/loader-layout.patch`); on the scratch floor F1 (main's code at `21e272587a` with seven patches, among them the wall fixes that let C4 and C5 run unhacked and the product's leaf at grain 16: `perf-probes/unboxing-plan/PLAN.md`, section 2). Evidence: measured, five rounds of `unboxing-slice3/session.sh`, on 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), JDK 25.0.5, every run at `nice -n 19` beside other agents' work, at loads of 2.3 to 11.4; the quick checks' values unchanged. Detail: `perf-probes/unboxing-slice3/REPORT.md`, "1. The numbers" and "7. The time's parts, the stop rules, and N's element-wise operations".

History blocks of the range:

- Written by record pass over the unboxing probes (Opus): 2026-12-12 05:57Z · added · from `explorations/perf-probes/unboxing-slice3/REPORT.md`, "For FACTS" · commit `f77900173` · by record pass over the unboxing probes (Opus): slice 3's hand-over 3, the store's semantics; how it differs from F-489's transaction checks stated (cites [S3])

Report sections that the entry cites: [S64] `perf-probes/unboxed-store/REPORT.md`, "Questions for the curator"; [S65] `perf-probes/unboxing-slice3/REPORT.md`, "1. The numbers".

## F-499, added

- Size: at the base none; at the landing 1900 characters; now 1900 characters, over 600.
- Section now: "Execution model".

Now:

- F-499 **In microGPT's compiled programs C4 and C5, no library matrix product has two `__DefaultMatrix` operands: each has a `TransposedMatrix` or a matrix view of the program's own vocabulary, and the weights are such views.** C4's views are `PView` (its weights, over the flat parameter array), `UnheadsView`, `PlaneView` and `Diag` (`explorations/run-c4/src/FlatArrays.fss:36-105`); C5's are `Window` (its weights, over θ), `Diag` and `Select`, under its trait `ReadOnly` (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:28-47`); the transposes are the programs' `^T`. A step makes 47 products in C4 and 23 in C5; of them 5 and 7 are a `__DefaultMatrix` by the transpose of one, and no other pair of library matrices occurs. Inside the library product's closures a step reads 496,752 elements in C4: 50 % of a `__DefaultMatrix`, 11 % of a `TransposedMatrix` of one, 39 % through a view; and 438,384 in C5: 59, 13 and 28 %. Every write is to a `__DefaultMatrix`. So code chosen by two `__DefaultMatrix` operands reaches no product, code that reads the library's two layouts reaches 61 and 72 % of the product's reads, and no library text can name the views: a product of the weights needs the views to expose a store, or to be library matrices. Limits: counted on the compiled path, C4 and C5 unhacked, past their walls by scratch patches. Evidence: observed in runs: a print in each arm of a scratch dispatch, one step of each program; the log of a scratch product over the quick checks (46 of 46 products in C5, 94 of 94 in C4); counters on a scratch pass's paths over 20 steps. Detail: `perf-probes/unboxing-slice2/REPORT.md`, "2. Where the plan met the code differently, and the step taken", item 1; `perf-probes/unboxing-slice3/REPORT.md`, "3. Where the plan met the code differently", item 1; `perf-probes/unboxing-sliceH/REPORT.md`, "6. The boxes left, by site, and the reach of the reads".

History blocks of the range:

- Written by record pass over the unboxing probes (Opus): 2026-12-12 05:57Z · added · from `explorations/perf-probes/unboxing-slice2/REPORT.md`, "For FACTS" · from `explorations/perf-probes/unboxing-slice3/REPORT.md`, "For FACTS" · from `explorations/perf-probes/unboxing-sliceH/REPORT.md`, "For FACTS" · commit `f4b461109` · by record pass over the unboxing probes (Opus): slice 2's hand-over 1, slice 3's 4 and slice H's 5, one subject: which operands the programs' products have (cites [S13], [S3], [S1])

Report sections that the entry cites: [S14] `perf-probes/unboxing-slice2/REPORT.md`, "2. Where the plan met the code differently, and the step taken"; [S66] `perf-probes/unboxing-slice3/REPORT.md`, "3. Where the plan met the code differently"; [S67] `perf-probes/unboxing-sliceH/REPORT.md`, "6. The boxes left, by site, and the reach of the reads".

## F-500, added

- Size: at the base none; at the landing 3502 characters; now 3502 characters, over 600.
- Section now: "Execution model".

Now:

- F-500 **Among the scratch prototypes of array decision B, the library matrix product as one Java operation over `double[]`s, put in by the class loader, takes the most off microGPT's compiled step: 55 to 74 %.** Figures: the fastest steady step's median paired difference over the rounds of one session, against the scratch floor F1 (main's code at `21e272587a` with seven patches, among them the wall fixes that let C4 and C5 run unhacked and the product's leaf at grain 16: `perf-probes/unboxing-plan/PLAN.md`, section 2), C4 then C5, at one thread unless said. The Java product (slice 3's N) runs `Matrix.mul` at `RR64` as one loop that reads a `__DefaultMatrix` over the loader's field (F-497), or a `TransposedMatrix` of one, directly, gathers any other matrix once per product through its `get`, and forks nothing: 68 and 55 % off, 74 and 63 % at four threads, every round; and 44 to 59 % off the same product run as one Fortress leaf, so most of the gain is the unboxing. After it the product is 4 to 9 % of the step, and Adam (31 to 34 %) and the row lift (14 to 28 %), boxed code over `T`, are the largest parts. A pass of the class loader over the library's code expanded at `T := RR64` (slice H's U, on `mul`'s closures, the `Matrix` springboard, `__DefaultMatrix` and `__DefaultVector`) calls the `double` helpers in place of the generic `+`, `-` and juxtaposition, puts the method's own `RR64` cells in double slots, and reads and writes the library's two layouts on the `double[]` behind a type test; no value crosses a method unboxed. It takes 18 and 14 % off, every round; with `int` entries for local functions' `ZZ32` parameters, by the code generator (slice 2's Z), 31 and 21 %; with the boxes made and opened apart also removed (rule p, three rounds of its own), 33 and 30 %, and the Java product is still faster by 4.8 and 3.5 ms. Its arithmetic and cells alone, on the boxed store, take 13 and 6 %. The code generator's rule by static type within one method (slice 2's G) gains nothing seen over the product written again in the library at `RR64` and compiled as today, since C2 already removes those boxes (F-501); that text reaches only 5 of C4's 47 products a step and 7 of C5's 23 (F-499), and takes 7 % off with the rule; the loader's pass is 14 and 9 % faster than it. The store's natives at the product's leaf take 3 to 8 %, of one sign over the rounds only for C4 in one session. Limits: scratch patches, none in the tree; the `double[]` stores drop the boxed store's semantics (F-497); the programs' own code, Adam and the row lift keep their boxes under every prototype, and so do reads through the programs' views under the pass (F-499); four-thread figures are rougher. Decision B is the curator's (P-85). Evidence: measured: every prototype kept the quick checks' lines byte for byte at one and four threads and passed `StoreCheck.fss`; the timings by `unboxing-sliceH/session.sh` and `summary.py`, five rounds (rule p three) at loads of 3.8 to 14.6, and the Java product against one Fortress leaf and G's own pair in the sessions of slices 3 and 2, on 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), JDK 25.0.5, every run at `nice -n 19` beside other agents' work. Detail: `perf-probes/unboxing-sliceH/REPORT.md`, "1. The numbers", "3. What was built" and "11. Rule p: the boxes made and opened apart"; `perf-probes/unboxing-slice3/REPORT.md`, "1. The numbers" and "2. What was built"; `perf-probes/unboxing-slice2/REPORT.md`, "1. The numbers" and "3. The patches".

History blocks of the range:

- Written by record pass over the unboxing probes (Opus): 2026-12-12 05:57Z · added · from `explorations/perf-probes/unboxing-sliceH/REPORT.md`, "For FACTS" · from `explorations/perf-probes/unboxing-slice3/REPORT.md`, "For FACTS" · from `explorations/perf-probes/unboxing-slice2/REPORT.md`, "For FACTS" · commit `f4b461109` · by record pass over the unboxing probes (Opus): slice H's hand-over 1, slice 3's 5 and slice 2's 3, with the store probe's 4, as one comparison: decision B's measured places, each against one floor; the variants' other numbers left to the reports (cites [S1], [S3], [S13])

Report sections that the entry cites: [S61] `perf-probes/unboxing-sliceH/REPORT.md`, "1. The numbers"; [S65] `perf-probes/unboxing-slice3/REPORT.md`, "1. The numbers"; [S62] `perf-probes/unboxing-slice2/REPORT.md`, "1. The numbers".

## F-501, added

- Size: at the base none; at the landing 2815 characters; now 2815 characters, over 600.
- Section now: "Execution model".

Now:

- F-501 **In microGPT's compiled step, C2 removes the temporary boxes of code written at `RR64`, but not those of the library's generic code expanded at `T := RR64`, nor the box that each read from a `double[]` store returns.** Code written at `RR64`, whose operator calls are small static wrappers (the product written again in the library at `RR64`): no box of its reads appears in the recordings, one box stays per write of its mutable sum's cell, and a rule of the code generator that unboxes within the method removes nothing more. Generic code at `T := RR64`: its `+` and juxtaposition are dispatching functions that C2 does not inline (F-302, the size limit), so each result is a box; calling the `double` helpers in their place in the expanded bytecode takes 7 and 4 % off C4's and C5's step, every round, and 3.1 and 2.9 MB of `RR64` boxes a step. A box made by `FRR64.make` and opened by `getValue` with a read that branches and calls between them also stays: in the product's leaf, `s := s + get(p,r) other.get(r,q)`, 2.4 and 3.9 MB a step; removing such pairs in the bytecode takes 9 and 12 % more off, and every `RR64` box of the product's own code. A `double[]` store: `PrimitiveArray.get` returns each element as a box, and its callers keep it, so the `RR64` boxes a step more than double (F-497). So a variable unboxed apart from the operators that read it keeps a box per read: `ZZ32` counters moved from their cells into `int` slots, their operators still boxed, make the step 30 and 24 % slower and C4's `ZZ32` boxes 11.2 → 19.8 MB a step; and `int` parameters whose values flow into boxed counters move the boxes into the counters' cells. How it differs from F-11: there escape analysis removed every temporary box within C2's inline depth, in one small program's loop. Limits: JDK 25.0.5's default flags; one recording per variant, ±2 MB a step between recordings; one thread; scratch patches on the scratch floor F1 (main's code at `21e272587a` with seven patches, among them the wall fixes that let C4 and C5 run unhacked and the product's leaf at grain 16: `perf-probes/unboxing-plan/PLAN.md`, section 2). Evidence: measured: JFR allocation samples grouped by the site that made each box, `-XX:+PrintInlining` of one run, `javap` of the expanded classes, and paired timings in five rounds (the counters and the pairs apart in three). Detail: `perf-probes/unboxing-slice2/REPORT.md`, "5. The bytes, the boxes left by site, the time's parts, T's reach"; `perf-probes/unboxing-sliceH/REPORT.md`, "6. The boxes left, by site, and the reach of the reads", "7. The time's parts, and why the arithmetic rule gains" and "11. Rule p: the boxes made and opened apart"; `perf-probes/unboxing-slice3/REPORT.md`, "6. The boxes left, by site"; `perf-probes/unboxed-store/REPORT.md`, "4. The measurements".

History blocks of the range:

- Written by record pass over the unboxing probes (Opus): 2026-12-12 05:57Z · added · from `explorations/perf-probes/unboxing-slice2/REPORT.md`, "For FACTS" · from `explorations/perf-probes/unboxing-sliceH/REPORT.md`, "For FACTS" · from `explorations/perf-probes/unboxed-store/REPORT.md`, "For FACTS" · commit `f4b461109` · by record pass over the unboxing probes (Opus): slice 2's hand-overs 2 and 4, slice H's 2, 4 and 6 and the store probe's 3, one subject: which boxes C2 removes in the step; the size limit's mechanism put in F-302 (cites [S13], [S1], [S68])

Report sections that the entry cites: [S69] `perf-probes/unboxing-slice2/REPORT.md`, "5. The bytes, the boxes left by site, the time's parts, T's reach"; [S67] `perf-probes/unboxing-sliceH/REPORT.md`, "6. The boxes left, by site, and the reach of the reads"; [S70] `perf-probes/unboxing-slice3/REPORT.md`, "6. The boxes left, by site"; [S51] `perf-probes/unboxed-store/REPORT.md`, "4. The measurements".

## F-502, added

- Size: at the base none; at the landing 2547 characters; now 2547 characters, over 600.
- Section now: "Execution model".

Now:

- F-502 **The team's traces of unboxing are a table of representations by type, a comment in the code generator, and a bytecode optimizer that does not run on today's class files.** The table, `compiler/optimization/Unbox.java`, lists what to unbox (a primitive, a singleton object, unboxed fields, and a `comprises` clause whose types are unboxable) with a JVM representation for each; it says nothing of generics, of instantiation or of arrays, and no code calls it (F-129). The comment, at the loads of an object factory's parameters, says "when we unbox, this will be type-dependent" (`compiler/codegen/CodeGen.java:6248`). The optimizer, `compiler/asmbytecodeoptimizer/`, reads a compiled jar, inlines native wrappers, removes pairs of boxing and unboxing calls by abstract interpretation (`DefUseChains.java`) and writes `optimizedbytecode_cache` (`bin/BytecodeOptimize`); its tests are switched off (F-185). Run on the expanded leaf of `Matrix.mul` at `RR64` in `ByteCodeOptimizer.optimize`'s order: `Inlining` stops with a `NullPointerException`, since it reads the compiler's prelude jars by a relative path (`Inlining.java:308-310`) and inlines only calls into `CompilerBuiltin` and `CompilerLibrary`; `AbstractInterpretation` throws "pushStack: … causes stack overflow" (`AbstractInterpretationContext.java:153`); `DefUseChains` marks no value boxed, and its removal is commented out (`DefUseChains.java:57`); the class written back fails ASM's `CheckClassAdapter`. The class loader's empty stub, `if (false)`, whose comment promises "all the magic expando-stuff" (`InstantiatingClassloader.getClass`), is in the loader's first commit, before generic instantiation was built; the expansion is in another method (F-18), and nothing read ties the stub to unboxing (inferred). The specification's future-work appendix summarises a note in which a `value` type is an unboxed type, and a field or an element of such a type carries no header (`Specification/appendices/future.tex:29-44`); the note itself is not in the tree. No source read states a design in which the class loader unboxes. So an unboxing pass on compiled bytecode cannot build on the optimizer as it is. Evidence: read in the code and in the git history; the optimizer's failures observed once, on one class, by a scratch harness (`perf-probes/unboxing-sliceH/TeamOptHarness.java`). Detail: `perf-probes/unboxing-plan/PLAN.md`, "5. The team's design: one design in two layers?"; `perf-probes/unboxing-sliceH/REPORT.md`, "The mechanism: the team's optimizer first, then ASM".

History blocks of the range:

- Written by record pass over the unboxing probes (Opus): 2026-12-12 05:57Z · added · from `explorations/perf-probes/unboxing-sliceH/REPORT.md`, "For FACTS" · from `explorations/perf-probes/unboxing-plan/PLAN.md`, "5. The team's design: one design in two layers?" · commit `f4b461109` · by record pass over the unboxing probes (Opus): slice H's hand-over 3, with the traces that F-18 held and the plan's reading of a third and a fourth; moved out of F-18, whose subject is instantiation, so that one entry owns the team's traces (cites [S1], [S71])
- Written by the gather: 2026-12-12 09:13Z · rewritten · by climb batch 41 gather: citation re-mapped: rungs K's and T's hunks above it in CodeGen.java (+203), read in git diff -U0 76ef521a45 HEAD

Report sections that the entry cites: [S71] `perf-probes/unboxing-plan/PLAN.md`, "5. The team's design: one design in two layers?"; [S72] `perf-probes/unboxing-sliceH/REPORT.md`, "The mechanism: the team's optimizer first, then ASM".

## F-503, added

- Size: at the base none; at the landing 2413 characters; now 2413 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-503 **The compiled checker instantiates a generic functional method's own and lifted static parameters in one substitution, renames the method's own parameters apart from the receiver's inferred static arguments and its type's lifted parameters apart from the static arguments written at its call, and checks a static argument written at a top-level call against its parameter's bounds.** Compiled path. So a call whose own static argument, inferred or written, has the name of one of the type's static parameters (`e := r` beside `Bx`'s own `r`, `glue[\r\](a, b)`) and a call whose receiver's static argument has the name of one of the method's own (`p := e` beside `glue[\nat e\]`) each compile and run, and `n[\String\]("d")` for `n[\T extends Number\](s: String): T` is refused, 'Ill-formed call of n: The static argument String does not satisfy the corresponding bound Number.', as is a written argument that breaks the function's own `where` constraint, which the function's arrow carries as a bound. Limits: a bound that names a static parameter the call writes no argument for, as a generic functional method's bound naming its type's parameter, is not checked (R-1465); walk runs a lone declaration's instance outside its bound at a top-level call (R-1467); the dotted call keeps its own check (`staticArgsMatchStaticParamsForApp`). The choice a later worker would get wrong: a renaming apart of the own parameters is keyed by the names that the solved receiver's arguments mention, after the solve (`inferStaticParamsHelper`, `renameApart`), not by the call's argument types. Tests: `compiler_tests/GenericObjectFunctionalMethodCompiled` (its `glueAt`, `productAt` and `glueWrittenAt`), `GenericFunctionalMethodReceiverArgOwnName`, `XXXStaticArgBoundTopLevelCall`, `XXXStaticArgWhereTopLevelCall`, `XXXStaticArgBoundAtCall`, `XXXStaticArgBoundNestedCall`. Evidence: observed in those tests' runs on `8d32d70a88`, and on `f9234b30f3` for `glueWrittenAt`; C5's quick check, `explorations/compile-ladder/plan-41/probes/composition/run3.sh <tree> c`, 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' at one thread and at four. Detail: `compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why"; the renaming apart at a written static argument, `compile-ladder/rung-checker-static-name-capture/SKEPTIC.md`, "3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)".

History blocks of the range:

- Written by the gather: 2026-12-12 08:56Z · added · from `explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-checker-static-name-capture/SKEPTIC.md`, "3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)" · by climb batch 41 gather: rung C's record.md, FACTS.md (cites [S10], [S73])

Report sections that the entry cites: [S10] `compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why"; [S73] `compile-ladder/rung-checker-static-name-capture/SKEPTIC.md`, "3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)".

## F-504, added

- Size: at the base none; at the landing 1201 characters; now 1201 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-504 **A name read through a template's `Id` gap is the gap's value, the use site's name, on both paths.** `Transform.forVarRef` substitutes an `Id` gap inside a `VarRef` and leaves the value out of the hygiene renaming (`ProjectFortress/src/com/sun/fortress/syntax_abstractions/phases/Transform.java:122-128`), as `renameId` does for a parameter gap. So `<[ (sameZZ32 n) ]>` reads the program's `n`, and `<[ ((fn k => (sameZZ32 n))(0)) ]>` at `shadowv⦇ k ⦈` reads the program's `k`, not the template's binder; a sub-language's reference need not be one grammar alternative per name. Limits: a name read through an `Id` gap as the whole template or parenthesised does not parse (R-202); a use that declares a name a second time in one scope is refused, 'Variable v is already declared.', by the rule that no other shadowing is permitted (`Specification/basic/declarations.tex:533`). Test: `one_library_tests/GrammarIdGapReadUse.test`, red on the base with the compiled checker's crash on the grammar api (F-492), green after; under walk the old code dies on its program, rc=1, and the new prints `PASS`. Detail: `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-12 08:58Z · added · from `explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: rung A's record.md, For FACTS (cites [S6])
- Written by the gather: 2026-12-12 08:58Z · rewritten · from `explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why" · by climb batch 41 gather: cut to its one subject, the Id gap's read (R-1177); the walks and the parentheses are F-492's and F-493's (cites [S6])

Report sections that the entry cites: [S6] `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why".

## F-505, added

- Size: at the base none; at the landing 1555 characters; now 1555 characters, over 600.
- Section now: "Execution model".

Now:

- F-505 **Under walk, every task keeps a pedigree, its place in walk's tree of tasks, as the compiled run time's tasks do, and `drandom` and `drandomZZ32` of the one library draw from it on both paths, the same at every schedule on each path.** Walk counts a child at each block of a `do … also do`, each element of a tuple, an operator's operands and a call's arguments where there are two or more, forked or run in sequence, and each spawned task; the compiled path keeps a group's first arm in its parent and forks arguments only where `ParallelismAnalyzer` marks them, so the two paths' draws differ (R-1469). The choice a later worker would get wrong: a change that runs a walk group in sequence must run each element in the child's place its task would take (`BaseTask.enterChildPlace`), or a draw depends on the schedule. Limits: a draw inside an `atomic` block that a conflict makes run again draws again, on both paths, and on the compiled path the later draws of its task move with it (R-1471, measured at four threads); read in the code and shown by no run: a top-level variable's initialiser draws in the place of the task that first reads it; the draws of a parallel range depend on its grain. Tests: `tests/DrandomScheduleFreeWalk`, `DrandomRangeWalk`, `DrandomSpawnWalk`, `one_library_tests/OneLibraryRunDrandomScheduleFree`; detail: `compile-ladder/rung-library-prelude-designs/REPORT.md`, "What changed and why", item 3; the draw in a retried `atomic` block, `compile-ladder/rung-library-prelude-designs/SKEPTIC.md`, "Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-12-12 09:00Z · added · from `explorations/compile-ladder/rung-library-prelude-designs/REPORT.md`, "What changed and why" · from `explorations/compile-ladder/rung-library-prelude-designs/SKEPTIC.md`, "Findings and fixes" · by climb batch 41 gather: rung P's record.md, For FACTS (cites [S22], [S74])

Report sections that the entry cites: [S22] `compile-ladder/rung-library-prelude-designs/REPORT.md`, "What changed and why"; [S74] `compile-ladder/rung-library-prelude-designs/SKEPTIC.md`, "Findings and fixes".

## F-506, added

- Size: at the base none; at the landing 2048 characters; now 2048 characters, over 600.
- Section now: "Execution model".

Now:

- F-506 **The one library's parallel splits stop at the run time's grain knob, `FORTRESS_LOOP_CHUNK`, 16 where unset.** `runtimeSystem/LoopChunk` reads the variable once, at least 1, and makes no task-runner group; `nativeHelpers/runtime.loopChunk()` answers it on both paths. The one library reads it once into `RangeInternals`' `grainSize` and `FortressLibrary`'s `matrixGrain`: a scalar or strided range of at most that many elements runs in sequence, and `Matrix.mul` runs a block of at most that many in each dimension as a leaf of nested loops that adds each result's products from left to right, as its recursion does, so values are the same to the bit. The compiler prelude's `parloop` reads it at each call and runs at most one more element in sequence. Limits: one value for every taker and every point of use (P-186); a parallel reduction over a strided range now adds each block from left to right where it split to single elements, so a floating-point result's last bits can differ from the base's (under walk `SUM[\RR64\][i <- 0:6:2]` over 10^16, 1, -10^16, 1 is `1.0`, the sequential sum, where the base gave `0.0`), and a scalar range's at a knob below 16 likewise; the product's values do not move; a value above the default was run only by the speed probe at 64 (no gain compiled); four threads at 16 unmeasured. The choice a later worker would get wrong: a test of parallelism needs a range longer than the knob (seventeen and more on the prelude), and a test that sets the variable sets it for the whole run. Evidence: `tests/GrainKnobDefaultWalk.fss`, `compiler_tests/GrainKnobDefaultCompiled`, `tests/ParRangeGrainWalk.fss`, `tests/StridedGrainWalk.fss`, `tests/MatrixProductLeafWalk.fss`, `one_library_tests/OneLibraryRunMatrixProductLeaf`; read in the code for the prelude's `parloop` beside the five respelled tests. Detail: `compile-ladder/rung-library-grain-knob/REPORT.md`, "1. What changed and why"; the strided floating-point sum and the knob below 16, `compile-ladder/rung-library-grain-knob/SKEPTIC.md`, "The fixes".

History blocks of the range:

- Written by the gather: 2026-12-12 09:01Z · added · from `explorations/compile-ladder/rung-library-grain-knob/REPORT.md`, "1. What changed and why" · from `explorations/compile-ladder/rung-library-grain-knob/SKEPTIC.md`, "The fixes" · by climb batch 41 gather: rung G's record.md, For FACTS (cites [S11], [S75])

Report sections that the entry cites: [S11] `compile-ladder/rung-library-grain-knob/REPORT.md`, "1. What changed and why"; [S75] `compile-ladder/rung-library-grain-knob/SKEPTIC.md`, "The fixes".

## F-507, added

- Size: at the base none; at the landing 1762 characters; now 1762 characters, over 600.
- Section now: "Execution model".

Now:

- F-507 **Compiled, a group's later arm is made a task only where it may fork; elsewhere it runs in line under a stand-in in its task's place in the pedigree.** `CodeGen.genParallelExprs` asks `BaseTask.armInLine()` at the group's start for each arm after the first that holds no `try`, `label` or `atomic`; where `forkIfProfitable` would not fork, always at one thread, it takes the arm's pedigree value there and makes no task, and runs the arm at its join under the worker's reusable `BaseTask.ArmInLine`, which takes the parent, transaction, depth, magic number and that value, and gives the task trace the arm's task class's name. The arm's code is compiled twice, and a later arm nested inside d - 1 later arms 2^d times, with a new task class for each copy of its enclosing arm (R-1475); each numeral place in it is one place, read by every copy (`CodeGen.placeOf`). Draws and every value are as before, and so is the trace, but for a nested later arm at one thread, which names its copy's task class (`$task2` where the base prints `$task1`); taking the value at the join changes the draws. Tests: `compiler/codegen/ArmInLineJUTest`, `compiler_tests/ArmInLineNumeralOnceCompiled`, `ArmInLinePedigreeCompiled`, `DrandomScheduleFreeCompiled`. The choice a later worker would get wrong: a lazy task must take its pedigree value where the task would have been made, and the trace's chain (`runtime.printTaskTrace`, which reads `BaseTask.parent`) must still name the task's class. Detail: `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "What changed and why"; the nested later arm, `compile-ladder/rung-compiled-arms-in-line/SKEPTIC.md`, "Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm".

History blocks of the range:

- Written by the gather: 2026-12-12 09:02Z · added · from `explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "What changed and why" · from `explorations/compile-ladder/rung-compiled-arms-in-line/SKEPTIC.md`, "Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm" · by climb batch 41 gather: rung T's record.md, FACTS.md (cites [S23], [S76])

Report sections that the entry cites: [S23] `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "What changed and why"; [S76] `compile-ladder/rung-compiled-arms-in-line/SKEPTIC.md`, "Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm".

## P-84, changed

- Size: at the base 1201 characters; at the landing 1294 characters; now 1294 characters, over 600.
- Section now: "Arrays and the model program".

At the base:

- P-84 **On the compiled path, the array of every number type is to be stored unboxed, in a Java array of its primitive type, and every array is to have the most efficient store that its element type allows; arrays keep the team's `nat` sizes in their types.** `RR64` goes in a `double[]`, `ZZ32` in an `int[]`, and so on, for each number type that has a Java primitive type; `RR64`'s `double[]`, the model's, is the first case. Why: a high-performance language cannot box its array elements, and the sizes are central to the team's design. So the storage and the sizes are one design: the sizes stay in the array types as `nat` static parameters, as the library's `Vector` and `Matrix` declare them, and the compiled checker checks them. The sizes do not wait while a first version of the store carries them only as run-time fields. Both halves follow the library's own patterns (P-27, on extending the library in its own way). The compiled checker checks `nat` static parameters (F-67). The class loader, as it makes a generic instance's class, only renames the type parameter, so it gives no instance a `double[]` field; a loader that would, way A4 of array decision A (P-85), is unmeasured (F-18).

Now:

- P-84 **On the compiled path, the array of every number type is to be stored unboxed, in a Java array of its primitive type, and every array is to have the most efficient store that its element type allows; arrays keep the team's `nat` sizes in their types.** `RR64` goes in a `double[]`, `ZZ32` in an `int[]`, and so on, for each number type that has a Java primitive type; `RR64`'s `double[]`, the model's, is the first case. Why: a high-performance language cannot box its array elements, and the sizes are central to the team's design. So the storage and the sizes are one design: the sizes stay in the array types as `nat` static parameters, as the library's `Vector` and `Matrix` declare them, and the compiled checker checks them. The sizes do not wait while a first version of the store carries them only as run-time fields. Both halves follow the library's own patterns (P-27, on extending the library in its own way). The compiled checker checks `nat` static parameters (F-67). The class loader, as it makes a generic instance's class, only renames the type parameter, so it gives no instance a `double[]` field; a loader that would, way A4 of array decision A (P-85), runs as a scratch prototype and is no faster than the `double[]` store chosen in `PrimitiveArray`'s field (F-497).

History blocks of the range:

- Written by coordinator: 2026-12-12 05:58Z · rewritten · from `explorations/perf-probes/unboxing-sliceH/positions-proposals.md`, "P-84, its last sentence" · by coordinator: a fact in its reason no longer true: slice 3 built and timed way A4 (F-497) (cites [S77])

## P-188, changed

- Size: at the base 930 characters; at the landing 982 characters; now 982 characters, over 600.
- Section now: "The one library and the compiled checker".

At the base:

- P-188 **The comparison's flip, the operator that turns `a CMP b` into `b CMP a`, is named `CONVERSE` in the one library, and its name `INVERSE` is renamed everywhere.** His words: "rename INVERSE to CONVERSE everywhere". `CONVERSE` is the team's later word: Steele renamed the operation in the compiler's prelude on 2011-07-15, with its rule stated, `CONVERSE (a CMP b) = (b CMP a)` (`LibraryBuiltin/CompilerBuiltin.fss:1426-1445`), where the interpreter's library spells it `INVERSE` (Jan-Willem Maessen, 2007-12-13; `Library/FortressLibrary.fsi:109`, `:117`, `:140`, `:151`, and about 33 uses outside the compiler's files). The specification names neither. In mathematics the converse of a relation swaps its operands, and an inverse undoes an operation. The team's test `library_tests/ComparisonTest1.fss` then runs on the one library as written. Detail: `compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, H12 and D3.

Now:

- P-188 **The comparison's flip, the operator that turns `a CMP b` into `b CMP a`, is named `CONVERSE` in the one library, and its name `INVERSE` is renamed everywhere.** His words: "rename INVERSE to CONVERSE everywhere". `CONVERSE` is the team's later word: Steele renamed the operation in the compiler's prelude on 2011-07-15, with its rule stated, `CONVERSE (a CMP b) = (b CMP a)` (`LibraryBuiltin/CompilerBuiltin.fss:1426-1445`), where the interpreter's library spells it `INVERSE` (Jan-Willem Maessen, 2007-12-13; `Library/FortressLibrary.fsi:109`, `:117`, `:140`, `:151`, and about 33 uses outside the compiler's files). The specification names neither. In mathematics the converse of a relation swaps its operands, and an inverse undoes an operation. With the comparisons' meet renamed `SQCAP` (P-189), the team's test `library_tests/ComparisonTest1.fss` then runs on the one library as written. Detail: `compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, H12 and D3.

History blocks of the range:

- Written by coordinator: 2026-12-12 05:57Z · rewritten · by coordinator: its sentence on ComparisonTest1 held only with the meet renamed too: his answer to item 659 (P-189)

## P-189, added

- Size: at the base none; at the landing 1236 characters; now 1236 characters, over 600.
- Section now: "The one library and the compiled checker".

Now:

- P-189 **The comparisons' meet, the operator that combines two comparisons axis by axis, is named `SQCAP` (⊓) in the one library, and its name `SYMMETRIC_PARTIAL` is renamed everywhere.** His words: "I concur with the recommended option 3: Rename SYMMETRIC_PARTIAL to SQCAP everywhere". `LessThan SQCAP EqualTo` is `LessThan`, and `LessThan SQCAP GreaterThan` is `Unordered`. `SQCAP` is the team's later word: the compiler's prelude declares it on `Comparison`, `Unordered`, `LessThan`, `GreaterThan` and `EqualTo` (`LibraryBuiltin/CompilerBuiltin.fss:1459-1460`, `:1482`, `:1514-1515`, `:1524`, `:1533-1534`), in the block that names the flip `CONVERSE` (P-188), where the interpreter's library spells the same declarations `SYMMETRIC_PARTIAL` (`Library/FortressLibrary.fss:145-146`, `:156`, `:192-193`, `:203-204`, `:218`); and the one library already names the `Maybe` types' meet `SQCAP` (`Library/FortressLibrary.fsi:1084-1177`). The rename reaches `Library/RangeInternals.fss`, whose ranges compare their corners by it. With P-188, the team's test `library_tests/ComparisonTest1.fss`, whose 16 asserts write `SQCAP` between comparisons, runs on the one library as written. Detail: `coordinator/climb-batch-41-review.md`, check 5.

History blocks of the range:

- Written by coordinator: 2026-12-12 05:57Z · added · from `explorations/coordinator/climb-batch-41-review.md`, "Check 5: the forks" · by coordinator: his answer to review-queue item 659, fork P0 of climb batch 41, at 05:5x UTC on 2026-12-12: option 3 (cites [S78])

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] explorations/perf-probes/unboxing-sliceH/REPORT.md, "For FACTS"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-sliceH/REPORT.md#For FACTS'`

explorations/perf-probes/unboxing-sliceH/REPORT.md:433-440, 6322 bytes, cut at 2500.

~~~~
## For FACTS

- **On the compiled path, a pass of the class loader over the library's code expanded at `T := RR64` (U: the generic `+`, `-` and juxtaposition at `RR64` replaced by the `double` helpers that `RR64`'s own declarations bind, the method's own `RR64` cells in double slots, and the reads and writes of a `__DefaultMatrix` over a specialised array, or of a `TransposedMatrix` of one, done on its `double[]` behind a type test) takes 2.6 ms (18 %) off C4's step and 2.4 ms (17 %) off C5's at one thread against slice 3's layout alone, and 2.5 and 2.0 ms (18 and 14 %) against F1, with the quick checks' values unchanged.** Limits: a scratch patch (`loader-unbox.patch`), not in the tree; its classes are a table (the closures of `Matrix.mul`, the `Matrix` springboard, `__DefaultMatrix`, `__DefaultVector` at `RR64`); nothing crosses a method unboxed; reads through the programs' views keep their call and box (28 and 39 % of the product's reads); four threads: 2.4 ms (12 %) for C4, within the spread for C5. With slice 2's Z: 4.3 and 3.4 ms (30 and 23 %) against the layout. The choice that it guards: decision B (P-85), whether the loader can derive the unboxed form of the library's `T`-typed code without written text; it can, and the derived form is faster than slice 2's written text at `RR64` (1.9 and 1.2 ms) and slower than slice 3's whole product in Java (7.2 and 5.7 ms). Evidence: `session.sh`, `summary.py` over five rounds (all of one sign at one thread), on slice 3's F1 tree at `21e272587a` with the floors' patches, boot 2026-12-12 02:08:46, the CPU of section 8, loads 4.2 to 14.6. Detail: sections 1, 3 and 4.
- **At `T := RR64`, the library's generic `+` and juxtaposition compile to dispatching functions (`the_function` of `FortressLibrary⚙$=+⟦RR64⟧✉…`, 783 bytes, and of `…juxtaposition⟦RR64⟧✉…`, 374 bytes) above HotSpot's `FreqInlineSize` of 325 bytes on JDK 25, and C2 does not inline them ("failed to inline: callee is too large", "hot method too big"), so every result of the generic product's arithmetic is a box; replacing the calls by the `double` helpers (U's rule a) takes 1.0 and 0.6 ms (7 and 4 %) off the step at one thread and 3.1 and 2.9 MB of `RR64` boxes a step.** Limits: read with `javap` in the expanded classes and in `-XX:+PrintInlining` of one run of C4's driver; JDK 25.0.5's default flags. The choice that it guards: slice 2's fact 2 ("C2 already removes the boxes of the reads and products") holds for text written at `RR
~~~~

## [S2] explorations/perf-probes/unboxed-store/REPORT.md, "8. Against the record"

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

## [S3] explorations/perf-probes/unboxing-slice3/REPORT.md, "For FACTS"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-slice3/REPORT.md#For FACTS'`

explorations/perf-probes/unboxing-slice3/REPORT.md:320-328, 5573 bytes, cut at 2500.

~~~~
## For FACTS

- **On the compiled path, the class loader can give `NativeArray`'s `PrimitiveArray⟦RR64,n⟧` a `double[]` field of the instance: a rewrite of the expanded class inside `InstantiatingClassloader.readAndExpandGenericThing`, before `defineClass`, loads, verifies and keeps every value of C4's and C5's compiled quick checks.** Limits: a scratch patch (`loader-layout.patch`, 266 lines of Java), not in the tree; `PrimitiveArray` at `RR64` only; W1's three semantics dropped (a transaction over an element refused, the once-only initialisation and the error at an unwritten element); the class keeps `T`'s boxed descriptors, so every read still makes a box (`RR64` boxes 26.1 and 25.6 MB a step against F1's 10.4 and 10.3). The choice that it guards: F-18 says that such a loader (way A4 of decision A) "does not exist and is unmeasured"; it is now prototyped and measured, so F-18's sentence is out of date (evidence below). Evidence: 7 of 7 at one and four threads with the floor's lines byte for byte, `StoreCheck.fss` 'ALL PASS', at `21e272587a` with the floors' patches, the machine of section 8. Detail: sections 2 and 4.
- **Decision A's layout figure: on F1, the specialised instance's field with the boxed store's access costs (Lv) against W1's store behind the trait (S), at the same boxes, differs by less than five rounds' spread for C4 at one and four threads and for C5 at one thread; C5 at four threads is 1.16 ms (8 %) faster in all five.** Number: the median of five paired differences of the fastest steady step: −0.06, −0.32, −0.45, −1.16 ms. Limits: two boots of one CPU model, loads 2.3 to 11.4, `nice -n 19`; F1 only for the five rounds (F0+Lv against F0 is in section 1). The choice that it guards: taking A4 for speed over W1, or the reverse; the figure says neither is faster on three of four. Evidence: `session.sh`, `table.py` over rounds 1 to 5, at `21e272587a` with the floors' patches, the machine of section 8. Detail: section 1.
- **The boxed store's semantics (a volatile access and the current transaction asked at each element access) cost 11 to 14 % of microGPT's compiled step at one thread, against plain access with the same boxes** (Lp against Lv: 1.97 ms of C4's, 1.45 ms of C5's, each of the ten pairs of one sign); at four threads 7.7 % for C4 (four of five rounds) and within the spread for C5. Limits: as above; the store takes no part in a transaction in either form (the programs open none). The choice that it guards: what keeping
~~~~

## [S4] explorations/perf-probes/unboxing-slice3/REPORT.md, "Decisions"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-slice3/REPORT.md#Decisions'`

explorations/perf-probes/unboxing-slice3/REPORT.md:299-310, 3563 bytes, cut at 2500.

~~~~
## Decisions

1. **The hook is in `readAndExpandGenericThing`, not in the team's stub.** The stub (`InstantiatingClassloader.java:168-172`) is in `getClass`, which reads a class's bytes; expansion happens in `loadClassHoldingLock`'s branches, which all reach `readAndExpandGenericThing` (`:471-495`). Alternatives: the stub, which sees no instance's arguments; a rewrite inside the `Instantiater`'s visitor, which renames one instruction at a time. The plan names the method (section 4, "L"); no decision of the curator covers it.
2. **L rewrites the expanded class with ASM's tree API, finding the store's methods by what they call**, not by their names: a body that calls `FJavaArrayStore.get`, `put` or `init` is replaced, one that only reads `mem` throws, the constructor's two instructions are replaced. Alternative: the method names, which carry the code generator's marks for a body and its wrapper; the calls are what the template's source fixes (`NativeArray.fss:15-25`).
3. **N's operands are read three ways** (section 3, item 1): the plan's test reaches no product, so the nearest step that still measures N widens it. Alternatives: time N as the plan states it, which would time F1+Lv with a type test; or read the programs' views, which a library table cannot name. Chosen: the library's own layouts read directly, any other matrix gathered through its `get`. No decision of the curator covers it.
4. **N rewrites `mul`'s closure template before its expansion**, since the springboard holds no body of `mul` (section 3, item 2); copying the template's own `matrix` and `CONST` instructions lets the expansion rename them, so N's code names no instance.
5. **N's product neither forks nor reads through a volatile access**: it is one Java loop per product, as the whole leaf is one Fortress loop, with one transaction check and a full fence. Alternatives: fork the Java product (a grain), or read through `getD` (the form Lv). The plan compares N with the whole leaf, "one leaf in both" (section 4).
6. **B1 is repaired onto the leaf** (section 3, item 3), keeping the order of the additions; the brief and the plan ask for F1+B1 as an anchor, and `arith.patch`'s own leaves are not reached on F1.
7. **The element-wise operations were built** (`loader-ops-ew.patch`), since F1+Lv+N is faster than F1 at `whole` (section 1), which the plan's stop rule makes the condition for going on; only where both operands (or `self`, for `scale`) are `__DefaultMatrix` objects over specialised arra
~~~~

## [S5] explorations/perf-probes/unboxing-slice3/REPORT.md, "The hook (`loader-layout.patch`, kept for slice H)"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-slice3/REPORT.md#The hook (`loader-layout.patch`, kept for slice H)'`

explorations/perf-probes/unboxing-slice3/REPORT.md:52-60, 1373 bytes.

~~~~
### The hook (`loader-layout.patch`, kept for slice H)

Two calls in `InstantiatingClassloader.readAndExpandGenericThing` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java:471-495` at `21e272587a`), the one method through which every generic class and generic function's closure is expanded from its template:

    templateClassData = RR64Specialiser.beforeExpansion(dename, xlation, templateClassData);   // before the Instantiater renames
    ...
    classData = RR64Specialiser.afterExpansion(dename, xlation, classData);                    // before defineClass

`dename` is the instance's demangled name and `xlation` maps the template's static parameters to the instance's arguments. Both calls return their bytes unchanged unless `-Dfortress.ub3.layout=v` or `=p` is given, so one shadow serves every variant. At `RR64` the argument reads `T=com/sun/fortress/compiler/runtimeValues/FRR64` (logged with `-Dfortress.ub3.log=true`: `[ub3] expand NativeArray$PrimitiveArray⟦…FRR64,4192⟧ {T=com/sun/fortress/compiler/runtimeValues/FRR64, s0=4192}`). The team's stub (`InstantiatingClassloader.java:168-172`, `if (false) { // Here will go all the magic expando-stuff. }`) is in `getClass`, which reads a class's bytes from the jar; the expansion is not there, so the hook is put where the expansion is, and the stub is left as it is.
~~~~

## [S6] explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md, "1. What changed and why"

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

## [S7] explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md, "F-58's command, step by step"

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

## [S8] explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md, "3. The APL program compiled"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md#3. The APL program compiled'`

explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md:90-99, 890 bytes.

~~~~
## 3. The APL program compiled

`explorations/compile-ladder/plan-41/probes/composition/run3.sh /home/user/fortress-grammar-templates-compiled a` on step 2's tree (`e321abaa76`): the APL program links (`== link MicroGptAplQuick`, rc=0) and runs past its loader and corpus checks to R-1435, K's wall:

    loader: max |P - P0| over 4192: diff 0.0 PASS
    corpus: max |row - golden| over documents 0..15: diff 0.0 PASS
    FAIL: Can't assign indexed with bounds ([0,1,2,3,... 15] BY [0,1,2,3,... 15])
    rc=1 secs=54

C4 stops at the same message (R-1435) and C5 at R-1436 ('Unable to read serialized data for MicroGpt?$juxtaposition…'), as on the base. On the final code (`23a8cdb106`, `run3.sh <tree> final`) the same: the APL program's link rc=0, its loader and corpus checks `PASS`, then 'FAIL: Can't assign indexed with bounds ([0,1,2,3,... 15] BY [0,1,2,3,... 15])', 'rc=1 secs=49'.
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

## [S10] explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md:13-28, 5689 bytes, cut at 2500.

~~~~
## 1. What changed and why

Three rows, each with its test first and its own commit, then a fourth commit for R-470's message.

**R-1436, one substitution (`9c88d1a970`).** `isDynamicallyApplicable` (`scala_src/useful/STypesUtil.scala:1341`) instantiated an overloading's own static parameters at the call's own static arguments and then its type's lifted parameters at the receiver's, by name, in two passes, so an own argument named like a lifted parameter (`e := r` beside `Bx`'s `r`) was replaced again, the instantiated domain no longer lay above the call's, the call kept no overloading, and the code generator named a template of the calling component that no jar holds. It now makes one call, `staticInstantiationLiftedAndUnlifted` (`:730`), which pairs each list with its own parameters as `staticInstantiation` does and replaces both in one pass; the replacement is factored out of `staticInstantiation` as `replaceStaticParams` (`:747`). This is the probe's patch, applied unchanged (fork C1). Test: `compiler_tests/GenericObjectFunctionalMethodCompiled` gains `glueAt` and `productAt`, each call's static argument `e` named `r`, asserting 3 and 13; I dropped the probe's second comment line, so that the file keeps one comment line.

**R-1458, the method's own parameters renamed apart (`ef349c1fe0`).** `inferLiftedStaticParams` (`:1259`) solves the receiver's static arguments and `inferStaticParamsHelper` (`:1126`) puts them, in its step 7, into the method's arrow, which still binds the method's own static parameters; a receiver's argument named like one of them (`p := e` for `glue[\nat e\]` called in `glueAt[\nat e, nat m\]`) was captured, and the checker refused the call, '[\nat e\](Bx[\p,r\], Bx[\r,e\])->Bx[\p,e\] is not applicable to an argument of type (Bx[\e,m\], Bx[\m,4\])'. `inferStaticParamsHelper` now takes `renameApart` (default false); where it is set, a parameter left uninferred whose name a solved argument mentions is renamed to a fresh name first, at its binder and at each occurrence (`renameStaticParamsApart`, `:1216`, as `instantiateMethodApart` renames a dotted method's own parameters, `:2227`). `inferLiftedStaticParams` sets it (`:1283`). Test: `compiler_tests/GenericFunctionalMethodReceiverArgOwnName` (compile, link, run), the probe's `XXX` program under a plain name; walk runs it, 'PASS', rc 0.

**R-470, a written static argument against its bounds (`f4be6a26b6`, `8d32d70a88`).** The `FunctionalRef` case of the checker (`scala_src/typechecker/
~~~~

## [S11] explorations/compile-ladder/rung-library-grain-knob/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-grain-knob/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-library-grain-knob/REPORT.md:11-42, 5814 bytes, cut at 2500.

~~~~
## 1. What changed and why

| commit | change |
|---|---|
| `3f562f008e` | The knob: `runtimeSystem/LoopChunk` reads `FORTRESS_LOOP_CHUNK` once, 16 where unset, a value below 1 read as 1, and makes no task-runner group; `nativeHelpers/runtime.loopChunk()` and `FortressExecutable.loopChunk` read it. Tests `tests/GrainKnobDefaultWalk.fss`, `compiler_tests/GrainKnobDefaultCompiled`. |
| `01999eef00` | The scalar range: `RangeInternals`' `grainSize` is the knob, read once through a private binding `grainKnob` (`Library/RangeInternals.fss:21-23`). `tests/ParRangeGrainWalk.fss` reads the knob through its own binding, so its order checks hold at the knob's value. |
| `627ba1be80` | The strided ranges: each of `StridedFullParScalarRange`'s four `lop` functions runs a block of at most `grainSize` elements as the sequential strided range, from `hi` down for a negative stride (`Library/RangeInternals.fss:1575`, `:1597`, `:1620`, `:1646`). Test `tests/StridedGrainWalk.fss`. |
| `0ec18b6e00` | The matrix product: `private matrixGrain: ZZ32 = matrixGrainKnob()` before `trait Matrix` (`Library/FortressLibrary.fss:3127-3129`), and `mul`'s local `leaf`, run by `mm` and `mma` where every dimension is at most `matrixGrain` (`:3155-3175`, `:3202-3203`). Tests `tests/MatrixProductLeafWalk.fss`, `one_library_tests/OneLibraryRunMatrixProductLeaf`. |
| `284d39a074` | Five compiled tests whose parallel loop ran over at most seventeen elements loop over a longer range (section 6). |
| `80544f8ba2` | R-609: the axis's `narrowToRange` completes an implicit `:b:c` as `l:b:c` through a private `leftCompleted`, at ranks 1, 2 and 3. The promoted `tests/SubscriptImplicitStridedRange.fss`, with cases of rank 2 and 3 added. |
| `063b6ffdc8` | R-609's team test: `tests/RangePrototype.fss`'s loop "nonempty indexed" expects the completed range's bounds error and intersection (section 6). |
| `cb726a8a86` | R-522: `ScalarRange.check` compares the bounds' residues, `FullScalarRange.imposeStride` tests the stride's sign against `r > l` and takes the last element from the residues, `StridedFullScalarRange.size` counts the strides through a private `stridesBetween`. The promoted `tests/StridedSpanWalk.fss`. |

**The knob as made.** `LoopChunk.value` is `FORTRESS_LOOP_CHUNK` parsed once, 16 where the variable is unset, at least 1 (`ProjectFortress/src/com/sun/fortress/runtimeSystem/LoopChunk.java:12-24`). Readers: `nativeHelpers/runtime.loopChunk()` (`ProjectFortress/src/com/sun/fortress/nativeHelpe
~~~~

## [S12] explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md, "R-640, run once after the fix"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md#R-640, run once after the fix'`

explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md:119-127, 1054 bytes.

~~~~
## R-640, run once after the fix

Its row's command: `library_tests/TimingRungT.fss` compiled, its run step at `FORTRESS_THREADS=4` with `JAVA_FLAGS` unset (`bin/run`'s `-Xmx1536m`, the JVM's default 1 MB thread stacks), twelve runs on the base's code (`old-fortress.sh /home/user/fortress-base41 <tree>/tmp/old-caches`) and twelve on the tree, each `StackOverflowError` counted:

    before run1 rc=0 StackOverflowError-lines=0 PASS=1   ... before run12 rc=0 StackOverflowError-lines=0 PASS=1   (12 of 12 pass)
    after run1 rc=0 StackOverflowError-lines=0 PASS=1    ... after run12 rc=0 StackOverflowError-lines=0 PASS=1    (12 of 12 pass, 81d263d543)
    after-final run1 rc=0 StackOverflowError-lines=0 PASS=1 ... after-final run12 ... PASS=1                        (12 of 12 pass, 182e188f7e)

The overflow does not reproduce on the base at `76ef521a45`, at a load of 4 to 10 on four CPUs: the cause that the row names was gone before this change, so the change did not remove it, and the row does not close (a note with the counts in `record.md`).
~~~~

## [S13] explorations/perf-probes/unboxing-slice2/REPORT.md, "For FACTS"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-slice2/REPORT.md#For FACTS'`

explorations/perf-probes/unboxing-slice2/REPORT.md:398-405, 5801 bytes, cut at 2500.

~~~~
## For FACTS

1. **In microGPT's unhacked compiled programs no library matrix product has two `__DefaultMatrix` operands: every product has a `TransposedMatrix` operand or one of the program's own matrix views, and the weights are such views.** C4's views are `PView` (its weights, over the flat parameter array), `UnheadsView`, `PlaneView` and `Diag` (`explorations/run-c4/src/FlatArrays.fss:36-105`); C5's are `Window` (its weights, over θ), `Diag` and `Select` under its trait `ReadOnly` (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:28-47`). A step has 47 products in C4 and 23 in C5; of them 5 and 7 are a `__DefaultMatrix` by the transpose of a `__DefaultMatrix`, and no other pair of library matrices occurs. Limits: counted at one step of each program, on F0's code with T's diagnostic device (`text-f0` with a print in each arm), on the compiled path. The choice it guards: a design that specialises the product by the operands' library classes (W2, W3, T, B1 by the operands' stores) reaches only those products; a product of weights needs the program's views to expose a store, or the views to be library matrices. Evidence: section 2, item 1 (commands and counts). Detail: section 2.
2. **On the compiled path, where the product's text is written at `RR64` (reads by direct natives, `RR64` operators), C2 already removes the boxes of the reads and of the products; what stays is one box per write of the mutable sum's cell, and the code generator's rule within one method (G) removes nothing more.** Under S+T no box of T's reads appears in the recordings (no site at `arrayOps.getElementRR64`'s wrapper), and G moves the sum's box from the `doubleAdd` wrapper to the cell (C4 2.13 MB, C5 1.34 MB a step, class "cell"); RR64 boxes a step: C4 25.2 → 25.0 MB, C5 23.5 → 25.4 MB (one recording each, ±2 MB between recordings). This measures F-11's claim (escape analysis removes every temporary box within C2's inline depth; one box stays per assignment to a mutable variable) on microGPT's product. Limits: the product written at `RR64` reaches 5 and 7 products a step (fact 1); one thread; boot of section 7. Evidence: `perstep.py` on `jfr-c[45]-f1ST*.breakdown` (section 5); the bench and the step timings (section 1). Detail: sections 1 and 5.
3. **On the product written at `RR64` alone, keeping its sum in a double slot (M) and its indices in ints (Z) speeds it beyond G, and G's own gain there depends on the session.** `ProductBench.fss` (a 16×16 matrix by the transpose of
~~~~

## [S14] explorations/perf-probes/unboxing-slice2/REPORT.md, "2. Where the plan met the code differently, and the step taken"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-slice2/REPORT.md#2. Where the plan met the code differently, and the step taken'`

explorations/perf-probes/unboxing-slice2/REPORT.md:159-174, 5227 bytes, cut at 2500.

~~~~
## 2. Where the plan met the code differently, and the step taken

1. **No product of the programs has two `__DefaultMatrix` operands.** The plan's T reaches the product "where the result and both operands are `__DefaultMatrix` over `RR64` element stores" (PLAN.md, section 3). In the unhacked programs every library product has a transposed operand or an operand of the program's own: C4 declares `Diag`, `PView` (its weights, views of the flat parameter array), `UnheadsView` and `PlaneView` as objects that extend `Matrix` (`explorations/run-c4/src/FlatArrays.fss:36`, `:53`, `:93`, `:105`); C5 declares `Diag`, `Select` and `Window` (its weights, views of θ) under its trait `ReadOnly`, which extends `Matrix` (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:28-47`). The library itself has two: `__DefaultMatrix` and `TransposedMatrix` (`Library/FortressLibrary.fss:3245`, `:3253` on the floor). With T as written first, a C4 run of 3 steps called `isRR64Elements` 0 times, and so did C5 (a counting copy of `arrayOps` first on the class path). A diagnostic library that prints each branch of the device (`text-f0` with a print in each arm, F0 tree, one step):

   | one step | products | both library matrices, left default and right transposed (T taken) | left a program view | right a program view, or its transpose |
   |---|---|---|---|---|
   | C4 | 47 | 5 | 28 (+3 whose transpose is of a view) | 11 |
   | C5 | 23 | 7 | 2 (a transpose of a view) | 14 |

   **The step taken:** T's product takes strided stores: an operand is a `__DefaultMatrix` (element (i,j) at `i s1 + j`) or a `TransposedMatrix` of one (at `i + j s0`), and `mul`'s device has four arms for the four pairs (`text-f1.patch`). It reaches 5 of C4's 47 products a step and 7 of C5's 23. The products of the weights, which are program views, keep the generic body under every variant. No library text can reach them: the library cannot name the programs' types.
2. **B1 does not apply to F1.** `arith.patch` edits `mma`'s and `mm`'s k = 1 leaves, which F1's grain of 16 never reaches (a block of i j k ≤ 16 multiply-adds runs `leaf`). **The step taken:** `arith-f1.patch` is `arith.patch` with its `mul` hunk moved into F1's `leaf`: the store's `mulRR64` for the first product of an element (or `fmaRR64` when `acc`), then `fmaRR64` for each further product, which adds in the leaf's order, so no value moves.
3. **F1's leaf accumulates in a mutable local.** The plan says that under G "the leaf then compiles to two unb
~~~~

## [S15] explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md, "R-1395, the checker's half"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md#R-1395, the checker's half'`

explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md:35-37, 481 bytes.

~~~~
### R-1395, the checker's half

`domainApart` read a method's own static parameters by `getStaticParameters(f, false)`, so `O`'s `m[\U\](u: U) where { U extends A }` had the domain `[\U\]U` and did not lie below `T`'s `[\U extends A\]U`: 'The inherited abstract method m[\U extends A\](u:U):String from the trait T has no concrete implementation in the object O'. It now reads them as the overloading check does (F-250), and the program compiles and runs. Walk's half is rung W1's.
~~~~

## [S16] explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md:22-34, 4561 bytes, cut at 2500.

~~~~
## 1. What changed and why

**R-786, bounds that exclude.** The exclusion test's bounds reading (`TypeSchemaAnalyzer.emptyWithBounds`, called by `meetEmptyWithBounds` from `OverloadingOracle.excludes`, `ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala:367`) unifies the meet of `[\T extends Red\]Box[\T\]` and `[\U extends Blue\]Box[\U\]` into one parameter bounded by both, and then asked only whether the body is below Bottom; `Box[\T'\]` is not, so the pair stayed refused, 'Invalid overloading of tint'. Now each disjunct is also empty where a parameter of the bounds substitution has bounds whose meet is Bottom (`noInstance`, `TypeSchemaAnalyzer.scala:529-536`): no static argument is Bottom (P-48; `Papers/Variance/rules.tex:159`, the E-Sub premise `γ ≠ Bottom`), so the existential has no instance. `XXXExclusionBoundsMeetAtObject`, whose bounds `A` and `B` meet at an object `C`, stays refused.

**R-1037, a method redeclared on a second path.** `checkProvider` read each dotted method's arrow with its self type as receiver (`toMethodArrows`); in a self-typed trait that is `P[\O\] & O`, so `Top[\Second\].m` and `Again[\Second\].m` had equivalent arrows, and the No Duplicates test in `checkOverloading` refused them, 'There are multiple declarations of m with the same parameter type: (Second)'. Each dotted arrow now keeps beside it, by identity, its arrow with the plain declaring type as receiver (`toMethodArrowsWithReceivers`, `withDeclaredReceiver`, refactored out of `declaredReceiverArrow`); two equivalent arrows whose plain receivers are strictly ordered are no duplicates, and their return types are checked on the plain receivers, one way (`lowerByReceiver`, `OverloadingChecker.scala:257-273`, `:724-725`, `:784-786`). The plain diamond already passed so, the receivers `Top` and `Again` being ordered. The brief cites `OverloadingChecker.scala:329`; that line is `checkDuplicatesBesideLibrary`'s message, against the library; the refusal of the diamond is `checkOverloading`'s, at `:682` on the base, found by its words.

**R-871, a where-bounded static parameter.** The overloading check built a functional's arrow from its header's static parameters alone (`getStaticParameters`), so `h[\U\](u: U) where { U extends A }` beside the same with `B`, `A excludes { B }`, read as two declarations at `U`, 'There are multiple declarations of h'; R-1314's pair `f[\T\](x: T) where { T extends A }` beside `f[\U\](x: U)` likewise. `boundedStat
~~~~

## [S17] explorations/perf-probes/bound-any-compiled/REPORT.md, "The shapes by setting"

`facts-extract.sh 'doc:explorations/perf-probes/bound-any-compiled/REPORT.md#The shapes by setting'`

explorations/perf-probes/bound-any-compiled/REPORT.md:44-80, 4082 bytes, cut at 2500.

~~~~
## The shapes by setting

Each shape was written twice: U has no `extends` clause, and A has `extends Any` written, as a control. W writes the static argument and I leaves it to inference. "AME" stands for `AbstractMethodError`, "CCE" for `ClassCastException`, and "refused" for a checker error. Every program that compiled also loaded its classes; a failure is named where it happened.

| shape | U under (i) | A under (i) | U and A under (ii) |
|---|---|---|---|
| `id` at a pair, W | compiles (R-470), runs `id pair:  3   4` | runs | both run, `id pair:  3   4` |
| `id` at a pair, I | refused at the binding below the call: 'Right-hand side has type IntLiteral, but left-hand side is a tuple of 2 variables.' The call took `id(3)` (R-691, below) | runs | both run |
| `id` at an arrow, W | compiles (R-470), runs `id arrow:  4` | runs | both run |
| `id` at an arrow, I | refused: '[\T extends Object\]T->T is not applicable to an argument of type ZZ32->ZZ32.' | runs | both run |
| `id` at `()`, W | compiles (R-470), dies AME (R-339) | dies AME | both die AME |
| `id` at `()`, I | refused: '... not applicable to an argument of type ().' | dies AME | both die AME |
| `Box` at a pair, W | refused: 'Ill-formed type: Box[\(ZZ32, ZZ32)\] The static argument (ZZ32, ZZ32) does not satisfy the corresponding bound Object.' | runs `box pair:  3   4`, `box type:  Box[\(ZZ32,ZZ32)\]` | both run, same output |
| `Box` at a pair, I | refused: 'Right-hand side has type IntLiteral, ...' (R-691) | runs, `box type:  Box[\(IntLiteral,IntLiteral)\]` | both run, same output |
| `Box` at an arrow, W and I | refused (ill-formed type; not applicable) | runs `box arrow:  4`, `Box[\ZZ32->ZZ32\]` | both run |
| `Box` at `()`, W and I | refused | dies AME | both die AME |
| trait `Holder` extended at a pair, an arrow, `()` | refused, 2 errors each: 'Ill-formed type: Holder[\(ZZ32, ZZ32)\]' and the like | all run: `trait pair:  3   4`, `trait arrow:  4`, `trait unit: done` | all run |
| `over[\T\](x: T)` beside `over(x: String)`, at a pair | refused at `over(p)`, line 11: '[\T extends Object\]T->String is not applicable to an argument of type (ZZ32, ZZ32).' Lines 10 (`over((3, 4))`) and 12 (written) pass | refused: 'A functional which takes a single parameter of a parametric type bound by Any cannot be overloaded.' | U runs: `over String:  String`, then `generic` for the literal pair, the pair variable and the written pair. A is refused as under (i) |
| the same overload, at an arrow and at `()
~~~~

## [S18] explorations/perf-probes/unboxing-sliceH/REPORT.md, "7. The time's parts, and why the arithmetic rule gains"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-sliceH/REPORT.md#7. The time's parts, and why the arithmetic rule gains'`

explorations/perf-probes/unboxing-sliceH/REPORT.md:237-296, 7025 bytes, cut at 2500.

~~~~
## 7. The time's parts, and why the arithmetic rule gains

Execution samples of the worker thread, each put in one part by its leaf frame (`jfr-breakdown.py`, slice 3's rules: store holds the specialised array's helpers, box a payload's construction, mulrec the product's own closures, libclos the library's other closures, libobj its other objects' methods), then the inclusive shares of four operations (a sample counts for each on its stack); one thread, the recordings of section 5 (`parts.py`). For slice 2's S+T+G the product's closures are those of its text and of the generic product (`fn@3134|3152|3179|3278|3296|3324` in its library, whose text moves the generic product's lines).

**C4**: % of the worker's execution samples, one thread

| part | F1 | S | Lv | LvUa | LvUac | LvU | LvUi | LvUZ | LvUiZ | LvUall | Uac | STG | LvN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lookup | 1.8 | 1.8 | 1.8 | 1.6 | 1.9 | 2.6 | 1.5 | 2.9 | 2.7 | 2.4 | 1.8 | 2.0 | 4.0 |
| stm | 1.0 | 1.5 | 0.1 | 0.1 | 0.1 | 0.7 | 0.1 | 0.2 | 0.0 | 0.1 | 0.8 | 2.5 | 0.1 |
| store | 27.7 | 8.0 | 16.4 | 16.7 | 15.5 | 15.2 | 18.4 | 15.0 | 14.9 | 17.1 | 30.0 | 7.5 | 3.4 |
| box | 16.4 | 28.6 | 28.5 | 27.8 | 29.3 | 29.6 | 34.5 | 27.5 | 28.5 | 30.2 | 16.6 | 23.6 | 32.1 |
| types | 2.9 | 2.8 | 2.7 | 2.4 | 2.4 | 2.9 | 2.4 | 2.3 | 3.2 | 2.8 | 2.3 | 2.6 | 5.7 |
| forkjoin | 0.8 | 0.6 | 0.8 | 0.7 | 0.9 | 0.8 | 0.6 | 1.1 | 0.9 | 1.2 | 0.9 | 0.6 | 1.0 |
| numbers | 2.6 | 1.3 | 1.7 | 1.5 | 1.3 | 1.1 | 1.1 | 3.1 | 3.4 | 2.2 | 1.6 | 1.1 | 1.9 |
| mulrec | 16.4 | 17.1 | 18.0 | 20.2 | 17.8 | 17.5 | 19.3 | 19.3 | 17.6 | 18.7 | 14.2 | 18.9 | 0.0 |
| nops | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 3.8 |
| libclos | 8.1 | 5.8 | 5.6 | 6.3 | 5.7 | 5.8 | 6.3 | 7.5 | 7.4 | 5.8 | 8.4 | 6.4 | 12.6 |
| libobj | 9.0 | 18.8 | 9.1 | 10.1 | 10.9 | 6.6 | 4.7 | 6.4 | 5.3 | 7.0 | 11.3 | 19.8 | 8.2 |
| program | 1.5 | 1.4 | 2.0 | 1.4 | 2.2 | 2.8 | 2.7 | 2.6 | 3.2 | 1.9 | 1.8 | 1.5 | 3.0 |
| jdk | 8.6 | 9.0 | 9.0 | 7.6 | 8.4 | 10.9 | 5.7 | 9.6 | 9.8 | 8.0 | 7.5 | 9.9 | 19.5 |
| other | 3.3 | 3.2 | 4.4 | 3.7 | 3.6 | 3.3 | 2.6 | 2.4 | 3.0 | 2.7 | 3.0 | 3.5 | 4.6 |
| product, inclusive | 54.6 | 58.5 | 59.2 | 59.3 | 57.2 | 52.5 | 62.4 | 50.2 | 48.6 | 57.4 | 57.7 | 55.9 | 7.0 |
| Adam, inclusive | 10.3 | 10.8 | 9.9 | 11.3 | 11.3 | 11.7 | 10.5 | 13.5 | 14.3 | 10.9 | 10.8 | 11.0 | 25.6 |
| row lift, inclusive | 9.6 | 8.7 | 9.1 | 9.5 | 9.0 | 10.0 | 8.7 | 10.9 | 11.2 | 9.6 | 9.1 | 9.9 
~~~~

## [S19] rung-array-store/REPORT.md, "Decisions"

`facts-extract.sh 'doc:rung-array-store/REPORT.md#Decisions'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 362 bytes, about 300 tokens.
Asked for, and where it is:
  doc:rung-array-store/REPORT.md#Decisions                   NOT FOUND: no such file: rung-array-store/REPORT.md
Not found (1): doc:rung-array-store/REPORT.md#Decisions -> no such file: rung-array-

## [S20] explorations/compile-ladder/rung-array-store/REPORT.md, "What changed and why"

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

## [S21] explorations/perf-probes/unboxed-store/REPORT.md, "2. The ways"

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

## [S22] explorations/compile-ladder/rung-library-prelude-designs/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-prelude-designs/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-library-prelude-designs/REPORT.md:11-21, 4097 bytes, cut at 2500.

~~~~
## What changed and why

1. **`INVERSE` is `CONVERSE` everywhere (P-188), commit 080ccf9dd6.** The operator that turns `a CMP b` into `b CMP a` is renamed at 46 lines: the one library's comparison traits in the api and the component, `Range`'s `FORWARD_CMP`, `FlatString`'s two `CMP` bodies, `Relation`'s flip and its two uses, `Compiled17ee`'s copy of the comparison traits, the three walk tests, and the two team files that no suite runs. Every value is kept: each renamed line computes what it computed. `git grep -nw INVERSE -- . ':!explorations'` now prints only `ProjectFortress/third_party/unicode/UnicodeData.500.txt`, where `INVERSE` names characters, and the rendered specification under `docs/` ("Sentences of the specification made false").
2. **`drandom` and `drandomZZ32` are the one library's (P-187), commit 7019d9c4ee.** Declared beside `random` at the prelude's headers (`Library/FortressLibrary.fsi:2729-2735`): `drandom(i: RR64): RR64` a `builtinPrimitive` binding of `nativeHelpers.DeterministicRandom.deterministicRandomDouble`, and `drandomZZ32(x: ZZ32): ZZ32 = __drandomBetween(0, x)`, the prelude's body, over a binding private to the component of `deterministicRandomInt` (`Library/FortressLibrary.fss:4841-4844`). The helper's Java is the team's; the two bindings are the library's 402nd and 403rd, both helpers.
3. **Walk's tasks keep the pedigree, and `drandom` runs under walk, commit 873cef6244.** On the base the helper casts the current thread to the compiled `FortressTaskRunner` (`DeterministicRandom.java:53` at 76ef521a45), so a call under walk ends the run. Now:
   - `interpreter/evaluator/tasks/BaseTask.java:38-64`: `BaseTask.Pedigree`, the compiled task's four values (depth, the next magic number, gamma, the dot product) with the compiled task's arithmetic: `primordial()` (`:51-53`), `child()`, which advances the place's gamma by one magic number and gives the child's (`:56-59`), and `makeNewRandom()` (`:61-64`).
   - Where a child takes its place: `BaseTask(BaseTask p)` takes `p.pedigree.child()` (`:77`), so a `TupleTask` (`TupleTask.java:27-28`) takes the next child's place of the task that makes it: one for each block of a `do … also do` with two or more blocks (`Evaluator.forDo`, `Evaluator.java:272-285`, unchanged), and one for each element of a tuple, an operator's operands or a call's arguments where `TupleTask.worthSpawning` judges it worth it (`Evaluator.java:371-376`). `BaseTask()` gives a task made on a walk thread, a spawned tas
~~~~

## [S23] explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md:13-24, 4616 bytes, cut at 2500.

~~~~
## What changed and why

Every group of parallel parts on the compiled path (the arms of `do … also do … end`, which carry the one library's split of a parallel range and its matrix product, the elements of a forked tuple, and the arguments that `ParallelismAnalyzer` marks) goes through `CodeGen.genParallelExprs`. Before, for each arm after the first it emitted at the group's start `new <task>(free variables)`, then `forkIfProfitable`, and at the arm's join `joinOrRun` and `getfield result`; the question whether to fork was asked only of a made task, so at one thread every such task was made, run in line by `joinOrRun` and dropped.

Now (`CodeGen.java:2592-2726`, `genParallelExprs`), for an arm that may run in line (`mayRunInLine`, `:2577`: it holds no `try`, `label` block, `atomic` block or expression, whose handler would go on with an operand stack that the earlier arms' results are on, R-322), the group's start asks `BaseTask.armInLine()` (`BaseTask.java:171`: in the pool, a `FortressTaskRunner`, and `!unsafeWorthSpawning()`, exactly where `forkIfProfitable` would neither fork nor hand the task to the pool). Where it answers yes, the group takes the arm's place in the pedigree there, `BaseTask.childGamma()` (`:230`, the current task's `makeNewChild()`, what the task's constructor takes), keeps it in two `int` locals, and makes no task (its local holds `null`). At the arm's join a `null` task runs the arm in line (`runArmInLine`, `CodeGen.java:2542`): `BaseTask.enterArmInLine` (`:238`) makes the worker's reusable stand-in for that depth (`BaseTask.ArmInLine`, `:184`; `FortressTaskRunner.pushArmInLine`, `FortressTaskRunner.java:74-92`) the current task with what `BaseTask(BaseTask)` gives a task (parent, transaction, depth, next magic number, the gamma taken at the start), and `leaveArmInLine` (`:249`) makes the parent current again by any way out, a catch-all handler rethrowing. Where `armInLine()` answers no, the code is the team's: the task is made and offered to `forkIfProfitable`. `joinForkedArms`, the group's abrupt path, skips a `null` task. This is the probe's final `b-arm-in-line.patch`, applied unchanged first (`git apply`, clean) and read against the section.

Two additions:

1. **One numeral place for an arm compiled twice (P-176).** The arm's code is compiled twice, in its task class and in line (and a later arm nested inside another later arm once more for each copy of the enclosing arm, each time with a new task class: `SKEPTIC.md`, fin
~~~~

## [S24] explorations/compile-ladder/rung-forked-arguments/REPORT.md, "What changed and why"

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

## [S25] explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md, "What changed and why"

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

## [S26] SKEPTIC.md, "The fix and the corrections"

`facts-extract.sh 'doc:SKEPTIC.md#The fix and the corrections'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 332 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The fix and the corrections                 NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The fix and the corrections -> no such file: SKEPTIC.md

facts-extract

## [S27] explorations/reviews/batch-30-review.md, "2. The three forks that landed at a default"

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

## [S28] explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md, "1.1 On microGPT's path, in order of need"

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

## [S29] explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md, "4. R-996's measure, before and after"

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

## [S30] explorations/compile-ladder/plan-31/probes/probe-y.md, "6. A finding beside the question: the prelude's jars change with any change of the compiler"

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

## [S31] explorations/reviews/batch-39c-review.md, "R-996 at the curator's word, judged"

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

## [S32] explorations/compile-ladder/rung-compiled-generic-functional/SKEPTIC.md, "Findings"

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

## [S33] explorations/java-baseline/REPORT.md, "6. Fork/join: the baseline in the shape of the library and the compiled runtime"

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

## [S34] explorations/compile-ladder/plan-31/probes/switch-rehearsal.md, "5. One timing"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-31/probes/switch-rehearsal.md#5. One timing'`

explorations/compile-ladder/plan-31/probes/switch-rehearsal.md:228-235, 877 bytes.

~~~~
## 5. One timing

One timing, on a shared machine with other sessions running (load average 3.7 to 4.8 during it), the verifier off for the compiled run, `FORTRESS_THREADS=1`, OpenJDK 25, nproc 4, Intel Xeon @ 2.30GHz. The program, `DotU`: `Dot`'s two arrays of 1,000 `RR64`, and the loop `s += a[i] b[i]` over them run 5,000 times, 5 million iterations; both runs print `total = 2.4975E9`.

    compiled against the one library   real 1.4 s    (fortress run, JVM start included)
    walk, base build                   real 39.8 s   (JVM start and walk's load of the library included)

`Hello` alone takes 0.6 s compiled and 3.8 s under walk, so about 0.8 s against 36 s for the loop, some 45 times. It is one pair of runs, not taken together, and no claim about microGPT: the loop reads rank-1 arrays through `get` with boxed numbers and uses none of the library's reductions.
~~~~

## [S35] explorations/reviews/plan-review-2026-11-10.md, "7.3 What the first compiled timing says, and what it cannot say"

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

## [S36] explorations/java-baseline/REPORT.md, "7. The rehearsal's loop"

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

## [S37] explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md, "2. L.worker.1 (R-744)"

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

## [S38] explorations/compile-ladder/rung-walk-overloading-names/REPORT.md, "4. R-1358's trace"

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

## [S39] explorations/compile-ladder/rung-walk-overloading-getters/REPORT.md, "What changed and why, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-overloading-getters/REPORT.md#What changed and why, row by row'`

explorations/compile-ladder/rung-walk-overloading-getters/REPORT.md:11-26, 8882 bytes, cut at 2500.

~~~~
## What changed and why, row by row

Commits on `wip/rung-walk-overloading-getters`, oldest first: 72281c1aca (R-1385), a5d5256a5b (R-1386), d2bcd4a3de (R-1367's `bool` half), a840981315 (R-1423), 4971b81302 (R-1424), e4ad3a05d0 (R-1429), bf73edbb4a (R-1392), b45ff13166 (expected failures for R-1393, R-1394, R-1395, R-1360), 88feb07c20 (two corrections that the whole suite asked for, R-1385 and R-1386).

1. **R-1385, fixed.** `OverloadedFunction.OverloadComparisonResult.completeOverloadingCheck` now refuses a pair of a top-level function, plain or generic, and a functional method whose declared domain holds the function's (`topLevelInsideFunctionalMethod`, `topLevelFunction`, called through `refuseTopLevelInsideMethod`), with the message the existing generic-trait case gave, 'the top-level function is more specific than the functional method'. It runs after every other reading of the pair, so a pair that another rule refuses keeps that rule's message (`tests/GenericInsideTraitMethodReturnRuleWalk`, 'fails the Return Type Rule'). The parameter-by-parameter check had passed the plain pair because it reads the object `Pl` as excluding the trait `Plain` (R-697's reading), and the generic pair because `T extends SubPlain` is ordered below `Plain`. Tests promoted: `XXXPlainInsideTraitMethodRefusedWalk` to `PlainInsideTraitMethodRefusedWalk`, `XXXGenericInsidePlainTraitMethodRefusedWalk` to `GenericInsidePlainTraitMethodRefusedWalk`.
2. **R-1386, fixed.** `OverloadedFunction.Factory.make` (a top-level call's written static arguments) instantiates each generic declaration whose static parameters take the arguments, as before, and of two instances whose domains are equal keeps one whose header bounds and own `where` clause the arguments meet (`boundsHold`) beside one whose bounds they do not, and otherwise the one whose declared domain lies strictly inside the other's (`declaredStrictlyInside`), as `DottedMethodApplication.genericOverloadsAt` does for a dotted call. Test promoted: `XXXGenericWrittenBoundsTopLevelWalk` to `GenericWrittenBoundsTopLevelWalk`.
3. **R-1367, its `bool` half fixed, its `opr` half reported.** `FTraitOrObject.unifyNonVarGeneric` passes a `bool` static argument to `unifyStaticArg`, and `Bool.unifyStaticArg` binds the `bool` static parameter the declared type writes, as `IntNat` binds a size. The `opr` half is not small: inference skips an instance's `opr` arguments (`getTypeParams()` leaves them out, `FTraitOrObject.java:300`), `FTypeOpr.uni
~~~~

## [S40] SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:SKEPTIC.md#Findings and fixes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 323 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Findings and fixes                          NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Findings and fixes -> no such file: SKEPTIC.md

facts-extract: end of 

## [S41] explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/SKEPTIC.md#Findings and fixes'`

explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/SKEPTIC.md:43-48, 2424 bytes.

~~~~
## Findings and fixes

1. **A generic dotted method that a subtrait declares again at a narrower parameter type runs the trait's body at the trait's type, compiled, on the base and on the rung; walk runs the subtrait's** (program 3). The rung's `laterSupertraitOverloadNames` leaves such a declaration out, as fork K1 says, but the record closed R-1457 whole and its FACTS line called the case an exception of the later-supertrait dispatch, though the supertrait's place does not matter. Home 2, since "Overloading Resolution" (`Specification/basic/overloading.tex`) settles it: `compiler_tests/XXXGenericMethodNarrowedBySubtrait.fss` and `.test`, with `GenericMethodNarrowedBySubtraitLink.test`, and row R-1464 in record.md. Through the harness, its `Expected failure:` line echoed first: on the head, 'REACHED', 'FAIL:  wide =/= narrow; generic dotted method called at the trait's type', 'Saw expected failure (Exit code != 0)', 'OK (2 tests)' (`ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh head ProjectFortress/compiler_tests GenericMethodNarrowedBySubtraitLink.test XXXGenericMethodNarrowedBySubtrait.test`); with the expected string set to 'wide' for one run, 'PASS', 'Did not see expected failure', 'Tests run: 2,  Failures: 1', then restored (`diff` printed nothing); on the old code, `old-fortress.sh /home/user/fortress-base41 <tree>/tmp/old-caches junit ...`, 'Saw expected failure (Exit code != 0)', 'OK (2 tests)'; under walk, 'REACHED', 'PASS'. Commit `c79450b164`. Settled by the brief's rule that every defect the skeptic's programs measure gets a home (the skill's tests-writing.md, "How a defect is recorded", item 2), and by the specification's section above; its repair is a settled fix for a batch after, beyond this section (fork X3).
2. **record.md's FACTS quotes**: F-491's title ("none of microGPT's three programs runs its quick check as written") and F-490's clause "and the other rank-2 and rank-3 range objects lack the dispatch too" are made false and were not quoted; F-491's replacement for "it stops at R-1435, at `FlatArrays2.fss:128`" said "is fixed", which no run shows, the APL program stopping first at R-1063. REPORT.md's spec line for R-1455 cited the chapter heading. Corrected in `3fcd745921`, settled by the section's "Quote in record.md each sentence of theirs that your change makes false".

No contested fix. No defect of the change itself was found.
~~~~

## [S42] explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md, "Step 7 on the rung's list"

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

## [S43] explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md, "Suites, demos and the compiled suite"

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

## [S44] explorations/compile-ladder/climb-batch-40/RECORD.md, "The merged-diff review's corrections"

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

## [S45] explorations/perf-probes/unboxed-store/REPORT.md, "6. Found on the way"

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

## [S46] explorations/compile-ladder/plan-31/probes/switch-rehearsal.md, "2. The walls, in the order met"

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

## [S47] explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md, "1. What changed and why, row by row"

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

## [S48] explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md:27-39, 6902 bytes, cut at 2500.

~~~~
## What changed and why

**R-1171, the read at the pair's elements.** The read `m[i,j]` names `_{_}(FZZ32, FZZ32)` on the receiver's class, the compiled convention for a parameter of a declared tuple type (F-378). `Array2` fixes `ReadableArray`'s index at `(ZZ32,ZZ32)` by its `extends` clause, so `ReadableArray`'s `opr[i:I]` is the boxed `_{_}(Tuple⟦FZZ32,FZZ32⟧)` there, and the class loader writes the method at the elements only in a class that it instantiates at a tuple, never in an interface (`Instantiater.visitMethod`, `runtimeSystem/Instantiater.java:119-165`). The base's interface `Array2⟦T,b0,s0,b1,s1⟧` holds no `_{_}(FZZ32, FZZ32)` (javap of the base's `fortress.FortressLibrary.jar`), and its dispatch method `_{_}(Any)` calls one in its pair arm. `tupleElementsMethods` (`CodeGen.java:1421`) gives, for each dotted method without static parameters of its own, of one parameter whose declared type is no tuple type and whose instance in the trait or object is a tuple, where no declaration of the name that the type has takes the tuple's elements (so `Array2`'s own `offset(t1:(ZZ32,ZZ32))` keeps its own method), a method at the elements that makes the tuple (`makeTupleOfSpecifiedType`) and calls the boxed method on `self`: abstract in the trait's interface (`forTraitDecl`, `:6644`), with a body in each class that does not reach the declaration through its first supertrait (`dumpMethodChaining`, `:1130`), so `Matrix`'s class, which extends `AnyMatrix`'s, writes it, and `__DefaultMatrix` and a program's `PView` inherit it. Every method is a bridge of `CodeGenClassWriter` (a class's own method of the name and descriptor wins).

**R-1363, the plain narrowing bridge.** `ReadableArray1` extends `{ Indexed1, Rank1, ReadableArray }`, so `Array1`'s class extends `Indexed1`'s and reaches neither `ReadableArray`'s class, which holds `Indexed _{_}(TrivialOpenRange)`, nor `Array`'s, which holds `ReadableArray _{_}(TrivialOpenRange)`; `Array`'s `opr[r:Range[\I\]]:=` reads `a[#]` through `Indexed` (`Library/FortressLibrary.fss:2466-2470`). `laterSupertraitBridges` (`CodeGen.java:1335`) now writes a third kind beside the generic narrowing finder and the tuple-joining bridge: where the lowest declaration below `d` at `d`'s parameter types is not reached through the first supertrait and narrows `d`'s return type, a trait type of another name strictly below `d`'s (`narrowsReturnType`, `:1394`), the forwarder from `d`'s descriptor to it. With it, the test's run passe
~~~~

## [S49] explorations/compile-ladder/rung-compiled-generic-functional/REPORT.md, "1. What changed and why"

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

## [S50] explorations/perf-probes/microgpt-compiled/REPORT.md, "1. The answer"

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

## [S51] explorations/perf-probes/unboxed-store/REPORT.md, "4. The measurements"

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

## [S52] explorations/compile-ladder/plan-41/probes/r1435/REPORT.md, "3. The cause, traced"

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

## [S53] explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md, "5. Programs run old against new"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md#5. Programs run old against new'`

explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md:133-171, 4385 bytes, cut at 2500.

~~~~
## 5. Programs run old against new

- C4's quick check compiled on the one library, `explorations/compile-ladder/plan-41/probes/r1435/run-c4-quick.sh <tree> k`, after row 1 (`d0787a8688`): 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS', `rc=0`. The base's result is the record's (F-491: it stops at `FlatArrays.fss:123`); I did not run the base again. On the final code, the three quick checks, `explorations/compile-ladder/plan-41/probes/composition/run3.sh <tree> kquick`:

      ## c4
      batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (139 ms): diff 4.440892098500626E-16 PASS
      VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS
      rc=0 secs=80
      ## apl
      Exception in thread "main" java.lang.IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null
      rc=1 secs=26
      ## c5
      java.lang.Error: java.lang.Error: Unable to read serialized data for MicroGpt?$juxtaposition???$\=?Arrow?Tuple?ArrayAlgebra\%Blocks?B?H? ,n,n?, [cut]
      rc=1 secs=41

  The APL program's quick check stops at `fortress link`, at R-1063, before anything of mine is reached; C5's at R-1436.
- The full checks and C5's check compiled, `FULL=1 explorations/compile-ladder/plan-41/probes/composition/run3.sh <tree> kfull`, on the final code (`36bc0e594e`):

      ## c4
      batch 1 step 5 loss 3.2208830897506235 vs 3.2208830897506235 (115 ms): diff 0.0 PASS
      VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS
      rc=0 secs=65
      ## apl
      Exception in thread "main" java.lang.IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null
      ## c5
      java.lang.Error: java.lang.Error: Unable to read serialized data for MicroGpt?$juxtaposition???$\=?Arrow?Tuple?ArrayAlgebra\%Blocks?B?H? ,n,n?,ArrayAlgebra\%Blocks?B?H? ,n,c??,ArrayAlgebra\%Blocks?B?H? ,n,c??, recommend you delete the Fortress bytecode cache and relink

  C4's full check runs 40 of 40 compiled. The APL program's `fortress link MicroGptAplCheck.fss` stops at its first wall, the checker's walk of its grammar's api (R-1063, rung A's), and C5's `MicroGptAgainstC4` passes its two loader checks and dies at the template that no jar holds (R-1436, rung C's). The APL program's quick check stops at the same wall (above).
- The full checks under walk, `explorations/coordinator/tools/mg-run.sh <tree>/tmp/mg-full k full`, on `36bc0e594e`: each 40 of 40, and C5's Fable form 7 of 7:

      VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS
      VERDI
~~~~

## [S54] explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md, "7. microGPT compiled"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md#7. microGPT compiled'`

explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md:103-111, 1229 bytes.

~~~~
## 7. microGPT compiled

`explorations/compile-ladder/plan-41/probes/composition/run3.sh <tree> c` on `8d32d70a88`, at one thread, against the fourteen jars that `OneLibraryComponents.test` built ('OK (14 tests)'):

- C5, `MicroGptQuick`: 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS', rc=0, no change to its programs; and at four threads (`run3.sh <tree> c4t 4`, its header 'threads 4'), 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS', rc=0.
- C4, `MicroGptFlatQuick`: the loader and corpus pass; then 'FAIL: Can't assign indexed with bounds ([0,1,2,3,... 15] BY [0,1,2,3,... 15]) to differently-sized subarray', R-1435, rung K's.
- The APL program: `fortress link MicroGptAplQuick` crashes, 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null', R-1063, rung A's.

`FULL=1 run3.sh <tree> cfull`: C5's check beside C4, `MicroGptAgainstC4`, compiles `ArrayAlgebra`, `MicroGptData` and `MicroGpt` and links (rc=0); its two loader checks pass; it then stops at C4's R-1435 wall, the same 'Can't assign indexed with bounds' line, rc=1. C4's full check stops at its ill-typed line (R-1463, K's), 'An 'if' clause without corresponding 'else' has type Array1[\RR64,0,4192\] instead of type ().'; the APL program's at R-1063.
~~~~

## [S55] explorations/perf-probes/microgpt-compiled/REPORT.md, "2. The walls met on `8f138278c7`"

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

## [S56] explorations/compile-ladder/plan-41/probes/r1435/REPORT.md, "6. C4's quick check, compiled, no vocabulary hack"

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

## [S57] explorations/compile-ladder/plan-41/probes/r1436/REPORT.md, "4. C5 compiled, with the fix and no hack"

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

## [S58] explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md, "The answer"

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

## [S59] explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md, "2. Wall 1: R-1063"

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

## [S60] explorations/compile-ladder/rung-grammar-templates-compiled/SKEPTIC.md, "What I checked"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-grammar-templates-compiled/SKEPTIC.md#What I checked'`

explorations/compile-ladder/rung-grammar-templates-compiled/SKEPTIC.md:5-43, 13587 bytes, cut at 2500.

~~~~
## What I checked

1. **The stages.** The diff changes the compiled checker's Scala (`TypeWellFormedChecker.scala`, `STypesUtil.scala`), so I ran the count stage on the base build and on the worker's head, one after the other, in one call, under `nice -n 19`, on the worker's machine (4 CPUs, 'Intel(R) Xeon(R) Processor @ 2.30GHz', cpu family 6, model 173, cpu MHz 2300.000, booted 2026-12-12 02:08:46, OpenJDK 25, `FORTRESS_THREADS=1`):

   `time env FORTRESS_HOME=<tree> FORTRESS_THREADS=1 <tree>/explorations/coordinator/tools/checker-count/run.sh $S/$N.txt $S/$N`, `N=base` with `/home/user/fortress-base41` (load at start 0.25), `N=change` with the rung's tree, whose build is `23a8cdb106`'s (load 3.23):

       base:   real 1m30.525s   #total 0   #locations 0   #crash none
       change: real 1m35.515s   #total 0   #locations 0   #crash none

   The two tables are equal (`diff` prints nothing), and equal to the worker's `checker-count-postedit.txt`; the two `run.txt` files are equal once each tree's path and scratch path are replaced by one word (34 lines each), and equal to the worker's `cc-post/run.txt` so normalised. The times are the worker's in order of size (its base 129.7 s at load 9.86, its change 80.3 s at load 5.04, on the same boot). `git -C /home/user/fortress-base41 status --porcelain` prints nothing after the run. The worker's second pass changed no code, so its `change` run is the one compared. The distance stage: the worker's `distance-postedit.txt` on `23a8cdb106` ('#total 0', every `#kind` 0, '#crash none'), and `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-40b/gate/distance.txt <it>` prints 'DISTANCE SAME   0'. Every stage, suite and test run that `REPORT.md` gives as final started after the last build of the last change of code (the edit of `Transform.forVarRef` at 05:54:35 UTC, `ant compileAll` ended 05:55:53 'BUILD SUCCESSFUL'; step 5's junit 05:56:33, the count 06:00:34, `ant testQuick` to 06:18, `ant testOneLibrary` to 06:26, `ant testSystem` to 06:35, the distance 06:41, the listed programs to 07:13). The base's timing run started 05:08:52, before the first edit (05:12:18) and the first build (05:12:22).

2. **Test first**, in the worker's transcript:
   - R-1063: the "Expected failure:" line echoed in call `FstFBZ` (05:11:10) before `junit.sh base1063 … GrammarApiTemplatesUse.test`, run on the seeded base build before any edit: ' UNEXPECTED exception', 'java.lang.IllegalArgumentExcepti
~~~~

## [S61] explorations/perf-probes/unboxing-sliceH/REPORT.md, "1. The numbers"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-sliceH/REPORT.md#1. The numbers'`

explorations/perf-probes/unboxing-sliceH/REPORT.md:9-73, 10693 bytes, cut at 2500.

~~~~
## 1. The numbers

Step and Adam together, the fastest of steps 100 to 300 of a 300-step run, in ms, the median over the rounds [rounds]; C4 and C5 at `FORTRESS_THREADS` 1 and 4. Rounds 1 to 5 ran from 03:00 to 04:00 UTC at loads of 4.2 to 14.6 (section 8); the variants of three rounds were left out of rounds 4 and 5. Every run printed the goldens' losses at steps 1 and 2 (section 4).

| variant | C4, 1 thread | C4, 4 threads | C5, 1 thread | C5, 4 threads |
|---|---|---|---|---|
| F1 (F0, (a), (b), the leaf at 16) | 14.35 [5] | 18.97 [5] | 14.13 [5] | 17.97 [5] |
| F1 + S (W1's store) | 14.88 [5] | 18.42 [5] | 14.10 [5] | 18.11 [5] |
| F1 + Lv (slice 3's layout) | 14.39 [5] | 19.13 [5] | 14.53 [5] | 16.35 [5] |
| F1 + Lv + U's a (the arithmetic) | 13.12 [5] | 16.91 [5] | 13.21 [5] | 16.59 [5] |
| F1 + Lv + U's a, c (and the cells) | 12.56 [5] | 16.65 [5] | 12.57 [5] | 16.81 [5] |
| **F1 + Lv + U** (a, c, r: the plan's U) | **11.75** [5] | **16.64** [5] | **12.10** [5] | **15.73** [5] |
| F1 + Lv + U + i (the counters in int slots) | 14.55 [3] | 18.11 [3] | 15.01 [3] | 17.87 [3] |
| **F1 + Lv + U + Z** | **10.22** [5] | **14.47** [5] | **11.18** [5] | **14.20** [5] |
| F1 + Lv + U + Z + i | 10.92 [3] | 13.62 [3] | 10.72 [3] | 14.25 [3] |
| F1 + Lv + U, table all | 11.25 [3] | 15.56 [3] | 12.02 [3] | 15.17 [3] |
| F1 + U's a, c (no layout) | 13.08 [3] | 19.17 [3] | 13.29 [3] | 18.39 [3] |
| F1 + S + T + G (slice 2) | 13.50 [5] | 16.38 [5] | 13.10 [5] | 17.06 [5] |
| F1 + Lv + N (slice 3) | 4.49 [5] | 5.05 [5] | 5.89 [5] | 6.53 [5] |
| F0 (the four wall fixes; a session of its own, loads 7 to 32) | 23.31 [3] | 42.04 [3] | 17.78 [3] | 32.30 [3] |
| F0 + Lv | 25.35 [3] | 45.23 [3] | 17.39 [3] | 37.03 [2] |
| F0 + Lv + U | 19.08 [3] | 37.57 [3] | 15.11 [3] | 32.60 [3] |

The pairs, each the median over the rounds of (option − base) inside a round, in ms, with the share of the base, the rounds, the range of the differences and whether they keep one sign (`summary.py`):

| pair | C4, 1 thread | C4, 4 threads | C5, 1 thread | C5, 4 threads |
|---|---|---|---|---|
| **the combination's own gain: (F1+Lv+U) − (F1+Lv)** | **−2.58 (−17.9 %)** [5; −2.94 to −2.28; all −] | **−2.40 (−12.5 %)** [5; −3.84 to −1.36; all −] | **−2.43 (−16.7 %)** [5; −2.91 to −1.75; all −] | +0.09 (+0.5 %) [5; −2.25 to +2.11; mixed] |
| **against written text: (F1+Lv+U) − (F1+S+T+G)** | **−1.92 (−14.2 %)** [5; −2.43 to −1.28; all −] | −0.18 (
~~~~

## [S62] explorations/perf-probes/unboxing-slice2/REPORT.md, "1. The numbers"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-slice2/REPORT.md#1. The numbers'`

explorations/perf-probes/unboxing-slice2/REPORT.md:7-157, 13949 bytes, cut at 2500.

~~~~
## 1. The numbers

**The variants** (section 3): **S** the store W1 (`unboxed-store/store.patch`); **B1** the store and the leaf's arithmetic in the store's natives (`arith-f1.patch`, B1 moved into F1's leaf); **T** the product written once more at `RR64` over the stores (`text-f1.patch`, `text-f0.patch`), compiled by today's generator; **G** the code generator's rule within one method (`unbox.patch`); **M** G plus mutable locals that nothing captures in slots (not in the plan, section 2, item 3); **Z** the same rule for `ZZ32` at the parameters of local functions that only their block calls. Labels: `f1STG` is F1+S+T+G, and so on.

**In one sentence each:**

- **G's own gain on the step is not seen, and the plan's stop rule fires.** S+T+G against S+T, the median over five rounds of the paired minima: +0.04 ms (C4, 1 thread), +0.68 (C4, 4 threads), −0.33 (C5, 1), −0.12 (C5, 4), each pair changing sign across the rounds; the `RR64` boxes a step 25.2 → 25.0 MB (C4) and 23.5 → 25.4 MB (C5). The rule's reading: "C2 already removes what G removes: stop G, report, and run Z alone" (PLAN.md, section 3); Z alone was run.
- **Why, measured:** (1) the product written at `RR64` reaches 5 of C4's 47 products a step and 7 of C5's 23, since every other product has an operand that is the program's own view (its weights) (section 2, item 1); T's closures hold 6 to 10 % of the step's samples, the generic product 40 to 64 % (section 5). (2) Where T reaches, C2 already removes the boxes of the reads and products of today's code: under S+T no box of T's reads appears; one box stays per sum written to the leaf's mutable accumulator, and G, as the plan states it, keeps that cell (section 5).
- **On the product alone** (`ProductBench.fss`, the two products' form that T reaches, three rounds, one thread, minima): S+T 0.68 ms → S+T+G 0.56 (G +18 %, every round) → S+T+G+M 0.49 (M +19 %); S+T+G+Z 0.42 (Z +28 % over G); F1 0.75, S 1.10, B1 0.83. A first bench round at a load of 3.4, set aside because two of its four-thread runs overlapped slice 3's, gave G +2 % (0.67 → 0.66 ms) at one thread: G's size on the product depends on the session.
- **T's own part** (S+T against S): +1.07 ms (8 %, C4, 1 thread) and +0.67 ms (5 %, C5, 1 thread), every round; about +1 % and mixed at 4 threads.
- **Against the natives** (S+T+G against B1): −0.21, +0.99, −0.29, −0.28 ms (C4 1 and 4 threads, C5 1 and 4), mostly within the spread; on the product alone S+T+G 0.56 ms against B1 0
~~~~

## [S63] explorations/perf-probes/unboxing-slice3/REPORT.md, "2. What was built"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-slice3/REPORT.md#2. What was built'`

explorations/perf-probes/unboxing-slice3/REPORT.md:50-87, 5586 bytes, cut at 2500.

~~~~
## 2. What was built

### The hook (`loader-layout.patch`, kept for slice H)

Two calls in `InstantiatingClassloader.readAndExpandGenericThing` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java:471-495` at `21e272587a`), the one method through which every generic class and generic function's closure is expanded from its template:

    templateClassData = RR64Specialiser.beforeExpansion(dename, xlation, templateClassData);   // before the Instantiater renames
    ...
    classData = RR64Specialiser.afterExpansion(dename, xlation, classData);                    // before defineClass

`dename` is the instance's demangled name and `xlation` maps the template's static parameters to the instance's arguments. Both calls return their bytes unchanged unless `-Dfortress.ub3.layout=v` or `=p` is given, so one shadow serves every variant. At `RR64` the argument reads `T=com/sun/fortress/compiler/runtimeValues/FRR64` (logged with `-Dfortress.ub3.log=true`: `[ub3] expand NativeArray$PrimitiveArray⟦…FRR64,4192⟧ {T=com/sun/fortress/compiler/runtimeValues/FRR64, s0=4192}`). The team's stub (`InstantiatingClassloader.java:168-172`, `if (false) { // Here will go all the magic expando-stuff. }`) is in `getClass`, which reads a class's bytes from the jar; the expansion is not there, so the hook is put where the expansion is, and the stub is left as it is.

### L, the layout (`loader-layout.patch`: the hook and `runtimeSystem/RR64Specialiser.java`, 266 lines)

After the expansion of `NativeArray$PrimitiveArray⟦T,s0⟧` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:15-25`) with `T` at `RR64`, the specialiser rewrites the expanded class with ASM's tree API, before `defineClass`:

- a field `rr64$elements: double[]`; the constructor's `makeJavaArrayStore(n)` becomes `new double[n]`, stored there; the template's field `mem` (the `JavaArrayStore`) stays null, and the body of its getter throws;
- the three methods whose code calls the store's `get`, `put` or `init` (the bodies of `get`, `put` and `init00`; the wrappers of the same names call them) read and write the `double[]`: `get` answers `FRR64.make(e[i])`, `put` and `init00` store the box's `double`, `init00` answers `true`;
- two more methods, `getD(int): double` and `putD(int, double)`, and the interface `RR64Specialiser$Elements`, which names them and `rr64$elements()`.

The class keeps its name, superclass, interfaces (one added), `RTTI` field and every method, so every type test a
~~~~

## [S64] explorations/perf-probes/unboxed-store/REPORT.md, "Questions for the curator"

`facts-extract.sh 'doc:explorations/perf-probes/unboxed-store/REPORT.md#Questions for the curator'`

explorations/perf-probes/unboxed-store/REPORT.md:252-260, 1623 bytes.

~~~~
## Questions for the curator

Each is a decision not taken; nothing here recommends one.

1. **Decision A: which way gives a number type's array its unboxed store** (section 2): W1 the store object's witness `typecase` (measured); W1b the Java store by the first value; W2 the storing objects; W3 the factories, A1; W4 a plain factory by dispatch, A2; W5 a factory name per type, A3; W6 the class loader, A4; W7 a special type, A5. Evidence: section 1's table; the ways note's measurements of A1 and A2.
2. **Decision B: where the arithmetic on the elements read is unboxed** (section 2): B0 the JIT alone (measured: it leaves the read boxes); B1 the store's natives at the library's sites (measured at the matrix product's leaves); B2 whole operations as natives; B3 the code generator's unboxed values.
3. **What an `RR64` store keeps of the boxed store's semantics**: a transaction's tracking of each element (from the switch-over, F-333's store tracks them; `Transaction`'s slots take an `Object[]`); the once-only initialisation, which both `RR64` stores already drop (F-333, R-466); the error at a read of an unwritten element. The alternatives for each: keep it (a transactional `double[]` slot, a written-bit beside the array), drop it, or keep it only off the hot path.
4. **Walk's `RR64` arrays**: keep walk's boxed store under the new choice (the prototype), or answer it with walk's `double[]` store (`JavaRR64ArrayStoreObject`), which would then need `put` and the generic names.
5. **The order**: the store alone made both steps slower here (section 4). Land the store with decision B, before it, or after it.
~~~~

## [S65] explorations/perf-probes/unboxing-slice3/REPORT.md, "1. The numbers"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-slice3/REPORT.md#1. The numbers'`

explorations/perf-probes/unboxing-slice3/REPORT.md:7-48, 6214 bytes, cut at 2500.

~~~~
## 1. The numbers

Step and Adam together, the fastest of steps 100 to 300 of a 300-step run, in ms, the median of rounds 3 to 5 (the second boot, section 8); C4 and C5 unhacked, compiled against the one library, at `FORTRESS_THREADS` 1 and 4. Every run printed the goldens' losses at steps 1 and 2.

| variant | C4, 1 thread | C4, 4 threads | C5, 1 thread | C5, 4 threads |
|---|---|---|---|---|
| F0 (the four wall fixes) | 21.90 | 29.00 | 15.13 | 19.51 |
| F0 + Lv | 22.23 | 26.57 | 16.31 | 17.86 |
| F1 (F0, (a), (b), the leaf at 16) | 12.73 | 17.53 | 12.86 | 14.39 |
| F1 + S (W1's store) | 13.93 | 15.74 | 13.92 | 14.54 |
| **F1 + Lv** (the layout, the store's access costs) | 14.06 | 15.63 | 13.09 | 13.34 |
| **F1 + Lp** (the layout, plain access) | 12.02 | 14.55 | 11.28 | 11.74 |
| **F1 + Lv + N** (the product as one Java operation) | **4.36** | **5.21** | **5.30** | **6.00** |
| F1 + Lv + N, with the element-wise operations | 4.25 | 4.61 | 5.51 | 6.04 |
| F1 at `whole` (the product as one Fortress leaf) | 10.61 | 12.82 | 10.05 | 11.73 |
| F1 + B1 (the store's natives at the leaf) | 12.57 | 14.89 | 12.57 | 14.26 |

The pairs, each the median of the five rounds' differences inside a round (rounds 1 and 2 on the first boot, 3 to 5 on the second), in ms, with the share of the second of the pair and the five rounds' range:

| pair | C4, 1 thread | C4, 4 threads | C5, 1 thread | C5, 4 threads |
|---|---|---|---|---|
| **decision A, the layout's own speed:** (F1+Lv) − (F1+S) | −0.06 (−0.5 %; −0.19 to +0.44) | −0.32 (−2.0 %; −1.75 to +0.12) | −0.45 (−3.4 %; −0.95 to +0.74) | −1.16 (−8.0 %; −2.08 to −0.05) |
| **the store's semantics:** (F1+Lp) − (F1+Lv) | −1.97 (−14.4 %; −2.22 to −1.38) | −1.21 (−7.7 %; −2.43 to +0.04) | −1.45 (−11.0 %; −1.93 to −1.18) | −0.23 (−1.7 %; −1.89 to +2.23) |
| **decision B, N apart from the algorithm:** (F1+Lv+N) − (F1 at `whole`) | −6.03 (−56.8 %) | −7.61 (−59.4 %) | −4.79 (−47.6 %) | −5.08 (−44.4 %) |
| N against the natives at the leaf: (F1+Lv+N) − (F1+B1) | −8.38 (−66.7 %) | −9.68 (−65.0 %) | −7.27 (−58.4 %) | −7.89 (−55.3 %) |
| N on the floor: (F1+Lv+N) − F1 | −9.07 (−68.2 %) | −12.32 (−73.4 %) | −7.13 (−55.4 %) | −8.39 (−58.3 %) |
| L on F1: (F1+Lv) − F1 | +0.75 (+5.7 %; −0.54 to +1.64) | −1.90 (−11.3 %; −2.40 to +0.21) | +0.32 (+2.5 %; −2.19 to +0.90) | −0.76 (−5.3 %; −2.36 to +0.08) |
| L on F0: (F0
~~~~

## [S66] explorations/perf-probes/unboxing-slice3/REPORT.md, "3. Where the plan met the code differently"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-slice3/REPORT.md#3. Where the plan met the code differently'`

explorations/perf-probes/unboxing-slice3/REPORT.md:89-112, 4663 bytes, cut at 2500.

~~~~
## 3. Where the plan met the code differently

1. **N's test reaches no product of either program.** The plan's N runs its Java operation only where "the result and the operands are `__DefaultMatrix` over specialised `PrimitiveArray`s" (section 4). In both programs, every library product has a `TransposedMatrix` or a view of the program's own vocabulary as an operand. Logged with N's first form, whose `RR64Ops.canMul` held only where both operands were `__DefaultMatrix` objects over specialised arrays (`-Dfortress.ub3.log=true`, the quick checks at one thread):

       C5: [ub3] mul: 0 products in Java, 46 by the kept body
           [ub3] mul kept for …__DefaultMatrix⟦FRR64,16,16⟧ by …TransposedMatrix⟦FRR64,16,16⟧
           [ub3] mul kept for …__DefaultMatrix⟦FRR64,16,27⟧ by ArrayAlgebra$Window⟦27,16⟧
       C4: [ub3] mul: 0 products in Java, 94 by the kept body
           [ub3] mul kept for FlatArrays$PlaneView⟦4,16,4⟧ by FlatArrays$PlaneView⟦4,4,16⟧
           [ub3] mul kept for FlatArrays$UnheadsView⟦16,16⟧ by …TransposedMatrix⟦FRR64,16,16⟧

   The transposes are the programs' `^T` (`explorations/run-c5/fable/src/MicroGpt.fss:43-48`, as `x1 wq^T`, `q k^T`, `dL^T x4`); the views are `ArrayAlgebra`'s `Window` (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:47`) and `FlatArrays`' `PView`, `UnheadsView` and `PlaneView` (`explorations/run-c4/src/FlatArrays.fss:53`, `:93`, `:105`), objects that extend `Matrix[\RR64,r,c\]` over another array. So the plan's N measures nothing: F1+Lv+N would be F1+Lv with a type test.

   **The nearest step that still measures N**: the operation reads each operand by the first of three that fits: a `__DefaultMatrix` over a specialised array, its `double[]`; a `TransposedMatrix` over one, the same `double[]` with the strides exchanged; any other matrix, its elements gathered once into a new `double[]` through its own `get(i, j)` (each read a box, as the kept body's reads are). The result is the `__DefaultMatrix` that the body makes. Every product then runs in Java:

       C5: [ub3] mul: 46 products in Java, 0 by the kept body; operands 46 direct, 14 transposed, 32 gathered
       C4: [ub3] mul: 94 products in Java, 0 by the kept body; operands 36 direct, 12 transposed, 140 gathered

   This is the form timed as F1+Lv+N. The gathering is B2's, not the plan's: a library table cannot name the programs' views, so their elements cross as boxes once per product instead of once per multiply-ad
~~~~

## [S67] explorations/perf-probes/unboxing-sliceH/REPORT.md, "6. The boxes left, by site, and the reach of the reads"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-sliceH/REPORT.md#6. The boxes left, by site, and the reach of the reads'`

explorations/perf-probes/unboxing-sliceH/REPORT.md:188-234, 6964 bytes, cut at 2500.

~~~~
## 6. The boxes left, by site, and the reach of the reads

`sites.py` (slice 3's, with one class added) groups the `RR64` and `ZZ32` allocation samples by their site, the first frame that is not a constructor, a `make` or a method handle's frame, and puts each site in a class: **store**, a read from a store; **arith**, the result of arithmetic (a number type's operator, the arithmetic natives); **cross**, a value crossing into a closure or a call; **generic**, a value at a generic place; **cell**, a mutable variable's cell; **inmul**, new here, the own code of the product's closures (the leaf, `mma`, `mm`), where the floor makes numerals and U makes the boxes it does not remove; **other**. MB a step (thousands of boxes a step); the shares of each type are scaled to section 5's MB a step (bytes over 24 for an `RR64`, over 16 for a `ZZ32`); no class shows generic or cell boxes in any run:

| run | RR64 store | RR64 arith | RR64 inmul | RR64 other | RR64 total | ZZ32 arith | ZZ32 cross | ZZ32 inmul | ZZ32 other | ZZ32 total |
|---|---|---|---|---|---|---|---|---|---|---|
| C4 F1 | – | 6.2 (257) | – | – | 6.2 (258) | 8.3 (518) | 0.1 (4) | 1.5 (96) | 0.4 (27) | 10.3 (644) |
| C4 Lv | 7.5 (310) | 6.0 (251) | – | – | 13.5 (562) | 7.9 (492) | 0.1 (5) | 1.3 (84) | 0.4 (26) | 9.7 (606) |
| C4 LvUa | 4.8 (199) | 1.2 (50) | 4.4 (183) | – | 10.4 (433) | 7.4 (460) | 0.1 (4) | 1.4 (88) | 0.2 (10) | 9.0 (562) |
| C4 LvUac | 4.5 (186) | 1.1 (47) | 1.7 (72) | 0.1 (4) | 7.4 (308) | 7.5 (467) | 0.1 (4) | 1.6 (97) | 0.4 (26) | 9.5 (594) |
| C4 LvU | 2.5 (103) | 1.2 (50) | 2.4 (101) | – | 6.1 (254) | 7.8 (486) | 0.1 (4) | 3.2 (199) | 0.2 (11) | 11.2 (700) |
| C4 LvUi | 2.9 (121) | 1.3 (55) | 2.9 (122) | 0.1 (2) | 7.2 (300) | 9.1 (567) | 0.1 (5) | 10.4 (649) | 0.3 (17) | 19.8 (1238) |
| C4 LvUZ | 2.4 (99) | 1.1 (47) | 2.6 (110) | – | 6.2 (258) | 3.0 (189) | 0.2 (10) | 5.2 (328) | 0.2 (11) | 8.6 (538) |
| C4 LvUiZ | 2.3 (96) | 1.1 (45) | 2.2 (92) | – | 5.6 (233) | 3.4 (213) | 0.1 (4) | 3.3 (207) | 0.2 (14) | 7.0 (438) |
| C4 LvUall | 1.8 (74) | 0.3 (14) | 2.7 (113) | 1.5 (61) | 6.3 (262) | 9.3 (581) | 0.1 (4) | 4.1 (254) | 0.3 (18) | 13.7 (856) |
| C4 Uac | – | 1.3 (54) | 2.6 (107) | – | 3.9 (162) | 9.6 (601) | 0.1 (5) | 1.7 (104) | 0.5 (33) | 11.9 (744) |
| C4 STG | 6.5 (271) | 5.1 (212) | 1.0 (41) | – | 12.6 (525) | 7.2 (452) | 0.1 (5) | 1.2 (75) | 0.2 (11) | 8.7 (544) |
| C4 LvN | 0.9 (38) | 0.8 (32) | – | – | 1.7 (71) | 1.5 (94) | 0.2 (12) | – | 
~~~~

## [S68] explorations/perf-probes/unboxed-store/REPORT.md, "For FACTS"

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

## [S69] explorations/perf-probes/unboxing-slice2/REPORT.md, "5. The bytes, the boxes left by site, the time's parts, T's reach"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-slice2/REPORT.md#5. The bytes, the boxes left by site, the time's parts, T's reach'`

explorations/perf-probes/unboxing-slice2/REPORT.md:196-314, 11337 bytes, cut at 2500.

~~~~
## 5. The bytes, the boxes left by site, the time's parts, T's reach

### Bytes a step (`perstep.py`, one recording each, 1000 steps at one thread from 15 s)

MB a step is the worker's whole allocation from its start over the run's 1000 steps, warm-up included; the other columns split it by the sampled shares. One recording a variant: equivalent classes move by about ±2 MB between variants that should not differ (C4's `ZZ32`: 13.0 under S+T+G against 17.9 under S+T+G+M, which differ only in an `RR64` local), so read differences under 2 MB as noise.

| run | MB a step | number boxes MB | RR64 MB | ZZ32 MB | Boolean MB | tasks MB | tuples MB | double[] MB |
|---|---|---|---|---|---|---|---|---|
| c4:f0 | 58.9 | 30.4 | 12.4 | 16.0 | 2.0 | 14.8 | 3.1 | 0.00 |
| c4:f0S | 75.0 | 47.2 | 29.2 | 16.8 | 1.2 | 14.0 | 3.8 | 0.75 |
| c4:f0STG | 70.1 | 40.9 | 23.1 | 14.4 | 3.3 | 14.0 | 4.6 | 0.98 |
| c4:f1 | 36.5 | 32.4 | 12.2 | 17.5 | 2.7 | 0.0 | 3.0 | 0.00 |
| c4:f1S | 53.1 | 49.2 | 26.8 | 18.1 | 4.2 | 0.0 | 2.8 | 0.53 |
| c4:f1B1 | 40.4 | 38.7 | 16.5 | 18.9 | 3.3 | 0.0 | 0.4 | 0.73 |
| c4:f1ST | 49.2 | 45.0 | 25.2 | 16.8 | 3.0 | 0.0 | 3.2 | 0.39 |
| c4:f1STG | 47.4 | 43.4 | 25.0 | 13.0 | 5.4 | 0.0 | 3.2 | 0.33 |
| c4:f1STGM | 47.1 | 43.1 | 20.8 | 17.9 | 4.3 | 0.0 | 3.0 | 0.42 |
| c4:f1STGZ | 45.6 | 39.4 | 23.4 | 13.2 | 2.8 | 0.0 | 2.8 | 1.19 |
| c4:f1Z | 40.0 | 33.8 | 10.9 | 17.1 | 5.8 | 0.0 | 4.5 | 0.00 |
| c5:f0 | 49.2 | 29.5 | 12.2 | 14.6 | 2.7 | 13.7 | 4.7 | 0.00 |
| c5:f0S | 64.6 | 46.9 | 29.3 | 14.3 | 3.3 | 11.3 | 4.7 | 1.10 |
| c5:f0STG | 62.8 | 43.8 | 23.8 | 13.8 | 6.2 | 11.4 | 6.5 | 0.44 |
| c5:f1 | 40.2 | 34.9 | 13.1 | 16.6 | 5.2 | 0.0 | 4.1 | 0.00 |
| c5:f1S | 51.5 | 46.7 | 27.2 | 13.9 | 5.5 | 0.0 | 3.3 | 0.62 |
| c5:f1B1 | 44.6 | 41.3 | 17.8 | 16.5 | 7.0 | 0.0 | 2.1 | 0.49 |
| c5:f1ST | 54.5 | 49.4 | 23.5 | 19.0 | 7.0 | 0.0 | 4.3 | 0.27 |
| c5:f1STG | 50.5 | 45.3 | 25.4 | 11.5 | 8.4 | 0.0 | 4.0 | 0.61 |
| c5:f1STGM | 50.4 | 44.2 | 22.9 | 15.9 | 5.4 | 0.0 | 5.3 | 0.45 |
| c5:f1STGZ | 50.3 | 46.6 | 24.2 | 16.5 | 5.8 | 0.0 | 2.7 | 0.55 |
| c5:f1Z | 40.6 | 35.7 | 12.8 | 17.2 | 5.7 | 0.0 | 3.9 | 0.00 |

### The boxes left, by class of site: MB a step (thousands of boxes)

A box's site is the first frame of its allocation sample that is not a `make`, a constructor or `java.lang.invoke`; each site is put in one class by `box-sites.txt`. Classes: **store read** (the store's `get`, or a native's wrapper that boxes an element); **arithmetic** (a `simpleDoubleArith
~~~~

## [S70] explorations/perf-probes/unboxing-slice3/REPORT.md, "6. The boxes left, by site"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-slice3/REPORT.md#6. The boxes left, by site'`

explorations/perf-probes/unboxing-slice3/REPORT.md:154-178, 3738 bytes, cut at 2500.

~~~~
## 6. The boxes left, by site

`sites.py` groups the `RR64` and `ZZ32` allocation samples by their site, the first frame that is not a constructor, a `make` or a method handle's frame, and puts each site in one of the plan's classes; the shares are scaled to section 5's MB a step (bytes over 24 for an `RR64` box, over 16 for a `ZZ32`). Each summary also lists the sites of 1 % or more and the code that made the boxes (the first frame above the site that is not a native's wrapper, a number type's own method or a top-level operator).

`RR64` boxes a step, MB (thousands of boxes):

| class | C4 F1 | C4 F1+S | C4 F1+Lv | C4 F1+Lp | C4 F1+Lv+N | C4 F1+B1 | C5 F1 | C5 F1+S | C5 F1+Lv | C5 F1+Lp | C5 F1+Lv+N | C5 F1+B1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a read from a store | 0 | 14.0 (584) | 13.2 (552) | 13.5 (561) | 2.0 (84) | 12.1 (504) | 0 | 13.1 (544) | 13.8 (573) | 10.6 (441) | 2.1 (88) | 11.8 (490) |
| the result of arithmetic | 10.3 (429) | 11.7 (486) | 12.8 (534) | 10.4 (434) | 1.8 (73) | 2.3 (94) | 10.0 (417) | 11.0 (460) | 11.6 (484) | 9.8 (410) | 2.0 (85) | 2.4 (98) |
| other | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.1 | 0.3 | 0.2 | 0.2 | 0.2 | 0.1 | 0.3 |

`ZZ32` boxes a step, MB (thousands of boxes):

| class | C4 F1 | C4 F1+Lv | C4 F1+Lv+N | C5 F1 | C5 F1+Lv | C5 F1+Lv+N |
|---|---|---|---|---|---|---|
| the result of arithmetic | 12.2 (761) | 11.2 (701) | 2.7 (171) | 14.2 (889) | 12.8 (800) | 4.1 (258) |
| crossing into a closure or a call | 0.1 (6) | 0.1 (4) | 0.5 (33) | 0.0 (1) | 0.0 (1) | 0.2 (15) |
| other (literals made in a method's code) | 2.0 (127) | 2.0 (127) | 0.2 (15) | 1.8 (110) | 2.9 (180) | 0.1 (9) |

- **No box is made at a generic place or in a mutable variable's cell, in any variant.** Today every number is a box from the moment that it is made, so a box is made where a value is produced: by a native's arithmetic, a store's read or a literal. A value that crosses into `T`, `Any`, a closure, a task or a cell crosses as the box it already is. The plan's boundary classes show only where a producer sits at the boundary: the ranges' indices handed to loop bodies (`RangeInternals`), and, under N, the indices that the gathering hands to a view's `get` (`RR64Ops.view`). The boundaries at which an unboxed design would box again are therefore not in this table; they are the producers' consumers, which a sample's stack does not name.
- **On F1 the `RR64` boxes are the product's arithmetic**: `doubleMul` 54 and 50 %, `doubleAdd` 
~~~~

## [S71] explorations/perf-probes/unboxing-plan/PLAN.md, "5. The team's design: one design in two layers?"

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

## [S72] explorations/perf-probes/unboxing-sliceH/REPORT.md, "The mechanism: the team's optimizer first, then ASM"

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

## [S73] explorations/compile-ladder/rung-checker-static-name-capture/SKEPTIC.md, "3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)"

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

## [S74] explorations/compile-ladder/rung-library-prelude-designs/SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-prelude-designs/SKEPTIC.md#Findings and fixes'`

explorations/compile-ladder/rung-library-prelude-designs/SKEPTIC.md:38-61, 4007 bytes, cut at 2500.

~~~~
## Findings and fixes

1. **R-1471, a draw inside an `atomic` block that a conflict makes run again draws again (correction, commit d9c65670bb).** Measured above on both paths; on the compiled path the retries also move the later draws of the task that retried, since a group's first arm runs in its parent. The section says an abandoned evaluation's effects are discarded (`basic/expressions/atomic.tex`, "Atomic Expressions"), and P-187 that a draw depends on its task's place and not on the schedule; the dot product advances outside the transaction (`runtimeSystem/BaseTask.java:108-111`, `interpreter/evaluator/tasks/BaseTask.java:61-64`). It is the team's design on the compiled path, which walk now follows as the section asks, so it is no defect of the change; its repair reaches the compiled `BaseTask`, rung T's file, and waits for the batch after. Home: the row alone, reproducer `none`, since only contention shows it and no gated test fails reliably (`tests-writing.md`, "How a defect is recorded", 3's last sentence). The worker's FACTS text had it as a limit "shown by no run"; it now names the row and the measure.
2. **R-1472, a bounded range compared with a left range dies compiled under the one library (correction, commit 0172d76c41).** The differential of the rename's `FORWARD_CMP` (`Library/FortressLibrary.fss:4456`) meets it, on the old code and the new alike, so the rename neither causes nor repairs it; it is the wall that the report names for `RangeTest`'s compiled run without a home. Settled: walk answers `Unordered`, the checker accepts the program, and a link failure at run time of such a program is recorded by an `XXX` test (`tests-writing.md`, "How a defect is recorded", 2; P-180). Its test, `one_library_tests/XXXOneLibraryRunRangeAgainstLeftRange` with `OneLibraryRunRangeAgainstLeftRangeLink.test`, run twice through `junit.sh`:

       echo "Expected failure: the harness reports both tests green (OK (2 tests)): the link of OneLibraryRunRangeAgainstLeftRangeLink passes, and XXXOneLibraryRunRangeAgainstLeftRange's run prints REACHED and dies with NoSuchMethodError at Union$RTTIc.factory, which the XXX prefix expects"
       FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skxxx ProjectFortress/one_library_tests OneLibraryRunRangeAgainstLeftRangeLink.test XXXOneLibraryRunRangeAgainstLeftRange.test

       . run ProjectFortress/one_library_tests/XXXOneLibraryRunRangeAgainstLeftRange (1071ms) REACHED
   
~~~~

## [S75] explorations/compile-ladder/rung-library-grain-knob/SKEPTIC.md, "The fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-grain-knob/SKEPTIC.md#The fixes'`

explorations/compile-ladder/rung-library-grain-knob/SKEPTIC.md:55-78, 2535 bytes, cut at 2500.

~~~~
## The fixes

Both are corrections, settled; none contested.

1. **`c0b7ece1de`, the defect R-1474 and its homes.** Finding: `REPORT.md` section 11 said 'No other defect measured', and `record.md` proposed F-133's words 'has the right size and elements, with no overflow, ... strided ones included', while a strided range that R-522's fix builds raises in `IN`, `indexOf`, `opr[]`, `indices` (`Library/RangeInternals.fss:1542`, `:1544`, `:1549`, `:1553`, `:1555`) and in a parallel reduction or loop at stride `MIN` (`:1593`, `:1642`). It is no part of R-522's claim, which is construction, nor of the section's members (fork X3), so it is recorded, not repaired: home 2, the gated `ProjectFortress/tests/XXXStridedRangeWideMembersWalk.fss`, whose answers ranges.tex, "Ranges", and for.tex, "For Loops", settle, and its row R-1474 in `record.md`. Settled by `references/tests-writing.md`, "How a defect is recorded", item 2, and the brief's "a home-2 or home-3 test, a ledger row (NEW-G-n in record.md, in the row template)". Runs:

        Expected failure: XXXStridedRangeWideMembersWalk fails on the base's code under walk: IntegerOverflow at the construction of MIN:MAX:2^30 (R-522), before any assert, a nonzero exit; ...
        $ old-fortress.sh /home/user/fortress-base41 <private caches> XXXStridedRangeWideMembersWalk.fss
        /home/user/fortress-base41/Library/RangeInternals.fss:1072:16:
        IntegerOverflow
        rc=1
        Expected failure: XXXStridedRangeWideMembersWalk on the worker's head: IntegerOverflow at q IN MIN:MAX:2^30 (IN's n - l), so the harness counts the XXX test green
        $ harness-one.sh <scratch>/h-x1 ProjectFortress/tests/XXXStridedRangeWideMembersWalk.fss
        FortressException: IntegerOverflow
         OK Saw expected exception
        OK (1 test)
        changed for one run to zMax 7 and q 4 ($ harness-one.sh .../h-x2 ...), then restored:
        PASS
         Missing expected failure
        Tests run: 1,  Failures: 1,  Errors: 0

2. **`b91bd24e38`, citations and points.** `LoopChunk.java:12-27` read `:12-24` (`wc -l` 24) in `REPORT.md` twice and `record.md` once; `runtime.java:73` read `:74` (`grep -n TaskParent`: '74:    static final class TaskParent {'). `REPORT.md` section 6 gains items 11 and 12, the two reserved points above, which the rung reached without naming; `record.md`'s hand-over for FACTS gives the strided reduction's last bits as a limit. Settled by the brief's reserved points and the file's own length.

No sui
~~~~

## [S76] explorations/compile-ladder/rung-compiled-arms-in-line/SKEPTIC.md, "Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-arms-in-line/SKEPTIC.md#Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm'`

explorations/compile-ladder/rung-compiled-arms-in-line/SKEPTIC.md:69-85, 2695 bytes, cut at 2500.

~~~~
## Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm

**Cause.** An arm's second copy, in line, compiles every group that it holds again. For each later arm of such a group, `delegate` makes a new task class (`CodeGen.java:2644`, `NamingCzar.gensymTaskName`). So a later arm inside d - 1 later arms is compiled 2^d times, with 2^(d-1) task classes.

**What the jars show.** `SkTraceNest.jar` holds `$task0`, `$task1` and `$task2` on the rung; the base's holds `$task0` and `$task1`. `javap -c -p` on each class counts four calls of the inner arm's `traceC` on the rung, one in each of `$task0`, `$task1`, `$task2` and the component's class, against one on the base. In the component's class, a second match is the declaration of `traceC` itself.

**What it changes.** At one thread the inner arm runs in line inside the outer arm's in-line copy. Its stand-in gives the trace the name of `$task2`, where the base prints `$task1`. At four threads both print `$task1`. Values and draws do not change: the pedigree sums are as above, and the numeral places stay one (`placeOf`). The one library's jars keep the base's task classes: `fortress.FortressLibrary.jar` has 8 and `RangeInternals.jar` 9, on the base build's `caches-one` and in the rung's `test-caches/fast-onelibrary` alike. The library nests no later arm in another.

**Why it is not repaired here.** The trace is "some internal error state" (`Library/FortressLibrary.fsi:2718`), and no specification sentence or decision fixes its names. A task class shared by its node would remove both the copy and the trace's change. It needs a table for each component in `CodeGen`, whose copy constructor rung K edits (fork X1, `explorations/coordinator/CLIMB-BATCH-41.md:386`).

**What was wrong in the record.** `REPORT.md` said that no value a compiled program prints changes. `record.md`'s FACTS entry, handover line and Revival change said the trace was as before. **Correction `571a404d68`** ("Skeptic's fix: …") makes those sentences true:
- it names the trace's change as a reserved point reached;
- it notes the arm compiled more than twice in "What changed and why" and in record line 3;
- it adds the defect as item 7 of "Defects and their homes";
- it files the row R-1475 in `record.md`: home 3, reproducer `none`, since the suites run at four threads, where the trace does not show it. The row is linted by `ledger.py check --rows`, which fails only its `?` number cell.

The 
~~~~

## [S77] explorations/perf-probes/unboxing-sliceH/positions-proposals.md, "P-84, its last sentence"

`facts-extract.sh 'doc:explorations/perf-probes/unboxing-sliceH/positions-proposals.md#P-84, its last sentence'`

explorations/perf-probes/unboxing-sliceH/positions-proposals.md:5-15, 938 bytes.

~~~~
## P-84, its last sentence

The false clause: way A4 "is unmeasured". Slice 3 built it as a scratch prototype and timed it against the `double[]` store chosen in `PrimitiveArray`'s field, and slice H timed it again (F-497, which replaces F-18's sentence that the loader "does not exist and is unmeasured"). The clause before it, that the loader of the tree only renames the type parameter, stays true.

Old:

> The class loader, as it makes a generic instance's class, only renames the type parameter, so it gives no instance a `double[]` field; a loader that would, way A4 of array decision A (P-85), is unmeasured (F-18).

New:

> The class loader, as it makes a generic instance's class, only renames the type parameter, so it gives no instance a `double[]` field; a loader that would, way A4 of array decision A (P-85), runs as a scratch prototype and is no faster than the `double[]` store chosen in `PrimitiveArray`'s field (F-497).
~~~~

## [S78] explorations/coordinator/climb-batch-41-review.md, "Check 5: the forks"

`facts-extract.sh 'doc:explorations/coordinator/climb-batch-41-review.md#Check 5: the forks'`

explorations/coordinator/climb-batch-41-review.md:44-49, 2876 bytes, cut at 2500.

~~~~
### Check 5: the forks

- **G1, against P-186 and P-175.** P-186's words name "one runtime knob that mul and the strides take" and leave its meaning to the coordinator's proposal. The scalar range's grain is per element, `0 <= (hi DOTMINUS lo) < grainSize` (`RangeInternals.fss:1348`); the specification's blocked range bounds each generator's block by its elements (`defining-generators.tex:70-81`); so one knob read one way by its three takers is the per-dimension reading, and the speed probe's whole-leaf figures, which (a) approaches at microGPT's sizes, gained most (`microgpt-compiled/REPORT.md`, section 8). P-175's stop at a grain stays. I agree with the default.
- **P0, against P-188.** New evidence. The one library's `SYMMETRIC_PARTIAL` on `Comparison`, `Unordered`, `LessThan`, `GreaterThan` and `EqualTo` (`FortressLibrary.fss:145-146`, `:156`, `:192-193`, `:203-204`, `:218`; Jan-Willem Maessen, 2007) is the prelude's `SQCAP` (`CompilerBuiltin.fss:1459-1460`, `:1482`, `:1514-1515`, `:1524`, `:1533-1534`; Steele, 2011) declaration for declaration: the same objects, the same bodies, the same thunk overloads, the product order's meet that the team's test asserts in its 16 lines (`ComparisonTest1.fss:72-87`). So `SQCAP` is to `SYMMETRIC_PARTIAL` what `CONVERSE` is to `INVERSE`, the team's later word, and the harvest did not list it (`grep SQCAP prelude-harvest/REPORT.md` prints nothing). The rest of the test the one library has: `LEXICO:` is the thunk form of `LEXICO` (`FortressLibrary.fsi:107`, `:138-139`), `asExprString` and `asDebugString` are `Object`'s (`FortressBuiltin.fsi:35-36`), so the first refusal is at `SQCAP`, as the record says. Way (b) has two forms: `SQCAP` declared beside `SYMMETRIC_PARTIAL` in `FortressLibrary` alone, small, or `SYMMETRIC_PARTIAL` renamed everywhere, which reaches thirteen lines of `RangeInternals.fss` (`:105-124`, `:194`, `:251`, `:321`, `:506-578`, `:1108-1282`), rung G's file, in declarations G does not edit. By P-188's own reasoning (b) is the consistent answer; the default stays (a), as item 659 is filed, and the record says what his word before the launch changes (changes 2 to 4, 6, 7).
- **R1, against P-187 and F-350.** (a) is P-187's sentence, "depends on that place and not on the schedule". Walk's tree differs from the compiled one by construction, every element and block a child where the compiled path keeps arm 0 in its parent (F-350; `Evaluator.java:273-284`, `:357-361`), so the team's sum will differ under wal
~~~~
