<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that d503b733f..7e6b5c1ac added, changed or removed (the batch 39, landed at ed7fe1a9a, and the landing's own steps to 7e6b5c1ac), written by evidence.py. -->

# The entries that the range changed

- The batch, d503b733f..ed7fe1a9a: 20 entries: F-53, F-75, F-119, F-136, F-240, F-273, F-282, F-365, F-370, F-376, F-378, F-436, F-443, F-449, F-450, F-451, F-452, F-453, F-454, F-455
- After the landing, ed7fe1a9a..7e6b5c1ac: 0 entries
- Now over 600 characters: 20 of 20: F-53, F-75, F-119, F-136, F-240, F-273, F-282, F-365, F-370, F-376, F-378, F-436, F-443, F-449, F-450, F-451, F-452, F-453, F-454, F-455

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-53, changed

- Size: at the base 1906 characters; at the landing 1904 characters; now 1904 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 38c's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 38c's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

Now:

- F-53 **At the last landed gate, climb batch 39's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 39's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-09 05:21Z · rewritten · by climb batch 39 commit stage: climb batch 39's gate: compile-ladder/climb-batch-39/gate/distance.txt line 2 (#total 0) and line 12 (#crash none), compile-ladder/climb-batch-39/gate/checker-count.txt line 16 (#total 0) and line 18 (#crash none); the batch number in the title and the evidence

## F-75, changed

- Size: at the base 2586 characters; at the landing 3067 characters; now 3067 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-75 **The compiled checker checks the Return Type Rule over every instance of two overloads, and a positional rule for two generic declarations in the more-specific relation.** The positional rule: when the two declare as many static parameters of their own, those parameters agree in kind by position, and the more specific return type is a subtype of the other once the other's parameters are read as its own by position. The equal-count scope and the comparison of kinds are the rung's choices, which the curator has not decided (`rung-return-type-rule/decision-record.md` section 2). Whether the positional rule stays, as P-45 keeps it, or goes, as the POPL 2019 paper's [Return-Test], which has no such rule, and the specification's revision box ("not a rule of the language", `Specification/advanced/overloading.tex:644-645`) have it, is the curator's to decide (F-174, the section's conflict with P-45). It builds P-45. The Return Type Rule sets aside every instance whose domain is `Bottom`: the type group's 2011 paper reads it "for every instance U → V of σ∧ with U ≢ Bottom" (`Papers/Types/overloading-check.tick:166-180`), and P-45 checks it over every instance that the argument types allow. The checker builds that only in part: it leaves out the instances of the less specific declaration whose domain cannot meet the other's only where the less specific declaration has a type parameter as a whole parameter type and the more specific one has an object type there (`rung-return-rule-object/REPORT.md`, "Decisions", item 2). So the rule accepts `ident[\T\](x: T): T` beside `ident(x: Circle): Circle`, `Circle` an object, and the pair runs (F-376). At a tuple of object types the rule still compares the instances that cannot meet, and wrongly refuses `ident[\T\](x: T): T` beside `ident(x: (Circle, Circle)): (Circle, Circle)` (R-1048). In the interpreter's library, with the built-in number types merged with their objects (P-178, F-379), the two rules refuse no pair: the distance holds no return-type or overloading error (F-53). Gated by `compiler_tests/OverloadGeneric*`, `OverloadBoundNamesForced` and `OverloadReturnObjectDomain`, which accept; `XXXOverloadReturnEveryInstance`, `XXXOverloadReturnObjectDomainOtherType`, `XXXOverloadGenericObjectDomainByPosition` and `XXXOverloadPermutedStaticParams`, which pin the two rules' right refusals; and `XXXOverloadReturnTupleDomain`, which pins R-1048's. Detail: `compile-ladder/rung-return-type-rule/decision-record.md` sections 1 and 2; `compile-ladder/rung-return-rule-object/REPORT.md`, "What changed and why".

Now:

- F-75 **The compiled checker checks the Return Type Rule over every instance of two overloads, and a positional rule for two generic declarations in the more-specific relation.** The positional rule: when the two declare as many static parameters of their own, those parameters agree in kind by position, and the more specific return type is a subtype of the other once the other's parameters are read as its own by position. The equal-count scope and the comparison of kinds are the rung's choices, which the curator has not decided (`rung-return-type-rule/decision-record.md` section 2). Whether the positional rule stays, as P-45 keeps it, or goes, as the POPL 2019 paper's [Return-Test], which has no such rule, and the specification's revision box ("not a rule of the language", `Specification/advanced/overloading.tex:644-645`) have it, is the curator's to decide (F-174, the section's conflict with P-45). It builds P-45. The Return Type Rule sets aside every instance whose domain is `Bottom`: the type group's 2011 paper reads it "for every instance U → V of σ∧ with U ≢ Bottom" (`Papers/Types/overloading-check.tick:166-180`), and P-45 checks it over every instance that the argument types allow. The checker builds that only in part: it leaves out the instances of the less specific declaration whose domain cannot meet the other's only where the less specific declaration has a type parameter as a whole parameter type and the more specific one has an object type there (`rung-return-rule-object/REPORT.md`, "Decisions", item 2). So the rule accepts `ident[\T\](x: T): T` beside `ident(x: Circle): Circle`, `Circle` an object, and the pair runs (F-376). At a tuple of object types the rule still compares the instances that cannot meet, and wrongly refuses `ident[\T\](x: T): T` beside `ident(x: (Circle, Circle)): (Circle, Circle)` (R-1048). The positional rule compares a size parameter with a type parameter as a difference of kinds, so a sized declaration `[\T, nat n\]` more specific than the unsized scalar block's `[\T, I extends Index\]` is refused, 'should correspond position by position', while `Matrix`'s `[\T, nat n, nat m\]`, three against two, is not compared; it is why the library's scalar extension keeps a `Vector`'s size nowhere (R-1342; `compile-ladder/rung-library-scalar-float/REPORT.md`, section 4). In the interpreter's library, with the built-in number types merged with their objects (P-178, F-379), the two rules refuse no pair: the distance holds no return-type or overloading error (F-53). Gated by `compiler_tests/OverloadGeneric*`, `OverloadBoundNamesForced` and `OverloadReturnObjectDomain`, which accept; `XXXOverloadReturnEveryInstance`, `XXXOverloadReturnObjectDomainOtherType`, `XXXOverloadGenericObjectDomainByPosition` and `XXXOverloadPermutedStaticParams`, which pin the two rules' right refusals; and `XXXOverloadReturnTupleDomain`, which pins R-1048's. Detail: `compile-ladder/rung-return-type-rule/decision-record.md` sections 1 and 2; `compile-ladder/rung-return-rule-object/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-09 03:52Z · rewritten · from `explorations/compile-ladder/rung-library-scalar-float/REPORT.md`, "4. R-1342's `Vector` half: P-45's positional rule" · by climb batch 39 gather: rung L's record, its note on the positional rule (cites [S1])

Report sections that the entry cites: [S2] `rung-return-rule-object/REPORT.md`, "Decisions"; [S3] `compile-ladder/rung-return-rule-object/REPORT.md`, "What changed and why".

## F-119, changed

- Size: at the base 931 characters; at the landing 1551 characters; now 1551 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-119 **The library's scalar extension is eight generic declarations: `+`, `-`, `MIN` and `MAX` between an `Array[\T,I\]` and a scalar `T`, in both orders.** `T` is bounded by `Number` and `AdditiveGroup[\T\]` for `+` and `-`, by `Number` and `StandardMin[\T\]` for `MIN`, and by `Number` and `StandardMax[\T\]` for `MAX`; `I` is bounded by `Index`. The bounds are read in `Library/FortressLibrary.fsi`. Gated by `tests/ArrayScalarExtension.fss` and `tests/ArrayOperatorsBesideLibrary.fss`. The second imports the fixture `test_library/ArrayOperatorVocabulary`, which declares two overloads each of `MINMAX`, `+` and juxtaposition over the library's arrays. Walk checks such overloads against the library's only on a cold cache (F-269). So a pass of that test shows that they coexist with the library only if the run started from an empty cache. Detail: `reviews/library-scalar-extension-review.md`, change 1, the block's origin.

Now:

- F-119 **The library's scalar extension is sixteen generic declarations: `+`, `-`, `MIN` and `MAX` between an `Array[\T,I\]` and a scalar `T`, in both orders, answering the unsized `Array[\T,I\]`, and the same four between a `Matrix[\T,n,m\]` and a `T`, in both orders, answering the sized `Matrix[\T,n,m\]`.** At `Array`, `T` is bounded by `Number` and `AdditiveGroup[\T\]` for `+` and `-`, by `Number` and `StandardMin[\T\]` for `MIN`, and by `Number` and `StandardMax[\T\]` for `MAX`; `I` is bounded by `Index`. At `Matrix`, `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, with `StandardMin[\T\]` for `MIN` and `StandardMax[\T\]` for `MAX`. The same four at a `Vector[\T,n\]` are not declared: P-45's positional rule refuses them beside the unsized block (R-1342; F-75). The bounds are read in `Library/FortressLibrary.fsi`. Gated by `tests/ArrayScalarExtension.fss`, `tests/ArrayOperatorsBesideLibrary.fss`, `one_library_tests/SizedScalarExtensionChecked` and `tests/SizedScalarExtensionWalk.fss`. The second imports the fixture `test_library/ArrayOperatorVocabulary`, which declares two overloads each of `MINMAX`, `+` and juxtaposition over the library's arrays. Walk checks such overloads against the library's only on a cold cache (F-269). So a pass of that test shows that they coexist with the library only if the run started from an empty cache. Detail: `reviews/library-scalar-extension-review.md`, change 1, the block's origin; the `Matrix` four, `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-09 03:52Z · rewritten · from `explorations/compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why" · by climb batch 39 gather: rung L's record: the block is sixteen declarations since R-1342's Matrix half, in its words (cites [S4])

Report sections that the entry cites: [S4] `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

## F-136, changed

- Size: at the base 1864 characters; at the landing 1912 characters; now 1912 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-136 **The compiled dispatcher calls a generic arm at static arguments that it takes from a template dispatcher's own static parameters or from the argument's run-time value.** A generic top-level function that is an arm of a template dispatcher is called at the dispatcher's static parameters, by position, where it has as many static parameters as the dispatcher and each of the dispatcher's is a type. Otherwise, by reading of `OverloadSet`, the dispatcher reads the arm's static arguments from the argument's run-time value. An arm whose static parameter has a bound that is a generic type at fixed arguments, as `f[\A extends Vctr[\ZZ32,3\]\](a: A)`, dispatches compiled (`compiler_tests/NatBoundDisp`; `TypeBoundDisp` at a type). Limits: this is not measured for a count that differs, or for a dispatcher with a `nat`, `int`, `bool` or `opr` parameter (F-45: by reading, not built for an `opr` or `nat` parameter); and the arm's own kinds are not checked, so an arm with a `nat` parameter at a dispatcher's type parameter is not guarded out (by reading; R-499). Where one arm is more specific than another but does not line up with the dispatcher position by position, the less specific arm can run, and the checker accepts such arms where their return types agree (R-499). Generic dotted methods whose arms rename their static parameters (R-495), and a generic declaration beside a plain one reached through an argument of static type `Any` at a program's object (R-496), die with `ClassCastException`, on an arm's static parameter left unrewritten. Where the argument is a `ZZ32`, the second form runs, since the run time and static code name the type alike, by its payload class (F-388; `compiler_tests/GenericBesidePlainZZ32.test`). Gated by `compiler_tests/Dispatch*ArmRungG`. Detail: `compile-ladder/rung-generic-runtime/REPORT.md` sections 7 and 9.

Now:

- F-136 **The compiled dispatcher calls a generic arm at static arguments that it takes from a template dispatcher's own static parameters or from the argument's run-time value.** A generic top-level function that is an arm of a template dispatcher is called at the dispatcher's static parameters, by position, where it has as many static parameters as the dispatcher and each of the dispatcher's is a type. Otherwise, by reading of `OverloadSet`, the dispatcher reads the arm's static arguments from the argument's run-time value. An arm whose static parameter has a bound that is a generic type at fixed arguments, as `f[\A extends Vctr[\ZZ32,3\]\](a: A)`, dispatches compiled (`compiler_tests/NatBoundDisp`; `TypeBoundDisp` at a type). Limits: this is not measured for a count that differs, or for a dispatcher with a `nat`, `int`, `bool` or `opr` parameter (F-45: by reading, not built for an `opr` or `nat` parameter); and the arm's own kinds are not checked, so an arm with a `nat` parameter at a dispatcher's type parameter is not guarded out (by reading; R-499). Where one arm is more specific than another but does not line up with the dispatcher position by position, the less specific arm can run, and the checker accepts such arms where their return types agree (R-499). Generic dotted methods whose arms rename or reorder their static parameters, and a generic declaration beside a plain one reached through an argument of static type `Any`, run: the dispatcher casts such an arm's answer to its range (F-376; `compiler_tests/DispatchMethodArmRungG`, `compiler_tests/GenericBesidePlainStatic`). Where the argument is a `ZZ32`, the second form runs, since the run time and static code name the type alike, by its payload class (F-388; `compiler_tests/GenericBesidePlainZZ32.test`). Gated by `compiler_tests/Dispatch*ArmRungG`. Detail: `compile-ladder/rung-generic-runtime/REPORT.md` sections 7 and 9.

History blocks of the range:

- Written by the gather: 2026-12-09 03:50Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why" · by climb batch 39 gather: rung P's record: R-495 and R-496 run, in its words (cites [S5])

## F-240, changed

- Size: at the base 710 characters; at the landing 708 characters; now 708 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 70 s and its distance stage 122 s at the last landed gate, climb batch 38c's.** The count table records no seconds, so its time is read from the file times of the gate's log. The distance table's `#seconds` row gives 122 s, 78 s of them for `FortressLibrary`. The distance stage started at a load of 0.22, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load. Source: the file times of the gate's log, and `compile-ladder/climb-batch-38c/gate/distance.txt`. Detail: `reviews/batch-16-review.md`, section 2, for the load.

Now:

- F-240 **The checker's count stage takes about 70 s and its distance stage 153 s at the last landed gate, climb batch 39's.** The count table records no seconds, so its time is read from the file times of the gate's log. The distance table's `#seconds` row gives 153 s, 99 s of them for `FortressLibrary`. The distance stage started at a load of 0.27, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load. Source: the file times of the gate's log, and `compile-ladder/climb-batch-39/gate/distance.txt`. Detail: `reviews/batch-16-review.md`, section 2, for the load.

History blocks of the range:

- Written by the commit stage: 2026-12-09 05:21Z · rewritten · by climb batch 39 commit stage: climb batch 39's gate: compile-ladder/climb-batch-39/gate/distance.txt line 13 (#seconds 153 FortressLibrary 99) and line 14 (#machine, load at start 0.27); the count stage about 70 s from the file times of the gate's log (checker-count/javac.txt 05:14:51 to run.txt 05:16:03, 72 s), step 7's log written before the stage's start

## F-273, changed

- Size: at the base 1283 characters; at the landing 1284 characters; now 1284 characters, over 600.
- Section now: "The specification and the repository's lineage".

At the base:

- F-273 **The specification gives the run-time instance of a generic declaration that dispatch reaches, and that the static call did not select, by the POPL 2019 paper's rule.** It builds P-48. A declaration that the static call selected runs at the instance inferred for the call (F-173). Where an argument's value fixes a type parameter, as a value of `Tag[\X\]` fixes `X`, the rule and both paths agree. Where a type parameter is a parameter's whole type, the argument's run-time type only bounds it from below. The rule then gives it its declared bound, narrowed by what the call's static type requires of the return type. The dispatch paragraph's callout says that both paths take the argument's run-time type there instead. Walk always will, since it has no static types (P-48). The compiled path does so too, an open defect (R-538, the expected failure `compiler_tests/XXXGenericInstanceUnfixed`). The callout also says that the compiled path does not run the paragraph's second example, a generic declaration beside a plain one, reached through an argument of static type `Any` (R-496). Detail: `Specification/basic/overloading.tex`, section "Overloading Resolution", its `revival-dispatch` callout; `compile-ladder/rung-spec-overloading/decision-record.md` sections 5 and 6.

Now:

- F-273 **The specification gives the run-time instance of a generic declaration that dispatch reaches, and that the static call did not select, by the POPL 2019 paper's rule.** It builds P-48. A declaration that the static call selected runs at the instance inferred for the call (F-173). Where an argument's value fixes a type parameter, as a value of `Tag[\X\]` fixes `X`, the rule and both paths agree. Where a type parameter is a parameter's whole type, the argument's run-time type only bounds it from below. The rule then gives it its declared bound, narrowed by what the call's static type requires of the return type. The dispatch paragraph's callout says that both paths take the argument's run-time type there instead. Walk always will, since it has no static types (P-48). The compiled path does so too, an open defect (R-538, the expected failure `compiler_tests/XXXGenericInstanceUnfixed`). The compiled path runs the paragraph's second example, a generic declaration beside a plain one, reached through an argument of static type `Any` (`compiler_tests/GenericBesidePlainStatic`). Detail: `Specification/basic/overloading.tex`, section "Overloading Resolution", its `revival-dispatch` callout; `compile-ladder/rung-spec-overloading/decision-record.md` sections 5 and 6.

History blocks of the range:

- Written by the gather: 2026-12-09 03:50Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why" · by climb batch 39 gather: rung P's record: the callout's sentence on R-496 corrected by the gather, so the entry says the compiled path runs the example (cites [S5])

Report sections that the entry cites: [S6] `Specification/basic/overloading.tex`, "Overloading Resolution".

## F-282, changed

- Size: at the base 4018 characters; at the landing 4204 characters; now 4204 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-282 **The compiled export check matches each member of an api with a component member of the same name and header, or a function with a wider declaration that covers it.** It matches a field by its name, its modifiers other than `var` and its type, and an object's value parameters by their names in order, their modifiers other than `var` and their types; a function's parameter names do not count. It takes a value parameter written `var` in the component, as the team's library writes `object OneShot( var canTryIt : Boolean )` (`Library/OneShotFlag.fss:15`) and the team's parser refuses `var` in an api (R-838); the export rule's "same header" is owed that exception (R-844). An api field that is not `hidden` is also met by a component getter of its name and type with no parameters, and one written `settable` or `var` by that getter and a setter of its name that takes the field's type; a `hidden` field is met by a field only. Two `bool` static arguments match by value where both are literals and by name where both name a parameter, and two `opr` ones by their operator; two `dim` or two `unit` ones never match (R-26, dimensions and units not built). It matches a top-level variable by its type, its mutability, which `var` or `:=` gives, and its other modifiers. It reads every top-level operator under its declared name (F-287). It asks the component to declare each api member written `abstract`, at its header, with a body or without one, and an abstract getter also by a field of its name and type that is neither `hidden` nor `private` (F-297); it compares the component's abstract members against the api's. A declaration of a function covers another of its name where its parameter type is strictly wider, the pair meets the Return Type Rule (the covered declaration's return type below the covering one's), and its return type lies below the covered one's, as `Specification/basic/components/source-code.tex` asks of each satisfying declaration (`ExportChecker.coveredBy`); the code generator reads the same cover (F-444, a compiled call of an api's uncovered declaration). Limits: where either declaration has static parameters, only the Return Type Rule's clause is read (`ExportChecker.returnBelow`), so an api's generic `f[\T\](x: T): Object` covers its `f(x: ZZ32): ZZ32`, a component that declares the generic alone compiles, where the plain pair is refused, and an importer's `f(3)` dies, 'NoSuchMethodError', observed in a run on both libraries; no reading of the cover allows it, since `Object` is below `ZZ32` at no instance (R-1332). It builds P-182's cover. Gated by `compiler_tests/XXXExportMemberName`, `XXXExportFieldName`, `ExportVarFieldMatchesField`, `ExportVarObjectParameter`, `XXXExportValueParameterNames`, `XXXExportValueParameterNamesSwapped`, `ExportFieldByGetter`, `ExportFieldByGetterRead`, `ExportSettableFieldByAccessors`, `XXXExportSettableFieldGetterOnly`, `ExportBoolStaticArg`, `ExportOprStaticArg`, `XXXExportBoolStaticArgDiffers`, `TopLevelVarByAssignExport`, `ExportComprisesEllipsisAbstract`, `ExportAbstractMemberDefined`, `XXXExportAbstractMemberAbsent`, `XXXExportAbstractMemberOtherHeader`, `ExportAbstractMemberBodyless`, `ExportAbstractGetterField` and `XXXExportCoverWiderReturn`, and by the distance stage's per-site list. Detail: `compile-ladder/rung-export-align/REPORT.md` sections 1, 5 and 6; `compile-ladder/rung-export-last/REPORT.md` sections 1 and 2; `compile-ladder/rung-string-members/REPORT.md` section 5; `compile-ladder/rung-abstract-declared/REPORT.md` sections 1 and 5; `compile-ladder/rung-checker-small-gaps/REPORT.md`, "What changed and why", item 4; `compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why"; the cover, `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why", step 3, and its gap at static parameters, "11. Defects and their homes"; the generic cover's runs, `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333".

Now:

- F-282 **The compiled export check matches each member of an api with a component member of the same name and header, or a function with a wider declaration that covers it.** It matches a field by its name, its modifiers other than `var` and its type, and an object's value parameters by their names in order, their modifiers other than `var` and their types; a function's parameter names do not count. It takes a value parameter written `var` in the component, as the team's library writes `object OneShot( var canTryIt : Boolean )` (`Library/OneShotFlag.fss:15`) and the team's parser refuses `var` in an api (R-838); the export rule's "same header" is owed that exception (R-844). An api field that is not `hidden` is also met by a component getter of its name and type with no parameters, and one written `settable` or `var` by that getter and a setter of its name that takes the field's type; a `hidden` field is met by a field only. Two `bool` static arguments match by value where both are literals and by name where both name a parameter, and two `opr` ones by their operator; two `dim` or two `unit` ones never match (R-26, dimensions and units not built). It matches a top-level variable by its type, its mutability, which `var` or `:=` gives, and its other modifiers. It reads every top-level operator under its declared name (F-287). It asks the component to declare each api member written `abstract`, at its header, with a body or without one, and an abstract getter also by a field of its name and type that is neither `hidden` nor `private` (F-297); it compares the component's abstract members against the api's. A declaration of a function covers another of its name where its parameter type is strictly wider, the pair meets the Return Type Rule (the covered declaration's return type below the covering one's), and its return type lies below the covered one's, as `Specification/basic/components/source-code.tex` asks of each satisfying declaration (`ExportChecker.coveredBy`); the code generator reads the same cover (F-444, a compiled call of an api's uncovered declaration). Where either declaration has static parameters, the covering declaration's return type is read at the instance that the covered one's parameter types give it (`ExportChecker.returnBelowAtInstance`), so an api's generic `f[\T\](x: T): Object` does not cover its `f(x: ZZ32): ZZ32` and `f[\T\](x: T): T` does. Limits: where no such instance is found, or it leaves a static parameter open in the return type, only the Return Type Rule's clause is read, and no run shows such a pair. It builds P-182's cover. Gated by `compiler_tests/XXXExportMemberName`, `XXXExportFieldName`, `ExportVarFieldMatchesField`, `ExportVarObjectParameter`, `XXXExportValueParameterNames`, `XXXExportValueParameterNamesSwapped`, `ExportFieldByGetter`, `ExportFieldByGetterRead`, `ExportSettableFieldByAccessors`, `XXXExportSettableFieldGetterOnly`, `ExportBoolStaticArg`, `ExportOprStaticArg`, `XXXExportBoolStaticArgDiffers`, `TopLevelVarByAssignExport`, `ExportComprisesEllipsisAbstract`, `ExportAbstractMemberDefined`, `XXXExportAbstractMemberAbsent`, `XXXExportAbstractMemberOtherHeader`, `ExportAbstractMemberBodyless`, `ExportAbstractGetterField`, `XXXExportCoverWiderReturn`, `XXXExportCoverGenericWiderReturn` and `ExportCoverGenericSameReturn`, and by the distance stage's per-site list. Detail: `compile-ladder/rung-export-align/REPORT.md` sections 1, 5 and 6; `compile-ladder/rung-export-last/REPORT.md` sections 1 and 2; `compile-ladder/rung-string-members/REPORT.md` section 5; `compile-ladder/rung-abstract-declared/REPORT.md` sections 1 and 5; `compile-ladder/rung-checker-small-gaps/REPORT.md`, "What changed and why", item 4; `compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why"; the cover, `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why", step 3, and its gap at static parameters, "11. Defects and their homes"; the generic cover's runs, `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333"; the cover read at the instance, `compile-ladder/rung-checker-c5-forms/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-09 03:48Z · rewritten · from `explorations/compile-ladder/rung-checker-c5-forms/REPORT.md`, "1. What changed and why" · by climb batch 39 gather: rung K's record: the limit on the generic cover made false by R-1332's fix, in its words (cites [S7])

Report sections that the entry cites: [S8] `compile-ladder/rung-checker-small-gaps/REPORT.md`, "What changed and why"; [S9] `compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why"; [S10] `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why"; [S11] `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333"; [S7] `compile-ladder/rung-checker-c5-forms/REPORT.md`, "1. What changed and why".

## F-365, changed

- Size: at the base 2731 characters; at the landing 3383 characters; now 3383 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-365 **The compiled checker instantiates a reference to a generic function by the arrow type that receives it, and refuses one that the arrow type leaves open.** A functional reference with one declaration that has static parameters, no written static arguments and an expected arrow type takes the static arguments that make its instance a subtype of that type (`instantiatedReference`, `scala_src/typechecker/impls/Functionals.scala`). As an argument, it is typed again in the retry with each candidate's parameter type (`retypable`). A static parameter that the arrow type's domain does not fix, such as one that only the function's return type mentions, is refused: 'A reference to the generic function pick takes its static arguments from the arrow type that receives it, and ZZ32->ZZ32 does not fix B.' An arrow type that carries its own static parameters is a subtype of no arrow type and coerces to nothing (`scala_src/types/TypeAnalyzer.scala`, `scala_src/typechecker/CoercionOracle.scala`). A variable bound with no declared type to such a reference keeps its static parameters: where it is applied, the call is refused with a message (`XXXGenericFunctionAsValueUntypedCompiled`), and where it is never applied, the checker stops (R-1010). A static parameter of the function's own counts as unbound also where the kind environment holds its name for another declaration's parameter, as inside a generic declaration that calls its static parameter the same (`carriesOwnStaticParams`, `TypeAnalyzer.scala`). The memo of normalized arrow types keys an arrow type by its static parameters too, so that a generic function's type and an instance written alike are not taken for each other (`normalizeArrowTypeMemo`, `TypeAnalyzer.scala`; gated by `compiler_tests/GenericFunctionAsValueSameNameCompiled`; `compile-ladder/rung-static-argument-inferred/SKEPTIC.md`, its finding on the memo). The tests pass a sized generic function to a callee that is not generic; no test compiles the form of the model's row lift, `rows(rmsn, x)`, a generic callee whose sizes its other argument fixes. Refused: a reference to a name with several declarations of which one is generic (R-1009). Accepted, and then dead at run time: a reference whose expected type is not an arrow type, as at a parameter of type `Any` (R-1012), and a functional method of a generic trait passed as a value inside the trait (R-1013). Tests: `compiler_tests/GenericFunctionAsValueCompiled`, `GenericFunctionAsValueSameNameCompiled`, `XXXGenericFunctionAsValueOpenCompiled`, `XXXGenericFunctionAsValueUntypedCompiled`. Detail: `compile-ladder/rung-static-argument-inferred/REPORT.md`, "Step 2, R-758: the reference to a generic function" and "5. Old against new".

Now:

- F-365 **The compiled checker instantiates a reference to a generic function by the arrow type that receives it, and refuses one that the arrow type leaves open.** A functional reference with one declaration that has static parameters, no written static arguments and an expected arrow type takes the static arguments that make its instance a subtype of that type (`instantiatedReference`, `scala_src/typechecker/impls/Functionals.scala`). As an argument, it is typed again in the retry with each candidate's parameter type (`retypable`); where no candidate counts so, the generic candidates are tried again, each parameter type instantiated also by the types of the arguments typed again that are calls, so `app(half, same(b))` checks as `app(half, b)` does (`retypedApplication`, fork K1 of `coordinator/CLIMB-BATCH-39.md` at its default, review-queue item 648). A static parameter that the arrow type's domain does not fix, such as one that only the function's return type mentions, is refused: 'A reference to the generic function pick takes its static arguments from the arrow type that receives it, and ZZ32->ZZ32 does not fix B.' An arrow type that carries its own static parameters is a subtype of no arrow type and coerces to nothing (`scala_src/types/TypeAnalyzer.scala`, `scala_src/typechecker/CoercionOracle.scala`). A variable bound with no declared type to such a reference keeps its static parameters: where it is applied, the call is refused with a message (`XXXGenericFunctionAsValueUntypedCompiled`), and where it is never applied, the checker stops (R-1010). A static parameter of the function's own counts as unbound also where the kind environment holds its name for another declaration's parameter, as inside a generic declaration that calls its static parameter the same (`carriesOwnStaticParams`, `TypeAnalyzer.scala`). The memo of normalized arrow types keys an arrow type by its static parameters too, so that a generic function's type and an instance written alike are not taken for each other (`normalizeArrowTypeMemo`, `TypeAnalyzer.scala`; gated by `compiler_tests/GenericFunctionAsValueSameNameCompiled`; `compile-ladder/rung-static-argument-inferred/SKEPTIC.md`, its finding on the memo). `compiler_tests/GenericReferenceBesideGenericCall` compiles, links and runs the form of the model's row lift, a generic callee whose sizes its other argument fixes, over a program's own sized type, `app(half, b)` and `app(half, same(b))` for `app[\nat k\](f: Box[\k\] -> Box[\k\], x: Box[\k\])`; no test compiles it over the library's `Vector`, as the model's `rows(rmsn, x)` is written. Refused: a reference to a name with several declarations of which one is generic (R-1009). Accepted, and then dead at run time: a reference whose expected type is not an arrow type, as at a parameter of type `Any` (R-1012), and a functional method of a generic trait passed as a value inside the trait (R-1013). Tests: `compiler_tests/GenericFunctionAsValueCompiled`, `GenericReferenceBesideGenericCall`, `GenericFunctionAsValueSameNameCompiled`, `XXXGenericFunctionAsValueOpenCompiled`, `XXXGenericFunctionAsValueUntypedCompiled`. Detail: `compile-ladder/rung-static-argument-inferred/REPORT.md`, "Step 2, R-758: the reference to a generic function" and "5. Old against new"; the call beside it, `compile-ladder/rung-checker-c5-forms/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-09 03:48Z · rewritten · from `explorations/compile-ladder/rung-checker-c5-forms/REPORT.md`, "1. What changed and why" · by climb batch 39 gather: rung K's record: the sentence on the row lift made false by R-1339's fix, in its words; the retry's second pass, finding 4 (cites [S7])

Report sections that the entry cites: [S12] `compile-ladder/rung-static-argument-inferred/REPORT.md`, "Step 2, R-758: the reference to a generic function"; [S7] `compile-ladder/rung-checker-c5-forms/REPORT.md`, "1. What changed and why".

## F-370, changed

- Size: at the base 1880 characters; at the landing 2052 characters; now 2052 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-370 **The compiled checker takes each type that a component's declaration leaves out from the exported api's declaration of it.** This covers a function's and a method's parameters and return type, an object's value parameters, a field and a top-level variable. A method is covered only where the api's declaration of its own trait or object lists it. So a component may leave all its types to its api on both paths; the checker checks the bodies with the api's types. A function or method that leaves out its return type takes it from the one api declaration of its name whose parameter types are its own. `ApiTypeExtractor` compares them as the export check does (`ExportChecker.equalTypes`), and a parameter that the function leaves untyped matches any type. With no match or several, it takes none, and the declaration is left as written. So the choice does not depend on the JVM's identity-hash order of the declarations, and no output of the count or distance stage is known to move with that order (F-232). Where no api gives the type, the compiled checker refuses a function's or method's parameter, as it refuses a local function's (F-266); R-405 gives the case on both paths. An object's untyped value parameter stops the checker with a Java exception (R-1032, whose repair is unsettled). Walk compares no component with its api (R-841). Evidence: observed, a component that writes no type prints the same two lines as its api's types give, compiled and under walk; read in `scala_src/typechecker/ApiTypeExtractor.scala`. `compiler_tests/OmittedReturnTypeFromApi` and `OmittedMethodReturnTypeFromApi` gate the return type; no test gates the whole. Detail: `reviews/omitted-types-intent-2026-11-16.md`, "2. The api states the types. Built on both paths." and "The team's code"; for the return type, `compile-ladder/rung-checker-four-rows/REPORT.md`, sections 1 and 5.

Now:

- F-370 **The compiled checker takes each type that a component's declaration leaves out from the exported api's declaration of it.** This covers a function's and a method's parameters and return type, an object's value parameters, a field and a top-level variable. A method is covered only where the api's declaration of its own trait or object lists it. So a component may leave all its types to its api on both paths; the checker checks the bodies with the api's types. A function or method that leaves out its return type takes it from the one api declaration of its name whose parameter types are its own; a varargs parameter, whose type the declaration writes, is kept as written, and the function takes its return type as any other (`one_library_tests/VarargsReturnFromApi`). `ApiTypeExtractor` compares them as the export check does (`ExportChecker.equalTypes`), and a parameter that the function leaves untyped matches any type. With no match or several, it takes none, and the declaration is left as written. So the choice does not depend on the JVM's identity-hash order of the declarations, and no output of the count or distance stage is known to move with that order (F-232). Where no api gives the type, the compiled checker refuses a function's or method's parameter, as it refuses a local function's (F-266); R-405 gives the case on both paths. An object's untyped value parameter stops the checker with a Java exception (R-1032, whose repair is unsettled). Walk compares no component with its api (R-841). Evidence: observed, a component that writes no type prints the same two lines as its api's types give, compiled and under walk; read in `scala_src/typechecker/ApiTypeExtractor.scala`. `compiler_tests/OmittedReturnTypeFromApi` and `OmittedMethodReturnTypeFromApi` gate the return type; no test gates the whole. Detail: `reviews/omitted-types-intent-2026-11-16.md`, "2. The api states the types. Built on both paths." and "The team's code"; for the return type, `compile-ladder/rung-checker-four-rows/REPORT.md`, sections 1 and 5.

History blocks of the range:

- Written by the gather: 2026-12-09 03:48Z · rewritten · from `explorations/compile-ladder/rung-checker-c5-forms/REPORT.md`, "1. What changed and why" · by climb batch 39 gather: rung K's record: the varargs parameter's case of R-1341's fix, in its words (cites [S7])

Report sections that the entry cites: [S13] `reviews/omitted-types-intent-2026-11-16.md`, "2. The api states the types. Built on both paths.".

## F-376, changed

- Size: at the base 1142 characters; at the landing 1658 characters; now 1658 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-376 **A compiled dispatcher whose principal declaration returns one of its static parameters casts each arm's result to that parameter.** The dispatcher that `OverloadSet` writes (`generateCall`, `generateLeafCall`) casts the result of each arm with another declared return type to that parameter, which the class loader instantiates; for an arm instantiated at run time, this cast takes the place of the cast to the arm's declared return type. So a generic declaration beside a declaration on an object type verifies at every instance; without the cast, the class of the generic's instance at another object type fails, 'VerifyError: Bad return type'. A dispatcher whose range is no static parameter has no such cast, and its generic arm can fail verification the same way (R-699). Test: the `run` step of `compiler_tests/OverloadReturnObjectDomain`. Its call at `Box[\Square\]` fits `keep[\T\]` and `Box`'s `keep(self)`; by F-408's rules, read and not observed in a run, the checker takes `keep(self)`, the more specific by its declared parameter type. Detail: `compile-ladder/rung-return-rule-object/REPORT.md`, "What changed and why".

Now:

- F-376 **A compiled dispatcher casts an arm's result to its range where the range is one of its static parameters, or where the arm's declared return type names the arm's own static parameters.** The dispatcher that `OverloadSet` writes (`generateCall`, `castArmResultToRange`) casts the result of each arm with another declared return type to a range that is a static parameter, which the class loader instantiates; and it casts the result of an arm whose return type names the arm's own static parameters to the range, where it cast it to the arm's return type, a class named at a parameter that no class of the dispatcher names (`armResultIsCastToRange`, `namesStaticParameter`). So a generic declaration beside a declaration on an object type verifies at every instance, and `CovariantCollection`'s `APPCOV`, R-495's renamed arms and R-496's `grab` run. Limits: a dispatcher without a principal member is unchanged; R-699's arm, whose parameter no argument fixes, dies at the call ('NoClassDefFoundError: P$RTTIc'); R-538's instance stays the value's. Tests: the `run` step of `compiler_tests/OverloadReturnObjectDomain`; `one_library_tests/OneLibraryRunCovariantAppend`, `compiler_tests/GenericBesidePlainStatic`, `compiler_tests/DispatchMethodArmRungG`. `OverloadReturnObjectDomain`'s call at `Box[\Square\]` fits `keep[\T\]` and `Box`'s `keep(self)`; by F-408's rules, read and not observed in a run, the checker takes `keep(self)`, the more specific by its declared parameter type. Detail: `compile-ladder/rung-return-rule-object/REPORT.md`, "What changed and why", and `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-09 03:50Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why" · by climb batch 39 gather: rung P's record: the subject widened to the second case of the same cast (R-1278), in its words (cites [S5])

Report sections that the entry cites: [S3] `compile-ladder/rung-return-rule-object/REPORT.md`, "What changed and why"; [S5] `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why".

## F-378, changed

- Size: at the base 1444 characters; at the landing 1409 characters; now 1409 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-378 **A compiled method passes a parameter of a declared tuple type as the tuple's elements, and bridges join them to an instance's boxed tuple.** One parameter of a declared tuple type is the tuple's elements, one JVM parameter each; one parameter whose declared type names a type parameter is one boxed JVM parameter at every instance, a tuple among them. The code generator writes a method of the boxed signature that calls a body at the tuple type with the elements, and in a class instantiated at a tuple, the class loader writes, beside each method whose template parameter becomes that tuple, a method that takes the tuple's elements; a dotted call passes the tuple boxed where the receiver's type holds only declarations whose parameter is a type parameter. So the shape of the one library's arrays of rank 2 and 3, a generic trait's methods over its index parameter given bodies at a pair or a triple, compiles and runs against the prelude. Still failing: an object's method overloaded at a pair (R-1054), where the one library's matrices stop first with the verifier on; an object's one pair value parameter (R-1055); a generic operator applied to a pair (R-1056); and, against the one library, a pair subscript `w[i,j]` on an object below `Matrix` (R-1171). Test: `compiler_tests/TupleIndexMethodCompiled.test`. Detail: `compile-ladder/rung-tuple-parameter/REPORT.md`, "The convention as built", which names the bridges' members.

Now:

- F-378 **A compiled method passes a parameter of a declared tuple type as the tuple's elements, and bridges join them to an instance's boxed tuple.** One parameter of a declared tuple type is the tuple's elements, one JVM parameter each; one parameter whose declared type names a type parameter is one boxed JVM parameter at every instance, a tuple among them. The code generator writes a method of the boxed signature that calls a body at the tuple type with the elements, and in a class instantiated at a tuple, the class loader writes, beside each method whose template parameter becomes that tuple, a method that takes the tuple's elements; a dotted call passes the tuple boxed where the receiver's type holds only declarations whose parameter is a type parameter. So the shape of the one library's arrays of rank 2 and 3, a generic trait's methods over its index parameter given bodies at a pair or a triple, compiles and runs against the prelude. A dispatch method's arm for a member at a tuple passes the tuple so too (F-453). Still failing: an object's one pair value parameter (R-1055); a generic operator applied to a pair (R-1056); and, against the one library, a pair subscript `w[i,j]` on an object below `Matrix` (R-1171). Test: `compiler_tests/TupleIndexMethodCompiled.test`. Detail: `compile-ladder/rung-tuple-parameter/REPORT.md`, "The convention as built", which names the bridges' members.

History blocks of the range:

- Written by the gather: 2026-12-09 03:50Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why" · by climb batch 39 gather: rung P's record: R-1054 no longer fails, in its words (cites [S5])

Report sections that the entry cites: [S14] `compile-ladder/rung-tuple-parameter/REPORT.md`, "The convention as built".

## F-436, changed

- Size: at the base 1327 characters; at the landing 1529 characters; now 1529 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-436 **The code generator's bridges at a narrower return type: a narrowing, override or tuple-joining bridge to a declaration of the type's own forwards to it at the type's own static parameters, and an object's class answers at each inherited dotted method's or getter's descriptor whose return type a declaration of the same name and parameter types narrows.** Compiled path, either library (`compiler/codegen/CodeGen.java`: `generateForwardingFor`, `narrowingBridges`). Limits: the object pass (`narrowingBridges`) leaves out generic methods, whose finders an inherited schema lacks (R-1170, and R-1140's varargs `map`), functional methods, payload number objects and pairs whose types name a static parameter; the bridge to an override that the object inherits through a supertrait other than its first names the override at the overridden declaration's instance (R-1281). Tests: `compiler_tests/NarrowingBridgeTargetParameterName.test`, `OwnDeclarationBridgeParameterName.test`, `NarrowingBridgeInheritedNotFirst.test`, `one_library_tests/OneLibraryRunOpenRangeSubscript.test`. Detail: `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why"; the override and tuple-joining bridges, `compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md`, "Findings", item 1, and "Fixes and corrections".

Now:

- F-436 **The code generator's bridges at a narrower return type: a narrowing, override or tuple-joining bridge to a declaration of the type's own forwards to it at the type's own static parameters, and an object's class answers at each inherited dotted method's or getter's descriptor whose return type a declaration of the same name and parameter types narrows.** Compiled path, either library (`compiler/codegen/CodeGen.java`: `generateForwardingFor`, `narrowingBridges`). Limits: the object pass (`narrowingBridges`) leaves out generic methods, whose finders every class but a payload object's gets from `laterSupertraitBridges` for each supertrait whose class it does not extend (F-455), functional methods, payload objects (the number objects, and `FlatString`, R-1357) and pairs whose types name a static parameter; the bridge to an override that the object inherits through a supertrait other than its first names the override at its own instance in the type. Tests: `compiler_tests/NarrowingBridgeTargetParameterName.test`, `OwnDeclarationBridgeParameterName.test`, `NarrowingBridgeInheritedNotFirst.test`, `one_library_tests/OneLibraryRunOpenRangeSubscript.test`. Detail: `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why"; the later supertraits' bridges, `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why"; the override and tuple-joining bridges, `compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md`, "Findings", item 1, and "Fixes and corrections".

History blocks of the range:

- Written by the gather: 2026-12-09 03:53Z · rewritten · from `explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why" · by climb batch 39 gather: rung G's record: the limits that R-1170, R-1140 and R-1281's fixes remove, in its words (cites [S15])

Report sections that the entry cites: [S16] `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why"; [S15] `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why"; [S17] `compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md`, "Findings".

## F-443, changed

- Size: at the base 2694 characters; at the landing 2635 characters; now 2635 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-443 **Against the one library, a program on the compiled path can die at run time, or be refused by the checker, where walk runs it.** A run dies at: a `Vector`'s `+` and `-`, filed at R-643 by the shape of its failure, the cause not traced; a failing `assert` with a message, 'AbstractMethodError', since its varargs array defines no `map` at `Generator`'s signature (R-1140); `CovariantCollection`'s `APPCOV`, a generic declaration that the compiled dispatch method calls, 'ClassCastException' (R-1278); `tests/StrictEquivalenceRuleWalk.fss`, 'ClassCastException', since a class made from a tuple's run-time type names the tuple `ConcreteTuple` (R-1279); and `every` of a rank-2 left range, as `((0,0)#).every(-1,-1)`, 'AbstractMethodError' at `BoundedRange`'s descriptor (R-1280). The checker refuses: a numerals' array literal bound at a declared array type whose element type is not its numerals' default, as `RR64[3] = [0 1 3]`, which walk binds as P-173 asks (R-1151; F-448, the checker's array literal); a `List`'s or a `PureList`'s open-range subscript `l[#]`, typed at `Indexed`'s (R-1273, R-1159), where a string's `s[2:]` runs, and a `List`'s range subscript `l[1#2]` (R-1283); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); and a numeral at a parameter whose trait type the numeral's default extends, as `AnyIntegral`, beside a declaration that a coercion reaches, 'Ambiguous coercion' (R-1277; F-366, a numeral at a call). A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time: its RTTI names the trait's interface and its descriptors name the carrying class, so a static argument inferred from a value's run-time type makes another instance; no program shows it (R-995). Before `main` had its `FORTRESS_LIBRARY=one` selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it; so a fix of one wall can expose another behind it. Evidence: observed in runs, at each row's reproducer where it has one; R-1283 has none, and no program shows R-995; the rehearsal observed in its scratch tree. Detail: `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list", for the walls that the gate's step 7 met; the rehearsal's walls, `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

Now:

- F-443 **Against the one library, a program on the compiled path can die at run time, or be refused by the checker, where walk runs it.** A run dies at: a `String` read through `Indexed[\Char,ZZ32\]`, at `indices`, 'AbstractMethodError', since the payload object `FlatString`'s class lacks its traits' classes' bridges (R-1357); a list comprehension, 'CastError' at `upward`'s cast, since `CVSingleton` makes its elements at `Any` compiled (R-1352); `tests/StrictEquivalenceRuleWalk.fss`, 'ClassCastException', since a class made from a tuple's run-time type names the tuple `ConcreteTuple` (R-1279); and `every` of a rank-2 left range, as `((0,0)#).every(-1,-1)`, 'AbstractMethodError' at `BoundedRange`'s descriptor (R-1280). The checker refuses: a numerals' array literal bound at a declared array type whose element type is not its numerals' default, as `RR64[3] = [0 1 3]`, which walk binds as P-173 asks (R-1151; F-448, the checker's array literal); a `List`'s or a `PureList`'s open-range subscript `l[#]`, typed at `Indexed`'s (R-1273, R-1159), where a string's `s[2:]` runs, and a `List`'s range subscript `l[1#2]` (R-1283); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); and a numeral at a parameter whose trait type the numeral's default extends, as `AnyIntegral`, beside a declaration that a coercion reaches, 'Ambiguous coercion' (R-1277; F-366, a numeral at a call). A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time: its RTTI names the trait's interface and its descriptors name the carrying class, so a static argument inferred from a value's run-time type makes another instance; no program shows it (R-995). Before `main` had its `FORTRESS_LIBRARY=one` selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it; so a fix of one wall can expose another behind it. Evidence: observed in runs, at each row's reproducer where it has one; R-1283 has none, and no program shows R-995; the rehearsal observed in its scratch tree. Detail: `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list", for the walls that the gate's step 7 met; the rehearsal's walls, `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

History blocks of the range:

- Written by the gather: 2026-12-09 03:50Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why" · by climb batch 39 gather: rung P's record: R-1278 fixed, the wall behind it R-1352, in its words (cites [S5])
- Written by the gather: 2026-12-09 03:53Z · rewritten · from `explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why" · by climb batch 39 gather: rung G's record: R-643 and R-1140 run, in its words; R-1357 added to the list (cites [S15])

Report sections that the entry cites: [S18] `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list"; [S19] `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met".

## F-449, changed

- Size: at the base 1461 characters; at the landing 1507 characters; now 1507 characters, over 600.
- Section now: "Execution model".

At the base:

- F-449 **`fortress compile P.fss` compiles `P` alone, so a run of `P` dies at the first generic member of an imported api whose component has no jar, where `fortress link P.fss` compiles that component first.** The message is R-537's, 'Unable to read serialized data for' the member's class, over 'java.io.IOException: Resource not found : ...xlation', so the message alone does not show R-537's defect: the compiled ladder's two generic `^T` of one name from an api, wall 9 of its run at `690f0eaa69`, ran as walk does once their component `LadderT` was compiled, with the JVM's verifier off (with it on, R-1054 stops the run). `fortress link` compiles each component that implements an api that `P` imports and has no current analysis, then `P` (`Shell.java:421-430`; `repository/GraphRepository.java:883-905`, `getLinkedComponent` and `addRootComponents` with `link` set), read in the code. So with a component's jar deleted and its analysis still cached, `link` exited 0 and wrote no jar, and the run failed, 'Resource not found' for the program's class (R-757). Observed in runs at `690f0eaa69`, against the prelude and the one library, with no test: `compile-ladder/plan-39/probes/owed-rows/TwoGenericPostfixUse.fss`, compiled alone, stops after its first line, and linked, prints all three as walk does. Detail: `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "1. The two generic `^T` from an api: the ladder's procedure, not a gap" and "Commands".

Now:

- F-449 **`fortress compile P.fss` compiles `P` alone, so a run of `P` dies at the first generic member of an imported api whose component has no jar, where `fortress link P.fss` compiles that component first.** The message is R-537's, 'Unable to read serialized data for' the member's class, over 'java.io.IOException: Resource not found : ...xlation', so the message alone does not show R-537's defect: the compiled ladder's two generic `^T` of one name from an api, wall 9 of its run at `690f0eaa69`, ran as walk does once their component `LadderT` was compiled, with the JVM's verifier off (with it on too, since R-1054's repair: the ladder's `V16bTransposeOp3Api` runs). `fortress link` compiles each component that implements an api that `P` imports and has no current analysis, then `P` (`Shell.java:421-430`; `repository/GraphRepository.java:883-905`, `getLinkedComponent` and `addRootComponents` with `link` set), read in the code. So with a component's jar deleted and its analysis still cached, `link` exited 0 and wrote no jar, and the run failed, 'Resource not found' for the program's class (R-757). Observed in runs at `690f0eaa69`, against the prelude and the one library, with no test: `compile-ladder/plan-39/probes/owed-rows/TwoGenericPostfixUse.fss`, compiled alone, stops after its first line, and linked, prints all three as walk does. Detail: `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "1. The two generic `^T` from an api: the ladder's procedure, not a gap" and "Commands".

History blocks of the range:

- Written by the gather: 2026-12-09 03:50Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why" · by climb batch 39 gather: rung P's record: R-1054 no longer stops the run, in its words (cites [S5])

Report sections that the entry cites: [S20] `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "1. The two generic `^T` from an api: the ladder's procedure, not a gap".

## F-450, changed

- Size: at the base 2826 characters; at the landing 2886 characters; now 2886 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-450 **C4's step and Adam, written with every array sized from the `nat` static parameters of one generic object instantiated at C4's numerals, run under walk with C4's values and check without error under the compiled checker against the one library.** The copy is a probe's, in `compile-ladder/plan-39/probes/static-hyperparameters/c4s/`, and the model's files are unchanged: it changes model lines, which P-87 shows to the curator as diffs (`c4s/*.diff`) before any is built. It declares `object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]`, made once as `Gpt[\16, 16, 4, 4, 27\]()`, with the step and Adam as its methods. Each size is one of its parameters, arithmetic on them such as `4 nEmbd` or `2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd`, a method's own size inferred from an argument (`step[\nat nb, nat np\]`), or a witness made at those sizes, such as `N[\nb nHead\]`. Under walk the loss, the gradient and the Adam state equal C4's on the same inputs to a difference of 0.0, with the weights read through a view whose shape each call writes (`MicroGptStatic`) or as nine named, typed views at static offsets (`MicroGptViews`). The checker reports no error site in the copy's vocabulary, loaders and model, where C4 has 42 (F-58, C4's sites), and it reports errors planted at the end of `step`, `adam` and the training loop, so it reads each body to its end. Limits: the vocabulary is decision D's sized one, and four edits of the copy's vocabulary and loaders that are not about sizes take it to no site; under walk a generic method's declared type that writes arithmetic on the method's own size stops where its object is made (R-1337), so the corpus keys take their size as a static argument at the call; relations between sizes, such as `nEmbd = nHead headDim`, are checked at run time, since no solver of sizes is built (R-767); a view's shape is written at its call, since a static type cannot depend on `matShape`'s run-time index. On the compiled path the vocabulary and the model compile, and a run stops before the step, at these walls in order: R-1172, which refuses the loaders' component for its import of `File`; R-1173 at the corpus, whose document count is read from its file; and R-1054 at the first matrix that the object builds, the mask (F-451, the compiled sized vectors). Whether the step's local `v` and Adam's `m` and `v` meet R-1335 compiled is not measured. Observed in runs at code equal to `690f0eaa69`, with no test: `c4s/walk.sh` on `MicroGptStaticQuick` and `MicroGptViewsQuick`, 17 of 17 checks each against C4, and F-58's count command with the folder's `sites.py`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "3. C4's step in this route" and "4. The curator's addition: the nine weights as named, typed views".

Now:

- F-450 **C4's step and Adam, written with every array sized from the `nat` static parameters of one generic object instantiated at C4's numerals, run under walk with C4's values and check without error under the compiled checker against the one library.** The copy is a probe's, in `compile-ladder/plan-39/probes/static-hyperparameters/c4s/`, and the model's files are unchanged: it changes model lines, which P-87 shows to the curator as diffs (`c4s/*.diff`) before any is built. It declares `object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]`, made once as `Gpt[\16, 16, 4, 4, 27\]()`, with the step and Adam as its methods. Each size is one of its parameters, arithmetic on them such as `4 nEmbd` or `2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd`, a method's own size inferred from an argument (`step[\nat nb, nat np\]`), or a witness made at those sizes, such as `N[\nb nHead\]`. Under walk the loss, the gradient and the Adam state equal C4's on the same inputs to a difference of 0.0, with the weights read through a view whose shape each call writes (`MicroGptStatic`) or as nine named, typed views at static offsets (`MicroGptViews`). The checker reports no error site in the copy's vocabulary, loaders and model, where C4 has 42 (F-58, C4's sites), and it reports errors planted at the end of `step`, `adam` and the training loop, so it reads each body to its end. Limits: the vocabulary is decision D's sized one, and four edits of the copy's vocabulary and loaders that are not about sizes take it to no site; under walk a generic method's declared type that writes arithmetic on the method's own size stops where its object is made (R-1337), so the corpus keys take their size as a static argument at the call; relations between sizes, such as `nEmbd = nHead headDim`, are checked at run time, since no solver of sizes is built (R-767); a view's shape is written at its call, since a static type cannot depend on `matShape`'s run-time index. On the compiled path the vocabulary and the model compile, and a run stops before the step, at these walls in order: R-1172, which refuses the loaders' component for its import of `File`; R-1173 at the corpus, whose document count is read from its file; and, at the first matrix that the object builds, the mask, whatever stands behind R-1054's repaired load wall, not measured (F-451, the compiled sized vectors). Whether the step's local `v` and Adam's `m` and `v` meet R-1335 compiled is not measured. Observed in runs at code equal to `690f0eaa69`, with no test: `c4s/walk.sh` on `MicroGptStaticQuick` and `MicroGptViewsQuick`, 17 of 17 checks each against C4, and F-58's count command with the folder's `sites.py`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "3. C4's step in this route" and "4. The curator's addition: the nine weights as named, typed views".

History blocks of the range:

- Written by the gather: 2026-12-09 03:50Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why" · by climb batch 39 gather: rung P's record: R-1054's load wall repaired, in its words (cites [S5])

Report sections that the entry cites: [S21] `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "3. C4's step in this route".

## F-451, changed

- Size: at the base 1938 characters; at the landing 1960 characters; now 1960 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-451 **On the compiled path against the one library, vectors sized by a generic object's `nat` static parameters, or by arithmetic on them, run.** Each such size has its value at run time: in `Gpt[\16, 16, 4, 4, 27\]`, `4 nEmbd` is 64 as the vector's length, as a static argument that a generic function reads back, and in class names such as `Gpt⟦16,16,4,4,27⟧`. The same vectors run with the sizes as static parameters of a generic function, of a generic trait with method bodies that an object extends at numerals, or of witnesses passed as values. So do a loader generic in its size, called at a static argument that the object computes, which checks the count that it reads (`loadN[\2 vocabSize nEmbd + …\](count, f)`), and a program's own views below `Matrix` over one flat vector: objects that extend `Matrix[\RR64,r,c\]` at an offset that is a value or a static parameter, read by `get((i, j))`, also over a vector that a whole-vector update made. Limits: a matrix that the library builds stops at load (R-1054), and with the verifier off its read `a[i, j]` stops (R-1171) where `get((i, j))` runs; an unsized array moved into a sized vector by a copy, `cast` or `typecase` stops (R-1173); the library's `scale` of such a vector, as Adam's `beta1 m`, dies 'NoSuchMethodError … Vector⟦FRR64,4192⟧.\=map…' (`Library/FortressLibrary.fss:2809`, of R-643's kind, in no row); a closure in a generic body that holds a numeral dies where it is made when a local named `n`, `m`, `r` or `v` whose type names a size is in scope (R-1335). Observed in runs at code equal to `690f0eaa69`, the verifier on, with no test: `ShpVec`, `ShpFn`, `ShpTrait`, `ShpWitness`, `ShpDataSized` and `ShpViews` in `compile-ladder/plan-39/probes/static-hyperparameters/` print PASS under its `shp.sh`, which compiles with `FORTRESS_LIBRARY=one`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs".

Now:

- F-451 **On the compiled path against the one library, vectors sized by a generic object's `nat` static parameters, or by arithmetic on them, run.** Each such size has its value at run time: in `Gpt[\16, 16, 4, 4, 27\]`, `4 nEmbd` is 64 as the vector's length, as a static argument that a generic function reads back, and in class names such as `Gpt⟦16,16,4,4,27⟧`. The same vectors run with the sizes as static parameters of a generic function, of a generic trait with method bodies that an object extends at numerals, or of witnesses passed as values. So do a loader generic in its size, called at a static argument that the object computes, which checks the count that it reads (`loadN[\2 vocabSize nEmbd + …\](count, f)`), and a program's own views below `Matrix` over one flat vector: objects that extend `Matrix[\RR64,r,c\]` at an offset that is a value or a static parameter, read by `get((i, j))`, also over a vector that a whole-vector update made. Limits: a matrix that the library builds loads, and its read `a[i, j]` stops (R-1171) where `get((i, j))` runs; an unsized array moved into a sized vector by a copy, `cast` or `typecase` stops (R-1173); the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:2809`; the ladder's `L14VecArith`, since R-643's fix), the probe's vector sized by a generic object's parameters not run again; a closure in a generic body that holds a numeral dies where it is made when a local named `n`, `m`, `r` or `v` whose type names a size is in scope (R-1335). Observed in runs at code equal to `690f0eaa69`, the verifier on, with no test: `ShpVec`, `ShpFn`, `ShpTrait`, `ShpWitness`, `ShpDataSized` and `ShpViews` in `compile-ladder/plan-39/probes/static-hyperparameters/` print PASS under its `shp.sh`, which compiles with `FORTRESS_LIBRARY=one`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs".

History blocks of the range:

- Written by the gather: 2026-12-09 03:50Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why" · by climb batch 39 gather: rung P's record: the library's matrices load, in its words (cites [S5])
- Written by the gather: 2026-12-09 03:53Z · rewritten · from `explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why" · by climb batch 39 gather: rung G's record: the library's scale of a vector runs since R-643's fix, in its words (cites [S15])

Report sections that the entry cites: [S22] `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs".

## F-452, added

- Size: at the base none; at the landing 1599 characters; now 1599 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-452 **The compiled checker sees a subscripted assignment only as the method call that the desugaring before it writes, and passes the subscripts as one tuple index where that call does not check as written.** Compiled path, both libraries' checks. `AssignmentAndSubscriptDesugarer` (`compiler/desugarer/AssignmentAndSubscriptDesugarer.scala:118-121`), which `PreTypeCheckDesugarer` runs under both `Shell.useCompilerLibraries` and `useInterpreterLibraries` (`Shell.java:380`, `:393`), writes `a[p,q] := v` as `a._[_]:=((v, p, q))`, a compound or tuple assignment included, so the checker's assignment case for a subscript (`impls/Operators.scala:502-528`) is reached by no compile; a fix of a subscripted assignment belongs in the method invocation's check. There, a call of two or more subscripts is tried as written, and where it does not check, as `a._[_]:=((v, (p, q)))`, which a declaration that takes one index, at a tuple of `Index` types (P-156), accepts as the read `a._[_]((p, q))` is accepted (`subscriptAssignmentAtOneIndex`, `impls/Functionals.scala:1902-1921`). A declaration that takes the subscripts apart keeps them. The choice a later worker would get wrong: repairing the Operators case, which changes nothing. Limits: the compiled run of the unsized array's write waits for R-1173; walk's half is review-queue item 579's, rung V's of `coordinator/CLIMB-BATCH-39.md`, its expected failure `tests/XXXSubscriptAssignTupleIndexWalk.fss`. Test: `one_library_tests/UnsizedRankTwoSubscriptAssign`. Detail: `compile-ladder/rung-checker-c5-forms/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-09 03:48Z · added · from `explorations/compile-ladder/rung-checker-c5-forms/REPORT.md`, "1. What changed and why" · by climb batch 39 gather: rung K's record, its hand-over for FACTS (R-1174) (cites [S7])

Report sections that the entry cites: [S7] `compile-ladder/rung-checker-c5-forms/REPORT.md`, "1. What changed and why".

## F-453, added

- Size: at the base none; at the landing 1490 characters; now 1490 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-453 **A compiled dispatch method's arm for a member whose one parameter is a tuple tests and passes the tuple as the dispatch method takes it.** `OverloadSet.generateCall` reads the number of the dispatch method's JVM parameters from its descriptor. Where it is one, the arm tests the argument against the whole tuple type and casts it, then passes the tuple's elements, one JVM parameter each, to the member's method, as a compiled method takes a parameter of a declared tuple type (F-378); where the dispatch method takes the elements, because a member at a tuple type is the principal, the arm tests each at the dispatch method's argument locals (`OverloadSet.java:1451-1500`, `pushTupleElements`). Limits: members of one parameter and a tuple of two elements or more; the arm calls the member at its elements' descriptor, which no class of the one library's matrices answers (R-1171); a generic member's arm casts its closure to the arrow of one parameter and dies at the call, in either form (R-1353). A choice it settles: an object's method overloaded at a pair beside another type, and the library's matrices and rank-3 arrays, load with the verifier on; R-1054's workaround of two names is not needed. Tests: `compiler_tests/OverloadedMethodTupleParameterCompiled`, `one_library_tests/OneLibraryRunMatrixSizes`, `one_library_tests/OneLibraryRunRankThreeArray`, `other_compiler_tests/toops`. Detail: `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-09 03:50Z · added · from `explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why" · by climb batch 39 gather: rung P's record, its hand-over for FACTS (R-1054) (cites [S5])

Report sections that the entry cites: [S5] `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why".

## F-454, added

- Size: at the base none; at the landing 1193 characters; now 1193 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-454 **The compiled checker's exclusion test reads as empty a meet whose constraint makes a type parameter equal to a trait type that holds it.** Where the bounds reading (`TypeSchemaAnalyzer.emptyWithBounds`) meets a disjunct that the unifier cannot solve, the disjunct is read as having no instance if its equalities make an inference variable equal to a trait type that holds, in a static argument, a variable of the same class, directly or through other such equalities (`forcesCycle`, `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:529-556`): no finite type is its own vector's element. So a generic operator between a type that extends a self-typed trait at itself and that type's element, either way round, is valid beside the trait's own operator, as `+[\T, nat n, nat m\](Matrix[\T,n,m\], T)` beside `AdditiveGroup`'s `+`; it builds P-157 for the sized ranks (F-277, the exclusion test's bounds reading). A variable at the top of an intersection or union does not count. Gated by `compiler_tests/ExclusionSizedVectorScalar` and `one_library_tests/SizedScalarExtensionChecked`. Detail: `compile-ladder/rung-library-scalar-float/REPORT.md`, section 3.

History blocks of the range:

- Written by the gather: 2026-12-09 03:52Z · added · from `explorations/compile-ladder/rung-library-scalar-float/REPORT.md`, "3. R-1355: the trace and the repair" · by climb batch 39 gather: rung L's record, its hand-over for FACTS (R-1355) (cites [S23])

## F-455, added

- Size: at the base none; at the landing 1829 characters; now 1829 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-455 **A compiled class holds the bridges of each of its supertraits, the first or a later one, and a dotted call of an inherited generic method calls the finder by the declaration's own name.** A trait's or object's class extends its first supertrait's class and, for every other supertrait, forwards the declared methods (`dumpMethodChaining`) and writes the generic narrowing finders and tuple-joining bridges that the supertrait's class holds (`laterSupertraitBridges`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1331-1379`), to the lowest declaration below with the same parameter types and, for a generic one, the same bounds on its static parameters at the type's instance, since declarations whose bounds differ overload each other (P-45), so a call through any supertrait finds the declaration that the type provides (`Specification/basic/traits.tex:583-592`). A call of an inherited generic method names its finder as the declaration does (`genericMethodFinderName`), and an override reached through a later supertrait is bridged at its own instance (`overrideBridges`). Limits: a payload object's class (the number objects, and under the one library `Boolean`, `Char` and `FlatString`) gets none of these bridges (R-1357); a declaration of a trait not below the inherited one's is not bridged to, as `LeftRange2D`'s `every` (R-1280). Tests: `compiler_tests/GenericNarrowThroughLaterSupertrait.test`, `TupleBridgeThroughLaterSupertrait.test`, `InheritedGenericMethodCalledByName.test`, `OverrideBridgeInheritedTarget.test`, `other_compiler_tests/GenMet567.test` (the bounds), `one_library_tests/OneLibraryRunArrayMapThroughArray.test`, `OneLibraryRunAssertMessage.test`, `OneLibraryRunVectorSum.test`. Detail: `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-09 03:53Z · added · from `explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why" · by climb batch 39 gather: rung G's record, the entry the rung earns (R-1169, R-643, R-1170, R-1234, R-1140, R-1281) (cites [S15])

Report sections that the entry cites: [S15] `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why".

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] explorations/compile-ladder/rung-library-scalar-float/REPORT.md, "4. R-1342's `Vector` half: P-45's positional rule"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-scalar-float/REPORT.md#4. R-1342's `Vector` half: P-45's positional rule'`

explorations/compile-ladder/rung-library-scalar-float/REPORT.md:99-110, 2874 bytes, cut at 2500.

~~~~
## 4. R-1342's `Vector` half: P-45's positional rule

With R-1355 repaired and all sixteen declarations in the library, the compile of the one library (`junit.sh r1342fix ... OneLibraryComponents.test ...`, `FORTRESS_LIBRARY=one`) refused the api in each of its fourteen components, 8 errors each, all at the `Vector` declarations:

    For +,
    the static parameters of [\T extends Number MultiplicativeRing[\T\], nat n\](Vector[\T,n\], T)->Vector[\T,n\] @ Library/FortressLibrary.fsi:2879:1-105 should correspond position by position
        to those of [\T extends Number AdditiveGroup[\T\], I extends Index\](Array[\T,I\], T)->Array[\T,I\] @ Library/FortressLibrary.fsi:2868:1-103:
        of the same kinds, with a return type that is a subtype of the other's under that correspondence.

This is P-45's surviving rule ("if one generic declaration is more specific than another, their static parameters must line up position by position"), which the checker tests only where the two declare as many static parameters of their own (F-75; `OverloadingOracle.satisfiesPositionalRule`, `ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala:201-215`; `OverloadingChecker.returnTypeCheck`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:1008-1011`). A `Vector` declaration's `[\T, nat n\]` against the unsized block's `[\T, I extends Index\]`: two against two, a size against a type at the second. A `Matrix` declaration's `[\T, nat n, nat m\]`, three against two, is not compared, and passes. The planner's count stage did not show the rule, since the api then stopped at the sixteen exclusion refusals. The specification calls the rule "one restriction that is not a rule of the language" (`Specification/advanced/overloading.tex:644-652`), and F-75 leaves its fate to the curator; P-45 keeps it. So declaring the eight at a `Vector` as the section gives them acts against a decision on record, and the rung did not take that step: the eight were taken out (`b1a862c702`), R-1342 stays open at its `Vector` half, and its reproducer becomes `XXXSizedScalarExtensionVectorChecked`.

A way within the record, not taken here because it reaches past the members that the section names (fork X3): the eight as functional methods of trait `Vector`, as its own `+` and `-` are (`Library/FortressLibrary.fss:2804-2807`), which declare no static parameters of their own. A probe program of that shape type checks beside the unsized block (`
~~~~

## [S2] rung-return-rule-object/REPORT.md, "Decisions"

`facts-extract.sh 'doc:rung-return-rule-object/REPORT.md#Decisions'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 383 bytes, about 300 tokens.
Asked for, and where it is:
  doc:rung-return-rule-object/REPORT.md#Decisions            NOT FOUND: no such file: rung-return-rule-object/REPORT.md
Not found (1): doc:rung-return-rule-object/REPORT.md#Decisions -> no such fil

## [S3] explorations/compile-ladder/rung-return-rule-object/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-return-rule-object/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-return-rule-object/REPORT.md:12-18, 3252 bytes, cut at 2500.

~~~~
## What changed and why

**The rule as built** (`OverloadingOracle.scala:114-122`, `:136-167`). `satisfiesReturnTypeRule(f, g)` builds, for `f` more specific than `g`, the special arrow `ra` over `f`'s static parameters and the static parameters of `g` that the domains do not force (the "kept" ones), with the domain `d1 ∩ d2` and `g`'s return type, and asks whether `f`'s arrow is a subtype of `ra`. Before this rung every instance of a kept parameter was compared. Now `meetingInstances(d1, d2, kept)` reads `g`'s domain `d2` and return type first: where a kept type parameter `T` of `g` is a whole parameter type of `d2` (the whole domain, or one element of its tuple) and `f`'s domain `d1` has an object type `C` at that position, `T` is replaced by `T ∪ C` in `d2` and in `g`'s return type. An object type is a `TraitType` whose index is an `ObjectTraitIndex`, with or without static arguments, or the self type of one. Where `T` stands at several positions, the union takes each object type found there. Nothing else is changed: a kept parameter inside a static argument, as `T` in `List[\T\]`, a size, a parameter whose position in `d1` is a trait, a tuple or an arrow type, and a domain with varargs or keywords are read as before.

**Where the paper's condition is read.** The paper counts the instances `U -> V` of the special arrow with `U` not `Bottom` (`Papers/Types/overloading-check.tick:180`). At a position where `f` has the object type `C` and `g` has `T`, the instance's domain holds `C ∩ T`. Below an object type there is only the object (`Specification/basic/types-vals-vars.tex:288`), so `C ∩ T` is not `Bottom` exactly where `C` is a subtype of `T`. The instances with `C <: T` are exactly the types `T ∪ C` for `T` within its bound (each such instance `T'` equals `T' ∪ C`; `f` more specific than `g` puts `C` within the bound). So the substitution keeps every instance whose domain can meet, and drops only instances whose domain is `Bottom`: the rule accepts no pair that the paper's rule refuses. It is one sufficient reading of "not `Bottom`", at object types only; the instances it still compares without need are those that only a `comprises` clause, a tuple type or a function type shows empty.

**The dispatcher's return** (`OverloadSet.java:1800`, `:1830`, `:1947`, `:1958-1971`). With the checker's repair alone the pair compiled and the run died as the class of the generic declaration's instance loaded: the dispatcher of `ident[\Square\]` holds the a
~~~~

## [S4] explorations/compile-ladder/rung-library-scalar-float/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-scalar-float/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-library-scalar-float/REPORT.md:15-23, 2134 bytes.

~~~~
## 1. What changed and why

**R-1343, `strToFloat`'s exponent** (`Library/FortressLibrary.fss:4905-4922`). The base summed the code points of every character but a sign and the point, so `E`, `-` and the exponent's digits were read as digits, with no error: `strToFloat("4.760494799422893E-5")` was 4.760494799422895. The function now splits the string at the first `E`, else the first `e`, into a mantissa and an exponent read by `strToInt` (which reads `+` and `-` as the sign); it sums the mantissa's digits into an exact `ZZ` as before, and divides by `10^(|frac| - ex)` or multiplies by `10^ex` into one exact `QQ` quotient before its one `.asRR64`. A string without `E` or `e` takes the old path unchanged.

**R-1355, fork L1's refusal** (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:489-527`, `:529-556`). Section 3.

**R-1342, the sized scalar extension** (`Library/FortressLibrary.fsi:2867-2890`, `Library/FortressLibrary.fss:3313-3343`). `+`, `-`, `MIN` and `MAX` between a `Matrix[\T,n,m\]` and a `T`, either way round, eight declarations in the api's scalar extension block, its comment rewritten, and eight bodies in the component after `Matrix`'s scalar `DOT` and juxtaposition, each `cast[\Matrix[\T,n,m\]\](me.map[\T\](fn (e: T): T => e + other))` and alike, the form of `Matrix`'s own `+`, `-` and `scale` (`Library/FortressLibrary.fss:3132-3137`). `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, `Matrix`'s own bound, with `StandardMin[\T\]` or `StandardMax[\T\]` added for `MIN` and `MAX`. The eight at a `Vector[\T,n\]` are left out: section 4. The block's note on `-` (`Library/FortressLibrary.fsi:2875-2877`) now says that `-` is the only operator whose two orders differ, as the block holds sixteen.

**R-1263, `String`'s `||`** (`Library/FortressLibrary.fsi:2658-2660`). The api's trait `String` declares `opr ||(self, b:(Any,Any,Any,Any)):String` and the five- and six-element forms, the component's three (`Library/FortressLibrary.fss:4727-4732`). `FlatString`, compiled against the api, now implements them, and the compiled `println(a: Any)`'s `"" a` finds them.
~~~~

## [S5] explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md:13-41, 5676 bytes, cut at 2500.

~~~~
## What changed and why

**R-1054.** A dispatch method of an overload set whose members take one parameter is written by `OverloadSet.generateCall` (`OverloadSet.java:1436`). For a member whose one parameter is a tuple, the arm made its type tests from the tuple's elements, and its call loaded each element from a local of its own, `argumentLocal(j, firstArgIndex)`. A compiled method takes such a parameter as the elements, one JVM parameter each (F-378), so the arm is right where the dispatch method takes the elements too, which it does where its descriptor is a tuple member's (a tuple member is the principal, as `other_compiler_tests/toops`'s `f` at `(Any, Any)`), and wrong where the dispatch method takes the tuple as one value, which it does where its members' parameter types join to another type: an object's `get(t: (ZZ32, ZZ32))` beside `get(s: String)`, and the one library's `Array2` and `Array3` subscripts at the pair index, at `Range[\(ZZ32,ZZ32)\]` and at the open range. There the arm tested locals 0 and 1, `self` and the boxed pair, and loaded locals 1 and 2, of which 2 does not exist, and the JVM refused the class, 'Bad local variable type'.

Now `generateCall` reads the number of the dispatch method's JVM parameters from its own descriptor (`dispatchArgCount`, `OverloadSet.java:1457-1458`, by `getSignature(selfIndex())`, the descriptor that the definition writes, counted by `NamingCzar.parseArgs` as `CodeGen.forwardToPrincipal` counts one, `CodeGen.java:9093-9095`). Where it is one and the member's one parameter is a tuple of two elements or more, the arm's one type structure is the whole tuple's (`OverloadSet.java:1476-1486`), tested at the argument's local by the tuple's `isA`, and the call casts the argument to the tuple and pushes its elements by the tuple's typed getters (`pushTupleElements`, `OverloadSet.java:1931-1947`, called at `:1904-1907`) before the call at the member's descriptor. Where the dispatch method takes the elements, the arm stays elementwise, and its tests now read the dispatch method's argument locals (`element_arms`, `OverloadSet.java:1452`, `:1489-1492`, `:1550`): they read from local 0, which in an object's dispatch method is `this`, so the arm at `(ZZ32, ZZ32)` beside `(Any, Any)` never ran (the test's `TwoPairs` case, 'FAIL: 0 =/= 56' before). The partition is unchanged (`partitionByMethodArgCount`, `CodeGen.java:1797`, rung G's file), as the record asks.

`javap -p -c` of `Array2`'s `\=_\{_\}(Any)` in `caches-one/byt
~~~~

## [S6] Specification/basic/overloading.tex, "Overloading Resolution"

`facts-extract.sh 'doc:Specification/basic/overloading.tex#Overloading Resolution'`

Specification/basic/overloading.tex:291-404, 6560 bytes, cut at 2500.

~~~~
\section{Overloading Resolution}
\seclabel{resolving-overloading}

\note{
Victor: Does this paragraph, other than the last sentence,
really belong in this section?}

To evaluate a given functional call,
it is necessary to determine which functional declaration
to dispatch to.
To do so,
we consider the declarations that are applicable to that call at run time.
If there is exactly one such declaration,
then the call dispatches to that declaration.
If there is no such declaration,
then the call is \emph{undefined}, which is a static error.
(However, see \secref{applicability-with-coercion}
for how coercion may add to the set of applicable declarations.)
If multiple declarations are applicable to the call at run time,
then we choose an arbitrary declaration among the declarations such that
no other applicable declaration is more specific than them.
A declaration with static parameters is applicable to a call at run time, as
to a static call, when some instance of it whose static arguments satisfy
their bounds is applicable to the call, so the declaration to which a call
dispatches may be one that the static call did not select.
A declaration that the static call selected runs at the instance inferred for
the call (\secref{static-arg-inference}); any other declaration runs at the
instance in which each type parameter is the intersection of the upper bounds
placed on it: its declared bound, \TYP{Any} if it has none
(\secref{type-param}), and the bounds that the dynamic types of the arguments
place on it through the parameter types and that the static type of the call
places on it through the return type.
Where the type parameter is a static argument of a parameterized trait in a
parameter type, as \VAR{X} is in \EXP{t\COLON\TYP{Tag}\llbracket{}X\rrbracket},
the value of the argument fixes it, since no value belongs to two
instantiations of one parameterized trait (\secref{trait-types}); where it is
the whole type of a parameter, the dynamic type of the argument is only a
lower bound, and the type parameter is its bound under the static type of the
call.
The type parameters of a declaration that only dispatch reaches are never
instantiated with \TYP{BottomType}, nor with the union of the types of the
arguments.
\revision{revival-dispatch}{The Working Draft of February 2011 did not say at
which instance a declaration with static parameters runs when dispatch reaches
it and the static call selected another.
The rule stated is the one by which the dispatcher of the 
~~~~

## [S7] explorations/compile-ladder/rung-checker-c5-forms/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-c5-forms/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-checker-c5-forms/REPORT.md:17-54, 8384 bytes, cut at 2500.

~~~~
## 1. What changed and why

Five commits of code, each with its test, and one commit of a test alone:

| Row | Commit | Fix, by file and member |
|---|---|---|
| R-837 | `ea97aa4fd4` | `Thunker.scala`: `Thunker.typedFields` (new) types each field that leaves out its type from its initializer, by a try checker that sees the object's value parameters and the fields before it; the thunk walk's object case extends its checker with these names in place of the refusal 'Must provide type for initializer', and puts the type as the thunk of the field's implicit getter. `impls/Decls.scala`, the object case of `checkDecls`: the methods' checker is extended with `Thunker.typedFields`, and each later field's checker with the type that the field's own check gives it. |
| R-1174 | `acf75742e3` | `impls/Functionals.scala`: the method-invocation case's body moves, unchanged, into `checkMethodInvocation`; before it, `subscriptAssignmentAtOneIndex` (new) tries a subscripted assignment of two or more subscripts as written, and where it does not check, checks `a._[_]:=((v, (p, q)))`, whose argument fits a declaration that takes one index. |
| R-1341 | `2e1ff85998` | `ApiTypeExtractor.scala`: `forParams` types the plain parameters from the api's tuple elements and keeps a varargs parameter as written. |
| R-1339 | `f6a2731832` | `impls/Functionals.scala`: `retypedApplication` runs its candidates a second time, as `counted(true)`, where none counts at first, a generic candidate's parameter types instantiated also by the first types of the arguments checked again that are calls. |
| R-1332 | `aed4b72afa` | `ExportChecker.scala`: `returnBelow` reads, where either declaration has static parameters, the covering declaration's return type at the instance that the covered one's parameter types give it (`returnBelowAtInstance`, new). |
| R-1350 | `2cff389f21` | none: the expected failure `compiler_tests/XXXObjectExpressionFieldWithoutType`. |

**R-837.** An object's field may be written `BindIdOrBindIdTuple = Expr` (`Specification/basic/objects.tex:264`), "syntactically identical to a top-level variable declaration ... with the same meanings attached" (`:295-297`), so its type is its initializer's, as a variable's is. Three places bound the field from its untyped lvalue: the thunk walk threw 'Must provide type for initializer' (`Thunker.scala:91` at the base), and the declaration check extended the methods' and the later fields' checkers with it (`impls/Decls.scala:162-165` and `:178` 
~~~~

## [S8] explorations/compile-ladder/rung-checker-small-gaps/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-small-gaps/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-small-gaps/REPORT.md:11-20, 4071 bytes, cut at 2500.

~~~~
## What changed and why

Four gaps of the compiled checker, repaired in the order the brief gives, each test first.

1. **R-1060, a block's numeral at an untyped binding** (commit 9df73b2d1b). The checker's default for a numeral at a place that fixes no type (`defaultNumeral`, `Functionals.scala:1259`) finds the numerals in a join's result positions through `joinNumerals`, and a tuple of them through `tupleJoin`. Neither had a case for a local declaration or a local function, whose body holds the rest of the block, so `x = do k: ZZ32 = 3; 4 end` left `x` a `NaturalNumeral[\1,10,4\]`, and `y: ZZ32 = x` died at run time. `joinNumerals` now reads a `LetExpr`'s body (`Functionals.scala:1332-1333`), and `tupleJoin` a `LocalVarDecl`'s and a `LetFn`'s (`:1290-1294`), as `numeralResult` (`:1317`) and `joinInto` (`:1373-1376`) do since R-1014's repair. The precedent's file has four members that walk a join's result positions; it repaired two, and this rung the other two.
2. **R-1005, a subscript followed by a superscript** (commit d7ec58bdf3). The parser builds a `MathPrimary` of two or more math items for `x[5]^2`, and the checker reassociates it (`Operators.scala`, `checkExprOperators`, case `SMathPrimary`). Where every item applied in turn to the front, the reassociation left one application and no element after it; the checker then tried a juxtaposition of that one element, which no declaration takes, and returned the application unchecked, so the compile stopped: 'Result of typechecking still contains intermediate nodes.' The checker now checks that one application at the expected type (`Operators.scala:360-362`). With that, the code generator stopped on the subscript: 'Should not be a subscriptExpr here in codegen!' (`compiler/codegen/CodeGen.java:5729`), because the desugaring before the checker writes every subscript expression as a call of the subscript operator's method (`AssignmentAndSubscriptDesugarer.scala:75-80`) and the reassociation wrote a subscript expression. The reassociation now writes the call as the desugarer does (`Operators.scala:313-321`). The same repair compiles a subscript after a subscript, `g[1][2]`, which stopped the compile with the same message on the base (probe below), and `Maker.f()[5]^2`.
3. **R-1029, a local tuple binding's declared name** (commit 102b1cd1fc). Where only some names of a local tuple binding declare a type and the right side is no tuple expression of as many elements, the checker typed the other names from the r
~~~~

## [S9] explorations/compile-ladder/rung-checker-small-defects/REPORT.md, "What changed and why"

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

## [S10] explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md:24-40, 7990 bytes, cut at 2500.

~~~~
## 1. What changed and why

**Step 1, the strike (P-182).** `Library/FortressLibrary.fsi` loses `print`, `println` and `errorPrintln` at `Number` and at `Boolean`, six lines (base `:2737-2742`); nothing else of the library changes. A compiled print of a number or a boolean now names `println(Any)`, which the component implements (`Library/FortressLibrary.fss:4816`). `one_library_tests/XXXOneLibraryRunHalf.test` is promoted to `OneLibraryRunHalf.test`, its key `run_out_contains=1/2`, what walk prints for `println(q)` at `q: QQ = 1/2`; `XXXOneLibraryRunVarargs.test`, run once after the strike, passed ('Did not see expected failure', printing 4, 2, 2 and 0, as walk does) and is promoted to `OneLibraryRunVarargs.test`, its key `run_out_contains=REACHED\n4\n2\n2\n0`.

**Step 2, R-1098: a call of an api declaration that the cover drops.** The cover moves out of `uncoveredDeclarations` into helpers of the object `ExportChecker` (`ExportChecker.scala:613-672`): `coveredBy` (`:625`), `uncoveredIn` (`:642`) and the public `uncoveredAbove(ta, fns, d)` (`:656`), which answers, where the cover drops the declared function `d` of an api's functions of one name, the uncovered declared function that covers `d`, the most specific and first by place among several, else null. The export check reads `uncoveredIn` through `uncoveredDeclarations`; the code generator reads `uncoveredAbove`, so the two cannot drift. In the code generator (`CodeGen.java:1861-1949`): `callStaticSingleOrOverloaded` asks `coveredApiCallTarget(x)` (`:1894`), which, for a call without static arguments that names one api declaration, asks `apiDeclarationAbove(api, d)` (`:1920`, memoised per declaration); where it answers `w`, the call is `INVOKESTATIC` at `w`'s descriptor (`NamingCzar.jvmSignatureFor(w, api)`) and its result is cast to the call's range where the two return descriptors differ, as `forwardToPrincipal` casts. The checker's choice and the call's type stay `d`'s. The arms of a caller's overload method name through the same helper: `OverloadSet.CallTargets` (`OverloadSet.java:2800`), set on the caller's `AmongApis` by `for_RewriteFnOverloadDecl` (`CodeGen.java:9021`) and shared by its subsets (`OverloadSet.java:2900`); `AmongApis.invokeParticularMethod` (`:2820-2860`) calls `w`'s method at `w`'s descriptor and casts back to the arm's return type (`NamingCzar.jvmBoxedTypeName`). No forwarder method is built. Not reached (`plainForCover`, `CodeGen.java:1938`): a functional method, a generic decl
~~~~

## [S11] explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md, "3. C151, the generic cover: R-1332 and R-1333"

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

## [S12] explorations/compile-ladder/rung-static-argument-inferred/REPORT.md, "Step 2, R-758: the reference to a generic function"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-static-argument-inferred/REPORT.md#Step 2, R-758: the reference to a generic function'`

explorations/compile-ladder/rung-static-argument-inferred/REPORT.md:30-40, 2735 bytes, cut at 2500.

~~~~
### Step 2, R-758: the reference to a generic function

The functional reference's arm (`Functionals.scala:1695`) now asks `instantiatedReference` (`:746`). The rule as built:

- The arrow type comes from the reference's expected type: the declared type of a variable or field, an assigned variable's type, a declared return type, and, for an argument, the parameter type of each candidate in the retry: `retypable` (`:1128`) now counts an argument that is a reference whose type carries static parameters, so the retry types it again with the parameter type. All of these were run (section 5).
- The static arguments are inferred with the constraint that the instance is a subtype of the arrow type (`inferStaticParamsHelper`, solved without the bounds' fallback). A parameter that the arrow type's domain bounds from below takes that type; a `nat` parameter takes the size.
- A parameter that the solution leaves at `BottomType` or at an inference variable is open: the reference is refused, "A reference to the generic function pick takes its static arguments from the arrow type that receives it, and ZZ32->ZZ32 does not fix B." A parameter that only the return type mentions is open too. As an argument the same reference is refused by the enclosing call's own message, since the retry's try checker takes the signal as a failure: "ZZ32->ZZ32->ZZ32 is not applicable to an argument of type A->ZZ32."
- A name with several declarations is not instantiated. Where a declaration without static parameters fits the arrow type, the call is accepted as before; else it is refused, "... is not applicable to an argument of type AND(Pair[\T\]->ZZ32,Box[\T\]->ZZ32)." (R-1009).
- A reference with no expected type keeps the function's type with its static parameters. Applied through an untyped variable it is refused where the call would have no place for the static arguments (`:805-811`), in place of the Java error "No place to put inferred static args in application.: Not yet implemented". Never applied, it still stops the well-formedness pass (R-1010).

Two supports outside `Functionals.scala`. In `TypeAnalyzer.pSubInner` an arrow type that carries static parameters which the kind environment does not bind is a subtype of no arrow type (`scala_src/types/TypeAnalyzer.scala:323`, `carriesOwnStaticParams` at `:1090`, as the skeptic's fix `804445961c` leaves it: one of the function's own also where the environment holds its name for another declaration's parameter): this is where 'F is not i
~~~~

## [S13] explorations/reviews/omitted-types-intent-2026-11-16.md, "2. The api states the types. Built on both paths."

`facts-extract.sh 'doc:explorations/reviews/omitted-types-intent-2026-11-16.md#2. The api states the types. Built on both paths.'`

explorations/reviews/omitted-types-intent-2026-11-16.md:43-100, 2105 bytes.

~~~~
### 2. The api states the types. Built on both paths.

The api, `Shapes.fsi`, states every type once:

```fortress
api Shapes

object Rect(w: ZZ32, h: ZZ32)
    tag: String
    area(): ZZ32
    scaled(k: ZZ32): ZZ32
end

describe(r: Rect, title: String): String
origin: ZZ32

end
```

The component, `Shapes.fss`, states none:

```fortress
component Shapes
export Shapes

object Rect(w, h)                         (* left out: both types.  In full: object Rect(w: ZZ32, h: ZZ32) *)
    tag = "cm"                            (* In full: tag: String = "cm" *)
    area() = w h                          (* In full: area(): ZZ32 = w h *)
    scaled(k) = k w h                     (* In full: scaled(k: ZZ32): ZZ32 = k w h *)
end

describe(r, title) = title || " " || r.area().asString || r.tag
                                          (* In full: describe(r: Rect, title: String): String = ... *)
origin = 0                                (* In full: origin: ZZ32 = 0 *)

end
```

The program:

```fortress
component UseShapes
import Shapes.{...}
export Executable
run(): () = do
    r = Rect(6, 7)
    println describe(r, "area")
    println (r.scaled(2) + origin)
end
end
```

- What the words promise: fields, method parameters and return values without written types. This program leaves out all three kinds, and an object's parameters too.
- What is inferred, and from where: every type, from the api's declaration of the same name. This is the one rule that the team wrote down (below).
- Today: walk prints `area 42cm` and `84`. Compiled (`fortress compile Shapes.fss`, `fortress link UseShapes.fss`, `fortress run UseShapes`) prints `area 42cm` and `84`.
- The difference between the paths: the compiled checker really gives `k` the type `ZZ32` and checks the body with it (the answer to note 9 measured this: a wrong body is refused). Walk never compares a component with its api (ledger R-841). It runs because it checks nothing.

This answers the question of note 9 for a component: nothing defaults to `Any`. The signature is stated once, in the interface, and not repeated in the implementation.
~~~~

## [S14] explorations/compile-ladder/rung-tuple-parameter/REPORT.md, "The convention as built"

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

## [S15] explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md:15-27, 5890 bytes, cut at 2500.

~~~~
## What changed and why

All in `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, by fork G1 (`explorations/coordinator/CLIMB-BATCH-39.md`, "Forks the batch takes", item 4).

1. **R-1169** (`fca32b6036`), forOpExpr (`:6246-6267`). `BIG OPLUS[\T\]()` is an `OpExpr` whose one argument is `()`. forOpExpr evaluated its operands through evaluateSubExprsAppropriately, which visits the `VoidLiteralExpr` and pushes `FVoid`; the callee takes no parameter, so the `FVoid` stayed under the result, and the enclosing call's `invokeinterface apply` found it as its receiver: 'IncompatibleClassChangeError ... FVoid does not implement ... Arrow'. Such an operand (one argument `()` at a void domain) now goes through evalArg, which pushes nothing for `()` (`:8588-8589`), as the tuple-operand case already did. The library's `SUM a` and `BIG MAX a` (`Library/FortressLibrary.fss:3724-3725`, `:3756-3757`) are this shape.
2. **R-643** (`326dbf9240`), the generic branch of forMethodInvocation (`:8016-8017`) and the new genericMethodFinderName (`:3375-3397`). The call named the finder from the checker's overloading schema, which writes the declaration's types at the receiver's instance of the declaring trait where the receiver is a trait's `self`: `H` for `E` where `Twice[\H\] extends Gen[\H\]` calls `Gen[\E\]`'s `mp[\G\]`, and `T` and `0` for `T` and `b0` where `Vector[\T,s0\]` calls `Array1[\T,b0,s0\]`'s `ivmap`. generateGenericMethod names the finder from the declaration with its trait's own static parameters (`:3303`), so the names differed: 'NoSuchMethodError'. The call now finds, among the receiver type's methods of the name and static-parameter count, the declaration whose own finder name equals the schema's name, or whose types at the receiver's instance (allMethods' replacer), its own static parameters at their bounds, give the schema's name, and calls the finder by the declaration's name. Where none matches, the schema's name stands, as before.
3. **R-1170** (`ff29de42bc`), dumpMethodChaining (`:1121-1129`), the new laterSupertraitBridges (`:1331-1379`), parameterTypesAtInstance (`:1381-1410`) and genericNarrowingFinder (`:1417-1431`, extracted from dumpOverloadedMethodChaining, which now calls it at `:1907`). A trait's or object's class extends the class of its first supertrait only (forTraitDecl) and forwards the declared methods of the others (dumpMethodChaining), but not their bridges: `Vector`'s class, which extends `AnyVector`'s, lacked the finder
~~~~

## [S16] explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md:11-20, 5597 bytes, cut at 2500.

~~~~
## What changed and why

The rows, one at a time, each with its test first and its own commit:

1. **R-1138, a narrowing bridge's target (4bf04e027).** `generateForwardingFor` computed both the source's and the target's descriptor through `inst`, the instance of the inherited declaration's trait. For the narrowing bridge the target is the type's own declaration, whose types name the type's own static parameters; where the parent names a static parameter as the type names one of its own, `inst` replaced the type's own: `Vc[\T\] extends Ar[\T\]`, `Ar[\T\] extends Par[\Ar[\T\], T\]`, so `Par`'s `T ↦ Ar[\T\]` turned `Vc`'s `tab(f: ZZ32 -> T): Vc[\T\]` into `tab(Arrow⟦ZZ32,Ar⟦ZZ32⟧⟧): Vc⟦Ar⟦ZZ32⟧⟧`. `generateForwardingFor` now takes the target's instance as a parameter of its own (`CodeGen.java:815-829`, `:873-881`); the seven-argument form passes `inst` for both, as before, and the narrowing bridge passes `null` (`:1756`).
2. **R-1137, a closure's `self` through a trait (02f54d94a).** A generic method compiles to a generic function whose first parameter, `self`, has the static parameter `☝`, the type of `self` at the call; its class's `apply` casts that argument to the declaring trait's or object's class and the body's method takes it so (`generateGenericFunctionClass`, `forceCastParam0InApply`). The body's variable for `self` kept the type `☝`, so a closure that captured `self` took `☝` as a static parameter and a field at `☝`: called through `p: Gen[\ZZ32\]`, the field held a `Gen⟦ZZ32⟧`, and the closure's `invokevirtual Holder.g` failed verification. `GenericMethodBodyMakerFnDecl` now takes the declaring type and gives it to `self`'s parameter in the body (`CodeGen.java:2918-2955`), from `generateGenericMethod` with `STypesUtil.declToTraitType(currentTraitObjectDecl)` (`:3053`), the type `addSelf` gives `self` in a method without static parameters. The closure then holds `self` at the object's class, the method body's own type for it (javap of the probe `GenSelfDirect`: `the_function(GenSelfDirect$Holder, ...)` after `apply`'s `checkcast GenSelfDirect$Holder`).
3. **R-1149, a getter's narrower answer (3df9704c1).** `dumpOverloadedMethodChaining` classifies each declaration of `toConsider` against the type's own and writes a narrowing bridge where the own narrows it. `toConsider` (`STypesUtil.properlyInheritedMethodsNotIdenticallyCovered`) drops a declaration that another inherited one covers at the same parameter types, and the
~~~~

## [S17] explorations/compile-ladder/rung-compiled-one-library-walls/SKEPTIC.md, "Findings"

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

## [S18] explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md, "Step 7 on the rung's list"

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

## [S19] explorations/compile-ladder/plan-31/probes/switch-rehearsal.md, "2. The walls, in the order met"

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

## [S20] explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md, "1. The two generic `^T` from an api: the ladder's procedure, not a gap"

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

## [S21] explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md, "3. C4's step in this route"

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

## [S22] explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md, "2. The mechanism, in small programs"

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

## [S23] explorations/compile-ladder/rung-library-scalar-float/REPORT.md, "3. R-1355: the trace and the repair"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-scalar-float/REPORT.md#3. R-1355: the trace and the repair'`

explorations/compile-ladder/rung-library-scalar-float/REPORT.md:87-97, 2761 bytes, cut at 2500.

~~~~
## 3. R-1355: the trace and the repair

An instrumented copy of `TypeSchemaAnalyzer.scala`, compiled into `tmp/` ahead of the build on the class path, printed `emptyWithBounds`'s constraint for the planner's shape (`SizR.fss`: `AddG[\T extends AddG[\T\]\]` with `PLUS(self, other: T)`, `Vec[\T extends Numb, nat s\] extends { Arr[\T, ZZ32\], AddG[\Vec[\T,s\]\] }`, `Arr` below a trait that `excludes { Numb }`, and `PLUS[\T extends { Numb, AddG[\T\] }, nat s\](x: Vec[\T,s\], y: T)`):

    EWB body=(AND(Vec[\T$13,s$14\],(AddG[\T$15\] & {T$15})), AND(T$13,T$15))
    EWB c=And(Map(#r337 -> TPrimitive(Set(#z110),Set(),Set(#z110),Set(BottomType),Set(),Set()), #z110 -> TPrimitive(Set(Vec[\#r337,s$14\], #r337),Set(),Set(Vec[\#r337,s$14\], #r337),Set(),Set(),Set(AddG[\#z110\]))),Map(),Map()) ...
    EWB disjunct And(...) : unify None

The meet's one disjunct makes the group's parameter `#z110` both below and above `Vec[\#r337,s$14\]` and `#r337`, the vector's element: `X = T = Vec[\T,s\]`. The first equality comes from the vector's own instance of the group (two instances of `AddG` on one value must be one, `Specification/basic/traits.tex:390-395`), the second from `T`'s bound `AddG[\T\]` met with `X`'s. No finite type is its own vector's element. The unifier refuses the fixed point (`Formula.scala:733-736`, `tError`) and answers `None`, and `emptyWithBounds` read a disjunct without a unifier as not empty (base `TypeSchemaAnalyzer.scala:515`), so the pair was "Invalid overloading". The scalar-left form (`SizL.fss`) gives the same constraint, `#s1m4 = #tyo6 = Vec[\#tyo6,s$14\]`. The unsized block passes because `Arr[\T,I\]` is no group: only the bounds make `X = T`, and then `Arr & T` is empty by the exclusion.

The repair, `forcesCycle` (`TypeSchemaAnalyzer.scala:529-556`), called only where `unify` answers `None` (`:516`): it reads the disjunct's equalities as the unifier reads them (`Formula.getEquality`: a type both a lower and an upper bound of a variable), merges the variables made equal into classes, and answers true where a trait type in a class holds, in a static argument, a variable of a class on a path back to it. Such a disjunct has no solution, so it is read as empty. A variable at the top of an intersection or union does not count (`X = X & A` has solutions). After the repair, with the build: `SizR`, `SizL` and the planner's `SizedCombineOwn`, `SizedCombineOwnG` and `SizedCombineOwnNoNat` type check, exit 0; `SizedCombineOwnNoGrp` stays accepted; and a pa
~~~~
