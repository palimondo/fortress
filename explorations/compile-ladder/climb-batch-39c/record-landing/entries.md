<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that 229ff3c18..e62bfbded added, changed or removed (the batch 39c, landed at 5591d372a, and the landing's own steps to e62bfbded), written by evidence.py. -->

# The entries that the range changed

- The batch, 229ff3c18..5591d372a: 36 entries: F-12, F-27, F-53, F-69, F-123, F-129, F-140, F-227, F-232, F-240, F-258, F-274, F-277, F-318, F-328, F-344, F-347, F-349, F-354, F-358, F-372, F-374, F-401, F-433, F-443, F-446, F-452, F-455, F-460, F-461, F-462, F-463, F-464, F-465, F-466, F-467
- After the landing, 5591d372a..e62bfbded: 0 entries
- Now over 600 characters: 33 of 36: F-12, F-27, F-53, F-69, F-123, F-129, F-140, F-227, F-232, F-240, F-258, F-274, F-277, F-318, F-328, F-344, F-347, F-349, F-354, F-358, F-372, F-374, F-401, F-433, F-443, F-446, F-452, F-455, F-460, F-461, F-465, F-466, F-467

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-12, changed

- Size: at the base 1200 characters; at the landing 1313 characters; now 1313 characters, over 600.
- Section now: "Execution model".

At the base:

- F-12 **On the compiled path, the scalar `RR64` loop `bench1t` ran in 0.74 s in one session's measurement.** `bench1t` is `for i <- seq(1#20000000) do acc := acc 0.9999999 + 0.0000001 end` on a `var acc: RR64`, with both literals written in the loop. The time is the median of three loop-only runs at one thread. Times taken in different sessions differ on this machine, so compare only times from one session. The loop pays for its generator, for boxing and for a transaction check at each use of its accumulator, as read in its bytecode: the `seq` loop becomes the compiler prelude's `countedseqloop`, which runs the iterations in order by a recursive split over boxed indices, with a closure call per element; each value is boxed (F-11); and the accumulator, a mutable local in a volatile cell, pays the transaction check at each read and write (R-641). Within the boxing and the cell, the report counts four allocations per iteration, an interface call to the native wrapper and the casts, the part that unboxed doubles and `double[]` would attack. No share of the 0.74 s is measured. Detail: `compile-ladder/rung0/REPORT.md`, "The four timings"; `perf-probes/boxing/REPORT.md` sections 4 and 5.

Now:

- F-12 **On the compiled path, the scalar `RR64` loop `bench1t` ran in 0.74 s in one session's measurement.** `bench1t` is `for i <- seq(1#20000000) do acc := acc 0.9999999 + 0.0000001 end` on a `var acc: RR64`, with both literals written in the loop. The time is the median of three loop-only runs at one thread. Times taken in different sessions differ on this machine, so compare only times from one session. The loop pays for its generator, for boxing and for a transaction check at each use of its accumulator, as read in its bytecode: the `seq` loop becomes the compiler prelude's `countedseqloop`, which runs the iterations in order by a recursive split over boxed indices, with a closure call per element; each value is boxed (F-11); and the accumulator, a mutable local in a volatile cell, pays the transaction check at each read and write (the check that a captured local or a `var` field keeps, by the atomicity rule's repair, review-queue items 504 and 510). Within the boxing and the cell, the report counts four allocations per iteration, an interface call to the native wrapper and the casts, the part that unboxed doubles and `double[]` would attack. No share of the 0.74 s is measured. Detail: `compile-ladder/rung0/REPORT.md`, "The four timings"; `perf-probes/boxing/REPORT.md` sections 4 and 5.

History blocks of the range:

- Written by the gather: 2026-12-09 21:49Z · rewritten · from `explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-641: no transaction check at a mutable local that nothing captures (`680dbcd2ae`)" · by climb batch 39c gather: rung D's record: R-641 closed; the check that a captured local keeps (cites [S1])

Report sections that the entry cites: [S2] `compile-ladder/rung0/REPORT.md`, "The four timings".

## F-27, changed

- Size: at the base 2420 characters; at the landing 2547 characters; now 2547 characters, over 600.
- Section now: "Execution model".

At the base:

- F-27 **Walk's load check reads again two kinds of overload pair that its parameter-by-parameter check refuses, and accepts those that pass: a generic declaration beside a plain one, read on their declared domains, and two plain top-level functions, not methods, whose overlap other declarations cover through `comprises` clauses.** To test a cover, the check cuts the overlap of the two domains, position by position, into parts by the `comprises` clauses. Each combination of parts must lie inside the domain of one declaration without static parameters that lies below both. So several such declarations may together cover the overlap. A search that does not settle refuses. A generic declaration beside a plain one passes where one declared domain lies strictly inside the other and the inner one's return type lies below the outer one's. Where neither lies inside the other, the pair needs the same cover, or declared domains that exclude each other read whole (F-258, exclusion over the whole parameter type). A generic declaration's own `where` clause bounds its declared domain: `f[\T\](x: T): ZZ32 where { T extends A }` beside `f(x: B): ZZ32`, for unrelated `A` and `B`, is refused, 'fails the Meet Rule', as P-151 and P-45 require; the compiled checker, which reads no such clause as a bound, accepts the pair (R-871). Equal declared domains are refused (F-274). It builds under walk P-46, by which a conversion never changes which declaration runs when one already fits, and P-60, by which several declarations below both may cover a meet. Two generic declarations are read on their declared domains too (F-252: the No Duplicates, Return Type and Meet Rules, each over its own instances). Walk refuses the valid example of the POPL 2019 paper on symmetric multiple dispatch (`research/extracts/ParkPOPL2019-extract.md`, p. 11:13), a set of three generic declarations (R-539). Gated by `tests/ComprisesMeetWalk.fss`, `ComprisesMeetViaExclusion.fss` and `ComprisesCoverReturn.fss` (the cover), and `GenericBesidePlainReturnParam.fss` and the expected failure `XXXGenericBesidePlainReturnRule.fss` (generic beside plain); the `where` clause observed in runs only, which no test gates. Detail: `compile-ladder/rung-walk-dispatch/REPORT.md` sections 5.3 (generic beside plain) and 5.4 (the cover); the `where` clause, `compile-ladder/rung-walk-evaluator-where/SKEPTIC.md`, "4. My programs, old code against new".

Now:

- F-27 **Walk's load check reads again two kinds of overload pair that its parameter-by-parameter check refuses, and accepts those that pass: a generic declaration beside a plain one, read on their declared domains, and two plain top-level functions, not methods, whose overlap other declarations cover through `comprises` clauses.** To test a cover, the check cuts the overlap of the two domains, position by position, into parts by the `comprises` clauses. Each combination of parts must lie inside the domain of one declaration without static parameters that lies below both. So several such declarations may together cover the overlap. A search that does not settle refuses. A generic declaration beside a plain one passes where one declared domain lies strictly inside the other and the inner one's return type lies below the outer one's. Where neither lies inside the other, the pair needs the same cover, or declared domains that exclude each other read whole (F-258, exclusion over the whole parameter type). A generic declaration's own `where` clause bounds its declared domain: `f[\T\](x: T): ZZ32 where { T extends A }` beside `f(x: B): ZZ32`, for unrelated `A` and `B`, is refused, 'fails the Meet Rule', as P-151 and P-45 require; the compiled checker, which reads the clause as a bound too, refuses the pair, 'Invalid overloading of f' (`compile-ladder/rung-checker-overloading-triage/REPORT.md`, "5. Programs run old against new", `FWhereB`). Equal declared domains are refused (F-274). It builds under walk P-46, by which a conversion never changes which declaration runs when one already fits, and P-60, by which several declarations below both may cover a meet. Two generic declarations are read on their declared domains too (F-252: the No Duplicates, Return Type and Meet Rules, each over its own instances). Walk refuses the valid example of the POPL 2019 paper on symmetric multiple dispatch (`research/extracts/ParkPOPL2019-extract.md`, p. 11:13), a set of three generic declarations (R-539). Gated by `tests/ComprisesMeetWalk.fss`, `ComprisesMeetViaExclusion.fss` and `ComprisesCoverReturn.fss` (the cover), and `GenericBesidePlainReturnParam.fss` and the expected failure `XXXGenericBesidePlainReturnRule.fss` (generic beside plain); the `where` clause observed in runs only, which no test gates. Detail: `compile-ladder/rung-walk-dispatch/REPORT.md` sections 5.3 (generic beside plain) and 5.4 (the cover); the `where` clause, `compile-ladder/rung-walk-evaluator-where/SKEPTIC.md`, "4. My programs, old code against new".

History blocks of the range:

- Written by the gather: 2026-12-09 21:55Z · rewritten · from `explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md`, "1. What changed and why" · by climb batch 39c gather: rung O's record, R-871 fixed (cites [S3])
- Written by the merged-diff review: 2026-12-09 22:37Z · rewritten · from `explorations/compile-ladder/climb-batch-39c/RECORD.md`, "The merged-diff review's corrections" · by climb batch 39c merged-diff review: the source of the compiled refusal that climb batch 39c's gather added (cites [S4])

Report sections that the entry cites: [S5] `compile-ladder/rung-checker-overloading-triage/REPORT.md`, "5. Programs run old against new"; [S6] `compile-ladder/rung-walk-evaluator-where/SKEPTIC.md`, "4. My programs, old code against new".

## F-53, changed

- Size: at the base 1906 characters; at the landing 1906 characters; now 1906 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 39b's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 39b's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

Now:

- F-53 **At the last landed gate, climb batch 39c's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 39c's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-09 23:12Z · rewritten · by climb batch 39c commit stage: climb batch 39c's gate: compile-ladder/climb-batch-39c/gate/distance.txt line 1 (14 components), line 2 (#total 0) and line 12 (#crash none); checker-count.txt #total 0 and #crash none; the batch number in the title and the evidence

## F-69, changed

- Size: at the base 908 characters; at the landing 1172 characters; now 1172 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-69 **The compiled checker refuses a call whose most specific arm failed only on a size that the call cannot fix, when that arm's parameter types are free of the size.** The message is "Could not infer static argument nat n without context". Where the unknown size is in the arm's own parameter types, the checker drops the arm, where P-40 asks it to refuse the call (R-400). It lets through a call whose argument's static type lies above the arm's domain, and the compiled run dies reading the size (R-446). It builds P-40, the curator's decision that sizes are checked and that a size which inference leaves unknown is an error only where it is used. Gated by `compiler_tests/NatKnownSizeArm`, which compiles and runs a call that fixes the size, and `XXXNatUnknownSize*`, which pin the refusal's message; R-400 and R-446 have no test. Detail: `compile-ladder/rung-unknown-size-arm/REPORT.md` section 10.

Now:

- F-69 **The compiled checker refuses a call whose most specific arm failed only on a size that the call cannot fix, when that arm's parameter types are free of the size.** The message is "Could not infer static argument nat n without context". Where the unknown size is in the arm's own parameter types, the checker drops the arm, where P-40 asks it to refuse the call (R-400). It lets through a call whose argument's static type lies above the arm's domain, and the compiled run dies reading the size (R-446). It builds P-40, the curator's decision that sizes are checked and that a size which inference leaves unknown is an error only where it is used. Gated by `compiler_tests/NatKnownSizeArm`, which compiles and runs a call that fixes the size, and `XXXNatUnknownSize*`, which pin the refusal's message; R-446's numeral form is refused and gated by `compiler_tests/XXXSizedArmUnfixableRefused`; beside a declaration that only a coercion makes applicable, the checker still passes over the sized one (R-1390); R-400 and R-446's form at an argument whose static type lies above the arm have no test. Detail: `compile-ladder/rung-unknown-size-arm/REPORT.md` section 10.

History blocks of the range:

- Written by the gather: 2026-12-09 21:55Z · rewritten · from `explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md`, "1. What changed and why" · by climb batch 39c gather: rung O's record, R-446's numeral half fixed; R-1390 filed (cites [S3])

## F-123, changed

- Size: at the base 1151 characters; at the landing 1320 characters; now 1320 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-123 **A compiled object with no `asString` of its own prints its bare type name, as walk does.** A value whose run-time Java class declares its own `toString`, such as the compiled `RR32`'s, prints by it. The one library's `Object.asString` is `self.ilkName`, and walk's ilk names each type by its own name, also inside static arguments, tuples and arrows (`interpreter/glue/prim/ObjectPrims.java`). Through the compiler's prelude's `Object`, an object with a zero-argument member named `toString` overflows the stack when it is printed (R-321). `asDebugString` and `asExprString` print differently from walk's, where the specification is silent (R-363, R-1206). For a string static argument both paths give `Cell[\String\]`, the specification's answer, walk reading a string object at `String` (F-344). For a numeral argument both paths give the numeral's default, the specification's answer: `Cell(3)` is a `Cell[\ZZ32\]` (`tests/LanguageTypeInstancesWalk`, `compiler_tests/LiteralDefaultCompiled`; F-341, F-342). Gated by `compiler_tests/DefaultRenderRungS`. Detail: `compile-ladder/rung-default-rendering/REPORT.md`, "Defects and their homes".

Now:

- F-123 **A compiled object with no `asString` of its own prints its bare type name, as walk does.** A value whose run-time Java class declares its own `toString`, such as the compiled `RR32`'s, prints by it. The one library's `Object.asString` is `self.ilkName`, and walk's ilk names each type by its own name, also inside static arguments, tuples and arrows, but a string object and a `Ratio` by the traits that they stand for, `String` and `QQ` (`interpreter/glue/prim/ObjectPrims.java`; F-344), where the compiled path under the one library names the objects (R-1388). Through the compiler's prelude's `Object`, an object with a zero-argument member named `toString` overflows the stack when it is printed (R-321). `asDebugString` and `asExprString` print differently from walk's, where the specification is silent (R-363, R-1206). For a string static argument both paths give `Cell[\String\]`, the specification's answer, walk reading a string object at `String` (F-344). For a numeral argument both paths give the numeral's default, the specification's answer: `Cell(3)` is a `Cell[\ZZ32\]` (`tests/LanguageTypeInstancesWalk`, `compiler_tests/LiteralDefaultCompiled`; F-341, F-342). Gated by `compiler_tests/DefaultRenderRungS`. Detail: `compile-ladder/rung-default-rendering/REPORT.md`, "Defects and their homes".

History blocks of the range:

- Written by the merged-diff review: 2026-12-09 22:37Z · rewritten · from `explorations/compile-ladder/climb-batch-39c/RECORD.md`, "The merged-diff review's corrections" · by climb batch 39c merged-diff review: climb batch 39c rung V's items 466 and 469: walk's ilk of a string object and a Ratio (cites [S4])

Report sections that the entry cites: [S7] `compile-ladder/rung-default-rendering/REPORT.md`, "Defects and their homes".

## F-129, changed

- Size: at the base 2516 characters; at the landing 2395 characters; now 2395 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-129 **On the compiled path, a size travels at run time as a descriptor from `RTTIsize.of`, one per size value.** It builds P-41, the curator's decision that a size travels at run time as a descriptor object. In a run-time subtype test, a size's descriptor, such as that of the 3 of `Vec[\3\]`, is a supertype only of an equal size. A program whose sizes are known at compile time loads, dispatches and runs compiled, apart from the open cases below. A size read as a value is a `ZZ32` that the class loader writes in, `FZZ32.make` of an `int`; beyond 31 bits it writes `FZZ32.makeSize` of the size's digits, which raises a `java.lang.Error` at run time that no `catch` sees (the route read in `MethodInstantiater.visitMethodInsn`; the error observed in a probe), where the rule asks an `IntegerOverflow` (F-140, the rule for a size read as a value; R-962). Closures and tasks capture a size as a free static parameter (F-135). A size that `reflect` makes from a number known only at run time runs compiled, read back or dispatched on (`tests/NatReflectTest.fss`, observed under both libraries with the `NatReflect` jar); a generic declaration called on such a size through the checker's opening of `NatParam` runs, instantiated when the call runs (F-456, the compiled call at an opened size). By reading, no optimization uses a size: `compiler/optimization/` holds only `Unbox.java`, which no compiler code calls, and a dispatched call tests a size once per overload arm tried (`OverloadSet`, `SizeLiteralStructure`). The classes that this design loads, their bytes and its loop costs are not measured. Its dispatcher's lookup of a literal size's descriptor measured 0.9 ns in one measurement, the median of six runs from −2.2 to 7.0 ns, on a dispatched call of about 23 ns. On the size probes' two designs that were not built, descriptor classes stamped for each size (A) and a class for each number (B) (`perf-probes/nat/size-cost.md` section 1), a loop bounded by a size was not measurably faster than one bounded by the storage's length. Also open: a `ZZ32Vector` passed to a generic constructor fails at load (F-183, R-408); an object that extends two instantiations of one trait, one at a static parameter, passes the checker and dies at load (F-48, R-414); walk refuses at load overloads on two sizes that the compiled run dispatches (F-155, R-416). Gated by `compiler_tests/NatRt*`. Detail: `compile-ladder/rung-size-runtime/REPORT.md` sections 1, 9 and 12; `perf-probes/nat/size-cost.md`, "The answers".

Now:

- F-129 **On the compiled path, a size travels at run time as a descriptor from `RTTIsize.of`, one per size value.** It builds P-41, the curator's decision that a size travels at run time as a descriptor object. In a run-time subtype test, a size's descriptor, such as that of the 3 of `Vec[\3\]`, is a supertype only of an equal size. A program whose sizes are known at compile time loads, dispatches and runs compiled, apart from the open cases below. A size read as a value is a `ZZ32` that the class loader writes in, `FZZ32.make` of an `int`; beyond 31 bits it writes `FZZ32.makeSize` of the size's digits, which raises `IntegerOverflow` where the value is made, as the rule asks (F-140; `compiler_tests/SizeAsValueOverflowCompiled`). Closures and tasks capture a size as a free static parameter (F-135). A size that `reflect` makes from a number known only at run time runs compiled, read back or dispatched on (`tests/NatReflectTest.fss`, observed under both libraries with the `NatReflect` jar); a generic declaration called on such a size through the checker's opening of `NatParam` runs, instantiated when the call runs (F-456, the compiled call at an opened size). By reading, no optimization uses a size: `compiler/optimization/` holds only `Unbox.java`, which no compiler code calls, and a dispatched call tests a size once per overload arm tried (`OverloadSet`, `SizeLiteralStructure`). The classes that this design loads, their bytes and its loop costs are not measured. Its dispatcher's lookup of a literal size's descriptor measured 0.9 ns in one measurement, the median of six runs from −2.2 to 7.0 ns, on a dispatched call of about 23 ns. On the size probes' two designs that were not built, descriptor classes stamped for each size (A) and a class for each number (B) (`perf-probes/nat/size-cost.md` section 1), a loop bounded by a size was not measurably faster than one bounded by the storage's length. Also open: a `ZZ32Vector` passed to a generic constructor fails at load (F-183, R-408); an object that extends two instantiations of one trait, one at a static parameter, passes the checker and dies at load (F-48, R-414); walk refuses at load overloads on two sizes that the compiled run dispatches (F-155, R-416). Gated by `compiler_tests/NatRt*`. Detail: `compile-ladder/rung-size-runtime/REPORT.md` sections 1, 9 and 12; `perf-probes/nat/size-cost.md`, "The answers".

History blocks of the range:

- Written by the gather: 2026-12-09 21:49Z · rewritten · from `explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-962: `IntegerOverflow` for a size of 2^31 or more read as a value (`d0bb3f5e81`)" · by climb batch 39c gather: rung D's record, R-962 fixed (cites [S8])

Report sections that the entry cites: [S9] `perf-probes/nat/size-cost.md`, "The answers".

## F-140, changed

- Size: at the base 1404 characters; at the landing 1404 characters; now 1404 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-140 **A `nat` or `int` size outside its kind's range is refused, by the compiled checker and by walk.** The compiled checker refuses one that is a literal or folded from literals; walk refuses one at run time, where it binds it to a static parameter. The range is 0 to 4294967295 for `nat`, and `ZZ32`'s range for `int`. It builds P-40, the curator's decision that sizes are checked, which sets this range. The compiled class loader checks no size that it computes at instantiation against its kind (R-675). A size read as a value converts as a numeral does (P-40, P-173): a `ZZ32` where it is a size, refused statically where the checker knows it and it does not fit, and otherwise an `IntegerOverflow` where the value is made. Both paths depart at a size of 2^31 or more: it raises a `java.lang.Error`, which no `catch` sees, on the compiled path (F-129; R-962), and is a `ZZ64` under walk (F-20; R-387, walk's unconverted return). The checker types a size read as a value `ZZ32` (F-67). Gated by `compiler_tests/XXXNatRangeChecker`, `XXXNatArithRangeChecker` and `NatRtBigSize`, which compiles and dispatches in-range sizes above 2^31-1, and by `tests/XXXNatBeyondNN32Walk`, `XXXIntBeyondZZ32Walk`, `XXXIntBelowZZ32Walk`, `XXXNatArithProductWalk` and `XXXNatArithSumWalk`; each `XXX` test passes because its program is refused. Detail: `compile-ladder/rung-size-range/REPORT.md` sections 6 and 12.

Now:

- F-140 **A `nat` or `int` size outside its kind's range is refused, by the compiled checker and by walk.** The compiled checker refuses one that is a literal or folded from literals; walk refuses one at run time, where it binds it to a static parameter. The range is 0 to 4294967295 for `nat`, and `ZZ32`'s range for `int`. It builds P-40, the curator's decision that sizes are checked, which sets this range. The compiled class loader checks no size that it computes at instantiation against its kind (R-675). A size read as a value converts as a numeral does (P-40, P-173): a `ZZ32` where it is a size, refused statically where the checker knows it and it does not fit, and otherwise an `IntegerOverflow` where the value is made. Walk departs at a size of 2^31 or more: it is a `ZZ64` under walk (F-20; R-387, walk's unconverted return); the compiled path raises `IntegerOverflow` there (`compiler_tests/SizeAsValueOverflowCompiled`). The checker types a size read as a value `ZZ32` (F-67). Gated by `compiler_tests/XXXNatRangeChecker`, `XXXNatArithRangeChecker` and `NatRtBigSize`, which compiles and dispatches in-range sizes above 2^31-1, and by `tests/XXXNatBeyondNN32Walk`, `XXXIntBeyondZZ32Walk`, `XXXIntBelowZZ32Walk`, `XXXNatArithProductWalk` and `XXXNatArithSumWalk`; each `XXX` test passes because its program is refused. Detail: `compile-ladder/rung-size-range/REPORT.md` sections 6 and 12.

History blocks of the range:

- Written by the gather: 2026-12-09 21:49Z · rewritten · from `explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-962: `IntegerOverflow` for a size of 2^31 or more read as a value (`d0bb3f5e81`)" · by climb batch 39c gather: rung D's record, R-962 fixed (cites [S8])

## F-227, changed

- Size: at the base 1593 characters; at the landing 1626 characters; now 1626 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-227 **The compiled checker replaces a closed trait among an intersection's conjuncts by those of its listed types that no other conjunct excludes, only where that excluding conjunct names no type variable or inference variable.** So `K ∩ R[\T\]` stays as written. Below a union, an inference variable takes the whole union as one upper bound, and a type variable is tried through its bound as well as against each member. The code is `normConjunct` and, for the union cases, `pSubInner`, in `scala_src/types/TypeAnalyzer.scala`. So a call through a parameter bounded by a closed trait and a bound that excludes one of its listed types checks, and a generic declaration so bounded, beside a declaration on the closed trait, is a valid overloading. A call whose argument's type only carries the parameter, `Box[\T\]`, under a ground second bound, stays refused (R-712). The checker accepts such an overloading, valid by the reduction that reads the static parameters' bounds (P-157), and walk refuses it at load, a defect, since walk and the checker must accept the same pairs (P-45; F-277; R-713); Appendix I still lists the question among the passages not yet revised. No bound in the library pairs a closed trait with another conjunct now that `Number` has no `comprises` clause (F-151), so the array family no longer meets this case (read). Gated by `compiler_tests/OverloadTwoBoundsClosed*`, `*TwoBoundsClosedTrait` and `*TwoGroundBounds*ClosedTrait`. Detail: `compile-ladder/rung-checker-bounds/REPORT.md` sections 1 and 6; `compile-ladder/rung-array-bound/REPORT.md` sections 1 and 9.

Now:

- F-227 **The compiled checker replaces a closed trait among an intersection's conjuncts by those of its listed types that no other conjunct excludes, only where that excluding conjunct names no type variable or inference variable.** So `K ∩ R[\T\]` stays as written. Below a union, an inference variable takes the whole union as one upper bound, and a type variable is tried through its bound as well as against each member. The code is `normConjunct` and, for the union cases, `pSubInner`, in `scala_src/types/TypeAnalyzer.scala`. So a call through a parameter bounded by a closed trait and a bound that excludes one of its listed types checks, and a generic declaration so bounded, beside a declaration on the closed trait, is a valid overloading. A call whose argument's type only carries the parameter, `Box[\T\]`, under a ground second bound, stays refused (R-712). The checker accepts such an overloading, valid by the reduction that reads the static parameters' bounds (P-157), and walk loads it too, reading the bounds together through the closed trait's comprises clause (`tests/OverloadTwoBoundsClosedTraitExclusionWalk`); Appendix I still lists the question among the passages not yet revised. No bound in the library pairs a closed trait with another conjunct now that `Number` has no `comprises` clause (F-151), so the array family no longer meets this case (read). Gated by `compiler_tests/OverloadTwoBoundsClosed*`, `*TwoBoundsClosedTrait` and `*TwoGroundBounds*ClosedTrait`. Detail: `compile-ladder/rung-checker-bounds/REPORT.md` sections 1 and 6; `compile-ladder/rung-array-bound/REPORT.md` sections 1 and 9.

History blocks of the range:

- Written by the gather: 2026-12-09 21:51Z · rewritten · from `explorations/compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row" · by climb batch 39c gather: rung V's record, R-713 fixed (cites [S10])

## F-232, changed

- Size: at the base 1358 characters; at the landing 1640 characters; now 1640 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-232 **The syntax tree's node hashes start from their class names, not from the JVM's identity hashes.** Every generated node's hash starts from the hash of its class's name: makeAST's post-processing of ASTGen's output writes that start, and so do the in-repo generators (`build.xml`). A field whose type holds an `Option` is hashed by `NodeHash.of` (`nodes_util/NodeHash.java`), since the PLT `Option` classes hash by identity. So hash maps and sets of nodes that hold neither kind of value below iterate in one order whatever code asked for an identity hash before, and so do the apis that `StaticChecker.checkApis` takes in turn. Two kinds of value still hash through identity hashes, and so do the nodes that hold them. An inference variable's id is a bare `Object` (`NodeFactory`), but no output of the count stage moves through its hash. Walk's `_WrappedFValue` hashes its `FValue` by walk's own hash, which can be an identity hash (R-430, walk's ambiguity message order). `DeclaredFunction`s, entries of the checker's index and not nodes, also hash by identity, but no choice of `ApiTypeExtractor` depends on their order (F-370), and no choice among a call's declarations does (F-408). Gated by `NodeHashJUTest`, and `ApiTypeExtractor`'s choice by `OmittedReturnTypeFromApi`. Detail: `compile-ladder/rung-ast-hashes/REPORT.md` sections 4.2 to 4.4.

Now:

- F-232 **The syntax tree's node hashes start from their class names, not from the JVM's identity hashes.** Every generated node's hash starts from the hash of its class's name: makeAST's post-processing of ASTGen's output writes that start, and so do the in-repo generators (`build.xml`). A field whose type holds an `Option` is hashed by `NodeHash.of` (`nodes_util/NodeHash.java`), since the PLT `Option` classes hash by identity. So hash maps and sets of nodes that hold neither kind of value below iterate in one order whatever code asked for an identity hash before, and so do the apis that `StaticChecker.checkApis` takes in turn. Two kinds of value still hash through identity hashes, and so do the nodes that hold them. An inference variable's id is a bare `Object` (`NodeFactory`), but no output of the count stage moves through its hash. Walk's `_WrappedFValue` hashes its `FValue` by walk's own hash, which can be an identity hash (R-430, walk's ambiguity message order). `DeclaredFunction`s, entries of the checker's index and not nodes, also hash by identity, but no choice of `ApiTypeExtractor` depends on their order (F-370), and no choice among a call's declarations does (F-408), nor the code generator's choice among a bridge's candidates, which takes them by place (`compiler_tests/BridgeTieByPlaceCompiled`); the order in which it writes a class's methods and a dispatch method's tests between excluding arms still follows the identity hashes (F-354, R-996). Gated by `NodeHashJUTest`, and `ApiTypeExtractor`'s choice by `OmittedReturnTypeFromApi`. Detail: `compile-ladder/rung-ast-hashes/REPORT.md` sections 4.2 to 4.4.

History blocks of the range:

- Written by the gather: 2026-12-09 21:49Z · rewritten · from `explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-996: a bridge's candidates in their declarations' places (`d06e4710e5`)" · by climb batch 39c gather: rung D's record, the bridge's tie by place (cites [S11])

## F-240, changed

- Size: at the base 710 characters; at the landing 732 characters; now 732 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 80 s and its distance stage 149 s at the last landed gate, climb batch 39b's.** The count table records no seconds, so its time is read from the file times of the gate's log. The distance table's `#seconds` row gives 149 s, 99 s of them for `FortressLibrary`. The distance stage started at a load of 0.33, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load. Source: the file times of the gate's log, and `compile-ladder/climb-batch-39b/gate/distance.txt`. Detail: `reviews/batch-16-review.md`, section 2, for the load.

Now:

- F-240 **The checker's count stage takes about 75 s and its distance stage 132 s at the last landed gate, climb batch 39c's.** The count table records no seconds, so its time is read from the file times of the gate's log. The distance table's `#seconds` row gives 132 s for its 14 components, 86 s of them for `FortressLibrary`. The distance stage started at a load of 0.25, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load. Source: the file times of the gate's log, and `compile-ladder/climb-batch-39c/gate/distance.txt`. Detail: `reviews/batch-16-review.md`, section 2, for the load.

History blocks of the range:

- Written by the commit stage: 2026-12-09 23:12Z · rewritten · by climb batch 39c commit stage: the count stage's seconds from the file times of the gate's log, checker-count/javac.txt 23:04:04 to checker-count/run.txt 23:05:21, 77 s (step 7's log written before the stage's start); the distance stage's from compile-ladder/climb-batch-39c/gate/distance.txt, line 1 (14 components), #seconds 132, FortressLibrary 86, #machine load at start 0.25; the batch number in the title and the path

## F-258, changed

- Size: at the base 2471 characters; at the landing 2774 characters; now 2774 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-258 **Walk and the compiled checker read exclusion between two declarations, one or both with static parameters, over the whole parameter type, by existential reduction.** A value of both declared domains has, at each position, one instance of each generic type that the two parameter types there are or extend, so those instances' static arguments are equal; the two domains exclude where these equalities cannot hold together, or where, at the instance they force, the parameter types at some position exclude. Walk: the Meet branches of `genericPairValid` and of `validOnDeclaredDomains`'s generic-beside-plain reading also ask `domainsExcludeTogether` (`interpreter/evaluator/values/OverloadedFunction.java`), which reads bounds where `mayBeEqual` and `meetParams` read them and reads no `where` clause, varargs or lists of different lengths; at the instance the equalities force, it reads two parameter types that still mention a static parameter apart only where they cannot meet at any instance of it: where one is an object type and the other a type that neither the object type nor any type it extends may be, or where two trait types are separated by an `excludes` clause; no `comprises` clause is read (`excludesAtMeet`). The checker: `OverloadingOracle.excludes` asks `TypeSchemaAnalyzer.emptyED` beside `subtypeED`: the existential reduction's first premise alone, its bounds not read; and `meetEmptyWithBounds`, which reads each static parameter at the top of the meet as its declared bounds (F-277). In the rung's measure on the interpreter's library, `emptyED` was never reached: `subtypeED` showed all 691 meets that the count stage tests empty. The two paths differ on two type parameters whose bounds exclude (R-786, a valid pair that the checker refuses); on such a pair one of whose declarations has a `where` clause, which walk refuses and the checker accepts (R-787); and on a pair that walk's parameter check reads apart and the checker refuses (R-788). Gated by `ProjectFortress/tests/GenericPairExcludesTogetherWalk`, `GenericPairForcedObjectApartWalk`, `ProjectFortress/compiler_tests/GenericPairExcludesTogether` and `GenericPairSharedSupertypeExclusion` (load, compile and dispatch), and `ProjectFortress/tests/GenericPairFreeArgumentWalk`, `GenericPairObjectSupertypeOverlapWalk` and `ProjectFortress/compiler_tests/XXXGenericPairFreeArgument` (refused). Detail: `compile-ladder/rung-existential-reduction/REPORT.md` sections 2, 5 and 7.

Now:

- F-258 **Walk and the compiled checker read exclusion between two declarations, one or both with static parameters, over the whole parameter type, by existential reduction.** A value of both declared domains has, at each position, one instance of each generic type that the two parameter types there are or extend, so those instances' static arguments are equal; the two domains exclude where these equalities cannot hold together, or where, at the instance they force, the parameter types at some position exclude. Walk: the Meet branches of `genericPairValid` and of `validOnDeclaredDomains`'s generic-beside-plain reading also ask `domainsExcludeTogether` (`interpreter/evaluator/values/OverloadedFunction.java`), which reads bounds where `mayBeEqual` and `meetParams` read them and reads no `where` clause, varargs or lists of different lengths; at the instance the equalities force, it reads two parameter types that still mention a static parameter apart only where they cannot meet at any instance of it: where one is an object type and the other a type that neither the object type nor any type it extends may be, or where two trait types are separated by an `excludes` clause; a `comprises` clause is read only for a static parameter of two or more bounds, where one bound's clause, without an ellipsis, lists only types each of which excludes the other type or another of the bounds (`excludesAtMeet`, `boundsMeetNoValue`; R-713's pair, `tests/OverloadTwoBoundsClosedTraitExclusionWalk`). The checker: `OverloadingOracle.excludes` asks `TypeSchemaAnalyzer.emptyED` beside `subtypeED`: the existential reduction's first premise alone, its bounds not read; and `meetEmptyWithBounds`, which reads each static parameter at the top of the meet as its declared bounds (F-277). In the rung's measure on the interpreter's library, `emptyED` was never reached: `subtypeED` showed all 691 meets that the count stage tests empty. The two paths agree on two type parameters whose bounds exclude, a valid pair that both load (`compiler_tests/ExclusionExcludingBoundsBox`). They differ on such a pair one of whose declarations has a `where` clause, which walk refuses and the checker accepts (R-787); and on a pair that walk's parameter check reads apart and the checker refuses (R-788). Gated by `ProjectFortress/tests/GenericPairExcludesTogetherWalk`, `GenericPairForcedObjectApartWalk`, `ProjectFortress/compiler_tests/GenericPairExcludesTogether` and `GenericPairSharedSupertypeExclusion` (load, compile and dispatch), and `ProjectFortress/tests/GenericPairFreeArgumentWalk`, `GenericPairObjectSupertypeOverlapWalk` and `ProjectFortress/compiler_tests/XXXGenericPairFreeArgument` (refused). Detail: `compile-ladder/rung-existential-reduction/REPORT.md` sections 2, 5 and 7.

History blocks of the range:

- Written by the gather: 2026-12-09 21:55Z · rewritten · from `explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md`, "1. What changed and why" · by climb batch 39c gather: rung O's record, R-786 fixed (cites [S3])
- Written by the merged-diff review: 2026-12-09 22:37Z · rewritten · from `explorations/compile-ladder/climb-batch-39c/RECORD.md`, "The merged-diff review's corrections" · by climb batch 39c merged-diff review: climb batch 39c rung V's R-713 fix reads a comprises clause in excludesAtMeet (boundsMeetNoValue) (cites [S4])

## F-274, changed

- Size: at the base 1388 characters; at the landing 1327 characters; now 1327 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-274 **Under walk, two declarations whose declared domains are equal are refused by the No Duplicates Rule, where one has static parameters of its own and the other has its own or none, whether or not the parameter-by-parameter check orders them.** The parameter check reads a type parameter as strictly below its bound. So it orders `h[\T extends Number\](x: T, y: T)` before `h(x: Number, y: Number)`, though their declared domains are equal. Walk compares the declared domains, each declaration's over all its own instances, and refuses the pair: "fails because their parameter lists have the same types" (F-257). A type parameter bounded by `Any` counts: walk refuses `g[\T\](a: T)` beside `g(a: Any)`, and so does the compiled checker (F-296). Limits: a declaration with its own `where` clause `T extends A` beside the same declaration without one, as beside `f[\U\](x: U)`, is refused as a duplicate too, though the clause puts its domain strictly inside the other's (R-1314). Gated by `tests/GenericBesideGenericSameDomain`, `GenericBesidePlainSameDomain`, `NoDuplicatesRuleWalk` and `NoDuplicatesRuleSizeWalk` (refused). Detail: `compile-ladder/rung-walk-generic-pairs/REPORT.md` sections 1 and 5; `compile-ladder/rung-existential-reduction/REPORT.md` section 5; the `where` clause, `compile-ladder/rung-walk-evaluator-where/SKEPTIC.md`, "4. My programs, old code against new".

Now:

- F-274 **Under walk, two declarations whose declared domains are equal are refused by the No Duplicates Rule, where one has static parameters of its own and the other has its own or none, whether or not the parameter-by-parameter check orders them.** The parameter check reads a type parameter as strictly below its bound. So it orders `h[\T extends Number\](x: T, y: T)` before `h(x: Number, y: Number)`, though their declared domains are equal. Walk compares the declared domains, each declaration's over all its own instances, and refuses the pair: "fails because their parameter lists have the same types" (F-257). A type parameter bounded by `Any` counts: walk refuses `g[\T\](a: T)` beside `g(a: Any)`, and so does the compiled checker (F-296). A declaration with its own `where` clause `T extends A` beside the same declaration without one lies strictly inside it and loads (`tests/GenericWhereBesideUnboundedWalk`). Gated by `tests/GenericBesideGenericSameDomain`, `GenericBesidePlainSameDomain`, `NoDuplicatesRuleWalk` and `NoDuplicatesRuleSizeWalk` (refused). Detail: `compile-ladder/rung-walk-generic-pairs/REPORT.md` sections 1 and 5; `compile-ladder/rung-existential-reduction/REPORT.md` section 5; the `where` clause, `compile-ladder/rung-walk-evaluator-where/SKEPTIC.md`, "4. My programs, old code against new".

History blocks of the range:

- Written by the gather: 2026-12-09 21:51Z · rewritten · from `explorations/compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row" · by climb batch 39c gather: rung V's record, R-1314 fixed (cites [S10])

Report sections that the entry cites: [S6] `compile-ladder/rung-walk-evaluator-where/SKEPTIC.md`, "4. My programs, old code against new".

## F-277, changed

- Size: at the base 2857 characters; at the landing 3132 characters; now 3132 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-277 **The compiled checker's overloading exclusion test reads the self type of an F-bounded trait and the declared bounds of the static parameters, and reads as empty a meet that makes a type parameter equal to a trait type that holds it.** It reads the `self` of a trait whose self type comes from its F-bound as `C[\X\] & X`, and each static parameter at the top of the two domains' meet as its declared bounds; every other rule of overloading keeps the plain signatures. It reads `self` in a trait whose `comprises` clause lists types as the trait met with the union of those types too, a batch's choice at a default, which the curator has not decided (F-225). For a functional method, the exclusion test reads a second arrow, made from the declaration's own parameters (`FunctionalMethod`'s `ast`), beside the plain one, only where those differ from `parameters()` (`scala_src/typechecker/OverloadingChecker.scala`, `exclusionArrows`), and the bounds are read in one more conjunct of the reduction's constraint, alone and never beside the parameter (`scala_src/types/TypeSchemaAnalyzer.scala`, `meetEmptyWithBounds`, a third way to be valid in `OverloadingOracle.excludes`). Where that bounds reading (`emptyWithBounds`) meets a disjunct that the unifier cannot solve, it reads the disjunct as having no instance if its equalities make an inference variable equal to a trait type that holds, in a static argument, a variable of the same class of the unifier, directly or through other such equalities (`forcesCycle`): no finite type is its own vector's element. So a generic operator between a type that extends a self-typed trait at itself and that type's element, either way round, is valid beside the trait's own operator, as `+[\T, nat n, nat m\](Matrix[\T,n,m\], T)` beside `AdditiveGroup`'s `+`. Walk loads the vector pairs' shape in a program's own component too, reading `self` so in its exclusion test (F-318). Limits: a variable at the top of an intersection or union does not count for the empty meet. `tint` stays refused, `Box[\Bottom\]` being an instance of both domains, where the pair is valid: no instance is `Bottom` (P-48, a type parameter never `Bottom`; `Papers/Variance/rules.tex:159`), so no value is a `Box` of a type below both bounds (R-786); R-713's pair is accepted and runs, valid by the reduction that reads the bounds, and walk's refusal at load is a defect, since walk and the checker must accept the same pairs (P-45; R-713). It builds P-157, the exclusion test that reads the self type and the bounds. Gated by `compiler_tests/Exclusion*`, `XXXExclusion*` and `OverloadTwoBoundsClosedTraitExclusion`, and `one_library_tests/SizedScalarExtensionChecked`. Detail: `compile-ladder/rung-self-type-exclusion/REPORT.md` sections 1, 2 and 4; the empty meet, `compile-ladder/rung-library-scalar-float/REPORT.md`, section 3.

Now:

- F-277 **The compiled checker's overloading exclusion test reads the self type of an F-bounded trait and the declared bounds of the static parameters, and reads as empty a meet that makes a type parameter equal to a trait type that holds it.** It reads the `self` of a trait whose self type comes from its F-bound as `C[\X\] & X`, and each static parameter at the top of the two domains' meet as its declared bounds; every other rule of overloading keeps the plain signatures. It reads `self` in a trait whose `comprises` clause lists types as the trait met with the union of those types too, a batch's choice at a default, which the curator has not decided (F-225). For a functional method, the exclusion test reads a second arrow, made from the declaration's own parameters (`FunctionalMethod`'s `ast`), beside the plain one, only where those differ from `parameters()` (`scala_src/typechecker/OverloadingChecker.scala`, `exclusionArrows`), and the bounds are read in one more conjunct of the reduction's constraint, alone and never beside the parameter (`scala_src/types/TypeSchemaAnalyzer.scala`, `meetEmptyWithBounds`, a third way to be valid in `OverloadingOracle.excludes`). Where that bounds reading (`emptyWithBounds`) meets a disjunct that the unifier cannot solve, it reads the disjunct as having no instance if its equalities make an inference variable equal to a trait type that holds, in a static argument, a variable of the same class of the unifier, directly or through other such equalities (`forcesCycle`): no finite type is its own vector's element. So a generic operator between a type that extends a self-typed trait at itself and that type's element, either way round, is valid beside the trait's own operator, as `+[\T, nat n, nat m\](Matrix[\T,n,m\], T)` beside `AdditiveGroup`'s `+`. Walk loads the vector pairs' shape in a program's own component too, reading `self` so in its exclusion test (F-318). Where the static parameter that the reduction makes of two has bounds that meet only at `Bottom`, the disjunct has no instance (`TypeSchemaAnalyzer.noInstance`), since no static argument is `Bottom` (P-48; `Papers/Variance/rules.tex:159`): so `tint[\T extends Red\](x: Box[\T\])` beside `tint[\U extends Blue\](x: Box[\U\])`, for objects `Red`, `Blue` and `Box`, is valid, and both paths load it (`compiler_tests/ExclusionExcludingBoundsBox`). R-713's pair is accepted and runs, valid by the reduction that reads the bounds, and walk loads and runs it too. Limits: a variable at the top of an intersection or union does not count for the empty meet; bounds that meet at an object stay overlapping (`compiler_tests/XXXExclusionBoundsMeetAtObject`); with both parameters named `T` the code generator stops (R-1212). It builds P-157, the exclusion test that reads the self type and the bounds. Gated by `compiler_tests/Exclusion*`, `XXXExclusion*` and `OverloadTwoBoundsClosedTraitExclusion`, and `one_library_tests/SizedScalarExtensionChecked`. Detail: `compile-ladder/rung-self-type-exclusion/REPORT.md` sections 1, 2 and 4; the empty meet, `compile-ladder/rung-library-scalar-float/REPORT.md`, section 3.

History blocks of the range:

- Written by the gather: 2026-12-09 21:51Z · rewritten · from `explorations/compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row" · by climb batch 39c gather: rung V's record, R-713 fixed (cites [S10])
- Written by the gather: 2026-12-09 21:55Z · rewritten · from `explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md`, "1. What changed and why" · by climb batch 39c gather: rung O's record, R-786 fixed (cites [S3])

## F-318, changed

- Size: at the base 1842 characters; at the landing 2044 characters; now 2044 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-318 **Under walk, the load check reads an own generic beside a functional method of a generic trait on their declared domains, as two own generics.** It builds P-157 and P-152. Where the parameter-by-parameter check refuses an own generic function beside a functional method of a generic trait that declares no static parameters of its own, walk reads the pair as two own generics (`genericPairValid`), the trait's static parameters standing for the method's own. In `domainsExcludeTogether`'s meet, the self parameter of a trait self-typed directly (its parameter `X` bounded by the trait at `X`, no `comprises` clause or one that lists only `...`) is read as `C[\X\] & X`: it excludes a type where the trait's instance or `X` does (`interpreter/evaluator/values/OverloadedFunction.java`, `validOnDeclaredDomains`, `traitMethodPairValid`, `selfTypeParameter`). So a program's generic operators between an array of a number type and a number, beside a self-typed additive group's own, load and run as on the compiled path. A trait self-typed through another self-typed trait, and a method with static parameters of its own, are not read so and keep the refusal (R-999, R-1221). Walk applies no extender rule of P-146, so an object that extends a self-typed trait at a type it is not a subtype of loads and runs one of two fitting declarations (R-893); the checker refuses a generic function more specific than such a method that walk loads (R-894, where which path is right is open). Gated by `tests/ExclusionVectorScalarWalk`, `ExclusionArrayScalarLibraryShapeWalk`, `GenericBesideTraitMethodInsideWalk` and `GenericInsideTraitMethodWalk` (load and dispatch), and the refusals `ExclusionVectorScalarOverlapWalk` and `GenericInsideTraitMethodReturnRuleWalk`. Detail: `compile-ladder/rung-walk-vector-scalar/REPORT.md` sections 1, 2 and 4.

Now:

- F-318 **Under walk, the load check reads an own generic beside a functional method of a generic trait on their declared domains, as two own generics.** It builds P-157 and P-152. Where the parameter-by-parameter check refuses an own generic function beside a functional method of a generic trait that declares no static parameters of its own, walk reads the pair as two own generics (`genericPairValid`), the trait's static parameters standing for the method's own. In `domainsExcludeTogether`'s meet, the self parameter of a trait self-typed directly (its parameter `X` bounded by the trait at `X`, no `comprises` clause or one that lists only `...`) is read as `C[\X\] & X`: it excludes a type where the trait's instance or `X` does (`interpreter/evaluator/values/OverloadedFunction.java`, `validOnDeclaredDomains`, `traitMethodPairValid`, `selfTypeParameter`). So a program's generic operators between an array of a number type and a number, beside a self-typed additive group's own, load and run as on the compiled path. A trait self-typed through another self-typed trait, and a method with static parameters of its own, are not read so and keep the refusal (R-999, R-1221). Walk applies no extender rule of P-146, so an object that extends a self-typed trait at a type it is not a subtype of loads and runs one of two fitting declarations (R-893); walk and the checker both refuse a top-level generic function more specific than such a method, a static error by `Specification/basic/overloading.tex`, "Principles of Overloading"; a plain one beside a functional method, and a generic one beside a method of a trait without static parameters, still load under walk (R-1385). Gated by `tests/ExclusionVectorScalarWalk`, `ExclusionArrayScalarLibraryShapeWalk`, and `GenericBesideTraitMethodInsideWalk` (load and dispatch), and the refusals `ExclusionVectorScalarOverlapWalk`, `GenericInsideTraitMethodReturnRuleWalk` and `GenericInsideTraitMethodRefusedWalk`. Detail: `compile-ladder/rung-walk-vector-scalar/REPORT.md` sections 1, 2 and 4.

History blocks of the range:

- Written by the gather: 2026-12-09 21:51Z · rewritten · from `explorations/compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row" · by climb batch 39c gather: rung V's record, R-894 fixed (cites [S10])

Report sections that the entry cites: [S12] `Specification/basic/overloading.tex`, "Principles of Overloading".

## F-328, changed

- Size: at the base 858 characters; at the landing 903 characters; now 903 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-328 **Walk answers the compiled helpers `stringOps.typeName` and `equality.sEquiv` with its own operations.** The one library binds `Object.ilkName` to `stringOps.typeName` and `SEQV` over `Any` to `equality.sEquiv`, in P-58's form. Walk's loader maps the two names, before it looks for a helper, to `ObjectPrims$ClassName` and `AnyPrim$SEquiv` by its table `OWN_OPERATIONS` (`interpreter/glue/NativeApp.java`), which holds `runtime`'s six names too (F-335), so it never loads the two helpers. Walk's ilk gives `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64`, objects of those names (F-379), their own names, and a string object its own name, though walk instantiates a generic at its trait (F-344). Tests: `tests/AnyNativesIntrinsicWalk`, `compiler_tests/AnyNativesIntrinsicCompiled`. Detail: `compile-ladder/rung-any-carrier/REPORT.md`, "What changed and why".

Now:

- F-328 **Walk answers the compiled helpers `stringOps.typeName` and `equality.sEquiv` with its own operations.** The one library binds `Object.ilkName` to `stringOps.typeName` and `SEQV` over `Any` to `equality.sEquiv`, in P-58's form. Walk's loader maps the two names, before it looks for a helper, to `ObjectPrims$ClassName` and `AnyPrim$SEquiv` by its table `OWN_OPERATIONS` (`interpreter/glue/NativeApp.java`), which holds `runtime`'s six names too (F-335), so it never loads the two helpers. Walk's ilk gives `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64`, objects of those names (F-379), their own names, and a string object and a `Ratio` the traits that they stand for, `String` and `QQ`, at which walk also instantiates a generic (F-344). Tests: `tests/AnyNativesIntrinsicWalk`, `compiler_tests/AnyNativesIntrinsicCompiled`. Detail: `compile-ladder/rung-any-carrier/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the merged-diff review: 2026-12-09 22:37Z · rewritten · from `explorations/compile-ladder/climb-batch-39c/RECORD.md`, "The merged-diff review's corrections" · by climb batch 39c merged-diff review: climb batch 39c rung V's items 466 and 469: walk's ilk of a string object and a Ratio (cites [S4])

Report sections that the entry cites: [S13] `compile-ladder/rung-any-carrier/REPORT.md`, "What changed and why".

## F-344, changed

- Size: at the base 910 characters; at the landing 1307 characters; now 1307 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-344 **Under walk, a value of the four string objects is read at its trait `String` where walk infers a static argument.** The four are `FlatString`, `CatString`, `EmptyString` and `SubString`, and the reading holds also inside tuple types. So `Cell("s")` is a `Cell[\String\]`. Walk's type text prints each of the four by its trait too, but the ilk still names a string object by its own name, `FlatString`. Walk recognizes each of the four by the component that declares it (`interpreter/evaluator/types/LanguageTypes.java`), at `EvaluatorBase`'s three reads and in `FTraitOrObject.toString`. A number needs no such reading: `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` are objects of their own names (F-379), so `Cell(3)` is a `Cell[\ZZ32\]` and `<|1, 2, 3|>` an `ArrayList[\ZZ32\]`. Test: `tests/LanguageTypeInstancesWalk`. Detail: `compile-ladder/rung-walk-language-types/REPORT.md`, "What changed and why".

Now:

- F-344 **Under walk, a value of the four string objects is read at its trait `String`, and a value of `Ratio` at `QQ`, where walk infers a static argument.** The four are `FlatString`, `CatString`, `EmptyString` and `SubString`, and the reading holds also inside tuple types. So `Cell("s")` is a `Cell[\String\]` and `Cell(q)` for `q: QQ` a `Cell[\QQ\]`. Walk's type text and its ilk name each of the five by its trait too: `"Hello".ilkName` is `String` (`interpreter/glue/prim/ObjectPrims.java`, `ilk`; `tests/StringIlkWalk`, `tests/RatioReadAtQQWalk`), so a program tells the pieces of a string apart by a `typecase`; the compiled path under the one library still names the objects (R-1388). Walk recognizes each of the five by the component that declares it (`interpreter/evaluator/types/LanguageTypes.java`), at `EvaluatorBase`'s three reads and in `FTraitOrObject.toString`. No other number needs such a reading: `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` are objects of their own names (F-379), so `Cell(3)` is a `Cell[\ZZ32\]` and `<|1, 2, 3|>` an `ArrayList[\ZZ32\]`. Test: `tests/LanguageTypeInstancesWalk`. Detail: `compile-ladder/rung-walk-language-types/REPORT.md`, "What changed and why"; `Ratio` and the ilk, `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row".

History blocks of the range:

- Written by the merged-diff review: 2026-12-09 22:37Z · rewritten · from `explorations/compile-ladder/climb-batch-39c/RECORD.md`, "The merged-diff review's corrections" · by climb batch 39c merged-diff review: climb batch 39c rung V's items 466 and 469: walk's ilk and inference read Ratio at QQ and name the string objects by String (cites [S4])

Report sections that the entry cites: [S14] `compile-ladder/rung-walk-language-types/REPORT.md`, "What changed and why"; [S10] `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row".

## F-347, changed

- Size: at the base 1572 characters; at the landing 1866 characters; now 1866 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-347 **A place of a numeral as written, on the compiled path, is one value made before the program runs.** Where the fold of the place type's own numeral coercion ends in an `int`, `long`, `float` or `double`, the value is a JVM constant; else it is a static field `numeral$coercion$N` of the component's class, filled once in its static initializer by the coercion's method of the four numbers as `ZZ` values. A place whose type names a type parameter calls the method at each evaluation instead (R-957). The code generator folds the body of the place's type's coercion, the library's or a program's, over a fragment of constants, bound names, natives over the built-in types' representations and calls of functions and methods in the fragment (`compiler/codegen/NumeralCoercionFold.java`); the method, `coerce_T№natural` or `coerce_T№point`, is compiled once in the declaring component and called from any component, and a program type's minus on a negative constant runs once with it (`compiler/codegen/CodeGen.java`). A number of the four that the checker typed at a bounded number type converts in the method from the `ZZ` that holds it, and in the fold into the type's representation (F-407). The component's class is initialized in a root task before `run` (F-348). Tests: `compiler/desugarer/NumeralCoercionFoldJUTest`, `library_tests/NumeralFoldIntegers`, `NumeralFoldFloats`, `compiler_tests/NumeralAcrossComponent`, `NumeralMinusOnceCompiled`, `NumeralCoercionOnceCompiled`. Detail: `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why".

Now:

- F-347 **A place of a numeral as written, on the compiled path, is one value made before the program runs.** Where the fold of the place type's own numeral coercion ends in an `int`, `long`, `float` or `double`, the value is a JVM constant; else it is a static field `numeral$coercion$N` of the component's class, filled once in its static initializer by the coercion's method of the four numbers as `ZZ` values. A place whose type names a type parameter is a static field of the class that its code is in, which the class loader makes for each instance, filled once, at the place's first evaluation, by a synchronized method of that class (`compiler_tests/NumeralGenericPlaceCompiled`); a place in an interface would keep the call at each evaluation, and none is known. The code generator folds the body of the place's type's coercion, the library's or a program's, over a fragment of constants, bound names, natives over the built-in types' representations and calls of functions and methods in the fragment (`compiler/codegen/NumeralCoercionFold.java`); the method, `coerce_T№natural` or `coerce_T№point`, is compiled once in the declaring component and called from any component, and a program type's minus on a negative constant runs once with it (`compiler/codegen/CodeGen.java`). A number of the four that the checker typed at a bounded number type converts in the method from the `ZZ` that holds it, and in the fold into the type's representation (F-407). The component's class is initialized in a root task before `run` (F-348). Tests: `compiler/desugarer/NumeralCoercionFoldJUTest`, `library_tests/NumeralFoldIntegers`, `NumeralFoldFloats`, `compiler_tests/NumeralAcrossComponent`, `NumeralMinusOnceCompiled`, `NumeralCoercionOnceCompiled`, `NumeralGenericPlaceCompiled`. Detail: `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-09 21:49Z · rewritten · from `explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)" · by climb batch 39c gather: rung D's record, R-957 fixed (cites [S15])

Report sections that the entry cites: [S16] `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why".

## F-349, changed

- Size: at the base 2068 characters; at the landing 1941 characters; now 1941 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-349 **Walk chooses among declarations applicable with coercion by specificity read through other applicable declarations, where none wins directly.** It compares the declarations' instances at the call, not the parameter types that they declare, which its choice without coercion compares (`moreSpecificDeclaration`). Where no declaration is generic and the relation has no cycle, that is the specification's choice, the declaration than which no other is more specific (`Specification/basic/conversions-coercions.tex`, "Coercion Resolution"). So a call with three declarations in a chain of coercions runs the most specific one, the head of the chain, as the compiled path does, with no 'Ambiguous coercion' (a probe, no test), and a float numeral to the left of an `RR32` operand runs `RR32`'s operator. Walk's rule for a numeral at a call runs before it: the declaration that fits the numeral at its default, or one strictly below it that the numeral's own coercion reaches (F-366). A generic declaration whose instance at the call equals the parameter types of a declaration whose declared parameter types lie strictly inside its own ties with that declaration, 'Ambiguous coercion', where the specification (`conversions-coercions.tex:540-543`) and P-46 run the inner one: as the library's sized `MAX` beside a program's own `MAX[\nat r, nat c\](x: RR64, a: Matrix[\RR64,r,c\])` at `0 MAX m`. It is an open defect, written as a draft row in `compile-ladder/plan-39/probes/c5-max/REPORT.md`, "8. Defects". Source: `interpreter/evaluator/values/OverloadedFunction.java`, `bestMatchWithCoercion`, which falls to `mostSpecificThroughOthers` before 'Ambiguous coercion', read in the code. Test: `tests/NumeralLeftOfRR32Walk`. The tie is observed in runs at `ed7fe1a9a3` and at code equal to `690f0eaa69` (`compile-ladder/plan-39/probes/c5-max/CoercedTieBox.fss`), with no test. Detail: `compile-ladder/rung-numeral-leftovers/REPORT.md`, "1. What changed and why"; the tie, `compile-ladder/plan-39/probes/c5-max/REPORT.md`, "3. Why walk calls the choice ambiguous".

Now:

- F-349 **Walk chooses among declarations applicable with coercion by specificity read through other applicable declarations, where none wins directly.** It compares the declarations' instances at the call, except that where one of two is an own generic and exactly one declared domain lies inside the other, the inner one is the more specific, as in its choice without coercion (`moreSpecificDeclaration`; `coercedMoreSpecific`, F-462). Where no declaration is generic and the relation has no cycle, that is the specification's choice, the declaration than which no other is more specific (`Specification/basic/conversions-coercions.tex`, "Coercion Resolution"). So a call with three declarations in a chain of coercions runs the most specific one, the head of the chain, as the compiled path does, with no 'Ambiguous coercion' (a probe, no test), and a float numeral to the left of an `RR32` operand runs `RR32`'s operator. Walk's rule for a numeral at a call runs before it: the declaration that fits the numeral at its default, or one strictly below it that the numeral's own coercion reaches (F-366). So a declaration whose declared parameter types lie strictly inside a generic one's runs where the generic one's instance at the call has the same parameter types, as the specification (`conversions-coercions.tex:540-543`) and P-46 ask: `pick(i, b)` for `i: ZZ32` and `b: Box[\RR64\]` runs `pick(x: RR64, b: Box[\RR64\])` beside `pick[\T extends Number\](x: T, b: Box[\T\])`. Source: `interpreter/evaluator/values/OverloadedFunction.java`, `bestMatchWithCoercion`, which falls to `mostSpecificThroughOthers` before 'Ambiguous coercion', read in the code. Test: `tests/NumeralLeftOfRR32Walk`. The generic case: `tests/CoercedTieGenericInstanceWalk`. Detail: `compile-ladder/rung-numeral-leftovers/REPORT.md`, "1. What changed and why"; the tie, `compile-ladder/plan-39/probes/c5-max/REPORT.md`, "3. Why walk calls the choice ambiguous".

History blocks of the range:

- Written by the merged-diff review: 2026-12-09 22:37Z · rewritten · from `explorations/compile-ladder/climb-batch-39c/RECORD.md`, "The merged-diff review's corrections" · by climb batch 39c merged-diff review: climb batch 39c rung V's R-1359 fix: the coercion tie at a generic instance is closed (cites [S4])

Report sections that the entry cites: [S17] `Specification/basic/conversions-coercions.tex`, "Coercion Resolution"; [S18] `compile-ladder/rung-numeral-leftovers/REPORT.md`, "1. What changed and why"; [S19] `compile-ladder/plan-39/probes/c5-max/REPORT.md`, "3. Why walk calls the choice ambiguous".

## F-354, changed

- Size: at the base 960 characters; at the landing 1321 characters; now 1321 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-354 **A comparison of jars cannot show that a change of the compiler left the compiled code as it was.** Two compiles of one source by different builds need not give the same bytes: the order in which the code generator writes a class's methods and a dispatch method's tests follows the JVM's identity hashes (R-996). Two cold compiles by one build gave equal classes for `832f7d0d91`'s code, since the default identity hash is the same sequence in each run. With probe Y's patch applied to that code, two compiles of `CompilerBuiltin` by one build differed in 16 of 312 classes. So the tests, not the bytes, show that a change of the compiler left the prelude undisturbed, and a result that depends on the order can come and go between builds. Measured once, on `832f7d0d91`'s code and probe Y's patch of it. Detail: `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler".

Now:

- F-354 **A comparison of jars cannot show that a change of the compiler left the compiled code as it was.** Two compiles of one source by different builds need not give the same bytes: the order in which the code generator writes a class's methods and a dispatch method's tests follows the JVM's identity hashes (R-996). Two cold compiles by one build gave equal classes for `832f7d0d91`'s code, since the default identity hash is the same sequence in each run. With probe Y's patch applied to that code, two compiles of `CompilerBuiltin` by one build differed in 16 of 312 classes. On `d06e4710e5`, two cold compiles of `CompilerBuiltin` by one build, one under `-XX:hashCode=0`, differ in 17 of 241 classes, 16 in a dispatch method's order of tests between excluding arms and 1 in its methods' order. So the tests, not the bytes, show that a change of the compiler left the prelude undisturbed, and a result that depends on the order can come and go between builds. Measured on `832f7d0d91`'s code and probe Y's patch of it, and on `d06e4710e5` (`compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-996: a bridge's candidates in their declarations' places"). Detail: `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler".

History blocks of the range:

- Written by the gather: 2026-12-09 21:49Z · rewritten · from `explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-996: a bridge's candidates in their declarations' places (`d06e4710e5`)" · by climb batch 39c gather: rung D's record, R-996's numbers on its code (cites [S11])

Report sections that the entry cites: [S20] `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-996: a bridge's candidates in their declarations' places"; [S21] `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler".

## F-358, changed

- Size: at the base 1605 characters; at the landing 1718 characters; now 1718 characters, over 600.
- Section now: "Execution model".

At the base:

- F-358 **A compiled loop over two `Array1` of 1,000 `RR64` against the one library, in a scratch tree, ran about 45 times faster than under walk and of the order of 100 times slower than the same loop in Java.** Boxing explains 6 to 7 of that factor: Java models of the boxes put boxing at 6 to 7 times on a dot or matrix product (F-11). The scratch tree switched the compiled path onto the one library by hand, before `main` had its selector. The loop is `s += a[i] b[i]`, 5 million iterations in the program's own `seq` loop: 1.4 s compiled as a process and 39.8 s under walk, about 0.8 s and 36 s without a one-line program's time. The Java loop over `double[]` takes 7.5 ms in a cold JVM and 4.4 ms warm. Each is one run; the Fortress and the Java ran in different sessions at different loads, the JIT's warm-up is inside the compiled 0.8 s, and the verifier was off. It is an order of magnitude and no more. The rest has no measured share: the read through the store's wrapper with its checks and its `cast`, the range's closure for each iteration, and the transaction check (R-641) and the box on the accumulator (F-12, the same costs in a scalar loop). It says nothing about microGPT's kernels: no matrix, no library reduction and no parallel loop ran. A loop of this shape, over 1,000 elements, runs on `main`, untimed (`one_library_tests/OneLibraryDot.test`). Detail: `compile-ladder/plan-31/probes/switch-rehearsal.md`, "5. One timing"; `reviews/plan-review-2026-11-10.md`, "7.3 What the first compiled timing says, and what it cannot say"; `java-baseline/REPORT.md`, "7. The rehearsal's loop".

Now:

- F-358 **A compiled loop over two `Array1` of 1,000 `RR64` against the one library, in a scratch tree, ran about 45 times faster than under walk and of the order of 100 times slower than the same loop in Java.** Boxing explains 6 to 7 of that factor: Java models of the boxes put boxing at 6 to 7 times on a dot or matrix product (F-11). The scratch tree switched the compiled path onto the one library by hand, before `main` had its selector. The loop is `s += a[i] b[i]`, 5 million iterations in the program's own `seq` loop: 1.4 s compiled as a process and 39.8 s under walk, about 0.8 s and 36 s without a one-line program's time. The Java loop over `double[]` takes 7.5 ms in a cold JVM and 4.4 ms warm. Each is one run; the Fortress and the Java ran in different sessions at different loads, the JIT's warm-up is inside the compiled 0.8 s, and the verifier was off. It is an order of magnitude and no more. The rest has no measured share: the read through the store's wrapper with its checks and its `cast`, the range's closure for each iteration, and the transaction check (the check that a captured local or a `var` field keeps, by the atomicity rule's repair, review-queue items 504 and 510) and the box on the accumulator (F-12, the same costs in a scalar loop). It says nothing about microGPT's kernels: no matrix, no library reduction and no parallel loop ran. A loop of this shape, over 1,000 elements, runs on `main`, untimed (`one_library_tests/OneLibraryDot.test`). Detail: `compile-ladder/plan-31/probes/switch-rehearsal.md`, "5. One timing"; `reviews/plan-review-2026-11-10.md`, "7.3 What the first compiled timing says, and what it cannot say"; `java-baseline/REPORT.md`, "7. The rehearsal's loop".

History blocks of the range:

- Written by the gather: 2026-12-09 21:49Z · rewritten · from `explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-641: no transaction check at a mutable local that nothing captures (`680dbcd2ae`)" · by climb batch 39c gather: rung D's record: R-641 closed; the check that a captured local keeps (cites [S1])

Report sections that the entry cites: [S22] `compile-ladder/plan-31/probes/switch-rehearsal.md`, "5. One timing"; [S23] `reviews/plan-review-2026-11-10.md`, "7.3 What the first compiled timing says, and what it cannot say"; [S24] `java-baseline/REPORT.md`, "7. The rehearsal's loop".

## F-372, changed

- Size: at the base 2170 characters; at the landing 2396 characters; now 2396 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-372 **The code generator writes each inherited method once into a trait's or an object's class, from the lowest type that declares it, with a forwarder to a body that an imported api's trait holds.** For the class of a trait or an object, the code generator leaves out each declaration whose method a type strictly below the declaring type declares again at the same parameter types, self apart. A dispatch method's gathering still compares declarations as schemas over each trait's own bounds, not at the instance. So the choice is a relation between two declarations, not the order of the gathered methods, and the library's shape of P-47, `MAX` in `StandardMinMax`, `StandardTotalOrder` and a type below, loads. A method that an imported api's trait declares without `abstract` counts as a body in that trait's class, so a trait that is not first in an extends clause gives its body, plain, generic and functional methods alike. The api's body follows the export check, which refuses a component whose method lacks a body where the api's method is not `abstract` (R-770), so such an api method always has its body (forks M1 and M2 of `coordinator/CLIMB-BATCH-31.md`, section 3; the report's decisions 1 and 3 say how each reading is built, `compile-ladder/rung-method-forwarders/REPORT.md`, "Decisions"). By the traits chapter's text (`Specification/basic/traits.tex:584-590`), an object that reaches one method along two paths, one through a trait that declares it again, inherits both declarations, and the lower one runs, being strictly more specific by its receiver; the code generator writes it, and the checker refuses that valid form where the traits are self-typed and generic (R-1037). A functional method with self not first is written once, not again beside the dispatch method of the same name, so such a class loads, and its dispatch method reads each argument at its own local (F-399). Tests: `compiler_tests/TraitOwnMethodBesideInheritedCompiled`, `ApiTraitMethodNotFirstCompiled`, `TraitMethodDiamondRedeclaredCompiled`, `FunctionalMethodMeetNarrowedSelfNotFirst`. Detail: `compile-ladder/rung-method-forwarders/REPORT.md`, "What changed and why".

Now:

- F-372 **The code generator writes each inherited method once into a trait's or an object's class, from the lowest type that declares it, with a forwarder to a body that an imported api's trait holds.** For the class of a trait or an object, the code generator leaves out each declaration whose method a type strictly below the declaring type declares again at the same parameter types, self apart. A dispatch method's gathering still compares declarations as schemas over each trait's own bounds, not at the instance. So the choice is a relation between two declarations, not the order of the gathered methods, and the library's shape of P-47, `MAX` in `StandardMinMax`, `StandardTotalOrder` and a type below, loads. A method that an imported api's trait declares without `abstract` counts as a body in that trait's class, so a trait that is not first in an extends clause gives its body, plain, generic and functional methods alike. The api's body follows the export check, which refuses a component whose method lacks a body where the api's method is not `abstract` (R-770), so such an api method always has its body (forks M1 and M2 of `coordinator/CLIMB-BATCH-31.md`, section 3; the report's decisions 1 and 3 say how each reading is built, `compile-ladder/rung-method-forwarders/REPORT.md`, "Decisions"). By the traits chapter's text (`Specification/basic/traits.tex:584-590`), an object that reaches one method along two paths, one through a trait that declares it again, inherits both declarations, and the lower one runs, being strictly more specific by its receiver; the code generator writes it, and the checker accepts it, also where the traits are self-typed and generic, the lower declaration being more specific by its plain receiver (`OverloadingChecker.lowerByReceiver`); elsewhere the checker orders a self-typed trait's dotted method by its self type (R-1391). A functional method with self not first is written once, not again beside the dispatch method of the same name, so such a class loads, and its dispatch method reads each argument at its own local (F-399). Tests: `compiler_tests/TraitOwnMethodBesideInheritedCompiled`, `ApiTraitMethodNotFirstCompiled`, `TraitMethodDiamondRedeclaredCompiled`, `TraitMethodDiamondRedeclaredGenericCompiled`, `FunctionalMethodMeetNarrowedSelfNotFirst`. Detail: `compile-ladder/rung-method-forwarders/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-09 21:55Z · rewritten · from `explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md`, "1. What changed and why" · by climb batch 39c gather: rung O's record, R-1037 fixed; R-1391 filed (cites [S3])

Report sections that the entry cites: [S25] `compile-ladder/rung-method-forwarders/REPORT.md`, "Decisions"; [S26] `compile-ladder/rung-method-forwarders/REPORT.md`, "What changed and why".

## F-374, changed

- Size: at the base 1587 characters; at the landing 1700 characters; now 1700 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-374 **A compiled object's `var` field lives in a cell that the object holds.** On the compiled path a `var` value parameter or `var` field of an object is a `MutableFValue` cell in a `public final` JVM field, made by the constructor; each read and write checks `BaseTask.inATransaction()` and goes through the transaction or the cell, by the code of a top-level `var`, and a loop body or a function expression in the object's method captures the cell. The cell follows the `atomic` chapter: a block is atomic "with respect to any action performed by any thread which is dynamically outside" (`Specification/basic/expressions/atomic.tex:38-41`), so a `var` field must be tracked, and the cell shares the top-level `var`'s code (choice A1 of `coordinator/CLIMB-BATCH-31.md`, "Forks the batch takes"). So an `atomic` block tracks a `var` field, and every access of one pays the transaction check, outside `atomic` too (R-641). A field without `var` holds its value and has no check. So a change of the transaction's variable code reaches fields with no second edit, and a new kind of nested context must capture a var field's cell as it does a top-level `var`'s. A `value` object with a `var` field, which the specification forbids and nothing refuses, is not strictly equivalent to another built alike: `V(1) === V(1)` is `false` (R-112, with its cause and the library's one such object). Tests: `compiler_tests/AtomicFieldCompiled`, `VarFieldCapturedCompiled`, `AtomicExprCompiled`. Detail: `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why" and "The bytecode".

Now:

- F-374 **A compiled object's `var` field lives in a cell that the object holds.** On the compiled path a `var` value parameter or `var` field of an object is a `MutableFValue` cell in a `public final` JVM field, made by the constructor; each read and write checks `BaseTask.inATransaction()` and goes through the transaction or the cell, by the code of a top-level `var`, and a loop body or a function expression in the object's method captures the cell. The cell follows the `atomic` chapter: a block is atomic "with respect to any action performed by any thread which is dynamically outside" (`Specification/basic/expressions/atomic.tex:38-41`), so a `var` field must be tracked, and the cell shares the top-level `var`'s code (choice A1 of `coordinator/CLIMB-BATCH-31.md`, "Forks the batch takes"). So an `atomic` block tracks a `var` field, and every access of one pays the transaction check, outside `atomic` too (the check that a captured local or a `var` field keeps, by the atomicity rule's repair, review-queue items 504 and 510). A field without `var` holds its value and has no check. So a change of the transaction's variable code reaches fields with no second edit, and a new kind of nested context must capture a var field's cell as it does a top-level `var`'s. A `value` object with a `var` field, which the specification forbids and nothing refuses, is not strictly equivalent to another built alike: `V(1) === V(1)` is `false` (R-112, with its cause and the library's one such object). Tests: `compiler_tests/AtomicFieldCompiled`, `VarFieldCapturedCompiled`, `AtomicExprCompiled`. Detail: `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why" and "The bytecode".

History blocks of the range:

- Written by the gather: 2026-12-09 21:49Z · rewritten · from `explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-641: no transaction check at a mutable local that nothing captures (`680dbcd2ae`)" · by climb batch 39c gather: rung D's record: R-641 closed; the check that a var field keeps (cites [S1])

Report sections that the entry cites: [S27] `coordinator/CLIMB-BATCH-31.md`, "Forks the batch takes"; [S28] `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why".

## F-401, changed

- Size: at the base 1583 characters; at the landing 1668 characters; now 1668 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-401 **An exit out of an `atomic` block commits the block's transaction and keeps its writes, on both paths.** Compiled, the block's handler `BaseTask.leaveTransaction` commits on a `LabelExit` as `endTransaction` does at a normal end; walk's `FortressTaskRunner.doItOnce` commits on a `LabelException` as at a normal end. A commit that fails runs the block again, as at a normal end, and an exception other than an exit still discards the writes. A nested block's commit hands its writes to the outer one, whose commit on the same exit stores them. Neither path tells an exit to an enclosing label from one to a label block that has completed, so such a late exit also commits the atomic blocks it passes (R-1041, the exit after its label block has completed). Under walk a `tryatomic` block that no `atomic` block encloses runs the same `doItOnce`, and passes an exit and a Fortress exception out as they are, so the exit reaches its label with the writes kept and a `catch` around it takes the exception with the writes discarded (walk's `tryatomic` case in `interpreter/evaluator/Evaluator.java`). So a program may exit out of an atomic block (`Specification/basic/expressions/atomic.tex`, "Atomic Expressions"). Tests: `tests/ExitOutOfAtomicWalk.fss`, `compiler_tests/ExitOutOfAtomicCompiled`, `tests/ExitOutOfTryAtomicWalk.fss`, `tests/ThrowOutOfTryAtomicWalk.fss`. Detail: `compile-ladder/rung-exit-out-of-atomic/REPORT.md`, "What changed and why" and "The tests: failing on the base, passing after". For `tryatomic`: `compile-ladder/rung-walk-tryatomic-rethrow/REPORT.md`.

Now:

- F-401 **An exit out of an `atomic` block commits the block's transaction and keeps its writes, on both paths.** Compiled, the block's handler `BaseTask.leaveTransaction` commits on a `LabelExit` as `endTransaction` does at a normal end; walk's `FortressTaskRunner.doItOnce` commits on a `LabelException` as at a normal end. A commit that fails runs the block again, as at a normal end, and an exception other than an exit still discards the writes. A nested block's commit hands its writes to the outer one, whose commit on the same exit stores them. Neither path tells an exit to an enclosing label from one to a label block that has completed, so such a late exit also commits the atomic blocks it passes (R-1041, the exit after its label block has completed). Under walk every `tryatomic` block runs the same `doItOnce`, inside an `atomic` block as a nested transaction, and passes an exit and a Fortress exception out as they are, so the exit reaches its label with the writes kept and a `catch` around it takes the exception with the writes discarded; a nested block that a writer aborted before its exception runs again (`Evaluator.forTryAtomicExpr`, `BaseTask.giveUpTransaction`). So a program may exit out of an atomic block (`Specification/basic/expressions/atomic.tex`, "Atomic Expressions"). Tests: `tests/ExitOutOfAtomicWalk.fss`, `compiler_tests/ExitOutOfAtomicCompiled`, `tests/ExitOutOfTryAtomicWalk.fss`, `tests/ThrowOutOfTryAtomicWalk.fss`. Detail: `compile-ladder/rung-exit-out-of-atomic/REPORT.md`, "What changed and why" and "The tests: failing on the base, passing after". For `tryatomic`: `compile-ladder/rung-walk-tryatomic-rethrow/REPORT.md`.

History blocks of the range:

- Written by the gather: 2026-12-09 21:56Z · rewritten · from `explorations/compile-ladder/rung-walk-transactions/REPORT.md`, "What changed and why" · by climb batch 39c gather: rung T's record, R-952 fixed: tryatomic inside atomic a nested transaction (cites [S29])

Report sections that the entry cites: [S30] `Specification/basic/expressions/atomic.tex`, "Atomic Expressions"; [S31] `compile-ladder/rung-exit-out-of-atomic/REPORT.md`, "What changed and why".

## F-433, changed

- Size: at the base 2246 characters; at the landing 2265 characters; now 2265 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-433 **A call that writes static arguments reaches only the declarations of its name whose static parameters take those arguments, in number and kinds.** So a plain declaration of the name is no candidate for it. The compiled checker types such a call so, of a function and of a dotted method (`scala_src/typechecker/impls/Functionals.scala`, its filter of the overloadings at written static arguments), and walk runs a top-level and a dotted call so (`interpreter/evaluator/values/OverloadedFunction.java`, its factory of instances; `DottedMethodApplication.genericOverloadsAt`; `tests/DottedStaticArgsPlainBesideGenericWalk.fss`): beside `f(x: ZZ32): String` and `f[\T\](x: T)`, `f[\ZZ32\](n)` is typed, and under walk run, at the generic instance. The overloading chapter assumes that the static arguments that a call writes have been substituted for the static parameters of the declarations that they instantiate (`Specification/basic/overloading.tex:149-151`), so a declaration without static parameters has no parameter for them to fill. Departures: the compiled run time runs the plain declaration, at a top-level and at a dotted call, where its checker typed the generic instance (R-1257; `compiler_tests/XXXStaticArgsPlainBesideGenericCompiled`, `XXXDottedStaticArgsPlainBesideGenericCompiled`); walk runs the plain functional method at a call of a functional method that writes static arguments (R-1290); and under walk a dotted call that writes a generic method's static argument does not read the declarations' bounds, so it can run a declaration whose bound the argument breaks (R-1358). Limits: run with one plain and one generic declaration at a type argument only; not with a `nat` argument, with generic declarations of several kinds beside a plain one, or under `FORTRESS_LIBRARY=one`. Evidence, observed in runs at `0920e46a3b`: compiled, `s: String = f[\ZZ32\](n)` beside `f[\T\](x: T): Any` is refused, 'Right-hand side has type Any', as is the same binding of `Ob.m[\ZZ32\](n)`; walk prints 'generic' at the top-level call; compiled, both forms print 'plain'; the specification read. Detail: `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)" and "4. The programs and their output".

Now:

- F-433 **A call that writes static arguments reaches only the declarations of its name whose static parameters take those arguments, in number and kinds.** So a plain declaration of the name is no candidate for it. The compiled checker types such a call so, of a function and of a dotted method (`scala_src/typechecker/impls/Functionals.scala`, its filter of the overloadings at written static arguments), and walk runs a top-level and a dotted call so (`interpreter/evaluator/values/OverloadedFunction.java`, its factory of instances; `DottedMethodApplication.genericOverloadsAt`; `tests/DottedStaticArgsPlainBesideGenericWalk.fss`): beside `f(x: ZZ32): String` and `f[\T\](x: T)`, `f[\ZZ32\](n)` is typed, and under walk run, at the generic instance. The overloading chapter assumes that the static arguments that a call writes have been substituted for the static parameters of the declarations that they instantiate (`Specification/basic/overloading.tex:149-151`), so a declaration without static parameters has no parameter for them to fill. Departures: the compiled run time runs the plain declaration, at a top-level and at a dotted call, where its checker typed the generic instance (R-1257; `compiler_tests/XXXStaticArgsPlainBesideGenericCompiled`, `XXXDottedStaticArgsPlainBesideGenericCompiled`); walk runs the plain functional method at a call of a functional method that writes static arguments (R-1290); and a walk top-level call that writes a static argument does not read the declarations' bounds, so two generic declarations that differ only in their bounds are refused at the call as duplicates (R-1386). Limits: run with one plain and one generic declaration at a type argument only; not with a `nat` argument, with generic declarations of several kinds beside a plain one, or under `FORTRESS_LIBRARY=one`. Evidence, observed in runs at `0920e46a3b`: compiled, `s: String = f[\ZZ32\](n)` beside `f[\T\](x: T): Any` is refused, 'Right-hand side has type Any', as is the same binding of `Ob.m[\ZZ32\](n)`; walk prints 'generic' at the top-level call; compiled, both forms print 'plain'; the specification read. Detail: `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)" and "4. The programs and their output".

History blocks of the range:

- Written by the gather: 2026-12-09 21:51Z · rewritten · from `explorations/compile-ladder/rung-walk-overloading-names/REPORT.md`, "4. R-1358's trace" · by climb batch 39c gather: rung V's record, R-1358 fixed; R-1386 filed (cites [S32])

Report sections that the entry cites: [S33] `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, "2. L.worker.1 (R-744)".

## F-443, changed

- Size: at the base 2853 characters; at the landing 2625 characters; now 2625 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-443 **Against the one library, a program on the compiled path can die at run time, give another value, or be refused by the checker, where walk runs it.** A run dies at: a `String` read through `Indexed[\Char,ZZ32\]`, at `indices` (R-1357); a list comprehension, after its elements are collected (R-1352); `tests/StrictEquivalenceRuleWalk.fss` (R-1279); and `every` of a rank-2 left range, as `((0,0)#).every(-1,-1)`, and on some compiles its `atMost` at `Range`'s descriptor, as at `tests/Array2SliceAtNonzeroBase.fss:15` (R-1280, R-996, the bridge a draw of the identity-hash order). A generic call at a tuple parameter `(T, T)` with a `ZZ32` and a `ZZ64` element, as `tupS((z, w))` for `tupS[\T\](p: (T, T))`, runs with the `ZZ32` element unconverted, where walk gives `ZZ64` for both (R-1379). A call that opens a value to its size has limits of its own (F-456, the compiled call at an opened size). The checker refuses: a `List`'s or a `PureList`'s open-range subscript `l[#]`, typed at `Indexed`'s (R-1273, R-1159), where a string's `s[2:]` runs, and a `List`'s range subscript `l[1#2]` (R-1283); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); a numeral at a parameter whose trait type the numeral's default extends, as `AnyIntegral`, beside a declaration that a coercion reaches (R-1277; F-366, a numeral at a call); a numerals' array literal as a call's argument at a parameter of a wider element type, as `sumA([1 2 3])` for `sumA(a: RR64[3])` (R-1378); and, under both libraries, the order on pairs whose elements at one position are numerals of two defaults, as `(1,2) < (1,2.5)` (R-1380). A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time; no program shows it (R-995). Before `main` had its `FORTRESS_LIBRARY=one` selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it; so a fix of one wall can expose another behind it. Evidence: observed in runs, at each row's reproducer where it has one, and R-1378 to R-1380 at step 7 of climb batch 39b's gate; R-1283 has none, and no program shows R-995; the rehearsal observed in its scratch tree. Detail: `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list", for the walls that the gate's step 7 met; R-1378 to R-1380, `compile-ladder/climb-batch-39b/RECORD.md`, "The merged-diff review's corrections"; the rehearsal's walls, `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

Now:

- F-443 **Against the one library, a program on the compiled path can die at run time, give another value, or be refused by the checker, where walk runs it.** A run dies at: a `String` read through `Indexed[\Char,ZZ32\]`, at `indices` (R-1357); a list comprehension, after its elements are collected (R-1352); and `tests/StrictEquivalenceRuleWalk.fss` (R-1279). A generic call at a tuple parameter `(T, T)` with a `ZZ32` and a `ZZ64` element, as `tupS((z, w))` for `tupS[\T\](p: (T, T))`, runs with the `ZZ32` element unconverted, where walk gives `ZZ64` for both (R-1379). A call that opens a value to its size has limits of its own (F-456, the compiled call at an opened size). The checker refuses: a `List`'s or a `PureList`'s open-range subscript `l[#]`, typed at `Indexed`'s (R-1273, R-1159), where a string's `s[2:]` runs, and a `List`'s range subscript `l[1#2]` (R-1283); a program that imports `QuickCheck`, whose `Random` api it finds ill-formed (R-1233); a numeral at a parameter whose trait type the numeral's default extends, as `AnyIntegral`, beside a declaration that a coercion reaches (R-1277; F-366, a numeral at a call); a numerals' array literal as a call's argument at a parameter of a wider element type, as `sumA([1 2 3])` for `sumA(a: RR64[3])` (R-1378); and, under both libraries, the order on pairs whose elements at one position are numerals of two defaults, as `(1,2) < (1,2.5)` (R-1380). A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time; no program shows it (R-995). Before `main` had its `FORTRESS_LIBRARY=one` selector, a rehearsal in a scratch tree switched the compiled path onto the one library by hand and met the switch-over's walls one behind another, each found only once a hack passed the one before it; so a fix of one wall can expose another behind it. Evidence: observed in runs, at each row's reproducer where it has one, and R-1378 to R-1380 at step 7 of climb batch 39b's gate; R-1283 has none, and no program shows R-995; the rehearsal observed in its scratch tree. Detail: `compile-ladder/rung-one-library-run-walls/REPORT.md`, and its `SKEPTIC.md`, its table, for the lists and the vectors; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list", for the walls that the gate's step 7 met; R-1378 to R-1380, `compile-ladder/climb-batch-39b/RECORD.md`, "The merged-diff review's corrections"; the rehearsal's walls, `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met" and "6. The walls grouped, against PLAN's phase 4 and phase 5 lines".

History blocks of the range:

- Written by the gather: 2026-12-09 21:49Z · rewritten · from `explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-1280: the bounded ranges of rank 2 and 3 declare their own `every` and `atMost` (`157d9cc215`, `395c8f32fb`)" · by climb batch 39c gather: rung D's record, R-1280 and R-996's tie fixed (cites [S34])

Report sections that the entry cites: [S35] `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "Step 7 on the rung's list"; [S36] `compile-ladder/climb-batch-39b/RECORD.md`, "The merged-diff review's corrections"; [S37] `compile-ladder/plan-31/probes/switch-rehearsal.md`, "2. The walls, in the order met".

## F-446, changed

- Size: at the base 1950 characters; at the landing 2092 characters; now 2092 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-446 **Under walk, a generic function's own `where` clause bounds its instances: an instance whose type argument breaks a constraint `T extends S` is refused, 'X must subtype S', and the clause keys the function's symbolic instance.** The check runs at every instance whose static arguments are not symbolic, inferred at a call or written, in `FGenericFunction.Factory.make` (`interpreter/evaluator/values/FGenericFunction.java`, `checkWhere`); a declaration so refused is not applicable in its overload set, so two generic overloads that differ only in their clauses, over excluding traits, load and each runs where its clause holds (`GenericFunctionOrMethod.GenericComparer` reads the clause). Walk's load check reads the clause beside a plain declaration (F-27, a generic declaration beside a plain one), but its No Duplicates Rule refuses a declaration with the clause beside the same declaration without one (F-274, R-1314). Limits: not checked for a `where` clause that introduces variables, a dotted generic method's own clause (R-1313), or a dotted method's condition on its object's parameter (R-777); a generic functional method's own clause is checked, its call refused 'Failed to find any matching overload'. The compiled checker refuses such a call. Its overloading check reads no `where` constraint on a function's own static parameter as a bound, so it refuses two overloads that differ only in their clauses over excluding traits, 'There are multiple declarations of f' (R-871). So a program may overload a generic function on its `where` clause under walk, but not for both paths until R-871 is fixed. Tests: `tests/WhereBoundFunctionCallWalk.fss`, `tests/GenericWhereOverloadsSameParamNameWalk.fss`. Detail: `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why", "7. The stages and the compiled suite" and "14. Decisions"; the functional method, its `SKEPTIC.md`, "4. My programs, old code against new".

Now:

- F-446 **Under walk, a generic function's own `where` clause bounds its instances: an instance whose type argument breaks a constraint `T extends S` is refused, 'X must subtype S', and the clause keys the function's symbolic instance.** The check runs at every instance whose static arguments are not symbolic, inferred at a call or written, in `FGenericFunction.Factory.make` (`interpreter/evaluator/values/FGenericFunction.java`, `checkWhere`); a declaration so refused is not applicable in its overload set, so two generic overloads that differ only in their clauses, over excluding traits, load and each runs where its clause holds (`GenericFunctionOrMethod.GenericComparer` reads the clause). Walk's load check reads the clause beside a plain declaration (F-27, a generic declaration beside a plain one), and reads the clause as a bound when it compares two declared domains, so a declaration with the clause beside the same declaration without one loads (F-274). Limits: not checked for a `where` clause that introduces variables, a dotted generic method's own clause (R-1313), or a dotted method's condition on its object's parameter (R-777); a generic functional method's own clause is checked, its call refused 'Failed to find any matching overload', but not among overloads, where a call runs a declaration whose clause the argument breaks (R-1393). The compiled checker refuses such a call. Its overloading check reads a `where` constraint on a functional's own static parameter as a bound, so it accepts two overloads that differ only in their clauses over excluding traits (`compiler_tests/WhereBoundOverloadCompiled`); the code generator then stops where they share a parameter name (R-1212), and an object's two such methods fail to load (R-1389). Tests: `tests/WhereBoundFunctionCallWalk.fss`, `tests/GenericWhereOverloadsSameParamNameWalk.fss`. Detail: `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why", "7. The stages and the compiled suite" and "14. Decisions"; the functional method, its `SKEPTIC.md`, "4. My programs, old code against new".

History blocks of the range:

- Written by the gather: 2026-12-09 21:51Z · rewritten · from `explorations/compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row" · by climb batch 39c gather: rung V's record, R-1314 fixed (cites [S10])
- Written by the gather: 2026-12-09 21:55Z · rewritten · from `explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md`, "1. What changed and why" · by climb batch 39c gather: rung O's record, R-871 fixed; R-1389 filed (cites [S3])
- Written by the merged-diff review: 2026-12-09 22:37Z · rewritten · from `explorations/compile-ladder/climb-batch-39c/RECORD.md`, "The merged-diff review's corrections" · by climb batch 39c merged-diff review: climb batch 39c rung O's skeptic's R-1393, the clause not read among overloads (cites [S4])

Report sections that the entry cites: [S38] `compile-ladder/rung-walk-evaluator-where/REPORT.md`, "1. What changed and why"; [S39] `SKEPTIC.md`, "4. My programs, old code against new".

## F-452, changed

- Size: at the base 1772 characters; at the landing 1733 characters; now 1733 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-452 **The compiled checker sees a subscripted assignment only as the method call that the desugaring before it writes, and passes the subscripts as one tuple index where that call does not check as written.** Compiled path, both libraries' checks. `AssignmentAndSubscriptDesugarer` (`compiler/desugarer/AssignmentAndSubscriptDesugarer.scala`), which `PreTypeCheckDesugarer` runs under the compile command, under either library, and not under walk (F-458, which path desugars an assignment), writes `a[p,q] := v` as `a._[_]:=((v, p, q))`, a compound or tuple assignment included, so the checker's assignment case for a subscript (`impls/Operators.scala`) is reached by no compile; a fix of a subscripted assignment belongs in the method invocation's check. There, a call of two or more subscripts is tried as written, and where it does not check, it is tried again as `a._[_]:=((v, (p, q)))`, which a declaration that takes one index, at a tuple of `Index` types (P-156), accepts as the read `a._[_]((p, q))` is accepted (`subscriptAssignmentAtOneIndex`, `impls/Functionals.scala`). A declaration that takes the subscripts apart keeps them. The choice a later worker would get wrong: repairing the Operators case, which changes nothing. Limits: whether a compiled run of the test's write into its unsized rank-2 array runs is not measured, and the size read at run time that stopped it before runs compiled (F-456, the compiled call at an opened size); walk stops with an internal error at a subscripted assignment to a declaration that takes one tuple index (its expected failure `tests/XXXSubscriptAssignTupleIndexWalk.fss`). Test: `one_library_tests/UnsizedRankTwoSubscriptAssign`. Detail: `compile-ladder/rung-checker-c5-forms/REPORT.md`, "1. What changed and why".

Now:

- F-452 **The compiled checker sees a subscripted assignment only as the method call that the desugaring before it writes, and passes the subscripts as one tuple index where that call does not check as written.** Compiled path, both libraries' checks. `AssignmentAndSubscriptDesugarer` (`compiler/desugarer/AssignmentAndSubscriptDesugarer.scala`), which `PreTypeCheckDesugarer` runs under the compile command, under either library, and not under walk (F-458, which path desugars an assignment), writes `a[p,q] := v` as `a._[_]:=((v, p, q))`, a compound or tuple assignment included, so the checker's assignment case for a subscript (`impls/Operators.scala`) is reached by no compile; a fix of a subscripted assignment belongs in the method invocation's check. There, a call of two or more subscripts is tried as written, and where it does not check, it is tried again as `a._[_]:=((v, (p, q)))`, which a declaration that takes one index, at a tuple of `Index` types (P-156), accepts as the read `a._[_]((p, q))` is accepted (`subscriptAssignmentAtOneIndex`, `impls/Functionals.scala`). A declaration that takes the subscripts apart keeps them. The choice a later worker would get wrong: repairing the Operators case, which changes nothing. Limits: whether a compiled run of the test's write into its unsized rank-2 array runs is not measured, and the size read at run time that stopped it before runs compiled (F-456, the compiled call at an opened size); walk passes the pair as one index too, where no declaration takes the indices apart (F-464, `tests/SubscriptAssignTupleIndexWalk.fss`). Test: `one_library_tests/UnsizedRankTwoSubscriptAssign`. Detail: `compile-ladder/rung-checker-c5-forms/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the merged-diff review: 2026-12-09 22:37Z · rewritten · from `explorations/compile-ladder/climb-batch-39c/RECORD.md`, "The merged-diff review's corrections" · by climb batch 39c merged-diff review: climb batch 39c rung V's item 579: walk passes the pair as one index (cites [S4])

Report sections that the entry cites: [S40] `compile-ladder/rung-checker-c5-forms/REPORT.md`, "1. What changed and why".

## F-455, changed

- Size: at the base 2223 characters; at the landing 2785 characters; now 2785 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-455 **A compiled class holds the bridges of each of its supertraits, the first or a later one, and a dotted call of an inherited generic method calls the finder by the declaration's own name.** A trait's or object's class extends its first supertrait's class and, for every other supertrait, forwards the declared methods (`dumpMethodChaining`) and writes the generic narrowing finders, the tuple-joining bridges and the plain narrowing bridges (`narrowsReturnType`; `one_library_tests/OneLibraryRunWholeVectorAssign`) that the supertrait's class holds (`laterSupertraitBridges`, `compiler/codegen/CodeGen.java`), to the lowest declaration below with the same parameter types and, for a generic one, the same bounds on its static parameters at the type's instance (P-45: declarations whose bounds differ overload each other), so a call through any supertrait finds the declaration that the type provides (`Specification/basic/traits.tex:583-592`). A call of an inherited generic method names its finder as the declaration does (`genericMethodFinderName`), and an override reached through a later supertrait is bridged at its own instance (`overrideBridges`). Limits: a payload object's class (the number objects, and under the one library `Boolean`, `Char` and `FlatString`) gets none of these bridges (R-1357); a declaration whose return type is not below the inherited one's is not bridged to where it is the only candidate, as `LeftRange2D`'s `every` (R-1280); where it ties with the inherited declaration, neither below the other, the bridge follows the identity-hash order, so `LeftRange2D`'s `atMost` runs on one compile and dies on another (R-996). Tests: `compiler_tests/GenericNarrowThroughLaterSupertrait.test`, `TupleBridgeThroughLaterSupertrait.test`, `InheritedGenericMethodCalledByName.test`, `OverrideBridgeInheritedTarget.test`, `other_compiler_tests/GenMet567.test` (the bounds), `one_library_tests/OneLibraryRunArrayMapThroughArray.test`, `OneLibraryRunAssertMessage.test`, `OneLibraryRunVectorSum.test`, `OneLibraryRunWholeVectorAssign.test`. Detail: `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why"; the tie, `reviews/batch-39b-review.md`, "6. The gate and microGPT".

Now:

- F-455 **A compiled class holds the bridges of each of its supertraits, the first or a later one, and a dotted call of an inherited generic method calls the finder by the declaration's own name.** A trait's or object's class extends its first supertrait's class and, for every other supertrait, forwards the declared methods (`dumpMethodChaining`) and writes the generic narrowing finders, the tuple-joining bridges and the plain narrowing bridges (`narrowsReturnType`; `one_library_tests/OneLibraryRunWholeVectorAssign`) that the supertrait's class holds (`laterSupertraitBridges`, `compiler/codegen/CodeGen.java`), to the lowest declaration below with the same parameter types and, for a generic one, the same bounds on its static parameters at the type's instance (P-45: declarations whose bounds differ overload each other), so a call through any supertrait finds the declaration that the type provides (`Specification/basic/traits.tex:583-592`). A call of an inherited generic method names its finder as the declaration does (`genericMethodFinderName`), and an override reached through a later supertrait is bridged at its own instance (`overrideBridges`). Where two candidates tie, neither return type below the other, the bridge goes to the first by its declaration's place, file then line then column, as the checker takes a tie's candidates (F-408; `compiler_tests/BridgeTieByPlaceCompiled`). The bounded ranges of rank 2 and 3 declare their own `every` and `atMost`, below both inherited declarations, so their classes keep no tie (`one_library_tests/OneLibraryRunRangeEvery`, `OneLibraryRunRangeAtMost`). Limits: a payload object's class (the number objects, and under the one library `Boolean`, `Char` and `FlatString`) gets none of these bridges (R-1357); a declaration whose return type is not below the inherited one's is not bridged to where it is the only candidate. Tests: `compiler_tests/GenericNarrowThroughLaterSupertrait.test`, `TupleBridgeThroughLaterSupertrait.test`, `InheritedGenericMethodCalledByName.test`, `OverrideBridgeInheritedTarget.test`, `other_compiler_tests/GenMet567.test` (the bounds), `one_library_tests/OneLibraryRunArrayMapThroughArray.test`, `OneLibraryRunAssertMessage.test`, `OneLibraryRunVectorSum.test`, `OneLibraryRunWholeVectorAssign.test`, `OneLibraryRunRangeEvery.test`, `OneLibraryRunRangeAtMost.test`, `compiler_tests/BridgeTieByPlaceCompiled.test`. Detail: `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why"; the tie's order and the ranges' own declarations, `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-996: a bridge's candidates in their declarations' places" and "R-1280: the bounded ranges of rank 2 and 3 declare their own `every` and `atMost` (`157d9cc215`, `395c8f32fb`)".

History blocks of the range:

- Written by the gather: 2026-12-09 21:49Z · rewritten · from `explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-996: a bridge's candidates in their declarations' places (`d06e4710e5`)" · by climb batch 39c gather: rung D's record, R-996's tie and R-1280 fixed (cites [S11])

Report sections that the entry cites: [S41] `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "What changed and why"; [S20] `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-996: a bridge's candidates in their declarations' places".

## F-460, added

- Size: at the base none; at the landing 1598 characters; now 1598 characters, over 600.
- Section now: "Execution model".

Now:

- F-460 **A compiled mutable local asks `BaseTask.inATransaction()` only where a closure, a local function or a task names it, or where an atomic block of its scope names it and the access is outside every block that does not enclose it.** `CodeGen.forLocalVarDecl` reads the local's scope (`mutableLocalUses`): a name in a function expression's or a local function's body, in a `do` of several fronts or in a node that the parallelism analysis marks, is a capture, and every access keeps the check (`MutableTaskVarCodeGen` serves the capturing class). Otherwise an access inside an atomic block of the method that does not enclose the declaration (`CodeGenMethodVisitor.atomicDepth`, kept by `forAtomicBlock`) goes to the transaction with no check; an access of a local that no block of its scope names is the plain cell access; and an access of a local that a block names, outside such a block, keeps the check, since a nested block's commit hands its writes to the enclosing transaction and not to the cell: the plain access there made a call of such a function inside an outer `atomic` block spin in `Transaction.TXReadLocation` (a probe of the plain variant, `REPORT.md`, "R-641"). The check is gone from TxArray's loops (9 and 8 checks before, 0 after; its 20.75 ns an element against 8.03, one session, round 3) and stays at the captured accumulators of TxScalar and TxCell. Tests: `compiler/codegen/LocalTransactionCheckJUTest` (the bytecode), `compiler_tests/LocalRevertsInAtomicCompiled` (the locals revert). Detail: `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-641".

History blocks of the range:

- Written by the gather: 2026-12-09 21:48Z · added · from `explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-641: no transaction check at a mutable local that nothing captures (`680dbcd2ae`)" · by climb batch 39c gather: rung D hand-over, R-641 (cites [S1])

Report sections that the entry cites: [S42] `REPORT.md`, "R-641"; [S43] `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-641".

## F-461, added

- Size: at the base none; at the landing 676 characters; now 676 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-461 **Under walk, a top-level generic function more specific than a generic trait's functional method of its name is refused at load.** Source: `Specification/basic/overloading.tex:80-84`; `OverloadedFunction.traitMethodPairValid`. Limits: the method must belong to a generic trait and declare no static parameters of its own; a plain top-level function beside a functional method, and a generic one beside a method of a trait without static parameters, still load (R-1385). Test `tests/GenericInsideTraitMethodRefusedWalk`. Detail: `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row" and "7. The ladder programs, and other programs run".

History blocks of the range:

- Written by the gather: 2026-12-09 21:51Z · added · from `explorations/compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row" · by climb batch 39c gather: rung V hand-over 1 of 4 (cites [S10])

Report sections that the entry cites: [S10] `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row".

## F-462, added

- Size: at the base none; at the landing 373 characters; now 373 characters.
- Section now: "Landed semantics".

Now:

- F-462 **Under walk, a declaration applicable to a call only with coercion is chosen by its declared domain where a generic declaration is among the candidates, as without coercion.** Source: `OverloadedFunction.coercedMoreSpecific`. Test `tests/CoercedTieGenericInstanceWalk`. Detail: `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row".

History blocks of the range:

- Written by the gather: 2026-12-09 21:51Z · added · from `explorations/compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row" · by climb batch 39c gather: rung V hand-over 2 of 4 (cites [S10])

Report sections that the entry cites: [S10] `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row".

## F-463, added

- Size: at the base none; at the landing 598 characters; now 598 characters.
- Section now: "Landed semantics".

Now:

- F-463 **Under walk, a dotted call that writes a generic method's static arguments reaches only the declarations whose bounds they meet, and of two instances equal in domain the more specific declaration's runs; a single declaration whose bound they break is refused.** Source: `DottedMethodApplication.genericOverloadsAt`, `boundsHold`. Limits: a `where` clause is not read there (R-1313); a top-level call is not so (R-1386). Tests `tests/GenericMethodWrittenBoundsWalk`, `GenericMethodWrittenBoundBrokenWalk`. Detail: `compile-ladder/rung-walk-overloading-names/REPORT.md`, "4. R-1358's trace".

History blocks of the range:

- Written by the gather: 2026-12-09 21:51Z · added · from `explorations/compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row" · by climb batch 39c gather: rung V hand-over 3 of 4 (cites [S10])

Report sections that the entry cites: [S32] `compile-ladder/rung-walk-overloading-names/REPORT.md`, "4. R-1358's trace".

## F-464, added

- Size: at the base none; at the landing 323 characters; now 323 characters.
- Section now: "Landed semantics".

Now:

- F-464 **Under walk, `m[i, j] := v` passes `(i, j)` as one index to a subscripted assignment that takes one index, where none takes them apart.** Source: `LHSEvaluator.takesOneIndex`. Test `tests/SubscriptAssignTupleIndexWalk`. Detail: `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row".

History blocks of the range:

- Written by the gather: 2026-12-09 21:51Z · added · from `explorations/compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row" · by climb batch 39c gather: rung V hand-over 4 of 4 (cites [S10])

Report sections that the entry cites: [S10] `compile-ladder/rung-walk-overloading-names/REPORT.md`, "1. What changed, row by row".

## F-465, added

- Size: at the base none; at the landing 1914 characters; now 1914 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-465 **The compiled overloading check reads a type parameter whose bounds meet only at Bottom as having no instance, a `where` constraint on a functional's own static parameter as its bound, and a self-typed generic trait's dotted method declared again lower as more specific by its plain receiver; and it refuses a numeral's call that cannot fix the size of its most specific declaration, where every other declaration that the call can reach takes the numeral at its default.** Compiled path, both libraries: `TypeSchemaAnalyzer.noInstance`; `OverloadingChecker.boundedStaticParameters` (functions, functional methods, methods; not a trait's parameter, not a where variable); `OverloadingChecker.lowerByReceiver` (only for arrows equivalent at their self types; the Return Type Rule then read one way on the plain receivers); `Functionals.checkApplicableWithInference` without the numeral's retry. The choice a later worker gets wrong without it: a test of a pair of generic declarations whose bounds exclude, or whose where clauses bound them, asserts that the checker accepts it, and the code generator's stops after it are R-1212's (one parameter name), R-537's (the run) and R-1389's (an object's methods). Open: R-446's `ee(a)`, R-1212, R-537, R-1389; R-1390, the sized declaration passed over to one that only a coercion makes applicable; R-1391, a self-typed trait's dotted method ordered by its self type. Tests: `compiler_tests/ExclusionExcludingBoundsBox`, `TraitMethodDiamondRedeclaredGenericCompiled`, `WhereBoundOverloadCompiled`, `WhereBoundBesideUnboundedCompiled`, `WhereBoundMethodOverloadCompiledLink`, `XXXSizedArmUnfixableRefused`. Detail: `compile-ladder/rung-checker-overloading-triage/REPORT.md`, "1. What changed and why" and "2. The tests, failing on the base and passing after"; the limits of the numeral's refusal, R-1390 and R-1391, its `SKEPTIC.md`, "4. Findings and their homes".

History blocks of the range:

- Written by the gather: 2026-12-09 21:55Z · added · from `explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md`, "1. What changed and why" · by climb batch 39c gather: rung O hand-over, its skeptic's limits (cites [S3])

Report sections that the entry cites: [S3] `compile-ladder/rung-checker-overloading-triage/REPORT.md`, "1. What changed and why"; [S44] `SKEPTIC.md`, "4. Findings and their homes".

## F-466, added

- Size: at the base none; at the landing 2321 characters; now 2321 characters, over 600.
- Section now: "Execution model".

Now:

- F-466 **Under walk a nested atomic block's parent answers for what the nested block read, and tryatomic inside an atomic block is a nested transaction.** A nested transaction records each cell it reads; at its commit, and where an exception leaves its block, it makes its parent a reader of each such cell, under the cell's lock while it is still active, so that a writer outside both aborts the parent until it ends (`interpreter/evaluator/transactions/Transaction.java`, `recordRead`, `answerForReadsAtParent`; `interpreter/env/ReferenceCell.java`, `addReaderFor`). A block that does not commit has its writes discarded at once (`interpreter/evaluator/tasks/BaseTask.java`, `giveUpTransaction`); a nested one that a writer aborted before its exception runs again in place of the exception; a top-level one's exception passes out. `Evaluator.forTryAtomicExpr` runs every tryatomic through `doItOnce`, inside an open transaction as a nested one: a conflict throws `TryAtomicFailure`, an abort of the enclosing transaction starts the enclosing block again. An exception out of a tryatomic inside atomic discards its writes, and `abort()` inside it throws `TryAtomicFailure` for that tryatomic alone, where the team's walk kept the writes and ran the enclosing block again without end. Limits: walk's array elements (`transactions/AtomicFTypeArray.java`) keep their own records, and a probe of R-985's shape on `a[0]` kept 1,100 of 1,100 in three runs at four threads; the compiled path cannot compile tryatomic (R-353). The choice a worker would get wrong: a team test that counts tryatomic successes inside atomic must add the failures (`tests/nestedTransactions3.fss`). Tests: `tests/AtomicNestedReadsKeptWalk.fss` (red on the base, x = 131 and u = 109 of 1,100; PASS in 28 of 28 runs at four threads; its case of a block nested two deep, kept z = 105 of 1,100 on the base), `tests/TryAtomicInsideAtomicWalk.fss` (265 of 400 on the base; c plus failures 400 in 12 of 12 runs, 1 to 29 failures; its cases of an exception and of `abort()`, kept the write, 5 for 0, and did not end in 60 s on the base). Detail: `compile-ladder/rung-walk-transactions/REPORT.md`, "What changed and why" and "The tests: failing on the base, passing after"; the two-deep, exception and `abort()` cases, its `SKEPTIC.md`, "Corrections made".

History blocks of the range:

- Written by the gather: 2026-12-09 21:56Z · added · from `explorations/compile-ladder/rung-walk-transactions/REPORT.md`, "What changed and why" · by climb batch 39c gather: rung T hand-over 1 of 2, with its skeptic's cases (cites [S29])

Report sections that the entry cites: [S29] `compile-ladder/rung-walk-transactions/REPORT.md`, "What changed and why"; [S45] `SKEPTIC.md`, "Corrections made".

## F-467, added

- Size: at the base none; at the landing 1694 characters; now 1694 characters, over 600.
- Section now: "Execution model".

Now:

- F-467 **Under walk a mutable local that one thread alone reaches takes no transaction bookkeeping at the transaction of its declaration.** `interpreter/evaluator/UncapturedLocals` reads a local declaration's scope when walk first binds it: a mutable local is uncaptured where no closure, local function, object expression, spawn or `do ... also do` arm names it and every atomic block that names it stands where no other part of the scope runs beside it (not in an argument, operand, tuple element or subscript). `BaseEnv.putVariable` gives such a local a `ReferenceCell.Local`, which reads and replaces its value in place at the transaction current at the declaration, and keeps the bookkeeping at any other, inside a block that does not enclose the declaration, so the local reverts. Limits: a local that a task captures keeps the bookkeeping; typed immutable locals keep a plain `ReferenceCell`; no program's result shows the difference, only the log. The choice a worker would get wrong: an atomic block beside another part of the scope counts as a task; without that rule a nested block saw two values of a local that a tuple's other arm wrote (128, 93 and 27 torn reads in three runs), with it 0. Number: a local declared in a block and written 20,000 times there holds 20,054 live `ValueNode`s at the block's end on the base, 54 after; declared outside the block, 20,054 both (class histograms of a probe, at 229ff3c188 and 7307463f5f, four cores). Test: `tests/LocalRevertsInAtomicWalk.fss`, the guard (passes on both). Detail: `compile-ladder/rung-walk-transactions/REPORT.md`, "The count of the transaction log's entries for an uncaptured local" and "Programs run, old against new".

History blocks of the range:

- Written by the gather: 2026-12-09 21:56Z · added · from `explorations/compile-ladder/rung-walk-transactions/REPORT.md`, "The count of the transaction log's entries for an uncaptured local" · by climb batch 39c gather: rung T hand-over 2 of 2 (cites [S46])

Report sections that the entry cites: [S46] `compile-ladder/rung-walk-transactions/REPORT.md`, "The count of the transaction log's entries for an uncaptured local".

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md, "R-641: no transaction check at a mutable local that nothing captures (`680dbcd2ae`)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md#R-641: no transaction check at a mutable local that nothing captures (`680dbcd2ae`)'`

explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md:13-56, 5456 bytes, cut at 2500.

~~~~
### R-641: no transaction check at a mutable local that nothing captures (`680dbcd2ae`)

Compiled code asked `BaseTask.inATransaction()` before every read and write of a mutable local (`VarCodeGen.LocalMutableVar`). Review-queue item 635's answer: drop the check at a local that no closure, local function or task captures, by way 2. The change:

- `CodeGenMethodVisitor.atomicDepth` (`:51`) counts the atomic blocks of the method that enclose the code being written; `CodeGen.forAtomicBlock` (`:2676`) raises it around the block's body. It sits on the method visitor because `CodeGen` copies itself for each nested scope that goes on writing the same method (a local's body, a label, a `typecase` clause: `CodeGen.java:750`, `:2514`, `:3144`, `:5466` at the base), and the access must read the depth of the method, not of the copy that declared the local.
- `CodeGen.mutableLocalUses` (`:5435`) reads the local's scope, the `LocalVarDecl`'s body, once at its declaration: a name of the local in a function expression's or a local function's body, in a `do` of several fronts, or in a node that `ParallelismAnalyzer` marks worth parallelizing (the tasks that `genParallelExprs` makes), is a capture; a name in an atomic block or expression of the scope is a use in a block. `FreeVariables`' answer is a superset (every identifier), so the reading errs toward the check.
- `LocalMutableVar.access` (`VarCodeGen.java:505-512`): a captured local keeps today's code (the check); an access inside a block that does not enclose the declaration goes to the transaction with no check; an access of a local that no block of its scope names goes to the cell with no check; and an access outside such blocks of a local that a block names keeps the check.

The last clause departs from way 2, whose text gives such an access the plain cell access. A nested block's commit hands its writes to the enclosing transaction, not to the cell (`runtimeSystem/Transaction.java:300-365`), so where the method runs inside an outer `atomic` block a plain read after its own block misses its own write. Built with that clause removed (`VarCodeGen.java` compiled into a scratch folder ahead of the build, the guard program compiled into a private caches copy), the guard program never ends, and alone:

    component LitBump ... bump(): ZZ32 = do var t: ZZ32 := 0; atomic do t := t + 1 end; t := t + 10; atomic do t := t + 100 end; t end
    run(): () = do println("outside " bump()); var b: ZZ32 := 0; atomic do b := bump() e
~~~~

## [S2] explorations/compile-ladder/rung0/REPORT.md, "The four timings"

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

## [S3] explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md:22-34, 4561 bytes, cut at 2500.

~~~~
## 1. What changed and why

**R-786, bounds that exclude.** The exclusion test's bounds reading (`TypeSchemaAnalyzer.emptyWithBounds`, called by `meetEmptyWithBounds` from `OverloadingOracle.excludes`, `ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala:367`) unifies the meet of `[\T extends Red\]Box[\T\]` and `[\U extends Blue\]Box[\U\]` into one parameter bounded by both, and then asked only whether the body is below Bottom; `Box[\T'\]` is not, so the pair stayed refused, 'Invalid overloading of tint'. Now each disjunct is also empty where a parameter of the bounds substitution has bounds whose meet is Bottom (`noInstance`, `TypeSchemaAnalyzer.scala:529-536`): no static argument is Bottom (P-48; `Papers/Variance/rules.tex:159`, the E-Sub premise `γ ≠ Bottom`), so the existential has no instance. `XXXExclusionBoundsMeetAtObject`, whose bounds `A` and `B` meet at an object `C`, stays refused.

**R-1037, a method redeclared on a second path.** `checkProvider` read each dotted method's arrow with its self type as receiver (`toMethodArrows`); in a self-typed trait that is `P[\O\] & O`, so `Top[\Second\].m` and `Again[\Second\].m` had equivalent arrows, and the No Duplicates test in `checkOverloading` refused them, 'There are multiple declarations of m with the same parameter type: (Second)'. Each dotted arrow now keeps beside it, by identity, its arrow with the plain declaring type as receiver (`toMethodArrowsWithReceivers`, `withDeclaredReceiver`, refactored out of `declaredReceiverArrow`); two equivalent arrows whose plain receivers are strictly ordered are no duplicates, and their return types are checked on the plain receivers, one way (`lowerByReceiver`, `OverloadingChecker.scala:257-273`, `:724-725`, `:784-786`). The plain diamond already passed so, the receivers `Top` and `Again` being ordered. The brief cites `OverloadingChecker.scala:329`; that line is `checkDuplicatesBesideLibrary`'s message, against the library; the refusal of the diamond is `checkOverloading`'s, at `:682` on the base, found by its words.

**R-871, a where-bounded static parameter.** The overloading check built a functional's arrow from its header's static parameters alone (`getStaticParameters`), so `h[\U\](u: U) where { U extends A }` beside the same with `B`, `A excludes { B }`, read as two declarations at `U`, 'There are multiple declarations of h'; R-1314's pair `f[\T\](x: T) where { T extends A }` beside `f[\U\](x: U)` likewise. `boundedStat
~~~~

## [S4] explorations/compile-ladder/climb-batch-39c/RECORD.md, "The merged-diff review's corrections"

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

## [S5] explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md, "5. Programs run old against new"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md#5. Programs run old against new'`

explorations/compile-ladder/rung-checker-overloading-triage/REPORT.md:114-130, 2193 bytes.

~~~~
## 5. Programs run old against new

| program | old (base) | new |
|---|---|---|
| `DiamondG` (R-1037's pair, dotted, two orders) | compiled: 'There are multiple declarations of m with the same parameter type: (First)', '(Second)'; walk: 'B', 'B' | compiled 'B' five times with a functional method and a narrowed return beside it (`DiamondG2`); walk the same |
| `DiamondGWiden` (the lower redeclaration widens its return type) | four errors, among them 'There are multiple declarations of n' and a Return Type error read on the self types | two errors, the Return Type Rule on the plain receivers, as the plain form `DiamondPWiden` gives one |
| `PickWhere` (R-871's pick pair) | compiles and runs, 'named cat', 'int' | the same |
| `HWhere`, `HMethodWhere` (R-871's h pair, function and object method) | 'There are multiple declarations of h' | accepted; the code generator stops, 'duplicate entry' (R-1212), the parameters sharing the name `U` |
| `FWhere` (R-1314's pair) | 'There are multiple declarations of f with the same parameter type: T' | compiles; the run dies 'Unable to read serialized data', as `FHeader`, its header twin, at the base (R-537) |
| `FWhereB`, F-27's pair `f[\T\](x: T) where { T extends A }` beside `f(x: B)` | accepted | refused, 'Invalid overloading of f', as walk refuses it, 'fails the Meet Rule' |
| `PWhereTogether`, R-787's pair (`where { T extends Object }`) | not run on the base | compiles and prints 'PASS'; walk refuses it (R-787) |
| `SizedEe` (`ee(5)`) | compiles; run 'NumberFormatException'; walk 'undefined variable [n]' | 'Could not infer static argument nat n without context' |
| `SizedEeAny` (`ee(a)`, `a: Any`) | compiles; run 'NumberFormatException' | the same (R-446 stays open) |
| `SizedEeVar` (`ee(b)`, `b: ZZ32`) | 'Could not infer static argument nat n without context' | not run again: the code path is the same |
| `PowTieType`, `PowShapes`, `PowStr` (10^k at exponents of ZZ32, NN32, NN64, ZZ64, ZZ, in SUM and at a context) | each types and runs at the numeral's default; `x = 10^k` is ZZ32 | not run again: no code of the tie changed |

All compiled runs here are under `FORTRESS_THREADS=1`; walk is the same code on both trees.
~~~~

## [S6] explorations/compile-ladder/rung-walk-evaluator-where/SKEPTIC.md, "4. My programs, old code against new"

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

## [S8] explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md, "R-962: `IntegerOverflow` for a size of 2^31 or more read as a value (`d0bb3f5e81`)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md#R-962: `IntegerOverflow` for a size of 2^31 or more read as a value (`d0bb3f5e81`)'`

explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md:62-64, 485 bytes.

~~~~
### R-962: `IntegerOverflow` for a size of 2^31 or more read as a value (`d0bb3f5e81`)

`FZZ32.makeSize` (`compiler/runtimeValues/FZZ32.java:34`), which the class loader stamps for such a size (`runtimeSystem/MethodInstantiater.java:236-246`), throws `Utility.makeFortressException("IntegerOverflow")`, as `FZZ`'s checked conversions do, in place of `new Error("Not in range for ZZ32: ...")`. The checker's refusal where it knows the size is rung C's (run 4); walk's `ZZ64` is R-387's.
~~~~

## [S9] explorations/perf-probes/nat/size-cost.md, "The answers"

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

## [S10] explorations/compile-ladder/rung-walk-overloading-names/REPORT.md, "1. What changed, row by row"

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

## [S11] explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md, "R-996: a bridge's candidates in their declarations' places (`d06e4710e5`)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md#R-996: a bridge's candidates in their declarations' places (`d06e4710e5`)'`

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

## [S12] Specification/basic/overloading.tex, "Principles of Overloading"

`facts-extract.sh 'doc:Specification/basic/overloading.tex#Principles of Overloading'`

Specification/basic/overloading.tex:55-126, 3471 bytes, cut at 2500.

~~~~
\section{Principles of Overloading}
\seclabel{overloading-terms}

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
with other top-level functions and functional methods,
dotted methods with other dotted methods,
and functional methods with other functional methods and top-level functions.
It is a static error if any top-level function declaration is
more specific than any functional method declaration.
If a top-level function declaration is overloaded with a functional method
declaration, the top-level function declaration must not be more specific than
the functional method declaration.


Operator declarations with the same name but different fixity
are not a valid overloading; they are unambiguous declarations.
An operator method declaration whose name is one of the operator parameters
(described in \secref{opr-ident})
of its enclosing trait or object may be overloaded with other operator
declarations in the same component.
Therefore, such an operator method declaration
must satisfy the overloading rules
(described in \chapref{overloaded-declarations})
with every operator declaration in the same component.

\note{This restriction will be relaxed.}

Declarations with the same functional name may have different static
parameters, or some of them may have static parameters and others none.
A declaration with static parameters is read as one declaration whose
parameter type ranges over every instance of it whose static arguments
satisfy their bounds: it is applicable to a call when some such instance is
(\secref{functional-applicability}), and it is compared with other
declarations on the parameter types they declare, taken over all their
instances (\secref{resolving-overloading}).
A declaration without static parameters is the case with none.
Th
~~~~

## [S13] explorations/compile-ladder/rung-any-carrier/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-any-carrier/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-any-carrier/REPORT.md:11-33, 3082 bytes, cut at 2500.

~~~~
## What changed and why

Commit `f5be3b7e7` on `wip/rung-any-carrier` (cut from ed8652dc0; the worktree seeded by `seed-worktree.sh` in 3 s, exit 0).

- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:38-40`: `getter ilkName(): String = builtinPrimitive("com.sun.fortress.nativeHelpers.stringOps.typeName")`; `getter asString(): String = self.ilkName`, with no native. The api (`FortressBuiltin.fsi:33-34`) is unchanged.
- `Library/FortressLibrary.fss:4655-4656`: `opr SEQV(a:Any, b:Any):Boolean = builtinPrimitive("com.sun.fortress.nativeHelpers.equality.sEquiv")`; its api line is unchanged.
- `ProjectFortress/src/com/sun/fortress/interpreter/glue/NativeApp.java:41-53`: the table `OWN_OPERATIONS`, as written:

      static final java.util.Map<String, String> OWN_OPERATIONS = new java.util.HashMap<String, String>();
      static {
          OWN_OPERATIONS.put("com.sun.fortress.nativeHelpers.stringOps.typeName",
                             "com.sun.fortress.interpreter.glue.prim.ObjectPrims$ClassName");
          OWN_OPERATIONS.put("com.sun.fortress.nativeHelpers.equality.sEquiv",
                             "com.sun.fortress.interpreter.glue.prim.AnyPrim$SEquiv");
      }

  read at `:209-210`, right after the string is read and before the cache and `StaticNativeApp.isHelperString`: `String own = OWN_OPERATIONS.get(str); if (own != null) str = own;`. The glue classes stay, as walk's operations.
- `ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/ObjectPrims.java:46-105`: `ClassName` answers `ilk(o.type())`. `traitOf` names `Int`, `Long`, `BigNum`, `Float` and `UnsignedLong` as `ZZ32`, `ZZ64`, `ZZ`, `RR64` and `NN64` when the type is an `FTypeObject`, no generic instance, whose environment's top level is the component `FortressBuiltin`; `ilk` renders a generic instance's static arguments, a tuple's elements and an arrow's domain and range by the same rule, with `FType.toString`'s delimiters (`[\`, `,`, `\]`, `(`, `)`, `->`), and every other type by `toString`. `ToString` stays, now bound by nothing in the library.
- `Library/FortressLibrary.fss:4616-4620`, `.fsi:2577`: `match(regex:String, some:String):Boolean = typecase (regex.asFlatString, some.asFlatString) of (r:FlatString, f:FlatString) ⇒ match(r, f); (r:String, f:String) ⇒ fail[\Boolean\]("match: asFlatString answered a string that is not flat") end`.
- The 48 lines of `ProjectFortress/tests/ArrayElementAlgebra.fss` and `ProjectFortress/tests/FlatTowerRungF.fss` (below).
- New tests: `Pr
~~~~

## [S14] explorations/compile-ladder/rung-walk-language-types/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-language-types/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-walk-language-types/REPORT.md:10-20, 3717 bytes, cut at 2500.

~~~~
## What changed and why

Commits on `wip/rung-walk-language-types`, cut from b430f9f42 (the worktree seeded by `seed-worktree.sh` from `/home/user/fortress-base29`, exit 0, 3 s): `57bddc15c` the tests first, `bfdc5b74c` the fix, `1a48fc6cc` two `XXX` tests of what remains of R-717 and R-824.

- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/LanguageTypes.java:1-97`, new. A table of the nine objects, each with the trait it stands for and the component that declares it (`:30-41`): `Int`, `Long`, `BigNum`, `Float`, `UnsignedLong` of `FortressBuiltin` at `ZZ32`, `ZZ64`, `ZZ`, `RR64`, `NN64`; `FlatString` of `FlatString` and `CatString`, `EmptyString`, `SubString` of `String` at `String`. `traitName(FType)` (`:45-50`) answers the trait's name for an `FTypeObject` that is no generic instance, whose name is in the table and whose declaring component (`declaringComponent`, `:86-96`, the lines of `StaticNativeApp.declaringComponent`) is the table's; so a program's own `Int` or `FlatString` keeps its name. `numberTraitName` (`:53-56`) answers it for the five number objects only. `traitOf(FType)` (`:62-80`) maps a tuple type element by element through `FTypeTuple.make`, and returns for one of the nine the `FTypeTrait` of the trait's name among its transitive supertypes, else the type itself. `FloatLiteral` is not in the table (fork G2).
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java`: the three reads of a value's type, each now `LanguageTypes.traitOf(...)`: `inferWithCoercion`'s first pass, `FType at = LanguageTypes.traitOf(a.type());` (`:602`), whose `at` the varargs unification (`:606-611`) and the unification of a parameter type that mentions a static parameter (`:634-637`) read; `narrowest`'s candidates (`:783-785`); `inferByUnification`'s first pass (`:937`). Nothing else in the file changed; N's head of `inferAndInstantiateGenericFunction` (`:72-94`) is untouched.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/FTraitOrObject.java:189-192`: a trait or object that is no generic instance prints `LanguageTypes.traitName(this)` where it has one, else its name. A generic instance prints its static arguments through their own text, a tuple type its elements', an arrow its domain's and range's, so the nine print by their traits everywhere walk makes a type's text: in every message that prints an `FType` or an object value (`FObject.getString`, `interpreter/evaluator/values/FObject.java:33-35`, an
~~~~

## [S15] explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md, "R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md#R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)'`

explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md:58-60, 1179 bytes.

~~~~
### R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)

`for_RewriteFnApp` left such a place to `emitNumeralCoercionCall` at each evaluation. Now `genericNumeralPlace` (`CodeGen.java:9132`) gives the class that the place's code is in a static field `numeral$place$k` and a `public static synchronized` method `numeral$place$init$k` that fills it once with the coercion's call (or a program type's own minus on it, `negatedGenericNumeral`, `:9114`), and the place reads the field, calling the method where it is empty. The class loader makes that class for each instance, its template's names rewritten, so each instance has its field. `CodeGenClassWriter` keeps the name and access of the class that it writes (`className()`, `isInterface()`, `:73-79`); a place in an interface keeps the call at each evaluation (none met). The field is filled at the first evaluation, not in a static initializer, because the classes that hold such places (an object's, a generic function's closure class, a trait's default methods, a generic method's class) write their initializers elsewhere; the synchronized method makes it one value under four threads.
~~~~

## [S16] explorations/compile-ladder/rung-static-numerals/REPORT.md, "1. What changed and why"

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

## [S17] Specification/basic/conversions-coercions.tex, "Coercion Resolution"

`facts-extract.sh 'doc:Specification/basic/conversions-coercions.tex#Coercion Resolution'`

Specification/basic/conversions-coercions.tex:524-739, 10411 bytes, cut at 2500.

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

## [S18] explorations/compile-ladder/rung-numeral-leftovers/REPORT.md, "1. What changed and why"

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

## [S19] explorations/compile-ladder/plan-39/probes/c5-max/REPORT.md, "3. Why walk calls the choice ambiguous"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-39/probes/c5-max/REPORT.md#3. Why walk calls the choice ambiguous'`

explorations/compile-ladder/plan-39/probes/c5-max/REPORT.md:50-60, 2894 bytes, cut at 2500.

~~~~
## 3. Why walk calls the choice ambiguous

The steps, in `interpreter/evaluator/values/OverloadedFunction.java` at `ed7fe1a9a3`:

1. **A numeral at a call (F-366, P-46).** `bestMatch` sends a call with a numeral to `bestMatchForNumerals` (`:2592`, `:2624`). It first seeks the declaration that fits the numeral at its default, `ZZ32`: none does. C5's `x: RR64` does not admit a `ZZ32`; the two generic declarations would need `T` to be `ZZ32` and `RR64` at once. So F-366's rule, a declaration strictly below the one that fits at the default, has nothing to start from, and the coercion attempt runs.
2. **A choice with coercion (F-349).** `bestMatchWithCoercion` (`:2747`) instantiates each generic declaration by inference with promotion and compares the instances' domains with `Coercions.moreSpecific` (`:2783`). The library's sized `MAX` at `[\RR64,16,64\]` and C5's at `[\16,64\]` both have the domain `(RR64, Matrix[\RR64,16,64\])`, so neither is more specific. `mostSpecificThroughOthers` (`:2810-2832`), F-349's rule, finds both more specific than the `Array` one and neither more specific than the other, answers -1, and the call stops, 'Ambiguous coercion' (`:2792`).
3. **The tie's fallback.** `bestMatchForNumerals` catches the error and tries the call with the numeral read as a `ZZ32` value (`:2642-2648`). That is the coercion path again, with the same tie, so the first error is raised. `MaxOwnZZ32Matrix` shows the same tie with no numeral at all.

What the rules ask instead: "A declaration with static parameters is applicable, without or with coercion, when some instance of it whose static arguments satisfy their bounds is, and declarations are compared on the parameter types they declare" (`Specification/basic/conversions-coercions.tex:540-543`; the set of parameter types and its most specific element, `:607-638`); P-46: "The declaration that runs is chosen on the parameter types that each overload declares: first those that apply, then the most specific of them (P-45)." C5's declared `(RR64, Matrix[\RR64,r,c\])` lies strictly inside the library's `(T, Matrix[\T,n,m\])` (`RR64` meets `T`'s bound), so C5's is the most specific and runs. Walk's path without coercion already reads declared domains: `bestMatchInternal` compares by `preferredDeclaration` and `moreSpecificDeclaration` (`:2877`, `:3089-3096`), which is why `z MAX m` with a typed `RR64` runs C5's `MAX` (`MaxOwnTypedMatrix`). The choice on the coercion path decides only the conversions: `CoercedCall` c
~~~~

## [S20] explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md, "R-996: a bridge's candidates in their declarations' places"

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

## [S21] explorations/compile-ladder/plan-31/probes/probe-y.md, "6. A finding beside the question: the prelude's jars change with any change of the compiler"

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

## [S22] explorations/compile-ladder/plan-31/probes/switch-rehearsal.md, "5. One timing"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-31/probes/switch-rehearsal.md#5. One timing'`

explorations/compile-ladder/plan-31/probes/switch-rehearsal.md:228-235, 877 bytes.

~~~~
## 5. One timing

One timing, on a shared machine with other sessions running (load average 3.7 to 4.8 during it), the verifier off for the compiled run, `FORTRESS_THREADS=1`, OpenJDK 25, nproc 4, Intel Xeon @ 2.30GHz. The program, `DotU`: `Dot`'s two arrays of 1,000 `RR64`, and the loop `s += a[i] b[i]` over them run 5,000 times, 5 million iterations; both runs print `total = 2.4975E9`.

    compiled against the one library   real 1.4 s    (fortress run, JVM start included)
    walk, base build                   real 39.8 s   (JVM start and walk's load of the library included)

`Hello` alone takes 0.6 s compiled and 3.8 s under walk, so about 0.8 s against 36 s for the loop, some 45 times. It is one pair of runs, not taken together, and no claim about microGPT: the loop reads rank-1 arrays through `get` with boxed numbers and uses none of the library's reductions.
~~~~

## [S23] explorations/reviews/plan-review-2026-11-10.md, "7.3 What the first compiled timing says, and what it cannot say"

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

## [S24] explorations/java-baseline/REPORT.md, "7. The rehearsal's loop"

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

## [S25] explorations/compile-ladder/rung-method-forwarders/REPORT.md, "Decisions"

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

## [S26] explorations/compile-ladder/rung-method-forwarders/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-method-forwarders/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-method-forwarders/REPORT.md:11-17, 2509 bytes, cut at 2500.

~~~~
## What changed and why

Three edits of the code generator, in the members that the rung's section names.

1. **One method once (R-990; fork M1).** `CodeGen.dumpMethodChaining` gathered its candidates with `STypesUtil.allMethodsNotIdenticallyCovered`, which drops a declaration that a declaration of a strict subtype covers with an equivalent domain. It compared the two domains as schemas over each declaring trait's own static parameters, bounds included (`fullyReplacedMethodDomain`, STypesUtil.scala:1599). For `mx(self, other: T): T` in `Mmx[\T extends Mmx[\T\]\]` and in `Tord[\T extends Tord[\T\]\]` the two schemas differ in the bound, so neither covered the other, both stayed, and each got a forwarder under one name and descriptor. The gathering now calls the new `STypesUtil.allMethodsNotReplaced` (STypesUtil.scala:1748; CodeGen.java:980): a declaration is left out when another of the same name and kind, with self at the same position, is declared by a type strictly below its own and has the same parameter types without self, compared at the instance that the extends clauses give (`paramsWithoutSelfApart`, STypesUtil.scala:1780, the comparison of `providedAndOverridden`). The rule is a property of pairs of declarations, so the result does not depend on the order in which the methods are gathered.
2. **A body in an api's trait (R-732; fork M2).** The loop skipped every declaration without a body. A declaration read from an imported api never has one. `hasBodyInItsTrait` (CodeGen.java:1051) now keeps a body-less declaration whose declaring trait is named with an api and which has no `abstract` modifier, the reading of the checker's `isAbstractFnDecl`; a field's getter or setter stays skipped. The forwarder that `generateForwardingFor` then writes calls the static body, or for a generic method the closure finder, in the api trait's class of default methods, which the exporting component's jar holds.
3. **Self not first (R-571).** `generateForwardingFor` looks a forwarder up among the names and signatures of the object's dispatch methods, so as not to write it beside one. It built the signature to look up by removing parameter `selfIndex` from the static body's signature, whose self is always first; with self second it removed the first argument instead and found nothing, and the forwarder was written beside the dispatch method of the same name and descriptor. Where it is not narrowing it now removes parameter 0 (CodeGen.java:870-873). The narrowing call is u
~~~~

## [S27] explorations/coordinator/CLIMB-BATCH-31.md, "Forks the batch takes"

`facts-extract.sh 'doc:explorations/coordinator/CLIMB-BATCH-31.md#Forks the batch takes'`

explorations/coordinator/CLIMB-BATCH-31.md:600-632, 11702 bytes, cut at 2500.

~~~~
### Forks the batch takes

Of the forks below only H2 (item 5) is consequential, and its default builds nothing. Each other fork builds within a decision on record or chooses where the record leaves an implementation open, and each can be undone.

1. **B1. One record, two runs.** Run 1 is M, K, L, A, V and X; run 2 is T, O and E on run 1's landed tree. **Default: so.** Way not taken: one run of nine rungs, in which M and T would edit `CodeGen.generateForwardingFor` and `dumpMethodChaining` together, O would be built without V's two repairs, and E could meet K at a returned value. The reason: `references/batch.md`, "The go".
2. **B2. A's two compiled tests join the atomic runs.** **Default: `AtomicExprCompiled` and `AtomicFieldCompiled`, three runs each at four threads.** The reason: each is a test of a race.
3. **B3. Of the rows that climb batch 32's review offered, and R-1032, R-1033, R-1034, R-1035, four are built and the others wait.** R-1014 and R-1030 are rung E; R-1031 and R-1013 are tried by a run, in E and in M; R-1028, R-1029, R-1005, R-1007, R-1009, R-1010, R-1012, R-1015 and R-1035 wait for the batch after; R-1032 waits for review-queue item 552; R-1033 and R-1034 are no work of a batch. **Default: so.** Way not taken: a checker rung for R-1028 and R-1029 in run 1, about 0.7M, for two gaps that are no wall on the path to the switch-over.
4. **H1. Varargs is left out.** **Default: so; first rung once a program compiles against the one library.** Way not taken: a rung that compiles only a declaration whose body does not read the parameter, which no line of the library has. The reason: PROBES, section 2.
5. **H2. The prelude's half of the merge is in no run.** P-178 and P-37's exception ask that the prelude's number types take the form of a `value object` before the switch-over. The declaration alone compiles and then stops every compiled program, since the hand-written run-time class of each type extends a class that the code generator writes only for a trait (PROBES, section 8). **Default: it waits for a probe of the smaller way, in which the code generator writes for these objects what it writes for a trait today, and is then one rung; `NN32` and `RR32` of the prelude, which are traits there, go with it.** Way not taken: a rung tonight without a probe; or the larger way, a value object with a JVM payload in the code generator, which the switch-over needs and the carriers' review sized at about three rungs. The one library's half does not wait fo
~~~~

## [S28] explorations/compile-ladder/rung-atomic-expr-field/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-atomic-expr-field/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-atomic-expr-field/REPORT.md:11-15, 2051 bytes.

~~~~
## What changed and why

1. **The atomic expression** (`CodeGen.java:1977-1984`). The parser writes `atomic do ... end` as a `Block` marked atomic (`parser/DelimitedExpr.rats:155-163`) and `atomic e`, for any other body, as an `AtomicExpr` (`parser/Expression.rats:737-738`). The code generator compiled the first and had no case for the second, so `defaultCase` refused it. The new member `forAtomicExpr` makes the atomic block that holds the body alone, the node the parser makes for `atomic do e end`, and hands it to `forAtomicBlock`. The block's value is its last expression's (`doStatements`, `CodeGen.java:1651`), so the expression's value is its body's.
2. **A var field** (`CodeGen.java:4938-4961`, `:4976-5014`; `VarCodeGen.java:202-239`, `:325`). An object's `var` value parameter and `var` field of its body are kept in a `MutableFValue` cell. The object's JVM field holds the cell, is `public final`, and is written once, by the constructor (`MutableFieldVar.firstWrite`, `VarCodeGen.java:223`). `MutableFieldVar` is now a `MutableStaticBinding` whose cell is reached through the object, so a read and a write emit the code of a top-level `var`: the check `BaseTask.inATransaction()`, then `Transaction.TXRead`/`TXWrite` on the cell inside a transaction, or the cell's `getValue`/`setValue` outside one. A field that is not `var` is a `FieldVar`, as an immutable value parameter was, with the bytecode it had.
3. **A field captured by a loop body or a function expression.** Every nested code-generation context (a task, a closure) asks `isAMutableStaticBinding()` to decide whether it captures a cell or a copy (`CodeGen.java:5282`, `:5397`, `:5462` at the base). Because `MutableFieldVar` now is one, a loop body or a function expression inside an object's method captures the field's cell. On the base it captured a copy of the value, so a write from a loop body inside the object's own method was lost at one thread too. This defect was not in the ledger; the cell repairs it, and `compiler_tests/VarFieldCapturedCompiled` asserts it.
~~~~

## [S29] explorations/compile-ladder/rung-walk-transactions/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-transactions/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-walk-transactions/REPORT.md:11-17, 4708 bytes, cut at 2500.

~~~~
## What changed and why

Three rows, one at a time, each with its test first and its own commit, on branch `wip/rung-walk-transactions` from 229ff3c188 (whose code is that of run 2's landing, 2f1b01c2d1, the base build's commit; `git diff --name-only 2f1b01c2d1 229ff3c188` lists no file outside `explorations/`, `.claude/` and `docs/`).

1. **R-985, a nested block's reads (ce4bde5462).** A read records the reading transaction, the nested one (`interpreter/env/ValueNode.java:66-68` at 229ff3c188), and a writer aborts only active readers (`ValueNode.java:98-99`), which a nested transaction that has ended is not; so the commits of other blocks between the nested read and the outer write were lost. Now a nested transaction records each cell it reads (`ReferenceCell.getValue`, `ReferenceCell.java:183`; `Transaction.recordRead`, `interpreter/evaluator/transactions/Transaction.java:148`). At its commit it first makes its parent a reader of each such cell, under the cell's lock and while it is still active (`Transaction.answerForReadsAtParent`, `Transaction.java:161`, called from `commit`, `:268`; `ReferenceCell.addReaderFor`, `ReferenceCell.java:197`): a writer outside both then aborts the parent until it ends, and a writer that came between the read and the hand-over has already aborted the child, whose commit then fails. A transaction that does not commit is ended in `BaseTask.giveUpTransaction` (`interpreter/evaluator/tasks/BaseTask.java:147`, `leaveTransaction` at `:164`): its writes are discarded at once, where the team's walk left it active until the next access of a cell it wrote aborted it (`FortressTaskRunner.java:142-147` at 229ff3c188); a nested one hands its reads to its parent as at a commit; and where a writer has already aborted it, the nested block starts again in place of the exception, which was thrown on a stale read. A first form of the fix, which handed the reads over only for a transaction still active at the exception, kept x but lost u in 2 of 6 runs at four threads (`FAIL: x = 1100 of 1100 ..., u = 892 of 1100 after a nested block that threw`, and `u = 284`): the nested block had been aborted between its read and its `throw`, and its exception still reached the outer block's `catch`. The compiled path's `TXLeave` aborts in the same case; walk now does too. A top-level transaction's exception passes out as it is, as on the compiled path: its reads all came before any abort, since an aborted transaction's next access throws.
2. **R-952, trya
~~~~

## [S30] Specification/basic/expressions/atomic.tex, "Atomic Expressions"

`facts-extract.sh 'doc:Specification/basic/expressions/atomic.tex#Atomic Expressions'`

Specification/basic/expressions/atomic.tex:12-106, 4798 bytes, cut at 2500.

~~~~
\section{Atomic Expressions}
\seclabel{atomic}

\note{Modifiers on functionals such as \KWD{atomic} and \KWD{io} are not yet supported.}

\begin{Grammar}
\emph{FlowExpr} &::=&  \KWD{atomic} \emph{AtomicBack}\\
&$|$& \KWD{tryatomic} \emph{AtomicBack} \\

\emph{AtomicBack}
&::=& \emph{AssignExpr}\\
&$|$& \emph{OpExpr}\\
&$|$& \emph{DelimitedExpr}\\

\end{Grammar}

As Fortress is a parallel language, an executing Fortress program consists
of a set of threads (See \secref{threads-parallelism} for a discussion of
parallelism in Fortress).  In multithreaded programs,
it is often convenient for a thread to evaluate some expressions
\emph{atomically}.  For this purpose, Fortress provides \KWD{atomic}
expressions.


An \KWD{atomic} expression consists of \KWD{atomic}
followed by a \emph{body expression}.  Evaluating an \KWD{atomic}
expression is simply evaluating the body expression.  All reads and
all writes which occur as part of this evaluation will appear to occur
simultaneously in a single atomic step with respect to \emph{any}
action performed by any thread which is dynamically outside.  This is
specified in detail in \chapref{memory-model}.  The value and type of an
\KWD{atomic} expression are the value and type of its body expression.

A \KWD{tryatomic} expression consists of \KWD{tryatomic} followed by
an expression.  It acts exactly like \KWD{atomic} except that in
certain circumstances (see \secref{transactions}) it throws
\TYP{TryAtomicFailure} and discards the effects of its body.

A function or method with the modifier \KWD{atomic} acts as if its entire
body were surrounded in an \KWD{atomic} expression.
However, it is a static error if an API declares a functional \VAR{f}
with the modifier \KWD{atomic} but a component implementing the API
defines \VAR{f} whose body is an \KWD{atomic} expression without the
modifier.  Functionals with the modifier \KWD{io} cannot be called
within an \KWD{atomic} expression.  Thus, a
functional must not have both \KWD{atomic} and \KWD{io} modifiers.

When the body of an \KWD{atomic} expression completes abruptly, the
\KWD{atomic} expression completes abruptly in the same way.  If it
completes abruptly by exiting to an enclosing \KWD{label} expression,
writes within the block are retained and become visible to other
threads.  If it completes abruptly by throwing an uncaught exception,
all writes to objects allocated before the \KWD{atomic}
expression began evaluation are discarded.  Writes to newly
allocated objects are
~~~~

## [S31] explorations/compile-ladder/rung-exit-out-of-atomic/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-exit-out-of-atomic/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-exit-out-of-atomic/REPORT.md:11-18, 2506 bytes, cut at 2500.

~~~~
## What changed and why

Commits on `wip/rung-exit-out-of-atomic`: `eb2f652487` (the tests and the fix), `8bd7cfcf0a` (the expected failure of a sibling defect, R-1110), and the commit that adds this report and `record.md`.

- Compiled (`BaseTask.leaveTransaction`, `BaseTask.java:284-323`). Every compiled `atomic` block's handler takes every throwable of its body or its commit and calls `leaveTransaction` (`CodeGen.forAtomicBlock`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:2148-2181`, unchanged). An exit is a thrown `LabelExit` (F-373). `leaveTransaction` now commits the block's transaction when what leaves is a `LabelExit` (`BaseTask.java:303-309`): `transaction.TXCommit()` and `ftr.recordEndTransaction()`, the two calls of `endTransaction`. A commit that fails throws `TransactionAbortException`, which the branch takes as `t`, and the existing abort code then runs the block again where the abort names this transaction, or throws it on to the block of the ancestor that it names (`BaseTask.java:317-322`), as at a normal end, where the commit's abort reaches the same handler. Any other exception still goes through `TXLeave` and discards the writes (`:310-316`). The exit is thrown on after a commit that succeeds, so the label's handler takes it as before. A nested block's commit hands its reads and writes to its parent (`Transaction.TXCommit`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/Transaction.java:302-307`), so an exit that leaves a nested block and its outer one commits the inner into the outer, then the outer.
- Walk (`FortressTaskRunner.doItOnce`, `FortressTaskRunner.java:122-148`). Walk runs an atomic block in `doItOnce`, which committed only after a normal end and gave the transaction up uncommitted in its `finally`, so the cells kept the block's writes under a transaction that stayed active and was then aborted by the next reader (`interpreter/env/ReferenceCell.java`, `getValue`). A `catch (LabelException exit)` now commits as the normal end does and throws the exit on (`:133-141`); a commit that fails aborts the transaction and throws `AbortedException`, so that `doIt` runs the block again, as at a normal end. `NamedLabelException`, walk's exit with a target, extends `LabelException`. `forAtomicExpr` and `forTryAtomicExpr` both run `doItOnce` (`interpreter/evaluator/Evaluator.java:189`, `:216`).

The code generator is unchanged, so no compiled jar changes; the edit is in the runtime, which every compiled program 
~~~~

## [S32] explorations/compile-ladder/rung-walk-overloading-names/REPORT.md, "4. R-1358's trace"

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

## [S33] explorations/coordinator/process-engineering/owed-checks-35b-2026-12-05.md, "2. L.worker.1 (R-744)"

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

## [S34] explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md, "R-1280: the bounded ranges of rank 2 and 3 declare their own `every` and `atMost` (`157d9cc215`, `395c8f32fb`)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md#R-1280: the bounded ranges of rank 2 and 3 declare their own `every` and `atMost` (`157d9cc215`, `395c8f32fb`)'`

explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md:96-110, 3900 bytes, cut at 2500.

~~~~
### R-1280: the bounded ranges of rank 2 and 3 declare their own `every` and `atMost` (`157d9cc215`, `395c8f32fb`)

In the library's way for scalar ranges (`BoundedScalarRange` declares them, `Library/RangeInternals.fss:594-595`; its objects and `FullScalarRange` give the bodies, `:703`, `:711`, `:880`, `:888`, `:1063`, `:1081`): `BoundedRange2D` declares `every(s_i:ZZ32, s_j:ZZ32): BoundedRange2D` and `atMost(n_i:ZZ32, n_j:ZZ32): FullRange2D` (`:654-655`), and `BoundedRange3D` the same at rank 3 (`:669-670`); `LeftRange2D` (`:766-769`), `RightRange2D` (`:944-947`), `LeftRange3D` (`:816-819`) and `RightRange3D` (`:994-997`) give `combine2D(self.range1.every(s_i), self.range2.every(s_j))` and `combine2D(self.range1.atMost(n_i), self.range2.atMost(n_j))`, or `combine3D` of three; the traits `FullRange2D` (`:1158-1161`) and `FullRange3D` (`:1233-1236`) give both at their own type, as `FullScalarRange`'s `every` answers `FullScalarRange`. The api `Library/RangeInternals.fsi` declares each (`:271-284`, `:327-328`, `:347-348`, `:394-395`, `:416-417`, `:456-457`, `:480-481`), as it declares the scalar ranges'. Each new declaration lies below both inherited ones, so each class has one narrowest candidate. `javap -p -c` of the new `RangeInternals$LeftRange2D.class` (the fourteen components compiled with this rung's code):

    public RangeInternals$FullRange2D atMost(FZZ32, FZZ32);                 -> invokevirtual "atMost?" (the body)
    public fortress.FortressLibrary$\=FullRange?Tuple?...FZZ32?? atMost(\=Tuple?...?);   (BoundedRange's descriptor)
        20: invokevirtual #324   // Method atMost:(FZZ32;FZZ32;)LRangeInternals$FullRange2D;
    public fortress.FortressLibrary$\=Range?Tuple?...FZZ32?? atMost(\=Tuple?...?);       (Range's descriptor)
        20: invokevirtual #324   // Method atMost:(FZZ32;FZZ32;)LRangeInternals$FullRange2D;
    public RangeInternals$Range2D atMost(FZZ32, FZZ32);                      (Range2D's descriptor)
         3: invokevirtual #324   // Method atMost:(FZZ32;FZZ32;)LRangeInternals$FullRange2D;

and the same for `every` at `BoundedRange2D`, `Range2D`, `BoundedRange`'s and `Range`'s descriptors (`#318`). Walk's 40 programs of ranges (`tests/*Range*.fss` and those that call `atMost`, `every`, `Range2D`, `Range3D`, `truncL` or `truncR`) pass through `harness-one.sh` on the edited library: `OK (40 tests)`.

The compiled checker accepted `LeftRange2D` as it stood: the count stage's total was 0 on the base (the newest landed gate's `che
~~~~

## [S35] explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md, "Step 7 on the rung's list"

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

## [S36] explorations/compile-ladder/climb-batch-39b/RECORD.md, "The merged-diff review's corrections"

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

## [S37] explorations/compile-ladder/plan-31/probes/switch-rehearsal.md, "2. The walls, in the order met"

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

## [S38] explorations/compile-ladder/rung-walk-evaluator-where/REPORT.md, "1. What changed and why"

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

## [S39] SKEPTIC.md, "4. My programs, old code against new"

`facts-extract.sh 'doc:SKEPTIC.md#4. My programs, old code against new'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 341 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#4. My programs, old code against new        NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#4. My programs, old code against new -> no such file: SKEPTIC.md

fact

## [S40] explorations/compile-ladder/rung-checker-c5-forms/REPORT.md, "1. What changed and why"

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

## [S42] REPORT.md, "R-641"

`facts-extract.sh 'doc:REPORT.md#R-641'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 307 bytes, about 200 tokens.
Asked for, and where it is:
  doc:REPORT.md#R-641                                        NOT FOUND: no such file: REPORT.md
Not found (1): doc:REPORT.md#R-641 -> no such file: REPORT.md

facts-extract: end of part 1 of 1, the

## [S43] explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md, "R-641"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md#R-641'`

explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md:13-56, 5456 bytes, cut at 2500.

~~~~
### R-641: no transaction check at a mutable local that nothing captures (`680dbcd2ae`)

Compiled code asked `BaseTask.inATransaction()` before every read and write of a mutable local (`VarCodeGen.LocalMutableVar`). Review-queue item 635's answer: drop the check at a local that no closure, local function or task captures, by way 2. The change:

- `CodeGenMethodVisitor.atomicDepth` (`:51`) counts the atomic blocks of the method that enclose the code being written; `CodeGen.forAtomicBlock` (`:2676`) raises it around the block's body. It sits on the method visitor because `CodeGen` copies itself for each nested scope that goes on writing the same method (a local's body, a label, a `typecase` clause: `CodeGen.java:750`, `:2514`, `:3144`, `:5466` at the base), and the access must read the depth of the method, not of the copy that declared the local.
- `CodeGen.mutableLocalUses` (`:5435`) reads the local's scope, the `LocalVarDecl`'s body, once at its declaration: a name of the local in a function expression's or a local function's body, in a `do` of several fronts, or in a node that `ParallelismAnalyzer` marks worth parallelizing (the tasks that `genParallelExprs` makes), is a capture; a name in an atomic block or expression of the scope is a use in a block. `FreeVariables`' answer is a superset (every identifier), so the reading errs toward the check.
- `LocalMutableVar.access` (`VarCodeGen.java:505-512`): a captured local keeps today's code (the check); an access inside a block that does not enclose the declaration goes to the transaction with no check; an access of a local that no block of its scope names goes to the cell with no check; and an access outside such blocks of a local that a block names keeps the check.

The last clause departs from way 2, whose text gives such an access the plain cell access. A nested block's commit hands its writes to the enclosing transaction, not to the cell (`runtimeSystem/Transaction.java:300-365`), so where the method runs inside an outer `atomic` block a plain read after its own block misses its own write. Built with that clause removed (`VarCodeGen.java` compiled into a scratch folder ahead of the build, the guard program compiled into a private caches copy), the guard program never ends, and alone:

    component LitBump ... bump(): ZZ32 = do var t: ZZ32 := 0; atomic do t := t + 1 end; t := t + 10; atomic do t := t + 100 end; t end
    run(): () = do println("outside " bump()); var b: ZZ32 := 0; atomic do b := bump() e
~~~~

## [S44] SKEPTIC.md, "4. Findings and their homes"

`facts-extract.sh 'doc:SKEPTIC.md#4. Findings and their homes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 332 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#4. Findings and their homes                 NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#4. Findings and their homes -> no such file: SKEPTIC.md

facts-extract

## [S45] SKEPTIC.md, "Corrections made"

`facts-extract.sh 'doc:SKEPTIC.md#Corrections made'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 321 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Corrections made                            NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Corrections made -> no such file: SKEPTIC.md

facts-extract: end of pa

## [S46] explorations/compile-ladder/rung-walk-transactions/REPORT.md, "The count of the transaction log's entries for an uncaptured local"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-transactions/REPORT.md#The count of the transaction log's entries for an uncaptured local'`

explorations/compile-ladder/rung-walk-transactions/REPORT.md:55-80, 1724 bytes.

~~~~
## The count of the transaction log's entries for an uncaptured local

Walk's transaction log for a cell is its chain of `ValueNode`s: a write inside a transaction adds a node that holds the old one, each with a `ReadSet`, until the transaction ends. The probe, a program of the rung's scratch that is not committed (the brief commits nothing else under `explorations/`), runs under walk at one thread and holds inside its block until a class histogram is taken (`jcmd <pid> GC.class_histogram`, grepped for `interpreter.env.ValueNode` and `transactions.ReadSet`). Its first program, whole:

    component ProbeLogInBlock
    export Executable
    run(): () = do
      atomic do
        var n: ZZ32 := 0
        while n < 20000 do n := n + 1 end
        println("HOLD " n)
        deadline = nanoTime() + 25000000000
        while nanoTime() < deadline do () end
      end
    end
    end

The second declares `var n: ZZ32 := 0` before `atomic do`; the third writes `n` by `for i <- seq(1#20000) do n := n + 1 end` in place of the `while` loop. The live objects when it holds:

| program | base (229ff3c188) | after (7307463f5f) |
|---|---|---|
| `var n` declared in the block, written there 20,000 times | 20,054 `ValueNode`, 20,054 `ReadSet` | 54, 54 |
| `var n` declared outside the block, written in it 20,000 times | 20,054, 20,054 | 20,054, 20,054 |
| `var n` declared in the block, written 20,000 times by a `for i <- seq(1#20000)` body, a closure | 20,054, 20,054 (old code through `old-fortress.sh`) | 20,054, 20,054 |

So the uncaptured local declared in the block keeps 0 log entries where the base kept 20,000; the one declared outside keeps its log, so that it reverts; a local that a closure captures keeps it.
~~~~
