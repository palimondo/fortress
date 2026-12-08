<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that bec5d583c..269de2a65 added, changed or removed (the batch 38c, landed at 7a2a4bde8, and the landing's own steps to 269de2a65), written by evidence.py. -->

# The entries that the range changed

- The batch, bec5d583c..7a2a4bde8: 30 entries: F-53, F-235, F-240, F-253, F-255, F-265, F-268, F-363, F-369, F-381, F-390, F-408, F-433, F-443, F-444, F-445, F-446, F-447, P-48, P-57, P-71, P-84, P-91, P-98, P-157, P-160, P-162, P-166, P-173, P-180
- After the landing, 7a2a4bde8..269de2a65: 1 entries: F-342
- Now over 600 characters: 30 of 31: F-53, F-235, F-240, F-253, F-255, F-265, F-268, F-342, F-363, F-369, F-381, F-390, F-408, F-433, F-443, F-444, F-445, F-446, F-447, P-48, P-57, P-71, P-84, P-91, P-157, P-160, P-162, P-166, P-173, P-180

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-53, changed

- Size: at the base 1906 characters; at the landing 1906 characters; now 1906 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 38b's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 38b's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

Now:

- F-53 **At the last landed gate, climb batch 38c's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 38c's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-08 09:30Z · rewritten · by climb batch 38c commit stage: climb batch 38c's gate: compile-ladder/climb-batch-38c/gate/distance.txt line 2 (#total 0), line 12 (#crash none) and line 1 (14 components); checker-count.txt line 16 (#total 0) and line 18 (#crash none); compile-ladder/gate/distance-sites.tsv holds its header alone

## F-235, changed

- Size: at the base 1157 characters; at the landing 1158 characters; now 1158 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-235 **The compiled checker reduces a formula once in each analyzer, answers an exclusion asked again with fresh inference variables from a memo, and finds a type by its name once per trait table.** Each memo's key holds every input its answer reads: the formula, on the analyzer (`TypeAnalyzer.scala:601-621`); the exclusion question with its inference variables renamed apart, from an empty cycle history, shared through the trait table where it read no context (`:412-443`, `:994-1024`; `TraitTable.scala:150-156`); the name (`TraitTable.scala:34-68`). An answer that read the context is marked, one that opened a size is not kept, and each memo has a switch, default on (`fortress.analyzer.reduce.cache`, `fortress.analyzer.exclusion.cache`, `fortress.analyzer.typecons.cache`). The count stage went from 437 s to 97 s in one session, its tables and whole outputs equal, and audits that computed every reused answer again found 0 differences. A new memo of the checker follows the same rule. Gated by `ReductionMemoJUTest`, `ExclusionMemoJUTest` and `TraitTableMemoJUTest`. Detail: `compile-ladder/rung-solver-speed/REPORT.md` sections 1, 4, 6 and 7.

Now:

- F-235 **The compiled checker reduces a formula once in each analyzer, answers an exclusion asked again with fresh inference variables from a memo, and finds a type by its name once per trait table.** Each memo's key holds every input its answer reads: the formula, on the analyzer (`TypeAnalyzer.scala:607-627`); the exclusion question with its inference variables renamed apart, from an empty cycle history, shared through the trait table where it read no context (`:412-443`, `:1000-1030`; `TraitTable.scala:150-156`); the name (`TraitTable.scala:34-68`). An answer that read the context is marked, one that opened a size is not kept, and each memo has a switch, default on (`fortress.analyzer.reduce.cache`, `fortress.analyzer.exclusion.cache`, `fortress.analyzer.typecons.cache`). The count stage went from 437 s to 97 s in one session, its tables and whole outputs equal, and audits that computed every reused answer again found 0 differences. A new memo of the checker follows the same rule. Gated by `ReductionMemoJUTest`, `ExclusionMemoJUTest` and `TraitTableMemoJUTest`. Detail: `compile-ladder/rung-solver-speed/REPORT.md` sections 1, 4, 6 and 7.

History blocks of the range:

- Written by the gather: 2026-12-08 08:26Z · rewritten · by climb batch 38c gather: lines re-mapped after the batch's hunks of ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala read with git diff -U0 bec5d583c4 HEAD: @@ -526,0 +527,4 @@, @@ -528,2 +532,6 @@ and @@ -546,2 +553,0 @@ (rung C) move :601-621 to :607-627 and :994-1024 to :1000-1030; @@ -1023 +1029 @@ changes the signature of condition inside the second range, found again by its words; :412-443 is above every hunk

## F-240, changed

- Size: at the base 711 characters; at the landing 710 characters; now 710 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 75 s and its distance stage 190 s at the last landed gate, climb batch 38b's.** The count table records no seconds, so its time is read from the file times of the gate's log. The distance table's `#seconds` row gives 190 s, 123 s of them for `FortressLibrary`. The distance stage started at a load of 0.26, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load. Source: the file times of the gate's log, and `compile-ladder/climb-batch-38b/gate/distance.txt`. Detail: `reviews/batch-16-review.md`, section 2, for the load.

Now:

- F-240 **The checker's count stage takes about 70 s and its distance stage 122 s at the last landed gate, climb batch 38c's.** The count table records no seconds, so its time is read from the file times of the gate's log. The distance table's `#seconds` row gives 122 s, 78 s of them for `FortressLibrary`. The distance stage started at a load of 0.22, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load. Source: the file times of the gate's log, and `compile-ladder/climb-batch-38c/gate/distance.txt`. Detail: `reviews/batch-16-review.md`, section 2, for the load.

History blocks of the range:

- Written by the commit stage: 2026-12-08 09:30Z · rewritten · by climb batch 38c commit stage: climb batch 38c's gate: compile-ladder/climb-batch-38c/gate/distance.txt line 13 (#seconds 122 FortressLibrary 78) and line 14 (#machine, load at start 0.22); the count stage about 70 s from the file times of the gate's log (checker-count/javac.txt 09:24:06 to run.txt 09:25:14, 68 s), step 7's log written before the stage's start

## F-253, changed

- Size: at the base 1994 characters; at the landing 2016 characters; now 2016 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-253 **Under walk, a call of a generic method that writes no static argument infers the method's own static arguments from the arguments' run-time types.** This holds for a dotted call, as for a call of a generic function, whether the method is alone under its name or among its receiver's overloads; among them, walk chooses as F-26 gives. A generic method that a trait declares reads its bounds, and the types to which its arguments convert, in the trait's method environment, where its instances bind and evaluate their types, as a method that an object declares does. So it takes the instance that the same method declared in an object takes: a `ZZ32` and a `ZZ64` give `Box[\ZZ64\]` with the `ZZ32` converted, and a bounded type parameter that nothing fixes takes its bound. A generic functional method that an object inherits from a trait is chosen beside the object's plain one where only it applies. Where the inference with conversion finds no instance, as for an argument outside a bound, walk falls back to unification. For a trait's method, the unification still reads the trait's member environment, which has no parent, as the team's code did. So it does not read the bound, and the call fails with walk's type error, 'Cannot unify ZZ32 ... with Shape ... abm=K=(ZZ32,Any)'. The same method declared in an object stops with an internal error, '** bug! Meet(ZZ32, Shape) not a singleton: []', where a type error is due, observed in a probe (R-1247). This inference lets the team's generic `distribute` over `K` run nested reductions under walk (F-242). Gated by `tests/MethodStaticArgInference.fss`, `MethodStaticArgOverloadedReceiver.fss`, `MethodStaticArgDeclaredDomain.fss`, `NestedReductionFusion.fss`, `TraitGenericMethodInference.fss` and `InheritedGenericFunctionalMethodBesidePlain.fss`. Detail: `compile-ladder/rung-walk-method-sargs/REPORT.md` sections 1 and 2; `compile-ladder/rung-walk-trait-method-bounds/REPORT.md` sections 1 and 4, and its `SKEPTIC.md` section 3.

Now:

- F-253 **Under walk, a call of a generic method that writes no static argument infers the method's own static arguments from the arguments' run-time types.** This holds for a dotted call, as for a call of a generic function, whether the method is alone under its name or among its receiver's overloads; among them, walk chooses as F-26 gives. A generic method that a trait declares reads its bounds, and the types to which its arguments convert, in the trait's method environment, where its instances bind and evaluate their types, as a method that an object declares does. So it takes the instance that the same method declared in an object takes: a `ZZ32` and a `ZZ64` give `Box[\ZZ64\]` with the `ZZ32` converted, and a bounded type parameter that nothing fixes takes its bound. A generic functional method that an object inherits from a trait is chosen beside the object's plain one where only it applies. Where the inference with conversion finds no instance, as for an argument outside a bound, walk falls back to unification. For a trait's method, the unification still reads the trait's member environment, which has no parent, as the team's code did. So it does not read the bound, and the call fails with walk's type error, 'Cannot unify ZZ32 ... with Shape ... abm=K=(ZZ32,Any)'. The same method declared in an object fails with walk's type error too, 'Unification error: Cannot unify ZZ32 with Shape, the bound of T' (`tests/GenericMethodBoundObjectRefusedWalk.fss`; F-447). This inference lets the team's generic `distribute` over `K` run nested reductions under walk (F-242). Gated by `tests/MethodStaticArgInference.fss`, `MethodStaticArgOverloadedReceiver.fss`, `MethodStaticArgDeclaredDomain.fss`, `NestedReductionFusion.fss`, `TraitGenericMethodInference.fss` and `InheritedGenericFunctionalMethodBesidePlain.fss`. Detail: `compile-ladder/rung-walk-method-sargs/REPORT.md` sections 1 and 2; `compile-ladder/rung-walk-trait-method-bounds/REPORT.md` sections 1 and 4, and its `SKEPTIC.md` section 3.

History blocks of the range:

- Written by the gather: 2026-12-08 08:19Z · rewritten · from `explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md`, "11. Sentences of the specification and the record that the change makes false" · by climb batch 38c gather: rung E fixes R-1247 (cites [S1])

## F-255, changed

- Size: at the base 2761 characters; at the landing 3396 characters; now 3396 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-255 **The compiled checker reads conditional extension in its subtype relation.** A trait or object that extends a type under a `where` clause that binds no variable and holds trait constraints only is a subtype of that type exactly where the constraints hold. The `extends` entry itself, an object's value parameters and every member are checked with the constraints holding. The static parameters, the declaration's own `where` clause, its `excludes` and `comprises` clauses and its other `extends` entries are checked without them. The disambiguator drops every trait's and object's `throws` clause and contract, so these are not checked at all (R-781). A clause that binds a variable, or that holds a constraint that is not a trait constraint, is read as an unconditional parent, at every instance. `STypesUtil.providedAndOverridden`, which decides what an `override` overrides, reads the condition (F-88). Limits: a member checked under the condition stays callable where the condition fails (R-773), and walk and the compiled run time read the extension at every instance (R-774). Two other readers of the `extends` clause ignore the condition, though neither moved a result on the library: those that go through the type's parents, as `TypeAnalyzer.ancestors`, see a conditional parent at no instance (R-1240); those that read the clause itself, as the inherited `excludes` clauses (`TypeAnalyzer.excludesClause`), see it at every instance (R-1252). The overloading check of each provider reads an inherited declaration with only the bounds that the trait's static parameters declare, without the extension's `where` clause, so it refuses a method that a generic trait declares beside one that it inherits under a conditional extension whose bound makes the two exclude, which walk runs (R-1302). In the library, `List` extends `LexicographicOrder[\List[\E\],E\]` only where `E extends StandardTotalOrder[\E\]`; its `ZeroIndexed[\E\]` entry and its own element-wise `opr =` stand outside the condition, so every list keeps them (`Library/List.fss`, trait `List`). Tests: `compiler_tests/CondExtendChecker`, `XXXCondExtendRefuseChecker`, `XXXCondExtendUnconditionalEntryChecker`, `XXXCondExtendExcludesChecker`, `XXXCondExtendComprisesChecker`, `XXXCondExtendParamBoundChecker`, `XXXCondExtendExcludesWhereChecker`, `CondExtendInheritedMember` (a type that inherits through a conditional parent compiles: the code generator's analyzer reads the parent at every instance), `tests/XXXConditionalExtensionTypeTestWalk`. Detail: `compile-ladder/rung-checker-conditional-extension/REPORT.md`, sections 1, 6 and 10; for the override and the overloading check, `compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why", items 2 and 5.

Now:

- F-255 **The compiled checker reads conditional extension in its subtype relation.** A trait or object that extends a type under a `where` clause that binds no variable and holds trait constraints only is a subtype of that type exactly where the constraints hold. The `extends` entry itself, an object's value parameters and every member are checked with the constraints holding. The static parameters, the declaration's own `where` clause, its `excludes` and `comprises` clauses and its other `extends` entries are checked without them. The disambiguator drops every trait's and object's `throws` clause and contract, so these are not checked at all (R-781). A clause that binds a variable, or that holds a constraint that is not a trait constraint, is read as an unconditional parent, at every instance. `STypesUtil.providedAndOverridden`, which decides what an `override` overrides, reads the condition (F-88). Limits: a member checked under the condition stays callable where the condition fails (R-773), and walk and the compiled run time read the extension at every instance (R-774). The readers of a type's parents read a conditional parent where its constraints hold at the instance: `TypeAnalyzer.ancestors` adds it, so instantiation exclusion, the overloading checker's `above` and the solver see it there, and the inherited `excludes` clauses are read through those ancestors, a conditional parent's only where its constraints hold (`TypeAnalyzer.excludesClause` follows the unconditional parents alone, the exclusion test's `checkEC` adds the held ones). The acyclicity checks, the self-parameter check and the extender checks of a `comprises` clause read the entry as extended. The overloading check of each provider checks the declarations of a name in readings, one for each set of the conditional entries' constraints under which it reaches a declarer, closed under union, with those constraints holding; a reading is skipped only where a reading whose constraints it holds provides the same declarations (`OverloadingChecker.checkProvider`). In the library, `List` extends `LexicographicOrder[\List[\E\],E\]` only where `E extends StandardTotalOrder[\E\]`; its `ZeroIndexed[\E\]` entry and its own element-wise `opr =` stand outside the condition, so every list keeps them (`Library/List.fss`, trait `List`). Tests: `compiler_tests/CondExtendChecker`, `XXXCondExtendRefuseChecker`, `XXXCondExtendUnconditionalEntryChecker`, `XXXCondExtendExcludesChecker`, `XXXCondExtendComprisesChecker`, `XXXCondExtendParamBoundChecker`, `XXXCondExtendExcludesWhereChecker`, `CondExtendInheritedMember` (a type that inherits through a conditional parent compiles: the code generator's analyzer reads the parent at every instance), `ConditionalParentExclusionChecker`, `ConditionalParentExcludesChecker`, `OverloadConditionalExtensionChecker`, `XXXOverloadConditionalExtensionTwoPathsRefused`, `tests/XXXConditionalExtensionTypeTestWalk`. Detail: `compile-ladder/rung-checker-conditional-extension/REPORT.md`, sections 1, 6 and 10; for the override and the overloading check, `compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why", items 2 and 5; for the ancestors, the inherited `excludes` clauses and a provider's readings, `compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why", and the readings as landed, its `SKEPTIC.md`, "The fix".

History blocks of the range:

- Written by the gather: 2026-12-08 08:16Z · rewritten · from `explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md`, "Sentences of the specification made false" · by climb batch 38c gather: rung C fixes R-1240, R-1252 and R-1302, the readings as its skeptic repaired them (7530a7e963 on its branch) (cites [S2])

Report sections that the entry cites: [S3] `compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why"; [S4] `compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why"; [S5] `SKEPTIC.md`, "The fix".

## F-265, changed

- Size: at the base 907 characters; at the landing 938 characters; now 938 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-265 **No static parameter of the interpreter's library is bounded by `Object`.** So no library declaration meets walk's internal error at an argument outside such a bound, a tuple, `()` or an arrow (R-471). The library's result-only parameters are unbounded, as P-48 decides (F-84). Six functions of `FortressLibrary` write the bound `extends Any`, which admits tuples, `()` and arrows: `cast`, `instanceOf`, `identity`, `shared`, `localize` and `copy` (`Library/FortressLibrary.fss`; its api declares the first five so, and holds `copy` in a comment). The specification's examples and the compiler tests write `extends Object` (`SpecData/examples/basic/Fun.Decl.fss`, `ProjectFortress/other_compiler_tests/Go1a.fss`). Read in the tree: `git grep -nE '\[\\[^\\]*extends +Object' -- Library ProjectFortress/LibraryBuiltin` prints nothing. Detail: `compile-ladder/rung-result-bounds/REPORT.md` section 10.

Now:

- F-265 **No static parameter of the interpreter's library is bounded by `Object`.** Walk refuses an argument outside such a bound, a tuple, `()` or an arrow, with a type error, 'Cannot unify (ZZ32,ZZ32) with Object, the bound of T' (F-447). The library's result-only parameters are unbounded, as P-48 decides (F-84). Six functions of `FortressLibrary` write the bound `extends Any`, which admits tuples, `()` and arrows: `cast`, `instanceOf`, `identity`, `shared`, `localize` and `copy` (`Library/FortressLibrary.fss`; its api declares the first five so, and holds `copy` in a comment). The specification's examples and the compiler tests write `extends Object` (`SpecData/examples/basic/Fun.Decl.fss`, `ProjectFortress/other_compiler_tests/Go1a.fss`). Read in the tree: `git grep -nE '\[\\[^\\]*extends +Object' -- Library ProjectFortress/LibraryBuiltin` prints nothing. Detail: `compile-ladder/rung-result-bounds/REPORT.md` section 10.

History blocks of the range:

- Written by the gather: 2026-12-08 08:19Z · rewritten · from `explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md`, "11. Sentences of the specification and the record that the change makes false" · by climb batch 38c gather: rung E's change of R-1247 answers R-471's cases (cites [S1])

## F-268, changed

- Size: at the base 2031 characters; at the landing 2389 characters; now 2389 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-268 **The code generator emits an `extends` clause's static argument that is `Any`, a tuple type or an arrow type, also where such types nest in each other.** It emits `Any` as a `GETSTATIC` of the `ONLY` field of `Any`'s RTTI class (`CodeGen.generateAnyTypeReference`, read in the code). A tuple or arrow element that is itself a tuple or an arrow is built as the top-level one is, so an object that extends `Holder[\((String, ZZ32), ZZ32)\]` has that instance's type. `Holder[\(Any, ZZ32)\]` and `Holder[\Any -> ZZ32\]` compile and run. A method call and a `typecase` at the instance run, since they read the class's interfaces (`runtimeSystem/InstantiatingClassloader.java`, read in the code). A generic dispatch that reads the instance's RTTI at a tuple or arrow static argument dies, as a call of `probe[\T\](h: Holder[\T\], x: T)` beside `probe(h: Any, x: Any)` (R-1300). Limits: `Bottom`, `Self`, or a type with a dimension or a unit, as such a static argument is refused, read in `CodeGen.generateTypeReference` and not run. The specification lets no program write `Bottom` and has no `Self` type, and dimensions and units are not built (R-26). An array type written as its trait there, as `Array1[\RR64,0,3\]` or `Vector[\RR64,3\]`, compiles and runs with `FORTRESS_LIBRARY=one`; written abbreviated, as `RR64[3]`, the checker refuses the declaration against either library (R-1260). The array types were observed in runs of an object that extends such a trait; no trait that extends one was run. Tests: `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `ExtendsGenericAtTupleOfAny.test` (a tuple and an arrow), `ExtendsGenericAtNestedTuple.test`; the dispatch, `XXXTupleStaticArgDispatchCompiled`. Detail: `compile-ladder/rung-codegen-walls/REPORT.md`, "1. What changed, and why"; `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why"; `compile-ladder/rung-codegen-fields-verification/REPORT.md`, "What changed and why", and its `SKEPTIC.md`, "The first launch", for the dispatch.

Now:

- F-268 **The code generator emits an `extends` clause's static argument that is `Any`, a tuple type or an arrow type, also where such types nest in each other.** It emits `Any` as a `GETSTATIC` of the `ONLY` field of `Any`'s RTTI class (`CodeGen.generateAnyTypeReference`, read in the code). A tuple or arrow element that is itself a tuple or an arrow is built as the top-level one is, so an object that extends `Holder[\((String, ZZ32), ZZ32)\]` has that instance's type. `Holder[\(Any, ZZ32)\]` and `Holder[\Any -> ZZ32\]` compile and run. A method call and a `typecase` at the instance run, since they read the class's interfaces (`runtimeSystem/InstantiatingClassloader.java`, read in the code). A generic dispatch that reads the instance's RTTI at a tuple or arrow static argument dies, as a call of `probe[\T\](h: Holder[\T\], x: T)` beside `probe(h: Any, x: Any)` (R-1300). Limits: `Bottom`, `Self`, or a type with a dimension or a unit, as such a static argument is refused, read in `CodeGen.generateTypeReference` and not run. The specification lets no program write `Bottom` and has no `Self` type, and dimensions and units are not built (R-26). An array type written as its trait there, as `Array1[\RR64,0,3\]` or `Vector[\RR64,3\]`, compiles and runs with `FORTRESS_LIBRARY=one`; written abbreviated, as `RR64[3]`, it compiles and runs with `FORTRESS_LIBRARY=one` too, the check of the entry reading it as the trait it stands for (`one_library_tests/AbbreviatedArrayExtendsOneLibrary`); against the compiler's prelude, which declares no array type, the checker crashes on it, 'Not in the trait table: CompilerLibrary.Array1' (R-1087). The array types were observed in runs of an object that extends such a trait; no trait that extends one was run. Tests: `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `ExtendsGenericAtTupleOfAny.test` (a tuple and an arrow), `ExtendsGenericAtNestedTuple.test`; the dispatch, `XXXTupleStaticArgDispatchCompiled`. Detail: `compile-ladder/rung-codegen-walls/REPORT.md`, "1. What changed, and why"; `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why"; `compile-ladder/rung-codegen-fields-verification/REPORT.md`, "What changed and why", and its `SKEPTIC.md`, "The first launch", for the dispatch; the abbreviated type, `compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-08 08:16Z · rewritten · from `explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why" · by climb batch 38c gather: rung C fixes R-1260; R-1087 holds the prelude's crash (cites [S4])

Report sections that the entry cites: [S6] `compile-ladder/rung-codegen-walls/REPORT.md`, "1. What changed, and why"; [S7] `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why"; [S8] `compile-ladder/rung-codegen-fields-verification/REPORT.md`, "What changed and why"; [S9] `SKEPTIC.md`, "The first launch"; [S4] `compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why".

## F-342, changed

- Size: at the base 3734 characters; at the landing 3734 characters; now 3967 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-342 **The compiled checker converts a numeral where nothing fixes a type into its default.** It types a numeral by its own numeral type: `Types.INT_LITERAL` and `FLOAT_LITERAL` name `NaturalNumeral` and `RadixPointNumeral` under both libraries, the compiler's prelude declaring them too (F-79). At a place that fixes no type (an untyped binding, `Any`, `Object`, `Number`, an unbounded type parameter, a receiver, a result with no declared return type), a numeral becomes a `ZZ32`, or a `ZZ64` or `ZZ` by its value, or an `RR64` with a radix point. So a getter on a numeral or on a folded quotient of numerals is its default type's getter: `(2.5).asRR64` is `RR64`'s, and `(1/256).asRR64` is `QQ`'s, since a folded quotient of integer numerals is a `QQ` (F-339; `tests/expTest.fss`, a team test that passes compiled against the one library). A type parameter that numerals alone fix takes the narrowest default holding them all, and so do the branches of an `if` or a `try` that end in numerals alone (`LiteralDefaultResultCompiled`, `either(true)` a `ZZ64`), where walk binds the taken numeral at its own default; which path is right is the curator's to decide (R-1296); the conversion into the default ranks as no coercion. Against the one library, the checker types a numerals' array literal at its numerals' narrowest default, only where every element is a numeral and no static argument is written; a literal with a typed value or a negated numeral among its elements is refused where it is bound at a declared `ZZ32` array type, as `[k 2 3]` or `[-1 2 3]`, which walk binds (R-1295). A declared element type that is not the numerals' default, as `g: RR64[3] = [0 1 3]` or `q: QQ[2] = [0.5 1.5]`, is refused, which walk binds; which path is right is the curator's to decide (R-1151). These literals are typechecked only, since the code generator has no case for an array literal (R-1245). A tie among declarations at a numeral is F-366's. A numeral at a place that fixes a bounded number type, outside that type's range or rounding to an infinity there, is a static error, also as a tuple's element at a tuple type and in a result position of an `if`, a `case`, a `do` block or a `try`. Where nothing fixes a type, a radix-point numeral that rounds to an infinity at `RR64` is that infinity, with no error, the curator's to decide (R-980). A program's type with no coercion from the numeral's type refuses a numeral. `NaturalNumeral` and `RadixPointNumeral` are written in a program only as a parameter's type, never as a type that an object or a trait extends. Each of a numeral coercion's four numbers is a `ZZ` where nothing fixes a type and converts where a place fixes a bounded number type (F-407). Source: `scala_src/typechecker/staticenv/KindEnv.scala`, `getType`; `CoercionOracle.buildCoercion`; for the array literal, `impls/Misc.scala`, `numeralsAtDefault`. It builds P-173's checker, P-174's rule that the numeral types are written only as parameter types, and P-174's four numbers except at a call and across components (F-407). A `typecase`'s selector keeps its own numeral type (R-963). Tests: `compiler_tests/LiteralDefaultCompiled`, `LiteralDefaultResultCompiled`, `XXXLiteralTypeUnwritable.test`, `XXXNumeralBeyondZZ32Range.test`, `XXXNumeralBeyondRangeInTuple.test`, `XXXNumeralJoinBeyondRange.test`, `XXXNumeralTypeExtendedRefused.test`, `NumeralStaticDesignCompiled` (a `v` beyond `ZZ64`); `one_library_tests/OneLibraryNumeralArrayLiteral`, `XXXNumeralArrayLiteralWiderElement`, `XXXNumeralArrayLiteralMixedElement`. Detail: `compile-ladder/rung-numeral-checker/REPORT.md`, "1. What changed and why"; the array literal, `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why", item 2.

Now:

- F-342 **The compiled checker converts a numeral where nothing fixes a type into its default.** It types a numeral by its own numeral type: `Types.INT_LITERAL` and `FLOAT_LITERAL` name `NaturalNumeral` and `RadixPointNumeral` under both libraries, the compiler's prelude declaring them too (F-79). At a place that fixes no type (an untyped binding, `Any`, `Object`, `Number`, an unbounded type parameter, a receiver, a result with no declared return type), a numeral becomes a `ZZ32`, or a `ZZ64` or `ZZ` by its value, or an `RR64` with a radix point. So a getter on a numeral or on a folded quotient of numerals is its default type's getter: `(2.5).asRR64` is `RR64`'s, and `(1/256).asRR64` is `QQ`'s, since a folded quotient of integer numerals is a `QQ` (F-339; `tests/expTest.fss`, a team test that passes compiled against the one library). A type parameter that numerals alone fix takes the narrowest default holding them all, and so do the branches of an `if` or a `try` that end in numerals alone (`LiteralDefaultResultCompiled`, `either(true)` a `ZZ64`), where walk binds the taken numeral at its own default; which path is right is the curator's to decide (R-1296); the conversion into the default ranks as no coercion. Against the one library, the checker types a numerals' array literal at its numerals' narrowest default, only where every element is a numeral and no static argument is written; a literal with a typed value among its elements is refused where it is bound at a declared `ZZ32` array type, as `[k 2 3]`, which walk binds (R-1295); one with a negated numeral, as `[-1 2 3]`, compiles, since the fold makes `-1` one numeral, and is refused only by `fortress typecheck`, which skips the fold (R-1330), as the numerals audit observed (`reviews/numeral-places-audit-2026-12-08.md`, "Departures by row"). A declared element type that is not the numerals' default, as `g: RR64[3] = [0 1 3]` or `q: QQ[2] = [0.5 1.5]`, is refused, which walk binds; which path is right is the curator's to decide (R-1151). These literals are typechecked only, since the code generator has no case for an array literal (R-1245). A tie among declarations at a numeral is F-366's. A numeral at a place that fixes a bounded number type, outside that type's range or rounding to an infinity there, is a static error, also as a tuple's element at a tuple type and in a result position of an `if`, a `case`, a `do` block or a `try`. Where nothing fixes a type, a radix-point numeral that rounds to an infinity at `RR64` is that infinity, with no error, the curator's to decide (R-980). A program's type with no coercion from the numeral's type refuses a numeral. `NaturalNumeral` and `RadixPointNumeral` are written in a program only as a parameter's type, never as a type that an object or a trait extends. Each of a numeral coercion's four numbers is a `ZZ` where nothing fixes a type and converts where a place fixes a bounded number type (F-407). Source: `scala_src/typechecker/staticenv/KindEnv.scala`, `getType`; `CoercionOracle.buildCoercion`; for the array literal, `impls/Misc.scala`, `numeralsAtDefault`. It builds P-173's checker, P-174's rule that the numeral types are written only as parameter types, and P-174's four numbers except at a call and across components (F-407). A `typecase`'s selector keeps its own numeral type (R-963). Tests: `compiler_tests/LiteralDefaultCompiled`, `LiteralDefaultResultCompiled`, `XXXLiteralTypeUnwritable.test`, `XXXNumeralBeyondZZ32Range.test`, `XXXNumeralBeyondRangeInTuple.test`, `XXXNumeralJoinBeyondRange.test`, `XXXNumeralTypeExtendedRefused.test`, `NumeralStaticDesignCompiled` (a `v` beyond `ZZ64`); `one_library_tests/OneLibraryNumeralArrayLiteral`, `XXXNumeralArrayLiteralWiderElement`, `XXXNumeralArrayLiteralMixedElement`. Detail: `compile-ladder/rung-numeral-checker/REPORT.md`, "1. What changed and why"; the array literal, `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why", item 2.

History blocks of the range:

- Written by worker for the coordinator (after the landing): 2026-12-08 09:47Z · rewritten · from `explorations/reviews/numeral-places-audit-2026-12-08.md`, "Departures by row" · by worker for the coordinator: R-1295 corrected: the negated-numeral half shows only under fortress typecheck, which skips the numeral fold (compiler/phases/PhaseOrder.java:108-114, R-1330); compiled, [-1 2 3] at ZZ32[3] and [-1 2; 3 4] at ZZ32[2,2] are accepted (the numerals audit, "Departures by row", R-1295, cells neg.1 and mat.10). Only that claim changed. (cites [S10])

Report sections that the entry cites: [S10] `reviews/numeral-places-audit-2026-12-08.md`, "Departures by row"; [S11] `compile-ladder/rung-numeral-checker/REPORT.md`, "1. What changed and why"; [S12] `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why".

## F-363, changed

- Size: at the base 3089 characters; at the landing 3118 characters; now 3118 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-363 **On both paths, the math items that follow a primary apply in turn to the whole primary before them: a superscript after a dotted access or a call in parentheses, as `(f(x))`, and a superscript or subscript after a subscript.** `p.wq^T`, `B.n^2`, `B.f()^T` and `B.data[5]^2` parse as the operator applied to the whole dotted primary to its left; in `B.data[5]^2` the subscript is part of the dotted primary. `(f(x))^T`, `(f(x))!` and `(a^b)!` run under walk as they do compiled. A subscript that is a math item of its own applies with all its indices: `x[5]^2` is `(x[5])^2`, `m[3,7]^2` is `(m[3,7])^2`, `g[1][2]` is `(g[1])[2]`, and before a tightly juxtaposed item `x[5]k` is `(x[5]) k`; so `B.f()[5]^2` compiles and runs under walk. `f(x)^T` and `f(x)^2` stay a static error on both paths (walk: "the argument should not be immediately followed by a non-expression element"; the checker: "Item at this location must be an expression, not an operator."). A selector after a superscript, `B.data^T.v`, is a syntax error on both paths (R-1114). Without parentheses, a postfix operator after an exponentiation applies to the power on both paths, so `n^2!` runs (`tests/PostfixAfterExponentiation.fss`); after the exponentiation of a subscripted element, `a[1]^2!`, walk refuses it, though it compiles (R-1163). The parser reads a primary with a dot as the front of the math items that follow it (`parser/Expression.rats`), so a subscript, a parenthesised item or a tight identifier after a dotted method call parses too; of these, only a subscript is compiled by a test, `Maker.f()[5]^2`. For a single item the parser builds the node kind that the parenthesised spelling built. The checker checks the one application that the reassociation leaves, at the expected type, and writes each subscript as a call of the subscript operator's method, as the desugaring before it writes every other subscript (`scala_src/typechecker/impls/Operators.scala`). Under walk, `Evaluator`'s postfix branch evaluates an operand in parentheses as one expression, and `evalAndInvokeMethod`, the one helper of `mathItemApplication`, evaluates every index as `forSubscriptExpr` does (`interpreter/evaluator/Evaluator.java`). So a model line may write `p.wq^T x` and `(onehot(ks, 5))^T dx`, and a program for both paths may write a subscript and the math items after it without parentheses, as `x[5]^2`, `g[1][2]` and `x[5]k`. Tests: `tests/SuperscriptAfterDottedAccess.fss`, `tests/SuperscriptAfterParenthesisedCall.fss`, `tests/SuperscriptAfterCallRefused.fss` with its `.test`, `tests/SubscriptThenSuperscriptWalk.fss`, and `compiler_tests/SuperscriptAfterDottedAccessCompiled.test`, `SuperscriptAfterParenthesisedCallCompiled.test`, `XXXSuperscriptAfterCallRefusedCompiled.test`, `SubscriptThenSuperscriptCompiled.test`. Detail: `compile-ladder/rung-superscript-after/REPORT.md`, "Each form on the base and after" and "The trees"; `compile-ladder/rung-checker-small-gaps/REPORT.md`, "What changed and why", item 2; `compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md`, "What changed and why".

Now:

- F-363 **On both paths, the math items that follow a primary apply in turn to the whole primary before them: a superscript after a dotted access or a call in parentheses, as `(f(x))`, and a superscript or subscript after a subscript.** `p.wq^T`, `B.n^2`, `B.f()^T` and `B.data[5]^2` parse as the operator applied to the whole dotted primary to its left; in `B.data[5]^2` the subscript is part of the dotted primary. `(f(x))^T`, `(f(x))!` and `(a^b)!` run under walk as they do compiled. A subscript that is a math item of its own applies with all its indices: `x[5]^2` is `(x[5])^2`, `m[3,7]^2` is `(m[3,7])^2`, `g[1][2]` is `(g[1])[2]`, and before a tightly juxtaposed item `x[5]k` is `(x[5]) k`; so `B.f()[5]^2` compiles and runs under walk. `f(x)^T` and `f(x)^2` stay a static error on both paths (walk: "the argument should not be immediately followed by a non-expression element"; the checker: "Item at this location must be an expression, not an operator."). A selector after a superscript, `B.data^T.v`, is a syntax error on both paths (R-1114). Without parentheses, a postfix operator after an exponentiation applies to the power on both paths, so `n^2!` runs (`tests/PostfixAfterExponentiation.fss`), and after the exponentiation of a subscripted element `a[1]^2!` runs under walk as it compiles (`tests/PostfixAfterSubscriptPower.fss`). The parser reads a primary with a dot as the front of the math items that follow it (`parser/Expression.rats`), so a subscript, a parenthesised item or a tight identifier after a dotted method call parses too; of these, only a subscript is compiled by a test, `Maker.f()[5]^2`. For a single item the parser builds the node kind that the parenthesised spelling built. The checker checks the one application that the reassociation leaves, at the expected type, and writes each subscript as a call of the subscript operator's method, as the desugaring before it writes every other subscript (`scala_src/typechecker/impls/Operators.scala`). Under walk, `Evaluator`'s postfix branch evaluates an operand in parentheses as one expression, and `evalAndInvokeMethod`, the one helper of `mathItemApplication`, evaluates every index as `forSubscriptExpr` does (`interpreter/evaluator/Evaluator.java`). So a model line may write `p.wq^T x` and `(onehot(ks, 5))^T dx`, and a program for both paths may write a subscript and the math items after it without parentheses, as `x[5]^2`, `g[1][2]` and `x[5]k`. Tests: `tests/SuperscriptAfterDottedAccess.fss`, `tests/SuperscriptAfterParenthesisedCall.fss`, `tests/SuperscriptAfterCallRefused.fss` with its `.test`, `tests/SubscriptThenSuperscriptWalk.fss`, and `compiler_tests/SuperscriptAfterDottedAccessCompiled.test`, `SuperscriptAfterParenthesisedCallCompiled.test`, `XXXSuperscriptAfterCallRefusedCompiled.test`, `SubscriptThenSuperscriptCompiled.test`. Detail: `compile-ladder/rung-superscript-after/REPORT.md`, "Each form on the base and after" and "The trees"; `compile-ladder/rung-checker-small-gaps/REPORT.md`, "What changed and why", item 2; `compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-08 08:19Z · rewritten · from `explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md`, "11. Sentences of the specification and the record that the change makes false" · by climb batch 38c gather: rung E fixes R-1163 (cites [S1])

Report sections that the entry cites: [S13] `compile-ladder/rung-superscript-after/REPORT.md`, "Each form on the base and after"; [S14] `compile-ladder/rung-checker-small-gaps/REPORT.md`, "What changed and why"; [S15] `compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md`, "What changed and why".

## F-369, changed

- Size: at the base 2976 characters; at the landing 3017 characters; now 3017 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-369 **A top-level tuple binding runs its right side once on both paths, and each name is a variable of its element's type.** Compiled, the right side runs at the first read of any name, since every compiled top-level variable is initialized at its first read, not at load as under walk (its open defect: R-1011). The checker gives the tuple that it rebuilds from the checked elements the tuple type of those elements, from which each name's thunk reads its own; where only some names declare a type and the right side is no tuple expression of as many elements, it checks the right side again against the tuple of the names' types, each name's declared type or else its element's (`scala_src/typechecker/impls/Decls.scala`). It checks a local tuple binding's declared names beside untyped names in the same way. The code generator keeps the right side's value in a hidden class `<Component>$tuple$<first name>` and gives each name its own class, whose initializer takes its element out by the tuple's typed getter (`CodeGen.forTupleVarDeclPrePass`). A wildcard binds nothing, and a binding of wildcards alone emits nothing, so its right side never runs, a worker's choice (`compile-ladder/rung-tuple-binding/REPORT.md`, "Decisions" 3). A typed tuple binding over an `if` with tuple branches compiles. Under walk, a tuple binding at the top level or as a field of an object or object expression runs its right side once: a tuple expression of as many elements as names binds each name to its own element, and any other right side binds a temporary declared at the names' types, which each name reads through the desugarer's own `Local` or `Member` reference (`interpreter/rewrite/DesugarerVisitor.java`, `forVarDecl`). A numeral converts to its name's declared type, as at a single binding. Where such a right side does not convert to the names' types, walk's message names the temporary, not the name, as 'Type mismatch binding (5,6) ... to *tuple_<span> (type (NN32,String))', a worker's choice (`compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md`, "Decisions"). Under walk an array literal inside a right side that is not a tuple expression, bound at an array type, is not built (R-1105). So a model line of this form compiles as written, a name bound so is typed as a single binding's is, and a program for both paths binds a call's tuple to names directly. Tests: `compiler_tests/TopLevelTupleBindingCompiled.test`, `TopLevelTupleBindingImport.test`, `TopLevelTupleBindingMixedTypes.test`, `XXXTopLevelTupleBindingType.test`, `LocalTupleBindingMixedTypes`, `XXXLocalTupleBindingMixedRefused`, `TupleBindingIfBranchesCompiled.test`; `tests/TopLevelTupleBindingOnceWalk.fss`, `FieldTupleBindingOnceWalk.fss`, `TupleBindingNumeralTypesWalk.fss`. Detail: `compile-ladder/rung-tuple-binding/REPORT.md`, "What changed and why" and "The binding as compiled"; `compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md`, "What changed and why" and "Old against new".

Now:

- F-369 **A top-level tuple binding runs its right side once on both paths, and each name is a variable of its element's type.** Compiled, the right side runs at the first read of any name, since every compiled top-level variable is initialized at its first read, not at load as under walk (its open defect: R-1011). The checker gives the tuple that it rebuilds from the checked elements the tuple type of those elements, from which each name's thunk reads its own; where only some names declare a type and the right side is no tuple expression of as many elements, it checks the right side again against the tuple of the names' types, each name's declared type or else its element's (`scala_src/typechecker/impls/Decls.scala`). It checks a local tuple binding's declared names beside untyped names in the same way. The code generator keeps the right side's value in a hidden class `<Component>$tuple$<first name>` and gives each name its own class, whose initializer takes its element out by the tuple's typed getter (`CodeGen.forTupleVarDeclPrePass`). A wildcard binds nothing, and a binding of wildcards alone emits nothing, so its right side never runs, a worker's choice (`compile-ladder/rung-tuple-binding/REPORT.md`, "Decisions" 3). A typed tuple binding over an `if` with tuple branches compiles. Under walk, a tuple binding at the top level or as a field of an object or object expression runs its right side once: a tuple expression of as many elements as names binds each name to its own element, and any other right side binds a temporary declared at the names' types, which each name reads through the desugarer's own `Local` or `Member` reference (`interpreter/rewrite/DesugarerVisitor.java`, `forVarDecl`). A numeral converts to its name's declared type, as at a single binding. Where such a right side does not convert to the names' types, walk's message names the temporary, not the name, as 'Type mismatch binding (5,6) ... to *tuple_<span> (type (NN32,String))', a worker's choice (`compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md`, "Decisions"). Under walk an array literal inside a right side that is not a tuple expression, bound at an array type, is built at that type (`tests/TypedTupleArrayLiteralWalk.fss`). So a model line of this form compiles as written, a name bound so is typed as a single binding's is, and a program for both paths binds a call's tuple to names directly. Tests: `compiler_tests/TopLevelTupleBindingCompiled.test`, `TopLevelTupleBindingImport.test`, `TopLevelTupleBindingMixedTypes.test`, `XXXTopLevelTupleBindingType.test`, `LocalTupleBindingMixedTypes`, `XXXLocalTupleBindingMixedRefused`, `TupleBindingIfBranchesCompiled.test`; `tests/TopLevelTupleBindingOnceWalk.fss`, `FieldTupleBindingOnceWalk.fss`, `TupleBindingNumeralTypesWalk.fss`. Detail: `compile-ladder/rung-tuple-binding/REPORT.md`, "What changed and why" and "The binding as compiled"; `compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md`, "What changed and why" and "Old against new".

History blocks of the range:

- Written by the gather: 2026-12-08 08:19Z · rewritten · from `explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md`, "11. Sentences of the specification and the record that the change makes false" · by climb batch 38c gather: rung E fixes R-1105 (cites [S1])

Report sections that the entry cites: [S16] `compile-ladder/rung-tuple-binding/REPORT.md`, "Decisions"; [S17] `compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md`, "Decisions"; [S18] `compile-ladder/rung-tuple-binding/REPORT.md`, "What changed and why"; [S15] `compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md`, "What changed and why".

## F-381, changed

- Size: at the base 1264 characters; at the landing 1273 characters; now 1273 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-381 **The compile command reads the one library where `FORTRESS_LIBRARY=one`, or `-Dfortress.library=one`, selects it.** Unset, every command reads the compiler's prelude. The selection is read once per JVM (`ProjectProperties.compiledPathUsesOneLibrary`), so one JVM serves one library; `Shell.useCompilerLibraries()` follows it, and the two class path scripts follow the variable only. Under the selection the command keeps its caches in `default_repository/caches-one`. A program compiled under the selection can run, as one that prints a line of text does, against the one library's jars, which `testFast`'s onelibrary track compiles first (F-396). Tests: `ProjectFortress/one_library_tests/OneLibraryHalf.test`, `OneLibraryPrintBig.test`, `OneLibraryRunHello.test` and `XXXOneLibraryRunHalf.test`, run by `ant testOneLibrary` and by `ant testFast`'s onelibrary track. Detail: `compile-ladder/rung-library-selector/REPORT.md`, "What changed and why", "The tests: the failing run on the base, the passing run" and "Wrong pairings, and the run under the selection"; `compile-ladder/rung-first-run-one-library/REPORT.md`, "The tests: the failing runs on the base, the passing run"; `compile-ladder/plan-31/probes/probe-y.md`, "2. How the library is selected".

Now:

- F-381 **The compile command reads the one library where `FORTRESS_LIBRARY=one`, or `-Dfortress.library=one`, selects it.** Unset, every command reads the compiler's prelude. The selection is read once per JVM (`ProjectProperties.compiledPathUsesOneLibrary`), so one JVM serves one library; `Shell.useCompilerLibraries()` follows it, and the two class path scripts follow the variable only. Under the selection the command keeps its caches in `default_repository/caches-one`. A program compiled under the selection can run, as one that prints a line of text or a number does, against the one library's jars, which `testFast`'s onelibrary track compiles first (F-396). Tests: `ProjectFortress/one_library_tests/OneLibraryHalf.test`, `OneLibraryPrintBig.test`, `OneLibraryRunHello.test` and `OneLibraryRunHalf.test`, run by `ant testOneLibrary` and by `ant testFast`'s onelibrary track. Detail: `compile-ladder/rung-library-selector/REPORT.md`, "What changed and why", "The tests: the failing run on the base, the passing run" and "Wrong pairings, and the run under the selection"; `compile-ladder/rung-first-run-one-library/REPORT.md`, "The tests: the failing runs on the base, the passing run"; `compile-ladder/plan-31/probes/probe-y.md`, "2. How the library is selected".

History blocks of the range:

- Written by the gather: 2026-12-08 08:14Z · rewritten · from `explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "9. Sentences of the specification that the change makes false" · by climb batch 38c gather: rung D promotes XXXOneLibraryRunHalf.test to OneLibraryRunHalf.test (cites [S19])

Report sections that the entry cites: [S20] `compile-ladder/rung-library-selector/REPORT.md`, "What changed and why"; [S21] `compile-ladder/rung-first-run-one-library/REPORT.md`, "The tests: the failing runs on the base, the passing run"; [S22] `compile-ladder/plan-31/probes/probe-y.md`, "2. How the library is selected".

## F-390, changed

- Size: at the base 1958 characters; at the landing 1956 characters; now 1956 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-390 **The code generator passes a varargs parameter's arguments as one `ImmutableArray[\T, ZZ32\]` of the library in use.** Against the compiler's prelude, which declares no such type, it refuses the declaration, 'Can't compile VarArgs yet'. The varargs part of a domain is one JVM parameter after the plain ones (`NamingCzar.varargsParamType`). The array is made at the call, or in a dispatch method's branch where another declaration of the name takes as many arguments, and is filled in order with `init`, as walk makes it (`CodeGen.evalVarargsArgs`, `emitVarargsArray`); a single argument of tuple type passes its elements. A call reaches the declaration by the specification's expansion rule (`OverloadSet.VarargsExpansion`). Under the selection of the one library (F-381) the code generator still stops on a varargs method, or a varargs function with static parameters, beside another declaration of its name with as many parameters (R-1086, R-1228); a spread argument, `f(1, ys...)`, is dropped without a message on both paths (R-1085). So under the selection the library's varargs declarations that a program reaches, such as `println` and `assert`, compile. There the index of each element, made by `FZZ32.make`, agrees with the array's `init`, since the one library's `ZZ32` is `FZZ32` in every descriptor (F-388, F-396); with the JVM's verifier on, a program that calls a varargs declaration runs, each class holding a method once (F-409), except where it prints a number by `println` (R-1098, a gap of the compiled call). Tests: the six `one_library_tests/OneLibraryVarargs*.test` and `XXXOneLibraryRunVarargs.test`; the prelude's `compiler_tests/XXXVarargsCodeGeneration.test` and `XXXVarargsMethodCodeGeneration.test`. Detail: `compile-ladder/rung-varargs/REPORT.md`, "The convention as built"; `compile-ladder/rung-first-run-one-library/REPORT.md`, "The run tests (a point to report)"; `reviews/batch-33b-review.md`, section 2, G.worker.1.

Now:

- F-390 **The code generator passes a varargs parameter's arguments as one `ImmutableArray[\T, ZZ32\]` of the library in use.** Against the compiler's prelude, which declares no such type, it refuses the declaration, 'Can't compile VarArgs yet'. The varargs part of a domain is one JVM parameter after the plain ones (`NamingCzar.varargsParamType`). The array is made at the call, or in a dispatch method's branch where another declaration of the name takes as many arguments, and is filled in order with `init`, as walk makes it (`CodeGen.evalVarargsArgs`, `emitVarargsArray`); a single argument of tuple type passes its elements. A call reaches the declaration by the specification's expansion rule (`OverloadSet.VarargsExpansion`). Under the selection of the one library (F-381) the code generator still stops on a varargs method, or a varargs function with static parameters, beside another declaration of its name with as many parameters (R-1086, R-1228); a spread argument, `f(1, ys...)`, is dropped without a message on both paths (R-1085). So under the selection the library's varargs declarations that a program reaches, such as `println` and `assert`, compile. There the index of each element, made by `FZZ32.make`, agrees with the array's `init`, since the one library's `ZZ32` is `FZZ32` in every descriptor (F-388, F-396); with the JVM's verifier on, a program that calls a varargs declaration runs, each class holding a method once (F-409), and prints a number by `println` (`one_library_tests/OneLibraryRunVarargs`, F-444). Tests: the six `one_library_tests/OneLibraryVarargs*.test` and `OneLibraryRunVarargs.test`; the prelude's `compiler_tests/XXXVarargsCodeGeneration.test` and `XXXVarargsMethodCodeGeneration.test`. Detail: `compile-ladder/rung-varargs/REPORT.md`, "The convention as built"; `compile-ladder/rung-first-run-one-library/REPORT.md`, "The run tests (a point to report)"; `reviews/batch-33b-review.md`, section 2, G.worker.1.

History blocks of the range:

- Written by the gather: 2026-12-08 08:14Z · rewritten · from `explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "9. Sentences of the specification that the change makes false" · by climb batch 38c gather: rung D's strike and R-1098's repair make a compiled println of a number run (cites [S19])

Report sections that the entry cites: [S23] `compile-ladder/rung-varargs/REPORT.md`, "The convention as built"; [S24] `compile-ladder/rung-first-run-one-library/REPORT.md`, "The run tests (a point to report)".

## F-408, changed

- Size: at the base 4612 characters; at the landing 4876 characters; now 4876 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-408 **The compiled checker decides a call by the declared signatures of its declarations, coerced or not, and refuses a call that no rule decides, 'Ambiguous call', among a unit's own declarations as among imported ones.** Of a tie's candidates, a declaration met twice counts once. The order of decision: the candidate that the declared signatures put above every other on its declared arrow decides; else P-60's tie, several most specific declarations under a closed trait, with `self` in the signatures as F-225 gives, or a tie among duplicates, which the overloading check reports, or a tie among arrows without a declaration; each of these three keeps its first candidate by place, which the code generator calls; else a tie that an override decides, where the declaration that another of the tie overrides gives way (the modifier `override`, a declaring type below, `self` at one position); else 'Ambiguous call'. P-60's tie is typed by the intersection of its return types where the tied declarations, and every declaration more specific than one of them that the call may run, have no static parameters, and no two of the tied declarations' parameter types exclude each other; a tie at excluding parameter types is 'Ambiguous call'. The type that the checker judges against the call's context, where it tries the call with that context, is the decided declaration's. A tie among the unit's own declarations is 'Ambiguous call' where the overloading check refuses nothing; where the check refuses the set, its refusal is reported in place of the call's error, in either order of the declarations. A coerced declaration ranks below one that needs no coercion. A tie among coerced declarations at a call is refused, 'Ambiguous coercion', outside three narrow cases (`compile-ladder/rung-inference-checker/REPORT.md` section 3.2). Of a value's coercions into one type, the most specific is named, or the first by place of a tie that the type's other coercions cover, else 'Ambiguous coercion in coercion to K'. The code generator's call of the chosen declaration on `self` is F-377's (the casts of `self`). Limits: the override clause does not read `Specification/basic/traits.tex`'s condition, "Method Declarations", that the overridden parameter type be strictly narrower, though no accepted program differs; a numeral at a generic trait's `self` (R-579); beside another error of the type check, a tie among the unit's own declarations is reported as ambiguous, whatever the overloading check would say of its set, its repair the curator's to decide (R-1286); where P-60's clause types the tie of a set that the overloading check refuses by an intersection with no value, as `String & ZZ32`, a later call of a library declaration on it, as `println(f(B, 17))`, is 'Ambiguous call', and that error stops the checker before the overloading check reports the set, its repair the curator's to decide (R-1292, `compiler_tests/XXXOverrideReturnTypeTieNoValueCall`). How it works: the candidates are in the order of their declarations' places, file then line then column, so a tie kept by place, and a coercion chosen in a covered tie, are the same at every run and follow no identity hash of the JVM; `compiler/StaticChecker.java` holds a call's error among the unit's own declarations until the overloading check has run (F-42, the early returns). Where that order decides which body a compiled call runs across components, the tree departs from P-181 (R-1143). It builds P-45, the choice by declared parameter types, P-60's tie, and P-181, a static error where no rule decides a call. Tests: `compiler_tests/GenericTiesDeclaredCompiled`, `ComprisesSelfListedTypeCompiled`, `ComprisesFunctionalMethodNarrowedReturn`, `CoverageReturnGenericFamily`, `OverloadGenericObjectTwoParams`, `XXXGenericTieInUnitAmbiguous`, `XXXTieErrorOrderA`, `XXXTieErrorOrderB`, `XXXTieNoValueAmbiguous`, `XXXOverrideOverStaticParameterCompiled`, `XXXGenericMethodBoundsInheritedNoMeetCompiled`, `XXXGenericMethodBoundsInheritedNoMeetCompiledB`; the coercions, `XXXInferAmbiguousCoercion`, `XXXCoercionTieAmbiguous`, `CoercionTieCovered`. Detail: `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why"; `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why"; the tie at excluding types and the override clause, `compile-ladder/rung-checker-ties-imports/SKEPTIC.md`, "The fixes" and "What I checked"; the held error, `compile-ladder/climb-batch-38/REPAIR-review.md`, "What changed and why"; the refusal hidden by a tie with no value, `reviews/batch-38-review.md`, "Part 1. Conformance".

Now:

- F-408 **The compiled checker decides a call by the declared signatures of its declarations, coerced or not, and refuses a call that no rule decides, 'Ambiguous call', among a unit's own declarations as among imported ones.** Of a tie's candidates, a declaration met twice counts once. The order of decision: the candidate that the declared signatures put above every other on its declared arrow decides; else P-60's tie, several most specific declarations under a closed trait, with `self` in the signatures as F-225 gives, or a tie among duplicates, which the overloading check reports, or a tie among arrows without a declaration; each of these three keeps its first candidate by place as the call's head, which the code generator calls, or, where the visible declarations below it span components, dispatches over them (F-444); else a tie that an override decides, where the declaration that another of the tie overrides gives way (the modifier `override`, a declaring type below, `self` at one position); else 'Ambiguous call'. P-60's tie is typed by the intersection of its return types where the tied declarations, and every declaration more specific than one of them that the call may run, have no static parameters, and no two of the tied declarations' parameter types exclude each other; a tie at excluding parameter types is 'Ambiguous call'. The type that the checker judges against the call's context, where it tries the call with that context, is the decided declaration's. A tie among the unit's own declarations is 'Ambiguous call' where the overloading check refuses nothing; where the check refuses the set, its refusal is reported in place of the call's error, in either order of the declarations. A coerced declaration ranks below one that needs no coercion. A tie among coerced declarations at a call is refused, 'Ambiguous coercion', outside three narrow cases (`compile-ladder/rung-inference-checker/REPORT.md` section 3.2). Of a value's coercions into one type, the most specific is named, or the first by place of a tie that the type's other coercions cover, else 'Ambiguous coercion in coercion to K'. The code generator's call of the chosen declaration on `self` is F-377's (the casts of `self`). Limits: the override clause does not read `Specification/basic/traits.tex`'s condition, "Method Declarations", that the overridden parameter type be strictly narrower, though no accepted program differs; a numeral at a generic trait's `self` (R-579); beside another error of the type check, a tie among the unit's own declarations is reported as ambiguous, whatever the overloading check would say of its set, its repair the curator's to decide (R-1286); where P-60's clause types the tie of a set that the overloading check refuses by an intersection with no value, as `String & ZZ32`, a later call of a library declaration on it, as `println(f(B, 17))`, is 'Ambiguous call', and that error stops the checker before the overloading check reports the set, its repair the curator's to decide (R-1292, `compiler_tests/XXXOverrideReturnTypeTieNoValueCall`). How it works: the candidates are in the order of their declarations' places, file then line then column, so a tie kept by place, and a coercion chosen in a covered tie, are the same at every run and follow no identity hash of the JVM; `compiler/StaticChecker.java` holds a call's error among the unit's own declarations until the overloading check has run (F-42, the early returns). That order decides which body a compiled call runs across components only where the dispatch keeps the checker's set (F-444's limits): `compiler_tests/CrossComponentCoveredTie` and `CrossComponentCoveredTieSwapped` run one body in both orders of the apis' file names. It builds P-45, the choice by declared parameter types, P-60's tie, and P-181, a static error where no rule decides a call. Tests: `compiler_tests/GenericTiesDeclaredCompiled`, `ComprisesSelfListedTypeCompiled`, `ComprisesFunctionalMethodNarrowedReturn`, `CoverageReturnGenericFamily`, `OverloadGenericObjectTwoParams`, `XXXGenericTieInUnitAmbiguous`, `XXXTieErrorOrderA`, `XXXTieErrorOrderB`, `XXXTieNoValueAmbiguous`, `XXXOverrideOverStaticParameterCompiled`, `XXXGenericMethodBoundsInheritedNoMeetCompiled`, `XXXGenericMethodBoundsInheritedNoMeetCompiledB`; the coercions, `XXXInferAmbiguousCoercion`, `XXXCoercionTieAmbiguous`, `CoercionTieCovered`. Detail: `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why"; `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why"; the tie at excluding types and the override clause, `compile-ladder/rung-checker-ties-imports/SKEPTIC.md`, "The fixes" and "What I checked"; the held error, `compile-ladder/climb-batch-38/REPAIR-review.md`, "What changed and why"; the refusal hidden by a tie with no value, `reviews/batch-38-review.md`, "Part 1. Conformance".

History blocks of the range:

- Written by the gather: 2026-12-08 08:14Z · rewritten · from `explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "9. Sentences of the specification that the change makes false" · by climb batch 38c gather: rung D's dispatch across components: the order by place no longer decides the body run there, R-1143 (cites [S19])

Report sections that the entry cites: [S25] `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why"; [S26] `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why"; [S27] `compile-ladder/rung-checker-ties-imports/SKEPTIC.md`, "The fixes"; [S28] `compile-ladder/climb-batch-38/REPAIR-review.md`, "What changed and why"; [S29] `reviews/batch-38-review.md`, "Part 1. Conformance".

## F-433, changed

- Size: at the base 2029 characters; at the landing 2136 characters; now 2136 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-433 **A call that writes static arguments reaches only the declarations of its name whose static parameters take those arguments, in number and kinds.** So a plain declaration of the name is no candidate for it. The compiled checker types such a call so, of a function and of a dotted method (`scala_src/typechecker/impls/Functionals.scala`, its filter of the overloadings at written static arguments), and walk runs a top-level and a dotted call so (`interpreter/evaluator/values/OverloadedFunction.java`, its factory of instances; `DottedMethodApplication.genericOverloadsAt`; `tests/DottedStaticArgsPlainBesideGenericWalk.fss`): beside `f(x: ZZ32): String` and `f[\T\](x: T)`, `f[\ZZ32\](n)` is typed, and under walk run, at the generic instance. The overloading chapter is silent on a declaration that the written arguments do not instantiate (`Specification/basic/overloading.tex:149-151`). The rule is the one that the type group's checker states; its reading as the language's rule is the coordinator's choice, which the curator has not decided (`coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)"). Departures: the compiled run time runs the plain declaration, at a top-level and at a dotted call, where its checker typed the generic instance (R-1257); walk runs the plain functional method at a call of a functional method that writes static arguments (R-1290). Limits: run with one plain and one generic declaration at a type argument only; not with a `nat` argument, with generic declarations of several kinds beside a plain one, or under `FORTRESS_LIBRARY=one`. Evidence, observed in runs at `0920e46a3b`: compiled, `s: String = f[\ZZ32\](n)` beside `f[\T\](x: T): Any` is refused, 'Right-hand side has type Any', as is the same binding of `Ob.m[\ZZ32\](n)`; walk prints 'generic' at the top-level call; compiled, both forms print 'plain'. Detail: `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)" and "4. The programs and their output".

Now:

- F-433 **A call that writes static arguments reaches only the declarations of its name whose static parameters take those arguments, in number and kinds.** So a plain declaration of the name is no candidate for it. The compiled checker types such a call so, of a function and of a dotted method (`scala_src/typechecker/impls/Functionals.scala`, its filter of the overloadings at written static arguments), and walk runs a top-level and a dotted call so (`interpreter/evaluator/values/OverloadedFunction.java`, its factory of instances; `DottedMethodApplication.genericOverloadsAt`; `tests/DottedStaticArgsPlainBesideGenericWalk.fss`): beside `f(x: ZZ32): String` and `f[\T\](x: T)`, `f[\ZZ32\](n)` is typed, and under walk run, at the generic instance. The overloading chapter is silent on a declaration that the written arguments do not instantiate (`Specification/basic/overloading.tex:149-151`). The rule is the one that the type group's checker states; its reading as the language's rule is the coordinator's choice, which the curator has not decided (`coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)"). Departures: the compiled run time runs the plain declaration, at a top-level and at a dotted call, where its checker typed the generic instance (R-1257; `compiler_tests/XXXStaticArgsPlainBesideGenericCompiled`, `XXXDottedStaticArgsPlainBesideGenericCompiled`); walk runs the plain functional method at a call of a functional method that writes static arguments (R-1290). Limits: run with one plain and one generic declaration at a type argument only; not with a `nat` argument, with generic declarations of several kinds beside a plain one, or under `FORTRESS_LIBRARY=one`. Evidence, observed in runs at `0920e46a3b`: compiled, `s: String = f[\ZZ32\](n)` beside `f[\T\](x: T): Any` is refused, 'Right-hand side has type Any', as is the same binding of `Ob.m[\ZZ32\](n)`; walk prints 'generic' at the top-level call; compiled, both forms print 'plain'. Detail: `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)" and "4. The programs and their output".

History blocks of the range:

- Written by the gather: 2026-12-08 08:14Z · rewritten · from `explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "9. Sentences of the specification that the change makes false" · by climb batch 38c gather: rung D's expected-failure run pairs of R-1257 (cites [S19])

Report sections that the entry cites: [S30] `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)"; [S30] `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)".

## F-443, changed

- Size: at the base 2793 characters; at the landing 2694 characters; now 2694 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-443 **Against the one library, a program on the compiled path can die at run time, or be refused by the checker, where walk runs it.** A run dies at: `println` of a number or a boolean (R-1098, a gap of the compiled call, whose repair P-182 gives); a `Vector`'s `+` and `-`, which the skeptic filed at R-643 by the shape of its failure, the cause not traced; a failing `assert` with a message, 'AbstractMethodError', since its varargs array defines no `map` at `Generator`'s signature (R-1140); `CovariantCollection`'s `APPCOV`, a generic declaration that the compiled dispatch method calls, 'ClassCastException' (R-1278); `tests/StrictEquivalenceRuleWalk.fss`, 'ClassCastException', since a class made from a tuple's run-time type names the tuple `ConcreteTuple` (R-1279); and `every` of a rank-2 left range, as `((0,0)#).every(-1,-1)`, 'AbstractMethodError' at `BoundedRange`'s descriptor (R-1280). The checker refuses: a numerals' array literal bound at a declared array type whose element type is not its numerals' default, as `RR64[3] = [0 1 3]`, which walk binds; which reading is right is the curator's to decide (R-1151; F-342, a numeral's default); a `List`'s or a `PureList`'s open-range subscript `l[#]`, typed at `Indexed`'s (R-1273, R-1159), where a string's `s[2:]` runs, and a `List`'s range subscript `l[1#2]` (R-1283); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); and a numeral at a parameter whose trait type the numeral's default extends, as `AnyIntegral`, beside a declaration that a coercion reaches, 'Ambiguous coercion' (R-1277; F-366, a numeral at a call). A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time: its RTTI names the trait's interface and its descriptors name the carrying class, so a static argument inferred from a value's run-time type makes another instance; no program shows it yet (R-995). Before `main` had its `FORTRESS_LIBRARY=one` selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it. Evidence: observed in runs, at each row's reproducer where it has one; R-1283 has none, and no program shows R-995; the rehearsal observed in its scratch tree. Detail: `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list", for the walls that the gate's step 7 met; the rehearsal's walls, `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

Now:

- F-443 **Against the one library, a program on the compiled path can die at run time, or be refused by the checker, where walk runs it.** A run dies at: a `Vector`'s `+` and `-`, which the skeptic filed at R-643 by the shape of its failure, the cause not traced; a failing `assert` with a message, 'AbstractMethodError', since its varargs array defines no `map` at `Generator`'s signature (R-1140); `CovariantCollection`'s `APPCOV`, a generic declaration that the compiled dispatch method calls, 'ClassCastException' (R-1278); `tests/StrictEquivalenceRuleWalk.fss`, 'ClassCastException', since a class made from a tuple's run-time type names the tuple `ConcreteTuple` (R-1279); and `every` of a rank-2 left range, as `((0,0)#).every(-1,-1)`, 'AbstractMethodError' at `BoundedRange`'s descriptor (R-1280). The checker refuses: a numerals' array literal bound at a declared array type whose element type is not its numerals' default, as `RR64[3] = [0 1 3]`, which walk binds; which reading is right is the curator's to decide (R-1151; F-342, a numeral's default); a `List`'s or a `PureList`'s open-range subscript `l[#]`, typed at `Indexed`'s (R-1273, R-1159), where a string's `s[2:]` runs, and a `List`'s range subscript `l[1#2]` (R-1283); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); and a numeral at a parameter whose trait type the numeral's default extends, as `AnyIntegral`, beside a declaration that a coercion reaches, 'Ambiguous coercion' (R-1277; F-366, a numeral at a call). A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time: its RTTI names the trait's interface and its descriptors name the carrying class, so a static argument inferred from a value's run-time type makes another instance; no program shows it yet (R-995). Before `main` had its `FORTRESS_LIBRARY=one` selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it. Evidence: observed in runs, at each row's reproducer where it has one; R-1283 has none, and no program shows R-995; the rehearsal observed in its scratch tree. Detail: `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list", for the walls that the gate's step 7 met; the rehearsal's walls, `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

History blocks of the range:

- Written by the gather: 2026-12-08 08:14Z · rewritten · from `explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "9. Sentences of the specification that the change makes false" · by climb batch 38c gather: rung D's strike and R-1098's repair: a compiled println of a number or a boolean runs (cites [S19])

Report sections that the entry cites: [S31] `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list"; [S32] `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met".

## F-444, added

- Size: at the base none; at the landing 3030 characters; now 3030 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-444 **A compiled call dispatches over every visible declaration of its name below the declaration that the checker names, whichever component declares it, and names an api's uncovered declaration in place of one that the api's cover drops.** Compiled path. The checker hands the code generator, beside the call's applicable candidates, each other visible declaration of the name whose domain lies below the chosen one's, where the set then holds declarations of more than one owner, the unit or an api (`STypesUtil.reachedOverloadings`); the caller's overload method dispatches over it, each arm naming its member's plain method, the exporting component's dispatch method (`OverloadSet.AmongApis.invokeParticularMethod`), and for a number of parameters that one member alone has, a method at that member's signature that calls it as a direct call does (`CodeGen.forwardToMember`). A set of one owner keeps the direct call. A direct call or an arm that names an api declaration that the api's cover drops names the cover's uncovered declaration above it, from the one helper that the export check reads (`ExportChecker.uncoveredAbove`), and casts the result back. The cover asks the covering declaration's return type below the covered one's, where neither has static parameters, as `Specification/basic/components/source-code.tex` asks of each satisfying declaration. Limits: a call of a functional or dotted method, a generic declaration whose static parameters the call does not fix, a varargs or tuple-parameter declaration at the cover, a reference to a function as a value (R-448), and a call that writes static arguments, which runs the plain declaration (R-1257); a call whose chosen declaration takes static arguments, written or inferred, or where a declaration with a varargs parameter is applicable, keeps the checker's set, and so does a call with a type assumption among its arguments, which runs the declaration at the assumed type; another component's more specific functional method or declaration of another number of parameters, and another component's more specific declaration at a generic or varargs declaration chosen, are not reached (R-1306, R-1307, R-1308, R-1310). So a compiled call no longer runs only its chosen declaration's component, and an api's covered declaration has no method of its own to call. Tests: `compiler_tests/CrossComponentDispatch`, `CoverWiderArm`, `CoverWiderCall`, `CallerOverloadArm`, `CallerOverloadArmCovered`, `CrossComponentCoveredTie`, `CrossComponentCoveredTieSwapped`, `XXXExportCoverWiderReturn`, `CrossComponentDispatchGeneric`, `CrossComponentDispatchAssumption`, `CrossComponentDispatchArity`; `one_library_tests/OneLibraryRunHalf`, `OneLibraryRunVarargs`, `OneLibraryCrossComponentVarargs`. Detail: `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why"; the set kept at a generic, a varargs or an assumed call, and the method at one member's signature, `compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md`, "The fixes".

History blocks of the range:

- Written by the gather: 2026-12-08 08:14Z · added · from `explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why" · by climb batch 38c gather: rung D's record, its hand-over for FACTS, with its skeptic's fixes (cites [S33])

Report sections that the entry cites: [S33] `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why"; [S34] `compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md`, "The fixes".

## F-445, added

- Size: at the base none; at the landing 1393 characters; now 1393 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-445 **The compiled checker refuses a declared trait or object without the modifier `value` that extends a value trait, as walk refuses it at load.** Compiled path, both libraries: `TypeHierarchyChecker.checkDeclComprises` reports '<name>: non-value subtype of value type <entry>', walk's words (`interpreter/evaluator/types/FTraitOrObject.java`, `enforceValueness`), for each `extends` entry that names a trait declared `value` where the declaring type is not (`Specification/basic/traits.tex`, "Value Traits"). Limits: the direct entries only, as walk reads them; an object expression is not checked here, though walk refuses one that extends a value trait when it is evaluated (R-1312); a type parameter is no declared type. The code generator still marks a value object by its own modifier alone (`CodeGen.java`, read in the code). No type of either library or of the compiled test folders is below a value trait without `value`. So every object below a value trait is declared `value`, in a compiled program too. Test: `compiler_tests/XXXNonValueBelowValueTraitChecker.test` (with `NonValueBelowValueTraitChecker.fss`); walk's twin `tests/NonValueBelowValueTypeWalk.fss`; step 7 runs it and `tests/NonValueOfValue.fss` compiled (`explorations/compile-ladder/gate/suite-compiled.tsv:137-138`). Detail: `compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-08 08:16Z · added · from `explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why" · by climb batch 38c gather: rung C's record, its hand-over for FACTS (cites [S4])

Report sections that the entry cites: [S35] `Specification/basic/traits.tex`, "Value Traits"; [S4] `compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why".

## F-446, added

- Size: at the base none; at the landing 2007 characters; now 2007 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-446 **Under walk, a generic function's own `where` clause bounds its instances: an instance whose type argument breaks a constraint `T extends S` is refused, 'X must subtype S', and the clause keys the function's symbolic instance.** The check runs at every instance whose static arguments are not symbolic, inferred at a call or written, in `FGenericFunction.Factory.make` (`interpreter/evaluator/values/FGenericFunction.java`, `checkWhere`); a declaration so refused is not applicable in its overload set, so two generic overloads that differ only in their clauses, over excluding traits, load and each runs where its clause holds (`GenericFunctionOrMethod.GenericComparer` reads the clause). Limits: not checked for a `where` clause that introduces variables, a dotted generic method's own clause (R-1313), or a dotted method's condition on its object's parameter (R-777); a generic functional method's own clause is checked, its call refused 'Failed to find any matching overload'. A declaration with the clause beside the same declaration without one is refused as a duplicate (R-1314). Reading the clause changes walk's load check too: `f[\T\](x: T): ZZ32 where { T extends A }` beside `f(x: B): ZZ32`, for unrelated `A` and `B`, is refused, 'fails the Meet Rule', as P-151 and P-45 make right. The compiled checker refuses such a call; of the overloads, it refuses two that differ only in their clauses over excluding traits, 'There are multiple declarations of f', and accepts the pair that walk's Meet Rule refuses (R-871). So a program may overload a generic function on its `where` clause under walk, but not for both paths until R-871 is fixed. Tests: `tests/WhereBoundFunctionCallWalk.fss`, `tests/GenericWhereOverloadsSameParamNameWalk.fss`. Detail: `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why", "7. The stages and the compiled suite" and "14. Decisions"; the functional method and the Meet Rule, its `SKEPTIC.md`, "4. My programs, old code against new".

History blocks of the range:

- Written by the gather: 2026-12-08 08:19Z · added · from `explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why" · by climb batch 38c gather: rung E's record, its hand-over for FACTS (R-1256, R-1248) (cites [S36])
- Written by the merged-diff review: 2026-12-08 08:58Z · rewritten · from `explorations/compile-ladder/rung-walk-evaluator-where/SKEPTIC.md`, "4. My programs, old code against new" · by climb batch 38c's merged-diff review: the checker's answer to each pair stated apart: it accepts the pair that walk's Meet Rule refuses (SKEPTIC.md's table, 'compiled: accepted (rc 0)') (cites [S37])

Report sections that the entry cites: [S36] `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why"; [S38] `SKEPTIC.md`, "4. My programs, old code against new".

## F-447, added

- Size: at the base none; at the landing 1081 characters; now 1081 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-447 **Under walk, an argument outside a generic's written bound is a type error, 'Unification error: Cannot unify X with B, the bound of T', for a top-level function, an object's or a trait's generic method, and a tuple, `()` or an arrow under an `Object` bound.** The call's bounding map refuses a type that shares no subtype with the parameter's upper end (`interpreter/evaluator/EvaluatorBase.java`, `BoundingIntervals.joinPut`) before the lattice's meet stops; a trait's method keeps its own text, 'Cannot unify ZZ32(class ...) with Shape', since its bound is read in the trait's member environment. A call of an overload set skips such a declaration, as before. Limits: a bound that names another static parameter is checked after unification, as before. Tests: `tests/GenericMethodBoundObjectRefusedWalk.fss`; a tuple under an `Object` bound, `tests/GenericBoundObjectTupleRefusedWalk.fss`; the `Index` bound, `()` and an arrow by probes only. Detail: `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why" and "10. Programs run old against new".

History blocks of the range:

- Written by the gather: 2026-12-08 08:19Z · added · from `explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why" · by climb batch 38c gather: rung E's record, its hand-over for FACTS (R-1247), with its skeptic's test of a tuple under an Object bound (cites [S36])

Report sections that the entry cites: [S36] `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why".

## P-48, changed

- Size: at the base 1562 characters; at the landing 1509 characters; now 1509 characters, over 600.
- Section now: "The one library and the compiled checker".

At the base:

- P-48 **A type parameter that a call's arguments do not fix takes its bound, never `Bottom`.** The arguments leave a parameter unfixed when it occurs only in the result type; when two arguments meet at it with no narrowest type into which both convert (a `ZZ32` and a `ZZ64` have one, `ZZ64`, by P-74); or when dispatch, at run time, picks a generic declaration and must choose the instance to run. Its instance is then the intersection of its upper bounds (`Any` if it has none). At checking, that is narrowed by what the call's expected type (P-49 defines it) requires of the declared return type; at run time, by the static type that the checker gave the call. It is never `Bottom`, never the union of the arguments' types, and never the value's type alone. The rule sets the instance, not which declaration runs (P-46). Why: the rule is the team's later word, from the POPL 2019 paper on multiple dispatch, and the curator trusts the team's later work above his own understanding. The rule changes nothing in microGPT, whose types are concrete. The library keeps the team's declarations of `fail`, `builtinPrimitive` and `List`'s empty comprehension, whose type parameters have no written bound, without the `extends Object` that a batch had added. Under walk, which has no static types, dispatch takes the value's type. R-538: a compiled dispatcher that carries the static type that the checker gave the call, so that a generic declaration reached only at run time gets this instance. R-587, R-591 and R-612: three cases in which walk still gives `Bottom`.

Now:

- P-48 **A type parameter that a call's arguments do not fix takes its bound, never `Bottom`.** The arguments leave a parameter unfixed when it occurs only in the result type; when two arguments meet at it with no narrowest type into which both convert (a `ZZ32` and a `ZZ64` have one, `ZZ64`, by P-74); or when dispatch, at run time, picks a generic declaration and must choose the instance to run. Its instance is then the intersection of its upper bounds (`Any` if it has none). At checking, that is narrowed by what the call's expected type (P-49 defines it) requires of the declared return type; at run time, by the static type that the checker gave the call. It is never `Bottom`, never the union of the arguments' types, and never the value's type alone. The rule sets the instance, not which declaration runs (P-46). Why: the rule is the team's later word, from the POPL 2019 paper on multiple dispatch, and the curator trusts the team's later work above his own understanding. The rule changes nothing in microGPT, whose types are concrete. The library keeps the team's declarations of `fail`, `builtinPrimitive` and `List`'s empty comprehension, whose type parameters have no written bound. Under walk, which has no static types, dispatch takes the value's type. R-538: a compiled dispatcher that carries the static type that the checker gave the call, so that a generic declaration reached only at run time gets this instance. R-587, R-591 and R-612: three cases in which walk still gives `Bottom`.

History blocks of the range:

- Written by curator: 2026-12-08 08:05Z · rewritten · by curator: Provenance moved to the history at the curator's word of 08:1x UTC on 2026-12-08 ("check the rest of my positions for provenance like that"), after he found one in P-180: "whenever anybody would read my position again, what do you expect them to do with this sentence? ... this part is just wasting tokens in positions." Found by a Sonnet scout; each cut clause says only when, by whom or how the decision came about.

## P-57, changed

- Size: at the base 1053 characters; at the landing 923 characters; now 923 characters, over 600.
- Section now: "The one library and the compiled checker".

At the base:

- P-57 **`LexicographicReduction.isLeftZero` takes `TotalComparison`, so the team's answers are reached.** `LexicographicReduction` is the library's reduction behind `BIG LEXICO`, which combines comparisons in dictionary order. `isLeftZero(c)` says whether `c LEXICO x` is `c` for every `x`. The team declared `isLeftZero(_:EqualTo)` as `false` and `isLeftZero(_:Comparison)` as `true`. `TotalComparison`, whose values are `LessThan`, `EqualTo` and `GreaterThan`, lies below `Comparison`. The object also inherits `ReductionWithZeroes.isLeftZero` at `TotalComparison`, which answers `false`. That declaration is more specific, so the team's `true` was never reached. The `true` overload is now declared over `TotalComparison`, so it replaces the inherited one: `LessThan` and `GreaterThan` answer `true`, and `EqualTo` `false`. Why: the curator wants the compiled checker's error count on the interpreter's library at zero. This change removed the last of the count's errors in an api file. Other errors kept the count above zero (F-53 holds the count).

Now:

- P-57 **`LexicographicReduction.isLeftZero` takes `TotalComparison`, so the team's answers are reached.** `LexicographicReduction` is the library's reduction behind `BIG LEXICO`, which combines comparisons in dictionary order. `isLeftZero(c)` says whether `c LEXICO x` is `c` for every `x`. The team declared `isLeftZero(_:EqualTo)` as `false` and `isLeftZero(_:Comparison)` as `true`. `TotalComparison`, whose values are `LessThan`, `EqualTo` and `GreaterThan`, lies below `Comparison`. The object also inherits `ReductionWithZeroes.isLeftZero` at `TotalComparison`, which answers `false`. That declaration is more specific, so the team's `true` was never reached. The `true` overload is now declared over `TotalComparison`, so it replaces the inherited one: `LessThan` and `GreaterThan` answer `true`, and `EqualTo` `false`. Why: the curator wants the compiled checker's error count on the interpreter's library at zero.

History blocks of the range:

- Written by curator: 2026-12-08 08:05Z · rewritten · by curator: Provenance moved to the history at the curator's word of 08:1x UTC on 2026-12-08 ("check the rest of my positions for provenance like that"), after he found one in P-180: "whenever anybody would read my position again, what do you expect them to do with this sentence? ... this part is just wasting tokens in positions." Found by a Sonnet scout; each cut clause says only when, by whom or how the decision came about.

## P-71, changed

- Size: at the base 792 characters; at the landing 694 characters; now 694 characters, over 600.
- Section now: "Numbers".

At the base:

- P-71 **An overflow guard tests for the type's most negative value, not for `a = -a`, so `|0|`, `-0` and `0 DIV -1` do not overflow.** On a signed fixed-width type, only the most negative value overflows when it is negated, taken in absolute value or divided by -1. The test `a = -a` is true for that value, and also for 0. Walk already gave 0 in the three cases. On the compiled path, the natives of negation, absolute value and division on `ZZ32` and `ZZ64` test for the most negative value. The same faulty test sat in `ZZ64`'s multiplication, through which its `REM`, `MOD`, `GCD` and `LCM` compute, so `0 · 5`, `3 REM 5` and `12 GCD 18` raised; that multiplication now raises only when the exact product does not fit. Why: no reading of the specification makes the three cases overflow.

Now:

- P-71 **An overflow guard tests for the type's most negative value, not for `a = -a`, so `|0|`, `-0` and `0 DIV -1` do not overflow.** On a signed fixed-width type, only the most negative value overflows when it is negated, taken in absolute value or divided by -1. The test `a = -a` is true for that value, and also for 0. Walk already gave 0 in the three cases. On the compiled path, the natives of negation, absolute value and division on `ZZ32` and `ZZ64` test for the most negative value. `ZZ64`'s multiplication, through which its `REM`, `MOD`, `GCD` and `LCM` compute, raises only when the exact product does not fit. Why: no reading of the specification makes the three cases overflow.

History blocks of the range:

- Written by curator: 2026-12-08 08:05Z · rewritten · by curator: Provenance moved to the history at the curator's word of 08:1x UTC on 2026-12-08 ("check the rest of my positions for provenance like that"), after he found one in P-180: "whenever anybody would read my position again, what do you expect them to do with this sentence? ... this part is just wasting tokens in positions." Found by a Sonnet scout; each cut clause says only when, by whom or how the decision came about.

## P-84, changed

- Size: at the base 1233 characters; at the landing 1201 characters; now 1201 characters, over 600.
- Section now: "Arrays and the model program".

At the base:

- P-84 **On the compiled path, the array of every number type is to be stored unboxed, in a Java array of its primitive type, and every array is to have the most efficient store that its element type allows; arrays keep the team's `nat` sizes in their types.** `RR64` goes in a `double[]`, `ZZ32` in an `int[]`, and so on, for each number type that has a Java primitive type; `RR64`'s `double[]`, the model's, is the first case. Why: a high-performance language cannot box its array elements, and the sizes are central to the team's design. So the storage and the sizes are one design: the sizes stay in the array types as `nat` static parameters, as the library's `Vector` and `Matrix` declare them, and the compiled checker checks them. The sizes do not wait while a first version of the store carries them only as run-time fields; that layered plan was rejected. Both halves follow the library's own patterns (P-27, on extending the library in its own way). The compiled checker checks `nat` static parameters (F-67). The class loader, as it makes a generic instance's class, only renames the type parameter, so it gives no instance a `double[]` field; a loader that would, way A4 of array decision A (P-85), is unmeasured (F-18).

Now:

- P-84 **On the compiled path, the array of every number type is to be stored unboxed, in a Java array of its primitive type, and every array is to have the most efficient store that its element type allows; arrays keep the team's `nat` sizes in their types.** `RR64` goes in a `double[]`, `ZZ32` in an `int[]`, and so on, for each number type that has a Java primitive type; `RR64`'s `double[]`, the model's, is the first case. Why: a high-performance language cannot box its array elements, and the sizes are central to the team's design. So the storage and the sizes are one design: the sizes stay in the array types as `nat` static parameters, as the library's `Vector` and `Matrix` declare them, and the compiled checker checks them. The sizes do not wait while a first version of the store carries them only as run-time fields. Both halves follow the library's own patterns (P-27, on extending the library in its own way). The compiled checker checks `nat` static parameters (F-67). The class loader, as it makes a generic instance's class, only renames the type parameter, so it gives no instance a `double[]` field; a loader that would, way A4 of array decision A (P-85), is unmeasured (F-18).

History blocks of the range:

- Written by curator: 2026-12-08 08:05Z · rewritten · by curator: Provenance moved to the history at the curator's word of 08:1x UTC on 2026-12-08 ("check the rest of my positions for provenance like that"), after he found one in P-180: "whenever anybody would read my position again, what do you expect them to do with this sentence? ... this part is just wasting tokens in positions." Found by a Sonnet scout; each cut clause says only when, by whom or how the decision came about.

## P-91, changed

- Size: at the base 907 characters; at the landing 874 characters; now 874 characters, over 600.
- Section now: "Arrays and the model program".

At the base:

- P-91 **What an object with no `asString` prints: its bare Fortress type name, walk's spelling, on both paths.** An object with no `asString` of its own prints its Fortress type name as walk spells it, such as `Box`, or `Box[\ZZ32\]` for an instance of a generic object, with no marker and no hash code. A debug marker, such as the Java class name that the curator first leaned to, belongs in `asDebugString` if one is still wanted, not in the printed form; walk's `asDebugString` prints `a Box: Box`. R-363: an `asDebugString` that prints as walk's does, where the compiled one prints `Box`. R-321: printing an object that declares or inherits a zero-argument member named `toString`, which overflows the stack. Once the compiled path reads the one library, every object inherits such a member, the `getter toString` of that library's `trait Object`, so every object with no `asString` meets the overflow.

Now:

- P-91 **What an object with no `asString` prints: its bare Fortress type name, walk's spelling, on both paths.** An object with no `asString` of its own prints its Fortress type name as walk spells it, such as `Box`, or `Box[\ZZ32\]` for an instance of a generic object, with no marker and no hash code. A debug marker, such as the Java class name, belongs in `asDebugString` if one is still wanted, not in the printed form; walk's `asDebugString` prints `a Box: Box`. R-363: an `asDebugString` that prints as walk's does, where the compiled one prints `Box`. R-321: printing an object that declares or inherits a zero-argument member named `toString`, which overflows the stack. Once the compiled path reads the one library, every object inherits such a member, the `getter toString` of that library's `trait Object`, so every object with no `asString` meets the overflow.

History blocks of the range:

- Written by curator: 2026-12-08 08:05Z · rewritten · by curator: Provenance moved to the history at the curator's word of 08:1x UTC on 2026-12-08 ("check the rest of my positions for provenance like that"), after he found one in P-180: "whenever anybody would read my position again, what do you expect them to do with this sentence? ... this part is just wasting tokens in positions." Found by a Sonnet scout; each cut clause says only when, by whom or how the decision came about.

## P-98, changed

- Size: at the base 594 characters; at the landing 564 characters; now 564 characters.
- Section now: "The specification's revision".

At the base:

- P-98 **`TotalComparison` extends `StandardMinMax[\TotalComparison\]`, so that the library's `BIG MIN` and `BIG MAX` work over total comparisons.** It does so in the library's api and component, `Library/FortressLibrary.fsi` and `.fss`. It keeps the five members that it restates by hand: `MIN`, `MAX`, `MINMAX`, `<=` and `>=`. Without the parent, walk finds no overload of `BIG MIN` or `BIG MAX` that takes total comparisons (R-461). Why: it is the library's own device, which its other ordered types use. The curator took it on the coordinator's recommendation. It stands and blocks no work.

Now:

- P-98 **`TotalComparison` extends `StandardMinMax[\TotalComparison\]`, so that the library's `BIG MIN` and `BIG MAX` work over total comparisons.** It does so in the library's api and component, `Library/FortressLibrary.fsi` and `.fss`. It keeps the five members that it restates by hand: `MIN`, `MAX`, `MINMAX`, `<=` and `>=`. Without the parent, walk finds no overload of `BIG MIN` or `BIG MAX` that takes total comparisons (R-461). Why: it is the library's own device, which its other ordered types use. The curator took it on the coordinator's recommendation.

History blocks of the range:

- Written by curator: 2026-12-08 08:05Z · rewritten · by curator: Provenance moved to the history at the curator's word of 08:1x UTC on 2026-12-08 ("check the rest of my positions for provenance like that"), after he found one in P-180: "whenever anybody would read my position again, what do you expect them to do with this sentence? ... this part is just wasting tokens in positions." Found by a Sonnet scout; each cut clause says only when, by whom or how the decision came about.
- Written by coordinator: 2026-12-08 08:05Z · rewritten · by coordinator: Restored: the clause marks that the wording is the coordinator's proposal, which the curator assented to; the curator-words hook asks that such a proposal be marked so (a short assent accepts the gist, not each clause), and record.md keeps the words that say whose decision a choice is. Cut by mistake in 4df930d355.

## P-157, changed

- Size: at the base 1214 characters; at the landing 1185 characters; now 1185 characters, over 600.
- Section now: "The one library and the compiled checker".

At the base:

- P-157 **`Vector` and `Matrix` stay additive groups, and the overloading check's exclusion test reads the self type and the static parameters' bounds, so the arrays' scalar `+` and `-` stand beside the vectors' own.** The team's `Vector` and `Matrix` extend `AdditiveGroup`, and the library's generic block of `+`, `-`, `MIN` and `MAX` between an array and a scalar (P-88) stays beside them. With symbolic operators checked (P-155), the checker refused 8 such pairs, though no call fits both: a vector's own `+` takes two vectors, the block's `+` an array and a number, and arrays exclude numbers. So the exclusion test reads a self-typed trait's `self` as `C[\X\] & X`, the fact that P-146's extender rule guarantees, and its existential reduction reads the static parameters' bounds (P-152); specificity and the Return Type Rule keep the plain signatures. Why: it keeps both the team's library as written and the revival's block, and it was his first stance; taking vectors out of `AdditiveGroup` would have bent the team's design for a gap of the checker. Reading bounds is the POPL 2019 paper's own reduction. Probe A1 measured it (`perf-probes/self-type-exclusion/REPORT.md`): the 8 gone, nothing else moved.

Now:

- P-157 **`Vector` and `Matrix` stay additive groups, and the overloading check's exclusion test reads the self type and the static parameters' bounds, so the arrays' scalar `+` and `-` stand beside the vectors' own.** The team's `Vector` and `Matrix` extend `AdditiveGroup`, and the library's generic block of `+`, `-`, `MIN` and `MAX` between an array and a scalar (P-88) stays beside them. With symbolic operators checked (P-155), the checker refused 8 such pairs, though no call fits both: a vector's own `+` takes two vectors, the block's `+` an array and a number, and arrays exclude numbers. So the exclusion test reads a self-typed trait's `self` as `C[\X\] & X`, the fact that P-146's extender rule guarantees, and its existential reduction reads the static parameters' bounds (P-152); specificity and the Return Type Rule keep the plain signatures. Why: it keeps both the team's library as written and the revival's block; taking vectors out of `AdditiveGroup` would have bent the team's design for a gap of the checker. Reading bounds is the POPL 2019 paper's own reduction. Probe A1 measured it (`perf-probes/self-type-exclusion/REPORT.md`): the 8 gone, nothing else moved.

History blocks of the range:

- Written by curator: 2026-12-08 08:05Z · rewritten · by curator: Provenance moved to the history at the curator's word of 08:1x UTC on 2026-12-08 ("check the rest of my positions for provenance like that"), after he found one in P-180: "whenever anybody would read my position again, what do you expect them to do with this sentence? ... this part is just wasting tokens in positions." Found by a Sonnet scout; each cut clause says only when, by whom or how the decision came about.

## P-160, changed

- Size: at the base 1378 characters; at the landing 1256 characters; now 1256 characters, over 600.
- Section now: "The one library and the compiled checker".

At the base:

- P-160 **The one library's `Number` opens: its `comprises` clause goes, so that a program may declare its own number type below `Number`.** The team's compiler prelude, the specification and the team's test `tests/extendNumber.fss` give `Number` no such clause. It went in two steps. First, walk reads the library's scalar `+` and `-` between an array and a number beside `AdditiveGroup`'s own operator, as the compiled checker does (P-152, the exclusion of two generic declarations; R-804, its walk half). Then the clause was removed from `Library/FortressLibrary.fss` and `.fsi` (F-324); the reflective QuickCheck generator got a way to generate a `Number`, `Number`'s `=` and `asFloat` left the trait (P-165), so that a program's own number type compares by its own `=` or by the library's fallback `=` through `SEQV`, and the tests that leaned on the clause were repaired. The clause stayed until the first step landed (F-318): without it, walk refused the library's array operators at load, and with them most programs. `AnyIntegral`'s clause stays (P-44). Why: the clause does no work for the compiled checker, whose count of errors in the one library and distance to the switch-over are 0 with it and without it; and a vector or matrix of a program's own complex numbers needs it gone, since the library bounds `Vector` and `Matrix` by `Number` and `MultiplicativeRing`.

Now:

- P-160 **The one library's `Number` opens: its `comprises` clause goes, so that a program may declare its own number type below `Number`.** The team's compiler prelude, the specification and the team's test `tests/extendNumber.fss` give `Number` no such clause. It rests on walk reading the library's scalar `+` and `-` between an array and a number beside `AdditiveGroup`'s own operator, as the compiled checker does (P-152, the exclusion of two generic declarations; R-804, its walk half). The clause is gone from `Library/FortressLibrary.fss` and `.fsi` (F-324); the reflective QuickCheck generator can generate a `Number`; and `Number`'s `=` and `asFloat` left the trait (P-165), so that a program's own number type compares by its own `=` or by the library's fallback `=` through `SEQV`. Without that reading walk refuses the library's array operators at load, and with them most programs (F-318). `AnyIntegral`'s clause stays (P-44). Why: the clause does no work for the compiled checker, whose count of errors in the one library and distance to the switch-over are 0 with it and without it; and a vector or matrix of a program's own complex numbers needs it gone, since the library bounds `Vector` and `Matrix` by `Number` and `MultiplicativeRing`.

History blocks of the range:

- Written by curator: 2026-12-08 08:05Z · rewritten · by curator: Provenance moved to the history at the curator's word of 08:1x UTC on 2026-12-08 ("check the rest of my positions for provenance like that"), after he found one in P-180: "whenever anybody would read my position again, what do you expect them to do with this sentence? ... this part is just wasting tokens in positions." Found by a Sonnet scout; each cut clause says only when, by whom or how the decision came about.

## P-162, changed

- Size: at the base 2037 characters; at the landing 2024 characters; now 2024 characters, over 600.
- Section now: "The one library and the compiled checker".

At the base:

- P-162 **The 30 native bindings that no bare helper reaches: those over `AnyIntegral` or `Number` become public converting declarations around bare bindings at the prelude's narrow headers, those over carried types get new Java helpers, and the three over `Any` leave glue by a way of their own.** The 20 over `AnyIntegral` or `Number`, the shifts and powers of the five integer types, `RR64`'s power, `random`, `atan2` and `printThreadInfo`, keep their public headers; each converts its argument in Fortress and calls a public bare `builtinPrimitive("…")` binding (P-58) at the narrow header that the compiler's prelude declares, the team's pair, with the bare half private where a stage refuses a pair. Such a pair keeps P-58's form, and climb batch 26's five pairs over `FlatString` (F-427) are this pattern. The 6 over carried types with no fitting helper, `RR64`'s floor and ceiling brackets, the mixed powers of `RR64` and `RR32`, and `FlatString`'s `=` and `flatConcat(self, b: Char)`, each get a one-line helper. `ZZ32`'s `big` names `makeZZfromZZ32`. `Object`'s `asString` and `ilkName` and `SEQV` over `Any` leave their glue classes (F-32) by P-167's way, and P-168 settles what `SEQV` means, which both paths need since walk compares numbers and tuples by value and the compiled helper compares references. A shift count keeps any integer type, a fixed-width shift never goes through `ZZ` (P-69), and each integer power answers its base's type (P-153). Why: the team moved this conversion into Fortress in 2008 for the defect that group 2 still shows at a rational, and the prelude of 2011 and 2012 converts around narrow helpers and never binds a native at `AnyIntegral` or `Number`; the model's power calls, all at a `ZZ32` exponent, then reach a bare binding with no extra call. For the six, a helper is one call that the JIT inlines whole on the compiled path, where a Fortress composition is two or three calls and a temporary box (F-301, F-302). Detail: `reviews/hard-set-natives-2026-11-06.md`, sections 1, 6, 7 and 8.

Now:

- P-162 **The 30 native bindings that no bare helper reaches: those over `AnyIntegral` or `Number` become public converting declarations around bare bindings at the prelude's narrow headers, those over carried types get new Java helpers, and the three over `Any` leave glue by a way of their own.** The 20 over `AnyIntegral` or `Number`, the shifts and powers of the five integer types, `RR64`'s power, `random`, `atan2` and `printThreadInfo`, keep their public headers; each converts its argument in Fortress and calls a public bare `builtinPrimitive("…")` binding (P-58) at the narrow header that the compiler's prelude declares, the team's pair, with the bare half private where a stage refuses a pair. Such a pair keeps P-58's form, and the five pairs over `FlatString` (F-427) are this pattern. The 6 over carried types with no fitting helper, `RR64`'s floor and ceiling brackets, the mixed powers of `RR64` and `RR32`, and `FlatString`'s `=` and `flatConcat(self, b: Char)`, each get a one-line helper. `ZZ32`'s `big` names `makeZZfromZZ32`. `Object`'s `asString` and `ilkName` and `SEQV` over `Any` leave their glue classes (F-32) by P-167's way, and P-168 settles what `SEQV` means, which both paths need since walk compares numbers and tuples by value and the compiled helper compares references. A shift count keeps any integer type, a fixed-width shift never goes through `ZZ` (P-69), and each integer power answers its base's type (P-153). Why: the team moved this conversion into Fortress in 2008 for the defect that group 2 still shows at a rational, and the prelude of 2011 and 2012 converts around narrow helpers and never binds a native at `AnyIntegral` or `Number`; the model's power calls, all at a `ZZ32` exponent, then reach a bare binding with no extra call. For the six, a helper is one call that the JIT inlines whole on the compiled path, where a Fortress composition is two or three calls and a temporary box (F-301, F-302). Detail: `reviews/hard-set-natives-2026-11-06.md`, sections 1, 6, 7 and 8.

History blocks of the range:

- Written by curator: 2026-12-08 08:05Z · rewritten · by curator: Provenance moved to the history at the curator's word of 08:1x UTC on 2026-12-08 ("check the rest of my positions for provenance like that"), after he found one in P-180: "whenever anybody would read my position again, what do you expect them to do with this sentence? ... this part is just wasting tokens in positions." Found by a Sonnet scout; each cut clause says only when, by whom or how the decision came about.

## P-166, changed

- Size: at the base 1147 characters; at the landing 1122 characters; now 1122 characters, over 600.
- Section now: "Numbers".

At the base:

- P-166 **`ZZ`'s and `QQ`'s values are value objects, and the specification's list of reference objects stops naming arbitrary-precision numbers.** Since the merge of P-178 the library declares `value object ZZ` (`Library/FortressLibrary.fss:1170`), so every `ZZ` value is a value object, and `QQ`'s object `Ratio` (`Library/FortressLibrary.fss:719`) is a `value object` too. By the specification's rule two value objects of one type are strictly equivalent when their fields are, so two `ZZ` values built apart are `SEQV` when their integers are equal, `SEQV` converting each into its bits and comparing those, and two equal rationals built apart are `SEQV` in the same way. The specification's list in `Specification/basic/objects.tex` ("Reference objects include arbitrary-precision numbers") is revised to name them among the value objects, in the revision form (P-96) with one Appendix I entry. Why: the library's `value` declaration is the deliberate word, and where it is, the curator's rule brings the specification's example in line with the code. Detail: `reviews/any-carrier-2026-11-06.md`, section 2.4, point 11, which found the split.

Now:

- P-166 **`ZZ`'s and `QQ`'s values are value objects, and the specification's list of reference objects stops naming arbitrary-precision numbers.** The library declares `value object ZZ` (`Library/FortressLibrary.fss:1170`), so every `ZZ` value is a value object, and `QQ`'s object `Ratio` (`Library/FortressLibrary.fss:719`) is a `value object` too. By the specification's rule two value objects of one type are strictly equivalent when their fields are, so two `ZZ` values built apart are `SEQV` when their integers are equal, `SEQV` converting each into its bits and comparing those, and two equal rationals built apart are `SEQV` in the same way. The specification's list in `Specification/basic/objects.tex` ("Reference objects include arbitrary-precision numbers") is revised to name them among the value objects, in the revision form (P-96) with one Appendix I entry. Why: the library's `value` declaration is the deliberate word, and where it is, the curator's rule brings the specification's example in line with the code. Detail: `reviews/any-carrier-2026-11-06.md`, section 2.4, point 11, which found the split.

History blocks of the range:

- Written by curator: 2026-12-08 08:05Z · rewritten · by curator: Provenance moved to the history at the curator's word of 08:1x UTC on 2026-12-08 ("check the rest of my positions for provenance like that"), after he found one in P-180: "whenever anybody would read my position again, what do you expect them to do with this sentence? ... this part is just wasting tokens in positions." Found by a Sonnet scout; each cut clause says only when, by whom or how the decision came about.

## P-173, changed

- Size: at the base 3610 characters; at the landing 3937 characters; now 3937 characters, over 600.
- Section now: "Numbers".

At the base:

- P-173 **A numeral converts where it stands: where its place fixes a type, into that type at compile time from its exact value; where nothing fixes one, into the machine default, a `ZZ32`, or a `ZZ64` or `ZZ` when its value does not fit, and with a radix point an `RR64`.** A place fixes a type when its declared type has a coercion from the numeral type, as the eight number types have and a program's own type may (P-174); `Any`, `Object`, `Number`, an unbounded type parameter and no declared type take the default. So `x = 3` is a `ZZ32`, and `x SEQV z` is `true` for `z: ZZ32 = 3`; `bigN = 3000000000` is a `ZZ64` at its binding (R-946). The default applies to a numeral, a literal after the fold, never to an expression of a numeral type, and a `nat` parameter used as a value is a `ZZ32` where it is a size (P-40), and, where it is one of a numeral type's four numbers, converts where it stands, a `ZZ` where nothing fixes a type (P-174). A type parameter that several numerals fix takes the narrowest default that holds every value, an `RR64` where any has a radix point, each numeral converting into it exactly; a float numeral whose conversions into `QQ` and `RR64` tie reads `RR64`. At a typed place the conversion is exact or rounds once (P-76, P-172), and a numeral outside the type's range is refused statically; walk converts from the exact value at the same places, place by place, before it runs the checker (P-12). An expression of numerals alone folds exactly before the checker into a signed constant, which defaults as an integer numeral, as a `QQ` for a quotient, or as an `RR64` with a radix point: so `x = 7/2` is a `QQ`, `1/2 = 0.5` is `true`, and `-2147483648`, prefix minus on a numeral, folded, is a `ZZ32`. `gg(5, w)`, with `gg` declared at `(ZZ32, T)` and at `(Any, Any)`, runs the `ZZ32` declaration (P-49). The parameter types of the declaration that a call runs are places that fix a type, and a numeral argument goes to the most specific declaration that takes it, by its own conversion if need be, with its default as the last resort: `u = 0` is `true` for `u: NN32 = 0`, the numeral an `NN32` at `NN32`'s own `=` (P-46 gives the rule and its ground; R-1016 holds where walk departs, and R-1017 where both paths do). Why: the design completes the Working Draft's, whose numerals have types of their own so that a library decides by coercions how they meet other types (P-174 gives that ground). It bends P-26 in two places, the numeral types, whose names and static parameters are the Draft's (P-174), and the places that fix no type, where the compiler's prelude, the team's later word, keeps the numeral's own type; the curator takes the bend by his right to finish the specification. He declined exact defaults, `ZZ` and `QQ` (the 2012 restart gives `NN` and `QQ`, `literals.tick:25`), since microGPT's untyped hyperparameters (`MicroGptFlat.fss:18`) would then be rationals and every untyped index would need `asZZ32`. The Draft's text that it contradicts, for Appendix I: numerals "not directly converted" and "polymorphic" (`Specification-1.0-frozen/basic/expressions/literals.tex:132-141`) at places that fix no type, and a `nat` parameter usable wherever an `NN32` variable is (`basic/trait-parameters.tex:84-86`); P-174 names the binary chapter's, which it leaves out. What it keeps and changes in form: the judgement's section 3, but for the numeral types' form, which P-174 holds. Detail: `reviews/literal-design-judgement-2026-11-08.md`, sections 1 to 6 and the 42 test programs of its appendix; the prototype, `compile-ladder/plan-29/probes/literal-default.md`.

Now:

- P-173 **A numeral converts where it stands: where its place fixes a type, into that type at compile time from its exact value; where nothing fixes one, into the machine default, a `ZZ32`, or a `ZZ64` or `ZZ` when its value does not fit, and with a radix point an `RR64`.** A place fixes a type when its declared type has a coercion from the numeral type, as the eight number types have and a program's own type may (P-174); `Any`, `Object`, `Number`, an unbounded type parameter and no declared type take the default. An array literal at a place whose declared type is an array type stands at that type's element type, so each of its numerals converts into it: `g: RR64[3] = [0 1 3]` holds 0.0, 1.0 and 3.0, and `q: QQ[2] = [0.5 1.5]` holds 1/2 and 3/2 (the checker refuses both, R-1151). So `x = 3` is a `ZZ32`, and `x SEQV z` is `true` for `z: ZZ32 = 3`; `bigN = 3000000000` is a `ZZ64` at its binding (R-946). The default applies to a numeral, a literal after the fold, never to an expression of a numeral type, and a `nat` parameter used as a value is a `ZZ32` where it is a size (P-40), and, where it is one of a numeral type's four numbers, converts where it stands, a `ZZ` where nothing fixes a type (P-174). A type parameter that several numerals fix, where no other argument and no expected type fixes it, takes the narrowest default that holds every value, an `RR64` where any has a radix point, each numeral converting into it exactly; a float numeral whose conversions into `QQ` and `RR64` tie reads `RR64`. At a typed place the conversion is exact or rounds once (P-76, P-172), and a numeral outside the type's range is refused statically; walk converts from the exact value at the same places, place by place, before it runs the checker (P-12). An expression of numerals alone folds exactly before the checker into a signed constant, which defaults as an integer numeral, as a `QQ` for a quotient, or as an `RR64` with a radix point: so `x = 7/2` is a `QQ`, `1/2 = 0.5` is `true`, and `-2147483648`, prefix minus on a numeral, folded, is a `ZZ32`. `gg(5, w)`, with `gg` declared at `(ZZ32, T)` and at `(Any, Any)`, runs the `ZZ32` declaration (P-49). The parameter types of the declaration that a call runs are places that fix a type, and a numeral argument goes to the most specific declaration that takes it, by its own conversion if need be, with its default as the last resort: `u = 0` is `true` for `u: NN32 = 0`, the numeral an `NN32` at `NN32`'s own `=` (P-46 gives the rule and its ground; R-1016 holds where walk departs, and R-1017 where both paths do). Why: the design completes the Working Draft's, whose numerals have types of their own so that a library decides by coercions how they meet other types (P-174 gives that ground). It bends P-26 in two places, the numeral types, whose names and static parameters are the Draft's (P-174), and the places that fix no type, where the compiler's prelude, the team's later word, keeps the numeral's own type; the curator takes the bend by his right to finish the specification. He declined exact defaults, `ZZ` and `QQ` (the 2012 restart gives `NN` and `QQ`, `literals.tick:25`), since microGPT's untyped hyperparameters (`MicroGptFlat.fss:18`) would then be rationals and every untyped index would need `asZZ32`. The Draft's text that it contradicts, for Appendix I: numerals "not directly converted" and "polymorphic" (`Specification-1.0-frozen/basic/expressions/literals.tex:132-141`) at places that fix no type, and a `nat` parameter usable wherever an `NN32` variable is (`basic/trait-parameters.tex:84-86`); P-174 names the binary chapter's, which it leaves out. What it keeps and changes in form: the judgement's section 3, but for the numeral types' form, which P-174 holds. Detail: `reviews/literal-design-judgement-2026-11-08.md`, sections 1 to 6 and the 42 test programs of its appendix; the prototype, `compile-ladder/plan-29/probes/literal-default.md`.

History blocks of the range:

- Written by curator: 2026-12-08 07:27Z · rewritten · by curator: The curator in chat at 07:2x UTC on 2026-12-08, on review-queue item 637 (R-1151): "Of course, on 637, the type of the numerals is RR64. There is no rational reading that would say otherwise." A typed binding of a numerals array literal fixes its numerals at the declared element type.
- Written by curator: 2026-12-08 07:33Z · rewritten · by curator: The curator in chat at 07:3x UTC on 2026-12-08: "Type declaration on the array variable tells you what the expected type. That is the fixing the numeral." The narrowest default holds only where no other argument and no expected type fixes the type, as Specification/basic/inference.tex states it; the entry had dropped that condition, which led climb batch 38 (fork T1) and rung T to leave R-1151 open.

## P-180, changed

- Size: at the base 827 characters; at the landing 986 characters; now 986 characters, over 600.
- Section now: "The standard and the sources".

At the base:

- P-180 **The work cleans up defects as it goes, to make the implementation more coherent on both paths: a defect is fixed, not only recorded in the gap ledger or taught in a skill as a workaround.** Beside its main work, a batch fixes the defects that make walk and the compiled path behave differently or depart from the specification, and the `fortress-repo` skill drops each passage that taught a worker to live with one. Each rung fixes the open ledger rows that cite the files that it edits and need no decision, or says in its report why a row stays. A ledger row records a defect until its fix lands; it is no place to leave one. Why: at the switch-over the implementation's effort belongs where it makes the language coherent, and a skill that teaches workarounds grows with each defect and leaves the defect in place.

Now:

- P-180 **The work cleans up defects as it goes, to make the implementation more coherent on both paths: a defect is fixed, not only recorded in the gap ledger or taught in a skill as a workaround.** Beside its main work, a batch fixes the defects that make walk and the compiled path behave differently or depart from the specification, and the `fortress-repo` skill drops each passage that taught a worker to live with one. Each rung fixes the open ledger rows that cite the files that it edits and need no decision, or says in its report why a row stays. A ledger row records a defect until its fix lands; it is no place to leave one. An obvious error that a landing's review finds needs no go of its own: it goes into the next batch, beside that batch's target on the way to microGPT running. Why: at the switch-over the implementation's effort belongs where it makes the language coherent, and a skill that teaches workarounds grows with each defect and leaves the defect in place.

History blocks of the range:

- Written by curator: 2026-12-08 07:49Z · rewritten · by curator: The curator in chat at 07:4x UTC on 2026-12-08, on the numerals fixes waiting for climb batch 39: "Yes. But this is on my standing go to fix obvious [dictated: envious] errors as we encounter [them]. What landing review discovers such egregious atrocities, they go in the next batch alongside our drive towards running microGPT."
- Written by curator: 2026-12-08 07:59Z · rewritten · by curator: The curator at 08:1x UTC on 2026-12-08: the clause "as R-1151's and R-1296's numerals did after climb batch 38b" is provenance, which belongs in the history, and wastes tokens in the entry. Its occasion: R-1151 and R-1296 went into climb batch 39 by this rule.

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md, "11. Sentences of the specification and the record that the change makes false"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md#11. Sentences of the specification and the record that the change makes false'`

explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md:190-197, 1594 bytes.

~~~~
## 11. Sentences of the specification and the record that the change makes false

- `grep -rn '~1163\|~1105\|~1157\|~1248\|~1256\|~1247' Specification --include=*.tex` prints one line, `Specification/appendices/changes.tex:6599` at the base (`:6687` after the entry's insert): "and the interpreter stops on an object whose \KWD{opr} static parameter names an operator method of that object (row~1157)". R-1157 is not fixed, so the clause stays true and is not edited.
- The export passage, before and after, in section 9.
- The effect's sentences on R-1098 and R-1266 in the new entry, once rung D lands (section 9).
- No other sentence of `Specification/` says what walk does with the six rows (grep of the interpreter sentences on where clauses, bounds, postfix and tuples in `Specification/`, read).
- FACTS: F-363's "after the exponentiation of a subscripted element, `a[1]^2!`, walk refuses it, though it compiles (R-1163)"; F-369's "Under walk an array literal inside a right side that is not a tuple expression, bound at an array type, is not built (R-1105)"; F-253's "The same method declared in an object stops with an internal error, '** bug! Meet(ZZ32, Shape) not a singleton: []', where a type error is due, observed in a probe (R-1247)"; F-265's "So no library declaration meets walk's internal error at an argument outside such a bound, a tuple, `()` or an arrow (R-471)", which no longer has an internal error to meet. F-39's sentence on R-1157 stays true. record.md gives the words that make each true.
- R-871's notes, "as walk refuses it" (record.md gives its whole new line).
~~~~

## [S2] explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md, "Sentences of the specification made false"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md#Sentences of the specification made false'`

explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md:165-171, 1908 bytes.

~~~~
## Sentences of the specification made false

- `Specification/appendices/changes.tex:239-241`, Appendix I, "Conditional extension", Effect. Before: "Its other readers of an \KWD{extends} clause, the members a type inherits and its checks of the type hierarchy, read the entry as extended at every instance." After: "Its readers of a type's ancestors and of the \KWD{excludes} clauses that it inherits, which its exclusion test and so its checks of the type hierarchy read, and its overloading check of the declarations that a type provides, read the entry where the constraints hold; its other readers, the members a type inherits and the checks of the hierarchy's acyclicity and of a \KWD{comprises} clause's extenders, read the entry as extended at every instance."
- `grep -rn '~1240\|~1302\|~1252\|~1259\|~1260' Specification --include=*.tex` prints nothing in the tree: no sentence names a closed row.
- No sentence of the specification says that the checker accepts a reference object below a value trait or refuses an abbreviated array type in an `extends` clause (`grep -n -i 'non-value\|abbreviat' Specification/appendices/changes.tex` names neither).

Beside the specification, these sentences of the record and the skill become false (the gather and the skill writer correct them; record.md quotes them with the words that make them true): F-255's sentences on `ancestors`, `excludesClause` and the provider's check; F-268's "written abbreviated, as `RR64[3]`, the checker refuses the declaration against either library (R-1260)"; the `fortress-repo` skill's `references/compiler.md`, "What the compiled path cannot compile yet": "With one there, the checker refuses the declaration on either library: `object O extends Holder[\RR64[3]\]` gives 'Type O excludes Holder but it extends Holder.' (ledger R-1260). Write the type in full, as `Array1[\RR64,0,3\]`, and compile against the one library."
~~~~

## [S3] explorations/compile-ladder/rung-checker-overriding-export/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overriding-export/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-overriding-export/REPORT.md:11-19, 2642 bytes, cut at 2500.

~~~~
## What changed and why

Commits on `wip/rung-checker-overriding-export`, in order:

1. `e7f8a7c74`, R-1094 (first launch). `checkOverridingReturnType` read a dotted method's receiver from the index's self type, the meet `T & X` of a self-typed or comprising trait, so at equal parameter types it refused an object's narrower return type. It now reads each receiver as the type that declares it, as `getterArrow` reads a getter's: `declaredReceiverArrow`, `OverloadingChecker.scala:241-250`, called at `:871`. The exclusion test keeps the meet (P-157). Appendix I's two sentences that stated the departure are out.
2. `23ee127db`, R-1107. `STypesUtil.providedAndOverridden` (`STypesUtil.scala:1701-1781`) compared an `override` with a declaration that the type inherits through a conditional `extends` entry without the entry's `where` clause, so `override f(x: ZZ32)` in `trait G[\T\] extends A[\T\] where { T extends ZZ32 }` overrode nothing of `A`'s `f(x: T)`. It now reads what an entry brings under the entry's conditions on the type's static parameters (`heldFor`, `:1743-1751`, from `TypeAnalyzer.conditionalParents`), and keeps a declaration out only where an own declaration excludes it under each entry that brings it (`:1762-1772`). Appendix I's clause that stated the refusal is out.
3. `38fa5fb24`, R-1108 and R-570, one mechanism. The per-provider loop visited only `compilation_unit.typeConses`. It now also visits each object expression of a component (`OverloadingChecker.scala:484-499`), found with the static parameters of the declarations that enclose it (`objectExpressions`, `:548-567`, as `TypeHierarchyChecker`'s finders read them), its methods gathered from its index (`IndexBuilder.buildObjectExprIndex`) as `allMethods` gathers a named type's (the new overload `STypesUtil.allMethodsOfObjectExpr(oi, analyzer)`, `STypesUtil.scala:1947-1958`). The loop's checks moved, unchanged, into one method, `checkProvider` (`OverloadingChecker.scala:527-543`), which both visits call. `providedAndOverridden` takes the index of a type that the trait table does not know (`self`, `indexOf`, `STypesUtil.scala:1713-1714`). The receiver of an object expression's own declaration is the object expression's type, its methods' self type (`receiverOf`, `OverloadingChecker.scala:254-263`): without it the Return Type check, which now reads declaring types, crashed on the first object expression that redeclares an inherited getter or dotted method, 'Not in the trait table: <object express
~~~~

## [S4] explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md:11-22, 4627 bytes, cut at 2500.

~~~~
## What changed and why

Commits, in order, each a row with its test:

1. `84c0217f7d`, R-1240. `TypeAnalyzer.ancestors` (`TypeAnalyzer.scala:1049-1053`) went through `parents`, which drops every conditional entry (`:981-986`), so a conditional parent was an ancestor at no instance. It now adds `heldConditionalParents(t)` (`:1044-1045`): each conditional parent whose constraints hold at the instance, each constraint read by `holds` (`:1039-1040`) through the subtype relation's own `condition` (`:1029-1035`, its bound parameter widened from `BaseType` to `Type`), a constraint on a type variable that the analyzer does not bind held, as there. Instantiation exclusion's `checkP` (`:553-565`) and the overloading checker's `above` (`OverloadingChecker.scala:146-152`) read it, unchanged. Test: `compiler_tests/XXXConditionalParentExclusionChecker` promoted to `ConditionalParentExclusionChecker` (`.fss` renamed, `.test` rewritten): a link and a run that prints `3`, `run_out_equals=3\n`.
2. `da09461552`, R-1302. Run once after commit 1, the expected-failure test still showed the refusal (below), so the fix is in `checkProvider` (`OverloadingChecker.scala:527-608`). It checked every declaration a provider provides with one oracle at the provider's static parameters. It now walks the provider's hierarchy once (`reach`, `:544-569`), noting for each declarer the sets of conditional entries' constraints under which the provider reaches it; the readings are the closure of those sets under union (`:576`); for each name, the declarations provided in each reading are checked together, with the reading's constraints holding (an analyzer extended by them as a where clause, `:570-573`, `:586-589`, as `heldFor` builds it), a reading that adds no declaration skipped, and a pair refused in an earlier reading reported once (`:598-601`). `typeAnalyzer` and `staticParamsInScope` are swapped for the reading and restored, so `toFunctionalMethodArrows` and the overload memo's key read them. Test: `compiler_tests/XXXOverloadConditionalExtensionChecker` promoted to `OverloadConditionalExtensionChecker`, a typecheck that passes.
3. `98de856308`, R-1252. `TypeAnalyzer.excludesClause` (`:1088-1103`) gathered the `excludes` clauses of every `extends` entry, so a type inherited a conditional parent's clause at every instance. It now follows `parents` only (`:1097`), so its memo (`TraitTable.memoExcludesClause`) stays a function of the type, and the exclusion test's `checkEC` (`:531-538`) reads
~~~~

## [S5] SKEPTIC.md, "The fix"

`facts-extract.sh 'doc:SKEPTIC.md#The fix'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 312 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The fix                                     NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The fix -> no such file: SKEPTIC.md

facts-extract: end of part 1 of 1

## [S6] explorations/compile-ladder/rung-codegen-walls/REPORT.md, "1. What changed, and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-codegen-walls/REPORT.md#1. What changed, and why'`

explorations/compile-ladder/rung-codegen-walls/REPORT.md:9-18, 3509 bytes, cut at 2500.

~~~~
## 1. What changed, and why

Three changes in `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, and one helper that the second needs, nothing else of the original tree:

- `generateTypeReference`, its `AnyType` branch (base `:5795-5796`, now `:5845-5851`): it was empty and fell through to the throw 'Only handling some static args of generic types in extends clause' (base `:5802`). It now calls `generateTypeReference` with Any's own name, `NodeFactory.makeId(span, WellKnownNames.anyTypeLibrary(), WellKnownNames.anyTypeName)`, and no static arguments, and continues, as the `TraitType` branch does for a trait (`:5835-5837`). For a name without static arguments the method emits `GETSTATIC <its RTTI class>.ONLY` (`:5759-5767`), here `fortress/AnyType$Any$RTTIc.ONLY`, the field that the bootstrap class declares (`ProjectFortress/src/fortress/AnyType.java`, `RTTIc.ONLY`). The `BottomType`, `SelfType` and `AbbreviatedType` branches stay empty, each still ending in the throw (`:5833-5834`, `:5843-5844`, `:5852-5853`, throw `:5857`).
- `forTry` (base `:2019-2073`, now `:2019-2087`): the throw 'NYI: Forbid clauses are not yet implemented' (base `:2029-2030`) is gone. After the catch clauses, which are unchanged, each type of the forbid clause is tested in turn, as a catch clause tests its type (`DUP`, `FException.getValue`, `InstantiatingClassloader.generalizedInstanceOf`, `IFEQ`); on a match the exception's value is passed to `throwForbiddenException`. The rethrow (`ATHROW`) and the label `done` move out of the `if (catchClauses.isSome())` block (`:2041`, `:2078-2081`) and are emitted when the try has a catch clause or a forbid clause, so a try with neither emits what it emitted before.
- `throwForbiddenException` (new, `:2089-2122`): with the exception's value on the stack, it finds `ForbiddenException`'s constructor in the api index of `WellKnownNames.fortressLibrary()` (the component's own index when it is that library), takes its parameter type and its result, casts the value to the parameter's class, calls the constructor's static method through `idToPackageClassAndName` and `NamingCzar.jvmMethodDesc`, as a source call of `ForbiddenException(e)` is emitted, wraps the result in an `FException` as `forThrow` does (`NEW`, `DUP_X1`, `SWAP`, `INVOKESPECIAL`) and throws it. The api's own types are named unqualified in its index, so the descriptor is made with the library's api as the default: with the program's api the first run asked for `ForbidC
~~~~

## [S7] explorations/compile-ladder/rung-codegen-runtime-small-defects/REPORT.md, "1. What changed, and why"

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

## [S8] explorations/compile-ladder/rung-codegen-fields-verification/REPORT.md, "What changed and why"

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

## [S9] SKEPTIC.md, "The first launch"

`facts-extract.sh 'doc:SKEPTIC.md#The first launch'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 321 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The first launch                            NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The first launch -> no such file: SKEPTIC.md

facts-extract: end of pa

## [S10] explorations/reviews/numeral-places-audit-2026-12-08.md, "Departures by row"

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

## [S11] explorations/compile-ladder/rung-numeral-checker/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-numeral-checker/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-numeral-checker/REPORT.md:13-41, 7700 bytes, cut at 2500.

~~~~
## 1. What changed and why

The commits: `7bd7c7dfc7` (the change and its tests), `fe5d146a86` (the `XXX` test of the one fork not built, R-961), `fa13e6383c` (three revival tests the suite showed broken, respelled). The code of `7bd7c7dfc7` is the final code; the later commits change tests only.

**The default (P-173, fork C1).** A numeral, an `IntLiteralExpr` or `FloatLiteralExpr` node as written or as the fold made it, where nothing fixes a type converts into its default: `ZZ32`, or `ZZ64` or `ZZ` by its value, `RR64` with a radix point. The default applies to a numeral node, never to an expression of a numeral type, so `t = x` inside `coerce(x: IntLiteral)` stays an `IntLiteral`. The sites:

- an untyped binding, top level and local, one variable or several (`scala_src/typechecker/impls/Decls.scala:252`, `:289`, `:343`, `:384`), through `defaultNumeral` (`impls/Functionals.scala:1016`): a numeral alone; each element of a tuple on its own; the branches of an `if` with `else`, a `case`, a block's last expression or a one-block `do`, when every result is a numeral, together into the narrowest default holding them all (`joinNumerals`, `joinInto`, `:1030`, `:1046`);
- a parameter or a typed place whose type holds the numeral without conversion and fixes no type, `Any`, `Object`, `Number`, where the default fits too (`defaultAtUnfixed`, `:1078`): in `checkApplicableWithoutInference` (`:490`), its `Any`-domain branch (`:512`), after the subtyping inference (`:279`), in the coercion attempt (`:410`), and at every typed binding, assignment, field and return through `STypeChecker.checkExpr` (`scala_src/typechecker/STypeChecker.scala:506`);
- a parameter or typed place whose type declares no coercion from the numeral's type but holds its default, as `Index` holds `ZZ32` (`defaultFits`, `:1093`; `STypeChecker.scala:510`, `Functionals.scala:411`, `:491`);
- a type parameter that numerals alone fix, with no expected type: before the subtyping inference (`preDefault`, `:1121`, called at `:198`), and as the coercion attempt's one choice for that parameter (`:385`), the narrowest default holding every value (`numeralDefault`, `:998`), with the attempt's ordinary choices as a fallback where the default finds no candidate (`:417-423`);
- a dotted receiver written as a numeral, where the default type has the member (`defaultReceiver`, `:1105`; called at `:1360` and `impls/Misc.scala:347`), the prototype's receiver rule, so the prelude's `(1).asNN32` keeps its numeral.

It
~~~~

## [S12] explorations/compile-ladder/rung-checker-expressions/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-expressions/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-expressions/REPORT.md:15-25, 8347 bytes, cut at 2500.

~~~~
## What changed and why

Each row in its own commit, its test with it, on the branch `wip/rung-checker-expressions` from dc5a8bd2c.

1. **R-1156, a `try` with a `finally` clause** (65aebf9ce). The `STry` case of `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala` (`:799-850`) joined the finally block's type into the `try`'s, as its team comment said ('the resulting type is the join of try, catches, and finally', `:786` at dc5a8bd2c; `:755` at the team's a874948ac). It now checks the finally block at `()`, `checkExpr(b, Types.VOID, errorString("A finally clause"))` (`:844`), and types the `try` as the join of its block's and its `catch` clauses' types, as `Specification/basic/expressions/try.tex:87` ("The type of this expression block must be ()") and `:103` (the `try`'s type "is the union of the type of the try block and the types of all the right-hand sides of the catch clauses") give. The four numeral joins of `impls/Functionals.scala`, `tupleJoin` (`:1508`), `numeralResult` (`:1538`), `joinNumerals` (`:1561`) and `joinInto` (`:1594`), matched a `try` only without a `finally` clause (`STry(..., None)`); they now take one with a `finally` clause by its block and `catch` clauses and keep the clause, so `y = try 4 catch e Exception => 5 finally println("fin") end` binds the `ZZ32` 4. The team's `compiler_tests/Compiled9.af.fss`, `z := try ... finally 4 end`, is now refused at its finally clause; its `XXX9af.test` keeps the three errors and respells the third. Test: `compiler_tests/TryFinallyValueCompiled`, promoted from `XXXTryFinallyValueCompiled`, a link and a run with the block's value and the numeral case.
2. **R-1151, a numerals' array literal at a declared number array type, in part** (2e5c9aa0f). The `SArrayElements` case (`Misc.scala:887-`) typed the literal at the join of its elements' types, for numerals the union of their numeral types. A new member, `numeralsAtDefault` (`:994-1015`), converts each element of an outermost literal without static arguments whose every element is a numeral, through nested rows, into the narrowest default that holds them all, `Functionals.numeralDefault`, by the numeral's own coercion where its type is not already a subtype, as `Functionals.numeralInto` does; the case's own code then types the literal from the converted elements. To reach `numeralDefault`, `Misc`'s self type names `Functionals` (`:59`). Test: `one_library_tests/OneLibraryNumeralArrayLiteral`, a typecheck, with `g: RR64[3] = 
~~~~

## [S13] explorations/compile-ladder/rung-superscript-after/REPORT.md, "Each form on the base and after"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-superscript-after/REPORT.md#Each form on the base and after'`

explorations/compile-ladder/rung-superscript-after/REPORT.md:68-91, 1857 bytes.

~~~~
## Each form on the base and after (points to report)

One program for each form, run under walk and compiled, on the old code (`tmp/…/probes/run.sh old`, through `old-fortress.sh /home/user/fortress-base33`) and on the edit (`run.sh new`). "SE" is the bare `Syntax Error` at the `^`.

| form | base, walk | base, compiled | after, walk | after, compiled |
|---|---|---|---|---|
| `x.v^T` | SE | SE | 107 | 107 |
| `(B.data^T).v` | SE | SE | 101 | 101 |
| `B.n^2` | SE | SE | 9 | 9 |
| `(B.data^*).v` | SE | SE | 201 | 201 |
| `(B.twin^T).v`, a getter | SE | SE | 102 | 102 |
| `(B.f()^T).v`, a method call | SE | SE | 101 | 101 |
| `B.n^T d` | SE | SE | 206 | 206 |
| `B.data[5]`, guard | 6 | 6 | 6 | 6 |
| `(B.data!).v`, guard | 301 | 301 | 301 | 301 |
| `(f(3))^T` | refused, "a function argument should not be immediately followed by a non-expression element" | 104 | 104 | 104 |
| `(f(3))^T d` | refused, the same | 208 | 208 | 208 |
| `((f(3))^T) d` | refused, the same | 208 | 208 | 208 |
| `(f(3))^2` | 16 | 16 | 16 | 16 |
| `f(3)^T` | refused, "Syntax Error: the argument should not be immediately followed by a non-expression element." | refused, "Item at this location must be an expression, not an operator." | the same refusal | the same refusal |
| `f(3)^2` | refused, as `f(3)^T` | refused, as `f(3)^T` | the same | the same |
| `twice(B.n)^2` | refused, as `f(3)^T` | refused, as `f(3)^T` | the same | the same |

`(f(3))^2` ran under walk on the base: the infix `^` never entered the postfix branch. `(f(3))!` and `(d^3)!` are in the test and not in this table: the probe programs of the two declared `!` on another type; on the base walk refused both ("a function argument…", "an exponentiation should not be immediately followed by a non-expression element"), which the walk test's failing run does not reach past its first assertion.
~~~~

## [S14] explorations/compile-ladder/rung-checker-small-gaps/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-small-gaps/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-small-gaps/REPORT.md:11-20, 4071 bytes, cut at 2500.

~~~~
## What changed and why

Four gaps of the compiled checker, repaired in the order the brief gives, each test first.

1. **R-1060, a block's numeral at an untyped binding** (commit 9df73b2d1b). The checker's default for a numeral at a place that fixes no type (`defaultNumeral`, `Functionals.scala:1259`) finds the numerals in a join's result positions through `joinNumerals`, and a tuple of them through `tupleJoin`. Neither had a case for a local declaration or a local function, whose body holds the rest of the block, so `x = do k: ZZ32 = 3; 4 end` left `x` a `NaturalNumeral[\1,10,4\]`, and `y: ZZ32 = x` died at run time. `joinNumerals` now reads a `LetExpr`'s body (`Functionals.scala:1332-1333`), and `tupleJoin` a `LocalVarDecl`'s and a `LetFn`'s (`:1290-1294`), as `numeralResult` (`:1317`) and `joinInto` (`:1373-1376`) do since R-1014's repair. The precedent's file has four members that walk a join's result positions; it repaired two, and this rung the other two.
2. **R-1005, a subscript followed by a superscript** (commit d7ec58bdf3). The parser builds a `MathPrimary` of two or more math items for `x[5]^2`, and the checker reassociates it (`Operators.scala`, `checkExprOperators`, case `SMathPrimary`). Where every item applied in turn to the front, the reassociation left one application and no element after it; the checker then tried a juxtaposition of that one element, which no declaration takes, and returned the application unchecked, so the compile stopped: 'Result of typechecking still contains intermediate nodes.' The checker now checks that one application at the expected type (`Operators.scala:360-362`). With that, the code generator stopped on the subscript: 'Should not be a subscriptExpr here in codegen!' (`compiler/codegen/CodeGen.java:5729`), because the desugaring before the checker writes every subscript expression as a call of the subscript operator's method (`AssignmentAndSubscriptDesugarer.scala:75-80`) and the reassociation wrote a subscript expression. The reassociation now writes the call as the desugarer does (`Operators.scala:313-321`). The same repair compiles a subscript after a subscript, `g[1][2]`, which stopped the compile with the same message on the base (probe below), and `Maker.f()[5]^2`.
3. **R-1029, a local tuple binding's declared name** (commit 102b1cd1fc). Where only some names of a local tuple binding declare a type and the right side is no tuple expression of as many elements, the checker typed the other names from the r
~~~~

## [S15] explorations/compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md:17-22, 2443 bytes.

~~~~
## What changed and why

1. **The subscript (R-1, fork W1).** A primary whose math items are a subscript and then a superscript, another subscript or an expression, as `m[3,7]^2`, `g[3][7]` or `x[5]k`, applies each item in turn to the element before it (`Evaluator.java:1191-1222`, `stepThree`). For a subscript, `mathItemApplication` calls `evalAndInvokeMethod(front, opString, sub.getExprs(), loc)` (`Evaluator.java:1187`). That helper evaluated its list by `evalInvocationArgs`, which evaluates "the tail of the list, EXCLUDING THE FIRST ELEMENT" (`Evaluator.java:1380-1397`): right for a juxtaposition's list, whose first element is the function, wrong for a subscript's indices. `evalAndInvokeMethod` now evaluates every index with `evalExprListParallel`, as `forSubscriptExpr` does (`Evaluator.java:1037`). Its one caller is `mathItemApplication`: `grep -rn "evalAndInvokeMethod" ProjectFortress/src` prints only `Evaluator.java:1069`, `:1070` and `:1187`. `evalInvocationArgs` is unchanged for its three other callers (`Evaluator.java:1312`, `:1356`, `:1377`), whose lists begin with the function.
2. **The tuple binding (R-1026, fork W2).** Walk's own rewrite, `DesugarerVisitor.forVarDecl`, turns `(first, second) = e` into a temporary `*tuple_<span> = e` and one declaration per name. Each name's initializer was a field reference on `e` itself, so `e` ran once for each name and once more (the temporary). Each name now reads its element from the temporary: `Expr tempRef = (isMember ? new Member() : new Local()).replacement(ExprFactory.makeVarRef(at, temp))` (`DesugarerVisitor.java:872`), where `isMember` is the flag `atTopLevelInsideTraitOrObject` read on entry (`:854`), before the method clears it. At the top level the reference is a variable at the top level's depth, as every top-level name's reference is; inside an object or an object expression it is `$self.*tuple_<span>`, as a reference to a sibling field is. The same member serves a field declared in tuple notation, which ran its right side three times on the base too (below); the objects chapter gives such a field the meaning of a top-level declaration (`objects.tex:295-297`).

Walk's desugarer is walk's alone: its only constructions are `interpreter/env/CUWrapper.java:215` and `:217`, and `explorations/coordinator/map/modules-and-phases.md:349` places it after the shared phase chain, with no counterpart in the compiler. So the compiled path is unchanged.
~~~~

## [S16] explorations/compile-ladder/rung-tuple-binding/REPORT.md, "Decisions"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-tuple-binding/REPORT.md#Decisions'`

explorations/compile-ladder/rung-tuple-binding/REPORT.md:171-179, 2749 bytes, cut at 2500.

~~~~
## Decisions

1. **The right side goes whole into one hidden variable; each name takes its element from it.** Ways not taken: (a) for a right side that is a tuple expression, each name's class evaluates its own element, as the local form does (`CodeGen.java:4436`): each element would then run at the first read of its own name, at different moments, and a right side that is a call would still need the hidden variable, so two mechanisms; (b) a desugaring before the code generator into `t = e; a = t.1 …`: the language has no expression for a tuple's element, and walk's own desugaring of this kind is where its defect is (R-1026). Evidence: fork D1, "the right side is evaluated once"; walk's comment (`DesugarerVisitor.java:858-859`).
2. **The hidden class is named `tuple$<first name>`.** Ways not taken: walk's `WellKnownNames.tempTupleName`, `*tuple_` and the declaration's position, which holds a file path and cannot be a class name; a counter, which would make the name depend on the order of generation. A top-level name is unique in its component and no identifier holds `$`, so the name cannot collide.
3. **A wildcard binds nothing; a binding of wildcards only emits nothing.** Way not taken: a class `<Component>$_`, which two bindings would write twice ('duplicate entry: Wild$tuple$_.class' was the first form's failure). Such a right side is then never evaluated on the compiled path, as an unread single variable's is not.
4. **The checker's repair types the rebuilt tuple; the case stays.** Way not taken: delete the special case and let the general case check the tuple against the tuple of declared types: the special case is the one that gives each untyped name its element's default beside typed names, as `(e: ZZ64, f) = (5, 6.5)`, and that is not this rung's to redo.
5. **The refusal test's `.test` file has the `XXX` prefix and its program a plain name.** Way not taken: a plain `.test` name, which the harness reads as a compile that must succeed (it was red so on the fixed code). The folder's precedent: `XXXCoverageReturnBad.test` over `CoverageReturnBad.fss`.
6. **The three defects met on the way are recorded, not repaired.** Walk is outside this rung's files, and the export check is another declaration of the checker. Each has an `XXX` test and a row.
7. **The compiled path's moment of evaluation is not recorded as a defect.** A top-level variable is initialized at its first read on the compiled path and at load under walk (R-152). The specification asks t
~~~~

## [S17] explorations/compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md, "Decisions"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md#Decisions'`

explorations/compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md:172-180, 3454 bytes, cut at 2500.

~~~~
## Decisions

1. **The subscript's repair in `evalAndInvokeMethod`.** Its one line now evaluates every index with `evalExprListParallel`. Ways not taken: (a) `mathItemApplication` calls `evalExprListParallel` and `invokeMethod` itself, as `forSubscriptExpr` does: the same behaviour, but it leaves `evalAndInvokeMethod` with no caller and still dropping its first argument; (b) `evalInvocationArgs` changed: its three other callers (`Evaluator.java:1312`, `:1356`, `:1377`) pass lists that begin with the function, and the brief allows it only if they keep their behaviour. Evidence: `evalAndInvokeMethod`'s one caller is `Evaluator.java:1187`, and its comment, "Version that evaluates arguments first" (`:1068`), names no dropping.
2. **The indices passed as `forSubscriptExpr` passes them**: every index, each as one argument, with no unpacking of a lone tuple or `()` as `evalInvocationArgs` unpacks a call's one argument (`Evaluator.java:1388-1395`). Way not taken: a helper that evaluates every index and then unpacks so. Evidence: fork W1, "as `forSubscriptExpr` does" (`CLIMB-BATCH-35.md:447`); `Evaluator.java:1037`.
3. **The reference to the temporary built by the desugarer's own rewriters**, `Member` inside a trait or object (an object expression included), `Local` at the top level, chosen by `atTopLevelInsideTraitOrObject` on entry, as `forFnDecl` reads it to tell a method from a function (`DesugarerVisitor.java:792`). Ways not taken: (a) a reference at the default depth, built and measured: the object's field and the object expression stopped with 'undefined variable', where the base ran them; (b) a reference at `Environment.TOP_LEVEL`: the same failure for a field, which lives in the object, not at the top level (`BaseEnv.java:747-748`); (c) the temporary's name registered in the scope's map by `defsToLocals` and `defsToMembers` and resolved by `newName`: two more members edited for the same reference; (d) `BuildEnvironments` binding the names from one cell without the desugaring: a larger change of the loader.
4. **The field's tuple binding repaired with the top level.** The same member desugars both, and the objects chapter gives a field the top-level declaration's meaning (`objects.tex:295-297`). Way not taken: keep the old initializers inside a trait or object, so that a field ran its right side three times while the top level ran it once. No decision on record names the field; fork W2 names the top level.
5. **The tests.** The field form in a test of its o
~~~~

## [S18] explorations/compile-ladder/rung-tuple-binding/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-tuple-binding/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-tuple-binding/REPORT.md:13-24, 2539 bytes, cut at 2500.

~~~~
## What changed and why

**The checker** (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Decls.scala:272-277`). A top-level variable's type is read lazily: `Thunker.primeVariables` gives each name of a declaration a thunk that checks the whole declaration once and takes the name's element out of the right side's type (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Thunker.scala:198-205`). The checker has a case of its own for a binding of several names to a tuple expression of as many elements (`Decls.scala:250`). It checks each element against its name, then builds a new tuple from the checked elements with `ExprFactory.makeTupleExpr`, which gives the tuple no type. So the thunk read no type, for every name. That is where the names' types were lost. A reference to a name without a type returns its expression unchecked and reports nothing (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala:634`): this is R-474's "accepted anywhere" and its block that ends without an error, and the unchecked expression is the intermediate node of R-988's stop. The repair gives the rebuilt tuple the tuple type of its checked elements. The case for any other right side, a call or a variable, already typed its names; it is not changed, and neither is a single binding or a local tuple binding.

**The code generator** (`CodeGen.java:6481-6570`). `forVarDeclPrePass` threw for a left side of more than one name. It now hands such a declaration to `forTupleVarDeclPrePass`:

- the right side becomes the value of one hidden top-level variable of the right side's tuple type, a class `<Component>$tuple$<first name>` made by the same `generateVarDeclInnerClass` that makes every top-level variable's class;
- each name gets its own class, as a top-level variable has, whose initializer reads the hidden variable's field and calls the tuple's typed getter for its element; a mutable name's field holds a `MutableFValue` cell, as a single mutable variable's does;
- `addTopLevelVarBinding` registers each name's binding before any code is generated, as it does for a single variable, so a name is visible to initializers above it and to importing components under the usual class name;
- a wildcard `_` binds nothing and gets no class; the hidden class is named after the first name that is no wildcard, and a binding of wildcards only emits nothing.

`generateVarDeclInnerClass` gained an overload that takes the code that pushes the value; the ol
~~~~

## [S19] explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md, "9. Sentences of the specification that the change makes false"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md#9. Sentences of the specification that the change makes false'`

explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md:189-199, 2112 bytes.

~~~~
## 9. Sentences of the specification that the change makes false

The grep `grep -rn '~1098\|~1266\|~1141\|~1265\|~1143\|~1257' Specification --include=*.tex` prints two lines on the base, both R-1098's, both made false by steps 1 and 2; rung E's entry adds two more. The words that make each true are in `record.md`.

- `Specification/appendices/changes.tex:4091-4096`: "A program compiled against \library\ that calls a declaration with a varargs parameter runs on the compiled path, as one that counts and reads the arguments of such calls does; one that prints a number by \VAR{println} still stops, since the call names the api's declaration of \VAR{println} at \TYP{Number}, which \library\ implements only at \TYP{Any} (row~1098 of the revival's gap ledger)."
- `Specification/appendices/changes.tex:6580-6585`: "... and a program compiled against \library\ that calls a declaration with a varargs parameter runs, except where it prints a number by \VAR{println}, whose call names a declaration that \library\ implements only at a wider parameter type (row~1098);"
- Rung E's entry "A wider declaration that satisfies an exported function", Effect (its branch `origin/wip/rung-walk-evaluator-where`, `changes.tex:4921-4925`): "The cover drops an exported declaration whose covering declaration answers a type wider than its own, as it asks only that the two satisfy the Return Type Rule, so that a component's declaration that answers the wider type satisfies the narrower exported declaration, which the return clause refuses (row~1266)."
- The same, `:4926-4928`: "A compiled call that names an exported declaration that the component meets only by a wider declaration stops at run time with \texttt{NoSuchMethodError}, naming the exported declaration's own method (row~1098)."
- `changes.tex:3068-3071`, "its code generator hands the static arguments that a call writes, by position, to whichever declaration dispatch reaches": step 7 was not made, and it stays true.

No other sentence: a search of the specification for "first by place", "file names" and "NoSuchMethodError" finds none on these rows.
~~~~

## [S20] explorations/compile-ladder/rung-library-selector/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-selector/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-library-selector/REPORT.md:15-57, 6222 bytes, cut at 2500.

~~~~
## What changed and why

**The selector** (fork S1). `ProjectProperties.compiledPathUsesOneLibrary` (`ProjectFortress/src/com/sun/fortress/repository/ProjectProperties.java:283-291`) is true where the property `fortress.library`, or else the environment variable `FORTRESS_LIBRARY`, is `one`, read once when the class loads, as probe Y read it (`probe-y.patch:683-684`). Any other value, or none, is the prelude. `WellKnownNames.compiledPathUsesOneLibrary` (`ProjectFortress/src/com/sun/fortress/compiler/WellKnownNames.java:143-150`) gives it to the compiler. `Shell.useCompilerLibraries()` (`ProjectFortress/src/com/sun/fortress/Shell.java:373-388`) points `WellKnownNames` and `Types` at `FortressLibrary`, `FortressBuiltin` and `AnyType` where it is set, and at the prelude's names where not; the desugaring switches stay the compile command's. Nothing of the code generator follows it (`NamingCzar`, `CodeGen`, `runtimeValues/` unchanged).

The commands that follow it are those that call `useCompilerLibraries()` (`Shell.java:414-502`): `compile`, `link`, `build`, `api`, `compare`, `parse`, `unparse`, `disambiguate`, `desugar`, `grammar`, `typecheck`, `test-coercion`, `help` and the usage message, and `junit`, whose compiles and links go through `subMain`. `fortress run` follows it through the class path script's caches folder only (below). Walk, `test` and `typecheck-old` keep reading the interpreter's library; under the selection they keep their caches in the selection's folder too, since `ProjectProperties.CACHES` is one value for the JVM:

    FORTRESS_LIBRARY=one bin/fortress tests/BooleanOps.fss          (from ProjectFortress/)
    rc=0
    ls ../default_repository/caches-one/interpreter_cache | grep -c BooleanOps
    1

**The caches folder** (fork S2). `ProjectProperties.CACHES` (`ProjectProperties.java:293-302`) is the folder that the property `fortress.caches` or `FORTRESS_CACHES` names; else, under the selection, `${REPOSITORY}/caches-one`; else, as before, the configuration's `${FORTRESS_REPOSITORY}/caches`. `bin/fortress_classpath:25-31` and `bin/run_classpath:25-31` take the same default from `FORTRESS_LIBRARY`. `build.xml` gives the folder the stamp of `cache0` and `cache1`: the property `cacheOne` (`build.xml:44-47`), `cleanCache` (`:367`, `:376`), `checkCaches` (`:531-534`, `:553-558`, `:565`) and the end of `compileAll` (`:863`). `.gitignore:28-29` ignores the folder; without it every build would leave an untracked folder, and a base build whose `gi
~~~~

## [S21] explorations/compile-ladder/rung-first-run-one-library/REPORT.md, "The tests: the failing runs on the base, the passing run"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-first-run-one-library/REPORT.md#The tests: the failing runs on the base, the passing run'`

explorations/compile-ladder/rung-first-run-one-library/REPORT.md:27-73, 4628 bytes, cut at 2500.

~~~~
## The tests: the failing runs on the base, the passing run

The base's code is a1c244be36 (285efad802's code). Each call set up as `build-and-caches.md` says, with `FORTRESS_LIBRARY=one ONE_JVM=1` exported.

Call 1, `explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base14 ProjectFortress/one_library_tests OneLibraryComponents.test`:

    Expected failure: the compiles of FortressBuiltin, FlatString and FortressLibrary red, each with 'java.lang.RuntimeException: Can't generate header for method <m> with jvm desc =Ljava/lang/String; stripped = FortressLibrary$String' (floatToString for FortressBuiltin) and 'File <C>.fss has 1 error.', reported as 'Must satisfy FAIL or fail should not appear in output compile' (R-874); the other eleven compiles OK

    . compile ProjectFortress/one_library_tests/../LibraryBuiltin/FortressBuiltin java.lang.RuntimeException: Can't generate header for method floatToString with jvm desc =Ljava/lang/String; stripped = FortressLibrary$String
    File FortressBuiltin.fss has 1 error.
    1) ProjectFortress/one_library_tests/../LibraryBuiltin/FortressBuiltin(com.sun.fortress.tests.unit_tests.FileTests$CommandTest)junit.framework.AssertionFailedError: Must satisfy FAIL or fail should not appear in output compile
    Tests run: 14,  Failures: 3,  Errors: 0

FortressLibrary and FlatString failed alike, each naming `floatToString`.

Call 2, `junit.sh basehello ProjectFortress/one_library_tests OneLibraryRunHello.test`:

    Expected failure: OneLibraryRunHello's compile OK, its run red: 'Exception in thread "main" java.lang.NoClassDefFoundError: fortress/FortressLibrary$String' and 'Failed to satisfy run_out_contains; expected Hello, one library' (R-1062)

    . compile ProjectFortress/one_library_tests/OneLibraryRunHello  OK (time = 1420ms)
    . run ProjectFortress/one_library_tests/OneLibraryRunHello (215ms) Exception in thread "main" java.lang.NoClassDefFoundError: fortress/FortressLibrary$String
    Failed to satisfy run_out_contains; expected
    Hello, one library

Call 3, the three run tests promoted for the run (renamed without `XXX`, checks the walk's output) and the catch test, `junit.sh baseruns ... OneLibraryHalf.test OneLibraryRunHalf.test OneLibraryVarargsCount.test OneLibraryRunVarargs.test OneLibraryConditionalReduction.test OneLibraryRunConditionalReduction.test OneLibraryCatchOverflow.test`:

    Expected failure: the four compiles OK; the four runs (OneLibraryRunHalf, OneLibraryRunVarargs, OneLibraryRu
~~~~

## [S22] explorations/compile-ladder/plan-31/probes/probe-y.md, "2. How the library is selected"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-31/probes/probe-y.md#2. How the library is selected'`

explorations/compile-ladder/plan-31/probes/probe-y.md:50-78, 4757 bytes, cut at 2500.

~~~~
## 2. How the library is selected

One variable, `FORTRESS_LIBRARY`. Unset, everything is as today. With `FORTRESS_LIBRARY=one`:

- **At the compile.** `WellKnownNames.compiledPathUsesOneLibrary` (`ProjectFortress/src/com/sun/fortress/compiler/WellKnownNames.java`) reads the variable once for the JVM (or `-Dfortress.library=one`). `Shell.useCompilerLibraries()` (`Shell.java`), which every compiled-path command calls, points `WellKnownNames` and `Types` at the one library's names where it is set, and at the prelude's where not.
- **At the run.** `bin/fortress_classpath` puts `ProjectFortress/build-one`, the second set's classes, before `ProjectFortress/build`. `bin/run_classpath` builds on that script, so the run's JVM finds the second set's `FZZ32` first. The compile's JVM gets the same class path.
- **The caches.** A caches folder holds one library's jars and the programs compiled against it, so the one library has its own: `default_repository/caches-one`, named by hand in `FORTRESS_CACHES`.

One JVM serves one library: `NamingCzar`'s tables are filled once, when the class loads, as on the base (`NamingCzar.fortLib`). The harness fits this: its `run` step is a process of its own that inherits the environment, so a test track against the one library is the same harness started with the three settings.

### What had to follow the selection

| what | file | how it follows |
|---|---|---|
| the names of the default library | `Shell.java`, `WellKnownNames.java` | by the variable |
| the thirteen value classes, with `FValue`, `MutableFValue`, `Utility` and `FException` | `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/`; second set in `ProjectFortress/build-one` | two sets of classes under the same names, the class path chooses |
| the stores' carriers `FJavaArrayStore`, `FJavaRR64ArrayStore`; the stubs `fortress/FortressLibrary.java`, `FortressBuiltin.java`, `FlatStringC.java` | `ProjectFortress/src-one/` | in the second set only |
| the helpers' 99 raise strings, and the six of `FortressBufferedReader` and `FortressBufferedWriter` | `runtimeValues/LibraryNames.java`, one copy in each set; `Utility.java` calls it | the strings stay the prelude's; the second set's copy maps them |
| the compile's table of carried types (the rehearsal's 15 rows) | `compiler/NamingCzar.java` | entered only where the one library is selected, since each row also enters the type's bare name (`NamingCzar.b`), and a test's own `Float` or `Char` would be taken for a carrie
~~~~

## [S23] explorations/compile-ladder/rung-varargs/REPORT.md, "The convention as built"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-varargs/REPORT.md#The convention as built'`

explorations/compile-ladder/rung-varargs/REPORT.md:22-57, 4460 bytes, cut at 2500.

~~~~
## The convention as built

- **The JVM parameters of a varargs declaration**: its plain parameters, then one parameter of the descriptor of `ImmutableArray[\T, ZZ32\]` of the library in use. From `javap -c -p` on `one_library_tests/OneLibraryVarargsCount`'s jar:

      public static fortress.FortressLibrary$ZZ32 count(fortress.FortressLibrary$\=ImmutableArray?fortress\|FortressLibrary\%ZZ32,fortress\|FortressLibrary\%ZZ32?);

  A trait's method has the same parameter in its interface, its default body and its forwarders (`OneLibraryVarargsMethod$Tagger`, `$Tagger$DefaultTraitMethods`):

      public abstract fortress.FortressLibrary$ZZ32 tag(fortress.FortressLibrary$String, fortress.FortressLibrary$\=ImmutableArray?fortress\|FortressLibrary\%ZZ32,fortress\|FortressLibrary\%ZZ32?);
      public static fortress.FortressLibrary$ZZ32 tag(OneLibraryVarargsMethod$Tagger, fortress.FortressLibrary$String, fortress.FortressLibrary$\=ImmutableArray?...);

- **Where the array is made**: at the call, where the name has no other declaration of the call's number of arguments; in the dispatch method's branch for the varargs declaration, where it has one.
- **How a call of each arity reaches the varargs declaration** (`one_library_tests/OneLibraryVarargsOverloaded`, `check(Boolean)`, `check(Boolean, String)`, `check(Any, Any, Any...)`, and the library's `assert` of the same three shapes): `check(z, z)` calls the dispatch method `check(Any;Any)`, which tests `FBoolean` and `String` and otherwise makes an empty array and calls `check(Any;Any;ImmutableArray)`; `check(z, z, "a")` and `check(z, z, "a", z)` make arrays of one and two and call `check(Any;Any;ImmutableArray)`; `check(b, "m")` calls `check(FBoolean;String)`. The library's `assert(z, z)` calls `FortressLibrary.assert(Any;Any)`, the dispatch method that `FortressLibrary` writes at two arguments; `assert(z, z, "a")` makes its array at the call. From the same `javap`:

      static check(fortress.AnyType$Any, fortress.AnyType$Any): instanceof FBoolean ... invokestatic check:(LFBoolean;Lfortress/FortressLibrary$String;) ... invokeinterface "\=Arrow??,...ImmutableArray1?fortress\|AnyType\%Any,0,0??".apply ... invokestatic check:(Lfortress/AnyType$Any;Lfortress/AnyType$Any;Lfortress/FortressLibrary$\=ImmutableArray?...;)
      251: invokestatic  #201  // Method fortress/FortressLibrary.assert:(Lfortress/AnyType$Any;Lfortress/AnyType$Any;)Lcom/sun/fortress/compiler/runtimeValues/FVoid;
      296: invokestatic  #229  // M
~~~~

## [S24] explorations/compile-ladder/rung-first-run-one-library/REPORT.md, "The run tests (a point to report)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-first-run-one-library/REPORT.md#The run tests (a point to report)'`

explorations/compile-ladder/rung-first-run-one-library/REPORT.md:81-91, 1994 bytes.

~~~~
## The run tests (a point to report)

- **Hello**, `OneLibraryRunHello.test`: new, failing on the base and passing after, with the verifier on: 'Hello, one library'.
- **The helpers' raises**, `OneLibraryCatchHelperRaises.test`: new; passes: `IntegerOverflow` from `ZZ32`'s `+` and `FileNotFoundException` from `makeJavaBufferedReader` are caught.
- **Varargs**, `XXXOneLibraryRunVarargs.test`: still an expected failure, its check now `run_out_contains=REACHED`: the class of the arguments' array does not load, 'ClassFormatError: Duplicate method name "copy" ... in class file fortress/FortressLibrary$\=ImmutableArray1?...FZZ32,0,1?$DefaultTraitMethods' (R-1091, rewritten to hold `ImmutableArray1`'s `copy`); with the verifier off it dies at R-994, `|xs|`.
- **The conditional reduction**, `XXXOneLibraryRunConditionalReduction.test`: still an expected failure after REACHED: 'ClassFormatError: Duplicate method name "narrowToRange"' in `RangeInternals$FullScalarRange$DefaultTraitMethods` (1099); with the verifier off, R-994.
- **The half**, `XXXOneLibraryRunHalf.test`: still an expected failure after REACHED: `println(q)` at a `QQ` names `FortressLibrary.println(fortress.FortressLibrary$Number)`, which the component lacks, 'NoSuchMethodError' (1098).

Each of the three was renamed without `XXX` before the edit and seen failing on the base (call 3), then, failing at these walls after the edit, given back its name (fork C6). Their programs did not change.

The varargs indices and the numerals (item 601): with the carried rows, the one library's `ZZ32` is `FZZ32` in every descriptor, so `FZZ32.make` at `CodeGen.java:8014-8015`, `:4676-4677` and `:4717-4718` agrees with the array's `init`; with the verifier off, a scratch program `first(xs: ZZ32...) = xs[0]`, `third(...) = xs[2]` printed 7 and 9 for `(7, 8, 9)` (`bin/fortress run VarargsFirst`, `FORTRESS_LIBRARY=one`, `-XX:-BytecodeVerificationRemote`); with it on, R-1091. No edit of `CodeGen.java`, so no shadow patch run.
~~~~

## [S25] explorations/compile-ladder/rung-checker-most-specific/REPORT.md, "What changed and why"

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

## [S26] explorations/compile-ladder/rung-checker-ties-imports/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-ties-imports/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-ties-imports/REPORT.md:11-25, 4692 bytes, cut at 2500.

~~~~
## What changed and why

**R-1136, a tie among the unit's own declarations.** The head of a call's resolution kept the first candidate by place for a tie whose candidates were all the unit's own (`top.forall(ofThisUnit)`), leaving the tie to the overloading check, which accepts two generic declarations at excluding bounds. The clause and `ofThisUnit` go (f525b98dc); the clauses for P-60's tie (`tieType`), for a candidate without a declaration and for duplicates stay. Such a tie now reaches 'Ambiguous call', as through an api. `GenericTieInUnitFirstByPlace` became the refusal's test: `compiler_tests/GenericTieInUnitAmbiguous.fss` with two of its pairs and their `g`s, driven by `XXXGenericTieInUnitAmbiguous.test` (`compile_err_contains=Ambiguous call to function f1`), renamed with `git mv`.

The branch had also kept a tie that an override decides. ant testQuick on 2036c734d failed one test of 1902, `compiler_tests/XXXOverrideOverStaticParameterCompiled`: `g(B[\ZZ32\], 17)`, where the generic object `B[\T\]` overrides `A[\T\]`'s `g(self, other: T)` with `override g(self, other: Any)`, was refused 'Ambiguous call to function g ... (A[\T\], T)->String; (B[\T\], Any)->String.' instead of reaching its code-generator wall. The object does not inherit the overridden declaration (traits.tex, "Method Declarations"), so a rule decides the call. d8df33331 adds the clause: of a tie that the other clauses leave, a declaration that another of the tie overrides (the modifier `override`, a declaring type below, `self` at the same position, read from the candidate's index entry, or for a call of a functional method from the trait that its arrow's `self` names, by the declaration's span) gives way, and the one left decides (`Functionals.scala:1037-1092`, `:1279` at d8df33331). It applies only after every other clause, so no call that resolved before resolves otherwise.

**R-1145, the error reported.** `callType`, which judges an attempt's type against the call's context, took the first most specific candidate by place. With `f[\T\](x: T): T` written first, the attempt without the context kept `f[\T\]`'s `Box[\ZZ32\]`, the resolution then took the decided `f[\U\]`, and the binding failed, 'Right-hand side has type ZZ32', so the checker never reached the overloading check. `callType` now takes the decided declaration, by the same `decide` that the resolution reads (`Functionals.scala:1017-1034`, `:1094-1103` at d8df33331; 3de78a011): the attempt with the context keeps `f[\T\]`,
~~~~

## [S27] explorations/compile-ladder/rung-checker-ties-imports/SKEPTIC.md, "The fixes"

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

## [S28] explorations/compile-ladder/climb-batch-38/REPAIR-review.md, "What changed and why"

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

## [S29] explorations/reviews/batch-38-review.md, "Part 1. Conformance"

`facts-extract.sh 'doc:explorations/reviews/batch-38-review.md#Part 1. Conformance'`

explorations/reviews/batch-38-review.md:295-322, 7302 bytes, cut at 2500.

~~~~
## Part 1. Conformance

No departure from a decision of the curator's landed. P-181's rule holds on the compiled path: every tie that no rule decides among a unit's own declarations is a static error. One departure from a record default, fork K1's "the error reported ... that rule's refusal", landed in the merged tree, was caught by the review and repaired in its main shape; a second shape of it stays, unrecorded (finding 1). **One finding bears on an entry he is to decide, judge-review.1; none changes a decision he has made.**

**Finding 1, the one that bears on judge-review.1: a fourth revival test was fitted to the code, and the masking it hides has no row.** Rung K's skeptic's fix `c397e67ba` made a tie at excluding types 'Ambiguous call', by P-181. In `compiler_tests/XXXOverrideReturnTypeNotSubtype.fss`, object `B`'s `override f(self, other: Number): ZZ32` beside trait `A`'s `f(self, other: ZZ32): String` is a set that the overloading check refuses, 'the return type of the overriding declaration ... should be a subtype of the' (`OverloadingChecker.scala:806`). Its call `f(B, 17)` is a tie that P-60's clause types by the intersection `String & ZZ32`, a type with no value; `println` of it is then 'Ambiguous call to function println ... BottomType', a type-check error that stops the checker before the overloading check, so the set's refusal is not reported (K's SKEPTIC.md, "The fixes": 'Tests run: 1904, Failures: 1' on `1832b87e2`) (h). The skeptic respelled the line to `r: String = f(B, 17)` and `println(r)` (`4e874efb3`), the move that the judge ruled wrong for rung K's decision 2, "fitted the tests to the code" (`JUDGE-review.md`, "Rung K was wrong"). The review passed it as a part of the fix; the judge's ruling and the repair named only decision 2's three tests (h). The repair holds only a tie among the unit's own declarations (`Functionals.scala:1291`), and `println`'s declarations are the library's, so `StaticChecker` still adds that error and returns before the overloading check (`StaticChecker.java:257-261`, `:282-287`) (c). So, read in the code and from the skeptic's run, not run here: the program as first written still reports `println`'s ambiguity in place of the override's refusal. R-1286 does not hold it: its other error is unrelated to the tie, and the repair's report reads of it "so the tie's error masks nothing there" (`REPAIR-review.md`, "The points that hold the push"); here the other error comes from the tie's own type (h, i). It is th
~~~~

## [S30] explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md, "2. L.worker.1 (R-744)"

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

## [S31] explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md, "Step 7 on the rung's list"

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

## [S32] explorations/compile-ladder/plan-31/probes/switch-rehearsal.md, "2. The walls, in the order met"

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

## [S33] explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md:24-40, 7990 bytes, cut at 2500.

~~~~
## 1. What changed and why

**Step 1, the strike (P-182).** `Library/FortressLibrary.fsi` loses `print`, `println` and `errorPrintln` at `Number` and at `Boolean`, six lines (base `:2737-2742`); nothing else of the library changes. A compiled print of a number or a boolean now names `println(Any)`, which the component implements (`Library/FortressLibrary.fss:4816`). `one_library_tests/XXXOneLibraryRunHalf.test` is promoted to `OneLibraryRunHalf.test`, its key `run_out_contains=1/2`, what walk prints for `println(q)` at `q: QQ = 1/2`; `XXXOneLibraryRunVarargs.test`, run once after the strike, passed ('Did not see expected failure', printing 4, 2, 2 and 0, as walk does) and is promoted to `OneLibraryRunVarargs.test`, its key `run_out_contains=REACHED\n4\n2\n2\n0`.

**Step 2, R-1098: a call of an api declaration that the cover drops.** The cover moves out of `uncoveredDeclarations` into helpers of the object `ExportChecker` (`ExportChecker.scala:613-672`): `coveredBy` (`:625`), `uncoveredIn` (`:642`) and the public `uncoveredAbove(ta, fns, d)` (`:656`), which answers, where the cover drops the declared function `d` of an api's functions of one name, the uncovered declared function that covers `d`, the most specific and first by place among several, else null. The export check reads `uncoveredIn` through `uncoveredDeclarations`; the code generator reads `uncoveredAbove`, so the two cannot drift. In the code generator (`CodeGen.java:1861-1949`): `callStaticSingleOrOverloaded` asks `coveredApiCallTarget(x)` (`:1894`), which, for a call without static arguments that names one api declaration, asks `apiDeclarationAbove(api, d)` (`:1920`, memoised per declaration); where it answers `w`, the call is `INVOKESTATIC` at `w`'s descriptor (`NamingCzar.jvmSignatureFor(w, api)`) and its result is cast to the call's range where the two return descriptors differ, as `forwardToPrincipal` casts. The checker's choice and the call's type stay `d`'s. The arms of a caller's overload method name through the same helper: `OverloadSet.CallTargets` (`OverloadSet.java:2800`), set on the caller's `AmongApis` by `for_RewriteFnOverloadDecl` (`CodeGen.java:9021`) and shared by its subsets (`OverloadSet.java:2900`); `AmongApis.invokeParticularMethod` (`:2820-2860`) calls `w`'s method at `w`'s descriptor and casts back to the arm's return type (`NamingCzar.jvmBoxedTypeName`). No forwarder method is built. Not reached (`plainForCover`, `CodeGen.java:1938`): a functional method, a generic decl
~~~~

## [S34] explorations/compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md, "The fixes"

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

## [S35] Specification/basic/traits.tex, "Value Traits"

`facts-extract.sh 'doc:Specification/basic/traits.tex#Value Traits'`

Specification/basic/traits.tex:949-966, 707 bytes.

~~~~
\section{Value Traits}
\seclabel{value-traits}

\begin{Grammar}
\emph{TraitMod} &::=& \KWD{value}\\
\end{Grammar}


If a trait declaration has the modifier \KWD{value}, all subtraits
of that trait must also have the modifier \KWD{value}, and all objects
extending that trait are required to be value objects (described in
\secref{value-objects}).
If a field declaration of a value trait has the modifier \KWD{settable},
the return type of its implicit setter method is the value trait type.
If a value trait has an explicit setter method, the setter must be an
abstract method and its return type must be the value trait type.
See \secref{value-objects} for a discussion of updating fields of value
objects.
~~~~

## [S36] explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md, "1. What changed and why"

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

## [S37] explorations/compile-ladder/rung-walk-evaluator-where/SKEPTIC.md, "4. My programs, old code against new"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-evaluator-where/SKEPTIC.md#4. My programs, old code against new'`

explorations/compile-ladder/rung-walk-evaluator-where/SKEPTIC.md:29-62, 5722 bytes, cut at 2500.

~~~~
## 4. My programs, old code against new

Under walk, each with the rung's build and with the old code; values as printed.

| program | old (base) | new (rung) |
|---|---|---|
| `V[1]^2!` and `(V[0]^2!) + 1`, `object V` with `opr [i: ZZ32]: ZZ32 = i + 5`, `opr (x: ZZ32)!` adding 1000 | 'Syntax Error: an exponentiation should not be immediately followed by a postfix operator.' | `1036`, `1026`; compiled (old code, `compile` then `run`): `1036`, `1026` |
| `a[0]^2^3`, `a[0]^2[1]` | 'Syntax Error: an exponentiation should not be immediately followed by a subscripting or an exponentiation.' | the same |
| local `lt: (ZZ32[2], ZZ32) = ([10 20], 30)` | 'RHS expression type ((ZZ32,ZZ32),ZZ32) is not assignable to LHS type (Array1[\ZZ32,0,2\],ZZ32)' | `local 60` |
| `var u: (ZZ32[2], ZZ32) = ([1 2], 3)` then `u := ([7 8], 9)` | 'Type mismatch binding ((1,2),3) ... to u' | `var 6`, `assigned 24` |
| `g(p: (ZZ32[2], ZZ32))` called `g(([1 2], 3))` | 'Closure/Constructor for g param 1 ... got arg ((1,2),3)' | `param 6` |
| `object O(t: (ZZ32[2], ZZ32))`, `O(([1 2], 3))` | 'Closure/Constructor for O param 1 ...' | `field 6` |
| `(RR64[2], ZZ32) = ([1 2], 3)`; `((ZZ32[2], ZZ32), ZZ32)`; `(ZZ32[2,2], ZZ32) = ([1 2; 3 4], 5)`; a local `var` | 'Type mismatch binding' or 'not assignable' | `3.0`; `10`; `10`; `15` |
| `(ZZ32[3], ZZ32) = ([1 2], 3)`; `(ZZ32[2], ZZ32) = ([1.5 2.5], 3)` | 'Type mismatch binding ((1,2),3) ...'; '... ((1.5,2.5),3) ...' | 'Type mismatch binding (__DefaultVector[\ZZ32,2\],3) ...'; unchanged |
| `f[\T, U\](x: T, y: U) where { T extends A, U extends B }` at `(Ob, Ob)` | `1` | 'Ob must subtype A'; compiled: 'is not applicable to an argument of type (Ob, Ob)' |
| `f[\T, U\](x: T, y: U) where { T extends Box[\U\] }` at `(BoxZ, "s")`, `BoxZ extends Box[\ZZ32\]`; at `(BoxZ, 3)` | `1`; `1` | 'BoxZ must subtype Box[\String\]'; `1` |
| `tf[\T\](x: T) where { T extends Object }` at `(1, 2)` | `1` | '(ZZ32,ZZ32) must subtype Object' |
| dotted `Holder.m(Ob)`, `m[\T\](x: T): ZZ32 where { T extends A }`; the same in a generic object | `1`; `1` | `1`; `1` (R-1313) |
| functional `g(Ot, Ob)`, `g[\X\](self, x: X): ZZ32 where { X extends A }` in `trait Tg`, and in `trait Tg[\S\]` | `1`; `1` | 'Failed to find any matching overload, args = (Ot,Ob)'; the same. Met, `g(Ot, Oa)`: `1` on both |
| `f[\T\](x: T) where { T extends A } = 1` beside `f(x: B) = 2`, `A`, `B` unrelated traits | `A 1`, `B 2` | refused at load, '... fails the Meet Rule: neither is found to be more sp
~~~~

## [S38] SKEPTIC.md, "4. My programs, old code against new"

`facts-extract.sh 'doc:SKEPTIC.md#4. My programs, old code against new'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 341 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#4. My programs, old code against new        NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#4. My programs, old code against new -> no such file: SKEPTIC.md

fact
