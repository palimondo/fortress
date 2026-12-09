<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that c065187c3..b9bc77376 added, changed or removed (the batch 39b, landed at 2f1b01c2d, and the landing's own steps to b9bc77376), written by evidence.py. -->

# The entries that the range changed

- The batch, c065187c3..2f1b01c2d: 30 entries: F-37, F-53, F-92, F-128, F-129, F-137, F-181, F-228, F-240, F-251, F-270, F-307, F-342, F-368, F-373, F-376, F-377, F-378, F-393, F-426, F-443, F-444, F-448, F-450, F-451, F-455, F-456, F-457, F-458, F-459
- After the landing, 2f1b01c2d..b9bc77376: 3 entries: P-29, P-30, P-87
- Now over 600 characters: 33 of 33: F-37, F-53, F-92, F-128, F-129, F-137, F-181, F-228, F-240, F-251, F-270, F-307, F-342, F-368, F-373, F-376, F-377, F-378, F-393, F-426, F-443, F-444, F-448, F-450, F-451, F-455, F-456, F-457, F-458, F-459, P-29, P-30, P-87

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-37, changed

- Size: at the base 911 characters; at the landing 971 characters; now 971 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-37 **On the compiled path, a `typecase` clause on a sized type tests the value's own class, also when the size is a static parameter of the enclosing function.** The test is one `INSTANCEOF` on the class of the instantiation, as `Vec⟦FZZ32,3⟧` for `Vec[\ZZ32,3\]`. In a generic function, the class loader puts in the size when it makes the function's instance. So a `typecase` tells `Vec[\ZZ32,3\]` from `Vec[\ZZ32,4\]` without reading the size's descriptor, the object that carries a size at run time (P-41). Limit: a `typecase` that is a whole function body, whose clause values are coerced to the declared return type, as integer literals to `ZZ32`, crashes code generation, with a size or without (R-340, a crash, 'Error trying to close method scope', that several forms share). Gated by `compiler_tests/NatRtCase` and `NatRtCaseGen`; the bytecode was read in `perf-probes/nat/size-probes.md` section 4.

Now:

- F-37 **On the compiled path, a `typecase` clause on a sized type tests the value's own class, also when the size is a static parameter of the enclosing function.** The test is one `INSTANCEOF` on the class of the instantiation, as `Vec⟦FZZ32,3⟧` for `Vec[\ZZ32,3\]`. In a generic function, the class loader puts in the size when it makes the function's instance. So a `typecase` tells `Vec[\ZZ32,3\]` from `Vec[\ZZ32,4\]` without reading the size's descriptor, the object that carries a size at run time (P-41). A `typecase` that is a whole function body, whose clause values are numerals, compiles and runs, each numeral converted at the declared return type where it stands (`compiler_tests/TypecaseBodyCoerceRungG`); with a size it is not run since then (R-340, a crash, 'Error trying to close method scope', that several other forms share). Gated by `compiler_tests/NatRtCase` and `NatRtCaseGen`; the bytecode was read in `perf-probes/nat/size-probes.md` section 4.

History blocks of the range:

- Written by the gather: 2026-12-09 12:44Z · rewritten · from `explorations/compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung N's record: the sentences its fixes make false, in its words (R-1151, R-1295, R-980, R-963, R-1334, R-340) (cites [S1])

## F-53, changed

- Size: at the base 1904 characters; at the landing 1906 characters; now 1906 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 39's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 39's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

Now:

- F-53 **At the last landed gate, climb batch 39b's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 39b's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-09 15:02Z · rewritten · by climb batch 39b commit stage: the landed gate's figures, from compile-ladder/climb-batch-39b/gate/distance.txt (#total 0, #crash none, the 14 components of its first line) and checker-count.txt (#total 0, #crash none); the batch number in the title and the evidence

## F-92, changed

- Size: at the base 1612 characters; at the landing 1770 characters; now 1770 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-92 **The one library declares the order on pairs and triples, and on the comparison values, by `<`, `CMP` and `LEXICO`.** The order operators on pairs and triples bound each element by `StandardPartialOrder`. The bound follows the team's bodies, which compare the elements by `CMP`, which `StandardPartialOrder` declares, and `LEXICO` (`a874948ac:Library/FortressLibrary.fss:4290-4294`), and it builds P-154, by which a pair of floats stays ordered (way 1b of `reviews/tuple-comparisons-judgement.md`; `compile-ladder/rung-tuple-orders/REPORT.md` section 1). Walk refuses at the call a tuple with an element whose type is not a partial order, as `()`, also where earlier elements decide, as `(1,()) < (2,())`. It refuses numbers of two run-time types at one position (R-1211, walk takes their join; `tests/TupleOrderMixedRefused.fss`). Operands whose declared type fixes their element types, as `p: (ZZ32,RR64) = (1,2)`, convert and compare. `CMP` agrees with `<`. Unordered deciding elements give `false`, or `Unordered` for `CMP`. With `Unordered` on the right, `LEXICO` follows the specification's table: `LessThan` and `GreaterThan` give themselves, and `EqualTo` gives `Unordered` (`Specification/advanced-lib/comparison.tex`, "Top-level Total Comparison Values"; source `Library/FortressLibrary.fss`, the comparison values' `LEXICO` and `CMP`). Gated by `tests/TupleOrder*` and `tests/LexicoUnorderedWalk.fss`. Detail: `compile-ladder/rung-tuple-orders/REPORT.md` sections 1 and 6; for `CMP` and `LEXICO`, `compile-ladder/rung-library-numbers-comparisons/REPORT.md`, "What changed and why, row by row".

Now:

- F-92 **The one library declares the order on pairs and triples, and on the comparison values, by `<`, `CMP` and `LEXICO`.** The order operators on pairs and triples bound each element by `StandardPartialOrder`. The bound follows the team's bodies, which compare the elements by `CMP`, which `StandardPartialOrder` declares, and `LEXICO` (`a874948ac:Library/FortressLibrary.fss:4290-4294`), and it builds P-154, by which a pair of floats stays ordered (way 1b of `reviews/tuple-comparisons-judgement.md`; `compile-ladder/rung-tuple-orders/REPORT.md` section 1). Walk refuses at the call a tuple with an element whose type is not a partial order, as `()`, also where earlier elements decide, as `(1,()) < (2,())`. Numerals of two defaults at one position meet at the narrowest default, and typed numbers at the narrowest type that holds them, as `(1,2) < (1,2.5)` is `true` (`tests/TupleOrderMixedWalk.fss`); numbers of types that meet at no narrowest type, as a `ZZ64` and an `RR64`, are refused. Operands whose declared type fixes their element types, as `p: (ZZ32,RR64) = (1,2)`, convert and compare. `CMP` agrees with `<`. Unordered deciding elements give `false`, or `Unordered` for `CMP`. With `Unordered` on the right, `LEXICO` follows the specification's table: `LessThan` and `GreaterThan` give themselves, and `EqualTo` gives `Unordered` (`Specification/advanced-lib/comparison.tex`, "Top-level Total Comparison Values"; source `Library/FortressLibrary.fss`, the comparison values' `LEXICO` and `CMP`). Gated by `tests/TupleOrder*` and `tests/LexicoUnorderedWalk.fss`. Detail: `compile-ladder/rung-tuple-orders/REPORT.md` sections 1 and 6; for `CMP` and `LEXICO`, `compile-ladder/rung-library-numbers-comparisons/REPORT.md`, "What changed and why, row by row".

History blocks of the range:

- Written by the gather: 2026-12-09 12:48Z · rewritten · from `explorations/compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why" · by climb batch 39b gather: rung W's record: the sentences its fixes make false, in its words (R-510, R-511, R-1249, R-395, R-1211, R-1296, R-980, R-49, R-1025) (cites [S2])

Report sections that the entry cites: [S3] `Specification/advanced-lib/comparison.tex`, "Top-level Total Comparison Values"; [S4] `compile-ladder/rung-library-numbers-comparisons/REPORT.md`, "What changed and why, row by row".

## F-128, changed

- Size: at the base 1889 characters; at the landing 1889 characters; now 1889 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-128 **Under walk, the interpreter converts a value by coercion at a parameter, at an overloaded call that no declaration fits without coercion, and at a typed binding or assignment.** A varargs parameter converts too. At every overloaded call, walk dispatches again after it converts. So where the chosen declaration is generic and its instance takes an argument only by a conversion, walk converts the argument and dispatches the converted arguments again, and the most specific declaration for the converted values runs. In two cases walk keeps that generic instance, with no second dispatch: an overloaded dotted method, and a position whose conversion `Coercions.coercionFor` does not find, such as a tuple, which converts element by element where it converts at all (R-395, below). Walk chooses the coercion by the run-time value (P-59). Not converted, as measured: a value other than a numeral at a declared return (R-387; a numeral converts there, F-341); a coercion with its own static parameter, unless it is a numeral coercion (R-513); an overloaded function's tuple parameter or a tuple-typed field (R-395); and a function argument by the arrow coercion (R-1083), which the compiled path converts, but not to a function type of no parameters (R-1084). Not converted, by the code, and not measured: a varargs or keyword element of the specification's tuple coercion. `Coercions.coerceTuple` returns no conversion at a varargs element and has no case for a keyword element; keyword parameters are built on neither path (R-652). Gated by `tests/Coercion*RungC.fss` and `tests/DispatchConvertedAgain.fss`. Detail: `compile-ladder/rung-interp-coercion/REPORT.md` sections 1, 5 and 9; for the generic instance dispatched again, `compile-ladder/rung-walk-dispatch/REPORT.md` section 5.2; for the arrow coercion, `compile-ladder/rung-closure-name-once/SKEPTIC.md`, "3. My programs".

Now:

- F-128 **Under walk, the interpreter converts a value by coercion at a parameter, at an overloaded call that no declaration fits without coercion, and at a typed binding or assignment.** A varargs parameter converts too. At every overloaded call, walk dispatches again after it converts. So where the chosen declaration is generic and its instance takes an argument only by a conversion, walk converts the argument and dispatches the converted arguments again, and the most specific declaration for the converted values runs. In one case walk keeps that generic instance, with no second dispatch: an overloaded dotted method. `Coercions.coercionFor` finds a tuple's conversion element by element (`TupleCoercion`), so an overloaded function's tuple parameter and a tuple-typed field convert (`tests/CoercionTupleOverload.fss`). Walk chooses the coercion by the run-time value (P-59). Not converted, as measured: a value other than a numeral at a declared return (R-387; a numeral converts there, F-341); a coercion with its own static parameter, unless it is a numeral coercion (R-513); and a function argument by the arrow coercion (R-1083), which the compiled path converts, but not to a function type of no parameters (R-1084). Not converted, by the code, and not measured: a varargs or keyword element of the specification's tuple coercion. `Coercions.coerceTuple` returns no conversion at a varargs element and has no case for a keyword element; keyword parameters are built on neither path (R-652). Gated by `tests/Coercion*RungC.fss`, `tests/CoercionTupleOverload.fss` and `tests/DispatchConvertedAgain.fss`. Detail: `compile-ladder/rung-interp-coercion/REPORT.md` sections 1, 5 and 9; for the generic instance dispatched again, `compile-ladder/rung-walk-dispatch/REPORT.md` section 5.2; for the arrow coercion, `compile-ladder/rung-closure-name-once/SKEPTIC.md`, "3. My programs".

History blocks of the range:

- Written by the gather: 2026-12-09 12:48Z · rewritten · from `explorations/compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why" · by climb batch 39b gather: rung W's record: the sentences its fixes make false, in its words (R-510, R-511, R-1249, R-395, R-1211, R-1296, R-980, R-49, R-1025) (cites [S2])

Report sections that the entry cites: [S5] `compile-ladder/rung-closure-name-once/SKEPTIC.md`, "3. My programs".

## F-129, changed

- Size: at the base 2454 characters; at the landing 2644 characters; now 2644 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-129 **On the compiled path, a size travels at run time as a descriptor from `RTTIsize.of`, one per size value.** It builds P-41, the curator's decision that a size travels at run time as a descriptor object. In a run-time subtype test, a size's descriptor, such as that of the 3 of `Vec[\3\]`, is a supertype only of an equal size. A program whose sizes are known at compile time loads, dispatches and runs compiled, apart from the open cases below. A size read as a value is a `ZZ32` that the class loader writes in, `FZZ32.make` of an `int`; beyond 31 bits it writes `FZZ32.makeSize` of the size's digits, which raises a `java.lang.Error` at run time that no `catch` sees (the route read in `MethodInstantiater.visitMethodInsn`; the error observed in a probe), where the rule asks an `IntegerOverflow` (F-140, the rule for a size read as a value; R-962). Closures and tasks capture a size as a free static parameter (F-135). A size that `reflect` makes from a number known only at run time runs compiled, read back or dispatched on (`tests/NatReflectTest.fss`, observed under both libraries with the `NatReflect` jar); a generic declaration called on such a size through the checker's opening of `NatParam` dies (F-270, R-1173). By reading, no optimization uses a size: `compiler/optimization/` holds only `Unbox.java`, which no compiler code calls, and a dispatched call tests a size once per overload arm tried (`OverloadSet`, `SizeLiteralStructure`). The classes that this design loads, their bytes and its loop costs are not measured. Its dispatcher's lookup of a literal size's descriptor measured 0.9 ns in one measurement, the median of six runs from −2.2 to 7.0 ns, on a dispatched call of about 23 ns. On the size probes' two designs that were not built, descriptor classes stamped for each size (A) and a class for each number (B) (`perf-probes/nat/size-cost.md` section 1), a loop bounded by a size was not measurably faster than one bounded by the storage's length. Also open: a `ZZ32Vector` passed to a generic constructor fails at load (F-183, R-408); an object that extends two instantiations of one trait, one at a static parameter, passes the checker and dies at load (F-48, R-414); walk refuses at load overloads on two sizes that the compiled run dispatches (F-155, R-416). Gated by `compiler_tests/NatRt*`. Detail: `compile-ladder/rung-size-runtime/REPORT.md` sections 1, 9 and 12; `perf-probes/nat/size-cost.md`, "The answers".

Now:

- F-129 **On the compiled path, a size travels at run time as a descriptor from `RTTIsize.of`, one per size value.** It builds P-41, the curator's decision that a size travels at run time as a descriptor object. In a run-time subtype test, a size's descriptor, such as that of the 3 of `Vec[\3\]`, is a supertype only of an equal size. A program whose sizes are known at compile time loads, dispatches and runs compiled, apart from the open cases below. A size read as a value is a `ZZ32` that the class loader writes in, `FZZ32.make` of an `int`; beyond 31 bits it writes `FZZ32.makeSize` of the size's digits, which raises a `java.lang.Error` at run time that no `catch` sees (the route read in `MethodInstantiater.visitMethodInsn`; the error observed in a probe), where the rule asks an `IntegerOverflow` (F-140, the rule for a size read as a value; R-962). Closures and tasks capture a size as a free static parameter (F-135). A size that `reflect` makes from a number known only at run time runs compiled, read back or dispatched on (`tests/NatReflectTest.fss`, observed under both libraries with the `NatReflect` jar); a generic declaration called on such a size through the checker's opening of `NatParam` is instantiated when the call runs, the size read off the value (F-270; `compiler_tests/NatOpenRun`); a value it returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369). By reading, no optimization uses a size: `compiler/optimization/` holds only `Unbox.java`, which no compiler code calls, and a dispatched call tests a size once per overload arm tried (`OverloadSet`, `SizeLiteralStructure`). The classes that this design loads, their bytes and its loop costs are not measured. Its dispatcher's lookup of a literal size's descriptor measured 0.9 ns in one measurement, the median of six runs from −2.2 to 7.0 ns, on a dispatched call of about 23 ns. On the size probes' two designs that were not built, descriptor classes stamped for each size (A) and a class for each number (B) (`perf-probes/nat/size-cost.md` section 1), a loop bounded by a size was not measurably faster than one bounded by the storage's length. Also open: a `ZZ32Vector` passed to a generic constructor fails at load (F-183, R-408); an object that extends two instantiations of one trait, one at a static parameter, passes the checker and dies at load (F-48, R-414); walk refuses at load overloads on two sizes that the compiled run dispatches (F-155, R-416). Gated by `compiler_tests/NatRt*`. Detail: `compile-ladder/rung-size-runtime/REPORT.md` sections 1, 9 and 12; `perf-probes/nat/size-cost.md`, "The answers".

History blocks of the range:

- Written by the gather: 2026-12-09 12:41Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung S's record: the sentences its fixes make false, in its words (R-1171, R-1363, R-1335, R-983, R-1333, R-1364, R-1173), the skeptic's rows numbered (cites [S6])

Report sections that the entry cites: [S7] `perf-probes/nat/size-cost.md`, "The answers".

## F-137, changed

- Size: at the base 1755 characters; at the landing 1822 characters; now 1822 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-137 **Under walk, a generic call's static arguments are inferred with coercion, also for the declaration that an overloaded call chooses.** It builds P-74, by which a generic call over mixed integer widths takes the narrowest type into which its arguments coerce, and P-46, by which an overloaded call chooses its declaration first and only then instantiates it, so that a conversion other than a numeral's own never changes which declaration runs when one already fits. A lone type parameter takes the narrowest of its arguments' run-time types, their coercion targets and its bounds that admits every argument. So `ZZ32` with `ZZ64` gives `ZZ64`. `ZZ64` with `RR64` gives the declared bound, the only candidate that admits both, since a `ZZ64` goes into `RR64` only when written out (P-74). With no narrowest candidate, it takes its bound or the arguments' join, as F-141 says. As in the compiled checker (F-73), a type parameter that another argument fixes, through a type such as `Box[\T\]`, lets a narrower argument convert at a parameter typed `T`. Walk chooses the type from the run-time types, so where a static type is wider than its value the two paths instantiate differently, walk's deliberate departure under P-59 (R-509). The rule does not reach a static argument that only the call's result mentions, at a typed binding (R-510), nor a varargs parameter (R-511) or a tuple parameter (R-1249) over mixed widths. Nor does it reach, by inference and not measured, a numeral that fits `ZZ32` passed alone for a parameter whose bound a `ZZ32` neither extends nor coerces into, since walk reads such a numeral as a `ZZ32` (P-76). Gated by `tests/InferCoercionRungK.fss`. Detail: `compile-ladder/rung-inference-walk/REPORT.md` sections 2 and 9.

Now:

- F-137 **Under walk, a generic call's static arguments are inferred with coercion, also for the declaration that an overloaded call chooses.** It builds P-74, by which a generic call over mixed integer widths takes the narrowest type into which its arguments coerce, and P-46, by which an overloaded call chooses its declaration first and only then instantiates it, so that a conversion other than a numeral's own never changes which declaration runs when one already fits. A lone type parameter takes the narrowest of its arguments' run-time types, their coercion targets and its bounds that admits every argument. So `ZZ32` with `ZZ64` gives `ZZ64`. `ZZ64` with `RR64` gives the declared bound, the only candidate that admits both, since a `ZZ64` goes into `RR64` only when written out (P-74). With no narrowest candidate, it takes its bound or the arguments' join, as F-141 says. As in the compiled checker (F-73), a type parameter that another argument fixes, through a type such as `Box[\T\]`, lets a narrower argument convert at a parameter typed `T`. Walk chooses the type from the run-time types, so where a static type is wider than its value the two paths instantiate differently, walk's deliberate departure under P-59 (R-509). The rule reaches a varargs parameter and a tuple parameter's elements, and a static argument that the call's result mentions is fixed by the expected type at a typed binding, a top-level variable, a field, an assignment and a declared return type (F-459). It does not reach, by inference and not measured, a numeral that fits `ZZ32` passed alone for a parameter whose bound a `ZZ32` neither extends nor coerces into, since walk reads such a numeral as a `ZZ32` (P-76). Gated by `tests/InferCoercionRungK.fss`. Detail: `compile-ladder/rung-inference-walk/REPORT.md` sections 2 and 9.

History blocks of the range:

- Written by the gather: 2026-12-09 12:48Z · rewritten · from `explorations/compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why" · by climb batch 39b gather: rung W's record: the sentences its fixes make false, in its words (R-510, R-511, R-1249, R-395, R-1211, R-1296, R-980, R-49, R-1025) (cites [S2])
- Written by climb batch 39b's review: 2026-12-09 13:30Z · rewritten · by climb batch 39b's review: climb batch 39b's review: the sentence after rung W's rewrite reads as a statement of its own, where its 'Nor' followed a negative sentence that the rewrite made positive

## F-181, changed

- Size: at the base 1414 characters; at the landing 1442 characters; now 1442 characters, over 600.
- Section now: "The territory map".

At the base:

- F-181 **The code generator compiles a function, method, object or trait declaration that carries a `where` clause in its own header, and emits nothing for the clause.** The clause's constraints are the checker's. The code generator refuses every function or method with a contract (R-701). A trait's or object's contract does not reach that refusal: the disambiguator drops it (R-781). F-255 says how each path reads a `where` clause on an `extends` entry (R-774). The `fortress-repo` skill's `references/compiler.md`, "What the compiled path cannot compile yet", lists the constructs that the code generator has no case for. A trait whose `comprises` clause lists a type at a `where`-clause size, of `NatParam`'s shape, compiles; a call that opens its value to the size dies at load (R-1173). Where a generic type that such a clause lists gives a member's body, the member compiles too, through the kind environment (F-384). A function's or method's own clause that introduces a `where`-clause variable compiles, and the compiled call dies (R-867). Tests: `compiler_tests/WhereBoundFunctionCompiled`, `WhereBoundMethodCompiled`, `WhereBoundObjectCompiled`, `WhereBoundTraitMethodCompiled`, `ComprisesWhereFunctionalMethodCompiled`; `XXXFunctionContractCodeGeneration`; the `XXXNatOpenRun` pair; the `XXXWhereVariableCallCompiled` pair. Detail: `compile-ladder/rung-codegen-where/REPORT.md`, sections 1, 2 and 5.

Now:

- F-181 **The code generator compiles a function, method, object or trait declaration that carries a `where` clause in its own header, and emits nothing for the clause.** The clause's constraints are the checker's. The code generator refuses every function or method with a contract (R-701). A trait's or object's contract does not reach that refusal: the disambiguator drops it (R-781). F-255 says how each path reads a `where` clause on an `extends` entry (R-774). The `fortress-repo` skill's `references/compiler.md`, "What the compiled path cannot compile yet", lists the constructs that the code generator has no case for. A trait whose `comprises` clause lists a type at a `where`-clause size, of `NatParam`'s shape, compiles, and a call that opens its value to the size runs, the callee instantiated when the call runs. Where a generic type that such a clause lists gives a member's body, the member compiles too, through the kind environment (F-384). A function's or method's own clause that introduces a `where`-clause variable compiles, and the compiled call dies (R-867). Tests: `compiler_tests/WhereBoundFunctionCompiled`, `WhereBoundMethodCompiled`, `WhereBoundObjectCompiled`, `WhereBoundTraitMethodCompiled`, `ComprisesWhereFunctionalMethodCompiled`; `XXXFunctionContractCodeGeneration`; the `NatOpenRun` pair; the `XXXWhereVariableCallCompiled` pair. Detail: `compile-ladder/rung-codegen-where/REPORT.md`, sections 1, 2 and 5.

History blocks of the range:

- Written by the gather: 2026-12-09 12:41Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung S's record: the sentences its fixes make false, in its words (R-1171, R-1363, R-1335, R-983, R-1333, R-1364, R-1173), the skeptic's rows numbered (cites [S6])

Report sections that the entry cites: [S8] `references/compiler.md`, "What the compiled path cannot compile yet".

## F-228, changed

- Size: at the base 2484 characters; at the landing 2477 characters; now 2477 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-228 **Under walk, a clause form that writes no static argument, a reduction or a comprehension, instantiates its big operator by a declared type, else by the join of its elements' run-time types.** It builds P-48; the declared type and the join are walk's own until walk takes the checker's expected type after the switch-over (P-12), and R-1008 holds where they differ (`compile-ladder/rung-walk-elements/REPORT.md` section 1). The declared type is a local variable's, or a top-level or local function's declared return type, for either also where the clause form ends a block. A method's return type, a top-level variable, a field, an assignment, a function expression, a branch, a call's argument and another clause form's body do not direct it. Otherwise the clauses run once into the library's collector, `__elemsOf`, which keeps the elements in order, typed at the join of their run-time types; the operator is instantiated at that join, and the reduction runs over the collected elements, so each body runs once. A declared type or a join that does not fit falls back to the instance that no hint gives: a plain-bounded parameter takes its bound, and an F-bounded one stays open (F-143). So a `SUM` of `ZZ32` and `RR64` values, whose join `Number` is outside the bound, runs with each `+` at its operands' types. The same holds with no element and no declared type. The library declares `__bigOperator`'s local function `body(i: I): L` (`Library/FortressLibrary.fss`); walk runs it only because the big operator is so instantiated, not at `BottomType`. A big operator whose declared result is a trait of its own is read through the `BigReduction`, `Comprehension` or `BigOperator` that the trait extends. Open defects: an empty clause form that no declared type directs takes its bound or stays open (R-716); a comprehension inside another clause form that a declared type instantiates is built at its own elements' join, which the outer instance can refuse (R-717); a clause form that is a call's argument gets no declared type (R-510, R-705). Gated by `tests/UnwrittenListMapComprehensionWalk`, `UnwrittenComprehension*Walk`, `ComprehensionTypedBindingWalk`, `UnwrittenSetBigOperatorsWalk`, `UnwrittenEmptyFloatSumWalk`, `IntMapComprehensionTypedWalk` and `UserBigOperatorResultTraitWalk`. Detail: `compile-ladder/rung-walk-elements/REPORT.md` sections 1, 5 (5.3 lists the contexts) and 10, decision 6; `compile-ladder/rung-walk-overload-if/REPORT.md` section 1, "R-718".

Now:

- F-228 **Under walk, a clause form that writes no static argument, a reduction or a comprehension, instantiates its big operator by a declared type, else by the join of its elements' run-time types.** It builds P-48; the declared type and the join are walk's own until walk takes the checker's expected type after the switch-over (P-12), and R-1008 holds where they differ (`compile-ladder/rung-walk-elements/REPORT.md` section 1). The declared type is a local variable's, or a top-level or local function's declared return type, for either also where the clause form ends a block. A method's return type, a top-level variable, a field, an assignment, a function expression, a branch, a call's argument and another clause form's body do not direct it. Otherwise the clauses run once into the library's collector, `__elemsOf`, which keeps the elements in order, typed at the join of their run-time types; the operator is instantiated at that join, and the reduction runs over the collected elements, so each body runs once. A declared type or a join that does not fit falls back to the instance that no hint gives: a plain-bounded parameter takes its bound, and an F-bounded one stays open (F-143). So a `SUM` of `ZZ32` and `RR64` values, whose join `Number` is outside the bound, runs with each `+` at its operands' types. The same holds with no element and no declared type. The library declares `__bigOperator`'s local function `body(i: I): L` (`Library/FortressLibrary.fss`); walk runs it only because the big operator is so instantiated, not at `BottomType`. A big operator whose declared result is a trait of its own is read through the `BigReduction`, `Comprehension` or `BigOperator` that the trait extends. Open defects: an empty clause form that no declared type directs takes its bound or stays open (R-716); a comprehension inside another clause form that a declared type instantiates is built at its own elements' join, which the outer instance can refuse (R-717); a clause form that is a call's argument gets no declared type (R-705). Gated by `tests/UnwrittenListMapComprehensionWalk`, `UnwrittenComprehension*Walk`, `ComprehensionTypedBindingWalk`, `UnwrittenSetBigOperatorsWalk`, `UnwrittenEmptyFloatSumWalk`, `IntMapComprehensionTypedWalk` and `UserBigOperatorResultTraitWalk`. Detail: `compile-ladder/rung-walk-elements/REPORT.md` sections 1, 5 (5.3 lists the contexts) and 10, decision 6; `compile-ladder/rung-walk-overload-if/REPORT.md` section 1, "R-718".

History blocks of the range:

- Written by the gather: 2026-12-09 12:48Z · rewritten · from `explorations/compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why" · by climb batch 39b gather: rung W's record: the sentences its fixes make false, in its words (R-510, R-511, R-1249, R-395, R-1211, R-1296, R-980, R-49, R-1025) (cites [S2])

## F-240, changed

- Size: at the base 708 characters; at the landing 710 characters; now 710 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 70 s and its distance stage 153 s at the last landed gate, climb batch 39's.** The count table records no seconds, so its time is read from the file times of the gate's log. The distance table's `#seconds` row gives 153 s, 99 s of them for `FortressLibrary`. The distance stage started at a load of 0.27, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load. Source: the file times of the gate's log, and `compile-ladder/climb-batch-39/gate/distance.txt`. Detail: `reviews/batch-16-review.md`, section 2, for the load.

Now:

- F-240 **The checker's count stage takes about 80 s and its distance stage 149 s at the last landed gate, climb batch 39b's.** The count table records no seconds, so its time is read from the file times of the gate's log. The distance table's `#seconds` row gives 149 s, 99 s of them for `FortressLibrary`. The distance stage started at a load of 0.33, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load. Source: the file times of the gate's log, and `compile-ladder/climb-batch-39b/gate/distance.txt`. Detail: `reviews/batch-16-review.md`, section 2, for the load.

History blocks of the range:

- Written by the commit stage: 2026-12-09 15:02Z · rewritten · by climb batch 39b commit stage: the count stage's seconds from the file times of the gate's log, checker-count/javac.txt 14:02:40 to checker-count/run.txt 14:03:59, 79 s (step 7's log written before the stage's start); the distance stage's from compile-ladder/climb-batch-39b/gate/distance.txt, #seconds 149, FortressLibrary 99, #machine load at start 0.33; the batch number in the title and the path

## F-251, changed

- Size: at the base 1713 characters; at the landing 1877 characters; now 1877 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-251 **The compiled checker opens a type `where`-clause variable of a `comprises` clause at a call, as it opens a size.** To open a variable is to give it a fresh type of its own for the call, as the checker already does for a listed type's `nat` and `int` sizes (F-146). So the checker gives an argument whose trait lists `Box[\E\] where [\E\]` a fresh type for the call, bounded by the bound of the clause's binding, `[\E extends B\]`, and by the clause's constraints on it (F-256). It refuses that type in a place whose declared type is another type, and it gives two values two types. It also refuses the shape of Amin and Tate's 2016 unsoundness example, where such a value would prove a subtype relation that does not hold. It does not open such a trait where it reaches it as a parent (R-752). Outside its trait, a functional method of such a trait is read as a method of the trait type (`TypeAnalyzer.selfComprised`). The library's `AnyList` has such a clause, `comprises { List[\E\] } where [\E\]`, once a comment, and its `||` is checked and accepted through the opened type. Its `addLeft` and `addRight` stay in `AnyList`, whereas P-151 moves them into `List` (R-799). Walk binds the variable as a symbolic type at load, and under walk `AnyList`'s element types did not change with the clause (`tests/AnyListElementTypeWalk`). Tests: `compiler_tests/OpenTypeChecker`, `XXXOpenTypeEscapeChecker`, `XXXOpenTypeTwoChecker`, `XXXOpenTypeBoundEvidenceChecker` and `ComprisesWhereFunctionalMethodChecker`; `tests/OpenTypeWalk` and `AnyListElementTypeWalk`. Detail: `compile-ladder/rung-anylist-comprises/REPORT.md`; the probe that tested the opened type, `perf-probes/where-clauses/REPORT.md` B.1 and B.6.

Now:

- F-251 **The compiled checker opens a type `where`-clause variable of a `comprises` clause at a call, as it opens a size.** To open a variable is to give it a fresh type of its own for the call, as the checker already does for a listed type's `nat` and `int` sizes (F-146). So the checker gives an argument whose trait lists `Box[\E\] where [\E\]` a fresh type for the call, bounded by the bound of the clause's binding, `[\E extends B\]`, and by the clause's constraints on it (F-256). It refuses that type in a place whose declared type is another type, and it gives two values two types. It also refuses the shape of Amin and Tate's 2016 unsoundness example, where such a value would prove a subtype relation that does not hold. It does not open such a trait where it reaches it as a parent (R-752). Outside its trait, a functional method of such a trait is read as a method of the trait type (`TypeAnalyzer.selfComprised`). The library's `AnyList` has such a clause, `comprises { List[\E\] } where [\E\]`, once a comment, and its `||` is checked and accepted through the opened type. Its other operations, `addLeft` and `addRight`, are `List`'s alone, at its element type, as P-151 says (`Library/List.fsi:57-60`, `:88-89`); a foreign element is refused (`tests/ListAddLeftForeignElementRefusedWalk`). Walk binds the variable as a symbolic type at load, and under walk `AnyList`'s element types did not change with the clause (`tests/AnyListElementTypeWalk`). Tests: `compiler_tests/OpenTypeChecker`, `XXXOpenTypeEscapeChecker`, `XXXOpenTypeTwoChecker`, `XXXOpenTypeBoundEvidenceChecker` and `ComprisesWhereFunctionalMethodChecker`; `tests/OpenTypeWalk`, `AnyListElementTypeWalk` and `ListAddLeftForeignElementRefusedWalk`. Detail: `compile-ladder/rung-anylist-comprises/REPORT.md`; the probe that tested the opened type, `perf-probes/where-clauses/REPORT.md` B.1 and B.6.

History blocks of the range:

- Written by the gather: 2026-12-09 12:45Z · rewritten · from `explorations/compile-ladder/rung-shared-numerals-library/REPORT.md`, "10. Points to report reached" · by climb batch 39b gather: rung B's record: the sentences its fixes make false, in its words (R-1330, R-799, R-857, item 278) (cites [S9])

## F-270, changed

- Size: at the base 1607 characters; at the landing 1857 characters; now 1857 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-270 **The compiled checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size: it gives each listed type's `nat` and `int` `where`-clause sizes a fresh name for the call.** In `trait NatParam comprises { N[\n\] } where [\ nat n \]`, a `NatParam` passed where `N[\$n\]` is expected, `$n` being the checker's inference variable for the called function's size parameter, binds `$n` to the fresh size, and the call's result type carries it. An opened size is not known to differ from any size. This is the array design's way "4a" for a size known only at run time: the checker reads such a size as fixed for that call, not as unknown. P-85 leaves open, with no default, the array design's third question, whether a factory for a size known only at run time returns the unsized `Array[\E,I\]`; way 4a is the one way built on this opening. The checker also opens such a trait as a function type's result, one size for all the function's results, so it accepts a function whose results have two sizes (R-751). The code generator compiles such a trait, and a compiled call that opens its value to the size dies at load (R-1173; `compiler_tests/XXXNatOpenRun`, with `NatOpenRunLink.test`). The checker refuses a function declared at such a trait beside a generic one at its listed type as two declarations of one parameter type, where walk runs the pair (R-682). Walk's own reading of such a size is F-29's. F-251 holds the same opening for a type variable. Gated by `compiler_tests/NatOpenChecker`. Detail: `compile-ladder/rung-size-expressions/REPORT.md` sections 1 and 12.

Now:

- F-270 **The compiled checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size: it gives each listed type's `nat` and `int` `where`-clause sizes a fresh name for the call.** In `trait NatParam comprises { N[\n\] } where [\ nat n \]`, a `NatParam` passed where `N[\$n\]` is expected, `$n` being the checker's inference variable for the called function's size parameter, binds `$n` to the fresh size, and the call's result type carries it. An opened size is not known to differ from any size. This is the array design's way "4a" for a size known only at run time: the checker reads such a size as fixed for that call, not as unknown. P-85 leaves open, with no default, the array design's third question, whether a factory for a size known only at run time returns the unsized `Array[\E,I\]`; way 4a is the one way built on this opening. The checker also opens such a trait as a function type's result, one size for all the function's results, so it accepts a function whose results have two sizes (R-751). The code generator compiles such a trait, and a compiled call that opens its value to the size instantiates the callee when the call runs (`compiler_tests/NatOpenRun`, with `NatOpenRunLink.test`); a value it returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369), an array at a tuple element type dies (R-1371), and the checker refuses such a call as a juxtaposition operand (R-1370). The checker refuses a function declared at such a trait beside a generic one at its listed type as two declarations of one parameter type, where walk runs the pair (R-682). Walk's own reading of such a size is F-29's. F-251 holds the same opening for a type variable. Gated by `compiler_tests/NatOpenChecker`. Detail: `compile-ladder/rung-size-expressions/REPORT.md` sections 1 and 12.

History blocks of the range:

- Written by the gather: 2026-12-09 12:41Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung S's record: the sentences its fixes make false, in its words (R-1171, R-1363, R-1335, R-983, R-1333, R-1364, R-1173), the skeptic's rows numbered (cites [S6])

## F-307, changed

- Size: at the base 927 characters; at the landing 1419 characters; now 1419 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-307 **`ZZ64`'s and `ZZ`'s `asString` and `asExprString`, `NN32`'s and `NN64`'s `signed`, `Char`'s `codePoint` and the top-level `char` name helpers of `nativeHelpers/`.** Walk's values are unchanged. They are in the objects `ZZ64`, `ZZ` and `NN64` and the top-level `char` of `Library/FortressLibrary.fss`, and in `NN32` and `Char` of `LibraryBuiltin/FortressBuiltin.fss`. The four over `NN32`, `NN64` and `Char` name transfer helpers themselves (F-308), whose names the checker reads at those types (`NamingCzar.fortressTypeForForeignJavaType`, its three-argument form). `signed` above the signed half wraps, as the getters that keep the low bits do (F-331), and `char` keeps a code point outside 0 to 1114111, as the glue classes did (R-857). Test: `tests/NativeHelperFamilySmallWalk.fss` and `compiler_tests/NativeHelperFamilySmallCompiled`. Detail: `compile-ladder/rung-natives-small/REPORT.md`, "What changed and why".

Now:

- F-307 **`ZZ64`'s and `ZZ`'s `asString` and `asExprString`, `NN32`'s and `NN64`'s `signed`, `Char`'s `codePoint` and the top-level `char` name helpers of `nativeHelpers/`.** Walk's values are unchanged. They are in the objects `ZZ64`, `ZZ` and `NN64` and the top-level `char` of `Library/FortressLibrary.fss`, and in `NN32` and `Char` of `LibraryBuiltin/FortressBuiltin.fss`. The four over `NN32`, `NN64` and `Char` name transfer helpers themselves (F-308), whose names the checker reads at those types (`NamingCzar.fortressTypeForForeignJavaType`, its three-argument form). `signed` above the signed half wraps, as the getters that keep the low bits do (F-331), and `char` raises `IntegerOverflow` for a code point outside 0 to 1114111 on both paths, as the compiler's prelude's `makeCharacter` does (`nativeHelpers/simpleChar.java:70-74`); the compiled path also passes through that helper each `int` result that a binding declares at `Char` (`BuiltinPrimitiveRewriter.transfer`), whose values, the reader's `read` among them, lie in the range. Tests: `tests/NativeHelperFamilySmallWalk.fss`, `tests/CharCodePointOutOfRangeWalk.fss`, `compiler_tests/NativeHelperFamilySmallCompiled` and `compiler_tests/CharCodePointOutOfRangeCompiled`. Detail: `compile-ladder/rung-natives-small/REPORT.md`, "What changed and why"; `char`'s range, `compile-ladder/rung-shared-numerals-library/REPORT.md`, "5. R-857: `char`'s range".

History blocks of the range:

- Written by the gather: 2026-12-09 12:45Z · rewritten · from `explorations/compile-ladder/rung-shared-numerals-library/REPORT.md`, "10. Points to report reached" · by climb batch 39b gather: rung B's record: the sentences its fixes make false, in its words (R-1330, R-799, R-857, item 278) (cites [S9])

Report sections that the entry cites: [S10] `compile-ladder/rung-natives-small/REPORT.md`, "What changed and why"; [S11] `compile-ladder/rung-shared-numerals-library/REPORT.md`, "5. R-857: `char`'s range".

## F-342, changed

- Size: at the base 3014 characters; at the landing 3203 characters; now 3203 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-342 **The compiled checker converts a numeral where nothing fixes a type into its default.** It types a numeral by its own numeral type: `Types.INT_LITERAL` and `FLOAT_LITERAL` name `NaturalNumeral` and `RadixPointNumeral` under both libraries, the compiler's prelude declaring them too (F-79). At a place that fixes no type (an untyped binding, `Any`, `Object`, `Number`, an unbounded type parameter, a receiver, a result with no declared return type), a numeral becomes a `ZZ32`, or a `ZZ64` or `ZZ` by its value, or an `RR64` with a radix point. So a getter on a numeral or on a folded quotient of numerals is its default type's getter: `(2.5).asRR64` is `RR64`'s, and `(1/256).asRR64` is `QQ`'s, since a folded quotient of integer numerals is a `QQ` (F-339; `tests/expTest.fss`, a team test that passes compiled against the one library). A type parameter that numerals alone fix takes the narrowest default holding them all, and so do the branches of an `if` or a `try` that end in numerals alone (`LiteralDefaultResultCompiled`, `either(true)` a `ZZ64`), where walk binds the taken numeral at its own default, walk's gap (R-1296); in the choice among a call's declarations, the conversion into the default ranks as no coercion (F-408, the compiled choice of a call's declaration). The checker's typing of a numerals' array literal is F-448's. A tie among declarations at a numeral is F-366's. A numeral at a place that fixes a bounded number type, outside that type's range or rounding to an infinity there, is a static error, also as a tuple's element at a tuple type and in a result position of an `if`, a `case`, a `do` block or a `try`. Where nothing fixes a type, a radix-point numeral that rounds to an infinity at `RR64` is that infinity, with no error, a defect: P-173 converts a numeral into its default by the same conversion as at a typed place, which refuses a numeral outside its type's range (R-980). A program's type with no coercion from the numeral's type refuses a numeral. `NaturalNumeral` and `RadixPointNumeral` are written in a program only as a parameter's type, never as a type that an object or a trait extends. Each of a numeral coercion's four numbers is a `ZZ` where nothing fixes a type and converts where a place fixes a bounded number type (F-407). Source: `scala_src/typechecker/staticenv/KindEnv.scala`, `getType`; `CoercionOracle.buildCoercion`. It builds P-173's checker, P-174's rule that the numeral types are written only as parameter types, and P-174's four numbers except at a call and across components (F-407). A `typecase`'s selector keeps its own numeral type (R-963). Tests: `compiler_tests/LiteralDefaultCompiled`, `LiteralDefaultResultCompiled`, `XXXLiteralTypeUnwritable.test`, `XXXNumeralBeyondZZ32Range.test`, `XXXNumeralBeyondRangeInTuple.test`, `XXXNumeralJoinBeyondRange.test`, `XXXNumeralTypeExtendedRefused.test`, `NumeralStaticDesignCompiled` (a `v` beyond `ZZ64`). Detail: `compile-ladder/rung-numeral-checker/REPORT.md`, "1. What changed and why".

Now:

- F-342 **The compiled checker converts a numeral where nothing fixes a type into its default.** It types a numeral by its own numeral type: `Types.INT_LITERAL` and `FLOAT_LITERAL` name `NaturalNumeral` and `RadixPointNumeral` under both libraries, the compiler's prelude declaring them too (F-79). At a place that fixes no type (an untyped binding, `Any`, `Object`, `Number`, an unbounded type parameter, a receiver, a result with no declared return type), a numeral becomes a `ZZ32`, or a `ZZ64` or `ZZ` by its value, or an `RR64` with a radix point. So a getter on a numeral or on a folded quotient of numerals is its default type's getter: `(2.5).asRR64` is `RR64`'s, and `(1/256).asRR64` is `QQ`'s, since a folded quotient of integer numerals is a `QQ` (F-339; `tests/expTest.fss`, a team test that passes compiled against the one library). A type parameter that numerals alone fix takes the narrowest default holding them all, and so do the branches of an `if` or a `try` that end in numerals alone, on both paths (`LiteralDefaultResultCompiled`, `either(true)` a `ZZ64`; `tests/NumeralJoinNarrowestWalk.fss`); in the choice among a call's declarations, the conversion into the default ranks as no coercion (F-408, the compiled choice of a call's declaration). The checker's typing of a numerals' array literal is F-448's. A tie among declarations at a numeral is F-366's. A numeral at a place that fixes a bounded number type, outside that type's range or rounding to an infinity there, is a static error, also as a tuple's element at a tuple type and in a result position of an `if`, a `case`, a `do` block or a `try`. Where nothing fixes a type, a radix-point numeral that rounds to an infinity at `RR64` is refused, 'The numeral ... rounds to infinity in RR64.' (`NumeralConversion.infiniteDefaults`; `compiler_tests/RadixNumeralInfinityRefused`), as P-173 converts a numeral into its default by the same conversion as at a typed place; walk refuses it too where it takes the default (`tests/RadixNumeralInfinityRefusedWalk`). A program's type with no coercion from the numeral's type refuses a numeral. `NaturalNumeral` and `RadixPointNumeral` are written in a program only as a parameter's type, never as a type that an object or a trait extends. Each of a numeral coercion's four numbers is a `ZZ` where nothing fixes a type and converts where a place fixes a bounded number type (F-407). Source: `scala_src/typechecker/staticenv/KindEnv.scala`, `getType`; `CoercionOracle.buildCoercion`. It builds P-173's checker, P-174's rule that the numeral types are written only as parameter types, and P-174's four numbers except at a call and across components (F-407). A `typecase`'s selector is a place that fixes no type, so a numeral there takes its default (`compiler_tests/NumeralTypecaseSelector`). Tests: `compiler_tests/LiteralDefaultCompiled`, `LiteralDefaultResultCompiled`, `XXXLiteralTypeUnwritable.test`, `XXXNumeralBeyondZZ32Range.test`, `XXXNumeralBeyondRangeInTuple.test`, `XXXNumeralJoinBeyondRange.test`, `XXXNumeralTypeExtendedRefused.test`, `NumeralStaticDesignCompiled` (a `v` beyond `ZZ64`). Detail: `compile-ladder/rung-numeral-checker/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-09 12:44Z · rewritten · from `explorations/compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung N's record: the sentences its fixes make false, in its words (R-1151, R-1295, R-980, R-963, R-1334, R-340) (cites [S1])
- Written by the gather: 2026-12-09 12:48Z · rewritten · from `explorations/compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why" · by climb batch 39b gather: rung W's record: the sentences its fixes make false, in its words (R-510, R-511, R-1249, R-395, R-1211, R-1296, R-980, R-49, R-1025) (cites [S2])

Report sections that the entry cites: [S12] `compile-ladder/rung-numeral-checker/REPORT.md`, "1. What changed and why".

## F-368, changed

- Size: at the base 2298 characters; at the landing 2425 characters; now 2425 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-368 **Under walk an array literal with a declared array type is built into the library array of that type, also as an element of a tuple whose declared type names that array type.** At the top level it is built in the variable's cell: `LazilyEvaluatedCell.getValueNull` builds an immutable variable's literal when the cell is first forced, so a reader above the declaration, an importer and `forVarDecl4`'s type check all see the array; `BuildEnvironments.forVarDecl4` builds a `var` variable's. Both call `LHSEvaluator.topLevelArray`, which runs the block's code, `libraryArray`. So under walk a table of the model can be a top-level literal with a declared type, as `shp: ZZ32[9] = [...]`; such a line does not compile, since the code generator has no case for an array literal (R-1245). The declared size is checked at the top level by `forVarDecl4` and in a block by `LHSEvaluator.forLValue`, with one message (`tests/BlockArrayLiteralSize.fss`). A field declaration of an object takes the same code. Inside a tuple bound at a tuple type, `Coercions.coerceTuple` builds the literal at its element's array type by the same `libraryArray`: at `ZZ32[2]`, for a variable of tuple type and for a tuple binding over an `if` (`tests/TypedTupleArrayLiteralWalk.fss`); at `RR64[2]`, whose numerals are not their default, as `t: (RR64[2], ZZ32) = ([1 2], 3)`, observed in runs only, which no test gates (`compile-ladder/plan-39/probes/owed-rows/TupleRR64ArrayLiteral.fss`, at `690f0eaa69`). The compiled checker refuses that form against the one library (R-1334). An untyped top-level literal stays a paste (R-49); a `var` bound in a block to a literal is mutable (`tests/ArrayLiteralLocalVar.fss`), and a literal assigned to a variable is not built (R-1025). Tests: `tests/ObjectFieldArrayLiteral.fss`, `tests/TopLevelArrayLiteral.fss`, `TopLevelArrayLiteralSize.fss`, `TopLevelArrayLiteralElement.fss`, `TypedTupleArrayLiteralWalk.fss`. Detail: `compile-ladder/rung-toplevel-array-literal/REPORT.md`, "What changed and why"; the array literal in a tuple, `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why", and the runs at `RR64[2]`, its `SKEPTIC.md`, "4. My programs, old code against new", and `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "2. R-1323: closed".

Now:

- F-368 **Under walk an array literal with a declared array type is built into the library array of that type, also as an element of a tuple whose declared type names that array type.** At the top level it is built in the variable's cell: `LazilyEvaluatedCell.getValueNull` builds an immutable variable's literal when the cell is first forced, so a reader above the declaration, an importer and `forVarDecl4`'s type check all see the array; `BuildEnvironments.forVarDecl4` builds a `var` variable's. Both call `LHSEvaluator.topLevelArray`, which runs the block's code, `libraryArray`. So under walk a table of the model can be a top-level literal with a declared type, as `shp: ZZ32[9] = [...]`; such a line does not compile, since the code generator has no case for an array literal (R-1245). The declared size is checked at the top level by `forVarDecl4` and in a block by `LHSEvaluator.forLValue`, with one message (`tests/BlockArrayLiteralSize.fss`). A field declaration of an object takes the same code. Inside a tuple bound at a tuple type, `Coercions.coerceTuple` builds the literal at its element's array type by the same `libraryArray`: at `ZZ32[2]`, for a variable of tuple type and for a tuple binding over an `if` (`tests/TypedTupleArrayLiteralWalk.fss`); at `RR64[2]`, whose numerals are not their default, as `t: (RR64[2], ZZ32) = ([1 2], 3)` (`tests/TypedTupleArrayLiteralWalk.fss`). The compiled checker accepts that form against the one library (`one_library_tests/OneLibraryNumeralArrayInTuple`, `typecheck`; the code generator stops at an array literal, R-1245). An untyped literal is built at its elements' narrowest type (`tests/ArrayLiteralUntypedWalk.fss`); a `var` bound in a block to a literal is mutable (`tests/ArrayLiteralLocalVar.fss`), and a literal assigned to a variable of an array type is built at its element type (`tests/ArrayLiteralAssigned.fss`). Tests: `tests/ObjectFieldArrayLiteral.fss`, `tests/TopLevelArrayLiteral.fss`, `TopLevelArrayLiteralSize.fss`, `TopLevelArrayLiteralElement.fss`, `TypedTupleArrayLiteralWalk.fss`. Detail: `compile-ladder/rung-toplevel-array-literal/REPORT.md`, "What changed and why"; the array literal in a tuple, `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why", and the runs at `RR64[2]`, its `SKEPTIC.md`, "4. My programs, old code against new", and `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "2. R-1323: closed".

History blocks of the range:

- Written by the gather: 2026-12-09 12:44Z · rewritten · from `explorations/compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung N's record: the sentences its fixes make false, in its words (R-1151, R-1295, R-980, R-963, R-1334, R-340) (cites [S1])
- Written by the gather: 2026-12-09 12:48Z · rewritten · from `explorations/compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why" · by climb batch 39b gather: rung W's record: the sentences its fixes make false, in its words (R-510, R-511, R-1249, R-395, R-1211, R-1296, R-980, R-49, R-1025) (cites [S2])

Report sections that the entry cites: [S13] `compile-ladder/rung-toplevel-array-literal/REPORT.md`, "What changed and why"; [S14] `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why"; [S15] `SKEPTIC.md`, "4. My programs, old code against new"; [S16] `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "2. R-1323: closed".

## F-373, changed

- Size: at the base 2310 characters; at the landing 2321 characters; now 2321 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-373 **The compiled path runs `label` and `exit`: an exit is a thrown `LabelExit` that names one evaluation of its label block, and reaches it from a loop's body and from another task.** `CodeGen.forLabel` makes a new target for each evaluation of the block and takes, in a handler, the exits that name it; `CodeGen.forExit` throws `LabelExit.of(value, target)` (`runtimeSystem/LabelExit.java`). A function expression or a task whose body exits captures the target as it captures any immutable variable. A group of forked arms joins the arms that it forked before the exit passes it: at four threads every forked iteration of a parallel `for` runs to its end or to its own exit, and the label's value is the exit of the first arm in the arms' order; at one thread the iterations after the exit do not run. No `catch` clause takes an exit. An exit out of an `atomic` block commits the block's transaction (F-401). So the one library's `Indexed.indexOf` compiles in its own form (the test's `Holder.indexOf`). The specification's reading of an exit, which completes abruptly with its value and runs only the `finally` clauses on its way (`Specification/basic/expressions/label.tex:39-78`), settles three cases where a path departs: an exit leaves the evaluation of its label block in which it was made, as compiled, where walk leaves the innermost one running (R-1042); an exit after its label block has completed throws the libraries' `LabelException` (`Library/FortressLibrary.fss:2007`), which a `catch` may take and which, as an exception, discards an enclosing `atomic` block's writes, where compiled it is an uncaught `LabelExit` that ends the program (R-1041); and no `catch` clause takes an exit, where walk lets a `catch` of `Exception` take one (R-1040). Three limits stand, each with its test: a `finally` clause on the exit's way does not run (R-890); a label block as a call's later argument fails verification (R-322); a label block whose value joins a numeral with a number stops the code generator (R-340), though the numeral should take the label's expected type (P-50). Test: `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without `forLabel` and `forExit`. Detail: `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why" and "Points to report reached".

Now:

- F-373 **The compiled path runs `label` and `exit`: an exit is a thrown `LabelExit` that names one evaluation of its label block, and reaches it from a loop's body and from another task.** `CodeGen.forLabel` makes a new target for each evaluation of the block and takes, in a handler, the exits that name it; `CodeGen.forExit` throws `LabelExit.of(value, target)` (`runtimeSystem/LabelExit.java`). A function expression or a task whose body exits captures the target as it captures any immutable variable. A group of forked arms joins the arms that it forked before the exit passes it: at four threads every forked iteration of a parallel `for` runs to its end or to its own exit, and the label's value is the exit of the first arm in the arms' order; at one thread the iterations after the exit do not run. No `catch` clause takes an exit. An exit out of an `atomic` block commits the block's transaction (F-401). So the one library's `Indexed.indexOf` compiles in its own form (the test's `Holder.indexOf`). The specification's reading of an exit, which completes abruptly with its value and runs only the `finally` clauses on its way (`Specification/basic/expressions/label.tex:39-78`), settles three cases where a path departs: an exit leaves the evaluation of its label block in which it was made, as compiled, where walk leaves the innermost one running (R-1042); an exit after its label block has completed throws the libraries' `LabelException` (`Library/FortressLibrary.fss:2007`), which a `catch` may take and which, as an exception, discards an enclosing `atomic` block's writes, where compiled it is an uncaught `LabelExit` that ends the program (R-1041); and no `catch` clause takes an exit, where walk lets a `catch` of `Exception` take one (R-1040). Two limits stand, each with its test: a `finally` clause on the exit's way does not run (R-890); a label block as a call's later argument fails verification (R-322). A label block whose value joins a numeral with a number compiles and runs, the numeral at the label's expected type (P-50; `compiler_tests/LabelNumeralValueCompiled`). Test: `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without `forLabel` and `forExit`. Detail: `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why" and "Points to report reached".

History blocks of the range:

- Written by the gather: 2026-12-09 12:44Z · rewritten · from `explorations/compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung N's record: the sentences its fixes make false, in its words (R-1151, R-1295, R-980, R-963, R-1334, R-340) (cites [S1])

Report sections that the entry cites: [S17] `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why".

## F-376, changed

- Size: at the base 2408 characters; at the landing 2293 characters; now 2293 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-376 **A compiled dispatcher casts an arm's result to its range where the range is one of its static parameters, or where the arm's declared return type names the arm's own static parameters.** The dispatcher that `OverloadSet` writes (`generateCall`, `castArmResultToRange`) casts the result of each arm with another declared return type to a range that is a static parameter, which the class loader instantiates; and it casts the result of an arm whose return type names the arm's own static parameters to the range, not to the arm's return type, which is a class named at a parameter that no class of the dispatcher names (`armResultIsCastToRange`, `namesStaticParameter`). So a generic declaration beside a declaration on an object type verifies at every instance, and `CovariantCollection`'s `APPCOV` and the generic arms of F-136 (renamed arms of dotted methods, a generic declaration beside a plain one) run. Limits: a dispatcher without a principal member casts no arm's result to its range; the arm of R-699, whose parameter no argument fixes, dies at the call; at R-538's call the instance stays the one that the value's run-time type gives. Two more limits are read in the code, and no run of the current code shows them. An arm whose return type names its trait's static parameters, not its own, is cast to that return type and dies, as `MappedGenerator`'s `seq(self): SimpleMappedSeqGenerator[\E,F\]` at a `seq` of an array of strings died on the code before this cast (`compile-ladder/plan-40/probes/rehearsal/REPORT.md`, "Wall 5: R-1278's cast, at a trait's static parameters"). `namesStaticParameter` reads type and size references only, so an arm's own `bool` or `opr` parameter in its return type is not read (`compile-ladder/rung-compiled-pair-dispatch/SKEPTIC.md`, "What I checked"). Tests: the `run` step of `compiler_tests/OverloadReturnObjectDomain`; `one_library_tests/OneLibraryRunCovariantAppend`, `compiler_tests/GenericBesidePlainStatic`, `compiler_tests/DispatchMethodArmRungG`. `OverloadReturnObjectDomain`'s call at `Box[\Square\]` fits `keep[\T\]` and `Box`'s `keep(self)`; by F-408's rules, read and not observed in a run, the checker takes `keep(self)`, the more specific by its declared parameter type. Detail: `compile-ladder/rung-return-rule-object/REPORT.md`, "What changed and why", and `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why".

Now:

- F-376 **A compiled dispatcher casts an arm's result to its range where the range is one of its static parameters, or where the arm's declared return type names the arm's own static parameters or its trait's.** The dispatcher that `OverloadSet` writes (`generateCall`, `castArmResultToRange`) casts the result of each arm with another declared return type to a range that is a static parameter, which the class loader instantiates; and it casts the result of an arm whose return type names the arm's own static parameters to the range, not to the arm's return type, which is a class named at a parameter that no class of the dispatcher names (`armResultIsCastToRange`, `namesStaticParameter`). So a generic declaration beside a declaration on an object type verifies at every instance, and `CovariantCollection`'s `APPCOV` and the generic arms of F-136 (renamed arms of dotted methods, a generic declaration beside a plain one) run. An arm whose return type names its trait's static parameters is cast to the range too (`armStaticParameters`; `one_library_tests/OneLibraryRunSeqOverStrings`). Limits: a dispatcher without a principal member casts no arm's result to its range; the arm of R-699, whose parameter no argument fixes, dies at the call; at R-538's call the instance stays the one that the value's run-time type gives. One more limit is read in the code: `namesStaticParameter` reads type and size references only, so an arm's own `bool` or `opr` parameter in its return type is not read (`compile-ladder/rung-compiled-pair-dispatch/SKEPTIC.md`, "What I checked"); no run reaches such an arm on either path (R-307, R-1366, R-1367). Tests: the `run` step of `compiler_tests/OverloadReturnObjectDomain`; `one_library_tests/OneLibraryRunCovariantAppend`, `compiler_tests/GenericBesidePlainStatic`, `compiler_tests/DispatchMethodArmRungG`, `one_library_tests/OneLibraryRunSeqOverStrings`. `OverloadReturnObjectDomain`'s call at `Box[\Square\]` fits `keep[\T\]` and `Box`'s `keep(self)`; by F-408's rules, read and not observed in a run, the checker takes `keep(self)`, the more specific by its declared parameter type. Detail: `compile-ladder/rung-return-rule-object/REPORT.md`, "What changed and why", and `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-09 12:41Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung S's record: the sentences its fixes make false, in its words (R-1171, R-1363, R-1335, R-983, R-1333, R-1364, R-1173), the skeptic's rows numbered (cites [S6])

Report sections that the entry cites: [S18] `compile-ladder/rung-compiled-pair-dispatch/SKEPTIC.md`, "What I checked"; [S19] `compile-ladder/rung-return-rule-object/REPORT.md`, "What changed and why"; [S20] `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "What changed and why".

## F-377, changed

- Size: at the base 3426 characters; at the landing 3440 characters; now 3440 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-377 **The compiled code casts `self` where the checker reads it as a listed type or as the self-type parameter.** `CodeGen.castToTypeBelow` casts a value that has self's type (the checker's `TraitSelfType` with a non-empty list: a trait whose `comprises` clause lists types, or a trait with a self-type parameter) to a declared trait type or type variable strictly below its trait. It casts at the argument of a call with one argument (a call with several arguments casts each already), also where the chosen declaration takes `self` at a listed type, as `QQ`'s calls on `self` that take `Ratio`'s declarations (F-408), at a typed binding and an assignment, at a method's returned value, at each arm of a conditional or a `case` expression, at the conditional's type, and at a function expression's and a local function's result, also where the value is a typecase whose arms each have self's type. So `den(self)` for `den(r: R)` in `trait Q comprises { R }`, `twin(self): S = self` and `mx(self, other: T): T = if lt(other, self) then self else other end` in a self-typed trait verify and run, as the one library's `QQ comprises { Ratio }` and `StandardTotalOrder`'s `MIN` and `MAX` need. A default body that returns `self` at the self-type parameter runs also where the parameter is an object type, as in `object Pt(…) extends Shape[\Pt\]`. A conditional or typecase whose arms are pairs that hold `self`, `MINMAX`'s shape, verifies and runs with no cast, since the declared tuple type is a JVM interface and the caller converts the result; a typecase whose arms are all `self` has a one-element union, which is cast. Only `self` gets the reading: the checker refuses a variable declared at the trait where a listed type is expected. A typecase with `self` in one arm and another value in the other gets no cast (R-1070), and a trait that lists a type at a `where`-clause variable gets none, of a size or of a type (R-1173, for the size). An assignment from outside an object to its `var` field passes the value at the field's type, `self` at a listed type cast to it (F-406). No cast is added where the value's type is a subtype of the declared type by `extends`. Two casts are added where the verifier, which checks no interface type, needs none, each a worker's choice: at a declared trait type strictly below self's trait (fork K1 of `coordinator/CLIMB-BATCH-31.md`, section 3; `compile-ladder/rung-comprises-cast/REPORT.md`, "Points to report reached", point 8); and at an arm that is `self` where the conditional stands at a trait type, as `atQ(c: Boolean): Q = if c then self else R(0, 0) end` gains `checkcast R` (`compile-ladder/rung-self-arm-closure/REPORT.md` section 8, point 4). Tests: `compiler_tests/ComprisesValueAtListedTypeCompiled`, `ComprisesValueAtConditionalArmRun`, `ComprisesValueFromClosureRun`, `SelfTypeReturnSelfRun`, `SelfTypeReturnSelfAtTraitRun`, `SelfTypeArmRun`, `SelfTypeFromClosureRun`, `VarFieldAssignedSubtypeRun`, `ComprisesSelfListedTypeCompiled`, `ComprisesSelfAbstractFunctionalMethodCall`. Detail: `compile-ladder/rung-comprises-cast/REPORT.md`, "What changed and why"; `compile-ladder/rung-self-arm-closure/REPORT.md`, "1. What changed and why"; the pairs and the all-`self` typecase: `reviews/model-comparison/probe-2026-11-18.md`, "Point 1" and "Point 2"; the call at a listed type's declaration: `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why".

Now:

- F-377 **The compiled code casts `self` where the checker reads it as a listed type or as the self-type parameter.** `CodeGen.castToTypeBelow` casts a value that has self's type (the checker's `TraitSelfType` with a non-empty list: a trait whose `comprises` clause lists types, or a trait with a self-type parameter) to a declared trait type or type variable strictly below its trait. It casts at the argument of a call with one argument (a call with several arguments casts each already), also where the chosen declaration takes `self` at a listed type, as `QQ`'s calls on `self` that take `Ratio`'s declarations (F-408), at a typed binding and an assignment, at a method's returned value, at each arm of a conditional or a `case` expression, at the conditional's type, and at a function expression's and a local function's result, also where the value is a typecase whose arms each have self's type. So `den(self)` for `den(r: R)` in `trait Q comprises { R }`, `twin(self): S = self` and `mx(self, other: T): T = if lt(other, self) then self else other end` in a self-typed trait verify and run, as the one library's `QQ comprises { Ratio }` and `StandardTotalOrder`'s `MIN` and `MAX` need. A default body that returns `self` at the self-type parameter runs also where the parameter is an object type, as in `object Pt(…) extends Shape[\Pt\]`. A conditional or typecase whose arms are pairs that hold `self`, `MINMAX`'s shape, verifies and runs with no cast, since the declared tuple type is a JVM interface and the caller converts the result; a typecase whose arms are all `self` has a one-element union, which is cast. Only `self` gets the reading: the checker refuses a variable declared at the trait where a listed type is expected. A typecase with `self` in one arm and another value in the other gets no cast (R-1070), and a trait that lists a type at a `where`-clause variable gets none, of a size or of a type (read in the code; no run shows one). An assignment from outside an object to its `var` field passes the value at the field's type, `self` at a listed type cast to it (F-406). No cast is added where the value's type is a subtype of the declared type by `extends`. Two casts are added where the verifier, which checks no interface type, needs none, each a worker's choice: at a declared trait type strictly below self's trait (fork K1 of `coordinator/CLIMB-BATCH-31.md`, section 3; `compile-ladder/rung-comprises-cast/REPORT.md`, "Points to report reached", point 8); and at an arm that is `self` where the conditional stands at a trait type, as `atQ(c: Boolean): Q = if c then self else R(0, 0) end` gains `checkcast R` (`compile-ladder/rung-self-arm-closure/REPORT.md` section 8, point 4). Tests: `compiler_tests/ComprisesValueAtListedTypeCompiled`, `ComprisesValueAtConditionalArmRun`, `ComprisesValueFromClosureRun`, `SelfTypeReturnSelfRun`, `SelfTypeReturnSelfAtTraitRun`, `SelfTypeArmRun`, `SelfTypeFromClosureRun`, `VarFieldAssignedSubtypeRun`, `ComprisesSelfListedTypeCompiled`, `ComprisesSelfAbstractFunctionalMethodCall`. Detail: `compile-ladder/rung-comprises-cast/REPORT.md`, "What changed and why"; `compile-ladder/rung-self-arm-closure/REPORT.md`, "1. What changed and why"; the pairs and the all-`self` typecase: `reviews/model-comparison/probe-2026-11-18.md`, "Point 1" and "Point 2"; the call at a listed type's declaration: `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-09 12:41Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung S's record: the sentences its fixes make false, in its words (R-1171, R-1363, R-1335, R-983, R-1333, R-1364, R-1173), the skeptic's rows numbered (cites [S6])

Report sections that the entry cites: [S21] `compile-ladder/rung-comprises-cast/REPORT.md`, "Points to report reached"; [S22] `compile-ladder/rung-comprises-cast/REPORT.md`, "What changed and why"; [S23] `compile-ladder/rung-self-arm-closure/REPORT.md`, "1. What changed and why"; [S24] `reviews/model-comparison/probe-2026-11-18.md`, "Point 1"; [S25] `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why".

## F-378, changed

- Size: at the base 1402 characters; at the landing 1699 characters; now 1699 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-378 **A compiled method passes a parameter of a declared tuple type as the tuple's elements, and bridges join them to an instance's boxed tuple.** One parameter of a declared tuple type is the tuple's elements, one JVM parameter each; one parameter whose declared type names a type parameter is one boxed JVM parameter at every instance, a tuple among them. The code generator writes a method of the boxed signature that calls a body at the tuple type with the elements, and in a class instantiated at a tuple, the class loader writes, beside each method whose template parameter becomes that tuple, a method that takes the tuple's elements; a dotted call passes the tuple boxed where the receiver's type holds only declarations whose parameter is a type parameter. So the shape of the one library's arrays of rank 2 and 3, a generic trait's methods over its index parameter given bodies at a pair or a triple, compiles and runs against the prelude. A dispatch method's arm for a member at a tuple passes the tuple so too (F-453). Limits: an object's one pair value parameter (R-1055); a generic operator applied to a pair (R-1056); and, against the one library, a pair subscript `w[i,j]` on an object below `Matrix` (R-1171). Test: `compiler_tests/TupleIndexMethodCompiled.test`. Detail: `compile-ladder/rung-tuple-parameter/REPORT.md`, "The convention as built", which names the bridges' members.

Now:

- F-378 **A compiled method passes a parameter of a declared tuple type as the tuple's elements, and bridges join them to an instance's boxed tuple.** One parameter of a declared tuple type is the tuple's elements, one JVM parameter each; one parameter whose declared type names a type parameter is one boxed JVM parameter at every instance, a tuple among them. The code generator writes a method of the boxed signature that calls a body at the tuple type with the elements, and in a class instantiated at a tuple, the class loader writes, beside each method whose template parameter becomes that tuple, a method that takes the tuple's elements; a dotted call passes the tuple boxed where the receiver's type holds only declarations whose parameter is a type parameter. So the shape of the one library's arrays of rank 2 and 3, a generic trait's methods over its index parameter given bodies at a pair or a triple, compiles and runs against the prelude. A trait whose `extends` clause fixes a supertrait's type parameter at a tuple answers the method at the tuple's elements too (`CodeGen.tupleElementsMethods`; `one_library_tests/OneLibraryRunMatrixRead`, `OneLibraryRunViewBelowMatrix`). A dispatch method's arm for a member at a tuple passes the tuple so too (F-453). Limits: an object's one pair value parameter (R-1055); a generic operator applied to a pair (R-1056); and a call at a pair's elements on a generic trait that an object instantiates at the pair, beside a declaration of the method at two parameters (R-1368). Test: `compiler_tests/TupleIndexMethodCompiled.test`. Detail: `compile-ladder/rung-tuple-parameter/REPORT.md`, "The convention as built", which names the bridges' members.

History blocks of the range:

- Written by the gather: 2026-12-09 12:41Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung S's record: the sentences its fixes make false, in its words (R-1171, R-1363, R-1335, R-983, R-1333, R-1364, R-1173), the skeptic's rows numbered (cites [S6])

Report sections that the entry cites: [S26] `compile-ladder/rung-tuple-parameter/REPORT.md`, "The convention as built".

## F-393, changed

- Size: at the base 632 characters; at the landing 720 characters; now 720 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-393 **The code generator keeps a local variable in its environment for the rest of its block only, so a closure or task after an `if` arm or another nested block reads no slot of that block's bindings.** `CodeGen.forLocalVarDecl` adds a declaration's bindings to the environment of its body, after the initializer. This holds also where the later closure uses the same name, as its own binding or as a numeral's coercion parameter `r`, which a task still captures and never reads (R-983). Test: `compiler_tests/BlockBindingScopeCompiled`. Detail: `compile-ladder/rung-label-local-verify/REPORT.md`, "The cause, by the bytecode".

Now:

- F-393 **The code generator keeps a local variable in its environment for the rest of its block only, so a closure or task after an `if` arm or another nested block reads no slot of that block's bindings.** `CodeGen.forLocalVarDecl` adds a declaration's bindings to the environment of its body, after the initializer. This holds also where the later closure uses the same name, as its own binding or as a numeral's coercion parameter `r`, which a task no longer captures: a name in a type names no variable (`FreeVariables`; `one_library_tests/OneLibraryRunClosureSizedCapture`). Test: `compiler_tests/BlockBindingScopeCompiled`. Detail: `compile-ladder/rung-label-local-verify/REPORT.md`, "The cause, by the bytecode".

History blocks of the range:

- Written by the gather: 2026-12-09 12:41Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung S's record: the sentences its fixes make false, in its words (R-1171, R-1363, R-1335, R-983, R-1333, R-1364, R-1173), the skeptic's rows numbered (cites [S6])

Report sections that the entry cites: [S27] `compile-ladder/rung-label-local-verify/REPORT.md`, "The cause, by the bytecode".

## F-426, changed

- Size: at the base 506 characters; at the landing 975 characters; now 975 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-426 **In the interpreter's library, `MatchFailure`, which a `typecase` with no matching clause raises, is an unchecked exception.** It extends `UncheckedException`, as the specification calls it unchecked (`Specification/basic/expressions/typecase.tex`, "Typecase Expressions"). So `catch e UncheckedException` catches it, and `catch e CheckedException` does not. Gated under walk by `tests/TypecaseNoMatchUncheckedWalk.fss`. Detail: `compile-ladder/rung-number-order-slips/REPORT.md` sections 4 and 7.

Now:

- F-426 **In the interpreter's library, `MatchFailure`, which a `typecase` with no matching clause raises, and `CastError`, which a failed `cast` raises, are unchecked exceptions.** Each extends `UncheckedException`: the specification calls `MatchFailure` unchecked (`Specification/basic/expressions/typecase.tex`, "Typecase Expressions"), and its `cast` throws `CastError` with no `throws` clause (`Specification/basic/expressions/casting.tex`, "Casting"; `Library/FortressLibrary.fsi:1277`), where the team's library declared it a `CheckedException`. So `catch e UncheckedException` catches each, and `catch e CheckedException` does not. Gated under walk by `tests/TypecaseNoMatchUncheckedWalk.fss` and `tests/CastErrorUncheckedWalk.fss`, which also passes compiled under the one library. Detail: `compile-ladder/rung-number-order-slips/REPORT.md` sections 4 and 7; `CastError`, `compile-ladder/rung-shared-numerals-library/REPORT.md`, "4. Item 278: `CastError` unchecked".

History blocks of the range:

- Written by the gather: 2026-12-09 12:45Z · rewritten · from `explorations/compile-ladder/rung-shared-numerals-library/REPORT.md`, "10. Points to report reached" · by climb batch 39b gather: rung B's record: the sentences its fixes make false, in its words (R-1330, R-799, R-857, item 278) (cites [S9])

Report sections that the entry cites: [S28] `Specification/basic/expressions/typecase.tex`, "Typecase Expressions"; [S29] `Specification/basic/expressions/casting.tex`, "Casting"; [S30] `compile-ladder/rung-shared-numerals-library/REPORT.md`, "4. Item 278: `CastError` unchecked".

## F-443, changed

- Size: at the base 2130 characters; at the landing 1923 characters; now 1923 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-443 **Against the one library, a program on the compiled path can die at run time, or be refused by the checker, where walk runs it.** A run dies at: a `String` read through `Indexed[\Char,ZZ32\]`, at `indices` (R-1357); a list comprehension, after its elements are collected (R-1352); `tests/StrictEquivalenceRuleWalk.fss` (R-1279); and `every` of a rank-2 left range, as `((0,0)#).every(-1,-1)` (R-1280). The checker refuses: a numerals' array literal bound at a declared array type whose element type is not its numerals' default, as `RR64[3] = [0 1 3]`, which walk binds as P-173 asks (R-1151; F-448, the checker's array literal); a `List`'s or a `PureList`'s open-range subscript `l[#]`, typed at `Indexed`'s (R-1273, R-1159), where a string's `s[2:]` runs, and a `List`'s range subscript `l[1#2]` (R-1283); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); and a numeral at a parameter whose trait type the numeral's default extends, as `AnyIntegral`, beside a declaration that a coercion reaches (R-1277; F-366, a numeral at a call). A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time; no program shows it (R-995). Before `main` had its `FORTRESS_LIBRARY=one` selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it; so a fix of one wall can expose another behind it. Evidence: observed in runs, at each row's reproducer where it has one; R-1283 has none, and no program shows R-995; the rehearsal observed in its scratch tree. Detail: `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list", for the walls that the gate's step 7 met; the rehearsal's walls, `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

Now:

- F-443 **Against the one library, a program on the compiled path can die at run time, or be refused by the checker, where walk runs it.** A run dies at: a `String` read through `Indexed[\Char,ZZ32\]`, at `indices` (R-1357); a list comprehension, after its elements are collected (R-1352); `tests/StrictEquivalenceRuleWalk.fss` (R-1279); and `every` of a rank-2 left range, as `((0,0)#).every(-1,-1)` (R-1280). The checker refuses: a `List`'s or a `PureList`'s open-range subscript `l[#]`, typed at `Indexed`'s (R-1273, R-1159), where a string's `s[2:]` runs, and a `List`'s range subscript `l[1#2]` (R-1283); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); and a numeral at a parameter whose trait type the numeral's default extends, as `AnyIntegral`, beside a declaration that a coercion reaches (R-1277; F-366, a numeral at a call). A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time; no program shows it (R-995). Before `main` had its `FORTRESS_LIBRARY=one` selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it; so a fix of one wall can expose another behind it. Evidence: observed in runs, at each row's reproducer where it has one; R-1283 has none, and no program shows R-995; the rehearsal observed in its scratch tree. Detail: `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list", for the walls that the gate's step 7 met; the rehearsal's walls, `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

History blocks of the range:

- Written by the gather: 2026-12-09 12:44Z · rewritten · from `explorations/compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung N's record: the sentences its fixes make false, in its words (R-1151, R-1295, R-980, R-963, R-1334, R-340) (cites [S1])

Report sections that the entry cites: [S31] `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list"; [S32] `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met".

## F-444, changed

- Size: at the base 3484 characters; at the landing 3444 characters; now 3444 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-444 **A compiled call dispatches over every visible declaration of its name below the declaration that the checker names, whichever component declares it, and names an api's uncovered declaration in place of one that the api's cover drops.** Compiled path. The checker hands the code generator, beside the call's applicable candidates, each other visible declaration of the name whose domain lies below the chosen one's, where the set then holds declarations of more than one owner, the unit or an api (`STypesUtil.reachedOverloadings`); the caller's overload method dispatches over it, each arm naming its member's plain method, which for an imported member is the exporting component's dispatch method (`OverloadSet.AmongApis.invokeParticularMethod`), and for a number of parameters that one member alone has, a method at that member's signature that calls it as a direct call does (`CodeGen.forwardToMember`). A set of one owner keeps the direct call. A direct call or an arm that names an api declaration that the api's cover drops names the cover's uncovered declaration above it, from the one helper that the export check reads (`ExportChecker.uncoveredAbove`; F-282, the export check's cover, by which a wider declaration satisfies an api's narrower one), and casts the result back. Limits: a call of a functional or dotted method, a generic declaration whose static parameters the call does not fix, a varargs or tuple-parameter declaration at the cover, a generic declaration at the cover, since `CodeGen.apiDeclarationAbove` reads plain declarations only, so a call names the api's dropped declaration, which the component lacks, and dies, 'NoSuchMethodError', where walk prints its value, observed in a run on both libraries (R-1333; its repair the code generator's, by the coordinator's reading that the cover holds at the call's instance, P-48 and P-45), a reference to a function as a value (R-448), and a call that writes static arguments, which runs the plain declaration (R-1257); a call whose chosen declaration takes static arguments, written or inferred, or where a declaration with a varargs parameter is applicable, keeps the checker's set, its applicable candidates alone, and so does a call with a type assumption among its arguments, which runs the declaration at the assumed type; another component's more specific functional method or declaration of another number of parameters, and another component's more specific declaration at a generic or varargs declaration chosen, are not reached (R-1306, R-1307, R-1308, R-1310). So a compiled call can run another component's declaration, and an api's covered declaration has no method of its own to call. Tests: `compiler_tests/CrossComponentDispatch`, `CoverWiderArm`, `CoverWiderCall`, `CallerOverloadArm`, `CallerOverloadArmCovered`, `CrossComponentCoveredTie`, `CrossComponentCoveredTieSwapped`, `CrossComponentDispatchGeneric`, `CrossComponentDispatchAssumption`, `CrossComponentDispatchArity`; `one_library_tests/OneLibraryRunHalf`, `OneLibraryRunVarargs`, `OneLibraryCrossComponentVarargs`. Detail: `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why"; the set kept at a generic, a varargs or an assumed call, and the method at one member's signature, `compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md`, "The fixes"; a generic declaration at the cover, `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333".

Now:

- F-444 **A compiled call dispatches over every visible declaration of its name below the declaration that the checker names, whichever component declares it, and names an api's uncovered declaration in place of one that the api's cover drops.** Compiled path. The checker hands the code generator, beside the call's applicable candidates, each other visible declaration of the name whose domain lies below the chosen one's, where the set then holds declarations of more than one owner, the unit or an api (`STypesUtil.reachedOverloadings`); the caller's overload method dispatches over it, each arm naming its member's plain method, which for an imported member is the exporting component's dispatch method (`OverloadSet.AmongApis.invokeParticularMethod`), and for a number of parameters that one member alone has, a method at that member's signature that calls it as a direct call does (`CodeGen.forwardToMember`). A set of one owner keeps the direct call. A direct call or an arm that names an api declaration that the api's cover drops names the cover's uncovered declaration above it, from the one helper that the export check reads (`ExportChecker.uncoveredAbove`; F-282, the export check's cover, by which a wider declaration satisfies an api's narrower one), and casts the result back. A direct call at a generic declaration at the cover names it at the instance that the dropped declaration's parameter types give (`coveredApiGenericCallTarget`; `compiler_tests/GenericCoverCall`). Limits: a call of a functional or dotted method, a generic declaration whose static parameters the call does not fix, a varargs or tuple-parameter declaration at the cover, a dispatch arm or a forwarder at a generic declaration at the cover, which still reads plain declarations only (read in the code, no run shows it), a reference to a function as a value (R-448), and a call that writes static arguments, which runs the plain declaration (R-1257); a call whose chosen declaration takes static arguments, written or inferred, or where a declaration with a varargs parameter is applicable, keeps the checker's set, its applicable candidates alone, and so does a call with a type assumption among its arguments, which runs the declaration at the assumed type; another component's more specific functional method or declaration of another number of parameters, and another component's more specific declaration at a generic or varargs declaration chosen, are not reached (R-1306, R-1307, R-1308, R-1310). So a compiled call can run another component's declaration, and an api's covered declaration has no method of its own to call. Tests: `compiler_tests/CrossComponentDispatch`, `GenericCoverCall`, `CoverWiderArm`, `CoverWiderCall`, `CallerOverloadArm`, `CallerOverloadArmCovered`, `CrossComponentCoveredTie`, `CrossComponentCoveredTieSwapped`, `CrossComponentDispatchGeneric`, `CrossComponentDispatchAssumption`, `CrossComponentDispatchArity`; `one_library_tests/OneLibraryRunHalf`, `OneLibraryRunVarargs`, `OneLibraryCrossComponentVarargs`. Detail: `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why"; the set kept at a generic, a varargs or an assumed call, and the method at one member's signature, `compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md`, "The fixes"; a generic declaration at the cover, `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333".

History blocks of the range:

- Written by the gather: 2026-12-09 12:41Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung S's record: the sentences its fixes make false, in its words (R-1171, R-1363, R-1335, R-983, R-1333, R-1364, R-1173), the skeptic's rows numbered (cites [S6])

Report sections that the entry cites: [S33] `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why"; [S34] `compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md`, "The fixes"; [S35] `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333".

## F-448, changed

- Size: at the base 1322 characters; at the landing 1428 characters; now 1428 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-448 **Against the one library, the compiled checker types a numerals' array literal at its numerals' narrowest default.** It does so only where every element is a numeral and no static argument is written. A literal with a typed value among its elements is refused where it is bound at a declared `ZZ32` array type, as `[k 2 3]` for `k: ZZ32`, which walk binds (R-1295). One with a negated numeral, as `[-1 2 3]`, compiles; only `fortress typecheck` refuses it (R-1330). A declared element type that is not the numerals' default, as `g: RR64[3] = [0 1 3]` or `q: QQ[2] = [0.5 1.5]`, is refused, which walk binds; by P-173 the declared element type fixes the literal's numerals, so the refusal is the checker's departure (R-1151). The code generator has no case for an array literal, so these literals are typechecked only (R-1245). Source, read in the code: `scala_src/typechecker/impls/Misc.scala`, `numeralsAtDefault`. Evidence: observed in tests, and the negated numeral in the numerals audit's runs. Tests: `one_library_tests/OneLibraryNumeralArrayLiteral`, `XXXNumeralArrayLiteralWiderElement`, `XXXNumeralArrayLiteralMixedElement`. Detail: `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why", item 2; the negated numeral, `reviews/numeral-places-audit-2026-12-08.md`, "Departures by row".

Now:

- F-448 **Against the one library, the compiled checker types a numerals' array literal at its expected array type's element type where one reaches it, else by the one meeting rule over its numerals and typed elements (F-457).** So `[k 2 3]` for `k: ZZ32` is a `ZZ32` literal with or without a declared type, and `g: RR64[3] = [0 1 3]` and `q: QQ[2] = [0.5 1.5]` are accepted, as walk binds them. One with a negated numeral, as `[-1 2 3]`, compiles, and checks under `fortress typecheck` and the `typecheck` key, which fold numerals before the checker as `compile` does (`compiler/phases/PhaseOrder.java:108-125`; `one_library_tests/TypecheckFoldsNumerals`). The code generator has no case for an array literal, so these literals are typechecked only (R-1245). Source, read in the code: `scala_src/typechecker/impls/Misc.scala`, `numeralAt` and the array literal's cases; `impls/Functionals.scala`, `numeralMeeting`. Evidence: observed in tests, and the negated numeral in the numerals audit's runs. Tests: `one_library_tests/OneLibraryNumeralArrayLiteral`, `NumeralArrayLiteralWiderElement`, `NumeralArrayLiteralMixedElement`. Detail: `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why", item 2; the expected type and the meeting rule, `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why"; the negated numeral, `reviews/numeral-places-audit-2026-12-08.md`, "Departures by row".

History blocks of the range:

- Written by the gather: 2026-12-09 12:44Z · rewritten · from `explorations/compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung N's record: the sentences its fixes make false, in its words (R-1151, R-1295, R-980, R-963, R-1334, R-340) (cites [S1])
- Written by the gather: 2026-12-09 12:45Z · rewritten · from `explorations/compile-ladder/rung-shared-numerals-library/REPORT.md`, "10. Points to report reached" · by climb batch 39b gather: rung B's record: the sentences its fixes make false, in its words (R-1330, R-799, R-857, item 278) (cites [S9])

Report sections that the entry cites: [S36] `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why"; [S1] `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why"; [S37] `reviews/numeral-places-audit-2026-12-08.md`, "Departures by row".

## F-450, changed

- Size: at the base 2981 characters; at the landing 2996 characters; now 2996 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-450 **C4's step and Adam, written with every array sized from the `nat` static parameters of one generic object instantiated at C4's numerals, run under walk with C4's values and check without error under the compiled checker against the one library.** The copy is a probe's, in `compile-ladder/plan-39/probes/static-hyperparameters/c4s/`, and the model's files are unchanged: it changes model lines, which P-87 shows to the curator as diffs (`c4s/*.diff`) before any is built. It declares `object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]`, made once as `Gpt[\16, 16, 4, 4, 27\]()`, with the step and Adam as its methods. Each size is one of its parameters, arithmetic on them such as `4 nEmbd` or `2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd`, a method's own size inferred from an argument (`step[\nat nb, nat np\]`), or a witness made at those sizes, such as `N[\nb nHead\]`. Under walk the loss, the gradient and the Adam state equal C4's on the same inputs to a difference of 0.0, with the weights read through a view whose shape each call writes (`MicroGptStatic`) or as nine named, typed views at static offsets (`MicroGptViews`). The checker reports no error site in the copy's vocabulary, loaders and model, where C4 has 42 (F-58, C4's sites), and it reports errors planted at the end of `step`, `adam` and the training loop, so it reads each body to its end. Limits: the vocabulary is decision D's sized one, and four edits of the copy's vocabulary and loaders that are not about sizes take it to no site; under walk a generic method's declared type that writes arithmetic on the method's own size stops where its object is made (R-1337), so the corpus keys take their size as a static argument at the call; relations between sizes, such as `nEmbd = nHead headDim`, are checked at run time, since no solver of sizes is built (R-767); a view's shape is written at its call, since a static type cannot depend on `matShape`'s run-time index. On the compiled path the vocabulary and the model compile, and a run stops before the step: first at R-1172, which refuses the loaders' component for its import of `File`, and behind it at R-1173, at the corpus, whose document count is read from its file. Past them, a copy whose loaders read no file reached the mask, the first matrix that the object builds; whether a run passes the mask, now that a matrix that the library builds loads (F-453, the library's matrices with the verifier on), is not measured. Whether the step's local `v` and Adam's `m` and `v` meet R-1335 compiled is not measured. Observed in runs at code equal to `690f0eaa69`, with no test: `c4s/walk.sh` on `MicroGptStaticQuick` and `MicroGptViewsQuick`, 17 of 17 checks each against C4, and F-58's count command with the folder's `sites.py`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "3. C4's step in this route" and "4. The curator's addition: the nine weights as named, typed views".

Now:

- F-450 **C4's step and Adam, written with every array sized from the `nat` static parameters of one generic object instantiated at C4's numerals, run under walk with C4's values and check without error under the compiled checker against the one library.** The copy is a probe's, in `compile-ladder/plan-39/probes/static-hyperparameters/c4s/`, and the model's files are unchanged: it changes model lines, which P-87 shows to the curator as diffs (`c4s/*.diff`) before any is built. It declares `object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]`, made once as `Gpt[\16, 16, 4, 4, 27\]()`, with the step and Adam as its methods. Each size is one of its parameters, arithmetic on them such as `4 nEmbd` or `2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd`, a method's own size inferred from an argument (`step[\nat nb, nat np\]`), or a witness made at those sizes, such as `N[\nb nHead\]`. Under walk the loss, the gradient and the Adam state equal C4's on the same inputs to a difference of 0.0, with the weights read through a view whose shape each call writes (`MicroGptStatic`) or as nine named, typed views at static offsets (`MicroGptViews`). The checker reports no error site in the copy's vocabulary, loaders and model, where C4 has 42 (F-58, C4's sites), and it reports errors planted at the end of `step`, `adam` and the training loop, so it reads each body to its end. Limits: the vocabulary is decision D's sized one, and four edits of the copy's vocabulary and loaders that are not about sizes take it to no site; under walk a generic method's declared type that writes arithmetic on the method's own size stops where its object is made (R-1337), so the corpus keys take their size as a static argument at the call; relations between sizes, such as `nEmbd = nHead headDim`, are checked at run time, since no solver of sizes is built (R-767); a view's shape is written at its call, since a static type cannot depend on `matShape`'s run-time index. On the compiled path the vocabulary and the model compile, and a run stops before the step: first at R-1172, which refuses the loaders' component for its import of `File`, and behind it, now that a size read at run time is opened at its call and runs (`OneLibraryRunArrayRunTimeSize`), nothing is measured. Past them, a copy whose loaders read no file reached the mask, the first matrix that the object builds; whether a run passes the mask, now that a matrix that the library builds loads (F-453, the library's matrices with the verifier on), is not measured. R-1335 is fixed (`OneLibraryRunClosureSizedCapture`). Observed in runs at code equal to `690f0eaa69`, with no test: `c4s/walk.sh` on `MicroGptStaticQuick` and `MicroGptViewsQuick`, 17 of 17 checks each against C4, and F-58's count command with the folder's `sites.py`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "3. C4's step in this route" and "4. The curator's addition: the nine weights as named, typed views".

History blocks of the range:

- Written by the gather: 2026-12-09 12:41Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung S's record: the sentences its fixes make false, in its words (R-1171, R-1363, R-1335, R-983, R-1333, R-1364, R-1173), the skeptic's rows numbered (cites [S6])

Report sections that the entry cites: [S38] `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "3. C4's step in this route".

## F-451, changed

- Size: at the base 2096 characters; at the landing 1933 characters; now 1933 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-451 **On the compiled path against the one library, vectors sized by a generic object's `nat` static parameters, or by arithmetic on them, run.** Each such size has its value at run time: in `Gpt[\16, 16, 4, 4, 27\]`, `4 nEmbd` is 64 as the vector's length, as a static argument that a generic function reads back, and in class names such as `Gpt⟦16,16,4,4,27⟧`. The same vectors run with the sizes as static parameters of a generic function, of a generic trait with method bodies that an object extends at numerals, or of witnesses passed as values. So do a loader generic in its size, called at a static argument that the object computes, which checks the count that it reads (`loadN[\2 vocabSize nEmbd + …\](count, f)`), and a program's own views below `Matrix` over one flat vector: objects that extend `Matrix[\RR64,r,c\]` at an offset that is a value or a static parameter, read by `get((i, j))`, also over a vector that a whole-vector update made. Limits: the read `a[i, j]` of a matrix that the library builds, which loads (F-453), dies at run time (R-1171) where `get((i, j))` runs; an unsized array moved into a sized vector by a copy, `cast` or `typecase` dies at run time (R-1173); the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:2809`; the ladder's `L14VecArith`, observed at `deddc90f83`), but is not run at a vector sized by a generic object's parameters; a closure in a generic body that holds a numeral dies where it is made when a local named `n`, `m`, `r` or `v` whose type names a size is in scope (R-1335). Observed in runs at code equal to `690f0eaa69`, the verifier on, with no test: `ShpVec`, `ShpFn`, `ShpTrait`, `ShpWitness`, `ShpDataSized` and `ShpViews` in `compile-ladder/plan-39/probes/static-hyperparameters/` print PASS under its `shp.sh`, which compiles with `FORTRESS_LIBRARY=one`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; `scale`, `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

Now:

- F-451 **On the compiled path against the one library, vectors sized by a generic object's `nat` static parameters, or by arithmetic on them, run.** Each such size has its value at run time: in `Gpt[\16, 16, 4, 4, 27\]`, `4 nEmbd` is 64 as the vector's length, as a static argument that a generic function reads back, and in class names such as `Gpt⟦16,16,4,4,27⟧`. The same vectors run with the sizes as static parameters of a generic function, of a generic trait with method bodies that an object extends at numerals, or of witnesses passed as values. So do a loader generic in its size, called at a static argument that the object computes, which checks the count that it reads (`loadN[\2 vocabSize nEmbd + …\](count, f)`), and a program's own views below `Matrix` over one flat vector: objects that extend `Matrix[\RR64,r,c\]` at an offset that is a value or a static parameter, read by `get((i, j))`, also over a vector that a whole-vector update made. The read `a[i, j]` of a matrix runs (`one_library_tests/OneLibraryRunMatrixRead`). Limits: an unsized array moved into a sized vector by a copy, `cast` or `typecase` died at run time before R-1173's fix and is not measured after it; the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:2809`; the ladder's `L14VecArith`, observed at `deddc90f83`), but is not run at a vector sized by a generic object's parameters. Observed in runs at code equal to `690f0eaa69`, the verifier on, with no test: `ShpVec`, `ShpFn`, `ShpTrait`, `ShpWitness`, `ShpDataSized` and `ShpViews` in `compile-ladder/plan-39/probes/static-hyperparameters/` print PASS under its `shp.sh`, which compiles with `FORTRESS_LIBRARY=one`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; `scale`, `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

History blocks of the range:

- Written by the gather: 2026-12-09 12:41Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung S's record: the sentences its fixes make false, in its words (R-1171, R-1363, R-1335, R-983, R-1333, R-1364, R-1173), the skeptic's rows numbered (cites [S6])

Report sections that the entry cites: [S39] `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; [S40] `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

## F-455, changed

- Size: at the base 1776 characters; at the landing 1922 characters; now 1922 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-455 **A compiled class holds the bridges of each of its supertraits, the first or a later one, and a dotted call of an inherited generic method calls the finder by the declaration's own name.** A trait's or object's class extends its first supertrait's class and, for every other supertrait, forwards the declared methods (`dumpMethodChaining`) and writes the generic narrowing finders and tuple-joining bridges that the supertrait's class holds (`laterSupertraitBridges`, `compiler/codegen/CodeGen.java`), to the lowest declaration below with the same parameter types and, for a generic one, the same bounds on its static parameters at the type's instance (P-45: declarations whose bounds differ overload each other), so a call through any supertrait finds the declaration that the type provides (`Specification/basic/traits.tex:583-592`). A call of an inherited generic method names its finder as the declaration does (`genericMethodFinderName`), and an override reached through a later supertrait is bridged at its own instance (`overrideBridges`). Limits: a payload object's class (the number objects, and under the one library `Boolean`, `Char` and `FlatString`) gets none of these bridges (R-1357); a declaration of a trait not below the inherited one's is not bridged to, as `LeftRange2D`'s `every` (R-1280). Tests: `compiler_tests/GenericNarrowThroughLaterSupertrait.test`, `TupleBridgeThroughLaterSupertrait.test`, `InheritedGenericMethodCalledByName.test`, `OverrideBridgeInheritedTarget.test`, `other_compiler_tests/GenMet567.test` (the bounds), `one_library_tests/OneLibraryRunArrayMapThroughArray.test`, `OneLibraryRunAssertMessage.test`, `OneLibraryRunVectorSum.test`. Detail: `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why".

Now:

- F-455 **A compiled class holds the bridges of each of its supertraits, the first or a later one, and a dotted call of an inherited generic method calls the finder by the declaration's own name.** A trait's or object's class extends its first supertrait's class and, for every other supertrait, forwards the declared methods (`dumpMethodChaining`) and writes the generic narrowing finders, the tuple-joining bridges and the plain narrowing bridges (`narrowsReturnType`; `one_library_tests/OneLibraryRunWholeVectorAssign`) that the supertrait's class holds (`laterSupertraitBridges`, `compiler/codegen/CodeGen.java`), to the lowest declaration below with the same parameter types and, for a generic one, the same bounds on its static parameters at the type's instance (P-45: declarations whose bounds differ overload each other), so a call through any supertrait finds the declaration that the type provides (`Specification/basic/traits.tex:583-592`). A call of an inherited generic method names its finder as the declaration does (`genericMethodFinderName`), and an override reached through a later supertrait is bridged at its own instance (`overrideBridges`). Limits: a payload object's class (the number objects, and under the one library `Boolean`, `Char` and `FlatString`) gets none of these bridges (R-1357); a declaration of a trait not below the inherited one's is not bridged to, as `LeftRange2D`'s `every` (R-1280). Tests: `compiler_tests/GenericNarrowThroughLaterSupertrait.test`, `TupleBridgeThroughLaterSupertrait.test`, `InheritedGenericMethodCalledByName.test`, `OverrideBridgeInheritedTarget.test`, `other_compiler_tests/GenMet567.test` (the bounds), `one_library_tests/OneLibraryRunArrayMapThroughArray.test`, `OneLibraryRunAssertMessage.test`, `OneLibraryRunVectorSum.test`, `OneLibraryRunWholeVectorAssign.test`. Detail: `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-09 12:41Z · rewritten · from `explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung S's record: the sentences its fixes make false, in its words (R-1171, R-1363, R-1335, R-983, R-1333, R-1364, R-1173), the skeptic's rows numbered (cites [S6])

Report sections that the entry cites: [S41] `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why".

## F-456, added

- Size: at the base none; at the landing 1979 characters; now 1979 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-456 **A compiled call that opens a value to its size instantiates the called function when the call runs, at the size read off the value.** Compiled path, both libraries. Where the checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size (F-270) at a call, the code generator loads the callee's template at run time through `RTHelpers.loadClosureClass`, as a dispatch method's generic arm does, with the opened size's descriptor read off the argument that carries it and every other static argument's descriptor pushed, a static parameter of the enclosing generic's through the class loader's `CONST.RTTI` (`CodeGen.openedSizeCall`, `MethodInstantiater.RTTI_METHOD`); no class name holds the opened size, and a type that names it is written at its nearest supertype that names none. So `array[\E\](n)` at a size computed at run time, of ranks 1 to 3, a list that grows, and the ladder's run-time sizes run. Limits, shown by runs: a value that the call returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369); at a tuple element type, as `array[\(ZZ32,String)\](m)`, the instance is named at `ConcreteTuple⟦…⟧` and dies (R-1371); the checker refuses such a call as a juxtaposition operand (R-1370). Limits (read in the code): an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter keeps the old naming and dies at load; no table caches the instance between calls (cost not measured). The choice a later worker would get wrong: a static argument of the enclosing generic has no RTTI class of its own name (`E$RTTIc` does not exist); push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites. Tests: `compiler_tests/NatOpenRun`, `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`. Detail: `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why", R-1173.

History blocks of the range:

- Written by the gather: 2026-12-09 12:41Z · added · from `explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung S's record, its hand-over for FACTS (R-1173), placeholders numbered (cites [S6])

Report sections that the entry cites: [S6] `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why".

## F-457, added

- Size: at the base none; at the landing 1247 characters; now 1247 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-457 **The compiled checker converts a numeral at the expected type where it stands, and where none reaches meets a join's, an array literal's or a type parameter's numerals and typed values at the narrowest type that holds them all.** Source: `scala_src/typechecker/impls/Misc.scala`, `numeralAt` and the array literal's cases; `impls/Functionals.scala`, `numeralMeeting`, `resultLeaves`, `preDefault`. Limits: a mixed join that neither the typed values' join nor the numerals' default holds keeps a union with a numeral type, so as a `typecase` selector a clause of the numeral's default is refused as unreachable (R-1373); a folded quotient converts at a declared float type, not at a parameter nor where an operand is wider than the type's precision (R-1374). Tests: `one_library_tests/NumeralArrayLiteralWiderElement`, `NumeralArrayLiteralMixedElement`, `OneLibraryNumeralArrayInTuple`, `OneLibraryNumeralTypecaseLabel`, `OneLibraryNumeralMeetingRule`, `OneLibraryNumeralComprehension`, `OneLibraryNegatedNumeralAtQQ`, `OneLibraryFoldedQuotientAtRR64`; `compiler_tests/NumeralTypecaseSelector`, `RadixNumeralInfinityRefused`, `NumeralJoinBeyondRange`. Detail: `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-09 12:44Z · added · from `explorations/compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why" · by climb batch 39b gather: rung N's record, its hand-over for FACTS, with its skeptic's rows numbered as its limits (cites [S1])

Report sections that the entry cites: [S1] `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why".

## F-458, added

- Size: at the base none; at the landing 2446 characters; now 2446 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-458 **The compiled path desugars a tuple assignment before the checker in `AssignmentAndSubscriptDesugarer`, which assigns an element that reads no variable directly, so its numerals convert at their variables' types; walk desugars no tuple assignment, and `PreDisambiguationDesugaringVisitor`'s rewrite of one runs on neither path.** `Shell.useCompilerLibraries` and `useInterpreterLibraries` both set `setAssignmentPreDesugaring(false)` (`Shell.java:379`, `:392`), so `PreDisambiguationDesugaringVisitor.forAssignment` (`compiler/desugarer/PreDisambiguationDesugaringVisitor.java:518-636`) returns the node unchanged on both paths; `PreTypeCheckDesugarer` runs `AssignmentAndSubscriptDesugarer` only where `Shell.getAssignmentDesugaring()` holds, `use_scala` and the switch, so under the compile and not under walk (`compiler/PreTypeCheckDesugarer.java:111`, `Shell.java:270-272`). Where a plain tuple assignment's right side is a tuple expression of its arity, an element that is a literal, or an operator on literals that the numeral fold makes one constant (`IntegerLiteralFoldingVisitor.isConstant`, `compiler/desugarer/IntegerLiteralFoldingVisitor.java:151`), is assigned directly, and the others keep their temporaries, so that every element that can raise or read a variable is evaluated before any variable is assigned, as the two phases of `Specification/basic/expressions/bindings.tex`, "Assignments", ask (`AssignmentAndSubscriptDesugarer.scala:108-133`, `readsNoVariable` at `:151`). So `(c, d) := (1, 0.5)` for `var d: QQ` compiles and gives `1/2`; walk evaluates the assignment itself (`interpreter/evaluator/Evaluator.java:130-193`) and refuses it (R-1318). The choice a later worker would get wrong: a fix of a tuple assignment in `PreDisambiguationDesugaringVisitor`, which runs on neither path. Limits: an element that is no constant, a call, a division by zero (`1 DIV 0`) or a program's own operator among them, keeps its temporary at its own type. Tests: `one_library_tests/TupleAssignNumeralsCompiled`, `compiler_tests/TupleAssignRightSideFirstCompiled` (a raise assigns nothing; a program's operator reads a variable before its assignment), `tests/XXXTupleAssignNumeralsWalk`, `compiler_tests/XXX6at` (the checker's messages at the direct numerals). Evidence: the tests' runs, read in the code for the switches. Detail: `compile-ladder/rung-shared-numerals-library/REPORT.md`, "2. R-1318", and `SKEPTIC.md` beside it.

History blocks of the range:

- Written by the gather: 2026-12-09 12:45Z · added · from `explorations/compile-ladder/rung-shared-numerals-library/REPORT.md`, "2. R-1318: the tuple assignment, and the row that turned out not to be small" · by climb batch 39b gather: rung B's record, its hand-over for FACTS (R-1318's compiled half, with its skeptic's fix) (cites [S42])
- Written by the gather: 2026-12-09 12:57Z · rewritten · by climb batch 39b gather: step 7: Evaluator.java:121-181, forAssignment at the base, moved by rung W's hunks @@ -41,0 +42 @@, @@ -47,0 +49,8 @@ and @@ -126 +135,3 @@ (git diff -U0 c065187c33 HEAD); re-anchored by symbol to :130-193

Report sections that the entry cites: [S43] `Specification/basic/expressions/bindings.tex`, "Assignments"; [S44] `compile-ladder/rung-shared-numerals-library/REPORT.md`, "2. R-1318".

## F-459, added

- Size: at the base none; at the landing 2035 characters; now 2035 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-459 **Under walk a place's declared type reaches the expression that it types, and the values at one type parameter or in one untyped aggregate meet by one rule.** A typed binding, a top-level variable or field, an assignment and a declared return type pass their type to the call at their tail, which fixes its static arguments by it, and to an array literal, built at its element type; the arguments of one type parameter, varargs and tuple elements among them, and an untyped literal's elements meet at the narrowest type that holds them all, each numeral converted from its exact value (P-74, P-173); a join of numerals alone takes their narrowest default. Limits: a type does not pass through an `if`, `case`, tuple or array literal to a call, through a supertype of the call's declared return type, or to a field's setter called from outside its object (the five `tests/XXXExpectedType*Walk.fss`); an overloaded generic call takes no expected type (R-706); a folded quotient converts at a typed binding, an assignment and a declared return only (`tests/XXXFoldedQuotientAtParameterWalk.fss`), and joins with an integer numeral at the taken numeral's default (`tests/XXXNumeralJoinQuotientWalk.fss`); a join with a typed result keeps the taken result's type (R-1317); a literal's static arguments are not read (R-12); varargs or tuple elements with no narrowest type keep their join. Source: `interpreter/evaluator/Evaluator.java` (`evalAt`, `numeralJoin`), `EvaluatorBase.java` (`inferAtExpected`, `addLone`), `values/Numerals.java` (`meet`, `forInference`, `pasteDefault`, `atJoin`, `atDefault`), `values/Coercions.java` (`coerce`, `TupleCoercion`). Tests: `tests/InferExpectedTypeCall`, `ExpectedTypeFixMethodField`, `NumeralMeetingRuleWalk`, `InferVarargs`, `InferTupleMixedWidthsWalk`, `CoercionTupleOverload`, `TupleOrderMixedWalk`, `ArrayLiteral*`, `NumeralVarargsConvertsWalk`, `NumeralListDisplayDeclaredWalk`, `NumeralJoinNarrowestWalk`. Detail: `compile-ladder/rung-walk-numeral-places/REPORT.md`, sections 2 and 9.

History blocks of the range:

- Written by the gather: 2026-12-09 12:48Z · added · from `explorations/compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why" · by climb batch 39b gather: rung W's record, its hand-over for FACTS, with its skeptic's limits (cites [S2])

## P-29, changed

- Size: at the base 670 characters; at the landing 670 characters; now 694 characters, over 600.
- Section now: "The standard and the sources".

At the base:

- P-29 **Walk's speed is irrelevant to every judgement of Fortress's performance.** Walk is far slower than Python's interpreter (`explorations/microgpt-port.md`, "Step-0 results", a measurement of 2026-08-23). Fortress's performance is judged on the compiled path, once the compiler runs programs. So no performance decision rests on walk's timings. In particular, until microGPT runs compiled, C4, the flat microGPT program, is not edited for speed. The gate never runs microGPT's two programs, C4 and the APL-style program, because they run too long to be tests. Why: walk is the unoptimised path, as a debug build is in Swift, where performance is not judged either.

Now:

- P-29 **Walk's speed is irrelevant to every judgement of Fortress's performance.** Walk is far slower than Python's interpreter (`explorations/microgpt-port.md`, "Step-0 results", a measurement of 2026-08-23). Fortress's performance is judged on the compiled path, once the compiler runs programs. So no performance decision rests on walk's timings. In particular, until microGPT runs compiled, C4, the flat microGPT program, is not edited for speed. The gate never runs microGPT's three programs, C4, the APL-style program and the Fable form of C5, because they run too long to be tests. Why: walk is the unoptimised path, as a debug build is in Swift, where performance is not judged either.

History blocks of the range:

- Written by coordinator (after the landing): 2026-12-09 15:09Z · rewritten · by coordinator: microGPT has three programs since his word of 2026-12-08 22:18 UTC on the Fable form of C5 ('like all the same things should apply'); the record-landing of climb batch 39 held this change (its owed.md, C32) until his answer on P-30's minute, given 2026-12-09 15:07:33 UTC.

Report sections that the entry cites: [S45] `explorations/microgpt-port.md`, "Step-0 results".

## P-30, changed

- Size: at the base 747 characters; at the landing 747 characters; now 953 characters, over 600.
- Section now: "The standard and the sources".

At the base:

- P-30 **The check of microGPT under walk after a batch must take less than a minute.** A batch is a set of tasks, each called a rung, that agents build at once and land together. The minute is the curator's goal, for a check that runs only about two forward-and-backward passes of the model, not a full training, and compares the results with reference values. That is enough to show that the model's mathematics still works, and that the library's changes, such as those to the arrays, did not break it. A slower check is to him a waste of time. The commit stage of each batch, the step that lands its changes, runs the check as `explorations/coordinator/tools/mg-run.sh`, the quick versions of microGPT's two programs at once, outside the gate.

Now:

- P-30 **The check of microGPT under walk after a batch must take less than two minutes.** A batch is a set of tasks, each called a rung, that agents build at once and land together. The two minutes are the curator's limit for the check's three quick programs run at once, raised from one minute when the Fable form of C5 joined C4 and the APL program; the limit is there to spot a major performance regression, and a slower check is to him a waste of time. Each quick program runs only about two forward-and-backward passes of the model, not a full training, and compares the results with reference values. That is enough to show that the model's mathematics still works, and that the library's changes, such as those to the arrays, did not break it. The commit stage of each batch, the step that lands its changes, runs the check as `explorations/coordinator/tools/mg-run.sh`, the quick versions of microGPT's three programs at once, outside the gate.

History blocks of the range:

- Written by coordinator (after the landing): 2026-12-09 15:08Z · rewritten · by coordinator: His word of 2026-12-09 15:07:33 UTC: 'You can bump the 1 minute limit to 2 minutes for the 3 checks.' The check runs three programs since the Fable form of C5 joined it (his word of 2026-12-08 22:18 UTC: 'like all the same things should apply'); the three at once took 71.9 s on a quiet machine and 112 s at a load of 5.1 (explorations/run-c5/fable/fast-2026-12-08.md, section 5).
- Written by coordinator (after the landing): 2026-12-09 15:09Z · rewritten · by coordinator: His purpose of the limit, his words of 2026-12-09 15:07:33 UTC: 'You know that its purpose is to spot major performance regressions.' His suggestion in the same message to time each program against its last run is not written here: it waits for his answer, since his ruling of 2026-10-23 ruled out timing walk (PLAN-history.md, 'The timed pairs of the walk check dropped, 2026-10-23').

## P-87, changed

- Size: at the base 968 characters; at the landing 968 characters; now 1029 characters, over 600.
- Section now: "Arrays and the model program".

At the base:

- P-87 **The model's text is the notation, and the vocabulary is repaired around it.** The model is microGPT's two programs; the vocabulary is the array operations that they are written in (`FlatArrays.fss` for C4, the flat program, and `FlatArrays2.fss` for the APL-style one). No operator in the model is replaced by a function call to pass an overload check, as a proposed repair once wrote `planeSum(mask, x)` for `mask + x`; the vocabulary changes instead. Any repair that changes a line of the model is shown to the curator as a diff before it is built. Decision D, still open and returning after the switch-over with the other array decisions (P-85), is such a diff: it gives C4's arrays sized types, in its vocabulary's signatures and in the model lines that these force (`explorations/reviews/decision-d-diff.md`; the patch itself is only in git, in the parent of `84aef6a4f`). Nothing of decision D is applied before microGPT compiles, after the switch-over.

Now:

- P-87 **The model's text is the notation, and the vocabulary is repaired around it.** The model is microGPT's three programs; the vocabulary is the array operations that they are written in (`FlatArrays.fss` for C4, the flat program, `FlatArrays2.fss` for the APL-style one, and `explorations/run-c5/fable/lib/` for the Fable form of C5). No operator in the model is replaced by a function call to pass an overload check, as a proposed repair once wrote `planeSum(mask, x)` for `mask + x`; the vocabulary changes instead. Any repair that changes a line of the model is shown to the curator as a diff before it is built. Decision D, still open and returning after the switch-over with the other array decisions (P-85), is such a diff: it gives C4's arrays sized types, in its vocabulary's signatures and in the model lines that these force (`explorations/reviews/decision-d-diff.md`; the patch itself is only in git, in the parent of `84aef6a4f`). Nothing of decision D is applied before microGPT compiles, after the switch-over.

History blocks of the range:

- Written by coordinator (after the landing): 2026-12-09 15:09Z · rewritten · by coordinator: The Fable form of C5 is a model program as C4 and the APL program are, at his word of 2026-12-08 22:18 UTC ('When I tell you to add C5 the same way we have C4 and the APL version of C4 to the landing, like all the same things should apply'); held by climb batch 39's record-landing (owed.md, C32) with P-29 and P-30 until his answer on P-30, given 2026-12-09 15:07:33 UTC.

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] explorations/compile-ladder/rung-checker-numeral-places/REPORT.md, "What changed and why"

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

## [S2] explorations/compile-ladder/rung-walk-numeral-places/REPORT.md, "1. What changed and why"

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

## [S3] Specification/advanced-lib/comparison.tex, "Top-level Total Comparison Values"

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

## [S4] explorations/compile-ladder/rung-library-numbers-comparisons/REPORT.md, "What changed and why, row by row"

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

## [S5] explorations/compile-ladder/rung-closure-name-once/SKEPTIC.md, "3. My programs"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-closure-name-once/SKEPTIC.md#3. My programs'`

explorations/compile-ladder/rung-closure-name-once/SKEPTIC.md:34-52, 4276 bytes, cut at 2500.

~~~~
## 3. My programs

All under the rung's `tmp/rung-closure-name-once/skeptic/`, run with the setup lines and `nice -n 19`. The old code: `/home/user/fortress-base38/explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base38 <K>/old-caches compile P.fss`, then `... run P`; walk `... <K>/old-walk-caches P.fss`; under the selector with `FORTRESS_LIBRARY=one` and `<K>/old-caches-one`. The new code: `FORTRESS_CACHES=<K>/new-caches bin/fortress compile P.fss`, then `run P`; walk with `<K>/new-walk-caches`; the selector with `<K>/new-caches-one`, a copy of the tree's `caches-one`. `FORTRESS_THREADS=1`, and 4 where said.

| program | what it holds | walk, old and new | compiled, old | compiled, new |
|---|---|---|---|---|
| P1 `SkShared` (prelude) | `n ADDLAZY: (SUM ...)` in a top-level variable, nested twice, in two local functions, an object's dotted and functional methods, a generic trait's method at two instances | `topv=6`, `nested(4)=14`, `twice(4)=14`, `viaLocal(4)=26`, `sumTo=14`, `weigh=9`, `IntBag=10`, `StrBag=6` | 'duplicate entry: SkShared$\=fn@7\!26-40.class', exit 1 | the same eight values, at 1 and at 4 threads; walk at 4 threads the same |
| P2 `SkNames` (prelude) | function expressions, nested, a generic local function, a group of two local functions, two reductions, `AND:`, none sharing a span | `inc=6`, `compose=10`, `keep=k`, `sums=10`, `flags=T`, `isEv=T` | the same | the same; the jars of old and new: 'names equal: True; entries whose bytes differ: 0' (16 entries) |
| P2b the team's `LocalFunctionGenericContextCompiled` (copied) | local functions in generic contexts | | `PASS` | `PASS`; 'names equal: True; entries whose bytes differ: 0' (26 entries) |
| P3 `SkSharedOne` (selector) | `if x <- m then x else (SUM[i <- 0#n] i) end`; `AND:` of `OR:` of `BIG OR` and `BIG AND`; a local function so | `pickJust=3`, `pickNothing=6`, `both=true`, `deep=false`, `local=true` | 'duplicate entry: SkSharedOne$\=fn@5\!64-78.class', exit 1 | compiles; the jar holds `fn@5:64-78` and `fn@5:64-78#2` |
| P4 `SkElseBare` (selector) | `if x <- m then x else SUM[i <- 0#n] i end` | `orSumNothing=6`, `orSumJust=3` | 'duplicate entry: SkElseBare$\=fn@5\!64-81.class' | compiles: `fn@5:64-81`, `fn@5:64-81#2` |
| P5 `SkArrowCoerce` (prelude) | `callWide(fn (y: ZZ32): ZZ32 => y + 1, 4)` for `callWide(f: ZZ32 -> ZZ64, x: ZZ32): ZZ64 = f(x)` | 'Unification error: Closure/Constructor for callWide param 1 (f:ZZ32->ZZ64) got arg FnExpr ... ZZ32->ZZ32' | 'duplicate 
~~~~

## [S6] explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md:27-39, 6902 bytes, cut at 2500.

~~~~
## What changed and why

**R-1171, the read at the pair's elements.** The read `m[i,j]` names `_{_}(FZZ32, FZZ32)` on the receiver's class, the compiled convention for a parameter of a declared tuple type (F-378). `Array2` fixes `ReadableArray`'s index at `(ZZ32,ZZ32)` by its `extends` clause, so `ReadableArray`'s `opr[i:I]` is the boxed `_{_}(Tuple⟦FZZ32,FZZ32⟧)` there, and the class loader writes the method at the elements only in a class that it instantiates at a tuple, never in an interface (`Instantiater.visitMethod`, `runtimeSystem/Instantiater.java:119-165`). The base's interface `Array2⟦T,b0,s0,b1,s1⟧` holds no `_{_}(FZZ32, FZZ32)` (javap of the base's `fortress.FortressLibrary.jar`), and its dispatch method `_{_}(Any)` calls one in its pair arm. `tupleElementsMethods` (`CodeGen.java:1421`) gives, for each dotted method without static parameters of its own, of one parameter whose declared type is no tuple type and whose instance in the trait or object is a tuple, where no declaration of the name that the type has takes the tuple's elements (so `Array2`'s own `offset(t1:(ZZ32,ZZ32))` keeps its own method), a method at the elements that makes the tuple (`makeTupleOfSpecifiedType`) and calls the boxed method on `self`: abstract in the trait's interface (`forTraitDecl`, `:6644`), with a body in each class that does not reach the declaration through its first supertrait (`dumpMethodChaining`, `:1130`), so `Matrix`'s class, which extends `AnyMatrix`'s, writes it, and `__DefaultMatrix` and a program's `PView` inherit it. Every method is a bridge of `CodeGenClassWriter` (a class's own method of the name and descriptor wins).

**R-1363, the plain narrowing bridge.** `ReadableArray1` extends `{ Indexed1, Rank1, ReadableArray }`, so `Array1`'s class extends `Indexed1`'s and reaches neither `ReadableArray`'s class, which holds `Indexed _{_}(TrivialOpenRange)`, nor `Array`'s, which holds `ReadableArray _{_}(TrivialOpenRange)`; `Array`'s `opr[r:Range[\I\]]:=` reads `a[#]` through `Indexed` (`Library/FortressLibrary.fss:2466-2470`). `laterSupertraitBridges` (`CodeGen.java:1335`) now writes a third kind beside the generic narrowing finder and the tuple-joining bridge: where the lowest declaration below `d` at `d`'s parameter types is not reached through the first supertrait and narrows `d`'s return type, a trait type of another name strictly below `d`'s (`narrowsReturnType`, `:1394`), the forwarder from `d`'s descriptor to it. With it, the test's run passe
~~~~

## [S7] explorations/perf-probes/nat/size-cost.md, "The answers"

`facts-extract.sh 'doc:explorations/perf-probes/nat/size-cost.md#The answers'`

explorations/perf-probes/nat/size-cost.md:5-24, 3220 bytes, cut at 2500.

~~~~
## The answers

- **Classes loaded (a), measured.** For the same program, the two designs load the same classes except the size's descriptors.
  - Per size of a generic, A loads two small descriptor classes, about 1.1 KB together.
  - B loads one holder class per distinct number, 300 bytes. Each stamped class that names the size is also about 120 bytes larger under B, because its initialiser passes the number's descriptor to a factory. That comes to about 660 bytes per size in these programs.
  - B has two fixed costs: the class `RTTIsize` once per program (1,204 bytes), and one descriptor pair per sized generic, about 2 KB, which is loaded twice, as the tree loads every descriptor class that is not stamped.
  - With one size, B loads 4 more classes and 4.7 KB more (pNat1: 2,343 classes against 2,339). With eight sizes of one generic, B loads 3 fewer classes and 1.5 KB more (SizedMany: 2,403 against 2,406). By these figures A loads fewer bytes up to about eleven sizes of one generic.
  - Either way the difference is a few kilobytes of the 8.6 MB of classes every run loads.
- **Start-up (a), measured.** Three runs each, interleaved: no difference beyond the machine's noise (pNat1: A 618, 583, 577 ms; B 598, 665, 571 ms).
- **The hot loop (b), measured.** A sized object's method, looping over its eight elements, called ten million times. The stamped method's bytecode is the same under both designs, line for line, and the size appears in it as the constant `ldc 8`. The times agree within 7 %, and which design is ahead flips between the two rounds of the same run. A loop bounded by the constant size is not measurably faster than the same loop bounded by the storage's length read at run time: the loop's cost is elsewhere, about 31 ns per element.
- **A call dispatched by size (c), measured.** For arms with literal sizes (`g(v: Vec[\RR64,3\])` beside `g(v: Vec[\RR64,4\])`), both designs compile the same dispatcher: one `instanceof` per arm on the stamped class, whose name holds the size. For an arm generic in a size (`f[\nat s\](v: Vec[\RR64,s\])`), only B picks the right arm; A picks the catch-all every time. B's dispatcher then reads the size's descriptor and looks the arm up in a table on every call. Against the same call resolved by the checker, a dispatched call costs about 4 to 20 ns more under either design, for literal arms and for B's size-generic arm alike. The loop itself costs 30 to 50 ns per call, and the same loop varies by up to 30 ns per call bet
~~~~

## [S8] .claude/skills/fortress-repo/references/compiler.md, "What the compiled path cannot compile yet"

`facts-extract.sh 'doc:.claude/skills/fortress-repo/references/compiler.md#What the compiled path cannot compile yet'`

.claude/skills/fortress-repo/references/compiler.md:48-92, 6833 bytes, cut at 2500.

~~~~
## What the compiled path cannot compile yet

For a construct that it cannot compile yet, the code generator calls `sayWhat` or throws another `CompilerError`. Such a call or throw is a code-generator wall. The code generator has no case for these constructs:

- `spawn`;
- an object expression;
- an array literal, such as `[1 2 3]`;
- a built-in number type named as a value, as `x: Object = ZZ32`: 'Can't compile the number type ZZ32 as a value yet' (ledger R-1082).

Against the compiler's prelude, it refuses a varargs parameter: 'Can't compile VarArgs yet: the library in use, CompilerLibrary, declares no ImmutableArray, ...'. With `FORTRESS_LIBRARY=one`, it compiles a varargs parameter. There it stops with `OptionUnwrapException` on a varargs method, or a generic varargs function, where another declaration of its name has the same number of parameters, the varargs parameter counted as one (ledger R-1086, R-1228). Give the varargs declaration its own name.

It compiles a local function as a closure, also one that calls itself or another local function of its block. It refuses these forms (ledger R-304, R-1203, R-1204):

- a local function with static parameters of its own: 'Can't compile a local function with static parameters of its own yet';
- two local functions of one name in a block: 'Can't compile overloaded local functions yet';
- a local function with the `atomic` modifier: 'Can't compile a local function with this modifier yet'.

A type assumption `e asif T` has the value of `e`, but the call around it chooses its declaration as if `e` were a `T`, a supertype of `e`'s type (`Specification/basic/expressions/type-annotation.tex`). The chosen declaration is the one that the checker chooses at the assumed types. A dotted call's receiver is not one of its arguments. The code generator compiles an assumption in these places, and elsewhere as the value of `e`:

- at a dotted call's receiver, `(r asif T).m(a)`, where every argument is an assumption or `T` has one method `m`;
- at a call of a functional method whose every argument is an assumption;
- at a call of an overloaded function or operator that the call's own component declares. Where only some arguments are assumptions, the call runs the chosen declaration or a more specific one that takes the assumed types. It chooses by the other arguments' run-time types, as walk does.

It stops with 'Can't compile a dispatched call whose arguments are not all type assumptions' in these forms (ledger R-818):

- 
~~~~

## [S9] explorations/compile-ladder/rung-shared-numerals-library/REPORT.md, "10. Points to report reached"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-shared-numerals-library/REPORT.md#10. Points to report reached'`

explorations/compile-ladder/rung-shared-numerals-library/REPORT.md:235-246, 3400 bytes, cut at 2500.

~~~~
## 10. Points to report reached

1. Each row's fix as made: R-1330, `PhaseOrder.typecheckPhaseOrder`, `desugarPhaseOrder` (`PhaseOrder.java:108-125`); R-1318's compiled half, `AssignmentAndSubscriptDesugarer.desugarAssignment` and `readsNoVariable` (`.scala:108-153`); R-799, `AnyList` (`List.fsi:57-60`, `List.fss:86-89`); item 278, `CastError` (`FortressLibrary.fsi:1277`, `.fss:2064`); R-857, `simpleChar.charMakeCharacterWithSpecialCompilerHackForCharacterResultType` (`simpleChar.java:70-74`) and the api's comment (`FortressLibrary.fsi:2730-2732`).
2. Each test, failing on the base and passing after: `TypecheckFoldsNumerals`, `TupleAssignNumeralsCompiled`, `ListAddLeftForeignElementRefusedWalk`, `CastErrorUncheckedWalk`, `CharCodePointOutOfRangeWalk` (rewritten), `CharCodePointOutOfRangeCompiled`; `XXXTupleAssignNumeralsWalk` added, an expected failure, shown red on a deliberate fix. No `XXX` test promoted.
3. A row that turned out not to be small: R-1318 (section 2), its whole new line in record.md.
4. Lines of tests whose asserted value or pinned message changed: `AnyListElementTypeWalk.fss` (three cases), `CharCodePointOutOfRangeWalk.fss` (whole), the team's `XXX6at.test` (two pinned lines), the team's `ArrayListQuick.fss:167-168` respelled (sections 2, 3, 5). No compiled test of the `typecheck` key changed its verdict (section 1).
5. The two stages on the final tree against the comparand: count 0 and distance 0, each equal to climb batch 39's gate (section 6).
6. Sentences of the specification made false: none (section 9).
7. Open rows that cite a file I edited, beyond my section's (P-180; fork X3), each staying because its fix is another change than the section's: `PhaseOrder.java`, R-1295 (rung N's, the checker's mixed literal; its negated half now checks, record.md) and R-288 (a grammar import); `List.fsi` and `List.fss`, R-774, R-1321, R-1331, R-1274 (`ArrayListQuick`'s other ill-typed lines; rewritten, record.md), R-71, R-1273, R-1283, R-288, R-825, R-843, R-1287; `simpleChar.java`, R-912 (a `String` by 16-bit units); `FortressLibrary.fsi` (56 open rows) and `.fss` (70), of which those near the rung's two declarations are R-1356 (the brief's: climb batch 40's library rung), R-436 and R-1207 (a run that ends in `CastError` because a cast fails, a cause the exception's kind does not touch), R-913 and R-914 (a `String`'s 16-bit order and `upto`); `ArrayListQuick.fss`, R-1273 and R-1274.
8. Files edited beyond those named: `compiler/desugarer/Assignme
~~~~

## [S10] explorations/compile-ladder/rung-natives-small/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-small/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-natives-small/REPORT.md:11-34, 2832 bytes, cut at 2500.

~~~~
## What changed and why

Under P-58, each native binding's string names a static helper of `nativeHelpers/`. The bindings move one family at a time, and from the step that moves a binding, the compiled checker reads it against the helper's Java signature. This rung moves the small rest: 8 strings, by the planner's `rung-S.patch` taken as it is.

| declaration | was | now |
|---|---|---|
| `value object Long`, `getter asString()` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:379-380`) | `Long$ToString` | `simpleLongArith.longToString` |
| `value object Long`, `getter asExprString()` (`:381-382`) | `Long$ToString` | `simpleLongArith.longToString` |
| `value object NN32`, `signed(self):ZZ32` (`:469-470`) | `NN32$ToInt` | `simpleUnsignedIntArith.makeZZ32FromNN32WithSpecialCompilerHackForNN32ArgumentType` |
| `value object BigNum`, `getter asString()` (`:566-567`) | `BigNum$ToString` | `simpleArbitraryPrecisionArith.toString` |
| `value object BigNum`, `getter asExprString()` (`:568-569`) | `BigNum$ToString` | `simpleArbitraryPrecisionArith.toString` |
| `value object Char`, `getter codePoint()` (`:616-617`) | `Char$CodePoint` | `simpleChar.charCodePointWithSpecialCompilerHackForCharacterArgumentType` |
| `trait NN64`, `signed(self):ZZ64` (`Library/FortressLibrary.fss:985-986`) | `UnsignedLong$ToLong` | `simpleUnsignedLongArith.makeZZ64FromNN64WithSpecialCompilerHackForNN64ArgumentType` |
| top-level `char(a:ZZ32):Char` (`Library/FortressLibrary.fss:4540`) | `Char$Chr` | `simpleChar.charMakeCharacterWithSpecialCompilerHackForCharacterResultType` |

Each helper computes what its glue class computed:

- `Long.toString(x)`: `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleLongArith.java:19-21`, against `interpreter/glue/prim/Long.java:262-266`.
- `b.toString()`: `simpleArbitraryPrecisionArith.java:26-28`, against `BigNum.java:274-278`.
- The identity on the `int` or `long`: `simpleUnsignedIntArith.java:231`, `simpleUnsignedLongArith.java:228`, `simpleChar.java:57` and `:63`, against `NN32.java:239-243`, `UnsignedLong.java:239-243` and `Char.java:159-169`.

Walk carries `NN32` and `Char` in an `int` and `NN64` in a `long`, and answers each by the declared result (`ProjectFortress/src/com/sun/fortress/interpreter/glue/StaticNativeApp.java:205-224`; F-299). So `char` answers a `Char`, and `signed` a `ZZ32` or `ZZ64`, as their glue classes did. The checker reads `int` as `NN32` or `Char`, and `long` as `NN64`, only for the six special names (`ProjectFo
~~~~

## [S11] explorations/compile-ladder/rung-shared-numerals-library/REPORT.md, "5. R-857: `char`'s range"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-shared-numerals-library/REPORT.md#5. R-857: `char`'s range'`

explorations/compile-ladder/rung-shared-numerals-library/REPORT.md:171-199, 3766 bytes, cut at 2500.

~~~~
## 5. R-857: `char`'s range

What changed: the helper that `char` names, `simpleChar.charMakeCharacterWithSpecialCompilerHackForCharacterResultType`, raises `Utility.makeFortressException("IntegerOverflow")` for `x < 0 || x > Character.MAX_CODE_POINT` (`nativeHelpers/simpleChar.java:70-74`, import at `:14`), as the prelude's `makeCharacter` does; walk's `StaticNativeApp` raises the interpreter library's `IntegerOverflow` in its place, as for `simpleIntArith`'s raises. The api's comment says what holds: "%char% converts an integer unicode code point into the corresponding %Char%, and raises %IntegerOverflow% for a code point outside 0 to 1114111." (`Library/FortressLibrary.fsi:2730-2732`; the 16-bit sentences were false: a `Char` holds a code point past U+FFFF, `NativeHelperFamilySmallCompiled`'s 128512).

The helper is also the compiled rewrite's transfer helper for an `int` result that a binding declares at `Char` (`compiler/BuiltinPrimitiveRewriter.java:186-188`). Of the one library's bindings with a `Char` result, `char` (`Library/FortressLibrary.fss:4839`) and `JavaBufferedReader.read` (`:2093`, helper `fileOps.jbrRead`, which answers a UTF-16 unit or 0 at the end, `compiler/runtimeValues/FortressBufferedReader.java:55-69`), both lie in the range, so the transfer's check changes no value of theirs. Ways not taken: a new helper for `char` alone, whose `int` result the rewrite would pass through the same transfer helper anyway, beside a second name; the check in `char`'s Fortress body, an edit of `FortressLibrary.fss` beyond the section's allowance.

The tests. `tests/CharCodePointOutOfRangeWalk.fss`, rewritten from the value kept (`char(-1).codePoint` is `-1`, `char(1114112).codePoint` is `1114112`) to `IntegerOverflow` at -1 and 1114112 and a `Char` at 0 and 1114111 (a point to report; the test is the revival's, `ca14986282`). `compiler_tests/CharCodePointOutOfRangeCompiled` binds the helper as `NativeHelperFamilySmallCompiled` does and asserts the same four cases compiled (way not taken: the cases added to `NativeHelperFamilySmallCompiled`; I named the compiled test as the walk one, by its topic).

The failing runs, on the base:

    Expected failure: CharCodePointOutOfRangeWalk red: char(-1) answers a Char, so the assertion 'char(-1) raises IntegerOverflow' fails, false against true
    . interpret tmp/rung-shared-numerals-library/h1/tests/CharCodePointOutOfRangeWalk
    FAIL: a Boolean: false =/= a Boolean: true; char(-1) raises IntegerOverflow

   
~~~~

## [S12] explorations/compile-ladder/rung-numeral-checker/REPORT.md, "1. What changed and why"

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

## [S13] explorations/compile-ladder/rung-toplevel-array-literal/REPORT.md, "What changed and why"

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

## [S14] explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md, "1. What changed and why"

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

## [S15] SKEPTIC.md, "4. My programs, old code against new"

`facts-extract.sh 'doc:SKEPTIC.md#4. My programs, old code against new'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 341 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#4. My programs, old code against new        NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#4. My programs, old code against new -> no such file: SKEPTIC.md

fact

## [S16] explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md, "2. R-1323: closed"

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

## [S17] explorations/compile-ladder/rung-label-exit/REPORT.md, "What changed and why"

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

## [S18] explorations/compile-ladder/rung-compiled-pair-dispatch/SKEPTIC.md, "What I checked"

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

## [S19] explorations/compile-ladder/rung-return-rule-object/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-return-rule-object/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-return-rule-object/REPORT.md:12-18, 3252 bytes, cut at 2500.

~~~~
## What changed and why

**The rule as built** (`OverloadingOracle.scala:114-122`, `:136-167`). `satisfiesReturnTypeRule(f, g)` builds, for `f` more specific than `g`, the special arrow `ra` over `f`'s static parameters and the static parameters of `g` that the domains do not force (the "kept" ones), with the domain `d1 ∩ d2` and `g`'s return type, and asks whether `f`'s arrow is a subtype of `ra`. Before this rung every instance of a kept parameter was compared. Now `meetingInstances(d1, d2, kept)` reads `g`'s domain `d2` and return type first: where a kept type parameter `T` of `g` is a whole parameter type of `d2` (the whole domain, or one element of its tuple) and `f`'s domain `d1` has an object type `C` at that position, `T` is replaced by `T ∪ C` in `d2` and in `g`'s return type. An object type is a `TraitType` whose index is an `ObjectTraitIndex`, with or without static arguments, or the self type of one. Where `T` stands at several positions, the union takes each object type found there. Nothing else is changed: a kept parameter inside a static argument, as `T` in `List[\T\]`, a size, a parameter whose position in `d1` is a trait, a tuple or an arrow type, and a domain with varargs or keywords are read as before.

**Where the paper's condition is read.** The paper counts the instances `U -> V` of the special arrow with `U` not `Bottom` (`Papers/Types/overloading-check.tick:180`). At a position where `f` has the object type `C` and `g` has `T`, the instance's domain holds `C ∩ T`. Below an object type there is only the object (`Specification/basic/types-vals-vars.tex:288`), so `C ∩ T` is not `Bottom` exactly where `C` is a subtype of `T`. The instances with `C <: T` are exactly the types `T ∪ C` for `T` within its bound (each such instance `T'` equals `T' ∪ C`; `f` more specific than `g` puts `C` within the bound). So the substitution keeps every instance whose domain can meet, and drops only instances whose domain is `Bottom`: the rule accepts no pair that the paper's rule refuses. It is one sufficient reading of "not `Bottom`", at object types only; the instances it still compares without need are those that only a `comprises` clause, a tuple type or a function type shows empty.

**The dispatcher's return** (`OverloadSet.java:1800`, `:1830`, `:1947`, `:1958-1971`). With the checker's repair alone the pair compiled and the run died as the class of the generic declaration's instance loaded: the dispatcher of `ident[\Square\]` holds the a
~~~~

## [S20] explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-pair-dispatch/REPORT.md:13-41, 5676 bytes, cut at 2500.

~~~~
## What changed and why

**R-1054.** A dispatch method of an overload set whose members take one parameter is written by `OverloadSet.generateCall` (`OverloadSet.java:1436`). For a member whose one parameter is a tuple, the arm made its type tests from the tuple's elements, and its call loaded each element from a local of its own, `argumentLocal(j, firstArgIndex)`. A compiled method takes such a parameter as the elements, one JVM parameter each (F-378), so the arm is right where the dispatch method takes the elements too, which it does where its descriptor is a tuple member's (a tuple member is the principal, as `other_compiler_tests/toops`'s `f` at `(Any, Any)`), and wrong where the dispatch method takes the tuple as one value, which it does where its members' parameter types join to another type: an object's `get(t: (ZZ32, ZZ32))` beside `get(s: String)`, and the one library's `Array2` and `Array3` subscripts at the pair index, at `Range[\(ZZ32,ZZ32)\]` and at the open range. There the arm tested locals 0 and 1, `self` and the boxed pair, and loaded locals 1 and 2, of which 2 does not exist, and the JVM refused the class, 'Bad local variable type'.

Now `generateCall` reads the number of the dispatch method's JVM parameters from its own descriptor (`dispatchArgCount`, `OverloadSet.java:1457-1458`, by `getSignature(selfIndex())`, the descriptor that the definition writes, counted by `NamingCzar.parseArgs` as `CodeGen.forwardToPrincipal` counts one, `CodeGen.java:9093-9095`). Where it is one and the member's one parameter is a tuple of two elements or more, the arm's one type structure is the whole tuple's (`OverloadSet.java:1476-1486`), tested at the argument's local by the tuple's `isA`, and the call casts the argument to the tuple and pushes its elements by the tuple's typed getters (`pushTupleElements`, `OverloadSet.java:1931-1947`, called at `:1904-1907`) before the call at the member's descriptor. Where the dispatch method takes the elements, the arm stays elementwise, and its tests now read the dispatch method's argument locals (`element_arms`, `OverloadSet.java:1452`, `:1489-1492`, `:1550`): they read from local 0, which in an object's dispatch method is `this`, so the arm at `(ZZ32, ZZ32)` beside `(Any, Any)` never ran (the test's `TwoPairs` case, 'FAIL: 0 =/= 56' before). The partition is unchanged (`partitionByMethodArgCount`, `CodeGen.java:1797`, rung G's file), as the record asks.

`javap -p -c` of `Array2`'s `\=_\{_\}(Any)` in `caches-one/byt
~~~~

## [S21] explorations/compile-ladder/rung-comprises-cast/REPORT.md, "Points to report reached"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-comprises-cast/REPORT.md#Points to report reached'`

explorations/compile-ladder/rung-comprises-cast/REPORT.md:143-152, 1805 bytes.

~~~~
## Points to report reached

1. Each place where the cast is now emitted, and the test that decides: the table under "What changed and why"; the deciding test is conditions 1 to 4 (`CodeGen.java:7436-7459`).
2. R-991's reproducer and R-695's test, failing on the base and passing after: the runs above.
3. R-307's `XXXNatOpenRun` and R-815's case: unchanged, by the run `edit4`.
4. The bytecode of a call that needs no cast, before and after: identical (`KNoCast`, 336 lines of `javap`); the library's jars hold the same count of casts.
5. The shadow patch still applies: exit 0.
6. The specification's sentence, before and after: above.
7. Files for STAGE_BLIND: above. No file beyond those named. Within `CodeGen.java`, members beyond the three that the section names were edited by one line each: `generateActualMethodCode` (`:3011`), `generateTraitDefaultMethod` (`:2864`), `GenericMethodBodyMakerFnDecl` (`:2496`), `forExprsSerial` (`:5397`) and `evalArg`'s last branch (`:7289`). A trait's default body, which holds both rows' cases, is not compiled through `generateFunctionalBody`; the line there (`:2951`) is reached by no program found, since `self` in an object has the object's type.
8. The reserved point, a cast at a place that verifies today: reached, at a declared trait type. The worker's programs found none; the skeptic's did (SKEPTIC.md, "The reserved point"). Where the declared type is a trait strictly below self's trait, as `mid(self)` for `mid(m: M)` in `trait Q comprises { M }` with `trait M extends Q comprises { R1, R2 }`, the base emits no cast and the class verifies, since the verifier does not check an interface type; the rung emits `checkcast M`. The program prints the same on both. At an object type each such place failed verification on the base. A model line: none.
~~~~

## [S22] explorations/compile-ladder/rung-comprises-cast/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-comprises-cast/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-comprises-cast/REPORT.md:11-36, 3256 bytes, cut at 2500.

~~~~
## What changed and why

The checker reads `self` as more than its trait in two kinds of trait: one whose `comprises` clause lists types (P-60; `var-ref.tex:64-69`), and one with a self-type parameter (P-146; `var-ref.tex:70-76`). It carries the reading as the type of `self`, a `TraitSelfType` with the listed types or the self-type parameter beside the trait. So `den(self)` checks for `den(r: R)` in `trait Q comprises { R }`, and `twin(self): S = self` checks in `trait Shape[\S extends Shape[\S\]\]`. On the JVM the value is typed by the trait's interface, and the verifier refuses a class that passes or returns it at the object's class.

The new member `castToTypeBelow(Expr, Type)` (`CodeGen.java:7436-7459`, directly above `conditionallyCastParameter`) emits a cast when all of these hold:

1. the declared type is a trait type or a type variable;
2. the expression's static type is self's type, a `TraitSelfType` whose list is not empty;
3. the trait does not list a type at a `where`-clause variable (`TypeAnalyzer.opensSizes`);
4. the trait is not a subtype of the declared type, and the declared type is a subtype of the trait (`TypeAnalyzer.lteq`, the general subtype test, which reads only `extends` clauses once the self type is replaced by its trait).

It is called at three kinds of place:

| place | where | what reached it before |
|---|---|---|
| a single argument of a function, a method or a constructor | `evalArg`, `CodeGen.java:7417` | nothing: the branch evaluated the argument and cast nothing |
| a typed binding and an assignment | `forExprsSerial`, `CodeGen.java:5525` | `conditionallyCastParameter` with the variable's own type as the value's, which never differs |
| a method's returned value | `generateActualMethodCode`, `CodeGen.java:3126`, through the new field `declaredResult` (`:7296`) set by `generateTraitDefaultMethod` (`:2864`), `generateFunctionalBody` (`:2951`) and the generic method's body maker (`:2496`) | nothing |

Two or more arguments, an operator's operands and the forked forms already pass through `conditionallyCastParameter`, which casts wherever the two types differ, so `sum(self, self)` ran on the base.

Three findings shaped the test in condition 2 and 4:

- Only `self`, and a value that has its type, gets the reading. A variable `q: Q` at `den(r: R)` is refused by the checker: 'R->ZZ32 is not applicable to an argument of type Q.' (probe D below). So the mission's "a value typed by trait Q" is, in the checker as built, `self`.
- A
~~~~

## [S23] explorations/compile-ladder/rung-self-arm-closure/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-self-arm-closure/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-self-arm-closure/REPORT.md:11-58, 6098 bytes, cut at 2500.

~~~~
## 1. What changed and why

The checker reads `self` in a trait whose `comprises` clause lists types as also a value of the listed type (P-60), and in a trait with a self-type parameter `X` as `T ∩ X` (P-146). Rung K made the code generator cast such a `self` at a call's single argument, a typed binding, an assignment and a method's returned value. Three shapes were left, and each failed when its class loaded:

1. **A conditional's arms (R-1051).** `forIf` emitted each arm and joined them with no cast. One arm left the trait's interface on the stack and the other the listed type's or the parameter's class; the verifier merges them to `Object`, and the `areturn` at the declared type fails: 'VerifyError: Bad return type'. `castToTypeBelow` at the method's return read the conditional's type, which the checker gives as the winning arm's type (`scala_src/typechecker/impls/Misc.scala:529-583`), `R` or `T`, not self's, and emitted nothing. Now `forIf` takes the conditional's type (`CodeGen.java:4535`) and calls `castToTypeBelow` on each arm after its code (`:4558` for each `if` and `elif` clause, `:4568` for the `else`). A `case` expression is desugared into a conditional, so its clauses are cast too (a base failure, now passing; section 5).
2. **A closure's result (R-1050).** `forFnExpr` and the closure of a local function returned the body's value with no cast. Now each calls `castToTypeBelow(body, rt)` on the declared return type after the body (`CodeGen.java:3968` in `forFnExpr`, `:4127` in `localFunctionClosure`).
3. **The circular load (R-1052).** An object that lists a trait with a self-type parameter first extends, as its JVM superclass, that trait's default-method class at itself: `public final class …$Pt extends …$\=Shape?…%Pt?$DefaultTraitMethods implements …$\=Shape?…%Pt?` (javap of the test's jar). Defining `Pt` makes the JVM load that superclass, which the loader expands from its template (`InstantiatingClassloader.readAndExpandGenericThing`). In `tagOf(other: S) = other.tag` the template calls `tag` by `invokeinterface` on `S`; with `S` at `Pt`, `MethodInstantiater.visitMethodInsn` called `Class.forName("…$Pt", true, icl)` to learn whether `Pt` is an interface and so choose the opcode, while `Pt` was being defined: 'ClassCircularityError'. Now it reads that answer from the access flags of the class file that the loader would define for the name, through the loader's own resource lookup and ASM's `ClassReader.getAccess()`, and loads no
~~~~

## [S24] explorations/reviews/model-comparison/probe-2026-11-18.md, "Point 1"

`facts-extract.sh 'doc:explorations/reviews/model-comparison/probe-2026-11-18.md#Point 1'`

explorations/reviews/model-comparison/probe-2026-11-18.md:25-57, 2638 bytes, cut at 2500.

~~~~
## Point 1: two `self` arms compared by `.equals`

The suspicion: `castToTypeBelow` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:8010`) gives up on a union whose elements other than `Bottom` are not one type by `.equals` (`:8020`). `TraitSelfType.equals` compares the node's `TypeInfo` too (`ProjectFortress/src/com/sun/fortress/nodes/TraitSelfType.java:81-83`), so two `self` arms with distinct nodes could make two unequal elements, and no cast.

Ledger, before the runs: `ledger-find:self typecase`, `self arm*`, `self conditional` and `castToTypeBelow` find R-1070, R-1051, R-1071 and R-1053, and none holds two `self` arms. R-1070 is the neighbouring shape, `self` in one arm and another value in the other.

Programs (`evidence/probe-2026-11-18/`):

- `ProbeTwoSelfArmsComprises.fss`: `both(x: Any): R = typecase x of s: String => self else => self end` in `trait Q comprises { R }`, `R` a value object.
- `ProbeTwoSelfArmsSelfType.fss`: `both(self, x: Any): T = typecase x of s: String => self else => self end` in `trait Tord[\T extends Tord[\T\]\]`, for `object Num(v: ZZ32) extends Tord[\Num\]`.
- `ProbeTwoSelfArmsUnionType.fss`: the first typecase passed to `takeS(s: String)`, so that the checker's refusal prints the typecase's type. It is meant to be refused.

Results:

    $ run-one.sh ProbeTwoSelfArmsComprises          # and the same for ProbeTwoSelfArmsSelfType
    compile exit=0
    == run ProbeTwoSelfArmsComprises (verifier on)
    REACHED
    PASS

    $ run-one.sh ProbeTwoSelfArmsUnionType
    ProbeTwoSelfArmsUnionType.fss:8:27-11:8:
        Could not check call to function takeS
        - String->ZZ32 is not applicable to an argument of type OR((Q & {R})).

    $ javap -c -cp default_repository/caches/bytecode_cache/ProbeTwoSelfArmsComprises.jar 'ProbeTwoSelfArmsComprises$Q$DefaultTraitMethods'
      public static ProbeTwoSelfArmsComprises$R both(ProbeTwoSelfArmsComprises$Q, fortress.AnyType$Any);
        16: goto          27
        21: goto          27
        27: checkcast     #25                 // class ProbeTwoSelfArmsComprises$R
        30: areturn

**Verdict: not reproduced.** The checker gives a `typecase` whose two arms are `self` a union of one element, `OR((Q & {R}))`: the two arms' types are merged before the code generator sees them, so `.equals` at `:8020` never meets two elements for this shape. The method casts to `R` before it returns, and both programs verify and run, at a listed type and at the self-type param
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

## [S26] explorations/compile-ladder/rung-tuple-parameter/REPORT.md, "The convention as built"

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

## [S27] explorations/compile-ladder/rung-label-local-verify/REPORT.md, "The cause, by the bytecode"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-label-local-verify/REPORT.md#The cause, by the bytecode'`

explorations/compile-ladder/rung-label-local-verify/REPORT.md:21-55, 3512 bytes, cut at 2500.

~~~~
## The cause, by the bytecode

In the scratch copy (below), `javap -c -p fortress/FortressLibrary.class`, from the copy's `caches-one/bytecode_cache/fortress.FortressLibrary.jar` on the base's code, shows the refused instruction and the local:

```
      1225: invokestatic  #1442               // Method ceiling:(Lfortress/FortressLibrary$QQ;)Lcom/sun/fortress/compiler/runtimeValues/FZZ;
      1228: astore        8
      ...
      1293: new           #1451               // class "FortressLibrary$\\=fn@607\\!5-620\\!8"
      1296: dup
      1297: aload         8
      1299: checkcast     #176                // class com/sun/fortress/compiler/runtimeValues/FZZ
      1302: invokespecial #1454               // Method "FortressLibrary$\\=fn@607\\!5-620\\!8"."<init>":(Lcom/sun/fortress/compiler/runtimeValues/FZZ;)V
      1305: astore        8
```

- The local: slot 8 at 1228 is `r = ceiling(n0/d0)`, the first binding of the arm `if d1 = 0 then ... exit done with q end` (`Library/FortressLibrary.fss:601-606`). The arm ends in its exit (`athrow` at 1285).
- The path: the one that skips the arm, `d1 =/= 0`, the only one that reaches 1293. Slot 8 there holds a value only where an earlier arm's tuple assignment used it as a temporary (`astore 8` at 290 and 718, the `GreaterThan` arm and the `if n1 < 0` arm); on the path through neither it is unset, so the frame's merge is `top`.
- The construct: the local function `simplest` (`Library/FortressLibrary.fss:607-620`), whose closure class `\=fn@607!5-620!8` takes one `FZZ` in its constructor: the stale `r`. Its body names `r` twice over: its own binding `r = nl MOD dl` (`:609`) and the numerals `1` of `(q,1)` and `(q+1,1)`, whose coercion's static parameters are `n`, `r` and `v` (R-983). Slot 8 at 1305 is then the closure itself, which took the slot that `r` gave back.

Two controls in the copy, each `FortressLibrary` compiled again alone (`FORTRESS_LIBRARY=one ../bin/fortress compile ../Library/FortressLibrary.fss`) and `runprog.sh <copy> Hello`:

- `simplest`'s own `r` renamed `rm`: the same refusal at `@1297`, the closure still `<init>(FZZ)`, since its numerals still name `r`.
- the arm's `r` renamed `rc` (`:603-604`): `simplestRationalBetween` passes the verifier; the load stops at another class (R-815's kind, below).

The label block and the exit are not part of the cause: the label only makes the arm's exit leave the function. The two prelude copies of the shape (`plan-34/probes/programs/LabelLocals3.fss`, `LabelLoc
~~~~

## [S28] Specification/basic/expressions/typecase.tex, "Typecase Expressions"

`facts-extract.sh 'doc:Specification/basic/expressions/typecase.tex#Typecase Expressions'`

Specification/basic/expressions/typecase.tex:12-182, 6392 bytes, cut at 2500.

~~~~
\section{Typecase Expressions}
\seclabel{typecase}

\note{This section should be revised according to the changes in the pattern matching proposal.}

\note{Do we want to support \EXP{\KWD{typecase} \mathord{\KWD{self}} \KWD{of} \ldots}?

How about \EXP{\KWD{typecase} (x, \KWD{self}, y) \KWD{of} \ldots}?

[07/23/2007] \EXP{\mathord{\KWD{self}}} is not allowed in a shorthand form of
\KWD{typecase} expresiosn.
% foo(x) = 8
% bar(x) = 3
% trait Parent
%    foo(x) = 10
%    baz(x) =
%      typecase self of
%        Child => bar(x)
%        Parent => 23
%      end
% end
% trait Child extends Parent
%    bar(x) = foo(x)
% end
\begin{Fortress}
{\tt~}\pushtabs\=\+\( \VAR{foo}(x) = 8\)\\
\( \VAR{bar}(x) = 3\)\\
\( \KWD{trait}\:\TYP{Parent}\)\\
{\tt~~~}\pushtabs\=\+\(    \VAR{foo}(x) = 10\)\\
\(    \VAR{baz}(x) =\)\\
{\tt~~}\pushtabs\=\+\(      \KWD{typecase} \mathord{\KWD{self}} \KWD{of}\)\\
{\tt~~}\pushtabs\=\+\(        \TYP{Child} \Rightarrow \VAR{bar}(x)\)\\
\(        \TYP{Parent} \Rightarrow 23\)\-\\\poptabs
\(      \KWD{end}\)\-\-\\\poptabs\poptabs
\( \KWD{end}\)\\
\( \KWD{trait}\:\TYP{Child} \KWD{extends}\:\TYP{Parent}\)\\
{\tt~~~}\pushtabs\=\+\(    \VAR{bar}(x) = \VAR{foo}(x)\)\-\\\poptabs
\( \KWD{end}\)\-\\\poptabs
\end{Fortress}
}

\begin{Grammar}
\emph{DelimitedExpr}
&::=& \KWD{typecase} \emph{TypecaseBindings} \KWD{of}
\emph{TypecaseClauses} \option{\emph{CaseElse}} \KWD{end}\\

\emph{TypecaseBindings} &::=& \emph{TypecaseVars}
\options{\EXP{=} \emph{Expr}}\\

\emph{TypecaseVars} &::=& \emph{BindId} \\
&$|$& \texttt{(} \emph{BindId}(\EXP{,} \emph{BindId})$^+$ \texttt{)} \\

\emph{TypecaseClauses} &::=& \emph{TypecaseClause}$^+$\\

\emph{TypecaseClause} &::=&
\emph{TypecaseTypes} \EXP{\Rightarrow} \emph{BlockElems} \\

\emph{TypecaseTypes}
&::=& \texttt{(} \emph{TypeList} \texttt{)}\\
&$|$& \emph{Type} \\

\emph{CaseElse} &::=& \KWD{else} \EXP{\Rightarrow} \emph{BlockElems}\\

\end{Grammar}

A \KWD{typecase} expression begins with \KWD{typecase} followed by
an identifier or a sequence of parenthesized identifiers,
optionally followed by the token \EXP{=} and a \emph{binding} expression,
followed by \KWD{of}, a sequence of typecase clauses
(each consisting of a sequence of \emph{guarding types}
followed by the token \EXP{\Rightarrow}, followed by an expression block),
an optional \KWD{else} clause
(consisting of \KWD{else} followed by the token \EXP{\Rightarrow},
followed by an expression block),
and finally \KWD{end}.

A \KWD{typecase} expression with a bi
~~~~

## [S29] Specification/basic/expressions/casting.tex, "Casting"

`facts-extract.sh 'doc:Specification/basic/expressions/casting.tex#Casting'`

Specification/basic/expressions/casting.tex:12-36, 1029 bytes.

~~~~
\subsection{Casting}
\seclabel{casting}

Although there is no ``casting'' operator (equivalent to casts in the
Java Programming Language) built into Fortress, the effect of a cast
can be provided by the following function:
\marginnote{I manually added space around the second $\Rightarrow$
-- Sukyoung}
%% cast[\T extends Any\](x: Any):T = 
%%   typecase x of
%%     T => x
%%     else => throw CastError
%%   end
\begin{Fortress}
\(\VAR{cast}\llbracket{}T \KWD{extends}\mskip 4mu plus 4mu\TYP{Any}\rrbracket(x\COLON \TYP{Any})\COLONOP{}T = \)\\
{\tt~~}\pushtabs\=\+\(  \KWD{typecase}\mskip 4mu plus 4mu{x} \KWD{of}\)\\
{\tt~~}\pushtabs\=\+\(    T \Rightarrow x\)\\
\(    \KWD{else} \Rightarrow\;\KWD{throw}\mskip 4mu plus 4mu\TYP{CastError}\)\-\\\poptabs
\(  \KWD{end}\)\-\\\poptabs
\end{Fortress}
The function converts the type of its argument to a given type.  If the
static type of the argument is not a subtype of the given type, a
\TYP{CastError} is thrown.
For convenience, the function \VAR{cast} is included in
\library.
~~~~

## [S30] explorations/compile-ladder/rung-shared-numerals-library/REPORT.md, "4. Item 278: `CastError` unchecked"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-shared-numerals-library/REPORT.md#4. Item 278: `CastError` unchecked'`

explorations/compile-ladder/rung-shared-numerals-library/REPORT.md:151-169, 2119 bytes.

~~~~
## 4. Item 278: `CastError` unchecked

What changed: `object CastError extends UncheckedException` (`Library/FortressLibrary.fsi:1277`, `.fss:2064`), moved from below "(* Checked Exceptions *)" to the unchecked exceptions above it, after `MatchFailure`, so that the comment stays true (way not taken: the change in place, under the checked heading). The specification's `cast` throws `CastError` with no `throws` clause (`Specification/basic/expressions/casting.tex:20-36`), and a `throws` clause lists the checked exceptions (`Specification/basic/exceptions.tex:78-87`); the team's later prelude has `object CastException extends UncheckedException` in its api (`Library/CompilerLibrary.fsi:102`), though its component keeps a checked `CastError` (`Library/CompilerLibrary.fss:258`), which the switch-over deletes. No Java names `CastError` (`grep -rn CastError ProjectFortress/src ProjectFortress/src-one` prints nothing). Eight checked exceptions stay in the api (`IOFailure`, `FileNotFoundException`, `DisjointUnionError`, the four api errors, `TryAtomicFailure`).

The test, `tests/CastErrorUncheckedWalk.fss`: a thrown `CastError` and a failed `cast[\String\](3)` taken by `catch e UncheckedException`, and `instanceOf` of each kind. The failing run, in the base run of section 3:

    Expected failure: CastErrorUncheckedWalk red: the thrown CastError is a CheckedException, so the catch clause of UncheckedException does not take it and it ends the run
    . interpret tmp/rung-shared-numerals-library/h1/tests/CastErrorUncheckedWalk
     UNEXPECTED exception
    FortressException: CastError

The passing run, with the tests that catch `CastError` or a checked exception:

    $ .../harness-one.sh <tree>/tmp/rung-shared-numerals-library/h1 ProjectFortress/tests/CastErrorUncheckedWalk.fss ProjectFortress/tests/OpenParameterListComprehensionWalk.fss ProjectFortress/tests/Exception.fss ProjectFortress/tests/ForbidClauseWalk.fss
    . interpret tmp/rung-shared-numerals-library/h1/tests/CastErrorUncheckedWalk
     OK (time = 908ms)
    OK (4 tests)

It also passes compiled under the one library (section 7).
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

## [S35] explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md, "3. C151, the generic cover: R-1332 and R-1333"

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

## [S36] explorations/compile-ladder/rung-checker-expressions/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-expressions/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-expressions/REPORT.md:15-25, 8347 bytes, cut at 2500.

~~~~
## What changed and why

Each row in its own commit, its test with it, on the branch `wip/rung-checker-expressions` from dc5a8bd2c.

1. **R-1156, a `try` with a `finally` clause** (65aebf9ce). The `STry` case of `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala` (`:799-850`) joined the finally block's type into the `try`'s, as its team comment said ('the resulting type is the join of try, catches, and finally', `:786` at dc5a8bd2c; `:755` at the team's a874948ac). It now checks the finally block at `()`, `checkExpr(b, Types.VOID, errorString("A finally clause"))` (`:844`), and types the `try` as the join of its block's and its `catch` clauses' types, as `Specification/basic/expressions/try.tex:87` ("The type of this expression block must be ()") and `:103` (the `try`'s type "is the union of the type of the try block and the types of all the right-hand sides of the catch clauses") give. The four numeral joins of `impls/Functionals.scala`, `tupleJoin` (`:1508`), `numeralResult` (`:1538`), `joinNumerals` (`:1561`) and `joinInto` (`:1594`), matched a `try` only without a `finally` clause (`STry(..., None)`); they now take one with a `finally` clause by its block and `catch` clauses and keep the clause, so `y = try 4 catch e Exception => 5 finally println("fin") end` binds the `ZZ32` 4. The team's `compiler_tests/Compiled9.af.fss`, `z := try ... finally 4 end`, is now refused at its finally clause; its `XXX9af.test` keeps the three errors and respells the third. Test: `compiler_tests/TryFinallyValueCompiled`, promoted from `XXXTryFinallyValueCompiled`, a link and a run with the block's value and the numeral case.
2. **R-1151, a numerals' array literal at a declared number array type, in part** (2e5c9aa0f). The `SArrayElements` case (`Misc.scala:887-`) typed the literal at the join of its elements' types, for numerals the union of their numeral types. A new member, `numeralsAtDefault` (`:994-1015`), converts each element of an outermost literal without static arguments whose every element is a numeral, through nested rows, into the narrowest default that holds them all, `Functionals.numeralDefault`, by the numeral's own coercion where its type is not already a subtype, as `Functionals.numeralInto` does; the case's own code then types the literal from the converted elements. To reach `numeralDefault`, `Misc`'s self type names `Functionals` (`:59`). Test: `one_library_tests/OneLibraryNumeralArrayLiteral`, a typecheck, with `g: RR64[3] = 
~~~~

## [S37] explorations/reviews/numeral-places-audit-2026-12-08.md, "Departures by row"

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

## [S38] explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md, "3. C4's step in this route"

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

## [S39] explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md, "2. The mechanism, in small programs"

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

## [S40] explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md, "Programs run old against new"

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

## [S41] explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md:15-27, 5890 bytes, cut at 2500.

~~~~
## What changed and why

All in `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, by fork G1 (`explorations/coordinator/CLIMB-BATCH-39.md`, "Forks the batch takes", item 4).

1. **R-1169** (`fca32b6036`), forOpExpr (`:6246-6267`). `BIG OPLUS[\T\]()` is an `OpExpr` whose one argument is `()`. forOpExpr evaluated its operands through evaluateSubExprsAppropriately, which visits the `VoidLiteralExpr` and pushes `FVoid`; the callee takes no parameter, so the `FVoid` stayed under the result, and the enclosing call's `invokeinterface apply` found it as its receiver: 'IncompatibleClassChangeError ... FVoid does not implement ... Arrow'. Such an operand (one argument `()` at a void domain) now goes through evalArg, which pushes nothing for `()` (`:8588-8589`), as the tuple-operand case already did. The library's `SUM a` and `BIG MAX a` (`Library/FortressLibrary.fss:3724-3725`, `:3756-3757`) are this shape.
2. **R-643** (`326dbf9240`), the generic branch of forMethodInvocation (`:8016-8017`) and the new genericMethodFinderName (`:3375-3397`). The call named the finder from the checker's overloading schema, which writes the declaration's types at the receiver's instance of the declaring trait where the receiver is a trait's `self`: `H` for `E` where `Twice[\H\] extends Gen[\H\]` calls `Gen[\E\]`'s `mp[\G\]`, and `T` and `0` for `T` and `b0` where `Vector[\T,s0\]` calls `Array1[\T,b0,s0\]`'s `ivmap`. generateGenericMethod names the finder from the declaration with its trait's own static parameters (`:3303`), so the names differed: 'NoSuchMethodError'. The call now finds, among the receiver type's methods of the name and static-parameter count, the declaration whose own finder name equals the schema's name, or whose types at the receiver's instance (allMethods' replacer), its own static parameters at their bounds, give the schema's name, and calls the finder by the declaration's name. Where none matches, the schema's name stands, as before.
3. **R-1170** (`ff29de42bc`), dumpMethodChaining (`:1121-1129`), the new laterSupertraitBridges (`:1331-1379`), parameterTypesAtInstance (`:1381-1410`) and genericNarrowingFinder (`:1417-1431`, extracted from dumpOverloadedMethodChaining, which now calls it at `:1907`). A trait's or object's class extends the class of its first supertrait only (forTraitDecl) and forwards the declared methods of the others (dumpMethodChaining), but not their bridges: `Vector`'s class, which extends `AnyVector`'s, lacked the finder
~~~~

## [S42] explorations/compile-ladder/rung-shared-numerals-library/REPORT.md, "2. R-1318: the tuple assignment, and the row that turned out not to be small"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-shared-numerals-library/REPORT.md#2. R-1318: the tuple assignment, and the row that turned out not to be small'`

explorations/compile-ladder/rung-shared-numerals-library/REPORT.md:51-111, 8586 bytes, cut at 2500.

~~~~
## 2. R-1318: the tuple assignment, and the row that turned out not to be small

What I found before the edit. The section's site, `PreDisambiguationDesugaringVisitor.forAssignment` (`compiler/desugarer/PreDisambiguationDesugaringVisitor.java:518-636`), rewrites a tuple assignment only where `Shell.getAssignmentPreDesugaring()` holds, and both `Shell.useCompilerLibraries()` and `useInterpreterLibraries()` set it false (`Shell.java:379`, `:392`). The compiled path desugars a tuple assignment in `AssignmentAndSubscriptDesugarer` (`compiler/desugarer/AssignmentAndSubscriptDesugarer.scala`), which `PreTypeCheckDesugarer` runs where `Shell.getAssignmentDesugaring()`, `use_scala && assignment_desugar` (`Shell.java:270-272`), holds (`compiler/PreTypeCheckDesugarer.java:111`): under the compile, and not under walk, which sets `setScala(false)`. Walk evaluates a tuple assignment itself, in `Evaluator.forAssignment` (`interpreter/evaluator/Evaluator.java:121-181`), as `interpreter.md` lists ("compound and tuple assignment, and subscripts"). So the section's fix, at the named site, would change neither path; the compiled half's fix is the same rule in the live desugarer, and the walk half's is in walk's evaluator, rung W's files (the brief: "Not: walk's evaluator, W's"). By fork X3 the row is not small for walk: I fixed the compiled half, in a file the section does not name (a point to report), and report the walk half with the row's whole new line (record.md). Ways not taken: the named site, dead on both paths; making walk run `PreDisambiguationDesugaringVisitor`'s rewrite, which would hand walk's every tuple, compound and subscripted assignment to a desugaring that walk switches off, not small; walk's evaluator, another rung's file.

What changed (`AssignmentAndSubscriptDesugarer.scala:108-133`, `readsNoVariable` at `:148-153`): where a plain (not compound) tuple assignment's right side is a tuple expression with as many elements as the left side, without varargs or keywords, an element that reads no variable, a literal or an operator applied to such elements (`-0.5`, `2 + 3`), is assigned to its variable directly, `d := 0.5`, as a single assignment is, and the other elements keep their temporaries, bound together before the assignments as before. The left side's own temporaries (an object, a subscript) are bound first, unchanged. So the elements that read variables are evaluated before any assignment, as before; a direct element is evaluated at its assignment, whi
~~~~

## [S43] Specification/basic/expressions/bindings.tex, "Assignments"

`facts-extract.sh 'doc:Specification/basic/expressions/bindings.tex#Assignments'`

Specification/basic/expressions/bindings.tex:12-121, 5042 bytes, cut at 2500.

~~~~
\section{Assignments}
\seclabel{assignment}

\note{Qualified names are not yet supported.}

\begin{Grammar}
\emph{AssignExpr}
&::=& \emph{AssignLefts} \emph{AssignOp} \emph{Expr}\\

\emph{AssignLefts}
&::=& \texttt( \emph{AssignLeft}(\EXP{,} \emph{AssignLeft})$^*$ \texttt)\\
&$|$& \emph{AssignLeft}\\

\emph{AssignLeft}
&::=& \emph{SubscriptExpr}\\
&$|$& \emph{FieldSelection}\\
&$|$& \emph{QualifiedName}\\

\emph{SubscriptExpr} &::=&
\emph{Primary} \emph{LeftEncloser} \option{\emph{StaticArgs}} \option{\emph{ExprList}} \emph{RightEncloser} \\

\emph{FieldSelection} &::=& \emph{Primary}\EXP{.}\emph{Id}\\

\emph{AssignOp} &::=& \EXP{\ASSIGN} $|$ (\emph{Encloser} $|$ \emph{Op})\EXP{=}

\end{Grammar}

An assignment expression consists of a left-hand side
(\emph{AssignLefts}) indicating one or more variables, subscripted
expressions (as described in \secref{subscripted-assignment}), or
field accesses to be updated, an assignment token, and a
right-hand-side expression.  Multiple left-hand sides must be grouped
using tuple notation (comma-separated and parenthesized).  Variables
updated in an assignment expression must already be declared.

The assignment token `\EXP{\ASSIGN}' indicates ordinary assignment.
Ordinary assignment proceeds in two phases.  In the first, the evaluation phase, the
right-hand-side expression is evaluated in parallel with each of the
left-hand-side subexpressions, forming an implicit thread group.
Evaluating a left-hand variable does nothing.  Evaluating a left-hand
field reference evaluates the receiving object.  Evaluating a
left-hand subscripting operation evaluates the receiving object and
the index in parallel in a nested thread group.  After the outer
implicit thread group completes normally, the assignment phase begins.  Each component of the right-hand-side value is
assigned to the corresponding component of the left-hand side in
parallel, forming an implicit thread group.  Assigning a left-hand
variable simply changes the binding for the variable's location to
contain the new value.
Assigning a left-hand field reference calls
the corresponding setter method on the reiver object, passing the new value.
Assigning a left-hand subscript simply calls the subscripted
assignment operation on the corresponding object with the new value.

Any operator (other than `\EXP{\COLONOP}' or `\EXP{=}' or `\EXP{<}' or
`\EXP{>}') followed by `\EXP{=}' with no intervening whitespace
indicates compound (updating) assignment.  This adds an additional
p
~~~~

## [S44] explorations/compile-ladder/rung-shared-numerals-library/REPORT.md, "2. R-1318"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-shared-numerals-library/REPORT.md#2. R-1318'`

explorations/compile-ladder/rung-shared-numerals-library/REPORT.md:51-111, 8586 bytes, cut at 2500.

~~~~
## 2. R-1318: the tuple assignment, and the row that turned out not to be small

What I found before the edit. The section's site, `PreDisambiguationDesugaringVisitor.forAssignment` (`compiler/desugarer/PreDisambiguationDesugaringVisitor.java:518-636`), rewrites a tuple assignment only where `Shell.getAssignmentPreDesugaring()` holds, and both `Shell.useCompilerLibraries()` and `useInterpreterLibraries()` set it false (`Shell.java:379`, `:392`). The compiled path desugars a tuple assignment in `AssignmentAndSubscriptDesugarer` (`compiler/desugarer/AssignmentAndSubscriptDesugarer.scala`), which `PreTypeCheckDesugarer` runs where `Shell.getAssignmentDesugaring()`, `use_scala && assignment_desugar` (`Shell.java:270-272`), holds (`compiler/PreTypeCheckDesugarer.java:111`): under the compile, and not under walk, which sets `setScala(false)`. Walk evaluates a tuple assignment itself, in `Evaluator.forAssignment` (`interpreter/evaluator/Evaluator.java:121-181`), as `interpreter.md` lists ("compound and tuple assignment, and subscripts"). So the section's fix, at the named site, would change neither path; the compiled half's fix is the same rule in the live desugarer, and the walk half's is in walk's evaluator, rung W's files (the brief: "Not: walk's evaluator, W's"). By fork X3 the row is not small for walk: I fixed the compiled half, in a file the section does not name (a point to report), and report the walk half with the row's whole new line (record.md). Ways not taken: the named site, dead on both paths; making walk run `PreDisambiguationDesugaringVisitor`'s rewrite, which would hand walk's every tuple, compound and subscripted assignment to a desugaring that walk switches off, not small; walk's evaluator, another rung's file.

What changed (`AssignmentAndSubscriptDesugarer.scala:108-133`, `readsNoVariable` at `:148-153`): where a plain (not compound) tuple assignment's right side is a tuple expression with as many elements as the left side, without varargs or keywords, an element that reads no variable, a literal or an operator applied to such elements (`-0.5`, `2 + 3`), is assigned to its variable directly, `d := 0.5`, as a single assignment is, and the other elements keep their temporaries, bound together before the assignments as before. The left side's own temporaries (an object, a subscript) are bound first, unchanged. So the elements that read variables are evaluated before any assignment, as before; a direct element is evaluated at its assignment, whi
~~~~

## [S45] explorations/microgpt-port.md, "Step-0 results"

`facts-extract.sh 'doc:explorations/microgpt-port.md#Step-0 results'`

explorations/microgpt-port.md:174-202, 1636 bytes.

~~~~
## Step-0 results (measured 2026-08-23, `explorations/mgbench.fss`)

Interpreter, JDK 25, this container; warm pass ≈ cold pass (the JIT
optimizes the interpreter, not the program — overhead dominates):

- (a) raw scalar loop: 10⁶ mul+add in ~20–25 s ⇒ **~45k iterations/s**
- (b) Value-node build (alloc + `opr` dispatch + list literals):
  40k nodes in ~3.9 s ⇒ **~10k nodes/s**
- (c) backward walk (zip + grad accumulation): 40k nodes in ~14.3 s ⇒
  **~2.8k nodes/s** — the zip-generator overhead is the suspect; an
  indexed loop is the first optimization to try in the port
- (d) 256-element dot: Array ≈ List (~11 s / 256k index-ops ⇒ ~23k
  ops/s) — interpreter overhead swamps the finger tree's O(log n), so
  buffer choice is free at this scale

**Projection, Karpathy config** (~45k nodes/step): ≈ 4.4 s forward +
16 s backward ⇒ **~20 s/step, ~5–6 h for 1000 steps** — roughly 170×
CPython. Feasible as an overnight patience piece, not for iteration.
Consequences, per the de-risking levers:

- **Nano config for development**: n_embd 8, block 8, ~300 steps ⇒
  ~5 s/step, ~25 min/run. This is the working configuration.
- **The dot-fusion lever moves from reserve to likely**: one Value node
  per dot product cuts graph nodes ~16× and shifts the inner loops to
  plain arithmetic — projected well under an hour for the full config.
  Still second move, after the faithful port is golden-verified.
- A quirk for the notebook: ZZ64 division in Fortress is *exact* (the
  first benchmark run printed its milliseconds as rationals); `DIV`
  for integer division, per the library's own tests.
~~~~
