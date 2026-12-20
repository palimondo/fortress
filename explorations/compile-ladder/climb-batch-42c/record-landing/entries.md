<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that 47ec9dd49..369be63bc added, changed or removed (the batch 42c, landed at 8d7128af6, and the landing's own steps to 369be63bc), written by evidence.py. -->

# The entries that the range changed

- The batch, 47ec9dd49..8d7128af6: 67 entries: F-24, F-53, F-79, F-119, F-131, F-140, F-240, F-264, F-308, F-312, F-314, F-316, F-326, F-327, F-331, F-333, F-340, F-354, F-356, F-373, F-396, F-435, F-451, F-456, F-472, F-479, F-482, F-483, F-484, F-492, F-502, F-503, F-510, F-512, F-513, F-523, F-525, F-547, F-549, F-550, F-556, F-557, F-558, F-561, F-562, F-563, F-564, F-567, F-569, F-570, F-571, F-572, F-573, F-574, F-575, F-576, F-577, F-578, F-579, F-580, F-581, P-201, P-202, P-203, P-204, P-205, P-206
- After the landing, 8d7128af6..369be63bc: 0 entries
- Now over 600 characters: 67 of 67: F-24, F-53, F-79, F-119, F-131, F-140, F-240, F-264, F-308, F-312, F-314, F-316, F-326, F-327, F-331, F-333, F-340, F-354, F-356, F-373, F-396, F-435, F-451, F-456, F-472, F-479, F-482, F-483, F-484, F-492, F-502, F-503, F-510, F-512, F-513, F-523, F-525, F-547, F-549, F-550, F-556, F-557, F-558, F-561, F-562, F-563, F-564, F-567, F-569, F-570, F-571, F-572, F-573, F-574, F-575, F-576, F-577, F-578, F-579, F-580, F-581, P-201, P-202, P-203, P-204, P-205, P-206

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-24, changed

- Size: at the base 1026 characters; at the landing 1026 characters; now 1026 characters, over 600.
- Section now: "Execution model".

At the base:

- F-24 **Under walk, a native can raise a Fortress exception that a Fortress `catch` sees.** It throws a `FortressError` that holds the exception's object, as `ZZ32.overflow()` does for `IntegerOverflow` (F-132, overflow under walk). A native bound to a helper of `nativeHelpers/` raises the library's own exception where the helper raises one by its simple name, such as `DivisionByZero`: walk reads that name back from the class name that the class path's `LibraryNames` gives the simple name (F-336, the compiled half). So `DIV`, `REM` and `MOD` by zero on the five integer types raise `DivisionByZero` under walk (F-312). Any other Java exception of a native becomes a `ProgramError`, which no `catch` takes. Gated by the `overflows(...)` assertions of `tests/IntSemanticsRungI.fss`, and for a helper by `tests/NativeHelperRaiseWalk.fss` and, for each of the five types, `tests/<type>DivisionByZeroWalk.fss` and `tests/<type>RemainderByZeroWalk.fss`. Detail: `compile-ladder/rung-int-semantics-walk/REPORT.md` section 4.1.

Now:

- F-24 **Under walk, a native can raise a Fortress exception that a Fortress `catch` sees.** It throws a `FortressError` that holds the exception's object, as `ZZ32.overflow()` does for `IntegerOverflow` (F-132, overflow under walk). A native bound to a helper of `nativeHelpers/` raises the library's own exception where the helper raises one by its simple name, such as `DivisionByZero`: walk reads that name back from the class name that the class path's `LibraryNames` gives the simple name (F-336, the compiled half). So `DIV`, `REM` and `MOD` by zero on the nine integer types raise `DivisionByZero` under walk (F-312). Any other Java exception of a native becomes a `ProgramError`, which no `catch` takes. Gated by the `overflows(...)` assertions of `tests/IntSemanticsRungI.fss`, and for a helper by `tests/NativeHelperRaiseWalk.fss` and, for each of the five types, `tests/<type>DivisionByZeroWalk.fss` and `tests/<type>RemainderByZeroWalk.fss`. Detail: `compile-ladder/rung-int-semantics-walk/REPORT.md` section 4.1.

History blocks of the range:

- Written by the merged-diff review: 2026-12-20 11:50Z · rewritten · by climb batch 42c's merged-diff review: the integer types are nine since climb batch 42c's rung I (F-571; F-312 says nine)

## F-53, changed

- Size: at the base 1906 characters; at the landing 1906 characters; now 1906 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 42b's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 42b's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

Now:

- F-53 **At the last landed gate, climb batch 42c's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 42c's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-20 15:28Z · rewritten · by climb batch 42c commit stage: the last landed gate now climb batch 42c's: its distance.txt '#total 0' and '#crash none', its checker-count.txt '#total 0' and '#crash none'; figures unchanged

## F-79, changed

- Size: at the base 1223 characters; at the landing 1223 characters; now 1223 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-79 **In the interpreter's library, the numeral types are `NaturalNumeral[\n, r, v\]` and `RadixPointNumeral[\n, m, r, v\]`, traits whose static parameters are the four numbers.** They lie below `Numeral`, a sibling of the number types under `Number`, and each number type converts from them by a coercion generic over the four numbers. In that library (`Library/FortressLibrary.fsi`), `NaturalNumeral` lies below `AnyNaturalNumeral` and `RadixPointNumeral` below `AnyRadixPointNumeral`, which exclude each other; none declares a method, no value of them exists when a program runs, and no `=` is declared between a numeral type and a number type, in either order. The five integer types and `QQ` convert from `NaturalNumeral` exactly, `QQ` from `RadixPointNumeral` exactly, and `RR64` and `RR32` from both by one rounding through `simpleDoubleArith.numeralToDouble` and `numeralToFloat`. Under walk a numeral reaches these declarations where its place fixes a type (F-341). It builds P-174's numeral types in the one library. Tests: `ProjectFortress/tests/NumeralTypesWalk.fss`, `NumeralOwnTypeWalk.fss`, `NumeralStaticDesignWalk.fss`. Detail: `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why".

Now:

- F-79 **In the interpreter's library, the numeral types are `NaturalNumeral[\n, r, v\]` and `RadixPointNumeral[\n, m, r, v\]`, traits whose static parameters are the four numbers.** They lie below `Numeral`, a sibling of the number types under `Number`, and each number type converts from them by a coercion generic over the four numbers. In that library (`Library/FortressLibrary.fsi`), `NaturalNumeral` lies below `AnyNaturalNumeral` and `RadixPointNumeral` below `AnyRadixPointNumeral`, which exclude each other; none declares a method, no value of them exists when a program runs, and no `=` is declared between a numeral type and a number type, in either order. The nine integer types and `QQ` convert from `NaturalNumeral` exactly, `QQ` from `RadixPointNumeral` exactly, and `RR64` and `RR32` from both by one rounding through `simpleDoubleArith.numeralToDouble` and `numeralToFloat`. Under walk a numeral reaches these declarations where its place fixes a type (F-341). It builds P-174's numeral types in the one library. Tests: `ProjectFortress/tests/NumeralTypesWalk.fss`, `NumeralOwnTypeWalk.fss`, `NumeralStaticDesignWalk.fss`. Detail: `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the merged-diff review: 2026-12-20 11:50Z · rewritten · by climb batch 42c's merged-diff review: the integer types are nine since climb batch 42c's rung I (F-571; F-312 says nine)

Report sections that the entry cites: [S1] `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why".

## F-119, changed

- Size: at the base 2661 characters; at the landing 2661 characters; now 2661 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-119 **The library declares `+`, `-`, `MIN` and `MAX` between an array and a number as sixteen generic declarations, the scalar extension, and declares `+` and `-` with a number also as two functional methods of trait `Vector`.** The sixteen are the four operators between an `Array[\T,I\]` and a scalar `T`, in both orders, answering the unsized `Array[\T,I\]`, and the same four between a `Matrix[\T,n,m\]` and a `T`, in both orders, answering the sized `Matrix[\T,n,m\]`. At `Array`, `T` is bounded by `Number` and `AdditiveGroup[\T\]` for `+` and `-`, by `Number` and `StandardMin[\T\]` for `MIN`, and by `Number` and `StandardMax[\T\]` for `MAX`; `I` is bounded by `Index`. At `Matrix`, `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, and also by `StandardMin[\T\]` for `MIN` and by `StandardMax[\T\]` for `MAX`. At a `Vector[\T,n\]`, trait `Vector` declares `+` and `-` with the vector first as functional methods answering `Vector[\T,n\]` (`Library/FortressLibrary.fsi:1827-1828`; `one_library_tests/SizedScalarExtensionVectorChecked`). Not declared at a `Vector`: `+` and `-` with the number first, and `MIN` and `MAX` in either order. As top-level sized declarations P-45's positional rule refuses them beside the unsized block (F-75); as functional methods, a trait's number-first `+` breaks the Meet Rule beside the library's number-first `+` of an array unless the trait excludes `HasRank` (`tests/GenericTraitNumberFirstOperatorWalk.fss`; walk's reading of a generic trait's functional methods, F-252), and both paths refuse `MIN` and `MAX` under a method condition on the trait's parameter (R-1342). At a number type that a program declares, the two `Vector` methods run, and the eight declarations between a `Matrix` and a number raise `CastError` (F-264, the operators that cast and those built by `tabulate`). The bounds are read in `Library/FortressLibrary.fsi`. Gated by `tests/ArrayScalarExtension.fss`, `tests/ArrayOperatorsBesideLibrary.fss`, `one_library_tests/SizedScalarExtensionChecked`, `one_library_tests/SizedScalarExtensionVectorChecked` and `tests/SizedScalarExtensionWalk.fss`. The second imports the fixture `test_library/ArrayOperatorVocabulary`, which declares two overloads each of `MINMAX`, `+` and juxtaposition over the library's arrays. Walk checks such overloads against the library's only on a cold cache (F-269). So a pass of that test shows that they coexist with the library only if the run started from an empty cache. Detail: `reviews/library-scalar-extension-review.md`, change 1, the block's origin; the `Matrix` four, `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

Now:

- F-119 **The library declares `+`, `-`, `MIN` and `MAX` between an array and a number as sixteen generic declarations, the scalar extension, and declares `+` and `-` with a number also as two functional methods of trait `Vector`.** The sixteen are the four operators between an `Array[\T,I\]` and a scalar `T`, in both orders, answering the unsized `Array[\T,I\]`, and the same four between a `Matrix[\T,n,m\]` and a `T`, in both orders, answering the sized `Matrix[\T,n,m\]`. At `Array`, `T` is bounded by `Number` and `AdditiveGroup[\T\]` for `+` and `-`, by `Number` and `StandardMin[\T\]` for `MIN`, and by `Number` and `StandardMax[\T\]` for `MAX`; `I` is bounded by `Index`. At `Matrix`, `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, and also by `StandardMin[\T\]` for `MIN` and by `StandardMax[\T\]` for `MAX`. At a `Vector[\T,n\]`, trait `Vector` declares `+` and `-` with the vector first as functional methods answering `Vector[\T,n\]` (`Library/FortressLibrary.fsi:1883-1884`; `one_library_tests/SizedScalarExtensionVectorChecked`). Not declared at a `Vector`: `+` and `-` with the number first, and `MIN` and `MAX` in either order. As top-level sized declarations P-45's positional rule refuses them beside the unsized block (F-75); as functional methods, a trait's number-first `+` breaks the Meet Rule beside the library's number-first `+` of an array unless the trait excludes `HasRank` (`tests/GenericTraitNumberFirstOperatorWalk.fss`; walk's reading of a generic trait's functional methods, F-252), and both paths refuse `MIN` and `MAX` under a method condition on the trait's parameter (R-1342). At a number type that a program declares, the two `Vector` methods run, and the eight declarations between a `Matrix` and a number raise `CastError` (F-264, the operators that cast and those built by `tabulate`). The bounds are read in `Library/FortressLibrary.fsi`. Gated by `tests/ArrayScalarExtension.fss`, `tests/ArrayOperatorsBesideLibrary.fss`, `one_library_tests/SizedScalarExtensionChecked`, `one_library_tests/SizedScalarExtensionVectorChecked` and `tests/SizedScalarExtensionWalk.fss`. The second imports the fixture `test_library/ArrayOperatorVocabulary`, which declares two overloads each of `MINMAX`, `+` and juxtaposition over the library's arrays. Walk checks such overloads against the library's only on a cold cache (F-269). So a pass of that test shows that they coexist with the library only if the run started from an empty cache. Detail: `reviews/library-scalar-extension-review.md`, change 1, the block's origin; the `Matrix` four, `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: Library/FortressLibrary.fsi, rung I's hunks

Report sections that the entry cites: [S2] `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

## F-131, changed

- Size: at the base 1220 characters; at the landing 1492 characters; now 1492 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-131 **The one library's number tower is flat.** `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR64`, `RR32` and the numerals' trait `Numeral` are siblings under `Number`. Below `Numeral` lie the numeral types `NaturalNumeral` and `RadixPointNumeral`: each of the eight converts from `NaturalNumeral`, and `QQ`, `RR64` and `RR32` from `RadixPointNumeral` too (F-79). A numeral takes its type by the compiled checker's rule (F-342) and by walk's (F-341). Each wider integer type converts from each narrower one, and `RR64` from a `ZZ32`; a `ZZ64` goes into `RR64` only when written out (P-74). `QQ` converts from the five integer types, and `RR64` from `RR32` (F-139). `NN32` does not convert into `RR64`, where P-75 asks that it does; R-575 holds the conflict of that conversion with P-74. `Number` declares no `=`; each number type declares one at each number type that it converts from or into (F-324). It builds P-43, the flat tower. Gated by `tests/FlatTowerRungF.fss` for every type but `RR32` and the numeral types: that none is another's subtype, their coercions and `=`. `RR32`'s place is gated with F-139, and the numeral types' with F-79. Detail: `compile-ladder/rung-flat-tower/REPORT.md` sections 5 and 17.

Now:

- F-131 **The one library's number tower is flat.** `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR64`, `RR32`, the 8- and 16-bit `ZZ8`, `ZZ16`, `NN8` and `NN16` (F-571) and the numerals' trait `Numeral` are siblings under `Number`. Below `Numeral` lie the numeral types `NaturalNumeral` and `RadixPointNumeral`: each of the twelve converts from `NaturalNumeral`, and `QQ`, `RR64` and `RR32` from `RadixPointNumeral` too (F-79). A numeral takes its type by the compiled checker's rule (F-342) and by walk's (F-341). Each wider integer type converts from each narrower one, and `RR64` from a `ZZ32`; a `ZZ64` goes into `RR64` only when written out (P-74). `QQ` converts from the nine integer types, and `RR64` from `RR32` (F-139). `NN32` does not convert into `RR64`, where P-75 asks that it does; R-575 holds the conflict of that conversion with P-74, and R-1565 the four new types' edges into `RR32` and `RR64`, which wait with it. `Number` declares no `=`; each number type declares one at each number type that it converts from or into (F-324). It builds P-43, the flat tower. Gated by `tests/FlatTowerRungF.fss` for every type but `RR32`, the four new types and the numeral types: that none is another's subtype, their coercions and `=`. `RR32`'s place is gated with F-139, the four's with F-571, and the numeral types' with F-79. Detail: `compile-ladder/rung-flat-tower/REPORT.md` sections 5 and 17; `compile-ladder/rung-library-small-integer-types/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-20 10:32Z · rewritten · from `explorations/compile-ladder/rung-library-small-integer-types/record.md`, "For FACTS" · by climb batch 42c gather: rung I: the 8- and 16-bit integer types landed; F-131, F-308, F-312, F-314, F-316, F-327, F-331, F-340 and F-472 name them, as the rung record lists (cites [S3])

Report sections that the entry cites: [S4] `compile-ladder/rung-library-small-integer-types/REPORT.md`, "1. What changed and why".

## F-140, changed

- Size: at the base 3460 characters; at the landing 3583 characters; now 3583 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-140 **A `nat` or `int` size outside its kind's range is refused by the compiled checker, by walk and by the class loader, each through one function, `Naming.sizeOutOfKind`.** The compiled checker refuses one that is a literal or folded from literals; walk refuses one at run time, where it binds it to a static parameter; the class loader refuses to make a class at a size outside its parameter's kind (`Naming.refusedInstance`; `compiler_tests/NatArithBeyondRun`). The range is 0 to 4294967295 for `nat`, `NN32`'s values, and `ZZ32`'s range for `int`; where both kinds or neither are known, either range. A size not computed, a power at a negative exponent, which `sizeOp` leaves uncomputed, or under walk an operation beyond its long, fits neither (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java:1305-1317`). All three give one set of words: 'The static argument N is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.', the int form '... for an int parameter, whose values are those of ZZ32, -2147483648 to 2147483647.', and a form for either kind; the loader puts its instance's name first ('X: the static argument ...'). A size read as a value converts as a numeral does (P-40, P-173): a `ZZ32` where it is a size, refused statically where the checker knows it and it does not fit, and otherwise an `IntegerOverflow` where the value is made. The checker refuses it only as a written static argument of the unit's own generic function (`compiler_tests/XXXSizeAsValueTooLargeRefused.test`); a size that it infers at the call, a size at a callee that is a method, another component's function or an object's, and a size written at a name of several declarations compile and raise `IntegerOverflow` (R-1408). Walk departs at a size of 2^31 or more: it is a `ZZ64` under walk (F-20; R-387, walk's unconverted return); the compiled path raises `IntegerOverflow` there (`compiler_tests/SizeAsValueOverflowCompiled`). The checker types a size read as a value `ZZ32` (F-67). Limits: walk keeps a long's limit, past which a size is beyond every kind, and computes a size's operations in a long beside `Naming.sizeOp` (R-1564); a size read as a value is fitted to `ZZ32` also by the loader's stamp (`runtimeSystem/MethodInstantiater.java:226`) and by `FZZ32.makeSize` (`compiler/runtimeValues/FZZ32.java:36`), each with its own test of the bit length; and a numeral's fit to a fixed-size type stands in three tables (walk's `Numerals.java:248`, `CoercionOracle.scala:679-683`, `CoercionDesugarer.scala:39-42`). The choice a later worker would get wrong: adding a kind's bound or a refusal's words anywhere but `Naming`. It builds P-40, the curator's decision that sizes are checked, which sets this range. Gated by `compiler_tests/XXXNatRangeChecker`, `XXXNatArithRangeChecker`, `IntArithBeyondRun` (the loader's int kind at 2147483648) and `NatRtBigSize`, which compiles and dispatches in-range sizes above 2^31-1, and by `tests/NatPowerOutOfRangeWalk`, `NatBigSizeWalk`, `XXXNatBeyondNN32Walk`, `XXXIntBeyondZZ32Walk`, `XXXIntBelowZZ32Walk`, `XXXNatArithProductWalk` and `XXXNatArithSumWalk`; each `XXX` test passes because its program is refused. Detail: `compile-ladder/rung-size-range/REPORT.md` sections 6 and 12; the one function, its callers and its words, `compile-ladder/rung-runtime-size-decisions-once/REPORT.md`, sections 3, 4 and 10; the comment on a size not computed, its `SKEPTIC.md`, "9. Fixes".

Now:

- F-140 **A `nat` or `int` size outside its kind's range is refused by the compiled checker, by walk and by the class loader, each through one function, `Naming.sizeOutOfKind`.** The compiled checker refuses one that is a literal or folded from literals; walk refuses one at run time, where it binds it to a static parameter; the class loader refuses to make a class at a size outside its parameter's kind (`Naming.refusedInstance`; `compiler_tests/NatArithBeyondRun`). The range is 0 to 4294967295 for `nat`, `NN32`'s values, and `ZZ32`'s range for `int`; where both kinds or neither are known, either range. A size not computed, a power at a negative exponent, which `sizeOp` leaves uncomputed, or under walk a value beyond its long, fits neither (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java:1333-1341`). All three give one set of words: 'The static argument N is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.', the int form '... for an int parameter, whose values are those of ZZ32, -2147483648 to 2147483647.', and a form for either kind; the loader puts its instance's name first ('X: the static argument ...'). A size read as a value converts as a numeral does (P-40, P-173): a `ZZ32` where it is a size, refused statically where the checker knows it and it does not fit, and otherwise an `IntegerOverflow` where the value is made. The checker refuses it only as a written static argument of the unit's own generic function (`compiler_tests/XXXSizeAsValueTooLargeRefused.test`); a size that it infers at the call, a size at a callee that is a method, another component's function or an object's, and a size written at a name of several declarations compile and raise `IntegerOverflow` (R-1408). Walk departs at a size of 2^31 or more: it is a `ZZ64` under walk (F-20; R-387, walk's unconverted return); the compiled path raises `IntegerOverflow` there (`compiler_tests/SizeAsValueOverflowCompiled`). The checker types a size read as a value `ZZ32` (F-67). Limits: walk computes a size's operations by `Naming.sizeOp` and holds the result in a long, past which a size is beyond every kind; a size read as a value fits `ZZ32` by `sizeOutOfKind` at the int kind, in the loader's stamp (`runtimeSystem/MethodInstantiater.java:227`) and in `FZZ32.makeSize` (`compiler/runtimeValues/FZZ32.java:39`); and a numeral's fit to a fixed-size type stands in three tables, the 8- and 16-bit types' among them (walk's `Numerals.java:248-255`, `CoercionOracle.scala:678-685`, `CoercionDesugarer.scala:39-46`). The choice a later worker would get wrong: adding a kind's bound or a refusal's words anywhere but `Naming`. It builds P-40, the curator's decision that sizes are checked, which sets this range. Gated by `compiler_tests/XXXNatRangeChecker`, `XXXNatArithRangeChecker`, `IntArithBeyondRun` (the loader's int kind at 2147483648) and `NatRtBigSize`, which compiles and dispatches in-range sizes above 2^31-1, and by `tests/NatPowerOutOfRangeWalk`, `NatBigSizeWalk`, `XXXNatBeyondNN32Walk`, `XXXIntBeyondZZ32Walk`, `XXXIntBelowZZ32Walk`, `XXXNatArithProductWalk` and `XXXNatArithSumWalk`; each `XXX` test passes because its program is refused. Detail: `compile-ladder/rung-size-range/REPORT.md` sections 6 and 12; the one function, its callers and its words, `compile-ladder/rung-runtime-size-decisions-once/REPORT.md`, sections 3, 4 and 10; the comment on a size not computed, its `SKEPTIC.md`, "9. Fixes"; walk's operations through `sizeOp` and the value's fit, `compile-ladder/rung-sizes-decided-once-more/REPORT.md`, section 1.

History blocks of the range:

- Written by the gather: 2026-12-20 10:44Z · rewritten · from `explorations/compile-ladder/rung-sizes-decided-once-more/record.md`, "For FACTS" · by climb batch 42c gather: rung Z3: a written call decides its size conditions; F-140 and F-547 in the words of the rung record, their Naming.java citations on the merged tree (rung I moved them four lines further) (cites [S5])
- Written by the merged-diff review: 2026-12-20 11:50Z · rewritten · by climb batch 42c's merged-diff review: the citation's range ends where the cited functions end on main after the batch (I's hunks and Z3's skeptic's comment fix moved it)

Report sections that the entry cites: [S6] `SKEPTIC.md`, "9. Fixes".

## F-240, changed

- Size: at the base 979 characters; at the landing 979 characters; now 979 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 105 s and its distance stage 187 s at the last landed gate, climb batch 42b's.** The count table records no seconds, so its time is read from the file times of the gate's log. Those are the times of `checker-count/javac.txt` and `checker-count/run.txt`, and nothing ran beside the count stage. The distance table's `#seconds` row gives 187 s for its 14 components, 116 s of them for `FortressLibrary`. The stages ran on a 2.30 GHz Intel Xeon with 4 CPUs, as the table's `#machine` row gives. The distance stage started at a load of 0.12, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load and on a like host. Source: the file times of the gate's log, and `compile-ladder/climb-batch-42b/gate/distance.txt`. Detail, for how load lengthens a stage: `reviews/batch-16-review.md`, section 2.

Now:

- F-240 **The checker's count stage takes about 235 s and its distance stage 400 s at the last landed gate, climb batch 42c's.** The count table records no seconds, so its time is read from the file times of the gate's log. Those are the times of `checker-count/javac.txt` and `checker-count/run.txt`, and nothing ran beside the count stage. The distance table's `#seconds` row gives 400 s for its 14 components, 218 s of them for `FortressLibrary`. The stages ran on a 2.10 GHz Intel Xeon with 4 CPUs, as the table's `#machine` row gives. The distance stage started at a load of 0.29, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load and on a like host. Source: the file times of the gate's log, and `compile-ladder/climb-batch-42c/gate/distance.txt`. Detail, for how load lengthens a stage: `reviews/batch-16-review.md`, section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-20 15:28Z · rewritten · by climb batch 42c commit stage: climb batch 42c's gate: count stage about 235 s from the file times of checker-count/javac.txt (15:21:46) and run.txt (15:25:42), step 7's log written before (15:21:32), nothing beside it; distance.txt '#seconds 400 FortressLibrary 218', '#machine ... @ 2.10GHz ... load at start 0.29', '14 components in one JVM'

## F-264, changed

- Size: at the base 2351 characters; at the landing 2351 characters; now 2351 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-264 **In the interpreter's library, eighteen `Vector` and `Matrix` operators and three branches of the array factories get their declared type through the function `cast`, and so does the sub-array that `Array2`'s column and row subscripts pass to `Col` and `Row`.** `cast[\T\](x)` returns `x` if it has type `T`, and raises `CastError` if not (`Library/FortressLibrary.fss`). The operators are `Vector`'s `+`, binary and unary `-`, `scale` and `pmul`, and `Matrix`'s `+`, binary and unary `-`, `scale` and `pmul`, and the scalar extension's eight `+`, `-`, `MIN` and `MAX` between a `Matrix` and a scalar (F-119). Each builds its result with the inherited `map` or `ivmap`, typed `Array1` or `Array2`, and so through `replica`, the method that makes an array of the same layout. The factory branches are those of `__builtinFactory1`, `__immutableFactory1` and `__builtinFactory2` for an array whose lowest indices are 0, each cast to its factory's declared result type. The subscripts are `a[:, j]` and `a[i, :]`. Each builds its sub-array with a range subscript, which answers an unsized `Array`, and the cast gives it the sized `Array2` that the field of `Col` or `Row` takes. Seven bodies build with `fill` or `tabulate` and need no cast, since `Vector` and `Matrix` redeclare those two at their own type (F-158): the factories `vector(v)`, `tabulatedVector` and `matrix(v)`, `Matrix`'s `rmul` and `lmul`, and `Vector`'s `+` and `-` with a number (`Library/FortressLibrary.fss:2866-2867`; `tests/VectorOwnNumberScalarWalk.fss`, and compiled `one_library_tests/OneLibraryVectorOwnNumberScalar`). So the compiled checker accepts all these bodies (the distance stage). Under walk the first ten operators' casts hold at the eight number types (`tests/VectorMatrixCastsWalk.fss`). A `Vector` whose `replica` answers an array that is not a `Vector`, or a `Matrix` whose `replica` answers one that is not a `Matrix`, raises `CastError` at the first ten operators; this was observed in the rung's review, and no test asserts it. A `Matrix` at a number type that a program declares raises `CastError` at each operator that casts to `Matrix` (R-1356). Detail: `compile-ladder/rung-array-sites/REPORT.md` sections 1 and 5 (each change with its sites; walk's runs); `compile-ladder/rung-array-sites/SKEPTIC.md` section 3, finding 3 (the `CastError` case).

Now:

- F-264 **In the interpreter's library, eighteen `Vector` and `Matrix` operators and three branches of the array factories get their declared type through the function `cast`, and so does the sub-array that `Array2`'s column and row subscripts pass to `Col` and `Row`.** `cast[\T\](x)` returns `x` if it has type `T`, and raises `CastError` if not (`Library/FortressLibrary.fss`). The operators are `Vector`'s `+`, binary and unary `-`, `scale` and `pmul`, and `Matrix`'s `+`, binary and unary `-`, `scale` and `pmul`, and the scalar extension's eight `+`, `-`, `MIN` and `MAX` between a `Matrix` and a scalar (F-119). Each builds its result with the inherited `map` or `ivmap`, typed `Array1` or `Array2`, and so through `replica`, the method that makes an array of the same layout. The factory branches are those of `__builtinFactory1`, `__immutableFactory1` and `__builtinFactory2` for an array whose lowest indices are 0, each cast to its factory's declared result type. The subscripts are `a[:, j]` and `a[i, :]`. Each builds its sub-array with a range subscript, which answers an unsized `Array`, and the cast gives it the sized `Array2` that the field of `Col` or `Row` takes. Seven bodies build with `fill` or `tabulate` and need no cast, since `Vector` and `Matrix` redeclare those two at their own type (F-158): the factories `vector(v)`, `tabulatedVector` and `matrix(v)`, `Matrix`'s `rmul` and `lmul`, and `Vector`'s `+` and `-` with a number (`Library/FortressLibrary.fss:2958-2959`; `tests/VectorOwnNumberScalarWalk.fss`, and compiled `one_library_tests/OneLibraryVectorOwnNumberScalar`). So the compiled checker accepts all these bodies (the distance stage). Under walk the first ten operators' casts hold at the eight number types (`tests/VectorMatrixCastsWalk.fss`). A `Vector` whose `replica` answers an array that is not a `Vector`, or a `Matrix` whose `replica` answers one that is not a `Matrix`, raises `CastError` at the first ten operators; this was observed in the rung's review, and no test asserts it. A `Matrix` at a number type that a program declares raises `CastError` at each operator that casts to `Matrix` (R-1356). Detail: `compile-ladder/rung-array-sites/REPORT.md` sections 1 and 5 (each change with its sites; walk's runs); `compile-ladder/rung-array-sites/SKEPTIC.md` section 3, finding 3 (the `CastError` case).

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: Library/FortressLibrary.fss, rung I's hunks

## F-308, changed

- Size: at the base 1284 characters; at the landing 1478 characters; now 1478 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-308 **A `builtinPrimitive` binding over `NN32`, `NN64` or `Char` whose helper takes or answers a Java `int` or `long` compiles on the compiled path through the six transfer helpers.** Where the declaration says `NN32`, `NN64` or `Char`, and the helper has an `int` or a `long`, the rewrite of F-298 wraps that argument, or the call, in the matching transfer, as the compiler's prelude does; walk needs none. A helper overloaded at its arity gets no transfer (R-885), and the declared type is read by its simple name (R-886). `self` in a generic owner gets no transfer either, which no binding meets, since `NN32`, `NN64` and `Char` are not generic (`BuiltinPrimitiveRewriter.header`). The transfers are identities, so the checker passes whatever the helper computes: a binding over `NN32` to the signed `simpleIntArith.intLT` compiles and answers `true` for 2^31 < 1, as walk does. Test: `compiler_tests/NativeHelperTransferCompiled`, and the family guards `NativeHelperFamilyNN32Compiled`, `one_library_tests/NativeHelperFamilyNN64Compiled`, `compiler_tests/NativeHelperFamilyCharCompiled` and `NativeHelperFamilyUnsignedCompiled`. Detail: `compile-ladder/rung-natives-hard/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-natives-hard/SKEPTIC.md`, "The failure mode".

Now:

- F-308 **A `builtinPrimitive` binding over `NN32`, `NN64`, `Char`, `ZZ8`, `ZZ16`, `NN8` or `NN16` whose helper takes or answers a Java `int` or `long` compiles on the compiled path through the fourteen transfer helpers.** Where the declaration says one of these types, and the helper has an `int` or a `long`, the rewrite of F-298 wraps that argument, or the call, in the matching transfer, as the compiler's prelude does; walk needs none. A helper overloaded at its arity gets no transfer (R-885), and the declared type is read by its simple name (R-886). `self` in a generic owner gets no transfer either, which no binding meets, since none of these types is generic (`BuiltinPrimitiveRewriter.header`). The four 8- and 16-bit types' pairs are in their helper classes, named at `compiler/BuiltinPrimitiveRewriter.java`, `SMALL_INTEGER_HELPERS`, and matched again in `NamingCzar`. The transfers are identities, so the checker passes whatever the helper computes: a binding over `NN32` to the signed `simpleIntArith.intLT` compiles and answers `true` for 2^31 < 1, as walk does. Test: `compiler_tests/NativeHelperTransferCompiled`, and the family guards `NativeHelperFamilyNN32Compiled`, `one_library_tests/NativeHelperFamilyNN64Compiled`, `compiler_tests/NativeHelperFamilyCharCompiled` and `NativeHelperFamilyUnsignedCompiled`. Detail: `compile-ladder/rung-natives-hard/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-natives-hard/SKEPTIC.md`, "The failure mode".

History blocks of the range:

- Written by the gather: 2026-12-20 10:32Z · rewritten · from `explorations/compile-ladder/rung-library-small-integer-types/record.md`, "For FACTS" · by climb batch 42c gather: rung I: the 8- and 16-bit integer types landed; F-131, F-308, F-312, F-314, F-316, F-327, F-331, F-340 and F-472 name them, as the rung record lists (cites [S3])

Report sections that the entry cites: [S7] `compile-ladder/rung-natives-hard/REPORT.md`, "1. What changed and why"; [S8] `compile-ladder/rung-natives-hard/SKEPTIC.md`, "The failure mode".

## F-312, changed

- Size: at the base 1720 characters; at the landing 1907 characters; now 1907 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-312 **`DIV`, `REM` and `MOD` on `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ` throw `DivisionByZero` at a zero divisor.** `REM` and `MOD` name helpers of `nativeHelpers/` on both paths and keep every value the glue classes gave: `simpleIntArith.intRem` and `intMod`, `simpleLongArith.longRem` and `longMod`, `simpleUnsignedIntArith.unsignedIntRem` and `unsignedIntMod`, `simpleUnsignedLongArith.unsignedLongRem` and `unsignedLongMod` (through the transfers of F-308), and `simpleArbitraryPrecisionArith.rem` and `mod`. Under walk, `REM` and `MOD` at 626 pairs of operands printed what the glue classes printed. `REM` is the remainder of the truncating division, `MOD` of the floor division with the divisor's sign, and on the natural numbers `MOD` is the same as `REM`. Under walk, `ZZ32`'s, `ZZ64`'s, `ZZ`'s, `NN32`'s and `NN64`'s `DIV` raise `DivisionByZero` too: `ZZ64`'s by `longOverflowingDiv` and `ZZ`'s by `div`. A compiled helper raises `DivisionByZero` by its simple name, which the class path's `LibraryNames` maps to the exception class of the library in use (F-336); walk raises the library's `DivisionByZero` (F-24). Test: `tests/ZZ32RemainderByZeroWalk`, `ZZ64RemainderByZeroWalk`, `NN32RemainderByZeroWalk`, `NN64RemainderByZeroWalk`, `ZZRemainderByZeroWalk`, `NativeHelperFamilyRemainderWalk`, `ZZ32DivisionByZeroWalk`, `ZZ64DivisionByZeroWalk`, `ZZDivisionByZeroWalk`, `NN32DivisionByZeroWalk`, `NN64DivisionByZeroWalk`; `compiler_tests/NativeHelperFamilyRemainderCompiled`. Detail: `compile-ladder/rung-natives-remainders/REPORT.md`, "What changed and why"; `compile-ladder/rung-natives-integers/REPORT.md`, "What changed and why"; `compile-ladder/rung-natives-hard/REPORT.md`, "1. What changed and why".

Now:

- F-312 **`DIV`, `REM` and `MOD` on the nine integer types throw `DivisionByZero` at a zero divisor.** `REM` and `MOD` name helpers of `nativeHelpers/` on both paths and keep every value the glue classes gave: `simpleIntArith.intRem` and `intMod`, `simpleLongArith.longRem` and `longMod`, `simpleUnsignedIntArith.unsignedIntRem` and `unsignedIntMod`, `simpleUnsignedLongArith.unsignedLongRem` and `unsignedLongMod` (through the transfers of F-308), and `simpleArbitraryPrecisionArith.rem` and `mod`; on `ZZ8`, `ZZ16`, `NN8` and `NN16` (F-571) they name their own classes' helpers, over `SmallIntegers.div` and `simpleIntArith.intRem` and `intMod`, read in the code, which no run shows at a zero divisor. Under walk, `REM` and `MOD` at 626 pairs of operands printed what the glue classes printed. `REM` is the remainder of the truncating division, `MOD` of the floor division with the divisor's sign, and on the natural numbers `MOD` is the same as `REM`. Under walk, `ZZ32`'s, `ZZ64`'s, `ZZ`'s, `NN32`'s and `NN64`'s `DIV` raise `DivisionByZero` too: `ZZ64`'s by `longOverflowingDiv` and `ZZ`'s by `div`. A compiled helper raises `DivisionByZero` by its simple name, which the class path's `LibraryNames` maps to the exception class of the library in use (F-336); walk raises the library's `DivisionByZero` (F-24). Test: `tests/ZZ32RemainderByZeroWalk`, `ZZ64RemainderByZeroWalk`, `NN32RemainderByZeroWalk`, `NN64RemainderByZeroWalk`, `ZZRemainderByZeroWalk`, `NativeHelperFamilyRemainderWalk`, `ZZ32DivisionByZeroWalk`, `ZZ64DivisionByZeroWalk`, `ZZDivisionByZeroWalk`, `NN32DivisionByZeroWalk`, `NN64DivisionByZeroWalk`; `compiler_tests/NativeHelperFamilyRemainderCompiled`. Detail: `compile-ladder/rung-natives-remainders/REPORT.md`, "What changed and why"; `compile-ladder/rung-natives-integers/REPORT.md`, "What changed and why"; `compile-ladder/rung-natives-hard/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-20 10:32Z · rewritten · from `explorations/compile-ladder/rung-library-small-integer-types/record.md`, "For FACTS" · by climb batch 42c gather: rung I: the 8- and 16-bit integer types landed; F-131, F-308, F-312, F-314, F-316, F-327, F-331, F-340 and F-472 name them, as the rung record lists (cites [S3])

Report sections that the entry cites: [S9] `compile-ladder/rung-natives-remainders/REPORT.md`, "What changed and why"; [S10] `compile-ladder/rung-natives-integers/REPORT.md`, "What changed and why"; [S7] `compile-ladder/rung-natives-hard/REPORT.md`, "1. What changed and why".

## F-314, changed

- Size: at the base 1247 characters; at the landing 1455 characters; now 1455 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-314 **Under walk, `GCD` and `LCM` on the five integer types, `partitionL` on the four fixed widths, `CHOOSE` on `NN64` and `ZZ`, `ZZ`'s `cmp` and `nanoTime` name new helpers of `nativeHelpers/`, none of which holds static state.** There are 18 helpers. They keep every value that the glue classes gave, except that of `ZZ`'s `CHOOSE` out of range, which answers as F-316 states for the five integer types. The bindings build P-58 (every binding names a static helper), P-70 (`GCD` and `LCM` nonnegative) and P-73 (fixed-width overflow under walk, unsigned too). The helpers stand at the ends of `simpleIntArith`, `simpleLongArith`, `simpleUnsignedIntArith`, `simpleUnsignedLongArith` and `simpleArbitraryPrecisionArith`, and the fixed widths' helpers share one unsigned Euclid's algorithm, `simpleUnsignedLongArith.unsignedLongGcd`. `nanoTime` answers `ZZ64` in the one library, while the compiler's prelude declares it at `RR64`, so its type differs between the paths (R-75). Test: `tests/NativeHelperFamilyDivisorsWalk.fss`, `compiler_tests/NativeHelperFamilyDivisorsCompiled`. Detail: `compile-ladder/rung-natives-divisors/REPORT.md`, "1. What changed and why", whose table gives each string's line and its helper, and "5. Old against new".

Now:

- F-314 **Under walk, `GCD` and `LCM` on the five integer types, `partitionL` on the four fixed widths, `CHOOSE` on `NN64` and `ZZ`, `ZZ`'s `cmp` and `nanoTime` name new helpers of `nativeHelpers/`, none of which holds static state.** There are 18 helpers. They keep every value that the glue classes gave, except that of `ZZ`'s `CHOOSE` out of range, which answers as F-316 states for the integer types. The 8- and 16-bit types bind `GCD`, `LCM` and `CHOOSE` to helpers of their own classes over `SmallIntegers.gcd`, `lcm` and `choose`, which call `unsignedLongGcd` and `simpleIntArith.intOverflowingChoose` (F-571). The bindings build P-58 (every binding names a static helper), P-70 (`GCD` and `LCM` nonnegative) and P-73 (fixed-width overflow under walk, unsigned too). The helpers stand at the ends of `simpleIntArith`, `simpleLongArith`, `simpleUnsignedIntArith`, `simpleUnsignedLongArith` and `simpleArbitraryPrecisionArith`, and the fixed widths' helpers share one unsigned Euclid's algorithm, `simpleUnsignedLongArith.unsignedLongGcd`. `nanoTime` answers `ZZ64` in the one library, while the compiler's prelude declares it at `RR64`, so its type differs between the paths (R-75). Test: `tests/NativeHelperFamilyDivisorsWalk.fss`, `compiler_tests/NativeHelperFamilyDivisorsCompiled`. Detail: `compile-ladder/rung-natives-divisors/REPORT.md`, "1. What changed and why", whose table gives each string's line and its helper, and "5. Old against new".

History blocks of the range:

- Written by the gather: 2026-12-20 10:32Z · rewritten · from `explorations/compile-ladder/rung-library-small-integer-types/record.md`, "For FACTS" · by climb batch 42c gather: rung I: the 8- and 16-bit integer types landed; F-131, F-308, F-312, F-314, F-316, F-327, F-331, F-340 and F-472 name them, as the rung record lists (cites [S3])

Report sections that the entry cites: [S11] `compile-ladder/rung-natives-divisors/REPORT.md`, "1. What changed and why".

## F-316, changed

- Size: at the base 832 characters; at the landing 976 characters; now 976 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-316 **Under walk, `GCD` and `LCM` are nonnegative and `CHOOSE` answers 0 outside its range, on the five integer types.** `0 LCM 0` is 0. `n CHOOSE k` answers 0 for `k < 0`, or for `k > n` at a natural `n`; `tests/ChooseZZOutOfRangeWalk.fss` gates `ZZ`'s case. A `GCD`, `LCM` or `CHOOSE` result that its type cannot hold, such as a fixed width's `MIN GCD 0`, raises `IntegerOverflow` (F-132). `LCM` carries no sign, so code that takes a direction from it must compute the sign itself. The team's `tests/RangePrototype.fss` does so with `(a DIV (a GCD b)) DOT b`, `DOT` being multiplication. The library's ranges do not depend on that sign. Gated by `tests/IntSemanticsRungI.fss` for `GCD` and `LCM`, and by `tests/PowChooseLcmRungE.fss` for `CHOOSE`. Detail: `compile-ladder/rung-int-semantics-walk/REPORT.md` sections 4.2 and 7.

Now:

- F-316 **Under walk, `GCD` and `LCM` are nonnegative and `CHOOSE` answers 0 outside its range, on the nine integer types.** `0 LCM 0` is 0. `n CHOOSE k` answers 0 for `k < 0`, or for `k > n` at a natural `n`; `tests/ChooseZZOutOfRangeWalk.fss` gates `ZZ`'s case. A `GCD`, `LCM` or `CHOOSE` result that its type cannot hold, such as a fixed width's `MIN GCD 0`, raises `IntegerOverflow` (F-132). `LCM` carries no sign, so code that takes a direction from it must compute the sign itself. The team's `tests/RangePrototype.fss` does so with `(a DIV (a GCD b)) DOT b`, `DOT` being multiplication. The library's ranges do not depend on that sign. On `ZZ8`, `ZZ16`, `NN8` and `NN16` it holds by `SmallIntegers.gcd`, `lcm` and `choose`, read in the code, which no run shows outside the range. Gated by `tests/IntSemanticsRungI.fss` for `GCD` and `LCM`, and by `tests/PowChooseLcmRungE.fss` for `CHOOSE`. Detail: `compile-ladder/rung-int-semantics-walk/REPORT.md` sections 4.2 and 7.

History blocks of the range:

- Written by the gather: 2026-12-20 10:32Z · rewritten · from `explorations/compile-ladder/rung-library-small-integer-types/record.md`, "For FACTS" · by climb batch 42c gather: rung I: the 8- and 16-bit integer types landed; F-131, F-308, F-312, F-314, F-316, F-327, F-331, F-340 and F-472 name them, as the rung record lists (cites [S3])

## F-326, changed

- Size: at the base 2240 characters; at the landing 2241 characters; now 2241 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-326 **Both paths answer `SEQV` by the specification's rule.** Values of different types are never equivalent, value objects of one type compare field by field, floats by their bits, and reference objects and strings only with themselves. Walk does it in its value classes and `FTypeObject`'s field list. The compiled path does it in `equality.sEquiv`, which reads a `value` object by the mark `runtimeValues.ValueObjectMark` that the code generator adds to its class, and compares tuples element by element. Until the switch-over a compiled `===` reaches the prelude's `===` family first, which answers `ZZ32` and `ZZ64` values and booleans as the rule does, but floats and strings by `=` (R-908; P-38, the curator's rule that the prelude's text is not repaired). A float numeral bound to `RR64` under walk converts there, so it is `SEQV` a computed `RR64` of the same bits (F-341), and two string literals of one text are one object on both paths (F-343). The library's `=` on a tuple of four or more elements falls back to `SEQV` (R-923). Limit: `equalityRule.fields`, which `sEquiv` runs on a `value` object's declared fields, compares a field value that is no Fortress object by its `equals` (`nativeHelpers/equalityRule.java:92`), so a JVM `double` field, read by reflection as a `Double`, compares by `doubleToLongBits`, which makes all NaNs one, where P-168 asks floats compared by their bit patterns, as `sEquiv` compares an `FRR64` by `doubleToRawLongBits` (`equalityRule.java:45-47`): two flat `double` fields holding NaNs of different bits are strictly equivalent (R-1530), shown by a run of the helper on a Java stand-in class, with `0.0` against `-0.0` not equivalent (`reviews/value-types-overview-2026-12-17.md`, "Receipts", probe P1). Today every field of a compiled value object is a Fortress box, so no program reaches that branch, but a flat `double` field would. The representation design names its test, a JUnit test of `equalityRule` with two NaNs of different bits (`representation-design/01-table-and-codegen.md`, section 4.6). Tests: `tests/StrictEquivalenceRuleWalk.fss`, `tests/ValueObjectCC64Walk.fss`, `compiler_tests/StrictEquivalenceRuleCompiled.fss`. Detail: `compile-ladder/rung-seqv-meaning/REPORT.md`.

Now:

- F-326 **Both paths answer `SEQV` by the specification's rule.** Values of different types are never equivalent, value objects of one type compare field by field, floats by their bits, and reference objects and strings only with themselves. Walk does it in its value classes and `FTypeObject`'s field list. The compiled path does it in `equality.sEquiv`, which reads a `value` object by the mark `runtimeValues.ValueObjectMark` that the code generator adds to its class, and compares tuples element by element. Until the switch-over a compiled `===` reaches the prelude's `===` family first, which answers `ZZ32` and `ZZ64` values and booleans as the rule does, but floats and strings by `=` (R-908; P-38, the curator's rule that the prelude's text is not repaired). A float numeral bound to `RR64` under walk converts there, so it is `SEQV` a computed `RR64` of the same bits (F-341), and two string literals of one text are one object on both paths (F-343). The library's `=` on a tuple of four or more elements falls back to `SEQV` (R-923). Limit: `equalityRule.fields`, which `sEquiv` runs on a `value` object's declared fields, compares a field value that is no Fortress object by its `equals` (`nativeHelpers/equalityRule.java:100`), so a JVM `double` field, read by reflection as a `Double`, compares by `doubleToLongBits`, which makes all NaNs one, where P-168 asks floats compared by their bit patterns, as `sEquiv` compares an `FRR64` by `doubleToRawLongBits` (`equalityRule.java:53-55`): two flat `double` fields holding NaNs of different bits are strictly equivalent (R-1530), shown by a run of the helper on a Java stand-in class, with `0.0` against `-0.0` not equivalent (`reviews/value-types-overview-2026-12-17.md`, "Receipts", probe P1). Today every field of a compiled value object is a Fortress box, so no program reaches that branch, but a flat `double` field would. The representation design names its test, a JUnit test of `equalityRule` with two NaNs of different bits (`representation-design/01-table-and-codegen.md`, section 4.6). Tests: `tests/StrictEquivalenceRuleWalk.fss`, `tests/ValueObjectCC64Walk.fss`, `compiler_tests/StrictEquivalenceRuleCompiled.fss`. Detail: `compile-ladder/rung-seqv-meaning/REPORT.md`.

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: nativeHelpers/equalityRule.java, rung I's hunks

Report sections that the entry cites: [S12] `reviews/value-types-overview-2026-12-17.md`, "Receipts".

## F-327, changed

- Size: at the base 1289 characters; at the landing 1433 characters; now 1433 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-327 **The integers' shifts and powers over `AnyIntegral` convert their count or exponent in Fortress and call public bare bindings at narrow headers.** `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ` keep `LSHIFT`, `RSHIFT` and `^` over `AnyIntegral` (and `ZZ`'s `shift`) as plain Fortress around a public bare `builtinPrimitive` binding at a `ZZ32` count (`ZZ32`, `NN32`, `ZZ`) or a `ZZ64` count (`ZZ64`, `NN64`) and a `ZZ32` exponent, declared in the api. The private functions `shiftCount32`, `shiftCount64` and `powerCount32` of `Library/FortressLibrary.fss`, and `countNN32` and `exponentNN32` of `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss`, keep the saturation of `shiftCount` and the sign and parity of `powCount`, methods of the glue class `interpreter/glue/prim/ZZ32.java`: a `ZZ` count or exponent is clamped in `ZZ` and then read by `.asZZ32`. A `ZZ32` count or exponent reaches its bare binding directly. P-69 (the shifts as bit operators, `ZZ`'s `shift` exact) and P-153 (the integer power by its base) hold on both paths at these declarations. Every value of the walk guard is the glue's. Test: `tests/NativeHelperShiftPowerWalk`, `compiler_tests/NativeHelperFamilyShiftPowerCompiled`. Detail: `compile-ladder/rung-natives-shift-power/REPORT.md`, "What changed and why".

Now:

- F-327 **The integers' shifts and powers over `AnyIntegral` convert their count or exponent in Fortress and call public bare bindings at narrow headers.** `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ` and the 8- and 16-bit `ZZ8`, `ZZ16`, `NN8` and `NN16` keep `LSHIFT`, `RSHIFT` and `^` over `AnyIntegral` (and `ZZ`'s `shift`) as plain Fortress around a public bare `builtinPrimitive` binding at a `ZZ32` count (`ZZ32`, `NN32`, `ZZ` and the four, through `countNN32` and `exponentNN32`) or a `ZZ64` count (`ZZ64`, `NN64`) and a `ZZ32` exponent, declared in the api. The private functions `shiftCount32`, `shiftCount64` and `powerCount32` of `Library/FortressLibrary.fss`, and `countNN32` and `exponentNN32` of `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss`, keep the saturation of `shiftCount` and the sign and parity of `powCount`, methods of the glue class `interpreter/glue/prim/ZZ32.java`: a `ZZ` count or exponent is clamped in `ZZ` and then read by `.asZZ32`. A `ZZ32` count or exponent reaches its bare binding directly. P-69 (the shifts as bit operators, `ZZ`'s `shift` exact) and P-153 (the integer power by its base) hold on both paths at these declarations. Every value of the walk guard is the glue's. Test: `tests/NativeHelperShiftPowerWalk`, `tests/SmallIntegerTypes` for the four, `compiler_tests/NativeHelperFamilyShiftPowerCompiled`. Detail: `compile-ladder/rung-natives-shift-power/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-20 10:32Z · rewritten · from `explorations/compile-ladder/rung-library-small-integer-types/record.md`, "For FACTS" · by climb batch 42c gather: rung I: the 8- and 16-bit integer types landed; F-131, F-308, F-312, F-314, F-316, F-327, F-331, F-340 and F-472 name them, as the rung record lists (cites [S3])

Report sections that the entry cites: [S13] `compile-ladder/rung-natives-shift-power/REPORT.md`, "What changed and why".

## F-331, changed

- Size: at the base 1325 characters; at the landing 1613 characters; now 1613 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-331 **The integer types convert by checked `as…` getters that raise `IntegerOverflow`, `bitsAs…` getters for the bits, and the low-bits names on every type where they apply, and `ZZ` converts out only by its getters.** On `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ`, the getters `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ` keep the value or raise `IntegerOverflow`. Of the 25, 5 are identities, 7 equal the coercions, and 13 can raise: 8 of them are Fortress bodies or compositions, and 5 are bare helper bindings. `bitsAsNN32` of `ZZ32` and `bitsAsNN64` of `ZZ64` equal `unsigned`, and `bitsAsZZ32` of `NN32` and `bitsAsZZ64` of `NN64` equal `signed`. `narrow`, `widen`, `signed`, `unsigned` and `big` keep the bits, each on every type where it applies; on a value that already has its result type, as `widen` of a `ZZ64`, each returns the value. `ZZ` has `big` only. Meaning: under walk no conversion goes through a coercion, and `narrow(z)` of a `ZZ` finds no declaration (write `z.asZZ32`); until the switch-over the compiled prelude has 8 of the 25 getters and no `big` (R-349). F-32 counts the bindings. Tests: `tests/IntegerConversionsWalk`, `compiler_tests/IntegerConversionHelpersCompiled`, `compiler_tests/XXXZZNarrowRungP`. Detail: `compile-ladder/rung-integer-conversions/REPORT.md`, "What changed and why".

Now:

- F-331 **The integer types convert by checked `as…` getters that raise `IntegerOverflow`, `bitsAs…` getters for the bits, and the low-bits names on every type where they apply, and `ZZ` converts out only by its getters.** On the nine integer types, the getters `asZZ8`, `asZZ16`, `asNN8`, `asNN16`, `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ` keep the value or raise `IntegerOverflow`. Of the 81, 9 are identities, 26 equal the coercions, and 46 can raise; of the 25 among the five wider types, 13 can raise: 8 of them are Fortress bodies or compositions, and 5 are bare helper bindings. `bitsAsNN32` of `ZZ32` and `bitsAsNN64` of `ZZ64` equal `unsigned`, and `bitsAsZZ32` of `NN32` and `bitsAsZZ64` of `NN64` equal `signed`; `bitsAsNN8` of `ZZ8`, `bitsAsNN16` of `ZZ16`, `bitsAsZZ8` of `NN8` and `bitsAsZZ16` of `NN16` keep the bits likewise, and the 8- and 16-bit types have none of the low-bits names (F-571). `narrow`, `widen`, `signed`, `unsigned` and `big` keep the bits, each on every type where it applies; on a value that already has its result type, as `widen` of a `ZZ64`, each returns the value. `ZZ` has `big` only. Meaning: under walk no conversion goes through a coercion, and `narrow(z)` of a `ZZ` finds no declaration (write `z.asZZ32`); until the switch-over the compiled prelude has 8 of the 25 getters and no `big` (R-349). F-32 counts the bindings. Tests: `tests/IntegerConversionsWalk`, `tests/SmallIntegerTypes`, `compiler_tests/IntegerConversionHelpersCompiled`, `compiler_tests/XXXZZNarrowRungP`. Detail: `compile-ladder/rung-integer-conversions/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-20 10:32Z · rewritten · from `explorations/compile-ladder/rung-library-small-integer-types/record.md`, "For FACTS" · by climb batch 42c gather: rung I: the 8- and 16-bit integer types landed; F-131, F-308, F-312, F-314, F-316, F-327, F-331, F-340 and F-472 name them, as the rung record lists (cites [S3])

Report sections that the entry cites: [S14] `compile-ladder/rung-integer-conversions/REPORT.md`, "What changed and why".

## F-333, changed

- Size: at the base 2808 characters; at the landing 2808 characters; now 2808 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-333 **The one library's arrays hold their elements in a Java-backed store in a field, which walk answers with its own `AtomicArray`.** `NativeArray` is a plain component: `PrimitiveArray` and `PrimImmutableArray` hold a `JavaArrayStore` of `FortressLibrary` in the field `mem` and read through `cast[\T\]`, and `PrimImmutableRR64Array` holds a `JavaRR64ArrayStore`. `PrimImmutableRR64Array` is in the api, and no factory chooses it (P-84, arrays stored unboxed; P-192, array decision A: the loader's layout by the element type's representation). The stores' 7 bindings name `nativeHelpers/arrayOps` over the compiled `FortressArrayStore`, an `Object[]`, and `FortressRR64ArrayStore`, a `double[]`; NamingCzar's walk-world table reads the two classes as the two traits. Every array that the one library's factories make, a `Vector`, `Matrix`, `Array1`, `Array2` or `Array3` at any element type, holds its elements in one `PrimitiveArray`: the `mem` field of `__DefaultVector`, `__DefaultMatrix`, `__DefaultArray2` or `__DefaultArray3`, or `array1`'s last arm bare (`Library/FortressLibrary.fss:2876`, `:3307`, `:3100`, `:3569`, `:2923`). So `PrimitiveArray`'s field chooses the store of every array, below the factories, with no change to the code generator or the class loader: a probe's scratch patch gave every `RR64` array of C4 and C5 a `double[]` store there, with the quick checks' values unchanged (`perf-probes/unboxed-store/REPORT.md`, sections 2 and 3). The class loader can instead give the instance a `double[]` field, and neither way makes microGPT's step faster at one thread while its reads return boxes (F-497, the `double[]` stores' speed). Walk's loader answers each `arrayOps` name with `ArrayOps$<name>` over `FortressBuiltin`'s private `JavaArrayStoreObject`, an `AtomicArray`, and `JavaRR64ArrayStoreObject`, a `double[]`, and refuses a name with no operation at load. A second initialisation of an element is ignored by walk's `AtomicArray` store and by the compiled `FortressArrayStore` (R-466); the two `RR64` stores, walk's `JavaRR64ArrayStoreObject` and the compiled `FortressRR64ArrayStore`, write it and answer `true`, as `PrimImmutableRR64Array`'s glue did. Walk's former glue classes of the three arrays, `interpreter/glue/prim/PrimitiveArray.java`, `PrimImmutableArray.java` and `PrimImmutableRR64Array.java`, stay in the tree, and no file names them, a worker's choice (`rung-array-store/REPORT.md`, "Decisions", item 9); the reader's and the writer's glue classes stay too. Tests: `tests/ArrayStoreWalk`, `ArrayStoreRR64Walk`, `ArrayInitOnceWalk`, `ArrayOpsMisspeltWalk`, `compiler/runtimeValues/ArrayStoreJUTest`. Detail: `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; where the elements live, `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

Now:

- F-333 **The one library's arrays hold their elements in a Java-backed store in a field, which walk answers with its own `AtomicArray`.** `NativeArray` is a plain component: `PrimitiveArray` and `PrimImmutableArray` hold a `JavaArrayStore` of `FortressLibrary` in the field `mem` and read through `cast[\T\]`, and `PrimImmutableRR64Array` holds a `JavaRR64ArrayStore`. `PrimImmutableRR64Array` is in the api, and no factory chooses it (P-84, arrays stored unboxed; P-192, array decision A: the loader's layout by the element type's representation). The stores' 7 bindings name `nativeHelpers/arrayOps` over the compiled `FortressArrayStore`, an `Object[]`, and `FortressRR64ArrayStore`, a `double[]`; NamingCzar's walk-world table reads the two classes as the two traits. Every array that the one library's factories make, a `Vector`, `Matrix`, `Array1`, `Array2` or `Array3` at any element type, holds its elements in one `PrimitiveArray`: the `mem` field of `__DefaultVector`, `__DefaultMatrix`, `__DefaultArray2` or `__DefaultArray3`, or `array1`'s last arm bare (`Library/FortressLibrary.fss:2968`, `:3399`, `:3192`, `:3661`, `:3015`). So `PrimitiveArray`'s field chooses the store of every array, below the factories, with no change to the code generator or the class loader: a probe's scratch patch gave every `RR64` array of C4 and C5 a `double[]` store there, with the quick checks' values unchanged (`perf-probes/unboxed-store/REPORT.md`, sections 2 and 3). The class loader can instead give the instance a `double[]` field, and neither way makes microGPT's step faster at one thread while its reads return boxes (F-497, the `double[]` stores' speed). Walk's loader answers each `arrayOps` name with `ArrayOps$<name>` over `FortressBuiltin`'s private `JavaArrayStoreObject`, an `AtomicArray`, and `JavaRR64ArrayStoreObject`, a `double[]`, and refuses a name with no operation at load. A second initialisation of an element is ignored by walk's `AtomicArray` store and by the compiled `FortressArrayStore` (R-466); the two `RR64` stores, walk's `JavaRR64ArrayStoreObject` and the compiled `FortressRR64ArrayStore`, write it and answer `true`, as `PrimImmutableRR64Array`'s glue did. Walk's former glue classes of the three arrays, `interpreter/glue/prim/PrimitiveArray.java`, `PrimImmutableArray.java` and `PrimImmutableRR64Array.java`, stay in the tree, and no file names them, a worker's choice (`rung-array-store/REPORT.md`, "Decisions", item 9); the reader's and the writer's glue classes stay too. Tests: `tests/ArrayStoreWalk`, `ArrayStoreRR64Walk`, `ArrayInitOnceWalk`, `ArrayOpsMisspeltWalk`, `compiler/runtimeValues/ArrayStoreJUTest`. Detail: `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; where the elements live, `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: Library/FortressLibrary.fss, rung I's hunks

Report sections that the entry cites: [S15] `rung-array-store/REPORT.md`, "Decisions"; [S16] `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; [S17] `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

## F-340, changed

- Size: at the base 1743 characters; at the landing 2068 characters; now 2068 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-340 **On the compiled path a folded constant at a typed place of `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `RR64` or `RR32` is that type's constant.** A radix-point numeral, as written or folded, is rounded once from its exact value, as the specification asks, "at most one floating-point rounding error" (`basic/expressions/literals.tex`, "Literals"); walk rounds a radix-point numeral once too (F-79). A numeral as written there is its type's own coercion, folded (F-347). The coercion desugarer types a folded constant, a negative one among them, at the place's type, and leaves a numeral as written its call of the type's numeral coercion (`compiler/desugarer/CoercionDesugarer.scala`). The code generator emits the type's `make` for the first, a float from `roundToDouble` or `roundToFloat` (`compiler/codegen/CodeGen.java`, `forIntLiteralExpr`, `forFloatLiteralExpr`), and folds the coercion's body for the second, so `x: RR64 = 0.9999999999999999` is below 1.0. A place whose value is no JVM constant and whose type names no type parameter is filled before `run()`, so a coercion that raises there stops the program before `run()`; a place whose type names a type parameter is filled at its first evaluation (F-347, the place's one value), so a coercion that raises there raises at that evaluation, read in the code, which no test runs. Tests: `compiler_tests/FloatNumeralOneRounding.test`, `NumeralCoercionOnceCompiled.test`, `NumeralCoercionRaisesCompiled.test`, `library_tests/NumeralFoldFloats.test`. Detail: `compile-ladder/rung-literal-fold/REPORT.md`, "What changed and why"; `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-natives-float/REPORT.md`, "Defects, each with its home".

Now:

- F-340 **On the compiled path a folded constant at a typed place of `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `RR64`, `RR32`, `ZZ8`, `ZZ16`, `NN8` or `NN16` is that type's constant.** A radix-point numeral, as written or folded, is rounded once from its exact value, as the specification asks, "at most one floating-point rounding error" (`basic/expressions/literals.tex`, "Literals"); walk rounds a radix-point numeral once too (F-79). A numeral as written there is its type's own coercion, folded (F-347). The coercion desugarer types a folded constant, a negative one among them, at the place's type, and leaves a numeral as written its call of the type's numeral coercion (`compiler/desugarer/CoercionDesugarer.scala`). The code generator emits the type's `make` for the first, a float from `roundToDouble` or `roundToFloat` (`compiler/codegen/CodeGen.java`, `forIntLiteralExpr`, `forFloatLiteralExpr`), and folds the coercion's body for the second, so `x: RR64 = 0.9999999999999999` is below 1.0. A place whose value is no JVM constant and whose type names no type parameter is filled before `run()`, so a coercion that raises there stops the program before `run()`; a place whose type names a type parameter is filled at its first evaluation (F-347, the place's one value), so a coercion that raises there raises at that evaluation, read in the code, which no test runs. The 8- and 16-bit types' ranges are among the desugarer's (`compiler/desugarer/CoercionDesugarer.scala`), and their constant is made by `FZZ`'s `numberAsZZ8` and its siblings through the type's checked helper. Tests: `tests/NumeralCoercionBodyWalk.fss` for `NN8` and `ZZ16`, compiled on step 7's list, `compiler_tests/FloatNumeralOneRounding.test`, `NumeralCoercionOnceCompiled.test`, `NumeralCoercionRaisesCompiled.test`, `library_tests/NumeralFoldFloats.test`. Detail: `compile-ladder/rung-literal-fold/REPORT.md`, "What changed and why"; `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; `compile-ladder/rung-natives-float/REPORT.md`, "Defects, each with its home".

History blocks of the range:

- Written by the gather: 2026-12-20 10:32Z · rewritten · from `explorations/compile-ladder/rung-library-small-integer-types/record.md`, "For FACTS" · by climb batch 42c gather: rung I: the 8- and 16-bit integer types landed; F-131, F-308, F-312, F-314, F-316, F-327, F-331, F-340 and F-472 name them, as the rung record lists (cites [S3])

Report sections that the entry cites: [S18] `basic/expressions/literals.tex`, "Literals"; [S19] `compile-ladder/rung-literal-fold/REPORT.md`, "What changed and why"; [S1] `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; [S20] `compile-ladder/rung-natives-float/REPORT.md`, "Defects, each with its home".

## F-354, changed

- Size: at the base 10508 characters; at the landing 10902 characters; now 10902 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-354 **Two cold compiles of one source by one build of the compiler give the same class files, whatever else their JVMs compiled and wherever the source sits, and two runs of one compiled program stamp the same classes.** The checker's typing of a reference to an overloaded name (`scala_src/typechecker/impls/Functionals.scala`, `declaredBefore`; R-1487) lists the arrows of the reference's type, and of its overloading type and schema, which the code generator names a reference with written static arguments by, in the order of their declarations: the file's name without its folder, line, column, then the printed arrow (observed in runs before and after, under the default hashes, `-XX:hashCode=0` and `=3`; the reference's own overloadings, which calls read, and `STypeEnv`'s binding of the name keep identity order, read in the code, and no run shows bytes that depend on them). The code generator numbers a component's task classes within the component, from 0 in the order in which it meets them (R-1488; `NamingCzar.gensymTaskName(String, int[])`, `CodeGen.taskClasses`; the class's name, F-557), so a component's jar does not depend on what else its JVM compiled: `RangeInternals` compiled alone and inside `OneLibraryComponents.test` gave the same jar, and the fourteen jars of that group equalled the old code's after their task classes were renumbered (observed in runs at `09abfe223b`'s code); no prelude component, compiled test or other group was compared. The desugarer numbers its temporaries (`unit✎N`, `reduction✎N`, `x✎N`, the assignment and pattern temporaries), which a closure keeps as field names (`compiler/codegen/VarCodeGen.java:627`), by a counter of the compilation unit that its first desugaring starts and its later ones continue (`nodes_util/DesugarerUtil.java`, `beginUnit`, `resumeUnit`, `endUnit`; walk's own rewriting keeps one counter over the JVM, whose names reach no class file), so `Library/String.fss` compiled alone gives the jar that `OneLibraryComponents.test` gives, and `TempNames` alone the jar it gives after another component in one JVM. A DSL template's binder that the expansion renames for hygiene (`k-gN`), which a closure that captures it keeps as a field name, is numbered within the unit's expansion (`syntax_abstractions/phases/Transform.java`, `fresh`), so a component that imports a grammar gives alone the jar that it gives after another grammar's user in one JVM (observed in a probe at `a0655dde47`'s code: `k-g1` both ways, where the JVM's counter gave `k-g6` and `k-g15`). No generated name holds a folder: each class's SourceFile attribute is the source's base name, as javac's (`compiler/codegen/ManglingClassWriter.java`, `visitSource`), and a generic function's instance-table field and the method of a reference that admits several overloads are named by places whose files keep their names and lose their folders (`runtimeSystem/Naming.java`, `withoutFolders`, called by `cacheTableName` and `compiler/OverloadRewriteVisitor.java`), so 26 programs compiled as one group from a folder inside the tree and one outside gave the same jars, and no jar of the prelude, the one library or the one-library tests names a folder (a closure's class name would hold the two files of a span that begins in one file and ends in another, `nodes_util/Span.java`, `toStringWithoutFiles`: read in the code, and no jar of these runs or of the APL program names a folder); the fourteen one-library jars and the prelude's five equal the old code's once SourceFile paths, place folders and temporaries' numbers are normalized (observed in runs at `26e87ab7d7`'s code). The choices a later worker would get wrong: a new generated-class counter must be per component, shared by the component's `CodeGen`s as `genericNumeralPlaces` is, never a static; a desugarer's or a template expansion's counter is the unit's, never the JVM's; a name made from a declaration's place goes through `Naming.withoutFolders`. The following also holds under the default identity hashes, `-XX:hashCode=0` and `-XX:hashCode=3`: where two members of an overload set share a JVM signature, the dispatch method dispatches over the less specific member's set of members, which holds the other's, so the four `RangeInternals` classes whose `narrowToRange` dispatch varied (R-1484) all take the 21-`instanceof` form with its two redundant arms; the code generator writes a dispatch method's tests, a trait's forwarders and a component class's closure-table fields in one order (`compiler/codegen/DispatchOrderJUTest`, `ForwarderOrderJUTest`, `ClosureTableOrderJUTest`: by name, then line and column), a type's narrowing bridges within a name and a generic call's finder where two declarations give its schema by place, and a dispatch method's inference of a static parameter by the parameters' order (`NarrowingBridgeOrderJUTest`, `GenericFinderOrderJUTest`, `DispatchInferenceOrderJUTest`). "Wherever the source sits" holds for a program, not for a component of the library compiled from another tree than `FORTRESS_HOME` (F-570, the byte oracle across two builds). The choice a later worker would get wrong: a loop over a set of `Functional`s, of triples holding them or of `TypeStructure`s iterates in identity-hash order; sort it before it writes bytes. The place order compares absolute file names (`PLACE_ORDER`, `compiler/codegen/CodeGen.java:1403-1411`), so where a program's declaration ties with the library's, the bridges and finders ordered by place, and the override a hidden declaration's bridge goes to, follow where the program sits on disk: read in the code; no run shows it, and 110 compiled tests that extend a trait, compiled from a folder that sorts before the prelude's two library folders, one between them and one after both, gave the same jars. Two closure-table declarations of one name, line and column keep the order of the sets that hold them; only an orphaned functional method, cloned from another file's trait for an `opr` parameter, could make such a pair: read in the code, and no run shows it. A dispatch method tests two arms that neither is more specific than the other in one order, by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name), so where the checker accepts a pair that breaks the rules of overloading, as R-918's, the method that runs does not vary between builds (read in the code). Evidence: measured once, two cold compiles by the build of `5b42143876`, one under each hash mode, of the prelude's `CompilerBuiltin` (241 classes) and of the one library's fourteen components (2,194 classes), with no class differing. The comparison is by jar entry, never by jar file: `runtimeSystem/ByteCodeWriter.java:33` makes each `JarEntry` that takes the current time when written, so two equal compiles give jar files whose raw bytes differ (`cmp` reports them different); the review's comparator `jarcmp.py` (its appendix) compares each jar's set of entry names and each entry's bytes, and catches one flipped bit in one class. The loader's output is reproducible too: two runs of `CC64MandelbrotStored` at `FORTRESS_THREADS=1` with `-Dfortress.bytecodes.expanded.directory` wrote equal `expanded.jar`s, 894 stamped classes, and at class-file version 50 the JVM's verifier fell back for the same seven number classes in each, those of F-536; the 894 counted seven classes that only the fall-back verifier loaded; at class-file version 69 the landed code stamps 887 classes, with no fall-back list, since a frame that the verifier refuses is a `VerifyError` at load (F-521, the class-file version). Limits of the trial that compared the cold compiles, the native wrappers and the stamped classes together: one trial at `6c7b36080f` on the base build `b8fccfd90d`, one build run twice, JDK 25, a loaded machine; cold were `AnyType`, `CompilerBuiltin` (242 classes), the 16 prelude native wrappers and the program's own jar (64 classes); the one library's fourteen jars were copied, not compiled, so they prove nothing there; the frames probe then compiled the fourteen cold, twice by the base build of `b8fccfd90d`, one run under each hash mode, and outside R-1484's classes no class differed (`perf-probes/frames-probe/REPORT.md`, sections 3.4 and 7); no other program's stamped classes, and no run at more than one thread. After R-1484's fix, by the build of `6445e57a9b`'s code, which `808c6ef236` landed unchanged: `RangeInternals` (271 classes) compiled under the default hashes, `-XX:hashCode=0` and `=3`, `FortressLibrary` (1,575) and `CompilerBuiltin` (241) under the default and `=3`, and 53 jars of `compiler_tests` (1,109 classes) under the default and `=3`, each component alone in its own JVM, gave the same classes in each mode, but for `XXXOverloadedFnValueCaptured`'s, whose order of arrows R-1487's fix made the declarations' order (observed in runs before and after, above). Detail: the desugarer's temporaries and the names without folders, their causes, fixes and comparisons, `compile-ladder/fix-deterministic-compile/NAMES.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md`, "3. Is it correct?"; the template's binders, the place order's folders and the spans, the same SKEPTIC, "4. The three sites read in the code"; the task classes' cause, fix and comparison, `compile-ladder/fix-deterministic-compile/TASKS.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md`, "3. Is it correct?"; R-1484's cause, fix and the comparisons before and after, `compile-ladder/fix-deterministic-compile/REPORT.md`, "6. Before and after (step 3)", and `compile-ladder/fix-deterministic-compile/SKEPTIC.md`, "3. Correctness"; R-1487 and R-1488, the same REPORT, "5. Findings beside the fix"; the checker's exception's cause, fix and comparisons, `compile-ladder/fix-deterministic-compile/CHECKER.md`, "5. Before and after", and `compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md`, "4. Correctness"; `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; the closure-table order and its tie, `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings"; the trial of the cold compiles, the native wrappers and the stamped classes together, `reviews/compiler-architecture-review-2026-12-14.md`, "3.3 The result".

Now:

- F-354 **Two cold compiles of one source by one build of the compiler give the same class files, whatever else their JVMs compiled and wherever the source sits, and two runs of one compiled program stamp the same classes.** The checker's typing of a reference to an overloaded name (`scala_src/typechecker/impls/Functionals.scala`, `declaredBefore`; R-1487) lists the arrows of the reference's type, and of its overloading type and schema, which the code generator names a reference with written static arguments by, in the order of their declarations: the file's name without its folder, line, column, then the printed arrow (observed in runs before and after, under the default hashes, `-XX:hashCode=0` and `=3`; the reference's own overloadings, which calls read, and `STypeEnv`'s binding of the name keep identity order, read in the code, and no run shows bytes that depend on them). The code generator numbers a component's task classes within the component, from 0 in the order in which it meets them (R-1488; `NamingCzar.gensymTaskName(String, int[])`, `CodeGen.taskClasses`; the class's name, F-557), so a component's jar does not depend on what else its JVM compiled: `RangeInternals` compiled alone and inside `OneLibraryComponents.test` gave the same jar, and the fourteen jars of that group equalled the old code's after their task classes were renumbered (observed in runs at `09abfe223b`'s code); no prelude component, compiled test or other group was compared. The desugarer numbers its temporaries (`unit✎N`, `reduction✎N`, `x✎N`, the assignment and pattern temporaries), which a closure keeps as field names (`compiler/codegen/VarCodeGen.java:578`), by a counter of the compilation unit that its first desugaring starts and its later ones continue (`nodes_util/DesugarerUtil.java`, `beginUnit`, `resumeUnit`, `endUnit`; walk's own rewriting keeps one counter over the JVM, whose names reach no class file), so `Library/String.fss` compiled alone gives the jar that `OneLibraryComponents.test` gives, and `TempNames` alone the jar it gives after another component in one JVM. A DSL template's binder that the expansion renames for hygiene (`k-gN`), which a closure that captures it keeps as a field name, is numbered within the unit's expansion (`syntax_abstractions/phases/Transform.java`, `fresh`), so a component that imports a grammar gives alone the jar that it gives after another grammar's user in one JVM (observed in a probe at `a0655dde47`'s code: `k-g1` both ways, where the JVM's counter gave `k-g6` and `k-g15`). No generated name holds a folder: each class's SourceFile attribute is the source's base name, as javac's (`compiler/codegen/ManglingClassWriter.java`, `visitSource`), and a generic function's instance-table field and the method of a reference that admits several overloads are named by places whose files keep their names and lose their folders (`runtimeSystem/Naming.java`, `withoutFolders`, called by `cacheTableName` and `compiler/OverloadRewriteVisitor.java`), so 26 programs compiled as one group from a folder inside the tree and one outside gave the same jars, and no jar of the prelude, the one library or the one-library tests names a folder (a closure's class name would hold the two files of a span that begins in one file and ends in another, `nodes_util/Span.java`, `toStringWithoutFiles`: read in the code, and no jar of these runs or of the APL program names a folder); the fourteen one-library jars and the prelude's five equal the old code's once SourceFile paths, place folders and temporaries' numbers are normalized (observed in runs at `26e87ab7d7`'s code). The choices a later worker would get wrong: a new generated-class counter must be per component, shared by the component's `CodeGen`s as `genericNumeralPlaces` is, never a static; a desugarer's or a template expansion's counter is the unit's, never the JVM's; a name made from a declaration's place goes through `Naming.withoutFolders`. The following also holds under the default identity hashes, `-XX:hashCode=0` and `-XX:hashCode=3`: where two members of an overload set share a JVM signature, the dispatch method dispatches over the less specific member's set of members, which holds the other's, so the four `RangeInternals` classes whose `narrowToRange` dispatch varied (R-1484) all take the 21-`instanceof` form with its two redundant arms; the code generator writes a dispatch method's tests, a trait's forwarders and a component class's closure-table fields in one order (`compiler/codegen/DispatchOrderJUTest`, `ForwarderOrderJUTest`, `ClosureTableOrderJUTest`: by name, then line and column), a type's narrowing bridges within a name and a generic call's finder where two declarations give its schema by place, and a dispatch method's inference of a static parameter by the parameters' order (`NarrowingBridgeOrderJUTest`, `GenericFinderOrderJUTest`, `DispatchInferenceOrderJUTest`). "Wherever the source sits" holds for a program, not for a component of the library compiled from another tree than `FORTRESS_HOME` (F-570, the byte oracle across two builds). "Cold" matters: a compile that reads the prelude's apis from `analyzed_cache` writes a numeral at a built-in number type as a constant where a cold compile writes a numeral coercion place, so a cold and a warm compile of one source differ, 5 of one program's 8 classes, both running alike (R-1576; observed at `47ec9dd496`'s code, `compile-ladder/rung-compiled-cell-access-emitter/REPORT.md`). The choice a later worker would get wrong: a loop over a set of `Functional`s, of triples holding them or of `TypeStructure`s iterates in identity-hash order; sort it before it writes bytes. The place order compares absolute file names (`PLACE_ORDER`, `compiler/codegen/CodeGen.java:1403-1411`), so where a program's declaration ties with the library's, the bridges and finders ordered by place, and the override a hidden declaration's bridge goes to, follow where the program sits on disk: read in the code; no run shows it, and 110 compiled tests that extend a trait, compiled from a folder that sorts before the prelude's two library folders, one between them and one after both, gave the same jars. Two closure-table declarations of one name, line and column keep the order of the sets that hold them; only an orphaned functional method, cloned from another file's trait for an `opr` parameter, could make such a pair: read in the code, and no run shows it. A dispatch method tests two arms that neither is more specific than the other in one order, by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name), so where the checker accepts a pair that breaks the rules of overloading, as R-918's, the method that runs does not vary between builds (read in the code). Evidence: measured once, two cold compiles by the build of `5b42143876`, one under each hash mode, of the prelude's `CompilerBuiltin` (241 classes) and of the one library's fourteen components (2,194 classes), with no class differing. The comparison is by jar entry, never by jar file: `runtimeSystem/ByteCodeWriter.java:33` makes each `JarEntry` that takes the current time when written, so two equal compiles give jar files whose raw bytes differ (`cmp` reports them different); the review's comparator `jarcmp.py` (its appendix) compares each jar's set of entry names and each entry's bytes, and catches one flipped bit in one class. The loader's output is reproducible too: two runs of `CC64MandelbrotStored` at `FORTRESS_THREADS=1` with `-Dfortress.bytecodes.expanded.directory` wrote equal `expanded.jar`s, 894 stamped classes, and at class-file version 50 the JVM's verifier fell back for the same seven number classes in each, those of F-536; the 894 counted seven classes that only the fall-back verifier loaded; at class-file version 69 the landed code stamps 887 classes, with no fall-back list, since a frame that the verifier refuses is a `VerifyError` at load (F-521, the class-file version). Limits of the trial that compared the cold compiles, the native wrappers and the stamped classes together: one trial at `6c7b36080f` on the base build `b8fccfd90d`, one build run twice, JDK 25, a loaded machine; cold were `AnyType`, `CompilerBuiltin` (242 classes), the 16 prelude native wrappers and the program's own jar (64 classes); the one library's fourteen jars were copied, not compiled, so they prove nothing there; the frames probe then compiled the fourteen cold, twice by the base build of `b8fccfd90d`, one run under each hash mode, and outside R-1484's classes no class differed (`perf-probes/frames-probe/REPORT.md`, sections 3.4 and 7); no other program's stamped classes, and no run at more than one thread. After R-1484's fix, by the build of `6445e57a9b`'s code, which `808c6ef236` landed unchanged: `RangeInternals` (271 classes) compiled under the default hashes, `-XX:hashCode=0` and `=3`, `FortressLibrary` (1,575) and `CompilerBuiltin` (241) under the default and `=3`, and 53 jars of `compiler_tests` (1,109 classes) under the default and `=3`, each component alone in its own JVM, gave the same classes in each mode, but for `XXXOverloadedFnValueCaptured`'s, whose order of arrows R-1487's fix made the declarations' order (observed in runs before and after, above). Detail: the desugarer's temporaries and the names without folders, their causes, fixes and comparisons, `compile-ladder/fix-deterministic-compile/NAMES.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md`, "3. Is it correct?"; the template's binders, the place order's folders and the spans, the same SKEPTIC, "4. The three sites read in the code"; the task classes' cause, fix and comparison, `compile-ladder/fix-deterministic-compile/TASKS.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md`, "3. Is it correct?"; R-1484's cause, fix and the comparisons before and after, `compile-ladder/fix-deterministic-compile/REPORT.md`, "6. Before and after (step 3)", and `compile-ladder/fix-deterministic-compile/SKEPTIC.md`, "3. Correctness"; R-1487 and R-1488, the same REPORT, "5. Findings beside the fix"; the checker's exception's cause, fix and comparisons, `compile-ladder/fix-deterministic-compile/CHECKER.md`, "5. Before and after", and `compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md`, "4. Correctness"; `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; the closure-table order and its tie, `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings"; the trial of the cold compiles, the native wrappers and the stamped classes together, `reviews/compiler-architecture-review-2026-12-14.md`, "3.3 The result".

History blocks of the range:

- Written by the gather: 2026-12-20 10:39Z · rewritten · from `explorations/compile-ladder/rung-compiled-cell-access-emitter/record.md`, "FACTS" · by climb batch 42c gather: rung K4: one cell-access emitter; F-354 and F-570 take the limits the rung record hands over, F-354 its VarCodeGen citation repointed from :627 to :578 (the skeptic item for the gather) (cites [S21])

Report sections that the entry cites: [S22] `compile-ladder/fix-deterministic-compile/NAMES.md`, "3. Before and after"; [S23] `compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md`, "3. Is it correct?"; [S24] `compile-ladder/fix-deterministic-compile/TASKS.md`, "3. Before and after"; [S25] `compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md`, "3. Is it correct?"; [S26] `compile-ladder/fix-deterministic-compile/REPORT.md`, "6. Before and after (step 3)"; [S27] `compile-ladder/fix-deterministic-compile/SKEPTIC.md`, "3. Correctness"; [S28] `compile-ladder/fix-deterministic-compile/CHECKER.md`, "5. Before and after"; [S29] `compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md`, "4. Correctness"; [S30] `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; [S31] `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; [S32] `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings"; [S33] `reviews/compiler-architecture-review-2026-12-14.md`, "3.3 The result".

## F-356, changed

- Size: at the base 1679 characters; at the landing 1679 characters; now 1679 characters, over 600.
- Section now: "Execution model".

At the base:

- F-356 **In the fork/join shape that the library and the compiled runtime gave parallel work at the measurement, the range split at 16 elements and the matrix product to single elements, a Java model of microGPT's step with unboxed arrays ran 19 to 80 times slower than plain loops.** With the matrix product stopped at blocks of 16, it runs 1.4 to 4.8 times slower. The library's matrix product stops at blocks of at most the grain knob, 16 where unset, in each dimension (`Library/FortressLibrary.fss:3231`, `:3259`; F-506, the grain knob), and its range at that knob (F-350, the forks), so of the model's cases the one stopped at blocks of 16 is the nearest to the library's shape, by reading. The model is the baseline of F-355 with its vocabulary on a `ForkJoinPool` and plain loops at the leaves, so its times are a floor for compiled Fortress with this structure. At the measurement's grains a step takes 19 to 32 times the plain step on one thread, 55 times on two and 80 on four. Threads gain only from a product of about 128 by 128 with blocks of 64, and a dot product only from about 260,000 elements with a grain of 1,024; the model's products are 16 by 16 to 64 by 16. So at microGPT's sizes the measured shape costs time at any thread count, and the matrix product's split to single elements is the largest part of that cost. The compiled step agrees in direction (F-489, the compiled step's split). Measured once on a shared machine of 4 CPUs; every configuration passes the checks. Commands: `java-baseline/run.sh steps`, `kernels` and `scale`. Detail: `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

Now:

- F-356 **In the fork/join shape that the library and the compiled runtime gave parallel work at the measurement, the range split at 16 elements and the matrix product to single elements, a Java model of microGPT's step with unboxed arrays ran 19 to 80 times slower than plain loops.** With the matrix product stopped at blocks of 16, it runs 1.4 to 4.8 times slower. The library's matrix product stops at blocks of at most the grain knob, 16 where unset, in each dimension (`Library/FortressLibrary.fss:3323`, `:3351`; F-506, the grain knob), and its range at that knob (F-350, the forks), so of the model's cases the one stopped at blocks of 16 is the nearest to the library's shape, by reading. The model is the baseline of F-355 with its vocabulary on a `ForkJoinPool` and plain loops at the leaves, so its times are a floor for compiled Fortress with this structure. At the measurement's grains a step takes 19 to 32 times the plain step on one thread, 55 times on two and 80 on four. Threads gain only from a product of about 128 by 128 with blocks of 64, and a dot product only from about 260,000 elements with a grain of 1,024; the model's products are 16 by 16 to 64 by 16. So at microGPT's sizes the measured shape costs time at any thread count, and the matrix product's split to single elements is the largest part of that cost. The compiled step agrees in direction (F-489, the compiled step's split). Measured once on a shared machine of 4 CPUs; every configuration passes the checks. Commands: `java-baseline/run.sh steps`, `kernels` and `scale`. Detail: `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: Library/FortressLibrary.fss, rung I's hunks

Report sections that the entry cites: [S34] `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

## F-373, changed

- Size: at the base 2602 characters; at the landing 2602 characters; now 2602 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-373 **The compiled path runs `label` and `exit`: an exit is a thrown `LabelExit` that names one evaluation of its label block, and reaches it from a loop's body and from another task.** `CodeGen.forLabel` makes a new target for each evaluation of the block and takes, in a handler, the exits that name it; `CodeGen.forExit` throws `LabelExit.of(value, target)` (`runtimeSystem/LabelExit.java`). A function expression or a task whose body exits captures the target as it captures any immutable variable. A group of forked arms joins the arms that it forked before the exit passes it: at four threads every forked iteration of a parallel `for` runs to its end or to its own exit, and the label's value is the exit of the first arm in the arms' order; at one thread the iterations after the exit do not run. An exit out of an `atomic` block commits the block's transaction (F-401). So the one library's `Indexed.indexOf` compiles unchanged (copied into the test as `Holder.indexOf`). The specification's reading of an exit, which completes abruptly with its value and runs only the `finally` clauses on its way (`Specification/basic/expressions/label.tex:39-78`), settles three cases, each built on both paths: an exit leaves the evaluation of its label block in which it was made; an exit after its label block has completed throws the libraries' `LabelException` (`Library/FortressLibrary.fss:2064`), which a `catch` may take; and no `catch` clause takes an exit. Walk's exits, with their tests: F-470. Compiled, each evaluation of a label block records that it has completed, normally, by its exit or by a throw, and an exit from a completed evaluation throws `LabelException` as an `FException` (`LabelExit.of`; for the prelude, `compiler/runtimeValues/LibraryNames.java`'s `exceptionClass` names `CompilerLibrary`'s); as an exception, it discards an enclosing `atomic` block's writes (F-401, the late exit). A `finally` clause on the exit's way runs (F-468, the `finally` clause on every way out). Limit: a label block as a call's later argument fails verification (R-322). A label block whose value joins a numeral with a number compiles and runs, the numeral at the label's expected type (P-50; `compiler_tests/LabelNumeralValueCompiled`). Tests: `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without `forLabel` and `forExit`, and `ExitAfterLabelCompletedCompiled`. Detail: `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why" and "Points to report reached"; the late exit, `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why".

Now:

- F-373 **The compiled path runs `label` and `exit`: an exit is a thrown `LabelExit` that names one evaluation of its label block, and reaches it from a loop's body and from another task.** `CodeGen.forLabel` makes a new target for each evaluation of the block and takes, in a handler, the exits that name it; `CodeGen.forExit` throws `LabelExit.of(value, target)` (`runtimeSystem/LabelExit.java`). A function expression or a task whose body exits captures the target as it captures any immutable variable. A group of forked arms joins the arms that it forked before the exit passes it: at four threads every forked iteration of a parallel `for` runs to its end or to its own exit, and the label's value is the exit of the first arm in the arms' order; at one thread the iterations after the exit do not run. An exit out of an `atomic` block commits the block's transaction (F-401). So the one library's `Indexed.indexOf` compiles unchanged (copied into the test as `Holder.indexOf`). The specification's reading of an exit, which completes abruptly with its value and runs only the `finally` clauses on its way (`Specification/basic/expressions/label.tex:39-78`), settles three cases, each built on both paths: an exit leaves the evaluation of its label block in which it was made; an exit after its label block has completed throws the libraries' `LabelException` (`Library/FortressLibrary.fss:2156`), which a `catch` may take; and no `catch` clause takes an exit. Walk's exits, with their tests: F-470. Compiled, each evaluation of a label block records that it has completed, normally, by its exit or by a throw, and an exit from a completed evaluation throws `LabelException` as an `FException` (`LabelExit.of`; for the prelude, `compiler/runtimeValues/LibraryNames.java`'s `exceptionClass` names `CompilerLibrary`'s); as an exception, it discards an enclosing `atomic` block's writes (F-401, the late exit). A `finally` clause on the exit's way runs (F-468, the `finally` clause on every way out). Limit: a label block as a call's later argument fails verification (R-322). A label block whose value joins a numeral with a number compiles and runs, the numeral at the label's expected type (P-50; `compiler_tests/LabelNumeralValueCompiled`). Tests: `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without `forLabel` and `forExit`, and `ExitAfterLabelCompletedCompiled`. Detail: `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why" and "Points to report reached"; the late exit, `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: Library/FortressLibrary.fss, rung I's hunks

Report sections that the entry cites: [S35] `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why"; [S36] `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why".

## F-396, changed

- Size: at the base 2196 characters; at the landing 2198 characters; now 2198 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-396 **The one library compiles to jars over a second set of run-time classes, and a program compiled against them can run on the compiled path.** Under `FORTRESS_LIBRARY=one` the onelibrary track compiles the one library's fourteen components first, in one `.test`, since its programs use them (`OneLibraryJUTest`), and a program compiled against them runs with the JVM's verifier on, as `Hello`, a varargs call, a range reduction and a string comparison do. The run time's classes that name a library's types come in two sets under one set of names: `ProjectFortress/build` for the prelude, and `ProjectFortress/build-one`, built from `ProjectFortress/src-one` by `ant compileAll`, for the one library, which the class path puts first under `FORTRESS_LIBRARY=one`. The second set is the twelve classes of `src-one`: `FBoolean`, `FCharacter`, `FException`, `FJavaArrayStore`, `FJavaBufferedReader`, `FJavaBufferedWriter`, `FJavaRR64ArrayStore`, `FJavaString`, `FValue`, `LibraryNames`, `MutableFValue` and `fortress.FortressLibrary`. The one library's seven number types other than the trait `QQ`, and `Boolean`, `Char` and `FlatString`, are objects whose classes the code generator writes over payload classes (`NamingCzar.java`), all value objects but `FlatString`, a reference object (`Library/FlatString.fss`). The seven number types need no class of the second set, since their payload classes over `FValue` serve the object classes for either library (F-388). F-443 gives where such a run dies or the checker refuses it. Tests: `one_library_tests/OneLibraryComponents.test`, `OneLibraryRunHello.test`, `OneLibraryCatchHelperRaises.test`, `OneLibraryRunStringEquality.test`, `OneLibraryVarargsArguments.test`, `OneLibraryRangeReduction.test`, `OneLibraryArr.test`, `OneLibraryRunGenericAsString.test`, `OneLibraryRunHelperRaiseSingleton.test`, `OneLibraryRunConditionalReduction.test`, `OneLibraryRunOpenRangeSubscript.test`. Detail: `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)"; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why", for a reduction over a zip, a `Vector`'s `copy` and `s[2:]`, which run.

Now:

- F-396 **The one library compiles to jars over a second set of run-time classes, and a program compiled against them can run on the compiled path.** Under `FORTRESS_LIBRARY=one` the onelibrary track compiles the one library's fourteen components first, in one `.test`, since its programs use them (`OneLibraryJUTest`), and a program compiled against them runs with the JVM's verifier on, as `Hello`, a varargs call, a range reduction and a string comparison do. The run time's classes that name a library's types come in two sets under one set of names: `ProjectFortress/build` for the prelude, and `ProjectFortress/build-one`, built from `ProjectFortress/src-one` by `ant compileAll`, for the one library, which the class path puts first under `FORTRESS_LIBRARY=one`. The second set is the twelve classes of `src-one`: `FBoolean`, `FCharacter`, `FException`, `FJavaArrayStore`, `FJavaBufferedReader`, `FJavaBufferedWriter`, `FJavaRR64ArrayStore`, `FJavaString`, `FValue`, `LibraryNames`, `MutableFValue` and `fortress.FortressLibrary`. The one library's eleven number types other than the trait `QQ`, and `Boolean`, `Char` and `FlatString`, are objects whose classes the code generator writes over payload classes (`NamingCzar.java`), all value objects but `FlatString`, a reference object (`Library/FlatString.fss`). The eleven number types need no class of the second set, since their payload classes over `FValue` serve the object classes for either library (F-388). F-443 gives where such a run dies or the checker refuses it. Tests: `one_library_tests/OneLibraryComponents.test`, `OneLibraryRunHello.test`, `OneLibraryCatchHelperRaises.test`, `OneLibraryRunStringEquality.test`, `OneLibraryVarargsArguments.test`, `OneLibraryRangeReduction.test`, `OneLibraryArr.test`, `OneLibraryRunGenericAsString.test`, `OneLibraryRunHelperRaiseSingleton.test`, `OneLibraryRunConditionalReduction.test`, `OneLibraryRunOpenRangeSubscript.test`. Detail: `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)"; `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why", for a reduction over a zip, a `Vector`'s `copy` and `s[2:]`, which run.

History blocks of the range:

- Written by the merged-diff review: 2026-12-20 11:50Z · rewritten · by climb batch 42c's merged-diff review: the one library's number types other than QQ are eleven since climb batch 42c's rung I, whose ZZ8, ZZ16, NN8 and NN16 have payload classes FZZ8, FZZ16, FNN8 and FNN16 over FValue (compiler/runtimeValues/FZZ8.java:11; NamingCzar.payloadObjects)

Report sections that the entry cites: [S37] `compile-ladder/rung-first-run-one-library/REPORT.md`, "The design as built (a point to report)"; [S38] `compile-ladder/rung-compiled-one-library-walls/REPORT.md`, "What changed and why".

## F-435, changed

- Size: at the base 2708 characters; at the landing 3153 characters; now 3153 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-435 **Walk's load check reads an object's dotted methods with their receivers, and two of them, both generic or both without static parameters, on their declared domains by the No Duplicates, Return Type and Meet Rules.** Walk, `Constructor` (`interpreter/evaluator/values/Constructor.java:399-403`) builds each name's check set of `Overload.MethodOverload`s, the receiver first among the parameter types, as the Meet Rule for Dotted Methods reads a dotted method (`Specification/advanced/overloading.tex:417-430`); `OverloadedFunction.methodPairValid` with `genericMeetCovered`, `methodMeetCovered` and `methodOverlapCovered` reads a pair that the position-by-position check does not accept: one inside the other by the No Duplicates and Return Type Rules, neither inside valid where a method whose receiver is below both holds their overlap, else 'fails the Meet Rule'. Walk's inference reads a generic functional method that an object holds with a parameter list without `self` (`GenericMethod.getParams`), and the load check reads a pair of such methods with that list too: for an extending object, the load check reads a nested pair of a generic trait's generic functional methods on their declared domains (walk's choice among them at a call: F-26). An object's generic method that widens an inherited generic method's bound without `override` is refused at load. Limits: a generic dotted method beside a plain one is read position by position, receiver included (R-1289); two of one key (F-405: the name and, for each static parameter, its kind and bounds) and one domain share one instance, the second dropped (R-1268); a generic object is checked at the first instance that a run makes, a generic trait in no object not at all (R-1269); two of one key whose overlap a third covers are refused (R-1270); two inherited declarations of one signature never meet (R-735); and a trait's own dotted method and an inherited one are compared only in an object that extends the trait (R-1552). Tests: `tests/DottedMethodMeetOwnWiderWalk.fss`, `tests/DottedVarargsMethodDispatch.fss`, `tests/GenericMethodObjectWiderBoundNoMeetWalk.fss`, `tests/GenericMethodBoundsInheritedNoMeetWalk.fss`, `tests/GenericMethodBoundsMeetWalk.fss`, `tests/GenericTraitFunctionalMethodsNestedWalk.fss`. Detail: `compile-ladder/rung-walk-load-check-overloads/REPORT.md`, "1. What changed and why" and "2. The tests, failing and passing"; the varargs count with `self`, `compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md`, "Fixes, corrections and rows"; the generic dotted methods, `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why", and its `SKEPTIC.md`, "Defects my programs measured".

Now:

- F-435 **Walk's load check reads an object's dotted methods with their receivers, and two of them, both generic or both without static parameters, on their declared domains by the No Duplicates, Return Type and Meet Rules.** Walk, `Constructor` (`interpreter/evaluator/values/Constructor.java:400`, `Overload.MethodOverload.of`) builds each name's check set of `Overload.MethodOverload`s, the receiver first among the parameter types, as the Meet Rule for Dotted Methods reads a dotted method (`Specification/advanced/overloading.tex:417-430`); `OverloadedFunction.methodPairValid` with `genericMeetCovered`, `methodMeetCovered` and `methodOverlapCovered` reads a pair that the position-by-position check does not accept: one inside the other by the No Duplicates and Return Type Rules, neither inside valid where a method whose receiver is below both holds their overlap, else 'fails the Meet Rule'. Walk's inference reads a generic functional method that an object holds with a parameter list without `self` (`GenericMethod.getParams`), and the load check reads a pair of such methods with that list too: for an extending object, the load check reads a nested pair of a generic trait's generic functional methods on their declared domains (walk's choice among them at a call: F-26). An object's generic method that widens an inherited generic method's bound without `override` is refused at load. Limits: a generic dotted method beside a plain one is read position by position, receiver included (R-1289); two of one key (F-405: the name and, for each static parameter, its kind and bounds) and one domain share one instance, the second dropped (R-1268); a generic object's own dotted methods without static parameters of their own are read at load over every instance, on its stand-in, and the rest of a generic object at the first instance that a run makes; a generic trait in no object not at all (R-1269); two of one key whose overlap a third covers are refused (R-1270); two inherited declarations of one signature never meet (R-735); two dotted methods of different lengths are read only over a generic object's instances (R-1577); and a trait compares only the names it both declares and inherits, so a name only inherited is compared in an object that extends it (R-1579). A trait without static parameters compares its own dotted methods with its inherited ones at its load (F-576). Tests: `tests/DottedMethodMeetOwnWiderWalk.fss`, `tests/DottedMethodMeetTraitOwnWiderWalk.fss`, `tests/DottedVarargsMethodDispatch.fss`, `tests/GenericMethodObjectWiderBoundNoMeetWalk.fss`, `tests/GenericMethodBoundsInheritedNoMeetWalk.fss`, `tests/GenericMethodBoundsMeetWalk.fss`, `tests/GenericTraitFunctionalMethodsNestedWalk.fss`. Detail: `compile-ladder/rung-walk-load-check-overloads/REPORT.md`, "1. What changed and why" and "2. The tests, failing and passing"; the varargs count with `self`, `compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md`, "Fixes, corrections and rows"; the generic dotted methods, `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why", and its `SKEPTIC.md`, "Defects my programs measured".

History blocks of the range:

- Written by the gather: 2026-12-20 10:41Z · rewritten · from `explorations/compile-ladder/rung-walk-load-check-second/record.md`, "For FACTS" · by climb batch 42c gather: rung W3: walk load check, its second rung, as landed with the skeptic fixes upheld by the judge; F-435 in the words of the rung record, Changes to the record text (cites [S39])

Report sections that the entry cites: [S40] `compile-ladder/rung-walk-load-check-overloads/REPORT.md`, "1. What changed and why"; [S41] `compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md`, "Fixes, corrections and rows"; [S42] `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why"; [S43] `SKEPTIC.md`, "Defects my programs measured".

## F-451, changed

- Size: at the base 1883 characters; at the landing 1883 characters; now 1883 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-451 **On the compiled path against the one library, vectors sized by a generic object's `nat` static parameters, or by arithmetic on them, run.** Each such size has its value at run time: in `Gpt[\16, 16, 4, 4, 27\]`, `4 nEmbd` is 64 as the vector's length, as a static argument that a generic function reads back, and in class names such as `Gpt⟦16,16,4,4,27⟧`. The same vectors run with the sizes as static parameters of a generic function, of a generic trait with method bodies that an object extends at numerals, or of witnesses passed as values. So do a loader generic in its size, called at a static argument that the object computes, which checks the count that it reads (`loadN[\2 vocabSize nEmbd + …\](count, f)`), and a program's own views below `Matrix` over one flat vector: objects that extend `Matrix[\RR64,r,c\]` at an offset that is a value or a static parameter, read by `get((i, j))`, also over a vector that a whole-vector update made. The read `a[i, j]` of a matrix runs (`one_library_tests/OneLibraryRunMatrixRead`). Limits: an unsized array moved into a sized vector by a copy, `cast` or `typecase` is not measured; the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:2868`; the ladder's `L14VecArith`, observed at `deddc90f83`), but is not run at a vector sized by a generic object's parameters. Observed in runs at code equal to `690f0eaa69`, the verifier on, with no test: `ShpVec`, `ShpFn`, `ShpTrait`, `ShpWitness`, `ShpDataSized` and `ShpViews` in `compile-ladder/plan-39/probes/static-hyperparameters/` print PASS under its `shp.sh`, which compiles with `FORTRESS_LIBRARY=one`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; `scale`, `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

Now:

- F-451 **On the compiled path against the one library, vectors sized by a generic object's `nat` static parameters, or by arithmetic on them, run.** Each such size has its value at run time: in `Gpt[\16, 16, 4, 4, 27\]`, `4 nEmbd` is 64 as the vector's length, as a static argument that a generic function reads back, and in class names such as `Gpt⟦16,16,4,4,27⟧`. The same vectors run with the sizes as static parameters of a generic function, of a generic trait with method bodies that an object extends at numerals, or of witnesses passed as values. So do a loader generic in its size, called at a static argument that the object computes, which checks the count that it reads (`loadN[\2 vocabSize nEmbd + …\](count, f)`), and a program's own views below `Matrix` over one flat vector: objects that extend `Matrix[\RR64,r,c\]` at an offset that is a value or a static parameter, read by `get((i, j))`, also over a vector that a whole-vector update made. The read `a[i, j]` of a matrix runs (`one_library_tests/OneLibraryRunMatrixRead`). Limits: an unsized array moved into a sized vector by a copy, `cast` or `typecase` is not measured; the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:2960`; the ladder's `L14VecArith`, observed at `deddc90f83`), but is not run at a vector sized by a generic object's parameters. Observed in runs at code equal to `690f0eaa69`, the verifier on, with no test: `ShpVec`, `ShpFn`, `ShpTrait`, `ShpWitness`, `ShpDataSized` and `ShpViews` in `compile-ladder/plan-39/probes/static-hyperparameters/` print PASS under its `shp.sh`, which compiles with `FORTRESS_LIBRARY=one`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; `scale`, `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: Library/FortressLibrary.fss, rung I's hunks

Report sections that the entry cites: [S44] `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; [S45] `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

## F-456, changed

- Size: at the base 3217 characters; at the landing 3217 characters; now 3217 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-456 **A compiled call that opens a value to its size instantiates the called function when the call runs, at the size read off the value.** Compiled path, both libraries. Where the checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size (F-270) at a call, the code generator loads the callee's template at run time through `RTHelpers.loadClosureClass`, as a dispatch method's generic arm does, with the opened size's descriptor read off the argument that carries it and every other static argument's descriptor pushed, a static parameter of the enclosing generic's through the class loader's `CONST.RTTI` (`CodeGen.openedSizeCall`, `MethodInstantiater.RTTI_METHOD`); at the call no class name holds the opened size, and a type that names it is written at its nearest supertype that names none. So `array[\E\](n)` at a size computed at run time, which passes `reflect(n)` to a generic of rank 1 to 3, runs, and so do a list that grows and the ten programs of the compile ladder that stopped at load at such a size, as `V01Vec` and `V20Heads`, observed once at `ac5c0f3140`; at a tuple element type, `array[\(ZZ32,String)\](m)` runs (F-477, the run time's names of tuples; `one_library_tests/OneLibraryRunOpenedSizeTupleElement`). Limits, shown by runs: a value that the call returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369); the checker refuses such a call as a juxtaposition operand (R-1370). Limits (read in the code): an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter keeps the callee's class named by the opened size, and dies at load. Each call site keeps its instance table in a static field of its class, made at the site's first run (`CodeGen.openedSizeTable`; `compiler/codegen/OpenedSizeTableJUTest`), so a call misses only on an instance that the table lacks; a site in code that the code generator writes into a Java interface makes a fresh table at each call, read in the code (`CodeGen.openedSizeTable`). The share that the fresh table at each call held of microGPT's step at `8f138278c7`: F-489, the compiled step's split. Open defect, read in the code and shown by no run: a later arm that the code generator compiles twice (F-507, the arms run in line) holds two copies of a call site's table, each its own static field (`CodeGen.java:10163`); they hold the same instances, so only the table's cost doubles. The choice a later worker would get wrong: a static argument of the enclosing generic has no RTTI class of its own name (`E$RTTIc` does not exist); push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites. Tests: `compiler_tests/NatOpenRun`, `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`, `compiler/codegen/OpenedSizeTableJUTest`. Detail: `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why", R-1173, and "The ladder"; the table: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row"; the two copies, `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "Defects and their homes", item 5.

Now:

- F-456 **A compiled call that opens a value to its size instantiates the called function when the call runs, at the size read off the value.** Compiled path, both libraries. Where the checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size (F-270) at a call, the code generator loads the callee's template at run time through `RTHelpers.loadClosureClass`, as a dispatch method's generic arm does, with the opened size's descriptor read off the argument that carries it and every other static argument's descriptor pushed, a static parameter of the enclosing generic's through the class loader's `CONST.RTTI` (`CodeGen.openedSizeCall`, `MethodInstantiater.RTTI_METHOD`); at the call no class name holds the opened size, and a type that names it is written at its nearest supertype that names none. So `array[\E\](n)` at a size computed at run time, which passes `reflect(n)` to a generic of rank 1 to 3, runs, and so do a list that grows and the ten programs of the compile ladder that stopped at load at such a size, as `V01Vec` and `V20Heads`, observed once at `ac5c0f3140`; at a tuple element type, `array[\(ZZ32,String)\](m)` runs (F-477, the run time's names of tuples; `one_library_tests/OneLibraryRunOpenedSizeTupleElement`). Limits, shown by runs: a value that the call returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369); the checker refuses such a call as a juxtaposition operand (R-1370). Limits (read in the code): an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter keeps the callee's class named by the opened size, and dies at load. Each call site keeps its instance table in a static field of its class, made at the site's first run (`CodeGen.openedSizeTable`; `compiler/codegen/OpenedSizeTableJUTest`), so a call misses only on an instance that the table lacks; a site in code that the code generator writes into a Java interface makes a fresh table at each call, read in the code (`CodeGen.openedSizeTable`). The share that the fresh table at each call held of microGPT's step at `8f138278c7`: F-489, the compiled step's split. Open defect, read in the code and shown by no run: a later arm that the code generator compiles twice (F-507, the arms run in line) holds two copies of a call site's table, each its own static field (`CodeGen.java:10148`); they hold the same instances, so only the table's cost doubles. The choice a later worker would get wrong: a static argument of the enclosing generic has no RTTI class of its own name (`E$RTTIc` does not exist); push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites. Tests: `compiler_tests/NatOpenRun`, `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`, `compiler/codegen/OpenedSizeTableJUTest`. Detail: `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why", R-1173, and "The ladder"; the table: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row"; the two copies, `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "Defects and their homes", item 5.

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: compiler/codegen/CodeGen.java, rungs I's and K2's hunks

Report sections that the entry cites: [S46] `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why"; [S47] `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row"; [S48] `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "Defects and their homes".

## F-472, changed

- Size: at the base 1275 characters; at the landing 1353 characters; now 1353 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-472 **A built-in number type's name used as a value is refused on both paths, 'ZZ32 is a type of many values, not a value.'.** The compiled checker refuses the name of every payload object at the reference, `Boolean` and `Char` too with `FORTRESS_LIBRARY=one` (`compiler_tests/XXXNumberTypeAsValueCompiled.test`). Walk binds the seven number types' names to `BuildEnvironments.TypeOfManyValues`, which `Evaluator.forVarRef` refuses as a value (`tests/NumberTypeAsValueRefusedWalk.fss`, `NumberTypeAsValueBuiltinRefusedWalk.fss`). Under walk the names `Boolean` and `Char` still answer their objects, `true` and the character 0 (R-1409). The compiled checker refuses `FlatString`'s name with the one library by the same test, which no run shows. The ground is the specification's singleton declaration, which declares a sole object (`Specification/basic/objects.tex`, "Object Declarations"): a number type has many values, so its name denotes no value, though the libraries declare it as an object without value parameters (read). Evidence: the tests, observed. Detail: `compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row"; walk's half, `compile-ladder/rung-walk-rules-triage/REPORT.md`, "1. What changed and why, row by row".

Now:

- F-472 **A built-in number type's name used as a value is refused on both paths, 'ZZ32 is a type of many values, not a value.'.** The compiled checker refuses the name of every payload object at the reference, `Boolean` and `Char` too with `FORTRESS_LIBRARY=one` (`compiler_tests/XXXNumberTypeAsValueCompiled.test`). Walk binds the eleven number types' names to `BuildEnvironments.TypeOfManyValues`, which `Evaluator.forVarRef` refuses as a value (`tests/NumberTypeAsValueRefusedWalk.fss`, `NumberTypeAsValueBuiltinRefusedWalk.fss`, `NumberTypeAsValueSmallRefusedWalk.fss` for `ZZ8`, `ZZ16`, `NN8` and `NN16`). Under walk the names `Boolean` and `Char` still answer their objects, `true` and the character 0 (R-1409). The compiled checker refuses `FlatString`'s name with the one library by the same test, which no run shows. The ground is the specification's singleton declaration, which declares a sole object (`Specification/basic/objects.tex`, "Object Declarations"): a number type has many values, so its name denotes no value, though the libraries declare it as an object without value parameters (read). Evidence: the tests, observed. Detail: `compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row"; walk's half, `compile-ladder/rung-walk-rules-triage/REPORT.md`, "1. What changed and why, row by row".

History blocks of the range:

- Written by the gather: 2026-12-20 10:32Z · rewritten · from `explorations/compile-ladder/rung-library-small-integer-types/record.md`, "For FACTS" · by climb batch 42c gather: rung I: the 8- and 16-bit integer types landed; F-131, F-308, F-312, F-314, F-316, F-327, F-331, F-340 and F-472 name them, as the rung record lists (cites [S3])

Report sections that the entry cites: [S49] `Specification/basic/objects.tex`, "Object Declarations"; [S50] `compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row"; [S51] `compile-ladder/rung-walk-rules-triage/REPORT.md`, "1. What changed and why, row by row".

## F-479, changed

- Size: at the base 1838 characters; at the landing 1838 characters; now 1838 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-479 **Beside the library's sized generic `DOT` and number-by-vector or number-by-matrix products, a vocabulary's declaration at arrays without sizes is valid only generic in the element type.** At `RR64` alone, as `opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\])`, it overlaps the library's `opr DOT[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](me: Vector[\T,n\], other: Vector[\T,n\])` (`Library/FortressLibrary.fsi:1864-1879`, `:1992-2002`) at `RR64`, neither more specific, nothing at the meet: the Meet Rule refuses it (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"), and both paths refuse it in one component, though both accept it against the library (R-918); walk refuses the number-by-array case in one component at load (`tests/NumberTimesArrayBesideGenericVectorWalk.fss`). Generic in `T` by the library's bound, the library's sized declarations lie inside it and the pair is valid; the number-by-array products need one declaration per rank (F-75, the checker's positional rule). Neither C4's vocabulary nor `FlatArrays2` declares them now: the models' arrays carry their sizes, and the library's sized `DOT` and number products serve them (decision D, P-87). Evidence: `explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/SkDotCopy.fss`, `SkJuxCopy.fss` refused, `SkDotCopyGen.fss`, `SkJuxCopyGen2.fss` accepted, by `FORTRESS_LIBRARY=one bin/fortress typecheck` and by walk with empty caches (walk refuses `SkJuxCopy`'s shape at load, `tests/NumberTimesArrayBesideGenericVectorWalk.fss`; the probe itself was not run again). Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"; `SKEPTIC.md` beside it, "Findings and fixes"; the ruling, `JUDGE.md`.

Now:

- F-479 **Beside the library's sized generic `DOT` and number-by-vector or number-by-matrix products, a vocabulary's declaration at arrays without sizes is valid only generic in the element type.** At `RR64` alone, as `opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\])`, it overlaps the library's `opr DOT[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](me: Vector[\T,n\], other: Vector[\T,n\])` (`Library/FortressLibrary.fsi:1920-1935`, `:2048-2058`) at `RR64`, neither more specific, nothing at the meet: the Meet Rule refuses it (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"), and both paths refuse it in one component, though both accept it against the library (R-918); walk refuses the number-by-array case in one component at load (`tests/NumberTimesArrayBesideGenericVectorWalk.fss`). Generic in `T` by the library's bound, the library's sized declarations lie inside it and the pair is valid; the number-by-array products need one declaration per rank (F-75, the checker's positional rule). Neither C4's vocabulary nor `FlatArrays2` declares them now: the models' arrays carry their sizes, and the library's sized `DOT` and number products serve them (decision D, P-87). Evidence: `explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/SkDotCopy.fss`, `SkJuxCopy.fss` refused, `SkDotCopyGen.fss`, `SkJuxCopyGen2.fss` accepted, by `FORTRESS_LIBRARY=one bin/fortress typecheck` and by walk with empty caches (walk refuses `SkJuxCopy`'s shape at load, `tests/NumberTimesArrayBesideGenericVectorWalk.fss`; the probe itself was not run again). Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"; `SKEPTIC.md` beside it, "Findings and fixes"; the ruling, `JUDGE.md`.

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: Library/FortressLibrary.fsi, rung I's hunks (the four types' declarations)

Report sections that the entry cites: [S52] `Specification/advanced/overloading.tex`, "Declarations with Static Parameters"; [S53] `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type".

## F-482, changed

- Size: at the base 891 characters; at the landing 891 characters; now 891 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-482 **A generic method call's string of static arguments is made at load wherever a static argument names a type variable or a size, also inside a tuple or an arrow, so a whole array prints compiled.** Compiled path, both libraries. `CodeGen.isSymbolic` reads the whole static argument, so the call's string, from which the closure's class is named, comes from `Naming.hashMethod` and `RTHelpers.symbolicLdc` at load, as at `ReadableArray1`'s `asString`, which calls `mapReduce[\String\]` on an `Indexed[\(ZZ32,T),ZZ32\]` (`Library/FortressLibrary.fss:2673-2684`). Limits: `AnyList`'s `||` of two lists of different element types still dies (R-1430). Evidence: `one_library_tests/OneLibraryRunArrayAsString` (`"" u` for `u = vector[\RR64,3\](1.5)` equals walk's `[0#3][ 1.5 1.5 1.5 ]`). Detail: `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "A whole array printed (R-1434)".

Now:

- F-482 **A generic method call's string of static arguments is made at load wherever a static argument names a type variable or a size, also inside a tuple or an arrow, so a whole array prints compiled.** Compiled path, both libraries. `CodeGen.isSymbolic` reads the whole static argument, so the call's string, from which the closure's class is named, comes from `Naming.hashMethod` and `RTHelpers.symbolicLdc` at load, as at `ReadableArray1`'s `asString`, which calls `mapReduce[\String\]` on an `Indexed[\(ZZ32,T),ZZ32\]` (`Library/FortressLibrary.fss:2765-2776`). Limits: `AnyList`'s `||` of two lists of different element types still dies (R-1430). Evidence: `one_library_tests/OneLibraryRunArrayAsString` (`"" u` for `u = vector[\RR64,3\](1.5)` equals walk's `[0#3][ 1.5 1.5 1.5 ]`). Detail: `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "A whole array printed (R-1434)".

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: Library/FortressLibrary.fss, rung I's hunks

Report sections that the entry cites: [S54] `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "A whole array printed (R-1434)".

## F-483, changed

- Size: at the base 2894 characters; at the landing 3424 characters; now 3424 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-483 **A dotted method's signature in the compiled overloading check is its plain receiver and its parameters, a one tuple-typed parameter read as the tuple's elements.** `OverloadingChecker.toMethodArrows` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:211`) puts the receiver in front of the parameters after the type's static arguments are put in, spreads one parameter of a tuple type of two or more elements without varargs or keywords (`tupleParamSpread`, `:245`), and reads a self-typed trait's receiver at its plain trait type (`plainReceiver`, `:235`), its self type kept for the exclusion test alone (P-157); a trait with a `comprises` clause keeps its self type (R-1438). So `m(x: I)` at `I = (ZZ32, ZZ32)` beside `m(a: ZZ32, b: ZZ32)` is refused by the Meet Rule for dotted methods, 'Invalid overloading of m in object Both', and no valid program reaches a bridge tie of the code generator's place order (F-455). A method whose one parameter has a type variable's type is read beside a method of two or more parameters with the other's parameters as one tuple, for specificity, the Meet Rule, exclusion and coverage (`atOneParameter`, `:880`, called at `:741`), since a dotted call's argument is one tuple (`Specification/basic/overloading.tex:137-138`) and a declaration with static parameters is read over every instance (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"). So `m(x: T)` in `object Q[\T\]` beside `m(a: ZZ32, b: ZZ32)` or `m(p: (ZZ32, ZZ32))` is refused, 'Invalid overloading of m in object Q', where `T`'s bound admits the pair, and accepted where it excludes it; a method's own type parameter there makes the other declaration the more specific. The Return Type Rule reads such a pair as written (`:774-775`): read at the grouped pair, it would refuse the dotted form of R-1048's valid pair, so it does not yet refuse such a pair at a tuple instance (R-1544). Limits: a parameter of type `()` is not spread (R-1439); in the grouping, varargs declarations are read at their expansions, a method of no parameters is not grouped (R-1439, R-1543), and the Meet Rule's third declarations are read as written. A later worker would otherwise read the count of parameters as excluding a pair whose type parameter can hold the other's arguments. Evidence: the refusals observed in the tests named, and the members read in `OverloadingChecker.scala`. Tests: `compiler_tests/XXXMeetRuleDottedTupleParamRefused.test`, `XXXSelfTypedDottedReceiverRefused.test`, `XXXTypeParameterBesideTupleDomain.test`. Detail: `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1382" and "R-1391"; the grouping, `compile-ladder/rung-checker-type-parameter-beside-tuple/REPORT.md`, "What changed and why", and the Return Type Rule read as written, its `SKEPTIC.md`, "The Return Type Rule at the grouped pair".

Now:

- F-483 **A dotted method's signature in the compiled overloading check is its plain receiver and its parameters, a one tuple-typed parameter read as the tuple's elements.** `OverloadingChecker.toMethodArrows` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:211`) puts the receiver in front of the parameters after the type's static arguments are put in, spreads one parameter of a tuple type of two or more elements without varargs or keywords, and reads one parameter of type `()` as the receiver alone (`tupleParamSpread`, `:247-251`), and reads a self-typed trait's receiver at its plain trait type (`plainReceiver`, `:235`), its self type kept for the exclusion test alone (P-157); a trait with a `comprises` clause keeps its self type (R-1438). So `m(x: I)` at `I = (ZZ32, ZZ32)` beside `m(a: ZZ32, b: ZZ32)` is refused by the Meet Rule for dotted methods, 'Invalid overloading of m in object Both', and no valid program reaches a bridge tie of the code generator's place order (F-455). A method whose one parameter has a type variable's type is read beside a method of two or more parameters with the other's parameters as one tuple, and beside a method of no parameters with `()`, for specificity, the Meet Rule, exclusion and coverage (`atOneParameter`, `:1118-1136`, called at `:944`), since a dotted call's argument is one tuple (`Specification/basic/overloading.tex:137-138`) and a declaration with static parameters is read over every instance (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"). So `m(x: T)` in `object Q[\T\]` beside `m()`, `m(a: ZZ32, b: ZZ32)` or `m(p: (ZZ32, ZZ32))` is refused, 'Invalid overloading of m in object Q', where `T`'s bound admits the pair, and accepted where it excludes it; a method's own type parameter there makes the other declaration the more specific. The Return Type Rule reads such a pair as written (`:976-977`): read at the grouped pair, it would refuse the dotted form of R-1048's valid pair, so it does not yet refuse such a pair at a tuple instance (R-1544). `withDeclaredReceiver` reads `m(x: ())` with its declaring type as receiver, as `m()` (`:262-268`). Limits: in the grouping, varargs declarations are read at their expansions, and the Meet Rule's third declarations are read as written; outside it, each varargs declaration's expansion at a pair's number is a third (F-572). A lone parameter of type `Any` is not grouped (R-1567). A later worker would otherwise read the count of parameters as excluding a pair whose type parameter can hold the other's arguments. Evidence: the refusals observed in the tests named, and the members read in `OverloadingChecker.scala`. Tests: `tests/NullaryBesideLoneParameterRefused` (step 7's driver), `compiler_tests/NullaryBelowUnitParameterCompiled.test`, `compiler_tests/XXXMeetRuleDottedTupleParamRefused.test`, `XXXSelfTypedDottedReceiverRefused.test`, `XXXTypeParameterBesideTupleDomain.test`. Detail: `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1382" and "R-1391"; the grouping, `compile-ladder/rung-checker-type-parameter-beside-tuple/REPORT.md`, "What changed and why", and the Return Type Rule read as written, its `SKEPTIC.md`, "The Return Type Rule at the grouped pair"; `()` at length zero, `compile-ladder/rung-checker-varargs-lone-parameter-refusals/REPORT.md`, section 1, and the declaring receiver, its `SKEPTIC.md`.

History blocks of the range:

- Written by the gather: 2026-12-20 10:34Z · rewritten · from `explorations/compile-ladder/rung-checker-varargs-lone-parameter-refusals/record.md`, "For FACTS" · by climb batch 42c gather: rung D2: the compiled overloading check reads varargs declarations at every number of arguments and () at length zero; F-483 rewritten as the rung record quotes it (cites [S55])
- Written by the gather: 2026-12-20 10:54Z · rewritten · by climb batch 42c gather: citations re-mapped: OverloadingChecker.scala's atOneParameter and the Return Type Rule's read moved 199 lines by rung D3's hunks from :541 and rung K2's from :1175 (git diff -U0 47ec9dd496 HEAD)

Report sections that the entry cites: [S52] `Specification/advanced/overloading.tex`, "Declarations with Static Parameters"; [S56] `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1382"; [S57] `compile-ladder/rung-checker-type-parameter-beside-tuple/REPORT.md`, "What changed and why"; [S58] `SKEPTIC.md`, "The Return Type Rule at the grouped pair".

## F-484, changed

- Size: at the base 1310 characters; at the landing 1310 characters; now 1310 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-484 **A field's initial-value expression names only the fields declared before it, on both paths.** The disambiguator walks the members of an object declaration or an object expression in order and refuses there the field's own name and a later field's name, shadowing a top-level name or not: 'Variable n is not defined here: a field's initial value names only the fields declared before it.' (`ExprDisambiguator.walkFieldsInOrder`, `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:737`, and the variable reference's case, `:390`). Methods see every field. An object expression's own field in such an initial-value expression shadows the enclosing object's field of its name (`basic/declarations.tex`, "Reach and Scope of Declarations"). So the compiled constructor never reads a field before it is set by this route, and walk refuses such a program at load (`basic/objects.tex`, "Field Declarations"). Evidence: observed in the tests named. Tests: `compiler_tests/XXXFieldInitializerShadowedNameRefused.test`, `tests/FieldInitializerLaterFieldRefusedWalk.fss`, `tests/ObjectExprFieldLaterFieldRefusedWalk.fss`, `tests/ObjectExprFieldNamesWalk.fss`. Detail: `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1404 and R-1405", and its `SKEPTIC.md`, "Fixes".

Now:

- F-484 **A field's initial-value expression names only the fields declared before it, on both paths.** The disambiguator walks the members of an object declaration or an object expression in order and refuses there the field's own name and a later field's name, shadowing a top-level name or not: 'Variable n is not defined here: a field's initial value names only the fields declared before it.' (`ExprDisambiguator.walkFieldsInOrder`, `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:757`, and the variable reference's case, `:396`). Methods see every field. An object expression's own field in such an initial-value expression shadows the enclosing object's field of its name (`basic/declarations.tex`, "Reach and Scope of Declarations"). So the compiled constructor never reads a field before it is set by this route, and walk refuses such a program at load (`basic/objects.tex`, "Field Declarations"). Evidence: observed in the tests named. Tests: `compiler_tests/XXXFieldInitializerShadowedNameRefused.test`, `tests/FieldInitializerLaterFieldRefusedWalk.fss`, `tests/ObjectExprFieldLaterFieldRefusedWalk.fss`, `tests/ObjectExprFieldNamesWalk.fss`. Detail: `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1404 and R-1405", and its `SKEPTIC.md`, "Fixes".

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: scala_src/disambiguator/ExprDisambiguator.scala, rung G2's hunks

Report sections that the entry cites: [S59] `basic/declarations.tex`, "Reach and Scope of Declarations"; [S60] `basic/objects.tex`, "Field Declarations"; [S61] `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1404 and R-1405"; [S62] `SKEPTIC.md`, "Fixes".

## F-492, changed

- Size: at the base 1783 characters; at the landing 1783 characters; now 1783 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-492 **Under `FORTRESS_LIBRARY=one`, the compiled checker's walks of an api leave its `grammar` declarations to their expansions.** The three walks that entered them, `TypeWellFormedChecker.walk`, its `parameterTypeSpans` finder, which runs where the api writes a numeral type, and `assertAfterTypeChecking`'s `outFinder`, each leave a `GrammarDecl` as it is (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala:71`, `:477`; `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:2594`), as the disambiguator does (`ExprDisambiguator.scala:323`); a template is checked where it expands. So a program that imports a grammar api with an `Id` gap, as `fn i => b` for `i:Id`, a template that names the program's function, as R-291's `(userDouble(a))`, and a typed function expression in a template, R-1202's, compile, and the APL program links (F-491, microGPT's programs compiled). Limits: the generated Scala `Walker` still rebuilds a template gap of a concrete class from its null fields: a `TemplateGapId` has null `apiName` and `text`, and the `Walker` reaches it through its parameter's `SParam` case, matches it as `SId` and rebuilds it as `new Id(info, null, null)`, which throws (`scala_src/nodes/FortressAst.scala:643`), so a walk that enters a grammar declaration crashes; none of the checker's walks enters one. Without the selector, R-288 stops a grammar first. Test: `one_library_tests/GrammarApiTemplatesUse.test`, red on the base with 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null'. Detail: `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why"; the crash as traced before the fix, `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

Now:

- F-492 **Under `FORTRESS_LIBRARY=one`, the compiled checker's walks of an api leave its `grammar` declarations to their expansions.** The three walks that entered them, `TypeWellFormedChecker.walk`, its `parameterTypeSpans` finder, which runs where the api writes a numeral type, and `assertAfterTypeChecking`'s `outFinder`, each leave a `GrammarDecl` as it is (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala:72`, `:482`; `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:2681`), as the disambiguator does (`ExprDisambiguator.scala:327`); a template is checked where it expands. So a program that imports a grammar api with an `Id` gap, as `fn i => b` for `i:Id`, a template that names the program's function, as R-291's `(userDouble(a))`, and a typed function expression in a template, R-1202's, compile, and the APL program links (F-491, microGPT's programs compiled). Limits: the generated Scala `Walker` still rebuilds a template gap of a concrete class from its null fields: a `TemplateGapId` has null `apiName` and `text`, and the `Walker` reaches it through its parameter's `SParam` case, matches it as `SId` and rebuilds it as `new Id(info, null, null)`, which throws (`scala_src/nodes/FortressAst.scala:643`), so a walk that enters a grammar declaration crashes; none of the checker's walks enters one. Without the selector, R-288 stops a grammar first. Test: `one_library_tests/GrammarApiTemplatesUse.test`, red on the base with 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null'. Detail: `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why"; the crash as traced before the fix, `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: TypeWellFormedChecker.scala (rung A2's), STypesUtil.scala (rungs Z3's and G2's) and ExprDisambiguator.scala (rung G2's) hunks

Report sections that the entry cites: [S63] `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why"; [S64] `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

## F-502, changed

- Size: at the base 2649 characters; at the landing 2649 characters; now 2649 characters, over 600.
- Section now: "Execution model".

At the base:

- F-502 **The team's traces of unboxing are a table of representations by type, a comment in the code generator, and a bytecode optimizer that failed on the one class of version 50 that it was run on.** The table, `compiler/optimization/Unbox.java`, lists what to unbox (a primitive, a singleton object, unboxed fields, and a `comprises` clause whose types are unboxable) with a JVM representation for each; it says nothing of generics, of instantiation or of arrays, and no code calls it (F-129). The comment, at the loads of an object factory's parameters, says "when we unbox, this will be type-dependent" (`compiler/codegen/CodeGen.java:6282`). The optimizer, `compiler/asmbytecodeoptimizer/`, reads a compiled jar, inlines native wrappers, removes pairs of boxing and unboxing calls by abstract interpretation (`DefUseChains.java`) and writes `optimizedbytecode_cache` (`bin/BytecodeOptimize`); its tests are switched off (F-185). Run on the expanded leaf of `Matrix.mul` at `RR64` in `ByteCodeOptimizer.optimize`'s order: `Inlining` stops with a `NullPointerException`, since it reads the compiler's prelude jars by a relative path (`Inlining.java:308-310`) and inlines only calls into `CompilerBuiltin` and `CompilerLibrary`; `AbstractInterpretation` throws "pushStack: … causes stack overflow" (`AbstractInterpretationContext.java:153`); `DefUseChains` marks no value boxed, and its removal is commented out (`DefUseChains.java:57`); the class written back fails ASM's `CheckClassAdapter`. The class loader's empty stub, `if (false)`, whose comment promises "all the magic expando-stuff" (`InstantiatingClassloader.getClass`), is in the loader's first commit, before generic instantiation was built; the expansion is in another method (F-18), and nothing read ties the stub to unboxing (inferred). The specification's future-work appendix summarises a note in which a `value` type is an unboxed type, and a field or an element of such a type carries no header (`Specification/appendices/future.tex:29-44`); the note itself is not in the tree. No source read states a design in which the class loader unboxes. So an unboxing pass on compiled bytecode cannot build on the optimizer as it is. Evidence: read in the code and in the git history; the optimizer's failures observed once, on one class written at class-file version 50, before every compiled class rose to 69 (F-521), by a scratch harness (`perf-probes/unboxing-sliceH/TeamOptHarness.java`). Detail: `perf-probes/unboxing-plan/PLAN.md`, "5. The team's design: one design in two layers?"; `perf-probes/unboxing-sliceH/REPORT.md`, "The mechanism: the team's optimizer first, then ASM".

Now:

- F-502 **The team's traces of unboxing are a table of representations by type, a comment in the code generator, and a bytecode optimizer that failed on the one class of version 50 that it was run on.** The table, `compiler/optimization/Unbox.java`, lists what to unbox (a primitive, a singleton object, unboxed fields, and a `comprises` clause whose types are unboxable) with a JVM representation for each; it says nothing of generics, of instantiation or of arrays, and no code calls it (F-129). The comment, at the loads of an object factory's parameters, says "when we unbox, this will be type-dependent" (`compiler/codegen/CodeGen.java:6257`). The optimizer, `compiler/asmbytecodeoptimizer/`, reads a compiled jar, inlines native wrappers, removes pairs of boxing and unboxing calls by abstract interpretation (`DefUseChains.java`) and writes `optimizedbytecode_cache` (`bin/BytecodeOptimize`); its tests are switched off (F-185). Run on the expanded leaf of `Matrix.mul` at `RR64` in `ByteCodeOptimizer.optimize`'s order: `Inlining` stops with a `NullPointerException`, since it reads the compiler's prelude jars by a relative path (`Inlining.java:308-310`) and inlines only calls into `CompilerBuiltin` and `CompilerLibrary`; `AbstractInterpretation` throws "pushStack: … causes stack overflow" (`AbstractInterpretationContext.java:153`); `DefUseChains` marks no value boxed, and its removal is commented out (`DefUseChains.java:57`); the class written back fails ASM's `CheckClassAdapter`. The class loader's empty stub, `if (false)`, whose comment promises "all the magic expando-stuff" (`InstantiatingClassloader.getClass`), is in the loader's first commit, before generic instantiation was built; the expansion is in another method (F-18), and nothing read ties the stub to unboxing (inferred). The specification's future-work appendix summarises a note in which a `value` type is an unboxed type, and a field or an element of such a type carries no header (`Specification/appendices/future.tex:29-44`); the note itself is not in the tree. No source read states a design in which the class loader unboxes. So an unboxing pass on compiled bytecode cannot build on the optimizer as it is. Evidence: read in the code and in the git history; the optimizer's failures observed once, on one class written at class-file version 50, before every compiled class rose to 69 (F-521), by a scratch harness (`perf-probes/unboxing-sliceH/TeamOptHarness.java`). Detail: `perf-probes/unboxing-plan/PLAN.md`, "5. The team's design: one design in two layers?"; `perf-probes/unboxing-sliceH/REPORT.md`, "The mechanism: the team's optimizer first, then ASM".

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: compiler/codegen/CodeGen.java, rungs I's and K2's hunks

Report sections that the entry cites: [S65] `perf-probes/unboxing-plan/PLAN.md`, "5. The team's design: one design in two layers?"; [S66] `perf-probes/unboxing-sliceH/REPORT.md`, "The mechanism: the team's optimizer first, then ASM".

## F-503, changed

- Size: at the base 2045 characters; at the landing 2045 characters; now 2045 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-503 **The compiled checker instantiates a generic functional method's own and lifted static parameters in one substitution, and renames the method's own parameters apart from the receiver's inferred static arguments and its type's lifted parameters apart from the static arguments written at its call.** Compiled path. So a call whose own static argument, inferred or written, has the name of one of the type's static parameters (the method's `e` inferred as `r` beside `Bx`'s own `r`, or `glue[\r\](a, b)`) and a call whose receiver's static argument has the name of one of the method's own (the receiver's `p` inferred as `e` beside `glue[\nat e\]`) each compile and run. The checker's check of a written static argument against its bounds is F-70's (the bound check at a call). Open defect, read in the code and shown by no run: `instantiateMethodApart` (`scala_src/useful/STypesUtil.scala:2256`, R-627's renaming apart) builds its renamed static parameters with `NF.makeStaticParam`, which drops their lower bounds, so a call where such a lower bound decides whether the method applies would be judged without it (inferred). The choice a later worker would get wrong: a renaming apart of the own parameters is keyed by the names that the solved receiver's arguments mention, after the solve (`inferStaticParamsHelper`, `renameApart`), not by the call's argument types. Tests: `compiler_tests/GenericObjectFunctionalMethodCompiled` (its `glueAt`, `productAt` and `glueWrittenAt`), `GenericFunctionalMethodReceiverArgOwnName`. Evidence: observed in those tests' runs on `8d32d70a88`, and on `f9234b30f3` for `glueWrittenAt`; C5's quick check, whose step calls such a method, runs compiled (F-491, microGPT's programs compiled). Detail: `compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why"; the renaming apart at a written static argument and the dropped lower bounds, `compile-ladder/rung-checker-static-name-capture/SKEPTIC.md`, "3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)".

Now:

- F-503 **The compiled checker instantiates a generic functional method's own and lifted static parameters in one substitution, and renames the method's own parameters apart from the receiver's inferred static arguments and its type's lifted parameters apart from the static arguments written at its call.** Compiled path. So a call whose own static argument, inferred or written, has the name of one of the type's static parameters (the method's `e` inferred as `r` beside `Bx`'s own `r`, or `glue[\r\](a, b)`) and a call whose receiver's static argument has the name of one of the method's own (the receiver's `p` inferred as `e` beside `glue[\nat e\]`) each compile and run. The checker's check of a written static argument against its bounds is F-70's (the bound check at a call). Open defect, read in the code and shown by no run: `instantiateMethodApart` (`scala_src/useful/STypesUtil.scala:2274`, R-627's renaming apart) builds its renamed static parameters with `NF.makeStaticParam`, which drops their lower bounds, so a call where such a lower bound decides whether the method applies would be judged without it (inferred). The choice a later worker would get wrong: a renaming apart of the own parameters is keyed by the names that the solved receiver's arguments mention, after the solve (`inferStaticParamsHelper`, `renameApart`), not by the call's argument types. Tests: `compiler_tests/GenericObjectFunctionalMethodCompiled` (its `glueAt`, `productAt` and `glueWrittenAt`), `GenericFunctionalMethodReceiverArgOwnName`. Evidence: observed in those tests' runs on `8d32d70a88`, and on `f9234b30f3` for `glueWrittenAt`; C5's quick check, whose step calls such a method, runs compiled (F-491, microGPT's programs compiled). Detail: `compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why"; the renaming apart at a written static argument and the dropped lower bounds, `compile-ladder/rung-checker-static-name-capture/SKEPTIC.md`, "3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)".

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: scala_src/useful/STypesUtil.scala, rungs Z3's and G2's hunks

Report sections that the entry cites: [S67] `compile-ladder/rung-checker-static-name-capture/REPORT.md`, "1. What changed and why"; [S68] `compile-ladder/rung-checker-static-name-capture/SKEPTIC.md`, "3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)".

## F-510, changed

- Size: at the base 1945 characters; at the landing 1945 characters; now 1945 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-510 **The plain array factories `array`, `array1` and `array2` take a program's own value object as element type with no trait declared, and the sized `vector` and `matrix` take it on the compiled path only if it extends `Number` and `MultiplicativeRing[\T\]`.** At such a type `array1` and `array2` give a plain array (F-229, their choice of a vector or a matrix at the eight number types). At a call of `vector` or `matrix` the compiled checker names only the first conjunct of their bound (F-151) that the type does not meet, `Number` first: 'The static argument CC64 does not satisfy the corresponding bound Number.'; at a written type such as `Vector[\CC64,4\]` it names each. Both extended, the type must declare `getter one()`, `opr TIMES(self, other: T)` and `opr ^(self, other: AnyIntegral)` (`Library/FortressLibrary.fsi:284-288`), and `opr +` (`:272`); `zero` and both `-` have defaults. A missing `^` is refused on both paths: walk 'Object CC64 does not define an abstract method declared in type MultiplicativeRing', compiled 'The inherited abstract method ^(...) from the trait MultiplicativeRing[\CC64\]'. `AnyIntegral` declares no `<=` and no `-` (`:468-470`), so the compiled checker refuses a `^` whose body compares or subtracts on its exponent, 'Could not check call to operator <=', which walk runs; a `typecase` on the exponent passes, as the library's `QQ` `^` does (`Library/FortressLibrary.fss:698-701`). Walk checks neither conjunct at these factories (R-1467, R-53). Once built, a `Vector` and a `Matrix` at such a type are constructed, written and read on both paths, and `Vector`'s `+` raises `CastError` on both (R-1356). Evidence: observed in runs at `13e683a145` of `explorations/cc64-stress/probes/*.fss`: the compile of each type short of the bound exits 255 with the messages quoted, and `VectorNumberRing.fss` compiles, exit 0. Detail: `cc64-stress/REPORT.md`, "2. What CC64 had to extend, per container".

Now:

- F-510 **The plain array factories `array`, `array1` and `array2` take a program's own value object as element type with no trait declared, and the sized `vector` and `matrix` take it on the compiled path only if it extends `Number` and `MultiplicativeRing[\T\]`.** At such a type `array1` and `array2` give a plain array (F-229, their choice of a vector or a matrix at the eight number types). At a call of `vector` or `matrix` the compiled checker names only the first conjunct of their bound (F-151) that the type does not meet, `Number` first: 'The static argument CC64 does not satisfy the corresponding bound Number.'; at a written type such as `Vector[\CC64,4\]` it names each. Both extended, the type must declare `getter one()`, `opr TIMES(self, other: T)` and `opr ^(self, other: AnyIntegral)` (`Library/FortressLibrary.fsi:284-288`), and `opr +` (`:272`); `zero` and both `-` have defaults. A missing `^` is refused on both paths: walk 'Object CC64 does not define an abstract method declared in type MultiplicativeRing', compiled 'The inherited abstract method ^(...) from the trait MultiplicativeRing[\CC64\]'. `AnyIntegral` declares no `<=` and no `-` (`:476-478`), so the compiled checker refuses a `^` whose body compares or subtracts on its exponent, 'Could not check call to operator <=', which walk runs; a `typecase` on the exponent passes, as the library's `QQ` `^` does (`Library/FortressLibrary.fss:710-713`). Walk checks neither conjunct at these factories (R-1467, R-53). Once built, a `Vector` and a `Matrix` at such a type are constructed, written and read on both paths, and `Vector`'s `+` raises `CastError` on both (R-1356). Evidence: observed in runs at `13e683a145` of `explorations/cc64-stress/probes/*.fss`: the compile of each type short of the bound exits 255 with the messages quoted, and `VectorNumberRing.fss` compiles, exit 0. Detail: `cc64-stress/REPORT.md`, "2. What CC64 had to extend, per container".

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: Library/FortressLibrary.fss and .fsi, rung I's hunks (AnyIntegral's comprises clause changed in place)

Report sections that the entry cites: [S69] `cc64-stress/REPORT.md`, "2. What CC64 had to extend, per container".

## F-512, changed

- Size: at the base 1393 characters; at the landing 1393 characters; now 1393 characters, over 600.
- Section now: "Execution model".

At the base:

- F-512 **In microGPT's compiled step every call of the library's bounds check `offset` comes from a subscript in the programs' vocabularies; the library's matrix product reads by `get` and makes none.** `Matrix.mul`'s leaf and the library's element-wise closures read by the 0-based `get`, which checks nothing (`Library/FortressLibrary.fss:2462`, the team's "0-based non-bounds-checked indexing"), so a read of the product makes one check, the JVM's range check of the store, and a subscript `a[i]` or `m[i,j]`, which runs `get(offset(i))` (`:2450`), makes two. A step makes 114,489 calls in C5, over 99 % at lines of `explorations/run-c5/fable/lib/ArrayAlgebra.fss`, and 39,785 in C4, at lines of `explorations/run-c4/src/FlatArrays.fss`, against the product's 438,384 and 496,752 reads (F-499); about 67,600 of C5's calls and 7,200 of C4's are of the rank-2 `offset`. Under slice 3's Java product (F-500) C5 makes 104,169. Limits: counted on the scratch floor F1 (F-497), one pair of runs a program; the sites from one call in 97, sampled. The counter is a measuring device, not a way to build: a scratch class-loader hook that counts the calls of the library's `offset` and changes no value (`perf-probes/sized-bounds/sized-kernels.patch`, `sites.py`). Evidence: measured, two runs of different step counts differenced. Detail: `perf-probes/sized-bounds/REPORT.md`, "Where `offset` runs".

Now:

- F-512 **In microGPT's compiled step every call of the library's bounds check `offset` comes from a subscript in the programs' vocabularies; the library's matrix product reads by `get` and makes none.** `Matrix.mul`'s leaf and the library's element-wise closures read by the 0-based `get`, which checks nothing (`Library/FortressLibrary.fss:2554`, the team's "0-based non-bounds-checked indexing"), so a read of the product makes one check, the JVM's range check of the store, and a subscript `a[i]` or `m[i,j]`, which runs `get(offset(i))` (`:2542`), makes two. A step makes 114,489 calls in C5, over 99 % at lines of `explorations/run-c5/fable/lib/ArrayAlgebra.fss`, and 39,785 in C4, at lines of `explorations/run-c4/src/FlatArrays.fss`, against the product's 438,384 and 496,752 reads (F-499); about 67,600 of C5's calls and 7,200 of C4's are of the rank-2 `offset`. Under slice 3's Java product (F-500) C5 makes 104,169. Limits: counted on the scratch floor F1 (F-497), one pair of runs a program; the sites from one call in 97, sampled. The counter is a measuring device, not a way to build: a scratch class-loader hook that counts the calls of the library's `offset` and changes no value (`perf-probes/sized-bounds/sized-kernels.patch`, `sites.py`). Evidence: measured, two runs of different step counts differenced. Detail: `perf-probes/sized-bounds/REPORT.md`, "Where `offset` runs".

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: Library/FortressLibrary.fss, rung I's hunks

Report sections that the entry cites: [S70] `perf-probes/sized-bounds/REPORT.md`, "Where `offset` runs".

## F-513, changed

- Size: at the base 2738 characters; at the landing 2738 characters; now 2738 characters, over 600.
- Section now: "Execution model".

At the base:

- F-513 **On the compiled path C2 inlines the library's `offset` at every compiled subscript of microGPT's C5, and the rank-2 check costs by the size and the depth that it brings into the compile, not by its own instructions.** Each comparison of the chain `0 <= c < s` is a call of the library's operator on two `ZZ32` boxes that answers a `Boolean` box, and `ZZ32`'s `<=` is `NOT (b < self)` (`Library/FortressLibrary.fss:885-889`), so one chain is five Boolean-valued calls, each Boolean made by `FBoolean.make` through a method handle (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FBoolean.java:20-22`). Under one inlined rank-2 `offset`, C2 inlines 358 calls with the test and 76 without. At `ArrayAlgebra.fss:61`, C5's block product, whose closure makes 43 % of the step's calls of `offset`, the two checks push the compile past C2's node cutoff, so the store's `get`, the arithmetic, the transaction test and the index tuple stay calls, and the closure is too large to inline into its loop. At every rank-2 site the two `<=` Booleans are made 20 frames down, past the inlining depth (F-302), and escape. So C5 on slice 3's Java product allocates 19.4 MB a step with the test and 14.7 MB without. Removing the test's lines (O) is not an upper bound on the check's cost: without them line 61's closure is inlined into its loop, whose compile then meets the cutoff in turn, and plain `<` tests (F-514) took 0.29 to 0.31 ms more off C5's step than O on that floor, 6 of 7 rounds. O took 0.98 ms (17 %) off C5's step on the Java product in one boot and 0.58 ms (10 %) in another, every round in each, and 1.27 ms (18 %) on slice H's leaf; C4's step moved within the spread. A figure per call, such as about 15 ns, divides the step's difference by the calls; the cost is not spread over them. Limits: the inlining evidence is C5's alone, one run a variant, on the Java product and on slice H's leaf with plain access and `int` counters, JDK 25.0.5; the cutoff (`NodeCountInliningCutoff`, not settable in this product JDK) and its value are HotSpot's source's; the time of the cutoff and of the escaped Booleans is not separated (inferred). Evidence: measured on the scratch floor F1 (F-497): `-XX:+LogCompilation` read by `lcsum.py` and `lctree.py`, JFR's allocation samples by `jfralloc.py`, paired timings in 7 rounds at one thread, on 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), JDK 25.0.5, boots 2026-12-12 02:08:46 (the sized-bounds probe) and 14:25:05 (the offset-cost probe), so the two boots' timings are not set beside each other. Detail: `perf-probes/offset-cost/REPORT.md`, "2. Why the rank-2 check costs: the evidence, by kind" and "4. The numbers"; `perf-probes/sized-bounds/REPORT.md`, "The numbers".

Now:

- F-513 **On the compiled path C2 inlines the library's `offset` at every compiled subscript of microGPT's C5, and the rank-2 check costs by the size and the depth that it brings into the compile, not by its own instructions.** Each comparison of the chain `0 <= c < s` is a call of the library's operator on two `ZZ32` boxes that answers a `Boolean` box, and `ZZ32`'s `<=` is `NOT (b < self)` (`Library/FortressLibrary.fss:929-933`), so one chain is five Boolean-valued calls, each Boolean made by `FBoolean.make` through a method handle (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FBoolean.java:20-22`). Under one inlined rank-2 `offset`, C2 inlines 358 calls with the test and 76 without. At `ArrayAlgebra.fss:61`, C5's block product, whose closure makes 43 % of the step's calls of `offset`, the two checks push the compile past C2's node cutoff, so the store's `get`, the arithmetic, the transaction test and the index tuple stay calls, and the closure is too large to inline into its loop. At every rank-2 site the two `<=` Booleans are made 20 frames down, past the inlining depth (F-302), and escape. So C5 on slice 3's Java product allocates 19.4 MB a step with the test and 14.7 MB without. Removing the test's lines (O) is not an upper bound on the check's cost: without them line 61's closure is inlined into its loop, whose compile then meets the cutoff in turn, and plain `<` tests (F-514) took 0.29 to 0.31 ms more off C5's step than O on that floor, 6 of 7 rounds. O took 0.98 ms (17 %) off C5's step on the Java product in one boot and 0.58 ms (10 %) in another, every round in each, and 1.27 ms (18 %) on slice H's leaf; C4's step moved within the spread. A figure per call, such as about 15 ns, divides the step's difference by the calls; the cost is not spread over them. Limits: the inlining evidence is C5's alone, one run a variant, on the Java product and on slice H's leaf with plain access and `int` counters, JDK 25.0.5; the cutoff (`NodeCountInliningCutoff`, not settable in this product JDK) and its value are HotSpot's source's; the time of the cutoff and of the escaped Booleans is not separated (inferred). Evidence: measured on the scratch floor F1 (F-497): `-XX:+LogCompilation` read by `lcsum.py` and `lctree.py`, JFR's allocation samples by `jfralloc.py`, paired timings in 7 rounds at one thread, on 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), JDK 25.0.5, boots 2026-12-12 02:08:46 (the sized-bounds probe) and 14:25:05 (the offset-cost probe), so the two boots' timings are not set beside each other. Detail: `perf-probes/offset-cost/REPORT.md`, "2. Why the rank-2 check costs: the evidence, by kind" and "4. The numbers"; `perf-probes/sized-bounds/REPORT.md`, "The numbers".

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: Library/FortressLibrary.fss, rung I's hunks

Report sections that the entry cites: [S71] `perf-probes/offset-cost/REPORT.md`, "2. Why the rank-2 check costs: the evidence, by kind"; [S72] `perf-probes/sized-bounds/REPORT.md`, "The numbers".

## F-523, changed

- Size: at the base 1882 characters; at the landing 1882 characters; now 1882 characters, over 600.
- Section now: "The specification and the repository's lineage".

At the base:

- F-523 **The specification's "a program must not read values that were never written" has stood unchanged from the 1.0 alpha of 2006-09-19 through the Working Draft of 2011, while its arrays chapter makes the initialisation of an element before its first read the programmer's duty.** The sentence is in the memory model's principles, whose subject is a program that breaks the memory model, and goes on "When a program fails, it must fail gracefully by throwing an exception" (`Specification/basic/memory-model.tex:41-43`). The arrays chapter says "The programmer must also assure that an element is initialized before it is first read", with the footnote "The present implementation signals a fatal error in case of duplicate initialization, or if an uninitialized element is read" (`advanced/parallelism-locality/arrays-distributed.tex:71`): it calls the raise the implementation of its day and requires no check; `init`'s comment in `Library/FortressLibrary.fsi:1598-1602` repeats it. These arrays texts first appear in 1.0 of 2008-03-31. The specification gives no type a default or zero value. Today's raise on both paths is an error that no `catch` takes; whether such a read raises at all is the curator's to decide (R-1478). The choice a later worker would get wrong: dating the sentence by the repository's LaTeX, whose first commit (`0f49d86983`, 2009-11-06) is an import, or reading the specification as requiring a check of every read. Evidence: read, in the `pdftotext -layout` text of `Specification-history/fortress.1.0alpha.pdf` (lines 7017-7019), `fortress.1.0beta.pdf` (7462-7464) and `Specification-1.0-frozen/fortress.1.0.pdf` (4685-4687; the arrays texts at 5337-5344 and 6324-6326), and in `Specification-1.0-frozen/basic/memory-model.tex:42`; the authors of the chapters are not recorded. Detail: `reviews/uninit-read-peers-2026-12-14.md`, sections 3 and 7.

Now:

- F-523 **The specification's "a program must not read values that were never written" has stood unchanged from the 1.0 alpha of 2006-09-19 through the Working Draft of 2011, while its arrays chapter makes the initialisation of an element before its first read the programmer's duty.** The sentence is in the memory model's principles, whose subject is a program that breaks the memory model, and goes on "When a program fails, it must fail gracefully by throwing an exception" (`Specification/basic/memory-model.tex:41-43`). The arrays chapter says "The programmer must also assure that an element is initialized before it is first read", with the footnote "The present implementation signals a fatal error in case of duplicate initialization, or if an uninitialized element is read" (`advanced/parallelism-locality/arrays-distributed.tex:71`): it calls the raise the implementation of its day and requires no check; `init`'s comment in `Library/FortressLibrary.fsi:1654-1658` repeats it. These arrays texts first appear in 1.0 of 2008-03-31. The specification gives no type a default or zero value. Today's raise on both paths is an error that no `catch` takes; whether such a read raises at all is the curator's to decide (R-1478). The choice a later worker would get wrong: dating the sentence by the repository's LaTeX, whose first commit (`0f49d86983`, 2009-11-06) is an import, or reading the specification as requiring a check of every read. Evidence: read, in the `pdftotext -layout` text of `Specification-history/fortress.1.0alpha.pdf` (lines 7017-7019), `fortress.1.0beta.pdf` (7462-7464) and `Specification-1.0-frozen/fortress.1.0.pdf` (4685-4687; the arrays texts at 5337-5344 and 6324-6326), and in `Specification-1.0-frozen/basic/memory-model.tex:42`; the authors of the chapters are not recorded. Detail: `reviews/uninit-read-peers-2026-12-14.md`, sections 3 and 7.

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: Library/FortressLibrary.fsi, rung I's hunks

## F-525, changed

- Size: at the base 1350 characters; at the landing 1350 characters; now 1350 characters, over 600.
- Section now: "Execution model".

At the base:

- F-525 **A native wrapper takes the class-file version of its helper class: `FortressMethodAdapter.visit` passes the helper class's own version through.** `FortressMethodAdapter.visit` (`compiler/nativeInterface/FortressMethodAdapter.java:235-240`) hands the input's `version` to the writer, not `JVM_BYTECODE_VERSION`, the version of the code generator and the class loader (F-521). So on JDK 25 the wrappers in `nativewrapper_cache/` are at 69, as the other compiled classes are, and a helper compiled by another JDK gives its wrapper that JDK's version. Limits: a `CodeGenClassWriter` computes the wrappers' frames (`compiler/nativeInterface/FortressMethodAdapter.java`, read in the code), as F-521 asks of every writer; of the one library's 17 wrappers in one run of `CC64MandelbrotStored`, 9 were verified by the type-checking verifier and none fell back; the others were not logged as loaded. Evidence: measured in one trial at `6c7b36080f` on the base build `b8fccfd90d` on JDK 25: the 16 wrappers of a cold prelude folder, the 17 of the one library's folder and the 19 of the base build's `nativewrapper_cache` are all version 69, and the JVM's verification log of `CC64MandelbrotStored` read; the pass-through read in the code. Detail: `reviews/compiler-architecture-review-2026-12-14.md`, "1.6 How a native binding becomes code: 5 places".

Now:

- F-525 **A native wrapper takes the class-file version of its helper class: `FortressMethodAdapter.visit` passes the helper class's own version through.** `FortressMethodAdapter.visit` (`compiler/nativeInterface/FortressMethodAdapter.java:239-244`) hands the input's `version` to the writer, not `JVM_BYTECODE_VERSION`, the version of the code generator and the class loader (F-521). So on JDK 25 the wrappers in `nativewrapper_cache/` are at 69, as the other compiled classes are, and a helper compiled by another JDK gives its wrapper that JDK's version. Limits: a `CodeGenClassWriter` computes the wrappers' frames (`compiler/nativeInterface/FortressMethodAdapter.java`, read in the code), as F-521 asks of every writer; of the one library's 17 wrappers in one run of `CC64MandelbrotStored`, 9 were verified by the type-checking verifier and none fell back; the others were not logged as loaded. Evidence: measured in one trial at `6c7b36080f` on the base build `b8fccfd90d` on JDK 25: the 16 wrappers of a cold prelude folder, the 17 of the one library's folder and the 19 of the base build's `nativewrapper_cache` are all version 69, and the JVM's verification log of `CC64MandelbrotStored` read; the pass-through read in the code. Detail: `reviews/compiler-architecture-review-2026-12-14.md`, "1.6 How a native binding becomes code: 5 places".

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: compiler/nativeInterface/FortressMethodAdapter.java, rungs I's and K2's hunks

Report sections that the entry cites: [S73] `reviews/compiler-architecture-review-2026-12-14.md`, "1.6 How a native binding becomes code: 5 places".

## F-547, changed

- Size: at the base 3204 characters; at the landing 3854 characters; now 3854 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-547 **Each size condition and equation of a `where` clause is computed exactly wherever its sizes are numerals, by one evaluator that the compiled checker and walk share (`nodes_util/SizeConditions.java`), and the class loader refuses an instance whose type's condition fails.** The checker decides at a call whose static arguments it infers, at a type's use and at every coercion; a condition open at a call or a coercion is met only where a clause around it states the same condition (a worker's default, the curator's to decide), and at a type's use it is left to the instance. Walk decides at each instance and forms no member whose condition fails there, nor counts it among its name's overloads. The class loader reads a type's conditions from their postfix spelling in the template's translation data by one reader, `Naming.readPostfix` (`runtimeSystem/Naming.java:1406-1427`), whose operators are those that `Naming.sizeOp` computes and whose comparisons those that `Naming.sizeCompare` decides, the functions that the shared evaluator calls; `NamingCzar` writes the spelling into entries that each hold a size's value, its spelling and its shown form (`PostfixSize`, `:1375-1394`), and `foldSize` spells a size and `refusedInstance` decides a condition through the reader; it also refuses an instance whose size is outside its kind (F-140, the range of a size). The loader's refusal is a `java.lang.Error` (a worker's default, its form the curator's to decide). The ASCII `<=` and `>=` parse in a `where` clause, and a size's exponent may be any bracketed size (a worker's default, the curator's to decide). Each such default is built and runs, and the curator's answer may change it. It builds P-151, the `where` forms built. Limits: a call whose static arguments are written is not decided by the checker (R-1539); a constraint on a `bool` parameter is decided by neither path (R-1538); the overloading check reads no condition (whether it waits, the curator's to decide); under walk a call of an inherited functional method that walk did not form at its instance, since its condition fails there, fails as no overload matching; the loader's display of a failed condition with operations on both sides is garbled (R-1563). The choice a later worker would get wrong: a traversal of a size's postfix spelling anywhere but `Naming`. Tests: `tests/SizeConditionsWalk`, `SizeConditionComparisonsWalk`, `SizeConditionTypeLoadsWalk`, `SizeConditionMemberUnformedWalk`, `SizeConditionFunctionalMethodUnformedWalk` and the walk refusals beside them; `compiler_tests/SizeConditionsCompiled`, `SizeLoaderConditionCompiled`, `NatArithBeyondRun`, the `XXXSizeCondition*RefusedCompiled` files. Detail: the postfix reader, `compile-ladder/rung-runtime-size-decisions-once/REPORT.md`, section 3; `compile-ladder/rung-size-conditions-step-one/REPORT.md`, "1. What changed and why", "9. Programs run, old code against new" and "14. The drift check's places"; `compile-ladder/plan-43/probes/size-conditions/REPORT.md`, "What was built"; the member left out of its overload set and the one comparison function, `compile-ladder/rung-size-conditions-step-one/SKEPTIC.md`, "5. Findings and what the skeptic did".

Now:

- F-547 **Each size condition and equation of a `where` clause is computed exactly wherever its sizes are numerals, by one evaluator that the compiled checker and walk share (`nodes_util/SizeConditions.java`), and the class loader refuses an instance whose type's condition fails.** The checker decides at a call whose static arguments it infers or that writes them (a constructor's written call as its type's use), at a type's use and at every coercion; a condition open at a call or a coercion is met only where a clause around it states the same condition (a worker's default, the curator's to decide), and at a type's use it is left to the instance. Walk decides at each instance and forms no member whose condition fails there, nor counts it among its name's overloads. The class loader reads a type's conditions from their postfix spelling in the template's translation data by one reader, `Naming.readPostfix` (`runtimeSystem/Naming.java:1431-1453`), whose operators are those that `Naming.sizeOp` computes and whose comparisons those that `Naming.sizeCompare` decides, the functions that the shared evaluator calls; `NamingCzar` writes the spelling into entries that each hold a size's value, its spelling and its shown form (`PostfixSize`, `:1397-1419`), and `foldSize` spells a size and `refusedInstance` decides a condition through the reader; it also refuses an instance whose size is outside its kind (F-140, the range of a size). The loader's refusal is a `java.lang.Error` (a worker's default, its form the curator's to decide). The ASCII `<=` and `>=` parse in a `where` clause, and a size's exponent may be any bracketed size (a worker's default, the curator's to decide). Each such default is built and runs, and the curator's answer may change it. It builds P-151, the `where` forms built. Limits: a constraint on a `bool` parameter is decided by neither path (R-1538); the overloading check reads no condition (whether it waits, the curator's to decide); under walk a call of an inherited functional method that walk did not form at its instance, since its condition fails there, fails as no overload matching; a written reference passed as a value is not decided by the checker (R-1586); the compiled dispatch runs a declaration whose condition is false at the call (R-1587), and walk stops at a written call whose most specific declaration's condition is false though another applies (R-1588); the checker holds an object's condition as stated in its methods, not in its coercions (R-1584), and decides it at an inferred constructor call, not at a written one (R-1585). A condition and a size are shown by one display, `Naming.showSizeCondition` and `Naming.showSizeOp` (`runtimeSystem/Naming.java:1297-1306`), which `SizeConditions.show` and the loader call. The choice a later worker would get wrong: a traversal of a size's postfix spelling anywhere but `Naming`. Tests: `tests/SizeConditionsWalk`, `SizeConditionComparisonsWalk`, `SizeConditionTypeLoadsWalk`, `SizeConditionMemberUnformedWalk`, `SizeConditionFunctionalMethodUnformedWalk` and the walk refusals beside them; `compiler_tests/SizeConditionsCompiled`, `SizeLoaderConditionCompiled`, `NatArithBeyondRun`, the `XXXSizeCondition*RefusedCompiled` files. Detail: the postfix reader, `compile-ladder/rung-runtime-size-decisions-once/REPORT.md`, section 3; `compile-ladder/rung-size-conditions-step-one/REPORT.md`, "1. What changed and why", "9. Programs run, old code against new" and "14. The drift check's places"; `compile-ladder/plan-43/probes/size-conditions/REPORT.md`, "What was built"; the member left out of its overload set and the one comparison function, `compile-ladder/rung-size-conditions-step-one/SKEPTIC.md`, "5. Findings and what the skeptic did"; the written call and the one display, `compile-ladder/rung-sizes-decided-once-more/REPORT.md`, section 1.

History blocks of the range:

- Written by the gather: 2026-12-20 10:44Z · rewritten · from `explorations/compile-ladder/rung-sizes-decided-once-more/record.md`, "For FACTS" · by climb batch 42c gather: rung Z3: a written call decides its size conditions; F-140 and F-547 in the words of the rung record, their Naming.java citations on the merged tree (rung I moved them four lines further) (cites [S5])
- Written by the merged-diff review: 2026-12-20 11:50Z · rewritten · by climb batch 42c's merged-diff review: the citation's range ends where the cited functions end on main after the batch (I's hunks and Z3's skeptic's comment fix moved it)

Report sections that the entry cites: [S74] `compile-ladder/rung-size-conditions-step-one/REPORT.md`, "1. What changed and why"; [S75] `compile-ladder/plan-43/probes/size-conditions/REPORT.md`, "What was built"; [S76] `compile-ladder/rung-size-conditions-step-one/SKEPTIC.md`, "5. Findings and what the skeptic did".

## F-549, changed

- Size: at the base 2402 characters; at the landing 3516 characters; now 3516 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-549 **Type aliases expand once, in the pre-type-checking desugaring that both paths run, so no later phase meets an alias in a component.** `compiler/TypeAliasExpander.java`, run from `PreTypeCheckDesugarer` for an api and for a component, expands each top-level alias, with or without static parameters (type, `nat`, `int`, `opr`), at every use; a component's alias declarations are dropped there and an api's kept, expanded, which its importers bind and expand. It refuses a recursive alias, 'Recursive type alias: R', two overloads that differ only by an alias as one declaration twice, an alias that stands for no trait type where only a trait type may stand (an extends, excludes or comprises clause, a bound, a catch clause), 'Type alias InExtends stands for (ZZ32, ZZ32), which is not a trait type.', and an alias that shares its name with another type declaration of its component or api, 'Type Twice is already declared.'. The disambiguator, which runs before the expansion, reads an alias in an extends clause through the expander's one instantiation, `TypeAliasExpander.instance`, to gather inherited methods (`STypesUtil.uberInheritedMethods`). The checker's trait table, which looks a trait up by name across the unit and every api, skips an api's alias (`TraitTable.findDeclared`, `scala_src/typechecker/TraitTable.scala`; `one_library_tests/ExportTypeAliasSame`). Limits: an alias in a `where` clause is refused as undefined (R-1537); an alias with a `bool` parameter expands, and the compiled path then stops at the `bool` parameter, as it does without the alias (R-763, R-764). The choice a later worker would get wrong: looking for alias expansion in the checker or the code generator, where none is reached: the checker's normalisation keeps one arm for an alias, `walkTraitTypeInner`'s (`scala_src/types/TypeAnalyzer.scala:714-719`), which no run shows reached. Tests: `tests/TypeAliasExpansion`, `TypeAliasImported`, `TypeAliasRecursiveRefused`, `TypeAliasOverloadRefused`, `TypeAliasNotTraitRefused`, `TypeAliasDeclaredTwiceRefused`, `TypeAliasApiDeclaredTwiceRefused`. Detail: `compile-ladder/plan-42/probes/type-aliases/REPORT.md`, "The patch, finished"; `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why"; the extends clause, the non-trait alias and the name declared twice, `compile-ladder/rung-front-type-aliases/SKEPTIC.md`, "Findings and fixes".

Now:

- F-549 **Type aliases expand once, in the pre-type-checking desugaring that both paths run, so no later phase meets an alias in a component.** `compiler/TypeAliasExpander.java`, run from `PreTypeCheckDesugarer` for an api and for a component, expands each top-level alias, with or without static parameters (type, `nat`, `int`, `opr`), at every use; a component's alias declarations are dropped there and an api's kept as written, which its importers bind and expand, and which the checker's well-formedness check reads through the expander (`TypeAliasExpander.expanded`). It refuses a recursive alias, 'Recursive type alias: R', two overloads that differ only by an alias as one declaration twice, an alias that stands for no trait type where only a trait type may stand (an extends, excludes or comprises clause, a bound, a catch clause), 'Type alias InExtends stands for (ZZ32, ZZ32), which is not a trait type.', and an alias that shares its name with another type declaration of its component or api, 'Type Twice is already declared.'. The disambiguator, which runs before the expansion, reads an alias in an extends clause through the expander's one instantiation, `TypeAliasExpander.instance`, to gather inherited methods (`STypesUtil.uberInheritedMethods`). The checker's trait table, which looks a trait up by name across the unit and every api, skips an api's alias (`TraitTable.findDeclared`, `scala_src/typechecker/TraitTable.scala`; `one_library_tests/ExportTypeAliasSame`). An alias declared in a `where` clause of a trait, object, function or method is bound by the disambiguator (`compiler/disambiguator/LocalTypeAliasEnv.java`; `TypeDisambiguator.extendWhereAliases`) in its whole declaration but for a trait's or object's static parameters, extends and excludes clauses, as a trait's where-clause type variables are, expanded there and dropped from the clause, so `same[\T\](x: U): U where { type U = T }` runs on both paths; named in its own trait's extends clause it is undefined, 'H is undefined.', so that no where-clause variable enters an extends clause through an alias (`Specification/basic/traits.tex:182`); a function's where-clause type variable is not bound at all (R-1238). Limits: a where alias hides a type of its name, as a static parameter does, where the specification refuses the second declaration (R-1592); an alias with a `bool` parameter expands, and the compiled path then stops at the `bool` parameter, as it does without the alias (R-763, R-764). The choice a later worker would get wrong: looking for alias expansion in the checker or the code generator, where none is reached: the checker has no alias arm, its normalisation reading a trait type that named an alias as a trait (`scala_src/types/TypeAnalyzer.scala:713`, `walkTraitTypeInner`; an instrumented copy over the alias programs and the library met none, no test). Tests: `tests/TypeAliasExpansion`, `TypeAliasImported`, `TypeAliasRecursiveRefused`, `TypeAliasOverloadRefused`, `TypeAliasNotTraitRefused`, `TypeAliasDeclaredTwiceRefused`, `TypeAliasApiDeclaredTwiceRefused`. Detail: `compile-ladder/plan-42/probes/type-aliases/REPORT.md`, "The patch, finished"; `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why"; the extends clause, the non-trait alias and the name declared twice, `compile-ladder/rung-front-type-aliases/SKEPTIC.md`, "Findings and fixes"; the where clause's alias and the arm deleted, `compile-ladder/rung-front-alias-text-and-where/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-20 10:47Z · rewritten · from `explorations/compile-ladder/rung-front-alias-text-and-where/record.md`, "FACTS" · by climb batch 42c gather: rung A2: an alias compared by its text, a where clause alias bound and expanded, the alias arm deleted; F-549 and F-550 in the words of the rung record, the where alias scope kept in F-549 rather than an entry apart (cites [S77])

Report sections that the entry cites: [S78] `compile-ladder/plan-42/probes/type-aliases/REPORT.md`, "The patch, finished"; [S79] `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why"; [S80] `compile-ladder/rung-front-type-aliases/SKEPTIC.md`, "Findings and fixes"; [S81] `compile-ladder/rung-front-alias-text-and-where/REPORT.md`, "What changed and why".

## F-550, changed

- Size: at the base 1168 characters; at the landing 1652 characters; now 1652 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-550 **A component that exports an api declares each of the api's type aliases again, the same, or both paths refuse it, in the desugaring before the checker.** The messages are the export check's: 'does not define all declarations ... Missing declarations: {type Count = ZZ64 at ...}' and 'are not matched ... Unmatched declarations: {(type Idx = ZZ32 at ..., due to a different declaration of the type alias)}' (`ExportChecker.checkTypeAliases`, called from `TypeAliasExpander`). Limits: the two declarations are compared with their aliases expanded, where the specification compares their text, so a component's `type A = B` with `type B = ZZ32` satisfies an api's `type A = ZZ32` (R-1536); walk checks nothing else of an api (R-841). The choice a later worker would get wrong: the refusal is an error before the checker, so it is in neither the checker's export stage nor the count stage's export column, where a library alias that differs would show as `#stopped`. Tests: `tests/ExportTypeAliasMissing`, `tests/ExportTypeAliasDiffers`, `one_library_tests/ExportTypeAliasSame`. Detail: `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why".

Now:

- F-550 **A component that exports an api declares each of the api's type aliases again, the same, or both paths refuse it, in the desugaring before the checker.** The messages are the export check's: 'does not define all declarations ... Missing declarations: {type Count = ZZ64 at ...}' and 'are not matched ... Unmatched declarations: {(type Idx = ZZ32 at ..., due to a different declaration of the type alias)}' (`ExportChecker.checkTypeAliases`, called from `TypeAliasExpander`). The two declarations are compared as written, by their text, the names as the disambiguator resolved them (`ExportChecker.equalTypeAliases`), so a component's `type A = B` with `type B = ZZ32` does not satisfy an api's `type A = ZZ32` (`tests/ExportTypeAliasDiffers`). Limits: the comparison is of parsed declarations, not of scanned text, so a redundant parenthesis is accepted and one text naming two traits refused (R-1591); an alias of an array type is refused though declared the same (R-1590); the compiled check ignores an exported trait's or object's `where` clause (R-1593); walk checks nothing else of an api (R-841). The choice a later worker would get wrong: the refusal is an error before the checker, so it is in neither the checker's export stage nor the count stage's export column, where a library alias that differs would show as `#stopped`. Tests: `tests/ExportTypeAliasMissing`, `tests/ExportTypeAliasDiffers`, `one_library_tests/ExportTypeAliasSame`. Detail: `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why"; the comparison by the text, `compile-ladder/rung-front-alias-text-and-where/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-20 10:47Z · rewritten · from `explorations/compile-ladder/rung-front-alias-text-and-where/record.md`, "FACTS" · by climb batch 42c gather: rung A2: an alias compared by its text, a where clause alias bound and expanded, the alias arm deleted; F-549 and F-550 in the words of the rung record, the where alias scope kept in F-549 rather than an entry apart (cites [S77])

Report sections that the entry cites: [S79] `compile-ladder/rung-front-type-aliases/REPORT.md`, "What changed and why"; [S81] `compile-ladder/rung-front-alias-text-and-where/REPORT.md`, "What changed and why".

## F-556, changed

- Size: at the base 2241 characters; at the landing 2606 characters; now 2606 characters, over 600.
- Section now: "Execution model".

At the base:

- F-556 **A coercion that the desugarer lifts is a top-level function named `coerce✎T`, the word `coerce`, the desugarer's mark U+270E and its type's name, which no program can spell.** The prefix is `NamingCzar.LIFTED_COERCION_PREFIX`, `COERCION_NAME + Naming.GENERATED` (`compiler/NamingCzar.java:115`; the mark, `runtimeSystem/Naming.java:215`, which the desugarer's temporaries also carry, `nodes_util/DesugarerUtil.java:131-133`); `NodeUtil.isLiftedCoercion` takes a function for a lifted coercion by that prefix alone (`nodes_util/NodeUtil.java:1546-1550`), and the code generator (`compiler/codegen/CodeGen.java`, `numeralCoercionSiteDesc`, `isNumeralCoercionCall`, `numeralCoercionMethods`), the checker (`scala_src/typechecker/CoercionOracle.scala`, `numberUses`) and walk (`interpreter/evaluator/values/Coercions.java`) read the constant, and the compiled overloading check, which checks only the names that `IdentifierUtil.validId` admits, takes a name with the prefix as a checked name too (`scala_src/typechecker/OverloadingChecker.scala`, `isDeclaredName`), so a type's coercions are still checked as an overloading on both paths: `object K` with `coerce(s: S)` and `coerce(t: T)`, `S` and `T` unrelated, is refused, 'Invalid overloading of coerce✎K in component ...'. No identifier holds U+270E (`parser/Identifier.rats:42-44` over `parser/Unicode.rats`; `Specification/basic/lexical-structure.tex`, word characters), so a program's own function named `coerce_X` is a plain function on walk and on both compiled libraries, and converts nothing. The compiled method of a lifted coercion and the fold's method carry the mark too: `coerce✎ZZ(FZZ32)`, `coerce✎ZZ№natural(FZZ, FZZ, FZZ)` in the prelude's jar. Test: `tests/OwnFunctionNamedLikeCoercionWalk` (walk), `tests/OwnFunctionNamedLikeCoercionIsNoCoercionWalk` (a refusal at load), `compiler/desugarer/NumeralCoercionFoldJUTest` (reads the constant), `compiler_tests/XXXCoercionTieUncovered` (the coercions' overloading refused on the compiled path). Detail: `compile-ladder/rung-lifted-coercion-name/REPORT.md`, "1. What changed and why"; the overloading check's reader and walk's silent form, `compile-ladder/rung-lifted-coercion-name/SKEPTIC.md`, "Fixes and corrections".

Now:

- F-556 **A coercion that the desugarer lifts is a top-level function named `coerce✎T`, the word `coerce`, the desugarer's mark U+270E and its type's name, which no program can spell.** The prefix is `NamingCzar.LIFTED_COERCION_PREFIX`, `COERCION_NAME + Naming.GENERATED` (`compiler/NamingCzar.java:116`; the mark, `runtimeSystem/Naming.java:215`, which the desugarer's temporaries also carry, `nodes_util/DesugarerUtil.java:131-133`); `NamingCzar.isLiftedCoercionName` is the one test of the prefix (`compiler/NamingCzar.java:1862-1864`); `NodeUtil.isLiftedCoercion`, which takes a function for a lifted coercion by that prefix alone (`nodes_util/NodeUtil.java:1546-1550`), the code generator (`compiler/codegen/CodeGen.java`, `numeralCoercionSiteDesc`, `isNumeralCoercionCall`, `numeralCoercionMethods`), the checker (`scala_src/typechecker/CoercionOracle.scala`, `numberUses`), walk (`interpreter/evaluator/values/Coercions.java`, `coercionTypes`) and the compiled overloading check, which checks only the names that `IdentifierUtil.validId` admits and takes a name with the prefix as a checked name too (`scala_src/typechecker/OverloadingChecker.scala`, `isDeclaredName`), call it; walk still spells a lifted coercion's name as the prefix and the type's name in three members of `Coercions.java` outside the predicate, so a type's coercions are still checked as an overloading on both paths: `object K` with `coerce(s: S)` and `coerce(t: T)`, `S` and `T` unrelated, is refused, 'Invalid overloading of coerce✎K in component ...'. No identifier holds U+270E (`parser/Identifier.rats:42-44` over `parser/Unicode.rats`; `Specification/basic/lexical-structure.tex`, word characters), so a program's own function named `coerce_X` is a plain function on walk and on both compiled libraries, and converts nothing. The compiled method of a lifted coercion and the fold's method carry the mark too: `coerce✎ZZ(FZZ32)`, `coerce✎ZZ№natural(FZZ, FZZ, FZZ)` in the prelude's jar. Test: `tests/OwnFunctionNamedLikeCoercionWalk` (walk), `tests/OwnFunctionNamedLikeCoercionIsNoCoercionWalk` (a refusal at load), `compiler/desugarer/NumeralCoercionFoldJUTest` (reads the constant), `compiler_tests/XXXCoercionTieUncovered` (the coercions' overloading refused on the compiled path). Detail: `compile-ladder/rung-lifted-coercion-name/REPORT.md`, "1. What changed and why"; the one predicate, `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why", step 2; the overloading check's reader and walk's silent form, `compile-ladder/rung-lifted-coercion-name/SKEPTIC.md`, "Fixes and corrections".

History blocks of the range:

- Written by the gather: 2026-12-20 10:37Z · rewritten · from `explorations/compile-ladder/rung-compiled-overload-tag-once/record.md`, "FACTS" · by climb batch 42c gather: rung K2: the pawn decided once; F-556, F-557, F-558 and F-561 in the words of the rung record, Sentences made false (cites [S82])
- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: compiler/NamingCzar.java, rung K2's hunks

Report sections that the entry cites: [S83] `compile-ladder/rung-lifted-coercion-name/REPORT.md`, "1. What changed and why"; [S84] `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why"; [S85] `compile-ladder/rung-lifted-coercion-name/SKEPTIC.md`, "Fixes and corrections".

## F-557, changed

- Size: at the base 1286 characters; at the landing 1172 characters; now 1172 characters, over 600.
- Section now: "Execution model".

At the base:

- F-557 **Compiled, a component's task class is named `<component>$task@<N>`, a name that no type of the component can take.** `NamingCzar.gensymTaskName` puts `@`, which no identifier holds, between `$task` and the task's number in the component (`compiler/NamingCzar.java:988-990`); a type's class is `<component>$<name>` (`makeInnerClassName`, `:1027-1029`), so an object `task0` and the first task class are `X$task0` and `X$task@0`. A function expression's class carries `@` in the same way (`$fn@`, `:1006`). A compiled task trace and a jar's entries name a task class `…$task@0`, and the class loader finds and expands the task classes, generic ones among them, by rules that `@` does not touch. The choice a later worker would get wrong: a new generated class name of a component holds a character that no identifier holds; a reader of task class names matches `$task@`, as `compiler_tests/RuntimeOwnOperationsCompiled.test` does. Limits: the unused `gensymArrowClassName(String)` (`$implementation<N>`, `:992-995`) holds none (read in the code). Test: `one_library_tests/ObjectNamedLikeTaskClass`. Detail: `compile-ladder/rung-compiled-task-class-names/REPORT.md`, "1. What changed and why", "2. The test, failing and passing" and "3. The readers of task class names, checked".

Now:

- F-557 **Compiled, a component's task class is named `<component>$task@<N>`, a name that no type of the component can take.** `NamingCzar.gensymTaskName` puts `@`, which no identifier holds, between `$task` and the task's number in the component (`compiler/NamingCzar.java:1053-1055`); a type's class is `<component>$<name>` (`makeInnerClassName`, `:1087-1089`), so an object `task0` and the first task class are `X$task0` and `X$task@0`. A function expression's class carries `@` in the same way (`$fn@`, `:1066`). A compiled task trace and a jar's entries name a task class `…$task@0`, and the class loader finds and expands the task classes, generic ones among them, by rules that `@` does not touch. The choice a later worker would get wrong: a new generated class name of a component holds a character that no identifier holds; a reader of task class names matches `$task@`, as `compiler_tests/RuntimeOwnOperationsCompiled.test` does. Test: `one_library_tests/ObjectNamedLikeTaskClass`. Detail: `compile-ladder/rung-compiled-task-class-names/REPORT.md`, "1. What changed and why", "2. The test, failing and passing" and "3. The readers of task class names, checked".

History blocks of the range:

- Written by the gather: 2026-12-20 10:37Z · rewritten · from `explorations/compile-ladder/rung-compiled-overload-tag-once/record.md`, "FACTS" · by climb batch 42c gather: rung K2: the pawn decided once; F-556, F-557, F-558 and F-561 in the words of the rung record, Sentences made false (cites [S82])
- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: compiler/NamingCzar.java, rungs I's and K2's hunks

Report sections that the entry cites: [S86] `compile-ladder/rung-compiled-task-class-names/REPORT.md`, "1. What changed and why".

## F-558, changed

- Size: at the base 1080 characters; at the landing 1384 characters; now 1384 characters, over 600.
- Section now: "Execution model".

At the base:

- F-558 **A compiled program starts at its component class's static `main` of descriptor `()V`, the springboard that the code generator writes, which calls `run`; a program's own top-level `main()` is a plain function.** The springboard is written only into a component that exports `Executable` (`compiler/codegen/CodeGen.java:644-647`, `:708-766`), so `fortress run` of any other component stops with `java.lang.NoSuchMethodException: X.main()V`, also where the component declares its own `main()`. `MainWrapper.main` finds it by name, no parameters, `void` result and `static` (`runtimeSystem/MainWrapper.java:55-63`), after the program's classes are initialized (F-348). A program's `main()` compiles to `static FVoid main()` beside it; no compiled Fortress function has a `void` result, so the descriptor singles the springboard out, and a lookup by name and parameters alone does not. Test: `one_library_tests/OwnMainBesideRun`. Detail: `compile-ladder/rung-compiled-entry-point/REPORT.md`, "1. What changed and why" and "2. The test, failing on the base and passing after".

Now:

- F-558 **A compiled program starts at its component class's static `main` of descriptor `()V`, the springboard that the code generator writes, which calls `run`; a program's own top-level `main()` is a plain function.** The springboard is written only into a component that exports `Executable` (`compiler/codegen/CodeGen.java:644-647`, `:708-766`), so `fortress run` of any other component stops with `java.lang.NoSuchMethodException: X.main()V`, also where the component declares its own `main()`. `MainWrapper.main` finds it by the constant pair `NamingCzar.SPRINGBOARD_NAME` and `SPRINGBOARD_DESC`, `main` and `()V`, the name and the method's descriptor, and `static` (`runtimeSystem/MainWrapper.java:57-65`; `compiler/NamingCzar.java:124-125`), and `CodeGen.generateMainMethod` writes it by the same pair, after the program's classes are initialized (F-348). A program's `main()` compiles to `static FVoid main()` beside it; no compiled Fortress function has a `void` result, so the descriptor singles the springboard out, and a lookup by name and parameters alone does not. Test: `one_library_tests/OwnMainBesideRun`. Detail: `compile-ladder/rung-compiled-entry-point/REPORT.md`, "1. What changed and why" and "2. The test, failing on the base and passing after"; the constant pair, `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why", step 2.

History blocks of the range:

- Written by the gather: 2026-12-20 10:37Z · rewritten · from `explorations/compile-ladder/rung-compiled-overload-tag-once/record.md`, "FACTS" · by climb batch 42c gather: rung K2: the pawn decided once; F-556, F-557, F-558 and F-561 in the words of the rung record, Sentences made false (cites [S82])

Report sections that the entry cites: [S87] `compile-ladder/rung-compiled-entry-point/REPORT.md`, "1. What changed and why"; [S84] `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why".

## F-561, changed

- Size: at the base 3019 characters; at the landing 3449 characters; now 3449 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-561 **Tuple spreading is one run-time function, `runtimeSystem/Flatten`, and every descriptor call of the code generator names its position's role.** The function (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Flatten.java:14`: `tupleElements`, `spread`, `tupleParameter`, `spreadParameter`, `parameterCount`, `isTupleName`) reads internal names and descriptors only and depends on no class of the checker or of `nodes`, so the class loader runs it; `NamingCzar.jvmTypeDesc`'s `forTupleType` and the splice variant of `jvmSignatureFor`, `CodeGen.tupleElementsMethods`, `CodeGen.pushTupleElements`, the factory's count, `OverloadSet.generateCall`'s count and `Instantiater.visitMethod` call it, and the loader's flag for flattening inside arrows and the closure field's second form are gone. The roles are `Flatten.Role`'s values, each a form (descriptor or class name, a tuple spread or boxed, a special type as its interface): PARAMETERS spreads a declaration's one tuple parameter; ELEMENT, RESULT, LOCAL and FIELD are descriptors with a tuple boxed; CAST_TARGET and CLASS class names; INTERFACE an interface position; METHOD an arrow's method descriptor, `jvmMethodDesc` folded into it (its answers at a non-arrow, which no caller passes, now throw). No call line of `jvmTypeDesc` in `CodeGen`, `OverloadSet`, `VarCodeGen` and `FortressMethodAdapter` passes a flag. The choice a later worker would get wrong: a new position takes a role, never a flag or a second traversal of a tuple's elements; a representation rung extends `Flatten`, and a new site that chooses a value's representation outside the sites that `representation-design/` names is a defect. Limits: three lines keep PARAMETERS at a one-value position, `OverloadSet.getSignature` (`OverloadSet.java:687`, `:749`; read in the code, no run shows it) and `CodeGen.forVarRef`'s imported variable (`CodeGen.java:8408`, R-1556); the dispatch method's parameters keep PARAMETERS per joined type among several parameters (`OverloadSet.java:957`, `:969`; read in the code, no run shows it); and three older kinds of site decide the lone tuple parameter's spread by their own tests of the syntax tree and ask `Flatten` nothing: the callee's binding (`CodeGen.addParams`, `CodeGen.java:4353`) and its count (`generateFunctionalBody`, `:4214-4219`), the dispatch method's arm conditions (`OverloadSet.java:1557`, `:1569`), and the call's spread of a tuple-typed argument (`evalArg`, `CodeGen.java:9435`, reached from `forOpExpr`'s test at `:7065-7067`). Evidence: the byte oracle across the base build of `2350a5d511` and the rung's `dd28658a3a`, 243 jars and wrapper classes, 25,548 classes compared, 0 differing (F-570, the byte oracle across two builds), and `tests/DispatchArgumentShape.fss` (A13, A14, A15, the team's pair `h`) under walk and compiled on the one library. Detail: `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "1. What changed and why" and "3. The byte oracle"; the older sites, its `SKEPTIC.md`, "The drift check".

Now:

- F-561 **Tuple spreading is one run-time function, `runtimeSystem/Flatten`, and every descriptor call of the code generator names its position's role.** The function (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Flatten.java:14`: `tupleElements`, `spread`, `tupleParameter`, `spreadParameter`, `parameterCount`, `isTupleName`) reads internal names and descriptors only and depends on no class of the checker or of `nodes`, so the class loader runs it; `NamingCzar.jvmTypeDesc`'s `forTupleType` and the splice variant of `jvmSignatureFor`, `CodeGen.tupleElementsMethods`, `CodeGen.pushTupleElements`, the factory's count, `OverloadSet.generateCall`'s count and `Instantiater.visitMethod` call it, and the loader's flag for flattening inside arrows and the closure field's second form are gone. The roles are `Flatten.Role`'s values, each a form (descriptor or class name, a tuple spread or boxed, a special type as its interface): PARAMETERS spreads a declaration's one tuple parameter; ELEMENT, RESULT, LOCAL and FIELD are descriptors with a tuple boxed; CAST_TARGET and CLASS class names; INTERFACE an interface position; METHOD an arrow's method descriptor, `jvmMethodDesc` folded into it (its answers at a non-arrow, which no caller passes, now throw). No call line of `jvmTypeDesc` in `CodeGen`, `OverloadSet`, `VarCodeGen` and `FortressMethodAdapter` passes a flag. The choice a later worker would get wrong: a new position takes a role, never a flag or a second traversal of a tuple's elements; a representation rung extends `Flatten`, and a new site that chooses a value's representation outside the sites that `representation-design/` names is a defect. Limits: one line keeps PARAMETERS at a one-value position, the static `OverloadSet.getSignature` over an intersection (`OverloadSet.java:760`), which no program reaches with a defect; the instance `getSignature` takes RESULT (`:698`), and `CodeGen.forVarRef`'s imported variable FIELD (`CodeGen.java:8383`). The dispatch method's parameters keep PARAMETERS per joined type among several parameters (`OverloadSet.java:968`, `:980`): a trait's dispatch so written, `put(FZZ32, FZZ32, Any)`, reads its local 1 as the whole pair, and no call reaches it (read in the class file). The callee's binding (`CodeGen.addParams`), the call's spread of a tuple-typed argument (`evalArg`) and the dispatch's tuple arm (`OverloadSet.generateCall`) ask the PARAMETERS role through `NamingCzar.spreadsTuple` (`compiler/NamingCzar.java:1597`); the dispatch's element arm (`OverloadSet.java:1586`), which also takes a lone `()` or varargs parameter, and `forOpExpr`'s routing of one operand (`CodeGen.java:7040-7042`) keep their own test of a lone tuple-shaped type, since moving either changes a `()` or varargs parameter's dispatch. Evidence: the byte oracle across the base build of `2350a5d511` and the rung's `dd28658a3a`, 243 jars and wrapper classes, 25,548 classes compared, 0 differing (F-570, the byte oracle across two builds), and `tests/DispatchArgumentShape.fss` (A13, A14, A15, the team's pair `h`) under walk and compiled on the one library. Detail: `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "1. What changed and why" and "3. The byte oracle"; the older sites, its `SKEPTIC.md`, "The drift check"; the sites moved onto the role, `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why", step 4, and the one-value positions, its "6".

History blocks of the range:

- Written by the gather: 2026-12-20 10:37Z · rewritten · from `explorations/compile-ladder/rung-compiled-overload-tag-once/record.md`, "FACTS" · by climb batch 42c gather: rung K2: the pawn decided once; F-556, F-557, F-558 and F-561 in the words of the rung record, Sentences made false (cites [S82])

Report sections that the entry cites: [S88] `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "1. What changed and why"; [S89] `SKEPTIC.md`, "The drift check"; [S84] `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why".

## F-562, changed

- Size: at the base 2622 characters; at the landing 2694 characters; now 2694 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-562 **The compiled checker refuses a generic call whose overloaded function value argument fits the parameter at more than one instance, unless the call writes its static arguments.** Compiled path, both libraries. Where an argument's type is an intersection of arrow types (an overloaded function's reference), at a parameter whose type mentions a static parameter other than as its whole type, as `f: T -> U`, or as an element of a tuple argument at a tuple parameter of its size, the call's inference infers the static arguments once for each choice of one arrow, by subtyping and with coercion (`Functionals.ambiguousInstances`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:380-443`, asked by both inference paths); more than one distinct instance is the overloading error `AmbiguousInstanceError` (`ProjectFortress/src/com/sun/fortress/exceptions/ApplicationError.scala:190-208`), which refuses the call where the declaration is the call's most specific (`resolved`, `Functionals.scala:1404-1411`), nested domains included (`nn(x: Shape)` beside `nn(x: Circle)`, which `Formula.reduce` alone would give one branch) and also where only the attempt with coercion, as through a numeral's, finds the instances (`Functionals.scala:1331-1340`): '... fits the call's arguments at more than one instance, [\String, ZZ32\] and [\ZZ32, ZZ32\], and no rule chooses one: nothing static fixes its static arguments, and the call writes them.' Written static arguments, `app2[\String, ZZ32\](hh)`, or an expected type that leaves one instance, compile; at a parameter whose whole type is the static parameter, as `x: T`, the value fixes it whole. The choice a later worker would get wrong: a refusal at a call's inference is asked in both inference paths, by subtyping and with coercion, since the attempt with coercion solves the constraint by the same first branch of an `Or`. Not reached: a program's own generic coercion from an arrow type (`CoercionOracle`'s `inferStaticParams`, `scala_src/typechecker/CoercionOracle.scala:156`, `:243`, `:353`), which no library declares, and past 64 choices of arrows a search one value at a time (`Functionals.scala:433-435`); each read in the code, no run shows it. Walk checks no static types (P-12). It builds P-181, the order of declarations deciding no call. Test: `compiler_tests/XXXOverloadedFnValueGenericArrow.test`, six refusals. Detail: `compile-ladder/rung-checker-function-value-generic-arrow/REPORT.md`, sections 1 to 3; the report of the attempt with coercion, its `SKEPTIC.md`, "3. The diff, against the section and the decisions".

Now:

- F-562 **The compiled checker refuses a generic call whose overloaded function value argument fits the parameter at more than one instance, unless the call writes its static arguments.** Compiled path, both libraries. Where an argument's type is an intersection of arrow types (an overloaded function's reference), at a parameter whose type mentions a static parameter other than as its whole type, as `f: T -> U`, or as an element of a tuple argument at a tuple parameter of its size, the call's inference infers the static arguments once for each choice of one arrow, by subtyping and with coercion (`Functionals.ambiguousInstances`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:380-443`, asked by both inference paths); more than one distinct instance is the overloading error `AmbiguousInstanceError` (`ProjectFortress/src/com/sun/fortress/exceptions/ApplicationError.scala:190-208`), which refuses the call where the declaration is the call's most specific (`resolved`, `Functionals.scala:1410-1417`), nested domains included (`nn(x: Shape)` beside `nn(x: Circle)`, which `Formula.reduce` alone would give one branch) and also where only the attempt with coercion, as through a numeral's, finds the instances (`Functionals.scala:1337-1346`): '... fits the call's arguments at more than one instance, [\String, ZZ32\] and [\ZZ32, ZZ32\], and no rule chooses one: nothing static fixes its static arguments, and the call must write them.' (`exceptions/ApplicationError.scala:206`, `AmbiguousInstanceError`) Written static arguments, `app2[\String, ZZ32\](hh)`, or an expected type that leaves one instance, compile; at a parameter whose whole type is the static parameter, as `x: T`, the value fixes it whole. The choice a later worker would get wrong: a refusal at a call's inference is asked in both inference paths, by subtyping and with coercion, since the attempt with coercion solves the constraint by the same first branch of an `Or`. Not reached: a program's own generic coercion from an arrow type (`CoercionOracle`'s `inferStaticParams`, `scala_src/typechecker/CoercionOracle.scala:156`, `:243`, `:353`), which no library declares, and past 64 choices of arrows a search one value at a time (`Functionals.scala:433-435`); each read in the code, no run shows it. Walk checks no static types (P-12). It builds P-181, the order of declarations deciding no call. Test: `compiler_tests/XXXOverloadedFnValueGenericArrow.test`, six refusals. Detail: `compile-ladder/rung-checker-function-value-generic-arrow/REPORT.md`, sections 1 to 3; the report of the attempt with coercion, its `SKEPTIC.md`, "3. The diff, against the section and the decisions".

History blocks of the range:

- Written by the gather: 2026-12-20 10:42Z · rewritten · from `explorations/compile-ladder/rung-checker-dotted-tie-refused/record.md`, "FACTS.md" · by climb batch 42c gather: rung Q2: no tie among dotted declarations; the dotted comparison as one tuple; F-562 quotes the respelled words (cites [S90])
- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: scala_src/typechecker/impls/Functionals.scala, rung Q2's hunk at :1216

Report sections that the entry cites: [S91] `SKEPTIC.md`, "3. The diff, against the section and the decisions".

## F-563, changed

- Size: at the base 2752 characters; at the landing 3259 characters; now 3259 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-563 **Both paths refuse a getter, setter or field beside a dotted method of its name among the members that a trait, object or object expression provides, its own and those it inherits.** The disambiguator, which both paths run, gives 'Getter/setter declarations should not be overloaded with method declarations.': `partitionDecls` for one body (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:961-997`), `checkAccessorsBesideInherited` across the hierarchy (`:1011-1046`, called at `:163`, `:251`, `:340`), an own one beside an inherited one reported at the own declaration's name, and two inherited ones at the declaration's name, over what a type provides (`scala_src/useful/STypesUtil.scala:2311-2342`, `exprProvidedMembers`): each supertrait's own members and what its own supertraits provide, less each that an own declaration of its name and number of parameters keeps from being inherited (the definition of "inherits" at `Specification/basic/traits.tex:584-591`). So an own `x()` beside an inherited getter `x`, or a field beside an inherited `x()`, loads and runs the object's declaration for `O.x` and `O.x()` (whether such a redeclaration breaks "Getter names may not overlap ordinary method names", `traits.tex:555`, the curator's to decide, R-1513), and so does a settable field beside an inherited one-parameter method of another type, since name binding has no type analyzer and compares parameter lists by length (R-1557). A redeclaration in one trait does not hide the member along another line of the extends clause: `object Square extends { Named, Shape }`, `Shape` redeclaring `Object`'s getter `asString` as a method, is refused on both paths (the judge's ruling, `compile-ladder/rung-checker-getter-beside-method/JUDGE.md`). The library redeclares `Object`'s getters as methods 215 times (`Library/FortressAst.fss` 203 of them, from `:23`), which the reading by what a type provides accepts and a reading over every member of every supertrait refuses. What a type provides is read in four places: at name binding by the count of parameters, here; exactly, by the checker's `STypesUtil.providedAndOverridden` (`STypesUtil.scala:1926`); by the code generator's `allMethodsNotReplaced` (`:2021`); and by walk's `Constructor.checkOverrides` (`interpreter/evaluator/values/Constructor.java:755-775`); so a change of one reading leaves the other three as they are. Tests: `tests/GetterInheritedBesideMethodPQ`, `GetterInheritedBesideMethodQP`, `GetterInheritedBesideOwnMethod`, each refused at load under walk and by `fortress compile` under either library; `compiler_tests/TypecaseBinderMethodCall.fss`. Detail: `compile-ladder/rung-checker-getter-beside-method/REPORT.md`, sections 1 and 2.

Now:

- F-563 **Both paths refuse a getter, setter or field beside a dotted method of its name among the members that a trait, object or object expression provides, its own and those it inherits.** The disambiguator, which both paths run, gives 'Getter/setter declarations should not be overloaded with method declarations.': `partitionDecls` for one body (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:981`), `checkAccessorsBesideInherited` across the hierarchy (`:1033`, called at `:164`, `:254`, `:345`), an own one beside an inherited one reported at the own declaration's name, and two inherited ones at the declaration's name, over what a type provides (`scala_src/useful/STypesUtil.scala:2382`, `exprProvidedMembers`): each supertrait's own members and what its own supertraits provide, less each that an own declaration of its name keeps from being inherited, its parameter types compared where name binding knows them (written, no varargs or keyword, naming traits, objects and static parameters, at the instance that the extends clause names), else their number (`STypesUtil.keepsOut`, `:2374`) (the definition of "inherits" at `Specification/basic/traits.tex:584-591`). So an own `x()` beside an inherited getter `x`, or a field beside an inherited `x()`, loads and runs the object's declaration for `O.x` and `O.x()` (whether such a redeclaration breaks "Getter names may not overlap ordinary method names", `traits.tex:555`, the curator's to decide, R-1513), and a settable field beside an inherited one-parameter method of another known type is refused (`tests/SettableFieldBesideInheritedMethodRefused`); a hidden field counts as a getter here, though it declares none (R-1589). A redeclaration in one trait does not hide the member along another line of the extends clause: `object Square extends { Named, Shape }`, `Shape` redeclaring `Object`'s getter `asString` as a method, is refused on both paths (the judge's ruling, `compile-ladder/rung-checker-getter-beside-method/JUDGE.md`). The library redeclares `Object`'s getters as methods 215 times (`Library/FortressAst.fss` 203 of them, from `:23`), which the reading by what a type provides accepts and a reading over every member of every supertrait refuses. What a type provides is read in five places: at name binding by the parameter types that it knows, else their count, here; exactly, by the checker's `STypesUtil.providedAndOverridden` (`STypesUtil.scala:1944`); by the code generator's `allMethodsNotReplaced` (`:2039`); and by walk's `Constructor.checkOverrides` (`interpreter/evaluator/values/Constructor.java`) and `OverloadedFunction.FunctionalMethodMeets.providedBy`; so a change of one reading leaves the others as they are, and one function for all five would change what some answer (`compile-ladder/rung-checker-names-dotted-functional/REPORT.md`, section 5). Tests: `tests/SettableFieldBesideInheritedMethodRefused`, `tests/GetterInheritedBesideMethodPQ`, `GetterInheritedBesideMethodQP`, `GetterInheritedBesideOwnMethod`, each refused at load under walk and by `fortress compile` under either library; `compiler_tests/TypecaseBinderMethodCall.fss`. Detail: `compile-ladder/rung-checker-getter-beside-method/REPORT.md`, sections 1 and 2.

History blocks of the range:

- Written by the gather: 2026-12-20 10:45Z · rewritten · from `explorations/compile-ladder/rung-checker-names-dotted-functional/record.md`, "For FACTS" · by climb batch 42c gather: rung G2: names refused by name binding on both paths, as landed with the skeptic fix 773fc7a553; F-563 in the words of the rung record (cites [S92])

## F-564, changed

- Size: at the base 3064 characters; at the landing 3064 characters; now 3064 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-564 **Walk's choice at a call reads a varargs declaration at its expansion, one tuple parameter as its elements, and two dotted methods without static parameters by their receivers.** Of the declarations that apply to a call without coercion, walk's `OverloadedFunction.moreSpecificDeclaration` compares the domains that `atCall` reads at the call (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:3517-3566`): a varargs parameter at its expansion to the call's arguments, one tuple parameter as its elements, and two plain dotted methods as their receiver, the type that declares each, beside their parameter type taken as one tuple (`plainDottedMethod`; `Overload.MethodOverload.withReceiver`, `Overload.java:43-52`); of declarations that apply only with coercion, `coercedMoreSpecific` reads two such dotted methods' receivers first (`OverloadedFunction.java:3205-3221`). A numeral's own coercion reaches a declaration of one pair parameter element by element, as it reaches one of two parameters (`belowByNumerals`, `:2996-3044`), where each element that the pair type does not take as it is is a numeral or such a tuple, so a value beside the numerals does not convert to reach it (`numeralsAlone`, `:3622-3633`). So `f(n)` runs `f(x: ZZ32)` beside `f(xs: Object...)`, `f(1, 2)` runs `f(p: (NN32, NN32))` beside `f(a: Any, b: Any)` but `wideFirst(z, 1)` for `z: ZZ32` runs `(Any, Any)` beside `(ZZ64, NN32)`, and `x.m(n, n)` at `x: U` runs `U`'s `m(xs: ZZ32...)` beside the inherited `T.m(x: ZZ32, y: ZZ32)`, also where the arguments convert, whether walk analyses the program or loads it from its cache. Limits: generic dotted methods are compared without receivers (R-1271); numerals do not reach a varargs expansion at two or more arguments (R-1509); a generic declaration of one parameter beside a varargs one still runs at the varargs' calls (R-1505); two numerals do not reach a pair or two parameters beside one parameter of type `Any` (R-1558); the compiled checker refuses the dotted call `x.m(n, n)` above as ambiguous (R-1553). The choice a later worker would get wrong: a dotted method read as its receiver followed by each parameter cannot be compared with one of another count that takes the call's arguments as one tuple, as `Map.member(x: Key)` at `member(k, 0)` beside `member(x: Key, v: Val)` (`tests/QuickCheckTest.fss`, at `Library/QuickCheck.fss:1082`); read the receiver beside the parameter type as one tuple, as the load check's `methodPairValid` does. It builds P-46's exception for a numeral's own conversion, and P-181, the order of declarations deciding no call. Tests: `tests/VarargsExpansionDispatch.fss` (the promoted `XXXVarargsBesidePlainWalk`), `tests/NumeralMostSpecificWalk.fss` (`onePair`, `wideFirst`), `tests/DottedVarargsMethodChoiceWalk.fss`, `tests/QuickCheckTest.fss`. Detail: `compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md`, "1. What changed and why" and "5. Decisions"; the tuple's other elements, its `SKEPTIC.md`, "Fixes, corrections and their commits".

Now:

- F-564 **Walk's choice at a call reads a varargs declaration at its expansion, one tuple parameter as its elements, and two dotted methods without static parameters by their receivers.** Of the declarations that apply to a call without coercion, walk's `OverloadedFunction.moreSpecificDeclaration` compares the domains that `atCall` reads at the call (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:3744-3800`): a varargs parameter at its expansion to the call's arguments, one tuple parameter as its elements, and two plain dotted methods as their receiver, the type that declares each, beside their parameter type taken as one tuple (`plainDottedMethod`; `Overload.MethodOverload.withReceiver`, `Overload.java:43-52`); of declarations that apply only with coercion, `coercedMoreSpecific` reads two such dotted methods' receivers first (`OverloadedFunction.java:3428-3448`). A numeral's own coercion reaches a declaration of one pair parameter element by element, as it reaches one of two parameters (`belowByNumerals`, `:3215-3263`), where each element that the pair type does not take as it is is a numeral or such a tuple, so a value beside the numerals does not convert to reach it (`numeralsAlone`, `:3856-3867`). So `f(n)` runs `f(x: ZZ32)` beside `f(xs: Object...)`, `f(1, 2)` runs `f(p: (NN32, NN32))` beside `f(a: Any, b: Any)` but `wideFirst(z, 1)` for `z: ZZ32` runs `(Any, Any)` beside `(ZZ64, NN32)`, and `x.m(n, n)` at `x: U` runs `U`'s `m(xs: ZZ32...)` beside the inherited `T.m(x: ZZ32, y: ZZ32)`, also where the arguments convert, whether walk analyses the program or loads it from its cache. Limits: generic dotted methods are compared without receivers (R-1271); numerals do not reach a varargs expansion at two or more arguments (R-1509); a generic declaration of one parameter beside a varargs one still runs at the varargs' calls (R-1505); two numerals do not reach a pair or two parameters beside one parameter of type `Any` (R-1558); the compiled checker refuses the dotted call `x.m(n, n)` above as ambiguous (R-1553). The choice a later worker would get wrong: a dotted method read as its receiver followed by each parameter cannot be compared with one of another count that takes the call's arguments as one tuple, as `Map.member(x: Key)` at `member(k, 0)` beside `member(x: Key, v: Val)` (`tests/QuickCheckTest.fss`, at `Library/QuickCheck.fss:1082`); read the receiver beside the parameter type as one tuple, as the load check's `methodPairValid` does. It builds P-46's exception for a numeral's own conversion, and P-181, the order of declarations deciding no call. Tests: `tests/VarargsExpansionDispatch.fss` (the promoted `XXXVarargsBesidePlainWalk`), `tests/NumeralMostSpecificWalk.fss` (`onePair`, `wideFirst`), `tests/DottedVarargsMethodChoiceWalk.fss`, `tests/QuickCheckTest.fss`. Detail: `compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md`, "1. What changed and why" and "5. Decisions"; the tuple's other elements, its `SKEPTIC.md`, "Fixes, corrections and their commits".

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: interpreter/evaluator/values/OverloadedFunction.java, rungs W3's and G2's hunks

Report sections that the entry cites: [S93] `compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md`, "1. What changed and why"; [S94] `SKEPTIC.md`, "Fixes, corrections and their commits".

## F-567, changed

- Size: at the base 2288 characters; at the landing 2288 characters; now 2288 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-567 **The one library spells the comparisons' meet `SQCAP`, and the team's `ComparisonTest1` compiles and links on it, its run failing at the comparisons' `asExprString` and `asDebugString`.** On both paths `LessThan SQCAP GreaterThan` is `Unordered` and `LessThan SQCAP EqualTo` is `LessThan` (`Library/FortressLibrary.fss:145-218`, `Library/RangeInternals.fss`), the comparisons' eight declarations joining the `Maybe` types' in one overload set of `SQCAP` (`Library/FortressLibrary.fss:1890-1998`); `SYMMETRIC_PARTIAL` names nothing in the tree outside `explorations/`, so a program that writes it is refused on both paths. `SQCAP` has a precedence where `SYMMETRIC_PARTIAL` had none (`ProjectFortress/src/com/sun/fortress/parser/Literal.rats:286`; `parser_util/precedence_resolver/Operators.java:176`, `:2127`, `:2339`), and every renamed use is fully parenthesized, so each parses as before. The team's `one_library_tests/ComparisonTest1.fss` links under the one library (`one_library_tests/ComparisonTest1OneLibrary.test`) and `library_tests/Comparison.test` runs `ComparisonTest2` alone; its run fails the asserts at `:28`, at `LessThan.asExprString` (R-1559), and at `:33-36`, at `asDebugString`'s form (R-363); its other 56 asserts pass on both paths. Limits: the run's two causes are open, the second the curator's to decide (R-363); the lazy meet, `a SQCAP (fn (): Comparison => b)` or `a SQCAP: b`, is refused compiled under the one library, its api declaring no `opr SQCAP(self, other:()->Comparison)` that its component declares (R-1561); compiled against the one library an extent range's `CMP` dies at class load (R-1562), so the extent ranges' meets run only under walk; the compiled values of the 16 `SQCAP` asserts were seen in a probe copy, not in a gated run. So `run` is added to `one_library_tests/ComparisonTest1OneLibrary.test` only once R-1559 and R-363 are settled. It builds P-189, the meet's name `SQCAP`. Evidence: `tests/ComparisonSqcapWalk.fss` (R-1473's promoted expected failure), under walk and compiled on the one library by step 7; `one_library_tests/ComparisonTest1OneLibrary.test`. Detail: `compile-ladder/rung-library-sqcap-rename/REPORT.md`, "What changed and why" and "ComparisonTest1 on the one library: the attempts, the form, the verdict".

Now:

- F-567 **The one library spells the comparisons' meet `SQCAP`, and the team's `ComparisonTest1` compiles and links on it, its run failing at the comparisons' `asExprString` and `asDebugString`.** On both paths `LessThan SQCAP GreaterThan` is `Unordered` and `LessThan SQCAP EqualTo` is `LessThan` (`Library/FortressLibrary.fss:145-218`, `Library/RangeInternals.fss`), the comparisons' eight declarations joining the `Maybe` types' in one overload set of `SQCAP` (`Library/FortressLibrary.fss:1982-2090`); `SYMMETRIC_PARTIAL` names nothing in the tree outside `explorations/`, so a program that writes it is refused on both paths. `SQCAP` has a precedence where `SYMMETRIC_PARTIAL` had none (`ProjectFortress/src/com/sun/fortress/parser/Literal.rats:286`; `parser_util/precedence_resolver/Operators.java:176`, `:2127`, `:2339`), and every renamed use is fully parenthesized, so each parses as before. The team's `one_library_tests/ComparisonTest1.fss` links under the one library (`one_library_tests/ComparisonTest1OneLibrary.test`) and `library_tests/Comparison.test` runs `ComparisonTest2` alone; its run fails the asserts at `:28`, at `LessThan.asExprString` (R-1559), and at `:33-36`, at `asDebugString`'s form (R-363); its other 56 asserts pass on both paths. Limits: the run's two causes are open, the second the curator's to decide (R-363); the lazy meet, `a SQCAP (fn (): Comparison => b)` or `a SQCAP: b`, is refused compiled under the one library, its api declaring no `opr SQCAP(self, other:()->Comparison)` that its component declares (R-1561); compiled against the one library an extent range's `CMP` dies at class load (R-1562), so the extent ranges' meets run only under walk; the compiled values of the 16 `SQCAP` asserts were seen in a probe copy, not in a gated run. So `run` is added to `one_library_tests/ComparisonTest1OneLibrary.test` only once R-1559 and R-363 are settled. It builds P-189, the meet's name `SQCAP`. Evidence: `tests/ComparisonSqcapWalk.fss` (R-1473's promoted expected failure), under walk and compiled on the one library by step 7; `one_library_tests/ComparisonTest1OneLibrary.test`. Detail: `compile-ladder/rung-library-sqcap-rename/REPORT.md`, "What changed and why" and "ComparisonTest1 on the one library: the attempts, the form, the verdict".

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: Library/FortressLibrary.fss, rung I's hunks

Report sections that the entry cites: [S95] `compile-ladder/rung-library-sqcap-rename/REPORT.md`, "What changed and why".

## F-569, changed

- Size: at the base 2366 characters; at the landing 2366 characters; now 2366 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-569 **The specification's saturating operators ⊞, ⊟, ⊡ and ⊠ are declared in the one library, and the compiler's prelude spells the wrapping and saturating operators as the specification does.** On `ZZ32`, `ZZ64`, `NN32` and `NN64` the binary `BOXPLUS`, `BOXMINUS`, `BOXDOT` and `BOXTIMES` and prefix `BOXMINUS` saturate at the type's bounds, each abstract on `Integral` and bound beside its wrapping sibling by `builtinPrimitive` to its type's saturating helper of `nativeHelpers/`, the helper that the prelude binds (`Library/FortressLibrary.fsi:478-491`, `:551-563`, `:625-637`, `:702-714`, `:773-785`; `Library/FortressLibrary.fss:771-784`, `:905-930`, `:1027-1052`, `:1145-1170`, `:1265-1290`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:150-162`, `.fss:310-335`); on `ZZ` each is the plain operation. F-32 gives the one library's count of bindings that name a helper. The prelude's box spellings saturate and its dot spellings wrap, `BOXTIMES` and `DOTTIMES` in place of `BOXCROSS` and `DOTCROSS`, over helpers it already named (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:586-598`, `:671-683`, `:765-777`, `:831-843`), and the compiled tests of these operators (89 lines in nine programs) are respelled to the meaning that each asserts, so each means the same under either library. The unsigned saturating products' helpers decide saturation as their overflowing siblings decide overflow: `NN64`'s by 0 is 0 (`nativeHelpers/simpleUnsignedLongArith.java:150`) and `NN32`'s saturates wherever the product leaves 32 bits, also where it reaches 2^63 (`simpleUnsignedIntArith.java:138`, read in the code), on walk, compiled on the one library and under the prelude. No unary ⊞ or ∔ (R-429). Under walk, an operator that the one library declares at top level, as `BOXTIMES`, passed for an `opr` parameter, finds no matching overload (R-1519). It builds P-73, the specification's dotted and boxed operators, and P-38, the defect of a piece that moves into the one library fixed in the prelude. Gated by `tests/SaturatingOperatorsWalk.fss` (walk, and step 7 under the one library), `compiler_tests/BoxDotSpellingsRungW` and `library_tests/Integer.test` under the prelude. Detail: `compile-ladder/rung-library-saturating-operators/REPORT.md`, sections 1, 2 and 7; the unsigned products' helpers, its `SKEPTIC.md`, "Fixes", upheld by its `JUDGE.md`.

Now:

- F-569 **The specification's saturating operators ⊞, ⊟, ⊡ and ⊠ are declared in the one library, and the compiler's prelude spells the wrapping and saturating operators as the specification does.** On `ZZ32`, `ZZ64`, `NN32` and `NN64` the binary `BOXPLUS`, `BOXMINUS`, `BOXDOT` and `BOXTIMES` and prefix `BOXMINUS` saturate at the type's bounds, each abstract on `Integral` and bound beside its wrapping sibling by `builtinPrimitive` to its type's saturating helper of `nativeHelpers/`, the helper that the prelude binds (`Library/FortressLibrary.fsi:486-499`, `:567-579`, `:653-665`, `:742-754`, `:825-837`; `Library/FortressLibrary.fss:787-800`, `:949-974`, `:1087-1112`, `:1217-1242`, `:1353-1378`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:158-170`, `.fss:310-335`); on `ZZ` each is the plain operation. F-32 gives the one library's count of bindings that name a helper. The prelude's box spellings saturate and its dot spellings wrap, `BOXTIMES` and `DOTTIMES` in place of `BOXCROSS` and `DOTCROSS`, over helpers it already named (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:586-598`, `:671-683`, `:765-777`, `:831-843`), and the compiled tests of these operators (89 lines in nine programs) are respelled to the meaning that each asserts, so each means the same under either library. The unsigned saturating products' helpers decide saturation as their overflowing siblings decide overflow: `NN64`'s by 0 is 0 (`nativeHelpers/simpleUnsignedLongArith.java:150`) and `NN32`'s saturates wherever the product leaves 32 bits, also where it reaches 2^63 (`simpleUnsignedIntArith.java:138`, read in the code), on walk, compiled on the one library and under the prelude. No unary ⊞ or ∔ (R-429). Under walk, an operator that the one library declares at top level, as `BOXTIMES`, passed for an `opr` parameter, finds no matching overload (R-1519). It builds P-73, the specification's dotted and boxed operators, and P-38, the defect of a piece that moves into the one library fixed in the prelude. Gated by `tests/SaturatingOperatorsWalk.fss` (walk, and step 7 under the one library), `compiler_tests/BoxDotSpellingsRungW` and `library_tests/Integer.test` under the prelude. Detail: `compile-ladder/rung-library-saturating-operators/REPORT.md`, sections 1, 2 and 7; the unsigned products' helpers, its `SKEPTIC.md`, "Fixes", upheld by its `JUDGE.md`.

History blocks of the range:

- Written by the gather: 2026-12-20 10:55Z · rewritten · by climb batch 42c gather: citations re-mapped to the merged tree; hunks read in git diff -U0 47ec9dd496 HEAD: Library/FortressLibrary.fsi and .fss and LibraryBuiltin/FortressBuiltin.fsi, rung I's hunks

Report sections that the entry cites: [S62] `SKEPTIC.md`, "Fixes".

## F-570, changed

- Size: at the base 2075 characters; at the landing 2594 characters; now 2594 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-570 **A comparison of the class files of two builds of the compiler, entry by entry, each build compiling cold its own tree, is the byte oracle that a behaviour-preserving change of the compiler changed no class.** The oracle compares the same jar entries before and after, for the cold compiles, the native wrappers and the classes that the class loader stamps at run time, and compares jars by entry, as F-354 gives. Before the code generator's orders were fixed (R-996), the prelude's jars of two builds of different code differed in 32 of 590 classes. Since then, two builds of different code, the base build of `2350a5d511` and rung K1's consolidation at `dd28658a3a`, each compiling cold its own tree's sources, gave the same class files in 243 jars and wrapper classes: the prelude's 476 classes, the one library's 2,196, the CC64 programs' and the three quick checks' own 800, their native wrappers, and the 10,972 classes that the five programs' runs stamped. A consolidation is checked by that comparison. Limits: a component of the library compiled from another tree than `FORTRESS_HOME` finds its api in `FORTRESS_HOME`'s copy, so the base build's code, compiling the K1 worktree's prelude and one library, byte-identical to its own, gave 31 of 243 jars otherwise than compiling its own; the two classes read, `List$minSize` and `CompilerLibrary$NN32_MAX`, each write a numeral at a built-in number type through a numeral coercion place (`getstatic List."\=numeral\%coercion\%0"` in place of `ldc 44` and `FZZ32.make`); the cause was not looked for, and no user's program compiles the library so. The choice a later worker would get wrong: each side of a byte oracle compiles its own tree's library, `FORTRESS_HOME` and the sources one tree. Evidence: measured once each. Detail: `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "3. The byte oracle", and its `SKEPTIC.md`, "The byte oracle"; the 32 of 590, `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler".

Now:

- F-570 **A comparison of the class files of two builds of the compiler, entry by entry, each build compiling cold its own tree, is the byte oracle that a behaviour-preserving change of the compiler changed no class.** The oracle compares the same jar entries before and after, for the cold compiles, the native wrappers and the classes that the class loader stamps at run time, and compares jars by entry, as F-354 gives. Before the code generator's orders were fixed (R-996), the prelude's jars of two builds of different code differed in 32 of 590 classes. Since then, two builds of different code, the base build of `2350a5d511` and rung K1's consolidation at `dd28658a3a`, each compiling cold its own tree's sources, gave the same class files in 243 jars and wrapper classes: the prelude's 476 classes, the one library's 2,196, the CC64 programs' and the three quick checks' own 800, their native wrappers, and the 10,972 classes that the five programs' runs stamped. A consolidation is checked by that comparison. Limits: its five programs emit no access of a local through the transaction route and no cell of a task's class (a count of the emitted cell accesses at `1e434fcd8a`: `inATransaction` and `getCurrentTransaction` 1,239 calls each); the gate's atomic programs emit both, and a change to cells compares their jars too, as rung K4's did (`TOTAL jars 26, entries 261, classes 256, jars differing 0`; `compile-ladder/rung-compiled-cell-access-emitter/REPORT.md`, "What the oracle's corpus emits, and the atomic programs beside it"). A component of the library compiled from another tree than `FORTRESS_HOME` finds its api in `FORTRESS_HOME`'s copy, so the base build's code, compiling the K1 worktree's prelude and one library, byte-identical to its own, gave 31 of 243 jars otherwise than compiling its own; the two classes read, `List$minSize` and `CompilerLibrary$NN32_MAX`, each write a numeral at a built-in number type through a numeral coercion place (`getstatic List."\=numeral\%coercion\%0"` in place of `ldc 44` and `FZZ32.make`); the cause was not looked for, and no user's program compiles the library so. The choice a later worker would get wrong: each side of a byte oracle compiles its own tree's library, `FORTRESS_HOME` and the sources one tree. Evidence: measured once each. Detail: `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "3. The byte oracle", and its `SKEPTIC.md`, "The byte oracle"; the 32 of 590, `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler".

History blocks of the range:

- Written by the gather: 2026-12-20 10:39Z · rewritten · from `explorations/compile-ladder/rung-compiled-cell-access-emitter/record.md`, "FACTS" · by climb batch 42c gather: rung K4: one cell-access emitter; F-354 and F-570 take the limits the rung record hands over, F-354 its VarCodeGen citation repointed from :627 to :578 (the skeptic item for the gather) (cites [S21])

Report sections that the entry cites: [S96] `compile-ladder/rung-compiled-cell-access-emitter/REPORT.md`, "What the oracle's corpus emits, and the atomic programs beside it"; [S97] `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "3. The byte oracle"; [S98] `SKEPTIC.md`, "The byte oracle"; [S99] `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler".

## F-571, added

- Size: at the base none; at the landing 2494 characters; now 2494 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-571 **The 8- and 16-bit integer types `ZZ8`, `ZZ16`, `NN8` and `NN16` are value objects of `FortressBuiltin`, declared as `NN32` is, on walk and on the compiled path under the one library.** Each extends `AnyIntegral` and `Integral` at itself (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi`, the four objects), and each value is an int within its type's range, sign-extended for `ZZ8` and `ZZ16` and zero-extended for `NN8` and `NN16`, in walk's `FSmallInteger` classes and the compiled payload classes `compiler/runtimeValues/FZZ8.java`, `FZZ16.java`, `FNN8.java` and `FNN16.java`. Each operation is a `builtinPrimitive` binding of a helper of `nativeHelpers/simpleByteArith`, `simpleShortArith`, `simpleUnsignedByteArith` or `simpleUnsignedShortArith` (over `SmallIntegers`), or of `ZZ32`'s `simpleIntArith` for `=`, `<`, `BITAND`, `BITOR` and `BITXOR`; it raises `IntegerOverflow` past the range, beside the wrapping and saturating forms. The checked getters run among the nine integer types, with `bitsAs…` at each width, and a numeral out of a type's range is refused. Each wider integer type, `ZZ` and `QQ` coerces from each narrower new type, 23 coercions, so a call over two of them runs at the narrowest type into which both coerce (`ZZ8 + NN8` at `ZZ16`); no coercion carries them into `RR32` or `RR64`, which `x.asRR64` writes (R-1565, waiting on review-queue items 21 and 281). Limits: no `narrow`, `widen`, `signed`, `unsigned`, `big` or `partitionL` on them (review-queue item 677); `array1`, `array2` and the vector norm give no `Vector` at them, but a plain array; the compiler's prelude declares none. Compiled against the one library a numeral left of an integer operator converts into the right operand's type, so `300 + c` for `c: NN8` raises `IntegerOverflow` where walk gives the `ZZ32` 500 (R-1566, a defect of the base that the four types reach). Walk's dispatch cache keys a numeral by its fit to the four as well (`interpreter/evaluator/values/Numerals.java`, `smallRangeKey`). Test: `tests/SmallIntegerTypes.fss`, on both paths; the families `IntegerConversionsWalk`, `SaturatingOperatorsWalk`, `WrapOperatorsRungD`, `NumeralDispatchCacheWalk`, `NumberTypeAsValueSmallRefusedWalk`, `NumeralOutOfRangeSmallIntegers` and `NumeralCoercionBodyWalk`. Detail: `compile-ladder/rung-library-small-integer-types/REPORT.md`, "1. What changed and why"; the helpers' trims and `FZZ`'s conversions as landed, `compile-ladder/rung-library-small-integer-types/SKEPTIC.md`.

History blocks of the range:

- Written by the gather: 2026-12-20 10:32Z · added · from `explorations/compile-ladder/rung-library-small-integer-types/record.md`, "For FACTS" · by climb batch 42c gather: rung I: the 8- and 16-bit integer types landed; F-131, F-308, F-312, F-314, F-316, F-327, F-331, F-340 and F-472 name them, as the rung record lists (cites [S3])

Report sections that the entry cites: [S4] `compile-ladder/rung-library-small-integer-types/REPORT.md`, "1. What changed and why".

## F-572, added

- Size: at the base none; at the landing 2659 characters; now 2659 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-572 **The compiled overloading check reads each overload at every number of arguments at which a call can meet it: a varargs declaration at its expansions beside any declaration, its expansions offered as the Meet Rule's thirds, and a dotted method's parameter of type `()` as no parameter.** In `OverloadingChecker.checkOverloading(containingKindAndName, ...)` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:916`), each pair with a varargs declaration is read, beyond the signatures' reading at one varargs argument, at each number that both take: a plain declaration at its own, two varargs declarations from the larger's plain ones to one past the set's most elements, which stands for every greater number (`readAt`, `varargsArity`, `expandedAt`); `meetRule` and `coverageRule` offer each varargs declaration's expansion at the pair's number as a third (`declarationsAt`). `tupleParamSpread` reads one parameter of type `()` as the receiver alone, and `atOneParameter` groups a method of no parameters as `(receiver, ())` beside a lone type-parameter method (F-483). So `f(x: ZZ32...)` beside `f(y: String...)` is refused, 'There are multiple declarations of f with the same parameter type: ()', `f(a: ZZ32, b: Any)` and `f(a: Any, b: ZZ32)` beside `f(x: ZZ32...)` are valid, and `m(x: T)` in `object Q[\T\]` beside `m()` is refused, 'Invalid overloading of m in object Q', where a bound that excludes `()` keeps the pair valid. An expansion equivalent to another is no duplicate where one is declared lower (`lowerByReceiver`), and `withDeclaredReceiver` reads `m(x: ())` with its declaring type as receiver, as `m()`. Limits: the Return Type Rule at a grouped pair is still read as written (R-1544), at the instance `()` too; a lone parameter of type `Any` is not grouped (R-1567); walk refuses the valid varargs-meet set (R-1514). Neither stage moved: the count and the distance are 0 at the rung's head. A later worker would otherwise read a varargs signature's one element, or `()`'s, as the length at which every call meets it. Tests: `tests/VarargsExpansionsMeetEmptyRefused`, `VarargsExpansionsMeetEmptyNestedRefused`, `VarargsExpansionsMeetFunctionalMethodRefused`, `NullaryBesideLoneParameterRefused` (step 7's driver), `compiler_tests/XXXVarargsExpansionMeet`, `compiler_tests/VarargsExpansionMeetThird`, `compiler_tests/NullaryBelowUnitParameterCompiled`, `compiler_tests/VarargsMethodLowerTraitAtNoArgument`. Detail: `compile-ladder/rung-checker-varargs-lone-parameter-refusals/REPORT.md`, sections 1 and 4; the declaring receiver and a lower receiver's precedence at an expansion, its `SKEPTIC.md`.

History blocks of the range:

- Written by the gather: 2026-12-20 10:34Z · added · from `explorations/compile-ladder/rung-checker-varargs-lone-parameter-refusals/record.md`, "For FACTS" · by climb batch 42c gather: rung D2: the compiled overloading check reads varargs declarations at every number of arguments and () at length zero; F-483 rewritten as the rung record quotes it (cites [S55])
- Written by the gather: 2026-12-20 10:54Z · rewritten · by climb batch 42c gather: citation re-mapped: checkOverloading moved from :717 to :916 by rung D3's hunks from OverloadingChecker.scala:541 (git diff -U0 47ec9dd496 HEAD)

## F-573, added

- Size: at the base none; at the landing 2587 characters; now 2587 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-573 **The compiled checker reads an `opr` static parameter as an operator name and holds operator parameters to the specification's rules: an opr-parameter method beside its unit's operators, and the two restrictions on what an instance passes.** Compiled path, both libraries. It compares an `opr`-generic declaration with others without crashing: `SNodeUtil.alphaRenameTypeSchema` renames an `opr` parameter to a fresh operator name, `TypeSchemaAnalyzer`'s inference-variable sites read only a parameter named by an `Id`, and `boundsSubstitution` keeps an `opr` parameter as it keeps a size, so the Return Type Rule accepts `pick(x: Shape): Shape` beside `pick[\opr ODOT\](x: OpBox[\ODOT\]): OpBox[\ODOT\]`. An operator method named by an `opr` parameter is checked with its unit's own declarations of each operator that an instance in the unit passes, the instance's static arguments in place (`OverloadingChecker.checkOprParameterMethods`); over its type's parameters at every operator of the unit only where no instance fixes the operator: narrower than the specification's letter (`Specification/basic/trait-parameters.tex:278-284`), which refuses the team's `other_compiler_tests/OprPa3.fss`, a worker's choice by fork X29's default, which the curator has not decided. Each instance (an extends entry or a generic object's constructor with static arguments) is refused where it gives two parameters with methods of one fixity one operator, or gives a parameter the name of another operator method of the same fixity (`checkOprInstances`). Not read: imports and the library's operators; an instantiation written as a type, as a parameter type `Q[\OTIMES, OTIMES\]`, which compiles and stops the run at its class's load (R-1571); the methods a type inherits through an `opr` parameter in its provider check, which keys them by the parameter's name (R-1569). Past the checker, the compiled dispatch runs the plain declaration where the `opr`-generic one is more specific (R-1568), a prefix method named by an `opr` parameter dies at its call (R-1572), and a method's own `opr` parameter named as its type's crashes the checker (R-1570); walk's load check misses the return types at an `opr`-generic arm (R-1573). The count and the distance stay 0. Tests: `ProjectFortress/tests/OprParamOverloadRefused.fss` (three refusals compiled, walk's first), `ProjectFortress/compiler_tests/OprArmDispatchLink.test`. Detail: `compile-ladder/rung-checker-operator-parameter-refusals/REPORT.md`, sections 1 and 9; the dispatch's cause and the restrictions at a written type, its `SKEPTIC.md`.

History blocks of the range:

- Written by the gather: 2026-12-20 10:36Z · added · from `explorations/compile-ladder/rung-checker-operator-parameter-refusals/record.md`, "FACTS.md" · by climb batch 42c gather: rung D3: the compiled checker reads an opr static parameter as an operator name and holds operator parameters to the rules (cites [S100])

## F-574, added

- Size: at the base none; at the landing 1740 characters; now 1740 characters, over 600.
- Section now: "Execution model".

Now:

- F-574 **The pawn is decided by one set per scope and one function.** `NamingCzar.OverloadNames.takes` of the scope's one set, keyed by the name at the instance that a dispatch takes (a method's name and JVM descriptor, `OverloadNames.method`; a generic function's class name; a generic method's name), answers whether a declaration's own method or class carries `Naming.NON_OVERLOADED_TAG`, and `NamingCzar.ownName` appends it, the only place that does (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:966-1000`); every overload set of a scope (a component's top level, or one trait, object or object expression) and its subsets share the set (`OverloadSet.takeNamesIn`, `makeSubset`), and `CodeGen.generateTopLevelOverloads` returns it to `CodeGen`, which reads the same. `mangleAwayFromOverload`, `otherOverloadKeys`, `getOtherKeys` and their copy loop are gone. Limits: four definition sites name the own method by construction, not by a lookup (an object's body; a trait's second abstract method; the two forwarders whose caller writes both names). The choice a later worker would get wrong: a new site that names a declaration's own method or a dispatch's arm asks `ownName` with the scope's `takes`, never a set of its own. Beside it, the lifted coercion's prefix is tested by one predicate (F-556), and the springboard's name and descriptor are one constant pair (F-558). Evidence: the byte oracle across the base build of `47ec9dd496` and the rung's `bbb522dad1`, 243 jars, 25,608 classes, 0 differing (F-570, the byte oracle across two builds), and again on the skeptic's `f7abe665e4`. Detail: `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why", step 1, and "3. The byte oracle".

History blocks of the range:

- Written by the gather: 2026-12-20 10:37Z · added · from `explorations/compile-ladder/rung-compiled-overload-tag-once/record.md`, "FACTS" · by climb batch 42c gather: rung K2: the pawn decided once; F-556, F-557, F-558 and F-561 in the words of the rung record, Sentences made false (cites [S82])

Report sections that the entry cites: [S84] `compile-ladder/rung-compiled-overload-tag-once/REPORT.md`, "1. What changed and why".

## F-575, added

- Size: at the base none; at the landing 1989 characters; now 1989 characters, over 600.
- Section now: "Execution model".

Now:

- F-575 **The transaction-checked read and write of a compiled mutable cell is one emitter, `VarCodeGen.emitCellAccess`, which takes the access, how the cell is reached and the route.** A top-level `var` (`MutableStaticBinding`), an object's `var` field (`MutableFieldVar`), a mutable local (`LocalMutableVar`) and a variable that a closure, a local function or a task captures (`MutableTaskVarCodeGen`) each call it with its own push of its `MutableFValue` cell (`CellReach`) and a route (`CellRoute`: ask by `BaseTask.inATransaction()`, the transaction without asking, the cell without asking); only `LocalMutableVar.route` chooses other than asking (F-460). No other code of the code generator emits `inATransaction`, `getCurrentTransaction`, `TXRead` or `TXWrite` (a grep of `ProjectFortress/src`), and the emitter names `BaseTask` and the cell's descriptor by the naming table's `NamingCzar.fortressBaseTask` and `descFortressMutableFValueInternal`. The read's cast stays each class's: `generalizedCastTo` in `MutableStaticBinding`, `castCellValue` in the other two, which differ at a union and an arrow type (read in the code; no run shows a program that they treat differently). Limits: the run time decides whether a transaction runs in four places of its own (`runtimeSystem/BaseTask.java`, `FortressTaskRunner.java`, `compiler/runtimeValues/FortressArrayStore.java`, `nativeHelpers/runtime.java`). The choice a later worker would get wrong: a new kind or layout of cell is a new reach or a new access of this emitter, not a copy. Evidence: the byte oracle at `1e434fcd8a` against `47ec9dd496`, `jars differing 0` over 243 jars, and the atomic programs' 26 jars, `jars differing 0`, again on the skeptic's head; measured once each, read in the code for the grep. Detail: `compile-ladder/rung-compiled-cell-access-emitter/REPORT.md`, "1. What changed and why" and "2. Its proof: no class file changed"; the two names read from the naming table, its `SKEPTIC.md`, "The drift check".

History blocks of the range:

- Written by the gather: 2026-12-20 10:39Z · added · from `explorations/compile-ladder/rung-compiled-cell-access-emitter/record.md`, "FACTS" · by climb batch 42c gather: rung K4: one cell-access emitter; F-354 and F-570 take the limits the rung record hands over, F-354 its VarCodeGen citation repointed from :627 to :578 (the skeptic item for the gather) (cites [S21])

Report sections that the entry cites: [S101] `compile-ladder/rung-compiled-cell-access-emitter/REPORT.md`, "1. What changed and why"; [S89] `SKEPTIC.md`, "The drift check".

## F-576, added

- Size: at the base none; at the landing 3730 characters; now 3730 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-576 **Walk's load check reads a generic object's own dotted methods over every instance, a trait's own dotted methods with its inherited ones, two top-level functions of different lengths by the Subtype Rule, and a generic bounded by both as a cover.** On the stand-in that holds for every instance of a generic object (`interpreter/evaluator/BuildEnvironments.java`, `checkGenericDottedMethods`; `interpreter/evaluator/values/Constructor.java`, `checkGenericObjectDottedMethods`; `interpreter/evaluator/values/OverloadedFunction.java`, `refuseOverInstances`), each pair of its own dotted methods of one name, without static parameters of their own, that mentions a static parameter and excludes at no position at every instance is read with its receiver by the rules for dotted methods, two of different lengths as a call reads them (`acrossLengths`), and refused with the rule's words. Each method is made alone at the stand-in's symbolic static arguments, without the team's parameter-by-parameter check that building the stand-in's members runs; a name one of whose methods walk cannot make or read there, as a `builtinPrimitive` binding whose self no Java type carries, is not read, and each instance made is checked as before. Two instances of one generic type at a position, as `Box[\T\]` and `Box[\ZZ32\]`, are read as meeting where their static arguments may be equal (`overlapCoveredBy`, `instancesMayCoincide`). At a trait without static parameters, each name that it declares a dotted method of and inherits one of is checked as an object's is (`Constructor.checkTraitDottedMethods`, from `BuildEnvironments.forTraitDecl3`). Two top-level functions without static parameters, of one and of more parameters, are read at a call's reading (`validOnDeclaredDomains`), so `f(x: Any): String` beside `f(a: ZZ32, b: ZZ32): ZZ32` is refused, 'fails the Return Type Rule'. An own generic without a `where` clause whose domain is read exactly by its bounds (`boundedDomain`) covers two plain declarations, so `v(x: Aa)`, `v(x: Bb)` and `v[\T extends {Aa, Bb}\](x: T)` load. A dotted method's receiver is read by `Overload.MethodOverload.receiver` and a dotted method decided by `Overload.MethodOverload.dotted`, for the load check and walk's choice, and a declaration's domain at a call by `atCall` alone, `Coercions.moreSpecific` among its readers, so two declarations that apply only by coercion, one with a lone tuple parameter, are compared element by element: `pick(p: (ZZ64, ZZ64))` beside `pick(a: ZZ64, b: Any)` runs the first, where the base stopped, 'Ambiguous coercion', as the compiled path already does. Not read: a generic trait's methods (R-1269); two dotted methods of different lengths at an object or instance made (R-1577), since so read they refuse the library's `Map` (R-1578; fork X29's narrower reading, a worker's choice, which the curator has not decided); a name a trait only inherits (R-1579); a generic with a `where` clause as a cover (R-1580). Tests: `tests/DottedMethodMeetGenericObjectBoxWalk.fss`, `tests/DottedMethodMeetGenericObjectPairWalk.fss`, `tests/DottedMethodMeetGenericObjectTraitWalk.fss`, `tests/DottedMethodMeetGenericObjectInstancesWalk.fss`, `tests/DottedMethodMeetTraitOwnWiderWalk.fss`, `tests/ReturnRuleAnyBesideTwoParamsRefused.fss`, `tests/GenericBesidePlainTwoBounds.fss`, `tests/CoercionTupleOverload.fss`. Detail: `compile-ladder/rung-walk-load-check-second/REPORT.md`, "1. What changed and why", whose sentence on a stand-in whose members walk cannot build the judge's ruling replaces (`compile-ladder/rung-walk-load-check-second/JUDGE.md`); the stand-in's methods made alone, the instances that may coincide and the coerced comparison, its `SKEPTIC.md`, "The fixes".

History blocks of the range:

- Written by the gather: 2026-12-20 10:41Z · added · from `explorations/compile-ladder/rung-walk-load-check-second/record.md`, "For FACTS" · by climb batch 42c gather: rung W3: walk load check, its second rung, as landed with the skeptic fixes upheld by the judge; F-435 in the words of the rung record, Changes to the record text (cites [S39])

Report sections that the entry cites: [S102] `compile-ladder/rung-walk-load-check-second/REPORT.md`, "1. What changed and why"; [S103] `SKEPTIC.md`, "The fixes".

## F-577, added

- Size: at the base none; at the landing 1252 characters; now 1252 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-577 **The compiled checker compares two dotted declarations by their receivers and their parameter types both, as one tuple, in the order of a call's candidates and in `decide`.** Compiled path. Code: `STypesUtil.moreSpecificCandidate` with `getDomainAndSelfType`; `CoercionOracle.moreSpecificDeclared`, `OverloadingOracle.lteq` and `TypeSchemaAnalyzer.makeDomainWithSelfFromArrow`. The specification states the same relation (`Specification/basic/overloading.tex:365-369`, box `revival-dotted-specificity`), and walk's choice compares so too (`Overload.MethodOverload.withReceiver`; `OverloadedFunction.moreSpecificDeclaration` through `atCall`, and `coercedMoreSpecific` with coercion): `trait T` with `m(x: ZZ32)` and `m(x: Object)` runs `O.m(n)` and `O.m("s")` as 'ZZ32' and 'Object' under walk and compiled. What a later worker would get wrong without it: a fix of a dotted choice made in `moreSpecificDeclared`, which is not where R-1535's cause was. Evidence: the audit's instrumented run, 'ms(Dog->(),Animal->())=false' (read in an instrumented copy; no gated test asserts the comparison alone). Detail: `compile-ladder/plan-42/probes/r1535-audit/REPORT.md`, section 1; `compile-ladder/rung-checker-dotted-tie-refused/REPORT.md`, section 6.

History blocks of the range:

- Written by the gather: 2026-12-20 10:42Z · added · from `explorations/compile-ladder/rung-checker-dotted-tie-refused/record.md`, "FACTS.md" · by climb batch 42c gather: rung Q2: no tie among dotted declarations; the dotted comparison as one tuple; F-562 quotes the respelled words (cites [S90])

## F-578, added

- Size: at the base none; at the landing 2278 characters; now 2278 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-578 **The compiled checker takes no tie of dotted declarations as the comprises tie: where `decide` leaves several dotted candidates, an `override` decides the call, else the call is refused as ambiguous; functions and functional methods keep the comprises tie, typed by the meet of the return types and naming the first by place.** Compiled path, both libraries: 'Ambiguous method invocation', 'Ambiguous setter assignment' or 'Ambiguous getter read'. Code: `tieType`'s `!top.exists(dotted)`, a dotted candidate being one whose index entry is a `Method` (`scala_src/typechecker/impls/Functionals.scala:1223`), and `decideByOverride` (`:1308`). Why it is exact: the overloading check admits no dotted set by coverage (`scala_src/typechecker/OverloadingChecker.scala`, `coverageRule`'s caller), and the specification's covering case is the Meet Rules' for functions and for functional methods alone (`Specification/advanced/overloading.tex:310-322`, `:505-510`); a later change that lets the overloading check accept a dotted set by coverage must let `tieType` admit a covered dotted tie, with the receivers in the coverage test. Limit: a tie among candidates of which one needs a numeral's conversion goes first to the numeral's rule (`numeralTie`), as before: `x.s(5)` through `X extends { A, B }` for `s(d: ZZ32)` in `A` and `s(a: RR64)` in `B` runs `A`'s on both paths. The number: on the one library's components, its suites and microGPT's programs, taking dotted ties out moved 8 of 10,513 dotted call sites: 7 an `override`'s calls, now the overriding declaration with the same type and run, 1 in a program whose set is refused; none in the library or microGPT. Defects open: the functional-method form (R-1582); the static choice at a functional method's override (R-1583). The change names no library code and gives every program the same effect. Test: `compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.test`, eight refusals. Evidence: the audit's runs on `09528d13be` (no code or test differs from `47ec9dd496`), and the rung's suites and stages on `850ad7ce2a`. Detail: `compile-ladder/plan-42/probes/r1535-audit/REPORT.md`, sections 3 and 4; `compile-ladder/rung-checker-dotted-tie-refused/REPORT.md`, section 5; the numeral's limit, its `SKEPTIC.md`, section 6.

History blocks of the range:

- Written by the gather: 2026-12-20 10:42Z · added · from `explorations/compile-ladder/rung-checker-dotted-tie-refused/record.md`, "FACTS.md" · by climb batch 42c gather: rung Q2: no tie among dotted declarations; the dotted comparison as one tuple; F-562 quotes the respelled words (cites [S90])

## F-579, added

- Size: at the base none; at the landing 1444 characters; now 1444 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-579 **A call whose static arguments are written decides its function's or method's size conditions on the instantiated arrow, whose `where` clause keeps its comparisons of sizes only where the written call asks it (`STypesUtil.clearStaticParams`, `keepConditions`); a written constructor call leaves its object's condition to the use of its type.** The compiled checker, against either library; a function, a functional method and a dotted method, instantiated through `STypesUtil.staticInstantiation` or `staticInstantiationForApp` and decided by `Functionals.unmetCondition` with the shared evaluator: `g[\1\]()` for `g[\nat n\](): ZZ32 where { n > 1 }` is refused, 'is not applicable: its where clause requires 1 > 1.'. An open condition is met only where a clause around states it alike (F-547's default), so `h2[\nat m\]() = g[\m\]()`, `g[\m\]()` under `where { m > 2 }` and `g[\m + 2\]()` are refused, 'm > 1, which nothing here states', where walk runs them. A `bool` constraint is not kept (R-1538). The choice a later worker would get wrong: keeping the `where` clause in every `clearStaticParams`, which decides a written constructor call's object condition at the call and refuses `compiler_tests/SizeConditionsCompiled`. Test: `compiler_tests/XXXSizeConditionWrittenCallRefusedCompiled`. Detail: `compile-ladder/rung-sizes-decided-once-more/REPORT.md`, sections 1 and 13; the valid programs refused, its `SKEPTIC.md`, section 3.

History blocks of the range:

- Written by the gather: 2026-12-20 10:44Z · added · from `explorations/compile-ladder/rung-sizes-decided-once-more/record.md`, "For FACTS" · by climb batch 42c gather: rung Z3: a written call decides its size conditions; F-140 and F-547 in the words of the rung record, their Naming.java citations on the merged tree (rung I moved them four lines further) (cites [S5])

## F-580, added

- Size: at the base none; at the landing 2434 characters; now 2434 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-580 **Name binding refuses on both paths a type with a functional and a dotted method of one name, one of them inherited, where no one body declares them all, and gives a name that a type's dotted methods declare, in its body, those methods alone.** `ExprDisambiguator.checkDottedBesideFunctional` (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:1096`, called for a trait, an object and an object expression) refuses, with the specification's words (`Specification/advanced/overloading.tex`, "Principles of Overloading"), a type that has both of one name where the members of the name come from two bodies or more, each provided member carrying the trait or object that declares it (`STypesUtil.ProvidedMember`, its `in`), unless the type declares none of them and one supertrait alone provides them; a getter, a setter and a field that declares one count as dotted methods, a field unless it is hidden without a setter. A pair declared in one body loads on both paths, in the type that declares it and in a type that inherits it from that type alone: the narrower reading that keeps the team's `compiler_tests/XXX9c` valid (`Compiled9.c.fss:77-87`), the specification's letter refusing it, a worker's choice by fork X29's default, the curator's to decide (R-1516); a one-body pair beside an own redeclaration of an inherited member of its name is refused. Walk's load check holds no copy of the rule (`OverloadedFunction.FunctionalMethodMeets` keeps the Meet Rule for Functional Methods alone), so walk loads a one-body pair that it refused on the base. `extendWithMethods` (`:721`) makes the type's dotted methods shadow every other declaration of their identifier in the body (`Specification/basic/declarations.tex`, "Reach and Scope of Declarations"), so the compiled checker refuses a call there that only a top-level function or another type's functional method takes, and runs the dotted method where both take it; walk already called the dotted method alone. Not for operator names or qualified references. Tests: `tests/DottedAndFunctionalOneNameRefused`, `tests/HiddenFieldBesideFunctionalMethod`, `tests/DottedMethodShadowsRefused`, `tests/DottedMethodScopeInheritance`, compiled by step 7 under the one library. Detail: `compile-ladder/rung-checker-names-dotted-functional/REPORT.md`, sections 1 and 6; the members by their declaring body, its `SKEPTIC.md`, "Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-12-20 10:45Z · added · from `explorations/compile-ladder/rung-checker-names-dotted-functional/record.md`, "For FACTS" · by climb batch 42c gather: rung G2: names refused by name binding on both paths, as landed with the skeptic fix 773fc7a553; F-563 in the words of the rung record (cites [S92])

Report sections that the entry cites: [S104] `Specification/advanced/overloading.tex`, "Principles of Overloading"; [S59] `Specification/basic/declarations.tex`, "Reach and Scope of Declarations"; [S105] `SKEPTIC.md`, "Findings and fixes".

## F-581, added

- Size: at the base none; at the landing 1953 characters; now 1953 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-581 **Walk and the compiled path on the one library read the flat program's committed weights to the bit that the Java port of its parser reads, and compute the JDK's SplitMix64 and `L64X128MixRandom` outputs exactly over `NN64`'s wrapping operators; a tabulate's pedigree draws, split at the default grain, are each path's own.** `tests/FlatWeightsImmutableArray.fss` reads the 4,192 weights of `explorations/apl/reference/dzaima/w/` by FlatData's parser into `immutableArray[\RR64\](4192)` and asserts the count, spot values, F-357's misrounding at indices 6 and 717, and two checksums, each the exact `RR64` that `explorations/java-baseline/FlatData.java` gives; `tests/SplitMixLxmJdkOutputs.fss` asserts four outputs of each generator from the seeds 0 and `DEADBEEFCAFEBABE_16` equal to the JDK's `SplittableRandom` and `L64X128MixRandom`; `tests/DrandomTabulateSplits.fss` asserts each path's set of 4,192 `drandom` and 1,000 `drandomZZ32` draws, pinned at one thread and asserted at four (their sums 2131.686904704348 under walk, 2090.7165679717327 compiled); `tests/XXXDrandomTabulatePathsAgree.fss`, the paths' agreement, fails under walk while review-queue item 660's default keeps each path on its own tree of tasks (R-1469), and passes compiled. Each passes step 7's driver under the one library; the compiler's prelude, with no arrays and no such `NN64` operators, refuses all four. Limits: the default grain only; the generators' reseed of an all-zero state is not written; `L64X128MixRandom`'s values from JDK 21, since the installed JDK 25 holds no `jdk.random` module. The choice a later worker would get wrong: a program of `tests/` for step 7 imports neither `System` nor `File`, since step 7 links no library component outside the fourteen (R-1594); it reads files through `FortressLibrary`'s `makeJavaBufferedReader`, as the weights' program does. Detail: `compile-ladder/rung-tests-pinning-programs/REPORT.md`, sections 1 and 2.

History blocks of the range:

- Written by the gather: 2026-12-20 10:47Z · added · from `explorations/compile-ladder/rung-tests-pinning-programs/record.md`, "For FACTS" · by climb batch 42c gather: rung P: the three pinning programs correctness halves (cites [S106])

## P-201, added

- Size: at the base none; at the landing 1202 characters; now 1202 characters, over 600.
- Section now: "Numbers".

Now:

- P-201 **Fortress is built from the bits up: binary words are the base layer, and the number types add their meaning through their types, with the sizes in the types.** The specification states this layering: the binary words are "the lowest-level data structures in Fortress, upon which all others are built", even `ZZ`, `ZZ32` and `RR64` "are defined in terms of memory sequences and binary words", and `ZZ64`, `NN64` and `BinaryWord[\6\]` are all 64-bit data whose types give them different operations (`Specification/advanced-lib/binary.tex:15-33`). It applies wherever the number types, their conversions and their representations (P-191, P-196) are designed, and to the code generator's optimizations. What it requires: such a design rests on this layering, a fixed-size number type being a word of its size with the meaning that its type adds, while a value's representation stays unobservable to a program (P-193). It does not settle how the numbers' operations reach the words' operations (`reviews/binary-word-link-design-2026-12-18.md`). Why: the representation work must get this ground right, since the code generator's optimizations can be built on it, and it is the team's own layering.

History blocks of the range:

- Written by Opus writer for the coordinator: 2026-12-20 09:58Z · added · from `explorations/coordinator/HELD.md`, "Principle candidates for POSITIONS, held for his review before the first representation batch (2026-12-14)" · by Opus writer for the coordinator: his yes of 09:50:23 UTC on 2026-12-20, "Regarding the principal candidates, 1, okay.", to candidate 1 of the coordinator's list of 21:26:50 UTC on 2026-12-19, "Fortress is built from the bits up: binary words are the base layer, and the number types add their meaning through types, with the sizes in the types"; his words behind it, 02:40:25 UTC on 2026-12-18, which he asked to be judged rested: "Like, I never understood this when Steele was saying that Fortress is a small language, because it seems pretty huge. But if you take this lens that it is all built from the bottom up, from these binary words, and you add the semantics through types, and you have the sizes in the semantics, like, then it slowly starts to click, and it could be seen as a very elegant way to define stuff, like layering from bits up. And the strong type system there gives you something. ... it is important for our representation story that we get this right. It seems or feels like something that, you know, all the optimizations could be built on, and the code generator stuff." The specification's sentences (binary.tex:15-33) are the coordinator's pointer to the team's ground, not his words; the sentence that the entry does not settle how the numbers' operations reach the words' is the writer's, so that the entry is not read as deciding the link design's open question on it. (cites [S107])

## P-202, added

- Size: at the base none; at the landing 1213 characters; now 1213 characters, over 600.
- Section now: "Numbers".

Now:

- P-202 **The goal for the integer conversions: each conversion exists at every width of the integer family with the same meaning, or at none, and every integer type converts through the binary words.** It applies to each conversion between the integer types, from the 8- and 16-bit types (P-196) to `ZZ`: the checked getters, the low-bits forms (P-161) and the coercions between widths (P-74). It is a goal that the design aims at, not a rule that today's state must meet: until the binary words are built in full and every integer type converts through them (P-201, the layering from the bits up), the state is transitory, and a width that lacks a conversion that another width has holds back no rung and is not raised as a breach of this entry. What it requires: a design of a conversion, or of the binary words' link to the integers, gives the conversion the same meaning at every width, and leads toward the conversions through the binary words. Why: the integer types are to behave consistently across the widths, now that the family extends down to the 8- and 16-bit types; in his words, the narrowing and widening forms ran "through the whole numeric family" before the number types were made flat (P-43).

History blocks of the range:

- Written by Opus writer for the coordinator: 2026-12-20 09:58Z · added · from `explorations/coordinator/HELD.md`, "Principle candidates for POSITIONS, held for his review before the first representation batch (2026-12-14)" · by Opus writer for the coordinator: his yes with its limit, 09:50:23 UTC on 2026-12-20: "2, okay, but let's not create a fuss about it because we have a transitory state until we land the full binary word support and all the integers support conversions through that pathway. So that's like the goal, should, not like an ultimatum that it must be. I don't know, like I just don't want to. Some of these are aspirational as goals and are not yet. Well, okay, it was always the case with all the positions, sorry. So 2, yes."; to candidate 2 of the coordinator's list of 21:26:50 UTC on 2026-12-19, "A conversion between integer types exists at every width with the same meaning, or at none"; his words behind it, 01:48:34 UTC on 2026-12-18: "We either have the narrow and widen through the whole numeric family, because that's where it was before we flattened numeric types, or we have it nowhere and we rely on the low half. The consistency is the name of the game", and 01:59:42 UTC: "You understand that we are now extending the numeric tower down to smaller types, and I want to have consistent behavior between them." (cites [S107])

## P-203, added

- Size: at the base none; at the landing 760 characters; now 760 characters, over 600.
- Section now: "The suites and the gate".

Now:

- P-203 **Tests of one kind live as a family of cases in one file: a new case goes into the file where similar tests already live, each case is written once, and a file with a poor name is renamed to name its family.** It applies to each test that the work adds to the suites. What it requires: before it writes a test, the worker finds where tests of the same kind live and adds its cases to that file; a new file is made only for a kind of test that no file holds; a case that a file already holds is not written again; and a file whose name does not say its family is renamed so that it does. Why: in his words, no "ton of individual files", and "single case for each case. If we already have these tests, that's the home where the new additions should go."

History blocks of the range:

- Written by Opus writer for the coordinator: 2026-12-20 09:58Z · added · from `explorations/coordinator/HELD.md`, "Principle candidates for POSITIONS, held for his review before the first representation batch (2026-12-14)" · by Opus writer for the coordinator: his yes of 09:50:23 UTC on 2026-12-20, "3, yes.", to candidate 3 of the coordinator's list of 21:26:50 UTC on 2026-12-19, "Tests of one kind live as a family of cases in one file, with no case written twice, and a badly named file is renamed"; his words behind it, given for the dispatch edge-case suite, 02:30:59 UTC on 2026-12-17: "And importantly, for the test design, like I don't want to have like a ton of individual files. Like the worker should identify where similar tests live and like write them into the same file as a family of cases, you know?"; 02:32:08 UTC: "Yeah, and it is important that we do not duplicate same tests in multiple files. Like, yeah, single case for each case. If we already have these tests, that's the home where the new additions should go. And if they have stupid names currently, the files, then rename them so that it's well descriptive of the family of tests."; 02:33:15 UTC, to the coordinator's restatement: "Yeah, now it's correct." (cites [S107])

## P-204, added

- Size: at the base none; at the landing 1011 characters; now 1011 characters, over 600.
- Section now: "The standard and the sources".

Now:

- P-204 **Consolidate before complicating: each decision that the compiler makes lives in one place before new design lands on it.** Where the compiled path makes one decision in several places, a refactoring first brings the places into one, and the compiler does exactly what it did before, as the tests show; new architecture is then built on that one place. It applies to the checker, the code generator, the class loader and the runtime. What it requires: a rung whose design adds to a decision made in several places first consolidates the decision's sites, or builds on a consolidation that has landed, and does not add its case at each site as an `if` or a special case. Why: changes that climb toward a goal by special cases at scattered sites leave spaghetti code in place of architecture, and the compiler would collapse under its own weight; the built-in types' representations, written in eleven places (F-519), are such a decision. P-33 places the consolidation before phase 6's optimization work.

History blocks of the range:

- Written by Opus writer for the coordinator: 2026-12-20 09:58Z · added · from `explorations/coordinator/HELD.md`, "Principle candidates for POSITIONS, held for his review before the first representation batch (2026-12-14)" · by Opus writer for the coordinator: his yes of 09:50:23 UTC on 2026-12-20, "5, yes.", to candidate 5 of the coordinator's list of 21:26:50 UTC on 2026-12-19, "Consolidate before complicating: each decision the compiler makes lives in one place before new design lands on it"; his words behind it, 07:56:06 UTC on 2026-12-14: "as we are climbing towards goals, I worry that the result of the workers doing changes to the compiler is large spaghetti code, where they go in and make if, else, and special cases instead of like writing good architecture into the compiler. You already said earlier here in this discussion that the same thing is happening in multiple places, and that we would need to consolidate it into one place ... I fear we must perform some kind of refactoring of the existing code to simplify where things sit before we go and make the architecture more complex, because it will collapse under its own weight if we do not consolidate. Should we run like a review of the current architecture and define like a refactoring steps where we have compiler do the exact same thing as before using our tests, but making sure we have things in one place instead of spaghetti code with making the decisions in multiple places?" The held line's addition, a pure consolidation verified by two cold compiles giving the same class files (F-354), was the coordinator's, not his, and is left out. (cites [S107])

## P-205, added

- Size: at the base none; at the landing 878 characters; now 878 characters, over 600.
- Section now: "The standard and the sources".

Now:

- P-205 **A complex rung is briefed from a concrete design, with its data decided and its design prototyped by probes, never from a vague aim that the worker fills in on its own.** Complex work is work that is not trivial enough to delegate to a worker as it stands: it needs probes, and other work does not, so not every rung waits on a probe. It applies to the planning of each batch and to each rung's brief. What it requires: before a complex rung enters a batch, probes have prototyped its design and its data is decided, in a design document such as those of `representation-design/`, and the rung's brief carries that design; no brief leaves a worker to invent the design as it pursues an aim such as making a program run faster. Why: in his words, the design "cannot be something that the worker invents on its own as it tackles some vague idea of make this run faster".

History blocks of the range:

- Written by Opus writer for the coordinator: 2026-12-20 09:58Z · added · from `explorations/coordinator/HELD.md`, "Principle candidates for POSITIONS, held for his review before the first representation batch (2026-12-14)" · by Opus writer for the coordinator: his yes in his narrowed wording, 09:50:23 UTC on 2026-12-20: "6, this concerns only a complicated design. Wherever I find that it is something that is complex and not a trivial work that can be delegated to the worker, I am asking for probes. So not everything needs a probe, but complex things needs probes. So if you worded a complex run is briefed from a concrete design, then it can go in." ("complex run" read as the candidate's "rung"); to candidate 6 of the coordinator's list of 21:26:50 UTC on 2026-12-19, "A rung is briefed from a concrete design, prototyped and with its data decided, never from a vague aim"; his words behind it, 21:25:53 UTC on 2026-12-13: "I feel like we should be prototyping, deciding on the data, having concrete design, and putting that into the batch climb. Like this cannot be something that the worker invents on its own as it tackles some vague idea of make this run faster." (cites [S107])

## P-206, added

- Size: at the base none; at the landing 975 characters; now 975 characters, over 600.
- Section now: "The standard and the sources".

Now:

- P-206 **Measurements are made robust by how the measuring system is designed, never by a quiet machine or by long runs.** A design that separates the signal from the noise gives robust measurements on a contested machine, such as the container, where other agents' work runs beside a measurement; the beliefs that a measurement needs a machine with nothing running beside it, or a long run in which the noise averages out, are folklore, and wrong. It applies to every timing of speed that the work makes or designs: a rung's timings, the check of microGPT under walk (P-30), the checker's timing (P-148) and the benchmark suite. What it requires: no method asks for an idle machine, or runs long so that the noise averages out; its robustness comes from its design. Why: proper design "can produce robust microbenchmark measurements on a contested machine", as his benchmarking of Swift showed, and the folklore is "not how I do software/systems engineering", in his words.

History blocks of the range:

- Written by Opus writer for the coordinator: 2026-12-20 09:58Z · added · from `explorations/coordinator/HELD.md`, "Held in chat (2026-12-14)" · by Opus writer for the coordinator: his yes of 09:50:23 UTC on 2026-12-20, "7, yes.", to candidate 7 of the coordinator's list of 21:26:50 UTC on 2026-12-19, "Measurements are made robust by how the system is designed, never by a quiet machine or by long runs"; his words behind it, 15:42:19 UTC on 2026-12-14, after he walked the coordinator through his Swift charts: "I am pointing out that proper system design can produce robust microbenchmark measurements on a contested machine and get a clean separation of signal from without without the folklore of "you need a silent machine, nothing can run beside it" and "you need to let it run for a long time and it will average out". There are all WRONG. And not how I do software/systems engineering." The coordinator's reading of the design behind it (short raw samples, outlier separation, statistics over independent processes, and the rest of his takeaway of 15:46 UTC) is left out: it is input to the benchmark suite's design, which he holds with candidates 4, 8 and 9. (cites [S108])

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] explorations/compile-ladder/rung-static-numerals/REPORT.md, "1. What changed and why"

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

## [S2] explorations/compile-ladder/rung-library-scalar-float/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-scalar-float/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-library-scalar-float/REPORT.md:15-23, 2134 bytes.

~~~~
## 1. What changed and why

**R-1343, `strToFloat`'s exponent** (`Library/FortressLibrary.fss:4905-4922`). The base summed the code points of every character but a sign and the point, so `E`, `-` and the exponent's digits were read as digits, with no error: `strToFloat("4.760494799422893E-5")` was 4.760494799422895. The function now splits the string at the first `E`, else the first `e`, into a mantissa and an exponent read by `strToInt` (which reads `+` and `-` as the sign); it sums the mantissa's digits into an exact `ZZ` as before, and divides by `10^(|frac| - ex)` or multiplies by `10^ex` into one exact `QQ` quotient before its one `.asRR64`. A string without `E` or `e` takes the old path unchanged.

**R-1355, fork L1's refusal** (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:489-527`, `:529-556`). Section 3.

**R-1342, the sized scalar extension** (`Library/FortressLibrary.fsi:2867-2890`, `Library/FortressLibrary.fss:3313-3343`). `+`, `-`, `MIN` and `MAX` between a `Matrix[\T,n,m\]` and a `T`, either way round, eight declarations in the api's scalar extension block, its comment rewritten, and eight bodies in the component after `Matrix`'s scalar `DOT` and juxtaposition, each `cast[\Matrix[\T,n,m\]\](me.map[\T\](fn (e: T): T => e + other))` and alike, the form of `Matrix`'s own `+`, `-` and `scale` (`Library/FortressLibrary.fss:3132-3137`). `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, `Matrix`'s own bound, with `StandardMin[\T\]` or `StandardMax[\T\]` added for `MIN` and `MAX`. The eight at a `Vector[\T,n\]` are left out: section 4. The block's note on `-` (`Library/FortressLibrary.fsi:2875-2877`) now says that `-` is the only operator whose two orders differ, as the block holds sixteen.

**R-1263, `String`'s `||`** (`Library/FortressLibrary.fsi:2658-2660`). The api's trait `String` declares `opr ||(self, b:(Any,Any,Any,Any)):String` and the five- and six-element forms, the component's three (`Library/FortressLibrary.fss:4727-4732`). `FlatString`, compiled against the api, now implements them, and the compiled `println(a: Any)`'s `"" a` finds them.
~~~~

## [S3] explorations/compile-ladder/rung-library-small-integer-types/record.md, "For FACTS"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-small-integer-types/record.md#For FACTS'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 520 bytes, about 300 tokens.
Asked for, and where it is:
  doc:explorations/compile-ladder/rung-library-small-integer-types/record.md#For FACTS NOT FOUND: no such file: explorations/compile-ladder/rung-library-small-integer-types/record.md
Not found (1):

## [S4] explorations/compile-ladder/rung-library-small-integer-types/REPORT.md, "1. What changed and why"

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

## [S5] explorations/compile-ladder/rung-sizes-decided-once-more/record.md, "For FACTS"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-sizes-decided-once-more/record.md#For FACTS'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 504 bytes, about 300 tokens.
Asked for, and where it is:
  doc:explorations/compile-ladder/rung-sizes-decided-once-more/record.md#For FACTS NOT FOUND: no such file: explorations/compile-ladder/rung-sizes-decided-once-more/record.md
Not found (1): doc:exp

## [S6] SKEPTIC.md, "9. Fixes"

`facts-extract.sh 'doc:SKEPTIC.md#9. Fixes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 313 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#9. Fixes                                    NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#9. Fixes -> no such file: SKEPTIC.md

facts-extract: end of part 1 of 

## [S7] explorations/compile-ladder/rung-natives-hard/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-hard/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-natives-hard/REPORT.md:11-17, 3066 bytes, cut at 2500.

~~~~
## 1. What changed and why

P-58 has each native binding name a static helper of `nativeHelpers/`, checked against its helper from the step that moves it. For a binding over `NN32`, `NN64` or `Char`, walk already carries the declared type in a Java `int` or `long` (F-299), but the compiled checker reads every helper's `int` as `ZZ32` and `long` as `ZZ64`, except for six transfer helpers with fixed names (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:368-390`, `:493-504`; F-298). Question 2 of the batch record took the hard-set probe's way 2b at its default (`explorations/coordinator/CLIMB-BATCH-24.md:90-100`): the compiled path's rewrite composes the call with those six transfers, as the team's prelude does.

- **The rewrite** (`ProjectFortress/src/com/sun/fortress/compiler/BuiltinPrimitiveRewriter.java`, +95 −12). Each declaration is told its owner, the simple name of the enclosing trait or object, `""` for a generic one, `null` at the top level (`:75`, `:91`). `fn` records each argument's declared type by its simple name, `self` taking the owner's (`:113-127`). Where the string names exactly one public static method of that name and arity (`soleMethod`, `:196-206`), each argument whose helper parameter is an `int` or a `long` that `NamingCzar.fortressTypeForForeignJavaType` reads otherwise than the declared `NN32`, `NN64` or `Char` (`Character` in the compiler's prelude) is wrapped in the matching transfer, and so is the call where the declared result type differs from the reading of the helper's result (`transfer`, `:176-193`; `:135-157`). A position the helper's own name already reads at the declared type, as each transfer's, gets none. So `opr +(self,b:NN32):NN32 = builtinPrimitive("…unsignedIntOverflowingAdd")` is checked and compiled as `makeNN32FromZZ32(unsignedIntOverflowingAdd(makeZZ32FromNN32(self), makeZZ32FromNN32(b)))`. Walk is untouched: its repository has the rewrite off (F-298), and walk carries these types by the declaration (F-299).
- **The 76 strings**, each naming the binding's existing helper, line for line `explorations/compile-ladder/plan-24/probes/families-base.tsv`'s family H (a script read each of the 76 lines after the patch: 76 'ok'): value object `NN32`'s 20 (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:391-466`), trait `NN64`'s 17 (`Library/FortressLibrary.fss:917-984`), value object `Char`'s 39 (`FortressBuiltin.fss:612-722`). The library now has 97 bindings that name a helper, 36 in `FortressLibr
~~~~

## [S8] explorations/compile-ladder/rung-natives-hard/SKEPTIC.md, "The failure mode"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-hard/SKEPTIC.md#The failure mode'`

explorations/compile-ladder/rung-natives-hard/SKEPTIC.md:112-134, 1942 bytes.

~~~~
## The failure mode

The transfers are identities (`ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleUnsignedIntArith.java:230-231`), so the rewrite turns the checker's refusal of a binding over `NN32`, `NN64` or `Char` into a composition whatever the helper computes. SkHComp2, compiled:

    badLt(a:NN32, b:NN32):Boolean = builtinPrimitive("com.sun.fortress.nativeHelpers.simpleIntArith.intLT")
    badAdd(a:NN32, b:NN32):NN32 = builtinPrimitive("com.sun.fortress.nativeHelpers.simpleIntArith.intOverflowingAdd")
    … println("badLt(2^31, 1) = " badLt(h, one)) ; println("badAdd(2^31, 2^31) = " badAdd(h, h))   (h: NN32 = 2147483648)

On the old code, `old-fortress.sh … compile SkHComp2.fss` refuses it:

    Could not check call to function builtinPrimitive_simpleIntArith_intLT
    - (ZZ32, ZZ32)->Boolean is not applicable to an argument of type (NN32, NN32).
    File SkHComp2.fss has 2 errors.

On the new code, `bin/fortress compile SkHComp2.fss` and `bin/fortress run SkHComp2` give:

    compile rc=0
    badLt(2^31, 1) =  true
    FortressException: class fortress.CompilerBuiltin$IntegerOverflow with string Integer overflow

So a loud static error becomes a quiet value: `true` where the specification's order of `NN32` gives 2^31 > 1, and an `IntegerOverflow` where the `NN32` sum 2^32 does overflow, though as a signed sum. Walk already answers so (F-299). SkHWalk4, the same `badLt` under walk, prints 'badLt(2^31, 1) = true' and 'library 2^31 < 1 = false' on both codes. So the checker now reads such a binding as walk does. The guards, not the checker, show that each of the 76 names the unsigned helper. My reading of families-base.tsv, and the worker's 2,933 values and my 2,571, all old against new, show that it does.

This does not stop the rung. Way 2b is the team's device, taken by Question 2 (`explorations/coordinator/CLIMB-BATCH-24.md:90-100`). I added the sentence to the record's FACTS hand-over.
~~~~

## [S9] explorations/compile-ladder/rung-natives-remainders/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-remainders/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-natives-remainders/REPORT.md:11-29, 3696 bytes, cut at 2500.

~~~~
## What changed and why

R-336 and R-848: under walk, the ten bindings of `REM` and `MOD` on the five integer types named glue classes that divide with no zero test (`interpreter/glue/prim/Int.java:130-134`, `:158-162`; `Long.java:144-148`, `:170-174`; `NN32.java:137-141`, `:164-169`; `UnsignedLong.java:138-142`, `:164-169`; `BigNum.java:164-168`, `:200-208`), so a zero divisor ended the run with a Java `ArithmeticException`, which walk makes a `ProgramError` that no `catch` takes (F-24). P-58 has each binding name a static helper of `nativeHelpers/`, which both paths call; a helper's raise of `fortress.CompilerBuiltin$DivisionByZero` reaches a Fortress `catch` as the library's `DivisionByZero` (F-24), as `DIV` on the same five types already does (F-306, F-308).

The change is the planner's `explorations/compile-ladder/plan-25/probes/rung-R.patch`, applied with `git apply`, its five source comments rewritten (decision 1):

- Ten helpers, each pair right after its class's overflowing division helper (fork 2), each raising `fortress.CompilerBuiltin$DivisionByZero` at a zero divisor and computing every other value as the glue class it replaces (fork 4):
  - `simpleIntArith.intRem` (`a % b`) and `intMod` (`Math.floorMod`), `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleIntArith.java:84-94`;
  - `simpleLongArith.longRem` and `longMod`, the same at `long`, `simpleLongArith.java:84-94`;
  - `simpleUnsignedIntArith.unsignedIntRem` and `unsignedIntMod`, both `Integer.remainderUnsigned`, `simpleUnsignedIntArith.java:67-76`;
  - `simpleUnsignedLongArith.unsignedLongRem` and `unsignedLongMod`, both `Long.remainderUnsigned`, `simpleUnsignedLongArith.java:80-89`;
  - `simpleArbitraryPrecisionArith.rem` (`BigInteger.remainder`) and `mod` (`BigInteger.mod`, negated through the divisor's absolute value where the divisor is negative, as `BigNum$Mod`), `simpleArbitraryPrecisionArith.java:47-58`.
- Ten strings moved, each one line: trait `ZZ32`'s `REM` and `MOD` (`Library/FortressLibrary.fss:781`, `:783`) to `simpleIntArith.intRem` and `intMod`; trait `ZZ64`'s (`:874`, `:876`) to `simpleLongArith.longRem` and `longMod`; trait `NN64`'s (`:957`, `:959`) to `simpleUnsignedLongArith.unsignedLongRem` and `unsignedLongMod`, through the `NN64` transfers (F-308); trait `ZZ`'s (`:1054`, `:1056`) to `simpleArbitraryPrecisionArith.rem` and `mod`; value object `NN32`'s (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:441`, `:443`) to `simpleUnsignedIntArith.unsignedIntRem`
~~~~

## [S10] explorations/compile-ladder/rung-natives-integers/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-integers/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-natives-integers/REPORT.md:11-26, 3902 bytes, cut at 2500.

~~~~
## What changed and why

P-58 has each native binding's string name a static helper of `nativeHelpers/`, step by step, checked by the compiled checker from the step that moves it; F-299 has walk load such a string beside its glue classes and raise a helper's `DivisionByZero` or `IntegerOverflow` as the library's own. This rung moves the next 36, in `Library/FortressLibrary.fss` only, one string per binding, the planner's `explorations/compile-ladder/plan-24/probes/rung-Z.patch` taken as it is (`git apply` on the base, 36 lines changed for 36):

- trait `ZZ64` (`:831-905`), 20: `=` and `<` on `simpleLongArith.longEQ` and `longLT`; the prefix `-` and `DOTMINUS` on `longOverflowingNeg` and `longWrappingNeg`; `+`, `DOTPLUS`, the infix `-` and `DOTMINUS` on `longOverflowingAdd`, `longWrappingAdd`, `longOverflowingSub` and `longWrappingSub`; `DOT`, `TIMES` and juxtaposition on `longOverflowingMul`, `DOTTIMES` on `longWrappingMul`; `DIV` on `longOverflowingDiv`; `BITAND`, `BITOR`, `BITXOR` and `BITNOT` on `longBitAnd`, `longBitOr`, `longBitXor` and `longBitNot`; `narrow` on `simpleIntArith.longWrappingToInt`; `unsigned` on `simpleUnsignedLongArith.makeNN64FromZZ64WithSpecialCompilerHackForNN64ResultType`; `big` on `simpleArbitraryPrecisionArith.makeZZfromZZ64`.
- trait `ZZ` (`:1007-1076`), 16, all of `simpleArbitraryPrecisionArith`: `=` on `eq`; the prefix `-` and `DOTMINUS` on `neg`; `+` and `DOTPLUS` on `add`; the infix `-` and `DOTMINUS` on `sub`; `DOT`, juxtaposition, `TIMES` and `DOTTIMES` on `mul`; `DIV` on `div`; `BITAND`, `BITOR`, `BITXOR` and `BITNOT` on `and`, `oor`, `xor` and `not`.

28 helpers in all. Left on their glue classes, as the brief has them: `ZZ64`'s `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE` (rung K), `LSHIFT`, `RSHIFT`, `^` and `partitionL` (`:873-899`); `ZZ`'s `cmp`, `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE`, `LSHIFT`, `RSHIFT`, `shift`, `^`, `narrow` and `widen` (`:1020-1084`). None of the 36 is left on its glue class.

`longOverflowingDiv` raises `fortress.CompilerBuiltin$DivisionByZero` at a zero divisor (`ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleLongArith.java:78-82`), and so does `div` (`simpleArbitraryPrecisionArith.java:42-45`); walk's loader raises that as the library's `DivisionByZero` (`ProjectFortress/src/com/sun/fortress/interpreter/glue/StaticNativeApp.java:186-192`). So `ZZ64`'s and `ZZ`'s `DIV` by zero now throw `DivisionByZero`, which a `catch` sees, as the specification says. The glue classes they replace divide with
~~~~

## [S11] explorations/compile-ladder/rung-natives-divisors/REPORT.md, "1. What changed and why"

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

## [S12] explorations/reviews/value-types-overview-2026-12-17.md, "Receipts"

`facts-extract.sh 'doc:explorations/reviews/value-types-overview-2026-12-17.md#Receipts'`

explorations/reviews/value-types-overview-2026-12-17.md:422-501, 13225 bytes, cut at 2500.

~~~~
## Receipts

The commands ran from `/home/user/fortress` unless they say otherwise. `$T` is `explorations/coordinator/tools/facts-extract.sh`. S is the scratch folder `/tmp/claude-0/s/942566632896/scratchpad/vt`, which is not kept; each probe's source is quoted whole enough here to run again.

**Probe P1: `SEQV`'s field reader on flat `double` fields.** Source `S/src/com/sun/fortress/nativeHelpers/NaNFieldProbe.java`: a class `Flat implements ValueObjectMark` with `final double re, im`; `nan1 = Double.longBitsToDouble(0x7ff8000000000001L)`, `nan2 = ...0002L`; it prints `equalityRule.sEquiv(new Flat(nan1, 0.0), new Flat(nan2, 0.0))` and `equalityRule.sEquiv(new Flat(0.0, 0.0), new Flat(-0.0, 0.0))`. Command: `B=/home/user/fortress/ProjectFortress/build; javac -cp $B -d classes src/com/sun/fortress/nativeHelpers/NaNFieldProbe.java; java -cp classes:$B com.sun.fortress.nativeHelpers.NaNFieldProbe`. Output:

    raw bits differ: true
    Double.equals(nan1, nan2): true
    sEquiv(Flat(nan1,0), Flat(nan2,0)): true
    sEquiv(Flat(0.0,0), Flat(-0.0,0)): false

A first version also called `FRR64.make(nan1)`; it stopped with `java.lang.Error: No class fortress.CompilerBuiltin$RR64 for the type RR64`, since `default_repository/caches/bytecode_cache` is empty (`ls` printed nothing). The build's `equalityRule.class` is dated 2026-12-12, after the source's last change, commit `a26e74f5c8` of 2026-11-09 (`stat`; `git log -1 -- .../equalityRule.java`).

**Probe P2: sub-word storage and half-precision floats on this JDK.** Sources `S/jsrc/SubWordProbe.java`, `F16Hot.java`, `F16Ops.java`. `java -version`: `openjdk version "25.0.5.1" 2026-11-17`. `java -cp jclasses SubWordProbe` and the same with `--add-modules jdk.incubator.vector`, lines chosen:

    ARRAY_BYTE_INDEX_SCALE = 1
    ARRAY_SHORT_INDEX_SCALE = 2
    ARRAY_INT_INDEX_SCALE = 4
    ARRAY_DOUBLE_INDEX_SCALE = 8
    Float.floatToFloat16(1.0f) = 0x3c00
    bfloat16 of 1.00390625f by round-to-nearest-even = 0x3f80 (16256)
    jdk.incubator.vector.Float16 present: jdk.incubator.vector.Float16
    jdk.incubator.vector.Float16Vector: java.lang.ClassNotFoundException: jdk.incubator.vector.Float16Vector

`javap -c -cp jclasses SubWordProbe`, for `b[i] = (byte)(b[i] + 1)` and its `short` twin: `baload`, `iconst_1`, `iadd`, `i2b`, `bastore`; `saload`, `iconst_1`, `iadd`, `i2s`, `sastore`.
`java -XX:+UnlockDiagnosticVMOptions -XX:+PrintIntrinsics -cp jclasses F16Hot` (a loop of 5,000,000 round trips), lines chosen:

    @ 
~~~~

## [S13] explorations/compile-ladder/rung-natives-shift-power/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-shift-power/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-natives-shift-power/REPORT.md:9-43, 5927 bytes, cut at 2500.

~~~~
## What changed and why

Each of the 16 declarations keeps its public header over `AnyIntegral` and its api line, converts its count or exponent in Fortress, and calls a public bare `builtinPrimitive` binding at the narrow header, which the api now declares beside it (P-162, the public spelling, fork I1). No stage refused a pair, so no bare half takes the private spelling. Commits: `c17db57e0` (the two tests), `e46dd6f40` (the edit), `baa3a18fb` (`ZZ`'s left shift onto the existing `shiftLeft`, finding 4 of `record.md`).

The bindings, each with its narrow header and its helper's Java signature:

| type | declaration over `AnyIntegral` | bare binding | helper | new? |
|---|---|---|---|---|
| `ZZ32` | `LSHIFT` (`FortressLibrary.fss:847`) | `opr LSHIFT(self,b:ZZ32):ZZ32` (`:845`) | `simpleIntArith.intBitLeftShift(int,int):int` (`simpleIntArith.java:369`) | existing |
| `ZZ32` | `RSHIFT` (`:850`) | `opr RSHIFT(self,b:ZZ32):ZZ32` (`:848`) | `simpleIntArith.intBitRightShift(int,int):int` (`:374`) | existing |
| `ZZ32` | `^` (`:855`) | `opr ^(self, b:ZZ32):ZZ32` (`:853`) | `simpleIntArith.intPower(int,int):int` (`:450`) | new |
| `ZZ64` | `LSHIFT` (`:943`) | `opr LSHIFT(self,b:ZZ64):ZZ64` (`:941`) | `simpleLongArith.longBitLeftShift(long,long):long` (`simpleLongArith.java:343`) | existing |
| `ZZ64` | `RSHIFT` (`:946`) | `opr RSHIFT(self,b:ZZ64):ZZ64` (`:944`) | `simpleLongArith.longBitRightShift(long,long):long` (`:348`) | existing |
| `ZZ64` | `^` (`:951`) | `opr ^(self, b:ZZ32):ZZ64` (`:949`) | `simpleLongArith.longPower(long,int):long` (`:403`) | new |
| `NN64` | `LSHIFT` (`:1029`) | `opr LSHIFT(self,b:ZZ64):NN64` (`:1027`) | `simpleUnsignedLongArith.unsignedLongBitLeftShift(long,long):long` (`simpleUnsignedLongArith.java:288`) | new |
| `NN64` | `RSHIFT` (`:1032`) | `opr RSHIFT(self,b:ZZ64):NN64` (`:1030`) | `simpleUnsignedLongArith.unsignedLongBitRightShift(long,long):long` (`:293`) | new |
| `NN64` | `^` (`:1037`) | `opr ^(self, b:ZZ32):NN64` (`:1035`) | `simpleUnsignedLongArith.unsignedLongPower(long,int):long` (`:300`) | new |
| `ZZ` | `LSHIFT` (`:1129`) | `opr LSHIFT(self, b:ZZ32): ZZ` (`:1127`) | `simpleArbitraryPrecisionArith.shiftLeft(BigInteger,int):BigInteger` (`simpleArbitraryPrecisionArith.java:111`) | existing |
| `ZZ` | `RSHIFT` (`:1132`) | `opr RSHIFT(self, b:ZZ32): ZZ` (`:1130`) | `simpleArbitraryPrecisionArith.bigBitRightShift(BigInteger,int):BigInteger` (`:185`) | new |
| `ZZ` | `shift` (`:1135`) | `shift(self, k:ZZ32): ZZ` (`:1133`) | `si
~~~~

## [S14] explorations/compile-ladder/rung-integer-conversions/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-integer-conversions/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-integer-conversions/REPORT.md:14-73, 6542 bytes, cut at 2500.

~~~~
## What changed and why

P-161, option 6, whole, and P-169's eight numeral bindings.

**The 25 getters**, each declared in the api at the component's header, each a getter before the type's methods:

| type | asZZ32 | asZZ64 | asNN32 | asNN64 | asZZ |
|---|---|---|---|---|---|
| ZZ32 (`FortressLibrary.fss:771-775`, `.fsi:568-572`) | `= self` | `widen(self)` | Fortress, raises below 0 | Fortress, raises below 0 | `big(self)` |
| ZZ64 (`.fss:877-883`, `.fsi:644-648`) | helper `simpleIntArith.longOverflowingToInt` | `= self` | helper `simpleUnsignedIntArith.longOverflowingToUnsignedInt` | Fortress, raises below 0 | `big(self)` |
| NN32 (`FortressBuiltin.fss:430-437`, `.fsi:135-139`) | Fortress, raises at 2^31 and up | `signed(widen(self))` | `= self` | `widen(self)` | `big(self)` |
| NN64 (`.fss:983-994`, `.fsi:500-504`) | Fortress, raises at 2^31 and up | Fortress, raises at 2^63 and up | helper `simpleUnsignedIntArith.longOverflowingToUnsignedInt` | `= self` | `big(self)` |
| ZZ (`.fss:1096-1102`, `.fsi:719-723`) | `self.asZZ64.asZZ32` | helper `simpleArbitraryPrecisionArith.bigOverflowingToLong` (new) | `self.asNN64.asNN32` | helper `simpleArbitraryPrecisionArith.bigOverflowingToUnsignedLong` (new) | `= self` |

So 5 identities, 7 equal to the coercions (each the coercion's own one-call body), and 13 that can raise: 6 Fortress bodies, a sign or range test and `throw IntegerOverflow` around the low-bits form, as QQ's `truncate` throws `DivisionByZero`; 3 on the existing checked helpers of fork V1; 2 on new helpers; 2 compositions over them. The Java signatures: `public static int longOverflowingToInt(long l)` (`simpleIntArith.java:106`), `public static int longOverflowingToUnsignedInt(long l)` (`simpleUnsignedIntArith.java:87`), and the new `public static long bigOverflowingToLong(BigInteger a)` and `public static long bigOverflowingToUnsignedLong(BigInteger a)` (`simpleArbitraryPrecisionArith.java:148`, `:154`), which raise `fortress.CompilerBuiltin$IntegerOverflow` as the other helpers do. Walk carries ZZ in BigInteger, ZZ64 and NN64 in long, NN32 in int; the compiled rewrite passes an NN32 or NN64 result through its transfer helper.

**The four bitsAs getters**: bitsAsNN32 of ZZ32 and bitsAsNN64 of ZZ64 are `unsigned(self)`, bitsAsZZ32 of NN32 and bitsAsZZ64 of NN64 `signed(self)` (`FortressLibrary.fss:776`, `:884`, `:995`; `FortressBuiltin.fss:438`).

**The low-bits names, newly declared** (fork V5, option 1's nine): narrow and unsigned of NN32 `= self`
~~~~

## [S15] rung-array-store/REPORT.md, "Decisions"

`facts-extract.sh 'doc:rung-array-store/REPORT.md#Decisions'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 362 bytes, about 300 tokens.
Asked for, and where it is:
  doc:rung-array-store/REPORT.md#Decisions                   NOT FOUND: no such file: rung-array-store/REPORT.md
Not found (1): doc:rung-array-store/REPORT.md#Decisions -> no such file: rung-array-

## [S16] explorations/compile-ladder/rung-array-store/REPORT.md, "What changed and why"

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

## [S17] explorations/perf-probes/unboxed-store/REPORT.md, "2. The ways"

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

## [S18] Specification/basic/expressions/literals.tex, "Literals"

`facts-extract.sh 'doc:Specification/basic/expressions/literals.tex#Literals'`

Specification/basic/expressions/literals.tex:12-400, 22739 bytes, cut at 2500.

~~~~
\section{Literals}
\seclabel{literals}

\note{We need to check whether the various types and values defined in this section are still correct.}

\begin{Grammar}
\emph{LiteralExpr} &::=& \texttt{(} \texttt{)}\\
&$|$& \emph{NumericLiteralExpr}\\
&$|$& \emph{CharLiteralExpr}\\
&$|$& \emph{StringLiteralExpr}\\
\end{Grammar}

Fortress provides boolean literals, \TYP{()} literal, character literals,
string literals, and numeric literals.  Literals are values; they do not
require evaluation.

\note{From here, copied from F1.0$\beta$.}

The literal \VAR{false} has type
\EXP{\TYP{BooleanLiteral}\llbracket\VAR{false}\rrbracket}.
The literal \VAR{true} has type
\EXP{\TYP{BooleanLiteral}\llbracket\VAR{true}\rrbracket}.
\note{And these are the only values of those types.}

The literal \EXP{()} is the only value with type \TYP{()}.
Whether any given occurrence of \TYP{()} refers to the value \EXP{()} or
to the type \TYP{()} is determined by context.

A character literal has type \TYP{Character}.
Each character literal consists of an abstract character in
\unicode~\cite{Unicode},
enclosed in single quotation marks (for example, `\txt{a}', `\txt{A}',
`\txt{\$}', `\txt{$\alpha$}', `\txt{$\oplus$}').
\marginnote{This is not true: Character literals include ``\b'' and
``LATIN CAPITAL A'', which do not ``consist of'' an abstract character enclosed in
single quotation marks.  I think it's better to remove most of this discussion and
direct the reader to the relevant section of Lexical Structure.
This section should be about {\bf semantics} of literals:
their values and types.}
The single quotes may be either true typographical ``curly'' single quotation marks
or a pair of ordinary apostrophe characters (for example, \txt{'a'}, \txt{'A'}, \txt{'\$'}, \txt{'$\alpha$'}, \txt{'$\oplus$'}).
See \secref{preprocessing-character-literals} for a description of how names of
characters may be used rather than actual characters within character literals,
for example `\txt{APOSTROPHE}' and `\txt{GREEK\_CAPITAL\_LETTER\_GAMMA}'.

A string literal has type \TYP{String}.
Each string literal is a sequence of \unicode\ characters enclosed in double
quotation marks (for example,
``\txt{Hello, world!}'' or ``\txt{$\pi\thinspace r^2$}'').
\marginnote{Again, I think this paragraph should mostly be eliminated and replaced with a pointer to the relevant section of Lexical Structure.

Here's a sentence I wrote as a replacement:
``A string literal (i.e., a sequence of characters enclosed in double quot
~~~~

## [S19] explorations/compile-ladder/rung-literal-fold/REPORT.md, "What changed and why"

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

## [S20] explorations/compile-ladder/rung-natives-float/REPORT.md, "Defects, each with its home"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-float/REPORT.md#Defects, each with its home'`

explorations/compile-ladder/rung-natives-float/REPORT.md:111-115, 2049 bytes.

~~~~
## Defects, each with its home

- **R-862**: on the compiled path a numeral with a radix point becomes its `RR64` by two or three roundings: `CodeGen.forFloatLiteralExpr` emits `intPart.doubleValue() + numerator.doubleValue() / Math.pow(denomBase, denomPower)` into `FFloatLiteral.make(double)` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1994-2004`), where `make(String)`, whose `Double.valueOf` rounds once (`ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/FFloatLiteral.java:44-46`), has no caller. Home 2: `ProjectFortress/compiler_tests/XXXFloatNumeralOneRounding.fss` with `FloatNumeralOneRoundingLink.test` and `XXXFloatNumeralOneRounding.test`, `x: RR64 = 0.9999999999999999` then `assert(x < 1.0, …)`. Shown through `junit.sh` as it is ('REACHED', 'FAIL:  0.9999999999999999 rounds to the double below 1.0', 'Saw expected failure (Exit code != 0)', 'OK (2 tests)') and red with the numeral `0.99999999999999` for one run, then restored ('PASS', 'Did not see expected failure', 'Tests run: 2,  Failures: 1'). Under walk the program passes: walk keeps a radix-ten numeral's text (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/FFloatLiteral.java:26-41`); by reading, walk sums the same way for another radix (`:30`). Paths: compiled.
- **R-863**: the specification's sentence on a floating-point division by zero, "a NaN value according to the rules of IEEE 754" (`Specification/basic/operators/opr-overview.tex:167-168`), against IEEE 754's infinity for a nonzero dividend, which both paths give (walk: `ValFloat`, '2.5/0.0' 'Infinity', '2.5/-0.0' '-Infinity' on both codes; compiled: the guard's first draft, `dDiv(1.0, 0.0)` 'Infinity' and `dDiv(1.0, -0.0)` the negative infinity, passing on the base) and the team's `Constants` and `realArith` rely on. Home 3: `CONTESTED` row, reproducer `ProjectFortress/tests/realArith.fss`. Paths: both.
- Walk's loader refusing a declared `Float` (`StaticNativeApp.java:47-58` at b0f6cd6b7): home 1, repaired, `NativeHelperFloatCarriedWalk`.
~~~~

## [S21] explorations/compile-ladder/rung-compiled-cell-access-emitter/record.md, "FACTS"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-cell-access-emitter/record.md#FACTS'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 516 bytes, about 300 tokens.
Asked for, and where it is:
  doc:explorations/compile-ladder/rung-compiled-cell-access-emitter/record.md#FACTS NOT FOUND: no such file: explorations/compile-ladder/rung-compiled-cell-access-emitter/record.md
Not found (1): d

## [S22] explorations/compile-ladder/fix-deterministic-compile/NAMES.md, "3. Before and after"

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

## [S23] explorations/compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md, "3. Is it correct?"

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

## [S24] explorations/compile-ladder/fix-deterministic-compile/TASKS.md, "3. Before and after"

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

## [S25] explorations/compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md, "3. Is it correct?"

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

## [S26] explorations/compile-ladder/fix-deterministic-compile/REPORT.md, "6. Before and after (step 3)"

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

## [S27] explorations/compile-ladder/fix-deterministic-compile/SKEPTIC.md, "3. Correctness"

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

## [S28] explorations/compile-ladder/fix-deterministic-compile/CHECKER.md, "5. Before and after"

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

## [S29] explorations/compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md, "4. Correctness"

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

## [S30] explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md, "4. R-996's measure, before and after"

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

## [S33] explorations/reviews/compiler-architecture-review-2026-12-14.md, "3.3 The result"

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

## [S34] explorations/java-baseline/REPORT.md, "6. Fork/join: the baseline in the shape of the library and the compiled runtime"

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

## [S35] explorations/compile-ladder/rung-label-exit/REPORT.md, "What changed and why"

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

## [S36] explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md, "What changed and why"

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

## [S37] explorations/compile-ladder/rung-first-run-one-library/REPORT.md, "The design as built (a point to report)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-first-run-one-library/REPORT.md#The design as built (a point to report)'`

explorations/compile-ladder/rung-first-run-one-library/REPORT.md:17-25, 4795 bytes, cut at 2500.

~~~~
## The design as built (a point to report)

- **The second set and how the class path chooses it.** `ProjectFortress/src-one` holds `FBoolean`, `FCharacter`, `FJavaString` (payload classes over `boolean`, `int`, `String`), `FJavaBufferedReader`, `FJavaBufferedWriter`, `FJavaArrayStore`, `FJavaRR64ArrayStore` (each over the one library's trait, its Java value in a field), `FValue`, `MutableFValue` and `FException` (the first set's, `asString` typed at `FValue`), `LibraryNames`, and `fortress/FortressLibrary.java`, a stub of the four traits that those classes extend. `ant compileAll` compiles it into `ProjectFortress/build-one` after the first set, and whole again when the first set changed (`build.xml:853-872`); the stamp of the implementation and the sources' fingerprint cover both folders (`build.xml:402`, the two macros), and `ant clean` deletes it. `bin/fortress_classpath:27-39` puts `build-one` before `build` where `FORTRESS_LIBRARY=one`, so the compile, the run (`bin/run_classpath` builds on it) and `junit.sh` pick it; the onelibrary track's JVM takes it by `fastTrack`'s new attribute `classesFirst` (`build.xml:1236-1251`, `:1180`, `:1310`). At a run the jars come first (`bin/run_classpath`), so the stub's classes give way to `FortressLibrary`'s.
- **The payload table's rows** (`NamingCzar.java:637-655`): the prelude's seven as before, and `FortressLibrary`'s `ZZ32`, `ZZ64`, `ZZ`, `NN64`, `RR64`, `FortressBuiltin`'s `NN32`, `RR32`, `Boolean` (payload `Z`), `Char` (`I`), and `FlatString`'s `FlatString` (`Ljava/lang/String;`). A lookup answers only a row of the library that the compile reads, FlatString counted as one of the one library's apis under the selection (`:661-675`).
- **The carried types' rows** (`NamingCzar.java:612-624`): under the selection only, since each row also enters the bare name: `FortressLibrary`'s five numbers, `JavaBufferedReader`, `JavaBufferedWriter`, `JavaArrayStore`, `JavaRR64ArrayStore`, `FortressBuiltin`'s `Char` and `FlatString`'s `FlatString` (`Boolean`, `NN32`, `RR32` are `fortLib`'s rows there). The run's copy is `runtimeSystem/Naming.java:307-322`, keyed by library. A carried parent of an `extends` clause is named by its interface (`NamingCzar.java:911`), for `FortressBuiltin`'s private objects below `JavaArrayStore` and `JavaBufferedReader`.
- **The names that the second set's LibraryNames gives** (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/LibraryNames.java`): `fortress.FortressBuiltin$NN32`, `
~~~~

## [S38] explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-one-library-walls/REPORT.md:11-20, 5597 bytes, cut at 2500.

~~~~
## What changed and why

The rows, one at a time, each with its test first and its own commit:

1. **R-1138, a narrowing bridge's target (4bf04e027).** `generateForwardingFor` computed both the source's and the target's descriptor through `inst`, the instance of the inherited declaration's trait. For the narrowing bridge the target is the type's own declaration, whose types name the type's own static parameters; where the parent names a static parameter as the type names one of its own, `inst` replaced the type's own: `Vc[\T\] extends Ar[\T\]`, `Ar[\T\] extends Par[\Ar[\T\], T\]`, so `Par`'s `T ↦ Ar[\T\]` turned `Vc`'s `tab(f: ZZ32 -> T): Vc[\T\]` into `tab(Arrow⟦ZZ32,Ar⟦ZZ32⟧⟧): Vc⟦Ar⟦ZZ32⟧⟧`. `generateForwardingFor` now takes the target's instance as a parameter of its own (`CodeGen.java:815-829`, `:873-881`); the seven-argument form passes `inst` for both, as before, and the narrowing bridge passes `null` (`:1756`).
2. **R-1137, a closure's `self` through a trait (02f54d94a).** A generic method compiles to a generic function whose first parameter, `self`, has the static parameter `☝`, the type of `self` at the call; its class's `apply` casts that argument to the declaring trait's or object's class and the body's method takes it so (`generateGenericFunctionClass`, `forceCastParam0InApply`). The body's variable for `self` kept the type `☝`, so a closure that captured `self` took `☝` as a static parameter and a field at `☝`: called through `p: Gen[\ZZ32\]`, the field held a `Gen⟦ZZ32⟧`, and the closure's `invokevirtual Holder.g` failed verification. `GenericMethodBodyMakerFnDecl` now takes the declaring type and gives it to `self`'s parameter in the body (`CodeGen.java:2918-2955`), from `generateGenericMethod` with `STypesUtil.declToTraitType(currentTraitObjectDecl)` (`:3053`), the type `addSelf` gives `self` in a method without static parameters. The closure then holds `self` at the object's class, the method body's own type for it (javap of the probe `GenSelfDirect`: `the_function(GenSelfDirect$Holder, ...)` after `apply`'s `checkcast GenSelfDirect$Holder`).
3. **R-1149, a getter's narrower answer (3df9704c1).** `dumpOverloadedMethodChaining` classifies each declaration of `toConsider` against the type's own and writes a narrowing bridge where the own narrows it. `toConsider` (`STypesUtil.properlyInheritedMethodsNotIdenticallyCovered`) drops a declaration that another inherited one covers at the same parameter types, and the
~~~~

## [S39] explorations/compile-ladder/rung-walk-load-check-second/record.md, "For FACTS"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-load-check-second/record.md#For FACTS'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 500 bytes, about 300 tokens.
Asked for, and where it is:
  doc:explorations/compile-ladder/rung-walk-load-check-second/record.md#For FACTS NOT FOUND: no such file: explorations/compile-ladder/rung-walk-load-check-second/record.md
Not found (1): doc:explo

## [S40] explorations/compile-ladder/rung-walk-load-check-overloads/REPORT.md, "1. What changed and why"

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

## [S41] explorations/compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md, "Fixes, corrections and rows"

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

## [S42] explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md:25-37, 5718 bytes, cut at 2500.

~~~~
## 1. What changed and why

**R-780 (fb556b23c).** An object holds a trait's two generic functional methods `which[\T extends Shape\](self, x: T)` and `which[\U extends Round\](self, x: U)` as two symbolic instances in one overloaded method (`Constructor.java:388`). The load check reads such a pair in `methodPairValid`, which asks walk's inference whether an instance of one holds the other's declared domain (`methodInstanceHolding`). A method's declared domain, and the arguments that a call of it passes, hold no `self` (`MethodClosure.adjustParameterList`); the generic method's parameters, as the inference reads them, held it (`GenericMethod.getParams`). The inference matched the untyped `self` against the first type and threw: a run with a debug print in `methodInstanceHolding` showed `ts=[T@...:15:1-37] ex=...GenericTraitFunctionalMethodsNestedWalk.fss:11:7-10` for both. By reading, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java:1053-1056` raises 'Parameter needs type for generic resolution' there. So the pair was not read, and the parameter check refused it. `GenericMethod.getParams` (`GenericMethod.java:213-222`) now leaves out a functional method's `self`, as its instances' parameters do. The same inference serves a call: `FunctionalMethod.getApplicableClosure` asks the object's overloaded method, which infers each symbolic instance from the call's arguments, `self` removed (`OverloadedFunction.bestMatchInternal`, `genericOf`). So the fix makes the load check read the pair and the call choose among the two. It also fixes R-1123, whose call failed there (section 6).

**R-1139 (8fa7cfed3).** `object Both extends { Ta, Tb }` inherits `tb[\U extends Number\](y: U)` from `Ta` and `tb[\U extends ZZ32\](y: U)` from `Tb`. `methodPairValid` compared the two without their receivers, found `Tb`'s inside `Ta`'s, and read the pair as valid by the Return Type Rule. The Meet Rule for Dotted Methods reads a dotted method with the trait that provides it (`Specification/advanced/overloading.tex:417-430`): neither `(Ta, U extends Number)` nor `(Tb, U extends ZZ32)` is below the other. `methodPairValid` (`OverloadedFunction.java:1132-1157`) now reads each symbolic instance with its receiver, the type that declares it (`MethodClosure.getDefiner`): one declared domain lies inside the other only where its receiver is below the other's. A pair neither inside the other is refused in the name of the Meet Rule. Walk's message: 'Overloading of tb[
~~~~

## [S43] SKEPTIC.md, "Defects my programs measured"

`facts-extract.sh 'doc:SKEPTIC.md#Defects my programs measured'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 333 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Defects my programs measured                NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Defects my programs measured -> no such file: SKEPTIC.md

facts-extrac

## [S44] explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md, "2. The mechanism, in small programs"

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

## [S45] explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md, "Programs run old against new"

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

## [S46] explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md:27-39, 6902 bytes, cut at 2500.

~~~~
## What changed and why

**R-1171, the read at the pair's elements.** The read `m[i,j]` names `_{_}(FZZ32, FZZ32)` on the receiver's class, the compiled convention for a parameter of a declared tuple type (F-378). `Array2` fixes `ReadableArray`'s index at `(ZZ32,ZZ32)` by its `extends` clause, so `ReadableArray`'s `opr[i:I]` is the boxed `_{_}(Tuple⟦FZZ32,FZZ32⟧)` there, and the class loader writes the method at the elements only in a class that it instantiates at a tuple, never in an interface (`Instantiater.visitMethod`, `runtimeSystem/Instantiater.java:119-165`). The base's interface `Array2⟦T,b0,s0,b1,s1⟧` holds no `_{_}(FZZ32, FZZ32)` (javap of the base's `fortress.FortressLibrary.jar`), and its dispatch method `_{_}(Any)` calls one in its pair arm. `tupleElementsMethods` (`CodeGen.java:1421`) gives, for each dotted method without static parameters of its own, of one parameter whose declared type is no tuple type and whose instance in the trait or object is a tuple, where no declaration of the name that the type has takes the tuple's elements (so `Array2`'s own `offset(t1:(ZZ32,ZZ32))` keeps its own method), a method at the elements that makes the tuple (`makeTupleOfSpecifiedType`) and calls the boxed method on `self`: abstract in the trait's interface (`forTraitDecl`, `:6644`), with a body in each class that does not reach the declaration through its first supertrait (`dumpMethodChaining`, `:1130`), so `Matrix`'s class, which extends `AnyMatrix`'s, writes it, and `__DefaultMatrix` and a program's `PView` inherit it. Every method is a bridge of `CodeGenClassWriter` (a class's own method of the name and descriptor wins).

**R-1363, the plain narrowing bridge.** `ReadableArray1` extends `{ Indexed1, Rank1, ReadableArray }`, so `Array1`'s class extends `Indexed1`'s and reaches neither `ReadableArray`'s class, which holds `Indexed _{_}(TrivialOpenRange)`, nor `Array`'s, which holds `ReadableArray _{_}(TrivialOpenRange)`; `Array`'s `opr[r:Range[\I\]]:=` reads `a[#]` through `Indexed` (`Library/FortressLibrary.fss:2466-2470`). `laterSupertraitBridges` (`CodeGen.java:1335`) now writes a third kind beside the generic narrowing finder and the tuple-joining bridge: where the lowest declaration below `d` at `d`'s parameter types is not reached through the first supertrait and narrows `d`'s return type, a trait type of another name strictly below `d`'s (`narrowsReturnType`, `:1394`), the forwarder from `d`'s descriptor to it. With it, the test's run passe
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

## [S48] explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md, "Defects and their homes"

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

## [S49] Specification/basic/objects.tex, "Object Declarations"

`facts-extract.sh 'doc:Specification/basic/objects.tex#Object Declarations'`

Specification/basic/objects.tex:83-262, 7625 bytes, cut at 2500.

~~~~
\section{Object Declarations}
\seclabel{object-decls}

\note{The \KWD{transient} modifier and varargs parameters are eliminated.}

\note{What does it mean to have an invariant on an object?

Christine: The easy answer is that on entrance and exit of every method the invariant is true. Unfortunately I could be in the middle of a method with the invariant violated and want to call another method.

Guy: One might argue that invariants should hold on entry and exit of methods that appear in the API. This can be approximated as: invariants must hold before and after every method that is not marked private.

Need a more concrete proposal.

Does the modifier \KWD{atomic} on a functional check its contract also?
}

\begin{Grammar}
\emph{ObjectDecl}  &::=& \option{\emph{ObjectMods}}
\emph{ObjectHeader} \option{\emph{GoInAnObject}} \KWD{end}
\options{\option{\KWD{object}} \emph{Id}} \\

\emph{ObjectHeader} &::=& \KWD{object} \emph{Id}
\option{\emph{StaticParams}} \option{\emph{ObjectValParam}}
\option{\emph{ExtendsWhere}} \emph{FnClauses} \\

\emph{ObjectMods} &::=& \emph{TraitMods}\\

\emph{ObjectValParam} &::=& \texttt( \option{\emph{ObjectParams}} \texttt) \\

\emph{ObjectParams}
&::=&
(\emph{ObjectParam} \EXP{,})$^*$ \options{\emph{ObjectVarargs} \EXP{,}}
      \emph{ObjectKeyword}(\EXP{,}\emph{ObjectKeyword})$^*$\\
&$|$&
(\emph{ObjectParam} \EXP{,})$^*$ \emph{ObjectVarargs}\\
&$|$& \emph{ObjectParam} (\EXP{,} \emph{ObjectParam})$^*$\\

\emph{ObjectVarargs} &::=& \KWD{transient} \emph{Varargs}\\

\emph{ObjectKeyword} &::=& \emph{ObjectParam}\EXP{=}\emph{Expr}\\

\emph{ObjectParam} &::=&
 \option{\emph{ParamFldMods}}
 \emph{Param} \\
&$|$& \KWD{var} \KWD{transient} \emph{ParamWType} \\
&$|$& \option{\KWD{transient}} \KWD{var} \emph{ParamWType} \\
&$|$& \KWD{transient} \emph{Param} \\

\emph{ParamWType} &::=& \emph{BindId} \option{\emph{IsType}} \\

\emph{ParamFldMods} &::=& \emph{ParamFldMod}$^+$\\

\emph{ParamFldMod} &::=& $|$ \KWD{hidden} $|$ \KWD{settable} $|$ \KWD{wrapped}\\

\emph{GoInAnObject}
&::=& \option{\emph{Coercions}}
\emph{GoFrontInAnObject} \option{\emph{GoBackInAnObject}}\\
&$|$& \option{\emph{Coercions}}
\emph{GoBackInAnObject} \\
&$|$& \emph{Coercions}\\

\emph{Coercions} &::=& \emph{Coercion}$^+$\\

\emph{GoFrontInAnObject} &::=& \emph{GoesFrontInAnObject}$^+$\\

\emph{GoesFrontInAnObject}
&::=& \emph{FldDecl} \\
&$|$& \emph{GetterSetterDef} \\
&$|$& \emph{PropertyDecl} \\

\emph{GoBackInAnObject} &::=& \emph{GoesBackInAnObject}$^+$\\

\emph{Go
~~~~

## [S50] explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md, "1. What changed and why, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md#1. What changed and why, row by row'`

explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md:14-35, 8546 bytes, cut at 2500.

~~~~
## 1. What changed and why, row by row

| row | commit | file and member | test |
|---|---|---|---|
| item 177 | 7386b4c4fa | `TypeWellFormedChecker.walk`, the `SObjectDecl` case: the value parameters walked with the header's analyzer | `compiler_tests/CondExtendValueParamsCompiled` with `XXXCondExtendValueParamsCompiled.test` |
| item 463 | 3f31fb2eee | `TypeWellFormedChecker.parameterTypeSpans` (the coercions' and operators' spans apart) and `numeralTypeWritten` | `compiler_tests/NumeralTypeParameterRefused` with `XXXNumeralTypeParameterRefused.test`; `XXXLiteralTypeUnwritable.test`; walk's half `tests/XXXNumeralTypeParameterWalk` |
| R-1082 (item 599) | a077da99ef | `impls/Misc.scala`, the `SVarRef` case | `compiler_tests/XXXNumberTypeAsValueCompiled.test` over `NumberTypeAsValueCompiled` |
| R-941 (item 422) | 1a3d745b4c, fe08a1a1a0 | `impls/Functionals.scala`: `selectsAbstractByAssumption`, `isAbstractMethod`, the `S_RewriteFnApp` and `SOpExpr` cases, `checkMethodInvocation` | `compiler_tests/AsIfAbstractDeclarationRefused` with `XXXAsIfAbstractDeclarationRefused.test` |
| R-405's method half (item 551) | 4408f489b4, 03d961ffc5 | `ApiTypeExtractor`: `inExtends`, `baseTypes`, `traitIndex`, `isSelf`, `implemented`, `fromImplemented`, the walk's trait, object and `SFnDecl` cases | `compiler_tests/MethodTypesFromImplementedCompiled` (link and run) |
| items 34 and 461 | 798b60d5aa | `TypeWellFormedChecker`: `sizesReadAsValues`, `readsAsValue`, the `SFunctionalRef` case | `compiler_tests/SizeAsValueTooLargeRefused` with `XXXSizeAsValueTooLargeRefused.test` |
| R-1064 (item 592) | 0d45b62e57 | `TypeDisambiguator`: `handleTypeName`'s undefined branch, `forTypecaseClause`; `typecaseTupleNames`, `tupleElementNames`, `addTupleElementNames`, `rewriteTypecaseClause` and `typeToPatternBinding` removed | `tests/TypecaseTupleArmUndefinedNameRefusedWalk` (renamed from `...BindsWalk`); `compiler_tests/TypecaseTupleArmUndefinedNameRefusedCompiled` with `XXXTypecaseTupleArmUndefinedNameRefusedCompiled.test` |
| R-1350 | e956b3f92f | `impls/Misc.scala`, the `SObjectExpr` case | `compiler_tests/ObjectExpressionFieldWithoutType` (promoted, `typecheck`) |
| R-1407 (found) | 5593b2503b | none | `compiler_tests/XXXCondExtendDottedMemberCall` |

- **Item 177.** The constructor takes its value parameters at every instance (`objects.tex:224-226`), and a conditional extension's condition scopes the extension and its members (P-151). The object's case now walks `params` beside the
~~~~

## [S51] explorations/compile-ladder/rung-walk-rules-triage/REPORT.md, "1. What changed and why, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-rules-triage/REPORT.md#1. What changed and why, row by row'`

explorations/compile-ladder/rung-walk-rules-triage/REPORT.md:15-27, 5255 bytes, cut at 2500.

~~~~
## 1. What changed and why, row by row

Each row has its commit on `wip/rung-walk-rules-triage`, in the section's order.

1. **R-746, an if clause of a Maybe** (3a4efb023a). `Evaluator.ifValue` took a value whose type is named `Just` of a trait named `Maybe` as true and `Nothing` as false; a clause without a binding "must be an expression of type Boolean" (`if.tex:54`), and a `Maybe` is tested by a binding. `maybeType` goes; any non-`Boolean` clause is refused, 'If clause did not return boolean'. The team's `maybeTest.fss` and `naturalsTest.fss`, lines 21-22, are respelled (section 6).
2. **R-1040, an exit through a catch** (ed8d068f7c). `Evaluator.tryValue` caught an exit as the library's object `LabelException` and offered it to the catch clauses. Each evaluation of a label block is now a `LabelEvaluation`, bound in its body's environment under `$label NAME` (and `$label ` for the innermost), running while its body runs. `forExit` looks it up in its own environment, where a function or an object made in the body finds the evaluation in which it was made, and throws `ExitTo`, a `NamedLabelException` that carries the evaluation, while that evaluation runs; `tryValue` no longer catches an exit, so only its finally clause runs on the exit's way (`label.tex:39-78`). An exit whose evaluation has completed, or that finds none, throws the library's `LabelException` as a Fortress exception (`FortressError`), which a catch clause may take and which, as an exception, discards an enclosing atomic block's writes (`FortressTaskRunner.doItOnce` commits only on a `LabelException` of Java), as the triage's item 562 answers and rung E builds compiled.
3. **R-1042, a label's evaluation** (1c32814b23). `labelValue` took any exit of its label's name; it now takes only an `ExitTo` whose target is its own `LabelEvaluation`. The recursive `descend` of `compiler_tests/LabelEvaluationIdentityCompiled` gives 102 under walk too.
4. **R-941's walk half, an abstract declaration by type assumption** (b7161ff9c7). `tag(O asif S, "d" asif String)`, where the assumed types choose `S`'s abstract `tag`, stopped with an `InterpreterBug` in `MethodClosure.applyMethod`. A declaration without a body now raises a `ProgramError` at the call: 'The call selects the abstract declaration tag(self:S,s:FortressLibrary.String):FortressLibrary.String…, which has no body to run'. The `InterpreterBug` stays for any other closure without a body.
5. **R-405's method half under walk** (531224faff). Walk ty
~~~~

## [S52] Specification/advanced/overloading.tex, "Declarations with Static Parameters"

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

## [S53] explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"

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

## [S54] explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md, "A whole array printed (R-1434)"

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

## [S55] explorations/compile-ladder/rung-checker-varargs-lone-parameter-refusals/record.md, "For FACTS"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-varargs-lone-parameter-refusals/record.md#For FACTS'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 568 bytes, about 300 tokens.
Asked for, and where it is:
  doc:explorations/compile-ladder/rung-checker-varargs-lone-parameter-refusals/record.md#For FACTS NOT FOUND: no such file: explorations/compile-ladder/rung-checker-varargs-lone-parameter-refusals/

## [S56] explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md, "R-1382"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md#R-1382'`

explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md:25-29, 1623 bytes.

~~~~
### R-1382

`toMethodArrows` built a dotted arrow's domain as `(self, p1, ..., pn)` before the trait's static arguments were put in, so `Wide[\I\]`'s `m(x: I)` at `I = (ZZ32, ZZ32)` read `(Wide[\(ZZ32, ZZ32)\], (ZZ32, ZZ32))`, a pair, beside `Pairs`'s `m(a: ZZ32, b: ZZ32)` at `(Pairs, ZZ32, ZZ32)`, a triple; the two excluded each other by their lengths, and the Meet Rule was never read. A dotted call passes its arguments as one tuple, so the two take one parameter type, as `paramsWithoutSelf` already reads them for inheritance. Spread after the replacer, they meet at no declaration of the object and are refused; an object that declares `m(a: ZZ32, b: ZZ32)` at the meet is accepted.

`compiler_tests/BridgeTieByPlaceCompiled` became this refusal's test (fork C1): its twelve objects `Both1()` to `Both12()` all held the refused pair (`BridgeTieByPlaceCompiled.fss:26-37` at the base), so none could stay. The new program keeps `Wide`, `Pairs` and their marks, one object `Both` that the rule refuses, and one object `Met` that declares the meet and is accepted. The place order of a bridge's candidates (`CodeGen.PLACE_ORDER`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1359`) has no JUnit test: `grep -rln PLACE_ORDER ProjectFortress/src` prints `CodeGen.java` alone and no `*JUTest.java`; the section's "keeps its JUnit test, run 3's" names a test that run 3 set aside (`reviews/batch-39c-review.md`, "`compiler_tests/BridgeTieByPlaceCompiled`, judged against P-102, P-103 and P-180"). `CodeGen.java` is rung D's file in this run, so the test is not written here (For the curator, below).
~~~~

## [S57] explorations/compile-ladder/rung-checker-type-parameter-beside-tuple/REPORT.md, "What changed and why"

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

## [S58] SKEPTIC.md, "The Return Type Rule at the grouped pair"

`facts-extract.sh 'doc:SKEPTIC.md#The Return Type Rule at the grouped pair'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 345 bytes, about 300 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The Return Type Rule at the grouped pair    NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The Return Type Rule at the grouped pair -> no such file: SKEPTIC.md



## [S59] Specification/basic/declarations.tex, "Reach and Scope of Declarations"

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

## [S60] Specification/basic/objects.tex, "Field Declarations"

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

## [S61] explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md, "R-1404 and R-1405"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md#R-1404 and R-1405'`

explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md:39-41, 1248 bytes.

~~~~
### R-1404 and R-1405

The disambiguator, which both paths run, put every field of an object in scope of the whole body (`extendWithFields(joinFields(params, vars))`), so `m: ZZ32 = n + 1` before a field `n` resolved to that field: the compiled constructor read `this.n` before it was set, and walk read the later field's value (3 for `early: ZZ32 = later + 1` before `later: ZZ32 = a`, `a = 2`). Only the previous fields are in scope of an initial-value expression (`Specification/basic/objects.tex:310-316`), and a later field shadows the top-level `n` in all of the object (`basic/declarations.tex`, "Reach and Scope of Declarations"), so neither declaration is in scope there. The object declaration's members are now walked in order: while a field's initial-value expression is walked, the fields declared after it are in `laterFields`, and a variable reference without an api name that names one of them is refused, "Variable n is not defined here: a field's initial value names only the fields declared before it." Methods, and every other member, walk with the set empty. The shadowed name gets no other meaning: removing the later fields from the environment would have resolved `n` to the top-level variable, which the reach rule forbids.
~~~~

## [S62] SKEPTIC.md, "Fixes"

`facts-extract.sh 'doc:SKEPTIC.md#Fixes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 310 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Fixes                                       NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Fixes -> no such file: SKEPTIC.md

facts-extract: end of part 1 of 1, 

## [S63] explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md, "1. What changed and why"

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

## [S64] explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md, "2. Wall 1: R-1063"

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

## [S65] explorations/perf-probes/unboxing-plan/PLAN.md, "5. The team's design: one design in two layers?"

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

## [S66] explorations/perf-probes/unboxing-sliceH/REPORT.md, "The mechanism: the team's optimizer first, then ASM"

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

## [S67] explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-checker-static-name-capture/REPORT.md:13-28, 5689 bytes, cut at 2500.

~~~~
## 1. What changed and why

Three rows, each with its test first and its own commit, then a fourth commit for R-470's message.

**R-1436, one substitution (`9c88d1a970`).** `isDynamicallyApplicable` (`scala_src/useful/STypesUtil.scala:1341`) instantiated an overloading's own static parameters at the call's own static arguments and then its type's lifted parameters at the receiver's, by name, in two passes, so an own argument named like a lifted parameter (`e := r` beside `Bx`'s `r`) was replaced again, the instantiated domain no longer lay above the call's, the call kept no overloading, and the code generator named a template of the calling component that no jar holds. It now makes one call, `staticInstantiationLiftedAndUnlifted` (`:730`), which pairs each list with its own parameters as `staticInstantiation` does and replaces both in one pass; the replacement is factored out of `staticInstantiation` as `replaceStaticParams` (`:747`). This is the probe's patch, applied unchanged (fork C1). Test: `compiler_tests/GenericObjectFunctionalMethodCompiled` gains `glueAt` and `productAt`, each call's static argument `e` named `r`, asserting 3 and 13; I dropped the probe's second comment line, so that the file keeps one comment line.

**R-1458, the method's own parameters renamed apart (`ef349c1fe0`).** `inferLiftedStaticParams` (`:1259`) solves the receiver's static arguments and `inferStaticParamsHelper` (`:1126`) puts them, in its step 7, into the method's arrow, which still binds the method's own static parameters; a receiver's argument named like one of them (`p := e` for `glue[\nat e\]` called in `glueAt[\nat e, nat m\]`) was captured, and the checker refused the call, '[\nat e\](Bx[\p,r\], Bx[\r,e\])->Bx[\p,e\] is not applicable to an argument of type (Bx[\e,m\], Bx[\m,4\])'. `inferStaticParamsHelper` now takes `renameApart` (default false); where it is set, a parameter left uninferred whose name a solved argument mentions is renamed to a fresh name first, at its binder and at each occurrence (`renameStaticParamsApart`, `:1216`, as `instantiateMethodApart` renames a dotted method's own parameters, `:2227`). `inferLiftedStaticParams` sets it (`:1283`). Test: `compiler_tests/GenericFunctionalMethodReceiverArgOwnName` (compile, link, run), the probe's `XXX` program under a plain name; walk runs it, 'PASS', rc 0.

**R-470, a written static argument against its bounds (`f4be6a26b6`, `8d32d70a88`).** The `FunctionalRef` case of the checker (`scala_src/typechecker/
~~~~

## [S68] explorations/compile-ladder/rung-checker-static-name-capture/SKEPTIC.md, "3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)"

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

## [S69] explorations/cc64-stress/REPORT.md, "2. What CC64 had to extend, per container"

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

## [S70] explorations/perf-probes/sized-bounds/REPORT.md, "Where `offset` runs"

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

## [S71] explorations/perf-probes/offset-cost/REPORT.md, "2. Why the rank-2 check costs: the evidence, by kind"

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

## [S72] explorations/perf-probes/sized-bounds/REPORT.md, "The numbers"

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

## [S73] explorations/reviews/compiler-architecture-review-2026-12-14.md, "1.6 How a native binding becomes code: 5 places"

`facts-extract.sh 'doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#1.6 How a native binding becomes code: 5 places'`

explorations/reviews/compiler-architecture-review-2026-12-14.md:169-185, 1666 bytes.

~~~~
### 1.6 How a native binding becomes code: 5 places

1. `BuiltinPrimitiveRewriter` rewrites the body at the parse. It chooses a transfer helper by the declared type's name and the helper's JVM type (`compiler/BuiltinPrimitiveRewriter.java:180-191`).
2. `ForeignJava.java:340` types the wrapper's api through NamingCzar's foreign tables.
3. NamingCzar's foreign tables (place 11 of section 1.1). Six helper names, the `…WithSpecialCompilerHack…` names, are written there twice: once for the prelude (`NamingCzar.java:367-389`) and once for the one library (`:499-510`). They are also matched by `BuiltinPrimitiveRewriter` (18 occurrences of `WithSpecialCompilerHack` in `compiler/`).
4. `FortressMethodAdapter` writes the wrapper's body. It goes from the Java descriptor to the Fortress type, to `jvmTypeDesc`, to the simple class name, to `conversionTable` (`:293-315`, `:317-370`). That is a round trip through three tables, which must agree.
5. `NumeralCoercionFold` runs helpers reflectively at compile time, by its own `REPRESENTATION` (`:61-71`).

**Measured: the wrapper's class-file version is the helper's own.** `FortressMethodAdapter.visit` passes the input's `version` through (`:234-239`):

- the 16 wrappers of the trial's cold prelude folder are version 69;
- so are the 17 of the one library's folder, and the 19 of the base build's `nativewrapper_cache`;
- in the stored stress run, 9 of them were verified by the type-checking verifier and none fell back (section 3.3).

So `JVM_BYTECODE_VERSION` (F-521) is not the compiled path's only version.

P-193 refuses the transfer readings by helper name: they put "NN32 is an `int`" outside the table.
~~~~

## [S74] explorations/compile-ladder/rung-size-conditions-step-one/REPORT.md, "1. What changed and why"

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

## [S75] explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md, "What was built"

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

## [S76] explorations/compile-ladder/rung-size-conditions-step-one/SKEPTIC.md, "5. Findings and what the skeptic did"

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

## [S77] explorations/compile-ladder/rung-front-alias-text-and-where/record.md, "FACTS"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-front-alias-text-and-where/record.md#FACTS'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 508 bytes, about 300 tokens.
Asked for, and where it is:
  doc:explorations/compile-ladder/rung-front-alias-text-and-where/record.md#FACTS NOT FOUND: no such file: explorations/compile-ladder/rung-front-alias-text-and-where/record.md
Not found (1): doc:e

## [S78] explorations/compile-ladder/plan-42/probes/type-aliases/REPORT.md, "The patch, finished"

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

## [S79] explorations/compile-ladder/rung-front-type-aliases/REPORT.md, "What changed and why"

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

## [S80] explorations/compile-ladder/rung-front-type-aliases/SKEPTIC.md, "Findings and fixes"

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

## [S81] explorations/compile-ladder/rung-front-alias-text-and-where/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-front-alias-text-and-where/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-front-alias-text-and-where/REPORT.md:13-22, 3763 bytes, cut at 2500.

~~~~
## What changed and why

Four commits on `wip/rung-front-alias-text-and-where`, each a step of the section, in its order:

1. **559f07055a, the tests first.** `ProjectFortress/tests/ExportTypeAliasDiffers.fss`, its `.test` and its api `ProjectFortress/test_library/ExportTypeAliasDiffers.fsi` gain R-1536's case: the api declares `type Spelled = ZZ32`, the component `type Inner = ZZ32` and `type Spelled = Inner`, one type and two texts; the key now asks the refusal to list `type Spelled = ZZ32` after `Idx` and `Holder`. `ProjectFortress/tests/TypeAliasExpansion.fss` gains R-1537's cases: an alias of a function's where clause at its parameter, its return and a local (`same`), of an object's where clause at a value parameter and of its method's naming the object's (`Keeper`, `get`), and of a trait's where clause at an abstract method's return (`Labelled`, with `Named` below it). Both programs are on the gate's step 7 list under the one library, so each case holds on both paths.
2. **69aafc4efa, R-1536.** `TypeAliasExpander.forTypeAlias` (`compiler/TypeAliasExpander.java:112`) keeps an alias declaration as written: it still expands the aliases that the declaration names, for the errors that the expansion finds (a recursive alias), and drops the result. So an api's alias declarations stay as written in its index, and `expand(Component)` (`:287`) passes the component's and the api's declarations, as written, to `ExportChecker.checkTypeAliases`, whose one comparison, `equalTypeAliases` (`scala_src/typechecker/ExportChecker.scala:512`), compares the name, the static parameters and the type, as written. The probe's `expandedIn` is deleted. An api's alias as written can name another alias, and the checker's well-formedness check met that name as 'Unbound type: TypeAliasApi.Figure' (below, "The reach of TypeWellFormedChecker"); its alias case now checks the declaration that `TypeAliasExpander.expanded` (`:126`) gives, the same visitor's expansion (`scala_src/typechecker/TypeWellFormedChecker.scala:276`). The comments of `checkTypeAliases` and `equalTypeAliases` now say that the comparison is by the text.
3. **cb15a734f2, R-1537.** The disambiguator binds each alias of a declaration's where clause in that declaration through a new environment, `compiler/disambiguator/LocalTypeAliasEnv.java`, in which an unqualified name of the alias names it as a type constructor, as a top-level alias is one in its unit (`TypeDisambiguator.extendWhereAliases`, `TypeDisambiguator.java:8
~~~~

## [S82] explorations/compile-ladder/rung-compiled-overload-tag-once/record.md, "FACTS"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-overload-tag-once/record.md#FACTS'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 508 bytes, about 300 tokens.
Asked for, and where it is:
  doc:explorations/compile-ladder/rung-compiled-overload-tag-once/record.md#FACTS NOT FOUND: no such file: explorations/compile-ladder/rung-compiled-overload-tag-once/record.md
Not found (1): doc:e

## [S83] explorations/compile-ladder/rung-lifted-coercion-name/REPORT.md, "1. What changed and why"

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

## [S84] explorations/compile-ladder/rung-compiled-overload-tag-once/REPORT.md, "1. What changed and why"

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

## [S85] explorations/compile-ladder/rung-lifted-coercion-name/SKEPTIC.md, "Fixes and corrections"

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

## [S86] explorations/compile-ladder/rung-compiled-task-class-names/REPORT.md, "1. What changed and why"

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

## [S87] explorations/compile-ladder/rung-compiled-entry-point/REPORT.md, "1. What changed and why"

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

## [S88] explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md, "1. What changed and why"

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

## [S89] SKEPTIC.md, "The drift check"

`facts-extract.sh 'doc:SKEPTIC.md#The drift check'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 320 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The drift check                             NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The drift check -> no such file: SKEPTIC.md

facts-extract: end of par

## [S90] explorations/compile-ladder/rung-checker-dotted-tie-refused/record.md, "FACTS.md"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-dotted-tie-refused/record.md#FACTS.md'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 514 bytes, about 300 tokens.
Asked for, and where it is:
  doc:explorations/compile-ladder/rung-checker-dotted-tie-refused/record.md#FACTS.md NOT FOUND: no such file: explorations/compile-ladder/rung-checker-dotted-tie-refused/record.md
Not found (1): do

## [S91] SKEPTIC.md, "3. The diff, against the section and the decisions"

`facts-extract.sh 'doc:SKEPTIC.md#3. The diff, against the section and the decisions'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 362 bytes, about 300 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#3. The diff, against the section and the decisions NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#3. The diff, against the section and the decisions -> no such f

## [S92] explorations/compile-ladder/rung-checker-names-dotted-functional/record.md, "For FACTS"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-names-dotted-functional/record.md#For FACTS'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 536 bytes, about 300 tokens.
Asked for, and where it is:
  doc:explorations/compile-ladder/rung-checker-names-dotted-functional/record.md#For FACTS NOT FOUND: no such file: explorations/compile-ladder/rung-checker-names-dotted-functional/record.md
Not fo

## [S93] explorations/compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md, "1. What changed and why"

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

## [S94] SKEPTIC.md, "Fixes, corrections and their commits"

`facts-extract.sh 'doc:SKEPTIC.md#Fixes, corrections and their commits'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 341 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Fixes, corrections and their commits        NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Fixes, corrections and their commits -> no such file: SKEPTIC.md

fact

## [S95] explorations/compile-ladder/rung-library-sqcap-rename/REPORT.md, "What changed and why"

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

## [S96] explorations/compile-ladder/rung-compiled-cell-access-emitter/REPORT.md, "What the oracle's corpus emits, and the atomic programs beside it"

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

## [S97] explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md, "3. The byte oracle"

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

## [S98] SKEPTIC.md, "The byte oracle"

`facts-extract.sh 'doc:SKEPTIC.md#The byte oracle'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 320 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The byte oracle                             NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The byte oracle -> no such file: SKEPTIC.md

facts-extract: end of par

## [S99] explorations/compile-ladder/plan-31/probes/probe-y.md, "6. A finding beside the question: the prelude's jars change with any change of the compiler"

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

## [S100] explorations/compile-ladder/rung-checker-operator-parameter-refusals/record.md, "FACTS.md"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-operator-parameter-refusals/record.md#FACTS.md'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 550 bytes, about 300 tokens.
Asked for, and where it is:
  doc:explorations/compile-ladder/rung-checker-operator-parameter-refusals/record.md#FACTS.md NOT FOUND: no such file: explorations/compile-ladder/rung-checker-operator-parameter-refusals/record.md

## [S101] explorations/compile-ladder/rung-compiled-cell-access-emitter/REPORT.md, "1. What changed and why"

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

## [S102] explorations/compile-ladder/rung-walk-load-check-second/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-load-check-second/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-load-check-second/REPORT.md:11-23, 6163 bytes, cut at 2500.

~~~~
## 1. What changed and why

Walk's load check now reads the four overload sets as the specification reads them, and two decisions that it and walk's choice each made in their own terms are made in one place each.

- **R-1545, a generic object's dotted methods over its type parameter.** At the load of an object with static parameters, `BuildEnvironments.forObjectDecl3` (`BuildEnvironments.java:674-679`) calls `checkGenericDottedMethods` (`:1005`), which makes the type that stands for every instance (`symbolicInstance`) and calls `Constructor.checkGenericObjectDottedMethods` (`Constructor.java:812`): the object's own dotted methods of one name, without static parameters of their own, are read pair by pair by `OverloadedFunction.refuseOverInstances` (`OverloadedFunction.java:1454`). A pair that mentions a static parameter and that excludes at no position at every instance (`excludesAtSomePosition`, `:1485`: two types without static parameters that exclude, or a static parameter whose bound excludes the other type) is read by the rules for dotted methods with its receiver, `methodPairValid` at one length and `acrossLengths` (`:1401`) at two, and refused with `ruleFailure`'s words, 'fails the Meet Rule' or 'fails the Return Type Rule'. `acrossLengths` reads a call as the choice does (`atCall`): one parameter takes the arguments as one tuple, so `m(x: T)` beside `m(a: T, b: T)` meet where `T` may hold a pair (`mayHoldTuples`, `:1429`: `Any`, or a static parameter bounded by `Any` alone). Where walk cannot build the stand-in's members, as the team's check refusing them at the symbolic arguments (the library's `PureList.D1`, `Library/PureList.fss:470-473`), nothing is checked: each instance made is checked, as before. The overlap search reads one type at a position as itself, a static parameter too, and an overlap empty at any position as empty whether or not the search settles at the others (`overlapPieces`, `:2681`; `overlapCoveredBy`, `:2443`), so that `addLeft1(e: E, l0: D4[\E\])` beside `addLeft1(e: E, l0: D03[\E\])` in the library's `Deep[\E\]` (`Library/PureList.fss:856-858`) loads.
- **R-1549, a cover by a generic bounded by both.** `overlapCoveredBy` takes as a cover of two declarations without static parameters an own generic, without a where clause, whose declared domain it reads exactly (`boundedDomain`, `:2525`: a type parameter at one position as the intersection of its bounds), which covers a part where some type of the part is below each bound and 
~~~~

## [S103] SKEPTIC.md, "The fixes"

`facts-extract.sh 'doc:SKEPTIC.md#The fixes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 314 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The fixes                                   NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The fixes -> no such file: SKEPTIC.md

facts-extract: end of part 1 of

## [S104] Specification/advanced/overloading.tex, "Principles of Overloading"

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

## [S105] SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:SKEPTIC.md#Findings and fixes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 323 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Findings and fixes                          NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Findings and fixes -> no such file: SKEPTIC.md

facts-extract: end of 

## [S106] explorations/compile-ladder/rung-tests-pinning-programs/record.md, "For FACTS"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-tests-pinning-programs/record.md#For FACTS'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 500 bytes, about 300 tokens.
Asked for, and where it is:
  doc:explorations/compile-ladder/rung-tests-pinning-programs/record.md#For FACTS NOT FOUND: no such file: explorations/compile-ladder/rung-tests-pinning-programs/record.md
Not found (1): doc:explo

## [S107] explorations/coordinator/HELD.md, "Principle candidates for POSITIONS, held for his review before the first representation batch (2026-12-14)"

`facts-extract.sh 'doc:explorations/coordinator/HELD.md#Principle candidates for POSITIONS, held for his review before the first representation batch (2026-12-14)'`

explorations/coordinator/HELD.md:69-79, 7110 bytes, cut at 2500.

~~~~
## Principle candidates for POSITIONS, held for his review before the first representation batch (2026-12-14)

His instruction of about 07:5x UTC on 2026-12-14 (the transcript holds the exact time): "whenever we are deciding something that would help workers make the right choice, put it on the held list. We will review it before we launch. ... I want you to be proposing principles of mine that we are expressing here ... so that we end up with a set of principles in positions when we are launching, not that it sits only in this conversation." The instruction itself also goes to the skill writer. The candidates, each in his words where he gave them:

- 08:16 on 12-17 **The load-bearing structures are built to the team's whole specified design and measured: either the team's direction holds, or it buckles and is redesigned on measured facts.** His words: "That is exactly the type of weighing/anchoring that I want us to carry now, as we are designing load bearing structures of the Fortress. We either manage to push through and validate the soundness of original team's design direction, or it will buckle/crumble and force us to abandon it and redesign, [and] it will be grounded in measured facts, not speculations in the abstract." Its instances in POSITIONS: P-196 and the type aliases' entry beside it. His also, at 07:4x: "I don't want to optimize now for underspecified implementation and then discover that ... we forgot a crucial point." Settled: P-198 holds it, in the wording he approved at 13:19 on 12-17 ("Approved wording."), so the principles review does not take it again.
- 09:50 on 12-20 **His no to candidate 4 as it stands, and his hold of candidates 4, 8 and 9 until the benchmark suite is designed, between batches: 4, the path pinned by benchmark programs with asserted values, so that workers cannot take shortcuts (his words of 07:56 on 12-14); 8, the speed work's suite as fast micro-benchmarks, with scaling benchmarks a separate design for later (11:08 on 12-14); 9, the performance suite designed explicitly, on a method understood and written down, never on folklore (11:00 on 12-14).** His words of 09:50: "4, no. This is the cargo cult practice that you have for pinning benchmarks. I am fundamentally opposed to this, and especially for like you are doing this with unit tests, etc., and with the benchmarks. We will design this as part of the suite. So 0.4 rejected as stands. Put it on hold. Together with the benchmark suite 8 and 9 is correct, but it 
~~~~

## [S108] explorations/coordinator/HELD.md, "Held in chat (2026-12-14)"

`facts-extract.sh 'doc:explorations/coordinator/HELD.md#Held in chat (2026-12-14)'`

explorations/coordinator/HELD.md:81-85, 2813 bytes, cut at 2500.

~~~~
## Held in chat (2026-12-14)

- 16:40 **His strike: no timing rules for workers; the benchmark suite is designed later-ish, and every benchmarking methodology goes to him before it runs.** His words: "I don't want rules for benchmarking for workers. We'll design a benchmark suite later-ish. But I'll watch you like a hawk and you'll need to present me your benchmarking methodologies. Wasting time by running things 10 time is not going to fly here." The rule is in `coordinator` `SKILL.md`, "The curator's role and decisions" ("Before a worker times speed by a method that the curator has not approved, put the method to the curator"), since `ee2e802658`. At 09:5x on 2026-12-19 he added its timing, as the work moves to optimization: "I want to do that so that we do not end up with each workflow improvising on the spot some ill-conceived, cargo culted caricature of performance monitoring and benchmarking." PLAN parks the suite's design; this decides nothing.

- about 11:5x **His proposal, the coordinator's yes: as the consolidation rungs land, the worker skill's compiler section teaches the landed architecture, so workers' fixes stay designed.** His words: "Sounds like something that should, after consolidation(?) or along side it, be recorded as desired compiler architecture design document, that's taught in the compiler.md section of the fortress-repo skill? (assuming this is something that can prevent a future drift and un-designed nature of the worker's fixes...)". The shape agreed in chat: a skill teaches the tree as it is, so the passage lands with the rung that makes it true — at B0's and C1's landings, compiler.md gains: representations live in the one table, flatten is one function, a new representation decision site outside them is a defect. The carrier until then: P-191/P-192 bind workers through POSITIONS. His addition of ~11:5x: the climb batch's skeptic pass is given the guarding and fixing as its responsibility in the workflow prompt ("Shouldn't the skeptic pass of the climb-batch be given guarding and fixing this as its responsibility in the workflow prompt?") — the check, the coordinator's wording: the skeptic names each place the rung's diff adds or widens where code chooses a value's representation or a store's layout; before C1 lands it must be a site the design documents name, after C1 the one table; anything else is a finding the rung fixes. For the skill writer and the batch planner (the landing's skill task, and the skeptic's prompt in
~~~~
