<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that dc5a8bd2c..7241b7a7a added, changed or removed (the batch 38b, landed at 342b01da6, and the landing's own steps to 7241b7a7a), written by evidence.py. -->

# The entries that the range changed

- The batch, dc5a8bd2c..342b01da6: 22 entries: F-53, F-71, F-80, F-88, F-225, F-240, F-242, F-268, F-342, F-380, F-394, F-396, F-400, F-405, F-408, F-417, F-429, F-433, F-439, F-440, F-441, F-442
- After the landing, 342b01da6..7241b7a7a: 0 entries
- Now over 600 characters: 22 of 22: F-53, F-71, F-80, F-88, F-225, F-240, F-242, F-268, F-342, F-380, F-394, F-396, F-400, F-405, F-408, F-417, F-429, F-433, F-439, F-440, F-441, F-442

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-53, changed

- Size: at the base 1938 characters; at the landing 1940 characters; now 1940 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 38's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334: the checker's new order, which closed the crash in `Char`). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 38's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

Now:

- F-53 **At the last landed gate, climb batch 38b's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334: the checker's new order, which closed the crash in `Char`). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 38b's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-08 02:49Z · rewritten · by climb batch 38b commit stage: climb batch 38b's gate: compile-ladder/climb-batch-38b/gate/distance.txt line 2 (#total 0), line 12 (#crash none) and line 1 (14 components); compile-ladder/climb-batch-38b/gate/checker-count.txt line 16 (#total 0) and line 18 (#crash none)

## F-71, changed

- Size: at the base 976 characters; at the landing 1206 characters; now 1206 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-71 **Of the `typecase` forms that give a variable a clause's type, the shorthand `typecase x of T`, the binding form `typecase x = e of` and the clause-binding form `typecase e of y: T`, only the clause-binding form gives it on both paths.** So write the clause-binding form, as the library does (F-134, the compiled clause's bound name): its `cast` writes `typecase x of x':T => x' ... end`. In the shorthand form the compiled checker does not narrow `x`: it refuses a clause that uses `x` as a `T`, and such a clause runs under walk only (R-460); a clause that does not, as in the library's `instanceOf`, passes. Neither path accepts the binding form, which parses as the equality `x = e` (R-1209, contested). Only the specification's grammar has it, under the team's note that the section awaits the pattern-matching proposal (`typecase.tex`, "Typecase Expressions"). No test gates either refusal. Detail: `compile-ladder/rung-exclusion-remainder/REPORT.md` section 15.

Now:

- F-71 **Of the `typecase` forms that give a variable a clause's type, the shorthand `typecase x of T`, the binding form `typecase x = e of` and the clause-binding form `typecase e of y: T`, the clause-binding form gives it on both paths, and the shorthand gives it on both only at a clause whose type is strictly below the variable's.** So write the clause-binding form, as the library does (F-134, the compiled clause's bound name): its `cast` writes `typecase x of x':T => x' ... end`. In the shorthand form the compiled checker narrows `x` at a clause whose type, not a pattern, is strictly below `x`'s, at that type (F-440); at a clause whose meet with `x`'s type is an intersection it keeps `x`'s own type and refuses a clause that uses `x` as a `T`, which walk runs (R-1294); a clause that does not, as in the library's `instanceOf`, passes. Neither path accepts the binding form, which parses as the equality `x = e` (R-1209, contested). Only the specification's grammar has it, under the team's note that the section awaits the pattern-matching proposal (`typecase.tex`, "Typecase Expressions"). No test gates either refusal. Detail: `compile-ladder/rung-exclusion-remainder/REPORT.md` section 15.

History blocks of the range:

- Written by the gather: 2026-12-08 01:24Z · rewritten · from `explorations/compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why" · by climb batch 38b gather: rung T's fix of rows 1128 and 460 makes the shorthand narrow at a clause below the variable's type, a sentence its record did not list (cites [S1])

Report sections that the entry cites: [S2] `typecase.tex`, "Typecase Expressions".

## F-80, changed

- Size: at the base 1153 characters; at the landing 1127 characters; now 1127 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-80 **The compiled checker judges two functional methods of one name, abstract declarations included, by the Meet Rule for Functional Methods in each type that provides both.** Such a type must provide their meet, compared without the `self` parameter. F-88 says what a type provides. The No Duplicates Rule refuses an abstract functional method beside a concrete one in the same trait with the same parameter types (F-223). Unchecked: a pair that only an object expression provides (R-570). It checks every operator, symbolic ones included (F-281). The checker's overloading memo keys a verdict on the context's signatures and on whether the pair is of dotted methods (F-43), so a pair accepted at the top level is not reused unchecked in a trait that provides it. Gated by `compiler_tests/FunctionalMethodMeet*`, and by the refusals that the specification asks for, `XXXFunctionalMethodMeetAbstractSibling`, `XXXNoDuplicatesRuleAbstract` and, for an operator, `XXXFunctionalMethodMeetOperatorChecker`. Detail: `compile-ladder/rung-overloading-checker/REPORT.md` sections 5 and 7; `compile-ladder/rung-checker-abstract-callsite/REPORT.md` section 1.

Now:

- F-80 **The compiled checker judges two functional methods of one name, abstract declarations included, by the Meet Rule for Functional Methods in each type that provides both.** Such a type must provide their meet, compared without the `self` parameter. F-88 says what a type provides. The No Duplicates Rule refuses an abstract functional method beside a concrete one in the same trait with the same parameter types (F-223). An object expression is such a type too. It checks every operator, symbolic ones included (F-281). The checker's overloading memo keys a verdict on the context's signatures and on whether the pair is of dotted methods (F-43), so a pair accepted at the top level is not reused unchecked in a trait that provides it. Gated by `compiler_tests/FunctionalMethodMeet*`, and by the refusals that the specification asks for, `XXXFunctionalMethodMeetAbstractSibling`, `XXXNoDuplicatesRuleAbstract` and, for an operator, `XXXFunctionalMethodMeetOperatorChecker`. Detail: `compile-ladder/rung-overloading-checker/REPORT.md` sections 5 and 7; `compile-ladder/rung-checker-abstract-callsite/REPORT.md` section 1.

History blocks of the range:

- Written by the gather: 2026-12-08 01:18Z · rewritten · from `explorations/compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why" · by climb batch 38b gather: rung O closes row 570 (cites [S3])

## F-88, changed

- Size: at the base 1424 characters; at the landing 1537 characters; now 1537 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-88 **The compiled checker reads what a trait or object provides, and what an `override` overrides, by the traits chapter's inheritance.** A type provides its own methods and its immediate supertypes', less those that an own declaration overrides or repeats in its parameter types. So an object below a trait that redeclares an inherited method abstract must define it. The checker checks an overriding declaration's return type against the one that it overrides. It refuses an `override` that overrides no inherited declaration by `STypesUtil.providedAndOverridden`, and so one at an inherited declaration's own parameter types, which overrides nothing, as the traits chapter does and as walk does (F-147): 'Invalid override of f in object B: ... has the modifier override and does not override any inherited declaration.' (`scala_src/typechecker/OverloadingChecker.scala`). It refuses an `override` that overrides an inherited declaration only once a conditional extension's `where` clause bounds its parameter, which walk runs (R-1107), and it does not check an `override` in an object expression (R-1108). The code generator compiles `override` by the same reading (F-400). Gated by `compiler_tests/Override*` and `XXXOverrideNothingCompiled`. Detail: `compile-ladder/rung-checker-overloading/REPORT.md` section 1; for the `override` refusal, `compile-ladder/rung-override-compiled/REPORT.md`, "What changed and why".

Now:

- F-88 **The compiled checker reads what a trait or object provides, and what an `override` overrides, by the traits chapter's inheritance.** A type provides its own methods and its immediate supertypes', less those that an own declaration overrides or repeats in its parameter types. So an object below a trait that redeclares an inherited method abstract must define it. The checker checks an overriding declaration's return type against the one that it overrides. It refuses an `override` that overrides no inherited declaration by `STypesUtil.providedAndOverridden`, and so one at an inherited declaration's own parameter types, which overrides nothing, as the traits chapter does and as walk does (F-147): 'Invalid override of f in object B: ... has the modifier override and does not override any inherited declaration.' (`scala_src/typechecker/OverloadingChecker.scala`). It reads a declaration inherited through a conditional extension under the extension's `where` clause, so an `override` that overrides it only by the clause's bound overrides it, and it checks an object expression's `override`s as a named object's. A method declared beside such a declaration is still overload-checked without the bound (R-1302). The code generator compiles `override` by the same reading (F-400). Gated by `compiler_tests/Override*` and `XXXOverrideNothingCompiled`. Detail: `compile-ladder/rung-checker-overloading/REPORT.md` section 1; for the `override` refusal, `compile-ladder/rung-override-compiled/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-08 01:18Z · rewritten · from `explorations/compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why" · by climb batch 38b gather: rung O closes rows 1107 and 1108; row 1302 opened (cites [S3])

Report sections that the entry cites: [S4] `compile-ladder/rung-override-compiled/REPORT.md`, "What changed and why".

## F-225, changed

- Size: at the base 2916 characters; at the landing 2761 characters; now 2761 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-225 **In a self-typed trait, the compiled checker types `self` in the method bodies as the trait met with the implementing type, read from the trait's F-bound.** A self-typed trait is a trait `C[\X\]` whose parameter `X` extends `C[\X\]`; where it has no `comprises` clause, or one that lists only `...`, `self` in its bodies is `C[\X\] & X`. It builds P-146. The methods' signatures keep `self` at the plain trait type `C[\X\]`, except in the overloading check's exclusion test (F-277) and in the Return Type check of a dotted method redeclared below the trait, a departure from P-146 and P-157 (R-1094). That check refuses an object's dotted method that redeclares the trait's method at the same parameter types with a narrower return type, while a getter so redeclared reads the plain type and compiles (F-394). The checker refuses an extender at another type: `object Bad extends Integral[\ZZ32\]` is refused, since `Bad` is not a `ZZ32`. It also accepts, as an extender of a self-typed trait, a trait whose own parameter is bounded by that trait and which extends it at that parameter, as the team's `Containment` mixins do, a default of the coordinator's that the curator has not decided (`compile-ladder/rung-self-type/REPORT.md` section 7). In a trait whose `comprises` clause lists types, `self` in the bodies is instead the trait met with the union of those types, and, as in a self-typed trait, the signatures keep `self` at the plain trait type and the exclusion test reads the meet: P-146 names the self-typed traits only, and this reading is a default of a batch's plan, which the curator has not decided (fork K1 of `coordinator/CLIMB-BATCH-36.md`, section 3). A comprised object's functional method at a narrower return type than its trait's type checks, since the signatures read `self` at the trait (F-408). The rule accepts every self-typed body of the library but `Integral`'s `numerator`, which each integer type declares instead (P-146). Walk has no such rule and loads what the checker refuses. F-377 gives the casts by which a compiled body that returns `self` runs, and F-385 how a default body that calls a method on a value of the self-type parameter runs. The compiler's prelude writes the self type instead as `comprises T` on `StandardTotalOrder` and `Equality` (`Library/CompilerAlgebra.fsi`). That spelling does not bind the one library: Naden's last text suggests that the self-type idiom be a separate construct, used only in bounds and not as a first-class type (`Papers/Types/journal/justificationOfRTR.tex`, "Exception for selfless types"), and Steele's message on `655e65d53` gives the self type as the trait met with the `comprises` clause, which this rule reads from the F-bound. Gated by `compiler_tests/SelfType*` and `XXXSelfType*`. Detail: `compile-ladder/rung-self-type/REPORT.md` sections 1, 2, 4 and 7; `compile-ladder/rung-self-type-exclusion/REPORT.md` section 1.

Now:

- F-225 **In a self-typed trait, the compiled checker types `self` in the method bodies as the trait met with the implementing type, read from the trait's F-bound.** A self-typed trait is a trait `C[\X\]` whose parameter `X` extends `C[\X\]`; where it has no `comprises` clause, or one that lists only `...`, `self` in its bodies is `C[\X\] & X`. It builds P-146. The methods' signatures keep `self` at the plain trait type `C[\X\]`, except in the overloading check's exclusion test (F-277). The Return Type check of a dotted method or getter redeclared below the trait reads each receiver as the type that declares it, so a narrower return type compiles (F-394). The checker refuses an extender at another type: `object Bad extends Integral[\ZZ32\]` is refused, since `Bad` is not a `ZZ32`. It also accepts, as an extender of a self-typed trait, a trait whose own parameter is bounded by that trait and which extends it at that parameter, as the team's `Containment` mixins do, a default of the coordinator's that the curator has not decided (`compile-ladder/rung-self-type/REPORT.md` section 7). In a trait whose `comprises` clause lists types, `self` in the bodies is instead the trait met with the union of those types, and, as in a self-typed trait, the signatures keep `self` at the plain trait type and the exclusion test reads the meet: P-146 names the self-typed traits only, and this reading is a default of a batch's plan, which the curator has not decided (fork K1 of `coordinator/CLIMB-BATCH-36.md`, section 3). A comprised object's functional method at a narrower return type than its trait's type checks, since the signatures read `self` at the trait (F-408). The rule accepts every self-typed body of the library but `Integral`'s `numerator`, which each integer type declares instead (P-146). Walk has no such rule and loads what the checker refuses. F-377 gives the casts by which a compiled body that returns `self` runs, and F-385 how a default body that calls a method on a value of the self-type parameter runs. The compiler's prelude writes the self type instead as `comprises T` on `StandardTotalOrder` and `Equality` (`Library/CompilerAlgebra.fsi`). That spelling does not bind the one library: Naden's last text suggests that the self-type idiom be a separate construct, used only in bounds and not as a first-class type (`Papers/Types/journal/justificationOfRTR.tex`, "Exception for selfless types"), and Steele's message on `655e65d53` gives the self type as the trait met with the `comprises` clause, which this rule reads from the F-bound. Gated by `compiler_tests/SelfType*` and `XXXSelfType*`. Detail: `compile-ladder/rung-self-type/REPORT.md` sections 1, 2, 4 and 7; `compile-ladder/rung-self-type-exclusion/REPORT.md` section 1.

History blocks of the range:

- Written by the gather: 2026-12-08 01:18Z · rewritten · from `explorations/compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why" · by climb batch 38b gather: rung O closes row 1094 (cites [S3])

Report sections that the entry cites: [S5] `Papers/Types/journal/justificationOfRTR.tex`, "Exception for selfless types".

## F-240, changed

- Size: at the base 710 characters; at the landing 711 characters; now 711 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 110 s and its distance stage 169 s at the last landed gate, climb batch 38's.** The count table records no seconds, so its time is read from the file times of the gate's log. The distance table's `#seconds` row gives 169 s, 107 s of them for `FortressLibrary`. The distance stage started at a load of 0.70, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load. Source: the file times of the gate's log, and `compile-ladder/climb-batch-38/gate/distance.txt`. Detail: `reviews/batch-16-review.md`, section 2, for the load.

Now:

- F-240 **The checker's count stage takes about 75 s and its distance stage 190 s at the last landed gate, climb batch 38b's.** The count table records no seconds, so its time is read from the file times of the gate's log. The distance table's `#seconds` row gives 190 s, 123 s of them for `FortressLibrary`. The distance stage started at a load of 0.26, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load. Source: the file times of the gate's log, and `compile-ladder/climb-batch-38b/gate/distance.txt`. Detail: `reviews/batch-16-review.md`, section 2, for the load.

History blocks of the range:

- Written by the commit stage: 2026-12-08 02:49Z · rewritten · by climb batch 38b commit stage: climb batch 38b's gate: compile-ladder/climb-batch-38b/gate/distance.txt line 13 (#seconds 190 FortressLibrary 123) and line 14 (#machine, load at start 0.26); the count stage about 75 s from the file times of the gate's log (checker-count/javac.txt 02:45:04 to run.txt 02:46:19, 75 s), step 7's log written before the stage's start

## F-242, changed

- Size: at the base 1505 characters; at the landing 1698 characters; now 1698 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-242 **`SUM`'s fusion with `MAX` and `MIN` runs through `SumReduction`'s two `distribute` overloads, beside `ActualReduction`'s generic `distribute`.** The fusion pairs are `MaxSumReductionPair` and `MinSumReductionPair`, through which the team's `Generator2` computes the maximum or the minimum of sums in one pass. They hold no site of the distance. A `where` condition on each of the two overloads clears their four unmet bounds. The two overloads answer a pair over `Maybe[\T\]` beside `ActualReduction`'s generic `distribute`, which `SumReduction` inherits; with that one answering `PossibleReductionPair[\K\]`, over its own `K`, they pass the return-type rule (F-75), which clears their two return-type errors. The team's commented text, which answers `PossibleReductionPair[\R\]`, would only move the two errors to the generic. Under walk, the generic `distribute`, which replaced the library's catch-all `distribute(r: Any)`, keeps every fused answer: `GeneratorDeclarations` and microGPT's two quick checks keep their answers, and `MAX` and `MIN` over `SUM` and `SUM` over `PROD` still fuse. The team's spelling `r.distribute[\L1\](q)`, left commented out in `Library/Generator2.fss`, would stop every fused pair under walk (R-744). The fusion stays (P-151). Gated by the distance stage and by `tests/GeneratorDeclarations.fss`, which runs the fusion pairs under walk. Detail: `perf-probes/where-clauses/REPORT.md` A.1 and A.2.1; `perf-probes/generic-distribute/REPORT.md` sections 3, 4 and 5.

Now:

- F-242 **`SUM`'s fusion with `MAX` and `MIN` runs through `SumReduction`'s two `distribute` overloads, beside `ActualReduction`'s generic `distribute`.** The fusion pairs are `MaxSumReductionPair` and `MinSumReductionPair`, through which the team's `Generator2` computes the maximum or the minimum of sums in one pass. They hold no site of the distance. A `where` condition on each of the two overloads clears their four unmet bounds. The two overloads answer a pair over `Maybe[\T\]` beside `ActualReduction`'s generic `distribute`, which `SumReduction` inherits; with that one answering `PossibleReductionPair[\K\]`, over its own `K`, they pass the return-type rule (F-75), which clears their two return-type errors. The team's commented text, which answers `PossibleReductionPair[\R\]`, would only move the two errors to the generic. Under walk, the generic `distribute`, which replaced the library's catch-all `distribute(r: Any)`, keeps every fused answer: `GeneratorDeclarations` and microGPT's two quick checks keep their answers, and `MAX` and `MIN` over `SUM` and `SUM` over `PROD` still fuse. The team's spelling `r.distribute[\L1\](q)`, left commented out in `Library/Generator2.fss`, would run `ActualReduction`'s generic `distribute` at `L1` under walk, the two plain overloads left out, so no pair would fuse (F-433), by reading, from R-744's own form, which prints the generic instance; no run of `Generator2`'s spelling. The fusion stays (P-151). Gated by the distance stage and by `tests/GeneratorDeclarations.fss`, which runs the fusion pairs under walk. Detail: `perf-probes/where-clauses/REPORT.md` A.1 and A.2.1; `perf-probes/generic-distribute/REPORT.md` sections 3, 4 and 5.

History blocks of the range:

- Written by the gather: 2026-12-08 01:11Z · rewritten · from `explorations/compile-ladder/rung-walk-overrides-imports/REPORT.md`, "4. Programs run old against new" · by climb batch 38b gather: rung V closes row 744 (cites [S6])

## F-268, changed

- Size: at the base 1401 characters; at the landing 2102 characters; now 2102 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-268 **The code generator emits `Any` as a static argument in an `extends` clause, alone or as an element of a tuple or an arrow static argument.** It emits `Any` as a `GETSTATIC` of the `ONLY` field of `Any`'s RTTI class (`CodeGen.generateAnyTypeReference`, read in the code), and `Holder[\(Any, ZZ32)\]` and `Holder[\Any -> ZZ32\]` compile and run. Limits: `Bottom`, `Self`, or a type with a dimension or a unit, as such a static argument is refused, read in `CodeGen.generateTypeReference` and not run. The specification lets no program write `Bottom` and has no `Self` type, and dimensions and units are not built (R-26). An array type written as its trait there, as `Array1[\RR64,0,3\]` or `Vector[\RR64,3\]`, compiles and runs with `FORTRESS_LIBRARY=one`; written abbreviated, as `RR64[3]`, the checker refuses the declaration against either library (R-1260). Observed in runs of an object that extends such a trait; no trait that extends one was run. A tuple or arrow element that is itself a tuple or an arrow, `Any` or not, crashes the code generator (R-1158). Tests: `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `ExtendsGenericAtTupleOfAny.test` (a tuple and an arrow), `XXXExtendsGenericAtNestedTuple.test`. Detail: `compile-ladder/rung-codegen-walls/REPORT.md`, "1. What changed, and why"; `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why".

Now:

- F-268 **The code generator emits `Any` as a static argument in an `extends` clause, alone or as an element of a tuple or an arrow static argument.** It emits `Any` as a `GETSTATIC` of the `ONLY` field of `Any`'s RTTI class (`CodeGen.generateAnyTypeReference`, read in the code), and `Holder[\(Any, ZZ32)\]` and `Holder[\Any -> ZZ32\]` compile and run, for a method call and a `typecase` at the instance, which read the class's interfaces (`runtimeSystem/InstantiatingClassloader.java:2427-2429`), not the RTTI that the `extends` clause builds; a generic dispatch that reads that RTTI dies in its `lazyInit`, 'IllegalMonitorStateException', at a tuple or an arrow static argument, observed with `(String, ZZ32)`, `String -> ZZ32` and `((String, ZZ32), ZZ32)`, on the base of climb batch 38b too (R-1300, `compiler_tests/XXXTupleStaticArgDispatchCompiled`). Limits: `Bottom`, `Self`, or a type with a dimension or a unit, as such a static argument is refused, read in `CodeGen.generateTypeReference` and not run. The specification lets no program write `Bottom` and has no `Self` type, and dimensions and units are not built (R-26). An array type written as its trait there, as `Array1[\RR64,0,3\]` or `Vector[\RR64,3\]`, compiles and runs with `FORTRESS_LIBRARY=one`; written abbreviated, as `RR64[3]`, the checker refuses the declaration against either library (R-1260). Observed in runs of an object that extends such a trait; no trait that extends one was run. A tuple or arrow element that is itself a tuple or an arrow is built as the top-level one is, and the object has the type of that instance. Tests: `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `ExtendsGenericAtTupleOfAny.test` (a tuple and an arrow), `ExtendsGenericAtNestedTuple.test`. Detail: `compile-ladder/rung-codegen-walls/REPORT.md`, "1. What changed, and why"; `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why"; `compile-ladder/rung-codegen-fields-verification/REPORT.md`, "What changed and why", and its `SKEPTIC.md`, "Findings and what I did" of the first launch, for the dispatch.

History blocks of the range:

- Written by the gather: 2026-12-08 01:17Z · rewritten · from `explorations/compile-ladder/rung-codegen-fields-verification/REPORT.md`, "What changed and why" · by climb batch 38b gather: rung M closes row 1158; its skeptic's row 1300 (cites [S7])

Report sections that the entry cites: [S8] `compile-ladder/rung-codegen-walls/REPORT.md`, "1. What changed, and why"; [S9] `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why"; [S7] `compile-ladder/rung-codegen-fields-verification/REPORT.md`, "What changed and why"; [S10] `SKEPTIC.md`, "Findings and what I did".

## F-342, changed

- Size: at the base 2581 characters; at the landing 2727 characters; now 2727 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-342 **The compiled checker converts a numeral where nothing fixes a type into its default.** It types a numeral by its own numeral type: `Types.INT_LITERAL` and `FLOAT_LITERAL` name `NaturalNumeral` and `RadixPointNumeral` under both libraries, the compiler's prelude declaring them too (F-79). At a place that fixes no type (an untyped binding, `Any`, `Object`, `Number`, an unbounded type parameter, a receiver, the branches of a join, as an `if`'s, a result with no declared return type), a numeral becomes a `ZZ32`, or a `ZZ64` or `ZZ` by its value, or an `RR64` with a radix point. So a getter on a numeral or on a folded quotient of numerals is its default type's getter: `(2.5).asRR64` is `RR64`'s, and `(1/256).asRR64` is `QQ`'s, since a folded quotient of integer numerals is a `QQ` (F-339; `tests/expTest.fss`, a team test that passes compiled against the one library). A type parameter that numerals alone fix takes the narrowest default holding them all, and the conversion into the default ranks as no coercion. A tie among declarations at a numeral is F-366's. A numeral at a place that fixes a bounded number type, outside that type's range or rounding to an infinity there, is a static error, also as a tuple's element at a tuple type and in a result position of an `if`, a `case`, a `do` block or a `try`. Where nothing fixes a type, a radix-point numeral that rounds to an infinity at `RR64` is that infinity, with no error (R-980, contested, the curator's to decide). A program's type with no coercion from the numeral's type refuses a numeral. `NaturalNumeral` and `RadixPointNumeral` are written in a program only as a parameter's type, never as a type that an object or a trait extends. Each of a numeral coercion's four numbers is a `ZZ` where nothing fixes a type and converts where a place fixes a bounded number type (F-407). Source: `scala_src/typechecker/staticenv/KindEnv.scala`, `getType`; `CoercionOracle.buildCoercion`. It builds P-173's checker, P-174's rule that the numeral types are written only as parameter types, and P-174's four numbers except at a call and across components (F-407). A `typecase`'s selector keeps its own numeral type (R-963). Tests: `compiler_tests/LiteralDefaultCompiled`, `LiteralDefaultResultCompiled`, `XXXLiteralTypeUnwritable.test`, `XXXNumeralBeyondZZ32Range.test`, `XXXNumeralBeyondRangeInTuple.test`, `XXXNumeralJoinBeyondRange.test`, `XXXNumeralTypeExtendedRefused.test`, `NumeralStaticDesignCompiled` (a `v` beyond `ZZ64`). Detail: `compile-ladder/rung-numeral-checker/REPORT.md`, "1. What changed and why".

Now:

- F-342 **The compiled checker converts a numeral where nothing fixes a type into its default.** It types a numeral by its own numeral type: `Types.INT_LITERAL` and `FLOAT_LITERAL` name `NaturalNumeral` and `RadixPointNumeral` under both libraries, the compiler's prelude declaring them too (F-79). At a place that fixes no type (an untyped binding, `Any`, `Object`, `Number`, an unbounded type parameter, a receiver, a result with no declared return type), a numeral becomes a `ZZ32`, or a `ZZ64` or `ZZ` by its value, or an `RR64` with a radix point. So a getter on a numeral or on a folded quotient of numerals is its default type's getter: `(2.5).asRR64` is `RR64`'s, and `(1/256).asRR64` is `QQ`'s, since a folded quotient of integer numerals is a `QQ` (F-339; `tests/expTest.fss`, a team test that passes compiled against the one library). A type parameter that numerals alone fix takes the narrowest default holding them all, and so do the branches of an `if` or a `try` that end in numerals alone (`LiteralDefaultResultCompiled`, `either(true)` a `ZZ64`; walk binds the taken numeral at its own default, R-1296); the conversion into the default ranks as no coercion. A tie among declarations at a numeral is F-366's. A numeral at a place that fixes a bounded number type, outside that type's range or rounding to an infinity there, is a static error, also as a tuple's element at a tuple type and in a result position of an `if`, a `case`, a `do` block or a `try`. Where nothing fixes a type, a radix-point numeral that rounds to an infinity at `RR64` is that infinity, with no error (R-980, contested, the curator's to decide). A program's type with no coercion from the numeral's type refuses a numeral. `NaturalNumeral` and `RadixPointNumeral` are written in a program only as a parameter's type, never as a type that an object or a trait extends. Each of a numeral coercion's four numbers is a `ZZ` where nothing fixes a type and converts where a place fixes a bounded number type (F-407). Source: `scala_src/typechecker/staticenv/KindEnv.scala`, `getType`; `CoercionOracle.buildCoercion`. It builds P-173's checker, P-174's rule that the numeral types are written only as parameter types, and P-174's four numbers except at a call and across components (F-407). A `typecase`'s selector keeps its own numeral type (R-963). Tests: `compiler_tests/LiteralDefaultCompiled`, `LiteralDefaultResultCompiled`, `XXXLiteralTypeUnwritable.test`, `XXXNumeralBeyondZZ32Range.test`, `XXXNumeralBeyondRangeInTuple.test`, `XXXNumeralJoinBeyondRange.test`, `XXXNumeralTypeExtendedRefused.test`, `NumeralStaticDesignCompiled` (a `v` beyond `ZZ64`). Detail: `compile-ladder/rung-numeral-checker/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by climb batch 38b review: 2026-12-08 02:36Z · rewritten · by climb batch 38b review: climb batch 38b's merged-diff review: the entry's own test, LiteralDefaultResultCompiled (either(true) a ZZ64), and R-1296 show that the checker joins the branches of an if or a try of numerals alone at their narrowest default, which the list of places that fix no type denied

Report sections that the entry cites: [S11] `compile-ladder/rung-numeral-checker/REPORT.md`, "1. What changed and why".

## F-380, changed

- Size: at the base 2087 characters; at the landing 2137 characters; now 2137 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-380 **On the compiled path a numeral at the end of a block, a `case`, an atomic expression or a `try`, or in a tuple, converts where it stands.** At a declared type (a return type, a typed binding, a parameter, an `if`'s other branch) the compiled checker converts a numeral that ends a block after a local declaration, and each numeral element of a tuple, by the type's own coercion of the numeral itself, so the code generator folds it into a constant; such a numeral outside the type's range is refused statically, as at a block's end without a declaration. At a declared type a numeral that is an `atomic` or `tryatomic` expression's value, or that stands in its body's result positions, converts too, inside the transaction; the code generator stops at `tryatomic` (R-353), so its case is checked only. At a place that fixes no type, a numeral that ends a block after a local declaration or a local function takes a numeral's default type, and so does each numeral element of a tuple there. So do the numerals that end a `try` without a `finally` clause, after a local declaration too, and each element of a `case`'s, a `try`'s or an atomic expression's numeral tuples at an untyped tuple binding. A `try` with a `finally` clause is typed with the finally block's `()` (R-1156). Tests: `compiler_tests/NumeralEndsBlockAfterDeclarationCompiled`, `BlockEndsInTupleOfNumeralCompiled`, `TupleBindingIfBranchesCompiled`, `NumeralJoinBeyondRange.fss` with `XXXNumeralJoinBeyondRange.test`; `NumeralEndsUntypedBlockCompiled`, `NumeralEndsUntypedTryCompiled`, `NumeralTryAfterDeclarationCompiled`, `NumeralTupleBranchesUntypedCompiled`; `AtomicExprNumeralArms`, `AtomicExprNumeralBody`, `TryAtomicExprNumeralArms`. Detail: `compile-ladder/rung-numeral-block-end/REPORT.md`, "What changed and why", which names the checker's members; `compile-ladder/rung-numeral-block-end/SKEPTIC.md`, "Findings and fixes"; `compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why", and its `SKEPTIC.md`, "Findings and fixes", for the four numeral joins of `impls/Functionals.scala`.

Now:

- F-380 **On the compiled path a numeral at the end of a block, a `case`, an atomic expression or a `try`, or in a tuple, converts where it stands.** At a declared type (a return type, a typed binding, a parameter, an `if`'s other branch) the compiled checker converts a numeral that ends a block after a local declaration, and each numeral element of a tuple, by the type's own coercion of the numeral itself, so the code generator folds it into a constant; such a numeral outside the type's range is refused statically, as at a block's end without a declaration. At a declared type a numeral that is an `atomic` or `tryatomic` expression's value, or that stands in its body's result positions, converts too, inside the transaction; the code generator stops at `tryatomic` (R-353), so its case is checked only. At a place that fixes no type, a numeral that ends a block after a local declaration or a local function takes a numeral's default type, and so does each numeral element of a tuple there. So do the numerals that end a `try`, with a `finally` clause or without one, after a local declaration too, and each element of a `case`'s, a `try`'s or an atomic expression's numeral tuples at an untyped tuple binding. A `try`'s `finally` clause is checked at `()` and gives the `try` no type (`compiler_tests/TryFinallyValueCompiled`). Tests: `compiler_tests/NumeralEndsBlockAfterDeclarationCompiled`, `BlockEndsInTupleOfNumeralCompiled`, `TupleBindingIfBranchesCompiled`, `NumeralJoinBeyondRange.fss` with `XXXNumeralJoinBeyondRange.test`; `NumeralEndsUntypedBlockCompiled`, `NumeralEndsUntypedTryCompiled`, `NumeralTryAfterDeclarationCompiled`, `NumeralTupleBranchesUntypedCompiled`; `AtomicExprNumeralArms`, `AtomicExprNumeralBody`, `TryAtomicExprNumeralArms`. Detail: `compile-ladder/rung-numeral-block-end/REPORT.md`, "What changed and why", which names the checker's members; `compile-ladder/rung-numeral-block-end/SKEPTIC.md`, "Findings and fixes"; `compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why", and its `SKEPTIC.md`, "Findings and fixes", for the four numeral joins of `impls/Functionals.scala`.

History blocks of the range:

- Written by the gather: 2026-12-08 01:14Z · rewritten · from `explorations/compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why" · by climb batch 38b gather: rung T closes row 1156 (cites [S1])

Report sections that the entry cites: [S12] `compile-ladder/rung-numeral-block-end/REPORT.md`, "What changed and why"; [S13] `compile-ladder/rung-numeral-block-end/SKEPTIC.md`, "Findings and fixes"; [S14] `compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why"; [S15] `SKEPTIC.md`, "Findings and fixes".

## F-394, changed

- Size: at the base 1466 characters; at the landing 1669 characters; now 1669 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-394 **The compiled checker checks the return type of a getter declared in a trait or an object against the getter that it keeps from being inherited.** At the same parameter types, a pair of getters is checked by the Return Type Rule as a pair of methods is (`returnTypeCheck`'s message, 'should be a subtype of the'), each getter's receiver read as the plain type that declares it (P-146, which keeps a self-typed trait's signatures at the plain trait type; P-157). So a narrowing getter below a self-typed trait compiles, and a widening one is refused, also where its return type is inferred. A dotted method so redeclared below a self-typed trait is refused where it narrows, a departure from P-146 and P-157 (R-1094). An object expression's getter or dotted method is not checked so (R-1097); the code generator then stops at 'Can't compile ObjectExpr' (R-375), so no compiled program reaches it. In the one library's fourteen components no getter widens: `NN32`'s `zero` and `one` and thirteen more getter declarations answer their inherited types, so they add nothing to the distance or the checker count (F-53). Its other components still hold some (R-1095). Tests: `compiler_tests/XXXGetterReturnTypeNotSubtype`, `XXXInferredGetterReturnTypeNotSubtype`, `SelfTypedGetterNarrowedReturn`. Detail: `compile-ladder/rung-widening-getter/REPORT.md`, "What changed and why"; `compile-ladder/rung-widening-getter/SKEPTIC.md`, "My programs, old code against new".

Now:

- F-394 **The compiled checker checks the return type of a getter declared in a trait or an object against the getter that it keeps from being inherited.** At the same parameter types, a pair of getters is checked by the Return Type Rule as a pair of methods is (`returnTypeCheck`'s message, 'should be a subtype of the'), each getter's receiver read as the plain type that declares it (P-146, which keeps a self-typed trait's signatures at the plain trait type; P-157). So a narrowing getter below a self-typed trait compiles, and a widening one is refused, also where its return type is inferred. A dotted method so redeclared is checked the same way, so one that narrows below a self-typed trait compiles. An object expression's getter or dotted method is checked so too, its own receiver read as its type; the code generator then stops at 'Can't compile ObjectExpr' (R-375). In the one library's fourteen components no getter widens: `NN32`'s `zero` and `one` and thirteen more getter declarations answer their inherited types, so they add nothing to the distance or the checker count (F-53). Its other components still hold some (R-1095). Tests: `compiler_tests/XXXGetterReturnTypeNotSubtype`, `XXXInferredGetterReturnTypeNotSubtype`, `SelfTypedGetterNarrowedReturn`, `SelfTypedMethodNarrowedReturn`, `XXXSelfTypedMethodWidenedReturn`, `XXXObjectExpressionGetterReturnType`, `XXXObjectExpressionDottedReturnType`. Detail: `compile-ladder/rung-widening-getter/REPORT.md`, "What changed and why"; `compile-ladder/rung-widening-getter/SKEPTIC.md`, "My programs, old code against new"; `compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-08 01:18Z · rewritten · from `explorations/compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why" · by climb batch 38b gather: rung O closes rows 1094 and 1097, the dotted form by its skeptic's test 95088e824 (cites [S3])

Report sections that the entry cites: [S16] `compile-ladder/rung-widening-getter/REPORT.md`, "What changed and why"; [S17] `compile-ladder/rung-widening-getter/SKEPTIC.md`, "My programs, old code against new"; [S3] `compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why".

## F-396, changed

- Size: at the base 4207 characters; at the landing 4257 characters; now 4257 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-396 **The one library compiles to jars over a second set of run-time classes, and a program compiled against them can run on the compiled path.** Under `FORTRESS_LIBRARY=one` the onelibrary track compiles the one library's fourteen components first, in one `.test`, since its programs use them (`OneLibraryJUTest`), and a program compiled against them runs with the JVM's verifier on, as `Hello`, a varargs call, a range reduction and a string comparison do. The run time's classes that name a library's types come in two sets under one set of names: `ProjectFortress/build` for the prelude, and `ProjectFortress/build-one`, built from `ProjectFortress/src-one` by `ant compileAll`, for the one library, which the class path puts first under the selection. The second set is the twelve classes of `src-one`: `FBoolean`, `FCharacter`, `FException`, `FJavaArrayStore`, `FJavaBufferedReader`, `FJavaBufferedWriter`, `FJavaRR64ArrayStore`, `FJavaString`, `FValue`, `LibraryNames`, `MutableFValue` and `fortress.FortressLibrary`. The one library's seven number types other than the trait `QQ`, and `Boolean`, `Char` and `FlatString`, are objects whose classes the code generator writes over payload classes (`NamingCzar.java`), all value objects but `FlatString`, a reference object (`Library/FlatString.fss`). The seven number types need no class of the second set, since their payload classes over `FValue` serve the object classes for either library (F-388). Against the one library the compiled path still departs from walk, each at a row. A run dies at: `println` of a number or a boolean (R-1098, a gap of the compiled call, whose repair P-182 gives); a `Vector`'s `+` and `-`, which the skeptic filed at R-643 by the shape of its failure, the cause not traced; a failing `assert` with a message, whose varargs array holds no `map` at `Generator`'s schema (R-1140); `CovariantCollection`'s `APPCOV`, a generic declaration that the compiled dispatch method calls, 'ClassCastException' (R-1278); `tests/StrictEquivalenceRuleWalk.fss`, 'ClassCastException' at a class named at `ConcreteTuple` (R-1279); and `every` of a rank-2 left range, as `((0,0)#).every(-1,-1)`, 'AbstractMethodError' at `BoundedRange`'s descriptor (R-1280). The checker refuses: an array literal of radix-point numerals bound at a declared `RR64` array type (R-1151); a list's or a pure list's open-range subscript `l[#]` (R-1273, R-1159), where a string's `s[2:]` runs, and a list's range subscript `l[1#2]` (R-1283); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); and a numeral at an `AnyIntegral` parameter beside a declaration that a coercion reaches (R-1277; F-366, a numeral at a call). A built-in type that a hand-written class carries, other than an object over a payload class, has two names at run time, its RTTI naming the trait's interface and its descriptors the carrying class, which no program shows yet (R-995). Before `main` had its selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it. Tests: `one_library_tests/OneLibraryComponents.test`, `OneLibraryRunHello.test`, `OneLibraryCatchHelperRaises.test`, `OneLibraryRunStringEquality.test`, `OneLibraryVarargsArguments.test`, `OneLibraryRangeReduction.test`, `OneLibraryArr.test`, `OneLibraryRunGenericAsString.test`, `OneLibraryRunHelperRaiseSingleton.test`, `OneLibraryRunConditionalReduction.test`, `OneLibraryRunOpenRangeSubscript.test`. Detail: `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)"; `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why", for a reduction over a zip, a `Vector`'s `copy` and `s[2:]`, which now run, and "Step 7 on the rung's list", for the walls that the gate's step 7 met; the rehearsal's walls: `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

Now:

- F-396 **The one library compiles to jars over a second set of run-time classes, and a program compiled against them can run on the compiled path.** Under `FORTRESS_LIBRARY=one` the onelibrary track compiles the one library's fourteen components first, in one `.test`, since its programs use them (`OneLibraryJUTest`), and a program compiled against them runs with the JVM's verifier on, as `Hello`, a varargs call, a range reduction and a string comparison do. The run time's classes that name a library's types come in two sets under one set of names: `ProjectFortress/build` for the prelude, and `ProjectFortress/build-one`, built from `ProjectFortress/src-one` by `ant compileAll`, for the one library, which the class path puts first under the selection. The second set is the twelve classes of `src-one`: `FBoolean`, `FCharacter`, `FException`, `FJavaArrayStore`, `FJavaBufferedReader`, `FJavaBufferedWriter`, `FJavaRR64ArrayStore`, `FJavaString`, `FValue`, `LibraryNames`, `MutableFValue` and `fortress.FortressLibrary`. The one library's seven number types other than the trait `QQ`, and `Boolean`, `Char` and `FlatString`, are objects whose classes the code generator writes over payload classes (`NamingCzar.java`), all value objects but `FlatString`, a reference object (`Library/FlatString.fss`). The seven number types need no class of the second set, since their payload classes over `FValue` serve the object classes for either library (F-388). Against the one library the compiled path still departs from walk, each at a row. A run dies at: `println` of a number or a boolean (R-1098, a gap of the compiled call, whose repair P-182 gives); a `Vector`'s `+` and `-`, which the skeptic filed at R-643 by the shape of its failure, the cause not traced; a failing `assert` with a message, whose varargs array holds no `map` at `Generator`'s schema (R-1140); `CovariantCollection`'s `APPCOV`, a generic declaration that the compiled dispatch method calls, 'ClassCastException' (R-1278); `tests/StrictEquivalenceRuleWalk.fss`, 'ClassCastException' at a class named at `ConcreteTuple` (R-1279); and `every` of a rank-2 left range, as `((0,0)#).every(-1,-1)`, 'AbstractMethodError' at `BoundedRange`'s descriptor (R-1280). The checker refuses: a numerals' array literal bound at a declared array type whose element type is not its numerals' default, as `RR64[3] = [0 1 3]` (R-1151); a list's or a pure list's open-range subscript `l[#]` (R-1273, R-1159), where a string's `s[2:]` runs, and a list's range subscript `l[1#2]` (R-1283); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); and a numeral at an `AnyIntegral` parameter beside a declaration that a coercion reaches (R-1277; F-366, a numeral at a call). A built-in type that a hand-written class carries, other than an object over a payload class, has two names at run time, its RTTI naming the trait's interface and its descriptors the carrying class, which no program shows yet (R-995). Before `main` had its selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it. Tests: `one_library_tests/OneLibraryComponents.test`, `OneLibraryRunHello.test`, `OneLibraryCatchHelperRaises.test`, `OneLibraryRunStringEquality.test`, `OneLibraryVarargsArguments.test`, `OneLibraryRangeReduction.test`, `OneLibraryArr.test`, `OneLibraryRunGenericAsString.test`, `OneLibraryRunHelperRaiseSingleton.test`, `OneLibraryRunConditionalReduction.test`, `OneLibraryRunOpenRangeSubscript.test`. Detail: `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)"; `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why", for a reduction over a zip, a `Vector`'s `copy` and `s[2:]`, which now run, and "Step 7 on the rung's list", for the walls that the gate's step 7 met; the rehearsal's walls: `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

History blocks of the range:

- Written by the gather: 2026-12-08 01:14Z · rewritten · from `explorations/compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why" · by climb batch 38b gather: rung T: row 1151 in part, its agreeing cases (cites [S1])

Report sections that the entry cites: [S18] `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)"; [S19] `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why"; [S20] `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met".

## F-400, changed

- Size: at the base 1103 characters; at the landing 1449 characters; now 1449 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-400 **The code generator compiles the modifier `override` by the checker's table of what an override keeps from being inherited.** A trait's or an object's class holds the override and, at each hidden declaration's JVM signature, a bridge that runs it; no method runs the hidden declaration, and a dispatch over the override and the declarations of its name that it does not override is still written (`STypesUtil.overriddenNotProvided`, `CodeGen.overrideBridges`, `CodeGen.dumpOverloadedMethodChaining`). The code generator refuses an override of or by a method with static parameters of its own (R-1230), and one in a generic type whose parameter types name a static parameter (R-1106). Under walk an object's override hides every inherited declaration of its name (R-1109). So a program may write a valid `override` on the compiled path wherever no static parameter is involved; the checker's refusals of an `override` are F-88's. Tests: `compiler_tests/OverrideModifierCodeGeneration`, `OverrideBridgesCompiled`. Detail: `compile-ladder/rung-override-compiled/REPORT.md`, "What changed and why".

Now:

- F-400 **The code generator compiles the modifier `override` by the checker's table of what an override keeps from being inherited.** A trait's or an object's class holds the override and, at each hidden declaration's JVM signature, a bridge that runs it; no method runs the hidden declaration, and a dispatch over the override and the declarations of its name that it does not override is still written (`STypesUtil.overriddenNotProvided`, `CodeGen.overrideBridges`, `CodeGen.dumpOverloadedMethodChaining`). The code generator refuses an override of or by a method with static parameters of its own (R-1230), and one in a generic type whose parameter types name a static parameter (R-1106). Under walk an object's override hides the inherited declarations that it overrides and keeps the others of its name, as the compiled path does; an override with static parameters of its own overrides those inside its declared domain, save in a trait where its bound names a type (R-1291) (`tests/OverrideKeepsOtherOverloadsWalk.fss`; `compile-ladder/rung-walk-overrides-imports/SKEPTIC.md`, "The second launch (judged `e3fcc0531`)"). So a program may write a valid `override` on the compiled path wherever no static parameter is involved; the checker's refusals of an `override` are F-88's. Tests: `compiler_tests/OverrideModifierCodeGeneration`, `OverrideBridgesCompiled`. Detail: `compile-ladder/rung-override-compiled/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-08 01:11Z · rewritten · from `explorations/compile-ladder/rung-walk-overrides-imports/REPORT.md`, "1. What changed and why" · by climb batch 38b gather: rung V closes row 1109; its second skeptic's fix 35b3eb4fc reads a generic override on its declared domain, row 1291 its trait form (cites [S21])

Report sections that the entry cites: [S22] `compile-ladder/rung-walk-overrides-imports/SKEPTIC.md`, "The second launch (judged `e3fcc0531`)"; [S4] `compile-ladder/rung-override-compiled/REPORT.md`, "What changed and why".

## F-405, changed

- Size: at the base 2299 characters; at the landing 2644 characters; now 2644 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-405 **Walk runs the generic dotted methods of one name that a trait or an object declares together, each as its instance at symbolic static arguments.** An object makes one symbolic instantiation for each key of its generic methods, alone or beside others of the name. The key is the method's name and, for each static parameter, its kind and bounds; in the bounds, the method's own static parameters are compared by position, not by name, and each type is written with its api (`interpreter/evaluator/values/Constructor.java`, `genericKey`). So an object's redeclaration of a trait's generic method at the same bounds, with its static parameters named otherwise, hides it, and two that differ in their bounds, also bounds that name types of one simple name from two components, are overloads. At load walk reads two such instances by the three rules of overloading (F-435, the load check of generic dotted methods). A call that writes no static argument infers them and dispatches among the instances, the inner declared domain first, read without the receiver, so that where the two declared parameter types are equal the inherited one can run before the object's (R-1271); a call that writes static arguments instantiates each generic method whose static parameters, by their number and kinds, take them, and chooses among those instances by the call's arguments, as a call of a top-level generic function does. A call on a receiver assumed at the trait stops (R-1126). Where a plain method shares the name with a generic one, a call that writes static arguments stops (R-744). An object stops where it is made, 'Missing api name', where an inherited generic method's bound names an api that the object's component does not import (R-1272). Tests: `tests/GenericMethodOverloadArity.fss`, `GenericMethodOverloadSetWalk.fss`, `GenericOverloadStaticArgKindsWalk.fss`, `GenericMethodBoundsDifferWalk.fss`, `GenericMethodBoundSameNameWalk.fss`, `GenericFunctionalMethodsExcludingWalk.fss`. Detail: `compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md`, "What changed and why" and "Programs run old against new"; `compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why".

Now:

- F-405 **Walk runs the generic dotted methods of one name that a trait or an object declares together, each as its instance at symbolic static arguments.** An object makes one symbolic instantiation for each key of its generic methods, alone or beside others of the name. The key is the method's name and, for each static parameter, its kind and bounds; in the bounds, the method's own static parameters are compared by position, not by name, and each type is written with its api (`interpreter/evaluator/values/Constructor.java`, `genericKey`). So an object's redeclaration of a trait's generic method at the same bounds, with its static parameters named otherwise, hides it, and two that differ in their bounds, also bounds that name types of one simple name from two components, are overloads. At load walk reads two such instances by the three rules of overloading (F-435, the load check of generic dotted methods). A call that writes no static argument infers them and dispatches among the instances, the inner declared domain first, read without the receiver, so that where the two declared parameter types are equal the inherited one can run before the object's (R-1271); a call that writes static arguments instantiates each generic method whose static parameters, by their number and kinds, take them, and chooses among those instances by the call's arguments, as a call of a top-level generic function does. A call on a receiver assumed at the trait runs them as on the object, also where it writes static arguments (`tests/AsIfGenericMethodOverloadsWalk.fss`, `tests/AsIfDottedStaticArgsWalk.fss`). Where a plain method shares the name with a generic one, a call that writes static arguments leaves the plain one out and chooses among the generic methods' instances that take them (`tests/DottedStaticArgsPlainBesideGenericWalk.fss`). An object stops where it is made, 'Missing api name', where an inherited generic method's bound names an api that the object's component does not import (R-1272). Tests: `tests/GenericMethodOverloadArity.fss`, `GenericMethodOverloadSetWalk.fss`, `GenericOverloadStaticArgKindsWalk.fss`, `GenericMethodBoundsDifferWalk.fss`, `GenericMethodBoundSameNameWalk.fss`, `GenericFunctionalMethodsExcludingWalk.fss`. Detail: `compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md`, "What changed and why" and "Programs run old against new"; `compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-walk-overrides-imports/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-08 01:11Z · rewritten · from `explorations/compile-ladder/rung-walk-overrides-imports/REPORT.md`, "1. What changed and why" · by climb batch 38b gather: rung V closes rows 1126 and 744, the assumed receiver's written static arguments by its skeptic's fix eaa3114b7 (cites [S21])

Report sections that the entry cites: [S23] `compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md`, "What changed and why"; [S24] `compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md`, "1. What changed and why"; [S25] `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why"; [S21] `compile-ladder/rung-walk-overrides-imports/REPORT.md`, "1. What changed and why".

## F-408, changed

- Size: at the base 4657 characters; at the landing 4609 characters; now 4609 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-408 **The compiled checker decides a call by the declared signatures of its declarations, coerced or not, and refuses a call that no rule decides, 'Ambiguous call', among a unit's own declarations as among imported ones.** Of a tie's candidates, a declaration met twice counts once. The order of decision: the candidate that the declared signatures put above every other on its declared arrow decides; else P-60's tie, several most specific declarations under a closed trait, with `self` in the signatures as F-225 gives, or a tie among duplicates, which the overloading check reports, or a tie among arrows without a declaration; each of these three keeps its first candidate by place, which the code generator calls; else a tie that an override decides, where the declaration that another of the tie overrides gives way (the modifier `override`, a declaring type below, `self` at one position); else 'Ambiguous call'. P-60's tie is typed by the intersection of its return types where the tied declarations, and every declaration more specific than one of them that the call may run, have no static parameters, and no two of the tied declarations' parameter types exclude each other; a tie at excluding parameter types is 'Ambiguous call'. The type that the checker judges against the call's context, where it tries the call with that context, is the decided declaration's. A tie among the unit's own declarations is 'Ambiguous call' where the overloading check refuses nothing; where the check refuses the set, its refusal is reported in place of the call's error, in either order of the declarations. A coerced declaration ranks below one that needs no coercion. A tie among coerced declarations at a call is refused, 'Ambiguous coercion', outside three narrow cases (`compile-ladder/rung-inference-checker/REPORT.md` section 3.2). Of a value's coercions into one type, the most specific is named, or the first by place of a tie that the type's other coercions cover, else 'Ambiguous coercion in coercion to K'. The code generator casts `self` where the chosen declaration takes a listed type (F-377), and the one library's calls on `self` in `QQ` take `Ratio`'s declarations. Limits: the override clause does not read `Specification/basic/traits.tex`'s condition, "Method Declarations", that the overridden parameter type be strictly narrower, though no accepted program differs; a numeral at a generic trait's `self` (R-579); beside another error of the type check, a tie among the unit's own declarations is reported as ambiguous, whatever the overloading check would say of its set (R-1286); where P-60's clause types the tie of a set that the overloading check refuses by an intersection with no value, as `String & ZZ32`, a later call of a library declaration on it, as `println(f(B, 17))`, is 'Ambiguous call', and that error stops the checker before the overloading check reports the set (read in the code as it stands; a run showed it before the checker held a tie's error, and none has run since). How it works: the candidates are in the order of their declarations' places, file then line then column, so a tie kept by place, and a coercion chosen in a covered tie, are the same at every run and follow no identity hash of the JVM; `compiler/StaticChecker.java` holds a call's error among the unit's own declarations until the overloading check has run (F-42, the early returns). Where that order decides which body a compiled call runs across components, the tree departs from P-181 (R-1143). It builds P-45, the choice by declared parameter types, P-60's tie, and P-181, a static error where no rule decides a call. Tests: `compiler_tests/GenericTiesDeclaredCompiled`, `ComprisesSelfListedTypeCompiled`, `ComprisesFunctionalMethodNarrowedReturn`, `CoverageReturnGenericFamily`, `OverloadGenericObjectTwoParams`, `XXXGenericTieInUnitAmbiguous`, `XXXTieErrorOrderA`, `XXXTieErrorOrderB`, `XXXTieNoValueAmbiguous`, `XXXOverrideOverStaticParameterCompiled`, `XXXGenericMethodBoundsInheritedNoMeetCompiled`, `XXXGenericMethodBoundsInheritedNoMeetCompiledB`; the coercions, `XXXInferAmbiguousCoercion`, `XXXCoercionTieAmbiguous`, `CoercionTieCovered`. Detail: `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why"; `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why"; the tie at excluding types and the override clause, `compile-ladder/rung-checker-ties-imports/SKEPTIC.md`, "The fixes" and "What I checked"; the held error, `compile-ladder/climb-batch-38/REPAIR-review.md`, "What changed and why"; the refusal hidden by a tie with no value, `reviews/batch-38-review.md`, "Part 1. Conformance".

Now:

- F-408 **The compiled checker decides a call by the declared signatures of its declarations, coerced or not, and refuses a call that no rule decides, 'Ambiguous call', among a unit's own declarations as among imported ones.** Of a tie's candidates, a declaration met twice counts once. The order of decision: the candidate that the declared signatures put above every other on its declared arrow decides; else P-60's tie, several most specific declarations under a closed trait, with `self` in the signatures as F-225 gives, or a tie among duplicates, which the overloading check reports, or a tie among arrows without a declaration; each of these three keeps its first candidate by place, which the code generator calls; else a tie that an override decides, where the declaration that another of the tie overrides gives way (the modifier `override`, a declaring type below, `self` at one position); else 'Ambiguous call'. P-60's tie is typed by the intersection of its return types where the tied declarations, and every declaration more specific than one of them that the call may run, have no static parameters, and no two of the tied declarations' parameter types exclude each other; a tie at excluding parameter types is 'Ambiguous call'. The type that the checker judges against the call's context, where it tries the call with that context, is the decided declaration's. A tie among the unit's own declarations is 'Ambiguous call' where the overloading check refuses nothing; where the check refuses the set, its refusal is reported in place of the call's error, in either order of the declarations. A coerced declaration ranks below one that needs no coercion. A tie among coerced declarations at a call is refused, 'Ambiguous coercion', outside three narrow cases (`compile-ladder/rung-inference-checker/REPORT.md` section 3.2). Of a value's coercions into one type, the most specific is named, or the first by place of a tie that the type's other coercions cover, else 'Ambiguous coercion in coercion to K'. The code generator casts `self` where the chosen declaration takes a listed type (F-377), and the one library's calls on `self` in `QQ` take `Ratio`'s declarations. Limits: the override clause does not read `Specification/basic/traits.tex`'s condition, "Method Declarations", that the overridden parameter type be strictly narrower, though no accepted program differs; a numeral at a generic trait's `self` (R-579); beside another error of the type check, a tie among the unit's own declarations is reported as ambiguous, whatever the overloading check would say of its set (R-1286); where P-60's clause types the tie of a set that the overloading check refuses by an intersection with no value, as `String & ZZ32`, a later call of a library declaration on it, as `println(f(B, 17))`, is 'Ambiguous call', and that error stops the checker before the overloading check reports the set (`compiler_tests/XXXOverrideReturnTypeTieNoValueCall`, R-1292). How it works: the candidates are in the order of their declarations' places, file then line then column, so a tie kept by place, and a coercion chosen in a covered tie, are the same at every run and follow no identity hash of the JVM; `compiler/StaticChecker.java` holds a call's error among the unit's own declarations until the overloading check has run (F-42, the early returns). Where that order decides which body a compiled call runs across components, the tree departs from P-181 (R-1143). It builds P-45, the choice by declared parameter types, P-60's tie, and P-181, a static error where no rule decides a call. Tests: `compiler_tests/GenericTiesDeclaredCompiled`, `ComprisesSelfListedTypeCompiled`, `ComprisesFunctionalMethodNarrowedReturn`, `CoverageReturnGenericFamily`, `OverloadGenericObjectTwoParams`, `XXXGenericTieInUnitAmbiguous`, `XXXTieErrorOrderA`, `XXXTieErrorOrderB`, `XXXTieNoValueAmbiguous`, `XXXOverrideOverStaticParameterCompiled`, `XXXGenericMethodBoundsInheritedNoMeetCompiled`, `XXXGenericMethodBoundsInheritedNoMeetCompiledB`; the coercions, `XXXInferAmbiguousCoercion`, `XXXCoercionTieAmbiguous`, `CoercionTieCovered`. Detail: `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why"; `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why"; the tie at excluding types and the override clause, `compile-ladder/rung-checker-ties-imports/SKEPTIC.md`, "The fixes" and "What I checked"; the held error, `compile-ladder/climb-batch-38/REPAIR-review.md`, "What changed and why"; the refusal hidden by a tie with no value, `reviews/batch-38-review.md`, "Part 1. Conformance".

History blocks of the range:

- Written by the gather: 2026-12-08 01:14Z · rewritten · from `explorations/compile-ladder/rung-checker-expressions/REPORT.md`, "The tests: failing on the base, passing after" · by climb batch 38b gather: rung T pins run 1's review's finding 1, row 1292 (cites [S26])

Report sections that the entry cites: [S27] `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why"; [S28] `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why"; [S29] `compile-ladder/rung-checker-ties-imports/SKEPTIC.md`, "The fixes"; [S30] `compile-ladder/climb-batch-38/REPAIR-review.md`, "What changed and why"; [S31] `reviews/batch-38-review.md`, "Part 1. Conformance".

## F-417, changed

- Size: at the base 2058 characters; at the landing 2246 characters; now 2246 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-417 **A `typecase` clause whose pattern is a tuple binds its names to the elements of a tuple value, by position, on both paths.** Under walk this holds where the clause has no name of its own, the pattern is a tuple of two or more elements with no type name before it (unlike `Leaf(i)`), and the value is a tuple. There each plain name binds to its element, a type pattern binds no name, and a nested pattern binds inside its element. So `(s: String, ZZ32) => s` gives the string, and `(first, ZZ32) => first` gives `"s"` for `("s", 3)`. Where the pattern or the value is not such a tuple, the pattern's one name binds to the whole value: the rung brief's default, which the curator has not decided (`coordinator/CLIMB-BATCH-37.md`, section 3, fork W1; `rung-walk-evaluator-small-defects/REPORT.md`, "Decisions", 2). Under walk, two `_` names in one pattern stop the run (R-1164), and so does a pattern that types one name and leaves another untyped, as `(x, y: ZZ32)` or `(x: ZZ32, y)`: 'typecase match failure!' (R-964), observed in runs. On the compiled path, `CodeGen.forTypecase` binds each name written with its type, as `(s: String, n: ZZ32)`. A pattern that mixes a name without a type and a typed one, or nests a tuple of names beside a type, as `((a, b), ZZ32)`, stops the code generator (R-964); `(x, y)` and `(x, ZZ32)` compile, their names bound over `Any` (R-1064), and a call on such a name can then fail the JVM's verification at run (R-1067), observed in runs. No test calls a method on such a name typed by an intersection, the form of the one library's `app`'s arms 2 and 3 (F-386, the cast that compiles such a call). Source: `interpreter/evaluator/Evaluator.java`, `forTypecase`, `bindByPosition`, `bindNested`. Tests: `tests/TypecaseTypeOnlyElementWalk.fss`, `tests/TypecaseTupleArmMixedBinderWalk.fss`; compiled, `compiler_tests/TypecaseTupleNamesCompiled.test`. Detail: `compile-ladder/rung-walk-evaluator-small-defects/REPORT.md`, "What changed and why"; `compile-ladder/rung-kind-env-generic/REPORT.md`, "What changed and why".

Now:

- F-417 **A `typecase` clause whose pattern is a tuple binds its names to the elements of a tuple value, by position, on both paths.** Under walk this holds where the clause has no name of its own, the pattern is a tuple of two or more elements with no type name before it (unlike `Leaf(i)`), and the value is a tuple. There each plain name binds to its element, a type pattern binds no name, and a nested pattern binds inside its element. So `(s: String, ZZ32) => s` gives the string, and `(first, ZZ32) => first` gives `"s"` for `("s", 3)`. Where the pattern or the value is not such a tuple, the pattern's one name binds to the whole value: the rung brief's default, which the curator has not decided (`coordinator/CLIMB-BATCH-37.md`, section 3, fork W1; `rung-walk-evaluator-small-defects/REPORT.md`, "Decisions", 2). Under walk, two `_` names in one pattern stop the run (R-1164), and so does a pattern that types one name and leaves another untyped, as `(x, y: ZZ32)` or `(x: ZZ32, y)`: 'typecase match failure!' (R-964), observed in runs. On the compiled path, `CodeGen.forTypecase` binds each name written with its type, as `(s: String, n: ZZ32)`, and each name inside the nested tuple pattern of an element, as `s` in `(ZZ32, q: (s: String, ZZ32))`, under an element named `_` too (`compiler_tests/TypecaseNestedPatternNameCompiled`). A pattern that mixes a name without a type and a typed one, or nests a tuple of names beside a type, as `((a, b), ZZ32)`, stops the code generator (R-964); `(x, y)` and `(x, ZZ32)` compile, their names bound over `Any` (R-1064), and a call on such a name can then fail the JVM's verification at run (R-1067), observed in runs. No test calls a method on such a name typed by an intersection, the form of the one library's `app`'s arms 2 and 3 (F-386, the cast that compiles such a call). Source: `interpreter/evaluator/Evaluator.java`, `forTypecase`, `bindByPosition`, `bindNested`. Tests: `tests/TypecaseTypeOnlyElementWalk.fss`, `tests/TypecaseTupleArmMixedBinderWalk.fss`; compiled, `compiler_tests/TypecaseTupleNamesCompiled.test`. Detail: `compile-ladder/rung-walk-evaluator-small-defects/REPORT.md`, "What changed and why"; `compile-ladder/rung-kind-env-generic/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-08 01:17Z · rewritten · from `explorations/compile-ladder/rung-codegen-fields-verification/REPORT.md`, "What changed and why" · by climb batch 38b gather: rung M closes row 1258 (cites [S7])

Report sections that the entry cites: [S32] `rung-walk-evaluator-small-defects/REPORT.md`, "Decisions"; [S33] `compile-ladder/rung-walk-evaluator-small-defects/REPORT.md`, "What changed and why"; [S34] `compile-ladder/rung-kind-env-generic/REPORT.md`, "What changed and why".

## F-429, changed

- Size: at the base 2820 characters; at the landing 2870 characters; now 2870 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-429 **An import adds an api's declarations of a name to the importing unit's overload set for that name, beside the unit's own and the library's, on both paths.** That one set is the one that P-181 asks: every visible declaration of the name. In the compiled checker, an on-demand import adds an api's declarations once, and leaves out a name that its `except` clause lists. The compiled overloading check judges as one set a name that two or more apis bring only by on-demand imports, a name that the unit neither declares nor imports by name, so two declarations of one signature are refused as duplicates, as by name, and a set that breaks the Meet Rule is refused; and it judges a unit's own declarations against the implicit library's by the No Duplicates Rule only, so a component's own `opr`, function or `assert` at a library declaration's exact parameter types is refused, 'There are multiple declarations of': name it otherwise. Against the implicit library the check does not read the Meet and Return Type Rules, which walk reads at load (R-918). The check still reads an on-demand api's declaration of a name that the unit imports by name from another api (R-813), and an `except` that lists an infix operator leaves it imported on both paths (R-814). Under walk, the overloads of one name that two imported apis declare are checked as one family, save the Meet Rule across two on-demand imports, which walk misses, running one body (R-1267); two imported declarations of one signature load, walk running one of the two bodies by no rule (R-1147). An import alias binds nothing on either path (R-1181), so it does not separate two imported families. Under walk, a program that imports the APL experiments' `AplCore` gets its infix `≡` and prefix `≢` over `RR64` and arrays in one overload set with the library's two: its own calls give the values that they gave without the library's two, and `t ≡ f` and `t ≢ f` of two booleans print `false` and `true`. That run was on a filled cache; on an empty one walk refuses the program at load, at AplCore's `<` beside `StandardPartialOrder`'s, 'fails the Meet Rule' (R-342). No gated program and no line of microGPT imports `AplCore`. The compiled claims are gated by `compiler_tests/OperatorPrefixInfixImport`, `ImportExceptOverload`, `XXXOnDemandImportsDuplicate`, `XXXOnDemandImportsMeet` and `XXXOwnOperatorAtLibraryTypes`; the walk claims are observed, with no test. Detail: `compile-ladder/rung-symbolic-check/REPORT.md` sections 1 and 3; `compile-ladder/rung-boolean-equivalence/REPORT.md`, "R-184's own program, and the other programs"; `apl/mg/NOTES-swap.md`, "Departures, each with its evidence", item 6; `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why" and "A component's own declaration at a library declaration's types".

Now:

- F-429 **An import adds an api's declarations of a name to the importing unit's overload set for that name, beside the unit's own and the library's, on both paths.** That one set is the one that P-181 asks: every visible declaration of the name. In the compiled checker, an on-demand import adds an api's declarations once, and leaves out a name that its `except` clause lists. The compiled overloading check judges as one set a name that two or more apis bring only by on-demand imports, a name that the unit neither declares nor imports by name, so two declarations of one signature are refused as duplicates, as by name, and a set that breaks the Meet Rule is refused; and it judges a unit's own declarations against the implicit library's by the No Duplicates Rule only, so a component's own `opr`, function or `assert` at a library declaration's exact parameter types is refused, 'There are multiple declarations of': name it otherwise. Against the implicit library the check does not read the Meet and Return Type Rules, which walk reads at load (R-918). The check still reads an on-demand api's declaration of a name that the unit imports by name from another api (R-813), and an `except` that lists an infix operator leaves it imported on both paths (R-814). Under walk, the overloads of one name that two imported apis declare are checked as one family only where an api declares the name more than once; an api's single declaration is compared with none, so two imports of one signature load (R-1147) and two on-demand imports with nothing at their meet load (R-1267), walk running one body by no rule. An import alias binds nothing on either path (R-1181), so it does not separate two imported families. Under walk, a program that imports the APL experiments' `AplCore` gets its infix `≡` and prefix `≢` over `RR64` and arrays in one overload set with the library's two: its own calls give the values that they gave without the library's two, and `t ≡ f` and `t ≢ f` of two booleans print `false` and `true`. That run was on a filled cache; on an empty one walk refuses the program at load, at AplCore's `<` beside `StandardPartialOrder`'s, 'fails the Meet Rule' (R-342). No gated program and no line of microGPT imports `AplCore`. The compiled claims are gated by `compiler_tests/OperatorPrefixInfixImport`, `ImportExceptOverload`, `XXXOnDemandImportsDuplicate`, `XXXOnDemandImportsMeet` and `XXXOwnOperatorAtLibraryTypes`; the walk claims are observed, with no test. Detail: `compile-ladder/rung-symbolic-check/REPORT.md` sections 1 and 3; `compile-ladder/rung-boolean-equivalence/REPORT.md`, "R-184's own program, and the other programs"; `apl/mg/NOTES-swap.md`, "Departures, each with its evidence", item 6; `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why" and "A component's own declaration at a library declaration's types".

History blocks of the range:

- Written by the gather: 2026-12-08 01:11Z · rewritten · from `explorations/compile-ladder/rung-walk-overrides-imports/REPORT.md`, "1. What changed and why" · by climb batch 38b gather: rung V: rows 1147 and 1267 stay open, the check of a single import withdrawn (cites [S21])

Report sections that the entry cites: [S35] `compile-ladder/rung-boolean-equivalence/REPORT.md`, "R-184's own program, and the other programs"; [S36] `apl/mg/NOTES-swap.md`, "Departures, each with its evidence"; [S28] `compile-ladder/rung-checker-ties-imports/REPORT.md`, "What changed and why".

## F-433, changed

- Size: at the base 1897 characters; at the landing 2040 characters; now 2040 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-433 **A call that writes static arguments reaches only the declarations of its name whose static parameters take those arguments, in number and kinds.** So a plain declaration of the name is no candidate for it. The compiled checker types such a call so, of a function and of a dotted method (`scala_src/typechecker/impls/Functionals.scala`, its filter of the overloadings at written static arguments), and walk runs a top-level call so (`interpreter/evaluator/values/OverloadedFunction.java`, its factory of instances): beside `f(x: ZZ32): String` and `f[\T\](x: T)`, `f[\ZZ32\](n)` is typed, and under walk run, at the generic instance. The overloading chapter is silent on a declaration that the written arguments do not instantiate (`Specification/basic/overloading.tex:149-151`). The rule is the one that the type group's checker states; its reading as the language's rule is the coordinator's choice, which the curator has not decided (`coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)"). Departures: walk stops at a dotted call whose receiver overloads the name by a plain method (R-744); the compiled run time runs the plain declaration, at a top-level and at a dotted call, where its checker typed the generic instance (R-1257). Limits: run with one plain and one generic declaration at a type argument only; not with a `nat` argument, with generic declarations of several kinds beside a plain one, or under `FORTRESS_LIBRARY=one`. Evidence, observed in runs at `0920e46a3b`: compiled, `s: String = f[\ZZ32\](n)` beside `f[\T\](x: T): Any` is refused, 'Right-hand side has type Any', as is the same binding of `Ob.m[\ZZ32\](n)`; walk prints 'generic' at the top-level call; compiled, both forms print 'plain'. Detail: `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)" and "4. The programs and their output".

Now:

- F-433 **A call that writes static arguments reaches only the declarations of its name whose static parameters take those arguments, in number and kinds.** So a plain declaration of the name is no candidate for it. The compiled checker types such a call so, of a function and of a dotted method (`scala_src/typechecker/impls/Functionals.scala`, its filter of the overloadings at written static arguments), and walk runs a top-level and a dotted call so (`interpreter/evaluator/values/OverloadedFunction.java`, its factory of instances; `DottedMethodApplication.genericOverloadsAt`): beside `f(x: ZZ32): String` and `f[\T\](x: T)`, `f[\ZZ32\](n)` is typed, and under walk run, at the generic instance. The overloading chapter is silent on a declaration that the written arguments do not instantiate (`Specification/basic/overloading.tex:149-151`). The rule is the one that the type group's checker states; its reading as the language's rule is the coordinator's choice, which the curator has not decided (`coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)"). Departures: the compiled run time runs the plain declaration, at a top-level and at a dotted call, where its checker typed the generic instance (R-1257); walk runs the generic instance at both (`tests/DottedStaticArgsPlainBesideGenericWalk.fss`), but runs the plain functional method at a call of a functional method (R-1290). Limits: run with one plain and one generic declaration at a type argument only; not with a `nat` argument, with generic declarations of several kinds beside a plain one, or under `FORTRESS_LIBRARY=one`. Evidence, observed in runs at `0920e46a3b`: compiled, `s: String = f[\ZZ32\](n)` beside `f[\T\](x: T): Any` is refused, 'Right-hand side has type Any', as is the same binding of `Ob.m[\ZZ32\](n)`; walk prints 'generic' at the top-level call; compiled, both forms print 'plain'. Detail: `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)" and "4. The programs and their output".

History blocks of the range:

- Written by the gather: 2026-12-08 01:11Z · rewritten · from `explorations/compile-ladder/rung-walk-overrides-imports/REPORT.md`, "1. What changed and why" · by climb batch 38b gather: rung V closes row 744; its skeptic's row 1290 (cites [S21])

Report sections that the entry cites: [S37] `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)"; [S37] `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)".

## F-439, added

- Size: at the base none; at the landing 1266 characters; now 1266 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-439 **Walk checks a unit's own overloads of a name that it also imports and refers to in one set with the imported declarations, but compares an import that declares the name once with none of them.** The set that `BuildTopLevelEnvironments.for_RewriteFnOverloadDecl` builds, only for a name that the unit refers to, checks the unit's own pairs with every declaration of the set as a cover (`tests/ImportedCoverMeetRuleWalk.fss`) and an imported overloaded name's declarations against the others; an import that declares the name once comes in as checked already (`interpreter/evaluator/BuildTopLevelEnvironments.java:179`), so two such imports of one signature, or at two types with nothing at their meet, load and run one body (R-1147, R-1267). Checking it refuses `Library/QuickCheck.fss` and two team tests until they are repaired (R-1287, R-1288). A unit that never refers to the name is checked alone, and refused where only an import covers its pair's meet (R-1146). Tests: `tests/ImportedCoverMeetRuleWalk.fss`, and `XXXImportsDuplicateSignatureWalk`, `XXXOnDemandImportsMeetWalk`, `XXXImportedCoverExportedWalk` for the departures. Detail: `compile-ladder/rung-walk-overrides-imports/REPORT.md`, sections "1. What changed and why" and "6. Walk's suite".

History blocks of the range:

- Written by the gather: 2026-12-08 01:11Z · added · from `explorations/compile-ladder/rung-walk-overrides-imports/REPORT.md`, "1. What changed and why" · by climb batch 38b gather: rung V, row 1146 for a unit that refers to the name; rows 1147 and 1267 open (cites [S21])

## F-440, added

- Size: at the base none; at the landing 2236 characters; now 2236 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-440 **The compiled checker types a `try` by its block and `catch` clauses with its `finally` clause checked at `()`, rebinds a `typecase`'s variable at each clause strictly below its type, at that type, reads a tuple pattern nested under a type that does not exclude a tuple, binds `outcome` at the function's return type in each ensures subclause's expression only, and types a numerals' array literal at its numerals' narrowest default.** Limits: the rebinding takes an immutable unqualified variable other than `self`, and a clause whose type is a type, not a pattern, strictly below the variable's; at a clause whose meet with it is an intersection the variable keeps its type (R-1294); a tuple of variables is not narrowed (read in the code, no run shows it); the literal's default holds only where every element is a numeral and no static argument is written, and a declared element type wider than the default is refused (R-1151); an object's field without a type stays refused (R-837); an enclosing contract's `outcome` is hidden from the requires clause of a function declared inside an ensures expression (R-1297). So a `typecase` over a variable needs no named binder to call the methods of a clause's type below the variable's, but needs one at a trait that the variable's type does not extend, and a `finally` clause's value is never the `try`'s. Tests: `compiler_tests/TryFinallyValueCompiled`, `TypecaseNarrowsVariable`, `TypecaseUnrelatedClauseMembers`, `TypecaseUnrelatedClauseRuns`, `XXXTypecaseNarrowsToIntersection`, `TypecaseNestedTupleUnderAny`, `XXXTypecaseNestedTupleExcluded`, `EnsuresOutcomeBound`, `XXXOutcomeOutsideEnsures`; `one_library_tests/OneLibraryNumeralArrayLiteral`, `XXXNumeralArrayLiteralWiderElement`. Detail: `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why"; the rebinding kept to a clause below the variable's type and `outcome`'s scope, the skeptic's fixes, `compile-ladder/rung-checker-expressions/SKEPTIC.md`, "Finding 1, a defect of the change: R-1128's rebinding at an intersection breaks programs the base runs (fixed, contested)" and "Finding 2, a defect of the change: `outcome` bound over the whole contract (fixed, contested)", which `JUDGE.md` upholds.

History blocks of the range:

- Written by the gather: 2026-12-08 01:14Z · added · from `explorations/compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why" · by climb batch 38b gather: rung T, rows 1156, 1128, 460, 1165 and 1162, row 1151 in part; its skeptic's fixes 4b6d14689 and 32835391a (cites [S1])

Report sections that the entry cites: [S1] `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why"; [S38] `compile-ladder/rung-checker-expressions/SKEPTIC.md`, "Finding 1, a defect of the change: R-1128's rebinding at an intersection breaks programs the base runs (fixed, contested)".

## F-441, added

- Size: at the base none; at the landing 1005 characters; now 1005 characters, over 600.
- Section now: "The harness and the gate".

Now:

- F-441 **A compile whose Java import is refused leaves the refusal in its JVM: every later link in that JVM fails with the same errors.** On the compiled path, in one JVM (`fortress junit`, a compiled track), after a compile that the native-wrapper generator or the import refuses (a helper class with a public method over a type with no Fortress counterpart), the link of a program that imports no Java reports the first program's errors; run alone, it passes. Limits: observed with the wrapper's refusal and the import's ('Class is undefined.'); the compile step of the later program passed, its link failed; not traced to the state that holds it. So no gated compiled test may assert a refused Java import, and R-368's and R-1250's tests are not gated. Row: R-1299. Evidence: a probe at `9529a3f89`, and `ant testQuick` at `235f21f48`, 217 compiler-track failures; a run, no gated test, since none can pass while it shows. Detail: `compile-ladder/rung-codegen-fields-verification/REPORT.md`, "R-1250".

History blocks of the range:

- Written by the gather: 2026-12-08 01:17Z · added · from `explorations/compile-ladder/rung-codegen-fields-verification/REPORT.md`, "R-1250" · by climb batch 38b gather: rung M, its row 1299 (cites [S39])

Report sections that the entry cites: [S39] `compile-ladder/rung-codegen-fields-verification/REPORT.md`, "R-1250".

## F-442, added

- Size: at the base none; at the landing 1354 characters; now 1354 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-442 **The compiled checker checks each object expression as a provider, as a named object.** Its overloads, the Meet Rule for its functional methods, its `override`s, its redeclared getters' and dotted methods' return types and its setters' parameter types against its getters' return types are checked at the static parameters of the declarations that enclose it, its own receiver read as its type (`scala_src/typechecker/OverloadingChecker.scala`, `checkProvider`, `checkSetters` and `objectExpressions`; `STypesUtil.allMethodsOfObjectExpr` over `IndexBuilder.buildObjectExprIndex`). Limits: the code generator still stops at 'Can't compile ObjectExpr' (R-375), so no compiled program runs one; it does not check that an object expression defines the abstract methods that it inherits (R-1303). So an object expression in a compiled program or the library is no longer a way around the overloading rules. Tests: `compiler_tests/XXXObjectExpressionOverrideNothing`, `XXXFunctionalMethodMeetObjectExpression`, `XXXObjectExpressionGetterReturnType`, `XXXObjectExpressionDottedReturnType`, `XXXObjectExpressionSetterGetterType`. Detail: `compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why"; the setters' check, the skeptic's fix `168a1c58e`, `compile-ladder/rung-checker-overriding-export/SKEPTIC.md`, "Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-12-08 01:18Z · added · from `explorations/compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why" · by climb batch 38b gather: rung O, rows 1108, 570 and 1097; its skeptic's fix 168a1c58e (cites [S3])

Report sections that the entry cites: [S3] `compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why"; [S40] `compile-ladder/rung-checker-overriding-export/SKEPTIC.md`, "Findings and fixes".

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] explorations/compile-ladder/rung-checker-expressions/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-expressions/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-expressions/REPORT.md:15-25, 8347 bytes, cut at 2500.

~~~~
## What changed and why

Each row in its own commit, its test with it, on the branch `wip/rung-checker-expressions` from dc5a8bd2c.

1. **R-1156, a `try` with a `finally` clause** (65aebf9ce). The `STry` case of `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala` (`:799-850`) joined the finally block's type into the `try`'s, as its team comment said ('the resulting type is the join of try, catches, and finally', `:786` at dc5a8bd2c; `:755` at the team's a874948ac). It now checks the finally block at `()`, `checkExpr(b, Types.VOID, errorString("A finally clause"))` (`:844`), and types the `try` as the join of its block's and its `catch` clauses' types, as `Specification/basic/expressions/try.tex:87` ("The type of this expression block must be ()") and `:103` (the `try`'s type "is the union of the type of the try block and the types of all the right-hand sides of the catch clauses") give. The four numeral joins of `impls/Functionals.scala`, `tupleJoin` (`:1508`), `numeralResult` (`:1538`), `joinNumerals` (`:1561`) and `joinInto` (`:1594`), matched a `try` only without a `finally` clause (`STry(..., None)`); they now take one with a `finally` clause by its block and `catch` clauses and keep the clause, so `y = try 4 catch e Exception => 5 finally println("fin") end` binds the `ZZ32` 4. The team's `compiler_tests/Compiled9.af.fss`, `z := try ... finally 4 end`, is now refused at its finally clause; its `XXX9af.test` keeps the three errors and respells the third. Test: `compiler_tests/TryFinallyValueCompiled`, promoted from `XXXTryFinallyValueCompiled`, a link and a run with the block's value and the numeral case.
2. **R-1151, a numerals' array literal at a declared number array type, in part** (2e5c9aa0f). The `SArrayElements` case (`Misc.scala:887-`) typed the literal at the join of its elements' types, for numerals the union of their numeral types. A new member, `numeralsAtDefault` (`:994-1015`), converts each element of an outermost literal without static arguments whose every element is a numeral, through nested rows, into the narrowest default that holds them all, `Functionals.numeralDefault`, by the numeral's own coercion where its type is not already a subtype, as `Functionals.numeralInto` does; the case's own code then types the literal from the converted elements. To reach `numeralDefault`, `Misc`'s self type names `Functionals` (`:59`). Test: `one_library_tests/OneLibraryNumeralArrayLiteral`, a typecheck, with `g: RR64[3] = 
~~~~

## [S2] typecase.tex, "Typecase Expressions"

`facts-extract.sh 'doc:typecase.tex#Typecase Expressions'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 337 bytes, about 200 tokens.
Asked for, and where it is:
  doc:typecase.tex#Typecase Expressions                      NOT FOUND: no such file: typecase.tex.md
Not found (1): doc:typecase.tex#Typecase Expressions -> no such file: typecase.tex.md

facts-ex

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

## [S4] explorations/compile-ladder/rung-override-compiled/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-override-compiled/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-override-compiled/REPORT.md:15-41, 5385 bytes, cut at 2500.

~~~~
## What changed and why

**The code generator (fork O1).** `fnDeclCompilableModifiers` holds `Modifiers.Override` (`CodeGen.java:3462-3465`), so `forFnDecl` no longer refuses the modifier. With that alone the object's class held the override and a second method of its JVM name for the pair with the hidden declaration, and failed to load (PRB section 3). The code generator now reads what an override keeps from being inherited from the checker's own table: `STypesUtil.overriddenNotProvided` (`STypesUtil.scala:1787-1812`) calls `providedAndOverridden` (`:1698`) over `allMethods`, with `paramsWithoutSelfApart` as the reading of parameter types, the reading that `allMethodsNotReplaced` already uses, and gives each declaration p that an override o keeps a type of the walk from inheriting and that the type does not provide, with o. Where no gathered declaration has the modifier it returns at once, so a type without an override (every type of both libraries) costs one pass over its gathered declarations.

- `dumpOverloadedMethodChaining` (`CodeGen.java:1353-1354`, `:1476-1484`): a hidden p is no overload of its name. Where o is the type's own, p is treated as a narrowing to o: a method at p's signature forwards to o (the precedent's `generateForwardingFor(..., true)`), and p joins no dispatch method of the name (a dispatch method over the override and the declarations of the name that it does not override is written as before). Where o is a supertrait's, p is skipped.
- `dumpMethodChaining` (`CodeGen.java:1097-1099`, `:1115`, `:1165`): a hidden p gets no forwarder to its trait's body; `overrideBridges` (`:1224-1237`) writes the bridge from p's signature to o where o is a supertrait's that the class does not reach through its first supertrait (an object `extends { X, W }` with `W`'s override), once for each p.
- `checkOverrideCompilable` (`:1204-1213`) stops two forms that the bridge cannot serve yet (R-1106): a generic method compiles to a closure finder, which a bridge does not reach; and at an instance of a generic trait or object that makes p's and o's parameter types equal, as `G[\Any\]` for `override f(x: Any)` over `A[\T\]`'s `f(x: T)`, the instance class held both under one signature, 'ClassFormatError: Duplicate method name "f" with signature "(Lfortress.AnyType$Any;)..."' (a probe before the wall).

The methods of the promoted test's object class, on the final code (`javap -p -c 'OverrideModifierCodeGeneration$B.class'` after `bin/fortress compile compile
~~~~

## [S5] Papers/Types/journal/justificationOfRTR.tex, "Exception for selfless types"

`facts-extract.sh 'doc:Papers/Types/journal/justificationOfRTR.tex#Exception for selfless types'`

Papers/Types/journal/justificationOfRTR.tex:568-781, 13309 bytes, cut at 2500.

~~~~
\subsubsection{Exception for selfless types}

This restriction is problematic for expressing certain types of relationships such as the numeric hierarchy
that is expressed using the so called self-type idiom (now selfless types or trolls). Some sets of numbers
and the operators over them give rise to special algebraic properties known as rings and the more specialized fields.  Fortress
aims to support them in the following way:\\

$\begin{array}{l}
{\bf trait}~{\tt Ring}\ob{X <: {\tt Number}}~{\bf comprises}~X~\dots~{\bf end}\\
{\bf trait}~{\tt Field}\ob{X <: {\tt Number}}~{\bf comprises}~X~{\bf extends}~{\tt Ring}\ob{X}~\dots~{\bf end}
\end{array}$\\

The self-type idiom is realized with the {\bf comprises} clause which contains the instantiation of the self type.
The {\bf comprises} clause limits the types that can extend the given type to those appearing in the clause.
In this idiomatic usage, the type ${\tt Ring}\ob{X}$ is identified as $X$.  Thus a ${\tt Field}\ob{\mathbb{Q}}$
is really just $\mathbb{Q}$ itself.

Unfortunately, the numerical hierarchy contains crossed instantiations of the kind that we determined
must be outlawed:\\

$\begin{array}{l}
{\bf trait}~\mathbb{Q}~{\bf extends}~{\tt Field}\ob{\mathbb{Q}}~\ldots~{\bf end}\\
{\bf trait}~\mathbb{Z}~{\bf extends}~\{ \mathbb{Q}, {\tt Ring}\ob{\mathbb{Z}}\}~\ldots~{\bf end}\\
\end{array}$\\

A $\mathbb{Z}$ is a ${\tt Field}\ob{\mathbb{Q}}$ and a ${\tt Ring}\ob{\mathbb{Z}}$ but not
a ${\tt Field}\ob{\mathbb{Z}}$ which breaks our rule given above.  As above, we can come
up with an example that is unsound if we allow this type hierarchy.\\

$\begin{array}{l}
{\it add}\ob{X}({\tt Ring}\ob{X}, {\tt Ring}\ob{X}) :{\tt Ring}\ob{X}~(*){\it def1}\\
{\it add}\ob{Y}({\tt Field}\ob{Y},{\tt Field}\ob{Y}) : {\tt Field}\ob{Y}~(*){\it def2}\\
\end{array}$\\

Take type $\mathbb{Z}$ which is provided as the inputs to {\it add}.  Both {\it def1} and {\it def2}
are applicable.  But if we instantiate {\it def1}
at $\mathbb{Z}$, then we have a return type of ${\tt Ring}\ob{\mathbb{Z}}$ for the less specific
definition.  The more specific {\it def2} is only applicable when instantiated at $\mathbb{Q}$, but the
resulting return type ${\tt Field}\ob{\mathbb{Q}}$ is not a subtype of ${\tt Ring}\ob{\mathbb{Z}}$,
thus witnessing the failure of the return type rule.

Recall that the return type rule handles two failure cases: first, the possibility that more specific
type information at runtime will cause a more specific func
~~~~

## [S6] explorations/compile-ladder/rung-walk-overrides-imports/REPORT.md, "4. Programs run old against new"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-overrides-imports/REPORT.md#4. Programs run old against new'`

explorations/compile-ladder/rung-walk-overrides-imports/REPORT.md:94-99, 1326 bytes.

~~~~
## 4. Programs run old against new

- R-760's trait form, `tmp` probe `TraitGenericBesidePlain.fss` (a trait `Describes` with `genericFirst[\T extends Shape\](x: T)` beside `genericFirst(x: Circle)`, an object extending it, dotted and `asif` calls), `timeout -k 5 120 bin/fortress`: old code, 'InterpreterBug ... ** bug! This should have been an environment with a Top Level' at 7:42-46; new code (final form), 'circle', 'generic', 'circle', 'generic'.
- R-744's own form, `RtGenKWh.fss` (`MethodStaticArgOverloadedReceiver.fss`'s declarations with `println(kind(Sm[\ZZ32\].distribute[\Lifted[\ZZ32\]\](Mx[\ZZ32\])))`), run once on the new code: `NoPair[Lifted[ZZ32]]`, rc=0: the generic `distribute[\K\]` at `K = Lifted[ZZ32]`; on the base it stops, 'Don't actually resolve overloading of generic methods yet.' (R-744's claim, `explorations/perf-probes/generic-distribute/REPORT.md`, section 8).
- The tie-rule probe `CovSplitA.fss` (copied under tmp): old code, 'first parameters t:[T] and s:[S] are unrelated ...'; new code, 'PASS: the body at V ran'. Its variant with an import `choose(w: W)` that covers no meet is still refused on the new code, 'first parameters t:[T] and s:[S] are unrelated ...'.
- `OnDemandImportsMeetWalk.fss` with its apis copied into one folder, old code: 'body of OnDemandImportsMeetWalkA', rc=0.
~~~~

## [S7] explorations/compile-ladder/rung-codegen-fields-verification/REPORT.md, "What changed and why"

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

## [S8] explorations/compile-ladder/rung-codegen-walls/REPORT.md, "1. What changed, and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-codegen-walls/REPORT.md#1. What changed, and why'`

explorations/compile-ladder/rung-codegen-walls/REPORT.md:9-18, 3509 bytes, cut at 2500.

~~~~
## 1. What changed, and why

Three changes in `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, and one helper that the second needs, nothing else of the original tree:

- `generateTypeReference`, its `AnyType` branch (base `:5795-5796`, now `:5845-5851`): it was empty and fell through to the throw 'Only handling some static args of generic types in extends clause' (base `:5802`). It now calls `generateTypeReference` with Any's own name, `NodeFactory.makeId(span, WellKnownNames.anyTypeLibrary(), WellKnownNames.anyTypeName)`, and no static arguments, and continues, as the `TraitType` branch does for a trait (`:5835-5837`). For a name without static arguments the method emits `GETSTATIC <its RTTI class>.ONLY` (`:5759-5767`), here `fortress/AnyType$Any$RTTIc.ONLY`, the field that the bootstrap class declares (`ProjectFortress/src/fortress/AnyType.java`, `RTTIc.ONLY`). The `BottomType`, `SelfType` and `AbbreviatedType` branches stay empty, each still ending in the throw (`:5833-5834`, `:5843-5844`, `:5852-5853`, throw `:5857`).
- `forTry` (base `:2019-2073`, now `:2019-2087`): the throw 'NYI: Forbid clauses are not yet implemented' (base `:2029-2030`) is gone. After the catch clauses, which are unchanged, each type of the forbid clause is tested in turn, as a catch clause tests its type (`DUP`, `FException.getValue`, `InstantiatingClassloader.generalizedInstanceOf`, `IFEQ`); on a match the exception's value is passed to `throwForbiddenException`. The rethrow (`ATHROW`) and the label `done` move out of the `if (catchClauses.isSome())` block (`:2041`, `:2078-2081`) and are emitted when the try has a catch clause or a forbid clause, so a try with neither emits what it emitted before.
- `throwForbiddenException` (new, `:2089-2122`): with the exception's value on the stack, it finds `ForbiddenException`'s constructor in the api index of `WellKnownNames.fortressLibrary()` (the component's own index when it is that library), takes its parameter type and its result, casts the value to the parameter's class, calls the constructor's static method through `idToPackageClassAndName` and `NamingCzar.jvmMethodDesc`, as a source call of `ForbiddenException(e)` is emitted, wraps the result in an `FException` as `forThrow` does (`NEW`, `DUP_X1`, `SWAP`, `INVOKESPECIAL`) and throws it. The api's own types are named unqualified in its index, so the descriptor is made with the library's api as the default: with the program's api the first run asked for `ForbidC
~~~~

## [S9] explorations/compile-ladder/rung-codegen-runtime-small-defects/REPORT.md, "1. What changed, and why"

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

## [S10] SKEPTIC.md, "Findings and what I did"

`facts-extract.sh 'doc:SKEPTIC.md#Findings and what I did'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 328 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Findings and what I did                     NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Findings and what I did -> no such file: SKEPTIC.md

facts-extract: en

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

## [S12] explorations/compile-ladder/rung-numeral-block-end/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-numeral-block-end/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-numeral-block-end/REPORT.md:9-28, 4304 bytes, cut at 2500.

~~~~
## What changed and why

The base is 647163a9c4. The rung's commits on `wip/rung-numeral-block-end`: `7fb38bbe30` (the checker's edit and the tests), `20fe9f78c5` (Appendix I's sentence), `19e7e678e8` (the refusal test widened to `RR64`, and its new name in that sentence). One launch worked the rung.

**The cause as found.** A function's body is checked by `checkExpr(body, rt, ...)` (`scala_src/typechecker/impls/Decls.scala:230`). The block passes the expected type to its last element without converting it (`impls/Misc.scala:435`), and after a local declaration that last element is a `LocalVarDecl` (or a `LetFn`) whose own body is the rest of the block. So the block's type is the numeral's own type, `NaturalNumeral[\1,10,4\]`, and `STypeChecker.checkExpr` falls to its conversion (`scala_src/typechecker/STypeChecker.scala:538-539`): first `numeralJoinInto`, the join that converts each numeral of a result position where it stands, then `coercions.buildCoercion` of the whole expression. The join's test of whether a result position is a numeral, `numeralResult`, and its rewrite, `joinInto` (`impls/Functionals.scala:1304-1313`, `:1334-1385`), had cases for a block, `do`, `if`, `case` and `try`, and none for a `LocalVarDecl`, a `LetFn` or a tuple. So `buildCoercion` wrapped the whole `do` block in a `TraitCoercionInvocation` (the type-checked tree of `four()`, dumped by `fortress typecheck -out`, shows `(FnDecl ... _body=(Some _value=(TraitCoercionInvocation ... _arg=(Do ...`), and for a block that ends in `(1, k)` a `TupleCoercionInvocation` around the whole block. The coercion desugarer writes `_RewriteFnApp(coerce_ZZ32[\1,10,4\], block)` (`compiler/desugarer/CoercionDesugarer.scala:97-100`), or binds the tuple to fresh variables and calls the coercion on a variable (`:112-145`). The code generator folds a numeral's coercion only where its argument is the numeral itself (`numeralCoercionSiteDesc` and `isNumeralCoercionCall`, `compiler/codegen/CodeGen.java:7745-7768`); on a block or a variable it takes `emitFnApp`, whose call of a reference with static arguments is a closure call (`useClosure`, `CodeGen.java:8002-8013`), and `forFnRef` writes the reference as a function value: a `GETSTATIC` of the closure of the generic coercion at its uninstantiated arrow type, `NaturalNumeral[\n,r,v\] -> ZZ32` (`CodeGen.java:4252`). The run then loads that closure, whose body reads the static parameter `v` as a class, `fortress/CompilerBuiltin$v`. A typed binding does not tak
~~~~

## [S13] explorations/compile-ladder/rung-numeral-block-end/SKEPTIC.md, "Findings and fixes"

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

## [S14] explorations/compile-ladder/rung-checker-small-defects/REPORT.md, "What changed and why"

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

## [S15] SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:SKEPTIC.md#Findings and fixes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 323 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Findings and fixes                          NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Findings and fixes -> no such file: SKEPTIC.md

facts-extract: end of 

## [S16] explorations/compile-ladder/rung-widening-getter/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-widening-getter/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-widening-getter/REPORT.md:11-24, 3141 bytes, cut at 2500.

~~~~
## What changed and why

A getter is a `FieldGetterMethod` in the checker's index, and `toMethodArrows` keeps only a `DeclaredMethod` (`OverloadingChecker.scala:208-210`). So `checkOverridingReturnType`, which compares a declaration with the one it keeps its type from inheriting (`STypesUtil.providedAndOverridden`, which does gather getters), got no arrow for a getter and checked nothing (`case _ =>`). The checker passed `getter zero(): Number` in an object below `trait Tz[\I extends Tz[\I\]\]` with `getter zero(): I`, and the code generator, which builds one overload set of the two, stopped: 'Likely bug in static analysis, apparently malformed overload set not rejected'.

The edit (`0579b62a7f`): where both declarations of such a pair are getters (`:725`), each gets an arrow from `getterArrow` (`:220-234`), its receiver the one parameter, and the pair is checked as a pair of methods at the same parameter types is, by `returnTypeCheck` both ways (`:731-734`), whose message is 'For zero,\nthe return type of Oz->Number @ ... should be a subtype of the\n    return type of Tz[\Oz\]->Oz @ ...'. `isGetter` (`:800-803`) names a getter. The receiver is the plain declaring type at the instance (the third element of each gathered declaration), because P-146 and P-157 have the Return Type Rule read a self-typed trait's plain signature: the index's self type, `Tz[\Oz\] & {Oz}`, is equivalent to `Oz`, so a narrowing getter would have failed the second direction (below, "Decisions", D2).

The library (`9580dd7bbb`, `721bd2b25b`): every getter of the fourteen components that the new check refuses answers the inherited type now:

- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:264-265`: `NN32`'s `zero` and `one` at `NN32`, keeping `unsigned(0)` and `unsigned(1)`.
- `Library/FortressLibrary.fss:4031`: `SimpleMappedIndexed`'s `bounds` at `CompactFullRange[\I\]` (was `Range[\I\]`; its body `self.g.bounds` already answered it).
- `Library/FortressLibrary.fss:3638`: `VoidReduction`'s `reverse` at `CommutativeMonoidReduction[\()\]` (was `Reduction[\()\]`; its body is `VoidReduction`).
- `Library/List.fss:264-275`: `ArrayList`'s `extractLeft` and `extractRight` at `Maybe[\(E,List[\E\])\]` and `Maybe[\(List[\E\],E)\]`, their `Nothing` and `Just` at the same arguments (they named `ArrayList[\E\]`, and generics are invariant, so `Maybe[\(E,ArrayList[\E\])\]` is no subtype of `Maybe[\(E,List[\E\])\]`).
- `Library/List.fss:278`: `ArrayList`'s `indexValuePairs` at `Indexed[\(ZZ3
~~~~

## [S17] explorations/compile-ladder/rung-widening-getter/SKEPTIC.md, "My programs, old code against new"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-widening-getter/SKEPTIC.md#My programs, old code against new'`

explorations/compile-ladder/rung-widening-getter/SKEPTIC.md:36-59, 3419 bytes, cut at 2500.

~~~~
## My programs, old code against new

Commands, from `tmp/rung-widening-getter/skeptic/progs/`: the old code by `/home/user/fortress-base40/explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base40 /home/user/fortress-widening-getter/tmp/old-caches compile P.fss`, `... run P` and `... P.fss`; the new by the rung's `bin/fortress` with `FORTRESS_HOME` the rung's tree and `FORTRESS_CACHES` a private copy of its caches; `fortress typecheck` likewise.

| program | old: compile, run | new: compile, run | walk, old and new |
|---|---|---|---|
| `SkInferredWiden` (`getter g() = "s"` below `getter g(): ZZ32`) | rc 0; run 'VerifyError: Bad return type' | refused, 'the return type of O->String ... should be a subtype of the ... T->ZZ32' | 's', 's' |
| `SkGenericWiden` (`G[\ZZ32\]`'s `g(): X`, `g(): Number`) | rc 0, 'compiled' | refused, '... O->Number ... G[\ZZ32\]->ZZ32' | 'compiled' both |
| `SkGenericObjWiden` (`Ob[\Y\]`'s `g(): Any` below `G[\Y\]`) | rc 0 | refused, '... Ob[\Y\]->Any ... G[\Y\]->Y' | 'compiled' both |
| `SkGenericObjNarrow` (`g(): Y` below `G[\Y\]`) | 'narrow  5' | 'narrow  5' | 'narrow 5' both |
| `SkDiamondNarrow` (`g(): ZZ32` below `A`'s `Number` and `B`'s `ZZ32`) | 'a  7  b  7' | 'a  7  b  7' | 'a 7 b 7' both |
| `SkDiamondWiden` (`g(): Number` there) | rc 0 | refused, '... O->Number ... B->ZZ32' | 'compiled' both |
| `SkComprisesNarrow` (`trait T comprises { O }`, narrowing) | 't  3' | 't  3' | 't 3' both |
| `SkSelfTypedFieldWiden` (`object Oz(zero: Number) extends Tz[\Oz\]`) | 'malformed overload set not rejected' | refused, '... Oz->Number ... Tz[\Oz\]->Oz' | 'compiled' both |
| `SkNarrowViaTrait` (a trait's and a field's narrowing getter) | 't  4  s  9' | 't  4  s  9' | 't 4 s 9' both |
| `SkGetterBesideMethod` (getter beside a dotted `g(): ZZ32`, D1) | rc 0, 'compiled' | rc 0, 'compiled' | 'compiled' both |
| `SkObjExprWiden`, `SkObjExprMethodWiden` (object expressions) | typecheck rc 0; compile 'Can't compile ObjectExpr' | the same | 't 3' both |
| `SkObjExprNarrow` | typecheck rc 0; 'Can't compile ObjectExpr' | the same | 't 3' both |
| `SkObjMethodWiden` (an object's dotted `g(): Number`) | refused, '... O->Number ... T->ZZ32' | the same | — |
| `SkRangePairsWalk` (walk; the four ranges' pairs: size, a weighted `SUM`, the `seq` order; `(1:3).indexValuePairs.bounds`; `VoidReduction.reverse`) | — | — | equal on both codes, at `FORTRESS_THREADS=1` and 4: 'compact2 size 6', 'compact2 sum 3702', 'strided2 sum 10098',
~~~~

## [S18] explorations/compile-ladder/rung-first-run-one-library/REPORT.md, "The design as built (a point to report)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-first-run-one-library/REPORT.md#The design as built (a point to report)'`

explorations/compile-ladder/rung-first-run-one-library/REPORT.md:17-25, 4795 bytes, cut at 2500.

~~~~
## The design as built (a point to report)

- **The second set and how the class path chooses it.** `ProjectFortress/src-one` holds `FBoolean`, `FCharacter`, `FJavaString` (payload classes over `boolean`, `int`, `String`), `FJavaBufferedReader`, `FJavaBufferedWriter`, `FJavaArrayStore`, `FJavaRR64ArrayStore` (each over the one library's trait, its Java value in a field), `FValue`, `MutableFValue` and `FException` (the first set's, `asString` typed at `FValue`), `LibraryNames`, and `fortress/FortressLibrary.java`, a stub of the four traits that those classes extend. `ant compileAll` compiles it into `ProjectFortress/build-one` after the first set, and whole again when the first set changed (`build.xml:853-872`); the stamp of the implementation and the sources' fingerprint cover both folders (`build.xml:402`, the two macros), and `ant clean` deletes it. `bin/fortress_classpath:27-39` puts `build-one` before `build` where `FORTRESS_LIBRARY=one`, so the compile, the run (`bin/run_classpath` builds on it) and `junit.sh` pick it; the onelibrary track's JVM takes it by `fastTrack`'s new attribute `classesFirst` (`build.xml:1236-1251`, `:1180`, `:1310`). At a run the jars come first (`bin/run_classpath`), so the stub's classes give way to `FortressLibrary`'s.
- **The payload table's rows** (`NamingCzar.java:637-655`): the prelude's seven as before, and `FortressLibrary`'s `ZZ32`, `ZZ64`, `ZZ`, `NN64`, `RR64`, `FortressBuiltin`'s `NN32`, `RR32`, `Boolean` (payload `Z`), `Char` (`I`), and `FlatString`'s `FlatString` (`Ljava/lang/String;`). A lookup answers only a row of the library that the compile reads, FlatString counted as one of the one library's apis under the selection (`:661-675`).
- **The carried types' rows** (`NamingCzar.java:612-624`): under the selection only, since each row also enters the bare name: `FortressLibrary`'s five numbers, `JavaBufferedReader`, `JavaBufferedWriter`, `JavaArrayStore`, `JavaRR64ArrayStore`, `FortressBuiltin`'s `Char` and `FlatString`'s `FlatString` (`Boolean`, `NN32`, `RR32` are `fortLib`'s rows there). The run's copy is `runtimeSystem/Naming.java:307-322`, keyed by library. A carried parent of an `extends` clause is named by its interface (`NamingCzar.java:911`), for `FortressBuiltin`'s private objects below `JavaArrayStore` and `JavaBufferedReader`.
- **The names that the second set's LibraryNames gives** (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/LibraryNames.java`): `fortress.FortressBuiltin$NN32`, `
~~~~

## [S19] explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md:11-20, 5597 bytes, cut at 2500.

~~~~
## What changed and why

The rows, one at a time, each with its test first and its own commit:

1. **R-1138, a narrowing bridge's target (4bf04e027).** `generateForwardingFor` computed both the source's and the target's descriptor through `inst`, the instance of the inherited declaration's trait. For the narrowing bridge the target is the type's own declaration, whose types name the type's own static parameters; where the parent names a static parameter as the type names one of its own, `inst` replaced the type's own: `Vc[\T\] extends Ar[\T\]`, `Ar[\T\] extends Par[\Ar[\T\], T\]`, so `Par`'s `T ↦ Ar[\T\]` turned `Vc`'s `tab(f: ZZ32 -> T): Vc[\T\]` into `tab(Arrow⟦ZZ32,Ar⟦ZZ32⟧⟧): Vc⟦Ar⟦ZZ32⟧⟧`. `generateForwardingFor` now takes the target's instance as a parameter of its own (`CodeGen.java:815-829`, `:873-881`); the seven-argument form passes `inst` for both, as before, and the narrowing bridge passes `null` (`:1756`).
2. **R-1137, a closure's `self` through a trait (02f54d94a).** A generic method compiles to a generic function whose first parameter, `self`, has the static parameter `☝`, the type of `self` at the call; its class's `apply` casts that argument to the declaring trait's or object's class and the body's method takes it so (`generateGenericFunctionClass`, `forceCastParam0InApply`). The body's variable for `self` kept the type `☝`, so a closure that captured `self` took `☝` as a static parameter and a field at `☝`: called through `p: Gen[\ZZ32\]`, the field held a `Gen⟦ZZ32⟧`, and the closure's `invokevirtual Holder.g` failed verification. `GenericMethodBodyMakerFnDecl` now takes the declaring type and gives it to `self`'s parameter in the body (`CodeGen.java:2918-2955`), from `generateGenericMethod` with `STypesUtil.declToTraitType(currentTraitObjectDecl)` (`:3053`), the type `addSelf` gives `self` in a method without static parameters. The closure then holds `self` at the object's class, the method body's own type for it (javap of the probe `GenSelfDirect`: `the_function(GenSelfDirect$Holder, ...)` after `apply`'s `checkcast GenSelfDirect$Holder`).
3. **R-1149, a getter's narrower answer (3df9704c1).** `dumpOverloadedMethodChaining` classifies each declaration of `toConsider` against the type's own and writes a narrowing bridge where the own narrows it. `toConsider` (`STypesUtil.properlyInheritedMethodsNotIdenticallyCovered`) drops a declaration that another inherited one covers at the same parameter types, and the
~~~~

## [S20] explorations/compile-ladder/plan-31/probes/switch-rehearsal.md, "2. The walls, in the order met"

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

## [S21] explorations/compile-ladder/rung-walk-overrides-imports/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-overrides-imports/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-overrides-imports/REPORT.md:12-23, 6932 bytes, cut at 2500.

~~~~
## 1. What changed and why

Each row was taken in the section's order, its test first, seen failing through the harness on the base's code before any build of the rung (all six failing runs ran at 18:48-18:50 UTC, before the first `ant compileAll` at about 18:51), then fixed, each in its own commit.

1. **R-1109, an override that hides other overloads** (`47238563d`). `Constructor.finishInitializing` recorded each name that one of the object's own declarations overrides and gathered no declaration of that name from its traits (`accumulateEnvMethods`'s `alreadyOverridden` filter; the team's text at `a874948ac`, `Constructor.java:450`). It now leaves out, per declaration, each declaration that the object's immediate supertraits provide and that an override of the object overrides (`overriddenBy`, the reader that `providedByTrait` already uses for an override declared in a trait), by adding it to `notInherited` (`Constructor.java:266-271`); the name filter and its two parameters are gone (`accumulateEnvMethods`, `:810-870`), and the generic branch reads `notInherited` too. Test: `tests/XXXOverrideKeepsOtherOverloadsWalk.fss` promoted to `OverrideKeepsOtherOverloadsWalk.fss`.
2. **R-1126 and R-760, a generic method's parameter types** (`cf02f87f6`). `GenericMethod.finishInitializing` read the parameter types and the return type in an environment without the method's own static parameters (the team's TODO, "Inject type parameters into environment as symbolics", `a874948ac`, `GenericMethod.java:133`), so finishing an overloaded name that holds a generic method stopped, 'Missing type U'. It now reads them in the declaration's type environment (`getTypeEnv`), extended with each static parameter as a symbolic type with its bounds (`SingleFcn.createSymbolicInstantiation`), as the instance factory binds them (`GenericMethod.java:139-159`). A first form read them in `getEnv()` extended: it fixed the object form and R-1126, but the trait form of R-760 still stopped, 'This should have been an environment with a Top Level', at the bound `Shape` (a probe, section 4); `getTypeEnv` is the environment the method's instances read types in. Tests: `XXXAsIfGenericMethodOverloadsWalk.fss` promoted to `AsIfGenericMethodOverloadsWalk.fss`; R-760's `XXXDispatchGenericMethodBesidePlain.fss`, run once after the fix, turned red ('Expected failure or exception, saw none') and is promoted to `DispatchGenericMethodBesidePlain.fss`, its pointer "(ledger R-760)" dropped, with the trait for
~~~~

## [S22] explorations/compile-ladder/rung-walk-overrides-imports/SKEPTIC.md, "The second launch (judged `e3fcc0531`)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-overrides-imports/SKEPTIC.md#The second launch (judged `e3fcc0531`)'`

explorations/compile-ladder/rung-walk-overrides-imports/SKEPTIC.md:5-62, 13175 bytes, cut at 2500.

~~~~
## The second launch (judged `e3fcc0531`)

### What I checked

1. **Stages.** None ran (STAGE_BLIND). `git diff --name-only dc5a8bd2c...HEAD` lists no path outside the allowed set but `ProjectFortress/test_library/`, the apis and components of the rung's tests, which the section names.
2. **Test first.** The worker's transcript (`agent-a2c044437ab4d5201.jsonl`, the transcript backup's `wf_cee35a67-7b3`): each of its six tests ran through `harness-one.sh` on the base's code after its echoed `Expected failure:` line (calls `kS3adW` at 18:48:41, `U5Ch1R`, `FnnDpr`, `EnCaBp`, `EwULdE`, `XY289B` the deliberate red run, `WacBWT` at 18:50:00), each failing as stated, before the first `ant compileAll` (`vTYBSE`, 18:51:22); for example `kS3adW`: "Unification error: Closure/Constructor for f param 1 (other:Number) got arg "s" of type String / FAILURES!!! / Tests run: 1,  Failures: 1,  Errors: 0". The first skeptic's fix (`agent-a77df9020acb9f229.jsonl`): `AsIfDottedStaticArgsWalk` failing on `0e5652d1b` after its line (`J6oA7N`, 20:52:59, "No matches for instantiation of overloaded method tk with [FortressLibrary.ZZ32] / FAILURES!!! / Tests run: 4,  Failures: 1"), its edit at 20:54:23, the test passing at 20:56:03 (`1QZNgY`, "OK (8 tests)"), `ant testSystem` after (`bjkmbE`, "BUILD SUCCESSFUL"). The relaunch's worker (`agent-a32f9a311660ace0b.jsonl`, this run) edited REPORT.md only.
3. **The build.** The rung's worktree held the base's build: the relaunch's worker seeded it from the pushed branch and built nothing (`Constructor.class` and `DottedMethodApplication.class` equal to the base build's, `cmp`). To run anything on the rung's code I built the head once (`ant compileAll`, BUILD SUCCESSFUL, 51 s); its code, `eaa3114b7`'s, had not been built in this container.
4. **The diff**, read again against the section, `traits.tex:673-683`, `source-code.tex:257-259`, `overloading.tex:149-151`, F-433 and P-181, as the first launch read it, and against the declared domain of P-45 for R-1109 (finding 1). No trim found; `overriddenInTraits`'s doc comment, which `47238563d` made false ("applied by name (accumulateEnvMethods)"), is corrected in my fix.
5. **Tests against the text.** Each test file carries one comment line and cites the specification by file and section. `FORTRESS_LIBRARY=one fortress typecheck` on `OverrideKeepsOtherOverloadsWalk.fss` as I extended it and on `XXXTraitGenericOverrideWalk.fss`: each rc=0, no message (`typecheck.txt`).
6. **Programs, old against n
~~~~

## [S23] explorations/compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-walk-load-check-generic-numeral/REPORT.md:14-43, 5445 bytes, cut at 2500.

~~~~
## What changed and why

### R-1057: generic dotted methods of one name (fork L1)

The defect is wider than the row's claim. Any two generic dotted methods of one name that one trait or object declares together are lost, of one number of parameters as of two: `tk[\U\](y: U, z: ZZ32)` beside `tk[\U\](y: U, z: String)` in an object stops the same way on the base. The cause: walk binds the two in the declaration's members as one `OverloadedFunction`, which it never finishes, since finishing reads their parameter types without their static parameters (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildTraitEnvironment.java:126-151`, the team's comment "This blows up because the type is not instantiated"). An object's `Constructor` read only a finished set (`getOverloads()`, empty here) and only a lone `GenericMethod` as generic, so the name never reached the object's method environment, and every call failed in `DottedMethodApplication.make` (`:106`). A temporary print in `Constructor` (not kept) showed the member env's `tk` as an `OverloadedFunction` whose `getOverloads()` gave no overload.

- `values/Constructor.java`, `accumulateGenericMethods` (`:876-894`): it also takes each `GenericMethod` held in an `OverloadedFunction`, finished or not, and keys each by `genericKey` (`:896-906`), its name and its number of static parameters, so that one symbolic instantiation serves the methods of one key, an object's redeclaration of a trait's method among them.
- `values/Constructor.java`, `accumulateEnvMethods` (`:823-874`): it reads the overloads with those not yet finished (`getOverloadsAndPending`), and takes each `GenericMethod` among them as its instance at the key's symbolic static arguments, as it already did for a lone `GenericMethod`; the lone one now looks up its key the same way. The comment over `genericArgs` (`:203-207`) says so.
- `values/OverloadedFunction.java`, `getOverloadsAndPending` (`:2976-2987`), new, package-private: the overloads with those added and not yet checked.
- `values/DottedMethodApplication.java`, `typeApply` (`:150-171`) and `genericOverloadsAt` (`:173-201`), new: a call that writes static arguments to an `OverloadedMethod` all of whose overloads are a generic method's instance instantiates each generic method whose static parameters take them (`OverloadedFunction.compatible`) and chooses among the instances by the call's arguments, their number among them, through an `OverloadedMethod` of the instances; one instance 
~~~~

## [S24] explorations/compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-bounds-tuple-numeral-type/REPORT.md:12-20, 4367 bytes, cut at 2500.

~~~~
## 1. What changed and why

**R-1125 (fork G1).** An object instantiates each generic method of a name at symbolic static arguments, one instantiation per key (`Constructor.java:203-216`). The key held the name and the static parameters' kinds, so `tk[\U extends Number\](y: U)` and `tk[\U extends ZZ32\](y: U)` shared one instantiation, their instances one signature, and `putIfAbsent` kept the first met. `genericKey` (`Constructor.java:906-926`) now writes, for each static parameter, its kind and its bounds: each bound through `BoundWriter` (`:933-962`) as the classes and names of its nodes, nested, with every reference to one of the method's own static parameters written as its position, names without their apis, a bound of `Any` dropped, the bounds sorted. So `Generator`'s `map[\G\]` and `Indexed`'s `map[\R\]` still share a key, and an object's redeclaration at the same bound under another name still hides the trait's; two methods that differ in their bounds get instances of their own.

With two instances, walk's load check met a pair that its parameter-by-parameter check refuses: the first build of the key alone refused the test's `Nested` at load, 'tk[\U extends FortressLibrary.ZZ32\](y:U) ... and tk[\U extends FortressLibrary.Number\](y:U) ... have parameters with generic type, at least one pair of parameters must have excluding types' (section 2, the run after the first build). P-45 has walk judge two generic declarations by the checker's rules on their declared domains. So `validOnDeclaredDomains` (`OverloadedFunction.java:795-801`) reads a pair of two generic dotted methods' symbolic instances through the new `methodPairValid` (`:1126-1149`): the No Duplicates Rule where each declared domain lies inside the other, the Return Type Rule where one does, through `returnRuleAtEveryInstance`; a pair neither of whose domains lies inside the other is not read there and keeps the parameter-by-parameter check, as before. `methodInstanceHolding` (`:1156-1169`) finds the instance of a symbolic instance's generic method that holds a domain as `methodDeclaredBelow` does at a call (`:2864-2890`, the same inference from values that carry only types), and `symbolicStatics` (`:1176-1181`) gives `returnRuleAtEveryInstance` the static arguments of either kind of declaration. A call then chooses as rung L built it (`preferredDeclaration`, F-405): `Nested.tk(n)` for a `ZZ32` answers 3.

**R-1122 (fork G2).** `returnRuleAtEveryInstance` (`OverloadedFunction.java:1364-1378
~~~~

## [S25] explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md:25-37, 5718 bytes, cut at 2500.

~~~~
## 1. What changed and why

**R-780 (fb556b23c).** An object holds a trait's two generic functional methods `which[\T extends Shape\](self, x: T)` and `which[\U extends Round\](self, x: U)` as two symbolic instances in one overloaded method (`Constructor.java:388`). The load check reads such a pair in `methodPairValid`, which asks walk's inference whether an instance of one holds the other's declared domain (`methodInstanceHolding`). A method's declared domain, and the arguments that a call of it passes, hold no `self` (`MethodClosure.adjustParameterList`); the generic method's parameters, as the inference reads them, held it (`GenericMethod.getParams`). The inference matched the untyped `self` against the first type and threw: a run with a debug print in `methodInstanceHolding` showed `ts=[T@...:15:1-37] ex=...GenericTraitFunctionalMethodsNestedWalk.fss:11:7-10` for both. By reading, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java:1053-1056` raises 'Parameter needs type for generic resolution' there. So the pair was not read, and the parameter check refused it. `GenericMethod.getParams` (`GenericMethod.java:213-222`) now leaves out a functional method's `self`, as its instances' parameters do. The same inference serves a call: `FunctionalMethod.getApplicableClosure` asks the object's overloaded method, which infers each symbolic instance from the call's arguments, `self` removed (`OverloadedFunction.bestMatchInternal`, `genericOf`). So the fix makes the load check read the pair and the call choose among the two. It also fixes R-1123, whose call failed there (section 6).

**R-1139 (8fa7cfed3).** `object Both extends { Ta, Tb }` inherits `tb[\U extends Number\](y: U)` from `Ta` and `tb[\U extends ZZ32\](y: U)` from `Tb`. `methodPairValid` compared the two without their receivers, found `Tb`'s inside `Ta`'s, and read the pair as valid by the Return Type Rule. The Meet Rule for Dotted Methods reads a dotted method with the trait that provides it (`Specification/advanced/overloading.tex:417-430`): neither `(Ta, U extends Number)` nor `(Tb, U extends ZZ32)` is below the other. `methodPairValid` (`OverloadedFunction.java:1132-1157`) now reads each symbolic instance with its receiver, the type that declares it (`MethodClosure.getDefiner`): one declared domain lies inside the other only where its receiver is below the other's. A pair neither inside the other is refused in the name of the Meet Rule. Walk's message: 'Overloading of tb[
~~~~

## [S26] explorations/compile-ladder/rung-checker-expressions/REPORT.md, "The tests: failing on the base, passing after"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-expressions/REPORT.md#The tests: failing on the base, passing after'`

explorations/compile-ladder/rung-checker-expressions/REPORT.md:27-80, 6150 bytes, cut at 2500.

~~~~
## The tests: failing on the base, passing after

The first launch wrote or promoted the tests and ran them through the harness on the base's code in the worktree at dc5a8bd2c, with only the test files changed, at 17:41:17Z and 17:41:36Z; its first edit of code was at 17:42:38Z and its first build began at 17:45:36Z. Its calls echoed, before the harness command:

    Expected failure: TryFinallyValueCompiled red, its link refused 'Right-hand side has type OR((),ZZ32), but declared type is ZZ32.'
    Expected failure: TypecaseNarrowsVariable red, its link refused 'Any has no getter called asZZ32'
    Expected failure: TypecaseNestedTupleUnderAny red, its typecheck refused 'is unreachable'
    Expected failure: EnsuresOutcomeBound red, its typecheck refused "Variable 'outcome' not found"
    Expected on the base (no fix): XXXTypecaseNestedTupleExcluded green, Saw expected failure 'is unreachable'; XXXOverrideReturnTypeTieNoValueCall green, Saw expected failure 'Ambiguous call to function println'; XXX9af green

`ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests TryFinallyValueCompiled.test TypecaseNarrowsVariable.test TypecaseNestedTupleUnderAny.test XXXTypecaseNestedTupleExcluded.test EnsuresOutcomeBound.test ObjectFieldWithoutType.test XXXOverrideReturnTypeTieNoValueCall.test XXX9af.test`, on the base's code:

    . link ProjectFortress/compiler_tests/TryFinallyValueCompiled ProjectFortress/compiler_tests/TryFinallyValueCompiled.fss:9:15-15:8:
        Right-hand side has type OR((),ZZ32), but declared type is ZZ32.
    . typecheck ProjectFortress/compiler_tests/TypecaseNestedTupleUnderAny ProjectFortress/compiler_tests/TypecaseNestedTupleUnderAny.fss:7:15-31:
        The typecase clause, Pattern at ProjectFortress/compiler_tests/TypecaseNestedTupleUnderAny.fss:7.15, is unreachable.
    . typecheck ProjectFortress/compiler_tests/EnsuresOutcomeBound ProjectFortress/compiler_tests/EnsuresOutcomeBound.fss:5:35-40:
        Variable 'outcome' not found.
    . compile ProjectFortress/compiler_tests/OverrideReturnTypeTieNoValueCall ProjectFortress/compiler_tests/OverrideReturnTypeTieNoValueCall.fss:13:13-27:
        Ambiguous call to function println: of the declarations applicable to an argument of type BottomType, none is more specific than every other: Object->(); (Any, Any)->(); (Any, Any, Any)->(); (Any, Any, Any, Any)->().
     Saw expected failure
    Tests run: 11,  Failures: 8,  Errors: 0

(`Obje
~~~~

## [S27] explorations/compile-ladder/rung-checker-most-specific/REPORT.md, "What changed and why"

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

## [S28] explorations/compile-ladder/rung-checker-ties-imports/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-ties-imports/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-ties-imports/REPORT.md:11-25, 4692 bytes, cut at 2500.

~~~~
## What changed and why

**R-1136, a tie among the unit's own declarations.** The head of a call's resolution kept the first candidate by place for a tie whose candidates were all the unit's own (`top.forall(ofThisUnit)`), leaving the tie to the overloading check, which accepts two generic declarations at excluding bounds. The clause and `ofThisUnit` go (f525b98dc); the clauses for P-60's tie (`tieType`), for a candidate without a declaration and for duplicates stay. Such a tie now reaches 'Ambiguous call', as through an api. `GenericTieInUnitFirstByPlace` became the refusal's test: `compiler_tests/GenericTieInUnitAmbiguous.fss` with two of its pairs and their `g`s, driven by `XXXGenericTieInUnitAmbiguous.test` (`compile_err_contains=Ambiguous call to function f1`), renamed with `git mv`.

The branch had also kept a tie that an override decides. ant testQuick on 2036c734d failed one test of 1902, `compiler_tests/XXXOverrideOverStaticParameterCompiled`: `g(B[\ZZ32\], 17)`, where the generic object `B[\T\]` overrides `A[\T\]`'s `g(self, other: T)` with `override g(self, other: Any)`, was refused 'Ambiguous call to function g ... (A[\T\], T)->String; (B[\T\], Any)->String.' instead of reaching its code-generator wall. The object does not inherit the overridden declaration (traits.tex, "Method Declarations"), so a rule decides the call. d8df33331 adds the clause: of a tie that the other clauses leave, a declaration that another of the tie overrides (the modifier `override`, a declaring type below, `self` at the same position, read from the candidate's index entry, or for a call of a functional method from the trait that its arrow's `self` names, by the declaration's span) gives way, and the one left decides (`Functionals.scala:1037-1092`, `:1279` at d8df33331). It applies only after every other clause, so no call that resolved before resolves otherwise.

**R-1145, the error reported.** `callType`, which judges an attempt's type against the call's context, took the first most specific candidate by place. With `f[\T\](x: T): T` written first, the attempt without the context kept `f[\T\]`'s `Box[\ZZ32\]`, the resolution then took the decided `f[\U\]`, and the binding failed, 'Right-hand side has type ZZ32', so the checker never reached the overloading check. `callType` now takes the decided declaration, by the same `decide` that the resolution reads (`Functionals.scala:1017-1034`, `:1094-1103` at d8df33331; 3de78a011): the attempt with the context keeps `f[\T\]`,
~~~~

## [S29] explorations/compile-ladder/rung-checker-ties-imports/SKEPTIC.md, "The fixes"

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

## [S30] explorations/compile-ladder/climb-batch-38/REPAIR-review.md, "What changed and why"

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

## [S31] explorations/reviews/batch-38-review.md, "Part 1. Conformance"

`facts-extract.sh 'doc:explorations/reviews/batch-38-review.md#Part 1. Conformance'`

explorations/reviews/batch-38-review.md:295-322, 7302 bytes, cut at 2500.

~~~~
## Part 1. Conformance

No departure from a decision of the curator's landed. P-181's rule holds on the compiled path: every tie that no rule decides among a unit's own declarations is a static error. One departure from a record default, fork K1's "the error reported ... that rule's refusal", landed in the merged tree, was caught by the review and repaired in its main shape; a second shape of it stays, unrecorded (finding 1). **One finding bears on an entry he is to decide, judge-review.1; none changes a decision he has made.**

**Finding 1, the one that bears on judge-review.1: a fourth revival test was fitted to the code, and the masking it hides has no row.** Rung K's skeptic's fix `c397e67ba` made a tie at excluding types 'Ambiguous call', by P-181. In `compiler_tests/XXXOverrideReturnTypeNotSubtype.fss`, object `B`'s `override f(self, other: Number): ZZ32` beside trait `A`'s `f(self, other: ZZ32): String` is a set that the overloading check refuses, 'the return type of the overriding declaration ... should be a subtype of the' (`OverloadingChecker.scala:806`). Its call `f(B, 17)` is a tie that P-60's clause types by the intersection `String & ZZ32`, a type with no value; `println` of it is then 'Ambiguous call to function println ... BottomType', a type-check error that stops the checker before the overloading check, so the set's refusal is not reported (K's SKEPTIC.md, "The fixes": 'Tests run: 1904, Failures: 1' on `1832b87e2`) (h). The skeptic respelled the line to `r: String = f(B, 17)` and `println(r)` (`4e874efb3`), the move that the judge ruled wrong for rung K's decision 2, "fitted the tests to the code" (`JUDGE-review.md`, "Rung K was wrong"). The review passed it as a part of the fix; the judge's ruling and the repair named only decision 2's three tests (h). The repair holds only a tie among the unit's own declarations (`Functionals.scala:1291`), and `println`'s declarations are the library's, so `StaticChecker` still adds that error and returns before the overloading check (`StaticChecker.java:257-261`, `:282-287`) (c). So, read in the code and from the skeptic's run, not run here: the program as first written still reports `println`'s ambiguity in place of the override's refusal. R-1286 does not hold it: its other error is unrelated to the tie, and the repair's report reads of it "so the tie's error masks nothing there" (`REPAIR-review.md`, "The points that hold the push"); here the other error comes from the tie's own type (h, i). It is th
~~~~

## [S32] rung-walk-evaluator-small-defects/REPORT.md, "Decisions"

`facts-extract.sh 'doc:rung-walk-evaluator-small-defects/REPORT.md#Decisions'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 413 bytes, about 300 tokens.
Asked for, and where it is:
  doc:rung-walk-evaluator-small-defects/REPORT.md#Decisions  NOT FOUND: no such file: rung-walk-evaluator-small-defects/REPORT.md
Not found (1): doc:rung-walk-evaluator-small-defects/REPORT.md#Deci

## [S33] explorations/compile-ladder/rung-walk-evaluator-small-defects/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-evaluator-small-defects/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-walk-evaluator-small-defects/REPORT.md:11-21, 3975 bytes, cut at 2500.

~~~~
## What changed and why

Each row has its own commit on `wip/rung-walk-evaluator-small-defects`, in the section's order.

1. **R-1006** (`a66192a107`). `Evaluator.forOpExpr`'s postfix case refused an operand that is an exponentiation, 'Syntax Error: an exponentiation should not be immediately followed by a non-expression element.' The branch, the comment sentence that read the specification as refusing `a^b!`, and the helper `isExponentiation` that only it called are deleted (`Evaluator.java:954-969` now). `juxtameaning.tex:150-151` makes a static error only of an exponentiation followed by a subscripting or an exponentiation; its refusal stays (`Evaluator.java:1249`). The other refusal that the section keeps (`:1255-1259`) is not of that rule: it refuses a math primary that ends in an exponentiation where a postfix operator follows, so `a[1]^2!` stays refused, 'an exponentiation should not be immediately followed by a postfix operator.' (skeptic's correction; R-1163, `tests/XXXPostfixAfterSubscriptPower.fss`). The deleted helper also answered true for a postfix application, so `x!!` is no longer refused either; the specification does not refuse it. Test: `PostfixAfterExponentiation` (promoted from `XXXPostfixAfterExponentiation`), `n^2!` is 1009 and `n^T!` 1103, the compiled path's values in R-1006.
2. **R-1068 and R-1065** (`9b5488b4e0`). `forTypecase` paired a pattern's collected names with the elements from the first, and bound a single name to the whole value. Now, where the clause has no name, its pattern is a tuple (no type name, more than one binding: `isTuplePattern`, `Evaluator.java:1485-1488`) and the value an `FTuple`, `bindByPosition` (`:1492-1509`) binds each plain pattern's name to the element at its position, binds no name for a type pattern, and binds a nested pattern inside its element (`bindNested`, `:1511-1517`). A pattern that is no tuple keeps today's binding of a single name to the whole value. Tests: `TypecaseTypeOnlyElementWalk` (promoted from `XXXTypecaseTypeOnlyElementWalk`); `TypecaseTupleArmMixedBinderWalk`, whose first assert now asserts the element. R-1064, whether an undeclared name in a tuple arm is a binder, is not settled by this: the test keeps today's reading of that form.
3. **R-1022 and R-1024** (`836dba2d5e`). `LHSEvaluator.forLValue` stored the array that `libraryArray` builds with `putValue`. It now refuses it where `!outerType.typeMatch(theArray)`, with `forVarDecl4`'s message (`LHSEvaluator.java:206-215`), and bi
~~~~

## [S34] explorations/compile-ladder/rung-kind-env-generic/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-kind-env-generic/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-kind-env-generic/REPORT.md:9-17, 3698 bytes, cut at 2500.

~~~~
## What changed and why

Three edits of `CodeGen.java`, at commit `18d5b51578` (tests first in `33f3e89713`):

1. **The constructor** (`CodeGen.java:498-502`). For each type of the component, the code generator reads the methods that the type inherits, to find the functional methods it must emit for it (`STypesUtil.properlyInheritedMethodsNotIdenticallyCovered`). It read them with the component's analyzer, whose kind environment holds no static parameter. Where a supertype's `comprises` clause lists a type at a `where`-clause variable, the subtype test that compares two inherited methods' owners opens that variable and compares it with the type's own parameter (`TypeAnalyzer.pSubInner`, `scala_src/types/TypeAnalyzer.scala:208` and `:225`, through `:281` and `:298`), and the lookup of that parameter stops: `TypeAnalyzer.scala:1102`. The edit reads them with the type's static parameters and `where` clause in the kind environment. This is R-812's site (`P812b`, below: 'Y is not in the kind env', `Y` the object `Ci`'s own parameter).
2. **A generic function's or generic method's body** (`GenericMethodBodyMakerFnDecl.generateGenericMethodBody`, `CodeGen.java:2749-2756`). The template's body was compiled by a `CodeGen` whose analyzer held only the enclosing trait's or object's parameters, never the function's own. The edit compiles it in a nested `CodeGen` whose analyzer holds the declaration's static parameters and `where` clause; for a generic method the declaration is `convertGenericMethodToClosureDecl`'s, whose parameters are the receiver's parameter, the method's own and the trait's (`CodeGen.java:2890-2893`). Behind the constructor's wall stood this one: a dotted call, in a generic body, of a member of a type below a `where`-clause `comprises`, at a type that names the function's parameter, stops in `methodsNamed` (`CodeGen.java:7077`), from `callTakesTupleBoxed` (`P812g`, below), the path that F-34 names behind `ArrayList` (`genericMethodTakesOneParameter` reaches `methodsNamed` too).
3. **`forTypecase`** (`CodeGen.java:2541-2546`, new members `namesTupleElements` and `bindElementsAndGenerateClauseBody` at `:2578-2610`). The code generator bound a clause's own name (`x: T =>`, R-351's repair) but left unbound the names of a clause's tuple pattern, `(a': T, b': U) =>`. A read of such a name fell to `forVarRef`'s fresh-import path, which treats the name as a top-level variable and normalizes its type (`CodeGen.java:6941`): in a generic function, where the t
~~~~

## [S35] explorations/compile-ladder/rung-boolean-equivalence/REPORT.md, "R-184's own program, and the other programs"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-boolean-equivalence/REPORT.md#R-184's own program, and the other programs'`

explorations/compile-ladder/rung-boolean-equivalence/REPORT.md:103-130, 2702 bytes, cut at 2500.

~~~~
## R-184's own program, and the other programs

R-184's program, `a ≡ b` for two `Pt(1)` of `object Pt(x: ZZ32)` (the planner's `P35EqvObjectWalk` but its name), on `6ca6cee9f7` (`bin/fortress EqvObjectsRow184.fss`, a private caches folder):

    com.sun.fortress.exceptions.ProgramError: .../EqvObjectsRow184.fss:7:11-15:
    Unification error: Closure/Constructor for EQV param 1 (a:Boolean) got arg Pt of type Pt

A dispatch error, walk's form of a type error, in place of the InterpreterBug, as fork E1 says. The compiled path refuses the same program statically, against the one library (`FORTRESS_LIBRARY=one bin/fortress compile EqvObjectsRow184.fss`) and against the prelude alike:

    Could not check call to operator EQV
    - (Boolean, Boolean)->Boolean is not applicable to an argument of type (Pt, Pt).

The program over AplCore, in the worktree's scratch and not kept, with `FORTRESS_SOURCE_PATH` as `explorations/apl/rung-1/Rung1.fss:9-11` gives it, on the final tree: `println(≢ x)`, `println(x ≡ x)`, `println(x ≡ y)` for `x: RR64 = 3.0`, `y: RR64 = 4.0`, then `println(t EQV f)` and `println(t NEQV f)`.

- With an empty private caches folder, walk refuses at load an overload pair that is not mine: `StandardPartialOrder`'s `<` (`Library/FortressLibrary.fss:231`) beside AplCore's `<` over two `Array3` (`explorations/apl/base/AplCore.fss:1404-1405`), 'fails the Meet Rule', from `BuildTopLevelEnvironments.for_RewriteFnOverloadDecl` (`-debug stacktrace`). This is walk's cold-cache overload check (R-342), which the APL experiments record for the first component that imports `AplCore` directly (`explorations/apl/gaps.md:158`, their row 82; rows 97 and 98).
- With the same folder filled, the same command prints:

      1.0
      1.0
      0.0
      false
      true

  The first three are the base's, '1.0', '1.0' and '0.0' (the section's run before the launch); `false` is `t EQV f` and `true` is `t NEQV f`. AplCore's seven infix `≡` over `RR64`, `Vector` and `Matrix` (`explorations/apl/base/AplCore.fss:207-224`) and its prefix `≢` (`:226-228`) load beside the library's two: a prefix and an infix declaration differ in their number of parameters, and `Boolean`, a value object, excludes `RR64` and the array traits.

An undeclared chaining operator, on my tree (the edit does not reach it): `println(a APPROX b)` for two `Pt(1)` (`bin/fortress UndeclaredChainOp.fss`), rc 1, '** bug! Expect all oprefs to be top level APPROX'; compiled, against the prelude an
~~~~

## [S36] explorations/apl/mg/NOTES-swap.md, "Departures, each with its evidence"

`facts-extract.sh 'doc:explorations/apl/mg/NOTES-swap.md#Departures, each with its evidence'`

explorations/apl/mg/NOTES-swap.md:120-195, 5471 bytes, cut at 2500.

~~~~
## Departures, each with its evidence

1. **The four constructors stay.**  The review calls `vec`, `zeros`, `keys`,
   `mat` habits, and they are; but `FlatData2` is FlatData with its import
   line changed and nothing else, and its loaders call `zeros`, `keys` and
   `vec`; `AplMg` calls `mat` and `keys`; the model and the check call `zeros`
   and `keys`.  Dropping them means rewriting FlatData's body, which the brief
   excludes.
2. **The matrix `transpose` stays.**  The review calls it a habit because the
   library's `m.t()` spells it.  In this base it is forced: the grammar's `⍉`
   rule writes `transpose((r))` around an arbitrary expression
   (`AplMgSyntax.fsi:253`), and `^T` may not follow a call (R-144, R-158).
   The model's `^T` pair is over it, as C4 has it.
3. **The `Diag` product stays an operator**, per the brief and R-291: the
   `Matrix`-view form costs 13x at n = 16 and 54x at n = 64.
4. **The dyadic row lift takes its rank pair back.**  The sketch merges the two
   ranks into one index-generic declaration with a `typecase`; a shape can only
   be named inside a rank, so stating "the two arrays have one shape" costs the
   merge.  The monadic lift, which has nothing to agree with, keeps the sketch's
   single declaration and its `typecase`.
5. ~~**The elementwise `×` and `/` do NOT state their shape agreement.**~~
   **CLOSED, same day, by Pavol's decision: they do.**  Their two arrays must
   agree, but the sizes are not in the index type, so stating it means
   rank-specialising.  Both routes were probed, cold:
   - the specialised declaration BESIDE the index-generic one, in one component,
     is refused (`elemwise_nat_probe.fss`, `checks/elemwise_nat_probe.out.0`):
     `BY[\T extends FortressLibrary.Number,nat n,nat d\](a:Matrix[\T,n,d\],b:Matrix[\T,n,d\]):Matrix[\T,n,d\] … and BY[\T extends FortressLibrary.Number,I\](a:Array[\T,I\],b:Array[\T,I\]):Array[\T,I\] … have parameters with generic type, at least one pair of parameters must have excluding types`
     (ledger R-159, now with the element-generic bound);
   - the three ranks with shared nats and NO index-generic declaration are
     accepted and all three run (`elemwise_rank_probe.fss`,
     `checks/elemwise_rank_probe.out`: `rank 1 4.0 rank 2 25.0 rank 3 121.0`).

   Pavol's decision: state the agreement, "the way the six product and lift
   declarations already do", even at three declarations per operator instead of
   one index-generic one.  So the index-generic `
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

## [S38] explorations/compile-ladder/rung-checker-expressions/SKEPTIC.md, "Finding 1, a defect of the change: R-1128's rebinding at an intersection breaks programs the base runs (fixed, contested)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-expressions/SKEPTIC.md#Finding 1, a defect of the change: R-1128's rebinding at an intersection breaks programs the base runs (fixed, contested)'`

explorations/compile-ladder/rung-checker-expressions/SKEPTIC.md:92-122, 5181 bytes, cut at 2500.

~~~~
### Finding 1, a defect of the change: R-1128's rebinding at an intersection breaks programs the base runs (fixed, contested)

cee49adc0 rebinds the variable in every clause that narrows it, at the meet of its type and the clause's. Where that meet is an intersection, the compiled path today cannot hold it. On 8d72ef89c (`diff.sh prelude P`, from the probe folder):

    SkTcParamBound (X extends Shape, `typecase x of Marked => x.name()`):
      new compile: 'No such method AND(Marked,X).name.'   old: compiles, runs 'marked square', 'plain'   walk: the same
    SkTcSelfLocal (`me = self` in Shape, `typecase me of Marked => me.name() || " marked"`):
      new compile: 'No such method AND(Marked,Shape).name.'   old and walk: 'marked square marked', 'shape'
    SkTcParamReturned (`returned[\X extends Shape\](x: X): X = typecase x of Marked => x else => x end`):
      new run: 'java.lang.VerifyError: Bad return type ... Type 'SkTcParamReturned$Marked' ... is not assignable to 'SkTcParamReturned$MarkedSquare''   old and walk: 'marked square'
    SkTcTraitMeetGeneric (s: Shape, `Marked => ident(s).name()`):
      new run: 'java.lang.Error: Unable to read serialized data for Intersection??'   old and walk: 'marked square'

The mechanisms are R-1072 (`traitTypesCallable` drops a type parameter's or a self type's conjunct, `impls/Common.scala:96-97`), R-1067 (the code generator stores the binder at the clause's type, `CodeGen.java`, `bindAndGenerateClauseBody`) and R-559 (an intersection type in a closure or an instance), none in the section's files. The ways: (a) rebind only where the clause's type is strictly below the variable's, so the binder's type is the clause's type, as the code generator stores it; (b) skip only a variable of a type parameter or a self type, which leaves SkTcTraitMeetGeneric dying; (c) add the bound's conjuncts to the meet, a device that works around R-1072 in another row's place. I took (a): `checkClause`, `Misc.scala:346-349`. It keeps `v: Any` at `ZZ32`, R-1128's own case and the seventeen suite programs' clauses, and R-460's `c: Cond` at `Rel[\E\]`; it gives back the base's refusal of the worker's probe `TypecaseNarrowTraits` (`s.mark()` for `s: Shape` at `Marked`) and of SkTcGenericMeet (`x + 1` for an unbounded `X` at `ZZ32`), which R-1294 now holds with `XXXTypecaseNarrowsToIntersection`.

Tests, each echoed and seen red through the harness on 8d72ef89c before my edit (`ONE_JVM=1 .../junit.sh skhead ProjectFortress/compiler_tests Typ
~~~~

## [S39] explorations/compile-ladder/rung-codegen-fields-verification/REPORT.md, "R-1250"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-codegen-fields-verification/REPORT.md#R-1250'`

explorations/compile-ladder/rung-codegen-fields-verification/REPORT.md:52-79, 3552 bytes, cut at 2500.

~~~~
### R-1250

The section's test: a helper class of its own under `nativeHelpers/` with a public method of a `Class<?>` parameter, its `XXX` compile test keyed on the method's name. Built so (the helper's build, no fix), the compile failed another way: the import refuses the class before the wrapper generator runs (`junit.sh base1250 ProjectFortress/compiler_tests XXXNativeHelperPublicUnmappedMessage.test`, 2026-12-07T19:14:57Z):

    java.lang:0:0:
        Attempt to import an API not in the repository: java.lang
    java.lang:0:0:
        Class is undefined.
     Saw failure, but did not satisfy compile_err_contains; expected

Probes with a scratch helper class on the class path (`java -cp <scratch classes>:<class path> com.sun.fortress.Shell compile`) showed which forms reach `toImplFFFF`: a package-private method over `Class<?>`, and a public method over a class of the helper's own package, the helper class itself among them, give 'No Fortress type (yet) for foreign Java type descriptor ...'; a public method over `Thread` fails at the import as `Class<?>` does. So the helper became `publicUnmappedHelperOps` with a public `isOps(publicUnmappedHelperOps)`, and the test failed as the row says (`junit.sh base1250b ...`, 19:18:22Z):

    . compile ProjectFortress/compiler_tests/NativeHelperPublicUnmappedMessage java.lang.Error: No Fortress type (yet) for foreign Java type descriptor 'Lcom/sun/fortress/nativeHelpers/publicUnmappedHelperOps;'
     Saw failure, but did not satisfy compile_err_contains; expected
    publicUnmappedHelperOps.isOps
    1) ...NativeHelperPublicUnmappedMessage(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile

The fix named the method (235f21f48), and the test passed alone ('Saw expected failure', the message ending 'a parameter of the method com.sun.fortress.nativeHelpers.publicUnmappedHelperOps.isOps'), red on a deliberate fix (the binding moved to `privateHelperOps.twice`: 'Saw wrong failure. compile'). But `ant testQuick` at 235f21f48 failed: `CompilerJUTest` 'Tests run: 1926, Failures: 217', every failure after the first of the two new tests to run, each link reporting that test's refusal. One JVM reproduces it (`fortress junit XXXNativeHelperJavaLangUnmappedImport.test FunctionalMethodComprisedObjectLink.test`): the second test's link prints the first's 'Class is undefined.' and fails. A refused Java import stays in its JVM (R-1299), so no gated test of the refusal can pass beside others, and the ro
~~~~

## [S40] explorations/compile-ladder/rung-checker-overriding-export/SKEPTIC.md, "Findings and fixes"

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
