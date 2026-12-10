<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that 206b7614a..954455b25 added, changed or removed (the batch 40, landed at eaf3b4ebc, and the landing's own steps to 954455b25), written by evidence.py. -->

# The entries that the range changed

- The batch, 206b7614a..eaf3b4ebc: 26 entries: F-53, F-58, F-119, F-123, F-143, F-240, F-264, F-290, F-344, F-354, F-368, F-378, F-443, F-444, F-450, F-451, F-456, F-473, F-474, F-475, F-476, F-477, F-478, F-479, P-30, P-87
- After the landing, eaf3b4ebc..954455b25: 3 entries: F-368, P-184, P-185
- Now over 600 characters: 28 of 28: F-53, F-58, F-119, F-123, F-143, F-240, F-264, F-290, F-344, F-354, F-368, F-378, F-443, F-444, F-450, F-451, F-456, F-473, F-474, F-475, F-476, F-477, F-478, F-479, P-30, P-87, P-184, P-185

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-53, changed

- Size: at the base 1906 characters; at the landing 1904 characters; now 1904 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 39d's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 39d's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

Now:

- F-53 **At the last landed gate, climb batch 40's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 40's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-10 16:42Z · rewritten · by climb batch 40 commit stage: from compile-ladder/climb-batch-40/gate/distance.txt line 2 (#total 0), line 12 (#crash none), line 1 (14 components), and compile-ladder/climb-batch-40/gate/checker-count.txt line 16 (#total 0), line 18 (#crash none); compile-ladder/gate/distance-sites.tsv holds its header alone; the batch number in the title and the evidence

## F-58, changed

- Size: at the base 2618 characters; at the landing 2975 characters; now 2975 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-58 **Under the compiled checker against the one library, microGPT's flat program, C4, has error sites of its own, among them the index bound that its helpers do not write.** C4 has 42 distinct sites of its own: `FlatArrays` 31, `FlatData` 3, `MicroGptFlat` 8, `MicroGptFlatQuick` none, counted on `c0c35b4f9e` by the distance stage's driver, and again, the same sites, on code equal to `690f0eaa69`. The model's four later diffs (`^T` declared in the helper file's api, `^T` after a parenthesised call, the sum without its static argument, `∑` for `SUM`), each applied to that tree in turn, add no site and remove none (`model-diffs.md`, "2. The states"). In `FlatArrays`, 23 are 'The static argument I does not satisfy the corresponding bound Index' in seven generic declarations (P-156, the index bound); `model-closure-check.md` lists the other 8. `MicroGptFlat`'s 8 are `DOT`, `view` and `gather` on arrays without sizes, and a scalar beside an array without sizes. Each count is a floor: in `step` the checker reports nothing after the two `gather` sites, though the lines after them apply `^T` to arrays without sizes, which it refuses in a small program for the same cause (P-87: the model's text stays, and decision D, its sized array types, is open). A copy of C4 whose arrays are all sized from the `nat` static parameters of one generic object has none (F-450, C4 with static hyperparameters). Earlier, in a scratch tree with `I extends Index` written in the helpers and `gather`'s bound widened, the compile command reported 17 sites, 15 of them the model's arrays without sizes; measured once. No site: the numeral powers; `1.0 s` in `MicroGptFlat` and `MicroGptFlatQuick`, a float numeral beside a `ZZ32` value, which checks at `RR64`'s product (F-366); `matShape`'s `if` of pairs; and the sum in `matOffset`, with or without its static argument (F-364). The APL program's four files held 54 sites on `832f7d0d91`, where its grammar's api crashed the checker; no run has counted them since. Measured once each; no test checks it. Command: `compile-ladder/plan-31/probes/model-closure/run.sh check`. Detail: `compile-ladder/plan-32/probes/model-diffs.md`, "2. The states", "3. What the checker's count does and does not show" and "5. The counts for F-58, on the landed tree `c0c35b4f9e`", which gives each site's line; `compile-ladder/plan-31/probes/model-closure-check.md`, "1. The counts"; `compile-ladder/plan-31/probes/switch-rehearsal.md`, "microGPT's flat program"; the count on `690f0eaa69`'s code: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "3. C4's step in this route".

Now:

- F-58 **Under the compiled checker against the one library, microGPT's flat program, C4, and the APL program stop at their models' `+`, `-` and `×` between arrays without sizes, and their vocabularies have no site of their own.** C4 has 2 distinct sites of its own: `FlatArrays` 0, `FlatData` 2 (the loaders' `parseRow`), `MicroGptFlat` 0 with three declarations, `rmsn_b`, `step` and `adam`, stopped by R-1346's internal error at a refused `+` or `-` between arrays without sizes, `MicroGptFlatQuick` none. The APL program has 3: `FlatArrays2` 0, `AplMg` 0, `FlatData2` 2 (`parseRow`), and the grammar's function expressions, one site at `AplMgSyntax.fsi:1:2`, reported in `step` and in `adam` (R-1428); `MicroGptApl` 0, with `rmsn_b` and `sm_b` stopped by R-1346 at a refused `-` and `×`. The Fable C5's four components have none and no crash. Counted on `2bf480581b` (C5 on `d78f3e4b8f`), the same on the vocabularies' fix `c6e938ed7d`. The vocabularies write the index bound at each generic declaration over an index (P-156) and the library's ring bound where an element type reaches `Vector` or `Matrix`, and declare `DOT`, `view`, `gather`, a number times an array and `outerLt` at the models' unsized types (F-479), which clears those sites of the models; no declaration can clear `+`, `-` or `×` between two arrays without sizes, which the Meet Rule refuses (F-478), so those lines need their arrays' sizes in their types (P-87: the model's text stays, and decision D, its sized array types, is open): `explorations/run-c4/src/MicroGptFlat.fss:27`, `:52`, `:72` and `explorations/apl/mg/MicroGptApl.fss:46`, `:48`, and every `+`, `-` and product of `step` and `adam` behind them. Each count is a floor: the checker reads no more of a declaration after its first refusal, and the driver prints R-1346's internal error as `DECL-CRASH`, which `sites.py` counts as no site. Before, C4 had 42 sites (`FlatArrays` 31, 23 of them the index bound; `FlatData` 3; `MicroGptFlat` 8), counted on `c0c35b4f9e` and on code equal to `690f0eaa69`, and the APL program 54 on `832f7d0d91`. A copy of C4 whose arrays are all sized from the `nat` static parameters of one generic object has none (F-450, C4 with static hyperparameters). No site: the numeral powers; `1.0 s` in `MicroGptFlat` and `MicroGptFlatQuick`, a float numeral beside a `ZZ32` value, which checks at `RR64`'s product (F-366); `matShape`'s `if` of pairs; and the sum in `matOffset`, with or without its static argument (F-364). Measured once each; no test checks it. Command: `compile-ladder/plan-31/probes/model-closure/run.sh check`, counted by `compile-ladder/plan-39/probes/static-hyperparameters/sites.py`. Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "F-58's command, step by step"; the earlier counts, `compile-ladder/plan-32/probes/model-diffs.md`, "5. The counts for F-58, on the landed tree `c0c35b4f9e`", and `compile-ladder/plan-31/probes/model-closure-check.md`, "1. The counts".

History blocks of the range:

- Written by the gather: 2026-12-10 15:23Z · rewritten · from `explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "F-58's command, step by step" · by climb batch 40 gather: rung M's record.md, finding 4 and its F-58 sentences: the counts on 2bf480581b, the title made true (the helpers write the index bound) (cites [S1])

Report sections that the entry cites: [S1] `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "F-58's command, step by step"; [S2] `compile-ladder/plan-32/probes/model-diffs.md`, "5. The counts for F-58, on the landed tree `c0c35b4f9e`"; [S3] `compile-ladder/plan-31/probes/model-closure-check.md`, "1. The counts".

## F-119, changed

- Size: at the base 1741 characters; at the landing 2570 characters; now 2570 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-119 **The library's scalar extension is sixteen generic declarations: `+`, `-`, `MIN` and `MAX` between an `Array[\T,I\]` and a scalar `T`, in both orders, answering the unsized `Array[\T,I\]`, and the same four between a `Matrix[\T,n,m\]` and a `T`, in both orders, answering the sized `Matrix[\T,n,m\]`.** At `Array`, `T` is bounded by `Number` and `AdditiveGroup[\T\]` for `+` and `-`, by `Number` and `StandardMin[\T\]` for `MIN`, and by `Number` and `StandardMax[\T\]` for `MAX`; `I` is bounded by `Index`. At `Matrix`, `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, and also by `StandardMin[\T\]` for `MIN` and by `StandardMax[\T\]` for `MAX`. The same four at a `Vector[\T,n\]` are not declared: P-45's positional rule refuses them beside the unsized block (R-1342; F-75). At a number type that a program declares, as `value object Nm extends { Number, MultiplicativeRing[\Nm\] }`, the `Matrix` four raise `CastError`, under walk and compiled (R-1356). The bounds are read in `Library/FortressLibrary.fsi`. Gated by `tests/ArrayScalarExtension.fss`, `tests/ArrayOperatorsBesideLibrary.fss`, `one_library_tests/SizedScalarExtensionChecked` and `tests/SizedScalarExtensionWalk.fss`. The second imports the fixture `test_library/ArrayOperatorVocabulary`, which declares two overloads each of `MINMAX`, `+` and juxtaposition over the library's arrays. Walk checks such overloads against the library's only on a cold cache (F-269). So a pass of that test shows that they coexist with the library only if the run started from an empty cache. Detail: `reviews/library-scalar-extension-review.md`, change 1, the block's origin; the `Matrix` four, `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

Now:

- F-119 **The library's scalar extension is sixteen generic declarations: `+`, `-`, `MIN` and `MAX` between an `Array[\T,I\]` and a scalar `T`, in both orders, answering the unsized `Array[\T,I\]`, and the same four between a `Matrix[\T,n,m\]` and a `T`, in both orders, answering the sized `Matrix[\T,n,m\]`, beside which trait `Vector` declares `+` and `-` with a number, the vector first, as functional methods answering the sized `Vector[\T,n\]`.** At `Array`, `T` is bounded by `Number` and `AdditiveGroup[\T\]` for `+` and `-`, by `Number` and `StandardMin[\T\]` for `MIN`, and by `Number` and `StandardMax[\T\]` for `MAX`; `I` is bounded by `Index`. At `Matrix`, `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, and also by `StandardMin[\T\]` for `MIN` and by `StandardMax[\T\]` for `MAX`. At a `Vector[\T,n\]`, trait `Vector` declares `+` and `-` with the vector first as functional methods answering `Vector[\T,n\]` (`Library/FortressLibrary.fsi:1790-1791`; `one_library_tests/SizedScalarExtensionVectorChecked`). The number-first `+` and `-` and `MIN` and `MAX` at a `Vector` are not declared: as top-level sized declarations P-45's positional rule refuses them beside the unsized block (F-75); as functional methods walk refuses the number-first two beside `AdditiveGroup`'s `+` (R-1424), and both paths refuse `MIN` and `MAX` under a method condition on the trait's parameter (R-1342). At a number type that a program declares, the two answer a `Vector` (`tests/VectorOwnNumberScalarWalk.fss`, `one_library_tests/OneLibraryVectorOwnNumberScalar`). At a number type that a program declares, as `value object Nm extends { Number, MultiplicativeRing[\Nm\] }`, the `Matrix` four raise `CastError`, under walk and compiled (R-1356). The bounds are read in `Library/FortressLibrary.fsi`. Gated by `tests/ArrayScalarExtension.fss`, `tests/ArrayOperatorsBesideLibrary.fss`, `one_library_tests/SizedScalarExtensionChecked`, `one_library_tests/SizedScalarExtensionVectorChecked` and `tests/SizedScalarExtensionWalk.fss`. The second imports the fixture `test_library/ArrayOperatorVocabulary`, which declares two overloads each of `MINMAX`, `+` and juxtaposition over the library's arrays. Walk checks such overloads against the library's only on a cold cache (F-269). So a pass of that test shows that they coexist with the library only if the run started from an empty cache. Detail: `reviews/library-scalar-extension-review.md`, change 1, the block's origin; the `Matrix` four, `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-10 15:14Z · rewritten · from `explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md`, "1. What changed, row by row" · by climb batch 40 gather: rung Y's record.md, 'Sentences of entries that this rung makes false', as its skeptic corrected them (e614e9533d) (cites [S4])

Report sections that the entry cites: [S5] `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

## F-123, changed

- Size: at the base 1334 characters; at the landing 1385 characters; now 1385 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-123 **A compiled object with no `asString` of its own prints its bare type name, as walk does.** A value whose run-time Java class declares its own `toString`, such as the compiled `RR32`'s, prints by it. The one library's `Object.asString` is `self.ilkName`, and walk's ilk names each type by its own name, also inside static arguments, tuples and arrows (`interpreter/glue/prim/ObjectPrims.java`), save a string object and a `Ratio`, which it names by their traits (F-344, walk's reading at `String` and `QQ`); the compiled path under the one library names those objects (R-1388). Through the compiler's prelude's `Object`, an object with a zero-argument member named `toString` overflows the stack when it is printed (R-321). `asDebugString` and `asExprString` print differently from walk's, where the specification is silent (R-363, R-1206). For a string static argument both paths give `Cell[\String\]`, the specification's answer, walk reading a string object at `String` (F-344). For a numeral argument both paths give the numeral's default, the specification's answer: `Cell(3)` is a `Cell[\ZZ32\]` (`tests/LanguageTypeInstancesWalk`, `compiler_tests/LiteralDefaultCompiled`; F-341, F-342). Gated by `compiler_tests/DefaultRenderRungS`. Detail: `compile-ladder/rung-default-rendering/REPORT.md`, "Defects and their homes".

Now:

- F-123 **A compiled object with no `asString` of its own prints its bare type name, as walk does.** A value whose run-time Java class declares its own `toString`, such as the compiled `RR32`'s, prints by it. The one library's `Object.asString` is `self.ilkName`, and walk's ilk names each type by its own name, also inside static arguments, tuples and arrows (`interpreter/glue/prim/ObjectPrims.java`), save a string object and a `Ratio`, which it names by their traits (F-344, walk's reading at `String` and `QQ`); the compiled path under the one library names them by their traits too (`one_library_tests/ObjectIlkAtTraitOneLibrary`). Through the compiler's prelude's `Object`, an object with a zero-argument member named `toString` overflows the stack when it is printed (R-321). `asDebugString` and `asExprString` print differently from walk's, where the specification is silent (R-363, R-1206). For a string static argument both paths give `Cell[\String\]`, the specification's answer, walk reading a string object at `String` (F-344). For a numeral argument both paths give the numeral's default, the specification's answer: `Cell(3)` is a `Cell[\ZZ32\]` (`tests/LanguageTypeInstancesWalk`, `compiler_tests/LiteralDefaultCompiled`; F-341, F-342). Gated by `compiler_tests/DefaultRenderRungS`. Detail: `compile-ladder/rung-default-rendering/REPORT.md`, "Defects and their homes".

History blocks of the range:

- Written by the gather: 2026-12-10 15:17Z · rewritten · from `explorations/compile-ladder/rung-runtime-tuple-names/REPORT.md`, "1. What changed and why, row by row" · by climb batch 40 gather: rung R's record.md, 'FACTS sentences that this rung makes false' (cites [S6])

Report sections that the entry cites: [S7] `compile-ladder/rung-default-rendering/REPORT.md`, "Defects and their homes".

## F-143, changed

- Size: at the base 1196 characters; at the landing 1310 characters; now 1310 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-143 **Under walk, a type parameter whose bound mentions itself and that nothing at a call fixes is left open, printed `OPEN`.** An example is `T` in `mk[\T extends Cmp[\T\]\]()`, called as `mk()`. The open type is below every type, and every value matches it. A clause form reaches it only where neither its declared type nor its elements' join fixes it (F-228). Where overloads are compared, a tuple, arrow or generic type that holds the open type admits no more than it would at `BottomType` (R-663, contested). In a probe by the rung's skeptic, a method declared over `T` in an object whose `T` stayed open was the most specific one, and so was chosen for every argument; no gated test holds this. A list comprehension written at such an open parameter, and `List`'s range subscript at a stride other than 1 on a list of that open element type, end in `CastError` (R-825, contested). Gated by `tests/InferUnfixedFBoundedWalk.fss`, `OpenTupleDispatchWalk.fss` and `OpenParameterListComprehensionWalk.fss`. Detail: `compile-ladder/rung-walk-open-param/REPORT.md` sections 1 and 11; its `SKEPTIC.md` section 3, finding 3 (the probe); `compile-ladder/rung-body-arguments/SKEPTIC.md` section 3.

Now:

- F-143 **Under walk, a type parameter whose bound mentions itself and that nothing at a call fixes is left open, printed `OPEN`.** An example is `T` in `mk[\T extends Cmp[\T\]\]()`, called as `mk()`. The open type is below every type, and every value matches it. A clause form reaches it only where neither its declared type nor its elements' join fixes it (F-228). Where overloads are compared, a tuple, arrow or generic type that holds the open type admits no more than it would at `BottomType` (R-663, contested). In a probe by the rung's skeptic, a method declared over `T` in an object whose `T` stayed open was the most specific one, and so was chosen for every argument; no gated test holds this. A list comprehension written at such an open parameter, and `List`'s range subscript at a stride other than 1 on a list of that open element type, answer their elements, since a comprehension makes each element's singleton at its own static argument (`tests/OpenParameterListComprehensionWalk.fss`). Gated by `tests/InferUnfixedFBoundedWalk.fss`, `OpenTupleDispatchWalk.fss` and `OpenParameterListComprehensionWalk.fss`. Detail: `compile-ladder/rung-walk-open-param/REPORT.md` sections 1 and 11; its `SKEPTIC.md` section 3, finding 3 (the probe); `compile-ladder/rung-body-arguments/SKEPTIC.md` section 3.

History blocks of the range:

- Written by the gather: 2026-12-10 15:14Z · rewritten · from `explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md`, "1. What changed, row by row" · by climb batch 40 gather: rung Y's record.md, 'Sentences of entries that this rung makes false', as its skeptic corrected them (e614e9533d) (cites [S4])

## F-240, changed

- Size: at the base 977 characters; at the landing 973 characters; now 973 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 130 s and its distance stage 235 s at the last landed gate, climb batch 39d's.** The count table records no seconds, so its time is read from the file times of the gate's log. Those are the times of `checker-count/javac.txt` and `checker-count/run.txt`, and nothing ran beside the count stage. The distance table's `#seconds` row gives 235 s for its 14 components, 153 s of them for `FortressLibrary`. The gate ran on a 2.10 GHz Intel Xeon with 4 CPUs, as the table's `#machine` row gives. The distance stage started at a load of 0.20, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load and on a like host. Source: the file times of the gate's log, and `compile-ladder/climb-batch-39d/gate/distance.txt`. Detail, for how load lengthens a stage: `reviews/batch-16-review.md`, section 2.

Now:

- F-240 **The checker's count stage takes about 75 s and its distance stage 129 s at the last landed gate, climb batch 40's.** The count table records no seconds, so its time is read from the file times of the gate's log. Those are the times of `checker-count/javac.txt` and `checker-count/run.txt`, and nothing ran beside the count stage. The distance table's `#seconds` row gives 129 s for its 14 components, 83 s of them for `FortressLibrary`. The gate ran on a 2.30 GHz Intel Xeon with 4 CPUs, as the table's `#machine` row gives. The distance stage started at a load of 0.27, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load and on a like host. Source: the file times of the gate's log, and `compile-ladder/climb-batch-40/gate/distance.txt`. Detail, for how load lengthens a stage: `reviews/batch-16-review.md`, section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-10 16:42Z · rewritten · by climb batch 40 commit stage: the count stage's seconds from the file times of the gate's log, checker-count/javac.txt 16:28:59 to checker-count/run.txt 16:30:15, 76 s (step 7's log written before the stage's start); the distance stage's from compile-ladder/climb-batch-40/gate/distance.txt, line 1 (14 components), line 13 (#seconds 129, FortressLibrary 83), line 14 (#machine 2.30GHz, load at start 0.27), the stage beside the first minutes of testFast; the batch number in the title and the path

## F-264, changed

- Size: at the base 2165 characters; at the landing 2285 characters; now 2285 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-264 **In the interpreter's library, eighteen `Vector` and `Matrix` operators and three branches of the array factories get their declared type through the function `cast`, and so does the sub-array that `Array2`'s column and row subscripts pass to `Col` and `Row`.** `cast[\T\](x)` returns `x` if it has type `T`, and raises `CastError` if not (`Library/FortressLibrary.fss`). The operators are `Vector`'s `+`, binary and unary `-`, `scale` and `pmul`, and `Matrix`'s `+`, binary and unary `-`, `scale` and `pmul`, and the scalar extension's eight `+`, `-`, `MIN` and `MAX` between a `Matrix` and a scalar (F-119). Each builds its result with the inherited `map` or `ivmap`, typed `Array1` or `Array2`, and so through `replica`, the method that makes an array of the same layout. The factory branches are those of `__builtinFactory1`, `__immutableFactory1` and `__builtinFactory2` for an array whose lowest indices are 0, each cast to its factory's declared result type. The subscripts are `a[:, j]` and `a[i, :]`. Each builds its sub-array with a range subscript, which answers an unsized `Array`, and the cast gives it the sized `Array2` that the field of `Col` or `Row` takes. Five bodies build with `fill` or `tabulate` and need no cast, since `Vector` and `Matrix` redeclare those two at their own type (F-158): the factories `vector(v)`, `tabulatedVector` and `matrix(v)`, and `Matrix`'s `rmul` and `lmul`. So the compiled checker accepts all these bodies (the distance stage). Under walk the first ten operators' casts hold at the eight number types (`tests/VectorMatrixCastsWalk.fss`). A `Vector` whose `replica` answers an array that is not a `Vector`, or a `Matrix` whose `replica` answers one that is not a `Matrix`, raises `CastError` at the first ten operators; this was observed in the rung's review, and no test asserts it. A `Matrix` at a number type that a program declares raises `CastError` at each operator that casts to `Matrix` (R-1356). Detail: `compile-ladder/rung-array-sites/REPORT.md` sections 1 and 5 (each change with its sites; walk's runs); `compile-ladder/rung-array-sites/SKEPTIC.md` section 3, finding 3 (the `CastError` case).

Now:

- F-264 **In the interpreter's library, eighteen `Vector` and `Matrix` operators and three branches of the array factories get their declared type through the function `cast`, and so does the sub-array that `Array2`'s column and row subscripts pass to `Col` and `Row`.** `cast[\T\](x)` returns `x` if it has type `T`, and raises `CastError` if not (`Library/FortressLibrary.fss`). The operators are `Vector`'s `+`, binary and unary `-`, `scale` and `pmul`, and `Matrix`'s `+`, binary and unary `-`, `scale` and `pmul`, and the scalar extension's eight `+`, `-`, `MIN` and `MAX` between a `Matrix` and a scalar (F-119). Each builds its result with the inherited `map` or `ivmap`, typed `Array1` or `Array2`, and so through `replica`, the method that makes an array of the same layout. The factory branches are those of `__builtinFactory1`, `__immutableFactory1` and `__builtinFactory2` for an array whose lowest indices are 0, each cast to its factory's declared result type. The subscripts are `a[:, j]` and `a[i, :]`. Each builds its sub-array with a range subscript, which answers an unsized `Array`, and the cast gives it the sized `Array2` that the field of `Col` or `Row` takes. Seven bodies build with `fill` or `tabulate` and need no cast, since `Vector` and `Matrix` redeclare those two at their own type (F-158): the factories `vector(v)`, `tabulatedVector` and `matrix(v)`, `Matrix`'s `rmul` and `lmul`, and `Vector`'s `+` and `-` with a number (`Library/FortressLibrary.fss:2809-2810`; `tests/VectorOwnNumberScalarWalk.fss`). So the compiled checker accepts all these bodies (the distance stage). Under walk the first ten operators' casts hold at the eight number types (`tests/VectorMatrixCastsWalk.fss`). A `Vector` whose `replica` answers an array that is not a `Vector`, or a `Matrix` whose `replica` answers one that is not a `Matrix`, raises `CastError` at the first ten operators; this was observed in the rung's review, and no test asserts it. A `Matrix` at a number type that a program declares raises `CastError` at each operator that casts to `Matrix` (R-1356). Detail: `compile-ladder/rung-array-sites/REPORT.md` sections 1 and 5 (each change with its sites; walk's runs); `compile-ladder/rung-array-sites/SKEPTIC.md` section 3, finding 3 (the `CastError` case).

History blocks of the range:

- Written by the gather: 2026-12-10 15:14Z · rewritten · from `explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md`, "1. What changed, row by row" · by climb batch 40 gather: rung Y's record.md, 'Sentences of entries that this rung makes false', as its skeptic corrected them (e614e9533d) (cites [S4])

## F-290, changed

- Size: at the base 1395 characters; at the landing 1555 characters; now 1555 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-290 **The compiled checker finds errors in the library's components and apis that the distance does not check.** Measured once on climb batch 22's code, with the distance stage's driver over the components outside the twelve, without the compiler's three files and `GeneratorLibrary`, and with an api counted only up to its first failing stage: 624 component errors in 30 of the library's 40 other components, at least 92 api errors in 10 apis, and 25 crashes. `Avl.fss`, a program kept in the library, stops at name binding on both paths (R-830) and is not among the 40. MicroGPT's imports, each checked alone on that code: `System` 2, `File` 4, `FileSupport` 24, `FortressAst` 1. On `832f7d0d91`, by the same driver, `System` reads no error (F-321, the checker reads a binding's whole helper class), `File`, a plain component over Java-backed readers since F-332, reads 1, an export error, and `FileSupport` 24; none of the three is among the distance's fourteen components. Two of the 40, `CovariantCollection` (12 errors, 2 crashes) and `OneShotFlag` (1), are among the fourteen since climb batch 22c, at 0 there (F-288). No test checks it. Detail: `compile-ladder/plan-31/probes/model-closure-check.md`, "1. The counts"; `reviews/phase3-exit/zero-audit.md`, "A.2 Scope"; `compile-ladder/rung-system-natives/REPORT.md`, "The checker over System"; `reviews/batch-28-review.md`, section 6.

Now:

- F-290 **The compiled checker finds errors in the library's components and apis that the distance does not check.** Measured once on climb batch 22's code, with the distance stage's driver over the components outside the twelve, without the compiler's three files and `GeneratorLibrary`, and with an api counted only up to its first failing stage: 624 component errors in 30 of the library's 40 other components, at least 92 api errors in 10 apis, and 25 crashes. `Avl.fss`, a program kept in the library, stops at name binding on both paths (R-830) and is not among the 40. MicroGPT's imports, each checked alone on that code: `System` 2, `File` 4, `FileSupport` 24, `FortressAst` 1. On `832f7d0d91`, by the same driver, `System` reads no error (F-321, the checker reads a binding's whole helper class), `File`, a plain component over Java-backed readers since F-332, read 1, an export error, and `FileSupport` 24, and both now read no error: the link of `one_library_tests/OneLibraryFileRead` builds both through every stage of the checker, the driver not run on them since; none of the three is among the distance's fourteen components. Two of the 40, `CovariantCollection` (12 errors, 2 crashes) and `OneShotFlag` (1), are among the fourteen since climb batch 22c, at 0 there (F-288). No test checks it. Detail: `compile-ladder/plan-31/probes/model-closure-check.md`, "1. The counts"; `reviews/phase3-exit/zero-audit.md`, "A.2 Scope"; `compile-ladder/rung-system-natives/REPORT.md`, "The checker over System"; `reviews/batch-28-review.md`, section 6.

History blocks of the range:

- Written by the gather: 2026-12-10 15:14Z · rewritten · from `explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md`, "1. What changed, row by row" · by climb batch 40 gather: rung Y's record.md, 'Sentences of entries that this rung makes false', as its skeptic corrected them (e614e9533d) (cites [S4])

Report sections that the entry cites: [S3] `compile-ladder/plan-31/probes/model-closure-check.md`, "1. The counts"; [S8] `reviews/phase3-exit/zero-audit.md`, "A.2 Scope"; [S9] `compile-ladder/rung-system-natives/REPORT.md`, "The checker over System".

## F-344, changed

- Size: at the base 1307 characters; at the landing 1371 characters; now 1371 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-344 **Under walk, a value of the four string objects is read at its trait `String`, and a value of `Ratio` at `QQ`, where walk infers a static argument.** The four are `FlatString`, `CatString`, `EmptyString` and `SubString`, and the reading holds also inside tuple types. So `Cell("s")` is a `Cell[\String\]` and `Cell(q)` for `q: QQ` a `Cell[\QQ\]`. Walk's type text and its ilk name each of the five by its trait too: `"Hello".ilkName` is `String` (`interpreter/glue/prim/ObjectPrims.java`, `ilk`; `tests/StringIlkWalk`, `tests/RatioReadAtQQWalk`), so a program tells the pieces of a string apart by a `typecase`; the compiled path under the one library still names the objects (R-1388). Walk recognizes each of the five by the component that declares it (`interpreter/evaluator/types/LanguageTypes.java`), at `EvaluatorBase`'s three reads and in `FTraitOrObject.toString`. No other number needs such a reading: `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` are objects of their own names (F-379), so `Cell(3)` is a `Cell[\ZZ32\]` and `<|1, 2, 3|>` an `ArrayList[\ZZ32\]`. Test: `tests/LanguageTypeInstancesWalk`. Detail: `compile-ladder/rung-walk-language-types/REPORT.md`, "What changed and why"; `Ratio` and the ilk, `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row".

Now:

- F-344 **Under walk, a value of the four string objects is read at its trait `String`, and a value of `Ratio` at `QQ`, where walk infers a static argument.** The four are `FlatString`, `CatString`, `EmptyString` and `SubString`, and the reading holds also inside tuple types. So `Cell("s")` is a `Cell[\String\]` and `Cell(q)` for `q: QQ` a `Cell[\QQ\]`. Walk's type text and its ilk name each of the five by its trait too: `"Hello".ilkName` is `String` (`interpreter/glue/prim/ObjectPrims.java`, `ilk`; `tests/StringIlkWalk`, `tests/RatioReadAtQQWalk`), so a program tells the pieces of a string apart by a `typecase`; the compiled path under the one library names them so too (`stringOps.fortressTypeName`; `one_library_tests/ObjectIlkAtTraitOneLibrary`). Walk recognizes each of the five by the component that declares it (`interpreter/evaluator/types/LanguageTypes.java`), at `EvaluatorBase`'s three reads and in `FTraitOrObject.toString`. No other number needs such a reading: `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` are objects of their own names (F-379), so `Cell(3)` is a `Cell[\ZZ32\]` and `<|1, 2, 3|>` an `ArrayList[\ZZ32\]`. Test: `tests/LanguageTypeInstancesWalk`. Detail: `compile-ladder/rung-walk-language-types/REPORT.md`, "What changed and why"; `Ratio` and the ilk, `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row".

History blocks of the range:

- Written by the gather: 2026-12-10 15:17Z · rewritten · from `explorations/compile-ladder/rung-runtime-tuple-names/REPORT.md`, "1. What changed and why, row by row" · by climb batch 40 gather: rung R's record.md, 'FACTS sentences that this rung makes false' (cites [S6])

Report sections that the entry cites: [S10] `compile-ladder/rung-walk-language-types/REPORT.md`, "What changed and why"; [S11] `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row".

## F-354, changed

- Size: at the base 2458 characters; at the landing 2516 characters; now 2516 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-354 **A comparison of jars cannot show that a change of the compiler left the compiled code as it was.** Two compiles of one source by different builds need not give the same bytes: the order in which the code generator writes a component class's closure-table fields, some classes' bridge methods and a generic function class's locals follows the JVM's identity hashes (R-996); a dispatch method's tests and a trait's forwarders take one order (`compiler/codegen/DispatchOrderJUTest`, `ForwarderOrderJUTest`). Two cold compiles by one build gave equal classes for `832f7d0d91`'s code, since the default identity hash is the same sequence in each run. With probe Y's patch applied to that code, two compiles of `CompilerBuiltin` by one build differed in 16 of 312 classes. On `d06e4710e5`, two cold compiles of `CompilerBuiltin` by one build, one under `-XX:hashCode=0`, differed in 17 of 241 classes, 16 in a dispatch method's order of tests between excluding arms and 1 in its methods' order; at `85e5eb1568`, with the dispatch method's and the forwarders' one order, they differ in 3 of its 241 classes, and two such compiles of the one library's fourteen components in 37 of 2,189 classes (161 of 2,211 on `4fda056c14`). By reading the code, the orders that still follow the hashes change the bytes and no method that runs. A dispatch method tests two arms that neither is more specific than the other in one order, by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name), so the method that a pair the checker accepts against the rules of overloading runs, as R-918's, no longer varies between builds (read in the code). So the tests, not the bytes, show that a change of the compiler left the prelude undisturbed, and a result that depends on the order can come and go between builds. Measured on `832f7d0d91`'s code and probe Y's patch of it, and on `d06e4710e5` (`compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-996: a bridge's candidates in their declarations' places"), and at `85e5eb1568` (`compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "R-996: the two compiles under the two hash modes"). Detail: `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged".

Now:

- F-354 **A comparison of jars cannot show that a change of the compiler left the compiled code as it was.** Two compiles of one source by different builds need not give the same bytes: the order in which the code generator writes some classes' bridge methods and a generic function class's locals follows the JVM's identity hashes (R-996); a dispatch method's tests, a trait's forwarders and a component class's closure-table fields take one order (`compiler/codegen/DispatchOrderJUTest`, `ForwarderOrderJUTest`, `ClosureTableOrderJUTest`: by name, then line and column). Two cold compiles by one build gave equal classes for `832f7d0d91`'s code, since the default identity hash is the same sequence in each run. With probe Y's patch applied to that code, two compiles of `CompilerBuiltin` by one build differed in 16 of 312 classes. On `d06e4710e5`, two cold compiles of `CompilerBuiltin` by one build, one under `-XX:hashCode=0`, differed in 17 of 241 classes, 16 in a dispatch method's order of tests between excluding arms and 1 in its methods' order; at `85e5eb1568`, with the dispatch method's and the forwarders' one order, they differ in 3 of its 241 classes, and two such compiles of the one library's fourteen components in 37 of 2,189 classes (161 of 2,211 on `4fda056c14`). By reading the code, the orders that still follow the hashes change the bytes and no method that runs. A dispatch method tests two arms that neither is more specific than the other in one order, by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name), so the method that a pair the checker accepts against the rules of overloading runs, as R-918's, no longer varies between builds (read in the code). So the tests, not the bytes, show that a change of the compiler left the prelude undisturbed, and a result that depends on the order can come and go between builds. Measured on `832f7d0d91`'s code and probe Y's patch of it, and on `d06e4710e5` (`compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-996: a bridge's candidates in their declarations' places"), and at `85e5eb1568` (`compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "R-996: the two compiles under the two hash modes"). Detail: `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged".

History blocks of the range:

- Written by the gather: 2026-12-10 15:10Z · rewritten · from `explorations/compile-ladder/rung-compiled-generic-functional/REPORT.md`, "13. FACTS made false" · by climb batch 40 gather: rung F's record.md: the closure-table fields take one order (5627679dd2) (cites [S12])

Report sections that the entry cites: [S13] `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-996: a bridge's candidates in their declarations' places"; [S14] `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "R-996: the two compiles under the two hash modes"; [S15] `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; [S16] `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged".

## F-368, changed

- Size: at the base 3968 characters; at the landing 3918 characters; now 3921 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-368 **Under walk an array literal is built into a library array, at the element type that its place declares, else at the narrowest type that holds its elements.** A place declares the element type where its declared type is an array type: a typed binding, a top-level variable, an object's field, a parameter, an assignment to a variable and a declared return type, and a tuple's element where the tuple's declared type names that array type (`Coercions.coerce`). Inside a tuple bound at a tuple type, also over an `if`, `Coercions.coerceTuple` builds the literal at its element's array type, also where its numerals are not their default, as `t: (RR64[2], ZZ32) = ([1 2], 3)`. As a call's argument the literal is built where the parameter's type converts it, so `sumA([1 2 3])` for `sumA(a: RR64[3])` builds it at `RR64`; an overloaded call builds it at its elements' default before it chooses a declaration. An untyped literal's elements, numerals and typed values alike, meet at the narrowest type that holds them, else at their join (`Numerals.pasteDefault`). A `var` bound in a block to a literal is mutable (`tests/ArrayLiteralLocalVar.fss`). At the top level the literal is built in the variable's cell: `LazilyEvaluatedCell.getValueNull` builds an immutable variable's literal when the cell is first forced, so a reader above the declaration, an importer and `forVarDecl4`'s type check all see the array; `BuildEnvironments.forVarDecl4` builds a `var` variable's. Both call `LHSEvaluator.topLevelArray`, which runs `libraryArray`, the code that builds a literal in a block and in a tuple. The declared size is checked at the top level by `forVarDecl4` and in a block by `LHSEvaluator.forLValue`, with one message (`tests/BlockArrayLiteralSize.fss`). So under walk a table of the model can be a top-level literal with a declared type, as `shp: ZZ32[9] = [...]`; such a line does not compile, since the code generator has no case for an array literal (R-1245). A literal's one written static argument is its element type, so `[[\RR64\] 1 2 3]` is an `RR64` array (`Evaluator.forArrayElements`; `tests/ArrayLiteralStaticArgsWalk.fss`), and other static arguments are refused: a worker's choice, which the curator has not decided (`compile-ladder/rung-walk-rules-triage/REPORT.md` section 10, decision 6). The compiled checker refuses the form, reading the static arguments as the array type's whole list (R-1410). A rank-3 literal puts its horizontal elements on index 1, as the team's library prints an `Array3`, where the specification's rule puts them on the last index; which order holds is the curator's to decide (R-1387). The specification types an untyped literal at the narrowest type that each element is or converts into, as a type parameter's arguments meet, and at the union of their types where none is narrowest (`Specification/basic/expressions/aggregate.tex`, "Array Expressions"); walk departs at a typed value beside a numeral that does not convert into its type, `[k 2.5]` at `Number` (R-1413), takes the join where none is narrowest (R-1414), and stops at an untyped literal whose elements are arrays, which the text pastes (R-1412). Tests: `tests/ObjectFieldArrayLiteral.fss`, `tests/TopLevelArrayLiteral.fss`, `TopLevelArrayLiteralSize.fss`, `TopLevelArrayLiteralElement.fss`, `TypedTupleArrayLiteralWalk.fss`, `ArrayLiteralAssigned.fss`, `ArrayLiteralReturnDeclaredWalk.fss`, `ArrayLiteralArgument.fss`, `ArrayLiteralUntypedWalk.fss`. Detail: `compile-ladder/rung-toplevel-array-literal/REPORT.md`, "What changed and why"; the array literal in a tuple, `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why", and the runs at `RR64[2]`, its `SKEPTIC.md`, "4. My programs, old code against new", and `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "2. R-1323: closed"; the places that declare the type and the untyped literal, `compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why".

Now:

- F-368 **Under walk an array literal is built into a library array, at the element type that its place declares, else at the narrowest type that holds its elements.** A place declares the element type where its declared type is an array type: a typed binding, a top-level variable, an object's field, a parameter, an assignment to a variable and a declared return type, and a tuple's element where the tuple's declared type names that array type (`Coercions.coerce`). Inside a tuple bound at a tuple type, also over an `if`, `Coercions.coerceTuple` builds the literal at its element's array type, also where its numerals are not their default, as `t: (RR64[2], ZZ32) = ([1 2], 3)`. As a call's argument the literal is built where the parameter's type converts it, so `sumA([1 2 3])` for `sumA(a: RR64[3])` builds it at `RR64`; an overloaded call builds it at its elements' default before it chooses a declaration. An untyped literal's elements, numerals and typed values alike, meet at the narrowest type that holds them, else at their join (`Numerals.pasteDefault`). A `var` bound in a block to a literal is mutable (`tests/ArrayLiteralLocalVar.fss`). At the top level the literal is built in the variable's cell: `LazilyEvaluatedCell.getValueNull` builds an immutable variable's literal when the cell is first forced, so a reader above the declaration, an importer and `forVarDecl4`'s type check all see the array; `BuildEnvironments.forVarDecl4` builds a `var` variable's. Both call `LHSEvaluator.topLevelArray`, which runs `libraryArray`, the code that builds a literal in a block and in a tuple. The declared size is checked at the top level by `forVarDecl4` and in a block by `LHSEvaluator.forLValue`, with one message (`tests/BlockArrayLiteralSize.fss`). So under walk a table of the model can be a top-level literal with a declared type, as `shp: ZZ32[9] = [...]`; such a line does not compile, since the code generator has no case for an array literal (R-1245). A literal's one written static argument is its element type, so `[[\RR64\] 1 2 3]` is an `RR64` array (`Evaluator.forArrayElements`; `tests/ArrayLiteralStaticArgsWalk.fss`), and other static arguments are refused, where P-185, the curator's rule on a literal's static arguments, also accepts the array type's whole list that matches the literal. The compiled checker refuses the form, reading the static arguments as the array type's whole list (R-1410). A rank-3 literal puts a row's elements on index 1 and its planes on index 2, as the team's library prints an `Array3`; it builds P-184, the team's layout at rank 3. The specification types an untyped literal at the narrowest type that each element is or converts into, as a type parameter's arguments meet, and at the union of their types where none is narrowest (`Specification/basic/expressions/aggregate.tex`, "Array Expressions"); walk departs at a typed value beside a numeral that does not convert into its type, `[k 2.5]` at `Number` (R-1413), takes the join where none is narrowest (R-1414), and stops at an untyped literal whose elements are arrays, which the text pastes (R-1412). Tests: `tests/ObjectFieldArrayLiteral.fss`, `tests/TopLevelArrayLiteral.fss`, `TopLevelArrayLiteralSize.fss`, `TopLevelArrayLiteralElement.fss`, `TypedTupleArrayLiteralWalk.fss`, `ArrayLiteralAssigned.fss`, `ArrayLiteralReturnDeclaredWalk.fss`, `ArrayLiteralArgument.fss`, `ArrayLiteralUntypedWalk.fss`. Detail: `compile-ladder/rung-toplevel-array-literal/REPORT.md`, "What changed and why"; the array literal in a tuple, `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why", and the runs at `RR64[2]`, its `SKEPTIC.md`, "4. My programs, old code against new", and `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "2. R-1323: closed"; the places that declare the type and the untyped literal, `compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by coordinator: 2026-12-10 15:24Z · rewritten · by coordinator: His answer to review-queue item 539 (P-184): the team's layout at rank 3; the reading that the specification's rule puts a row's elements on the last index at rank 3 was the triage's of 2026-12-08, not the specification's, which states only rank 2; R-1387 retired.
- Written by coordinator (after the landing): 2026-12-10 16:46Z · rewritten · by coordinator: His answer to review-queue item 651 (P-185): the worker's choice of fork H1 is now his rule's element-type form, and walk's refusal of a whole list that matches the literal departs from it.

Report sections that the entry cites: [S17] `Specification/basic/expressions/aggregate.tex`, "Array Expressions"; [S18] `compile-ladder/rung-toplevel-array-literal/REPORT.md`, "What changed and why"; [S19] `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why"; [S20] `SKEPTIC.md`, "4. My programs, old code against new"; [S21] `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "2. R-1323: closed"; [S22] `compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why".

## F-378, changed

- Size: at the base 1699 characters; at the landing 1738 characters; now 1738 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-378 **A compiled method passes a parameter of a declared tuple type as the tuple's elements, and bridges join them to an instance's boxed tuple.** One parameter of a declared tuple type is the tuple's elements, one JVM parameter each; one parameter whose declared type names a type parameter is one boxed JVM parameter at every instance, a tuple among them. The code generator writes a method of the boxed signature that calls a body at the tuple type with the elements, and in a class instantiated at a tuple, the class loader writes, beside each method whose template parameter becomes that tuple, a method that takes the tuple's elements; a dotted call passes the tuple boxed where the receiver's type holds only declarations whose parameter is a type parameter. So the shape of the one library's arrays of rank 2 and 3, a generic trait's methods over its index parameter given bodies at a pair or a triple, compiles and runs against the prelude. A trait whose `extends` clause fixes a supertrait's type parameter at a tuple answers the method at the tuple's elements too (`CodeGen.tupleElementsMethods`; `one_library_tests/OneLibraryRunMatrixRead`, `OneLibraryRunViewBelowMatrix`). A dispatch method's arm for a member at a tuple passes the tuple so too (F-453). Limits: an object's one pair value parameter (R-1055); a generic operator applied to a pair (R-1056); and a call at a pair's elements on a generic trait that an object instantiates at the pair, beside a declaration of the method at two parameters (R-1368). Test: `compiler_tests/TupleIndexMethodCompiled.test`. Detail: `compile-ladder/rung-tuple-parameter/REPORT.md`, "The convention as built", which names the bridges' members.

Now:

- F-378 **A compiled method passes a parameter of a declared tuple type as the tuple's elements, and bridges join them to an instance's boxed tuple.** One parameter of a declared tuple type is the tuple's elements, one JVM parameter each; one parameter whose declared type names a type parameter is one boxed JVM parameter at every instance, a tuple among them. The code generator writes a method of the boxed signature that calls a body at the tuple type with the elements, and in a class instantiated at a tuple, the class loader writes, beside each method whose template parameter becomes that tuple, a method that takes the tuple's elements, and an interface instantiated at the tuple declares that method, abstract (`runtimeSystem/Instantiater.java`, `visitEnd`; `one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait`); a dotted call passes the tuple boxed where the receiver's type holds only declarations whose parameter is a type parameter. So the shape of the one library's arrays of rank 2 and 3, a generic trait's methods over its index parameter given bodies at a pair or a triple, compiles and runs against the prelude. A trait whose `extends` clause fixes a supertrait's type parameter at a tuple answers the method at the tuple's elements too (`CodeGen.tupleElementsMethods`; `one_library_tests/OneLibraryRunMatrixRead`, `OneLibraryRunViewBelowMatrix`). A dispatch method's arm for a member at a tuple passes the tuple so too (F-453). Limits: an object's one pair value parameter (R-1055); and a generic operator applied to a pair (R-1056). Test: `compiler_tests/TupleIndexMethodCompiled.test`. Detail: `compile-ladder/rung-tuple-parameter/REPORT.md`, "The convention as built", which names the bridges' members.

History blocks of the range:

- Written by the gather: 2026-12-10 15:17Z · rewritten · from `explorations/compile-ladder/rung-runtime-tuple-names/REPORT.md`, "1. What changed and why, row by row" · by climb batch 40 gather: rung R's record.md, 'FACTS sentences that this rung makes false' (cites [S6])

Report sections that the entry cites: [S23] `compile-ladder/rung-tuple-parameter/REPORT.md`, "The convention as built".

## F-443, changed

- Size: at the base 3029 characters; at the landing 2841 characters; now 2841 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-443 **Against the one library, a program on the compiled path can die at run time, give another value, or be refused by the checker, where walk runs it.** A run dies at: a `String` read through `Indexed[\Char,ZZ32\]`, at `indices` (R-1357); a list comprehension, after its elements are collected (R-1352); and `tests/StrictEquivalenceRuleWalk.fss` (R-1279). A generic call at a tuple parameter `(T, T)` with a `ZZ32` and a `ZZ64` element, as `tupS((z, w))` for `tupS[\T\](p: (T, T))`, runs with the `ZZ32` element unconverted, where walk gives `ZZ64` for both (R-1379). The ilk of a string or of a `QQ` value names the object that holds it, `FlatString` or `Ratio`, where walk names the trait, `String` or `QQ` (R-1388). A call that opens a value to its size has limits of its own (F-456, the compiled call at an opened size). The checker refuses: a `List`'s or a `PureList`'s open-range subscript `l[#]`, typed at `Indexed`'s (R-1273, R-1159), where a string's `s[2:]` runs, and a `List`'s range subscript `l[1#2]` (R-1283); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); a numeral at a parameter whose trait type the numeral's default extends, as `AnyIntegral`, beside a declaration that a coercion reaches (R-1277; F-366, a numeral at a call); `truncate(-2.5)`, 'Ambiguous call to function truncate', between `RR64`'s and `QQ`'s, where walk answers -2 (R-1396); a numerals' array literal as a call's argument at a parameter of a wider element type, as `sumA([1 2 3])` for `sumA(a: RR64[3])` (R-1378); and, under both libraries, the order on pairs whose elements at one position are numerals of two defaults, as `(1,2) < (1,2.5)` (R-1380). A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time; no program shows it (R-995). Before `main` had its `FORTRESS_LIBRARY=one` selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it; so a fix of one wall can expose another behind it. Evidence: observed in runs, at each row's reproducer where it has one, R-1378 to R-1380 at step 7 of climb batch 39b's gate and R-1396 at step 7 of climb batch 39c's gate; R-1283 has none, and no program shows R-995; the rehearsal observed in its scratch tree. Detail: `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list", for the walls that the gate's step 7 met; R-1378 to R-1380, `compile-ladder/climb-batch-39b/RECORD.md`, "The merged-diff review's corrections"; R-1396, `compile-ladder/climb-batch-39c/RECORD.md`, "The merged-diff review's corrections"; the rehearsal's walls, `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

Now:

- F-443 **Against the one library, a program on the compiled path can die at run time, give another value, or be refused by the checker, where walk runs it.** A run dies at: a `String` read through `Indexed[\Char,ZZ32\]`, at `indices` (R-1357); and `tests/StrictEquivalenceRuleWalk.fss`, at a pair of numerals' `=` (R-1380). A generic call at a tuple parameter `(T, T)` with a `ZZ32` and a `ZZ64` element, as `tupS((z, w))` for `tupS[\T\](p: (T, T))`, runs with the `ZZ32` element unconverted, where walk gives `ZZ64` for both (R-1379). A call that opens a value to its size has limits of its own (F-456, the compiled call at an opened size). The checker refuses: a `List`'s or a `PureList`'s open-range subscript `l[#]`, typed at `Indexed`'s (R-1273, R-1159), where a string's `s[2:]` runs, and a `List`'s range subscript `l[1#2]` (R-1283); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); a numeral at a parameter whose trait type the numeral's default extends, as `AnyIntegral`, beside a declaration that a coercion reaches (R-1277; F-366, a numeral at a call); `truncate(-2.5)`, 'Ambiguous call to function truncate', between `RR64`'s and `QQ`'s, where walk answers -2 (R-1396); a numerals' array literal as a call's argument at a parameter of a wider element type, as `sumA([1 2 3])` for `sumA(a: RR64[3])` (R-1378); and, under both libraries, the order on pairs whose elements at one position are numerals of two defaults, as `(1,2) < (1,2.5)` (R-1380). A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time; no program shows it (R-995). Before `main` had its `FORTRESS_LIBRARY=one` selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it; so a fix of one wall can expose another behind it. Evidence: observed in runs, at each row's reproducer where it has one, R-1378 to R-1380 at step 7 of climb batch 39b's gate and R-1396 at step 7 of climb batch 39c's gate; R-1283 has none, and no program shows R-995; the rehearsal observed in its scratch tree. Detail: `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list", for the walls that the gate's step 7 met; R-1378 to R-1380, `compile-ladder/climb-batch-39b/RECORD.md`, "The merged-diff review's corrections"; R-1396, `compile-ladder/climb-batch-39c/RECORD.md`, "The merged-diff review's corrections"; the rehearsal's walls, `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

History blocks of the range:

- Written by the gather: 2026-12-10 15:14Z · rewritten · from `explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md`, "1. What changed, row by row" · by climb batch 40 gather: rung Y's record.md, 'Sentences of entries that this rung makes false', as its skeptic corrected them (e614e9533d) (cites [S4])
- Written by the gather: 2026-12-10 15:17Z · rewritten · from `explorations/compile-ladder/rung-runtime-tuple-names/REPORT.md`, "1. What changed and why, row by row" · by climb batch 40 gather: rung R's record.md, 'FACTS sentences that this rung makes false' (cites [S6])

Report sections that the entry cites: [S24] `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list"; [S25] `compile-ladder/climb-batch-39b/RECORD.md`, "The merged-diff review's corrections"; [S26] `compile-ladder/climb-batch-39c/RECORD.md`, "The merged-diff review's corrections"; [S27] `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met".

## F-444, changed

- Size: at the base 3608 characters; at the landing 3946 characters; now 3946 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-444 **A compiled call dispatches over every visible declaration of its name below the declaration that the checker names, whichever component declares it, and names an api's uncovered declaration in place of one that the api's cover drops.** Compiled path. The checker hands the code generator, beside the call's applicable candidates, each other visible declaration of the name whose domain lies below the chosen one's, where the set then holds declarations of more than one owner, the calling component or an api (`STypesUtil.reachedOverloadings`); the caller's overload method dispatches over it, each arm naming its member's plain method, which for an imported member is the exporting component's dispatch method (`OverloadSet.AmongApis.invokeParticularMethod`), and for a number of parameters that one member alone has, a method at that member's signature that calls it as a direct call does (`CodeGen.forwardToMember`). A set of one owner keeps the direct call. A direct call or an arm that names an api declaration that the api's cover drops names the cover's uncovered declaration above it, from the one helper that the export check reads (`ExportChecker.uncoveredAbove`; F-282, the export check's cover, by which a wider declaration satisfies an api's narrower one), and casts the result back. A direct call at a generic declaration at the cover names it at the instance that the dropped declaration's parameter types give (`coveredApiGenericCallTarget`; `compiler_tests/GenericCoverCall`); it builds P-182, the export check's 2012 cover, by which a component's wider declaration satisfies an api's narrower one. Not handled: a call of a functional or dotted method; a generic declaration whose static parameters the call does not fix; a varargs or tuple-parameter declaration at the cover; a dispatch arm or a forwarder at a generic declaration at the cover, since `CodeGen.apiDeclarationAbove` reads plain declarations only (read in the code, no run shows it); a reference to a function as a value (R-448); and a call that writes static arguments, which runs the plain declaration (R-1257). A call whose chosen declaration takes static arguments, written or inferred, or where a declaration with a varargs parameter is applicable, keeps the checker's set, its applicable candidates alone, and so does a call with a type assumption among its arguments, which runs the declaration at the assumed type; another component's more specific functional method or declaration of another number of parameters, and another component's more specific declaration at a generic or varargs declaration chosen, are not reached (R-1306, R-1307, R-1308, R-1310). So a compiled call can run another component's declaration, and an api's covered declaration has no method of its own to call. Tests: `compiler_tests/CrossComponentDispatch`, `GenericCoverCall`, `CoverWiderArm`, `CoverWiderCall`, `CallerOverloadArm`, `CallerOverloadArmCovered`, `CrossComponentCoveredTie`, `CrossComponentCoveredTieSwapped`, `CrossComponentDispatchGeneric`, `CrossComponentDispatchAssumption`, `CrossComponentDispatchArity`; `one_library_tests/OneLibraryRunHalf`, `OneLibraryRunVarargs`, `OneLibraryCrossComponentVarargs`. Detail: `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why"; the set kept at a generic, a varargs or an assumed call, and the method at one member's signature, `compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md`, "The fixes"; a generic declaration at the cover, `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333".

Now:

- F-444 **A compiled call dispatches over every visible declaration of its name below the declaration that the checker names, whichever component declares it, and names an api's uncovered declaration in place of one that the api's cover drops.** Compiled path. The checker hands the code generator, beside the call's applicable candidates, each other visible declaration of the name whose domain lies below the chosen one's, where the set then holds declarations of more than one owner, the calling component or an api (`STypesUtil.reachedOverloadings`); the caller's overload method dispatches over it, each arm naming its member's plain method, which for an imported member is the exporting component's dispatch method (`OverloadSet.AmongApis.invokeParticularMethod`), and for a number of parameters that one member alone has, a method at that member's signature that calls it as a direct call does (`CodeGen.forwardToMember`). A set of one owner keeps the direct call. A direct call or an arm that names an api declaration that the api's cover drops names the cover's uncovered declaration above it, from the one helper that the export check reads (`ExportChecker.uncoveredAbove`; F-282, the export check's cover, by which a wider declaration satisfies an api's narrower one), and casts the result back. A direct call at a generic declaration at the cover names it at the instance that the dropped declaration's parameter types give (`coveredApiGenericCallTarget`; `compiler_tests/GenericCoverCall`); it builds P-182, the export check's 2012 cover, by which a component's wider declaration satisfies an api's narrower one. Not handled: a call of a functional or dotted method; a generic declaration whose static parameters the call does not fix; a varargs or tuple-parameter declaration at the cover; a dispatch arm or a forwarder at a generic declaration at the cover, since `CodeGen.apiDeclarationAbove` reads plain declarations only (read in the code, no run shows it); a reference to a function as a value that no call's parameter receives, where its declarations take several numbers of arguments, as `println`'s, or one is generic or varargs (R-1420); and a call that writes static arguments, which runs the plain declaration (R-1257). A reference passed where a call's parameter of arrow type receives it names its member, or the cover's declaration above a covered one (F-473; `one_library_tests/OneLibraryRunLibraryFunctionValue`). A call whose chosen declaration takes static arguments, written or inferred, or where a declaration with a varargs parameter is applicable, keeps the checker's set, its applicable candidates alone, and so does a call with a type assumption among its arguments, which runs the declaration at the assumed type; another component's more specific functional method or declaration of another number of parameters, and another component's more specific declaration at a generic or varargs declaration chosen, are not reached (R-1306, R-1307, R-1308, R-1310). So a compiled call can run another component's declaration, and an api's covered declaration has no method of its own to call. Tests: `compiler_tests/CrossComponentDispatch`, `GenericCoverCall`, `CoverWiderArm`, `CoverWiderCall`, `CallerOverloadArm`, `CallerOverloadArmCovered`, `CrossComponentCoveredTie`, `CrossComponentCoveredTieSwapped`, `CrossComponentDispatchGeneric`, `CrossComponentDispatchAssumption`, `CrossComponentDispatchArity`; `one_library_tests/OneLibraryRunHalf`, `OneLibraryRunVarargs`, `OneLibraryCrossComponentVarargs`. Detail: `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why"; the set kept at a generic, a varargs or an assumed call, and the method at one member's signature, `compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md`, "The fixes"; a generic declaration at the cover, `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333".

History blocks of the range:

- Written by the gather: 2026-12-10 15:10Z · rewritten · from `explorations/compile-ladder/rung-compiled-generic-functional/REPORT.md`, "13. FACTS made false" · by climb batch 40 gather: rung F's record.md: R-448's limit made true, R-1420 the refusal left (cites [S12])

Report sections that the entry cites: [S28] `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why"; [S29] `compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md`, "The fixes"; [S30] `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333".

## F-450, changed

- Size: at the base 2997 characters; at the landing 3011 characters; now 3011 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-450 **C4's step and Adam, written with every array sized from the `nat` static parameters of one generic object instantiated at C4's numerals, run under walk with C4's values and check without error under the compiled checker against the one library.** The copy is a probe's, in `compile-ladder/plan-39/probes/static-hyperparameters/c4s/`, and the model's files are unchanged: it changes model lines, which by P-87 go to the curator as diffs (`c4s/*.diff`) before any is built. It declares `object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]`, made once as `Gpt[\16, 16, 4, 4, 27\]()`, with the step and Adam as its methods. Each size is one of its parameters, arithmetic on them such as `4 nEmbd` or `2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd`, a method's own size inferred from an argument (`step[\nat nb, nat np\]`), or a witness made at those sizes, such as `N[\nb nHead\]`. Under walk the loss, the gradient and the Adam state equal C4's on the same inputs to a difference of 0.0, with the weights read through a view whose shape each call writes (`MicroGptStatic`) or as nine named, typed views at static offsets (`MicroGptViews`). The checker reports no error site in the copy's vocabulary, loaders and model, where C4 has 42 (F-58, C4's sites), and it reports errors planted at the end of `step`, `adam` and the training loop, so it reads each body to its end. Limits: the vocabulary is decision D's sized one (P-87, decision D's diff), and four more edits of the copy's vocabulary and loaders, not about sizes, are needed to reach no site; under walk a generic method's declared type that writes arithmetic on the method's own size stops where its object is made (R-1337), so the corpus keys take their size as a static argument at the call; relations between sizes, such as `nEmbd = nHead headDim`, are checked at run time, since no solver of sizes is built (R-767); a view's shape is written at its call, since a static type cannot depend on `matShape`'s run-time index. On the compiled path the vocabulary and the model compile, and a run stops before the step: first at R-1172, which refuses the loaders' component for its import of `File`; what stops a run behind it is not measured; a compiled call at a size known only at run time runs (F-456, the compiled call at an opened size). A copy whose loaders read no file, so that R-1172 does not stop it, reached the mask, the first matrix that the object builds; whether a run passes the mask is not measured; a matrix that the library builds loads (F-453, the library's matrices with the verifier on). Observed in runs at code equal to `690f0eaa69`, with no test: `c4s/walk.sh` on `MicroGptStaticQuick` and `MicroGptViewsQuick`, 17 of 17 checks each against C4, and F-58's count command with the folder's `sites.py`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "3. C4's step in this route" and "4. The curator's addition: the nine weights as named, typed views".

Now:

- F-450 **C4's step and Adam, written with every array sized from the `nat` static parameters of one generic object instantiated at C4's numerals, run under walk with C4's values and check without error under the compiled checker against the one library.** The copy is a probe's, in `compile-ladder/plan-39/probes/static-hyperparameters/c4s/`, and the model's files are unchanged: it changes model lines, which by P-87 go to the curator as diffs (`c4s/*.diff`) before any is built. It declares `object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]`, made once as `Gpt[\16, 16, 4, 4, 27\]()`, with the step and Adam as its methods. Each size is one of its parameters, arithmetic on them such as `4 nEmbd` or `2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd`, a method's own size inferred from an argument (`step[\nat nb, nat np\]`), or a witness made at those sizes, such as `N[\nb nHead\]`. Under walk the loss, the gradient and the Adam state equal C4's on the same inputs to a difference of 0.0, with the weights read through a view whose shape each call writes (`MicroGptStatic`) or as nine named, typed views at static offsets (`MicroGptViews`). The checker reports no error site in the copy's vocabulary, loaders and model, where C4 has 42 (F-58, C4's sites), and it reports errors planted at the end of `step`, `adam` and the training loop, so it reads each body to its end. Limits: the vocabulary is decision D's sized one (P-87, decision D's diff), and four more edits of the copy's vocabulary and loaders, not about sizes, are needed to reach no site; under walk a generic method's declared type that writes arithmetic on the method's own size stops where its object is made (R-1337), so the corpus keys take their size as a static argument at the call; relations between sizes, such as `nEmbd = nHead headDim`, are checked at run time, since no solver of sizes is built (R-767); a view's shape is written at its call, since a static type cannot depend on `matShape`'s run-time index. On the compiled path the vocabulary and the model compile; the loaders' import of `File` no longer stops them (`one_library_tests/OneLibraryFileRead`), and what stops a run before the step is not measured; a compiled call at a size known only at run time runs (F-456, the compiled call at an opened size). A copy whose loaders read no file, made while R-1172 stopped the loaders' import of `File`, reached the mask, the first matrix that the object builds; whether a run passes the mask is not measured; a matrix that the library builds loads (F-453, the library's matrices with the verifier on). Observed in runs at code equal to `690f0eaa69`, with no test: `c4s/walk.sh` on `MicroGptStaticQuick` and `MicroGptViewsQuick`, 17 of 17 checks each against C4, and F-58's count command with the folder's `sites.py`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "3. C4's step in this route" and "4. The curator's addition: the nine weights as named, typed views".

History blocks of the range:

- Written by the gather: 2026-12-10 15:14Z · rewritten · from `explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md`, "1. What changed, row by row" · by climb batch 40 gather: rung Y's record.md, 'Sentences of entries that this rung makes false', as its skeptic corrected them (e614e9533d) (cites [S4])
- Written by the gather: 2026-12-10 15:27Z · rewritten · by climb batch 40 gather: R-1172 closed by climb batch 40's rung Y (8b04e74170): the copy's reason stated as past

Report sections that the entry cites: [S31] `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "3. C4's step in this route".

## F-451, changed

- Size: at the base 1883 characters; at the landing 1883 characters; now 1883 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-451 **On the compiled path against the one library, vectors sized by a generic object's `nat` static parameters, or by arithmetic on them, run.** Each such size has its value at run time: in `Gpt[\16, 16, 4, 4, 27\]`, `4 nEmbd` is 64 as the vector's length, as a static argument that a generic function reads back, and in class names such as `Gpt⟦16,16,4,4,27⟧`. The same vectors run with the sizes as static parameters of a generic function, of a generic trait with method bodies that an object extends at numerals, or of witnesses passed as values. So do a loader generic in its size, called at a static argument that the object computes, which checks the count that it reads (`loadN[\2 vocabSize nEmbd + …\](count, f)`), and a program's own views below `Matrix` over one flat vector: objects that extend `Matrix[\RR64,r,c\]` at an offset that is a value or a static parameter, read by `get((i, j))`, also over a vector that a whole-vector update made. The read `a[i, j]` of a matrix runs (`one_library_tests/OneLibraryRunMatrixRead`). Limits: an unsized array moved into a sized vector by a copy, `cast` or `typecase` is not measured; the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:2809`; the ladder's `L14VecArith`, observed at `deddc90f83`), but is not run at a vector sized by a generic object's parameters. Observed in runs at code equal to `690f0eaa69`, the verifier on, with no test: `ShpVec`, `ShpFn`, `ShpTrait`, `ShpWitness`, `ShpDataSized` and `ShpViews` in `compile-ladder/plan-39/probes/static-hyperparameters/` print PASS under its `shp.sh`, which compiles with `FORTRESS_LIBRARY=one`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; `scale`, `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

Now:

- F-451 **On the compiled path against the one library, vectors sized by a generic object's `nat` static parameters, or by arithmetic on them, run.** Each such size has its value at run time: in `Gpt[\16, 16, 4, 4, 27\]`, `4 nEmbd` is 64 as the vector's length, as a static argument that a generic function reads back, and in class names such as `Gpt⟦16,16,4,4,27⟧`. The same vectors run with the sizes as static parameters of a generic function, of a generic trait with method bodies that an object extends at numerals, or of witnesses passed as values. So do a loader generic in its size, called at a static argument that the object computes, which checks the count that it reads (`loadN[\2 vocabSize nEmbd + …\](count, f)`), and a program's own views below `Matrix` over one flat vector: objects that extend `Matrix[\RR64,r,c\]` at an offset that is a value or a static parameter, read by `get((i, j))`, also over a vector that a whole-vector update made. The read `a[i, j]` of a matrix runs (`one_library_tests/OneLibraryRunMatrixRead`). Limits: an unsized array moved into a sized vector by a copy, `cast` or `typecase` is not measured; the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:2811`; the ladder's `L14VecArith`, observed at `deddc90f83`), but is not run at a vector sized by a generic object's parameters. Observed in runs at code equal to `690f0eaa69`, the verifier on, with no test: `ShpVec`, `ShpFn`, `ShpTrait`, `ShpWitness`, `ShpDataSized` and `ShpViews` in `compile-ladder/plan-39/probes/static-hyperparameters/` print PASS under its `shp.sh`, which compiles with `FORTRESS_LIBRARY=one`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; `scale`, `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

History blocks of the range:

- Written by the gather: 2026-12-10 15:28Z · rewritten · by climb batch 40 gather: citation re-mapped: git diff -U0 206b7614a0 HEAD -- Library/FortressLibrary.fss, hunk @@ -2808,0 +2809,2 @@ (rung Y's Vector + and - with a number) moves the base's 2809, Vector's scale, to 2811

Report sections that the entry cites: [S32] `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; [S33] `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

## F-456, changed

- Size: at the base 2194 characters; at the landing 2274 characters; now 2274 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-456 **A compiled call that opens a value to its size instantiates the called function when the call runs, at the size read off the value.** Compiled path, both libraries. Where the checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size (F-270) at a call, the code generator loads the callee's template at run time through `RTHelpers.loadClosureClass`, as a dispatch method's generic arm does, with the opened size's descriptor read off the argument that carries it and every other static argument's descriptor pushed, a static parameter of the enclosing generic's through the class loader's `CONST.RTTI` (`CodeGen.openedSizeCall`, `MethodInstantiater.RTTI_METHOD`); at the call no class name holds the opened size, and a type that names it is written at its nearest supertype that names none. So `array[\E\](n)` at a size computed at run time, which passes `reflect(n)` to a generic of rank 1 to 3, runs, and so do a list that grows and the ten programs of the compile ladder that stopped at load at such a size, as `V01Vec` and `V20Heads`, observed once at `ac5c0f3140`. Limits, shown by runs: a value that the call returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369); at a tuple element type, as `array[\(ZZ32,String)\](m)`, the instance is named at `ConcreteTuple⟦…⟧` and dies (R-1371); the checker refuses such a call as a juxtaposition operand (R-1370). Limits (read in the code): an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter keeps the callee's class named by the opened size, and dies at load; no table caches the instance between calls (cost not measured). The choice a later worker would get wrong: a static argument of the enclosing generic has no RTTI class of its own name (`E$RTTIc` does not exist); push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites. Tests: `compiler_tests/NatOpenRun`, `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`. Detail: `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why", R-1173, and "The ladder".

Now:

- F-456 **A compiled call that opens a value to its size instantiates the called function when the call runs, at the size read off the value.** Compiled path, both libraries. Where the checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size (F-270) at a call, the code generator loads the callee's template at run time through `RTHelpers.loadClosureClass`, as a dispatch method's generic arm does, with the opened size's descriptor read off the argument that carries it and every other static argument's descriptor pushed, a static parameter of the enclosing generic's through the class loader's `CONST.RTTI` (`CodeGen.openedSizeCall`, `MethodInstantiater.RTTI_METHOD`); at the call no class name holds the opened size, and a type that names it is written at its nearest supertype that names none. So `array[\E\](n)` at a size computed at run time, which passes `reflect(n)` to a generic of rank 1 to 3, runs, and so do a list that grows and the ten programs of the compile ladder that stopped at load at such a size, as `V01Vec` and `V20Heads`, observed once at `ac5c0f3140`; at a tuple element type, as `array[\(ZZ32,String)\](m)`, the instance is named at the tuple type, `Tuple⟦…⟧`, as the code names it, and runs (`one_library_tests/OneLibraryRunOpenedSizeTupleElement`). Limits, shown by runs: a value that the call returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369); the checker refuses such a call as a juxtaposition operand (R-1370). Limits (read in the code): an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter keeps the callee's class named by the opened size, and dies at load; no table caches the instance between calls (cost not measured). The choice a later worker would get wrong: a static argument of the enclosing generic has no RTTI class of its own name (`E$RTTIc` does not exist); push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites. Tests: `compiler_tests/NatOpenRun`, `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`. Detail: `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why", R-1173, and "The ladder".

History blocks of the range:

- Written by the gather: 2026-12-10 15:17Z · rewritten · from `explorations/compile-ladder/rung-runtime-tuple-names/REPORT.md`, "1. What changed and why, row by row" · by climb batch 40 gather: rung R's record.md, 'FACTS sentences that this rung makes false' (cites [S6])

Report sections that the entry cites: [S34] `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why".

## F-473, added

- Size: at the base none; at the landing 2575 characters; now 2575 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-473 **A compiled reference to an overloaded function as a value, where a call's parameter of arrow type receives it, runs the most specific declaration whose domain holds the receiving domain, named in the component or api that declares it.** Compiled path, both libraries. `CodeGen.forFnRef` takes the declaration without static parameters whose domain holds the receiving arrow type's (`declarationReceivedAt`), finds it among the members that the overload rewriter's declaration lists with their apis (`declarationAt`), and names its closure by that member's class and plain method, which is the member or the dispatch among it and the declarations below it, so a value received at `Any -> ZZ32` runs `hh(x: ZZ32)` on a `ZZ32`; an api member that the api's cover drops is named by the cover's declaration above it, at its own arrow type, cast to the receiving one (`apiDeclarationAbove`). The receiving type is each parameter's of the call that compiles the argument, a forked argument's too: its task holds the closure at the parameter's arrow type (`genParallelExprs`). Where no call's parameter receives the name (`f = hh`, `g: ZZ32 -> ZZ32 = hh`, a parameter of type `Any`; a variable's declared type is not read), the value is the overloaded function at the one number of arguments that all its declarations take, cast at a call through a local variable that holds it and where it is bound or passed at an arrow type; declarations of several numbers, a generic one or a varargs one are refused (R-1420); held in a top-level variable or in a local that a function expression captures, it dies, 'Unable to read serialized data for Intersection??' (R-1421); returned at a declared arrow type, it dies where its result is called, 'IncompatibleClassChangeError' (R-1422). A generic member is never taken: the checker refuses such a reference unless a plain declaration fits the receiving type (R-1009). The reference's one name is the set's (`println{FortressLibrary...}`), and its `getNewOverloadings()` was empty at code generation for the library's `println`, so a member's api comes from the `_RewriteFnOverloadDecl` that lists the members. Tests: `compiler_tests/OverloadedFnValue`, `one_library_tests/OneLibraryRunOverloadedFunctionArgument` (C5's form, a plain `sgn` beside a generic one), `OneLibraryRunLibraryFunctionValue` (the library's `println`, covered, `match`, `strToInt`). Detail: `compile-ladder/rung-compiled-generic-functional/REPORT.md`, "1. What changed and why"; the forked argument, `SKEPTIC.md` beside it, "The fix, the trim, the corrections".

History blocks of the range:

- Written by the gather: 2026-12-10 15:10Z · added · from `explorations/compile-ladder/rung-compiled-generic-functional/REPORT.md`, "1. What changed and why" · by climb batch 40 gather: rung F's hand-over (record.md), its placeholders R-1420 to R-1422, the forked argument the skeptic's fix ed0427786b (cites [S35])

Report sections that the entry cites: [S35] `compile-ladder/rung-compiled-generic-functional/REPORT.md`, "1. What changed and why".

## F-474, added

- Size: at the base none; at the landing 1325 characters; now 1325 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-474 **A generic functional method of a generic trait or object compiles as a template over the type's static parameters followed by its own, and a call names it at the receiver's instance of the type's.** Compiled path. The method's top-level wrapper class (`CodeGen.functionalMethodWrapper`) is generic in the type's static parameters and then the method's, as the method's schema lists them; `forFunctionalRef` and `forFnRef` prepend the receiver's static arguments where the call gives fewer than the schema's (`receiverOfTemplate`, `templateStaticArgs`), and keep a call's arguments that are already the schema's every one. So an object's own method (`glue[\nat e\](self, b: Bx[\r,e\])` in `object Bx[\nat p, nat r\]`), a generic trait's method inherited by an object and an override of one in a generic subtrait each run. Not reached: a generic functional method with self not first in a plain trait (R-594); one overloaded beside a plain one (R-724). Under walk, such a call that writes the method's own static argument, `glue[\4\](a, b)`, stops (R-1423). Tests: `compiler_tests/GenericObjectFunctionalMethodCompiled`, `GenericTraitGenericFunctionalMethod` (and its `Link` test), `GenericTraitFunctionalMethodOverride`. Detail: `compile-ladder/rung-compiled-generic-functional/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-10 15:10Z · added · from `explorations/compile-ladder/rung-compiled-generic-functional/REPORT.md`, "1. What changed and why" · by climb batch 40 gather: rung F's hand-over (record.md); R-1423 the skeptic's walk row (cites [S35])

Report sections that the entry cites: [S35] `compile-ladder/rung-compiled-generic-functional/REPORT.md`, "1. What changed and why".

## F-475, added

- Size: at the base none; at the landing 962 characters; now 962 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-475 **A program that imports `File` compiles, links and runs under the one library: `File` and `FileSupport` pass every stage of the compiled checker, and `FileReadStream` reads a file by `readLine`, by `lines()` and by `characters()`, a generator of `Char`.** The api declares `ReadStream`'s `characters()` at `Generator[\Char\]`, the component's header (`Library/FileSupport.fsi:100`), and `FileReadStream` in `Writer.fsi`'s form, `extends { ReadStream, FileStream }` with no restated members (`Library/File.fsi:19-23`); `FileSupport.fss` reads `eof` and `ready` as getters, without `()`. Limits: the parallel generator `lines()` under a `SUM` was run once compiled, 25 lines counted, with no test; `File` and `FileSupport` stay outside the distance's fourteen, checked by the link of every gate. Test: `one_library_tests/OneLibraryFileRead`. Detail: `compile-ladder/rung-library-loaders-comprehension/REPORT.md`, "2. R-1172: `File` against `FileSupport`".

History blocks of the range:

- Written by the gather: 2026-12-10 15:14Z · added · from `explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md`, "2. R-1172: `File` against `FileSupport`" · by climb batch 40 gather: rung Y's hand-over (record.md) (cites [S36])

Report sections that the entry cites: [S36] `compile-ladder/rung-library-loaders-comprehension/REPORT.md`, "2. R-1172: `File` against `FileSupport`".

## F-476, added

- Size: at the base none; at the landing 1165 characters; now 1165 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-476 **A comprehension makes each element's singleton at its own static argument `T`, so compiled under the one library a list comprehension gives its elements, and under walk the covariant collection joins values of two instantiations of one generic object.** `covariantCompr[\T,R\]` passes its `Comprehension` the function `fn (a: T): AnyCovColl => Singleton[\T\](a)` (`Library/CovariantCollection.fss:154-157`); the plain `CVSingleton(a: Any)`, whose `T` the checker fixes at `Any`, stays for its other callers (`:152`). Under walk the same singletons make a list or map comprehension of matrices of two sizes hold each and a list comprehension written at a self-bounded type parameter that nothing fixed answer its elements, where both ended in `fail` and `CastError`; a comprehension of two objects with no narrowest common supertype answers a list at walk's instance of its unwritten `T`, `Any`. Tests: `one_library_tests/OneLibraryListComprehension`, `tests/CovariantCollectionArmsWalk.fss`, `tests/OpenParameterListComprehensionWalk.fss`. Detail: `compile-ladder/rung-library-loaders-comprehension/REPORT.md`, "3. R-1352: the comprehension's singletons".

History blocks of the range:

- Written by the gather: 2026-12-10 15:14Z · added · from `explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md`, "3. R-1352: the comprehension's singletons" · by climb batch 40 gather: rung Y's hand-over (record.md); the join of two objects, its skeptic's SkComprWalk (SKEPTIC.md, section 4) (cites [S37])

Report sections that the entry cites: [S37] `compile-ladder/rung-library-loaders-comprehension/REPORT.md`, "3. R-1352: the comprehension's singletons".

## F-477, added

- Size: at the base none; at the landing 1524 characters; now 1524 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-477 **The compiled run time names a static argument that it forms from a run-time descriptor as the code generator names the type: a tuple `Tuple⟦…⟧`, an arrow `Arrow⟦D,R⟧`.** Compiled path, both libraries. `RTHelpers` forms a generic RTTI's class and a dispatcher's or an opened call's instance from each descriptor's `className()`, its only reader; `TupleRTTI.className()` writes `Tuple⟦…⟧`, `ArrowRTTI.className()` `Arrow⟦D,R⟧` with the domain one type, the snowman for none and a tuple for several (`NamingCzar.makeAnArrowDescriptor`), and a payload object's RTTI its payload class; `ConcreteTuple` and `AbstractArrow` stay the stems of the classes of tuple and function values (`Naming.rttiClassToBaseClass`). So `|ms|` and `seq(ms)` over a varargs array of matrices or of functions, `|_|` of a list of pairs and `array[\(ZZ32,String)\](m)` at a size computed at run time run. Limits: a dispatch that reads an RTTI at a tuple or arrow static argument still dies, since the code generator names the RTTI factory's class without `$RTTIc` (R-1300), and an exception in an RTTI's initialisation shows as 'IllegalMonitorStateException' (R-1426). `className()` is a static argument's name, not a class's stem: a new kind of descriptor writes the code generator's name for its type there. Tests: `one_library_tests/OneLibraryRunTupleIndexedArrays`, `OneLibraryRunArrowIndexedArrays`, `OneLibraryRunOpenedSizeTupleElement`. Detail: `compile-ladder/rung-runtime-tuple-names/REPORT.md`, "1. What changed and why, row by row".

History blocks of the range:

- Written by the gather: 2026-12-10 15:17Z · added · from `explorations/compile-ladder/rung-runtime-tuple-names/REPORT.md`, "1. What changed and why, row by row" · by climb batch 40 gather: rung R's hand-over (record.md), its NEW-R-1 as R-1426 (cites [S6])

Report sections that the entry cites: [S6] `compile-ladder/rung-runtime-tuple-names/REPORT.md`, "1. What changed and why, row by row".

## F-478, added

- Size: at the base none; at the landing 1689 characters; now 1689 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-478 **An operator over two arrays whose types carry no size breaks the Meet Rule beside `AdditiveGroup`'s or `MultiplicativeRing`'s functional operator of its name, and neither path refuses it across the library.** Holds for `+` and `-` (`AdditiveGroup[\X\]`) and for `×` (`TIMES`) and juxtaposition (`MultiplicativeRing[\X\]`), at `Array[\E,I\]` for any element type and index: an array type without sizes excludes neither trait, so a type can extend both and no declaration covers the meet (`Specification/advanced/overloading.tex`, "Meet Rule"; a function beside a functional method is judged by the rule for functions). Not so for an array and a number (the number pins the trait's parameter, P-157's reading), nor at `Vector`, `Matrix` and `Array3`, which exclude `AnyMultiplicativeRing`, or for `Vector`'s and `Matrix`'s own `+`. So a vocabulary that declares such an operator to clear the checker's sites passes both paths against the library on an invalid overloading; the models' arrays need their sizes in their types instead (decision D, P-87). Defects: R-918 (checker), R-1427 (walk); C4's own `×` over two arrays without sizes (`explorations/run-c4/src/FlatArrays.fss:25`) is such a pair. Evidence: inside one component the checker refuses the shape, 'Invalid overloading of OTIMES', and walk with empty caches, 'fails the Meet Rule'; across the library both run it (`explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/`); test `ProjectFortress/tests/XXXTopLevelArrayPlusBesideAdditiveGroupWalk.fss`. Measured on `2bf480581b`. Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The declarations at unsized types, and those not made".

History blocks of the range:

- Written by the gather: 2026-12-10 15:23Z · added · from `explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The declarations at unsized types, and those not made" · by climb batch 40 gather: rung M's hand-over (record.md), its NEW-M-1 as R-1427 (cites [S38])

Report sections that the entry cites: [S39] `Specification/advanced/overloading.tex`, "Meet Rule"; [S38] `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The declarations at unsized types, and those not made".

## F-479, added

- Size: at the base none; at the landing 1997 characters; now 1997 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-479 **Beside the library's sized generic `DOT` and number-by-vector or number-by-matrix products, a vocabulary's declaration at arrays without sizes is valid only generic in the element type.** At `RR64` alone, as `opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\])`, it overlaps the library's `opr DOT[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](me: Vector[\T,n\], other: Vector[\T,n\])` (`Library/FortressLibrary.fsi:1827-1842`, `:1955-1965`) at `RR64`, neither more specific, nothing at the meet: the Meet Rule refuses it (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"), and both paths refuse it in one component, though both accept it against the library (R-918; R-1429, walk's number-by-array case). Generic in `T` by the library's bound, the library's sized declarations lie inside it and the pair is valid; the number-by-array products need one declaration per rank, since the checker's positional rule refuses `[\T, I extends Index\]` beside the library's `[\T, nat n\]` (`scala_src/typechecker/OverloadingChecker.scala:1059-1062`). C4's and the APL program's vocabularies declare them so (`explorations/run-c4/src/FlatArrays.fsi`, `explorations/apl/mg/FlatArrays2.fsi`). Their `DOT` between arrays of different run-time sizes answers the dot of the longer one's prefix, or dies with Java's `ArrayIndexOutOfBoundsException` in the other order. Evidence: `explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/SkDotCopy.fss`, `SkJuxCopy.fss` refused, `SkDotCopyGen.fss`, `SkJuxCopyGen2.fss` accepted, by `FORTRESS_LIBRARY=one bin/fortress typecheck` and by walk with empty caches (walk loads `SkJuxCopy`, R-1429); the different sizes, `probes/skeptic/SkDotMismatch.fss`, `SkDotMismatch2.fss`. Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"; `SKEPTIC.md` beside it, "Findings and fixes"; the ruling, `JUDGE.md`.

History blocks of the range:

- Written by the gather: 2026-12-10 15:23Z · added · from `explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type" · by climb batch 40 gather: rung M's skeptic's hand-over (record.md), its fix c6e938ed7d upheld by the judge; NEW-M-3 as R-1429; record.md finding 8 on different sizes (cites [S40])
- Written by the gather: 2026-12-10 15:28Z · rewritten · by climb batch 40 gather: citations re-mapped: git diff -U0 206b7614a0 HEAD -- Library/FortressLibrary.fsi, hunk @@ -1789,0 +1790,2 @@ (rung Y's Vector + and -) moves the base's 1825-1840 and 1953-1963 by 2

Report sections that the entry cites: [S41] `Specification/advanced/overloading.tex`, "Declarations with Static Parameters"; [S40] `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type".

## P-30, changed

- Size: at the base 781 characters; at the landing 1039 characters; now 1039 characters, over 600.
- Section now: "The standard and the sources".

At the base:

- P-30 **The check of microGPT under walk after a batch must take less than two minutes.** The two minutes are the curator's limit for the check's three quick programs run at once; the limit is there to spot a major performance regression, and a slower check is to him a waste of time. Each quick program runs only about two forward-and-backward passes of the model, not a full training, and compares the results with reference values. That is enough to show that the model's mathematics still works, and that the library's changes, such as those to the arrays, did not break it. The commit stage of each batch, the step that lands its changes, runs the check as `explorations/coordinator/tools/mg-run.sh`, the quick versions of microGPT's three programs at once, outside the gate.

Now:

- P-30 **The check of microGPT under walk after a batch must take less than two minutes for its three quick programs, and each program's time is counted on its own, against its own last run.** The two minutes are the curator's limit for the run of all three quick programs, raised from one minute when the Fable form of C5 joined C4 and the APL program. Each program's time is counted individually, not as a group: each should run about as fast as it ran at the last landing. The limit and the comparison are there to spot a major performance regression, and a slower check is to him a waste of time. Each quick program runs only about two forward-and-backward passes of the model, not a full training, and compares the results with reference values. That is enough to show that the model's mathematics still works, and that the library's changes, such as those to the arrays, did not break it. The commit stage of each batch, the step that lands its changes, runs the check as `explorations/coordinator/tools/mg-run.sh`, outside the gate.

History blocks of the range:

- Written by coordinator: 2026-12-10 14:31Z · rewritten · by coordinator: Corrected to his words at his ask of 2026-12-10 14:25:32 UTC: 'My relaxing of rule from 1 minute to two was meant for run of all three I then explained that I wanted it to be counted individually, per program. (Scout for exact words to correct the record's Position)'. A Sonnet scout fetched his message of 2026-12-09 15:07:33 UTC whole: 'You can bump the 1 minute limit to 2 minutes for the 3 checks. You know that its purpose is to spot major performance regressions. Maybe we should be timing them individually and like considering their performance, that each of them runs approximately like it ran last time. You can recall the purpose of that gate from the record, I believe. So we do not need to count them as a group, but individually, but the purpose is the same as should be already on the record.' The block of 2026-12-09 15:09Z kept the two minutes and the purpose and left the per-program timing out, as a suggestion waiting for his answer (review-queue item 649); his words of that message already said to count them individually, and his word of 2026-12-10 confirms it. No other message of his on the subject from 2026-12-08 on.
- Written by coordinator: 2026-12-10 15:03Z · rewritten · by coordinator: At his word of 2026-12-10 14:4x UTC, 'That is the wrong interpretation. We were arguing about the contented machines, that these are multi-threaded programs, and like this is wrong interpretation.', on the coordinator's reading of 'run at once' as the three programs started side by side, each timed while the other two run: the reading is cut from the limit and from the tool's sentence. His limit stays in his words, 'meant for run of all three' (2026-12-10 14:25:32 UTC) and 'counted individually, per program'; how the check runs the programs, side by side or one at a time and at how many threads, is not his word yet. His points of 2026-12-08 22:41:38 UTC on contention and threads ('don't quote me yet') stay out.
- Written by coordinator: 2026-12-10 15:07Z · noted · correcting the block of 2026-12-10 15:03Z · by coordinator: His message of 2026-12-10 14:5x UTC corrects the reading of his word in the block named: 'I'm not saying that there's a wrong reading ... I also interpreted the way running at the same time, but I was saying before, if it was like that before and we are running 2 programs in parallel, but with thread count 1, well, then yeah, you might be right, but adding a 3rd program changes the meaning. ... we really then need to think about what we are doing with this measurement, because it's a soft gate ... I don't want to prolong the run too much by running them in sequence, but also 4 threads should be parallel, so wouldn't it be faster to run them at normal thread count that takes the full machine and run them in sequence? Like, let that worker figure that out.' So he did not call the reading wrong: his point is that a third program side by side changes what each time measures. The entry's text stays: it names no form of the run, which the walk-check worker's measurements are to recommend.
- Written by coordinator: 2026-12-10 15:07Z · noted · correcting the block of 2026-12-10 15:03Z · by coordinator: The time of his message that this block quotes, 'That is the wrong interpretation ...', is 2026-12-10T15:01:49Z by the transcript, not 14:4x UTC as the block says.
- Written by coordinator: 2026-12-10 15:07Z · noted · correcting the 1st block of 2026-12-10 15:07Z · by coordinator: The time of his message that this block quotes, 'I'm not saying that there's a wrong reading ...', is 2026-12-10T15:07:12Z by the transcript, not 14:5x UTC as the block says.

## P-87, changed

- Size: at the base 1014 characters; at the landing 1286 characters; now 1286 characters, over 600.
- Section now: "Arrays and the model program".

At the base:

- P-87 **The model's text is the notation, and the vocabulary is repaired around it.** The model is microGPT's three programs; the vocabulary is the array operations that they are written in (`FlatArrays.fss` for C4, the flat program, `FlatArrays2.fss` for the APL-style one, and `explorations/run-c5/fable/lib/` for the Fable form of C5). No operator in the model is replaced by a function call to pass an overload check, as a proposed repair once wrote `planeSum(mask, x)` for `mask + x`; the vocabulary changes instead. Any repair that changes a line of the model is shown to the curator as a diff before it is built. Decision D, returning after the switch-over with the other array decisions (P-85), is such a diff: it gives C4's arrays sized types, in its vocabulary's signatures and in the model lines that these force (`explorations/reviews/decision-d-diff.md`; the patch itself is only in git, in the parent of `84aef6a4f`). Nothing of decision D is applied before microGPT compiles, after the switch-over.

Now:

- P-87 **The model's text is the notation, and the vocabulary is repaired around it.** The model is microGPT's three programs; the vocabulary is the array operations that they are written in (`FlatArrays.fss` for C4, the flat program, `FlatArrays2.fss` for the APL-style one, and `explorations/run-c5/fable/lib/` for the Fable form of C5). No operator in the model is replaced by a function call to pass an overload check, as a proposed repair once wrote `planeSum(mask, x)` for `mask + x`; the vocabulary changes instead. Any repair that changes a line of the model is shown to the curator as a diff before it is built. The loaders that read the model's weight files, `FlatData.fss` beside C4 and `FlatData2.fss` beside the APL program, are part of the model programs, but a fix of one of their lines needs no diff first: the worker makes it and reports how and why, and the curator is told. Decision D, returning after the switch-over with the other array decisions (P-85), is such a diff: it gives C4's arrays sized types, in its vocabulary's signatures and in the model lines that these force (`explorations/reviews/decision-d-diff.md`; the patch itself is only in git, in the parent of `84aef6a4f`). Nothing of decision D is applied before microGPT compiles, after the switch-over.

History blocks of the range:

- Written by coordinator: 2026-12-10 14:27Z · rewritten · by coordinator: His answer of 2026-12-10 14:2x UTC to review-queue item 653 (Q1 of climb batch 40, the loaders' parseRow line), on the coordinator's options 1 (model lines, a diff first) and 2 (data lines, fixed by a rung and listed): '2, with the caveat: they are model programs but you can fix them and inform me how and why without asking for my permission first.' The coordinator reads 'they' as the loaders, the question's subject.

## P-184, added

- Size: at the base none; at the landing none; now 1181 characters, over 600.
- Section now: "Arrays and the model program".

Now:

- P-184 **A rank-3 array literal fills its indices as the team's code does: index 0 is the row, index 1 the position along the row, and index 2 the plane.** So `[1 2; 3 4;; 5 6; 7 8]` holds 2 at `[0,1,0]` and 5 at `[0,0,1]`: a rank-2 literal's indices stay as they are, and the dimension that `;;` adds is the last index. The specification states the layout only at rank 2, where a row's elements are on the second index (`Specification/basic/expressions/aggregate.tex`, "Array Expressions"), and it gains a sentence for rank 3 in the revision form (P-96). The planes-first reading, index 0 the plane and the row's elements on the last index, is not taken. Why: the team's code agrees at rank 3 and the specification does not speak there: Jan-Willem Maessen's literal of November 2007 in `ProjectFortress/tests/array3test.fss` declares `c: ZZ32[3,4,2]` for three rows of four on each of two planes and asserts those bounds, the library's `Array3.asString`, whose printing dates from December 2008, prints index 1 along a row and index 2 as the plane (`Library/FortressLibrary.fss:3368-3392`), and the team's tests `arrayTest2` and `BadBounds` write the same layout; walk builds it.

History blocks of the range:

- Written by coordinator (after the landing): 2026-12-10 15:24Z · added · by coordinator: His answer of 2026-12-10 15:2x UTC to review-queue item 539, on the coordinator's options 1 (planes first, the triage's answer of 2026-12-08, the default that landed) and 2 (planes last, the team's layout): 'Of course, option 2, the worker fucked up, correct it to the team's layout.'
- Written by coordinator (after the landing): 2026-12-10 16:44Z · rewritten · by coordinator: Attribution corrected: git blame stops at 5a68404fdf (David Chase, 2012-07-19), a commit where the conversion cut the parent links; the literal entered array3test in f95d0488e6 (jmaessen, 2007-11-07), and the printing with ';;' in 9afe5fb396 (black, 2008-12-11), by git log -S. The curator was told of the correction at 2026-12-10 16:0x UTC, before item 651.
- Written by coordinator (after the landing): 2026-12-10 16:46Z · noted · correcting the block of 2026-12-10 16:44Z · by coordinator: The block's 'told ... at 2026-12-10 16:0x UTC' is wrong: the correction went to him in the coordinator's reply to his 'next question' of 2026-12-10T15:36:07Z, the message that put item 651.

Report sections that the entry cites: [S17] `Specification/basic/expressions/aggregate.tex`, "Array Expressions".

## P-185, added

- Size: at the base none; at the landing none; now 1203 characters, over 600.
- Section now: "Arrays and the model program".

Now:

- P-185 **An array literal's written static arguments may give its element type alone, as `[[\RR64\] 1 2 3]`, or the array type's whole list, as `[[\RR64, 0, 3\] 1 2 3]`, where the list's lower bounds and sizes match the literal's own.** A literal's lower bounds are 0 and its sizes are counted from its elements, so `[[\RR64, 0, 4\] 1 2 3]`, or a lower bound of 1, is refused; at rank 2 the whole list has five arguments, as `[[\ZZ32, 0, 2, 0, 2\] 11 12; 21 22]`. Walk and the compiled checker accept the same forms. Why: the specification gives the form, `[ [StaticArgs] RectElements ]`, and not its meaning (`Specification/basic/expressions/aggregate.tex`, "Array Expressions"), and the team wrote both readings: Sukyoung Ryu's walk test of April 2008 writes the element type alone (`ProjectFortress/tests/explicitStaticArgsToAggregates.fss`), and her checker case of October 2009 reads the whole list (`scala_src/typechecker/impls/Misc.scala`), by its commit's word tested only against stand-in array traits; the bounds and sizes that a whole list states can be derived from the literal, so the list is accepted where it agrees with them. The compiled checker refuses the element-type form (R-1410).

History blocks of the range:

- Written by coordinator (after the landing): 2026-12-10 16:46Z · added · by coordinator: His position of 2026-12-10T15:46:38Z on review-queue item 651, after the coordinator's options 1 (element type alone, as landed), 2 (the whole list) and 3 (both): 'So I think the checker should accept the short or the long form if the long form matches the values that are derived from it.' ('like, I think we should not refuse RR64 and then 1, 2, 3, because the size of this is obviously 3, so that static parameter can be derived from the literal. Same with the index or lower bound 0'); the coordinator restated it as both forms, a mismatched whole list refused, both paths alike, and at 15:54:23Z he answered 'your summarization of the array literal types looks good to me.'

Report sections that the entry cites: [S17] `Specification/basic/expressions/aggregate.tex`, "Array Expressions".

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md, "F-58's command, step by step"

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

## [S2] explorations/compile-ladder/plan-32/probes/model-diffs.md, "5. The counts for F-58, on the landed tree `c0c35b4f9e`"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-32/probes/model-diffs.md#5. The counts for F-58, on the landed tree `c0c35b4f9e`'`

explorations/compile-ladder/plan-32/probes/model-diffs.md:73-85, 1584 bytes.

~~~~
## 5. The counts for F-58, on the landed tree `c0c35b4f9e`

By the distance stage's driver (`model-closure/run.sh check`), against the one library, measured once on 2026-11-16:

- `FortressLibrary` and its apis: `errors=0` (103 s).
- `Library/System.fss`: 0. `Library/FileSupport.fss`: 24 errors at 17 line-and-column positions (`errors=72` over three stages). `Library/File.fss`: 1.
- C4: **42 distinct sites: `FlatArrays` 31, `FlatData` 3, `MicroGptFlat` 8; `MicroGptFlatQuick` 0.**
- Against F-58's text for `832f7d0d91`: the total and each file's count are equal, and `FlatArrays`' and `FlatData`'s sites are the same. `MicroGptFlat`'s 8 are other sites than before. Gone: `matShape`'s `if` of pairs (41) and line 82's `1.0 s` (R-474 and R-989, closed). New: line 77 twice, `beta1 m` at 77:10 and `(1 - beta1) g` at 77:21, a scalar beside an unsized array, which the typed tuple names of lines 17 to 19 uncovered. The other six are as before: `DOT` at 27, 31 and 34, `view` at 45, `gather` twice at 57.
- Line 43 is no site, with or without `[\ZZ32\]`.

A sentence ready for F-58, in place of "the counts above are those before climb batch 32": "On `c0c35b4f9e`, after climb batch 32, the same command gives the same 42: `FlatArrays` 31 and `FlatData` 3 at the same sites, `MicroGptFlat` 8, of which `matShape`'s `if` of pairs and line 82 are gone and line 77's `beta1 m` and `(1 - beta1) g` are new; `MicroGptFlatQuick` has none."

F-58's words "The checker stops a block at its first failing statement (R-474)" need another source: R-474 is FIXED with another claim (section 3).
~~~~

## [S3] explorations/compile-ladder/plan-31/probes/model-closure-check.md, "1. The counts"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-31/probes/model-closure-check.md#1. The counts'`

explorations/compile-ladder/plan-31/probes/model-closure-check.md:16-33, 2299 bytes.

~~~~
## 1. The counts

| target | distinct sites | what they are |
|---|---|---|
| `Library/FortressLibrary.fss` and its apis | 0 | as the gate's stage (F-53); 68 s |
| `Library/System.fss` | 0 | as F-321 |
| `Library/FileSupport.fss` | 24 | `No such method FileSupport.ReadStream.eof` and `.ready` with the filter each sits in; two bodies typed against their declared `Char` and `ZZ32`; one `seq` return type; one export error (`Closeable`'s `close`) |
| `Library/File.fss` | 1 | the export check: `FileReadStream` at `File.fsi:19`, "different extends clauses, missing members" |
| C4's `FlatArrays.fss` | 31 | 23 are the index bound, in the seven declarations of lines 25 to 32 ("The static argument I does not satisfy the corresponding bound Index"); 1 is `gather`'s `T extends Number` against `Matrix`'s bound (`:169`); 7 are type errors: an unsized `Array` passed where `row`, `row3` and `plane` take a `Matrix` or an `Array3` (`:131`, `:145`, `:151`, `:157`, `:163`), `sizes` on an unsized array (`:184`), and `Diag`'s `mul` body typed `Array2` against `Matrix` (`:42`) |
| C4's `FlatData.fss` | 3 | an unsized array at `parseRow`'s `Vector` (`:63`, `:97`); the indexed assignment `tokm[d, 1 + j] := …` (`:122`) |
| C4's `MicroGptFlat.fss` | 8 | `DOT` on unsized arrays (`:27`, `:31`, `:34`); `view` and `gather` on unsized arrays (`:45`, `:57` twice); `matShape`'s `if` of pairs typed `((), ())` (`:41`); the numeral product of section 2 (`:82`) |
| the APL program's `FlatArrays2.fss` | 41 | the same kinds: index bounds, element bounds, unsized arrays, `map` and `ivmap` results |
| `AplMg.fss`, `FlatData2.fss`, `MicroGptApl.fss` | 4, 3, 6 | the same kinds; one "Could not determine all parameter types of function expression" |
| `AplMgSyntax.fsi`, the APL grammar's api | a crash | `IllegalArgumentException`, "Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null" |

So C4's three files hold 42 sites, the APL program's four hold 54 and a crash, and the two library components that only the loaders import hold 25.

Against the record: F-58 gave 26 for C4 on an earlier library. The rise is the index bound (P-156), which PLAN's phase 5 already names (item 61). `File` was 4 and is 1; `FileSupport` is 24, as it was. The numeral powers that R-533 names (`10.0^(-5)`) pass.
~~~~

## [S4] explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md, "1. What changed, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md#1. What changed, row by row'`

explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md:11-22, 2728 bytes, cut at 2500.

~~~~
## 1. What changed, row by row

| row | commit | the change, by file and member |
|---|---|---|
| R-1172 | `c4e77175c7` | `Library/FileSupport.fsi`: `ReadStream.characters():Generator[\Char\]` (`:100`), `abstract` on `Closeable.close`, `FileStream.fileName`, `Consumable.consume`, `whenUnconsumed`, `ReadStream.eof`, `ready`, `uncheckedReadLine`, `uncheckedReadChar`, `uncheckedRead`. `Library/File.fsi`: `FileReadStream` is `extends { ReadStream, FileStream }` with no members (`:19-23`). `Library/FileSupport.fss`: `eofCheckedReadChar():Char`; `eof` and `ready` read without `()` at the ten sites of `lines`, `chunks`, `FileGenerator.generate`, `FileGenerator.loop`, `SeqFileGenerator.generate` and `.loop`; `FileGenerator.loop`'s pair as `do bu[0#i].loop(f) also do go((2 n) MAX up) end`; `SeqFileGenerator.seq(self): SequentialGenerator[\S\]`. Probe B's patch, applied unchanged. |
| R-1352 | `eb5aa76666` | `Library/CovariantCollection.fss`, `covariantCompr`: the `Comprehension`'s third argument is `fn (a: T): AnyCovColl => Singleton[\T\](a)` in place of `CVSingleton` (`:156-157`); `CVSingleton` stays (`:152`), as `tests/CovCollTest.fss:58`, `:66` call it. |
| R-1383 | `319c8e3144` | `Library/FortressLibrary.fss`: `MappedGenerator.reverse` answers `MappedGenerator[\E,F\]` (`:4055`); `SimpleMappedIndexed` declares `getter reverse(): SimpleMappedIndexed[\E,F,I\] = SimpleMappedIndexed[\E,F,I\](self.g.reverse, self.f)` (`:4080`). Neither is in the api. |
| R-1342, in part | `670f24f305` | trait `Vector`: `opr +(self, other: T): Vector[\T,s0\]` and `opr -(self, other: T): Vector[\T,s0\]`, in the api (`Library/FortressLibrary.fsi:1790-1791`) and the component (`Library/FortressLibrary.fss:2809-2810`), each built by `vector[\T,s0\]().tabulate(...)`, as `Matrix`'s `rmul` and `lmul` are (`:3201-3210`), since the skeptic's fix (`SKEPTIC.md`; the worker's commit cast `map`'s result, as `Vector`'s unary `-` does, which raised `CastError` at a program's own number type); the api's comment on the scalar extension block says so (`.fsi:2869-2874`). C5's vocabulary drops `opr +⟦nat n⟧(a: Vector⟦RR64,n⟧, x: RR64)` and `opr -⟦nat n⟧(...)` (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:21-22` and `.fsi:22-23` at the base). |
| R-1356 | none | traced, not small: section 5. |
| R-1377, R-1397, R-1398, R-1419 | `9ba7585988` | five walk tests respelled at their static types: section 6. |
| R-96 (side effect) | `eb5aa76666`, `ae9ccb91fe` | `tests/CovariantCollectionArmsWalk.f
~~~~

## [S5] explorations/compile-ladder/rung-library-scalar-float/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-scalar-float/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-library-scalar-float/REPORT.md:15-23, 2134 bytes.

~~~~
## 1. What changed and why

**R-1343, `strToFloat`'s exponent** (`Library/FortressLibrary.fss:4905-4922`). The base summed the code points of every character but a sign and the point, so `E`, `-` and the exponent's digits were read as digits, with no error: `strToFloat("4.760494799422893E-5")` was 4.760494799422895. The function now splits the string at the first `E`, else the first `e`, into a mantissa and an exponent read by `strToInt` (which reads `+` and `-` as the sign); it sums the mantissa's digits into an exact `ZZ` as before, and divides by `10^(|frac| - ex)` or multiplies by `10^ex` into one exact `QQ` quotient before its one `.asRR64`. A string without `E` or `e` takes the old path unchanged.

**R-1355, fork L1's refusal** (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:489-527`, `:529-556`). Section 3.

**R-1342, the sized scalar extension** (`Library/FortressLibrary.fsi:2867-2890`, `Library/FortressLibrary.fss:3313-3343`). `+`, `-`, `MIN` and `MAX` between a `Matrix[\T,n,m\]` and a `T`, either way round, eight declarations in the api's scalar extension block, its comment rewritten, and eight bodies in the component after `Matrix`'s scalar `DOT` and juxtaposition, each `cast[\Matrix[\T,n,m\]\](me.map[\T\](fn (e: T): T => e + other))` and alike, the form of `Matrix`'s own `+`, `-` and `scale` (`Library/FortressLibrary.fss:3132-3137`). `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, `Matrix`'s own bound, with `StandardMin[\T\]` or `StandardMax[\T\]` added for `MIN` and `MAX`. The eight at a `Vector[\T,n\]` are left out: section 4. The block's note on `-` (`Library/FortressLibrary.fsi:2875-2877`) now says that `-` is the only operator whose two orders differ, as the block holds sixteen.

**R-1263, `String`'s `||`** (`Library/FortressLibrary.fsi:2658-2660`). The api's trait `String` declares `opr ||(self, b:(Any,Any,Any,Any)):String` and the five- and six-element forms, the component's three (`Library/FortressLibrary.fss:4727-4732`). `FlatString`, compiled against the api, now implements them, and the compiled `println(a: Any)`'s `"" a` finds them.
~~~~

## [S6] explorations/compile-ladder/rung-runtime-tuple-names/REPORT.md, "1. What changed and why, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-runtime-tuple-names/REPORT.md#1. What changed and why, row by row'`

explorations/compile-ladder/rung-runtime-tuple-names/REPORT.md:13-84, 11265 bytes, cut at 2500.

~~~~
## 1. What changed and why, row by row

Commits on `wip/rung-runtime-tuple-names`, in order: `c408437021` (R-1279, R-1371), `5fd592a938` (R-1388), `6acc561fad` (R-1368), `79dc0a5472` (the arrow name). The last code state is `79dc0a5472`.

### R-1279: a tuple named from its run-time type (closes), and R-1371 run once after (closes)

`TupleRTTI.className()` (`compiler/runtimeValues/TupleRTTI.java:43-53`) gave `ConcreteTuple⟦…⟧`, the stem of the class of a tuple value. That name is read in one place only: where the run time forms a static argument's name from a run-time descriptor, in `RTHelpers.getRTTIclass` (`runtimeSystem/RTHelpers.java:35`, `:41`), which names a generic RTTI's class from its factory's arguments, and in `RTHelpers.loadClosureClass` (`:174-175`), which names a dispatcher's or an opened call's instance; and in `TupleRTTI` and `ArrowRTTI` for their elements (`grep -rn 'className()' ProjectFortress/src/com/sun/fortress/compiler ProjectFortress/src/com/sun/fortress/runtimeSystem ProjectFortress/src-one`). The code generator names the same type `Tuple⟦…⟧` (`NamingCzar.makeTupleDescriptor`, `compiler/NamingCzar.java:1276-1285`), so an instance made from run-time types and one the code names were two classes, and a cast between them failed: `|ms|` of a varargs array of matrices (`ReadableArray1⟦Array⟦FRR64,ConcreteTuple⟦…⟧⟧,0,2⟧`), `seq(ms)` (`MappedGenerator⟦…ConcreteTuple…⟧`), `|_|` of a list of pairs, and `array[\(ZZ32,String)\](m)` at a size computed at run time (R-1371, `PrimitiveArray⟦ConcreteTuple⟦…⟧,3⟧` cast to `Array⟦Tuple⟦…⟧,…⟧`). The method now writes `Tuple`. No class's stem comes from this name: each reader puts it inside the brackets of a name whose stem comes from elsewhere, the RTTI's own class from `Naming.rttiClassToBaseClass` (`runtimeSystem/Naming.java:1132-1141`, `ConcreteTuple` for a tuple's), a closure's from the code generator; so `ConcreteTuple` stays the stem of the class that the loader makes for a tuple value (`InstantiatingClassloader.java:342-343`), as fork R1 asks. A nested tuple's descriptor's own class is now `ConcreteTuple⟦Tuple⟦A,B⟧,C⟧`, the class the code generator gives the value (`CodeGen.makeTupleOfSpecifiedType`, `CodeGen.java:4690-4699`, "Concrete" before the type's name), where it was `ConcreteTuple⟦ConcreteTuple⟦A,B⟧,C⟧`, a class no value has.

R-1371's pair, run once after the fix, passed ('Did not see expected failure'), so it was p
~~~~

## [S7] explorations/compile-ladder/rung-default-rendering/REPORT.md, "Defects and their homes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-default-rendering/REPORT.md#Defects and their homes'`

explorations/compile-ladder/rung-default-rendering/REPORT.md:121-140, 12849 bytes, cut at 2500.

~~~~
## Defects and their homes

1. **R-321, the rendering cycle** — home 1, repaired. Its assertions are the 18 `assert` lines of `ProjectFortress/compiler_tests/DefaultRenderRungS.fss:21-48`, each message carrying "ledger row 321" (the last also `FException.java:22-23`). They cover the entry points the row names that a test can reach: `println` (`:18-20`, checked by `run_out_contains=PASS` reaching `:49`), concatenation (`:33`), the prelude singletons `Nothing` and `None` (`:34-35`), and a `throw` of an object with no `asString` reaching its handler (`:42-48`). The transactional entry is gated already by `compiler_tests/AtomicTopLevelObjectVar`, which passes on the repaired tree (`probes/gated-spot-postrepair.txt:3-10`).
2. **The void, tuple and arrow spellings** — home 1: in the native and asserted at `DefaultRenderRungS.fss:27-32`.
3. **`RR32` and `StringVector` values rendered as their type name** (the skeptic's, introduced by the rung's first native) — home 1, repaired in this round: `DefaultRenderRungS.fss:36-41`, failing before the repair (`probes/test-prerepair.txt:11`), passing after (`probes/test-postedit.txt:10-15`), biting under mutation (`probes/mutation-owntostring.txt:17`). `objects.tex:117-122` settles it.
4. **`asDebugString` diverges between the paths** — home 3, ledger R-363 (provisional 354). Walk prints `a Box: Box` (article + `ilkName` + `": "` + `asString`, `FortressBuiltin.fss:42-47`), the compiled path `Box` (`CompilerBuiltin.fss:353` is `self.asString`). The specification's prose never names `asDebugString`, `asExprString` or `ilkName` (`grep -rn 'asExprString\|asDebugString\|ilkName' Specification/basic Specification/basic-lib` prints nothing, rc=1, re-run in this round), so this is the home for a silent specification, not a choice of convenience; the batch record keeps the repair out of this rung because `not_working_library_tests/Comparison1.fss:33-36` asserts `U.asDebugString = "Unordered"`. Probe: `probes/judgement-probes-both-paths.txt`. The gated test asserts nothing about `asDebugString`.
5. **`asExprString` diverges between the paths** (the skeptic's) — home 3, an addition to R-363, for the same reason: the prose is silent (the grep above). Walk prints `no expression for Circ` (`FortressBuiltin.fss:48-49`); the compiled path prints `[no expression for  Circ ]`, brackets from `CompilerBuiltin.fss:352` and the doubled spaces from R-76. It overflowed the stack before the rung, so a loud failure became a quiet divergent
~~~~

## [S8] explorations/reviews/phase3-exit/zero-audit.md, "A.2 Scope"

`facts-extract.sh 'doc:explorations/reviews/phase3-exit/zero-audit.md#A.2 Scope'`

explorations/reviews/phase3-exit/zero-audit.md:31-55, 3390 bytes, cut at 2500.

~~~~
### A.2 Scope

- **The twelve** (`explorations/coordinator/tools/distance/run.sh:85-87`): `FortressLibrary`, `RangeInternals`, `FortressBuiltin`, `NativeArray`, `List`, `String`, `FlatString`, `Stream`, `NatReflect`, `TypeProxy`, `Writer` and `AnyType`.
- **The library has 54 components:** 50 in `Library/` without the three `Compiler*` files, and 4 in `ProjectFortress/LibraryBuiltin/` without `CompilerBuiltin`. The brief's 53 counts the `.fss` files of `Library/` with the compiler's three.
- **`List`'s two imports.** In the stock run their apis are checked only during the `List` target. That target runs with `probe.componentOnly` (`tools/distance/DistanceMulti.java:58`), so the tracked method checks them with no error lines (`add-patch.py:46`, `:70`). Their `@@TC API ... errors=0` lines say they are clean today. Their components are never checked. Checked once each, as the first target, with the stage's own driver:

      TARGETS=Library/CovariantCollection.fss <run.sh copy>   -> #total 12 (export 1, return-type 2, typecheck 9)
        #crash decl  ObjectDecl CovariantCollection.fss:123:1-134:2  TypeError  Cannot handle (LValue ...
        #crash stage component CovariantCollection thunker  TypeError  ...:125:5-126:6: Must provide type for initializer List(sz)
      TARGETS=Library/OneShotFlag.fss <run.sh copy>           -> #total 1 (export: ObjectDecl OneShot at OneShotFlag.fsi:14.1, due to different parameters for object constructors)

  The crash means the checker never typed that declaration, so more errors may sit behind it.
- **The model's four imports.** `explorations/compile-ladder/plan-23/probes/four-imports-base.tsv` and its `NOTES.md` give `System` 2, `File` 4, `FileSupport` 24 and `FortressAst` 1 (an export error over 203 generated objects), and `FortressSyntax` 0, on this code. The four are on microGPT's path: its I/O, its arguments and the APL program's syntax api.
- **The rest of the library, one census.** I ran the stage's driver over the 41 components outside the twelve, in one JVM, all but the compiler's three files and `GeneratorLibrary`:
  - `#total none`, because `Avl.fss`, an Executable kept in `Library/`, stops before the checker: "File Avl.fss has 25 errors.", 'Variable key is not defined.', also under walk.
  - Of the other 40: **624 distinct component errors in 30 components**. The most are in `ReflectiveQuickCheck` and `Random` (63 each), `SkipList` 58, `QuickCheck` 48 and `Heap` 40. `Constants`, `Containment`, `FortressSyntax`, 
~~~~

## [S9] explorations/compile-ladder/rung-system-natives/REPORT.md, "The checker over System"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-system-natives/REPORT.md#The checker over System'`

explorations/compile-ladder/rung-system-natives/REPORT.md:92-110, 1161 bytes.

~~~~
## The checker over System

The planner's command (section 5, probe 3), with `-Djava.io.tmpdir` added, on the final code `ee14222d`:

    SCR=$PWD/tmp/sys-check; mkdir -p $SCR/classes $SCR/caches
    CP=$(bin/fortress_classpath | tail -1)
    javac -nowarn -cp "$CP" -d $SCR/classes explorations/coordinator/tools/checker-count/WorldFlip.java \
        explorations/coordinator/tools/checker-count/shadow-src/com/sun/fortress/compiler/StaticChecker.java
    java -Xmx4g -Xss64m -Djava.io.tmpdir=$PWD/tmp -Dfortress.caches=$SCR/caches -Dfortress.analyzer.overload.cache=false \
        -cp $SCR/classes:$CP WorldFlip -stop check Library/System.fss

Its last lines:

    @@PROBE checkApi System -> errors=0
    @@PROBE checkApi com.sun.fortress.nativeHelpers -> errors=0
    @@PROBE checkComponent System
    ### rc=0

No error line: the checker reads `System` whole, as control B. Its before is the record's, not run again: 'FortressBuiltin.StringVector is undefined.', 'File System.fss has 1 error.' (`plan-28/PROBES.md:93-97`); and the first half alone is control A's two errors, at `Library/System.fss:29` and `:35` (`PROBES.md:99-103`), not built apart here.
~~~~

## [S10] explorations/compile-ladder/rung-walk-language-types/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-language-types/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-walk-language-types/REPORT.md:10-20, 3717 bytes, cut at 2500.

~~~~
## What changed and why

Commits on `wip/rung-walk-language-types`, cut from b430f9f42 (the worktree seeded by `seed-worktree.sh` from `/home/user/fortress-base29`, exit 0, 3 s): `57bddc15c` the tests first, `bfdc5b74c` the fix, `1a48fc6cc` two `XXX` tests of what remains of R-717 and R-824.

- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/LanguageTypes.java:1-97`, new. A table of the nine objects, each with the trait it stands for and the component that declares it (`:30-41`): `Int`, `Long`, `BigNum`, `Float`, `UnsignedLong` of `FortressBuiltin` at `ZZ32`, `ZZ64`, `ZZ`, `RR64`, `NN64`; `FlatString` of `FlatString` and `CatString`, `EmptyString`, `SubString` of `String` at `String`. `traitName(FType)` (`:45-50`) answers the trait's name for an `FTypeObject` that is no generic instance, whose name is in the table and whose declaring component (`declaringComponent`, `:86-96`, the lines of `StaticNativeApp.declaringComponent`) is the table's; so a program's own `Int` or `FlatString` keeps its name. `numberTraitName` (`:53-56`) answers it for the five number objects only. `traitOf(FType)` (`:62-80`) maps a tuple type element by element through `FTypeTuple.make`, and returns for one of the nine the `FTypeTrait` of the trait's name among its transitive supertypes, else the type itself. `FloatLiteral` is not in the table (fork G2).
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java`: the three reads of a value's type, each now `LanguageTypes.traitOf(...)`: `inferWithCoercion`'s first pass, `FType at = LanguageTypes.traitOf(a.type());` (`:602`), whose `at` the varargs unification (`:606-611`) and the unification of a parameter type that mentions a static parameter (`:634-637`) read; `narrowest`'s candidates (`:783-785`); `inferByUnification`'s first pass (`:937`). Nothing else in the file changed; N's head of `inferAndInstantiateGenericFunction` (`:72-94`) is untouched.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/FTraitOrObject.java:189-192`: a trait or object that is no generic instance prints `LanguageTypes.traitName(this)` where it has one, else its name. A generic instance prints its static arguments through their own text, a tuple type its elements', an arrow its domain's and range's, so the nine print by their traits everywhere walk makes a type's text: in every message that prints an `FType` or an object value (`FObject.getString`, `interpreter/evaluator/values/FObject.java:33-35`, an
~~~~

## [S11] explorations/compile-ladder/rung-walk-overloading-names/REPORT.md, "1. What changed, row by row"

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

## [S12] explorations/compile-ladder/rung-compiled-generic-functional/REPORT.md, "13. FACTS made false"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-generic-functional/REPORT.md#13. FACTS made false'`

explorations/compile-ladder/rung-compiled-generic-functional/REPORT.md:167-171, 723 bytes.

~~~~
## 13. FACTS made false

- F-444: "Not handled: ...; a reference to a function as a value (R-448); ..." is false: a reference received at an arrow type names its member, or the cover's declaration above a covered one (`OneLibraryRunLibraryFunctionValue`).
- F-354: "the order in which the code generator writes a component class's closure-table fields, some classes' bridge methods and a generic function class's locals follows the JVM's identity hashes (R-996); a dispatch method's tests and a trait's forwarders take one order" is false for the closure tables, which take one order (`ClosureTableOrderJUTest`).
- F-399, F-455, F-232: nothing made false (R-594 still dies; the bridge's tie and the remaining orders stand).
~~~~

## [S13] explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md, "R-996: a bridge's candidates in their declarations' places"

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

## [S14] explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md, "R-996: the two compiles under the two hash modes"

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

## [S15] explorations/compile-ladder/plan-31/probes/probe-y.md, "6. A finding beside the question: the prelude's jars change with any change of the compiler"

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

## [S16] explorations/reviews/batch-39c-review.md, "R-996 at the curator's word, judged"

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

## [S17] Specification/basic/expressions/aggregate.tex, "Array Expressions"

`facts-extract.sh 'doc:Specification/basic/expressions/aggregate.tex#Array Expressions'`

Specification/basic/expressions/aggregate.tex:117-217, 4489 bytes, cut at 2500.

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
horizontal dimension of an array is the last dimension mentioned in the
array index.  For example:
\input{\home/basic/examples/Expr.Array
~~~~

## [S18] explorations/compile-ladder/rung-toplevel-array-literal/REPORT.md, "What changed and why"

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

## [S19] explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md, "1. What changed and why"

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

## [S20] SKEPTIC.md, "4. My programs, old code against new"

`facts-extract.sh 'doc:SKEPTIC.md#4. My programs, old code against new'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 341 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#4. My programs, old code against new        NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#4. My programs, old code against new -> no such file: SKEPTIC.md

fact

## [S21] explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md, "2. R-1323: closed"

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

## [S22] explorations/compile-ladder/rung-walk-numeral-places/REPORT.md, "1. What changed and why"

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

## [S23] explorations/compile-ladder/rung-tuple-parameter/REPORT.md, "The convention as built"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-tuple-parameter/REPORT.md#The convention as built'`

explorations/compile-ladder/rung-tuple-parameter/REPORT.md:22-31, 1387 bytes.

~~~~
## The convention as built

A compiled method's JVM parameters follow its declaration:

- one parameter of a declared tuple type: the tuple's elements, one JVM parameter each; the body makes the tuple again;
- one parameter whose declared type names a type parameter: one JVM parameter at every instance, the boxed tuple where the instance is a tuple, as the generic trait's interface declares it;
- several parameters: one JVM parameter each, a tuple among them boxed;
- a generic dotted method's closure: the receiver, then the declared parameters one each, so its one tuple parameter is boxed (`convertGenericMethodToClosureDecl`).

Where the instantiated signature and the body's differ, two bridges join them. The code generator writes, in the class that gives a body at the tuple type, a method of the interface's boxed signature that unpacks the tuple and calls the body virtually (`tupleElementsBridge`). The class loader writes, in an instantiated class, beside a method whose template's one parameter is a type parameter that the instance makes a tuple, a method of the elements that packs them and calls it (`Instantiater.visitMethod`). A dotted call chooses the boxed form by the declarations that the receiver's type holds (`callTakesTupleBoxed`); a call through an interface finds only the boxed form, so it must. A function or operator call passes the elements, as before.
~~~~

## [S24] explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md, "Step 7 on the rung's list"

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

## [S25] explorations/compile-ladder/climb-batch-39b/RECORD.md, "The merged-diff review's corrections"

`facts-extract.sh 'doc:explorations/compile-ladder/climb-batch-39b/RECORD.md#The merged-diff review's corrections'`

explorations/compile-ladder/climb-batch-39b/RECORD.md:361-371, 3330 bytes, cut at 2500.

~~~~
## The merged-diff review's corrections

The review's commit, "Fold the review's corrections", after the gate's step 7:

- Rows from step 7's failing candidates: R-1377 (`tests/AnyListElementTypeWalk.fss:13` ill-typed under the static rules), R-1378 (a numerals' array literal refused as an argument at a wider element type, `tests/ArrayLiteralArgument.fss:18`), R-1379 (a tuple parameter `(T, T)` whose `ZZ32` element runs unconverted against the one library, `tests/InferTupleMixedWidthsWalk.fss:22`) and R-1380 (the pair order refused on numerals of two defaults, `tests/TupleOrderMixedWalk.fss:6-7`); R-1373 widened to a type parameter's arguments, `tests/NumeralMeetingRuleWalk.fss:33`, its cause. The other failing candidates are held by R-1245, R-1273, R-1274, R-1293, R-307, R-1374, or are the compiler's prelude's (P-38), or refusals on both paths that a walk `.test` key cannot name.
- R-1375 said that rung N's commits might turn its test red; they do not.
- F-137: a sentence that the batch's rewrite left opening "Nor".
- This record: `Library/CompilerLibrary.fsi:103`, not `:102`; the `[k r]` literal of rung W's revival change, read in the code and asserted by no test; two reserved points of `tests/AnyListElementTypeWalk.fss`.
- `PLAN.md`, phase 4's list "Beside the steps": review-routed.1 to review-routed.7, each a test owed.
- Not a record matter, and the review's blocking finding: step 7's one listed failure, `tests/Array2SliceAtNonzeroBase.fss` under the one library ('run exit 1: java.lang.AbstractMethodError', `RangeInternals$LeftRange2D` without `FullRange`'s `atMost` at a pair), which rung S listed as passing on its own tree (`explorations/compile-ladder/gate/suite-compiled.tsv:19`; S's `REPORT.md`, "The interpreter's suite on the compiled path").
- The gate judge's repair (`JUDGE-gate.md`, `REPAIR-gate.md`): `tests/Array2SliceAtNonzeroBase.fss` left the compiled list by `JUDGE-gate.md`, its line removed from `explorations/compile-ladder/gate/suite-compiled.tsv` (it stood at `:19`); the program file changes no line and stays in the walk suite. The cause is R-1280's kind in the library, `LeftRange2D` (`Library/RangeInternals.fss:749-751`) inheriting through `BoundedRange2D` (`:646`) `BoundedRange`'s abstract `atMost` at the pair (`Library/FortressLibrary.fsi:2407`) and defining it only by `Range2D`'s `atMost(n_i:ZZ32, n_j:ZZ32): Range2D` (`RangeInternals.fss:221`), and R-996's order in the bridge pass, whose tie between incomparable candidates keeps the
~~~~

## [S26] explorations/compile-ladder/climb-batch-39c/RECORD.md, "The merged-diff review's corrections"

`facts-extract.sh 'doc:explorations/compile-ladder/climb-batch-39c/RECORD.md#The merged-diff review's corrections'`

explorations/compile-ladder/climb-batch-39c/RECORD.md:372-381, 2970 bytes, cut at 2500.

~~~~
## The merged-diff review's corrections

The review's commit, "Fold the review's corrections", after the gate's step 7:

- FACTS sentences that the batch's code made false and that no rung's record rewrote: F-258 (walk's exclusion at the meet reads a `comprises` clause for a static parameter of two or more bounds, `boundsMeetNoValue`, rung V's R-713); F-344, F-328 and F-123 (walk's ilk names a string object and a `Ratio` by `String` and `QQ`, and walk instantiates a generic at `QQ` from a `Ratio`, rung V's items 466 and 469); F-349 (the coercion tie at a generic instance, fixed by rung V's R-1359, no longer an open defect); F-452 (walk passes a pair subscript assignment's indices as one index, rung V's item 579); F-446 (a generic functional method's own `where` clause is not read among overloads, R-1393); F-27 (the source of the compiled refusal of its `where` pair, rung O's REPORT.md, section 5).
- Appendix I, the entry "The numeral types, their conversion and their default" (`Specification/appendices/changes.tex:5376`, its effect): the interpreter's departure of R-1384, a numeral that is a function expression's body at a declared return type, which rung D's skeptic filed and no correction named.
- R-387: its whole new line holds walk's `ZZ64` for a size of 2^31 or more read as a value, which R-962's close (`5392ffa5fc`) and `changes.tex` hand to it by the triage's answer to items 34 and 461, and names `tests/NatBigSizeWalk.fss`, which asserts that `ZZ64`.
- This record: rung D's points, "Each row's fix as made", cited R-641's `CodeGen.java` lines for R-996 and R-996's for R-641; rung V's revival change, item 3, said that walk refuses a top-level generic function more specific than a functional method; it does so beside a functional method of a generic trait only (R-1385, `tests/XXXGenericInsidePlainTraitMethodRefusedWalk.fss`).
- `PLAN.md`, phase 4's list "Beside the steps": review-routed.1 ("The code generator:" line), R-1212's gated `XXX` test of `tint`'s pair with both parameters named `T`, the form that rung O respelled to `U` at `compiler_tests/ExclusionExcludingBoundsBox.fss:11`; review-routed.2 ("Walk:" line), `tests/NatBigSizeWalk.fss`, which asserts walk's `ZZ64` at a size read as a value that the triage's answer to items 34 and 461 forbids.
- Rows from step 7's failing candidates: R-1396 (the one library's checker refuses `truncate(-2.5)` as ambiguous between `RR64`'s and `QQ`'s, `tests/ExportAlignedMembersWalk.fss:49`), R-1397 (`tests/ExportAl
~~~~

## [S27] explorations/compile-ladder/plan-31/probes/switch-rehearsal.md, "2. The walls, in the order met"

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

## [S28] explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md:24-40, 7990 bytes, cut at 2500.

~~~~
## 1. What changed and why

**Step 1, the strike (P-182).** `Library/FortressLibrary.fsi` loses `print`, `println` and `errorPrintln` at `Number` and at `Boolean`, six lines (base `:2737-2742`); nothing else of the library changes. A compiled print of a number or a boolean now names `println(Any)`, which the component implements (`Library/FortressLibrary.fss:4816`). `one_library_tests/XXXOneLibraryRunHalf.test` is promoted to `OneLibraryRunHalf.test`, its key `run_out_contains=1/2`, what walk prints for `println(q)` at `q: QQ = 1/2`; `XXXOneLibraryRunVarargs.test`, run once after the strike, passed ('Did not see expected failure', printing 4, 2, 2 and 0, as walk does) and is promoted to `OneLibraryRunVarargs.test`, its key `run_out_contains=REACHED\n4\n2\n2\n0`.

**Step 2, R-1098: a call of an api declaration that the cover drops.** The cover moves out of `uncoveredDeclarations` into helpers of the object `ExportChecker` (`ExportChecker.scala:613-672`): `coveredBy` (`:625`), `uncoveredIn` (`:642`) and the public `uncoveredAbove(ta, fns, d)` (`:656`), which answers, where the cover drops the declared function `d` of an api's functions of one name, the uncovered declared function that covers `d`, the most specific and first by place among several, else null. The export check reads `uncoveredIn` through `uncoveredDeclarations`; the code generator reads `uncoveredAbove`, so the two cannot drift. In the code generator (`CodeGen.java:1861-1949`): `callStaticSingleOrOverloaded` asks `coveredApiCallTarget(x)` (`:1894`), which, for a call without static arguments that names one api declaration, asks `apiDeclarationAbove(api, d)` (`:1920`, memoised per declaration); where it answers `w`, the call is `INVOKESTATIC` at `w`'s descriptor (`NamingCzar.jvmSignatureFor(w, api)`) and its result is cast to the call's range where the two return descriptors differ, as `forwardToPrincipal` casts. The checker's choice and the call's type stay `d`'s. The arms of a caller's overload method name through the same helper: `OverloadSet.CallTargets` (`OverloadSet.java:2800`), set on the caller's `AmongApis` by `for_RewriteFnOverloadDecl` (`CodeGen.java:9021`) and shared by its subsets (`OverloadSet.java:2900`); `AmongApis.invokeParticularMethod` (`:2820-2860`) calls `w`'s method at `w`'s descriptor and casts back to the arm's return type (`NamingCzar.jvmBoxedTypeName`). No forwarder method is built. Not reached (`plainForCover`, `CodeGen.java:1938`): a functional method, a generic decl
~~~~

## [S29] explorations/compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md, "The fixes"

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

## [S30] explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md, "3. C151, the generic cover: R-1332 and R-1333"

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

## [S31] explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md, "3. C4's step in this route"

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

## [S32] explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md, "2. The mechanism, in small programs"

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

## [S33] explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md, "Programs run old against new"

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

## [S34] explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md:27-39, 6902 bytes, cut at 2500.

~~~~
## What changed and why

**R-1171, the read at the pair's elements.** The read `m[i,j]` names `_{_}(FZZ32, FZZ32)` on the receiver's class, the compiled convention for a parameter of a declared tuple type (F-378). `Array2` fixes `ReadableArray`'s index at `(ZZ32,ZZ32)` by its `extends` clause, so `ReadableArray`'s `opr[i:I]` is the boxed `_{_}(Tuple⟦FZZ32,FZZ32⟧)` there, and the class loader writes the method at the elements only in a class that it instantiates at a tuple, never in an interface (`Instantiater.visitMethod`, `runtimeSystem/Instantiater.java:119-165`). The base's interface `Array2⟦T,b0,s0,b1,s1⟧` holds no `_{_}(FZZ32, FZZ32)` (javap of the base's `fortress.FortressLibrary.jar`), and its dispatch method `_{_}(Any)` calls one in its pair arm. `tupleElementsMethods` (`CodeGen.java:1421`) gives, for each dotted method without static parameters of its own, of one parameter whose declared type is no tuple type and whose instance in the trait or object is a tuple, where no declaration of the name that the type has takes the tuple's elements (so `Array2`'s own `offset(t1:(ZZ32,ZZ32))` keeps its own method), a method at the elements that makes the tuple (`makeTupleOfSpecifiedType`) and calls the boxed method on `self`: abstract in the trait's interface (`forTraitDecl`, `:6644`), with a body in each class that does not reach the declaration through its first supertrait (`dumpMethodChaining`, `:1130`), so `Matrix`'s class, which extends `AnyMatrix`'s, writes it, and `__DefaultMatrix` and a program's `PView` inherit it. Every method is a bridge of `CodeGenClassWriter` (a class's own method of the name and descriptor wins).

**R-1363, the plain narrowing bridge.** `ReadableArray1` extends `{ Indexed1, Rank1, ReadableArray }`, so `Array1`'s class extends `Indexed1`'s and reaches neither `ReadableArray`'s class, which holds `Indexed _{_}(TrivialOpenRange)`, nor `Array`'s, which holds `ReadableArray _{_}(TrivialOpenRange)`; `Array`'s `opr[r:Range[\I\]]:=` reads `a[#]` through `Indexed` (`Library/FortressLibrary.fss:2466-2470`). `laterSupertraitBridges` (`CodeGen.java:1335`) now writes a third kind beside the generic narrowing finder and the tuple-joining bridge: where the lowest declaration below `d` at `d`'s parameter types is not reached through the first supertrait and narrows `d`'s return type, a trait type of another name strictly below `d`'s (`narrowsReturnType`, `:1394`), the forwarder from `d`'s descriptor to it. With it, the test's run passe
~~~~

## [S35] explorations/compile-ladder/rung-compiled-generic-functional/REPORT.md, "1. What changed and why"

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

## [S36] explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md, "2. R-1172: `File` against `FileSupport`"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md#2. R-1172: `File` against `FileSupport`'`

explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md:24-51, 2259 bytes.

~~~~
## 2. R-1172: `File` against `FileSupport`

The patch applied to this base with `git apply --check` (`explorations/compile-ladder/plan-40/probes/loaders/loaders.patch`, five files). The test is probe B's, `one_library_tests/OneLibraryFileRead` (link, run, `run_out_contains=PASS`), applied first alone.

The failing run, on the base's library, before the library part was applied:

    echo "Expected failure: the link of OneLibraryFileRead reports R-1172's static error, ..."
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh y1172base ProjectFortress/one_library_tests OneLibraryFileRead.test

    the return type of FileReadStream->Generator[\Char\] @ Library/File.fsi:84:5-90:8 should be a subtype of the
        return type of FileSupport.ReadStream->Generator[\String\] @ Library/FileSupport.fsi:100:5-106:8
    File OneLibraryFileRead.fss has 1 error.
    Tests run: 2,  Failures: 2,  Errors: 0

The passing run, the same command after the patch's library part (label `y1172fix`):

    . link ProjectFortress/one_library_tests/OneLibraryFileRead  OK (time = 15245ms)
    . run ProjectFortress/one_library_tests/OneLibraryFileRead (1433ms) PASS
    OK (2 tests)

The link builds `File` and `FileSupport` through every stage of the checker, so both read no error (F-290's counts, 1 and 24, go to 0). The eleven walk tests that import `File` or `FileSupport` pass on the patch, as probe B reported: `explorations/compile-ladder/rung-inference-walk/harness-one.sh` on `CovCollTest`, `FileConversion`, `FileReadWrite`, `FileWriteStreamParallelWalk`, `LongStringTests`, `NativeHelperReaderWalk`, `NativeHelperWriterWalk`, `WordCountSmall`, `WriterCharSupplementaryWalk`, `XXXReaderCharSupplementaryWalk`, `XXXnonBooleanCond`: 'OK (11 tests)', the two `XXX` tests 'OK Saw expected exception'.

The parallel file generator, once, compiled under the one library (`tmp/` program: write 25 lines, then `n = SUM[\ZZ32\][l <- FileReadStream(p).lines()] 1`), at one thread and at four:

    FORTRESS_LIBRARY=one bin/fortress compile FileLinesSum.fss ; FORTRESS_LIBRARY=one bin/fortress run FileLinesSum
    parallel lines counted: 25
    PASS
    run-rc=0   (and run4-rc=0 with FORTRESS_THREADS=4, the same two lines)
~~~~

## [S37] explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md, "3. R-1352: the comprehension's singletons"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md#3. R-1352: the comprehension's singletons'`

explorations/compile-ladder/rung-library-loaders-comprehension/REPORT.md:53-89, 4411 bytes, cut at 2500.

~~~~
## 3. R-1352: the comprehension's singletons

The test: `one_library_tests/XXXOneLibraryListComprehension` promoted to `OneLibraryListComprehension` (`git mv` of the `.fss` and the `.test`; the `component` line and `OneLibraryListComprehensionLink.test`'s `tests=` renamed; the `REACHED` line removed; the run test now `link`, `run`, `run_out_contains=PASS`, as `compiler_tests/NatRtTask` was promoted).

The failing run, with `Library/CovariantCollection.fss`, `List.fss` and `FortressLibrary.fss` the base's:

    echo "Expected failure: the link case passes; the run case of OneLibraryListComprehension is red: the run dies with CastError at upward's cast ..."
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh y1352base ProjectFortress/one_library_tests OneLibraryListComprehensionLink.test OneLibraryListComprehension.test

    FortressException: class fortress.FortressLibrary$CastError with string Cast error
    Failed to satisfy run_out_contains; expected
    Tests run: 3,  Failures: 1,  Errors: 0

The passing run, after the edit, with `OneLibraryComponents.test` first (label `y1352fix`):

    . run ProjectFortress/one_library_tests/OneLibraryListComprehension (2409ms) PASS
    OK (17 tests)

`tests/simpleBig.fss`, compiled once under the one library: it compiles (rc 0) and runs, printing its three lists, `<|2, 3, 4, 4, 5, 6, ...|>`, and `45`, `45`, `100`, `45`, `0`, `145.0`, `605`, `605`, rc 0; no line holds "fail".

Walk makes the same singletons at the comprehension's `T`. Of the 48 walk tests that write a list or set comprehension, with `CovCollTest`, 49 in one `harness-one.sh` call, one changed its verdict: `tests/OpenParameterListComprehensionWalk.fss`, 'FAIL: ... a list comprehension written at the open type parameter ends in CastError'. Its case is R-825's (CONTESTED): `copyOf(xs)` for a list whose element type nothing fixed, and `xs[0:2:2]`, now answer their elements, 3 and 2, where they raised `CastError`: the singletons are `Singleton[\OPEN\]`, so `upward` meets its `Singleton` and `Append` arms and casts nothing to a collection at the open type. A probe of R-96's case found it cleared too: a list and a map comprehension of matrices of two sizes, which raised 'Singleton[\__DefaultMatrix[\RR64,2,3\]\] APPCOV Singleton[\__DefaultMatrix[\RR64,4,3\]\] have no common supertype!' on the old code (`old-fortress.sh`, walk), hold two each on the new. So the two tests change: `OpenParameterListComprehensionWalk`
~~~~

## [S38] explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md, "The declarations at unsized types, and those not made"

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

## [S39] Specification/advanced/overloading.tex, "Meet Rule"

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

## [S40] explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"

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

## [S41] Specification/advanced/overloading.tex, "Declarations with Static Parameters"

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
